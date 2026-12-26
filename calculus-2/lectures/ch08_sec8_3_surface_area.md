# Chapter 8, Section 8.3: Area of a Surface of Revolution

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

The key to both volumes and surfaces of revolution is **geometry**: sketch the curve first, draw the infinitesimal strip, and let the integral flow directly from the diagram.

## 1. The Surface Area Integral

Revolving an infinitesimal arc element $`ds = \sqrt{dx^2 + dy^2}`$ at distance $`r`$ from the axis of rotation sweeps out a thin circular band of area $`dA = 2\pi r\,ds`$. Summing all bands gives:

```math
\text{Area} = 2\pi \int r\,ds
```

* **About the $`x`$-axis ($`r = y = f(x)`$):**

```math
\text{Area} = 2\pi \int_a^b f(x)\sqrt{1 + \big[f'(x)\big]^2}\,dx
```

* **Parametric Curve about the $`x`$-axis ($`r = y(t)`$):**

```math
\text{Area} = 2\pi \int_a^b y(t)\sqrt{\big[x'(t)\big]^2 + \big[y'(t)\big]^2}\,dt
```

* **About Other Horizontal/Vertical Lines:** Simply replace $`r`$ with the perpendicular distance from the curve to the axis (e.g., $`r = x`$ for the $`y`$-axis, or $`r = 4 - x(t)`$ for the vertical line $`x = 4`$).

---

## 2. Solvable Examples (Cartesian & Parametric)

1. **$`y = \sqrt{x}`$ on $`[1, 4]`$ about the $`x`$-axis:**
   $`ds = \sqrt{1 + \frac{1}{4x}}\,dx = \frac{\sqrt{4x + 1}}{2\sqrt{x}}\,dx`$:

```math
\begin{aligned}
\text{Area} &= 2\pi \int_1^4 \sqrt{x} \cdot \frac{\sqrt{4x + 1}}{2\sqrt{x}}\,dx \\
&= \pi \int_1^4 \sqrt{4x + 1}\,dx \\
&= \frac{\pi\left(17\sqrt{17} - 5\sqrt{5}\right)}{6}
\end{aligned}
```

2. **$`y = x^3`$ on $`[0, 1/\sqrt{3}]`$ about the $`x`$-axis:**

```math
\text{Area} = 2\pi \int_0^{1/\sqrt{3}} x^3\sqrt{1 + 9x^4}\,dx = \frac{\pi\left(2\sqrt{2} - 1\right)}{27}
```

3. **$`y = e^x`$ on $`[-1, 0]`$ about the $`x`$-axis:**
   Setting $`u = e^x`$ gives $`2\pi\int_{e^{-1}}^1 \sqrt{1 + u^2}\,du`$, which evaluates via $`u = \tan\theta`$ to:

```math
\text{Area} = \pi\left[1 + \sqrt{2} + \ln(1 + \sqrt{2}) - \frac{\sqrt{1 + e^2}}{e^2} - \ln\!\left(1 + \sqrt{1 + e^2}\right)\right]
```

4. **Catenoid — $`y = \cosh x`$ on $`[-\ln 2, \ln 2]`$ about the $`x`$-axis:**
   Since $`1 + \sinh^2 x = \cosh^2 x`$:

```math
\begin{aligned}
\text{Area} &= 2\pi \int_{-\ln 2}^{\ln 2} \cosh^2 x\,dx \\
&= \pi \int_{-\ln 2}^{\ln 2} (1 + \cosh 2x)\,dx \\
&= 2\pi\ln 2 + \pi\sinh(2\ln 2)
\end{aligned}
```

5. **Hypocycloid — $`x = 5\sin^3 t,\ y = 5\cos^3 t`$ on $`[0, \pi/2]`$ about the $`x`$-axis:**
   $`ds = 15\sin t\cos t\,dt`$:

```math
\begin{aligned}
\text{Area} &= 2\pi \int_0^{\pi/2} (5\cos^3 t)(15\sin t\cos t)\,dt \\
&= 150\pi \int_0^{\pi/2} \cos^4 t\sin t\,dt \\
&= 30\pi
\end{aligned}
```

6. **Parametric Spiral — $`x = e^t\cos(\pi t),\ y = e^t\sin(\pi t)`$ on $`[0, 1]`$ about the $`x`$-axis:**
   $`ds = e^t\sqrt{1 + \pi^2}\,dt`$, and cyclic tabular integration on $`\int_0^1 e^{2t}\sin(\pi t)\,dt`$ yields:

```math
\text{Area} = \frac{2\pi^2\sqrt{1 + \pi^2}\,(e^2 + 1)}{4 + \pi^2}
```

---

## 3. Integral Setups Requiring Numerical Evaluation (with SciPy/Python Verification)

Most surface-area integrals have no elementary antiderivative. Setting them up accurately lets us evaluate them to machine precision in Python (`scipy.integrate.quad`):

* **Example 7 ($`y = 1/x`$ on $`[1, 3]`$ about $`x`$-axis):** $`\displaystyle 2\pi\int_1^3 \frac{\sqrt{x^4 + 1}}{x^3}\,dx \approx 7.603063`$

* **Example 8 ($`y = x^{1/3}`$ on $`[1, 27]`$ about $`x`$-axis):** $`\displaystyle \frac{2\pi}{3}\int_1^{27} \frac{\sqrt{1 + 9x^{4/3}}}{x^{1/3}}\,dx \approx 378.134593`$

* **Example 9 ($`x = \ln t,\ y = \sin t`$ on $`[1, \pi]`$ about $`x`$-axis):** $`\displaystyle 2\pi\int_1^\pi \frac{\sin t\sqrt{1 + t^2\cos^2 t}}{t}\,dt \approx 7.515496`$

* **Example 10 ($`y = e^x`$ on $`[0, \ln 3]`$ about $`y`$-axis, $`r = x`$):** $`\displaystyle 2\pi\int_0^{\ln 3} x\sqrt{1 + e^{2x}}\,dx \approx 9.024262`$

* **Example 11 ($`x = e^t\cos(t^2),\ y = e^t\sin(t^2)`$ on $`[0, \pi/2]`$ about $`y`$-axis):** $`\displaystyle 2\pi\int_0^{\pi/2} e^{2t}\cos(t^2)\sqrt{1 + 4t^2}\,dt \approx 37.164617`$

* **Example 12 (Ellipse $`x = 2\cos t,\ y = 3\sin t`$ on $`[0, \pi/2]`$ about $`x = 4`$, $`r = 4 - 2\cos t`$):** $`\displaystyle 4\pi\int_0^{\pi/2} (2 - \cos t)\sqrt{4 + 5\cos^2 t}\,dt \approx 65.849061`$
