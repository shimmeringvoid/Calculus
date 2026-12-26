# Chapter 1, Section 1.1: Functions — Review of the Basics (Even & Odd Functions)

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Before diving into limits and calculus, make sure you are comfortable with four core precalculus foundations:

1. **Basic definitions** of a function (every input $`x`$ in the domain maps to a single output $`f(x)`$).

2. **Domain and range** (determining where a function is defined and what outputs it can produce).

3. **Composition of functions** $`(f \circ g)(x) = f(g(x))`$ — *very important for the Chain Rule later!*

4. **Inverse functions** $`f^{-1}(x)`$ (functions that "undo" $`f`$).

One additional topic—rarely emphasized in intermediate algebra, yet very useful throughout calculus—is **even and odd symmetry**.

---

## 1. Even Functions

A function $`g`$ is **even** if, for all $`x`$ in its domain:

```math
g(-x) = g(x)
```

Geometrically, even functions are **symmetric about the $`y`$-axis** (and any function whose graph is symmetric about the $`y`$-axis is even).

* **Polynomials with only even exponents** (such as $`g(x) = x^2`$ or $`g(x) = x^4 - 3x^2 + 1`$) are even, because $`(-x)^{2k} = x^{2k}`$.

* **Cosine is even:** $`c(x) = \cos x`$ satisfies $`\cos(-x) = \cos x`$.

---

## 2. Odd Functions

A function $`f`$ is **odd** if, for all $`x`$ in its domain:

```math
f(-x) = -f(x)
```

Geometrically, odd functions are **symmetric about the origin** (rotating the graph $`180^\circ`$ around the origin leaves it unchanged).

* **Polynomials with only odd exponents** (such as $`f(x) = x^3`$ or $`f(x) = x^5 - 2x`$) are odd, because $`(-x)^{2k+1} = -x^{2k+1}`$.

* **Sine is odd:** $`s(x) = \sin x`$ satisfies $`\sin(-x) = -\sin x`$.

![Graphs of y = x squared, which is even, and y = x cubed, which is odd.](../../figures/c1-even-odd.svg)

*Figure. An even function is its own mirror image in the y-axis; an odd function is unchanged by a half-turn about the origin.*

---

## 3. Unique Even–Odd Decomposition

Every function $`f(x)`$ (defined on a symmetric domain) can be written uniquely as the sum of an **even part** $`f_e`$ and an **odd part** $`f_o`$:

```math
f_e(x) = \frac{f(x) + f(-x)}{2}, \qquad f_o(x) = \frac{f(x) - f(-x)}{2}
```

Verification:

* $`f_e(-x) = \dfrac{f(-x) + f(x)}{2} = f_e(x)`$ (even).

* $`f_o(-x) = \dfrac{f(-x) - f(x)}{2} = -f_o(x)`$ (odd).

* $`f_e(x) + f_o(x) = \dfrac{f(x) + f(-x)}{2} + \dfrac{f(x) - f(-x)}{2} = f(x)`$.

*(In Calculus II, applying this decomposition to $`e^x`$ directly defines the hyperbolic functions $`\cosh x`$ and $`\sinh x`$!)*

---

## 4. Algebraic Combinations of Even & Odd Functions

Let $`g`$ be **even** ($`g(-x) = g(x)`$) and $`h`$ be **odd** ($`h(-x) = -h(x)`$):

* **Sum ($`g + h`$):** Generally **neither** even nor odd (unless one of them is identically zero).

* **Product ($`P(x) = g(x)h(x)`$):** **Odd!**

```math
P(-x) = g(-x)h(-x) = g(x)\big(-h(x)\big) = -g(x)h(x) = -P(x)
```

*(Notice how this differs from integers, where even $`\times`$ odd = even!)*

* **Composition ($`C(x) = g(h(x))`$):** **Even!**

```math
C(-x) = g\big(h(-x)\big) = g\big(-h(x)\big) = g\big(h(x)\big) = C(x)
```

> **General Strategy:** To test whether any function $`f`$ is even, odd, or neither, plug $`-x`$ into $`f`$ and simplify. Compare $`f(-x)`$ with $`f(x)`$ and $`-f(x)`$.
