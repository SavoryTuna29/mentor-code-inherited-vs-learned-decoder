# Red-team review 2 of 2 (final pass): paper 15, draft 3 (2026-12-04)

"A per-trial mentor code evolves when the decoder is inherited; a decoder learned within life barely pays, the gap closes as lives lengthen mostly because the inherited code's value falls, and in long lives the learned decoder overtakes by a small margin"

## Scope and method

- **What I read:** `paper.md`, `README.md`, all of `prereg/` (the three preregs, hash files, mancheck specs, RESULTS notes, runner logs, G25), `reviews/redteam1_review.md` and `redteam1_responses.md`, `repro/b49_score.py` and `repro/reproduce_numbers.py`.
- **No simulator was run.**
- **Copy and rerun:** I copied `repro/` and `prereg/` into `scratch/` and ran `reproduce_numbers.py` there. It exits 0. Its output is byte-identical to the shipped `numbers.txt`, except that five hash lines match in `lf` mode rather than `raw`. That comes from line endings in my Windows copy; every file still matches its registered hash.
- **Helper scripts** (in `helpers/`, run only on the shipped `log.csv` and `config.json` files):
  - `b49_indep.py`: an independent re-derivation of batch 49 from the logs. It reads the logs directly rather than going through the scorer. It also checks every config, does a bootstrap-seed sensitivity test, gives t-intervals, and covers MACC, DA and |D| at L 240 and 320.
  - `b49_robust.py`: P-2 under other generation windows, a two-look (Bonferroni) interval, and the spread of n0 across seeds.
  - `b49_trend.py`: how the reward contrasts drift across generations, by block and by within-window slope (batches 46 and 49).
  - `check_labels.py`: checks that every bracketed label in `paper.md` resolves to a key of `numbers.txt`.
- **References:** checked with web search (sources at the end).

## What checks out

- **Provenance of batch 49.**
  - 36/36 run directories exist, at 400 generations, η 0.02, target `own`, k 8, with the correct LIFE and arm.
  - SENDER, DEC and KEY match each arm (eI evo/I/0, eIc evo/I/1, eL evo/L/0, eLc evo/L/1, fL fixed/L/0).
  - Tags are `_b49s00..29`. Each tag has 400 consecutive generations and is paired across arms and L.
  - `code_crc32` in every config equals the CRC of the shipped `e1k_ratchet.py`.
- **Freeze and runner log.**
  - The freeze was at 00:42:07 and the first job started at 00:42:15.
  - Jobs ran at three commits: 4 at 851e6030, 22 at 4effaeb2 and 10 at 0b1b5408. This matches the deviation note in `b49_RESULTS.md`.
  - 0 jobs failed. Scoring was at 02:59, as the RESULTS note says.
- **The prereg was followed** (`prereg/b49_crossover.md`): same arms, L values, tags, host, generations, readouts, window (266–399), bootstrap (paired, B 10000, seed 12345) and OUTCOME rule. "Overtakes" is defined on reward. The split is reported, and so is the L at which the crossover is first seen. The strict mancheck passes.
- **Independent re-derivation of batch 49** (from the logs, without the scorer). It reproduces every value exactly:

  | Test | Mean | 95% CI | Seeds > 0 | Verdict |
  |---|---|---|---|---|
  | P-6, L 240 | 0.811 | [0.801, 0.821] | | HIT |
  | P-6, L 320 | 0.823 | [0.814, 0.832] | | HIT |
  | P-1 (L 320) | +0.0138 | [+0.0103, +0.0173] | 26/30 | HIT |
  | P-2 (L 240) | +0.0057 | [+0.0004, +0.0111] | 20/30 | HIT |
  | P-3 | −0.0081 | [−0.0139, −0.0023] | | HIT |
  | P-4 | +0.0695 | [+0.0637, +0.0754] | 30/30 | HIT |

  - OUTCOME: "learned overtakes".
  - The split table (both L), all arm-minus-n0 contrasts and both CODE contrasts per L also match.
- **P-2 is robust to the bootstrap seed.**
  - Across 200 bootstrap seeds, the CI lower bound ranges from +0.0002 to +0.0006 and is never ≤ 0.
  - The t-interval lower bound is +0.0001.
  - Dropping any one seed leaves the mean at least +0.0047.
- **Batches 42 and 46:** every verdict, cell and contrast quoted in §2–§4 and the abstract matches `numbers.txt` and rounds correctly, except one CI bound (m4).
- **Labels:** all 64 distinct bracketed labels in `paper.md` resolve. None is dangling.
- **Priors match the preregs:** batch 49 0.95/0.35/0.20/0.55/0.90. Batches 42 and 46 were already checked in review 1 and are unchanged.
- **Title, abstract and §5 report the crossover at roughly the right strength** (task 2): "by a small margin"; "on a knife edge" at L 240 with CI lower +0.0004; "as both channels approach no-mentor value"; and the inherited code +0.006 over no mentor with a CI that includes 0. The mentor confound is stated, and the paper 13 contrast is called a hypothesis. A1 below adds a caveat these statements do not yet carry.

---

## MAJOR

### A1. The L 240 crossover depends on the window and is shrinking within it, because the inherited code is still evolving at L 240
- **Location:**
  - Abstract: "by +0.006 at 240 trials (on a knife edge)".
  - §5: P-2 row; "first at L 240, where the CI lower bound is +0.0004".
  - §5: "the learned decoder keeps a small, roughly constant value".
  - `b49_RESULTS.md`: "first seen at L 240".
- **Evidence:** `helpers/b49_trend.py` and `b49_robust.py`, post hoc, using the registered bootstrap.
  - **R(eL) − R(eI) at L 240 falls steadily across generations.** By block:

    | Generations | 100–199 | 200–265 | 266–332 | 333–399 |
    |---|---|---|---|---|
    | R(eL) − R(eI), L 240 | +0.0121 | +0.0107 | +0.0073 | +0.0042 |

    - The cause is that eI − n0 is still rising: +0.012 → +0.014 → +0.017 → +0.021.
    - Its slope inside the scored window is +0.0052 per 100 generations, CI [+0.0018, +0.0084].
    - eL − n0 is flat (+0.024 to +0.025).
  - **The same P-2 contrast under other windows:**

    | Window | Mean | 95% CI |
    |---|---|---|
    | 200–399 | +0.0074 | [+0.0023, +0.0124] |
    | 250–399 | +0.0061 | [+0.0008, +0.0114] |
    | 266–399 (registered) | +0.0057 | [+0.0004, +0.0111] |
    | 300–399 | +0.0047 | [−0.0007, +0.0101] |
    | 350–399 | +0.0039 | [−0.0016, +0.0094] |

  - **P-1 at L 320 is stable.** R(eL) − R(eI) is about +0.013 to +0.014 in each block, with a within-window slope of +0.0003 [−0.0034, +0.0042].
  - **Two looks.** P-1 and P-2 are two looks at "overtakes". With a Bonferroni-adjusted 97.5% interval, P-2's CI is [−0.0005, +0.0118] and P-1's is [+0.0098, +0.0178].
- **Why it matters:**
  - The registered window governs the verdict, and the P-2 HIT stands.
  - But "first seen at L 240" reads as a property of the system at L 240. The data say the L 240 margin was still closing at generation 399, because the inherited decoder had not finished evolving. That shortfall is a non-equilibrium effect, and it favours the learned arm: the learned D needs no generations to build.
  - The same pattern is in batch 46 at L 40 and L 80. There the eI − n0 slope is positive (+0.009 and +0.013 per 100 generations, CIs exclude 0). So the inherited code's advantage at short L is, if anything, understated at 400 generations.
  - §7's "400 generations" limitation does not say any of this.
- **Fix** (wording only; no re-run or re-analysis of verdicts):
  - Add one post hoc, X-labelled sentence to §5. For example: "At L 240 the inherited code was still improving across the scored window (eI − n0 slope +0.005 per 100 generations), and R(eL) − R(eI) fell from +0.007 in generations 266–332 to +0.004 in 333–399. Its CI includes 0 for windows starting at 300 or later. The L 240 crossover may not persist with more generations; the L 320 crossover is stable across the window."
  - In the abstract, extend "(on a knife edge)" to "(on a knife edge, and shrinking across generations)", or drop "first seen at L 240" in favour of "clearly at 320".
  - In §7, change "400 generations" to say that the inherited decoder had not equilibrated at L 40, 80 and 240, which biases eI − eL toward the learned arm.
  - Add the block means or slopes to `analysis/p15_rt1.py` with X labels.

---

## MINOR

### m1. Cochran & Barrett is a published article, but the paper cites it as an unpublished manuscript
- **Location:** References; §8 (cited without a year).
- **Evidence:** Cochran, C. T. & Barrett, J. A. (2021). How signaling conventions are established. *Synthese* 199, 4367–4391. doi:10.1007/s11229-020-02982-9 (published online 6 Jan 2021).
- **Fix:** replace the entry with this citation and cite it in the text as "Cochran & Barrett (2021)".

### m2. `b46_RESULTS.md` still carries the draft-1 framing that review 1 M2 corrected in the paper
- **Location:** `prereg/b46_RESULTS.md`.
  - Its title: "pays more and nearly closes the gap to the inherited one".
  - Its Reading 2: "The learned decoder's small gain is a learning-time limit … nearly closes the gap".
- **Problem:** the paper (§4) now says that about 93% of the closure is the inherited code losing value, and that the learning-time reading applies to accuracy only. A reader of the repository finds two incompatible readings. For m4 of review 1 the authors added a dated note to `b42_RESULTS.md`; no such note was added here.
- **Related leftovers in `b42_RESULTS.md`:**
  - The cell table still labels fF as "(ceiling)" (review 1 m7).
  - Reading 3 says the per-trial channel "is the difference between these setups", which is stronger than §6's hypothesis framing.
  - Reading 2 says eI's DL of 0.614 is "about 40% of the way" to 0.75. It is about 46%; 40% is the 0.60 bar's position (§2).
- **Fix:** add a dated post hoc note at the top of `b46_RESULTS.md` (and extend the one in `b42_RESULTS.md`), pointing to paper §4 and §6 and to the X.b46.decomp labels. Leave the original text intact as the frozen-time reading.

### m3. The learned decoder's value over no mentor is not "roughly constant"; it is also falling in long lives
- **Location:** §5: "while the learned decoder keeps a small, roughly constant value".
- **Evidence:**
  - Across L 80 → 160 → 240 → 320, eL − n0 is +0.031, +0.028, +0.025, +0.020.
  - Within batch 49 (paired), Δ(eL − n0) from L 240 to L 320 is −0.0053 [−0.0065, −0.0041], with only 2 of 30 seeds rising.
  - The crossover's growth from L 240 to L 320 (P-3, −0.008) decomposes into Δ(eI − n0) −0.013 [−0.019, −0.008] and Δ(eL − n0) −0.005. So "mainly the inherited code falling" holds (about 70%), but both channels are shrinking.
- **Fix:**
  - Replace the phrase with: "while the learned decoder's value also declines, more slowly (+0.025 to +0.020 from L 240 to 320)".
  - Optionally add the two Δ values with X labels.
  - This strengthens the paper's own point that "overtakes" is a difference between two vanishing quantities.

### m4. One CI bound in the §4 table is misrounded
- **Location:** §4 second table, L 160, DL eL − eI: "+0.058 [+0.051, +0.065]".
- **Evidence:** `X.b46.DL_eL_minus_eI.160` CI upper = 0.064460, which rounds to +0.064. (Review 1 quoted +0.065 from its own script.)
- **Fix:** change it to [+0.051, +0.064].

### m5. Several labels do not point at the number quoted, and several numbers have no label
- **Mismatched labels:**
  - Abstract: "shrinks from +0.133 to +0.012 [G.tests.P-4]". G.tests.P-4 is −0.120. The two quoted values are `X.b46.R_eI_minus_eL.40` and `.160`.
  - Abstract: "+0.02 to +0.03 [X.b46.decomp.*]". The decomp labels are changes (+0.008 and so on). The levels are `G.reported.eL-n0 L40/L80/L160`.
- **Numbers with no label** (each has a key in `numbers.txt`; cite it):
  - Abstract: "0.61 to 0.70" (`G.tests.P-1.DL`, `G.tests.P-5.DL`).
  - §4: "0.839 vs 0.895" (`F.cells.n0_k8.R`, `G.cells.n0_L40.R`).
  - §5: "no mentor 1.084 at L 240 vs 1.210 at L 160" (`H.cells.n0_L240.R`, `G.cells.n0_L160.R`).
  - §5: "The positive control reaches 0.82" (`H.tests.P-6.*`).
  - §5: "accuracy lead +0.06 to +0.07, reward lead +0.006 to +0.014" (the H.reported.split labels).
- **Derived numbers:** "93%", "40% of the way" and "10–40×" are derived and acceptable as written. A footnote saying how 93% is computed (0.112 / 0.120) would help.
- **Fix:** correct the two mismatched labels and add the missing ones.

### m6. The mentor-quality confound in §5 is asserted without the mentor readout
- **Location:** §5: "The mentor-quality confound of §4 applies here too. The positive control reaches 0.82."
- **Evidence:** the logs' `macc` column gives MACC ≈ 0.825 at L 240 and 0.835 at L 320 (mean over the mentor arms; `helpers/b49_indep.py`). The positive control fL (0.811 and 0.823) is now within about 0.01 of the mentor's own accuracy.
- **Fix:** add MACC and MBEST at L 240 and 320 as X.b49.mentor.* (mirroring X.b46.mentor.*) and quote them. That fL is almost at MACC is worth one clause: the learning machinery is near the mentor's limit at long L.

### m7. "As pre-registered" in the abstract can be read as "as predicted"
- **Location:** Abstract: "the learned decoder overtakes the inherited one on reward, as pre-registered".
- **Problem:** the registered priors for overtaking were 0.35 (L 320) and 0.20 (L 240). The authors expected it to be unlikely. What was pre-registered is the criterion.
- **Fix:** write "by the pre-registered criterion (reward CI lower bound > 0; priors 0.35 and 0.20)".

### m8. §6's "10–40 times more bits per relevant quantity" mixes two different ratios, and the table row is stale for batch 49
- **Location:** Abstract and §6 ("roughly 10–40 times more bits per relevant quantity"); §6 table row "Messages per life: 40 (one per trial; L of them in batch 46)".
- **Problem:**
  - 10× is bits per quantity per message.
  - 40× is total bits per life at L = 40 only. At L 160–320 it is 160–320×.
  - Neither ratio is "per relevant quantity" in the sense of 10–40.
- **Fix:**
  - Write "about 10× more bits per encoded quantity per message, and 40× (at L = 40) to 320× (at L = 320) more bits per life".
  - Change the table row to "L of them in batches 46 and 49".

### m9. The claim that §5's terms were written before scoring cannot be checked from the repository
- **Location:** §5: "The terms in which a crossover would be reported … were written into this section before batch 49 was scored". `b49_RESULTS.md` makes the same claim.
- **Problem:**
  - The frozen prereg does not contain these terms. Its "learned overtakes" reading is the stronger "learning the convention within life pays more than inheriting it".
  - No draft-2 snapshot or hash is shipped.
  - The paper's final wording is appropriately more cautious than the prereg's reading, so this does not change any conclusion. But as written it is an unverifiable provenance claim.
- **Fix:** either ship the draft 2 `paper.md` (or its hash with the commit time), or soften the sentence to "were added after red-team review 1, before batch 49 was scored (not externally verifiable)".

---

## NITS

- **n1.** Title length. At about 45 words it is accurate but very long for a title. It also reads as if the learned decoder made no code, whereas its OUTCOME was "learned code". A shorter title that keeps every qualifier: *"Inherited and within-life learned decoders for a per-trial mentor code: the learned one barely pays, and overtakes in long lives only as the inherited code's value vanishes."* The current title is not misleading, so this is optional.
- **n2.** §5, P-3 row: "the gap keeps shrinking". After the crossover, H is negative at both L (−0.006 → −0.014), so the learned decoder's lead is widening. Keep the registered wording but add "(i.e. the learned decoder's lead widens)".
- **n3.** §5 table: "+0.006 [−0.000, +0.012]". Print the lower bound as −0.0002; "−0.000" looks like a typo. §4 "[−0.015, 0.000]" is the same case (upper bound +0.00004).
- **n4.** §4: "its key twin loses −0.009" is a double negative. Write "loses 0.009" or "changes by −0.009".
- **n5.** The provenance box's deviations bullet lists the b42 and b46 RESULTS files and then adds "(also `prereg/b49_RESULTS.md`)" as an afterthought. List all three together.
- **n6.** `reviews/redteam1_responses.md` is headed "draft 1 → draft 2", and its M2 entry quotes a title that has since changed again. Add a line recording the draft-3 changes (§5 filled, new title) so the trail is complete.
- **n7.** §8: the Rogers (1988) gloss "social learning is worth less when individual learning suffices" is loose. Rogers' result is that, at equilibrium, social learning does not raise mean fitness. The use in §4 ("cf.") is acceptable, but a more exact gloss would help.
- **n8.** In the §5 table, P-6 and P-3 have no "seeds > 0" entries (P-3: 10/30). This is cosmetic.

---

## Task 1: responses to review 1, checked against draft 3

| Item | Status | Note |
|---|---|---|
| M1 (61% → 60%, knife edge) | **Fixed** | Abstract: 60% (0.6006), 17/30 [X.b42.P1_margin]. §3: "by less than 0.001" with the DL − 0.60 CI. §7 repeats it. |
| M2 ("catches up") | **Fixed in the paper; not in `b46_RESULTS.md`** | Title, abstract and §4 give the decomposition (−0.112 vs +0.008, 93%, peak at L 80, P-3 split about half and half). `b46_RESULTS.md` still says "nearly closes the gap" and "learning-time limit" (m2). |
| M3 (mentor confound, MACC) | **Fixed for batch 46; partly for batch 49** | §2 restricted to batch 42 and "not a mathematical cap"; X.b46.mentor.*; the confound is in the abstract, §4 and §7. §5 asserts the confound without batch 49 MACC (m6). |
| M4 (key-twin cost) | **Fixed** | Abstract gives +0.145 and +0.019 beside the key contrasts. §3 and §7 say the cost differs (−0.053 vs −0.025), with |D| evidence. "Shared cost" is gone. |
| M5 (§6 table) | **Fixed, with leftovers** | Sender-knowledge row corrected; new rows; the supported statement is scoped (k 8 and 16). The "10–40× per quantity" wording and the "L of them in batch 46" row are inexact or stale (m8). |
| m1 (CIs for accuracy/reward claims) | Fixed | X.b46.R_eI_minus_eL.*, X.b46.DL_eL_minus_eI.*. One CI misrounded (m4). |
| m2 (late-life; DA; scale) | Fixed | "Late-life" in the abstract; DA column; timing and scale explanations with X.b46.dnorm.*. |
| m3 (target shaped by channel; P-5 by construction) | Fixed | §2 and the P-5 row. |
| m4 (267/266 window) | Fixed | Provenance box and `b42_RESULTS.md` note. |
| m5 (references) | **Mostly fixed** | All 14 suggested references were added and the years are in the text. The Cochran & Barrett entry is wrong: it is published in *Synthese* 2021 (m1). |
| m6 ("MACC bounds DL") | Fixed | "Natural reference, though not a mathematical cap". |
| m7 ("ceiling") | **Fixed in the paper; not in `b42_RESULTS.md`** | The cell table there still says "fF (ceiling)" (m2). |
| m8 (seeds and class confounded; n0 level) | Fixed | §4 first bullet. |
| m9 (batch 49 materials; README) | Fixed | Prereg, hash, mancheck spec, scorer and queue are shipped. README title and contents match. |
| m10 (freeze timing) | Fixed (disclosed) | "Hashes prove content, not timing." |
| n1–n7 | All fixed | n1 §2; n2 §3 (k 16 for I, L, B); n3 §7; n4 CI in §3; n5 own labels; n6 "about 0.75"; n7 "0.5 by construction". |

## Task 2: batch 49 and the prereg

- **Verdicts and split:** re-derived independently (see "What checks out"). Every verdict, the OUTCOME and the split table match, and the prereg was followed in every respect.
- **Is "overtakes" at the right strength?**
  - Overall, yes. The title says "by a small margin". The abstract says "on a knife edge" at 240 and gives the near-zero channel values (inherited +0.006 with a CI that includes 0; learned +0.020). §5 says the crossover is "not the learned decoder becoming large".
  - The remaining gaps:
    - A1: the L 240 margin is not stable across generations.
    - m3: the learned channel is also declining.
    - m7: "as pre-registered" could be read as "as predicted".
  - With those three edits, the strength is right.

## Task 3: title and abstract

- **Accurate and scoped:**
  - knife edges: batch 42 P-1 at 0.6006 and 17/30; batch 49 P-2 on a knife edge;
  - the decomposition (93%; −0.112; learned +0.02 to +0.03);
  - the mentor confound;
  - the paper 13 contrast, explicitly "a hypothesis, not a controlled result";
  - the development-run disclosure.
- **Still needed:**
  - abstract caveat on L 240 (A1);
  - "as pre-registered" (m7);
  - "10–40 times per relevant quantity" (m8);
  - two mismatched labels (m5).
- **Title:** accurate but long (n1). It is not misleading.

## Task 4: references

All 28 entries exist as cited (authors, year, venue, volume, pages), with one exception: **Cochran & Barrett**, which is *Synthese* 199, 4367–4391 (2021), not a manuscript (m1).

- **Verified by search in this pass:** Lipowski & Lipowska 2008 (IJMPC 19(3), 399–407), Fogarty, Creanza & Feldman 2019 (PLOS Comput Biol 15(4) e1006821), Lowe et al. 2019 (AAMAS, starting p. 693; 693–701), Hurford 1989 (Lingua 77, 187–222), Suzuki & Arita 2008 (ALife XI, 608–615).
- **Verified in review 1:** Barrett 2006 (MBS 06-09), Kamo et al. 2002 (269, 1765–1771), Huttegger et al. 2014 (PNAS 111 Suppl. 3, 10873–10880).
- **Consistent with standard bibliographic records:** Ackley & Littman 1991; Chaabouni et al. 2020 (ACL); Chater, Reali & Christiansen 2009 (PNAS 106(4), 1015–1020); Foerster et al. 2016; Hinton & Nowlan 1987; Kirby 2001; Kirby, Griffiths & Smith 2014; Lazaridou et al. 2017; Lewis 1969; MacLennan & Burghardt 1993; Mayley 1996; Oliphant & Batali 1997; Rendell et al. 2010; Rogers 1988; Skyrms 2010; Smith, Kirby & Brighton 2003; Stephens 1991.
- **Cross-check:** every in-text citation has an entry, and every entry is cited.

## Task 5: labels and numbers

- `reproduce_numbers.py` was rerun in a copy and reproduces `numbers.txt` exactly; only the hash match modes differ.
- All 64 bracketed labels resolve.
- Every quoted number matches its source and rounds correctly, except the §4 L 160 DL CI upper bound (+0.065 → +0.064; m4).
- Label mismatches and unlabelled numbers are listed in m5. There are no orphan or dangling labels.

## Task 6: consistency

- **Paper and README:** title, abstract, §1–§9 and README agree. The README title is identical to the paper's, and the README contents match the repository.
- **Leftover wording:** no "held", "pending", "catches up", "ceiling" or "shared cost" wording remains in `paper.md` or `README.md`.
- **RESULTS notes:**
  - `b49_RESULTS.md` agrees with §5.
  - `b46_RESULTS.md` (title and Reading 2) and `b42_RESULTS.md` (fF "ceiling"; Reading 3's stronger paper 13 claim; "40%" attached to 0.614) carry draft-1 framing (m2).
- **Smaller inconsistencies:** §6's "L of them in batch 46" (m8); the responses file is headed draft 2 (n6).

---

## Verdict

**One item is material: A1. Draft 3 is not quite ready to snapshot, but it is close.**

- **What holds up:**
  - No registered verdict changes, and the batch 49 OUTCOME "learned overtakes" re-derives exactly from the logs.
  - The shipped code is the code that ran.
  - The prereg was followed.
  - The decomposition, mentor-confound and paper 13 hypothesis framing are now honest.
  - Review 1's majors are fixed in the paper.
- **A1 (material):** the abstract and §5 present "first seen at L 240" as a finding. The shipped logs show that the L 240 margin was shrinking across the scored window, because the inherited decoder was still evolving. Its CI includes 0 for windows starting at generation 300 or later. This needs one X-labelled caveat in §5 and the abstract, and a sharper 400-generation limitation in §7.
- **Should be fixed in the same pass, but none is blocking on its own:**
  - m1: Cochran & Barrett reference;
  - m2: post hoc notes on `b46_RESULTS.md` and `b42_RESULTS.md`;
  - m3: "roughly constant";
  - m4: CI rounding;
  - m5: labels;
  - m6: batch 49 MACC;
  - m7: "as pre-registered";
  - m8: bits wording;
  - m9: verifiability of the "written before scoring" claim.
- **No re-run or third review is needed.** After the A1 edit and the minor fixes, which are all text, a new analysis label or two, and RESULTS notes, draft 3 can be snapshotted for publication. The authors can check those edits themselves against `numbers.txt`.

---

Sources checked:
- [Cochran & Barrett 2021, Synthese (Springer)](https://link.springer.com/article/10.1007/s11229-020-02982-9)
- [Cochran & Barrett, PhilPeople listing](https://philpeople.org/profiles/jeffrey-barrett/publications?app=..&order=added)
- [Lipowski & Lipowska 2008, IDEAS/RePEc](https://ideas.repec.org/a/wsi/ijmpcx/v19y2008i03ns0129183108012248.html)
- [Lipowski & Lipowska, arXiv:0710.0009](https://arxiv.org/abs/0710.0009v2)
- [Fogarty, Creanza & Feldman 2019, PDF](https://pure.mpg.de/pubman/item/item_3060677_5/component/file_3060684/Fogarty_Life_PLoSCompBiol_2019.pdf)
- [Lowe et al. 2019, AAMAS proceedings p693](https://ifaamas.csc.liv.ac.uk/Proceedings/aamas2019/pdfs/p693.pdf)
- [Hurford 1989, BibSonomy](https://bibsonomy.org/bibtex/15304d676f1b0e3c564aed6022b9e155c)
- [Hurford 1989, Scilit](https://scilit.com/publications/5e0e5d2ecb99da5f642d5538e760e90d)
- [Suzuki & Arita 2008, researchr](https://researchr.org/publication/SuzukiA08)
- [Suzuki & Arita 2008, Academia.edu](https://www.academia.edu/164706317/How_Learning_Can_Guide_Evolution_of_Communication)
