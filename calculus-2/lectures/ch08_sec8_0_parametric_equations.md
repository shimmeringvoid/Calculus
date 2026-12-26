# Chapter 8, Section 8.0: Parametric Equations

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

In standard Cartesian graphing, $`y = f(x)`$ forces every $`x`$-value to have at most one $`y`$-value. With **parametric equations**, both coordinates are functions of a third variable $`t`$ (the **parameter**, often imagined as time):

```math
x = x(t), \qquad y = y(t)
```

As $`t`$ varies, the point $`\big(x(t), y(t)\big)`$ traces a curve in the plane—allowing us to describe circles, ellipses, spirals, self-intersecting curves, and projectile trajectories cleanly. *(Tag on a third coordinate $`z(t)`$ and you get space curves in Calculus III!)*

## 1. Fundamental Parametrizations

* **Unit Circle:** $`x = \cos t,\ y = \sin t`$ for $`0 \le t \lt 2\pi`$ (counter-clockwise from $`(1, 0)`$).

* **General Circle** $`(x - a)^2 + (y - b)^2 = r^2`$:

```math
x = a + r\cos t, \qquad y = b + r\sin t \qquad (0 \le t \lt 2\pi)
```

* **Ellipse** $`\dfrac{(x - a)^2}{A^2} + \dfrac{(y - b)^2}{B^2} = 1`$:

```math
x = a + A\cos t, \qquad y = b + B\sin t \qquad (0 \le t \lt 2\pi)
```

*(Think of an ellipse as a "bipolar circle" that alternates between radius $`A`$ and radius $`B`$.)*

* **Any Function $`y = f(x)`$:** $`x = t,\ y = f(t)`$.

* **Archimedean Spiral:** $`x = t\cos t,\ y = t\sin t`$ (a circle whose radius $`t`$ continually expands).

* **Lissajous Figures:** $`x = A\cos(mt),\ y = B\sin(nt)`$ for positive integers $`m, n`$ (e.g., $`x = 3\cos t,\ y = \sin 3t`$).

![Two arches of a cycloid with the rolling circle shown at one instant.](../../figures/c2-cycloid.svg)

*Figure. A curve no single formula y = f(x) describes comfortably: the cycloid x = t − sin t, y = 1 − cos t, traced by a point on the rim of a rolling wheel.*

---

## 2. Calculus with Parametric Equations: Slope, Speed & Curvature

For a smooth parametric curve $`\big(x(t), y(t)\big)`$, letting $`\dot{x} = \frac{dx}{dt}`$, $`\ddot{x} = \frac{d^2x}{dt^2}`$, $`\dot{y} = \frac{dy}{dt}`$, $`\ddot{y} = \frac{d^2y}{dt^2}`$:

* **Slope of the Tangent Line:**

```math
\frac{dy}{dx} = \frac{\frac{dy}{dt}}{\frac{dx}{dt}} = \frac{\dot{y}}{\dot{x}}
```

*(Vertical tangents occur where $`\dot{x} = 0`$ and $`\dot{y} \neq 0`$; horizontal tangents where $`\dot{y} = 0`$ and $`\dot{x} \neq 0`$.)*

* **Speed Along the Curve:**

```math
\text{speed} = \sqrt{\left(\frac{dx}{dt}\right)^2 + \left(\frac{dy}{dt}\right)^2} = \sqrt{\dot{x}^2 + \dot{y}^2}
```

* **Curvature ($`\kappa`$):**

```math
\kappa = \frac{\left|\dot{x}\ddot{y} - \ddot{x}\dot{y}\right|}{\left(\dot{x}^2 + \dot{y}^2\right)^{3/2}}
```

Lines have $`\kappa = 0`$, while "hairpin turns" are points of local maximum curvature. *(In computational vision and neuroscience, visual systems attend strongly to points of maximum curvature because visual information is concentrated there.)*

### Worked Examples

* **Example 7 (Lissajous Curve $`x = 3\cos t,\ y = \sin 3t`$ at $`t = 2/3`$):**

```math
\begin{aligned}
& \frac{dy}{dx} = \frac{3\cos 3t}{-3\sin t} = -\frac{\cos 3t}{\sin t} \\
&\implies \left.\frac{dy}{dx}\right|_{t=2/3} = -\frac{\cos 2}{\sin(2/3)}
\end{aligned}
```

```math
\text{speed}\!\left(\frac{2}{3}\right) = 3\sqrt{\sin^2\!\left(\frac{2}{3}\right) + \cos^2 2} \approx 2.236
```

* **Example 8 ($`x = t\cos 5t,\ y = t\sin 7t`$ at $`t = 2`$):**

```math
\dot{x} = \cos 5t - 5t\sin 5t, \qquad \dot{y} = \sin 7t + 7t\cos 7t
```

At $`t = 2`$: $`\dfrac{dy}{dx} = \dfrac{\sin 14 + 14\cos 14}{\cos 10 - 10\sin 10} \approx 0.63135`$, and $`\text{speed} \approx 5.44142`$.

* **Example 9 (Curvature of $`x = 5\cos t,\ y = 4\sin 5t`$ at $`t = 1`$):**
  $`\dot{x}(1) = -5\sin 1`$, $`\dot{y}(1) = 20\cos 5`$, $`\ddot{x}(1) = -5\cos 1`$, $`\ddot{y}(1) = -100\sin 5`$:

```math
\left.\frac{dy}{dx}\right|_{t=1} = -\frac{4\cos 5}{\sin 1} \approx -1.34841, \qquad \kappa(1) = \frac{4\left|5\sin 1\sin 5 + \cos 1\cos 5\right|}{5\left(\sin^2 1 + 16\cos^2 5\right)^{3/2}} \approx 1.10150
```

---

## 3. Projectile Motion (Parametric Modeling)

For an object launched from $`(x_0, y_0)`$ at angle $`\alpha`$ with initial speed $`v_0`$ under constant downward gravity $`a_x = 0,\ a_y = -g`$, integrating twice yields:

```math
x(t) = (v_0\cos\alpha)t + x_0, \qquad y(t) = -\frac{1}{2}gt^2 + (v_0\sin\alpha)t + y_0
```

* **Time to Maximum Height ($`v_y = 0`$):** $`t_{\max} = \dfrac{v_0\sin\alpha}{g}`$, giving $`y_{\max} = y_0 + \dfrac{v_0^2\sin^2\alpha}{2g}`$.

* **Time of Impact ($`y = 0`$):** $`t_H = \dfrac{v_0\sin\alpha + \sqrt{v_0^2\sin^2\alpha + 2gy_0}}{g}`$.

* **Horizontal Range from Level Ground ($`x_0 = y_0 = 0`$):**

```math
x_{\max} = \frac{v_0^2\sin(2\alpha)}{g}
```

which is maximized when $`\sin(2\alpha) = 1 \implies \alpha = \frac{\pi}{4}`$ ($`45^\circ`$), giving $`x_{\max} = \frac{v_0^2}{g}`$.

* **Example 10 (Building Launch):** Launched from $`y_0 = 100\text{ ft}`$ at $`60^\circ`$ with $`v_0 = 44\text{ ft/s}`$ ($`g = 32.2\text{ ft/s}^2`$):

```math
x(t) = 22t, \qquad y(t) = -16.1t^2 + 22\sqrt{3}\,t + 100
```

Hits the ground at $`t \approx 3.942\text{ s}`$ at distance $`x \approx 86.73\text{ ft}`$, after reaching a peak height of $`y_{\max} \approx 122.55\text{ ft}`$ at $`t \approx 1.183\text{ s}`$.
