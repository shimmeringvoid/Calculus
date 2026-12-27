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

Each formula is Cavalieri's Principle with a particular slice.

*Disks.* A slice perpendicular to the axis of revolution is a circular disk whose radius $`R(x)`$ is the distance from the axis out to the curve. Its area is $`\pi R^2`$, so its volume is $`\pi\big[R(x)\big]^2\,dx`$.

*Washers.* If the region does not reach the axis, the slice is a disk with a hole in it, and its area is the difference of two disk areas, $`\pi R^2 - \pi r^2`$. The radii are squared *separately*: the area is not $`\pi(R - r)^2`$.

*Shells.* A thin strip *parallel* to the axis, at distance $`x`$ from it, sweeps out a thin hollow cylinder, like a tin can without its ends. Cut the can open and flatten it. It becomes a rectangular sheet whose length is the circumference $`2\pi x`$, whose height is $`f(x)`$ and whose thickness is $`dx`$, so its volume is $`2\pi x\,f(x)\,dx`$.

The choice between the methods is a matter of which direction of slicing gives the simpler integral. Slices perpendicular to the axis give disks or washers; slices parallel to it give shells.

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

The comparison shows the practical difference between the two methods. With shells, the strips were vertical and everything stayed in terms of $`x`$. With washers, the curve had to be solved for $`x`$ in terms of $`y`$. That was easy for $`y = x^2`$, but it can be difficult or impossible for other curves, and the shell method was invented for exactly those cases.

### Example: A washer about the $`x`$-axis

The region between the line $`y = x`$ and the parabola $`y = x^2`$, for $`0 \le x \le 1`$, is revolved about the $`x`$-axis. Find the volume.

On this interval the line is above the parabola, so each slice is a washer with outer radius $`R = x`$ and inner radius $`r = x^2`$:

```math
V = \pi\int_0^1 \big(x^2 - x^4\big)\,dx = \pi\left(\frac{1}{3} - \frac{1}{5}\right) = \frac{2\pi}{15}
```

### Example: The same region about the $`y`$-axis

Now revolve the same region about the $`y`$-axis. A vertical strip at position $`x`$ has height $`x - x^2`$, and it sweeps out a shell of radius $`x`$:

```math
V = 2\pi\int_0^1 x\,(x - x^2)\,dx = 2\pi\left(\frac{1}{3} - \frac{1}{4}\right) = \frac{\pi}{6}
```

The two solids are made from one region and have different volumes. That is to be expected: the parts of a region that lie far from the axis travel in bigger circles and sweep out more volume, and different parts of this region are far from the two axes.

### Example: Revolving about another line

Revolve the region under $`y = \sqrt{x}`$, for $`0 \le x \le 4`$, about the horizontal line $`y = -1`$.

The radii are measured from the axis of revolution, not from the $`x`$-axis. The outer radius is $`\sqrt{x} + 1`$, and the inner radius, out to the bottom edge $`y = 0`$ of the region, is $`1`$:

```math
V = \pi\int_0^4 \Big(\big(\sqrt{x} + 1\big)^2 - 1^2\Big)\,dx = \pi\int_0^4 \big(x + 2\sqrt{x}\big)\,dx = \pi\left(8 + \frac{32}{3}\right) = \frac{56\pi}{3}
```
