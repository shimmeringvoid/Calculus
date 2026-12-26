# Chapter 6, Section 6.7: The Hyperbolic Functions & Their Inverses

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Definitions & Fundamental Identities

Every function $`F(x)`$ decomposes uniquely into the sum of an even function and an odd function:

```math
F_{\text{even}}(x) = \frac{F(x) + F(-x)}{2}, \qquad F_{\text{odd}}(x) = \frac{F(x) - F(-x)}{2}
```

The **hyperbolic cosine** ($`\cosh x`$, pronounced “cosh”) and **hyperbolic sine** ($`\sinh x`$, pronounced “sinch”) are simply the even and odd parts of $`e^x`$:

```math
\cosh x = \frac{e^x + e^{-x}}{2}, \qquad \sinh x = \frac{e^x - e^{-x}}{2}
```

They satisfy the fundamental **unit hyperbola identity** (compare with $`\cos^2 t + \sin^2 t = 1`$ on the unit circle):

```math
\cosh^2 t - \sinh^2 t = 1
```

The remaining four hyperbolic functions mirror their trigonometric counterparts:

```math
\tanh x = \frac{\sinh x}{\cosh x}, \quad \coth x = \frac{\cosh x}{\sinh x}, \quad \operatorname{sech} x = \frac{1}{\cosh x}, \quad \operatorname{csch} x = \frac{1}{\sinh x}
```

Dividing $`\cosh^2 t - \sinh^2 t = 1`$ by $`\cosh^2 t`$ and $`\sinh^2 t`$ yields:

```math
1 - \tanh^2 t = \operatorname{sech}^2 t \qquad \text{and} \qquad \coth^2 t - 1 = \operatorname{csch}^2 t
```

![The graphs of hyperbolic cosine and hyperbolic sine, with half of e to the x shown dashed.](../../figures/c2-hyperbolic.svg)

*Figure. cosh and sinh are the even and odd parts of eˣ. For large x both hug ½eˣ; cosh bottoms out at 1, the shape of a hanging chain.*

---

## 2. Derivatives of Hyperbolic Functions

| Function | Derivative |
|---|---|
| $`\sinh x`$ | $`\cosh x`$ |
| $`\cosh x`$ | $`\sinh x`$ *(no minus sign!)* |
| $`\tanh x`$ | $`\operatorname{sech}^2 x`$ |
| $`\coth x`$ | $`-\operatorname{csch}^2 x`$ |
| $`\operatorname{sech} x`$ | $`-\operatorname{sech} x \tanh x`$ |
| $`\operatorname{csch} x`$ | $`-\operatorname{csch} x \coth x`$ |

---

## 3. Inverse Hyperbolic Functions (Derivatives & Log Forms)

Using the inverse function derivative rule and solving the resulting quadratic equations in $`u = e^y`$ yields both the calculus formulas and exact logarithmic expressions:

| Inverse Function | Domain | Logarithmic Form | Derivative $`\frac{d}{dx}`$ | Corresponding Integral |
|---|---|---|---|---|
| $`\sinh^{-1} x`$ | $`(-\infty, \infty)`$ | $`\ln\!\left(x + \sqrt{x^2 + 1}\right)`$ | $`\dfrac{1}{\sqrt{x^2 + 1}}`$ | $`\displaystyle \int \frac{dx}{\sqrt{x^2 + 1}} = \sinh^{-1} x + C`$ |
| $`\tanh^{-1} x`$ | $`(-1, 1)`$ | $`\dfrac{1}{2}\ln\!\left(\dfrac{1+x}{1-x}\right)`$ | $`\dfrac{1}{1 - x^2}`$ | $`\displaystyle \int \frac{dx}{1 - x^2} = \tanh^{-1} x + C`$ |
| $`\operatorname{sech}^{-1} x`$ | $`(0, 1]`$ | $`\ln\!\left(\dfrac{1 + \sqrt{1 - x^2}}{x}\right)`$ | $`-\dfrac{1}{x\sqrt{1 - x^2}}`$ | $`\displaystyle \int \frac{dx}{x\sqrt{1 - x^2}} = -\operatorname{sech}^{-1} x + C`$ |

*(Generalized Chain Rule forms replace $`x`$ with $`u(x)`$ and multiply by $`u'(x)`$.)*

---

## 4. Selected Worked Examples (from Original Lecture Notes)

1. **$`y = \sinh^{-1}(2x^3)`$:** $`\dfrac{dy}{dx} = \dfrac{6x^2}{\sqrt{4x^6 + 1}}`$

2. **$`f(x) = \sinh^{-1}(x^2 + e^x)`$, find $`f'(0)`$:** $`f'(0) = \dfrac{0 + 1}{\sqrt{1^2 + 1}} = \dfrac{1}{\sqrt{2}}`$

3. **$`y = \tanh^{-1}(x^5)`$:** $`\dfrac{dy}{dx} = \dfrac{5x^4}{1 - x^{10}}`$ for $`x \in (-1, 1)`$

4. **$`y = \operatorname{sech}^{-1}\!\left(\sqrt{1 - x^2}\right)`$ for $`x \in (0, 1)`$:**

```math
\frac{dy}{dx} = -\frac{\frac{-x}{\sqrt{1 - x^2}}}{\sqrt{1 - x^2}\cdot x} = \frac{1}{1 - x^2}
```

5. **Integral Example — $`\displaystyle \int \frac{\cos x}{\sqrt{1 + \sin^2 x}}\,dx`$:** Let $`u = \sin x \implies \sinh^{-1}(\sin x) + C`$.

6. **Domain-Aware Integral — $`\displaystyle \int \frac{e^{-x}}{1 - e^{-2x}}\,dx`$:**
   With $`u = e^{-x}`$, $`du = -e^{-x}\,dx`$:

```math
\int \frac{e^{-x}}{1 - e^{-2x}}\,dx = \begin{cases} -\tanh^{-1}(e^{-x}) + C & \text{if } x \gt 0 \\ \text{undefined} & \text{if } x = 0 \\ -\tanh^{-1}(e^{x}) + C & \text{if } x \lt 0 \end{cases}
```

*(Note: The integrand is odd, so its antiderivative is naturally an even function!)*

7. **Definite Integral — $`\displaystyle \int_1^{\ln 2} \frac{e^{-x}}{(1 - e^{-x})\sqrt{1 - (1 - e^{-x})^2}}\,dx`$:**
   Let $`u = 1 - e^{-x}`$ (or $`u = e^{-x}`$ as in the original notes):

```math
\left[\operatorname{sech}^{-1} u\right]_{1/e}^{1/2} = \operatorname{sech}^{-1}\!\left(\frac{1}{2}\right) - \operatorname{sech}^{-1}\!\left(\frac{1}{e}\right)
```
