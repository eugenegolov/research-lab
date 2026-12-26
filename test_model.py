import unittest
from model import simulate

class Checks(unittest.TestCase):
    def test_repeat(self):
        self.assertEqual(simulate(),simulate())
    def test_stock(self):
        self.assertTrue(all(row['rentals']==100 for row in simulate(exits=False)))
    def test_counts(self):
        for cap in range(7):
            for seed in range(20):
                for r in simulate(cap,seed):
                    self.assertTrue(0<=r['incumbents']<=r['rentals']<=100)
