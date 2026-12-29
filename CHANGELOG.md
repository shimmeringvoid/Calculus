# Changelog

## Four exercises made consistent

Recomputing every solution turned up four exercises whose given numbers did
not fit their own statements. Their data have been corrected and their
solutions worked again.

- **Calculus I, Chapter 4, Exercise 20.** The quantities satisfy
  $`A^4 = B^2C^3`$, but the given values $`A = 1`$, $`B = -2`$, $`C = -4`$ made
  the left side $`1`$ and the right side $`-256`$. The values are now
  $`A = 4`$, $`B = -2`$, $`C = 4`$, for which both sides are $`256`$. The
  answer changes from $`432`$ to $`\tfrac{3}{4}`$.
- **Calculus I, Chapter 4, Exercise 21.** The given values $`Z = 2`$,
  $`X = 3`$, $`Y = -1`$ give $`Z^2 - XY = 7`$, not $`1`$. The equation now
  reads $`Z^2 - XY = 7`$. The answer, $`-3`$, is unchanged.
- **Calculus I, Chapter 4, Exercise 28.** With $`P = 60`$ atm, $`V = 100`$ L,
  $`n = 30`$ mol and $`T = 200`$ K the gas law $`PV = nRT`$ did not hold: the
  left side was $`6000`$ and the right side $`492.36`$. The volume is now
  $`8.206`$ L, which makes both sides $`492.36`$, and the three rates are given
  with their units. The answer changes from about $`-99.78`$ K/s to about
  $`12.08`$ K/s.
- **Calculus II, Chapter 8, Exercise 4.** The curve $`y = (2x - 3)^{3/2}`$
  exists only for $`x \ge \tfrac{3}{2}`$, but its length was asked for on the
  interval from $`\tfrac{13}{9}`$ to $`\tfrac{3}{2}`$, where it has no points.
  The interval now runs from $`\tfrac{3}{2}`$ to $`\tfrac{7}{3}`$, and the
  length is $`\tfrac{7}{3}`$ in place of $`\tfrac{1}{27}`$.

Each of the three related-rates solutions now begins by checking that the
given numbers satisfy the equation. No other exercise is affected.

## Live graphs switched on

The site now has a Desmos API key of its own, set in `assets/config.js`. An
"Explore this graph live" button appears under each of the 27 figures that have
a live version. Pressing it swaps the drawing for a Desmos graph with sliders;
pressing it again brings the drawing back.

A Desmos key travels in the address of the Desmos script whenever a visitor
opens a live graph, so anyone can read it there. It is not a password, and it
is meant to sit in the page. If you copy the site, please get a key of your own
at <https://www.desmos.com/my-api>.

## Exercise solutions set out in full

The solutions to the exercises were written the way a printed answer key
writes them: one line each, with every step packed into a chain of small
inline formulas. They are now set out with room to read. Each solution goes
one step at a time. Every computation stands on a line of its own, a long
chain of equalities runs down the page with one equality on each row, and a
sentence between the steps says what is being done and why. Many solutions
also gained a check of the answer, or a sentence on what the answer means.

This covers all 192 solutions: 97 in Calculus I, 67 in Calculus II and 28 in
Calculus III. No answer has changed. Every step of every solution was
recomputed by computer algebra, 589 checks in all.

In the solutions files each solution now starts at a heading of its own,
`### Exercise 7`, under the same section headings as the exercises, in place
of one numbered item for each solution. `tools/build_site.py` reads both
forms.

On a phone, the panel that holds a solution has a little less padding, which
leaves more room for its formulas. None of the 813 displayed formulas in the
solutions needs sideways scrolling on a phone.

## A picture for link previews

When the home page is shared on a social network or in a message, the
preview now shows a title picture, `assets/social-card.jpg`, with the page's
title and description. The picture supplied was in the 16:9 shape, and link
previews are a little wider (1200 x 630 pixels), so a thin strip of sky was
trimmed from its top and bottom. Nothing on the page itself has changed.

## The lectures, written out

### Calculus I

The 23 section files of Calculus I were already real notes, with the
examples of the original course and their numbering. Nothing in them was
rewritten. Explanation and further worked examples were added between the
existing passages, so the difference from the previous version consists of
additions only (four existing sentences were given a further sentence at
their ends).

| | Before | Now |
|---|---|---|
| Length of the 23 section files | about 59 KB (some 5,600 words) | about 124 KB (some 14,400 words) |
| Worked examples under their own heading | 8 | 58 |

What was added, chapter by chapter:

- **Limits and continuity.** A refresher on domain, composition and
  inverses; the uniqueness of the even and odd parts of a function;
  one-sided limits on examples with a hole, a jump and an asymptote; the
  ways a limit can fail to exist, the precise definition in words, and the
  limit laws at work; limits at infinity; continuity on an interval,
  removable discontinuities, and the bisection method carried through.
- **The derivative.** Average against instantaneous rate on a falling ball;
  the difference quotient step by step; why a differentiable function is
  continuous; the power rule put to use; position, velocity and
  acceleration; concavity.
- **Derivative rules.** Why rates multiply in the Chain Rule, and how to
  work from the outside in; the Quotient Rule and when not to use it; where
  the derivative of the sine comes from; simple harmonic motion; implicit
  differentiation in three steps, with second derivatives.
- **Applications of the derivative.** How good a linear approximation is,
  and differentials; where Newton's formula comes from, the square root of
  two computed by it, and a starting value for which it fails; the closed
  interval method, the first derivative test, a plan for optimization
  problems and the cheapest can; related rates.
- **Integration.** What the constant of integration means, and motion
  recovered from acceleration; a Riemann sum carried to its limit by hand;
  why the two parts of the Fundamental Theorem imply each other, and net
  change against total distance; substitution as a procedure; the
  trapezoid, midpoint and Simpson rules compared on one integral.
- **Applications of integration.** Where Cavalieri's Principle comes from,
  a pyramid and a solid with square cross-sections; what the disk, the
  washer and the shell each are, and revolution about a line other than an
  axis.

The new examples are not numbered, so the original example numbers, which
follow those of the original course, are undisturbed. None of them is one
of the homework exercises.

Every number in the new examples was recomputed with a computer algebra
system, along with the results of the original examples beside them.

### Calculus II

The 24 section files of Calculus II were the fullest of the three courses.
As in Calculus I, the original text stays as it was, and explanation and
worked examples were added around it. Three examples were corrected (see
"Corrections" below).

| | Before | Now |
|---|---|---|
| Length of the 24 section files | about 104 KB (some 7,400 words) | about 211 KB (some 19,800 words) |
| Worked examples under their own heading | 13 | 80 |

What was added, chapter by chapter:

- **Inverse functions.** The derivative test for one-to-one, restricting a
  domain, why the slope of an inverse is a reciprocal, and inverses
  differentiated without a formula; principal values, the complementary
  pairs of inverse trigonometric functions, the integral formulas with a
  constant, and a related-rates problem.
- **Logarithms, exponentials and hyperbolic functions.** The laws of
  exponents, compounding more and more often, the number e in numbers,
  where the rules of logarithms come from; why e is the natural base; why
  the exponentials are the only solutions of y' = ry, doubling time and
  half-life, cooling coffee and steady saving; the logarithm as an area,
  logarithmic differentiation of x^x; the reason for the name
  "hyperbolic", where the derivatives and the logarithmic forms of the
  inverses come from, and a hanging cable.
- **Integration techniques.** How to choose u and dv, why the table for
  repeated integration by parts works, a reduction formula; the
  trigonometric integrals with their identities written out, the
  secant-cubed integral derived, why the orthogonality relations hold;
  the three steps of a trigonometric substitution and the area of a
  circle; how the constants of a partial fraction decomposition are found;
  the second type of improper integral, where the table of p-integrals
  comes from, L'Hôpital's Rule at work, and the factorial as an integral.
- **Parametric curves, arc length, surface area, numerical integration.**
  Where the weights of the Trapezoidal and Simpson's Rules come from, the
  error bounds put to use, the rules in a few lines of Python; where the
  equations of the cycloid come from, its slope and speed, the curvature
  of a circle, the parabola of a projectile; the arc length formula
  derived, one arch of the cycloid; the area of a sphere and Gabriel's
  horn.
- **Polar coordinates.** Why negative r is allowed, equations converted in
  both directions; why a rose has n or 2n petals, the inner loop of a
  limaçon, the polar equation of a conic derived and read; tangents at the
  pole, the highest and leftmost points of the cardioid; three cautions
  about polar area; the arc length formula derived.
- **Sequences and series.** What convergence means, a recursive sequence
  that must converge, the golden ratio; 0.999... = 1, a telescoping series,
  why the harmonic series diverges and how slowly; why each convergence
  test works, the Limit Comparison Test, an order of attack, a
  rearrangement that changes a sum; the Ratio Test procedure for power
  series, series summed by differentiating, a series for the arc tangent;
  where the Taylor coefficients come from, the remainder used to compute e,
  the binomial series, and Newton's kinetic energy as the first term of
  Einstein's.

As in Calculus I, the new examples are not numbered, none of them is one of
the homework exercises, and every number in them was recomputed with a
computer algebra system, along with the results of the original examples.

### Corrections

Recomputing the original examples turned up three in Calculus II whose
printed answers did not match their integrals. Each was compared with the
original lecture notes of 2009.

- **Section 6.7, Example 7.** The integral is as in the original notes. Its
  evaluation there uses the substitution u = e^(-x), which does not fit the
  integrand, and arrives at sech^-1(1/2) - sech^-1(1/e), about -0.3405. With
  u = 1 - e^(-x) the value is sech^-1(1 - 1/e) - sech^-1(1/2), about
  -0.2846, which agrees with numerical integration. The evaluation was
  corrected.
- **Section 7.5, Example 10.** The integrand had been transcribed as
  1/(sqrt(x) + e^x). The original has 1/sqrt(x + e^x), with the root over
  the whole denominator, and that is the integral whose value is the 0.7061
  quoted. The original integrand was restored.
- **Section 8.3, Example 11.** The interval had been transcribed as
  [0, pi/2]. The original has [0, sqrt(pi/2)], the interval for which the
  quoted value 37.164617 is right. The original interval was restored.

One further point was left as it is. In Section 4.4, Example 9, the lower
limit of the integral lies outside the domain of the arc secant. That is so
in the original notes as well, and the lecture already carries a note
saying so.

### Calculus III

The five chapter files of Calculus III were outlines: the definitions, the
formulas and the theorems, with little in between. They are now full
lectures.

| | Before | Now |
|---|---|---|
| Length of the five chapter files | about 17 KB (some 1,300 words) | about 123 KB (some 12,700 words) |
| Worked examples in the lectures | 3 | 60 |

Every section now introduces its ideas, states them, and works them through
on examples: the dot and cross products and what they measure, lines and
planes, the moving frame and curvature of a helix, tangent planes and
gradients, the second-derivative test and Lagrange multipliers, iterated
integrals in rectangular, polar, cylindrical and spherical coordinates, the
Jacobian, and line and surface integrals leading to the theorems of Green,
Stokes and Gauss, each checked on an example computed both ways.

The statements of the original outline are all still there, nearly all of
them word for word. They are now the boxed definitions, formulas and
theorems of each chapter, and the section headings are unchanged. The two
supplements, on Snell's law and on differential forms, are kept in full and
given a little more explanation.

Every number in the worked examples was recomputed with a computer algebra
system.

### The pages

A lecture can now mark its own boxes: a blockquote that begins with a bold
label such as **Definition (Dot product).** becomes a box labelled
"Definition · Dot product". And a full stop or comma that follows a formula
is kept on the same line as the formula, and a colon there is set as
punctuation. A formula in the heading of a table is no longer set in
capitals (the stylesheet for headings had been turning π into Π and p into
P).

## The web edition

The course is now published as a web site as well as plain files, in the
design of the Intro to Category Theory course.

| | Before | Now |
|---|---|---|
| Formulas that github.com typesets correctly | most were shown as raw text or with symbols lost | all 3,420 |
| Figures | none | 40, in the notes and on the pages |
| Web pages | none | an index, 17 chapter pages and 3 exam-review pages |
| Exercises with solutions | 192, in separate files | the same 192, each with its solution folded under it |
| Python labs | 15 notebooks, without output | the same notebooks; the pages show each lab's code with the output it produces |

### Formulas

Every formula in the Markdown files was rewritten into the two forms that
github.com always typesets: `` $`...`$ `` for a formula in a sentence and a
fenced `math` block for a displayed one. The mathematics is unchanged. Long
chains of equalities were split so that each step has a line to itself, and
blank lines were added around headings, lists and formulas.
`tools/github_math.py` does this, and can be run again after any edit.

### Figures

Forty figures were drawn for the notes (`figures/`, made by
`tools/make_figures.py`). They are new drawings in one consistent style, not
scans of the pictures in the original course pages. Each sits in its lecture
file under the paragraph it illustrates, with a caption.

### Web pages

`tools/build_site.py` builds one page per chapter from the lecture files, the
exercise and solution files and the lab notebooks: the notes section by
section, the main definitions and theorems set off in boxes, the figures (which
draw themselves as they scroll into view), the exercises with hidden solutions,
and each lab as a collapsible section with its code and real output. The
formulas are typeset by KaTeX, which is included in `assets/`.

About two dozen figures also have a live version with sliders (Desmos). These
stay switched off until a Desmos API key is put in `assets/config.js`.

### A correction

`calculus-3/labs/lab3_multiple_integrals_jacobians_solution.ipynb` stopped with
an error at one of its own checks: the computed integral was correct, but it
was compared with the expected value in a form SymPy did not recognise as
equal. The comparison now rewrites both sides in exponentials first. All 15
solution notebooks run from top to bottom.
