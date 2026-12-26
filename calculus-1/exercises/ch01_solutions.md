# Chapter 1 Solutions: Limits and Continuity

1. Set $`y = 3x - 5 \implies x = \dfrac{y + 5}{3}`$, so $`F^{-1}(x) = \dfrac{x + 5}{3}`$.

2. $`M(1) = 2 - 1^2 = 1 \implies M\big(M(1)\big) = M(1) = 1`$.

3. Using $`g(-x) = g(x)`$ and $`f(-x) = -f(x)`$:

   * (a) $`N(-x) = (-f(x))g(x) = -N(x) \implies`$ **odd**.

   * (b) $`M(-x) = -f(x)g(x) + 1 \implies`$ **neither** (unless $`fg \equiv 0`$).

   * (c) $`y(-x) = (-x)(-f(x))g(x) = x f(x)g(x) = y(x) \implies`$ **even**.

   * (d) $`f(f(-x)) = f(-f(x)) = -f(f(x))`$, so $`g(-f(f(x))) = g(f(f(x)))`$, and $`(-f(x))^2 = f(x)^2 \implies`$ **even**.

   * (e) $`V(-x) = (-x)g(x) - (-f(x)) = -(x g(x) - f(x)) = -V(x) \implies`$ **odd**.

4. $`\lim_{x\to 2^-} f(x) = 2(2) + 1 = 5`$; $`\lim_{x\to 2^+} f(x) = 7 - 2 = 5`$. Since both agree, $`\lim_{x\to 2} f(x) = 5`$.

5. Reflecting $`x \to 3^+`$ across the $`y`$-axis gives $`x \to -3^-`$. Since $`g`$ is even, $`\lim_{x\to -3^-} g(x) = 5`$.

6. Since $`g`$ is odd, $`\lim_{x\to -3^-} g(x) = -5`$.

7. $`\lim_{x\to 2}\frac{(x-2)(x+2)}{x-2} = \lim_{x\to 2}(x+2) = 4`$.

8. $`\lim_{x\to 0}\frac{5}{3}\cdot\frac{\sin(5x)}{5x} = \frac{5}{3}(1) = \frac{5}{3}`$.

9. Divide top and bottom by $`x^2`$: $`\lim_{x\to\infty}\frac{3 - 1/x + 1/x^2}{2 + 5/x^2} = \frac{3}{2}`$.

10. Since $`-x^4 \le x^4\cos(1/x) \le x^4`$ and $`\lim_{x\to 0}(\pm x^4) = 0`$, the Squeeze Theorem gives $`0`$.

11. Set left and right limits equal at $`x = 1`$: $`a(1)^2 + 3 = 2(1) + 5 \implies a + 3 = 7 \implies a = 4`$.

12. $`h(x) = \frac{(x-3)(x+3)}{(x-3)(x-1)}`$. At $`x = 3`$, the $`(x-3)`$ cancels (**removable discontinuity**); at $`x = 1`$, the denominator is $`0`$ while the numerator is nonzero (**infinite discontinuity**).

13. Let $`p(x) = \cos x - x`$, which is continuous on $`[0, \pi/2]`$. Since $`p(0) = 1 \gt 0`$ and $`p(\pi/2) = -\pi/2 \lt 0`$, the IVT guarantees some $`c \in (0, \pi/2)`$ where $`p(c) = 0`$, i.e., $`\cos c = c`$.
