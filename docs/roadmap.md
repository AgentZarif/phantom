# Four-month research roadmap

**Window:** 19 December 2026 – 19 April 2027. This is four calendar months. Work occurs during active collaboration sessions; the repository does not assume unattended background work.

## Phase 1 — Lock the question (19 Dec 2026 – 2 Jan 2027)

- Complete the literature and definition audit through 19 December 2026.
- Compare strong, oracle, and bounded-query games line by line with the ITCS 2026 paper.
- Freeze notation, distributions, party knowledge, and joint-success event.
- Ask all four independent collaborators to challenge the novelty claim.

**Gate A:** written novelty verdict and one agreed formal game.

## Phase 2 — Establish baselines (3 Jan – 23 Jan 2027)

- Re-derive the binary-phase encoding and honest decoder.
- Reproduce the trivial baseline and one-query theorem's statement/parameter regime.
- Implement tested tiny-instance state preparation and explicit attacks.
- Produce the first red-team report.

**Gate B:** tests pass; no confusion between oracle and full-description models; baseline independently checked.

## Phase 3 — Attack search and finite cases (24 Jan – 20 Feb 2027)

- Study t=1,2 and smallest feasible n in the strong model.
- Search measurement, cloning, and collective-information attacks.
- Derive a correct Choi/SDP formulation where possible; report nonconvexity.
- Check whether compact-key/QPT and full-truth-table models diverge.

**Gate C:** an explicit attack, certified finite-instance result, or documented explanation why the numerical route is inadequate.

## Phase 4 — Main theorem attempt (21 Feb – 20 Mar 2027)

- Try to extend one-query proof techniques to q>1 or full-description recipients.
- Identify whether binary subtypes, decoupling, monogamy, or another operator inequality handles the stronger model.
- Prove a restricted theorem or isolate a precise obstruction.
- Maintain a dependency graph of every lemma and assumption.

**Gate D:** complete proof of a restricted result or clearly stated failed proof strategy with a counterexample/obstruction.

## Phase 5 — Generalize and red-team (21 Mar – 5 Apr 2027)

- Generalize only where supported: larger t, polynomial query budgets, or a compact-key instantiation.
- Have one collaborator audit the proof and another rerun code from a clean environment.
- Re-check all literature and preprints released during the project.

**Gate E:** independent mathematical and computational review.

## Phase 6 — Write and release (6 Apr – 19 Apr 2027)

- Prepare a research note with exact claims, assumptions, limitations, and related work.
- Re-run experiments and archive raw outputs.
- Decide whether the outcome merits a preprint, technical report, or internal negative-result note.
- Tag a reproducible release only after review.

## Division of labour

1. Literature auditor: prior-art and definition collisions.
2. Theory researcher: strong-game formalization and proof attempt.
3. Computational researcher: state simulator and finite-instance attack search.
4. Red team: explicit key-aware attacks and independent challenge to all claims.
5. Lead integrator: research architecture, integration, review, and final writing.

## Stop/pivot conditions

Pivot immediately if a prior result settles the exact model, if a simple attack breaks the target, or if no valid theorem can be stated under the intended assumption profile. Negative results are retained and documented.
