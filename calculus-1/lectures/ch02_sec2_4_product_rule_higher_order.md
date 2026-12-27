# Chapter 2, Section 2.4: The Product Rule & Higher-Order Derivatives

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## Part I: The Product Rule

The derivative of a product is **not** the product of the derivatives! Instead:

```math
\frac{d}{dx}\big[f(x)\,g(x)\big] = f'(x)\,g(x) + f(x)\,g'(x)
```

Writing $`u = f(x)`$ and $`v = g(x)`$, this reads compactly as $`(uv)' = u'v + uv'`$, or in differential form:

```math
d(uv) = v\,du + u\,dv
```

### Geometric (Infinitesimal Area) Intuition

Picture a rectangle with sides $`u`$ and $`v`$ (area $`uv`$). Increasing $`u`$ by a tiny $`du`$ and $`v`$ by a tiny $`dv`$ adds three pieces to the border:

* a strip of area $`v\,du`$,

* a strip of area $`u\,dv`$, and

* a tiny corner square of area $`du\,dv`$.

Because $`du`$ and $`dv`$ are infinitesimally small (think one-millionth times one-millionth), the corner $`du\,dv`$ vanishes in the limit, leaving $`d(uv) = v\,du + u\,dv`$.

### Rigorous Limit Proof

Add and subtract $`f(x + h)g(x)`$ in the numerator of the difference quotient:

```math
\frac{f(x + h)g(x + h) - f(x)g(x)}{h} = f(x + h)\frac{g(x + h) - g(x)}{h} + g(x)\frac{f(x + h) - f(x)}{h}
```

Taking $`\lim_{h \to 0}`$ (using continuity of $`f`$ so $`f(x + h) \to f(x)`$) gives $`f(x)g'(x) + g(x)f'(x)`$. $`\blacksquare`$

### Worked Examples

1. **Direct Product Rule:** For $`h(x) = (x^2 + 3x - 1)(2x^3 - x + 5)`$:

```math
h'(x) = (2x + 3)(2x^3 - x + 5) + (x^2 + 3x - 1)(6x^2 - 1)
```

2. **Evaluating at a Point:** Given $`f(a) = 2,\ f'(a) = -3,\ g(a) = 5,\ g'(a) = 4`$:

```math
\begin{aligned}
\left.\frac{d}{dx}\big[f(x)g(x)\big]\right|_{x=a} &= f'(a)g(a) + f(a)g'(a) \\
&= (-3)(5) + (2)(4) \\
&= -7
\end{aligned}
```

The first example can be checked the long way: multiplying out $`h(x)`$ gives a polynomial of degree five, and differentiating it term by term agrees with the answer above once that is expanded. The Product Rule saves the work, and it handles products that cannot be multiplied out at all.

The most common error is the one warned against at the top of this section. For $`f(x) = x^2`$ and $`g(x) = x^3`$ the product is $`x^5`$, with derivative $`5x^4`$. The product of the derivatives, $`(2x)(3x^2) = 6x^3`$, is not even of the right degree, while the Product Rule gives $`(2x)(x^3) + (x^2)(3x^2) = 5x^4`$, as it must.

### Example: A product of three factors

For three factors the rule extends in the natural way: differentiate one factor at a time, and add.

```math
(uvw)' = u'vw + uv'w + uvw'
```

This follows by applying the Product Rule twice, first to the two factors $`uv`$ and $`w`$. For instance,

```math
\frac{d}{dx}\Big[x\,(x + 1)(x + 2)\Big] = (x + 1)(x + 2) + x(x + 2) + x(x + 1) = 3x^2 + 6x + 2
```

in agreement with the derivative of the expanded product $`x^3 + 3x^2 + 2x`$.

---

## Part II: Higher-Order Derivatives

Because $`f'(x)`$ is itself a function, we can differentiate it again to get the **second derivative** $`f''(x) = \frac{d^2y}{dx^2}`$, then the third derivative $`f'''(x)`$, and so on indefinitely.

### Example: The First 8 Derivatives of $`y = f(x) = x^7`$

| Order | Prime / Leibniz Notation | Result |
| :-: | :-: | :-: |
| $`0`$ | $`y = f(x)`$ | $`x^7`$ |
| $`1`$ | $`y' = f'(x) = \dfrac{dy}{dx}`$ | $`7x^6`$ |
| $`2`$ | $`y'' = f''(x) = \dfrac{d^2y}{dx^2}`$ | $`42x^5`$ |
| $`3`$ | $`y''' = f'''(x) = \dfrac{d^3y}{dx^3}`$ | $`210x^4`$ |
| $`4`$ | $`f^{(4)}(x) = \dfrac{d^4y}{dx^4}`$ | $`840x^3`$ |
| $`5`$ | $`f^{(5)}(x) = \dfrac{d^5y}{dx^5}`$ | $`2520x^2`$ |
| $`6`$ | $`f^{(6)}(x) = \dfrac{d^6y}{dx^6}`$ | $`5040x`$ |
| $`7`$ | $`f^{(7)}(x) = \dfrac{d^7y}{dx^7}`$ | $`5040 = 7!`$ |
| $`8`$ | $`f^{(8)}(x) = \dfrac{d^8y}{dx^8}`$ | $`0`$ |

In general, differentiating an $`n`$th-degree polynomial $`n`$ times reduces it to a constant, and all higher derivatives are $`0`$. The constant is $`n!`$ times the leading coefficient, as the $`7! = 5040`$ in the table suggests.

### Physical & Geometric Interpretation

* **Classical Physics:** Amazingly, the fundamental equations of classical physics (like Newton's $`F = ma = m\frac{d^2x}{dt^2}`$) require derivative orders no higher than **2**.

* **Graph Shape & Trend:** The second derivative $`f''(x)`$ measures the **rate of change of the tangent slope** (concavity). If a stock's value function has a large positive second derivative, its slope is turning upward; a large negative second derivative means its slope is turning downward.

### Example: Position, velocity and acceleration

If $`s(t)`$ is the position of a moving object at time $`t`$, then its velocity is $`v(t) = s'(t)`$ and its acceleration is $`a(t) = v'(t) = s''(t)`$. For the falling ball of Section 2.1, $`s(t) = 16t^2`$, so

```math
v(t) = 32t \ \text{ft/s}, \qquad a(t) = 32 \ \text{ft/s}^2
```

The velocity grows steadily and the acceleration is constant. This is Galileo's law of falling bodies, and the constant $`32`$ is the acceleration of gravity near the surface of the earth, in feet per second per second.

### Example: Reading concavity from the second derivative

For $`f(x) = x^3 - 3x`$, the derivatives are $`f'(x) = 3x^2 - 3`$ and $`f''(x) = 6x`$. Where $`x \gt 0`$ the second derivative is positive, the slopes are increasing, and the graph bends upward like a cup: it is **concave up**. Where $`x \lt 0`$ the second derivative is negative, the slopes are decreasing, and the graph bends downward like a cap: it is **concave down**. The point $`(0, 0)`$, where the bending changes direction, is called an **inflection point**.
