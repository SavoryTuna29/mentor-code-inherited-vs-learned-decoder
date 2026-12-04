# Batch 50: which channel difference lets an inherited code evolve? A 2 × 2 of message frequency × content. PRE-REGISTRATION
(freeze time = the git commit that adds designs/b50_channel_factorial.sha256; PIT clock, 2026-12-04)

**Why.** Paper 13 (birth message about the whole world) found no code once genetic memory was blocked. Paper 15
(per-trial messages about the offers at hand) found an inherited code that pays. Paper 15 §6 lists about ten ways
the two channels differ and calls the contrast a hypothesis. The lead (12-04) approved this factorial as the last
ALife line, on these terms:
- a 2 × 2 of frequency (birth vs per trial) × content (world/rule vs current offers), with the rest fixed as far as
  possible;
- each new simulator variant reproduces its parent byte for byte at the shared corner;
- the frame stays on; constant-key twins and k0;
- the CODE rule of batches 41 and 42; G25 first; freeze before running;
- the differences NOT varied listed explicitly as limits.

## G25 (2026-12-04; two searches)
- **Searches:**
  - "signalling game evolution repeated interaction frequency vs single signal … evolvability";
  - "emergent communication message content task-relevant vs general world description … transmission bottleneck
    frequency".
- **Found:**
  - Signalling-game reviews: Skyrms (2009, 2010) and Huttegger et al. (2014).
  - Context-dependent relevance in referential games: random distractors push senders to describe every attribute,
    while relevance vectors lead them to communicate only what matters.
  - Iterated learning (vertical) against language games (horizontal).
- **Not found:** a factorial of message frequency × message content for an inherited (evolved) code with
  constant-key controls under a frame. Novelty within our reading only.

## Simulator: e1m_ratchet.py = e1h_ratchet.py (batch 42, frozen) + --freq, --content
- **The decoded output is ALWAYS an additive score on the current 8 offers,** so the factorial varies only how often a
  message arrives and what it encodes.
- **--content offers (e1h):** the mentor encodes its values of the current offers under a fresh slot permutation.
- **--content rule:** the mentor encodes its 16-feature rule estimate under a fresh sign frame over the 16 features
  (stream seed + 6262). The receiver decodes u = s ⊙ (D · bits) and scores each offer j as x_j · u / √F.
- **--freq trial:** a fresh message at every trial.
- **--freq birth:** one message at trial 0 only.
  - With rule content, the decoded rule is held for the whole life and scores every trial's offers.
  - With offer content, only trial 0 has a score; later trials have none.
- **Fixed reference code (fF), per cell:**
  - offers: as e1h (bit = slot above the mentor's mean; D = 0.5 × I);
  - rule: bit j = sign of the framed estimate of feature j (j < 8); D[j, j] = 0.674 (e1b LEVEL[0][0]), as batch 44's
    seeded code.
- **Identity check (PIT, before freezing):** at --freq trial --content offers, e1m's log.csv equals e1h's in every
  e1h column for arms eI, eIc, fF, n0 and eL (tags _x0, _x1, 25 generations). Two columns are appended: ds (decoded
  sign accuracy over trials with a non-tied score) and n_scored.
- **A property of the design (disclosed):** the mentor's knowledge is fixed for the child's life.
  - So with rule content, a per-trial message carries no more information than a birth one. It only gives the code
    many independently framed presentations per life.
  - For the fixed reference code the two rule cells are therefore identical in reward (seen in the dev check).
  - The frequency factor under rule content tests repetition as a selection signal, not extra information.

## Design
- **Cells:** TO (trial, offers) = the paper 15 corner; TR (trial, rule); BO (birth, offers); BR (birth, rule).
- **Arms per cell:** eI (evolved sender code, inherited decoder), eIc (its constant-key twin), fF (fixed reference).
  Plus n0 (no mentor; identical in every cell).
- **Run:** k 8, mutation SDs as batch 42 (encoder 0.05, decoder 0.02). Fresh tags _b50s00..29, msi (intel-1, as batch
  42), 400 generations.
- **Jobs:** 13 cells × 3 = 39 (runs/b50_queue_msi.json).
- **Readouts (b50_score.py):** R (mean reward per trial) and DS (decoded sign accuracy over trials with a score),
  generations 266–399.
- **Bootstrap:** paired, B 10000, seed 12345.
- **CODE(cell)** = R(eI) − R(eIc) CI lower > 0 AND DS(eI) ≥ 0.60 with CI lower > 0.55.

## Dev check (PIT, unscored tags _dv0, _dv1, 60 generations; seen before the priors were written)
| Cell | R(fF) | R(eIc) | R(n0) | DS(fF) |
|---|---|---|---|---|
| TR | 0.674 | 0.501 | 0.564 | 0.608 |
| BO | 0.582 | 0.564 | 0.564 | 0.732 (1 scored trial) |
| BR | 0.674 | 0.481 | 0.564 | 0.608 |

The evolved arms (eI) were not run in the dev check.

## Predictions
| ID | Prediction | Prior |
|---|---|---|
| V-F (validity, per cell) | R(fF) − R(n0) CI lower > 0: the channel can carry useful information in this cell; if it misses, that cell's CODE test is "uninformative" | 0.95 (TO, TR, BR); 0.7 (BO) |
| V-K (validity, per cell) | DS(eIc) CI within [0.49, 0.51] | 0.95 |
| **P-1** | CODE(TO): replicates batch 42 | 0.90 |
| **P-2 (primary)** | CODE(TR): repetition with world content | 0.35 |
| P-3 | CODE(BR): one birth message about the world, in this output format | 0.10 |
| P-4 | CODE(BO): one birth message about the first trial's offers | 0.05 |
| **P-5 (primary)** | frequency main effect on A = R(eI) − R(eIc): mean over content of [A(T, c) − A(B, c)] > 0 | 0.75 |
| P-6 | content main effect: mean over frequency of [A(f, O) − A(f, R)] > 0 | 0.60 |

## OUTCOME and readings (fixed now; the scorer prints OUTCOME only)
- **"replication failed"** (no CODE at TO): no reading; the factorial is reported as is.
- **"a birth code evolves"** (CODE at BR or BO): with the output format fixed as a score on the offers, one birth
  message suffices. Paper 13's negative then depends on its output format (a decoded prior with trust), not on
  frequency.
- **"repetition suffices"** (CODE at TO and TR, none at birth): many framed presentations per life let an inherited
  code evolve even for world content. Paper 13's negative is then about one message per life.
- **"task-relevant content needed"** (CODE at TO only): repetition alone is not enough. A code evolves when each
  message is about the choice at hand.
- **Always reported:** the interaction, eI − n0 and eIc − n0 per cell, and DS per arm.

## Differences NOT varied (limits, stated in advance)
1. **The decoded output format** is fixed as an additive score on the offers. Paper 13 decodes a prior (16 rule means
   at a trust-gene precision, plus 64 item priors at a fixed weight). The format is NOT varied here.
2. **The trust gene** is not used in any cell.
3. **Rule content carries the 16 rule features only**, not paper 13's 64 item memos.
4. **The frame type differs with content** (a slot permutation for offers, a sign vector for the rule). This is
   inherent to what is encoded.
5. **Bits per encoded quantity differ with content** (8 bits for 8 offer values; 8 bits for 16 rule features).
6. **Decoder size differs with content** (8 × k vs 16 × k).
7. **The mentor's knowledge is fixed for life,** so per-trial rule messages are informationally redundant (see the
   design property above).
8. **Offer content at birth helps one trial only.** That is inherent to "a birth message about the offers at hand".
9. **Only the inherited decoder is tested** (no learned decoder outside the TO corner).
10. **One world (paper 6's), k 8, 400 generations, one host class.**

## Manipulation check (designs/mancheck_b50.json; strict, before scoring)
- **Fields:** FREQ, CONTENT, SENDER, DEC, KEY, K per cell (73 fields).
- **Pairs that must differ** (0 byte-identical):
  - eI vs eIc in each cell;
  - fF vs n0 in each cell;
  - eI across TO/TR, TO/BO and TR/BR;
  - eIc across TR/BR.
- fF in TR and BR may be identical in reward by design and is not a differ pair.

## Smoke (PIT; unscored tags _smk50_0..9, 15 generations, all 39 job specs)
- mancheck PASSED: 73 fields, 12 pairs, 0 identical.
- The scorer ran end to end on a copy with the smoke tags. No verdict, OUTCOME or value was read.

## Deviations policy
Any deviation is recorded in b50_RESULTS.md, including the run commits.
