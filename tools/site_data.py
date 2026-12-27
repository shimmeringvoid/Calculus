"""What tools/build_site.py needs to know that is not in the lecture files:
the order and titles of the chapters, a sentence introducing each, which figure
opens each page, which labs belong to which chapter, and which statements are
set off in boxes.  Edit freely; then run  python3 tools/build_site.py .
"""

REPO = 'shimmeringvoid/Calculus'          # used for "view on GitHub" and "open in Colab" links
BRANCH = 'main'
AUTHOR = 'Rafael Espericueta'
AUTHOR_LINE = 'Professor Emeritus Rafael Espericueta (Bakersfield College)'

# Link previews. When the home page is shared on a social network or in a message, the service fetches the
# page from outside and shows this picture with the page's title, so the addresses must be complete.
SITE = 'https://shimmeringvoid.github.io/Calculus/'   # where GitHub Pages serves the site (keep the final slash)
SOCIAL_CARD = 'assets/social-card.jpg'                # 1200 x 630 pixels, the shape that link previews use
SOCIAL_CARD_ALT = ('The word CALCULUS and the line "Interactive Courses & Visualizations" beside glowing wireframe '
                   'surfaces, a curve with its tangent line, an integral sign and a vector field, against a galaxy.')

# ---------------------------------------------------------------------------
# Chapters.  title: shown in full; accent: the words of the title set in blue.
# hero: the figure that opens the page.  labs: notebooks shown on this page.
# ---------------------------------------------------------------------------
COURSES = [
    {
        'key': 'calc1', 'dir': 'calculus-1', 'name': 'Calculus I', 'code': 'Math B6A',
        'tagline': 'limits · derivatives · integrals',
        'worked': 'calc1_midterm_and_quiz_examples.md',
        'worked_blurb': 'Six problems from the original Bakersfield College quizzes and midterms, worked in full: a cubic built from its extrema, a linearization, Newton’s method, an optimization, related rates, and a volume of revolution.',
        'chapters': [
            {'no': 1, 'slug': 'limits-and-continuity', 'title': 'Limits and Continuity', 'accent': 'Continuity',
             'lede': 'What a function does near a point, as opposed to at it: one-sided limits, the limit laws, the Squeeze Theorem, and the continuity that makes the Intermediate Value Theorem work.',
             'topics': ['even & odd functions', 'one-sided limits', 'squeeze theorem', 'continuity & IVT'],
             'hero': 'c1-squeeze', 'labs': ['lab1_limits_continuity']},
            {'no': 2, 'slug': 'introduction-to-the-derivative', 'title': 'Introduction to the Derivative', 'accent': 'Derivative',
             'lede': 'Average rate of change becomes instantaneous rate of change. The derivative is first computed straight from its limit definition, then by the rules that the definition proves.',
             'topics': ['difference quotients', 'limit definition', 'power rule', 'product rule'],
             'hero': 'c1-secant-tangent', 'labs': []},
            {'no': 3, 'slug': 'derivative-rules', 'title': 'Derivative Rules', 'accent': 'Rules',
             'lede': 'The chain rule, the quotient rule, the six trigonometric derivatives, and implicit differentiation: together, enough to differentiate any formula you can write down.',
             'topics': ['chain rule', 'quotient rule', 'trigonometric derivatives', 'implicit differentiation'],
             'hero': 'c1-implicit-circle', 'labs': []},
            {'no': 4, 'slug': 'applications-of-the-derivative', 'title': 'Applications of the Derivative', 'accent': 'Applications',
             'lede': 'The tangent line as an approximation, Newton’s method for finding roots, optimization, and related rates.',
             'topics': ['linearization', 'Newton’s method', 'optimization', 'related rates'],
             'hero': 'c1-newton', 'labs': ['lab2_derivatives_newtons_method', 'lab3_optimization_curve_sketching']},
            {'no': 5, 'slug': 'integration', 'title': 'Integration', 'accent': 'Integration',
             'lede': 'Antiderivatives, Riemann sums, and the theorem that joins them; then substitution, and numerical integration for when no antiderivative is to be had.',
             'topics': ['antiderivatives', 'Riemann sums', 'fundamental theorem', 'substitution', 'numerical integration'],
             'hero': 'c1-riemann', 'labs': ['lab4_riemann_sums_ftc']},
            {'no': 6, 'slug': 'applications-of-integration', 'title': 'Applications of Integration', 'accent': 'Applications',
             'lede': 'Volume as an integral of cross-sectional area: Cavalieri’s principle, then disks, washers and cylindrical shells for solids of revolution.',
             'topics': ['volumes by slicing', 'disks & washers', 'cylindrical shells'],
             'hero': 'c1-shell-washer', 'labs': ['lab5_volumes_revolution']},
        ],
    },
    {
        'key': 'calc2', 'dir': 'calculus-2', 'name': 'Calculus II', 'code': 'Math B6B',
        'tagline': 'transcendental functions · techniques of integration · series',
        'worked': 'calc2_midterm_and_final_examples.md',
        'worked_blurb': 'Five problems from the original midterms and final, worked in full: inverse-trigonometric and exponential derivatives, a time of death by Newton’s law of cooling, a substitution, an alternating-series error bound, and a polar tangent line found two ways.',
        'chapters': [
            {'no': 4, 'slug': 'inverse-functions', 'title': 'Inverse Functions & Inverse Trigonometry', 'accent': 'Inverse',
             'lede': 'Reflecting a graph in the line y = x, differentiating the reflection, and the six inverse trigonometric functions with their derivatives.',
             'topics': ['inverse functions', 'derivative of an inverse', 'arcsine & arctangent'],
             'hero': 'c2-inverse-reflection', 'labs': []},
            {'no': 6, 'slug': 'logs-exponentials-and-hyperbolic-functions', 'title': 'Logs, Exponentials & Hyperbolic Functions', 'accent': 'Exponentials',
             'lede': 'The number e, the natural logarithm as an area, growth and decay, Newton’s law of cooling, logarithmic differentiation, and the hyperbolic functions.',
             'topics': ['e and ln', 'growth & decay', 'logarithmic differentiation', 'hyperbolic functions'],
             'hero': 'c2-growth-decay', 'labs': ['lab1_transcendentals_growth_decay']},
            {'no': 7, 'slug': 'integration-techniques', 'title': 'Integration Techniques & Improper Integrals', 'accent': 'Techniques',
             'lede': 'Integration by parts and its tabular form, trigonometric integrals, trigonometric and hyperbolic substitutions, partial fractions, and integrals over infinite intervals.',
             'topics': ['integration by parts', 'trigonometric integrals', 'substitutions', 'partial fractions', 'improper integrals'],
             'hero': 'c2-improper', 'labs': ['lab2_integration_techniques_numerical']},
            {'no': 8, 'slug': 'parametric-curves-and-arc-length', 'title': 'Parametric Curves, Arc Length, Surface Area & Numerical Integration', 'accent': 'Parametric Curves',
             'lede': 'Curves traced by a moving point: slope, speed and curvature; the length of a curve and the area of a surface of revolution; and the midpoint, trapezoid and Simpson rules with their error bounds.',
             'topics': ['parametric curves', 'arc length', 'surface area', 'Simpson’s rule'],
             'hero': 'c2-cycloid', 'labs': ['lab3_parametric_arc_length_surface_area']},
            {'no': 9, 'slug': 'polar-coordinates', 'title': 'Polar Coordinates & Conic Sections', 'accent': 'Polar',
             'lede': 'A second way to address the plane: converting coordinates, graphing roses, cardioids and limaçons, then slopes, areas and arc lengths in polar form.',
             'topics': ['polar coordinates', 'polar graphs', 'area & arc length', 'conics'],
             'hero': 'c2-rose', 'labs': ['lab5_polar_conics_folium']},
            {'no': 10, 'slug': 'sequences-and-series', 'title': 'Sequences, Series & Taylor Expansions', 'accent': 'Series',
             'lede': 'When does an infinite sum make sense? Sequences, the geometric series, the convergence tests, power series, and Taylor series with the Lagrange remainder.',
             'topics': ['sequences', 'convergence tests', 'power series', 'Taylor series'],
             'hero': 'c2-taylor-sine', 'labs': ['lab4_infinite_series_taylor']},
        ],
    },
    {
        'key': 'calc3', 'dir': 'calculus-3', 'name': 'Calculus III', 'code': 'Math B6C',
        'tagline': 'vectors · partial derivatives · multiple integrals · vector calculus',
        'worked': 'calc3_ch12_ch13_ch14_quiz_examples.md',
        'worked_blurb': 'Five problems from the original chapter quizzes, worked in full: projections and cross products, the moving frame of a hyperbolic helix, a path-dependent limit, mixed partial derivatives, and linearizations in several variables.',
        'chapters': [
            {'no': 12, 'slug': 'vectors-and-the-geometry-of-space', 'title': 'Vectors and the Geometry of Space', 'accent': 'Vectors',
             'lede': 'Coordinates in three dimensions, vectors, the dot and cross products, and the lines, planes and quadric surfaces they describe.',
             'topics': ['vectors', 'dot product', 'cross product', 'lines & planes'],
             'hero': 'c3-cross-area', 'labs': []},
            {'no': 13, 'slug': 'vector-valued-functions', 'title': 'Vector-Valued Functions and Motion in Space', 'accent': 'Motion in Space',
             'lede': 'Curves in space as functions of time: velocity and arc length, the moving frame T, N, B, curvature and torsion, and the components of acceleration.',
             'topics': ['space curves', 'arc length', 'Frenet–Serret frame', 'curvature & torsion'],
             'hero': 'c3-helix', 'labs': ['lab1_vectors_space_curves']},
            {'no': 14, 'slug': 'partial-derivatives', 'title': 'Partial Derivatives, Gradients & Multivariable Optimization', 'accent': 'Gradients',
             'lede': 'Rates of change in several variables: tangent planes and the chain rule, the gradient and directional derivatives, the Hessian test, and Lagrange multipliers.',
             'topics': ['partial derivatives', 'gradient', 'Hessian test', 'Lagrange multipliers'],
             'hero': 'c3-gradient', 'labs': ['lab2_gradients_optimization']},
            {'no': 15, 'slug': 'multiple-integrals', 'title': 'Multiple Integrals & Coordinate Transformations', 'accent': 'Multiple Integrals',
             'lede': 'Integrating over regions and solids: Fubini’s theorem, polar, cylindrical and spherical coordinates, and the Jacobian that governs every change of variables.',
             'topics': ['double integrals', 'polar & spherical coordinates', 'Jacobian'],
             'hero': 'c3-polar-element', 'labs': ['lab3_multiple_integrals_jacobians']},
            {'no': 16, 'slug': 'vector-calculus', 'title': 'Vector Calculus, Field Theory & Differential Forms', 'accent': 'Vector Calculus',
             'lede': 'Line integrals and conservative fields, Green’s theorem, curl and divergence, the theorems of Stokes and Gauss, and the one statement about differential forms that contains them all.',
             'topics': ['line integrals', 'Green’s theorem', 'curl & divergence', 'Stokes & Gauss'],
             'hero': 'c3-vector-field', 'labs': ['lab4_vector_fields_greens_theorem', 'lab5_stokes_divergence_theorems']},
        ],
    },
]

# ---------------------------------------------------------------------------
# Callout boxes.  A blockquote in a lecture becomes a box; its bold lead-in is
# the box's label.  The kind of box is chosen by the first word that matches.
# ---------------------------------------------------------------------------
BOX_KINDS = [
    ('thm', ('Theorem', 'Contrapositive', 'Lemma', 'Corollary', 'Rule (', 'Formula', 'Test (')),
    ('amber', ('Warning', 'Caution', 'Crucial', 'Important')),
    ('def', ('Definition',)),
    ('', ('Strategy', 'Rule of Thumb', 'Intuition', 'Hierarchy', 'Note', 'Remark')),
]

# Statements that the lecture notes give in running text, and that the pages set
# off in a box.  Key: (lecture file, where).  "where" is text that a heading in
# that file contains; the box then holds what follows that heading.  Or it is
# '§' (the opening of the file) or, in Calculus III, '§15.1' (the opening of that
# section).  Value: (kind, label, number of blocks to put in the box), a block
# being a paragraph, a displayed formula or a list.  kind is 'def' (definition),
# 'thm' (theorem or rule, amber) or '' (a plain blue box).
BOXES = {
    # Calculus I
    ('ch01_sec1_3_limits_squeeze_theorem.md', '2. Properties (Laws) of Limits'): ('', 'The limit laws', 2),
    ('ch01_sec1_3_limits_squeeze_theorem.md', '3. The Squeeze Theorem'): ('thm', 'Theorem · the Squeeze Theorem', 4),
    ('ch01_sec1_4_continuity_ivt.md', '1. Definition of Continuity'): ('def', 'Definition · continuity at a point', 2),
    ('ch02_sec2_1_average_rate_of_change.md', '1. Definition'): ('def', 'Definition · average rate of change', 2),
    ('ch02_sec2_2_the_derivative.md', '1. Limit Definition'): ('def', 'Definition · the derivative', 2),
    ('ch02_sec2_4_product_rule_higher_order.md', 'Part I: The Product Rule'): ('thm', 'The product rule', 4),
    ('ch03_sec3_1_chain_rule.md', '1. Statement of the Chain Rule'): ('thm', 'The chain rule', 4),
    ('ch03_sec3_2_quotient_rule.md', '1. The Quotient Rule'): ('thm', 'The quotient rule', 2),
    ('ch04_sec4_1_linearization.md', '§'): ('def', 'Definition · linearization', 2),
    ('ch04_sec4_2_newtons_method.md', '1. The Newton Transform'): ('def', 'Definition · the Newton transform', 2),
    ('ch05_sec5_2_definite_integrals.md', '1. Constructing the Riemann Sum'): ('def', 'Definition · the definite integral', 2),
    ('ch05_sec5_3_fundamental_theorem.md', '1. FTC Part 2'): ('thm', 'Theorem · Fundamental Theorem, Part 2', 2),
    ('ch05_sec5_3_fundamental_theorem.md', '2. FTC Part 1'): ('thm', 'Theorem · Fundamental Theorem, Part 1', 2),
    ('ch06_sec6_1_volumes_by_slicing.md', '§'): ('thm', 'Volume by slicing', 2),
    # Calculus II
    ('ch06_sec6_3_growth_decay_cooling.md', '3. Newton'): ('', 'Newton’s law of cooling', 4),
    ('ch06_sec6_4_logarithms.md', '1. Defining'): ('def', 'Definition · the natural logarithm', 2),
    ('ch07_sec7_1_integration_by_parts.md', '1. The Integration by Parts Formula'): ('thm', 'Integration by parts', 2),
    ('ch08_sec8_2_arc_length.md', '1. Arc Length Formulas'): ('thm', 'Arc length', 4),
    ('ch10_sec10_5_taylor_series.md', '1. Taylor Polynomials'): ('def', 'Definition · Taylor polynomial', 2),
    # Calculus III: the lectures mark their own boxes, as blockquotes
}
