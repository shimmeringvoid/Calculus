# Chapter 4 Solutions: Inverse Functions & Inverse Trigonometry

## Section 4.3: Inverse Functions & Their Derivatives

### Exercise 1

In each part, solve the equation for $`x`$ in terms of $`y`$. If that can be done in exactly one way, the result is the inverse function $`x = g^{-1}(y)`$.

**(a)** $`y = 3x - 6`$

```math
\begin{aligned}
y + 6 &= 3x \\
x &= \frac{y + 6}{3}
\end{aligned}
```

So $`g^{-1}(y) = \dfrac{y + 6}{3}`$.

**(b)** $`y = 1 + x^{-1}`$

Move the $`1`$ across, then take reciprocals of both sides:

```math
\begin{aligned}
y - 1 &= \frac{1}{x} \\
x &= \frac{1}{y - 1}
\end{aligned}
```

So $`g^{-1}(y) = \dfrac{1}{y - 1}`$, defined for $`y \neq 1`$.

**(c)** $`y = \dfrac{1}{x - a}`$

Take reciprocals of both sides, then add $`a`$:

```math
\begin{aligned}
x - a &= \frac{1}{y} \\
x &= a + \frac{1}{y}
\end{aligned}
```

As a single fraction,

```math
g^{-1}(y) = \frac{1 + ay}{y}
```

defined for $`y \neq 0`$.

**(d)** $`y = x^2 - 1`$

Solving for $`x`$ gives two answers, not one:

```math
x^2 = y + 1 \qquad\Longrightarrow\qquad x = \pm\sqrt{y + 1}
```

For example, $`x = 1`$ and $`x = -1`$ both give $`y = 0`$. The function is not one-to-one on the whole real line, so it has **no inverse** there.

It becomes invertible if its domain is restricted. On $`x \ge 0`$, for instance, the inverse is $`x = \sqrt{y + 1}`$.

### Exercise 2

The two given values of $`f`$ are two values of the inverse, read backwards:

```math
\begin{gathered}
f(2) = 3 \quad\Longrightarrow\quad f^{-1}(3) = 2 \\[4pt]
f(3) = 5 \quad\Longrightarrow\quad f^{-1}(5) = 3
\end{gathered}
```

The inverse of an increasing function is itself increasing. Since $`3 \lt 4 \lt 5`$,

```math
f^{-1}(3) \lt f^{-1}(4) \lt f^{-1}(5)
```

that is,

```math
2 \lt f^{-1}(4) \lt 3
```

So $`f^{-1}(4)`$ is some number strictly between $`2`$ and $`3`$. Nothing more precise can be said without knowing more about $`f`$.

This assumes that $`4`$ is a value of $`f`$ at all. It is whenever $`f`$ is continuous, by the Intermediate Value Theorem.

### Exercise 3

A function is invertible on the whole real line exactly when it is one-to-one there. Look at the derivative:

```math
y' = m + 3x^2
```

*If $`m \gt 0`$.* Then $`y' \ge m \gt 0`$ for every $`x`$. The function is strictly increasing, so it is one-to-one.

*If $`m = 0`$.* Then $`y = x^3`$ and $`y' = 3x^2`$, which is zero only at the single point $`x = 0`$ and positive everywhere else. The function is still strictly increasing, so it is one-to-one.

*If $`m \lt 0`$.* Factor the function:

```math
y = x\left(x^2 + m\right)
```

It is zero at three different points,

```math
x = 0 \qquad\text{and}\qquad x = \pm\sqrt{-m}
```

Three inputs share the output $`0`$, so the function is not one-to-one.

**Conclusion.** The function is invertible on $`(-\infty, \infty)`$ exactly when $`m \ge 0`$.

### Exercise 4

The derivative of an inverse function is the reciprocal of the derivative of the original function:

```math
\frac{dx}{dy} = \frac{1}{dy/dx}
```

Here $`y = \sin x`$, so $`\dfrac{dy}{dx} = \cos x`$. At $`x = \dfrac{\pi}{6}`$,

```math
\frac{dy}{dx} = \cos\frac{\pi}{6} = \frac{\sqrt{3}}{2}
```

Taking the reciprocal,

```math
\frac{dx}{dy} = \frac{2}{\sqrt{3}} = \frac{2\sqrt{3}}{3} \approx 1.155
```

## Section 4.4: Inverse Trigonometric Functions

### Exercise 5

The sine function is not one-to-one. Infinitely many angles have sine equal to $`0`$:

```math
\sin 0 = 0, \qquad \sin\pi = 0, \qquad \sin 2\pi = 0, \qquad \ldots
```

An inverse function must return a single value, so one of these angles has to be chosen. The choice is made by restricting the sine to the interval

```math
-\frac{\pi}{2} \le x \le \frac{\pi}{2}
```

on which it is one-to-one. The function $`\sin^{-1}`$ is the inverse of that restricted sine, and its values always lie in that interval.

The only angle in $`\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]`$ whose sine is $`0`$ is $`0`$ itself. So

```math
\sin^{-1}(0) = 0
```

The angle $`\pi`$ also has sine $`0`$, but it lies outside the interval, so $`\sin^{-1}`$ never returns it.

### Exercise 6

The derivative of the inverse sine is

```math
\frac{dx}{dy} = \frac{1}{\sqrt{1 - y^2}}
```

Set it equal to $`2`$ and solve for $`y`$:

```math
\begin{aligned}
\frac{1}{\sqrt{1 - y^2}} &= 2 \\
\sqrt{1 - y^2} &= \frac{1}{2} \\
1 - y^2 &= \frac{1}{4} \\
y^2 &= \frac{3}{4} \\
y &= \pm\frac{\sqrt{3}}{2}
\end{aligned}
```

The matching values of $`x`$ are

```math
x = \sin^{-1}\!\left(\pm\frac{\sqrt{3}}{2}\right) = \pm\frac{\pi}{3}
```

So there are two points on the graph of $`x = \sin^{-1} y`$ with slope $`2`$:

```math
\begin{gathered}
(y, x) = \left(\frac{\sqrt{3}}{2},\ \frac{\pi}{3}\right) \\[4pt]
(y, x) = \left(-\frac{\sqrt{3}}{2},\ -\frac{\pi}{3}\right)
\end{gathered}
```

### Exercise 7

The derivative of the inverse tangent is

```math
\frac{dx}{dy} = \frac{1}{1 + y^2}
```

*At $`y = 0`$.*

```math
\frac{dx}{dy} = \frac{1}{1 + 0} = 1
```

*At $`y = 1`$.*

```math
\frac{dx}{dy} = \frac{1}{1 + 1} = \frac{1}{2}
```

The graph is steepest at the origin and flattens as $`y`$ grows.

### Exercise 8

**(a) False.** The first half of the statement is correct. The two derivatives are

```math
\begin{aligned}
\frac{d}{dy}\,\sin^{-1} y &= \frac{1}{\sqrt{1 - y^2}} \\[4pt]
\frac{d}{dy}\left(-\cos^{-1} y\right) &= -\left(-\frac{1}{\sqrt{1 - y^2}}\right) = \frac{1}{\sqrt{1 - y^2}}
\end{aligned}
```

But two functions with the same derivative need not be equal. They can differ by a constant, and these two do:

```math
\sin^{-1} y = -\cos^{-1} y + \frac{\pi}{2}
```

A single value shows the difference. At $`y = 0`$,

```math
\sin^{-1}(0) = 0 \qquad\text{but}\qquad -\cos^{-1}(0) = -\frac{\pi}{2}
```

**(b) True.** Let $`x = \sin^{-1} y`$, so that $`\sin x = y`$ and $`x`$ lies in $`\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]`$.

The sine is an odd function, so

```math
\sin(-x) = -\sin x = -y
```

The angle $`-x`$ also lies in $`\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]`$, so it is the value that $`\sin^{-1}`$ returns for the input $`-y`$:

```math
\sin^{-1}(-y) = -x = -\sin^{-1} y
```

That is the definition of an odd function. The same argument shows that the inverse of any odd one-to-one function is odd.

### Exercise 9

*First derivative.* Write it with a negative exponent, ready for the Chain Rule:

```math
\frac{dx}{dy} = \frac{1}{\sqrt{1 - y^2}} = \left(1 - y^2\right)^{-1/2}
```

*Second derivative.* The outer function is a power and the inner function is $`1 - y^2`$, whose derivative is $`-2y`$:

```math
\begin{aligned}
\frac{d^2x}{dy^2} &= -\frac{1}{2}\left(1 - y^2\right)^{-3/2}\cdot(-2y) \\
&= y\left(1 - y^2\right)^{-3/2}
\end{aligned}
```

Written as a fraction,

```math
\frac{d^2x}{dy^2} = \frac{y}{\left(1 - y^2\right)^{3/2}}
```

### Exercise 10

Separate the function into an outer and an inner part:

```math
z = u^2 \qquad\text{where}\qquad u = \sin^{-1} x
```

Differentiate each part:

```math
\frac{dz}{du} = 2u \qquad\text{and}\qquad \frac{du}{dx} = \frac{1}{\sqrt{1 - x^2}}
```

Multiply, and put $`u = \sin^{-1} x`$ back:

```math
\frac{dz}{dx} = 2\sin^{-1} x\cdot\frac{1}{\sqrt{1 - x^2}} = \frac{2\sin^{-1} x}{\sqrt{1 - x^2}}
```
