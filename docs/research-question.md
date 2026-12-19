# Research question and theorem targets

## Research question

What is the strongest multi-copy unclonability guarantee that can hold for binary-phase ciphertext states when the encoding description is disclosed after splitting?

For a Boolean f:{0,1}^n->{0,1} and message x, define

\[
|\psi_x^f\rangle=2^{-n/2}\sum_y(-1)^{f(y)+x\cdot y}|y\rangle
=U_fH^{\otimes n}|x\rangle.
\]

The splitter receives t identical copies before f is disclosed, distributes information among t+1 recipients, and then all recipients learn f. They win if all independently recover x.

## Result now targeted by PHANTOM

For a uniformly random full truth table f, the Hadamard-sampling splitter measures each copy in the Hadamard basis and broadcasts the outcomes. Once f is disclosed, the recipients perform a common full-spectrum maximum-likelihood decoder.

The associated shift-overlap beta_f(delta) has an exact total-variation representation. Its expectation for each fixed nonzero delta tends to 2/pi. A Lipschitz estimate plus Hamming-cube isoperimetry gives a high-probability upper bound on the maximum overlap over all nonzero shifts. The proof draft in docs/theory/maximum-overlap-concentration.md concludes that O(n) copies suffice for joint recovery with probability 1-o(1).

This conclusion is restricted to an information-theoretic strong game with a uniformly random full truth-table description and unbounded recipient computation.

## The unresolved cryptographic question

The motivating construction in the literature uses succinct post-quantum pseudorandom functions. A PRF key is short, and a QPT recipient can evaluate the keyed function, but the present maximum-likelihood decoder requires an exponentially large Fourier spectrum and exhaustive search. QPT pseudorandomness does not imply that an exponential-time statistic has the random-function distribution.

The next question is therefore:

**Can the strong-game attack be made efficient for a succinct keyed family, or can one prove a QPT security bound despite full key disclosure?**

A useful result could be:
- an efficient decoder using polynomially many key evaluations;
- a reduction from decoding success to a specified computational assumption;
- a theorem separating unbounded truth-table disclosure from compact-key QPT disclosure;
- a new strong-game upper bound for an explicitly stated compact-key family;
- an attack or no-go result that rules out a proposed proof route.

## Separate models

1. Full truth-table model: recipients obtain all 2^n function values and may be unbounded. The current attack applies here.
2. Compact-key model: recipients obtain a seed k for f_k and are QPT. This remains open for PHANTOM.
3. Oracle model: recipients receive U_f and U_f^dagger query access. Every query budget and adaptivity rule must be explicit.

Never treat these models as equivalent.

## Formal strong t-to-(t+1) game

1. Sample x uniformly from {0,1}^n and f from a stated ensemble F_n.
2. Prepare t identical copies of |psi_x^f>.
3. A splitter, initially ignorant of x and f, applies an arbitrary channel and distributes outputs among t+1 isolated recipients.
4. After distribution, recipients receive the declared representation of f: full truth table, circuit, compact key, or oracle interface.
5. Recipients cannot communicate after distribution; each outputs x_i.
6. The joint win event is x_1=...=x_(t+1)=x.

Every result must specify who is computationally bounded, what representation of f is revealed, and whether the function description is succinct.

## Non-goals

- Claiming P=NP has been resolved.
- Claiming all cryptography survives P=NP.
- Claiming multi-copy unclonable cryptography is new.
- Treating ordinary state-cloning fidelity as equivalent to joint message recovery.
- Claiming the current exponential-time decoder breaks a QPT PRF construction.
