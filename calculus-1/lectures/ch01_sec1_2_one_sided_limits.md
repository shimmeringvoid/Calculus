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

Its graph is a piece of the parabola $`y = x^2`$ to the left of $`x = 1`$, joined to a piece of the line $`y = 3 - x`$ from $`x = 1`$ on.

A **limit** describes what the values of a function are *heading toward* as the input closes in on some point. It is a statement about the function near the point, not at the point, and that distinction is the whole reason the concept is needed. The notation for approaching from one side is a small superscript:

| Notation | Read as | Meaning |
|---|---|---|
| $`x \to a^+`$ | $`x`$ approaches $`a`$ from the right | through values greater than $`a`$ |
| $`x \to a^-`$ | $`x`$ approaches $`a`$ from the left | through values less than $`a`$ |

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

Both crawls end at the same height, $`0`$. When that happens we drop the plus and minus signs and say simply that the limit of $`f(x)`$ as $`x`$ approaches $`0`$ is $`0`$; Section 1.3 makes this official. Here the limit also happens to equal the value $`f(0) = 0`$. That is what one expects of a well-behaved function, and it is exactly the property called *continuity* in Section 1.4.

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

The graph has a **jump** at $`x = 1`$: the two pieces of the function arrive at different heights. No single number describes where $`f(x)`$ is heading as $`x`$ approaches $`1`$ unless we say from which side, and that is why one-sided limits are needed at all.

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

The method is always the same: decide which formula is in force on the side in question, and then find where *that* formula is heading. For the polynomial pieces here, that is done by substituting, because polynomials hold no surprises. Section 1.3 states the rules that justify it.

### Example: A hole in the graph

Let $`g(x) = \dfrac{x^2 - 1}{x - 1}`$. This function is not defined at $`x = 1`$, where the formula reads $`0/0`$. But for every other $`x`$ the numerator factors and the fraction simplifies:

```math
g(x) = \frac{(x - 1)(x + 1)}{x - 1} = x + 1 \qquad (x \neq 1)
```

So the graph of $`g`$ is the line $`y = x + 1`$ with a single point missing, and from either side the heights head for $`2`$:

```math
\lim_{x \to 1^-} g(x) = 2 \qquad \text{and} \qquad \lim_{x \to 1^+} g(x) = 2
```

This is the Crucial Principle at work. The bug never arrives at $`x = 1`$, so it never learns that the function is undefined there. Cancelling the common factor is legitimate precisely because a limit does not care about the point itself. Limits of this $`0/0`$ type are the ones that matter most: the derivative, in Chapter 2, is one of them.

### Example: A jump in a formula

Consider $`\dfrac{|x|}{x}`$ near $`x = 0`$. For $`x \gt 0`$, $`|x| = x`$ and the quotient is $`1`$. For $`x \lt 0`$, $`|x| = -x`$ and the quotient is $`-1`$. So

```math
\lim_{x \to 0^+} \frac{|x|}{x} = 1 \qquad \text{and} \qquad \lim_{x \to 0^-} \frac{|x|}{x} = -1
```

There is a jump of height $`2`$ at the origin, although the function is constant on each side.

### One-sided limits that are infinite

A one-sided limit can also fail to be a number. As $`x \to 0^+`$ the values of $`\dfrac{1}{x}`$ grow without bound: they are $`10`$, $`100`$, $`1000`$ at $`x = 0.1`$, $`0.01`$, $`0.001`$. As $`x \to 0^-`$ they are negative and grow without bound in the other direction. We record this behavior by writing

```math
\lim_{x \to 0^+} \frac{1}{x} = \infty \qquad \text{and} \qquad \lim_{x \to 0^-} \frac{1}{x} = -\infty
```

The symbol $`\infty`$ is not a number, and strictly speaking these limits do not exist. The notation says *how* they fail to exist. The line $`x = 0`$ is a vertical asymptote of the graph.

*(Explore one-sided limits and jump discontinuities in Python using **Calculus I, Lab 1**.)*
