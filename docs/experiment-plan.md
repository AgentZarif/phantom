# Computational experiment plan

## Purpose and limits

Build a CPU-only finite-dimensional laboratory to falsify conjectures, test explicit splitting channels, and validate algebra. It cannot establish asymptotic cryptographic security by itself.

## Stage 0: state preparation and honest decoding

For tiny n, implement:
- H tensor n;
- the phase oracle U_f for a supplied Boolean function;
- |psi_x^f> = U_f H tensor n |x>;
- honest decoding H tensor n U_f^dagger;
- checks for normalization, orthogonality over x at fixed f, and exact decoding.

Dense state vectors scale as 2^n; dense channel/Choi objects scale much faster. Implementations must reject invalid input and document memory costs.

## Stage 1: explicit lower-bound attacks

Implement and report attacks before attempting global optimization:
- Pass-through baseline: forward the t inputs to t recipients and let the last recipient guess; success 2^-n.
- Measure-and-prepare: measure selected copies/bases and distribute classical outcomes.
- Split-and-recover: standard approximate cloning channels for tiny dimensions, followed by the revealed-description decoder.
- Collective measurements: candidate joint measurements by the splitter on the t input copies, followed by classical information distribution.
- Description-dependent recipient measurements: optimize recipient decoders after the description is revealed; the splitter itself must not know f.

For each attack, record exactly which information the splitter sees and the distribution of f.

## Stage 2: finite-instance optimization

Potential tools include Choi representations of CPTP maps and semidefinite optimization. First derive a correct convex formulation on paper. The joint optimization over a splitting channel and several recipient measurements may be nonconvex if treated naively; do not call a see-saw optimum globally optimal.

A finite-instance result can be labelled CERTIFIED-NUMERICAL only if primal/dual certificates, solver residuals, precision, and independent verification support the claimed bound. Otherwise label it HEURISTIC.

## Stage 3: query-model experiments

Keep query models distinct. For oracle experiments specify:
- whether the oracle acts coherently;
- whether inverse queries count separately;
- per-recipient query budget q;
- adaptive versus non-adaptive queries;
- whether recipients may choose queries using the post-split state.

Do not simulate full f disclosure by one oracle query.

## Reproducibility requirements

Each experiment must include a deterministic configuration and random seed; raw machine-readable output; dependency versions and run command; exact parameters n,t,q and function ensemble; solver name/tolerances/residuals if applicable; and interpretation plus limitations.

## Hardware

Assume CPU-only, 4 GB-class memory. Use small n, sparse structures, symmetry reductions, or analytic bounds. No paid compute or quantum hardware is required for the first four months.
