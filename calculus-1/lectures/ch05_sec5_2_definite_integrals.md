# Chapter 5, Section 5.2: Definite Integrals (Riemann Sums)

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

The **definite integral** (or **Riemann integral**) formalizes Archimedes' *method of exhaustion* by approximating the area under a curve $`y = f(x)`$ on $`[a, b]`$ with $`n`$ thin rectangles and taking the limit as $`n \to \infty`$.

## 1. Constructing the Riemann Sum

Partition $`[a, b]`$ into $`n`$ equal subintervals of width $`\Delta x = \dfrac{b - a}{n}`$, with right endpoints $`x_i = a + i\,\Delta x`$ ($`i = 1, 2, \dots, n`$). The area of the $`i`$th rectangle is $`f(x_i)\,\Delta x`$, and the **definite integral** is:

```math
\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i)\,\Delta x
```

*(Left endpoints, midpoints, or any sample point $`x_i^*`$ in each subinterval yield the exact same limit for continuous functions.)*

### Example: Area Under $`f(x) = x^3 - 10x^2 + 29x - 20`$ on $`[1, 4]`$

* With $`n = 10`$ right-endpoint rectangles ($`\Delta x = 0.3`$), the sum approximates the area.

* With $`n = 100`$ rectangles, the right Riemann sum is $`11.248875`$.

* In the limit $`n \to \infty`$, the exact area is $`\dfrac{45}{4} = 11.25`$.

![Eight midpoint rectangles under the curve y = sin x + 1.5 between 0 and pi.](../../figures/c1-riemann.svg)

*Figure. A midpoint Riemann sum with n = 8: each rectangle takes its height from the curve at the middle of its base. As n grows, the total area of the rectangles converges to the integral.*

### Example: A Riemann sum computed exactly

For a simple function the limit can be carried out by hand. Take $`f(x) = x^2`$ on $`[0, 1]`$. Then $`\Delta x = \tfrac{1}{n}`$ and $`x_i = \tfrac{i}{n}`$, so the right-endpoint sum is

```math
\sum_{i=1}^{n} \left(\frac{i}{n}\right)^2 \frac{1}{n} = \frac{1}{n^3}\sum_{i=1}^{n} i^2 = \frac{1}{n^3}\cdot\frac{n(n + 1)(2n + 1)}{6} = \frac{(n + 1)(2n + 1)}{6n^2}
```

using the formula for the sum of the first $`n`$ squares. For $`n = 10`$ this is $`0.385`$, for $`n = 100`$ it is $`0.33835`$, and as $`n \to \infty`$ it tends to $`\tfrac{2}{6}`$:

```math
\int_0^1 x^2\,dx = \frac{1}{3}
```

The calculation works, but it needed a special summation formula, and for most functions no such formula exists. The Fundamental Theorem of Section 5.3 will produce the same answer in one line.

---

## 2. Signed Area & Core Properties

When $`f(x) \lt 0`$, $`f(x_i)\,\Delta x \lt 0`$, so the definite integral measures **net signed area** (area above the $`x`$-axis minus area below the $`x`$-axis):

* $`\displaystyle \int_a^a f(x)\,dx = 0`$

* $`\displaystyle \int_b^a f(x)\,dx = -\int_a^b f(x)\,dx`$

* $`\displaystyle \int_a^c f(x)\,dx + \int_c^b f(x)\,dx = \int_a^b f(x)\,dx`$

*(Explore Left, Right, and Midpoint Riemann sums interactively in Python using **Calculus I, Lab 4**.)*

![A cubic curve crossing the x-axis at 1, 4 and 5, with the region above the axis and the region below it shaded differently.](../../figures/c1-signed-area.svg)

*Figure. The integral counts area above the axis as positive and area below as negative. For f(x) = x³ − 10x² + 29x − 20 the region over [1, 4] counts +, the one over [4, 5] counts −.*

### Example: Integrals read off from areas

When the region under a graph is a familiar shape, the integral can be found by geometry.

* $`\displaystyle \int_0^3 2x\,dx = 9`$, the area of a triangle with base $`3`$ and height $`6`$.

* $`\displaystyle \int_{-2}^{2} \sqrt{4 - x^2}\,dx = 2\pi`$, the area of the upper half of a disk of radius $`2`$.

* $`\displaystyle \int_{-1}^{2} x\,dx = 2 - \tfrac{1}{2} = \tfrac{3}{2}`$: a triangle of area $`2`$ above the axis, less a triangle of area $`\tfrac{1}{2}`$ below it.

### Further properties

Two more properties follow from the definition, because sums and limits respect them. The integral is **linear**,

```math
\int_a^b \big[r\,f(x) + s\,g(x)\big]\,dx = r\int_a^b f(x)\,dx + s\int_a^b g(x)\,dx
```

and it respects inequalities: if $`f(x) \le g(x)`$ on $`[a, b]`$, then $`\int_a^b f(x)\,dx \le \int_a^b g(x)\,dx`$.

The variable of integration is a dummy: $`\int_a^b f(x)\,dx`$ and $`\int_a^b f(t)\,dt`$ are the same number. A definite integral is a number, while an indefinite integral is a family of functions. The Fundamental Theorem is what connects the two.
