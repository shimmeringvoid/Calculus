# Chapter 12: Vectors and the Geometry of Space

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 12.1 Three-Dimensional Coordinate Systems & Distance

Calculus I and II took place on a line and in a plane. The world has three dimensions, and so do most of the problems worth solving: the path of a satellite, the flow of air over a wing, the temperature in a room. This chapter builds the geometry we need before any calculus can be done there.

In $`\mathbb{R}^3`$, three mutually perpendicular axes $`(x, y, z)`$ meet at the origin $`O(0, 0, 0)`$.

### Points, planes and octants

A point is located by three numbers, $`P(x, y, z)`$: go $`x`$ units along the first axis, $`y`$ units parallel to the second, and $`z`$ units up or down. The axes are always drawn **right-handed**: if the fingers of your right hand curl from the positive $`x`$-axis toward the positive $`y`$-axis, your thumb points along the positive $`z`$-axis.

The three **coordinate planes** are the $`xy`$-plane (where $`z = 0`$), the $`xz`$-plane (where $`y = 0`$) and the $`yz`$-plane (where $`x = 0`$). They cut space into eight **octants**, and the one in which all three coordinates are positive is called the first octant.

One habit from the plane has to be unlearned. In the plane, one equation in $`x`$ and $`y`$ describes a curve. In space, one equation describes a **surface**:

* $`z = 3`$ is a horizontal plane, three units above the $`xy`$-plane.

* $`y = x`$ is a vertical plane, containing the $`z`$-axis.

* $`x^2 + y^2 = 1`$ is not a circle but a cylinder: the equation says nothing about $`z`$, so every point above or below the unit circle satisfies it.

It takes *two* equations to describe a curve in space, as the intersection of two surfaces.

### Distance and spheres

The distance between two points comes from using the Pythagorean theorem twice. The horizontal distance between the points, measured in the $`xy`$-plane, is $`\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}`$. That segment and the vertical change $`z_2 - z_1`$ are the legs of a second right triangle, whose hypotenuse joins the two points.

> **Formula (Distance and spheres).**
>
> * **Distance Formula:**
>
> ```math
> d(P_1, P_2) = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2 + (z_2 - z_1)^2}
> ```
>
> * **Sphere:** $`(x - h)^2 + (y - k)^2 + (z - l)^2 = r^2`$ (center $`(h, k, l)`$, radius $`r`$).

The equation of the sphere is the distance formula read backwards: it says that the distance from $`(x, y, z)`$ to the center is exactly $`r`$. The midpoint of a segment is found, as in the plane, by averaging the coordinates of its ends.

#### Example 1: A distance and a midpoint

Find the distance between $`P(1, -2, 3)`$ and $`Q(4, 2, 15)`$, and the midpoint of the segment that joins them.

The differences of the coordinates are $`3`$, $`4`$ and $`12`$, so

```math
d(P, Q) = \sqrt{3^2 + 4^2 + 12^2} = \sqrt{169} = 13
```

The midpoint is $`\left(\tfrac{1 + 4}{2},\ \tfrac{-2 + 2}{2},\ \tfrac{3 + 15}{2}\right) = \left(\tfrac{5}{2},\ 0,\ 9\right)`$.

#### Example 2: Finding the center and radius of a sphere

Show that $`x^2 + y^2 + z^2 - 4x + 6y - 2z = 2`$ is the equation of a sphere.

Complete the square in each variable separately:

```math
(x^2 - 4x + 4) + (y^2 + 6y + 9) + (z^2 - 2z + 1) = 2 + 4 + 9 + 1
```

```math
(x - 2)^2 + (y + 3)^2 + (z - 1)^2 = 16
```

This is a sphere with center $`(2, -3, 1)`$ and radius $`4`$. Its center is only one unit above the $`xy`$-plane, so the sphere cuts through that plane. Setting $`z = 0`$ gives $`(x - 2)^2 + (y + 3)^2 = 15`$, a circle of radius $`\sqrt{15}`$.

## 12.2 Vectors & Unit Vectors

Some quantities are described by a single number: mass, temperature, time. Others need a size *and* a direction: a displacement, a velocity, a force. Quantities of the second kind are **vectors**, and they are the natural language for geometry and physics in space.

### Components

A vector is drawn as an arrow. What matters about the arrow is its length and its direction, not where it starts: two arrows with the same length and direction are the same vector. The vector that carries the point $`P(x_1, y_1, z_1)`$ to the point $`Q(x_2, y_2, z_2)`$ is

```math
\overrightarrow{PQ} = \langle x_2 - x_1,\ y_2 - y_1,\ z_2 - z_1 \rangle
```

and the three numbers are its **components**. The angle brackets distinguish a vector $`\langle 2, 3, -6 \rangle`$ from the point $`(2, 3, -6)`$. A vector drawn from the origin to a point has that point's coordinates as its components, and is called the **position vector** of the point.

Vectors are added, and multiplied by numbers (called **scalars**), one component at a time:

```math
\langle a_1, a_2, a_3 \rangle + \langle b_1, b_2, b_3 \rangle = \langle a_1 + b_1,\ a_2 + b_2,\ a_3 + b_3 \rangle, \qquad c\,\langle a_1, a_2, a_3 \rangle = \langle ca_1,\ ca_2,\ ca_3 \rangle
```

Geometrically, $`\mathbf{A} + \mathbf{B}`$ is found by placing the tail of $`\mathbf{B}`$ at the tip of $`\mathbf{A}`$: follow one displacement, then the other. Multiplying by $`c`$ stretches the arrow by the factor $`|c|`$, and reverses it if $`c`$ is negative. For example, with $`\mathbf{A} = \langle 2, -1, 3 \rangle`$ and $`\mathbf{B} = \langle 1, 4, -2 \rangle`$,

```math
2\mathbf{A} - 3\mathbf{B} = \langle 4, -2, 6 \rangle - \langle 3, 12, -6 \rangle = \langle 1, -14, 12 \rangle
```

Every vector is a combination of the three **standard basis vectors** $`\mathbf{i} = \langle 1, 0, 0 \rangle`$, $`\mathbf{j} = \langle 0, 1, 0 \rangle`$ and $`\mathbf{k} = \langle 0, 0, 1 \rangle`$, so that $`\langle 2, 3, -6 \rangle`$ may also be written $`2\mathbf{i} + 3\mathbf{j} - 6\mathbf{k}`$. Both notations are in common use.

### Magnitude and direction

> **Definition (Magnitude and unit vector).** A vector $`\mathbf{v} = \langle v_1, v_2, v_3 \rangle`$ has magnitude $`|\mathbf{v}| = \sqrt{v_1^2 + v_2^2 + v_3^2}`$. The **unit vector** in the direction of $`\mathbf{v} \neq \mathbf{0}`$ is:
>
> ```math
> \mathbf{u} = \frac{\mathbf{v}}{|\mathbf{v}|}
> ```

The magnitude is the length of the arrow, by the distance formula. Dividing a vector by its own length leaves its direction alone and makes its length $`1`$, since $`|c\mathbf{v}| = |c|\,|\mathbf{v}|`$. So every nonzero vector factors into a size and a direction, $`\mathbf{v} = |\mathbf{v}|\,\mathbf{u}`$, and a unit vector is a pure direction.

#### Example 3: A unit vector in the plane

For $`\mathbf{v} = \langle -5, 3 \rangle`$, $`|\mathbf{v}| = \sqrt{(-5)^2 + 3^2} = \sqrt{34}`$ and

```math
\mathbf{u} = \left\langle -\frac{5}{\sqrt{34}},\ \frac{3}{\sqrt{34}} \right\rangle
```

As a check, $`\tfrac{25}{34} + \tfrac{9}{34} = 1`$.

#### Example 4: A vector with a given length and direction

Find the vector from $`P(1, -2, 3)`$ to $`Q(3, 1, -3)`$, the unit vector in its direction, and the vector of length $`21`$ that points the opposite way.

The vector is $`\overrightarrow{PQ} = \langle 3 - 1,\ 1 + 2,\ -3 - 3 \rangle = \langle 2, 3, -6 \rangle`$, and its magnitude is $`\sqrt{4 + 9 + 36} = 7`$. The unit vector in its direction is therefore

```math
\mathbf{u} = \left\langle \frac{2}{7},\ \frac{3}{7},\ -\frac{6}{7} \right\rangle
```

To get a vector of length $`21`$ in the opposite direction, multiply the direction $`\mathbf{u}`$ by the size $`21`$ and reverse it: $`-21\,\mathbf{u} = \langle -6, -9, 18 \rangle`$.

This is how vectors are built in applications. A wind of $`30`$ miles per hour from a known direction, or a force of $`50`$ newtons along a known cable, is *magnitude times unit vector*.

## 12.3 Dot Product, Angles & Projections

Adding vectors and stretching them is not enough to do geometry. We also need to measure angles, and the tool for that is a product of two vectors whose value is a number.

> **Definition (Dot product).**
>
> ```math
> \mathbf{A} \cdot \mathbf{B} = a_1 b_1 + a_2 b_2 + a_3 b_3 = |\mathbf{A}|\,|\mathbf{B}|\cos\theta
> ```
>
> * **Orthogonality:** $`\mathbf{A} \perp \mathbf{B} \iff \mathbf{A} \cdot \mathbf{B} = 0`$.

Here $`\theta`$ is the angle between the two vectors when they are drawn from the same point, $`0 \le \theta \le \pi`$.

### Two formulas for one product

The first formula is how the dot product is computed: multiply matching components and add. The result is a scalar, which is why the dot product is also called the *scalar product*. It obeys the rules one would hope for, $`\mathbf{A} \cdot \mathbf{B} = \mathbf{B} \cdot \mathbf{A}`$ and $`\mathbf{A} \cdot (\mathbf{B} + \mathbf{C}) = \mathbf{A} \cdot \mathbf{B} + \mathbf{A} \cdot \mathbf{C}`$, and the dot product of a vector with itself is the square of its length: $`\mathbf{A} \cdot \mathbf{A} = |\mathbf{A}|^2`$.

The second formula is what the dot product means. To see that the two agree, apply the law of cosines to the triangle with sides $`\mathbf{A}`$, $`\mathbf{B}`$ and $`\mathbf{A} - \mathbf{B}`$:

```math
|\mathbf{A} - \mathbf{B}|^2 = |\mathbf{A}|^2 + |\mathbf{B}|^2 - 2\,|\mathbf{A}|\,|\mathbf{B}|\cos\theta
```

On the other hand, expanding with the rules of the dot product,

```math
|\mathbf{A} - \mathbf{B}|^2 = (\mathbf{A} - \mathbf{B}) \cdot (\mathbf{A} - \mathbf{B}) = |\mathbf{A}|^2 - 2\,\mathbf{A} \cdot \mathbf{B} + |\mathbf{B}|^2
```

Comparing the two right-hand sides gives $`\mathbf{A} \cdot \mathbf{B} = |\mathbf{A}|\,|\mathbf{B}|\cos\theta`$.

### Angles and orthogonality

Solving for the angle,

```math
\cos\theta = \frac{\mathbf{A} \cdot \mathbf{B}}{|\mathbf{A}|\,|\mathbf{B}|}
```

The sign of the dot product already says a good deal. It is positive when the angle is acute, negative when the angle is obtuse, and zero exactly when the vectors are perpendicular. That last case is the orthogonality test in the box above, and it is used constantly: to check that two vectors are perpendicular, no angle has to be found, only one sum of products.

#### Example 5: The angle between two vectors

Find the angle between $`\mathbf{A} = \langle 1, 2, 2 \rangle`$ and $`\mathbf{B} = \langle 2, -1, 2 \rangle`$.

The dot product is $`\mathbf{A} \cdot \mathbf{B} = (1)(2) + (2)(-1) + (2)(2) = 4`$, and both vectors have length $`\sqrt{9} = 3`$. So

```math
\cos\theta = \frac{4}{(3)(3)} = \frac{4}{9}, \qquad \theta = \cos^{-1}\!\left(\frac{4}{9}\right) \approx 63.6^\circ
```

By contrast, $`\langle 2, 1, -1 \rangle`$ and $`\langle 1, 1, 3 \rangle`$ are perpendicular, because $`2 + 1 - 3 = 0`$.

### Projections

Often we need to know how much of one vector lies along another: how much of a force acts in the direction of motion, or how much of the wind is a headwind. The answer is the **projection**, the shadow that $`\mathbf{A}`$ casts on the line of $`\mathbf{B}`$.

The length of the shadow, with a sign, is the **scalar component** of $`\mathbf{A}`$ along $`\mathbf{B}`$, namely $`|\mathbf{A}|\cos\theta = \dfrac{\mathbf{A} \cdot \mathbf{B}}{|\mathbf{B}|}`$. Multiplying that number by the unit vector $`\mathbf{B}/|\mathbf{B}|`$ turns it into a vector.

> **Formula (Vector projection).** The vector projection of $`\mathbf{A}`$ onto $`\mathbf{B}`$ is
>
> ```math
> \operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = \left(\frac{\mathbf{A} \cdot \mathbf{B}}{|\mathbf{B}|^2}\right)\mathbf{B}
> ```

![Two vectors A and B from a common point, with the projection of A onto B and the perpendicular dropped from the tip of A.](../../figures/c3-projection.svg)

*Figure. The projection of A onto B is the shadow A casts on the line of B. Its length is |A| cos θ = (A·B)/|B|, and what is left over is perpendicular to B.*

#### Example 6: A projection in the plane

For $`\mathbf{A} = \langle 7, 2 \rangle`$ and $`\mathbf{B} = \langle -2, -3 \rangle`$, $`\mathbf{A}\cdot\mathbf{B} = -14 - 6 = -20`$ and $`|\mathbf{B}|^2 = 4 + 9 = 13`$, so

```math
\operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = -\frac{20}{13}\,\langle -2, -3 \rangle = \left\langle \frac{40}{13},\ \frac{60}{13} \right\rangle
```

The multiplier $`-\tfrac{20}{13}`$ is negative, so the projection points in the direction opposite to $`\mathbf{B}`$. That is what a negative dot product means: the angle between the two vectors is obtuse.

#### Example 7: Splitting a vector into parallel and perpendicular parts

Write $`\mathbf{A} = \langle 4, 1, 6 \rangle`$ as the sum of a vector parallel to $`\mathbf{B} = \langle 1, 2, 2 \rangle`$ and a vector perpendicular to it.

The parallel part is the projection. Here $`\mathbf{A} \cdot \mathbf{B} = 4 + 2 + 12 = 18`$ and $`|\mathbf{B}|^2 = 9`$, so

```math
\operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = \frac{18}{9}\,\langle 1, 2, 2 \rangle = \langle 2, 4, 4 \rangle
```

The perpendicular part is whatever is left: $`\mathbf{A} - \langle 2, 4, 4 \rangle = \langle 2, -3, 2 \rangle`$. It really is perpendicular to $`\mathbf{B}`$, since $`(2)(1) + (-3)(2) + (2)(2) = 0`$. So

```math
\langle 4, 1, 6 \rangle = \underbrace{\langle 2, 4, 4 \rangle}_{\text{parallel to } \mathbf{B}} + \underbrace{\langle 2, -3, 2 \rangle}_{\text{perpendicular to } \mathbf{B}}
```

### Work

In physics, the work done by a constant force $`\mathbf{F}`$ on an object that moves through the displacement $`\mathbf{D}`$ is the component of the force along the motion, times the distance moved. That is exactly a dot product: $`W = \mathbf{F} \cdot \mathbf{D}`$.

For instance, if the force $`\mathbf{F} = \langle 3, 4, 2 \rangle`$ (in newtons) moves an object from $`(1, 0, 2)`$ to $`(5, 3, 2)`$ (in meters), the displacement is $`\mathbf{D} = \langle 4, 3, 0 \rangle`$ and the work is $`W = 12 + 12 + 0 = 24`$ joules. The vertical part of the force does no work, because nothing moved vertically. Chapter 16 extends this idea to forces that vary along curved paths.

## 12.4 Cross Product, Areas & Volumes

The dot product of two vectors is a number. In three dimensions there is a second product whose value is a *vector*, perpendicular to both factors. It is the tool for finding normals to planes, areas, volumes, and later the rotation of a fluid.

> **Definition (Cross product).**
>
> ```math
> \mathbf{A} \times \mathbf{B} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \end{vmatrix} = \langle a_2 b_3 - a_3 b_2,\ a_3 b_1 - a_1 b_3,\ a_1 b_2 - a_2 b_1 \rangle
> ```

The determinant is only a memory aid, expanded along its first row: each component is a $`2 \times 2`$ determinant made from the other two columns, and the middle one carries a minus sign.

#### Example 8: Computing a cross product

Find $`\mathbf{A} \times \mathbf{B}`$ for $`\mathbf{A} = \langle 2, 1, -1 \rangle`$ and $`\mathbf{B} = \langle 1, 3, 2 \rangle`$.

```math
\mathbf{A} \times \mathbf{B} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 2 & 1 & -1 \\ 1 & 3 & 2 \end{vmatrix} = \mathbf{i}\,\big((1)(2) - (-1)(3)\big) - \mathbf{j}\,\big((2)(2) - (-1)(1)\big) + \mathbf{k}\,\big((2)(3) - (1)(1)\big)
```

```math
\mathbf{A} \times \mathbf{B} = 5\,\mathbf{i} - 5\,\mathbf{j} + 5\,\mathbf{k} = \langle 5, -5, 5 \rangle
```

Always check a cross product with two dot products, which should both be zero: $`\langle 5, -5, 5 \rangle \cdot \langle 2, 1, -1 \rangle = 10 - 5 - 5 = 0`$ and $`\langle 5, -5, 5 \rangle \cdot \langle 1, 3, 2 \rangle = 5 - 15 + 10 = 0`$.

### What the cross product means

Three facts describe $`\mathbf{A} \times \mathbf{B}`$ completely.

* **Its direction is perpendicular to both $`\mathbf{A}`$ and $`\mathbf{B}`$.** The check in Example 8 works in general: the dot products of the component formula with $`\mathbf{A}`$ and with $`\mathbf{B}`$ cancel to zero.

* **Of the two perpendicular directions, it takes the one given by the right-hand rule.** Curl the fingers of your right hand from $`\mathbf{A}`$ toward $`\mathbf{B}`$; your thumb points along $`\mathbf{A} \times \mathbf{B}`$. So $`\mathbf{i} \times \mathbf{j} = \mathbf{k}`$, $`\mathbf{j} \times \mathbf{k} = \mathbf{i}`$ and $`\mathbf{k} \times \mathbf{i} = \mathbf{j}`$.

* **Its length is $`|\mathbf{A}|\,|\mathbf{B}|\sin\theta`$**, the area of the parallelogram with sides $`\mathbf{A}`$ and $`\mathbf{B}`$.

The order of the factors matters. Reversing it reverses the thumb: $`\mathbf{B} \times \mathbf{A} = -(\mathbf{A} \times \mathbf{B})`$. In particular $`\mathbf{A} \times \mathbf{A} = \mathbf{0}`$, and more generally **the cross product of parallel vectors is the zero vector**, because the parallelogram they span has no area. The cross product is distributive over addition, but it is not associative: $`(\mathbf{A} \times \mathbf{B}) \times \mathbf{C}`$ and $`\mathbf{A} \times (\mathbf{B} \times \mathbf{C})`$ are usually different.

### Areas

> **Formula (Areas and volumes).**
>
> * **Parallelogram Area:** $`|\mathbf{A} \times \mathbf{B}| = |\mathbf{A}|\,|\mathbf{B}|\sin\theta`$.
>
> * **Parallelepiped Volume (Box Product):** $`V = \big|\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})\big|`$ (tetrahedron volume $`= \frac{1}{6}V`$).

![A parallelogram spanned by vectors A and B, with its height drawn in.](../../figures/c3-cross-area.svg)

*Figure. The length of A × B is the area of the parallelogram on A and B: base |A| times height |B| sin θ. The vector itself points straight out of the page.*

A triangle with two sides $`\mathbf{A}`$ and $`\mathbf{B}`$ is half of the parallelogram, so its area is $`\tfrac{1}{2}|\mathbf{A} \times \mathbf{B}|`$.

#### Example 9: The area of a parallelogram

For $`\mathbf{A} = \langle -6, 0, 3 \rangle`$ and $`\mathbf{B} = \langle 2, 2, 4 \rangle`$, the three components of the cross product are $`(0)(4) - (3)(2) = -6`$, then $`(3)(2) - (-6)(4) = 30`$, then $`(-6)(2) - (0)(2) = -12`$. So $`\mathbf{A} \times \mathbf{B} = \langle -6, 30, -12 \rangle`$ and

```math
\text{Area} = \sqrt{36 + 900 + 144} = \sqrt{1080} = 6\sqrt{30}
```

#### Example 10: The area of a triangle in space

Find the area of the triangle with vertices $`P(1, 0, 0)`$, $`Q(0, 2, 0)`$ and $`R(0, 0, 3)`$.

Two sides of the triangle are $`\overrightarrow{PQ} = \langle -1, 2, 0 \rangle`$ and $`\overrightarrow{PR} = \langle -1, 0, 3 \rangle`$. Their cross product is

```math
\overrightarrow{PQ} \times \overrightarrow{PR} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ -1 & 2 & 0 \\ -1 & 0 & 3 \end{vmatrix} = \langle 6, 3, 2 \rangle
```

with length $`\sqrt{36 + 9 + 4} = 7`$. The area of the triangle is $`\tfrac{7}{2}`$. The vector $`\langle 6, 3, 2 \rangle`$ will be useful again in Section 12.5: it is perpendicular to the plane of the triangle.

### Volumes and the box product

Three vectors $`\mathbf{u}`$, $`\mathbf{v}`$, $`\mathbf{w}`$ drawn from one point span a slanted box, a **parallelepiped**. Its base is the parallelogram on $`\mathbf{v}`$ and $`\mathbf{w}`$, with area $`|\mathbf{v} \times \mathbf{w}|`$, and its height is the component of $`\mathbf{u}`$ along the perpendicular direction $`\mathbf{v} \times \mathbf{w}`$. Base times height is the absolute value of the **box product** (or *scalar triple product*) $`\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})`$. It can be computed in one step as the determinant whose rows are the three vectors.

#### Example 11: The volume of a parallelepiped

Find the volume of the parallelepiped spanned by $`\mathbf{u} = \langle 1, 2, 0 \rangle`$, $`\mathbf{v} = \langle 0, 1, 3 \rangle`$ and $`\mathbf{w} = \langle 2, 0, 1 \rangle`$.

```math
\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = \begin{vmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{vmatrix} = 1\,(1 - 0) - 2\,(0 - 6) + 0 = 13
```

The volume is $`13`$. The tetrahedron with the same three edges has one sixth of that volume, $`\tfrac{13}{6}`$.

The box product also gives a test: three vectors lie in one plane exactly when the box they span is flat, that is, when their box product is zero. The vectors $`\langle 1, 2, 3 \rangle`$, $`\langle 4, 5, 6 \rangle`$ and $`\langle 7, 8, 9 \rangle`$ are an example, since

```math
\begin{vmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{vmatrix} = 1\,(45 - 48) - 2\,(36 - 42) + 3\,(32 - 35) = -3 + 12 - 9 = 0
```

## 12.5 Lines, Planes & Quadric Surfaces

With the two products in hand we can write equations for the basic objects of space. A line is fixed by a point and a direction. A plane is fixed by a point and a *perpendicular* direction.

> **Formula (Lines and planes).**
>
> * **Line** through $`\mathbf{r}_0`$ parallel to $`\mathbf{v} = \langle a, b, c \rangle`$: $`\mathbf{r}(t) = \mathbf{r}_0 + t\mathbf{v}`$.
>
> * **Plane** through $`(x_0, y_0, z_0)`$ with normal $`\mathbf{n} = \langle a, b, c \rangle`$:
>
> ```math
> a(x - x_0) + b(y - y_0) + c(z - z_0) = 0
> ```

### Lines

To reach any point of a line, start at a known point of it, with position vector $`\mathbf{r}_0 = \langle x_0, y_0, z_0 \rangle`$, and travel some multiple $`t`$ of the direction vector $`\mathbf{v}`$. Written one component at a time, the vector equation $`\mathbf{r}(t) = \mathbf{r}_0 + t\mathbf{v}`$ becomes the **parametric equations** of the line:

```math
x = x_0 + at, \qquad y = y_0 + bt, \qquad z = z_0 + ct
```

If $`t`$ is thought of as time, these describe a point moving along the line at constant velocity $`\mathbf{v}`$. The same line has many such descriptions, because any point on it may serve as $`\mathbf{r}_0`$ and any nonzero multiple of $`\mathbf{v}`$ as the direction.

#### Example 12: The line through two points

Find the line through $`P(1, -2, 4)`$ and $`Q(3, 1, 2)`$, and the point where it crosses the $`xy`$-plane.

A direction vector is $`\overrightarrow{PQ} = \langle 2, 3, -2 \rangle`$, so starting from $`P`$,

```math
\mathbf{r}(t) = \langle 1 + 2t,\ -2 + 3t,\ 4 - 2t \rangle
```

At $`t = 0`$ the point is $`P`$ and at $`t = 1`$ it is $`Q`$. The line meets the $`xy`$-plane where $`z = 0`$, that is, where $`4 - 2t = 0`$, so $`t = 2`$ and the point is $`(5, 4, 0)`$.

Two lines in the plane either meet or are parallel. In space there is a third possibility: they can be **skew**, neither parallel nor meeting, like a road and the overpass that crosses it. The line $`\langle s,\ 1 + s,\ 3s \rangle`$ is skew to the line of Example 12. Their directions $`\langle 1, 1, 3 \rangle`$ and $`\langle 2, 3, -2 \rangle`$ are not parallel; and matching the first two coordinates, $`1 + 2t = s`$ and $`-2 + 3t = 1 + s`$, forces $`t = 4`$ and $`s = 9`$, where the third coordinates are $`-4`$ and $`27`$. The lines pass each other without touching.

### Planes

A plane has many directions in it, but only one direction perpendicular to it. A vector $`\mathbf{n}`$ in that direction is a **normal vector** of the plane. A point $`(x, y, z)`$ lies in the plane exactly when the vector from the known point $`(x_0, y_0, z_0)`$ to it is perpendicular to $`\mathbf{n}`$:

```math
\mathbf{n} \cdot \langle x - x_0,\ y - y_0,\ z - z_0 \rangle = 0
```

which is the equation in the box. Multiplied out it takes the form $`ax + by + cz = d`$, and the lesson is worth remembering in that form too: **the coefficients of $`x`$, $`y`$, $`z`$ in the equation of a plane are the components of a normal vector.**

#### Example 13: The plane through three points

Find the plane through $`P(1, 0, 0)`$, $`Q(0, 2, 0)`$ and $`R(0, 0, 3)`$.

The vectors $`\overrightarrow{PQ}`$ and $`\overrightarrow{PR}`$ lie in the plane, so their cross product is normal to it. Example 10 found $`\overrightarrow{PQ} \times \overrightarrow{PR} = \langle 6, 3, 2 \rangle`$. Using the point $`P`$,

```math
6(x - 1) + 3(y - 0) + 2(z - 0) = 0, \qquad \text{that is,} \qquad 6x + 3y + 2z = 6
```

All three points satisfy the equation, as they should: each gives $`6 = 6`$.

### Distances and angles

> **Formula (Distance and angle).**
>
> * **Point-to-Plane Distance:** $`D = \dfrac{|a x_1 + b y_1 + c z_1 + d|}{\sqrt{a^2 + b^2 + c^2}}`$ for $`ax + by + cz + d = 0`$.
>
> * **Angle Between Planes:** $`\cos\theta = \dfrac{|\mathbf{n}_1 \cdot \mathbf{n}_2|}{|\mathbf{n}_1|\,|\mathbf{n}_2|}`$.

The distance formula is a projection in disguise. Take any point $`P_0`$ in the plane. The distance from $`P_1`$ to the plane is the length of the shadow that $`\overrightarrow{P_0P_1}`$ casts on the normal direction, $`|\mathbf{n} \cdot \overrightarrow{P_0P_1}|/|\mathbf{n}|`$, and since $`P_0`$ satisfies the equation of the plane, the numerator simplifies to $`|ax_1 + by_1 + cz_1 + d|`$.

The angle between two planes is the angle between their normals. Two planes are parallel when their normals are parallel, and perpendicular when their normals are: $`\mathbf{n}_1 \cdot \mathbf{n}_2 = 0`$.

#### Example 14: The distance from a point to a plane

Find the distance from $`(3, 1, -2)`$ to the plane $`6x + 3y + 2z = 6`$ of Example 13.

Write the plane as $`6x + 3y + 2z - 6 = 0`$. Then

```math
D = \frac{|(6)(3) + (3)(1) + (2)(-2) - 6|}{\sqrt{36 + 9 + 4}} = \frac{11}{7}
```

#### Example 15: Two planes, their angle and their line of intersection

Find the angle between the planes $`x + y + z = 1`$ and $`x - 2y + 3z = 1`$, and the line in which they meet.

The normals are $`\mathbf{n}_1 = \langle 1, 1, 1 \rangle`$ and $`\mathbf{n}_2 = \langle 1, -2, 3 \rangle`$, with $`\mathbf{n}_1 \cdot \mathbf{n}_2 = 1 - 2 + 3 = 2`$. So

```math
\cos\theta = \frac{2}{\sqrt{3}\,\sqrt{14}} = \frac{2}{\sqrt{42}}, \qquad \theta \approx 72.0^\circ
```

The line of intersection lies in both planes, so it is perpendicular to both normals. Its direction is therefore their cross product:

```math
\mathbf{n}_1 \times \mathbf{n}_2 = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 1 & 1 & 1 \\ 1 & -2 & 3 \end{vmatrix} = \langle 5, -2, -3 \rangle
```

For a point on the line, set $`z = 0`$ in both equations: $`x + y = 1`$ and $`x - 2y = 1`$ give $`y = 0`$, $`x = 1`$. The line is $`\mathbf{r}(t) = \langle 1 + 5t,\ -2t,\ -3t \rangle`$. Substituting into either plane confirms it; in the second, $`(1 + 5t) + 4t - 9t = 1`$ for every $`t`$.

### Quadric surfaces

Planes are the surfaces with equations of the first degree. The surfaces with equations of the second degree are the **quadric surfaces**, the three-dimensional relatives of the ellipse, parabola and hyperbola.

* **Quadric Surfaces:** Ellipsoids, elliptic/hyperbolic paraboloids, cones, and hyperboloids of one or two sheets are identified by inspecting their coordinate-plane **traces** (e.g., setting $`z = 0`$ in $`3x^2 + 3y^2 - 7z^2 = 7`$ yields the circle $`x^2 + y^2 = \frac{7}{3}`$).

A **trace** is the curve in which the surface meets a plane, usually a coordinate plane or a plane parallel to one. Each trace is a conic section, and a few of them are enough to see the whole surface. The six standard types, in their simplest positions, are these.

| Surface | Equation | Horizontal traces ($`z = k`$) | Vertical traces |
|---|---|---|---|
| **Ellipsoid** | $`\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} = 1`$ | ellipses | ellipses |
| **Elliptic paraboloid** | $`z = \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2}`$ | ellipses, for $`k \gt 0`$ | parabolas opening upward |
| **Hyperbolic paraboloid** | $`z = \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2}`$ | hyperbolas | parabolas, opening up in one direction and down in the other |
| **Cone** | $`z^2 = \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2}`$ | ellipses | pairs of lines through the origin, or hyperbolas |
| **Hyperboloid of one sheet** | $`\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} - \dfrac{z^2}{c^2} = 1`$ | ellipses, for every $`k`$ | hyperbolas |
| **Hyperboloid of two sheets** | $`\dfrac{z^2}{c^2} - \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1`$ | ellipses, only for $`\vert k \vert \gt c`$ | hyperbolas |

The hyperbolic paraboloid is the saddle that will reappear in Chapter 14. The two hyperboloids differ in a way the traces make plain: the first has a horizontal trace at every height, so it is in one piece, while the second has none for $`\vert z \vert \lt c`$, so it is in two.

#### Example 16: Identifying two quadric surfaces

*The surface $`3x^2 + 3y^2 - 7z^2 = 7`$.* Its trace in the $`xy`$-plane is the circle $`x^2 + y^2 = \tfrac{7}{3}`$. At any other height $`z = k`$ the trace is again a circle, $`x^2 + y^2 = \tfrac{7}{3}(1 + k^2)`$, and it grows as $`|k|`$ grows. In the plane $`x = 0`$ the trace is the hyperbola $`3y^2 - 7z^2 = 7`$. Circles at every height and hyperbolas in the vertical planes: this is a hyperboloid of one sheet, shaped like a cooling tower with the $`z`$-axis as its axis.

*The surface $`x^2 + 4y^2 - 8y - z = 0`$.* Solve for $`z`$ and complete the square in $`y`$:

```math
z = x^2 + 4(y^2 - 2y) = x^2 + 4(y - 1)^2 - 4
```

This is an elliptic paraboloid, a bowl opening upward, with its lowest point at $`(0, 1, -4)`$. Its horizontal traces $`x^2 + 4(y - 1)^2 = k + 4`$ are ellipses for $`k \gt -4`$.

A surface whose equation is missing one variable entirely, like $`x^2 + y^2 = 1`$ in Section 12.1 or $`z = y^2`$, is a **cylinder**: the curve in the plane of the two variables that do appear, moved along the direction of the third.
