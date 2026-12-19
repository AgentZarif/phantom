# Novelty audit and kill criteria

## Current research-gap statement

The proposed gap is **not** “multi-copy unclonable encryption has never been achieved.” That is false: compiler-based multi-copy constructions under classical computational assumptions exist.

The narrow question is whether the binary-phase candidate from Poremba–Ragavan–Vaikuntanathan admits a strong multi-copy joint-recovery bound when recipients have the full encoding description (or compact key) after the split, and t may grow beyond the proven one-query regime.

The core paper explicitly distinguishes strong games (theta is given in the clear), oracle games, and bounded-query games. Its principal binary-phase theorem is in the one-query oracle model. The authors identify polynomially many copies/queries or clear secret-key disclosure as a stronger target. This is our starting point, not our claimed contribution.

## Claims we must not make

1. “We invented unclonable encryption.”
2. “We are the first to make unclonable encryption multi-copy secure.”
3. “No one has studied strong cloning games.”
4. “One-query oracle security implies strong security.”
5. “Unconditional arbitrary-message single-use encryption is open.”
6. “This survives P=NP.”

## Prior-art collision checks

Before making a novelty statement, verify:
- whether the binary-phase family has a strong-game theorem for t=1 or any fixed t;
- whether follow-up results after ITCS 2026 handle polynomial query budgets;
- whether the 2026 compiler-based multi-copy UE meets the exact same joint-success game or a distinct transformed game;
- whether the arbitrary-message unconditional construction has a multi-copy theorem in its current version;
- whether the encoding family and state distribution in a proposed attack match the target theorem.

## Kill criteria

Pivot if a prior result proves the same strong-game bound for the same ensemble and adversary class; if a simple attack breaks the intended polynomial regime; if the compact-key model depends on classical assumptions and no separate quantum-information question remains; or if only unverified finite-size patterns are obtainable.

## Acceptable outcomes

A negative attack, impossibility/no-go theorem for a natural proof strategy, exact small-case solution, or restricted strong-game theorem can be useful if precise and new.
