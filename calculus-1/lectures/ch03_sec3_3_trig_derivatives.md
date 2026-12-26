# Chapter 3, Section 3.3: Derivatives of the Trigonometric Functions

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

All six trigonometric functions are built from $`\sin x`$ and $`\cos x`$ via division. Using the fundamental limit $`\lim_{h \to 0}\frac{\sin h}{h} = 1`$ (proved via the Squeeze Theorem in Section 1.3) and $`\lim_{h \to 0}\frac{\cos h - 1}{h} = 0`$, the limit definition yields:

```math
\frac{d}{dx}(\sin x) = \cos x \qquad \text{and} \qquad \frac{d}{dx}(\cos x) = -\sin x
```

## 1. Deriving the Remaining Four via the Quotient Rule

* **Tangent:**

```math
\begin{aligned}
\frac{d}{dx}(\tan x) &= \frac{d}{dx}\left(\frac{\sin x}{\cos x}\right) \\
&= \frac{\cos x(\cos x) - \sin x(-\sin x)}{\cos^2 x} \\
&= \frac{\cos^2 x + \sin^2 x}{\cos^2 x} \\
&= \frac{1}{\cos^2 x} \\
&= \sec^2 x
\end{aligned}
```

* **Secant:**

```math
\begin{aligned}
\frac{d}{dx}(\sec x) &= \frac{d}{dx}\big[(\cos x)^{-1}\big] \\
&= -(\cos x)^{-2}(-\sin x) \\
&= \frac{1}{\cos x}\cdot\frac{\sin x}{\cos x} \\
&= \sec x\tan x
\end{aligned}
```

* **Cotangent & Cosecant** *(by the same method)*:

```math
\frac{d}{dx}(\cot x) = -\csc^2 x, \qquad \frac{d}{dx}(\csc x) = -\csc x\cot x
```

---

## 2. Summary Table & Chain Rule Examples

| Function | Derivative | Chain Rule Form ($`u = g(x)`$) |
| :-: | :-: | :-: |
| $`\sin x`$ | $`\cos x`$ | $`\cos(u)\cdot u'`$ |
| $`\cos x`$ | $`-\sin x`$ | $`-\sin(u)\cdot u'`$ |
| $`\tan x`$ | $`\sec^2 x`$ | $`\sec^2(u)\cdot u'`$ |
| $`\cot x`$ | $`-\csc^2 x`$ | $`-\csc^2(u)\cdot u'`$ |
| $`\sec x`$ | $`\sec x\tan x`$ | $`\sec(u)\tan(u)\cdot u'`$ |
| $`\csc x`$ | $`-\csc x\cot x`$ | $`-\csc(u)\cot(u)\cdot u'`$ |

* **Example (Secant + Chain Rule):** Differentiate $`\sec(x^3)`$. Defining $`h(u) = \sec u\tan u`$, we get:

```math
\frac{d}{dx}\big[\sec(x^3)\big] = \sec(x^3)\tan(x^3) \cdot 3x^2 = 3x^2\sec(x^3)\tan(x^3)
```

![The graphs of sine and cosine with short tangent segments on the sine curve at 0, pi over 2 and pi.](../../figures/c1-sine-cosine.svg)

*Figure. At every x the slope of the sine curve is the height of the cosine curve: steepest (slope 1) at 0, flat at π/2, steepest downhill (slope −1) at π.*
