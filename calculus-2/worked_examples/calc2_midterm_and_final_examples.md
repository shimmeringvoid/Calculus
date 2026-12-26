# Calculus II — Additional Worked Examples (Legacy Midterms & Final)

---

### Example 1: Inverse Trig & Exponential Derivatives *(6B Final Exam, #1, #2, #5)*

1. If $`y = \sin^{-1}(5x^2)`$, then $`\dfrac{dy}{dx} = \dfrac{1}{\sqrt{1 - (5x^2)^2}} \cdot 10x = \boxed{\dfrac{10x}{\sqrt{1 - 25x^4}}}`$.

2. If $`f(x) = \tan^{-1}(1 + x^2)`$, then $`f'(x) = \dfrac{2x}{1 + (1 + x^2)^2} \implies f'(1) = \boxed{\dfrac{2}{5}}`$.

3. $`\dfrac{d}{dx}\,7^{\tan x} = \boxed{(\ln 7)\,7^{\tan x}\sec^2 x}`$.

---

### Example 2: CSI Time-of-Death (Newton's Law of Cooling) *(6B Final Exam, #9)*

**Problem:** CSI finds a body in a room with thermostat set to $`68^\circ\text{F}`$. At noon ($`t = 0`$), the body's temperature is $`70.5^\circ\text{F}`$; half an hour later ($`t = 0.5`$), it has cooled to $`69.3^\circ\text{F}`$. Assuming normal body temperature at death was $`98.6^\circ\text{F}`$, find the time of death to the nearest minute.

**Solution:**
By Newton's Law of Cooling, $`T(t) = T_{\text{env}} + (T_0 - T_{\text{env}})e^{kt} = 68 + 2.5e^{kt}`$.

1. At $`t = 0.5`$: $`69.3 = 68 + 2.5e^{0.5k} \implies e^{0.5k} = \dfrac{1.3}{2.5} \implies k = 2\ln(0.52) \approx -1.3079\text{ hr}^{-1}`$.

2. Setting $`T(t_d) = 98.6`$:

```math
\begin{aligned}
& 30.6 = 2.5e^{k t_d} \\
&\implies t_d = \frac{\ln(30.6 / 2.5)}{k} \\
&\qquad \approx -1.915\text{ hours} \\
&\qquad \approx -1\text{ hr } 55\text{ min}
\end{aligned}
```

Counting backward from 12:00 PM gives a time of death of **10:05 AM**.

---

### Example 3: Substitution with $`e^{x^3}`$ *(6B Final Exam, #11)*

**Problem:** Evaluate $`\displaystyle \int_0^{\sqrt[3]{\ln 2}} \frac{x^2 e^{x^3}}{e^{x^3} + 1}\,dx`$.

**Solution:**
Let $`u = e^{x^3} + 1`$, so $`du = 3x^2 e^{x^3}\,dx`$. When $`x = 0`$, $`u = 2`$; when $`x = \sqrt[3]{\ln 2}`$, $`u = 2 + 1 = 3`$.

```math
\frac{1}{3}\int_2^3 \frac{du}{u} = \frac{1}{3}\big(\ln 3 - \ln 2\big) = \boxed{\frac{1}{3}\ln\!\left(\frac{3}{2}\right)}
```

---

### Example 4: Alternating Series Error Bound *(6B Midterm II, #11)*

**Problem:** For an alternating series $`\sum_{n=1}^\infty (-1)^{n-1} a_n`$ with $`a_n \downarrow 0`$, the error $`|S - S_n|`$ is bounded by the magnitude of the first neglected term $`a_{n+1}`$. Find the smallest $`n`$ guaranteeing $`|S - S_n| \lt 10^{-3}`$ for $`\sum_{n=1}^\infty \dfrac{(-1)^{n-1}}{n^2}`$.

**Solution:**
Require $`a_{n+1} = \dfrac{1}{(n + 1)^2} \lt \dfrac{1}{1000} \implies (n + 1)^2 \gt 1000 \implies n + 1 \gt 31.62 \implies \boxed{n = 31}`$.

---

### Example 5: Polar Curve to Cartesian & Tangent Slope Two Ways *(6B Midterm II, #19 & #20)*

**Problem:** Convert the polar curve $`r = 2\cos\theta`$ to Cartesian form and find $`\dfrac{dy}{dx}`$ at $`(1, 1)`$ (i.e., $`\theta = \frac{\pi}{4}`$).

**Solution:**

* **Cartesian form:** Multiply by $`r`$: $`r^2 = 2r\cos\theta \implies x^2 + y^2 = 2x \implies \boxed{(x - 1)^2 + y^2 = 1}`$ (a circle of radius $`1`$ centered at $`(1, 0)`$).

* **Tangent slope at $`(1, 1)`$ (the quick way via implicit differentiation):**  
  $`2(x - 1) + 2y\dfrac{dy}{dx} = 0 \implies \dfrac{dy}{dx}\Big|_{(1,1)} = \dfrac{-(1 - 1)}{1} = \boxed{0}`$ (horizontal tangent at the top of the circle).
