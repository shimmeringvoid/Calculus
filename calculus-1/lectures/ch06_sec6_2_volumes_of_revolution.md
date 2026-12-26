# Chapter 6, Section 6.2: Volumes of Revolution (Disk, Washer & Shell Methods)

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Revolving a 2D region around an axis creates a **solid of revolution**. Every method below carves the solid into infinitesimally thin slices of thickness $`dx`$ (or $`dy`$) and integrates their volumes.

| Method | Slice Geometry | Volume Formula (about $`x`$- or $`y`$-axis) | Best Used When |
|---|---|---|---|
| **Disk Method** | Solid circular disk, radius $`R(x)`$ | $`\displaystyle V = \pi\int_a^b \big[R(x)\big]^2\,dx`$ | Region is flush against the axis of revolution |
| **Washer Method** | Ring with outer $`R(x)`$, inner $`r(x)`$ | $`\displaystyle V = \pi\int_a^b \Big(\big[R(x)\big]^2 - \big[r(x)\big]^2\Big)\,dx`$ | Hollow gap between region and axis of revolution |
| **Shell Method** | Thin cylindrical shell, radius $`x`$, height $`f(x)`$ | $`\displaystyle V = 2\pi\int_a^b x\,f(x)\,dx`$ | Revolving a $`y = f(x)`$ region about the $`y`$-axis (avoids inverting $`f`$) |

---

## Signature Comparison Example (Legacy Midterm II & Calculus I Lab 5)

Let $`R`$ be the Quadrant I region bounded by $`y = x^2`$, $`x = 2`$, and the $`x`$-axis.

1. **Revolved about the $`x`$-axis (Disk Method):**

```math
V_x = \pi\int_0^2 (x^2)^2\,dx = \pi\left[\frac{x^5}{5}\right]_0^2 = \frac{32\pi}{5}
```

2. **Revolved about the $`y`$-axis (Shell Method vs. Washer Method):**

   * *Cylindrical Shells (in $`x`$):*

     $`\displaystyle V_y = 2\pi\int_0^2 x \cdot x^2\,dx = 2\pi\left[\frac{x^4}{4}\right]_0^2 = 8\pi`$

   * *Washers (in $`y`$, with $`R = 2`$ and $`r = \sqrt{y}`$ on $`[0, 4]`$):*

     $`\displaystyle V_y = \pi\int_0^4 \Big(2^2 - (\sqrt{y})^2\Big)\,dy = \pi\left[4y - \frac{y^2}{2}\right]_0^4 = \pi(16 - 8) = 8\pi`$

Both methods yield the exact same volume $`8\pi`$. *(Render these 3D solids of revolution interactively with Plotly in **Calculus I, Lab 5**.)*

![The region under y = x squared from 0 to 2 with one vertical strip and one horizontal strip, to be revolved about the y-axis.](../../figures/c1-shell-washer.svg)

*Figure. One region, two ways to slice it for rotation about the y-axis: a vertical strip sweeps out a cylindrical shell (integrate in x); a horizontal strip sweeps out a washer (integrate in y).*
