# Calculus I — Additional Worked Examples (Legacy Quizzes & Midterms)

---

### Example 1: Finding a Cubic Polynomial from Local Extrema *(6A Quiz 2, #10)*

**Problem:** Find a cubic polynomial $`f(x) = ax^3 + bx^2 + cx + d`$ with a local maximum at $`(-3, 2)`$ and a local minimum at $`(-1, -2)`$.

**Solution:**

1. The two points give $`f(-3) = 2`$ and $`f(-1) = -2`$:

```math
-27a + 9b - 3c + d = 2, \qquad -a + b - c + d = -2
```

2. Setting $`f'(x) = 3ax^2 + 2bx + c = 0`$ at $`x = -3`$ and $`x = -1`$ gives:

```math
27a - 6b + c = 0, \qquad 3a - 2b + c = 0
```

3. Subtracting the first two equations eliminates $`d`$: $`-26a + 8b - 2c = 4`$. Solving the $`3 \times 3`$ linear system yields $`a = 1,\ b = 6,\ c = 9`$, and substituting back gives $`d = 2`$.

```math
\boxed{f(x) = x^3 + 6x^2 + 9x + 2}
```

---

### Example 2: Linearization *(Spring 2017 Midterm I, #6)*

**Problem:** Find the linearization $`L(x)`$ of $`g(x) = 2x^3 - 3x^2 - 12x + 1`$ at $`x = 1`$.

**Solution:**

```math
g(1) = 2 - 3 - 12 + 1 = -12, \qquad g'(x) = 6x^2 - 6x - 12 \implies g'(1) = -12
```

```math
L(x) = g(1) + g'(1)(x - 1) = -12 - 12(x - 1) = \boxed{-12x}
```

---

### Example 3: Newton's Method for $`\sqrt[5]{2}`$ *(Spring 2017 Midterm I, #8)*

**Problem:** Use Newton's Method on $`R(x) = x^5 - 2`$ with $`x_0 = 1`$ to find $`x_1`$ and $`x_2`$.

**Solution:**
The Newton transform is $`N(x) = x - \dfrac{x^5 - 2}{5x^4} = \dfrac{4x^5 + 2}{5x^4}`$.

* $`x_1 = N(1) = \dfrac{6}{5} = 1.2`$.

* $`x_2 = N\!\left(\dfrac{6}{5}\right) = \dfrac{4(6/5)^5 + 2}{5(6/5)^4} \approx \boxed{1.1528}`$ *(true $`\sqrt[5]{2} \approx 1.1487`$)*.

---

### Example 4: Maximum Area Rectangle Under a Cubic *(Spring 2017 Midterm I, #10)*

**Problem:** Find the $`x`$-value that maximizes the area of a rectangle in Quadrant I bounded by the coordinate axes and under $`y = 5 - x^3`$.

**Solution:**

```math
\begin{aligned}
& A(x) = x(5 - x^3) = 5x - x^4 \\
&\implies A'(x) = 5 - 4x^3 = 0 \\
&\implies \boxed{x = \sqrt[3]{\frac{5}{4}}}
\end{aligned}
```

---

### Example 5: Related Rates & Implicit Differentiation *(Spring 2017 Midterm I, #17 & #18)*

1. **Expanding Circle:** If $`\dfrac{dr}{dt} = 5\text{ m/s}`$, then at $`r = 5\text{ m}`$:

```math
\frac{dA}{dt} = 2\pi r \frac{dr}{dt} = 2\pi(5)(5) = \boxed{50\pi\text{ m}^2/\text{s}}
```

2. **Implicit Differentiation:** Find $`\dfrac{dy}{dx}`$ at $`(1, 1)`$ on $`xy^2 + yx^2 + 5x - 6y = 1`$.  
   Differentiating implicitly: $`(y^2 + 2xy\,y') + (2xy + x^2 y') + 5 - 6y' = 0`$.  
   At $`(1, 1)`$: $`1 + 2y' + 2 + y' + 5 - 6y' = 0 \implies 8 - 3y' = 0 \implies \boxed{y' = \dfrac{8}{3}}`$.

---

### Example 6: Initial Value Problem & Volumes of Revolution *(Fall 2015 Midterm II, #10, #12, #13)*

1. **IVP:** Solve $`\dfrac{dy}{dt} = t^2 + \cos(\pi t)`$ with $`y(0) = 1`$, and find $`y(1)`$.

```math
\begin{aligned}
y(1) &= 1 + \int_0^1 \big(t^2 + \cos(\pi t)\big)\,dt \\
&= 1 + \left[\frac{t^3}{3} + \frac{\sin(\pi t)}{\pi}\right]_0^1 \\
&= \boxed{\frac{4}{3}}
\end{aligned}
```

2. **Volumes of Revolution:** Let $`R`$ be the region in Quadrant I bounded by $`y = x^2`$, $`x = 2`$, and the $`x`$-axis.

   * **About the $`x`$-axis (Disks):** $`V_x = \pi \displaystyle\int_0^2 (x^2)^2\,dx = \pi\left[\frac{x^5}{5}\right]_0^2 = \boxed{\dfrac{32\pi}{5}}`$.

   * **About the $`y`$-axis (Cylindrical Shells):** $`V_y = 2\pi \displaystyle\int_0^2 x(x^2)\,dx = 2\pi\left[\frac{x^4}{4}\right]_0^2 = \boxed{8\pi}`$.
