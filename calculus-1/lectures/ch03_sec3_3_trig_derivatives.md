# Chapter 3, Section 3.3: Derivatives of the Trigonometric Functions

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

All six trigonometric functions are built from $`\sin x`$ and $`\cos x`$ via division. Using the fundamental limit $`\lim_{h \to 0}\frac{\sin h}{h} = 1`$ (proved via the Squeeze Theorem in Section 1.3) and $`\lim_{h \to 0}\frac{\cos h - 1}{h} = 0`$, the limit definition yields:

```math
\frac{d}{dx}(\sin x) = \cos x \qquad \text{and} \qquad \frac{d}{dx}(\cos x) = -\sin x
```

Here is how the first of these comes out of the limit definition. By the addition formula $`\sin(x + h) = \sin x\cos h + \cos x\sin h`$,

```math
\frac{\sin(x + h) - \sin x}{h} = \sin x \cdot \frac{\cos h - 1}{h} + \cos x \cdot \frac{\sin h}{h}
```

As $`h \to 0`$ the first fraction tends to $`0`$ and the second to $`1`$, leaving $`\cos x`$. The derivative of the cosine is found in the same way from the addition formula for $`\cos(x + h)`$. Both limits require the angle to be measured in **radians**, and so do all the formulas of this section.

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

A pattern helps in remembering the six. The derivatives of the three "co" functions (cosine, cotangent, cosecant) carry a minus sign, and each is obtained from its partner's formula by exchanging every function with its co-function.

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

### Example: Trigonometric functions with the other rules

The six formulas combine with the Product, Quotient and Chain Rules like any others.

* A product: $`\dfrac{d}{dx}\big[x^2\sin x\big] = 2x\sin x + x^2\cos x`$.

* An inside function: $`\dfrac{d}{dx}\big[\cos(3x)\big] = -3\sin(3x)`$.

* A power of a trigonometric function. Remember that $`\sin^3 x`$ means $`(\sin x)^3`$, so the outside function is the cube:

```math
\frac{d}{dx}\big[\sin^3 x\big] = 3\sin^2 x\cos x
```

* Three layers:

```math
\frac{d}{dx}\big[\tan^2(5x)\big] = 2\tan(5x)\cdot\sec^2(5x)\cdot 5 = 10\tan(5x)\sec^2(5x)
```

### Example: A tangent line to the sine curve

At $`x = \tfrac{\pi}{3}`$ the sine curve has height $`\sin\tfrac{\pi}{3} = \tfrac{\sqrt{3}}{2}`$ and slope $`\cos\tfrac{\pi}{3} = \tfrac{1}{2}`$, so its tangent line there is

```math
y = \frac{\sqrt{3}}{2} + \frac{1}{2}\left(x - \frac{\pi}{3}\right)
```

### Simple harmonic motion

A weight bobbing on a spring has position $`s(t) = A\cos(\omega t)`$. Differentiating twice with the Chain Rule,

```math
v(t) = -A\omega\sin(\omega t), \qquad a(t) = -A\omega^2\cos(\omega t) = -\omega^2\,s(t)
```

The acceleration is proportional to the position and opposite in sign: the farther the weight is from its resting point, the harder it is pulled back. Sines and cosines are the functions whose second derivatives are negative multiples of themselves, and that is why they describe everything that vibrates.
