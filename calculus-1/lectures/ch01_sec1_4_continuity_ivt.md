# Chapter 1, Section 1.4: Continuity & the Intermediate Value Theorem

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Definition of Continuity

A function $`f`$ is **continuous at $`x = a`$** if:

1. $`f(a)`$ is defined,

2. $`\displaystyle \lim_{x \to a} f(x)`$ exists, and

3. $`\displaystyle \lim_{x \to a} f(x) = f(a)`$ *(using the appropriate one-sided limit at interval endpoints)*.

Intuitively, $`f`$ is continuous wherever you can draw its graph **without lifting your pen from the page**. Any place you must lift your pen is a **point of discontinuity**.

Polynomials, rational functions, radical functions, trigonometric/inverse trigonometric functions, exponentials, and logarithms are all continuous at every point **in their domains**. Furthermore, if $`f`$ and $`g`$ are continuous at $`a`$, then $`f \pm g`$, $`fg`$, $`cf`$, $`f/g`$ ($`g(a) \neq 0`$), and the composition $`f(g(x))`$ (when $`f`$ is continuous at $`g(a)`$) are all continuous at $`a`$.

---

## 2. Classification of Discontinuities

A function fails to be continuous at $`x = a`$ in one of several characteristic ways:

| Type of Discontinuity | Cause | Example |
|---|---|---|
| **Removable** | $`f(a)`$ is undefined (hole) OR $`f(a) \neq \lim_{x\to a} f(x)`$ | $`f(x) = \dfrac{\sin(3x)}{x}`$ at $`x = 0`$ *(see Lab 1)* |
| **Jump** | Left and right limits both exist (finite) but disagree | $`f(x) = \dfrac{\vert x\vert }{x}`$ at $`x = 0`$ |
| **Infinite** | One or both one-sided limits are $`\pm\infty`$ (vertical asymptote) | $`f(x) = \dfrac{1}{x}`$ at $`x = 0`$ |
| **Oscillating** | Function oscillates infinitely often without settling | $`f(x) = \sin\!\left(\dfrac{1}{x}\right)`$ at $`x = 0`$ |

*(Extreme pathological examples also exist—such as the Dirichlet function, discontinuous everywhere, or $`f(x) = x`$ for rational $`x`$ and $`0`$ for irrational $`x`$, which is continuous **only** at $`x = 0`$!)*

---

## 3. The Intermediate Value Theorem (IVT)

> **Theorem (IVT):** If $`f`$ is continuous on the closed interval $`[a, b]`$, then $`f`$ attains **every** value between $`f(a)`$ and $`f(b)`$.

In plain English: *to get continuously from here to there, you must pass through every intervening point.*

* **Driving intuition:** If your speed is a continuous function of time and you accelerate from $`0\text{ mph}`$ to $`70\text{ mph}`$, there was guaranteed to be an instant when you were going exactly $`30\text{ mph}`$ (or any speed in between).

* **Root-Finding Corollary:** If $`f`$ is continuous on $`[a, b]`$ with $`f(a) \lt 0`$ and $`f(b) \gt 0`$ (opposite signs), then there exists at least one root $`c \in (a, b)`$ such that $`f(c) = 0`$.

* **Converse Is False:** A function can satisfy the intermediate value property without being continuous—for example, $`f(x) = \sin(1/x)`$ for $`x \gt 0`$ with $`f(0) = 0`$ on $`[0, b]`$.

### Surprising Consequence: 1D Brouwer Fixed-Point Theorem

If $`f`$ is continuous on $`[a, b]`$ and maps $`[a, b]`$ into $`[a, b]`$ (so $`a \le f(x) \le b`$ for all $`x \in [a, b]`$), then there exists at least one **fixed point** $`c \in [a, b]`$ such that $`f(c) = c`$. *(Proof sketch: apply the IVT to $`g(x) = f(x) - x`$, since $`g(a) \ge 0`$ and $`g(b) \le 0`$.)*

![A continuous curve from the point a, f of a up to the point b, f of b, crossing the horizontal level N at x = c.](../../figures/c1-ivt.svg)

*Figure. A continuous graph cannot get from height f(a) to height f(b) without crossing every level N in between.*
