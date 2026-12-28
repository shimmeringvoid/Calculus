# Chapter 13 Solutions: Vector-Valued Functions & Motion in Space

### Exercise 1

The arc length of a curve $`\mathbf{r}(t)`$ is the integral of its speed:

```math
L = \int_a^b \vert \mathbf{r}'(t) \vert\,dt
```

*The velocity.*

```math
\mathbf{r}'(t) = \left\langle 1,\ 2t,\ 2t^2 \right\rangle
```

*The speed.*

```math
\vert \mathbf{r}'(t) \vert = \sqrt{1 + 4t^2 + 4t^4}
```

The expression under the root is a perfect square:

```math
1 + 4t^2 + 4t^4 = \left(1 + 2t^2\right)^2
```

So the root disappears:

```math
\vert \mathbf{r}'(t) \vert = 1 + 2t^2
```

*Integrate.*

```math
\begin{aligned}
L &= \int_0^3 \left(1 + 2t^2\right)dt \\
&= \left[t + \frac{2}{3}\,t^3\right]_0^3 \\
&= 3 + 18 \\
&= 21
\end{aligned}
```

### Exercise 2

All three quantities come from the first three derivatives of $`\mathbf{r}`$:

```math
\begin{aligned}
\mathbf{v} = \mathbf{r}' &= \langle -4\sin t,\ 4\cos t,\ 3 \rangle \\
\mathbf{a} = \mathbf{r}'' &= \langle -4\cos t,\ -4\sin t,\ 0 \rangle \\
\mathbf{r}''' &= \langle 4\sin t,\ -4\cos t,\ 0 \rangle
\end{aligned}
```

**Speed.**

```math
\begin{aligned}
\vert \mathbf{v} \vert &= \sqrt{16\sin^2 t + 16\cos^2 t + 9} \\
&= \sqrt{16 + 9} \\
&= 5
\end{aligned}
```

**Curvature.** Use

```math
\kappa = \frac{\vert \mathbf{v} \times \mathbf{a} \vert}{\vert \mathbf{v} \vert^3}
```

The cross product is

```math
\mathbf{v} \times \mathbf{a} =
\begin{vmatrix}
\mathbf{i} & \mathbf{j} & \mathbf{k} \\
-4\sin t & 4\cos t & 3 \\
-4\cos t & -4\sin t & 0
\end{vmatrix}
```

```math
\begin{aligned}
\mathbf{i}: &\quad (4\cos t)(0) - (3)(-4\sin t) \\
&\quad = 12\sin t \\[4pt]
\mathbf{j}: &\quad -\big[(-4\sin t)(0) - (3)(-4\cos t)\big] \\
&\quad = -12\cos t \\[4pt]
\mathbf{k}: &\quad 16\sin^2 t + 16\cos^2 t = 16
\end{aligned}
```

```math
\mathbf{v} \times \mathbf{a} = \langle 12\sin t,\ -12\cos t,\ 16 \rangle
```

Its length is

```math
\vert \mathbf{v} \times \mathbf{a} \vert = \sqrt{144 + 256} = \sqrt{400} = 20
```

Therefore

```math
\kappa = \frac{20}{5^3} = \frac{20}{125} = \frac{4}{25}
```

**Torsion.** Use

```math
\tau = \frac{(\mathbf{v} \times \mathbf{a})\cdot\mathbf{r}'''}{\vert \mathbf{v} \times \mathbf{a} \vert^2}
```

The numerator is

```math
\begin{aligned}
&(\mathbf{v} \times \mathbf{a})\cdot\mathbf{r}''' \\
&\qquad= (12\sin t)(4\sin t) \\
&\qquad\quad + (-12\cos t)(-4\cos t) + (16)(0) \\
&\qquad= 48\sin^2 t + 48\cos^2 t \\
&\qquad= 48
\end{aligned}
```

Therefore

```math
\tau = \frac{48}{20^2} = \frac{48}{400} = \frac{3}{25}
```

**A shortcut for helices.** For the helix $`\langle a\cos t,\ a\sin t,\ bt \rangle`$ the same computation gives

```math
\kappa = \frac{a}{a^2 + b^2} \qquad\text{and}\qquad \tau = \frac{b}{a^2 + b^2}
```

With $`a = 4`$ and $`b = 3`$ these are $`\dfrac{4}{25}`$ and $`\dfrac{3}{25}`$, in agreement. Speed, curvature and torsion are all constant: a helix bends and twists at the same rate everywhere.

### Exercise 3

*Velocity and acceleration.*

```math
\begin{aligned}
\mathbf{v}(t) &= \left\langle 2t,\ 2,\ \frac{1}{t} \right\rangle \\[4pt]
\mathbf{a}(t) &= \left\langle 2,\ 0,\ -\frac{1}{t^2} \right\rangle
\end{aligned}
```

*Their values at $`t = 1`$.*

```math
\mathbf{v} = \langle 2, 2, 1 \rangle \qquad\text{and}\qquad \mathbf{a} = \langle 2, 0, -1 \rangle
```

*The speed.*

```math
\vert \mathbf{v} \vert = \sqrt{4 + 4 + 1} = 3
```

**Tangential component.** This is the part of the acceleration along the direction of motion:

```math
a_T = \frac{\mathbf{v}\cdot\mathbf{a}}{\vert \mathbf{v} \vert} = \frac{(2)(2) + (2)(0) + (1)(-1)}{3} = \frac{3}{3} = 1
```

**Normal component.** This is the part perpendicular to the motion:

```math
a_N = \frac{\vert \mathbf{v} \times \mathbf{a} \vert}{\vert \mathbf{v} \vert}
```

The cross product is

```math
\mathbf{v} \times \mathbf{a} =
\begin{vmatrix}
\mathbf{i} & \mathbf{j} & \mathbf{k} \\
2 & 2 & 1 \\
2 & 0 & -1
\end{vmatrix}
```

```math
\begin{aligned}
\mathbf{i}: &\quad (2)(-1) - (1)(0) = -2 \\
\mathbf{j}: &\quad -\big[(2)(-1) - (1)(2)\big] = -(-4) = 4 \\
\mathbf{k}: &\quad (2)(0) - (2)(2) = -4
\end{aligned}
```

```math
\mathbf{v} \times \mathbf{a} = \langle -2, 4, -4 \rangle
```

Its length is $`\sqrt{4 + 16 + 16} = 6`$, so

```math
a_N = \frac{6}{3} = 2
```

**Check.** The two components are perpendicular, so their squares must add up to $`\vert \mathbf{a} \vert^2`$:

```math
\begin{gathered}
a_T^2 + a_N^2 = 1 + 4 = 5 \\[4pt]
\vert \mathbf{a} \vert^2 = 4 + 0 + 1 = 5
\end{gathered}
```

### Exercise 4

**Velocity.** Integrate the acceleration, one component at a time:

```math
\mathbf{v}(t) = \langle C_1,\ C_2,\ -10t + C_3 \rangle
```

At $`t = 0`$ this must equal $`\langle 3, 4, 20 \rangle`$, so $`C_1 = 3`$, $`C_2 = 4`$ and $`C_3 = 20`$:

```math
\mathbf{v}(t) = \langle 3,\ 4,\ 20 - 10t \rangle
```

**Position.** Integrate the velocity:

```math
\mathbf{r}(t) = \langle 3t + D_1,\ 4t + D_2,\ 20t - 5t^2 + D_3 \rangle
```

At $`t = 0`$ this must equal $`\langle 0, 0, 0 \rangle`$, so all three constants are zero:

```math
\mathbf{r}(t) = \langle 3t,\ 4t,\ 20t - 5t^2 \rangle
```

**Return to the plane $`z = 0`$.** Set the third component equal to zero and factor:

```math
\begin{aligned}
20t - 5t^2 &= 0 \\
5t\,(4 - t) &= 0
\end{aligned}
```

The solutions are $`t = 0`$, the moment of launch, and $`t = 4`$. So the particle returns to the plane at

```math
t = 4
```

At that moment its position is

```math
\mathbf{r}(4) = \langle 12,\ 16,\ 0 \rangle
```
