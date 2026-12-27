# Chapter 7, Section 7.3: Trigonometric & Hyperbolic Substitutions

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Unlike standard $`u`$-substitution ($`u = f(x)`$), trigonometric and hyperbolic substitutions work "backwards" via $`x = f(\theta)`$ or $`x = f(u)`$ to eliminate quadratic radicals using Pythagorean identities.

Why should a trigonometric function help with a square root? Because each Pythagorean identity turns a sum or difference of squares into a single square:

```math
1 - \sin^2\theta = \cos^2\theta, \qquad \sec^2\theta - 1 = \tan^2\theta, \qquad \tan^2\theta + 1 = \sec^2\theta
```

Each substitution in the chart below is chosen so that the expression under the radical becomes a perfect square, and the radical disappears.

## 1. Summary Chart: Trigonometric vs. Hyperbolic Substitutions

| Radical / Expression | Trigonometric Substitution | Result | Hyperbolic Substitution | Result |
| :-: | :-: | :-: | :-: | :-: |
| $`\sqrt{a^2 - x^2}`$ | $`x = a\sin\theta`$ | $`a\cos\theta`$ | $`x = a\tanh u`$ | $`a\operatorname{sech} u`$ |
| $`\sqrt{x^2 - a^2}`$ | $`x = a\sec\theta`$ | $`\pm a\tan\theta`$ | $`x = a\cosh u`$ | $`\pm a\sinh u`$ |
| $`\sqrt{x^2 + a^2}`$ | $`x = a\tan\theta`$ | $`a\sec\theta`$ | $`x = a\sinh u`$ | $`a\cosh u`$ |

Every problem then has three steps: substitute for $`x`$ and for $`dx`$; integrate with respect to the new variable; and translate the answer back into $`x`$. For the last step, draw the right triangle that the substitution describes (the figure below shows the one for $`x = a\sin\theta`$) and read the needed functions of $`\theta`$ off its sides.

The angle is restricted so that the substitution is one-to-one, exactly as for the inverse trigonometric functions in Section 4.4. For $`x = a\sin\theta`$ we take $`-\frac{\pi}{2} \le \theta \le \frac{\pi}{2}`$, where $`\cos\theta \ge 0`$, so that $`\sqrt{a^2 - x^2} = a\cos\theta`$ with no ambiguity of sign. For $`x = a\sec\theta`$ the sign does depend on the branch, which is the reason for the $`\pm`$ in the chart and for the two cases in Example 2.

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

### Example: The area of a circle

Find $`\displaystyle \int \sqrt{a^2 - x^2}\,dx`$.

Let $`x = a\sin\theta`$, so that $`dx = a\cos\theta\,d\theta`$ and $`\sqrt{a^2 - x^2} = a\cos\theta`$:

```math
\int \sqrt{a^2 - x^2}\,dx = a^2\int \cos^2\theta\,d\theta = \frac{a^2}{2}\big(\theta + \sin\theta\cos\theta\big) + C
```

using Example 6 of Section 7.2 and $`\sin 2\theta = 2\sin\theta\cos\theta`$. Now back to $`x`$. From the triangle in the figure, $`\sin\theta = \dfrac{x}{a}`$ and $`\cos\theta = \dfrac{\sqrt{a^2 - x^2}}{a}`$, and $`\theta = \sin^{-1}\dfrac{x}{a}`$:

```math
\int \sqrt{a^2 - x^2}\,dx = \frac{a^2}{2}\sin^{-1}\frac{x}{a} + \frac{x\sqrt{a^2 - x^2}}{2} + C
```

Between $`x = -a`$ and $`x = a`$ the second term vanishes at both limits, and the first gives $`\dfrac{a^2}{2}\left(\dfrac{\pi}{2} + \dfrac{\pi}{2}\right) = \dfrac{\pi a^2}{2}`$. This is the area under the semicircle $`y = \sqrt{a^2 - x^2}`$, so the whole circle has area $`\pi a^2`$. The familiar formula has finally been derived.

### Example: Reading the answer off the triangle

Find $`\displaystyle \int \frac{dx}{x^2\sqrt{x^2 + 4}}`$.

Let $`x = 2\tan\theta`$, so that $`dx = 2\sec^2\theta\,d\theta`$ and $`\sqrt{x^2 + 4} = 2\sec\theta`$:

```math
\int \frac{2\sec^2\theta\,d\theta}{4\tan^2\theta\cdot 2\sec\theta} = \frac{1}{4}\int \frac{\sec\theta}{\tan^2\theta}\,d\theta = \frac{1}{4}\int \frac{\cos\theta}{\sin^2\theta}\,d\theta = -\frac{1}{4\sin\theta} + C
```

The triangle for $`\tan\theta = \dfrac{x}{2}`$ has opposite side $`x`$, adjacent side $`2`$ and hypotenuse $`\sqrt{x^2 + 4}`$, so $`\sin\theta = \dfrac{x}{\sqrt{x^2 + 4}}`$ and

```math
\int \frac{dx}{x^2\sqrt{x^2 + 4}} = -\frac{\sqrt{x^2 + 4}}{4x} + C
```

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

Example 13 shows why the hyperbolic route is often faster. With $`x = a\sinh u`$ the radical becomes $`a\cosh u`$ and $`dx = a\cosh u\,du`$, so the integral is

```math
a^2\int \cosh^2 u\,du = \frac{a^2}{2}\int \big(1 + \cosh 2u\big)\,du = \frac{a^2}{2}\big(u + \sinh u\cosh u\big)
```

and at the upper limit $`\sinh u = \dfrac{b}{a}`$ and $`\cosh u = \dfrac{\sqrt{b^2 + a^2}}{a}`$. The trigonometric route through $`x = a\tan\theta`$ (Example 5) leads instead to $`\int \sec^3\theta\,d\theta`$, one of the more troublesome integrals of Section 7.2. No triangle is needed either: the identity $`\cosh^2 u - \sinh^2 u = 1`$ does the translating.

### Example: A hyperbolic cosine substitution

For $`x \gt 3`$, let $`x = 3\cosh u`$ with $`u \gt 0`$. Then $`dx = 3\sinh u\,du`$ and $`\sqrt{x^2 - 9} = 3\sinh u`$, so

```math
\int \frac{dx}{\sqrt{x^2 - 9}} = \int du = u + C = \cosh^{-1}\frac{x}{3} + C = \ln\!\left(x + \sqrt{x^2 - 9}\right) + C
```

where the constant $`-\ln 3`$ has been absorbed into $`C`$. Compare Example 2, where an integral of the same kind required $`\int \sec\theta\,d\theta`$ and a discussion of signs.
