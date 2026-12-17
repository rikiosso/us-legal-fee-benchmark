import unittest
from fractions import Fraction
from comparison import Offer, compare


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.group = "CA / LLC formation / standard"
        self.rows = [Offer(str(i), self.group, i * 10000) for i in range(1, 5)]

    def add(self, **kw):
        return compare(self.rows + [Offer("5", self.group, 50000, **kw)], self.group)

    def test_more_tiers_do_not_create_another_firm(self):
        extra = Offer("1", self.group, 80000)
        self.assertEqual(compare(self.rows + [extra], self.group), (4, None))

    def test_lowest_eligible_fee_per_owner(self):
        offers = self.rows + [Offer("3", self.group, 25000), Offer("5", self.group, 70000)]
        self.assertEqual(compare(offers, self.group), (5, (10000, 25000, 70000)))

    def test_included_charge_must_be_itemized(self):
        self.assertEqual(self.add(filing="included"), (4, None))
        self.assertEqual(self.add(filing="included", included_cents=24000), (5, (10000, 26000, 40000)))

    def test_holds_and_nonfixed_prices(self):
        for kw in [dict(pricing="minimum"), dict(pricing="range"), dict(promotion=True),
                   dict(approved=False), dict(filing="unknown")]:
            with self.subTest(kw=kw):
                self.assertEqual(self.add(**kw), (4, None))

    def test_market_and_scope_must_match(self):
        for key in ["FL / LLC formation / standard", "CA / LLC formation / premium"]:
            self.assertEqual(compare(self.rows + [Offer("5", key, 50000)], self.group), (4, None))

    def test_even_count_keeps_half_cents(self):
        rows = self.rows + [Offer("5", self.group, 30001), Offer("6", self.group, 50000)]
        self.assertEqual(compare(rows, self.group)[1][1], Fraction(60001, 2))
