import unittest
from core import sample_files,parse_pdfs,offline_search,offline_answer,Conversation
from agent_tools import calculate
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.pages,cls.warnings=parse_pdfs(sample_files())
    def test_52_pdfs(self):
        self.assertEqual(len({p.doc_id for p in self.pages}),52); self.assertEqual(self.warnings,[])
    def test_annual_leave(self):
        p=offline_search(self.pages,'How many annual leave days?')[0];self.assertIn('18 paid annual leave',p.text);self.assertEqual(p.page,1)
    def test_remote(self): self.assertIn('2 days per week',offline_search(self.pages,'remote work')[0].text)
    def test_no_match(self): self.assertEqual(offline_search(self.pages,'xylophonicxyz'),[])
    def test_citations(self): self.assertIn('[1] 01_annual_leave.pdf, p. 1',offline_answer(self.pages,'annual leave')[0])
    def test_duplicate(self): self.assertEqual(len(parse_pdfs(sample_files()[:1]*2)[0]),1)
    def test_bad_pdf(self): self.assertTrue(parse_pdfs([('bad.pdf',b'bad')])[1])
    def test_memory(self):
        for mode in ['Buffer','Window','Summary']:
            c=Conversation(mode,1);c.add('a','first');c.add('b','second',lambda x:'summary');self.assertIn('second',c.context());self.assertEqual('first' in c.context(),mode=='Buffer');self.assertEqual('summary' in c.context(),mode=='Summary');c.clear();self.assertEqual(c.context(),'')
    def test_calculator(self): self.assertEqual(calculate('(25+5)*2'),'60')
    def test_calculator_rejects_code(self):
        with self.assertRaises(ValueError): calculate('__import__("os")')
    def test_exponent_limit(self):
        with self.assertRaises(ValueError): calculate('2**100')
if __name__=='__main__': unittest.main()
