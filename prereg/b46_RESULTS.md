# Batch 46 RESULTS: batch 42's learned code replicates; in longer lives the learned decoder pays more and nearly closes the gap to the inherited one
**Note (2026-12-04, paper 15 red-team reviews 1 and 2):** the title's "nearly closes the gap" and Reading 2's "learning-time limit" are superseded by paper 15 §4: about 93% of the gap closure is the inherited code losing value (X.b46.decomp.*), and the learning-time reading applies to accuracy only (life length is also confounded with mentor quality). The original text is kept as the reading at scoring time. Numbers unchanged.
(scored 00:37 PIT clock, 2026-12-04; prereg designs/b46_life_length.md, frozen 375d0d2 at 2026-12-03 19:28:45)

**Gates.**
- Hashes OK (8 files).
- Strict mancheck PASSED: 126 fields, 14 pairs, 0 byte-identical.
- 54/54 jobs on nucbox (amd class), 0 failed.
- **Deviation (disclosed):** all 54 jobs ran at 3 later descendant commits: 2458ce6a ×48, b1c82702 ×5,
  f0204201 ×1. `git diff` from 375d0d2 is empty at each for e1k, e1h, e1b, b46_score and mancheck.

## Verdicts (fresh tags _b46s00..29; paired bootstrap, B 10000, seed 12345; generations 266–399; DL = decoded sign accuracy, last 10 trials of life)
| ID | Prediction | Result | Verdict |
|---|---|---|---|
| P-6 (gate) | DL(fL) ≥ 0.60, CI lower > 0.55, at every L | L 40 0.654; L 80 0.748; L 160 0.802 | HIT |
| **P-1 (primary)** | CODE(eL, eLc), L 40 | R +0.049 [+0.045, +0.053] 30/30; DL 0.609 [0.600, 0.618] | **HIT**: batch 42 replicates |
| P-2 | CODE(eI, eIc), L 40 | R +0.211 [+0.197, +0.227] 30/30; DL 0.617 [0.612, 0.621] | HIT |
| **P-3 (primary)** | G(160) − G(40) > 0, G = R(eL) − R(eLc) | +0.017 [+0.013, +0.021], 28/30 | **HIT** |
| P-4 | H(160) − H(40) < 0, H = R(eI) − R(eL) | −0.120 [−0.133, −0.108], 0/30 | HIT |
| P-5 | CODE(eL, eLc), L 160 | R +0.066 [+0.063, +0.068]; DL 0.703 [0.695, 0.711] | HIT |

**Reported**
- CODE(eL, eLc) at L 80: R +0.065, DL 0.666 (HIT).
- CODE(eI, eIc): L 80 R +0.137, DL 0.633; L 160 R +0.071, DL 0.645 (both HIT).

| L | eI | eL | eI − eL | eIc | eLc | fL | n0 | eI − n0 | eL − n0 | DL eL / eI / fL |
|---|---|---|---|---|---|---|---|---|---|---|
| 40 | 1.047 | 0.914 | +0.133 | 0.836 | 0.866 | 0.909 | 0.895 | +0.153 | +0.020 | 0.609 / 0.617 / 0.654 |
| 80 | 1.167 | 1.103 | +0.064 | 1.029 | 1.038 | 1.090 | 1.072 | +0.095 | +0.031 | 0.666 / 0.633 / 0.748 |
| 160 | 1.250 | 1.238 | +0.012 | 1.180 | 1.172 | 1.223 | 1.210 | +0.040 | +0.028 | 0.703 / 0.645 / 0.802 |

## Reading (as fixed in the prereg)
1. **Batch 42's "learned code" replicates** on fresh seeds and on the other CPU class (P-1 HIT; DL 0.609, against
   0.601 in batch 42). The inherited code replicates too (P-2).
2. **The learned decoder's small gain is a learning-time limit** (P-3, P-4 HIT).
   - In a longer life it pays more against its key (+0.049 → +0.066), decodes better (0.61 → 0.70), and nearly
     closes the gap to the inherited decoder (+0.133 → +0.012).
   - From L 80 on it decodes more accurately than the inherited decoder (0.666 and 0.703, against 0.633 and 0.645).
3. **Reported, not registered:** the inherited code's value over no mentor shrinks with life length (+0.153 →
   +0.040), because a longer-lived agent learns the world itself. The learned code's value over no mentor stays
   small (+0.020 to +0.031). In long lives, the mentor channel matters less whichever decoder is used.
