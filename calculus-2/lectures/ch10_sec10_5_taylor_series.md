# Chapter 10, Section 10.5: Taylor Series

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Taylor Polynomials & the Lagrange Remainder Theorem

The tangent line $`L(x) = f(a) + f'(a)(x - a)`$ matches $`f`$ in value and first derivative at $`x = a`$. Matching all derivatives up to order $`n`$ ($`P^{(k)}(a) = f^{(k)}(a)`$ for $`k = 0, 1, \dots, n`$) uniquely defines the **$`n`$th-degree Taylor polynomial** of $`f`$ centered at $`a`$:

```math
T_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x - a)^k
```

*(When $`a = 0`$, this is called a **Maclaurin** polynomial / series. Odd functions have only odd powers; even functions have only even powers.)*

### Lagrange Remainder Theorem

The error in approximating $`f(x)`$ by $`T_n(x)`$ satisfies, for some $`c`$ between $`a`$ and $`x`$:

```math
\left|f(x) - T_n(x)\right| = \frac{\left|f^{(n+1)}(c)\right|}{(n+1)!}\,|x - a|^{n+1}
```

* **Example 4 (Bounding $`\sin(1/4)`$ with $`T_3`$):** Since $`T_3(x) = T_4(x) = x - \frac{x^3}{6}`$ and $`|f^{(5)}(c)| = |\cos c| \le 1`$:

```math
\left|\sin\!\left(\frac{1}{4}\right) - T_3\!\left(\frac{1}{4}\right)\right| \le \frac{(1/4)^5}{5!} = \frac{1}{122{,}880} \approx 8.138 \times 10^{-6}
```

*(Actual error: $`\approx 8.126 \times 10^{-6}`$.)*

![The sine curve together with its Taylor polynomials of degrees 1, 3, 5 and 7.](../../figures/c2-taylor-sine.svg)

*Figure. Taylor polynomials of sin x centered at 0. Each new term buys agreement over a wider interval: T₁ is the tangent line, and T₇ stays close out to about ±π.*

---

## 2. Canonical Maclaurin Series Expansions

| Function | Maclaurin Series | Interval of Convergence |
|---|---|---|
| $`e^x`$ | $`\displaystyle \sum_{k=0}^\infty \frac{x^k}{k!} = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots`$ | $`(-\infty, \infty)`$ |
| $`\sin x`$ | $`\displaystyle \sum_{k=0}^\infty \frac{(-1)^k x^{2k+1}}{(2k+1)!} = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots`$ | $`(-\infty, \infty)`$ |
| $`\cos x`$ | $`\displaystyle \sum_{k=0}^\infty \frac{(-1)^k x^{2k}}{(2k)!} = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots`$ | $`(-\infty, \infty)`$ |
| $`\dfrac{1}{1 - x}`$ | $`\displaystyle \sum_{k=0}^\infty x^k = 1 + x + x^2 + x^3 + \cdots`$ | $`(-1, 1)`$ |
| $`\ln(1 + x)`$ | $`\displaystyle \sum_{n=1}^\infty \frac{(-1)^{n-1} x^n}{n} = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots`$ | $`(-1, 1]`$ |

---

## 3. Signature Derivations & Shortcuts (from Original Lecture Notes)

### Proof of Euler's Identity ($`e^{i\theta} = \cos\theta + i\sin\theta`$, Example 11)

Substituting $`x = i\theta`$ into the absolutely convergent series for $`e^x`$ and separating even and odd terms (using $`i^{2k} = (-1)^k`$ and $`i^{2k+1} = (-1)^k i`$):

```math
e^{i\theta} = \sum_{k=0}^\infty \frac{(i\theta)^{2k}}{(2k)!} + \sum_{k=0}^\infty \frac{(i\theta)^{2k+1}}{(2k+1)!} = \sum_{k=0}^\infty \frac{(-1)^k \theta^{2k}}{(2k)!} + i\sum_{k=0}^\infty \frac{(-1)^k \theta^{2k+1}}{(2k+1)!} = \cos\theta + i\sin\theta \quad \blacksquare
```

### Geometric, Substitution & Partial-Fraction Shortcuts

* **Example 5 & 6 ($`\ln(1 + x)`$ and Removable Discontinuity):** Integrating $`\frac{1}{1 + x} = \sum_{k=0}^\infty (-1)^k x^k`$ yields $`\ln(1 + x) = \sum_{n=1}^\infty (-1)^{n-1}\frac{x^n}{n}`$, and dividing by $`x`$ reveals $`\lim_{x \to 0}\frac{\ln(1+x)}{x} = 1`$.

* **Example 12 ("Eschew Obfuscation" — Unsimplified Derivatives):** For $`h(x) = (2x - 1)^{-2/3}`$ centered at $`x = 1`$, keeping factors unmultiplied reveals $`h^{(n)}(1) = (-1)^n \frac{2^n}{3^n} \cdot 2 \cdot 5 \cdots (3n - 1)`$:

```math
(2x - 1)^{-2/3} = 1 - \frac{4}{3}(x - 1) + \frac{20}{9}(x - 1)^2 - \frac{320}{81}(x - 1)^3 + \cdots
```

* **Examples 13 & 14 (Integrating the Gaussian $`\displaystyle \int_0^1 e^{-x^2}\,dx`$):** Substituting $`u = -x^2`$ into $`e^u`$ and integrating term-by-term:

```math
\int_0^1 e^{-x^2}\,dx = \sum_{k=0}^\infty \frac{(-1)^k}{k!(2k + 1)} = 1 - \frac{1}{3} + \frac{1}{10} - \frac{1}{42} + \frac{1}{216} - \frac{1}{1320} + \cdots
```

Since $`\frac{1}{1320} \lt 0.001`$, summing the first five terms gives $`\frac{5651}{7560} \approx 0.7475`$ (guaranteed within $`0.001`$ of the exact value).

* **Example 15 (Partial Fractions $`\to`$ Maclaurin Series):** Splitting $`\frac{x + 5}{x^2 + 5x + 6} = \frac{3}{x + 2} - \frac{2}{x + 3}`$ and expanding each term as a geometric series gives:

```math
\frac{x + 5}{x^2 + 5x + 6} = \frac{5}{6} - \frac{19}{36}x + \frac{65}{216}x^2 - \frac{211}{1296}x^3 + \cdots \qquad (|x| \lt 2)
```

* **Example 16 (Series Multiplication):**

```math
e^x \sin x = \left(1 + x + \frac{x^2}{2} + \cdots\right)\left(x - \frac{x^3}{6} + \cdots\right) = x + x^2 + \frac{x^3}{3} + \cdots
```
