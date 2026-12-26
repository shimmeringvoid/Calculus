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

---

## 2. FTC Part 1 & the Leibniz Integral Rule

Define the accumulation function $`F(x) = \displaystyle \int_a^x f(t)\,dt`$. Then $`F(a) = 0`$ and:

```math
\frac{d}{dx}\int_a^x f(t)\,dt = f(x)
```

*(In Calculus II, this directly defines the natural logarithm as $`\ln x = \int_1^x \frac{1}{t}\,dt`$.)*

### The Leibniz Integral Rule (FTC + Chain Rule)

When both limits of integration are differentiable functions of $`x`$, applying FTC Part 2 and the Chain Rule gives:

```math
\frac{d}{dx}\int_{g(x)}^{h(x)} f(t)\,dt = f\big(h(x)\big)\,h'(x) - f\big(g(x)\big)\,g'(x)
```

* **Example:** $`\displaystyle \frac{d}{dx}\int_0^{x^2} \sin(t^2)\,dt = \sin\big((x^2)^2\big)\cdot 2x - 0 = 2x\sin(x^4)`$ *(verified symbolically in **Calculus I, Lab 4**)*.

![The area under a curve from a to x, with a thin extra strip of width dx at its right-hand edge.](../../figures/c1-ftc.svg)

*Figure. Why the derivative of the area function is the integrand: nudging x by dx adds a sliver of area that is very nearly a rectangle, f(x) high and dx wide.*
