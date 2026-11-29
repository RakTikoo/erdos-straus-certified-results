# Closure verifications — the per-class
# F1/F2 identities and side-condition
# discharges for the 69 classes generated
# by the 25 primes, Cycle 1041 target 2

status: PROVEN (the class-wide hypotheses
of sec.1 are proved from the class
description alone, for every c = 3 (mod 4)
in C59 union CEXT; the branch discharges
of secs.2-3 are the Cycle 1036 Stage V
discharges, via cycle1040/theory/
SHAPE_A_VERIFICATIONS.md secs.1-3,
instantiated with each class's explicit
witness; the finite check each class
rests on was executed exactly under
cycle1041/closure/PREREG.md, controls
(C0)-(C6) PASS, gates (S3)-(S4) PASS on
every class, 0 voided)
provenance: cycle 1041 coordinator;
registration cycle1041/closure/PREREG.md
(SHA-256 368f26ae55819725ee321bc5ef0f
865d03ef5dfe938bd109ff5d85e6426e73cd);
script cycle1041/closure/closure.py;
per-class register cycle1041/closure/
new_passes.csv and closure_results.json
recompute: python3
cycle1041/closure/closure.py

## 0. What is verified, and where the
##    per-class data lives

The run (PREREG secs.2-3) formed, for
each of the 69 known d1 = 1 obligations
of the 25 primes outside every Cycle
1040 class, the targeted pair (c, D)
with D the smallest divisor of K_c(p)
realising the obligation target, built
the Shape A class of that pair exactly
as in Cycle 1040, and ran the check
target in box(forced divisor). All 69
checks PASS; all 69 passes survived
gates (S3) and (S4) (0 voided; 2,234
(prime, class) incidences gated in
total, 517 of them exceptional). As
(c, branch, modulus, residue-set)
classes the passes are 69 distinct
classes; as sets they are 67 (two sets
arise from two different (c, branch)
verifications each: {937} (mod 1608)
from (67, branch 2) and (135, branch 1);
{36457} (mod 41832) from (63, branch 2)
and (83, branch 2)). Every one of the
25 primes lies in at least one of its
own generated classes: the closure
count is 25 of 25.

For each pass, new_passes.csv files: c,
the generating D, branch, the class
modulus and residue, the forced divisor,
the witness d2*, for branch 1 the
constant a = (1 + d2*)/c, the class's
exact density among primes = 1 (mod 24),
the number of B5 population primes in
the class, how many are exceptional,
the gate outcomes, and the generating
prime. This file supplies the proof
content that turns each register line
into a FORMULA VERIFIED class result:
secs.1-3 are stated once, for an
arbitrary register line, and sec.4
works four instances in full. No
register line needs anything beyond its
own filed (c, branch, modulus, residue,
forced, witness) and secs.1-3.

Why every check had to pass, stated
honestly: the generating D is by
construction a divisor of the generating
prime's K_c(p) sitting in the target
residue; D divides the class's forced
divisor (sec.1), so box(forced) contains
box(D), which contains the target
(realised by D itself). The computation's
content is therefore not the bare pass —
it is (i) the explicit class, forced
divisor and witness per obligation,
(ii) the gates (S3)/(S4) verifying the
class against the population by paths
independent of that argument, (iii)
control (C1)'s exact reconciliation
with Cycle 1040's filed grid (78 pairs),
and (iv) the discharge below. The
classes are new: 50 of the 69 generating
divisors exceed 500, 17 lie in [2, 500]
at c in CEXT (outside Cycle 1040's
c-range), 2 equal 1 (branch 2, sec.4
(iii)); none lies in Cycle 1040's
decided grid region (asserted in the
run under (C1)).

## 1. The two class-wide hypotheses,
##    proved from the class description

Identical in form to cycle1040/theory/
SHAPE_A_VERIFICATIONS.md sec.1, which is
stated for an arbitrary register line at
any c = 3 (mod 4); the two points where
the c-range matters are re-derived here.

 (H-div) d2* | K_c(n) for every prime n
         of the class: d2* divides the
         forced divisor Df (branch 1:
         D(N, c) at modulus L; branch 2:
         D2(n0) at modulus L2 = lcm(L, c)),
         and Df divides K_c(n) for every
         n of the progression by the
         forced divisor's gcd definition
         (cycle1039/theory/
         UNIFORM_CLASS_SCOPING.md sec.2).
         The run additionally asserted
         d2* | K_c(n) on every population
         member inside gate (S4) — 0
         failures — but the proof is the
         gcd argument.
 (H-cong) branch 1: d2* = -1 (mod c),
         constant target, by choice of
         d2*. Branch 2: L2 is a multiple
         of c, so n (mod c) = n0 (mod c)
         on the subclass, and d2* was
         chosen in the residue -n0
         (mod c).

Positivity across the widened c-range
(the one place Cycle 1040's text used
c <= 59): class members are primes
n = 1 (mod 24), hence n >= 73, and
c <= 199, so K = (n + c)/4 >= 34 > 0.
No step of either discharge uses n > c:
branch 1 needs a = (1 + d2*)/c >= 1,
which holds because d2* = -1 (mod c)
forces d2* >= c - 1 >= 2, hence
1 + d2* >= c + 1 > c; branch 2 needs
tau = (n + d2*)/c a positive integer,
which is (H-cong) plus n + d2* > 0.
Every denominator in both triples is a
product of positive quantities.

## 2. Branch 1 — discharge

As cycle1040/theory/
SHAPE_A_VERIFICATIONS.md sec.2,
verbatim in substance: with K := K_c(n),
a := (1 + d2*)/c, sigma := K * a, the
triple (K, sigma * n, n * a * K / d2*)
satisfies 4/n = 1/x + 1/y + 1/z by the
Lemma 2.1 rational identity
(sympy-verified in Cycle 1036); the side
conditions discharge from (H-div) and
(H-cong) exactly as there: a a positive
integer; c * sigma - K = K * d2*
exactly; the third denominator integral
because d2* | K; positivity by sec.1.
EXISTENCE: discharged — the witness is
explicit on the whole class. Outcome
for every branch-1 register line (42 of
the 69): **FORMULA VERIFIED** on its
class — a covering result for that
class, labelled exactly so.

## 3. Branch 2 — discharge

As cycle1040/theory/
SHAPE_A_VERIFICATIONS.md sec.3,
verbatim in substance: with
tau := (n + d2*)/c, w := K / d2*,
delta := tau * w, the triple
(K, delta * n, delta * d2*) satisfies
the identity by the Cycle 1036
twisted identity (sympy-verified);
tau integral by (H-cong), w integral by
(H-div), delta = tau * w integral with
the two denominator factors killed
separately; positivity by sec.1; d2* = 1
is admitted unchanged (the target is
then 1 (mod c)). Outcome for every
branch-2 register line (27 of the 69):
**FORMULA VERIFIED** on its subclass —
a covering result for that subclass,
labelled exactly so.

## 4. Four instances worked in full

(i) The holdout 2521's only class:
(87, branch 2), generated by its sole
obligation in (59, 199] (Cycle 1039:
(87, branch 2, d2 = 2)). D = 2; class
{433} (mod 696); forced divisor 2;
witness d2* = 2 (target -433 = 2
(mod 87)). tau = (n + 2)/87,
w = K_87/2, delta = tau * w; triple
(K_87, delta * n, 2 * delta). Density
1/28 among primes = 1 (mod 24); 511 B5
members, 100 of them budget-exceptional
— by membership the largest of the 69
classes, and the only one of the 25
primes' classes generated by a divisor
D <= 500 at a modulus below 1,000.

(ii) A witness-1 class: 21841 at
(67, branch 2). D = 1 (the target
-21841 = 1 (mod 67), since 67 | 21842);
class {937} (mod 1608); forced divisor
1; witness d2* = 1. tau = (n + 1)/67,
w = K_67, delta = tau * K_67; triple
(K_67, delta * n, delta). The same set
{937} (mod 1608) is also verified at
(135, branch 1) with D = 134, forced
134, witness 134, a = 1 — two
independent verifications of one class
set, at two different shifts. Density
1/66 among primes = 1 (mod 24); 213 B5
members, 43 of them exceptional.
21841's third class, (163, branch 2),
is the run's other D = 1 class
(density 1/162; 85 members, 18
exceptional).

(iii) A forced divisor properly larger
than the generating D: 118801 at
(59, branch 1) (its canonical
obligation). D = 1415 (the canonical
d2); class {16921} (mod 33960); forced
divisor 4245 = 3 * 1415; box(1415)
already contains the target, and the
witness is d2* = 1415 itself,
a = (1 + 1415)/59 = 24. Triple:
(K_59, 24 * K_59 * n, 24 * n * K_59 /
1415). Density 1/1128; 10 B5 members,
3 exceptional.

(iv) The largest-modulus class: 583801
at (31, branch 2). D = 6346; subclass
{583801} (mod 2360712) — the residue is
the prime itself; forced divisor 6346;
witness 6346. Density 1/89640 among
primes = 1 (mod 24); exactly 1 B5
member (583801, exceptional). A
covering result for that class exactly
as filed: the class is infinite as a
congruence class; its in-range
membership is one prime.

## 5. Verdict and fence

Every one of the 69 register lines is
FORMULA VERIFIED on its class (67
distinct class sets): the F1/F2
identity is unconditional on the class,
with the explicit uniform d1 = 1
witness d2* and no search. Each is a
covering result FOR THAT CLASS ONLY.
Together with Cycle 1040's register,
every B5 population prime now lies in
at least one verified class (14,375 of
14,375 in range — a descriptive
in-range statement about the filed
class set, not a density and not a
covering statement about the
conjecture: the classes are a filed
set of congruence classes, each
verified separately, and nothing here
certifies any prime outside the
population or outside a verified
class). Every prime of every class
already had a Thm 2.3 witness (the
Stage R table): what a verified class
adds is the explicit uniform formula
on the class, at exactly that scope.
No novelty is claimed for anything in
this file (Rule 6 label: not audited
against the source text).

fidelity: signed by the Cycle 1041
coordinator acting as checker (standing
same-author limitation, stated in
cycle1041/FINDINGS.md): the discharge
text of secs.2-3 re-read against
cycle1040/theory/SHAPE_A_VERIFICATIONS
.md secs.1-3 and cycle1036/theory/
STAGE_V_RECORD.md secs.1-2 (the F1/F2
families are stated there for every
c = 3 (mod 4)); the forced-divisor
definition and monotonicity against
cycle1039/theory/UNIFORM_CLASS_SCOPING
.md secs.2-3; the obligation sources
against cycle1037/FINDINGS.md sec.2
and cycle1039/FINDINGS.md sec.2; the
instance data of sec.4 against
cycle1041/closure/new_passes.csv as
written by the registered run.
