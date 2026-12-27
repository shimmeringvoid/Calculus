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

Whatever the base, an exponential function obeys the **laws of exponents**:

```math
a^{x+y} = a^x a^y, \qquad (a^x)^y = a^{xy}, \qquad a^{-x} = \frac{1}{a^x}
```

The first of these says that *adding* to the input *multiplies* the output. That one property is the source of everything distinctive about exponential growth: equal steps in $`x`$ always multiply $`a^x`$ by the same factor. The base must be positive so that $`a^x`$ makes sense for every real $`x`$; a negative base would already fail at $`x = \tfrac{1}{2}`$.

To see how decisively an exponential outruns a polynomial, compare $`2^x`$ with $`x^{10}`$:

| $`x`$ | $`x^{10}`$ | $`2^x`$ |
|---|---|---|
| $`10`$ | $`10^{10}`$ | $`1024`$ |
| $`50`$ | about $`9.8 \times 10^{16}`$ | about $`1.1 \times 10^{15}`$ |
| $`59`$ | about $`5.1 \times 10^{17}`$ | about $`5.8 \times 10^{17}`$ |
| $`100`$ | $`10^{20}`$ | about $`1.3 \times 10^{30}`$ |

The polynomial has an enormous head start, but the exponential passes it just before $`x = 59`$ and is never caught again. By $`x = 100`$ it is ahead by a factor of more than ten billion.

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

In each formula $`A_0`$ (or $`P_0`$) is the amount at time $`t = 0`$, and $`r`$ is the rate per unit of time, written as a decimal. To see what the number of compoundings does, put \$1,000 in an account at 6% for 10 years:

| Compounded | $`N`$ | Amount after 10 years |
|---|---|---|
| yearly | $`1`$ | \$1,790.85 |
| monthly | $`12`$ | \$1,819.40 |
| daily | $`365`$ | \$1,822.03 |
| continuously | $`\infty`$ | \$1,822.12 |

Compounding more often helps, but less and less: the amounts close in on a ceiling, $`1000\,e^{0.6}`$. Where that ceiling comes from is the subject of the next part.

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

The limit is approached slowly:

| $`N`$ | $`1`$ | $`10`$ | $`100`$ | $`1000`$ | $`1{,}000{,}000`$ |
|---|---|---|---|---|---|
| $`\left(1 + \frac{1}{N}\right)^N`$ | $`2`$ | $`2.59374`$ | $`2.70481`$ | $`2.71692`$ | $`2.71828`$ |

This is the compound interest formula with $`A_0 = 1`$, $`r = 1`$ and $`t = 1`$: one dollar at 100% interest for one year grows to two dollars if the interest is compounded once, and to $`e`$ dollars, about \$2.72, if it is compounded continuously. For a general rate $`r`$, write $`N = rM`$. Then

```math
\left(1 + \frac{r}{N}\right)^{Nt} = \left[\left(1 + \frac{1}{M}\right)^{M}\right]^{rt} \longrightarrow e^{rt} \qquad \text{as } M \to \infty
```

which is where the continuous compounding formula $`A(t) = A_0 e^{rt}`$ comes from.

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

Of the three, the series is the practical way to compute $`e`$. Its first six terms already give $`2.71667`$, and its first ten give $`2.7182815`$, correct to seven figures, where the compound interest limit needed a million compoundings for five decimal places. Series of this kind are the subject of Chapter 10.

---

## 3. Logarithmic Functions & Properties

Because $`y = a^x`$ ($`a \gt 0, a \neq 1`$) is one-to-one, it has an inverse function: the **logarithm base $`a`$**, written $`y = \log_a x`$. Its graph is the reflection of $`y = a^x`$ across the line $`y = x`$, so its domain is $`(0, \infty)`$ and its range is $`(-\infty, \infty)`$.

By the inverse-function cancellation identities:

```math
\log_a(a^x) = x \qquad \text{and} \qquad a^{\log_a x} = x
```

Equivalently: $`a^b = c \iff \log_a c = b`$.

In other words, *a logarithm is an exponent*: $`\log_a c`$ is the power to which $`a`$ must be raised to produce $`c`$. So $`\log_2 8 = 3`$ because $`2^3 = 8`$, $`\log_{10} 0.001 = -3`$ because $`10^{-3} = 0.001`$, and $`\log_5 \tfrac{1}{25} = -2`$ because $`5^{-2} = \tfrac{1}{25}`$. Two bases have keys of their own on a calculator: $`\log`$ means $`\log_{10}`$, and $`\ln`$ means $`\log_e`$, the **natural logarithm**.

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

Each rule is a law of exponents read backwards. For the product rule, write $`b = a^m`$ and $`c = a^n`$, so that $`m = \log_a b`$ and $`n = \log_a c`$. Then $`bc = a^m a^n = a^{m+n}`$, which says precisely that $`\log_a(bc) = m + n`$. Logarithms turn multiplication into addition, and that is why they were invented, long before calculus, as an aid to computation.

There is no rule for the logarithm of a sum: $`\log_a(b + c)`$ is *not* $`\log_a b + \log_a c`$.

### Example: Solving for an exponent

Solve $`5^x = 12`$.

The unknown is in the exponent, and a logarithm brings it down. Taking the natural logarithm of both sides and using the power rule,

```math
x\ln 5 = \ln 12 \implies x = \frac{\ln 12}{\ln 5} \approx 1.544
```

This is the change of base formula at work: the answer is $`\log_5 12`$, computed with the $`\ln`$ key. As a check, $`5^{1.5} = 5\sqrt{5} \approx 11.18`$, a little under $`12`$, as it should be.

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

The constant can be estimated numerically by taking a small value of $`h`$, say $`h = 0.001`$:

| Base $`a`$ | $`2`$ | $`2.5`$ | $`3`$ |
|---|---|---|---|
| $`\dfrac{a^h - 1}{h}`$ | $`0.6934`$ | $`0.9167`$ | $`1.0992`$ |

For base $`2`$ the constant is less than $`1`$, and for base $`3`$ it is more than $`1`$. Somewhere between them there must be a base for which $`C`$ is exactly $`1`$, so that the function is its own derivative. That base turns out to be the number $`e`$.

Applying the inverse function derivative rule to $`a^{\log_a x} = x`$:

```math
\begin{aligned}
& C a^{\log_a x} \cdot \frac{d}{dx}\log_a x = 1 \\
&\implies Cx \cdot \frac{d}{dx}\log_a x = 1 \\
&\implies \frac{d}{dx}\log_a x = \frac{1}{Cx}
\end{aligned}
```

In Section 6.2, we will identify the exact value of that mysterious constant $`C`$.
