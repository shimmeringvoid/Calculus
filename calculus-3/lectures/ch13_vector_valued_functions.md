# Chapter 13: Vector-Valued Functions and Motion in Space

**Course:** Open-Source Calculus III / Vector Calculus (Math B6C)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## 13.1 Space Curves, Derivatives & Integrals

A point moving through space has three coordinates, each a function of time. Packaging the three functions into one vector lets us do calculus on the motion as a whole: one derivative gives the velocity, a second gives the acceleration, and Newton's laws become statements about vectors.

A **vector-valued function** $`\mathbf{r}(t) = \langle f(t), g(t), h(t) \rangle`$ traces a space curve in $`\mathbb{R}^3`$. Differentiation and integration operate component-wise:

* **Velocity:** $`\mathbf{v}(t) = \mathbf{r}'(t)`$ (speed $`v(t) = |\mathbf{v}(t)|`$)

* **Acceleration:** $`\mathbf{a}(t) = \mathbf{v}'(t) = \mathbf{r}''(t)`$

* **Jerk:** $`\mathbf{J}(t) = \mathbf{a}'(t) = \mathbf{r}'''(t)`$

### Curves as paths

The vector $`\mathbf{r}(t)`$ is the position vector of the moving point, and the curve is the path its tip traces. Three curves will serve as standing examples.

* The line $`\mathbf{r}(t) = \mathbf{r}_0 + t\mathbf{v}`$ of Chapter 12.

* The circle $`\mathbf{r}(t) = \langle \cos t,\ \sin t,\ 0 \rangle`$ in the $`xy`$-plane.

* The **helix** $`\mathbf{r}(t) = \langle \cos t,\ \sin t,\ t \rangle`$. Its shadow on the $`xy`$-plane goes round the unit circle while its height rises steadily, so it winds around a cylinder like the thread of a screw.

A curve and a parametrization of it are different things. The functions $`\langle \cos t, \sin t, 0 \rangle`$ and $`\langle \cos 2t, \sin 2t, 0 \rangle`$ trace the same circle, the second one twice as fast.

### The derivative is the velocity

The derivative of a vector function is defined by the same limit as in Calculus I,

```math
\mathbf{r}'(t) = \lim_{h \to 0} \frac{\mathbf{r}(t + h) - \mathbf{r}(t)}{h}
```

The numerator is the displacement during a short time $`h`$, a vector along a chord of the curve. Dividing by $`h`$ gives the average velocity, and in the limit the chord turns into the tangent. So $`\mathbf{r}'(t)`$ is a vector **tangent to the curve**, pointing in the direction of motion, and its length is the speed. Because limits are taken one component at a time, so are derivatives:

```math
\mathbf{r}'(t) = \langle f'(t),\ g'(t),\ h'(t) \rangle
```

Speed is a scalar and velocity is a vector. A car going round a circular track at a steady $`60`$ miles per hour has constant speed, but its velocity is changing all the time, and so it is accelerating.

#### Example 1: Velocity, speed and acceleration

For $`\mathbf{r}(t) = \langle t^2,\ t^3,\ 2t \rangle`$, find the velocity, speed and acceleration at $`t = 1`$, and the tangent line there.

Differentiating each component,

```math
\mathbf{v}(t) = \langle 2t,\ 3t^2,\ 2 \rangle, \qquad \mathbf{a}(t) = \langle 2,\ 6t,\ 0 \rangle
```

At $`t = 1`$ the point is $`(1, 1, 2)`$, the velocity is $`\mathbf{v}(1) = \langle 2, 3, 2 \rangle`$, the speed is $`\sqrt{4 + 9 + 4} = \sqrt{17}`$, and the acceleration is $`\mathbf{a}(1) = \langle 2, 6, 0 \rangle`$. The tangent line passes through the point in the direction of the velocity:

```math
\mathbf{L}(s) = \langle 1 + 2s,\ 1 + 3s,\ 2 + 2s \rangle
```

### Rules of differentiation

The familiar rules carry over, with one product rule for each kind of product:

```math
\big(f\,\mathbf{r}\big)' = f'\,\mathbf{r} + f\,\mathbf{r}', \qquad \big(\mathbf{r}_1 \cdot \mathbf{r}_2\big)' = \mathbf{r}_1' \cdot \mathbf{r}_2 + \mathbf{r}_1 \cdot \mathbf{r}_2', \qquad \big(\mathbf{r}_1 \times \mathbf{r}_2\big)' = \mathbf{r}_1' \times \mathbf{r}_2 + \mathbf{r}_1 \times \mathbf{r}_2'
```

In the last rule the order of the factors must be kept, since the cross product is not commutative.

One consequence of the dot-product rule is used again and again in this chapter.

> **Theorem (Constant length).** If $`|\mathbf{r}(t)|`$ is constant, then $`\mathbf{r}'(t)`$ is perpendicular to $`\mathbf{r}(t)`$ at every $`t`$.

The proof is one line. If $`\mathbf{r} \cdot \mathbf{r} = c^2`$, differentiating both sides gives $`2\,\mathbf{r} \cdot \mathbf{r}' = 0`$. The geometry is just as short: a point that stays at a fixed distance from the origin moves on a sphere, and motion on a sphere is always at right angles to the radius. The circle is the simplest case: $`\langle \cos t, \sin t, 0 \rangle \cdot \langle -\sin t, \cos t, 0 \rangle = 0`$.

### Integrals and motion

Integrals are also taken component by component, and each component brings its own constant of integration, so the constant is a vector $`\mathbf{C}`$. This is how motion is recovered from forces. Newton's second law gives the acceleration; one integration and the initial velocity give $`\mathbf{v}(t)`$; a second integration and the initial position give $`\mathbf{r}(t)`$.

#### Example 2: The flight of a ball

A ball is thrown from the origin with initial velocity $`\mathbf{v}(0) = \langle 48, 64 \rangle`$ feet per second. Gravity gives it the constant acceleration $`\mathbf{a} = \langle 0, -32 \rangle`$. Find its path, how long it is in the air, how far it travels and how high it rises.

Integrate the acceleration, and use $`\mathbf{v}(0)`$ to fix the constant:

```math
\mathbf{v}(t) = \langle 0, -32t \rangle + \mathbf{C} = \langle 48,\ 64 - 32t \rangle
```

Integrate again, with $`\mathbf{r}(0) = \langle 0, 0 \rangle`$:

```math
\mathbf{r}(t) = \langle 48t,\ 64t - 16t^2 \rangle
```

The ball is on the ground when $`64t - 16t^2 = 16t(4 - t) = 0`$, so it lands at $`t = 4`$ seconds, at a distance of $`48 \cdot 4 = 192`$ feet. It is highest when the vertical velocity $`64 - 32t`$ is zero, at $`t = 2`$, where its height is $`128 - 64 = 64`$ feet. It lands with velocity $`\langle 48, -64 \rangle`$ and speed $`\sqrt{48^2 + 64^2} = 80`$ feet per second, the speed with which it was thrown.

The horizontal and vertical motions never interact: the first is uniform and the second is free fall. Treating them together as one vector is what makes the calculation short.

## 13.2 Arc Length & Arc-Length Parametrization

How long is a curve? A car's odometer answers by adding up speed times time over the trip, and that is exactly the definition.

> **Formula (Arc length).**
>
> ```math
> L = \int_a^b |\mathbf{r}'(t)|\,dt, \qquad s(t) = \int_a^t |\mathbf{r}'(u)|\,du \implies \frac{ds}{dt} = |\mathbf{v}(t)|
> ```

During a short time $`dt`$ the point moves approximately along its tangent, through a distance $`|\mathbf{r}'(t)|\,dt`$. Adding those distances from $`t = a`$ to $`t = b`$ gives the length. In components the integrand is $`\sqrt{f'(t)^2 + g'(t)^2 + h'(t)^2}`$, the arc-length formula of Calculus II with one more term under the root.

The length belongs to the curve and not to the way it is traced. Going along the same path faster raises the speed and shortens the time by the same factor, so the integral does not change.

#### Example 3: One turn of a helix

Find the length of one turn of the helix $`\mathbf{r}(t) = \langle 3\cos t,\ 3\sin t,\ 4t \rangle`$, $`0 \le t \le 2\pi`$.

The velocity is $`\mathbf{r}'(t) = \langle -3\sin t,\ 3\cos t,\ 4 \rangle`$, and its length is

```math
|\mathbf{r}'(t)| = \sqrt{9\sin^2 t + 9\cos^2 t + 16} = \sqrt{25} = 5
```

The speed is constant, so $`L = \int_0^{2\pi} 5\,dt = 10\pi`$.

There is a pleasant check. Cut the cylinder on which the helix lies along a vertical line and unroll it flat. One turn of the helix becomes the hypotenuse of a right triangle whose legs are the circumference $`6\pi`$ and the rise $`8\pi`$, and $`\sqrt{(6\pi)^2 + (8\pi)^2} = 10\pi`$.

#### Example 4: A curve whose speed is a perfect square

Find the length of $`\mathbf{r}(t) = \langle e^t,\ e^{-t},\ \sqrt{2}\,t \rangle`$ for $`0 \le t \le 1`$.

Here $`\mathbf{r}'(t) = \langle e^t,\ -e^{-t},\ \sqrt{2} \rangle`$, and

```math
|\mathbf{r}'(t)|^2 = e^{2t} + e^{-2t} + 2 = \big(e^t + e^{-t}\big)^2
```

The square root comes out exactly, and

```math
L = \int_0^1 \big(e^t + e^{-t}\big)\,dt = \Big[e^t - e^{-t}\Big]_0^1 = e - \frac{1}{e} \approx 2.35
```

Most arc-length integrals cannot be evaluated in closed form, and must be done numerically. Examples in textbooks are chosen, like this one, so that the quantity under the root is a perfect square.

### The arc-length parameter

The function $`s(t)`$ in the box measures the distance travelled along the curve since time $`a`$. By the Fundamental Theorem of Calculus its derivative is the integrand, $`ds/dt = |\mathbf{v}(t)|`$: the rate at which distance accumulates is the speed.

Distance along the curve can itself be used as the parameter, in place of time. A curve described that way is **parametrized by arc length**, and it is traced at unit speed. For the helix of Example 3, $`s = 5t`$, so $`t = s/5`$ and

```math
\mathbf{r}(s) = \left\langle 3\cos\frac{s}{5},\ 3\sin\frac{s}{5},\ \frac{4s}{5} \right\rangle, \qquad \left|\frac{d\mathbf{r}}{ds}\right| = \sqrt{\frac{9}{25} + \frac{16}{25}} = 1
```

Solving for $`t`$ in terms of $`s`$ is rarely possible in practice. The arc-length parameter matters for a different reason: it describes the curve's shape with the speed of travel taken out. The two measures of shape in Section 13.4, curvature and torsion, are defined as rates of change *with respect to* $`s`$, and then converted to formulas in $`t`$ by the chain rule, using $`ds/dt = |\mathbf{v}|`$.

## 13.3 The Frenet-Serret Moving Frame $`(\mathbf{T}, \mathbf{N}, \mathbf{B})`$

The fixed directions $`\mathbf{i}`$, $`\mathbf{j}`$, $`\mathbf{k}`$ know nothing about a particular curve. A pilot thinks instead in directions that travel with the aircraft: straight ahead, toward the inside of the turn, and perpendicular to both. Those three directions form the **Frenet–Serret frame**.

At any regular point along a smooth curve, three mutually orthogonal unit vectors form an orthonormal frame that travels with the particle:

1. **Unit Tangent:** $`\mathbf{T}(t) = \dfrac{\mathbf{r}'(t)}{|\mathbf{r}'(t)|}`$

2. **Principal Unit Normal:** $`\mathbf{N}(t) = \dfrac{\mathbf{T}'(t)}{|\mathbf{T}'(t)|}`$ *(points toward the center of curvature)*

3. **Unit Binormal:** $`\mathbf{B}(t) = \mathbf{T}(t) \times \mathbf{N}(t)`$ *(orthogonal to the osculating plane)*

A point is *regular* when $`\mathbf{r}'(t) \neq \mathbf{0}`$, so that the direction of motion is defined.

### Why the three vectors are perpendicular

The unit tangent $`\mathbf{T}`$ is the velocity with its length removed: the direction of motion.

Since $`\mathbf{T}`$ has constant length $`1`$, the theorem of Section 13.1 says that $`\mathbf{T}'`$ is perpendicular to $`\mathbf{T}`$. A unit vector cannot change by getting longer or shorter, only by turning, and $`\mathbf{T}'`$ points in the direction toward which it turns. Dividing by its length gives the principal normal $`\mathbf{N}`$, which therefore points to the inside of the curve. (On a straight line $`\mathbf{T}`$ never turns, $`\mathbf{T}' = \mathbf{0}`$, and no normal is singled out.)

The binormal $`\mathbf{B} = \mathbf{T} \times \mathbf{N}`$ is perpendicular to the other two by the nature of the cross product, and it has length $`|\mathbf{T}|\,|\mathbf{N}|\sin 90^\circ = 1`$. So $`\mathbf{T}`$, $`\mathbf{N}`$, $`\mathbf{B}`$ are three perpendicular unit vectors, in right-handed order like $`\mathbf{i}`$, $`\mathbf{j}`$, $`\mathbf{k}`$.

![A helix winding around a vertical axis, with the unit tangent and unit normal vectors drawn at one point.](../../figures/c3-helix.svg)

*Figure. A helix with part of its moving frame: at every point the unit tangent T points along the motion and the unit normal N points toward the axis, the way the curve is turning.*

#### Example 5: The moving frame of a helix

Find $`\mathbf{T}`$, $`\mathbf{N}`$ and $`\mathbf{B}`$ for the helix $`\mathbf{r}(t) = \langle 3\cos t,\ 3\sin t,\ 4t \rangle`$.

From Example 3, $`\mathbf{r}'(t) = \langle -3\sin t,\ 3\cos t,\ 4 \rangle`$ and $`|\mathbf{r}'(t)| = 5`$, so

```math
\mathbf{T}(t) = \frac{1}{5}\langle -3\sin t,\ 3\cos t,\ 4 \rangle
```

Differentiate, and divide by the length:

```math
\mathbf{T}'(t) = \frac{1}{5}\langle -3\cos t,\ -3\sin t,\ 0 \rangle, \qquad |\mathbf{T}'(t)| = \frac{3}{5}, \qquad \mathbf{N}(t) = \langle -\cos t,\ -\sin t,\ 0 \rangle
```

The normal is horizontal and points from the helix straight back at the $`z`$-axis, as in the figure. Finally,

```math
\mathbf{B}(t) = \mathbf{T} \times \mathbf{N} = \frac{1}{5}\begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ -3\sin t & 3\cos t & 4 \\ -\cos t & -\sin t & 0 \end{vmatrix} = \frac{1}{5}\langle 4\sin t,\ -4\cos t,\ 3 \rangle
```

Its length is $`\tfrac{1}{5}\sqrt{16 + 9} = 1`$, as it must be.

### The planes of the frame

The plane through a point of the curve that contains $`\mathbf{T}`$ and $`\mathbf{N}`$ is the **osculating plane** ("kissing plane"). It is the plane that fits the curve best near that point, the plane in which the curve is momentarily turning. Its normal vector is $`\mathbf{B}`$. The plane perpendicular to the curve, with normal vector $`\mathbf{T}`$, is the **normal plane**.

#### Example 6: The osculating and normal planes of the helix

Find the osculating plane and the normal plane of the helix of Example 5 at the point where $`t = 0`$.

The point is $`(3, 0, 0)`$, and there $`\mathbf{T} = \langle 0, \tfrac{3}{5}, \tfrac{4}{5} \rangle`$ and $`\mathbf{B} = \langle 0, -\tfrac{4}{5}, \tfrac{3}{5} \rangle`$. Multiples of these, $`\langle 0, 3, 4 \rangle`$ and $`\langle 0, -4, 3 \rangle`$, serve equally well as normal vectors. By the plane formula of Section 12.5,

```math
\text{osculating plane: } -4y + 3z = 0, \qquad \text{normal plane: } 3y + 4z = 0
```

Both pass through $`(3, 0, 0)`$, since neither equation involves $`x`$.

### The Frenet–Serret formulas

As the point moves along the curve the frame turns, and the way it turns is governed by just two numbers, the curvature $`\kappa`$ and the torsion $`\tau`$ of the next section:

```math
\frac{d\mathbf{T}}{ds} = \kappa\,\mathbf{N}, \qquad \frac{d\mathbf{N}}{ds} = -\kappa\,\mathbf{T} + \tau\,\mathbf{B}, \qquad \frac{d\mathbf{B}}{ds} = -\tau\,\mathbf{N}
```

These are the **Frenet–Serret formulas**. The first says that $`\mathbf{T}`$ turns toward $`\mathbf{N}`$ at the rate $`\kappa`$; the third says that $`\mathbf{B}`$, and with it the osculating plane, tilts at the rate $`\tau`$. Together $`\kappa`$ and $`\tau`$ determine the shape of a curve completely.

## 13.4 Curvature, Torsion & Acceleration Components

### Curvature

* **Curvature** (rate at which the curve bends):

```math
\kappa(t) = \frac{|\mathbf{T}'(t)|}{|\mathbf{r}'(t)|} = \frac{|\mathbf{v}(t) \times \mathbf{a}(t)|}{|\mathbf{v}(t)|^3}
```

Curvature is defined as $`\kappa = |d\mathbf{T}/ds|`$: how fast the direction of the curve changes per unit of *distance* travelled. Measuring per unit distance, not per unit time, makes it a property of the curve alone; a tight bend is a tight bend at any speed. The chain rule converts it to the first formula above, since $`d\mathbf{T}/dt = (d\mathbf{T}/ds)(ds/dt)`$ and $`ds/dt = |\mathbf{r}'(t)|`$.

Two examples calibrate the idea. A straight line has $`\kappa = 0`$. A circle of radius $`R`$ has $`\kappa = 1/R`$ at every point: a small circle bends sharply, a large one gently. For any curve, $`\rho = 1/\kappa`$ is called the **radius of curvature**: it is the radius of the circle that best fits the curve at that point.

The second formula is the one to use in practice, because it needs only the velocity and the acceleration. It comes from differentiating $`\mathbf{v} = v\,\mathbf{T}`$, where $`v = |\mathbf{v}|`$ is the speed. By the product rule and the first Frenet–Serret formula,

```math
\mathbf{a} = \frac{dv}{dt}\,\mathbf{T} + v\,\frac{d\mathbf{T}}{dt} = \frac{dv}{dt}\,\mathbf{T} + \kappa v^2\,\mathbf{N}
```

Now take the cross product with $`\mathbf{v} = v\,\mathbf{T}`$. Since $`\mathbf{T} \times \mathbf{T} = \mathbf{0}`$ and $`\mathbf{T} \times \mathbf{N} = \mathbf{B}`$, what remains is $`\mathbf{v} \times \mathbf{a} = \kappa v^3\,\mathbf{B}`$, and taking lengths gives $`|\mathbf{v} \times \mathbf{a}| = \kappa v^3`$.

#### Example 7: The curvature of a helix, two ways

Find the curvature of the helix $`\mathbf{r}(t) = \langle 3\cos t,\ 3\sin t,\ 4t \rangle`$.

*From the definition.* Example 5 found $`|\mathbf{T}'(t)| = \tfrac{3}{5}`$ and $`|\mathbf{r}'(t)| = 5`$, so $`\kappa = \tfrac{3/5}{5} = \tfrac{3}{25}`$.

*From the velocity and acceleration.* Here $`\mathbf{v} = \langle -3\sin t,\ 3\cos t,\ 4 \rangle`$ and $`\mathbf{a} = \langle -3\cos t,\ -3\sin t,\ 0 \rangle`$, so

```math
\mathbf{v} \times \mathbf{a} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ -3\sin t & 3\cos t & 4 \\ -3\cos t & -3\sin t & 0 \end{vmatrix} = \langle 12\sin t,\ -12\cos t,\ 9 \rangle
```

Its length is $`\sqrt{144 + 81} = 15`$, and $`\kappa = \tfrac{15}{5^3} = \tfrac{3}{25}`$ again.

The curvature is the same at every point of the helix. Its radius of curvature is $`\tfrac{25}{3}`$, larger than the radius $`3`$ of the cylinder it winds around: stretching a circle out into a helix makes it bend more gently.

#### Example 8: The curvature of a parabola

For a plane curve $`y = f(x)`$, take $`\mathbf{r}(x) = \langle x,\ f(x),\ 0 \rangle`$. Then $`\mathbf{v} = \langle 1, f', 0 \rangle`$, $`\mathbf{a} = \langle 0, f'', 0 \rangle`$ and $`\mathbf{v} \times \mathbf{a} = \langle 0, 0, f'' \rangle`$, so the formula becomes

```math
\kappa(x) = \frac{|f''(x)|}{\big(1 + f'(x)^2\big)^{3/2}}
```

For the parabola $`y = x^2`$ this is $`\kappa(x) = \dfrac{2}{(1 + 4x^2)^{3/2}}`$. The curvature is greatest at the vertex, where $`\kappa(0) = 2`$ and the best-fitting circle has radius $`\tfrac{1}{2}`$, and it dies away toward zero as $`|x|`$ grows and the parabola straightens out.

### Torsion

* **Torsion** (rate at which the curve twists out of its osculating plane):

```math
\tau(t) = \frac{\big(\mathbf{v}(t) \times \mathbf{a}(t)\big) \cdot \mathbf{J}(t)}{|\mathbf{v}(t) \times \mathbf{a}(t)|^2}
```

A curve that lies in a plane has that plane as its osculating plane at every point, so $`\mathbf{B}`$ never changes and the torsion is zero. Torsion measures the failure of a curve to be flat. Notice that it takes the third derivative, the jerk $`\mathbf{J}`$, to detect it.

#### Example 9: The torsion of a helix

For the helix of Example 7, $`\mathbf{J}(t) = \mathbf{a}'(t) = \langle 3\sin t,\ -3\cos t,\ 0 \rangle`$, so

```math
(\mathbf{v} \times \mathbf{a}) \cdot \mathbf{J} = 36\sin^2 t + 36\cos^2 t + 0 = 36, \qquad \tau = \frac{36}{15^2} = \frac{4}{25}
```

The torsion is positive because this helix rises as it turns counterclockwise, like a right-handed screw. A left-handed helix has negative torsion. The third Frenet–Serret formula gives the same number: differentiating the binormal of Example 5, $`\mathbf{B}'(t) = \tfrac{1}{5}\langle 4\cos t,\ 4\sin t,\ 0 \rangle = -\tfrac{4}{5}\mathbf{N}`$, and dividing by $`ds/dt = 5`$ gives $`d\mathbf{B}/ds = -\tfrac{4}{25}\mathbf{N}`$.

### Tangential and normal components of acceleration

* **Tangential & Normal Acceleration:** $`\mathbf{a} = a_T\mathbf{T} + a_N\mathbf{N}`$, where:

```math
a_T = \frac{dv}{dt} = \frac{\mathbf{v} \cdot \mathbf{a}}{|\mathbf{v}|}, \qquad a_N = \kappa v^2 = \frac{|\mathbf{v} \times \mathbf{a}|}{|\mathbf{v}|}
```

This is the formula $`\mathbf{a} = \frac{dv}{dt}\mathbf{T} + \kappa v^2\mathbf{N}`$ derived above, and it says something that every passenger in a car has felt. Acceleration has exactly two parts.

* The **tangential component** $`a_T`$ is the rate of change of the *speed*. It is what presses you back into the seat when the driver speeds up, and it is negative under braking.

* The **normal component** $`a_N = \kappa v^2 = v^2/\rho`$ is due to the change of *direction*. It is what pushes you sideways in a turn, and it grows with the square of the speed and with the sharpness of the curve. It is never negative.

There is no component along $`\mathbf{B}`$: the acceleration always lies in the osculating plane. Since $`\mathbf{T}`$ and $`\mathbf{N}`$ are perpendicular unit vectors, the two components also satisfy $`|\mathbf{a}|^2 = a_T^2 + a_N^2`$, which gives a quick way to find $`a_N`$ once $`a_T`$ is known.

#### Example 10: Splitting an acceleration

Find the tangential and normal components of acceleration for $`\mathbf{r}(t) = \langle 2t,\ t^2,\ \tfrac{1}{3}t^3 \rangle`$, and the curvature.

The velocity is $`\mathbf{v} = \langle 2,\ 2t,\ t^2 \rangle`$, and the speed is a perfect square:

```math
v = \sqrt{4 + 4t^2 + t^4} = \sqrt{(t^2 + 2)^2} = t^2 + 2
```

So $`a_T = \dfrac{dv}{dt} = 2t`$. The acceleration is $`\mathbf{a} = \langle 0,\ 2,\ 2t \rangle`$, with $`|\mathbf{a}|^2 = 4 + 4t^2`$, and therefore

```math
a_N = \sqrt{|\mathbf{a}|^2 - a_T^2} = \sqrt{4 + 4t^2 - 4t^2} = 2
```

The curvature follows from $`a_N = \kappa v^2`$: $`\kappa = \dfrac{2}{(t^2 + 2)^2}`$.

The other formulas agree. The dot product gives $`a_T = \dfrac{\mathbf{v} \cdot \mathbf{a}}{|\mathbf{v}|} = \dfrac{4t + 2t^3}{t^2 + 2} = 2t`$, and the cross product $`\mathbf{v} \times \mathbf{a} = \langle 2t^2,\ -4t,\ 4 \rangle`$ has length $`2(t^2 + 2)`$, so $`a_N = \dfrac{2(t^2 + 2)}{t^2 + 2} = 2`$.

For the helix of Example 7 the speed is constant, so $`a_T = 0`$: all of the acceleration goes into turning, and $`a_N = \kappa v^2 = \tfrac{3}{25} \cdot 25 = 3`$, which is indeed $`|\mathbf{a}|`$.

*(Explore 3D helix trajectories and the moving Frenet-Serret frame interactively with Plotly in **Calculus III, Lab 1**.)*
