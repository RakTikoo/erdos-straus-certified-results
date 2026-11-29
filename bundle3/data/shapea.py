#!/usr/bin/env python3
"""Shape A deciding computation, Cycle 1040 target 2.

Registered in cycle1040/shapea/PREREG.md (frozen before this
script was written). Enumerates (c, D), c in C59, D in [2, 500];
forms the a priori class N_{c,D} = {primes n = 1 (mod 24) :
D | K_c(n)} as residue classes mod L = lcm(24, 4D); computes the
forced divisor D(N, c) = gcd((n0 + c)/4, L/4); runs the Shape A
check target in box(D(N, c)) for branch 1 (class at modulus L)
and branch 2 (subclasses at modulus L2 = lcm(L, c)); gates every
BOX PASS against the Cycle 1037 full-image sweep data (S3) and
the exact per-member identity gate (S4). Controls (S0)-(S2) run
before scoring. Exact integer / Fraction arithmetic only.
"""
import csv
import json
import sys
from fractions import Fraction
from math import gcd, isqrt

ROOT = "/home/hatch/workspace/erdos-straus-pilot"
C59 = [3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59]
SAMPLE_D = list(range(2, 121)) + [125, 150, 175, 200, 225, 250,
                                  275, 300, 325, 350, 375, 400,
                                  425, 450, 475, 499, 500]


def lcm(a, b):
    return a // gcd(a, b) * b


_fact_cache = {}


def factorize(m):
    if m in _fact_cache:
        return _fact_cache[m]
    f = {}
    x = m
    d = 2
    while d * d <= x:
        while x % d == 0:
            f[d] = f.get(d, 0) + 1
            x //= d
        d += 1 if d == 2 else 2
    if x > 1:
        f[x] = f.get(x, 0) + 1
    _fact_cache[m] = f
    return f


def divisors_of(m):
    divs = [1]
    for q, a in factorize(m).items():
        cur = []
        p = 1
        for _ in range(a + 1):
            for d0 in divs:
                cur.append(d0 * p)
            p *= q
        divs = cur
    return divs


_box_cache = {}


def box_image(df, c):
    key = (df, c)
    if key in _box_cache:
        return _box_cache[key]
    res = {1 % c}
    for q, a in factorize(df).items():
        cur = set()
        p = 1 % c
        for _ in range(a + 1):
            for r in res:
                cur.add((r * p) % c)
            p = (p * q) % c
        res = cur
    _box_cache[key] = res
    return res


def box_bruteforce(d, c):
    out = set()
    for x in range(1, isqrt(d) + 1):
        if d % x == 0:
            out.add(x % c)
            out.add((d // x) % c)
    return out


def smallest_witness(df, c, target):
    best = None
    for d in divisors_of(df):
        if d % c == target and (best is None or d < best):
            best = d
    return best


def fail(msg):
    print("CONTROL FAILURE:", msg)
    sys.exit(1)


# ---------- load population and sweep ----------
pop = []          # list of (n, exceptional)
with open(ROOT + "/cycle1036/stageR/witness_table_b5.csv") as fh:
    for row in csv.DictReader(fh):
        pop.append((int(row["n"]), int(row["exceptional"])))
pop_n = [n for n, _ in pop]
exc = {n: e for n, e in pop}

sweep = {}        # n -> {c: (obl1, obl2)}
with open(ROOT + "/cycle1037/divobl/sweep_rows.csv") as fh:
    for row in csv.DictReader(fh):
        n = int(row["n"])
        sweep[n] = {c: (int(row["obl1_%d" % c]),
                        int(row["obl2_%d" % c])) for c in C59}

# ---------- (S0) population ----------
if len(pop) != 14375:
    fail("(S0) witness table rows = %d" % len(pop))
if sum(e for _, e in pop) != 3054:
    fail("(S0) exceptional count")
if len(sweep) != 14375 or set(sweep) != set(pop_n):
    fail("(S0) sweep n set mismatch")
for n, e in pop:
    pass  # exceptional flags compared via canonical file below
with open(ROOT + "/cycle1037/divobl/sweep_rows.csv") as fh:
    for row in csv.DictReader(fh):
        if int(row["exceptional"]) != exc[int(row["n"])]:
            fail("(S0) exceptional flag mismatch at n=%s" % row["n"])
print("(S0) PASS: 14,375 rows, 3,054 exceptional, sweep agrees")

# ---------- (S2) independent-path box sample ----------
dis = 0
for c in C59:
    for d in SAMPLE_D:
        if box_image(d, c) != box_bruteforce(d, c):
            dis += 1
if dis:
    fail("(S2) %d box disagreements" % dis)
print("(S2) PASS: box paths agree on %d (c, D) sample pairs"
      % (len(C59) * len(SAMPLE_D)))

# ---------- density denominators (cached) ----------
_denom_cache = {}


def density_denom(m):
    if m in _denom_cache:
        return _denom_cache[m]
    cnt = 0
    t = 0
    while 1 + 24 * t < m:
        if gcd(1 + 24 * t, m) == 1:
            cnt += 1
        t += 1
    _denom_cache[m] = cnt
    return cnt


# ---------- main enumeration ----------
classes_rows = []
passes = []
s1_seen = False

for c in C59:
    t1 = (-1) % c
    for d_enum in range(2, 501):
        L = lcm(24, 4 * d_enum)
        # residues R(c, D): n0 mod L, n0 = 1 (mod 24), D | K_c(n0)
        R = []
        t = 0
        while 1 + 24 * t < L:
            n0 = 1 + 24 * t
            if (n0 + c) % (4 * d_enum) == 0:
                R.append(n0)
            t += 1
        if not R:
            classes_rows.append({
                "c": c, "D": d_enum, "L": L, "residues": [],
                "forced": None, "companion_boxD_pass1": None,
                "pass1": None, "n_subclasses_b2": 0,
                "pass2_count": 0, "status": "EMPTY"})
            continue
        forced = gcd((R[0] + c) // 4, L // 4)
        for r in R:
            if gcd((r + c) // 4, L // 4) != forced:
                fail("forced divisor not constant on R at c=%d D=%d"
                     % (c, d_enum))
        if forced % d_enum != 0:
            fail("D does not divide forced at c=%d D=%d" % (c, d_enum))
        box_f = box_image(forced, c)
        companion = t1 in box_image(d_enum, c)
        # branch 1
        pass1 = t1 in box_f
        if pass1:
            w1 = smallest_witness(forced, c, t1)
            passes.append({
                "c": c, "D": d_enum, "branch": 1, "modulus": L,
                "residues": list(R), "forced": forced,
                "witness": w1, "a": (1 + w1) // c,
                "companion_boxD": companion})
        # branch 2: subclasses mod L2
        L2 = lcm(L, c)
        n_sub = 0
        pass2 = 0
        for r in R:
            for s in range(L2 // L):
                n0 = r + L * s
                n_sub += 1
                d2f = gcd((n0 + c) // 4, L2 // 4)
                if d2f % d_enum != 0:
                    fail("D does not divide subclass forced at "
                         "c=%d D=%d n0=%d" % (c, d_enum, n0))
                t2 = (-n0) % c
                if t2 in box_image(d2f, c):
                    pass2 += 1
                    w2 = smallest_witness(d2f, c, t2)
                    passes.append({
                        "c": c, "D": d_enum, "branch": 2,
                        "modulus": L2, "residues": [n0],
                        "forced": d2f, "witness": w2, "a": None,
                        "companion_boxD": None})
        classes_rows.append({
            "c": c, "D": d_enum, "L": L, "residues": R,
            "forced": forced, "companion_boxD_pass1": companion,
            "pass1": pass1, "n_subclasses_b2": n_sub,
            "pass2_count": pass2, "status": "OK"})
        # (S1) the known instance
        if c == 3 and d_enum == 5:
            s1_seen = True
            if L != 120 or R != [97] or forced != 5 or not pass1:
                fail("(S1) (3,5) not recovered: L=%d R=%s "
                     "forced=%d pass1=%s" % (L, R, forced, pass1))
            w = smallest_witness(forced, c, t1)
            if w != 5:
                fail("(S1) witness at (3,5) is %d, not 5" % w)
if not s1_seen:
    fail("(S1) pair (3,5) never enumerated")
print("(S1) PASS: (c=3, D=5) recovered — class {97} mod 120, "
      "forced 5, branch-1 BOX PASS, witness 5")

print("enumeration done: %d (c, D) pairs, %d BOX PASSes"
      % (len(classes_rows), len(passes)))

# ---------- (S3) + (S4) gating of every BOX PASS ----------
voided = []
for p in passes:
    c = p["c"]
    mod = p["modulus"]
    res = set(p["residues"])
    members = [(n, e) for (n, e) in pop if n % mod in res]
    p["members"] = len(members)
    p["members_exc"] = sum(e for _, e in members)
    # density among primes = 1 (mod 24)
    num = sum(1 for r in p["residues"] if gcd(r, mod) == 1)
    p["density_num"] = num
    p["density_den"] = density_denom(mod)
    # (S3) sweep gate
    idx = 0 if p["branch"] == 1 else 1
    bad3 = [n for (n, _) in members if sweep[n][c][idx] != 1]
    p["gate_s3"] = "PASS" if not bad3 else "VOID"
    p["gate_s3_failures"] = bad3[:5]
    # (S4) exact per-member identity gate at the class witness
    w = p["witness"]
    bad4 = []
    for (n, _) in members:
        K = (n + c) // 4
        if K % w != 0:
            bad4.append(n)
            continue
        if p["branch"] == 1:
            a = (1 + w) // c
            sigma = K * a
            x, y, z = K, sigma * n, n * a * K // w
        else:
            if (n + w) % c != 0:
                bad4.append(n)
                continue
            tau = (n + w) // c
            delta = tau * (K // w)
            x, y, z = K, delta * n, delta * w
        if Fraction(4, n) != (Fraction(1, x) + Fraction(1, y)
                              + Fraction(1, z)):
            bad4.append(n)
    p["gate_s4"] = "PASS" if not bad4 else "VOID"
    p["gate_s4_failures"] = bad4[:5]
    if bad3 or bad4:
        voided.append(p)

surviving = [p for p in passes
             if p["gate_s3"] == "PASS" and p["gate_s4"] == "PASS"]
print("gating done: %d BOX PASSes, %d voided, %d surviving"
      % (len(passes), len(voided), len(surviving)))

# ---------- outputs ----------
out = {
    "controls": {"S0": "PASS", "S1": "PASS", "S2": "PASS"},
    "n_pairs": len(classes_rows),
    "n_empty": sum(1 for r in classes_rows
                   if r["status"] == "EMPTY"),
    "n_box_passes": len(passes),
    "n_voided": len(voided),
    "n_surviving": len(surviving),
    "passes": passes,
}
with open(ROOT + "/cycle1040/shapea/shapea_results.json", "w") as fh:
    json.dump(out, fh, indent=1)

with open(ROOT + "/cycle1040/shapea/classes.csv", "w",
          newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["c", "D", "L", "n_residues", "residues", "forced",
                 "companion_boxD_pass1", "pass1",
                 "n_subclasses_b2", "pass2_count", "status"])
    for r in classes_rows:
        wr.writerow([r["c"], r["D"], r["L"], len(r["residues"]),
                     " ".join(str(x) for x in r["residues"]),
                     r["forced"], r["companion_boxD_pass1"],
                     r["pass1"], r["n_subclasses_b2"],
                     r["pass2_count"], r["status"]])

with open(ROOT + "/cycle1040/shapea/passes.csv", "w",
          newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["c", "D", "branch", "modulus", "residues",
                 "forced", "witness", "a", "density_num",
                 "density_den", "members", "members_exc",
                 "gate_s3", "gate_s4"])
    for p in passes:
        wr.writerow([p["c"], p["D"], p["branch"], p["modulus"],
                     " ".join(str(x) for x in p["residues"]),
                     p["forced"], p["witness"], p["a"],
                     p["density_num"], p["density_den"],
                     p["members"], p["members_exc"],
                     p["gate_s3"], p["gate_s4"]])

print("outputs written: shapea_results.json, classes.csv, passes.csv")
