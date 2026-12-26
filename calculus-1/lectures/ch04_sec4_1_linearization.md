# Chapter 4, Section 4.1: Linearization & Tangent Lines

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

The tangent line to a differentiable function $`f`$ at $`\big(a, f(a)\big)`$ has slope $`m = f'(a)`$ and passes through $`\big(a, f(a)\big)`$. Writing it in point-slope form and isolating $`y`$ defines the **linearization of $`f`$ at $`a`$**:

```math
L(x) = f(a) + f'(a)(x - a)
```

> **Intuition:** If you are a very tiny bug crawling on a smooth curve, the curve looks like a straight line—just as the Earth looks flat from the ground. Near $`x = a`$, $`L(x)`$ is the best linear approximation to $`f(x)`$.

---

## Worked Examples

1. **Polynomial Linearization (Example 1):** Find the linearization of $`f(x) = x^3 - 5x^2 + 3x - 1`$ at $`a = 1`$.

   * $`f(1) = 1 - 5 + 3 - 1 = -2`$

   * $`f'(x) = 3x^2 - 10x + 3 \implies f'(1) = 3 - 10 + 3 = -4`$

   * $`L(x) = -2 - 4(x - 1) = -4x + 2`$

2. **Trigonometric Product (Example 2):** Find the linearization of $`g(x) = x^3\sin(\pi x)`$ at $`a = 2`$.

   * $`g(2) = 8\sin(2\pi) = 0`$

   * $`g'(x) = 3x^2\sin(\pi x) + \pi x^3\cos(\pi x) \implies g'(2) = 0 + 8\pi(1) = 8\pi`$

   * $`L(x) = 0 + 8\pi(x - 2) = 8\pi x - 16\pi`$

3. **Approximation Error (Example 3):** Approximate $`f(1.01)`$ using $`L(x) = -4x + 2`$ from Example 1:

   * $`L(1.01) = -4(1.01) + 2 = -2.04`$

   * Exact value: $`f(1.01) = (1.01)^3 - 5(1.01)^2 + 3(1.01) - 1 = -2.040199`$

   * Absolute error: $`|f(1.01) - L(1.01)| = 0.000199`$

![The curve y = square root of x with its tangent line at x = 4, and the small gap between them at x = 6.](../../figures/c1-linearization.svg)

*Figure. Near the point of tangency the tangent line is almost indistinguishable from the curve; the gap between them is the error of the linear approximation.*
