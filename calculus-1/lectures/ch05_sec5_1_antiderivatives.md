# Chapter 5, Section 5.1: Antiderivatives (Indefinite Integrals)

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

An **antiderivative** of a function $`f`$ is a function $`F`$ whose derivative is $`f`$ ($`F'(x) = f(x)`$). Because the derivative of any constant is $`0`$, if $`F(x)`$ is one antiderivative of $`f(x)`$, then **all** antiderivatives of $`f`$ form a one-parameter family of curves:

```math
\int f(x)\,dx = F(x) + C
```

where $`C`$ is the **constant of integration**.

## 1. Linearity & Core Antiderivative Rules

Indefinite integration inherits **linearity** from differentiation:

```math
\int \big[r\,f(x) + s\,g(x)\big]\,dx = r\int f(x)\,dx + s\int g(x)\,dx
```

| Function | Indefinite Integral |
| :-: | :-: |
| $`k`$ (constant) | $`kx + C`$ |
| $`x^n\ (n \neq -1)`$ | $`\dfrac{x^{n+1}}{n + 1} + C`$ |
| $`\cos x`$ | $`\sin x + C`$ |
| $`\sin x`$ | $`-\cos x + C`$ |
| $`\sec^2 x`$ | $`\tan x + C`$ |
| $`\sec x\tan x`$ | $`\sec x + C`$ |

*(Every continuous function on an interval has an antiderivative on that interval—a weaker requirement than differentiability.)*

---

## 2. Worked Examples & Initial Value Problems

1. **Guess-and-Check with Chain Rule Compensation (Example 2):** Find $`\displaystyle \int \cos(3x)\,dx`$.

   * First guess: $`\sin(3x)`$, whose derivative is $`3\cos(3x)`$ (off by a factor of $`3`$).

   * Compensate by dividing by $`3`$:

     $`\displaystyle \int \cos(3x)\,dx = \frac{\sin(3x)}{3} + C`$

2. **Initial Value Problem (Example 3):** Find $`F(x)`$ if $`F'(x) = 8x^3 - 10\sec^2(5x)`$ and $`F(0) = 1`$.

   * Integrate term-by-term:

     $`\displaystyle F(x) = 8\cdot\frac{x^4}{4} - 10\cdot\frac{\tan(5x)}{5} + C = 2x^4 - 2\tan(5x) + C`$

   * Apply $`F(0) = 1`$: $`2(0)^4 - 2\tan(0) + C = 1 \implies C = 1`$.

   * Particular solution:

     $`\displaystyle F(x) = 2x^4 - 2\tan(5x) + 1`$
