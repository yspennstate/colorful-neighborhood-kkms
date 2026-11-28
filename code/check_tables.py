"""Check the legal tables behind Table 2 and compute the numbers in the example with d = 8 and d = 9 in Section 5.

A legal table on {0,...,k}^d gives every grid point x a bit string b with b_i = 0 where x_i = 0
and b_i = 1 where x_i = k. A cell q in {0,...,k-1}^d has the 2^d corners q + {0,1}^d.
For each table in tables/ this program checks that every grid point has exactly one label and
that the label is legal, and prints the largest number of distinct labels on the corners of a
cell next to the counting lower bound ceil(((k+1)/k)^d) of Section 4. It then runs through all
legal tables for d = 2, k = 2.

Usage: python check_tables.py
"""
import glob, itertools, json, math, os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))


def check(path):
    data = json.load(open(path, encoding="utf-8"))
    d, k = data["d"], data["k"]
    lab = {}
    for x, b in data["labels"]:
        x = tuple(x)
        assert len(x) == d and all(0 <= xi <= k for xi in x), (path, x)
        assert x not in lab, ("repeated point", path, x)
        assert len(b) == d and set(b) <= {"0", "1"}, (path, x, b)
        for xi, bi in zip(x, b):
            assert not (xi == 0 and bi != "0"), ("illegal label", path, x, b)
            assert not (xi == k and bi != "1"), ("illegal label", path, x, b)
        lab[x] = b
    assert len(lab) == (k + 1) ** d, ("missing points", path)
    corners = list(itertools.product((0, 1), repeat=d))
    worst = 0
    for q in itertools.product(range(k), repeat=d):
        seen = {lab[tuple(qi + ci for qi, ci in zip(q, c))] for c in corners}
        worst = max(worst, len(seen))
    lower = math.ceil(Fraction(k + 1, k) ** d)
    return d, k, worst, lower


def exhaustive(d, k):
    """Return (number of legal tables, least largest number of labels on a cell) over all legal tables."""
    pts = list(itertools.product(range(k + 1), repeat=d))
    opts = []
    for x in pts:
        per = [("0",) if xi == 0 else ("1",) if xi == k else ("0", "1") for xi in x]
        opts.append(["".join(t) for t in itertools.product(*per)])
    corners = list(itertools.product((0, 1), repeat=d))
    cells = list(itertools.product(range(k), repeat=d))
    count, best = 0, None
    for combo in itertools.product(*opts):
        lab = dict(zip(pts, combo))
        worst = max(len({lab[tuple(qi + ci for qi, ci in zip(q, c))] for c in corners}) for q in cells)
        count += 1
        best = worst if best is None else min(best, worst)
    return count, best


def colorful_bound(d, k, s=1):
    """1 / E[1/(s + 2^J)] with J binomial(d, 1/k), as an exact fraction."""
    p = Fraction(1, k)
    e = sum(math.comb(d, j) * p ** j * (1 - p) ** (d - j) / (s + 2 ** j) for j in range(d + 1))
    return 1 / e


if __name__ == "__main__":
    paths = sorted(glob.glob(os.path.join(HERE, "tables", "*.json")))
    assert paths, "no tables found"
    for path in paths:
        d, k, worst, lower = check(path)
        print(f"{os.path.basename(path)}: legal and complete; d={d} k={k}: "
              f"largest number of labels on a cell {worst}, lower bound {lower}")
    count, best = exhaustive(2, 2)
    print(f"all {count} legal tables for d=2 k=2: least largest number of labels on a cell {best}")
    for d in (8, 9):
        h = colorful_bound(d, 2)
        print(f"k=2 d={d}: 1/E[1/(1+2^J)] = {float(h):.6f}, (4/3)^d = {float(Fraction(4, 3) ** d):.6f}")
