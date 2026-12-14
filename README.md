# KnowledgePilot — AI-powered PDF Knowledge Base

**Skill Nexis | Generative AI & LLMs Internship | Week 2 — RAG & LangChain Applications**

A local Python chatbot that retrieves evidence from PDFs and uses LangChain, ChromaDB and OpenAI to produce document-grounded answers with filename and page citations. Includes an offline retrieval demonstration that does not require an API key.

## Features and assignment mapping

| Week 2 requirement | Implementation |
|---|---|
| Index 50+ documents in a vector database | 52 separate fictional policy PDFs; `rag.py` splits and indexes their text in ChromaDB when AI mode is enabled |
| LangChain RAG pipeline | OpenAI embeddings, similarity search, prompt chain and cited answers in `rag.py` |
| Buffer, window and summary memory | `Conversation` in `core.py`; summary uses the LLM in AI mode and a bounded text fallback offline |
| LangChain agent with three custom tools | Calculator, PDF retrieval and optional public web search in `agent_tools.py` |
| PDF chatbot with citations | Streamlit chat in `app.py`, PDF ingestion with pypdf, evidence excerpts with filename and page |

## Quick start

Use Python 3.11 or 3.12. In a terminal inside the extracted folder:

```bash
python -m venv .venv
```

Activate the environment (`.venv\Scripts\activate` on Windows; `source .venv/bin/activate` on macOS/Linux), then run:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the localhost link shown in your terminal (normally http://localhost:8501). Select **Offline demo** to search the 52 included PDFs without a key. This mode uses lexical retrieval rather than ChromaDB or an LLM. You can upload additional text-based PDFs and click **Build / refresh index**.

### Enable actual RAG

1. Select **OpenAI RAG** in the sidebar and enter your own API key. You can also set `OPENAI_API_KEY` before launching the app. API billing may be required.
2. Keep the 52 sample PDFs selected and click **Build / refresh index**. The application sends document chunks to the embedding API, creates a session-local ChromaDB collection and displays the chunk count.
3. Ask a question. Retrieved text is passed to the LangChain prompt chain; the answer uses numbered citations linked to PDF filenames and page numbers in the evidence panel.
4. Select **OpenAI agent** and rebuild to try the agent. Web search is disabled unless explicitly enabled; use public queries only.

Never commit API keys or confidential PDFs. The sample policies are invented for educational purposes and are not real employer policies. OpenAI mode transmits selected document text and conversation context to the API; web search transmits its query to an external search service. No scans/OCR or encrypted PDFs are supported. This is a local prototype, not an authenticated multi-user production system.

## Architecture

```mermaid
flowchart TD
    A[PDF upload or 52 sample PDFs] --> B[Extract text and page metadata]
    B --> C[Split into overlapping chunks]
    C --> D[OpenAI embeddings]
    D --> E[ChromaDB vector index]
    F[User question and conversation history] --> G[Standalone search query]
    G --> E
    E --> H[Relevant excerpts with metadata]
    H --> I[LangChain prompt and LLM]
    I --> J[Chat answer and citations]
    J --> K[Conversation memory]
    K --> F
```

## Sample questions and expected evidence

| Question | Expected evidence from the synthetic corpus |
|---|---|
| How many annual leave days? | 18 days — `01_annual_leave.pdf`, page 1 |
| How often can employees work remotely? | 2 days per week — `03_remote_work.pdf`, page 1 |
| When must travel claims be submitted? | Within 15 calendar days — `04_travel_reimbursement.pdf`, page 1 |
| What is the minimum password length? | 14 characters — `06_password_policy.pdf`, page 1 |
| Calculate (25+5)*2 | 60, using agent calculator |

Try a follow-up such as “How far in advance should I request it?” after asking about annual leave. In AI RAG mode the history helps rewrite the query. Buffer retains all turns, window keeps the selected number of recent turns, and summary compresses earlier turns. Changing memory mode resets the conversation.

## Offline verification

```bash
python -m pip install pypdf
python demo.py "How many annual leave days?"
python -m unittest -v
```

The CLI loads all 52 PDFs, reports their count and prints matching excerpts with citations. Eleven automated tests passed in the development environment, including PDF extraction, source citations, duplicate and invalid PDF handling, memory behavior and calculator safety. The full LangChain/ChromaDB/Streamlit stack could not be installed in that environment, so actual vector indexing, live model calls, agent tool calling and the browser interface have not been integration-tested. Run the AI mode locally with your API key to verify those functions before submission. No generated AI responses or indexing statistics are fabricated.

## Files

- `app.py` — Streamlit chat interface and session controls
- `rag.py` — LangChain RAG chain and ChromaDB vector retrieval
- `core.py` — PDF parsing, offline search, citations and three memory modes
- `agent_tools.py` — LangChain agent and custom tools
- `sample_documents.py` — reproducible original sample PDF generator
- `sample_pdfs/` — 52 distinct fictional company documents
- `demo.py` — offline command-line demonstration
- `test_project.py` — automated local tests
- `requirements.txt` — dependencies

Regenerate the PDFs if needed using `python sample_documents.py` after installing ReportLab.

## Submission

Create a public GitHub repository called `ai-knowledge-base`, upload the extracted project files and `sample_pdfs/` folder, then copy the repository URL into Skill Nexis Week 2 → Project / Assignment Submission. Run the project and understand its components; disclose AI assistance according to internship rules.

## References

- [Skill Nexis GenAI & LLM course](https://www.skillnexis.in/course/genai-llm)
- [NEXIS LLMs reference repository](https://github.com/rakeshsoniiii/LLMs) — conceptual reference for LLMs, tokenization and instruction following; this application is independently implemented.
- [LangChain Python documentation](https://docs.langchain.com/oss/python/langchain/overview)
- [LangChain Chroma integration](https://docs.langchain.com/oss/python/integrations/vectorstores/chroma)
- [Chroma documentation](https://docs.trychroma.com/)
- [Streamlit documentation](https://docs.streamlit.io/)
