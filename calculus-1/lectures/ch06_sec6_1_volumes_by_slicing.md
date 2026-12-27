# Chapter 6, Section 6.1: Volumes by Slicing (Cavalieri's Principle)

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Suppose a solid extends along the $`x`$-axis from $`x = a`$ to $`x = b`$, and $`A(x)`$ gives the area of the cross-section perpendicular to the $`x`$-axis at $`x`$. Slicing the solid into $`n`$ thin slabs of thickness $`\Delta x`$ and taking the limit $`n \to \infty`$ gives **Cavalieri's Principle**:

```math
V = \lim_{n \to \infty} \sum_{i=1}^{n} A(x_i)\,\Delta x = \int_a^b A(x)\,dx
```

The idea is the one behind the definite integral itself, moved up a dimension. An area was approximated by thin rectangles, each of height $`f(x)`$ and width $`\Delta x`$. A volume is approximated by thin slabs, each with face area $`A(x)`$ and thickness $`\Delta x`$. The whole difficulty of a volume problem lies in finding a formula for the cross-sectional area $`A(x)`$. After that, the calculation is an ordinary integral.

The principle is named for Bonaventura Cavalieri, a contemporary of Galileo, who observed that two solids with equal cross-sectional areas at every height have equal volumes, whatever their shapes. A stack of coins has the same volume whether it stands straight or leans.

---

## Worked Examples (from Original Lecture Notes)

1. **Volume of a Sphere of Radius $`R`$ (Example 2):**
   Place the sphere along $`[0, 2R]`$ on the $`x`$-axis. At position $`x`$, the circular slice has radius $`r`$ satisfying $`(R - x)^2 + r^2 = R^2 \implies r^2 = 2Rx - x^2`$, so $`A(x) = \pi(2Rx - x^2)`$:

```math
V = \int_0^{2R} \pi(2Rx - x^2)\,dx = \pi\left[Rx^2 - \frac{x^3}{3}\right]_0^{2R} = \pi\left(4R^3 - \frac{8R^3}{3}\right) = \frac{4}{3}\pi R^3
```

2. **Horn with $`A(x) = \pi x^4`$ on $`[0, 1]`$ (Example 3):**

```math
V = \int_0^1 \pi x^4\,dx = \frac{\pi}{5}
```

3. **Sinusoidal Cross-Section $`A(x) = \sin\!\left(\dfrac{\pi x}{10}\right)`$ on $`[0, 10]`$ (Example 4):**

```math
V = \int_0^{10} \sin\!\left(\frac{\pi x}{10}\right)dx = \left[-\frac{10}{\pi}\cos\!\left(\frac{\pi x}{10}\right)\right]_0^{10} = \frac{20}{\pi}
```

4. **Wavy Tube $`A(x) = \pi\big(2 + \sin(4\pi x)\big)`$ on $`[0, 2]`$ (Example 5):**

```math
V = \int_0^2 \pi\big(2 + \sin(4\pi x)\big)\,dx = \pi\left[2x - \frac{\cos(4\pi x)}{4\pi}\right]_0^2 = 4\pi
```

![A cone lying on its side, seen in profile, with one thin circular slice at distance x from the apex.](../../figures/c1-slice-cone.svg)

*Figure. Volume by slicing: cut the cone perpendicular to its axis. By similar triangles the slice at distance x from the apex is a disk of radius r = (R/h)x, and the volume is the integral of the disk areas.*

In the first example the sphere was placed so that $`x`$ runs from one pole to the other, and the radius of each slice came from the Pythagorean theorem. Placing the center at the origin works just as well: the slice at $`x`$ then has $`r^2 = R^2 - x^2`$ for $`-R \le x \le R`$, and $`\pi\int_{-R}^{R}(R^2 - x^2)\,dx`$ is again $`\tfrac{4}{3}\pi R^3`$.

In the last example the oscillating term contributes nothing, because over the interval $`[0, 2]`$ the function $`\sin(4\pi x)`$ completes whole periods. The wavy tube has the same volume as a straight cylinder of cross-section $`2\pi`$ and length $`2`$.

### Example: A pyramid

Find the volume of a pyramid of height $`h`$ whose base is a square of side $`s`$.

Measure $`x`$ downward from the apex. The cross-section at distance $`x`$ from the apex is a square, and by similar triangles its side is to $`s`$ as $`x`$ is to $`h`$. So its side is $`\dfrac{s}{h}x`$, its area is $`A(x) = \dfrac{s^2}{h^2}x^2`$, and

```math
V = \int_0^h \frac{s^2}{h^2}\,x^2\,dx = \frac{s^2}{h^2}\cdot\frac{h^3}{3} = \frac{1}{3}s^2 h
```

one third of the area of the base times the height. The Great Pyramid of Giza, originally about $`146`$ meters high on a base about $`230`$ meters square, therefore contains roughly $`\tfrac{1}{3}(230)^2(146)`$, or about $`2.6`$ million, cubic meters of stone.

### Example: A solid whose cross-sections are not circles

A solid has as its base the disk $`x^2 + y^2 \le 1`$, and every cross-section perpendicular to the $`x`$-axis is a square. Find its volume.

At position $`x`$ the base of the solid extends from $`y = -\sqrt{1 - x^2}`$ to $`y = \sqrt{1 - x^2}`$, so the square there has side $`2\sqrt{1 - x^2}`$ and area $`A(x) = 4(1 - x^2)`$:

```math
V = \int_{-1}^{1} 4(1 - x^2)\,dx = 4\left[x - \frac{x^3}{3}\right]_{-1}^{1} = \frac{16}{3}
```

Nothing was revolved, and no formula from geometry would have given this. The method needs only the areas of the slices.
