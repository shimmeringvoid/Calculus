# Chapter 15: Multiple Integrals & Coordinate Transformations

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 15.1 Double Integrals & Fubini's Theorem

For a continuous function $`f(x, y)`$ on $`R = [a, b] \times [c, d]`$:

```math
\iint_R f(x, y)\,dA = \int_a^b \int_c^d f(x, y)\,dy\,dx = \int_c^d \int_a^b f(x, y)\,dx\,dy
```

Over general Type I ($`g_1(x) \le y \le g_2(x)`$) or Type II ($`h_1(y) \le x \le h_2(y)`$) regions, reversing the order of integration often turns an unsolvable inner integral into an elementary one.

![A region between a parabola and a line, with one vertical strip drawn from the lower curve to the upper curve.](../../figures/c3-region.svg)

*Figure. Setting up an iterated integral: hold x fixed and let y run up a vertical strip from the lower curve to the upper one; then let x sweep the strips across the region.*

## 15.2 Polar, Cylindrical & Spherical Coordinates

| Coordinate System | Transformation | Volume / Area Element | Typical Bounds |
|---|---|---|---|
| **Polar (2D)** | $`x = r\cos\theta,\ y = r\sin\theta`$ | $`dA = r\,dr\,d\theta`$ | $`r \ge 0,\ 0 \le \theta \le 2\pi`$ |
| **Cylindrical (3D)** | $`x = r\cos\theta,\ y = r\sin\theta,\ z = z`$ | $`dV = r\,dz\,dr\,d\theta`$ | $`r \ge 0,\ 0 \le \theta \le 2\pi`$ |
| **Spherical (3D)** | $`x = \rho\sin\phi\cos\theta,\ y = \rho\sin\phi\sin\theta,\ z = \rho\cos\phi`$ | $`dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta`$ | $`\rho \ge 0,\ 0 \le \phi \le \pi,\ 0 \le \theta \le 2\pi`$ |

![A small polar patch bounded by two circular arcs and two rays, with its sides labelled dr and r d-theta.](../../figures/c3-polar-element.svg)

*Figure. Why the extra r appears in polar integrals: the patch between r and r + dr, θ and θ + dθ is nearly a rectangle with sides dr and r dθ, so dA = r dr dθ. Patches farther out are bigger.*

## 15.3 General Change of Variables & the Jacobian Determinant

Under a smooth one-to-one mapping $`(u, v) \mapsto (x(u, v), y(u, v))`$, the local area scaling factor is the absolute value of the **Jacobian determinant**:

```math
J(u, v) = \frac{\partial(x, y)}{\partial(u, v)} = \begin{vmatrix} \dfrac{\partial x}{\partial u} & \dfrac{\partial x}{\partial v} \\[8pt] \dfrac{\partial y}{\partial u} & \dfrac{\partial y}{\partial v} \end{vmatrix}
```

```math
\iint_R f(x, y)\,dx\,dy = \iint_S f\big(x(u, v), y(u, v)\big)\,\left|\frac{\partial(x, y)}{\partial(u, v)}\right|\,du\,dv
```

*(Compute symbolic Jacobians and visualize 3D integration solids in **Calculus III, Lab 3**.)*
