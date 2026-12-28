"""Exact finite checks for the simpler example with unequal local dimensions
(report, Section 8). Standard library only. No files are written.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import ceil

CUTS = [(0,), (1,), (2,), (3,), (0, 1), (0, 2), (0, 3)]


def require(condition, message):
    if not condition:
        raise SystemExit("CHECK FAILED: " + message)


def tensors(n, f):
    """Squared amplitudes of the two states. Site 4 holds the branch label."""
    p = max(Q(0), (3*f - 1)/2)
    q = (1 - p)/3
    hard, easy = {}, {}
    if p:
        hard["z", "z", "z", 0] = easy["z", "z", "z", 0] = p
    easy["c", "c", "c", 1] = q
    for i in range(n):
        hard[("u", i), ("u", i), "u0", 1] = q/n
        hard[("v", i), "v0", ("v", i), 2] = q/n
        hard["w0", ("w", i), ("w", i), 3] = q/n
        easy[("g", i), ("g", i), ("g", i), 2] = q/n
        easy[("k", i), ("k", i), ("k", i), 3] = q/n
    return p, q, easy, hard


def spectrum(tensor, cut):
    """Nonzero spectrum from the constant rectangles of the flattening."""
    require(sum(tensor.values()) == 1, "norm")
    rows, cols, value = defaultdict(set), defaultdict(set), {}
    for w, a2 in tensor.items():
        r = tuple(w[i] for i in cut)
        c = tuple(w[i] for i in range(4) if i not in cut)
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
                and all(value[i, j] == value[r, c] for i in rs for j in cs), "rectangle")
        out[value[r, c]*len(rs)*len(cs)] += 1
        todo -= rs
    return out


if __name__ == "__main__":
    for n in (2, 4, 8, 20):
        bounds = []
        for f in (Q(1, 10), Q(1, 3), Q(1, 2), Q(99, 100)):
            p, q, easy, hard = tensors(n, f)
            for cut in CUTS:
                want = Counter({q: 3} if cut == (3,) else {q: 1})
                if cut != (3,):
                    want[q/n] += 2*n
                if p:
                    want[p] += 1
                require(spectrum(easy, cut) == want == spectrum(hard, cut), f"n={n} f={f} {cut}")
            require(p + q >= f, "two products suffice")
            least = next(r for r in range(n + 1) if 3*q*(1 - Q(r, n)) <= 1 - f)
            require(least == ceil(n*(f - p)/(1 - p)), "rank bound")
            bounds.append(least)
        dims = [len({w[s] for w in hard}) for s in range(4)]
        require(dims == [2*n + 2]*3 + [4], "local dimensions")
        print(f"n={n}: 7 cuts equal at f=1/10,1/3,1/2,99/100; local dimensions {dims}; "
              f"lower bounds {bounds}; at most two terms for the other state")
    # Control: put two pairs on the same two sites.
    p, q, easy, hard = tensors(4, Q(99, 100))
    bad = {(w if w[3] != 2 else (w[0], w[2], w[1], 2)): v for w, v in hard.items()}
    failed = [c for c in CUTS if spectrum(bad, c) != spectrum(easy, c)]
    require(failed == [(1,), (2,), (0, 1), (0, 2)], "control")
    print("control pair 12 used twice rejected: spectra differ on 4 cuts")
    print("PASS")
