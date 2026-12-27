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

The formula comes from solving $`L(x_1) = 0`$ for $`x_1`$. The equation $`f(x_0) + f'(x_0)(x_1 - x_0) = 0`$ gives $`x_1 = x_0 - \dfrac{f(x_0)}{f'(x_0)}`$, and the same step is then repeated from $`x_1`$. This is the idea of Section 4.1 put to work: near a root the curve is nearly its tangent line, and finding where a *line* crosses the axis is trivial.

## 1. The Newton Transform & Fixed Points

Replacing $`x_n`$ by $`x`$ defines the **Newton transform** of $`f`$:

```math
F(x) = x - \frac{f(x)}{f'(x)}
```

Whenever $`f(r) = 0`$ (and $`f'(r) \neq 0`$), we have $`F(r) = r - \frac{0}{f'(r)} = r`$. Thus, **the roots of $`f`$ are precisely the fixed points of its Newton transform $`F`$!**

![The parabola y = x squared minus 2 with two Newton steps starting from x = 2, landing at 1.5 and then near 1.417.](../../figures/c1-newton.svg)

*Figure. Newton's method: follow the tangent line down to the axis, go straight up to the curve, and repeat. Here f(x) = x² − 2, so the iterates home in on √2.*

### Example: Computing the square root of 2

The figure shows Newton's method for $`f(x) = x^2 - 2`$, whose positive root is $`\sqrt{2}`$. Here $`f'(x) = 2x`$, and the Newton transform simplifies to a formula that was known in ancient Babylon:

```math
F(x) = x - \frac{x^2 - 2}{2x} = \frac{1}{2}\left(x + \frac{2}{x}\right)
```

Each new guess is the average of the old guess and $`2`$ divided by the old guess. Starting from $`x_0 = 2`$:

| $`n`$ | $`x_n`$ | Correct digits |
| :-: | :-: | :-: |
| $`0`$ | $`2`$ | $`0`$ |
| $`1`$ | $`1.5`$ | $`1`$ |
| $`2`$ | $`1.41666\ldots`$ | $`3`$ |
| $`3`$ | $`1.41421568\ldots`$ | $`6`$ |
| $`4`$ | $`1.41421356237\ldots`$ | $`12`$ |

Compare $`\sqrt{2} = 1.41421356237\ldots`$. The number of correct digits roughly doubles at each step, as promised. Bisection (Section 1.4) gains only about three digits in every ten steps.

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

In Example 3 the first step overshoots badly: from $`x_0 = 1`$ it jumps to $`2.2`$, although the root $`\sqrt[5]{7}`$ is about $`1.4758`$. The curve $`y = x^5 - 7`$ is so flat near $`x = 1`$ that its tangent line there reaches the axis far to the right. The method recovers, though. The next iterates are $`1.8198`$, $`1.5835`$, $`1.4895`$, $`1.4760`$ and $`1.4758`$, and from then on the digits settle quickly. A better starting guess saves the wasted steps, which is why it pays to locate a root roughly first, by a sketch or by the Intermediate Value Theorem.

In Example 5 no starting value was given. Since $`f(-2) = -6 + \sin 2 \lt 0`$ and $`f(-1) = 1 + \sin 1 \gt 0`$, there is a root between $`-2`$ and $`-1`$. From $`x_0 = -1.5`$ the method gives $`-1.4435`$ and then $`-1.4409`$, which is already correct to four decimal places.

---

## 3. When Newton's Method Fails

1. **Horizontal tangent ($`f'(x_n) = 0`$):** Division by zero; the tangent line is parallel to the $`x`$-axis and never intersects it.

2. **Oscillation:** Iterates bounce forever in a 2-cycle (or $`k`$-cycle).

3. **Chaotic / Erratic behavior:** Iterates wander without settling down. *(In the complex plane, the boundaries between basins of attraction of Newton's Method form intricate fractals!)*

### Example: A two-cycle

Take $`f(x) = x^3 - 2x + 2`$ and $`x_0 = 0`$. Since $`f(0) = 2`$ and $`f'(0) = -2`$, the first step gives $`x_1 = 0 - \tfrac{2}{-2} = 1`$. Then $`f(1) = 1`$ and $`f'(1) = 1`$ give $`x_2 = 1 - \tfrac{1}{1} = 0`$, and we are back where we started. The iterates alternate between $`0`$ and $`1`$ forever, although the function has a perfectly good root near $`-1.7693`$. Starting from $`x_0 = -2`$ instead finds that root in four steps.

The moral is that Newton's method is a superb way to *refine* an approximate root, and an unreliable way to *search* for one. In practice it is often combined with a slow but safe method, such as bisection, which supplies the starting guess.
