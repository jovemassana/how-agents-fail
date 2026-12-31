import contextlib, io, sys, unittest
from fractions import Fraction
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import can_it_say_yes as c  # noqa: E402


def one_by_one(rate, cases, needed):
    """The same chance worked out another way: add one case after the other, in exact fractions."""
    line = [Fraction(1)]
    for _ in range(cases):
        line = [(line[k] * (1 - rate) if k < len(line) else 0) + (line[k - 1] * rate if k else 0)
                for k in range(len(line) + 1)]
    return sum(line[needed:])


def run(*words):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = c.main([str(w) for w in words])
    return code, out.getvalue()


class CanItSayYes(unittest.TestCase):
    def test_every_possible_result_written_out(self):
        rate = Fraction(4, 5)
        for needed in range(9):
            by_hand = sum(rate ** sum(r) * (1 - rate) ** (8 - sum(r))
                          for r in product((0, 1), repeat=8) if sum(r) >= needed)
            self.assertAlmostEqual(c.passes(0.8, 8, needed), float(by_hand), 12)

    def test_other_way_of_counting(self):
        for rate in (Fraction(3, 5), Fraction(4, 5), Fraction(19, 20)):
            for cases in (1, 20, 37, 100):
                for needed in (1, cases // 2 + 1, cases):
                    self.assertAlmostEqual(c.passes(float(rate), cases, needed),
                                           float(one_by_one(rate, cases, needed)), 10)

    def test_the_example_on_the_page(self):
        # 19 or 20 right of 20, at 4 in 5: 20 x 4^19 + 4^20, out of 5^20
        self.assertAlmostEqual(c.passes(0.8, 20, 19), (20 * 4**19 + 4**20) / 5**20, 12)
        code, text = run(60, 80, 20, 19)
        self.assertEqual(code, 0)
        self.assertIn("80% passes 6.9%", text)
        page = (Path(c.__file__).parent / "LESSONS.md").read_text(encoding="utf-8")
        self.assertIn(text.strip(), page)
        for rate, cases, needed, times in ((0.8, 20, 15, 80), (0.6, 20, 15, 13), (0.8, 36, 27, 83)):
            self.assertEqual(round(100 * c.passes(rate, cases, needed)), times)

    def test_enough_is_the_smallest(self):
        def good(today, hoped, n):
            return any(one_by_one(today, n, k) <= Fraction(1, 20) and one_by_one(hoped, n, k) >= Fraction(4, 5)
                       for k in range(n + 1))
        for a, b in ((Fraction(3, 5), Fraction(4, 5)), (Fraction(1, 2), Fraction(9, 10))):
            n, _ = c.enough(float(a), float(b))
            self.assertTrue(good(a, b, n))
            self.assertFalse(any(good(a, b, m) for m in range(1, n)))
        self.assertIsNone(c.enough(0.60, 0.61))

    def test_wrong_calls_say_so(self):
        for words in ([], [60, 80, 20], [80, 60, 20, 19], [60, 80, 20, 21], [60, 80, 20, 0],
                      [60, 100, 20, 19], [0.6, 0.8, 20, 19], ["x", 80, 20, 19], [60, 80, 20, 19, 1], ["nan", 80, 20, 19]):
            code, text = run(*words)
            self.assertEqual(code, 2, words)
            self.assertIn("Nothing was calculated", text)


if __name__ == "__main__":
    unittest.main()
