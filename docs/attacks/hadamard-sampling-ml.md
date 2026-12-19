# Candidate attack: Hadamard sampling followed by maximum likelihood

**Status: attack and asymptotic proof draft for the uniform full-truth-table strong game; independent review required.**

## Game assumptions

The challenger samples x uniformly and a Boolean function f, and gives t identical copies of |psi_x^f> to a splitter that does not know x or f. The splitter measures each copy in the fixed Hadamard basis before f is disclosed, then broadcasts the t outcomes to all t+1 recipients. After the split, every recipient receives the complete truth-table description of f and may perform unbounded classical computation. Recipients do not communicate after distribution.

This is not yet an efficient attack for a succinct key.

## Exact measurement distribution

Write g_f(y)=(-1)^f(y) and define

\[
\widehat g_f(u)=2^{-n}\sum_y g_f(y)(-1)^{u\cdot y},
\qquad q_f(u)=|\widehat g_f(u)|^2.
\]

Parseval gives sum_u q_f(u)=1. Measuring |psi_x^f>=U_f H^{tensor n}|x> in the Hadamard basis gives

\[
\Pr[Z=z\mid x,f]=|\langle z|H^{\otimes n}|\psi_x^f\rangle|^2
=q_f(x\oplus z).
\]

Thus Z=x XOR N with N sampled from q_f, independently across copies conditional on x,f.

## Post-disclosure decoder

All recipients receive the same transcript z_1,...,z_t and f. They compute the same maximum-likelihood estimate

\[
\widehat x=\operatorname*{argmax}_{w\in\{0,1\}^n}
\prod_{j=1}^{t}q_f(z_j\oplus w).
\]

A deterministic common tie-breaker means all t+1 recipients output the same value. The joint-success probability of this attack is exactly the estimator's success probability.

Computing the complete Walsh spectrum and exhaustively evaluating all candidates costs O(n 2^n + t 2^n) classical time. This is exponential in n.

## Conditional error bound

For nonzero delta define

\[
\beta_f(delta)=\sum_u\sqrt{q_f(u)q_f(u\oplus delta)}
=\sum_u|\widehat g_f(u)\widehat g_f(u\oplus delta)|.
\]

A likelihood-ratio/Markov argument gives
\[
\Pr[L(x\oplus delta)\ge L(x)\mid f]\le\beta_f(delta)^t.
\]
The union bound gives
\[
\Pr[\widehat x\ne x\mid f]\le
\sum_{delta\ne0}\beta_f(delta)^t
\le(2^n-1)\beta_{\max}(f)^t.
\]

## Random truth-table analysis

For any fixed nonzero delta, an invertible coordinate change reduces delta to e_1. The overlap is exactly the total variation distance between the Walsh-power spectra of the two restrictions of g_f to the two cosets of the corresponding hyperplane.

If m=2^{n-1} and S_m,S'_m are independent Rademacher sums,
\[
\mathbb E_f[\beta_f(delta)]
=\frac{1}{2m}\mathbb E|S_m^2-(S'_m)^2|
\longrightarrow\frac2\pi.
\]

The overlap is Euclidean-Lipschitz on the 2m-bit sign cube with constant sqrt(2/m). Hamming-cube concentration then yields a fixed-shift tail exp(-Omega(m epsilon^4)); a union bound over all nonzero shifts shows beta_max <=rho with probability 1-o(1) for every fixed rho>2/pi. See docs/theory/maximum-overlap-concentration.md for the complete proof draft.

Consequently, for any fixed rho>2/pi, average failure is at most
\[
\Pr[\beta_{\max}>rho]+(2^n-1)rho^t.
\]
Taking t=Cn with C>ln(2)/(-ln(rho)) makes both terms tend to zero. This gives an attack on the information-theoretic strong game for a uniform full truth table.

## Scope limitations

- The truth-table description contains 2^n bits.
- Recipient-side spectrum computation and exhaustive ML are exponential.
- This is not an efficient attack on a succinct post-quantum PRF key against QPT recipients.
- QPT pseudorandomness does not imply the exponential-time spectrum statistic is random-function-like.
- Bent functions can have beta_max=1; this is an average-case random-function theorem, not a worst-case theorem.
- The attack strategy and proof must still be checked against the literature, including generic BB84/coset measure-and-broadcast attacks.

## Reproducibility

Run:
\`\`\`bash
python experiments/hadamard_sampling_attack.py --n 4 5 6 7 8 --trials 200 --multipliers 1 2 3 --seed 20261219 --output experiments/results/reproduction.json
\`\`\`
Raw JSON results are in experiments/results/. The n=15..17 batch has 10 trials per size and is not inferential evidence.
