# Chapter 4, Section 4.3: Inverse Functions and Their Derivatives

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

In this unit you’ll review inverse functions, how to find them, and how the graphs of functions and their inverses are related geometrically. Not all functions can be “undone,” but when they can be, the inverse function undoes whatever the function did. **If the function ties a knot, then the inverse function unties the knot.** Then we’ll apply the chain rule to find the derivatives of inverse functions.

## 1. Inverse Functions

First, let $`f`$ be the finite function:

```math
f = \{ (1,2),\ (2,4),\ (3,6),\ (4,1),\ (5,3),\ (6,5) \}
```

Since the inverse function $`f^{-1}`$ undoes what $`f`$ did, it’s easy to find the arrow diagram for $`f^{-1}`$: just reverse the arrows that clean up the mess $`f`$ created:

* $`f`$ sends $`1`$ to $`2`$, so $`f^{-1}`$ sends $`2`$ back to $`1`$.

* $`f`$ sends $`2`$ to $`4`$, so $`f^{-1}`$ sends $`4`$ back to $`2`$, and so on.

Thus:

```math
f^{-1} = \{ (2,1),\ (4,2),\ (6,3),\ (1,4),\ (3,5),\ (5,6) \}
```

Notice that the points in $`f^{-1}`$ are simply the points in $`f`$ with all their $`xy`$-coordinates switched.

> **Important Concept:** Switching the $`xy`$-coordinates of any point reflects that point across the diagonal line $`y = x`$. Therefore, the graph of $`f^{-1}`$ is the reflection of the graph of $`f`$ across the line $`y = x`$.

Our simple example worked because $`f`$ not only passes the **vertical line test** (every function does), it also passes the **horizontal line test** (horizontal lines cross the graph in at most one place). Such a function is called **one-to-one**: each input is paired with a unique output, and each output comes from a unique input.

> **Important Warning:** The inverse of a function is **not** its reciprocal in general:
>
> ```math
> f^{-1}(x) \neq \frac{1}{f(x)}
> ```
>
> The notation is unfortunately ambiguous, but whenever you see $`f^{-1}(x)`$ in calculus, it means the inverse function, not the reciprocal.

### Finding an Inverse Algebraically

For a function defined by an equation, switch $`x`$ and $`y`$ and solve for $`y`$. For example, for $`f(x) = 3x - 5`$:

```math
y = 3x - 5 \implies x = 3y - 5 \implies y = \frac{x + 5}{3}
```

So $`f^{-1}(x) = \frac{x + 5}{3}`$.

*(Note: You can also do this in the reverse order—first solve for $`x`$ as a function of $`y`$, and then switch $`x`$ and $`y`$ if desired.)*

![A one-to-one function and its inverse, mirror images of each other in the line y = x.](../../figures/c2-inverse-reflection.svg)

*Figure. Swapping the coordinates of every point reflects a graph across the line y = x. That is all an inverse function is: (2, 3) on f becomes (3, 2) on f⁻¹.*

---

## 2. Worked Examples (Algebraic Inverses & Derivatives)

### Example 1

Let $`y = f(x) = \frac{2}{3x + 1}`$. Find $`\frac{dy}{dx}`$ in terms of $`x`$ and $`\frac{dx}{dy}`$ in terms of $`y`$.

**Solution:**
Writing $`y = 2(3x + 1)^{-1}`$ and differentiating with respect to $`x`$:

```math
\frac{dy}{dx} = -2(3x + 1)^{-2} \cdot 3 = -\frac{6}{(3x + 1)^2} = f'(x)
```

Solving for $`x`$ as a function of $`y`$:

```math
\begin{aligned}
& y = \frac{2}{3x + 1} \\
&\implies y(3x + 1) = 2 \\
&\implies 3xy + y = 2 \\
&\implies x = \frac{2 - y}{3y} = f^{-1}(y)
\end{aligned}
```

Differentiating with respect to $`y`$ using the quotient rule:

```math
\begin{aligned}
\frac{dx}{dy} &= \frac{(3y)(-1) - (2 - y)(3)}{(3y)^2} \\
&= \frac{-3y - 6 + 3y}{9y^2} \\
&= -\frac{2}{3y^2} \\
&= \frac{d}{dy} f^{-1}(y)
\end{aligned}
```

*(Notice that $`f^{-1}(y) = \frac{2 - y}{3y}`$ defines the exact same inverse function as $`f^{-1}(x) = \frac{2 - x}{3x}`$.)*

### Example 2

Let $`y = f(x) = \frac{ax + b}{cx + d}`$ and $`x = f^{-1}(y)`$. Find $`\frac{dy}{dx}`$ in terms of $`x`$ and $`\frac{dx}{dy}`$ in terms of $`y`$.

**Solution:**
Using the quotient rule:

```math
\frac{dy}{dx} = \frac{(cx + d)(a) - (ax + b)(c)}{(cx + d)^2} = \frac{ad - bc}{(cx + d)^2}
```

Solving for $`x`$ in terms of $`y`$:

```math
\begin{aligned}
& y(cx + d) = ax + b \\
&\implies (cy - a)x = b - dy \\
&\implies x = \frac{b - dy}{cy - a} = f^{-1}(y)
\end{aligned}
```

Differentiating with respect to $`y`$:

```math
\frac{dx}{dy} = \frac{(cy - a)(-d) - (b - dy)(c)}{(cy - a)^2} = \frac{ad - bc}{(cy - a)^2}
```

---

## 3. The Derivative of an Inverse Function

To find $`\frac{d}{dx}\big[f^{-1}(x)\big]`$, begin with the defining identity that $`f`$ undoes $`f^{-1}`$:

```math
f\big(f^{-1}(x)\big) = x
```

Differentiate both sides with respect to $`x`$ using the Chain Rule:

```math
f'\big(f^{-1}(x)\big) \cdot \frac{d}{dx} f^{-1}(x) = 1
```

Solving for $`\frac{d}{dx} f^{-1}(x)`$ gives the **Inverse Function Derivative Formula**:

```math
\frac{d}{dx} f^{-1}(x) = \frac{1}{f'\big(f^{-1}(x)\big)}
```

In Leibniz notation, letting $`y = f(x)`$ and $`x = f^{-1}(y)`$:

```math
\frac{dx}{dy} = \frac{1}{\frac{dy}{dx}}
```

### Example 3

Let $`y = \tan x`$. Find $`\frac{dx}{dy}`$ at $`x = \frac{\pi}{4}`$.

**Solution:**
At $`x = \frac{\pi}{4}`$, $`y = \tan(\pi/4) = 1`$. Since $`\left.\frac{dy}{dx}\right|_{x=\pi/4} = \sec^2(\pi/4) = (\sqrt{2})^2 = 2`$, we have:

```math
\left.\frac{dx}{dy}\right|_{y=1} = \frac{1}{\left.\frac{dy}{dx}\right|_{x=\pi/4}} = \frac{1}{2}
```

### Example 4

Let $`y = x - \sin x`$. Find $`\frac{dx}{dy}`$ at $`x = 0`$.

**Solution:**
At $`x = 0`$, $`y = 0`$, and $`\left.\frac{dy}{dx}\right|_{x=0} = 1 - \cos(0) = 0`$. The reciprocal of $`0`$ is **undefined**. Geometrically, wherever $`y = f(x)`$ has a **horizontal tangent line**, its inverse $`y = f^{-1}(x)`$ has a **vertical tangent line**, so the derivative of the inverse does not exist there.
