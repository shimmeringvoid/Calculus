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

So a two-sided limit can fail to exist in only a few ways: the two sides disagree (a jump), the values grow without bound, or the values oscillate without settling down, as those of $`\sin(1/x)`$ do near $`0`$.

Notice what the definition does *not* mention: the value $`f(a)`$. The limit as $`x \to a`$ concerns only the values of $`f`$ at points near $`a`$ and different from $`a`$. The function need not even be defined at $`a`$.

*(Formally, in Real Analysis, $`\lim_{x \to a} f(x) = L`$ means: for every $`\varepsilon \gt 0`$, there exists $`\delta \gt 0`$ such that $`0 \lt |x - a| \lt \delta \implies |f(x) - L| \lt \varepsilon`$.)*

Read aloud, the formal definition is a challenge and a response. However small a tolerance $`\varepsilon`$ you demand for the output, I can name a distance $`\delta`$ such that every input within $`\delta`$ of $`a`$, other than $`a`$ itself, produces an output within $`\varepsilon`$ of $`L`$. We will not need it for computations, but it is what makes the word "approaches" precise.

---

## 2. Properties (Laws) of Limits

Assume $`\lim_{x \to a} f(x) = L`$ and $`\lim_{x \to a} g(x) = M`$, with constants $`k`$ and $`r`$:

1. **Sum / Difference:** $`\displaystyle \lim_{x \to a} \big[f(x) \pm g(x)\big] = L \pm M`$

2. **Constant Multiple:** $`\displaystyle \lim_{x \to a} \big[k\,f(x)\big] = k L`$

3. **Product:** $`\displaystyle \lim_{x \to a} \big[f(x)\,g(x)\big] = L M`$

4. **Quotient:** $`\displaystyle \lim_{x \to a} \frac{f(x)}{g(x)} = \frac{L}{M}`$ (provided $`M \neq 0`$)

5. **Power:** $`\displaystyle \lim_{x \to a} \big[f(x)\big]^r = L^r`$ (provided $`L^r`$ is defined)

Consequently, for any rational function $`Q(x)`$ whose denominator does not vanish at $`a`$, you can evaluate the limit by **direct substitution**: $`\lim_{x \to a} Q(x) = Q(a)`$.

The laws say that limits respect arithmetic: the limit of a sum is the sum of the limits, and so on. Together with the two obvious facts $`\lim_{x \to a} k = k`$ and $`\lim_{x \to a} x = a`$, they justify substitution for every polynomial and rational function.

The interesting limits are the ones where substitution *fails*, because it produces the meaningless expression $`0/0`$. Then the function must be rewritten first.

### Example: Using the laws

```math
\lim_{x \to 2} \frac{x^2 + 3x}{x + 4} = \frac{2^2 + 3(2)}{2 + 4} = \frac{10}{6} = \frac{5}{3}
```

The denominator is not zero at $`x = 2`$, so substitution is justified by the quotient law.

### Example: Factor and cancel

Find $`\displaystyle \lim_{x \to -2} \frac{x^2 + 5x + 6}{x^2 - 4}`$.

Substituting $`x = -2`$ gives $`0/0`$, which tells us only that $`x + 2`$ is a factor of both the numerator and the denominator. Factor it out and cancel, which is permitted because the limit never looks at $`x = -2`$ itself:

```math
\lim_{x \to -2} \frac{(x + 2)(x + 3)}{(x + 2)(x - 2)} = \lim_{x \to -2} \frac{x + 3}{x - 2} = -\frac{1}{4}
```

### Example: Rationalize

Find $`\displaystyle \lim_{x \to 0} \frac{\sqrt{x + 4} - 2}{x}`$.

Again substitution gives $`0/0`$. Multiply the numerator and the denominator by the conjugate $`\sqrt{x + 4} + 2`$:

```math
\frac{\sqrt{x + 4} - 2}{x} \cdot \frac{\sqrt{x + 4} + 2}{\sqrt{x + 4} + 2} = \frac{(x + 4) - 4}{x\,(\sqrt{x + 4} + 2)} = \frac{1}{\sqrt{x + 4} + 2}
```

Now substitution is harmless, and the limit is $`\dfrac{1}{\sqrt{4} + 2} = \dfrac{1}{4}`$.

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

The theorem is for functions that are too irregular to treat directly but can be trapped between two simpler ones. The typical case is a bounded, oscillating factor multiplied by something that tends to zero.

### Example 1: $`\displaystyle \lim_{x \to 0} x^2 \sin x`$

Since $`-1 \le \sin x \le 1`$, multiplying by $`x^2 \ge 0`$ gives $`-x^2 \le x^2\sin x \le x^2`$. Because $`\lim_{x \to 0}(-x^2) = 0`$ and $`\lim_{x \to 0} x^2 = 0`$, the Squeeze Theorem guarantees:

```math
\lim_{x \to 0} x^2\sin x = 0
```

The same argument handles the function in the figure at the end of this section, $`x^2\sin(1/x)`$, whose oscillations become infinitely rapid near $`0`$. It too is trapped between $`-x^2`$ and $`x^2`$, and that is all the theorem needs.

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

This limit is the key to the derivatives of the trigonometric functions in Chapter 3. It is also the reason calculus measures angles in radians: with degrees the limit would be $`\pi/180`$, and that awkward constant would follow us everywhere. And it disposes of a whole family of related limits.

### Example: Limits built from the fundamental limit

For $`\displaystyle \lim_{x \to 0} \frac{\sin 3x}{x}`$, multiply and divide by $`3`$, so that the same quantity appears inside the sine and beneath it:

```math
\lim_{x \to 0} \frac{\sin 3x}{x} = \lim_{x \to 0} 3 \cdot \frac{\sin 3x}{3x} = 3 \cdot 1 = 3
```

For $`\displaystyle \lim_{x \to 0} \frac{1 - \cos x}{x}`$, multiply by the conjugate $`1 + \cos x`$ and use $`1 - \cos^2 x = \sin^2 x`$:

```math
\frac{1 - \cos x}{x} = \frac{\sin^2 x}{x\,(1 + \cos x)} = \frac{\sin x}{x} \cdot \frac{\sin x}{1 + \cos x} \longrightarrow 1 \cdot \frac{0}{2} = 0
```

---

## 4. Limits Involving Infinity

* **Infinite Limits (Vertical Asymptotes):** $`\lim_{x \to a} f(x) = \pm\infty`$ when $`f(x)`$ grows without bound near $`x = a`$ (e.g., $`\lim_{x \to 0} \frac{1}{x^2} = \infty`$).

* **Limits at Infinity (Horizontal Asymptotes):** $`\lim_{x \to \pm\infty} f(x) = L`$ when $`f(x)`$ approaches a fixed horizontal level $`L`$ as $`|x|`$ grows arbitrarily large (e.g., $`\lim_{x \to \infty} \frac{3x^2 + 1}{x^2 - 5} = 3`$).

### Example: Limits at infinity of rational functions

To find the limit of a rational function as $`x \to \infty`$, divide the numerator and the denominator by the highest power of $`x`$ in the denominator. Every term of the form $`\dfrac{c}{x^n}`$ then tends to $`0`$:

```math
\lim_{x \to \infty} \frac{3x^2 + 1}{x^2 - 5} = \lim_{x \to \infty} \frac{3 + \dfrac{1}{x^2}}{1 - \dfrac{5}{x^2}} = \frac{3 + 0}{1 - 0} = 3
```

The outcome depends only on the leading terms. If the degrees are equal, the limit is the ratio of the leading coefficients, as here. If the denominator has the higher degree, the limit is $`0`$; for example $`\dfrac{5x + 2}{x^2 + 1} \to 0`$. If the numerator has the higher degree, the quotient grows without bound.

### Example: A vertical asymptote, from both sides

Near $`x = 2`$ the function $`\dfrac{1}{x - 2}`$ is $`1`$ divided by a number close to $`0`$, so it is large. Its sign depends on the side: for $`x`$ slightly greater than $`2`$ the denominator is positive, and for $`x`$ slightly less it is negative. Hence

```math
\lim_{x \to 2^+} \frac{1}{x - 2} = \infty, \qquad \lim_{x \to 2^-} \frac{1}{x - 2} = -\infty
```

and the line $`x = 2`$ is a vertical asymptote. By contrast $`\dfrac{1}{(x - 2)^2}`$ is positive on both sides, so it tends to $`\infty`$ from both, as $`\dfrac{1}{x^2}`$ does at $`0`$ in the first bullet above.
