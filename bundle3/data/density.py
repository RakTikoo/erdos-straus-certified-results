#!/usr/bin/env python3
"""Union-density scoping, Cycle 1041 target 3.

Method frozen in cycle1041/density/PREREG.md before this
script was written. Family F = distinct class sets
(modulus, residue set) among Cycle 1040's surviving passes
union Cycle 1041 target 2's surviving new classes. Computes:
(M1) L_all = lcm of the distinct moduli, exactly, with its
decimal digit count; the inclusion-exclusion term count
2^|F| as a digit count. (M2) exact union bounds: sums of the
per-class densities in both measures, as Fractions. (M3) the
exact sub-union over the stated period P0 = 360360 (classes
whose modulus divides P0), by exact residue enumeration.
(M4) the largest single-class density in each measure.
Exact integer / Fraction arithmetic only.
"""
import csv
import json
import sys
from fractions import Fraction
from math import gcd

sys.set_int_max_str_digits(1000000)

ROOT = "/home/hatch/workspace/erdos-straus-pilot"
P0 = 360360


def lcm(a, b):
    return a // gcd(a, b) * b


def fail(msg):
    print("CONTROL FAILURE:", msg)
    sys.exit(1)


# ---------- load the family ----------
classes = {}   # (modulus, residues tuple) -> density Fraction (prime-rel.)
nat = {}       # (modulus, residues tuple) -> Fraction |R|/M
n_rows_1040 = 0
with open(ROOT + "/cycle1040/shapea/passes.csv") as fh:
    for row in csv.DictReader(fh):
        if row["gate_s3"] != "PASS" or row["gate_s4"] != "PASS":
            continue
        n_rows_1040 += 1
        M = int(row["modulus"])
        R = tuple(int(x) for x in row["residues"].split())
        key = (M, R)
        d = Fraction(int(row["density_num"]),
                     int(row["density_den"]))
        if key in classes and classes[key] != d:
            fail("inconsistent filed density for a class set")
        classes[key] = d
        nat[key] = Fraction(len(R), M)
n_sets_1040 = len(classes)

new = json.load(open(ROOT + "/cycle1041/closure/"
                     "closure_results.json"))
n_new_surviving = 0
for np_ in new["passes"]:
    if np_["gate_s3"] != "PASS" or np_["gate_s4"] != "PASS":
        continue
    n_new_surviving += 1
    M = np_["modulus"]
    R = tuple(np_["residues"])
    key = (M, R)
    d = Fraction(np_["density_num"], np_["density_den"])
    if key in classes and classes[key] != d:
        fail("new class set collides with a Cycle 1040 set at "
             "a different density")
    classes[key] = d
    nat[key] = Fraction(len(R), M)
print("family: %d Cycle 1040 register rows -> %d distinct sets; "
      "%d surviving new register rows; |F| = %d distinct sets"
      % (n_rows_1040, n_sets_1040, n_new_surviving, len(classes)))

# ---------- (M1) the period ----------
moduli = sorted({M for (M, _) in classes})
L_all = 1
for M in moduli:
    L_all = lcm(L_all, M)
digits = len(str(L_all))
ie_digits = len(str(2 ** len(classes))) if len(classes) < 100000 \
    else None
print("(M1) distinct moduli: %d; largest modulus: %d; "
      "L_all has %d decimal digits; 2^|F| has %s digits"
      % (len(moduli), moduli[-1], digits, ie_digits))

# ---------- (M2) union bounds ----------
bound1 = sum(classes.values(), Fraction(0))
boundZ = sum(nat.values(), Fraction(0))
print("(M2) union bound, prime-relative: %s (approx %.6f)"
      % (bound1, float(bound1)))
print("(M2) union bound, natural: %s (approx %.6f)"
      % (boundZ, float(boundZ)))

# ---------- (M4) largest single class ----------
big1 = max(classes.items(), key=lambda kv: kv[1])
bigZ = max(nat.items(), key=lambda kv: kv[1])
print("(M4) largest class, prime-relative: %s at modulus %d "
      "residues %s" % (big1[1], big1[0][0], big1[0][1]))
print("(M4) largest class, natural: %s at modulus %d residues %s"
      % (bigZ[1], bigZ[0][0], bigZ[0][1]))

# ---------- (M3) exact sub-union over P0 ----------
F0 = [(M, R) for (M, R) in classes if P0 % M == 0]
marked = bytearray(P0)
for (M, R) in F0:
    for r in R:
        x = r % M
        while x < P0:
            marked[x] = 1
            x += M
tot = sum(marked)
coprime_marked = 0
denom = 0
for r in range(P0):
    if r % 24 == 1 and gcd(r, P0) == 1:
        denom += 1
        if marked[r]:
            coprime_marked += 1
d1_U0 = Fraction(coprime_marked, denom)
dZ_U0 = Fraction(tot, P0)
print("(M3) sub-union over P0=%d: |F0| = %d classes; "
      "d1(U0) = %s (approx %.6f); dZ(U0) = %s (approx %.6f)"
      % (P0, len(F0), d1_U0, float(d1_U0), dZ_U0, float(dZ_U0)))

out = {
    "n_rows_1040": n_rows_1040,
    "n_sets_1040": n_sets_1040,
    "n_new_surviving_rows": n_new_surviving,
    "family_size": len(classes),
    "n_distinct_moduli": len(moduli),
    "max_modulus": moduli[-1],
    "L_all_digits": digits,
    "ie_term_digits": ie_digits,
    "union_bound_prime_relative": str(bound1),
    "union_bound_natural": str(boundZ),
    "largest_class_prime_relative": str(big1[1]),
    "largest_class_modulus": big1[0][0],
    "largest_class_residues": list(big1[0][1]),
    "largest_class_natural": str(bigZ[1]),
    "P0": P0,
    "F0_size": len(F0),
    "d1_U0": str(d1_U0),
    "dZ_U0": str(dZ_U0),
    "P0_coprime_denominator": denom,
}
with open(ROOT + "/cycle1041/density/density_results.json",
          "w") as fh:
    json.dump(out, fh, indent=1)
print("outputs written: density_results.json")
