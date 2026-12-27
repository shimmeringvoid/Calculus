# Chapter 9, Section 9.3: Calculus in Polar Coordinates

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Open-Source Curriculum Extension incorporating Prof. Rafael Espericueta's legacy `looparea.htm` derivation  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Every polar curve $`r = f(\theta)`$ is automatically a **parametric curve** with parameter $`\theta`$:

```math
x(\theta) = r(\theta)\cos\theta, \qquad y(\theta) = r(\theta)\sin\theta
```

All of our Chapter 8 parametric calculus formulas therefore carry over directly to polar coordinates.

---

## 1. Tangent Lines & Slopes in Polar Coordinates

Using $`\frac{dy}{dx} = \frac{dy/d\theta}{dx/d\theta}`$ and the product rule:

```math
\frac{dy}{dx} = \frac{\dfrac{dr}{d\theta}\sin\theta + r\cos\theta}{\dfrac{dr}{d\theta}\cos\theta - r\sin\theta}
```

* **Example 1 (Cardioid Slopes):** For $`r = 1 + \cos\theta`$, we have $`\frac{dr}{d\theta} = -\sin\theta`$:

  * At $`\theta = \frac{\pi}{3}`$ ($`r = \frac{3}{2}`$):

    $`\displaystyle \left.\frac{dy}{dx}\right|_{\theta=\pi/3} = \frac{\left(-\frac{\sqrt{3}}{2}\right)\left(\frac{\sqrt{3}}{2}\right) + \left(\frac{3}{2}\right)\left(\frac{1}{2}\right)}{\left(-\frac{\sqrt{3}}{2}\right)\left(\frac{1}{2}\right) - \left(\frac{3}{2}\right)\left(\frac{\sqrt{3}}{2}\right)} = \frac{0}{-\sqrt{3}} = 0 \quad (\text{horizontal tangent!})`$

  * At $`\theta = \frac{\pi}{2}`$ ($`r = 1`$): $`\left.\dfrac{dy}{dx}\right|_{\theta=\pi/2} = \dfrac{-1(1) + 1(0)}{-1(0) - 1(1)} = 1`$.

The formula comes from differentiating $`x = r\cos\theta`$ and $`y = r\sin\theta`$ by the Product Rule, remembering that $`r`$ is itself a function of $`\theta`$:

```math
\frac{dx}{d\theta} = \frac{dr}{d\theta}\cos\theta - r\sin\theta, \qquad \frac{dy}{d\theta} = \frac{dr}{d\theta}\sin\theta + r\cos\theta
```

Horizontal tangents occur where the numerator $`\dfrac{dy}{d\theta}`$ is zero, and vertical tangents where the denominator $`\dfrac{dx}{d\theta}`$ is zero, provided the other is not zero too.

At the pole the formula simplifies. If $`r = 0`$ at $`\theta = \theta_0`$ and $`\dfrac{dr}{d\theta} \ne 0`$ there, then $`\dfrac{dy}{dx} = \dfrac{\sin\theta_0}{\cos\theta_0} = \tan\theta_0`$: the curve passes through the pole along the ray $`\theta = \theta_0`$ itself. This is the fact used in Section 9.2 to sketch the petals of a rose.

### Example: The highest and leftmost points of the cardioid

For $`r = 1 + \cos\theta`$, the numerator of the slope formula is

```math
\begin{aligned}
\frac{dy}{d\theta} &= -\sin^2\theta + (1 + \cos\theta)\cos\theta \\
&= 2\cos^2\theta + \cos\theta - 1 = (2\cos\theta - 1)(\cos\theta + 1)
\end{aligned}
```

It vanishes when $`\cos\theta = \tfrac{1}{2}`$, that is, at $`\theta = \pm\dfrac{\pi}{3}`$, the horizontal tangent found in Example 1 and its mirror image. There $`r = \tfrac{3}{2}`$, so the highest point of the cardioid is

```math
(x, y) = \left(\frac{3}{2}\cos\frac{\pi}{3},\ \frac{3}{2}\sin\frac{\pi}{3}\right) = \left(\frac{3}{4},\ \frac{3\sqrt{3}}{4}\right) \approx (0.75,\ 1.30)
```

The denominator is

```math
\frac{dx}{d\theta} = -\sin\theta\cos\theta - (1 + \cos\theta)\sin\theta = -\sin\theta\,(1 + 2\cos\theta)
```

which vanishes at $`\theta = 0`$, the rightmost point $`(2, 0)`$, and where $`\cos\theta = -\tfrac{1}{2}`$, at $`\theta = \pm\dfrac{2\pi}{3}`$. There $`r = \tfrac{1}{2}`$ and $`x = \tfrac{1}{2}\cos\dfrac{2\pi}{3} = -\tfrac{1}{4}`$: the cardioid reaches a quarter of a unit to the left of the pole. At $`\theta = \pi`$ both expressions vanish. That is the cusp, where the curve comes in to the pole and turns straight back.

---

## 2. Area in Polar Coordinates

Approximating a polar region by thin circular sectors of radius $`r(\theta)`$ and central angle $`d\theta`$ (each having area $`dA = \frac{1}{2}r^2\,d\theta`$) and integrating gives:

```math
A = \frac{1}{2}\int_\alpha^\beta \big[r(\theta)\big]^2\,d\theta
```

For the region **between** an outer curve $`r_{\text{outer}}(\theta)`$ and an inner curve $`r_{\text{inner}}(\theta)`$:

```math
A = \frac{1}{2}\int_\alpha^\beta \left(\big[r_{\text{outer}}(\theta)\big]^2 - \big[r_{\text{inner}}(\theta)\big]^2\right)d\theta
```

### Worked Area Examples

* **Example 2 (One Petal of the Four-Leaf Rose $`r = \cos 2\theta`$):**
  The right-hand petal is traced for $`\theta \in \left[-\frac{\pi}{4}, \frac{\pi}{4}\right]`$:

```math
\begin{aligned}
A_{\text{petal}} &= \frac{1}{2}\int_{-\pi/4}^{\pi/4} \cos^2(2\theta)\,d\theta \\
&= \frac{1}{4}\int_{-\pi/4}^{\pi/4} \big(1 + \cos 4\theta\big)\,d\theta \\
&= \frac{\pi}{8}
\end{aligned}
```

*(All 4 petals together enclose area $`4 \cdot \frac{\pi}{8} = \frac{\pi}{2}`$.)*

* **Example 3 (Inside Circle $`r = 3\cos\theta`$, Outside Cardioid $`r = 1 + \cos\theta`$ — see Lab 5):**
  Setting $`3\cos\theta = 1 + \cos\theta \implies \cos\theta = \frac{1}{2} \implies \theta = \pm\frac{\pi}{3}`$:

```math
A = \frac{1}{2}\int_{-\pi/3}^{\pi/3} \left[(3\cos\theta)^2 - (1 + \cos\theta)^2\right]d\theta = \pi
```

![A polar curve with the region it encloses between two rays shaded and one thin sector of angle d-theta picked out.](../../figures/c2-polar-area.svg)

*Figure. Polar area is built from thin sectors, not thin rectangles. A sector of radius r and angle dθ has area ½r² dθ, which is where the formula A = ½∫r² dθ comes from.*

The sector formula is a matter of proportion: a sector of angle $`d\theta`$ is the fraction $`\dfrac{d\theta}{2\pi}`$ of a full disk of area $`\pi r^2`$. Three points need care when the formula is used.

* *The limits.* They are angles, and they are usually found from where the curve closes up or where $`r = 0`$.

* *Tracing a curve more than once.* The circle $`r = \cos\theta`$ is traced completely as $`\theta`$ runs from $`0`$ to $`\pi`$, and again from $`\pi`$ to $`2\pi`$. Integrating from $`0`$ to $`2\pi`$ gives $`\tfrac{\pi}{2}`$, twice the true area $`\tfrac{\pi}{4}`$.

* *Regions between curves.* Subtract the squares, as in the second formula. The square of the difference, $`(r_{\text{outer}} - r_{\text{inner}})^2`$, is wrong.

### Example: A check on a circle

The circle $`r = 2a\cos\theta`$ has radius $`a`$ and is traced once for $`-\dfrac{\pi}{2} \le \theta \le \dfrac{\pi}{2}`$:

```math
A = \frac{1}{2}\int_{-\pi/2}^{\pi/2} 4a^2\cos^2\theta\,d\theta = a^2\int_{-\pi/2}^{\pi/2} \big(1 + \cos 2\theta\big)\,d\theta = \pi a^2
```

### Example: The inner loop of a limaçon

The limaçon $`r = 1 + 2\cos\theta`$ passes through the pole when $`\cos\theta = -\tfrac{1}{2}`$, at $`\theta = \dfrac{2\pi}{3}`$ and $`\dfrac{4\pi}{3}`$, and its inner loop is traced between those angles, where $`r`$ is negative. The square $`r^2`$ does not notice the sign, so the formula applies as it stands:

```math
\begin{aligned}
A &= \frac{1}{2}\int_{2\pi/3}^{4\pi/3} \big(1 + 4\cos\theta + 4\cos^2\theta\big)\,d\theta \\
&= \frac{1}{2}\Big[3\theta + 4\sin\theta + \sin 2\theta\Big]_{2\pi/3}^{4\pi/3} = \pi - \frac{3\sqrt{3}}{2} \approx 0.54
\end{aligned}
```

Here $`4\cos^2\theta`$ was written as $`2 + 2\cos 2\theta`$ before integrating.

---

## 3. Signature Case Study: Area of One Loop of Descartes' Folium (`looparea.htm`)

Consider the implicitly defined curve (the **Folium of Descartes**, $`a \gt 0`$):

```math
x^3 + y^3 = 3axy
```

Solving for $`y`$ in Cartesian coordinates produces an intractable integral. Switching to polar coordinates ($`x = r\cos\theta,\ y = r\sin\theta`$) transforms the equation cleanly:

```math
\begin{aligned}
& r^3\cos^3\theta + r^3\sin^3\theta = 3a r^2\cos\theta\sin\theta \\
&\implies r(\theta) = \frac{3a\sin\theta\cos\theta}{\sin^3\theta + \cos^3\theta}
\end{aligned}
```

The loop lies in the first quadrant for $`\theta \in \left[0, \frac{\pi}{2}\right]`$, so its area is:

```math
A = \frac{1}{2}\int_0^{\pi/2} \frac{9a^2\sin^2\theta\cos^2\theta}{\left(\sin^3\theta + \cos^3\theta\right)^2}\,d\theta
```

Divide numerator and denominator by $`\cos^6\theta`$:

```math
A = \frac{9a^2}{2}\int_0^{\pi/2} \frac{\tan^2\theta\sec^2\theta}{\left(\tan^3\theta + 1\right)^2}\,d\theta
```

Substitute $`u = \tan\theta`$, $`du = \sec^2\theta\,d\theta`$ (with bounds $`u = 0`$ to $`\infty`$), then $`w = 1 + u^3`$, $`dw = 3u^2\,du`$:

```math
A = \frac{9a^2}{2}\int_0^{\infty} \frac{u^2}{(1 + u^3)^2}\,du = \frac{3a^2}{2}\int_1^{\infty} \frac{dw}{w^2} = \frac{3a^2}{2}\left[-\frac{1}{w}\right]_1^{\infty} = \frac{3}{2}a^2
```

*(Verified both symbolically with `SymPy` and numerically with `SciPy` in **Calculus II, Lab 1**.)*

Two details complete the picture. The numerator $`\sin\theta\cos\theta`$ of $`r(\theta)`$ vanishes at $`\theta = 0`$ and at $`\theta = \dfrac{\pi}{2}`$ and is positive between them, so the curve leaves the pole along the $`x`$-axis and returns to it along the $`y`$-axis: that is the loop, traced exactly once. And since the equation is unchanged when $`x`$ and $`y`$ are exchanged, the loop is symmetric about the line $`y = x`$. Its farthest point is at $`\theta = \dfrac{\pi}{4}`$, where $`r = \dfrac{3a}{\sqrt{2}}`$, the point $`\left(\dfrac{3a}{2}, \dfrac{3a}{2}\right)`$.

The last step of the computation is an improper integral of the kind studied in Section 7.5, with $`p = 2`$.

---

## 4. Arc Length in Polar Coordinates

Since $`x = r\cos\theta`$ and $`y = r\sin\theta`$, the parametric arc-length integrand simplifies via $`\sin^2\theta + \cos^2\theta = 1`$ to:

```math
L = \int_\alpha^\beta \sqrt{r^2 + \left(\frac{dr}{d\theta}\right)^2}\,d\theta
```

In detail, squaring and adding the two derivatives found in Part 1,

```math
\begin{aligned}
\left(\frac{dx}{d\theta}\right)^2 + \left(\frac{dy}{d\theta}\right)^2 &= \left(\frac{dr}{d\theta}\right)^2\big(\cos^2\theta + \sin^2\theta\big) + r^2\big(\sin^2\theta + \cos^2\theta\big) \\
&= \left(\frac{dr}{d\theta}\right)^2 + r^2
\end{aligned}
```

The cross terms $`\pm 2r\dfrac{dr}{d\theta}\sin\theta\cos\theta`$ cancel.

* **Example 5 (Perimeter of the Cardioid $`r = 1 + \cos\theta`$):**

```math
\begin{aligned}
r^2 + \left(\frac{dr}{d\theta}\right)^2 &= (1 + \cos\theta)^2 + (-\sin\theta)^2 \\
&= 2 + 2\cos\theta \\
&= 4\cos^2\!\left(\frac{\theta}{2}\right)
\end{aligned}
```

By symmetry over $`[0, \pi]`$ (where $`\cos(\theta/2) \ge 0`$):

```math
L = 2\int_0^\pi 2\cos\!\left(\frac{\theta}{2}\right)d\theta = 4\left[2\sin\!\left(\frac{\theta}{2}\right)\right]_0^\pi = 8
```

The half-angle identity that removed the square root here is the same one that gave the length of the cycloid's arch in Section 8.2, and the answer is the same whole number, $`8`$.

### Example: A check on a circle

For the circle $`r = 2a\cos\theta`$, $`-\dfrac{\pi}{2} \le \theta \le \dfrac{\pi}{2}`$, we have $`\dfrac{dr}{d\theta} = -2a\sin\theta`$, so $`r^2 + \left(\dfrac{dr}{d\theta}\right)^2 = 4a^2`$ and

```math
L = \int_{-\pi/2}^{\pi/2} 2a\,d\theta = 2\pi a
```

the circumference of a circle of radius $`a`$.

### Example: One turn of the spiral of Archimedes

For $`r = \theta`$, $`0 \le \theta \le 2\pi`$, the integrand is $`\sqrt{\theta^2 + 1}`$, which was integrated in Section 7.3:

```math
\begin{aligned}
L = \int_0^{2\pi} \sqrt{\theta^2 + 1}\,d\theta &= \frac{1}{2}\Big[\theta\sqrt{\theta^2 + 1} + \sinh^{-1}\theta\Big]_0^{2\pi} \\
&= \pi\sqrt{4\pi^2 + 1} + \frac{1}{2}\sinh^{-1}(2\pi) \approx 21.26
\end{aligned}
```
