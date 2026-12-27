# Chapter 3, Section 3.4: Implicit Differentiation

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

An equation like $`y = x^2`$ defines $`y`$ **explicitly** as a function of $`x`$. An equation like $`x^2 + y^2 = 1`$ (the unit circle) defines $`y`$ **implicitly**—$`y`$ is not isolated on one side, yet locally it behaves like a function of $`x`$.

The entire secret of **implicit differentiation** is the **Chain Rule**: whenever you differentiate a term containing $`y`$ with respect to $`x`$, differentiate it normally and multiply by $`\frac{dy}{dx}`$:

```math
\frac{d}{dx}(y^2) = 2y\frac{dy}{dx}, \qquad \text{just as } \frac{d}{dx}(x^2) = 2x\frac{dx}{dx} = 2x
```

Why bother, when one could solve for $`y`$ first? Sometimes solving is possible but awkward: the circle gives two functions, $`y = \sqrt{1 - x^2}`$ and $`y = -\sqrt{1 - x^2}`$, and each needs the Chain Rule anyway. More often solving is impossible: no formula gives $`y`$ in terms of $`x`$ on the curve $`y^5 + y = x`$. Implicit differentiation finds the slope without ever solving.

The method has three steps. Differentiate both sides of the equation with respect to $`x`$, treating $`y`$ as an unknown function of $`x`$. Collect the terms that contain $`\dfrac{dy}{dx}`$. Solve for it. The answer usually involves both $`x`$ and $`y`$, which is no drawback: to find a slope we need to know the point anyway.

---

## Worked Examples

1. **Unit Circle ($`x^2 + y^2 = 1`$):**

```math
2x + 2y\frac{dy}{dx} = 0 \implies \frac{dy}{dx} = -\frac{x}{y}
```

2. **Mixed Product Terms ($`x^2 y - 2xy^2 = 10`$ at $`(-1, 2)`$, Example 4):**
   Differentiate term-by-term using the Product Rule and Chain Rule:

```math
\left(2xy + x^2\frac{dy}{dx}\right) - 2\left(y^2 + 2xy\frac{dy}{dx}\right) = 0
```

Substitute $`x = -1`$ and $`y = 2`$ immediately (much easier than solving symbolically first!):

```math
\big(2(-1)(2) + (-1)^2 y'\big) - 2\big(2^2 + 2(-1)(2) y'\big) = 0 \implies (-4 + y') - 2(4 - 4y') = 0
```

```math
-12 + 9y' = 0 \implies \left.\frac{dy}{dx}\right|_{(-1, 2)} = \frac{12}{9} = \frac{4}{3}
```

So the tangent line at $`(-1, 2)`$ is $`y - 2 = \frac{4}{3}(x + 1)`$.

3. **Vertical Tangent Lines (Example 5):** If substituting $`(x_0, y_0)`$ after implicit differentiation yields a contradiction (such as $`0 \cdot \frac{dy}{dx} = 1`$), then the assumption that $`\frac{dy}{dx}`$ exists fails—the curve has a **vertical tangent line** at that point.

![A circle of radius 5 with the radius to the point (3, 4) and the tangent line there.](../../figures/c1-implicit-circle.svg)

*Figure. On the circle x² + y² = 25 the tangent is perpendicular to the radius, so its slope is −x/y: at (3, 4) that is −3/4.*

The figure illustrates the first example on a larger circle, and the answer $`-x/y`$ can be confirmed without calculus. The radius to the point $`(x, y)`$ has slope $`y/x`$, and the tangent to a circle is perpendicular to the radius, so its slope is the negative reciprocal. The answer can also be checked against the explicit formula: on the upper half of the unit circle $`y = \sqrt{1 - x^2}`$, and the Chain Rule gives $`\dfrac{dy}{dx} = \dfrac{-x}{\sqrt{1 - x^2}}`$, which is $`-\dfrac{x}{y}`$ again.

### Example: A curve that cannot be solved for $`y`$

Find the tangent line to the curve $`y^5 + y = x`$ at the point $`(2, 1)`$.

The point is on the curve, since $`1 + 1 = 2`$. Differentiating both sides with respect to $`x`$,

```math
5y^4\frac{dy}{dx} + \frac{dy}{dx} = 1 \qquad \text{so} \qquad \frac{dy}{dx} = \frac{1}{5y^4 + 1}
```

At $`(2, 1)`$ the slope is $`\tfrac{1}{6}`$, and the tangent line is $`y - 1 = \tfrac{1}{6}(x - 2)`$. No formula for $`y`$ was needed, and none exists.

### Example: Where the tangent to a circle is vertical

For the unit circle, $`\dfrac{dy}{dx} = -\dfrac{x}{y}`$ is undefined where $`y = 0`$, at the points $`(1, 0)`$ and $`(-1, 0)`$. Substituting $`(1, 0)`$ into the differentiated equation $`2x + 2y\,\dfrac{dy}{dx} = 0`$ gives $`2 + 0 \cdot \dfrac{dy}{dx} = 0`$, which no value of the derivative can satisfy. This is the contradiction described in the third example above, and the tangent lines at the two ends of the horizontal diameter are indeed vertical.

### Example: A second derivative, implicitly

Differentiate $`\dfrac{dy}{dx} = -\dfrac{x}{y}`$ once more with the Quotient Rule, remembering that $`y`$ is a function of $`x`$:

```math
\frac{d^2y}{dx^2} = -\frac{y - x\,\dfrac{dy}{dx}}{y^2} = -\frac{y + \dfrac{x^2}{y}}{y^2} = -\frac{x^2 + y^2}{y^3} = -\frac{1}{y^3}
```

using $`x^2 + y^2 = 1`$ in the last step. On the upper half of the circle, where $`y \gt 0`$, the second derivative is negative and the curve is concave down, as a glance at a circle confirms.
