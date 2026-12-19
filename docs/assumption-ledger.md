# Assumption ledger

## Long-term motivation

PHANTOM is motivated by a hypothetical setting in which conventional classical computational assumptions become unreliable. The project asks what no-cloning, information-theoretic quantum restrictions, and quantum pseudorandomness can contribute. It does not assert that quantum cryptography survives every model of P=NP.

## Separate tracks

| Track | Model | Assumption label | Permitted claim |
|---|---|---|---|
| Random-function strong game | f sampled uniformly; recipients receive full truth table after split | IDEALIZED-ORACLE / information-theoretic ensemble | A theorem in the stated game; not automatically an efficient scheme |
| Compact-key family | f_k from a keyed post-quantum PRF | QUANTUM-ASSUMPTION or CLASSICAL-ASSUMPTION, depending on construction | Efficient only if key generation/evaluation are efficient and the reduction is explicit |
| Pseudorandom-unitary construction | Keyed unitary family | QUANTUM-ASSUMPTION | Do not call this unconditional security |
| Numerical attack search | Finite n,t | NUMERICAL-EVIDENCE | A tested attack or certified finite-instance optimum, not asymptotic security |
| Information-theoretic theorem | Arbitrary channels/measurements under the stated finite-dimensional game | UNCONDITIONAL relative to the model | Only the exact theorem and model |
| OWF-based compiler comparison | Generic compiler using one-way functions | CLASSICAL-ASSUMPTION | Relevant multi-copy benchmark, not a MicroCrypt-only result |

## Labels required in every result

- UNCONDITIONAL: follows from the stated mathematical/physical model without computational hardness assumptions.
- QUANTUM-ASSUMPTION: uses an explicit quantum pseudorandomness or related assumption.
- CLASSICAL-ASSUMPTION: uses OWF, PRF, LWE, iO, or another classical computational assumption.
- IDEALIZED-ORACLE: uses a random oracle, random function, Haar unitary, or oracle model.
- NUMERICAL-EVIDENCE: finite-dimensional computational evidence only.
- CONJECTURE: unproved.

## Questions before using “post-P=NP” language

1. Does the construction rely on a classical OWF/PRF or a quantum pseudorandom object?
2. Is the quantum assumption known to be independent of classical P != NP-style assumptions?
3. What happens if the adversary is computationally unbounded but retains ordinary quantum mechanics?
4. Is the key revealed after the split, and does disclosure make the scheme trivial?
5. Are encryption and decryption efficient and succinct, or does the proof assume an exponentially long truth table?

No document may describe a construction as “post-P=NP secure” unless these questions are answered and the exact theorem supports it.
