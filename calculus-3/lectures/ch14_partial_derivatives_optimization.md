# Chapter 14: Partial Derivatives, Gradients & Multivariable Optimization

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 14.1 Partial Derivatives, Tangent Planes & the Chain Rule

* **Partial Derivatives:** $`f_x = \frac{\partial f}{\partial x}`$ differentiates with respect to $`x`$ holding other variables constant. By **Clairaut's Theorem**, if mixed partials are continuous, $`f_{xy} = f_{yx}`$.

* **Tangent Plane & Linearization** to $`z = f(x, y)`$ at $`(x_0, y_0, z_0)`$:

```math
L(x, y) = f(x_0, y_0) + f_x(x_0, y_0)(x - x_0) + f_y(x_0, y_0)(y - y_0)
```

* **Matrix Chain Rule (Jacobians):** For $`\mathbf{h} = \mathbf{f} \circ \mathbf{g}`$, $`D(\mathbf{f} \circ \mathbf{g}) = D\mathbf{f}(\mathbf{g})\cdot D\mathbf{g}`$.

## 14.2 Gradient Vector & Directional Derivatives

```math
\nabla f(x, y, z) = \left\langle \frac{\partial f}{\partial x},\ \frac{\partial f}{\partial y},\ \frac{\partial f}{\partial z} \right\rangle, \qquad D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u} = |\nabla f|\cos\theta \quad (|\mathbf{u}| = 1)
```

* $`\nabla f`$ points in the direction of **steepest ascent** (max rate $`= |\nabla f|`$) and is **orthogonal to level curves/surfaces** $`f = c`$.

![Elliptical level curves of a function of two variables with gradient arrows crossing them at right angles.](../../figures/c3-gradient.svg)

*Figure. Level curves of f(x, y) = x² + 2y² with gradient vectors. The gradient is everywhere perpendicular to the level curve through its foot and points uphill; where the level curves crowd together it is long.*

## 14.3 Unconstrained Optimization (Second Derivative / Hessian Test)

At a critical point $`(x_0, y_0)`$ where $`\nabla f = \mathbf{0}`$, let $`D = \det(H) = f_{xx}f_{yy} - (f_{xy})^2`$:

1. $`D \gt 0`$ and $`f_{xx} \gt 0 \implies`$ **Local Minimum**

2. $`D \gt 0`$ and $`f_{xx} \lt 0 \implies`$ **Local Maximum**

3. $`D \lt 0 \implies`$ **Saddle Point**

4. $`D = 0 \implies`$ Inconclusive

## 14.4 Constrained Optimization (Lagrange Multipliers)

To extremize $`f(x, y, z)`$ subject to $`g(x, y, z) = k`$, solve the system:

```math
\nabla f(x, y, z) = \lambda\,\nabla g(x, y, z) \qquad \text{and} \qquad g(x, y, z) = k
```

![A circle with parallel level lines of x + y; one line is tangent to the circle, and the two gradient vectors at the point of tangency are parallel.](../../figures/c3-lagrange.svg)

*Figure. Lagrange multipliers in one picture: to make f = x + y as large as possible on the circle, slide the level line f = c outward until it last touches. At that tangency ∇f and ∇g point the same way.*

---

## 14.5 Special Supplement: Multi-Layer Refraction (Snell's Law from Fermat's Principle)

**Fermat's Principle of Least Time** states that light travels between source $`S(0, y_0)`$ and detector $`P(X, y_{N+1})`$ across $`N`$ optical layers (with refractive indices $`n_i`$ and light speeds $`v_i = c/n_i`$) along the path minimizing total travel time:

```math
T(x_1, x_2, \dots, x_N) = \sum_{i=1}^{N+1} \frac{\sqrt{(x_i - x_{i-1})^2 + (y_i - y_{i-1})^2}}{v_i}
```

Setting $`\dfrac{\partial T}{\partial x_i} = 0`$ at each horizontal interface $`y = y_i`$ gives:

```math
\begin{aligned}
& \frac{x_i - x_{i-1}}{v_i\,d_i} - \frac{x_{i+1} - x_i}{v_{i+1}\,d_{i+1}} = 0 \\
&\implies \frac{\sin\theta_i}{v_i} = \frac{\sin\theta_{i+1}}{v_{i+1}} \\
&\implies n_i\sin\theta_i = n_{i+1}\sin\theta_{i+1}
\end{aligned}
```

This derives **Snell's Law** across arbitrary $`N`$-layered optical media! *(Verify numerically in **Calculus III, Lab 2**.)*
