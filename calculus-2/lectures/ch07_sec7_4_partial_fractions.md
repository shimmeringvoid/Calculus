# Chapter 7, Section 7.4: The Method of Partial Fractions

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Partial fraction decomposition reverses finding a common denominator, breaking a rational function into simpler pieces that integrate directly into logarithms, power rules, and $`\tan^{-1}`$.

Adding fractions is routine: $`\dfrac{3}{x + 2} - \dfrac{2}{x + 3} = \dfrac{x + 5}{x^2 + 5x + 6}`$. Integrating the right-hand side as it stands is not, while the left-hand side can be integrated at sight. The method of partial fractions runs the addition backwards.

## 1. General Setup

1. **Step 1 (Degree Check):** Ensure $`\deg(\text{numerator}) \lt \deg(\text{denominator})`$. If not, perform **polynomial long division** first.

2. **Step 2 (Factor):** Factor the denominator completely over the reals into linear factors $`(x - a)^n`$ and irreducible quadratic factors $`(ax^2 + bx + c)^n`$.

| Factor in Denominator | Resulting Partial Fraction Terms |
| :-: | :-: |
| $`(x - a)^n`$ | $`\dfrac{b_1}{x - a} + \dfrac{b_2}{(x - a)^2} + \cdots + \dfrac{b_n}{(x - a)^n}`$ |
| $`(ax^2 + bx + c)^n`$ *(irreducible)* | $`\dfrac{m_1 x + b_1}{ax^2 + bx + c} + \dfrac{m_2 x + b_2}{(ax^2 + bx + c)^2} + \cdots + \dfrac{m_n x + b_n}{(ax^2 + bx + c)^n}`$ |

3. **Step 3 (Find the Constants):** Write the decomposition with unknown constants, multiply through by the denominator, and then either substitute convenient values of $`x`$ or equate the coefficients of like powers.

For Examples 1 and 2 below, the denominator is $`(x + 2)(x + 3)`$ and the decomposition has the form $`\dfrac{A}{x + 2} + \dfrac{B}{x + 3}`$. Multiplying through by the denominator,

```math
x + 5 = A(x + 3) + B(x + 2)
```

This is to hold for every $`x`$. Setting $`x = -2`$ wipes out the term with $`B`$ and gives $`3 = A`$; setting $`x = -3`$ wipes out the term with $`A`$ and gives $`2 = -B`$. The roots of the denominator are always the convenient values.

The degree check in Step 1 matters because a sum of partial fractions always has a numerator of lower degree than its denominator. If the given fraction does not, no choice of constants can reproduce it, and the polynomial part must be divided out first (Case 5).

Why these particular forms? A factor $`(x - a)^n`$ gets $`n`$ constants, and an irreducible quadratic gets a *linear* numerator $`mx + b`$, so that in every case the number of unknown constants equals the degree of the denominator. With fewer, the equations for the constants would in general have no solution.

---

## 2. Worked Examples Across All Cases

### Case 1: Distinct Linear Factors

* **Examples 1 & 2:** $`\dfrac{x + 5}{x^2 + 5x + 6} = \dfrac{3}{x + 2} - \dfrac{2}{x + 3}`$ (found by plugging in $`x = -2`$ and $`x = -3`$ after clearing denominators):

```math
\int \frac{x + 5}{x^2 + 5x + 6}\,dx = 3\ln|x + 2| - 2\ln|x + 3| + C
```

* **Examples 3 & 4:** $`\dfrac{4 - 10x}{x^3 - 4x} = -\dfrac{1}{x} + \dfrac{3}{x + 2} - \dfrac{2}{x - 2}`$:

```math
\int \frac{4 - 10x}{x^3 - 4x}\,dx = -\ln|x| + 3\ln|x + 2| - 2\ln|x - 2| + C
```

### Case 2: Repeated Linear Factors

* **Examples 5 & 6:** $`\dfrac{x^2 + x + 1}{(x + 2)^3} = \dfrac{1}{x + 2} - \dfrac{3}{(x + 2)^2} + \dfrac{3}{(x + 2)^3}`$:

```math
\int \frac{x^2 + x + 1}{(x + 2)^3}\,dx = \ln|x + 2| + \frac{3}{x + 2} - \frac{3}{2(x + 2)^2} + C
```

* **Examples 7 & 8 (Mixed Linear & Repeated):**

```math
\int \frac{-4x^3 + 20x^2 - 31x + 26}{(x + 2)(x - 2)(x - 3)^2}\,dx = -2\ln|x + 2| + 3\ln|x - 2| - 5\ln|x - 3| - \frac{1}{x - 3} + C
```

With a repeated factor, substituting the root gives only the constant over the highest power. In Examples 5 and 6 there is a shortcut for the rest: let $`u = x + 2`$, so that $`x = u - 2`$ and

```math
\frac{x^2 + x + 1}{(x + 2)^3} = \frac{(u - 2)^2 + (u - 2) + 1}{u^3} = \frac{u^2 - 3u + 3}{u^3} = \frac{1}{u} - \frac{3}{u^2} + \frac{3}{u^3}
```

The decomposition is simply the numerator rewritten in powers of $`x + 2`$. Notice how the terms integrate: only the first gives a logarithm, and the higher powers are handled by the Power Rule.

### Case 3: Irreducible Quadratic Factors (and the Complex $`x = i`$ Shortcut)

* **Examples 9 & 10:** $`\dfrac{5x^2 + 2x + 3}{(x - 1)(x^2 + 1)} = \dfrac{5}{x - 1} + \dfrac{2}{x^2 + 1} \implies 5\ln|x - 1| + 2\tan^{-1} x + C`$.

* **Examples 11–13 (Repeated Irreducible Quadratic):**

```math
\frac{x^3 + x^2 + x + 3}{(x^2 + 1)^2} = \frac{mx + b}{x^2 + 1} + \frac{nx + c}{(x^2 + 1)^2}
```

Equating coefficients—or plugging in $`x = i`$ into $`x^3 + x^2 + x + 3 = (mx + b)(x^2 + 1) + nx + c`$ to get $`2 + 0i = c + ni \implies c = 2, n = 0`$—gives $`m = 1, b = 1, n = 0, c = 2`$. Integrating term-by-term (with $`x = \tan\theta`$ on the last term):

```math
\int \frac{x^3 + x^2 + x + 3}{(x^2 + 1)^2}\,dx = \frac{1}{2}\ln(x^2 + 1) + 2\tan^{-1} x + \frac{x}{x^2 + 1} + C
```

Each piece of a quadratic term has its own kind of integral. A numerator that is a multiple of $`x`$ gives a logarithm, since $`2x`$ is the derivative of $`x^2 + 1`$; a constant numerator gives an arc tangent. For the last term of Examples 11 to 13, the substitution $`x = \tan\theta`$ gives

```math
\begin{aligned}
\int \frac{2\,dx}{(x^2 + 1)^2} &= \int \frac{2\sec^2\theta}{\sec^4\theta}\,d\theta = 2\int \cos^2\theta\,d\theta \\
&= \theta + \sin\theta\cos\theta + C = \tan^{-1} x + \frac{x}{x^2 + 1} + C
\end{aligned}
```

which accounts for the second arc tangent and for the fraction in the answer.

The shortcut with $`x = i`$ is the same idea as substituting a root, applied to the roots $`\pm i`$ of $`x^2 + 1`$. A single complex substitution gives two real equations, one from the real parts and one from the imaginary parts.

### Case 4: Substitution Followed by Partial Fractions

* **Example 14:** $`\displaystyle \int \frac{5e^{2x} - 8e^x + 4}{e^{3x} - 3e^{2x} + 2e^x}\cdot e^x\,dx`$ with $`u = e^x`$ gives $`\frac{2}{u} - \frac{1}{u - 1} + \frac{4}{u - 2}`$:

```math
2x - \ln|e^x - 1| + 4\ln|e^x - 2| + C
```

* **Example 15:** With $`u = \sin x`$, the identical rational form gives $`2\ln|\sin x| - \ln|\sin x - 1| + 4\ln|\sin x - 2| + C`$.

### Case 5: Polynomial Long Division First

* **Example 16:** Dividing $`3x^3 + 19x^2 + 17x - 6`$ by $`x^2 + 7x + 10`$ gives $`(3x - 2) + \frac{x + 14}{(x + 2)(x + 5)} = 3x - 2 + \frac{4}{x + 2} - \frac{3}{x + 5}`$:

```math
\int \frac{3x^3 + 19x^2 + 17x - 6}{x^2 + 7x + 10}\,dx = \frac{3}{2}x^2 - 2x + 4\ln|x + 2| - 3\ln|x + 5| + C
```

### Example: A formula worth knowing

For a constant $`a \gt 0`$, the denominator $`x^2 - a^2`$ factors as $`(x - a)(x + a)`$, and substituting the roots gives $`\dfrac{1}{x^2 - a^2} = \dfrac{1}{2a}\left(\dfrac{1}{x - a} - \dfrac{1}{x + a}\right)`$. So

```math
\int \frac{dx}{x^2 - a^2} = \frac{1}{2a}\ln\left|\frac{x - a}{x + a}\right| + C
```

This is the negative of Example 15 of Section 7.3, where the same integral was found by a hyperbolic substitution. Contrast it with $`\displaystyle \int \frac{dx}{x^2 + a^2} = \frac{1}{a}\tan^{-1}\frac{x}{a} + C`$: changing one sign in the denominator changes a logarithm into an arc tangent, because $`x^2 + a^2`$ has no real factors.

### Example: A linear factor and a quadratic factor

Find $`\displaystyle \int \frac{3x^2 + x + 4}{x(x^2 + 4)}\,dx`$.

The form is $`\dfrac{A}{x} + \dfrac{mx + b}{x^2 + 4}`$, and clearing denominators gives

```math
3x^2 + x + 4 = A(x^2 + 4) + (mx + b)\,x
```

Setting $`x = 0`$ gives $`4 = 4A`$, so $`A = 1`$. Then $`3x^2 + x + 4 - (x^2 + 4) = 2x^2 + x`$ must equal $`mx^2 + bx`$, so $`m = 2`$ and $`b = 1`$:

```math
\int \left(\frac{1}{x} + \frac{2x}{x^2 + 4} + \frac{1}{x^2 + 4}\right)dx = \ln|x| + \ln\big(x^2 + 4\big) + \frac{1}{2}\tan^{-1}\frac{x}{2} + C
```

All three kinds of term appear: a logarithm from the linear factor, a logarithm from the part of the quadratic term whose numerator is the derivative of its denominator, and an arc tangent from the rest.
