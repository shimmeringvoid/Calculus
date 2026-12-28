# Chapter 10 Solutions: Sequences, Series & Taylor Expansions

## Section 10.1: Sequences

### Exercise 1

**(a)** Look at how each term comes from the one before it:

```math
1 \;\longrightarrow\; -\frac{1}{3} \;\longrightarrow\; \frac{1}{9} \;\longrightarrow\; -\frac{1}{27}
```

Each step multiplies by $`-\dfrac{1}{3}`$. Starting from $`a_0 = 1`$, after $`n`$ steps the term is

```math
a_n = \left(-\frac{1}{3}\right)^n
```

**Check.** $`a_0 = 1`$, $`a_1 = -\dfrac{1}{3}`$, $`a_2 = \dfrac{1}{9}`$, $`a_3 = -\dfrac{1}{27}`$.

**(b)** Look at the numerators and the denominators separately:

```math
\begin{aligned}
\text{numerators:} &\quad 1,\ 2,\ 3,\ 4,\ \ldots \\
\text{denominators:} &\quad 2,\ 3,\ 4,\ 5,\ \ldots
\end{aligned}
```

With $`n`$ starting at $`0`$, the numerator is $`n + 1`$ and the denominator is $`n + 2`$:

```math
a_n = \frac{n + 1}{n + 2}
```

**Check.** $`a_0 = \dfrac{1}{2}`$, $`a_1 = \dfrac{2}{3}`$, $`a_2 = \dfrac{3}{4}`$, $`a_3 = \dfrac{4}{5}`$.

### Exercise 2

**(a)** Divide the numerator and the denominator by $`n`$, the highest power of $`n`$ in the denominator:

```math
\frac{6n + 5}{3n - 3} = \frac{6 + \dfrac{5}{n}}{3 - \dfrac{3}{n}}
```

As $`n \to \infty`$, both $`\dfrac{5}{n}`$ and $`\dfrac{3}{n}`$ tend to $`0`$:

```math
\lim_{n \to \infty} \frac{6n + 5}{3n - 3} = \frac{6 + 0}{3 - 0} = 2
```

**(b)** Divide the numerator and the denominator by $`n^2`$:

```math
\frac{5n^2 + 9n + 1}{n^2 + 3n - 2} = \frac{5 + \dfrac{9}{n} + \dfrac{1}{n^2}}{1 + \dfrac{3}{n} - \dfrac{2}{n^2}}
```

Every term with $`n`$ in its denominator tends to $`0`$:

```math
\lim_{n \to \infty} \frac{5n^2 + 9n + 1}{n^2 + 3n - 2} = \frac{5 + 0 + 0}{1 + 0 - 0} = 5
```

### Exercise 3

The limit laws allow the limit to be taken piece by piece. That is legitimate here because the denominator has a nonzero limit:

```math
\lim_{n \to \infty}\,(2a_n + b_n) = 2(5) + 2 = 12
```

The numerator tends to

```math
\lim_{n \to \infty}\left(a_n^2 - 3b_n^2\right) = 5^2 - 3\left(2^2\right) = 25 - 12 = 13
```

Therefore

```math
\lim_{n \to \infty} \frac{a_n^2 - 3b_n^2}{2a_n + b_n} = \frac{13}{12}
```

## Section 10.2: Infinite & Geometric Series

### Exercise 4

A geometric series with first term $`a`$ and ratio $`r`$ converges when $`\vert r \vert \lt 1`$, and then

```math
\sum_{n=0}^{\infty} a\,r^n = \frac{a}{1 - r}
```

**(a)** Write the series as $`\displaystyle\sum_{n=0}^{\infty} 100\left(\frac{1}{3}\right)^n`$. Here $`a = 100`$ and $`r = \dfrac{1}{3}`$:

```math
\sum_{n=0}^{\infty} \frac{100}{3^n} = \frac{100}{1 - \frac{1}{3}} = \frac{100}{2/3} = 150
```

**(b)** Write the series as $`\displaystyle\sum_{n=0}^{\infty} \left(-\frac{9}{10}\right)^n`$. Here $`a = 1`$ and $`r = -\dfrac{9}{10}`$, and $`\vert r \vert \lt 1`$:

```math
\sum_{n=0}^{\infty} (-1)^n\,\frac{9^n}{10^n} = \frac{1}{1 - \left(-\frac{9}{10}\right)} = \frac{1}{19/10} = \frac{10}{19}
```

### Exercise 5

*Write the decimal as a series.* Each block of two digits is worth one hundredth of the block before it:

```math
0.\overline{17} = \frac{17}{100} + \frac{17}{100^2} + \frac{17}{100^3} + \cdots
```

This is a geometric series with first term $`a = \dfrac{17}{100}`$ and ratio $`r = \dfrac{1}{100}`$.

*Sum it.*

```math
\begin{aligned}
0.\overline{17} &= \frac{\frac{17}{100}}{1 - \frac{1}{100}} \\[4pt]
&= \frac{17}{100}\cdot\frac{100}{99} \\[4pt]
&= \frac{17}{99}
\end{aligned}
```

The fraction is already reduced, because $`17`$ is prime and does not divide $`99`$.

### Exercise 6

*Write the distances as a series.* Each bounce covers $`\dfrac{5}{7}`$ of the distance before it:

```math
D = \frac{5}{7} + \left(\frac{5}{7}\right)^2 + \left(\frac{5}{7}\right)^3 + \cdots
```

This is a geometric series with first term $`a = \dfrac{5}{7}`$ and ratio $`r = \dfrac{5}{7}`$.

*Sum it.*

```math
D = \frac{\frac{5}{7}}{1 - \frac{5}{7}} = \frac{5/7}{2/7} = \frac{5}{2}
```

The ball travels $`2.5`$ meters in all.

### Exercise 7

Convergent series can be added term by term, and constant factors come outside the sum:

```math
\sum_{k=0}^{\infty} (2a_k + 3b_k) = 2\sum_{k=0}^{\infty} a_k + 3\sum_{k=0}^{\infty} b_k
```

Substitute the two known sums:

```math
2(17) + 3(-5) = 34 - 15 = 19
```

## Section 10.3: Convergence Tests

### Exercise 8

*Find a simpler series to compare with.* The exponential $`e^n`$ dominates the denominator. Dropping the other two terms makes the denominator smaller and the fraction larger:

```math
0 \lt \frac{3}{e^n + n^6 + 2n} \le \frac{3}{e^n}
```

*The comparison series converges.* It is geometric, with ratio $`\dfrac{1}{e} \lt 1`$:

```math
\sum_{n=0}^{\infty} \frac{3}{e^n} = \frac{3}{1 - \frac{1}{e}} = \frac{3e}{e - 1}
```

*Conclusion.* By the Comparison Test, the given series **converges**. Its terms are all positive, so the convergence is absolute.

### Exercise 9

*Decide what to expect.* For large $`n`$ the highest powers dominate, and the terms behave like

```math
\frac{n^3}{n^4} = \frac{1}{n}
```

That suggests comparing with the harmonic series, which diverges.

*Make the comparison precise.* For $`n \ge 1`$, bound the numerator from below and the denominator from above:

```math
\begin{aligned}
n^3 + \pi n + 1 &\ge n^3 \\[4pt]
n^4 + 3n^2 + 8 &\le n^4 + 3n^4 + 8n^4 = 12n^4
\end{aligned}
```

A smaller numerator over a larger denominator gives a smaller fraction, so

```math
\frac{n^3 + \pi n + 1}{n^4 + 3n^2 + 8} \ge \frac{n^3}{12n^4} = \frac{1}{12n}
```

*Conclusion.* The series $`\displaystyle\sum \frac{1}{12n}`$ is a constant multiple of the harmonic series, so it diverges. The given series has larger terms, so by the Comparison Test it **diverges** too.

### Exercise 10

*Test for convergence.* The series alternates in sign, and the sizes of its terms are

```math
b_n = \frac{1}{n + 2}
```

These decrease, and they tend to $`0`$. By the Alternating Series Test, the series converges.

*Test for absolute convergence.* Remove the signs:

```math
\sum_{n=1}^{\infty} \frac{1}{n + 2} = \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \cdots
```

This is the harmonic series with its first two terms missing. Removing finitely many terms does not change whether a series converges, so this series diverges.

*Conclusion.* The series converges, but not absolutely. It **converges conditionally**.

## Section 10.4: Power Series

### Exercise 11

**(a)** The series is geometric:

```math
\sum_{n=0}^{\infty} \frac{(x - 4)^n}{8^n} = \sum_{n=0}^{\infty} \left(\frac{x - 4}{8}\right)^n
```

A geometric series converges exactly when its ratio is less than $`1`$ in absolute value:

```math
\left\vert \frac{x - 4}{8} \right\vert \lt 1 \qquad\Longrightarrow\qquad \vert x - 4 \vert \lt 8
```

So the radius of convergence is $`R = 8`$. The inequality says $`-8 \lt x - 4 \lt 8`$, that is,

```math
-4 \lt x \lt 12
```

At each endpoint the ratio is $`\pm 1`$ and the series diverges. The interval of convergence is $`(-4, 12)`$.

**(b)** This series is geometric too, with ratio $`\dfrac{x + e}{\pi}`$:

```math
\left\vert \frac{x + e}{\pi} \right\vert \lt 1 \qquad\Longrightarrow\qquad \vert x + e \vert \lt \pi
```

So $`R = \pi`$. The inequality says $`-\pi \lt x + e \lt \pi`$, that is,

```math
-\pi - e \lt x \lt \pi - e
```

Again the series diverges at both endpoints. The interval of convergence is $`(-\pi - e,\ \pi - e)`$.

**(c)** This series is not geometric, so use the Ratio Test. With $`a_n = \dfrac{x^{2n}}{n!}`$,

```math
\left\vert \frac{a_{n+1}}{a_n} \right\vert = \frac{x^{2n+2}}{(n + 1)!}\cdot\frac{n!}{x^{2n}} = \frac{x^2}{n + 1}
```

For any fixed $`x`$ this tends to $`0`$ as $`n \to \infty`$:

```math
\lim_{n \to \infty} \frac{x^2}{n + 1} = 0 \lt 1
```

The series converges for every $`x`$. So $`R = \infty`$, and the interval of convergence is $`(-\infty, \infty)`$.

## Section 10.5: Taylor Polynomials & Series

### Exercise 12

The best-fit quadratic at $`x = 0`$ is

```math
T_2(x) = f(0) + f'(0)\,x + \frac{f''(0)}{2}\,x^2
```

*For $`g(x) = \cosh x`$.*

```math
\begin{aligned}
g(x) &= \cosh x & g(0) &= 1 \\
g'(x) &= \sinh x & g'(0) &= 0 \\
g''(x) &= \cosh x & g''(0) &= 1
\end{aligned}
```

```math
T_2(x) = 1 + 0\cdot x + \frac{1}{2}\,x^2 = 1 + \frac{x^2}{2}
```

*For $`h(x) = \sqrt{1 + x^2}`$.* The first derivative comes from the Chain Rule, and the second from the Quotient Rule:

```math
\begin{aligned}
h(x) &= \sqrt{1 + x^2} & h(0) &= 1 \\
h'(x) &= \frac{x}{\sqrt{1 + x^2}} & h'(0) &= 0 \\
h''(x) &= \frac{1}{\left(1 + x^2\right)^{3/2}} & h''(0) &= 1
\end{aligned}
```

```math
T_2(x) = 1 + \frac{x^2}{2}
```

*What to notice.* The two quadratics are identical. The catenary $`y = \cosh x`$ and the hyperbola $`y = \sqrt{1 + x^2}`$ are different curves, but they share the same best-fit parabola at the point $`(0, 1)`$. Near that point the two curves are almost indistinguishable.

### Exercise 13

The best-fit quadratic centered at $`x = 1`$ is

```math
T_2(x) = F(1) + F'(1)\,(x - 1) + \frac{F''(1)}{2}\,(x - 1)^2
```

*The value.*

```math
F(1) = \frac{1}{1 - 2 + 2} = 1
```

*The first derivative.* Write $`F(x) = \left(x^2 - 2x + 2\right)^{-1}`$ and use the Chain Rule:

```math
F'(x) = -\frac{2x - 2}{\left(x^2 - 2x + 2\right)^2}
```

At $`x = 1`$ the numerator is zero, so $`F'(1) = 0`$.

*The second derivative.* Apply the Product Rule to $`F'(x) = -(2x - 2)\left(x^2 - 2x + 2\right)^{-2}`$:

```math
F''(x) = -\frac{2}{\left(x^2 - 2x + 2\right)^2} + \frac{2\,(2x - 2)^2}{\left(x^2 - 2x + 2\right)^3}
```

At $`x = 1`$ the second term vanishes and the first is $`-2`$, so $`F''(1) = -2`$.

*The polynomial.*

```math
\begin{aligned}
T_2(x) &= 1 + 0\cdot(x - 1) + \frac{-2}{2}\,(x - 1)^2 \\
&= 1 - (x - 1)^2
\end{aligned}
```

**Check.** Completing the square gives $`F(x) = \dfrac{1}{1 + (x - 1)^2}`$. With $`u = (x - 1)^2`$ this is $`\dfrac{1}{1 + u}`$, which begins $`1 - u`$, the same answer.

### Exercise 14

The best-fit cubic at $`x = 0`$ is

```math
T_3(x) = T(0) + T'(0)\,x + \frac{T''(0)}{2!}\,x^2 + \frac{T'''(0)}{3!}\,x^3
```

*The derivatives.* Each one uses $`\dfrac{d}{dx}\tan x = \sec^2 x`$ and $`\dfrac{d}{dx}\sec x = \sec x\tan x`$:

```math
\begin{aligned}
T(x) &= \tan x \\
T'(x) &= \sec^2 x \\
T''(x) &= 2\sec^2 x\,\tan x \\
T'''(x) &= 4\sec^2 x\,\tan^2 x + 2\sec^4 x
\end{aligned}
```

*Their values at* $`x = 0`$, where $`\tan 0 = 0`$ and $`\sec 0 = 1`$:

```math
\begin{aligned}
T(0) &= 0, \qquad T'(0) \\
&= 1, \qquad T''(0) \\
&= 0, \qquad T'''(0) \\
&= 2
\end{aligned}
```

*The polynomial.*

```math
T_3(x) = 0 + 1\cdot x + \frac{0}{2}\,x^2 + \frac{2}{6}\,x^3 = x + \frac{x^3}{3}
```

Only odd powers appear, as they must: the tangent is an odd function.
