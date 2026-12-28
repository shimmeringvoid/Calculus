# Chapter 15 Solutions: Multiple Integrals & Jacobians

### Exercise 1

An iterated integral is worked from the inside out.

*The inner integral.* Integrate with respect to $`y`$, treating $`x`$ as a constant:

```math
\begin{aligned}
\int_0^{x^2} xy\,dy &= x\left[\frac{y^2}{2}\right]_0^{x^2} \\
&= x\cdot\frac{\left(x^2\right)^2}{2} \\
&= \frac{x^5}{2}
\end{aligned}
```

*The outer integral.* Integrate the result with respect to $`x`$:

```math
\begin{aligned}
\int_0^2 \frac{x^5}{2}\,dx &= \left[\frac{x^6}{12}\right]_0^2 \\
&= \frac{64}{12} \\
&= \frac{16}{3}
\end{aligned}
```

### Exercise 2

*Convert to polar coordinates.* The region is the disk of radius $`3`$, and

```math
x^2 + y^2 = r^2 \qquad\text{and}\qquad dA = r\,dr\,d\theta
```

So

```math
\iint_{x^2 + y^2 \le 9} e^{-(x^2 + y^2)}\,dA = \int_0^{2\pi}\!\int_0^3 e^{-r^2}\,r\,dr\,d\theta
```

The extra factor of $`r`$ is exactly what makes the integral possible.

*The inner integral.* Substitute $`u = r^2`$, so that $`du = 2r\,dr`$. An antiderivative of $`e^{-r^2}\,r`$ is $`-\frac{1}{2}e^{-r^2}`$:

```math
\begin{aligned}
\int_0^3 e^{-r^2}\,r\,dr &= \left[-\frac{1}{2}\,e^{-r^2}\right]_0^3 \\
&= -\frac{1}{2}\,e^{-9} + \frac{1}{2} \\
&= \frac{1 - e^{-9}}{2}
\end{aligned}
```

*The outer integral.* The result does not depend on $`\theta`$, so integrating over $`\theta`$ multiplies it by $`2\pi`$:

```math
2\pi\cdot\frac{1 - e^{-9}}{2} = \pi\left(1 - e^{-9}\right)
```

The value is about $`3.1412`$, just short of $`\pi`$.

### Exercise 3

*Describe the solid in cylindrical coordinates.*

```math
0 \le \theta \le 2\pi, \qquad 0 \le r \le 2, \qquad 0 \le z \le 4 - r^2
```

*Set up the volume.* The volume element is $`dV = r\,dz\,dr\,d\theta`$:

```math
V = \int_0^{2\pi}\!\int_0^2\!\int_0^{4 - r^2} r\,dz\,dr\,d\theta
```

*Integrate with respect to $`z`$.* The integrand does not depend on $`z`$, so this multiplies it by the height $`4 - r^2`$:

```math
\int_0^{4 - r^2} r\,dz = r\left(4 - r^2\right) = 4r - r^3
```

*Integrate with respect to $`r`$.*

```math
\begin{aligned}
\int_0^2 \left(4r - r^3\right)dr &= \left[2r^2 - \frac{r^4}{4}\right]_0^2 \\
&= 8 - 4 \\
&= 4
\end{aligned}
```

*Integrate with respect to $`\theta`$.*

```math
V = \int_0^{2\pi} 4\,d\theta = 8\pi
```

### Exercise 4

*Describe the solid in spherical coordinates.*

```math
0 \le \rho \le 2, \qquad 0 \le \phi \le \frac{\pi}{4}, \qquad 0 \le \theta \le 2\pi
```

*Set up the volume.* The volume element is $`dV = \rho^2\sin\phi\;d\rho\,d\phi\,d\theta`$:

```math
V = \int_0^{2\pi}\!\int_0^{\pi/4}\!\int_0^2 \rho^2\sin\phi\;d\rho\,d\phi\,d\theta
```

The limits are all constants and the integrand is a product of a function of $`\rho`$ and a function of $`\phi`$. So the triple integral is a product of three single integrals.

*The $`\rho`$ integral.*

```math
\int_0^2 \rho^2\,d\rho = \left[\frac{\rho^3}{3}\right]_0^2 = \frac{8}{3}
```

*The $`\phi`$ integral.*

```math
\int_0^{\pi/4} \sin\phi\,d\phi = \Big[-\cos\phi\Big]_0^{\pi/4} = 1 - \frac{\sqrt{2}}{2}
```

*The $`\theta`$ integral.*

```math
\int_0^{2\pi} d\theta = 2\pi
```

*Multiply.*

```math
\begin{aligned}
V &= \frac{8}{3}\cdot\left(1 - \frac{\sqrt{2}}{2}\right)\cdot 2\pi \\
&= \frac{16\pi}{3}\left(1 - \frac{\sqrt{2}}{2}\right) \\
&= \frac{8\pi}{3}\left(2 - \sqrt{2}\right)
\end{aligned}
```

The volume is about $`4.907`$.

### Exercise 5

The Jacobian is the determinant of the matrix of first partial derivatives:

```math
\frac{\partial(x, y)}{\partial(u, v)} =
\begin{vmatrix}
\dfrac{\partial x}{\partial u} & \dfrac{\partial x}{\partial v} \\[10pt]
\dfrac{\partial y}{\partial u} & \dfrac{\partial y}{\partial v}
\end{vmatrix}
```

*The four partial derivatives.* From $`x = 2u + v`$ and $`y = u - 3v`$:

```math
\begin{aligned}
\frac{\partial x}{\partial u} &= 2 & \frac{\partial x}{\partial v} &= 1 \\[4pt]
\frac{\partial y}{\partial u} &= 1 & \frac{\partial y}{\partial v} &= -3
\end{aligned}
```

*The determinant.*

```math
\begin{vmatrix} 2 & 1 \\ 1 & -3 \end{vmatrix} = (2)(-3) - (1)(1) = -7
```

*Its absolute value.*

```math
\left\vert \frac{\partial(x, y)}{\partial(u, v)} \right\vert = \vert -7 \vert = 7
```

The transformation multiplies every area by $`7`$. The negative sign of the determinant means it also reverses orientation.
