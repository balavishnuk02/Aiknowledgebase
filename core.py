"""PDF parsing, offline retrieval and conversational memory (no API required)."""
from dataclasses import dataclass
from pathlib import Path
from collections import Counter
import math, re, io, hashlib
from pypdf import PdfReader

@dataclass(frozen=True)
class Page:
    source: str
    page: int
    text: str
    doc_id: str

STOP = set('a an the of to is are was were be for from in on and or with how what when where why do does can i me my it that this about which much many'.split())

def terms(text):
    return [t for t in re.findall(r'[a-z0-9]+', text.lower()) if t not in STOP]

def parse_pdfs(files):
    """files is a sequence of (filename, PDF bytes). No filesystem writes."""
    pages, warnings, seen = [], [], set()
    for name, raw in files:
        digest = hashlib.sha256(raw).hexdigest()[:16]
        if digest in seen: continue
        seen.add(digest)
        name = Path(name).name
        if len(raw)>20_000_000:
            warnings.append(f'{name}: exceeds 20 MB limit'); continue
        try:
            reader = PdfReader(io.BytesIO(raw))
            if reader.is_encrypted: raise ValueError('encrypted PDF')
            if len(reader.pages)>300: raise ValueError('exceeds 300 pages')
            found = False
            for n,p in enumerate(reader.pages,1):
                text = (p.extract_text() or '').strip()
                # Strip boilerplate from the bundled synthetic corpus only.
                if 'FICTIONAL TRAINING CORPUS' in text and 'Synthetic example' in text:
                    text = '\n'.join(line for line in text.splitlines() if not any(x in line for x in ('FICTIONAL TRAINING CORPUS','Educational use only','Synthetic example','1 / 1'))).strip()
                if text:
                    found = True; pages.append(Page(name,n,text,digest))
            if not found: warnings.append(f'{name}: no extractable text (OCR not supported)')
        except Exception as exc:
            warnings.append(f'{name}: {exc}')
    return pages,warnings

def sample_files():
    return [(p.name,p.read_bytes()) for p in sorted((Path(__file__).parent/'sample_pdfs').glob('*.pdf'))]

def offline_search(pages, query, k=3):
    q = Counter(terms(query)); ranked=[]
    if not q: return []
    for page in pages:
        d = Counter(terms(page.text)); common = q.keys() & d.keys()
        score = sum(q[t]*d[t] for t in common)/(math.sqrt(sum(x*x for x in q.values())*sum(x*x for x in d.values())) or 1)
        if score>0: ranked.append((score,page))
    return [p for _,p in sorted(ranked,key=lambda x:(-x[0],x[1].source,x[1].page))[:k]]

def cite(pages):
    return '\n\n'.join(f'[{n}] {p.source}, p. {p.page}\n{p.text}' for n,p in enumerate(pages,1))

class Conversation:
    def __init__(self, mode='Window', window=3):
        self.mode=mode; self.window=window; self.turns=[]; self.summary=''
    def context(self):
        turns = self.turns if self.mode=='Buffer' else self.turns[-self.window:]
        return ('Earlier summary: '+self.summary+'\n' if self.mode=='Summary' and self.summary else '') + '\n'.join(f'User: {q}\nAssistant: {a}' for q,a in turns)
    def add(self,q,a,summarizer=None):
        self.turns.append((q,a))
        if self.mode=='Summary' and len(self.turns)>self.window:
            q,a=self.turns.pop(0)
            material=f'{self.summary}\nUser: {q}\nAssistant: {a}'
            self.summary=summarizer(material) if summarizer else material[-1800:]
    def clear(self):
        self.turns=[]; self.summary=''

def offline_answer(pages, question, history=''):
    matches=offline_search(pages, question)
    if not matches and history: matches=offline_search(pages, question+' '+history[-400:])
    return ('Retrieved excerpts (offline search, not generated AI):\n\n'+cite(matches) if matches else 'No matching evidence found in the selected PDFs.',matches)
