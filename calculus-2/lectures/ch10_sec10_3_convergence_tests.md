# Chapter 10, Section 10.3: Series Convergence Tests

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

For most series there is no formula for the partial sums, and the question "what is the sum?" has to be preceded by a more modest one: "is there a sum at all?" The tests of this section answer that question by comparing a series with something already understood, such as a geometric series, a $`p`$-series or an integral.

## 1. Summary of Core Convergence Tests

| Test | Applies To | Convergence Condition | Divergence Condition |
|---|---|---|---|
| **Comparison Test** | $`a_n, b_n \ge 0`$ | $`a_n \le b_n`$ eventually & $`\sum b_n`$ converges | $`a_n \ge b_n`$ eventually & $`\sum b_n`$ diverges |
| **Integral Test** | $`f(x) \ge 0`$, decreasing | $`\displaystyle \int_1^\infty f(x)\,dx \lt \infty`$ | $`\displaystyle \int_1^\infty f(x)\,dx = \infty`$ |
| **$`p`$-Series** | $`\displaystyle \sum_{n=1}^{\infty} \frac{1}{n^p}`$ | $`p \gt 1`$ | $`p \le 1`$ ($`p=1`$ is the divergent **Harmonic Series**) |
| **Ratio Test** | $`r = \lim_{n\to\infty}\left\lvert \dfrac{a_{n+1}}{a_n}\right\rvert`$ | $`r \lt 1`$ (converges absolutely) | $`r \gt 1`$ *(inconclusive if $`r = 1`$)* |
| **Root Test** | $`r = \lim_{n\to\infty}\sqrt[n]{\vert a_n\vert }`$ | $`r \lt 1`$ (converges absolutely) | $`r \gt 1`$ *(inconclusive if $`r = 1`$)* |
| **Alternating Series** | $`\displaystyle \sum (-1)^n a_n`$ ($`a_n \gt 0`$) | $`a_n`$ decreasing & $`\lim_{n\to\infty} a_n = 0`$ | $`\lim_{n\to\infty} a_n \neq 0`$ |

Why the tests work:

* **Comparison.** The partial sums of a series of positive terms increase. If they stay below the sum of a convergent series, they are bounded, and by the Monotone Convergence Theorem (Section 10.1) they converge.

* **Integral Test.** Draw rectangles of width $`1`$ and heights $`a_1, a_2, a_3, \dots`$ under and over the curve $`y = f(x)`$. The series and the improper integral differ by a bounded amount, so they converge or diverge together. The $`p`$-series row follows at once from the $`p`$-integrals of Section 7.5.

* **Ratio and Root Tests.** If the ratios $`\left\lvert a_{n+1}/a_n\right\rvert`$ approach $`r`$, then from some point on the series behaves like a geometric series with ratio $`r`$.

* **Alternating Series.** The partial sums step forward and back across the sum, and each step is shorter than the last, so they close in on it.

One more test is often the most convenient of all for positive terms.

> **Limit Comparison Test:** If $`a_n \gt 0`$, $`b_n \gt 0`$ and $`\lim_{n\to\infty} \dfrac{a_n}{b_n} = c`$ with $`0 \lt c \lt \infty`$, then $`\sum a_n`$ and $`\sum b_n`$ either both converge or both diverge.

It makes precise the idea that only the dominant terms of $`a_n`$ matter.

A reasonable order of attack on a given series:

1. Do the terms tend to zero? If not, the series diverges, and nothing more need be done.

2. Is it a geometric series or a $`p`$-series? Then the answer is known.

3. Factorials or $`n`$th powers suggest the Ratio Test or the Root Test.

4. A quotient of powers of $`n`$ suggests a comparison with a $`p`$-series, using the dominant terms.

5. Alternating signs suggest the Alternating Series Test, followed by a check for absolute convergence.

6. If $`a_n = f(n)`$ for a function that is easy to integrate, use the Integral Test.

---

## 2. Absolute vs. Conditional Convergence & Error Bounds

* **Absolute Convergence:** $`\sum a_n`$ converges absolutely if $`\sum |a_n|`$ converges. Absolutely convergent series can be rearranged in any order without changing their sum.

* **Conditional Convergence:** $`\sum a_n`$ converges, but $`\sum |a_n|`$ diverges (e.g., the alternating harmonic series $`\sum_{n=1}^\infty \frac{(-1)^{n-1}}{n}`$).

* **Alternating Series Error Bound:** Approximating $`S = \sum_{k=0}^\infty (-1)^k a_k`$ by $`S_n = \sum_{k=0}^n (-1)^k a_k`$ satisfies:

```math
|S - S_n| \le a_{n+1}
```

* *Example 8 vs. Example 9:* The alternating harmonic series needs $`10^6`$ terms for $`10^{-6}`$ accuracy, whereas $`\sum_{n=0}^\infty \frac{(-1)^n}{n!}`$ needs only $`9`$ terms ($`\frac{1}{10!} \approx 2.76 \times 10^{-7}`$)!

The statement about rearrangements is more dramatic than it looks. The alternating harmonic series converges to $`\ln 2`$ (Section 10.5):

```math
1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \frac{1}{5} - \frac{1}{6} + \cdots = \ln 2 \approx 0.693
```

Take the very same terms in a different order, two positive ones and then one negative one:

```math
1 + \frac{1}{3} - \frac{1}{2} + \frac{1}{5} + \frac{1}{7} - \frac{1}{4} + \cdots = \frac{3}{2}\ln 2 \approx 1.040
```

The sum has changed. A conditionally convergent series depends on a delicate cancellation between its positive and negative terms, and reordering upsets it. With an absolutely convergent series this cannot happen.

### Example: Watching the error bound work

The series $`\displaystyle \sum_{n=0}^{\infty} \frac{(-1)^n}{n!}`$ converges to $`e^{-1} \approx 0.367879`$. Its partial sum through $`n = 5`$ is

```math
S_5 = 1 - 1 + \frac{1}{2} - \frac{1}{6} + \frac{1}{24} - \frac{1}{120} \approx 0.366667
```

The actual error is about $`0.00121`$, and the bound promises that it is no more than the first omitted term, $`a_6 = \dfrac{1}{720} \approx 0.00139`$. The bound is close to the truth, and it also tells the sign: since the omitted term is positive, $`S_5`$ is too small.

---

## 3. Selected Worked Strategy Examples (from Original Notes)

* **Example 1 (Comparison):** $`\displaystyle \sum_{n=0}^\infty \frac{1}{e^n + n^4 + 1} \le \sum_{n=0}^\infty \frac{1}{e^n} = \frac{e}{e - 1}`$ (converges).

* **Example 4 (Ratio Test):** $`\displaystyle \sum_{n=0}^\infty \frac{n^\pi}{\pi^n}`$ has ratio limit $`\frac{1}{\pi} \lt 1`$ (converges).

* **Example 5 (Ratio Test with Factorials):** $`\displaystyle \sum_{n=0}^\infty \frac{2^n}{n!}`$ has ratio limit $`\lim_{n\to\infty} \frac{2}{n+1} = 0 \lt 1`$ (converges rapidly).

* **Example 6 & 7 (Root Test):** $`\displaystyle \sum \frac{(n!)^n}{2^n n^n}`$ diverges ($`\sqrt[n]{a_n} \to \infty`$), while its reciprocal $`\displaystyle \sum \frac{2^n n^n}{(n!)^n}`$ converges ($`\sqrt[n]{a_n} \to 0`$).

* **Example 11 (Divergence Test):** $`\displaystyle \sum_{n=1}^\infty \left(1 - \frac{1}{n}\right)^n`$ diverges because $`\lim_{n\to\infty}\left(1 - \frac{1}{n}\right)^n = e^{-1} \neq 0`$.

* **Example 12 (Root Test + L'Hôpital):** $`\displaystyle \sum_{n=1}^\infty \frac{n^n}{2^{(n^2)}}`$ has $`\sqrt[n]{a_n} = \frac{n}{2^n} \to 0 \lt 1`$ (converges).

* **Example 16 (Conditional Convergence):** $`\displaystyle \sum_{n=2}^\infty \frac{(-1)^n}{\ln(\ln n)}`$ converges by the Alternating Series Test, but diverges absolutely since $`\frac{1}{\ln(\ln n)} \gt \frac{1}{n}`$.

* **Example 17 (Integral Test):** $`\displaystyle \sum_{n=1}^\infty n e^{-n}`$ converges since $`\int_1^\infty x e^{-x}\,dx = \frac{2}{e} \lt \infty`$.

* **Example 18 (Nested Geometric Series):** Since $`\sum_{k=0}^\infty e^{-k} = \frac{e}{e - 1}`$,

```math
\sum_{n=0}^\infty (-1)^n \left(\sum_{k=0}^\infty e^{-k}\right)^{-n} = \sum_{n=0}^\infty \left(-\frac{e - 1}{e}\right)^n = \frac{e}{2e - 1}
```

and it converges absolutely (its absolute series sums to $`e`$).

The remaining tests can be seen at work in a few more examples.

### Example: The Integral Test and the $`p`$-series

Since $`\displaystyle \int_1^\infty \frac{dx}{x^2} = 1`$ is finite, the series $`\displaystyle \sum_{n=1}^\infty \frac{1}{n^2}`$ converges. The rectangles even locate the sum: it is more than its first term and less than the first term plus the integral, so it lies between $`1`$ and $`2`$. (Its exact value, found by Euler, is $`\dfrac{\pi^2}{6} \approx 1.645`$.)

On the other hand $`\displaystyle \int_2^\infty \frac{dx}{x\ln x} = \infty`$ (Example 19 of Section 7.5), so $`\displaystyle \sum_{n=2}^\infty \frac{1}{n\ln n}`$ diverges, although its terms are smaller than those of the harmonic series.

### Example: Limit comparison

Does $`\displaystyle \sum_{n=1}^\infty \frac{2n + 1}{n^3 + 4}`$ converge?

For large $`n`$ the terms behave like $`\dfrac{2n}{n^3} = \dfrac{2}{n^2}`$, so compare with $`b_n = \dfrac{1}{n^2}`$:

```math
\lim_{n\to\infty} \frac{a_n}{b_n} = \lim_{n\to\infty} \frac{(2n + 1)\,n^2}{n^3 + 4} = 2
```

The limit is a positive number and $`\sum \dfrac{1}{n^2}`$ converges, so the given series converges.

### Example: When the Ratio Test says nothing

For Example 4 above, the ratio is

```math
\frac{a_{n+1}}{a_n} = \frac{(n + 1)^\pi}{\pi^{n+1}}\cdot\frac{\pi^n}{n^\pi} = \frac{1}{\pi}\left(1 + \frac{1}{n}\right)^{\pi} \longrightarrow \frac{1}{\pi}
```

The power of $`n`$ contributes nothing to the limit, and the exponential decides the matter. For that very reason the Ratio Test is useless on series that involve only powers of $`n`$: for $`\sum \dfrac{1}{n}`$ and for $`\sum \dfrac{1}{n^2}`$ the ratio tends to $`1`$ in both cases, though the first diverges and the second converges. A limit of $`1`$ means that another test must be found.
