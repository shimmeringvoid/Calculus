# Chapter 14 Solutions: Partial Derivatives, Gradients & Optimization

### Exercise 1

**The gradient.** Differentiate $`f`$ with respect to each variable in turn, treating the other two as constants:

```math
\begin{aligned}
f_x &= y^2 - 8xy \\
f_y &= 2xy - 4x^2 \\
f_z &= 2z
\end{aligned}
```

Evaluate each one at the point $`(1, -1, 2)`$:

```math
\begin{aligned}
f_x &= (-1)^2 - 8(1)(-1) = 1 + 8 = 9 \\
f_y &= 2(1)(-1) - 4(1)^2 = -2 - 4 = -6 \\
f_z &= 2(2) = 4
\end{aligned}
```

So

```math
\nabla f(1, -1, 2) = \langle 9, -6, 4 \rangle
```

**The directional derivative.** The direction must be given by a unit vector, so divide $`\mathbf{v}`$ by its length:

```math
\begin{gathered}
\vert \mathbf{v} \vert = \sqrt{36 + 4 + 9} = \sqrt{49} = 7 \\[4pt]
\mathbf{u} = \frac{\mathbf{v}}{\vert \mathbf{v} \vert} = \left\langle \frac{6}{7},\ \frac{2}{7},\ \frac{3}{7} \right\rangle
\end{gathered}
```

The directional derivative is the dot product of the gradient with $`\mathbf{u}`$:

```math
\begin{aligned}
D_{\mathbf{u}} f &= \nabla f\cdot\mathbf{u} \\
&= \frac{(9)(6) + (-6)(2) + (4)(3)}{7} \\
&= \frac{54 - 12 + 12}{7} \\
&= \frac{54}{7}
\end{aligned}
```

The value is about $`7.71`$.

### Exercise 2

Write the ellipsoid as a level surface $`F(x, y, z) = 6`$ of the function

```math
F(x, y, z) = x^2 + 2y^2 + 3z^2
```

The gradient of $`F`$ is perpendicular to the level surface at every point, so it serves as the normal vector of the tangent plane.

*The gradient.*

```math
\begin{gathered}
\nabla F = \langle 2x,\ 4y,\ 6z \rangle \\[4pt]
\nabla F(1, 1, 1) = \langle 2, 4, 6 \rangle
\end{gathered}
```

*The plane through $`(1, 1, 1)`$ with this normal.*

```math
2(x - 1) + 4(y - 1) + 6(z - 1) = 0
```

*Simplify.* Multiply out, then divide by $`2`$:

```math
\begin{aligned}
2x + 4y + 6z &= 12 \\
x + 2y + 3z &= 6
\end{aligned}
```

### Exercise 3

**Find the critical points.** Set both first partial derivatives equal to zero:

```math
\begin{aligned}
f_x = 3x^2 - 3y = 0 &\qquad\Longrightarrow\qquad y = x^2 \\
f_y = 3y^2 - 3x = 0 &\qquad\Longrightarrow\qquad x = y^2
\end{aligned}
```

Substitute $`y = x^2`$ into the second equation:

```math
\begin{aligned}
x &= \left(x^2\right)^2 = x^4 \\
x^4 - x &= 0 \\
x\left(x^3 - 1\right) &= 0
\end{aligned}
```

So $`x = 0`$ or $`x = 1`$. Since $`y = x^2`$, the critical points are

```math
(0, 0) \qquad\text{and}\qquad (1, 1)
```

**Compute the Hessian determinant.** The second partial derivatives are

```math
f_{xx} = 6x, \qquad f_{yy} = 6y, \qquad f_{xy} = -3
```

so

```math
\begin{aligned}
D &= f_{xx}\,f_{yy} - f_{xy}^2 \\
&= (6x)(6y) - (-3)^2 \\
&= 36xy - 9
\end{aligned}
```

**Classify each point.**

At $`(0, 0)`$:

```math
D = 36(0)(0) - 9 = -9 \lt 0
```

A negative determinant means a **saddle point**.

At $`(1, 1)`$:

```math
\begin{gathered}
D = 36(1)(1) - 9 = 27 \gt 0 \\[4pt]
f_{xx} = 6 \gt 0
\end{gathered}
```

A positive determinant with positive $`f_{xx}`$ means a **local minimum**. Its value is

```math
f(1, 1) = 1 + 1 - 3 = -1
```

### Exercise 4

Write the constraint as $`g(x, y, z) = 12`$ with $`g = x + y + z`$. At a constrained maximum the gradients of $`f`$ and $`g`$ are parallel:

```math
\nabla f = \lambda\,\nabla g
```

*The gradients.*

```math
\nabla f = \langle yz,\ xz,\ xy \rangle \qquad\text{and}\qquad \nabla g = \langle 1, 1, 1 \rangle
```

*The equations.* Matching components gives three equations, and the constraint is the fourth:

```math
\begin{aligned}
yz &= \lambda \\
xz &= \lambda \\
xy &= \lambda \\
x + y + z &= 12
\end{aligned}
```

*Compare the first two equations.* Both equal $`\lambda`$, so

```math
yz = xz \qquad\Longrightarrow\qquad z\,(y - x) = 0
```

Since $`z \gt 0`$, this forces $`x = y`$.

*Compare the second and third equations.*

```math
xz = xy \qquad\Longrightarrow\qquad x\,(z - y) = 0
```

Since $`x \gt 0`$, this forces $`y = z`$.

*Use the constraint.* All three variables are equal, so

```math
3x = 12 \qquad\Longrightarrow\qquad x = y = z = 4
```

*The maximum value.*

```math
f(4, 4, 4) = 4\cdot 4\cdot 4 = 64
```

**Why this is a maximum.** On the part of the plane $`x + y + z = 12`$ where all three variables are positive, the product $`xyz`$ is positive. It falls to $`0`$ at the edges, where one of the variables reaches zero. So the single critical point in the interior must be the highest point.
