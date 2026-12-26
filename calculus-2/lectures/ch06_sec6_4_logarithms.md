# Chapter 6, Section 6.4: Logarithms & Logarithmic Differentiation

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Defining $`\ln x`$ as a Definite Integral

A rigorous foundation for logarithms and exponentials begins by defining the natural logarithm for $`x \gt 0`$ as the signed area under $`1/t`$ from $`1`$ to $`x`$:

```math
\ln x = \int_1^x \frac{1}{t}\,dt
```

Immediately: $`\ln 1 = 0`$, $`\ln x \lt 0`$ for $`0 \lt x \lt 1`$, and by the Fundamental Theorem of Calculus, $`\frac{d}{dx}\ln x = \frac{1}{x}`$.

### Proving the Logarithm Laws via Leibniz's Rule

Recall Leibniz's Rule: $`\frac{d}{dx}\int_{a(x)}^{b(x)} F(t)\,dt = F(b(x))b'(x) - F(a(x))a'(x)`$.

* **Power Rule ($`\ln(x^n) = n\ln x`$):**

```math
\begin{aligned}
\frac{d}{dx}\int_1^{x^n} \frac{1}{t}\,dt &= \frac{1}{x^n} \cdot n x^{n-1} \\
&= \frac{n}{x} \\
&= \frac{d}{dx}(n\ln x)
\end{aligned}
```

Thus $`\ln(x^n) = n\ln x + C`$. Evaluating at $`x = 1`$ gives $`0 = 0 + C \implies C = 0`$.

* **Product Rule ($`\ln(xy) = \ln x + \ln y`$):**
  Treating $`y \gt 0`$ as fixed and differentiating with respect to $`x`$:

```math
\begin{aligned}
\frac{d}{dx}\int_1^{xy} \frac{1}{t}\,dt &= \frac{1}{xy} \cdot y \\
&= \frac{1}{x} \\
&= \frac{d}{dx}(\ln x)
\end{aligned}
```

Thus $`\ln(xy) = \ln x + C`$. Setting $`x = 1`$ gives $`\ln y = 0 + C \implies C = \ln y`$.

* **Quotient Rule:** $`\ln(x/y) = \ln(x \cdot y^{-1}) = \ln x - \ln y`$.

![The curve y = 1 over t with the area between t = 1 and t = x shaded.](../../figures/c2-ln-area.svg)

*Figure. The natural logarithm as an area: ln x is the area under y = 1/t from 1 to x. Past 1 the area grows without bound, but more and more slowly.*

---

## 2. Integrals Yielding Logarithms

Whenever an integrand's numerator is (up to a constant multiple) the derivative of its denominator, substitute $`u = f(x)`$:

```math
\int \frac{f'(x)}{f(x)}\,dx = \ln|f(x)| + C
```

### Worked Examples

1. **Relative rate of change of $`\sin x`$:** $`\dfrac{d}{dx}\ln(\sin x) = \dfrac{\cos x}{\sin x} = \cot x`$.

2. **Integral of $`\tan x`$:**

```math
\int \tan x\,dx = \int \frac{\sin x}{\cos x}\,dx = -\ln|\cos x| + C = \ln|\sec x| + C
```

Similarly, $`\int \cot x\,dx = \ln|\sin x| + C`$.

3. **$`\displaystyle \int \frac{x^2}{x^3 + 1}\,dx`$:** Let $`u = x^3 + 1`$, $`\frac{1}{3}du = x^2\,dx \implies \frac{1}{3}\ln|x^3 + 1| + C`$.

4. **$`\displaystyle \int_{\pi/12}^{\pi/6} \cot(2x)\,dx`$:** Let $`u = \sin(2x)`$ (bounds $`u = 1/2`$ to $`\sqrt{3}/2`$):

```math
\frac{1}{2}\int_{1/2}^{\sqrt{3}/2} \frac{du}{u} = \frac{1}{2}\ln\!\left(\sqrt{3}\right) = \frac{\ln 3}{4}
```

5. **$`\displaystyle \int_0^1 \frac{7x^6 + 5x^4 + 3x^2 + 2}{x^7 + x^5 + x^3 + 2x + 1}\,dx`$:** With $`u`$ equal to the denominator ($`u = 1`$ to $`6`$):

```math
\int_1^6 \frac{du}{u} = \ln 6
```

---

## 3. Logarithmic Differentiation

Since $`\frac{d}{dx}\ln f(x) = \frac{f'(x)}{f(x)}`$, we can compute complicated derivatives via:

```math
f'(x) = f(x) \cdot \frac{d}{dx}\ln\big(f(x)\big)
```

### Example 6

If $`f(x) = \dfrac{(x^5 + 1)\sqrt[5]{(x^2 + 1)^3}}{\sqrt{x^4 + 1}}`$, find $`f'(1)`$.

Take the natural log first to turn products, quotients, and roots into sums:

```math
\ln f(x) = \ln(x^5 + 1) + \frac{3}{5}\ln(x^2 + 1) - \frac{1}{2}\ln(x^4 + 1)
```

Differentiate term-by-term:

```math
\frac{f'(x)}{f(x)} = \frac{5x^4}{x^5 + 1} + \frac{3}{5}\cdot\frac{2x}{x^2 + 1} - \frac{1}{2}\cdot\frac{4x^3}{x^4 + 1}
```

At $`x = 1`$: $`\frac{f'(1)}{f(1)} = \frac{5}{2} + \frac{3}{5} - 1 = \frac{21}{10}`$, and $`f(1) = \frac{2 \cdot 2^{3/5}}{\sqrt{2}} = \sqrt{2}\,2^{3/5}`$. Therefore:

```math
f'(1) = \frac{21}{10}\sqrt{2}\,\sqrt[5]{8}
```

*(If you think THAT was bad, try taking that derivative directly!)*
