# Chapter 16: Vector Calculus, Field Theory & Differential Forms

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 16.1 Vector Fields, Line Integrals & Conservative Fields

The last chapter of the course brings its two halves together. Vectors and derivatives gave us fields; multiple integrals gave us ways to add things up over curves, surfaces and solids. The theorems that connect them, due to Green, Stokes and Gauss, are the Fundamental Theorem of Calculus in higher dimensions, and they are the mathematical language of fluid flow, gravity and electromagnetism.

### Vector fields

A **vector field** assigns a vector to each point of a region: $`\mathbf{F}(x, y, z) = \langle P, Q, R \rangle`$, where each component is a function of position. Some examples to keep in mind:

* the velocity of a fluid at each point of a river, or of the wind on a weather map;

* the force of gravity at each point of space;

* the gradient $`\nabla f`$ of any function, called a **gradient field**;

* the rotation field $`\mathbf{F} = \langle -y, x \rangle`$ in the plane, whose arrows circle the origin counterclockwise and grow longer with distance, like the velocity of a turntable.

### Integrating along a curve

For a vector field $`\mathbf{F} = \langle P, Q, R \rangle`$ along a smooth curve $`C: \mathbf{r}(t)`$ ($`a \le t \le b`$):

* **Scalar Line Integral:** $`\displaystyle \int_C f\,ds = \int_a^b f(\mathbf{r}(t))\,|\mathbf{r}'(t)|\,dt`$

* **Work (Vector Line Integral):** $`\displaystyle W = \int_C \mathbf{F} \cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t)\,dt`$

The first kind of line integral adds up a scalar quantity along a curve, weighting each piece by its length $`ds = |\mathbf{r}'(t)|\,dt`$, the arc-length element of Section 13.2. If $`f`$ is the density of a wire, the integral is its mass. With $`f = 1`$ it is the length of the curve.

The second kind adds up the part of a vector field that points *along* the curve. In Section 12.3 the work done by a constant force over a straight displacement was $`\mathbf{F} \cdot \mathbf{D}`$. Along a curved path through a varying field, cut the path into short displacements $`d\mathbf{r} = \mathbf{r}'(t)\,dt`$; the work on each is $`\mathbf{F} \cdot d\mathbf{r}`$, and the integral adds them up. Writing $`d\mathbf{r} = \langle dx, dy, dz \rangle`$ gives an alternative notation for the same integral:

```math
\int_C \mathbf{F} \cdot d\mathbf{r} = \int_C P\,dx + Q\,dy + R\,dz
```

Both kinds are evaluated the same way: substitute the parametrization and integrate in $`t`$. There is one difference between them. Reversing the direction of travel leaves $`\int_C f\,ds`$ unchanged but changes the sign of $`\int_C \mathbf{F} \cdot d\mathbf{r}`$, since work done against a force is negative.

#### Example 1: A scalar line integral

Evaluate $`\displaystyle \int_C y\,ds`$, where $`C`$ is the upper half of the unit circle.

Parametrize by $`\mathbf{r}(t) = \langle \cos t, \sin t \rangle`$, $`0 \le t \le \pi`$. Then $`|\mathbf{r}'(t)| = 1`$ and

```math
\int_C y\,ds = \int_0^{\pi} \sin t\,dt = 2
```

A wire bent into this half circle, with density equal to the height $`y`$, has mass $`2`$.

![A swirling vector field with a counter-clockwise circular path drawn through it.](../../figures/c3-vector-field.svg)

*Figure. The rotation field F = ⟨−y, x⟩ with a circle traversed counter-clockwise. The field is tangent to the path all the way round, so the work ∮ F·dr is as large as it can be: here 2π.*

#### Example 2: Work around a circle, and along two paths

For the rotation field $`\mathbf{F} = \langle -y, x \rangle`$ of the figure, find the work done around the unit circle, traversed once counterclockwise.

With $`\mathbf{r}(t) = \langle \cos t, \sin t \rangle`$, $`0 \le t \le 2\pi`$, the field along the path is $`\mathbf{F} = \langle -\sin t, \cos t \rangle`$ and $`\mathbf{r}'(t) = \langle -\sin t, \cos t \rangle`$. So

```math
\oint_C \mathbf{F} \cdot d\mathbf{r} = \int_0^{2\pi} \big(\sin^2 t + \cos^2 t\big)\,dt = 2\pi
```

The circle on the integral sign is a reminder that the path is closed.

Now go from $`(1, 0)`$ to $`(0, 1)`$ by two different routes. Along the quarter circle the same calculation gives $`\int_0^{\pi/2} 1\,dt = \tfrac{\pi}{2}`$. Along the straight segment $`\mathbf{r}(t) = \langle 1 - t,\ t \rangle`$, $`0 \le t \le 1`$, the field is $`\langle -t,\ 1 - t \rangle`$ and $`\mathbf{r}' = \langle -1, 1 \rangle`$, so

```math
\int_C \mathbf{F} \cdot d\mathbf{r} = \int_0^1 \big(t + (1 - t)\big)\,dt = 1
```

The two answers are different. For this field, the work depends on the path taken and not only on its endpoints.

### Conservative fields

For some fields the work does *not* depend on the path. They are the fields that are gradients.

> **Theorem (Fundamental Theorem for Line Integrals).** If $`\mathbf{F} = \nabla\phi`$ is conservative, then $`\displaystyle \int_C \nabla\phi \cdot d\mathbf{r} = \phi(\mathbf{r}(b)) - \phi(\mathbf{r}(a))`$ (path-independent, and $`\oint_C \mathbf{F}\cdot d\mathbf{r} = 0`$ on every closed loop).

A field of the form $`\nabla\phi`$ is called **conservative**, and $`\phi`$ is a **potential function** for it. The theorem is the Fundamental Theorem of Calculus applied along the curve: by the chain rule, $`\nabla\phi(\mathbf{r}(t)) \cdot \mathbf{r}'(t)`$ is the derivative of $`\phi(\mathbf{r}(t))`$, and integrating a derivative gives the change in the function. A hiker's net gain in altitude depends only on where the walk begins and ends.

Three properties of a field are therefore equivalent: it is a gradient; its line integrals are independent of path; its integral around every closed loop is zero. Gravity is such a field, and the name comes from physics: in a conservative force field, the total of kinetic and potential energy is conserved.

How can we tell whether a field is conservative, and find its potential? If $`\langle P, Q \rangle = \langle \phi_x, \phi_y \rangle`$, then by Clairaut's Theorem $`P_y = \phi_{xy} = \phi_{yx} = Q_x`$. So a conservative field in the plane must satisfy

```math
\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}
```

and on a region without holes this condition is also sufficient.

#### Example 3: Finding and using a potential

Show that $`\mathbf{F} = \langle 2xy,\ x^2 + 3y^2 \rangle`$ is conservative, find a potential, and evaluate $`\int_C \mathbf{F} \cdot d\mathbf{r}`$ along any path from $`(1, 1)`$ to $`(2, 3)`$.

*The test.* $`P_y = 2x`$ and $`Q_x = 2x`$ are equal, and the field is defined on the whole plane, so it is conservative.

*The potential.* We need $`\phi_x = 2xy`$ and $`\phi_y = x^2 + 3y^2`$. Integrating the first with respect to $`x`$ gives $`\phi = x^2y + g(y)`$, where the "constant" of integration may depend on $`y`$. Differentiating this with respect to $`y`$ and comparing with the second requirement, $`x^2 + g'(y) = x^2 + 3y^2`$, so $`g(y) = y^3`$. A potential is $`\phi(x, y) = x^2y + y^3`$.

*The integral.* No parametrization is needed:

```math
\int_C \mathbf{F} \cdot d\mathbf{r} = \phi(2, 3) - \phi(1, 1) = (12 + 27) - (1 + 1) = 37
```

The rotation field of Example 2 fails the test, since $`P_y = -1`$ and $`Q_x = 1`$, which is consistent with what we found: its work depends on the path, and around the circle it is not zero.

The warning about holes is serious. The field $`\left\langle \dfrac{-y}{x^2 + y^2},\ \dfrac{x}{x^2 + y^2} \right\rangle`$ satisfies $`P_y = Q_x`$ everywhere it is defined, yet its integral around the unit circle is $`2\pi`$. It is undefined at the origin, and that single missing point is enough.

## 16.2 Green's Theorem in the Plane

Green's Theorem relates a line integral around a closed curve to a double integral over the region inside it. It is the first of the three great theorems of the chapter.

> **Theorem (Green).** For a positively oriented simple closed curve $`C = \partial D`$ enclosing a simply connected planar region $`D`$:
>
> ```math
> \oint_C (P\,dx + Q\,dy) = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA
> ```

*Positively oriented* means counterclockwise: the region stays on your left as you walk around its boundary. The symbol $`\partial D`$ denotes the boundary of $`D`$.

### What the theorem says

The integrand $`Q_x - P_y`$ measures the tendency of the field to circulate around a point. It is the quantity that vanished for conservative fields, and for the rotation field $`\langle -y, x \rangle`$ it equals $`2`$ everywhere.

![A region D with its boundary curve oriented counter-clockwise and small counter-clockwise loops filling the interior.](../../figures/c3-greens.svg)

*Figure. Green's Theorem: the circulation around the boundary C equals the total of all the tiny circulations (the curl) inside D. Interior edges are traversed twice in opposite directions and cancel, leaving only the boundary.*

The figure is very nearly a proof. Divide $`D`$ into tiny cells. Around each cell the circulation is approximately $`(Q_x - P_y)\,\Delta A`$. Add the circulations of all the cells: every interior edge is shared by two cells and is traversed in opposite directions, so its contributions cancel. All that survives is the circulation around the outer boundary.

The theorem is useful in both directions: it can replace a troublesome line integral by a double integral, or a double integral by a line integral.

#### Example 4: The rotation field again

For $`\mathbf{F} = \langle -y, x \rangle`$, $`Q_x - P_y = 1 - (-1) = 2`$, so for any region $`D`$,

```math
\oint_C -y\,dx + x\,dy = \iint_D 2\,dA = 2\,(\text{area of } D)
```

For the unit disk this is $`2\pi`$, the value found directly in Example 2. Read the other way, the formula computes areas from boundary integrals:

```math
\text{Area of } D = \frac{1}{2}\oint_C x\,dy - y\,dx
```

For the ellipse $`x = a\cos t`$, $`y = b\sin t`$, the integrand is $`ab\cos^2 t\,dt + ab\sin^2 t\,dt = ab\,dt`$, so the area is $`\tfrac{1}{2}\int_0^{2\pi} ab\,dt = \pi ab`$, in agreement with Section 15.3. A mechanical instrument called a planimeter measures the area of a region on a map by tracing its boundary, and this formula is the reason it works.

#### Example 5: Green's Theorem checked on a triangle

Let $`C`$ be the triangle with vertices $`(0, 0)`$, $`(1, 0)`$ and $`(1, 2)`$, traversed in that order. Evaluate $`\displaystyle \oint_C xy\,dx + x^2\,dy`$ both ways.

*As a double integral.* Here $`P = xy`$ and $`Q = x^2`$, so $`Q_x - P_y = 2x - x = x`$. The triangle is $`0 \le x \le 1`$, $`0 \le y \le 2x`$:

```math
\iint_D x\,dA = \int_0^1 \int_0^{2x} x\,dy\,dx = \int_0^1 2x^2\,dx = \frac{2}{3}
```

*As a line integral.* The three sides must be done separately.

* Along the bottom, $`y = 0`$ and $`dy = 0`$, so the integrand vanishes: the contribution is $`0`$.

* Up the right-hand side, $`x = 1`$ and $`dx = 0`$, with $`y`$ running from $`0`$ to $`2`$: the contribution is $`\int_0^2 1\,dy = 2`$.

* Back along the hypotenuse, $`\mathbf{r}(t) = \langle 1 - t,\ 2 - 2t \rangle`$ for $`0 \le t \le 1`$, so $`dx = -dt`$ and $`dy = -2\,dt`$. Then $`xy\,dx + x^2\,dy = -2(1 - t)^2\,dt - 2(1 - t)^2\,dt`$, and the contribution is $`\int_0^1 -4(1 - t)^2\,dt = -\tfrac{4}{3}`$.

The total is $`0 + 2 - \tfrac{4}{3} = \tfrac{2}{3}`$, the same answer with three times the work.

Green's Theorem has a second form, obtained by applying it to the component of the field *across* the boundary instead of along it. With $`\mathbf{n}`$ the outward unit normal,

```math
\oint_C \mathbf{F} \cdot \mathbf{n}\,ds = \iint_D \left(\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y}\right)dA
```

The left side is the rate at which a fluid with velocity $`\mathbf{F}`$ flows out of $`D`$ across its boundary. The two forms of Green's Theorem become, in space, the two theorems of Section 16.4.

## 16.3 Curl, Divergence & Parametric Surface Flux

The two integrands of Green's Theorem are the two-dimensional shadows of two derivatives of a vector field in space.

```math
\operatorname{curl}\mathbf{F} = \nabla \times \mathbf{F} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \partial_x & \partial_y & \partial_z \\ P & Q & R \end{vmatrix}, \qquad \operatorname{div}\mathbf{F} = \nabla \cdot \mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}
```

* **Fundamental Vector Identities:** $`\nabla \times (\nabla f) = \mathbf{0}`$ and $`\nabla \cdot (\nabla \times \mathbf{F}) = 0`$.

### Curl and divergence

Both formulas are remembered by treating $`\nabla = \langle \partial_x, \partial_y, \partial_z \rangle`$ as if it were a vector: the curl is its cross product with $`\mathbf{F}`$ and the divergence is its dot product. Written out, the curl is

```math
\operatorname{curl}\mathbf{F} = \left\langle \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z},\ \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x},\ \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right\rangle
```

Its third component is the integrand $`Q_x - P_y`$ of Green's Theorem. Think of $`\mathbf{F}`$ as the velocity of a fluid.

* The **curl** is a vector that measures rotation. A small paddle wheel placed in the fluid spins fastest when its axis points along $`\operatorname{curl}\mathbf{F}`$, at a rate proportional to the length of that vector. For the rotation field $`\langle -y, x, 0 \rangle`$ the curl is $`\langle 0, 0, 2 \rangle`$: rotation about the vertical axis. A field whose curl is zero everywhere is called *irrotational*.

* The **divergence** is a scalar that measures expansion: the net rate at which fluid flows out of a small region, per unit volume. For the field $`\langle x, y, z \rangle`$, which points directly away from the origin, the divergence is $`1 + 1 + 1 = 3`$. Positive divergence marks a source, negative divergence a sink, and a field with zero divergence is called *incompressible*.

#### Example 6: A curl and a divergence

Find the curl and the divergence of $`\mathbf{F} = \langle xy,\ yz,\ zx \rangle`$.

With $`P = xy`$, $`Q = yz`$ and $`R = zx`$,

```math
\operatorname{curl}\mathbf{F} = \left\langle \frac{\partial(zx)}{\partial y} - \frac{\partial(yz)}{\partial z},\ \frac{\partial(xy)}{\partial z} - \frac{\partial(zx)}{\partial x},\ \frac{\partial(yz)}{\partial x} - \frac{\partial(xy)}{\partial y} \right\rangle = \langle -y,\ -z,\ -x \rangle
```

```math
\operatorname{div}\mathbf{F} = \frac{\partial(xy)}{\partial x} + \frac{\partial(yz)}{\partial y} + \frac{\partial(zx)}{\partial z} = y + z + x
```

The divergence of the curl is $`\dfrac{\partial(-y)}{\partial x} + \dfrac{\partial(-z)}{\partial y} + \dfrac{\partial(-x)}{\partial z} = 0`$, as the second identity above says it must be.

Both identities are consequences of the equality of mixed partial derivatives. The first component of $`\nabla \times (\nabla f)`$, for example, is $`f_{zy} - f_{yz} = 0`$. The first identity gives the test for conservative fields in space, extending the one in Section 16.1: a gradient field has zero curl, and on a region without holes a field with zero curl is a gradient.

### Parametric surfaces

A curve is described by one parameter. A surface needs two: $`\mathbf{r}(u, v) = \langle x(u, v),\ y(u, v),\ z(u, v) \rangle`$, as $`(u, v)`$ ranges over a region $`D`$ of the plane. The graph of a function is the special case $`\mathbf{r}(x, y) = \langle x,\ y,\ g(x, y) \rangle`$. The sphere of radius $`a`$ is parametrized by the two angles of spherical coordinates:

```math
\mathbf{r}(\phi, \theta) = \langle a\sin\phi\cos\theta,\ a\sin\phi\sin\theta,\ a\cos\phi \rangle, \qquad 0 \le \phi \le \pi, \quad 0 \le \theta \le 2\pi
```

The partial derivatives $`\mathbf{r}_u`$ and $`\mathbf{r}_v`$ are tangent to the surface, so their cross product $`\mathbf{r}_u \times \mathbf{r}_v`$ is normal to it. And by the argument of Section 15.3, a small rectangle $`du\,dv`$ in the parameter plane is carried to a small parallelogram on the surface with sides $`\mathbf{r}_u\,du`$ and $`\mathbf{r}_v\,dv`$, whose area is

```math
dS = |\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv
```

So the one vector $`\mathbf{r}_u \times \mathbf{r}_v`$ carries both pieces of information about a patch of surface: its direction is the normal, and its length is the area per unit of parameter area.

#### Example 7: The normal vector and area of a sphere

For the sphere, $`\mathbf{r}_\phi = \langle a\cos\phi\cos\theta,\ a\cos\phi\sin\theta,\ -a\sin\phi \rangle`$ and $`\mathbf{r}_\theta = \langle -a\sin\phi\sin\theta,\ a\sin\phi\cos\theta,\ 0 \rangle`$. Their cross product simplifies to

```math
\mathbf{r}_\phi \times \mathbf{r}_\theta = a^2\sin\phi\,\langle \sin\phi\cos\theta,\ \sin\phi\sin\theta,\ \cos\phi \rangle = a\sin\phi\;\mathbf{r}
```

It is a positive multiple of the position vector, so it points radially outward, as a normal to a sphere should. Its length is $`a^2\sin\phi`$, and the area of the sphere is

```math
\int_0^{2\pi} \int_0^{\pi} a^2\sin\phi\,d\phi\,d\theta = (2\pi)(2)\,a^2 = 4\pi a^2
```

### Flux

* **Surface Flux Integral:** For a parametric surface $`\mathbf{r}(u, v)`$ with normal $`\mathbf{r}_u \times \mathbf{r}_v`$:

```math
\iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D \mathbf{F}(\mathbf{r}(u, v)) \cdot (\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv
```

If $`\mathbf{F}`$ is the velocity of a fluid, the **flux** is the volume of fluid that crosses the surface per unit time. Only the component of the velocity *perpendicular* to the surface carries fluid through it, which is why the field is dotted with the normal. The flux through a patch is that normal component times the area of the patch, and both are contained in $`d\mathbf{S} = (\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv`$.

A surface has two sides, and the sign of the flux depends on which way the normal is taken to point. Choosing a side is called **orienting** the surface. For a closed surface the convention is outward. For a graph $`z = g(x, y)`$, the parametrization by $`x`$ and $`y`$ gives

```math
\mathbf{r}_x \times \mathbf{r}_y = \langle -g_x,\ -g_y,\ 1 \rangle
```

which points upward, since its last component is positive.

#### Example 8: Flux out of a sphere

Find the flux of $`\mathbf{F} = \langle x, y, z \rangle`$ outward through the sphere of radius $`a`$.

On the sphere the field is the position vector itself, $`\mathbf{F} = \mathbf{r}`$, and by Example 7 the normal is $`a\sin\phi\;\mathbf{r}`$. Since $`\mathbf{r} \cdot \mathbf{r} = a^2`$,

```math
\iint_S \mathbf{F} \cdot d\mathbf{S} = \int_0^{2\pi} \int_0^{\pi} a^3\sin\phi\,d\phi\,d\theta = 4\pi a^3
```

The answer is the speed $`a`$ of the outward flow at the surface times the area $`4\pi a^2`$.

#### Example 9: Flux through a graph

Find the upward flux of $`\mathbf{F} = \langle y, x, z \rangle`$ through the part of the paraboloid $`z = 1 - x^2 - y^2`$ that lies above the $`xy`$-plane.

Here $`g = 1 - x^2 - y^2`$, so the upward normal is $`\langle 2x,\ 2y,\ 1 \rangle`$, and on the surface

```math
\mathbf{F} \cdot \langle 2x,\ 2y,\ 1 \rangle = 2xy + 2xy + z = 4xy + 1 - x^2 - y^2
```

The surface lies above the unit disk. Over the disk the term $`4xy`$ integrates to zero by symmetry, and the rest is easy in polar coordinates:

```math
\iint_S \mathbf{F} \cdot d\mathbf{S} = \int_0^{2\pi} \int_0^1 (1 - r^2)\,r\,dr\,d\theta = 2\pi\left(\frac{1}{2} - \frac{1}{4}\right) = \frac{\pi}{2}
```

## 16.4 Stokes' Theorem & the Divergence Theorem (Gauss's Theorem)

Each form of Green's Theorem has a version in space. One relates a surface to the curve that bounds it; the other relates a solid to the surface that bounds it.

> **Theorem (Stokes and Gauss).**
>
> * **Stokes' Theorem** (circulation around boundary $`\partial S`$ equals surface flux of curl):
>
> ```math
> \oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_S (\nabla \times \mathbf{F}) \cdot d\mathbf{S}
> ```
>
> * **Divergence Theorem** (outward flux across closed surface $`\partial E`$ equals triple integral of divergence):
>
> ```math
> \iint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_E (\nabla \cdot \mathbf{F})\,dV
> ```

### Stokes' Theorem

Stokes' Theorem is Green's Theorem lifted off the plane onto a curved surface, and the picture is the same: the surface is tiled by small loops, the circulation around each is the normal component of the curl times its area, and the interior edges cancel.

The orientations of the surface and its boundary must match, by a right-hand rule: if the thumb of your right hand points along the chosen normal, your fingers curl in the direction in which the boundary is to be traversed. For a surface oriented upward, that is counterclockwise as seen from above.

A remarkable consequence is that the right-hand side depends only on the boundary curve. Two different surfaces with the same boundary, a soap film and a soap bubble on the same wire loop, have the same flux of curl through them. In practice this means we may replace a complicated surface by the simplest one with the same edge.

#### Example 10: Stokes' Theorem checked on a triangle

Let $`\mathbf{F} = \langle z, x, y \rangle`$, and let $`S`$ be the part of the plane $`x + y + z = 1`$ in the first octant, oriented upward. Its boundary is the triangle from $`(1, 0, 0)`$ to $`(0, 1, 0)`$ to $`(0, 0, 1)`$ and back. Evaluate both sides of Stokes' Theorem.

*The surface integral.* The curl is

```math
\nabla \times \mathbf{F} = \left\langle \frac{\partial y}{\partial y} - \frac{\partial x}{\partial z},\ \frac{\partial z}{\partial z} - \frac{\partial y}{\partial x},\ \frac{\partial x}{\partial x} - \frac{\partial z}{\partial y} \right\rangle = \langle 1, 1, 1 \rangle
```

The surface is the graph of $`g = 1 - x - y`$ over the triangle $`D`$ in the $`xy`$-plane with vertices $`(0, 0)`$, $`(1, 0)`$, $`(0, 1)`$, and its upward normal is $`\langle -g_x, -g_y, 1 \rangle = \langle 1, 1, 1 \rangle`$. So

```math
\iint_S (\nabla \times \mathbf{F}) \cdot d\mathbf{S} = \iint_D \langle 1, 1, 1 \rangle \cdot \langle 1, 1, 1 \rangle\,dA = 3\,(\text{area of } D) = \frac{3}{2}
```

*The line integral.* On the first side, $`\mathbf{r}(t) = \langle 1 - t,\ t,\ 0 \rangle`$ for $`0 \le t \le 1`$. There $`\mathbf{F} = \langle z, x, y \rangle = \langle 0,\ 1 - t,\ t \rangle`$ and $`\mathbf{r}' = \langle -1, 1, 0 \rangle`$, so $`\mathbf{F} \cdot \mathbf{r}' = 1 - t`$ and the integral is $`\tfrac{1}{2}`$. The field and the triangle are both unchanged when the coordinates are permuted cyclically, so the other two sides give $`\tfrac{1}{2}`$ each. The total is $`\tfrac{3}{2}`$, as it must be.

### The Divergence Theorem

The Divergence Theorem says that the total flow out through a closed surface equals the total of the sources inside. That is bookkeeping: divergence is the rate at which fluid is created at each point, and whatever is created inside has to leave through the boundary. The surface is oriented outward.

It is usually used to replace a flux integral, which may involve several pieces of surface, by a single triple integral.

#### Example 11: The flux out of a sphere, again

For $`\mathbf{F} = \langle x, y, z \rangle`$ the divergence is $`3`$, so the outward flux through the sphere of radius $`a`$ is

```math
\iiint_E 3\,dV = 3\cdot\frac{4}{3}\pi a^3 = 4\pi a^3
```

which is the value found in Example 8 with a good deal more effort.

#### Example 12: The Divergence Theorem checked on a cube

Find the outward flux of $`\mathbf{F} = \langle x^2,\ y^2,\ z^2 \rangle`$ through the surface of the unit cube $`0 \le x, y, z \le 1`$.

*As a triple integral.* The divergence is $`2x + 2y + 2z`$, and each of the three terms integrates to $`1`$ over the cube, for instance $`\int_0^1 \int_0^1 \int_0^1 2x\,dx\,dy\,dz = 1`$. The flux is $`3`$.

*As six surface integrals.* On the face $`x = 1`$ the outward normal is $`\mathbf{i}`$ and $`\mathbf{F} \cdot \mathbf{i} = x^2 = 1`$, so the flux through that face is its area, $`1`$. On the opposite face $`x = 0`$ the normal component is $`-x^2 = 0`$. The other two pairs of faces behave the same way, and the total is again $`3`$.

Two consequences are worth recording. Since $`\nabla \cdot (\nabla \times \mathbf{F}) = 0`$, the flux of any curl through any closed surface is zero. And in physics, the Divergence Theorem is what turns a statement about the field on a surface into a statement about what is inside it: **Gauss's law** says that the flux of the electric field out of a closed surface is proportional to the charge enclosed.

### One pattern

Every one of these theorems says the same kind of thing: the integral of a *derivative* of something over a region equals the integral of the thing itself over the *boundary* of the region.

| Theorem | Region | Its boundary | Derivative on the region |
|---|---|---|---|
| Fundamental Theorem of Calculus | interval | two endpoints | $`f'`$ |
| Fundamental Theorem for Line Integrals | curve | two endpoints | $`\nabla\phi`$ |
| Green's Theorem | plane region | closed curve | $`Q_x - P_y`$ |
| Stokes' Theorem | surface | closed curve | $`\nabla \times \mathbf{F}`$ |
| Divergence Theorem | solid | closed surface | $`\nabla \cdot \mathbf{F}`$ |

The epilogue makes this pattern precise.

---

## 16.5 Epilogue: Grand Unification via Differential Forms

Following Reyer Sjamaar's *Manifolds and Differential Forms* (supplementary reading), all five fundamental theorems of single- and multivariable calculus—FTC, Fundamental Theorem for Line Integrals, Green's Theorem, Stokes' Theorem, and Gauss's Divergence Theorem—are special cases of one equation on an $`n`$-dimensional oriented manifold $`\Omega`$ with boundary $`\partial\Omega`$:

```math
\int_{\partial\Omega} \omega = \int_{\Omega} d\omega
```

Here $`\omega`$ is a **differential form**, the kind of object that can be integrated: a function is a $`0`$-form, an expression $`P\,dx + Q\,dy + R\,dz`$ is a $`1`$-form, to be integrated along curves, and there are $`2`$-forms for surfaces and $`3`$-forms for solids. The operation $`d`$, the **exterior derivative**, turns a form into one of the next degree. All the differences between the five theorems lie in what $`d`$ becomes in each case.

* For a function $`f`$, the exterior derivative is the total differential of Chapter 14: $`df = f_x\,dx + f_y\,dy + f_z\,dz`$. With $`\Omega`$ a curve, the general equation is the Fundamental Theorem for Line Integrals, and with $`\Omega`$ an interval it is the Fundamental Theorem of Calculus.

* For a $`1`$-form in the plane, the rules of the calculus of forms ($`dx \wedge dx = 0`$ and $`dy \wedge dx = -dx \wedge dy`$) give

```math
d\big(P\,dx + Q\,dy\big) = \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dx \wedge dy
```

which is the integrand of Green's Theorem. For a $`1`$-form in space the same computation produces the three components of the curl, and the general equation is Stokes' Theorem.

* For a $`2`$-form in space, the exterior derivative produces the divergence, and the general equation is the Divergence Theorem.

Gradient, curl and divergence are thus three faces of one operation.

Moreover, the two vector identities $`\operatorname{curl}(\nabla f) = \mathbf{0}`$ and $`\operatorname{div}(\operatorname{curl}\mathbf{F}) = 0`$ collapse into the single exterior-calculus identity **$`d^2 = 0`$** (the boundary of a boundary is empty). *(Explore Green's, Stokes', and Gauss's Theorems computationally in **Calculus III, Labs 4 & 5**.)*

The parenthetical remark is geometric, and it is the same fact seen from the other side. The boundary of a solid ball is a sphere, and a sphere has no edge; the boundary of a disk is a circle, and a circle has no endpoints. Apply the general equation twice: the integral of $`d(d\omega)`$ over $`\Omega`$ equals the integral of $`\omega`$ over the boundary of the boundary of $`\Omega`$, and there is nothing there to integrate over. The course that began with the slope of a tangent line ends with a single equation.
