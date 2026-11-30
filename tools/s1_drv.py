"""9709 Paper 5 (S1) · Ch 4 Discrete random variables (incl. binomial and geometric).
Built from the 2026-27 Cambridge 9709 syllabus (5.4) and Tuah's Maths Pure Statistics folder: the topical
past-paper book (161 Ch 4 questions) and the Ch 1-4 practice set. Every number checked in code."""
import pathlib
import engine
from fixids import unique_markers
from engine import card
from m1_mechanics import tg

HERE = pathlib.Path(__file__).parent


def build():
    C = []
    C.append(card("cover", "Start", "Discrete random variables", "Cover", r"""
<p class="sec" style="margin:0">CAIE 9709 · AS Level · Paper 5 · Probability &amp; Statistics 1 · Ch 4</p>
<p class="cover-k">\(\mathrm{E}(X)\)</p>
<h1>Discrete random variables</h1>
<p class="lede">Probability distribution tables, \(\mathrm{E}(X)\) and \(\mathrm{Var}(X)\), the binomial distribution \(\mathrm{B}(n, p)\) and the geometric distribution \(\mathrm{Geo}(p)\): when each applies and how to use them.</p>
<div class="stat"><div><b>7</b>idea cards</div><div><b>3</b>worked examples</div><div><b>5</b>practice Qs</div></div>
<p><a href="index.html">Open Revision Hub</a></p>
<div class="swipehint">Swipe or use the arrows · tap ☰ for contents</div>""", sec="Start"))

    C.append(card("focus", "Start", "What the exam asks", "Overview", r"""
<h2>Exam focus (from your topical book)</h2>
<p>Ch 4 has <b>161 questions</b> in your topical book (≈22%). Expect at least one table question and one binomial/geometric question every paper.</p>
<div class="tw"><table>
<tr><th>Comes up as</th><th>Typical marks</th></tr>
<tr><td class="k">"Draw up the probability distribution table" (dice, coins, selections)</td><td>3–4</td></tr>
<tr><td class="k">\(\mathrm{E}(X)\), \(\mathrm{Var}(X)\), table with unknowns \(p, q\)</td><td>3–4</td></tr>
<tr><td class="k">Binomial "at least / fewer than", find \(n\)</td><td>3–4</td></tr>
<tr><td class="k">Geometric "first time on the 5th day"</td><td>1–3</td></tr>
<tr><td class="k">Binomial then normal approximation (links to Ch 5)</td><td>5</td></tr>
</table></div>
<div class="note link"><b>Data science</b>\(\mathrm{E}(X)\) is the long-run average a model predicts; the binomial models click-through rates and A/B tests.</div>""", sec="Start"))

    T = "Tables"
    C.append(card("table", T, "Probability distribution tables", "Concept", r"""
<h2>List every value, then every probability</h2>
<ol>
<li>Write all possible values of \(X\) in the top row (check the smallest and largest).</li>
<li>Find each \(P(X = x)\) with a sample space, tree or \(^nC_r\).</li>
<li>Check \(\Sigma P(X = x) = 1\).</li>
</ol>
<div class="note tip"><b>Marks</b>Typically B1 for the correct values of \(x\), B1 for one or two correct probabilities, B1 for the rest (FT so they sum to 1). Fractions are safest.</div>
<div class="note trap"><b>Missed value</b>Two dice "larger score": \(X\) can be 1 (both 1s). Selections: can \(X = 0\)? Check the extremes.</div>""", sec=T))

    C.append(card("ev", T, "E(X) and Var(X)", "Concept", r"""
<h2>Formulas (in MF19)</h2>
<div class="formula">\(\mathrm{E}(X) = \Sigma x\,p\)</div>
<div class="formula">\(\mathrm{Var}(X) = \Sigma x^2 p - [\mathrm{E}(X)]^2\)</div>
<p><b>Example:</b> \(x\): 1, 2, 3, 4 with \(p\): 0.1, 0.3, 0.3, 0.3</p>
<p>\(\mathrm{E}(X) = 0.1 + 0.6 + 0.9 + 1.2 = 2.8\)</p>
<p>\(\Sigma x^2p = 0.1 + 1.2 + 2.7 + 4.8 = 8.8\), so \(\mathrm{Var}(X) = 8.8 - 7.84 = 0.96\)</p>
<div class="note trap"><b>Trap</b>Subtract \([\mathrm{E}(X)]^2\) once, at the end. And \(\Sigma x^2 p\) squares \(x\), not \(p\).</div>""", sec=T))

    C.append(card("unk", T, "Unknowns in a table", "Concept", r"""
<h2>Two unknowns → two equations</h2>
<ul>
<li>\(\Sigma p = 1\)</li>
<li>\(\Sigma x p = \mathrm{E}(X)\) (if given), or a relation like \(P(X = 2) = 2P(X = 1)\)</li>
</ul>
<p>Table: \(p\)'s 0.1, \(p\), \(q\), 0.3 for \(x = 1, 2, 3, 4\), \(\mathrm{E}(X) = 2.8\):</p>
<p>\(p + q = 0.6\) and \(0.1 + 2p + 3q + 1.2 = 2.8 \Rightarrow 2p + 3q = 1.5\)</p>
<p>\(\Rightarrow q = 0.3,\ p = 0.3\)</p>""", sec=T))

    BI = "Binomial"
    C.append(card("bin", BI, "The binomial distribution", "Concept", r"""
<h2>\(X \sim \mathrm{B}(n, p)\): number of successes in \(n\) trials</h2>
<div class="def"><div class="lab">Conditions (state them in context)</div>
<p>Fixed number \(n\) of trials · two outcomes · constant \(p\) · trials independent</p></div>
<div class="formula">\(P(X = r) = {}^nC_r\, p^r (1-p)^{n-r}\)</div>
<div class="formula">\(\mathrm{E}(X) = np, \qquad \mathrm{Var}(X) = np(1-p)\)</div>
<div class="note link"><b>Why \(^nC_r\)?</b>It counts the orders: 3 successes in 5 trials can happen in \(^5C_3 = 10\) different orders, each with probability \(p^3q^2\).</div>""", sec=BI))

    C.append(card("ineq", BI, "Inequalities: at least, fewer than", "Concept", r"""
<h2>Translate the words carefully (discrete!)</h2>
<div class="tw"><table>
<tr><th>Words</th><th>Means</th><th>Calculate</th></tr>
<tr><td class="k">fewer than 3</td><td>\(X \le 2\)</td><td>P(0) + P(1) + P(2)</td></tr>
<tr><td class="k">at most 3</td><td>\(X \le 3\)</td><td>P(0) + … + P(3)</td></tr>
<tr><td class="k">more than 3</td><td>\(X \ge 4\)</td><td>1 − P(\(X \le 3\))</td></tr>
<tr><td class="k">at least 3</td><td>\(X \ge 3\)</td><td>1 − P(\(X \le 2\))</td></tr>
</table></div>
<div class="note trap"><b>The #1 error</b>\(P(X < 3)\) includes 0, 1, 2 only. Write the inequality as \(X \le\) or \(X \ge\) before you calculate.</div>
<div class="note tip"><b>Find \(n\)</b>"P(at least one) > 0.95" → \(1 - q^n > 0.95\) → \(q^n < 0.05\) → logs, then round <b>up</b>.</div>""", sec=BI))

    G = "Geometric"
    C.append(card("geo", G, "The geometric distribution", "Concept", r"""
<h2>\(X \sim \mathrm{Geo}(p)\): trials up to and including the first success</h2>
<div class="def"><div class="lab">Conditions</div>
<p>Repeated independent trials · two outcomes · constant \(p\) · <b>no fixed number</b> of trials</p></div>
<div class="formula">\(P(X = r) = (1-p)^{r-1}\, p, \quad r = 1, 2, 3, \dots\)</div>
<div class="tw"><table>
<tr><td class="k">\(P(X > r)\)</td><td>\((1-p)^r\) (first \(r\) all fail)</td></tr>
<tr><td class="k">\(P(X \le r)\)</td><td>\(1 - (1-p)^r\)</td></tr>
<tr><td class="k">\(\mathrm{E}(X)\)</td><td>\(\dfrac{1}{p}\)</td></tr>
</table></div>
<div class="note trap"><b>Off by one</b>\(P(X \ge 4) = P(X > 3) = q^3\), not \(q^4\).</div>""", sec=G))

    C.append(card("which", G, "Binomial or geometric?", "Concept", r"""
<h2>Read what is being counted</h2>
<div class="tw"><table>
<tr><th></th><th>Binomial</th><th>Geometric</th></tr>
<tr><td class="k">Number of trials</td><td>fixed, \(n\)</td><td>not fixed</td></tr>
<tr><td class="k">\(X\) counts</td><td>successes</td><td>trials until 1st success</td></tr>
<tr><td class="k">Values</td><td>0, 1, …, \(n\)</td><td>1, 2, 3, …</td></tr>
<tr><td class="k">Key words</td><td>"in 10 days", "out of 20"</td><td>"for the first time", "until"</td></tr>
</table></div>
<p><b>Second success on the 5th day</b> is neither: exactly 1 success in the first 4 (binomial) <b>then</b> a success: \(^4C_1\,p\,q^3 \times p\).</p>""", sec=G))

    W = "Worked examples"
    C.append(card("we1", W, "Example 1: three biased coins", "Worked example", r"""
<h2>Example 1 · Table, E(X), Var(X)</h2>
<p><b>Q:</b> Three coins have P(head) \(= \frac{1}{2}, \frac{1}{3}, \frac{1}{4}\). All are thrown; \(X\) = number of heads. (a) Draw up the distribution table. (b) Find \(\mathrm{E}(X)\) and \(\mathrm{Var}(X)\).</p>
<ol class="steps">
<li>""" + tg("B1") + r""" Values 0, 1, 2, 3. \(P(0) = \frac{1}{2}\cdot\frac{2}{3}\cdot\frac{3}{4} = \frac{1}{4}\), \(P(3) = \frac{1}{2}\cdot\frac{1}{3}\cdot\frac{1}{4} = \frac{1}{24}\)</li>
<li>""" + tg("M1") + r""" \(P(1) = \frac{1}{2}\cdot\frac{2}{3}\cdot\frac{3}{4} + \frac{1}{2}\cdot\frac{1}{3}\cdot\frac{3}{4} + \frac{1}{2}\cdot\frac{2}{3}\cdot\frac{1}{4} = \frac{6 + 3 + 2}{24} = \frac{11}{24}\)</li>
<li>""" + tg("B1") + r""" \(P(2) = 1 - \frac{6}{24} - \frac{11}{24} - \frac{1}{24} = \frac{6}{24} = \frac{1}{4}\)</li>
<li>""" + tg("M1") + r""" (b) \(\mathrm{E}(X) = \frac{11}{24} + \frac{12}{24} + \frac{3}{24} = \frac{26}{24} = \frac{13}{12}\)</li>
<li>""" + tg("M1") + r""" \(\Sigma x^2p = \frac{11 + 24 + 9}{24} = \frac{44}{24}\); \(\mathrm{Var}(X) = \frac{44}{24} - \left(\frac{13}{12}\right)^2\)</li>
<li>""" + tg("A1") + r""" \(\mathrm{Var}(X) = \frac{95}{144} = 0.660\)</li>
</ol>
<div class="note link"><b>Check</b>Not binomial (different \(p\)'s), but \(\mathrm{E}(X) = \frac{1}{2} + \frac{1}{3} + \frac{1}{4} = \frac{13}{12}\) ✓</div>""", sec=W))

    C.append(card("we2", W, "Example 2: binomial", "Worked example", r"""
<h2>Example 2 · At least, and find \(n\)</h2>
<p><b>Q:</b> 8% of bulbs are faulty, independently. (a) In a box of 15, find P(at least 2 faulty). (b) Find the smallest \(n\) so that P(at least one faulty in \(n\)) > 0.95.</p>
<ol class="steps">
<li>""" + tg("B1") + r""" \(X\) = number faulty in 15; \(X \sim \mathrm{B}(15, 0.08)\)</li>
<li>""" + tg("M1") + r""" \(P(X \ge 2) = 1 - P(0) - P(1) = 1 - 0.92^{15} - 15(0.08)(0.92)^{14}\)</li>
<li>""" + tg("A1") + r""" \(= 1 - 0.2863 - 0.3734 = 0.340\)</li>
<li>""" + tg("M1") + r""" (b) \(1 - 0.92^n > 0.95 \Rightarrow 0.92^n < 0.05\)</li>
<li>""" + tg("M1") + r""" \(n > \dfrac{\ln 0.05}{\ln 0.92} = 35.9\)</li>
<li>""" + tg("A1") + r""" \(n = 36\)</li>
</ol>
<div class="note trap"><b>Inequality flip</b>Dividing by \(\ln 0.92 < 0\) flips the sign. Trial-and-improvement is fine too: \(0.92^{35} = 0.0540\), \(0.92^{36} = 0.0497\).</div>""", sec=W))

    C.append(card("we3", W, "Example 3: geometric", "Worked example", r"""
<h2>Example 3 · First success</h2>
<p><b>Q:</b> Mei scores a penalty with probability 0.35 each attempt, independently. Find (a) P(first score on her 4th attempt), (b) P(she needs more than 5 attempts), (c) the expected number of attempts to her first score.</p>
<ol class="steps">
<li>""" + tg("B1") + r""" \(X\) = attempts up to first score; \(X \sim \mathrm{Geo}(0.35)\)</li>
<li>""" + tg("M1", "A1") + r""" (a) \(0.65^3 \times 0.35 = 0.0961\)</li>
<li>""" + tg("M1", "A1") + r""" (b) \(P(X > 5) = 0.65^5 = 0.116\)</li>
<li>""" + tg("B1") + r""" (c) \(\mathrm{E}(X) = \frac{1}{0.35} = 2.86\)</li>
</ol>""", sec=W))

    C.append(card("traps", "Mistakes", "Common mistakes", "Concept", r"""
<h2>Where Ch 4 marks are lost</h2>
<div class="note trap"><b>\(<\) vs \(\le\)</b>"Fewer than 3" is \(X \le 2\). Write the inequality first.</div>
<div class="note trap"><b>Probabilities don't sum to 1</b>Always check your table.</div>
<div class="note trap"><b>Var formula</b>\(\Sigma x^2 p - \mu^2\), not \(\Sigma (xp)^2\), and not \(\Sigma x^2p - \mu\).</div>
<div class="note trap"><b>Geometric off by one</b>\(P(X > r) = q^r\); \(P(X \ge r) = q^{r-1}\).</div>
<div class="note trap"><b>Wrong model</b>Different \(p\) on each trial, or no fixed \(n\), is not binomial.</div>
<div class="note trap"><b>Rounding \(n\) down</b>"Smallest \(n\)" with \(n > 35.9\) is 36.</div>""", sec="Mistakes"))

    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · Discrete random variables</h2>
<div class="pq"><div class="qh"><span>Q1 · Unknowns</span><span class="mk">[4]</span></div>
<p class="qt">\(X\) takes values 1, 2, 3, 4 with probabilities 0.1, \(p\), \(q\), 0.3. \(\mathrm{E}(X) = 2.8\). Find \(p\), \(q\) and \(\mathrm{Var}(X)\).</p>
<div class="ans"><b>Answer</b>\(p + q = 0.6\), \(2p + 3q = 1.5\) → \(p = q = 0.3\). \(\mathrm{Var}(X) = 8.8 - 2.8^2 = 0.96\).</div></div>
<div class="pq"><div class="qh"><span>Q2 · Build a table</span><span class="mk">[4]</span></div>
<p class="qt">A fair 4-sided die (1–4) is thrown twice. \(X\) is the larger score (or the common score if equal). Find the distribution of \(X\) and \(\mathrm{E}(X)\).</p>
<div class="ans"><b>Answer</b>\(P(X = k) = \frac{2k-1}{16}\): \(\frac{1}{16}, \frac{3}{16}, \frac{5}{16}, \frac{7}{16}\). \(\mathrm{E}(X) = \frac{1 + 6 + 15 + 28}{16} = \frac{25}{8}\).</div></div>
<div class="pq"><div class="qh"><span>Q3 · Binomial</span><span class="mk">[4]</span></div>
<p class="qt">\(X \sim \mathrm{B}(12, 0.25)\). Find (a) \(P(X = 3)\), (b) \(P(X > 2)\), (c) \(\mathrm{E}(X)\) and \(\mathrm{Var}(X)\).</p>
<div class="ans"><b>Answer</b>(a) \(^{12}C_3(0.25)^3(0.75)^9 = 0.258\). (b) \(1 - P(X \le 2) = 0.609\). (c) 3 and 2.25.</div></div>
<div class="pq"><div class="qh"><span>Q4 · Geometric</span><span class="mk">[3]</span></div>
<p class="qt">\(X \sim \mathrm{Geo}(0.2)\). Find (a) \(P(X \le 4)\), (b) \(P(X \ge 3)\).</p>
<div class="ans"><b>Answer</b>(a) \(1 - 0.8^4 = 0.590\). (b) \(P(X > 2) = 0.8^2 = 0.64\).</div></div>
<div class="pq"><div class="qh"><span>Q5 · Find n</span><span class="mk">[3]</span></div>
<p class="qt">Each seed germinates with probability 0.15, independently. Find the least number of seeds needed for P(at least one germinates) > 0.9.</p>
<div class="ans"><b>Answer</b>\(0.85^n < 0.1\) → \(n > \frac{\ln 0.1}{\ln 0.85} = 14.2\) → \(n = 15\).</div></div>""", sec="Practice"))

    C.append(card("sheet", "Summary", "Formula card", "Summary", r"""
<h2>Everything on one card</h2>
<div class="tw"><table>
<tr><th>Model</th><th>P(X = r)</th><th>E(X)</th><th>Var(X)</th></tr>
<tr><td class="k">Any table</td><td>from table</td><td>\(\Sigma xp\)</td><td>\(\Sigma x^2p - \mu^2\)</td></tr>
<tr><td class="k">\(\mathrm{B}(n, p)\)</td><td>\(^nC_r p^r q^{n-r}\)</td><td>\(np\)</td><td>\(npq\)</td></tr>
<tr><td class="k">\(\mathrm{Geo}(p)\)</td><td>\(q^{r-1}p\)</td><td>\(\frac{1}{p}\)</td><td>not required</td></tr>
</table></div>
<p>Geometric shortcuts: \(P(X > r) = q^r\), \(P(X \le r) = 1 - q^r\).</p>
<div class="note tip"><b>Every answer starts with</b>"Let \(X\) = …, \(X \sim \mathrm{B}(15, 0.08)\)" then the probability statement, e.g. \(P(X \ge 2)\). That line often earns a mark by itself.</div>""", sec="Summary"))
    return C


FLASH = [
    ["DRV", "Formula for E(X)?", "Σ x P(X = x)."],
    ["DRV", "Formula for Var(X)?", "Σ x² P(X = x) − [E(X)]²."],
    ["DRV", "Four conditions for a binomial model?", "Fixed n trials, two outcomes, constant p, independent trials."],
    ["DRV", "Binomial P(X = r)?", "ⁿCᵣ pʳ (1 − p)ⁿ⁻ʳ."],
    ["DRV", "Mean and variance of B(n, p)?", "np and np(1 − p)."],
    ["DRV", "'Fewer than 4' as an inequality?", "X ≤ 3."],
    ["DRV", "'At least 4' as a calculation?", "1 − P(X ≤ 3)."],
    ["DRV", "Geometric P(X = r)?", "(1 − p)ʳ⁻¹ p."],
    ["DRV", "Geometric P(X > r)?", "(1 − p)ʳ: the first r trials all fail."],
    ["DRV", "Mean of Geo(p)?", "1/p."],
    ["DRV", "Binomial or geometric: 'first success on day 5'?", "Geometric: P = q⁴p."],
    ["DRV", "How do you find the least n for P(at least one) > k?", "1 − qⁿ > k → qⁿ < 1 − k → logs, round up."],
    ["DRV", "What does every table need?", "All values of x, probabilities that sum to 1."],
]

QUIZ = [
    {"s": "DRV", "q": "X ~ B(10, 0.3). Var(X) = ?",
     "o": ["3", "2.1", "0.21", "7"], "c": 1, "e": "npq = 10 × 0.3 × 0.7 = 2.1."},
    {"s": "DRV", "q": "X ~ B(8, 0.4). 'Fewer than 2' means…",
     "o": ["P(X ≤ 2)", "P(X ≤ 1)", "P(X < 1)", "1 − P(X ≤ 2)"], "c": 1, "e": "Fewer than 2 = 0 or 1 = X ≤ 1."},
    {"s": "DRV", "q": "X ~ Geo(0.25). P(X = 3) = ?",
     "o": ["0.0156", "0.141", "0.25", "0.422"], "c": 1, "e": "0.75² × 0.25 = 0.140625."},
    {"s": "DRV", "q": "X ~ Geo(0.4). E(X) = ?",
     "o": ["0.4", "2.5", "1.5", "0.6"], "c": 1, "e": "1/p = 2.5."},
    {"s": "DRV", "q": "E(X) = 2, Σx²p = 5. Var(X) = ?",
     "o": ["3", "1", "4", "9"], "c": 1, "e": "5 − 2² = 1."},
    {"s": "DRV", "q": "Which is NOT binomial?",
     "o": ["Heads in 20 coin tosses", "Throws until the first six", "Defective items in a sample of 50", "Correct guesses on 10 MCQs"], "c": 1,
     "e": "No fixed number of trials: that's geometric."},
]


def write():
    meta = {"title": "Discrete Random Variables Deck", "short": "S1 DRV", "bar": "Statistics · Discrete random variables",
            "code": "9709 · Paper 5 · S1", "key": "deck-9709-s1-drv"}
    cards = build()
    out = engine.render(meta, cards, FLASH, QUIZ, math=True).replace("<b>Paper 1 quiz</b>", "<b>DRV quiz</b>")
    (HERE / "deck-maths-s1-drv.html").write_text(unique_markers(out), encoding="utf8")
    print("s1 drv", len(out), "bytes,", len(cards), "cards,", len(FLASH), "flashcards,", len(QUIZ), "quiz")
    return cards


if __name__ == "__main__":
    write()
