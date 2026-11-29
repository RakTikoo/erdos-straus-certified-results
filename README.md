# Certified results on Erdős–Straus-type statistics

> Disclosure: this work is AI-driven analysis submitted for independent
> checking. Every number in this package can be reproduced from the
> included code and data; nothing here requires trusting the prose.

This package contains five independent, self-verifying
components: two computational results (Components 1 and 2, v1.0.0),
two proved pattern-level lemmas (Component 3, added in v1.1.0),
four subgroup-class pattern statements (Component 4, added in
v1.2.0), and a verified catalogue and measurement record inside a
classical programme (Component 5, added in v1.3.0 — not a results
bundle; see its section below). The exact claims are stated in CLAIM.md (the comparator
file); SCOPE.md states what each component does and does not cover;
NOVELTY.md gives the graded novelty verdict with its search limits.
No claim about the Erdős–Straus conjecture itself is made anywhere
in this package.

## Component 1 — a certified extremal set (extremal_set/)

Under the frozen definitions in CLAIM.md (a margin statistic over
shift primes up to the bound B_7(n) = int((ln n)^7)), the following
21 primes are certified to satisfy H(n) = 0 at A = 7 — the margin is
exactly 0 at every non-residue shift in range:

193, 3361, 4153, 8017, 52081, 137713, 140617, 144817, 391393,
460777, 1793017, 1986097, 2060137, 2074417, 2183833, 2595793,
3380017, 4269721, 12331897, 23465017, 39579313.

This is a certified computational result at its stated bounds. The
set is complete for n <= 10^7 at the census scope stated in
SCOPE.md, with the three largest members coming from decided
tranche ranges beyond 10^7. Within the set, the smallest budget
gap G is attained by 391393, with G = 3/16. Per-prime certificate
data (bound, shift count C(n), G(n), argmin and first-25
configurations, and the basis for each entry) is in
extremal_set/certificates.json; the underlying computation outputs
are in extremal_set/source_data/.

Re-check it yourself (Python 3, standard library only):

```sh
cd extremal_set
python3 verify_extremal.py --n 391393     # one prime
python3 verify_extremal.py --all          # all 21 (hours of CPU)
```

The verifier recomputes both independent paths and the brute-force
sample from the definitions, compares every value against
certificates.json, and refuses loudly — nonzero exit, no output —
if a supplied shift file does not cover the full bound. It never
certifies a truncated range. Verification outputs from a full run
of this verifier over all 21 primes, performed on this package as
assembled, are in extremal_set/verification/.

## Component 2 — SIEVE-beta(151, 5), decided (sieve_beta/)

SIEVE-beta(151, 5) is a named statement inside Dahan's framework
for the Erdős–Straus problem (the instance (p, d) = (151, 5) of
SIEVE-beta(p, d); formalised in sieve_beta/lean/SieveBeta.lean).
It is decided TRUE, witnessed by the prime n = 1321:

- K = (1321 + 151)/4 = 368 = 2^4 * 23;
- the factor logs base 6 mod 151 are 70 (for 2) and 115 (for 23);
- gcd(70, 115, 150) = 5 exactly.

The count of such primes up to 10^6 is N_{151,5}(10^6) = 321, with
1321 the smallest; two independent implementations
(sieve_beta/count_main.py, sieve_beta/count_check.py) agree on the
count and on the full hit list (sieve_beta/count_output.json,
sieve_beta/count_check_output.json), and sieve_beta/verify_witness.py
re-checks the witness clause by clause and recomputes all 321 hits
from scratch. The formalised statement is also proved in Lean:
sieve_beta/lean/SieveBetaWitness.lean proves it in core Lean, no
Mathlib, zero sorry, axioms [propext, Quot.sound] — see
sieve_beta/lean/README_LEAN.md for the two commands that check it.

Component 2 is a decided instance of a framework statement. It is
not progress on the Erdős–Straus conjecture itself, and the
general statement SIEVE-beta(p, d) for d > 1 remains open.

## Component 3 — shift-7 pattern-level lemmas (shift7_lemmas/)

Two proved pattern-level lemmas about the shift p = 7 in Dahan's
framework, with full proofs, corroboration computations, and a
novelty audit (shift7_lemmas/README.md is the component's own
description and scope statement):

- **Statement A — the NR-factor ratio cap.** For a prime
  n = 1 (mod 24) with (n/7) = +1 whose K_7 has a distinct prime
  factor that is a non-residue mod 7, the pattern ratio satisfies
  PhiS/(2m) <= 3/4. Attribution, stated exactly: the *qualitative*
  content — a non-residue factor of K_7 makes shift 7 succeed and
  forces the positivity of the framework's mu-tilde_7(-1) — is
  **Dahan's** (Paper II, Theorem 2.9(b) and section 9.4(d)) and is
  not claimed as new here; the contribution of this component is
  only the *quantitative* ratio cap in the programme's PhiS
  normalisation.
- **Statement B — the all-QR identity and cap.** For any all-even
  log pattern at shift 7, 3R = 4^k + 2*4^z, hence the ratio is
  (1 + 2*4^(z-k))/m <= 3/4, with equality iff m = 2 and z = k - 1.
  The all-QR class itself is Dahan's (Paper I, Theorem 4.15;
  Paper II, Theorem 2.9(b)); the identity and the cap are the
  contribution here.

Both results are pattern-level: they certify nothing about any
individual prime; shift 7 is budget-inadmissible for (n/7) = +1
primes; the open remainder (N7+-REMAIN) remains open; and no claim
about the Erdős–Straus conjecture itself is made. The
corroboration scripts read one input table, included at
wild6/data/b5_data_reached.csv at the relative path the scripts
expect, and reproduce the included results JSONs exactly.

## Component 4 — subgroup-class pattern results (bundle2/)

Four statements (C–F) about subgroup classes of patterns at
shifts 11, 19, 23, 31 in Dahan's framework, with full proofs,
corroboration computations, the classification record, and a
novelty audit (bundle2/README.md is the component's own
description and scope statement; the audit is
bundle2/audit/NOVELTY_AUDIT_2.md). The subgroup H_c(n) is Dahan's
definition (Paper I, section 4.2.2); the subgroup-class framing
itself is not claimed as this programme's.

- **Statement C — (OGF-PM1).** At every admissible shift, a prime
  with (n/ℓ) = −1 whose K_ℓ factors are all = ±1 (mod ℓ) has
  ratio exactly 1/2. This is the **uniform generalisation of this
  programme's own earlier instances** (its Cycle 9 Theorem Z19-m
  at ℓ = 19 and Cycle 11 Theorem Z43-21 at ℓ = 43), not a wholly
  new result; what is new is only the all-ℓ statement, clause
  (i)'s derivation of the −1 factor from (n/ℓ) = −1, and the
  exact ratio 1/2. The qualitative content (−1 in H_c(n), margin
  positivity under factor conditions) is **Dahan's** (Paper I,
  Proposition 4.9 and Theorem 2.9(a); Paper II, section 9.4(d)).
- **Statement D — the shift-11 identity and the all-QR cap.** For
  the all-QR class at shift 11, 5R = 4^k + 2*4^z*L_d, and the
  sharp cap of **the all-QR class at shift 11** is **5/4** — the
  value 5/4 is never stated here without that class qualifier: a
  different, genuine-side sup of 5/4 at shift 11 exists in the
  programme's corpus (its Cycle 7, a disjoint class). A cap < 1
  for the all-QR class at shift 11 is therefore false; for
  s >= 2 the ratio is <= 15/16. The companion negative at shifts
  19, 23, 31 is the single s = 1 argument applied four times, not
  four separate results. The Cycle 1027 to 1028 correction (15/16
  was the s >= 2 subclass cap, a selection effect) is on the
  record in the component.
- **Statement E — the (OGF-PM2) family classification.** The
  general s = 1 test over subgroup classes, and the decision of
  all ten cap questions of the family: seven false, three true or
  decided. The s = 1 shape and its R = 4^k/2 count occur in the
  programme's Cycles 7–9 padding/sharpness families and are
  credited there; the m = 1 prefactor obstruction is the
  programme's WILD-61 (S1), credited at its exact scope. The
  (31, |H_0| = 10) entry is labelled pattern-level and unrealised
  among the exceptional rows.
- **Statement F — the (19, |H_0| = 3) identity and cap; the
  (19, {1}) constant.** For the order-3 subgroup class at shift
  19, 3R = 4^k + 2*4^(z_f) and the ratio is <= 3/4. 19H3's class
  {1, 7, 11} is **disjoint from the programme's Cycle 9 m = 3
  stratum theorem** (different class, +1 side vs genuine, Z/3 vs
  Z/6) — stated explicitly in the component. 19H1 (ratio
  constantly 1/2 on the (19, {1}) class) is presented as a
  **completeness item only**, not a standalone result.

Every statement in Component 4 is pattern-level; every class
member has (n/ℓ) = +1 where applicable; no cap, proved or
disproved, certifies any prime; (N7+-REMAIN) remains open and
untouched; and no claim about the Erdős–Straus conjecture itself
is made.

## Component 5 — the (DIV-OBL) line: a verified catalogue and measurement record (bundle3/)

Component 5 differs in kind from Components 1–4: it is **not a
results bundle**. Per its novelty audit (bundle3/audit/
NOVELTY_AUDIT_3.md), the criteria it uses are classical — the
divisor criterion is Lopez's Type A, via Dahan's Paper I
Proposition 5.4(a) / section 5.2 and Theorems 2.3 / 2.6; the
class family of Item I is a direct application of Dahan's
Theorem 2.3 per class, inside the classical Mordell/Terzi
covering genre and Lopez's covering programme (both credited in
the component). What the component files is a systematic,
verified catalogue and measurement record inside that classical
programme (bundle3/README.md is the component's own description
and scope statement). Its two headline items:

- **Item G — the (DIV-OBL) measurement.** Over the B5 population
  (14,375 primes n = 1 (mod 24), n <= 1,521,937), the F1/F2
  one-divisor obligation is satisfiable at canonical (c, branch)
  for 2,992 of 3,054 budget-exceptional primes, and at some
  c in C59 for 3,047 of 3,054; the 7 holdouts are all satisfied
  in the extension c in (59, 199]. Every number is about the
  measured range and the F1/F2 route only. The failure
  characterisation (type-H count 0; all 101 canonical failures
  are exponent-box reach failures) and the d1 > 1 item are
  **OBSERVATION-grade** at their filed scopes, labelled as such
  — never a theorem about all primes, all c, or the divisor
  criterion in general. The criterion measured is Lopez's; the
  2521 consistency note is at qualitative strength only; the 7
  holdouts already have Theorem 2.3 witnesses on file, and
  nothing in G certifies or decertifies any prime.
- **Item I — the Shape A covering family.** Per class, a direct
  application of Dahan's Theorem 2.3 to a forced divisor — stated
  plainly in the component. The prototype class (n = 97
  (mod 120)) is classical (Paper I's introduction; Mordell's
  vintage) and is presented as the recovered prototype, never as
  a discovered class. At the filed grid, 29,850 class results are
  formula-verified, each a covering result for its class only,
  and the 25-prime closure puts all 14,375 of 14,375 in-range
  primes in a verified class — a descriptive statement about a
  finite population, not progress language about the conjecture.
  The family's full union density is not exactly computed; the
  exact partial statement is a union density of **7691/8640 among
  primes = 1 (mod 24)** for the 350 classes whose modulus divides
  360,360 — a partial lower bound, never a coverage claim about
  all n. These are divisor-conditioned identities; the Mordell
  barrier concerns polynomial identities and is not implied
  beaten. The family is not claimed complete or maximal beyond
  the filed closure.

The component also contains a **tool note** (the (DIV-OBL-CHAIN)
chain criterion): standard zero-sum theory material, verdict
FOUND-IN-SECONDARY, presented only as a tool used by the
programme, with its application bookkeeping labelled as data. It
is not a component result and does not appear in this summary's
headline items beyond this note.

No claim about the Erdős–Straus conjecture itself is made, and
(N7+-REMAIN) remains open and untouched.

## Package layout

- CLAIM.md — the exact claimed statements, standalone.
- SCOPE.md — coverage and non-coverage, per component.
- NOVELTY.md — the graded novelty verdict and the search limits.
- BUNDLE_MANIFEST.md — SHA-256 for every file in the package.
- extremal_set/ — certificates.json, verify_extremal.py,
  source_data/ (the computation outputs behind each entry),
  verification/ (this package's own re-verification outputs).
- sieve_beta/ — count_main.py, count_check.py, their outputs,
  verify_witness.py, and lean/ (statement file, proof file,
  README_LEAN.md).
- shift7_lemmas/ — README.md (component description and scope),
  MANIFEST.md (SHA-256 for the component's copied files, with
  their sources), NOVELTY_AUDIT.md, proofs/ (the two proofs),
  data/ (the two corroboration scripts and their results).
- wild6/data/b5_data_reached.csv — the input table the
  shift7_lemmas corroboration scripts read by relative path.
- bundle3/ — README.md (component description and scope),
  MANIFEST.md (SHA-256 for the component's copied files, with
  their sources), audit/ (the novelty audit for Items G, H, I),
  proofs-and-records/ (the measurement, extension, verification,
  scoping and line-state records, and the chain tool record),
  data/ (the six computations and their filed outputs, including
  the class register passes.csv and the ~10.8 MB
  shapea_results.json). The scripts address pilot-tree paths and
  read a Stage R witness table that is not part of this package;
  bundle3/README.md states the re-run conditions exactly.
- bundle2/ — README.md (component description and scope),
  MANIFEST.md (SHA-256 for the component's copied files, with
  their sources), audit/ (the novelty audit for Statements C–F),
  proofs/ (Statements C, D, F and the Statement E classification
  record), data/ (the corroboration scripts and their results,
  including the full 12,216-row measurement table).
