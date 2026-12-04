# Batch 49: does a within-life learned decoder overtake an inherited one in long lives? PRE-REGISTRATION
(freeze time = the git commit that adds designs/b49_crossover.sha256; PIT clock, 2026-12-04)

**Why.** Batch 46 (26613d1, paper 15 line) showed two things as lives lengthen:
- the inherited decoder's reward advantage over the learned one shrinks (+0.133 at L 40, +0.064 at L 80, +0.012 at
  L 160);
- from L 80 on, the learned decoder decodes MORE accurately than the inherited one, while still earning less.

This batch asks whether, in longer lives (L 240, 320), the learned decoder overtakes on reward. The lead (12-04)
required that "overtakes" be defined on reward, and that the accuracy-vs-reward split be reported explicitly.

## G25
As batches 42 and 46. Learning time against innate behaviour (Stephens 1991; Mayley 1996); Baldwin-type learning of
conventions (Hinton & Nowlan 1987; Suzuki & Arita). Lewis-game learning (Skyrms 2010; Barrett; Huttegger et al.
2014). No new literature claim.

## Design (as batch 46)
- **Simulator:** e1k_ratchet.py (frozen in batch 46).
- **Arms:** k 8, η 0.02, target own, δ 0.5: eI, eIc, eL, eLc, fL, n0.
- **Life L:** 240, 320. Fresh tags _b49s00..29, paired across arms and L. nucbox only (amd class). 400 generations.
- **Jobs:** 6 × 2 × 3 = 36 (runs/b49_queue_nuc.json).
- **Readouts:** R (mean reward per trial) and DL (decoded sign accuracy, last 10 trials of life), over generations
  266–399.
- **Bootstrap:** paired, B 10000, seed 12345.
- **Definitions:**
  - **"Overtakes"** = R(eL) − R(eI) CI lower > 0, on reward, not accuracy;
  - CODE as batch 42.

## Predictions
| ID | Prediction | Prior |
|---|---|---|
| P-6 (gate) | DL(fL) ≥ 0.60 (CI lower > 0.55) at each L; if it fails at an L, P-1/P-2/P-4 at that L are "uninformative" | 0.95 |
| **P-1 (primary)** | The learned decoder overtakes the inherited one at L 320 | 0.35 |
| P-2 | ... at L 240 | 0.20 |
| P-3 | The gap keeps shrinking: H(320) − H(240) < 0, H = R(eI) − R(eL), CI upper < 0 | 0.55 |
| P-4 | The accuracy lead persists: DL(eL) − DL(eI) > 0 at L 320, CI lower > 0 | 0.90 |

## OUTCOME and readings (fixed now; the scorer prints OUTCOME only)
- **"learned overtakes"** (P-1 or P-2 HIT): in long enough lives, learning the convention within life pays more than
  inheriting it. Paper 15 reports the crossover and the L at which it is first seen.
- **"accuracy without reward"** (neither overtakes, P-4 HIT): the learned decoder decodes better but does not earn
  more. Paper 15 reports the split and does not claim a crossover.
- **"no crossover"** (otherwise): paper 15 reports that the gap closes but no crossover was seen up to L 320.
- **"uninformative"** (the gate fails at both L).
- **The accuracy-vs-reward split** (R(eL) − R(eI) next to DL(eL) − DL(eI) per L) is reported whatever the outcome.

## Manipulation check (designs/mancheck_b49.json; strict, before scoring)
- **Fields:** SENDER, DEC, KEY, K, ETA, TARGET, LIFE (84 fields).
- **Pairs that must differ:** eI/eIc, eL/eLc, eI/eL and fL/n0 at each L, plus eL across L (9 pairs, 0 identical).

## Smoke (PIT; unscored tags _smk49_0..9, 6 generations, all 36 job specs)
- mancheck PASSED: 84 fields, 9 pairs, 0 identical.
- The scorer ran end to end on a copy with the smoke tags. No verdict, OUTCOME or value was read.

## Deviations policy
Any deviation is recorded in b49_RESULTS.md, including the run commits.
