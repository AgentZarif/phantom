# Experiment status

## Baseline implementation — 19 December 2026

The CPU reference module implements dense H tensor n construction, binary-phase state preparation, honest inverse decoding, and decoded measurement probabilities.

## Hadamard-sampling attack candidate — 20–23 December 2026

A splitter measures every input copy in the fixed Hadamard basis before learning f, broadcasts all classical outcomes to each recipient, and lets recipients run the same full-description maximum-likelihood decoder after f is disclosed.

The exact Born distribution and conditional Bhattacharyya/union-bound error lemma are in docs/attacks/hadamard-sampling-ml.md. The implementation is in src/phantom/attacks.py. Tests compare the formula with direct state-vector Born probabilities, verify a bent-function counterexample to any deterministic overlap bound below one, check the overlap transform against its direct definition, and verify the exact total-variation identity for the first coordinate shift.

A first-moment calculation is in docs/theory/random-function-shift-overlap.md. For every fixed nonzero shift, the expected overlap tends to 2/pi. This does not bound the maximum over all nonzero shifts, which remains the central proof obligation.

Finite-size random-truth-table experiments currently cover n=4 through n=17. The observed median maximum overlap decreases toward approximately 0.64; ML recovery was observed in all trials at t=2n for n=5 through n=17 in the updated batches, but these trial counts are modest and cannot establish an asymptotic success probability. The decoder is exponential and does not establish an efficient attack against a compact-key QPT instantiation.

The local suite passes 12 tests. No high-probability maximum-overlap theorem, full literature audit, or efficient keyed-family decoder has been established.
