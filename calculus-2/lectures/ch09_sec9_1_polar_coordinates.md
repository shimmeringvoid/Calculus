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

For example, the point $`\left(2, \frac{\pi}{3}\right)`$ is also $`\left(2, \frac{7\pi}{3}\right)`$, $`\left(2, -\frac{5\pi}{3}\right)`$ and $`\left(-2, \frac{4\pi}{3}\right)`$. To plot a point with negative $`r`$, face in the direction $`\theta`$ and walk backwards.

Negative values of $`r`$ may look like an unnecessary complication, but they are what allows a formula such as $`r = \cos 2\theta`$ to describe a complete curve, including the stretches where the cosine is negative. The price is that a point no longer has a single address, and this has to be kept in mind whenever two polar curves are intersected or a symmetry is tested.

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

The device used in Example 3, multiplying both sides by $`r`$, is the standard one: it creates the combinations $`r^2`$, $`r\cos\theta`$ and $`r\sin\theta`$, which can be replaced directly by $`x^2 + y^2`$, $`x`$ and $`y`$.

### Example: From Cartesian equations to polar ones

Going the other way, substitute $`x = r\cos\theta`$ and $`y = r\sin\theta`$ and solve for $`r`$:

* The circle $`x^2 + y^2 = 9`$ becomes $`r^2 = 9`$, that is, $`r = 3`$.

* The line $`y = x`$ becomes $`\tan\theta = 1`$, that is, $`\theta = \dfrac{\pi}{4}`$.

* The vertical line $`x = 3`$ becomes $`r\cos\theta = 3`$, that is, $`r = 3\sec\theta`$.

* The parabola $`y = x^2`$ becomes $`r\sin\theta = r^2\cos^2\theta`$, that is, $`r = \tan\theta\sec\theta`$.

Circles about the pole and lines through it are as simple as possible in polar form. A line that misses the pole, so simple in Cartesian coordinates, is not. Each system has the curves it describes best.

### Example: The distance between two points

By the Law of Cosines, applied to the triangle formed by the pole and the points $`(r_1, \theta_1)`$ and $`(r_2, \theta_2)`$, the distance $`d`$ between the points satisfies

```math
d^2 = r_1^2 + r_2^2 - 2r_1 r_2\cos(\theta_1 - \theta_2)
```

For $`\left(3, \frac{\pi}{6}\right)`$ and $`\left(4, \frac{\pi}{2}\right)`$ this gives $`d^2 = 9 + 16 - 24\cos\frac{\pi}{3} = 13`$, so $`d = \sqrt{13}`$. Converting both points to Cartesian coordinates and using the ordinary distance formula gives the same result.
