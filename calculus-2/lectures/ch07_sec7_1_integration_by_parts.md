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

---

## 2. Tabular Integration

Whenever repeated integration by parts is required—especially when one factor differentiates to $`0`$—**tabular integration** streamlines the bookkeeping. Alternate signs $`+, -, +, -, \dots`$ down the left, differentiate the $`u`$-column, integrate the $`dv`$-column, and sum the diagonal products.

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

### Example 6: $`\displaystyle \int x^5 \cos x\,dx`$

Differentiating $`x^5`$ six times down to $`0`$ yields immediately:

```math
\int x^5\cos x\,dx = x^5\sin x + 5x^4\cos x - 20x^3\sin x - 60x^2\cos x + 120x\sin x + 120\cos x + C
```

---

## 3. Cyclic ("Bootstrap") Tabular Integration

You can stop a tabular tableau at **any** row; the product of the final row becomes a remaining integral. When that remaining integral matches the original integral $`I`$, solve algebraically for $`I`$:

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
