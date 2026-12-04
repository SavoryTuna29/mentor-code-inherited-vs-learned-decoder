# Batch 49 RESULTS: in long lives the learned decoder overtakes the inherited one on reward, by a small margin, as both channels approach no-mentor value. OUTCOME "learned overtakes"
(scored 02:59 PIT clock, 2026-12-04; prereg designs/b49_crossover.md, frozen 851e603 at 00:42:07)

**Gates.**
- Hashes OK (8 files).
- Strict mancheck PASSED: 84 fields, 9 pairs, 0 byte-identical.
- 36/36 jobs on nucbox, 0 failed.
- **Deviation (disclosed):** 4 jobs ran at the freeze commit 851e6030 and 32 at 2 later descendant commits:
  4effaeb2 ×22 and 0b1b5408 ×10. `git diff` from 851e603 is empty at each for e1k, e1h, e1b, b49_score and
  mancheck.

## Verdicts (fresh tags _b49s00..29; paired bootstrap, B 10000, seed 12345; generations 266–399)
| ID | Prediction | Result [95% CI], seeds > 0 | Verdict |
|---|---|---|---|
| P-6 (gate) | DL(fL) ≥ 0.60 at each L | L 240 0.811; L 320 0.823 | HIT |
| **P-1 (primary)** | R(eL) − R(eI) CI lower > 0 at L 320 | +0.0138 [+0.0103, +0.0173], 26/30 | **HIT** |
| P-2 | ... at L 240 | +0.0057 [+0.0004, +0.0111], 20/30 | HIT (by 0.0004) |
| P-3 | H(320) − H(240) < 0, H = R(eI) − R(eL) | −0.0081 [−0.0139, −0.0023] | HIT |
| P-4 | DL(eL) − DL(eI) > 0 at L 320 | +0.070 [+0.064, +0.075], 30/30 | HIT |

**OUTCOME (pre-registered rule): "learned overtakes"** (first seen at L 240, on a knife edge, and clearly at L 320).

**Accuracy-vs-reward split (registered report)**
| L | R(eL) − R(eI) | DL(eL) − DL(eI) | eI − n0 | eL − n0 | DL eL / eI / fL |
|---|---|---|---|---|---|
| 240 | +0.006 [+0.000, +0.011] | +0.064 [+0.058, +0.071] | +0.019 [+0.011, +0.027] | +0.025 [+0.021, +0.028] | 0.712 / 0.647 / 0.811 |
| 320 | +0.014 [+0.010, +0.017] | +0.070 [+0.064, +0.075] | +0.006 [−0.000, +0.012] | +0.020 [+0.016, +0.023] | 0.721 / 0.651 / 0.823 |

- CODE(eL, eLc): L 240 R +0.061, DL 0.712; L 320 R +0.057, DL 0.721 (both HIT).
- CODE(eI, eIc): L 240 R +0.046, DL 0.647; L 320 R +0.029, DL 0.651 (both HIT).
- Key twins remain below n0 (−0.023 to −0.038).

## Reading (as fixed in the prereg)
1. **"Learned overtakes."** In long enough lives (first seen at L 240, clearly at L 320), the learned decoder earns
   more than the inherited one. Paper 15 reports the crossover.
2. **The terms in which it is reported** (written into paper 15 §5 before scoring, after red-team review 1 M2):
   - Both channel values are small and approaching the no-mentor level. At L 320 the inherited code is +0.006 over
     no mentor (CI includes 0), and the learned decoder +0.020.
   - The crossover is mainly the inherited code's value falling to about zero, while the learned decoder keeps a
     small value. It is not the learned decoder becoming large.
   - The learned decoder's accuracy lead is large throughout (+0.06 to +0.07).
3. **Cross-batch note (not tested):** absolute reward levels here are below batch 46's at L 160 (n0 1.084 at L 240
   vs 1.210 at L 160). The seeds (worlds) differ, and only within-batch contrasts are interpreted.
