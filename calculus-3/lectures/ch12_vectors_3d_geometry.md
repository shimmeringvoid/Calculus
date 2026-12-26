# Chapter 12: Vectors and the Geometry of Space

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 12.1 Three-Dimensional Coordinate Systems & Distance

In $`\mathbb{R}^3`$, three mutually perpendicular axes $`(x, y, z)`$ meet at the origin $`O(0, 0, 0)`$.

* **Distance Formula:** $`d(P_1, P_2) = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2 + (z_2 - z_1)^2}`$

* **Sphere:** $`(x - h)^2 + (y - k)^2 + (z - l)^2 = r^2`$ (center $`(h, k, l)`$, radius $`r`$).

## 12.2 Vectors & Unit Vectors

A vector $`\mathbf{v} = \langle v_1, v_2, v_3 \rangle`$ has magnitude $`|\mathbf{v}| = \sqrt{v_1^2 + v_2^2 + v_3^2}`$. The **unit vector** in the direction of $`\mathbf{v} \neq \mathbf{0}`$ is:

```math
\mathbf{u} = \frac{\mathbf{v}}{|\mathbf{v}|}
```

* **Example:** For $`\mathbf{v} = \langle -5, 3 \rangle`$, $`|\mathbf{v}| = \sqrt{34}`$ and $`\mathbf{u} = \left\langle -\dfrac{5}{\sqrt{34}},\ \dfrac{3}{\sqrt{34}} \right\rangle`$.

## 12.3 Dot Product, Angles & Projections

```math
\mathbf{A} \cdot \mathbf{B} = a_1 b_1 + a_2 b_2 + a_3 b_3 = |\mathbf{A}|\,|\mathbf{B}|\cos\theta
```

* **Orthogonality:** $`\mathbf{A} \perp \mathbf{B} \iff \mathbf{A} \cdot \mathbf{B} = 0`$.

* **Vector Projection of $`\mathbf{A}`$ onto $`\mathbf{B}`$:**

```math
\operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = \left(\frac{\mathbf{A} \cdot \mathbf{B}}{|\mathbf{B}|^2}\right)\mathbf{B}
```

* **Example:** For $`\mathbf{A} = \langle 7, 2 \rangle`$ and $`\mathbf{B} = \langle -2, -3 \rangle`$, $`\mathbf{A}\cdot\mathbf{B} = -20`$ and $`|\mathbf{B}|^2 = 13`$, so $`\operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = \left\langle \dfrac{40}{13},\ \dfrac{60}{13} \right\rangle`$.

![Two vectors A and B from a common point, with the projection of A onto B and the perpendicular dropped from the tip of A.](../../figures/c3-projection.svg)

*Figure. The projection of A onto B is the shadow A casts on the line of B. Its length is |A| cos θ = (A·B)/|B|, and what is left over is perpendicular to B.*

## 12.4 Cross Product, Areas & Volumes

```math
\mathbf{A} \times \mathbf{B} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \end{vmatrix} = \langle a_2 b_3 - a_3 b_2,\ a_3 b_1 - a_1 b_3,\ a_1 b_2 - a_2 b_1 \rangle
```

* **Parallelogram Area:** $`|\mathbf{A} \times \mathbf{B}| = |\mathbf{A}|\,|\mathbf{B}|\sin\theta`$.

* **Parallelepiped Volume (Box Product):** $`V = \big|\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})\big|`$ (tetrahedron volume $`= \frac{1}{6}V`$).

* **Example:** For $`\mathbf{A} = \langle -6, 0, 3 \rangle`$ and $`\mathbf{B} = \langle 2, 2, 4 \rangle`$, $`\mathbf{A} \times \mathbf{B} = \langle -6, 30, -12 \rangle`$ and $`\text{Area} = \sqrt{1080} = 6\sqrt{30}`$.

![A parallelogram spanned by vectors A and B, with its height drawn in.](../../figures/c3-cross-area.svg)

*Figure. The length of A × B is the area of the parallelogram on A and B: base |A| times height |B| sin θ. The vector itself points straight out of the page.*

## 12.5 Lines, Planes & Quadric Surfaces

* **Line** through $`\mathbf{r}_0`$ parallel to $`\mathbf{v} = \langle a, b, c \rangle`$: $`\mathbf{r}(t) = \mathbf{r}_0 + t\mathbf{v}`$.

* **Plane** through $`(x_0, y_0, z_0)`$ with normal $`\mathbf{n} = \langle a, b, c \rangle`$:

```math
a(x - x_0) + b(y - y_0) + c(z - z_0) = 0
```

* **Point-to-Plane Distance:** $`D = \dfrac{|a x_1 + b y_1 + c z_1 + d|}{\sqrt{a^2 + b^2 + c^2}}`$ for $`ax + by + cz + d = 0`$.

* **Angle Between Planes:** $`\cos\theta = \dfrac{|\mathbf{n}_1 \cdot \mathbf{n}_2|}{|\mathbf{n}_1|\,|\mathbf{n}_2|}`$.

* **Quadric Surfaces:** Ellipsoids, elliptic/hyperbolic paraboloids, cones, and hyperboloids of one or two sheets are identified by inspecting their coordinate-plane **traces** (e.g., setting $`z = 0`$ in $`3x^2 + 3y^2 - 7z^2 = 7`$ yields the circle $`x^2 + y^2 = \frac{7}{3}`$).
