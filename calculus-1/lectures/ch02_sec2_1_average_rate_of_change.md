# Chapter 2, Section 2.1: Average Rate of Change

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Definition & Geometric Meaning

For a function $`f`$ defined on $`[a, b]`$, the **average rate of change** of $`f`$ over $`[a, b]`$ is:

```math
\text{Average Rate of Change} = \frac{f(b) - f(a)}{b - a}
```

Geometrically, this is the exact **slope of the secant line** connecting the points $`\big(a, f(a)\big)`$ and $`\big(b, f(b)\big)`$ on the graph of $`f`$.

### Example 1

What is the average rate of change of $`f(x) = x^2`$ over $`[1, 3]`$?

```math
\frac{f(3) - f(1)}{3 - 1} = \frac{3^2 - 1^2}{2} = \frac{8}{2} = 4
```

---

## 2. The Difference Quotient Form

Now let $`x = a`$ and $`b = x + h`$, where $`h = b - a`$ is a small horizontal step to the right of $`x`$. The slope of the secant line becomes the **difference quotient**:

```math
\frac{f(x + h) - f(x)}{h}
```

In Section 2.2, we take the limit of this expression as $`h \to 0`$—and **differential calculus is born!**

---

## 3. Average Rate of Change of Linear Functions

For any straight non-vertical line $`f(x) = mx + b`$:

```math
\begin{aligned}
\frac{f(x + h) - f(x)}{h} &= \frac{\big[m(x + h) + b\big] - (mx + b)}{h} \\
&= \frac{mh}{h} \\
&= m
\end{aligned}
```

Both $`x`$ and $`h`$ cancel completely: for a linear function, **every** average rate of change equals the slope $`m`$.
