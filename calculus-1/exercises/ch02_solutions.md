# Chapter 2 Solutions: Introduction to the Derivative

## Section 2.1: Average Rate of Change

### Exercise 1

The average rate of change of $`f`$ over $`[x, x + h]`$ is the change in $`f`$ divided by the change in $`x`$:

```math
\frac{f(x + h) - f(x)}{h}
```

Substitute $`f(x) = 3x + 7`$ and simplify the numerator:

```math
\begin{aligned}
&f(x + h) - f(x) \\
&\qquad= \big[3(x + h) + 7\big] - (3x + 7) \\
&\qquad= 3x + 3h + 7 - 3x - 7 \\
&\qquad= 3h
\end{aligned}
```

Dividing by $`h`$:

```math
\frac{f(x + h) - f(x)}{h} = \frac{3h}{h} = 3
```

The result does not depend on $`x`$ or on $`h`$, which is what one expects of a straight line: its slope is the same everywhere.

**Check with $`x = 2`$ and $`h = 0.1`$.**

```math
\begin{gathered}
f(2.1) = 3(2.1) + 7 = 13.3 \\[4pt]
f(2) = 3(2) + 7 = 13
\end{gathered}
```

```math
\frac{f(2.1) - f(2)}{0.1} = \frac{13.3 - 13}{0.1} = \frac{0.3}{0.1} = 3
```

### Exercise 2

Average velocity is the change in height divided by the time taken. Over the first $`2`$ seconds that is

```math
\frac{h(2) - h(0)}{2 - 0}
```

The two heights are

```math
h(0) = 2 + 20(0) - 4.9(0)^2 = 2
```

```math
\begin{aligned}
h(2) &= 2 + 20(2) - 4.9(2)^2 \\
&= 2 + 40 - 19.6 \\
&= 22.4
\end{aligned}
```

Therefore

```math
\frac{h(2) - h(0)}{2 - 0} = \frac{22.4 - 2}{2} = \frac{20.4}{2} = 10.2\ \text{m/s}
```

## Section 2.2: The Derivative via the Limit Definition

### Exercise 3

*Step 1: the difference $`f(x + h) - f(x)`$.*

```math
\begin{aligned}
&f(x + h) - f(x) \\
&\qquad= \big[10 - 7(x + h)\big] - (10 - 7x) \\
&\qquad= 10 - 7x - 7h - 10 + 7x \\
&\qquad= -7h
\end{aligned}
```

*Step 2: divide by $`h`$.*

```math
\frac{f(x + h) - f(x)}{h} = \frac{-7h}{h} = -7
```

*Step 3: let $`h \to 0`$.* Nothing in the quotient depends on $`h`$ any longer, so

```math
f'(x) = \lim_{h \to 0} (-7) = -7
```

### Exercise 4

*Step 1: expand $`F(x + h)`$.*

```math
\begin{aligned}
F(x + h) &= 8(x + h)^2 + 3(x + h) - 1 \\
&= 8\left(x^2 + 2xh + h^2\right) + 3x + 3h - 1 \\
&= 8x^2 + 16xh + 8h^2 + 3x + 3h - 1
\end{aligned}
```

*Step 2: subtract $`F(x) = 8x^2 + 3x - 1`$.* The terms without $`h`$ cancel:

```math
F(x + h) - F(x) = 16xh + 8h^2 + 3h
```

*Step 3: divide by $`h`$.* Every remaining term has a factor of $`h`$:

```math
\begin{aligned}
\frac{F(x + h) - F(x)}{h} &= \frac{h\,(16x + 8h + 3)}{h} \\
&= 16x + 8h + 3
\end{aligned}
```

*Step 4: let $`h \to 0`$.*

```math
F'(x) = \lim_{h \to 0}\, (16x + 8h + 3) = 16x + 3
```

### Exercise 5

The difference quotient is

```math
\frac{g(x + h) - g(x)}{h} = \frac{\sqrt{2(x + h) + 1} - \sqrt{2x + 1}}{h}
```

Setting $`h = 0`$ gives $`\frac{0}{0}`$, so the square roots have to be removed from the numerator first. To keep the lines short, write

```math
\begin{gathered}
A = \sqrt{2(x + h) + 1} \\[4pt]
B = \sqrt{2x + 1}
\end{gathered}
```

*Step 1: multiply top and bottom by the conjugate $`A + B`$.*

```math
\frac{A - B}{h}\cdot\frac{A + B}{A + B} = \frac{A^2 - B^2}{h\,(A + B)}
```

*Step 2: simplify the numerator.* Squaring removes the roots:

```math
\begin{aligned}
A^2 - B^2 &= \big[2(x + h) + 1\big] - (2x + 1) \\
&= 2x + 2h + 1 - 2x - 1 \\
&= 2h
\end{aligned}
```

*Step 3: cancel $`h`$.*

```math
\frac{g(x + h) - g(x)}{h} = \frac{2h}{h\,(A + B)} = \frac{2}{A + B}
```

*Step 4: let $`h \to 0`$.* As $`h \to 0`$, $`A`$ tends to $`B = \sqrt{2x + 1}`$, so

```math
g'(x) = \lim_{h \to 0} \frac{2}{A + B} = \frac{2}{2\sqrt{2x + 1}} = \frac{1}{\sqrt{2x + 1}}
```

## Section 2.3: Basic Derivative Rules

### Exercise 6

Differentiate one term at a time, using the Power Rule $`\frac{d}{dx}\,x^n = n x^{n-1}`$ and carrying each constant factor along.

```math
\begin{aligned}
\frac{d}{dx}\left(2x^{11}\right) &= 22x^{10} \\
\frac{d}{dx}\left(-3x^5\right) &= -15x^4 \\
\frac{d}{dx}\left(3x^2\right) &= 6x \\
\frac{d}{dx}\left(-2x\right) &= -2 \\
\frac{d}{dx}\left(10\right) &= 0
\end{aligned}
```

Adding the pieces,

```math
G'(x) = 22x^{10} - 15x^4 + 6x - 2
```

### Exercise 7

Term by term, with the Power Rule:

```math
\begin{aligned}
\frac{d}{dt}\left(t^5\right) &= 5t^4 \\
\frac{d}{dt}\left(-2t^2\right) &= -4t \\
\frac{d}{dt}\left(-7\right) &= 0
\end{aligned}
```

So

```math
r'(t) = 5t^4 - 4t
```

### Exercise 8

Here $`m`$ and $`b`$ are constants. The derivative of $`mx`$ is $`m`$, and the derivative of the constant $`b`$ is $`0`$:

```math
L'(x) = m + 0 = m
```

This is the expected answer: the derivative of a line is its slope.

### Exercise 9

*Step 1: write every term as a power of $`x`$.*

```math
f(x) = 4x^{-3} - 6x^{1/2} + 5x^{-1/2}
```

*Step 2: apply the Power Rule to each term.* The rule works for negative and fractional exponents too.

```math
\begin{aligned}
\frac{d}{dx}\left(4x^{-3}\right) &= 4\,(-3)\,x^{-4} = -12x^{-4} \\
\frac{d}{dx}\left(-6x^{1/2}\right) &= -6\left(\tfrac{1}{2}\right)x^{-1/2} = -3x^{-1/2} \\
\frac{d}{dx}\left(5x^{-1/2}\right) &= 5\left(-\tfrac{1}{2}\right)x^{-3/2} = -\tfrac{5}{2}\,x^{-3/2}
\end{aligned}
```

*Step 3: add the pieces and return to fractions and roots.*

```math
f'(x) = -\frac{12}{x^4} - \frac{3}{\sqrt{x}} - \frac{5}{2x^{3/2}}
```

## Section 2.4: Product Rule & Higher-Order Derivatives

### Exercise 10

Name the two factors and differentiate each one:

```math
\begin{aligned}
u &= x^2 + 1 & u' &= 2x \\
v &= x^3 - 2x & v' &= 3x^2 - 2
\end{aligned}
```

The Product Rule says $`p' = u'v + uv'`$:

```math
p'(x) = 2x\left(x^3 - 2x\right) + \left(x^2 + 1\right)\left(3x^2 - 2\right)
```

Multiply out each product:

```math
\begin{aligned}
2x\left(x^3 - 2x\right) &= 2x^4 - 4x^2 \\[6pt]
\left(x^2 + 1\right)\left(3x^2 - 2\right) &= 3x^4 - 2x^2 + 3x^2 - 2 \\
&= 3x^4 + x^2 - 2
\end{aligned}
```

Add the two results and collect like terms:

```math
p'(x) = 5x^4 - 3x^2 - 2
```

### Exercise 11

The Product Rule, evaluated at $`x = 2`$, reads

```math
(fg)'(2) = f'(2)\,g(2) + f(2)\,g'(2)
```

Substitute the four given numbers:

```math
(fg)'(2) = (-1)(3) + (4)(5) = -3 + 20 = 17
```

### Exercise 12

Each differentiation lowers the degree of a polynomial by one. Follow the leading term $`a\,x^{10}`$, where $`a \neq 0`$:

```math
\begin{aligned}
a\,x^{10} \;&\longrightarrow\; 10a\,x^{9} \\
&\longrightarrow\; 10\cdot 9\,a\,x^{8} \\
&\longrightarrow\; \cdots \\
&\longrightarrow\; 10!\,a
\end{aligned}
```

After $`k`$ derivatives the degree is $`10 - k`$. So the degree reaches $`0`$ after exactly **$`10`$ derivatives**, and what is left is the nonzero constant $`10!\,a`$. Every other term of the polynomial started with a lower power and has already disappeared by then.

The derivative of a constant is $`0`$, so the **$`11`$th derivative is $`0`$**, and so is every derivative after it.
