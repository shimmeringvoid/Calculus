# Chapter 10, Section 10.3: Series Convergence Tests

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Summary of Core Convergence Tests

| Test | Applies To | Convergence Condition | Divergence Condition |
|---|---|---|---|
| **Comparison Test** | $`a_n, b_n \ge 0`$ | $`a_n \le b_n`$ eventually & $`\sum b_n`$ converges | $`a_n \ge b_n`$ eventually & $`\sum b_n`$ diverges |
| **Integral Test** | $`f(x) \ge 0`$, decreasing | $`\displaystyle \int_1^\infty f(x)\,dx \lt \infty`$ | $`\displaystyle \int_1^\infty f(x)\,dx = \infty`$ |
| **$`p`$-Series** | $`\displaystyle \sum_{n=1}^{\infty} \frac{1}{n^p}`$ | $`p \gt 1`$ | $`p \le 1`$ ($`p=1`$ is the divergent **Harmonic Series**) |
| **Ratio Test** | $`r = \lim_{n\to\infty}\left\lvert \dfrac{a_{n+1}}{a_n}\right\rvert`$ | $`r \lt 1`$ (converges absolutely) | $`r \gt 1`$ *(inconclusive if $`r = 1`$)* |
| **Root Test** | $`r = \lim_{n\to\infty}\sqrt[n]{\vert a_n\vert }`$ | $`r \lt 1`$ (converges absolutely) | $`r \gt 1`$ *(inconclusive if $`r = 1`$)* |
| **Alternating Series** | $`\displaystyle \sum (-1)^n a_n`$ ($`a_n \gt 0`$) | $`a_n`$ decreasing & $`\lim_{n\to\infty} a_n = 0`$ | $`\lim_{n\to\infty} a_n \neq 0`$ |

---

## 2. Absolute vs. Conditional Convergence & Error Bounds

* **Absolute Convergence:** $`\sum a_n`$ converges absolutely if $`\sum |a_n|`$ converges. Absolutely convergent series can be rearranged in any order without changing their sum.

* **Conditional Convergence:** $`\sum a_n`$ converges, but $`\sum |a_n|`$ diverges (e.g., the alternating harmonic series $`\sum_{n=1}^\infty \frac{(-1)^{n-1}}{n}`$).

* **Alternating Series Error Bound:** Approximating $`S = \sum_{k=0}^\infty (-1)^k a_k`$ by $`S_n = \sum_{k=0}^n (-1)^k a_k`$ satisfies:

```math
|S - S_n| \le a_{n+1}
```

* *Example 8 vs. Example 9:* The alternating harmonic series needs $`10^6`$ terms for $`10^{-6}`$ accuracy, whereas $`\sum_{n=0}^\infty \frac{(-1)^n}{n!}`$ needs only $`9`$ terms ($`\frac{1}{10!} \approx 2.76 \times 10^{-7}`$)!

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
