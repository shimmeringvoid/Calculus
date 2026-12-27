# Chapter 3, Section 3.2: The Quotient Rule

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

The Chain Rule is absolutely essential; the **Quotient Rule** is occasionally useful, though not strictly essential because any quotient $`\frac{f(x)}{g(x)}`$ can be rewritten as $`f(x)\big[g(x)\big]^{-1}`$ and differentiated with the Product and Chain Rules:

```math
\begin{aligned}
\frac{d}{dx}\left[\frac{f(x)}{g(x)}\right] &= \frac{d}{dx}\Big(f(x)\big[g(x)\big]^{-1}\Big) \\
&= f'(x)\big[g(x)\big]^{-1} - f(x)\big[g(x)\big]^{-2}g'(x) \\
&= \frac{g(x)f'(x) - f(x)g'(x)}{\big[g(x)\big]^2}
\end{aligned}
```

## 1. The Quotient Rule

```math
\frac{d}{dx}\left[\frac{f(x)}{g(x)}\right] = \frac{g(x)\,f'(x) - f(x)\,g'(x)}{\big[g(x)\big]^2}
```

Memorable verbal form: *"low d-high minus high d-low, over the square of what's below."*

The order of the two terms in the numerator matters, because of the minus sign: the term containing the derivative of the *numerator* comes first. (In the Product Rule the two terms are added, so no such care is needed.) The verbal form builds the correct order into the rhyme, with "high" for the numerator and "low" for the denominator.

A check on a case with a known answer guards against a slip. For $`\dfrac{x^5}{x^2} = x^3`$ the rule gives

```math
\frac{(x^2)(5x^4) - (x^5)(2x)}{(x^2)^2} = \frac{3x^6}{x^4} = 3x^2
```

as it should.

---

## 2. Worked Examples

1. **Rational Function:**

```math
\frac{d}{dx}\left(\frac{x^2 + 1}{x - 3}\right) = \frac{(x - 3)(2x) - (x^2 + 1)(1)}{(x - 3)^2} = \frac{x^2 - 6x - 1}{(x - 3)^2}
```

2. **Conceptual ("This" and "That", Example 2):** Suppose $`(\text{this})' = \text{that}`$ and $`(\text{that})' = \text{this}`$. Then:

```math
\frac{d}{dx}\left(\frac{\text{this}}{\text{that}}\right) = \frac{(\text{that})(\text{that}) - (\text{this})(\text{this})}{(\text{that})^2} = \frac{\text{that}^2 - \text{this}^2}{\text{that}^2}
```

*(Preview of Calculus II: this is literally the derivative of $`\tanh x = \frac{\sinh x}{\cosh x}`$!)*

3. **Abstract Functions (Example 3):** Suppose $`f'(x) = -g(x)`$ and $`g'(x) = -2f(x)`$. Then:

```math
\frac{d}{dx}\left(\frac{f(x)}{g(x)}\right) = \frac{g(x)\big(-g(x)\big) - f(x)\big(-2f(x)\big)}{\big[g(x)\big]^2} = \frac{2\big[f(x)\big]^2 - \big[g(x)\big]^2}{\big[g(x)\big]^2}
```

The second and third examples are deliberately abstract. They test whether the rule has been learned as a pattern and not merely as a recipe for polynomials. All that is ever needed is the derivative of the top and the derivative of the bottom, wherever they come from.

### Example: Where a rational function is flat

Find the points where the graph of $`y = \dfrac{x}{x^2 + 1}`$ has a horizontal tangent.

```math
\frac{dy}{dx} = \frac{(x^2 + 1)(1) - x(2x)}{(x^2 + 1)^2} = \frac{1 - x^2}{(x^2 + 1)^2}
```

A fraction is zero only where its numerator is zero, so the tangent is horizontal at $`x = \pm 1`$, at the points $`\left(1, \tfrac{1}{2}\right)`$ and $`\left(-1, -\tfrac{1}{2}\right)`$. They are the highest and the lowest points of the graph. The symmetry of the answer is no accident: this is the odd function that was tested in Section 1.1.

### When not to use it

If the denominator is a constant, or a single power of $`x`$, the Quotient Rule is more trouble than it is worth. Write $`\dfrac{x^3 + 2}{5}`$ as $`\tfrac{1}{5}(x^3 + 2)`$ and $`\dfrac{7}{x^4}`$ as $`7x^{-4}`$, and use the simpler rules.
