# Chapter 4, Section 4.2: Newton's Method

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

**Newton's Method** finds numerical roots of $`f(x) = 0`$ when algebraic formulas do not exist. Starting from an initial guess $`x_0`$, follow the tangent line $`L(x) = f(x_0) + f'(x_0)(x - x_0)`$ down to the $`x`$-axis ($`L(x_1) = 0`$) to get an improved guess $`x_1`$, and iterate:

```math
x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}
```

Ordinarily, each iteration roughly **doubles** the number of correct digits (**quadratic convergence**).

## 1. The Newton Transform & Fixed Points

Replacing $`x_n`$ by $`x`$ defines the **Newton transform** of $`f`$:

```math
F(x) = x - \frac{f(x)}{f'(x)}
```

Whenever $`f(r) = 0`$ (and $`f'(r) \neq 0`$), we have $`F(r) = r - \frac{0}{f'(r)} = r`$. Thus, **the roots of $`f`$ are precisely the fixed points of its Newton transform $`F`$!**

![The parabola y = x squared minus 2 with two Newton steps starting from x = 2, landing at 1.5 and then near 1.417.](../../figures/c1-newton.svg)

*Figure. Newton's method: follow the tangent line down to the axis, go straight up to the curve, and repeat. Here f(x) = x² − 2, so the iterates home in on √2.*

---

## 2. Worked Examples (Implemented in Calculus I, Lab 2)

* **Example 3 ($`\sqrt[5]{7}`$ via $`g(x) = x^5 - 7`$, $`x_0 = 1`$):**

```math
x_{n+1} = x_n - \frac{x_n^5 - 7}{5x_n^4} = \frac{4x_n^5 + 7}{5x_n^4} \implies x_1 = \frac{11}{5} = 2.2
```

* **Example 4 ($`f(x) = x^3 - 5x^2 + 5x + 1`$, $`x_0 = 1`$):**
  With $`f'(x) = 3x^2 - 10x + 5`$:

```math
x_1 = 1 - \frac{2}{-2} = 2, \qquad x_2 = 2 - \frac{-1}{-3} = \frac{5}{3} \approx 1.666667
```

* **Example 5 ($`x^3 + 2 = \sin x`$):** Rewrite as $`f(x) = x^3 - \sin x + 2 = 0`$:

```math
x_{n+1} = x_n - \frac{x_n^3 - \sin x_n + 2}{3x_n^2 - \cos x_n}
```

---

## 3. When Newton's Method Fails

1. **Horizontal tangent ($`f'(x_n) = 0`$):** Division by zero; the tangent line is parallel to the $`x`$-axis and never intersects it.

2. **Oscillation:** Iterates bounce forever in a 2-cycle (or $`k`$-cycle).

3. **Chaotic / Erratic behavior:** Iterates wander without settling down. *(In the complex plane, the boundaries between basins of attraction of Newton's Method form intricate fractals!)*
