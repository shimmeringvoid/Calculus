# Chapter 7, Section 7.3: Trigonometric & Hyperbolic Substitutions

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Unlike standard $`u`$-substitution ($`u = f(x)`$), trigonometric and hyperbolic substitutions work "backwards" via $`x = f(\theta)`$ or $`x = f(u)`$ to eliminate quadratic radicals using Pythagorean identities.

## 1. Summary Chart: Trigonometric vs. Hyperbolic Substitutions

| Radical / Expression | Trigonometric Substitution | Result | Hyperbolic Substitution | Result |
| :-: | :-: | :-: | :-: | :-: |
| $`\sqrt{a^2 - x^2}`$ | $`x = a\sin\theta`$ | $`a\cos\theta`$ | $`x = a\tanh u`$ | $`a\operatorname{sech} u`$ |
| $`\sqrt{x^2 - a^2}`$ | $`x = a\sec\theta`$ | $`\pm a\tan\theta`$ | $`x = a\cosh u`$ | $`\pm a\sinh u`$ |
| $`\sqrt{x^2 + a^2}`$ | $`x = a\tan\theta`$ | $`a\sec\theta`$ | $`x = a\sinh u`$ | $`a\cosh u`$ |

---

## 2. Core Trigonometric Substitution Examples

1. **$`\displaystyle \int \frac{dx}{\sqrt{a^2 - x^2}}`$ ($`a \gt 0`$):** Let $`x = a\sin\theta`$, $`dx = a\cos\theta\,d\theta`$ for $`\theta \in (-\pi/2, \pi/2)`$:

```math
\int \frac{a\cos\theta\,d\theta}{a\cos\theta} = \theta + C = \sin^{-1}\!\left(\frac{x}{a}\right) + C
```

2. **$`\displaystyle \int \frac{dx}{\sqrt{x^2 - 1}}`$ ($`|x| \gt 1`$):** Let $`x = \sec\theta`$, $`dx = \sec\theta\tan\theta\,d\theta`$.

   * For $`x \gt 1`$ ($`\theta \in (0, \pi/2)`$, $`\tan\theta \gt 0`$): $`\int \sec\theta\,d\theta = \ln\left|x + \sqrt{x^2 - 1}\right| + C`$.

   * For $`x \lt -1`$ ($`\theta \in (\pi/2, \pi)`$, $`\tan\theta \lt 0`$): $`-\int \sec\theta\,d\theta = -\ln\left|x - \sqrt{x^2 - 1}\right| + C = \ln\left|x + \sqrt{x^2 - 1}\right| + C`$.

   * Both branches unify cleanly into:

     $`\displaystyle \int \frac{dx}{\sqrt{x^2 - 1}} = \ln\left|x + \sqrt{x^2 - 1}\right| + C`$

3. **Completing the Square — $`\displaystyle \int \sqrt{x^2 - 6x + 5}\,dx`$:**
   Write $`x^2 - 6x + 5 = (x - 3)^2 - 4`$, let $`u = x - 3 = 2\sec\theta`$:

```math
\int \sqrt{x^2 - 6x + 5}\,dx = \frac{(x - 3)\sqrt{x^2 - 6x + 5}}{2} - 2\ln\left|x - 3 + \sqrt{x^2 - 6x + 5}\right| + C
```

4. **$`\displaystyle \int \frac{dx}{\sqrt{x^2 + 1}}`$:** Let $`x = \tan\theta`$, $`dx = \sec^2\theta\,d\theta`$:

```math
\int \sec\theta\,d\theta = \ln\left(x + \sqrt{x^2 + 1}\right) + C
```

5. **$`\displaystyle \int \sqrt{x^2 + a^2}\,dx`$ ($`a \gt 0`$):** Let $`x = a\tan\theta`$, yielding $`a^2\int \sec^3\theta\,d\theta`$:

```math
\int \sqrt{x^2 + a^2}\,dx = \frac{x\sqrt{x^2 + a^2}}{2} + \frac{a^2}{2}\ln\left(x + \sqrt{x^2 + a^2}\right) + C
```

*(The constant of integration $`C`$ absorbs $`-\frac{a^2}{2}\ln a`$.)*

![A right triangle with hypotenuse a, opposite side x, adjacent side square root of a squared minus x squared, and angle theta.](../../figures/c2-trig-sub-triangle.svg)

*Figure. The reference triangle for x = a sin θ. It turns the radical into a side, √(a² − x²) = a cos θ, and it is how every answer in θ gets translated back into x.*

---

## 3. Hyperbolic Substitutions (Often Faster!)

* **Example 12 ($`\displaystyle \int \frac{dx}{\sqrt{x^2 + 1}}`$):** Let $`x = \sinh u`$, $`dx = \cosh u\,du`$:

```math
\begin{aligned}
\int \frac{\cosh u\,du}{\cosh u} &= u + C \\
&= \sinh^{-1} x + C \\
&= \ln\left(x + \sqrt{x^2 + 1}\right) + C
\end{aligned}
```

* **Example 13 ($`\displaystyle \int_0^b \sqrt{x^2 + a^2}\,dx`$):** With $`x = a\sinh u`$ and $`\cosh^2 u = \frac{1 + \cosh 2u}{2}`$:

```math
\int_0^b \sqrt{x^2 + a^2}\,dx = \frac{a^2}{2}\sinh^{-1}\!\left(\frac{b}{a}\right) + \frac{b\sqrt{b^2 + a^2}}{2}
```

* **Example 15 ($`\displaystyle \int \frac{dx}{a^2 - x^2}`$):** With $`x = a\tanh u`$, $`dx = a\operatorname{sech}^2 u\,du`$:

```math
\int \frac{dx}{a^2 - x^2} = \frac{1}{a}\tanh^{-1}\!\left(\frac{x}{a}\right) + C = \frac{1}{2a}\ln\left|\frac{a + x}{a - x}\right| + C
```
