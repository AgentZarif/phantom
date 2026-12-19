# Experiment and proof status

## State primitives

The CPU reference package implements dense Hadamard construction, binary-phase state preparation, honest inverse decoding, and decoded measurement probabilities.

## Hadamard-sampling attack

A splitter measures each ciphertext copy in the fixed Hadamard basis before learning f, broadcasts the outcomes to all recipients, and lets each recipient run the same full-description maximum-likelihood decoder after f is disclosed.

The exact Born distribution and pairwise Bhattacharyya error bound are in docs/attacks/hadamard-sampling-ml.md. The attack implementation is in src/phantom/attacks.py.

## Mathematical derivations

- Exact restriction identity: each fixed-shift overlap is the total variation distance between the Walsh-power spectra of two independent random sign restrictions.
- First moment: the expected fixed-shift overlap tends to 2/pi.
- Lipschitz estimate: the overlap is Euclidean-Lipschitz with constant sqrt(2/m) on the 2m-bit sign cube.
- Concentration draft: apply McDiarmid's inequality to distance from a median level set. For fixed epsilon, this gives a tail at most 2 exp(-m epsilon^4/256) for sufficiently large m.
- Maximum: a union bound over 2^n-1 shifts gives beta_max <= rho with probability 1-o(1) for every fixed rho>2/pi.
- Attack consequence: the uniform random full-truth-table strong game is attacked with O(n) copies and success 1-o(1), using an exponential-time recipient decoder.

The proof draft is docs/theory/maximum-overlap-concentration.md. Independent mathematical review and novelty audit are still required.

## Numerical experiments

Reproducible random-truth-table simulations cover n=4 through n=17. They record maximum overlap, fixed-shift overlap, average-shift overlap, and observed ML success. The n=15..17 batch contains only 10 trials per size and is diagnostic only. Observed finite-sample success of 1.0 is not a zero-error theorem.

## Limitations

The random truth table has 2^n bits, and the current recipient decoder is exponential in n. No efficient compact-key PRF attack, no QPT lower bound, and no practical encryption scheme has been established.

Local unit tests: 13 passed. Latest GitHub Actions runs should be checked after these updates.
