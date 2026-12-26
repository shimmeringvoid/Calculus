# Chapter 7, Section 7.4: The Method of Partial Fractions

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Partial fraction decomposition reverses finding a common denominator, breaking a rational function into simpler pieces that integrate directly into logarithms, power rules, and $`\tan^{-1}`$.

## 1. General Setup

1. **Step 1 (Degree Check):** Ensure $`\deg(\text{numerator}) \lt \deg(\text{denominator})`$. If not, perform **polynomial long division** first.

2. **Step 2 (Factor):** Factor the denominator completely over the reals into linear factors $`(x - a)^n`$ and irreducible quadratic factors $`(ax^2 + bx + c)^n`$.

| Factor in Denominator | Resulting Partial Fraction Terms |
| :-: | :-: |
| $`(x - a)^n`$ | $`\dfrac{b_1}{x - a} + \dfrac{b_2}{(x - a)^2} + \cdots + \dfrac{b_n}{(x - a)^n}`$ |
| $`(ax^2 + bx + c)^n`$ *(irreducible)* | $`\dfrac{m_1 x + b_1}{ax^2 + bx + c} + \dfrac{m_2 x + b_2}{(ax^2 + bx + c)^2} + \cdots + \dfrac{m_n x + b_n}{(ax^2 + bx + c)^n}`$ |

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
