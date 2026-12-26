# Chapter 10, Section 10.2: Infinite Series

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Given a sequence $`\{a_k\}_{k=0}^{\infty}`$, its **sequence of partial sums** is $`S_n = \sum_{k=0}^{n} a_k`$. If $`\lim_{n \to \infty} S_n = S`$ exists and is finite, the infinite series **converges** to $`S`$ ($`\sum_{k=0}^{\infty} a_k = S`$); otherwise it **diverges**.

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

---

## 2. The $`n`$th-Term Divergence Test

> **Theorem:** If $`\sum_{k=0}^{\infty} a_k`$ converges, then $`\lim_{n \to \infty} a_n = 0`$.  
> **Contrapositive (Divergence Test):** If $`\lim_{n \to \infty} a_n \neq 0`$, then $`\sum_{k=0}^{\infty} a_k`$ **diverges**.

*(Warning: The converse is false—terms shrinking to $`0`$ does not guarantee convergence.)*

* **Example 8:** $`\displaystyle \sum_{n=0}^{\infty}\left(\frac{1}{2} + \frac{1}{n + 1}\right)`$ diverges since $`\lim_{n \to \infty}\left(\frac{1}{2} + \frac{1}{n + 1}\right) = \frac{1}{2} \neq 0`$.

---

## 3. Discrete Calculus: Summation & Difference Operators

For a sequence $`\alpha = \{a_n\}_{n=0}^{\infty}`$, define the **summation ("integral")** $`\sum \alpha = \{S_n\}`$ and the **forward difference ("derivative")** $`\Delta\alpha = \{a_{n+1} - a_n\}`$.

* **Examples 9 & 10 (Discrete Fundamental Theorem of Calculus):** For $`\alpha = \{n\}_{n=0}^{\infty}`$, $`\sum \alpha = \left\{\frac{n(n+1)}{2}\right\}`$ (the triangular numbers). Applying $`\Delta`$ recovers $`\alpha`$ (shifted by one index: $`\Delta S_n = S_{n+1} - S_n = a_{n+1}`$), mirroring the continuous FTC $`\frac{d}{dx}\int f = f`$.
