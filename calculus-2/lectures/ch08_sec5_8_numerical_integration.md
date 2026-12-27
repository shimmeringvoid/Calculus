# Chapter 8 Supplement (Section 5.8): Numerical Integration

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Open-Source Curriculum Extension (aligned with Prof. Rafael Espericueta's Course Map)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

As we saw in Sections 8.2 and 8.3—for example, computing the arc length of one period of $`y = \sin x`$, $`\int_0^{2\pi}\sqrt{1 + \cos^2 t}\,dt`$—most definite integrals encountered in science and engineering have **no elementary antiderivative**. Numerical quadrature approximates $`\int_a^b f(x)\,dx`$ by partitioning $`[a, b]`$ into $`n`$ equal subintervals of width $`\Delta x = \frac{b - a}{n}`$ with grid points $`x_k = a + k\Delta x`$ ($`k = 0, 1, \dots, n`$).

Numerical methods are also the only choice when a function is known through measurements alone, as a table of values with no formula behind it. All three rules below need nothing but the values of $`f`$ at the grid points.

## 1. The Three Classical Quadrature Rules

### Midpoint Rule ($`M_n`$)

Approximates each slice with a rectangle whose height is evaluated at the midpoint $`\bar{x}_k = \frac{x_{k-1} + x_k}{2}`$:

```math
M_n = \Delta x \sum_{k=1}^n f(\bar{x}_k)
```

### Trapezoidal Rule ($`T_n`$)

Connects adjacent points $`(x_{k-1}, f(x_{k-1}))`$ and $`(x_k, f(x_k))`$ with straight line segments (linear interpolation):

```math
T_n = \frac{\Delta x}{2}\Big[f(x_0) + 2f(x_1) + 2f(x_2) + \cdots + 2f(x_{n-1}) + f(x_n)\Big]
```

### Simpson's Rule ($`S_n`$, requires $`n`$ even)

Fits a quadratic parabola through every consecutive triple of points $`(x_{2k-2}, x_{2k-1}, x_{2k})`$:

```math
S_n = \frac{\Delta x}{3}\Big[f(x_0) + 4f(x_1) + 2f(x_2) + 4f(x_3) + \cdots + 2f(x_{n-2}) + 4f(x_{n-1}) + f(x_n)\Big]
```

*(Notice the exact weighting relation: $`S_{2n} = \frac{2M_n + T_n}{3}`$. Because the Midpoint Rule's error is roughly half as large as the Trapezoidal Rule's error with the opposite sign, this weighted average cancels the $`O(\Delta x^2)`$ error term completely!)*

![A curve sampled at five points, with a dashed parabola through the first three points and another through the last three.](../../figures/c2-simpson.svg)

*Figure. Simpson's Rule fits a parabola through each consecutive triple of sample points. The parabolas (dashed) follow the curve so closely that the error falls like 1/n⁴.*

Where the formulas come from. A trapezoid with parallel sides $`f(x_{k-1})`$ and $`f(x_k)`$ and width $`\Delta x`$ has area $`\Delta x\cdot\dfrac{f(x_{k-1}) + f(x_k)}{2}`$, the width times the average height. Adding these up, every interior grid point belongs to two trapezoids and is counted twice, while the two endpoints are counted once. That is the pattern $`1, 2, 2, \dots, 2, 1`$.

For Simpson's Rule, the area under the parabola through three equally spaced points with heights $`y_0, y_1, y_2`$ works out to

```math
\frac{\Delta x}{3}\big(y_0 + 4y_1 + y_2\big)
```

Each pair of subintervals contributes one such term. Where two parabolas meet, the shared point is counted twice, which gives the pattern $`1, 4, 2, 4, \dots, 2, 4, 1`$, and it is also why $`n`$ must be even.

The Midpoint Rule can be pictured in a second way: the rectangle on each subinterval has the same area as the trapezoid cut off by the *tangent line* at the midpoint. For a curve that is concave up, tangent lines lie below the curve and chords lie above it, so $`M_n`$ is too small and $`T_n`$ is too large. This is why the two errors have opposite signs.

---

## 2. Error Bounds & Convergence Rates

Suppose $`|f''(x)| \le K_2`$ and $`|f^{(4)}(x)| \le K_4`$ for all $`x \in [a, b]`$:

| Rule | Error Bound | Convergence Order |
| :-: | :-: | :-: |
| **Midpoint ($`M_n`$)** | $`\vert E_M\vert \le \dfrac{K_2 (b - a)^3}{24 n^2}`$ | $`O(1/n^2)`$ |
| **Trapezoidal ($`T_n`$)** | $`\vert E_T\vert \le \dfrac{K_2 (b - a)^3}{12 n^2}`$ | $`O(1/n^2)`$ |
| **Simpson's ($`S_n`$)** | $`\vert E_S\vert \le \dfrac{K_4 (b - a)^5}{180 n^4}`$ | $`O(1/n^4)`$ |

Doubling $`n`$ shrinks the Trapezoidal/Midpoint error by a factor of $`4`$, while shrinking **Simpson's Rule** error by a factor of **$`16`$** (and Simpson's Rule is exact for all polynomials up to degree $`3`$!).

The bounds are used in two ways. The first is to guarantee accuracy in advance. For $`f(x) = \dfrac{1}{x}`$ on $`[1, 2]`$ we have $`f''(x) = \dfrac{2}{x^3} \le 2`$ and $`f^{(4)}(x) = \dfrac{24}{x^5} \le 24`$, so with $`n = 4`$

```math
|E_T| \le \frac{2\cdot 1^3}{12\cdot 4^2} \approx 0.0104, \qquad |E_S| \le \frac{24\cdot 1^5}{180\cdot 4^4} \approx 0.00052
```

The actual errors in Example 1 below, $`0.0039`$ and $`0.00011`$, are comfortably inside these bounds. A bound is a guarantee for the worst case, and the true error is usually smaller.

The second use is to decide how many subintervals are needed. To be sure that Simpson's Rule gives $`\ln 2`$ with an error below $`10^{-6}`$, we need

```math
\frac{24}{180\,n^4} \lt 10^{-6} \implies n^4 \gt 133{,}333 \implies n \gt 19.1
```

so $`n = 20`$ is enough.

Simpson's Rule is exact for cubics because its error bound contains the *fourth* derivative, which is zero for every polynomial of degree three or less. For instance, with $`n = 2`$ on $`\int_0^2 x^3\,dx = 4`$, the rule gives $`\tfrac{1}{3}\big(0 + 4\cdot 1 + 8\big) = 4`$ exactly.

---

## 3. Worked Examples

### Example 1: Approximating $`\ln 2 = \displaystyle \int_1^2 \frac{1}{x}\,dx`$ with $`n = 4`$

Here $`\Delta x = \frac{2 - 1}{4} = 0.25`$ and grid points are $`1.00,\ 1.25,\ 1.50,\ 1.75,\ 2.00`$:

* **Trapezoidal Rule ($`T_4`$):**

```math
T_4 = \frac{0.25}{2}\left(1 + \frac{2}{1.25} + \frac{2}{1.50} + \frac{2}{1.75} + \frac{1}{2}\right) \approx 0.69702381 \quad (\text{error } \approx 3.88 \times 10^{-3})
```

* **Simpson's Rule ($`S_4`$):**

```math
S_4 = \frac{0.25}{3}\left(1 + \frac{4}{1.25} + \frac{2}{1.50} + \frac{4}{1.75} + \frac{1}{2}\right) \approx 0.69325397 \quad (\text{error } \approx 1.07 \times 10^{-4})
```

*(Exact value: $`\ln 2 \approx 0.69314718`$.)*

For comparison, the Midpoint Rule with the same four subintervals uses the points $`1.125,\ 1.375,\ 1.625,\ 1.875`$ and gives $`M_4 \approx 0.69121989`$, with error $`\approx -1.93 \times 10^{-3}`$: half the size of the trapezoidal error, and of the opposite sign, as the note in Part 1 says. The weighted average is then

```math
\frac{2M_4 + T_4}{3} \approx 0.69315453 = S_8
```

which is in error by only $`7.4 \times 10^{-6}`$. Two crude estimates, properly combined, agree with $`\ln 2`$ to five decimal places.

### Example 2: Arc Length of $`y = \sin x`$ on $`[0, 2\pi]`$ via Simpson's Rule ($`n = 8`$ and $`n = 16`$)

From Section 8.2 Example 9, $`L = \int_0^{2\pi}\sqrt{1 + \cos^2 t}\,dt \approx 7.64039558`$:

* With $`n = 8`$ subintervals ($`\Delta t = \pi/4`$): $`S_8 \approx 7.65835785`$ (error $`\approx 1.80 \times 10^{-2}`$)

* With $`n = 16`$ subintervals ($`\Delta t = \pi/8`$): $`S_{16} \approx 7.64056481`$ (error $`\approx 1.69 \times 10^{-4}`$ — over a **100×** error reduction from doubling $`n`$!)

The improvement here is much better than the factor of $`16`$ that the error bound promises. The reason is special to this integrand: it is smooth and periodic, and it is being integrated over a whole number of periods. For such integrals even the Trapezoidal Rule converges with extraordinary speed. Here $`T_8 \approx 7.63988729`$ and $`T_{16} \approx 7.64039543`$, the latter in error by less than $`2 \times 10^{-7}`$, far better than Simpson's Rule with the same sixteen subintervals.

![Four trapezoids approximating the area under y = 1 over x from 1 to 2.](../../figures/trapezoid-rule.svg)

*Figure. The Trapezoidal Rule with n = 4 on ∫₁² dx/x = ln 2: straight chords replace the curve. Because 1/x is concave up, every chord lies above it and the estimate is slightly too big.*

---

## 4. Modern Python Implementation (`SciPy`)

In practice, we implement these rules in NumPy for learning and verify with adaptive Gauss-Kronrod quadrature in `scipy.integrate.quad`:

```python
import numpy as np
from scipy import integrate

f = lambda t: np.sqrt(1 + np.cos(t)**2)
val, err = integrate.quad(f, 0, 2 * np.pi)
print(f"Arc length of sin(x) on [0, 2*pi] = {val:.10f} (est. error {err:.2e})")
```

The rules themselves take only a few lines:

```python
def trapezoid(f, a, b, n):
    x = np.linspace(a, b, n + 1)
    y = f(x)
    return (b - a) / n * (y[0] / 2 + y[1:-1].sum() + y[-1] / 2)

def simpson(f, a, b, n):                      # n must be even
    x = np.linspace(a, b, n + 1)
    y = f(x)
    return (b - a) / (3 * n) * (y[0] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum() + y[-1])

print(trapezoid(lambda x: 1 / x, 1, 2, 4))    # 0.6970238095...
print(simpson(lambda x: 1 / x, 1, 2, 4))      # 0.6932539682...
```

These reproduce $`T_4`$ and $`S_4`$ of Example 1. Routines such as `quad` go further: they choose the sample points themselves, placing more of them where the integrand changes quickly, and they return an estimate of their own error.
