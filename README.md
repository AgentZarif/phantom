# PHANTOM

**Strong multi-copy unclonability for binary-phase quantum encryption**

Research window: 19 December 2026 – 19 April 2027.

PHANTOM investigates the strong multi-copy cloning game for binary-phase quantum ciphertexts, especially what happens when the full encoding description is disclosed after a splitter has distributed the ciphertext copies.

## Current result: strong-game attack proof draft

For a uniformly random Boolean truth table f, a splitter can measure each of t identical ciphertexts in the Hadamard basis before learning f, then broadcast the classical outcomes to all t+1 recipients. After f is disclosed, all recipients run the same maximum-likelihood decoder.

The exact measurement distribution is a translated Walsh-power spectrum. A fixed-shift overlap has expectation tending to 2/pi. A Lipschitz estimate plus Hamming-cube isoperimetry gives exponential concentration for each shift; a union bound controls the maximum over all nonzero shifts. The resulting proof draft shows that O(n) copies suffice for joint recovery with probability 1-o(1) in the information-theoretic strong game for the uniform full-truth-table ensemble.

**This is not a break of a compact-key post-quantum PRF scheme against QPT adversaries.** The truth-table description has 2^n bits and the current maximum-likelihood decoder takes exponential time. The next research frontier is to determine whether an efficient keyed instantiation admits an efficient decoder or whether a meaningful QPT security theorem can be proved.

See:
- [The full concentration and attack proof draft](docs/theory/maximum-overlap-concentration.md)
- [The underlying fixed-shift first-moment calculation](docs/theory/random-function-shift-overlap.md)
- [Attack description and experiments](docs/attacks/hadamard-sampling-ml.md)
- [Issue #3: independent attack validation](https://github.com/AgentZarif/phantom/issues/3)
- [Issue #4: proof audit](https://github.com/AgentZarif/phantom/issues/4)

## Mathematical model

For x in {0,1}^n and Boolean f, define

\[
|\psi_x^f\rangle=2^{-n/2}\sum_{y\in\{0,1\}^n}
(-1)^{f(y)+x\cdot y}|y\rangle
=U_f H^{\otimes n}|x\rangle.
\]

The splitter receives t identical copies and does not know x or f. It must distribute information before recipients receive f. All t+1 recipients win if they independently output the original x.

The project keeps these models separate:
- Full truth-table disclosure with unbounded post-processing.
- Compact-key disclosure with QPT recipients.
- Oracle access with explicit query budgets.

They are not interchangeable.

## Four-month success criteria

By 19 April 2027, aim to produce at least one of:
1. an independently audited strong-game attack theorem;
2. an efficient compact-key attack or a rigorous obstruction to one;
3. a QPT upper bound under explicit assumptions;
4. a precise separation between information-theoretic full-description security and compact-key computational security.

Negative results are acceptable. Simulations do not prove asymptotic security.

## Prior-art boundary

Multi-copy unclonable cryptography is already established in other models, including compiler-based constructions under computational assumptions. The core binary-phase cloning-games paper also discusses measure-and-broadcast attacks against BB84 and coset-state candidates. PHANTOM does not claim to invent unclonable encryption or the first multi-copy construction. Our narrow focus is the Hadamard-sampling likelihood attack on the binary-phase family and the boundary between unbounded full-description adversaries and compact-key QPT adversaries.

## Post-P=NP motivation

The long-term motivation is to understand whether quantum-information constraints can support useful cryptographic capabilities when classical computational assumptions weaken. We do not claim quantum assumptions automatically survive P=NP. Every construction must state whether it relies on an unconditional information-theoretic property, a quantum assumption, an idealized random-function model, or a classical computational assumption.

## Repository map

- docs/research-question.md — current formal research question.
- docs/security-model.md — strong, oracle, bounded-query, and efficient variants.
- docs/literature-map.md — prior work.
- docs/novelty-audit.md — collision checks and pivot criteria.
- docs/assumption-ledger.md — explicit assumptions.
- docs/experiment-plan.md — computational methodology.
- docs/theory/ — mathematical derivations and theorem drafts.
- docs/attacks/ — attack models and limitations.
- agents/ — independent collaborator work packets.
- src/phantom/ and tests/ — CPU reference implementation.
- experiments/results/ — deterministic raw data.

**Status:** attack and concentration proof draft committed; external theorem review and compact-key analysis remain open.
