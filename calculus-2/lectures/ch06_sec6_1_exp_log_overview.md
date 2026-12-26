# Chapter 6, Section 6.1: Exponential and Logarithmic Functions (An Overview)

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

This section reviews exponential and logarithmic functions—two families of functions that are inverses of each other. They appear everywhere in nature and applied science: exponential functions govern the growth of bacteria in potato salad, radioactive decay, and compound interest; logarithmic functions describe cooling coffee and even the psychophysics of human sensation.

## 1. Exponential Functions

Polynomials raise a variable to a constant power (like $`x^8`$). Exponential functions raise a positive constant base to a variable power (like $`8^x`$). Despite looking similar, they behave very differently: **exponentials grow faster than any polynomial.**

* **Increasing exponential ($`a \gt 1`$):** For $`f(x) = 2^x`$, each time $`x`$ increases by $`1`$, $`f(x)`$ doubles.

* **Decreasing exponential ($`0 \lt a \lt 1`$):** For $`g(x) = 2^{-x} = \left(\frac{1}{2}\right)^x`$, each time $`x`$ increases by $`1`$, $`g(x)`$ decreases by half.

### Core Applied Models

* **Compound Interest ($`N`$ compoundings per year):**

```math
A(t) = A_0 \left(1 + \frac{r}{N}\right)^{Nt}
```

* **Continuous Compounding ($`N \to \infty`$):**

```math
A(t) = A_0 e^{rt}
```

* **Unconstrained Population Growth:** $`P(t) = P_0 e^{rt}`$

* **Radioactive Decay:** $`A(t) = A_0 e^{-rt}`$

---

## 2. Supplement: What Is $`e`$?

Most simply, $`e`$ is a real number—specifically a transcendental irrational number (like $`\pi`$):

```math
e \approx 2.71828182845904523536028747135266\ldots
```

It arises naturally when taking the limit of compound interest as the compounding frequency $`N \to \infty`$:

```math
e = \lim_{N \to \infty} \left(1 + \frac{1}{N}\right)^N
```

Three remarkable representations of $`e`$ and $`e^x`$ appear across mathematics:

1. **Infinite Series for $`e`$:**

```math
e = 1 + \frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \frac{1}{4!} + \cdots
```

2. **Power Series for $`e^x`$** (valid for all real and complex $`x`$, and even square matrices):

```math
e^x = \sum_{n=0}^{\infty} \frac{x^n}{n!}
```

3. **Euler's Identity:** Extending to the complex plane gives $`e^{i\theta} = \cos\theta + i\sin\theta`$. Setting $`\theta = \pi`$ yields the celebrated formula linking $`e, \pi, i, 0,`$ and $`1`$:

```math
e^{i\pi} + 1 = 0
```

---

## 3. Logarithmic Functions & Properties

Because $`y = a^x`$ ($`a \gt 0, a \neq 1`$) is one-to-one, it has an inverse function: the **logarithm base $`a`$**, written $`y = \log_a x`$. Its graph is the reflection of $`y = a^x`$ across the line $`y = x`$, so its domain is $`(0, \infty)`$ and its range is $`(-\infty, \infty)`$.

By the inverse-function cancellation identities:

```math
\log_a(a^x) = x \qquad \text{and} \qquad a^{\log_a x} = x
```

Equivalently: $`a^b = c \iff \log_a c = b`$.

### Essential Logarithm Rules

* **Basic values:** $`\log_a 1 = 0`$, $`\log_a a = 1`$, $`\log_a(a^n) = n`$

* **Product rule:** $`\log_a(bc) = \log_a b + \log_a c`$

* **Quotient rule:** $`\log_a\!\left(\frac{b}{c}\right) = \log_a b - \log_a c`$

* **Power rule:** $`\log_a(b^n) = n\log_a b`$

* **Change of base (logarithms):**

```math
\log_a w = \frac{\log_b w}{\log_b a} = \frac{\ln w}{\ln a}
```

* **Change of base (exponentials):**

```math
a^x = b^{x\log_b a} = e^{x\ln a}
```

---

## 4. Now Add a Pinch of Calculus…

Differentiating $`f(x) = a^x`$ directly from the limit definition:

```math
\begin{aligned}
f'(x) &= \lim_{h \to 0} \frac{a^{x+h} - a^x}{h} \\
&= a^x \cdot \lim_{h \to 0} \frac{a^h - 1}{h} \\
&= C a^x
\end{aligned}
```

where $`C = \lim_{h \to 0} \frac{a^h - 1}{h} = f'(0)`$ is a constant depending only on the base $`a`$. In words: **the rate of change of an exponential function is directly proportional to the function itself.**

Applying the inverse function derivative rule to $`a^{\log_a x} = x`$:

```math
\begin{aligned}
& C a^{\log_a x} \cdot \frac{d}{dx}\log_a x = 1 \\
&\implies Cx \cdot \frac{d}{dx}\log_a x = 1 \\
&\implies \frac{d}{dx}\log_a x = \frac{1}{Cx}
\end{aligned}
```

In Section 6.2, we will identify the exact value of that mysterious constant $`C`$.
