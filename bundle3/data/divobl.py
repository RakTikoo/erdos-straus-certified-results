#!/usr/bin/env python3
"""(DIV-OBL) measurement — Cycle 1037 target 2.

Registration: cycle1037/divobl/PREREG.md, frozen before this
script was written (SHA-256
253bbf3ea797fa20c0f39c4e3804c32f53e40e82e01c5e48237d9bec162e4af6).

Computes, exactly (integer arithmetic only), the full
divisor-residue image of K_c for the B5 population at the
canonical (c, branch) from the Stage R table (Part A) and
across C59 (Part B), and tests the F1/F2 divisor-existence
obligations of Cycle 1036 against the whole image.
Controls (C0)-(C5) per the PREREG; any control failure
raises and stops the run (reported, not repaired silently).
"""
import csv
import json
import os
import sys
from fractions import Fraction
from math import gcd, isqrt

ROOT = "/home/hatch/workspace/erdos-straus-pilot"
TABLE = ROOT + "/cycle1036/stageR/witness_table_b5.csv"
OUTDIR = ROOT + "/cycle1037/divobl"
C59 = [3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59]
SIEVE_MAX = 400000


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


def brute_image_and_H(K, c):
    """Independent path (C4): enumerate ALL divisors of K by
    trial division; image = their residues; H = closure under
    all unit divisor residues."""
    divs = []
    for d in range(1, isqrt(K) + 1):
        if K % d == 0:
            divs.append(d)
            if d != K // d:
                divs.append(K // d)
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


def reconstruct_triple(n, c, branch, d1, d2, K):
    """Stage R freeze construction (cycle1036/stageR/
    STAGE_R_FREEZE.md sec.2), for control (C2)."""
    if branch == 1:
        assert (d1 + d2) % c == 0
        a = (d1 + d2) // c
        sigma = (K // d1) * a
        assert c * sigma > K
        t = c * sigma - K
        assert (n * sigma * K) % t == 0
        return (K, sigma * n, (n * sigma * K) // t)
    u = n * d1
    v = d2
    num = (u + v) * n * K
    den = u * v * c
    assert num % den == 0
    delta = num // den
    return (K, delta * u, delta * v)


def main():
    spf = build_spf(SIEVE_MAX)
    with open(TABLE) as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("n", "exceptional", "es_c", "es_branch",
                  "es_d1", "es_d2", "K"):
            r[k] = int(r[k])

    # (C0) population
    if len(rows) != 14375:
        fail("C0 rows %d" % len(rows))
    if sum(r["exceptional"] for r in rows) != 3054:
        fail("C0 exceptional count")
    for r in rows:
        if r["es_c"] not in C59:
            fail("C0 es_c %d not in C59 (n=%d)" % (r["es_c"], r["n"]))
        if (r["n"] + r["es_c"]) % 4 != 0:
            fail("C0 (n+c) mod 4 (n=%d)" % r["n"])
        if (r["n"] + r["es_c"]) // 4 != r["K"]:
            fail("C0 K mismatch (n=%d)" % r["n"])

    # (C1) recorded-certificate agreement, every row
    for r in rows:
        n, c, b = r["n"], r["es_c"], r["es_branch"]
        d1, d2, K = r["es_d1"], r["es_d2"], r["K"]
        if K % d1 != 0 or K % d2 != 0:
            fail("C1 d1/d2 do not divide K (n=%d)" % n)
        if b == 1 and (d1 + d2) % c != 0:
            fail("C1 branch-1 congruence (n=%d)" % n)
        if b == 2 and (n * d1 + d2) % c != 0:
            fail("C1 branch-2 congruence (n=%d)" % n)

    # (C2) identity-gate sample: every 500th row (28 rows)
    sample_idx = list(range(499, len(rows), 500))
    if len(sample_idx) != 28:
        fail("C2 sample size %d" % len(sample_idx))
    for i in sample_idx:
        r = rows[i]
        x, y, z = reconstruct_triple(r["n"], r["es_c"],
                                     r["es_branch"], r["es_d1"],
                                     r["es_d2"], r["K"])
        if min(x, y, z) <= 0:
            fail("C2 nonpositive denominator (n=%d)" % r["n"])
        s = Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
        if s != Fraction(4, r["n"]):
            fail("C2 identity gate (n=%d)" % r["n"])

    canon_rows = []
    failures = []
    sweep_rows = []
    # aggregates
    agg = {
        "exc": {"canon_obl": 0, "either_canon": 0, "either_anyc": 0,
                "total": 0},
        "nonexc": {"canon_obl": 0, "either_canon": 0,
                   "either_anyc": 0, "total": 0},
    }
    fail_split = {"exc": {"H": 0, "B": 0}, "nonexc": {"H": 0, "B": 0}}
    sat_but_proper = {"exc": 0, "nonexc": 0}
    sat_total = {"exc": 0, "nonexc": 0}
    canon_split = {"obl1_only": 0, "obl2_only": 0, "both": 0,
                   "neither": 0}
    perc = {c: {"obl1_exc": 0, "obl2_exc": 0, "obl1_nonexc": 0,
                "obl2_nonexc": 0} for c in C59}
    c4_pairs_done = 0

    progress_path = OUTDIR + "/progress.json"
    for idx, r in enumerate(rows):
        n = r["n"]
        exc = r["exceptional"] == 1
        pop = "exc" if exc else "nonexc"
        agg[pop]["total"] += 1
        c0 = r["es_c"]
        b = r["es_branch"]

        # ---- Part A: canonical c ----
        fac = factorise(r["K"], spf)
        img = box_image(fac, c0)
        i1 = {x for x in img if gcd(x, c0) == 1}
        gens = [q % c0 for (q, a) in fac if gcd(q, c0) == 1]
        H = subgroup_generated(gens, c0)
        if not i1 <= H:
            fail("C5 I1 not subset of H (n=%d, canonical)" % n)
        t1 = (-1) % c0
        t2 = (-n) % c0
        obl1 = t1 in img
        obl2 = t2 in img
        canon_ok = obl1 if b == 1 else obl2
        # (C3) recorded-witness consistency
        if r["es_d1"] == 1 and not canon_ok:
            fail("C3 d1=1 row with unsatisfiable canonical "
                 "obligation (n=%d)" % n)
        if obl1 and obl2:
            canon_split["both"] += 1
        elif obl1:
            canon_split["obl1_only"] += 1
        elif obl2:
            canon_split["obl2_only"] += 1
        else:
            canon_split["neither"] += 1
        if canon_ok:
            agg[pop]["canon_obl"] += 1
            sat_total[pop] += 1
            if i1 != H:
                sat_but_proper[pop] += 1
        if obl1 or obl2:
            agg[pop]["either_canon"] += 1
        ftype = ""
        if not canon_ok:
            target = t1 if b == 1 else t2
            ftype = "B" if target in H else "H"
            fail_split[pop][ftype] += 1
            failures.append({
                "n": n, "exceptional": exc, "c": c0, "branch": b,
                "d1": r["es_d1"], "d2": r["es_d2"], "K": r["K"],
                "factorisation": [[q, a] for (q, a) in fac],
                "factor_residues": [q % c0 for (q, a) in fac],
                "H": sorted(H), "I1": sorted(i1),
                "target": target, "fail_type": ftype,
            })
        # (C4) Part A sample: every 500th row
        if idx in sample_idx:
            bimg, bH = brute_image_and_H(r["K"], c0)
            if bimg != img or bH != H:
                fail("C4 Part A disagreement (n=%d)" % n)
            c4_pairs_done += 1
        canon_rows.append([n, int(exc), c0, b, r["es_d1"],
                           r["es_d2"], r["K"], int(obl1),
                           int(obl2), int(canon_ok), len(img),
                           len(i1), len(H), int(i1 == H), ftype])

        # ---- Part B: sweep over C59 ----
        srow = [n, int(exc)]
        anyc = False
        for ci, c in enumerate(C59):
            Kc = (n + c) // 4
            fac_c = factorise(Kc, spf)
            img_c = box_image(fac_c, c)
            i1_c = {x for x in img_c if gcd(x, c) == 1}
            gens_c = [q % c for (q, a) in fac_c if gcd(q, c) == 1]
            H_c = subgroup_generated(gens_c, c)
            if not i1_c <= H_c:
                fail("C5 I1 not subset of H (n=%d, c=%d)" % (n, c))
            o1 = ((-1) % c) in img_c
            o2 = ((-n) % c) in img_c
            srow.append(int(o1))
            srow.append(int(o2))
            if o1:
                perc[c]["obl1_" + pop] += 1
            if o2:
                perc[c]["obl2_" + pop] += 1
            if o1 or o2:
                anyc = True
            # (C4) Part B sample: every 500th pair, row-major
            pair_ord = idx * len(C59) + ci + 1
            if pair_ord % 500 == 0:
                bimg, bH = brute_image_and_H(Kc, c)
                if bimg != img_c or bH != H_c:
                    fail("C4 Part B disagreement (n=%d, c=%d)"
                         % (n, c))
                c4_pairs_done += 1
        if anyc:
            agg[pop]["either_anyc"] += 1
        sweep_rows.append(srow)

        if (idx + 1) % 1000 == 0:
            with open(progress_path, "w") as f:
                json.dump({"rows_done": idx + 1}, f)
                f.flush()
                os.fsync(f.fileno())

    results = {
        "controls": {"C0": "PASS", "C1": "PASS", "C2": "PASS",
                     "C3": "PASS", "C4": "PASS",
                     "C5": "PASS",
                     "C4_pairs_checked": c4_pairs_done},
        "Q1": agg,
        "canon_obl_split_allrows": canon_split,
        "failure_split": fail_split,
        "satisfiable_but_I1_proper_subset_of_H": sat_but_proper,
        "satisfiable_total": sat_total,
        "per_c_sweep_counts": {str(c): perc[c] for c in C59},
        "n_failures": len(failures),
    }

    def atomic_write(path, data_bytes):
        tmp = path + ".tmp"
        with open(tmp, "wb") as f:
            f.write(data_bytes)
            f.flush()
            os.fsync(f.fileno())
        os.rename(tmp, path)

    atomic_write(OUTDIR + "/divobl_results.json",
                 (json.dumps(results, indent=1) + "\n").encode())
    atomic_write(OUTDIR + "/failures.json",
                 (json.dumps(failures, indent=1) + "\n").encode())

    hdr = ["n", "exceptional", "c", "branch", "d1", "d2", "K",
           "obl1_canon", "obl2_canon", "canon_obl_ok", "img_size",
           "i1_size", "h_size", "i1_eq_h", "fail_type"]
    lines = [",".join(hdr)]
    for row in canon_rows:
        lines.append(",".join(str(x) for x in row))
    atomic_write(OUTDIR + "/canonical_rows.csv",
                 ("\n".join(lines) + "\n").encode())

    shdr = ["n", "exceptional"]
    for c in C59:
        shdr.append("obl1_%d" % c)
        shdr.append("obl2_%d" % c)
    lines = [",".join(shdr)]
    for row in sweep_rows:
        lines.append(",".join(str(x) for x in row))
    atomic_write(OUTDIR + "/sweep_rows.csv",
                 ("\n".join(lines) + "\n").encode())

    print("DONE")
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    sys.exit(main())
