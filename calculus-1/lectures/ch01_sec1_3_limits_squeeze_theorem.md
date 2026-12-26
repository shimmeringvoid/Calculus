# Chapter 1, Section 1.3: Limits & the Squeeze Theorem

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Two-Sided Limits

If both one-sided limits exist and agree on the same value $`L`$:

```math
\lim_{x \to a^-} f(x) = L \qquad \text{and} \qquad \lim_{x \to a^+} f(x) = L
```

then we say the **two-sided limit** exists and equals $`L`$:

```math
\lim_{x \to a} f(x) = L
```

From Section 1.2:

* $`\lim_{x \to 0} f(x) = 0`$ (since both one-sided limits equal $`0`$).

* $`\lim_{x \to 1} f(x)`$ **does not exist** (since the left limit $`1`$ and right limit $`2`$ disagree).

*(Formally, in Real Analysis, $`\lim_{x \to a} f(x) = L`$ means: for every $`\varepsilon \gt 0`$, there exists $`\delta \gt 0`$ such that $`0 \lt |x - a| \lt \delta \implies |f(x) - L| \lt \varepsilon`$.)*

---

## 2. Properties (Laws) of Limits

Assume $`\lim_{x \to a} f(x) = L`$ and $`\lim_{x \to a} g(x) = M`$, with constants $`k`$ and $`r`$:

1. **Sum / Difference:** $`\displaystyle \lim_{x \to a} \big[f(x) \pm g(x)\big] = L \pm M`$

2. **Constant Multiple:** $`\displaystyle \lim_{x \to a} \big[k\,f(x)\big] = k L`$

3. **Product:** $`\displaystyle \lim_{x \to a} \big[f(x)\,g(x)\big] = L M`$

4. **Quotient:** $`\displaystyle \lim_{x \to a} \frac{f(x)}{g(x)} = \frac{L}{M}`$ (provided $`M \neq 0`$)

5. **Power:** $`\displaystyle \lim_{x \to a} \big[f(x)\big]^r = L^r`$ (provided $`L^r`$ is defined)

Consequently, for any rational function $`Q(x)`$ whose denominator does not vanish at $`a`$, you can evaluate the limit by **direct substitution**: $`\lim_{x \to a} Q(x) = Q(a)`$.

---

## 3. The Squeeze Theorem

Suppose $`g(x) \le f(x) \le h(x)`$ for all $`x`$ in an open interval around $`a`$ (except possibly at $`a`$ itself), and:

```math
\lim_{x \to a} g(x) = L \qquad \text{and} \qquad \lim_{x \to a} h(x) = L
```

Then $`f(x)`$ is trapped between them and has no choice:

```math
\lim_{x \to a} f(x) = L
```

### Example 1: $`\displaystyle \lim_{x \to 0} x^2 \sin x`$

Since $`-1 \le \sin x \le 1`$, multiplying by $`x^2 \ge 0`$ gives $`-x^2 \le x^2\sin x \le x^2`$. Because $`\lim_{x \to 0}(-x^2) = 0`$ and $`\lim_{x \to 0} x^2 = 0`$, the Squeeze Theorem guarantees:

```math
\lim_{x \to 0} x^2\sin x = 0
```

### Example 2: The Fundamental Trigonometric Limit $`\displaystyle \lim_{x \to 0} \frac{\sin x}{x} = 1`$

On the unit circle in Quadrant I for an angle $`x \in (0, \pi/2)`$ radians, compare three nested geometric areas:

* Inner right triangle: $`\text{Area} = \frac{1}{2}\cos x\sin x`$

* Circular sector: $`\text{Area} = \frac{1}{2}x`$

* Outer right triangle: $`\text{Area} = \frac{1}{2}(1)(\tan x)`$

Thus:

```math
\frac{1}{2}\cos x\sin x \le \frac{x}{2} \le \frac{1}{2}\tan x
```

Multiplying through by $`\frac{2}{\sin x} \gt 0`$:

```math
\cos x \le \frac{x}{\sin x} \le \frac{1}{\cos x}
```

As $`x \to 0^+`$, both $`\cos x \to 1`$ and $`\frac{1}{\cos x} \to 1`$ (and by even symmetry, the same holds as $`x \to 0^-`$). By the Squeeze Theorem, $`\lim_{x \to 0} \frac{x}{\sin x} = 1`$, and taking reciprocals (Limit Property 5 with $`r = -1`$) yields:

```math
\lim_{x \to 0} \frac{\sin x}{x} = 1
```

![The graph of x squared times sine of one over x, squeezed between the parabolas x squared and minus x squared.](../../figures/c1-squeeze.svg)

*Figure. Trapped between −x² and x², the wildly oscillating x² sin(1/x) has nowhere to go but 0 as x → 0.*

---

## 4. Limits Involving Infinity

* **Infinite Limits (Vertical Asymptotes):** $`\lim_{x \to a} f(x) = \pm\infty`$ when $`f(x)`$ grows without bound near $`x = a`$ (e.g., $`\lim_{x \to 0} \frac{1}{x^2} = \infty`$).

* **Limits at Infinity (Horizontal Asymptotes):** $`\lim_{x \to \pm\infty} f(x) = L`$ when $`f(x)`$ approaches a fixed horizontal level $`L`$ as $`|x|`$ grows arbitrarily large (e.g., $`\lim_{x \to \infty} \frac{3x^2 + 1}{x^2 - 5} = 3`$).
