# Chapter 8 Solutions: Parametric Curves, Arc Length, Surface Area & Numerical Integration

1. (a) $`x = 3 + 12\cos t,\ y = -4 + 12\sin t`$.  
   (b) $`x = -3 + 5\cos t,\ y = 4 + 2\sin t`$.

2. At $`t = \ln 2`$: $`\cosh(\ln 2) = \frac{5}{4},\ \sinh(\ln 2) = \frac{3}{4}`$, so $`\dot{x} = \frac{3}{4},\ \dot{y} = \frac{5}{4},\ \ddot{x} = \frac{5}{4},\ \ddot{y} = \frac{3}{4}`$.

   * (a) Slope $`\dfrac{dy}{dx} = \dfrac{5/4}{3/4} = \dfrac{5}{3}`$; tangent line: $`y - \frac{3}{4} = \frac{5}{3}\left(x - \frac{5}{4}\right)`$.

   * (b) Speed $`\sqrt{(3/4)^2 + (5/4)^2} = \dfrac{\sqrt{34}}{4}`$.

   * (c) $`\kappa = \dfrac{|(3/4)(3/4) - (5/4)(5/4)|}{(\sqrt{34}/4)^3} = \dfrac{1}{(34\sqrt{34})/64} = \dfrac{32}{17\sqrt{34}}`$.

3. $`y' = 6\sqrt{x} \implies L = \int_0^8 \sqrt{1 + 36x}\,dx = \left[\frac{1}{54}(1 + 36x)^{3/2}\right]_0^8 = \dfrac{17^3 - 1}{54} = \dfrac{2456}{27}`$.

4. $`y' = 3\sqrt{2x - 3} \implies L = \int_{13/9}^{3/2} \sqrt{18x - 26}\,dx = \dfrac{1}{27}`$.

5. $`y' = x - 2 \implies L = 2\int_0^1 \sqrt{1 + u^2}\,du = \sqrt{2} + \ln(1 + \sqrt{2})`$.

6. $`y' = \sinh(x/2) \implies \sqrt{1 + \sinh^2(x/2)} = \cosh(x/2) \implies L = \int_0^2 \cosh(x/2)\,dx = 2\sinh(1)`$.

7. $`ds = \sqrt{5}\,dx \implies S = 2\pi\sqrt{5}\int_1^3 (2x - 1)\,dx = 12\pi\sqrt{5}`$.

8. $`ds = \frac{\sqrt{5}}{2}\,dx \implies S = \pi\sqrt{5}\int_0^4 \left(3 - \frac{x}{2}\right)dx = 8\pi\sqrt{5}`$.

9. $`y' = \frac{1}{\sqrt{2x}} \implies S = 2\pi\int_1^2 \sqrt{2x + 1}\,dx = \dfrac{2\pi}{3}\left(5\sqrt{5} - 3\sqrt{3}\right)`$.

10. $`\dfrac{2(1)^3}{12n^2} \lt 10^{-4} \implies n^2 \gt \dfrac{10^4}{6} \approx 1666.7 \implies n \ge 41`$.
