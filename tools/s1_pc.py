"""9709 Paper 5 (S1) · Permutations and combinations.
Built from the Cambridge 9709 syllabus and the past-paper styles Tuah practised (marbles, committees,
JEWELLERY/TOADSTOOL-type words, seating). Every number checked in code."""
import pathlib
import engine
from fixids import unique_markers
from engine import card
from m1_mechanics import tg

HERE = pathlib.Path(__file__).parent


def build():
    C = []
    C.append(card("cover", "Start", "Permutations & combinations", "Cover", r"""
<p class="sec" style="margin:0">CAIE 9709 · AS Level · Paper 5 · Probability &amp; Statistics 1</p>
<p class="cover-k">\(^nC_r\)</p>
<h1>Permutations &amp; combinations</h1>
<p class="lede">Counting arrangements and selections: repeated letters, together / not together, restricted positions, committees, "at least", splitting into groups, and probability by counting.</p>
<div class="stat"><div><b>11</b>idea cards</div><div><b>3</b>worked examples</div><div><b>8</b>practice Qs</div></div>
<p><a href="index.html">Open Revision Hub</a></p>
<div class="swipehint">Swipe or use the arrows · tap ☰ for contents</div>""", sec="Start"))

    C.append(card("decide", "Start", "Arrange or select?", "Overview", r"""
<h2>First question: does order matter?</h2>
<div class="tw"><table>
<tr><th></th><th>Arrangement (permutation)</th><th>Selection (combination)</th></tr>
<tr><td class="k">Order matters?</td><td>Yes: ABC ≠ CBA</td><td>No: {A, B, C} = {C, B, A}</td></tr>
<tr><td class="k">Key words</td><td>arrange, in a line, order, seating, numbers, codes, words</td><td>select, choose, committee, team, group, hand of cards</td></tr>
<tr><td class="k">Tools</td><td>\(n!\), \(^nP_r\), ÷ repeats</td><td>\(^nC_r\) only, <b>no factorials on the end</b></td></tr>
</table></div>
<div class="note trap"><b>The #1 error</b>Multiplying a <b>selection</b> by \(r!\). "How many selections of 5 marbles…" never has \(\times 4!\) in it.</div>
<div class="note link"><b>Data science</b>Counting is how you size a search space: how many feature subsets (\(2^n\)), how many ways to split data into train/test groups, how likely a pattern is by pure chance.</div>""", sec="Start"))

    A = "Arrangements"
    C.append(card("fact", A, "n! and ⁿPᵣ", "Concept", r"""
<h2>Arranging distinct objects</h2>
<div class="def"><div class="lab">All \(n\) distinct objects in a line</div>
<p>\(n! = n \times (n-1) \times \dots \times 2 \times 1\)</p></div>
<div class="def"><div class="lab">\(r\) of \(n\) distinct objects in a line</div>
<p>\(^nP_r = \dfrac{n!}{(n-r)!}\)</p></div>
<p><b>Why:</b> fill the positions one at a time. 1st place: \(n\) choices, 2nd: \(n-1\), …</p>
<p><b>Example:</b> 3-letter codes from A–F, no repeats: \(^6P_3 = 6 \times 5 \times 4 = 120\).</p>
<div class="note tip"><b>Box method</b>Draw a box per position and write the number of choices in each. Restricted boxes first.</div>""", sec=A))

    C.append(card("rep", A, "Repeated letters", "Concept", r"""
<h2>Identical objects: divide by the repeats</h2>
<div class="formula">\(\dfrac{n!}{p!\,q!\,r!\dots}\) where \(p, q, r\) are the counts of each repeated letter</div>
<p><b>Example:</b> PARALLEL has 8 letters: A×2, L×3.</p>
<p>\(\dfrac{8!}{2!\,3!} = \dfrac{40320}{12} = 3360\)</p>
<p><b>Why divide:</b> swapping the two As gives the same word, so \(8!\) counts every word \(2! \times 3!\) times.</p>
<div class="note trap"><b>Trap</b>Recount the repeats <b>after</b> any restriction. If an E is fixed at each end of REFERENCE, the middle 7 letters are R×2, E×2, F, N, C.</div>""", sec=A))

    C.append(card("together", A, "Together: the block method", "Concept", r"""
<h2>"Must be together" → glue them into one block</h2>
<ol>
<li>Treat the group as <b>one item</b>.</li>
<li>Arrange the block with the other items.</li>
<li>Multiply by the ways to arrange <b>inside</b> the block.</li>
</ol>
<p><b>Example:</b> 7 people in a line; Ali, Bo and Cy must stand together.</p>
<p>Block + 4 others = 5 items: \(5!\). Inside the block: \(3!\).</p>
<p>\(5! \times 3! = 120 \times 6 = 720\)</p>
<div class="note trap"><b>Identical letters in the block</b>LLL glued together can only be arranged 1 way inside, so don't multiply by \(3!\).</div>""", sec=A))

    C.append(card("apart", A, "Not together: the gap method", "Concept", r"""
<h2>"Not next to each other" → put them in the gaps</h2>
<ol>
<li>Arrange the <b>other</b> items first.</li>
<li>Count the gaps: \(k\) items make \(k + 1\) gaps (including both ends).</li>
<li>Choose gaps for the separated items: \(^{k+1}P_r\) if they're different, \(^{k+1}C_r\) if identical.</li>
</ol>
<p class="sec">_ X _ X _ X _ ← 3 items, 4 gaps</p>
<div class="def"><div class="lab">Shortcut for exactly two items</div>
<p>Not together = Total − Together</p></div>
<div class="note trap"><b>"Not all together" ≠ "none together"</b>For three Ts, "not all three together" = Total − (all three together). "No two Ts together" needs the gap method. Read the wording twice.</div>""", sec=A))

    C.append(card("pos", A, "Fixed positions and ends", "Concept", r"""
<h2>Restricted positions: fill those first</h2>
<p><b>Example:</b> 4-digit numbers from 1–7, no repeats, that are <b>even and greater than 5000</b>.</p>
<p>First digit ∈ {5, 6, 7}, last digit ∈ {2, 4, 6}. They clash on 6, so split into cases:</p>
<div class="tw"><table>
<tr><th>First digit</th><th>Last digit</th><th>Middle two</th><th>Total</th></tr>
<tr><td>5 or 7</td><td>3 choices</td><td>\(^5P_2 = 20\)</td><td>\(2 \times 3 \times 20 = 120\)</td></tr>
<tr><td>6</td><td>2 choices (2, 4)</td><td>\(^5P_2 = 20\)</td><td>\(1 \times 2 \times 20 = 40\)</td></tr>
</table></div>
<p>Total \(= 160\)</p>
<div class="note tip"><b>Rule</b>When two restrictions share an item, split into cases on the shared item.</div>""", sec=A))

    C.append(card("rows", A, "Seating in rows", "Concept", r"""
<h2>Two rows: place the restricted people first</h2>
<p>The syllabus includes seating in two or more rows (not circles). Treat every seat as a distinct position.</p>
<p><b>Example:</b> 8 people, front row of 4 and back row of 4.</p>
<div class="tw"><table>
<tr><th>Restriction</th><th>Count</th></tr>
<tr><td class="k">None</td><td>\(8! = 40\,320\)</td></tr>
<tr><td class="k">Ali and Bo both in the front row</td><td>\(^4P_2 \times 6! = 12 \times 720 = 8640\)</td></tr>
<tr><td class="k">Ali and Bo in the same row</td><td>\(2 \times {}^4P_2 \times 6! = 17\,280\)</td></tr>
<tr><td class="k">Ali and Bo next to each other in a row</td><td>2 rows × 3 adjacent pairs × 2 orders × \(6!\) \(= 8640\)</td></tr>
</table></div>
<p>P(same row) \(= \frac{17\,280}{40\,320} = \frac{3}{7}\). Check: once Ali sits, 3 of the 7 remaining seats are in his row ✓</p>
<div class="note trap"><b>Adjacent means same row</b>Unless the question says so, front and back seats are not "next to" each other.</div>""", sec=A))

    S = "Selections"
    C.append(card("ncr", S, "ⁿCᵣ and committees", "Concept", r"""
<h2>Choosing without order</h2>
<div class="formula">\(^nC_r = \dfrac{n!}{r!\,(n-r)!}\)</div>
<p><b>Two-group selections:</b> choose from each group separately and <b>multiply</b>.</p>
<p>Committee of 2 men and 3 women from 6 men and 8 women:</p>
<p>\(^6C_2 \times {}^8C_3 = 15 \times 56 = 840\)</p>
<div class="note tip"><b>Symmetry</b>\(^nC_r = {}^nC_{n-r}\). Choosing 3 to sit on the committee = choosing 5 to leave out.</div>""", sec=S))

    C.append(card("named", S, "Named people in or out", "Concept", r"""
<h2>"Must include" / "must not include" a named person</h2>
<ul>
<li><b>Must include X:</b> put X on, choose the rest from the others: \(^{n-1}C_{r-1}\).</li>
<li><b>Must not include X:</b> remove X: \(^{n-1}C_r\).</li>
<li><b>X and Y refuse to serve together:</b> Total − (both on).</li>
<li><b>Exactly one of X, Y:</b> \(2 \times {}^{n-2}C_{r-1}\).</li>
</ul>
<p><b>Example:</b> committee of 5 from 14 people; exactly one of Mr and Mrs Lan.</p>
<p>\(2 \times {}^{12}C_4 = 2 \times 495 = 990\)</p>""", sec=S))

    C.append(card("atleast", S, "At least / at most", "Concept", r"""
<h2>"At least" → list every case, then add</h2>
<p>Write the cases out <b>before</b> calculating. Check each one is possible.</p>
<p><b>Example (MJ21 P51 Q1):</b> 5 marbles from 8 red and 4 blue, at least 4 of the same colour.</p>
<div class="tw"><table>
<tr><th>Case</th><th>Ways</th></tr>
<tr><td>4R 1B</td><td>\(^8C_4 \times {}^4C_1 = 280\)</td></tr>
<tr><td>5R</td><td>\(^8C_5 = 56\)</td></tr>
<tr><td>4B 1R</td><td>\(^4C_4 \times {}^8C_1 = 8\)</td></tr>
<tr><td>5B</td><td>impossible (only 4 blue)</td></tr>
</table></div>
<p>Total \(= 344\)</p>
<div class="note tip"><b>Complement</b>If there are many cases, use Total − (the cases you don't want). "At least one woman" = Total − all men.</div>""", sec=S))

    C.append(card("groups", S, "Splitting into groups", "Concept", r"""
<h2>Dividing people into groups</h2>
<p><b>Different sizes:</b> choose the first group, the rest form the other.</p>
<p>9 people into a group of 5 and a group of 4: \(^9C_5 = 126\)</p>
<p><b>Equal sizes, unlabelled:</b> divide by the number of ways to order the equal groups.</p>
<p>9 people into three groups of 3: \(\dfrac{^9C_3 \times {}^6C_3 \times {}^3C_3}{3!} = \dfrac{84 \times 20 \times 1}{6} = 280\)</p>
<div class="note trap"><b>Labelled groups don't divide</b>If the groups are named (Table X and Table Y, Team A and Team B), swapping them gives a different split, so <b>don't</b> divide.</div>""", sec=S))

    C.append(card("prob", "Probability", "Probability by counting", "Concept", r"""
<h2>Probability = favourable ÷ total</h2>
<div class="formula">\(P = \dfrac{\text{favourable}}{\text{total}}\)</div>
<p>Count the top and bottom <b>the same way</b>: both arrangements or both selections.</p>
<p><b>Conditional:</b> \(P(A \mid B) = \dfrac{\text{number with } A \text{ and } B}{\text{number with } B}\)</p>
<p><b>Example (MJ23 P51 Q3):</b> COCOONED, P(all three Os together | the two Cs together).</p>
<p>Cs together: CC + O, O, O, N, E, D = 7 items, O×3: \(\frac{7!}{3!} = 840\)</p>
<p>Cs and Os together: CC + OOO + N, E, D = 5 items: \(5! = 120\)</p>
<p>\(P = \frac{120}{840} = \frac{1}{7}\)</p>
<div class="note tip"><b>Answer format</b>Exact fraction or 3 s.f.</div>""", sec="Probability"))

    W = "Worked examples"
    C.append(card("we1", W, "Example 1: PARALLEL", "Worked example", r"""
<h2>Example 1 · Letters of PARALLEL</h2>
<p><b>Q:</b> (a) How many arrangements of the 8 letters of PARALLEL are there? (b) In how many are the three Ls together? (c) In how many are the two As not next to each other?</p>
<ol class="steps">
<li>""" + tg("B1") + r""" (a) A×2, L×3: \(\dfrac{8!}{2!\,3!} = 3360\)</li>
<li>""" + tg("M1") + r""" (b) LLL as one block + P, A, R, A, E = 6 items, A×2: \(\dfrac{6!}{2!}\)</li>
<li>""" + tg("A1") + r""" \(= 360\) (nothing to arrange inside LLL)</li>
<li>""" + tg("M1") + r""" (c) Arrange the other 6 letters P, R, L, L, L, E: \(\dfrac{6!}{3!} = 120\)</li>
<li>""" + tg("M1") + r""" 7 gaps, choose 2 for the identical As: \(^7C_2 = 21\)</li>
<li>""" + tg("A1") + r""" \(120 \times 21 = 2520\). Check: \(3360 - \dfrac{7!}{3!} = 3360 - 840 = 2520\) ✓</li>
</ol>""", sec=W))

    C.append(card("we2", W, "Example 2: committee", "Worked example", r"""
<h2>Example 2 · At least 3 women</h2>
<p><b>Q:</b> A committee of 5 is chosen from 6 men and 4 women. How many committees contain at least 3 women?</p>
<ol class="steps">
<li><b>Cases:</b> 3W 2M, 4W 1M (5W impossible: only 4 women)</li>
<li>""" + tg("M1") + r""" 3W 2M: \(^4C_3 \times {}^6C_2 = 4 \times 15 = 60\)</li>
<li>""" + tg("M1") + r""" 4W 1M: \(^4C_4 \times {}^6C_1 = 1 \times 6 = 6\)</li>
<li>""" + tg("M1") + r""" Add the cases</li>
<li>""" + tg("A1") + r""" \(60 + 6 = 66\)</li>
</ol>
<div class="note trap"><b>Where marks go</b>"At least 3 women" with \(^4C_3 \times {}^7C_2\) (one woman then anyone) double-counts committees with 4 women. Always use separate cases.</div>""", sec=W))

    C.append(card("we3", W, "Example 3: probability", "Worked example", r"""
<h2>Example 3 · Not next to each other</h2>
<p><b>Q:</b> 7 people, including Ali and Bo, stand in a line in random order. Find the probability that Ali and Bo are not next to each other.</p>
<ol class="steps">
<li>""" + tg("B1") + r""" Total arrangements: \(7! = 5040\)</li>
<li>""" + tg("M1") + r""" Together: block (AB) + 5 others = 6 items, \(\times 2\) inside: \(6! \times 2 = 1440\)</li>
<li>""" + tg("M1") + r""" Not together: \(5040 - 1440 = 3600\)</li>
<li>""" + tg("A1") + r""" \(P = \dfrac{3600}{5040} = \dfrac{5}{7}\)</li>
</ol>
<div class="note link"><b>Check</b>P(together) \(= \frac{1440}{5040} = \frac{2}{7}\), and \(\frac{2}{7} + \frac{5}{7} = 1\) ✓</div>""", sec=W))

    C.append(card("traps", "Mistakes", "Common mistakes", "Concept", r"""
<h2>Where P&amp;C marks are lost</h2>
<div class="note trap"><b>Factorials on a selection</b>Selections use \(^nC_r\) only. No \(\times r!\).</div>
<div class="note trap"><b>Missed case in "at least"</b>List every case first, including the "all from one group" case.</div>
<div class="note trap"><b>Double counting</b>Choosing "one woman, then anyone" for "at least one woman" overcounts. Use cases or the complement.</div>
<div class="note trap"><b>Forgetting to divide repeats</b>Every repeated letter needs its \(p!\) on the bottom, including after restrictions.</div>
<div class="note trap"><b>Block not arranged inside</b>Distinct people in a block: \(\times\) (block size)!. Identical letters: \(\times 1\).</div>
<div class="note trap"><b>Equal groups not divided</b>Unlabelled equal-sized groups: divide by (number of equal groups)!.</div>""", sec="Mistakes"))

    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · Permutations &amp; combinations</h2>
<div class="pq"><div class="qh"><span>Q1 · Repeated letters</span><span class="mk">[3]</span></div>
<p class="qt">(a) Find the number of arrangements of the 9 letters of REFERENCE. (b) How many of these begin and end with E?</p>
<div class="ans"><b>Answer</b>(a) R×2, E×4: \(\dfrac{9!}{2!\,4!} = 7560\). (b) Middle 7: R×2, E×2, F, N, C: \(\dfrac{7!}{2!\,2!} = 1260\).</div></div>
<div class="pq"><div class="qh"><span>Q2 · Restricted digits</span><span class="mk">[3]</span></div>
<p class="qt">How many 4-digit numbers can be made from 1, 2, 3, 4, 5, 6, 7 (no repeats) that are odd and less than 4000?</p>
<div class="ans"><b>Answer</b>First ∈ {1, 2, 3}, last ∈ {1, 3, 5, 7}. First odd (1 or 3): \(2 \times 3 \times {}^5P_2 = 120\). First 2: \(1 \times 4 \times 20 = 80\). Total \(= 200\).</div></div>
<div class="pq"><div class="qh"><span>Q3 · Both genders</span><span class="mk">[3]</span></div>
<p class="qt">A committee of 4 is chosen from 5 men and 6 women. How many committees include at least one man and at least one woman?</p>
<div class="ans"><b>Answer</b>\(^{11}C_4 - {}^6C_4 - {}^5C_4 = 330 - 15 - 5 = 310\).</div></div>
<div class="pq"><div class="qh"><span>Q4 · Together / apart</span><span class="mk">[4]</span></div>
<p class="qt">8 people, including Ann, Ben and Cal, stand in a line. (a) How many arrangements have Ann, Ben and Cal all together? (b) How many have Ann and Ben not next to each other?</p>
<div class="ans"><b>Answer</b>(a) \(6! \times 3! = 4320\). (b) \(8! - 7! \times 2 = 40320 - 10080 = 30240\).</div></div>
<div class="pq"><div class="qh"><span>Q5 · Groups</span><span class="mk">[3]</span></div>
<p class="qt">In how many ways can 10 people be divided into a group of 4 and two groups of 3?</p>
<div class="ans"><b>Answer</b>\(\dfrac{^{10}C_4 \times {}^6C_3 \times {}^3C_3}{2!} = \dfrac{210 \times 20}{2} = 2100\) (divide by 2! for the two equal groups).</div></div>
<div class="pq"><div class="qh"><span>Q6 · Probability</span><span class="mk">[4]</span></div>
<p class="qt">A bag has 5 red, 4 blue and 3 green balls, all different sizes. 4 balls are chosen at random. Find the probability that at least one of each colour is chosen.</p>
<div class="ans"><b>Answer</b>Cases 2R1B1G: \(10 \times 4 \times 3 = 120\); 1R2B1G: \(5 \times 6 \times 3 = 90\); 1R1B2G: \(5 \times 4 \times 3 = 60\). Total 270. \(P = \dfrac{270}{^{12}C_4} = \dfrac{270}{495} = \dfrac{6}{11}\).</div></div>
<div class="pq"><div class="qh"><span>Q7 · NEEDLESS</span><span class="mk">[4]</span></div>
<p class="qt">(a) How many arrangements of the letters of NEEDLESS are there? (b) In how many are the three Es together? (c) In how many do the two Ss not stand next to each other?</p>
<div class="ans"><b>Answer</b>(a) E×3, S×2: \(\dfrac{8!}{3!\,2!} = 3360\). (b) EEE + N, D, L, S, S = 6 items: \(\dfrac{6!}{2!} = 360\). (c) SS together: \(\dfrac{7!}{3!} = 840\); not together \(= 3360 - 840 = 2520\).</div></div>
<div class="pq"><div class="qh"><span>Q8 · Two rows</span><span class="mk">[3]</span></div>
<p class="qt">10 people sit in two rows of 5. Find the number of arrangements in which two friends sit next to each other in the same row.</p>
<div class="ans"><b>Answer</b>2 rows × 4 adjacent pairs × 2 orders × \(8! = 16 \times 40\,320 = 645\,120\).</div></div>""", sec="Practice"))

    C.append(card("sheet", "Summary", "Formula card", "Summary", r"""
<h2>Everything on one card</h2>
<div class="tw"><table>
<tr><th>Situation</th><th>Count</th></tr>
<tr><td class="k">\(n\) distinct in a line</td><td>\(n!\)</td></tr>
<tr><td class="k">\(r\) of \(n\) in order</td><td>\(^nP_r = \frac{n!}{(n-r)!}\)</td></tr>
<tr><td class="k">Repeats</td><td>\(\frac{n!}{p!\,q!\dots}\)</td></tr>
<tr><td class="k">Together</td><td>block as 1 item × inside arrangements</td></tr>
<tr><td class="k">Not together</td><td>gaps, or Total − Together</td></tr>
<tr><td class="k">Choose \(r\) of \(n\)</td><td>\(^nC_r = \frac{n!}{r!(n-r)!}\)</td></tr>
<tr><td class="k">At least</td><td>list cases and add, or complement</td></tr>
<tr><td class="k">Rows</td><td>each seat distinct; place restricted people first</td></tr>
<tr><td class="k">Equal unlabelled groups</td><td>÷ (number of equal groups)!</td></tr>
</table></div>
<div class="note tip"><b>Before you write a number</b>Arrange or select? Every case listed? Repeats divided? Groups labelled?</div>""", sec="Summary"))
    return C


FLASH = [
    ["P&C", "How do you tell if order matters?", "Arrange / line / code / word → order matters (permutation). Select / choose / committee / team → it doesn't (combination)."],
    ["P&C", "Formula for ⁿPᵣ?", "n! / (n − r)!"],
    ["P&C", "Formula for ⁿCᵣ?", "n! / (r!(n − r)!)"],
    ["P&C", "Arrangements of a word with repeated letters?", "n! divided by p! for each letter repeated p times."],
    ["P&C", "Method for 'must be together'?", "Glue into one block, arrange the block with the rest, × arrangements inside the block."],
    ["P&C", "Method for 'not next to each other'?", "Arrange the others, then place the separated items in the k + 1 gaps. For two items: Total − Together."],
    ["P&C", "'Not all together' vs 'no two together'?", "Not all together = Total − all together. No two together = gap method."],
    ["P&C", "Committee must include person X?", "Put X on, choose the rest: ⁿ⁻¹Cᵣ₋₁."],
    ["P&C", "How do you handle 'at least'?", "List every case and add, or use Total − unwanted cases."],
    ["P&C", "Splitting 9 people into three groups of 3?", "⁹C₃ × ⁶C₃ × ³C₃ ÷ 3! = 280."],
    ["P&C", "When don't you divide equal groups?", "When the groups are labelled (Table X / Table Y)."],
    ["P&C", "Arrangements of PARALLEL?", "8! / (2! 3!) = 3360."],
    ["P&C", "Seating in two rows of 4: Ali and Bo in the same row?", "2 × ⁴P₂ × 6! = 17280 (probability 3/7)."],
    ["P&C", "Arrangements of NEEDLESS?", "8!/(3! 2!) = 3360."],
    ["P&C", "Probability by counting?", "Favourable ÷ total, both counted the same way."],
]

QUIZ = [
    {"s": "P&C", "q": "Number of selections of 3 marbles from 7 different marbles?",
     "o": ["210", "35", "21", "5040"], "c": 1,
     "e": "Selection: ⁷C₃ = 35. A is ⁷P₃, which wrongly counts order."},
    {"s": "P&C", "q": "Arrangements of the letters of LETTER?",
     "o": ["720", "180", "360", "90"], "c": 1,
     "e": "6 letters, E×2, T×2: 6!/(2!2!) = 180."},
    {"s": "P&C", "q": "6 people in a line; two particular people must be together. How many arrangements?",
     "o": ["120", "240", "720", "480"], "c": 1,
     "e": "Block + 4 = 5 items: 5! × 2 = 240."},
    {"s": "P&C", "q": "Committee of 3 from 5 men and 4 women with at least 1 woman?",
     "o": ["84", "74", "40", "10"], "c": 1,
     "e": "⁹C₃ − ⁵C₃ = 84 − 10 = 74."},
    {"s": "P&C", "q": "8 people split into two groups of 4 (unlabelled)?",
     "o": ["70", "35", "1680", "140"], "c": 1,
     "e": "⁸C₄ / 2! = 35: choosing group {A,B,C,D} is the same split as choosing the other four."},
    {"s": "P&C", "q": "5 boys and 3 girls in a line, no two girls together. How many arrangements?",
     "o": ["14400", "40320", "4320", "2400"], "c": 0,
     "e": "Boys: 5! = 120. 6 gaps, girls distinct: ⁶P₃ = 120. 120 × 120 = 14400."},
]


def write():
    meta = {"title": "Permutations & Combinations Deck", "short": "S1 P&C", "bar": "Statistics · Permutations & combinations",
            "code": "9709 · Paper 5 · S1", "key": "deck-9709-s1-pc"}
    cards = build()
    out = engine.render(meta, cards, FLASH, QUIZ, math=True)
    out = out.replace("<b>Paper 1 quiz</b>", "<b>P&amp;C quiz</b>")
    (HERE / "deck-maths-s1-pc.html").write_text(unique_markers(out), encoding="utf8")
    print("s1 pc", len(out), "bytes,", len(cards), "cards,", len(FLASH), "flashcards,", len(QUIZ), "quiz")
    return cards


if __name__ == "__main__":
    write()
