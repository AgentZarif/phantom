# Candidate attack: Hadamard sampling followed by maximum likelihood

**Status: DERIVED ATTACK FAMILY; RANDOM-FUNCTION OVERLAP CLAIM NOT YET PROVED.**

## Game assumptions

- The challenger samples x uniformly from {0,1}^n and a Boolean function f.
- The splitter receives t identical copies of |psi_x^f> but does not know x or f.
- The splitter may measure each copy in the fixed Hadamard basis before f is disclosed.
- It broadcasts the resulting t classical n-bit outcomes to all t+1 recipients.
- After the split, every recipient gets the complete description of f and can perform unbounded classical computation.
- There is no communication after distribution; all recipients use the same deterministic decoder on the shared transcript.

This is an attack on the information-theoretic/full-description version. It is not yet a polynomial-time attack for a succinct key.

## Exact measurement distribution

Write g_f(y)=(-1)^{f(y)} and define its normalized Walsh-Hadamard transform

\[
\widehat g_f(u)=2^{-n}\sum_{y\in\{0,1\}^n}g_f(y)(-1)^{u\cdot y},
\qquad q_f(u)=|\widehat g_f(u)|^2.
\]

Parseval gives sum_u q_f(u)=1. Measuring |psi_x^f>=U_f H^{tensor n}|x> in the Hadamard basis gives outcome z with

\[
\Pr[Z=z\mid x,f]=|\langle z|H^{\otimes n}|\psi_x^f\rangle|^2
=q_f(x\oplus z).
\]

Equivalently, each measurement output is Z=x XOR N where N is sampled from q_f. Conditional on x,f, measurements on the t separate copies are independent.

## Decoder after f is revealed

All recipients receive the same classical transcript z_1,...,z_t and the description f. They independently compute the same maximum-likelihood estimate

\[
\widehat x=\operatorname*{argmax}_{w\in\{0,1\}^n}
\prod_{j=1}^{t}q_f(z_j\oplus w).
\]

A deterministic common tie-breaking rule guarantees all recipients output the same estimate. Thus the all-recipient success probability of this attack equals the probability that this estimator identifies x; it is not multiplied by an additional independent-recipient factor.

The straightforward decoder requires the complete spectrum q_f and evaluates all candidate shifts. This takes O(n 2^n) classical work to compute q_f plus O(t 2^n) work for the likelihoods. It is exponential in n in general.

## Conditional error bound

For a nonzero shift delta, define the Bhattacharyya overlap

\[
\beta_f(\delta)=\sum_{u} \sqrt{q_f(u)q_f(u\oplus\delta)}
=\sum_u |\widehat g_f(u)\widehat g_f(u\oplus\delta)|.
\]

Under the true message x, the pairwise likelihood-ratio bound gives

\[
\Pr[L(x\oplus\delta)\ge L(x)\mid f]\le \beta_f(\delta)^t.
\]

A union bound therefore yields

\[
\Pr[\widehat x\ne x\mid f]
\le \sum_{\delta\ne0}\beta_f(\delta)^t
\le (2^n-1)\beta_{\max}(f)^t,
\]

where beta_max(f)=max_{delta != 0} beta_f(delta). Consequently, if beta_max(f) <= rho < 1 for all but a negligible fraction of sampled f, then t=O(n+log(1/epsilon)) copies suffice for this attack to recover x with probability at least 1-epsilon on those functions. This is a conditional statement; proving a uniform or high-probability bound on beta_max for the chosen function ensemble is the key mathematical obligation.

## Formal conditional attack lemma

Let D=2^n, let q be any probability distribution on F_2^n, and let the unknown message be x. Suppose the splitter's t Hadamard-basis measurements produce independent samples z_j=x XOR u_j, where u_j are independent with law q. All recipients receive the full transcript and a common side-information string from which they can compute q.

For each candidate w, define its likelihood

\[
L(w)=\prod_{j=1}^t q(z_j\oplus w).
\]

For a fixed nonzero delta, the likelihood-ratio argument gives

\[
\Pr[L(x\oplus\delta)\ge L(x)]
\le \left(\sum_u\sqrt{q(u)q(u\oplus\delta)}\right)^t.
\]

To see this, write z_j=x XOR u_j under the true message. On the event that the shifted likelihood is at least the true likelihood, its square-root likelihood ratio is at least one. Markov's inequality bounds the event by the expectation of that square-root ratio. Independence factors the expectation into t identical terms, each equal to the displayed Bhattacharyya overlap. A union bound over all 2^n-1 incorrect shifts gives

\[
\Pr[\widehat x\ne x]\le \sum_{\delta\ne0}\beta(\delta)^t
\le (2^n-1)\beta_{\max}^t.
\]

This lemma is valid for every fixed q; it does not assume that q is random. Its application to the binary-phase state follows from the exact Born-rule identity above. Zero-probability points are omitted from the likelihood ratio's support; the same expectation identity holds with the usual zero conventions.

**Consequence (conditional).** If a function ensemble has Pr_f[beta_max(f)>rho] <= eta, then the attack's average failure probability is at most

\[
\eta + (2^n-1)\rho^t.
\]

For any fixed rho<1, choosing

\[
t\ge \frac{n\ln 2+\ln(1/epsilon)}{-\ln\rho}
\]

makes the second term at most epsilon.

This is an attack lower bound on the cloning-game value, not an upper bound or a cryptographic security theorem.

## Initial finite-size evidence

A preliminary NumPy simulation on uniformly random truth tables shows the maximum nontrivial shift overlap decreasing toward approximately 0.64 as n increases, while maximum-likelihood decoding success rises rapidly when t is about 2n. These are finite-size observations, not an asymptotic theorem. The decoder is exponential.

## Reproducibility record

Three deterministic runs were executed with NumPy 2.3.5 and Python 3.13.5:

| n | Truth tables sampled | Median beta_max | 95th percentile beta_max | ML success at t=2n | ML success at t=3n |
|---:|---:|---:|---:|---:|---:|
| 4 | 200 | 0.9375 | 1.0000 | 0.655 | 0.710 |
| 5 | 200 | 0.7813 | 0.9375 | 0.900 | 0.975 |
| 6 | 200 | 0.7813 | 0.8361 | 0.950 | 1.000 |
| 7 | 200 | 0.7520 | 0.8000 | 0.985 | 1.000 |
| 8 | 200 | 0.7285 | 0.7599 | 0.965 | 1.000 |
| 9 | 100 | 0.7056 | 0.7334 | 0.960 | 1.000 |
| 10 | 100 | 0.6870 | 0.7046 | 0.980 | 1.000 |
| 11 | 40 | 0.6795 | 0.6880 | 1.000 | 1.000 |
| 12 | 40 | 0.6666 | 0.6741 | 1.000 | 1.000 |

The first two runs used seed 20261219, for n=4,...,8 and n=9,10 respectively. The third used seed 20261220 for n=10,11,12. Trial counts are too small to support asymptotic claims. In particular, success equal to 1 in a finite sample means no failures were observed in those trials, not that the true failure probability is zero.

Raw outputs:
- experiments/results/hadamard_sampling_attack_seed_20261219.json
- experiments/results/hadamard_sampling_attack_n9_n10_seed_20261219.json
- experiments/results/hadamard_sampling_attack_n10_n11_n12_seed_20261220.json

Re-run command:
python experiments/hadamard_sampling_attack.py --n 4 5 6 7 8 --trials 200 --multipliers 1 2 3 --seed 20261219 --output experiments/results/reproduction.json

## What is still missing

1. A high-probability theorem for beta_max(f) under the uniform random truth-table ensemble.
2. A proof or rigorous finite-size confidence interval for the observed approach toward 2/pi.
3. A full prior-art check for this exact measurement-and-ML strategy.
4. An analysis of keyed PRF families. Pseudorandomness against QPT distinguishers does not by itself imply that the entire exponential-size Fourier spectrum has the random-function distribution.
5. An efficient recipient-side decoding algorithm for a succinct keyed family. The current exhaustive ML decoder is exponential.
