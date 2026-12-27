# Chapter 10, Section 10.5: Taylor Series

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. Taylor Polynomials & the Lagrange Remainder Theorem

The tangent line $`L(x) = f(a) + f'(a)(x - a)`$ matches $`f`$ in value and first derivative at $`x = a`$. Matching all derivatives up to order $`n`$ ($`P^{(k)}(a) = f^{(k)}(a)`$ for $`k = 0, 1, \dots, n`$) uniquely defines the **$`n`$th-degree Taylor polynomial** of $`f`$ centered at $`a`$:

```math
T_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x - a)^k
```

*(When $`a = 0`$, this is called a **Maclaurin** polynomial / series. Odd functions have only odd powers; even functions have only even powers.)*

The formula for the coefficients comes from a short computation. Suppose $`P(x) = c_0 + c_1(x - a) + c_2(x - a)^2 + \cdots + c_n(x - a)^n`$. Differentiating $`k`$ times and then setting $`x = a`$ destroys every term except the one of degree $`k`$, which has become the constant $`k!\,c_k`$. So $`P^{(k)}(a) = k!\,c_k`$, and matching this to $`f^{(k)}(a)`$ gives $`c_k = \dfrac{f^{(k)}(a)}{k!}`$. The factorials are the price of differentiating a power $`k`$ times.

### Example: Improving a linear approximation

For $`f(x) = \sqrt{x}`$ at $`a = 4`$ we have $`f(4) = 2`$, $`f'(4) = \dfrac{1}{4}`$ and $`f''(4) = -\dfrac{1}{32}`$, so

```math
T_2(x) = 2 + \frac{1}{4}(x - 4) - \frac{1}{64}(x - 4)^2
```

The first two terms are the tangent line of Calculus I, which gave $`\sqrt{4.1} \approx 2.025`$. The quadratic term corrects it: $`T_2(4.1) = 2.025 - 0.00015625 = 2.02484375`$, against the true value $`2.02484567\ldots`$ The error has dropped from about $`1.5 \times 10^{-4}`$ to about $`2 \times 10^{-6}`$.

### Lagrange Remainder Theorem

The error in approximating $`f(x)`$ by $`T_n(x)`$ satisfies, for some $`c`$ between $`a`$ and $`x`$:

```math
\left|f(x) - T_n(x)\right| = \frac{\left|f^{(n+1)}(c)\right|}{(n+1)!}\,|x - a|^{n+1}
```

* **Example 4 (Bounding $`\sin(1/4)`$ with $`T_3`$):** Since $`T_3(x) = T_4(x) = x - \frac{x^3}{6}`$ and $`|f^{(5)}(c)| = |\cos c| \le 1`$:

```math
\left|\sin\!\left(\frac{1}{4}\right) - T_3\!\left(\frac{1}{4}\right)\right| \le \frac{(1/4)^5}{5!} = \frac{1}{122{,}880} \approx 8.138 \times 10^{-6}
```

*(Actual error: $`\approx 8.126 \times 10^{-6}`$.)*

![The sine curve together with its Taylor polynomials of degrees 1, 3, 5 and 7.](../../figures/c2-taylor-sine.svg)

*Figure. Taylor polynomials of sin x centered at 0. Each new term buys agreement over a wider interval: T₁ is the tangent line, and T₇ stays close out to about ±π.*

The remainder formula looks like the next term of the series, with the derivative evaluated at an unknown point $`c`$ instead of at $`a`$. Since $`c`$ is unknown, the formula is used as a bound: find a number $`M`$ that $`\left|f^{(n+1)}\right|`$ cannot exceed between $`a`$ and $`x`$, and then

```math
\left|f(x) - T_n(x)\right| \le \frac{M}{(n + 1)!}\,|x - a|^{n+1}
```

### Example: Computing $`e`$

For $`f(x) = e^x`$ at $`a = 0`$ every derivative is $`e^x`$, so $`T_n(1) = 1 + 1 + \dfrac{1}{2!} + \cdots + \dfrac{1}{n!}`$, and for $`0 \lt c \lt 1`$ we may take $`M = 3`$, since $`e^c \lt e \lt 3`$. The error at $`x = 1`$ is therefore less than $`\dfrac{3}{(n + 1)!}`$. With $`n = 9`$ this is $`\dfrac{3}{10!} \approx 8.3 \times 10^{-7}`$, so

```math
e \approx 1 + 1 + \frac{1}{2!} + \frac{1}{3!} + \cdots + \frac{1}{9!} = 2.7182815\ldots
```

with an error below one millionth. The same bound, $`\dfrac{3^{|x|}\,|x|^{n+1}}{(n + 1)!}`$ for any fixed $`x`$, tends to zero as $`n \to \infty`$, because factorials outgrow powers. That is the proof that the Maclaurin series of $`e^x`$ converges to $`e^x`$ for every $`x`$. In general, a Taylor series represents its function exactly where the remainder tends to zero.

---

## 2. Canonical Maclaurin Series Expansions

| Function | Maclaurin Series | Interval of Convergence |
|---|---|---|
| $`e^x`$ | $`\displaystyle \sum_{k=0}^\infty \frac{x^k}{k!} = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots`$ | $`(-\infty, \infty)`$ |
| $`\sin x`$ | $`\displaystyle \sum_{k=0}^\infty \frac{(-1)^k x^{2k+1}}{(2k+1)!} = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots`$ | $`(-\infty, \infty)`$ |
| $`\cos x`$ | $`\displaystyle \sum_{k=0}^\infty \frac{(-1)^k x^{2k}}{(2k)!} = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots`$ | $`(-\infty, \infty)`$ |
| $`\dfrac{1}{1 - x}`$ | $`\displaystyle \sum_{k=0}^\infty x^k = 1 + x + x^2 + x^3 + \cdots`$ | $`(-1, 1)`$ |
| $`\ln(1 + x)`$ | $`\displaystyle \sum_{n=1}^\infty \frac{(-1)^{n-1} x^n}{n} = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots`$ | $`(-1, 1]`$ |

Each entry can be found from the definition. For $`e^x`$ every derivative equals $`1`$ at $`x = 0`$. For $`\sin x`$ the derivatives at $`0`$ run through the cycle $`0, 1, 0, -1`$, which is why only odd powers appear, with alternating signs. The fourth row is the geometric series itself, and the last row is obtained from it by integration, as shown in Part 3 below.

Two more series belong on the list. The arc tangent was found in Section 10.4:

```math
\tan^{-1} x = x - \frac{x^3}{3} + \frac{x^5}{5} - \frac{x^7}{7} + \cdots \qquad (-1 \le x \le 1)
```

And for any real exponent $`m`$ there is the **binomial series**, which Newton discovered:

```math
(1 + x)^m = 1 + mx + \frac{m(m - 1)}{2!}x^2 + \frac{m(m - 1)(m - 2)}{3!}x^3 + \cdots \qquad (|x| \lt 1)
```

When $`m`$ is a positive whole number the coefficients eventually vanish and this is the ordinary binomial expansion. Otherwise the series goes on forever.

---

## 3. Signature Derivations & Shortcuts (from Original Lecture Notes)

### Proof of Euler's Identity ($`e^{i\theta} = \cos\theta + i\sin\theta`$, Example 11)

Substituting $`x = i\theta`$ into the absolutely convergent series for $`e^x`$ and separating even and odd terms (using $`i^{2k} = (-1)^k`$ and $`i^{2k+1} = (-1)^k i`$):

```math
e^{i\theta} = \sum_{k=0}^\infty \frac{(i\theta)^{2k}}{(2k)!} + \sum_{k=0}^\infty \frac{(i\theta)^{2k+1}}{(2k+1)!} = \sum_{k=0}^\infty \frac{(-1)^k \theta^{2k}}{(2k)!} + i\sum_{k=0}^\infty \frac{(-1)^k \theta^{2k+1}}{(2k+1)!} = \cos\theta + i\sin\theta \quad \blacksquare
```

Euler's formula packs a great deal of trigonometry into the laws of exponents. Since $`e^{i(a + b)} = e^{ia}e^{ib}`$,

```math
\cos(a + b) + i\sin(a + b) = (\cos a + i\sin a)(\cos b + i\sin b)
```

and multiplying out the right-hand side and comparing real and imaginary parts gives both addition formulas at once:

```math
\cos(a + b) = \cos a\cos b - \sin a\sin b, \qquad \sin(a + b) = \sin a\cos b + \cos a\sin b
```

### Geometric, Substitution & Partial-Fraction Shortcuts

* **Example 5 & 6 ($`\ln(1 + x)`$ and Removable Discontinuity):** Integrating $`\frac{1}{1 + x} = \sum_{k=0}^\infty (-1)^k x^k`$ yields $`\ln(1 + x) = \sum_{n=1}^\infty (-1)^{n-1}\frac{x^n}{n}`$, and dividing by $`x`$ reveals $`\lim_{x \to 0}\frac{\ln(1+x)}{x} = 1`$.

* **Example 12 ("Eschew Obfuscation" — Unsimplified Derivatives):** For $`h(x) = (2x - 1)^{-2/3}`$ centered at $`x = 1`$, keeping factors unmultiplied reveals $`h^{(n)}(1) = (-1)^n \frac{2^n}{3^n} \cdot 2 \cdot 5 \cdots (3n - 1)`$:

```math
(2x - 1)^{-2/3} = 1 - \frac{4}{3}(x - 1) + \frac{20}{9}(x - 1)^2 - \frac{320}{81}(x - 1)^3 + \cdots
```

* **Examples 13 & 14 (Integrating the Gaussian $`\displaystyle \int_0^1 e^{-x^2}\,dx`$):** Substituting $`u = -x^2`$ into $`e^u`$ and integrating term-by-term:

```math
\int_0^1 e^{-x^2}\,dx = \sum_{k=0}^\infty \frac{(-1)^k}{k!(2k + 1)} = 1 - \frac{1}{3} + \frac{1}{10} - \frac{1}{42} + \frac{1}{216} - \frac{1}{1320} + \cdots
```

Since $`\frac{1}{1320} \lt 0.001`$, summing the first five terms gives $`\frac{5651}{7560} \approx 0.7475`$ (guaranteed within $`0.001`$ of the exact value).

* **Example 15 (Partial Fractions $`\to`$ Maclaurin Series):** Splitting $`\frac{x + 5}{x^2 + 5x + 6} = \frac{3}{x + 2} - \frac{2}{x + 3}`$ and expanding each term as a geometric series gives:

```math
\frac{x + 5}{x^2 + 5x + 6} = \frac{5}{6} - \frac{19}{36}x + \frac{65}{216}x^2 - \frac{211}{1296}x^3 + \cdots \qquad (|x| \lt 2)
```

* **Example 16 (Series Multiplication):**

```math
e^x \sin x = \left(1 + x + \frac{x^2}{2} + \cdots\right)\left(x - \frac{x^3}{6} + \cdots\right) = x + x^2 + \frac{x^3}{3} + \cdots
```

The moral of these examples is that derivatives are rarely the best way to find a Taylor series. A known series, combined with substitution, differentiation, integration or multiplication, usually gets there faster, and the answer is the same, because a function has only one power series about a given center.

### Example: Example 12 as a binomial series

With $`u = 2(x - 1)`$ we have $`2x - 1 = 1 + u`$, and the binomial series with $`m = -\tfrac{2}{3}`$ gives

```math
(1 + u)^{-2/3} = 1 - \frac{2}{3}u + \frac{\left(-\frac{2}{3}\right)\left(-\frac{5}{3}\right)}{2!}u^2 + \cdots = 1 - \frac{2}{3}u + \frac{5}{9}u^2 - \cdots
```

Putting $`u = 2(x - 1)`$ back gives $`1 - \dfrac{4}{3}(x - 1) + \dfrac{20}{9}(x - 1)^2 - \cdots`$, in agreement with Example 12, and it shows that the expansion is valid for $`|u| \lt 1`$, that is, for $`\dfrac{1}{2} \lt x \lt \dfrac{3}{2}`$.

### Example: A limit by series

Since $`\sin x = x - \dfrac{x^3}{6} + \dfrac{x^5}{120} - \cdots`$,

```math
\frac{x - \sin x}{x^3} = \frac{1}{6} - \frac{x^2}{120} + \cdots \longrightarrow \frac{1}{6} \qquad \text{as } x \to 0
```

L'Hôpital's Rule would have to be applied three times to reach the same answer. The series shows more than the limit: it shows how the quotient behaves near $`0`$.

### Example: Newton's kinetic energy inside Einstein's

In the theory of relativity a body of mass $`m`$ moving at speed $`v`$ has kinetic energy

```math
K = mc^2\left[\left(1 - \frac{v^2}{c^2}\right)^{-1/2} - 1\right]
```

where $`c`$ is the speed of light. For everyday speeds $`x = -\dfrac{v^2}{c^2}`$ is tiny, and the first two terms of the binomial series with exponent $`-\tfrac{1}{2}`$ give $`\left(1 - \dfrac{v^2}{c^2}\right)^{-1/2} \approx 1 + \dfrac{v^2}{2c^2}`$. Hence

```math
K \approx mc^2\cdot\frac{v^2}{2c^2} = \frac{1}{2}mv^2
```

the formula of Newtonian mechanics. The older theory is the first term of the Taylor series of the newer one, which is how physicists know that the two agree where they should.
