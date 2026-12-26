# Chapter 10, Section 10.4: Power Series

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

A **power series** centered at $`c`$ is an "infinitomial" (polynomial of infinite degree):

```math
\sum_{n=0}^{\infty} a_n (x - c)^n
```

Every power series has a **radius of convergence** $`R \in [0, \infty]`$ such that it converges absolutely for $`|x - c| \lt R`$ and diverges for $`|x - c| \gt R`$. In the complex plane, this is literally a **disk of convergence** of radius $`R`$ centered at $`c`$; on the real line, its intersection with the $`x`$-axis is the **interval of convergence**. Each endpoint $`x = c \pm R`$ must be tested individually (except for geometric series, which always diverge at both endpoints).

## 1. Finding Radius & Interval of Convergence

* **Example 1 (Geometric):** $`\displaystyle \sum_{n=0}^\infty \frac{x^n}{2^n} = \frac{2}{2 - x}`$ for $`x \in (-2, 2)`$ ($`R = 2`$).

* **Example 2 (Shifted Geometric):** $`\displaystyle \sum_{n=0}^\infty \frac{(x - 5)^n}{3^n} = \frac{3}{8 - x}`$ for $`x \in (2, 8)`$ ($`R = 3`$, center $`c = 5`$).

* **Example 3 (Ratio Test, $`R = \infty`$):** $`\displaystyle \sum_{n=0}^\infty \frac{x^n}{n!}`$ has ratio limit $`\lim_{n\to\infty}\frac{|x|}{n+1} = 0 \lt 1`$ for all $`x \in (-\infty, \infty)`$.

* **Example 4 (Closed Interval):** $`\displaystyle \sum_{n=1}^\infty \frac{x^n}{n^5}`$ has $`R = 1`$; at $`x = \pm 1`$ it is a convergent $`p`$-series ($`p = 5`$), so $`I = [-1, 1]`$.

* **Example 5 (Log-Limit Ratio Test):** $`\displaystyle \sum_{n=1}^\infty \frac{n^2 x^n}{(n + 1)^n}`$ has ratio limit $`|x| \cdot e^{-1} \cdot 0 = 0`$, so $`R = \infty`$ and $`I = (-\infty, \infty)`$.

* **Example 6 (Inference from Known Points):** If $`\sum a_n(x + 2)^n`$ (center $`c = -2`$) converges at $`x = 3`$ (distance $`5`$) and diverges at $`x = -9`$ (distance $`7`$), then it **must converge** on $`(-7, 3]`$ and **must diverge** on $`(-\infty, -9] \cup (5, \infty)`$. Points at $`x = -8, -7, 4, 5`$ remain undetermined without more information.

---

## 2. Term-by-Term Differentiation & Integration

Inside the interval of convergence $`I`$, a power series $`f(x) = \sum_{k=0}^\infty a_k (x - c)^k`$ can be differentiated and integrated term-by-term like a polynomial, preserving the radius of convergence $`R`$:

* **Example 7 ($`e^x`$):** For $`f(x) = \sum_{n=0}^\infty \frac{x^n}{n!}`$, differentiating term-by-term gives $`f'(x) = f(x)`$, and integrating with $`C = 1`$ also returns $`f(x)`$.

* **Example 8:** Differentiating $`g(x) = \sum_{k=0}^\infty x^{2k} = \frac{1}{1 - x^2}`$ ($`|x| \lt 1`$) yields:

```math
g'(x) = \sum_{n=0}^\infty 2(n + 1)x^{2n+1} = \frac{2x}{(1 - x^2)^2}
```

---

## 3. Algebra & Cauchy Product of Power Series

If $`A(x) = \sum_{k=0}^\infty a_k x^k`$ and $`B(x) = \sum_{k=0}^\infty b_k x^k`$ both converge on $`I`$, then their product is:

```math
(AB)(x) = \sum_{n=0}^\infty c_n x^n, \qquad c_n = \sum_{k=0}^n a_k b_{n-k}
```

* **Example 9:** Multiplying $`\left(1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \cdots\right)\left(1 + \frac{x}{2} + \frac{x^2}{9} + \frac{x^3}{64} + \cdots\right)`$ degree-by-degree gives:

```math
1 + \frac{3}{2}x + \frac{10}{9}x^2 + \frac{313}{576}x^3 + \cdots
```

* **Example 10:** Multiplying $`\left(\sum_{n=0}^\infty \frac{4^n x^n}{n!}\right)\left(\sum_{n=0}^\infty \frac{6^n x^n}{n!}\right)`$ gives $`1 + 10x + 50x^2 + \frac{500}{3}x^3 + \cdots`$ (which is $`e^{4x} \cdot e^{6x} = e^{10x}`$!).
