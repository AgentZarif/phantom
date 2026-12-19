# Experiment status

## Baseline implementation — 19 December 2026

The initial CPU reference module implements:
- dense H tensor n construction;
- binary-phase state preparation for a supplied Boolean function;
- honest inverse decoding;
- decoded measurement probabilities.

Tests check Hadamard unitarity, normalization and orthogonality of encoded states at fixed f, exact honest decoding for all messages at small n, and invalid inputs.

## Hadamard-sampling attack candidate — 20 December 2026

A splitter can measure every input copy in the fixed Hadamard basis before learning f, broadcast all classical outcomes to each recipient, and let recipients run the same full-description maximum-likelihood decoder after f is disclosed.

The exact Born distribution and a conditional Bhattacharyya/union-bound error lemma are written in docs/attacks/hadamard-sampling-ml.md. The implementation is in src/phantom/attacks.py; tests compare the formula with direct state-vector Born probabilities, verify a bent-function counterexample to the overlap hypothesis, and check the overlap transform against its direct definition.

Preliminary random-truth-table experiments through n=12 show rising ML success at t approximately 2n and observed median maximum nontrivial shift overlap decreasing toward about 0.64. These are finite-size numerical observations only. The high-probability overlap theorem and prior-art audit are outstanding. The decoder is exponential and does not establish an efficient attack against a compact-key QPT instantiation.

The local test suite currently passes 11 tests. Reproducible configurations and raw outputs are in experiments/results/.
