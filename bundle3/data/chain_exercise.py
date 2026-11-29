#!/usr/bin/env python3
"""(DIV-OBL-CHAIN) exercise — Cycle 1038 target 2 corroboration.

Exercises the proved criterion of cycle1038/theory/CHAIN_PROOF.md
against the filed Cycle 1037 test set and the full canonical
population. Exact integer arithmetic only.

Part A (the 101 filed canonical failures, from
cycle1037/divobl/failures.json): recompute I1 by the PREREG
definition (full exponent box over ALL prime factors of K_c,
unit residues kept) and H by subgroup closure; require exact
agreement with the filed I1 and H lists on every record. Then
build the generator chain over the unit factors in the filed
order and exhibit, per failure:
  - j_sat: the first step with I_j a proper subset of H_j
    (must exist; must have I_{j-1} = H_{j-1} and
    a_j < s_j - 1, and every earlier step saturated with
    a_i >= s_i - 1);
  - j_top: the step at which the top-down remainder recursion
    of (CHAIN-REACH)(iii) dies (must exist); at that step
    every reachable remainder's coset coordinate exceeds a_j.

Part B (all 14,375 canonical rows, from
cycle1037/divobl/canonical_rows.csv; factorisations by an
SPF sieve to 400,000, the Cycle 1037 PREREG bound): recompute
the chain per row; cross-check |I1|, |H|, I1 == H and
(target in I1) == canon_obl_ok against the filed CSV on
every row. Theorem check: the all-steps condition
a_j >= s_j - 1 must imply I1 == H on every row (0 violations
required). Classify satisfiable rows by whether the
sufficient condition holds. For the 101 failures, require
the chain step data (r_j, a_j, s_j), j_sat and j_top to
agree exactly with Part A (second input path).

Any failed check raises and stops the run; nothing is
repaired silently.
"""
import csv
import json
from math import gcd, isqrt

ROOT = "/home/hatch/workspace/erdos-straus-pilot"
FAILURES = ROOT + "/cycle1037/divobl/failures.json"
CANON = ROOT + "/cycle1037/divobl/canonical_rows.csv"
OUTDIR = ROOT + "/cycle1038/chain"
SIEVE_MAX = 400000


def fail(msg):
    raise AssertionError("EXERCISE FAILURE: " + msg)


def build_spf(n):
    spf = list(range(n + 1))
    for i in range(2, isqrt(n) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def factorise(K, spf):
    out = []
    while K > 1:
        q = spf[K]
        a = 0
        while K % q == 0:
            K //= q
            a += 1
        out.append((q, a))
    return out


def subgroup_closure(c, gens):
    H = {1}
    changed = True
    while changed:
        changed = False
        for g in gens:
            for h in list(H):
                v = (g * h) % c
                if v not in H:
                    H.add(v)
                    changed = True
    return H


def box_image_units(c, factors):
    """I1 by the PREREG definition: full box over ALL factors,
    keep residues coprime to c."""
    img = {1}
    for (q, a) in factors:
        step = set()
        p = 1
        for e in range(a + 1):
            for x in img:
                step.add((x * p) % c)
            p = (p * q) % c
        img = step
    return set(r for r in img if gcd(r, c) == 1)


def chain_data(c, unit_factors):
    """Chain over unit factors [(q, a)] in the given order.
    Returns steps: list of dicts with r, a, s, H_prev, H_cur,
    I_prev, I_cur (sets of residues mod c)."""
    steps = []
    H_prev = {1}
    I_prev = {1}
    gens = []
    for (q, a) in unit_factors:
        r = q % c
        gens = gens + [r]
        H_cur = subgroup_closure(c, gens)
        if not H_prev.issubset(H_cur):
            fail("chain subgroup not nested")
        if len(H_cur) % len(H_prev) != 0:
            fail("index not integral")
        s = len(H_cur) // len(H_prev)
        # s must equal the least positive power of r in H_prev
        m = 1
        p = r
        while p not in H_prev:
            p = (p * r) % c
            m += 1
            if m > len(H_cur):
                fail("coset order search overrun")
        if m != s:
            fail("index != coset order: %d != %d" % (s, m))
        I_cur = set()
        p = 1
        for e in range(a + 1):
            for x in I_prev:
                I_cur.add((x * p) % c)
            p = (p * r) % c
        steps.append({"r": r, "a": a, "s": s,
                      "H_prev": H_prev, "H_cur": H_cur,
                      "I_prev": I_prev, "I_cur": I_cur})
        H_prev = H_cur
        I_prev = I_cur
    return steps


def coset_coord(c, r, u, H_prev, s):
    """Least e >= 0 with r^{-e} u in H_prev; e < s required."""
    p = 1
    for e in range(s):
        if (u * p) % c in H_prev:
            return e
        p = (p * modinv(r, c)) % c
    fail("coset coordinate not found")


def modinv(r, c):
    # r is a unit mod c; extended Euclid, exact integers.
    t, nt, rem, nrem = 0, 1, c, r
    while nrem:
        q = rem // nrem
        t, nt = nt, t - q * nt
        rem, nrem = nrem, rem - q * nrem
    if rem != 1:
        fail("residue not a unit")
    return t % c


def remainder_death(c, steps, target):
    """Top-down remainder recursion of (CHAIN-REACH)(iii).
    Returns (j_top, coords) where j_top is the 1-based step at
    which the remainder set dies and coords are the coset
    coordinates of the remainders alive at that step; or
    (None, None) if the target is reached."""
    R = {target}
    for idx in range(len(steps) - 1, -1, -1):
        st = steps[idx]
        r, a, s = st["r"], st["a"], st["s"]
        H_prev = st["H_prev"]
        coords = {}
        newR = set()
        rinv = modinv(r, c)
        for u in R:
            e0 = coset_coord(c, r, u, H_prev, s)
            coords[u] = e0
            e = e0
            p = 1
            for _ in range(e0):
                p = (p * rinv) % c
            while e <= a:
                newR.add((u * p) % c)
                for _ in range(s):
                    p = (p * rinv) % c
                e += s
        if not newR:
            return idx + 1, coords
        R = newR
    if R != {1}:
        fail("remainder recursion ended away from 1")
    return None, None


def analyse_row(c, factors, target):
    """Full chain analysis of one (c, factorisation, target).
    factors: ALL prime factors [(q, a)] in chain order."""
    unit_factors = [(q, a) for (q, a) in factors if gcd(q, c) == 1]
    steps = chain_data(c, unit_factors)
    I1 = box_image_units(c, factors)
    if steps:
        H = steps[-1]["H_cur"]
        I_chain = steps[-1]["I_cur"]
    else:
        H = {1}
        I_chain = {1}
    if I_chain != I1:
        fail("chain image != definitional box image")
    sat_all = True
    j_sat = None
    for idx, st in enumerate(steps):
        if st["a"] < st["s"] - 1:
            sat_all = False
        if j_sat is None and st["I_cur"] != st["H_cur"]:
            j_sat = idx + 1
            if st["I_prev"] != st["H_prev"]:
                fail("saturation lost before first shortfall step")
            if not st["a"] < st["s"] - 1:
                fail("first shortfall step without box shortfall")
        if j_sat is None and st["a"] < st["s"] - 1:
            fail("saturated step with a_j < s_j - 1")
    j_top = None
    coords = None
    if target not in I1:
        j_top, coords = remainder_death(c, steps, target)
        if j_top is None:
            fail("unreached target but remainder recursion lived")
        a_top = steps[j_top - 1]["a"]
        for u, e0 in coords.items():
            if not e0 > a_top:
                fail("death step with a reachable coordinate")
    else:
        j_top2, _ = remainder_death(c, steps, target)
        if j_top2 is not None:
            fail("reached target but remainder recursion died")
    return {"steps": steps, "H": H, "I1": I1, "sat_all": sat_all,
            "j_sat": j_sat, "j_top": j_top, "coords": coords}


def step_table(steps):
    return [{"r": st["r"], "a": st["a"], "s": st["s"],
             "h_prev": len(st["H_prev"]), "h_cur": len(st["H_cur"]),
             "i_prev": len(st["I_prev"]), "i_cur": len(st["I_cur"])}
            for st in steps]


def main():
    spf = build_spf(SIEVE_MAX)

    # ---------- Part A: the 101 filed failures ----------
    filed = json.load(open(FAILURES))
    if len(filed) != 101:
        fail("failures.json does not hold 101 records")
    partA = {}
    for rec in filed:
        n, c, branch = rec["n"], rec["c"], rec["branch"]
        factors = [(q, a) for (q, a) in rec["factorisation"]]
        K = 1
        for (q, a) in factors:
            K *= q ** a
        if K != rec["K"]:
            fail("filed factorisation does not reconstruct K, n=%d" % n)
        if [q % c for (q, a) in factors] != rec["factor_residues"]:
            fail("filed residues disagree, n=%d" % n)
        target = (c - 1) if branch == 1 else (-n) % c
        if target != rec["target"]:
            fail("filed target disagrees, n=%d" % n)
        if rec["fail_type"] != "B":
            fail("a filed failure is not type-B, n=%d" % n)
        if not rec["d1"] > 1:
            fail("a filed failure has d1 = 1, n=%d" % n)
        res = analyse_row(c, factors, target)
        if sorted(res["H"]) != rec["H"]:
            fail("recomputed H != filed H, n=%d" % n)
        if sorted(res["I1"]) != rec["I1"]:
            fail("recomputed I1 != filed I1, n=%d" % n)
        if target not in res["H"]:
            fail("failure target outside H, n=%d" % n)
        if res["j_sat"] is None:
            fail("failure with no saturation shortfall step, n=%d" % n)
        if res["sat_all"]:
            fail("failure row meets the all-steps condition, n=%d" % n)
        coords_out = None
        if res["coords"] is not None:
            coords_out = {str(u): e for (u, e) in res["coords"].items()}
        partA[n] = {"n": n, "exceptional": rec["exceptional"],
                    "c": c, "branch": branch,
                    "steps": step_table(res["steps"]),
                    "j_sat": res["j_sat"], "j_top": res["j_top"],
                    "death_coords": coords_out,
                    "h_size": len(res["H"]), "i1_size": len(res["I1"])}
    print("Part A: 101 failures reproduced exactly; "
          "chain exhibits complete.")

    # ---------- Part B: full canonical population ----------
    rows = list(csv.DictReader(open(CANON)))
    if len(rows) != 14375:
        fail("canonical_rows.csv does not hold 14,375 rows")
    counts = {"rows": 0, "exceptional": 0,
              "sat_ok_cond": 0, "sat_ok_wrap": 0, "sat_ok_proper": 0,
              "sat_ok_cond_exc": 0, "sat_ok_wrap_exc": 0,
              "sat_ok_proper_exc": 0,
              "fail": 0, "fail_exc": 0,
              "sat_rows": 0, "sat_rows_i1_eq_h": 0}
    jsat_hist = {}
    jtop_hist = {}
    for row in rows:
        n = int(row["n"])
        exc = row["exceptional"] == "1"
        c = int(row["c"])
        branch = int(row["branch"])
        K = int(row["K"])
        if (n + c) // 4 != K or (n + c) % 4 != 0:
            fail("K mismatch against (n + c)/4, n=%d" % n)
        factors = factorise(K, spf)
        K2 = 1
        for (q, a) in factors:
            K2 *= q ** a
        if K2 != K:
            fail("SPF factorisation does not reconstruct K, n=%d" % n)
        target = (c - 1) if branch == 1 else (-n) % c
        res = analyse_row(c, factors, target)
        if len(res["I1"]) != int(row["i1_size"]):
            fail("|I1| disagrees with filed CSV, n=%d" % n)
        if len(res["H"]) != int(row["h_size"]):
            fail("|H| disagrees with filed CSV, n=%d" % n)
        if (res["I1"] == res["H"]) != (row["i1_eq_h"] == "1"):
            fail("I1 == H disagrees with filed CSV, n=%d" % n)
        ok = row["canon_obl_ok"] == "1"
        if (target in res["I1"]) != ok:
            fail("obligation status disagrees with filed CSV, n=%d" % n)
        if res["sat_all"] and res["I1"] != res["H"]:
            fail("THEOREM CHECK: all-steps condition without "
                 "saturation, n=%d" % n)
        counts["rows"] += 1
        if exc:
            counts["exceptional"] += 1
        if ok:
            counts["sat_rows"] += 1
            if res["I1"] == res["H"]:
                counts["sat_rows_i1_eq_h"] += 1
            if res["sat_all"]:
                counts["sat_ok_cond"] += 1
                if exc:
                    counts["sat_ok_cond_exc"] += 1
            elif res["I1"] == res["H"]:
                counts["sat_ok_wrap"] += 1
                if exc:
                    counts["sat_ok_wrap_exc"] += 1
            else:
                counts["sat_ok_proper"] += 1
                if exc:
                    counts["sat_ok_proper_exc"] += 1
        else:
            counts["fail"] += 1
            if exc:
                counts["fail_exc"] += 1
            a = partA[n]
            if a["steps"] != step_table(res["steps"]):
                fail("Part A / Part B chain data disagree, n=%d" % n)
            if a["j_sat"] != res["j_sat"] or a["j_top"] != res["j_top"]:
                fail("Part A / Part B exhibits disagree, n=%d" % n)
            jsat_hist[res["j_sat"]] = jsat_hist.get(res["j_sat"], 0) + 1
            jtop_hist[res["j_top"]] = jtop_hist.get(res["j_top"], 0) + 1
    if counts["fail"] != 101 or counts["fail_exc"] != 62:
        fail("failure counts off: %s" % counts)
    if counts["exceptional"] != 3054:
        fail("exceptional count off")
    if counts["sat_rows"] != 14274:
        fail("satisfiable count off")
    print("Part B: 14,375 rows cross-checked against the filed "
          "CSV; theorem check 0 violations.")

    out = {"counts": counts,
           "j_sat_hist": {str(k): v for (k, v) in sorted(jsat_hist.items())},
           "j_top_hist": {str(k): v for (k, v) in sorted(jtop_hist.items())},
           "failures": [partA[n] for n in sorted(partA)]}
    with open(OUTDIR + "/chain_results.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(json.dumps(counts, indent=1, sort_keys=True))
    print("j_sat_hist:", jsat_hist)
    print("j_top_hist:", jtop_hist)
    print("DONE")


if __name__ == "__main__":
    main()
