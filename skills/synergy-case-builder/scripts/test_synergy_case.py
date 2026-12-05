import unittest

from synergy_case import npv


class SynergyDiscountTest(unittest.TestCase):
    def test_year_one_and_two(self):
        self.assertAlmostEqual(npv([110, 121], 10), 200)

    def test_zero_discount(self):
        self.assertEqual(npv([110, 121], 0), 231)
