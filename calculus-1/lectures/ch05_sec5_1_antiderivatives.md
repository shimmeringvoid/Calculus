# Chapter 5, Section 5.1: Antiderivatives (Indefinite Integrals)

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

An **antiderivative** of a function $`f`$ is a function $`F`$ whose derivative is $`f`$ ($`F'(x) = f(x)`$). Because the derivative of any constant is $`0`$, if $`F(x)`$ is one antiderivative of $`f(x)`$, then **all** antiderivatives of $`f`$ form a one-parameter family of curves:

```math
\int f(x)\,dx = F(x) + C
```

where $`C`$ is the **constant of integration**.

Integration is differentiation run backwards, and it begins from a different kind of question. Differentiation asks: given the position, what is the velocity? Antidifferentiation asks: given the velocity, what was the position? The answer can never be completely determined, because a velocity cannot tell us where the motion *started*. That missing information is the constant $`C`$. Geometrically, the antiderivatives of $`f`$ are vertical translates of a single curve, all with the same slope $`f(x)`$ above each $`x`$.

The symbol $`\int f(x)\,dx`$ is called the **indefinite integral** of $`f`$. The function $`f`$ is the **integrand**, and $`dx`$ names the variable. Every antiderivative formula can be checked by differentiating the answer, and it should be: an integral is one of the few problems in mathematics whose answer can be verified in seconds.

## 1. Linearity & Core Antiderivative Rules

Indefinite integration inherits **linearity** from differentiation:

```math
\int \big[r\,f(x) + s\,g(x)\big]\,dx = r\int f(x)\,dx + s\int g(x)\,dx
```

| Function | Indefinite Integral |
| :-: | :-: |
| $`k`$ (constant) | $`kx + C`$ |
| $`x^n\ (n \neq -1)`$ | $`\dfrac{x^{n+1}}{n + 1} + C`$ |
| $`\cos x`$ | $`\sin x + C`$ |
| $`\sin x`$ | $`-\cos x + C`$ |
| $`\sec^2 x`$ | $`\tan x + C`$ |
| $`\sec x\tan x`$ | $`\sec x + C`$ |

*(Every continuous function on an interval has an antiderivative on that interval—a weaker requirement than differentiability.)*

Each line of the table is a derivative formula read from right to left. The power rule for integrals says: raise the exponent by one, and divide by the new exponent. It fails for $`n = -1`$, where it would require division by zero. The antiderivative of $`\dfrac{1}{x}`$ is a new function, the natural logarithm, which is the starting point of Calculus II.

### Example: Integrating term by term

```math
\int \left(3x^2 - \frac{4}{x^3} + \sqrt{x}\right)dx = \int \big(3x^2 - 4x^{-3} + x^{1/2}\big)\,dx = x^3 + \frac{2}{x^2} + \frac{2}{3}x^{3/2} + C
```

As with derivatives, roots and reciprocals are first rewritten as powers. Check: the derivative of $`\dfrac{2}{x^2} = 2x^{-2}`$ is $`-4x^{-3}`$, and the derivative of $`\tfrac{2}{3}x^{3/2}`$ is $`x^{1/2}`$.

There is no product rule for integrals. The integral of a product is *not* the product of the integrals. A product must either be multiplied out first, as in $`\int x(x + 1)\,dx = \int (x^2 + x)\,dx`$, or handled by the method of Section 5.4.

---

## 2. Worked Examples & Initial Value Problems

1. **Guess-and-Check with Chain Rule Compensation (Example 2):** Find $`\displaystyle \int \cos(3x)\,dx`$.

   * First guess: $`\sin(3x)`$, whose derivative is $`3\cos(3x)`$ (off by a factor of $`3`$).

   * Compensate by dividing by $`3`$:

     $`\displaystyle \int \cos(3x)\,dx = \frac{\sin(3x)}{3} + C`$

2. **Initial Value Problem (Example 3):** Find $`F(x)`$ if $`F'(x) = 8x^3 - 10\sec^2(5x)`$ and $`F(0) = 1`$.

   * Integrate term-by-term:

     $`\displaystyle F(x) = 8\cdot\frac{x^4}{4} - 10\cdot\frac{\tan(5x)}{5} + C = 2x^4 - 2\tan(5x) + C`$

   * Apply $`F(0) = 1`$: $`2(0)^4 - 2\tan(0) + C = 1 \implies C = 1`$.

   * Particular solution:

     $`\displaystyle F(x) = 2x^4 - 2\tan(5x) + 1`$

The first example is worth generalizing, because it comes up constantly. For any nonzero constant $`k`$,

```math
\int \cos(kx)\,dx = \frac{\sin(kx)}{k} + C, \qquad \int \sin(kx)\,dx = -\frac{\cos(kx)}{k} + C
```

The division by $`k`$ undoes the factor that the Chain Rule would produce. It works only because the inside function $`kx`$ is *linear*; Section 5.4 deals with other inside functions.

### Example: From acceleration to position

A ball is thrown straight up from a height of $`6`$ feet with a speed of $`64`$ feet per second. Gravity gives it the constant acceleration $`a(t) = -32`$. Find its height at time $`t`$, and the highest point it reaches.

Velocity is an antiderivative of acceleration, and the initial velocity fixes the constant:

```math
v(t) = -32t + C_1, \qquad v(0) = 64 \implies v(t) = -32t + 64
```

Position is an antiderivative of velocity, and the initial height fixes the second constant:

```math
s(t) = -16t^2 + 64t + C_2, \qquad s(0) = 6 \implies s(t) = -16t^2 + 64t + 6
```

The ball is at its highest when its velocity is zero, at $`t = 2`$ seconds, where $`s(2) = -64 + 128 + 6 = 70`$ feet. Two integrations required two pieces of information, one for each constant. A problem of this kind, a derivative together with a starting value, is called an **initial value problem**.
