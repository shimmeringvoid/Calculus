/* Live versions of some of the drawn figures, for the optional Desmos graphs
   (see assets/config.js).  One entry per figure, under the figure's name:

     bounds  [left, right, bottom, top] of the window
     square  true: keep circles round (bottom and top are adjusted to the shape of the graph)
     open    true: show the list of expressions, with its sliders
     expr    the expressions, in Desmos's own notation; anything Desmos accepts in
             calculator.setExpression() may be given (latex, color, sliderBounds,
             lineStyle, pointStyle, hidden, parametricDomain, ...)

   To add a live graph to another figure, add an entry under that figure's file
   name (without ".svg").  Nothing else needs to change. */
(function () {
  var BLUE = "#2A3FA6", AMBER = "#8F5212", SOFT = "#7983C2", INK = "#33363F";
  window.CALCULUS_GRAPHS = {

    /* ------------------------------ Calculus I ------------------------------ */
    "c1-even-odd": { bounds: [-2.5, 2.5, -3.7, 4.5], open: true, expr: [
      { latex: "f(x)=x^2", color: BLUE },
      { latex: "g(x)=x^3", color: AMBER },
      { latex: "a=1.5", sliderBounds: { min: 0, max: 2, step: 0.05 } },
      { latex: "(a,f(a)),(-a,f(-a))", color: BLUE },
      { latex: "(a,g(a)),(-a,g(-a))", color: AMBER }
    ] },
    "c1-one-sided": { bounds: [-1.6, 3.6, -0.7, 3.3], expr: [
      { latex: "y=x^2\\{x<1\\}", color: BLUE },
      { latex: "y=3-x\\{x\\ge1\\}", color: AMBER },
      { latex: "(1,1)", color: BLUE, pointStyle: "OPEN" },
      { latex: "(1,2)", color: AMBER }
    ] },
    "c1-squeeze": { bounds: [-0.42, 0.42, -0.19, 0.19], expr: [
      { latex: "y=x^2\\sin(\\frac{1}{x})", color: BLUE },
      { latex: "y=x^2", color: AMBER, lineStyle: "DASHED" },
      { latex: "y=-x^2", color: AMBER, lineStyle: "DASHED" }
    ] },
    "c1-secant-tangent": { bounds: [-0.6, 2.9, -0.9, 5.6], open: true, expr: [
      { latex: "f(x)=x^2", color: BLUE },
      { latex: "a=1", sliderBounds: { min: -0.5, max: 2, step: 0.05 } },
      { latex: "h=1.3", sliderBounds: { min: -1, max: 1.5, step: 0.01 } },
      { latex: "m=\\frac{f(a+h)-f(a)}{h}" },
      { latex: "y=f(a)+m(x-a)", color: SOFT },
      { latex: "y=f(a)+f'(a)(x-a)", color: AMBER },
      { latex: "(a,f(a))", color: AMBER },
      { latex: "(a+h,f(a+h))", color: BLUE, pointStyle: "OPEN" }
    ] },
    "c1-no-derivative": { bounds: [-2.2, 2.2, -1.7, 3.1], expr: [
      { latex: "y=\\operatorname{abs}(2x)", color: BLUE },
      { latex: "y=\\sqrt[3]{x}", color: AMBER }
    ] },
    "c1-implicit-circle": { bounds: [-7, 7, -5.9, 5.9], square: true, open: true, expr: [
      { latex: "x^2+y^2=25", color: BLUE },
      { latex: "a=0.927", sliderBounds: { min: 0, max: 6.283, step: 0.001 } },
      { latex: "x\\cos(a)+y\\sin(a)=5", color: AMBER },
      { latex: "(5t\\cos(a),5t\\sin(a))", color: INK, lineStyle: "DASHED", parametricDomain: { min: "0", max: "1" } },
      { latex: "(5\\cos(a),5\\sin(a))", color: AMBER }
    ] },
    "c1-sine-cosine": { bounds: [-1.4, 7.1, -1.6, 1.75], open: true, expr: [
      { latex: "f(x)=\\sin(x)", color: BLUE },
      { latex: "y=\\cos(x)", color: AMBER },
      { latex: "a=1", sliderBounds: { min: -1, max: 7, step: 0.01 } },
      { latex: "y=f(a)+f'(a)(x-a)\\{a-1<x<a+1\\}", color: INK },
      { latex: "(a,f(a))", color: BLUE },
      { latex: "(a,f'(a))", color: AMBER }
    ] },
    "c1-linearization": { bounds: [-0.7, 9.6, -0.45, 3.7], open: true, expr: [
      { latex: "f(x)=\\sqrt{x}", color: BLUE },
      { latex: "a=4", sliderBounds: { min: 0.5, max: 9, step: 0.1 } },
      { latex: "y=f(a)+f'(a)(x-a)", color: AMBER },
      { latex: "(a,f(a))", color: AMBER }
    ] },
    "c1-newton": { bounds: [0.2, 2.6, -1.2, 3], open: true, expr: [
      { latex: "f(x)=x^2-2", color: BLUE },
      { latex: "x_0=2", sliderBounds: { min: 0.3, max: 3, step: 0.01 } },
      { latex: "x_1=x_0-\\frac{f(x_0)}{f'(x_0)}" },
      { latex: "x_2=x_1-\\frac{f(x_1)}{f'(x_1)}" },
      { latex: "y=f(x_0)+f'(x_0)(x-x_0)", color: AMBER },
      { latex: "y=f(x_1)+f'(x_1)(x-x_1)", color: AMBER, lineStyle: "DASHED" },
      { latex: "(x_0,f(x_0)),(x_1,f(x_1))", color: BLUE },
      { latex: "(x_1,0),(x_2,0)", color: AMBER }
    ] },
    "c1-closest-point": { bounds: [-2.2, 6.4, -0.6, 8.6], square: true, open: true, expr: [
      { latex: "y=3x", color: BLUE },
      { latex: "(1,7)", color: AMBER },
      { latex: "a=2.2", sliderBounds: { min: 0, max: 4, step: 0.01 } },
      { latex: "(a,3a)", color: BLUE },
      { latex: "(1+(a-1)t,7+(3a-7)t)", color: AMBER, lineStyle: "DASHED", parametricDomain: { min: "0", max: "1" } },
      { latex: "d=\\sqrt{(a-1)^2+(3a-7)^2}" }
    ] },
    "c1-riemann": { bounds: [-0.35, 3.6, -0.3, 2.95], open: true, expr: [
      { latex: "f(x)=\\sin(x)+1.5", color: BLUE },
      { latex: "a=0" },
      { latex: "b=\\pi" },
      { latex: "n=8", sliderBounds: { min: 1, max: 60, step: 1 } },
      { latex: "d=\\frac{b-a}{n}" },
      { latex: "0\\le y\\le f(a+d\\operatorname{floor}(\\frac{x-a}{d})+\\frac{d}{2})\\{a\\le x\\le b\\}", color: BLUE },
      { latex: "M=\\sum_{i=1}^{n}f(a+(i-\\frac{1}{2})d)d" },
      { latex: "I=\\int_{a}^{b}f(x)dx" }
    ] },
    "c1-signed-area": { bounds: [0.2, 5.75, -2.6, 7.4], open: true, expr: [
      { latex: "f(x)=x^3-10x^2+29x-20", color: BLUE },
      { latex: "0\\le y\\le f(x)\\{1\\le x\\le4\\}", color: BLUE },
      { latex: "f(x)\\le y\\le0\\{4\\le x\\le5\\}", color: AMBER },
      { latex: "A=\\int_{1}^{5}f(x)dx" }
    ] },
    "c1-ftc": { bounds: [-0.4, 4.1, -0.3, 3.4], open: true, expr: [
      { latex: "f(x)=1+0.42\\sin(1.5x)+0.12x", color: BLUE },
      { latex: "a=0.6" },
      { latex: "b=2.7", sliderBounds: { min: 0.6, max: 3.9, step: 0.01 } },
      { latex: "0\\le y\\le f(x)\\{a\\le x\\le b\\}", color: BLUE },
      { latex: "A(x)=\\int_{a}^{x}f(t)dt", color: AMBER, lineStyle: "DASHED" },
      { latex: "(b,A(b))", color: AMBER }
    ] },
    "trapezoid-rule": { bounds: [0.78, 2.22, -0.09, 1.16], open: true, expr: [
      { latex: "f(x)=\\frac{1}{x}", color: BLUE },
      { latex: "n=4", sliderBounds: { min: 1, max: 40, step: 1 } },
      { latex: "d=\\frac{1}{n}" },
      { latex: "X=[1,1+d,...,2]" },
      { latex: "(X,f(X))", color: AMBER, lines: true },
      { latex: "T=\\frac{d}{2}(f(1)+2\\sum_{i=1}^{n-1}f(1+id)+f(2))" },
      { latex: "\\ln(2)" }
    ] },

    /* ------------------------------ Calculus II ----------------------------- */
    "c2-inverse-reflection": { bounds: [-4.6, 4.6, -3.7, 3.7], square: true, open: true, expr: [
      { latex: "f(x)=\\frac{x^3}{4}+\\frac{x}{2}", color: BLUE },
      { latex: "x=f(y)", color: AMBER },
      { latex: "y=x", color: INK, lineStyle: "DASHED" },
      { latex: "a=2", sliderBounds: { min: -2.2, max: 2.2, step: 0.05 } },
      { latex: "(a,f(a))", color: BLUE },
      { latex: "(f(a),a)", color: AMBER }
    ] },
    "c2-arctan": { bounds: [-5.2, 5.2, -2.05, 2.05], expr: [
      { latex: "y=\\arctan(x)", color: BLUE },
      { latex: "y=\\arcsin(x)", color: AMBER },
      { latex: "y=\\frac{\\pi}{2}", color: INK, lineStyle: "DASHED" },
      { latex: "y=-\\frac{\\pi}{2}", color: INK, lineStyle: "DASHED" }
    ] },
    "c2-ln-area": { bounds: [-0.3, 5.3, -0.25, 2.6], open: true, expr: [
      { latex: "y=\\frac{1}{x}\\{x>0\\}", color: BLUE },
      { latex: "b=3.2", sliderBounds: { min: 1, max: 5, step: 0.01 } },
      { latex: "0\\le y\\le\\frac{1}{x}\\{1\\le x\\le b\\}", color: BLUE },
      { latex: "A=\\int_{1}^{b}\\frac{1}{t}dt" },
      { latex: "\\ln(b)" }
    ] },
    "c2-growth-decay": { bounds: [-0.4, 4.7, -0.35, 4.6], open: true, expr: [
      { latex: "A=1", sliderBounds: { min: 0.2, max: 4, step: 0.05 } },
      { latex: "r=0.4", sliderBounds: { min: -1, max: 1, step: 0.01 } },
      { latex: "y=Ae^{rx}\\{x\\ge0\\}", color: BLUE },
      { latex: "T=\\frac{\\ln(2)}{\\operatorname{abs}(r)}" },
      { latex: "(T,Ae^{rT})", color: AMBER }
    ] },
    "c2-hyperbolic": { bounds: [-2.7, 2.7, -3.4, 4.1], expr: [
      { latex: "y=\\cosh(x)", color: BLUE },
      { latex: "y=\\sinh(x)", color: AMBER },
      { latex: "y=\\frac{e^x}{2}", color: INK, lineStyle: "DASHED" }
    ] },
    "c2-improper": { bounds: [0.3, 7.3, -0.09, 1.18], open: true, expr: [
      { latex: "p=2", sliderBounds: { min: 0.5, max: 3, step: 0.05 } },
      { latex: "b=7", sliderBounds: { min: 1, max: 100, step: 1 } },
      { latex: "y=\\frac{1}{x^p}\\{x>0\\}", color: BLUE },
      { latex: "0\\le y\\le\\frac{1}{x^p}\\{1\\le x\\le b\\}", color: BLUE },
      { latex: "I=\\int_{1}^{b}\\frac{1}{x^p}dx" }
    ] },
    "c2-cycloid": { bounds: [-0.6, 13.4, -1.5, 4], square: true, open: true, expr: [
      { latex: "(t-\\sin(t),1-\\cos(t))", color: BLUE, parametricDomain: { min: "0", max: "4\\pi" } },
      { latex: "a=2.2", sliderBounds: { min: 0, max: 12.566, step: 0.01 } },
      { latex: "(x-a)^2+(y-1)^2=1", color: INK },
      { latex: "(a-t\\sin(a),1-t\\cos(a))", color: INK, parametricDomain: { min: "0", max: "1" } },
      { latex: "(a-\\sin(a),1-\\cos(a))", color: AMBER }
    ] },
    "c2-rose": { bounds: [-1.5, 1.5, -1.22, 1.22], square: true, open: true, expr: [
      { latex: "n=2", sliderBounds: { min: 1, max: 8, step: 1 } },
      { latex: "r=\\cos(n\\theta)", color: BLUE }
    ] },
    "c2-partial-sums": { bounds: [-0.5, 20.5, -0.1, 1.22], open: true, expr: [
      { latex: "n=9", sliderBounds: { min: 1, max: 20, step: 1 } },
      { latex: "S(m)=\\sum_{k=1}^{m}\\frac{1}{2^k}" },
      { latex: "N=[1,...,n]" },
      { latex: "(N,S(N))", color: BLUE },
      { latex: "y=1", color: AMBER, lineStyle: "DASHED" }
    ] },
    "c2-taylor-sine": { bounds: [-6.9, 6.9, -2.45, 2.45], open: true, expr: [
      { latex: "n=3", sliderBounds: { min: 0, max: 10, step: 1 } },
      { latex: "y=\\sin(x)", color: INK },
      { latex: "y=\\sum_{k=0}^{n}\\frac{(-1)^kx^{2k+1}}{(2k+1)!}", color: BLUE }
    ] },

    /* ------------------------------ Calculus III ---------------------------- */
    "c3-gradient": { bounds: [-3.1, 3.1, -2.3, 2.3], square: true, open: true, expr: [
      { latex: "x^2+2y^2=[0.5,1.5,3,5]", color: SOFT },
      { latex: "c=2", sliderBounds: { min: 0.1, max: 8, step: 0.05 } },
      { latex: "x^2+2y^2=c", color: BLUE }
    ] },
    "c3-lagrange": { bounds: [-2.6, 2.9, -1.75, 2.3], square: true, open: true, expr: [
      { latex: "x^2+y^2=1", color: BLUE },
      { latex: "c=1.414", sliderBounds: { min: -2.5, max: 2.5, step: 0.001 } },
      { latex: "x+y=c", color: AMBER },
      { latex: "x+y=[-1.5,-0.5,0.5]", color: SOFT }
    ] },
    "c3-region": { bounds: [-1.9, 3, -0.5, 4.7], open: true, expr: [
      { latex: "x^2\\le y\\le x+2", color: BLUE },
      { latex: "a=0.7", sliderBounds: { min: -1, max: 2, step: 0.01 } },
      { latex: "(a,a^2+t(a+2-a^2))", color: AMBER, parametricDomain: { min: "0", max: "1" } },
      { latex: "A=\\int_{-1}^{2}(x+2-x^2)dx" }
    ] }
  };
})();
