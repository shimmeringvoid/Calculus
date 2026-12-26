# Chapter 9, Section 9.2: Polar Equations and Graphs

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Open-Source Curriculum Extension (aligned with Prof. Rafael Espericueta's Course Map)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

The graph of a polar equation $`r = f(\theta)`$ consists of all points $`P`$ having at least one polar representation $`(r, \theta)`$ that satisfies the equation.

## 1. Symmetry Tests for Polar Curves

A polar curve $`r = f(\theta)`$ is symmetric about:

* **The $`x`$-axis (polar axis)** if replacing $`\theta \to -\theta`$ yields an equivalent equation (e.g., functions of $`\cos\theta`$).

* **The $`y`$-axis ($`\theta = \pi/2`$)** if replacing $`\theta \to \pi - \theta`$ yields an equivalent equation (e.g., functions of $`\sin\theta`$).

* **The origin (pole)** if replacing $`r \to -r`$ or $`\theta \to \theta + \pi`$ yields an equivalent equation.

*(Note: Because polar coordinates are not unique, a curve may still possess symmetry even if a particular algebraic test fails.)*

---

## 2. Gallery of Classic Polar Curves

| Curve Family | Standard Polar Equation | Key Geometric Features |
|---|---|---|
| **Circles** | $`r = a`$, $`r = 2a\cos\theta`$, $`r = 2a\sin\theta`$ | Centered at origin, $`(a, 0)`$, or $`(0, a)`$ |
| **Cardioids** | $`r = a(1 \pm \cos\theta)`$ or $`a(1 \pm \sin\theta)`$ | Heart-shaped curve with a cusp at the pole |
| **Limaçons** | $`r = a \pm b\cos\theta`$ ($`a, b \gt 0`$) | Inner loop if $`a \lt b`$; cardioid if $`a = b`$; dimpled if $`b \lt a \lt 2b`$; convex if $`a \ge 2b`$ |
| **Rose Curves** | $`r = a\cos(n\theta)`$ or $`a\sin(n\theta)`$ | $`n`$ petals if $`n`$ is **odd**; $`2n`$ petals if $`n`$ is **even** |
| **Lemniscates** | $`r^2 = a^2\cos(2\theta)`$ or $`a^2\sin(2\theta)`$ | Figure-eight (infinity symbol) curve |
| **Archimedean Spiral** | $`r = a\theta`$ | Uniformly spaced spiral arms |
| **Conic Sections** | $`r = \dfrac{ed}{1 \pm e\cos\theta}`$ | Focus at pole; ellipse ($`e \lt 1`$), parabola ($`e = 1`$), hyperbola ($`e \gt 1`$) |

![A four-petal rose curve drawn on polar graph paper, with one petal shaded.](../../figures/c2-rose.svg)

*Figure. The four-leaved rose r = cos 2θ on a polar grid. One petal is traced as θ runs from −π/4 to π/4, and its area, ½∫r² dθ, comes to π/8.*

---

## 3. Graphing Strategy & Python Plotting

To sketch $`r = f(\theta)`$ by hand:

1. First plot $`r`$ vs. $`\theta`$ on ordinary Cartesian axes to see where $`r = 0`$ (tangent lines at the pole), where $`|r|`$ is maximized (petal tips), and where $`r \lt 0`$.

2. Transfer those key angles onto polar graph paper.

In Python (`Matplotlib`), use `projection='polar'` (see **Calculus II, Lab 5**):

```python
import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0, 2 * np.pi, 600)
fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(111, projection='polar')
ax.plot(theta, np.cos(2 * theta), lw=2, label=r'$r = \cos(2\theta)$')
ax.legend()
plt.show()
```
