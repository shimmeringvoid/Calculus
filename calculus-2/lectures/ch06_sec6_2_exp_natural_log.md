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

---

## 2. Chain Rule Generalizations & Relative Rate of Change

```math
\frac{d}{dx} e^{f(x)} = e^{f(x)} \cdot f'(x) \qquad \text{and} \qquad \frac{d}{dx} \ln\big(f(x)\big) = \frac{f'(x)}{f(x)}
```

The quantity $`\frac{f'(x)}{f(x)}`$ is called the **relative rate of change** of $`f`$.

> **Intuition:** Imagine Bill Gates won \$1,000,000 in a lottery. His absolute rate of change $`f'`$ equals \$1,000,000—the same as mine if I won. For Bill, $`\frac{f'}{f} \approx \frac{1{,}000{,}000}{50{,}000{,}000{,}000} = \frac{1}{50{,}000}`$ barely registers; for me, $`\frac{f'}{f} \approx \frac{1{,}000{,}000}{5{,}000} = 200`$ is life-changing. The derivative of $`\ln f`$ captures that relative impact.

### Corresponding Integral Formulas

```math
\int e^x\,dx = e^x + C \qquad \text{and} \qquad \int \frac{1}{x}\,dx = \ln|x| + C
```

This fills the missing $`n = -1`$ gap in the integral power rule $`\int x^n\,dx = \frac{x^{n+1}}{n+1} + C`$.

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
