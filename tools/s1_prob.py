"""9709 Paper 5 (S1) · Ch 3 Probability.
Built from the 2026-27 Cambridge 9709 syllabus (5.3) and Tuah's Maths Pure Statistics folder: the topical
past-paper book (109 Ch 3 questions) and his note titles (conditional probability, independent events,
tree diagrams). Every number checked in code."""
import pathlib
import engine
from fixids import unique_markers
from engine import card
from m1_mechanics import tg
import s1_diagrams as D

HERE = pathlib.Path(__file__).parent


def build():
    C = []
    C.append(card("cover", "Start", "Probability", "Cover", r"""
<p class="sec" style="margin:0">CAIE 9709 · AS Level · Paper 5 · Probability &amp; Statistics 1 · Ch 3</p>
<p class="cover-k">\(P(A \mid B)\)</p>
<h1>Probability</h1>
<p class="lede">Sample spaces, exclusive and independent events, tree diagrams with and without replacement, conditional probability (including "reverse" trees), Venn diagrams and probability by counting.</p>
<div class="stat"><div><b>8</b>idea cards</div><div><b>3</b>worked examples</div><div><b>5</b>practice Qs</div></div>
<p><a href="index.html">Open Revision Hub</a></p>
<div class="swipehint">Swipe or use the arrows · tap ☰ for contents</div>""", sec="Start"))

    C.append(card("focus", "Start", "What the exam asks", "Overview", r"""
<h2>Exam focus (from your topical book)</h2>
<p>Ch 3 has <b>109 questions</b> in your topical book (≈15%), but tree diagrams and "given that" also appear inside Ch 4 questions.</p>
<div class="tw"><table>
<tr><th>Comes up as</th><th>Typical marks</th></tr>
<tr><td class="k">Two bags / coin then bag / move a ball from A to B → tree</td><td>3–4</td></tr>
<tr><td class="k">"Find P(first event | second event)" from the tree</td><td>2–4</td></tr>
<tr><td class="k">Two dice / spinners → sample space → independence test</td><td>3–4</td></tr>
<tr><td class="k">Unknown \(x\) in a bag given a probability → solve</td><td>3</td></tr>
<tr><td class="k">Games that stop ("up to 3 throws")</td><td>2–3</td></tr>
</table></div>
<div class="note link"><b>Data science</b>Conditional probability and the reverse tree are Bayes' theorem: the maths behind spam filters, medical test accuracy and Naive Bayes classifiers.</div>""", sec="Start"))

    B = "Basics"
    C.append(card("space", B, "Sample spaces", "Concept", r"""
<h2>Equally likely outcomes</h2>
<div class="formula">\(P(A) = \dfrac{n(A)}{n(\text{all outcomes})}\)</div>
<p><b>Two dice:</b> draw the 6 × 6 grid (36 outcomes) and write the sum, product or difference in each cell. Then count.</p>
<p>P(sum = 7) \(= \frac{6}{36} = \frac{1}{6}\); P(at least one 6) \(= \frac{11}{36}\)</p>
<div class="note tip"><b>When to draw the grid</b>Any question with two dice, two spinners or two coins with scores. It also makes later "given that" parts quick: restrict to the cells where the condition holds.</div>""", sec=B))

    C.append(card("rules", B, "Exclusive and independent", "Concept", r"""
<h2>Two different ideas</h2>
<div class="def"><div class="lab">Mutually exclusive <i>can't both happen</i></div>
<p>\(P(A \cap B) = 0\), so \(P(A \cup B) = P(A) + P(B)\)</p></div>
<div class="def"><div class="lab">Independent <i>one doesn't affect the other</i></div>
<p>\(P(A \cap B) = P(A) \times P(B)\)</p></div>
<p>In general \(P(A \cup B) = P(A) + P(B) - P(A \cap B)\) (read it off a Venn diagram).</p>
<div class="note trap"><b>Exclusive ≠ independent</b>If \(P(A), P(B) > 0\) and they're exclusive, they <b>can't</b> be independent: \(P(A \cap B) = 0 \ne P(A)P(B)\).</div>
<div class="note tip"><b>Testing independence</b>Calculate all three numbers, state \(P(A)P(B) = \dots\) and compare with \(P(A \cap B)\), then conclude in words.</div>""", sec=B))

    C.append(card("venn", B, "Venn diagrams", "Concept", r"""
<h2>Fill from the middle out</h2>
<ol>
<li>Put \(P(A \cap B)\) (or the count) in the overlap first.</li>
<li>A only \(= P(A) - P(A \cap B)\); B only likewise.</li>
<li>Outside = \(1 -\) everything inside.</li>
</ol>
<p><b>Example:</b> \(P(A) = 0.4\), \(P(B) = 0.35\), \(P(A \cup B) = 0.61\) → overlap \(= 0.4 + 0.35 - 0.61 = 0.14\). Since \(0.4 \times 0.35 = 0.14\), A and B are independent.</p>
<div class="note tip"><b>Conditional from a Venn</b>\(P(A \mid B) = \dfrac{\text{overlap}}{\text{whole of } B}\)</div>""", sec=B))

    T = "Trees & conditional"
    C.append(card("tree", T, "Tree diagrams", "Concept", r"""
<h2>Multiply along, add between</h2>
""" + D.fig(D.tree([("R", "3/8"), ("W", "5/8")], [[("R", "2/7"), ("W", "5/7")], [("R", "3/7"), ("W", "4/7")]],
                   aria="tree for two balls without replacement"),
            "Two balls without replacement from 3 red, 5 white: the second-stage fractions change.") + r"""
<ul>
<li>Each set of branches from one point adds to 1.</li>
<li>P(both same colour) \(= \frac{3}{8} \cdot \frac{2}{7} + \frac{5}{8} \cdot \frac{4}{7} = \frac{26}{56} = \frac{13}{28}\)</li>
<li><b>With replacement:</b> second stage = first stage. <b>Without:</b> top and bottom both drop.</li>
</ul>
<div class="note trap"><b>Marks lost</b>Branches not labelled with outcomes and probabilities: a "draw the tree" question needs both.</div>""", sec=T))

    C.append(card("cond", T, "Conditional probability", "Concept", r"""
<h2>"Given that" shrinks the sample space</h2>
<div class="formula">\(P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}\)</div>
<p>Rearranged: \(P(A \cap B) = P(B)\,P(A \mid B)\) (that's what a tree branch does).</p>
<p><b>From the grid:</b> P(sum = 8 | at least one 6) \(= \dfrac{2}{11}\) (2 cells out of the 11 with a 6).</p>
<div class="note trap"><b>Which way round?</b>\(P(A \mid B)\): B has happened. Divide by \(P(B)\), the thing <b>after</b> "given that".</div>""", sec=T))

    C.append(card("reverse", T, "Reverse (Bayes) trees", "Concept", r"""
<h2>"Given the result, find the first stage"</h2>
<p>The tree goes cause → result. The question asks result → cause.</p>
<ol>
<li>Numerator: the <b>one</b> path with that cause and that result.</li>
<li>Denominator: <b>all</b> paths giving that result.</li>
</ol>
<div class="formula">\(P(\text{rain} \mid \text{late}) = \dfrac{P(\text{rain and late})}{P(\text{late})}\)</div>
<p>With P(rain) = 0.3, P(late | rain) = 0.4, P(late | dry) = 0.1: \(\dfrac{0.12}{0.12 + 0.07} = \dfrac{12}{19} = 0.632\)</p>
<div class="note tip"><b>Mark scheme pattern</b>M1 for a correct path product on top, M1 for a sum of paths underneath, A1 for the answer.</div>""", sec=T))

    C.append(card("games", T, "Games that stop", "Concept", r"""
<h2>"Up to three throws, stopping at a 6"</h2>
<p>List the ways the game can end: 6 on throw 1, or not-6 then 6, or not-6, not-6, 6.</p>
<p>P(gets a 6) \(= \frac{1}{6} + \frac{5}{6}\cdot\frac{1}{6} + \left(\frac{5}{6}\right)^2\frac{1}{6} = 1 - \left(\frac{5}{6}\right)^3 = \frac{91}{216}\)</p>
<div class="note tip"><b>Complement saves time</b>"At least one" = 1 − P(none). Here, P(no 6 in 3 throws) \(= \left(\frac{5}{6}\right)^3\).</div>
<div class="note link"><b>Link to Ch 4</b>"First success on the \(r\)th try" is the geometric distribution.</div>""", sec=T))

    C.append(card("count", T, "Probability by counting", "Concept", r"""
<h2>Using \(^nC_r\) for probabilities</h2>
<p>Choosing without replacement where order doesn't matter:</p>
<div class="formula">\(P = \dfrac{\text{ways to choose the wanted items}}{\text{ways to choose any items}}\)</div>
<p>3 from 6 green, 4 yellow; P(exactly 2 green) \(= \dfrac{^6C_2 \times {}^4C_1}{^{10}C_3} = \dfrac{60}{120} = \dfrac{1}{2}\)</p>
<p><b>Same answer by tree:</b> \(3 \times \frac{6}{10}\cdot\frac{5}{9}\cdot\frac{4}{8} = \frac{1}{2}\). The 3 counts the orders GGY, GYG, YGG.</p>
<div class="note trap"><b>Forgotten arrangements</b>A single path \(\frac{6}{10}\cdot\frac{5}{9}\cdot\frac{4}{8}\) is only one order. Multiply by the number of orders.</div>""", sec=T))

    W = "Worked examples"
    C.append(card("we1", W, "Example 1: unknown in a bag", "Worked example", r"""
<h2>Example 1 · Ball moved from A to B</h2>
<p><b>Q:</b> Box A has 5 red and 3 white balls. Box B has 4 red and \(x\) white balls. A ball is taken at random from A and put in B; then a ball is taken at random from B. P(both balls the same colour) \(= \frac{1}{2}\). Find \(x\).</p>
<ol class="steps">
<li>""" + tg("B1") + r""" After moving a red, B has 5 red, \(x\) white (total \(x + 5\)); after a white, 4 red, \(x + 1\) white (total \(x + 5\))</li>
<li>""" + tg("M1") + r""" P(RR) \(= \frac{5}{8}\cdot\frac{5}{x+5}\), P(WW) \(= \frac{3}{8}\cdot\frac{x+1}{x+5}\)</li>
<li>""" + tg("M1") + r""" \(\dfrac{25 + 3(x+1)}{8(x+5)} = \dfrac{1}{2}\)</li>
<li>""" + tg("A1") + r""" \(6x + 56 = 8x + 40 \Rightarrow x = 8\)</li>
</ol>
<div class="note tip"><b>Check</b>\(\frac{25 + 27}{8 \times 13} = \frac{52}{104} = \frac{1}{2}\) ✓</div>""", sec=W))

    C.append(card("we2", W, "Example 2: coin then bag", "Worked example", r"""
<h2>Example 2 · Reverse conditional</h2>
<p><b>Q:</b> A biased coin has P(head) \(= \frac{2}{5}\). A bag holds 3 red and 5 blue marbles. Head → take 1 marble; tail → take 2 marbles without replacement. (a) Find P(at least one red). (b) Find P(head | no red).</p>
""" + D.fig(D.tree([("H", "2/5"), ("T", "3/5")], [[("1 red", "3/8"), ("0 red", "5/8")], [("≥1 red", "36/56"), ("0 red", "20/56")]],
                   aria="tree: coin then marbles")) + r"""
<ol class="steps">
<li>""" + tg("M1") + r""" Head path: \(\frac{2}{5} \times \frac{3}{8} = \frac{3}{20}\)</li>
<li>""" + tg("M1") + r""" Tail path: \(\frac{3}{5}\left(1 - \frac{5}{8}\cdot\frac{4}{7}\right) = \frac{3}{5}\cdot\frac{36}{56} = \frac{27}{70}\)</li>
<li>""" + tg("A1") + r""" (a) \(\frac{3}{20} + \frac{27}{70} = \frac{15}{28}\ (0.536)\)</li>
<li>""" + tg("M1") + r""" (b) P(H and no red) \(= \frac{2}{5}\cdot\frac{5}{8} = \frac{1}{4}\); P(no red) \(= 1 - \frac{15}{28} = \frac{13}{28}\)</li>
<li>""" + tg("A1") + r""" \(P(H \mid \text{no red}) = \dfrac{1/4}{13/28} = \dfrac{7}{13}\ (0.538)\)</li>
</ol>""", sec=W))

    C.append(card("we3", W, "Example 3: independence test", "Worked example", r"""
<h2>Example 3 · Two dice</h2>
<p><b>Q:</b> Two fair dice are thrown. A: the sum is 7. B: at least one die shows 6. Are A and B independent? Are they exclusive?</p>
<ol class="steps">
<li>""" + tg("B1") + r""" From the 36-cell grid: \(P(A) = \frac{6}{36}\), \(P(B) = \frac{11}{36}\)</li>
<li>""" + tg("B1") + r""" \(A \cap B\) = (1, 6), (6, 1): \(P(A \cap B) = \frac{2}{36} = \frac{1}{18}\)</li>
<li>""" + tg("M1") + r""" \(P(A)P(B) = \frac{6}{36}\times\frac{11}{36} = \frac{11}{216} \ne \frac{1}{18}\)</li>
<li>""" + tg("A1") + r""" Not independent. Not exclusive either, since \(P(A \cap B) \ne 0\)</li>
</ol>
<div class="note trap"><b>Conclusion needed</b>Numbers without "so A and B are not independent" lose the A1.</div>""", sec=W))

    C.append(card("traps", "Mistakes", "Common mistakes", "Concept", r"""
<h2>Where Ch 3 marks are lost</h2>
<div class="note trap"><b>Replacement ignored</b>"Without replacement": both numerator and denominator drop on the second branch.</div>
<div class="note trap"><b>Conditional upside down</b>\(P(A \mid B)\) divides by \(P(B)\), the given event.</div>
<div class="note trap"><b>Missing paths</b>"Same colour" = RR + WW + …; list every path before adding.</div>
<div class="note trap"><b>Single order only</b>"Exactly 2 green out of 3": multiply one path by \(^3C_2 = 3\).</div>
<div class="note trap"><b>Assuming independence</b>Only multiply probabilities when the question says, or you've shown, the events are independent.</div>
<div class="note trap"><b>Exclusive vs independent</b>Exclusive: \(P(A \cap B) = 0\). Independent: \(P(A \cap B) = P(A)P(B)\).</div>""", sec="Mistakes"))

    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · Probability</h2>
<div class="pq"><div class="qh"><span>Q1 · Venn / independence</span><span class="mk">[3]</span></div>
<p class="qt">\(P(A) = 0.4\), \(P(B) = 0.35\), \(P(A \cup B) = 0.61\). Find \(P(A \cap B)\) and determine whether A and B are independent.</p>
<div class="ans"><b>Answer</b>\(P(A \cap B) = 0.4 + 0.35 - 0.61 = 0.14\). \(P(A)P(B) = 0.14\), equal, so independent.</div></div>
<div class="pq"><div class="qh"><span>Q2 · Without replacement</span><span class="mk">[3]</span></div>
<p class="qt">A bag has 6 green and 4 yellow sweets. Three are taken at random without replacement. Find P(exactly 2 green).</p>
<div class="ans"><b>Answer</b>\(\dfrac{^6C_2 \times {}^4C_1}{^{10}C_3} = \dfrac{60}{120} = \dfrac{1}{2}\).</div></div>
<div class="pq"><div class="qh"><span>Q3 · Game that stops</span><span class="mk">[4]</span></div>
<p class="qt">Ali throws a fair die up to 3 times, stopping when he gets a 6. (a) Find P(he gets a 6). (b) Given that he gets a 6, find P(it was on his first throw).</p>
<div class="ans"><b>Answer</b>(a) \(1 - \left(\frac{5}{6}\right)^3 = \frac{91}{216}\). (b) \(\dfrac{1/6}{91/216} = \dfrac{36}{91}\ (0.396)\).</div></div>
<div class="pq"><div class="qh"><span>Q4 · Reverse tree</span><span class="mk">[4]</span></div>
<p class="qt">On 30% of days it rains. P(Sara is late | rain) = 0.4 and P(late | no rain) = 0.1. (a) Find P(Sara is late). (b) Given she is late, find P(it rained).</p>
<div class="ans"><b>Answer</b>(a) \(0.3 \times 0.4 + 0.7 \times 0.1 = 0.19\). (b) \(\frac{0.12}{0.19} = \frac{12}{19} = 0.632\).</div></div>
<div class="pq"><div class="qh"><span>Q5 · Counting</span><span class="mk">[3]</span></div>
<p class="qt">4 people are chosen at random from 5 men and 4 women. Find P(more women than men).</p>
<div class="ans"><b>Answer</b>3W1M: \(^4C_3 \times {}^5C_1 = 20\); 4W: \(1\). \(P = \dfrac{21}{^9C_4} = \dfrac{21}{126} = \dfrac{1}{6}\).</div></div>""", sec="Practice"))

    C.append(card("sheet", "Summary", "Formula card", "Summary", r"""
<h2>Everything on one card</h2>
<div class="tw"><table>
<tr><th>Idea</th><th>Rule</th></tr>
<tr><td class="k">Equally likely</td><td>\(P(A) = \frac{n(A)}{n(S)}\)</td></tr>
<tr><td class="k">Union</td><td>\(P(A \cup B) = P(A) + P(B) - P(A \cap B)\)</td></tr>
<tr><td class="k">Exclusive</td><td>\(P(A \cap B) = 0\)</td></tr>
<tr><td class="k">Independent</td><td>\(P(A \cap B) = P(A)P(B)\)</td></tr>
<tr><td class="k">Conditional</td><td>\(P(A \mid B) = \frac{P(A \cap B)}{P(B)}\)</td></tr>
<tr><td class="k">Complement</td><td>P(at least one) = 1 − P(none)</td></tr>
<tr><td class="k">Trees</td><td>× along, + between paths</td></tr>
</table></div>
<div class="note tip"><b>Before you write a number</b>Replacement? Every path listed? Which event is "given"?</div>""", sec="Summary"))
    return C


FLASH = [
    ["Prob", "Condition for mutually exclusive events?", "P(A ∩ B) = 0: they can't both happen."],
    ["Prob", "Condition for independent events?", "P(A ∩ B) = P(A) × P(B)."],
    ["Prob", "Can exclusive events (non-zero probabilities) be independent?", "No. P(A ∩ B) = 0 but P(A)P(B) > 0."],
    ["Prob", "Formula for P(A | B)?", "P(A ∩ B) ÷ P(B)."],
    ["Prob", "P(A ∪ B) in general?", "P(A) + P(B) − P(A ∩ B)."],
    ["Prob", "Tree diagram rules?", "Multiply along a path; add between paths; branches from one point sum to 1."],
    ["Prob", "What changes without replacement?", "Second-stage numerator and denominator both drop by 1."],
    ["Prob", "How do you find P(cause | result) from a tree?", "One path (cause and result) ÷ sum of all paths giving the result."],
    ["Prob", "P(at least one 6 in 3 throws)?", "1 − (5/6)³ = 91/216."],
    ["Prob", "P(at least one 6) with two dice?", "11/36."],
    ["Prob", "P(exactly 2 green from 3, 6G 4Y, no replacement)?", "⁶C₂ × ⁴C₁ ÷ ¹⁰C₃ = 1/2."],
    ["Prob", "How do you show independence in an answer?", "Calculate P(A)P(B) and P(A ∩ B), compare, conclude in words."],
]

QUIZ = [
    {"s": "Prob", "q": "P(A) = 0.5, P(B) = 0.3, A and B independent. P(A ∪ B) = ?",
     "o": ["0.8", "0.65", "0.15", "0.35"], "c": 1, "e": "0.5 + 0.3 − 0.15 = 0.65."},
    {"s": "Prob", "q": "P(A ∩ B) = 0.12, P(B) = 0.4. P(A | B) = ?",
     "o": ["0.048", "0.3", "0.28", "0.52"], "c": 1, "e": "0.12 ÷ 0.4 = 0.3."},
    {"s": "Prob", "q": "Two balls without replacement from 4 red, 2 blue. P(both red) = ?",
     "o": ["4/9", "2/5", "1/3", "2/3"], "c": 1, "e": "4/6 × 3/5 = 12/30 = 2/5."},
    {"s": "Prob", "q": "Two fair dice. P(sum = 8 | at least one 6) = ?",
     "o": ["5/36", "2/11", "1/6", "2/36"], "c": 1, "e": "Of the 11 outcomes with a 6, (2,6) and (6,2) sum to 8: 2/11."},
    {"s": "Prob", "q": "P(A) = 0.3, P(B) = 0.5, A and B exclusive. P(A ∩ B) = ?",
     "o": ["0.15", "0", "0.8", "0.2"], "c": 1, "e": "Exclusive means they can't both happen."},
    {"s": "Prob", "q": "Test: P(pos | ill) = 0.9, P(pos | well) = 0.05, P(ill) = 0.02. P(ill | pos) ≈ ?",
     "o": ["0.9", "0.269", "0.018", "0.5"], "c": 1,
     "e": "0.018 ÷ (0.018 + 0.049) = 0.269. The reverse probability is far smaller than 0.9 because illness is rare."},
]


def write():
    meta = {"title": "Probability Deck", "short": "S1 Probability", "bar": "Statistics · Probability",
            "code": "9709 · Paper 5 · S1", "key": "deck-9709-s1-prob"}
    cards = build()
    out = engine.render(meta, cards, FLASH, QUIZ, math=True).replace("<b>Paper 1 quiz</b>", "<b>Probability quiz</b>")
    (HERE / "deck-maths-s1-prob.html").write_text(unique_markers(out), encoding="utf8")
    print("s1 prob", len(out), "bytes,", len(cards), "cards,", len(FLASH), "flashcards,", len(QUIZ), "quiz")
    return cards


if __name__ == "__main__":
    write()
