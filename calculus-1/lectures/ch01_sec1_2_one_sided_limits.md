# Chapter 1, Section 1.2: One-Sided Limits

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

The easiest way to approach limits is geometrically, via the simpler concept of **one-sided limits**. Before worrying about formal definitions, build visual intuition using piecewise-defined functions (most standard algebraic functions are too tame to show what can go wrong at a point).

Consider the piecewise-defined function:

```math
f(x) = \begin{cases} x^2 & \text{if } x \lt 1 \\ 3 - x & \text{if } x \ge 1 \end{cases}
```

---

## 1. The Bug-on-the-$`x`$-Axis Intuition

### Example 1: Right and Left Limits at $`x = 0`$

Find $`\displaystyle \lim_{x \to 0^+} f(x)`$ and $`\displaystyle \lim_{x \to 0^-} f(x)`$.

* **Right-hand limit ($`\lim_{x \to 0^+} f(x)`$):** Read as *"the limit as $`x`$ approaches $`0`$ from the right of $`f(x)`$."* Imagine a bug crawling along the $`x`$-axis toward $`0`$ from the positive side, with the graph of $`f`$ above its head. As the bug approaches $`0`$, the parabola $`y = x^2`$ comes down right onto the bug's head (height $`0`$):

```math
\lim_{x \to 0^+} f(x) = 0
```

* **Left-hand limit ($`\lim_{x \to 0^-} f(x)`$):** Now the bug crawls toward $`0`$ from the negative side. Again, the graph approaches height $`0`$:

```math
\lim_{x \to 0^-} f(x) = 0
```

![A piecewise graph with a jump at x = 1: the left branch approaches height 1 and the right branch starts at height 2.](../../figures/c1-one-sided.svg)

*Figure. Approaching x = 1 from the left the heights head for 1; from the right they head for 2. The one-sided limits disagree, so the two-sided limit does not exist.*

---

### Example 2: Jump Discontinuity at $`x = 1`$ (Geometrically)

Find $`\displaystyle \lim_{x \to 1^+} f(x)`$ and $`\displaystyle \lim_{x \to 1^-} f(x)`$.

* **From the right ($`x \to 1^+`$):** The bug walks along the $`x \gt 1`$ side, where the graph follows the line $`y = 3 - x`$. As $`x \to 1^+`$, the height approaches $`2`$:

```math
\lim_{x \to 1^+} f(x) = 2
```

* **From the left ($`x \to 1^-`$):** The bug walks along the $`x \lt 1`$ side, where the graph follows $`y = x^2`$. As $`x \to 1^-`$, the height approaches $`1`$:

```math
\lim_{x \to 1^-} f(x) = 1
```

Here, the right-hand and left-hand limits **do not agree**.

> **Crucial Principle:** **IGNORE** the actual value of $`f(a)`$ at the limit point when finding one-sided limits! In Example 2, $`f(1) = 2`$, but even if $`f(1)`$ were redefined to $`99`$ (or left undefined), the left and right limits would stay $`1`$ and $`2`$. Always ask: *"What is the **natural continuation** of the function as the bug approaches its destination?"*

---

## 2. Evaluating One-Sided Limits Algebraically

### Example 3 (Example 2 Revisited)

* For $`x \gt 1`$, $`f(x) = 3 - x`$, so:

```math
\lim_{x \to 1^+} f(x) = \lim_{x \to 1^+} (3 - x) = 3 - 1 = 2
```

* For $`x \lt 1`$, $`f(x) = x^2`$, so:

```math
\lim_{x \to 1^-} f(x) = \lim_{x \to 1^-} x^2 = 1^2 = 1
```

*(Explore one-sided limits and jump discontinuities in Python using **Calculus I, Lab 1**.)*
