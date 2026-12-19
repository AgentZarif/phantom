# Experiment and proof status

## State primitives

The CPU reference package implements dense Hadamard construction, binary-phase state preparation, honest inverse decoding, and decoded measurement probabilities.

## Hadamard-sampling attack

A splitter measures each ciphertext copy in the fixed Hadamard basis before learning f, broadcasts the outcomes to all recipients, and lets each recipient run the same full-description maximum-likelihood decoder after f is disclosed.

The exact Born distribution and pairwise Bhattacharyya error bound are in docs/attacks/hadamard-sampling-ml.md. The attack implementation is in src/phantom/attacks.py.

## Mathematical derivations

- Exact restriction identity: each fixed-shift overlap is the total variation distance between the Walsh-power spectra of two independent random sign restrictions.
- First moment: the expected fixed-shift overlap tends to 2/pi.
- Concentration: a Euclidean Lipschitz bound of sqrt(2/m), combined with Hamming-cube isoperimetry, gives a fixed-shift tail of exp(-Omega(m epsilon^4)).
- Maximum: a union bound over the 2^n-1 shifts yields beta_max bounded below 1 with probability 1-o(1), for every fixed threshold rho>2/pi.
- Attack consequence: the uniform random full-truth-table strong game is attacked with O(n) copies and success 1-o(1), using an exponential-time recipient decoder.

The proof draft is in docs/theory/maximum-overlap-concentration.md. It requires independent mathematical review and novelty audit.

## Numerical experiments

Reproducible random-truth-table simulations cover n=4 through n=17. They record maximum overlap, fixed-shift overlap, average-shift overlap, and observed ML success. The n=15..17 batch contains only 10 trials per size and is diagnostic only. Observed finite-sample success of 1.0 is not a zero-error theorem.

## Limitations

The random truth table has 2^n bits, and the current recipient decoder is exponential in n. No efficient compact-key PRF attack, no QPT lower bound, and no practical encryption scheme has been established.

Local tests: 13 passed. The GitHub Actions workflow should be checked after the latest code and test updates.
