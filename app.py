import streamlit as st
import os, hashlib
from core import parse_pdfs,sample_files,Conversation,offline_answer
from rag import KnowledgeBase
from agent_tools import build_agent

st.set_page_config(page_title='KnowledgePilot | PDF AI',page_icon='📚',layout='wide')
st.title('KnowledgePilot')
st.caption('Week 2 • AI-powered PDF knowledge base • LangChain + ChromaDB')
with st.sidebar:
    st.header('Knowledge base')
    use_sample=st.checkbox('Include 52 fictional sample PDFs',True)
    uploads=st.file_uploader('Add your own text-based PDFs',type='pdf',accept_multiple_files=True)
    mode=st.radio('Mode',['Offline demo','OpenAI RAG','OpenAI agent'])
    key=st.text_input('OpenAI API key',type='password',value=os.getenv('OPENAI_API_KEY','')) if mode!='Offline demo' else ''
    model=st.text_input('Chat model','gpt-4o-mini') if key else 'gpt-4o-mini'
    memory_mode=st.selectbox('Conversation memory',['Buffer','Window','Summary'],index=1)
    window=st.slider('Recent turns',1,10,3)
    allow_web=st.checkbox('Enable external web search (agent only)',False)
    st.caption('AI modes send document text and questions to OpenAI and can incur charges. Web searches send queries externally. Use only authorized documents.')
    build=st.button('Build / refresh index',type='primary')
files=(sample_files() if use_sample else [])+[(f.name,f.getvalue()) for f in uploads]
signature=hashlib.sha256(b''.join(name.encode()+hashlib.sha256(raw).digest() for name,raw in files)+f'{mode}|{model}|{key}'.encode()).hexdigest()
if 'chat' not in st.session_state: st.session_state.chat=[]
if 'memory' not in st.session_state: st.session_state.memory=Conversation(memory_mode,window)
if build or 'pages' not in st.session_state:
    if st.session_state.get('kb'):
        try: st.session_state.kb.close()
        except Exception: pass
    st.session_state.kb=None; st.session_state.chat=[]; st.session_state.memory=Conversation(memory_mode,window)
    pages,warnings=parse_pdfs(files)
    st.session_state.pages=pages; st.session_state.warnings=warnings; st.session_state.signature=signature
    if mode!='Offline demo' and pages and key:
        try:
            with st.spinner('Creating embeddings and ChromaDB index...'):
                st.session_state.kb=KnowledgeBase(pages,key,model)
        except Exception as exc: st.error(f'Index creation failed: {type(exc).__name__}. Check dependencies, credentials and connectivity.')
for warning in st.session_state.get('warnings',[]): st.warning(warning)
pages=st.session_state.pages; kb=st.session_state.get('kb')
cols=st.columns(3)
cols[0].metric('PDFs loaded',len({p.doc_id for p in pages})); cols[1].metric('Text pages',len(pages)); cols[2].metric('Chroma chunks',kb.chunk_count if kb else 'Not built')
if signature!=st.session_state.signature: st.warning('Settings or documents changed. Click Build / refresh index.'); st.stop()
if mode!='Offline demo' and not kb: st.info('Enter an API key and click Build / refresh index to enable AI.'); st.stop()
if not pages: st.info('Select sample PDFs or upload documents and rebuild.'); st.stop()
if (st.session_state.memory.mode,st.session_state.memory.window)!=(memory_mode,window):
    st.session_state.memory=Conversation(memory_mode,window); st.session_state.chat=[]
if st.button('Clear conversation'):
    st.session_state.chat=[]; st.session_state.memory.clear()
with st.expander('Sample questions'):
    st.write('How many annual leave days are provided? • What is the remote work policy? • What is the travel reimbursement deadline?')
    st.caption('Agent examples: calculate (25+5)*2; find the password policy; search the public web if enabled.')
def show_sources(sources):
    if sources:
        with st.expander('Retrieved PDF excerpts / source citations'):
            for i,p in enumerate(sources,1):
                st.write(f'[{i}] {p.source} — page {p.page}'); st.text(p.text)
for q,a,sources in st.session_state.chat:
    with st.chat_message('user'): st.write(q)
    with st.chat_message('assistant'): st.write(a); show_sources(sources)
question=st.chat_input('Ask a question about your PDFs')
if question:
    with st.chat_message('user'): st.write(question)
    with st.chat_message('assistant'):
        try:
            with st.spinner('Retrieving evidence...'):
                memory=st.session_state.memory; history=memory.context()
                if mode=='Offline demo': answer,sources=offline_answer(pages,question,history)
                elif mode=='OpenAI RAG': answer,sources=kb.answer(question,history)
                else:
                    agent=build_agent(kb,allow_web)
                    result=agent.invoke({'messages':[{'role':'user','content':f'Conversation context (not evidence):\n{history[-12000:]}\nQuestion: {question}'}]},config={'recursion_limit':15})
                    answer=result['messages'][-1].content; sources=[]
                    if not isinstance(answer,str): answer=str(answer)
                memory.add(question,answer,kb.summarize if kb else None)
                st.session_state.chat.append((question,answer,sources))
            st.write(answer); show_sources(sources)
        except Exception as exc: st.error(f'Request failed: {type(exc).__name__}. Check your settings and try again.')
