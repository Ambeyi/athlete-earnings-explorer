import unittest
from run import analyse

ROWS = [dict(sport=k, appearances=str(n)) for k, n in zip('ABCD', [4, 3, 2, 1])]
RULE = dict(source='D', target='A')


class Groups(unittest.TestCase):
    def test_concentration(self):
        original, mapped = analyse(ROWS, [RULE])[1]
        self.assertAlmostEqual(original['concentration'], .30)
        self.assertAlmostEqual(mapped['concentration'], .38)
        self.assertAlmostEqual(original['top_three_share'], .9)
        self.assertEqual(mapped['appearances'], 10)

    def test_identity(self):
        a, b = analyse(ROWS, [])[1]
        self.assertEqual(a['concentration'], b['concentration'])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            analyse(ROWS + ROWS[:1], [])

    def test_invalid_mapping(self):
        for rules in [[RULE, RULE], [dict(source='Z', target='A')],
                      [RULE, dict(source='A', target='B')]]:
            with self.assertRaises(ValueError):
                analyse(ROWS, rules)

    def test_bad_count(self):
        for n in ['0', '-2', '1.5']:
            with self.assertRaises(ValueError):
                analyse([dict(sport='A', appearances=n)], [])

    def test_many_to_one(self):
        detail, _ = analyse(ROWS, [RULE, dict(source='C', target='A')])
        self.assertEqual(detail[0]['appearances'], 7)
