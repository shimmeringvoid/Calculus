# Chapter 4 Solutions: Applications of the Derivative

## Section 4.1: Linearization & Tangent Lines

### Exercise 1

The linearization of $`f`$ at $`x = a`$ is the tangent line there, written as a function:

```math
L(x) = f(a) + f'(a)\,(x - a)
```

So two numbers are needed, $`f(1)`$ and $`f'(1)`$.

*The value at $`a = 1`$.*

```math
\begin{aligned}
f(1) &= 1^4 - 2(1)^3 + 5(1) + 3 \\
&= 1 - 2 + 5 + 3 \\
&= 7
\end{aligned}
```

*The slope at $`a = 1`$.*

```math
f'(x) = 4x^3 - 6x^2 + 5
```

```math
f'(1) = 4 - 6 + 5 = 3
```

*The linearization.*

```math
\begin{aligned}
L(x) &= f(1) + f'(1)\,(x - 1) \\
&= 7 + 3(x - 1) \\
&= 3x + 4
\end{aligned}
```

### Exercise 2

From Exercise 1, $`L(x) = 3x + 4`$.

*The approximate value.*

```math
L(1.1) = 3(1.1) + 4 = 7.3
```

*The exact value.* Since $`1.1^3 = 1.331`$ and $`1.1^4 = 1.4641`$,

```math
\begin{aligned}
f(1.1) &= 1.4641 - 2(1.331) + 5(1.1) + 3 \\
&= 1.4641 - 2.662 + 5.5 + 3 \\
&= 7.3021
\end{aligned}
```

*The absolute error.*

```math
\vert f(1.1) - L(1.1) \vert = \vert 7.3021 - 7.3 \vert = 0.0021
```

The tangent line is off by about two thousandths at a distance of $`0.1`$ from the point of tangency.

### Exercise 3

*The value at $`a = 1`$.*

```math
g(1) = 1^2\,\sin\frac{\pi}{2} = 1
```

*The derivative.* The function is a product, and its second factor needs the Chain Rule:

```math
g'(x) = 2x\,\sin\!\left(\frac{\pi x}{2}\right) + x^2\cdot\frac{\pi}{2}\cos\!\left(\frac{\pi x}{2}\right)
```

*The slope at $`a = 1`$.* Here $`\sin\frac{\pi}{2} = 1`$ and $`\cos\frac{\pi}{2} = 0`$, so the second term drops out:

```math
g'(1) = 2(1)(1) + 1^2\cdot\frac{\pi}{2}\cdot 0 = 2
```

*The linearization.*

```math
\begin{aligned}
L(x) &= g(1) + g'(1)\,(x - 1) \\
&= 1 + 2(x - 1) \\
&= 2x - 1
\end{aligned}
```

### Exercise 4

*The value at $`a = 0`$.*

```math
s(0) = \sin 0 = 0
```

*The slope at $`a = 0`$.*

```math
s'(x) = \cos x \qquad\Longrightarrow\qquad s'(0) = \cos 0 = 1
```

*The linearization.*

```math
L(x) = s(0) + s'(0)\,(x - 0) = 0 + 1\cdot x = x
```

This is the familiar approximation $`\sin x \approx x`$ for small $`x`$.

### Exercise 5

*The value at $`a = 1`$.*

```math
f(1) = \sin\pi = 0
```

*The derivative.* The inner function is $`\dfrac{\pi}{x} = \pi x^{-1}`$, whose derivative is $`-\dfrac{\pi}{x^2}`$. By the Chain Rule,

```math
f'(x) = \cos\!\left(\frac{\pi}{x}\right)\cdot\left(-\frac{\pi}{x^2}\right)
```

*The slope at $`a = 1`$.* Since $`\cos\pi = -1`$,

```math
f'(1) = (-1)\cdot(-\pi) = \pi
```

*The linearization.*

```math
\begin{aligned}
L(x) &= f(1) + f'(1)\,(x - 1) \\
&= 0 + \pi\,(x - 1) \\
&= \pi x - \pi
\end{aligned}
```

### Exercise 6

Write the inner function as

```math
u(x) = -\frac{4\pi}{x^2} = -4\pi x^{-2}
```

so that $`h(x) = \tan u`$.

*The value at $`a = 4`$.*

```math
\begin{gathered}
u(4) = -\frac{4\pi}{16} = -\frac{\pi}{4} \\[4pt]
h(4) = \tan\!\left(-\frac{\pi}{4}\right) = -1
\end{gathered}
```

*The derivative.* First the inner function:

```math
u'(x) = 8\pi x^{-3} = \frac{8\pi}{x^3}
```

Then, by the Chain Rule,

```math
h'(x) = \sec^2(u)\cdot u'(x) = \sec^2\!\left(-\frac{4\pi}{x^2}\right)\cdot\frac{8\pi}{x^3}
```

*The slope at $`a = 4`$.* Two numbers are needed:

```math
\begin{gathered}
\sec^2\!\left(-\frac{\pi}{4}\right) = \frac{1}{\cos^2(\pi/4)} = \frac{1}{1/2} = 2 \\[4pt]
u'(4) = \frac{8\pi}{64} = \frac{\pi}{8}
\end{gathered}
```

Their product is the slope:

```math
h'(4) = 2\cdot\frac{\pi}{8} = \frac{\pi}{4}
```

*The linearization.*

```math
L(x) = h(4) + h'(4)\,(x - 4) = -1 + \frac{\pi}{4}\,(x - 4)
```

## Section 4.2: Newton's Method

### Exercise 7

One step of Newton's Method replaces the guess $`x_0`$ by

```math
x_1 = x_0 - \frac{f(x_0)}{f'(x_0)}
```

The derivative is

```math
f'(x) = 5x^4 - 6x
```

Evaluate the function and its derivative at $`x_0 = -1`$:

```math
\begin{aligned}
f(-1) &= (-1)^5 - 3(-1)^2 + 1 \\
&= -1 - 3 + 1 = -3 \\[6pt]
f'(-1) &= 5(-1)^4 - 6(-1) \\
&= 5 + 6 = 11
\end{aligned}
```

Substitute into the Newton step:

```math
x_1 = -1 - \frac{-3}{11} = -1 + \frac{3}{11} = -\frac{8}{11}
```

### Exercise 8

The derivative is

```math
f'(x) = 7x^6 - 2
```

Evaluate at $`x_0 = 0`$:

```math
f(0) = 1 \qquad\text{and}\qquad f'(0) = -2
```

One Newton step:

```math
x_1 = x_0 - \frac{f(x_0)}{f'(x_0)} = 0 - \frac{1}{-2} = \frac{1}{2}
```

### Exercise 9

The derivative is

```math
f'(x) = 6x^5 + 4x - 1
```

Evaluate at $`x_0 = 1`$:

```math
\begin{aligned}
f(1) &= 1 + 2 - 1 - 1 = 1 \\
f'(1) &= 6 + 4 - 1 = 9
\end{aligned}
```

One Newton step:

```math
x_1 = x_0 - \frac{f(x_0)}{f'(x_0)} = 1 - \frac{1}{9} = \frac{8}{9}
```

### Exercise 10

The derivative, using the Chain Rule on the sine, is

```math
f'(x) = 7x^6 - \pi\cos(\pi x)
```

Evaluate at $`x_0 = 1`$, where $`\sin\pi = 0`$ and $`\cos\pi = -1`$:

```math
\begin{aligned}
f(1) &= 1^7 - \sin\pi = 1 - 0 = 1 \\
f'(1) &= 7 - \pi\,(-1) = 7 + \pi
\end{aligned}
```

One Newton step:

```math
x_1 = x_0 - \frac{f(x_0)}{f'(x_0)} = 1 - \frac{1}{7 + \pi}
```

As a single fraction this is $`\dfrac{6 + \pi}{7 + \pi}`$, about $`0.9014`$.

### Exercise 11

The derivative, using the Chain Rule on the cosine, is

```math
f'(x) = -\pi\sin(\pi x) - 6x^2
```

Evaluate at $`x_0 = \frac{1}{2}`$, where $`\cos\frac{\pi}{2} = 0`$ and $`\sin\frac{\pi}{2} = 1`$:

```math
\begin{aligned}
f\!\left(\tfrac{1}{2}\right) &= 0 - 2\left(\tfrac{1}{2}\right)^3 = -\frac{1}{4} \\
f'\!\left(\tfrac{1}{2}\right) &= -\pi - 6\left(\tfrac{1}{2}\right)^2 = -\pi - \frac{3}{2}
\end{aligned}
```

One Newton step:

```math
\begin{aligned}
x_1 &= x_0 - \frac{f(x_0)}{f'(x_0)} \\
&= \frac{1}{2} - \frac{-\frac{1}{4}}{-\pi - \frac{3}{2}} \\
&= \frac{1}{2} - \frac{\frac{1}{4}}{\pi + \frac{3}{2}}
\end{aligned}
```

Multiply the top and bottom of the last fraction by $`4`$ to clear the small fractions:

```math
x_1 = \frac{1}{2} - \frac{1}{4\pi + 6}
```

As a single fraction this is $`\dfrac{\pi + 1}{2\pi + 3}`$, about $`0.4461`$.

### Exercise 12

For $`f(x) = x^3 - 10`$ the derivative is $`f'(x) = 3x^2`$, so the Newton step is

```math
x_{n+1} = x_n - \frac{x_n^3 - 10}{3x_n^2}
```

*First step*, from $`x_0 = 2`$:

```math
x_1 = 2 - \frac{8 - 10}{12} = 2 + \frac{1}{6} = \frac{13}{6}
```

*Second step*, from $`x_1 = \frac{13}{6}`$. The pieces are

```math
\begin{aligned}
x_1^3 - 10 &= \frac{2197}{216} - \frac{2160}{216} = \frac{37}{216} \\
3x_1^2 &= 3\cdot\frac{169}{36} = \frac{169}{12}
\end{aligned}
```

Their quotient is

```math
\frac{37}{216}\cdot\frac{12}{169} = \frac{37}{3042}
```

and so

```math
\begin{aligned}
x_2 &= \frac{13}{6} - \frac{37}{3042} \\
&= \frac{6591 - 37}{3042} \\
&= \frac{6554}{3042} \\
&= \frac{3277}{1521} \approx 2.154504
\end{aligned}
```

*Distance from the true root.* Since $`\sqrt[3]{10} \approx 2.154435`$,

```math
\left\vert x_2 - \sqrt[3]{10} \right\vert \approx 0.000069
```

Two steps have already brought the error below one ten-thousandth.

### Exercise 13

For $`f(x) = x^4 - 5`$ the derivative is $`f'(x) = 4x^3`$, so the Newton step is

```math
x_{n+1} = x_n - \frac{x_n^4 - 5}{4x_n^3}
```

*First step*, from $`x_0 = 1`$:

```math
x_1 = 1 - \frac{1 - 5}{4} = 1 + 1 = 2
```

*Second step*, from $`x_1 = 2`$:

```math
x_2 = 2 - \frac{16 - 5}{32} = 2 - \frac{11}{32} = \frac{53}{32} = 1.65625
```

*Distance from the true root.* Since $`\sqrt[4]{5} \approx 1.495349`$,

```math
\left\vert x_2 - \sqrt[4]{5} \right\vert \approx 0.1609
```

The starting guess $`x_0 = 1`$ was poor, and the first step overshot the root. The iterates are now approaching it from above, but two steps are not yet enough for an accurate answer.

### Exercise 14

All three parts use the same relation,

```math
F(x) = x - \frac{f(x)}{f'(x)}
```

with a different quantity unknown each time.

**(a)** Substitute $`x = 7`$, $`f(7) = 30`$ and $`f'(7) = 6`$:

```math
F(7) = 7 - \frac{30}{6} = 7 - 5 = 2
```

**(b)** Substitute $`x = 1`$, $`f(1) = -2`$ and $`F(1) = 3`$:

```math
3 = 1 - \frac{-2}{f'(1)} = 1 + \frac{2}{f'(1)}
```

Solve for $`f'(1)`$:

```math
\frac{2}{f'(1)} = 2 \qquad\Longrightarrow\qquad f'(1) = 1
```

**(c)** Substitute $`x = -3`$, $`f'(-3) = 11`$ and $`F(-3) = 20`$:

```math
20 = -3 - \frac{f(-3)}{11}
```

Solve for $`f(-3)`$:

```math
\frac{f(-3)}{11} = -23 \qquad\Longrightarrow\qquad f(-3) = -253
```

## Section 4.3: Optimization

### Exercise 15

Start with the first two derivatives, which all three parts use:

```math
\begin{aligned}
f'(x) &= 6x^2 - 18x - 60 = 6\,(x + 2)(x - 5) \\
f''(x) &= 12x - 18
\end{aligned}
```

**(a) Relative extrema.** The derivative is zero at $`x = -2`$ and at $`x = 5`$. Test each critical point with the second derivative.

At $`x = -2`$:

```math
f''(-2) = -42 \lt 0
```

The graph is concave down there, so $`f`$ has a **relative maximum** at $`x = -2`$. Its value is

```math
\begin{aligned}
f(-2) &= 2(-8) - 9(4) - 60(-2) + 1 \\
&= -16 - 36 + 120 + 1 \\
&= 69
\end{aligned}
```

At $`x = 5`$:

```math
f''(5) = 42 \gt 0
```

The graph is concave up there, so $`f`$ has a **relative minimum** at $`x = 5`$. Its value is

```math
\begin{aligned}
f(5) &= 2(125) - 9(25) - 60(5) + 1 \\
&= 250 - 225 - 300 + 1 \\
&= -274
\end{aligned}
```

**(b) Absolute extrema on $`[-4, 9]`$.** On a closed interval the absolute extrema occur at critical points inside the interval or at the endpoints. Both critical points lie inside $`[-4, 9]`$, so there are four candidates:

```math
\begin{aligned}
f(-4) &= -128 - 144 + 240 + 1 = -31 \\
f(-2) &= 69 \\
f(5) &= -274 \\
f(9) &= 1458 - 729 - 540 + 1 = 190
\end{aligned}
```

The largest of these is the **absolute maximum, $`190`$, at $`x = 9`$**.

The smallest is the **absolute minimum, $`-274`$, at $`x = 5`$**.

**(c) Inflection point and minimum slope.** The second derivative is zero where

```math
12x - 18 = 0 \qquad\Longrightarrow\qquad x = \frac{3}{2}
```

It is negative to the left of $`\frac{3}{2}`$ and positive to the right, so the concavity changes there. The height of the graph at that point is

```math
f\!\left(\tfrac{3}{2}\right) = \frac{27}{4} - \frac{81}{4} - 90 + 1 = -\frac{205}{2}
```

so the inflection point is $`\left(\frac{3}{2},\, -\frac{205}{2}\right)`$.

The slope of the tangent line is $`f'(x)`$, a parabola that opens upward. Its lowest point is where its own derivative $`f''(x)`$ is zero, which is the same $`x = \frac{3}{2}`$. The minimum slope is therefore

```math
\begin{aligned}
f'\!\left(\tfrac{3}{2}\right) &= 6\cdot\frac{9}{4} - 18\cdot\frac{3}{2} - 60 \\
&= \frac{27}{2} - 27 - 60 \\
&= -\frac{147}{2}
\end{aligned}
```

### Exercise 16

*Set up.* Put the corner of the rectangle that lies on the curve at the point $`(x,\ 3 - 2x^2)`$, with $`x \gt 0`$. The rectangle then has width $`x`$ and height $`3 - 2x^2`$, so its area is

```math
A(x) = x\left(3 - 2x^2\right) = 3x - 2x^3
```

*Find the critical point.*

```math
A'(x) = 3 - 6x^2
```

Setting $`A'(x) = 0`$:

```math
\begin{gathered}
6x^2 = 3 \\[4pt]
\Longrightarrow\quad x^2 = \frac{1}{2} \\[4pt]
\Longrightarrow\quad x = \frac{1}{\sqrt{2}}
\end{gathered}
```

Only the positive root is in Quadrant I.

*Confirm that it is a maximum.*

```math
A''(x) = -12x \lt 0 \qquad\text{for } x \gt 0
```

*The maximum area.* At $`x = \frac{1}{\sqrt{2}}`$ the height is $`3 - 2\cdot\frac{1}{2} = 2`$, so

```math
A_{\max} = \frac{1}{\sqrt{2}}\cdot 2 = \sqrt{2}
```

### Exercise 17

*Set up.* Put the corner that lies on the curve at $`(x,\ H(x))`$, with $`x \gt 0`$. The rectangle has width $`x`$ and height $`H(x)`$, so its perimeter is

```math
\begin{aligned}
P(x) &= 2\big(x + H(x)\big) \\
&= 2\left(x + 4x^2 - 4x + 1\right) \\
&= 8x^2 - 6x + 2
\end{aligned}
```

*Find the critical point.*

```math
P'(x) = 16x - 6 = 0 \qquad\Longrightarrow\qquad x = \frac{3}{8}
```

*Confirm that it is a minimum.*

```math
P''(x) = 16 \gt 0
```

*The minimum perimeter.*

```math
\begin{aligned}
P\!\left(\tfrac{3}{8}\right) &= 8\cdot\frac{9}{64} - 6\cdot\frac{3}{8} + 2 \\
&= \frac{9}{8} - \frac{18}{8} + \frac{16}{8} \\
&= \frac{7}{8}
\end{aligned}
```

The rectangle that achieves it is $`\frac{3}{8}`$ wide and $`H\!\left(\frac{3}{8}\right) = \frac{1}{16}`$ tall.

### Exercise 18

The derivative of the cubic is

```math
h'(x) = 3Ax^2 + 2Bx + C
```

Each of the two points gives two conditions: the graph passes through the point, and the tangent line is horizontal there.

*At the relative minimum $`(0, 0)`$.*

```math
\begin{aligned}
h(0) = 0 &\qquad\Longrightarrow\qquad D = 0 \\
h'(0) = 0 &\qquad\Longrightarrow\qquad C = 0
\end{aligned}
```

*At the relative maximum* $`(1, 1)`$, using $`C = D = 0`$:

```math
\begin{aligned}
h(1) = 1 &\qquad\Longrightarrow\qquad A + B = 1 \\
h'(1) = 0 &\qquad\Longrightarrow\qquad 3A + 2B = 0
\end{aligned}
```

*Solve the pair of equations.* From the first, $`B = 1 - A`$. Substitute into the second:

```math
\begin{aligned}
3A + 2(1 - A) &= 0 \\
A + 2 &= 0 \\
A &= -2
\end{aligned}
```

Then $`B = 1 - (-2) = 3`$. The cubic is

```math
h(x) = -2x^3 + 3x^2
```

**Check.** A horizontal tangent alone does not say which point is the minimum and which the maximum, so test with $`h''(x) = -12x + 6`$:

```math
h''(0) = 6 \gt 0 \qquad\text{and}\qquad h''(1) = -6 \lt 0
```

The first confirms a minimum at $`x = 0`$, the second a maximum at $`x = 1`$.

### Exercise 19

*Set up.* Let $`x`$ be the length of the side along the street and $`y`$ the length of each of the two sides that run back from it, both in feet. The area requirement is

```math
xy = 5000 \qquad\Longrightarrow\qquad y = \frac{5000}{x}
```

*The cost.* The street side costs $`\$30`$ per foot. The opposite side, of length $`x`$, and the two sides of length $`y`$ cost $`\$10`$ per foot:

```math
C = 30x + 10x + 10(2y) = 40x + 20y
```

Substituting $`y = \dfrac{5000}{x}`$ gives the cost as a function of $`x`$ alone:

```math
C(x) = 40x + \frac{100{,}000}{x}
```

*Find the critical point.*

```math
C'(x) = 40 - \frac{100{,}000}{x^2}
```

Setting $`C'(x) = 0`$:

```math
x^2 = \frac{100{,}000}{40} = 2500 \qquad\Longrightarrow\qquad x = 50
```

*Confirm that it is a minimum.*

```math
C''(x) = \frac{200{,}000}{x^3} \gt 0 \qquad\text{for } x \gt 0
```

*The answer.* The other dimension is

```math
y = \frac{5000}{50} = 100
```

So the lot should be $`50`$ ft along the street and $`100`$ ft deep. The minimum cost is

```math
\begin{aligned}
C(50) &= 40(50) + 20(100) \\
&= 2000 + 2000 \\
&= \$4{,}000
\end{aligned}
```

The expensive brick side is the short one, as one would expect.

## Section 4.4: Related Rates

### Exercise 20

*Check the data.* The three given values have to satisfy the equation, and they do:

```math
\begin{aligned}
A^4 &= 4^4 = 256 \\
B^2C^3 &= (-2)^2(4)^3 = 256
\end{aligned}
```

*Differentiate.* All three quantities are functions of time $`t`$, and a prime will mean a derivative with respect to $`t`$. Differentiate both sides of $`A^4 = B^2 C^3`$ with respect to $`t`$ first, and substitute the numbers only afterwards. The left side needs the Chain Rule, and the right side needs the Product Rule and then the Chain Rule:

```math
4A^3 A' = 2B\,B'\,C^3 + B^2\cdot 3C^2\,C'
```

*Substitute* $`A = 4`$, $`B = -2`$, $`B' = 3`$, $`C = 4`$ and $`C' = 5`$, one term at a time:

```math
\begin{aligned}
4A^3 A' &= 4(4)^3 A' = 256A' \\
2B\,B'\,C^3 &= 2(-2)(3)(64) = -768 \\
3B^2 C^2\,C' &= 3(4)(16)(5) = 960
\end{aligned}
```

The equation becomes

```math
256A' = -768 + 960 = 192
```

Therefore

```math
\frac{dA}{dt} = \frac{192}{256} = \frac{3}{4}
```

### Exercise 21

*Check the data.* The given values satisfy the equation:

```math
Z^2 - XY = 2^2 - (3)(-1) = 4 + 3 = 7
```

*Differentiate* both sides of $`Z^2 - XY = 7`$ with respect to $`t`$, writing a prime for a derivative with respect to $`t`$. The product $`XY`$ needs the Product Rule, and the right side is a constant:

```math
2Z\,Z' - \left(X'\,Y + X\,Y'\right) = 0
```

*Substitute* $`Z = 2`$, $`X = 3`$, $`X' = 6`$, $`Y = -1`$ and $`Y' = -2`$:

```math
\begin{aligned}
2(2)\,Z' - \big(6(-1) + 3(-2)\big) &= 0 \\
4Z' - (-12) &= 0 \\
4Z' &= -12
\end{aligned}
```

Therefore

```math
\frac{dZ}{dt} = -3
```

### Exercise 22

*The equation.* The volume of a cylinder is

```math
V = \pi r^2 h
```

*Differentiate with respect to $`t`$.* Both $`r`$ and $`h`$ change, so the Product Rule is needed. Writing a prime for a derivative with respect to $`t`$,

```math
V' = \pi\left(2r\,r'\,h + r^2\,h'\right)
```

*Substitute.* The radius is shrinking, so $`r' = -2`$. The height is growing, so $`h' = 3`$. With $`r = 10`$ and $`h = 18`$:

```math
\begin{aligned}
V' &= \pi\big(2(10)(-2)(18) + (10)^2(3)\big) \\
&= \pi\,(-720 + 300) \\
&= -420\pi
\end{aligned}
```

So

```math
\frac{dV}{dt} = -420\pi \approx -1{,}319.47\ \text{cm}^3/\text{s}
```

The volume is decreasing: the shrinking radius outweighs the growing height.

### Exercise 23

*The equation.* The total surface area of a cylinder is the two circular ends plus the side:

```math
A = 2\pi r^2 + 2\pi r h
```

*Differentiate with respect to $`t`$.*

```math
A' = 4\pi r\,r' + 2\pi\left(r'\,h + r\,h'\right)
```

*Substitute* $`r = 12`$, $`h = 10`$, $`r' = -3`$ and $`h' = 6`$, one term at a time:

```math
\begin{aligned}
4\pi r\,r' &= 4\pi(12)(-3) = -144\pi \\
2\pi\,r'\,h &= 2\pi(-3)(10) = -60\pi \\
2\pi\,r\,h' &= 2\pi(12)(6) = 144\pi
\end{aligned}
```

Adding the three terms,

```math
\begin{aligned}
\frac{dA}{dt} &= -144\pi - 60\pi + 144\pi \\
&= -60\pi \approx -188.50\ \text{cm}^2/\text{s}
\end{aligned}
```

### Exercise 24

*The equation.* The volume of a cone is

```math
V = \frac{\pi}{3}\,r^2 h
```

*Differentiate with respect to $`t`$.*

```math
V' = \frac{\pi}{3}\left(2r\,r'\,h + r^2\,h'\right)
```

*Substitute* $`r = 18`$, $`h = 30`$, $`r' = 5`$ and $`h' = -3`$:

```math
\begin{aligned}
V' &= \frac{\pi}{3}\big(2(18)(5)(30) + (18)^2(-3)\big) \\
&= \frac{\pi}{3}\,(5400 - 972) \\
&= \frac{\pi}{3}\,(4428) \\
&= 1476\pi
\end{aligned}
```

So

```math
\frac{dV}{dt} = 1{,}476\pi \approx 4{,}636.99\ \text{cm}^3/\text{s}
```

### Exercise 25

*The equation.* Call the legs $`a`$ and $`b`$ and the hypotenuse $`c`$. By the Pythagorean Theorem,

```math
a^2 + b^2 = c^2
```

*Differentiate with respect to* $`t`$, and divide by $`2`$:

```math
\begin{gathered}
2a\,a' + 2b\,b' = 2c\,c' \\[4pt]
\Longrightarrow\quad a\,a' + b\,b' = c\,c'
\end{gathered}
```

*The hypotenuse at this moment.*

```math
c = \sqrt{15^2 + 20^2} = \sqrt{625} = 25
```

*Substitute.* Take the rates in the order given, so that the $`15`$ m leg is growing at $`5`$ m/s and the $`20`$ m leg is shrinking at $`4`$ m/s:

```math
\begin{aligned}
15(5) + 20(-4) &= 25\,c' \\
75 - 80 &= 25\,c' \\
c' &= -\frac{1}{5}
\end{aligned}
```

The hypotenuse is getting shorter at $`0.2`$ m/s.

### Exercise 26

*Relate the radius to the height.* The side of the pile makes a $`60^\circ`$ angle with the base, so in the right triangle formed by the height, the radius and the slanted side,

```math
\tan 60^\circ = \frac{h}{r} \qquad\Longrightarrow\qquad r = \frac{h}{\sqrt{3}}
```

*The volume in terms of $`h`$ alone.*

```math
V = \frac{\pi}{3}\,r^2 h = \frac{\pi}{3}\cdot\frac{h^2}{3}\cdot h = \frac{\pi h^3}{9}
```

*Differentiate with respect to $`t`$.*

```math
\frac{dV}{dt} = \frac{\pi h^2}{3}\cdot\frac{dh}{dt}
```

Sand arrives at $`\dfrac{dV}{dt} = 2`$, so

```math
\frac{dh}{dt} = \frac{2\cdot 3}{\pi h^2} = \frac{6}{\pi h^2}
```

*The height when $`V = 200`$.*

```math
\begin{gathered}
\frac{\pi h^3}{9} = 200 \\[4pt]
\Longrightarrow\quad h^3 = \frac{1800}{\pi} \\[4pt]
\Longrightarrow\quad h = \left(\frac{1800}{\pi}\right)^{1/3} \approx 8.306\ \text{m}
\end{gathered}
```

*The rate.*

```math
\frac{dh}{dt} = \frac{6}{\pi\,(8.306)^2} \approx 0.0277\ \text{m/s}
```

The pile is rising by a little under three centimeters each second.

### Exercise 27

*The equation.* The volume of a cube with edge $`s`$ is $`V = s^3`$. By the Chain Rule,

```math
\frac{dV}{dt} = 3s^2\,\frac{ds}{dt}
```

*The edge and its rate at $`t = 1`$.*

```math
s(1) = 1 + 1 + 2 = 4
```

```math
s'(t) = 1 + 4t \qquad\Longrightarrow\qquad s'(1) = 5
```

*Substitute.*

```math
\frac{dV}{dt} = 3(4)^2(5) = 240\ \text{m}^3/\text{s}
```

### Exercise 28

*Check the data.* The four given values satisfy the gas law:

```math
\begin{aligned}
PV &= (60)(8.206) = 492.36 \\
nRT &= (30)(0.08206)(200) = 492.36
\end{aligned}
```

*Differentiate both sides of $`PV = nRT`$ with respect to $`t`$.* Here $`R`$ is a constant, and each side is a product of two changing quantities:

```math
P'\,V + P\,V' = R\left(n'\,T + n\,T'\right)
```

*The left side.*

```math
\begin{aligned}
P'\,V + P\,V' &= (-3)(8.206) + (60)(2) \\
&= -24.618 + 120 \\
&= 95.382
\end{aligned}
```

*The right side*, with $`T'`$ still unknown:

```math
\begin{aligned}
R\left(n'\,T + n\,T'\right) &= 0.08206\,\big(4(200) + 30\,T'\big) \\
&= 65.648 + 2.4618\,T'
\end{aligned}
```

*Solve for $`T'`$.*

```math
\begin{aligned}
95.382 &= 65.648 + 2.4618\,T' \\
2.4618\,T' &= 29.734 \\
T' &\approx 12.08
\end{aligned}
```

So

```math
\frac{dT}{dt} \approx 12.08\ \text{K/s}
```

The temperature is rising. The product $`PV`$ grows at the rate $`95.382`$, and the gas that is being added accounts for only $`65.648`$ of that at the present temperature. The rest has to come from a rise in $`T`$.

### Exercise 29

*Set up.* Let $`x`$ be the distance from the lamppost to the person and $`s`$ the length of the shadow, both in feet. The tip of the shadow is then at distance

```math
D = x + s
```

from the lamppost.

*Similar triangles.* The lamppost with the ground out to the tip of the shadow forms a large right triangle, of height $`20`$ and base $`x + s`$. The person with the shadow forms a small one, of height $`6`$ and base $`s`$. The two triangles share the angle at the tip, so they are similar:

```math
\frac{s}{6} = \frac{x + s}{20}
```

*Solve for $`s`$.* Cross-multiply:

```math
\begin{aligned}
20s &= 6x + 6s \\
14s &= 6x \\
s &= \frac{3}{7}\,x
\end{aligned}
```

*The position of the tip.*

```math
D = x + \frac{3}{7}\,x = \frac{10}{7}\,x
```

*Differentiate with respect to $`t`$.* The person walks at $`\dfrac{dx}{dt} = 3`$ mph, so

```math
\frac{dD}{dt} = \frac{10}{7}\cdot\frac{dx}{dt} = \frac{10}{7}\cdot 3 = \frac{30}{7} \approx 4.29\ \text{mph}
```

The distance $`x`$ has dropped out of the answer. The tip of the shadow moves at $`\frac{30}{7}`$ mph wherever the person is, so the $`15`$ ft in the question is not needed.
