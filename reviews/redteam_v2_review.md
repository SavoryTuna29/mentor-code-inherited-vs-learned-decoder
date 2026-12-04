# Red-team review: paper 15, version 2 (batch 50 channel factorial)

Scope: only the version 2 changes (version line, provenance row, abstract closing paragraph, §1 Q4, end of §6, §6.1,
§7 new bullet, §9, README, `prereg/b50_*`, `repro/e1m_ratchet.py` (diffed against e1h), `repro/b50_score.py`, the I.*
entries of `reproduce_numbers.py`). No simulator was run. I worked on a scratch copy of `repro/` and `prereg/`.
`./repo` was not modified.

Reviewer helper scripts (in this directory): `indep_b50.py` re-derives batch 50 without importing the scorer, and
`b50_blocks.py` gives blockwise DS and eI − n0 (post hoc, reviewer only).

## What I checked and what holds

- **Gates.**
  - Every registered b50 hash matches. The prereg `.md` and `b50_score.py` match only in LF form, which is
    consistent with the README's line-ending note.
  - The runner log shows 39/39 jobs at aa0e57e8, the first starting at 03:28:03, after the 03:27:53 freeze.
  - Every config has `code_crc32` = crc32(e1m_ratchet.py as shipped) and the right FREQ/CONTENT for its cell.
  - Strict mancheck re-run: PASSED, 12 pairs, 0 byte-identical. These are exactly the prereg's pairs.
- **Independent re-derivation** (gens 266–399, paired bootstrap B 10000, seed 12345). It reproduces every value:
  - V-F and V-K pass in all four cells (V-K CIs are inside [0.49, 0.51]).
  - CODE holds at TO only. TR fails solely on DS mean ≥ 0.60 (0.5942).
  - P-1 HIT; P-2, P-3 and P-4 miss; P-5 +0.1148 [+0.1040, +0.1257] HIT; P-6 +0.0254 [+0.0070, +0.0421] HIT.
  - The interaction is +0.1577 [+0.1378, +0.1778].
  - OUTCOME = "task-relevant content needed". My `b50_score.json` is byte-identical to the shipped one.
- **The prereg's rules were followed.** The OUTCOME rule and the pre-registered reading are applied as written. The
  extra "at the right strength" text is labelled as not registered.
- **e1m against e1h.** Each cell does what the prereg says:
  - The trial + offers path is textually unchanged. `frng2` is a separate stream, so the shared corner can match e1h.
  - Rule content: a fresh sign frame over 16 features (seed + 6262), u = s ⊙ (D·bits), score x·u/√F.
  - Birth timing: `send` is true only at t = 0. With rule content `u_hold` is kept for life; with offer content the
    score is zero after t = 0.
  - Fixed codes: rule bits are sign(z_j) for j < 8, D_jj = LEVEL[0][0]. Offers are as e1h.
  - The DS readout excludes tied (unscored) trials and is pooled over agents.
  - fF in TR and BR is byte-identical in R per seed. That is expected: bits_j·s_j = sign(ŵ_j), so the fixed rule code
    does not depend on the frame.
- **Labels.**
  - Every I.* label cited in the paper and RESULTS resolves in a fresh `numbers.json`, including the wildcards
    (`I.tests.TR.*`, `I.tests.BR.*`, `I.verdicts.*`).
  - A fresh `numbers.txt` differs from the shipped one only in 6 `C.sha.*.match` mode strings ("raw" against "lf").
    That is a line-ending artefact of my checkout; no value differs.
  - All v1 numbers (F/G/H/X/Y) are unchanged.
- **The title is still accurate for v2.** Batch 50 does not change the per-trial decoder results it names.

---

## MAJOR

### M1. The headline "repetition alone is not enough; task-relevant content is needed" is stated more strongly than the data allow
**Where:**
- the abstract, closing paragraph, 3rd bullet;
- §6.1, the "Pre-registered OUTCOME" paragraph and the first "At the right strength" bullet;
- the RESULTS title and Reading 1.

**Problem.** The pre-registered OUTCOME label is correctly applied. But the substantive reading rests on TR missing the
bar, and that miss is fragile for three reasons. Only the second appears in §6.1, and none appears in the abstract.

1. **The margin is a knife edge.** DS(eI, TR) = 0.594, CI [0.585, 0.603]. Only 11 of 30 seeds are at or above 0.60.
   Version 1's abstract flags eL's 0.6006 (a pass by 0.0006) as "on a knife edge". The same courtesy is missing for a
   miss by 0.006 that decides the OUTCOME.
2. **DS was still rising when the window closed.** Blockwise DS(eI, TR) (`b50_blocks.py`):
   - 0.588 at gens 266–299;
   - 0.594 at gens 300–349;
   - 0.599 [0.590, 0.608] at gens 350–399;
   - the cross-seed mean at generation 399 is about 0.601.

   TO (0.611 → 0.618) and BR (0.576 → 0.583) are also still rising. §7 already admits that the inherited decoder is
   not equilibrated in other batches. Here that bears directly on which OUTCOME comes out: a somewhat longer run could
   plausibly have produced "repetition suffices".
3. **The 0.60 DS bar is not equally demanding across content.** The hand-built rule code reaches only DS 0.636 in TR
   and BR (`I.cells.fF_TR.DS`), against 0.741 for offers. Measured against its own cell's fixed reference, TR's evolved
   code covers 69% of the gap from 0.5 to fF, and TO's covers 48%. So "not enough signal" is not supported as the
   mechanism. On accuracy, the rule code is relatively closer to its reference than the offer code is.

The robust negative in TR is about payoff, not accuracy: eI − n0 = +0.004 [−0.014, +0.022], still ≈ 0 in the last
block (+0.007). Payoff over no mentor is not the pre-registered CODE criterion.

**Fix (text only).**
- Keep the OUTCOME label.
- In the abstract, add that it was reached by a 0.006 DS margin, on an accuracy still rising at generation 399.
- Replace "So repetition alone is not enough; task-relevant content is needed" with something like: "Within 400
  generations, repeated world (rule) content did not produce a code that clears the bar (a near miss: DS 0.594) or
  pays over no mentor."
- In §6.1, add the fF DS ceiling by content and the rising DS.
- Extend the §7 non-equilibration bullet to batch 50 (TR, TO and BR DS still rising).
- If you quote the block numbers, give them a new post hoc label prefix (for example Z), as was done with X and Y.

### M2. The comparison with paper 13 (BR DS 0.580 "far above" paper 13's 0.52; "the format plausibly matters") is not supported
**Where:** §6.1, the second "At the right strength" bullet and its sub-bullets; RESULTS Reading 2, second bullet.

**Problem.**
- **The readouts differ.** The paper's own §6 table (row "Accuracy readout") says paper 13 measures sign accuracy over
  16 rule features. Here DS is sign accuracy of scores over 8 offers. The two scale very differently: the fixed rule
  code that sends 8 of the 16 feature signs perfectly scores only 0.636 on DS. "Far above" compares numbers on
  different scales.
- **The 0.52 is unsourced.** No batch, k or arm is given and no label is attached. This breaks the provenance promise
  that every number is printed by `reproduce_numbers.py`.
- **Format is singled out from several candidates.** BR differs from paper 13 in at least five ways, and the format is
  only one of them. The others are:
  - the trust gene;
  - the item memos (limit 3);
  - bits per quantity (8 bits for 16 features, against 8 bits for 80 inputs);
  - decoder and encoder size (16 × k against 80 × k).

  The hedge "this is a hypothesis" is right, but naming the format alone is selective.

**Fix.**
- Remove "far above paper 13's birth message (0.52)", or replace it with: "Paper 13's accuracy readout (sign accuracy
  over 16 rule features) differs from DS, so the two are not directly comparable."
- Rewrite the hypothesis as: "BR differs from paper 13 in output format, trust gene, item memos, bits per quantity and
  decoder size; any of these could explain why a birth-rule code carries signal here."
- If a format hypothesis is kept, base it on within-batch evidence (see m2c), not on the cross-paper DS.

### M3. The design property's consequence for the frequency factor (P-5, a primary prediction) is not stated in the paper
**Where:**
- §6.1, the "design property" bullet;
- the P-5 row of the verdict table;
- the interaction bullet;
- the abstract's "repetition" wording.

**Problem.**
- **A sentence was dropped.** The prereg says: "The frequency factor under rule content tests repetition as a selection
  signal, not extra information." §6.1 leaves this out.
- **The receiver has no memory across messages.** In TR, `u_hold` is overwritten at every trial, so each trial's score
  uses only that trial's message. Repetition therefore only spreads decoding errors over independently framed trials.
  The receiver never accumulates or integrates the messages. "Repetition" should be read in that narrow sense, which
  matters for M1's wording.
- **P-5's HIT is mostly built in by construction.**
  - The offer half, A(TO) − A(BO) = +0.194 [+0.178, +0.211], is close to inevitable, because BO scores one trial
    (the paper notes this only in the BO bullet).
  - The informative half, A(TR) − A(BR), is only +0.036 [+0.023, +0.048]. Part of that is a difference in key
    structure: eIc(TR) − eIc(BR) = +0.028 [+0.020, +0.036]. A constant key in BR holds one random-signed rule for the
    whole life, while in TR it is redrawn at every trial.
  - None of this is reported, so the reader cannot see that the primary HIT says little about frequency as such.

**Fix.**
- Add the prereg sentence and the no-memory point to the design-property bullet.
- Below the verdict table, add: "P-5's HIT is carried mainly by offer content, where it holds by construction; under
  rule content the frequency effect on A is +0.036 [CI], partly reflecting how the constant key behaves at birth versus
  per trial."
- Label the new numbers as post hoc.

---

## MINOR

### m1. A v1 statement in §6 is now contradicted by the next line
**Where:** §6, line 335.

**Problem.** "Which of the differences is responsible is untested" is followed by "Version 2 runs exactly those two
cells (§6.1)". Also, v2 runs four cells, and its "rule" content omits paper 13's item memos.

**Fix.** "…was untested in version 1. Version 2 (§6.1) varies frequency and content with the output format fixed; the
other differences remain untested."

### m2. Confounds beyond the prereg's list of differences not varied
**a. Encoder size.** The encoder is k × 16 against k × 8, not only the decoder (limit 6 names only the decoder).
Founders draw E from N(0, 1) in both cases.

**b. No receiver memory** (see M3).

**c. The decoder's magnitude is not under selection, and its cost depends on content.**
- In every eI and eIc arm, mean |D| follows neutral drift: 0.245–0.263 at g266 and 0.298–0.325 at g399. A random walk
  with SD 0.02 predicts 0.26 and 0.32. That includes the key twins, where any D only does harm.
- A drift-sized decoder costs more with rule content. The key costs −0.060 (TO), −0.091 (TR) and −0.119 (BR) against
  no mentor.
- So "does not pay" (TR ≈ 0, BR −0.060) may come from scoring at full weight a score whose magnitude is never
  selected. That is a property of the fixed output format (no trust gene, never down-weighted).

**Fix.** Add (a) to "What this does not test", and (b) and (c) as observations. Point (c) is better evidence for a
format effect than the paper 13 DS comparison.

### m3. The prereg's "always reported" items are incomplete in §6.1
**Problem.** The prereg says the paper always reports eIc − n0 per cell and DS per arm. §6.1 reports neither eIc − n0
nor DS for fF and eIc. The labels exist: `I.reported.eIc-n0 *` and `I.cells.*.DS`. fF DS in particular is needed for
M1.

**Fix.** Add the RESULTS "Cells" table, or the two columns.

### m4. Contrasts on A carry key costs that differ by cell
**Problem.** The keys' own costs differ by cell (−0.0005 to −0.119 against n0). The interaction is +0.158 on A, but
only +0.071 [+0.052, +0.089] on eI − n0. "Frequency matters far more for offer content" survives, but the magnitude on
A is inflated.

**Fix.** Give the eI − n0 version alongside, as v1 already does for its key contrasts (§7 bullet 5).

### m5. The §7 bullet is thinner than §6.1's list
**Problem.** The new bullet names output format, trust gene, frame type and bits per quantity. It leaves out:
- item memos;
- decoder and encoder size;
- the fixed sender knowledge, which makes rule repetition informationally redundant;
- learned decoders outside TO.

It also sits after a blank line, so it renders as a separate loose list.

**Fix.** Reference the §6.1 list and join it to the list above.

### m6. DS and DL are different readouts
**Problem.** DS averages over all scored trials, while batch 42's DL uses trials 31–40. "P-1 replicates batch 42" is
therefore tested with a different accuracy readout.

**Fix.** Add one clause in §6.1's decision-rule bullet.

---

## NITS

- **n1. Rounding error.** The lower CI bound of DS(eI, TR) is 0.58546, which rounds to 0.585, not 0.586. This affects
  §6.1's table (line 368) and the RESULTS table.
- **n2. Ambiguous wording.** In the abstract, "+0.095 per trial and +0.059 at birth" can be misread, because R is
  itself a mean reward per trial. Write "in the per-trial cell … in the birth cell".
- **n3. Stale "one channel".** The provenance box (line 34) and §7 (line 411) still say "one channel"; v2 now has
  channel variants. Also, the provenance box's Deviations bullet could add "batch 50: none (`prereg/b50_RESULTS.md`)".
- **n4. Wording in the BO bullet.** "A birth message about the offers helps only trial 0." The message scores only
  trial 0, but its reward effect can spread through the child's learning: fF's R5 in BO is 0.433 against n0's 0.285.
  Say "scores only trial 0".
- **n5. Promised files.**
  - The version line promises `reviews/redteam_v2_*`; make sure they are added.
  - The README lists `paper.pdf`, which is not shipped (only `paper.md` and `build/md2html.py`). This is a v1 carry-over.
- **n6. Frozen prereg wording.** The prereg's "13 cells × 3 = 39" means 13 arm-cells. The prereg is frozen, so leave it,
  but RESULTS could say "13 arm-cells".

---

## Verdict

**Material: yes, but only in the text. No data, scoring or procedural problem was found.**
- The batch was run and scored exactly as registered, and every number and the OUTCOME re-derive independently.
- e1m implements the cells as described.
- All I.* labels resolve, and the v1 numbers are unchanged.

**Version 2 is not ready to snapshot as is.** Fix these first:
- **M1:** the strength of "task-relevant content needed" and "repetition alone is not enough". The decisive TR miss is
  0.006 on an accuracy still rising at generation 399, against a DS bar that is easier to reach with offer content.
- **M2:** the paper 13 DS comparison uses non-comparable readouts and an unsourced number, and it singles out format
  as the explanation.
- **M3:** what P-5 and "repetition" mean under the disclosed design property.

All three are text edits, with at most a few new post hoc labels. No new runs are needed. Once they and m1 (§6's
"untested") are done, version 2 is ready to snapshot. The other minors and nits are recommended, not blocking.
