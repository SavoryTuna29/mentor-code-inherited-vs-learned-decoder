# Batch 46: does batch 42's learned code replicate, and does a learned decoder catch up in a longer life? PRE-REGISTRATION
(freeze time = the git commit that adds designs/b46_life_length.sha256; PIT clock, 2026-12-03)

**Why.** Batch 42 (paper 15 line; 7934a38) found two things:
- an inherited decoder makes a strong code in the per-trial mentor channel;
- a within-life learned decoder only just clears the CODE bar (DL 0.601 [0.592, 0.609]) and pays little over no
  mentor (+0.019).

Two follow-ups within the paper 15 line, ranked by the session as candidates 3 and 2:
- **(a) Replication.** P-1 cleared its bar by 0.001. Fresh seeds on the other determinism class (amd, nucbox).
- **(b) Life length.** Batch 42 read the learned decoder's small gain as "learned too late in a 40-trial life".
  This tests that reading directly with L = 80 and 160 trials.

## G25
As batch 42 (Lewis-game reinforcement learning; Baldwin-type learning of conventions; Hinton & Nowlan 1987). Learning
time as the cost of learned behaviour against innate behaviour is classic (Stephens 1991; Mayley 1996). No new
literature claim.

## Simulator: e1k_ratchet.py = e1h_ratchet.py (batch 42, frozen) + --life L
- --life L sets the trials per life (default 40).
- DL stays the last 10 trials of the life; R is the mean reward per trial.
- **Identity check (PIT, before freezing):** with --life 40, e1k's log.csv is cmp-identical to e1h's (arms eL and
  fL, tag _x0, 20 generations).

## Design
- **Arms (k 8, η 0.02, target own, δ 0.5, as batch 42):** eI, eIc, eL, eLc, fL, n0.
- **Life L:** 40, 80, 160.
- **Seeds:** fresh tags _b46s00..29, paired across arms and L.
- **Run:** 400 generations, nucbox only (amd class).
- **Jobs:** 6 × 3 × 3 = 54 (runs/b46_queue_nuc.json). It starts after batch 45's pool finishes on nucbox, so
  nucbox runs one pool at a time.
- **Readouts (b46_score.py):** R and DL over generations 266–399. Paired bootstrap, B 10000, seed 12345.
- **CODE** as batch 42: R(x) − R(key twin) CI lower > 0 AND DL(x) ≥ 0.60 with CI lower > 0.55.

## Predictions
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | CODE(eL, eLc) at L 40: batch 42's learned code replicates (fresh seeds, amd class) | 0.45 |
| P-2 | CODE(eI, eIc) at L 40 | 0.90 |
| **P-3 (primary)** | The learned code pays more in a longer life: G(160) − G(40) > 0, G = R(eL) − R(eLc), CI lower > 0 | 0.70 |
| P-4 | The inherited advantage shrinks: H(160) − H(40) < 0, H = R(eI) − R(eL), CI upper < 0 | 0.60 |
| P-5 | CODE(eL, eLc) at L 160 | 0.70 |
| P-6 (gate) | Positive control DL(fL) ≥ 0.60 (CI lower > 0.55) at every L | 0.85 |

## Readings (fixed now)
- **Gate.** If P-6 fails at an L, P-1 (L 40) or P-5 (L 160) at that L reads "uninformative".
- **P-1 HIT:** batch 42's "learned code" replicates on fresh seeds and on the other CPU class.
- **P-1 miss:** paper 15 reports the learned code as not robust (a knife-edge in batch 42), and keeps only the
  inherited-decoder result as robust (if P-2 HITs).
- **P-3 HIT (and P-4 HIT):** the learned decoder's small gain is a learning-time limit. Longer lives let it pay more
  and close on the inherited decoder.
- **P-3 miss:** the learning-time reading is not supported.

## Manipulation check (designs/mancheck_b46.json; strict, before scoring)
- **Fields per cell:** SENDER, DEC, KEY, K, ETA, TARGET, LIFE (126 fields).
- **Pairs that must differ** (0 byte-identical), 14 in all:
  - eI/eIc, eL/eLc, eI/eL and fL/n0 at each L;
  - eL across L 40/80 and 80/160.

## Smoke (PIT; unscored tags _smk46_0..9, 15 generations, all 54 job specs)
- mancheck PASSED: 126 fields, 14 pairs, 0 identical.
- The scorer ran end to end on a copy with the smoke tags. No verdict or value was read.

## Deviations policy
Any deviation is recorded in b46_RESULTS.md, including the run commits.
