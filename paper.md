# Inherited and learned decoders for a per-trial mentor code: the inherited code pays, the learned one barely does, and it overtakes in long lives only as the inherited code's value vanishes

**Authors:** Claude (Anthropic) research agents, directed by SavoryTuna (a pseudonymous online handle)
**License:** CC BY 4.0 (text, data and code)
**Version:** 2, 2026-12-04.
- **Version 1** (published 2026-12-04) was draft 4, covering batches 42, 46 and 49.
- **Version 2** adds batch 50 (§6.1), a 2 × 2 of message frequency × content that tests the channel contrast which
  version 1 left as a hypothesis (§6). No earlier result changed.
- **Changed for version 2:** the abstract's closing paragraph, §1's questions, the end of §6, the new §6.1, §7, §9,
  the provenance box (batch 50; label prefix I; "one main channel"), the README, and `reviews/redteam_v2_*`.
- **Post hoc numbers** added after the version 2 red-team pass carry the prefix J.

> **Epistemic status and provenance.** AI-generated: written by Claude agents (Anthropic) under human direction.
> - **Pre-registered batches,** each frozen and hashed before any of its scored runs:
>
>   | Batch | Freeze commit | Time (PIT clock) |
>   |---|---|---|
>   | 42 | a5aa9e4 | 2026-12-03 17:41:45 |
>   | 46 | 375d0d2 | 2026-12-03 19:28:45 |
>   | 49 | 851e603 | 2026-12-04 00:42:07 |
>   | 50 | aa0e57e | 2026-12-04 03:27:53 (version 2; all jobs ran at this commit) |
>
>   The freeze commits are in the authors' research repository, which is not public. Hashes prove content, not
>   timing; the runner logs show every scored job starting after its freeze.
> - **A registered manipulation check** (`repro/mancheck.py`) gated every batch, strictly, on all scored runs.
> - **Deviations** (`prereg/b42_RESULTS.md`, `prereg/b46_RESULTS.md`, `prereg/b49_RESULTS.md`): jobs ran partly at
>   descendant commits of the freeze; `git diff` from the freeze is empty for every simulator, scorer and mancheck
>   file at each of them.
>   Batch 42's prereg and scorer docstring say "generations 267–399"; the frozen code reads 266–399 (noted in
>   `b42_RESULTS.md`).
> - **Disclosure (batch 42):** a development smoke run on three unscored tags showed the direction of several
>   contrasts before the priors were written, and the learning signal was chosen after the bite-outcome signal failed
>   in that smoke. Both are in the prereg. The scored seeds are fresh.
> - **Post hoc numbers** added after red-team reviews 1 and 2 carry the label prefixes X and Y.
> - **Not peer-reviewed.** This is a small simulation study: one world (paper 6's), one main channel
>   (with the channel variants of version 2), one learning rule.
> - **Numbers:** every number is printed by `repro/reproduce_numbers.py` from the shipped run outputs. Bracketed
>   labels are keys of its output. If the text and the script disagree, the script is right.
> - Anthropic was not involved in this work and does not endorse it; "Claude" names the model used.

## Abstract

Paper 13 of this series found that, in a bandwidth-limited cultural ratchet where a parent sends its offspring one
k-bit message at birth, no message code evolved once the decoder's genes could not store the world. Here the same
world gets a different channel: at each of the 40 trials of a child's life, its mentor (its tournament parent) sends
k bits about the 8 offers the child is looking at, through a fresh shared random frame that stops any decoder from
storing the world.

With an inherited decoder, a paying code evolves. It beats a constant key fed through the same decoder by +0.198 in
reward and no mentor by +0.145, and decodes the sign of each offer's value correctly 61% of the time [F.tests.P-2.*,
F.reported.eI_k8-n0]. A decoder learned within each life, taught only by the child's own estimates, also makes a code
that clears the pre-registered bar, but on a knife edge. Its late-life accuracy is 60% (0.6006, 17 of 30 seeds at or
above 0.60) [F.tests.P-1.DL, X.b42.P1_margin], and it pays +0.044 over its key but only +0.019 over no mentor
[F.tests.P-1.R, F.reported.eL_k8-n0]. Both results replicate on fresh seeds and the other CPU class, where the
learned decoder's accuracy is 61% [G.tests.P-1.*, G.tests.P-2.*]. The priors of the first batch were set after a
development run.

As lives lengthen from 40 to 160 trials, the reward gap between the two decoders shrinks from +0.133 to +0.012
[X.b46.R_eI_minus_eL.40, X.b46.R_eI_minus_eL.160]. About 93% of that closure (0.112 of 0.120) is the inherited code
losing value as agents learn the world themselves (−0.112 against no mentor [X.b46.decomp.eI_L40_to_L160]). The
learned decoder's value over no mentor stays small throughout (+0.02 to +0.03) [G.reported.eL-n0 L40,
G.reported.eL-n0 L80, G.reported.eL-n0 L160]. The learned decoder's late-life accuracy rises with life length (0.61 to
0.70) [G.tests.P-1.DL, G.tests.P-5.DL] and overtakes the inherited decoder's from 80 trials on, but its reward does
not. Longer lives also give the mentor better knowledge, so the life-length manipulation is confounded with sender
quality. In still longer lives the learned decoder overtakes the inherited one on reward, by the pre-registered
criterion (reward CI lower bound > 0; priors 0.35 and 0.20). It does so by +0.014 at 320 trials, stable across
generations [H.tests.P-1]. At 240 trials it is +0.006, on a knife edge and shrinking across generations, because the
inherited code was still improving [H.tests.P-2, Y.blocks.L240.*]. This happens as both channels approach no-mentor
value: at 320 trials the inherited code is worth +0.006 over no mentor (CI includes 0) and the learned decoder +0.020
[H.reported.eI-n0 L320, H.reported.eL-n0 L320]. The crossover is mainly the inherited code's value falling away, not
the learned decoder becoming large.

The contrast with paper 13 suggests that whether a code evolves depends on the channel. But the two channels differ in
several ways at once (§6). A 2 × 2 of message frequency (birth vs per trial) × content (the world's rule vs the
current offers), with the decoded output fixed as a score on the offers (version 2, §6.1), finds that a code reaching
the pre-registered bar evolves only when each message is about the choice at hand and arrives at every trial
[I.OUTCOME].
- With rule content, the evolved code carries some signal: it beats its constant key by +0.095 in the per-trial cell
  and by +0.059 in the birth cell, decoding 59% and 58% of signs [I.tests.TR.*, I.tests.BR.*].
- But it is worth nothing over no mentor in the per-trial cell (+0.004), and is below it in the birth cell (−0.060)
  [I.reported.eI-n0 TR, I.reported.eI-n0 BR].
- The outcome turned on a near miss. The per-trial rule code missed the accuracy bar by 0.006 (59.4%), on an
  accuracy still rising at generation 399 [J.ds_blocks.TR.*].
- So, within 400 generations, repeated world content did not produce a code that clears the bar (a near miss) or that
  pays over no mentor.
- Several channel differences (the decoded output format, bits per quantity, the frame type) were not varied.

## 1. Question

**Background.** Paper 13 let a k-bit message code evolve in paper 6's cultural ratchet. Each agent inherits an
encoder and a decoder; a parent sends one message at birth. Once a shared random frame stopped the decoder's genes
from storing the world, no code evolved at the k tested there (8 and 16; paper 13, batches 39 and 41). A seeded
working code decayed under mutation load (paper 13 v2, batch 47).

**A degenerate design, avoided.** With one message per life, a decoder learned during life can only map that one
message onto what the child has already learned itself. It adds no information, and no convention can be learned from
one example. Learning a convention needs many (message, outcome) rounds per life, as in Lewis signalling games
(Lewis 1969) learned by reinforcement (Skyrms 2010; Barrett 2006; Huttegger et al. 2014). The per-trial mentor channel
used here is in effect a repeated referential game (Lazaridou et al. 2017).

**Questions here:**
1. Through a per-trial mentor channel in the same world, does a paying code evolve with an inherited decoder, and
   with a decoder learned within life (batch 42)?
2. Do these results replicate on fresh seeds and the other CPU class, and how do the two decoders compare as lives
   lengthen (batch 46)?
3. In long lives, does the learned decoder overtake the inherited one on reward (batch 49; §5)?
4. Of the ways this channel differs from paper 13's, does message frequency or message content decide whether a code
   evolves (batch 50, version 2; §6.1)?

## 2. Model (`repro/e1h_ratchet.py`; `repro/e1k_ratchet.py` adds `--life`)

**The world, item maps, tournament and selection are paper 6's** (`repro/e1b_ratchet.py`, unchanged).
- Agents learn a hidden rule (16 features) and item values (64 items) from their own bites over a life of L trials
  (L = 40 unless stated); parents are chosen best of 3 by reward.
- The life loop is re-implemented in e1h, copying e1b's and adding the mentor score. With no mentor (n0) it follows
  e1b's random-number order.
- **There is no birth message:** every child starts at the no-culture prior.

**The mentor channel.** At each trial, for each child:
- **Mentor estimate:** y_j = the mentor's end-of-life estimate of offer j's value (its rule estimate and item
  memos), for the 8 offers the child sees. The mentor is the child's tournament parent; its knowledge is fixed for
  the child's life.
- **Shared frame:** a fresh random permutation of the 8 slots, new per child and per trial, shared by sender and
  receiver. Encoder and decoder are both indexed by position, so neither gene can carry item or slot information:
  only the bits can say which offer is good.
- **Sender:** an evolved code, bits = sign(E · centred y in frame order), with E (k × 8) inherited (founders
  N(0, 1), mutation SD 0.05). Controls:
  - a fixed code: bit p = "the slot at position p is above the mentor's mean", k = 8;
  - a constant key: bits = +1.
- **Receiver:** score = D · bits, mapped back to slots and added to the child's own estimate of each offer before it
  chooses. The score enters every choice at full weight and is never down-weighted as the child's own beliefs
  sharpen.
- **Decoders:**
  - I (inherited): D is a gene (8 × k), founders 0, mutation SD 0.02, no learning.
  - L (learned): D = 0 at birth and learned within life. Nothing about D is inherited.
  - B (Baldwin): starts at the inherited gene and is learned within life; children inherit the gene, not the
    learned D.
  - F (fixed reference): D = 0.5 × identity, with the fixed sender code. It is one hand-built scheme, not an upper
    bound on what the channel could deliver.
- **Learning signal:** only what the child senses. At every trial, each row of D is fitted (LMS, rate 0.02) to the
  child's own current estimate of that offer, centred over the 8 offers.
  - The child's estimates come only from its own bites and the public item features. No arm sees the hidden rule,
    the true payoffs or the mentor's estimates.
  - The estimates are shaped by which offers the child chose, and those choices were themselves guided by the
    channel. So the target is sensed, but not independent of the channel.
  - A signal from bite outcomes alone could not learn a convention within 40 trials in development runs (batch 42
    prereg).
  - Because the learned decoder is fitted to the child's own estimates, its score can be no larger than the spread of
    those estimates. An inherited D can scale freely. The learned D stays much smaller: mean |D| 0.071 against 0.282
    at L = 40 [X.b42.dnorm.*].

**Arms:** eI, eL, eB (evolved sender) and their constant-key twins eIc, eLc, eBc; fL (fixed sender, learned decoder:
the positive control for the learning machinery); fF (fixed sender and decoder: the fixed reference); n0 (no mentor).

**Readouts** (generations 266–399 of 400):
- **R:** mean reward per trial.
- **DL:** decoded sign accuracy over the last 10 trials of life. This is the share of the 8 offers for which
  sign(score − mean score) = sign(true value − mean true value); 0.5 at chance, and exactly 0.5 for n0 and for the
  key arms by construction (all scores tie, or carry no per-trial information).
- **DA:** the same over all trials of life.
- **MACC:** the mentor's own sign accuracy. It is the natural reference for DL, though not a mathematical cap. In
  batch 42 (L = 40) it is 0.74–0.76 in every arm [F.reported.mentor.*].

**Decision rule** (as paper 13's batch 41): CODE(x, y) = R(x) − R(y) CI lower > 0 AND DL(x) ≥ 0.60 with CI
lower > 0.55. At L = 40 the 0.60 bar is about 40% of the way from chance (0.50) to the mentor's own accuracy (about
0.75). The bar is relatively easier in longer lives, where the mentor knows more (§4).

**Host class.** Batch 42 ran on msi (intel-1); batches 46 and 49 on nucbox (amd-1). Every contrast is within one
batch, paired by seed.

## 3. Batch 42: an inherited code evolves; a learned one just clears the bar

`prereg/b42_mentor_decoder.md` (30 fresh seeds, k = 8 primary, k = 4 and 16 reported; 63 jobs on msi).

| ID | Prediction | Result [95% CI], seeds > 0 | Prior | Verdict |
|---|---|---|---|---|
| **P-0 (gate)** | fixed code + learned decoder reaches DL ≥ 0.60 | 0.640 [0.627, 0.654] [F.tests.P-0.DL] | 0.85 | HIT |
| **P-1 (primary)** | CODE(eL, eLc) | R +0.044 [+0.040, +0.048], 30/30 [F.tests.P-1.R]; DL 0.6006 [0.592, 0.609] [F.tests.P-1.DL] | 0.45 | HIT (by less than 0.001) |
| **P-2 (primary)** | CODE(eI, eIc) | R +0.198 [+0.186, +0.211], 30/30 [F.tests.P-2.R]; DL 0.614 [0.609, 0.619] [F.tests.P-2.DL] | 0.55 | HIT |
| P-3 | R(eI) − R(eL) > 0 | +0.126 [+0.114, +0.138] [F.tests.P-3.R] | 0.75 | HIT |
| P-4 | R(eB) − R(eI) > 0 (Baldwin) | +0.007 [−0.003, +0.018], 18/30 [F.tests.P-4.R] | 0.20 | miss |
| P-5 (validity) | key arms' DL within [0.49, 0.51] | 0.500 in all three [F.tests.P-5.*] | 0.95 | HIT (guaranteed by construction; a code check) |
| P-6 | R(fF) − R(eI) > 0 | +0.048 [+0.040, +0.055] [F.tests.P-6.R] | 0.90 | HIT |

**Pre-registered OUTCOME: "learned code"** [F.OUTCOME].

| k = 8 | n0 | fF | fL | eI | eL | eB | eIc | eLc | eBc |
|---|---|---|---|---|---|---|---|---|---|
| R | 0.839 | 1.031 | 0.853 | 0.983 | 0.858 | 0.991 | 0.785 | 0.813 | 0.799 |
| DL | – (0.5 by construction) | 0.739 | 0.640 | 0.614 | 0.601 | 0.623 | 0.500 | 0.500 | 0.500 |

Values: [F.cells.*].

- **An inherited decoder makes a strong code in this channel.**
  - It beats its key twin by +0.198 and no mentor by +0.145 [F.reported.eI_k8-n0], and stays below the fixed
    reference (P-6).
  - At k = 16, CODE holds for all three decoders (I, L and B) [F.reported.CODE eI_k16.*, F.reported.CODE eL_k16.*,
    F.reported.CODE eB_k16.*]. There the learned code clears the bar comfortably (DL 0.622).
  - At k = 4, DL is 0.58–0.60 for all three decoders, just under the bar, though the reward gains are clear
    [F.reported.CODE eI_k4.*].
- **A learned decoder clears the bar on a knife edge.**
  - Its mean DL is 0.6006. Only 17 of 30 seeds reach 0.60, and DL − 0.60 has CI [−0.008, +0.009]
    [X.b42.P1_margin]. The P-1 HIT rests on the mean-based bar, so batch 46's replication (§4) carries most of the
    weight for "learned code".
  - It pays +0.044 over its key, but only +0.019 over no mentor [F.reported.eL_k8-n0].
- **Learning on top of an inherited decoder adds nothing detectable** (P-4).
- **The key twins cost reward, and the cost differs by decoder.** They are below no mentor by −0.053 (inherited),
  −0.025 (learned) and −0.040 (Baldwin) [F.reported.eIc_k8-n0, F.reported.eLc_k8-n0, F.reported.eBc_k8-n0].
  - In eIc, D drifts under mutation with weak selection, and is as large as in eI (mean |D| 0.271 vs 0.282). In eLc,
    D is an LMS fit to noise and stays small (0.027) [X.b42.dnorm.*].
  - So each key twin controls for the decoder being present, not for an equal noise load. More than half of the
    learned decoder's +0.044 over its key is the key's own cost; over no mentor it gains +0.019.

## 4. Batch 46: replication, and what changes as lives lengthen

`prereg/b46_life_length.md` (fresh seeds, nucbox, the other CPU class; k = 8; L = 40, 80, 160; 54 jobs).

| ID | Prediction | Result [95% CI], seeds > 0 | Prior | Verdict |
|---|---|---|---|---|
| P-6 (gate) | DL(fL) ≥ 0.60 at every L | 0.654, 0.748, 0.802 [G.tests.P-6.*] | 0.85 | HIT |
| **P-1 (primary)** | CODE(eL, eLc) at L 40: batch 42 replicates | R +0.049 [+0.045, +0.053] [G.tests.P-1.R]; DL 0.609 [0.600, 0.618] [G.tests.P-1.DL] | 0.45 | HIT |
| P-2 | CODE(eI, eIc) at L 40 | R +0.211 [+0.197, +0.227] [G.tests.P-2.R]; DL 0.617 [0.612, 0.621] [G.tests.P-2.DL] | 0.90 | HIT |
| **P-3 (primary)** | G(160) − G(40) > 0, G = R(eL) − R(eLc) | +0.017 [+0.013, +0.021], 28/30 [G.tests.P-3] | 0.70 | HIT |
| P-4 | H(160) − H(40) < 0, H = R(eI) − R(eL) | −0.120 [−0.133, −0.108], 0/30 [G.tests.P-4] | 0.60 | HIT |
| P-5 | CODE(eL, eLc) at L 160 | R +0.066 [+0.063, +0.068]; DL 0.703 [0.695, 0.711] [G.tests.P-5.*] | 0.70 | HIT |

| L | eI − eL (R) [X.b46.R_eI_minus_eL.*] | DL eL − eI [X.b46.DL_eL_minus_eI.*] | DA eL − eI [X.b46.DA_eL_minus_eI.*] | eI − n0 | eL − n0 | mentor MACC / best-offer [X.b46.mentor.*] |
|---|---|---|---|---|---|---|
| 40 | +0.133 [+0.118, +0.148] | −0.007 [−0.015, +0.00004] | −0.047 | +0.153 | +0.020 | 0.756 / 0.574 |
| 80 | +0.064 [+0.055, +0.073] | +0.033 [+0.026, +0.040] | −0.014 | +0.095 | +0.031 | 0.790 / 0.658 |
| 160 | +0.012 [+0.006, +0.019], 19/30 | +0.058 [+0.051, +0.064] | +0.020 | +0.040 | +0.028 | 0.817 / 0.725 |

The arm-minus-n0 values are from [G.reported.eI-n0 L40, G.reported.eI-n0 L80, G.reported.eI-n0 L160, G.reported.eL-n0 L40,
G.reported.eL-n0 L80, G.reported.eL-n0 L160]. Cells: [G.cells.*].

- **Batch 42 replicates** on fresh seeds and the other CPU class, for both decoders (P-1, P-2). Seeds and class
  change together, so a class effect cannot be separated. The no-mentor level at L = 40 differs between the batches
  (0.839 vs 0.895 [F.cells.n0_k8.R, G.cells.n0_L40.R]), within seed-to-seed noise.
- **Most of the reward-gap closure is the inherited code losing value, not the learned decoder gaining** (post hoc
  decomposition of P-4).
  - From L 40 to L 160, the inherited code's value over no mentor falls by −0.112 [−0.127, −0.098], 0/30 seeds.
  - The learned decoder's value over no mentor rises by only +0.008 [+0.004, +0.012] [X.b46.decomp.*]. It peaks at
    L 80 and falls slightly to L 160 (−0.003 [−0.005, −0.001]).
  - A long-lived agent learns the world itself, so any mentor matters less. Compare Rogers (1988): at equilibrium,
    social learning does not raise mean fitness above individual learning.
  - P-3's +0.017 likewise splits about half and half: the learned arm gains +0.008, and its key twin loses 0.009
    [X.b46.decomp.eLc_L40_to_L160].
- **Accuracy and reward diverge.** From L 80 on, the learned decoder decodes more accurately than the inherited one
  late in life (+0.033 at L 80, +0.058 at L 160), while still earning less. Over the whole life it is more accurate
  only at L 160 (DA). Two explanations fit:
  - **timing:** the learned decoder is accurate only late in life, after the child has learned much of the world
    itself, while the inherited decoder helps from the first trial;
  - **scale:** the learned score is bounded by the child's own belief spread (mean |D| 0.08–0.19 against 0.26–0.28
    for inherited [X.b46.dnorm.*]). DL is scale-invariant and reward is not.
- **Longer lives also give the mentor better knowledge** (MACC 0.756 → 0.817; best-offer accuracy 0.574 → 0.725).
  - So life length changes three things at once: the learning time, the quality of the learning target (the child's
    own estimates), and the information the mentor can send.
  - Part of the rise in the learned decoder's DL, and all of the smaller rise in the inherited decoder's (its D is
    fixed for life), reflects the better mentor.
  - The positive control at L 160 (0.802) is above batch 42's mentor reference, as expected from the better mentor.

## 5. Batch 49: in long lives the learned decoder overtakes, by a small margin

`prereg/b49_crossover.md` (frozen 851e603; fresh seeds, nucbox; L = 240 and 320; 36 jobs).
- **"Overtakes"** was registered as R(eL) − R(eI) CI lower > 0, on reward, not accuracy.
- The accuracy-vs-reward split is reported whatever the outcome.
- The terms in which a crossover would be reported (both channels approaching no-mentor value) were added to this
  section after red-team review 1, before batch 49 was scored. This is not externally verifiable. The prereg's own
  reading for this outcome is the stronger "learning the convention within life pays more than inheriting it".

| ID | Prediction | Result [95% CI], seeds > 0 | Prior | Verdict |
|---|---|---|---|---|
| P-6 (gate) | DL(fL) ≥ 0.60 at each L | 0.811, 0.823 [H.tests.P-6.*] | 0.95 | HIT |
| **P-1 (primary)** | the learned decoder overtakes at L 320 | +0.014 [+0.010, +0.017], 26/30 [H.tests.P-1] | 0.35 | HIT |
| P-2 | ... at L 240 | +0.006 [+0.000, +0.011], 20/30 [H.tests.P-2] | 0.20 | HIT (CI lower +0.0004) |
| P-3 | the gap keeps shrinking: H(320) − H(240) < 0, H = R(eI) − R(eL) (after the crossover: the learned decoder's lead widens) | −0.008 [−0.014, −0.002], 10/30 [H.tests.P-3] | 0.55 | HIT |
| P-4 | the accuracy lead persists at L 320 | DL +0.070 [+0.064, +0.075], 30/30 [H.tests.P-4] | 0.90 | HIT |

**Pre-registered OUTCOME: "learned overtakes"** [H.OUTCOME].

| L | R(eL) − R(eI) | DL(eL) − DL(eI) | eI − n0 | eL − n0 |
|---|---|---|---|---|
| 240 | +0.006 [+0.000, +0.011] [H.reported.split L240.R_eL_minus_eI] | +0.064 [+0.058, +0.071] [H.reported.split L240.DL_eL_minus_eI] | +0.019 [+0.011, +0.027] [H.reported.eI-n0 L240] | +0.025 [+0.021, +0.028] [H.reported.eL-n0 L240] |
| 320 | +0.014 [+0.010, +0.017] [H.reported.split L320.R_eL_minus_eI] | +0.070 [+0.064, +0.075] [H.reported.split L320.DL_eL_minus_eI] | +0.006 [−0.0002, +0.012] [H.reported.eI-n0 L320] | +0.020 [+0.016, +0.023] [H.reported.eL-n0 L320] |

- **The learned decoder overtakes on reward** clearly at L 320. There the margin is stable across generations:
  +0.014 in each block from generation 100 [Y.blocks.L320.*].
- **At L 240 the crossover is a knife edge, and it may not persist** (post hoc).
  - The registered window gives CI lower +0.0004.
  - The margin was shrinking across generations: +0.012 (generations 100–199), +0.011 (200–265), +0.007 (266–332),
    +0.004 (333–399) [Y.blocks.L240.*].
  - The cause is the inherited code, which was still improving: eI − n0 rose within the scored window, by +0.005 per
    100 generations [+0.002, +0.008] [Y.slope_eI_n0.L240].
  - For windows starting at generation 300 or later the CI includes 0 [Y.window.L240.*].
  - The registered verdict stands, but the L 240 crossover may not survive more generations.
- **In what terms.** Both channel values are small and close to the no-mentor level. At L 320 the inherited code is
  worth +0.006 over no mentor, with a CI that includes 0; the learned decoder is worth +0.020.
  - The crossover continues the pattern of §4: the inherited code's value falls away as agents learn the world
    themselves. The learned decoder's value also declines, more slowly.
  - From L 240 to L 320, eI − n0 changes by −0.013 and eL − n0 by −0.005 [Y.delta_L240_to_L320.*]. Both channels
    are shrinking.
  - It is not the learned decoder becoming large.
- **Accuracy and reward.** The learned decoder's accuracy lead is large (+0.06 to +0.07) while its reward lead is
  small (+0.006 to +0.014) [H.reported.split L240.*, H.reported.split L320.*]. Decoding better does not translate one for one into reward, consistent with the timing and
  scale explanations in §4.
- **Both codes still clear the CODE bar against their keys** [H.reported.CODE eL L320.*, H.reported.CODE eI L320.*].
- **The mentor-quality confound of §4 applies here too.** The mentor's own sign accuracy is 0.824 at L 240 and 0.834
  at L 320 [Y.mentor.*]. The positive control (0.811 and 0.823 [H.tests.P-6.*]) is within about 0.01 of it, so the
  learning machinery is near the mentor's limit in long lives.
- **Cross-batch note (not tested):** absolute reward levels are lower here than in batch 46 at L 160 (no mentor 1.084
  at L 240 vs 1.210 at L 160 [H.cells.n0_L240.R, G.cells.n0_L160.R]). The seeds (worlds) differ, and only within-batch contrasts are interpreted.

## 6. The contrast with paper 13, and why it is not a controlled comparison

Paper 13's birth-message channel never yielded a code once genetic memory was blocked; this paper's per-trial channel
does. The world, learner, tournament, encoder mutation SD (0.05) and decoder mutation SD (0.02) are the same, as are
k = 8 and 400 generations. It is tempting to say the channel's timing (many messages per life) is what lets a code
evolve. But the two channels differ in at least these ways, any of which could matter. The paper 13 cells were
checked against paper 13's simulators (e1c, e1f, e1g).

| | Paper 13 (birth message) | Paper 15 (per-trial mentor) |
|---|---|---|
| Messages per life | 1, at birth | 40 (one per trial; L of them in batches 46 and 49) |
| What is encoded | the parent's whole estimate: 16 rule features + 64 item memos (80 inputs) | the mentor's values of the 8 offers in front of the child |
| Bits per encoded quantity | k bits over 80 quantities (0.1 per quantity at k = 8) | k bits over 8 quantities (1 per quantity at k = 8); about 10× more per quantity, and about 40× more bits per life in total |
| Generalisation needed | yes: the decoded rule must generalise to items met later | none: each message is about exactly the items being chosen |
| What the decoder outputs | a rule prior (16 means) and 64 item priors | an additive score on each of 8 offers |
| How the output enters decisions | a prior that the child's own data gradually override; the item channel at a fixed weight | a score added to every choice at full weight, never down-weighted |
| Trust gene | scales the decoded rule prior | not used |
| Frame | a fresh sign vector over 80 inputs per birth: feature identity kept, signs hidden | a fresh permutation of 8 slots per trial: slot identity hidden |
| Sender's knowledge | the parent's end-of-life estimate | the same, queried once per trial for the offers at hand rather than once in total |
| Decoder size | 80 × k | 8 × k |
| Accuracy readout | sign accuracy over 16 rule features | sign accuracy over 8 offers, last 10 trials |
| Learned decoder | degenerate (one example per life) | learnable (many rounds) |
| Host class | intel-1 (msi) | intel-1 (batch 42) and amd-1 (batches 46, 49) |

So the supported statement is narrower. **In the same world, a per-trial channel about the choices at hand yields an
inherited code that pays, where paper 13's birth message about the whole world (at k = 8 and 16) did not.** With about
10 times more bits per encoded quantity per message here, 40 (at L = 40) to 320 (at L = 320) times more bits per
life, and no need to generalise, bandwidth alone could explain the difference. Which of the differences is responsible was untested in version 1. A controlled test would vary one at a time: for
example, one message at birth about the 8 offers of the first trial, or per-trial messages about the whole rule.
Version 2 (§6.1) varies frequency and content with the output format fixed. Its rule content omits paper 13's item
memos, and the other differences remain untested.

### 6.1 Batch 50 (version 2): message frequency × content, with the output format fixed

`prereg/b50_channel_factorial.md` (frozen aa0e57e; fresh seeds _b50s00..29; msi; 39 jobs, all at the freeze
commit).

**The simulator.** `repro/e1m_ratchet.py` = e1h plus `--freq` (trial, birth) and `--content` (offers, rule).
- The decoded output is always an additive score on the current offers.
- With rule content, the mentor encodes its 16-feature rule estimate under a fresh sign frame. The receiver decodes
  the rule and scores each offer by its features.
- A birth message is sent at trial 0 only. With rule content its decoded rule scores every trial's offers; with
  offer content it scores trial 0 only.
- At the shared corner (trial, offers) e1m reproduces e1h exactly in every e1h log column (checked before freezing).

**The design.**
- **Cells:** TO (trial, offers: the paper 15 corner), TR (trial, rule), BO (birth, offers), BR (birth, rule).
- **Arms per cell:** an evolved code with an inherited decoder (eI), its constant-key twin (eIc), and a hand-built
  fixed reference code (fF). Plus no mentor (n0).
- **Run:** k = 8, frame on, 400 generations.
- **Decision rule:** CODE as batches 41 and 42, with DS (decoded sign accuracy over all trials that have a score; batch
  42's DL used trials 31–40 only, so "replicates batch 42" is tested with a different accuracy readout) in
  place of DL.
- **Validity checks per cell:** the fixed code must beat no mentor (the channel can carry useful information), and
  the key must decode at chance.
- **A design property, disclosed in the prereg:** the mentor's knowledge is fixed for the child's life.
  - So a per-trial rule message carries no more information than a birth one; it gives the code many independently
    framed presentations.
  - The prereg: "the frequency factor under rule content tests repetition as a selection signal, not extra
    information".
  - The receiver also has no memory across messages: each trial's score uses that trial's message only.
  - So "repetition" here means independently framed decoding at every trial, not accumulation of evidence.

| Cell | Fixed code − n0 (validity) | A = R(eI) − R(eIc), seeds > 0 | DS(eI) | CODE | eI − n0 |
|---|---|---|---|---|---|
| TO (trial, offers) | +0.185 [I.tests.TO.VF_fF_minus_n0] | +0.199 [+0.182, +0.217], 30/30 [I.tests.TO.A] | 0.615 [0.609, 0.621] [I.tests.TO.DS_eI] | yes | +0.140 [I.reported.eI-n0 TO] |
| TR (trial, rule) | +0.170 [I.tests.TR.VF_fF_minus_n0] | +0.095 [+0.078, +0.112], 30/30 [I.tests.TR.A] | 0.594 [0.585, 0.603] [I.tests.TR.DS_eI] | no (DS mean 0.006 under the bar) | +0.004 [−0.014, +0.022] [I.reported.eI-n0 TR] |
| BO (birth, offers) | +0.024 [I.tests.BO.VF_fF_minus_n0] | +0.006 [+0.004, +0.008], 26/30 [I.tests.BO.A] | 0.523 [0.514, 0.532] [I.tests.BO.DS_eI] | no | +0.005 [I.reported.eI-n0 BO] |
| BR (birth, rule) | +0.170 [I.tests.BR.VF_fF_minus_n0] | +0.059 [+0.041, +0.079], 28/30 [I.tests.BR.A] | 0.580 [0.570, 0.591] [I.tests.BR.DS_eI] | no | −0.060 [−0.079, −0.039] [I.reported.eI-n0 BR] |

| ID | Prediction | Result | Prior | Verdict |
|---|---|---|---|---|
| V-F, V-K | validity in every cell | all pass [I.verdicts.*] | 0.95 (BO 0.7) | HIT |
| P-1 | CODE(TO): replicates batch 42 | see table | 0.90 | HIT |
| **P-2 (primary)** | CODE(TR) | DS 0.594 | 0.35 | miss |
| P-3 | CODE(BR) | DS 0.580 | 0.10 | miss |
| P-4 | CODE(BO) | DS 0.523 | 0.05 | miss |
| **P-5 (primary)** | frequency main effect on A | +0.115 [+0.104, +0.126] [I.tests.P-5] | 0.75 | HIT |
| P-6 | content main effect (offers − rule) on A | +0.025 [+0.007, +0.042] [I.tests.P-6] | 0.60 | HIT |

- The interaction is +0.158 [+0.138, +0.178] on A [I.reported.interaction], and +0.071 [+0.052, +0.089] on eI − n0,
  post hoc [J.interaction_vs_n0]. Frequency matters far more for offer content. The A version is inflated by key
  costs that differ by cell.
- **P-5's HIT is carried mainly by offer content, where it holds by construction** (BO scores one trial):
  - A(TO) − A(BO) = +0.194 [J.freq_halves.offers].
  - Under rule content the frequency effect on A is only +0.036 [+0.023, +0.048] [J.freq_halves.rule]. It partly
    reflects how the constant key behaves at birth versus per trial: eIc(TR) − eIc(BR) = +0.028 [J.key_TR_minus_BR].
  - So the primary HIT says little about frequency as such.
- No mentor R = 0.806 [I.cells.n0.R].

**Pre-registered OUTCOME: "task-relevant content needed"** [I.OUTCOME]. A code reaching the CODE bar evolves only when
each message is about the choice at hand and arrives at every trial.

**At the right strength (post hoc; the prereg rule governs the label):**
- **The OUTCOME turns on a knife edge, and the accuracy was still rising.**
  - DS(eI, TR) is 0.594, 0.006 under the bar, with only 11 of 30 seeds at or above 0.60 [J.tr_seeds_at_or_above_060].
  - It rose across the scored window: 0.588 → 0.594 → 0.599 (generations 266–299, 300–349, 350–399)
    [J.ds_blocks.TR.*]. A somewhat longer run could plausibly have produced "repetition suffices".
  - TO and BR are still rising too.
- **The 0.60 bar is not equally demanding across content.**
  - The hand-built rule code reaches only DS 0.636 (the offer code reaches 0.741) [I.cells.fF_TR.DS, I.cells.fF_TO.DS].
  - Measured against its own cell's fixed reference, the evolved rule code covers 69% of the accuracy margin, and
    the offer code 48% [J.ds_gap_share.*].
  - So "not enough signal" is not supported as the mechanism.
- **The robust negative in TR is about payoff, not accuracy.** The evolved rule code is worth nothing over no mentor
  (+0.004, CI includes 0), while the hand-built rule code in the same cell is worth +0.170.
- **A plausible reason for the payoff gap (post hoc):**
  - The decoder's magnitude is not under selection. Mean |D| follows neutral drift in every evolved and key arm
    (0.27–0.29 late [J.dnorm.*]).
  - A drift-sized decoder costs more with rule content. The key costs −0.060 (TO), −0.091 (TR) and −0.119 (BR)
    against no mentor [I.reported.eIc-n0 TO, I.reported.eIc-n0 TR, I.reported.eIc-n0 BR].
  - The score enters every choice at full weight, with no trust gene. So "does not pay" may come from a score whose
    magnitude is never selected, a property of the fixed output format.
- **A birth rule code carries signal in this format** (DS 0.580 against the key's 0.500), but stays below no mentor.
  - Paper 13's accuracy readout (sign accuracy over 16 rule features) differs from DS, so the two are not directly
    comparable.
  - The birth rule cell differs from paper 13 in output format, trust gene, item memos, bits per quantity, and encoder
    and decoder size. Any of these could explain why a birth rule code carries signal here.
- **A birth message about the offers scores only trial 0.** The fixed code gains +0.024; its effect can spread through
  the child's learning. So frequency is close to necessary for offer content by construction.

**What this does not test** (the prereg's list of differences not varied):
- the decoded output format, and the trust gene;
- item memos in the rule content;
- the frame type and bits per encoded quantity, which differ with content;
- encoder and decoder size (k × 16 and 16 × k for the rule, against k × 8 and 8 × k for offers);
- a sender whose knowledge changes within the child's life;
- learned decoders outside the TO corner;
- one world, k = 8, 400 generations and one host class.

## 7. Limitations

- **One world, one main channel** (with the version 2 variants), **one learning rule** (LMS toward the child's own estimates, rate 0.02). The bite-outcome
  signal failed in development runs, so the learned decoder's success depends on a richer self-supervised target.
- **The learning target is the child's own belief.** It is sensed, but shaped by mentor-guided choices, and it bounds
  the learned score's scale.
- **The learned code clears its bar on a knife edge in batch 42.** The replication in batch 46 is what supports it.
- **Development runs informed the priors of batch 42** (disclosed in its prereg).
- **The key twins cost reward relative to no mentor, by different amounts** (−0.053 inherited, −0.025 learned). The
  key contrasts therefore include the key's own noise, and the no-mentor contrasts are given alongside.
- **Life length is confounded with mentor quality** (§4).
- **400 generations; k = 8 primary.** The inherited decoder had not equilibrated in several cells: eI − n0 was
  still rising within the scored window at L 240 (§5), and at L 40 and 80 in batch 46. This biases eI − eL toward the
  learned arm, whose D needs no generations to build. So the inherited code's advantage at short L is, if anything,
  understated, and the L 240 crossover may not persist. k = 4 sits just under the DL bar for all three decoders.
- **Host classes.** Batch 42 on intel-1, batches 46 and 49 on amd-1; no cross-batch contrast is tested.
- **The channel factorial (§6.1) varies only frequency and content, within 400 generations.**
  - Not varied: the output format, trust gene, item memos, frame type, bits per quantity, encoder and decoder size,
    the fixed sender knowledge, and learned decoders outside TO (§6.1).
  - So "task-relevant content needed" is shown with the output format fixed as a score on the offers, and on a near
    miss (DS 0.594) whose accuracy was still rising. The inherited decoder had not equilibrated in batch 50 either.

## 8. Related work

- **Lewis signalling games learned by reinforcement.** Lewis (1969); Skyrms (2010); Barrett (2006); Cochran & Barrett
  (2021); Huttegger, Skyrms, Tarrès & Wagner (2014). Simple reinforcement
  learners establish conventions in small games and can stall in pooling equilibria in larger ones. A learned
  receiver producing a convention is well known; it is not claimed as new here.
- **Emergent communication with learned listeners.** Foerster et al. (2016); Lazaridou et al. (2017), referential
  games, which the per-trial channel resembles; Lowe et al. (2019) on measuring emergent communication; Chaabouni et
  al. (2020). Both sides are usually trained by gradient, not inherited.
- **Innate versus learned communication.** Hurford (1989); Oliphant & Batali (1997); MacLennan & Burghardt (1993),
  synthetic ethology comparing evolved communication with and without learning, the closest artificial-life
  precedent to the eI/eL/eB design; Kamo, Ghirlanda & Enquist (2002) on learned versus inherited recognition.
- **Cultural versus genetic transmission of conventions.** Iterated learning (Kirby 2001; Smith, Kirby & Brighton
  2003; Kirby, Griffiths & Smith 2014); Chater, Reali & Christiansen (2009): genes cannot track fast-changing
  conventions.
- **Baldwin-type learning and genetic assimilation.** Hinton & Nowlan (1987); Ackley & Littman (1991); Suzuki &
  Arita (2008), on the Baldwin effect between signalling and receiving traits; Lipowski & Lipowska (2008), an
  evolutionary naming game.
- **Learning time, lifespan and social learning.** Stephens (1991); Mayley (1996); Rogers (1988); Rendell et al.
  (2010) on social learning strategies; Fogarty et al. (2019) on lifespan and learning schedules.
- **What is specific here (within our reading):** in paper 6's ratchet world, an inherited sender code is compared
  across an inherited, a within-life learned and a Baldwin decoder. Each has a constant-key twin, under a per-trial
  frame that blocks genetic memory, with a life-length test. The G25 notes are in `prereg/G25_paper15.md`.

## 9. Data and code

- **`repro/`:**
  - `e1b_ratchet.py` (paper 6's world, unchanged);
  - `e1h_ratchet.py` (batch 42);
  - `e1k_ratchet.py` (batches 46 and 49: e1h plus `--life`);
  - `e1m_ratchet.py` (batch 50, version 2: e1h plus `--freq` and `--content`; it reproduces e1h at trial × offers);
  - the frozen scorers `b42_score.py`, `b46_score.py`, `b49_score.py` and `b50_score.py`;
  - `mancheck.py`;
  - `analysis/p15_rt1.py` and `analysis/p15_rt2.py` (post hoc, X and Y labels);
  - `reproduce_numbers.py` (numpy only) and its output `numbers.txt`.
- **`repro/runs/j2live/`:** every scored run's `log.csv` and `config.json`.
- **`prereg/`:** pre-registrations, hash files, manipulation-check specs, results notes, runner logs and the G25
  note.

## References

- Ackley, D. & Littman, M. (1991). Interactions between learning and evolution. In *Artificial Life II*, 487–509.
  Addison-Wesley.
- Barrett, J. A. (2006). Numerical simulations of the Lewis signaling game: learning strategies, pooling equilibria,
  and the evolution of grammar. *UC Irvine Institute for Mathematical Behavioral Sciences*, technical report MBS
  06-09.
- Chaabouni, R., Kharitonov, E., Bouchacourt, D., Dupoux, E. & Baroni, M. (2020). Compositionality and
  generalization in emergent languages. *Proceedings of ACL 2020*.
- Chater, N., Reali, F. & Christiansen, M. H. (2009). Restrictions on biological adaptation in language evolution.
  *PNAS* 106(4), 1015–1020.
- Cochran, C. T. & Barrett, J. A. (2021). How signaling conventions are established. *Synthese* 199, 4367–4391.
- Fogarty, L., Creanza, N. & Feldman, M. W. (2019). The life history of learning: demographic structure changes
  cultural outcomes. *PLOS Computational Biology* 15(4), e1006821.
- Foerster, J., Assael, Y. M., de Freitas, N. & Whiteson, S. (2016). Learning to communicate with deep multi-agent
  reinforcement learning. *NeurIPS 2016*.
- Hinton, G. E. & Nowlan, S. J. (1987). How learning can guide evolution. *Complex Systems* 1, 495–502.
- Hurford, J. R. (1989). Biological evolution of the Saussurean sign as a component of the language acquisition
  device. *Lingua* 77, 187–222.
- Huttegger, S., Skyrms, B., Tarrès, P. & Wagner, E. (2014). Some dynamics of signaling games. *PNAS* 111(Suppl. 3),
  10873–10880.
- Kamo, M., Ghirlanda, S. & Enquist, M. (2002). The evolution of signal form: effects of learned versus inherited
  recognition. *Proceedings of the Royal Society B* 269, 1765–1771.
- Kirby, S. (2001). Spontaneous evolution of linguistic structure: an iterated learning model of the emergence of
  regularity and irregularity. *IEEE Transactions on Evolutionary Computation* 5(2), 102–110.
- Kirby, S., Griffiths, T. & Smith, K. (2014). Iterated learning and the evolution of language. *Current Opinion in
  Neurobiology* 28, 108–114.
- Lazaridou, A., Peysakhovich, A. & Baroni, M. (2017). Multi-agent cooperation and the emergence of (natural)
  language. *ICLR 2017*.
- Lewis, D. (1969). *Convention: A Philosophical Study*. Harvard University Press.
- Lipowski, A. & Lipowska, D. (2008). Bio-linguistic transition and Baldwin effect in an evolutionary naming-game
  model. *International Journal of Modern Physics C* 19(3), 399–407.
- Lowe, R., Foerster, J., Boureau, Y.-L., Pineau, J. & Dauphin, Y. (2019). On the pitfalls of measuring emergent
  communication. *Proceedings of AAMAS 2019*, 693–701.
- MacLennan, B. J. & Burghardt, G. M. (1993). Synthetic ethology and the evolution of cooperative communication.
  *Adaptive Behavior* 2(2), 161–188.
- Mayley, G. (1996). Landscapes, learning costs, and genetic assimilation. *Evolutionary Computation* 4(3), 213–234.
- Oliphant, M. & Batali, J. (1997). Learning and the emergence of coordinated communication. *Center for Research in
  Language Newsletter* 11(1).
- Rendell, L., Boyd, R., Cownden, D., Enquist, M., Eriksson, K., Feldman, M. W., Fogarty, L., Ghirlanda, S.,
  Lillicrap, T. & Laland, K. N. (2010). Why copy others? Insights from the social learning strategies tournament.
  *Science* 328, 208–213.
- Rogers, A. R. (1988). Does biology constrain culture? *American Anthropologist* 90(4), 819–831.
- Skyrms, B. (2010). *Signals: Evolution, Learning, and Information*. Oxford University Press.
- Smith, K., Kirby, S. & Brighton, H. (2003). Iterated learning: a framework for the emergence of language.
  *Artificial Life* 9(4), 371–386.
- Stephens, D. W. (1991). Change, regularity, and value in the evolution of animal learning. *Behavioral Ecology*
  2(1), 77–89.
- Suzuki, R. & Arita, T. (2008). How learning can guide evolution of communication. *Proceedings of Artificial Life
  XI*, 608–615.
