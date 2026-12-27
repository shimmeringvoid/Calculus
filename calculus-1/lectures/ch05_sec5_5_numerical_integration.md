# Chapter 5, Section 5.5: Numerical Integration (Modernized Supplement)

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

*(Note: In the original 1998–2007 course, Section 5.5 was skipped. This concise modernized overview bridges Riemann sums in Calculus I Lab 4 to the full error-bound treatment in Calculus II, Section 5.8 and Lab 2.)*

Many elementary functions—such as $`e^{-x^2}`$ or $`\frac{\sin x}{x}`$—have **no elementary antiderivative**, so FTC Part 2 cannot be applied directly. Instead, we approximate $`\int_a^b f(x)\,dx`$ on a uniform partition $`x_i = a + i\,\Delta x`$ ($`\Delta x = \frac{b-a}{n}`$):

1. **Midpoint Rule ($`M_n`$):** Uses rectangles evaluated at subinterval midpoints $`\bar{x}_i = \frac{x_{i-1} + x_i}{2}`$:

```math
M_n = \Delta x \sum_{i=1}^{n} f(\bar{x}_i)
```

2. **Trapezoidal Rule ($`T_n`$):** Connects adjacent points with straight lines (trapezoids):

```math
T_n = \frac{\Delta x}{2}\Big[f(x_0) + 2f(x_1) + 2f(x_2) + \cdots + 2f(x_{n-1}) + f(x_n)\Big]
```

3. **Simpson's Rule ($`S_n`$, $`n`$ even):** Fits parabolas through consecutive triples of points:

```math
S_n = \frac{\Delta x}{3}\Big[f(x_0) + 4f(x_1) + 2f(x_2) + 4f(x_3) + \cdots + 4f(x_{n-1}) + f(x_n)\Big]
```

In Python, `scipy.integrate.quad` uses adaptive quadrature to achieve near machine-precision accuracy automatically.

![Four trapezoids approximating the area under y = 1 over x from 1 to 2.](../../figures/trapezoid-rule.svg)

*Figure. The Trapezoidal Rule with n = 4 on ∫₁² dx/x = ln 2: straight chords replace the curve. Because 1/x is concave up, every chord lies above it and the estimate is slightly too big.*

### Example: The three rules on one integral

Apply each rule with $`n = 4`$ to the integral in the figure, $`\displaystyle \int_1^2 \frac{dx}{x} = \ln 2 = 0.693147\ldots`$ Here $`\Delta x = 0.25`$, and the partition points are $`1`$, $`1.25`$, $`1.5`$, $`1.75`$ and $`2`$.

```math
T_4 = \frac{0.25}{2}\left[1 + 2\left(\frac{1}{1.25}\right) + 2\left(\frac{1}{1.5}\right) + 2\left(\frac{1}{1.75}\right) + \frac{1}{2}\right] = 0.697024
```

```math
M_4 = 0.25\left[\frac{1}{1.125} + \frac{1}{1.375} + \frac{1}{1.625} + \frac{1}{1.875}\right] = 0.691220
```

```math
S_4 = \frac{0.25}{3}\left[1 + 4\left(\frac{1}{1.25}\right) + 2\left(\frac{1}{1.5}\right) + 4\left(\frac{1}{1.75}\right) + \frac{1}{2}\right] = 0.693254
```

| Rule | Estimate | Error |
|---| :-: | :-: |
| Trapezoidal, $`T_4`$ | $`0.697024`$ | $`+0.003877`$ |
| Midpoint, $`M_4`$ | $`0.691220`$ | $`-0.001927`$ |
| Simpson, $`S_4`$ | $`0.693254`$ | $`+0.000107`$ |

Three things are worth noticing, and all of them are general. The trapezoidal estimate is too large and the midpoint estimate too small, because the curve is concave up. The midpoint error is about half the size of the trapezoidal error. And Simpson's Rule, using the same five function values as the Trapezoidal Rule, is more than thirty times as accurate. Calculus II derives the error bounds that explain these observations.
