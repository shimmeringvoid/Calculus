# Chapter 10, Section 10.1: Sequences

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

A **sequence** is a succession of real numbers—equivalently, a function whose domain is the whole numbers $`\{0, 1, 2, 3, \dots\}`$, written using subscripts as $`\{a_n\}`$ (starting at $`n = 0`$ by default unless otherwise specified).

* **Example 1:** $`\left\{1, \frac{1}{2}, \frac{1}{4}, \frac{1}{8}, \dots\right\} \implies a_n = \frac{1}{2^n}`$ for $`n \ge 0`$.

* **Example 2:** Odd counting numbers $`\{1, 3, 5, 7, 9, \dots\} \implies b_n = 2n + 1`$ for $`n \ge 0`$.

A sequence can be specified in three ways: by listing enough terms to make the pattern plain, by a formula for the $`n`$th term, or by a rule that produces each term from the ones before it. Its graph is a row of separate points, one above each whole number, and the only limit that makes sense is the limit as $`n \to \infty`$: what the terms do in the long run.

---

## 1. Convergence, Limits & Limit Laws

A sequence $`\{a_n\}`$ **converges** to $`L`$ ($`\lim_{n \to \infty} a_n = L`$) if for every $`\varepsilon \gt 0`$, there exists an integer $`N`$ such that $`|L - a_n| \lt \varepsilon`$ for all $`n \ge N`$.

* **Example 3 ($`\varepsilon`$–$`N`$ Illustration):** For $`a_n = \frac{1}{2^n}`$ and $`\varepsilon = 10^{-6}`$, solving $`2^N \gt 10^6`$ gives $`N \gt \frac{\ln 10^6}{\ln 2} \approx 19.93`$, so $`N = 20`$ guarantees $`a_n \lt 10^{-6}`$ for all $`n \ge 20`$.

If $`a_n \to A`$ and $`b_n \to B`$, then limits obey linearity ($`c a_n \to cA`$, $`a_n + b_n \to A + B`$), products ($`a_n b_n \to AB`$), quotients ($`a_n / b_n \to A/B`$ for $`B \neq 0`$), and powers ($`a_n^p \to A^p`$ for $`p \gt 0, a_n \gt 0`$).

### Connecting Sequences to Continuous Functions

1. **Sampling a Function:** If $`a_n = f(n)`$ and $`\lim_{x \to \infty} f(x) = L`$, then $`\lim_{n \to \infty} a_n = L`$.

   * *Example 5:* $`a_n = \tan^{-1}(n) \to \frac{\pi}{2}`$.

   * *Example 8 (L'Hôpital's Rule on Sequences):* For $`a_n = \frac{\ln n}{\sqrt{n}}`$, applying L'Hôpital's Rule to $`f(x) = \frac{\ln x}{x^{1/2}}`$ gives $`\lim_{x \to \infty} \frac{1/x}{\frac{1}{2}x^{-1/2}} = \lim_{x \to \infty} \frac{2}{\sqrt{x}} = 0`$.

2. **Continuity Commutes with Limits:** If $`a_n \to L`$ and $`f`$ is continuous at $`L`$, then $`\lim_{n \to \infty} f(a_n) = f(L)`$.

   * *Example 7:* $`\lim_{n \to \infty} \tan(1/n) = \tan(0) = 0`$.

3. **Squeeze Theorem:** If $`a_n \le c_n \le b_n`$ and $`a_n \to L,\ b_n \to L`$, then $`c_n \to L`$.

   * *Example 6:* $`-\frac{1}{n} \le \frac{\sin n}{n} \le \frac{1}{n} \implies \lim_{n \to \infty} \frac{\sin n}{n} = 0`$.

In words, the definition says that the terms eventually come within any prescribed distance $`\varepsilon`$ of $`L`$, and then stay there. The first few terms, or the first few million, have no influence on the limit. A sequence that has no limit **diverges**, and it can do so in two ways: by growing without bound, like $`a_n = n^2`$, or by never settling down, like $`a_n = (-1)^n`$, which jumps between $`1`$ and $`-1`$ forever.

### Example: A quotient of polynomials

For a quotient of polynomials in $`n`$, divide the numerator and the denominator by the highest power of $`n`$ that appears, and then use the limit laws:

```math
\lim_{n \to \infty} \frac{2n^2 + 1}{7n^2 - 3n} = \lim_{n \to \infty} \frac{2 + \frac{1}{n^2}}{7 - \frac{3}{n}} = \frac{2 + 0}{7 - 0} = \frac{2}{7}
```

Only the leading terms matter in the end.

### Example: Two limits worth knowing

*The $`n`$th root of $`n`$.* Write $`n^{1/n} = e^{(\ln n)/n}`$. By L'Hôpital's Rule $`\dfrac{\ln x}{x} \to 0`$, and the exponential function is continuous, so

```math
\lim_{n \to \infty} \sqrt[n]{n} = e^0 = 1
```

*Compound interest again.* For any fixed $`x`$, let $`a_n = \left(1 + \dfrac{x}{n}\right)^n`$. Then $`\ln a_n = n\ln\!\left(1 + \dfrac{x}{n}\right)`$, and with $`h = \dfrac{1}{n}`$ this is $`\dfrac{\ln(1 + xh)}{h}`$, which tends to $`x`$ as $`h \to 0`$ by L'Hôpital's Rule. Therefore

```math
\lim_{n \to \infty} \left(1 + \frac{x}{n}\right)^n = e^x
```

With $`x = 1`$ this is the limit that defined $`e`$ in Section 6.1, and with $`x = -1`$ it is the limit $`e^{-1}`$ used in Section 10.3.

---

## 2. Monotone Convergence & Geometric Sequences

* **Monotone Convergence Theorem:** Every monotonically increasing sequence bounded above converges (to its least upper bound); every monotonically decreasing sequence bounded below converges (to its greatest lower bound).

### Example 9: The Geometric Sequence $`a_n = r^n`$

```math
\lim_{n \to \infty} r^n = \begin{cases} \infty & \text{if } r \gt 1 \\ 1 & \text{if } r = 1 \\ 0 & \text{if } |r| \lt 1 \\ \text{undefined (diverges)} & \text{if } r \le -1 \end{cases}
```

Each case can be understood. For $`0 \lt r \lt 1`$ the sequence $`r^n`$ is decreasing and bounded below by $`0`$, so by the Monotone Convergence Theorem it has a limit $`L`$. Since $`r^{n+1} = r\cdot r^n`$, taking the limit of both sides gives $`L = rL`$, and because $`r \ne 1`$ this forces $`L = 0`$. For $`-1 \lt r \lt 0`$ the terms alternate in sign while $`|r|^n \to 0`$. For $`r = -1`$ the sequence jumps between $`1`$ and $`-1`$, and for $`r \lt -1`$ it jumps between ever larger positive and negative values.

### Example: A sequence that has to converge

Let $`a_1 = \sqrt{2}`$ and $`a_{n+1} = \sqrt{2 + a_n}`$. The first few terms are

```math
1.4142, \quad 1.8478, \quad 1.9616, \quad 1.9904, \quad 1.9976, \quad \dots
```

The sequence is bounded above by $`2`$: if $`a_n \lt 2`$ then $`a_{n+1} = \sqrt{2 + a_n} \lt \sqrt{4} = 2`$. It is also increasing, because $`a_{n+1}^2 - a_n^2 = 2 + a_n - a_n^2 = (2 - a_n)(1 + a_n)`$ is positive as long as $`a_n \lt 2`$. By the Monotone Convergence Theorem it converges to some limit $`L`$. To find $`L`$, let $`n \to \infty`$ on both sides of the rule: $`L = \sqrt{2 + L}`$, so $`L^2 - L - 2 = 0`$, and the positive root is $`L = 2`$.

The theorem did the essential work. It guaranteed that a limit exists, and only then was it legitimate to solve for it.

---

## 3. Recursively Defined Sequences (Difference Equations)

Sequences can also be defined in terms of previous terms:

* **Fibonacci Sequence:** $`F_0 = 1,\ F_1 = 1,\ F_{n+2} = F_n + F_{n+1} \implies \{1, 1, 2, 3, 5, 8, 13, 21, 34, 55, \dots\}`$.

* **Monthly Compound Interest:** $`A_0 = P,\ A_{n+1} = \left(1 + \frac{r}{12}\right)A_n`$, whose closed-form solution is $`A_n = P\left(1 + \frac{r}{12}\right)^n`$.

Recursively defined sequences—**difference equations**—form the discrete counterpart to differential equations, and are central to modern digital computing and numerical modeling.

Two more recursions show how much a simple rule can produce.

**The golden ratio.** The ratios of consecutive Fibonacci numbers are

```math
\frac{1}{1},\ \frac{2}{1},\ \frac{3}{2},\ \frac{5}{3},\ \frac{8}{5},\ \frac{13}{8},\ \frac{21}{13},\ \dots \;=\; 1,\ 2,\ 1.5,\ 1.667,\ 1.6,\ 1.625,\ 1.615,\ \dots
```

Dividing $`F_{n+2} = F_{n+1} + F_n`$ by $`F_{n+1}`$ shows that if the ratios approach a limit $`\varphi`$, then $`\varphi = 1 + \dfrac{1}{\varphi}`$, so $`\varphi^2 - \varphi - 1 = 0`$ and

```math
\varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618
```

**Newton's method.** The iteration $`x_{n+1} = x_n - \dfrac{f(x_n)}{f'(x_n)}`$ of Calculus I is a recursively defined sequence. For $`f(x) = x^2 - 2`$ it reads $`x_{n+1} = \dfrac{1}{2}\left(x_n + \dfrac{2}{x_n}\right)`$, and its limit $`L`$ satisfies $`L = \dfrac{1}{2}\left(L + \dfrac{2}{L}\right)`$, that is, $`L^2 = 2`$.
