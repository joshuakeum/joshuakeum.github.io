---
title: "Measure Theory and Real Analysis: 4B Derivatives of Integrals"
date: 2026-11-14 14:30:00 +0900
categories: [Study Notes, Measure Theory and Real Analysis]
tags: [lebesgue differentiation theorem, density, lebesgue density theorem, fundamental theorem of calculus, hardy-littlewood, borel sets, exercises]
description: The Lebesgue Differentiation Theorem in two versions, the fundamental theorem of calculus, the nonexistence of a set that is half of every interval, the density of a set and the Lebesgue Density Theorem, and the bad Borel set, with worked exercises 1 to 4, 7 and 10. Section 4B of Axler's Measure, Integration & Real Analysis.
math: true
mermaid: false
render_with_liquid: false
---

> Typeset from my handwritten notes for section 4B of Axler's *Measure,
> Integration & Real Analysis*. The exercise statements are the textbook's;
> the answers are mine, as I wrote them. Where an answer of mine stopped
> short, the end is completed along the same lines. Part of the
> [course overview](/posts/measure-theory-overview/).
{: .prompt-info }

## Notes

The next result states that the average amount by which a function in
$$\mathcal{L}^1(\mathbb{R})$$ differs from its values is small almost everywhere
on small intervals. It is called the Lebesgue differentiation theorem.

> **Theorem (Lebesgue differentiation theorem, v1).** Suppose
> $$f \in \mathcal{L}^1(\mathbb{R})$$. Then for almost every $$b \in
> \mathbb{R}$$,
>
> $$
> \lim_{t \downarrow 0}\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert = 0.
> $$
{: .theorem #thm-lebesgue-differentiation-1 }

Before constructing its formal proof, let's provide some motivation. If
$$b \in \mathbb{R}$$ and $$t > 0$$, then by bounding the integral, the integral
estimates as

$$
\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert \le \sup\{\lvert f(x) -
f(b)\rvert : x \in (b - t, b + t)\}.
$$

Now, if $$f$$ is continuous at $$b$$, then we know that
$$\lim_{t \downarrow 0}\sup\{\lvert f(x) - f(b)\rvert : x \in N_t(b)\} = 0$$.
Thus, we will approximate $$f \in \mathcal{L}^1(\mathbb{R})$$ with a continuous
function (which is definitely possible) and apply the Hardy–Littlewood maximal
inequality to show that the approximation produces approximately the desired
behavior. (Here $$f^*(b) = \sup_{t > 0}\frac{1}{2t}\int_{b-t}^{b+t}\lvert f\rvert$$
is the Hardy–Littlewood maximal function, and the inequality says that
$$\lvert\{b \in \mathbb{R} : f^*(b) > c\}\rvert \le \frac{3}{c}\lVert f\rVert_1$$.)

*Proof.* Let $$\delta > 0$$. For each $$k \in \mathbb{Z}^+$$, there exists a
continuous function $$h_k : \mathbb{R} \to \mathbb{R}$$ such that
$$\lVert f - h_k\rVert_1 < \dfrac{\delta}{k2^k}$$. Define

$$
B_k = \Bigl\{ b \in \mathbb{R} : \lvert f(b) - h_k(b)\rvert \le \frac{1}{k}\ \text{and}\ (f - h_k)^*(b) \le \frac{1}{k} \Bigr\}.
$$

Then, $$\mathbb{R} \setminus B_k = \{b : \lvert f(b) - h_k(b)\rvert > \frac{1}{k}\}
\cup \{b : (f - h_k)^*(b) > \frac{1}{k}\}$$. By Markov's inequality,

$$
\Bigl\lvert \bigl\{b \in \mathbb{R} : \lvert f(b) - h_k(b)\rvert > \tfrac{1}{k}\bigr\}
\Bigr\rvert < \frac{\delta}{2^k}.
$$

Also, by the Hardy–Littlewood inequality,
$$\lvert\{b \in \mathbb{R} : (f - h_k)^*(b) > \frac{1}{k}\}\rvert < \dfrac{3\delta}{2^k}$$.

$$
\therefore\ \lvert \mathbb{R} \setminus B_k\rvert \le \frac{\delta}{2^k} +
\frac{3\delta}{2^k} < \frac{\delta}{2^{k-2}}.
$$

Define $$B = \bigcap_k B_k$$. Then

$$
\lvert \mathbb{R} \setminus B\rvert \le \sum_k \lvert \mathbb{R} \setminus B_k\rvert <
\sum_k \frac{\delta}{2^{k-2}} = 4\delta,
$$

so only "trivial" $$b$$'s are in $$\mathbb{R} \setminus B$$.

Suppose $$b \in B$$ and $$t > 0$$. Then, $$\forall k \in \mathbb{Z}^+$$,

$$
\begin{aligned}
\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert
&\le \frac{1}{2t}\int_{b-t}^{b+t}\bigl( \lvert f - h_k\rvert + \lvert h_k -
h_k(b)\rvert + \lvert h_k(b) - f(b)\rvert \bigr) \\
&\le (f - h_k)^*(b) + \frac{1}{2t}\int_{b-t}^{b+t}\lvert h_k - h_k(b)\rvert +
\lvert h_k(b) - f(b)\rvert \\
&\le \frac{2}{k} + \frac{1}{2t}\int_{b-t}^{b+t}\lvert h_k - h_k(b)\rvert
\quad (\because b \in B).
\end{aligned}
$$

As $$h_k$$ is continuous, for all $$t > 0$$ sufficiently small,
$$\dfrac{1}{2t}\int_{b-t}^{b+t}\lvert h_k - h_k(b)\rvert < \dfrac{1}{k}$$.

$$\therefore$$ For each $$k \in \mathbb{Z}^+$$,
$$\dfrac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert < \dfrac{3}{k}$$ for all
$$t > 0$$ sufficiently small.

$$\therefore\ \lim_{t \downarrow 0}\dfrac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert
= 0$$ $$\forall b \in B$$.

Now, denote by $$A$$ the set of numbers $$a \in \mathbb{R}$$ such that
$$\lim_{t \downarrow 0}\frac{1}{2t}\int_{a-t}^{a+t}\lvert f - f(a)\rvert$$ does not
exist or is nonzero. Then, $$a \notin B$$, meaning that
$$A \subseteq \mathbb{R} \setminus B$$.

$$\therefore\ \lvert A\rvert \le \lvert \mathbb{R} \setminus B\rvert < 4\delta$$,
and since $$\delta > 0$$ is arbitrary, $$\lvert A\rvert = 0$$. $$\square$$

> **Theorem (Fundamental Theorem of Calculus).** Suppose $$f \in
> \mathcal{L}^1(\mathbb{R})$$. Define $$g : \mathbb{R} \to \mathbb{R}$$ by
> $$g(x) = \int_{-\infty}^{x} f$$. Suppose $$b \in \mathbb{R}$$ and $$f$$ is
> continuous at $$b$$. Then $$g$$ is differentiable at $$b$$ and
> $$g'(b) = f(b)$$.
{: .theorem #thm-ftc }

*Proof.* If $$t \ne 0$$, then

$$
\Bigl\lvert \frac{g(b + t) - g(b)}{t} - f(b)\Bigr\rvert =
\Bigl\lvert \frac{\int_{-\infty}^{b+t}f - \int_{-\infty}^{b}f}{t} - f(b)\Bigr\rvert
= \Bigl\lvert \frac{\int_b^{b+t}(f - f(b))}{t}\Bigr\rvert \le
\sup_{x \in N_{\lvert t\rvert}(b)}\lvert f(x) - f(b)\rvert.
$$

Suppose $$\varepsilon > 0$$. By the continuity of $$f$$ at $$b$$,
$$\sup_{x \in N_{\lvert t\rvert}(b)}\lvert f(x) - f(b)\rvert < \varepsilon$$ for
all $$t$$ sufficiently close to $$0$$.

$$\therefore$$ $$g$$ is differentiable at $$b$$ and $$g'(b) = f(b)$$. $$\square$$

A function in $$\mathcal{L}^1(\mathbb{R})$$ need not be continuous anywhere.
However, our next result states that everything is fine almost everywhere, even
in the absence of continuity of the function being integrated.

> **Theorem (Lebesgue Differentiation Theorem, v2).** Suppose $$f \in
> \mathcal{L}^1(\mathbb{R})$$. Define $$g : \mathbb{R} \to \mathbb{R}$$ by
> $$g(x) = \int_{-\infty}^{x} f$$. Then $$g'(b) = f(b)$$ for almost every
> $$b \in \mathbb{R}$$.
{: .theorem #thm-lebesgue-differentiation-2 }

*Proof.* Suppose $$t \ne 0$$. Then, from the fundamental theorem of calculus,

$$
\Bigl\lvert \frac{g(b + t) - g(b)}{t} - f(b)\Bigr\rvert =
\Bigl\lvert \frac{1}{t}\int_b^{b+t}(f - f(b))\Bigr\rvert \le \frac{1}{\lvert
t\rvert}\int_{b-\lvert t\rvert}^{b+\lvert t\rvert}\lvert f - f(b)\rvert =
2\times\frac{1}{2\lvert t\rvert}\int_{b-\lvert t\rvert}^{b+\lvert
t\rvert}\lvert f - f(b)\rvert \quad \forall b \in \mathbb{R}.
$$

$$\therefore\ \lim_{t \to 0}\dfrac{1}{2\lvert t\rvert}\int_{b-\lvert t\rvert}^{b+\lvert
t\rvert}\lvert f - f(b)\rvert = 0$$ for almost every $$b \in \mathbb{R}$$ (by v1).

$$\therefore\ \lim_{t \to 0}\Bigl\lvert \dfrac{g(b+t) - g(b)}{t} - f(b)\Bigr\rvert
= 0$$ for almost every $$b \in \mathbb{R}$$.

$$\therefore\ g'(b) = f(b)$$ for almost every $$b \in \mathbb{R}$$. $$\square$$

Think of a Lebesgue measurable set $$E \subseteq [0, 1]$$. Could $$E$$ be
constructed so that $$\lvert E \cap [0, b]\rvert = b/2$$ $$\forall b \in [0, 1]$$
in a fashion similar to the Cantor set?

To get a glimpse, consider the set $$E = [0, \frac{1}{4}] \cup [\frac{1}{2},
\frac{3}{4}]$$. Then, for $$b = 0, \frac{1}{2}$$, or $$1$$,
$$\lvert E \cap [0, b]\rvert = b/2$$. Could $$E$$ be expanded so that
$$\lvert E \cap [0, b]\rvert = b/2$$ holds for all $$b \in [0, 1]$$?

> **Theorem (No set constitutes exactly half of each interval).** There does not
> exist a Lebesgue measurable set $$E \subseteq [0, 1]$$ such that
> $$\lvert E \cap [0, b]\rvert = b/2$$ $$\forall b \in [0, 1]$$.
{: .theorem #thm-no-half-set }

*Proof.* Suppose there does exist a Lebesgue measurable set $$E \subseteq
[0, 1]$$ with the property above. Define $$g : \mathbb{R} \to \mathbb{R}$$ by
$$g(b) = \int_{-\infty}^{b}\chi_E$$. $$\therefore\ g(b) = \frac{b}{2}$$
$$\forall b \in [0, 1]$$, meaning that $$g'(b) = \frac{1}{2}$$ $$\forall b \in
(0, 1)$$. But, by the Lebesgue differentiation theorem (v2), $$g'(b) =
\chi_E(b)$$ for almost every $$b \in \mathbb{R}$$, and $$\chi_E$$ never takes on
the value $$\frac{1}{2}$$, which is contradictory. $$\square$$

> **Theorem ($$\mathcal{L}^1(\mathbb{R})$$ function equals its local average
> almost everywhere).** Suppose $$f \in \mathcal{L}^1(\mathbb{R})$$. Then
> $$f(b) = \lim_{t \downarrow 0}\dfrac{1}{2t}\int_{b-t}^{b+t}f$$ for almost every
> $$b \in \mathbb{R}$$.
{: .theorem #thm-local-average }

*Proof.* Suppose $$t > 0$$.

$$
\therefore\ \Bigl\lvert \frac{1}{2t}\int_{b-t}^{b+t}f - f(b)\Bigr\rvert \le
\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert,
$$

so $$\lim_{t \downarrow 0}\bigl\lvert \frac{1}{2t}\int_{b-t}^{b+t}f - f(b)\bigr\rvert
\le \lim_{t \downarrow 0}\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert = 0$$
for almost every $$b$$ (v1).

$$\therefore\ f(b) = \lim_{t \downarrow 0}\dfrac{1}{2t}\int_{b-t}^{b+t}f$$.
$$\square$$

> **Definition (Density).** Suppose $$E \subseteq \mathbb{R}$$. The *density* of
> $$E$$ at a number $$b \in \mathbb{R}$$ is
> $$\displaystyle\lim_{t \downarrow 0}\frac{1}{2t}\bigl\lvert E \cap
> (b - t, b + t)\bigr\rvert$$ if this limit exists. Otherwise the density of
> $$E$$ at $$b$$ is undefined.
{: .definition #def-density }

**Example.** The density of $$[0, 1]$$ at $$b$$ is $$1$$ if $$b \in (0, 1)$$,
$$\frac{1}{2}$$ if $$b = 0$$ or $$b = 1$$, and $$0$$ otherwise.

> **Theorem (Lebesgue Density Theorem).** Suppose $$E \subseteq \mathbb{R}$$ is a
> Lebesgue measurable set. Then the density of $$E$$ is $$1$$ at almost every
> element of $$E$$ and is $$0$$ at almost every element of $$\mathbb{R} \setminus
> E$$.
{: .theorem #thm-lebesgue-density }

*Proof.* Suppose $$\lvert E\rvert < \infty$$, meaning that $$\chi_E \in
\mathcal{L}^1(\mathbb{R})$$. Notice that the density of $$E$$ at $$b$$ is

$$
\frac{1}{2t}\bigl( \lvert E \cap (b - t, b + t)\rvert \bigr) = \frac{1}{2t}
\int_{b-t}^{b+t}\chi_E \quad\text{for all } t > 0 \text{ and } b \in \mathbb{R}.
$$

$$\therefore$$ (by the previous theorem, applied to $$\chi_E$$) the limit is $$1$$
for almost every $$b \in E$$ and $$0$$ for almost every $$b \in \mathbb{R}
\setminus E$$.

Now consider when $$\lvert E\rvert = \infty$$ (and therefore $$\chi_E \notin
\mathcal{L}^1(\mathbb{R})$$). For any $$k \in \mathbb{Z}^+$$, define
$$E_k = E \cap (-k, k)$$. If $$\lvert b\rvert < k$$, then the density of $$E$$ at
$$b$$ equals the density of $$E_k$$ at $$b$$. Applying the $$\lvert E\rvert <
\infty$$ case to $$E_k$$, we observe that there are sets $$F_k \subseteq E_k$$
and $$G_k \subseteq \mathbb{R} \setminus E_k$$ such that $$\lvert F_k\rvert =
\lvert G_k\rvert = 0$$ and $$\forall b \in E_k \setminus F_k$$, the density of
$$E_k$$ at $$b$$ equals $$1$$ and $$\forall c \in (\mathbb{R} \setminus E_k)
\setminus G_k$$, the density of $$E_k$$ at $$c$$ equals $$0$$.

Let $$F = \bigcup_k F_k$$ and $$G = \bigcup_k G_k$$. Then $$\lvert F\rvert =
\lvert G\rvert = 0$$ and the density of $$E$$ is $$1$$ for all elements of
$$E \setminus F$$ and is $$0$$ at every element of $$(\mathbb{R} \setminus E)
\setminus G$$. $$\square$$

The *bad Borel set* (which will immediately appear) leads to a bad Borel
measurable function. Specifically, let $$E$$ be the bad Borel set. Then,
$$\chi_E$$ is a Borel measurable function that is DISCONTINUOUS everywhere.
Furthermore, $$\chi_E$$ cannot be modified on a set of measure $$0$$ to be
continuous anywhere (unlike $$\chi_{\mathbb{Q}}$$). However, since $$\chi_E \in
\mathcal{L}^1(\mathbb{R})$$ (provided $$\lvert E\rvert < \infty$$), the function
$$g$$ defined by $$g(b) = \int_0^b\chi_E$$ is differentiable almost everywhere.

\* Compare this to the $$\lvert E \cap [0, b]\rvert = b/2$$ example.

\* Why does this bad Borel set not contradict the Lebesgue density theorem?

> **Theorem (Constructing a bad Borel set).** There exists a Borel set
> $$E \subseteq \mathbb{R}$$ such that $$0 < \lvert E \cap I\rvert < \lvert
> I\rvert$$ for every nonempty bounded open interval $$I$$.
{: .theorem #thm-bad-borel-set }

*Proof.* We use the following lemma for its proof.

"Suppose $$G$$ is a nonempty open subset of $$\mathbb{R}$$. Then there exists a
closed set $$F \subseteq G \setminus \mathbb{Q}$$ such that $$\lvert F\rvert >
0$$." $$\cdots (\ast)$$

To prove $$(\ast)$$, let $$J$$ be a closed interval contained in $$G$$ such that
$$\lvert J\rvert > 0$$. Also, let $$r_1, r_2, \dots$$ be a list of all the
rational numbers. Let

$$
F = J \setminus \bigcup_k \Bigl( r_k - \frac{\lvert J\rvert}{2^{k+2}},\ r_k +
\frac{\lvert J\rvert}{2^{k+2}} \Bigr).
$$

$$\therefore$$ $$F$$ is closed and $$F \subseteq J \setminus \mathbb{Q}
\subseteq G \setminus \mathbb{Q}$$. Also, as $$J \setminus F \subseteq \bigcup_k
(r_k - \frac{\lvert J\rvert}{2^{k+2}}, r_k + \frac{\lvert J\rvert}{2^{k+2}})$$,
$$\lvert J \setminus F\rvert \le \frac{1}{2}\lvert J\rvert$$.

$$\therefore\ \lvert F\rvert = \lvert J\rvert - \lvert J \setminus F\rvert \ge
\frac{1}{2}\lvert J\rvert > 0$$.

Now, let's construct the set $$E$$ with the desired properties. Let $$I_1, I_2,
\dots$$ be a sequence consisting of all nonempty bounded open intervals of
$$\mathbb{R}$$ with rational endpoints.

Define $$F_0 = \hat{F}_0 = \emptyset$$ and inductively construct sequences
$$F_1, F_2, \dots$$ and $$\hat{F}_1, \hat{F}_2, \dots$$ as follows ($$F_n$$'s and
$$\hat{F}_n$$'s are closed subsets of $$\mathbb{R}$$). Suppose $$n \in
\mathbb{Z}^+$$, and $$F_0, \dots, F_{n-1}$$ and $$\hat{F}_0, \dots,
\hat{F}_{n-1}$$ have been chosen as closed sets that contain no rational
numbers. $$\therefore\ I_n \setminus (\hat{F}_0 \cup \cdots \cup \hat{F}_{n-1})$$
is a nonempty open set (because it contains all rational numbers in $$I_n$$).

Apply lemma $$(\ast)$$ to this open set. Then, there is a closed set (which we
define $$F_n$$) in $$I_n \setminus (\hat{F}_0 \cup \cdots \cup \hat{F}_{n-1})$$
such that $$F_n$$ has no rational numbers and $$\lvert F_n\rvert > 0$$.

Now, apply lemma $$(\ast)$$ to $$I_n \setminus (F_0 \cup \cdots \cup F_n)$$.
Similarly, there exists a closed set $$\hat{F}_n$$ such that $$\hat{F}_n \cap
\mathbb{Q} = \emptyset$$ and $$\lvert \hat{F}_n\rvert > 0$$ (and $$\hat{F}_n
\subseteq I_n \setminus (F_0 \cup \cdots \cup F_n)$$).

Let $$E = \bigcup_k F_k$$. Our construction implies that $$F_k \cap \hat{F}_n =
\emptyset$$ $$\forall$$ pair $$(k, n) \in \mathbb{Z}^{+2}$$. Thus $$E \cap
\hat{F}_n = \emptyset$$ $$\forall n \in \mathbb{Z}^+$$.

$$\therefore\ \hat{F}_n \subseteq I_n \setminus E$$ $$\forall n \in
\mathbb{Z}^+$$.

Suppose $$I$$ is a nonempty bounded open interval. Then, $$I_n \subseteq I$$ for
some $$n \in \mathbb{Z}^+$$.

$$
\therefore\ 0 < \lvert F_n\rvert \le \lvert E \cap I_n\rvert \le \lvert E \cap
I\rvert = \lvert I\rvert - \lvert I \setminus E\rvert \le \lvert I\rvert -
\lvert \hat{F}_n\rvert < \lvert I\rvert \quad (\because \lvert \hat{F}_n\rvert >
0\ \forall n \in \mathbb{Z}^+). \qquad\square
$$

## Exercises

For $$f \in \mathcal{L}^1(\mathbb{R})$$ and $$I$$ an interval of $$\mathbb{R}$$
with $$0 < \lvert I\rvert < \infty$$, let $$f_I$$ denote the average of $$f$$ on
$$I$$: $$f_I = \frac{1}{\lvert I\rvert}\int_I f$$.

> **Exercise 1.** Suppose $$f \in \mathcal{L}^1(\mathbb{R})$$. Prove that
>
> $$
> \lim_{t \downarrow 0}\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f_{[b-t,b+t]}\rvert
> = 0
> $$
>
> for almost every $$b \in \mathbb{R}$$.
{: .problem #ex-4b-1 }

*Solution.* By the Lebesgue differentiation theorem,
$$\lim_{t \downarrow 0}\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert = 0$$
for almost every $$b \in \mathbb{R}$$.

Also, for every $$b \in \mathbb{R}$$ and $$t > 0$$,

$$
\lvert f_{[b-t,b+t]} - f(b)\rvert = \Bigl\lvert \frac{1}{2t}\int_{b-t}^{b+t}(f -
f(b))\Bigr\rvert \le \frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert.
$$

$$\therefore$$ For almost every $$b \in \mathbb{R}$$, $$f_{[b-t,b+t]} \to f(b)$$,
sending $$t \to 0^+$$. By simple calculations, we know that the set of
$$b \in \mathbb{R}$$ where both limits hold also covers almost every real number
of $$\mathbb{R}$$ (the complement of an intersection of two sets whose
complements are null is a union of two null sets). Let that set be $$A$$.

Fix $$b \in A$$. $$\forall \varepsilon > 0$$, $$\exists t^* > 0$$ s.t.
$$\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert < \frac{1}{2}\varepsilon$$ and
$$\lvert f(b) - f_{[b-t,b+t]}\rvert < \frac{\varepsilon}{2}$$ $$\forall 0 < t <
t^*$$.

$$
\therefore\ \frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f_{[b-t,b+t]}\rvert \le
\frac{1}{2t}\Bigl( \int_{b-t}^{b+t}\lvert f - f(b)\rvert + \int_{b-t}^{b+t}
\lvert f(b) - f_{[b-t,b+t]}\rvert \Bigr) < \varepsilon
$$

$$\forall 0 < t < t^*$$.

$$\therefore\ \lim_{t \downarrow 0}\dfrac{1}{2t}\int_{b-t}^{b+t}\lvert f -
f_{[b-t,b+t]}\rvert = 0$$.

> **Exercise 2.** Suppose $$f \in \mathcal{L}^1(\mathbb{R})$$. Prove that
>
> $$
> \lim_{t \downarrow 0}\sup\Bigl\{ \frac{1}{\lvert I\rvert}\int_I \lvert f -
> f_I\rvert : I \text{ is an interval of length } t \text{ containing } b
> \Bigr\} = 0
> $$
>
> for almost every $$b \in \mathbb{R}$$.
{: .problem #ex-4b-2 }

*Solution.* Denote by $$J(b, t)$$ the set of intervals of length $$t$$ containing
$$b$$. For $$I \in J(b, t)$$, $$\lvert I\rvert = t$$ and
$$I \subseteq [b - t, b + t]$$. Then, for every $$I \in J(b, t)$$,

$$
\frac{1}{\lvert I\rvert}\int_I \lvert f - f_I\rvert \le \frac{1}{t}\int_I
\lvert f - f(b)\rvert + \lvert f(b) - f_I\rvert.
$$

Here, $$\dfrac{1}{t}\displaystyle\sup_{I \in J(b,t)}\int_I \lvert f - f(b)\rvert
\le \dfrac{1}{t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert \xrightarrow{t \to 0} 0$$
for almost every $$b \in \mathbb{R}$$, as $$\forall I \in J(b, t)$$,
$$I \subseteq [b - t, b + t]$$ (the right side is $$2 \times
\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert$$, which tends to $$0$$ by the
Lebesgue differentiation theorem).

Also, $$\forall I \in J(b, t)$$,

$$
\lvert f(b) - f_I\rvert = \frac{1}{t}\Bigl\lvert \int_I (f(b) - f)\Bigr\rvert \le
\frac{1}{t}\int_I \lvert f - f(b)\rvert \le \frac{1}{t}\int_{b-t}^{b+t}\lvert f
- f(b)\rvert \xrightarrow{t \to 0} 0
$$

for almost every $$b \in \mathbb{R}$$. Both bounds are uniform in $$I \in
J(b, t)$$, so the supremum tends to $$0$$ for almost every $$b$$.

> **Exercise 3.** Suppose $$f : \mathbb{R} \to \mathbb{R}$$ is a Lebesgue
> measurable function such that $$f^2 \in \mathcal{L}^1(\mathbb{R})$$. Prove that
>
> $$
> \lim_{t \downarrow 0}\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert^2 = 0
> $$
>
> for almost every $$b \in \mathbb{R}$$.
{: .problem #ex-4b-3 }

*Solution.* Since $$f^2 \in \mathcal{L}^1(\mathbb{R})$$, by the Cauchy–Schwarz
inequality on bounded intervals, $$f$$ is integrable on every bounded interval,
$$\bigl(\int_{-N}^{N}\lvert f\rvert\bigr)^2 \le 2N\int f^2 < \infty$$. Applying
the Lebesgue differentiation theorem to $$f\chi_{(-N,N)} \in
\mathcal{L}^1(\mathbb{R})$$ for each $$N \in \mathbb{Z}^+$$ (and taking the union
of the exceptional null sets), we get $$\frac{1}{2t}\int_{b-t}^{b+t}f \to f(b)$$
for almost every $$b \in \mathbb{R}$$. Also, applying it to $$f^2 \in
\mathcal{L}^1(\mathbb{R})$$, $$\frac{1}{2t}\int_{b-t}^{b+t}f^2 \to f(b)^2$$ for
almost every $$b$$.

Since $$\lvert f - f(b)\rvert^2 = f^2 - 2f(b)f + f(b)^2 = (f^2 - f(b)^2) -
2f(b)(f - f(b))$$,

$$
\frac{1}{2t}\int_{b-t}^{b+t}\lvert f - f(b)\rvert^2 =
\frac{1}{2t}\int_{b-t}^{b+t}(f^2 - f(b)^2) - 2f(b)\Bigl( \frac{1}{2t}\int_{b-t}^{b+t}f
- f(b)\Bigr) \xrightarrow{t \to 0} 0
$$

for almost every $$b \in \mathbb{R}$$.

> **Exercise 4.** Prove that the Lebesgue Differentiation Theorem (v2) still
> holds if the hypothesis that $$\int_{-\infty}^{\infty}\lvert f\rvert < \infty$$
> is weakened to the requirement that $$\int_{-\infty}^{x}\lvert f\rvert <
> \infty$$ for all $$x \in \mathbb{R}$$.
{: .problem #ex-4b-4 }

*Solution.* Fix $$x_0 \in \mathbb{R}$$ and define $$\tilde{f}$$ as

$$
\tilde{f}(x) = \begin{cases} 0 & \text{if } x > x_0, \\ f(x) & \text{otherwise.}
\end{cases}
$$

Then $$\int\lvert \tilde{f}\rvert\,d\lambda = \int_{-\infty}^{x_0}\lvert f\rvert <
\infty$$. $$\therefore$$ For every $$x_0 \in \mathbb{R}$$, $$\tilde{f} \in
\mathcal{L}^1(\mathbb{R})$$, implying that by letting $$g(x) =
\int_{-\infty}^{x}f$$ (which equals $$\int_{-\infty}^{x}\tilde{f}$$ for
$$x \le x_0$$), $$g'(x) = f(x)$$ for almost every $$x < x_0$$ by the Lebesgue
differentiation theorem.

Let $$x_0$$ take the values of a countable sequence that diverges to $$\infty$$
(for example $$x_0 = n$$). Then, $$g'(x) = f(x)$$ must hold for almost every
$$x \in \mathbb{R}$$ (a countable union of null exceptional sets is null).

> **Exercise 7.** Give an example of a Borel subset of $$\mathbb{R}$$ whose
> density at $$0$$ is not defined.
{: .problem #ex-4b-7 }

*Solution.* Let $$E = \bigcup_{n=0}^{\infty}\bigl[ (\frac{1}{3})^{2n+1},
(\frac{1}{3})^{2n} \bigr]$$.

$$\therefore$$ $$\lim_{t \downarrow 0}\dfrac{\lvert E \cap (-t, t)\rvert}{2t}$$ does
not exist, since $$(-(\frac{1}{3})^{2k}, (\frac{1}{3})^{2k})$$ and
$$(-(\frac{1}{3})^{2k+1}, (\frac{1}{3})^{2k+1})$$ give different values for
density. Indeed, $$\lvert E \cap (0, 3^{-2k})\rvert = \sum_{n \ge k}(3^{-2n} -
3^{-2n-1}) = \frac{3}{4}3^{-2k}$$, so the quotient at $$t = 3^{-2k}$$ is
$$\frac{3}{8}$$, while $$\lvert E \cap (0, 3^{-2k-1})\rvert = \frac{3}{4}3^{-2k-2}$$,
so the quotient at $$t = 3^{-2k-1}$$ is $$\frac{1}{8}$$.

> **Exercise 10.** Suppose $$E$$ is a Lebesgue measurable subset of
> $$\mathbb{R}$$ such that the density of $$E$$ equals $$1$$ at every element of
> $$E$$ and equals $$0$$ at every element of $$\mathbb{R} \setminus E$$. Prove
> that $$E = \emptyset$$ or $$E = \mathbb{R}$$.
{: .problem #ex-4b-10 }

*Solution.* Suppose $$E$$ is nonempty. For every $$b \notin E$$,

$$
0 = \lim_{t \downarrow 0}\frac{\lvert E \cap (b - t, b + t)\rvert}{2t} =
\lim_{t \downarrow 0}\frac{1}{2t}\int_{b-t}^{b+t}\chi_E.
$$

Also, for any $$a \in \mathbb{R}$$, letting
$$G(x) = \int_a^x\chi_{\mathbb{R} \setminus E}$$, $$G'(b) = 0$$ $$\forall b \in
\mathbb{R} \setminus E$$. Also, for any $$a \in \mathbb{R}$$, letting
$$F(x) = \int_a^x\chi_E$$, $$F'(b) = 1$$ $$\forall b \in E$$. (One-sided
quotients are controlled by the symmetric ones: for $$b \in E$$,
$$\frac{1}{t}\lvert (b, b+t) \setminus E\rvert \le 2\cdot\frac{1}{2t}\lvert (b-t,
b+t) \setminus E\rvert \to 0$$, and similarly on the left and at $$b \notin E$$.)
Also, we find that $$F(x) + G(x) = \int_a^x 1 = x - a$$ $$\forall x \in
\mathbb{R}$$, so $$F$$ is differentiable at every point with $$F' = \chi_E$$
everywhere.

For a given $$b > a$$, the MVT states that there is some $$c \in (a, b)$$ s.t.

$$
\chi_E(c) = F'(c) = \frac{F(b) - F(a)}{b - a} = \frac{\lvert E \cap (a,
b)\rvert}{b - a}.
$$

$$\therefore\ \lvert E \cap (a, b)\rvert = b - a$$ or $$0$$ $$\forall b > a$$.

$$\therefore$$ If $$\lvert E \cap (a, b)\rvert = b - a$$, then the density of
every point in $$(a, b)$$ must be $$1$$, and if $$0$$, it must be $$(a, b)
\subseteq \mathbb{R} \setminus E$$ (up to a null set). These hold only for
trivial cases $$E = \emptyset$$ or $$\mathbb{R}$$.

To see this last step, suppose $$p \in E$$ and $$q \notin E$$, say $$p < q$$ (the
other case is symmetric). Let $$s = \sup\{x \ge p : \lvert E \cap (p, x)\rvert =
x - p\}$$. Since $$F'(p) = 1$$, $$\lvert E \cap (p, x)\rvert > 0$$ for small
$$x$$, so $$(p, x)$$ is full and $$s > p$$; and $$(p, s)$$ is full. If
$$s > q$$, then the density of $$E$$ at $$q$$ would be $$1$$, not $$0$$; so
$$s \le q < \infty$$. For small $$t > 0$$, $$(s, s + t)$$ is either full or null;
if it were full for all small $$t$$, then $$(p, s + t)$$ would be full,
contradicting the definition of $$s$$. So it is null for small $$t$$, and then the
density of $$E$$ at $$s$$ is $$\frac{1}{2}$$, which is neither $$1$$ nor $$0$$
(whether or not $$s \in E$$): a contradiction.

## References

- Sheldon Axler, *Measure, Integration & Real Analysis* — Section 4B and
  Exercises 4B. The exercise statements are quoted from the book.
- The notes and the exercise answers are mine, typeset from my handwritten
  notebook. The structure of each answer is unchanged; small slips in the
  answers are corrected, and answers that stopped short are completed along
  the same lines. I did not attempt Exercises 5, 6, 8 and 9, so they are not
  here.
