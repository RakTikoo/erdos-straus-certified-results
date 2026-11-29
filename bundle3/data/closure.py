#!/usr/bin/env python3
"""The 25-prime closure, Cycle 1041 target 2.

Registered in cycle1041/closure/PREREG.md (frozen before this
script was written). For each of the 25 B5 population primes
lying in no Cycle 1040 verified class, and for each c where a
d1 = 1 obligation is known for that prime (Cycle 1037 sweep for
c in C59; Cycle 1039 extension hits for the 7 holdouts at
c in CEXT), form the targeted pair (c, D) with D the smallest
divisor of K_c(p) realising the obligation target, build the
Shape A class exactly as in cycle1040/shapea/shapea.py, compute
the forced divisor by the gcd formula, and run the check
target in box(forced). Every BOX PASS is gated by (S3) and
(S4) exactly as in Cycle 1040. Controls (C0)-(C6) per the
PREREG. Exact integer / Fraction arithmetic only.
"""
import csv
import json
import sys
from fractions import Fraction
from math import gcd, isqrt

ROOT = "/home/hatch/workspace/erdos-straus-pilot"
C59 = [3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59]
HOLDOUTS = [2521, 21841, 436801, 496609, 695689, 944329, 1430641]
P25_FILED = [2521, 21841, 118801, 219409, 430081, 436801, 496609,
             529489, 539449, 583801, 619921, 695689, 706729, 800209,
             878089, 924361, 944329, 972721, 1016929, 1047841,
             1071841, 1102921, 1282009, 1430641, 1450849]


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


def residues_RD(c, d_enum):
    """R(c, D) at modulus L = lcm(24, 4D), as in shapea.py."""
    L = lcm(24, 4 * d_enum)
    R = []
    t = 0
    while 1 + 24 * t < L:
        n0 = 1 + 24 * t
        if (n0 + c) % (4 * d_enum) == 0:
            R.append(n0)
        t += 1
    return L, R


def phi(m):
    out = m
    for q in factorize(m):
        out = out // q * (q - 1)
    return out


def density_denom_iter(m):
    cnt = 0
    t = 0
    while 1 + 24 * t < m:
        if gcd(1 + 24 * t, m) == 1:
            cnt += 1
        t += 1
    return cnt


def fail(msg):
    print("CONTROL FAILURE:", msg)
    sys.exit(1)


# ---------- load population, sweep, canonical, Cycle 1040 ----------
pop = []
with open(ROOT + "/cycle1036/stageR/witness_table_b5.csv") as fh:
    for row in csv.DictReader(fh):
        pop.append((int(row["n"]), int(row["exceptional"])))
pop_n = [n for n, _ in pop]
exc = {n: e for n, e in pop}

sweep = {}
with open(ROOT + "/cycle1037/divobl/sweep_rows.csv") as fh:
    for row in csv.DictReader(fh):
        n = int(row["n"])
        sweep[n] = {c: (int(row["obl1_%d" % c]),
                        int(row["obl2_%d" % c])) for c in C59}
        if int(row["exceptional"]) != exc[n]:
            fail("(C0) exceptional flag mismatch at n=%d" % n)

canon = {}
with open(ROOT + "/cycle1037/divobl/canonical_rows.csv") as fh:
    for row in csv.DictReader(fh):
        canon[int(row["n"])] = row

passes1040 = []
with open(ROOT + "/cycle1040/shapea/passes.csv") as fh:
    for row in csv.DictReader(fh):
        if row["gate_s3"] == "PASS" and row["gate_s4"] == "PASS":
            passes1040.append({
                "c": int(row["c"]), "D": int(row["D"]),
                "branch": int(row["branch"]),
                "modulus": int(row["modulus"]),
                "residues": [int(x) for x in
                             row["residues"].split()],
                "forced": int(row["forced"]),
                "witness": int(row["witness"])})

classes1040 = {}
with open(ROOT + "/cycle1040/shapea/classes.csv") as fh:
    for row in csv.DictReader(fh):
        classes1040[(int(row["c"]), int(row["D"]))] = row

seven = json.load(open(ROOT + "/cycle1039/seven/seven_results.json"))
ext_rows = {}
with open(ROOT + "/cycle1039/seven/ext_rows.csv") as fh:
    for row in csv.DictReader(fh):
        ext_rows.setdefault(int(row["n"]), []).append(row)

# ---------- (C0) population, outside set, obligation counts ----------
if len(pop) != 14375:
    fail("(C0) witness table rows = %d" % len(pop))
if sum(e for _, e in pop) != 3054:
    fail("(C0) exceptional count")
if len(sweep) != 14375 or set(sweep) != set(pop_n):
    fail("(C0) sweep n set mismatch")
covered = set()
for p1040 in passes1040:
    mod = p1040["modulus"]
    res = set(p1040["residues"])
    for (n, _) in pop:
        if n % mod in res:
            covered.add(n)
outside = sorted(set(pop_n) - covered)
if outside != sorted(P25_FILED):
    fail("(C0) recomputed outside set != filed 25: %s" % outside)
print("(C0) PASS: 14,375 rows, 3,054 exceptional; recomputed "
      "outside set = the filed 25 primes exactly")

obligations = []   # dicts: p, c, branch, source, filed_witness
for p in P25_FILED:
    for c in C59:
        for b in (1, 2):
            if sweep[p][c][b - 1] == 1:
                obligations.append({"p": p, "c": c, "branch": b,
                                    "source": "sweep",
                                    "filed_witness": None})
n_sweep_obl = len(obligations)
for p in HOLDOUTS:
    for (c, b, w) in seven["part_a"][str(p)]["found"]:
        obligations.append({"p": p, "c": c, "branch": b,
                            "source": "ext", "filed_witness": w})
n_ext_obl = len(obligations) - n_sweep_obl
if n_sweep_obl != 35 or n_ext_obl != 34 or len(obligations) != 69:
    fail("(C0) obligation counts: sweep=%d ext=%d"
         % (n_sweep_obl, n_ext_obl))
for p in HOLDOUTS:
    if any(sweep[p][c] != (0, 0) for c in C59):
        fail("(C0) holdout %d has a sweep obligation" % p)
print("(C0) PASS: 69 obligations (35 sweep over 18 primes, "
      "34 ext over the 7 holdouts)")

# ---------- (C4) ext-source fidelity ----------
ext_ones = 0
for p in HOLDOUTS:
    found = {(c, b) for (c, b, w) in seven["part_a"][str(p)]["found"]}
    filed = set()
    for row in ext_rows[p]:
        c = int(row["c"])
        if row["obl1"] == "1":
            filed.add((c, 1))
            ext_ones += 1
        if row["obl2"] == "1":
            filed.add((c, 2))
            ext_ones += 1
    if filed != found:
        fail("(C4) ext_rows/found mismatch at p=%d" % p)
    for (c, b, w) in seven["part_a"][str(p)]["found"]:
        K = (p + c) // 4
        t = (-1) % c if b == 1 else (-p) % c
        if K % w != 0 or w % c != t:
            fail("(C4) filed ext witness fails at p=%d c=%d" % (p, c))
if ext_ones != 34:
    fail("(C4) ext obl ones = %d" % ext_ones)
print("(C4) PASS: 34 ext entries reproduce; witnesses divide "
      "K_c and sit in the target residue")

# ---------- (C1) canonical reconciliation with Cycle 1040 ----------
c1_primes = [p for p in P25_FILED
             if canon[p]["canon_obl_ok"] == "1"]
if len(c1_primes) != 13:
    fail("(C1) expected 13 canon_obl_ok primes, got %d"
         % len(c1_primes))
c1_pairs_checked = 0
forced_seen = {}    # (forced, c) for the (C2) sample
for p in c1_primes:
    c0 = int(canon[p]["c"])
    K0 = (p + c0) // 4
    for D in divisors_of(K0):
        if not (2 <= D <= 500):
            continue
        L, R = residues_RD(c0, D)
        filed = classes1040[(c0, D)]
        if not R:
            if filed["status"] != "EMPTY" or filed["pass1"] != "":
                fail("(C1) pair (%d,%d) recomputed EMPTY, filed %s"
                     % (c0, D, filed["status"]))
            continue
        if filed["status"] == "EMPTY":
            fail("(C1) pair (%d,%d) recomputed non-empty, filed "
                 "EMPTY" % (c0, D))
        forced = gcd((R[0] + c0) // 4, L // 4)
        for r in R:
            if gcd((r + c0) // 4, L // 4) != forced:
                fail("(C1) forced not constant at (%d,%d)" % (c0, D))
        if int(filed["forced"]) != forced:
            fail("(C1) forced mismatch at (%d,%d)" % (c0, D))
        forced_seen[(forced, c0)] = True
        t1 = (-1) % c0
        pass1 = t1 in box_image(forced, c0)
        if filed["pass1"] != str(pass1):
            fail("(C1) pass1 mismatch at (%d,%d): recomputed %s, "
                 "filed %s" % (c0, D, pass1, filed["pass1"]))
        L2 = lcm(L, c0)
        pass2 = 0
        p_sub_pass = None
        for r in R:
            for s in range(L2 // L):
                n0 = r + L * s
                d2f = gcd((n0 + c0) // 4, L2 // 4)
                forced_seen[(d2f, c0)] = True
                t2 = (-n0) % c0
                ok = t2 in box_image(d2f, c0)
                if ok:
                    pass2 += 1
                if n0 == p % L2:
                    p_sub_pass = ok
        if int(filed["pass2_count"]) != pass2:
            fail("(C1) pass2_count mismatch at (%d,%d)" % (c0, D))
        if p_sub_pass is None:
            fail("(C1) p=%d subclass not found at (%d,%d)"
                 % (p, c0, D))
        if p_sub_pass:
            fail("(C1) STOP-AND-EXPLAIN: p=%d subclass PASSES at "
                 "(%d,%d) yet p is filed outside every class"
                 % (p, c0, D))
        if pass1 and D and K0 % D == 0:
            # branch-1 pass at a pair with D | K0(p) would put p
            # in a verified class; (C0) already excludes this,
            # assert directly as well
            fail("(C1) STOP-AND-EXPLAIN: branch-1 pass at "
                 "(%d,%d) covers p=%d" % (c0, D, p))
        c1_pairs_checked += 1
print("(C1) PASS: canonical reconciliation over %d primes, "
      "%d (c, D) pairs agree exactly with classes.csv; every "
      "prime's own subclass check FAILs" % (len(c1_primes),
                                            c1_pairs_checked))

# ---------- main: generated pairs, classes, checks ----------
obl_rows = []
new_passes = []     # surviving class register entries
for ob in obligations:
    p, c, b = ob["p"], ob["c"], ob["branch"]
    K = (p + c) // 4
    t = (-1) % c if b == 1 else (-p) % c
    divs = divisors_of(K)
    realising = [d for d in divs if d % c == t]
    if not realising:
        fail("STOP-AND-EXPLAIN: obligation (%d,%d,%d) has no "
             "realising divisor" % (p, c, b))
    D = min(realising)
    if c in C59 and 2 <= D <= 500:
        fail("STOP-AND-EXPLAIN (C1 grid consistency): generated "
             "pair (c=%d, D=%d) for p=%d lies in the Cycle 1040 "
             "grid" % (c, D, p))
    L, R = residues_RD(c, D)
    if not R:
        fail("generated class empty at p=%d c=%d D=%d" % (p, c, D))
    row = {"p": p, "exceptional": exc[p], "c": c, "branch": b,
           "source": ob["source"], "filed_witness": ob["filed_witness"],
           "K": K, "D": D}
    if b == 1:
        modulus = L
        residues = list(R)
        forced = gcd((R[0] + c) // 4, L // 4)
        for r in R:
            if gcd((r + c) // 4, L // 4) != forced:
                fail("forced not constant at p=%d c=%d" % (p, c))
        target = t
    else:
        L2 = lcm(L, c)
        n0 = p % L2
        if n0 % L not in R:
            fail("p subclass residue outside R at p=%d c=%d"
                 % (p, c))
        modulus = L2
        residues = [n0]
        forced = gcd((n0 + c) // 4, L2 // 4)
        target = (-n0) % c
    if forced % D != 0:
        fail("D does not divide forced at p=%d c=%d" % (p, c))
    forced_seen[(forced, c)] = True
    row.update({"modulus": modulus, "residues": residues,
                "forced": forced, "target": target})
    boxf = box_image(forced, c)
    row["box_pass"] = target in boxf
    if row["box_pass"]:
        w = smallest_witness(forced, c, target)
        row["witness"] = w
        new_passes.append({"c": c, "D": D, "branch": b,
                           "modulus": modulus, "residues": residues,
                           "forced": forced, "witness": w,
                           "a": (1 + w) // c if b == 1 else None,
                           "generating": [p], "obl_row": row})
    obl_rows.append(row)
print("generated pairs done: %d obligations, %d BOX PASSes"
      % (len(obl_rows), len(new_passes)))

# ---------- (C2) independent-path box sample ----------
sample = sorted((df, c) for (df, c) in forced_seen)
small = [x for x in sample if x[0] <= 5000]
large = [x for x in sample if x[0] > 5000]
sample = small + large[::7]
# generating divisors: the (D, c) pairs from obl_rows
gen_pairs = {(r["D"], r["c"]) for r in obl_rows}
sample_set = set(sample) | gen_pairs
dis = 0
for (df, c) in sample_set:
    if box_image(df, c) != box_bruteforce(df, c):
        dis += 1
if dis:
    fail("(C2) %d box disagreements" % dis)
print("(C2) PASS: two-path box agreement on %d (Df, c) pairs "
      "(all forced <= 5000, stride-7 above, all generating D)"
      % len(sample_set))

# ---------- class identity counts (C5, first half) ----------
# Register rows stay per generated pair, as Cycle 1040 kept one
# row per (c, D); distinct classes are counted, not merged.
n_distinct_classes = len({(q["c"], q["branch"], q["modulus"],
                           tuple(q["residues"]))
                          for q in new_passes})
n_distinct_sets = len({(q["modulus"], tuple(q["residues"]))
                       for q in new_passes})

# ---------- (C3) gates (S3) + (S4) on every BOX PASS ----------
def member_obligation_ok(n, c, b):
    """Direct full-image obligation test (the CEXT (S3) path)."""
    K = (n + c) // 4
    t = (-1) % c if b == 1 else (-n) % c
    img = {d % c for d in divisors_of(K)}
    return t in img


voided = []
for np_ in new_passes:
    c, b = np_["c"], np_["branch"]
    mod = np_["modulus"]
    res = set(np_["residues"])
    members = [(n, e) for (n, e) in pop if n % mod in res]
    np_["members"] = len(members)
    np_["members_exc"] = sum(e for _, e in members)
    np_["density_num"] = sum(1 for r in np_["residues"]
                             if gcd(r, mod) == 1)
    np_["density_den"] = phi(mod) // 8
    # membership of every generating prime (C5)
    for gp in np_["generating"]:
        if gp % mod not in res:
            fail("(C5) generating prime %d not in its class" % gp)
    # (S3)
    idx = 0 if b == 1 else 1
    bad3 = []
    for (n, _) in members:
        if c in C59:
            ok = sweep[n][c][idx] == 1
        else:
            ok = member_obligation_ok(n, c, b)
        if not ok:
            bad3.append(n)
    np_["gate_s3"] = "PASS" if not bad3 else "VOID"
    np_["gate_s3_failures"] = bad3[:5]
    # (S4)
    w = np_["witness"]
    bad4 = []
    for (n, _) in members:
        K = (n + c) // 4
        if K % w != 0:
            bad4.append(n)
            continue
        if b == 1:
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
    np_["gate_s4"] = "PASS" if not bad4 else "VOID"
    np_["gate_s4_failures"] = bad4[:5]
    if bad3 or bad4:
        voided.append(np_)
surviving = [np_ for np_ in new_passes
             if np_["gate_s3"] == "PASS" and np_["gate_s4"] == "PASS"]
print("gating done: %d BOX PASSes, %d voided, %d surviving"
      % (len(new_passes), len(voided), len(surviving)))

# ---------- (C5) novelty of surviving class sets ----------
old_sets = {(q["modulus"], tuple(q["residues"])) for q in passes1040}
for np_ in surviving:
    if (np_["modulus"], tuple(np_["residues"])) in old_sets:
        fail("(C5) STOP-AND-EXPLAIN: surviving class set already "
             "in Cycle 1040 register (modulus %d)" % np_["modulus"])
print("(C5) PASS: generating primes in their classes; %d "
      "surviving classes, all set-distinct from Cycle 1040's"
      % len(surviving))

# ---------- (C6) density path ----------
moduli = {np_["modulus"] for np_ in new_passes}
moduli |= {q["modulus"] for q in passes1040}
checked = 0
for M in sorted(moduli):
    if M <= 300000:
        if density_denom_iter(M) != phi(M) // 8:
            fail("(C6) density denominator mismatch at M=%d" % M)
        checked += 1
print("(C6) PASS: phi(M)/8 agrees with the iterative count on "
      "%d distinct moduli <= 300,000" % checked)

# ---------- closure verdicts ----------
closed = {}
for np_ in surviving:
    res = set(np_["residues"])
    for gp in np_["generating"]:
        closed.setdefault(gp, []).append(
            (np_["c"], np_["branch"], np_["modulus"]))
remaining = [p for p in P25_FILED if p not in closed]
print("closure: %d of 25 primes enter a verified class; "
      "remaining: %s" % (len(closed), remaining))

# ---------- outputs ----------
out = {
    "controls": {"C0": "PASS", "C1": "PASS", "C2": "PASS",
                 "C4": "PASS", "C5": "PASS", "C6": "PASS"},
    "c1_pairs_checked": c1_pairs_checked,
    "c2_sample_size": len(sample_set),
    "c6_moduli_checked": checked,
    "n_obligations": len(obl_rows),
    "n_box_passes": len(new_passes),
    "n_voided": len(voided),
    "n_surviving_classes": len(surviving),
    "n_distinct_classes": n_distinct_classes,
    "n_distinct_sets": n_distinct_sets,
    "closed_primes": {str(p): v for p, v in closed.items()},
    "remaining_primes": remaining,
    "obligations": obl_rows,
    "passes": [{k: v for k, v in np_.items() if k != "obl_row"}
               for np_ in new_passes],
}
with open(ROOT + "/cycle1041/closure/closure_results.json",
          "w") as fh:
    json.dump(out, fh, indent=1)

with open(ROOT + "/cycle1041/closure/closure_rows.csv", "w",
          newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["p", "exceptional", "c", "branch", "source",
                 "filed_witness", "K", "D", "modulus", "residues",
                 "forced", "target", "box_pass", "witness"])
    for r in obl_rows:
        wr.writerow([r["p"], r["exceptional"], r["c"], r["branch"],
                     r["source"], r["filed_witness"], r["K"],
                     r["D"], r["modulus"],
                     " ".join(str(x) for x in r["residues"]),
                     r["forced"], r["target"], r["box_pass"],
                     r.get("witness", "")])

with open(ROOT + "/cycle1041/closure/new_passes.csv", "w",
          newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["c", "D", "branch", "modulus", "residues",
                 "forced", "witness", "a", "density_num",
                 "density_den", "members", "members_exc",
                 "gate_s3", "gate_s4", "generating"])
    for np_ in new_passes:
        wr.writerow([np_["c"], np_["D"], np_["branch"],
                     np_["modulus"],
                     " ".join(str(x) for x in np_["residues"]),
                     np_["forced"], np_["witness"], np_["a"],
                     np_["density_num"], np_["density_den"],
                     np_["members"], np_["members_exc"],
                     np_["gate_s3"], np_["gate_s4"],
                     " ".join(str(x) for x in np_["generating"])])

print("outputs written: closure_results.json, closure_rows.csv, "
      "new_passes.csv")
