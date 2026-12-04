# Batch 42 RESULTS: through a per-trial mentor channel, an inherited decoder makes a strong code; a within-life learned decoder just clears the bar. OUTCOME "learned code"
**Note (2026-12-04, paper 15 red-team 2 m2):** fF is a fixed reference, not a ceiling; Reading 3's "is the difference between these setups" is a hypothesis (paper 15 §6 lists the channel differences); eI's DL 0.614 is about 46% of the way from chance to the mentor's 0.75 (the 0.60 bar is 40%). Numbers unchanged.
**Note (2026-12-04, paper 15 red-team 1 m4):** the prereg and scorer docstring say "generations 267–399"; the frozen scorer code reads generations 266–399 (the last third of 400 rows). The code governs; this note records the mismatch. Numbers unchanged.
(scored 19:20 PIT clock, 2026-12-03; prereg designs/b42_mentor_decoder.md, frozen a5aa9e4 at 17:41:45)

**Gates.**
- Hashes OK (7 files).
- Strict mancheck PASSED: 147 fields, 21 pairs, 0 byte-identical.
- 63/63 jobs on msi, 0 failed.
- **Deviation (disclosed):** 20 jobs ran at the freeze commit a5aa9e49. The other 43 ran at 5 later descendant
  commits: 31f61765 ×28, 0491bd84 ×7, 94e8bb4a ×6, 0afcbdd4 ×1, eecf959c ×1. `git diff` from a5aa9e4 is empty at
  each for e1h, e1b, b42_score and mancheck.

## Verdicts (paired bootstrap over 30 tags, B 10000, seed 12345; generations 266–399; DL = decoded sign accuracy, trials 31–40)
| ID | Prediction | Result [95% CI], seeds > 0 | Verdict |
|---|---|---|---|
| **P-0 (gate)** | DL(fL) ≥ 0.60, CI lower > 0.55 | 0.640 [0.627, 0.654] | **HIT**: the learning machinery works |
| **P-1 (primary)** | CODE(eL, eLc), k 8 | R +0.044 [+0.040, +0.048] 30/30; DL 0.601 [0.592, 0.609] | **HIT (just)** |
| **P-2 (primary)** | CODE(eI, eIc), k 8 | R +0.198 [+0.186, +0.211] 30/30; DL 0.614 [0.609, 0.619] | **HIT** |
| P-3 | R(eI) − R(eL) > 0 | +0.126 [+0.114, +0.138] | HIT |
| P-4 | R(eB) − R(eI) > 0 | +0.007 [−0.003, +0.018], 18/30 | miss |
| P-5 (validity) | key arms' DL within [0.49, 0.51] | 0.500 in all three | HIT |
| P-6 | R(fF) − R(eI) > 0 | +0.048 [+0.040, +0.055] | HIT |

**OUTCOME (pre-registered rule): "learned code"** (P-0 HIT, P-1 HIT).

**Cells (k 8; R, DL)**
| | n0 | fF (ceiling) | fL (positive control) | eI | eL | eB | eIc | eLc | eBc |
|---|---|---|---|---|---|---|---|---|---|
| R | 0.839 | 1.031 | 0.853 | 0.983 | 0.858 | 0.991 | 0.785 | 0.813 | 0.799 |
| DL | 0.500 | 0.739 | 0.640 | 0.614 | 0.601 | 0.623 | 0.500 | 0.500 | 0.500 |

- **Versus no mentor (n0):** eI +0.145, eB +0.152, eL +0.019, fL +0.014 (all 30/30); key arms −0.025 to −0.053
  (0/30).
- **Mentor accuracy:** MACC 0.74–0.76 and MBEST 0.54–0.58 in every arm (chance 0.125).
- **k 4 and k 16 (reported, no verdict):**
  - CODE holds at k 16 for I, L and B (DL 0.62–0.63; R vs key +0.227, +0.086, +0.195).
  - At k 4, DL is 0.58–0.60, just under the bar, although R vs key is positive (+0.154, +0.021, +0.148).

## Reading (as fixed in the prereg)
1. **A within-life learned decoder makes a paying code, but only just, and it pays little.**
   - It beats its key twin in 30/30 seeds, and its late-life sign accuracy clears 0.60 by 0.001 (CI lower 0.592).
   - The gain over no mentor is small (+0.019), because the decoder is learned too late in a 40-trial life to help
     much.
   - The learning signal is the child's own estimates. Learning from bite outcomes alone could not learn a
     convention at all in dev smoke (prereg).
2. **An inherited decoder makes a strong code in this channel (P-2).**
   - +0.198 over its key twin, +0.145 over no mentor, DL 0.614: about 40% of the way from chance to the mentor's
     own 0.75. It stays below the fixed code (P-6).
   - Inherited beats learned (P-3), and learning on top of an inherited decoder adds nothing detectable (P-4).
3. **The paper 13 link (hypothesis for paper 15, not a revision of paper 13).**
   - Under a per-trial shared frame that blocks genetic memory, an inherited code evolves and pays.
   - Under paper 13's birth message with a per-birth frame, none did (batches 39 and 41).
   - Many messages per life, each about the offers in front of the agent, is the difference between these setups.
     So paper 13's negative plausibly depends on the one-message channel, not on the decoder being inherited. The
     two setups also differ in what is encoded (offer values vs a rule and memos), so this is not a controlled
     contrast.
