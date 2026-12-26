# Chapter 6 Solutions: Applications of Integration

1. Place the cone's apex at $`x = 0`$ and base at $`x = h`$. By similar triangles, the slice radius at $`x`$ is $`r = \frac{R}{h}x`$, so $`A(x) = \pi\frac{R^2}{h^2}x^2`$:

```math
V = \int_0^h \pi\frac{R^2}{h^2}x^2\,dx = \pi\frac{R^2}{h^2}\cdot\frac{h^3}{3} = \frac{1}{3}\pi R^2 h
```

2. $`V = 2\int_0^1 \cos\!\left(\frac{\pi x}{2}\right)dx = 2\left[\frac{2}{\pi}\sin\!\left(\frac{\pi x}{2}\right)\right]_0^1 = \dfrac{4}{\pi}`$.

3. $`V = \pi\left[3x + \frac{\sin(2\pi x)}{\pi}\right]_0^3 = 9\pi`$.

4. $`V = \pi\int_1^2 (x^3)^2\,dx = \pi\left[\frac{x^7}{7}\right]_1^2 = \dfrac{127\pi}{7}`$.

5. $`V = \pi\int_0^1 (y^3)^2\,dy = \dfrac{\pi}{7}`$.

6. Solving for $`y^2 = b^2\left(1 - \frac{x^2}{a^2}\right)`$ on $`[-a, a]`$:

```math
V = \pi b^2 \int_{-a}^{a}\left(1 - \frac{x^2}{a^2}\right)dx = \pi b^2\left[x - \frac{x^3}{3a^2}\right]_{-a}^{a} = \frac{4}{3}\pi a b^2
```

7. Shell height $`2\sin(x^2)`$, radius $`x`$: $`V = 2\pi\int_0^{\sqrt{\pi}} 2x\sin(x^2)\,dx`$. Let $`u = x^2`$ ($`u: 0 \to \pi`$), $`du = 2x\,dx`$:

```math
V = 2\pi\int_0^{\pi}\sin u\,du = 2\pi(2) = 4\pi
```

8. Outer radius $`\sqrt{x}`$, inner radius $`x^2`$:

```math
V = \pi\int_0^1 \big((\sqrt{x})^2 - (x^2)^2\big)\,dx = \pi\left[\frac{x^2}{2} - \frac{x^5}{5}\right]_0^1 = \frac{3\pi}{10}
```
