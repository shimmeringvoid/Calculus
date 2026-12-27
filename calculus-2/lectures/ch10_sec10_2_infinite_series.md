# Chapter 10, Section 10.2: Infinite Series

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Given a sequence $`\{a_k\}_{k=0}^{\infty}`$, its **sequence of partial sums** is $`S_n = \sum_{k=0}^{n} a_k`$. If $`\lim_{n \to \infty} S_n = S`$ exists and is finite, the infinite series **converges** to $`S`$ ($`\sum_{k=0}^{\infty} a_k = S`$); otherwise it **diverges**.

An infinite sum cannot be carried out by adding, since the adding would never end. It is *defined* as a limit: add more and more terms, and see whether the running totals settle down. Two sequences are involved, and they must not be confused: the sequence of terms $`a_k`$ and the sequence of partial sums $`S_n`$. The series converges when the *partial sums* have a limit.

## 1. The Geometric Series

For $`S_n = \sum_{k=0}^{n} r^k = 1 + r + r^2 + \cdots + r^n`$, multiplying by $`(1 - r)`$ telescopes the sum:

```math
(1 - r)S_n = 1 - r^{n+1} \implies S_n = \frac{1 - r^{n+1}}{1 - r} \quad (r \neq 1)
```

Taking $`n \to \infty`$, since $`r^{n+1} \to 0`$ when $`|r| \lt 1`$:

```math
\sum_{k=0}^{\infty} r^k = \frac{1}{1 - r}, \qquad |r| \lt 1
```

*(Diverges for $`|r| \ge 1`$.)*

In practice the first term is rarely $`1`$. Multiplying the formula by a constant $`a`$ gives the form to remember:

```math
a + ar + ar^2 + ar^3 + \cdots = \frac{a}{1 - r} \qquad (|r| \lt 1)
```

*the first term divided by one minus the ratio*. In this form it does not matter where the index starts. For $`|r| \ge 1`$ the terms do not even approach zero, so there is no hope of convergence.

### Worked Geometric & Telescoping Examples

* **Example 1 (Zeno's Paradox):** $`\displaystyle \sum_{k=1}^{\infty} \frac{1}{2^k} = \frac{1}{2}\sum_{k=0}^{\infty}\left(\frac{1}{2}\right)^k = \frac{1}{2}\cdot\frac{1}{1 - 1/2} = 1`$. The arrow reaches its target!

* **Example 2 (Repeating Decimals):**

```math
\begin{aligned}
0.\overline{123} &= \frac{123}{1000}\sum_{k=0}^{\infty}\left(\frac{1}{1000}\right)^k \\
&= \frac{123}{1000}\cdot\frac{1000}{999} \\
&= \frac{123}{999} \\
&= \frac{41}{333}
\end{aligned}
```

* **Example 3 (Bouncing Ball):** $`\frac{2}{3} + \frac{4}{9} + \frac{8}{27} + \cdots = \frac{2}{3}\cdot\frac{1}{1 - 2/3} = 2\text{ meters}`$.

* **Example 4:** $`\displaystyle \sum_{k=0}^{\infty} \frac{3^{2k}}{2^{4k-1}} = 2\sum_{k=0}^{\infty}\left(\frac{9}{16}\right)^k = 2 \cdot \frac{16}{7} = \frac{32}{7}`$.

* **Example 5:** $`\displaystyle \sum_{k=0}^{\infty} \frac{5^{2k}}{4^{2k-3}} = 64\sum_{k=0}^{\infty}\left(\frac{25}{16}\right)^k = \infty`$ (diverges since $`\frac{25}{16} \gt 1`$).

* **Example 6 (Telescoping via Partial Fractions):**

```math
\begin{aligned}
\sum_{n=0}^{\infty} \frac{1}{n^2 + 3n + 2} &= \sum_{n=0}^{\infty}\left(\frac{1}{n + 1} - \frac{1}{n + 2}\right) \\
&= \left(1 - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \cdots \\
&= 1
\end{aligned}
```

* **Example 7 (Linearity):** $`\displaystyle \sum_{n=0}^{\infty}\left(\frac{1}{n^2 + 3n + 2} - \frac{1}{5^n}\right) = 1 - \frac{5}{4} = -\frac{1}{4}`$.

![The partial sums of one half plus one quarter plus one eighth and so on, plotted as points rising toward the line y = 1.](../../figures/c2-partial-sums.svg)

*Figure. Zeno's walk: ½ + ¼ + ⅛ + ⋯. Each term covers half the distance that remains, so the partial sums climb toward 1 and never pass it. The sum of a series is the limit of its partial sums.*

Example 2 shows that every repeating decimal is a geometric series, and therefore a fraction. The most famous case is

```math
0.999\ldots = \frac{9}{10} + \frac{9}{100} + \frac{9}{1000} + \cdots = \frac{9/10}{1 - 1/10} = 1
```

There is nothing approximate about this. The series converges to $`1`$, so $`0.999\ldots`$ and $`1`$ are two names for the same number.

In Example 6 the argument is made rigorous by writing down the partial sum. All the middle terms cancel in pairs, leaving $`S_n = 1 - \dfrac{1}{n + 2}`$, and this tends to $`1`$.

### Example: A telescoping series with two survivors

```math
\sum_{n=1}^{\infty} \frac{1}{n(n + 2)} = \frac{1}{2}\sum_{n=1}^{\infty}\left(\frac{1}{n} - \frac{1}{n + 2}\right)
```

Here each negative term cancels a positive term two places later, so two terms survive at the front: $`S_n = \dfrac{1}{2}\left(1 + \dfrac{1}{2} - \dfrac{1}{n + 1} - \dfrac{1}{n + 2}\right)`$, and the sum is $`\dfrac{1}{2}\cdot\dfrac{3}{2} = \dfrac{3}{4}`$.

### Example: A steady dose

A patient takes $`100`$ mg of a drug every morning, and by the next morning $`40\%`$ of what was in the body remains. Just after the $`n`$th dose the amount present is

```math
100 + 100(0.4) + 100(0.4)^2 + \cdots + 100(0.4)^{n-1}
```

the latest dose, plus what is left of each earlier one. As the days go by, this approaches the sum of the geometric series, $`\dfrac{100}{1 - 0.4} \approx 166.7`$ mg. The level does not build up without limit. It levels off, at an amount that is easy to compute in advance.

---

## 2. The $`n`$th-Term Divergence Test

> **Theorem:** If $`\sum_{k=0}^{\infty} a_k`$ converges, then $`\lim_{n \to \infty} a_n = 0`$.  
> **Contrapositive (Divergence Test):** If $`\lim_{n \to \infty} a_n \neq 0`$, then $`\sum_{k=0}^{\infty} a_k`$ **diverges**.

*(Warning: The converse is false—terms shrinking to $`0`$ does not guarantee convergence.)*

* **Example 8:** $`\displaystyle \sum_{n=0}^{\infty}\left(\frac{1}{2} + \frac{1}{n + 1}\right)`$ diverges since $`\lim_{n \to \infty}\left(\frac{1}{2} + \frac{1}{n + 1}\right) = \frac{1}{2} \neq 0`$.

The theorem holds because each term is the difference of two consecutive partial sums, $`a_n = S_n - S_{n-1}`$. If the partial sums approach $`S`$, then $`a_n \to S - S = 0`$.

The test can only ever show divergence. When the terms do tend to zero it says nothing at all, and the standard example is the next one.

### Example: The harmonic series

The terms of $`\displaystyle \sum_{n=1}^{\infty} \frac{1}{n}`$ tend to zero, and yet the series diverges. Group the terms in blocks that end at the powers of $`2`$:

```math
1 + \frac{1}{2} + \left(\frac{1}{3} + \frac{1}{4}\right) + \left(\frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8}\right) + \cdots
```

The first block in parentheses is more than $`\dfrac{1}{4} + \dfrac{1}{4} = \dfrac{1}{2}`$, the second is more than $`4\cdot\dfrac{1}{8} = \dfrac{1}{2}`$, and so on: every block contributes more than a half. So the partial sums eventually pass any number whatever.

They do so with extraordinary slowness. It takes $`12{,}367`$ terms for the sum to pass $`10`$, and about $`272`$ million terms to pass $`20`$. No amount of computing would have suggested that the series diverges.

---

## 3. Discrete Calculus: Summation & Difference Operators

For a sequence $`\alpha = \{a_n\}_{n=0}^{\infty}`$, define the **summation ("integral")** $`\sum \alpha = \{S_n\}`$ and the **forward difference ("derivative")** $`\Delta\alpha = \{a_{n+1} - a_n\}`$.

* **Examples 9 & 10 (Discrete Fundamental Theorem of Calculus):** For $`\alpha = \{n\}_{n=0}^{\infty}`$, $`\sum \alpha = \left\{\frac{n(n+1)}{2}\right\}`$ (the triangular numbers). Applying $`\Delta`$ recovers $`\alpha`$ (shifted by one index: $`\Delta S_n = S_{n+1} - S_n = a_{n+1}`$), mirroring the continuous FTC $`\frac{d}{dx}\int f = f`$.

In this language a telescoping sum is the discrete Fundamental Theorem read the other way: the sum of the differences of a sequence is the net change of the sequence,

```math
\sum_{k=0}^{n} \big(b_{k+1} - b_k\big) = b_{n+1} - b_0
```

just as $`\displaystyle \int_a^b F'(x)\,dx = F(b) - F(a)`$. That is all that happened in Example 6.
