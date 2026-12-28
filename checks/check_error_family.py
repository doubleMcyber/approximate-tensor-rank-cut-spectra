"""Exact finite checks for the error-independent pair E'_m, H'_m (report, Section 7).

Standard library only. No files are written. The words are built digit by
digit and regrouped by site, so that the digits of one party stay together.
The finite bounds are compared with direct truncation of the listed spectra.
The growth exponents are limits as m tends to infinity and are not checked.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import ceil

BALANCED = [(0, 1), (0, 2), (0, 3)]
CUTS = [(0,), (1,), (2,), (3,)] + BALANCED


def require(condition, message):
    if not condition:
        raise SystemExit("CHECK FAILED: " + message)


def digit_words(name):
    if name == "G":
        return [(x, x, x, x) for x in range(3)]
    out = []
    for x, y in product(range(3), repeat=2):
        s = (x + y) % 3
        out.append({"M": (x, y, s, (x + 2*y) % 3), "C12": (x, x, y, s),
                    "C13": (x, y, x, s), "C14": (x, s, y, x)}[name])
    return out


def block(m, i, name):
    """First i digits carry the named list, the other m-i digits carry G."""
    axes = [digit_words(name if pos < i else "G") for pos in range(m)]
    return [tuple(zip(*columns)) for columns in product(*axes)]


def flat_rank(words, cut):
    """Verify that the 0-1 flattening has equal nonzero singular values. Return their number."""
    columns = defaultdict(list)
    for w in words:
        columns[tuple(w[i] for i in range(4) if i not in cut)].append(
            tuple(w[i] for i in cut))
    gram = defaultdict(Counter)
    for rows in columns.values():
        for r in rows:
            gram[r].update(rows)
    trace = sum(gram[r][r] for r in gram)
    square = sum(x*x for row in gram.values() for x in row.values())
    require(trace == len(words) and square % trace == 0, "trace")
    value = square//trace
    for r, row in gram.items():
        acc = Counter()
        for k, v in row.items():
            for s, z in gram[k].items():
                acc[s] += v*z
        require(acc == {s: value*v for s, v in row.items()}, "Gram identity")
    require(trace % value == 0, "rank")
    return trace//value


def spectra(m, names):
    d, mass = 3**m, Q(1, 3*m)
    raw = {c: Counter() for c in CUTS}
    measured = {c: Counter() for c in BALANCED}
    coefficients = Counter()
    for i in range(1, m + 1):
        s = 3**i
        for a, name in zip((2, 3, 4), names):
            ws = block(m, i, name)
            require(len(set(ws)) == len(ws), "repeated word")
            coefficients[mass/len(ws)] += len(ws)
            weight = {(0, j - 1): Q(1 if j == a else s, 1 + 2*s) for j in (2, 3, 4)}
            require(sum(weight.values()) == 1, "completeness")
            for cut in CUTS:
                n = flat_rank(ws, cut)
                raw[cut][mass/n] += n
                if cut in weight:
                    measured[cut][weight[cut]*mass/n] += n
    for cut in CUTS[:4]:
        require(raw[cut] == Counter({Q(1, 3*m*d): 3*m*d}), "one-party matrix")
    return raw, measured, coefficients


def threshold(spectrum, f):
    r = 0
    for v, n in sorted(spectrum.items(), reverse=True):
        if f <= v*n:
            return r + ceil(f/v)
        f, r = f - v*n, r + n
    require(f == 0, "mass")
    return r


def count(c, t):
    """Entries needed for mass t when level i has mass 1/m spread over c[i] entries."""
    k, part = divmod(len(c)*t, 1)
    return sum(c[:k]) + (ceil(part*c[k]) if k < len(c) else 0)


def finite_bounds(m, f):
    d = 3**m
    s = [3**i for i in range(1, m + 1)]
    easy = (ceil(3*m*d*f) if 3*f <= 1 else
            m*d + count([2*d*x for x in s], (3*f - 1)/2))
    return easy, count([d*(1 + 2*x) for x in s], f), count([3*d*x for x in s], f)


def check(m):
    d = 3**m
    e, _, e_words = spectra(m, ("G", "M", "M"))
    h, measured, h_words = spectra(m, ("C12", "C13", "C14"))
    want = Counter({Q(1, 3*m*d): m*d})
    want.update({Q(1, 3*m*d*3**i): 2*d*3**i for i in range(1, m + 1)})
    require(e == h and all(e[c] == want for c in BALANCED), "seven cuts")
    require(e_words == want, "coefficients of the easy state")
    require(measured[0, 1] == measured[0, 2] == measured[0, 3], "measured lists")
    effective = Counter({3*v: n for v, n in measured[0, 1].items()})
    points = {Q(a, 100) for a in range(101)} | {Q(a, 3*m) for a in range(3*m + 1)}
    for f in points:
        got = (threshold(e_words, f), threshold(effective, f), threshold(h_words, f))
        require(got == finite_bounds(m, f), f"finite bounds m={m} f={f}")
        require(sum(min(Q(1), Q(got[1], d*3**i)) for i in range(1, m + 1)) >= m*f,
                "projection inequality")
    print(f"m={m} D={3*m*d}: 7 cuts equal, 3 measured lists equal, {len(points)} values of f; "
          f"at e=1/10 (R(E'), lower R(H'), upper R(H')) = {finite_bounds(m, Q(99, 100))}")


if __name__ == "__main__":
    for m in (1, 2, 3, 4):
        check(m)
    easy, low, _ = finite_bounds(1, Q(99, 100))
    require(easy == low, "m=1 tie")
    print("m=1 at e=1/10: the finite bounds do not separate the two costs")
    # Control: three digit positions with three different orientations.
    mixed = [tuple(zip(*w)) for w in product(*(digit_words(a) for a in ("C12", "C13", "C14")))]
    ranks = [flat_rank(mixed, c) for c in BALANCED]
    require(ranks == [243, 243, 243] and max(ranks) < 729, "grouping control")
    print("control mixed orientations inside one flag rejected: grouped ranks", ranks,
          "are below 729, the product over separately chosen cuts")
    print("PASS")
