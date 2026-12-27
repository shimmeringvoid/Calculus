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

The formula looks more forbidding than the procedure. In practice: choose $`u`$; compute $`du = u'(x)\,dx`$; rewrite the *whole* integrand, including $`dx`$, in terms of $`u`$; integrate; and finally put $`u(x)`$ back. If any $`x`$ is left over after the rewriting, the substitution has failed and another $`u`$ must be tried. The notation $`du = u'(x)\,dx`$ is the differential of Section 4.1, and it is the reason for writing $`dx`$ in an integral at all.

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

Both answers can be checked by differentiating, and the check shows why the method works: the Chain Rule, applied to $`\tfrac{1}{12}(x^2 + 1)^6`$, produces the factor $`2x`$ that the substitution absorbed.

The constant multiple in the Rule of Thumb is no obstacle. In Example 1 the integrand contained $`x\,dx`$ and not $`2x\,dx`$, and the missing $`2`$ was supplied by writing $`x\,dx = \tfrac{1}{2}\,du`$. Only *constants* can be adjusted in this way. A missing factor of $`x`$ cannot be supplied: $`\int (x^2 + 1)^5\,dx`$ is not helped by $`u = x^2 + 1`$, and has to be multiplied out.

### Example: A substitution that needs a second step

Find $`\displaystyle \int x\sqrt{x - 1}\,dx`$.

Let $`u = x - 1`$, so $`du = dx`$. A factor $`x`$ is left over, but here it can be expressed in terms of $`u`$, since $`x = u + 1`$:

```math
\int x\sqrt{x - 1}\,dx = \int (u + 1)\,u^{1/2}\,du = \int \big(u^{3/2} + u^{1/2}\big)\,du = \frac{2}{5}u^{5/2} + \frac{2}{3}u^{3/2} + C
```

In terms of $`x`$, the answer is $`\tfrac{2}{5}(x - 1)^{5/2} + \tfrac{2}{3}(x - 1)^{3/2} + C`$.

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

Example 9 makes a point that often worries students: two correct methods may produce antiderivatives that look different. Method 1 corresponds to the antiderivative $`\tfrac{1}{2}\sec^2 x`$ and Method 2 to $`\tfrac{1}{2}\tan^2 x`$. These are not equal. But since $`\sec^2 x = \tan^2 x + 1`$ they differ by the constant $`\tfrac{1}{2}`$, and two antiderivatives of the same function are allowed to differ by a constant.

### Example: Changing the bounds, step by step

Evaluate $`\displaystyle \int_0^2 x\sqrt{x^2 + 5}\,dx`$.

Let $`u = x^2 + 5`$, so $`du = 2x\,dx`$ and $`x\,dx = \tfrac{1}{2}du`$. When $`x = 0`$, $`u = 5`$; when $`x = 2`$, $`u = 9`$. Then

```math
\int_0^2 x\sqrt{x^2 + 5}\,dx = \frac{1}{2}\int_5^9 u^{1/2}\,du = \frac{1}{2}\left[\frac{2}{3}u^{3/2}\right]_5^9 = \frac{1}{3}\big(27 - 5\sqrt{5}\big) \approx 5.27
```

Once the bounds have been changed, $`x`$ never appears again. The alternative is to find the antiderivative in terms of $`x`$ first and then use the original bounds. What must never be done is to mix the two, using $`x`$-bounds on a $`u`$-integral.

### Symmetry

Substitution proves the facts about even and odd functions that were promised in Section 1.1. For an interval centered at the origin,

```math
\int_{-a}^{a} f(x)\,dx = 2\int_0^a f(x)\,dx \ \text{ if } f \text{ is even}, \qquad \int_{-a}^{a} f(x)\,dx = 0 \ \text{ if } f \text{ is odd}
```

In the odd case the area below the axis on one side cancels the area above it on the other. So $`\displaystyle \int_{-\pi}^{\pi} x^3\cos x\,dx = 0`$ without any calculation.
