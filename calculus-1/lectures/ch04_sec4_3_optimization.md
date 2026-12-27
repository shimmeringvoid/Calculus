# Chapter 4, Section 4.3: Optimization

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Critical Points & the Extreme Value Theorem

> **Extreme Value Theorem:** A continuous function $`f`$ on a closed interval $`[a, b]`$ attains both an **absolute maximum** and an **absolute minimum** on $`[a, b]`$.

These extrema occur either at the **endpoints** $`a, b`$ or at **critical points** $`c \in (a, b)`$ where $`f'(c) = 0`$ (horizontal tangent) or $`f'(c)`$ is undefined (such as a **cusp**).

This gives a complete procedure for a continuous function on a closed interval, sometimes called the **closed interval method**. Find the critical points inside the interval; evaluate $`f`$ at each of them and at the two endpoints; the largest of these values is the absolute maximum and the smallest is the absolute minimum. No second derivatives are needed.

### Example: Absolute extrema on a closed interval

Find the absolute maximum and minimum of $`f(x) = x^3 - 6x^2 + 9x + 2`$ on $`[0, 5]`$.

The derivative $`f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3)`$ vanishes at $`x = 1`$ and at $`x = 3`$, both inside the interval. Compare the four candidates:

| $`x`$ | $`0`$ | $`1`$ | $`3`$ | $`5`$ |
|---| :-: | :-: | :-: | :-: |
| $`f(x)`$ | $`2`$ | $`6`$ | $`2`$ | $`22`$ |

The absolute maximum is $`22`$, at the right-hand endpoint. The absolute minimum is $`2`$, attained twice: at the critical point $`x = 3`$ and at the left-hand endpoint. An extremum at an endpoint is perfectly possible, which is why the endpoints must never be forgotten.

## 2. The Second Derivative Test & Inflection Points

Suppose $`f'(c) = 0`$ and $`f''(c)`$ exists:

* If **$`f''(c) \gt 0`$** (concave up — "happy face" $`\smile`$): $`f(c)`$ is a **relative minimum**.

* If **$`f''(c) \lt 0`$** (concave down — "frown" $`\frown`$): $`f(c)`$ is a **relative maximum**.

Points where concavity switches from up to down (or vice versa, where $`f''(x) = 0`$ and changes sign) are **inflection points**—the exact places where tangent slopes reach local extrema (e.g., for $`f(x) = \sin x`$, inflection points occur at $`x = k\pi`$, where slope is $`\pm 1`$).

The test is easy to remember from the pictures: a horizontal tangent on a curve that is cupped upward is at the bottom of the cup.

When $`f''(c) = 0`$ the test says nothing, and one falls back on the **first derivative test**. If $`f'`$ changes from negative to positive at $`c`$, the function goes from falling to rising and has a relative minimum there. If $`f'`$ changes from positive to negative, it has a relative maximum. If $`f'`$ does not change sign, it has neither. The function $`x^3`$ shows the last case: its tangent at the origin is horizontal, but it has no extremum there.

For the function of the example above, $`f''(x) = 6x - 12`$. At the critical point $`x = 1`$, $`f''(1) = -6 \lt 0`$: a relative maximum. At $`x = 3`$, $`f''(3) = 6 \gt 0`$: a relative minimum. And $`f''`$ changes sign at $`x = 2`$, so $`(2, 4)`$ is the inflection point. That is where the graph is falling most steeply, with slope $`f'(2) = -3`$.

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

The two examples follow the same plan, and so does nearly every optimization problem:

1. Draw a picture and name the quantities.

2. Write a formula for the quantity to be maximized or minimized.

3. Use the constraint to eliminate all but one variable.

4. Find the critical points, and check that the one you want really is the maximum or the minimum.

In the first example, minimizing the *square* of the distance instead of the distance itself avoids a square root and changes nothing, since of two positive numbers the smaller has the smaller square. The second derivative of $`D^2`$ is $`20 \gt 0`$, confirming a minimum. In the second example $`A''(x) = -\tfrac{5}{2} \lt 0`$, confirming a maximum. Notice that at the best design exactly half of the budget, $`\$1{,}200`$, is spent in each direction.

### Example: The cheapest can

A cylindrical can is to hold $`V`$ cubic centimeters. What shape uses the least metal?

The metal is the surface area of the top, the bottom and the side: $`A = 2\pi r^2 + 2\pi rh`$. The constraint $`V = \pi r^2 h`$ gives $`h = \dfrac{V}{\pi r^2}`$, so

```math
A(r) = 2\pi r^2 + \frac{2V}{r}, \qquad A'(r) = 4\pi r - \frac{2V}{r^2}
```

Setting $`A'(r) = 0`$ gives $`r^3 = \dfrac{V}{2\pi}`$. Since $`A''(r) = 4\pi + \dfrac{4V}{r^3}`$ is positive for every $`r \gt 0`$, this is the minimum. The corresponding height is

```math
h = \frac{V}{\pi r^2} = \frac{2\pi r^3}{\pi r^2} = 2r
```

The best can is exactly as tall as it is wide. For a can of $`355`$ cubic centimeters, the size of a soft-drink can, that means a radius of about $`3.84`$ cm and a height of about $`7.67`$ cm.
