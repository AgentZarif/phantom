# Candidate attack: Hadamard sampling followed by maximum likelihood

**Status: DERIVED ATTACK FAMILY; RANDOM-FUNCTION OVERLAP CLAIM NOT YET PROVED.**

## Game assumptions

The challenger samples x uniformly and a Boolean function f, and gives t identical copies of |psi_x^f> to a splitter that does not know x or f. The splitter measures each copy in the fixed Hadamard basis before f is disclosed, then broadcasts the t outcomes to all t+1 recipients. After the split, every recipient receives the complete description of f and can perform unbounded classical computation. Recipients do not communicate after distribution.

This is an attack on the information-theoretic/full-description version. It is not yet a polynomial-time attack for a succinct key.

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

A deterministic common tie-breaker means all t+1 recipients output the same value. The joint-success probability of this attack is exactly the estimator's success probability; it is not multiplied by an independent-recipient factor.

Computing the complete Walsh spectrum and exhaustively evaluating all candidates costs O(n 2^n + t 2^n) classical time. This is exponential in n, so it is not a claimed efficient attack against a compact-key QPT scheme.

## Conditional error bound

For a nonzero shift delta, define

\[
\beta_f(\delta)=\sum_u\sqrt{q_f(u)q_f(u\oplus\delta)}
=\sum_u|\widehat g_f(u)\widehat g_f(u\oplus\delta)|.
\]

Under the true message x, a likelihood-ratio/Markov argument gives

\[
\Pr[L(x\oplus\delta)\ge L(x)\mid f]\le\beta_f(\delta)^t.
\]

A union bound over all wrong shifts gives

\[
\Pr[\widehat x\ne x\mid f]
\le\sum_{\delta\ne0}\beta_f(\delta)^t
\le(2^n-1)\beta_{\max}(f)^t.
\]

If an ensemble satisfies Pr_f[beta_max(f)>rho] <= eta for some rho<1, the attack's average failure probability is at most eta+(2^n-1)rho^t. This is conditional: proving a high-probability bound on beta_max is still necessary.

## Exact first-moment reduction

For any fixed nonzero delta, an invertible linear coordinate change reduces delta to e_1. Splitting the random sign truth table g_f into its two restrictions g_0(v)=g_f(0,v) and g_1(v)=g_f(1,v), the exact identity is

\[
\beta_f(\delta)=\operatorname{TV}(q_0,q_1),
\]

where q_0 and q_1 are their normalized Walsh-power spectra. For m=2^{n-1}, and independent Rademacher sums S_m,S'_m,

\[
\mathbb E_f[\beta_f(\delta)]
=\frac{1}{2m}\mathbb E|S_m^2-(S'_m)^2|
\longrightarrow\frac{2}{\pi}.
\]

The full derivation, including uniform-integrability justification, is in docs/theory/random-function-shift-overlap.md. This expectation is for one fixed shift, not the maximum over all 2^n-1 shifts.

## Finite-size experiments

The reproducible NumPy script is experiments/hadamard_sampling_attack.py. It records the median/95th percentile of beta_max, a fixed-shift overlap, the mean overlap across all nonzero shifts, and observed maximum-likelihood success rates.

Latest batches:
- n=4..8, 200 truth tables each, seed 20261219.
- n=9..10, 100 truth tables each, seed 20261219.
- n=10..12, 40 truth tables each, seed 20261220.
- n=13..14, 30 truth tables each, seed 20261221.
- n=10..14, 30 truth tables each, seed 20261222.
- n=15..17, 10 truth tables each, seed 20261223.

At n=15,16,17 the sample means of beta_max were approximately 0.647, 0.645, and 0.643. Across these small batches, all ML trials succeeded at t=2n for n=5 through n=17. Finite trials do not prove that the true failure probability is zero or establish an asymptotic statement. The random ensemble is a uniform truth table, not a compact-key PRF family.

Raw JSON files are under experiments/results/. To reproduce a batch, run:

\`\`\`bash
python experiments/hadamard_sampling_attack.py --n 4 5 6 7 8 --trials 200 --multipliers 1 2 3 --seed 20261219 --output experiments/results/reproduction.json
\`\`\`

## Critical limitations and next steps

1. Prove concentration of beta_max for a uniformly random Boolean truth table, or find a weaker average-case route that avoids a union bound.
2. Audit the exact strategy against all relevant prior strong-game attacks; generic measurement attacks are already known in related BB84/coset settings.
3. Determine whether a succinct keyed family permits efficient recovery. QPT pseudorandomness alone does not automatically make the complete unbounded classical spectrum behave like a random function's spectrum.
4. Preserve the distinction between a strong/full-description attack, an oracle attack, and a compact-key QPT attack.
