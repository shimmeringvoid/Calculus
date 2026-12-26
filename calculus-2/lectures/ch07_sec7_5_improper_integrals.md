# Chapter 7, Section 7.5: Improper Integrals & L'Hôpital's Rule

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Type I (Infinite Intervals) & Type II (Unbounded Integrands)

We extend the definite integral to infinite intervals and endpoint singularities via limits:

```math
\int_a^\infty f(x)\,dx = \lim_{n \to \infty} \int_a^n f(x)\,dx, \qquad \int_{-\infty}^b f(x)\,dx = \lim_{n \to -\infty} \int_n^b f(x)\,dx
```

If the limit exists and is finite, the integral **converges**; otherwise it **diverges**.

* **Example 5 (Doubly Infinite):** $`\displaystyle \int_{-\infty}^{\infty} \frac{dx}{1 + x^2} = \lim_{n \to \infty}\big[\tan^{-1}(n) - \tan^{-1}(-n)\big] = \frac{\pi}{2} - \left(-\frac{\pi}{2}\right) = \pi`$.

* **Example 14 (Laplace Transform of $`1`$):** For $`s \gt 0`$, $`\displaystyle \int_0^\infty e^{-st}\,dt = \frac{1}{s}`$.

---

## 2. Convergence & Divergence of the $`p`$-Integral

There is a striking duality between $`p`$-integrals on $`(0, 1]`$ and $`[1, \infty)`$:

| Integral | $`0 \lt p \lt 1`$ | $`p = 1`$ | $`p \gt 1`$ |
| :-: | :-: | :-: | :-: |
| $`\displaystyle \int_0^1 \frac{dx}{x^p}`$ | **Converges** to $`\dfrac{1}{1 - p}`$ | Diverges ($`\infty`$) | Diverges ($`\infty`$) |
| $`\displaystyle \int_1^\infty \frac{dx}{x^p}`$ | Diverges ($`\infty`$) | Diverges ($`\infty`$) | **Converges** to $`\dfrac{1}{p - 1}`$ |

![The curves 1 over x and 1 over x squared from x = 1 onward, with the areas beneath them shaded.](../../figures/c2-improper.svg)

*Figure. Both curves sink to zero, yet the areas out to infinity are utterly different: under 1/x² the total is exactly 1, under 1/x it is infinite. How fast the integrand decays is everything.*

---

## 3. Integral Comparison Tests

For non-negative functions $`f(x), g(x)`$:

* **If it's bigger than something that diverges, it diverges.**

* **If it's smaller than something that converges, it converges** (and the convergent integral gives an upper bound).

### Worked Comparison Examples

* **Example 10:** $`\displaystyle 0 \lt \int_0^1 \frac{dx}{\sqrt{x} + e^x} \le \int_0^1 \frac{dx}{\sqrt{x}} = 2`$ (converges; numerically $`\approx 0.7061`$).

* **Example 11:** $`\displaystyle 0 \lt \int_1^\infty \frac{dx}{x^3(x^4 + 1)} \le \frac{1}{2}\int_1^\infty \frac{dx}{x^3} = \frac{1}{4}`$ (converges; exact value $`\frac{1}{2} - \frac{\pi}{8} \approx 0.1073`$).

* **Example 12:** $`\displaystyle \int_1^\infty \frac{x^2 + 5x + 1}{x^3 + 2x^2 + 3x + 5}\,dx \ge \frac{1}{11}\int_1^\infty \frac{dx}{x} = \infty`$ (diverges).

---

## 4. L'Hôpital's Rule & Growth-Rate Hierarchy

When $`\lim_{x \to a} \frac{f(x)}{g(x)}`$ is indeterminate ($`\frac{0}{0}`$ or $`\frac{\infty}{\infty}`$), $`\lim_{x \to a} \frac{f(x)}{g(x)} = \lim_{x \to a} \frac{f'(x)}{g'(x)}`$.

* **Polynomials vs. Exponentials (Examples 16 & 17):** For any polynomial $`P(x)`$, $`\lim_{x \to \infty} \frac{P(x)}{e^x} = 0`$. Combining this with tabular integration yields:

```math
\int_0^\infty x^3 e^{-x}\,dx = \lim_{n \to \infty}\left[6 - \frac{n^3 + 3n^2 + 6n + 6}{e^n}\right] = 6
```

* **Damped Oscillation via Squeeze Theorem (Example 18):**

```math
\int_0^\infty e^{-x}\sin(4x)\,dx = \frac{4}{17}
```

* **Logarithms vs. Powers (Example 19):** For any $`a \gt 1`$ (e.g., $`a = 2`$), substituting $`u = \ln x`$ shows:

```math
\int_a^\infty \frac{dx}{x\ln x} = \lim_{n \to \infty}\Big[\ln(\ln n) - \ln(\ln a)\Big] = \infty
```

Even though $`\int_1^\infty \frac{dx}{x^{1+\varepsilon}}`$ converges for any $`\varepsilon \gt 0`$, a single $`\ln x`$ factor is not enough to push $`1/x`$ over the convergence threshold:

> **Growth Hierarchy:** Logarithms grow slower than polynomials, which grow slower than exponentials ($`\ln x \ll x^\varepsilon \ll e^x`$).
