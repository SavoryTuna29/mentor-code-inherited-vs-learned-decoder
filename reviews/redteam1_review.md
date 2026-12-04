# Red-team review 1 of 2: paper 15, draft 1 (2026-12-04)

"A per-trial mentor code evolves when the decoder is inherited, and a decoder learned within life catches up as lives lengthen"

**Scope and method.** I read `paper.md`, `README.md`, all of `prereg/`, and the code in `repro/`: `e1h_ratchet.py`, `e1k_ratchet.py`, the relevant parts of `e1b_ratchet.py`, both scorers, `mancheck.py` and `reproduce_numbers.py`. I ran no simulator. In a scratch copy (`scratch/`) I ran `reproduce_numbers.py`, which also runs mancheck and both scorers. I wrote two helper scripts, run only on the shipped `log.csv` files:
- `check_labels.py`: checks that every bracketed label resolves.
- `extra.py`: extra paired contrasts, the MACC readout by life length, DA vs DL and decoder norms. It uses the same bootstrap as the scorers: B 10000, seed 12345, over 30 tags, generations 266–399.

I checked references with web search. §5 and the abstract's last result sentence are held, and I did not review them (see m9 for how clearly the hold is marked).

**What checks out**
- `reproduce_numbers.py` exits 0. Its numerical output is identical to the shipped `numbers.txt`. The only differences are the hash match modes on four files (`lf` rather than `raw`), which come from my Windows copy.
- Both strict manipulation checks pass.
- There are 63 batch 42 runs and 54 batch 46 runs, all at 400 generations, η 0.02 and target `own`. The `code_crc32` in every run's `config.json` equals the CRC of the shipped `e1h_ratchet.py` (63/63 runs) or `e1k_ratchet.py` (54/54). So the shipped code is the code that produced the scored runs.
- Every registered verdict re-derives exactly: batch 42 P-0–P-6 and OUTCOME "learned code"; batch 46 P-1–P-6.
- All 38 bracketed labels resolve.
- Every table value in §3 and §4 matches the script and rounds correctly. There is one exception, M1.

---

## MAJOR

### M1. The abstract misquotes the learned decoder's batch 42 accuracy as 61%; it is 60%, on a knife edge
- **Location:** Abstract: "but only just (61%, +0.044 over its key) [F.tests.P-1.*]".
- **Evidence:** `F.tests.P-1.DL` mean = 0.6006 [0.5923, 0.6090], which is 60%. The 61% figure belongs to batch 46 (`G.tests.P-1.DL` 0.6094), not to the label cited.
- **How thin the margin is:** the true margin over the bar is +0.0006, which §3 rounds up to "0.001".
  - Only 17 of 30 seeds have DL ≥ 0.60.
  - The paired CI of DL − 0.60 is [−0.008, +0.009] (`extra.py`).
- **Why it matters:** this is the one place where a rounding error flatters the claim that is weakest.
- **Fix:**
  - Change "61%" to "60%".
  - In §3 write "clears the bar by less than 0.001 (0.6006; 17/30 seeds at or above 0.60; CI 0.592–0.609)".
  - Say that the P-1 HIT rests on the mean-based bar, so the batch 46 replication (0.609, CI lower 0.600) carries most of the weight for "learned code".

### M2. "Catches up as lives lengthen" is mostly the inherited decoder's advantage collapsing, not the learned decoder improving
- **Location:** Title; abstract ("its gap to the inherited decoder shrinks from +0.133 to +0.012"); §4 ("nearly closes the reward gap", "a learning-time limit").
- **Decomposition of P-4**, H(160) − H(40) = −0.120, into changes relative to no mentor (paired, `extra.py`):

  | Change from L 40 to L 160 | Δ, [95% CI] | Seeds in direction |
  |---|---|---|
  | Δ(eI − n0) | −0.112 [−0.127, −0.098] | 0/30 > 0 |
  | Δ(eL − n0) | +0.008 [+0.004, +0.012] | 21/30 > 0 |

  - About 93% of the gap closure is the inherited code losing value as agents learn the world themselves. §4's own "reported, not registered" bullet shows this effect, but the text never connects it to P-4.
  - The learned decoder's value over no mentor is +0.020, +0.031 and +0.028 at L 40, 80 and 160. It peaks at L 80 and then **falls** slightly: L 160 − L 80 = −0.003 [−0.005, −0.0005].
- **Decomposition of P-3**, +0.017: Δ(eL − n0) = +0.008 and Δ(eLc − n0) = −0.009 [−0.010, −0.008]. About half of "pays more against its key in a longer life" comes from the key twin getting worse.
- **Accuracy vs reward:** DL(eL) does rise strongly with L (0.609 → 0.703). The learning-time reading holds for accuracy. In reward it is largely a gap closing because both decoders converge toward the no-mentor level.
- **Fix:**
  - Retitle or reword, e.g. "…and the gap to a learned decoder closes as lives lengthen, mostly because the inherited code's value falls".
  - In the abstract and §4, state the decomposition with the numbers above (as reported, unregistered contrasts, with labels).
  - Reword "the learned decoder's small gain is a learning-time limit" to "its accuracy is learning-time limited; its reward gain over no mentor stays small (+0.02 to +0.03) at every life length".
  - This also affects how the held batch 49 "crossover" should be framed. With both arms approaching n0, a reward crossover would be a small difference between two near-zero channel values.

### M3. Life length also improves the mentor, a confound for the DL-vs-L reading, and §2's MACC statement holds only for batch 42
- **Location:** §2 ("MACC bounds DL: 0.74–0.76 in every arm"; "the 0.60 bar is about 40% of the way…"); §4, P-3, P-4 and "accuracy and reward diverge".
- **Evidence:** in batch 46 the mentor (a parent that itself lived L trials) knows more in longer lives. The `macc`/`mbest` columns of the batch 46 logs (not scored by `b46_score.py`) show:

  | L | MACC | MBEST |
  |---|---|---|
  | 40 | ≈0.76 | ≈0.57 |
  | 80 | ≈0.79 | ≈0.66 |
  | 160 | ≈0.82 | ≈0.72 |

  - DL(fL) at L 160 (0.802) is above batch 42's "bound" of 0.76.
  - Longer life therefore changes three things at once:
    1. the decoder's learning time;
    2. the quality of the learning target (the child's own estimates);
    3. the information the mentor can send.

    Part of the rise in DL(eL), and all of the smaller rise in DL(eI) (0.617 → 0.645, with eI's D fixed for life), reflects the better mentor.
  - The "0.60 bar = 40% of the way to the mentor" calibration does not carry over to L 80 and 160, where the bar is relatively easier (P-5).
- **Fix:**
  - Restrict the §2 MACC sentence to batch 42 (L 40).
  - Report MACC by L for batch 46 as unregistered and add it to `reproduce_numbers.py` with a label.
  - Name the mentor-quality confound in §4 and §7.
  - Optionally express DL as a fraction of MACC per L. For example, at L 160 eL ≈ 0.70/0.82 vs at L 40 0.61/0.76.

### M4. The key-twin contrasts headline the abstract but include the key's own noise cost, which differs by decoder
- **Location:** Abstract ("+0.198 in reward"; "+0.044 over its key"); §3; §7 ("a cost shared within each twin pair"); b42 prereg ("compare like with like").
- **Evidence:** the key twins are below no mentor: eIc −0.053, eLc −0.025, eBc −0.040 (CIs exclude 0, 0/30 seeds > 0).
  - More than half of the learned decoder's +0.044 over its key is the key's cost. Over no mentor it gains only +0.019 [+0.017, +0.021].
  - For eI, +0.198 over the key compares with +0.145 over no mentor.
  - The cost is not shown to be "shared":
    - In eIc, D is pure mutational drift with weak selection. Its mean |D| (0.271) is about that of eI (0.282), whose D is under selection for information.
    - In eLc, D is an LMS fit to noise. Its mean |D| (0.027) is much smaller than eL's (0.071).
    - So the key twin controls for the decoder being present, not for an equal noise load.
- **Context:** the registered verdicts are unaffected; the key contrast is the registered test. The issue is which number the abstract leads with.
- **Fix:**
  - Put the no-mentor contrasts next to the key contrasts in the abstract: eI +0.145; eL +0.019, "pays little".
  - In §7, replace "a cost shared within each twin pair" with "a cost present in both arms of each pair, not shown to be equal; it is larger for inherited than learned decoders (−0.053 vs −0.025)".
  - Optionally note why it exists. The inherited D drifts: founders 0, SD 0.02 per generation over 400 generations, and selection does not remove it.

### M5. The §6 table has an inaccurate row and omits differences that plausibly matter most
- **Location:** §6 table and the "supported statement".
- **Inaccurate row: "Sender's knowledge used: at birth only | at every trial".**
  - In e1h the mentor's knowledge is fixed for the child's whole life: `mwh` and `mmemo` are the parent's end-of-life estimates, set once per generation.
  - As far as I can tell, that is the same knowledge a birth message would encode.
  - What differs is how often that fixed knowledge is queried, and about which items, not what the sender knows.
  - Fix: "Sender's knowledge: the parent's end-of-life estimate in both; queried once vs once per trial for the offers at hand".
- **Missing rows:**
  1. **Bits per encoded quantity.** At k = 8 the per-trial code spends about 1 bit per offer value. The birth message spends k bits over 80 quantities. At equal k that is about 10× more bandwidth per quantity, plus 40 messages per life, about 40× more bits in total. This is a plausible sole explanation and should be named explicitly.
  2. **Generalisation demand.** Per-trial messages are about exactly the items being chosen, so the receiver needs no generalisation. Birth messages must generalise through the rule to items met later.
  3. **How often the decoder's output enters a choice, and whether it can be discounted.** Here the score is added to every one of the L choices at a fixed weight and is never down-weighted as the child's own posterior sharpens. A birth prior is gradually overridden by data. The "How errors cost" row hints at this but does not say it.
  4. **Sign-flip vs permutation frame.** The current row lists both frames but not their consequence:
     - Paper 13's frame keeps slot identity (feature f is still feature f) and hides only signs.
     - The permutation hides identity.
     - These block different things, and the reader needs to be told so.
  5. **What paper 13's k values, generations and host classes were.** Is the same k = 8 compared? Please state it.
  - I cannot check the paper 13 columns against code, because paper 13's simulators are not shipped. The authors should verify each paper 13 cell against paper 13's code: the "80 inputs", trust-gene role and item-channel weight.
- **"Supported statement":** it is a cross-paper comparison (different seeds, batches and possibly k and host classes). It is acceptable as phrased only with "did not" scoped to paper 13's tested settings. Suggest: "…yields an inherited code that pays, where paper 13's birth message about the whole world (at the k tested there) did not; with roughly 10–40× more bits per relevant quantity here, bandwidth alone could explain the difference."

---

## MINOR

**m1. "Still earning less" and "decodes more accurately" at L 80 and 160 are stated without CIs or labels.**
- Abstract and §4.
- Paired contrasts:
  - eI − eL in R: L 160 +0.012 [+0.006, +0.019], only 19/30 seeds > 0; L 80 +0.064 [+0.055, +0.073].
  - DL(eL) − DL(eI): L 80 +0.033 [+0.026, +0.040]; L 160 +0.058 [+0.051, +0.065].
- The table's eI − eL column and these comparisons have no labels in `reproduce_numbers.py`.
- Fix: add labelled, unregistered contrasts.

**m2. The comparison favours the learned decoder by construction, and the evidence for the "plausible reason" is already in the logs.**
- §4 compares DL of eL, measured only over the last 10 trials, with eI, whose D is constant over life.
- The `dacc_all` column (DA, all trials) shows:
  - DA(eL) − DA(eI): L 40 −0.047, L 80 −0.014 [−0.020, −0.008], L 160 +0.020.
  - So over the whole life the learned decoder is more accurate only at L 160.
- Fix:
  - Say "late in life" in the abstract ("decodes the sign … 61% of the time" for eL is late-life only).
  - Report DA as support for the "accurate only late in life" explanation.
- **An alternative explanation that is not mentioned is score scale.**
  - An LMS fit to the child's own centred estimates makes D's output no larger than the child's own belief spread.
  - That spread starts at about 0 and is regression-diluted.
  - The learned score can therefore never carry more weight than the child's own beliefs, however accurate its signs. An evolved D can scale up freely.
  - Mean |D| supports this: eL 0.077 / 0.131 / 0.187 across L vs eI ≈ 0.27 (`dnorm`).
  - DL is scale-invariant and reward is not. So accuracy-without-reward may be a scale effect, not just timing.
  - This matters for batch 49's "accuracy without reward" reading.

**m3. "Learning signal is sensed-only": confirmed, with one wording point.**
- In e1h the `own` target uses only the child's posterior (`wh`, from its own bites and the public item features X) and its own memos.
- The update reads `bits` (the received message) and the child's own score, never `v`, `w` or the mentor's `y`.
- The `TARGET == "r"` branch uses only the tasted reward `r`. There is no leak.
- Wording point: the child's estimates are shaped by mentor-guided choices (what it tastes). That is legitimate, but say it, since the target is not independent of the channel.
- The frame claim is also confirmed:
  - E and D are both indexed by position.
  - Positions are a fresh permutation per child and per trial, so neither gene can carry item or slot information.
  - P-5 (key DL ≈ 0.500) is guaranteed by this construction. It is a code check, not evidence. Say so.

**m4. The generation window differs between prereg and code.**
- The b42 prereg and the docstring of `b42_score.py` say "generations 267–399".
- The code (`lo = 2*len//3` = 266) and the paper use 266–399.
- The frozen code governs, so this is harmless, but add it to the deviations or a footnote in `b42_RESULTS.md`.

**m5. Related work: a misattribution and missing references.**
- "How signaling conventions are established" is by **Cochran & Barrett** (a 2020–21 manuscript, apparently in *Synthese*; verify venue and pages). It is not Barrett alone, and it has no reference entry. Add a full entry.
- Kamo et al. and Suzuki & Arita have years only in the reference list. In-text they are cited without years. Note that Suzuki is first author.
- Verified as cited: Barrett 2006 (IMBS tech. report MBS 06-09), Kamo et al. 2002 (269:1765–1771), Suzuki & Arita 2008 (ALife XI 608–615), and Huttegger et al. 2014. The other entries match my knowledge.
- **Missing, and relevant to the questions asked:**
  - **Innate vs learned communication systems:**
    - Hurford (1989), "Biological evolution of the Saussurean sign…";
    - Oliphant & Batali (1997), "Learning and the emergence of coordinated communication";
    - MacLennan & Burghardt (1993), synthetic ethology, which explicitly compares evolved communication with and without learning: the closest alife precedent to the eI/eL/eB design.
  - **Cultural vs genetic transmission of conventions:** iterated learning (Kirby 2001; Smith, Kirby & Brighton 2003; Kirby, Griffiths & Smith 2014).
  - **Emergent communication with learned listeners:**
    - Foerster et al. (2016) and Lazaridou et al. (2017, referential games), which the G25 note mentions but the paper drops;
    - the per-trial "message about the offers in front of you" is a referential game.
  - **Baldwin and learning–evolution interaction:** Ackley & Littman (1991).
  - **Lewis (1969)** for the signalling game itself.
  - **Life history:** Fogarty et al. (2019), on lifespan and social learning, which is in the G25 note but not the paper. Lipowski & Lipowska is also in the prereg's G25 but not the paper.
  - **The mentor channel is social learning:** Rendell et al. (2010) on social learning strategies; Rogers (1988) on the value of social learning falling as individual learning suffices. The latter is directly relevant to M2.

**m6. "MACC bounds DL" is not strictly true.**
- §2. DL is a function of the mentor's information, but sign agreement after a nonlinear code is not mathematically capped by MACC.
- Fix: say "roughly bounds" or "is the natural reference".

**m7. "Ceiling" for fF.**
- fF is one fixed scheme (sign bits, D = 0.5·I), not an upper bound on what the channel could deliver.
- Fix: call it a "fixed reference" or "hand-built code".

**m8. A replication confound and a cross-batch level difference, both unstated.**
- "Replicates on fresh seeds and the other CPU class" changes seeds and class together, so a class effect cannot be separated. That is acceptable, but say so.
- n0 at L 40 differs between batches: 0.839 in b42 vs 0.895 in b46. With between-seed SD ≈ 0.26–0.29 this is within seed noise, but it is worth a sentence because §4 compares DL across batches.

**m9. Batch 49 materials are referenced but not shipped, and the README overstates the contents.**
- `paper.md` §5 cites `prereg/b49_crossover.md`; §9 cites `b49_score.py`. Neither is shipped.
- The README lists `paper.pdf`, `reviews/` and "pre-registrations (batches 42, 46 and 49)". `paper.pdf`, `reviews/` and the batch 49 prereg do not exist.
- The README title omits the "[… HELD]" marker.
- **Hold marking:** the hold itself is clearly marked in the paper title, the version line, the abstract and the §5 heading.
- Fix: ship `b49_crossover.md` and its `.sha256` now. They were frozen before scoring, and shipping them lets a reader check the readings were fixed in advance. Also align the README with the actual contents.

**m10. Freeze timing cannot be verified.**
- Hashes prove content but not timing; the freeze commits are private.
- This is disclosed, so it is a nit-level transparency point. Consider an external timestamp, e.g. a public gist with the hash files, for future batches.

---

## NITS

- **n1.** §2 says the "Bayesian life … unchanged". In fact e1h re-implements the life loop (copied, with the mentor score added). Only the world, maps and decode are imported. The n0 arm appears to follow e1b's RNG order. Say "re-implemented, identical for n0" or similar.
- **n2.** §3 "At k = 16 the same holds" cites only eI. `b42_RESULTS.md` says CODE holds for I, L and B at k = 16 (eL +0.087, DL 0.622). This is worth stating, since eL at k = 16 is the one place the learned code clears the bar comfortably. At k = 4, eB's DL is 0.5997, also a near miss.
- **n3.** §7 ("k = 4 sits just under the DL bar") is true for all three decoders (0.578–0.600). Say "for all three decoders".
- **n4.** Abstract: "the other CPU class [G.tests.P-1.*, G.tests.P-2.*]" is fine. The number "+0.044" should also appear with its CI once.
- **n5.** The §4 table caption "Values: [G.cells.*, …]" covers the eI − eL column only by derivation. Either add labels or say "differences computed from G.cells".
- **n6.** In the b42 prereg, mentor accuracy is "about 0.76"; in the paper, "about 0.75". Pick one; the batch 42 data give 0.74–0.76.
- **n7.** The DL of n0 is 0.500 by construction (all scores tie). In the §3 cell table, mark it "—" or "by construction".

---

## Consistency (title, abstract, §1–§9, README)
- The numbers in the abstract, §3, §4 and the RESULTS files agree, except "61%" (M1).
- The title's "catches up" is stronger than the reward data support (M2).
- §2's MACC statement contradicts the batch 46 positive control at L 160 (M3).
- The README differs from the shipped contents and from the paper's held title (m9).
- §7 repeats the "shared cost" assumption (M4).
- No contradictions between the prereg and the paper on priors, tests or outcomes. All priors match: b42 0.85/0.45/0.55/0.75/0.20/0.95/0.90; b46 0.45/0.90/0.70/0.60/0.70/0.85.
- **Development smoke and target choice:** disclosed in the epistemic box, §2, §7 and the prereg. The scored seeds are fresh. Given the disclosure, P-1's prior of 0.45 after seeing dev DL 0.61 is acknowledged as informed. This is adequately handled, though the abstract could carry a few words ("priors set after a development smoke").

## Verdict

**Yes: material issues must be fixed before the second red team.** No registered verdict changes; all re-derive exactly, and the code that ran is the code shipped.

The material fixes are:
1. **M1:** the misquoted 61% → 60% on the weakest primary result, and the knife-edge margin stated honestly.
2. **M2:** the title and abstract claim the learned decoder "catches up". The shipped data show the gap closes about 93% because the inherited code's value falls, while the learned decoder's gain over no mentor stays at +0.02–0.03 and dips from L 80 to L 160. The title, abstract and §4 must say this.
3. **M3:** the mentor-quality confound in the life-length manipulation (MACC 0.76 → 0.82), and the §2 MACC statement restricted to batch 42.
4. **M4:** report no-mentor contrasts beside key contrasts in the abstract, and drop the unsupported "shared cost" claim.
5. **M5:** correct the "Sender's knowledge" row of §6 and add the bandwidth-per-quantity and generalisation differences.

The minor items (m1–m10) should be fixed in the same pass but do not on their own block the second red team.

Sources checked: [Barrett 2006, eScholarship](https://escholarship.org/uc/item/5xr0b0vp); [Cochran & Barrett draft, "How signaling conventions are established"](https://faculty.sites.uci.edu/jeffreybarrett/files/2021/02/Revision__How_signaling_conventions_are_established.pdf); [Kamo, Ghirlanda & Enquist 2002, PMC1691102](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691102); [Suzuki & Arita 2008, researchr](https://researchr.org/publication/SuzukiA08).
