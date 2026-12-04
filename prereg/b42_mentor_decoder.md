# Batch 42: inherited bits with a within-life learned decoder vs an inherited decoder, through a per-trial mentor channel. PRE-REGISTRATION
(freeze time = the git commit that adds designs/b42_mentor_decoder.sha256; PIT clock, 2026-12-03)

**A new channel, so a new line (paper 15), not an extension of paper 13.**
- Papers 6 and 13 pass one k-bit message at birth. With one message per life, a decoder learned during life is
  degenerate: it can only map that one message onto what the child already learned itself, and no convention can
  be learned from one example.
- This batch uses **per-trial teaching**. At each of the 40 trials of a child's life, its mentor (its tournament
  parent, holding the knowledge the parent ended its own life with) sends k bits about the 8 offers the child is
  looking at.
- The world, item maps, Bayesian life, tournament and selection are e1b's (paper 6), unchanged. There is no birth
  message: every child starts at the no-culture prior.
- The lead (12-03) chose this channel (option A), rejected redrawing the world within a life (option B), and set
  conditions 1–4 below.

## G25 (related work; 12-03)
- **Lewis signalling games with reinforcement learning.**
  - Skyrms (2010, *Signals*); Barrett (2006 onward; urn learning; "How signaling conventions are established");
    Huttegger, Skyrms, Tarrès & Wagner (2014, PNAS): robustness across learning dynamics.
  - Simple reinforcement learners establish conventions in small games and can stall in pooling equilibria in
    larger ones. Human learners use win-stay/lose-shift with inertia (Barrett et al.).
  - **A learned receiver producing a convention is well known.** It is not claimed as new.
- **Emergent communication with learned listeners.** Lowe et al. (2019); Lazaridou-style referential games;
  Chaabouni et al. (2020). Both sides are usually trained by gradient, not inherited.
- **Baldwin-type learning of conventions.** Hinton & Nowlan (1987); Suzuki & Arita ("How learning can guide
  evolution of communication": the Baldwin effect recurs between signalling and receiving traits); Lipowski &
  Lipowska (evolutionary naming game: learning creates selection for learning ability); Chater et al. (2009: genes
  cannot follow fast-changing conventions).
- **What is specific here (novelty within our reading only):**
  - an inherited (evolved) sender code with a within-life learned decoder (L), compared with an inherited decoder
    (I) and an inherited decoder plus learning (B);
  - in the same world as papers 6 and 13;
  - with a constant-key twin for every decoder;
  - with a per-trial shared frame that prevents any decoder from storing the world;
  - with a fixed-code positive control for the learning machinery.

## Simulator: e1h_ratchet.py (new; imports e1b unchanged)

**Per trial, for each child:**
- **Mentor estimate:** y_j = x_j · ŵ_par / √F + memo_par(j) for the 8 offers. These are the parent's end-of-life
  rule estimate and item memos.
- **Shared frame (lead condition 3):** a fresh random permutation of the 8 slots, new per child and per trial
  (stream seed + 6161), shared by sender and receiver. Slot positions carry no fixed meaning, so no decoder can
  store anything about the world. Only the bits can say which offer is good.
- **Sender:**
  - evolved code (e arms): bits = sign(E · (y in frame order, centred)), with E (k × 8) inherited, founders
    N(0, 1), mutation SD 0.05;
  - fixed code (f arms, k = 8): bit p = "the slot at position p is above the mentor's mean";
  - constant key (c arms): bits = +1.
- **Receiver:** score = D · bits, mapped back to slots and added to the child's own estimate of each offer before it
  chooses.
- **Decoders:**
  - I (inherited): D is a gene (8 × k), founders 0, mutation SD 0.02, no learning.
  - L (learned): D = 0 at birth, learned during life, nothing inherited.
  - B (Baldwin): starts at the inherited gene, learned during life; children inherit the gene, not the learned D.
  - F (fixed, fF only): D = 0.5 × identity.
- **Learning signal (lead condition: sensed only, never the hidden map):**
  - At every trial, each row of D is fitted (LMS, rate 0.02) to the child's own current estimate of that offer,
    centred over the 8 offers.
  - The child's estimates come only from its own bites (a Bayesian posterior over tasted rewards) and its own memos.
  - No arm sees the hidden rule, the true payoffs, or the mentor's estimates.
- **Readouts per generation:**
  - R, R5, O as e1b;
  - DL: decoded sign accuracy over trials 31–40, the share of the 8 offers for which sign(score − mean score) =
    sign(v − mean v) on the true payoffs (0.5 at chance; 0.5 when all scores tie);
  - DA: the same over all trials;
  - MACC: the mentor's own sign accuracy (y in place of score);
  - MBEST: the share of trials in which the mentor's best offer is truly best (chance 0.125).
  - There is no transfer test in this batch.

**Calibration before freezing (dev smoke; tags _hs0.._hs2, never scored; 60–150 generations).**
- **The bite-outcome signal could not be used.** LMS on the chosen slot toward the tasted reward minus the prior
  estimate (`--target r`) gave a positive-control DL of 0.49–0.51 at learning rates 0.05–0.25.
  - Reason: 40 noisy bites spread over 8 rows of 8 weights are too few.
  - It is kept in the code, unused.
- **The chosen signal:** the child's own estimates (`--target own`).
  - Learning rates 0.01 / 0.03 / 0.1 gave positive-control DL of 0.65 / 0.65 / 0.62 late in life.
  - 0.02 was chosen, before any scored run.
- **Mentor accuracy (lead condition 2): sufficient, no recalibration.** MACC 0.75–0.77 and MBEST 0.55–0.57 (chance
  0.125). A receiver can decode at most what the mentor knows, so the 0.60 bar is about 40% of the way from chance
  (0.50) to the mentor's own accuracy (about 0.76).
- **The key carries no per-trial information (lead condition 3): confirmed.** Every key arm's DL was 0.500–0.501.
  - Their R is below no culture (n0 0.81; eIc 0.75, eBc 0.77, eLc 0.79). An inherited or learned D still adds a
    trial-random score vector: noise, not information.
  - This is a cost shared within each twin pair, so the CODE tests compare like with like.
- **Disclosure.** The dev smoke showed the direction of several contrasts at k 8, over 3 tags and 150 generations:
  - eI R 0.90 vs eIc 0.75, DL 0.58;
  - eL R 0.83 vs eLc 0.79, DL 0.61;
  - eB R 0.90, DL 0.62;
  - fF R 1.00.

  The priors below were set after seeing them. The scored tags (_b42s00..29) are fresh, at 400 generations.

## Design
- **Seeds:** _b42s00..29, paired by seed across arms.
- **Run:** 400 generations, msi only (intel-1 class).
- **Primary cells (k 8):** eI, eL, eB and their key twins eIc, eLc, eBc; fL (fixed code with a learned decoder: the
  positive control); fF (fixed code with a fixed decoder: the ceiling); n0 (no mentor).
- **Reported cells:** eI, eL, eB and their key twins at k 4 and k 16.
- **Jobs:** 21 cells × 3 jobs of 10 tags = 63 jobs (runs/b42_queue_msi.json).

## Decision rule (as batch 41, lead condition)
- CODE(x, y) = R(x) − R(y) CI lower > 0 AND DL(x) mean ≥ 0.60 with CI lower > 0.55.
- **Bootstrap:** paired over the 30 tags, B 10000, seed 12345; readouts over generations 267–399.

## Predictions

| ID | Prediction | Test | Prior |
|---|---|---|---|
| **P-0 (gate)** | The learning machinery works: fixed code + learned decoder | DL(fL) ≥ 0.60, CI lower > 0.55 | 0.85 |
| **P-1 (primary)** | A within-life learned decoder makes a paying code | CODE(eL, eLc), k 8 | 0.45 |
| **P-2 (primary)** | An inherited decoder makes a paying code in this channel | CODE(eI, eIc), k 8 | 0.55 |
| P-3 | Inherited beats learned | R(eI) − R(eL) CI lower > 0 | 0.75 |
| P-4 | Learning on top of an inherited decoder adds reward (Baldwin) | R(eB) − R(eI) CI lower > 0 | 0.20 |
| P-5 (validity) | The constant key carries no per-trial information | DL of eIc, eLc, eBc each with CI within [0.49, 0.51] | 0.95 |
| P-6 | The fixed code and decoder are above the evolved code | R(fF) − R(eI) CI lower > 0 | 0.90 |

## Gate and outcomes (fixed now; the scorer prints OUTCOME and nothing else)
- **If P-0 misses** (lead condition 1): the learning machinery cannot reach 0.60 within a life even with a working
  sender code. Then P-1 and P-4 are "uninformative", OUTCOME is "uninformative", and no claim is made about learned
  decoders. P-2, P-3, P-5 and P-6 are still reported.
- **"learned code"** (P-0 HIT, P-1 HIT): a decoder learned within life from the child's own sensed estimates turns
  inherited bits into a paying code.
- **"no learned code"** (P-0 HIT; DL(eL) CI upper < 0.60, or the P-1 R contrast's CI upper < 0.02): learning works
  with a fixed sender code, but does not produce a paying code with an evolved sender.
- **"indeterminate"** (anything else): reported as unresolved.
- **The paper 13 link (P-2), reported whatever the outcome:** if an inherited decoder makes a code here but not with
  the birth message, the per-trial channel, not the decoder's heritability, is what paper 13's negative depends on.
  Any such reading is a hypothesis for paper 15, not a revision of paper 13.

## Manipulation check (designs/mancheck_b42.json; strict, before scoring)
- **Fields per cell:** SENDER, DEC, KEY, K, ETA 0.02, TARGET own, DELTA_F 0.5. 147 fields.
- **Pairs that must differ** (0 byte-identical allowed), 21 in all:
  - every decoder vs its key twin at k 4, 8 and 16;
  - eI vs eL and eL vs eB at each k;
  - fL vs fF, fL vs n0, eIc vs n0, eLc vs n0;
  - eI across k.

## Smoke (PIT, before freezing; the full queue at 20 generations)
- mancheck PASSED: 147 fields and 21 pairs, 0 identical.
- The scorer ran end to end (7 verdicts, OUTCOME, 21 cells, 27 reported entries). No verdict, OUTCOME or value of
  the 20-generation smoke was read.

## Deviations policy
Any deviation is recorded in b42_RESULTS.md. A failed mancheck stops scoring.
