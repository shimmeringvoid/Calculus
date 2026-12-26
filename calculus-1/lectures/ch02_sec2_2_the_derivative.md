# Chapter 2, Section 2.2: Instantaneous Rate of Change — The Derivative

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Limit Definition of the Derivative

Taking the limit of the average rate of change (secant slope) as $`h \to 0`$ produces a new function derived from $`f`$, called the **derivative of $`f`$**, denoted $`f'(x)`$ or $`\frac{dy}{dx}`$:

```math
f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h} = \lim_{\Delta x \to 0} \frac{\Delta y}{\Delta x}
```

* **Physically:** $`f'(x)`$ is the **instantaneous rate of change** of $`f`$ at $`x`$.

* **Geometrically:** As $`h \to 0`$, the secant line pivots into the **tangent line** to the graph of $`f`$ at $`x`$, so $`f'(x)`$ is the slope of the tangent line.

![The parabola y = x squared with three secant lines through P = (1, 1) approaching the tangent line there.](../../figures/c1-secant-tangent.svg)

*Figure. Slide Q down the curve toward P: the secant lines swing into the tangent line, and their slopes approach the derivative.*

---

## 2. "Stone-Age Calculus" Worked Examples (From the Limit Definition)

1. **$`g(x) = 5x - 2`$:**

```math
\begin{aligned}
g'(x) &= \lim_{h \to 0} \frac{\big[5(x + h) - 2\big] - (5x - 2)}{h} \\
&= \lim_{h \to 0} \frac{5h}{h} \\
&= 5
\end{aligned}
```

2. **$`F(x) = 3x^2 - 2`$:**

```math
\begin{aligned}
F'(x) &= \lim_{h \to 0} \frac{\big[3(x + h)^2 - 2\big] - (3x^2 - 2)}{h} \\
&= \lim_{h \to 0} \frac{6xh + 3h^2}{h} \\
&= \lim_{h \to 0} (6x + 3h) \\
&= 6x
\end{aligned}
```

3. **$`f(x) = \sqrt{x}`$** *(rationalize the numerator)*:

```math
\begin{aligned}
f'(x) &= \lim_{h \to 0} \frac{\sqrt{x + h} - \sqrt{x}}{h} \cdot \frac{\sqrt{x + h} + \sqrt{x}}{\sqrt{x + h} + \sqrt{x}} \\
&= \lim_{h \to 0} \frac{h}{h\left(\sqrt{x + h} + \sqrt{x}\right)} \\
&= \frac{1}{2\sqrt{x}}
\end{aligned}
```

4. **$`f(x) = \dfrac{1}{x}`$** *(find a common denominator)*:

```math
\begin{aligned}
f'(x) &= \lim_{h \to 0} \frac{\frac{1}{x + h} - \frac{1}{x}}{h} \\
&= \lim_{h \to 0} \frac{-h}{hx(x + h)} \\
&= -\frac{1}{x^2}
\end{aligned}
```

*(Soon we will leave these "crude stone implements" behind and forge fast derivative rules—though every rule comes directly from this limit!)*

---

## 3. Where the Derivative Fails to Exist

A function **must be continuous** at any point where it is differentiable (differentiability implies continuity). However, a continuous function can still fail to be differentiable in two classic ways:

1. **Corner / Sharp Turn (Left and Right Slopes Disagree):**
   Consider $`f(x) = |2x|`$. On the left ($`x \lt 0`$), the graph is the line $`y = -2x`$ (slope $`-2`$); on the right ($`x \gt 0`$), it is $`y = 2x`$ (slope $`+2`$). At $`x = 0`$:

```math
\lim_{h \to 0^-} \frac{|2h| - 0}{h} = -2 \neq 2 = \lim_{h \to 0^+} \frac{|2h| - 0}{h}
```

So $`f'(0)`$ does not exist.

2. **Vertical Tangent Line (Infinite Limit):**
   Consider $`g(x) = x^{1/3}`$ at $`x = 0`$:

```math
\lim_{h \to 0} \frac{h^{1/3} - 0}{h} = \lim_{h \to 0} \frac{1}{h^{2/3}} = \infty
```

Since $`\infty`$ is not a real number, $`g'(0)`$ is undefined—the tangent line at $`(0, 0)`$ is the vertical $`y`$-axis.

![The graphs of y = absolute value of 2x, with a corner at the origin, and y = cube root of x, with a vertical tangent there.](../../figures/c1-no-derivative.svg)

*Figure. Two ways to be continuous and still have no derivative at 0: a corner (the one-sided slopes disagree) and a vertical tangent (the slope is infinite).*
