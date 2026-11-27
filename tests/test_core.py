import unittest
from finagent.core import *

class EvidenceTests(unittest.TestCase):
    def test_margin(self):
        row = dict(company='a', currency='USD', unit='million', basis='annual', revenue=100, operating_income=10, source='p1')
        value = compare(row, dict(row, revenue=200, operating_income=30, source='p2'))
        self.assertAlmostEqual(value['margin_change_pp'], 5)
        self.assertEqual(value['sources'], ['p1', 'p2'])

    def test_context_mismatch(self):
        row = dict(company='a', currency='USD', unit='million', basis='annual', revenue=100, operating_income=10, source='p1')
        with self.assertRaises(ValueError):
            compare(row, dict(row, currency='EUR'))
