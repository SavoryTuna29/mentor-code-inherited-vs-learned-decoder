# Responses to red-team review 2 (draft 3 → draft 4)

No registered verdict changed. Post hoc numbers added in response carry the prefix Y (`repro/analysis/p15_rt2.py`).

- **A1 (the L 240 crossover depends on the window and shrinks): fixed.**
  - §5 now says the L 240 crossover is a knife edge that may not persist. It gives the block means (+0.012 → +0.004)
    [Y.blocks.L240.*], the still-rising eI − n0 (+0.005 per 100 generations) [Y.slope_eI_n0.L240], and the windows
    from 300 on where the CI includes 0 [Y.window.L240.*].
  - It also says the L 320 crossover is stable [Y.blocks.L320.*].
  - The abstract says "+0.014 at 320, stable across generations; at 240 … on a knife edge and shrinking across
    generations".
  - §7 says the inherited decoder had not equilibrated at L 40, 80 and 240, which biases eI − eL toward the learned
    arm.
- **m1:** Cochran & Barrett (2021), *Synthese* 199, 4367–4391, cited in the text with its year.
- **m2:** dated notes at the top of `b46_RESULTS.md` and, extended, in `b42_RESULTS.md`: "ceiling", the Reading 3
  wording, and 46% vs 40%. The original text is kept.
- **m3:** "roughly constant" is replaced. The learned decoder's value also declines, more slowly: from L 240 to L 320,
  eI − n0 changes by −0.013 and eL − n0 by −0.005 [Y.delta_L240_to_L320.*].
- **m4:** the CI upper bound is corrected to +0.064.
- **m5:**
  - The abstract's labels are corrected: +0.133 / +0.012 → X.b46.R_eI_minus_eL.*; the +0.02–0.03 levels → G.reported.eL-n0.
  - Labels are added for 0.61–0.70, 0.839/0.895, 1.084/1.210, the positive control, and the split.
  - 93% is shown as 0.112 of 0.120.
- **m6:** batch 49 MACC is given (0.824 and 0.834) [Y.mentor.*]. The positive control is within about 0.01 of it.
- **m7:** the abstract says "by the pre-registered criterion (reward CI lower bound > 0; priors 0.35 and 0.20)".
- **m8:** "about 10 times more bits per encoded quantity per message, and 40 to 320 times more bits per life", in the
  abstract and §6. The table row now says "batches 46 and 49".
- **m9:** softened. The terms were added after review 1, before batch 49 was scored ("not externally verifiable").
  The prereg's stronger reading is quoted.
- **n1:** the title is shortened, keeping every qualifier: "Inherited and learned decoders for a per-trial mentor
  code: the inherited code pays, the learned one barely does, and it overtakes in long lives only as the inherited
  code's value vanishes".
- **n2:** P-3's row notes that the learned decoder's lead widens.
- **n3:** "−0.0002" and "+0.00004" are printed instead of ∓0.000.
- **n4:** "loses 0.009".
- **n5:** the provenance box lists all three RESULTS files together.
- **n6:** `redteam1_responses.md` records the draft 3 changes.
- **n7:** the Rogers gloss is corrected: at equilibrium, social learning does not raise mean fitness.
- **n8:** P-3's seed count is added (10/30).
