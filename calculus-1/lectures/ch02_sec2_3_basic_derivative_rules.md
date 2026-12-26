# Chapter 2, Section 2.3: Basic Derivative Rules

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

We now forge algebraic tools so we can leave the "stone-age" limit definition behind.

## 1. The Differential Operator $`\dfrac{d}{dx}`$

Rewriting $`\dfrac{dy}{dx}`$ as $`\dfrac{d}{dx}\big[f(x)\big]`$ introduces a powerful concept: a **differential operator**. Just as a function inputs numbers and outputs numbers, an operator inputs **functions** and outputs **functions**. Think of $`\frac{d}{dx}`$ as waiting patiently to differentiate whatever expression stands to its immediate right.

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
