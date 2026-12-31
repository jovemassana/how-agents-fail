"""Can your test say yes? How often a good idea passes your test, and how often luck does.

python can_it_say_yes.py TODAY HOPED CASES NEEDED
python can_it_say_yes.py 60 80 20 19    60% right today, 80% hoped, 20 cases, 19 right needed
"""
import sys
from math import comb


def passes(rate, cases, needed):
    """Chance of at least `needed` right out of `cases`, when each one is right with chance `rate`."""
    return sum(comb(cases, k) * rate**k * (1 - rate) ** (cases - k) for k in range(needed, cases + 1))


def enough(today, hoped, most=400):
    """Fewest cases, and right answers needed: a good idea passes 80 times in 100 or more, luck 5 or fewer."""
    needed = 1
    for cases in range(1, most + 1):
        while passes(today, cases, needed) > 0.05:  # with more cases the mark only goes up, so go on from the last one
            needed += 1
        if passes(hoped, cases, needed) >= 0.80:
            return cases, needed
    return None


def main(words):
    try:
        today, hoped = float(words[0]) / 100, float(words[1]) / 100
        cases, needed = int(words[2]), int(words[3])
        if len(words) != 4 or not (0.01 <= today < hoped < 1 and 1 <= needed <= cases <= 1000):
            raise ValueError
    except (ValueError, IndexError):
        print(__doc__ + "\nTODAY and HOPED are percentages from 1 to 99 (write 60, not 0.6), HOPED is the higher one."
              "\nCASES is 1000 at most, NEEDED is not more than CASES. Nothing was calculated.")
        return 2
    print(f"Your test: {needed} right of {cases} needed.")
    print(f"  An idea that really reaches {hoped:.0%} passes {passes(hoped, cases, needed):.1%} of the time.")
    print(f"  An idea that changes nothing passes {passes(today, cases, needed):.1%} of the time, by luck.")
    better = enough(today, hoped)
    if better:
        n, k = better
        print(f"Enough: {n} cases, {k} right needed. "
              f"Good idea passes {passes(hoped, n, k):.1%}, luck {passes(today, n, k):.1%}.")
    else:
        print("The two rates are so close that even 400 cases are not enough.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
