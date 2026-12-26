# Chapter 6, Section 6.1: Volumes by Slicing (Cavalieri's Principle)

**Course:** Open-Source Calculus I (Math B6A)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

Suppose a solid extends along the $`x`$-axis from $`x = a`$ to $`x = b`$, and $`A(x)`$ gives the area of the cross-section perpendicular to the $`x`$-axis at $`x`$. Slicing the solid into $`n`$ thin slabs of thickness $`\Delta x`$ and taking the limit $`n \to \infty`$ gives **Cavalieri's Principle**:

```math
V = \lim_{n \to \infty} \sum_{i=1}^{n} A(x_i)\,\Delta x = \int_a^b A(x)\,dx
```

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
