# Chapter 6 Solutions: Logs, Exponentials & Hyperbolic Functions

## Section 6.1: Logarithms & Inverse Derivative Formula

### Exercise 1

Each part uses the meaning of a logarithm: $`\log_b(N)`$ is the power to which $`b`$ must be raised to give $`N`$.

**(a)** Since $`2^5 = 32`$,

```math
\log_2(32) = 5
```

**(b)** The question is which power of $`32`$ gives $`2`$. Since $`32 = 2^5`$, the fifth root of $`32`$ is $`2`$:

```math
32^{1/5} = 2 \qquad\Longrightarrow\qquad \log_{32}(2) = \frac{1}{5}
```

**(c)** Move the factor $`2`$ into the exponent of the inner power, then use $`3^{\log_3(5)} = 5`$:

```math
3^{2\log_3(5)} = \left(3^{\log_3(5)}\right)^2 = 5^2 = 25
```

**(d)** A difference of logarithms is the logarithm of a quotient:

```math
\log_2(56) - \log_2(7) = \log_2\!\left(\frac{56}{7}\right) = \log_2(8) = 3
```

### Exercise 2

The derivative of an inverse function is

```math
\left(f^{-1}\right)'(y) = \frac{1}{f'\!\left(f^{-1}(y)\right)}
```

At $`y = 7`$, the inner value is $`f^{-1}(7) = 3`$, so the derivative needed is $`f'(3) = e^{-1}`$:

```math
\left(f^{-1}\right)'(7) = \frac{1}{f'(3)} = \frac{1}{e^{-1}} = e
```

## Section 6.2: Exponentials

### Exercise 3

**(a)** $`y = xe^x - e^x`$

The first term is a product, so it needs the Product Rule:

```math
\frac{d}{dx}\left(xe^x\right) = 1\cdot e^x + x\cdot e^x = e^x + xe^x
```

The second term is its own derivative. Subtracting,

```math
y' = e^x + xe^x - e^x = xe^x
```

**(b)** $`P(x) = 3^{(3^x)}`$

*Rewrite with base $`e`$.* Since $`3 = e^{\ln 3}`$,

```math
P(x) = e^{(\ln 3)\,3^x}
```

*Differentiate the exponent.* The derivative of $`3^x`$ is $`(\ln 3)\,3^x`$, so

```math
\frac{d}{dx}\Big[(\ln 3)\,3^x\Big] = (\ln 3)^2\,3^x
```

*Apply the Chain Rule.* The derivative of $`e^u`$ is $`e^u`$ times the derivative of $`u`$:

```math
P'(x) = e^{(\ln 3)\,3^x}\cdot(\ln 3)^2\,3^x = (\ln 3)^2\;3^x\;3^{(3^x)}
```

*Evaluate at $`x = 1`$.* There $`3^x = 3`$ and $`3^{(3^x)} = 3^3 = 27`$:

```math
P'(1) = (\ln 3)^2\cdot 3\cdot 27 = 81\,(\ln 3)^2 \approx 97.76
```

### Exercise 4

**(a)** An antiderivative of $`e^{2x}`$ is $`\dfrac{e^{2x}}{2}`$, because differentiating it brings down a factor of $`2`$ that cancels the denominator.

```math
\int_0^1 e^{2x}\,dx = \left[\frac{e^{2x}}{2}\right]_0^1 = \frac{e^2}{2} - \frac{e^0}{2} = \frac{e^2 - 1}{2}
```

The value is about $`3.195`$.

**(b)** *Choose the substitution.* The factor $`e^x`$ is, up to sign, the derivative of $`1 - e^x`$. Let

```math
\begin{gathered}
u = 1 - e^x \\[4pt]
du = -e^x\,dx \quad\Longrightarrow\quad e^x\,dx = -du
\end{gathered}
```

*Change the limits.*

```math
\begin{gathered}
x = 0 \;\Longrightarrow\; u = 1 - e^0 = 0 \\[4pt]
x = 1 \;\Longrightarrow\; u = 1 - e
\end{gathered}
```

*Rewrite the integral in terms of $`u`$.*

```math
\int_0^1 \left(1 - e^x\right)^{10} e^x\,dx = -\int_0^{1-e} u^{10}\,du
```

*Integrate.*

```math
-\left[\frac{u^{11}}{11}\right]_0^{1-e} = -\frac{(1 - e)^{11}}{11}
```

*Tidy the sign.* An odd power keeps the sign of its base, so $`(1 - e)^{11} = -(e - 1)^{11}`$. Therefore

```math
\int_0^1 \left(1 - e^x\right)^{10} e^x\,dx = \frac{(e - 1)^{11}}{11} \approx 35.05
```

The answer is positive, as it must be: the integrand is a tenth power times $`e^x`$, which is never negative.

## Section 6.3: Exponential Growth & Decay

### Exercise 5

*The model.* A population that grows exponentially follows

```math
P(t) = P_0\,e^{rt}
```

*Find the rate $`r`$.* The culture doubles in $`2`$ hours:

```math
\begin{aligned}
P_0\,e^{2r} &= 2P_0 \\
e^{2r} &= 2 \\
2r &= \ln 2 \\
r &= \frac{\ln 2}{2}
\end{aligned}
```

*Find the time to reach ten times the starting population.*

```math
\begin{aligned}
P_0\,e^{rt} &= 10P_0 \\
e^{rt} &= 10 \\
rt &= \ln 10 \\
t &= \frac{\ln 10}{r}
\end{aligned}
```

*Substitute the rate.*

```math
t = \frac{2\ln 10}{\ln 2} \approx 6.64\ \text{hours}
```

That is about $`6`$ hours and $`39`$ minutes.

### Exercise 6

*The model.* After each half-life, half of the carbon-14 remains. After $`t`$ years the remaining fraction is

```math
\left(\frac{1}{2}\right)^{t/5730}
```

*Set the fraction equal to $`\frac{1}{5}`$.*

```math
\left(\frac{1}{2}\right)^{t/5730} = \frac{1}{5}
```

*Take the natural logarithm of both sides.*

```math
\frac{t}{5730}\,\ln\frac{1}{2} = \ln\frac{1}{5}
```

*Solve for $`t`$.* Since $`\ln\frac{1}{2} = -\ln 2`$ and $`\ln\frac{1}{5} = -\ln 5`$, the minus signs cancel:

```math
t = 5730\cdot\frac{\ln 5}{\ln 2} \approx 13{,}305\ \text{years}
```

As a check, $`\frac{1}{5}`$ lies between $`\frac{1}{4}`$ and $`\frac{1}{8}`$, so the age should be between two and three half-lives, that is, between $`11{,}460`$ and $`17{,}190`$ years.

### Exercise 7

*The model.* With $`t`$ in years and the population in millions,

```math
P(t) = 5\,e^{rt}
```

*Find the rate $`r`$.* The population doubled in $`20`$ years:

```math
\begin{aligned}
5\,e^{20r} &= 10 \\
e^{20r} &= 2 \\
r &= \frac{\ln 2}{20}
\end{aligned}
```

*Find when the population was $`8`$ million.*

```math
\begin{aligned}
5\,e^{rt} &= 8 \\
e^{rt} &= 1.6 \\
t &= \frac{\ln 1.6}{r}
\end{aligned}
```

*Substitute the rate.*

```math
t = \frac{20\ln 1.6}{\ln 2} \approx 13.56\ \text{years}
```

### Exercise 8

*Count the half-lives.* The flight lasts $`6`$ hours and one half-life is $`2`$ hours:

```math
\frac{6}{2} = 3\ \text{half-lives}
```

*Halve three times.*

```math
\left(\frac{1}{2}\right)^3 = \frac{1}{8}
```

One eighth of the nicotine, $`12.5\%`$, is still in the bloodstream.

## Section 6.4: Natural Log & Logarithmic Differentiation

### Exercise 9

**(a)** $`y = x\ln x - x`$

The first term is a product:

```math
\frac{d}{dx}\left(x\ln x\right) = 1\cdot\ln x + x\cdot\frac{1}{x} = \ln x + 1
```

Subtract the derivative of the second term, which is $`1`$:

```math
y' = \ln x + 1 - 1 = \ln x
```

Read backwards, this result is an integration formula:

```math
\int \ln x\,dx = x\ln x - x + C
```

**(b)** $`y = \ln(\sec x + \tan x)`$

*Apply the Chain Rule.* The derivative of $`\ln u`$ is $`\dfrac{u'}{u}`$. Here $`u = \sec x + \tan x`$, with

```math
u' = \sec x\tan x + \sec^2 x
```

So

```math
y' = \frac{\sec x\tan x + \sec^2 x}{\sec x + \tan x}
```

*Simplify.* Factor $`\sec x`$ out of the numerator:

```math
y' = \frac{\sec x\,(\tan x + \sec x)}{\sec x + \tan x} = \sec x
```

Read backwards, this is the integration formula

```math
\int \sec x\,dx = \ln\left\vert \sec x + \tan x \right\vert + C
```

### Exercise 10

**(a)** *Choose the substitution.* The numerator $`x`$ is, up to a constant, the derivative of the denominator. Let

```math
\begin{gathered}
u = x^2 + 1 \\[4pt]
du = 2x\,dx \quad\Longrightarrow\quad x\,dx = \tfrac{1}{2}\,du
\end{gathered}
```

*Change the limits.*

```math
x = 0 \;\Longrightarrow\; u = 1 \qquad\text{and}\qquad x = 2 \;\Longrightarrow\; u = 5
```

*Integrate.*

```math
\begin{aligned}
\int_0^2 \frac{x}{x^2 + 1}\,dx &= \frac{1}{2}\int_1^5 \frac{du}{u} \\
&= \frac{1}{2}\Big[\ln u\Big]_1^5 \\
&= \frac{1}{2}\left(\ln 5 - \ln 1\right) \\
&= \frac{1}{2}\ln 5
\end{aligned}
```

The value is about $`0.805`$.

**(b)** *Choose the substitution.* The factor $`\dfrac{1}{x}`$ is the derivative of $`\ln x`$. Let

```math
u = \ln x \qquad\Longrightarrow\qquad du = \frac{dx}{x}
```

*Change the limits.*

```math
\begin{gathered}
x = 2 \;\Longrightarrow\; u = \ln 2 \\[4pt]
x = e \;\Longrightarrow\; u = 1
\end{gathered}
```

*Integrate.*

```math
\begin{aligned}
\int_2^e \frac{dx}{x\ln x} &= \int_{\ln 2}^{1} \frac{du}{u} \\
&= \Big[\ln u\Big]_{\ln 2}^{1} \\
&= \ln 1 - \ln(\ln 2) \\
&= -\ln(\ln 2)
\end{aligned}
```

Since $`\ln 2 \approx 0.693`$ is less than $`1`$, its logarithm is negative, and the answer is positive: about $`0.367`$.

## Section 6.7: Hyperbolic Functions

### Exercise 11

All three parts start from the definitions

```math
\begin{gathered}
\cosh x = \frac{e^x + e^{-x}}{2} \\[4pt]
\sinh x = \frac{e^x - e^{-x}}{2}
\end{gathered}
```

**(a)** Add the two fractions. The $`e^{-x}`$ terms cancel:

```math
\begin{aligned}
\cosh x + \sinh x &= \frac{e^x + e^{-x} + e^x - e^{-x}}{2} \\
&= \frac{2e^x}{2} \\
&= e^x
\end{aligned}
```

**(b)** Square each definition, using $`e^x\cdot e^{-x} = 1`$ for the middle terms:

```math
\begin{aligned}
\cosh^2 x &= \frac{e^{2x} + 2 + e^{-2x}}{4} \\[4pt]
\sinh^2 x &= \frac{e^{2x} - 2 + e^{-2x}}{4}
\end{aligned}
```

Add them. The $`+2`$ and the $`-2`$ cancel:

```math
\cosh^2 x + \sinh^2 x = \frac{2e^{2x} + 2e^{-2x}}{4} = \frac{e^{2x} + e^{-2x}}{2}
```

The right side is the definition of the hyperbolic cosine, with $`2x`$ in place of $`x`$:

```math
\cosh^2 x + \sinh^2 x = \cosh(2x)
```

**(c)** By part (a), the quantity in parentheses is $`e^x`$:

```math
(\cosh x + \sinh x)^n = \left(e^x\right)^n = e^{nx}
```

Applying part (a) once more, with $`nx`$ in place of $`x`$, the answer can also be written as $`\cosh(nx) + \sinh(nx)`$.

### Exercise 12

**(a)** Separate the function into an outer and an inner part:

```math
y = \sinh u \qquad\text{where}\qquad u = 2x^3 + 5
```

The derivative of $`\sinh u`$ is $`\cosh u`$, and $`\dfrac{du}{dx} = 6x^2`$. By the Chain Rule,

```math
\frac{dy}{dx} = \cosh\!\left(2x^3 + 5\right)\cdot 6x^2 = 6x^2\cosh\!\left(2x^3 + 5\right)
```

**(b)** Write the function as a power, $`(\cosh x)^{-1}`$. The outer function is the power and the inner function is $`\cosh x`$, whose derivative is $`\sinh x`$:

```math
\frac{d}{dx}\,(\cosh x)^{-1} = -(\cosh x)^{-2}\cdot\sinh x = -\frac{\sinh x}{\cosh^2 x}
```

Split the fraction into two familiar factors:

```math
-\frac{\sinh x}{\cosh^2 x} = -\frac{1}{\cosh x}\cdot\frac{\sinh x}{\cosh x} = -\operatorname{sech} x\,\tanh x
```
