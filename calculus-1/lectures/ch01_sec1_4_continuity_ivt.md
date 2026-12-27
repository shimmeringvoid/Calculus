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

The three conditions are best read as one sentence: *the limit exists, and it is what you would expect, namely the value.* For a continuous function, limits are found by substitution, $`\lim_{x \to a} f(x) = f(a)`$. This is why the limit laws of Section 1.3 worked so smoothly for polynomials and rational functions.

A function is **continuous on an interval** if it is continuous at every point of the interval. The phrase *in their domains* above matters. The function $`\dfrac{1}{x}`$ is continuous at every point of its domain; it is not continuous on any interval containing $`0`$, because $`0`$ is not in its domain.

### Example: Making a piecewise function continuous

For which value of $`c`$ is the function below continuous at $`x = 2`$?

```math
f(x) = \begin{cases} x^2 + c & \text{if } x \lt 2 \\ 3x + 1 & \text{if } x \ge 2 \end{cases}
```

Each piece is a polynomial, so the only question is whether the pieces meet at $`x = 2`$. From the left the limit is $`4 + c`$. From the right the limit is $`7`$, which is also the value $`f(2)`$. The three conditions hold exactly when $`4 + c = 7`$, that is, when $`c = 3`$. For any other $`c`$ the graph has a jump at $`x = 2`$.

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

Only the first type can be repaired. If the limit exists, redefining the function at the single point $`a`$ to equal that limit makes it continuous there, which is why the discontinuity is called *removable*. For example $`\dfrac{\sin(3x)}{x}`$ becomes continuous at $`0`$ if we declare its value there to be $`3`$, the limit found in Section 1.3. At a jump, an infinite or an oscillating discontinuity there is no limit to use, and no choice of value helps.

---

## 3. The Intermediate Value Theorem (IVT)

> **Theorem (IVT):** If $`f`$ is continuous on the closed interval $`[a, b]`$, then $`f`$ attains **every** value between $`f(a)`$ and $`f(b)`$.

In plain English: *to get continuously from here to there, you must pass through every intervening point.*

* **Driving intuition:** If your speed is a continuous function of time and you accelerate from $`0\text{ mph}`$ to $`70\text{ mph}`$, there was guaranteed to be an instant when you were going exactly $`30\text{ mph}`$ (or any speed in between).

* **Root-Finding Corollary:** If $`f`$ is continuous on $`[a, b]`$ with $`f(a) \lt 0`$ and $`f(b) \gt 0`$ (opposite signs), then there exists at least one root $`c \in (a, b)`$ such that $`f(c) = 0`$.

* **Converse Is False:** A function can satisfy the intermediate value property without being continuous—for example, $`f(x) = \sin(1/x)`$ for $`x \gt 0`$ with $`f(0) = 0`$ on $`[0, b]`$.

The theorem guarantees that a solution exists without saying where it is. But applied repeatedly, it finds the solution as accurately as we please.

### Example: Locating a root by bisection

Show that $`x^3 + x - 1 = 0`$ has a solution between $`0`$ and $`1`$, and find it to within $`\tfrac{1}{8}`$.

Let $`f(x) = x^3 + x - 1`$, a polynomial and therefore continuous. Since $`f(0) = -1 \lt 0`$ and $`f(1) = 1 \gt 0`$, the corollary gives a root in $`(0, 1)`$. Now cut the interval in half and test the midpoint, keeping whichever half has the sign change:

| Interval | Midpoint $`m`$ | $`f(m)`$ | The root lies in |
| :-: | :-: | :-: | :-: |
| $`(0, 1)`$ | $`0.5`$ | $`-0.375`$ | $`(0.5, 1)`$ |
| $`(0.5, 1)`$ | $`0.75`$ | $`0.171875`$ | $`(0.5, 0.75)`$ |
| $`(0.5, 0.75)`$ | $`0.625`$ | $`-0.130859\ldots`$ | $`(0.625, 0.75)`$ |

After three steps the root is trapped in an interval of length $`\tfrac{1}{8}`$. (It is $`0.6823\ldots`$.) Each further step halves the interval, so ten steps give three decimal places. This **bisection method** is slow, but it cannot fail. Newton's method, in Chapter 4, is far faster when it works.

### Surprising Consequence: 1D Brouwer Fixed-Point Theorem

If $`f`$ is continuous on $`[a, b]`$ and maps $`[a, b]`$ into $`[a, b]`$ (so $`a \le f(x) \le b`$ for all $`x \in [a, b]`$), then there exists at least one **fixed point** $`c \in [a, b]`$ such that $`f(c) = c`$. *(Proof sketch: apply the IVT to $`g(x) = f(x) - x`$, since $`g(a) \ge 0`$ and $`g(b) \le 0`$.)*

![A continuous curve from the point a, f of a up to the point b, f of b, crossing the horizontal level N at x = c.](../../figures/c1-ivt.svg)

*Figure. A continuous graph cannot get from height f(a) to height f(b) without crossing every level N in between.*

The proof sketch deserves to be filled in, because it shows how the IVT is typically used: invent a function whose roots are the thing you want. Let $`g(x) = f(x) - x`$, which is continuous. Because $`f(a) \ge a`$ we have $`g(a) \ge 0`$, and because $`f(b) \le b`$ we have $`g(b) \le 0`$. If either is zero, that endpoint is a fixed point. Otherwise $`g`$ changes sign on $`[a, b]`$, so it has a root $`c`$, and $`g(c) = 0`$ says $`f(c) = c`$. Geometrically, a continuous graph that starts on or above the diagonal $`y = x`$ and ends on or below it must cross the diagonal.

One caution about the hypotheses. The IVT needs continuity on the *whole* closed interval. The function $`\dfrac{1}{x}`$ is negative at $`-1`$ and positive at $`1`$, and yet it has no root between them, because it is not continuous at $`0`$.
