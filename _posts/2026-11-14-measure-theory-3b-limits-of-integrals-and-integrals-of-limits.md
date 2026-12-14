---
title: "Measure Theory and Real Analysis: 3B Limits of Integrals & Integrals of Limits"
date: 2026-11-14 14:30:00 +0900
categories: [Study Notes, Measure Theory and Real Analysis]
tags: [bounded convergence theorem, dominated convergence theorem, almost everywhere, riemann integrable, l1 norm, step functions, approximation, exercises]
description: Integration on a subset, the Bounded Convergence Theorem, almost every, integrals on small sets, the Dominated Convergence Theorem, the Riemann integrable functions as the functions continuous almost everywhere, the L1-norm and approximation by simple, step and continuous functions, with worked exercises 2 to 4, 10 to 12. Section 3B of Axler's Measure, Integration & Real Analysis.
math: true
mermaid: false
render_with_liquid: false
---

> Typeset from my handwritten notes for section 3B of Axler's *Measure,
> Integration & Real Analysis*. The exercise statements are the textbook's;
> the answers are mine, as I wrote them. Where an answer of mine stopped
> short, the end is completed along the same lines. Part of the
> [course overview](/posts/measure-theory-overview/).
{: .prompt-info }

## Notes

> **Definition (Integration on a subset; $$\int_E f\,d\mu$$).** Suppose
> $$(X, \mathcal{S}, \mu)$$ is a measure space and $$E \in \mathcal{S}$$. If
> $$f : X \to [-\infty, \infty]$$ is an $$\mathcal{S}$$-measurable function,
> then $$\int_E f\,d\mu$$ is defined by
>
> $$
> \int_E f\,d\mu = \int \chi_E f\,d\mu
> $$
>
> if the right side of the equation above is defined; otherwise
> $$\int_E f\,d\mu$$ is undefined.
{: .definition #def-integration-on-subset }

Alternatively, $$\int_E f\,d\mu = \int f\vert_E\,d\mu_E$$, where $$\mu_E$$ is
the measure obtained by restricting $$\mu$$ to the elements of $$\mathcal{S}$$
that are contained in $$E$$.

> **Theorem (Bounding an integral).** Suppose $$(X, \mathcal{S}, \mu)$$ is a
> measure space, $$E \in \mathcal{S}$$, and $$f : X \to [-\infty, \infty]$$ is a
> function such that $$\int_E f\,d\mu$$ is defined. Then
>
> $$
> \Bigl\lvert \int_E f\,d\mu \Bigr\rvert \le \mu(E) \sup_E \lvert f\rvert.
> $$
{: .theorem #thm-bounding-integral }

*Proof.* Let $$c = \sup_E \lvert f\rvert$$. Then

$$
\Bigl\lvert \int_E f\,d\mu \Bigr\rvert = \Bigl\lvert \int \chi_E f\,d\mu
\Bigr\rvert \le \int \chi_E \lvert f\rvert\,d\mu \le \int c\chi_E\,d\mu =
c\mu(E)
$$

($$\because \lvert f(x)\rvert \le \sup_E \lvert f\rvert$$ $$\forall x \in E$$).
$$\square$$

> **Theorem (Bounded Convergence Theorem).** Suppose $$(X, \mathcal{S}, \mu)$$
> is a measure space with $$\mu(X) < \infty$$. Suppose $$f_1, f_2, \dots$$ is a
> sequence of $$\mathcal{S}$$-measurable functions from $$X$$ to $$\mathbb{R}$$
> that converges pointwise on $$X$$ to a function $$f : X \to \mathbb{R}$$. If
> there exists $$c \in (0, \infty)$$ s.t. $$\lvert f_k(x)\rvert \le c$$
> $$\forall k \in \mathbb{Z}^+$$ and $$\forall x \in X$$, then
>
> $$
> \lim_{k \to \infty} \int f_k\,d\mu = \int f\,d\mu.
> $$
{: .theorem #thm-bounded-convergence }

*Note:* Later expanded to the Dominated Convergence Theorem.

*Proof.* We know that $$f$$ is $$\mathcal{S}$$-measurable. Let $$c > 0$$ satisfy
the hypothesis of the theorem. Let $$\varepsilon > 0$$. By Egorov's theorem,
$$\exists E \in \mathcal{S}$$ s.t. $$\mu(X \setminus E) < \dfrac{\varepsilon}{4c}$$
and $$f_1, f_2, \dots$$ converges uniformly to $$f$$ on $$E$$. Now,

$$
\begin{aligned}
\Bigl\lvert \int f_k\,d\mu - \int f\,d\mu \Bigr\rvert
&= \Bigl\lvert \int_{X \setminus E} f_k\,d\mu - \int_{X \setminus E} f\,d\mu +
\int_E (f_k - f)\,d\mu \Bigr\rvert \\
&\le \int_{X \setminus E} \lvert f_k\rvert\,d\mu + \int_{X \setminus E}
\lvert f\rvert\,d\mu + \int_E \lvert f_k - f\rvert\,d\mu \\
&\le \mu(X \setminus E) \sup_{X \setminus E} \lvert f_k\rvert + \mu(X \setminus
E) \sup_{X \setminus E} \lvert f\rvert + \mu(E) \sup_E \lvert f_k - f\rvert \\
&< \frac{\varepsilon}{4c} \times c + \frac{\varepsilon}{4c} \times c + \mu(E)
\sup_E \lvert f_k - f\rvert = \frac{\varepsilon}{2} + \mu(E) \sup_E \lvert f_k -
f\rvert.
\end{aligned}
$$

Now, $$\mu(E) \le \mu(X) < \infty$$ and the uniform convergence of
$$f_1, f_2, \dots$$ on $$E$$ implies that $$\bigl\lvert \int f_k\,d\mu - \int
f\,d\mu \bigr\rvert < \varepsilon$$ for sufficiently large $$k$$s. $$\square$$

> **Definition (Almost every).** Suppose $$(X, \mathcal{S}, \mu)$$ is a measure
> space. A set $$E \in \mathcal{S}$$ is said to contain *$$\mu$$-almost every*
> element of $$X$$ if $$\mu(X \setminus E) = 0$$. If the measure $$\mu$$ is clear
> from the context, then the phrase *almost every* can be used (abbreviated to
> a.e.).
{: .definition #def-almost-every }

**Example.** Almost every number is irrational with respect to the usual
Lebesgue measure on $$\mathbb{R}$$ since $$\lvert \mathbb{Q}\rvert = 0$$.

$$\to$$ Theorems about integrals can almost ALWAYS be relaxed so that the
hypotheses apply only almost everywhere.

**Example.** Suppose that the hypotheses of the Bounded Convergence Theorem hold
except that $$\lim_{k \to \infty} f_k(x) = f(x)$$ for almost every $$x \in X$$.
In other words, there is a set $$E \in \mathcal{S}$$ s.t. $$\mu(X \setminus E) =
0$$ and the equation holds for all $$x \in E$$. Define new functions
$$g_1, g_2, \dots$$ and $$g$$ by

$$
g_k(x) = \begin{cases} f_k(x) & \text{if } x \in E \\ 0 & \text{if } x \in X
\setminus E \end{cases}
\qquad\text{and}\qquad
g(x) = \begin{cases} f(x) & \text{if } x \in E \\ 0 & \text{if } x \in X
\setminus E. \end{cases}
$$

Then $$\lim_{k \to \infty} g_k(x) = g(x)$$ $$\forall x \in X$$, and hence the
Bounded Convergence Theorem implies that $$\lim_{k \to \infty} \int g_k\,d\mu =
\int g\,d\mu$$. As $$\int g_k\,d\mu = \int f_k\,d\mu$$ and $$\int g\,d\mu = \int
f\,d\mu$$,

$$
\lim_{k \to \infty} \int f_k\,d\mu = \int f\,d\mu.
$$

> **Theorem (Integrals on small sets are small).** Suppose
> $$(X, \mathcal{S}, \mu)$$ is a measure space, $$g : X \to [0, \infty]$$ is
> $$\mathcal{S}$$-measurable and $$\int g\,d\mu < \infty$$. Then
> $$\forall \varepsilon > 0$$, $$\exists \delta > 0$$ s.t.
> $$\int_B g\,d\mu < \varepsilon$$ $$\forall B \in \mathcal{S}$$ s.t.
> $$\mu(B) < \delta$$.
{: .theorem #thm-small-sets }

*Proof.* Suppose $$\varepsilon > 0$$. Let $$h : X \to [0, \infty)$$ be a simple
$$\mathcal{S}$$-measurable function s.t. $$0 \le h \le g$$ and
$$\int g\,d\mu - \int h\,d\mu < \dfrac{\varepsilon}{2}$$. Let
$$H = \max\{h(x) : x \in X\}$$ and define $$\delta > 0$$ so that it satisfies
$$H\delta < \dfrac{\varepsilon}{2}$$. Suppose $$B \in \mathcal{S}$$ and
$$\mu(B) < \delta$$. Then,

$$
\begin{aligned}
\int_B g\,d\mu &= \int_B (g - h)\,d\mu + \int_B h\,d\mu \\
&\le \int (g - h)\,d\mu + H\mu(B) \\
&< \frac{\varepsilon}{2} + H\delta < \varepsilon. \qquad\square
\end{aligned}
$$

> **Theorem (Integrable functions live mostly on sets of finite measure).**
> Suppose $$(X, \mathcal{S}, \mu)$$ is a measure space, $$g : X \to [0, \infty]$$
> is $$\mathcal{S}$$-measurable, and $$\int g\,d\mu < \infty$$. Then
> $$\forall \varepsilon > 0$$, $$\exists E \in \mathcal{S}$$ s.t.
> $$\mu(E) < \infty$$ and $$\int_{X \setminus E} g\,d\mu < \varepsilon$$.
{: .theorem #thm-finite-measure }

*Proof.* Suppose $$\varepsilon > 0$$. Let $$P$$ be an $$\mathcal{S}$$-partition
$$A_1, \dots, A_m$$ of $$X$$ s.t.

$$
\int g\,d\mu < \varepsilon + \mathcal{L}(g, P).
$$

Let $$E$$ be the union of those $$A_j$$ s.t. $$\inf_{A_j} g > 0$$. Then
$$\inf_E g > 0$$, being the minimum of finitely many positive numbers. If
$$\mu(E) = \infty$$,

$$
\mathcal{L}(g, P) = \sum_{i=1}^{m} \mu(A_i) \inf_{A_i} g = \sum_{A_i \subseteq E}
\mu(A_i) \inf_{A_i} g \ge \inf_E g \times \sum_{A_i \subseteq E} \mu(A_i) =
\bigl(\inf_E g\bigr) \mu(E) = \infty,
$$

which is a contradiction (as $$\mathcal{L}(g, P) \le \int g\,d\mu < \infty$$).
Thus, $$\mu(E) < \infty$$. Now,

$$
\int_{X \setminus E} g\,d\mu = \int g\,d\mu - \int \chi_E g\,d\mu <
\bigl(\varepsilon + \mathcal{L}(g, P)\bigr) - \mathcal{L}(\chi_E g, P).
$$

Note that $$\mathcal{L}(\chi_E g, P) = \sum_{A_i \subseteq E} \mu(A_i)
\inf_{A_i} g = \mathcal{L}(g, P)$$, since $$\inf_{A_j} g = 0$$ for each $$A_j$$
not contained in $$E$$.

$$
\therefore\ \int_{X \setminus E} g\,d\mu < \varepsilon. \qquad\square
$$

The Monotone Convergence Theorem and the Bounded Convergence Theorem are both
good theorems about interchanging limits and integrals. Yet, both have
restrictive hypotheses. The "Dominated Convergence Theorem" is the grand result
in that it does not require the sequence of functions to be nonnegative,
increasing, or uniformly bounded, nor does it require the measure of the whole
space to be finite. All these are replaced only by a requirement that the
sequence of functions is POINTWISE BOUNDED by a function with finite integral.

> **Theorem (Dominated Convergence Theorem).** Suppose
> $$(X, \mathcal{S}, \mu)$$ is a measure space, $$f : X \to [-\infty, \infty]$$ is
> $$\mathcal{S}$$-measurable, and $$f_1, f_2, \dots$$ are
> $$\mathcal{S}$$-measurable functions from $$X$$ to $$[-\infty, \infty]$$ s.t.
> $$\lim_{k \to \infty} f_k(x) = f(x)$$ for almost every $$x \in X$$. If there
> exists an $$\mathcal{S}$$-measurable function $$g : X \to [0, \infty]$$ s.t.
>
> $$
> \int g\,d\mu < \infty \quad\text{and}\quad \lvert f_k(x)\rvert \le g(x)
> $$
>
> $$\forall k \in \mathbb{Z}^+$$ and almost every $$x \in X$$, then
>
> $$
> \lim_{k \to \infty} \int f_k\,d\mu = \int f\,d\mu.
> $$
{: .theorem #thm-dct }

*Proof.* Suppose $$g : X \to [0, \infty]$$ satisfies the hypothesis of this
theorem. If $$E \in \mathcal{S}$$, then

$$
\begin{aligned}
\Bigl\lvert \int f_k\,d\mu - \int f\,d\mu \Bigr\rvert
&= \Bigl\lvert \int_{X \setminus E} f_k\,d\mu - \int_{X \setminus E} f\,d\mu +
\int_E f_k\,d\mu - \int_E f\,d\mu \Bigr\rvert \\
&\le \Bigl\lvert \int_{X \setminus E} f_k\,d\mu \Bigr\rvert + \Bigl\lvert
\int_{X \setminus E} f\,d\mu \Bigr\rvert + \Bigl\lvert \int_E f_k\,d\mu -
\int_E f\,d\mu \Bigr\rvert \\
&\le 2\int_{X \setminus E} g\,d\mu + \Bigl\lvert \int_E f_k\,d\mu - \int_E
f\,d\mu \Bigr\rvert.
\end{aligned}
$$

① Suppose $$\mu(X) < \infty$$. Let $$\varepsilon > 0$$. Now, $$\exists \delta > 0$$
s.t. $$\int_B g\,d\mu < \dfrac{\varepsilon}{4}$$ $$\forall B \in \mathcal{S}$$ s.t.
$$\mu(B) < \delta$$. Also, by Egorov's theorem, $$\exists E \in \mathcal{S}$$ s.t.
$$\mu(X \setminus E) < \delta$$ and $$f_1, f_2, \dots$$ converges uniformly to
$$f$$ on $$E$$. Thus,

$$
\Bigl\lvert \int f_k\,d\mu - \int f\,d\mu \Bigr\rvert \le 2\int_{X \setminus E}
g\,d\mu + \Bigl\lvert \int_E f_k\,d\mu - \int_E f\,d\mu \Bigr\rvert <
\frac{\varepsilon}{2} + \Bigl\lvert \int_E (f_k - f)\,d\mu \Bigr\rvert.
$$

Now, for a sufficiently large $$k$$, $$\bigl\lvert \int_E (f_k - f)\,d\mu
\bigr\rvert < \dfrac{\varepsilon}{2}$$ (uniform convergence on $$E$$ and
$$\mu(E) < \infty$$).
$$\therefore\ \bigl\lvert \int f_k\,d\mu - \int f\,d\mu \bigr\rvert < \varepsilon$$
for sufficiently large $$k$$s, meaning that $$\lim_{k \to \infty} \int f_k\,d\mu
= \int f\,d\mu$$.

② Suppose $$\mu(X) = \infty$$. Let $$\varepsilon > 0$$. $$\exists E \in
\mathcal{S}$$ s.t. $$\mu(E) < \infty$$ and $$\int_{X \setminus E} g\,d\mu <
\dfrac{\varepsilon}{4}$$.

$$
\therefore\ \Bigl\lvert \int f_k\,d\mu - \int f\,d\mu \Bigr\rvert <
\frac{\varepsilon}{2} + \Bigl\lvert \int_E f_k\,d\mu - \int_E f\,d\mu
\Bigr\rvert.
$$

Now, considering the sequence $$f_1\vert_E, f_2\vert_E, \dots$$, case ① could be
applied, saying that $$\bigl\lvert \int_E f_k\,d\mu - \int_E f\,d\mu \bigr\rvert
< \dfrac{\varepsilon}{2}$$ for all sufficiently large $$k$$s. Thus
$$\lim_{k \to \infty} \int f_k\,d\mu = \int f\,d\mu$$. $$\square$$

> **Theorem (Riemann integrable $$\Leftrightarrow$$ continuous almost
> everywhere).** Suppose $$a < b$$ and $$f : [a, b] \to \mathbb{R}$$ is a bounded
> function. Then $$f$$ is Riemann integrable $$\Leftrightarrow$$
> $$\lvert \{x \in [a, b] : f \text{ is not continuous at } x\}\rvert = 0$$.
> Furthermore, if $$f$$ is Riemann integrable and $$\lambda$$ denotes Lebesgue
> measure on $$\mathbb{R}$$, then $$f$$ is Lebesgue measurable and
>
> $$
> \int_a^b f = \int_{[a, b]} f\,d\lambda.
> $$
{: .theorem #thm-riemann-integrable }

*Proof.* Suppose $$n \in \mathbb{Z}^+$$. Consider the partition $$P_n$$ that
divides $$[a, b]$$ into $$2^n$$ equally sized subintervals. Let
$$I_1, \dots, I_{2^n}$$ be the corresponding "closed" intervals, each of length
$$(b - a)/2^n$$. Let

$$
g_n = \sum_{j=1}^{2^n} \bigl(\inf_{I_j} f\bigr) \chi_{I_j} \qquad\text{and}\qquad
h_n = \sum_{j=1}^{2^n} \bigl(\sup_{I_j} f\bigr) \chi_{I_j}.
$$

Now, $$L(f, P_n, [a, b]) = \int_{[a, b]} g_n\,d\lambda$$ and
$$U(f, P_n, [a, b]) = \int_{[a, b]} h_n\,d\lambda$$ by definition ($$\lambda$$
is the Lebesgue measure on $$\mathbb{R}$$).

> *Note:* To be mathematically correct about our onward claims, the definitions
> of $$g_n$$ and $$h_n$$ should be slightly changed accounting for the endpoints
> of subintervals. Define $$g_n$$ to take the infimum (and of course $$h_n$$ the
> supremum) of $$f$$ over the union of the two adjacent intervals at each
> endpoint. We know that this modification only changes a finite number of
> points, not affecting the lower and upper Riemann sums written in Lebesgue
> integrals. Such touch is necessary in order to make the final statement true;
> otherwise the two sets might differ by at most countably many points, which
> is not that different but not aesthetic enough.

Now, clearly $$g_1 \le g_2 \le \cdots$$ is an increasing sequence of functions
and $$h_1 \ge h_2 \ge \cdots$$ is a decreasing one on $$[a, b]$$. Define functions
$$f^L : [a, b] \to \mathbb{R}$$ and $$f^U : [a, b] \to \mathbb{R}$$ by

$$
f^L(x) = \lim_{n \to \infty} g_n(x) \qquad\text{and}\qquad f^U(x) = \lim_{n \to
\infty} h_n(x).
$$

Since $$f$$ is bounded, we can use the dominated convergence theorem (together
with Exercise 7 in Section 1A for the first equality), and thus

$$
L(f, [a, b]) = \lim_{n \to \infty} L(f, P_n, [a, b]) = \lim_{n \to \infty}
\int_{[a, b]} g_n\,d\lambda = \int_{[a, b]} f^L\,d\lambda,
$$

and similarly $$U(f, [a, b]) = \int_{[a, b]} f^U\,d\lambda$$.

Now, we know that $$f$$ is Riemann integrable iff
$$\int_{[a, b]} (f^U - f^L)\,d\lambda = 0$$.
$$\therefore$$ Due to $$f^L(x) \le f(x) \le f^U(x)$$ $$\forall x \in [a, b]$$,

$$
\int_{[a, b]} (f^U - f^L)\,d\lambda = 0 \iff \lvert \{x \in [a, b] : f^U(x)
\ne f^L(x)\}\rvert = 0.
$$

Here, $$\{x \in [a, b] : f^U(x) \ne f^L(x)\} = \{x \in [a, b] : f \text{ is not
continuous at } x\}$$, completing the proof of the equivalence. Finally, if
$$f$$ is Riemann integrable, then $$f = f^L$$ almost everywhere, so $$f$$ is
Lebesgue measurable and $$\int_{[a, b]} f\,d\lambda = \int_{[a, b]}
f^L\,d\lambda = L(f, [a, b]) = \int_a^b f$$. $$\square$$

Now, we introduce a new terminology. Here, the notation $$\lVert f\rVert_1$$
must be $$\lVert f\rVert_{1, \mu}$$ as it depends on the measure as well as the
function. But, $$\mu$$ is usually clear from the context. In some books, it also
may use the notation $$\mathcal{L}^1(X, \mathcal{S}, \mu)$$ instead of
$$\mathcal{L}^1(\mu)$$.

> **Definition ($$\lVert f\rVert_1$$; $$\mathcal{L}^1(\mu)$$).** Suppose
> $$(X, \mathcal{S}, \mu)$$ is a measure space. If $$f : X \to [-\infty, \infty]$$
> is $$\mathcal{S}$$-measurable, then the *$$\mathcal{L}^1$$-norm* of $$f$$ is
> denoted by $$\lVert f\rVert_1$$ and is defined by
>
> $$
> \lVert f\rVert_1 = \int \lvert f\rvert\,d\mu.
> $$
>
> The *Lebesgue space* $$\mathcal{L}^1(\mu)$$ is defined by
>
> $$
> \mathcal{L}^1(\mu) = \{f : f \text{ is an } \mathcal{S}\text{-measurable
> function from } X \text{ to } \mathbb{R} \text{ and } \lVert f\rVert_1 <
> \infty\}.
> $$
{: .definition #def-l1 }

The terminology and notation used above are convenient even though
$$\lVert \cdot\rVert_1$$ might not be a genuine norm.

**Example ($$\mathcal{L}^1(\mu)$$ functions that take on only finitely many
values).** Suppose $$(X, \mathcal{S}, \mu)$$ is a measure space and
$$E_1, \dots, E_n$$ are disjoint subsets of $$X$$. Suppose $$a_1, \dots, a_n$$ are
distinct nonzero real numbers. Then

$$
a_1\chi_{E_1} + \cdots + a_n\chi_{E_n} \in \mathcal{L}^1(\mu) \iff E_k \in
\mathcal{S} \text{ and } \mu(E_k) < \infty\ \ \forall k \in \{1, \dots, n\}.
$$

Furthermore, $$\lVert a_1\chi_{E_1} + \cdots + a_n\chi_{E_n}\rVert_1 =
\lvert a_1\rvert\mu(E_1) + \cdots + \lvert a_n\rvert\mu(E_n)$$.

**Example ($$\ell^1$$).** If $$\mu$$ is counting measure on $$\mathbb{Z}^+$$ and
$$x = (x_1, x_2, \dots)$$ is a sequence of real numbers (thought of as a function
on $$\mathbb{Z}^+$$), then $$\lVert x\rVert_1 = \sum_k \lvert x_k\rvert$$. In
this case, $$\mathcal{L}^1(\mu)$$ is often written as $$\ell^1$$. In other words,
$$\ell^1$$ is the set of all sequences $$(x_1, x_2, \dots)$$ of real numbers s.t.
$$\sum_k \lvert x_k\rvert < \infty$$.

> **Theorem (Properties of the $$\mathcal{L}^1$$-norm).** Suppose
> $$(X, \mathcal{S}, \mu)$$ is a measure space and $$f, g \in \mathcal{L}^1(\mu)$$.
> Then
>
> 1. $$\lVert f\rVert_1 \ge 0$$;
> 2. $$\lVert f\rVert_1 = 0 \iff f(x) = 0$$ for almost every $$x \in X$$;
> 3. $$\lVert cf\rVert_1 = \lvert c\rvert \lVert f\rVert_1$$ $$\forall c \in
>    \mathbb{R}$$;
> 4. $$\lVert f + g\rVert_1 \le \lVert f\rVert_1 + \lVert g\rVert_1$$.
{: .theorem #thm-l1-properties }

Every function in $$\mathcal{L}^1(\mu)$$ can be approximated in
$$\mathcal{L}^1$$-norm by measurable functions that take on only finitely many
values.

> **Theorem (Approximation by simple functions).** Suppose $$\mu$$ is a measure
> and $$f \in \mathcal{L}^1(\mu)$$. Then $$\forall \varepsilon > 0$$,
> $$\exists g \in \mathcal{L}^1(\mu)$$ s.t. $$g$$ is a simple function and
> $$\lVert f - g\rVert_1 < \varepsilon$$.
{: .theorem #thm-approx-simple }

*Proof.* Suppose $$\varepsilon > 0$$. Then, $$\exists$$ simple functions
$$g_1, g_2 \in \mathcal{L}^1(\mu)$$ s.t. $$0 \le g_1 \le f^+$$ and
$$0 \le g_2 \le f^-$$ and

$$
\int (f^+ - g_1)\,d\mu < \frac{\varepsilon}{2} \qquad\text{and}\qquad \int (f^-
- g_2)\,d\mu < \frac{\varepsilon}{2}.
$$

Let $$g = g_1 - g_2$$. Then, $$g$$ is a simple function in $$\mathcal{L}^1(\mu)$$
and

$$
\begin{aligned}
\lVert f - g\rVert_1 &= \lVert (f^+ - g_1) - (f^- - g_2)\rVert_1 \\
&= \int (f^+ - g_1)\,d\mu + \int (f^- - g_2)\,d\mu < \varepsilon. \qquad\square
\end{aligned}
$$

> **Definition ($$\mathcal{L}^1(\mathbb{R})$$; $$\lVert f\rVert_1$$).**
>
> - The notation $$\mathcal{L}^1(\mathbb{R})$$ denotes $$\mathcal{L}^1(\lambda)$$,
>   where $$\lambda$$ is Lebesgue measure on either the Borel subsets or the
>   Lebesgue measurable subsets of $$\mathbb{R}$$.
> - When working with $$\mathcal{L}^1(\mathbb{R})$$,
>   $$\lVert f\rVert_1 = \int \lvert f\rvert\,d\lambda$$.
{: .definition #def-l1-r }

> **Definition (Step function).** A *step function* is a function
> $$g : \mathbb{R} \to \mathbb{R}$$ of the form
>
> $$
> g = a_1\chi_{I_1} + \cdots + a_n\chi_{I_n},
> $$
>
> where $$I_1, \dots, I_n$$ are intervals of $$\mathbb{R}$$ and
> $$a_1, \dots, a_n$$ are nonzero real numbers.
{: .definition #def-step-function }

If the intervals $$I_1, \dots, I_n$$ are disjoint, then
$$g \in \mathcal{L}^1(\mathbb{R}) \iff$$ all the intervals $$I_1, \dots, I_n$$
are bounded.

> **Theorem (Approximation by step functions).** Suppose
> $$f \in \mathcal{L}^1(\mathbb{R})$$. Then $$\forall \varepsilon > 0$$,
> $$\exists$$ a step function $$g \in \mathcal{L}^1(\mathbb{R})$$ s.t.
> $$\lVert f - g\rVert_1 < \varepsilon$$.
{: .theorem #thm-approx-step }

*Proof.* Suppose $$\varepsilon > 0$$. There exist Borel (or Lebesgue) measurable
subsets $$A_1, \dots, A_n$$ of $$\mathbb{R}$$ and nonzero numbers
$$a_1, \dots, a_n$$ s.t. $$\lvert A_k\rvert < \infty$$
$$\forall k \in \{1, \dots, n\}$$ and

$$
\Bigl\lVert f - \sum_{k=1}^{n} a_k\chi_{A_k} \Bigr\rVert_1 <
\frac{\varepsilon}{2}.
$$

$$\forall k \in \{1, \dots, n\}$$, there is an open subset $$G_k$$ of
$$\mathbb{R}$$ that contains $$A_k$$ and whose Lebesgue measure is as close as
we want to $$\lvert A_k\rvert$$. Each open subset of $$\mathbb{R}$$, including
each $$G_k$$, is a countable union of disjoint open intervals. Thus for each
$$k$$, there is a set $$E_k$$ that is a finite union of bounded open intervals
contained in $$G_k$$ whose Lebesgue measure is as close as we want to
$$\lvert G_k\rvert$$. Therefore, $$\forall k$$, there is a set $$E_k$$ that is a
finite union of bounded intervals s.t.

$$
\lvert E_k \setminus A_k\rvert + \lvert A_k \setminus E_k\rvert \le
\lvert G_k \setminus A_k\rvert + \lvert G_k \setminus E_k\rvert <
\frac{\varepsilon}{2\lvert a_k\rvert n},
$$

meaning that $$\lVert \chi_{A_k} - \chi_{E_k}\rVert_1 <
\dfrac{\varepsilon}{2\lvert a_k\rvert n}$$. Now,

$$
\begin{aligned}
\Bigl\lVert f - \sum_{k=1}^{n} a_k\chi_{E_k} \Bigr\rVert_1
&\le \Bigl\lVert f - \sum_{k=1}^{n} a_k\chi_{A_k} \Bigr\rVert_1 + \Bigl\lVert
\sum_{k=1}^{n} a_k\chi_{A_k} - \sum_{k=1}^{n} a_k\chi_{E_k} \Bigr\rVert_1 \\
&< \frac{\varepsilon}{2} + \sum_{k=1}^{n} \lvert a_k\rvert \lVert \chi_{A_k} -
\chi_{E_k}\rVert_1 < \varepsilon.
\end{aligned}
$$

Also, $$\sum_{k=1}^{n} a_k\chi_{E_k}$$ is a step function. $$\square$$

Though Luzin's theorem gives a spectacular way to approximate a Borel measurable
function by a continuous function, the following theorem is usually more useful
than Luzin's.

> **Theorem (Approximation by continuous functions).** Suppose
> $$f \in \mathcal{L}^1(\mathbb{R})$$. Then $$\forall \varepsilon > 0$$,
> $$\exists$$ a continuous function $$g : \mathbb{R} \to \mathbb{R}$$ s.t.
> $$\lVert f - g\rVert_1 < \varepsilon$$ and
> $$\{x \in \mathbb{R} : g(x) \ne 0\}$$ is a bounded set.
{: .theorem #thm-approx-continuous }

*Proof.* $$\forall a_1, \dots, a_n, b_1, \dots, b_n, c_1, \dots, c_n \in
\mathbb{R}$$ and $$g_1, \dots, g_n \in \mathcal{L}^1(\mathbb{R})$$, we have

$$
\begin{aligned}
\Bigl\lVert f - \sum_{k=1}^{n} a_k g_k \Bigr\rVert_1
&\le \Bigl\lVert f - \sum_{k=1}^{n} a_k\chi_{[b_k, c_k]} \Bigr\rVert_1 +
\Bigl\lVert \sum_{k=1}^{n} a_k(\chi_{[b_k, c_k]} - g_k) \Bigr\rVert_1 \\
&\le \Bigl\lVert f - \sum_{k=1}^{n} a_k\chi_{[b_k, c_k]} \Bigr\rVert_1 +
\sum_{k=1}^{n} \lvert a_k\rvert \lVert \chi_{[b_k, c_k]} - g_k\rVert_1.
\end{aligned}
$$

By approximating the function $$f$$ by step functions, we can choose
$$a_1, \dots, a_n, b_1, \dots, b_n, c_1, \dots, c_n \in \mathbb{R}$$ to make
$$\bigl\lVert f - \sum_{k=1}^{n} a_k\chi_{[b_k, c_k]} \bigr\rVert_1$$ as small as
we wish.

Now, here's the continuous function $$g_k$$ that makes
$$\lVert \chi_{[b_k, c_k]} - g_k\rVert_1$$ as small as we wish.

![Graph of a continuous function g_k: 0 away from [b_k, c_k], 1 on most of it, with steep linear ramps near b_k and c_k](/assets/img/measure-theory/continuous-step-approximation.png){: width="480" }

Thus, there exist continuous functions $$g_1, \dots, g_n \in
\mathcal{L}^1(\mathbb{R})$$ that make $$\sum_{k=1}^{n} \lvert a_k\rvert
\lVert \chi_{[b_k, c_k]} - g_k\rVert_1$$ as small as we wish. Take
$$g = \sum_{k=1}^{n} a_k g_k$$. $$\square$$

## Exercises

> **Exercise 2.** Give an example of a sequence $$f_1, f_2, \dots$$ of continuous
> functions from $$\mathbb{R}$$ to $$[0, 1]$$ such that
>
> $$
> \lim_{k \to \infty} f_k(x) = 0
> $$
>
> for every $$x \in \mathbb{R}$$ but $$\lim_{k \to \infty} \int f_k\,d\lambda =
> \infty$$, where $$\lambda$$ is Lebesgue measure on $$\mathbb{R}$$.
{: .problem #ex-3b-2 }

*Solution.* Let $$\Phi(x) = \chi_{[-1, 1]}(x)(1 - \lvert x\rvert)$$, a
continuous function from $$\mathbb{R}$$ to $$[0, 1]$$ with support $$(-1, 1)$$
and $$\int \Phi\,d\lambda = 1$$. Consider

$$
f_k(x) = \Phi\bigl(2^{-k}(x - 3 \cdot 2^k)\bigr).
$$

Each $$f_k$$ is continuous with values in $$[0, 1]$$, and $$f_k(x) \ne 0$$ only
for $$x \in (2^{k+1}, 2^{k+2})$$. For each fixed $$x \in \mathbb{R}$$,
$$x \le 2^{k+1}$$ for all sufficiently large $$k$$, so $$f_k(x) = 0$$ eventually
and $$\lim_{k \to \infty} f_k(x) = 0$$. But stretching $$\Phi$$ horizontally by
the factor $$2^k$$ multiplies its integral by $$2^k$$, so
$$\int f_k\,d\lambda = 2^k \to \infty$$.

> **Exercise 3.** Suppose $$\lambda$$ is Lebesgue measure on $$\mathbb{R}$$ and
> $$f : \mathbb{R} \to \mathbb{R}$$ is a Borel measurable function such that
> $$\int \lvert f\rvert\,d\lambda < \infty$$. Define $$g : \mathbb{R} \to
> \mathbb{R}$$ by
>
> $$
> g(x) = \int_{(-\infty, x)} f\,d\lambda.
> $$
>
> Prove that $$g$$ is uniformly continuous on $$\mathbb{R}$$.
{: .problem #ex-3b-3 }

*Solution.* We want

$$
0 = \lim_{\delta \to 0} \sup_{\lvert x - y\rvert < \delta} \lvert g(x) -
g(y)\rvert = \lim_{\delta \to 0} \sup_{\lvert x - y\rvert < \delta} \Bigl\lvert
\int_{[x, y)} f\,d\lambda \Bigr\rvert
$$

(for $$x < y$$, $$g(y) - g(x) = \int \chi_{(-\infty, y)} f\,d\lambda - \int
\chi_{(-\infty, x)} f\,d\lambda = \int_{[x, y)} f\,d\lambda$$ by additivity, all
the integrals being finite). Now, we know that integrals on small sets are
small: given $$\varepsilon > 0$$, applying that theorem to $$\lvert f\rvert$$
gives $$\delta > 0$$ s.t. $$\int_B \lvert f\rvert\,d\lambda < \varepsilon$$ for
every Borel set $$B$$ with $$\lvert B\rvert < \delta$$. If $$x < y$$ and
$$y - x < \delta$$, then $$\lvert [x, y)\rvert < \delta$$, so

$$
\lvert g(y) - g(x)\rvert = \Bigl\lvert \int_{[x, y)} f\,d\lambda \Bigr\rvert
\le \int_{[x, y)} \lvert f\rvert\,d\lambda < \varepsilon.
$$

Thus $$g$$ is uniformly continuous on $$\mathbb{R}$$.

> **Exercise 4.**
> (a) Suppose $$(X, \mathcal{S}, \mu)$$ is a measure space with
> $$\mu(X) < \infty$$. Suppose that $$f : X \to [0, \infty)$$ is a bounded
> $$\mathcal{S}$$-measurable function. Prove that
>
> $$
> \int f\,d\mu = \inf\Bigl\{ \sum_{j=1}^{m} \mu(A_j) \sup_{A_j} f : A_1, \dots,
> A_m \text{ is an } \mathcal{S}\text{-partition of } X \Bigr\}.
> $$
{: .problem #ex-3b-4 }

*Solution.* (a) Let $$M = \sup_X f < \infty$$. Then $$M - f$$ is a nonnegative
$$\mathcal{S}$$-measurable function, and since $$\inf_{A_j} (M - f) = M -
\sup_{A_j} f$$,

$$
\begin{aligned}
\int (M - f)\,d\mu &= \sup\Bigl\{ \sum_{j=1}^{m} \mu(A_j) \inf_{A_j} (M - f) :
A_1, \dots, A_m \text{ is an } \mathcal{S}\text{-partition of } X \Bigr\} \\
&= M\mu(X) - \inf\Bigl\{ \sum_{j=1}^{m} \mu(A_j) \sup_{A_j} f : A_1, \dots, A_m
\text{ is an } \mathcal{S}\text{-partition of } X \Bigr\}.
\end{aligned}
$$

On the other hand, by additivity, $$\int (M - f)\,d\mu = M\mu(X) - \int f\,d\mu$$,
where every term is finite because $$0 \le f \le M$$ and $$\mu(X) < \infty$$.
Comparing the two expressions and cancelling $$M\mu(X)$$ gives the result.

> **Exercise 10.**
> (a) Suppose $$(X, \mathcal{S}, \mu)$$ is a measure space such that
> $$\mu(X) < \infty$$. Suppose $$p, r$$ are positive numbers with $$p < r$$.
> Prove that if $$f : X \to [0, \infty)$$ is an $$\mathcal{S}$$-measurable
> function such that $$\int f^r\,d\mu < \infty$$, then
> $$\int f^p\,d\mu < \infty$$.
{: .problem #ex-3b-10 }

*Solution.* (a) Suppose $$\int f^r\,d\mu < \infty$$. By the (weighted) arithmetic
and geometric mean inequality, $$\forall \alpha \ge 0$$,

$$
x^r + \alpha \ge (\alpha + 1)\, x^{\frac{r}{\alpha + 1}} \qquad \forall x \ge 0.
$$

Let $$\alpha = \dfrac{r}{p} - 1 \ge 0$$ (as $$p < r$$). Then
$$x^r + \bigl(\tfrac{r}{p} - 1\bigr) \ge \tfrac{r}{p}\, x^p$$.

$$
\therefore\ \int \Bigl( f^r + \bigl(\tfrac{r}{p} - 1\bigr) \Bigr) d\mu \ge \int
\tfrac{r}{p} f^p\,d\mu.
$$

$$
\therefore\ \int f^p\,d\mu \le \frac{p}{r} \Bigl( \int f^r\,d\mu +
\bigl(\tfrac{r}{p} - 1\bigr)\mu(X) \Bigr) < \infty.
$$

> **Exercise 11.** Suppose $$(X, \mathcal{S}, \mu)$$ is a measure space and
> $$f \in \mathcal{L}^1(\mu)$$. Prove that the set
> $$\{x \in X : f(x) \ne 0\}$$ is the countable union of sets with finite
> $$\mu$$-measure.
{: .problem #ex-3b-11 }

*Solution.* From the definition of $$f \in \mathcal{L}^1(\mu)$$,
$$\int \lvert f\rvert\,d\mu < \infty$$. We know that

$$
\{x \in X : f(x) \ne 0\} = \bigcup_{n=1}^{\infty} \Bigl\{x \in X : \lvert
f(x)\rvert > \frac{1}{n}\Bigr\}.
$$

Now, $$\int \lvert f\rvert\,d\mu = \sup\{\sum_{j=1}^{m} \mu(A_j) \inf_{A_j}
\lvert f\rvert : P \text{ is an } \mathcal{S}\text{-partition of } X\}$$. Taking
the partition into $$\{x \in X : \lvert f(x)\rvert > \frac{1}{n}\}$$ and
$$\{x \in X : 0 \le \lvert f(x)\rvert \le \frac{1}{n}\}$$,

$$
\infty > \int \lvert f\rvert\,d\mu \ge \frac{1}{n}\,\mu\Bigl(\Bigl\{x \in X :
\lvert f(x)\rvert > \frac{1}{n}\Bigr\}\Bigr) + 0 \times \mu\Bigl(\Bigl\{x \in X
: 0 \le \lvert f(x)\rvert \le \frac{1}{n}\Bigr\}\Bigr).
$$

$$
\therefore\ \mu\Bigl(\Bigl\{x \in X : \lvert f(x)\rvert > \frac{1}{n}\Bigr\}\Bigr)
\le n\int \lvert f\rvert\,d\mu < \infty.
$$

So $$\{x \in X : f(x) \ne 0\}$$ is the countable union of the sets
$$\{x \in X : \lvert f(x)\rvert > \frac{1}{n}\}$$, $$n \in \mathbb{Z}^+$$, each
with finite $$\mu$$-measure.

> **Exercise 12.** Suppose
>
> $$
> f_k(x) = \frac{(1 - x)^k \cos \frac{k}{x}}{\sqrt{x}}.
> $$
>
> Prove that $$\lim_{k \to \infty} \int_0^1 f_k = 0$$.
{: .problem #ex-3b-12 }

*Solution.* In the domain $$(0, 1]$$, $$\lvert f_k(x)\rvert \le
\dfrac{1}{\sqrt{x}}$$, and $$\int_{(0, 1]} \frac{1}{\sqrt{x}}\,d\lambda =
\lim_{n \to \infty} \int_{1/n}^{1} \frac{dx}{\sqrt{x}} = 2 < \infty$$ (by the
Monotone Convergence Theorem). Also,

$$
\lim_{k \to \infty} f_k(x) = \frac{1}{\sqrt{x}} \lim_{k \to \infty} (1 - x)^k
\cos \frac{k}{x}.
$$

$$
\therefore\ \frac{1}{\sqrt{x}} \times \lim_{k \to \infty} \bigl(-(1 - x)^k\bigr)
\le \lim_{k \to \infty} f_k(x) \le \frac{1}{\sqrt{x}} \lim_{k \to \infty}
(1 - x)^k.
$$

Thus, $$\lim_{k \to \infty} f_k(x) = 0$$ $$\forall x \in (0, 1]$$, i.e. for
almost every $$x \in [0, 1]$$.

$$
\therefore\ \lim_{k \to \infty} \int_0^1 f_k\,d\lambda = \int_0^1 \lim_{k \to
\infty} f_k\,d\lambda = 0 \qquad \text{(by DCT)}.
$$

## References

- Sheldon Axler, *Measure, Integration & Real Analysis* — Section 3B and
  Exercises 3B. The exercise statements are quoted from the book.
- The notes and the exercise answers are mine, typeset from my handwritten
  notebook. The structure of each answer is unchanged; small slips in the
  answers are corrected, and answers that stopped short are completed along
  the same lines. I did not attempt Exercises 1, 4(b), 4(c), 5 to 9, 10(b) and
  13 to 16, so they are not here.
