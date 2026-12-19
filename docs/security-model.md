# Security model

## Why the information model matters

Poremba, Ragavan, and Vaikuntanathan explicitly distinguish:
- **Strong cloning game:** Bob and Charlie receive theta in the clear.
- **Oracular cloning game:** recipients receive oracle access to U_theta and U_theta^dagger and may make a polynomial number of queries.
- **Bounded-query-oracular game:** recipients receive oracle access with an explicit adaptive query bound q.

These models are not interchangeable. In the binary-phase candidate, theta identifies a Boolean function f; a truth-table description, succinct seed, and phase-oracle interface have different information content and computational power.

## Strong t-to-(t+1) game

**Setup.** Sample x uniformly from {0,1}^n and f from a specified distribution F_n. Prepare t identical copies of |psi_x^f> = U_f H^{tensor n}|x>.

**Split.** A splitter, which has not received x or f, applies a CPTP channel to the t copies and distributes output registers among t+1 recipients. The splitter may establish entanglement among recipients before distribution. Whether the splitter may keep private side information must be fixed in the formal definition.

**Reveal.** After distribution is fixed, all recipients receive the complete classical description f (or a separately specified compact key k defining f_k).

**Guess.** Recipients perform local operations based on the revealed description. No communication is allowed after distribution. Each outputs x_i.

**Win.** All recipients must output the exact original message: x_1 = ... = x_(t+1) = x.

## Oracle and bounded-query variants

In the oracle variant, recipients do not learn f as a string. They may query U_f and U_f^dagger. Record the query budget separately for every recipient, whether queries may be adaptive, and whether access is coherent. The ITCS 2026 binary-phase theorem is a one-query result; it must not be described as a theorem for polynomially many queries or the strong game.

## Truth-table versus compact-key descriptions

- **Truth-table model:** recipients receive all 2^n function values. This is a mathematically clean strong game but generally not an efficient key-disclosure construction.
- **Compact-key model:** recipients receive a key k for f_k. Their computational power, key length, and security assumptions must be stated.
- **Circuit-description model:** recipients receive a classical circuit for f. This is not automatically the same as a PRF seed; state the distribution over circuits and its size.

## Efficient versus information-theoretic adversaries

Information-theoretic security optimizes over arbitrary finite-dimensional channels/measurements. Efficient security restricts the splitter and/or recipients to uniform QPT algorithms. State which parties are bounded. A computationally unbounded recipient given a compact key may have more capability than a QPT recipient given the same key.

## Mandatory parameters in every result

1. n: message length / number of qubits.
2. t: number of identical input ciphertext copies.
3. t+1: number of recipients.
4. Distribution of x and f (or key k).
5. What the splitter knows and when.
6. What each recipient learns and when.
7. Description type: truth table, circuit, key, or oracle.
8. Recipient query count and adaptivity, if an oracle is used.
9. Communication and retained side-information rules.
10. Computational restrictions on every party.
11. Joint-success event and exact winning probability.
12. Whether the result is analytic, certified numerical, heuristic, or conjectural.

## Common invalid inferences

- State-cloning fidelity bounds imply message-recovery bounds (not in general).
- An oracle theorem implies a full-description theorem.
- A one-query theorem implies a polynomial-query theorem.
- A truth-table theorem yields a succinct encryption scheme.
- A single-copy result yields multi-copy security.
- A compiler construction under one-way functions establishes a MicroCrypt-only construction.
- A small numerical optimum proves an asymptotic bound.
