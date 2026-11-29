#!/usr/bin/env python3
"""Seven-primes extension of the (DIV-OBL) measurement —
Cycle 1039 target 2.

Registration: cycle1039/seven/PREREG.md, frozen before this
script was written (SHA-256
fb030fa7b8d74390ff76fbc599312f3c06d75778f6cedf68d4a526ea04448c4c).

Part A: for the 7 exceptional primes with no satisfiable
F1/F2 d1 = 1 obligation at any c in C59 (Cycle 1037), compute
the full divisor-residue image of K_c at every c in
CEXT = {59 < c <= 199, c = 3 (mod 4)} and test OBL1/OBL2.
Part B: at each prime's canonical c, enumerate all divisor
pairs (d1, d2) with d1 > 1 and test the full Thm 2.3 pair
construction of the Stage R freeze (P4 + branch requirements
+ exact identity gate).
Controls (E0)-(E8) per the PREREG; any control failure raises
and stops the run (reported, not repaired silently).
Exact integer arithmetic only.
"""
import csv
import json
import os
import sys
from fractions import Fraction
from math import gcd, isqrt

ROOT = "/home/hatch/workspace/erdos-straus-pilot"
TABLE = ROOT + "/cycle1036/stageR/witness_table_b5.csv"
SWEEP1037 = ROOT + "/cycle1037/divobl/sweep_rows.csv"
CANON1037 = ROOT + "/cycle1037/divobl/canonical_rows.csv"
FAIL1037 = ROOT + "/cycle1037/divobl/failures.json"
OUTDIR = ROOT + "/cycle1039/seven"
C59 = [3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59]
CEXT = [c for c in range(63, 200) if c % 4 == 3]
SIEVE_MAX = 400000
SEVEN = [2521, 21841, 436801, 496609, 695689, 944329, 1430641]
FILED = {
    2521: (23, 1, 2, 159, 636),
    21841: (11, 1, 9, 607, 5463),
    436801: (31, 2, 11, 34, 109208),
    496609: (51, 1, 19, 1307, 124165),
    695689: (19, 2, 17, 787, 173927),
    944329: (47, 1, 2, 327, 236094),
    1430641: (11, 2, 51, 1, 357663),
}
SAMPLE_IDX = [0, 5, 10, 15, 20, 25, 30, 34]


def fail(msg):
    raise AssertionError("CONTROL FAILURE: " + msg)


def build_spf(n):
    spf = list(range(n + 1))
    for i in range(2, isqrt(n) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def factorise(K, spf):
    fac = []
    while K > 1:
        q = spf[K]
        a = 0
        while K % q == 0:
            K //= q
            a += 1
        fac.append((q, a))
    return fac


def divisors_from_fac(fac):
    divs = [1]
    for (q, a) in fac:
        powers = [q ** e for e in range(a + 1)]
        divs = [d * p for d in divs for p in powers]
    return sorted(divs)


def box_image(fac, c):
    img = {1 % c}
    for (q, a) in fac:
        r = q % c
        powers = []
        cur = 1 % c
        for _ in range(a + 1):
            powers.append(cur)
            cur = (cur * r) % c
        img = {(x * p) % c for x in img for p in powers}
    return img


def subgroup_generated(gens, c):
    H = {1 % c}
    for g in gens:
        new = set(H)
        cur = set(H)
        while True:
            nxt = {(x * g) % c for x in cur}
            if nxt <= new:
                break
            new |= nxt
            cur = nxt
        H = new
    return H


def image_and_H(fac, c):
    img = box_image(fac, c)
    i1 = {x for x in img if gcd(x, c) == 1}
    gens = [q % c for (q, a) in fac if gcd(q, c) == 1]
    H = subgroup_generated(gens, c)
    return img, i1, H


def brute_divisors(K):
    divs = []
    for d in range(1, isqrt(K) + 1):
        if K % d == 0:
            divs.append(d)
            if d != K // d:
                divs.append(K // d)
    return sorted(divs)


def brute_image_and_H(K, c):
    divs = brute_divisors(K)
    img = {d % c for d in divs}
    unit_res = {d % c for d in divs if gcd(d % c, c) == 1}
    H = {1 % c}
    changed = True
    while changed:
        changed = False
        for r in unit_res:
            nxt = {(x * r) % c for x in H}
            if not nxt <= H:
                H |= nxt
                changed = True
    return img, H


def gate_ok(n, triple):
    x, y, z = triple
    if min(x, y, z) <= 0:
        return False
    s = Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
    return s == Fraction(4, n)


def construct_d1eq1(n, c, branch, d2, K):
    """Stage R / Stage V d1 = 1 construction (E5)."""
    if branch == 1:
        assert (1 + d2) % c == 0
        a = (1 + d2) // c
        sigma = K * a
        assert c * sigma > K
        t = c * sigma - K
        assert t == d2 * K
        return (K, sigma * n, (n * sigma * K) // t)
    assert (n + d2) % c == 0
    tau = (n + d2) // c
    assert K % d2 == 0
    delta = tau * (K // d2)
    return (K, delta * n, delta * d2)


def pair_passes(n, c, branch, d1, d2, K):
    """Full Stage R freeze construction for a general pair.
    Returns the triple if every requirement passes, else None."""
    if K % d1 != 0 or K % d2 != 0:
        return None
    if branch == 1:
        if (d1 + d2) % c != 0:
            return None
        a = (d1 + d2) // c
        sigma = (K // d1) * a
        if not c * sigma > K:
            return None
        t = c * sigma - K
        if (n * sigma * K) % t != 0:
            return None
        triple = (K, sigma * n, (n * sigma * K) // t)
    else:
        if (n * d1 + d2) % c != 0:
            return None
        u = n * d1
        v = d2
        num = (u + v) * n * K
        den = u * v * c
        if num % den != 0:
            return None
        delta = num // den
        triple = (K, delta * u, delta * v)
    if not gate_ok(n, triple):
        return None
    return triple


def main():
    if len(CEXT) != 35 or CEXT[0] != 63 or CEXT[-1] != 199:
        fail("CEXT shape")
    spf = build_spf(SIEVE_MAX)

    with open(TABLE) as f:
        table = {int(r["n"]): r for r in csv.DictReader(f)}
    with open(SWEEP1037) as f:
        sweep37 = {int(r["n"]): r for r in csv.DictReader(f)}
    with open(CANON1037) as f:
        canon37 = {int(r["n"]): r for r in csv.DictReader(f)}
    with open(FAIL1037) as f:
        fail101 = {rec["n"]: rec for rec in json.load(f)}

    # (E0) filed-data agreement + recorded certificate (P3)/(P4)
    for n in SEVEN:
        r = table[n]
        got = (int(r["es_c"]), int(r["es_branch"]), int(r["es_d1"]),
               int(r["es_d2"]), int(r["K"]))
        if int(r["exceptional"]) != 1:
            fail("E0 exceptional flag (n=%d)" % n)
        if got != FILED[n]:
            fail("E0 filed tuple mismatch (n=%d): %s" % (n, got))
        c0, b, d1, d2, K = FILED[n]
        if K % d1 != 0 or K % d2 != 0:
            fail("E0 P3 (n=%d)" % n)
        if b == 1 and (d1 + d2) % c0 != 0:
            fail("E0 P4 branch 1 (n=%d)" % n)
        if b == 2 and (n * d1 + d2) % c0 != 0:
            fail("E0 P4 branch 2 (n=%d)" % n)

    e3_pairs = 0
    ext_rows = []
    part_a = {}
    part_b = {}

    for n in SEVEN:
        c0, b0, d1rec, d2rec, K0 = FILED[n]

        # (E1) C59 reproduction + canonical values, before scoring
        srow = sweep37[n]
        for c in C59:
            Kc = (n + c) // 4
            fac = factorise(Kc, spf)
            img, i1, H = image_and_H(fac, c)
            if not i1 <= H:
                fail("E4 I1 not subset of H (n=%d, c=%d)" % (n, c))
            o1 = ((-1) % c) in img
            o2 = ((-n) % c) in img
            if o1 != (srow["obl1_%d" % c] == "1"):
                fail("E1 obl1 mismatch (n=%d, c=%d)" % (n, c))
            if o2 != (srow["obl2_%d" % c] == "1"):
                fail("E1 obl2 mismatch (n=%d, c=%d)" % (n, c))
        crow = canon37[n]
        fac0 = factorise(K0, spf)
        img0, i10, H0 = image_and_H(fac0, c0)
        if not i10 <= H0:
            fail("E4 I1 not subset of H (n=%d, canonical)" % n)
        o1_0 = ((-1) % c0) in img0
        o2_0 = ((-n) % c0) in img0
        if o1_0 != (crow["obl1_canon"] == "1"):
            fail("E1 canonical obl1 (n=%d)" % n)
        if o2_0 != (crow["obl2_canon"] == "1"):
            fail("E1 canonical obl2 (n=%d)" % n)
        canon_ok = o1_0 if b0 == 1 else o2_0
        if canon_ok or crow["canon_obl_ok"] != "0":
            fail("E1 canonical obligation must fail (n=%d)" % n)
        target0 = ((-1) % c0) if b0 == 1 else ((-n) % c0)
        ftype = "B" if target0 in H0 else "H"
        if ftype != crow["fail_type"] or ftype != "B":
            fail("E1 fail type (n=%d)" % n)

        # (E2) canonical image agreement with failures.json
        rec = fail101[n]
        if sorted(i10) != rec["I1"] or sorted(H0) != rec["H"]:
            fail("E2 canonical image mismatch (n=%d)" % n)
        if rec["target"] != target0 or rec["fail_type"] != "B":
            fail("E2 target/type mismatch (n=%d)" % n)

        # ---- Part A: extension over CEXT ----
        found = []
        for c in CEXT:
            Kc = (n + c) // 4
            fac = factorise(Kc, spf)
            img, i1, H = image_and_H(fac, c)
            if not i1 <= H:
                fail("E4 I1 not subset of H (n=%d, c=%d)" % (n, c))
            o1 = ((-1) % c) in img
            o2 = ((-n) % c) in img
            divs = divisors_from_fac(fac)
            w1 = None
            w2 = None
            for d in divs:
                if w1 is None and d % c == (-1) % c:
                    w1 = d
                if w2 is None and d % c == (-n) % c:
                    w2 = d
            if (w1 is None) == o1 or (w2 is None) == o2:
                fail("witness/image disagreement (n=%d, c=%d)" % (n, c))
            # (E5) verify every found obligation's d1 = 1 triple
            if o1:
                tr = construct_d1eq1(n, c, 1, w1, Kc)
                if not gate_ok(n, tr):
                    fail("E5 branch-1 gate (n=%d, c=%d)" % (n, c))
                found.append([c, 1, w1])
            if o2:
                tr = construct_d1eq1(n, c, 2, w2, Kc)
                if not gate_ok(n, tr):
                    fail("E5 branch-2 gate (n=%d, c=%d)" % (n, c))
                found.append([c, 2, w2])
            ext_rows.append([n, c, Kc, int(o1), int(o2),
                             "" if w1 is None else w1,
                             "" if w2 is None else w2,
                             len(img), len(i1), len(H),
                             int(i1 == H)])
        part_a[str(n)] = {
            "canonical": {"c": c0, "branch": b0, "d1": d1rec,
                          "d2": d2rec, "K": K0},
            "verdict": "OBLIGATION FOUND" if found else
                       "NONE IN THE EXTENDED RANGE",
            "found": found,
        }

        # (E3) independent path on the registered sample
        sample_cs = [c0] + [CEXT[i] for i in SAMPLE_IDX]
        for c in sample_cs:
            Kc = (n + c) // 4
            fac = factorise(Kc, spf)
            img, i1, H = image_and_H(fac, c)
            bimg, bH = brute_image_and_H(Kc, c)
            if bimg != img or bH != H:
                fail("E3 disagreement (n=%d, c=%d)" % (n, c))
            e3_pairs += 1

        # ---- Part B: d1 > 1 pair forms at canonical c ----
        divs0 = divisors_from_fac(fac0)
        # (E7) divisor cross-check
        if brute_divisors(K0) != divs0:
            fail("E7 divisor mismatch (n=%d)" % n)
        rec_b = {}
        for branch in (1, 2):
            passing = []
            for d1 in divs0:
                if d1 <= 1:
                    continue
                for d2 in divs0:
                    if pair_passes(n, c0, branch, d1, d2, K0) \
                            is not None:
                        passing.append([d1, d2, gcd(d1, d2)])
            d1map = {}
            for (d1, d2, g) in passing:
                e = d1map.setdefault(str(d1), {
                    "n_passing_d2": 0, "smallest_d2": None,
                    "coprime_pair_exists": False})
                e["n_passing_d2"] += 1
                if e["smallest_d2"] is None or d2 < e["smallest_d2"]:
                    e["smallest_d2"] = d2
                if g == 1:
                    e["coprime_pair_exists"] = True
            rec_b["branch_%d" % branch] = {
                "d1pass": d1map,
                "n_passing_pairs": len(passing),
                "passing_pairs": passing,
            }
        # (E6) recorded pair must pass at the canonical branch
        canon_pairs = rec_b["branch_%d" % b0]["passing_pairs"]
        if [d1rec, d2rec, 1] not in canon_pairs:
            fail("E6 recorded pair not passing (n=%d)" % n)
        # (E8) residue-level companion: D1PASS subset of residue set
        for branch in (1, 2):
            if branch == 1:
                resid = {d1 for d1 in divs0
                         if (-d1) % c0 in img0}
            else:
                resid = {d1 for d1 in divs0
                         if (-n * d1) % c0 in img0}
            for d1s in rec_b["branch_%d" % branch]["d1pass"]:
                if int(d1s) not in resid:
                    fail("E8 D1PASS outside residue set "
                         "(n=%d, branch=%d)" % (n, branch))
            rec_b["branch_%d" % branch]["residue_d1_set"] = \
                sorted(d for d in resid if d > 1)
        part_b[str(n)] = rec_b

    results = {
        "controls": {"E0": "PASS", "E1": "PASS", "E2": "PASS",
                     "E3": "PASS", "E4": "PASS", "E5": "PASS",
                     "E6": "PASS", "E7": "PASS", "E8": "PASS",
                     "E3_pairs_checked": e3_pairs},
        "part_a": part_a,
        "part_b_summary": {
            n: {br: {"d1pass": part_b[n][br]["d1pass"],
                     "n_passing_pairs":
                         part_b[n][br]["n_passing_pairs"],
                     "residue_d1_set":
                         part_b[n][br]["residue_d1_set"]}
                for br in ("branch_1", "branch_2")}
            for n in part_b},
    }

    def atomic_write(path, data_bytes):
        tmp = path + ".tmp"
        with open(tmp, "wb") as f:
            f.write(data_bytes)
            f.flush()
            os.fsync(f.fileno())
        os.rename(tmp, path)

    atomic_write(OUTDIR + "/seven_results.json",
                 (json.dumps(results, indent=1) + "\n").encode())
    atomic_write(OUTDIR + "/pairs_b.json",
                 (json.dumps(part_b, indent=1) + "\n").encode())
    hdr = ["n", "c", "K_c", "obl1", "obl2", "witness1", "witness2",
           "img_size", "i1_size", "h_size", "i1_eq_h"]
    lines = [",".join(hdr)]
    for row in ext_rows:
        lines.append(",".join(str(x) for x in row))
    atomic_write(OUTDIR + "/ext_rows.csv",
                 ("\n".join(lines) + "\n").encode())

    print("DONE")
    print(json.dumps(results["controls"], indent=1))
    for n in SEVEN:
        pa = part_a[str(n)]
        print(n, pa["verdict"], "found:", pa["found"])


if __name__ == "__main__":
    sys.exit(main())
