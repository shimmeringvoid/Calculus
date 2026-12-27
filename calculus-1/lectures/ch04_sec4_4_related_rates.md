# Chapter 4, Section 4.4: Related Rates

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

There are no new calculus concepts in **Related Rates**—it is simply **implicit differentiation with respect to time $`t`$** applied to geometric or physical equations linking two or more time-varying quantities.

> **Strategy:** (1) Draw a diagram and label time-varying quantities. (2) Write an equation relating them. (3) Differentiate implicitly with respect to $`t`$. (4) **Only after differentiating**, plug in the instantaneous values and solve for the unknown rate.

The fourth step of the strategy is the one that causes trouble. A quantity that is changing must stay a *variable* until after the differentiation. Substituting its momentary value too early turns it into a constant, and the derivative of a constant is zero. Only quantities that never change, like the $`60^\circ`$ angle of the sand pile below, may be built into the equation from the start.

Every related rates problem has the same shape. Two or more quantities are tied together by an equation that holds at every moment. Because it holds at every moment, its two sides change at the same rate, and differentiating with respect to $`t`$ produces an equation that ties the *rates* together.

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

A few remarks on these examples. In the second and third the answers have signs worth reading: the volume is increasing at that instant although the height is shrinking, because the growth of the radius matters more. In the fourth, the hypotenuse had to be computed from the Pythagorean theorem before its rate could be found; an auxiliary quantity of this kind is needed in most problems. In the fifth, the fixed angle was used *before* differentiating, to eliminate $`r`$ and leave a volume formula in the single variable $`h`$. That is legitimate precisely because the angle does not change.

### Example: A sliding ladder

A $`13`$-foot ladder leans against a wall. Its foot is pulled away from the wall at $`2`$ feet per second. How fast is the top sliding down when the foot is $`5`$ feet from the wall?

Let $`x`$ be the distance of the foot from the wall and $`y`$ the height of the top. At every moment they are tied together by

```math
x^2 + y^2 = 169
```

Differentiating with respect to $`t`$:

```math
2x\frac{dx}{dt} + 2y\frac{dy}{dt} = 0, \qquad \text{so} \qquad \frac{dy}{dt} = -\frac{x}{y}\,\frac{dx}{dt}
```

Only now substitute. When $`x = 5`$ the height is $`y = \sqrt{169 - 25} = 12`$, and $`\dfrac{dx}{dt} = 2`$, so

```math
\frac{dy}{dt} = -\frac{5}{12}(2) = -\frac{5}{6} \text{ ft/s}
```

The negative sign says that $`y`$ is decreasing: the top is sliding down at $`\tfrac{5}{6}`$ of a foot per second. The formula also shows something that the single answer does not. As the ladder comes down, $`x`$ grows and $`y`$ shrinks, so the top moves faster and faster, even though the foot moves at a steady speed.

### Example: An expanding ripple

A stone dropped into a pond sends out a circular ripple whose radius grows at $`0.5`$ meters per second. How fast is the area enclosed by the ripple growing when the radius is $`4`$ meters?

From $`A = \pi r^2`$, differentiating with respect to $`t`$ gives $`\dfrac{dA}{dt} = 2\pi r\,\dfrac{dr}{dt}`$. At $`r = 4`$ this is $`2\pi(4)(0.5) = 4\pi \approx 12.6`$ square meters per second. The radius grows at a constant rate, but the area does not: the same increase in radius adds a longer ring to a larger circle.
