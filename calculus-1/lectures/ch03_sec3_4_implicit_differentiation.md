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
