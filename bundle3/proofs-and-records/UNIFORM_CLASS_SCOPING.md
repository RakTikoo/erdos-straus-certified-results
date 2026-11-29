# Uniform-class scoping — the (DIV-OBL)
# line's open continuation
# Cycle 1039 target 3. Scoping only: nothing
# here is proved beyond the elementary
# statements proved in-line in secs.2-3
# (the forced-divisor gcd and monotonicity,
# which are proved where stated); the
# verdicts are scoping verdicts per shape.

status: COMPUTED (scoping; no scored run;
its inputs are the PROVEN (DIV-OBL-CHAIN)
criterion of cycle1038/theory/
CHAIN_PROOF.md, the Cycle 1037 measurement
and scoping, and the Cycle 1036 Stage V
record, each at its filed grade)
provenance: cycle 1039 coordinator; sources
read at source this cycle:
cycle1038/theory/CHAIN_PROOF.md (the chain
data the criterion consumes, sec.4's two
qualifications); cycle1037/theory/
DIVOBL_SCOPING.md sec.4 (the covering terms
and the c = 3 remark of its fence (ii));
cycle1036/theory/STAGE_V_RECORD.md sec.3
(F3, the instance to be recovered)
recompute: n/a (scoping; the one arithmetic
check it rests on — sec.5's D = gcd(25, 30)
= 5 and box {1, 2} at c = 3 — is exact and
stated in-line)

## 0. The question

(CHAIN-REACH) is PROVEN (Cycle 1038): at a
given (n, c), the F1/F2 obligation holds iff
the target's coset coordinates along the
K_c chain are simultaneously box-realised.
The (DIV-OBL) line's open continuation asks
for the UNIFORM form: pairs (fixed c,
a priori class N) — N a congruence class or
a forced factor pattern, stated in advance,
not read off data — on which the obligation
holds for EVERY n in N, where the uniformity
is DECIDABLE FROM THE CLASS DESCRIPTION
ALONE: a finite check on (c, the class
parameters) that settles every member at
once, without factoring any member's K_c.

This scoping answers: what data the chain
condition consumes (sec.1); how those data
vary with n inside a congruence class
(sec.2); and, per candidate shape, whether
uniformity is so decidable — Shape A
(forced divisor): LIVE (sec.3); Shape B
(uniform (CHAIN-SAT)): NOT LIVE (sec.4);
F3 recovered as a Shape A instance (sec.5);
Shape C (uniformity via the free part):
STATABLE, NOT LIVE, with the obstruction
named (sec.6). Verdicts and the covering
fence: sec.7.

## 1. What the chain condition consumes

Per (n, c), exactly the following
(cycle1038/theory/CHAIN_PROOF.md sec.4):
the ordered factor data of K_c — for each
distinct prime factor q_i of K_c coprime
to c, its residue r_i = q_i (mod c) and its
exponent a_i — from which the chain
subgroups H_j and indices s_j are derived;
and the target: -1 (mod c) for branch 1,
-n (mod c) for branch 2. Nothing else about
n enters: the lemma sees n only through
the branch-2 target. (CHAIN-SAT) consumes
all of it (every step's a_j against
s_j - 1); (CHAIN-REACH) consumes all of it
(the remainder recursion runs over every
step). Any uniform version must therefore
control, for every n in N: the residues,
the exponents, the derived s_j, and (for
branch 2) n (mod c).

## 2. How the data vary inside a
##    congruence class

Fix c = 3 (mod 4) and a congruence class
N = {primes n = n0 (mod M)} with 4 | M and
n0 = -c (mod 4), so K_c(n) = (n + c)/4 is
integral on N (the pilot's population has
n0 = 1 (mod 24), which satisfies this for
every c = 3 (mod 4)). K_c(n) is affine in
n: K_c(n0 + Mt) = (n0 + c)/4 + (M/4) t.

(i) The branch-2 target is class-determined
iff c | M: then n (mod c) is constant on
N. If c does not divide M, -n (mod c)
varies over N and no uniform branch-2
statement is even statable at the class's
own modulus — the repair is free (pass to
the class mod lcm(M, c)), so this is a
normalisation, not an obstruction. The
branch-1 target is constant always.

(ii) The factor data are NOT
class-determined. What the class determines
is exactly the FORCED DIVISOR

 D(N, c) := gcd{ K_c(n) : n in the
            arithmetic progression n0 (mod M) }
          = gcd( (n0 + c)/4, M/4 ),

the gcd of the values of an affine function
over a progression being the gcd of its
constant term and its step. Every prime
power dividing D(N, c) divides K_c(n) for
every n in N; D(N, c) is the largest integer
with that property over the progression
(a prime-restricted gcd over the class's
prime members could in principle be larger
by accident across members, but it is not
determined by the class description, so the
description-decidable forced divisor is
D(N, c) as defined). Every other prime
power p^e divides K_c(n) only on a proper
sub-progression (the members with
n = -c (mod 4 p^e) inside N, when
compatible), and the free part of the
factorisation — the number of free prime
factors, their residues mod c, their
exponents, and the chain indices s_j at
every step past the forced prefix — varies
within N in the strong sense: the values
K_c(n)/D(N, c) run over a coprime-step
progression, which contains both primes
and highly composite integers, so chain
length, residue sets and s_j all genuinely
vary. No congruence on n determines them.

(iii) The one class-friendly direction is
MONOTONICITY of the box image under
divisibility: if D | K then every divisor
of D is a divisor of K, so at the same c,

 box(D) subseteq I(n, c)  for every n in N
 with D | K_c(n),

where box(D) is the divisor-residue image
of D's own factorisation with D's own
exponents. The forced part therefore gives
a class-wide LOWER bound on the image; the
free part can only enlarge it.

## 3. Shape A — forced-divisor classes:
##    LIVE, decidable

Candidate shape: (c, N) as in sec.2, the
uniform obligation asserted via the forced
divisor alone.

Deciding check (finite, on the class
description alone): compute D = D(N, c);
factor D; compute box(D) at c; test
target in box(D) — branch 1 target -1
(mod c); branch 2 requires c | M
(sec.2(i)) and tests -n0 (mod c).

If the check PASSES, uniformity is not
merely decidable but PROVED by sec.2(iii):
the target is the residue of a divisor of
D, hence of K_c(n), for every n in N — the
obligation holds on all of N, and by
Cycle 1036's discharge the F1/F2 identity
at c applies to every prime of N with that
divisor. If the check FAILS, this mechanism
decides nothing either way (Shape C,
sec.6).

Finite forced factor patterns are
subsumed: requiring p_1^{e_1} ... p_r^{e_r}
| K_c for all n in N is a congruence
condition on n (modulo 4 p_1^{e_1} ...
p_r^{e_r}, by CRT), so such a "pattern
class" is a congruence class with enlarged
M, and its forced divisor (a multiple of
the pattern, computed by the gcd) is the
strongest form of the same check. There is
no separate pattern species at the finite
level.

Named deciding computation for finding
Shape A pairs (named here, NOT charged):
for each c in C59, for each integer D with
2 <= D <= 500, form the class
N_{c,D} = {n = 1 (mod 24) : D | K_c(n)}
(a union of residue classes modulo
lcm(24, 4D); nonemptiness and the classes
decided by CRT), compute D(N_{c,D}, c) by
the sec.2 gcd, and run the check of this
section for both branch targets. 15 x 499
(c, D) pairs, each a CRT + gcd + box
computation — a small exact computation
whose positives are proved uniform
obligations (covering fence, sec.7).

## 4. Shape B — uniform (CHAIN-SAT) on a
##    class: NOT LIVE

Candidate shape: (CHAIN-SAT)'s conclusion
I1(n, c) = H(n, c), with its step condition,
holding uniformly on a congruence class N,
decidable from the description.

Obstruction: (CHAIN-SAT) is a statement
about ALL of H(n, c), and H(n, c) is not
class-determined (sec.2(ii)): the free
factors' residues generate whatever
subgroup they generate, member by member,
and the step indices s_j at free steps are
equally free. A class description fixes
neither the group to be saturated nor the
conditions at the free steps, so no finite
check on (c, N) decides uniform saturation
in general. Verdict: NOT LIVE as a general
shape.

Degenerate exception, stated exactly: when
the ambient group is small enough that the
forced part already pins both H and the
box. At c = 3, (Z/3)x = {1, 2}: if
2 in box(D(N, 3)) then I1(n, 3) contains
{1, 2}, so I1 = H = (Z/3)x for every
n in N — uniform (CHAIN-SAT) holds and is
decided by Shape A's own check (at c = 3
the two targets coincide with 2 on the
population, n = 1 (mod 3)). F3's class is
this case (sec.5). Such instances are
recognisable per (c, D) inside the sec.3
computation (box(D) already equals the
largest subgroup the free part could
generate); they do not constitute a second
live shape.

## 5. F3 recovered as a Shape A instance

F3 (Cycle 1036, FORMULA VERIFIED): c = 3,
class C = {primes n = 97 (mod 120)},
witness (d1, d2) = (1, 5) on the whole
class, discharged in the Stage V record by
"5 | K_3 on C".

Shape A check, exactly: M = 120,
(n0 + c)/4 = (97 + 3)/4 = 25, M/4 = 30,
D(C, 3) = gcd(25, 30) = 5. box(5) at c = 3
over the factorisation 5^1 is
{5^0, 5^1} (mod 3) = {1, 2}. Branch-1
target -1 (mod 3) = 2 is in box(5): the
check PASSES, and the realising divisor is
5 itself — F3's d2. Branch 2: 3 | 120 and
n (mod 3) = 97 (mod 3) = 1 on C, so the
branch-2 target is also 2 (the targets
coincide at c = 3, as Cycle 1037's sweep
recorded on every row). F3 is therefore
RECOVERED as an instance of Shape A — the
same shape, not a different one: its
discharge is the forced-divisor check at
D = 5, with the explicit witness and the
full Stage V side-condition discharge
being the content F3 adds on top of the
bare obligation.

## 6. Shape C — uniformity via the free
##    part: STATABLE, NOT LIVE

Candidate shape: uniformity asserted not
through a fixed forced divisor but through
the free part — "for every n in N, SOME
divisor of K_c(n) hits the target, the
witness varying with n." Its exact content
at c = 3 is the Cycle 1037 scoping's
fence-(ii) remark: the obligation there is
"K_3 has a prime factor = 2 (mod 3)", and
a class forcing that without forcing a
specific factor is asserting a
factor-existence statement about the
values of an affine function on a
progression.

That is a sieve-flavoured existence claim,
not a class-description computation: no
finite check on (c, N) decides it, and the
pilot's machinery for statements of this
species is the analytic line — (U1) NOT
SUPPLIED, B-rem (G1-G6) UNDISCHARGED,
which gates exactly this kind of
factor-distribution assertion over
progressions. Verdict: STATABLE (it is a
precise statement shape, and it is the
form any large-class uniform obligation
would have to take), NOT LIVE (no decider
on disk; its decider is the gated analytic
machinery or a new idea not in the
record). It re-opens only with that
machinery, or if a Shape A computation
(sec.3) unexpectedly covers the classes of
interest without it.

This is the honest boundary of the uniform
programme: everything decidable from a
class description alone is Shape A
(finite, forced, thin classes); everything
beyond it is sieve.

## 7. Verdicts and the covering fence

Per candidate shape:
 - Shape A (congruence / finite forced
   pattern, via the forced divisor):
   LIVE — decidable from the class
   description alone by the sec.3 check;
   F3 recovered as an instance (sec.5);
   deciding computation for further pairs
   named in sec.3, not charged.
 - Shape B (uniform (CHAIN-SAT)):
   NOT LIVE — H and the free chain steps
   are not class-determined (sec.4);
   degenerate small-group instances are
   decided inside Shape A's check.
 - Shape C (uniformity via the free part):
   STATABLE, NOT LIVE — its decider is
   the gated analytic machinery (sec.6).

Covering fence, binding on anything this
scoping ever feeds: a uniform obligation
at a fixed c on an a priori class N makes
F1/F2 unconditional identities on N — that
IS a covering result FOR THE CLASS N
(every prime in N receives the explicit
d1 = 1 witness at c, with no search), and
it must be labelled exactly so if ever
proved. It covers only N; the conjecture
needs every class; nothing here certifies
any prime outside a proved class. F3 at
c = 3 on n = 97 (mod 120) remains the one
proved instance on disk, and it sits in
classically covered territory (Stage V
record sec.3's fences stand). The (DIV-OBL)
line's open continuation is hereby scoped
to: Shape A's named computation (a future
charge, if any) and Shape C behind the
analytic gate. No other uniform shape is
live.

fidelity: signed by the Cycle 1039
coordinator acting as checker (standing
same-author limitation, stated in
cycle1039/FINDINGS.md): the chain data of
sec.1 re-read against
cycle1038/theory/CHAIN_PROOF.md sec.4;
the covering terms and the c = 3 remark
against cycle1037/theory/DIVOBL_SCOPING.md
sec.4; F3's statement and discharge
against cycle1036/theory/STAGE_V_RECORD.md
sec.3. The sec.2 gcd fact and sec.2(iii)
monotonicity are proved in-line where
stated; no novelty is claimed for them
(elementary; Rule 6 label: not audited
against the source text, and no novelty
language is used).
