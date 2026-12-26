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
