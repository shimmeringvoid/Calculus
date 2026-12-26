# Chapter 5 Solutions: Integration

1. $`2x^3 - 2x^2 + 5x + C`$.

2. $`F(x) = x^6 + \cot(7x) + C`$. Since $`\cot(7\pi/2) = 0`$, $`F(\pi/2) = (\pi/2)^6 + C = 1 \implies F(x) = x^6 + \cot(7x) + 1 - \left(\dfrac{\pi}{2}\right)^6`$.

3. $`\Delta x = \frac{2}{n},\ x_i = 1 + \frac{2i}{n} \implies f(x_i)\Delta x = \left(5 + \frac{6i}{n}\right)\frac{2}{n} = \frac{10}{n} + \frac{12i}{n^2}`$. Summing $`i=1..n`$: $`10 + \frac{12}{n^2}\cdot\frac{n(n+1)}{2} = 16 + \frac{6}{n} \to 16`$.

4. $`\int_3^5 f(x)\,dx = 12 - 5 = 7`$; $`\int_5^1 2f(x)\,dx = -2(12) = -24`$.

5. $`\big[-2\cos x + 3x\big]_0^\pi = (2 + 3\pi) - (-2) = 4 + 3\pi`$.

6. The integrand is an **odd** function integrated over the symmetric interval $`[-2, 2]`$, so the integral is **$`0`$**.

7. By the Leibniz Integral Rule: $`\sqrt{x^6 + 1}\cdot 3x^2 - \sqrt{x^2 + 1}\cdot 1 = 3x^2\sqrt{x^6 + 1} - \sqrt{x^2 + 1}`$.

8. Let $`u = x^2 - 2,\ \frac{1}{2}du = x\,dx \implies \dfrac{1}{2}\cdot\dfrac{u^{16}}{16} + C = \dfrac{(x^2 - 2)^{16}}{32} + C`$.

9. Let $`u = x^4 - 2,\ \frac{1}{4}du = x^3\,dx \implies \dfrac{\sin(x^4 - 2)}{4} + C`$.

10. Let $`u = x^4 + 2`$ ($`u: 2 \to 3`$), $`\frac{1}{4}du = x^3\,dx \implies \frac{1}{4}\int_2^3 u^{-1/2}\,du = \dfrac{1}{2}\left(\sqrt{3} - \sqrt{2}\right)`$.

11. Let $`u = x^2 + x + 1`$ ($`u: 1 \to 3`$), $`du = (2x+1)\,dx \implies \left[\frac{u^3}{3}\right]_1^3 = \dfrac{26}{3}`$.

12. Let $`u = \cos(2x) + 2`$ ($`u: 3 \to 1`$), $`-\frac{1}{2}du = \sin(2x)\,dx \implies \frac{1}{2}\int_1^3 u^{1/2}\,du = \frac{1}{3}(3\sqrt{3} - 1) = \sqrt{3} - \dfrac{1}{3}`$.

13. $`\Delta x = 0.5`$, nodes $`0, 0.5, 1, 1.5, 2`$: $`T_4 = \frac{0.5}{2}\left(1 + 2\cdot\frac{4}{5} + 2\cdot\frac{1}{2} + 2\cdot\frac{4}{13} + \frac{1}{5}\right) \approx 1.1038`$ *(exact $`\arctan(2) \approx 1.1071`$)*.
