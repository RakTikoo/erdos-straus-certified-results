# Cycle 1039 Findings

status: COMPUTED (target 2 is a scored
measurement under its frozen PREREG; its
controls supply independent-path agreement
for the reproduced quantities, which are
CHECKED-grade as marked in sec.2; the
extension values are COMPUTED-grade under
the PREREG with per-entry gate verification
(control (E5)); target 3 is a scoping)
provenance: cycle 1039 coordinator
recompute: python3
cycle1039/seven/seven_ext.py
(regenerates cycle1039/seven/
seven_results.json, ext_rows.csv,
pairs_b.json)

Status line, plainly: the 7 primes that
Cycle 1037 left outside the F1/F2 d1 = 1
route within c <= 59 ALL have the d1 = 1
form at some c in (59, 199] — measured,
with every found entry gate-verified. The
d1 > 1 pair forms at canonical c are
supported by the on-disk machinery and are
measured. The uniform-class continuation
is scoped: exactly one shape (forced
divisor) is decidable from a class
description alone, and F3 is an instance
of it. No counterexample to the
Erdős–Straus conjecture is claimed; no
conjecture-level claim is made; nothing
here is a covering result. Nothing in this
cycle is public or submitted anywhere.

Rule 1 sign-off: checked and signed by the
Cycle 1039 coordinator acting as checker.
Standing limitation, stated as in every
cycle of this pilot: the checker is the
same agent that authored the artefacts;
there is no independent human or
second-agent check in this cycle. The
fidelity re-reads are itemised in sec.2.1,
sec.2.4 and cycle1039/theory/
UNIFORM_CLASS_SCOPING.md.

## 1. Target 1 (mwrank harvest): CARRIED,
##    not executed

Not signalled by the parent;
ALL_RUNG1_DONE has not been signalled.
Verified this cycle:
`laptop_returns/w69_mwrank/` is absent;
the laptop was not touched; nothing was
staged, launched, or read. The
control-first §5.3 judgement is not
entered or implied. The item carries
verbatim into the Cycle 1040 targets.

## 2. Target 2 (seven-primes extension):
##    EXECUTED — DECIDED at its registered
##    scope

### 2.1 Registration, support
### determination, and controls

PREREG: `cycle1039/seven/PREREG.md`,
frozen before the measurement script was
written, SHA-256
fb030fa7b8d74390ff76fbc599312f3c06d75778f6cedf68d4a526ea04448c4c.
Script `cycle1039/seven/seven_ext.py`
(Rule 2 scan: `cycle1039/seven/
seven_ext_scan.txt`, filed before the
run; hits named in sec.5). The run
completed on its first execution
(exit 0). Outputs: `seven_results.json`,
`ext_rows.csv` (7 x 35 rows),
`pairs_b.json`, `run_output.txt`.

Part B support determination (PREREG
sec.2, a fidelity question answered at
source before any run): the Stage R /
Thm 2.3 machinery on disk DOES support
the d1 > 1 forms at canonical c — the
Stage R freeze (cycle1036/stageR/
STAGE_R_FREEZE.md sec.2) states the
construction for arbitrary (d1, d2)
(preconditions (P1)-(P4) plus the branch
requirements (B1-HYP)/(B1-DIV) resp.
(B2-DIV) plus the exact identity gate),
and Stage R executed it for all 24,107
recorded tuples. The d1 > 1 forms are
stated exactly in the PREREG sec.2. The
one point the machinery does NOT supply:
at d1 = 1 the branch requirements
discharge in closed form from the residue
condition alone (Stage V record secs.1-2);
at d1 > 1 no such collapse is on disk, so
the d1 > 1 obligation is a per-pair
condition, and Part B measures it by
enumerating divisor pairs — no residue-
only d1 > 1 obligation was improvised.

Controls, ALL PASS exactly:
- (E0) Filed-data agreement: the 7
  primes' Stage R rows match the PREREG
  sec.1 tuples exactly; each recorded
  certificate satisfies (P3)/(P4).
- (E1) C59 reproduction, run BEFORE the
  extension was scored: all 210
  OBL1/OBL2 values for the 7 primes at
  c in C59 equal Cycle 1037's filed
  sweep_rows.csv exactly (all
  unsatisfiable); canonical obl1/obl2,
  canonical-obligation failure, and fail
  type B reproduce canonical_rows.csv
  for all 7.
- (E2) Canonical images: recomputed I1
  and H at each canonical c equal the
  failures.json lists exactly, all 7.
- (E3) Independent path: brute-force
  divisor enumeration (trial division, no
  SPF) on 63 sampled pairs (per prime:
  canonical c plus 8 registered CEXT
  positions); image and H agree exactly,
  0 disagreements. The (E1)/(E2)
  reproductions and this path make the
  reproduced quantities CHECKED-grade.
- (E4) I1 subseteq H on every measured
  pair (canonical, C59 reproduction,
  CEXT), 0 violations.
- (E5) Every OBLIGATION FOUND entry's
  d1 = 1 triple, constructed by the
  Stage R / Stage V formulas at the
  witness divisor, passes the exact
  Fraction identity gate.
- (E6) Each prime's recorded canonical
  (d1, d2) pair is among Part B's fully
  passing pairs at its canonical branch.
- (E7) Part B divisor lists: SPF path
  equals brute-force trial division
  exactly, all 7 primes.
- (E8) Every Part B passing d1 lies in
  the branch's residue set, all cases.

### 2.2 Part A — the c-extension verdicts

OBLIGATION FOUND for ALL 7 primes. The
found entries (c, branch, smallest
witness divisor d2), each gate-verified
by (E5); full per-(n, c) data in
ext_rows.csv:

- 2521: 1 entry — (87, branch 2, d2 = 2).
  Its only hit in (59, 199].
- 21841: 3 entries — (67, 2, 1),
  (135, 1, 134), (163, 2, 1).
- 436801: 10 entries — (83, 1, 15603),
  (95, 2, 9), (111, 1, 332), (111, 2,
  1316), (131, 2, 477), (151, 2, 193),
  (167, 2, 238), (191, 1, 27312),
  (191, 2, 16), (199, 1, 109250).
- 496609: 9 entries — (63, 1, 1826),
  (63, 2, 83), (83, 2, 63), (107, 1, 213),
  (111, 1, 887), (111, 2, 5),
  (131, 1, 41395), (143, 1, 1572),
  (143, 2, 316).
- 695689: 4 entries — (71, 1, 780),
  (71, 2, 892), (111, 1, 1775),
  (143, 2, 6).
- 944329: 2 entries — (143, 1, 2001),
  (167, 1, 16866).
- 1430641: 5 entries — (71, 2, 9),
  (103, 2, 29), (159, 1, 7154),
  (187, 1, 373), (195, 2, 1049).

34 found entries in total. No prime
returns NONE IN THE EXTENDED RANGE.

Boundary statement, updated exactly:
Cycle 1037's verdict stands within its
range — the 7 primes have no satisfiable
obligation at any c <= 59. This cycle
extends the route's measured range: each
of the 7 HAS the F1/F2 d1 = 1 form at
some c in (59, 199]. The c varies per
prime and is data-defined (it is read off
each prime's own K_c factorisations);
this is a measurement about the route in
an enlarged c-range, not a fixed-c class
statement and not a covering result —
the uniform question is target 3's, and
it is untouched by these per-prime hits.
Each of the 7 primes already had a
Thm 2.3 witness at its canonical
certificate before this measurement ran;
they are budget-exceptional, not
unsolved, and nothing in Part A changes
their status in the conjecture.

### 2.3 Part B — the d1 > 1 forms at
### canonical c

Full records: `pairs_b.json`. At each
prime's CANONICAL branch, the recorded
d1 admits a fully passing pair (its own
recorded pair, gcd(d1, d2) = 1, among
them — control (E6)):

- 2521 (c = 23, branch 1): passing
  d1 > 1 values {2, 4, 159, 318};
  4 passing pairs; recorded d1 = 2
  (d2 = 159, coprime).
- 21841 (c = 11, branch 1): {9, 607};
  2 pairs; recorded d1 = 9 (d2 = 607,
  coprime).
- 436801 (c = 31, branch 2): {11, 22,
  44, 73, 146, 292, 803, 1606, 3212,
  13651, 27302, 54604}; 18 pairs;
  recorded d1 = 11 (d2 = 34, coprime).
- 496609 (c = 51, branch 1): {19, 95,
  1307, 6535}; 4 pairs; recorded
  d1 = 19 (d2 = 1307, coprime).
- 695689 (c = 19, branch 2): {17, 221};
  2 pairs; recorded d1 = 17 (d2 = 787,
  coprime).
- 944329 (c = 47, branch 1): {2, 38,
  109, 218, 327, 361, 654, 722, 1083,
  2166, 6213, 118047}; 14 pairs;
  recorded d1 = 2 (d2 = 327, coprime).
- 1430641 (c = 11, branch 2): {51,
  21039, 357663}; 4 pairs; recorded
  d1 = 51 (d2 = 1, coprime).

The non-canonical branch at canonical c
is recorded descriptively in pairs_b.json
(notable: at 695689 branch 1 and at
1430641 branch 1 the passing set is
EMPTY, and the branch's residue set is
empty as well — no divisor d1 > 1 of
K_{c0} even satisfies the (P4) residue
condition for that branch).

Descriptive OBSERVATION at exact scope
(7 primes, canonical c, both branches —
14 cases; NOT a claim): in every case,
the set of d1 > 1 admitting a fully
passing pair EQUALS the set of d1 > 1
satisfying the branch's residue
condition (the (E8) set; the two empty
cases agree as empty = empty). On this
test set the per-pair conditions
(B1-HYP)/(B1-DIV)/(B2-DIV) and the gate
cut nothing below the residue condition
at canonical c. Whether that persists
off canonical c, or in general, is not
measured and not asserted.

### 2.4 Fidelity notes for sec.2

The obligation definitions are Cycle
1037's PREREG sec.1 verbatim; the Part B
forms are the Stage R freeze's sec.2
construction read at source this cycle;
the d1 = 1 closed-form discharge is
Stage V record secs.1-2. Rule 1 signed
by the coordinator as checker (standing
limitation in the header).

## 3. Target 3 (uniform-class scoping):
##    EXECUTED — verdicts per shape

Record: `cycle1039/theory/
UNIFORM_CLASS_SCOPING.md`.

What the chain consumes (scoping sec.1):
per (n, c), exactly K_c's ordered factor
data — residues and exponents of the
distinct prime factors coprime to c, the
derived chain indices s_j — plus the
target (-1, resp. -n (mod c)); nothing
else about n enters.

How the data vary in a class (sec.2):
for N = {primes n = n0 (mod M)}, 4 | M,
the branch-2 target is class-determined
iff c | M (a normalisation, repaired by
passing to lcm(M, c)); the factor data
are NOT class-determined — the class
determines exactly the forced divisor
D(N, c) = gcd((n0 + c)/4, M/4), and the
free part's residues, exponents, count
and chain indices vary genuinely (the
values K_c/D run over a coprime-step
progression containing primes and highly
composite integers alike). The one
class-friendly fact is monotonicity:
D | K implies box(D) subseteq I(n, c).

Verdicts:
- Shape A (uniformity via the forced
  divisor; finite forced factor patterns
  are subsumed — a finite pattern is a
  congruence condition by CRT): LIVE,
  decidable from the class description
  alone by the finite check
  target in box(D(N, c)); a pass PROVES
  the uniform obligation on N by
  monotonicity. The deciding computation
  for further pairs (c in C59, forced
  divisor D in [2, 500]; CRT class + gcd
  + box check) is named in the scoping
  sec.3 and is NOT charged.
- Shape B (uniform (CHAIN-SAT) on a
  class): NOT LIVE — H(n, c) and the
  free chain steps are not
  class-determined, so no description-
  level check decides saturation in
  general. Degenerate small-group
  instances (c = 3, where the targets
  and the whole group collapse to
  {1, 2}) are decided inside Shape A's
  check and are not a second shape.
- Shape C (uniformity via the free part
  — e.g. at c = 3, "K_3 always has a
  prime factor = 2 (mod 3)" without a
  forced one): STATABLE, NOT LIVE — a
  factor-existence statement over a
  progression; its decider is the gated
  analytic machinery ((U1) NOT
  SUPPLIED; B-rem UNDISCHARGED), not
  class data. It re-opens only with that
  machinery or a new idea.

F3 RECOVERED as a Shape A instance
(scoping sec.5): c = 3, N = {n = 97
(mod 120)}: D(N, 3) = gcd(25, 30) = 5;
box(5) at c = 3 is {1, 2}; the target
2 is in the box, realised by the divisor
5 itself — F3's own d2. F3 is the Shape
A shape, not a different one; its extra
content is the explicit witness and the
Stage V discharge on top of the bare
obligation.

Covering fence, as charged and in force:
a uniform obligation at fixed c on an
a priori class N makes F1/F2
unconditional identities on N — that IS
a covering result for the class N, and
must be labelled exactly so if ever
proved; it covers only N; nothing here
certifies any prime outside a proved
class. The (DIV-OBL) line's open
continuation is now exactly: Shape A's
named computation (a future charge, if
any) and Shape C behind the analytic
gate.

## 4. Standing items unchanged

Gate B CLOSED; S-B3c RESTS at height 6;
detector rests at its frozen standard;
the e = 59 ladder line rests; PR-72 out
of the queue (UNFROZEN); F5/leochlon
read-only watch; Brady successor READY
TO REGISTER WHEN ITS TRIGGER EXISTS
(trigger still nonexistent); Q90 stands;
Control 4 not revived; form (W) gated on
(B-1)-(B-3); W64-4 rests under (R1)-(R3);
MINE-1, FP-1, the (OGF-PM2) family, the
lifted filter, the descent line, the
rewriting line, and the
smooth-denominator line closed as filed;
(N7+-REMAIN) OPEN. Gate-1 DISCHARGED;
B-rem UNDISCHARGED (the kappa = 4/5 gate
is intact; no kappa = 4/5 computation run
or authorised). Route (b) NOT OBTAINED.
`sources/SieveFunctions.m` READ-ONLY,
never executed (SHA-256 re-verified this
cycle:
ff5131797f319e72d7f7cb39870e73b54549673f367be9d7a3f953b1093fc9bd).
Registry: 29 entries, unchanged;
FRONTIER holdouts 29; FRONTIER.md
regenerated after this cycle's
synthesis.

## 5. Build incidents and Rule 2 scan

No build incident: the measurement
script completed on its first execution
after its Rule 2 scan, exit 0, all
controls PASS; no registered quantity
changed.

Rule 2 scan of `seven_ext.py`
(`cycle1039/seven/seven_ext_scan.txt`,
filed before the run). Hits, all named
and benign: (a) float arithmetic: 0
hits — exact integer arithmetic
throughout (the identity gates use
fractions.Fraction). (b) bounds/caps:
7 range() hits — the SPF sieve to
400,000 (the Cycle 1037 PREREG bound;
max measured K_c is 357,710), the
trial-division ranges to isqrt (the
(E3)/(E7) independent paths), the CEXT
construction range(63, 200) filtered by
c % 4 == 3 (PREREG sec.1: the extension
set itself), and the box exponent
ranges range(a + 1) (the PREREG box
definition) — all exactly as registered.
(c) early exits: 1 hit — the `break` in
subgroup_generated, the fixed-point exit
of the subgroup closure (it fires when a
full pass adds no element, i.e. the
closure is complete; it truncates no
data). (d) defaults/fallbacks: 0 hits.
No try/except anywhere in the script;
control failures raise and stop the run.
