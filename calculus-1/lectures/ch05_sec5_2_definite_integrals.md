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

---

## 2. Signed Area & Core Properties

When $`f(x) \lt 0`$, $`f(x_i)\,\Delta x \lt 0`$, so the definite integral measures **net signed area** (area above the $`x`$-axis minus area below the $`x`$-axis):

* $`\displaystyle \int_a^a f(x)\,dx = 0`$

* $`\displaystyle \int_b^a f(x)\,dx = -\int_a^b f(x)\,dx`$

* $`\displaystyle \int_a^c f(x)\,dx + \int_c^b f(x)\,dx = \int_a^b f(x)\,dx`$

*(Explore Left, Right, and Midpoint Riemann sums interactively in Python using **Calculus I, Lab 4**.)*

![A cubic curve crossing the x-axis at 1, 4 and 5, with the region above the axis and the region below it shaded differently.](../../figures/c1-signed-area.svg)

*Figure. The integral counts area above the axis as positive and area below as negative. For f(x) = x³ − 10x² + 29x − 20 the region over [1, 4] counts +, the one over [4, 5] counts −.*
