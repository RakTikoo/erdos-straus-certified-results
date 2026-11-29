# Cycle 1029 scoping verification — exact arithmetic on the FILED
# Cycle 1027 rows only (cycle1027/ogfpm2/ogfpm2_rows.json).
# NOT a census, NOT a re-run of the Cycle 1027 measurement: it
# checks (i) the filed ratio strings against the framework
# formula, (ii) the s = 1 two-value count's ratio formula
# ((l-1)/(4*m0*gcd(u,h))) on every filed pair whose reduced
# multiset (relative to a containing instance) has exactly one
# nonzero reduced log, (iii) the six smaller-subgroup instances'
# coverage table as filed, (iv) the constant ratio 1/2 on the
# (19, {+-1}) and (19, {1}) instance classes.
# Exact integer / Fraction arithmetic only. No floats anywhere.
import json
from fractions import Fraction
from math import gcd

ROWS = json.load(open('cycle1027/ogfpm2/ogfpm2_rows.json'))
assert len(ROWS) == 12216, len(ROWS)

# smallest primitive roots (PREREG-pinned bases): 11 -> 2,
# 19 -> 2, 23 -> 3, 31 -> 3. Only 19 and 31 are used below,
# but the tables are built for all four l in the rows.
def prim_root(l):
    for g in range(2, l):
        seen = set()
        x = 1
        for _ in range(l - 1):
            x = x * g % l
            seen.add(x)
        if len(seen) == l - 1:
            return g
    raise AssertionError

LOG = {}
for l in (11, 19, 23, 31):
    g = prim_root(l)
    tab = {}
    x = 1
    for e in range(l - 1):
        tab[x] = e
        x = x * g % l
    assert len(tab) == l - 1
    LOG[l] = tab

# (i) filed ratio == (l-1) * R / (2 * m * 4^k) on every row;
# k consistent with the factor list.
for r in ROWS:
    assert r['k'] == len(r['factors']) == len(r['residues'])
    expect = Fraction(r['l'] - 1) * r['R'] / (2 * r['m'] * 4 ** r['k'])
    assert Fraction(r['ratio']) == expect, r
print('(i) ratio formula: all 12,216 filed rows agree')

INSTANCES = [  # (l, h, m0, filed coverage, filed max covered ratio)
    (19, 6, 3, 223, Fraction(3, 4)),
    (19, 3, 6, 199, Fraction(3, 4)),
    (31, 10, 3, 141, Fraction(15, 16)),
    (31, 5, 6, 120, Fraction(15, 16)),
    (19, 2, 9, 37, Fraction(1, 2)),
    (19, 1, 18, 34, Fraction(1, 2)),
]

def reduced(r, m0, h):
    # reduced logs f_i in Z/h for pair r relative to instance
    # (l, H_0) of index m0; None if some residue is outside H_0.
    out = []
    for res in r['residues']:
        e = LOG[r['l']][res]
        if e % m0 != 0:
            return None
        out.append((e // m0) % h)
    return out

# (ii) the s = 1 formula on every (row, instance) with exactly
# one nonzero reduced log: R = 4^k / 2, m = m0 * gcd(u, h),
# ratio = (l-1) / (4 * m0 * gcd(u, h)).
s1_seen = 0
s1_kill_realised = {}   # instance -> # exceptional pairs at ratio h/4
for (l, h, m0, _cov, _mx) in INSTANCES:
    s1_kill_realised[(l, h)] = 0
    for r in ROWS:
        if r['l'] != l:
            continue
        f = reduced(r, m0, h)
        if f is None:
            continue
        nz = [u for u in f if u != 0]
        if len(nz) != 1:
            continue
        u = nz[0]
        gu = gcd(u, h)
        assert 2 * r['R'] == 4 ** r['k'], r
        assert r['m'] == m0 * gu, r
        assert Fraction(r['ratio']) == Fraction(l - 1, 4 * m0 * gu), r
        s1_seen += 1
        if gu == 1:
            assert Fraction(r['ratio']) == Fraction(h, 4), r
            s1_kill_realised[(l, h)] += 1
print('(ii) s=1 formula verified on', s1_seen, '(row, instance) pairs, 0 failures')
print('     s=1 generator-shape pairs realised among exceptional primes, by instance:',
      {k: v for k, v in s1_kill_realised.items()})

# (iii) reproduce the six coverage lines from the rows.
for (l, h, m0, cov_filed, max_filed) in INSTANCES:
    cov = []
    for r in ROWS:
        if r['l'] != l:
            continue
        if reduced(r, m0, h) is None:
            continue
        if Fraction(r['ratio']) < 1:
            cov.append(Fraction(r['ratio']))
    assert len(cov) == cov_filed, (l, h, len(cov), cov_filed)
    assert max(cov) == max_filed, (l, h, max(cov), max_filed)
    print(f'(iii) instance (l={l}, |H0|={h}): coverage {len(cov)}, max covered ratio {max(cov)} — matches filed')

# (iv) constant ratio 1/2 on the two smallest l = 19 classes.
n_pm = n_triv = 0
for r in ROWS:
    if r['l'] != 19:
        continue
    if reduced(r, 9, 2) is not None:
        assert Fraction(r['ratio']) == Fraction(1, 2), r
        n_pm += 1
    if reduced(r, 18, 1) is not None:
        assert Fraction(r['ratio']) == Fraction(1, 2), r
        assert r['R'] == 4 ** r['k'] and r['m'] == 18, r
        n_triv += 1
print(f'(iv) (19, {{+-1}}): ratio exactly 1/2 on all {n_pm} in-class exceptional pairs;')
print(f'     (19, {{1}}): ratio exactly 1/2, R = 4^k, m = 18 on all {n_triv} in-class exceptional pairs')
print('ALL CHECKS PASS')
