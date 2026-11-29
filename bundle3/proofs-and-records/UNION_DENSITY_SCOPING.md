# Union-density scoping — the verified
# Shape A classes, Cycle 1041 target 3

status: COMPUTED (a scoping with exact
computations under the method frozen in
cycle1041/density/PREREG.md before the
script was written; one corrected-script
incident, filed in cycle1041/FINDINGS.md
sec.3: the first execution hit Python's
int-to-str digit cap in the (M1) digit
counts, the fix was
sys.set_int_max_str_digits, no registered
quantity changed)
provenance: cycle 1041 coordinator;
script cycle1041/density/density.py;
outputs cycle1041/density/
density_results.json
recompute: python3
cycle1041/density/density.py

## 0. The question, and what a density
##    is here

Cycle 1040 reported that 14,350 of the
14,375 B5 population primes lie in at
least one verified class, and Cycle
1041 target 2 closed the remaining 25.
That figure is a descriptive count over
a finite population. This scoping states
what the union density of the verified
classes IS (as an exact rational, in two
measures), whether it is exactly
computable at feasible cost, and the
best exact partial statements. The
in-range figure is not quoted as a
density anywhere below.

## 1. The family and the two densities

Family F: the distinct class SETS
(modulus M, residue set R) among the
surviving passes of Cycle 1040 (29,850
register rows = 21,300 distinct
(c, branch, modulus, residue-set)
classes = 21,062 distinct sets) union
Cycle 1041 target 2's 69 surviving
register rows (69 distinct classes, 67
distinct sets). |F| = 21,129 distinct
sets over 2,536 distinct moduli, the
largest modulus being 2,360,712. Every
class consists of residues = 1 (mod 24)
at its modulus.

The union U is periodic with period
 L_all := lcm of the 2,536 distinct
 moduli.
(L_all is A period of U. Whether U has
a smaller period is not decided by
anything computed here and is not
claimed; see sec.3.)

Prime-relative density (Dirichlet
density among primes = 1 (mod 24), the
per-class measure of Cycles 1040-1041):
 d1(U) := #{r (mod L_all) : r in U,
          gcd(r, L_all) = 1}
          / (phi(L_all)/8).
Natural density over all integers:
 dZ(U) := #{r (mod L_all) : r in U}
          / L_all.
Both are exact rationals by
periodicity. (The Dirichlet density of
U among ALL primes is d1(U)/8, since
primes = 1 (mod 24) have density 1/8
among primes and U lies inside that
progression.)

## 2. The obstruction (M1)

L_all has **298 decimal digits**
(computed exactly as a big-integer
lcm). Computing either density from
its definition therefore requires
enumerating ~10^298 residues — at any
conceivable operation rate this is not
a feasible computation; it exceeds the
pilot's (and any) compute budget by
hundreds of orders of magnitude.
Inclusion-exclusion over the family is
the other textbook route: it has
2^|F| = 2^21129 terms (a 6,361-digit
count of terms), equally infeasible.
No structural shortcut is on disk: the
classes are explicit residue sets at
2,536 distinct moduli whose prime
factorisations involve the primes up
to 499 (from D <= 500), the shifts
c <= 199, and the generating divisors
up to 145,965; nothing in the record
collapses the family to a small common
period, and the sub-union computation
of sec.4 shows the family's coverage
is genuinely spread across moduli
(only 350 of the 21,129 sets have
modulus dividing 360,360, yet they
already cover most of the mass — the
rest is spread over the long tail).

Verdict under the frozen rule
(PREREG sec.3): **the union density is
NOT exactly computable at feasible
cost** by period enumeration or by
inclusion-exclusion. The exact partial
statements of secs.4-5 are the best
exact statements this scoping files.

## 3. The minimal-period caveat

The obstruction is about the two named
methods at the period L_all. It is
logically possible that U itself is
periodic with a much smaller period
than the lcm of its defining moduli
(the union of residue sets can
coincidentally tile a smaller period);
nothing computed here decides that,
and no claim is made either way. A
future exact computation would have to
either exhibit and verify a smaller
period for U, or use a method outside
the two named ones; neither exists on
disk.

## 4. Exact partial statements

(M3) **Exact sub-union over the stated
period P0 = 360,360** (= 2^3 * 3^2 * 5
* 7 * 11 * 13): the 350 classes of F
whose modulus divides P0 have union U0
with EXACT densities
 d1(U0) = 7691/8640 = 0.890162...,
 dZ(U0) = 541/13860 = 0.039033....
Since U0 subseteq U, these are exact
lower bounds:
 **d1(U) >= 7691/8640** — the verified
 classes cover at least 89.02% of all
 primes = 1 (mod 24), in Dirichlet
 density, already through the 350
 smallest-period classes alone;
 **dZ(U) >= 541/13860**.

(M2) **Exact union bounds** (sums of
the per-class densities over the
21,129 sets, exact Fractions):
 prime-relative sum = 18.816952... —
 GREATER than 1, hence vacuous as an
 upper bound (the classes overlap
 heavily: in range, 454,885 (prime,
 class) incidences over 14,350 primes
 in Cycle 1040 alone); the only exact
 prime-relative upper bound on file is
 therefore the trivial d1(U) <= 1.
 natural sum = 0.836059..., a genuine
 upper bound: **dZ(U) <= 0.836059...**
 (the exact Fraction is filed in
 density_results.json).

(M4) Largest single class: F3's class
{97} (mod 120), d1 = 1/4, dZ = 1/120 —
weaker than (M3), as expected.

In one line: **7691/8640 <= d1(U) <= 1
and 541/13860 <= dZ(U) <= 0.836059...**,
with both densities exact rationals
whose exact evaluation is infeasible
by the named methods at the filed
period (298 digits).

## 5. Fences

No number in this file is a covering
statement, and none is progress
language about the conjecture: a
density-1 union of verified classes
would still not be a proof (density
does not reach every prime, and the
classes are verified one by one, not
by a density argument). The in-range
figure (14,375 of 14,375 after Cycle
1041 target 2) remains a descriptive
population count. No novelty is
claimed (Rule 6 label: not audited
against the source text).

fidelity: signed by the Cycle 1041
coordinator acting as checker (standing
same-author limitation, stated in
cycle1041/FINDINGS.md): the definitions
of sec.1 re-read against
cycle1040/shapea/PREREG.md sec.4 (the
per-class density) and the density
fields of cycle1040/shapea/passes.csv;
the family counts against
cycle1040/FINDINGS.md sec.2.2 (21,300
distinct (c, branch, modulus,
residue-set) classes) and
cycle1041/closure/new_passes.csv; the
method and verdict rule against
cycle1041/density/PREREG.md secs.2-3,
frozen before the script was written.
