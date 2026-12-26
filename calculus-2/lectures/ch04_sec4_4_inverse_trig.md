# Chapter 4, Section 4.4: Derivatives of the Inverse Trigonometric Functions

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

In Section 4.3, we established the basic process for differentiating an inverse function:

```math
f\big(f^{-1}(x)\big) = x \implies \frac{d}{dx} f^{-1}(x) = \frac{1}{f'\big(f^{-1}(x)\big)}
```

Because trigonometric functions are periodic, they are not one-to-one on their full domains. By restricting each function to a principal domain where it is one-to-one, we define the six inverse trigonometric functions. Unless otherwise stated, all angles are in **radians**.

---

## 1. Derivations of the Six Inverse Trigonometric Derivatives

### The Arc Sine ($`\sin^{-1} x = \arcsin x`$)

Restrict $`\sin x`$ to $`\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]`$ (range $`[-1, 1]`$). Then $`\sin^{-1} x`$ has domain $`[-1, 1]`$ and range $`\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]`$. Think of $`\sin^{-1}(a)`$ as the angle in $`\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]`$ whose sine is $`a`$.

Differentiating $`\sin(\sin^{-1} x) = x`$:

```math
\begin{aligned}
& \cos(\sin^{-1} x) \cdot \frac{d}{dx}\sin^{-1} x = 1 \\
&\implies \frac{d}{dx}\sin^{-1} x = \frac{1}{\cos(\sin^{-1} x)}
\end{aligned}
```

Let $`\theta = \sin^{-1} x`$, so $`\sin \theta = x = \frac{x}{1}`$. From a right triangle with opposite side $`x`$ and hypotenuse $`1`$, the adjacent side is $`\sqrt{1 - x^2}`$, so $`\cos \theta = \sqrt{1 - x^2}`$. Thus:

```math
\frac{d}{dx} \sin^{-1} x = \frac{1}{\sqrt{1 - x^2}}, \qquad x \in (-1, 1)
```

Corresponding integral formula:

```math
\int \frac{dx}{\sqrt{1 - x^2}} = \sin^{-1} x + C, \qquad x \in (-1, 1)
```

![The graphs of arcsine on the interval from minus 1 to 1 and of arctangent with its horizontal asymptotes at plus and minus pi over 2.](../../figures/c2-arctan.svg)

*Figure. Two inverse trigonometric graphs. arcsin lives only on [−1, 1] and its slope 1/√(1 − x²) blows up at the ends; arctan is defined everywhere and levels off at ±π/2, its slope 1/(1 + x²) dying away.*

---

### The Arc Cosine ($`\cos^{-1} x = \arccos x`$)

Restrict $`\cos x`$ to $`[0, \pi]`$. Then $`\cos^{-1} x`$ has domain $`[-1, 1]`$ and range $`[0, \pi]`$. Differentiating $`\cos(\cos^{-1} x) = x`$ and using a right triangle with $`\cos \theta = x`$ gives $`\sin \theta = \sqrt{1 - x^2}`$:

```math
\frac{d}{dx} \cos^{-1} x = -\frac{1}{\sqrt{1 - x^2}}, \qquad x \in (-1, 1)
```

```math
\int \frac{dx}{\sqrt{1 - x^2}} = -\cos^{-1} x + C, \qquad x \in (-1, 1)
```

*(Since this is essentially the same integral as the arc sine formula, you only need to remember the arc sine one.)*

---

### The Arc Tangent ($`\tan^{-1} x = \arctan x`$)

Restrict $`\tan x`$ to $`\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)`$. Then $`\tan^{-1} x`$ has domain $`(-\infty, \infty)`$ and range $`\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)`$.

Differentiating $`\tan(\tan^{-1} x) = x`$ gives $`\sec^2(\tan^{-1} x) \cdot \frac{d}{dx}\tan^{-1} x = 1`$. Letting $`\theta = \tan^{-1} x`$ ($`\tan \theta = x/1`$), the hypotenuse is $`\sqrt{x^2 + 1}`$, so $`\sec \theta = \sqrt{x^2 + 1}`$ and $`\sec^2 \theta = x^2 + 1`$:

```math
\frac{d}{dx} \tan^{-1} x = \frac{1}{x^2 + 1}, \qquad x \in (-\infty, \infty)
```

```math
\int \frac{dx}{x^2 + 1} = \tan^{-1} x + C, \qquad x \in (-\infty, \infty)
```

---

### The Arc Cotangent ($`\cot^{-1} x = \operatorname{arccot} x`$)

Restrict $`\cot x`$ to $`(0, \pi)`$. Then $`\cot^{-1} x`$ has domain $`(-\infty, \infty)`$ and range $`(0, \pi)`$:

```math
\frac{d}{dx} \cot^{-1} x = -\frac{1}{x^2 + 1}, \qquad x \in (-\infty, \infty)
```

---

### The Arc Secant ($`\sec^{-1} x = \operatorname{arcsec} x`$)

Restrict $`\sec x`$ to $`\left[0, \frac{\pi}{2}\right) \cup \left(\frac{\pi}{2}, \pi\right]`$. Then $`\sec^{-1} x`$ has domain $`\{x : |x| \ge 1\}`$.

Differentiating $`\sec(\sec^{-1} x) = x`$ yields:

```math
\frac{d}{dx} \sec^{-1} x = \frac{1}{x \tan(\sec^{-1} x)}
```

With $`\theta = \sec^{-1} x`$, $`\tan \theta = \pm\sqrt{x^2 - 1}`$. Because the graph of $`\sec^{-1} x`$ has positive slope everywhere on its domain, we use $`|x|`$ to keep the derivative positive:

```math
\frac{d}{dx} \sec^{-1} x = \frac{1}{|x|\sqrt{x^2 - 1}}, \qquad |x| \gt 1
```

```math
\int \frac{dx}{x\sqrt{x^2 - 1}} = \sec^{-1}|x| + C, \qquad |x| \gt 1
```

---

### The Arc Cosecant ($`\csc^{-1} x = \operatorname{arccsc} x`$)

Restrict $`\csc x`$ to $`\left[-\frac{\pi}{2}, 0\right) \cup \left(0, \frac{\pi}{2}\right]`$. By the same argument (with negative slope everywhere):

```math
\frac{d}{dx} \csc^{-1} x = -\frac{1}{|x|\sqrt{x^2 - 1}}, \qquad |x| \gt 1
```

---

## 2. Summary & Generalized Chain Rule Formulas

For any differentiable function $`u = f(x)`$:

| Function | Derivative Formula | Domain Condition |
|---|---|---|
| $`\sin^{-1} u`$ | $`\dfrac{u'}{\sqrt{1 - u^2}}`$ | $`u \in (-1, 1)`$ |
| $`\cos^{-1} u`$ | $`-\dfrac{u'}{\sqrt{1 - u^2}}`$ | $`u \in (-1, 1)`$ |
| $`\tan^{-1} u`$ | $`\dfrac{u'}{u^2 + 1}`$ | $`u \in (-\infty, \infty)`$ |
| $`\cot^{-1} u`$ | $`-\dfrac{u'}{u^2 + 1}`$ | $`u \in (-\infty, \infty)`$ |
| $`\sec^{-1} u`$ | $`\dfrac{u'}{\vert u\vert \sqrt{u^2 - 1}}`$ | $`\vert u\vert \gt 1`$ |
| $`\csc^{-1} u`$ | $`-\dfrac{u'}{\vert u\vert \sqrt{u^2 - 1}}`$ | $`\vert u\vert \gt 1`$ |

---

## 3. Selected Worked Examples (from Original Lecture Notes)

1. **$`y = \sin^{-1}(2x^3)`$:**

```math
\frac{dy}{dx} = \frac{6x^2}{\sqrt{1 - 4x^6}}
```

2. **$`y = \cos^{-1}(\tan x)`$:**

```math
\frac{dy}{dx} = -\frac{\sec^2 x}{\sqrt{1 - \tan^2 x}}
```

3. **$`h(x) = \tan^{-1}(\tan^{-1} x)`$, find $`h'(1)`$:**

```math
\begin{aligned}
& h'(x) = \frac{1}{(x^2 + 1)\big[(\tan^{-1} x)^2 + 1\big]} \\
&\implies h'(1) = \frac{1}{2\left(\frac{\pi^2}{16} + 1\right)} = \frac{8}{\pi^2 + 16}
\end{aligned}
```

4. **$`f(x) = \cot^{-1}(\tan^{-1}(2x))`$, find $`f'(1/2)`$:**

```math
\begin{aligned}
& f'(x) = -\frac{2}{(4x^2 + 1)\big[(\tan^{-1}(2x))^2 + 1\big]} \\
&\implies f'\!\left(\frac{1}{2}\right) = -\frac{16}{\pi^2 + 16}
\end{aligned}
```

5. **Surprising Identity via Calculus — $`y = \sec^{-1}\!\left(\sqrt{x^2 + 1}\right)`$ for $`x \gt 0`$:**

```math
\begin{aligned}
\frac{dy}{dx} &= \frac{\frac{x}{\sqrt{x^2 + 1}}}{\sqrt{x^2 + 1}\sqrt{(x^2 + 1) - 1}} \\
&= \frac{1}{x^2 + 1} \\
&= \frac{d}{dx}\tan^{-1} x
\end{aligned}
```

Since both functions have the same derivative and agree at $`x = 0`$, $`\sec^{-1}\!\left(\sqrt{x^2 + 1}\right) = \tan^{-1} x`$ for all $`x \gt 0`$.

6. **Proving $`\sin^{-1} x + \cos^{-1} x = \frac{\pi}{2}`$ via Calculus:**

```math
\frac{d}{dx}(\sin^{-1} x + \cos^{-1} x) = \frac{1}{\sqrt{1 - x^2}} - \frac{1}{\sqrt{1 - x^2}} = 0
```

Therefore $`\sin^{-1} x + \cos^{-1} x = C`$. Plugging in $`x = 0`$ gives $`C = 0 + \frac{\pi}{2} = \frac{\pi}{2}`$.

7. **Integral Example — $`\int \frac{\cos x}{\sin^2 x + 1}\,dx`$:**
   Let $`u = \sin x`$, $`du = \cos x\,dx`$:

```math
\int \frac{du}{u^2 + 1} = \tan^{-1}(\sin x) + C
```

8. **Integral Example — $`\int \frac{\sec^2 x}{\sqrt{1 - \tan^2 x}}\,dx`$:**
   Let $`u = \tan x`$, $`du = \sec^2 x\,dx`$:

```math
\int \frac{du}{\sqrt{1 - u^2}} = \sin^{-1}(\tan x) + C
```

9. **Definite Integral Example — $`\int_{\pi/6}^{\pi/3} \frac{\sec^2 x}{\tan x \sqrt{\tan^2 x - 1}}\,dx`$:**
   With $`u = \tan x`$ (limits $`u = 1/\sqrt{3}`$ to $`\sqrt{3}`$):

```math
\left[\sec^{-1} u\right]_{1/\sqrt{3}}^{\sqrt{3}} = \sec^{-1}(\sqrt{3}) - \sec^{-1}\!\left(\frac{1}{\sqrt{3}}\right)
```

*(Note: Since $`1/\sqrt{3} \lt 1`$, the lower limit lies outside the real domain of $`\sec^{-1} u`$; the real-valued definite integral requires the lower limit to be at least $`x = \pi/4`$, where $`u = 1`$.)*
