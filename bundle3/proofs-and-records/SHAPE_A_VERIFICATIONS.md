# Shape A verifications — the per-class
# F1/F2 identities and side-condition
# discharges, Cycle 1040 target 2

status: PROVEN (the class-wide hypotheses
of sec.1 are proved from the class
description alone; the branch discharges
of secs.2-3 are the Cycle 1036 Stage V
discharges instantiated with each class's
explicit witness; the finite check each
class rests on was executed exactly under
cycle1040/shapea/PREREG.md, controls
(S0)-(S2) PASS, gates (S3)-(S4) PASS on
every class, 0 voided)
provenance: cycle 1040 coordinator;
registration cycle1040/shapea/PREREG.md
(SHA-256 b8728cd671533ec822f66fc5ba73e6
c6b3360daac0c229632108d88ddae5911c);
script cycle1040/shapea/shapea.py;
per-class register cycle1040/shapea/
passes.csv and shapea_results.json
recompute: python3 cycle1040/shapea/shapea.py

## 0. What is verified, and where the
##    per-class data lives

The enumeration (PREREG secs.1-2) found
29,850 BOX PASSes: 836 at branch 1 (one
per passing (c, D) pair) and 29,014 at
branch 2 (one per passing subclass),
over 4,122 distinct (c, D) pairs,
c in C59, D in [2, 500]. Every BOX PASS
passed both gates — (S3) the Cycle 1037
full-image sweep agreement on every
population member, and (S4) the exact
Fraction identity gate at the class
witness on every population member —
0 voided. As (c, branch, modulus,
residue-set) classes, the passes are
21,300 distinct classes (6,286 of them
arise from more than one (c, D) pair;
the class statement is the same, the
enumerated D that generated it differs).

For each pass, passes.csv files: c, the
enumerated D, branch, the class modulus
and residue set, the forced divisor, the
witness d2*, for branch 1 the constant
a = (1 + d2*)/c, the class's exact
density among primes = 1 (mod 24), the
number of B5 population primes in the
class, and how many are budget-
exceptional. This file supplies the
proof content that turns each register
line into a FORMULA VERIFIED class
result: secs.1-3 are stated once, for an
arbitrary register line, and sec.4 works
four instances in full. No register line
needs anything beyond its own filed
(c, branch, modulus, residues, forced,
witness) and secs.1-3.

## 1. The two class-wide hypotheses,
##    proved from the class description

A register line rests on exactly two
hypotheses about its witness d2*:

 (H-div) d2* | K_c(n) for every prime n
         of the class;
 (H-cong) branch 1: d2* = -1 (mod c);
         branch 2: d2* = -n (mod c) for
         every n of the class.

Both are proved from the class
description alone, uniformly for every
register line:

(H-div): d2* is a divisor of the forced
divisor Df (branch 1: Df = D(N, c) at
modulus L; branch 2: Df = D2(n0) at
modulus L2) — it is chosen as the
smallest such divisor in the target
residue (PREREG sec.2). By the forced
divisor's definition (cycle1039/theory/
UNIFORM_CLASS_SCOPING.md sec.2),
Df = gcd{ K_c(n) : n in the progression }
divides K_c(n) for every n of the
progression, hence for every prime of
the class. So d2* | Df | K_c(n). (This
is the monotonicity step: box(Df)
subseteq I(n, c); d2* realises the
target inside box(Df), so the target is
in I(n, c) with the SAME divisor d2* for
every member.) The run additionally
asserted d2* | K_c(n) on every
population member of every class inside
gate (S4) — 0 failures — but the proof
is the gcd argument, not the assertion.

(H-cong): branch 1's target -1 (mod c)
is constant; d2* was chosen in that
residue. Branch 2: the subclass modulus
L2 = lcm(L, c) is a multiple of c, so
n (mod c) = n0 (mod c) for every n of
the subclass, and d2* was chosen in the
residue -n0 (mod c); hence
d2* = -n (mod c) on the whole subclass.

With (H-div) and (H-cong) in hand, the
branch discharges of the Stage V record
(cycle1036/theory/STAGE_V_RECORD.md
secs.1-2) apply verbatim with the
record's generic d2 replaced by the
class's d2*. They are written out in
secs.2-3 in that instantiated form.

## 2. Branch 1 — discharge (F1
##    instantiated on a class)

Class data: c in C59, class modulus L,
residue set R(c, D), forced divisor Df,
witness d2* | Df with d2* = -1 (mod c).
For every prime n of the class, set
 K := K_c(n) = (n + c)/4,
 a := (1 + d2*)/c,
 sigma := K * a,
 triple := (K, sigma * n, n * a * K / d2*).

Identity: the Lemma 2.1 identity
1/K + 1/(sigma*n) + (c*sigma - K)/
(n*sigma*K) = 4/n is a rational identity
in (n, c, sigma), sympy-verified in
Cycle 1036 (stageV_results.json:
lemma21_identity_simplifies_to = 0);
with t := c*sigma - K = K*d2* (below),
the third term is 1/(n*a*K/d2*), so the
triple above satisfies 4/n = 1/x + 1/y
+ 1/z as a rational identity.

Side conditions, DISCHARGED given
(H-div), (H-cong):
 - a is a positive integer: by
   (H-cong); a >= 1 since d2* >= 2
   (d2* = 1 would force c | 2, and
   c >= 3).
 - c*sigma > K: c*sigma = c*K*a and
   c*a = 1 + d2* >= 3 > 1.
 - t := c*sigma - K = K*(c*a - 1)
   = K*d2* exactly (since c*a = 1 + d2*).
 - t | n*sigma*K: n*sigma*K = n*a*K^2
   and t = d2*K, quotient n*a*K/d2*, an
   integer because d2* | K by (H-div).
   Hence the third denominator
   n*a*K/d2* is a positive integer.
 - positivity: n >= 73 > c on the class
   (primes = 1 (mod 24)), so K >= 19
   and every denominator is positive.
EXISTENCE: discharged — the witness is
explicit (d2* divides K on the whole
class by (H-div)); no obligation
remains. Outcome for every branch-1
register line: **FORMULA VERIFIED** on
its class — a covering result for that
class, labelled exactly so (PREREG
sec.5 fence).

## 3. Branch 2 — discharge (F2
##    instantiated on a subclass)

Class data: c in C59, subclass modulus
L2, single residue n0, forced divisor
D2, witness d2* | D2 with
d2* = -n0 (mod c). For every prime n of
the subclass, set
 K := K_c(n),
 tau := (n + d2*)/c,
 w := K / d2*,
 delta := tau * w,
 triple := (K, delta * n, delta * d2*).

Identity: with u = n, v = d2*,
delta = (u + v)*n*K/(u*v*c), the
identity 1/K + 1/(delta*u) + 1/(delta*v)
= 4/n is a rational identity in
(n, c, d2*), sympy-verified in Cycle
1036 (stageV_results.json:
twisted_identity_simplifies_to = 0).

Side conditions, DISCHARGED given
(H-div), (H-cong):
 - tau is a positive integer:
   c | n + d2* because n = n0 (mod c)
   on the subclass and d2* = -n0
   (mod c) by (H-cong); n + d2* > 0.
 - w is a positive integer: d2* | K by
   (H-div).
 - delta integrality: delta
   = (n + d2*)*K/(d2* * c) = tau * w;
   the two factors of the denominator
   are killed by the two hypotheses
   separately (c by the congruence,
   d2* by divisibility).
 - positivity: all quantities positive
   (n >= 73 > c as in sec.2; d2* >= 1 —
   branch 2 admits d2* = 1, when the
   target is 1 (mod c); the discharge
   above covers it unchanged).
EXISTENCE: discharged — explicit
witness, as in sec.2. Outcome for every
branch-2 register line: **FORMULA
VERIFIED** on its subclass — a covering
result for that subclass, labelled
exactly so.

## 4. Four instances worked in full

(i) F3 recovered (control (S1)'s class):
c = 3, D = 5, branch 1. Class
{97} (mod 120); forced 5; witness
d2* = 5; a = (1 + 5)/3 = 2. Triple:
(K_3, 2*K_3*n, 2*n*K_3/5) — F3's filed
formula (cycle1036/theory/
STAGE_V_RECORD.md sec.3) exactly.
Density 1/4 among primes = 1 (mod 24);
3,646 B5 members, 784 budget-
exceptional — the run's counts agree
with Stage V's filed counts exactly.

(ii) A pass the enumerated D alone does
not give: c = 11, D = 7, branch 1.
Class {73} (mod 168); the forced
divisor is D(N, 11) = gcd(21, 42) = 21,
a proper multiple of D = 7. box(7) at
11 is {1, 7} and does NOT contain the
target 10; box(21) at 11 is {1, 3, 7,
10} and does. Witness d2* = 21,
a = (1 + 21)/11 = 2. Triple:
(K_11, 2*K_11*n, 2*n*K_11/21).
Density 1/6; 2,425 B5 members, 0
budget-exceptional. (269 of the 836
branch-1 passes are of this kind: the
companion check target in box(D) fails
and the pass comes from the forced
divisor proper — the scoping's check is
the forced-divisor box, PREREG sec.2,
and the companion is filed per pair in
classes.csv so the two are never
conflated.)

(iii) The largest branch-2 class:
c = 15, D = 2, branch 2. Subclass
{73} (mod 120); forced 2; witness
d2* = 2 (target -73 = 2 (mod 15)).
tau = (n + 2)/15, w = K_15/2,
delta = tau*w; triple
(K_15, delta*n, 2*delta). Density 1/4;
3,608 B5 members, 846 budget-
exceptional.

(iv) A witness-1 branch-2 class:
c = 7, D = 2, branch 2. Subclass
{97} (mod 168); forced 2; the target is
-97 = 1 (mod 7), realised by the
divisor d2* = 1 of K_7. tau = (n + 1)/7,
w = K_7, delta = tau*K_7; triple
(K_7, delta*n, delta). Density 1/6;
2,430 B5 members, 0 budget-exceptional.

## 5. Verdict and fence

Every one of the 29,850 register lines
is FORMULA VERIFIED on its class
(21,300 distinct classes): the F1/F2
identity is unconditional on the class,
with the explicit uniform d1 = 1
witness d2* and no search. Each is a
covering result FOR THAT CLASS ONLY.
The union of the verified classes is
the set of congruence classes filed in
passes.csv — reported as that set,
never as progress language about the
conjecture as a whole. Nothing here
certifies any prime outside a verified
class, and every prime of every class
already had a Thm 2.3 witness (the
Stage R table): what a verified class
adds is the explicit uniform formula on
the class, at exactly that scope.

fidelity: signed by the Cycle 1040
coordinator acting as checker (standing
same-author limitation, stated in
cycle1040/FINDINGS.md): the discharge
text of secs.2-3 re-read against
cycle1036/theory/STAGE_V_RECORD.md
secs.1-2 line by line (the instantiated
formulas, the t = d2*K and
delta = tau*(K/d2*) steps, and the
positivity arguments are the record's
own, with d2 replaced by the class
witness and the record's open existence
obligation replaced by sec.1's proof);
the forced-divisor definition and
monotonicity re-read against
cycle1039/theory/UNIFORM_CLASS_SCOPING.md
secs.2-3; the box definition against
cycle1037/divobl/PREREG.md sec.1 and
cycle1038/theory/CHAIN_PROOF.md sec.1.
No novelty is claimed for any of this
(the F1/F2 families and F3 carry Cycle
1036's label: not audited against the
source text).
