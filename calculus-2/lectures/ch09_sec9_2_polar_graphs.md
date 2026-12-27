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

For the cardioid $`r = 1 + \cos\theta`$, replacing $`\theta`$ by $`-\theta`$ changes nothing, so the curve is symmetric about the polar axis. It is enough to plot it for $`0 \le \theta \le \pi`$ and reflect.

The rose $`r = \sin 2\theta`$ shows what the note above means. Replacing $`\theta`$ by $`-\theta`$ gives $`r = -\sin 2\theta`$, a different equation, so the first test fails. But the mirror image of the point $`(r, \theta)`$ in the polar axis can also be written $`(-r, \pi - \theta)`$, and with that representation the equation becomes $`-r = \sin(2\pi - 2\theta) = -\sin 2\theta`$, which is the original equation. The curve is symmetric about the polar axis after all. A test that succeeds proves symmetry; a test that fails proves nothing.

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

Three entries of the table deserve a word of explanation.

**Roses.** Each petal of $`r = a\cos(n\theta)`$ lies between two consecutive angles at which $`r = 0`$. As $`\theta`$ runs from $`0`$ to $`2\pi`$, the cosine completes $`n`$ cycles and so describes $`2n`$ petals, half of them with $`r`$ negative. Whether these are all different depends on $`n`$. Since $`\cos\big(n(\theta + \pi)\big) = (-1)^n\cos(n\theta)`$, when $`n`$ is odd the point at angle $`\theta + \pi`$ has the opposite $`r`$ and is therefore the *same* point as the one at angle $`\theta`$: the second half-turn retraces the first, and there are only $`n`$ petals. When $`n`$ is even the points are new, and all $`2n`$ petals appear.

**Limaçons.** If $`a \lt b`$, then $`r = a + b\cos\theta`$ is negative wherever $`\cos\theta \lt -\dfrac{a}{b}`$, and on that stretch the curve doubles back through the pole to form the inner loop. For $`r = 1 + 2\cos\theta`$ this happens for $`\dfrac{2\pi}{3} \lt \theta \lt \dfrac{4\pi}{3}`$.

**Conic sections.** A conic is the set of points whose distance from a fixed point (the focus) is $`e`$ times their distance from a fixed line (the directrix). Put the focus at the pole and the directrix on the vertical line $`x = d`$. A point $`(r, \theta)`$ is at distance $`r`$ from the focus and $`d - r\cos\theta`$ from the directrix, so

```math
r = e\,(d - r\cos\theta) \implies r = \frac{ed}{1 + e\cos\theta}
```

The other three choices of directrix ($`x = -d`$, $`y = \pm d`$) give the forms with $`-\cos\theta`$ and $`\pm\sin\theta`$. This is the natural description of an orbit: the planets move on ellipses with the sun at the pole. For the Earth $`e \approx 0.017`$, very nearly a circle, and for Halley's comet $`e \approx 0.967`$.

### Example: Reading a conic from its equation

Identify the curve $`r = \dfrac{6}{2 + \cos\theta}`$.

The standard form has a $`1`$ in the denominator, so divide the numerator and denominator by $`2`$:

```math
r = \frac{3}{1 + \frac{1}{2}\cos\theta}
```

Now $`e = \tfrac{1}{2}`$, so the curve is an ellipse, and $`ed = 3`$ gives $`d = 6`$: the directrix is the line $`x = 6`$. The ends of the ellipse are found by setting $`\theta = 0`$ and $`\theta = \pi`$, where $`r = 2`$ and $`r = 6`$. So the ellipse runs from $`(2, 0)`$ to $`(-6, 0)`$ in Cartesian coordinates, its major axis has length $`8`$, and its center is at $`(-2, 0)`$, two units from the focus at the pole.

---

## 3. Graphing Strategy & Python Plotting

To sketch $`r = f(\theta)`$ by hand:

1. First plot $`r`$ vs. $`\theta`$ on ordinary Cartesian axes to see where $`r = 0`$ (tangent lines at the pole), where $`|r|`$ is maximized (petal tips), and where $`r \lt 0`$.

2. Transfer those key angles onto polar graph paper.

For the cardioid $`r = 1 + \cos\theta`$, the first step gives a short table:

| $`\theta`$ | $`0`$ | $`\dfrac{\pi}{3}`$ | $`\dfrac{\pi}{2}`$ | $`\dfrac{2\pi}{3}`$ | $`\pi`$ |
|---|---|---|---|---|---|
| $`r`$ | $`2`$ | $`\dfrac{3}{2}`$ | $`1`$ | $`\dfrac{1}{2}`$ | $`0`$ |

As $`\theta`$ increases from $`0`$ to $`\pi`$, $`r`$ shrinks steadily from $`2`$ to $`0`$. The curve starts at the point $`(2, 0)`$ and winds inward to the pole, arriving there along the direction $`\theta = \pi`$. The lower half is its mirror image.

The angles at which $`r = 0`$ are especially informative, because they give the directions in which the curve passes through the pole. The rose $`r = \cos 2\theta`$ has $`r = 0`$ at $`\theta = \pm\dfrac{\pi}{4}`$ and $`\pm\dfrac{3\pi}{4}`$, so each petal leaves and returns to the pole along the lines $`y = \pm x`$, as the figure shows.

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
