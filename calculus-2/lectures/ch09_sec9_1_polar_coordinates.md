# Chapter 9, Section 9.1: Polar Coordinates

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Open-Source Curriculum Extension (aligned with Prof. Rafael Espericueta's Course Map)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

In Cartesian coordinates, a point in the plane is located by horizontal and vertical displacements $`(x, y)`$. Many geometric objects—circles, spirals, petals, and orbital trajectories—are far simpler when described by distance and direction from a central origin (the **pole**).

## 1. The Polar Coordinate System

A point $`P`$ in **polar coordinates** is written as $`(r, \theta)`$, where:

* **$`r`$** is the directed distance from the pole (origin) $`O`$ to $`P`$.

* **$`\theta`$** is the angle (in radians) measured counter-clockwise from the positive $`x`$-axis (the **polar axis**) to the ray $`OP`$.

### Non-Uniqueness of Polar Coordinates

Unlike Cartesian coordinates, a single point in the plane has **infinitely many** polar representations:

1. Adding any integer multiple of $`2\pi`$ to $`\theta`$ lands on the same point: $`(r, \theta) = (r, \theta + 2\pi k)`$ for $`k \in \mathbb{Z}`$.

2. Allowing $`r \lt 0`$ reflects the point across the pole: $`(-r, \theta) = (r, \theta + \pi)`$.

3. The pole itself is represented by $`(0, \theta)`$ for **any** angle $`\theta`$.

---

## 2. Converting Between Polar and Cartesian Coordinates

From right-triangle trigonometry:

```math
x = r\cos\theta, \qquad y = r\sin\theta
```

```math
r^2 = x^2 + y^2, \qquad \tan\theta = \frac{y}{x} \quad (x \neq 0)
```

> **Quadrant Caution:** When converting from $`(x, y)`$ to $`(r, \theta)`$, $`\tan^{-1}(y/x)`$ only returns angles in $`(-\pi/2, \pi/2)`$ (Quadrants I and IV). Always check the quadrant of $`(x, y)`$—or use `atan2(y, x)` in Python—to add $`\pi`$ when $`x \lt 0`$.

### Worked Examples

1. **Polar to Cartesian:** Convert $`\left(4, \frac{2\pi}{3}\right)`$ to Cartesian coordinates.

```math
x = 4\cos\!\left(\frac{2\pi}{3}\right) = -2, \qquad y = 4\sin\!\left(\frac{2\pi}{3}\right) = 2\sqrt{3} \implies \big(-2,\ 2\sqrt{3}\big)
```

2. **Cartesian to Polar:** Convert $`\big(-\sqrt{3}, 1\big)`$ to polar coordinates with $`r \gt 0`$ and $`\theta \in [0, 2\pi)`$.

```math
r = \sqrt{(-\sqrt{3})^2 + 1^2} = 2, \qquad \tan\theta = -\frac{1}{\sqrt{3}}
```

Since $`(-\sqrt{3}, 1)`$ lies in Quadrant II, $`\theta = \frac{5\pi}{6}`$, giving $`\left(2, \frac{5\pi}{6}\right)`$.

3. **Equation Conversion (Circle):** Convert $`r = 4\cos\theta`$ to Cartesian form.
   Multiply both sides by $`r`$:

```math
r^2 = 4r\cos\theta \implies x^2 + y^2 = 4x \implies (x - 2)^2 + y^2 = 4
```

This is a circle of radius $`2`$ centered at $`(2, 0)`$.
