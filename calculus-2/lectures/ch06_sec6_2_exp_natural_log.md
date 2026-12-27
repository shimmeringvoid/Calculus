# Chapter 6, Section 6.2: The Exponential $`e^x`$ and the Natural Logarithm $`\ln x`$

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Solving for the Constant $`C`$

In Section 6.1 we found that for $`g(x) = \log_a x`$, $`g'(x) = \frac{1}{Cx}`$, so $`g'(1) = \frac{1}{C}`$. Computing $`g'(1)`$ directly from the limit definition and substituting $`n = \frac{1}{h}`$ (so $`n \to \infty`$ as $`h \to 0^+`$):

```math
\begin{aligned}
g'(1) &= \lim_{h \to 0} \frac{\log_a(1 + h) - \log_a 1}{h} \\
&= \lim_{h \to 0} \log_a\!\left[(1 + h)^{1/h}\right] \\
&= \log_a\!\left[\lim_{n \to \infty} \left(1 + \frac{1}{n}\right)^n\right] \\
&= \log_a e
\end{aligned}
```

Therefore:

```math
\frac{1}{C} = \log_a e \implies C = \frac{1}{\log_a e} = \frac{1}{\frac{\ln e}{\ln a}} = \ln a
```

This resolves the mysterious constant $`C = \lim_{h \to 0}\frac{a^h - 1}{h} = \ln a`$ and gives the general differentiation formulas:

```math
\frac{d}{dx} a^x = a^x \ln a \qquad \text{and} \qquad \frac{d}{dx} \log_a x = \frac{1}{x \ln a}
```

In base $`e`$ (where $`\ln e = 1`$), calculus becomes remarkably clean:

```math
\frac{d}{dx} e^x = e^x \qquad \text{and} \qquad \frac{d}{dx} \ln x = \frac{1}{x}
```

*(Perhaps “$`e`$” really stands for “easy”!)*

So $`y = e^x`$ is its own derivative: at every point of its graph, the slope equals the height. Where the graph is at height $`1`$ (at $`x = 0`$) its slope is $`1`$, and where it has climbed to height $`10`$ its slope is $`10`$. Apart from its constant multiples, no other function has this property (Section 6.3 shows why).

The formulas also settle a piece of unfinished business. For any real exponent $`r`$ and $`x \gt 0`$, write $`x^r = e^{r\ln x}`$. Then

```math
\frac{d}{dx}x^r = e^{r\ln x}\cdot\frac{r}{x} = x^r\cdot\frac{r}{x} = r\,x^{r-1}
```

so the Power Rule holds for every real exponent, not only for the rational ones.

---

## 2. Chain Rule Generalizations & Relative Rate of Change

```math
\frac{d}{dx} e^{f(x)} = e^{f(x)} \cdot f'(x) \qquad \text{and} \qquad \frac{d}{dx} \ln\big(f(x)\big) = \frac{f'(x)}{f(x)}
```

The quantity $`\frac{f'(x)}{f(x)}`$ is called the **relative rate of change** of $`f`$.

> **Intuition:** Imagine Bill Gates won \$1,000,000 in a lottery. His absolute rate of change $`f'`$ equals \$1,000,000—the same as mine if I won. For Bill, $`\frac{f'}{f} \approx \frac{1{,}000{,}000}{50{,}000{,}000{,}000} = \frac{1}{50{,}000}`$ barely registers; for me, $`\frac{f'}{f} \approx \frac{1{,}000{,}000}{5{,}000} = 200`$ is life-changing. The derivative of $`\ln f`$ captures that relative impact.

Relative rates are usually quoted as percentages: a population growing at 2% per year has $`\dfrac{P'}{P} = 0.02`$. For the exponential function $`f(t) = Ae^{rt}`$ the relative rate is $`\dfrac{f'(t)}{f(t)} = r`$, the same at every moment. Exponential functions are exactly the functions with a constant relative rate of change, which is why they model growth and decay (Section 6.3).

### Corresponding Integral Formulas

```math
\int e^x\,dx = e^x + C \qquad \text{and} \qquad \int \frac{1}{x}\,dx = \ln|x| + C
```

This fills the missing $`n = -1`$ gap in the integral power rule $`\int x^n\,dx = \frac{x^{n+1}}{n+1} + C`$.

The absolute value in $`\ln|x|`$ extends the formula to negative $`x`$. For $`x \lt 0`$ we have $`|x| = -x`$, and the Chain Rule gives

```math
\frac{d}{dx}\ln(-x) = \frac{-1}{-x} = \frac{1}{x}
```

So $`\ln|x|`$ is an antiderivative of $`\dfrac{1}{x}`$ on each of the intervals $`(-\infty, 0)`$ and $`(0, \infty)`$. For example,

```math
\int_{-2}^{-1} \frac{dx}{x} = \ln|-1| - \ln|-2| = -\ln 2
```

which is negative, as it must be, since $`\dfrac{1}{x}`$ is negative on that interval. The formula may *not* be used across $`x = 0`$, where $`\dfrac{1}{x}`$ is undefined.

---

## 3. Worked Differentiation & Integration Examples

1. $`\dfrac{d}{dx} e^{4x} = 4e^{4x}`$

2. $`\dfrac{d}{dx} e^{\sin x} = e^{\sin x}\cos x`$

3. $`\dfrac{d}{dx} \ln(\cos x) = \dfrac{-\sin x}{\cos x} = -\tan x`$

4. $`\dfrac{d}{dx} 7^{3x} = \dfrac{d}{dx} e^{3x\ln 7} = (3\ln 7)\,7^{3x}`$

5. $`\dfrac{d}{dx} \log_2(x^5) = \dfrac{1}{\ln 2} \cdot \dfrac{5x^4}{x^5} = \dfrac{5}{x\ln 2}`$

6. **$`\displaystyle \int x e^{x^2}\,dx`$:** Let $`u = x^2`$, $`du = 2x\,dx \implies \frac{1}{2}e^{x^2} + C`$.

7. **$`\displaystyle \int_0^{\pi/6} e^{\cos(3x)}\sin(3x)\,dx`$:** Let $`u = \cos(3x)`$, $`-\frac{1}{3}du = \sin(3x)\,dx`$ (bounds $`u=1`$ to $`0`$):

```math
-\frac{1}{3}\int_1^0 e^u\,du = \frac{e - 1}{3}
```

8. **$`\displaystyle \int 10^x\,dx`$:** Write $`10^x = e^{x\ln 10} \implies \dfrac{10^x}{\ln 10} + C`$.

9. **Initial Value Problem:** Suppose $`f'(x) = \csc^2(x)\cdot 3^{\cot x}`$ and $`f(\pi/2) = 0`$. Find $`f(\pi/4)`$.
   Let $`u = \cot x`$, $`du = -\csc^2 x\,dx`$:

```math
f(x) = -\int 3^u\,du = -\frac{3^{\cot x}}{\ln 3} + C
```

Using $`f(\pi/2) = -\frac{3^0}{\ln 3} + C = 0 \implies C = \frac{1}{\ln 3}`$, so:

```math
\begin{aligned}
& f(x) = \frac{1 - 3^{\cot x}}{\ln 3} \\
&\implies f\!\left(\frac{\pi}{4}\right) = \frac{1 - 3^1}{\ln 3} = -\frac{2}{\ln 3}
\end{aligned}
```

In Example 4 the base $`7`$ was rewritten as a power of $`e`$ before differentiating. That is the standard move for any base: $`a^{u} = e^{u\ln a}`$, and $`\ln a`$ is only a constant. Examples 8 and 9 use the same idea in reverse, which is why a factor $`\dfrac{1}{\ln a}`$ appears whenever an exponential with base $`a`$ is integrated.

### Example: A product, and its maximum

Let $`f(x) = x^2 e^{-x}`$. By the Product Rule,

```math
f'(x) = 2x\,e^{-x} - x^2 e^{-x} = x(2 - x)\,e^{-x}
```

Since $`e^{-x}`$ is never zero, the critical points are $`x = 0`$ and $`x = 2`$. The derivative is positive between them and negative for $`x \gt 2`$, so for $`x \ge 0`$ the function rises from $`f(0) = 0`$ to its maximum $`f(2) = 4e^{-2} \approx 0.54`$ and then falls back toward $`0`$. This is the exponential beating the polynomial again: $`e^{-x}`$ shrinks faster than $`x^2`$ grows.

### Example: The tangent line at $`x = 0`$

Since $`e^0 = 1`$ and the slope there is also $`1`$, the tangent line to $`y = e^x`$ at $`x = 0`$ is $`y = 1 + x`$. For small $`x`$, therefore,

```math
e^x \approx 1 + x
```

For instance $`e^{0.1} \approx 1.1`$, against the true value $`1.10517\ldots`$ The tangent line lies below the curve, so the estimate is always a little low. A rate $`r`$ compounded continuously for one year multiplies a balance by $`e^r`$, which is slightly more than $`1 + r`$: at 5% the factor is $`1.05127`$.

### Example: Definite integrals

```math
\int_0^2 e^{-x/2}\,dx = \Big[-2e^{-x/2}\Big]_0^2 = 2 - \frac{2}{e} \approx 1.264
```

```math
\int_1^e \frac{dx}{x} = \ln e - \ln 1 = 1
```

The second result is worth remembering as a picture: $`e`$ is the number for which the area under $`y = \dfrac{1}{x}`$ from $`1`$ to $`e`$ is exactly $`1`$ (Section 6.4).
