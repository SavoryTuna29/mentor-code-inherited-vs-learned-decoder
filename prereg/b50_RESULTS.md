# Batch 50 RESULTS: channel factorial. A paying code needs messages about the choice at hand; world-content codes carry signal but do not pay beyond no culture. OUTCOME "task-relevant content needed"
**Note (2026-12-04, paper 15 v2 red-team pass):** the OUTCOME label stands by the prereg rule. But Reading 1's "repetition alone … did not produce one" turned on a near miss: DS(eI, TR) 0.594 (CI lower 0.585, not 0.586), 11/30 seeds ≥ 0.60, still rising (0.588 → 0.599 across the window), against a bar that is easier for offer content (fixed rule code DS 0.636 vs 0.741). The robust TR negative is payoff over no mentor. The comparison with paper 13's 0.52 in Reading 2 used non-comparable readouts and is withdrawn (paper 15 §6.1). "13 cells" in the prereg means 13 arm-cells. Numbers unchanged.
(scored 04:28 PIT clock, 2026-12-04; prereg designs/b50_channel_factorial.md, frozen aa0e57e at 03:27:53)

**Gates.**
- Hashes OK (8 files).
- Strict mancheck PASSED: 73 fields, 12 pairs, 0 byte-identical.
- 39/39 jobs on msi, 0 failed, all at the freeze commit aa0e57e8 (no deviation).

## Verdicts (fresh tags _b50s00..29; paired bootstrap, B 10000, seed 12345; generations 266–399)
A = R(eI) − R(eIc); DS = decoded sign accuracy over trials with a score.

| Cell | V-F: R(fF) − R(n0) | V-K: DS(key) | A [95% CI], seeds > 0 | DS(eI) | CODE | eI − n0 |
|---|---|---|---|---|---|---|
| TO (trial, offers) | +0.185 HIT | 0.500 HIT | +0.199 [+0.182, +0.217], 30/30 | 0.615 [0.609, 0.621] | **yes** (P-1 HIT) | +0.140 |
| TR (trial, rule) | +0.170 HIT | 0.500 HIT | +0.095 [+0.078, +0.112], 30/30 | 0.594 [0.586, 0.603] | no (DS mean < 0.60 by 0.006; P-2 miss) | +0.004 [−0.014, +0.022] |
| BO (birth, offers) | +0.024 HIT | 0.500 HIT | +0.006 [+0.004, +0.008], 26/30 | 0.523 [0.514, 0.532] | no (P-4 miss) | +0.005 |
| BR (birth, rule) | +0.170 HIT | 0.500 HIT | +0.059 [+0.041, +0.079], 28/30 | 0.580 [0.570, 0.591] | no (P-3 miss) | −0.060 [−0.079, −0.039] |

- **P-5 (frequency main effect on A): HIT,** +0.115 [+0.104, +0.126].
- **P-6 (content main effect, offers − rule): HIT,** +0.025 [+0.007, +0.042].
- **Interaction:** +0.158 [+0.138, +0.178]. Frequency matters far more for offer content.

**OUTCOME (pre-registered rule): "task-relevant content needed"** (CODE at TO only).

**Cells (R; DS)**
| | TO | TR | BO | BR |
|---|---|---|---|---|
| eI | 0.945; 0.615 | 0.809; 0.594 | 0.811; 0.523 | 0.746; 0.580 |
| eIc | 0.746 | 0.715 | 0.805 | 0.687 |
| fF | 0.990; 0.741 | 0.976; 0.636 | 0.830; 0.746 | 0.976; 0.636 |

- n0 R = 0.806.

## Reading (as fixed in the prereg)
1. **"Task-relevant content needed."** A code reaching the CODE bar evolves only when each message is about the
   choice at hand and arrives at every trial. Repetition alone, with world (rule) content, did not produce one.
2. **Stated at the right strength (not registered; the prereg rule governs):**
   - **The TR miss is a near miss on accuracy.** DS is 0.594, whose CI includes 0.60, and the bits beat the key
     strongly (+0.095, 30/30). But the evolved code is worth nothing over no mentor (+0.004, CI includes 0), while
     the fixed rule code in the same cell is worth +0.170. So with rule content an evolved code carries some
     signal, but not enough to pay.
   - **The birth rule cell (BR) carries signal too** (DS 0.580 vs the key's 0.500; A +0.059), far more than paper
     13's birth message (DS 0.52). But it stays below no culture (−0.060).
     - The two differ in output format (a score on the offers here vs a decoded prior with trust in paper 13), which
       this batch did not vary.
     - So the format plausibly matters for how much a birth-rule code can carry. This is a hypothesis.
   - **Frequency helps most for offer content** (interaction +0.158). A birth message about the first trial's
     offers can help only one trial (the fixed code gains +0.024 there).
3. **Differences not varied** (prereg list, items 1–10) remain limits. In particular, the decoded output format,
   the trust gene, item memos in rule content, the frame type and bits per quantity were not varied.
