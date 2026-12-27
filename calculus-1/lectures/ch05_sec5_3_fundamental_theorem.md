# Chapter 5, Section 5.3: The Fundamental Theorem of Calculus

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

The **Fundamental Theorem of Calculus (FTC)** reveals the profound inverse link between antiderivatives (Section 5.1) and definite integrals (Section 5.2), turning limit-of-Riemann-sum problems into simple endpoint evaluations.

## 1. FTC Part 2 (Evaluation Theorem)

If $`f`$ is continuous on $`[a, b]`$ and $`F`$ is any antiderivative of $`f`$ ($`F' = f`$), then:

```math
\int_a^b f(x)\,dx = \Big[F(x)\Big]_a^b = F(b) - F(a)
```

*(For simplicity, we always choose the antiderivative with $`C = 0`$.)*

### Worked Examples

1. **Example 1:** $`\displaystyle \int_0^1 x^3\,dx = \left[\frac{x^4}{4}\right]_0^1 = \frac{1}{4} - 0 = \frac{1}{4}`$.

2. **Example 4 (One Hump of the Sine Wave):**

```math
\int_0^\pi \sin x\,dx = \Big[-\cos x\Big]_0^\pi = (-\cos\pi) - (-\cos 0) = 1 - (-1) = 2
```

*(Surprisingly, the area under one full arch of $`\sin x`$ is the exact integer $`2`$!)*

The theorem is remarkable. The left-hand side is a limit of sums that involve the values of $`f`$ at every point between $`a`$ and $`b`$. The right-hand side involves an antiderivative at only two points. The idea behind it is that if $`F`$ is thought of as a position and $`f = F'`$ as the velocity, then adding up velocity times time over many short intervals gives the net change in position, $`F(b) - F(a)`$. A proof is sketched in the next part.

### Example: The earlier integrals, in one line each

The integral that took a summation formula in Section 5.2 is now immediate, and so is the area that was approximated there with a hundred rectangles:

```math
\int_0^1 x^2\,dx = \left[\frac{x^3}{3}\right]_0^1 = \frac{1}{3}
```

```math
\int_1^4 \big(x^3 - 10x^2 + 29x - 20\big)\,dx = \left[\frac{x^4}{4} - \frac{10x^3}{3} + \frac{29x^2}{2} - 20x\right]_1^4 = \frac{8}{3} - \left(-\frac{103}{12}\right) = \frac{45}{4}
```

### Example: Net change and total distance

A particle moves along a line with velocity $`v(t) = t^2 - 4`$ for $`0 \le t \le 3`$. Its net change in position is

```math
\int_0^3 (t^2 - 4)\,dt = \left[\frac{t^3}{3} - 4t\right]_0^3 = 9 - 12 = -3
```

so it ends $`3`$ units to the left of where it began. But it has travelled farther than that, because it moved to the left until $`t = 2`$, while $`v \lt 0`$, and then turned around. The total distance is the integral of the speed $`|v(t)|`$, found by splitting the interval at the turning point:

```math
\int_0^2 (4 - t^2)\,dt + \int_2^3 (t^2 - 4)\,dt = \frac{16}{3} + \frac{7}{3} = \frac{23}{3}
```

This is the difference between signed area and area, in a physical setting.

---

## 2. FTC Part 1 & the Leibniz Integral Rule

Define the accumulation function $`F(x) = \displaystyle \int_a^x f(t)\,dt`$. Then $`F(a) = 0`$ and:

```math
\frac{d}{dx}\int_a^x f(t)\,dt = f(x)
```

*(In Calculus II, this directly defines the natural logarithm as $`\ln x = \int_1^x \frac{1}{t}\,dt`$.)*

Part 1 says that integration and differentiation undo one another: build the area function of $`f`$, differentiate it, and $`f`$ comes back. The figure at the end of this section shows why. Increasing $`x`$ by a small amount $`dx`$ adds to the area a thin strip of height $`f(x)`$ and width $`dx`$, so the area grows at the rate $`f(x)`$.

Part 1 also explains Part 2. The function $`\int_a^x f(t)\,dt`$ is one antiderivative of $`f`$, so any other antiderivative $`F`$ differs from it by a constant: $`F(x) = \int_a^x f(t)\,dt + C`$. Setting $`x = a`$ shows that $`C = F(a)`$, and setting $`x = b`$ then gives $`\int_a^b f(t)\,dt = F(b) - F(a)`$.

Part 1 applies even when no formula for an antiderivative exists. The derivative of $`\int_1^x \sqrt{1 + t^3}\,dt`$ is $`\sqrt{1 + x^3}`$, although the integral itself cannot be written in terms of familiar functions.

### The Leibniz Integral Rule (FTC + Chain Rule)

When both limits of integration are differentiable functions of $`x`$, applying FTC Part 2 and the Chain Rule gives:

```math
\frac{d}{dx}\int_{g(x)}^{h(x)} f(t)\,dt = f\big(h(x)\big)\,h'(x) - f\big(g(x)\big)\,g'(x)
```

* **Example:** $`\displaystyle \frac{d}{dx}\int_0^{x^2} \sin(t^2)\,dt = \sin\big((x^2)^2\big)\cdot 2x - 0 = 2x\sin(x^4)`$ *(verified symbolically in **Calculus I, Lab 4**)*.

![The area under a curve from a to x, with a thin extra strip of width dx at its right-hand edge.](../../figures/c1-ftc.svg)

*Figure. Why the derivative of the area function is the integrand: nudging x by dx adds a sliver of area that is very nearly a rectangle, f(x) high and dx wide.*

### Example: Both limits variable

```math
\frac{d}{dx}\int_{2x}^{x^2} \cos(t^2)\,dt = \cos\big((x^2)^2\big)\cdot 2x - \cos\big((2x)^2\big)\cdot 2 = 2x\cos(x^4) - 2\cos(4x^2)
```

The upper limit contributes the integrand evaluated there, times the derivative of the limit. The lower limit contributes the same with a minus sign, since an integral changes sign when its limits are exchanged.
