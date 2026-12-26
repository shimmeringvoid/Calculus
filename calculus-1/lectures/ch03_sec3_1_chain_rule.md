# Chapter 3, Section 3.1: The Chain Rule

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

The **Chain Rule** tells us how to differentiate the **composition** of two functions. To see why we need it, consider differentiating $`y = (2x + 1)^2`$. Treating it as a naive power rule gives $`2(2x + 1)`$—which is wrong because $`(2x + 1)`$ was too passive an observer! Expanding first shows $`(2x + 1)^2 = 4x^2 + 4x + 1`$, whose derivative is $`8x + 4 = 2(2x + 1) \cdot 2`$.

## 1. Statement of the Chain Rule

Think of $`u = g(x)`$ as the **inside** function and $`f(u)`$ as the **outside** function. Differentiate the outside function (evaluated at the inside), then multiply by the derivative of the inside:

```math
\frac{d}{dx}\Big[f\big(g(x)\big)\Big] = f'\big(g(x)\big) \cdot g'(x)
```

In Leibniz notation, with $`y = f(u)`$ and $`u = g(x)`$:

```math
\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}
```

*(Most students differentiate the outer function correctly, but forget to multiply by the derivative of the inside function!)*

---

## 2. Worked Examples

1. **Generalized Power Rule:** $`\dfrac{d}{dx}\big[(2x + 1)^2\big] = 2(2x + 1) \cdot 2 = 4(2x + 1)`$.

2. **Higher Powers:** $`\dfrac{d}{dx}\big[(x^3 - 4x + 1)^7\big] = 7(x^3 - 4x + 1)^6 (3x^2 - 4)`$.

3. **Radicals:** $`\dfrac{d}{dx}\sqrt{5x^2 + 1} = \dfrac{1}{2}(5x^2 + 1)^{-1/2}(10x) = \dfrac{5x}{\sqrt{5x^2 + 1}}`$.

4. **Point Evaluation (Example 7):** Suppose $`f'(5) = 2`$, $`g(3) = 5`$, and $`g'(3) = 7`$. Then:

```math
(f \circ g)'(3) = f'\big(g(3)\big) \cdot g'(3) = f'(5) \cdot 7 = 2 \cdot 7 = 14
```

5. **Working Backwards (Example 8):** Suppose $`f'(-2) = 2`$, $`g(0) = -2`$, and $`(f \circ g)'(0) = 10`$. Then:

```math
10 = f'\big(g(0)\big) \cdot g'(0) = 2 \cdot g'(0) \implies g'(0) = 5
```
