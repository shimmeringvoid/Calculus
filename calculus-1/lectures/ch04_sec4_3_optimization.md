# Chapter 4, Section 4.3: Optimization

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Critical Points & the Extreme Value Theorem

> **Extreme Value Theorem:** A continuous function $`f`$ on a closed interval $`[a, b]`$ attains both an **absolute maximum** and an **absolute minimum** on $`[a, b]`$.

These extrema occur either at the **endpoints** $`a, b`$ or at **critical points** $`c \in (a, b)`$ where $`f'(c) = 0`$ (horizontal tangent) or $`f'(c)`$ is undefined (such as a **cusp**).

## 2. The Second Derivative Test & Inflection Points

Suppose $`f'(c) = 0`$ and $`f''(c)`$ exists:

* If **$`f''(c) \gt 0`$** (concave up — "happy face" $`\smile`$): $`f(c)`$ is a **relative minimum**.

* If **$`f''(c) \lt 0`$** (concave down — "frown" $`\frown`$): $`f(c)`$ is a **relative maximum**.

Points where concavity switches from up to down (or vice versa, where $`f''(x) = 0`$ and changes sign) are **inflection points**—the exact places where tangent slopes reach local extrema (e.g., for $`f(x) = \sin x`$, inflection points occur at $`x = k\pi`$, where slope is $`\pm 1`$).

---

## 3. Classic Optimization Examples (from Original Notes)

1. **Shortest Distance from $`(1, 2)`$ to $`y = 3x - 5`$:**
   Minimize squared distance $`D^2(x) = (x - 1)^2 + (3x - 7)^2`$:

```math
\frac{d(D^2)}{dx} = 2(x - 1) + 6(3x - 7) = 20x - 44 = 0 \implies x = \frac{11}{5}
```

Minimum distance: $`D = \dfrac{4}{\sqrt{10}} = \dfrac{2\sqrt{10}}{5} \approx 1.2649`$.

2. **Rectangular Fence with Fixed Budget (\$2,400):**
   Three sides cost $`\$8/\text{ft}`$ and the fourth costs $`\$12/\text{ft}`$. Let $`x`$ be the length of the $`\$12`$ side (and its opposite $`\$8`$ side), and $`y`$ be the other two sides:

```math
\text{Cost} = (12 + 8)x + (8 + 8)y = 20x + 16y = 2400 \implies y = 150 - \frac{5}{4}x
```

Maximize area $`A(x) = xy = 150x - \frac{5}{4}x^2`$:

```math
A'(x) = 150 - \frac{5}{2}x = 0 \implies x = 60\text{ ft},\quad y = 75\text{ ft},\quad A_{\max} = 4{,}500\text{ ft}^2
```

*(Explore constrained optimization and 1D Gradient Descent in Python using **Calculus I, Lab 3**.)*

![The line y = 3x, the point P = (1, 7), and the perpendicular segment from P to the nearest point Q on the line.](../../figures/c1-closest-point.svg)

*Figure. The closest point on a line: minimizing the squared distance from P = (1, 7) to the line y = 3x picks out the foot of the perpendicular, Q = (11/5, 33/5).*
