# Chapter 7, Section 7.1: Integration by Parts & Tabular Integration

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. The Integration by Parts Formula

Every differentiation rule yields an integration technique. Integrating both sides of the product rule $`\frac{d}{dx}[u(x)v(x)] = u'(x)v(x) + u(x)v'(x)`$ and rearranging gives the **Integration by Parts Formula**:

```math
\int u\,dv = uv - \int v\,du
```

To apply it, set up a $`2 \times 2`$ template where you **differentiate down the left column** ($`u \to du`$) and **integrate down the right column** ($`dv \to v`$). The original integral equals the diagonal product $`uv`$ minus the integral of the bottom row $`\int v\,du`$.

For the first example below, the template reads

```math
\begin{array}{ll}
u = x & \qquad dv = \sin x\,dx \\[6pt]
du = dx & \qquad v = -\cos x
\end{array}
```

The formula does not evaluate an integral outright. It trades $`\int u\,dv`$ for $`\int v\,du`$, and the trade is worth making only if the new integral is easier than the old one. So the whole method lies in the choice of $`u`$ and $`dv`$:

* $`dv`$ must be something you can integrate, since $`v`$ is needed;

* $`u`$ should be a factor that becomes simpler when it is differentiated.

A useful order of preference for $`u`$ is: logarithms, inverse trigonometric functions, powers of $`x`$, trigonometric functions, exponentials. Whichever factor comes first in that list is usually the right $`u`$, because the early entries are improved by differentiation and the late ones are unharmed by integration.

To see what a bad choice does, take $`u = \sin x`$ and $`dv = x\,dx`$ in the first example:

```math
\int x\sin x\,dx = \frac{x^2}{2}\sin x - \int \frac{x^2}{2}\cos x\,dx
```

This is true, but the new integral is worse than the one we started with.

For a definite integral, the product $`uv`$ is evaluated between the limits:

```math
\int_a^b u\,dv = \Big[uv\Big]_a^b - \int_a^b v\,du
```

### Introductory Examples

1. **$`\displaystyle \int x\sin x\,dx`$:** With $`u = x`$, $`dv = \sin x\,dx`$ ($`du = dx`$, $`v = -\cos x`$):

```math
\int x\sin x\,dx = -x\cos x + \int \cos x\,dx = -x\cos x + \sin x + C
```

2. **$`\displaystyle \int x e^{2x}\,dx`$:** With $`u = x`$, $`dv = e^{2x}\,dx`$:

```math
\int x e^{2x}\,dx = \frac{x e^{2x}}{2} - \frac{e^{2x}}{4} + C
```

3. **$`\displaystyle \int_0^{\ln 2} x\cosh x\,dx`$:** With $`u = x`$, $`dv = \cosh x\,dx`$:

```math
\Big[x\sinh x - \cosh x\Big]_0^{\ln 2} = \ln 2 \cdot \frac{3}{4} - \frac{5}{4} + 1 = \frac{3\ln 2 - 1}{4}
```

4. **$`\displaystyle \int_1^e \ln x\,dx`$:** With $`u = \ln x`$, $`dv = dx`$ ($`du = \frac{1}{x}dx`$, $`v = x`$):

```math
\Big[x\ln x - x\Big]_1^e = (e - e) - (0 - 1) = 1 \qquad \left(\text{and } \int \ln x\,dx = x\ln x - x + C\right)
```

Example 4 uses a device worth remembering: when the integrand is a single function that you can differentiate but not integrate, take that function as $`u`$ and let $`dv = dx`$. The same device handles the inverse trigonometric functions (see the examples at the end of this section).

Every answer can be checked by differentiating. For Example 1,

```math
\frac{d}{dx}\big[-x\cos x + \sin x\big] = -\cos x + x\sin x + \cos x = x\sin x
```

---

## 2. Tabular Integration

Whenever repeated integration by parts is required—especially when one factor differentiates to $`0`$—**tabular integration** streamlines the bookkeeping. Alternate signs $`+, -, +, -, \dots`$ down the left, differentiate the $`u`$-column, integrate the $`dv`$-column, and sum the diagonal products.

The table is nothing more than integration by parts carried out several times, with the bookkeeping arranged in columns. Each use of the formula produces a term $`uv`$ and leaves a new integral preceded by a minus sign. Applying the formula to that integral produces the next term with the opposite sign, and so on, which is where the alternating signs come from. When the $`D`$ column reaches $`0`$, the integral left over is $`\int 0\,dx`$, and the process ends.

### Example 5: $`\displaystyle \int x^2 \sinh x\,dx`$

| Sign | $`D`$ (Differentiate) | $`I`$ (Integrate) |
| :-: | :-: | :-: |
| $`+`$ | $`x^2`$ | $`\sinh x`$ |
| $`-`$ | $`2x`$ | $`\cosh x`$ |
| $`+`$ | $`2`$ | $`\sinh x`$ |
| $`-`$ | $`0`$ | $`\cosh x`$ |

```math
\int x^2 \sinh x\,dx = x^2\cosh x - 2x\sinh x + 2\cosh x + C
```

Each term of the answer is the product of an entry in the $`D`$ column with the entry one row *below* it in the $`I`$ column, with the sign of its own row: $`+(x^2)(\cosh x)`$, then $`-(2x)(\sinh x)`$, then $`+(2)(\cosh x)`$.

### Example 6: $`\displaystyle \int x^5 \cos x\,dx`$

Differentiating $`x^5`$ six times down to $`0`$ yields immediately:

```math
\int x^5\cos x\,dx = x^5\sin x + 5x^4\cos x - 20x^3\sin x - 60x^2\cos x + 120x\sin x + 120\cos x + C
```

---

## 3. Cyclic ("Bootstrap") Tabular Integration

You can stop a tabular tableau at **any** row; the product of the final row becomes a remaining integral. When that remaining integral matches the original integral $`I`$, solve algebraically for $`I`$:

This is the method for products such as $`e^x\sin x`$, in which neither factor ever differentiates to zero. For Example 8 the tableau is

| Sign | $`D`$ | $`I`$ |
| :-: | :-: | :-: |
| $`+`$ | $`e^x`$ | $`\sin x`$ |
| $`-`$ | $`e^x`$ | $`-\cos x`$ |
| $`+`$ | $`e^x`$ | $`-\sin x`$ |

The first two diagonal products are $`+(e^x)(-\cos x)`$ and $`-(e^x)(-\sin x)`$. Stopping at the third row leaves the integral of the product of its entries, $`+\int e^x(-\sin x)\,dx = -I`$. So $`I = -e^x\cos x + e^x\sin x - I`$, an equation that can be solved for $`I`$ like any other. The constant of integration is added at the end.

* **Example 8 ($`\displaystyle I = \int e^x \sin x\,dx`$):** After two rows, $`I = -e^x\cos x + e^x\sin x - I \implies 2I = e^x(\sin x - \cos x)`$, so:

```math
\int e^x\sin x\,dx = \frac{e^x(\sin x - \cos x)}{2} + C
```

* **Example 9 ($`\displaystyle I = \int e^{2x}\cosh(3x)\,dx`$):** Two rows give $`I = \frac{e^{2x}\sinh 3x}{3} - \frac{2e^{2x}\cosh 3x}{9} + \frac{4}{9}I`$, so $`\frac{5}{9}I = \frac{e^{2x}(3\sinh 3x - 2\cosh 3x)}{9}`$:

```math
\int e^{2x}\cosh(3x)\,dx = \frac{e^{2x}(3\sinh 3x - 2\cosh 3x)}{5} + C
```

* **Example 12 ($`\displaystyle I = \int_0^{\pi/12} \sin(2x)\cos(3x)\,dx`$):** Two rows give $`\frac{5}{9}I = \left[\frac{\sin 2x\sin 3x}{3} + \frac{2\cos 2x\cos 3x}{9}\right]_0^{\pi/12}`$, yielding:

```math
\int_0^{\pi/12} \sin(2x)\cos(3x)\,dx = \frac{3\sqrt{2} + 2\sqrt{6} - 8}{20}
```

---

## 4. Enhanced Tabular Integration (Row Simplification)

At any row in a tableau, you may rewrite the two entries into any new pair with the **same product** before continuing.

The reason is that the integral remaining at any row is the integral of the *product* of the two entries in that row. Only the product matters, so it may be regrouped in whatever way makes the next step easiest.

### Example 10: $`\displaystyle \int (\ln x)^3\,dx`$

Start with $`u = (\ln x)^3`$, $`dv = 1`$. After differentiating to $`3(\ln x)^2 \cdot \frac{1}{x}`$ and integrating $`1 \to x`$, cancel the $`x`$'s by rewriting the row as $`3(\ln x)^2`$ and $`1`$, and repeat:

```math
\int (\ln x)^3\,dx = x(\ln x)^3 - 3x(\ln x)^2 + 6x\ln x - 6x + C
```

### Example 11: $`\displaystyle \int_1^2 \frac{\ln x}{x^5}\,dx`$

Stopping after one row ($`u = \ln x`$, $`dv = x^{-5}dx`$):

```math
\begin{aligned}
\int_1^2 \frac{\ln x}{x^5}\,dx &= \left[-\frac{\ln x}{4x^4}\right]_1^2 + \frac{1}{4}\int_1^2 x^{-5}\,dx \\
&= -\frac{\ln 2}{64} + \frac{15}{256} \\
&= \frac{15 - 4\ln 2}{256}
\end{aligned}
```

### Example: An inverse trigonometric function

Find $`\displaystyle \int \sin^{-1} x\,dx`$.

Take $`u = \sin^{-1} x`$ and $`dv = dx`$, so that $`du = \dfrac{dx}{\sqrt{1 - x^2}}`$ and $`v = x`$:

```math
\int \sin^{-1} x\,dx = x\sin^{-1} x - \int \frac{x}{\sqrt{1 - x^2}}\,dx = x\sin^{-1} x + \sqrt{1 - x^2} + C
```

The remaining integral was done with the substitution $`w = 1 - x^2`$. This is the antiderivative that was verified by differentiation in Section 4.4. In the same way,

```math
\int \tan^{-1} x\,dx = x\tan^{-1} x - \frac{1}{2}\ln\big(1 + x^2\big) + C
```

### Example: A reduction formula

Integration by parts can lower the exponent in an integral one step at a time. For $`n \ge 2`$, take $`u = \sin^{n-1} x`$ and $`dv = \sin x\,dx`$:

```math
\int \sin^n x\,dx = -\sin^{n-1} x\cos x + (n - 1)\int \sin^{n-2} x\cos^2 x\,dx
```

Replacing $`\cos^2 x`$ by $`1 - \sin^2 x`$ brings the original integral back on the right-hand side, and solving for it, as in the cyclic examples, gives

```math
\int \sin^n x\,dx = -\frac{1}{n}\sin^{n-1} x\cos x + \frac{n - 1}{n}\int \sin^{n-2} x\,dx
```

Between $`0`$ and $`\dfrac{\pi}{2}`$ the first term vanishes at both limits, so each use of the formula simply multiplies by $`\dfrac{n - 1}{n}`$. For example,

```math
\int_0^{\pi/2} \sin^4 x\,dx = \frac{3}{4}\int_0^{\pi/2} \sin^2 x\,dx = \frac{3}{4}\cdot\frac{1}{2}\int_0^{\pi/2} dx = \frac{3\pi}{16}
```
