#!/usr/bin/env python3
"""Draw the course figures and place them in the lecture notes.

    python3 tools/make_figures.py            # (re)draw every figure into figures/
    python3 tools/make_figures.py --place    # also insert each figure into its lecture file

A figure is placed once: a lecture file that already refers to it is left alone.
"""
from __future__ import annotations

import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figlib import Fig  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'figures')
pi, sin, cos, sqrt, exp, log = math.pi, math.sin, math.cos, math.sqrt, math.exp, math.log

FIGS = []  # (name, [(file, anchor)], caption, title, builder)
C1, C2, C3 = 'calculus-1/lectures/', 'calculus-2/lectures/', 'calculus-3/lectures/'


def figure(name, places, caption, title):
    if isinstance(places, tuple):
        places = [places]

    def deco(fn):
        FIGS.append((name, places, caption, title, fn))
        return fn
    return deco


# =============================== Calculus I ==================================

@figure('c1-even-odd', (C1 + 'ch01_sec1_1_functions_even_odd.md', '2. Odd Functions'),
        'An even function is its own mirror image in the y-axis; an odd function is unchanged by a half-turn about the origin.',
        'Graphs of y = x squared, which is even, and y = x cubed, which is odd.')
def _(n):
    F = Fig(n, (-2.5, 2.5), (-3.7, 4.5))
    F.axes(xt=[-2, -1, 1, 2], yt=[-2, 2, 4])
    F.curve(lambda x: x * x, -2.1, 2.1, 'c1').curve(lambda x: x ** 3, -1.54, 1.63, 'c2')
    F.line((-1.5, 2.25), (1.5, 2.25), 'c1 thin dash').pt(-1.5, 2.25).pt(1.5, 2.25)
    F.line((-1.2, -1.728), (1.2, 1.728), 'c2 thin dash').pt(-1.2, -1.728, 'p2').pt(1.2, 1.728, 'p2')
    F.label(-0.95, 3.6, 'y = x²  (even)', 'b', 'middle')
    F.label(1.25, -1.6, 'y = x³  (odd)', 'a', 'start', dx=6)
    return F


@figure('c1-one-sided', (C1 + 'ch01_sec1_2_one_sided_limits.md', '1. The Bug'),
        'Approaching x = 1 from the left the heights head for 1; from the right they head for 2. The one-sided limits disagree, so the two-sided limit does not exist.',
        'A piecewise graph with a jump at x = 1: the left branch approaches height 1 and the right branch starts at height 2.')
def _(n):
    F = Fig(n, (-1.6, 3.6), (-0.7, 3.3))
    F.axes(xt=[-1, 1, 2, 3], yt=[1, 2, 3])
    F.line((1, -0.7), (1, 3.3), 'c4 thin dot')
    F.curve(lambda x: x * x, -1.45, 1, 'c1').curve(lambda x: 3 - x, 1, 3.5, 'c2')
    F.pt(1, 1, 'o1').pt(1, 2, 'p2')
    F.label(-1.22, 2.05, 'y = x²', 'b', 'start', dx=10).label(2.05, 1.25, 'y = 3 − x', 'a', 'start', dx=4)
    F.label(1, 1, 'left-hand limit 1', 's b', 'end', dx=-12, dy=-12).label(1, 2, 'right-hand limit 2', 's a', 'start', dx=10, dy=-10)
    return F


@figure('c1-squeeze', (C1 + 'ch01_sec1_3_limits_squeeze_theorem.md', '3. The Squeeze Theorem'),
        'Trapped between −x² and x², the wildly oscillating x² sin(1/x) has nowhere to go but 0 as x → 0.',
        'The graph of x squared times sine of one over x, squeezed between the parabolas x squared and minus x squared.')
def _(n):
    F = Fig(n, (-0.42, 0.42), (-0.19, 0.19))
    F.axes(xt=[-0.4, -0.2, 0.2, 0.4], yt=[-0.1, 0.1])
    F.curve(lambda x: x * x, -0.42, 0.42, 'c2 dash', draw=False).curve(lambda x: -x * x, -0.42, 0.42, 'c2 dash', draw=False)
    g = lambda x: x * x * sin(1 / x) if abs(x) > 1e-4 else 0.0
    F.curve(g, -0.42, -0.004, 'c1 thin', n=2600).curve(g, 0.004, 0.42, 'c1 thin', n=2600)
    F.label(0.33, 0.118, 'y = x²', 'a', 'end', dx=-8, dy=-6).label(0.33, -0.118, 'y = −x²', 'a', 'end', dx=-8, dy=16)
    F.label(-0.19, 0.155, 'y = x² sin(1/x)', 'b', 'middle')
    return F


def _ivt_f(x):
    return 0.33 * (x - 1.6) ** 3 + 0.55 * x + 0.75


@figure('c1-ivt', (C1 + 'ch01_sec1_4_continuity_ivt.md', '3. The Intermediate Value Theorem'),
        'A continuous graph cannot get from height f(a) to height f(b) without crossing every level N in between.',
        'A continuous curve from the point a, f of a up to the point b, f of b, crossing the horizontal level N at x = c.')
def _(n):
    f, a, b, N = _ivt_f, 0.5, 3.1, 1.7
    lo, hi = a, b
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < N else (lo, mid)
    c = lo
    F = Fig(n, (-0.5, 3.7), (-0.4, 4.1))
    F.axes(xt=[a, c, b], yt=[f(a), N, f(b)], xlab={a: 'a', c: 'c', b: 'b'}, ylab={f(a): 'f(a)', N: 'N', f(b): 'f(b)'})
    F.line((0, N), (3.6, N), 'c2 thin dash').line((c, 0), (c, N), 'c2 thin dash')
    F.line((a, 0), (a, f(a)), 'c4 thin dot').line((b, 0), (b, f(b)), 'c4 thin dot')
    F.line((0, f(a)), (a, f(a)), 'c4 thin dot').line((0, f(b)), (b, f(b)), 'c4 thin dot')
    F.curve(f, a, b, 'c1').pt(a, f(a)).pt(b, f(b)).pt(c, N, 'p2')
    F.label(c, N, 'f(c) = N', 'a', 'end', dx=-10, dy=-10)
    return F


@figure('c1-secant-tangent', (C1 + 'ch02_sec2_2_the_derivative.md', '1. Limit Definition of the Derivative'),
        'Slide Q down the curve toward P: the secant lines swing into the tangent line, and their slopes approach the derivative.',
        'The parabola y = x squared with three secant lines through P = (1, 1) approaching the tangent line there.')
def _(n):
    f = lambda x: x * x
    F = Fig(n, (-0.6, 2.9), (-0.9, 5.6))
    F.axes(xt=[1, 2], yt=[1, 2, 3, 4, 5])
    for q, cls in ((2.3, 'c3 thin'), (1.85, 'c3 thin'), (1.4, 'c3 thin')):
        m = (f(q) - 1) / (q - 1)
        F.line((-0.2, 1 + m * (-1.2)), (2.75, 1 + m * 1.75), cls).pt(q, f(q), 'o1', r=3.6)
    F.line((0.05, 1 + 2 * (-0.95)), (2.75, 1 + 2 * 1.75), 'c2')
    F.curve(f, -0.55, 2.36, 'c1').pt(1, 1, 'p2', r=4.6)
    F.label(1, 1, 'P', 'a', 'end', dx=-9, dy=-7).label(2.3, f(2.3), 'Q', 'b', 'start', dx=9, dy=5)
    F.label(2.8, 2.55, 'tangent line, slope 2', 'a s', 'end').label(0.15, 4.3, 'secant lines', 'b s', 'start')
    return F


@figure('c1-no-derivative', (C1 + 'ch02_sec2_2_the_derivative.md', '3. Where the Derivative Fails to Exist'),
        'Two ways to be continuous and still have no derivative at 0: a corner (the one-sided slopes disagree) and a vertical tangent (the slope is infinite).',
        'The graphs of y = absolute value of 2x, with a corner at the origin, and y = cube root of x, with a vertical tangent there.')
def _(n):
    F = Fig(n, (-2.2, 2.2), (-1.7, 3.1))
    F.axes(xt=[-2, -1, 1, 2], yt=[-1, 1, 2, 3])
    cbrt = lambda x: math.copysign(abs(x) ** (1 / 3), x)
    F.curve(lambda x: abs(2 * x), -1.5, 1.5, 'c1').curve(cbrt, -2.15, 2.15, 'c2', n=900)
    F.label(-1.05, 2.1, 'y = |2x|', 'b', 'end', dx=-12).label(1.3, 1.1, 'y = x<tspan dy="-7" font-size="11.5">1/3</tspan>', 'a', 'start', dy=24)
    F.pt(0, 0, 'p4', r=3.6)
    return F


@figure('c1-implicit-circle', (C1 + 'ch03_sec3_4_implicit_differentiation.md', 'Worked Examples'),
        'On the circle x² + y² = 25 the tangent is perpendicular to the radius, so its slope is −x/y: at (3, 4) that is −3/4.',
        'A circle of radius 5 with the radius to the point (3, 4) and the tangent line there.')
def _(n):
    F = Fig(n, (-7, 7), (-5.9, 5.9), size=(560, 400), equal=True)
    F.axes()
    F.circle(0, 0, 5, 'c1', draw=True)
    F.line((0, 0), (3, 4), 'c4 thin dash').line((3 - 3.6, 4 + 2.7), (3 + 4.4, 4 - 3.3), 'c2')
    F.rightangle((3, 4), (-0.6, -0.8), (0.8, -0.6), s=0.55).pt(3, 4, 'p2')
    F.label(3, 4, '(3, 4)', 'a', 'start', dx=10, dy=-10).label(5.3, 2.3, 'slope −3/4', 'a s', 'start', dx=8, dy=-8)
    F.label(-3.5, -3.6, 'x² + y² = 25', 'b', 'end', dx=-12, dy=18)
    return F


@figure('c1-sine-cosine', (C1 + 'ch03_sec3_3_trig_derivatives.md', '2. Summary Table'),
        'At every x the slope of the sine curve is the height of the cosine curve: steepest (slope 1) at 0, flat at π/2, steepest downhill (slope −1) at π.',
        'The graphs of sine and cosine with short tangent segments on the sine curve at 0, pi over 2 and pi.')
def _(n):
    F = Fig(n, (-1.4, 7.1), (-1.6, 1.75), size=(600, 300))
    F.axes(xt=[pi / 2, pi, 3 * pi / 2, 2 * pi], yt=[-1, 1], xlab={pi / 2: 'π/2', pi: 'π', 3 * pi / 2: '3π/2', 2 * pi: '2π'})
    F.curve(sin, -1.3, 6.95, 'c1').curve(cos, -1.3, 6.95, 'c2')
    for x0 in (0, pi / 2, pi):
        m = cos(x0)
        F.line((x0 - 0.55, sin(x0) - 0.55 * m), (x0 + 0.55, sin(x0) + 0.55 * m), 'c4').pt(x0, sin(x0), 'p1', r=3.6).pt(x0, cos(x0), 'p2', r=3.6)
    F.label(2.35, 0.78, 'y = sin x', 'b', 'start', dx=6, dy=-4).label(5.75, 0.85, 'y = cos x', 'a', 'end', dx=-12, dy=-4)
    return F


@figure('c1-linearization', (C1 + 'ch04_sec4_1_linearization.md', 'Worked Examples'),
        'Near the point of tangency the tangent line is almost indistinguishable from the curve; the gap between them is the error of the linear approximation.',
        'The curve y = square root of x with its tangent line at x = 4, and the small gap between them at x = 6.')
def _(n):
    L = lambda x: 2 + (x - 4) / 4
    F = Fig(n, (-0.7, 9.6), (-0.45, 3.7))
    F.axes(xt=[1, 4, 6, 9], yt=[1, 2, 3])
    F.line((-0.5, L(-0.5)), (9.4, L(9.4)), 'c2').curve(sqrt, 0, 9.4, 'c1')
    F.line((6, sqrt(6)), (6, L(6)), 'c4 thick').line((4, 0), (4, 2), 'c4 thin dot').line((6, 0), (6, sqrt(6)), 'c4 thin dot')
    F.pt(4, 2, 'p2')
    F.label(8.2, sqrt(8.2), 'y = √x', 'b', 'start', dx=-8, dy=24).label(8.3, L(8.3), 'L(x) = 2 + ¼(x − 4)', 'a', 'end', dx=-2, dy=-12)
    F.label(6, 2.47, 'error', 's g', 'start', dx=9, dy=24)
    return F


@figure('c1-newton', (C1 + 'ch04_sec4_2_newtons_method.md', '1. The Newton Transform'),
        "Newton's method: follow the tangent line down to the axis, go straight up to the curve, and repeat. Here f(x) = x² − 2, so the iterates home in on √2.",
        'The parabola y = x squared minus 2 with two Newton steps starting from x = 2, landing at 1.5 and then near 1.417.')
def _(n):
    f = lambda x: x * x - 2
    x0 = 2.0
    x1 = x0 - f(x0) / (2 * x0)
    x2 = x1 - f(x1) / (2 * x1)
    F = Fig(n, (1.12, 2.16), (-0.5, 2.5))
    F.axes(xt=[x2, x1, x0], yt=[1, 2], xlab={x0: 'x₀', x1: 'x₁', x2: 'x₂'}, xl='')
    F.curve(f, 1.14, 2.1, 'c1')
    F.line((x0, 0), (x0, f(x0)), 'c4 thin dot').line((x1, 0), (x1, f(x1)), 'c4 thin dot')
    F.line((x0, f(x0)), (x1, 0), 'c2').line((x1, f(x1)), (x2, 0), 'c2')
    F.pt(x0, f(x0)).pt(x1, f(x1)).pt(x2, 0, 'p2', r=3.6).pt(x1, 0, 'p2', r=3.6)
    F.label(1.74, 0.96, 'tangent at x₀', 'a s', 'start', dx=12, dy=10).label(1.9, f(1.9), 'y = x² − 2', 'b', 'end', dx=-12, dy=-4)
    return F


@figure('c1-closest-point', (C1 + 'ch04_sec4_3_optimization.md', '3. Classic Optimization Examples'),
        'The closest point on a line: minimizing the squared distance from P = (1, 7) to the line y = 3x picks out the foot of the perpendicular, Q = (11/5, 33/5).',
        'The line y = 3x, the point P = (1, 7), and the perpendicular segment from P to the nearest point Q on the line.')
def _(n):
    F = Fig(n, (-2.2, 6.4), (-0.6, 8.6), size=(560, 400), equal=True)
    F.axes(xt=[1, 2, 3, 4, 5], yt=[2, 4, 6, 8])
    F.line((-0.2, -0.6), (2.87, 8.6), 'c1').line((1, 7), (2.2, 6.6), 'c2 dash')
    k = sqrt(10)
    F.rightangle((2.2, 6.6), (-1 / k, -3 / k), (-3 / k, 1 / k), s=0.3)
    F.pt(1, 7, 'p2').pt(2.2, 6.6)
    F.label(1, 7, 'P (1, 7)', 'a', 'end', dx=-10, dy=-6).label(2.2, 6.6, 'Q (11/5, 33/5)', 'b', 'start', dx=12, dy=6)
    F.label(1.2, 3.6, 'y = 3x', 'b', 'start', dx=12, dy=8)
    return F


@figure('c1-riemann', (C1 + 'ch05_sec5_2_definite_integrals.md', '1. Constructing the Riemann Sum'),
        'A midpoint Riemann sum with n = 8: each rectangle takes its height from the curve at the middle of its base. As n grows, the total area of the rectangles converges to the integral.',
        'Eight midpoint rectangles under the curve y = sin x + 1.5 between 0 and pi.')
def _(n):
    f = lambda x: sin(x) + 1.5
    F = Fig(n, (-0.35, 3.6), (-0.3, 2.95))
    F.axes(xt=[pi / 2, pi], yt=[1, 2], xlab={pi / 2: 'π/2', pi: 'π'})
    m, dx = 8, pi / 8
    for i in range(m):
        F.rect(i * dx, 0, dx, f((i + 0.5) * dx)).pt((i + 0.5) * dx, f((i + 0.5) * dx), 'p2', r=2.8)
    F.curve(f, -0.2, 3.45, 'c1')
    F.label(2.75, f(2.75), 'y = sin x + 1.5', 'b', 'start', dx=4, dy=-12)
    return F


def _cubic(x):
    return (x - 1) * (x - 4) * (x - 5)


@figure('c1-signed-area', (C1 + 'ch05_sec5_2_definite_integrals.md', '2. Signed Area'),
        'The integral counts area above the axis as positive and area below as negative. For f(x) = x³ − 10x² + 29x − 20 the region over [1, 4] counts +, the one over [4, 5] counts −.',
        'A cubic curve crossing the x-axis at 1, 4 and 5, with the region above the axis and the region below it shaded differently.')
def _(n):
    F = Fig(n, (0.2, 5.75), (-2.6, 7.4))
    F.axes(xt=[1, 2, 3, 4, 5], yt=[2, 4, 6])
    F.area(_cubic, 0, 1, 4, 'f1').area(_cubic, 0, 4, 5, 'f2').curve(_cubic, 0.72, 5.3, 'c1')
    F.label(2.4, 2.4, '+', 'b up', 'middle').label(4.52, -0.42, '−', 'a up', 'middle', dy=4)
    return F


@figure('c1-ftc', (C1 + 'ch05_sec5_3_fundamental_theorem.md', '2. FTC Part 1'),
        'Why the derivative of the area function is the integrand: nudging x by dx adds a sliver of area that is very nearly a rectangle, f(x) high and dx wide.',
        'The area under a curve from a to x, with a thin extra strip of width dx at its right-hand edge.')
def _(n):
    f = lambda t: 1.0 + 0.42 * sin(1.5 * t) + 0.12 * t
    a, x, dx = 0.6, 2.7, 0.16
    F = Fig(n, (-0.4, 4.1), (-0.3, 2.25))
    F.axes(xt=[a, x], yt=[1, 2], xlab={a: 'a', x: 'x'}, xl='t')
    F.area(f, 0, a, x, 'f1').area(f, 0, x, x + dx, 'f2s').curve(f, 0, 3.95, 'c1')
    F.label(1.6, 0.62, 'A(x) = ∫ₐˣ f(t) dt', 'b', 'middle').label(x + dx, 0.45, 'f(x)·dx', 'a', 'start', dx=10)
    F.label(3.6, f(3.6), 'y = f(t)', 'b s', 'end', dx=-6, dy=-14)
    return F


@figure('trapezoid-rule', [(C1 + 'ch05_sec5_5_numerical_integration.md', 'END'), (C2 + 'ch08_sec5_8_numerical_integration.md', '3. Worked Examples')],
        'The Trapezoidal Rule with n = 4 on ∫₁² dx/x = ln 2: straight chords replace the curve. Because 1/x is concave up, every chord lies above it and the estimate is slightly too big.',
        'Four trapezoids approximating the area under y = 1 over x from 1 to 2.')
def _(n):
    f = lambda x: 1 / x
    F = Fig(n, (0.78, 2.22), (-0.09, 1.16))
    F.axes(xt=[1, 1.25, 1.5, 1.75, 2], yt=[0.5, 1], xl='')
    xs = [1, 1.25, 1.5, 1.75, 2]
    for p, q in zip(xs, xs[1:]):
        F.region([(p, 0), (p, f(p)), (q, f(q)), (q, 0)], 'f2s')
    F.curve(f, 0.9, 2.15, 'c1')
    for p in xs:
        F.pt(p, f(p), 'p2', r=3.4)
    F.label(1.1, f(1.1), 'y = 1/x', 'b', 'start', dx=10, dy=-6)
    return F


@figure('c1-slice-cone', (C1 + 'ch06_sec6_1_volumes_by_slicing.md', 'Worked Examples'),
        'Volume by slicing: cut the cone perpendicular to its axis. By similar triangles the slice at distance x from the apex is a disk of radius r = (R/h)x, and the volume is the integral of the disk areas.',
        'A cone lying on its side, seen in profile, with one thin circular slice at distance x from the apex.')
def _(n):
    h, R, x = 4.0, 1.5, 2.6
    r = R * x / h
    F = Fig(n, (-0.6, 5.0), (-2.05, 2.05), size=(560, 330))
    F.axes(yl='')
    F.region([(0, 0), (h, R), (h, -R)], 'f1').poly([(h, R), (0, 0), (h, -R)], 'c1', draw=True).line((h, -R), (h, R), 'c1')
    F.rect(x - 0.06, -r, 0.12, 2 * r, 'f2s').line((x, 0), (x, r), 'c2')
    F.label(x, r / 2, 'r', 'a', 'end', dx=-8, dy=4).label(h, R / 2, 'R', 'b', 'start', dx=8)
    F.label(x, -r, 'x', 'a', 'middle', dy=20).label(h, -R, 'h', 'b', 'middle', dy=20)
    return F


@figure('c1-shell-washer', (C1 + 'ch06_sec6_2_volumes_of_revolution.md', 'Signature Comparison Example'),
        'One region, two ways to slice it for rotation about the y-axis: a vertical strip sweeps out a cylindrical shell (integrate in x); a horizontal strip sweeps out a washer (integrate in y).',
        'The region under y = x squared from 0 to 2 with one vertical strip and one horizontal strip, to be revolved about the y-axis.')
def _(n):
    F = Fig(n, (-1.0, 3.1), (-0.5, 4.7))
    F.axes(xt=[1, 2], yt=[1, 2, 3, 4])
    F.area(lambda x: x * x, 0, 0, 2, 'f1').curve(lambda x: x * x, 0, 2.1, 'c1').line((2, 0), (2, 4), 'c1')
    F.rect(1.2, 0, 0.13, 1.265 ** 2, 'f2s').rect(sqrt(2.6), 2.52, 2 - sqrt(2.6), 0.16, 'f2s')
    F.line((0, -0.5), (0, 4.7), 'c4 thick')
    F.label(0, 3.3, 'axis of rotation', 's g', 'end', dx=-10)
    F.label(1.2, 0.7, 'shell', 'a s', 'end', dx=-8).label(2, 2.6, 'washer', 'a s', 'start', dx=10, dy=5)
    F.label(1.55, 1.55 ** 2, 'y = x²', 'b', 'end', dx=-10, dy=-4)
    return F


# =============================== Calculus II =================================

@figure('c2-inverse-reflection', (C2 + 'ch04_sec4_3_inverse_functions.md', '1. Inverse Functions'),
        'Swapping the coordinates of every point reflects a graph across the line y = x. That is all an inverse function is: (2, 3) on f becomes (3, 2) on f⁻¹.',
        'A one-to-one function and its inverse, mirror images of each other in the line y = x.')
def _(n):
    f = lambda x: x ** 3 / 4 + x / 2
    F = Fig(n, (-4.6, 4.6), (-3.7, 3.7), size=(560, 400), equal=True)
    F.axes(xt=[-3, -2, -1, 1, 2, 3], yt=[-3, -2, -1, 1, 2, 3])
    F.line((-3.6, -3.6), (3.6, 3.6), 'c4 thin dash')
    F.curve(f, -2.2, 2.2, 'c1').param(f, lambda t: t, -2.2, 2.2, 'c2')
    F.line((2, 3), (3, 2), 'c4 thin dot').pt(2, 3).pt(3, 2, 'p2')
    F.label(2, 3, '(2, 3)', 'b s', 'end', dx=-9, dy=-4).label(3, 2, '(3, 2)', 'a s', 'start', dx=9, dy=12)
    F.label(-2.0, f(-2.0), 'y = f(x)', 'b', 'start', dx=12, dy=2).label(-4.4, -1.45, 'y = f⁻¹(x)', 'a', 'start')
    F.label(3.4, 3.4, 'y = x', 's g', 'end', dx=-8, dy=-8)
    return F


@figure('c2-arctan', (C2 + 'ch04_sec4_4_inverse_trig.md', '1. Derivations of the Six'),
        'Two inverse trigonometric graphs. arcsin lives only on [−1, 1] and its slope 1/√(1 − x²) blows up at the ends; arctan is defined everywhere and levels off at ±π/2, its slope 1/(1 + x²) dying away.',
        'The graphs of arcsine on the interval from minus 1 to 1 and of arctangent with its horizontal asymptotes at plus and minus pi over 2.')
def _(n):
    F = Fig(n, (-5.2, 5.2), (-2.05, 2.05), size=(600, 300))
    F.axes(xt=[-4, -2, -1, 1, 2, 4], yt=[])
    F.label(-5.1, pi / 2, 'π/2', 'up g s', 'start', dy=-7, halo=False).label(-5.1, -pi / 2, '−π/2', 'up g s', 'start', dy=17, halo=False)
    F.line((-5.2, pi / 2), (5.2, pi / 2), 'c4 thin dash').line((-5.2, -pi / 2), (5.2, -pi / 2), 'c4 thin dash')
    F.curve(math.atan, -5.1, 5.1, 'c1').curve(math.asin, -1, 1, 'c2', n=600).pt(-1, -pi / 2, 'p2', r=3.4).pt(1, pi / 2, 'p2', r=3.4)
    F.label(3.2, math.atan(3.2), 'y = arctan x', 'b', 'middle', dy=22).label(1.0, 1.33, 'y = arcsin x', 'a', 'start', dx=12)
    return F


@figure('c2-ln-area', (C2 + 'ch06_sec6_4_logarithms.md', '1. Defining'),
        'The natural logarithm as an area: ln x is the area under y = 1/t from 1 to x. Past 1 the area grows without bound, but more and more slowly.',
        'The curve y = 1 over t with the area between t = 1 and t = x shaded.')
def _(n):
    f = lambda t: 1 / t
    x = 3.2
    F = Fig(n, (-0.3, 5.3), (-0.25, 2.6))
    F.axes(xt=[1, x], yt=[1, 2], xlab={x: 'x'}, xl='t')
    F.area(f, 0, 1, x, 'f1').curve(f, 0.36, 5.15, 'c1')
    F.line((1, 0), (1, 1), 'c1 thin').line((x, 0), (x, f(x)), 'c1 thin')
    F.label(1.85, 0.2, 'area = ln x', 'b', 'middle').label(0.6, 1 / 0.6, 'y = 1/t', 'b', 'start', dx=10, dy=2)
    return F


@figure('c2-growth-decay', (C2 + 'ch06_sec6_3_growth_decay_cooling.md', '1. The Differential Equation'),
        'Solutions of y′ = ry. With r > 0 the quantity doubles in every stretch of length (ln 2)/r; with r < 0 it halves in every stretch of length (ln 2)/|r|, the half-life.',
        'An exponential growth curve and an exponential decay curve, with the decay curve marked at one and two half-lives.')
def _(n):
    r1, r2 = 0.42, -0.62
    hl = log(2) / abs(r2)
    F = Fig(n, (-0.4, 4.7), (-0.35, 4.6))
    F.axes(xt=[hl, 2 * hl], yt=[1, 2, 4], xlab={hl: 't½', 2 * hl: '2 t½'}, ylab={4: 'A₀', 2: 'A₀/2', 1: 'A₀/4'}, xl='t')
    F.line((0, 2), (hl, 2), 'c4 thin dot').line((hl, 0), (hl, 2), 'c4 thin dot').line((0, 1), (2 * hl, 1), 'c4 thin dot').line((2 * hl, 0), (2 * hl, 1), 'c4 thin dot')
    F.curve(lambda t: 4 * exp(r2 * t), 0, 4.6, 'c2').curve(lambda t: 0.75 * exp(r1 * t), 0, 4.3, 'c1')
    F.pt(hl, 2, 'p2').pt(2 * hl, 1, 'p2')
    F.label(3.4, 4 * exp(r2 * 3.4), 'decay, r < 0', 'a', 'middle', dy=-12).label(3.7, 0.75 * exp(r1 * 3.7), 'growth, r > 0', 'b', 'end', dx=-12, dy=-4)
    return F


@figure('c2-hyperbolic', (C2 + 'ch06_sec6_7_hyperbolic_functions.md', '1. Definitions'),
        'cosh and sinh are the even and odd parts of eˣ. For large x both hug ½eˣ; cosh bottoms out at 1, the shape of a hanging chain.',
        'The graphs of hyperbolic cosine and hyperbolic sine, with half of e to the x shown dashed.')
def _(n):
    F = Fig(n, (-2.7, 2.7), (-3.4, 4.1))
    F.axes(xt=[-2, -1, 1, 2], yt=[-2, 1, 2, 3])
    F.curve(lambda x: exp(x) / 2, -2.7, 2.1, 'c4 thin dash', draw=False)
    F.curve(math.cosh, -2.06, 2.06, 'c1').curve(math.sinh, -1.9, 2.02, 'c2')
    F.label(-1.75, math.cosh(-1.75), 'y = cosh x', 'b', 'end', dx=-8, dy=4).label(1.2, math.sinh(1.2), 'y = sinh x', 'a', 'start', dx=12, dy=16)
    F.label(-2.4, 0.05, 'y = ½eˣ', 's g', 'start', dy=-10)
    return F


@figure('c2-trig-sub-triangle', (C2 + 'ch07_sec7_3_trig_hyperbolic_substitutions.md', '2. Core Trigonometric Substitution Examples'),
        'The reference triangle for x = a sin θ. It turns the radical into a side, √(a² − x²) = a cos θ, and it is how every answer in θ gets translated back into x.',
        'A right triangle with hypotenuse a, opposite side x, adjacent side square root of a squared minus x squared, and angle theta.')
def _(n):
    F = Fig(n, (-0.7, 5.6), (-0.9, 3.7), size=(520, 340), equal=True)
    F.region([(0, 0), (4, 0), (4, 3)], 'f1').poly([(0, 0), (4, 0), (4, 3), (0, 0)], 'c1', draw=True)
    F.rightangle((4, 0), (-1, 0), (0, 1), s=0.3).arc(0, 0, 0.9, 0, math.atan2(3, 4), 'c2')
    F.label(1.1, 0.25, 'θ', 'a', 'start', dx=2, dy=-3).label(4, 1.5, 'x', 'b', 'start', dx=10, dy=5)
    F.label(2, 1.5, 'a', 'b', 'end', dx=-10, dy=-8).label(2, 0, '√(a² − x²)', 'b', 'middle', dy=24)
    return F


@figure('c2-improper', (C2 + 'ch07_sec7_5_improper_integrals.md', '2. Convergence'),
        'Both curves sink to zero, yet the areas out to infinity are utterly different: under 1/x² the total is exactly 1, under 1/x it is infinite. How fast the integrand decays is everything.',
        'The curves 1 over x and 1 over x squared from x = 1 onward, with the areas beneath them shaded.')
def _(n):
    F = Fig(n, (0.3, 7.3), (-0.09, 1.18), size=(600, 320))
    F.axes(xt=[1, 2, 3, 4, 5, 6, 7], yt=[0.5, 1], xl='')
    F.area(lambda x: 1 / x, 0, 1, 7.3, 'f2').area(lambda x: 1 / x ** 2, 0, 1, 7.3, 'f1')
    F.curve(lambda x: 1 / x, 0.86, 7.3, 'c2').curve(lambda x: 1 / x ** 2, 0.93, 7.3, 'c1').line((1, 0), (1, 1), 'c4 thin')
    F.label(4.0, 0.92, 'y = 1/x :  area ∞', 'a', 'start').label(4.0, 0.74, 'y = 1/x² :  area 1', 'b', 'start')
    return F


def _simp_f(x):
    return 1.25 + 0.75 * sin(1.35 * x) + 0.16 * x


@figure('c2-simpson', (C2 + 'ch08_sec5_8_numerical_integration.md', '1. The Three Classical Quadrature Rules'),
        "Simpson's Rule fits a parabola through each consecutive triple of sample points. The parabolas (dashed) follow the curve so closely that the error falls like 1/n⁴.",
        'A curve sampled at five points, with a dashed parabola through the first three points and another through the last three.')
def _(n):
    f = _simp_f
    F = Fig(n, (-0.5, 4.6), (-0.3, 3.0))
    xs = [0, 1, 2, 3, 4]
    F.axes(xt=xs[1:], yt=[1, 2], xlab={1: 'x₁', 2: 'x₂', 3: 'x₃', 4: 'x₄'}, xl='')
    for a in (0, 2):
        p0, p1, p2 = f(a), f(a + 1), f(a + 2)
        q = lambda x, a=a, p0=p0, p1=p1, p2=p2: p0 * (x - a - 1) * (x - a - 2) / 2 - p1 * (x - a) * (x - a - 2) + p2 * (x - a) * (x - a - 1) / 2
        F.area(q, 0, a, a + 2, 'f2').curve(q, a, a + 2, 'c2 dash', draw=False)
    for x in xs:
        F.line((x, 0), (x, f(x)), 'c4 thin dot')
    F.curve(f, -0.3, 4.4, 'c1')
    for x in xs:
        F.pt(x, f(x), 'p2', r=3.6)
    F.label(0, 0, 'x₀', 'up g s', 'middle', dy=19, halo=False)
    return F


@figure('c2-cycloid', (C2 + 'ch08_sec8_0_parametric_equations.md', '1. Fundamental Parametrizations'),
        'A curve no single formula y = f(x) describes comfortably: the cycloid x = t − sin t, y = 1 − cos t, traced by a point on the rim of a rolling wheel.',
        'Two arches of a cycloid with the rolling circle shown at one instant.')
def _(n):
    t0 = 2.2
    F = Fig(n, (-0.6, 13.4), (-0.55, 2.75), size=(640, 210), margin=(24, 12, 10, 26), equal=True)
    F.axes(xt=[2 * pi, 4 * pi], yt=[2], xlab={2 * pi: '2π', 4 * pi: '4π'})
    F.circle(t0, 1, 1, 'c4 thin').line((t0, 1), (t0 - sin(t0), 1 - cos(t0)), 'c4 thin')
    F.param(lambda t: t - sin(t), lambda t: 1 - cos(t), 0, 4 * pi, 'c1', n=500)
    F.pt(t0 - sin(t0), 1 - cos(t0), 'p2').pt(t0, 1, 'p4', r=2.6)
    return F


@figure('c2-arc-length', (C2 + 'ch08_sec8_2_arc_length.md', '1. Arc Length Formulas'),
        'Arc length from Pythagoras: replace the curve by short chords. Each chord is the hypotenuse of a tiny right triangle, ds² = dx² + dy², and the length is the integral of ds.',
        'A curve approximated by five straight chords, one of them shown as the hypotenuse of a small right triangle with legs dx and dy.')
def _(n):
    f = lambda x: 0.36 * x * x + 0.3
    F = Fig(n, (-0.4, 3.6), (-0.3, 4.3))
    F.axes(xt=[], yt=[])
    xs = [0.2 + 0.6 * i for i in range(6)]
    F.curve(f, 0.1, 3.3, 'c1')
    F.poly([(x, f(x)) for x in xs], 'c2 thin')
    a, b = xs[3], xs[4]
    F.region([(a, f(a)), (b, f(a)), (b, f(b))], 'f2').line((a, f(a)), (b, f(a)), 'c4 thin').line((b, f(a)), (b, f(b)), 'c4 thin')
    for x in xs:
        F.pt(x, f(x), 'p2', r=3.3)
    F.label((a + b) / 2, f(a), 'dx', 's', 'middle', dy=18).label(b, (f(a) + f(b)) / 2, 'dy', 's', 'start', dx=8, dy=5)
    F.label((a + b) / 2, (f(a) + f(b)) / 2, 'ds', 'a', 'end', dx=-10, dy=-6)
    return F


@figure('c2-rose', (C2 + 'ch09_sec9_2_polar_graphs.md', '2. Gallery of Classic Polar Curves'),
        'The four-leaved rose r = cos 2θ on a polar grid. One petal is traced as θ runs from −π/4 to π/4, and its area, ½∫r² dθ, comes to π/8.',
        'A four-petal rose curve drawn on polar graph paper, with one petal shaded.')
def _(n):
    F = Fig(n, (-1.5, 1.5), (-1.22, 1.22), size=(520, 420), margin=(14, 14, 14, 14), equal=True)
    for rr in (0.5, 1.0):
        F.circle(0, 0, rr, 'gr')
    for k in range(12):
        t = k * pi / 6
        F.poly([(0, 0), (1.16 * cos(t), 1.16 * sin(t))], 'gr')
    r = lambda t: cos(2 * t)
    petal = [(r(t) * cos(t), r(t) * sin(t)) for t in [-pi / 4 + i * (pi / 2) / 80 for i in range(81)]]
    F.region(petal, 'f1')
    F.param(lambda t: r(t) * cos(t), lambda t: r(t) * sin(t), 0, 2 * pi, 'c1', n=600)
    F.label(1.0, 0, '1', 'up g s', 'start', dx=5, dy=16, halo=False).label(0.5, 0, '½', 'up g s', 'start', dx=3, dy=16, halo=False)
    F.label(0.72, -0.78, 'r = cos 2θ', 'b', 'start', dx=6)
    for k, lab in ((1, 'π/6'), (2, 'π/3'), (3, 'π/2')):
        t = k * pi / 6
        F.label(1.23 * cos(t), 1.23 * sin(t), lab, 'up g s', 'middle', dy=4, halo=False)
    return F


@figure('c2-polar-area', (C2 + 'ch09_sec9_3_polar_calculus.md', '2. Area in Polar Coordinates'),
        'Polar area is built from thin sectors, not thin rectangles. A sector of radius r and angle dθ has area ½r² dθ, which is where the formula A = ½∫r² dθ comes from.',
        'A polar curve with the region it encloses between two rays shaded and one thin sector of angle d-theta picked out.')
def _(n):
    r = lambda t: 1.15 + 0.55 * cos(1.4 * t - 0.3)
    al, be, t0, dt = 0.25, 1.35, 0.78, 0.13
    F = Fig(n, (-0.5, 2.1), (-0.3, 1.9), size=(520, 400), equal=True)
    F.axes(xt=[], yt=[])
    ts = [al + (be - al) * i / 60 for i in range(61)]
    F.region([(0, 0)] + [(r(t) * cos(t), r(t) * sin(t)) for t in ts], 'f1')
    ss = [t0 + dt * i / 8 for i in range(9)]
    F.region([(0, 0)] + [(r(t) * cos(t), r(t) * sin(t)) for t in ss], 'f2s', layer='front')
    F.param(lambda t: r(t) * cos(t), lambda t: r(t) * sin(t), al - 0.2, be + 0.2, 'c1')
    F.line((0, 0), (r(al) * cos(al), r(al) * sin(al)), 'c4 thin').line((0, 0), (r(be) * cos(be), r(be) * sin(be)), 'c4 thin')
    F.label(1.25, 0.24, 'θ = α', 's g', 'start', dx=4, dy=14).label(0.22, 1.16, 'θ = β', 's g', 'end', dx=-8, dy=-4)
    F.label(0.62, 0.72, '½ r² dθ', 'a', 'end', dx=-16, dy=-8).label(1.45, 1.1, 'r = f(θ)', 'b', 'start', dx=8)
    return F


@figure('c2-partial-sums', (C2 + 'ch10_sec10_2_infinite_series.md', '1. The Geometric Series'),
        "Zeno's walk: ½ + ¼ + ⅛ + ⋯. Each term covers half the distance that remains, so the partial sums climb toward 1 and never pass it. The sum of a series is the limit of its partial sums.",
        'The partial sums of one half plus one quarter plus one eighth and so on, plotted as points rising toward the line y = 1.')
def _(n):
    F = Fig(n, (-0.5, 9.5), (-0.1, 1.22), size=(560, 320))
    F.axes(xt=list(range(1, 10)), yt=[0.5, 1], xl='n', yl='Sₙ')
    F.line((0, 1), (9.5, 1), 'c2 dash')
    for k in range(1, 10):
        s = 1 - 0.5 ** k
        F.line((k, 0), (k, s), 'c3 thin').pt(k, s)
    F.label(8.9, 1, 'limit 1', 'a s', 'end', dy=-9)
    return F


@figure('c2-taylor-sine', (C2 + 'ch10_sec10_5_taylor_series.md', '1. Taylor Polynomials'),
        'Taylor polynomials of sin x centered at 0. Each new term buys agreement over a wider interval: T₁ is the tangent line, and T₇ stays close out to about ±π.',
        'The sine curve together with its Taylor polynomials of degrees 1, 3, 5 and 7.')
def _(n):
    def T(k):
        return lambda x: sum((-1) ** j * x ** (2 * j + 1) / math.factorial(2 * j + 1) for j in range((k + 1) // 2))
    F = Fig(n, (-6.9, 6.9), (-2.45, 2.45), size=(620, 330))
    F.axes(xt=[-2 * pi, -pi, pi, 2 * pi], yt=[-1, 1], xlab={-2 * pi: '−2π', -pi: '−π', pi: 'π', 2 * pi: '2π'})
    for k, cls in ((1, 'c3 thin'), (3, 'c3 thin'), (5, 'c2 thin'), (7, 'c2')):
        F.curve(T(k), -6.9, 6.9, cls, n=700)
    F.curve(sin, -6.9, 6.9, 'c4 thick', draw=False)
    F.label(1.9, 2.0, 'T₁', 'b s', 'start', dx=6).label(3.05, -2.05, 'T₃', 'b s', 'start', dx=6)
    F.label(4.35, 2.0, 'T₅', 'a s', 'start', dx=6).label(5.75, -2.05, 'T₇', 'a s', 'start', dx=4)
    F.label(-5.6, sin(-5.6), 'sin x', 's', 'middle', dy=-12)
    return F


# =============================== Calculus III ================================

@figure('c3-projection', (C3 + 'ch12_vectors_3d_geometry.md', '12.3 Dot Product'),
        'The projection of A onto B is the shadow A casts on the line of B. Its length is |A| cos θ = (A·B)/|B|, and what is left over is perpendicular to B.',
        'Two vectors A and B from a common point, with the projection of A onto B and the perpendicular dropped from the tip of A.')
def _(n):
    A, B = (3.0, 3.2), (5.6, 1.12)
    k = (A[0] * B[0] + A[1] * B[1]) / (B[0] ** 2 + B[1] ** 2)
    Pr = (k * B[0], k * B[1])
    nb = math.hypot(*B)
    u = (B[0] / nb, B[1] / nb)
    F = Fig(n, (-0.6, 6.3), (-0.8, 3.9), size=(560, 370), equal=True)
    F.line(A, Pr, 'c4 thin dash').rightangle(Pr, (-u[0], -u[1]), (-u[1], u[0]), s=0.26)
    F.arrow((0, 0), B, 'c4', 'k').arrow((0, 0), Pr, 'c2 thick', 'a').arrow((0, 0), A, 'c1', 'b')
    F.arc(0, 0, 0.85, math.atan2(B[1], B[0]), math.atan2(A[1], A[0]), 'c4 thin')
    F.label(A[0], A[1], 'A', 'b', 'start', dx=8, dy=-4).label(B[0], B[1], 'B', '', 'start', dx=9, dy=6)
    F.label(Pr[0] / 2, Pr[1] / 2, 'proj', 'a', 'middle', dy=26).label(1.0, 0.62, 'θ', 's', 'start', dx=6)
    return F


@figure('c3-cross-area', (C3 + 'ch12_vectors_3d_geometry.md', '12.4 Cross Product'),
        'The length of A × B is the area of the parallelogram on A and B: base |A| times height |B| sin θ. The vector itself points straight out of the page.',
        'A parallelogram spanned by vectors A and B, with its height drawn in.')
def _(n):
    A, B = (4.4, 0.0), (1.5, 2.6)
    F = Fig(n, (-0.7, 6.6), (-0.8, 3.4), size=(560, 330), equal=True)
    F.region([(0, 0), A, (A[0] + B[0], B[1]), B], 'f1').poly([A, (A[0] + B[0], B[1]), B], 'c3 thin dash')
    F.line((B[0], 0), B, 'c2 dash').rightangle((B[0], 0), (1, 0), (0, 1), s=0.22)
    F.arrow((0, 0), A, 'c1', 'b').arrow((0, 0), B, 'c1', 'b').arc(0, 0, 0.7, 0, math.atan2(B[1], B[0]), 'c4 thin')
    F.label(A[0], 0, 'A', 'b', 'start', dx=8, dy=6).label(B[0], B[1], 'B', 'b', 'end', dx=-8, dy=-6)
    F.label(B[0], 1.3, '|B| sin θ', 'a s', 'start', dx=8).label(0.82, 0.3, 'θ', 's', 'start', dx=3)
    F.label(3.4, 1.55, 'area = |A × B|', 'b', 'middle')
    return F


@figure('c3-helix', (C3 + 'ch13_vector_valued_functions.md', '13.3 The Frenet-Serret'),
        'A helix with part of its moving frame: at every point the unit tangent T points along the motion and the unit normal N points toward the axis, the way the curve is turning.',
        'A helix winding around a vertical axis, with the unit tangent and unit normal vectors drawn at one point.')
def _(n):
    c = 0.17
    pr = lambda x, y, z: (y - 0.42 * x, z - 0.30 * x)
    r = lambda t: (cos(t), sin(t), c * t)
    F = Fig(n, (-1.7, 2.1), (-0.75, 3.7), size=(520, 420), margin=(14, 14, 14, 14), equal=True)
    for v, lab in (((2.3, 0, 0), 'x'), ((0, 1.75, 0), 'y'), ((0, 0, 3.55), 'z')):
        q = pr(*v)
        F.arrow((0, 0), q, 'ax', 'g').label(q[0], q[1], lab, 's g', 'start', dx=6, dy=-2)
    F.poly([pr(*r(6 * pi * i / 600)) for i in range(601)], 'c1', draw=True)
    t0 = 2.5 * pi
    p = r(t0)
    nrm = sqrt(1 + c * c)
    T = (-sin(t0) / nrm, cos(t0) / nrm, c / nrm)
    N = (-cos(t0), -sin(t0), 0)
    for V, cls, kind, lab in ((T, 'c2 thick', 'a', 'T'), (N, 'c3 thick', 's', 'N')):
        q = (p[0] + 0.8 * V[0], p[1] + 0.8 * V[1], p[2] + 0.8 * V[2])
        F.arrow(pr(*p), pr(*q), cls, kind)
        if lab == 'T':
            F.label(pr(*q)[0], pr(*q)[1], lab, 'a', 'start', dx=7, dy=4)
        else:
            F.label(pr(*q)[0], pr(*q)[1], lab, 'b', 'start', dx=12, dy=-9)
    F.pt(pr(*p)[0], pr(*p)[1], 'p4', r=3.4)
    return F


@figure('c3-gradient', (C3 + 'ch14_partial_derivatives_optimization.md', '14.2 Gradient Vector'),
        'Level curves of f(x, y) = x² + 2y² with gradient vectors. The gradient is everywhere perpendicular to the level curve through its foot and points uphill; where the level curves crowd together it is long.',
        'Elliptical level curves of a function of two variables with gradient arrows crossing them at right angles.')
def _(n):
    F = Fig(n, (-3.1, 3.1), (-2.3, 2.3), size=(560, 420), equal=True)
    F.axes(xt=[-2, -1, 1, 2], yt=[-1, 1])
    for cv in (0.5, 1.5, 3.0, 5.0):
        F.param(lambda t, cv=cv: sqrt(cv) * cos(t), lambda t, cv=cv: sqrt(cv / 2) * sin(t), 0, 2 * pi, 'c3 thin', close=True)
    for cv, angs in ((1.5, (0.5, 2.2, 3.9, 5.6)), (3.0, (1.1, 2.75, 4.3, 5.95))):
        for t in angs:
            x, y = sqrt(cv) * cos(t), sqrt(cv / 2) * sin(t)
            F.arrow((x, y), (x + 0.2 * 2 * x, y + 0.2 * 4 * y), 'c2', 'a').pt(x, y, 'p2', r=2.6)
    F.label(2.24, 0, 'f = 5', 's b', 'start', dx=4, dy=-8).label(0.71, 0, 'f = ½', 's b', 'end', dx=-6, dy=-8)
    return F


@figure('c3-lagrange', (C3 + 'ch14_partial_derivatives_optimization.md', '14.4 Constrained Optimization'),
        'Lagrange multipliers in one picture: to make f = x + y as large as possible on the circle, slide the level line f = c outward until it last touches. At that tangency ∇f and ∇g point the same way.',
        'A circle with parallel level lines of x + y; one line is tangent to the circle, and the two gradient vectors at the point of tangency are parallel.')
def _(n):
    s = 1 / sqrt(2)
    F = Fig(n, (-2.6, 2.9), (-1.75, 2.3), size=(560, 410), equal=True)
    F.axes()
    for c in (-1.4142, -0.6, 0.4):
        F.line((c - 2.5, 2.5), (c + 2.5, -2.5), 'c3 thin')
    F.line((sqrt(2) - 2.4, 2.4), (sqrt(2) + 2.4, -2.4), 'c2').circle(0, 0, 1, 'c1', draw=True)
    F.arrow((s, s), (s + 0.62, s + 0.62), 'c1', 'b').arrow((s, s), (s + 1.05, s + 1.05), 'c2 thin', 'a').pt(s, s, 'p4')
    F.label(s + 1.05, s + 1.05, '∇f', 'a', 'start', dx=6, dy=2).label(s + 0.5, s + 0.5, '∇g', 'b', 'end', dx=-12, dy=-6)
    F.label(-0.72, -0.72, 'g = x² + y² = 1', 'b', 'end', dx=-8, dy=16).label(2.35, -0.9, 'f = √2', 'a s', 'end', dy=-4)
    return F


@figure('c3-region', (C3 + 'ch15_multiple_integrals.md', '15.1 Double Integrals'),
        'Setting up an iterated integral: hold x fixed and let y run up a vertical strip from the lower curve to the upper one; then let x sweep the strips across the region.',
        'A region between a parabola and a line, with one vertical strip drawn from the lower curve to the upper curve.')
def _(n):
    lo, hi = (lambda x: x * x), (lambda x: x + 2)
    F = Fig(n, (-1.9, 3.0), (-0.5, 4.7))
    F.axes(xt=[-1, 2], yt=[1, 2, 3, 4])
    F.area(hi, lo, -1, 2, 'f1').rect(0.7, lo(0.76), 0.13, hi(0.76) - lo(0.76), 'f2s')
    F.curve(lo, -1.45, 2.14, 'c1').curve(hi, -1.7, 2.5, 'c1')
    F.pt(-1, 1).pt(2, 4)
    F.label(-1.3, lo(-1.3), 'y = x²', 'b', 'end', dx=-8, dy=4).label(1.35, hi(1.35), 'y = x + 2', 'b', 'end', dx=-12, dy=-6)
    F.arrow((1.0, 1.15), (1.0, 2.75), 'c2 thin', 'a')
    F.label(0.76, 0, 'x', 'a s', 'middle', dy=18).label(1.0, 1.9, 'y', 'a s', 'start', dx=7)
    return F


@figure('c3-polar-element', (C3 + 'ch15_multiple_integrals.md', '15.2 Polar'),
        'Why the extra r appears in polar integrals: the patch between r and r + dr, θ and θ + dθ is nearly a rectangle with sides dr and r dθ, so dA = r dr dθ. Patches farther out are bigger.',
        'A small polar patch bounded by two circular arcs and two rays, with its sides labelled dr and r d-theta.')
def _(n):
    F = Fig(n, (-0.4, 3.3), (-0.3, 2.6), size=(540, 400), equal=True)
    F.axes(xt=[], yt=[])
    t0, t1, r0, r1 = 0.52, 0.84, 2.0, 2.65
    for rr in (1.0, r0, r1):
        F.arc(0, 0, rr, 0, pi / 2, 'gr')
    ang = lambda a, b: [a + (b - a) * i / 20 for i in range(21)]
    F.region([(r0 * cos(t), r0 * sin(t)) for t in ang(t0, t1)] + [(r1 * cos(t), r1 * sin(t)) for t in ang(t1, t0)], 'f1s')
    F.line((0, 0), (3.1 * cos(t0), 3.1 * sin(t0)), 'c4 thin').line((0, 0), (3.1 * cos(t1), 3.1 * sin(t1)), 'c4 thin')
    F.arc(0, 0, 0.75, t0, t1, 'c2').label(0.82, 0.62, 'dθ', 'a s', 'start', dx=6, dy=4)
    tm = (t0 + t1) / 2
    F.label((r0 + r1) / 2 * cos(t0), (r0 + r1) / 2 * sin(t0), 'dr', 'b s', 'start', dx=6, dy=16)
    F.label(r1 * cos(tm), r1 * sin(tm), 'r dθ', 'b s', 'start', dx=10, dy=0)
    F.label(1.0 * cos(tm) + 0.7, 1.0 * sin(tm) + 0.55, 'r', 's g', 'end', dx=-4, dy=-6)
    return F


@figure('c3-vector-field', (C3 + 'ch16_vector_calculus_field_theory.md', '16.1 Vector Fields'),
        'The rotation field F = ⟨−y, x⟩ with a circle traversed counter-clockwise. The field is tangent to the path all the way round, so the work ∮ F·dr is as large as it can be: here 2π.',
        'A swirling vector field with a counter-clockwise circular path drawn through it.')
def _(n):
    F = Fig(n, (-2.9, 2.9), (-2.15, 2.15), size=(560, 420), equal=True)
    F.axes()
    for i in range(-5, 6):
        for j in range(-4, 5):
            x, y = 0.5 * i, 0.5 * j
            if (i, j) == (0, 0):
                continue
            F.arrow((x + 0.085 * y, y - 0.085 * x), (x - 0.085 * y, y + 0.085 * x), 'c3 thin', 's')
    F.circle(0, 0, 1, 'c2', draw=True)
    for t in (0.6, 2.7, 4.75):
        F.arrow((cos(t), sin(t)), (cos(t) - 0.02 * sin(t), sin(t) + 0.02 * cos(t)), 'c2', 'a')
    F.label(0.78, 0.78, 'C', 'a', 'start', dx=6, dy=-4)
    return F


@figure('c3-greens', (C3 + 'ch16_vector_calculus_field_theory.md', "16.2 Green's Theorem"),
        "Green's Theorem: the circulation around the boundary C equals the total of all the tiny circulations (the curl) inside D. Interior edges are traversed twice in opposite directions and cancel, leaving only the boundary.",
        'A region D with its boundary curve oriented counter-clockwise and small counter-clockwise loops filling the interior.')
def _(n):
    rb = lambda t: 1.55 + 0.33 * cos(2 * t) + 0.2 * sin(3 * t)
    F = Fig(n, (-2.6, 2.6), (-2.0, 2.0), size=(540, 410), margin=(14, 14, 14, 14), equal=True)
    bnd = [(rb(t) * cos(t), rb(t) * sin(t)) for t in [2 * pi * i / 240 for i in range(241)]]
    F.region(bnd, 'f1').poly(bnd, 'c1', draw=True)
    for t in (0.4, 2.3, 4.2, 5.5):
        F.arrow((rb(t) * cos(t), rb(t) * sin(t)), (rb(t + 0.03) * cos(t + 0.03), rb(t + 0.03) * sin(t + 0.03)), 'c1', 'b')
    for (x, y) in ((-0.75, 0.45), (0.1, 0.5), (0.95, 0.4), (-0.55, -0.45), (0.3, -0.42), (1.1, -0.38), (-1.25, -0.05)):
        if math.hypot(x, y) < rb(math.atan2(y, x)) - 0.35:
            F.arc(x, y, 0.27, 0.5, 2 * pi - 0.2, 'c3 thin')
            a = 2 * pi - 0.2
            F.arrow((x + 0.27 * cos(a - 0.05), y + 0.27 * sin(a - 0.05)), (x + 0.27 * cos(a), y + 0.27 * sin(a)), 'c3 thin', 's')
    F.label(0, -1.05, 'D', 'b', 'middle').label(1.72, 0.95, 'C', 'b', 'start', dx=8)
    return F


# ----------------------------------------------------------------------------

def place(name, file, anchor, caption, title):
    """Insert the figure at the end of the subsection that `anchor` starts."""
    path = os.path.join(ROOT, file)
    text = open(path, encoding='utf-8').read()
    if f'figures/{name}.svg' in text:
        return False
    rel = os.path.relpath(os.path.join(OUT, name + '.svg'), os.path.dirname(path)).replace(os.sep, '/')
    block = f'![{title}]({rel})\n\n*Figure. {caption}*'
    lines = text.rstrip('\n').split('\n')
    if anchor == 'END':
        at = len(lines)
    else:
        start = next((i for i, l in enumerate(lines) if l.startswith('## ') and anchor in l), None)
        if start is None:
            raise SystemExit(f'{file}: no heading contains {anchor!r}')
        at = next((i for i in range(start + 1, len(lines)) if lines[i].startswith('## ') or lines[i].strip() == '---'), len(lines))
    while at > 0 and not lines[at - 1].strip():
        at -= 1
    lines[at:at] = ['', block, '']
    open(path, 'w', encoding='utf-8').write(re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).rstrip('\n') + '\n')
    return True


def main(argv):
    for name, places, caption, title, fn in FIGS:
        fn(name).save(OUT, title)
    print(f'{len(FIGS)} figures drawn in figures/')
    if '--place' in argv:
        n = sum(place(name, f, a, caption, title) for name, places, caption, title, fn in FIGS for f, a in places)
        print(f'{n} figure references inserted')


if __name__ == '__main__':
    main(sys.argv[1:])
