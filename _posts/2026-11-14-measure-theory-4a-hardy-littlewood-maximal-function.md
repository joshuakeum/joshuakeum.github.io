---
title: "Measure Theory and Real Analysis: 4A Hardy–Littlewood Maximal Function"
date: 2026-11-14 14:40:00 +0900
categories: [Study Notes, Measure Theory and Real Analysis]
tags: [markov inequality, chebyshev, vitali covering lemma, maximal function, maximal inequality, differentiation, exercises]
description: Markov's inequality, the Vitali Covering Lemma, the Hardy–Littlewood maximal function and the maximal inequality, with worked exercises 2, 3, 7, 8, 11, 12 and 14. Section 4A of Axler's Measure, Integration & Real Analysis.
math: true
mermaid: false
render_with_liquid: false
---

> Typeset from my handwritten notes for section 4A of Axler's *Measure,
> Integration & Real Analysis*. The exercise statements are the textbook's;
> the answers are mine, as I wrote them. Where an answer of mine stopped
> short, the end is completed along the same lines. Part of the
> [course overview](/posts/measure-theory-overview/).
{: .prompt-info }

## Notes

> **Theorem (Markov's inequality).** Suppose $$(X, \mathcal{S}, \mu)$$ is a
> measure space and $$h \in \mathcal{L}^1(\mu)$$. Then $$\forall c > 0$$,
>
> $$
> \mu(\{x \in X : \lvert h(x)\rvert \ge c\}) \le \frac{1}{c} \lVert h\rVert_1.
> $$
{: .theorem #thm-markov }

*Note:* Bounds tail probability (in terms of probability distribution
functions). There are other more fascinating theorems for capping tail
probability.

*Proof.* Suppose $$c > 0$$.

$$
\begin{aligned}
\mu(\{x \in X : \lvert h(x)\rvert \ge c\})
&= \int_{\{x \in X : \lvert h(x)\rvert \ge c\}} d\mu \\
&= \frac{1}{c} \int_{\{x \in X : \lvert h(x)\rvert \ge c\}} c\,d\mu \\
&\le \frac{1}{c} \int_{\{x \in X : \lvert h(x)\rvert \ge c\}} \lvert h\rvert\,d\mu \\
&\le \frac{1}{c} \lVert h\rVert_1. \qquad\square
\end{aligned}
$$

> **Definition ($$n$$ times a bounded nonempty open interval).** Suppose $$I$$ is
> a bounded nonempty open interval of $$\mathbb{R}$$. Then $$n * I$$ denotes the
> open interval with the same center as $$I$$ and $$n$$ times its length.
{: .definition #def-n-times-interval }

> **Theorem (Vitali Covering Lemma).** Suppose $$I_1, \dots, I_n$$ is a list of
> bounded nonempty open intervals of $$\mathbb{R}$$. Then $$\exists$$ a disjoint
> sublist $$I_{k_1}, \dots, I_{k_m}$$ s.t.
>
> $$
> I_1 \cup \cdots \cup I_n \subseteq (3 * I_{k_1}) \cup \cdots \cup (3 * I_{k_m}).
> $$
{: .theorem #thm-vitali }

**Example.** Suppose $$n = 4$$ and $$I_1 = (0, 10)$$, $$I_2 = (9, 15)$$,
$$I_3 = (14, 22)$$, $$I_4 = (21, 31)$$. $$3 * I_1 = (-10, 20)$$ and
$$3 * I_4 = (11, 41)$$. Thus,
$$\bigcup_{i=1}^{4} I_i \subseteq (3 * I_1) \cup (3 * I_4)$$.

*Proof.* Let $$k_1$$ be s.t. $$\lvert I_{k_1}\rvert = \max\{\lvert I_1\rvert,
\dots, \lvert I_n\rvert\}$$. Suppose $$k_1, \dots, k_j$$ have been chosen. Let
$$k_{j+1}$$ be s.t. $$\lvert I_{k_{j+1}}\rvert$$ is as large as possible subject
to the condition that $$I_{k_1}, \dots, I_{k_{j+1}}$$ are disjoint. If there is
no choice of $$k_{j+1}$$ s.t. $$I_{k_1}, \dots, I_{k_{j+1}}$$ are disjoint, then
it ends. **This is called the GREEDY algorithm.** Because we start with a finite
list, the procedure must eventually end after some finite number of choices.

Suppose $$j \in \{1, \dots, n\}$$. To complete the proof, we must show that

$$
I_j \subseteq (3 * I_{k_1}) \cup \cdots \cup (3 * I_{k_m}).
$$

If $$j \in \{k_1, \dots, k_m\}$$, it obviously holds. Assume
$$j \notin \{k_1, \dots, k_m\}$$. Now, as $$\exists \alpha \in \{k_1, \dots,
k_m\}$$ s.t. $$I_\alpha \cap I_j \ne \emptyset$$, let $$I_{k_L}$$ be the first
interval on this list not disjoint from $$I_j$$, making
$$I_j \cap I_k = \emptyset$$ $$\forall k \in \{k_1, \dots, k_{L-1}\}$$. Also, we
find that since $$j$$ was not chosen in step $$L$$,
$$\lvert I_{k_L}\rvert \ge \lvert I_j\rvert$$, which gives

$$
I_j \subseteq 3 * I_{k_L} \subseteq (3 * I_{k_1}) \cup \cdots \cup (3 * I_{k_m}).
\qquad\square
$$

> **Definition (Hardy–Littlewood maximal function; $$h^*$$).** Suppose
> $$h : \mathbb{R} \to \mathbb{R}$$ is a Lebesgue measurable function. Then the
> *Hardy–Littlewood maximal function* of $$h$$ is the function
> $$h^* : \mathbb{R} \to [0, \infty]$$ defined by
>
> $$
> h^*(b) = \sup_{t > 0} \frac{1}{2t} \int_{b-t}^{b+t} \lvert h\rvert.
> $$
{: .definition #def-maximal-function }

In other words, $$h^*(b)$$ is the supremum over all bounded intervals centered
at $$b$$ of the average of $$\lvert h\rvert$$ on those intervals.

**Example.** Consider $$\chi_{[0,1]}$$. If $$0 < b < 1$$, then
$$(\chi_{[0,1]})^*(b) = 1$$. If $$b \le 0$$,

$$
(\chi_{[0,1]})^*(b) = \sup_{t > 0}
\begin{cases}
0 & (0 < t \le \lvert b\rvert) \\
\frac{1}{2} + \frac{b}{2t} & (-b \le t \le 1 - b) \\
\frac{1}{2t} & (t > 1 - b)
\end{cases}
= \frac{1}{2(1 - b)}.
$$

Similarly, if $$b \ge 1$$,

$$
(\chi_{[0,1]})^*(b) = \sup_{t > 0}
\begin{cases}
0 & (0 < t < b - 1) \\
\frac{1}{2} + \frac{1 - b}{2t} & (b - 1 \le t \le b) \\
\frac{1}{2t} & (t > b)
\end{cases}
= \frac{1}{2b}.
$$

$$
\therefore\ (\chi_{[0,1]})^*(b) =
\begin{cases}
\frac{1}{2(1 - b)} & (b \le 0) \\
1 & (0 < b < 1) \\
\frac{1}{2b} & (b \ge 1).
\end{cases}
$$

![Graph of the maximal function of the indicator of [0, 1]: rising to 1/2 at 0, equal to 1 on (0, 1), and falling from 1/2 at 1](/assets/img/measure-theory/maximal-indicator.png){: width="520" }

> **Theorem.** If $$h : \mathbb{R} \to \mathbb{R}$$ is Lebesgue measurable and
> $$c \in \mathbb{R}$$, then $$\{b \in \mathbb{R} : h^*(b) > c\}$$ is an open
> subset of $$\mathbb{R}$$.
{: .theorem #thm-maximal-open }

*Proof.* If $$b \in \mathbb{R}$$ s.t. $$h^*(b) > c$$, $$\exists t > 0$$ s.t.

$$
I = \int_{b-t}^{b+t} (\lvert h\rvert - c) = \int_{b-t}^{b+t} g > 0,
$$

letting $$g = \lvert h\rvert - c$$. (If $$\int_{b-t}^{b+t} \lvert h\rvert =
\infty$$, then every $$b'$$ near $$b$$ has a centered interval containing
$$(b - t, b + t)$$, so $$h^*(b') = \infty > c$$. So assume it is finite.) As
integrals on small sets are small, $$\forall \varepsilon > 0$$,
$$\exists \delta(\varepsilon) > 0$$ s.t. $$\forall$$ Lebesgue measurable subset
$$A \subseteq (b - t, b + t)$$ s.t. $$\lvert A\rvert \le 2\delta(\varepsilon)$$,
$$\bigl\lvert \int_A g\,d\lambda \bigr\rvert < \varepsilon$$.

Suppose $$A, B \subseteq (b - t, b + t)$$ s.t.
$$\lvert (A \setminus B) \cup (B \setminus A)\rvert \le 2\delta(\varepsilon)$$.
Then,

$$
\Bigl\lvert \int_A g\,d\lambda - \int_B g\,d\lambda \Bigr\rvert
= \Bigl\lvert \int_{A \setminus B} g\,d\lambda - \int_{B \setminus A} g\,d\lambda \Bigr\rvert
\le \Bigl\lvert \int_{A \setminus B} g\,d\lambda \Bigr\rvert
+ \Bigl\lvert \int_{B \setminus A} g\,d\lambda \Bigr\rvert < 2\varepsilon,
$$

because $$\lvert A \setminus B\rvert \le 2\delta(\varepsilon)$$ and
$$\lvert B \setminus A\rvert \le 2\delta(\varepsilon)$$. Now, let
$$A = (b - t, b + t)$$ and $$\varepsilon = I/2$$.

$$
\therefore\ \Bigl\lvert \int_{(b-t,\,b+t)} g\,d\lambda - \int_B g\,d\lambda \Bigr\rvert < I.
$$

$$
\therefore\ I - \int_B g\,d\lambda < I \implies \int_B g\,d\lambda > 0
\quad\text{if}\quad \lvert (b - t, b + t) \setminus B\rvert \le 2\delta(I/2).
$$

Now, pick $$0 < r' < t$$ s.t. $$t - r' \le \delta(I/2)$$, and let $$r = t - r'$$.
Consider the neighborhood $$N_r(b)$$. $$\forall b' \in N_r(b)$$,
$$N_{r'}(b') \subseteq (b - t, b + t)$$ since $$r + r' \le t$$. Here,
$$\lvert (b - t, b + t) \setminus (b' - r', b' + r')\rvert \le 2\delta(I/2)$$,
meaning that $$\int_{b'-r'}^{b'+r'} g\,d\lambda > 0$$
$$\forall b' \in (b - r, b + r)$$. Hence $$h^*(b') > c$$. $$\square$$

Suppose $$h \in \mathcal{L}^1(\mathbb{R})$$ and $$c > 0$$. Markov's inequality
estimates the size of the set on which $$\lvert h\rvert$$ is larger than $$c$$.
Our next result estimates the size of the set on which $$h^*$$ is larger than
$$c$$. This next result is considerably deeper than Markov's inequality.

> **Theorem (Hardy–Littlewood maximal inequality).** Suppose
> $$h \in \mathcal{L}^1(\mathbb{R})$$. Then $$\forall c > 0$$,
>
> $$
> \lvert \{b \in \mathbb{R} : h^*(b) > c\}\rvert \le \frac{3}{c} \lVert h\rVert_1.
> $$
{: .theorem #thm-maximal-inequality }

*Proof.* Suppose $$F$$ is a closed bounded subset of
$$\{b \in \mathbb{R} : h^*(b) > c\}$$. Considering the inner measure of
$$\{b \in \mathbb{R} : h^*(b) > c\}$$, since it is an open subset of
$$\mathbb{R}$$, $$\sup \lvert F\rvert = \lvert \{b \in \mathbb{R} : h^*(b) >
c\}\rvert$$. Thus, it is sufficient to show that
$$\lvert F\rvert \le \frac{3}{c} \lVert h\rVert_1$$.

$$\forall b \in F$$, $$\exists t_b > 0$$ s.t.
$$\dfrac{1}{2t_b} \int_{b-t_b}^{b+t_b} \lvert h\rvert > c$$, as $$h^*(b) > c$$.

$$
\therefore\ F \subseteq \bigcup_{b \in F} (b - t_b, b + t_b).
$$

The Heine–Borel theorem tells that this open cover of a closed bounded set has a
finite subcover. $$\therefore\ \exists b_1, \dots, b_n \in F$$ s.t.
$$F \subseteq \bigcup_{i=1}^{n} (b_i - t_{b_i}, b_i + t_{b_i})$$. Relabel
$$I_i = (b_i - t_{b_i}, b_i + t_{b_i})$$. Now by the Vitali Covering Lemma, the
list $$I_1, \dots, I_n$$ has a disjoint sublist $$I_{k_1}, \dots, I_{k_m}$$ s.t.
$$\bigcup_i I_i \subseteq \bigcup_{j=1}^{m} (3 * I_{k_j})$$.

$$
\begin{aligned}
\therefore\ \lvert F\rvert
&\le \Bigl\lvert \bigcup_i I_i \Bigr\rvert
\le \Bigl\lvert \bigcup_{j=1}^{m} (3 * I_{k_j}) \Bigr\rvert
\le \sum_{j=1}^{m} \lvert 3 * I_{k_j}\rvert
= 3 \sum_{j=1}^{m} \lvert I_{k_j}\rvert \\
&= \frac{3}{c} \sum_{j=1}^{m} c \lvert I_{k_j}\rvert
\le \frac{3}{c} \sum_{j=1}^{m} \int_{I_{k_j}} \lvert h\rvert
\le \frac{3}{c} \int \lvert h\rvert = \frac{3}{c} \lVert h\rVert_1
\end{aligned}
$$

($$\because I_{k_1}, \dots, I_{k_m}$$ are disjoint). $$\square$$

## Exercises

> **Exercise 2.** Suppose $$(X, \mathcal{S}, \mu)$$ is a measure space with
> $$\mu(X) = 1$$ and $$h \in \mathcal{L}^1(\mu)$$. Prove that
>
> $$
> \mu\Bigl(\Bigl\{x \in X : \Bigl\lvert h(x) - \int h\,d\mu \Bigr\rvert \ge c
> \Bigr\}\Bigr) \le \frac{1}{c^2} \Bigl( \int h^2\,d\mu - \Bigl( \int h\,d\mu
> \Bigr)^2 \Bigr)
> $$
>
> for all $$c > 0$$.
{: .problem #ex-4a-2 }

*Solution.* (Chebyshev's inequality.) If $$\int h^2\,d\mu = \infty$$, there is
nothing to prove. Otherwise, by Markov's inequality,

$$
\begin{aligned}
\mu\Bigl(\Bigl\{x \in X : \Bigl\lvert h(x) - \int h\,d\mu \Bigr\rvert \ge c \Bigr\}\Bigr)
&= \mu\Bigl(\Bigl\{x \in X : \Bigl( h(x) - \int h\,d\mu \Bigr)^2 \ge c^2 \Bigr\}\Bigr) \\
&\le \frac{1}{c^2} \int \Bigl( h - \int h\,d\mu \Bigr)^2 d\mu \\
&= \frac{1}{c^2} \Bigl( \int h^2\,d\mu - \Bigl( \int h\,d\mu \Bigr)^2 \Bigr),
\end{aligned}
$$

where the last step uses $$\mu(X) = 1$$.

> **Exercise 3.** Suppose $$(X, \mathcal{S}, \mu)$$ is a measure space. Suppose
> $$h \in \mathcal{L}^1(\mu)$$ and $$\lVert h\rVert_1 > 0$$. Prove that there is at
> most one number $$c \in (0, \infty)$$ such that
>
> $$
> \mu(\{x \in X : \lvert h(x)\rvert \ge c\}) = \frac{1}{c} \lVert h\rVert_1.
> $$
{: .problem #ex-4a-3 }

*Solution.* Suppose $$c$$ satisfies the equality, and let
$$E = \{x \in X : \lvert h(x)\rvert \ge c\}$$. Then
$$c\,\mu(E) = \lVert h\rVert_1 < \infty$$. Let $$s$$ be the essential supremum of
$$\lvert h\rvert$$, i.e. the supremum of $$\lvert h\rvert$$ ignoring sets of
measure $$0$$.

If $$s < c$$, then trivially $$\mu(E) = 0$$, so $$\lVert h\rVert_1 = 0$$. Thus,
contradiction.

If $$s > c$$, then $$\lvert h\rvert > c$$ on a set of positive measure, so
$$\int_E \lvert h\rvert\,d\mu > c\,\mu(E)$$, and

$$
\lVert h\rVert_1 \ge \int_E \lvert h\rvert\,d\mu > c\,\mu(E) = \lVert h\rVert_1,
$$

which is a contradiction.

Thus, $$s = c$$ for the equality to hold. In other words, $$s$$ cannot be two
distinct real numbers at the same time, so there is at most one such $$c$$.

> **Exercise 7.** Find a formula for the Hardy–Littlewood maximal function of the
> characteristic function of $$[0, 1] \cup [2, 3]$$.
{: .problem #ex-4a-7 }

*Solution.* Let $$h = \chi_{[0,1] \cup [2,3]}$$. Then

$$
h^*(b) =
\begin{cases}
\frac{1}{3 - b} & (b \le -1) \\
\frac{1}{2(1 - b)} & (-1 < b \le 0) \\
1 & (0 < b < 1) \\
1 - \frac{1}{2b} & (1 \le b \le \frac{3}{2}) \\
1 - \frac{1}{2(3 - b)} & (\frac{3}{2} < b \le 2) \\
1 & (2 < b < 3) \\
\frac{1}{2(b - 2)} & (3 \le b < 4) \\
\frac{1}{b} & (b \ge 4).
\end{cases}
$$

Far from the two intervals, the best interval is the one reaching across both of
them; closer in, it is the one covering only the nearer one.

![Left: the indicator of [0, 1] union [2, 3]. Right: its maximal function, equal to 1 inside the two intervals, with a peak of 2/3 at 3/2](/assets/img/measure-theory/maximal-two-intervals.png)

> **Exercise 8.** Find a formula for the Hardy–Littlewood maximal function of the
> function $$h : \mathbb{R} \to [0, \infty)$$ defined by
>
> $$
> h(x) = \begin{cases} x & \text{if } 0 \le x \le 1, \\ 0 & \text{otherwise.}
> \end{cases}
> $$
{: .problem #ex-4a-8 }

*Solution.*

① If $$b < 0$$,

$$
\sup_{t > 0} \frac{1}{2t} \int_{b-t}^{b+t} \lvert h\rvert
= \sup_{-b \le t \le 1 - b} \frac{1}{4} \Bigl( t + 2b + \frac{b^2}{t} \Bigr)
= \frac{1}{4(1 - b)}.
$$

② If $$0 \le b < \frac{1}{2}$$,

$$
\sup_{t > 0} \frac{1}{2t} \int_{b-t}^{b+t} \lvert h\rvert
= \sup
\begin{cases}
b & (0 < t \le b) \\
\frac{1}{4t} (b + t)^2 & (b < t \le 1 - b)
\end{cases}
= \frac{1}{4(1 - b)}.
$$

③ If $$\frac{1}{2} \le b < 1$$,

$$
h^*(b) = \sup
\begin{cases}
b & (0 < t \le 1 - b) \\
\frac{1}{4t} \{1 - (b - t)^2\} & (1 - b < t \le b)
\end{cases}
= b.
$$

④ If $$b \ge 1$$, the derivative shows that the maximum is at
$$t = \sqrt{b^2 - 1}$$ (at $$b = 1$$, it is the limit as $$t \to 0$$):

$$
h^*(b) = \sup_{t \in (b-1,\, b)} \frac{1}{4t} \bigl(1 - (b - t)^2\bigr)
= \frac{1 - \bigl(b - \sqrt{b^2 - 1}\bigr)^2}{4\sqrt{b^2 - 1}}
= \frac{1}{2} \bigl(b - \sqrt{b^2 - 1}\bigr).
$$

In ① to ③, larger values of $$t$$ than those listed only lower the average.

![Left: the function h(x) = x on [0, 1]. Right: its maximal function, rising to 1/2 at 1/2, then equal to b up to 1, and falling from 1/2 at 1](/assets/img/measure-theory/maximal-ramp.png)

$$\circledast$$ Think of the Hardy–Littlewood maximal function as the function
that maximizes the slope of the secant over the $$N_t(b)$$ neighborhood of
$$\lvert h\rvert$$'s primitive function (역도함수; 원시함수).

> **Exercise 11.** Give an example of a Borel measurable function
> $$h : \mathbb{R} \to [0, \infty)$$ such that $$h^*(b) < \infty$$ for all
> $$b \in \mathbb{R}$$ but $$\sup\{h^*(b) : b \in \mathbb{R}\} = \infty$$.
{: .problem #ex-4a-11 }

*Solution.* Start from $$h(x) = \lvert x\rvert$$, but keep it only on very thin
intervals:

$$
h(x) = \lvert x\rvert\,\chi_E(x), \qquad E = \bigcup_{n=1}^{\infty} [n, n + 2^{-n}].
$$

Then $$\int h\,d\lambda \le \sum_{n=1}^{\infty} (n + 1) 2^{-n} < \infty$$. For
each $$b$$, $$h$$ is bounded near $$b$$, so the averages over small intervals are
bounded, and the averages over large intervals are at most
$$\lVert h\rVert_1 / 2t$$. Thus $$h^*(b) < \infty$$. But if $$b$$ is the midpoint
of $$[n, n + 2^{-n}]$$, the average of $$h$$ over that interval is at least
$$n$$, so $$h^*(b) \ge n$$. Hence $$\sup h^* = \infty$$.

> **Exercise 12.** Show that
> $$\lvert \{b \in \mathbb{R} : h^*(b) = \infty\}\rvert = 0$$ for every
> $$h \in \mathcal{L}^1(\mathbb{R})$$.
{: .problem #ex-4a-12 }

*Solution.* For any $$h \in \mathcal{L}^1(\mathbb{R})$$ and every $$c > 0$$,
$$\{b : h^*(b) = \infty\} \subseteq \{b : h^*(b) > c\}$$, so

$$
\lvert \{b \in \mathbb{R} : h^*(b) = \infty\}\rvert \le \frac{3}{c} \int \lvert
h\rvert\,d\lambda \xrightarrow{c \to \infty} 0.
$$

> **Exercise 14.** Suppose $$h \in \mathcal{L}^1(\mathbb{R})$$. Prove that
>
> $$
> \lvert \{b \in \mathbb{R} : h^*(b) \ge c\}\rvert \le \frac{3}{c} \lVert h\rVert_1
> $$
>
> for every $$c > 0$$.
{: .problem #ex-4a-14 }

*Solution.* Taking $$n > 1/c$$ so that $$c - \frac{1}{n} > 0$$,

$$
\begin{aligned}
\lvert \{b \in \mathbb{R} : h^*(b) \ge c\}\rvert
&= \Bigl\lvert \bigcap_{n > 1/c} \Bigl\{b \in \mathbb{R} : h^*(b) > c - \frac{1}{n}
\Bigr\} \Bigr\rvert \\
&\le \inf_{n > 1/c} \frac{3}{c - \frac{1}{n}} \lVert h\rVert_1
= \frac{3}{c} \lVert h\rVert_1.
\end{aligned}
$$

## References

- Sheldon Axler, *Measure, Integration & Real Analysis* — Section 4A and
  Exercises 4A. The exercise statements are quoted from the book.
- The notes and the exercise answers are mine, typeset from my handwritten
  notebook. The structure of each answer is unchanged; small slips in the
  answers are corrected, and answers that stopped short are completed along
  the same lines. Exercises 6 and 9 are worked in the notes above. I did not
  attempt Exercises 1, 4, 5, 10 and 13, so they are not here.
