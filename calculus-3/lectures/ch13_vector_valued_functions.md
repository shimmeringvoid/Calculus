# Chapter 13: Vector-Valued Functions and Motion in Space

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 13.1 Space Curves, Derivatives & Integrals

A **vector-valued function** $`\mathbf{r}(t) = \langle f(t), g(t), h(t) \rangle`$ traces a space curve in $`\mathbb{R}^3`$. Differentiation and integration operate component-wise:

* **Velocity:** $`\mathbf{v}(t) = \mathbf{r}'(t)`$ (speed $`v(t) = |\mathbf{v}(t)|`$)

* **Acceleration:** $`\mathbf{a}(t) = \mathbf{v}'(t) = \mathbf{r}''(t)`$

* **Jerk:** $`\mathbf{J}(t) = \mathbf{a}'(t) = \mathbf{r}'''(t)`$

## 13.2 Arc Length & Arc-Length Parametrization

```math
L = \int_a^b |\mathbf{r}'(t)|\,dt, \qquad s(t) = \int_a^t |\mathbf{r}'(u)|\,du \implies \frac{ds}{dt} = |\mathbf{v}(t)|
```

## 13.3 The Frenet-Serret Moving Frame $`(\mathbf{T}, \mathbf{N}, \mathbf{B})`$

At any regular point along a smooth curve, three mutually orthogonal unit vectors form an orthonormal frame that travels with the particle:

1. **Unit Tangent:** $`\mathbf{T}(t) = \dfrac{\mathbf{r}'(t)}{|\mathbf{r}'(t)|}`$

2. **Principal Unit Normal:** $`\mathbf{N}(t) = \dfrac{\mathbf{T}'(t)}{|\mathbf{T}'(t)|}`$ *(points toward the center of curvature)*

3. **Unit Binormal:** $`\mathbf{B}(t) = \mathbf{T}(t) \times \mathbf{N}(t)`$ *(orthogonal to the osculating plane)*

![A helix winding around a vertical axis, with the unit tangent and unit normal vectors drawn at one point.](../../figures/c3-helix.svg)

*Figure. A helix with part of its moving frame: at every point the unit tangent T points along the motion and the unit normal N points toward the axis, the way the curve is turning.*

## 13.4 Curvature, Torsion & Acceleration Components

* **Curvature** (rate at which the curve bends):

```math
\kappa(t) = \frac{|\mathbf{T}'(t)|}{|\mathbf{r}'(t)|} = \frac{|\mathbf{v}(t) \times \mathbf{a}(t)|}{|\mathbf{v}(t)|^3}
```

* **Torsion** (rate at which the curve twists out of its osculating plane):

```math
\tau(t) = \frac{\big(\mathbf{v}(t) \times \mathbf{a}(t)\big) \cdot \mathbf{J}(t)}{|\mathbf{v}(t) \times \mathbf{a}(t)|^2}
```

* **Tangential & Normal Acceleration:** $`\mathbf{a} = a_T\mathbf{T} + a_N\mathbf{N}`$, where:

```math
a_T = \frac{dv}{dt} = \frac{\mathbf{v} \cdot \mathbf{a}}{|\mathbf{v}|}, \qquad a_N = \kappa v^2 = \frac{|\mathbf{v} \times \mathbf{a}|}{|\mathbf{v}|}
```

*(Explore 3D helix trajectories and the moving Frenet-Serret frame interactively with Plotly in **Calculus III, Lab 1**.)*
