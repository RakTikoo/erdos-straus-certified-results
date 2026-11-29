#!/usr/bin/env python3
"""
Cycle 1027, (OGF-PM2) promotion measurement. Registered in
cycle1027/ogfpm2/PREREG.md (frozen 2026-11-29T04:56Z, SHA-256
d45e0bb873ffd799b7583d678737b3e95c22aa92d2ed72c2e2b963cf6ce5b4c5)
BEFORE this script was written. Exact integer/Fraction arithmetic
only on every claim path. Deterministic; progress checkpoint per
block of 500 tested primes to an fsynced JSON; outputs written
atomically.

For every prime n = 1 (mod 24), n <= 1,521,937, and every
l in {11, 19, 23, 31} it computes, by two independent paths:
  Path A (multiplicative): subset products mod l -> R_A;
    H_0 by closure generation from the residues; m_A = index.
  Path B (logs + reduced filter, Cycle 1024 type): subset sums
    of f_i = e_i / m over Z/h -> R_B; m_B = gcd of logs.
Controls (P0)-(P4) are as frozen in the PREREG; the deliverable
is the proper-subgroup coverage table over the 3,054 exceptional
primes plus the full per-pair rows for those primes.
"""
import csv, json, os, sys
from fractions import Fraction
from math import gcd

X = 1521937
LS = (11, 19, 23, 31)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "ogfpm2_results.json")
ROWS = os.path.join(HERE, "ogfpm2_rows.json")
PROG = OUT + ".progress"
CSV_PATH = os.path.join(HERE, "..", "..", "wild6", "data",
                        "b5_data_reached.csv")


def sieve_spf(limit):
    spf = list(range(limit + 1))
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == i:
            step = i
            start = i * i
            for j in range(start, limit + 1, step):
                if spf[j] == j:
                    spf[j] = i
    return spf


def factorise(K, spf):
    """Return (distinct primes list, {q: exponent})."""
    fac = {}
    while K > 1:
        p = spf[K]
        fac[p] = fac.get(p, 0) + 1
        K //= p
    return sorted(fac), fac


def primitive_root(l):
    phi = l - 1
    # factorise phi by trial division (phi <= 30)
    fac = {}
    t = phi
    d = 2
    while d * d <= t:
        while t % d == 0:
            fac[d] = fac.get(d, 0) + 1
            t //= d
        d += 1
    if t > 1:
        fac[t] = fac.get(t, 0) + 1
    primes = list(fac)
    g = 2
    while True:
        if all(pow(g, phi // p, l) != 1 for p in primes):
            return g
        g += 1


def log_table(l, g):
    tab = {}
    v = 1
    for e in range(l - 1):
        tab[v] = e
        v = (v * g) % l
    return tab


def subgroup_generated(residues, l):
    """Smallest subgroup of (Z/l)x containing residues, by closure."""
    H = {1}
    frontier = {1}
    gens = set(residues)
    while frontier:
        new = set()
        for a in frontier:
            for b in gens:
                c = (a * b) % l
                if c not in H:
                    H.add(c)
                    new.add(c)
        frontier = new
    return H


def pair_stats(n, l, spf, LOG):
    """All quantities for one (n, l) pair, both paths."""
    K = (n + l) // 4
    qs, fac = factorise(K, spf)
    # (P1) reconstruction + l does not divide K
    rec = 1
    for q in qs:
        rec *= q ** fac[q]
    assert rec == K
    assert K % l != 0
    residues = [q % l for q in qs]
    assert all(r != 0 for r in residues)
    k = len(qs)
    # Legendre symbol (n/l) via Euler criterion, exact
    leg = 1 if pow(n, (l - 1) // 2, l) == 1 else -1
    # ---- Path A: subset products mod l
    counts = {1: 1}
    for r in residues:
        nc = dict(counts)
        for v, c in counts.items():
            nv = (v * r) % l
            nc[nv] = nc.get(nv, 0) + c
        counts = nc
    R_A = sum(c * c for c in counts.values())
    H = subgroup_generated(residues, l)
    h_A = len(H)
    m_A = (l - 1) // h_A
    # ---- Path B: logs + reduced filter
    es = [LOG[r] for r in residues]
    m_B = l - 1
    for e in es:
        m_B = gcd(m_B, e)
    h_B = (l - 1) // m_B
    fs = [e // m_B for e in es]
    d = [0] * h_B
    d[0] = 1
    for f in fs:
        nd = list(d)
        for s in range(h_B):
            nd[(s + f) % h_B] += d[s]
        d = nd
    R_B = sum(c * c for c in d)
    # agreement (P3)
    assert R_A == R_B and m_A == m_B and h_A == h_B, \
        (n, l, R_A, R_B, m_A, m_B, h_A, h_B)
    R = R_A
    m = m_A
    ratio = Fraction((l - 1) * R, 2 * m * 4 ** k)
    return {"n": n, "l": l, "K": K, "k": k,
            "factors": qs, "residues": residues,
            "legendre_n_l": leg, "m": m, "h": h_A,
            "R": R, "ratio": ratio}


def main():
    spf = sieve_spf(X)
    logs = {}
    for l in LS:
        g = primitive_root(l)
        logs[l] = log_table(l, g)
    # population + exceptional set (P0)
    csv_rows = {}
    with open(CSV_PATH, newline="") as fh:
        for row in csv.DictReader(fh):
            csv_rows[int(row["n"])] = row
    exceptional = {n for n, r in csv_rows.items()
                   if int(r["first_good_p"]) == 0}
    tested = []
    for n in range(73, X + 1):
        if spf[n] == n and n % 24 == 1:
            tested.append(n)
    assert len(tested) == 14375, len(tested)
    assert len(csv_rows) == 14375, len(csv_rows)
    assert len(exceptional) == 3054, len(exceptional)
    assert all(n in csv_rows for n in tested)
    tested_set = set(tested)
    assert exceptional <= tested_set

    # full-population pass at all four l (needed for (P2) census
    # control and the (n/l) = -1 counts); exceptional rows kept.
    neg_counts = {l: 0 for l in LS}
    pm1_members = {l: [] for l in LS}
    two_divides = {l: True for l in LS}
    exc_rows = []
    block = 0
    for n in tested:
        is_exc = n in exceptional
        for l in LS:
            st = pair_stats(n, l, spf, logs[l])
            if st["legendre_n_l"] == -1:
                neg_counts[l] += 1
                # (OGF-PM1) +-1 class grammar (Cycle 1026)
                res = st["residues"]
                if all(r == 1 or r == l - 1 for r in res) \
                        and any(r == l - 1 for r in res):
                    pm1_members[l].append(st)
            if 2 not in st["factors"]:
                two_divides[l] = False
            if is_exc:
                exc_rows.append(st)
        block += 1
        if block % 500 == 0:
            with open(PROG, "w") as fh:
                json.dump({"tested": block, "last_n": n}, fh)
                fh.flush()
                os.fsync(fh.fileno())

    # (P2) census reproduction checks
    assert neg_counts == {11: 7226, 19: 7229, 23: 7206, 31: 7241}, \
        neg_counts
    assert len(pm1_members[11]) == 0
    assert len(pm1_members[23]) == 0 and len(pm1_members[31]) == 0
    assert two_divides[23] and two_divides[31]
    m19 = pm1_members[19]
    assert len(m19) == 201, len(m19)
    assert all(st["ratio"] == Fraction(1, 2) for st in m19)
    assert all(st["n"] not in exceptional for st in m19)

    # (P4) structural falsifier over the exceptional rows
    p4_hits = [st for st in exc_rows
               if st["legendre_n_l"] == -1 and st["ratio"] < 1]
    assert not p4_hits, p4_hits[:5]

    # deliverable: proper-subgroup coverage table.
    # Subgroups of (Z/l)x are unique per order h | l-1; an
    # instance is (l, h) with h < l-1 (proper). A prime is
    # covered iff its own H_0 order divides h (H_0(n,l) <= the
    # unique subgroup of order h) and ratio < 1.
    def divisors(v):
        return [d for d in range(1, v + 1) if v % d == 0]
    instances = []
    own_dist = {}
    full_group_context = {}
    for l in LS:
        rows_l = [st for st in exc_rows if st["l"] == l]
        lt1 = [st for st in rows_l if st["ratio"] < 1]
        full_group_context[l] = {
            "exceptional_pairs": len(rows_l),
            "ratio_lt1": len(lt1),
            "ratio_lt1_legendre_plus1": sum(
                1 for st in lt1 if st["legendre_n_l"] == 1),
            "ratio_lt1_legendre_minus1": sum(
                1 for st in lt1 if st["legendre_n_l"] == -1)}
        for st in rows_l:
            key = (l, st["h"])
            own_dist[key] = own_dist.get(key, 0) + 1
        for h in divisors(l - 1):
            if h == l - 1:
                continue
            covered = [st for st in lt1 if h % st["h"] == 0]
            if covered:
                instances.append({
                    "l": l, "H0_order": h,
                    "H0_index": (l - 1) // h,
                    "coverage": len(covered),
                    "max_ratio_covered": str(max(
                        st["ratio"] for st in covered)),
                    "covered_legendre_plus1": sum(
                        1 for st in covered
                        if st["legendre_n_l"] == 1),
                    "covered_legendre_minus1": sum(
                        1 for st in covered
                        if st["legendre_n_l"] == -1),
                    "covered_primes": sorted(
                        st["n"] for st in covered)})
    instances.sort(key=lambda d: (-d["coverage"], d["l"],
                                  d["H0_order"]))

    out = {
        "X": X, "population_tested": len(tested),
        "exceptional": len(exceptional),
        "controls": {
            "P0": "PASS (14375 tested / 14375 CSV rows / "
                  "3054 exceptional)",
            "P1": "PASS (factorisation reconstructed and "
                  "l does not divide K on every computed pair)",
            "P2": "PASS (neg counts %s; PM1 members "
                  "{11: 0, 19: 201 all ratio 1/2, zero "
                  "exceptional overlap, 23: 0, 31: 0}; "
                  "2 | K_l on every pair at l = 23, 31)"
                  % {str(a): b for a, b in neg_counts.items()},
            "P3": "PASS (paths A/B agree on R, m, h on "
                  "every computed pair, 0 disagreements)",
            "P4": "PASS (0 hits: no exceptional prime with "
                  "(n/l) = -1 has formal ratio < 1)"},
        "full_group_context": {
            str(a): b for a, b in full_group_context.items()},
        "own_subgroup_distribution": {
            "%d,%d" % (a, b): c for (a, b), c in
            sorted(own_dist.items())},
        "instances": instances,
    }
    tmp = OUT + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(out, fh, indent=1)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, OUT)

    rows_out = [{"n": st["n"], "l": st["l"], "k": st["k"],
                 "factors": st["factors"],
                 "residues": st["residues"],
                 "legendre_n_l": st["legendre_n_l"],
                 "m": st["m"], "h": st["h"], "R": st["R"],
                 "ratio": str(st["ratio"])} for st in exc_rows]
    tmp = ROWS + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(rows_out, fh, indent=1)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, ROWS)
    if os.path.exists(PROG):
        os.remove(PROG)
    print(json.dumps({a: b for a, b in out.items()
                      if a != "instances"}, indent=1))
    print("instances:", len(instances))
    for inst in instances:
        print({a: b for a, b in inst.items()
               if a != "covered_primes"})


if __name__ == "__main__":
    main()
