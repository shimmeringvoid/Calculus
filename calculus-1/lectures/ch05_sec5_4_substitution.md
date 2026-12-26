# Chapter 5, Section 5.4: The Method of Substitution ($`u`$-Substitution)

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

For every derivative rule there is a corresponding integral rule: **$`u`$-substitution** is the integral form of the **Chain Rule**:

```math
\int g\big(u(x)\big)\,u'(x)\,dx = \int g(u)\,du = G(u) + C = G\big(u(x)\big) + C
```

> **Rule of Thumb:** Look for an expression **inside parentheses** (or under a radical, or inside a trig function) whose derivative also appears as a factor in the integrand (up to a constant multiple).

---

## 1. Indefinite Integral Examples (from Original Notes)

1. **Example 1:** $`\displaystyle \int x(x^2 + 1)^5\,dx`$.  
   Let $`u = x^2 + 1 \implies du = 2x\,dx \implies \frac{1}{2}du = x\,dx`$:

```math
\begin{aligned}
\int x(x^2 + 1)^5\,dx &= \frac{1}{2}\int u^5\,du \\
&= \frac{1}{2}\cdot\frac{u^6}{6} + C \\
&= \frac{(x^2 + 1)^6}{12} + C
\end{aligned}
```

2. **Example 3:** $`\displaystyle \int x^6 \cos(x^7 - 3)\,dx`$.  
   Let $`u = x^7 - 3 \implies \frac{1}{7}du = x^6\,dx`$:

```math
\frac{1}{7}\int \cos u\,du = \frac{\sin(x^7 - 3)}{7} + C
```

---

## 2. Definite Integrals & Changing the Bounds

When substituting in a **definite integral**, convert the $`x`$-bounds directly into $`u`$-bounds so you never need to substitute back to $`x`$:

* **Example 6:** $`\displaystyle \int_0^{\pi/2} \sin^3 x\cos x\,dx`$.  
  Let $`u = \sin x,\ du = \cos x\,dx`$. Bounds: $`x = 0 \to u = 0`$, $`x = \pi/2 \to u = 1`$:

```math
\int_0^1 u^3\,du = \left[\frac{u^4}{4}\right]_0^1 = \frac{1}{4}
```

* **Example 9 (Multiple Valid Substitutions):** $`\displaystyle \int_0^{\pi/4} \sec^2 x\tan x\,dx`$.

  * *Method 1 ($`u = \sec x,\ du = \sec x\tan x\,dx`$):* Bounds $`1 \to \sqrt{2}`$, giving $`\int_1^{\sqrt{2}} u\,du = \frac{1}{2}(2 - 1) = \frac{1}{2}`$.

  * *Method 2 ($`u = \tan x,\ du = \sec^2 x\,dx`$):* Bounds $`0 \to 1`$, giving $`\int_0^1 u\,du = \frac{1}{2}`$.
