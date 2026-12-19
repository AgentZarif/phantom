# PHANTOM

**Strong multi-copy unclonability for binary-phase quantum encryption**

PHANTOM is a four-calendar-month research project (19 December 2026–19 April 2027) studying whether binary-phase quantum ciphertexts remain unclonable when a splitter receives several identical copies and recipients learn the full encoding description after the split.

The project investigates an explicit frontier identified by Poremba, Ragavan, and Vaikuntanathan, *Cloning Games, Black Holes and Cryptography* (ITCS 2026). Their binary-phase bound is proved in a restricted one-query oracle model. They distinguish this from the stronger setting in which recipients receive the full classical description and identify polynomially many copies/queries or disclosure of the secret description as an unresolved target. See [the paper](https://doi.org/10.4230/LIPIcs.ITCS.2026.109) and [the full version](https://arxiv.org/abs/2411.04730).

## Research question

For a Boolean function f : {0,1}^n -> {0,1} and message x in {0,1}^n, define

\[
|\psi_x^f\rangle = 2^{-n/2}\sum_{y\in\{0,1\}^n}
(-1)^{f(y)+\langle x,y\rangle}|y\rangle
= U_f H^{\otimes n}|x\rangle.
\]

The challenger samples x and f, gives a splitter t identical copies of this state, and withholds f until the splitter has irreversibly distributed its output among t+1 isolated recipients. All recipients then learn the full classical description of f (or, in a separately labelled efficient variant, the compact key defining f) and independently try to recover x.

**Can we prove a meaningful upper bound on the probability that all t+1 recipients recover x when t grows with n and recipients have the full description rather than only one oracle query? Or can we find an attack that disproves this candidate?**

## First attack candidate: Hadamard sampling + ML

A splitter can measure every copy in the fixed Hadamard basis before learning f, then broadcast the classical outcomes to all recipients. After f is disclosed, the recipients compute the Walsh power spectrum q_f and run the same maximum-likelihood decoder. The exact Born distribution and a conditional error bound are in [docs/attacks/hadamard-sampling-ml.md](docs/attacks/hadamard-sampling-ml.md).

Initial random-truth-table simulations through n=12 show high maximum-likelihood success at t around 2n and decreasing maximum nontrivial shift overlap. This is **not yet a proved asymptotic break**: a high-probability bound on the overlap remains open, the current decoder is exponential, and the random-truth-table ensemble is not the same as a compact-key PRF family.

See [issue #3](https://github.com/AgentZarif/phantom/issues/3) for the proof, red-team, reproducibility, and novelty-audit tasks.

## State of the art and novelty boundary

- The ITCS 2026 paper proves a bound of the form exp(O(t log t)) · 2^-n for its binary-phase t-to-(t+1) game when each recipient is restricted to one oracle query. For constant t this is asymptotically optimal; for t=o(n/log n) it remains negligible. This is not a theorem for arbitrary-query or strong/full-description recipients.
- *Unconditional uncloneable encryption of arbitrary messages* (v2 revised 6 December 2026) closes the naive arbitrary-message single-use direction. It does not by itself establish polynomial multi-copy strong security for this binary-phase family.
- *Multi-Copy Security in Unclonable Cryptography* (CRYPTO 2026) gives compiler-based multi-copy constructions under assumptions including one-way functions. PHANTOM must not claim to be the first multi-copy unclonable encryption.

See [docs/literature-map.md](docs/literature-map.md) and [docs/novelty-audit.md](docs/novelty-audit.md). The attack's prior-art audit remains open.

## Four-month success criteria

By 19 April 2027, aim to produce at least one of:
1. a rigorous attack lower bound in a specified strong-game regime;
2. a rigorous upper bound for a nontrivial regime;
3. an exact small-instance characterization and defensible structural conjecture;
4. a reduction or no-go theorem explaining why the one-query proof cannot extend by a natural route.

A negative result is valid. Small-size numerics alone are not an asymptotic security proof. This project is not claiming a new encryption scheme or an unconditional solution.

## Post-P=NP motivation

The long-term motivation is to study what quantum information-theoretic principles and quantum pseudorandomness might provide if conventional classical computational assumptions weaken. We do **not** claim quantum assumptions survive P=NP. Random-function, keyed-PRF, and pseudorandom-unitary models are separate tracks. Any classical one-way-function dependency must be labelled CLASSICAL-ASSUMPTION.

## Repository map

- docs/research-question.md — central question and theorem targets.
- docs/security-model.md — strong, oracle, bounded-query, and efficient variants.
- docs/literature-map.md — prior work and novelty boundary.
- docs/novelty-audit.md — collision checks and pivot criteria.
- docs/assumption-ledger.md — explicit computational assumptions.
- docs/experiment-plan.md — numerical methodology and attack search.
- docs/attacks/hadamard-sampling-ml.md — attack construction and conditional theorem.
- docs/roadmap.md — dated four-month schedule.
- agents/ — independent work packets for four collaborators.
- src/phantom/ and tests/ — tiny-instance reference implementation and tests.
- experiments/results/ — raw deterministic simulation outputs.

## Current status — 20 December 2026

**Research question formalized. Hadamard-sampling attack candidate derived and tested on small instances. Uniform overlap theorem, keyed-family analysis, and novelty audit remain open.**
