# Cycle 1037 Findings

Status: COMPUTED (the (DIV-OBL) measurement is a
COMPUTED-grade scored measurement under its frozen
PREREG; its controls are exact and passed in full;
the (Q2) characterisation is an OBSERVATION at
measurement scope, not a claim; the target-3 output
is a scoping). No counterexample to the
Erdős–Straus conjecture is claimed; no
conjecture-level claim is made. Nothing in this
cycle is public or submitted anywhere.

Rule 1 sign-off: checked and signed by the Cycle
1037 coordinator acting as checker. Standing
limitation, stated as in every cycle of this
pilot: the checker is the same agent that authored
the artefacts; there is no independent human or
second-agent check in this cycle. Every scored
quantity below is reproducible from the artefacts
on disk under the frozen texts named in each
section.

## 1. Target 1 (mwrank harvest): CARRIED, not executed

Not signalled by the parent; ALL_RUNG1_DONE has
not been signalled. Verified this cycle:
`laptop_returns/w69_mwrank/` is absent; the laptop
was not touched; nothing was staged, launched, or
read. The control-first §5.3 judgement is not
entered or implied. The item carries verbatim into
the Cycle 1038 targets.

## 2. Target 2 (DIV-OBL measurement): EXECUTED —
##    DECIDED at its registered scope

### 2.1 Registration and controls

PREREG: `cycle1037/divobl/PREREG.md`, frozen
before the measurement script was written,
SHA-256
253bbf3ea797fa20c0f39c4e3804c32f53e40e82e01c5e48237d9bec162e4af6.
Script `cycle1037/divobl/divobl.py` (Rule 2 scan:
`cycle1037/divobl/divobl_scan.txt`, filed before
the run; hits named in sec.5). The run completed
on its first execution (exit 0). Outputs:
`divobl_results.json`, `canonical_rows.csv`
(14,375 rows), `sweep_rows.csv` (14,375 rows x
15 c-values x 2 obligations), `failures.json`
(101 full pattern records).

Controls, ALL PASS exactly:
- (C0) Population: 14,375 rows; 3,054
  exceptional; canonical c in C59 on every row;
  (n + c)/4 equals the table's K on every row.
- (C1) Recorded-certificate agreement: d1 | K,
  d2 | K and the branch congruence hold on all
  14,375 rows.
- (C2) Identity-gate sample: all 28 sampled
  rows reconstruct and pass the exact Fraction
  gate 4/n = 1/x + 1/y + 1/z, 0 failures.
- (C3) Recorded-witness consistency: every
  d1 = 1 row (14,274 rows) has its canonical
  obligation satisfiable, as registered —
  no contradiction with the Stage R table.
- (C4) Independent path: 459 sampled pairs
  (28 canonical + 431 sweep) recomputed by
  brute-force divisor enumeration; image and
  H agree exactly, 0 disagreements.
- (C5) I1 subseteq H on every measured pair
  (14,375 canonical + 215,625 sweep), 0
  violations.

### 2.2 (Q1) — applicability of the F1/F2
### one-divisor form

Exceptional primes (3,054):
- (Q1a) canonical obligation satisfiable:
  2,992 — exactly 1496/1527 (about 97.97%).
- (Q1b) OBL1 or OBL2 at canonical c: 2,992 —
  IDENTICAL to (Q1a). On every row of the
  population, the canonical obligation is
  satisfiable iff at least one obligation
  holds at canonical c; the 101 rows where
  both fail are exactly the canonical
  failures, and exactly the 101 rows whose
  recorded d1 > 1 (51 branch 1, 50 branch 2).
- (Q1c) OBL1 or OBL2 at ANY c in C59:
  3,047 — exactly 3047/3054 (about 99.77%).
  Exactly 7 exceptional primes have no
  satisfiable obligation at any c in C59:
  2521, 21841, 436801, 496609, 695689,
  944329, 1430641 (all 7 are canonical
  failures; the other 55 exceptional
  canonical failures are rescued at another
  c in range).

Non-exceptional primes (11,321), descriptive:
(Q1a)/(Q1b) 11,282 (11282/11321, about
99.66%); (Q1c) 11,321 — every non-exceptional
prime has a satisfiable obligation somewhere
in C59 (all 39 non-exceptional canonical
failures are rescued at another c).

Descriptive companions (COMPUTED-descriptive,
not verdict quantities):
- At canonical c, over all 14,375 rows:
  both obligations hold on 13,194; OBL1 only
  471; OBL2 only 609; neither 101.
- At c = 3 the two obligations coincide on
  every row (0 mismatches in the sweep): the
  targets coincide because n = 1 (mod 3) on
  this population, so -n = -1 (mod 3) — a
  definitional consistency check the sweep
  passes exactly.
- Per-c satisfiable counts are filed in
  `divobl_results.json` (e.g. at c = 3:
  1,558 of 3,054 exceptional for each
  obligation; at c = 7: OBL1 1,506, OBL2
  1,576). Across the 30 (c, identity) pairs,
  an exceptional prime satisfies a median of
  9 obligations (min 0 — the 7 primes above —
  max 19).

### 2.3 (Q2) — the failure characterisation
### (OBSERVATION, measurement scope)

The split is one-sided to the limit:
type-H count is ZERO. All 101 canonical
failures are type-B: the target lies in
H(n, c) but outside the box image I1(n, c).
In 99 of the 101, H is the full unit group
(Z/c)x; the box sizes in the failures are
|I1| in [4, 13] against |H| in [10, 32].

Candidate characterisation the data supports,
stated as an OBSERVATION with exception count
ZERO on the 14,375 canonical rows: the target
always lies in H at canonical c — the subgroup
condition never obstructs — and
canonical-obligation failure is exactly
target in H \ I1, a pure exponent-box reach
failure. Companion observation: the box is
usually NOT saturated even when the obligation
holds — among canonical-obligation-satisfiable
rows, I1 is a proper subset of H on 603 of
2,992 exceptional and 1,286 of 11,282
non-exceptional rows. Reaching the target, not
filling H, is the operative event.

Fences, restated from the PREREG: satisfiability
at (n, c) means the F1/F2 d1 = 1 form applies to
n at c — every population prime already has a
Thm 2.3 witness (the Stage R table); nothing
here certifies any prime in the conjecture
sense, and the satisfiable classes are
data-defined until characterised (sec.3).

## 3. Target 3 (theorem-shaped scoping):
##    EXECUTED — candidate lemma named

Record: `cycle1037/theory/DIVOBL_SCOPING.md`.
The failure set is NOT messy: it is exactly
characterised on the measured population
(sec.2.3), and the obstruction is never the
subgroup. The candidate lemma is
(DIV-OBL-CHAIN): for residues r_1..r_k in
(Z/c)x with exponent box prod [0, a_i],
chain subgroups H_j = <r_1..r_j> and relative
orders s_j = [H_j : H_{j-1}] —
(CHAIN-SAT) I_{j-1} = H_{j-1} and
a_j >= s_j - 1 imply I_j = H_j (hence the
condition at every j gives I1 = H);
(CHAIN-REACH) the reached-set coset form,
which is the operative statement for the
obligations (the target is usually reached
without saturation). Proof step named: induction
on j, the step being the one-line coset count
(r_j^e * H_{j-1} distinct for 0 <= e < s_j),
with the reached-set (non-group) form stated
honestly for the steps where I_{j-1} ⊊ H_{j-1}.
Charged as the Cycle 1038 proof target
(item 18), with the 101 filed failures as its
CHECKED-grade test set (each failure's shortfall
step to be exhibited from its chain
decomposition).

Covering terms, as charged: a proved obligation
for a fixed c0 and an a priori class N (every
n in N has a divisor of K_{c0} in the target
residue) turns F1/F2 at c0 into an unconditional
identity on N — the whole class receives the
explicit d1 = 1 witness with no search (F3 at
c = 3 is this shape, discharged there by
5 | K_3). Fences: it covers only N; the measured
holding set is data-defined until characterised
in that a priori form; and the 7 primes of
sec.2.2 are the boundary of the F1/F2 route
inside the recorded range — for them the
d1 = 1 form exists at NO c <= 59, so any
covering through F1/F2 alone must admit
c > 59 or d1 > 1 there.

## 4. Standing items unchanged

Gate B CLOSED; S-B3c RESTS at height 6; detector
rests at its frozen standard; the e = 59 ladder
line rests; PR-72 out of the queue (UNFROZEN);
F5/leochlon read-only watch; Brady successor
READY TO REGISTER WHEN ITS TRIGGER EXISTS
(trigger still nonexistent); Q90 stands; Control
4 not revived; form (W) gated on (B-1)–(B-3);
W64-4 rests under (R1)–(R3); MINE-1, FP-1, the
(OGF-PM2) family, the lifted filter, the descent
line, the rewriting line, and the
smooth-denominator line closed as filed;
(N7+-REMAIN) OPEN. Gate-1 DISCHARGED; B-rem
UNDISCHARGED (the kappa = 4/5 gate is intact; no
kappa = 4/5 computation run or authorised).
Route (b) NOT OBTAINED. `sources/SieveFunctions.m`
READ-ONLY, never executed (SHA-256 re-verified
this cycle:
ff5131797f319e72d7f7cb39870e73b54549673f367be9d7a3f953b1093fc9bd).
Registry: 29 entries, unchanged; FRONTIER
holdouts 29; FRONTIER.md regenerated after this
cycle's synthesis.

## 5. Build incidents and Rule 2 scan

No build incident: the measurement script
completed on its first execution after its
Rule 2 scan, exit 0, all controls PASS; no
registered quantity changed.

Rule 2 scan of `divobl.py`
(`cycle1037/divobl/divobl_scan.txt`, filed
before the run). Hits, all named and benign:
(a) float arithmetic: 0 hits. (b) range bounds:
6 hits — the SPF sieve bound 400,000 (PREREG
sec.1: max measured K_c is 380,499), the
every-500th sample range(499, len, 500) (the
(C2)/(C4) sample of the PREREG sec.3), the box
exponent range(a + 1) (PREREG sec.1 definition),
and the (C4) brute-path trial-division ranges
to isqrt — all exactly as registered.
(c) early exits: 1 hit — the `break` in
subgroup_generated, the fixed-point exit of the
subgroup closure (it fires when a full pass adds
no element, i.e. the closure is complete; it
truncates no data). (d) defaults/fallbacks:
0 hits. No try/except anywhere in the script;
control failures raise and stop the run.
