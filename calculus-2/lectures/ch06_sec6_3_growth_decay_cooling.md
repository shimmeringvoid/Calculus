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

These are the *only* solutions. Suppose $`y`$ is any function with $`y' = ry`$. Then by the Product Rule

```math
\frac{d}{dt}\Big[y\,e^{-rt}\Big] = y'e^{-rt} - r\,y\,e^{-rt} = (y' - ry)\,e^{-rt} = 0
```

so $`y\,e^{-rt}`$ is a constant, say $`A`$, and $`y = Ae^{rt}`$. Every quantity whose rate of change is proportional to itself is an exponential function of time.

![An exponential growth curve and an exponential decay curve, with the decay curve marked at one and two half-lives.](../../figures/c2-growth-decay.svg)

*Figure. Solutions of y′ = ry. With r > 0 the quantity doubles in every stretch of length (ln 2)/r; with r < 0 it halves in every stretch of length (ln 2)/|r|, the half-life.*

**Doubling time and half-life.** A growing quantity doubles when $`e^{rT} = 2`$, that is, after a time

```math
T = \frac{\ln 2}{r}
```

which does not depend on the amount present: it takes as long to grow from $`1`$ to $`2`$ as from $`1000`$ to $`2000`$. Since $`\ln 2 \approx 0.693`$, a quantity growing at $`p`$ percent per unit of time doubles in about $`\dfrac{70}{p}`$ units, the bankers' "rule of 70". At 5% the rule predicts $`14`$ years, and Example 4 below finds $`13.86`$. For a decaying quantity ($`r \lt 0`$) the same computation gives the **half-life** $`\dfrac{\ln 2}{|r|}`$.

**Finding the rate from data.** If the quantity is $`y_1`$ at time $`t_1`$ and $`y_2`$ at time $`t_2`$, dividing $`y_2 = Ae^{rt_2}`$ by $`y_1 = Ae^{rt_1}`$ eliminates $`A`$:

```math
\frac{y_2}{y_1} = e^{r(t_2 - t_1)} \implies r = \frac{1}{t_2 - t_1}\ln\frac{y_2}{y_1}
```

Nearly every problem in this section comes down to these two steps: find $`r`$ from what is given, then solve $`y = Ae^{rt}`$ for whichever quantity is asked for.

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

Example 5 can be tested against the event. Mexico's census of 2020 counted $`126{,}014{,}024`$ people, within a tenth of one percent of the prediction. The agreement is closer than the model deserves, because Mexico's relative growth rate was falling throughout those years, and a constant rate is only an approximation.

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

In Examples 8 to 10 the rate $`r`$ is negative, and it is often simpler to bypass it. After a time $`t`$, a substance with half-life $`H`$ has been halved $`\dfrac{t}{H}`$ times, so

```math
A(t) = A_0\left(\frac{1}{2}\right)^{t/H}
```

In Example 9, $`\dfrac{1440}{110} \approx 13.09`$ half-lives have passed, and $`\left(\tfrac{1}{2}\right)^{13.09} \approx 0.0001146`$, as before. Radiocarbon dating (Example 10) runs the same formula backwards. The measured fraction $`\dfrac{0.97}{6.68} \approx 0.145`$ lies between $`\left(\tfrac{1}{2}\right)^2`$ and $`\left(\tfrac{1}{2}\right)^3`$, so the charcoal must be between two and three half-lives old, that is, between $`11{,}460`$ and $`17{,}190`$ years. The exact answer, $`15{,}951`$ years, is about $`2.78`$ half-lives.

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

Two checks on the formula. At $`t = 0`$ it gives $`T_a - (T_a - T_0) = T_0`$, the starting temperature, and as $`t \to \infty`$ the exponential dies away and $`T(t) \to T_a`$. The object never quite reaches the temperature of its surroundings, but the *difference* between the two decays exponentially, with its own half-life $`\dfrac{\ln 2}{r}`$. The same formula describes warming, when $`T_0 \lt T_a`$: a cold drink left in a warm room.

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

### Example: Cooling coffee

A cup of coffee at $`190^\circ\text{F}`$ is left in a $`70^\circ\text{F}`$ room. After $`5`$ minutes it has cooled to $`160^\circ\text{F}`$. When will it reach $`130^\circ\text{F}`$?

Here $`T_a = 70`$ and $`T_0 = 190`$, so the difference from room temperature starts at $`120^\circ`$:

```math
T(t) = 70 + 120\,e^{-rt}
```

After $`5`$ minutes the difference is $`90^\circ`$, so $`e^{-5r} = \dfrac{90}{120} = \dfrac{3}{4}`$ and $`r = \dfrac{1}{5}\ln\dfrac{4}{3} \approx 0.0575`$ per minute. The coffee is at $`130^\circ`$ when the difference has fallen to $`60^\circ`$, half of what it was at the start:

```math
e^{-rt} = \frac{1}{2} \implies t = \frac{\ln 2}{r} = \frac{5\ln 2}{\ln(4/3)} \approx 12.0\text{ minutes}
```

The first $`30^\circ`$ of cooling took $`5`$ minutes, and the next $`30^\circ`$ took $`7`$ more. Cooling slows as the coffee approaches the temperature of the room.

### Example: Saving at a steady rate

An account pays 5% interest compounded continuously, and money is deposited into it steadily at the rate of \$2,000 per year. Starting from nothing, how much is in the account after $`30`$ years?

The balance $`A(t)`$ grows for two reasons, interest and deposits:

```math
\frac{dA}{dt} = 0.05A + 2000 = 0.05\,(A + 40{,}000)
```

This is not quite $`y' = ry`$, but the device used for Newton's Law of Cooling works again. Let $`y = A + 40{,}000`$. Then $`y' = A' = 0.05y`$, so $`y = y(0)\,e^{0.05t} = 40{,}000\,e^{0.05t}`$, and

```math
A(t) = 40{,}000\big(e^{0.05t} - 1\big), \qquad A(30) = 40{,}000\big(e^{1.5} - 1\big) \approx \$139{,}267.56
```

The deposits themselves total only \$60,000. The rest is interest.
