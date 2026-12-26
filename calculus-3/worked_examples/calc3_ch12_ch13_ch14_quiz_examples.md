# Calculus III — Additional Worked Examples (Legacy Quizzes)

---

### Example 1: Vector Projections & Cross Products *(Spring 2010 Ch. 12 Quiz, #1–#3)*

1. **Unit Vector:** For $`\mathbf{v} = \langle 1, -5 \rangle`$, $`|\mathbf{v}| = \sqrt{26}`$, so the $`y`$-component of $`\hat{\mathbf{v}}`$ is $`\boxed{-\dfrac{5}{\sqrt{26}}}`$.

2. **Vector Projection:** For $`\mathbf{A} = \langle 4, 5 \rangle`$ and $`\mathbf{B} = \langle 4, -3 \rangle`$, $`\mathbf{A}\cdot\mathbf{B} = 16 - 15 = 1`$ and $`|\mathbf{B}|^2 = 25`$, so:

```math
\operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = \frac{1}{25}\langle 4, -3 \rangle = \left\langle \frac{4}{25},\ -\frac{3}{25} \right\rangle
```

3. **Cross Product Unit Vector:** For $`\mathbf{A} = \langle 1, 0, -3 \rangle`$ and $`\mathbf{B} = \langle -2, 1, 0 \rangle`$, $`\mathbf{A} \times \mathbf{B} = \langle 3, 6, 1 \rangle`$ (magnitude $`\sqrt{46}`$), so the $`y`$-component of the unit vector in the direction of $`\mathbf{A} \times \mathbf{B}`$ is $`\boxed{\dfrac{6}{\sqrt{46}}}`$.

---

### Example 2: Frenet-Serret Kinematics of a Hyperbolic-Helical Curve *(Fall 2008 Ch. 13 Quiz, #1–#9)*

**Problem:** For $`\mathbf{r}(t) = \langle 3\sin(4t),\ 3\cos(4t),\ 4\sinh(3t) \rangle`$, compute $`\mathbf{v}(0)`$, $`\mathbf{a}(0)`$, $`\kappa(0)`$, $`a_T(0)`$, and $`a_N(0)`$.

**Solution:**

1. Differentiate component-wise:

```math
\mathbf{v}(t) = \langle 12\cos(4t),\ -12\sin(4t),\ 12\cosh(3t) \rangle \implies \mathbf{v}(0) = \langle 12, 0, 12 \rangle \quad \big(|\mathbf{v}(0)| = 12\sqrt{2}\big)
```

```math
\mathbf{a}(t) = \langle -48\sin(4t),\ -48\cos(4t),\ 36\sinh(3t) \rangle \implies \mathbf{a}(0) = \langle 0, -48, 0 \rangle
```

2. Cross product at $`t = 0`$: $`\mathbf{v}(0) \times \mathbf{a}(0) = \langle 576, 0, -576 \rangle`$, with magnitude $`576\sqrt{2}`$.

3. Curvature and acceleration components at $`t = 0`$:

```math
\begin{aligned}
\kappa(0) &= \frac{|\mathbf{v}(0) \times \mathbf{a}(0)|}{|\mathbf{v}(0)|^3} \\
&= \frac{576\sqrt{2}}{(12\sqrt{2})^3} \\
&= \boxed{\frac{1}{6}}
\end{aligned}
```

```math
a_T(0) = \frac{\mathbf{v}(0)\cdot\mathbf{a}(0)}{|\mathbf{v}(0)|} = \boxed{0}, \qquad a_N(0) = \frac{|\mathbf{v}(0)\times\mathbf{a}(0)|}{|\mathbf{v}(0)|} = \frac{576\sqrt{2}}{12\sqrt{2}} = \boxed{48}
```

---

### Example 3: Path-Dependent Multivariable Limit *(Fall 2008 Ch. 14 Quiz, #1–#3)*

**Problem:** Evaluate $`\displaystyle \lim_{(x,y)\to(0,0)} \frac{4x^4 - 9y^6}{2x^4 + 3y^6}`$.

**Solution:**

* Along the $`x`$-axis ($`y = 0`$): $`\displaystyle \lim_{x\to 0}\frac{4x^4}{2x^4} = 2`$.

* Along the $`y`$-axis ($`x = 0`$): $`\displaystyle \lim_{y\to 0}\frac{-9y^6}{3y^6} = -3`$.

Because the two path limits disagree ($`2 \neq -3`$), **the limit does not exist**.

---

### Example 4: Partial Derivatives & Mixed Partials *(Fall 2008 & Spring 2010 Ch. 14 Quizzes, #4–#5)*

1. If $`g(x, y) = \ln\!\big(x^2\cos(\pi y) + y^2\sin(\pi x)\big)`$, then:

```math
\begin{aligned}
& g_x(x, y) = \frac{2x\cos(\pi y) + \pi y^2\cos(\pi x)}{x^2\cos(\pi y) + y^2\sin(\pi x)} \\
&\implies g_x(2, 1) = \frac{-4 + \pi}{-4} = \boxed{\frac{4 - \pi}{4}}
\end{aligned}
```

2. If $`h(x, y) = \sin(\pi e^{xy})`$, then $`h_x = \pi y e^{xy}\cos(\pi e^{xy})`$, and differentiating with respect to $`y`$ gives:

```math
h_{xy}(1, \ln 2) = \boxed{2\pi(1 + \ln 2)}
```

3. If $`h(x, y) = e^{\sin(xy)}`$, then $`h_{xy}(x, y) = e^{\sin(xy)}\big(xy\cos^2(xy) - xy\sin(xy) + \cos(xy)\big)`$, so:

```math
h_{xy}\!\left(\sqrt{\frac{\pi}{2}},\ \sqrt{\frac{\pi}{2}}\right) = e^1\left(0 - \frac{\pi}{2} + 0\right) = \boxed{-\frac{e\pi}{2}}
```

---

### Example 5: Multivariable Linearizations *(Fall 2008 & Spring 2010 Ch. 14 Quizzes, #6)*

1. **Fall 2008:** For $`f(x, y) = x^4 y^3 - 3x - 2y^2`$ at $`(-2, 1)`$:
   $`f(-2, 1) = 20`$, $`f_x(-2, 1) = -35`$, $`f_y(-2, 1) = 44 \implies L(x, y) = 20 - 35(x + 2) + 44(y - 1) = \boxed{-35x + 44y - 94}`$.

2. **Spring 2010:** For $`f(x, y) = x^5 y^2 - x^3 - 3y^3`$ at $`(-1, 2)`$:
   $`f(-1, 2) = -27`$, $`f_x(-1, 2) = 17`$, $`f_y(-1, 2) = -40 \implies L(x, y) = -27 + 17(x + 1) - 40(y - 2) = \boxed{17x - 40y + 70}`$.
