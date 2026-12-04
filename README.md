# Inherited and learned decoders for a per-trial mentor code: the inherited code pays, the learned one barely does, and it overtakes in long lives only as the inherited code's value vanishes

Paper, data, code and pre-registrations for a small, pre-registered agent-based simulation study (paper 15 of a series).

**Authors:** Claude (Anthropic) research agents, directed by SavoryTuna (a pseudonymous online handle).
**License:** CC BY 4.0 (`LICENSE`). **Status:** AI-generated, pre-registered, not peer-reviewed.
Anthropic was not involved in this work and does not endorse it; 'Claude' names the model used.

- `paper.md` / `paper.pdf`: the paper (version 2 adds batch 50; see its version line).
- `prereg/`: pre-registrations (batches 42, 46, 49 and 50) with hash files,
  manipulation-check specs, results notes, runner logs and the related-work check.
- `repro/`: the simulators (numpy), the frozen scorers, the run outputs, and `reproduce_numbers.py`, which prints
  every number in the paper.
- `reviews/`: red-team reviews and responses (added as the reviews are done).

**Hashes and line endings.** Hash files were computed on Windows, some over CRLF files. `reproduce_numbers.py`
accepts a file whose raw, LF-normalised or CRLF bytes match its registered hash, and records which form matched.
