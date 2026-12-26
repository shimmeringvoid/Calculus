# Chapter 8, Section 8.2: Length of a Plane Curve

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

By combining the Pythagorean Theorem with Riemann sums, we approximate a curve by $`n`$ polygonal line segments of length $`\sqrt{(\Delta x_k)^2 + (\Delta y_k)^2}`$ and take the limit as $`n \to \infty`$.

## 1. Arc Length Formulas

* **Cartesian Curve $`y = f(x)`$ on $`[a, b]`$:**

```math
L = \int_a^b \sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx = \int_a^b \sqrt{1 + \big[f'(x)\big]^2}\,dx
```

* **Parametric Curve $`x = f(t),\ y = g(t)`$ on $`[a, b]`$:**

```math
L = \int_a^b \sqrt{\left(\frac{dx}{dt}\right)^2 + \left(\frac{dy}{dt}\right)^2}\,dt
```

*(Both arise from the differential arc length element $`ds = \sqrt{dx^2 + dy^2}`$.)*

![A curve approximated by five straight chords, one of them shown as the hypotenuse of a small right triangle with legs dx and dy.](../../figures/c2-arc-length.svg)

*Figure. Arc length from Pythagoras: replace the curve by short chords. Each chord is the hypotenuse of a tiny right triangle, ds² = dx² + dy², and the length is the integral of ds.*

---

## 2. Worked Cartesian Examples

1. **$`y = \frac{2}{3}x^{3/2}`$ on $`[0, 3]`$:** $`y' = x^{1/2}`$, so:

```math
L = \int_0^3 \sqrt{1 + x}\,dx = \left[\frac{2}{3}(1 + x)^{3/2}\right]_0^3 = \frac{14}{3}
```

2. **Parabolic Arc $`y = \frac{x^2}{2}`$ on $`[0, 1]`$:** $`y' = x`$, so with $`x = \tan\theta`$:

```math
L = \int_0^1 \sqrt{1 + x^2}\,dx = \int_0^{\pi/4} \sec^3\theta\,d\theta = \frac{\sqrt{2} + \ln(1 + \sqrt{2})}{2} \approx 1.1478
```

3. **Catenary Curve $`y = 3\cosh(x/3)`$ on $`[0, 3]`$:** $`y' = \sinh(x/3)`$, and $`1 + \sinh^2(x/3) = \cosh^2(x/3)`$:

```math
L = \int_0^3 \cosh\!\left(\frac{x}{3}\right)dx = 3\sinh 1 = \frac{3(e^2 - 1)}{2e}
```

4. **Algebraic Perfect-Square Trick — $`y = \dfrac{x^4 + 48}{24x}`$ on $`[2, 4]`$:**
   $`y' = \frac{x^4 - 16}{8x^2} \implies 1 + (y')^2 = \left(\frac{x^4 + 16}{8x^2}\right)^2`$, so:

```math
L = \int_2^4 \left(\frac{x^2}{8} + \frac{2}{x^2}\right)dx = \frac{17}{6}
```

---

## 3. Worked Parametric Examples

5. **$`x = t^3,\ y = t^2`$ on $`[0, 1]`$:**

```math
L = \int_0^1 t\sqrt{9t^2 + 4}\,dt = \frac{13\sqrt{13} - 8}{27}
```

6. **Circle $`x = r\sin t,\ y = r\cos t`$ on $`[0, 2\pi]`$:**

```math
L = \int_0^{2\pi} \sqrt{r^2\cos^2 t + r^2\sin^2 t}\,dt = \int_0^{2\pi} r\,dt = 2\pi r
```

7. **Logarithmic Spiral $`x = e^t\cos(\pi t),\ y = e^t\sin(\pi t)`$ on $`[0, 5]`$:**
   Using $`C = \cos(\pi t)`$, $`S = \sin(\pi t)`$, we have $`\sqrt{\dot{x}^2 + \dot{y}^2} = e^t\sqrt{(C - \pi S)^2 + (S + \pi C)^2} = e^t\sqrt{1 + \pi^2}`$:

```math
L = \int_0^5 e^t\sqrt{1 + \pi^2}\,dt = (e^5 - 1)\sqrt{1 + \pi^2}
```

8. **$`x = \ln\sqrt{t^2 + 1},\ y = \tan^{-1} t`$ on $`[0, 1]`$:**
   $`\dot{x} = \frac{t}{t^2 + 1}`$ and $`\dot{y} = \frac{1}{t^2 + 1} \implies \sqrt{\dot{x}^2 + \dot{y}^2} = \frac{1}{\sqrt{t^2 + 1}}`$:

```math
L = \int_0^1 \frac{dt}{\sqrt{t^2 + 1}} = \ln(1 + \sqrt{2})
```

9. **Non-Elementary Arc Length — One Period of $`y = \sin x`$ ($`[0, 2\pi]`$):**

```math
L = \int_0^{2\pi} \sqrt{1 + \cos^2 t}\,dt \approx 7.640395578
```

This elliptic integral has no elementary antiderivative—which leads directly to **Numerical Integration** (Section 5.8).
