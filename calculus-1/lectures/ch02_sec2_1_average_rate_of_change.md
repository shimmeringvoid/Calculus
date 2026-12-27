# Chapter 2, Section 2.1: Average Rate of Change

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Calculus begins with a question about change. A car's odometer tells how far it has gone; how do we find out how fast it was going? The honest first answer is an *average*: distance divided by time. This short section makes that idea precise for any function, and sets up the one move, taking a limit, that turns an average rate into an instantaneous one.

## 1. Definition & Geometric Meaning

For a function $`f`$ defined on $`[a, b]`$, the **average rate of change** of $`f`$ over $`[a, b]`$ is:

```math
\text{Average Rate of Change} = \frac{f(b) - f(a)}{b - a}
```

Geometrically, this is the exact **slope of the secant line** connecting the points $`\big(a, f(a)\big)`$ and $`\big(b, f(b)\big)`$ on the graph of $`f`$.

### Example 1

What is the average rate of change of $`f(x) = x^2`$ over $`[1, 3]`$?

```math
\frac{f(3) - f(1)}{3 - 1} = \frac{3^2 - 1^2}{2} = \frac{8}{2} = 4
```

The units of an average rate of change are the units of the output divided by the units of the input. If $`f`$ is a distance in miles and $`x`$ is a time in hours, the rate is in miles per hour.

### Example: Average velocity

A ball dropped from a tall building falls $`s(t) = 16t^2`$ feet in $`t`$ seconds. Its average velocity over the time interval $`[1, 2]`$ is

```math
\frac{s(2) - s(1)}{2 - 1} = \frac{64 - 16}{1} = 48 \text{ feet per second}
```

Over shorter and shorter intervals beginning at $`t = 1`$, the average velocities settle down:

| Interval | $`[1, 2]`$ | $`[1, 1.5]`$ | $`[1, 1.1]`$ | $`[1, 1.01]`$ | $`[1, 1.001]`$ |
|---| :-: | :-: | :-: | :-: | :-: |
| Average velocity | $`48`$ | $`40`$ | $`33.6`$ | $`32.16`$ | $`32.016`$ |

The numbers are plainly approaching $`32`$. That limit is the *instantaneous* velocity at $`t = 1`$, the reading of a speedometer at that moment. Finding it without a table is the subject of the next section.

---

## 2. The Difference Quotient Form

Now let $`x = a`$ and $`b = x + h`$, where $`h = b - a`$ is a small horizontal step to the right of $`x`$. The slope of the secant line becomes the **difference quotient**:

```math
\frac{f(x + h) - f(x)}{h}
```

In Section 2.2, we take the limit of this expression as $`h \to 0`$—and **differential calculus is born!**

### Example: A difference quotient, simplified

For $`f(x) = x^2`$,

```math
\frac{f(x + h) - f(x)}{h} = \frac{(x + h)^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h
```

This one formula contains every average rate of change of $`x^2`$. With $`x = 1`$ and $`h = 2`$ it gives $`4`$, the answer to Example 1.

The cancellation of $`h`$ in the last step is the essential move. Before it, setting $`h = 0`$ would give the meaningless $`0/0`$. After it, nothing prevents us from letting $`h`$ shrink to zero, and what remains is $`2x`$.

---

## 3. Average Rate of Change of Linear Functions

For any straight non-vertical line $`f(x) = mx + b`$:

```math
\begin{aligned}
\frac{f(x + h) - f(x)}{h} &= \frac{\big[m(x + h) + b\big] - (mx + b)}{h} \\
&= \frac{mh}{h} \\
&= m
\end{aligned}
```

Both $`x`$ and $`h`$ cancel completely: for a linear function, **every** average rate of change equals the slope $`m`$.

This is the sense in which a straight line has *a* slope. For any other function the average rate of change depends on both $`x`$ and $`h`$, as $`2x + h`$ did for $`x^2`$, and the slope *at a point* has to be defined by a limit.
