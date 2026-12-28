# Chapter 16 Solutions: Vector Calculus & Integral Theorems

### Exercise 1

A line integral along a parametrized curve becomes an ordinary integral in $`t`$:

```math
\int_C \mathbf{F}\cdot d\mathbf{r} = \int_a^b \mathbf{F}\big(\mathbf{r}(t)\big)\cdot\mathbf{r}'(t)\,dt
```

*The field along the curve.* On the curve, $`x = t`$ and $`y = t^2`$, so

```math
\mathbf{F}\big(\mathbf{r}(t)\big) = \langle y,\ x^2 \rangle = \langle t^2,\ t^2 \rangle
```

*The velocity of the curve.*

```math
\mathbf{r}'(t) = \langle 1,\ 2t \rangle
```

*Their dot product.*

```math
\mathbf{F}\cdot\mathbf{r}' = (t^2)(1) + (t^2)(2t) = t^2 + 2t^3
```

*Integrate.*

```math
\begin{aligned}
\int_0^1 \left(t^2 + 2t^3\right)dt &= \left[\frac{t^3}{3} + \frac{t^4}{2}\right]_0^1 \\
&= \frac{1}{3} + \frac{1}{2} \\
&= \frac{5}{6}
\end{aligned}
```

### Exercise 2

Write the field as $`\mathbf{F} = \langle P, Q \rangle`$ with

```math
P = 3x^2 + 2y \qquad\text{and}\qquad Q = 2x - 4y^3
```

**Show that the field is conservative.** Compare the cross partial derivatives:

```math
\frac{\partial P}{\partial y} = 2 \qquad\text{and}\qquad \frac{\partial Q}{\partial x} = 2
```

They are equal, and the field is defined on the whole plane, so $`\mathbf{F}`$ is conservative.

**Find a potential function.** A potential $`\phi`$ satisfies $`\phi_x = P`$ and $`\phi_y = Q`$.

*Integrate $`P`$ with respect to $`x`$.* The constant of integration may depend on $`y`$:

```math
\phi = \int \left(3x^2 + 2y\right)dx = x^3 + 2xy + g(y)
```

*Differentiate with respect to $`y`$ and compare with $`Q`$.*

```math
\phi_y = 2x + g'(y) = 2x - 4y^3
```

So $`g'(y) = -4y^3`$, and therefore $`g(y) = -y^4`$.

*The potential.*

```math
\phi(x, y) = x^3 + 2xy - y^4
```

**Evaluate the integral.** For a conservative field the line integral depends only on the endpoints:

```math
\int_C \mathbf{F}\cdot d\mathbf{r} = \phi(1, 2) - \phi(0, 0)
```

The two values are

```math
\begin{aligned}
\phi(1, 2) &= 1^3 + 2(1)(2) - 2^4 = 1 + 4 - 16 = -11 \\
\phi(0, 0) &= 0
\end{aligned}
```

So

```math
\int_C \mathbf{F}\cdot d\mathbf{r} = -11
```

### Exercise 3

Green's Theorem turns the integral around the boundary into a double integral over the region $`D`$ inside:

```math
\oint_C P\,dx + Q\,dy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA
```

*The integrand.* Here $`P = y^2`$ and $`Q = 3xy`$:

```math
\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 3y - 2y = y
```

*The region in polar coordinates.* The upper half-disk of radius $`2`$ is

```math
0 \le r \le 2, \qquad 0 \le \theta \le \pi
```

With $`y = r\sin\theta`$ and $`dA = r\,dr\,d\theta`$,

```math
\iint_D y\,dA = \int_0^{\pi}\!\int_0^2 (r\sin\theta)\,r\,dr\,d\theta
```

*Separate the two integrals.* The limits are constants and the integrand is a product, so

```math
\iint_D y\,dA = \left(\int_0^2 r^2\,dr\right)\left(\int_0^{\pi} \sin\theta\,d\theta\right)
```

```math
\begin{aligned}
\int_0^2 r^2\,dr &= \left[\frac{r^3}{3}\right]_0^2 = \frac{8}{3} \\[4pt]
\int_0^{\pi} \sin\theta\,d\theta &= \Big[-\cos\theta\Big]_0^{\pi} = 2
\end{aligned}
```

*Multiply.*

```math
\oint_C \left(y^2\,dx + 3xy\,dy\right) = \frac{8}{3}\cdot 2 = \frac{16}{3}
```

### Exercise 4

Stokes' Theorem replaces the surface integral of the curl by a line integral around the edge of the surface:

```math
\iint_S (\nabla \times \mathbf{F})\cdot d\mathbf{S} = \oint_{\partial S} \mathbf{F}\cdot d\mathbf{r}
```

*Find the edge.* The paraboloid meets the plane $`z = 0`$ where $`4 - x^2 - y^2 = 0`$, which is the circle of radius $`2`$. With the surface oriented upward, the circle is traversed counterclockwise as seen from above:

```math
\mathbf{r}(t) = \langle 2\cos t,\ 2\sin t,\ 0 \rangle, \qquad 0 \le t \le 2\pi
```

*The field on the edge.* There $`z = 0`$, so the third component $`xyz`$ vanishes:

```math
\mathbf{F}\big(\mathbf{r}(t)\big) = \langle -y,\ x,\ xyz \rangle = \langle -2\sin t,\ 2\cos t,\ 0 \rangle
```

*The velocity of the curve.*

```math
\mathbf{r}'(t) = \langle -2\sin t,\ 2\cos t,\ 0 \rangle
```

*Their dot product.*

```math
\mathbf{F}\cdot\mathbf{r}' = 4\sin^2 t + 4\cos^2 t = 4
```

*Integrate.*

```math
\oint_{\partial S} \mathbf{F}\cdot d\mathbf{r} = \int_0^{2\pi} 4\,dt = 8\pi
```

Therefore

```math
\iint_S (\nabla \times \mathbf{F})\cdot d\mathbf{S} = 8\pi
```

The line integral took three short steps. Computing the curl and integrating it over the curved surface directly would have been much longer.

### Exercise 5

The Divergence Theorem replaces the flux through a closed surface by a triple integral over the solid $`E`$ inside it:

```math
\iint_S \mathbf{F}\cdot d\mathbf{S} = \iiint_E (\nabla\cdot\mathbf{F})\,dV
```

*The divergence.*

```math
\begin{aligned}
\nabla\cdot\mathbf{F} &= \frac{\partial}{\partial x}(2x) + \frac{\partial}{\partial y}(3y) + \frac{\partial}{\partial z}(4z) \\
&= 2 + 3 + 4 \\
&= 9
\end{aligned}
```

*The triple integral.* The divergence is a constant, so it comes outside, and what remains is the volume of the solid:

```math
\iiint_E 9\,dV = 9\cdot\text{Volume}(E)
```

*The volume.* The solid is a ball of radius $`3`$:

```math
\text{Volume}(E) = \frac{4}{3}\,\pi\,(3)^3 = 36\pi
```

*The flux.*

```math
\iint_S \mathbf{F}\cdot d\mathbf{S} = 9\cdot 36\pi = 324\pi
```
