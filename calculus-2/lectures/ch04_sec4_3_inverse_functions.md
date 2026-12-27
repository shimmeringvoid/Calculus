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

A function that is increasing on its whole domain is automatically one-to-one, because two different inputs can never produce the same output. The same is true of a decreasing function. This gives a practical test that needs no graph: *if $`f'(x) \gt 0`$ throughout an interval (or $`f'(x) \lt 0`$ throughout), then $`f`$ is one-to-one on that interval and has an inverse there.*

A function that fails the horizontal line test can often be rescued by restricting its domain. The squaring function $`f(x) = x^2`$ is not one-to-one, since $`f(3) = f(-3) = 9`$, and nothing can tell which of the two inputs produced the $`9`$. Restricted to $`x \ge 0`$, however, it is increasing, and its inverse there is the familiar square root, $`f^{-1}(x) = \sqrt{x}`$. This is why $`\sqrt{9}`$ means $`3`$ and never $`-3`$: the square root function was *defined* by keeping one half of the parabola and discarding the other. The same device produces the inverse trigonometric functions in Section 4.4.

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

An answer of this kind can always be checked by composing the two functions, in either order. Each must undo the other:

```math
f\big(f^{-1}(x)\big) = 3\left(\frac{x + 5}{3}\right) - 5 = x, \qquad f^{-1}\big(f(x)\big) = \frac{(3x - 5) + 5}{3} = x
```

Domains and ranges trade places as well: the domain of $`f^{-1}`$ is the range of $`f`$, and the range of $`f^{-1}`$ is the domain of $`f`$.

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

In words: *the slope of the inverse is the reciprocal of the slope of the function*, provided the two slopes are taken at corresponding points. All the care that the formula needs lies in that proviso. If $`(a, b)`$ is a point on the graph of $`f`$, then $`(b, a)`$ is the corresponding point on the graph of $`f^{-1}`$, and

```math
\big(f^{-1}\big)'(b) = \frac{1}{f'(a)}
```

The derivative of $`f^{-1}`$ is taken at $`b`$, but the derivative of $`f`$ is taken at $`a = f^{-1}(b)`$, not at $`b`$.

The figure above shows why a reciprocal appears. Reflection across the line $`y = x`$ exchanges horizontal with vertical, so a tangent line that rises $`3`$ units for each unit of run becomes one that rises $`1`$ unit for every $`3`$ of run. Rise and run trade places, and a slope $`m`$ becomes $`\dfrac{1}{m}`$.

Examples 1 and 2 were already instances of the formula. In Example 1, $`3x + 1 = \dfrac{2}{y}`$, so

```math
\frac{dy}{dx} = -\frac{6}{(3x + 1)^2} = -\frac{6y^2}{4} = -\frac{3y^2}{2}
```

which is exactly the reciprocal of $`\dfrac{dx}{dy} = -\dfrac{2}{3y^2}`$. The quotient rule computation of $`\dfrac{dx}{dy}`$ could have been skipped.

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

### Example: Only values are given

Suppose $`f`$ is one-to-one and differentiable, with $`f(2) = 5`$, $`f'(2) = 4`$ and $`f'(5) = 7`$. Find $`\big(f^{-1}\big)'(5)`$.

Since $`f(2) = 5`$, the point $`(2, 5)`$ is on the graph of $`f`$ and $`(5, 2)`$ is on the graph of $`f^{-1}`$. So

```math
\big(f^{-1}\big)'(5) = \frac{1}{f'\big(f^{-1}(5)\big)} = \frac{1}{f'(2)} = \frac{1}{4}
```

The value $`f'(5) = 7`$ plays no part. Using it, and answering $`\frac{1}{7}`$, is the most common mistake made with this formula.

### Example: An inverse with no formula

Let $`f(x) = 2x + \cos x`$. Show that $`f`$ has an inverse, and find $`\big(f^{-1}\big)'(1)`$.

Since $`f'(x) = 2 - \sin x \ge 1`$ for every $`x`$, the function is increasing on the whole real line, so it is one-to-one and has an inverse. The equation $`y = 2x + \cos x`$ cannot be solved for $`x`$ by algebra, so no formula for $`f^{-1}`$ can be written down. The derivative formula does not need one. It needs only the point at which $`f`$ takes the value $`1`$, and by inspection $`f(0) = 0 + \cos 0 = 1`$. So $`f^{-1}(1) = 0`$, and

```math
\big(f^{-1}\big)'(1) = \frac{1}{f'(0)} = \frac{1}{2 - \sin 0} = \frac{1}{2}
```

### Example: The square root, differentiated as an inverse

The function $`f(x) = x^2`$, restricted to $`x \ge 0`$, has the inverse $`f^{-1}(x) = \sqrt{x}`$. Since $`f'(x) = 2x`$, the formula gives

```math
\frac{d}{dx}\sqrt{x} = \frac{1}{f'\big(\sqrt{x}\big)} = \frac{1}{2\sqrt{x}}, \qquad x \gt 0
```

in agreement with the power rule applied to $`x^{1/2}`$. At $`x = 0`$ the formula breaks down, and for the reason seen in Example 4: the parabola has a horizontal tangent at the origin, so its reflection, the graph of the square root, has a vertical tangent there.
