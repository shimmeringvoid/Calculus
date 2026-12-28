# Chapter 3 Solutions: Derivative Rules

## Section 3.1: The Chain Rule

### Exercise 1

The Chain Rule says to evaluate the outer derivative at the inner value, then multiply by the inner derivative:

```math
(f \circ g)'(2) = f'\big(g(2)\big)\cdot g'(2)
```

The inner value is $`g(2) = 1`$, so the outer derivative needed is $`f'(1) = 2`$:

```math
(f \circ g)'(2) = f'(1)\cdot g'(2) = 2 \cdot 3 = 6
```

### Exercise 2

By the Chain Rule,

```math
(h \circ k)'(0) = h'\big(k(0)\big)\cdot k'(0)
```

The inner value is $`k(0) = -9`$, so the outer derivative needed is $`h'(-9) = 11`$:

```math
(h \circ k)'(0) = h'(-9)\cdot k'(0) = 11 \cdot (-5) = -55
```

### Exercise 3

This time the Chain Rule is used backwards: the answer is known, and one of the factors is not.

```math
(f \circ g)'(-2) = f'\big(g(-2)\big)\cdot g'(-2)
```

Since $`g(-2) = -4`$, the outer derivative is $`f'(-4) = -3`$. Substituting the known values:

```math
12 = (-3)\cdot g'(-2)
```

Divide both sides by $`-3`$:

```math
g'(-2) = \frac{12}{-3} = -4
```

### Exercise 4

Separate the function into an outer and an inner part:

```math
y = u^8 \qquad\text{where}\qquad u = 3x^2 - 5x + 1
```

Differentiate each part:

```math
\frac{dy}{du} = 8u^7 \qquad\text{and}\qquad \frac{du}{dx} = 6x - 5
```

Multiply, and put $`u`$ back in terms of $`x`$:

```math
\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx} = 8\left(3x^2 - 5x + 1\right)^7 (6x - 5)
```

## Section 3.2: The Quotient Rule

### Exercise 5

The Quotient Rule for a top $`T`$ over a bottom $`B`$ is

```math
\left(\frac{T}{B}\right)' = \frac{B\,T' - T\,B'}{B^2}
```

Here the top is $`\text{fi}`$ and the bottom is $`\text{fo}`$, with

```math
(\text{fi})' = \text{fo} \qquad\text{and}\qquad (\text{fo})' = -\text{fi}
```

Substituting,

```math
\left(\frac{\text{fi}}{\text{fo}}\right)' = \frac{\text{fo}\cdot\text{fo} - \text{fi}\cdot(-\text{fi})}{\text{fo}^2} = \frac{\text{fo}^2 + \text{fi}^2}{\text{fo}^2}
```

**A familiar special case.** The functions $`\text{fi} = \sin x`$ and $`\text{fo} = \cos x`$ satisfy both conditions. For them the quotient is $`\tan x`$, and the formula gives

```math
\frac{\cos^2 x + \sin^2 x}{\cos^2 x} = \frac{1}{\cos^2 x} = \sec^2 x
```

which is the derivative of $`\tan x`$.

### Exercise 6

Apply the Quotient Rule with top $`f`$ and bottom $`g`$:

```math
\frac{d}{dx}\!\left(\frac{f}{g}\right) = \frac{g\,f' - f\,g'}{g^2}
```

Replace the derivatives by what is given, $`f' = 3g`$ and $`g' = -2f`$:

```math
\frac{d}{dx}\!\left(\frac{f}{g}\right) = \frac{g\,(3g) - f\,(-2f)}{g^2} = \frac{3g^2 + 2f^2}{g^2}
```

### Exercise 7

Apply the Quotient Rule with top $`M`$ and bottom $`W`$:

```math
\frac{d}{dx}\!\left(\frac{M}{W}\right) = \frac{W\,M' - M\,W'}{W^2}
```

Replace the derivatives by what is given, $`M' = W - M`$ and $`W' = M - W`$, and expand the numerator:

```math
\begin{aligned}
W\,M' - M\,W' &= W\,(W - M) - M\,(M - W) \\
&= W^2 - WM - M^2 + MW \\
&= W^2 - M^2
\end{aligned}
```

The two middle terms cancel. Therefore

```math
\frac{d}{dx}\!\left(\frac{M}{W}\right) = \frac{W^2 - M^2}{W^2}
```

### Exercise 8

The Quotient Rule, evaluated at $`x = 0`$:

```math
\left.\frac{d}{dx}\!\left(\frac{T}{B}\right)\right|_{x=0} = \frac{B(0)\,T'(0) - T(0)\,B'(0)}{B(0)^2}
```

Substitute the four given numbers:

```math
\frac{(-2)(5) - (3)(-1)}{(-2)^2} = \frac{-10 + 3}{4} = -\frac{7}{4}
```

### Exercise 9

By the Quotient Rule,

```math
Q'(1) = \frac{g(1)\,f'(1) - f(1)\,g'(1)}{g(1)^2}
```

Substitute the given values:

```math
Q'(1) = \frac{3\cdot\dfrac{1}{3} - (-2)\cdot\dfrac{1}{2}}{3^2} = \frac{1 + 1}{9} = \frac{2}{9}
```

### Exercise 10

By the Quotient Rule,

```math
R'(3) = \frac{g(3)\,f'(3) - f(3)\,g'(3)}{g(3)^2}
```

Substitute the given values:

```math
R'(3) = \frac{20\cdot\dfrac{1}{4} - 10\cdot\left(-\dfrac{1}{5}\right)}{20^2} = \frac{5 + 2}{400} = \frac{7}{400}
```

## Section 3.3: Derivatives of Trigonometric Functions

### Exercise 11

Write $`\cot x`$ as a quotient, with top $`\cos x`$ and bottom $`\sin x`$. Their derivatives are

```math
(\cos x)' = -\sin x \qquad\text{and}\qquad (\sin x)' = \cos x
```

Apply the Quotient Rule:

```math
\frac{d}{dx}\!\left(\frac{\cos x}{\sin x}\right) = \frac{\sin x\,(-\sin x) - \cos x\,(\cos x)}{\sin^2 x}
```

Factor $`-1`$ out of the numerator and use $`\sin^2 x + \cos^2 x = 1`$:

```math
\frac{-\left(\sin^2 x + \cos^2 x\right)}{\sin^2 x} = \frac{-1}{\sin^2 x}
```

Since $`\csc x = \dfrac{1}{\sin x}`$, this is

```math
\frac{d}{dx}\,(\cot x) = -\csc^2 x
```

### Exercise 12

Separate the function into an outer and an inner part:

```math
f = \csc u \qquad\text{where}\qquad u = x^2
```

Differentiate each part:

```math
\frac{df}{du} = -\csc u \cot u \qquad\text{and}\qquad \frac{du}{dx} = 2x
```

Multiply, and put $`u = x^2`$ back:

```math
\begin{aligned}
f'(x) &= -\csc\!\left(x^2\right)\cot\!\left(x^2\right)\cdot 2x \\
&= -2x\,\csc\!\left(x^2\right)\cot\!\left(x^2\right)
\end{aligned}
```

## Section 3.4: Implicit Differentiation

### Exercise 13

Treat $`y`$ as a function of $`x`$ and write $`y'`$ for $`\dfrac{dy}{dx}`$. Every time a term containing $`y`$ is differentiated, the Chain Rule contributes a factor of $`y'`$.

Differentiate both sides of $`2x - 3y = 7`$ with respect to $`x`$:

```math
2 - 3y' = 0
```

Solve for $`y'`$:

```math
y' = \frac{2}{3}
```

The slope is $`\frac{2}{3}`$ at every point, as it must be for a straight line. Solving the equation for $`y`$ gives $`y = \frac{2}{3}x - \frac{7}{3}`$, which shows the same slope.

### Exercise 14

Differentiate both sides of $`x^2 + y^2 = 25`$ with respect to $`x`$, writing $`y'`$ for $`\dfrac{dy}{dx}`$. The Chain Rule turns $`y^2`$ into $`2y\,y'`$:

```math
2x + 2y\,y' = 0
```

Solve for $`y'`$:

```math
y' = -\frac{x}{y}
```

At the point $`(-3, 4)`$:

```math
y' = -\frac{-3}{4} = \frac{3}{4}
```

### Exercise 15

Differentiate both sides of $`\dfrac{x^2}{25} + \dfrac{y^2}{16} = 2`$:

```math
\frac{2x}{25} + \frac{2y}{16}\,y' = 0
```

Substitute $`x = 5`$ and $`y = -4`$:

```math
\frac{10}{25} + \frac{-8}{16}\,y' = 0
```

which simplifies to

```math
\frac{2}{5} - \frac{1}{2}\,y' = 0
```

Solve for $`y'`$:

```math
\frac{1}{2}\,y' = \frac{2}{5} \qquad\Longrightarrow\qquad y' = \frac{4}{5}
```

### Exercise 16

Differentiate both sides of $`\dfrac{3x^2}{25} - \dfrac{y^2}{16} = 2`$:

```math
\frac{6x}{25} - \frac{2y}{16}\,y' = 0
```

Substitute $`x = -5`$ and $`y = 4`$:

```math
\frac{-30}{25} - \frac{8}{16}\,y' = 0
```

which simplifies to

```math
-\frac{6}{5} - \frac{1}{2}\,y' = 0
```

Solve for $`y'`$:

```math
\frac{1}{2}\,y' = -\frac{6}{5} \qquad\Longrightarrow\qquad y' = -\frac{12}{5}
```

### Exercise 17

Both terms on the left of $`x^3 y - 5xy = -4`$ are products, so each needs the Product Rule:

```math
\begin{aligned}
\frac{d}{dx}\left(x^3 y\right) &= 3x^2\,y + x^3\,y' \\
\frac{d}{dx}\left(5xy\right) &= 5y + 5x\,y'
\end{aligned}
```

The derivative of the right side, $`-4`$, is $`0`$. So

```math
3x^2\,y + x^3\,y' - 5y - 5x\,y' = 0
```

Substitute $`x = 1`$ and $`y = 1`$ before solving, which keeps the algebra short:

```math
\begin{aligned}
3 + y' - 5 - 5y' &= 0 \\
-2 - 4y' &= 0 \\
y' &= -\frac{1}{2}
\end{aligned}
```

### Exercise 18

Differentiate both sides of $`x^2 - y^4 = x^3 + y^5`$:

```math
2x - 4y^3\,y' = 3x^2 + 5y^4\,y'
```

Substitute $`x = -1`$ and $`y = 1`$:

```math
-2 - 4y' = 3 + 5y'
```

Collect the $`y'`$ terms on one side:

```math
\begin{aligned}
-2 - 3 &= 5y' + 4y' \\
-5 &= 9y' \\
y' &= -\frac{5}{9}
\end{aligned}
```

### Exercise 19

Differentiate both sides of $`\cos(x + y) - xy = 1 + \dfrac{\pi^2}{16}`$. The right side is a constant, so its derivative is $`0`$.

```math
\begin{aligned}
\frac{d}{dx}\,\cos(x + y) &= -\sin(x + y)\,(1 + y') \\
\frac{d}{dx}\,(xy) &= y + x\,y'
\end{aligned}
```

Together,

```math
-\sin(x + y)\,(1 + y') - (y + x\,y') = 0
```

At the point $`\left(\frac{\pi}{4}, -\frac{\pi}{4}\right)`$ the sum is $`x + y = 0`$, and $`\sin 0 = 0`$, so the whole first term vanishes. What is left is

```math
-\left(-\frac{\pi}{4} + \frac{\pi}{4}\,y'\right) = 0
```

Solve for $`y'`$:

```math
\frac{\pi}{4}\,y' = \frac{\pi}{4} \qquad\Longrightarrow\qquad y' = 1
```

### Exercise 20

Differentiate both sides of $`\cos(xy) = \sin(xy)`$. The inner function is $`xy`$, whose derivative is $`y + x\,y'`$ by the Product Rule.

```math
-\sin(xy)\,(y + x\,y') = \cos(xy)\,(y + x\,y')
```

Move everything to one side and factor out $`y + x\,y'`$:

```math
\big(\cos(xy) + \sin(xy)\big)\,(y + x\,y') = 0
```

At the point $`\left(\pi, \frac{1}{4}\right)`$ the product is $`xy = \frac{\pi}{4}`$, and the first factor is not zero:

```math
\cos\frac{\pi}{4} + \sin\frac{\pi}{4} = \frac{\sqrt{2}}{2} + \frac{\sqrt{2}}{2} = \sqrt{2}
```

So the second factor must be zero:

```math
y + x\,y' = 0 \qquad\Longrightarrow\qquad y' = -\frac{y}{x}
```

At $`\left(\pi, \frac{1}{4}\right)`$:

```math
y' = -\frac{1/4}{\pi} = -\frac{1}{4\pi}
```

### Exercise 21

Differentiate both sides of $`\dfrac{x}{y} = \sin\!\left(\dfrac{\pi x y}{2}\right)`$.

*Left side*, by the Quotient Rule:

```math
\frac{d}{dx}\!\left(\frac{x}{y}\right) = \frac{y - x\,y'}{y^2}
```

*Right side*, by the Chain Rule, with inner function $`\dfrac{\pi x y}{2}`$:

```math
\frac{d}{dx}\,\sin\!\left(\frac{\pi x y}{2}\right) = \cos\!\left(\frac{\pi x y}{2}\right)\cdot\frac{\pi}{2}\,(y + x\,y')
```

Setting the two equal,

```math
\frac{y - x\,y'}{y^2} = \cos\!\left(\frac{\pi x y}{2}\right)\cdot\frac{\pi}{2}\,(y + x\,y')
```

At the point $`(1, 1)`$ the cosine is $`\cos\frac{\pi}{2} = 0`$, so the entire right side is $`0`$. The left side becomes

```math
\frac{1 - y'}{1} = 0 \qquad\Longrightarrow\qquad y' = 1
```

### Exercise 22

Differentiate both sides of $`\sin\!\left(x^2\right) - \cos y = x + y - 1`$:

```math
2x\cos\!\left(x^2\right) + \sin(y)\,y' = 1 + y'
```

The second term on the left comes from $`\dfrac{d}{dx}(-\cos y) = \sin(y)\,y'`$.

Substitute $`x = 0`$ and $`y = 0`$. Both terms on the left vanish, because $`2x = 0`$ and $`\sin 0 = 0`$:

```math
0 + 0 = 1 + y'
```

Therefore

```math
y' = -1
```
