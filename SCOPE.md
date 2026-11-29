# SCOPE — what this package covers, and what it does not

> Disclosure: this work is AI-driven analysis submitted for independent
> checking.

## Component 1 — the certified extremal set

Covered:
- Exactly the 21 primes listed in CLAIM.md Claim 1, each at the
  bound B_7(n) = int((ln n)^7) stated in
  extremal_set/certificates.json, under the frozen definitions in
  CLAIM.md. "Certified" means: two independent full-range
  computations agree on the NR-shift count C(n) and on a
  margin-positive count of exactly 0, and a brute-force sample over
  the argmin and first-25 shifts agrees with both. The per-prime
  basis is stated in certificates.json; the underlying computation
  outputs are in extremal_set/source_data/.
- The range-scoped completeness statement of CLAIM.md Claim 1b,
  at exactly the ranges and scope stated there.

Not covered:
- Any prime not in the list of 21, at any bound. In particular
  nothing here decides whether G < 3/16 occurs anywhere, or how
  the H = 0 set grows beyond 4*10^7.
- Any bound other than A = 7: H(n) at other exponents is a
  different quantity and is not computed here.
- The H = 0 property is a property of the stated margin statistic
  inside the stated framework. These primes are not counterexamples
  to anything, and no statement about the Erdős–Straus conjecture
  follows from Component 1.
- The four smallest members (193, 3361, 4153, 8017) carry no
  separately filed brute-force sample in the source data; their
  basis is the two agreeing full-range scans stated in
  certificates.json. The package verifier
  (extremal_set/verify_extremal.py) supplies its own brute-force
  sample check for all 21 primes uniformly.

## Component 2 — SIEVE-beta(151, 5)

Covered:
- The single instance (p, d) = (151, 5) of SIEVE-beta(p, d), as
  formalised in sieve_beta/lean/SieveBeta.lean: decided TRUE,
  witnessed at n = 1321, with the counting value
  N_{151,5}(10^6) = 321 and the attrition table in CLAIM.md.
- The Lean proof term in sieve_beta/lean/SieveBetaWitness.lean,
  which proves the formalised statement from the statement file
  included alongside it, in core Lean with no Mathlib, zero sorry,
  and axioms [propext, Quot.sound].

Not covered:
- SIEVE-beta(p, d) for any other (p, d), and the general statement
  for d > 1, which remains open. The analytic route to the general
  statement (an all-factor control input) is not in this package.
- The Erdős–Straus conjecture. Component 2 is a decided instance
  of a named statement inside Dahan's framework; it is not
  progress on the conjecture itself, and the package says so
  wherever the component is described.
- The counting value at any X other than 10^6.

## Component 3 — the shift-7 pattern-level lemmas (shift7_lemmas/)

Covered:
- Statement A: the quantitative ratio cap PhiS/(2m) <= 3/4 for
  primes n = 1 (mod 24) with (n/7) = +1 and an NR prime factor of
  K_7, in the normalisation of CLAIM.md, proved in
  shift7_lemmas/proofs/N7QR_PROOF.md. The qualitative NR-factor
  content is Dahan's (Paper II, Theorem 2.9(b); section 9.4(d))
  and is credited to him; it is not part of what this component
  claims.
- Statement B: the identity 3R = 4^k + 2*4^z for all-even log
  patterns at shift 7 and its cap, proved in
  shift7_lemmas/proofs/ALLQR_CAP_PROOF.md.
- The corroboration computations and their results JSONs
  (primes n = 1 (mod 24), n <= 1,521,937), re-runnable from the
  included scripts and the included input table.

Not covered:
- Any individual prime. Both statements are pattern-level; shift
  7 is budget-inadmissible for (n/7) = +1 primes.
- (N7+-REMAIN): a certificate for all-QR primes at an admissible
  shift, or by another mechanism. It remains open.
- The Erdős–Straus conjecture itself.

## Component 4 — the subgroup-class pattern statements (bundle2/)

Covered:
- Statement C, (OGF-PM1): the ratio exactly 1/2 for the ±1 class
  at every admissible shift, worded as the uniform
  generalisation of the programme's own Cycle 9 (ℓ = 19) and
  Cycle 11 (ℓ = 43) instances, with Dahan credited for the
  qualitative −1 in H_c(n) / margin-positivity content.
- Statement D: the shift-11 all-QR identity and the sharp cap
  5/4 of the all-QR class at shift 11 (the value never appears
  without that qualifier), the s >= 2 subclass cap 15/16, and
  the single s = 1 companion argument at shifts 19, 23, 31.
- Statement E: the s = 1 test and the ten-instance (OGF-PM2)
  decision table, including the (31, |H_0| = 10) entry labelled
  pattern-level and unrealised among the exceptional rows.
- Statement F: the (19, |H_0| = 3) identity and cap 3/4, with
  its disjointness from Cycle 9's m = 3 stratum theorem stated;
  and 19H1, covered as a completeness item only.
- The corroboration computations and their results files
  (primes n = 1 (mod 24), n <= 1,521,937; the full 12,216-row
  measurement table), re-runnable from the included scripts and
  the included input table, with the input-path notes in
  bundle2/README.md.

Not covered:
- Any individual prime. All four statements are pattern-level;
  every class member has (n/ℓ) = +1 where applicable, and no
  cap, proved or disproved, certifies any prime.
- (N7+-REMAIN). It remains open and is untouched by this
  component.
- The Erdős–Straus conjecture itself.

## Component 5 — the (DIV-OBL) catalogue and measurement record (bundle3/)

Covered:
- Item G: the (DIV-OBL) measurement over the B5 population
  (primes n = 1 (mod 24), n <= 1,521,937; canonical c and the
  sweep c in C59; the extension c in (59, 199] for the 7
  holdouts only), the failure characterisation and the d1 > 1
  item at OBSERVATION grade, and the 2521 consistency note at
  qualitative strength only. The criterion measured is Lopez's
  Type A via Dahan's Proposition 5.4(a) / Theorems 2.3 and 2.6,
  credited in the component.
- Tool note H: the (DIV-OBL-CHAIN) criterion as standard
  zero-sum material (FOUND-IN-SECONDARY), presented as a tool
  only, and its application bookkeeping labelled as data.
- Item I: the Shape A family at its filed grid — per class a
  direct application of Dahan's Theorem 2.3 to a forced divisor
  — with the prototype class credited as classical, the
  25-prime closure as a descriptive statement about the finite
  population, and the density stated only as the exact partial
  lower bound 7691/8640 among primes = 1 (mod 24).

Not covered:
- Any theorem about all primes, all c, or the divisor criterion
  in general. Item G's characterisation is an observation at its
  measured scope.
- The family's full union density (not exactly computed), and
  any completeness or maximality of the family beyond the filed
  closure.
- Any individual prime: nothing in this component certifies or
  decertifies any prime; the 7 holdouts already have Theorem 2.3
  witnesses on file.
- (N7+-REMAIN). It remains open and is untouched by this
  component.
- The Erdős–Straus conjecture itself.

## Whole package

- The novelty status is graded, not absolute: see NOVELTY.md.
  Nothing in this package asserts that any part of it is new to
  the literature; it asserts only what was and was not found in
  the search described there, with that search's limits stated.
- Verification is computational and exact (integer and Fraction
  arithmetic; the only floating-point use is the bound formula
  B_7(n) = int((ln n)^7), inherited verbatim from the frozen
  definitions). Any checker can reproduce every number from the
  included code and data without trusting this package's prose.
