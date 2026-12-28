# Chapter 1 Solutions: Limits and Continuity

## Section 1.1: Functions, Inverses, Composition & Symmetry

### Exercise 1

Write $`y = F(x)`$ and solve for $`x`$ in terms of $`y`$.

```math
\begin{aligned}
y &= 3x - 5 \\
y + 5 &= 3x \\
x &= \frac{y + 5}{3}
\end{aligned}
```

This formula takes an output $`y`$ of $`F`$ back to the input $`x`$ it came from, which is exactly what the inverse function does. Writing the input of the inverse as $`x`$ again,

```math
F^{-1}(x) = \frac{x + 5}{3}
```

**Check.** Applying $`F`$ to this result should return $`x`$:

```math
F\big(F^{-1}(x)\big) = 3\cdot\frac{x + 5}{3} - 5 = (x + 5) - 5 = x
```

### Exercise 2

Work from the inside out. First find the inner value:

```math
M(1) = 2 - 1^2 = 1
```

Then apply $`M`$ to that result:

```math
M\big(M(1)\big) = M(1) = 1
```

### Exercise 3

The two facts to use are

```math
g(-x) = g(x) \qquad\text{and}\qquad f(-x) = -f(x)
```

In each part, replace $`x`$ by $`-x`$, simplify with these two facts, and compare the result with the original function.

**(a)** $`N(x) = f(x)g(x)`$

```math
\begin{aligned}
N(-x) &= f(-x)\,g(-x) \\
&= \big(-f(x)\big)\,g(x) \\
&= -N(x)
\end{aligned}
```

So $`N`$ is **odd**.

**(b)** $`M(x) = f(x)g(x) + 1`$

```math
M(-x) = f(-x)\,g(-x) + 1 = -f(x)g(x) + 1
```

Compare this with the two candidates:

```math
\begin{gathered}
M(x) = f(x)g(x) + 1 \\[4pt]
-M(x) = -f(x)g(x) - 1
\end{gathered}
```

It matches neither, so $`M`$ is **neither** even nor odd.

The one exception is when the product $`f(x)g(x)`$ is zero for every $`x`$. Then $`M(x) = 1`$ is a constant, and a constant function is even.

**(c)** $`y(x) = x\,f(x)g(x)`$

```math
\begin{aligned}
y(-x) &= (-x)\,f(-x)\,g(-x) \\
&= (-x)\big(-f(x)\big)\,g(x) \\
&= x\,f(x)g(x) \\
&= y(x)
\end{aligned}
```

The two minus signs cancel, so $`y`$ is **even**.

**(d)** $`H(x) = g\big(f(f(x))\big) - g(x) + \big(f(x)\big)^2`$

Take the three terms one at a time.

*First term.* The inner composition $`f(f(x))`$ is odd:

```math
f\big(f(-x)\big) = f\big(-f(x)\big) = -f\big(f(x)\big)
```

An even function ignores a change of sign in its input, so

```math
g\big(f(f(-x))\big) = g\big(-f(f(x))\big) = g\big(f(f(x))\big)
```

*Second term.* $`g(-x) = g(x)`$, because $`g`$ is even.

*Third term.* Squaring removes the sign:

```math
\big(f(-x)\big)^2 = \big(-f(x)\big)^2 = \big(f(x)\big)^2
```

All three terms are unchanged, so $`H(-x) = H(x)`$ and $`H`$ is **even**.

**(e)** $`V(x) = x\,g(x) - f(x)`$

```math
\begin{aligned}
V(-x) &= (-x)\,g(-x) - f(-x) \\
&= -x\,g(x) + f(x) \\
&= -\big(x\,g(x) - f(x)\big) \\
&= -V(x)
\end{aligned}
```

So $`V`$ is **odd**.

## Section 1.2: One-Sided Limits

### Exercise 4

*From the left.* For $`x \lt 2`$ the function is $`f(x) = 2x + 1`$, so

```math
\lim_{x \to 2^-} f(x) = \lim_{x \to 2^-} (2x + 1) = 2(2) + 1 = 5
```

*From the right.* For $`x \gt 2`$ the function is $`f(x) = 7 - x`$, so

```math
\lim_{x \to 2^+} f(x) = \lim_{x \to 2^+} (7 - x) = 7 - 2 = 5
```

*The two-sided limit.* The one-sided limits agree, so the limit exists:

```math
\lim_{x \to 2} f(x) = 5
```

### Exercise 5

As $`x`$ approaches $`-3`$ from the left, the number $`-x`$ approaches $`3`$ from the right. For example,

```math
\begin{aligned}
x &= -3.1,\ -3.01,\ -3.001 \qquad\text{gives}\qquad -x \\
&= 3.1,\ 3.01,\ 3.001
\end{aligned}
```

Because $`g`$ is even, $`g(x) = g(-x)`$. So the values of $`g`$ along the first approach are the same as its values along the second. Writing $`t = -x`$,

```math
\lim_{x \to -3^-} g(x) = \lim_{x \to -3^-} g(-x) = \lim_{t \to 3^+} g(t) = 5
```

Geometrically, the graph of an even function is its own mirror image in the $`y`$-axis, and the reflection carries the approach $`x \to 3^+`$ to the approach $`x \to -3^-`$.

### Exercise 6

The approach is the same as in Exercise 5: as $`x \to -3^-`$, the number $`t = -x`$ tends to $`3`$ from the right.

This time $`g`$ is odd, so $`g(x) = -g(-x)`$, and the reflected values change sign:

```math
\begin{aligned}
\lim_{x \to -3^-} g(x) &= \lim_{x \to -3^-} \big(-g(-x)\big) \\
&= -\lim_{t \to 3^+} g(t) \\
&= -5
\end{aligned}
```

## Section 1.3: Limits & the Squeeze Theorem

### Exercise 7

Substituting $`x = 2`$ gives $`\frac{0}{0}`$, which decides nothing. Factor the numerator first:

```math
\frac{x^2 - 4}{x - 2} = \frac{(x - 2)(x + 2)}{x - 2}
```

A limit as $`x \to 2`$ looks only at values of $`x`$ near $`2`$, never at $`x = 2`$ itself. So $`x - 2 \neq 0`$, and the common factor cancels:

```math
\lim_{x \to 2} \frac{x^2 - 4}{x - 2} = \lim_{x \to 2}\, (x + 2) = 4
```

### Exercise 8

The limit to aim for is

```math
\lim_{u \to 0} \frac{\sin u}{u} = 1
```

Here the sine is of $`5x`$, so the denominator should be $`5x`$ as well. Multiply and divide by $`5`$:

```math
\frac{\sin(5x)}{3x} = \frac{5}{3}\cdot\frac{\sin(5x)}{5x}
```

As $`x \to 0`$, the quantity $`u = 5x`$ tends to $`0`$ too, so the second factor tends to $`1`$:

```math
\lim_{x \to 0} \frac{\sin(5x)}{3x} = \frac{5}{3}\cdot 1 = \frac{5}{3}
```

### Exercise 9

Divide the numerator and the denominator by $`x^2`$, the highest power of $`x`$ in the denominator:

```math
\frac{3x^2 - x + 1}{2x^2 + 5} = \frac{3 - \dfrac{1}{x} + \dfrac{1}{x^2}}{2 + \dfrac{5}{x^2}}
```

As $`x \to \infty`$, each of $`\frac{1}{x}`$, $`\frac{1}{x^2}`$ and $`\frac{5}{x^2}`$ tends to $`0`$. Therefore

```math
\lim_{x \to \infty} \frac{3x^2 - x + 1}{2x^2 + 5} = \frac{3 - 0 + 0}{2 + 0} = \frac{3}{2}
```

### Exercise 10

The cosine of any number lies between $`-1`$ and $`1`$. For $`x \neq 0`$,

```math
-1 \le \cos\!\left(\frac{1}{x}\right) \le 1
```

Multiply all three parts by $`x^4`$. It is positive when $`x \neq 0`$, so the inequalities keep their direction:

```math
-x^4 \le x^4\cos\!\left(\frac{1}{x}\right) \le x^4
```

Both of the outer functions tend to $`0`$:

```math
\lim_{x \to 0}\left(-x^4\right) = 0 \qquad\text{and}\qquad \lim_{x \to 0} x^4 = 0
```

The function in the middle is trapped between them, so by the Squeeze Theorem

```math
\lim_{x \to 0} x^4\cos\!\left(\frac{1}{x}\right) = 0
```

## Section 1.4: Continuity & the Intermediate Value Theorem

### Exercise 11

For $`f`$ to be continuous at $`x = 1`$, the limit from the left, the limit from the right and the value $`f(1)`$ must all be equal.

*From the left*, where $`f(x) = ax^2 + 3`$:

```math
\lim_{x \to 1^-} f(x) = a(1)^2 + 3 = a + 3
```

*From the right*, where $`f(x) = 2x + 5`$:

```math
\lim_{x \to 1^+} f(x) = 2(1) + 5 = 7
```

The value $`f(1)`$ comes from the second formula too, so $`f(1) = 7`$.

Setting the left-hand limit equal to $`7`$:

```math
\begin{aligned}
a + 3 &= 7 \\
a &= 4
\end{aligned}
```

### Exercise 12

Factor the numerator and the denominator:

```math
h(x) = \frac{x^2 - 9}{x^2 - 4x + 3} = \frac{(x - 3)(x + 3)}{(x - 3)(x - 1)}
```

The denominator is zero at $`x = 3`$ and at $`x = 1`$, so $`h`$ is undefined, and therefore discontinuous, at those two points.

*At $`x = 3`$.* The factor $`x - 3`$ appears on top and bottom and cancels for $`x \neq 3`$, so the limit exists:

```math
\lim_{x \to 3} h(x) = \lim_{x \to 3} \frac{x + 3}{x - 1} = \frac{6}{2} = 3
```

The graph has a hole at the point $`(3, 3)`$. This is a **removable discontinuity**: defining $`h(3) = 3`$ would repair it.

*At $`x = 1`$.* Nothing cancels. The denominator tends to $`0`$ while the numerator does not:

```math
\lim_{x \to 1}\, (x - 3)(x + 3) = (-2)(4) = -8
```

So $`\vert h(x) \vert`$ grows without bound as $`x \to 1`$. The line $`x = 1`$ is a vertical asymptote, and this is an **infinite discontinuity**.

### Exercise 13

Move everything to one side, so that a solution of the equation becomes a zero of a function. Let

```math
p(x) = \cos x - x
```

A number $`c`$ satisfies $`\cos c = c`$ exactly when $`p(c) = 0`$.

*Continuity.* $`p`$ is a difference of two continuous functions, so it is continuous on $`[0, \pi/2]`$.

*Sign at the endpoints.*

```math
p(0) = \cos 0 - 0 = 1 \gt 0
```

```math
p\!\left(\frac{\pi}{2}\right) = \cos\frac{\pi}{2} - \frac{\pi}{2} = -\frac{\pi}{2} \lt 0
```

*Conclusion.* The value $`0`$ lies between $`p(\pi/2)`$ and $`p(0)`$. By the Intermediate Value Theorem there is a number $`c`$ in $`(0, \pi/2)`$ with $`p(c) = 0`$, that is, with

```math
\cos c = c
```
