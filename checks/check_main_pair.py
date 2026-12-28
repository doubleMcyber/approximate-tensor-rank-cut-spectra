"""Exact finite checks for the pair E_d, H_d (report, Sections 3 to 6).

Standard library only. All arithmetic is rational. No files are written.

Spectra are computed in two ways. Method A infers the connected row/column
blocks of each flattening from its support and verifies that every block is
a constant rectangle. Method B forms the Gram matrix G, verifies the
polynomial identity prod(G - v) G = 0 over the claimed nonzero eigenvalues v
and solves for the multiplicities from traces. Neither uses the flags.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil

CUTS = [(0,), (1,), (2,), (3,), (0, 1), (0, 2), (0, 3)]
NAMES = {(0,): "1|234", (1,): "2|134", (2,): "3|124", (3,): "4|123",
         (0, 1): "12|34", (0, 2): "13|24", (0, 3): "14|23"}
EASY = ("M", "M", "G")
HARD = ("C12", "C13", "C14")


def require(condition, message):
    if not condition:
        raise SystemExit("CHECK FAILED: " + message)


def words(name, d):
    """Word list of a block over Z/d."""
    if name == "G":
        return [(x, x, x, x) for x in range(d)]
    out = []
    for x, y in product(range(d), repeat=2):
        s = (x + y) % d
        out.append({"M": (x, y, s, (x + 2*y) % d), "C12": (x, x, y, s),
                    "C13": (x, y, x, s), "C14": (x, s, y, x)}[name])
    return out


def state(d, last):
    """Sparse tensor {word: squared amplitude}, label (flag, symbol) at each site."""
    tensor = {}
    for b, name in enumerate(("G",)*247 + tuple(last)):
        ws = words(name, d)
        require(len(set(ws)) == len(ws), "repeated word in block " + name)
        for w in ws:
            tensor[tuple((b, c) for c in w)] = Q(1, 250*len(ws))
    require(sum(tensor.values()) == 1, "norm")
    return tensor


def split(word, cut):
    return (tuple(word[i] for i in cut),
            tuple(word[i] for i in range(4) if i not in cut))


def spectrum_blocks(tensor, cut):
    """Method A. Nonzero spectrum with multiplicities."""
    rows, cols, value = defaultdict(set), defaultdict(set), {}
    for word, a2 in tensor.items():
        r, c = split(word, cut)
        rows[r].add(c)
        cols[c].add(r)
        value[r, c] = a2
    todo, out = set(rows), Counter()
    while todo:
        r = todo.pop()
        cs = rows[r]
        c = next(iter(cs))
        rs = cols[c]
        require(all(rows[i] == cs for i in rs) and all(cols[j] == rs for j in cs)
                and all(value[i, j] == value[r, c] for i in rs for j in cs),
                "a component is not a constant rectangle")
        out[value[r, c]*len(rs)*len(cs)] += 1
        todo -= rs
    return out


def multiply(a, b):
    out = {}
    for r, row in a.items():
        acc = defaultdict(Q)
        for k, v in row.items():
            for s, w in b[k].items():
                acc[s] += v*w
        out[r] = {s: v for s, v in acc.items() if v}
    return out


def spectrum_gram(tensor, cut, values):
    """Method B. Multiplicities of one or two claimed nonzero eigenvalues."""
    columns = defaultdict(list)
    for word, a2 in tensor.items():
        r, c = split(word, cut)
        columns[c].append((r, a2))
    gram = defaultdict(dict)
    for entries in columns.values():
        for r, a in entries:
            for s, b in entries:
                require(a == b, "irrational Gram entry")
                gram[r][s] = gram[r].get(s, 0) + a
    p = {r: dict(row) for r, row in gram.items()}
    for v in values:
        q = multiply(p, gram)
        for r in p:
            row = dict(q.get(r, {}))
            for s, x in p[r].items():
                row[s] = row.get(s, 0) - v*x
            q[r] = {s: x for s, x in row.items() if x}
        p = q
    require(not any(p.values()), "annihilating polynomial")
    t1 = sum(gram[r].get(r, 0) for r in gram)
    if len(values) == 1:
        mult = [t1/values[0]]
    else:
        a, b = values
        t2 = sum(x*gram[s].get(r, 0) for r in gram for s, x in gram[r].items())
        x = (t2 - b*t1)/(a*(a - b))
        mult = [x, (t1 - a*x)/b]
    require(all(Q(n).denominator == 1 and n > 0 for n in mult), "multiplicity")
    return Counter({v: int(n) for v, n in zip(values, mult)})


def threshold(spectrum, f):
    """Least r such that the r largest listed values sum to at least f."""
    r = 0
    for v, n in sorted(spectrum.items(), reverse=True):
        if f <= v*n:
            return r + ceil(f/v)
        f, r = f - v*n, r + n
    require(f == 0, "mass")
    return r


def tail(spectrum, r):
    out = Q(0)
    for v, n in sorted(spectrum.items(), reverse=True):
        k = min(r, n)
        r -= k
        out += (n - k)*v
    return out


def formulas(d, t):
    """(cost of E, lower bound for H, upper bound for H) at t = 250 e^2."""
    if t >= 3:
        return (ceil((250 - t)*d),)*3
    e = ceil((250 - t)*d) if t >= 2 else 248*d + ceil((2 - t)*d*d)
    return (e, 247*d + ceil((3 - t)*Q(2*d*d + d, 3)),
            247*d + ceil((3 - t)*d*d))


def multiplier(d, j, flag, special=None):
    """Squared entry of K_j at a flag, j = 2, 3, 4."""
    if flag < 247:
        return Q(1, 3)
    if flag == 245 + j:
        return Q(1, 2*d + 1)
    return Q(d, 2*d + 1) if special is None else special


def check_minors():
    """Two coordinates of a word determine (x, y) iff their 2x2 minor is a unit."""
    forms = {"M": [(1, 0), (0, 1), (1, 1), (1, 2)],
             "C12": [(1, 0), (1, 0), (0, 1), (1, 1)]}
    minors = {k: [a[0]*b[1] - a[1]*b[0] for a, b in combinations(v, 2)]
              for k, v in forms.items()}
    require(minors["M"] == [1, 1, 2, -1, -1, 1], "minors of M")
    require(minors["C12"] == [0, 1, 1, 1, 1, -1], "minors of C12")
    print("minors on coordinate pairs 12,13,14,23,24,34:",
          "M", minors["M"], "C12", minors["C12"])


def check_pair(d):
    e, h = state(d, EASY), state(d, HARD)
    require(len(e) == 248*d + 2*d*d and len(h) == 247*d + 3*d*d, "support sizes")
    big, small = Q(1, 250*d), Q(1, 250*d*d)
    for cut in CUTS:
        single = len(cut) == 1
        want = Counter({big: 250*d}) if single else Counter({big: 248*d, small: 2*d*d})
        values = [big] if single else [big, small]
        for t in (e, h):
            require(spectrum_blocks(t, cut) == want, f"spectrum d={d} {NAMES[cut]}")
            require(spectrum_gram(t, cut, values) == want, f"Gram d={d} {NAMES[cut]}")
    alpha, beta = Q(1, 750*d), Q(1, 250*d*(2*d + 1))
    measured = Counter({alpha: 247*d, beta: 2*d*d + d})
    require(sum(v*n for v, n in measured.items()) == Q(1, 3), "outcome mass")
    require(all(sum(multiplier(d, j, b) for j in (2, 3, 4)) == 1
                for b in range(250)), "completeness of the three outcomes")
    for j in (2, 3, 4):
        kh = {w: v*multiplier(d, j, w[0][0]) for w, v in h.items()}
        require(spectrum_blocks(kh, (0, j - 1)) == measured, "measured list")
        require(spectrum_gram(kh, (0, j - 1), [alpha, beta]) == measured, "measured Gram")
    effective = Counter({3*v: n for v, n in measured.items()})
    levels = [Q(0), Q(1), Q(2), Q(399, 160), Q(5, 2), Q(11, 4), Q(3), Q(10), Q(249), Q(250)]
    for t in levels:
        f = 1 - t/250
        got = (threshold(Counter(e.values()), f), threshold(effective, f),
               threshold(Counter(h.values()), f))
        require(got == formulas(d, t), f"thresholds d={d} t={t}")
        require(threshold(Counter({big: 248*d, small: 2*d*d}), f) == got[0], "cut bound")
    main = formulas(d, Q(5, 2))
    require(main == (ceil(Q(495*d, 2)), 247*d + ceil(Q(2*d*d + d, 6)),
                     247*d + ceil(Q(d*d, 2))), "theorem formula")
    left = 3*tail(measured, 248*d)
    require(left == Q(6*d, 250*(2*d + 1)) and left > Q(2, 250), "distance bound")
    print(f"d={d} D={250*d}: 7 cuts equal, 3 measured lists, {len(levels)} error levels, "
          f"R(E)={main[0]}, R(H) in [{main[1]},{main[2]}], "
          f"unit approximants {formulas(d, Q(399, 160))}")
    return measured


def check_three(measured):
    """The unresolved case d = 3."""
    require(Q(1) - Q(742, 750) == Q(8, 750) > Q(1, 100) > Q(7, 750), "E_3")
    bound = {r: 3*tail(measured, r) for r in (744, 745)}
    require(bound[744] == Q(18, 1750) > Q(1, 100), "H_3 at 744")
    require(bound[745] == Q(17, 1750) < Q(1, 100), "H_3 at 745")
    kept = {q: 1 - Q(247, 250) - Q(q, 2250) for q in (4, 5)}
    require(kept[4] == Q(23, 2250) > Q(1, 100) and kept[5] == Q(22, 2250) < Q(1, 100),
            "H_3 truncations")
    print("d=3: lower bound on squared error", bound[744], "at 744 terms and",
          bound[745], "at 745; basis truncation leaves", kept[4], "at 745 and",
          kept[5], "at 746. The value 745 or 746 is not decided.")


def table():
    print("d, D, R(E), lower R(H), upper R(H), ratio bounds")
    for d in (3, 5, 9, 101, 1001, 10001):
        a, b, c = formulas(d, Q(5, 2))
        print(f"  {d} {250*d} {a} {b} {c} {b/a:.4f} {c/a:.4f}")
    odd = range(3, 10**4, 2)
    rows = {d: formulas(d, Q(5, 2)) for d in odd}
    first = next(d for d in odd if rows[d][1] >= 2*rows[d][0])
    last = max(d for d in odd if rows[d][2] < 2*rows[d][0])
    require(all(rows[d][2] < 2*rows[d][0] for d in odd if d <= last), "range")
    print(f"ratio certified to be at least 2 first at d={first}, D={250*first}; "
          f"ratio below 2 for all odd d from 3 to {last}")


def mismatches(d, last):
    e, h = state(d, EASY), state(d, last)
    return [NAMES[c] for c in CUTS if spectrum_blocks(e, c) != spectrum_blocks(h, c)]


def controls():
    """Corrupted inputs. Each must be rejected."""
    bad = mismatches(2, HARD)
    require(bad == ["14|23"], "control d=2")
    print("control d=2 rejected: spectra differ exactly on", bad)
    bad = mismatches(3, ("C12", "C12", "C12"))
    require(bad == ["12|34", "13|24", "14|23"], "control repeated orientation")
    print("control one orientation used three times rejected: spectra differ on", bad)
    total = sum(multiplier(3, j, 247, special=Q(1, 2)) for j in (2, 3, 4))
    require(total != 1, "control weights")
    print("control wrong multiplier 1/2 rejected: outcome weights sum to", total)
    measured = Counter({Q(1, 2250): 741, Q(1, 5250): 21})
    require(3*tail(measured, 745) < Q(1, 100), "control threshold")
    print("control claim of 746 as a lower bound at d=3 rejected by the measured lists")


if __name__ == "__main__":
    check_minors()
    lists = {d: check_pair(d) for d in (3, 5, 9)}
    check_three(lists[3])
    table()
    controls()
    print("PASS")
