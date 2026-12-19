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

For each fixed nonzero delta, a linear change of coordinates over F_2^n sends delta to e_1 and only permutes Walsh labels. Write y=(b,v), and let g_0(v)=g(0,v), g_1(v)=g(1,v). Let q_0,q_1 be their normalized Walsh-power spectra on n-1 bits. Then
\[
\boxed{\beta_g(delta)=\frac12\|q_0-q_1\|_1=\operatorname{TV}(q_0,q_1).}
\]

For delta=e_1,
\[
\widehat g(0,v)=\tfrac12(\widehat g_0(v)+\widehat g_1(v)),\quad
\widehat g(1,v)=\tfrac12(\widehat g_0(v)-\widehat g_1(v)).
\]
The two summands paired by the shift have equal absolute product, so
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
\tfrac12\mathbb E|Z^2-(Z')^2|=\mathbb E|A B|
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

## Lemma 4: fixed-shift concentration by bounded differences

Let M_m be a median of beta on the uniform sign cube of dimension N=2m, and let A={x: beta(x)<=M_m}. Thus Pr[X in A]>=1/2. Define D(X)=d_H(X,A), the Hamming distance from X to A. Changing one coordinate changes D by at most one. McDiarmid's bounded-differences inequality therefore gives
\[
\Pr[D-\mathbb E D\ge r]\le e^{-2r^2/N},\qquad
\Pr[D-\mathbb E D\le-r]\le e^{-2r^2/N}.
\]

Since D=0 whenever X is in A, we have Pr[D=0]>=1/2. Applying the lower-tail inequality with r=E D gives
\[
\frac12\le \Pr[D-\mathbb E D\le-\mathbb E D]
\le e^{-2(\mathbb E D)^2/N},
\]
so E D<=sqrt(N ln(2)/2)=sqrt(m ln(2)).

If beta(X)>M_m+epsilon, then for every Y in A the Lipschitz estimate gives
\[
\epsilon<|\beta(X)-\beta(Y)|\le L\|X-Y\|_2
=2L\sqrt{d_H(X,Y)}.
\]
Consequently
\[
D(X)>\frac{\epsilon^2}{4L^2}=\frac{\epsilon^2m}{8}.
\]

For fixed epsilon>0 and sufficiently large m, this threshold is at least 2 E D. The upper-tail inequality then yields
\[
\Pr[\beta>M_m+\epsilon]
\le\Pr[D>\epsilon^2m/8]
\le\exp(-m\epsilon^4/256).
\]
The lower tail follows by applying the same argument to the median upper level set A'={beta>=M_m}. Hence, for every fixed epsilon>0 and all sufficiently large m,
\[
\boxed{\Pr[|\beta-M_m|>\epsilon]\le2\exp(-m\epsilon^4/256).}
\]
Integrating this tail above its validity threshold (which is O(m^{-1/4})) and using the trivial bound one below that threshold gives E|beta-M_m|=O(m^{-1/4}). Thus |E beta-M_m|=O(m^{-1/4}); Lemma 2 implies M_m->2/pi.

## Theorem: maximum overlap is bounded away from one with high probability

Fix any rho>2/pi. Let Delta=rho-2/pi. For all sufficiently large n, M_m<=2/pi+Delta/2, so
\[
\Pr_g[\beta_g(delta)>rho]\le
\exp(-m\Delta^4/4096)
\]
for every fixed nonzero delta. Every nonzero delta has the same distribution under a uniform random truth table. A union bound, which does not require independence between shifts, yields
\[
\boxed{\Pr_g[\beta_{\max}(g)>rho]\le(2^n-1)\exp(-\Delta^4 2^{n-1}/4096)=o(1).}
\]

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
- The proof uses McDiarmid's bounded-differences inequality and the exact Walsh-spectrum identity; independent mathematical review and a full prior-art comparison remain mandatory.
- Bent functions can have beta_max=1, so the high-probability conclusion is ensemble-specific, not deterministic for every f.

## References

- Colin McDiarmid, “On the method of bounded differences,” in *Surveys in Combinatorics* (1989).
- The Hamming-cube bounded-differences inequality follows by applying McDiarmid to the Hamming distance from a set.
