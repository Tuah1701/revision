"""Extra cards for the Pure 3 chapter decks (made when the combined Ch 1–5 deck was split):
a big-picture card per chapter, a second Logs worked example, and practice questions so every
chapter has at least three. All answers checked in sympy."""
from engine import card


def big(ch, title, rows, tip):
    body = "".join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in rows)
    return card(f"big{ch}", "Start", "The big picture", "Overview", f"""
<h2>{title}</h2>
<div class="tw"><table><tr><th>Question says…</th><th>Do this</th></tr>{body}</table></div>
<div class="note tip"><b>Method marks</b>{tip}</div>""", sec="Start")


def pq(lab, mk, q, a):
    return (f'<div class="pq"><div class="qh"><span>{lab}</span><span class="mk">[{mk}]</span></div>'
            f'<p class="qt">{q}</p><div class="ans"><b>Answer</b>{a}</div></div>')


LEDE = {
    1: "Modulus, polynomials and the factor/remainder theorems, partial fractions and the binomial for rational \\(n\\). From your KYUEM Algebra note.",
    2: "Log laws, exponential equations and turning curves into straight lines. From your KYUEM Logs &amp; Exp note.",
    3: "sec, cosec, cot, compound and double angles, and the \\(R\\cos(\\theta\\pm\\alpha)\\) form. From your KYUEM Trig note.",
    4: "Product, quotient and chain rules, implicit and parametric differentiation. From your note, Exercise 1 and the tutorial.",
    5: "Standard integrals, trig tricks, substitution, by parts and partial fractions. From your KYUEM Integration note.",
}

BIG = {
    1: big(1, "Four question types, four tools", [
        ("Solve \\(|\\ldots| = \\ldots\\) or \\(<\\)", "Square if both sides are moduli; otherwise split ± and check"),
        ("\\((ax-b)\\) is a factor / remainder is…", "Substitute \\(x = b/a\\)"),
        ("Express in partial fractions", "Pick the form from the denominator first"),
        ("Expand in ascending powers, state validity", "Factor out \\(a^n\\), binomial, \\(|bx/a| < 1\\)"),
    ], "Show the substitution (e.g. \\(f(-\\tfrac12) = 0\\)) and the form of partial fractions before the numbers."),
    2: big(2, "Logs undo powers", [
        ("Solve \\(a^x = b\\)", "Take ln of both sides: \\(x = \\ln b / \\ln a\\)"),
        ("Quadratic in \\(a^x\\)", "Let \\(u = a^x\\); reject \\(u \\le 0\\)"),
        ("Log equation", "Combine into one log, then remove it; check every argument is positive"),
        ("Straight-line graph of \\(\\ln y\\)", "\\(y = Ax^n\\): \\(\\ln y\\) vs \\(\\ln x\\) · \\(y = Ab^x\\): \\(\\ln y\\) vs \\(x\\)"),
    ], "Write the linear form (\\(\\ln y = n\\ln x + \\ln A\\)) before reading gradient and intercept."),
    3: big(3, "Pick the identity that leaves one function", [
        ("Prove / show that", "Work on one side only; turn everything into sin and cos"),
        ("Equation with \\(\\sec^2\\) or \\(\\cot^2\\)", "\\(1+\\tan^2 = \\sec^2\\), \\(1+\\cot^2 = \\operatorname{cosec}^2\\) → quadratic"),
        ("\\(\\cos 2\\theta\\) with \\(\\sin\\theta\\)", "Use \\(1 - 2\\sin^2\\theta\\)"),
        ("\\(a\\sin\\theta + b\\cos\\theta\\)", "\\(R\\sin(\\theta+\\alpha)\\); shift the interval"),
    ], "List every root in the interval; one missing angle loses the final A1."),
    4: big(4, "Which rule?", [
        ("Product / quotient / function of a function", "Product, quotient, chain rule"),
        ("Equation mixes \\(x\\) and \\(y\\)", "Implicit: differentiate term by term, \\(y\\) terms get \\(\\frac{dy}{dx}\\)"),
        ("\\(x\\) and \\(y\\) in terms of \\(t\\)", "Parametric: \\(\\frac{dy}{dx} = \\frac{dy/dt}{dx/dt}\\)"),
        ("Stationary point / tangent / normal", "Set \\(\\frac{dy}{dx} = 0\\) / use \\(y - y_1 = m(x - x_1)\\)"),
    ], "Write the derivative unsimplified first: that line is the M1."),
    5: big(5, "Choose the method from the integrand", [
        ("Standard form or \\(f'(x)/f(x)\\)", "Write it down (with the \\(\\frac1a\\) for \\(ax+b\\))"),
        ("\\(\\sin^2, \\cos^2\\)", "Double-angle identity first"),
        ("Told to use \\(u = \\ldots\\)", "Substitute, change \\(dx\\) and the limits"),
        ("Product like \\(x e^x\\), \\(x\\ln x\\)", "By parts: \\(u\\) by LATE"),
        ("Rational function", "Partial fractions, then ln"),
    ], "Show the integrated expression before substituting limits."),
}

WES = {
    2: [card("we-log2", "Worked examples", "Linearising y = A bˣ", "Worked example", r"""
<h2>Linearising \(y = Ab^x\)</h2>
<p><b>Q:</b> Variables \(x\) and \(y\) satisfy \(y = Ab^x\). The graph of \(\ln y\) against \(x\) is a straight line through \((1, 2.0)\) and \((4, 3.8)\). Find \(A\) and \(b\) to 3 s.f.</p>
<ol class="steps">
<li><b>Method:</b> take ln of both sides to get a straight line.</li>
<li><span class="tag">B1</span> \(\ln y = x\ln b + \ln A\): gradient \(\ln b\), intercept \(\ln A\)</li>
<li><span class="tag">M1</span> Gradient \(= \dfrac{3.8 - 2.0}{4 - 1} = 0.6\), so \(\ln b = 0.6\)</li>
<li><span class="tag">A1</span> \(b = e^{0.6} = 1.82\)</li>
<li><span class="tag">M1</span> \(\ln A = 2.0 - 0.6(1) = 1.4\)</li>
<li><span class="tag">A1</span> \(A = e^{1.4} = 4.06\)</li>
</ol>
<div class="note trap"><b>Intercept is \(\ln A\)</b>Writing \(A = 1.4\) loses the last two marks.</div>""", sec="Worked examples")],
}

PQS = {
    1: [pq("Factor &amp; remainder", 5,
           "The polynomial \\(p(x) = 2x^3 + ax^2 + bx + 6\\) has a factor \\((x+2)\\) and leaves remainder 15 when divided by \\((x-1)\\). (a) Find \\(a\\) and \\(b\\). (b) Hence show that \\(p(x) = 0\\) has only one real root.",
           "(a) \\(p(-2) = 0\\): \\(4a - 2b = 10\\). \\(p(1) = 15\\): \\(a + b = 7\\). So \\(a = 4,\\ b = 3\\). (b) \\(p(x) = (x+2)(2x^2+3)\\); \\(2x^2 + 3 > 0\\) for all \\(x\\), so the only real root is \\(x = -2\\).")],
    2: [pq("Exponential equation", 3,
           "Solve \\(3^{x+1} = 5^x\\), giving \\(x\\) to 3 s.f.",
           "\\((x+1)\\ln 3 = x\\ln 5 \\Rightarrow x(\\ln 5 - \\ln 3) = \\ln 3 \\Rightarrow x = \\dfrac{\\ln 3}{\\ln 5 - \\ln 3} = 2.15\\).")],
    3: [pq("Identity", 3,
           "Prove that \\(\\dfrac{1 + \\cos 2\\theta}{\\sin 2\\theta} \\equiv \\cot\\theta\\).",
           "\\(\\dfrac{1 + 2\\cos^2\\theta - 1}{2\\sin\\theta\\cos\\theta} = \\dfrac{2\\cos^2\\theta}{2\\sin\\theta\\cos\\theta} = \\dfrac{\\cos\\theta}{\\sin\\theta} = \\cot\\theta\\)."),
        pq("sec² equation", 4,
           "Solve \\(\\sec^2\\theta = 3\\tan\\theta - 1\\) for \\(0° \\le \\theta \\le 180°\\).",
           "\\(1 + \\tan^2\\theta = 3\\tan\\theta - 1 \\Rightarrow \\tan^2\\theta - 3\\tan\\theta + 2 = 0 \\Rightarrow (\\tan\\theta - 1)(\\tan\\theta - 2) = 0\\). \\(\\theta = 45°\\) or \\(\\theta = 63.4°\\).")],
    4: [pq("Implicit", 4,
           "Find the gradient of the curve \\(x^2 + xy + y^2 = 7\\) at the point \\((1, 2)\\).",
           "\\(2x + y + x\\frac{dy}{dx} + 2y\\frac{dy}{dx} = 0 \\Rightarrow \\frac{dy}{dx} = -\\dfrac{2x + y}{x + 2y} = -\\dfrac{4}{5}\\)."),
        pq("Parametric", 4,
           "A curve has parametric equations \\(x = t^2,\\ y = t^3 - 3t\\). Find the coordinates of the stationary points.",
           "\\(\\frac{dy}{dx} = \\dfrac{3t^2 - 3}{2t} = 0 \\Rightarrow t = \\pm 1\\). \\(t = 1\\): \\((1, -2)\\); \\(t = -1\\): \\((1, 2)\\).")],
    5: [pq("By parts", 5,
           "Show that \\(\\displaystyle\\int_0^{\\pi/4} x\\sec^2 x\\,dx = \\frac{\\pi}{4} - \\frac12\\ln 2\\).",
           "\\(u = x,\\ v' = \\sec^2 x\\): \\(\\left[x\\tan x\\right]_0^{\\pi/4} - \\int_0^{\\pi/4}\\tan x\\,dx = \\frac{\\pi}{4} + \\left[\\ln\\cos x\\right]_0^{\\pi/4} = \\frac{\\pi}{4} + \\ln\\frac{1}{\\sqrt2} = \\frac{\\pi}{4} - \\frac12\\ln 2\\)."),
        pq("Trig integral", 3,
           "Find \\(\\displaystyle\\int 4\\cos^2 2x\\,dx\\).",
           "\\(4\\cos^2 2x = 2(1 + \\cos 4x)\\), so the integral is \\(2x + \\tfrac12\\sin 4x + c\\).")],
}
