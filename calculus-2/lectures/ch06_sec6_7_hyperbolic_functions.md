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

The identity follows directly from the definitions:

```math
\begin{aligned}
\cosh^2 t - \sinh^2 t &= \frac{\big(e^t + e^{-t}\big)^2 - \big(e^t - e^{-t}\big)^2}{4} \\
&= \frac{\big(e^{2t} + 2 + e^{-2t}\big) - \big(e^{2t} - 2 + e^{-2t}\big)}{4} = 1
\end{aligned}
```

It also explains the name. The point $`(\cos t, \sin t)`$ lies on the unit circle $`x^2 + y^2 = 1`$, which is why the trigonometric functions are called *circular* functions. The point $`(\cosh t, \sinh t)`$ lies on the curve $`x^2 - y^2 = 1`$, a hyperbola, and as $`t`$ runs through all real numbers the point traces out its right-hand branch.

A few values and properties are worth knowing at once. $`\cosh 0 = 1`$ and $`\sinh 0 = 0`$. Because $`\cosh`$ is even and $`\sinh`$ is odd, $`\cosh(-x) = \cosh x`$ and $`\sinh(-x) = -\sinh x`$. And $`\cosh x \ge 1`$ for every $`x`$, while $`\sinh x`$ takes every real value exactly once.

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

For large positive $`x`$ the term $`e^{-x}`$ is negligible, so both $`\cosh x`$ and $`\sinh x`$ are very nearly $`\tfrac{1}{2}e^x`$, and their ratio $`\tanh x`$ is very nearly $`1`$. In fact $`\tanh x`$ increases from $`-1`$ to $`1`$ as $`x`$ runs over the real line, without reaching either value: $`\tanh 2 \approx 0.964`$ and $`\tanh 5 \approx 0.9999`$.

The hyperbolic cosine is the shape of a hanging chain or cable, the **catenary** $`y = a\cosh\dfrac{x}{a}`$. The same functions describe the speed of a body falling against air resistance, and they simplify many integrals (Section 7.3).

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

All six follow from the definitions. For the first two,

```math
\frac{d}{dx}\sinh x = \frac{e^x - (-e^{-x})}{2} = \cosh x, \qquad \frac{d}{dx}\cosh x = \frac{e^x + (-e^{-x})}{2} = \sinh x
```

The derivative of $`e^{-x}`$ is $`-e^{-x}`$, and that single change of sign is what turns each function into the other. There is no minus sign to remember, unlike $`\dfrac{d}{dx}\cos x = -\sin x`$. Differentiating twice returns each function to itself, so both $`\cosh x`$ and $`\sinh x`$ satisfy $`y'' = y`$, where $`\cos x`$ and $`\sin x`$ satisfy $`y'' = -y`$.

The hyperbolic tangent is handled by the Quotient Rule and the fundamental identity:

```math
\frac{d}{dx}\tanh x = \frac{\cosh x\cdot\cosh x - \sinh x\cdot\sinh x}{\cosh^2 x} = \frac{1}{\cosh^2 x} = \operatorname{sech}^2 x
```

The corresponding integrals are read off the table: $`\int \sinh x\,dx = \cosh x + C`$, $`\int \cosh x\,dx = \sinh x + C`$ and $`\int \operatorname{sech}^2 x\,dx = \tanh x + C`$.

---

## 3. Inverse Hyperbolic Functions (Derivatives & Log Forms)

Using the inverse function derivative rule and solving the resulting quadratic equations in $`u = e^y`$ yields both the calculus formulas and exact logarithmic expressions:

| Inverse Function | Domain | Logarithmic Form | Derivative $`\frac{d}{dx}`$ | Corresponding Integral |
|---|---|---|---|---|
| $`\sinh^{-1} x`$ | $`(-\infty, \infty)`$ | $`\ln\!\left(x + \sqrt{x^2 + 1}\right)`$ | $`\dfrac{1}{\sqrt{x^2 + 1}}`$ | $`\displaystyle \int \frac{dx}{\sqrt{x^2 + 1}} = \sinh^{-1} x + C`$ |
| $`\tanh^{-1} x`$ | $`(-1, 1)`$ | $`\dfrac{1}{2}\ln\!\left(\dfrac{1+x}{1-x}\right)`$ | $`\dfrac{1}{1 - x^2}`$ | $`\displaystyle \int \frac{dx}{1 - x^2} = \tanh^{-1} x + C`$ |
| $`\operatorname{sech}^{-1} x`$ | $`(0, 1]`$ | $`\ln\!\left(\dfrac{1 + \sqrt{1 - x^2}}{x}\right)`$ | $`-\dfrac{1}{x\sqrt{1 - x^2}}`$ | $`\displaystyle \int \frac{dx}{x\sqrt{1 - x^2}} = -\operatorname{sech}^{-1} x + C`$ |

*(Generalized Chain Rule forms replace $`x`$ with $`u(x)`$ and multiply by $`u'(x)`$.)*

Here is how the first row of the table is obtained. Let $`y = \sinh^{-1} x`$, so that $`x = \sinh y = \dfrac{e^y - e^{-y}}{2}`$. Multiplying by $`2e^y`$ gives a quadratic equation in $`e^y`$:

```math
e^{2y} - 2x\,e^y - 1 = 0 \implies e^y = x \pm \sqrt{x^2 + 1}
```

Since $`e^y`$ is positive and $`\sqrt{x^2 + 1} \gt |x|`$, only the plus sign is possible, and taking logarithms gives $`y = \ln\!\left(x + \sqrt{x^2 + 1}\right)`$. For the derivative, the inverse function rule of Section 4.3 gives

```math
\frac{d}{dx}\sinh^{-1} x = \frac{1}{\cosh y} = \frac{1}{\sqrt{1 + \sinh^2 y}} = \frac{1}{\sqrt{x^2 + 1}}
```

where the positive root is taken because $`\cosh y`$ is positive. Differentiating the logarithmic form directly gives the same answer, a useful check.

It should be no surprise that the inverses are logarithms: the hyperbolic functions are built from $`e^x`$, so undoing them must involve $`\ln`$. One more inverse is often needed, the inverse of $`\cosh`$ restricted to $`x \ge 0`$. It is defined for $`x \ge 1`$:

```math
\cosh^{-1} x = \ln\!\left(x + \sqrt{x^2 - 1}\right), \qquad \frac{d}{dx}\cosh^{-1} x = \frac{1}{\sqrt{x^2 - 1}}
```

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
   Let $`u = 1 - e^{-x}`$, so that $`du = e^{-x}\,dx`$. When $`x = 1`$, $`u = 1 - \frac{1}{e}`$, and when $`x = \ln 2`$, $`u = \frac{1}{2}`$:

```math
\int_{1 - 1/e}^{1/2} \frac{du}{u\sqrt{1 - u^2}} = \Big[-\operatorname{sech}^{-1} u\Big]_{1 - 1/e}^{1/2} = \operatorname{sech}^{-1}\!\left(1 - \frac{1}{e}\right) - \operatorname{sech}^{-1}\!\left(\frac{1}{2}\right) \approx -0.285
```

*(The value is negative because the upper limit $`\ln 2 \approx 0.693`$ is smaller than the lower limit $`1`$, while the integrand is positive.)*

Example 4 hides an identity, like Example 5 of Section 4.4. Its answer, $`\dfrac{1}{1 - x^2}`$, is the derivative of $`\tanh^{-1} x`$, so $`\operatorname{sech}^{-1}\!\left(\sqrt{1 - x^2}\right)`$ and $`\tanh^{-1} x`$ differ by a constant on $`(0, 1)`$. Both tend to $`0`$ as $`x \to 0^+`$, so the constant is zero and the two functions are equal there.

### Example: Exact values

The logarithmic forms give exact values of the inverse functions:

```math
\begin{aligned}
\sinh^{-1} 1 &= \ln\!\big(1 + \sqrt{2}\big) \approx 0.881 \\
\tanh^{-1}\tfrac{1}{2} &= \tfrac{1}{2}\ln 3 \approx 0.549 \\
\operatorname{sech}^{-1}\tfrac{1}{2} &= \ln\!\big(2 + \sqrt{3}\big) \approx 1.317
\end{aligned}
```

### Example: Two integrals

With $`u = \dfrac{x}{2}`$:

```math
\int \frac{dx}{\sqrt{x^2 + 4}} = \sinh^{-1}\frac{x}{2} + C = \ln\!\left(x + \sqrt{x^2 + 4}\right) + C
```

(The two forms differ by the constant $`\ln 2`$, which is absorbed into $`C`$.) And directly from the table:

```math
\int_0^{1/2} \frac{dx}{1 - x^2} = \tanh^{-1}\frac{1}{2} - \tanh^{-1} 0 = \frac{1}{2}\ln 3
```

### Example: A hanging cable

A cable hangs between two towers in the shape $`y = 10\cosh\dfrac{x}{10}`$ for $`-10 \le x \le 10`$, with lengths in meters. How far does it sag, and how steep is it at the towers?

The lowest point is in the middle, where $`y(0) = 10`$. At the towers $`y(\pm 10) = 10\cosh 1 \approx 15.43`$, so the cable sags by about $`5.43`$ meters. Its slope is

```math
y' = \sinh\frac{x}{10}, \qquad y'(10) = \sinh 1 \approx 1.175
```

so at each tower the cable makes an angle of $`\tan^{-1}(1.175) \approx 49.6^\circ`$ with the horizontal. The length of such a cable is found in Section 8.2.
