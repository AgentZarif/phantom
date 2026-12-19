# Experiment status

## Baseline implementation — 19 December 2026

The initial CPU reference module implements:
- dense H tensor n construction;
- binary-phase state preparation for a supplied Boolean function;
- honest inverse decoding;
- decoded measurement probabilities.

Tests check Hadamard unitarity, normalization and orthogonality of encoded states at fixed f, exact honest decoding for all messages at small n, and invalid inputs.

**Status:** algebraic reference tests only. No splitting attack, optimality computation, SDP certificate, or cryptographic security result has yet been implemented.
