# Chapter 6 Solutions: Applications of Integration

## Section 6.1: Volumes by Slicing

### Exercise 1

*Set up.* Lay the cone on its side along the $`x`$-axis, with its tip at $`x = 0`$ and its base at $`x = h`$. Cavalieri's Principle says the volume is the integral of the cross-sectional areas:

```math
V = \int_0^h A(x)\,dx
```

*The radius of the slice at $`x`$.* Each slice is a circular disk. Its radius $`r`$ grows in proportion to the distance $`x`$ from the tip, reaching $`R`$ when $`x = h`$. By similar triangles,

```math
\frac{r}{x} = \frac{R}{h} \qquad\Longrightarrow\qquad r = \frac{R}{h}\,x
```

*The area of the slice.*

```math
A(x) = \pi r^2 = \pi\,\frac{R^2}{h^2}\,x^2
```

*Integrate.* The factor $`\pi\dfrac{R^2}{h^2}`$ is a constant and comes outside:

```math
\begin{aligned}
V &= \pi\,\frac{R^2}{h^2}\int_0^h x^2\,dx \\
&= \pi\,\frac{R^2}{h^2}\left[\frac{x^3}{3}\right]_0^h \\
&= \pi\,\frac{R^2}{h^2}\cdot\frac{h^3}{3}
\end{aligned}
```

Cancelling $`h^2`$,

```math
V = \frac{1}{3}\,\pi R^2 h
```

A cone has one third of the volume of the cylinder with the same base and height.

### Exercise 2

*Set up.* The volume is the integral of the cross-sectional area:

```math
V = \int_0^2 \left\vert \cos\!\left(\frac{\pi x}{2}\right) \right\vert dx
```

*Use the symmetry.* The cosine is positive on $`[0, 1)`$ and negative on $`(1, 2]`$, and the absolute value makes the second half a mirror image of the first. So the absolute value can be dropped on $`[0, 1]`$ and the result doubled:

```math
V = 2\int_0^1 \cos\!\left(\frac{\pi x}{2}\right)dx
```

*Find an antiderivative.* Dividing by the inner derivative $`\frac{\pi}{2}`$,

```math
\int \cos\!\left(\frac{\pi x}{2}\right)dx = \frac{2}{\pi}\sin\!\left(\frac{\pi x}{2}\right) + C
```

*Evaluate.*

```math
\begin{aligned}
V &= 2\left[\frac{2}{\pi}\sin\!\left(\frac{\pi x}{2}\right)\right]_0^1 \\
&= 2\cdot\frac{2}{\pi}\left(\sin\frac{\pi}{2} - \sin 0\right) \\
&= \frac{4}{\pi}
\end{aligned}
```

### Exercise 3

*Set up.*

```math
V = \int_0^3 \pi\big(3 + 2\cos(2\pi x)\big)\,dx
```

*Find an antiderivative.* For the cosine term, divide by the inner derivative $`2\pi`$:

```math
\int \big(3 + 2\cos(2\pi x)\big)\,dx = 3x + \frac{\sin(2\pi x)}{\pi} + C
```

*Evaluate.*

```math
V = \pi\left[3x + \frac{\sin(2\pi x)}{\pi}\right]_0^3
```

At the upper limit $`\sin(6\pi) = 0`$, and at the lower limit $`\sin 0 = 0`$, so only the first term contributes:

```math
V = \pi\,(9 - 0) = 9\pi
```

The cosine term completes three full periods on $`[0, 3]`$ and averages out to nothing.

## Section 6.2: Volumes of Revolution

### Exercise 4

*Set up.* A slice perpendicular to the $`x`$-axis is a disk whose radius is the height of the curve, $`y = x^3`$. Its area is

```math
A(x) = \pi\left(x^3\right)^2 = \pi x^6
```

*Integrate from $`x = 1`$ to $`x = 2`$.*

```math
\begin{aligned}
V &= \pi\int_1^2 x^6\,dx \\
&= \pi\left[\frac{x^7}{7}\right]_1^2 \\
&= \pi\left(\frac{128}{7} - \frac{1}{7}\right) \\
&= \frac{127\pi}{7}
\end{aligned}
```

### Exercise 5

*Set up.* The region is revolved about the $`y`$-axis, so slice perpendicular to that axis and integrate with respect to $`y`$. Each slice is a disk whose radius is the horizontal distance from the axis to the curve, $`x = y^3`$. Its area is

```math
A(y) = \pi\left(y^3\right)^2 = \pi y^6
```

*Integrate from $`y = 0`$ to $`y = 1`$.*

```math
V = \pi\int_0^1 y^6\,dy = \pi\left[\frac{y^7}{7}\right]_0^1 = \frac{\pi}{7}
```

### Exercise 6

*Set up.* A slice perpendicular to the $`x`$-axis is a disk of radius $`y`$, so its area is $`\pi y^2`$. The ellipse gives $`y^2`$ directly:

```math
\frac{y^2}{b^2} = 1 - \frac{x^2}{a^2} \qquad\Longrightarrow\qquad y^2 = b^2\left(1 - \frac{x^2}{a^2}\right)
```

The ellipse runs from $`x = -a`$ to $`x = a`$, so

```math
V = \pi\int_{-a}^{a} y^2\,dx = \pi b^2\int_{-a}^{a}\left(1 - \frac{x^2}{a^2}\right)dx
```

*Find an antiderivative.*

```math
\int\left(1 - \frac{x^2}{a^2}\right)dx = x - \frac{x^3}{3a^2} + C
```

*Evaluate at the two limits.*

```math
\begin{aligned}
\text{at } x = a: &\qquad a - \frac{a^3}{3a^2} = a - \frac{a}{3} = \frac{2a}{3} \\
\text{at } x = -a: &\qquad -a + \frac{a}{3} = -\frac{2a}{3}
\end{aligned}
```

Their difference is $`\dfrac{4a}{3}`$. Therefore

```math
V = \pi b^2\cdot\frac{4a}{3} = \frac{4}{3}\,\pi a b^2
```

**Check.** When $`a = b = r`$ the ellipsoid is a sphere, and the formula gives $`\frac{4}{3}\pi r^3`$.

### Exercise 7

*Set up.* The region is revolved about the $`y`$-axis and is described by functions of $`x`$, so use cylindrical shells. On $`[0, \sqrt{\pi}]`$ the quantity $`x^2`$ runs from $`0`$ to $`\pi`$, so $`\sin\!\left(x^2\right) \ge 0`$ and the upper curve is $`y = \sin\!\left(x^2\right)`$.

A shell at position $`x`$ has

```math
\begin{gathered}
\text{radius} = x \\[4pt]
\text{height} = \sin\!\left(x^2\right) - \left(-\sin\!\left(x^2\right)\right) = 2\sin\!\left(x^2\right)
\end{gathered}
```

*The shell integral.*

```math
\begin{aligned}
V &= \int_0^{\sqrt{\pi}} 2\pi\,(\text{radius})(\text{height})\,dx \\
&= 2\pi\int_0^{\sqrt{\pi}} 2x\sin\!\left(x^2\right)dx
\end{aligned}
```

*Substitute.* The factor $`2x`$ is exactly the derivative of $`x^2`$. Let

```math
u = x^2 \qquad\Longrightarrow\qquad du = 2x\,dx
```

The limits change too:

```math
\begin{gathered}
x = 0 \;\Longrightarrow\; u = 0 \\[4pt]
x = \sqrt{\pi} \;\Longrightarrow\; u = \pi
\end{gathered}
```

*Integrate.*

```math
\begin{aligned}
V &= 2\pi\int_0^{\pi} \sin u\,du \\
&= 2\pi\Big[-\cos u\Big]_0^{\pi} \\
&= 2\pi\,\big((1) - (-1)\big) \\
&= 4\pi
\end{aligned}
```

### Exercise 8

*Set up.* On $`[0, 1]`$ the curve $`y = \sqrt{x}`$ lies above $`y = x^2`$. A slice perpendicular to the $`x`$-axis is a washer with

```math
\begin{gathered}
\text{outer radius} = \sqrt{x} \\[4pt]
\text{inner radius} = x^2
\end{gathered}
```

*The area of the washer* is the area of the outer disk minus the area of the hole:

```math
A(x) = \pi\left(\sqrt{x}\right)^2 - \pi\left(x^2\right)^2 = \pi\left(x - x^4\right)
```

*Integrate from $`x = 0`$ to $`x = 1`$.*

```math
\begin{aligned}
V &= \pi\int_0^1 \left(x - x^4\right)dx \\
&= \pi\left[\frac{x^2}{2} - \frac{x^5}{5}\right]_0^1 \\
&= \pi\left(\frac{1}{2} - \frac{1}{5}\right) \\
&= \frac{3\pi}{10}
\end{aligned}
```
