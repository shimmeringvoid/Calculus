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

---

## 4. Arc Length in Polar Coordinates

Since $`x = r\cos\theta`$ and $`y = r\sin\theta`$, the parametric arc-length integrand simplifies via $`\sin^2\theta + \cos^2\theta = 1`$ to:

```math
L = \int_\alpha^\beta \sqrt{r^2 + \left(\frac{dr}{d\theta}\right)^2}\,d\theta
```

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
