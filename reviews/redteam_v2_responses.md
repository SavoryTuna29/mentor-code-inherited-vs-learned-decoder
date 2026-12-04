# Responses to the version 2 red-team pass (changed sections)

No number changed. Post hoc numbers added in response carry the prefix J (`repro/analysis/p15_v2.py`).

- **M1 (the strength of "task-relevant content needed"): fixed.**
  - The label is kept (prereg rule).
  - The abstract now says the outcome turned on a near miss (DS 0.594, still rising), and replaces "repetition
    alone is not enough" with "within 400 generations, repeated world content did not produce a code that clears
    the bar (a near miss) or that pays over no mentor".
  - §6.1 adds:
    - the knife edge (11/30 seeds) and the rising DS [J.ds_blocks.*];
    - the content-dependent difficulty of the bar (fixed rule code DS 0.636 vs 0.741; gap shares 69% vs 48%
      [J.ds_gap_share.*]);
    - that the robust negative is payoff.
  - §7 extends the non-equilibration point to batch 50.
- **M2 (paper 13 DS comparison): fixed.**
  - "Far above paper 13's 0.52" is removed. §6.1 says the readouts are not comparable.
  - The format-only hypothesis is replaced by the list of five differences.
  - A within-batch observation about format replaces it (m2c below).
- **M3 (design property and P-5): fixed.**
  - The prereg's sentence and the no-memory point are in §6.1.
  - Below the verdict table: P-5's HIT is carried by offer content (by construction); under rule content the
    frequency effect is +0.036, partly a key effect (+0.028) [J.freq_halves.*, J.key_TR_minus_BR]. So the primary
    HIT says little about frequency as such.
- **m1:** §6 now says the question "was untested in version 1". Version 2 varies frequency and content with the
  format fixed, the rule content omits item memos, and the rest remain untested.
- **m2:**
  - a: encoder size is added to the list.
  - b: no memory is added.
  - c: the undirected decoder magnitude (|D| 0.27–0.29 in every arm [J.dnorm.*]) and the content-dependent key cost
    are given as a post hoc reason for the payoff gap.
- **m3:** eIc − n0 per cell and fF DS are now quoted.
- **m4:** the interaction on eI − n0 (+0.071) is given beside the A version.
- **m5:** the §7 bullet now references the full §6.1 list and is joined to the list.
- **m6:** the DS vs DL difference is stated in the decision-rule bullet.
- **n1:** the TR CI lower bound is 0.585.
- **n2:** "in the per-trial cell … in the birth cell".
- **n3:** "one main channel (with the version 2 variants)".
- **n4:** BO "scores only trial 0", with the spillover through learning noted.
- **n5:** this review and these responses are now shipped. paper.pdf ships in the snapshot.
- **n6:** "13 arm-cells" is noted in the b50 RESULTS note; the prereg is left frozen.
