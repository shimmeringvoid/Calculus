# Chapter 15: Multiple Integrals & Coordinate Transformations

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 15.1 Double Integrals & Fubini's Theorem

The integral of Calculus I adds up a quantity spread along an interval. Many quantities are spread over a region of the plane or through a solid instead: the volume under a surface, the mass of a plate, the charge in a cloud. Integrals over such regions are called **multiple integrals**, and the good news is that they are computed with nothing more than the single integrals we already know, taken one after another.

### Volume as a double integral

Let $`f(x, y) \ge 0`$ on a rectangle $`R`$. To find the volume of the solid that lies above $`R`$ and under the surface $`z = f(x, y)`$, cut $`R`$ into small rectangles of area $`\Delta A = \Delta x\,\Delta y`$. Above each one stands a thin column, whose volume is approximately its height $`f(x, y)`$ times its base $`\Delta A`$. The **double integral** is the limit of the sum of these columns as the pieces shrink:

```math
\iint_R f(x, y)\,dA = \lim \sum f(x_i, y_j)\,\Delta A
```

The same limit makes sense, and is useful, when $`f`$ is not a height: if $`f`$ is a density, the integral is a mass. Taking $`f = 1`$ gives the area of the region.

### Iterated integrals

No one computes a double integral from the definition. Instead, slice the solid. Hold $`x`$ fixed; the cross-section is a plane region whose area is the single integral $`A(x) = \int_c^d f(x, y)\,dy`$, in which $`x`$ is treated as a constant. Then add up the slices, as in the volume-by-slicing of Calculus I: $`\int_a^b A(x)\,dx`$. Slicing the other way works equally well, and the two answers must agree.

> **Theorem (Fubini).** For a continuous function $`f(x, y)`$ on $`R = [a, b] \times [c, d]`$:
>
> ```math
> \iint_R f(x, y)\,dA = \int_a^b \int_c^d f(x, y)\,dy\,dx = \int_c^d \int_a^b f(x, y)\,dx\,dy
> ```

An iterated integral is worked from the inside out. The inner integral is a partial integration, the reverse of a partial derivative: integrate with respect to one variable while the other is held constant.

#### Example 1: An integral over a rectangle, in both orders

Evaluate $`\displaystyle \iint_R x^2y\,dA`$ over $`R = [0, 3] \times [1, 2]`$.

Integrating first with respect to $`y`$:

```math
\int_0^3 \int_1^2 x^2y\,dy\,dx = \int_0^3 x^2\left[\frac{y^2}{2}\right]_1^2 dx = \int_0^3 \frac{3}{2}\,x^2\,dx = \frac{3}{2}\cdot 9 = \frac{27}{2}
```

Integrating first with respect to $`x`$:

```math
\int_1^2 \int_0^3 x^2y\,dx\,dy = \int_1^2 y\left[\frac{x^3}{3}\right]_0^3 dy = \int_1^2 9y\,dy = 9\cdot\frac{3}{2} = \frac{27}{2}
```

Here the integrand is a product of a function of $`x`$ and a function of $`y`$, and the region is a rectangle. In that case the double integral is simply the product of two single integrals, $`\left(\int_0^3 x^2\,dx\right)\left(\int_1^2 y\,dy\right) = 9 \cdot \tfrac{3}{2}`$.

### Regions that are not rectangles

Over general Type I ($`g_1(x) \le y \le g_2(x)`$) or Type II ($`h_1(y) \le x \le h_2(y)`$) regions, reversing the order of integration often turns an unsolvable inner integral into an elementary one.

A **Type I** region lies between two graphs over an interval $`a \le x \le b`$. For each fixed $`x`$, the variable $`y`$ runs up a vertical strip from the lower curve to the upper one, so the limits of the *inner* integral are functions of $`x`$:

```math
\iint_D f(x, y)\,dA = \int_a^b \int_{g_1(x)}^{g_2(x)} f(x, y)\,dy\,dx
```

A **Type II** region is described the other way, by horizontal strips. Two rules keep the limits honest: the limits of the outer integral are always constants, and the limits of an inner integral may involve only the variable of the integral outside it. Always sketch the region first.

![A region between a parabola and a line, with one vertical strip drawn from the lower curve to the upper curve.](../../figures/c3-region.svg)

*Figure. Setting up an iterated integral: hold x fixed and let y run up a vertical strip from the lower curve to the upper one; then let x sweep the strips across the region.*

#### Example 2: The region in the figure

Let $`D`$ be the region between the parabola $`y = x^2`$ and the line $`y = x + 2`$. Find its area, and the average value of $`x`$ over it.

The curves cross where $`x^2 = x + 2`$, at $`x = -1`$ and $`x = 2`$, and between those values the line is on top. So $`D`$ is the Type I region $`-1 \le x \le 2`$, $`x^2 \le y \le x + 2`$, and

```math
\text{Area} = \int_{-1}^{2} \int_{x^2}^{x+2} 1\,dy\,dx = \int_{-1}^{2} \big(x + 2 - x^2\big)\,dx = \frac{9}{2}
```

```math
\iint_D x\,dA = \int_{-1}^{2} \int_{x^2}^{x+2} x\,dy\,dx = \int_{-1}^{2} \big(x^2 + 2x - x^3\big)\,dx = \frac{9}{4}
```

The average value of a function over a region is its integral divided by the area, so the average of $`x`$ is $`\tfrac{9/4}{9/2} = \tfrac{1}{2}`$. This is the $`x`$-coordinate of the *centroid* of the region, the point on which a plate of that shape would balance.

Described by horizontal strips, the same region needs two pieces, because the left-hand boundary changes from the parabola to the line at the height $`y = 1`$. The choice of order is partly a matter of convenience.

#### Example 3: Reversing the order of integration

Evaluate $`\displaystyle \int_0^2 \int_{y/2}^{1} e^{x^2}\,dx\,dy`$.

As it stands the integral cannot be done, because $`e^{x^2}`$ has no elementary antiderivative. So read the region off the limits and describe it the other way. The limits say $`0 \le y \le 2`$ and $`\tfrac{y}{2} \le x \le 1`$: the triangle with vertices $`(0, 0)`$, $`(1, 0)`$ and $`(1, 2)`$, bounded by the line $`y = 2x`$. By vertical strips it is $`0 \le x \le 1`$, $`0 \le y \le 2x`$, and

```math
\int_0^1 \int_0^{2x} e^{x^2}\,dy\,dx = \int_0^1 2x\,e^{x^2}\,dx = \Big[e^{x^2}\Big]_0^1 = e - 1
```

Integrating in $`y`$ first supplied exactly the factor $`2x`$ that the substitution $`u = x^2`$ needs.

### Triple integrals

Everything extends to three variables. A **triple integral** $`\iiint_E f\,dV`$ adds up a quantity over a solid $`E`$, and it is computed as three single integrals, the limits of each depending only on the variables outside it. With $`f = 1`$ it gives the volume of $`E`$; with $`f`$ a density, the mass.

#### Example 4: The volume of a tetrahedron

Find the volume of the tetrahedron cut from the first octant by the plane $`x + y + z = 1`$.

For each point $`(x, y)`$ of the base, $`z`$ runs from $`0`$ up to the plane, $`z = 1 - x - y`$. The base is the triangle $`0 \le x \le 1`$, $`0 \le y \le 1 - x`$. So

```math
V = \int_0^1 \int_0^{1-x} \int_0^{1-x-y} dz\,dy\,dx = \int_0^1 \int_0^{1-x} (1 - x - y)\,dy\,dx = \int_0^1 \frac{(1 - x)^2}{2}\,dx = \frac{1}{6}
```

This agrees with Section 12.4: the tetrahedron with edges $`\mathbf{i}`$, $`\mathbf{j}`$, $`\mathbf{k}`$ has one sixth of the volume of the unit cube.

## 15.2 Polar, Cylindrical & Spherical Coordinates

Rectangular coordinates suit rectangles. A disk, a cylinder or a ball is awkward in them, and its integrals are full of square roots. Each of these shapes has a coordinate system of its own, in which it becomes a box with constant limits.

| Coordinate System | Transformation | Volume / Area Element | Typical Bounds |
|---|---|---|---|
| **Polar (2D)** | $`x = r\cos\theta,\ y = r\sin\theta`$ | $`dA = r\,dr\,d\theta`$ | $`r \ge 0,\ 0 \le \theta \le 2\pi`$ |
| **Cylindrical (3D)** | $`x = r\cos\theta,\ y = r\sin\theta,\ z = z`$ | $`dV = r\,dz\,dr\,d\theta`$ | $`r \ge 0,\ 0 \le \theta \le 2\pi`$ |
| **Spherical (3D)** | $`x = \rho\sin\phi\cos\theta,\ y = \rho\sin\phi\sin\theta,\ z = \rho\cos\phi`$ | $`dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta`$ | $`\rho \ge 0,\ 0 \le \phi \le \pi,\ 0 \le \theta \le 2\pi`$ |

The third column is the heart of the matter. Changing variables in a multiple integral is not just a substitution in the integrand: the element of area or volume changes too.

### Polar coordinates

![A small polar patch bounded by two circular arcs and two rays, with its sides labelled dr and r d-theta.](../../figures/c3-polar-element.svg)

*Figure. Why the extra r appears in polar integrals: the patch between r and r + dr, θ and θ + dθ is nearly a rectangle with sides dr and r dθ, so dA = r dr dθ. Patches farther out are bigger.*

A grid of circles and rays cuts the plane into patches that are not all the same size. The patch in the figure has one side of length $`dr`$ and another that is an arc of a circle of radius $`r`$, of length $`r\,d\theta`$. Its area is their product, and so

```math
\iint_D f(x, y)\,dA = \iint f(r\cos\theta,\ r\sin\theta)\;r\,dr\,d\theta
```

Forgetting the factor $`r`$ is the most common mistake in the subject. Use polar coordinates when the region is a disk, a ring or a wedge, or when the integrand involves $`x^2 + y^2`$, which becomes simply $`r^2`$.

#### Example 5: An integral over a quarter ring

Evaluate $`\displaystyle \iint_D xy\,dA`$, where $`D`$ is the part of the ring $`1 \le x^2 + y^2 \le 4`$ in the first quadrant.

In polar coordinates $`D`$ is the rectangle $`1 \le r \le 2`$, $`0 \le \theta \le \tfrac{\pi}{2}`$, and $`xy = r^2\cos\theta\sin\theta`$. So

```math
\iint_D xy\,dA = \int_0^{\pi/2} \int_1^2 r^2\cos\theta\sin\theta\;r\,dr\,d\theta = \left(\int_0^{\pi/2} \cos\theta\sin\theta\,d\theta\right)\left(\int_1^2 r^3\,dr\right) = \frac{1}{2}\cdot\frac{15}{4} = \frac{15}{8}
```

#### Example 6: The Gaussian integral

The function $`e^{-x^2}`$ has no elementary antiderivative, and yet the area under the whole bell curve can be found exactly, by a famous trick. Call that area $`I`$. Then

```math
I^2 = \left(\int_{-\infty}^{\infty} e^{-x^2}\,dx\right)\left(\int_{-\infty}^{\infty} e^{-y^2}\,dy\right) = \iint_{\mathbb{R}^2} e^{-(x^2 + y^2)}\,dA
```

and over the whole plane, polar coordinates turn this into an integral that *can* be done, because the factor $`r`$ is just what the substitution $`u = r^2`$ needs:

```math
I^2 = \int_0^{2\pi} \int_0^{\infty} e^{-r^2}\,r\,dr\,d\theta = 2\pi\left[-\tfrac{1}{2}e^{-r^2}\right]_0^{\infty} = \pi
```

Therefore $`\displaystyle \int_{-\infty}^{\infty} e^{-x^2}\,dx = \sqrt{\pi}`$. This is the integral behind the normal distribution of statistics.

### Cylindrical coordinates

Cylindrical coordinates are polar coordinates in the $`xy`$-plane with the height $`z`$ left alone, so the volume element is the polar area element times $`dz`$. They suit solids with an axis of symmetry: cylinders, cones, paraboloids. In them the cylinder $`x^2 + y^2 = a^2`$ is $`r = a`$, and the cone $`z = \sqrt{x^2 + y^2}`$ is $`z = r`$.

#### Example 7: The volume of a cone

Find the volume of the solid above the cone $`z = \sqrt{x^2 + y^2}`$ and below the plane $`z = 2`$.

The cone is $`z = r`$, and it meets the plane where $`r = 2`$. For each point of the disk $`r \le 2`$, the height runs from the cone up to the plane:

```math
V = \int_0^{2\pi} \int_0^2 \int_r^2 r\,dz\,dr\,d\theta = 2\pi \int_0^2 (2 - r)\,r\,dr = 2\pi\left(4 - \frac{8}{3}\right) = \frac{8\pi}{3}
```

The formula from geometry agrees: $`\tfrac{1}{3}\pi(2)^2(2) = \tfrac{8\pi}{3}`$.

### Spherical coordinates

A point in space can also be located by its distance $`\rho`$ from the origin and two angles: $`\phi`$, the angle down from the positive $`z`$-axis, and $`\theta`$, the same angle as in cylindrical coordinates. On the earth, $`\theta`$ is the longitude and $`\phi`$ is the angle measured from the north pole. In these coordinates a sphere about the origin is $`\rho = a`$, and a cone about the $`z`$-axis is $`\phi = \text{constant}`$.

The volume element is again a product of three sides. A small change $`d\rho`$ moves the point radially through $`d\rho`$. A change $`d\phi`$ moves it along a circle of radius $`\rho`$, through $`\rho\,d\phi`$. A change $`d\theta`$ moves it around a horizontal circle, whose radius is not $`\rho`$ but $`\rho\sin\phi`$, through $`\rho\sin\phi\,d\theta`$. Multiplying the three gives $`dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta`$.

Conventions differ between books. In this course $`\phi`$ is measured from the $`z`$-axis and runs from $`0`$ to $`\pi`$; many physics texts exchange the roles of the two letters.

#### Example 8: A ball, and the centroid of half of it

The volume of a ball of radius $`a`$ is

```math
V = \int_0^{2\pi} \int_0^{\pi} \int_0^a \rho^2\sin\phi\,d\rho\,d\phi\,d\theta = (2\pi)(2)\left(\frac{a^3}{3}\right) = \frac{4}{3}\pi a^3
```

the integral once again splitting into a product of three. For the upper half of the ball, $`0 \le \phi \le \tfrac{\pi}{2}`$, the integral of the height $`z = \rho\cos\phi`$ is

```math
\iiint z\,dV = \int_0^{2\pi} \int_0^{\pi/2} \int_0^a \rho\cos\phi\;\rho^2\sin\phi\,d\rho\,d\phi\,d\theta = (2\pi)\left(\frac{1}{2}\right)\left(\frac{a^4}{4}\right) = \frac{\pi a^4}{4}
```

Dividing by the volume $`\tfrac{2}{3}\pi a^3`$ of the half ball gives the average height $`\bar{z} = \tfrac{3}{8}a`$. A solid hemisphere balances at a point three eighths of the way up its axis.

## 15.3 General Change of Variables & the Jacobian Determinant

The factors $`r`$ and $`\rho^2\sin\phi`$ were found by drawing pictures. There is a formula that produces the correct factor for *any* change of variables, and it explains where those two came from.

> **Theorem (Change of variables).** Under a smooth one-to-one mapping $`(u, v) \mapsto (x(u, v), y(u, v))`$, the local area scaling factor is the absolute value of the **Jacobian determinant**:
>
> ```math
> J(u, v) = \frac{\partial(x, y)}{\partial(u, v)} = \begin{vmatrix} \dfrac{\partial x}{\partial u} & \dfrac{\partial x}{\partial v} \\[8pt] \dfrac{\partial y}{\partial u} & \dfrac{\partial y}{\partial v} \end{vmatrix}
> ```
>
> ```math
> \iint_R f(x, y)\,dx\,dy = \iint_S f\big(x(u, v), y(u, v)\big)\,\left|\frac{\partial(x, y)}{\partial(u, v)}\right|\,du\,dv
> ```

Here $`S`$ is the region of the $`uv`$-plane that the mapping carries onto $`R`$.

### Why a determinant

In one variable, the substitution $`x = g(u)`$ replaces $`dx`$ by $`g'(u)\,du`$: the derivative is the factor by which the mapping stretches short intervals. In two variables the mapping stretches small *areas*, and we need the factor.

Take a small rectangle in the $`uv`$-plane with sides $`du`$ and $`dv`$. The mapping carries it to a small, slightly curved patch of the $`xy`$-plane which is very nearly a parallelogram. Its two sides are the vectors $`\langle x_u, y_u \rangle\,du`$ and $`\langle x_v, y_v \rangle\,dv`$, the displacements caused by changing $`u`$ alone and $`v`$ alone. By Section 12.4 the area of a parallelogram is the length of the cross product of its sides, which for vectors in the plane is the absolute value of a $`2 \times 2`$ determinant:

```math
dA = \left|x_u\,y_v - x_v\,y_u\right|\,du\,dv = |J|\,du\,dv
```

The Jacobian determinant is the determinant of the derivative matrix of Chapter 14. For polar coordinates it was computed there, in Example 5 of Section 14.1:

```math
\frac{\partial(x, y)}{\partial(r, \theta)} = \begin{vmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{vmatrix} = r\cos^2\theta + r\sin^2\theta = r
```

which is the factor in $`dA = r\,dr\,d\theta`$. In three variables the Jacobian is a $`3 \times 3`$ determinant and gives the factor for volumes; for spherical coordinates it works out to $`\rho^2\sin\phi`$.

#### Example 9: A change of variables suggested by the region

Evaluate $`\displaystyle \iint_R (x + y)^2\,e^{x - y}\,dA`$, where $`R`$ is the square with vertices $`(0, 0)`$, $`(1, 1)`$, $`(2, 0)`$ and $`(1, -1)`$.

The sides of the square lie on the lines $`x + y = 0`$, $`x + y = 2`$, $`x - y = 0`$ and $`x - y = 2`$, and the integrand is built from the same two combinations. So let $`u = x + y`$ and $`v = x - y`$. Then $`R`$ becomes the square $`0 \le u \le 2`$, $`0 \le v \le 2`$ with sides parallel to the axes.

Solving for the old variables, $`x = \tfrac{1}{2}(u + v)`$ and $`y = \tfrac{1}{2}(u - v)`$, so

```math
\frac{\partial(x, y)}{\partial(u, v)} = \begin{vmatrix} \tfrac{1}{2} & \tfrac{1}{2} \\[4pt] \tfrac{1}{2} & -\tfrac{1}{2} \end{vmatrix} = -\frac{1}{2}, \qquad |J| = \frac{1}{2}
```

and the integral is

```math
\int_0^2 \int_0^2 u^2 e^{v}\cdot\frac{1}{2}\,du\,dv = \frac{1}{2}\left(\int_0^2 u^2\,du\right)\left(\int_0^2 e^v\,dv\right) = \frac{1}{2}\cdot\frac{8}{3}\cdot\big(e^2 - 1\big) = \frac{4(e^2 - 1)}{3}
```

The factor $`\tfrac{1}{2}`$ can be checked by eye: the square $`R`$ has side $`\sqrt{2}`$ and area $`2`$, while the square in the $`uv`$-plane has area $`4`$.

#### Example 10: The area of an ellipse

The mapping $`x = au`$, $`y = bv`$ carries the unit disk $`u^2 + v^2 \le 1`$ onto the region inside the ellipse $`\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1`$. Its Jacobian is the constant $`ab`$, so every area is multiplied by $`ab`$, and the area of the ellipse is $`ab`$ times the area of the unit disk: $`\pi ab`$.

Two remarks help in practice. It is often easier to compute the Jacobian of the inverse mapping, $`\dfrac{\partial(u, v)}{\partial(x, y)}`$, straight from the formulas for $`u`$ and $`v`$; the two Jacobians are reciprocals of each other. In Example 9 that determinant is $`(1)(-1) - (1)(1) = -2`$, the reciprocal of $`-\tfrac{1}{2}`$. And the absolute value matters: a negative Jacobian only means that the mapping reverses orientation, like a mirror, and area is never negative.

*(Compute symbolic Jacobians and visualize 3D integration solids in **Calculus III, Lab 3**.)*
