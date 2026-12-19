# Random-function shift overlap: exact reduction and first moment

## Definitions

Let d=2^n and let g:{0,1}^n->{-1,+1} be uniform over all sign truth tables. Define the normalized Walsh transform

\[
\widehat g(u)=d^{-1}\sum_y g(y)(-1)^{u\cdot y},
\qquad q_g(u)=|\widehat g(u)|^2.
\]

For nonzero delta, define

\[
\beta_g(delta)=\sum_u\sqrt{q_g(u)q_g(u\oplus delta)}
=\sum_u|\widehat g(u)\widehat g(u\oplus delta)|.
\]

## Lemma 1: coset total-variation identity

For any fixed nonzero delta, an invertible linear change of input coordinates and the corresponding permutation of Walsh labels reduce the calculation to delta=e_1. Write y=(b,v), b in {0,1}, and let g_b(v)=g(b,v). Let q_b be the normalized Walsh-power distribution of g_b on n-1 bits. Then

\[
\boxed{\beta_g(delta)=\operatorname{TV}(q_0,q_1)}.
\]

**Proof.** It suffices to take delta=e_1. Splitting the Walsh sum over b gives

\[
\widehat g(0,v)=\tfrac12(\widehat g_0(v)+\widehat g_1(v)),\quad
\widehat g(1,v)=\tfrac12(\widehat g_0(v)-\widehat g_1(v)).
\]

The two terms in the overlap corresponding to (0,v) and (1,v) are equal, hence

\[
\begin{aligned}
\beta_g(e_1)
&=2\sum_v|\widehat g(0,v)\widehat g(1,v)|\\
&=\tfrac12\sum_v|\widehat g_0(v)^2-\widehat g_1(v)^2|\\
&=\tfrac12\sum_v|q_0(v)-q_1(v)|.
\end{aligned}
\]

Parseval makes q_0,q_1 probability distributions, so the final expression is their total-variation distance. A coordinate change handles every nonzero delta. □

## Lemma 2: exact first-moment formula

Let m=2^{n-1} and let S_m,S'_m be independent sums of m independent uniform Rademacher variables. For every fixed nonzero delta,

\[
\boxed{\mathbb E_g\beta_g(delta)=\frac{1}{2m}\mathbb E|S_m^2-(S'_m)^2|.}
\]

**Proof.** By Lemma 1, q_0 and q_1 are the Walsh-power distributions of two independent uniform sign functions on m inputs. For any fixed Walsh label v, its unnormalized Walsh coefficient in either restriction is distributed as S_m. Thus q_0(v),q_1(v) have respective marginal laws S_m^2/m^2 and (S'_m)^2/m^2. By symmetry over the m Walsh labels,

\[
\begin{aligned}
\mathbb E\operatorname{TV}(q_0,q_1)
&=\frac12m\,\mathbb E\left|\frac{S_m^2}{m^2}-\frac{(S'_m)^2}{m^2}\right|\\
&=\frac{1}{2m}\mathbb E|S_m^2-(S'_m)^2|.
\end{aligned}
\]

## Corollary: fixed-shift expectation tends to 2/pi

The central limit theorem gives (S_m/sqrt(m),S'_m/sqrt(m)) converging jointly to independent standard normals (Z,Z'). The fourth moment of a normalized Rademacher sum is 3-2/m, so the second moments of the absolute differences of squares are uniformly bounded. This implies uniform integrability. Therefore

\[
\lim_{n\to\infty}\mathbb E_g\beta_g(delta)
=\tfrac12\mathbb E|Z^2-(Z')^2|=\frac{2}{\pi}.
\]

For the last equality, (Z+Z')/sqrt(2) and (Z-Z')/sqrt(2) are independent standard normals. Half the difference of squares is the absolute product of these variables, whose expectation is (sqrt(2/pi))^2=2/pi.

## From the first moment to the maximum

The first moment alone does not control the maximum over 2^n-1 shifts. A separate Lipschitz estimate and the Hamming-cube concentration inequality bridge this gap. The complete argument is in [maximum-overlap-concentration.md](maximum-overlap-concentration.md). It yields beta_max(g) <= rho with probability 1-o(1) for every fixed rho>2/pi under a uniformly random truth table. This is an information-theoretic statement about that ensemble; it does not imply a compact-key or QPT attack.
