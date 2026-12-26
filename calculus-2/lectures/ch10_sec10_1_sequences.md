# Chapter 10, Section 10.1: Sequences

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

A **sequence** is a succession of real numbers—equivalently, a function whose domain is the whole numbers $`\{0, 1, 2, 3, \dots\}`$, written using subscripts as $`\{a_n\}`$ (starting at $`n = 0`$ by default unless otherwise specified).

* **Example 1:** $`\left\{1, \frac{1}{2}, \frac{1}{4}, \frac{1}{8}, \dots\right\} \implies a_n = \frac{1}{2^n}`$ for $`n \ge 0`$.

* **Example 2:** Odd counting numbers $`\{1, 3, 5, 7, 9, \dots\} \implies b_n = 2n + 1`$ for $`n \ge 0`$.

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

---

## 2. Monotone Convergence & Geometric Sequences

* **Monotone Convergence Theorem:** Every monotonically increasing sequence bounded above converges (to its least upper bound); every monotonically decreasing sequence bounded below converges (to its greatest lower bound).

### Example 9: The Geometric Sequence $`a_n = r^n`$

```math
\lim_{n \to \infty} r^n = \begin{cases} \infty & \text{if } r \gt 1 \\ 1 & \text{if } r = 1 \\ 0 & \text{if } |r| \lt 1 \\ \text{undefined (diverges)} & \text{if } r \le -1 \end{cases}
```

---

## 3. Recursively Defined Sequences (Difference Equations)

Sequences can also be defined in terms of previous terms:

* **Fibonacci Sequence:** $`F_0 = 1,\ F_1 = 1,\ F_{n+2} = F_n + F_{n+1} \implies \{1, 1, 2, 3, 5, 8, 13, 21, 34, 55, \dots\}`$.

* **Monthly Compound Interest:** $`A_0 = P,\ A_{n+1} = \left(1 + \frac{r}{12}\right)A_n`$, whose closed-form solution is $`A_n = P\left(1 + \frac{r}{12}\right)^n`$.

Recursively defined sequences—**difference equations**—form the discrete counterpart to differential equations, and are central to modern digital computing and numerical modeling.
