# Chapter 14: Partial Derivatives, Gradients & Multivariable Optimization

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 14.1 Partial Derivatives, Tangent Planes & the Chain Rule

Most quantities depend on more than one thing. The temperature in a room depends on where you stand; the pressure of a gas on its volume and its temperature; the cost of a product on the prices of everything that goes into it. This chapter extends the derivative to functions of several variables.

### Functions of several variables

A function $`z = f(x, y)`$ assigns a number to each point of a region of the plane. There are two standard ways to picture it.

* Its **graph** is the surface $`z = f(x, y)`$ in space: the height above the point $`(x, y)`$ is the value of the function there. The graph of $`f(x, y) = x^2 + y^2`$ is a paraboloid, a bowl.

* Its **level curves** are the curves $`f(x, y) = c`$ in the plane along which the function is constant. They are the contour lines of a topographic map: closely spaced where the surface is steep, far apart where it is nearly flat.

A function of three variables has no graph that we can draw, but it has **level surfaces** $`f(x, y, z) = c`$.

Limits are more delicate than in one variable, because a point of the plane can be approached from infinitely many directions and not just from the left and the right. For the limit to exist, every path of approach must give the same value. The function $`\dfrac{xy}{x^2 + y^2}`$ has no limit at the origin: along the $`x`$-axis it is constantly $`0`$, while along the line $`y = x`$ it is constantly $`\tfrac{1}{2}`$.

### Partial derivatives

* **Partial Derivatives:** $`f_x = \frac{\partial f}{\partial x}`$ differentiates with respect to $`x`$ holding other variables constant. By **Clairaut's Theorem**, if mixed partials are continuous, $`f_{xy} = f_{yx}`$.

The idea is to change one variable at a time. Freeze $`y`$ at the value $`y_0`$; what is left is a function of $`x`$ alone, and its ordinary derivative is the partial derivative:

```math
f_x(x_0, y_0) = \lim_{h \to 0} \frac{f(x_0 + h,\ y_0) - f(x_0,\ y_0)}{h}
```

Geometrically, the plane $`y = y_0`$ slices the surface in a curve, and $`f_x`$ is the slope of that curve: the steepness of the surface for someone walking due east. In the same way $`f_y`$ is the slope for someone walking due north. To compute a partial derivative, use the rules of Calculus I and treat the other variables as constants.

Differentiating again gives four second partial derivatives, $`f_{xx}`$, $`f_{yy}`$ and the two mixed ones. The notation $`f_{xy}`$ means "first $`x`$, then $`y`$". Clairaut's Theorem says that for any function we are likely to meet, the order does not matter.

#### Example 1: First and second partial derivatives

Find all the first and second partial derivatives of $`f(x, y) = x^2y^3 + \sin(xy)`$.

Treating $`y`$ as a constant, and then $`x`$:

```math
f_x = 2xy^3 + y\cos(xy), \qquad f_y = 3x^2y^2 + x\cos(xy)
```

Differentiating each of these once more:

```math
f_{xx} = 2y^3 - y^2\sin(xy), \qquad f_{yy} = 6x^2y - x^2\sin(xy)
```

```math
f_{xy} = \frac{\partial}{\partial y}\big(2xy^3 + y\cos(xy)\big) = 6xy^2 + \cos(xy) - xy\sin(xy)
```

```math
f_{yx} = \frac{\partial}{\partial x}\big(3x^2y^2 + x\cos(xy)\big) = 6xy^2 + \cos(xy) - xy\sin(xy)
```

The two mixed partials agree, as Clairaut's Theorem promises, although they were reached by different routes.

### The tangent plane and linearization

* **Tangent Plane & Linearization** to $`z = f(x, y)`$ at $`(x_0, y_0, z_0)`$:

```math
L(x, y) = f(x_0, y_0) + f_x(x_0, y_0)(x - x_0) + f_y(x_0, y_0)(y - y_0)
```

In Calculus I, the tangent line is the line that best fits a curve near a point. For a surface, the corresponding object is the **tangent plane**. It is the plane through the point that has the same slope as the surface in the $`x`$-direction and in the $`y`$-direction, and those two requirements give the formula above: $`z = L(x, y)`$ is a plane, it has the right height at $`(x_0, y_0)`$, and its slopes in the two directions are $`f_x`$ and $`f_y`$.

The function $`L`$ is the **linearization** of $`f`$. Near the point, $`f(x, y) \approx L(x, y)`$, and the approximation is good when $`f`$ is *differentiable* there, which is guaranteed whenever $`f_x`$ and $`f_y`$ are continuous. Written with small changes $`dx = x - x_0`$ and $`dy = y - y_0`$, it becomes the **total differential**

```math
dz = f_x\,dx + f_y\,dy
```

which says that the change in $`f`$ is, to first order, the sum of the changes caused by each variable separately.

#### Example 2: A tangent plane

Find the tangent plane to the paraboloid $`z = x^2 + 3y^2`$ at the point $`(1, 1, 4)`$.

Here $`f_x = 2x`$ and $`f_y = 6y`$, so $`f_x(1, 1) = 2`$ and $`f_y(1, 1) = 6`$. The tangent plane is

```math
z = 4 + 2(x - 1) + 6(y - 1), \qquad \text{that is,} \qquad z = 2x + 6y - 4
```

#### Example 3: An approximation

The legs of a right triangle are measured as $`3.02`$ and $`3.97`$. Estimate the hypotenuse without a calculator.

The hypotenuse is $`f(x, y) = \sqrt{x^2 + y^2}`$, and the convenient nearby point is $`(3, 4)`$, where $`f = 5`$. The partial derivatives are

```math
f_x = \frac{x}{\sqrt{x^2 + y^2}}, \qquad f_y = \frac{y}{\sqrt{x^2 + y^2}}, \qquad \text{so} \qquad f_x(3, 4) = \frac{3}{5}, \quad f_y(3, 4) = \frac{4}{5}
```

With $`dx = 0.02`$ and $`dy = -0.03`$,

```math
f(3.02,\ 3.97) \approx 5 + \tfrac{3}{5}(0.02) + \tfrac{4}{5}(-0.03) = 5 + 0.012 - 0.024 = 4.988
```

The true value is $`4.98812\ldots`$, so the estimate is off by only about $`0.0001`$.

### The chain rule

Suppose $`z = f(x, y)`$, and $`x`$ and $`y`$ are themselves functions of $`t`$: a hiker's altitude depends on position, and position depends on time. Then $`z`$ is a function of $`t`$, and its derivative collects one term for each route by which $`t`$ influences $`z`$:

```math
\frac{dz}{dt} = \frac{\partial f}{\partial x}\,\frac{dx}{dt} + \frac{\partial f}{\partial y}\,\frac{dy}{dt}
```

This is the total differential $`dz = f_x\,dx + f_y\,dy`$ divided by $`dt`$. If $`x`$ and $`y`$ depend on two variables $`s`$ and $`t`$, the same formula holds for each of them, with partial derivatives in place of ordinary ones: $`z_s = f_x\,x_s + f_y\,y_s`$ and $`z_t = f_x\,x_t + f_y\,y_t`$.

#### Example 4: The chain rule along a curve

Let $`z = x^2y`$ with $`x = \cos t`$ and $`y = \sin t`$. Find $`dz/dt`$.

```math
\frac{dz}{dt} = (2xy)(-\sin t) + (x^2)(\cos t) = -2\cos t\,\sin^2 t + \cos^3 t
```

The answer can be checked by substituting first: $`z = \cos^2 t\,\sin t`$, and the product rule gives the same expression. At $`t = 0`$ the rate of change is $`1`$.

* **Matrix Chain Rule (Jacobians):** For $`\mathbf{h} = \mathbf{f} \circ \mathbf{g}`$, $`D(\mathbf{f} \circ \mathbf{g}) = D\mathbf{f}(\mathbf{g})\cdot D\mathbf{g}`$.

All the versions of the chain rule are one statement about matrices. The **derivative matrix** (or *Jacobian matrix*) $`D\mathbf{f}`$ of a function with several inputs and several outputs has one row for each output and one column for each input, and its entries are the partial derivatives. The chain rule says that the derivative matrix of a composition is the *product* of the derivative matrices, exactly as $`(f \circ g)' = f'(g)\,g'`$ in one variable.

#### Example 5: The chain rule as a matrix product

Let $`f(x, y) = x^2 + y^2`$, and let $`\mathbf{g}(r, \theta) = (r\cos\theta,\ r\sin\theta)`$ be the change to polar coordinates. Then

```math
Df = \begin{bmatrix} 2x & 2y \end{bmatrix}, \qquad D\mathbf{g} = \begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix}
```

and the product is

```math
Df \cdot D\mathbf{g} = \begin{bmatrix} 2x\cos\theta + 2y\sin\theta & \ -2xr\sin\theta + 2yr\cos\theta \end{bmatrix} = \begin{bmatrix} 2r & 0 \end{bmatrix}
```

after substituting $`x = r\cos\theta`$ and $`y = r\sin\theta`$. That is correct: the composition is $`h(r, \theta) = r^2`$, with $`h_r = 2r`$ and $`h_\theta = 0`$. The determinant of $`D\mathbf{g}`$, which is $`r`$, will be the star of Chapter 15.

### Implicit differentiation

The chain rule also settles implicit differentiation once and for all. If an equation $`F(x, y, z) = 0`$ defines $`z`$ as a function of $`x`$ and $`y`$, differentiating it with respect to $`x`$ gives $`F_x + F_z\,z_x = 0`$, and similarly for $`y`$. So

```math
\frac{\partial z}{\partial x} = -\frac{F_x}{F_z}, \qquad \frac{\partial z}{\partial y} = -\frac{F_y}{F_z}
```

On the sphere $`x^2 + y^2 + z^2 = 14`$, for example, $`z_x = -\dfrac{x}{z}`$ and $`z_y = -\dfrac{y}{z}`$; at the point $`(1, 2, 3)`$ these are $`-\tfrac{1}{3}`$ and $`-\tfrac{2}{3}`$.

## 14.2 Gradient Vector & Directional Derivatives

The partial derivatives give the rate of change of a function in two special directions, east and north. What is the rate of change in any other direction? And in which direction does the function increase fastest? One vector answers both questions.

```math
\nabla f(x, y, z) = \left\langle \frac{\partial f}{\partial x},\ \frac{\partial f}{\partial y},\ \frac{\partial f}{\partial z} \right\rangle, \qquad D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u} = |\nabla f|\cos\theta \quad (|\mathbf{u}| = 1)
```

* $`\nabla f`$ points in the direction of **steepest ascent** (max rate $`= |\nabla f|`$) and is **orthogonal to level curves/surfaces** $`f = c`$.

### The directional derivative

The **gradient** $`\nabla f`$ ("del $`f`$") is the vector of partial derivatives. For a function of two variables it has two components, $`\nabla f = \langle f_x, f_y \rangle`$.

The **directional derivative** $`D_{\mathbf{u}} f`$ at a point is the rate of change of $`f`$ per unit distance as we leave the point in the direction of the unit vector $`\mathbf{u}`$. It is the derivative at $`t = 0`$ of $`f`$ along the straight path $`\mathbf{r}(t) = \mathbf{r}_0 + t\mathbf{u}`$, and the chain rule evaluates it at once:

```math
D_{\mathbf{u}} f = f_x\,u_1 + f_y\,u_2 + f_z\,u_3 = \nabla f \cdot \mathbf{u}
```

So the gradient contains the rates of change in *all* directions. The direction must be given as a unit vector; a direction specified by some other vector $`\mathbf{v}`$ has to be divided by $`|\mathbf{v}|`$ first.

### What the gradient means

Write the dot product as $`D_{\mathbf{u}} f = |\nabla f|\cos\theta`$, where $`\theta`$ is the angle between $`\mathbf{u}`$ and the gradient. Everything follows from how $`\cos\theta`$ behaves.

* The rate of change is greatest when $`\theta = 0`$: **the gradient points in the direction of steepest ascent, and its length is the steepest rate.**

* The rate of change is most negative, $`-|\nabla f|`$, in the opposite direction, the direction of steepest descent.

* The rate of change is zero at right angles to the gradient. But the directions in which $`f`$ does not change are the directions *along the level curve*. So **the gradient is perpendicular to the level curve** (or level surface) through the point.

The last fact has a direct proof. If $`\mathbf{r}(t)`$ is any curve lying in the level set $`f = c`$, then $`f(\mathbf{r}(t)) = c`$ for all $`t`$, and differentiating by the chain rule gives $`\nabla f \cdot \mathbf{r}'(t) = 0`$.

![Elliptical level curves of a function of two variables with gradient arrows crossing them at right angles.](../../figures/c3-gradient.svg)

*Figure. Level curves of f(x, y) = x² + 2y² with gradient vectors. The gradient is everywhere perpendicular to the level curve through its foot and points uphill; where the level curves crowd together it is long.*

#### Example 6: Rates of change on a hillside

For $`f(x, y) = x^2 + 2y^2`$, the function in the figure, find at the point $`(2, 1)`$: the rate of change in the direction of $`\mathbf{v} = \langle 3, 4 \rangle`$; the direction and rate of steepest ascent; and a direction in which $`f`$ is not changing.

The gradient is $`\nabla f = \langle 2x, 4y \rangle`$, so $`\nabla f(2, 1) = \langle 4, 4 \rangle`$.

*In the direction of $`\mathbf{v}`$.* The unit vector is $`\mathbf{u} = \langle \tfrac{3}{5}, \tfrac{4}{5} \rangle`$, and

```math
D_{\mathbf{u}} f = \langle 4, 4 \rangle \cdot \left\langle \tfrac{3}{5}, \tfrac{4}{5} \right\rangle = \frac{12}{5} + \frac{16}{5} = \frac{28}{5}
```

*Steepest ascent.* The direction is that of the gradient, $`\langle 1, 1 \rangle/\sqrt{2}`$, and the rate is $`|\nabla f| = \sqrt{32} = 4\sqrt{2} \approx 5.66`$, a little more than the $`5.6`$ just found.

*No change.* The directions perpendicular to the gradient are $`\pm\langle 1, -1 \rangle/\sqrt{2}`$. They are tangent to the level curve $`x^2 + 2y^2 = 6`$ through the point, whose slope there is $`-1`$ by implicit differentiation.

### Tangent planes to level surfaces

For a function of three variables, the gradient at a point is perpendicular to the level surface $`F(x, y, z) = c`$ through that point. That makes $`\nabla F`$ a normal vector to the surface, and by Section 12.5 the tangent plane at $`(x_0, y_0, z_0)`$ is

```math
F_x\,(x - x_0) + F_y\,(y - y_0) + F_z\,(z - z_0) = 0
```

with the partial derivatives evaluated at the point. The tangent plane of Section 14.1 is a special case: the graph $`z = f(x, y)`$ is the level surface $`f(x, y) - z = 0`$, whose gradient is $`\langle f_x, f_y, -1 \rangle`$.

#### Example 7: The tangent plane to a level surface

Find the tangent plane and the normal line to the surface $`xyz = 6`$ at the point $`(1, 2, 3)`$.

With $`F = xyz`$, the gradient is $`\nabla F = \langle yz,\ xz,\ xy \rangle`$, and at the point it is $`\langle 6, 3, 2 \rangle`$. The tangent plane is

```math
6(x - 1) + 3(y - 2) + 2(z - 3) = 0, \qquad \text{that is,} \qquad 6x + 3y + 2z = 18
```

The normal line passes through the point in the direction of the gradient: $`\mathbf{r}(t) = \langle 1 + 6t,\ 2 + 3t,\ 3 + 2t \rangle`$.

## 14.3 Unconstrained Optimization (Second Derivative / Hessian Test)

Where is a function of two variables largest or smallest? As in one variable, the search begins where the derivative vanishes. At the top of a hill, at the bottom of a valley, the tangent plane is horizontal, so both partial derivatives are zero: $`\nabla f = \mathbf{0}`$. Such a point is a **critical point**.

A critical point need not be a maximum or a minimum. The new possibility in two variables is the **saddle point**, like a mountain pass: the surface rises in some directions and falls in others. To tell the three cases apart we look at second derivatives.

> **Theorem (Second derivative test).** At a critical point $`(x_0, y_0)`$ where $`\nabla f = \mathbf{0}`$, let $`D = \det(H) = f_{xx}f_{yy} - (f_{xy})^2`$:
>
> 1. $`D \gt 0`$ and $`f_{xx} \gt 0 \implies`$ **Local Minimum**
>
> 2. $`D \gt 0`$ and $`f_{xx} \lt 0 \implies`$ **Local Maximum**
>
> 3. $`D \lt 0 \implies`$ **Saddle Point**
>
> 4. $`D = 0 \implies`$ Inconclusive

Here $`H`$ is the **Hessian matrix** of second partial derivatives, with rows $`(f_{xx},\ f_{xy})`$ and $`(f_{xy},\ f_{yy})`$.

### Why the test works

Near a critical point the first-order terms vanish, and the function is approximated by its second-order terms. For a small step $`(h, k)`$ away from the point,

```math
f(x_0 + h,\ y_0 + k) - f(x_0, y_0) \approx \tfrac{1}{2}\big(f_{xx}\,h^2 + 2f_{xy}\,hk + f_{yy}\,k^2\big)
```

Completing the square shows when this is positive for every step:

```math
f_{xx}\,h^2 + 2f_{xy}\,hk + f_{yy}\,k^2 = f_{xx}\left(h + \frac{f_{xy}}{f_{xx}}\,k\right)^2 + \frac{D}{f_{xx}}\,k^2
```

If $`D \gt 0`$ and $`f_{xx} \gt 0`$, both terms are positive: the function increases in every direction, and the point is a minimum. If $`D \gt 0`$ and $`f_{xx} \lt 0`$, both are negative, a maximum. If $`D \lt 0`$ the two terms have opposite signs, so the function goes up in some directions and down in others, a saddle. In the language of linear algebra, the test asks whether the Hessian matrix is positive definite, negative definite or indefinite.

When $`D = 0`$ the second-order terms do not decide the matter. The functions $`x^4 + y^4`$, $`-x^4 - y^4`$ and $`x^3 + y^3`$ all have a critical point at the origin with $`D = 0`$; the first has a minimum there, the second a maximum, and the third neither.

#### Example 8: Four critical points

Find and classify the critical points of $`f(x, y) = x^3 + 3xy^2 - 15x - 12y`$.

*Step 1: the critical points.* Set both partial derivatives to zero:

```math
f_x = 3x^2 + 3y^2 - 15 = 0, \qquad f_y = 6xy - 12 = 0
```

That is, $`x^2 + y^2 = 5`$ and $`xy = 2`$. Then $`(x + y)^2 = 5 + 4 = 9`$ and $`(x - y)^2 = 5 - 4 = 1`$, so $`x + y = \pm 3`$ and $`x - y = \pm 1`$. The four combinations give the four critical points $`(2, 1)`$, $`(1, 2)`$, $`(-1, -2)`$ and $`(-2, -1)`$.

*Step 2: the test.* The second derivatives are $`f_{xx} = 6x`$, $`f_{yy} = 6x`$ and $`f_{xy} = 6y`$, so $`D = 36x^2 - 36y^2`$.

| Critical point | $`D`$ | $`f_{xx}`$ | Conclusion | Value of $`f`$ |
| :-: | :-: | :-: |---| :-: |
| $`(2, 1)`$ | $`108`$ | $`12`$ | local minimum | $`-28`$ |
| $`(-2, -1)`$ | $`108`$ | $`-12`$ | local maximum | $`28`$ |
| $`(1, 2)`$ | $`-108`$ | | saddle point | $`-26`$ |
| $`(-1, -2)`$ | $`-108`$ | | saddle point | $`26`$ |

#### Example 9: The cheapest box

An open-topped rectangular box is to hold $`32`$ cubic feet. What dimensions use the least material?

Let the base be $`x`$ by $`y`$ and the height $`z`$. The material is the area of the base and four sides, $`xy + 2xz + 2yz`$, and the volume condition $`xyz = 32`$ lets us eliminate $`z = \dfrac{32}{xy}`$:

```math
S(x, y) = xy + \frac{64}{y} + \frac{64}{x}
```

Set the partial derivatives to zero:

```math
S_x = y - \frac{64}{x^2} = 0, \qquad S_y = x - \frac{64}{y^2} = 0
```

The first gives $`y = 64/x^2`$; substituting into the second gives $`x = x^4/64`$, so $`x^3 = 64`$ and $`x = 4`$. Then $`y = 4`$ and $`z = 2`$: a square base, with a height half its side. The area is $`16 + 16 + 16 = 48`$ square feet.

The test confirms that this is a minimum. At $`(4, 4)`$, $`S_{xx} = \dfrac{128}{x^3} = 2`$, $`S_{yy} = 2`$ and $`S_{xy} = 1`$, so $`D = 4 - 1 = 3 \gt 0`$ with $`S_{xx} \gt 0`$.

### Absolute extrema on a closed region

The second derivative test is local. To find the largest and smallest values of a continuous function on a closed and bounded region, which always exist, compare its values at the critical points inside the region with its extreme values *on the boundary*.

For $`f(x, y) = x^2 + y^2 - 2x`$ on the disk $`x^2 + y^2 \le 4`$, the only critical point is $`(1, 0)`$, where $`f = -1`$. On the boundary circle $`x^2 + y^2 = 4`$ the function reduces to $`4 - 2x`$ with $`-2 \le x \le 2`$, which ranges from $`0`$ at $`(2, 0)`$ to $`8`$ at $`(-2, 0)`$. So the absolute minimum is $`-1`$, in the interior, and the absolute maximum is $`8`$, on the boundary.

## 14.4 Constrained Optimization (Lagrange Multipliers)

In the box problem the constraint $`xyz = 32`$ could be solved for one variable. Often that is impossible or unpleasant. The method of Lagrange multipliers handles a constraint without solving it.

> **Theorem (Lagrange multipliers).** To extremize $`f(x, y, z)`$ subject to $`g(x, y, z) = k`$, solve the system:
>
> ```math
> \nabla f(x, y, z) = \lambda\,\nabla g(x, y, z) \qquad \text{and} \qquad g(x, y, z) = k
> ```

The number $`\lambda`$ is the **Lagrange multiplier**. The largest and smallest values of $`f`$ on the constraint set are found among the solutions.

### Why the gradients must be parallel

Picture the constraint $`g = k`$ as a curve, and the level curves of $`f`$ drawn across it. Walk along the constraint curve. Wherever it *crosses* a level curve of $`f`$, the value of $`f`$ is increasing or decreasing, so that point is not an extremum. At an extremum the constraint curve can only *touch* a level curve of $`f`$, tangentially. Two curves that are tangent have the same normal direction, and the normals are the gradients. So $`\nabla f`$ and $`\nabla g`$ are parallel, and one is a multiple of the other.

![A circle with parallel level lines of x + y; one line is tangent to the circle, and the two gradient vectors at the point of tangency are parallel.](../../figures/c3-lagrange.svg)

*Figure. Lagrange multipliers in one picture: to make f = x + y as large as possible on the circle, slide the level line f = c outward until it last touches. At that tangency ∇f and ∇g point the same way.*

#### Example 10: The problem in the picture

Find the largest and smallest values of $`f(x, y) = x + y`$ on the circle $`x^2 + y^2 = 1`$.

With $`g = x^2 + y^2`$, the equation $`\nabla f = \lambda\nabla g`$ reads $`\langle 1, 1 \rangle = \lambda\langle 2x, 2y \rangle`$, so

```math
1 = 2\lambda x, \qquad 1 = 2\lambda y, \qquad x^2 + y^2 = 1
```

The first two equations give $`x = y`$, and then the constraint gives $`2x^2 = 1`$. The two solutions are $`\left(\tfrac{1}{\sqrt{2}}, \tfrac{1}{\sqrt{2}}\right)`$, where $`f = \sqrt{2}`$ is the maximum, and $`\left(-\tfrac{1}{\sqrt{2}}, -\tfrac{1}{\sqrt{2}}\right)`$, where $`f = -\sqrt{2}`$ is the minimum.

#### Example 11: The point of a plane closest to the origin

Find the point of the plane $`x + 2y + 2z = 9`$ that is closest to the origin.

Minimizing the distance is the same as minimizing its square, which avoids a square root. So minimize $`f = x^2 + y^2 + z^2`$ subject to $`g = x + 2y + 2z = 9`$:

```math
\langle 2x,\ 2y,\ 2z \rangle = \lambda\,\langle 1, 2, 2 \rangle \qquad \text{gives} \qquad x = \frac{\lambda}{2}, \quad y = \lambda, \quad z = \lambda
```

Substituting into the constraint, $`\tfrac{\lambda}{2} + 2\lambda + 2\lambda = 9`$, so $`\lambda = 2`$ and the point is $`(1, 2, 2)`$, at distance $`\sqrt{1 + 4 + 4} = 3`$.

The answer agrees with the distance formula of Section 12.5, $`\dfrac{|0 - 9|}{\sqrt{1 + 4 + 4}} = 3`$, and it makes geometric sense: the closest point is reached by leaving the origin along the normal direction $`\langle 1, 2, 2 \rangle`$ of the plane.

#### Example 12: A system with cases

Find the extreme values of $`f(x, y) = x^2y`$ on the circle $`x^2 + y^2 = 3`$.

The equations are

```math
2xy = 2\lambda x, \qquad x^2 = 2\lambda y, \qquad x^2 + y^2 = 3
```

The first equation is $`2x(y - \lambda) = 0`$, so either $`x = 0`$ or $`\lambda = y`$. It would be a mistake to divide by $`x`$ and lose the first case.

*If $`x = 0`$:* the constraint gives $`y = \pm\sqrt{3}`$, and $`f = 0`$ at both points.

*If $`\lambda = y`$:* the second equation becomes $`x^2 = 2y^2`$, and the constraint becomes $`3y^2 = 3`$. So $`y = \pm 1`$ and $`x = \pm\sqrt{2}`$, where $`f = 2y = \pm 2`$.

Comparing the values, the maximum is $`2`$, at $`(\pm\sqrt{2},\ 1)`$, and the minimum is $`-2`$, at $`(\pm\sqrt{2},\ -1)`$.

Two practical remarks. The system $`\nabla f = \lambda\nabla g`$ is usually nonlinear, and there is no routine for solving it; the usual plan is to eliminate $`\lambda`$ and watch for cases, as here. And $`\lambda`$ is more than a device: it is the rate at which the optimal value of $`f`$ changes when the constraint level $`k`$ is changed, which is why economists call it a *shadow price*.

---

## 14.5 Special Supplement: Multi-Layer Refraction (Snell's Law from Fermat's Principle)

A straw in a glass of water looks bent at the surface, because light changes direction when it passes from one medium into another. The law that governs the bending can be derived from a single optimization principle.

### Two layers

Light travels at speed $`v_1`$ above a horizontal interface and at speed $`v_2`$ below it. It starts at a point at height $`a`$ above the interface and ends at a point at depth $`b`$ below it, a horizontal distance $`d`$ away. If it crosses the interface at horizontal distance $`x`$ from the starting point, the travel time is

```math
T(x) = \frac{\sqrt{x^2 + a^2}}{v_1} + \frac{\sqrt{(d - x)^2 + b^2}}{v_2}
```

Fermat's principle says that the light takes the path of least time. Setting $`T'(x) = 0`$,

```math
\frac{x}{v_1\sqrt{x^2 + a^2}} = \frac{d - x}{v_2\sqrt{(d - x)^2 + b^2}}
```

Each side is a sine. If $`\theta_1`$ and $`\theta_2`$ are the angles that the two segments of the path make with the vertical, the equation says $`\dfrac{\sin\theta_1}{v_1} = \dfrac{\sin\theta_2}{v_2}`$. The path is not straight: the light travels farther in the fast medium in order to shorten its trip through the slow one, as a lifeguard runs along the beach before entering the water.

### Many layers

**Fermat's Principle of Least Time** states that light travels between source $`S(0, y_0)`$ and detector $`P(X, y_{N+1})`$ across $`N`$ optical layers (with refractive indices $`n_i`$ and light speeds $`v_i = c/n_i`$) along the path minimizing total travel time:

```math
T(x_1, x_2, \dots, x_N) = \sum_{i=1}^{N+1} \frac{\sqrt{(x_i - x_{i-1})^2 + (y_i - y_{i-1})^2}}{v_i}
```

The unknowns are the horizontal positions $`x_1, \dots, x_N`$ at which the ray crosses the $`N`$ interfaces; the ends $`x_0 = 0`$ and $`x_{N+1} = X`$ are fixed. This is a function of $`N`$ variables, and at its minimum every partial derivative vanishes. The variable $`x_i`$ appears in only two terms of the sum, the segments just before and just after the $`i`$-th interface, whose lengths we call $`d_i`$ and $`d_{i+1}`$.

Setting $`\dfrac{\partial T}{\partial x_i} = 0`$ at each horizontal interface $`y = y_i`$ gives:

```math
\begin{aligned}
& \frac{x_i - x_{i-1}}{v_i\,d_i} - \frac{x_{i+1} - x_i}{v_{i+1}\,d_{i+1}} = 0 \\
&\implies \frac{\sin\theta_i}{v_i} = \frac{\sin\theta_{i+1}}{v_{i+1}} \\
&\implies n_i\sin\theta_i = n_{i+1}\sin\theta_{i+1}
\end{aligned}
```

Here $`\theta_i`$ is the angle between the $`i`$-th segment and the vertical, so that $`\sin\theta_i = (x_i - x_{i-1})/d_i`$, and the last step uses $`v_i = c/n_i`$.

This derives **Snell's Law** across arbitrary $`N`$-layered optical media! *(Verify numerically in **Calculus III, Lab 2**.)*

Since the product $`n\sin\theta`$ is the same on both sides of every interface, it has the same value in every layer. For example, light that passes from air ($`n = 1.00`$) into water ($`n = 1.33`$) at $`45^\circ`$ to the vertical continues at the angle given by

```math
\sin\theta_2 = \frac{\sin 45^\circ}{1.33} \approx 0.532, \qquad \theta_2 \approx 32.1^\circ
```

The ray bends toward the vertical on entering the slower medium.
