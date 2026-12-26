# Chapter 7, Section 7.2: Trigonometric Integrals

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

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

For positive integers $`m, n`$:

* Over $`[0, 2\pi]`$, $`\int_0^{2\pi} \sin(mx)\cos(nx)\,dx = 0`$ for **all** $`m, n`$.

* For $`m \neq n`$, $`\int_0^{2\pi} \sin(mx)\sin(nx)\,dx = 0`$ and $`\int_0^{2\pi} \cos(mx)\cos(nx)\,dx = 0`$.

* For $`m = n`$, $`\int_0^{2\pi} \sin^2(mx)\,dx = \int_0^{2\pi} \cos^2(mx)\,dx = \pi \gt 0`$.

These orthogonality relations are the foundation of **Fourier Analysis** in physics, signal processing, and computer science.
