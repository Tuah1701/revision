"""9709 Paper 3 (Pure 3) · Chapters 1-5: Algebra, Logs & exponentials, Trigonometry, Differentiation, Integration.
Built from Tuah's KYUEM CollaNote notes (Algebra, Logs & Exp, Trig, Differentiation, Integration notes,
Chapter 4 Exercise 1, Differentiation tutorial, topical paper set 1). Every answer checked in sympy."""
import pathlib
import engine
from fixids import unique_markers
from engine import card
from m1_mechanics import tg

HERE = pathlib.Path(__file__).parent


def build():
    C = []
    C.append(card("cover", "Start", "Pure 3 · Chapters 1–5", "Cover", r"""
<p class="sec" style="margin:0">CAIE 9709 · A Level · Paper 3 · Pure Mathematics 3</p>
<p class="cover-k">\(\int u\,v'\)</p>
<h1>Pure 3 · Chapters 1–5</h1>
<p class="lede">Everything in your KYUEM notes so far: modulus, polynomials, partial fractions, binomial for rational \(n\), logs and linearising, sec/cosec/cot, compound and double angles, \(R\cos(\theta\pm\alpha)\), product/quotient/chain, implicit and parametric, and every integration method.</p>
<div class="stat"><div><b>15</b>idea cards</div><div><b>5</b>worked examples</div><div><b>7</b>practice Qs</div></div>
<p><a href="index.html">Open Revision Hub</a></p>
<div class="swipehint">Swipe or use the arrows · tap ☰ for contents</div>""", sec="Start"))

    C.append(card("gaps", "Start", "Your notes at a glance", "Overview", r"""
<h2>What your notes cover, and what's still blank</h2>
<div class="tw"><table>
<tr><th>Chapter</th><th>Notes</th><th>Status</th></tr>
<tr><td class="k">1 Algebra</td><td>23 pp, all examples written up</td><td>Done</td></tr>
<tr><td class="k">2 Logs &amp; exp</td><td>15 pp</td><td><b>"Modelling the curve" page empty</b></td></tr>
<tr><td class="k">3 Trig</td><td>29 pp, all filled</td><td>Done</td></tr>
<tr><td class="k">4 Differentiation</td><td>Note + Ex 1 + 18-pp tutorial + mixed ex.</td><td>Done</td></tr>
<tr><td class="k">5 Integration</td><td>22 pp, filled to substitution</td><td><b>By parts &amp; partial fractions pages empty</b></td></tr>
</table></div>
<div class="note trap"><b>Topical Set 1</b>602 pages of past-paper Qs. Only ~16 pages attempted, all in Algebra. Logs (p160), Trig (p250), Diff (p345) and Integration (p459) are untouched.</div>
<div class="note tip"><b>Not in the notes yet</b>Numerical methods, vectors, differential equations, complex numbers. Those come later in the syllabus.</div>""", sec="Start"))

    A = "1 Algebra"
    C.append(card("mod", A, "Modulus equations & inequalities", "Concept", r"""
<h2>Three types in your notes</h2>
<div class="def"><div class="lab">Key facts</div>
<p>\(|a| = |b| \iff a^2 = b^2\) · \(|x-a| < b \iff a-b < x < a+b\)</p></div>
<ul>
<li><b>Type 1</b> \(|ax+b| = cx+d\): split into \(\pm\), then <b>check</b> each root in the original.</li>
<li><b>Type 2</b> \(|ax+b| = |cx+d|\) or \(<\): <b>square both sides</b>, solve the quadratic, read the region.</li>
<li><b>Type 3</b> \(|ax+b| < cx+d\): sketch both graphs; find intersections; read off.</li>
</ul>
<div class="note trap"><b>Squaring trap</b>Only square when <b>both sides are moduli</b> (or known non-negative). Squaring \(|x-2| = \tfrac13 x\)-type equations is fine only if you check roots after.</div>""", sec=A))

    C.append(card("poly", A, "Division, factor & remainder theorem", "Concept", r"""
<h2>Polynomials</h2>
<div class="def"><div class="lab">Remainder theorem</div><p>\(f(x) \div (ax-b)\) leaves remainder \(f\!\left(\tfrac{b}{a}\right)\)</p></div>
<div class="def"><div class="lab">Factor theorem</div><p>\((ax-b)\) is a factor \(\iff f\!\left(\tfrac{b}{a}\right) = 0\)</p></div>
<ul>
<li>Two unknowns \(a, b\) → two conditions → simultaneous equations.</li>
<li>Quadratic factor (e.g. \(x^2+x+2\)): <b>long division</b>, then set the remainder \(\equiv 0\) (both coefficients zero).</li>
</ul>
<div class="note tip"><b>Divisor \(2x+1\)</b>Substitute \(x = -\tfrac12\), not \(x = -1\).</div>""", sec=A))

    C.append(card("pf", A, "Partial fractions", "Concept", r"""
<h2>Choose the right form first</h2>
<div class="tw"><table>
<tr><th>Denominator</th><th>Form</th></tr>
<tr><td class="k">\((x+1)(x+2)\)</td><td>\(\frac{A}{x+1} + \frac{B}{x+2}\)</td></tr>
<tr><td class="k">\((x+1)^2(x-3)\)</td><td>\(\frac{A}{x+1} + \frac{B}{(x+1)^2} + \frac{C}{x-3}\)</td></tr>
<tr><td class="k">\((x-2)(x^2+3)\)</td><td>\(\frac{A}{x-2} + \frac{Bx+C}{x^2+3}\)</td></tr>
<tr><td class="k">Improper (deg top ≥ deg bottom)</td><td>\(A + \) proper part (divide first)</td></tr>
</table></div>
<div class="note tip"><b>Fast constants</b>Cover-up / substitute the roots; then compare \(x^2\) coefficients or put \(x=0\) for the rest.</div>""", sec=A))

    C.append(card("bin", A, "Binomial for rational n", "Concept", r"""
<h2>\((1+x)^n\) for any rational \(n\)</h2>
<div class="formula">\((1+x)^n = 1 + nx + \dfrac{n(n-1)}{2!}x^2\)<br>\(\qquad + \dfrac{n(n-1)(n-2)}{3!}x^3 + \dots\)</div>
<ul>
<li>Infinite series; valid only for \(|x| < 1\).</li>
<li>\((a+bx)^n\): factor out \(a^n\) first: \(a^n\left(1+\tfrac{b}{a}x\right)^n\), valid for \(|x| < \tfrac{|a|}{|b|}\).</li>
<li>After partial fractions, the combined validity is the <b>smallest</b> range.</li>
</ul>
<div class="note trap"><b>Common loss</b>Forgetting the \(a^n\) outside, or writing \((2+x)^{-2} = 2^{-2}(1+x)^{-2}\) instead of \(\left(1+\tfrac{x}{2}\right)^{-2}\).</div>""", sec=A))

    L = "2 Logs & exp"
    C.append(card("logs", L, "Laws & solving equations", "Concept", r"""
<h2>Logs undo powers</h2>
<div class="def"><div class="lab">Definition</div><p>\(y = a^x \iff x = \log_a y\) · \(y = e^x \iff x = \ln y\)</p></div>
<p>\(\log xy = \log x + \log y\) · \(\log\frac{x}{y} = \log x - \log y\) · \(\log x^n = n\log x\)</p>
<ul>
<li>Unknown in the power: take \(\ln\) of both sides.</li>
<li>Terms like \(2^x\) and \(2^{-x}\): let \(y = 2^x\) → quadratic in \(y\); reject \(y \le 0\).</li>
<li>Log equations: combine into one log each side, drop logs, then <b>check the domain</b> (arguments \(> 0\)).</li>
</ul>""", sec=L))

    C.append(card("lin", L, "Linearising (modelling the curve)", "Concept", r"""
<h2>Turn a curve into \(Y = mX + c\)</h2>
<div class="tw"><table>
<tr><th>Model</th><th>Take logs</th><th>Plot</th><th>Gradient / intercept</th></tr>
<tr><td class="k">\(y = Ax^n\)</td><td>\(\ln y = n\ln x + \ln A\)</td><td>\(\ln y\) vs \(\ln x\)</td><td>\(n\) / \(\ln A\)</td></tr>
<tr><td class="k">\(y = Ab^x\)</td><td>\(\ln y = x\ln b + \ln A\)</td><td>\(\ln y\) vs \(x\)</td><td>\(\ln b\) / \(\ln A\)</td></tr>
<tr><td class="k">\(y = Ae^{kx}\)</td><td>\(\ln y = kx + \ln A\)</td><td>\(\ln y\) vs \(x\)</td><td>\(k\) / \(\ln A\)</td></tr>
</table></div>
<div class="note trap"><b>Intercept is \(\ln A\), not \(A\)</b>Finish with \(A = e^{c}\). This is the page still blank in your notes: do the topical Qs from p160.</div>""", sec=L))

    T = "3 Trig"
    C.append(card("recip", T, "Reciprocal functions & identities", "Concept", r"""
<h2>sec, cosec, cot</h2>
<p>\(\sec x = \frac{1}{\cos x}\) · \(\operatorname{cosec} x = \frac{1}{\sin x}\) · \(\cot x = \frac{1}{\tan x} = \frac{\cos x}{\sin x}\)</p>
<div class="def"><div class="lab">Pythagorean identities</div>
<p>\(\sin^2x + \cos^2x \equiv 1\) · \(1 + \tan^2x \equiv \sec^2x\) · \(1 + \cot^2x \equiv \operatorname{cosec}^2x\)</p></div>
<ul>
<li>Range: \(|\sec x| \ge 1\), \(|\operatorname{cosec} x| \ge 1\); cot takes all values.</li>
<li>Equation in \(\sec^2\) and \(\tan\)? Replace \(\sec^2\) → quadratic in \(\tan\).</li>
</ul>""", sec=T))

    C.append(card("comp", T, "Compound & double angles", "Concept", r"""
<h2>Formula booklet, but know them cold</h2>
<p>\(\sin(A\pm B) = \sin A\cos B \pm \cos A\sin B\)</p>
<p>\(\cos(A\pm B) = \cos A\cos B \mp \sin A\sin B\)</p>
<p>\(\tan(A\pm B) = \dfrac{\tan A \pm \tan B}{1 \mp \tan A\tan B}\)</p>
<div class="def"><div class="lab">Double angle</div>
<p>\(\sin 2A = 2\sin A\cos A\) · \(\tan 2A = \frac{2\tan A}{1-\tan^2A}\)</p>
<p>\(\cos 2A = \cos^2A - \sin^2A\)<br>\(\phantom{\cos 2A} = 2\cos^2A - 1 = 1 - 2\sin^2A\)</p></div>
<div class="note tip"><b>Pick the cos 2A form</b>Equation has \(\sin\theta\) → use \(1-2\sin^2\). Has \(\cos\theta\) → \(2\cos^2-1\). Integrating \(\cos^2x\) → \(\tfrac12(1+\cos 2x)\).</div>
<div class="note trap"><b>Don't divide by \(\sin\theta\) or \(\tan\theta\)</b>Factorise instead, or you lose \(\sin\theta = 0\) solutions.</div>""", sec=T))

    C.append(card("rform", T, "R cos(θ ± α) / R sin(θ ± α)", "Concept", r"""
<h2>\(a\sin\theta + b\cos\theta\) as one wave</h2>
<ol>
<li>Expand the target form, e.g. \(R\sin(\theta+\alpha)\) \(= R\sin\theta\cos\alpha + R\cos\theta\sin\alpha\).</li>
<li>Match: \(R\cos\alpha = a\), \(R\sin\alpha = b\).</li>
<li>\(R = \sqrt{a^2+b^2}\), \(\tan\alpha = \frac{b}{a}\).</li>
</ol>
<div class="def"><div class="lab">Max / min</div><p>\(R\sin(\theta+\alpha)\) ranges over \([-R, R]\). For \(\frac{k}{c + R\sin(\theta+\alpha)}\), max when the denominator is <b>smallest positive</b>.</p></div>
<div class="note trap"><b>Interval shift</b>Solving for \(\theta+\alpha\)? The range becomes \(\alpha \le \theta+\alpha \le 360°+\alpha\). Write it down before listing angles.</div>""", sec=T))

    D = "4 Differentiation"
    C.append(card("rules", D, "Standard derivatives & rules", "Concept", r"""
<h2>The toolkit</h2>
<div class="tw"><table>
<tr><th>\(y\)</th><th>\(\frac{dy}{dx}\)</th><th>\(y\)</th><th>\(\frac{dy}{dx}\)</th></tr>
<tr><td>\(e^{f(x)}\)</td><td>\(f'(x)e^{f(x)}\)</td><td>\(\ln f(x)\)</td><td>\(\frac{f'(x)}{f(x)}\)</td></tr>
<tr><td>\(\sin f(x)\)</td><td>\(f'\cos f\)</td><td>\(\cos f(x)\)</td><td>\(-f'\sin f\)</td></tr>
<tr><td>\(\tan f(x)\)</td><td>\(f'\sec^2 f\)</td><td>\(\tan^{-1}x\)</td><td>\(\frac{1}{1+x^2}\)</td></tr>
</table></div>
<p><b>Product:</b> \((uv)' = uv' + vu'\) · <b>Quotient:</b> \(\left(\frac{u}{v}\right)' = \frac{vu' - uv'}{v^2}\)</p>
<div class="note tip"><b>Simplify logs first</b>\(\ln(x^3) = 3\ln x\) and \(\ln\sqrt{\frac{x+1}{x-1}} = \tfrac12\ln(x+1) - \tfrac12\ln(x-1)\) save a quotient rule.</div>""", sec=D))

    C.append(card("impl", D, "Implicit differentiation", "Concept", r"""
<h2>Differentiate every term w.r.t. \(x\)</h2>
<ul>
<li>\(\frac{d}{dx}(y^n) = ny^{n-1}\frac{dy}{dx}\)</li>
<li>\(\frac{d}{dx}(xy) = x\frac{dy}{dx} + y\) (product rule)</li>
<li>\(\frac{d}{dx}(\sin y) = \cos y\,\frac{dy}{dx}\)</li>
</ul>
<p>Collect \(\frac{dy}{dx}\) terms on one side, factorise, divide.</p>
<div class="note tip"><b>Stationary points</b>Set the <b>numerator</b> of \(\frac{dy}{dx}\) to 0 → a relation (e.g. \(y = 2x\)); substitute it back into the <b>curve</b>.</div>""", sec=D))

    C.append(card("param", D, "Parametric differentiation", "Concept", r"""
<h2>\(x = f(t),\ y = g(t)\)</h2>
<div class="formula">\(\dfrac{dy}{dx} = \dfrac{dy/dt}{dx/dt}\)</div>
<ul>
<li>Tangent at \(t = k\): find the point \((f(k), g(k))\) and gradient, then \(y - y_1 = m(x - x_1)\).</li>
<li>Normal: gradient \(-\frac{1}{m}\).</li>
<li>Stationary: \(\frac{dy}{dt} = 0\) (with \(\frac{dx}{dt} \ne 0\)).</li>
</ul>
<div class="note trap"><b>Radians</b>Any trig parametric (\(x = 4\cos\theta\)) needs the calculator in <b>radians</b>.</div>""", sec=D))

    I = "5 Integration"
    C.append(card("std", I, "Standard integrals & trig tricks", "Concept", r"""
<h2>Reverse the derivatives</h2>
<div class="tw"><table>
<tr><th>\(f(x)\)</th><th>\(\int f\,dx\)</th></tr>
<tr><td>\(e^{ax+b}\)</td><td>\(\frac1a e^{ax+b}\)</td></tr>
<tr><td>\(\frac{1}{ax+b}\)</td><td>\(\frac1a\ln|ax+b|\)</td></tr>
<tr><td>\(\sin(ax+b)\), \(\cos(ax+b)\)</td><td>\(-\frac1a\cos(ax+b)\), \(\frac1a\sin(ax+b)\)</td></tr>
<tr><td>\(\sec^2(ax+b)\)</td><td>\(\frac1a\tan(ax+b)\)</td></tr>
<tr><td>\(\frac{1}{a^2+x^2}\)</td><td>\(\frac1a\tan^{-1}\frac{x}{a}\)</td></tr>
<tr><td>\(\frac{f'(x)}{f(x)}\)</td><td>\(\ln|f(x)|\)</td></tr>
</table></div>
<div class="note tip"><b>Trig powers</b>\(\cos^2x = \tfrac12(1+\cos2x)\), \(\sin^2x = \tfrac12(1-\cos2x)\), \(\tan^2x = \sec^2x - 1\).</div>""", sec=I))

    C.append(card("sub", I, "Substitution", "Concept", r"""
<h2>Reverse chain rule</h2>
<ol>
<li>From \(u = g(x)\), write \(du = g'(x)\,dx\); replace <b>every</b> \(x\) and \(dx\).</li>
<li><b>Change the limits</b> to \(u\)-values (definite integrals).</li>
<li>Integrate in \(u\); don't switch back if limits are in \(u\).</li>
</ol>
<div class="note trap"><b>#1 lost mark</b>Using the old \(x\)-limits after substituting. Write "\(x=1 \Rightarrow u=\dots\)" as a line of working.</div>""", sec=I))

    C.append(card("ibp", I, "By parts & partial fractions", "Concept", r"""
<h2>The two blank pages in your notes</h2>
<div class="formula">\(\displaystyle\int u\,\frac{dv}{dx}\,dx = uv - \int v\,\frac{du}{dx}\,dx\)</div>
<p><b>Choose \(u\)</b> (LATE): <b>L</b>og, <b>A</b>lgebraic, <b>T</b>rig, <b>E</b>xponential. \(\ln x\) is always \(u\).</p>
<ul>
<li>\(x^2e^x\), \(x^2\cos x\): by parts <b>twice</b>.</li>
<li>\(\int \ln x\,dx\): take \(u = \ln x\), \(\frac{dv}{dx} = 1\).</li>
</ul>
<div class="def"><div class="lab">Partial fractions → logs</div><p>\(\int \frac{5x+7}{(x+1)(x+2)}dx = \int\left(\frac{2}{x+1} + \frac{3}{x+2}\right)dx\)</p><p>\(= 2\ln|x+1| + 3\ln|x+2| + c\)</p></div>""", sec=I))

    W = "Worked examples"
    C.append(card("we1", W, "Example 1: PF + binomial", "Worked example", r"""
<h2>Example 1 · Partial fractions then expansion (from your Algebra note)</h2>
<p><b>Q:</b> (a) Express \(\dfrac{x^2+7x-6}{(x-1)(x-2)(x+1)}\) in partial fractions. (b) Hence expand it in ascending powers of \(x\) up to \(x^3\), stating the range of validity.</p>
<ol class="steps">
<li><b>Method:</b> three distinct linear factors, then binomial with \(n=-1\).</li>
<li>""" + tg("B1") + r""" Form \(\frac{A}{x-1} + \frac{B}{x-2} + \frac{C}{x+1}\); \(x=1\): \(2 = -2A \Rightarrow A=-1\)</li>
<li>""" + tg("B1", "B1") + r""" \(x=2\): \(12 = 3B \Rightarrow B=4\); \(x=-1\): \(-12 = 6C \Rightarrow C=-2\)</li>
<li>""" + tg("M1") + r""" Rewrite: \(\frac{1}{1-x} - \frac{2}{1-\frac{x}{2}} - \frac{2}{1+x}\) and expand each with \((1+y)^{-1}\)</li>
<li>\((1+x+x^2+x^3) - 2(1+\tfrac x2+\tfrac{x^2}4+\tfrac{x^3}8) - 2(1-x+x^2-x^3)\)</li>
<li>""" + tg("A1", "A1") + r""" \(= -3 + 2x - \tfrac32x^2 + \tfrac{11}{4}x^3\)</li>
<li>""" + tg("B1") + r""" Valid for \(|x| < 1\) (the tighter of \(|x|<1\) and \(|x|<2\))</li>
</ol>
<div class="note link"><b>Check</b>At \(x=0\) the original is \(\frac{-6}{(-1)(-2)(1)} = -3\) ✓</div>""", sec=W))

    C.append(card("we2", W, "Example 2: modulus with exponentials", "Worked example", r"""
<h2>Example 2 · \(2|3^x - 1| = 3^x\) (from your Logs note)</h2>
<p><b>Q:</b> Solve \(2|3^x-1| = 3^x\), giving answers to 3 s.f.</p>
<ol class="steps">
<li><b>Method:</b> split the modulus into \(\pm\) cases, then take logs.</li>
<li>""" + tg("M1") + r""" Case \(+\): \(2(3^x - 1) = 3^x \Rightarrow 3^x = 2\)</li>
<li>""" + tg("A1") + r""" \(x = \frac{\ln 2}{\ln 3} = 0.631\)</li>
<li>""" + tg("M1") + r""" Case \(-\): \(2(1 - 3^x) = 3^x \Rightarrow 3^x = \frac23\)</li>
<li>""" + tg("A1") + r""" \(x = \frac{\ln(2/3)}{\ln 3} = -0.369\)</li>
</ol>
<div class="note trap"><b>Both valid?</b>Both give \(3^x > 0\), so both stand. A negative value of \(3^x\) would be rejected.</div>""", sec=W))

    C.append(card("we3", W, "Example 3: R sin(θ + α)", "Worked example", r"""
<h2>Example 3 · \(3\sin\theta + 4\cos\theta = 2\) (from your Trig note)</h2>
<p><b>Q:</b> (a) Express \(3\sin\theta + 4\cos\theta\) as \(R\sin(\theta+\alpha)\), \(R>0\), \(0<\alpha<90°\). (b) Solve \(3\sin\theta + 4\cos\theta = 2\) for \(0 \le \theta \le 360°\).</p>
<ol class="steps">
<li><b>Method:</b> \(R\sin(\theta+\alpha)\) form, then solve with a shifted interval.</li>
<li>""" + tg("B1") + r""" \(R = \sqrt{3^2+4^2} = 5\)</li>
<li>""" + tg("M1", "A1") + r""" \(R\cos\alpha = 3,\ R\sin\alpha = 4 \Rightarrow \tan\alpha = \frac43,\ \alpha = 53.13°\)</li>
<li>""" + tg("M1") + r""" \(\sin(\theta+53.13°) = 0.4\), with \(53.13° \le \theta+\alpha \le 413.13°\)</li>
<li>Basic angle \(23.58°\) is out of range, so \(\theta+\alpha = 156.42°,\ 383.58°\)</li>
<li>""" + tg("A1", "A1") + r""" \(\theta = 103.3°,\ 330.4°\)</li>
</ol>
<div class="note tip"><b>Max / min</b>\(5\sin(\theta+\alpha)\) has max 5, min −5. So \(\frac{1}{7+5\sin(\theta+\alpha)}\) has max \(\frac12\).</div>""", sec=W))

    C.append(card("we4", W, "Example 4: implicit tangent", "Worked example", r"""
<h2>Example 4 · Tangent to \(y^3 + xy = 2\) at \((1, 1)\)</h2>
<p><b>Q:</b> (a) Find \(\frac{dy}{dx}\) in terms of \(x\) and \(y\). (b) Find the equation of the tangent at \((1,1)\).</p>
<ol class="steps">
<li><b>Method:</b> implicit differentiation, product rule on \(xy\).</li>
<li>""" + tg("B1", "M1") + r""" \(3y^2\frac{dy}{dx} + x\frac{dy}{dx} + y = 0\)</li>
<li>""" + tg("A1") + r""" \(\frac{dy}{dx} = \dfrac{-y}{3y^2 + x}\)</li>
<li>""" + tg("M1") + r""" At \((1,1)\): \(m = \frac{-1}{4}\)</li>
<li>""" + tg("A1") + r""" \(y - 1 = -\tfrac14(x - 1) \Rightarrow x + 4y = 5\)</li>
</ol>""", sec=W))

    C.append(card("we5", W, "Example 5: by parts twice", "Worked example", r"""
<h2>Example 5 · \(\int x^2\cos x\,dx\) (the empty page in your Integration note)</h2>
<p><b>Q:</b> Find \(\displaystyle\int x^2\cos x\,dx\).</p>
<ol class="steps">
<li><b>Method:</b> integration by parts twice, \(u = x^2\) then \(u = x\).</li>
<li>""" + tg("M1") + r""" \(u = x^2,\ v' = \cos x \Rightarrow v = \sin x\): \(x^2\sin x - \int 2x\sin x\,dx\)</li>
<li>""" + tg("M1") + r""" \(u = 2x,\ v' = \sin x \Rightarrow v = -\cos x\): \(\int 2x\sin x\,dx = -2x\cos x + \int 2\cos x\,dx\)</li>
<li>\(= -2x\cos x + 2\sin x\)</li>
<li>""" + tg("A1") + r""" \(\int x^2\cos x\,dx = x^2\sin x + 2x\cos x - 2\sin x + c\)</li>
</ol>
<div class="note trap"><b>Sign slip</b>The second integral is subtracted: \(-(-2x\cos x + 2\sin x)\). Bracket it before expanding.</div>""", sec=W))

    C.append(card("traps", "Mistakes", "Common mistakes", "Concept", r"""
<h2>Where P3 marks are lost (Ch 1–5)</h2>
<div class="note trap"><b>Modulus</b>Squaring a one-sided modulus and keeping a root that fails the original.</div>
<div class="note trap"><b>Binomial</b>Forgetting \(a^n\) in \((a+bx)^n\), or no range of validity.</div>
<div class="note trap"><b>Logs</b>Taking the intercept as \(A\) instead of \(\ln A\); keeping \(x\) that makes a log argument negative.</div>
<div class="note trap"><b>Trig</b>Dividing by \(\sin\theta\) and losing roots; not shifting the interval for \(\theta+\alpha\); degrees in calculus.</div>
<div class="note trap"><b>Differentiation</b>\(\frac{d}{dx}(xy) \ne x\frac{dy}{dx}\): it's \(x\frac{dy}{dx}+y\).</div>
<div class="note trap"><b>Integration</b>Missing \(+c\); \(x\)-limits after a \(u\)-substitution; \(\int\frac{1}{2x+1} = \ln(2x+1)\) without the \(\frac12\).</div>""", sec="Mistakes"))

    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · one per topic, exam style</h2>
<div class="pq"><div class="qh"><span>Q1 · Modulus</span><span class="mk">[4]</span></div>
<p class="qt">Solve the inequality \(|x-2| < |2x-3|\).</p>
<div class="ans"><b>Answer</b>Square: \((x-2)^2 < (2x-3)^2 \Rightarrow 3x^2 - 8x + 5 > 0 \Rightarrow (3x-5)(x-1) > 0\). So \(x < 1\) or \(x > \frac53\).</div></div>
<div class="pq"><div class="qh"><span>Q2 · Binomial</span><span class="mk">[4]</span></div>
<p class="qt">Expand \((2-x)^{-2}\) in ascending powers of \(x\) up to \(x^2\), and state the set of values of \(x\) for which it is valid.</p>
<div class="ans"><b>Answer</b>\(\frac14\left(1-\frac x2\right)^{-2} = \frac14 + \frac14x + \frac{3}{16}x^2\); valid for \(|x| < 2\).</div></div>
<div class="pq"><div class="qh"><span>Q3 · Log equation</span><span class="mk">[4]</span></div>
<p class="qt">Solve \(\ln(2x-3) = 2\ln x - \ln(x-1)\), giving your answer to 2 d.p.</p>
<div class="ans"><b>Answer</b>\((2x-3)(x-1) = x^2 \Rightarrow x^2 - 5x + 3 = 0 \Rightarrow x = \frac{5\pm\sqrt{13}}{2}\). \(x = 0.70\) makes \(2x-3<0\), reject. \(x = 4.30\).</div></div>
<div class="pq"><div class="qh"><span>Q4 · Linearising</span><span class="mk">[4]</span></div>
<p class="qt">\(y = Ax^n\). A graph of \(\ln y\) against \(\ln x\) is a straight line through \((0.5, 2.1)\) and \((3.0, 7.1)\). Find \(n\) and \(A\).</p>
<div class="ans"><b>Answer</b>\(\ln y = n\ln x + \ln A\). Gradient \(n = \frac{5}{2.5} = 2\). \(\ln A = 2.1 - 2(0.5) = 1.1\), so \(A = e^{1.1} = 3.00\).</div></div>
<div class="pq"><div class="qh"><span>Q5 · Trig equation</span><span class="mk">[5]</span></div>
<p class="qt">Solve \(\tan 2\theta + \tan\theta = 0\) for \(0° \le \theta \le 360°\).</p>
<div class="ans"><b>Answer</b>\(\frac{2t}{1-t^2} + t = 0 \Rightarrow t(3 - t^2) = 0\). \(t=0\): \(0°, 180°, 360°\). \(t = \pm\sqrt3\): \(60°, 120°, 240°, 300°\).</div></div>
<div class="pq"><div class="qh"><span>Q6 · Stationary point</span><span class="mk">[5]</span></div>
<p class="qt">The curve \(y = (x-2)e^x\) has one stationary point. Find its exact coordinates and determine its nature.</p>
<div class="ans"><b>Answer</b>\(\frac{dy}{dx} = e^x + (x-2)e^x = (x-1)e^x = 0 \Rightarrow x = 1,\ y = -e\). \(\frac{d^2y}{dx^2} = xe^x = e > 0\): minimum at \((1, -e)\).</div></div>
<div class="pq"><div class="qh"><span>Q7 · Partial fractions integral</span><span class="mk">[5]</span></div>
<p class="qt">Show that \(\displaystyle\int_0^1 \frac{5x+7}{(x+1)(x+2)}\,dx = \ln\frac{27}{2}\).</p>
<div class="ans"><b>Answer</b>\(\frac{2}{x+1} + \frac{3}{x+2}\). \([2\ln(x+1) + 3\ln(x+2)]_0^1 = 2\ln2 + 3\ln3 - 3\ln2 = 3\ln3 - \ln2 = \ln\frac{27}{2}\).</div></div>""", sec="Practice"))

    C.append(card("sheet", "Summary", "Formula card", "Summary", r"""
<h2>Chapters 1–5 on one card</h2>
<div class="tw"><table>
<tr><th>Topic</th><th>Key result</th></tr>
<tr><td class="k">Modulus</td><td>\(|a|=|b| \iff a^2=b^2\); \(|x-a|<b \iff a-b<x<a+b\)</td></tr>
<tr><td class="k">Remainder</td><td>\(f(x)\div(ax-b)\): remainder \(f(b/a)\)</td></tr>
<tr><td class="k">Binomial</td><td>\((1+x)^n\), valid \(|x|<1\); factor \(a^n\) first</td></tr>
<tr><td class="k">Linearise</td><td>\(y=Ax^n\): \(\ln y\) vs \(\ln x\); \(y=Ab^x\): \(\ln y\) vs \(x\)</td></tr>
<tr><td class="k">Identities</td><td>\(1+\tan^2=\sec^2\), \(1+\cot^2=\operatorname{cosec}^2\)</td></tr>
<tr><td class="k">R form</td><td>\(R=\sqrt{a^2+b^2}\), \(\tan\alpha = b/a\)</td></tr>
<tr><td class="k">Implicit</td><td>\(\frac{d}{dx}y^n = ny^{n-1}y'\)</td></tr>
<tr><td class="k">Parametric</td><td>\(\frac{dy}{dx} = \frac{dy/dt}{dx/dt}\)</td></tr>
<tr><td class="k">By parts</td><td>\(\int uv' = uv - \int vu'\) (LATE)</td></tr>
<tr><td class="k">\(f'/f\)</td><td>\(\int \frac{f'}{f} = \ln|f| + c\)</td></tr>
</table></div>
<div class="note tip"><b>Timing</b>75 marks in 1 h 50 min ≈ 1.5 min per mark.</div>""", sec="Summary"))
    return C


FLASH = [
    ["Algebra", "When can you square both sides of a modulus inequality?", "When both sides are moduli (or both known non-negative)."],
    ["Algebra", "Remainder when f(x) is divided by (2x + 1)?", "f(−½)."],
    ["Algebra", "Partial-fraction form for (x+1)²(x−3)?", "A/(x+1) + B/(x+1)² + C/(x−3)."],
    ["Algebra", "Partial-fraction form for (x−2)(x²+3)?", "A/(x−2) + (Bx+C)/(x²+3)."],
    ["Algebra", "What do you do with an improper fraction first?", "Divide, to get a constant/polynomial + a proper fraction."],
    ["Algebra", "Validity of (a + bx)ⁿ for rational n?", "|bx/a| < 1, i.e. |x| < |a/b|."],
    ["Logs", "How do you solve 2ˣ − 2⁻ˣ = k?", "Let y = 2ˣ, multiply by y → quadratic, reject y ≤ 0, then x = ln y / ln 2."],
    ["Logs", "Linearise y = Axⁿ.", "ln y = n ln x + ln A: plot ln y against ln x; gradient n, intercept ln A."],
    ["Logs", "Linearise y = A bˣ.", "ln y = x ln b + ln A: plot ln y against x; gradient ln b, intercept ln A."],
    ["Trig", "1 + tan²θ = ?", "sec²θ."],
    ["Trig", "1 + cot²θ = ?", "cosec²θ."],
    ["Trig", "Three forms of cos 2A?", "cos²A − sin²A, 2cos²A − 1, 1 − 2sin²A."],
    ["Trig", "tan(A + B)?", "(tan A + tan B)/(1 − tan A tan B)."],
    ["Trig", "a sin θ + b cos θ = R sin(θ + α): R and α?", "R = √(a² + b²), tan α = b/a."],
    ["Diff", "d/dx (tan⁻¹x)?", "1/(1 + x²)."],
    ["Diff", "d/dx (xy) in implicit differentiation?", "x dy/dx + y."],
    ["Diff", "Parametric dy/dx?", "(dy/dt) ÷ (dx/dt)."],
    ["Diff", "Stationary points of an implicit curve?", "Numerator of dy/dx = 0 → relation between x and y → substitute into the curve."],
    ["Int", "∫ 1/(a² + x²) dx?", "(1/a) tan⁻¹(x/a) + c."],
    ["Int", "∫ f'(x)/f(x) dx?", "ln|f(x)| + c."],
    ["Int", "Choosing u in by parts?", "LATE: Log, Algebraic, Trig, Exponential. ln x is always u."],
    ["Int", "∫ cos²x dx?", "½x + ¼ sin 2x + c."],
    ["Int", "#1 substitution error?", "Keeping the x-limits after changing to u."],
]

QUIZ = [
    {"s": "Algebra", "q": "Remainder when 2x³ − 3x + 5 is divided by (x + 1)?",
     "o": ["4", "6", "0", "10"], "c": 1, "e": "f(−1) = −2 + 3 + 5 = 6."},
    {"s": "Algebra", "q": "Expansion of (1 + 2x)^(−1) is valid for…",
     "o": ["|x| < 1", "|x| < ½", "|x| < 2", "all x"], "c": 1, "e": "Need |2x| < 1, so |x| < ½."},
    {"s": "Logs", "q": "Data fit y = A·bˣ. What do you plot to get a straight line?",
     "o": ["ln y vs ln x", "ln y vs x", "y vs ln x", "y vs x"], "c": 1, "e": "ln y = x ln b + ln A: ln y against x."},
    {"s": "Trig", "q": "3 sin θ + 4 cos θ = R sin(θ + α). R = ?",
     "o": ["7", "5", "1", "√7"], "c": 1, "e": "R = √(9 + 16) = 5."},
    {"s": "Trig", "q": "Best form of cos 2θ to solve cos 2θ = 3 sin θ − 1?",
     "o": ["cos²θ − sin²θ", "2cos²θ − 1", "1 − 2sin²θ", "Any"], "c": 2, "e": "Everything else is in sin θ, so use 1 − 2sin²θ → quadratic in sin θ."},
    {"s": "Diff", "q": "d/dx of ln(x² + 1)?",
     "o": ["1/(x² + 1)", "2x/(x² + 1)", "2x ln(x² + 1)", "1/(2x)"], "c": 1, "e": "f'/f = 2x/(x² + 1)."},
    {"s": "Diff", "q": "x = t², y = 2t. dy/dx = ?",
     "o": ["t", "1/t", "2t", "4t"], "c": 1, "e": "(dy/dt)/(dx/dt) = 2/(2t) = 1/t."},
    {"s": "Int", "q": "∫ x e^x dx = ?",
     "o": ["x e^x + c", "(x − 1)e^x + c", "(x + 1)e^x + c", "½x²e^x + c"], "c": 1, "e": "By parts, u = x: x e^x − ∫ e^x dx = (x − 1)e^x + c."},
    {"s": "Int", "q": "∫ 1/(2x + 1) dx = ?",
     "o": ["ln|2x + 1| + c", "½ ln|2x + 1| + c", "2 ln|2x + 1| + c", "−1/(2x + 1)² + c"], "c": 1, "e": "Divide by the coefficient of x: ½ ln|2x + 1| + c."},
]


def write():
    meta = {"title": "Pure 3 · Chapters 1–5 Deck", "short": "P3 Ch1–5", "bar": "Pure 3 · Algebra to Integration",
            "code": "9709 · Paper 3 · P3", "key": "deck-9709-p3-ch1-5"}
    cards = build()
    out = engine.render(meta, cards, FLASH, QUIZ, math=True)
    out = out.replace("<b>Paper 1 quiz</b>", "<b>Pure 3 quiz</b>")
    (HERE / "deck-maths-p3-core.html").write_text(unique_markers(out), encoding="utf8")
    print("p3 core", len(out), "bytes,", len(cards), "cards,", len(FLASH), "flashcards,", len(QUIZ), "quiz")
    return cards


if __name__ == "__main__":
    write()
