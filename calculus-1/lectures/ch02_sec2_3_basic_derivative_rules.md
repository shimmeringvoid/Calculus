# Chapter 2, Section 2.3: Basic Derivative Rules

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

We now forge algebraic tools so we can leave the "stone-age" limit definition behind.

## 1. The Differential Operator $`\dfrac{d}{dx}`$

Rewriting $`\dfrac{dy}{dx}`$ as $`\dfrac{d}{dx}\big[f(x)\big]`$ introduces a powerful concept: a **differential operator**. Just as a function inputs numbers and outputs numbers, an operator inputs **functions** and outputs **functions**. Think of $`\frac{d}{dx}`$ as waiting patiently to differentiate whatever expression stands to its immediate right.

For example, $`\dfrac{d}{dx}\big[x^2\big] = 2x`$ says the same thing as "if $`f(x) = x^2`$ then $`f'(x) = 2x`$", without having to give the function a name. The letter in the denominator names the variable: $`\dfrac{d}{dt}\big[16t^2\big] = 32t`$.

---

## 2. Basic Derivative Properties (with Proofs)

Assume $`c`$ and $`n`$ are real constants:

1. **Constant Rule:** $`\dfrac{d}{dx}(c) = 0`$  
   *Proof:* Constants do not change; the difference quotient numerator is $`c - c = 0`$ for all $`h`$.

2. **Identity Rule:** $`\dfrac{d}{dx}(x) = 1`$  
   *Proof:* The line $`y = x`$ has constant slope $`1`$.

3. **Constant Multiple Rule:** $`\dfrac{d}{dx}\big[c\,f(x)\big] = c\,\dfrac{d}{dx}f(x)`$  
   *Proof:* Follows directly from factoring $`c`$ out of the limit.

4. **Sum / Difference Rule:** $`\dfrac{d}{dx}\big[f(x) \pm g(x)\big] = \dfrac{d}{dx}f(x) \pm \dfrac{d}{dx}g(x)`$  
   *Proof:* Follows from the limit of a sum being the sum of the limits.
   *(Properties [3] and [4] together mean that $`\dfrac{d}{dx}`$ is a **linear operator**.)*

5. **Power Rule:** $`\dfrac{d}{dx}\left(x^n\right) = n x^{n-1}`$  
   *Proof for positive integer $`n`$ via the Binomial Theorem:*

```math
\frac{(x + h)^n - x^n}{h} = \frac{\left(x^n + n x^{n-1}h + \binom{n}{2}x^{n-2}h^2 + \cdots + h^n\right) - x^n}{h} = n x^{n-1} + \binom{n}{2}x^{n-2}h + \cdots + h^{n-1}
```

Taking $`\lim_{h \to 0}`$ eliminates every term still containing $`h`$, leaving $`n x^{n-1}`$. *(The Power Rule actually holds for **all** real exponents $`n`$!)*

Two of the "stone-age" results of Section 2.2 confirm that last remark. With $`n = \tfrac{1}{2}`$ the rule gives the derivative of $`\sqrt{x} = x^{1/2}`$ as $`\tfrac{1}{2}x^{-1/2} = \dfrac{1}{2\sqrt{x}}`$, and with $`n = -1`$ it gives the derivative of $`\dfrac{1}{x} = x^{-1}`$ as $`-x^{-2} = -\dfrac{1}{x^2}`$. Both agree with what the limit definition produced, at a fraction of the labor.

Together the five rules differentiate any polynomial at sight. By linearity, differentiate term by term; for each term, bring the exponent down as a coefficient and reduce the exponent by one.

---

## 3. Worked Examples

1. **$`f(x) = x^3 + 3x^2 - 5x + 1 \implies f'(x) = 3x^2 + 6x - 5`$**

2. **$`g(x) = x^5 + 2x^3 + 7x + 3 \implies g'(x) = 5x^4 + 6x^2 + 7`$**

3. **$`h(x) = x^{100} - 5x^{50} + 9x^{10} - 12 \implies h'(x) = 100x^{99} - 250x^{49} + 90x^9`$**

4. **Negative Exponents — $`f(x) = \dfrac{2}{x^5} = 2x^{-5}`$:**

```math
f'(x) = 2(-5x^{-6}) = -\frac{10}{x^6}
```

5. **Fractional Exponents (Radicals) — $`f(x) = \sqrt{x} + \dfrac{3}{\sqrt[3]{x}} = x^{1/2} + 3x^{-1/3}`$:**
   Rewrite using exponent notation first, apply the Power Rule, and convert back:

```math
f'(x) = \frac{1}{2}x^{-1/2} - x^{-4/3} = \frac{1}{2\sqrt{x}} - \frac{1}{x\sqrt[3]{x}}
```

The last two examples show the one piece of preparation the Power Rule requires: the function must first be written as a sum of powers of $`x`$. Roots become fractional exponents, and powers in a denominator become negative exponents. Sometimes a little algebra is needed first.

### Example: Rewrite, then differentiate

The Power Rule does not apply directly to a product or a quotient, but these two can be expanded into sums of powers:

```math
\frac{d}{dx}\Big[(x^2 + 1)(x - 3)\Big] = \frac{d}{dx}\big[x^3 - 3x^2 + x - 3\big] = 3x^2 - 6x + 1
```

```math
\frac{d}{dx}\left[\frac{x^3 - 4x + 2}{x}\right] = \frac{d}{dx}\big[x^2 - 4 + 2x^{-1}\big] = 2x - \frac{2}{x^2}
```

When a product or a quotient cannot be simplified in this way, we need the Product Rule of the next section and the Quotient Rule of Chapter 3.

### Example: Where is the tangent line horizontal?

For $`f(x) = x^3 - 3x^2 - 9x + 5`$, the derivative is

```math
f'(x) = 3x^2 - 6x - 9 = 3(x - 3)(x + 1)
```

The tangent line is horizontal where the slope is zero, at $`x = 3`$ and at $`x = -1`$; that is, at the points $`(3, -22)`$ and $`(-1, 10)`$. These are the low point and the high point of the two turns of the graph. Finding such points is the first step in the optimization problems of Chapter 4.

### A common mistake

The Power Rule is for a *variable* raised to a *constant* power. It does not apply to $`2^x`$, a constant raised to a variable power, whose derivative is not $`x\,2^{x-1}`$. Exponential functions are differentiated in Calculus II.
