# Chapter 6, Section 6.3: Exponential Growth, Decay & Newton's Law of Cooling

**Course:** Open-Source Calculus II (Math B6B)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 1. The Differential Equation $`y' = ry`$

For any non-zero constants $`A`$ and $`r`$, differentiating $`y = Ae^{rt}`$ gives:

```math
\frac{dy}{dt} = r A e^{rt} = r y
```

This differential equation models any process whose rate of change is proportional to the quantity present—continuous compounding of interest, unconstrained population growth ($`r \gt 0`$), and radioactive decay ($`r \lt 0`$). Here $`A = y(0)`$ is the initial amount, and $`r = \frac{y'}{y}`$ is the constant **relative rate of change**.

![An exponential growth curve and an exponential decay curve, with the decay curve marked at one and two half-lives.](../../figures/c2-growth-decay.svg)

*Figure. Solutions of y′ = ry. With r > 0 the quantity doubles in every stretch of length (ln 2)/r; with r < 0 it halves in every stretch of length (ln 2)/|r|, the half-life.*

---

## 2. Worked Applications

### Continuous Compounding of Interest

1. **One cent for 2,110 years at $`r = 0.01`$:**

```math
A(2110) = 0.01 e^{(0.01)(2110)} = 0.01 e^{21.1} \approx \$14{,}575{,}167.96
```

2. **Present value for \$1,000,000 in 30 years at 8%:**

```math
A_0 e^{0.08(30)} = 1{,}000{,}000 \implies A_0 = \frac{1{,}000{,}000}{e^{2.4}} \approx \$90{,}717.95
```

3. **Rate needed to grow \$3,000 to \$300,000 in 25 years:**

```math
e^{25r} = 100 \implies r = \frac{\ln 100}{25} \approx 18.42\%
```

4. **Doubling time at $`5\%`$ continuous interest:**

```math
e^{0.05t} = 2 \implies t = \frac{\ln 2}{0.05} \approx 13.8629\text{ years}
```

### Unconstrained Population Growth

5. **Population of Mexico:** $`100{,}349{,}766`$ in 2000 and $`109{,}955{,}400`$ in 2008.

```math
\begin{aligned}
& r = \frac{1}{8}\ln\!\left(\frac{109{,}955{,}400}{100{,}349{,}766}\right) \approx 0.0114266 \\
&\implies A(20) \approx 126{,}115{,}034\text{ in 2020}
\end{aligned}
```

6. **Bacteria in potato salad:** Starting with $`50`$ bacteria doubling every $`43`$ minutes, find the count after $`6`$ hours ($`360`$ minutes).

```math
r = \frac{\ln 2}{43} \implies A(360) = 50 e^{360 r} \approx 16{,}566\text{ bacteria}
```

*(Be sure to refrigerate that potato salad!)*

7. **Doubling time from data:** $`123`$ bacteria grow to $`321`$ in $`60`$ minutes.

```math
\begin{aligned}
& r = \frac{1}{60}\ln\!\left(\frac{321}{123}\right) \approx 0.0159876 \\
&\implies t_{\text{double}} = \frac{\ln 2}{r} \approx 43\text{ min } 21\text{ sec}
\end{aligned}
```

### Radioactive Decay ($`r \lt 0`$)

8. **Half-life from decay data:** $`9.1\text{ g}`$ decays to $`5.3\text{ g}`$ in $`6`$ days.

```math
\begin{aligned}
& r = \frac{1}{6}\ln\!\left(\frac{5.3}{9.1}\right) \approx -0.090095 \\
&\implies t_{1/2} = \frac{\ln(0.5)}{r} \approx 7\text{ days } 16\text{ hr } 38\text{ min } 43\text{ sec}
\end{aligned}
```

9. **PET Scanner Isotope ($`^{18}\text{F}`$):** Half-life $`110`$ minutes; starting with $`1\text{ kg}`$, how much remains after $`24`$ hours ($`1440`$ minutes)?

```math
r = \frac{\ln(0.5)}{110} \implies A(1440) = e^{1440r} \approx 0.0001146\text{ kg} \approx 0.1146\text{ grams}
```

*(Not a very good shelf-life!)*

10. **Radiocarbon Dating (Lascaux Cave Paintings):** $`^{14}\text{C}`$ half-life is $`5730`$ years. Charcoal gives $`0.97`$ disintegrations/min vs. $`6.68`$ for living wood:

```math
r = \frac{\ln(0.5)}{5730}, \qquad t = \frac{\ln(0.97 / 6.68)}{r} \approx 15{,}951\text{ years old}
```

---

## 3. Newton's Law of Cooling

The rate of change of an object's temperature $`T(t)`$ is proportional to the difference between the ambient temperature $`T_a`$ and $`T(t)`$:

```math
T'(t) = r\big(T_a - T(t)\big)
```

Setting $`y(t) = T_a - T(t)`$ yields $`y' = -ry \implies y(t) = (T_a - T_0)e^{-rt}`$, giving:

```math
T(t) = T_a - (T_a - T_0)e^{-rt}
```

### Example 11 (CSI Time of Death)

A body is found in a $`62^\circ\text{F}`$ hotel room at $`70.4^\circ\text{F}`$ at 11:00 AM, and $`67.5^\circ\text{F}`$ one hour later. Assuming $`T_0 = 98.6^\circ\text{F}`$:

```math
T(t) = 62 + 36.6 e^{-rt}
```

At 11:00 AM ($`t`$ hours after death): $`e^{-rt} = \frac{8.4}{36.6}`$. One hour later: $`e^{-r(t+1)} = \frac{5.5}{36.6}`$. Dividing the two equations gives $`e^r = \frac{8.4}{5.5} = \frac{84}{55}`$, so $`r = \ln(84/55)`$. Solving for $`t`$:

```math
t = -\frac{\ln(8.4 / 36.6)}{\ln(84 / 55)} \approx 3.4755\text{ hours} \approx 3\text{ hr } 29\text{ min}
```

Time of death was approximately **7:31 AM**.
