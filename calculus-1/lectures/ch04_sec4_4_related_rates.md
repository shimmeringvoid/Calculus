# Chapter 4, Section 4.4: Related Rates

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

There are no new calculus concepts in **Related Rates**—it is simply **implicit differentiation with respect to time $`t`$** applied to geometric or physical equations linking two or more time-varying quantities.

> **Strategy:** (1) Draw a diagram and label time-varying quantities. (2) Write an equation relating them. (3) Differentiate implicitly with respect to $`t`$. (4) **Only after differentiating**, plug in the instantaneous values and solve for the unknown rate.

---

## Worked Examples (from Original Lecture Notes)

1. **Abstract Equation (Example 1):** $`A^2 = B^4 - C^3`$. At an instant when $`A = 2,\ B = 3,\ \frac{dB}{dt} = 5,\ C = -4,\ \frac{dC}{dt} = 7`$:

```math
\begin{aligned}
& 2A\frac{dA}{dt} = 4B^3\frac{dB}{dt} - 3C^2\frac{dC}{dt} \\
&\implies 4\frac{dA}{dt} = 4(27)(5) - 3(16)(7) = 540 - 336 = 204 \\
&\implies \frac{dA}{dt} = 51
\end{aligned}
```

2. **Expanding Cylinder Volume (Example 2):** A right circular cylinder has $`\frac{dr}{dt} = 5\text{ cm/s}`$ and $`\frac{dh}{dt} = -8\text{ cm/s}`$. When $`r = 23\text{ cm}`$ and $`h = 32\text{ cm}`$:

```math
\begin{aligned}
& V = \pi r^2 h \\
&\implies \frac{dV}{dt} = \pi\left(2rh\frac{dr}{dt} + r^2\frac{dh}{dt}\right) \\
&\qquad = \pi\big(2(23)(32)(5) + 23^2(-8)\big) \\
&\qquad = 3128\pi \\
&\qquad \approx 9{,}826.90\text{ cm}^3/\text{s}
\end{aligned}
```

3. **Expanding Cylinder Surface Area (Example 3):** For the same cylinder ($`A = 2\pi r^2 + 2\pi rh`$):

```math
\begin{aligned}
\frac{dA}{dt} &= 2\pi\left(2r\frac{dr}{dt} + h\frac{dr}{dt} + r\frac{dh}{dt}\right) \\
&= 2\pi\big(2(23)(5) + 32(5) + 23(-8)\big) \\
&= 412\pi \\
&\approx 1{,}294.34\text{ cm}^2/\text{s}
\end{aligned}
```

4. **Changing Right Triangle (Example 4):** Legs $`L, S`$ change at $`\frac{dL}{dt} = 3\text{ m/s}`$ and $`\frac{dS}{dt} = -2\text{ m/s}`$. When $`L = 10\text{ m}`$ and $`S = 12\text{ m}`$ ($`H = \sqrt{244}`$):

```math
\begin{aligned}
& H^2 = L^2 + S^2 \\
&\implies \frac{dH}{dt} = \frac{L\frac{dL}{dt} + S\frac{dS}{dt}}{H} \\
&\qquad = \frac{10(3) + 12(-2)}{\sqrt{244}} \\
&\qquad = \frac{6}{\sqrt{244}} \\
&\qquad \approx 0.3841\text{ m/s}
\end{aligned}
```

5. **Conical Sand Pile (Example 5):** Sand pours at $`\frac{dV}{dt} = 6\text{ m}^3/\text{s}`$ into a cone whose side makes a $`60^\circ`$ angle with the base ($`\tan 60^\circ = \frac{h}{r} = \sqrt{3} \implies r = \frac{h}{\sqrt{3}}`$). Find $`\frac{dh}{dt}`$ when $`V = 180\text{ m}^3`$.

```math
V = \frac{1}{3}\pi r^2 h = \frac{\pi h^3}{9} \implies \frac{dV}{dt} = \frac{\pi h^2}{3}\frac{dh}{dt}
```

When $`V = 180`$, $`h = \left(\frac{1620}{\pi}\right)^{1/3} \approx 8.019\text{ m}`$, giving:

```math
\frac{dh}{dt} = \frac{18}{\pi h^2} \approx 0.0891\text{ m/s} \approx 8.91\text{ cm/s}
```
