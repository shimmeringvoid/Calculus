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

An integral over the whole line is split at any convenient point $`c`$, and *both* halves must converge:

```math
\int_{-\infty}^{\infty} f(x)\,dx = \int_{-\infty}^{c} f(x)\,dx + \int_{c}^{\infty} f(x)\,dx
```

The second type of improper integral has a finite interval, but an integrand that is unbounded at an endpoint. If $`f`$ is continuous on $`(a, b]`$ and unbounded near $`a`$, the troublesome endpoint is approached through a limit:

```math
\int_a^b f(x)\,dx = \lim_{h \to 0^+} \int_{a+h}^b f(x)\,dx
```

and similarly at $`b`$. If the trouble lies at a point $`c`$ inside the interval, the integral is split at $`c`$, and again both pieces must converge.

In every case the idea is the same: integrate over an ordinary interval, where the Fundamental Theorem applies, and then see what happens as the interval is stretched toward the trouble.

* **Example 5 (Doubly Infinite):** $`\displaystyle \int_{-\infty}^{\infty} \frac{dx}{1 + x^2} = \lim_{n \to \infty}\big[\tan^{-1}(n) - \tan^{-1}(-n)\big] = \frac{\pi}{2} - \left(-\frac{\pi}{2}\right) = \pi`$.

* **Example 14 (Laplace Transform of $`1`$):** For $`s \gt 0`$, $`\displaystyle \int_0^\infty e^{-st}\,dt = \frac{1}{s}`$.

In Example 5 the limit was taken symmetrically, with the same $`n`$ in both directions. That is safe here because each half converges by itself, to $`\dfrac{\pi}{2}`$. It is not safe in general: $`\displaystyle \int_{-n}^{n} x\,dx = 0`$ for every $`n`$, yet $`\displaystyle \int_{-\infty}^{\infty} x\,dx`$ diverges, because neither half converges.

### Example: Two curves that look alike

```math
\int_1^\infty \frac{dx}{x^2} = \lim_{n \to \infty}\left[-\frac{1}{x}\right]_1^n = \lim_{n \to \infty}\left(1 - \frac{1}{n}\right) = 1
```

```math
\int_1^\infty \frac{dx}{x} = \lim_{n \to \infty} \Big[\ln x\Big]_1^n = \lim_{n \to \infty} \ln n = \infty
```

Both integrands tend to zero, but only the first does so fast enough for the area to be finite. These are the two curves in the figure below.

### Example: An unbounded integrand

The integrand $`x^{-2/3}`$ is unbounded as $`x \to 0^+`$:

```math
\int_0^1 \frac{dx}{x^{2/3}} = \lim_{h \to 0^+}\Big[3x^{1/3}\Big]_h^1 = \lim_{h \to 0^+}\big(3 - 3h^{1/3}\big) = 3
```

The region is infinitely tall, and its area is finite all the same.

### Example: A trap

It is tempting to write

```math
\int_{-1}^{1} \frac{dx}{x^2} = \left[-\frac{1}{x}\right]_{-1}^{1} = -1 - 1 = -2
```

but the answer is absurd: the integrand is positive, and its integral cannot be negative. The integrand is unbounded at $`x = 0`$, inside the interval, so the Fundamental Theorem does not apply. Splitting at $`0`$, the piece $`\displaystyle \int_0^1 \frac{dx}{x^2} = \lim_{h \to 0^+}\left(\frac{1}{h} - 1\right) = \infty`$, so the integral diverges. Always look for points where the integrand blows up before integrating.

---

## 2. Convergence & Divergence of the $`p`$-Integral

There is a striking duality between $`p`$-integrals on $`(0, 1]`$ and $`[1, \infty)`$:

| Integral | $`0 \lt p \lt 1`$ | $`p = 1`$ | $`p \gt 1`$ |
| :-: | :-: | :-: | :-: |
| $`\displaystyle \int_0^1 \frac{dx}{x^p}`$ | **Converges** to $`\dfrac{1}{1 - p}`$ | Diverges ($`\infty`$) | Diverges ($`\infty`$) |
| $`\displaystyle \int_1^\infty \frac{dx}{x^p}`$ | Diverges ($`\infty`$) | Diverges ($`\infty`$) | **Converges** to $`\dfrac{1}{p - 1}`$ |

![The curves 1 over x and 1 over x squared from x = 1 onward, with the areas beneath them shaded.](../../figures/c2-improper.svg)

*Figure. Both curves sink to zero, yet the areas out to infinity are utterly different: under 1/x² the total is exactly 1, under 1/x it is infinite. How fast the integrand decays is everything.*

The table comes from one computation. For $`p \ne 1`$,

```math
\int_1^n \frac{dx}{x^p} = \frac{n^{1-p} - 1}{1 - p}
```

and as $`n \to \infty`$ the power $`n^{1-p}`$ tends to $`0`$ if $`p \gt 1`$ and to infinity if $`p \lt 1`$. On $`(0, 1]`$ the same antiderivative is evaluated at a small number $`h`$ instead of a large number $`n`$, and $`h^{1-p}`$ behaves in the opposite way, tending to $`0`$ only if $`p \lt 1`$. For $`p = 1`$ the antiderivative is $`\ln x`$, which is unbounded in both directions, so $`\dfrac{1}{x}`$ sits exactly on the boundary and fails both tests.

The duality is not an accident. The substitution $`x = \dfrac{1}{u}`$ exchanges the two intervals and turns $`\displaystyle \int_0^1 \frac{dx}{x^p}`$ into $`\displaystyle \int_1^\infty \frac{du}{u^{2-p}}`$, and $`2 - p \gt 1`$ exactly when $`p \lt 1`$.

---

## 3. Integral Comparison Tests

For non-negative functions $`f(x), g(x)`$:

* **If it's bigger than something that diverges, it diverges.**

* **If it's smaller than something that converges, it converges** (and the convergent integral gives an upper bound).

### Worked Comparison Examples

* **Example 10:** $`\displaystyle 0 \lt \int_0^1 \frac{dx}{\sqrt{x} + e^x} \le \int_0^1 \frac{dx}{\sqrt{x}} = 2`$ (converges; numerically $`\approx 0.7061`$).

* **Example 11:** $`\displaystyle 0 \lt \int_1^\infty \frac{dx}{x^3(x^4 + 1)} \le \frac{1}{2}\int_1^\infty \frac{dx}{x^3} = \frac{1}{4}`$ (converges; exact value $`\frac{1}{2} - \frac{\pi}{8} \approx 0.1073`$).

* **Example 12:** $`\displaystyle \int_1^\infty \frac{x^2 + 5x + 1}{x^3 + 2x^2 + 3x + 5}\,dx \ge \frac{1}{11}\int_1^\infty \frac{dx}{x} = \infty`$ (diverges).

The comparison in each example comes from a simple inequality. In Example 10, $`x + e^x \gt x`$, so $`\sqrt{x + e^x} \gt \sqrt{x}`$, and a larger denominator makes a smaller fraction. In Example 11, $`x^4 + 1 \ge 2`$ for $`x \ge 1`$. In Example 12, for $`x \ge 1`$ the numerator is at least $`x^2`$ and the denominator is at most $`x^3 + 2x^3 + 3x^3 + 5x^3 = 11x^3`$, so the integrand is at least $`\dfrac{1}{11x}`$.

To decide which comparison to try, look at the dominant terms. For large $`x`$ the integrand of Example 12 behaves like $`\dfrac{x^2}{x^3} = \dfrac{1}{x}`$, which suggests divergence, and the integrand of Example 11 behaves like $`\dfrac{1}{x^7}`$, which suggests convergence. The inequality then makes the guess rigorous.

The tests give no information in the other two cases. Being *smaller* than something that diverges, or *bigger* than something that converges, proves nothing.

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

In Example 18 the antiderivative, found by the cyclic method of Section 7.1, is $`-\dfrac{e^{-x}(\sin 4x + 4\cos 4x)}{17}`$. At $`x = 0`$ it equals $`-\dfrac{4}{17}`$. As $`x \to \infty`$ it is squeezed to zero, because $`|\sin 4x + 4\cos 4x| \le 5`$ while $`e^{-x} \to 0`$.

### Example: Three limits by L'Hôpital's Rule

A polynomial against an exponential, applying the rule until the numerator is a constant:

```math
\lim_{x \to \infty} \frac{x^3}{e^x} = \lim_{x \to \infty} \frac{3x^2}{e^x} = \lim_{x \to \infty} \frac{6x}{e^x} = \lim_{x \to \infty} \frac{6}{e^x} = 0
```

A logarithm against a power:

```math
\lim_{x \to \infty} \frac{\ln x}{\sqrt{x}} = \lim_{x \to \infty} \frac{1/x}{1/(2\sqrt{x})} = \lim_{x \to \infty} \frac{2}{\sqrt{x}} = 0
```

A product of the form $`0 \cdot \infty`$ must first be rewritten as a quotient:

```math
\lim_{x \to 0^+} x\ln x = \lim_{x \to 0^+} \frac{\ln x}{1/x} = \lim_{x \to 0^+} \frac{1/x}{-1/x^2} = \lim_{x \to 0^+} (-x) = 0
```

The first two limits are the growth hierarchy in miniature. The third says that near zero the logarithm is no match for even the first power of $`x`$.

### Example: Factorials as integrals

Let $`I_n = \displaystyle \int_0^\infty x^n e^{-x}\,dx`$. Integrating by parts with $`u = x^n`$ and $`dv = e^{-x}\,dx`$,

```math
I_n = \lim_{b \to \infty}\Big[-x^n e^{-x}\Big]_0^b + n\int_0^\infty x^{n-1}e^{-x}\,dx = 0 + n\,I_{n-1}
```

where the bracket vanishes at infinity because the exponential beats the polynomial. Since $`I_0 = \displaystyle \int_0^\infty e^{-x}\,dx = 1`$, it follows that $`I_1 = 1`$, $`I_2 = 2`$, $`I_3 = 6`$ (the result of Examples 16 and 17), and in general

```math
\int_0^\infty x^n e^{-x}\,dx = n!
```

The integral still makes sense when $`n`$ is not a whole number, and that is how the factorial is extended to other numbers: the result is called the **gamma function**.
