"""9709 Paper 1 · Pure Mathematics 1: whole-paper deck.
Built from Tuah's CollaNote Pure 1 notes (Chapters 1-9, SEM EXAM NOTES, GRAPHS), his Pure 1 weak-topic bank
(tracker: discriminant, linked AP/GP, ranges, finishing coordinate algebra, missing trig solutions) and the
CAIE 9709 2026-2027 syllabus sections 1.1-1.8. Every number checked in code (sympy)."""
import pathlib
import engine
from fixids import unique_markers
from engine import card
from m1_mechanics import tg
from diagrams import Fig, fig

HERE = pathlib.Path(__file__).parent


def weak(msg):
    return f'<div class="note trap"><b>Your weak spot</b>{msg}</div>'


def area_fig():
    """y = 4x - x^2 and y = x, shaded between x = 0 and x = 3. Data scaled by 2.5 into the 0..10 plot."""
    s = 2.5
    f = Fig(xl="x", yl="y", aria="Curve y = 4x minus x squared and line y = x, region between them shaded", xsym="x", ysym="y")
    pts = [(i * 3 / 30, 4 * (i * 3 / 30) - (i * 3 / 30) ** 2) for i in range(31)]
    f.poly([(px_ * s, py_ * s) for px_, py_ in pts] + [(3 * s, 3 * s), (0, 0)], "fb")
    f.curve(lambda X: s * (4 * (X / s) - (X / s) ** 2), 0, 10, cls="d")
    f.text((7.0, 9.2), "y = 4x − x²", "t-d", anchor="start")
    f.curve(lambda X: X, 0, 10, cls="s", label="y = x", off=(-4, 14), anchor="end")
    f.pt((3 * s, 3 * s), "(3, 3)", off=(8, -4))
    f.guide((3 * s, 3 * s), "3")
    return fig(f, caption="Area between = ∫(top − bottom) dx from 0 to 3 = ∫(3x − x²) dx = 4.5")


def build():
    C = []
    C.append(card("cover", "Start", "Paper 1 · Pure Mathematics 1", "Cover", r"""
<p class="sec" style="margin:0">CAIE 9709 · AS Level · Paper 1 · syllabus 1.1–1.8</p>
<p class="cover-k">P1</p>
<h1>Pure 1: the whole paper</h1>
<p class="lede">Built from your CollaNote Pure 1 notes (Chapters 1–9), your SEM EXAM NOTES and your weak-topic bank, checked against the 2026–2027 syllabus. Mark-scheme tags on every worked line.</p>
<div class="stat"><div><b>8</b>topics</div><div><b>13</b>worked examples</div><div><b>17</b>practice Qs</div></div>
<p><a href="index.html">Open Revision Hub</a></p>
<div class="swipehint">Swipe or use the arrows · tap ☰ for contents</div>""", sec="Start"))

    C.append(card("big", "Start", "The big picture", "Overview", r"""
<h2>75 marks · 1 h 50 min · ≈ 1.4 min per mark</h2>
<div class="tw"><table>
<tr><th>Syllabus</th><th>Your notes</th><th>The core tool</th></tr>
<tr><td class="k">1.1 Quadratics</td><td>Ch 1</td><td>Complete the square; \(b^2-4ac\)</td></tr>
<tr><td class="k">1.2 Functions</td><td>Ch 2</td><td>Range, \(f^{-1}\), \(gf\), transformations</td></tr>
<tr><td class="k">1.3 Coordinate geometry</td><td>Ch 3</td><td>\(m_1m_2=-1\); circle centre and radius</td></tr>
<tr><td class="k">1.4 Circular measure</td><td>Ch 4</td><td>\(s=r\theta\), \(A=\frac12r^2\theta\)</td></tr>
<tr><td class="k">1.5 Trigonometry</td><td>Ch 5</td><td>Identities; every solution in the interval</td></tr>
<tr><td class="k">1.6 Series</td><td>Ch 6</td><td>Binomial; AP, GP, \(S_\infty\)</td></tr>
<tr><td class="k">1.7 Differentiation</td><td>Ch 7–8</td><td>Chain rule; stationary points; rates</td></tr>
<tr><td class="k">1.8 Integration</td><td>Ch 9</td><td>\(+c\); area; volume \(\pi\int y^2\,dx\)</td></tr>
</table></div>
<div class="note link"><b>Your tracker</b>Three P1 papers: 91%, 81%, 82%. Methods are secure; marks go on <b>finishing</b>: discriminant inequalities (lost in all 3), linked AP/GP, ranges, coordinate algebra, missing trig solutions. Those cards are flagged red.</div>""", sec="Start"))

    C.append(card("words", "Start", "Command words", "Concept", r"""
<h2>What each command word demands</h2>
<div class="tw"><table>
<tr><th>Word</th><th>So you must…</th></tr>
<tr><td class="k">Show that</td><td>Write every line and <b>end on the given result</b>. Never work backwards from it.</td></tr>
<tr><td class="k">Hence</td><td>Use the previous part. "Hence or otherwise" lets you choose.</td></tr>
<tr><td class="k">Exact value</td><td>Surds, fractions, \(\pi\). No decimals.</td></tr>
<tr><td class="k">Find the set of values</td><td>Finish with an inequality statement, e.g. \(k<-7\) or \(k>1\).</td></tr>
<tr><td class="k">Determine the nature</td><td>Second derivative (or sign test) <b>and</b> say max / min.</td></tr>
<tr><td class="k">State</td><td>No working needed (B1).</td></tr>
</table></div>
<div class="note tip"><b>Accuracy</b>3 s.f. unless exact; angles 1 d.p. in degrees. Keep 5 s.f. in working.</div>""", sec="Start"))

    # ------------------------------------------------------------ 1.1 Quadratics
    Q = "1.1 Quadratics"
    C.append(card("q-sq", Q, "Completing the square", "Concept", r"""
<h2>Write it as \(a(x+p)^2+q\)</h2>
<p>From your Ch 1 note: take out \(a\), halve the \(x\)-coefficient, square, subtract.</p>
<div class="formula">\(ax^2+bx+c\)<br>\(= a\left(x+\dfrac{b}{2a}\right)^2 - \dfrac{b^2-4ac}{4a}\)</div>
<p><b>Example:</b> \(2x^2-12x+23 = 2\left[(x-3)^2-9\right]+23\)</p>
<p>\(= 2(x-3)^2+5\)</p>
<ul>
<li>Vertex \((3,\,5)\). \(a>0\) ⇒ minimum point, so \(f(x)\ge 5\).</li>
<li>\(a<0\) ⇒ maximum point.</li>
</ul>
<div class="note tip"><b>Why it earns marks</b>The completed square gives the vertex, the range and the inverse in one line. Expand back to check.</div>""", sec=Q))

    C.append(card("q-disc", Q, "The discriminant", "Concept", r"""
<h2>\(b^2-4ac\) decides how many roots</h2>
<div class="tw"><table>
<tr><th>\(b^2-4ac\)</th><th>Roots</th><th>Line and curve</th></tr>
<tr><td class="k">\(>0\)</td><td>2 distinct real</td><td>meet at 2 points</td></tr>
<tr><td class="k">\(=0\)</td><td>1 repeated</td><td><b>tangent</b></td></tr>
<tr><td class="k">\(<0\)</td><td>no real</td><td>do not meet</td></tr>
<tr><td class="k">\(\ge 0\)</td><td>real roots</td><td>"meets" / "intersects"</td></tr>
</table></div>
<p><b>Line meets curve:</b> set equal, rearrange to <b>= 0</b>, then use the discriminant of that quadratic.</p>
""" + weak(r"Lost marks here in all three papers: sign slips in \(b^2-4ac\) and no final inequality. Bracket \(b\) when it contains \(k\): \((3+k)^2\), not \(3+k^2\). Finish with a sentence: \(-7<k<1\).") , sec=Q))

    C.append(card("q-ineq", Q, "Inequalities and disguised quadratics", "Concept", r"""
<h2>Quadratic inequalities: sketch, then read off</h2>
<ol>
<li>Rearrange to \(\dots>0\) or \(\dots<0\). Find the critical values.</li>
<li>Sketch the parabola. \(>0\): the parts <b>above</b> the axis (outside the roots). \(<0\): between.</li>
</ol>
<p>\((2x+1)(x-3)>0 \Rightarrow x<-\tfrac12\) or \(x>3\) &nbsp;·&nbsp; \((2x+1)(x-3)<0 \Rightarrow -\tfrac12<x<3\)</p>
<h3>Quadratic in disguise</h3>
<p>\(x^4-5x^2+4=0\): let \(u=x^2\). \(2x-7\sqrt{x}+3=0\): let \(u=\sqrt{x}\), then reject any \(u<0\).</p>
<h3>Simultaneous (linear + quadratic)</h3>
<p>Make \(y\) or \(x\) the subject of the <b>linear</b> one, substitute, solve, then find the <b>pair</b> of coordinates.</p>
<div class="note trap"><b>Trap</b>Never divide an inequality by \(x\) or by something that could be negative. "or" for outside, a single double inequality for inside.</div>""", sec=Q))

    C.append(card("we-q1", Q, "Line does not meet curve", "Worked example", r"""
<h2>Set of values of \(k\)</h2>
<p><b>Q:</b> Find the set of values of \(k\) for which the line \(y=kx+1\) does not meet the curve \(y=x^2-3x+5\). [4]</p>
<ol class="steps">
<li>""" + tg("M1") + r""" Equate and rearrange to zero: \(x^2-3x+5=kx+1 \Rightarrow x^2-(3+k)x+4=0\)</li>
<li>""" + tg("M1") + r""" Does not meet ⇒ \(b^2-4ac<0\): \((3+k)^2-4(1)(4)<0\)</li>
<li>""" + tg("A1") + r""" Critical values: \((3+k)^2=16 \Rightarrow 3+k=\pm4 \Rightarrow k=1,\ -7\)</li>
<li>""" + tg("A1") + r""" Between the roots (it's \(<0\)): \(\boxed{-7<k<1}\)</li>
</ol>
<div class="note link"><b>Check</b>\(k=0\) (inside): \(x^2-3x+4\) has \(9-16<0\), no roots ✓. \(k=2\) (outside): \(x^2-5x+4=(x-1)(x-4)\), meets ✓.</div>""", sec=Q))

    # ------------------------------------------------------------ 1.2 Functions
    F = "1.2 Functions"
    C.append(card("f-dr", F, "Domain, range, one-one", "Concept", r"""
<h2>Domain in, range out</h2>
<div class="def"><div class="lab">One-one</div><p>Each output comes from exactly one input. Horizontal-line test. Only one-one functions have inverses.</p></div>
<p><b>Range of a quadratic on a restricted domain:</b> complete the square, then check the vertex <b>and</b> the end of the domain.</p>
<p>\(f(x)=2(x-3)^2+5\) for \(x\ge4\): the vertex \(x=3\) is outside the domain, so the least value is at \(x=4\): \(f(4)=7\). Range \(f(x)\ge7\).</p>
<div class="note tip"><b>Least \(k\) for one-one</b>For \(x\ge k\), \(f\) is one-one when \(k\ge\) the vertex \(x\)-value. Here least \(k=3\).</div>
""" + weak(r"Range from the extreme value: use the end of the domain if the vertex isn't in it, and write \(f(x)\ge 7\), not \(x\ge 7\)."), sec=F))

    C.append(card("f-inv", F, "Composite and inverse", "Concept", r"""
<h2>\(gf(x)\) means \(f\) first</h2>
<p>\(gf(x)=g\big(f(x)\big)\). It exists only if the <b>range of \(f\)</b> lies inside the <b>domain of \(g\)</b>.</p>
<h3>Finding \(f^{-1}\)</h3>
<ol><li>Write \(y=f(x)\).</li><li>Make \(x\) the subject.</li><li>Swap: \(f^{-1}(x)=\dots\)</li></ol>
<div class="tw"><table>
<tr><th></th><th>\(f\)</th><th>\(f^{-1}\)</th></tr>
<tr><td class="k">Domain</td><td>\(x\ge4\)</td><td>\(x\ge7\) (= range of \(f\))</td></tr>
<tr><td class="k">Range</td><td>\(f(x)\ge7\)</td><td>\(f^{-1}(x)\ge4\) (= domain of \(f\))</td></tr>
</table></div>
<p>Graphically \(y=f^{-1}(x)\) is the reflection of \(y=f(x)\) in \(y=x\).</p>
<div class="note trap"><b>± sign</b>When you square-root, choose the sign that matches the domain: \(x\ge4\) ⇒ take \(+\).</div>""", sec=F))

    C.append(card("f-tr", F, "Transformations", "Concept", r"""
<h2>Inside the bracket acts on \(x\), backwards</h2>
<div class="tw"><table>
<tr><th>New graph</th><th>Transformation (use these words)</th></tr>
<tr><td class="k">\(y=f(x)+a\)</td><td>Translation \(\begin{pmatrix}0\\a\end{pmatrix}\)</td></tr>
<tr><td class="k">\(y=f(x+a)\)</td><td>Translation \(\begin{pmatrix}-a\\0\end{pmatrix}\)</td></tr>
<tr><td class="k">\(y=af(x)\)</td><td>Stretch, factor \(a\), parallel to the \(y\)-axis</td></tr>
<tr><td class="k">\(y=f(ax)\)</td><td>Stretch, factor \(\frac1a\), parallel to the \(x\)-axis</td></tr>
<tr><td class="k">\(y=-f(x)\)</td><td>Reflection in the \(x\)-axis</td></tr>
<tr><td class="k">\(y=f(-x)\)</td><td>Reflection in the \(y\)-axis</td></tr>
</table></div>
<div class="note trap"><b>Order</b>For \(y=af(x)+b\): stretch first, then translate. Doing it the other way stretches the translation too. Your GRAPHS note: \(y=-\sqrt{x}\) is \(y=\sqrt{x}\) reflected in the \(x\)-axis.</div>""", sec=F))

    C.append(card("we-f1", F, "Range and inverse", "Worked example", r"""
<h2>Restricted quadratic</h2>
<p><b>Q:</b> \(f(x)=2x^2-12x+23\) for \(x\ge4\). (a) Express \(f(x)\) as \(a(x+b)^2+c\). (b) State the range of \(f\). (c) Find \(f^{-1}(x)\) and state its domain. [7]</p>
<ol class="steps">
<li>""" + tg("B1", "B1") + r""" (a) \(2(x^2-6x)+23 = 2(x-3)^2-18+23 = 2(x-3)^2+5\)</li>
<li>""" + tg("B1") + r""" (b) Vertex at \(x=3\) is outside \(x\ge4\), so the least value is \(f(4)=2(1)^2+5=7\): range \(f(x)\ge7\)</li>
<li>""" + tg("M1") + r""" (c) \(y=2(x-3)^2+5 \Rightarrow (x-3)^2=\dfrac{y-5}{2}\)</li>
<li>""" + tg("M1") + r""" \(x=3+\sqrt{\dfrac{y-5}{2}}\) (positive root since \(x\ge4\))</li>
<li>""" + tg("A1") + r""" \(f^{-1}(x)=3+\sqrt{\dfrac{x-5}{2}}\)</li>
<li>""" + tg("B1") + r""" Domain of \(f^{-1}\): \(x\ge7\)</li>
</ol>
<div class="note link"><b>Check</b>\(f(5)=13\) and \(f^{-1}(13)=3+\sqrt4=5\) ✓</div>""", sec=F))

    C.append(card("we-f2", F, "Sequence of transformations", "Worked example", r"""
<h2>Describe \(y=3-2f(x+1)\)</h2>
<p><b>Q:</b> Describe fully a sequence of transformations that maps \(y=f(x)\) onto \(y=3-2f(x+1)\). [4]</p>
<ol class="steps">
<li>Rewrite: \(y=-2f(x+1)+3\). Work from the inside out.</li>
<li>""" + tg("B1") + r""" Translation \(\begin{pmatrix}-1\\0\end{pmatrix}\): gives \(f(x+1)\)</li>
<li>""" + tg("B1") + r""" Stretch, factor 2, parallel to the \(y\)-axis: gives \(2f(x+1)\)</li>
<li>""" + tg("B1") + r""" Reflection in the \(x\)-axis: gives \(-2f(x+1)\)</li>
<li>""" + tg("B1") + r""" Translation \(\begin{pmatrix}0\\3\end{pmatrix}\): gives \(-2f(x+1)+3\)</li>
</ol>
<div class="note tip"><b>Full description</b>Each transformation needs its type <b>and</b> its detail (vector, factor + direction, mirror line). "Moves left 1" scores B0.</div>""", sec=F))

    # ------------------------------------------------------------ 1.3 Coordinate geometry
    G = "1.3 Coordinate geometry"
    C.append(card("g-line", G, "Lines", "Concept", r"""
<h2>Gradient, midpoint, distance, perpendicular</h2>
<div class="tw"><table>
<tr><td class="k">Gradient</td><td>\(m=\dfrac{y_2-y_1}{x_2-x_1}\)</td></tr>
<tr><td class="k">Line</td><td>\(y-y_1=m(x-x_1)\)</td></tr>
<tr><td class="k">Midpoint</td><td>\(\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)</td></tr>
<tr><td class="k">Distance</td><td>\(\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)</td></tr>
<tr><td class="k">Parallel</td><td>\(m_1=m_2\)</td></tr>
<tr><td class="k">Perpendicular</td><td>\(m_1m_2=-1\)</td></tr>
</table></div>
<p><b>Perpendicular bisector of AB:</b> through the midpoint, gradient \(-1/m_{AB}\).</p>
""" + weak(r"Finishing the algebra: clear fractions and give the form asked for (e.g. \(ax+by=c\) with integers). Find intersections by solving simultaneously, then state both coordinates."), sec=G))

    C.append(card("g-circ", G, "Circles", "Concept", r"""
<h2>\((x-a)^2+(y-b)^2=r^2\)</h2>
<p>Centre \((a,b)\), radius \(r\). From \(x^2+y^2+2gx+2fy+c=0\): complete the square in \(x\) and \(y\). Centre \((-g,-f)\), \(r=\sqrt{g^2+f^2-c}\).</p>
<h3>The properties examiners use</h3>
<ul>
<li>Tangent ⊥ radius at the point of contact.</li>
<li>Perpendicular bisector of a chord passes through the centre.</li>
<li>Angle in a semicircle is 90°.</li>
</ul>
<h3>Line and circle</h3>
<p>Substitute the line into the circle ⇒ quadratic. Discriminant: \(>0\) cuts, \(=0\) tangent, \(<0\) misses. Or compare the distance from the centre to the line with \(r\).</p>
<div class="note trap"><b>Trap</b>\(r^2\) vs \(r\): \((x-3)^2+(y+2)^2=25\) has radius 5, not 25. And the centre of \((x+3)^2\dots\) is at \(x=-3\).</div>""", sec=G))

    C.append(card("we-g1", G, "Tangent to a circle", "Worked example", r"""
<h2>Centre, radius, tangent</h2>
<p><b>Q:</b> The circle \(x^2+y^2-6x+4y-12=0\) passes through \(P(6,2)\). (a) Find the centre and radius. (b) Find the equation of the tangent at \(P\), in the form \(ax+by=c\). [6]</p>
<ol class="steps">
<li>""" + tg("M1") + r""" (a) \((x-3)^2-9+(y+2)^2-4-12=0 \Rightarrow (x-3)^2+(y+2)^2=25\)</li>
<li>""" + tg("A1") + r""" Centre \((3,-2)\), radius \(5\)</li>
<li>""" + tg("M1") + r""" (b) Gradient of radius \(CP=\dfrac{2-(-2)}{6-3}=\dfrac43\)</li>
<li>""" + tg("M1") + r""" Tangent ⊥ radius: gradient \(-\dfrac34\). \(y-2=-\dfrac34(x-6)\)</li>
<li>""" + tg("A1") + r""" \(4y-8=-3x+18 \Rightarrow \boxed{3x+4y=26}\)</li>
</ol>
<div class="note link"><b>Check</b>\(P\) on the circle: \(9+16=25\) ✓. \(P\) on the tangent: \(18+8=26\) ✓.</div>""", sec=G))

    # ------------------------------------------------------------ 1.4 Circular measure
    R = "1.4 Circular measure"
    C.append(card("r-rad", R, "Radians, arcs and sectors", "Concept", r"""
<h2>\(\pi\) rad \(=180°\)</h2>
<div class="tw"><table>
<tr><td class="k">Arc length</td><td>\(s=r\theta\)</td></tr>
<tr><td class="k">Sector area</td><td>\(A=\tfrac12r^2\theta\)</td></tr>
<tr><td class="k">Triangle area</td><td>\(\tfrac12r^2\sin\theta\)</td></tr>
<tr><td class="k">Segment area</td><td>\(\tfrac12r^2(\theta-\sin\theta)\)</td></tr>
<tr><td class="k">Chord</td><td>\(2r\sin\tfrac{\theta}{2}\) (or cosine rule)</td></tr>
</table></div>
<p>\(\theta\) <b>must</b> be in radians. Calculator in RAD mode for \(\sin\theta\).</p>
<div class="note tip"><b>Shaded regions</b>Write the region as sums and differences of sectors, triangles and segments before any numbers. Perimeter = arcs + straight edges; don't miss an edge.</div>
<div class="note trap"><b>Trap</b>Exact answers in terms of \(\pi\) and \(\sqrt3\) when asked; e.g. \(\tfrac{\pi}{3}\) not 1.05.</div>""", sec=R))

    C.append(card("we-r1", R, "Segment area and perimeter", "Worked example", r"""
<h2>Sector OAB, \(r=8\), \(\theta=1.2\) rad</h2>
<p><b>Q:</b> Find (a) the area of the segment cut off by chord AB, (b) the perimeter of the segment. [5]</p>
<ol class="steps">
<li>""" + tg("M1") + r""" Sector \(=\tfrac12(8^2)(1.2)=38.4\)</li>
<li>""" + tg("M1") + r""" Triangle \(OAB=\tfrac12(8^2)\sin1.2=29.825\) (radians!)</li>
<li>""" + tg("A1") + r""" (a) Segment \(=38.4-29.825=8.57\) (3 s.f.)</li>
<li>""" + tg("B1") + r""" (b) Arc \(=8(1.2)=9.6\). Chord \(=2(8)\sin0.6=9.034\)</li>
<li>""" + tg("A1") + r""" Perimeter \(=9.6+9.034=18.6\) (3 s.f.)</li>
</ol>
<div class="note trap"><b>Where marks go</b>\(\sin 1.2\) in degree mode gives 0.0209: the area comes out as 37.7 and loses A1.</div>""", sec=R))

    # ------------------------------------------------------------ 1.5 Trigonometry
    T = "1.5 Trigonometry"
    C.append(card("t-exact", T, "Exact values and graphs", "Concept", r"""
<h2>Learn the 30–45–60 table</h2>
<div class="tw"><table>
<tr><th></th><th>30° · \(\frac{\pi}{6}\)</th><th>45° · \(\frac{\pi}{4}\)</th><th>60° · \(\frac{\pi}{3}\)</th></tr>
<tr><td class="k">\(\sin\)</td><td>\(\tfrac12\)</td><td>\(\tfrac{\sqrt2}{2}\)</td><td>\(\tfrac{\sqrt3}{2}\)</td></tr>
<tr><td class="k">\(\cos\)</td><td>\(\tfrac{\sqrt3}{2}\)</td><td>\(\tfrac{\sqrt2}{2}\)</td><td>\(\tfrac12\)</td></tr>
<tr><td class="k">\(\tan\)</td><td>\(\tfrac{1}{\sqrt3}\)</td><td>\(1\)</td><td>\(\sqrt3\)</td></tr>
</table></div>
<p><b>Graphs:</b> \(\sin\), \(\cos\) period 360°, amplitude 1; \(\tan\) period 180°, asymptotes at 90°, 270°.</p>
<p>\(y=a\sin(bx)+c\): amplitude \(|a|\), period \(\frac{360°}{b}\), centre line \(y=c\). Range \(c-|a|\le y\le c+|a|\).</p>""", sec=T))

    C.append(card("t-inv", T, "Inverse trig: principal values", "Concept", r"""
<h2>From your SEM EXAM NOTES</h2>
<div class="tw"><table>
<tr><th>Function</th><th>Principal range</th><th>Quadrants</th></tr>
<tr><td class="k">\(\sin^{-1}x\)</td><td>\(-90°\le y\le 90°\) · \(-\frac{\pi}{2}\le y\le\frac{\pi}{2}\)</td><td>Q4, Q1</td></tr>
<tr><td class="k">\(\cos^{-1}x\)</td><td>\(0°\le y\le 180°\) · \(0\le y\le\pi\)</td><td>Q1, Q2</td></tr>
<tr><td class="k">\(\tan^{-1}x\)</td><td>\(-90°<y<90°\) · \(-\frac{\pi}{2}<y<\frac{\pi}{2}\)</td><td>Q4, Q1</td></tr>
</table></div>
<p>Your note's key point: since \(0\le\cos^{-1}x\le\pi\) is in Q1/Q2, \(\sin(\cos^{-1}x)\) is always <b>positive</b>: \(\sin(\cos^{-1}x)=\sqrt{1-x^2}\).</p>
<div class="note tip"><b>Example</b>\(\cos^{-1}(-\tfrac12)=\tfrac{2\pi}{3}\), not \(-\tfrac{\pi}{3}\). \(\tan^{-1}(-1)=-\tfrac{\pi}{4}\).</div>""", sec=T))

    C.append(card("t-id", T, "Identities and equations", "Concept", r"""
<h2>Two identities do everything in P1</h2>
<div class="formula">\(\tan\theta\equiv\dfrac{\sin\theta}{\cos\theta}\qquad \sin^2\theta+\cos^2\theta\equiv1\)</div>
<h3>Solving in an interval</h3>
<ol>
<li>Use the identities to get <b>one</b> trig function; factorise.</li>
<li>Principal value from the calculator.</li>
<li>All other solutions: \(\sin\): \(180°-\alpha\); \(\cos\): \(360°-\alpha\); \(\tan\): \(\alpha+180°\).</li>
<li>For \(\sin2x\) etc: <b>double the interval first</b>, solve for \(2x\), then halve.</li>
</ol>
""" + weak(r"Missing solutions in the range. List every candidate, then tick the ones inside the interval. \(\tan^2 x = 3\) needs \(+\sqrt3\) <b>and</b> \(-\sqrt3\). Reject \(\sin x=-2\) with a reason (\(|\sin x|\le1\)).") + r"""
<div class="note trap"><b>Never divide by \(\sin\theta\) or \(\cos\theta\)</b>Factorise instead, or you lose the \(\sin\theta=0\) solutions.</div>""", sec=T))

    C.append(card("we-t1", T, "Show that, then solve", "Worked example", r"""
<h2>\(3\tan\theta=2\cos\theta\)</h2>
<p><b>Q:</b> (a) Show that the equation \(3\tan\theta=2\cos\theta\) can be written \(2\sin^2\theta+3\sin\theta-2=0\). (b) Hence solve it for \(0°\le\theta\le360°\). [5]</p>
<ol class="steps">
<li>""" + tg("M1") + r""" (a) \(\dfrac{3\sin\theta}{\cos\theta}=2\cos\theta \Rightarrow 3\sin\theta=2\cos^2\theta\)</li>
<li>""" + tg("M1") + r""" \(3\sin\theta=2(1-\sin^2\theta)\)</li>
<li>""" + tg("A1") + r""" \(2\sin^2\theta+3\sin\theta-2=0\) (AG: given answer reached, every line shown)</li>
<li>""" + tg("M1") + r""" (b) \((2\sin\theta-1)(\sin\theta+2)=0 \Rightarrow \sin\theta=\tfrac12\) or \(\sin\theta=-2\) (no solution, \(|\sin\theta|\le1\))</li>
<li>""" + tg("A1") + r""" \(\theta=30°,\ 150°\)</li>
</ol>
<div class="note link"><b>Check</b>\(\theta=150°\): \(3\tan150°=-1.732\), \(2\cos150°=-1.732\) ✓</div>""", sec=T))

    C.append(card("we-t2", T, "Double angle interval", "Worked example", r"""
<h2>\(\tan^2 2x=3\), \(0°\le x\le180°\)</h2>
<p><b>Q:</b> Solve \(\tan^2 2x=3\) for \(0°\le x\le180°\). [4]</p>
<ol class="steps">
<li>""" + tg("M1") + r""" \(\tan2x=\pm\sqrt3\). Interval for \(2x\): \(0°\le2x\le360°\)</li>
<li>""" + tg("A1") + r""" \(\tan2x=\sqrt3\): \(2x=60°,\ 240°\)</li>
<li>""" + tg("A1") + r""" \(\tan2x=-\sqrt3\): \(2x=120°,\ 300°\)</li>
<li>""" + tg("A1") + r""" \(x=30°,\ 60°,\ 120°,\ 150°\)</li>
</ol>
<div class="note trap"><b>Where marks go</b>Forgetting \(-\sqrt3\), or solving for \(x\) in 0–180° before doubling: either loses two of the four answers.</div>""", sec=T))

    # ------------------------------------------------------------ 1.6 Series
    S = "1.6 Series"
    C.append(card("s-bin", S, "Binomial expansion", "Concept", r"""
<h2>\((a+b)^n\), \(n\) a positive integer</h2>
<div class="formula">\((a+b)^n=\sum_{r=0}^{n}\binom{n}{r}a^{n-r}b^{r}\)</div>
<p><b>General term:</b> \(\binom{n}{r}a^{n-r}b^r\). For a term in \(x^k\) or independent of \(x\), write the power of \(x\) in terms of \(r\) and solve.</p>
<p><b>Example:</b> \(\left(x^2-\frac2x\right)^6\): term \(\binom6r(x^2)^{6-r}\left(-\frac2x\right)^r=\binom6r(-2)^rx^{12-3r}\). Independent: \(r=4\): \(15\times16=240\).</p>
<h3>Product of two brackets</h3>
<p>Coefficient of \(x^2\) in \((1+2x)(1-\tfrac{x}{2})^6\): expand the second to \(1-3x+\tfrac{15}{4}x^2\), then pair up: \(1\cdot\tfrac{15}{4}+2\cdot(-3)=-\tfrac94\).</p>
<div class="note trap"><b>Trap</b>Bracket the negatives: \((-\tfrac{x}{2})^2=+\tfrac{x^2}{4}\). Coefficient means the number only.</div>""", sec=S))

    C.append(card("s-apgp", S, "AP and GP", "Concept", r"""
<h2>Add a constant vs multiply by a constant</h2>
<div class="tw"><table>
<tr><th></th><th>AP</th><th>GP</th></tr>
<tr><td class="k">\(n\)th term</td><td>\(a+(n-1)d\)</td><td>\(ar^{n-1}\)</td></tr>
<tr><td class="k">Sum</td><td>\(\frac n2[2a+(n-1)d]=\frac n2(a+l)\)</td><td>\(\dfrac{a(1-r^n)}{1-r}\)</td></tr>
<tr><td class="k">Three terms \(x,y,z\)</td><td>\(2y=x+z\)</td><td>\(y^2=xz\)</td></tr>
<tr><td class="k">Sum to infinity</td><td>none</td><td>\(\dfrac{a}{1-r}\), only if \(|r|<1\)</td></tr>
</table></div>
""" + weak(r"Linked AP/GP questions cost 4 marks on the Nov 2024 sem paper. Write both sets of terms in terms of \(a\), \(d\), \(r\), form the GP condition, then <b>factorise</b>: don't cancel \(d\) unless you're told \(d\ne0\).") + r"""
<div class="note tip"><b>Smallest \(n\)</b>Inequalities with \(r^n\): take logs, solve, then round <b>up</b> to the next integer and check both neighbours.</div>""", sec=S))

    C.append(card("we-s1", S, "Linked AP and GP", "Worked example", r"""
<h2>1st, 3rd and 11th terms of an AP form a GP</h2>
<p><b>Q:</b> An AP has first term 4 and common difference \(d\), \(d\ne0\). Its 1st, 3rd and 11th terms are the first three terms of a GP. Find \(d\), the common ratio, and the sum of the first 20 terms of the AP. [6]</p>
<ol class="steps">
<li>""" + tg("B1") + r""" Terms: \(4,\ 4+2d,\ 4+10d\)</li>
<li>""" + tg("M1") + r""" GP condition: \((4+2d)^2=4(4+10d)\)</li>
<li>""" + tg("A1") + r""" \(16+16d+4d^2=16+40d \Rightarrow 4d(d-6)=0 \Rightarrow d=6\) (\(d\ne0\))</li>
<li>""" + tg("A1") + r""" GP: \(4,\ 16,\ 64\): \(r=4\)</li>
<li>""" + tg("M1") + r""" \(S_{20}=\tfrac{20}{2}\left[2(4)+19(6)\right]\)</li>
<li>""" + tg("A1") + r""" \(=10(122)=1220\)</li>
</ol>
<div class="note link"><b>Check</b>11th term \(=4+60=64=16\times4\) ✓</div>""", sec=S))

    C.append(card("we-s2", S, "Term independent of x", "Worked example", r"""
<h2>\(\left(x^2-\dfrac2x\right)^6\)</h2>
<p><b>Q:</b> Find the term independent of \(x\) in the expansion of \(\left(x^2-\dfrac{2}{x}\right)^6\). [3]</p>
<ol class="steps">
<li>""" + tg("M1") + r""" General term: \(\binom6r(x^2)^{6-r}\left(-\dfrac2x\right)^r=\binom6r(-2)^r x^{12-3r}\)</li>
<li>""" + tg("M1") + r""" Independent ⇒ \(12-3r=0 \Rightarrow r=4\)</li>
<li>""" + tg("A1") + r""" \(\binom64(-2)^4=15\times16=240\)</li>
</ol>
<div class="note trap"><b>Trap</b>\((-2)^4\) is positive; \(r=4\) means the 5th term.</div>""", sec=S))

    # ------------------------------------------------------------ 1.7 Differentiation
    D = "1.7 Differentiation"
    C.append(card("d-rules", D, "Rules and the chain rule", "Concept", r"""
<h2>\(\dfrac{d}{dx}x^n=nx^{n-1}\) for any rational \(n\)</h2>
<p>Rewrite first: \(\dfrac{8}{x^2}=8x^{-2}\), \(\sqrt{x}=x^{1/2}\), \(\dfrac{1}{\sqrt{x}}=x^{-1/2}\).</p>
<div class="formula">Chain rule: \(\dfrac{d}{dx}(ax+b)^n=an(ax+b)^{n-1}\)</div>
<p>\(\dfrac{2}{3x-1}=2(3x-1)^{-1}\)</p>
<p>Derivative \(=2(-1)(3x-1)^{-2}\times3\)</p><p>\(=-6(3x-1)^{-2}\)</p>
<div class="tw"><table>
<tr><td class="k">Gradient at a point</td><td>\(\frac{dy}{dx}\) at that \(x\)</td></tr>
<tr><td class="k">Tangent</td><td>\(y-y_1=m(x-x_1)\)</td></tr>
<tr><td class="k">Normal</td><td>gradient \(-\frac1m\)</td></tr>
<tr><td class="k">Increasing</td><td>\(\frac{dy}{dx}>0\) (decreasing \(<0\))</td></tr>
</table></div>
<div class="note link"><b>Meaning</b>The derivative is the limit of chord gradients as the chord shrinks to a point.</div>""", sec=D))

    C.append(card("d-stat", D, "Stationary points", "Concept", r"""
<h2>\(\dfrac{dy}{dx}=0\), then classify</h2>
<div class="tw"><table>
<tr><th>\(\frac{d^2y}{dx^2}\)</th><th>Nature</th></tr>
<tr><td class="k">\(<0\)</td><td>maximum</td></tr>
<tr><td class="k">\(>0\)</td><td>minimum</td></tr>
<tr><td class="k">\(=0\)</td><td>test the sign of \(\frac{dy}{dx}\) either side</td></tr>
</table></div>
<p>From your Ch 1 note: the gradient goes \(+\ 0\ -\) through a maximum, \(-\ 0\ +\) through a minimum.</p>
<div class="note trap"><b>Trap</b>Give the \(y\)-coordinate too, and actually <b>state</b> "maximum" or "minimum" for the A1.</div>""", sec=D))

    C.append(card("d-rate", D, "Connected rates of change", "Concept", r"""
<h2>Chain the rates together</h2>
<div class="formula">\(\dfrac{dy}{dt}=\dfrac{dy}{dx}\times\dfrac{dx}{dt}\)</div>
<ol>
<li>Write down the rate you're given (with units) and the rate you want.</li>
<li>Find the link: a formula connecting the two variables (area, volume, the curve).</li>
<li>Differentiate the link, substitute, multiply.</li>
</ol>
<p><b>Circle:</b> \(A=\pi r^2\), \(\frac{dA}{dt}=2\pi r\frac{dr}{dt}\). If \(\frac{dr}{dt}=0.2\) and \(r=5\): \(\frac{dA}{dt}=2\pi\) cm² s⁻¹.</p>
<div class="note trap"><b>Trap</b>Decreasing ⇒ negative rate. Substitute the value at the instant <b>after</b> differentiating.</div>""", sec=D))

    C.append(card("we-d1", D, "Stationary points and nature", "Worked example", r"""
<h2>\(y=x^3-6x^2+9x+2\)</h2>
<p><b>Q:</b> Find the coordinates of the stationary points and determine their nature. State the set of values of \(x\) for which \(y\) is decreasing. [7]</p>
<ol class="steps">
<li>""" + tg("B1") + r""" \(\dfrac{dy}{dx}=3x^2-12x+9\)</li>
<li>""" + tg("M1") + r""" \(3(x-1)(x-3)=0 \Rightarrow x=1,\ 3\)</li>
<li>""" + tg("A1") + r""" Points \((1,\,6)\) and \((3,\,2)\)</li>
<li>""" + tg("M1") + r""" \(\dfrac{d^2y}{dx^2}=6x-12\): at \(x=1\), \(-6<0\) ⇒ <b>maximum</b></li>
<li>""" + tg("A1") + r""" at \(x=3\), \(6>0\) ⇒ <b>minimum</b></li>
<li>""" + tg("B1") + r""" Decreasing where \(\frac{dy}{dx}<0\): \(1<x<3\)</li>
</ol>""", sec=D))

    C.append(card("we-d2", D, "Point moving on a curve", "Worked example", r"""
<h2>\(y=\dfrac{2}{3x-1}\)</h2>
<p><b>Q:</b> A point moves along the curve so that its \(x\)-coordinate increases at 0.03 units per second. Find the rate of change of \(y\) when \(x=1\). [3]</p>
<ol class="steps">
<li>""" + tg("B1") + r""" \(\dfrac{dy}{dx}=-6(3x-1)^{-2}\)</li>
<li>""" + tg("M1") + r""" At \(x=1\): \(\dfrac{dy}{dx}=\dfrac{-6}{4}=-1.5\). \(\dfrac{dy}{dt}=-1.5\times0.03\)</li>
<li>""" + tg("A1") + r""" \(\dfrac{dy}{dt}=-0.045\) units per second (\(y\) is decreasing)</li>
</ol>
<div class="note trap"><b>Where marks go</b>Missing the 3 from the chain rule gives \(-0.015\): B0, A0.</div>""", sec=D))

    # ------------------------------------------------------------ 1.8 Integration
    I = "1.8 Integration"
    C.append(card("i-rules", I, "Reverse differentiation", "Concept", r"""
<h2>\(\displaystyle\int x^n\,dx=\frac{x^{n+1}}{n+1}+c\), \(n\ne-1\)</h2>
<div class="formula">\(\displaystyle\int(ax+b)^n\,dx=\frac{(ax+b)^{n+1}}{a(n+1)}+c\)</div>
<p>From your Ch 9 "integration with bracket" note: divide by the new power <b>and</b> by \(a\).</p>
<p><b>Finding the curve:</b> given \(\frac{dy}{dx}\) and a point, integrate, then substitute the point to find \(c\).</p>
<p>\(\frac{dy}{dx}=6x^2-2x^{-1/2}\), through \((1,5)\): \(y=2x^3-4x^{1/2}+c\), \(5=2-4+c\Rightarrow c=7\).</p>
<div class="note trap"><b>Trap</b>Forgetting \(+c\) is the most common lost mark in integration. Write it on the first integrated line.</div>""", sec=I))

    C.append(card("i-def", I, "Definite and improper integrals", "Concept", r"""
<h2>\(\displaystyle\int_a^b f(x)\,dx=F(b)-F(a)\)</h2>
<p><b>Improper</b> (Ch 9 note): one limit is \(\infty\), or the function is undefined at a limit. Evaluate with the finite limit and let the other term tend to 0.</p>
<p>\(\displaystyle\int_1^\infty 6x^{-3}\,dx=\left[-3x^{-2}\right]_1^\infty\)</p>
<p>\(=0-(-3)=3\)</p>
<h3>Area</h3>
<ul>
<li>Between curve and \(x\)-axis: \(\int y\,dx\). Below the axis it comes out negative: take the magnitude, and split at the roots.</li>
<li>Between two graphs: \(\int(\text{top}-\text{bottom})\,dx\) between the intersections.</li>
</ul>
<h3>Volume of revolution</h3>
<div class="formula">About the \(x\)-axis: \(V=\pi\displaystyle\int_a^b y^2\,dx\)</div>
<div class="formula">About the \(y\)-axis: \(V=\pi\displaystyle\int_c^d x^2\,dy\)</div>
<div class="note tip"><b>Region not on the axis</b>Outer volume − inner volume (washer), or a cylinder/cone minus the curve's volume.</div>""", sec=I))

    C.append(card("we-i1", I, "Area between curve and line", "Worked example", r"""
<h2>\(y=4x-x^2\) and \(y=x\)</h2>
<p><b>Q:</b> Find the area of the region enclosed by the curve \(y=4x-x^2\) and the line \(y=x\). [5]</p>
""" + area_fig() + r"""
<ol class="steps">
<li>""" + tg("M1") + r""" Intersections: \(4x-x^2=x \Rightarrow x(3-x)=0 \Rightarrow x=0,\ 3\)</li>
<li>""" + tg("M1") + r""" Area \(=\displaystyle\int_0^3\big[(4x-x^2)-x\big]\,dx=\int_0^3(3x-x^2)\,dx\)</li>
<li>""" + tg("A1") + r""" \(=\left[\tfrac32x^2-\tfrac13x^3\right]_0^3\)</li>
<li>""" + tg("M1") + r""" \(=\tfrac{27}{2}-9-0\)</li>
<li>""" + tg("A1") + r""" \(=\tfrac92=4.5\)</li>
</ol>""", sec=I))

    C.append(card("we-i2", I, "Volume of revolution", "Worked example", r"""
<h2>\(y=\dfrac{3}{2x+1}\) rotated about the \(x\)-axis</h2>
<p><b>Q:</b> The region bounded by \(y=\dfrac{3}{2x+1}\), the axes and \(x=1\) is rotated through 360° about the \(x\)-axis. Find the exact volume. [4]</p>
<ol class="steps">
<li>""" + tg("M1") + r""" \(V=\pi\displaystyle\int_0^1 9(2x+1)^{-2}\,dx\)</li>
<li>""" + tg("A1") + r""" \(=\pi\left[\dfrac{9(2x+1)^{-1}}{2(-1)}\right]_0^1=\pi\left[-\dfrac{9}{2(2x+1)}\right]_0^1\)</li>
<li>""" + tg("M1") + r""" \(=\pi\left(-\dfrac96+\dfrac92\right)\)</li>
<li>""" + tg("A1") + r""" \(=3\pi\)</li>
</ol>
<div class="note trap"><b>Trap</b>Square \(y\) first: \(\left(\frac{3}{2x+1}\right)^2=9(2x+1)^{-2}\), not \(3(2x+1)^{-2}\). "Exact" ⇒ leave \(\pi\).</div>""", sec=I))

    # ------------------------------------------------------------ Exam
    C.append(card("traps", "Exam", "Common mistakes", "Traps", r"""
<h2>Where Paper 1 marks disappear</h2>
<div class="tw"><table>
<tr><th>Mistake</th><th>Fix</th></tr>
<tr><td>\(b^2-4ac\) with \(b=-(3+k)\) written as \(-3+k\)</td><td>Bracket every coefficient containing \(k\).</td></tr>
<tr><td>Critical values but no final inequality</td><td>End with "\(k<-7\) or \(k>1\)" in words/symbols.</td></tr>
<tr><td>Range written as \(x\ge7\)</td><td>Range is about \(f(x)\): \(f(x)\ge7\).</td></tr>
<tr><td>Wrong sign in \(f^{-1}\)</td><td>Pick \(\pm\) to match the original domain.</td></tr>
<tr><td>\(r^2\) taken as the radius</td><td>\(=25\) ⇒ \(r=5\).</td></tr>
<tr><td>Degree mode in a radians question</td><td>Check MODE before every sector question.</td></tr>
<tr><td>Missing trig solutions</td><td>Transform the interval first; list all candidates.</td></tr>
<tr><td>Dividing by \(\sin\theta\) / \(d\)</td><td>Factorise; reject a root only with a reason.</td></tr>
<tr><td>\(S_\infty\) with \(|r|\ge1\)</td><td>State \(|r|<1\) first.</td></tr>
<tr><td>Chain rule factor missing</td><td>\((ax+b)^n\): multiply by \(a\) (differentiate) or divide by \(a\) (integrate).</td></tr>
<tr><td>No \(+c\)</td><td>Every indefinite integral.</td></tr>
<tr><td>Area below the axis taken as negative</td><td>Split at the roots and add magnitudes.</td></tr>
</table></div>""", sec="Exam technique"))

    C.append(card("tech", "Exam", "Exam technique", "Strategy", r"""
<h2>How to sit Paper 1</h2>
<ul>
<li><b>Timing:</b> 75 marks in 110 min. 1 mark ≈ 1.4 min; leave 10 minutes to check.</li>
<li><b>Mark tags:</b> M1 needs a correct method with your numbers; A1 needs the correct answer from it; B1 is an independent fact. Write the method line even if you're unsure of the arithmetic.</li>
<li><b>Show that:</b> every step visible, final line identical to the given answer (AG).</li>
<li><b>Hence:</b> use the previous result; otherwise M0.</li>
<li><b>Finish the answer:</b> inequality statements, both coordinates, "maximum/minimum", exact form when asked.</li>
<li><b>Verify:</b> substitute back (roots, points on a curve, an inverse), or check a different way.</li>
</ul>
<div class="note tip"><b>Your plan</b>Your methods score; your finishes don't always. On every question, re-read the command word before writing the last line.</div>""", sec="Exam technique"))

    # ------------------------------------------------------------ Practice
    C.append(card("pr1", "Practice", "Practice: quadratics and functions", "Practice", r"""
<h2>Practice · Quadratics and functions</h2>
<p class="lede">Do these on paper or in "Write your working", then reveal.</p>
<div class="pq"><div class="qh"><span>Q1 · Tangency</span><span class="mk">[5]</span></div>
<p class="qt">Find the values of \(m\) for which the line \(y=mx+2\) is a tangent to the curve \(y=x^2+3x+6\). For each value, find the point of contact.</p>
<div class="ans"><b>Answer</b>\(x^2+(3-m)x+4=0\); \((3-m)^2-16=0\) ⇒ \(m=-1\) or \(m=7\). \(m=7\): \((x-2)^2=0\), point \((2,16)\). \(m=-1\): \((x+2)^2=0\), point \((-2,4)\).</div></div>
<div class="pq"><div class="qh"><span>Q2 · Disguised quadratic</span><span class="mk">[3]</span></div>
<p class="qt">Solve \(2x-7\sqrt{x}+3=0\).</p>
<div class="ans"><b>Answer</b>\(u=\sqrt x\): \(2u^2-7u+3=(2u-1)(u-3)=0\) ⇒ \(u=\tfrac12,\ 3\) ⇒ \(x=\tfrac14,\ 9\).</div></div>
<div class="pq"><div class="qh"><span>Q3 · Inequality</span><span class="mk">[3]</span></div>
<p class="qt">Find the set of values of \(x\) for which \(2x^2-5x-3>0\).</p>
<div class="ans"><b>Answer</b>\((2x+1)(x-3)>0\) ⇒ \(x<-\tfrac12\) or \(x>3\).</div></div>
<div class="pq"><div class="qh"><span>Q4 · Composite</span><span class="mk">[3]</span></div>
<p class="qt">\(f(x)=2x-1\), \(g(x)=x^2+3\). Find \(gf(x)\) and solve \(gf(x)=12\).</p>
<div class="ans"><b>Answer</b>\(gf(x)=(2x-1)^2+3\). \((2x-1)^2=9\) ⇒ \(2x-1=\pm3\) ⇒ \(x=2\) or \(x=-1\).</div></div>
<div class="pq"><div class="qh"><span>Q5 · One-one, range, inverse</span><span class="mk">[6]</span></div>
<p class="qt">\(f(x)=x^2-4x+7\) for \(x\ge k\). (a) Find the least \(k\) for which \(f\) is one-one. (b) With this \(k\), state the range of \(f\) and find \(f^{-1}(x)\).</p>
<div class="ans"><b>Answer</b>\(f(x)=(x-2)^2+3\). (a) \(k=2\). (b) \(f(x)\ge3\); \(f^{-1}(x)=2+\sqrt{x-3}\), \(x\ge3\).</div></div>""", sec="Practice · 1.1–1.2"))

    C.append(card("pr2", "Practice", "Practice: geometry, circular measure, trig", "Practice", r"""
<h2>Practice · Coordinate geometry, circular measure, trig</h2>
<div class="pq"><div class="qh"><span>Q6 · Perpendicular bisector</span><span class="mk">[4]</span></div>
<p class="qt">\(A(1,3)\) and \(B(7,-1)\). Find the equation of the perpendicular bisector of \(AB\) in the form \(ax+by=c\).</p>
<div class="ans"><b>Answer</b>Midpoint \((4,1)\); \(m_{AB}=-\tfrac23\) ⇒ perpendicular \(\tfrac32\). \(y-1=\tfrac32(x-4)\) ⇒ \(3x-2y=10\).</div></div>
<div class="pq"><div class="qh"><span>Q7 · Tangent line to a circle</span><span class="mk">[5]</span></div>
<p class="qt">The line \(y=2x+c\) is a tangent to the circle \((x-2)^2+(y+1)^2=20\). Find the possible values of \(c\).</p>
<div class="ans"><b>Answer</b>Substitute: \(5x^2+4cx+c^2+2c-15=0\). Discriminant \(=0\): \(16c^2-20(c^2+2c-15)=0\) ⇒ \(c^2+10c-75=0\) ⇒ \(c=5\) or \(c=-15\). (Or: distance from \((2,-1)\) to the line \(=\frac{|5+c|}{\sqrt5}=\sqrt{20}\).)</div></div>
<div class="pq"><div class="qh"><span>Q8 · Sector</span><span class="mk">[5]</span></div>
<p class="qt">A sector has perimeter 20 cm and area 24 cm². Find the possible radii and angles (in radians).</p>
<div class="ans"><b>Answer</b>\(2r+r\theta=20\), \(\tfrac12r^2\theta=24\) ⇒ \(\tfrac12r(20-2r)=24\) ⇒ \(r^2-10r+24=0\). \(r=4,\ \theta=3\) or \(r=6,\ \theta=\tfrac43\).</div></div>
<div class="pq"><div class="qh"><span>Q9 · Trig equation</span><span class="mk">[4]</span></div>
<p class="qt">Solve \(4\sin^2x+8\cos x-7=0\) for \(0°\le x\le360°\).</p>
<div class="ans"><b>Answer</b>\(4(1-\cos^2x)+8\cos x-7=0\) ⇒ \(4\cos^2x-8\cos x+3=0\) ⇒ \((2\cos x-1)(2\cos x-3)=0\). \(\cos x=\tfrac32\) rejected. \(x=60°,\ 300°\).</div></div>
<div class="pq"><div class="qh"><span>Q10 · Radians, double angle</span><span class="mk">[3]</span></div>
<p class="qt">Solve \(\sin2x=-\tfrac12\) for \(0\le x\le\pi\), giving exact answers.</p>
<div class="ans"><b>Answer</b>\(0\le2x\le2\pi\): \(2x=\tfrac{7\pi}{6},\ \tfrac{11\pi}{6}\) ⇒ \(x=\tfrac{7\pi}{12},\ \tfrac{11\pi}{12}\).</div></div>""", sec="Practice · 1.3–1.5"))

    C.append(card("pr3", "Practice", "Practice: series", "Practice", r"""
<h2>Practice · Series</h2>
<div class="pq"><div class="qh"><span>Q11 · Product of brackets</span><span class="mk">[4]</span></div>
<p class="qt">Find the coefficient of \(x^2\) in the expansion of \((1+2x)\left(1-\tfrac{x}{2}\right)^6\).</p>
<div class="ans"><b>Answer</b>\(\left(1-\tfrac x2\right)^6=1-3x+\tfrac{15}{4}x^2+\dots\). Coefficient \(=\tfrac{15}{4}+2(-3)=-\tfrac94\).</div></div>
<div class="pq"><div class="qh"><span>Q12 · GP, smallest n</span><span class="mk">[5]</span></div>
<p class="qt">A GP has first term 12 and sum to infinity 48. Find the common ratio, then the smallest \(n\) for which \(S_n>47\).</p>
<div class="ans"><b>Answer</b>\(\frac{12}{1-r}=48\) ⇒ \(r=\tfrac34\). \(48\left(1-0.75^n\right)>47\) ⇒ \(0.75^n<\tfrac1{48}\) ⇒ \(n>\frac{\ln48}{\ln(4/3)}=13.46\) ⇒ \(n=14\). (Check: \(S_{13}=46.86\), \(S_{14}=47.14\).)</div></div>
<div class="pq"><div class="qh"><span>Q13 · AP</span><span class="mk">[4]</span></div>
<p class="qt">The 5th term of an AP is 18 and the sum of the first 10 terms is 165. Find the first term and the common difference.</p>
<div class="ans"><b>Answer</b>\(a+4d=18\), \(5(2a+9d)=165\) ⇒ \(2a+9d=33\). Subtract \(2a+8d=36\): \(d=-3\), \(a=30\).</div></div>""", sec="Practice · 1.6"))

    C.append(card("pr4", "Practice", "Practice: calculus", "Practice", r"""
<h2>Practice · Differentiation and integration</h2>
<div class="pq"><div class="qh"><span>Q14 · Normal</span><span class="mk">[4]</span></div>
<p class="qt">Find the equation of the normal to \(y=2x+\dfrac{8}{x^2}\) at the point where \(x=1\).</p>
<div class="ans"><b>Answer</b>\(y=10\); \(\frac{dy}{dx}=2-16x^{-3}=-14\) ⇒ normal gradient \(\tfrac1{14}\). \(y-10=\tfrac1{14}(x-1)\) ⇒ \(x-14y+139=0\).</div></div>
<div class="pq"><div class="qh"><span>Q15 · Stationary points, chain rule</span><span class="mk">[6]</span></div>
<p class="qt">Find the stationary points of \(y=(2x-3)^3-6x\) and determine their nature.</p>
<div class="ans"><b>Answer</b>\(\frac{dy}{dx}=6(2x-3)^2-6=0\) ⇒ \(2x-3=\pm1\) ⇒ \(x=1,\ 2\). Points \((1,-7)\), \((2,-11)\). \(\frac{d^2y}{dx^2}=24(2x-3)\): \(-24\) ⇒ max at \((1,-7)\); \(+24\) ⇒ min at \((2,-11)\).</div></div>
<div class="pq"><div class="qh"><span>Q16 · Find the curve</span><span class="mk">[4]</span></div>
<p class="qt">A curve has \(\dfrac{dy}{dx}=6x^2-\dfrac{2}{\sqrt x}\) and passes through \((1,5)\). Find its equation.</p>
<div class="ans"><b>Answer</b>\(y=2x^3-4x^{1/2}+c\); \(5=2-4+c\) ⇒ \(c=7\). \(y=2x^3-4\sqrt x+7\).</div></div>
<div class="pq"><div class="qh"><span>Q17 · Improper integral</span><span class="mk">[3]</span></div>
<p class="qt">Evaluate \(\displaystyle\int_1^\infty\dfrac{6}{x^3}\,dx\).</p>
<div class="ans"><b>Answer</b>\(\left[-3x^{-2}\right]_1^\infty=0-(-3)=3\).</div></div>""", sec="Practice · 1.7–1.8"))

    C.append(card("sheet", "Summary", "Formula sheet", "Summary", r"""
<h2>Learn these: not all are in MF19</h2>
<div class="tw"><table>
<tr><th>Topic</th><th>Must know</th></tr>
<tr><td class="k">Quadratics</td><td>\(a(x+\frac{b}{2a})^2-\frac{b^2-4ac}{4a}\); \(b^2-4ac\) \(>0,=0,<0\)</td></tr>
<tr><td class="k">Functions</td><td>\(gf=g(f(x))\); \(f^{-1}\): swap domain and range; \(f(x+a)\) shifts left \(a\)</td></tr>
<tr><td class="k">Lines</td><td>\(y-y_1=m(x-x_1)\); \(m_1m_2=-1\)</td></tr>
<tr><td class="k">Circles</td><td>\((x-a)^2+(y-b)^2=r^2\); tangent ⊥ radius</td></tr>
<tr><td class="k">Circular measure (MF19)</td><td>\(s=r\theta\), \(A=\frac12r^2\theta\); segment \(\frac12r^2(\theta-\sin\theta)\)</td></tr>
<tr><td class="k">Trig (MF19)</td><td>\(\tan=\frac{\sin}{\cos}\), \(\sin^2+\cos^2=1\); principal ranges</td></tr>
<tr><td class="k">Series (MF19)</td><td>AP/GP \(u_n\), \(S_n\), \(S_\infty=\frac a{1-r}\); binomial; 3 terms: \(2y=x+z\), \(y^2=xz\)</td></tr>
<tr><td class="k">Differentiation</td><td>\(nx^{n-1}\); \((ax+b)^n\to an(ax+b)^{n-1}\); \(\frac{dy}{dt}=\frac{dy}{dx}\frac{dx}{dt}\)</td></tr>
<tr><td class="k">Integration</td><td>\(\frac{(ax+b)^{n+1}}{a(n+1)}+c\); area \(\int(\text{top}-\text{bottom})\); \(V=\pi\int y^2dx\)</td></tr>
</table></div>
<div class="note tip"><b>Last line, every question</b>Inequality stated? Both coordinates? Nature stated? \(+c\)? Exact or 3 s.f.?</div>""", sec="Summary"))
    return C


FLASH = [
    ["Quadratics", "Completed square form of ax² + bx + c?", "a(x + b/2a)² − (b² − 4ac)/4a. Vertex (−b/2a, −(b² − 4ac)/4a)."],
    ["Quadratics", "Line is a tangent to a curve: condition?", "Equate, rearrange to = 0, then b² − 4ac = 0."],
    ["Quadratics", "Line does not meet the curve: condition?", "b² − 4ac < 0."],
    ["Quadratics", "Line meets / intersects the curve: condition?", "b² − 4ac ≥ 0."],
    ["Quadratics", "Solve (x − a)(x − b) > 0, a < b?", "x < a or x > b (outside the roots)."],
    ["Quadratics", "Solve 2x − 7√x + 3 = 0: substitution?", "u = √x: 2u² − 7u + 3 = 0, u = ½ or 3, so x = ¼ or 9."],
    ["Quadratics", "Your #1 lost mark in quadratics?", "Not writing the final inequality, e.g. −7 < k < 1, after finding critical values."],
    ["Functions", "gf(x) means?", "Apply f first, then g: g(f(x))."],
    ["Functions", "When does gf exist?", "When the range of f lies within the domain of g."],
    ["Functions", "Domain and range of f⁻¹?", "Domain of f⁻¹ = range of f; range of f⁻¹ = domain of f."],
    ["Functions", "Graph of f⁻¹ from f?", "Reflection in y = x."],
    ["Functions", "y = f(x + 3)?", "Translation by vector (−3, 0)."],
    ["Functions", "y = f(2x)?", "Stretch, factor ½, parallel to the x-axis."],
    ["Functions", "y = 3f(x)?", "Stretch, factor 3, parallel to the y-axis."],
    ["Functions", "Range of f(x) = 2(x − 3)² + 5 for x ≥ 4?", "f(x) ≥ 7 (vertex x = 3 is outside the domain, so use f(4))."],
    ["Coordinates", "Perpendicular gradients?", "m₁m₂ = −1."],
    ["Coordinates", "Centre and radius of x² + y² + 2gx + 2fy + c = 0?", "Centre (−g, −f), radius √(g² + f² − c)."],
    ["Coordinates", "Tangent to a circle at P: gradient?", "Negative reciprocal of the gradient of the radius CP."],
    ["Coordinates", "Perpendicular bisector of AB?", "Through the midpoint of AB with gradient −1/m_AB."],
    ["Circular measure", "Arc length and sector area?", "s = rθ, A = ½r²θ, θ in radians."],
    ["Circular measure", "Segment area?", "½r²(θ − sin θ)."],
    ["Circular measure", "Degrees to radians?", "π rad = 180°, so multiply degrees by π/180."],
    ["Trig", "sin 60°, cos 60°, tan 60°?", "√3/2, ½, √3."],
    ["Trig", "sin 45°, cos 45°, tan 45°?", "√2/2, √2/2, 1."],
    ["Trig", "Principal range of cos⁻¹?", "0 ≤ y ≤ π (0° to 180°), quadrants 1 and 2."],
    ["Trig", "Principal range of sin⁻¹ and tan⁻¹?", "−π/2 ≤ sin⁻¹ ≤ π/2; −π/2 < tan⁻¹ < π/2."],
    ["Trig", "Second solution for sin, cos, tan?", "sin: 180° − α; cos: 360° − α; tan: α + 180°."],
    ["Trig", "Solving sin 2x = k for 0 ≤ x ≤ 360°?", "Solve for 2x in 0 to 720°, then halve every answer."],
    ["Trig", "Why never divide by cos θ?", "You lose the solutions where cos θ = 0. Factorise instead."],
    ["Series", "Three numbers x, y, z in AP? In GP?", "AP: 2y = x + z. GP: y² = xz."],
    ["Series", "Sum to infinity: formula and condition?", "a / (1 − r), only if |r| < 1."],
    ["Series", "General term of (a + b)ⁿ?", "ⁿCᵣ aⁿ⁻ʳ bʳ."],
    ["Series", "Term independent of x in (x² − 2/x)⁶?", "r = 4: 15 × 16 = 240."],
    ["Series", "Sum of an AP?", "n/2 [2a + (n − 1)d] or n/2 (a + l)."],
    ["Differentiation", "d/dx (ax + b)ⁿ?", "an(ax + b)ⁿ⁻¹."],
    ["Differentiation", "Classify a stationary point?", "d²y/dx² < 0 max, > 0 min; = 0 → test the gradient either side."],
    ["Differentiation", "Connected rates formula?", "dy/dt = dy/dx × dx/dt."],
    ["Differentiation", "Normal gradient?", "−1 / (tangent gradient)."],
    ["Integration", "∫(ax + b)ⁿ dx?", "(ax + b)ⁿ⁺¹ / [a(n + 1)] + c, n ≠ −1."],
    ["Integration", "Find c?", "Substitute the given point into the integrated equation."],
    ["Integration", "Area between two curves?", "∫(top − bottom) dx between the intersection x-values."],
    ["Integration", "Volume about the x-axis? About the y-axis?", "π∫y² dx; π∫x² dy."],
    ["Integration", "Improper integral ∫₁^∞ 6x⁻³ dx?", "[−3x⁻²] from 1 to ∞ = 0 − (−3) = 3."],
    ["Exam", "'Show that' demands?", "Every line written, ending exactly on the given result."],
    ["Exam", "Accuracy rule in 9709?", "3 s.f. unless exact; angles 1 d.p. in degrees."],
]

QUIZ = [
    {"s": "Quadratics", "q": "For which k does x² − (3 + k)x + 4 = 0 have no real roots?",
     "o": ["k < −7 or k > 1", "−7 < k < 1", "−1 < k < 7", "k > 1"], "c": 1,
     "e": "(3 + k)² − 16 < 0 ⇒ −4 < 3 + k < 4 ⇒ −7 < k < 1. A is the 'two roots' answer."},
    {"s": "Quadratics", "q": "Solution of 2x² − 5x − 3 > 0?",
     "o": ["−½ < x < 3", "x < −½ or x > 3", "x < −3 or x > ½", "−3 < x < ½"], "c": 1,
     "e": "(2x + 1)(x − 3) > 0: above the axis, outside the roots."},
    {"s": "Quadratics", "q": "Vertex of y = 2x² − 12x + 23?",
     "o": ["(−3, 5)", "(3, 5)", "(3, 23)", "(6, 23)"], "c": 1,
     "e": "2(x − 3)² + 5: vertex (3, 5)."},
    {"s": "Functions", "q": "f(x) = (x − 2)² + 3 for x ≥ 2. f⁻¹(x) = ?",
     "o": ["2 − √(x − 3)", "2 + √(x − 3)", "√(x − 3) − 2", "2 + √(x + 3)"], "c": 1,
     "e": "x − 2 = ±√(y − 3), take + because x ≥ 2."},
    {"s": "Functions", "q": "y = f(x − 2) + 5 is y = f(x) translated by:",
     "o": ["(−2, 5)", "(2, 5)", "(2, −5)", "(5, 2)"], "c": 1,
     "e": "Inside the bracket acts backwards: x − 2 moves right 2; +5 moves up 5."},
    {"s": "Functions", "q": "f(x) = 2x − 1, g(x) = x² + 3. gf(1) = ?",
     "o": ["4", "7", "11", "3"], "c": 0,
     "e": "f(1) = 1, g(1) = 4. B is fg(1) = 2(4) − 1 = 7."},
    {"s": "Coordinates", "q": "Radius of x² + y² − 6x + 4y − 12 = 0?",
     "o": ["25", "5", "√12", "√13"], "c": 1,
     "e": "(x − 3)² + (y + 2)² = 25 ⇒ r = 5."},
    {"s": "Coordinates", "q": "Gradient perpendicular to the line 2x + 3y = 7?",
     "o": ["−2/3", "3/2", "2/3", "−3/2"], "c": 1,
     "e": "Line gradient −2/3, so the perpendicular is 3/2."},
    {"s": "Circular measure", "q": "Sector of radius 8 and angle 1.2 rad. Area?",
     "o": ["9.6", "38.4", "76.8", "29.8"], "c": 1,
     "e": "½ × 64 × 1.2 = 38.4. A is the arc length; D is the triangle."},
    {"s": "Trig", "q": "cos⁻¹(−½) = ?",
     "o": ["−π/3", "2π/3", "4π/3", "π/3"], "c": 1,
     "e": "Principal range of cos⁻¹ is 0 to π, so 2π/3."},
    {"s": "Trig", "q": "Number of solutions of tan² 2x = 3 for 0° ≤ x ≤ 180°?",
     "o": ["2", "4", "1", "6"], "c": 1,
     "e": "tan 2x = ±√3, 2x in 0–360°: 60, 120, 240, 300 ⇒ 4 solutions."},
    {"s": "Trig", "q": "Solve 2sin²θ + 3sinθ − 2 = 0 for 0° ≤ θ ≤ 360°.",
     "o": ["30°, 150°", "30°, 330°", "210°, 330°", "30°, 150°, 210°"], "c": 0,
     "e": "sin θ = ½ (sin θ = −2 is impossible) ⇒ 30°, 150°."},
    {"s": "Series", "q": "GP with first term 12 and sum to infinity 48. r = ?",
     "o": ["¼", "¾", "4", "−¾"], "c": 1,
     "e": "12/(1 − r) = 48 ⇒ 1 − r = ¼ ⇒ r = ¾."},
    {"s": "Series", "q": "Coefficient of x² in (1 + 2x)(1 − x/2)⁶?",
     "o": ["15/4", "−9/4", "−6", "39/4"], "c": 1,
     "e": "15/4 + 2(−3) = −9/4. A ignores the 2x × (−3x) pair."},
    {"s": "Differentiation", "q": "d/dx of 2/(3x − 1) at x = 1?",
     "o": ["−0.5", "−1.5", "1.5", "−6"], "c": 1,
     "e": "−6(3x − 1)⁻² = −6/4 = −1.5. A forgets the chain-rule 3."},
    {"s": "Differentiation", "q": "y = x³ − 6x² + 9x + 2 is decreasing for:",
     "o": ["x < 1", "1 < x < 3", "x > 3", "x < 1 or x > 3"], "c": 1,
     "e": "dy/dx = 3(x − 1)(x − 3) < 0 between the roots."},
    {"s": "Integration", "q": "∫(2x + 1)⁻² dx = ?",
     "o": ["−(2x + 1)⁻¹ + c", "−½(2x + 1)⁻¹ + c", "−2(2x + 1)⁻¹ + c", "(2x + 1)⁻¹/2 + c"], "c": 1,
     "e": "(2x + 1)⁻¹ / (2 × −1) = −½(2x + 1)⁻¹ + c."},
    {"s": "Integration", "q": "Area enclosed by y = 4x − x² and y = x?",
     "o": ["9", "4.5", "13.5", "10.7"], "c": 1,
     "e": "∫₀³(3x − x²) dx = 13.5 − 9 = 4.5."},
]


def write():
    meta = {"title": "Pure Mathematics 1 Deck", "short": "Pure 1", "bar": "Pure Mathematics 1 · Paper 1",
            "code": "9709 · Paper 1 · syllabus 1.1–1.8", "key": "deck-9709-p1"}
    cards = build()
    out = engine.render(meta, cards, FLASH, QUIZ, math=True)
    (HERE / "deck-maths-p1.html").write_text(unique_markers(out), encoding="utf8")
    print("p1 pure", len(out), "bytes,", len(cards), "cards,", len(FLASH), "flashcards,", len(QUIZ), "quiz")
    return cards


if __name__ == "__main__":
    write()
