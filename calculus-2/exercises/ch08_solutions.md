# Chapter 8 Solutions: Parametric Curves, Arc Length, Surface Area & Numerical Integration

## Section 8.0: Parametric Curves, Speed & Curvature

### Exercise 1

**(a)** The equation describes a circle with center $`(3, -4)`$ and radius $`12`$.

A circle of radius $`r`$ centered at the origin is traced by $`x = r\cos t`$, $`y = r\sin t`$. Shift it to the new center by adding the center's coordinates:

```math
\begin{aligned}
x &= 3 + 12\cos t \\
y &= -4 + 12\sin t
\end{aligned}
\qquad 0 \le t \le 2\pi
```

**Check.** Substituting into the left side of the equation,

```math
\begin{aligned}
(x - 3)^2 + (y + 4)^2 &= 144\cos^2 t + 144\sin^2 t \\
&= 144 \\
&= 12^2
\end{aligned}
```

**(b)** The equation describes an ellipse with center $`(-3, 4)`$. Its semi-axes are $`\sqrt{25} = 5`$ in the $`x`$-direction and $`\sqrt{4} = 2`$ in the $`y`$-direction.

Stretch the cosine by $`5`$ and the sine by $`2`$, then shift to the center:

```math
\begin{aligned}
x &= -3 + 5\cos t \\
y &= 4 + 2\sin t
\end{aligned}
\qquad 0 \le t \le 2\pi
```

**Check.**

```math
\frac{(x + 3)^2}{25} + \frac{(y - 4)^2}{4} = \frac{25\cos^2 t}{25} + \frac{4\sin^2 t}{4} = 1
```

### Exercise 2

All three parts need the values of the hyperbolic functions at $`t = \ln 2`$. There $`e^t = 2`$ and $`e^{-t} = \frac{1}{2}`$, so

```math
\begin{aligned}
\cosh(\ln 2) &= \frac{2 + \frac{1}{2}}{2} = \frac{5}{4} \\[4pt]
\sinh(\ln 2) &= \frac{2 - \frac{1}{2}}{2} = \frac{3}{4}
\end{aligned}
```

The derivatives with respect to $`t`$, written with dots, are

```math
\begin{aligned}
\dot{x} &= \sinh t & \dot{y} &= \cosh t \\
\ddot{x} &= \cosh t & \ddot{y} &= \sinh t
\end{aligned}
```

At $`t = \ln 2`$ these are

```math
\dot{x} = \frac{3}{4}, \qquad \dot{y} = \frac{5}{4}, \qquad \ddot{x} = \frac{5}{4}, \qquad \ddot{y} = \frac{3}{4}
```

**(a) Slope and tangent line.** The slope of a parametric curve is

```math
\frac{dy}{dx} = \frac{\dot{y}}{\dot{x}} = \frac{5/4}{3/4} = \frac{5}{3}
```

The point on the curve is $`(x, y) = \left(\frac{5}{4}, \frac{3}{4}\right)`$, so the tangent line is

```math
y - \frac{3}{4} = \frac{5}{3}\left(x - \frac{5}{4}\right)
```

In slope-intercept form,

```math
y = \frac{5}{3}\,x - \frac{25}{12} + \frac{9}{12} = \frac{5}{3}\,x - \frac{4}{3}
```

**(b) Speed.**

```math
\begin{aligned}
\frac{ds}{dt} &= \sqrt{\dot{x}^2 + \dot{y}^2} \\
&= \sqrt{\frac{9}{16} + \frac{25}{16}} \\
&= \sqrt{\frac{34}{16}} = \frac{\sqrt{34}}{4}
\end{aligned}
```

The speed is about $`1.458`$.

**(c) Curvature.** The numerator of the curvature formula is

```math
\left\vert \dot{x}\ddot{y} - \dot{y}\ddot{x} \right\vert = \left\vert \frac{3}{4}\cdot\frac{3}{4} - \frac{5}{4}\cdot\frac{5}{4} \right\vert = \left\vert \frac{9 - 25}{16} \right\vert = 1
```

The denominator is the cube of the speed found in part (b):

```math
\left(\dot{x}^2 + \dot{y}^2\right)^{3/2} = \left(\frac{\sqrt{34}}{4}\right)^3 = \frac{34\sqrt{34}}{64}
```

Dividing,

```math
\kappa = \frac{1}{\,34\sqrt{34}/64\,} = \frac{64}{34\sqrt{34}} = \frac{32}{17\sqrt{34}}
```

The curvature is about $`0.323`$.

## Section 8.2: Arc Length

### Exercise 3

The arc length of $`y = f(x)`$ from $`x = a`$ to $`x = b`$ is

```math
L = \int_a^b \sqrt{1 + (y')^2}\;dx
```

*The derivative.* Write the function as a power, $`y = 4x^{3/2}`$:

```math
y' = 4\cdot\frac{3}{2}\,x^{1/2} = 6\sqrt{x}
```

*The integrand.*

```math
1 + (y')^2 = 1 + 36x
```

*The integral.*

```math
L = \int_0^8 \sqrt{1 + 36x}\;dx
```

*Find an antiderivative.* Because of the inner function $`1 + 36x`$, divide by $`36`$:

```math
\begin{aligned}
\int (1 + 36x)^{1/2}\,dx &= \frac{1}{36}\cdot\frac{2}{3}\,(1 + 36x)^{3/2} \\
&= \frac{1}{54}\,(1 + 36x)^{3/2}
\end{aligned}
```

*Evaluate.* At $`x = 8`$ the inner function is $`289 = 17^2`$, and at $`x = 0`$ it is $`1`$:

```math
\begin{aligned}
L &= \frac{1}{54}\left(289^{3/2} - 1^{3/2}\right) \\
&= \frac{17^3 - 1}{54} \\
&= \frac{4912}{54} = \frac{2456}{27}
\end{aligned}
```

The length is about $`90.96`$.

### Exercise 4

*Where the curve lives.* The power $`(2x - 3)^{3/2}`$ is real only when $`2x - 3 \ge 0`$, that is, for $`x \ge \tfrac{3}{2}`$. The interval begins exactly there.

*The derivative.* By the Chain Rule,

```math
y' = \frac{3}{2}\,(2x - 3)^{1/2}\cdot 2 = 3\sqrt{2x - 3}
```

*The integrand.*

```math
1 + (y')^2 = 1 + 9\,(2x - 3) = 18x - 26
```

*The integral.*

```math
L = \int_{3/2}^{7/3} \sqrt{18x - 26}\;dx
```

*Find an antiderivative.* Because of the inner function $`18x - 26`$, divide by $`18`$:

```math
\begin{aligned}
\int (18x - 26)^{1/2}\,dx &= \frac{1}{18}\cdot\frac{2}{3}\,(18x - 26)^{3/2} \\
&= \frac{1}{27}\,(18x - 26)^{3/2}
\end{aligned}
```

*Evaluate.* The inner function takes simple values at the two limits:

```math
\begin{aligned}
\text{at } x = \tfrac{7}{3}: &\qquad 18\cdot\tfrac{7}{3} - 26 = 16 \\
\text{at } x = \tfrac{3}{2}: &\qquad 18\cdot\tfrac{3}{2} - 26 = 1
\end{aligned}
```

Therefore

```math
\begin{aligned}
L &= \frac{1}{27}\left(16^{3/2} - 1^{3/2}\right) \\[4pt]
&= \frac{64 - 1}{27} = \frac{7}{3}
\end{aligned}
```

### Exercise 5

*The derivative.* Multiply out first: $`y = \frac{1}{2}x^2 - 2x`$, so

```math
y' = x - 2
```

*The integral.*

```math
L = \int_1^3 \sqrt{1 + (x - 2)^2}\;dx
```

*Shift the variable.* Let $`u = x - 2`$, so $`du = dx`$, and the limits become $`u = -1`$ and $`u = 1`$:

```math
L = \int_{-1}^{1} \sqrt{1 + u^2}\;du = 2\int_0^1 \sqrt{1 + u^2}\;du
```

The last step uses the fact that the integrand is an even function.

*A hyperbolic substitution.* Let $`u = \sinh\theta`$. Then $`du = \cosh\theta\,d\theta`$, and the identity $`1 + \sinh^2\theta = \cosh^2\theta`$ removes the root:

```math
\int \sqrt{1 + u^2}\;du = \int \cosh^2\theta\;d\theta
```

*Integrate.* Use $`\cosh^2\theta = \dfrac{1 + \cosh 2\theta}{2}`$ and then $`\sinh 2\theta = 2\sinh\theta\cosh\theta`$:

```math
\int \cosh^2\theta\;d\theta = \frac{\theta}{2} + \frac{\sinh 2\theta}{4} = \frac{\theta + \sinh\theta\cosh\theta}{2}
```

*Return to $`u`$.* Here $`\sinh\theta = u`$, $`\cosh\theta = \sqrt{1 + u^2}`$ and $`\theta = \sinh^{-1} u`$:

```math
\int \sqrt{1 + u^2}\;du = \frac{1}{2}\left(\sinh^{-1} u + u\sqrt{1 + u^2}\right) + C
```

*Evaluate from $`0`$ to $`1`$.* At $`u = 0`$ both terms vanish. At $`u = 1`$,

```math
\begin{gathered}
\sinh^{-1}(1) = \ln\!\left(1 + \sqrt{2}\right) \\[4pt]
1\cdot\sqrt{1 + 1} = \sqrt{2}
\end{gathered}
```

So

```math
\int_0^1 \sqrt{1 + u^2}\;du = \frac{1}{2}\left(\ln\!\left(1 + \sqrt{2}\right) + \sqrt{2}\right)
```

*Double it.*

```math
L = \sqrt{2} + \ln\!\left(1 + \sqrt{2}\right)
```

The length is about $`2.296`$.

### Exercise 6

*The derivative.* By the Chain Rule, the factor $`\frac{1}{2}`$ from the inner function cancels the $`2`$ in front:

```math
y' = 2\sinh\!\left(\frac{x}{2}\right)\cdot\frac{1}{2} = \sinh\!\left(\frac{x}{2}\right)
```

*The integrand.* The identity $`1 + \sinh^2 u = \cosh^2 u`$ makes the expression under the root a perfect square:

```math
\sqrt{1 + \sinh^2\!\left(\frac{x}{2}\right)} = \sqrt{\cosh^2\!\left(\frac{x}{2}\right)} = \cosh\!\left(\frac{x}{2}\right)
```

No absolute value is needed, because the hyperbolic cosine is always positive.

*Integrate.*

```math
\begin{aligned}
L &= \int_0^2 \cosh\!\left(\frac{x}{2}\right)dx \\
&= \left[2\sinh\!\left(\frac{x}{2}\right)\right]_0^2 \\
&= 2\sinh(1) - 2\sinh(0) \\
&= 2\sinh(1)
\end{aligned}
```

The length is about $`2.350`$.

## Section 8.3: Surface Area of Revolution

### Exercise 7

The area of the surface made by revolving $`y = f(x)`$ about the $`x`$-axis is

```math
S = \int_a^b 2\pi\,f(x)\,\sqrt{1 + f'(x)^2}\;dx
```

*The arc length factor.* Here $`f'(x) = 2`$, so

```math
\sqrt{1 + f'(x)^2} = \sqrt{1 + 4} = \sqrt{5}
```

*The integral.* The constant $`\sqrt{5}`$ comes outside:

```math
S = 2\pi\sqrt{5}\int_1^3 (2x - 1)\,dx
```

*Integrate.*

```math
\begin{aligned}
\int_1^3 (2x - 1)\,dx &= \Big[x^2 - x\Big]_1^3 \\
&= (9 - 3) - (1 - 1) \\
&= 6
\end{aligned}
```

*The area.*

```math
S = 2\pi\sqrt{5}\cdot 6 = 12\pi\sqrt{5}
```

The area is about $`84.30`$.

**Check by geometry.** The surface is a frustum of a cone, with end radii $`f(1) = 1`$ and $`f(3) = 5`$. Its slant length is the length of the segment from $`(1, 1)`$ to $`(3, 5)`$, which is $`\sqrt{2^2 + 4^2} = 2\sqrt{5}`$. The area of a frustum is $`\pi`$ times the sum of the radii times the slant length:

```math
\pi\,(1 + 5)\cdot 2\sqrt{5} = 12\pi\sqrt{5}
```

### Exercise 8

*The arc length factor.* Here $`f'(x) = -\dfrac{1}{2}`$, so

```math
\sqrt{1 + f'(x)^2} = \sqrt{1 + \frac{1}{4}} = \frac{\sqrt{5}}{2}
```

*The integral.*

```math
\begin{aligned}
S &= \int_0^4 2\pi\left(3 - \frac{x}{2}\right)\frac{\sqrt{5}}{2}\;dx \\
&= \pi\sqrt{5}\int_0^4 \left(3 - \frac{x}{2}\right)dx
\end{aligned}
```

*Integrate.*

```math
\int_0^4 \left(3 - \frac{x}{2}\right)dx = \left[3x - \frac{x^2}{4}\right]_0^4 = 12 - 4 = 8
```

*The area.*

```math
S = 8\pi\sqrt{5}
```

The area is about $`56.20`$.

**Check by geometry.** The surface is a frustum with end radii $`f(0) = 3`$ and $`f(4) = 1`$ and slant length $`\sqrt{4^2 + 2^2} = 2\sqrt{5}`$:

```math
\pi\,(3 + 1)\cdot 2\sqrt{5} = 8\pi\sqrt{5}
```

### Exercise 9

*The derivative.* Write $`f(x) = (2x)^{1/2}`$:

```math
f'(x) = \frac{1}{2}\,(2x)^{-1/2}\cdot 2 = \frac{1}{\sqrt{2x}}
```

*The arc length factor.*

```math
\sqrt{1 + f'(x)^2} = \sqrt{1 + \frac{1}{2x}} = \sqrt{\frac{2x + 1}{2x}}
```

*Multiply by $`f(x)`$.* The factor $`\sqrt{2x}`$ cancels the denominator under the root:

```math
f(x)\,\sqrt{1 + f'(x)^2} = \sqrt{2x}\cdot\sqrt{\frac{2x + 1}{2x}} = \sqrt{2x + 1}
```

*The integral.*

```math
S = 2\pi\int_1^2 \sqrt{2x + 1}\;dx
```

*Find an antiderivative.* Because of the inner function $`2x + 1`$, divide by $`2`$:

```math
\begin{aligned}
\int (2x + 1)^{1/2}\,dx &= \frac{1}{2}\cdot\frac{2}{3}\,(2x + 1)^{3/2} \\
&= \frac{1}{3}\,(2x + 1)^{3/2}
\end{aligned}
```

*Evaluate.* The inner function is $`5`$ at $`x = 2`$ and $`3`$ at $`x = 1`$:

```math
\begin{aligned}
S &= 2\pi\cdot\frac{1}{3}\left(5^{3/2} - 3^{3/2}\right) \\
&= \frac{2\pi}{3}\left(5\sqrt{5} - 3\sqrt{3}\right)
\end{aligned}
```

The area is about $`12.53`$.

## Section 5.8: Numerical Integration (Error Bounds)

### Exercise 10

*Substitute the known quantities into the error bound.* Here $`K_2 = 2`$ and $`b - a = 1`$:

```math
\frac{K_2\,(b - a)^3}{12n^2} = \frac{2\cdot 1^3}{12n^2} = \frac{1}{6n^2}
```

*Require the bound to be below $`10^{-4}`$.*

```math
\frac{1}{6n^2} \lt \frac{1}{10^4}
```

*Solve for $`n`$.* Take reciprocals of both sides, which reverses the inequality:

```math
\begin{aligned}
6n^2 &\gt 10^4 \\
n^2 &\gt \frac{10^4}{6} \approx 1666.7 \\
n &\gt \sqrt{1666.7} \approx 40.8
\end{aligned}
```

*Round up.* The number of subintervals must be a whole number, so the smallest that works is

```math
n = 41
```

**Check.** With $`n = 40`$ the bound is $`\dfrac{1}{9600} \approx 1.04\times 10^{-4}`$, which is too large. With $`n = 41`$ it is $`\dfrac{1}{10086} \approx 0.99\times 10^{-4}`$, which is small enough.
