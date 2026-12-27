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

A quick refresher on each, since all four are used constantly.

*Functions and their domains.* A function is a rule, and its **domain** is the set of inputs for which the rule makes sense. When a function is given by a formula and nothing else is said, the domain is every real number for which the formula can be evaluated. Two things usually limit it: a denominator may not be zero, and an even root may not be taken of a negative number. So $`\sqrt{x - 1}`$ has domain $`x \ge 1`$, and $`\dfrac{1}{x^2 - 4}`$ has as its domain all $`x`$ except $`\pm 2`$. The **range** is the set of outputs: for $`\sqrt{x - 1}`$ it is $`y \ge 0`$.

*Composition.* To compose two functions, feed the output of one into the other. The order matters. With $`f(x) = \sqrt{x}`$ and $`g(x) = x^2 + 1`$,

```math
(f \circ g)(x) = \sqrt{x^2 + 1} \qquad \text{but} \qquad (g \circ f)(x) = (\sqrt{x})^2 + 1 = x + 1 \quad (x \ge 0)
```

Much of calculus consists of recognizing a complicated function as a composition of simple ones: $`\sin(x^2)`$ is the sine of something, and $`\sin^2 x`$ is the square of something.

*Inverses.* The inverse function undoes $`f`$: if $`y = f(x)`$ then $`x = f^{-1}(y)`$. To find it, solve for $`x`$. For $`f(x) = 2x + 3`$, solving $`y = 2x + 3`$ gives $`x = \tfrac{1}{2}(y - 3)`$, so $`f^{-1}(x) = \tfrac{1}{2}(x - 3)`$. Only a **one-to-one** function has an inverse, one whose graph meets each horizontal line at most once. The function $`x^2`$ has none until its domain is cut down to $`x \ge 0`$, and then its inverse is $`\sqrt{x}`$. Beware of the notation: $`f^{-1}(x)`$ does not mean $`1/f(x)`$.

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

The name comes from the first example: the even powers of $`x`$ are even functions. Symmetry is worth noticing because it halves the work. Once the graph of an even function is known for $`x \ge 0`$, the rest of it is the mirror image.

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

An odd function that is defined at $`0`$ must pass through the origin, since $`f(0) = -f(0)`$ forces $`f(0) = 0`$.

Most functions are neither even nor odd. The function $`x^2 + x`$ takes the value $`2`$ at $`x = 1`$ and the value $`0`$ at $`x = -1`$, which are neither equal nor opposite. And only one function is both even and odd: the zero function.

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

These three checks show that such a decomposition exists. It is also the only one. If $`f = E + O`$ with $`E`$ even and $`O`$ odd, then $`f(-x) = E(x) - O(x)`$; adding this to $`f(x) = E(x) + O(x)`$ gives $`E = f_e`$, and subtracting gives $`O = f_o`$. The formulas are forced.

*(In Calculus II, applying this decomposition to $`e^x`$ directly defines the hyperbolic functions $`\cosh x`$ and $`\sinh x`$!)*

### Example: The even and odd parts of a polynomial

Let $`f(x) = x^3 + 2x^2 - 5x + 1`$. Then $`f(-x) = -x^3 + 2x^2 + 5x + 1`$, and

```math
f_e(x) = \frac{f(x) + f(-x)}{2} = 2x^2 + 1, \qquad f_o(x) = \frac{f(x) - f(-x)}{2} = x^3 - 5x
```

For a polynomial the decomposition simply sorts the terms: the even part collects the even powers (a constant counts as $`x^0`$), and the odd part collects the odd powers.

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

The same one-line arguments settle every other case. The results are easy to remember by thinking of "even" as $`+1`$ and "odd" as $`-1`$ when functions are multiplied.

| Combination | Result |
|---|---|
| even $`\times`$ even | even |
| odd $`\times`$ odd | even |
| even $`\times`$ odd | odd |
| even $`+`$ even, or odd $`+`$ odd | the same kind |
| any function of an even function, $`f(g(x))`$ | even |
| an odd function of an odd function | odd |

Quotients follow the same rules as products.

> **General Strategy:** To test whether any function $`f`$ is even, odd, or neither, plug $`-x`$ into $`f`$ and simplify. Compare $`f(-x)`$ with $`f(x)`$ and $`-f(x)`$.

### Example: Testing for symmetry

Decide whether each function is even, odd or neither.

* $`f(x) = x^3 - x`$. Here $`f(-x) = -x^3 + x = -f(x)`$, so $`f`$ is **odd**.

* $`g(x) = x^2\cos x`$. Here $`g(-x) = (-x)^2\cos(-x) = x^2\cos x = g(x)`$, so $`g`$ is **even**, as a product of two even functions must be.

* $`h(x) = x\sin x`$. This is a product of two odd functions, and $`h(-x) = (-x)(-\sin x) = h(x)`$: **even**.

* $`k(x) = \dfrac{x}{x^2 + 1}`$. An odd function divided by an even one: $`k(-x) = -k(x)`$, so $`k`$ is **odd**.

* $`m(x) = x^3 + 1`$. Here $`m(-x) = -x^3 + 1`$, which is neither $`m(x)`$ nor $`-m(x)`$: **neither**. Adding the even function $`1`$ to the odd function $`x^3`$ destroyed both symmetries.

Symmetry will pay off repeatedly in this course. The derivative of an even function turns out to be odd, and the derivative of an odd function even. And in Chapter 5, the integral of an odd function over an interval centered at the origin is zero, with no computation at all.
