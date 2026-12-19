# Literature map (initial, as of 19 December 2026)

This is a starting map, not a completed systematic review. Collaborators must inspect full definitions and theorem statements before accepting or rejecting novelty.

## 1. Core paper: cloning games and binary-phase states

**Alexander Poremba, Seyoon Ragavan, Vinod Vaikuntanathan, “Cloning Games, Black Holes and Cryptography,” ITCS 2026.**

- Proceedings: https://doi.org/10.4230/LIPIcs.ITCS.2026.109
- Full version: https://arxiv.org/abs/2411.04730
- Relevance: binary-phase cloning games and a multi-copy unclonable-encryption candidate; defines strong, oracle, and bounded-query models distinctly.
- Result: in the one-query oracle t-to-(t+1) binary-phase game, the value is at most exp(O(t log t)) * 2^-n. For constant t this is asymptotically optimal; for t=o(n/log n), it remains negligible.
- Gap relevant to PHANTOM: the proof is restricted to one oracle query per player. The authors identify polynomially growing t with polynomially many queries, or even disclosure of the secret description theta, as a stronger target.
- Caution: the paper also discusses strong-game techniques; the novelty audit must inspect the full text, not infer the gap from the abstract.

## 2. Unconditional uncloneable encryption for arbitrary messages

**Archishna Bhattacharyya, Anne Broadbent, Eric Culf, “Unconditional uncloneable encryption of arbitrary messages,” arXiv:2607.28561, v2 revised 6 December 2026.**

- https://arxiv.org/abs/2607.28561
- Relevance: a very recent unconditional construction for arbitrary-length classical messages in uncloneable encryption.
- Novelty boundary: closes the naive direction of merely extending one-bit or single-message uncloneable encryption to arbitrary message length. It does not by itself establish polynomial multi-copy strong security for this binary-phase family; compare exact schemes and games before making this distinction in a paper.

## 3. Compiler-based multi-copy security

**Alper Çakan, Vipul Goyal, Fuyuki Kitagawa, Ryo Nishimaki, Takashi Yamakawa, “Multi-Copy Security in Unclonable Cryptography,” ePrint 2025/1921; CRYPTO 2026.**

- https://eprint.iacr.org/2025/1921
- Relevance: a generic compiler for multi-copy security, with constructions including unclonable encryption under standard assumptions including one-way functions.
- Novelty boundary: multi-copy security as a broad goal is not new. PHANTOM must not claim to be the first multi-copy unclonable encryption. Its target is the specific binary-phase strong-game bound and its assumption profile, after a precise comparison of formal definitions.

## 4. Earlier foundational construction

**Anne Broadbent and Angela Lord, “Uncloneable Quantum Encryption via Oracles,” TQC 2020.**

- https://doi.org/10.4230/LIPIcs.TQC.2020.4
- Establishes the game-based uncloneable-encryption framework and oracle-based constructions. Read it for the exact key-reveal order and joint-decryption event.

## 5. Other nearby unconditional results

**“Uncloneable Encryption from Decoupling,” Nature Physics, 2026.** Record final bibliographic metadata and theorem details in the literature audit. It is an important nearby baseline, not evidence that all multi-copy binary-phase questions are resolved.

## 6. Required literature audit queries

Continue citation chasing through 19 December 2026 for strong cloning with classical description disclosure; multi-copy binary-phase cloning and binary subtypes; polynomial-query cloning for pseudorandom states/unitaries; identical pure-state copies versus independently sampled mixed-state ciphertexts; multi-challenge and compiler-based security; unconditional single-use versus multi-copy UE; and MicroCrypt assumptions.
