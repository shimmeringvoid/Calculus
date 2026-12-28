# Open-Source Calculus I, II & III (Math B6A / B6B / B6C)

**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**Repository:** `shimmeringvoid/calculus`  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0) for text/curriculum | MIT License for Python code

*Calculus I, II and III, from limits to Stokes' theorem: lecture notes with
figures that draw themselves, exercises with every solution worked, and
optional Python labs.*

A complete, open-source, three-semester engineering calculus curriculum,
modernized from the original Bakersfield College online lecture archive and
Maple worksheets. It is published in two forms that are kept in step:

- **As a web site**, one page per chapter, in the same design as the
  [Intro to Category Theory](https://github.com/shimmeringvoid/Category_Theory_Course)
  course: boxed definitions and theorems, figures, worked examples, exercises
  with hidden solutions, and collapsible Python labs showing real output.
  Start at [`index.html`](index.html); once GitHub Pages is switched on (see
  below) the site is at <https://shimmeringvoid.github.io/Calculus/>.
- **As plain files**: the notes, exercises and solutions as GitHub-flavoured
  Markdown (every formula renders on github.com), and the labs as Jupyter
  notebooks in a student version and a solution version.

**No programming is required.** Every chapter reads from start to finish
without code. Python is an optional track.

## The chapters

| Course | Ch. | Chapter | Topics | Python |
|---|---|---|---|---|
| Calculus I | 01 | [Limits and Continuity](calc1-ch01-limits-and-continuity.html) | even & odd functions, one-sided limits, squeeze theorem, continuity & IVT | Lab 1 |
| Calculus I | 02 | [Introduction to the Derivative](calc1-ch02-introduction-to-the-derivative.html) | difference quotients, limit definition, power rule, product rule | — |
| Calculus I | 03 | [Derivative Rules](calc1-ch03-derivative-rules.html) | chain rule, quotient rule, trigonometric derivatives, implicit differentiation | — |
| Calculus I | 04 | [Applications of the Derivative](calc1-ch04-applications-of-the-derivative.html) | linearization, Newton’s method, optimization, related rates | Lab 2, Lab 3 |
| Calculus I | 05 | [Integration](calc1-ch05-integration.html) | antiderivatives, Riemann sums, fundamental theorem, substitution, numerical integration | Lab 4 |
| Calculus I | 06 | [Applications of Integration](calc1-ch06-applications-of-integration.html) | volumes by slicing, disks & washers, cylindrical shells | Lab 5 |
| Calculus I | — | [Worked Examples from Past Exams](calc1-worked-examples.html) | problems from the original quizzes, midterms and finals | — |
| Calculus II | 04 | [Inverse Functions & Inverse Trigonometry](calc2-ch04-inverse-functions.html) | inverse functions, derivative of an inverse, arcsine & arctangent | — |
| Calculus II | 06 | [Logs, Exponentials & Hyperbolic Functions](calc2-ch06-logs-exponentials-and-hyperbolic-functions.html) | e and ln, growth & decay, logarithmic differentiation, hyperbolic functions | Lab 1 |
| Calculus II | 07 | [Integration Techniques & Improper Integrals](calc2-ch07-integration-techniques.html) | integration by parts, trigonometric integrals, substitutions, partial fractions, improper integrals | Lab 2 |
| Calculus II | 08 | [Parametric Curves, Arc Length, Surface Area & Numerical Integration](calc2-ch08-parametric-curves-and-arc-length.html) | parametric curves, arc length, surface area, Simpson’s rule | Lab 3 |
| Calculus II | 09 | [Polar Coordinates & Conic Sections](calc2-ch09-polar-coordinates.html) | polar coordinates, polar graphs, area & arc length, conics | Lab 5 |
| Calculus II | 10 | [Sequences, Series & Taylor Expansions](calc2-ch10-sequences-and-series.html) | sequences, convergence tests, power series, Taylor series | Lab 4 |
| Calculus II | — | [Worked Examples from Past Exams](calc2-worked-examples.html) | problems from the original quizzes, midterms and finals | — |
| Calculus III | 12 | [Vectors and the Geometry of Space](calc3-ch12-vectors-and-the-geometry-of-space.html) | vectors, dot product, cross product, lines & planes | — |
| Calculus III | 13 | [Vector-Valued Functions and Motion in Space](calc3-ch13-vector-valued-functions.html) | space curves, arc length, Frenet–Serret frame, curvature & torsion | Lab 1 |
| Calculus III | 14 | [Partial Derivatives, Gradients & Multivariable Optimization](calc3-ch14-partial-derivatives.html) | partial derivatives, gradient, Hessian test, Lagrange multipliers | Lab 2 |
| Calculus III | 15 | [Multiple Integrals & Coordinate Transformations](calc3-ch15-multiple-integrals.html) | double integrals, polar & spherical coordinates, Jacobian | Lab 3 |
| Calculus III | 16 | [Vector Calculus, Field Theory & Differential Forms](calc3-ch16-vector-calculus.html) | line integrals, Green’s theorem, curl & divergence, Stokes & Gauss | Lab 4, Lab 5 |
| Calculus III | — | [Worked Examples from Past Exams](calc3-worked-examples.html) | problems from the original quizzes, midterms and finals | — |

## Repository layout

```
index.html                       the front page of the web site
calcN-chNN-<topic>.html          one page per chapter (generated; do not edit)
calcN-worked-examples.html       exam-review pages (generated)
figures.html                     every figure on one page (generated)
assets/course.css, course.js     the stylesheet and script shared by every page
assets/config.js                 site settings (the Desmos key lives here)
assets/graphs.js                 the live-graph versions of some figures
assets/katex/                    KaTeX, which typesets the formulas on the pages
assets/labs/                     what each lab's code printed and plotted
assets/social-card.jpg           the picture a link preview shows when the home page is shared
figures/*.svg                    the figures
calculus-1/  calculus-2/  calculus-3/
    lectures/*.md                the notes
    exercises/*.md               problems and worked solutions
    worked_examples/*.md         problems from past quizzes and exams
    labs/*.ipynb                 the labs (student and solution notebooks)
tools/                           the scripts that build all of the above
environment.yml                  the Conda environment for the labs
```

| Semester | Folder | Lectures | Python Labs (`.ipynb`) | Exercises & Solutions |
|---|---|---|---|---|
| **Calculus I (Math B6A)** | [`calculus-1/`](calculus-1/README.md) | Chapters 1–6 | Labs 1–5 (Student + Solution) | Chapters 1–6 |
| **Calculus II (Math B6B)** | [`calculus-2/`](calculus-2/README.md) | Chapters 4, 6, 7, 8 (+ 5.8), 9, 10 | Labs 1–5 (Student + Solution) | Chapters 4, 6, 7, 8 (+ 5.8), 9, 10 |
| **Calculus III (Math B6C)** | [`calculus-3/`](calculus-3/README.md) | Chapters 12–16 | Labs 1–5 (Student + Solution) | Chapters 12–16 |

## Local Setup (Ubuntu / Conda)

Create and activate the Conda environment from the root directory:

```bash
conda env create -f environment.yml
conda activate calculus-env
jupyter lab
```

## Editing the course

The Markdown files and the notebooks are the source. The web pages are built
from them, so after changing a lecture, an exercise or a lab:

```bash
pip install markdown-it-py beautifulsoup4     # once

python3 tools/github_math.py     # put every formula in the form GitHub renders reliably
python3 tools/build_site.py      # rebuild index.html and the chapter pages
```

| Script | What it does |
|---|---|
| `tools/github_math.py` | Rewrites the formulas of every Markdown file into the two forms that github.com always typesets, and adds blank lines for readability. Safe to run repeatedly; `--check` only reports. |
| `tools/make_figures.py` | Draws every figure in `figures/`. `--place` also inserts a new figure into its lecture file. |
| `tools/run_labs.py` | Runs the solution notebooks and saves what they print and plot in `assets/labs/`, so the pages show real output. Run it after changing a lab. |
| `tools/build_site.py` | Builds the web pages. `--check` builds in memory and reports broken links, missing figures or solutions, and formulas left unconverted. |
| `tools/site_data.py` | Not a script: the chapter titles and introductions, which lab belongs to which chapter, and which statements are set off in boxes. |
| `tools/extract_math.py` | Lists every formula in the Markdown files, for checking them with a TeX engine. |

## The link preview

When the home page is shared on a social network or in a message, the preview
shows `assets/social-card.jpg` together with the page's title and description.
To change the picture, replace that file with a JPEG of 1200 × 630 pixels and
run `python3 tools/build_site.py`. The address of the site, which the preview
tags have to give in full, is `SITE` in `tools/site_data.py`.

Services keep a copy of the previews they have made, so an old picture can go
on appearing for some days after a change.

## Live graphs

Twenty-seven of the figures have a live version with sliders, drawn by
[Desmos](https://www.desmos.com/): an "Explore this graph live" button under
the figure swaps the drawing for the live graph, and brings the drawing back.
This needs a Desmos API key, which is set in
[`assets/config.js`](assets/config.js). The key there belongs to this site. If
you make a copy of the site, get a key of your own at
<https://www.desmos.com/my-api> and put it there instead; with no key the
buttons do not appear, and the drawn figures stand by themselves. The graphs
themselves are listed in [`assets/graphs.js`](assets/graphs.js) and are easy to
add to.

To try another key without saving it, add `?desmos=YOUR_KEY` to the address of
any page. Adding `?livecheck=1` to the address of `figures.html` opens every
live graph in turn and lists, at the top of the page, any expression Desmos
could not draw.

## Publishing with GitHub Pages

The site is plain static HTML at the repository root. In the repository
settings choose **Pages → Deploy from a branch → main / (root)** and the
course will be served at <https://shimmeringvoid.github.io/Calculus/>.

## Author & license

Course text, figures and site © 2026 Rafael Espericueta (Professor of
Mathematics Emeritus, Bakersfield College), licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). All code (the
notebooks and everything in `tools/` and `assets/`, except the bundled KaTeX
library, which carries its own MIT notice) is released under the MIT License.
See [LICENSE](LICENSE) for both notices.
