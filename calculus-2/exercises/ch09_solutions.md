# Chapter 9 Solutions: Polar Coordinates & Conic Sections

## Section 9.1: Polar Coordinates & Conversions

### Exercise 1

A polar point $`(r, \theta)`$ has Cartesian coordinates

```math
x = r\cos\theta \qquad\text{and}\qquad y = r\sin\theta
```

The angle $`\dfrac{5\pi}{6}`$ is in the second quadrant, with reference angle $`\dfrac{\pi}{6}`$. There the cosine is negative and the sine is positive:

```math
\cos\frac{5\pi}{6} = -\frac{\sqrt{3}}{2} \qquad\text{and}\qquad \sin\frac{5\pi}{6} = \frac{1}{2}
```

With $`r = 4`$,

```math
\begin{aligned}
x &= 4\left(-\frac{\sqrt{3}}{2}\right) = -2\sqrt{3} \\[4pt]
y &= 4\cdot\frac{1}{2} = 2
\end{aligned}
```

The point is $`(x, y) = \left(-2\sqrt{3},\ 2\right)`$.

### Exercise 2

*Convert.* Replace $`x^2 + y^2`$ by $`r^2`$, and $`y`$ by $`r\sin\theta`$:

```math
r^2 = 6r\sin\theta
```

Divide both sides by $`r`$:

```math
r = 6\sin\theta
```

Nothing is lost by dividing. The only point with $`r = 0`$ is the origin, and the new equation still passes through it, at $`\theta = 0`$.

*Identify the curve.* Go back to the Cartesian equation and complete the square in $`y`$:

```math
\begin{aligned}
x^2 + y^2 - 6y &= 0 \\
x^2 + \left(y^2 - 6y + 9\right) &= 9 \\
x^2 + (y - 3)^2 &= 3^2
\end{aligned}
```

The curve is a **circle of radius $`3`$ centered at $`(0, 3)`$**. It sits on top of the $`x`$-axis, touching it at the origin.

### Exercise 3

The area enclosed by a polar curve is

```math
A = \frac{1}{2}\int_\alpha^\beta r^2\,d\theta
```

The cardioid is traced once as $`\theta`$ runs from $`0`$ to $`2\pi`$.

*Expand $`r^2`$.*

```math
(1 + \cos\theta)^2 = 1 + 2\cos\theta + \cos^2\theta
```

*Integrate each term over $`[0, 2\pi]`$.* The middle term is a full period of the cosine and integrates to zero. For the last term use $`\cos^2\theta = \dfrac{1 + \cos 2\theta}{2}`$; the $`\cos 2\theta`$ part also integrates to zero.

```math
\begin{aligned}
\int_0^{2\pi} 1\,d\theta &= 2\pi \\[4pt]
\int_0^{2\pi} 2\cos\theta\,d\theta &= 0 \\[4pt]
\int_0^{2\pi} \cos^2\theta\,d\theta &= \pi
\end{aligned}
```

*Add, and take half.*

```math
A = \frac{1}{2}\,(2\pi + 0 + \pi) = \frac{3\pi}{2}
```

### Exercise 4

*Find where one petal begins and ends.* A petal starts and stops at the origin, where $`r = 0`$:

```math
2\sin(3\theta) = 0 \qquad\Longrightarrow\qquad 3\theta = 0,\ \pi,\ 2\pi,\ \ldots
```

The first two solutions are $`\theta = 0`$ and $`\theta = \dfrac{\pi}{3}`$. Between them $`r`$ is positive, so this interval traces one petal.

*Set up the area.*

```math
A = \frac{1}{2}\int_0^{\pi/3} \big(2\sin(3\theta)\big)^2\,d\theta = 2\int_0^{\pi/3} \sin^2(3\theta)\,d\theta
```

*Lower the power.* The identity $`\sin^2 u = \dfrac{1 - \cos 2u}{2}`$ with $`u = 3\theta`$ gives

```math
2\sin^2(3\theta) = 1 - \cos(6\theta)
```

*Integrate.*

```math
\begin{aligned}
A &= \int_0^{\pi/3} \big(1 - \cos(6\theta)\big)\,d\theta \\
&= \left[\theta - \frac{\sin(6\theta)}{6}\right]_0^{\pi/3} \\
&= \frac{\pi}{3} - \frac{\sin(2\pi)}{6} \\
&= \frac{\pi}{3}
\end{aligned}
```

### Exercise 5

The arc length of a polar curve is

```math
L = \int_\alpha^\beta \sqrt{r^2 + \left(\frac{dr}{d\theta}\right)^2}\;d\theta
```

*The derivative.* For $`r = e^\theta`$ the derivative is $`\dfrac{dr}{d\theta} = e^\theta`$ as well.

*The integrand.*

```math
\sqrt{r^2 + \left(\frac{dr}{d\theta}\right)^2} = \sqrt{e^{2\theta} + e^{2\theta}} = \sqrt{2e^{2\theta}} = \sqrt{2}\,e^\theta
```

*Integrate.*

```math
\begin{aligned}
L &= \sqrt{2}\int_0^{\ln 2} e^\theta\,d\theta \\
&= \sqrt{2}\,\Big[e^\theta\Big]_0^{\ln 2} \\
&= \sqrt{2}\,(2 - 1) \\
&= \sqrt{2}
\end{aligned}
```

### Exercise 6

*Use the formula.* With $`a = 2`$,

```math
A = \frac{3}{2}\,a^2 = \frac{3}{2}\cdot 4 = 6
```

*Verify it directly.* The area of the loop is

```math
A = \frac{1}{2}\int_0^{\pi/2} r^2\,d\theta
```

where

```math
r^2 = \frac{36\sin^2\theta\cos^2\theta}{\left(\sin^3\theta + \cos^3\theta\right)^2}
```

Divide the numerator and the denominator of $`r^2`$ by $`\cos^6\theta`$. In the numerator this leaves $`\tan^2\theta\sec^2\theta`$, and in the denominator $`\left(\tan^3\theta + 1\right)^2`$:

```math
r^2 = \frac{36\tan^2\theta\,\sec^2\theta}{\left(1 + \tan^3\theta\right)^2}
```

Now substitute $`u = \tan\theta`$, so that $`du = \sec^2\theta\,d\theta`$. As $`\theta`$ runs from $`0`$ to $`\dfrac{\pi}{2}`$, $`u`$ runs from $`0`$ to $`\infty`$:

```math
A = \frac{1}{2}\int_0^\infty \frac{36u^2}{\left(1 + u^3\right)^2}\,du = 18\int_0^\infty \frac{u^2}{\left(1 + u^3\right)^2}\,du
```

One more substitution finishes it. Let $`w = 1 + u^3`$, so that $`dw = 3u^2\,du`$ and $`w`$ runs from $`1`$ to $`\infty`$:

```math
\begin{aligned}
A &= 18\cdot\frac{1}{3}\int_1^\infty \frac{dw}{w^2} \\
&= 6\left[-\frac{1}{w}\right]_1^\infty \\
&= 6\,(0 + 1) \\
&= 6
\end{aligned}
```

The direct computation agrees with the formula.

## Section 9.3: Conic Sections in Polar Form

### Exercise 7

The standard polar form of a conic with a focus at the origin is

```math
r = \frac{ed}{1 + e\cos\theta}
```

where $`e`$ is the eccentricity and the directrix is the vertical line $`x = d`$.

*Put the equation in standard form.* The denominator must start with $`1`$, so divide the numerator and the denominator by $`3`$:

```math
r = \frac{12}{3 + 6\cos\theta} = \frac{4}{1 + 2\cos\theta}
```

*Read off the eccentricity.* The coefficient of $`\cos\theta`$ is

```math
e = 2
```

Since $`e \gt 1`$, the conic is a **hyperbola**.

*Find the directrix.* The numerator is $`ed`$:

```math
ed = 4 \qquad\Longrightarrow\qquad d = \frac{4}{2} = 2
```

The directrix is the line **$`x = 2`$**.
