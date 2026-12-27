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

The point of replacing $`f`$ by $`L`$ is that a linear function is the easiest kind there is to compute with. Evaluating $`f`$ may require a calculator; evaluating $`L`$ requires one multiplication and one addition. The price is an error, which is small near $`a`$ and grows as $`x`$ moves away. Because the tangent line agrees with the curve in both height and slope at $`a`$, the error turns out to be roughly proportional to $`(x - a)^2`$: halving the distance from $`a`$ cuts the error to about a quarter.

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

The error in the third example illustrates the remark about squares. At $`x = 1.01`$, a distance $`0.01`$ from the point of tangency, the error was about $`0.0002`$. At $`x = 1.1`$, ten times as far away, $`L(1.1) = -2.4`$ while $`f(1.1) = -2.419`$: the error, $`0.019`$, is about a hundred times larger.

### Example: Estimating a square root

The figure shows $`f(x) = \sqrt{x}`$ and its tangent line at $`a = 4`$. Since $`f(4) = 2`$, and $`f'(x) = \dfrac{1}{2\sqrt{x}}`$ gives $`f'(4) = \tfrac{1}{4}`$,

```math
L(x) = 2 + \frac{1}{4}(x - 4)
```

So $`\sqrt{4.1} \approx L(4.1) = 2.025`$, against the true value $`2.02485\ldots`$. Farther away, at the point marked in the figure, $`\sqrt{6} \approx L(6) = 2.5`$, against the true value $`2.449\ldots`$. The tangent line lies above the curve, so both estimates are slightly too large, and the second, being farther from $`4`$, is much the worse.

The recipe for estimating a number such as $`\sqrt{4.1}`$ is always the same: choose a function $`f`$, and a nearby point $`a`$ at which both $`f(a)`$ and $`f'(a)`$ are easy to compute.

### An approximation worth remembering

Linearizing $`(1 + x)^k`$ at $`a = 0`$ gives a formula that is used constantly in science and engineering when $`x`$ is small:

```math
(1 + x)^k \approx 1 + kx
```

With $`k = \tfrac{1}{2}`$ it says that $`\sqrt{1 + x} \approx 1 + \tfrac{x}{2}`$, so that $`\sqrt{1.02} \approx 1.01`$ (the true value is $`1.00995\ldots`$). With $`k = -1`$ it says that $`\dfrac{1}{1 + x} \approx 1 - x`$, so that $`\dfrac{1}{1.03} \approx 0.97`$ (the true value is $`0.97087\ldots`$).

### Differentials

Writing $`dx`$ for a small change $`x - a`$ in the input, the corresponding change along the tangent line is called the **differential**, $`dy = f'(a)\,dx`$. It approximates the actual change $`\Delta y`$ in the function, and it is the natural tool for estimating how an error in a measurement is passed on to a quantity computed from it.

Suppose the edge of a cube is measured as $`10`$ cm, with a possible error of $`0.1`$ cm. The volume $`V = s^3`$ then has $`dV = 3s^2\,ds = 3(100)(0.1) = 30`$. So the computed volume of $`1000`$ cubic centimeters may be off by about $`30`$, or $`3`$ percent: three times the percentage error in the edge.
