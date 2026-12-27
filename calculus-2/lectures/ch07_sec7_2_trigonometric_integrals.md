# Chapter 7, Section 7.2: Trigonometric Integrals

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Powers and products of trigonometric functions come up constantly, not least as the result of the substitutions of Section 7.3. They are all integrated with two tools: a substitution, when the integrand contains the derivative of something it is built from, and a trigonometric identity to put it in that form.

## 1. Products of Sines and Cosines: $`\displaystyle \int \sin^m x \cos^n x\,dx`$

### Case A: At Least One Exponent Is Odd

Peel off one factor of the odd-powered function to serve as $`du`$, and convert the remaining even power using $`\sin^2 x + \cos^2 x = 1`$.

* **Example 1 ($`\displaystyle \int \sin^2 x \cos^3 x\,dx`$):** Peel off $`\cos x\,dx`$ and set $`u = \sin x`$:

```math
\int \sin^2 x (1 - \sin^2 x)\cos x\,dx = \frac{\sin^3 x}{3} - \frac{\sin^5 x}{5} + C
```

* **Example 2 ($`\displaystyle \int \sin^5 x \cos^4 x\,dx`$):** Peel off $`\sin x\,dx`$ and set $`u = \cos x`$:

```math
-\int (1 - u^2)^2 u^4\,du = -\frac{\cos^5 x}{5} + \frac{2\cos^7 x}{7} - \frac{\cos^9 x}{9} + C
```

* **Example 3 ($`\displaystyle \int \sin^3 x \cos^3 x\,dx`$):** $`\dfrac{\sin^4 x}{4} - \dfrac{\sin^6 x}{6} + C`$.

* **Example 4 ($`\displaystyle \int \cos^5 x\,dx`$):** $`\sin x - \dfrac{2\sin^3 x}{3} + \dfrac{\sin^5 x}{5} + C`$.

* **Example 5 ($`\displaystyle \int \frac{\sin^3(\ln x)}{x}\,dx`$):** Substitute $`u = \ln x \implies -\cos(\ln x) + \dfrac{\cos^3(\ln x)}{3} + C`$.

The method works because the factor peeled off is exactly the $`du`$ that the substitution needs, and what remains is an *even* power of the same function, which the Pythagorean identity converts into a polynomial in the other. For Example 4, the details are

```math
\begin{aligned}
\int \cos^5 x\,dx &= \int \big(1 - \sin^2 x\big)^2\cos x\,dx \\
&= \int \big(1 - 2u^2 + u^4\big)\,du = u - \frac{2u^3}{3} + \frac{u^5}{5} + C
\end{aligned}
```

with $`u = \sin x`$.

When both exponents are odd, as in Example 3, either function may be peeled. Peeling a cosine gives $`\dfrac{\sin^4 x}{4} - \dfrac{\sin^6 x}{6} + C`$, and peeling a sine gives $`-\dfrac{\cos^4 x}{4} + \dfrac{\cos^6 x}{6} + C`$. The two answers look different, but they differ only by the constant $`\tfrac{1}{12}`$, as substituting $`\cos^2 x = 1 - \sin^2 x`$ shows. Two correct antiderivatives of the same function need not look alike.

### Case B: Both Exponents Are Even

Repeatedly apply the half-angle (power-reducing) identities:

```math
\cos^2 x = \frac{1 + \cos(2x)}{2}, \qquad \sin^2 x = \frac{1 - \cos(2x)}{2}
```

* **Example 6 & 7:**

```math
\int \cos^2 x\,dx = \frac{x}{2} + \frac{\sin 2x}{4} + C, \qquad \int \sin^2 x\,dx = \frac{x}{2} - \frac{\sin 2x}{4} + C
```

* **Example 8 ($`\displaystyle \int \sin^4 x\,dx`$):** Applying the identity twice yields:

```math
\int \sin^4 x\,dx = \frac{12x - 8\sin 2x + \sin 4x}{32} + C
```

* **Example 9 ($`\displaystyle \int (\sin x \cos x)^4\,dx`$):**

```math
\int \sin^4 x \cos^4 x\,dx = \frac{3x}{128} - \frac{\sin 4x}{128} + \frac{\sin 8x}{1024} + C
```

The half-angle identities are the double-angle formula $`\cos 2x = \cos^2 x - \sin^2 x`$ rewritten, once with $`\sin^2 x = 1 - \cos^2 x`$ and once with $`\cos^2 x = 1 - \sin^2 x`$. Each use halves the exponent at the price of doubling the angle. In Example 8,

```math
\sin^4 x = \left(\frac{1 - \cos 2x}{2}\right)^2 = \frac{1 - 2\cos 2x + \cos^2 2x}{4} = \frac{3}{8} - \frac{1}{2}\cos 2x + \frac{1}{8}\cos 4x
```

where the identity was used a second time, on $`\cos^2 2x = \dfrac{1 + \cos 4x}{2}`$. Integrating the three terms gives the stated answer. Between $`0`$ and $`\dfrac{\pi}{2}`$ the sine terms vanish and only $`\dfrac{12x}{32}`$ contributes, so $`\displaystyle \int_0^{\pi/2}\sin^4 x\,dx = \frac{3\pi}{16}`$, in agreement with the reduction formula of Section 7.1.

Example 9 begins with $`\sin x\cos x = \tfrac{1}{2}\sin 2x`$, which turns the integrand into $`\tfrac{1}{16}\sin^4 2x`$, and then follows Example 8.

Examples 6 and 7 have a consequence worth remembering: over a whole period, $`\sin^2 x`$ and $`\cos^2 x`$ each average exactly $`\tfrac{1}{2}`$. That is as it should be, since the two functions have the same shape and add up to $`1`$.

---

## 2. Products of Tangents and Secants: $`\displaystyle \int \tan^m x \sec^n x\,dx`$

Recall the foundational integrals and identity $`\tan^2 x + 1 = \sec^2 x`$:

* $`\displaystyle \int \sec x\,dx = \ln|\sec x + \tan x| + C`$, $`\quad \displaystyle \int \csc x\,dx = -\ln|\csc x + \cot x| + C`$

* $`\displaystyle \int \sec^2 x\,dx = \tan x + C`$, $`\quad \displaystyle \int \tan^2 x\,dx = \tan x - x + C`$

### General Strategy

* **If $`n`$ is even:** Save $`\sec^2 x\,dx`$ and substitute $`u = \tan x`$.

  * *Example 14:* $`\displaystyle \int \tan^4 x \sec^4 x\,dx = \int \tan^4 x(\tan^2 x + 1)\sec^2 x\,dx = \frac{\tan^7 x}{7} + \frac{\tan^5 x}{5} + C`$.

* **If $`m`$ is odd:** Save $`\sec x \tan x\,dx`$ and substitute $`u = \sec x`$.

* **Otherwise:** Use tabular integration / IBP to reduce the degree.

  * *Example 10 ($`\displaystyle \int \sec^3 x\,dx`$):* With $`u = \sec x`$, $`dv = \sec^2 x\,dx`$:

    $`\displaystyle \int \sec^3 x\,dx = \frac{\sec x\tan x + \ln|\sec x + \tan x|}{2} + C`$

  * *Example 15 ($`\displaystyle \int \tan^2 x \sec^3 x\,dx`$):* Combining tabular integration with Example 10:

    $`\displaystyle \int \tan^2 x \sec^3 x\,dx = \frac{\tan x \sec^3 x}{4} - \frac{\tan x \sec x + \ln|\sec x + \tan x|}{8} + C`$

The strategies rest on two facts: the derivative of $`\tan x`$ is $`\sec^2 x`$, and the derivative of $`\sec x`$ is $`\sec x\tan x`$. Whichever of these can be set aside as $`du`$ decides the substitution, and the identity $`\tan^2 x + 1 = \sec^2 x`$ converts what is left. The same identity gives the last of the foundational integrals at once: $`\int \tan^2 x\,dx = \int (\sec^2 x - 1)\,dx = \tan x - x + C`$.

### Example: An odd power of the tangent

```math
\begin{aligned}
\int \tan^3 x\sec x\,dx &= \int \big(\sec^2 x - 1\big)\,\sec x\tan x\,dx \\
&= \int \big(u^2 - 1\big)\,du = \frac{\sec^3 x}{3} - \sec x + C
\end{aligned}
```

with $`u = \sec x`$. One factor $`\sec x\tan x`$ was saved as $`du`$, and the remaining even power of the tangent was written in terms of the secant.

### Example: Where the formula for $`\int \sec^3 x\,dx`$ comes from

With $`u = \sec x`$ and $`dv = \sec^2 x\,dx`$, so that $`du = \sec x\tan x\,dx`$ and $`v = \tan x`$,

```math
\begin{aligned}
I = \int \sec^3 x\,dx &= \sec x\tan x - \int \sec x\tan^2 x\,dx \\
&= \sec x\tan x - \int \sec x\,\big(\sec^2 x - 1\big)\,dx \\
&= \sec x\tan x - I + \int \sec x\,dx
\end{aligned}
```

The original integral has reappeared, exactly as in the cyclic examples of Section 7.1. Solving, $`2I = \sec x\tan x + \ln|\sec x + \tan x|`$, which is Example 10.

---

## 3. Product-to-Sum & Fourier Orthogonality Integrals

Using the product-to-sum identities:

```math
\sin(mx)\cos(nx) = \frac{\sin[(m+n)x] + \sin[(m-n)x]}{2}
```

```math
\sin(mx)\sin(nx) = \frac{-\cos[(m+n)x] + \cos[(m-n)x]}{2}
```

```math
\cos(mx)\cos(nx) = \frac{\cos[(m+n)x] + \cos[(m-n)x]}{2}
```

These come from adding and subtracting the addition formulas. For instance, $`\sin(A + B) + \sin(A - B) = 2\sin A\cos B`$, which is the first identity with $`A = mx`$ and $`B = nx`$. Their use is to turn a product, which cannot be integrated directly, into a sum, which can:

```math
\int \sin 5x\cos 3x\,dx = \frac{1}{2}\int \big(\sin 8x + \sin 2x\big)\,dx = -\frac{\cos 8x}{16} - \frac{\cos 2x}{4} + C
```

Example 12 of Section 7.1 can be redone this way. Since $`\sin 2x\cos 3x = \tfrac{1}{2}(\sin 5x - \sin x)`$,

```math
\int_0^{\pi/12} \sin 2x\cos 3x\,dx = \left[-\frac{\cos 5x}{10} + \frac{\cos x}{2}\right]_0^{\pi/12} = \frac{3\sqrt{2} + 2\sqrt{6} - 8}{20}
```

the same value as before, with much less work.

For positive integers $`m, n`$:

* Over $`[0, 2\pi]`$, $`\int_0^{2\pi} \sin(mx)\cos(nx)\,dx = 0`$ for **all** $`m, n`$.

* For $`m \neq n`$, $`\int_0^{2\pi} \sin(mx)\sin(nx)\,dx = 0`$ and $`\int_0^{2\pi} \cos(mx)\cos(nx)\,dx = 0`$.

* For $`m = n`$, $`\int_0^{2\pi} \sin^2(mx)\,dx = \int_0^{2\pi} \cos^2(mx)\,dx = \pi \gt 0`$.

These orthogonality relations are the foundation of **Fourier Analysis** in physics, signal processing, and computer science.

Here is why the relations hold. For $`m \ne n`$, the second identity gives

```math
\int_0^{2\pi} \sin(mx)\sin(nx)\,dx = \frac{1}{2}\left[\frac{\sin[(m-n)x]}{m - n} - \frac{\sin[(m+n)x]}{m + n}\right]_0^{2\pi} = 0
```

because the sine of every whole multiple of $`2\pi`$ is zero. When $`m = n`$ the term $`\cos[(m-n)x]`$ is the constant $`1`$, and it alone survives: $`\int_0^{2\pi}\sin^2(mx)\,dx = \tfrac{1}{2}\cdot 2\pi = \pi`$.

The use of this is remarkable. Suppose a signal is a mixture of pure tones, $`f(x) = b_1\sin x + b_2\sin 2x + b_3\sin 3x + \cdots`$. To find out how much of the tone $`\sin 3x`$ it contains, multiply by $`\sin 3x`$ and integrate from $`0`$ to $`2\pi`$. Every other tone integrates to zero, and what is left is $`\pi b_3`$. The integral acts as a filter that picks out one frequency.
