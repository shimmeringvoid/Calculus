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

Why start over with a new definition? The development in Sections 6.1 and 6.2 took several things on trust: that $`a^x`$ has a meaning when $`x`$ is irrational, and that the limit defining $`e`$ exists. Defining the logarithm as an area assumes nothing of the kind. The function $`\dfrac{1}{t}`$ is continuous for $`t \gt 0`$, so the integral exists, and everything else can be *proved* from it. In this approach $`e`$ is defined as the number for which the area is exactly one, $`\ln e = 1`$, and the exponential function $`e^x`$ is defined as the inverse of $`\ln x`$.

The definition can even be used to compute. The area under $`\dfrac{1}{t}`$ from $`1`$ to $`2`$ lies between that of a rectangle of height $`\tfrac{1}{2}`$ and that of a rectangle of height $`1`$, so $`\tfrac{1}{2} \lt \ln 2 \lt 1`$. Simpson's Rule with only four subintervals already gives $`\ln 2 \approx 0.69325`$, against the true value $`0.69315`$.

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

Both proofs follow the pattern of Section 4.4: show that two functions have the same derivative, conclude that they differ by a constant, and find the constant by evaluating at one point.

The laws show how the logarithm grows. Since $`\ln(2^n) = n\ln 2`$, the logarithm passes every bound, but with extraordinary slowness: to reach $`\ln x = 100`$ takes $`x = e^{100} \approx 2.7 \times 10^{43}`$. Likewise $`\ln\!\left(2^{-n}\right) = -n\ln 2`$, so $`\ln x \to -\infty`$ as $`x \to 0^+`$. The range of $`\ln`$ is therefore the whole real line, and that is what makes its inverse, $`e^x`$, defined for every real number.

---

## 2. Integrals Yielding Logarithms

Whenever an integrand's numerator is (up to a constant multiple) the derivative of its denominator, substitute $`u = f(x)`$:

```math
\int \frac{f'(x)}{f(x)}\,dx = \ln|f(x)| + C
```

The pattern to look for is a fraction whose top is the derivative of its bottom. If the numerator is off by a constant factor, the factor can be supplied, as in Examples 3 and 4 below. The absolute value may be dropped when $`f(x)`$ is known to be positive.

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

Example 5 looks formidable, and it is done in one line. No amount of algebra on the integrand would help. What matters is recognizing the numerator as the derivative of the denominator.

A definite integral of the tangent shows the formula of Example 2 in use:

```math
\int_0^{\pi/4} \tan x\,dx = \Big[\ln|\sec x|\Big]_0^{\pi/4} = \ln\sqrt{2} - \ln 1 = \frac{1}{2}\ln 2 \approx 0.347
```

Two more of the same kind, in which the denominators are positive and no absolute value is needed:

```math
\begin{aligned}
\int \frac{2x + 3}{x^2 + 3x + 5}\,dx &= \ln\big(x^2 + 3x + 5\big) + C \\
\int \frac{e^x}{e^x + 1}\,dx &= \ln\big(e^x + 1\big) + C
\end{aligned}
```

A warning. The formula $`\int \dfrac{dx}{x} = \ln|x| + C`$ holds on an interval that does not contain $`0`$. It is tempting to write $`\int_{-1}^{1} \dfrac{dx}{x} = \ln|1| - \ln|-1| = 0`$, but the integrand is unbounded at $`x = 0`$ and the Fundamental Theorem does not apply. Integrals of this kind are called *improper*, and are taken up in Section 7.5.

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

### Example: A variable base and a variable exponent

Find the derivative of $`y = x^x`$ for $`x \gt 0`$.

Neither the Power Rule (constant exponent) nor the rule for exponentials (constant base) applies. Taking logarithms, $`\ln y = x\ln x`$, so

```math
\frac{y'}{y} = \ln x + x\cdot\frac{1}{x} = \ln x + 1 \implies y' = x^x\,(\ln x + 1)
```

The derivative is zero where $`\ln x = -1`$, at $`x = \dfrac{1}{e}`$. So $`x^x`$ decreases on $`\left(0, \tfrac{1}{e}\right)`$, increases afterwards, and has the minimum value $`\left(\tfrac{1}{e}\right)^{1/e} \approx 0.692`$.

The three rules side by side:

```math
\frac{d}{dx}x^n = n\,x^{n-1}, \qquad \frac{d}{dx}a^x = a^x\ln a, \qquad \frac{d}{dx}x^x = x^x(1 + \ln x)
```

### Example: Several factors at once

Find $`y'(2)`$ if $`y = \dfrac{x^3 (x - 1)^2}{(x + 2)^4}`$.

Taking logarithms and differentiating,

```math
\ln y = 3\ln x + 2\ln(x - 1) - 4\ln(x + 2) \implies \frac{y'}{y} = \frac{3}{x} + \frac{2}{x - 1} - \frac{4}{x + 2}
```

At $`x = 2`$ this is $`\tfrac{3}{2} + 2 - 1 = \tfrac{5}{2}`$, and $`y(2) = \dfrac{8 \cdot 1}{256} = \dfrac{1}{32}`$, so

```math
y'(2) = \frac{5}{2}\cdot\frac{1}{32} = \frac{5}{64}
```

The method computes the *relative* rate of change first, and that is often the more meaningful number: at $`x = 2`$ the function is increasing at 250% of its own value per unit of $`x`$.
