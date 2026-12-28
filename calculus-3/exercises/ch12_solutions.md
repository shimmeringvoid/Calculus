# Chapter 12 Solutions: Vectors & 3D Geometry

### Exercise 1

A unit vector in the direction of $`\mathbf{v}`$ is $`\mathbf{v}`$ divided by its own length.

*The length.*

```math
\vert \mathbf{v} \vert = \sqrt{(-5)^2 + 3^2} = \sqrt{25 + 9} = \sqrt{34}
```

*The unit vector.*

```math
\mathbf{u} = \frac{\mathbf{v}}{\vert \mathbf{v} \vert} = \left\langle -\frac{5}{\sqrt{34}},\ \frac{3}{\sqrt{34}} \right\rangle
```

*Its $`x`$-component.*

```math
u_x = -\frac{5}{\sqrt{34}} \approx -0.857
```

### Exercise 2

The projection of $`\mathbf{A}`$ onto $`\mathbf{B}`$ is a multiple of $`\mathbf{B}`$:

```math
\operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = \frac{\mathbf{A}\cdot\mathbf{B}}{\mathbf{B}\cdot\mathbf{B}}\;\mathbf{B}
```

*The two dot products.*

```math
\begin{aligned}
\mathbf{A}\cdot\mathbf{B} &= (7)(-2) + (2)(-3) = -14 - 6 = -20 \\
\mathbf{B}\cdot\mathbf{B} &= (-2)^2 + (-3)^2 = 4 + 9 = 13
\end{aligned}
```

*The projection.*

```math
\operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = -\frac{20}{13}\,\langle -2, -3 \rangle = \left\langle \frac{40}{13},\ \frac{60}{13} \right\rangle
```

*Its $`x`$-component* is $`\dfrac{40}{13}`$.

### Exercise 3

**The cross product.** Write $`\mathbf{B} \times \mathbf{A}`$ as a determinant, with $`\mathbf{B}`$ in the second row and $`\mathbf{A}`$ in the third:

```math
\mathbf{B} \times \mathbf{A} =
\begin{vmatrix}
\mathbf{i} & \mathbf{j} & \mathbf{k} \\
-3 & 1 & 2 \\
1 & -2 & 5
\end{vmatrix}
```

Expand along the first row, one component at a time:

```math
\begin{aligned}
\mathbf{i}: &\quad (1)(5) - (2)(-2) = 5 + 4 = 9 \\
\mathbf{j}: &\quad -\big[(-3)(5) - (2)(1)\big] = -(-17) = 17 \\
\mathbf{k}: &\quad (-3)(-2) - (1)(1) = 6 - 1 = 5
\end{aligned}
```

So

```math
\mathbf{B} \times \mathbf{A} = \langle 9, 17, 5 \rangle
```

**The cosine of the angle.** Use

```math
\cos\theta = \frac{\mathbf{A}\cdot\mathbf{B}}{\vert \mathbf{A} \vert\,\vert \mathbf{B} \vert}
```

The three ingredients are

```math
\begin{aligned}
\mathbf{A}\cdot\mathbf{B} &= (1)(-3) + (-2)(1) + (5)(2) = 5 \\
\vert \mathbf{A} \vert &= \sqrt{1 + 4 + 25} = \sqrt{30} \\
\vert \mathbf{B} \vert &= \sqrt{9 + 1 + 4} = \sqrt{14}
\end{aligned}
```

Since $`\sqrt{30}\,\sqrt{14} = \sqrt{420} = 2\sqrt{105}`$,

```math
\cos\theta = \frac{5}{\sqrt{420}} = \frac{5}{2\sqrt{105}} \approx 0.244
```

**Check.** The length of the cross product is $`\vert \mathbf{A} \vert\,\vert \mathbf{B} \vert \sin\theta`$, so the two results must fit together. Here $`\vert \mathbf{B} \times \mathbf{A} \vert^2 = 81 + 289 + 25 = 395`$, and

```math
\cos^2\theta + \sin^2\theta = \frac{25}{420} + \frac{395}{420} = 1
```

### Exercise 4

The area of the parallelogram spanned by two vectors is the length of their cross product.

*The cross product.*

```math
\mathbf{A} \times \mathbf{B} =
\begin{vmatrix}
\mathbf{i} & \mathbf{j} & \mathbf{k} \\
-6 & 0 & 3 \\
2 & 2 & 4
\end{vmatrix}
```

```math
\begin{aligned}
\mathbf{i}: &\quad (0)(4) - (3)(2) = -6 \\
\mathbf{j}: &\quad -\big[(-6)(4) - (3)(2)\big] = -(-30) = 30 \\
\mathbf{k}: &\quad (-6)(2) - (0)(2) = -12
\end{aligned}
```

```math
\mathbf{A} \times \mathbf{B} = \langle -6, 30, -12 \rangle
```

*Its length.*

```math
\begin{aligned}
\vert \mathbf{A} \times \mathbf{B} \vert &= \sqrt{36 + 900 + 144} \\
&= \sqrt{1080} \\
&= \sqrt{36\cdot 30} = 6\sqrt{30}
\end{aligned}
```

The area is $`6\sqrt{30} \approx 32.86`$.

### Exercise 5

The distance from a point $`(x_0, y_0, z_0)`$ to the plane $`ax + by + cz = d`$ is

```math
D = \frac{\vert a x_0 + b y_0 + c z_0 - d \vert}{\sqrt{a^2 + b^2 + c^2}}
```

*The numerator*, with the point $`(-2, 1, 5)`$:

```math
\begin{aligned}
\vert 2(-2) + 3(1) - 2(5) - 6 \vert &= \vert -4 + 3 - 10 - 6 \vert \\
&= \vert -17 \vert \\
&= 17
\end{aligned}
```

*The denominator*, the length of the normal vector $`\langle 2, 3, -2 \rangle`$:

```math
\sqrt{4 + 9 + 4} = \sqrt{17}
```

*The distance.*

```math
D = \frac{17}{\sqrt{17}} = \sqrt{17} \approx 4.12
```

### Exercise 6

The angle between two planes is the angle between their normal vectors. Read the normals from the coefficients:

```math
\mathbf{n}_1 = \langle 1, -2, -2 \rangle \qquad\text{and}\qquad \mathbf{n}_2 = \langle 2, 4, -3 \rangle
```

*Their dot product.*

```math
\begin{aligned}
\mathbf{n}_1\cdot\mathbf{n}_2 &= (1)(2) + (-2)(4) + (-2)(-3) \\
&= 2 - 8 + 6 \\
&= 0
\end{aligned}
```

A dot product of zero means the normals are perpendicular. So the angle between the planes is

```math
\theta = \frac{\pi}{2}
```

and the planes are **orthogonal**.

They are not parallel: that would require one normal to be a multiple of the other, and $`\langle 2, 4, -3 \rangle`$ is not a multiple of $`\langle 1, -2, -2 \rangle`$.

### Exercise 7

A point of the line has coordinates

```math
x = 2 - t, \qquad y = 1 - t, \qquad z = 2 + 5t
```

*Substitute them into the equation of the plane* $`3x + y - 2z = 1`$:

```math
3(2 - t) + (1 - t) - 2(2 + 5t) = 1
```

*Solve for $`t`$.*

```math
\begin{aligned}
6 - 3t + 1 - t - 4 - 10t &= 1 \\
3 - 14t &= 1 \\
t &= \frac{1}{7}
\end{aligned}
```

*Find the point.* Put $`t = \dfrac{1}{7}`$ back into the line:

```math
\begin{aligned}
x &= 2 - \frac{1}{7} = \frac{13}{7} \\[4pt]
y &= 1 - \frac{1}{7} = \frac{6}{7} \\[4pt]
z &= 2 + \frac{5}{7} = \frac{19}{7}
\end{aligned}
```

The line meets the plane at $`\left(\dfrac{13}{7},\ \dfrac{6}{7},\ \dfrac{19}{7}\right)`$.

**Check.** The point satisfies the equation of the plane:

```math
3\cdot\frac{13}{7} + \frac{6}{7} - 2\cdot\frac{19}{7} = \frac{39 + 6 - 38}{7} = 1
```

### Exercise 8

A plane perpendicular to a line has the line's direction vector as its normal. The direction of the line is given by the coefficients of $`t`$:

```math
\mathbf{n} = \langle 2, -1, 5 \rangle
```

*Write the plane through $`(1, 2, 1)`$ with this normal.*

```math
2(x - 1) - (y - 2) + 5(z - 1) = 0
```

*Simplify.*

```math
\begin{aligned}
2x - 2 - y + 2 + 5z - 5 &= 0 \\
2x - y + 5z &= 5
\end{aligned}
```

**Check.** The point $`(1, 2, 1)`$ gives $`2 - 2 + 5 = 5`$.

### Exercise 9

Parallel planes have the same normal vector. So the new plane has normal

```math
\mathbf{n} = \langle 4, 3, -2 \rangle
```

*Write the plane through $`(1, 1, -3)`$ with this normal.*

```math
4(x - 1) + 3(y - 1) - 2(z + 3) = 0
```

*Simplify.*

```math
\begin{aligned}
4x - 4 + 3y - 3 - 2z - 6 &= 0 \\
4x + 3y - 2z &= 13
\end{aligned}
```

**Check.** The point $`(1, 1, -3)`$ gives $`4 + 3 + 6 = 13`$.

### Exercise 10

One vertex is the origin, so the three edges that leave it are the position vectors of the other vertices:

```math
\begin{aligned}
\mathbf{u} &= \langle 5, -1, 0 \rangle \\
\mathbf{v} &= \langle -2, 1, 1 \rangle \\
\mathbf{w} &= \langle 1, 3, 2 \rangle
\end{aligned}
```

The volume of the tetrahedron is one sixth of the volume of the box these edges span:

```math
V = \frac{1}{6}\,\big\vert\, \mathbf{u}\cdot(\mathbf{v} \times \mathbf{w}) \,\big\vert
```

*The cross product.*

```math
\mathbf{v} \times \mathbf{w} =
\begin{vmatrix}
\mathbf{i} & \mathbf{j} & \mathbf{k} \\
-2 & 1 & 1 \\
1 & 3 & 2
\end{vmatrix}
```

```math
\begin{aligned}
\mathbf{i}: &\quad (1)(2) - (1)(3) = -1 \\
\mathbf{j}: &\quad -\big[(-2)(2) - (1)(1)\big] = -(-5) = 5 \\
\mathbf{k}: &\quad (-2)(3) - (1)(1) = -7
\end{aligned}
```

```math
\mathbf{v} \times \mathbf{w} = \langle -1, 5, -7 \rangle
```

*The triple product.*

```math
\begin{aligned}
\mathbf{u}\cdot(\mathbf{v} \times \mathbf{w}) &= (5)(-1) + (-1)(5) + (0)(-7) \\
&= -10
\end{aligned}
```

*The volume.*

```math
V = \frac{\vert -10 \vert}{6} = \frac{5}{3}
```
