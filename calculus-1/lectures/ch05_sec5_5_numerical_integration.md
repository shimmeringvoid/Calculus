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
