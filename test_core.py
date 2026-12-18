import unittest
from core import analyze
class SalesTests(unittest.TestCase):
    def test_totals(self):
        r=analyze("date,category,revenue,cost\n2026-01-01,A,100.10,40.10\n2026-02-01,B,50,20")
        self.assertEqual(r["revenue"],"150.10")
        self.assertEqual(r["profit"],"90.00")
        self.assertEqual(len(r["months"]),2)
    def test_invalid(self):
        for text in ["date,category,revenue,cost\n2026-01-01,A,NaN,2","date,category,revenue,cost\nwrong,A,1,2","missing"]:
            with self.assertRaises(ValueError): analyze(text)
    def test_zero(self):
        self.assertIsNone(analyze("date,category,revenue,cost\n2026-01-01,A,0,0")["margin_percent"])
if __name__ == "__main__": unittest.main()
