"""9709 Paper 5 (S1) · Ch 1 Representation of data.
Built from the 2026-27 Cambridge 9709 syllabus (5.1) and Tuah's Maths Pure Statistics folder: the topical
past-paper book (167 Ch 1 questions, 2002-MJ24), the Ch 1 revision paper and his note titles (raw data,
coding, grouped data, open limits). Every number checked in code."""
import pathlib
import engine
from fixids import unique_markers
from engine import card
from m1_mechanics import tg
import s1_diagrams as D

HERE = pathlib.Path(__file__).parent


def build():
    C = []
    C.append(card("cover", "Start", "Representation of data", "Cover", r"""
<p class="sec" style="margin:0">CAIE 9709 · AS Level · Paper 5 · Probability &amp; Statistics 1 · Ch 1</p>
<p class="cover-k">\(\bar{x},\ \sigma\)</p>
<h1>Representation of data</h1>
<p class="lede">Stem-and-leaf, box plots, histograms, cumulative frequency, mean and standard deviation from raw, grouped and coded data, combining data sets, and comparing distributions in context.</p>
<div class="stat"><div><b>11</b>idea cards</div><div><b>3</b>worked examples</div><div><b>5</b>practice Qs</div></div>
<p><a href="index.html">Open Revision Hub</a></p>
<div class="swipehint">Swipe or use the arrows · tap ☰ for contents</div>""", sec="Start"))

    C.append(card("focus", "Start", "What the exam asks", "Overview", r"""
<h2>Exam focus (from your topical book)</h2>
<p>Ch 1 has <b>167 questions</b> in your topical past-paper book, about 23% of the whole book. Usually Q1 or Q2 on the paper, 5–10 marks.</p>
<div class="tw"><table>
<tr><th>Comes up as</th><th>Typical marks</th></tr>
<tr><td class="k">Histogram (unequal widths) + estimate mean</td><td>4 + 3</td></tr>
<tr><td class="k">Back-to-back stem-and-leaf → median, IQR, box plots</td><td>3 + 3</td></tr>
<tr><td class="k">Coded sums \(\Sigma(x-a)\), combine two sets → mean, SD</td><td>2 + 2</td></tr>
<tr><td class="k">Cumulative frequency graph → IQR, percentile</td><td>2 + 2</td></tr>
<tr><td class="k">"Comment / compare / which average" in context</td><td>1–2</td></tr>
</table></div>
<div class="note link"><b>Data science</b>This chapter is exploratory data analysis: you'll do exactly this (summaries, box plots, histograms) on every dataset before modelling it.</div>""", sec="Start"))

    R = "Diagrams"
    C.append(card("stem", R, "Stem-and-leaf", "Concept", r"""
<h2>Stem-and-leaf (incl. back-to-back)</h2>
<ul>
<li>Leaves in <b>order</b>, lined up in columns, and a <b>key</b> with units, e.g. 3 | 4 means 34 kg.</li>
<li><b>Back-to-back:</b> left leaves read <b>right to left</b> (smallest next to the stem). One key covering both sides: 2 | 31 | 5 means 31.2 for A and 31.5 for B.</li>
<li>Keeps every raw value, so you can find the exact median and quartiles.</li>
</ul>
<div class="note trap"><b>Marks lost</b>No key (or a key without units) costs B1. Unordered or misaligned leaves cost B1.</div>""", sec=R))

    C.append(card("quart", R, "Median and quartiles from raw data", "Concept", r"""
<h2>Raw data: positions</h2>
<p>Sort the \(n\) values. Median = middle value; LQ and UQ = medians of the lower and upper halves.</p>
<div class="tw"><table>
<tr><th>\(n\)</th><th>Median</th><th>LQ</th><th>UQ</th></tr>
<tr><td class="k">15</td><td>8th</td><td>4th</td><td>12th</td></tr>
<tr><td class="k">19</td><td>10th</td><td>5th</td><td>15th</td></tr>
<tr><td class="k">20</td><td>mean of 10th, 11th</td><td>mean of 5th, 6th</td><td>mean of 15th, 16th</td></tr>
</table></div>
<div class="def"><div class="lab">Outlier rule (when the question gives it)</div>
<p>Outlier if below \(Q_1 - 1.5 \times \text{IQR}\) or above \(Q_3 + 1.5 \times \text{IQR}\)</p></div>
<div class="note tip"><b>Grouped data / cf graph</b>Use \(\frac{n}{4}, \frac{n}{2}, \frac{3n}{4}\) read off the curve. Raw data uses positions as above.</div>""", sec=R))

    C.append(card("box", R, "Box-and-whisker plots", "Concept", r"""
<h2>Five numbers on a scaled axis</h2>
<p>Min, LQ, median, UQ, max. Draw on graph paper with a <b>labelled, scaled axis</b>; two plots share one axis when comparing.</p>
""" + D.fig(D.boxplots([("A", (12, 21, 27, 35, 47)), ("B", (15, 26, 30, 33, 44))], 10, 50, 5, xlab="Time (s)"),
            "Same axis, so you can compare: B has the higher median but a smaller IQR (more consistent).") + r"""
<div class="note trap"><b>Marks lost</b>Whiskers drawn to an outlier when told to exclude it; no axis label or units; plots on separate scales.</div>""", sec=R))

    C.append(card("hist", R, "Histograms", "Concept", r"""
<h2>Area ∝ frequency</h2>
<div class="formula">\(\text{frequency density} = \dfrac{\text{frequency}}{\text{class width}}\)</div>
""" + D.fig(D.histogram([(0, 10, 12), (10, 20, 18), (20, 25, 20), (25, 30, 25), (30, 40, 15), (40, 60, 10)], xlab="t (min)"),
            "Frequency densities 1.2, 1.8, 4, 5, 1.5, 0.5. The 25–30 bar is tallest even though 20 people sit in 20–25.") + r"""
<ul>
<li><b>Class boundaries:</b> integer data "10–19" → 9.5 to 19.5, width 10. Ages "20–29 years" → 20 to 30 (you're 29 until your 30th birthday).</li>
<li>Axis label: "Frequency density". No gaps between bars.</li>
</ul>
<div class="note trap"><b>The #1 error</b>Plotting frequency instead of frequency density when widths are unequal.</div>""", sec=R))

    C.append(card("cf", R, "Cumulative frequency", "Concept", r"""
<h2>Plot at upper class boundaries</h2>
<p>Start at (lowest boundary, 0). Join with a smooth curve (or straight lines if told).</p>
""" + D.fig(D.cumfreq([(0, 0), (10, 8), (20, 30), (30, 62), (40, 88), (50, 100)], xlab="x",
                       guides=[(50, "median ≈ 26"), (25, "LQ"), (75, "UQ")])) + r"""
<ul>
<li>Median at \(\frac{n}{2}\), LQ at \(\frac{n}{4}\), UQ at \(\frac{3n}{4}\); \(k\)th percentile at \(\frac{k}{100}n\).</li>
<li>"How many are more than 35?" → read cf at 35, subtract from \(n\).</li>
<li>Estimate by interpolation: median \(= L + \dfrac{\frac{n}{2} - F}{f} \times w\)</li>
</ul>
<div class="note trap"><b>Marks lost</b>Plotting at midpoints; not starting at cf = 0; no lines drawn on the graph to show the reading.</div>""", sec=R))

    M = "Measures"
    C.append(card("sd", M, "Mean and standard deviation", "Concept", r"""
<h2>Formulas (in MF19)</h2>
<div class="def"><div class="lab">Raw data</div>
<p>\(\bar{x} = \dfrac{\Sigma x}{n}, \quad \sigma^2 = \dfrac{\Sigma x^2}{n} - \bar{x}^2\)</p></div>
<div class="def"><div class="lab">Grouped data (use midpoints)</div>
<p>\(\bar{x} = \dfrac{\Sigma fx}{\Sigma f}, \quad \sigma^2 = \dfrac{\Sigma fx^2}{\Sigma f} - \bar{x}^2\)</p></div>
<p><b>Reverse use:</b> mean 60, SD 4, \(n = 20\) → \(\Sigma x = 1200\), \(\Sigma x^2 = 20(4^2 + 60^2) = 72\,320\).</p>
<div class="note trap"><b>Variance vs SD</b>The formula gives \(\sigma^2\). Square-root at the end. And \(\Sigma x^2 \ne (\Sigma x)^2\).</div>""", sec=M))

    C.append(card("code", M, "Coded data", "Concept", r"""
<h2>Coding with \(x - a\)</h2>
<p>If you're given \(\Sigma(x-a)\) and \(\Sigma(x-a)^2\):</p>
<div class="formula">\(\bar{x} = a + \dfrac{\Sigma(x-a)}{n}, \qquad \sigma^2 = \dfrac{\Sigma(x-a)^2}{n} - \left(\dfrac{\Sigma(x-a)}{n}\right)^2\)</div>
<p><b>Why:</b> subtracting \(a\) shifts every value, so the mean shifts by \(a\) but the spread (SD) doesn't change.</p>
<div class="def"><div class="lab">Effect of changes</div>
<p>\(y = x + c\): mean \(+c\), SD unchanged. &nbsp; \(y = kx\): mean \(\times k\), SD \(\times |k|\).</p></div>
<div class="note trap"><b>Trap</b>Don't add \(a\) back on to the variance. And don't square \(\Sigma(x-a)\) to get \(\Sigma(x-a)^2\).</div>""", sec=M))

    C.append(card("comb", M, "Combining two data sets", "Concept", r"""
<h2>Add the totals, never the means</h2>
<ol>
<li>Turn each set into \(n\), \(\Sigma x\), \(\Sigma x^2\) (or coded sums with the <b>same</b> \(a\)).</li>
<li>Add: \(n_1 + n_2\), \(\Sigma x_1 + \Sigma x_2\), \(\Sigma x_1^2 + \Sigma x_2^2\).</li>
<li>Use the formulas on the combined totals.</li>
</ol>
<div class="note trap"><b>Different codes</b>If set A uses \(x - 30\) and set B uses \(x - 20\), convert to raw \(\Sigma x\), \(\Sigma x^2\) first: \(\Sigma x = \Sigma(x-a) + na\), \(\Sigma x^2 = \Sigma(x-a)^2 + 2a\Sigma x - na^2\).</div>""", sec=M))

    C.append(card("grp", M, "Grouped data and open classes", "Concept", r"""
<h2>Estimates from a frequency table</h2>
<ul>
<li>Midpoints of the <b>class boundaries</b> (integer class 10–19 → midpoint 14.5).</li>
<li>Mean and SD are <b>estimates</b> because you assume every value sits at its midpoint.</li>
<li><b>Open class</b> ("60 or more"): choose a sensible upper limit, usually the same width as the class before, and state it.</li>
<li>Median / quartile <b>class</b>: find which class contains the \(\frac{n}{2}\)th (or \(\frac{n}{4}\)th) value from cumulative frequencies.</li>
</ul>
<div class="note tip"><b>"Does the estimate change?"</b>If values move but stay in the same class, the grouped estimate stays the same.</div>""", sec=M))

    C.append(card("compare", M, "Comparing and choosing", "Concept", r"""
<h2>Comment in context</h2>
<div class="tw"><table>
<tr><th>Measure</th><th>Use when</th><th>Weakness</th></tr>
<tr><td class="k">Mean, SD</td><td>Symmetric data, no extremes; uses every value</td><td>Pulled by extreme values</td></tr>
<tr><td class="k">Median, IQR</td><td>Skewed data or extreme values</td><td>Ignores most values</td></tr>
<tr><td class="k">Mode</td><td>Categorical data</td><td>May not exist / not unique</td></tr>
</table></div>
<p><b>A two-mark comparison:</b> one comment on <b>average</b>, one on <b>spread</b>, both in context.</p>
<p>"Club B has a higher median time (30 s vs 27 s), so its swimmers are generally slower; club A has the larger IQR (14 s vs 7 s), so its times are less consistent."</p>
<div class="note trap"><b>No context, no mark</b>"B is higher" scores 0. Say what is higher (salaries, times) and what that means.</div>""", sec=M))

    C.append(card("choose", M, "Which diagram?", "Concept", r"""
<h2>Choosing a representation</h2>
<div class="tw"><table>
<tr><th>Diagram</th><th>Good for</th><th>Loses</th></tr>
<tr><td class="k">Stem-and-leaf</td><td>Small raw data sets; shape + exact values</td><td>Unwieldy for large \(n\)</td></tr>
<tr><td class="k">Box plot</td><td>Comparing two or more sets quickly</td><td>Individual values, modality</td></tr>
<tr><td class="k">Histogram</td><td>Large grouped continuous data; shape</td><td>Exact values</td></tr>
<tr><td class="k">Cumulative frequency</td><td>Medians, quartiles, percentiles of large data</td><td>Shape is harder to see</td></tr>
</table></div>
<div class="note tip"><b>Skew from a box plot</b>Median closer to LQ and longer right whisker → positive skew.</div>""", sec=M))

    W = "Worked examples"
    C.append(card("we1", W, "Example 1: coded data, two sets", "Worked example", r"""
<h2>Example 1 · Combine coded sums</h2>
<p><b>Q:</b> For 16 values of \(x\): \(\Sigma(x-50) = 72\), \(\Sigma(x-50)^2 = 1340\). For another 24 values: \(\Sigma(x-50) = -30\), \(\Sigma(x-50)^2 = 1866\). Find the mean and standard deviation of all 40 values.</p>
<ol class="steps">
<li>""" + tg("M1") + r""" Same code, so add: \(\Sigma(x-50) = 72 - 30 = 42\), \(\Sigma(x-50)^2 = 1340 + 1866 = 3206\)</li>
<li>""" + tg("A1") + r""" \(\bar{x} = 50 + \dfrac{42}{40} = 51.05\)</li>
<li>""" + tg("M1") + r""" \(\sigma^2 = \dfrac{3206}{40} - \left(\dfrac{42}{40}\right)^2 = 80.15 - 1.1025 = 79.0475\)</li>
<li>""" + tg("A1") + r""" \(\sigma = \sqrt{79.0475} = 8.89\) (3 s.f.)</li>
</ol>
<div class="note trap"><b>Classic slip</b>Using \((51.05)^2\) in the variance with the <b>coded</b> \(\Sigma(x-50)^2\). Coded sums go with the coded mean (1.05).</div>""", sec=W))

    C.append(card("we2", W, "Example 2: histogram and estimates", "Worked example", r"""
<h2>Example 2 · Unequal widths</h2>
<p><b>Q:</b> Times \(t\) min for 100 people: \(0 \le t < 10\): 12; \(10 \le t < 20\): 18; \(20 \le t < 25\): 20; \(25 \le t < 30\): 25; \(30 \le t < 40\): 15; \(40 \le t < 60\): 10. (a) Find the frequency densities. (b) Estimate the mean and SD. (c) Which class contains the lower quartile?</p>
<ol class="steps">
<li>""" + tg("M1", "A1") + r""" (a) fd = f ÷ width: 1.2, 1.8, 4, 5, 1.5, 0.5</li>
<li>""" + tg("M1") + r""" (b) Midpoints 5, 15, 22.5, 27.5, 35, 50: \(\Sigma ft = 60 + 270 + 450 + 687.5 + 525 + 500 = 2492.5\)</li>
<li>""" + tg("A1") + r""" \(\bar{t} = \dfrac{2492.5}{100} = 24.9\) min (3 s.f.)</li>
<li>""" + tg("M1") + r""" \(\Sigma ft^2 = 76\,756.25\): \(\sigma^2 = 767.5625 - 24.925^2 = 146.3\)</li>
<li>""" + tg("A1") + r""" \(\sigma = 12.1\) min</li>
<li>""" + tg("B1") + r""" (c) LQ is the 25th value; cf 12, 30 → in \(10 \le t < 20\)</li>
</ol>""", sec=W))

    C.append(card("we3", W, "Example 3: stem-and-leaf → box plot", "Worked example", r"""
<h2>Example 3 · Median, IQR, outliers</h2>
<p><b>Q:</b> Times in seconds for 15 swimmers: 12, 15, 18, 21, 22, 22, 25, 27, 30, 31, 33, 35, 38, 41, 47. (a) Find the median and IQR. (b) Show there are no outliers (1.5 × IQR rule). (c) Draw a box plot.</p>
<ol class="steps">
<li>""" + tg("B1") + r""" (a) \(n = 15\): median = 8th = 27 s</li>
<li>""" + tg("M1") + r""" LQ = 4th = 21, UQ = 12th = 35</li>
<li>""" + tg("A1") + r""" IQR \(= 35 - 21 = 14\) s</li>
<li>""" + tg("M1") + r""" (b) Fences: \(21 - 21 = 0\) and \(35 + 21 = 56\)</li>
<li>""" + tg("A1") + r""" Min 12 > 0 and max 47 < 56, so no outliers</li>
<li>""" + tg("B1", "B1") + r""" (c) Box from 21 to 35, median line at 27, whiskers to 12 and 47, on a scaled axis with units</li>
</ol>""", sec=W))

    C.append(card("traps", "Mistakes", "Common mistakes", "Concept", r"""
<h2>Where Ch 1 marks are lost</h2>
<div class="note trap"><b>Frequency, not frequency density</b>Unequal widths → always fd.</div>
<div class="note trap"><b>Wrong class boundaries</b>10–19 (integers) is 9.5–19.5; ages 20–29 is 20–30.</div>
<div class="note trap"><b>Variance left as the answer</b>Questions ask for SD: square-root it.</div>
<div class="note trap"><b>Adding means</b>Combine \(n\), \(\Sigma x\), \(\Sigma x^2\), never the means or SDs.</div>
<div class="note trap"><b>cf plotted at midpoints</b>Always upper boundaries, starting from cf = 0.</div>
<div class="note trap"><b>Comparison without context</b>One comment on average, one on spread, both about the actual data.</div>
<div class="note trap"><b>Missing key</b>Every stem-and-leaf needs one, with units.</div>""", sec="Mistakes"))

    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · Representation of data</h2>
<div class="pq"><div class="qh"><span>Q1 · Combine sets</span><span class="mk">[5]</span></div>
<p class="qt">10 values have mean 8 and SD 2. (a) Find \(\Sigma x\) and \(\Sigma x^2\). Another 15 values have \(\Sigma x = 135\), \(\Sigma x^2 = 1290\). (b) Find the mean and SD of all 25 values.</p>
<div class="ans"><b>Answer</b>(a) \(\Sigma x = 80\), \(\Sigma x^2 = 10(4 + 64) = 680\). (b) \(\Sigma x = 215\), \(\Sigma x^2 = 1970\): mean \(= 8.6\), \(\sigma^2 = 78.8 - 73.96 = 4.84\), SD \(= 2.2\).</div></div>
<div class="pq"><div class="qh"><span>Q2 · Histogram heights</span><span class="mk">[2]</span></div>
<p class="qt">On a histogram, the class \(20 \le x < 35\) has frequency 45 and its bar is 6 cm high. The class \(35 \le x < 40\) has frequency 20. Find the height of its bar.</p>
<div class="ans"><b>Answer</b>fd \(= 45 \div 15 = 3\) ↔ 6 cm, so 2 cm per unit. fd \(= 20 \div 5 = 4\) → <b>8 cm</b>.</div></div>
<div class="pq"><div class="qh"><span>Q3 · Cumulative frequency</span><span class="mk">[4]</span></div>
<p class="qt">Cumulative frequencies: \(x \le 10\): 8; \(\le 20\): 30; \(\le 30\): 62; \(\le 40\): 88; \(\le 50\): 100. Using linear interpolation, estimate (a) the median, (b) the 90th percentile, (c) how many values exceed 35.</p>
<div class="ans"><b>Answer</b>(a) \(20 + \frac{50 - 30}{32} \times 10 = 26.25\). (b) \(40 + \frac{90 - 88}{12} \times 10 = 41.7\). (c) cf at 35 \(\approx 62 + 0.5 \times 26 = 75\), so about <b>25</b>.</div></div>
<div class="pq"><div class="qh"><span>Q4 · Coded data</span><span class="mk">[3]</span></div>
<p class="qt">For 12 values, \(\Sigma(x-20) = -36\) and \(\Sigma(x-20)^2 = 544\). Find the mean and standard deviation of \(x\).</p>
<div class="ans"><b>Answer</b>Mean \(= 20 + \frac{-36}{12} = 17\). \(\sigma^2 = \frac{544}{12} - (-3)^2 = 36.33\), SD \(= 6.03\).</div></div>
<div class="pq"><div class="qh"><span>Q5 · Which average?</span><span class="mk">[2]</span></div>
<p class="qt">Data: 3, 4, 4, 5, 6, 6, 7, 48. Find the mean and median, and say which better represents the data.</p>
<div class="ans"><b>Answer</b>Mean \(= 83 \div 8 = 10.4\) (3 s.f.), median \(= 5.5\). Median, because the mean is distorted by the extreme value 48.</div></div>""", sec="Practice"))

    C.append(card("sheet", "Summary", "Formula card", "Summary", r"""
<h2>Everything on one card</h2>
<div class="tw"><table>
<tr><th>Need</th><th>Use</th></tr>
<tr><td class="k">Mean</td><td>\(\frac{\Sigma x}{n}\) or \(\frac{\Sigma fx}{\Sigma f}\)</td></tr>
<tr><td class="k">Variance</td><td>\(\frac{\Sigma x^2}{n} - \bar{x}^2\)</td></tr>
<tr><td class="k">Coded</td><td>\(\bar{x} = a + \frac{\Sigma(x-a)}{n}\); SD from coded sums, unchanged by \(a\)</td></tr>
<tr><td class="k">Combine</td><td>add \(n\), \(\Sigma x\), \(\Sigma x^2\)</td></tr>
<tr><td class="k">Histogram</td><td>fd = f ÷ width</td></tr>
<tr><td class="k">cf graph</td><td>upper boundaries; \(\frac{n}{4}, \frac{n}{2}, \frac{3n}{4}\)</td></tr>
<tr><td class="k">Raw quartiles</td><td>medians of lower/upper halves</td></tr>
<tr><td class="k">Outliers</td><td>beyond \(Q_1 - 1.5\,\text{IQR}\), \(Q_3 + 1.5\,\text{IQR}\)</td></tr>
</table></div>
<div class="note tip"><b>Timing</b>≈1.5 min per mark: a 7-mark histogram question gets about 10 minutes.</div>""", sec="Summary"))
    return C


FLASH = [
    ["Data", "Frequency density formula?", "Frequency ÷ class width."],
    ["Data", "Class boundaries of integer class 10–19?", "9.5 and 19.5 (width 10)."],
    ["Data", "Class boundaries for ages 20–29 years?", "20 and 30."],
    ["Data", "Variance formula from raw sums?", "Σx²/n − x̄²."],
    ["Data", "Mean from coded sums Σ(x − a)?", "a + Σ(x − a)/n."],
    ["Data", "Does coding x − a change the SD?", "No. Shifting every value doesn't change spread."],
    ["Data", "How do you combine two data sets?", "Add n, Σx and Σx², then use the formulas. Never average the means."],
    ["Data", "Where do you plot cumulative frequency?", "At upper class boundaries, starting from cf = 0."],
    ["Data", "Quartiles from a cf graph?", "Read at n/4 and 3n/4."],
    ["Data", "LQ, median, UQ positions for 19 raw values?", "5th, 10th, 15th."],
    ["Data", "Outlier rule?", "Below Q1 − 1.5×IQR or above Q3 + 1.5×IQR."],
    ["Data", "When is the median better than the mean?", "When there are extreme values or the data is skewed."],
    ["Data", "What does a good comparison include?", "One comment on average and one on spread, in context."],
    ["Data", "Why is a grouped mean an estimate?", "Each value is assumed to be at its class midpoint."],
]

QUIZ = [
    {"s": "Data", "q": "Class 15 ≤ x < 25 has frequency 30. Its frequency density is…",
     "o": ["30", "3", "1.2", "0.33"], "c": 1, "e": "30 ÷ 10 = 3."},
    {"s": "Data", "q": "n = 10, Σx = 50, Σx² = 290. The standard deviation is…",
     "o": ["4", "2", "√29", "16"], "c": 1, "e": "σ² = 29 − 25 = 4, so σ = 2."},
    {"s": "Data", "q": "Every value has 5 added, then is doubled. The SD was 3. It is now…",
     "o": ["3", "6", "11", "16"], "c": 1, "e": "Adding doesn't change SD; doubling doubles it: 6."},
    {"s": "Data", "q": "20 raw values in order. The lower quartile is…",
     "o": ["the 5th value", "mean of the 5th and 6th", "the 6th value", "mean of the 4th and 5th"], "c": 1,
     "e": "Lower half = first 10 values; its median is the mean of the 5th and 6th."},
    {"s": "Data", "q": "Σ(x − 10) = 24, n = 8. The mean of x is…",
     "o": ["3", "13", "34", "7"], "c": 1, "e": "10 + 24/8 = 13."},
    {"s": "Data", "q": "Salaries with one very large value. Best measures?",
     "o": ["Mean and SD", "Median and IQR", "Mode and range", "Mean and range"], "c": 1,
     "e": "Median and IQR are not affected by the extreme value."},
]


def write():
    meta = {"title": "Representation of Data Deck", "short": "S1 Data", "bar": "Statistics · Representation of data",
            "code": "9709 · Paper 5 · S1", "key": "deck-9709-s1-data"}
    cards = build()
    out = engine.render(meta, cards, FLASH, QUIZ, math=True).replace("<b>Paper 1 quiz</b>", "<b>Data quiz</b>")
    (HERE / "deck-maths-s1-data.html").write_text(unique_markers(out), encoding="utf8")
    print("s1 data", len(out), "bytes,", len(cards), "cards,", len(FLASH), "flashcards,", len(QUIZ), "quiz")
    return cards


if __name__ == "__main__":
    write()
