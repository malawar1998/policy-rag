import unittest
from rag import answer, retrieve,load
from evaluate import evaluate
class RagTests(unittest.TestCase):
    def test_eval(self):
        r=evaluate();self.assertEqual(r['passed'],r['cases']);self.assertEqual(r['recall_at_3'],1)
    def test_invalid_citation(self):self.assertEqual(answer('travel receipts',generator=lambda q,h:({'answer':'invented','citations':['NOT-REAL']},10))['status'],'abstain')
    def test_valid_citation(self):self.assertEqual(answer('travel receipts',generator=lambda q,h:({'answer':'30 calendar days','citations':['TRAVEL-01']},10))['tokens'],10)
    def test_bad_response(self):self.assertEqual(answer('travel receipts',generator=lambda q,h:({'answer':'x','citations':123},0))['status'],'abstain')
    def test_empty_index(self):self.assertEqual(answer('travel receipts',docs=[])['status'],'abstain')
    def test_no_match(self):self.assertEqual(retrieve('unicorn astronomy',load()),[])
