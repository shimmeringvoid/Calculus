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

For example, $`\sin^{-1}\!\left(\tfrac{1}{2}\right) = \tfrac{\pi}{6}`$ and $`\sin^{-1}(-1) = -\tfrac{\pi}{2}`$. Infinitely many other angles have these same sines, but only one of them lies in the chosen interval. The interval is not an arbitrary choice: it is the longest stretch through the origin on which the sine never repeats a value, and on it the sine takes each value from $`-1`$ to $`1`$ exactly once.

A word about the notation. In $`\sin^2 x`$ the exponent means a power, $`(\sin x)^2`$. In $`\sin^{-1} x`$ it does not: $`\sin^{-1} x`$ is the inverse function, while the reciprocal $`\dfrac{1}{\sin x}`$ is written $`(\sin x)^{-1}`$ or $`\csc x`$. The name $`\arcsin x`$ avoids the ambiguity, and both notations are in common use.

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

The triangle is drawn for $`0 \lt x \lt 1`$, but the result holds for negative $`x`$ as well. The angle $`\theta = \sin^{-1} x`$ always lies between $`-\frac{\pi}{2}`$ and $`\frac{\pi}{2}`$, where the cosine is never negative, so $`\cos\theta = +\sqrt{1 - \sin^2\theta} = \sqrt{1 - x^2}`$, with the positive root in every case.

The endpoints $`x = \pm 1`$ are excluded because the formula would divide by zero there. The sine curve has horizontal tangents at $`\pm\frac{\pi}{2}`$, so its reflection, the graph of the arc sine, has vertical tangents at its two ends (compare Example 4 of Section 4.3).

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

Values of the arc cosine are angles between $`0`$ and $`\pi`$. For instance $`\cos^{-1}\!\left(-\tfrac{1}{2}\right) = \tfrac{2\pi}{3}`$, an angle in the second quadrant.

The derivatives of the arc sine and the arc cosine are negatives of each other for a geometric reason. The two acute angles of a right triangle add up to $`\frac{\pi}{2}`$, and the sine of one is the cosine of the other, so $`\sin^{-1} x + \cos^{-1} x = \frac{\pi}{2}`$. (The worked examples below prove this by calculus.) As $`x`$ increases, whatever the one angle gains the other loses.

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

The arc tangent is the most useful of the six, for two reasons. It is defined for every real number, and its derivative $`\dfrac{1}{x^2 + 1}`$ contains no square root: here is a transcendental function whose derivative is a simple rational function. That is why arc tangents turn up whenever rational functions are integrated (Section 7.4).

As $`x \to \infty`$ the angle $`\tan^{-1} x`$ approaches $`\frac{\pi}{2}`$ without ever reaching it, and as $`x \to -\infty`$ it approaches $`-\frac{\pi}{2}`$. These are the two horizontal asymptotes in the figure above. The integral formula gives at once

```math
\int_0^1 \frac{dx}{x^2 + 1} = \tan^{-1}(1) - \tan^{-1}(0) = \frac{\pi}{4}
```

so the area under this curve, which has no visible connection with circles, is a quarter of $`\pi`$.

---

### The Arc Cotangent ($`\cot^{-1} x = \operatorname{arccot} x`$)

Restrict $`\cot x`$ to $`(0, \pi)`$. Then $`\cot^{-1} x`$ has domain $`(-\infty, \infty)`$ and range $`(0, \pi)`$:

```math
\frac{d}{dx} \cot^{-1} x = -\frac{1}{x^2 + 1}, \qquad x \in (-\infty, \infty)
```

As with the sine and cosine, the two angles are complementary: $`\tan^{-1} x + \cot^{-1} x = \frac{\pi}{2}`$ for every $`x`$, which accounts for the minus sign.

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

The absolute value deserves a closer look. For $`x \gt 1`$ the angle $`\theta = \sec^{-1} x`$ lies in the first quadrant, where the tangent is positive, so $`x\tan\theta = x\sqrt{x^2 - 1}`$. For $`x \lt -1`$ the angle lies in the second quadrant, where the tangent is negative, and $`x\tan\theta = (-|x|)\big(-\sqrt{x^2 - 1}\big) = |x|\sqrt{x^2 - 1}`$. The two cases are covered together by writing $`|x|`$.

---

### The Arc Cosecant ($`\csc^{-1} x = \operatorname{arccsc} x`$)

Restrict $`\csc x`$ to $`\left[-\frac{\pi}{2}, 0\right) \cup \left(0, \frac{\pi}{2}\right]`$. By the same argument (with negative slope everywhere):

```math
\frac{d}{dx} \csc^{-1} x = -\frac{1}{|x|\sqrt{x^2 - 1}}, \qquad |x| \gt 1
```

The six functions thus fall into three pairs, each function with its "co" partner, and the two derivatives within a pair differ only in sign.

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

Only three of the six are needed for integration, since the other three give the same integrals with the opposite sign. With a constant $`a \gt 0`$ in place of $`1`$, the three integral formulas take the forms that occur most often in practice:

```math
\begin{aligned}
\int \frac{dx}{\sqrt{a^2 - x^2}} &= \sin^{-1}\frac{x}{a} + C \\
\int \frac{dx}{a^2 + x^2} &= \frac{1}{a}\tan^{-1}\frac{x}{a} + C \\
\int \frac{dx}{x\sqrt{x^2 - a^2}} &= \frac{1}{a}\sec^{-1}\left|\frac{x}{a}\right| + C
\end{aligned}
```

Notice the factor $`\frac{1}{a}`$ in the second and third formulas, and its absence from the first. Each formula is confirmed by differentiating its right-hand side with the table above.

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

Examples 5 and 6 rest on one principle: *two functions with the same derivative on an interval differ by a constant there*, and the constant is found by evaluating both functions at a single convenient point. The words "on an interval" matter, as one of the examples below shows.

### Example: A product

```math
\frac{d}{dx}\Big[x\sin^{-1} x + \sqrt{1 - x^2}\Big] = \sin^{-1} x + \frac{x}{\sqrt{1 - x^2}} - \frac{x}{\sqrt{1 - x^2}} = \sin^{-1} x
```

The first two terms come from the Product Rule and the third from the Chain Rule. The result says that $`x\sin^{-1} x + \sqrt{1 - x^2}`$ is an antiderivative of $`\sin^{-1} x`$. The systematic way of discovering antiderivatives like this one is integration by parts (Section 7.1).

### Example: A zero derivative, and a function that is not constant

Let $`g(x) = \tan^{-1} x + \tan^{-1}\dfrac{1}{x}`$ for $`x \ne 0`$. Then

```math
g'(x) = \frac{1}{x^2 + 1} + \frac{1}{\left(\frac{1}{x}\right)^2 + 1}\cdot\left(-\frac{1}{x^2}\right) = \frac{1}{x^2 + 1} - \frac{1}{1 + x^2} = 0
```

So $`g`$ is constant on the interval $`(0, \infty)`$, and the constant is $`g(1) = \frac{\pi}{4} + \frac{\pi}{4} = \frac{\pi}{2}`$. It is also constant on $`(-\infty, 0)`$, but there the constant is $`g(-1) = -\frac{\pi}{2}`$. The derivative is zero everywhere on the domain and yet the function takes two different values, because the domain consists of two separate intervals. On each interval alone the principle holds.

### Example: Integrals that produce inverse trigonometric functions

With $`a = 3`$ in the arc tangent formula:

```math
\int \frac{dx}{x^2 + 9} = \frac{1}{3}\tan^{-1}\frac{x}{3} + C
```

A definite integral with the arc sine:

```math
\int_0^{1/2} \frac{dx}{\sqrt{1 - x^2}} = \sin^{-1}\frac{1}{2} - \sin^{-1} 0 = \frac{\pi}{6}
```

When the denominator is a quadratic with no real roots, complete the square first. Since $`x^2 + 2x + 5 = (x + 1)^2 + 4`$, the substitution $`u = x + 1`$ gives

```math
\int \frac{dx}{x^2 + 2x + 5} = \int \frac{du}{u^2 + 4} = \frac{1}{2}\tan^{-1}\frac{x + 1}{2} + C
```

### Example: Tracking a rocket

A camera stands $`100`$ meters from a launch pad and follows a rocket that rises straight up. How fast must the camera tilt at the moment when the rocket is $`100`$ meters high and climbing at $`50`$ meters per second?

If $`h`$ is the height of the rocket and $`\theta`$ the angle of elevation of the camera, then $`\tan\theta = \dfrac{h}{100}`$, so $`\theta = \tan^{-1}\dfrac{h}{100}`$. Differentiating with respect to time,

```math
\frac{d\theta}{dt} = \frac{1}{\left(\frac{h}{100}\right)^2 + 1}\cdot\frac{1}{100}\cdot\frac{dh}{dt}
```

At the moment in question $`h = 100`$ and $`\dfrac{dh}{dt} = 50`$, so

```math
\frac{d\theta}{dt} = \frac{1}{2}\cdot\frac{1}{100}\cdot 50 = \frac{1}{4} \text{ radian per second}
```

or about $`14`$ degrees per second. The arc tangent turned a relation between a length and an angle into a formula for the angle, which could then be differentiated directly.
