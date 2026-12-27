# Chapter 3, Section 3.1: The Chain Rule

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

The **Chain Rule** tells us how to differentiate the **composition** of two functions. To see why we need it, consider differentiating $`y = (2x + 1)^2`$. Treating it as a naive power rule gives $`2(2x + 1)`$—which is wrong because $`(2x + 1)`$ was too passive an observer! Expanding first shows $`(2x + 1)^2 = 4x^2 + 4x + 1`$, whose derivative is $`8x + 4 = 2(2x + 1) \cdot 2`$.

Almost every function met in practice is a composition: $`\sqrt{5x^2 + 1}`$ is a square root applied to a polynomial, and $`\sin(3x)`$ is a sine applied to a multiple of $`x`$. None of the rules so far can differentiate these, and expanding first, as in the example above, is rarely possible. The Chain Rule is the rule that handles them, and it is the most used rule in calculus.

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

### Why the rates multiply

The Leibniz form almost explains itself. If $`y`$ changes $`3`$ times as fast as $`u`$, and $`u`$ changes $`2`$ times as fast as $`x`$, then $`y`$ changes $`3 \times 2 = 6`$ times as fast as $`x`$. A cyclist who pedals $`2`$ turns per second, on a gear that moves the bicycle $`3`$ meters per turn, travels $`6`$ meters per second. The symbols $`du`$ appear to cancel, and although $`\dfrac{dy}{du}`$ is not really a fraction, the limit proof shows that the cancellation gives the right answer.

In the opening example, $`y = u^2`$ and $`u = 2x + 1`$, so $`\dfrac{dy}{du} = 2u`$ and $`\dfrac{du}{dx} = 2`$, and the product is $`2(2x + 1) \cdot 2`$. The forgotten factor of $`2`$ is the rate at which the inside is changing.

### How to use it

Work from the outside in. Identify the *last* operation that would be performed in computing the function; that is the outside function. Differentiate it, leaving its contents untouched. Then multiply by the derivative of the contents.

---

## 2. Worked Examples

1. **Generalized Power Rule:** $`\dfrac{d}{dx}\big[(2x + 1)^2\big] = 2(2x + 1) \cdot 2 = 4(2x + 1)`$. The outside function is $`u^2`$ and the inside is $`u = 2x + 1`$: this is the opening example, done properly.

2. **Higher Powers:** $`\dfrac{d}{dx}\big[(x^3 - 4x + 1)^7\big] = 7(x^3 - 4x + 1)^6 (3x^2 - 4)`$. The inside polynomial is copied unchanged into the derivative of the seventh power, and its own derivative $`3x^2 - 4`$ follows as a factor. Expanding first would have meant a polynomial of degree $`21`$.

3. **Radicals:** $`\dfrac{d}{dx}\sqrt{5x^2 + 1} = \dfrac{1}{2}(5x^2 + 1)^{-1/2}(10x) = \dfrac{5x}{\sqrt{5x^2 + 1}}`$. Write the root as the power $`(5x^2 + 1)^{1/2}`$; the factor $`10x`$ is the derivative of the inside.

4. **Point Evaluation (Example 7):** Suppose $`f'(5) = 2`$, $`g(3) = 5`$, and $`g'(3) = 7`$. Then:

```math
(f \circ g)'(3) = f'\big(g(3)\big) \cdot g'(3) = f'(5) \cdot 7 = 2 \cdot 7 = 14
```

5. **Working Backwards (Example 8):** Suppose $`f'(-2) = 2`$, $`g(0) = -2`$, and $`(f \circ g)'(0) = 10`$. Then:

```math
10 = f'\big(g(0)\big) \cdot g'(0) = 2 \cdot g'(0) \implies g'(0) = 5
```

The last two examples involve no formulas at all, only values, and they repay a second look. In the fourth, the outside derivative $`f'`$ is evaluated at $`g(3) = 5`$, not at $`3`$: the value $`f'(3)`$, had it been given, would have been of no use. The fifth runs the rule backwards, treating the Chain Rule as an equation in which any one of the three numbers can be the unknown.

### Example: A chain with three links

When a composition has more than two layers, apply the rule repeatedly, peeling off one layer at a time from the outside:

```math
\frac{d}{dx}\sqrt{1 + (x^2 + 1)^3} = \frac{1}{2\sqrt{1 + (x^2 + 1)^3}} \cdot 3(x^2 + 1)^2 \cdot 2x = \frac{3x\,(x^2 + 1)^2}{\sqrt{1 + (x^2 + 1)^3}}
```

The three factors are the derivatives of the square root, of the cube, and of $`x^2 + 1`$, each evaluated at what lies inside it.

### Example: The Chain Rule together with the Product Rule

```math
\frac{d}{dx}\Big[x^2\,(3x - 1)^5\Big] = 2x\,(3x - 1)^5 + x^2 \cdot 5(3x - 1)^4 \cdot 3 = x\,(3x - 1)^4\,(21x - 2)
```

The Product Rule comes first, because the last operation in computing the function is a multiplication. The Chain Rule is then needed for the second factor. Factoring the answer, as in the last step, is worth the trouble whenever the derivative is going to be set equal to zero.
