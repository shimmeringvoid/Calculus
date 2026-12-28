# Chapter 7 Solutions: Integration Techniques & Improper Integrals

## Section 7.1: Integration by Parts & Tabular Integration

### Exercise 1

Integration by parts says

```math
\int u\,dv = uv - \int v\,du
```

*Choose the parts.* Differentiating $`x`$ makes it simpler, so let

```math
\begin{aligned}
u &= x & dv &= e^{2x}\,dx \\
du &= dx & v &= \tfrac{1}{2}e^{2x}
\end{aligned}
```

*Apply the formula.*

```math
\int_0^1 x e^{2x}\,dx = \left[\frac{x}{2}\,e^{2x}\right]_0^1 - \frac{1}{2}\int_0^1 e^{2x}\,dx
```

*The first piece.*

```math
\left[\frac{x}{2}\,e^{2x}\right]_0^1 = \frac{e^2}{2} - 0 = \frac{e^2}{2}
```

*The second piece.*

```math
\frac{1}{2}\int_0^1 e^{2x}\,dx = \frac{1}{2}\left[\frac{e^{2x}}{2}\right]_0^1 = \frac{e^2 - 1}{4}
```

*Subtract.*

```math
\begin{aligned}
\int_0^1 x e^{2x}\,dx &= \frac{e^2}{2} - \frac{e^2 - 1}{4} \\
&= \frac{2e^2 - e^2 + 1}{4} \\
&= \frac{e^2 + 1}{4}
\end{aligned}
```

The value is about $`2.097`$.

### Exercise 2

The integrand is a polynomial times a function that is easy to integrate again and again, so tabular integration applies. Differentiate $`x^2`$ down to $`0`$ in one column, integrate $`\cos x`$ the same number of times in the other, and attach alternating signs.

| Sign | Derivatives of $`x^2`$ | Integrals of $`\cos x`$ |
| :-: | :-: | :-: |
| $`+`$ | $`x^2`$ | $`\sin x`$ |
| $`-`$ | $`2x`$ | $`-\cos x`$ |
| $`+`$ | $`2`$ | $`-\sin x`$ |

Each row contributes its sign times its two entries:

```math
\begin{aligned}
&+\,x^2\,(\sin x) \\
&-\,2x\,(-\cos x) \\
&+\,2\,(-\sin x)
\end{aligned}
```

Adding the three products,

```math
\int x^2\cos x\,dx = x^2\sin x + 2x\cos x - 2\sin x + C
```

### Exercise 3

Use tabular integration again. Differentiate $`x^3`$ down to $`0`$, and integrate $`e^x`$, which stays $`e^x`$ every time.

| Sign | Derivatives of $`x^3`$ | Integrals of $`e^x`$ |
| :-: | :-: | :-: |
| $`+`$ | $`x^3`$ | $`e^x`$ |
| $`-`$ | $`3x^2`$ | $`e^x`$ |
| $`+`$ | $`6x`$ | $`e^x`$ |
| $`-`$ | $`6`$ | $`e^x`$ |

Each row contributes its sign times its two entries:

```math
x^3 e^x - 3x^2 e^x + 6x\,e^x - 6\,e^x
```

Factor out $`e^x`$:

```math
\int x^3 e^x\,dx = \left(x^3 - 3x^2 + 6x - 6\right)e^x + C
```

### Exercise 4

Call the integral $`I`$:

```math
I = \int e^{5x}\sin(2x)\,dx
```

Neither factor gets simpler when differentiated, so the plan is to integrate by parts twice and watch for $`I`$ to come back.

*First integration by parts.*

```math
\begin{aligned}
u &= \sin(2x) & dv &= e^{5x}\,dx \\
du &= 2\cos(2x)\,dx & v &= \tfrac{1}{5}e^{5x}
\end{aligned}
```

```math
I = \frac{1}{5}\,e^{5x}\sin(2x) - \frac{2}{5}\int e^{5x}\cos(2x)\,dx
```

*Second integration by parts*, on the new integral:

```math
\begin{aligned}
u &= \cos(2x) & dv &= e^{5x}\,dx \\
du &= -2\sin(2x)\,dx & v &= \tfrac{1}{5}e^{5x}
\end{aligned}
```

```math
\int e^{5x}\cos(2x)\,dx = \frac{1}{5}\,e^{5x}\cos(2x) + \frac{2}{5}\,I
```

The original integral $`I`$ has reappeared on the right.

*Substitute the second result into the first.*

```math
\begin{aligned}
I &= \frac{1}{5}\,e^{5x}\sin(2x) - \frac{2}{5}\left[\frac{1}{5}\,e^{5x}\cos(2x) + \frac{2}{5}\,I\right] \\
&= \frac{1}{5}\,e^{5x}\sin(2x) - \frac{2}{25}\,e^{5x}\cos(2x) - \frac{4}{25}\,I
\end{aligned}
```

*Solve for $`I`$.* Move the last term to the left side:

```math
\frac{29}{25}\,I = \frac{1}{5}\,e^{5x}\sin(2x) - \frac{2}{25}\,e^{5x}\cos(2x)
```

Multiply both sides by $`\dfrac{25}{29}`$, and add the constant of integration:

```math
I = \frac{e^{5x}\big(5\sin(2x) - 2\cos(2x)\big)}{29} + C
```

### Exercise 5

A logarithm standing alone is integrated by parts, with $`dv = dx`$.

*Choose the parts.*

```math
\begin{aligned}
u &= \ln(2x + 1) & dv &= dx \\
du &= \frac{2}{2x + 1}\,dx & v &= x
\end{aligned}
```

*Apply the formula.*

```math
\int \ln(2x + 1)\,dx = x\ln(2x + 1) - \int \frac{2x}{2x + 1}\,dx
```

*Simplify the new integrand.* Write the numerator as $`(2x + 1) - 1`$:

```math
\frac{2x}{2x + 1} = \frac{(2x + 1) - 1}{2x + 1} = 1 - \frac{1}{2x + 1}
```

*Integrate it.*

```math
\int\left(1 - \frac{1}{2x + 1}\right)dx = x - \frac{1}{2}\ln(2x + 1)
```

*Put the pieces together.*

```math
\begin{aligned}
&\int \ln(2x + 1)\,dx \\
&\qquad= x\ln(2x + 1) - x + \frac{1}{2}\ln(2x + 1) + C \\
&\qquad= \left(x + \frac{1}{2}\right)\ln(2x + 1) - x + C
\end{aligned}
```

## Section 7.4: Partial Fractions

### Exercise 6

*Factor the denominator.*

```math
x^2 - 3x = x\,(x - 3)
```

*Set up the decomposition.*

```math
\frac{x - 6}{x\,(x - 3)} = \frac{A}{x} + \frac{B}{x - 3}
```

*Clear the denominators.* Multiply both sides by $`x\,(x - 3)`$:

```math
x - 6 = A\,(x - 3) + B\,x
```

*Find the constants.* This equation holds for every $`x`$, so choose values that make one term vanish.

```math
\begin{aligned}
x = 0: &\qquad -6 = -3A & &\Longrightarrow\quad A = 2 \\
x = 3: &\qquad -3 = 3B & &\Longrightarrow\quad B = -1
\end{aligned}
```

*Integrate term by term.*

```math
\begin{aligned}
&\int \frac{x - 6}{x^2 - 3x}\,dx \\
&\qquad= \int\left(\frac{2}{x} - \frac{1}{x - 3}\right)dx \\
&\qquad= 2\ln\vert x \vert - \ln\vert x - 3 \vert + C
\end{aligned}
```

### Exercise 7

*Factor the denominator.*

```math
x^2 - 5x + 6 = (x - 2)(x - 3)
```

*Set up the decomposition.*

```math
\frac{1}{(x - 2)(x - 3)} = \frac{A}{x - 3} + \frac{B}{x - 2}
```

*Clear the denominators.*

```math
1 = A\,(x - 2) + B\,(x - 3)
```

*Find the constants.*

```math
\begin{aligned}
x = 3: &\qquad 1 = A & &\Longrightarrow\quad A = 1 \\
x = 2: &\qquad 1 = -B & &\Longrightarrow\quad B = -1
\end{aligned}
```

*Integrate term by term.*

```math
\int \frac{dx}{x^2 - 5x + 6} = \ln\vert x - 3 \vert - \ln\vert x - 2 \vert + C
```

A difference of logarithms is the logarithm of a quotient, so the answer can also be written

```math
\ln\left\vert \frac{x - 3}{x - 2} \right\vert + C
```

### Exercise 8

*Factor the denominator.*

```math
x^3 - 9x = x\left(x^2 - 9\right) = x\,(x + 3)(x - 3)
```

*Set up the decomposition*, with one term for each factor:

```math
\frac{7x^2 + 12x - 45}{x\,(x + 3)(x - 3)} = \frac{A}{x} + \frac{B}{x + 3} + \frac{C}{x - 3}
```

*Clear the denominators.*

```math
\begin{aligned}
7x^2 + 12x - 45 ={}& A\,(x + 3)(x - 3) \\
&+ B\,x\,(x - 3) \\
&+ C\,x\,(x + 3)
\end{aligned}
```

*Find the constants.* Each of the values $`x = 0`$, $`x = -3`$ and $`x = 3`$ makes two of the three terms vanish.

At $`x = 0`$:

```math
-45 = A\,(3)(-3) = -9A \qquad\Longrightarrow\qquad A = 5
```

At $`x = -3`$:

```math
\begin{gathered}
63 - 36 - 45 = B\,(-3)(-6) \\[4pt]
\Longrightarrow\quad -18 = 18B \\[4pt]
\Longrightarrow\quad B = -1
\end{gathered}
```

At $`x = 3`$:

```math
\begin{gathered}
63 + 36 - 45 = C\,(3)(6) \\[4pt]
\Longrightarrow\quad 54 = 18C \\[4pt]
\Longrightarrow\quad C = 3
\end{gathered}
```

*Integrate term by term.*

```math
\begin{aligned}
&\int\left(\frac{5}{x} - \frac{1}{x + 3} + \frac{3}{x - 3}\right)dx \\
&\qquad= 5\ln\vert x \vert - \ln\vert x + 3 \vert + 3\ln\vert x - 3 \vert + C
\end{aligned}
```

### Exercise 9

*Decompose the integrand.* The denominator factors as $`x\,(x - 1)`$:

```math
\begin{gathered}
\frac{1}{x\,(x - 1)} = \frac{A}{x - 1} + \frac{B}{x} \\[4pt]
\Longrightarrow\quad 1 = A\,x + B\,(x - 1)
\end{gathered}
```

Setting $`x = 1`$ gives $`A = 1`$, and setting $`x = 0`$ gives $`B = -1`$:

```math
\frac{1}{x^2 - x} = \frac{1}{x - 1} - \frac{1}{x}
```

*Integrate.* On $`[2, 3]`$ both $`x`$ and $`x - 1`$ are positive, so no absolute values are needed:

```math
\int_2^3 \left(\frac{1}{x - 1} - \frac{1}{x}\right)dx = \Big[\ln(x - 1) - \ln x\Big]_2^3
```

*Evaluate at the two limits.*

```math
\begin{aligned}
\text{at } x = 3: &\qquad \ln 2 - \ln 3 \\
\text{at } x = 2: &\qquad \ln 1 - \ln 2 = -\ln 2
\end{aligned}
```

*Subtract.*

```math
(\ln 2 - \ln 3) - (-\ln 2) = 2\ln 2 - \ln 3 = \ln\frac{4}{3}
```

The value is about $`0.288`$.

## Section 7.5: Improper Integrals

### Exercise 10

The integral is improper because its upper limit is infinite. By definition,

```math
\int_1^\infty \frac{1}{x^e}\,dx = \lim_{b \to \infty} \int_1^b x^{-e}\,dx
```

*Integrate up to $`b`$.* The Power Rule gives

```math
\int_1^b x^{-e}\,dx = \left[\frac{x^{1-e}}{1 - e}\right]_1^b = \frac{b^{\,1-e} - 1}{1 - e}
```

*Let $`b \to \infty`$.* The exponent $`1 - e \approx -1.718`$ is negative, so $`b^{\,1-e} \to 0`$:

```math
\lim_{b \to \infty} \frac{b^{\,1-e} - 1}{1 - e} = \frac{0 - 1}{1 - e} = \frac{1}{e - 1}
```

The integral **converges**, and its value is $`\dfrac{1}{e - 1} \approx 0.582`$.

This is the $`p`$-integral $`\displaystyle\int_1^\infty \frac{dx}{x^p}`$ with $`p = e`$. It converges because $`p \gt 1`$.

### Exercise 11

Write $`p = \pi - e \approx 0.423`$. The integrand $`\dfrac{1}{x^p}`$ grows without bound as $`x \to 0^+`$, so the integral is improper at its lower limit:

```math
\int_0^1 \frac{1}{x^p}\,dx = \lim_{h \to 0^+} \int_h^1 x^{-p}\,dx
```

*Integrate from $`h`$ to $`1`$.*

```math
\int_h^1 x^{-p}\,dx = \left[\frac{x^{1-p}}{1 - p}\right]_h^1 = \frac{1 - h^{1-p}}{1 - p}
```

*Let $`h \to 0^+`$.* The exponent $`1 - p \approx 0.577`$ is positive, so $`h^{1-p} \to 0`$:

```math
\lim_{h \to 0^+} \frac{1 - h^{1-p}}{1 - p} = \frac{1}{1 - p}
```

The integral **converges**. Putting $`p = \pi - e`$ back,

```math
\int_0^1 \frac{1}{x^{\pi - e}}\,dx = \frac{1}{1 - \pi + e} \approx 1.734
```

On $`(0, 1]`$ the $`p`$-integral converges when $`p \lt 1`$, the opposite of the rule on $`[1, \infty)`$.

### Exercise 12

The integrand grows without bound as $`x \to 1^-`$, so the integral is improper at its upper limit:

```math
\int_0^1 \frac{dx}{\sqrt{1 - x}} = \lim_{b \to 1^-} \int_0^b (1 - x)^{-1/2}\,dx
```

*Find an antiderivative.* Because of the inner function $`1 - x`$, whose derivative is $`-1`$,

```math
\int (1 - x)^{-1/2}\,dx = -2\,(1 - x)^{1/2} + C
```

*Integrate from $`0`$ to $`b`$.*

```math
\Big[-2\sqrt{1 - x}\,\Big]_0^b = -2\sqrt{1 - b} + 2
```

*Let $`b \to 1^-`$.* The square root tends to $`0`$:

```math
\lim_{b \to 1^-}\left(2 - 2\sqrt{1 - b}\right) = 2
```

The integral **converges**, and its value is $`2`$.

### Exercise 13

The lower limit is infinite, so by definition

```math
\int_{-\infty}^0 \frac{dx}{x^2 + 1} = \lim_{a \to -\infty} \int_a^0 \frac{dx}{x^2 + 1}
```

*Integrate from $`a`$ to $`0`$.* An antiderivative is $`\tan^{-1} x`$:

```math
\int_a^0 \frac{dx}{x^2 + 1} = \tan^{-1}(0) - \tan^{-1}(a) = -\tan^{-1}(a)
```

*Let $`a \to -\infty`$.* The inverse tangent has the horizontal asymptote $`-\dfrac{\pi}{2}`$ on the left:

```math
\lim_{a \to -\infty}\left(-\tan^{-1}(a)\right) = -\left(-\frac{\pi}{2}\right) = \frac{\pi}{2}
```

The integral **converges**, and its value is $`\dfrac{\pi}{2}`$.

### Exercise 14

The logarithm tends to $`-\infty`$ as $`x \to 0^+`$, so the integral is improper at its lower limit:

```math
\int_0^e \ln x\,dx = \lim_{h \to 0^+} \int_h^e \ln x\,dx
```

*Find an antiderivative.* Integration by parts, with $`u = \ln x`$ and $`dv = dx`$, gives

```math
\int \ln x\,dx = x\ln x - x + C
```

*Integrate from $`h`$ to $`e`$.*

```math
\Big[x\ln x - x\Big]_h^e = (e\ln e - e) - (h\ln h - h)
```

Since $`\ln e = 1`$, the first bracket is $`e - e = 0`$. So

```math
\int_h^e \ln x\,dx = -h\ln h + h
```

*Let $`h \to 0^+`$.* The product $`h\ln h`$ has the form $`0\cdot(-\infty)`$. Rewrite it as a quotient and use L'Hôpital's Rule:

```math
\begin{aligned}
\lim_{h \to 0^+} h\ln h &= \lim_{h \to 0^+} \frac{\ln h}{1/h} \\
&= \lim_{h \to 0^+} \frac{1/h}{-1/h^2} \\
&= \lim_{h \to 0^+} (-h) \\
&= 0
\end{aligned}
```

Therefore

```math
\int_0^e \ln x\,dx = -0 + 0 = 0
```

The integral **converges**, and its value is $`0`$.

**Why zero?** Between $`0`$ and $`1`$ the logarithm is negative, and between $`1`$ and $`e`$ it is positive. The two regions have the same area:

```math
\int_0^1 \ln x\,dx = -1 \qquad\text{and}\qquad \int_1^e \ln x\,dx = 1
```
