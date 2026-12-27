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

A parametrization says more than the curve alone does: it says *when* the moving point is where. The equations $`x = \cos 2t,\ y = \sin 2t`$ trace the same unit circle as the first example, twice as fast. The equations $`x = \sin t,\ y = \cos t`$ trace it again, but starting from $`(0, 1)`$ and running clockwise. One curve has many parametrizations.

To recover an ordinary equation, eliminate the parameter. For the circle, $`x^2 + y^2 = \cos^2 t + \sin^2 t = 1`$. For $`x = 2t + 1,\ y = t^2`$, solving the first equation for $`t = \dfrac{x - 1}{2}`$ and substituting into the second gives the parabola $`y = \dfrac{(x - 1)^2}{4}`$.

The cycloid in the figure shows where parametric equations come from in practice. A wheel of radius $`1`$ rolls along the $`x`$-axis, and $`t`$ is the angle through which it has turned. Because the wheel does not slip, it has rolled a distance $`t`$, so its center is at $`(t, 1)`$. The point on the rim that started at the origin is displaced from the center by $`(-\sin t, -\cos t)`$. Adding the two,

```math
x = t - \sin t, \qquad y = 1 - \cos t
```

Each coordinate was found separately, by asking where the point is at time $`t`$. Eliminating $`t`$ here would be painful, and unnecessary.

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

The slope formula is the Chain Rule, $`\dfrac{dy}{dt} = \dfrac{dy}{dx}\cdot\dfrac{dx}{dt}`$, solved for $`\dfrac{dy}{dx}`$. The speed formula is the Pythagorean Theorem: in a short time $`dt`$ the point moves $`\dot{x}\,dt`$ horizontally and $`\dot{y}\,dt`$ vertically, and so a distance $`\sqrt{\dot{x}^2 + \dot{y}^2}\,dt`$ along the curve. Curvature measures how quickly the direction of motion turns per unit of distance traveled. For a circle of radius $`r`$ it equals $`\dfrac{1}{r}`$ (see the example below), so a small circle is sharply curved and a large one gently curved.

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

### Example: The cycloid

For $`x = t - \sin t,\ y = 1 - \cos t`$ we have $`\dot{x} = 1 - \cos t`$ and $`\dot{y} = \sin t`$, so

```math
\frac{dy}{dx} = \frac{\sin t}{1 - \cos t}
```

and

```math
\text{speed} = \sqrt{(1 - \cos t)^2 + \sin^2 t} = \sqrt{2 - 2\cos t} = 2\left|\sin\frac{t}{2}\right|
```

At the top of the arch, $`t = \pi`$, the slope is $`0`$ and the speed is $`2`$: the top of a rolling wheel moves forward twice as fast as its center, which moves at speed $`1`$. At $`t = 0`$ and $`t = 2\pi`$ the speed is $`0`$: the point touching the road is momentarily at rest. There both $`\dot{x}`$ and $`\dot{y}`$ vanish, the slope formula gives $`\frac{0}{0}`$, and the curve has a sharp corner, a *cusp*, which can be seen in the figure.

### Example: The curvature of a circle

For $`x = r\cos t,\ y = r\sin t`$: $`\dot{x} = -r\sin t`$, $`\dot{y} = r\cos t`$, $`\ddot{x} = -r\cos t`$ and $`\ddot{y} = -r\sin t`$. Then

```math
\begin{aligned}
\dot{x}\ddot{y} - \ddot{x}\dot{y} &= r^2\sin^2 t + r^2\cos^2 t = r^2 \\
\kappa &= \frac{r^2}{\big(\dot{x}^2 + \dot{y}^2\big)^{3/2}} = \frac{r^2}{r^3} = \frac{1}{r}
\end{aligned}
```

The curvature is the same at every point, as it should be, and it is the reciprocal of the radius. At any point of any curve, $`\dfrac{1}{\kappa}`$ is the radius of the circle that fits the curve best there.

---

## 3. Projectile Motion (Parametric Modeling)

For an object launched from $`(x_0, y_0)`$ at angle $`\alpha`$ with initial speed $`v_0`$ under constant downward gravity $`a_x = 0,\ a_y = -g`$, integrating twice yields:

```math
x(t) = (v_0\cos\alpha)t + x_0, \qquad y(t) = -\frac{1}{2}gt^2 + (v_0\sin\alpha)t + y_0
```

In detail: the acceleration is $`\ddot{x} = 0`$, $`\ddot{y} = -g`$. Integrating once gives the velocity, $`\dot{x} = v_0\cos\alpha`$ and $`\dot{y} = -gt + v_0\sin\alpha`$, where the constants of integration are the components of the initial velocity. Integrating again gives the position, with the starting point as the constants. The horizontal motion is at constant speed, and the vertical motion is that of a ball thrown straight up. The two do not affect each other.

* **Time to Maximum Height ($`v_y = 0`$):** $`t_{\max} = \dfrac{v_0\sin\alpha}{g}`$, giving $`y_{\max} = y_0 + \dfrac{v_0^2\sin^2\alpha}{2g}`$.

* **Time of Impact ($`y = 0`$):** $`t_H = \dfrac{v_0\sin\alpha + \sqrt{v_0^2\sin^2\alpha + 2gy_0}}{g}`$.

* **Horizontal Range from Level Ground ($`x_0 = y_0 = 0`$):**

```math
x_{\max} = \frac{v_0^2\sin(2\alpha)}{g}
```

which is maximized when $`\sin(2\alpha) = 1 \implies \alpha = \frac{\pi}{4}`$ ($`45^\circ`$), giving $`x_{\max} = \frac{v_0^2}{g}`$.

With $`x_0 = y_0 = 0`$, solving $`x = (v_0\cos\alpha)t`$ for $`t`$ and substituting into $`y`$ eliminates the parameter:

```math
y = x\tan\alpha - \frac{g}{2v_0^2\cos^2\alpha}\,x^2
```

a parabola, as Galileo discovered. Since $`\sin 2\alpha = \sin(180^\circ - 2\alpha)`$, two launch angles that add up to $`90^\circ`$ give the same range, one with a low, fast flight and the other with a high, slow one.

* **Example 10 (Building Launch):** Launched from $`y_0 = 100\text{ ft}`$ at $`60^\circ`$ with $`v_0 = 44\text{ ft/s}`$ ($`g = 32.2\text{ ft/s}^2`$):

```math
x(t) = 22t, \qquad y(t) = -16.1t^2 + 22\sqrt{3}\,t + 100
```

Hits the ground at $`t \approx 3.942\text{ s}`$ at distance $`x \approx 86.73\text{ ft}`$, after reaching a peak height of $`y_{\max} \approx 122.55\text{ ft}`$ at $`t \approx 1.183\text{ s}`$.

### Example: Two angles, one range

A ball is hit from ground level at $`100\text{ ft/s}`$ (take $`g = 32.2\text{ ft/s}^2`$). At a launch angle of $`30^\circ`$,

```math
\begin{aligned}
x_{\max} &= \frac{100^2\sin 60^\circ}{32.2} \approx 269.0\text{ ft} \\
y_{\max} &= \frac{(100\sin 30^\circ)^2}{2(32.2)} \approx 38.8\text{ ft} \\
t_H &= \frac{2(100\sin 30^\circ)}{32.2} \approx 3.11\text{ s}
\end{aligned}
```

At $`60^\circ`$ the range is the same $`269.0\text{ ft}`$, because $`\sin 120^\circ = \sin 60^\circ`$, but the ball rises to $`116.5\text{ ft}`$ and stays in the air for $`5.38\text{ s}`$.
