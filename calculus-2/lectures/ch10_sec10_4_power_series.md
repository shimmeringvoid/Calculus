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

A power series is a different numerical series for each value of $`x`$, and the first question about it is: for which $`x`$ does it converge? The answer is always an interval centered at $`c`$ (possibly a single point, possibly the whole line). On that interval the series defines a function, and a great deal of calculus consists of recognizing familiar functions in this form.

## 1. Finding Radius & Interval of Convergence

* **Example 1 (Geometric):** $`\displaystyle \sum_{n=0}^\infty \frac{x^n}{2^n} = \frac{2}{2 - x}`$ for $`x \in (-2, 2)`$ ($`R = 2`$).

* **Example 2 (Shifted Geometric):** $`\displaystyle \sum_{n=0}^\infty \frac{(x - 5)^n}{3^n} = \frac{3}{8 - x}`$ for $`x \in (2, 8)`$ ($`R = 3`$, center $`c = 5`$).

* **Example 3 (Ratio Test, $`R = \infty`$):** $`\displaystyle \sum_{n=0}^\infty \frac{x^n}{n!}`$ has ratio limit $`\lim_{n\to\infty}\frac{|x|}{n+1} = 0 \lt 1`$ for all $`x \in (-\infty, \infty)`$.

* **Example 4 (Closed Interval):** $`\displaystyle \sum_{n=1}^\infty \frac{x^n}{n^5}`$ has $`R = 1`$; at $`x = \pm 1`$ it is a convergent $`p`$-series ($`p = 5`$), so $`I = [-1, 1]`$.

* **Example 5 (Log-Limit Ratio Test):** $`\displaystyle \sum_{n=1}^\infty \frac{n^2 x^n}{(n + 1)^n}`$ has ratio limit $`|x| \cdot e^{-1} \cdot 0 = 0`$, so $`R = \infty`$ and $`I = (-\infty, \infty)`$.

* **Example 6 (Inference from Known Points):** If $`\sum a_n(x + 2)^n`$ (center $`c = -2`$) converges at $`x = 3`$ (distance $`5`$) and diverges at $`x = -9`$ (distance $`7`$), then it **must converge** on $`(-7, 3]`$ and **must diverge** on $`(-\infty, -9] \cup (5, \infty)`$. Points at $`x = -8, -7, 4, 5`$ remain undetermined without more information.

The standard procedure is the Ratio Test, applied with $`x`$ treated as a constant. For Example 4,

```math
\left|\frac{a_{n+1}x^{n+1}}{a_n x^n}\right| = |x|\left(\frac{n}{n + 1}\right)^5 \longrightarrow |x|
```

so the series converges when $`|x| \lt 1`$ and diverges when $`|x| \gt 1`$: the radius is $`1`$. At the two endpoints the ratio is exactly $`1`$, the test is silent, and each endpoint has to be examined as a series of constants in its own right.

### Example: Endpoints that behave differently

For $`\displaystyle \sum_{n=1}^\infty \frac{x^n}{n}`$ the ratio is $`|x|\cdot\dfrac{n}{n + 1} \to |x|`$, so again $`R = 1`$. At $`x = 1`$ the series is the harmonic series, which diverges. At $`x = -1`$ it is the alternating harmonic series, which converges. The interval of convergence is $`[-1, 1)`$.

### Example: A shifted series

For $`\displaystyle \sum_{n=1}^\infty \frac{(x - 2)^n}{n\,3^n}`$ the ratio is

```math
\frac{|x - 2|}{3}\cdot\frac{n}{n + 1} \longrightarrow \frac{|x - 2|}{3}
```

which is less than $`1`$ when $`|x - 2| \lt 3`$. So $`R = 3`$ and the series converges for $`-1 \lt x \lt 5`$. At $`x = 5`$ it becomes $`\sum \dfrac{1}{n}`$, which diverges, and at $`x = -1`$ it becomes $`\sum \dfrac{(-1)^n}{n}`$, which converges. The interval of convergence is $`[-1, 5)`$.

### Example: The two extremes

For $`\displaystyle \sum_{n=0}^\infty n!\,x^n`$ the ratio is $`(n + 1)|x|`$, which tends to infinity for every $`x \ne 0`$. The series converges only at its center: $`R = 0`$. At the other extreme is the series of Example 3, with $`R = \infty`$. Factorials in the numerator shrink the interval of convergence, and factorials in the denominator enlarge it.

---

## 2. Term-by-Term Differentiation & Integration

Inside the interval of convergence $`I`$, a power series $`f(x) = \sum_{k=0}^\infty a_k (x - c)^k`$ can be differentiated and integrated term-by-term like a polynomial, preserving the radius of convergence $`R`$:

* **Example 7 ($`e^x`$):** For $`f(x) = \sum_{n=0}^\infty \frac{x^n}{n!}`$, differentiating term-by-term gives $`f'(x) = f(x)`$, and integrating with $`C = 1`$ also returns $`f(x)`$.

* **Example 8:** Differentiating $`g(x) = \sum_{k=0}^\infty x^{2k} = \frac{1}{1 - x^2}`$ ($`|x| \lt 1`$) yields:

```math
g'(x) = \sum_{n=0}^\infty 2(n + 1)x^{2n+1} = \frac{2x}{(1 - x^2)^2}
```

This is how new series are obtained from known ones, and how some series of numbers can be summed exactly.

### Example: Differentiating the geometric series

Differentiating $`\dfrac{1}{1 - x} = \displaystyle \sum_{n=0}^\infty x^n`$ term by term gives, for $`|x| \lt 1`$,

```math
\frac{1}{(1 - x)^2} = \sum_{n=1}^\infty n\,x^{n-1} = 1 + 2x + 3x^2 + 4x^3 + \cdots
```

Setting $`x = \tfrac{1}{2}`$ gives $`\displaystyle \sum_{n=1}^\infty \frac{n}{2^{n-1}} = 4`$, and therefore

```math
\sum_{n=1}^\infty \frac{n}{2^n} = \frac{1}{2} + \frac{2}{4} + \frac{3}{8} + \frac{4}{16} + \cdots = 2
```

a series that is not geometric, summed exactly.

### Example: A series for the arc tangent, and for $`\pi`$

Replacing $`x`$ by $`-x^2`$ in the geometric series gives $`\dfrac{1}{1 + x^2} = \displaystyle \sum_{n=0}^\infty (-1)^n x^{2n}`$ for $`|x| \lt 1`$. Integrating term by term from $`0`$ to $`x`$,

```math
\tan^{-1} x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{2n + 1} = x - \frac{x^3}{3} + \frac{x^5}{5} - \frac{x^7}{7} + \cdots
```

The series also converges at $`x = 1`$, by the Alternating Series Test, and it can be shown that its sum there is still $`\tan^{-1} 1`$:

```math
\frac{\pi}{4} = 1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \cdots
```

This beautiful formula is nearly useless for computing $`\pi`$: by the alternating series error bound, about a thousand terms are needed to guarantee three decimal places of $`\dfrac{\pi}{4}`$.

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

In Example 9 the coefficient of $`x^2`$ collects every product of terms whose degrees add up to $`2`$:

```math
c_2 = a_0 b_2 + a_1 b_1 + a_2 b_0 = 1\cdot\frac{1}{9} + 1\cdot\frac{1}{2} + \frac{1}{2}\cdot 1 = \frac{10}{9}
```

This is the multiplication of polynomials, continued without end.

### Example: The geometric series, squared

With $`a_k = b_k = 1`$ the Cauchy product has $`c_n = \displaystyle \sum_{k=0}^n 1 = n + 1`$, so

```math
\left(\frac{1}{1 - x}\right)^2 = \Big(1 + x + x^2 + \cdots\Big)\Big(1 + x + x^2 + \cdots\Big) = \sum_{n=0}^\infty (n + 1)\,x^n
```

This is the series found above by differentiation. Two quite different operations on power series lead to the same result, as they must.
