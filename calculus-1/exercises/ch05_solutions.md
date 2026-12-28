# Chapter 5 Solutions: Integration

## Section 5.1: Antiderivatives

### Exercise 1

Integrate one term at a time, using the Power Rule for antiderivatives,

```math
\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \qquad (n \neq -1)
```

The three terms give

```math
\begin{aligned}
\int 6x^2\,dx &= 6\cdot\frac{x^3}{3} = 2x^3 \\
\int -4x\,dx &= -4\cdot\frac{x^2}{2} = -2x^2 \\
\int 5\,dx &= 5x
\end{aligned}
```

Add them, with a single constant of integration:

```math
\int \left(6x^2 - 4x + 5\right)dx = 2x^3 - 2x^2 + 5x + C
```

**Check.** Differentiating the answer gives $`6x^2 - 4x + 5`$, the original integrand.

### Exercise 2

*Step 1: find the general antiderivative.* The first term is a power:

```math
\int 6x^5\,dx = x^6
```

For the second term, recall that $`\dfrac{d}{dx}\cot u = -\csc^2 u`$. With the Chain Rule,

```math
\frac{d}{dx}\cot(7x) = -7\csc^2(7x)
```

which is exactly the second term of $`F'(x)`$. So

```math
F(x) = x^6 + \cot(7x) + C
```

*Step 2: use the condition $`F(\pi/2) = 1`$ to find $`C`$.* The cotangent needed is

```math
\cot\frac{7\pi}{2} = \frac{\cos(7\pi/2)}{\sin(7\pi/2)} = \frac{0}{-1} = 0
```

So the condition reads

```math
\begin{gathered}
\left(\frac{\pi}{2}\right)^6 + 0 + C = 1 \\[4pt]
\Longrightarrow\quad C = 1 - \left(\frac{\pi}{2}\right)^6
\end{gathered}
```

*Step 3: write the answer.*

```math
F(x) = x^6 + \cot(7x) + 1 - \left(\frac{\pi}{2}\right)^6
```

## Section 5.2: Definite Integrals

### Exercise 3

The function $`f(x) = 3x + 2`$ is positive on $`[1, 3]`$, so the area is the definite integral, defined as a limit of Riemann sums:

```math
\int_1^3 (3x + 2)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i)\,\Delta x
```

*Step 1: cut $`[1, 3]`$ into $`n`$ equal pieces.* Each has width

```math
\Delta x = \frac{3 - 1}{n} = \frac{2}{n}
```

and the right endpoint of the $`i`$th piece is

```math
x_i = 1 + i\,\Delta x = 1 + \frac{2i}{n}
```

*Step 2: the height of the $`i`$th rectangle.*

```math
f(x_i) = 3\left(1 + \frac{2i}{n}\right) + 2 = 5 + \frac{6i}{n}
```

*Step 3: the area of the $`i`$th rectangle.*

```math
f(x_i)\,\Delta x = \left(5 + \frac{6i}{n}\right)\frac{2}{n} = \frac{10}{n} + \frac{12\,i}{n^2}
```

*Step 4: add up the $`n`$ rectangles.* Two sums are needed:

```math
\sum_{i=1}^{n} 1 = n \qquad\text{and}\qquad \sum_{i=1}^{n} i = \frac{n(n + 1)}{2}
```

With them,

```math
\begin{aligned}
\sum_{i=1}^{n} f(x_i)\,\Delta x &= \frac{10}{n}\cdot n + \frac{12}{n^2}\cdot\frac{n(n + 1)}{2} \\
&= 10 + \frac{6(n + 1)}{n} \\
&= 16 + \frac{6}{n}
\end{aligned}
```

*Step 5: let $`n \to \infty`$.* The term $`\frac{6}{n}`$ tends to $`0`$, so

```math
\text{Area} = \lim_{n \to \infty}\left(16 + \frac{6}{n}\right) = 16
```

**Check by geometry.** The region is a trapezoid of width $`2`$ with parallel sides $`f(1) = 5`$ and $`f(3) = 11`$:

```math
\text{Area} = \frac{5 + 11}{2}\cdot 2 = 16
```

### Exercise 4

*The first integral.* An integral over $`[1, 5]`$ splits at $`x = 3`$:

```math
\int_1^5 f(x)\,dx = \int_1^3 f(x)\,dx + \int_3^5 f(x)\,dx
```

Substitute the two known values and solve for the third:

```math
\begin{gathered}
12 = 5 + \int_3^5 f(x)\,dx \\[4pt]
\Longrightarrow\quad \int_3^5 f(x)\,dx = 7
\end{gathered}
```

*The second integral.* Two properties are used. A constant factor comes out of the integral, and reversing the limits changes the sign:

```math
\begin{aligned}
\int_5^1 2f(x)\,dx &= 2\int_5^1 f(x)\,dx \\
&= -2\int_1^5 f(x)\,dx \\
&= -2(12) \\
&= -24
\end{aligned}
```

## Section 5.3: Fundamental Theorem of Calculus

### Exercise 5

*Find an antiderivative.*

```math
\int (2\sin x + 3)\,dx = -2\cos x + 3x + C
```

*Evaluate it at the two limits and subtract.*

```math
\int_0^{\pi} (2\sin x + 3)\,dx = \Big[-2\cos x + 3x\Big]_0^{\pi}
```

At the upper limit, $`\cos\pi = -1`$:

```math
-2(-1) + 3\pi = 2 + 3\pi
```

At the lower limit, $`\cos 0 = 1`$:

```math
-2(1) + 3(0) = -2
```

Subtracting,

```math
(2 + 3\pi) - (-2) = 4 + 3\pi
```

### Exercise 6

Call the integrand $`f(x)`$, and replace $`x`$ by $`-x`$. Because $`\cos(-x) = \cos x`$,

```math
\begin{aligned}
f(-x) &= \frac{(-x)^3 + (-x)\cos(-x)}{\cos^2(-x) + 1} \\
&= \frac{-x^3 - x\cos x}{\cos^2 x + 1} \\
&= -f(x)
\end{aligned}
```

So $`f`$ is an **odd** function. It is also continuous on $`[-2, 2]`$, because its denominator $`\cos^2 x + 1`$ is never less than $`1`$.

For an odd function, the area below the axis on one side of the origin cancels the area above the axis on the other side. Over an interval that is symmetric about $`0`$,

```math
\int_{-2}^{2} f(x)\,dx = 0
```

### Exercise 7

When both limits of integration depend on $`x`$, the derivative is

```math
\begin{aligned}
&\frac{d}{dx}\int_{a(x)}^{b(x)} g(t)\,dt \\
&\qquad= g\big(b(x)\big)\,b'(x) - g\big(a(x)\big)\,a'(x)
\end{aligned}
```

Here

```math
g(t) = \sqrt{t^2 + 1}, \qquad b(x) = x^3, \qquad a(x) = x
```

*The upper limit* contributes

```math
g\!\left(x^3\right)\cdot\frac{d}{dx}\,x^3 = \sqrt{x^6 + 1}\cdot 3x^2
```

*The lower limit* contributes

```math
g(x)\cdot\frac{d}{dx}\,x = \sqrt{x^2 + 1}\cdot 1
```

Subtracting the second from the first,

```math
\frac{d}{dx}\int_{x}^{x^3} \sqrt{t^2 + 1}\,dt = 3x^2\sqrt{x^6 + 1} - \sqrt{x^2 + 1}
```

## Section 5.4: Method of Substitution

### Exercise 8

*Choose the substitution.* The factor $`x`$ is, up to a constant, the derivative of the inside $`x^2 - 2`$. Let

```math
\begin{gathered}
u = x^2 - 2 \\[4pt]
\Longrightarrow\quad du = 2x\,dx \\[4pt]
\Longrightarrow\quad x\,dx = \frac{1}{2}\,du
\end{gathered}
```

*Rewrite the integral in terms of $`u`$.*

```math
\int x\left(x^2 - 2\right)^{15}dx = \frac{1}{2}\int u^{15}\,du
```

*Integrate.*

```math
\frac{1}{2}\cdot\frac{u^{16}}{16} + C = \frac{u^{16}}{32} + C
```

*Return to $`x`$.*

```math
\int x\left(x^2 - 2\right)^{15}dx = \frac{\left(x^2 - 2\right)^{16}}{32} + C
```

### Exercise 9

*Choose the substitution.* The factor $`x^3`$ is, up to a constant, the derivative of the inside $`x^4 - 2`$. Let

```math
\begin{gathered}
u = x^4 - 2 \\[4pt]
\Longrightarrow\quad du = 4x^3\,dx \\[4pt]
\Longrightarrow\quad x^3\,dx = \frac{1}{4}\,du
\end{gathered}
```

*Rewrite the integral in terms of $`u`$.*

```math
\int x^3\cos\!\left(x^4 - 2\right)dx = \frac{1}{4}\int \cos u\,du
```

*Integrate, and return to $`x`$.*

```math
\frac{1}{4}\sin u + C = \frac{\sin\!\left(x^4 - 2\right)}{4} + C
```

### Exercise 10

*Choose the substitution.*

```math
\begin{gathered}
u = x^4 + 2 \\[4pt]
\Longrightarrow\quad du = 4x^3\,dx \\[4pt]
\Longrightarrow\quad x^3\,dx = \frac{1}{4}\,du
\end{gathered}
```

*Change the limits.* This is a definite integral, so the limits change along with the variable:

```math
\begin{gathered}
x = 0 \;\Longrightarrow\; u = 2 \\[4pt]
x = 1 \;\Longrightarrow\; u = 3
\end{gathered}
```

*Rewrite the integral in terms of $`u`$.*

```math
\int_0^1 \frac{x^3}{\sqrt{x^4 + 2}}\,dx = \frac{1}{4}\int_2^3 u^{-1/2}\,du
```

*Integrate.* An antiderivative of $`u^{-1/2}`$ is $`2u^{1/2} = 2\sqrt{u}`$:

```math
\frac{1}{4}\Big[2\sqrt{u}\,\Big]_2^3 = \frac{1}{2}\left(\sqrt{3} - \sqrt{2}\right)
```

Because the limits were changed, there is no need to return to $`x`$. The value is about $`0.1589`$.

### Exercise 11

*Choose the substitution.* The factor $`2x + 1`$ is exactly the derivative of $`x^2 + x + 1`$. Let

```math
u = x^2 + x + 1 \qquad\Longrightarrow\qquad du = (2x + 1)\,dx
```

*Change the limits.*

```math
\begin{gathered}
x = -1 \;\Longrightarrow\; u = 1 - 1 + 1 = 1 \\[4pt]
x = 1 \;\Longrightarrow\; u = 1 + 1 + 1 = 3
\end{gathered}
```

*Rewrite the integral in terms of $`u`$.*

```math
\int_{-1}^{1} (2x + 1)\left(x^2 + x + 1\right)^2 dx = \int_1^3 u^2\,du
```

*Integrate.*

```math
\left[\frac{u^3}{3}\right]_1^3 = \frac{27}{3} - \frac{1}{3} = \frac{26}{3}
```

### Exercise 12

*Choose the substitution.* The factor $`\sin(2x)`$ is, up to a constant, the derivative of the expression under the root. Let

```math
\begin{gathered}
u = \cos(2x) + 2 \\[4pt]
\Longrightarrow\quad du = -2\sin(2x)\,dx \\[4pt]
\Longrightarrow\quad \sin(2x)\,dx = -\frac{1}{2}\,du
\end{gathered}
```

*Change the limits.*

```math
\begin{gathered}
x = 0 \;\Longrightarrow\; u = \cos 0 + 2 = 3 \\[4pt]
x = \frac{\pi}{2} \;\Longrightarrow\; u = \cos\pi + 2 = 1
\end{gathered}
```

*Rewrite the integral in terms of $`u`$.* The new limits run from $`3`$ down to $`1`$:

```math
\begin{aligned}
&\int_0^{\pi/2} \sin(2x)\sqrt{\cos(2x) + 2}\;dx \\
&\qquad= -\frac{1}{2}\int_3^1 \sqrt{u}\,du
\end{aligned}
```

Reversing the limits removes the minus sign:

```math
-\frac{1}{2}\int_3^1 \sqrt{u}\,du = \frac{1}{2}\int_1^3 u^{1/2}\,du
```

*Integrate.* An antiderivative of $`u^{1/2}`$ is $`\frac{2}{3}u^{3/2}`$:

```math
\frac{1}{2}\left[\frac{2}{3}\,u^{3/2}\right]_1^3 = \frac{1}{3}\left(3^{3/2} - 1^{3/2}\right) = \frac{1}{3}\left(3\sqrt{3} - 1\right)
```

Multiplying out,

```math
\int_0^{\pi/2} \sin(2x)\sqrt{\cos(2x) + 2}\;dx = \sqrt{3} - \frac{1}{3}
```

## Section 5.5: Numerical Integration

### Exercise 13

*The subintervals.* With $`n = 4`$ on $`[0, 2]`$,

```math
\Delta x = \frac{2 - 0}{4} = 0.5
```

so the nodes are $`0,\ 0.5,\ 1,\ 1.5,\ 2`$.

*The function values at the nodes*, for $`f(x) = \dfrac{1}{1 + x^2}`$:

```math
\begin{aligned}
f(0) &= \frac{1}{1} = 1 \\
f(0.5) &= \frac{1}{1.25} = \frac{4}{5} \\
f(1) &= \frac{1}{2} \\
f(1.5) &= \frac{1}{3.25} = \frac{4}{13} \\
f(2) &= \frac{1}{5}
\end{aligned}
```

*The Trapezoidal Rule.* The two end values are counted once and the interior values twice:

```math
\begin{aligned}
T_4 = \frac{\Delta x}{2}\Big[&f(0) + 2f(0.5) + 2f(1) \\
&+ 2f(1.5) + f(2)\Big]
\end{aligned}
```

Substituting,

```math
\begin{aligned}
T_4 &= \frac{0.5}{2}\left[1 + 2\cdot\frac{4}{5} + 2\cdot\frac{1}{2} + 2\cdot\frac{4}{13} + \frac{1}{5}\right] \\
&= \frac{1}{4}\left[1 + \frac{8}{5} + 1 + \frac{8}{13} + \frac{1}{5}\right] \\
&= \frac{1}{4}\cdot\frac{287}{65} \\
&= \frac{287}{260} \approx 1.1038
\end{aligned}
```

*Compare with the exact value.* An antiderivative of $`\dfrac{1}{1 + x^2}`$ is $`\arctan x`$, so the integral is exactly

```math
\arctan 2 \approx 1.1071
```

Four trapezoids already give the answer to within about $`0.003`$.
