"""9709 Paper 5 (S1) · Ch 5 The normal distribution (incl. normal approximation to the binomial).
Built from the 2026-27 Cambridge 9709 syllabus (5.5) and Tuah's Maths Pure Statistics folder: the topical
past-paper book (175 Ch 5 questions, the biggest chapter). Table values use z to 3 d.p. and Φ to 4 d.p.,
as with Cambridge tables. Every number checked in code."""
import pathlib
import engine
from fixids import unique_markers
from engine import card
from m1_mechanics import tg
import s1_diagrams as D

HERE = pathlib.Path(__file__).parent
T = 3.6  # tail limit for shading


def build():
    C = []
    C.append(card("cover", "Start", "The normal distribution", "Cover", r"""
<p class="sec" style="margin:0">CAIE 9709 · AS Level · Paper 5 · Probability &amp; Statistics 1 · Ch 5</p>
<p class="cover-k">\(Z = \frac{X - \mu}{\sigma}\)</p>
<h1>The normal distribution</h1>
<p class="lede">Standardising, reading tables both ways, finding \(\mu\) and \(\sigma\) (including two unknowns), expected numbers, and the normal approximation to the binomial with continuity correction.</p>
<div class="stat"><div><b>8</b>idea cards</div><div><b>3</b>worked examples</div><div><b>5</b>practice Qs</div></div>
<p><a href="index.html">Open Revision Hub</a></p>
<div class="swipehint">Swipe or use the arrows · tap ☰ for contents</div>""", sec="Start"))

    C.append(card("focus", "Start", "What the exam asks", "Overview", r"""
<h2>Exam focus (from your topical book)</h2>
<p>Ch 5 is the <b>largest chapter</b> in your topical book: <b>175 questions</b> (≈24%). Usually one full question of 7–11 marks every paper.</p>
<div class="tw"><table>
<tr><th>Comes up as</th><th>Typical marks</th></tr>
<tr><td class="k">P(between two values)</td><td>3–4</td></tr>
<tr><td class="k">Given a percentage, find \(\sigma\) (or \(\mu\), or a boundary)</td><td>3</td></tr>
<tr><td class="k">Two percentages → find \(\mu\) and \(\sigma\)</td><td>4–5</td></tr>
<tr><td class="k">"In a sample of 500, how many…" (expected number)</td><td>1–2</td></tr>
<tr><td class="k">Binomial → normal approximation with continuity correction</td><td>5</td></tr>
</table></div>
<div class="note link"><b>Data science</b>Z-scores are feature standardisation; the normal approximation is why averages and A/B test results behave predictably.</div>""", sec="Start"))

    B = "The curve"
    C.append(card("curve", B, "The normal curve", "Concept", r"""
<h2>\(X \sim \mathrm{N}(\mu, \sigma^2)\)</h2>
""" + D.fig(D.normal(shade=[(-1, 1)], ticks=[(-2, "μ−2σ"), (-1, "μ−σ"), (0, "μ"), (1, "μ+σ"), (2, "μ+2σ")],
                     lines=[(0, "≈ 68%", 75)]),
            "Bell-shaped, symmetric about μ. About 68% within 1σ, 95% within 2σ, 99.7% within 3σ.") + r"""
<ul>
<li>Area under the curve = probability; total area = 1.</li>
<li>Mean = median = mode = \(\mu\).</li>
<li>Continuous: \(P(X = a) = 0\), so \(P(X < a) = P(X \le a)\).</li>
</ul>
<div class="note trap"><b>Notation</b>\(\mathrm{N}(50, 16)\) means \(\sigma^2 = 16\), so \(\sigma = 4\). Don't divide by 16.</div>""", sec=B))

    C.append(card("std", B, "Standardising and the table", "Concept", r"""
<h2>Convert to \(Z \sim \mathrm{N}(0, 1)\)</h2>
<div class="formula">\(Z = \dfrac{X - \mu}{\sigma}, \qquad P(Z < z) = \Phi(z)\)</div>
<p>Tables give \(\Phi(z)\) for \(z \ge 0\). Use symmetry for the rest:</p>
<div class="tw"><table>
<tr><th>Want</th><th>Use</th></tr>
<tr><td class="k">\(P(Z < 1.2)\)</td><td>\(\Phi(1.2) = 0.8849\)</td></tr>
<tr><td class="k">\(P(Z > 1.2)\)</td><td>\(1 - \Phi(1.2) = 0.1151\)</td></tr>
<tr><td class="k">\(P(Z < -1.2)\)</td><td>\(1 - \Phi(1.2) = 0.1151\)</td></tr>
<tr><td class="k">\(P(Z > -1.2)\)</td><td>\(\Phi(1.2) = 0.8849\)</td></tr>
<tr><td class="k">\(P(-1 < Z < 1.5)\)</td><td>\(\Phi(1.5) - (1 - \Phi(1)) = 0.7745\)</td></tr>
</table></div>
<div class="note tip"><b>Always sketch</b>Shade the region on a quick curve before reaching for the table. It catches every wrong-tail error.</div>""", sec=B))

    C.append(card("inv", B, "Inverse normal", "Concept", r"""
<h2>From a probability back to \(z\)</h2>
<p>Use the critical values table when the probability is listed; otherwise the main table in reverse.</p>
<div class="tw"><table>
<tr><th>\(p\)</th><td>0.75</td><td>0.8</td><td>0.85</td><td>0.9</td><td>0.95</td><td>0.975</td><td>0.99</td></tr>
<tr><th>\(z\)</th><td>0.674</td><td>0.842</td><td>1.036</td><td>1.282</td><td>1.645</td><td>1.960</td><td>2.326</td></tr>
</table></div>
""" + D.fig(D.normal(shade=[(-T, -0.842)], ticks=[(-0.842, "z = −0.842"), (0, "")], lines=[(-2.4, "20%", 0)]),
            "20% below a value → that value is to the LEFT of μ → z is negative.") + r"""
<div class="note trap"><b>Sign of z</b>Below the mean ⇒ negative \(z\). "20% are less than 40" gives \(\frac{40 - \mu}{\sigma} = -0.842\).</div>""", sec=B))

    F = "Finding μ and σ"
    C.append(card("one", F, "One unknown", "Concept", r"""
<h2>Write the equation, then solve</h2>
<p><b>Example:</b> mean 120, 15% of values are less than 105. Find \(\sigma\).</p>
<ol>
<li>\(P(X < 105) = 0.15\) → below the mean → \(z = -1.036\)</li>
<li>\(\dfrac{105 - 120}{\sigma} = -1.036\)</li>
<li>\(\sigma = \dfrac{15}{1.036} = 14.5\)</li>
</ol>
<div class="note tip"><b>Mark scheme</b>B1 for ±1.036 seen, M1 for the standardised equation with \(\sigma\) (not \(\sigma^2\) or \(\sqrt{\sigma}\)), A1.</div>""", sec=F))

    C.append(card("two", F, "Two unknowns", "Concept", r"""
<h2>Two percentages → simultaneous equations</h2>
<p>20% below 40 and 10% above 75:</p>
<div class="formula">\(\dfrac{40 - \mu}{\sigma} = -0.842, \qquad \dfrac{75 - \mu}{\sigma} = 1.282\)</div>
<ul>
<li>\(40 - \mu = -0.842\sigma\) and \(75 - \mu = 1.282\sigma\)</li>
<li>Subtract: \(35 = 2.124\sigma \Rightarrow \sigma = 16.5\)</li>
<li>\(\mu = 40 + 0.842 \times 16.48 = 53.9\)</li>
</ul>
<div class="note trap"><b>Check the signs</b>A value with a small percentage <b>above</b> it is above \(\mu\): positive \(z\). Sketch both on one curve.</div>""", sec=F))

    C.append(card("expect", F, "Expected numbers", "Concept", r"""
<h2>"How many in a sample of 500…?"</h2>
<div class="formula">expected number = \(n \times P\)</div>
<p>Masses \(\sim \mathrm{N}(2.0, 0.25^2)\); P(mass > 2.4) \(= 1 - \Phi(1.6) = 0.0548\)</p>
<p>In 300 bags: \(300 \times 0.0548 = 16.4\), so about <b>16</b> bags.</p>
<div class="note tip"><b>Rounding</b>An expected number may be left as 16.4, or rounded to a whole number. Mark schemes usually accept either.</div>""", sec=F))

    A = "Approximation"
    C.append(card("approx", A, "Normal approximation to the binomial", "Concept", r"""
<h2>Large \(n\): \(\mathrm{B}(n, p) \approx \mathrm{N}(np, npq)\)</h2>
<div class="def"><div class="lab">Conditions (show both)</div>
<p>\(np > 5\) and \(nq > 5\)</p></div>
<div class="formula">\(\mu = np, \qquad \sigma^2 = np(1-p)\)</div>
<p>Use it when the question says "use a suitable approximation", or when \(n\) is too big to sum binomial terms.</p>
<div class="note link"><b>Why it works</b>A binomial count is a sum of many independent 0/1 trials, and sums of many independent things become bell-shaped (the Central Limit Theorem, in S2).</div>""", sec=A))

    C.append(card("cc", A, "Continuity correction", "Concept", r"""
<h2>Discrete → continuous: widen by 0.5</h2>
<p>The binomial value \(k\) becomes the interval \(k - 0.5\) to \(k + 0.5\).</p>
<div class="tw"><table>
<tr><th>Binomial</th><th>Normal</th></tr>
<tr><td class="k">\(X \le 30\)</td><td>\(Y < 30.5\)</td></tr>
<tr><td class="k">\(X < 30\)</td><td>\(Y < 29.5\)</td></tr>
<tr><td class="k">\(X \ge 30\)</td><td>\(Y > 29.5\)</td></tr>
<tr><td class="k">\(X > 30\)</td><td>\(Y > 30.5\)</td></tr>
<tr><td class="k">\(X = 30\)</td><td>\(29.5 < Y < 30.5\)</td></tr>
</table></div>
<div class="note tip"><b>Method</b>First rewrite with \(\le\) or \(\ge\) (e.g. "fewer than 25" → \(X \le 24\)), then go 0.5 outward: \(Y < 24.5\).</div>
<div class="note trap"><b>Forgotten correction</b>Costs the M1 for the continuity correction even if everything else is right.</div>""", sec=A))

    W = "Worked examples"
    C.append(card("we1", W, "Example 1: between two values", "Worked example", r"""
<h2>Example 1 · P(between)</h2>
<p><b>Q:</b> Times are normally distributed with mean 50 s and SD 8 s. Find the probability that a time is between 42 s and 62 s.</p>
""" + D.fig(D.normal(shade=[(-1, 1.5)], ticks=[(-1, "42"), (0, "50"), (1.5, "62")])) + r"""
<ol class="steps">
<li>""" + tg("B1") + r""" \(X\) = time; \(X \sim \mathrm{N}(50, 8^2)\); want \(P(42 < X < 62)\)</li>
<li>""" + tg("M1") + r""" \(P\left(\frac{42 - 50}{8} < Z < \frac{62 - 50}{8}\right) = P(-1 < Z < 1.5)\)</li>
<li>""" + tg("M1") + r""" \(= \Phi(1.5) - (1 - \Phi(1)) = 0.9332 - 0.1587\)</li>
<li>""" + tg("A1") + r""" \(= 0.7745 = 0.775\) (3 s.f.)</li>
</ol>""", sec=W))

    C.append(card("we2", W, "Example 2: two unknowns", "Worked example", r"""
<h2>Example 2 · Find \(\mu\) and \(\sigma\)</h2>
<p><b>Q:</b> \(X\) is normally distributed. 20% of values are less than 40 and 10% are greater than 75. Find \(\mu\) and \(\sigma\).</p>
<ol class="steps">
<li>""" + tg("B1") + r""" \(P(X < 40) = 0.2 \Rightarrow z = -0.842\); \(P(X > 75) = 0.1 \Rightarrow z = 1.282\)</li>
<li>""" + tg("M1") + r""" \(\dfrac{40 - \mu}{\sigma} = -0.842\) and \(\dfrac{75 - \mu}{\sigma} = 1.282\)</li>
<li>""" + tg("M1") + r""" Subtract: \(35 = 2.124\sigma\)</li>
<li>""" + tg("A1") + r""" \(\sigma = 16.5\) (3 s.f.)</li>
<li>""" + tg("A1") + r""" \(\mu = 40 + 0.842 \times 16.478 = 53.9\)</li>
</ol>
<div class="note tip"><b>Sense check</b>\(\mu\) must lie between 40 and 75, nearer 40 since only 20% are below it.</div>""", sec=W))

    C.append(card("we3", W, "Example 3: normal approximation", "Worked example", r"""
<h2>Example 3 · Continuity correction</h2>
<p><b>Q:</b> 30% of customers buy a drink. Use a suitable approximation to find the probability that at least 30 of 80 customers buy a drink.</p>
<ol class="steps">
<li>""" + tg("B1") + r""" \(X \sim \mathrm{B}(80, 0.3)\). \(np = 24 > 5\), \(nq = 56 > 5\), so use \(\mathrm{N}(24, 16.8)\)</li>
<li>""" + tg("M1") + r""" \(P(X \ge 30) \approx P(Y > 29.5)\) (continuity correction)</li>
<li>""" + tg("M1") + r""" \(= P\left(Z > \frac{29.5 - 24}{\sqrt{16.8}}\right) = P(Z > 1.342)\)</li>
<li>""" + tg("A1") + r""" \(= 1 - 0.9102 = 0.0898\)</li>
</ol>
<div class="note link"><b>How good is it?</b>The exact binomial answer is 0.0916, so the approximation is close.</div>""", sec=W))

    C.append(card("traps", "Mistakes", "Common mistakes", "Concept", r"""
<h2>Where Ch 5 marks are lost</h2>
<div class="note trap"><b>\(\sigma^2\) for \(\sigma\)</b>\(\mathrm{N}(24, 16.8)\): divide by \(\sqrt{16.8}\), not 16.8.</div>
<div class="note trap"><b>Wrong tail</b>"Greater than" needs \(1 - \Phi\). Sketch every time.</div>
<div class="note trap"><b>Wrong sign of z</b>Values below the mean have negative \(z\).</div>
<div class="note trap"><b>No continuity correction</b>Binomial → normal always needs ±0.5.</div>
<div class="note trap"><b>Correction the wrong way</b>"Fewer than 25" → \(X \le 24\) → \(Y < 24.5\), not 25.5.</div>
<div class="note trap"><b>Conditions not shown</b>Write \(np = \dots > 5\) and \(nq = \dots > 5\).</div>
<div class="note trap"><b>z to 2 d.p.</b>Keep \(z\) to 3 d.p. for table accuracy; final answer to 3 s.f.</div>""", sec="Mistakes"))

    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · The normal distribution</h2>
<div class="pq"><div class="qh"><span>Q1 · Basic</span><span class="mk">[2]</span></div>
<p class="qt">Heights \(\sim \mathrm{N}(166, 10^2)\) cm. Find P(height < 170).</p>
<div class="ans"><b>Answer</b>\(P(Z < 0.4) = \Phi(0.4) = 0.655\).</div></div>
<div class="pq"><div class="qh"><span>Q2 · Inverse</span><span class="mk">[3]</span></div>
<p class="qt">For the heights in Q1, 40% are greater than \(h\) cm. Find \(h\) to 2 decimal places.</p>
<div class="ans"><b>Answer</b>\(P(X < h) = 0.6 \Rightarrow z = 0.253\). \(h = 166 + 0.253 \times 10 = 168.53\).</div></div>
<div class="pq"><div class="qh"><span>Q3 · Algebraic</span><span class="mk">[3]</span></div>
<p class="qt">\(X \sim \mathrm{N}(\mu, \sigma^2)\) with \(\sigma = \frac{1}{2}\mu\) (\(\mu > 0\)). Find \(P(X > 0)\).</p>
<div class="ans"><b>Answer</b>\(P\left(Z > \frac{0 - \mu}{\mu/2}\right) = P(Z > -2) = \Phi(2) = 0.977\).</div></div>
<div class="pq"><div class="qh"><span>Q4 · Expected number</span><span class="mk">[3]</span></div>
<p class="qt">Bag masses \(\sim \mathrm{N}(2.0, 0.25^2)\) kg. In a sample of 300 bags, how many would you expect to weigh more than 2.4 kg?</p>
<div class="ans"><b>Answer</b>\(P(Z > 1.6) = 1 - 0.9452 = 0.0548\). \(300 \times 0.0548 = 16.4\), about 16.</div></div>
<div class="pq"><div class="qh"><span>Q5 · Approximation</span><span class="mk">[5]</span></div>
<p class="qt">25% of residents rate a service "good". Use a suitable approximation to find the probability that fewer than 25 of 120 residents rate it "good".</p>
<div class="ans"><b>Answer</b>\(\mathrm{B}(120, 0.25)\): \(np = 30\), \(nq = 90\), both > 5 → \(\mathrm{N}(30, 22.5)\). \(P(X \le 24) \approx P(Y < 24.5) = P(Z < -1.160) = 1 - 0.8770 = 0.123\).</div></div>""", sec="Practice"))

    C.append(card("sheet", "Summary", "Formula card", "Summary", r"""
<h2>Everything on one card</h2>
<div class="tw"><table>
<tr><th>Need</th><th>Use</th></tr>
<tr><td class="k">Standardise</td><td>\(Z = \frac{X - \mu}{\sigma}\)</td></tr>
<tr><td class="k">Right tail</td><td>\(P(Z > z) = 1 - \Phi(z)\)</td></tr>
<tr><td class="k">Negative z</td><td>\(\Phi(-z) = 1 - \Phi(z)\)</td></tr>
<tr><td class="k">One unknown</td><td>\(\frac{x - \mu}{\sigma} = z\), solve</td></tr>
<tr><td class="k">Two unknowns</td><td>two equations, subtract</td></tr>
<tr><td class="k">Expected number</td><td>\(n \times P\)</td></tr>
<tr><td class="k">Approximation</td><td>\(\mathrm{N}(np, npq)\) if \(np, nq > 5\)</td></tr>
<tr><td class="k">Continuity</td><td>\(\le k \to < k + 0.5\); \(\ge k \to > k - 0.5\)</td></tr>
</table></div>
<div class="note tip"><b>Every answer starts with</b>\(X \sim \mathrm{N}(\mu, \sigma^2)\), the probability statement, a sketch, then the standardised form.</div>""", sec="Summary"))
    return C


FLASH = [
    ["Normal", "Standardising formula?", "Z = (X − μ)/σ."],
    ["Normal", "In N(50, 16), what is σ?", "4. The second parameter is the variance."],
    ["Normal", "P(Z > z) from tables?", "1 − Φ(z)."],
    ["Normal", "Φ(−z) = ?", "1 − Φ(z)."],
    ["Normal", "z for the top 5%?", "1.645."],
    ["Normal", "z for the bottom 20%?", "−0.842."],
    ["Normal", "z for 2.5% in each tail?", "±1.960."],
    ["Normal", "How do you find μ and σ from two percentages?", "Write two standardised equations, then solve simultaneously (subtract)."],
    ["Normal", "Conditions for approximating B(n, p) by a normal?", "np > 5 and nq > 5."],
    ["Normal", "Parameters of the approximating normal?", "N(np, npq)."],
    ["Normal", "Continuity correction for X < 30?", "X ≤ 29 → Y < 29.5."],
    ["Normal", "Continuity correction for X ≥ 30?", "Y > 29.5."],
    ["Normal", "Why is P(X < a) = P(X ≤ a) for a normal variable?", "It's continuous, so P(X = a) = 0."],
    ["Normal", "Expected number in a sample?", "n × probability."],
]

QUIZ = [
    {"s": "Normal", "q": "X ~ N(30, 25). P(X > 35) = ?",
     "o": ["0.8413", "0.1587", "0.4207", "0.5793"], "c": 1, "e": "z = (35 − 30)/5 = 1; 1 − Φ(1) = 0.1587."},
    {"s": "Normal", "q": "P(Z < −0.5) = ?",
     "o": ["0.6915", "0.3085", "−0.6915", "0.1915"], "c": 1, "e": "1 − Φ(0.5) = 1 − 0.6915 = 0.3085."},
    {"s": "Normal", "q": "30% of values are below 12 and μ = 15. The z-value to use is…",
     "o": ["0.524", "−0.524", "−0.842", "0.3"], "c": 1, "e": "Below the mean, Φ(0.524) = 0.7, so z = −0.524."},
    {"s": "Normal", "q": "B(50, 0.4) approximated by a normal. P(X ≤ 18) becomes…",
     "o": ["P(Y < 17.5)", "P(Y < 18.5)", "P(Y < 18)", "P(Y > 18.5)"], "c": 1, "e": "≤ 18 includes 18, so go up to 18.5."},
    {"s": "Normal", "q": "Which can NOT be approximated by a normal (np, nq > 5 rule)?",
     "o": ["B(40, 0.5)", "B(30, 0.1)", "B(100, 0.2)", "B(60, 0.7)"], "c": 1, "e": "np = 3 < 5."},
    {"s": "Normal", "q": "Normal approximation to B(100, 0.2): σ = ?",
     "o": ["16", "4", "20", "2"], "c": 1, "e": "npq = 16, σ = 4."},
]


def write():
    meta = {"title": "Normal Distribution Deck", "short": "S1 Normal", "bar": "Statistics · The normal distribution",
            "code": "9709 · Paper 5 · S1", "key": "deck-9709-s1-normal"}
    cards = build()
    out = engine.render(meta, cards, FLASH, QUIZ, math=True).replace("<b>Paper 1 quiz</b>", "<b>Normal quiz</b>")
    (HERE / "deck-maths-s1-normal.html").write_text(unique_markers(out), encoding="utf8")
    print("s1 normal", len(out), "bytes,", len(cards), "cards,", len(FLASH), "flashcards,", len(QUIZ), "quiz")
    return cards


if __name__ == "__main__":
    write()
