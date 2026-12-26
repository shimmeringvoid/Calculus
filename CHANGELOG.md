# Changelog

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
