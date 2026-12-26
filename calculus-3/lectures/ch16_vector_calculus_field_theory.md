# Chapter 16: Vector Calculus, Field Theory & Differential Forms

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 16.1 Vector Fields, Line Integrals & Conservative Fields

For a vector field $`\mathbf{F} = \langle P, Q, R \rangle`$ along a smooth curve $`C: \mathbf{r}(t)`$ ($`a \le t \le b`$):

* **Scalar Line Integral:** $`\displaystyle \int_C f\,ds = \int_a^b f(\mathbf{r}(t))\,|\mathbf{r}'(t)|\,dt`$

* **Work (Vector Line Integral):** $`\displaystyle W = \int_C \mathbf{F} \cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t)\,dt`$

* **Fundamental Theorem for Line Integrals:** If $`\mathbf{F} = \nabla\phi`$ is conservative, then $`\displaystyle \int_C \nabla\phi \cdot d\mathbf{r} = \phi(\mathbf{r}(b)) - \phi(\mathbf{r}(a))`$ (path-independent, and $`\oint_C \mathbf{F}\cdot d\mathbf{r} = 0`$ on every closed loop).

![A swirling vector field with a counter-clockwise circular path drawn through it.](../../figures/c3-vector-field.svg)

*Figure. The rotation field F = ⟨−y, x⟩ with a circle traversed counter-clockwise. The field is tangent to the path all the way round, so the work ∮ F·dr is as large as it can be: here 2π.*

## 16.2 Green's Theorem in the Plane

For a positively oriented simple closed curve $`C = \partial D`$ enclosing a simply connected planar region $`D`$:

```math
\oint_C (P\,dx + Q\,dy) = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA
```

![A region D with its boundary curve oriented counter-clockwise and small counter-clockwise loops filling the interior.](../../figures/c3-greens.svg)

*Figure. Green's Theorem: the circulation around the boundary C equals the total of all the tiny circulations (the curl) inside D. Interior edges are traversed twice in opposite directions and cancel, leaving only the boundary.*

## 16.3 Curl, Divergence & Parametric Surface Flux

```math
\operatorname{curl}\mathbf{F} = \nabla \times \mathbf{F} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \partial_x & \partial_y & \partial_z \\ P & Q & R \end{vmatrix}, \qquad \operatorname{div}\mathbf{F} = \nabla \cdot \mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}
```

* **Fundamental Vector Identities:** $`\nabla \times (\nabla f) = \mathbf{0}`$ and $`\nabla \cdot (\nabla \times \mathbf{F}) = 0`$.

* **Surface Flux Integral:** For a parametric surface $`\mathbf{r}(u, v)`$ with normal $`\mathbf{r}_u \times \mathbf{r}_v`$:

```math
\iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D \mathbf{F}(\mathbf{r}(u, v)) \cdot (\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv
```

## 16.4 Stokes' Theorem & the Divergence Theorem (Gauss's Theorem)

* **Stokes' Theorem** (circulation around boundary $`\partial S`$ equals surface flux of curl):

```math
\oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_S (\nabla \times \mathbf{F}) \cdot d\mathbf{S}
```

* **Divergence Theorem** (outward flux across closed surface $`\partial E`$ equals triple integral of divergence):

```math
\iint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_E (\nabla \cdot \mathbf{F})\,dV
```

---

## 16.5 Epilogue: Grand Unification via Differential Forms

Following Reyer Sjamaar's *Manifolds and Differential Forms* (supplementary reading), all five fundamental theorems of single- and multivariable calculus—FTC, Fundamental Theorem for Line Integrals, Green's Theorem, Stokes' Theorem, and Gauss's Divergence Theorem—are special cases of one equation on an $`n`$-dimensional oriented manifold $`\Omega`$ with boundary $`\partial\Omega`$:

```math
\int_{\partial\Omega} \omega = \int_{\Omega} d\omega
```

Moreover, the two vector identities $`\operatorname{curl}(\nabla f) = \mathbf{0}`$ and $`\operatorname{div}(\operatorname{curl}\mathbf{F}) = 0`$ collapse into the single exterior-calculus identity **$`d^2 = 0`$** (the boundary of a boundary is empty). *(Explore Green's, Stokes', and Gauss's Theorems computationally in **Calculus III, Labs 4 & 5**.)*
