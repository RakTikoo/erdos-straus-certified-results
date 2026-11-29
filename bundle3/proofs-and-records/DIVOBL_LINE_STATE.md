# The (DIV-OBL) line — state after
# Cycles 1037-1040
# Cycle 1040 target 3. A boundary filing:
# what is decided, at which c-range, on
# which classes, and what remains.

status: COMPUTED (a state filing over
the filed records of Cycles 1036-1040,
each cited at its own grade; no new
computation and no new claim originates
here)
provenance: cycle 1040 coordinator;
sources: cycle1036/theory/
STAGE_V_RECORD.md; cycle1037/FINDINGS.md;
cycle1038/theory/CHAIN_PROOF.md;
cycle1039/FINDINGS.md and cycle1039/
theory/UNIFORM_CLASS_SCOPING.md;
cycle1040/FINDINGS.md and cycle1040/
theory/SHAPE_A_VERIFICATIONS.md
recompute: n/a (state filing)

## 0. The route

Cycle 1036's formula mining reduced the
Thm 2.3 construction at d1 = 1 to two
one-divisor forms (CONDITIONAL IDENTITY
families F1/F2): at any c = 3 (mod 4),
branch 1 needs a divisor of K_c
congruent to -1 (mod c); branch 2 needs
a divisor congruent to -n (mod c);
given the divisor, every other side
condition discharges in closed form.
The (DIV-OBL) line is the attack on
those two divisor-existence obligations.
Everything below is about that route
only: every population prime already
has a Thm 2.3 witness (the Stage R
table), and nothing on this line is a
statement about the conjecture outside
the labelled class results of sec.4.

## 1. Decided per prime at c <= 59
##    (Cycle 1037)

Against the FULL divisor-residue image
of K_c (not the kernel's recorded
divisor): at the canonical (c, branch),
the obligation is satisfiable for 2,992
of 3,054 exceptional primes; at some
c in C59, for 3,047 of 3,054. Failure is
exactly characterised on the measured
population (OBSERVATION, zero
exceptions): the target always lies in
the subgroup H at canonical c, and
failure is exactly target in H \ I1 — a
pure exponent-box reach failure (all
101 canonical failures type-B; type-H
= 0). The 7 primes with no satisfiable
obligation at any c <= 59: 2521, 21841,
436801, 496609, 695689, 944329, 1430641.
These classes are data-defined; the
measurement is not a covering result.

## 2. The criterion (Cycle 1038)

(DIV-OBL-CHAIN) is PROVEN at statement
level for exponent boxes in a finite
abelian group: (CHAIN-SAT) and the
reached-set form of (CHAIN-REACH), with
the iterated-reach corollary and its
death step. It gives a decidable
factorisation-only sufficient condition
for I1(n, c) = H(n, c) at a given
(n, c) and the exact language for any
fixed-c class obligation proof. It
certifies no prime and discharges no
class obligation by itself.

## 3. The route's range beyond 59, and
##    d1 > 1 (Cycle 1039)

The 7 holdout primes ALL have the
d1 = 1 form at some c in (59, 199] —
34 found entries, each gate-verified;
the c is per-prime and data-defined
(2521 only at (87, branch 2, d2 = 2)).
At canonical c, the d1 > 1 forms are
supported by the on-disk machinery and
measured: every one of the 7 primes'
recorded d1 admits a fully passing
pair. Descriptive observation (not a
claim): on the 14 (prime, branch) test
cases the passing-d1 set equals the
residue-condition set — the per-pair
conditions cut nothing at canonical c
on this test set. There is no
residue-only d1 > 1 class theory on
disk; the d1 > 1 content is per-prime
measurement, not a class result.

## 4. Decided uniformly, by class:
##    Shape A (Cycles 1039-1040)

Uniform-class scoping (Cycle 1039):
inside a congruence class, the only
class-determined factor datum is the
forced divisor D(N, c); Shape A
(uniformity via the forced divisor) is
LIVE and decidable from the class
description alone; Shape B (uniform
(CHAIN-SAT)) is NOT LIVE; Shape C
(uniformity via the free part) is
STATABLE, NOT LIVE — its decider is the
gated analytic machinery ((U1)/B-rem).

The Shape A deciding computation
(Cycle 1040, PREREG-frozen, controls
(S0)-(S2) PASS, gates (S3)-(S4) PASS,
0 voided) over c in C59 and forced
divisor D in [2, 500]:

 - 7,485 (c, D) pairs enumerated;
   3,245 have an EMPTY class (the
   congruences n = 1 (mod 24) and
   D | K_c(n) are incompatible);
   4,240 are non-empty.
 - 29,850 class results are FORMULA
   VERIFIED (836 branch-1 classes +
   29,014 branch-2 subclasses; 21,300
   distinct (c, branch, modulus,
   residue-set) classes over 4,122
   pairs): on each, the F1/F2 identity
   is unconditional with the explicit
   uniform witness filed in
   cycle1040/shapea/passes.csv, and
   the Stage V discharge is filed in
   cycle1040/theory/
   SHAPE_A_VERIFICATIONS.md. Each is a
   covering result for its class only.
 - 118 non-empty pairs are
   MECHANISM-SILENT at both branches:
   the forced-divisor check fails, which
   by the scoping decides nothing about
   the obligation on those classes.
   The silent pairs split 59 at c = 3
   and 59 at c = 27, over the IDENTICAL
   D set: exactly the D in [2, 500] all
   of whose prime factors are = 1
   (mod 3) (7, 13, 19, ..., 49, 91,
   ..., 499). At c = 3 this is verified
   exactly on the grid: the check fails
   iff the forced divisor has no prime
   factor = 2 (mod 3), i.e. iff no
   divisor of it is = 2 (mod 3); at
   c = 27 the same obstruction operates
   one level up (a divisor = -1 (mod 27)
   would reduce to a divisor = 2
   (mod 3)).
 - Descriptive in-range coverage (a
   measurement about the B5 population,
   not a density claim): 14,350 of the
   14,375 population primes lie in at
   least one verified class (3,032 of
   the 3,054 exceptional). The 25
   population primes in NO verified
   class at this grid: 2521, 21841,
   118801, 219409, 430081, 436801,
   496609, 529489, 539449, 583801,
   619921, 695689, 706729, 800209,
   878089, 924361, 944329, 972721,
   1016929, 1047841, 1071841, 1102921,
   1282009, 1430641, 1450849 (22
   exceptional, incl. all 7 holdouts;
   3 non-exceptional: 800209, 924361,
   972721). Consistency: 94 of the 101
   Cycle 1037 canonical failures have a
   satisfiable obligation somewhere in
   C59; 89 of the 101 lie in a verified
   class — the class route is strictly
   weaker than per-prime satisfiability,
   as it must be (it uses only the
   forced divisor).

## 5. What remains — the route's
##    boundary

(a) Classes not of Shape A form. Any
    class on which the obligation holds
    only through the free part of K_c
    (the witness varying with n) is
    Shape C: a factor-existence
    statement over a progression. Its
    decider is the analytic machinery —
    (U1) NOT SUPPLIED, B-rem (G1-G6)
    UNDISCHARGED — not class data. The
    118 mechanism-silent pairs and the
    classes of the 25 uncovered primes
    are concrete instances whose
    uniform treatment, if any, lives
    here or under (b)/(c).
(b) Shape A beyond the registered
    grid. The check is decidable per
    (c, D) at any range by the same
    finite computation (CRT class + gcd
    + box); D > 500 and fixed c > 59 are
    uncomputed, not undecidable. No
    extension is charged; the grid as
    filed is the decided region.
(c) The 7 holdout primes (and the
    other 18 uncovered primes) have no
    verified class at the registered
    grid: their d1 = 1 forms exist only
    at data-defined c in (59, 199]
    (sec.3), which is a per-prime
    measurement, not a covering result.
    A fixed-c class covering any of
    them would have to come from (a)
    or (b).
(d) d1 > 1 uniform theory: none on
    disk (sec.3). A class-level d1 > 1
    obligation would need a residue-
    only collapse of the per-pair
    conditions, which the record does
    not supply.

The line's state in one line: the
d1 = 1 obligations are DECIDED per
prime within c <= 59 (Cycle 1037),
their reach criterion is PROVEN
(Cycle 1038), their range is measured
to c <= 199 for the boundary primes
(Cycle 1039), and their uniform
class form is DECIDED at the Shape A
grid (Cycle 1040) — everything past
that is Shape C behind the analytic
gate, Shape A outside the filed grid,
or a d1 > 1 theory that does not yet
exist on disk.

fidelity: signed by the Cycle 1040
coordinator acting as checker (standing
same-author limitation, stated in
cycle1040/FINDINGS.md): every number
above re-read against its filed record
(Cycle 1037 FINDINGS sec.2; Cycle 1038
CHAIN_PROOF header and sec.0; Cycle
1039 FINDINGS secs.2-3 and the
UNIFORM_CLASS_SCOPING verdicts; Cycle
1040 FINDINGS sec.2 and the passes
register). No novelty is claimed for
anything on this line (Rule 6 label:
not audited against the source text).
