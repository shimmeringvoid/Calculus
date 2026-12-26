# Chapter 16 Solutions: Vector Calculus & Integral Theorems

1. $`\mathbf{r}'(t) = \langle 1, 2t \rangle \implies \int_0^1 \big(t^2(1) + t^2(2t)\big)\,dt = \int_0^1 (t^2 + 2t^3)\,dt = \frac{1}{3} + \frac{1}{2} = \dfrac{5}{6}`$.

2. $`Q_x = 2 = P_y`$ (conservative). Potential $`\phi(x, y) = x^3 + 2xy - y^4`$. Work $`= \phi(1, 2) - \phi(0, 0) = 1 + 4 - 16 = -11`$.

3. $`Q_x - P_y = 3y - 2y = y`$. In polar coordinates on $`0 \le r \le 2,\ 0 \le \theta \le \pi`$: $`\int_0^\pi\int_0^2 (r\sin\theta)r\,dr\,d\theta = \frac{8}{3}(2) = \dfrac{16}{3}`$.

4. Boundary $`\partial S`$ is the circle $`r = 2`$ in $`z = 0`$, $`\mathbf{r}(t) = \langle 2\cos t, 2\sin t, 0 \rangle`$. By Stokes' Theorem, $`\oint_{\partial S} \mathbf{F}\cdot d\mathbf{r} = \int_0^{2\pi} (4\sin^2 t + 4\cos^2 t)\,dt = 8\pi`$.

5. $`\nabla \cdot \mathbf{F} = 2 + 3 + 4 = 9`$. By Gauss's Divergence Theorem, $`\text{Flux} = 9 \cdot \text{Vol}(\text{ball of radius } 3) = 9 \cdot \frac{4}{3}\pi(27) = 324\pi`$.
