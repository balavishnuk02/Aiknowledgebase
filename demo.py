"""CLI demonstration using only pypdf, no model or network access."""
import argparse
from core import parse_pdfs,sample_files,offline_answer
p=argparse.ArgumentParser();p.add_argument('question',nargs='?',default='How many annual leave days?');args=p.parse_args()
pages,warnings=parse_pdfs(sample_files())
print(f'Loaded {len(set(x.doc_id for x in pages))} PDFs and {len(pages)} text pages.')
for w in warnings: print(w)
print(offline_answer(pages,args.question)[0])
