# Maximum shift-overlap concentration and the Hadamard-sampling attack

**Status: complete proof draft; independent review and novelty audit required.**

## Setup

Let d=2^n and m=d/2. Let g:{0,1}^n->{-1,+1} be a uniformly random sign truth table. Define

\[
\widehat g(u)=d^{-1}\sum_y g(y)(-1)^{u\cdot y},\qquad q_g(u)=\widehat g(u)^2,
\]

and, for delta != 0,

\[
\beta_g(delta)=\sum_u\sqrt{q_g(u)q_g(u\oplus delta)}.
\]

The Hadamard-sampling attack has conditional error at most
\[
(2^n-1)\beta_{\max}(g)^t,\qquad
\beta_{\max}(g)=\max_{delta\ne0}\beta_g(delta).
\]

## Lemma 1: exact restriction-spectrum identity

For each fixed nonzero delta, an invertible linear change of coordinates over F_2^n sends delta to e_1 and only permutes Walsh labels. Write y=(b,v), and let g_0(v)=g(0,v), g_1(v)=g(1,v). Let q_0,q_1 be their normalized Walsh-power spectra on n-1 bits. Then

\[
\boxed{\beta_g(delta)=\frac12\|q_0-q_1\|_1=\operatorname{TV}(q_0,q_1).}
\]

For delta=e_1,
\[
\widehat g(0,v)=\tfrac12(\widehat g_0(v)+\widehat g_1(v)),\quad
\widehat g(1,v)=\tfrac12(\widehat g_0(v)-\widehat g_1(v)).
\]
The two terms paired by the shift have equal absolute product, so
\[
\beta_g(e_1)=2\sum_v|\widehat g(0,v)\widehat g(1,v)|
=\tfrac12\sum_v|\widehat g_0(v)^2-\widehat g_1(v)^2|.
\]
Parseval makes q_0,q_1 probability distributions. The coordinate change handles every nonzero delta.

## Lemma 2: first moment

Let S_m,S'_m be independent sums of m independent Rademacher signs. For every fixed nonzero delta,
\[
\mathbb E_g\beta_g(delta)=\frac{1}{2m}\mathbb E|S_m^2-(S'_m)^2|\longrightarrow\frac2\pi.
\]

Indeed, the two restrictions in Lemma 1 are independent uniform sign vectors. Each fixed Walsh coefficient is distributed as S_m/m, and symmetry over the m coefficients gives the exact formula. The multivariate CLT gives (S_m/sqrt(m),S'_m/sqrt(m)) -> (Z,Z') for independent standard normals. The fourth moments 3-2/m are bounded, so the absolute difference of squares is uniformly integrable. Finally,
\[
\tfrac12\mathbb E|Z^2-(Z')^2|=\mathbb E|AB|
=(\sqrt{2/\pi})^2=2/\pi,
\]
where A=(Z+Z')/sqrt(2), B=(Z-Z')/sqrt(2) are independent standard normals.

## Lemma 3: Euclidean Lipschitz bound

For delta=e_1, let s,t in {−1,+1}^m be the two restrictions. Let W be the unnormalized m-by-m Walsh matrix, so W^T W=mI. Put a=Ws/m and b=Wt/m. Then ||a||_2=||b||_2=1 and
\[
\beta(s,t)=\tfrac12\sum_v|a_v^2-b_v^2|.
\]

For another sign pair (s',t'), let a'=Ws'/m and b'=Wt'/m. By Cauchy–Schwarz,
\[
\begin{aligned}
|\beta(s,t)-\beta(s',t')|
&\le\tfrac12\|a-a'\|_2\|a+a'\|_2
+\tfrac12\|b-b'\|_2\|b+b'\|_2\\
&\le\|a-a'\|_2+\|b-b'\|_2\\
&\le\frac{1}{\sqrt m}(\|s-s'\|_2+\|t-t'\|_2)\\
&\le\sqrt{\frac2m}\,\|(s,t)-(s',t')\|_2.
\end{aligned}
\]
Thus beta is L-Lipschitz on the 2m-dimensional sign cube in Euclidean distance with L=sqrt(2/m).

## Lemma 4: fixed-shift concentration from Hamming-cube isoperimetry

Let M_m be a median of beta. The Hamming-cube concentration consequence of Harper's vertex-isoperimetric inequality states that for a subset A of the N-dimensional cube with uniform measure at least 1/2,
\[
\Pr[d_H(X,A)\ge r]\le \exp(-2r^2/N)
\]
(up to harmless integer-rounding at the boundary). Apply this with N=2m and A={beta<=M_m}. If beta(s,t)>M_m+epsilon, its Euclidean distance from every point of A is at least epsilon/L. Since Euclidean distance between sign vectors is 2 sqrt(d_H),
\[
d_H((s,t),A)\ge\frac{\epsilon^2}{4L^2}=\frac{\epsilon^2m}{8}.
\]
The same argument for the lower tail uses A'={beta>=M_m}. Consequently, for fixed epsilon>0 and sufficiently large m,
\[
\Pr[|\beta-M_m|>\epsilon]\le 2\exp(-m\epsilon^4/64).
\]
Integrating this tail gives
\[
|\mathbb E\beta-M_m|\le\mathbb E|\beta-M_m|=O(m^{-1/4}).
\]
Together with Lemma 2, the median also converges to 2/pi.

## Theorem: maximum overlap is bounded away from one with high probability

Fix any rho>2/pi. For all sufficiently large n, the preceding lemmas imply
\[
\Pr_g[\beta_g(delta)>rho]\le
\exp(-c_{rho}m)
\]
for every fixed nonzero delta, where c_rho>0 is independent of n. Every nonzero delta has the same distribution under a uniform random truth table. A union bound, which does not require independence between shifts, yields
\[
\boxed{\Pr_g[\beta_{\max}(g)>rho]\le(2^n-1)\exp(-c_{rho}2^{n-1})=o(1).}
\]
For example, the displayed constants above allow c_rho=(rho-2/pi)^4/1024 after increasing the lower threshold on n; any smaller positive constant is also valid.

## Corollary: a strong-game attack with a linear number of copies

The splitting map measures all t ciphertext copies in the Hadamard basis before learning f, then broadcasts the classical outcomes to all t+1 recipients. After f is revealed, all recipients independently compute the same full-spectrum maximum-likelihood estimate. They therefore all output the same guess.

For every fixed rho>2/pi, the average failure probability is bounded by
\[
\Pr[\beta_{\max}>rho]+(2^n-1)rho^t.
\]
Choose t=ceil(Cn) for any C>ln(2)/(-ln(rho)). Both terms tend to zero. Thus, in the information-theoretic strong game with a uniformly random full truth-table description revealed after splitting, the recipients recover x jointly with probability 1-o(1) using O(n) identical ciphertext copies.

## Scope and limitations

- This refutes strong-game security for the uniform random-truth-table ensemble when recipients receive the full description and may perform unbounded post-processing.
- The function description has 2^n bits and the exact ML decoder takes exponential time. This does **not** break a succinct post-quantum PRF-key instantiation against QPT recipients.
- Pseudorandomness against QPT distinguishers does not imply that the above exponential-time statistic has the random-function distribution.
- The proof uses a standard Harper/Hamming-cube concentration inequality plus the exact Walsh-spectrum identity; independent mathematical review and a full prior-art comparison remain mandatory.
- Bent functions can have beta_max=1, so the high-probability conclusion is ensemble-specific, not deterministic for every f.

## References for the concentration step

- L. H. Harper, “Optimal numberings and isoperimetric problems on graphs,” *Journal of Combinatorial Theory* 1 (1966), 385–393.
- Jan Vondrák / Yuval Wigderson, lecture notes on concentration of measure, Section 18.1, deriving Hamming-cube concentration from Harper's vertex-isoperimetric inequality.
