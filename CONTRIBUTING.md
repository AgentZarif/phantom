# Contributing to PHANTOM

## Branches and reviews

Use one branch per work packet:
- agent/literature-audit
- agent/theory
- agent/computation
- agent/red-team

Open pull requests into main. Do not force-push to main. Avoid overlapping edits and coordinate through issues. The lead integrator reviews all claims; contributors must not approve their own theorem.

## Required pull-request contents

1. Exact claim and status label: THEOREM, COUNTEREXAMPLE, CERTIFIED-NUMERICAL, HEURISTIC, CONJECTURE, or OPEN.
2. Exact game model: strong/full-description, oracle, bounded-query, or compact-key.
3. All assumptions, quantifiers, parameters, and the joint-success event.
4. Reproduction instructions, tests, raw data, and environment versions where relevant.
5. What would falsify the claim and what prior work it depends on.

## Research integrity

- Keep negative results and failed approaches.
- Never fabricate citations, proofs, benchmark outputs, or solver certificates.
- Do not claim a proof from finite-size numerics.
- Distinguish a bound for restricted attack classes from a bound over all allowed strategies.
- Do not use “post-P=NP secure” without an explicit assumption audit.
