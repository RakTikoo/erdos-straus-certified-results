# CLAIM — the exact statements claimed by this package

> Disclosure: this work is AI-driven analysis submitted for independent
> checking.

This file is the comparator. It states, standalone, exactly what is
claimed. If any summary, headline or description of this package says
more than this file allows, that summary is wrong. Wording rule for
the whole package: no novelty, priority or exclusivity language is
used or implied anywhere; the novelty status is the graded statement
in NOVELTY.md and nothing stronger.

## Component 1 — the certified extremal set

Definitions (frozen). For a prime n with n = 1 (mod 24), let
B_7(n) = int((ln n)^7). For each prime p = 3 (mod 4) with p <= B_7(n)
such that n is a quadratic non-residue mod p (an "NR shift"), let
K = (n + p)/4, let qs be the distinct prime factors of K, k = len(qs),
let c_g be the subset-product counts of qs modulo p,
R = sum_g c_g^2, N_{-1} = sum_g c_g * c_{-g mod p},
margin(n, p) = (p - 1) * N_{-1} / 4^k,
PhiS = (p - 1) * R / 4^k, Hord = lcm_i ord_p(q_i), m = (p - 1)/Hord,
budget gap g(n, p) = PhiS - 2m. H(n) is the maximum of margin(n, p)
over the NR shifts; G(n) is the minimum of g(n, p); C(n) is the
number of NR shifts.

CLAIM 1 (a certified computational result at its stated bounds).
For each of the 21 primes n listed in extremal_set/certificates.json —
193, 3361, 4153, 8017, 52081, 137713, 140617, 144817, 391393, 460777,
1793017, 1986097, 2060137, 2074417, 2183833, 2595793, 3380017,
4269721, 12331897, 23465017, 39579313 — margin(n, p) is exactly 0 at
every NR shift p <= B_7(n); equivalently H(n) = 0 at A = 7. For each
n the certificate data in extremal_set/certificates.json states
B_7(n), C(n), G(n), the argmin configuration(s) attaining G(n), and
(for 17 of the 21) the first 25 NR-shift configurations; each entry
was established by two independent full-range computations agreeing
on C(n) and on a margin-positive count of 0, plus a brute-force
sample check, as detailed per prime in certificates.json and in
extremal_set/source_data/.

CLAIM 1a (hardest member, comparative within this set only).
Within the 21 primes of Claim 1, the smallest G value is attained by
n = 391393, with G(391393) = 3/16. This is a comparison inside the
set; it asserts nothing about any prime outside the set.

CLAIM 1b (completeness, range-scoped). The censuses behind the
source data decided every prime in the ranges [100, 10^6],
(10^6, 2*10^6] and (2*10^6, 10^7]; within those ranges the H = 0
primes are exactly the 18 listed members not exceeding 10^7. Beyond
10^7, the tranche ranges (10^7, 2*10^7] and (2*10^7, 4*10^7] were
decided at the same screen scope, contributing exactly 12331897,
23465017 and 39579313 respectively as the additional H = 0 members
found there. No completeness is claimed for n > 4*10^7, and whether
G < 3/16 occurs for any prime is not decided by this package.

## Component 2 — the SIEVE-beta(151, 5) decision

The statement SIEVE-beta(151, 5) is the instance (p, d) = (151, 5)
of the statement family SIEVE-beta(p, d) inside Dahan's framework
for the Erdős–Straus problem, specialised as follows (the formalised
form is lean/SieveBeta.lean): there exists a prime n with
(i) n = 1 (mod 24); (ii) n is a quadratic non-residue mod 151;
(iii) for every prime divisor q of (n + 151)/4, every discrete log
of q base 6 mod 151 is divisible by 5; (iv) the gcd of all such
factor logs together with 150 is exactly 5; (v) 2 divides
(n + 151)/4.

CLAIM 2. SIEVE-beta(151, 5) is TRUE, witnessed by n = 1321:
1321 is prime, 1321 = 1 (mod 24), 1321 is a non-residue mod 151,
K = (1321 + 151)/4 = 368 = 2^4 * 23, the factor logs are
log_6(2) = 70 and log_6(23) = 115, both divisible by 5, and
gcd(70, 115, 150) = 5 exactly. The count of such primes up to 10^6
is N_{151,5}(10^6) = 321, with 1321 the smallest; the clause-by-clause
attrition is 78,498 primes up to 10^6 -> 9,732 after (i) -> 4,926
after (ii) -> 321 after (iii) -> 321 after (iv) -> 321 after (v).
Evidence: two independent implementations (sieve_beta/count_main.py
and sieve_beta/count_check.py) agree on the count and on the full
321-entry hit list (sieve_beta/count_output.json,
sieve_beta/count_check_output.json), and the formalised statement
is proved in Lean (lean/SieveBetaWitness.lean: theorem
sieveBeta151_5_witness, core Lean only, no Mathlib, zero sorry,
axioms [propext, Quot.sound]).

CLAIM 2a (what Claim 2 is not). Claim 2 is a decided instance of a
named statement inside Dahan's framework. It is not progress on the
Erdős–Straus conjecture itself, and nothing in this package claims
or implies such progress. The general statement SIEVE-beta(p, d)
for d > 1 remains open; deciding it would require an analytic
argument (an all-factor control input) that this package does not
contain. The witness n = 1321 was already present in the underlying
research programme's internal files before the counting and Lean
work packaged here; this component consolidates and machine-checks
that instance, and makes no discovery claim for it.

## Component 3 — the shift-7 pattern-level lemmas

Definitions. For a prime n = 1 (mod 24), let K_7 = (n + 7)/4, let
qs be the distinct prime factors of K_7, k = len(qs), let c_g be
the subset-product counts of the residues of qs in (Z/7)*, and
R = sum_g c_g^2. With PhiS = 6R/4^k and m = [G : H] the index of
the subgroup the residues generate, the pattern ratio at shift 7
is PhiS/(2m). These quantities are this programme's own, built on
the setup of Dahan's Paper II, Theorem 9.4; Dahan's papers do not
define them. Full statements and proofs are in shift7_lemmas/.

CLAIM 3A (quantitative cap only). Let n be prime, n = 1 (mod 24),
with (n/7) = +1. If K_7 has a distinct prime factor that is a
non-residue mod 7, then PhiS/(2m) <= 3/4. The qualitative content
behind this statement — a non-residue factor of K_7 makes shift 7
succeed and forces mu-tilde_7(-1) > 0 — is Dahan's (Paper II,
Theorem 2.9(b), contrapositive, and the section 9.4(d)
sufficient-conditions passage) and is NOT claimed here; Claim 3A
claims only the quantitative ratio cap in the normalisation
above. Corroboration: over all 14,375 primes n = 1 (mod 24) with
n <= 1,521,937, the 3,651 primes in the (n/7) = +1 NR-factor class
have maximum ratio exactly 3/4, with 0 above 3/4
(shift7_lemmas/data/n7qr_results.json).

CLAIM 3B. Let e = (e_1, ..., e_k), k >= 1, be any multiset of
even elements of Z/6 (the log shape of an all-QR shift-7 pattern),
and z = #{i : e_i = 0}. Then 3R = 4^k + 2*4^z, hence the ratio
(1 + 2*4^(z-k))/m <= 3/4, with equality iff m = 2 and z = k - 1.
The all-QR class itself is Dahan's (Paper I, Theorem 4.15;
Paper II, Theorem 2.9(b)); Claim 3B claims the identity and the
cap. Corroboration: over the 3,481 all-QR primes n = 1 (mod 24)
with n <= 1,521,937, the identity holds with 0 violations and
m = 2 for all 3,481 (shift7_lemmas/data/allqr_results.json).

CLAIM 3c (what Claims 3A and 3B are not). Both are pattern-level
statements at a single shift inside Dahan's framework. They
certify nothing about any individual prime; shift 7 is
budget-inadmissible for (n/7) = +1 primes; the open remainder
(N7+-REMAIN) remains open; and neither claim is a claim about
the Erdős–Straus conjecture itself.

## Component 4 — the subgroup-class pattern statements (bundle2/)

Definitions. For an admissible shift ℓ (a prime ℓ = 3 (mod 4))
and a prime n = 1 (mod 24), let K_ℓ = (n + ℓ)/4, qs the distinct
prime factors of K_ℓ, k = len(qs), c_g the subset-product counts
of the residues of qs in (Z/ℓ)*, R = sum_g c_g^2, PhiS =
(ℓ−1)R/4^k, and m = [G : H] the index of the subgroup the
residues generate; the pattern ratio is PhiS/(2m). These
quantities are this programme's own, built on the setup of
Dahan's Paper II, Theorem 9.4. The subgroup H_c(n) is Dahan's
definition (Paper I, section 4.2.2) and is not claimed here.
Full statements and proofs are in bundle2/.

CLAIM 4C ((OGF-PM1), worded as a generalisation). Let ℓ be an
admissible shift and n prime, n = 1 (mod 24), with (n/ℓ) = −1
and ℓ <= (ln n)^6. If every distinct prime factor of K_ℓ is
= ±1 (mod ℓ), then at least one factor is = −1 (mod ℓ),
m = (ℓ−1)/2, R = 4^k/2 exactly, and the ratio PhiS/(2m) is
exactly 1/2. Claim 4C is the uniform generalisation of this
programme's own earlier instances (Cycle 9, Theorem Z19-m, at
ℓ = 19; Cycle 11, Theorem Z43-21, at ℓ = 43) and is claimed
only as such: the new content is the all-ℓ statement, clause
(i)'s derivation of the −1 factor from (n/ℓ) = −1, and the
exact ratio 1/2 in the PhiS normalisation. The qualitative
content — that −1 is in H_c(n), and margin positivity under
factor conditions — is Dahan's (Paper I, Proposition 4.9 and
Theorem 2.9(a); Paper II, section 9.4(d), including (155)(ii))
and is NOT claimed here.

CLAIM 4D (shift-11 identity; cap with its class qualifier). For
any multiset of even elements of Z/10 (the log shape of an
all-QR pattern at shift 11), with the notation of
bundle2/README.md, 5R = 4^k + 2*4^z*L_d, and the sharp cap of
the all-QR class at shift 11 is 5/4: the ratio is exactly 5/4
iff s = 1; for s >= 2 the ratio is <= 15/16. The value 5/4 in
this claim carries its all-QR-class-at-shift-11 qualifier
essentially: a genuine-side sup of 5/4 at shift 11 (the
programme's Cycle 7, a disjoint class) is a different statement.
A cap < 1 for the all-QR class at shift 11 is false. The
companion negative at shifts 19, 23, 31 is the single s = 1
argument applied four times, not four separate results.
Paper II, Theorem 9.4(b)'s Chebyshev orbit identity is named in
the component as the primary-text relative of the filter
evaluation.

CLAIM 4E ((OGF-PM2) classification). The s = 1 test of
bundle2/proofs/SMALL_SUBGROUP_SCOPING.md decides the cap
question (ratio < 1 for every pattern of the class) for
subgroup classes H_0 with h = |H_0| >= 4 at exactly h/4, and,
with Claims 4D and 4F, all ten cap questions of the (OGF-PM2)
family are decided: seven false, three true or decided, as
tabled in bundle2/README.md. The s = 1 shape and its
R = 4^k/2 count occur in the programme's Cycles 7–9
padding/sharpness families and are credited there; the m = 1
prefactor obstruction (via R <= 4^(k−1)) is the programme's
WILD-61 (S1), credited at exactly that scope. The
(31, |H_0| = 10) "cap false" entry is pattern-level: its
killing shape is not realised among the exceptional rows.

CLAIM 4F (shift-19 order-3 identity; and a completeness item).
For a pattern at shift 19 whose residues lie in H_0 = {1, 7, 11},
3R = 4^k + 2*4^(z_f) and the ratio is <= 3/4, with the equality
characterisation in bundle2/README.md. 19H3's class is disjoint
from the programme's Cycle 9 m = 3 stratum theorem (different
class {1, 7, 11} vs the order-6 subgroup, +1 side vs genuine,
Z/3 vs Z/6); neither decides the other. Separately, on the
(19, {1}) class the ratio is constantly 1/2 (19H1); 19H1 is
claimed as a completeness item of the classification only, not
as a standalone result.

CLAIM 4g (what Claims 4C–4F are not). All four are
pattern-level statements at single shifts inside Dahan's
framework. Every class member has (n/ℓ) = +1 where applicable.
No cap, proved or disproved, certifies any prime.
(N7+-REMAIN) remains open and untouched. None of the four is a
claim about the Erdős–Straus conjecture itself.

## Component 5 — the (DIV-OBL) catalogue and measurement record (bundle3/)

Component 5 is a systematic, verified catalogue and measurement
record inside a classical programme. It is not a results bundle,
and its items are claimed only at the scopes below. Full
statements, records and data are in bundle3/.

CLAIM 5G (measurement; criterion credited). The criterion
measured is Lopez's Type A (d1 = 1) condition: Dahan's Paper I,
section 5.2, Proposition 5.4(a) states that Lopez's Type A
condition is Theorem 2.3 restricted to d1 = 1; F1 is that
collapse and F2 its twisted-branch analogue (Theorem 2.6);
Dahan is credited with Theorems 2.3 / 2.6 and the equivalence,
and claims no priority for it. This programme's content is only
the measurement, in the canonical-certificate normalisation over
the B5 population (primes n = 1 (mod 24), n <= 1,521,937): the
F1/F2 obligation is satisfiable at canonical (c, branch) for
2,992 of 3,054 budget-exceptional primes, at some c in C59 for
3,047 of 3,054, and the 7 holdouts are satisfied at some
c in (59, 199]. Every number is about the measured range
(canonical c; the sweep c in C59; the extension range for the 7
holdouts only) and the F1/F2 route only. The failure
characterisation (type-H count 0; all 101 canonical failures are
exponent-box reach failures) and the d1 > 1 item are
OBSERVATION-grade at their filed scopes and are claimed only as
observations — never a theorem about all primes, all c, or the
divisor criterion in general. The 2521 consistency note is
qualitative only. The 7 holdouts are budget-exceptional primes
with Theorem 2.3 witnesses already on file; nothing in Claim 5G
certifies or decertifies any prime.

CLAIM 5H (tool note — NOT a claim of this package). The
(DIV-OBL-CHAIN) chain criterion is standard zero-sum theory
material — the coset decomposition; the D*(G) = 1 + sum(n_i - 1)
extremal basis-box construction and the inductive method of
zero-sum theory; complete-set subset-sum counting (Olson;
Diderrich–Mann; Hamidoune) — verdict FOUND-IN-SECONDARY. It is
included only as a tool note, never as a result of this package.
The only content claimed around it is application bookkeeping,
labelled as data (death steps on the 101 failures of Claim 5G;
the 3,834-row distance-from-necessary counts).

CLAIM 5I (class family; mechanism credited). Per class, a Shape
A verification is a direct application of Dahan's Theorem 2.3 to
a forced divisor, and is claimed as exactly that. The prototype
class (n = 97 (mod 120)) is classical — Paper I's introduction
dispatches it by elementary identities of Mordell's vintage and
by Theorem 2.3 at c = 3 — and is presented as the recovered
prototype, never as a discovered class. The
covering-by-type-associated-classes programme is Lopez's
(arXiv:2404.01508); Shape A is a finite verified family inside
its terrain, inside the classical Mordell/Terzi covering genre.
What is claimed is exactly: the systematic enumeration at the
filed grid (c in C59, D in [2, 500], plus the 69 targeted closure
pairs), the Stage V verification standard per class (29,850
formula-verified class results; each class a covering result for
its class only), the 25-prime closure (14,375 of 14,375 in-range
primes in a verified class — a descriptive statement about a
finite population), and the exact partial union density
7691/8640 among primes = 1 (mod 24), stated only as a partial
lower bound, never a coverage claim about all n; the full union
density is not exactly computed. These are divisor-conditioned
identities; the Mordell barrier concerns polynomial identities
and is not implied beaten. The family is not claimed complete or
maximal beyond the filed closure.

CLAIM 5j (what Component 5 is not). No item of Component 5 is a
claim about the Erdős–Straus conjecture itself; nothing in it
certifies or decertifies any prime; (N7+-REMAIN) remains open
and untouched.

## What is not claimed anywhere in this package

- No solution, partial solution or progress claim for the
  Erdős–Straus conjecture.
- No statement about H(n) or G(n) for any prime outside Claim 1,
  and no statement about SIEVE-beta(p, d) for any (p, d) other
  than (151, 5).
- No statement about any individual prime from Component 3, and
  no resolution of (N7+-REMAIN).
- No statement about any individual prime from Component 4, no
  cap or identity there presented as certifying any prime, and
  no resolution of (N7+-REMAIN) from Component 4 either.
- Nothing from Component 5 beyond a catalogue and measurement
  record at its filed scopes: the chain criterion there is
  standard material presented as a tool, the divisor criterion
  is Lopez's, the class mechanism is Dahan's Theorem 2.3, and
  no resolution of (N7+-REMAIN) from Component 5 either.
- No novelty, priority or exclusivity claim: see NOVELTY.md for the
  graded verdict and its search limits.
