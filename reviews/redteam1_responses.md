# Responses to red-team review 1 (draft 1 → draft 2)

No registered verdict changed. Post hoc numbers added in response carry the prefix X (`repro/analysis/p15_rt1.py`).

## Major
- **M1 (61% misquote; knife edge): fixed.**
  - The abstract now says 60% (0.6006), and gives 17 of 30 seeds at or above 0.60 [X.b42.P1_margin].
  - §3 says the HIT is "by less than 0.001", gives the DL − 0.60 CI, and says batch 46's replication carries most of
    the weight.
- **M2 ("catches up" is mostly the inherited code falling): fixed.**
  - The title now reads "…the gap between them closes as lives lengthen mostly because the inherited code's value
    falls".
  - The abstract and §4 give the decomposition [X.b46.decomp.*]: −0.112 against +0.008. They note the learned
    decoder's value over no mentor peaks at L 80, and that P-3's gain is about half key-twin loss.
  - The learning-time reading is restricted to accuracy, and §5's framing anticipates the crossover in those terms.
- **M3 (mentor-quality confound; MACC statement): fixed.**
  - The §2 MACC statement is restricted to batch 42 and called "the natural reference, not a cap".
  - MACC and best-offer accuracy by L are reported [X.b46.mentor.*], and the confound is named in §4, §7 and the
    abstract.
- **M4 (key-twin cost): fixed.**
  - The abstract gives the no-mentor contrasts beside the key contrasts (eI +0.145; eL +0.019).
  - §3 and §7 say the key cost differs by decoder (−0.053 vs −0.025), with the |D| evidence [X.b42.dnorm.*]. The
    "shared cost" wording is gone.
- **M5 (§6 table): fixed.**
  - The "sender's knowledge" row is corrected: the same knowledge, queried once vs per trial.
  - New rows: bits per encoded quantity (about 10× per quantity, about 40× per life), generalisation demand, how the
    output enters decisions, the frame's consequence, and host class.
  - k = 8 and 400 generations are stated, and the paper 13 cells were checked against paper 13's simulators.
  - The supported statement now says bandwidth alone could explain the difference.

## Minor
- **m1:** paired, labelled contrasts for eI − eL (R) and DL eL − eI per L are added [X.b46.R_eI_minus_eL.*,
  X.b46.DL_eL_minus_eI.*].
- **m2:**
  - "Late in life" is stated, and DA is reported [X.b46.DA_eL_minus_eI.*].
  - The score-scale explanation is added beside timing, with |D| by L [X.b46.dnorm.*].
- **m3:** §2 says the learning target is shaped by mentor-guided choices. P-5 is marked as guaranteed by
  construction.
- **m4:** a note in `b42_RESULTS.md` and in the provenance box records the 267/266 window mismatch.
- **m5:**
  - Cochran & Barrett is credited, with an entry.
  - Years are added in the text.
  - Added: Lewis 1969, Hurford 1989, Oliphant & Batali 1997, MacLennan & Burghardt 1993, Kirby 2001, Smith, Kirby &
    Brighton 2003, Kirby, Griffiths & Smith 2014, Foerster et al. 2016, Lazaridou et al. 2017, Ackley & Littman 1991,
    Lipowski & Lipowska 2008, Rogers 1988, Rendell et al. 2010 and Fogarty et al. 2019.
- **m6:** "natural reference, not a mathematical cap".
- **m7:** fF is called "the fixed reference", not a ceiling.
- **m8:** §4 says seeds and class change together, and notes the n0 level difference.
- **m9:**
  - The batch 49 prereg, hash file, mancheck spec, scorer and queue are shipped now, before any batch 49 result.
  - The README is aligned with the contents, and the title matches.
- **m10:** noted in the provenance box (hashes prove content, not timing).

## Nits
- **n1:** §2 says the life loop is re-implemented and follows e1b's order for n0.
- **n2:** k = 16 CODE holds for all three decoders, as stated.
- **n3:** k = 4 is "just under the bar for all three".
- **n4:** the CI for +0.044 is in §3.
- **n5:** the eI − eL column now has its own labels.
- **n6:** "about 0.75" is used throughout.
- **n7:** n0's DL is marked "0.5 by construction".

## Draft 3 (after batch 49)
- §5 was filled with batch 49, and the title and abstract were updated (the crossover as a small margin, with both channels near no-mentor value). The title quoted under M2 above has since changed again, after red-team review 2 (n1).
