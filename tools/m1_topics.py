"""9709 Paper 4 · Mechanics split into five topic decks (one per folder in "Maths Pure Mechanics"):
Forces & equilibrium, Kinematics, Newton's laws, Momentum, Work-energy-power.
Concept and worked-example cards come from m1_mechanics (Puan Syazwani's notes); each deck adds tutorial
past-paper examples, weak-topic notes from the Practice Tracker, 5 practice Qs, its own flashcards and quiz.
g = 10, answers to 3 s.f.  Usage: python3 m1_topics.py"""
import pathlib
import engine
import m1_mechanics as M
from fixids import unique_markers
from engine import card

HERE = pathlib.Path(__file__).parent
tg = M.tg


def pq(src, mk, q, a):
    return (f'<div class="pq"><div class="qh"><span>{src}</span><span class="mk">[{mk}]</span></div>'
            f'<p class="qt">{q}</p><div class="ans"><b>Answer</b>{a}</div></div>')


def cover(code, title, lede, stats, chips):
    st = "".join(f"<div><b>{n}</b>{w}</div>" for n, w in stats)
    return card("cover", "Start", title, "Cover", rf"""
<p class="sec" style="margin:0">CAIE 9709 · Paper 4 · Mechanics</p>
<p class="cover-k">{code}</p>
<h1>{title}</h1>
<p class="lede">{lede} \(g = 10\ \text{{m s}}^{{-2}}\), answers to 3 s.f.</p>
<div class="stat">{st}</div>
<div class="chain">{''.join(f'<span>{c}</span>' for c in chips)}</div>
<p><a href="index.html">Open Revision Hub</a></p>
<div class="swipehint">Swipe or use the arrows · tap ☰ for contents</div>""", sec="Start")


def traps(rows, sec):
    body = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    return card("traps", "Exam", "Common mistakes", "Traps", f"""
<h2>Where the marks go in this topic</h2>
<div class="tw"><table><tr><th>Mistake</th><th>Fix</th></tr>{body}</table></div>""", sec=sec)


def summary(rows, tip):
    body = "".join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in rows)
    return card("sheet", "Summary", "Formula card", "Summary", f"""
<h2>Everything to remember</h2>
<div class="tw"><table><tr><th>Idea</th><th>Formula / rule</th></tr>{body}</table></div>
<div class="note tip"><b>Before you write the answer</b>{tip}</div>""", sec="Summary")


def from_main(group):
    return [c for c in M.build() if c["group"] == group]


def flash(*topics):
    return [f for f in M.FLASH if f[0] in topics]


def quiz(*topics):
    return [q for q in M.QUIZ if q["s"] in topics]


# ================================================================ 1. Forces & equilibrium
def forces():
    S = "Forces &amp; equilibrium"
    C = [cover("F", "Forces &amp; equilibrium",
               "From the Forces and Equilibrium note and tutorial (MJ2020–MJ2023 past-paper questions).",
               [(4, "concepts"), (3, "worked examples"), (5, "practice Qs")],
               ["Resolve", "Equilibrium", "Friction", "Rough slopes"])]
    C.append(card("big", "Start", "The big picture", "Overview", r"""
<h2>At rest or constant velocity ⇒ resultant force = 0</h2>
<p class="lede">Every question in this chapter is one of four shapes. Spot the shape, then pick your two resolving directions.</p>
<div class="tw"><table>
<tr><th>Shape</th><th>Resolve</th><th>Tutorial example</th></tr>
<tr><td class="k">Forces at a point (find resultant or F, θ)</td><td>Horizontal and vertical</td><td>MJ2023/41/Q5, MJ2022/42/Q2</td></tr>
<tr><td class="k">Particle hung by strings</td><td>Horizontal and vertical (or perpendicular to an unknown)</td><td>ON2021/43/Q2, MJ2022/43/Q4</td></tr>
<tr><td class="k">Rough horizontal ground, angled pull</td><td>Vertical for \(R\), horizontal for friction</td><td>MJ2022/41/Q4</td></tr>
<tr><td class="k">Rough slope, range of P</td><td>Parallel and perpendicular to slope</td><td>MJ2021/42/Q4, MJ2020/42/Q3</td></tr>
</table></div>
<div class="note tip"><b>Method marks</b>Write each resolved equation unsimplified with every term. An M1 needs all the relevant terms with the correct sin/cos.</div>""", sec="Start"))
    C.append(M.build()[2])  # modelling words
    C += from_main("1 Forces & equilibrium")
    C.append(card("we-f3", S, "Greatest pull on rough ground", "Worked example", r"""
<h2>Crate on rough ground, pull at an angle</h2>
<p><b>Q (MJ2022/41/Q4):</b> A crate of mass 300 kg is at rest on rough horizontal ground, \(\mu = 0.5\). A force of \(X\) N acts at \(\alpha\) above the horizontal, \(\sin\alpha = 0.28\). Find the greatest \(X\) for which the crate stays at rest. [5]</p>
<ol class="steps">
<li><b>Diagram:</b> \(W = 3000\) down, \(R\) up, \(X\) at \(\alpha\) above horizontal, \(F\) opposing the pull. \(\cos\alpha = 0.96\).</li>
<li>""" + tg("M1") + r""" Resolve vertically: \(R + 0.28X = 3000 \Rightarrow R = 3000 - 0.28X\) """ + tg("A1") + r"""</li>
<li>""" + tg("M1") + r""" Resolve horizontally, limiting: \(0.96X = F = 0.5R\)</li>
<li>""" + tg("M1") + r""" \(0.96X = 0.5(3000 - 0.28X) = 1500 - 0.14X \Rightarrow 1.1X = 1500\)</li>
<li>\(X = 1363.6\ldots = 1360\ \text{N}\) (3 s.f.) """ + tg("A1") + r"""</li>
</ol>
<div class="note trap"><b>The usual slip</b>Writing \(F = 0.5 \times 3000\). The pull lifts the crate a little, so \(R &lt; 3000\) and friction is smaller.</div>""", sec="Worked example · " + S))
    C.append(traps([
        (r"\(R = mg\) when a force pulls at an angle", r"Resolve perpendicular every time: \(R = mg - P\sin\alpha\)."),
        ("Friction drawn the wrong way", "Ask which way it would slide; friction points the other way."),
        (r"\(\sin\) / \(\cos\) swapped on a slope", r"Down the slope \(mg\sin\theta\); into the slope \(mg\cos\theta\)."),
        ("Same friction direction for least and greatest P", "Least P: friction up the slope. Greatest P: friction down the slope."),
        (r"Using \(F = \mu R\) when not limiting", r"Only at limiting equilibrium. Otherwise \(F \le \mu R\)."),
        ("Resultant direction from tan⁻¹ alone", r"Sketch \(X\), \(Y\) signs first; state the angle from a named line."),
    ], "Exam technique"))
    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · Forces &amp; equilibrium</h2>
<p class="lede">Do these on paper or in "Write your working", then reveal.</p>""" +
        pq("Q1 · Forces note", 5, r"A book of mass 8 kg is at rest on a rough slope at 20°, held in limiting equilibrium by a force of 10 N up the line of greatest slope. (a) Find \(\mu\). (b) Find the largest force up the slope for which the book stays at rest.",
           r"(a) Friction up the slope: \(10 + \mu(80\cos20°) = 80\sin20°\) ⇒ \(\mu = 0.231\). (b) Friction down: \(P = 80\sin20° + 0.231(80\cos20°) = 44.7\ \text{N}\).") +
        pq("Q2 · ON2021/43/Q2", 6, r"A particle of mass 8 kg hangs in equilibrium from two light inextensible strings making angles of 60° and 45° above the horizontal. Find the tensions.",
           r"Horizontal: \(T_1\cos60° = T_2\cos45°\). Vertical: \(T_1\sin60° + T_2\sin45° = 80\). ⇒ \(T_1 = 58.6\ \text{N}\) (60° string), \(T_2 = 41.4\ \text{N}\) (45° string).") +
        pq("Q3 · Newton sheet Q2", 6, r"A particle of mass 0.8 kg on a rough plane at 28° is held in equilibrium by a force \(T\) N at 35° above a line of greatest slope. \(\mu = 0.2\). Find the least and greatest \(T\).",
           r"\(R = 8\cos28° - T\sin35°\). Least (friction up): \(T\cos35° + 0.2R = 8\sin28°\) ⇒ \(T = 3.33\) N. Greatest (friction down): \(T\cos35° = 8\sin28° + 0.2R\) ⇒ \(T = 5.53\) N.") +
        pq("Q4 · MJ2021/42/Q4", 6, r"A 12 kg particle is stationary on a rough plane at 25°. A pull \(P\) N acts at 8° above a line of greatest slope. \(\mu = 0.3\). Find the greatest possible \(P\).",
           r"\(R = 120\cos25° - P\sin8°\). About to move up, friction down: \(P\cos8° = 120\sin25° + 0.3R\) ⇒ \(P(\cos8° + 0.3\sin8°) = 120\sin25° + 36\cos25°\) ⇒ \(P = 80.8\ \text{N}\).") +
        pq("Q5 · MJ2020/42/Q3", 8, r"A 2.5 kg particle is held in equilibrium on a rough plane at 20° by a force \(T\) N at 60° to a line of greatest slope (above it). \(\mu = 0.3\). Find the greatest and least \(T\).",
           r"\(R = 25\cos20° - T\sin60°\). Greatest (friction down): \(T(\cos60° + 0.3\sin60°) = 25\sin20° + 7.5\cos20°\) ⇒ \(T = 20.5\) N. Least (friction up): \(T(\cos60° - 0.3\sin60°) = 25\sin20° - 7.5\cos20°\) ⇒ \(T = 6.26\) N."),
        sec="Practice · " + S))
    C.append(summary([
        ("Components", r"\(F\cos\theta\) adjacent to θ, \(F\sin\theta\) opposite"),
        ("Resultant", r"\(R = \sqrt{X^2 + Y^2}\), \(\tan\alpha = Y/X\)"),
        ("Equilibrium", r"\(\sum F_x = 0,\ \sum F_y = 0\); three forces ⇒ closed triangle"),
        ("Friction", r"\(F \le \mu R\); limiting \(F = \mu R\)"),
        ("Slope", r"\(R = mg\cos\theta\) (± angled forces); down-slope \(mg\sin\theta\)"),
        ("Slip, no other force", r"\(\mu = \tan\theta\)"),
        ("Range of P", r"\(P_{\min}\): friction up · \(P_{\max}\): friction down"),
    ], "Every force drawn? R found by resolving, not assumed? 3 s.f., angles 1 d.p.?"))
    F = flash("Modelling", "Forces") + [
        ["Forces", "Three forces in equilibrium: quick method?", "Draw the closed triangle of forces and use the sine or cosine rule (Lami's idea)."],
        ["Forces", "Pull X at α above horizontal on rough ground: R?", "R = mg − X sin α."],
        ["Forces", "To remove an unknown force from an equation, resolve…", "Perpendicular to that force."],
    ]
    Q = quiz("Forces") + [
        {"s": "Forces", "q": "300 kg crate, μ = 0.5, pull X at α above horizontal (sin α = 0.28). Greatest X for rest?",
         "o": ["1500 N", "1560 N", "1360 N", "1250 N"], "c": 2,
         "e": "R = 3000 − 0.28X; 0.96X = 0.5R ⇒ 1.1X = 1500 ⇒ X = 1360 N. A ignores the angle and the change in R."},
        {"s": "Forces", "q": "Particle hangs from two strings at 60° and 45° above horizontal. Which string has the larger tension?",
         "o": ["The 45° string", "The 60° string", "They are equal", "Depends on the mass"], "c": 1,
         "e": "T₁cos60° = T₂cos45° ⇒ T₁ = 1.41T₂. The steeper string carries more of the weight."},
    ]
    return C, F, Q


# ================================================================ 2. Kinematics
def kinematics():
    S = "Kinematics"
    C = [cover("K", "Kinematics in a straight line",
               "From the Kinematics note, Quiz 1, Assignment 1 and the SUVAT horizontal and vertical sheets.",
               [(4, "concepts"), (3, "worked examples"), (5, "practice Qs")],
               ["SUVAT", "Vertical motion", "Graphs", "Calculus"])]
    C.append(card("big", "Start", "The big picture", "Overview", r"""
<h2>First question: is the acceleration constant?</h2>
<div class="two">
<div><h4>Yes: constant a</h4><p>SUVAT, or the area/gradient of a straight-line v–t graph. Gravity questions are always this (\(a = \pm10\)).</p></div>
<div><h4 class="t">No: a depends on t</h4><p>\(v\) or \(s\) given as a function of \(t\) ⇒ differentiate or integrate. SUVAT gets 0 marks.</p></div>
</div>
<h3>Multi-stage questions</h3>
<p>Split the motion into stages. The final velocity of one stage is the initial velocity of the next. Write a mini table of \(s, u, v, a, t\) for each stage.</p>
<div class="note tip"><b>Two objects</b>Put both on <b>one</b> clock. If B starts 3 s later, its time is \(t - 3\). Meeting means equal positions from the same origin.</div>""", sec="Start"))
    C += from_main("2 Kinematics")
    C.append(traps([
        ("SUVAT with variable acceleration", r"If \(v(t)\) or \(a(t)\) is given, use calculus."),
        (r"Forgetting \(+c\)", "Use the starting condition (from rest, from O)."),
        ("Mixed signs in vertical motion", r"Choose up positive: \(a = -10\); dropped 30 m ⇒ \(s = -30\)."),
        ("Distance = ∫v dt across a sign change", r"Split where \(v = 0\) and add magnitudes."),
        ("u = 0 at the start of a later stage", "The particle is still moving: carry the speed forward."),
        ("Two objects on different clocks", r"Shift the later starter: \(t - \text{delay}\). Check the root is in range."),
    ], "Exam technique"))
    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · Kinematics</h2>
<p class="lede">Do these on paper or in "Write your working", then reveal.</p>""" +
        pq("Q1 · Assignment 1 Q4", 6, r"A car with initial speed \(u\) and constant acceleration \(a\) takes 5 s for the first 80 m and 8 s for the first 160 m. Find \(a\) and \(u\).",
           r"\(80 = 5u + 12.5a\), \(160 = 8u + 32a\). Solving: \(a = \frac83 = 2.67\ \text{m s}^{-2}\), \(u = \frac{28}{3} = 9.33\ \text{m s}^{-1}\).") +
        pq("Q2 · SUVAT vertical sheet style", 4, r"A stone is thrown vertically upwards at 20 m s⁻¹ from the top of a cliff 25 m above the sea. Find the time to reach the sea and its speed as it hits the water.",
           r"Up positive: \(-25 = 20t - 5t^2\) ⇒ \(t^2 - 4t - 5 = 0\) ⇒ \(t = 5\) s. \(v = 20 - 10(5) = -30\) ⇒ speed \(30\ \text{m s}^{-1}\).") +
        pq("Q3 · SUVAT vertical sheet style", 5, r"Ball A is thrown vertically up at 20 m s⁻¹. One second later ball B is thrown up from the same point at 20 m s⁻¹. Find when and at what height they meet.",
           r"\(20t - 5t^2 = 20(t-1) - 5(t-1)^2\) ⇒ \(10t = 25\) ⇒ \(t = 2.5\) s after A is thrown. Height \(= 50 - 31.25 = 18.75\ \text{m}\).") +
        pq("Q4 · Kinematics Quiz 1 Q2(b)(c)", 7, r"\(s = kt^3 + ct^5\). The particle passes P (\(s = 6.25\)) with velocity 1.25 m s⁻¹ at \(t = 5\). Find \(k\) and \(c\), then the acceleration at \(t = 5\).",
           r"\(125k + 3125c = 6.25\); \(75k + 3125c = 1.25\). ⇒ \(k = 0.1\), \(c = -0.002\). \(a = 6kt + 20ct^3 = 3 - 5 = -2\ \text{m s}^{-2}\).") +
        pq("Q5 · Variable acceleration", 6, r"A particle starts from rest at O with \(a = 6 - 2t\). Find (a) its maximum velocity, (b) the distance from O when it next comes to rest.",
           r"\(v = 6t - t^2\) (\(c = 0\)). (a) \(a = 0\) at \(t = 3\) ⇒ \(v_{\max} = 9\ \text{m s}^{-1}\). (b) \(v = 0\) at \(t = 6\); \(s = 3t^2 - \frac{t^3}{3}\) ⇒ \(108 - 72 = 36\ \text{m}\)."),
        sec="Practice · " + S))
    C.append(summary([
        ("SUVAT", r"\(v = u + at\); \(s = \frac12(u+v)t\); \(s = ut + \frac12at^2\); \(s = vt - \frac12at^2\); \(v^2 = u^2 + 2as\)"),
        ("Gravity", r"\(a = -10\) with up positive; top: \(v = 0\)"),
        ("s–t graph", "gradient = velocity"),
        ("v–t graph", "gradient = acceleration, area = displacement"),
        ("Calculus", r"\(v = \frac{ds}{dt}\), \(a = \frac{dv}{dt}\); \(s = \int v\,dt\), \(v = \int a\,dt\) (+c)"),
        ("Max velocity", r"\(\frac{dv}{dt} = 0\), check \(\frac{d^2v}{dt^2} &lt; 0\)"),
        ("Average speed", "total distance ÷ total time"),
    ], "Constant a? Signs consistent? Root inside the valid time range?"))
    F = flash("Kinematics") + [
        ["Kinematics", "Which SUVAT has no t?", "v² = u² + 2as."],
        ["Kinematics", "Two balls, B thrown 1 s after A: B's time variable?", "t − 1, with t measured from A's launch."],
        ["Kinematics", "Starts from rest at O with a(t): conditions for the constants?", "v = 0 at t = 0 and s = 0 at t = 0."],
    ]
    Q = quiz("Kinematics") + [
        {"s": "Kinematics", "q": "A stone is thrown up at 20 m s⁻¹ from a 25 m cliff. Time to hit the sea?",
         "o": ["4 s", "5 s", "1 s", "2.5 s"], "c": 1,
         "e": "−25 = 20t − 5t² ⇒ t² − 4t − 5 = 0 ⇒ t = 5. Using +25 gives the wrong quadratic."},
        {"s": "Kinematics", "q": "v = 6t − t² from rest. Distance travelled until it next stops?",
         "o": ["36 m", "9 m", "18 m", "72 m"], "c": 0,
         "e": "Stops at t = 6; ∫₀⁶ (6t − t²) dt = 108 − 72 = 36 m."},
    ]
    return C, F, Q


# ================================================================ 3. Newton's laws
def newton():
    S = "Newton's laws"
    C = [cover("N", "Newton's laws of motion",
               "From the Newton's Laws note, tutorial and exercise, plus the connected-particle questions in your weak-topic bank.",
               [(3, "concepts"), (4, "worked examples"), (5, "practice Qs")],
               ["F = ma", "Slopes", "Lifts", "Connected particles"])]
    C.append(card("weak", "Start", "Your weak spot here", "Overview", r"""
<h2>12 marks lost on connected particles</h2>
<p class="lede">The Practice Tracker shows this is where Paper 4 marks leak most: Set 5 Q5 lost 7 of 10, Set 1 Q5 lost 3.</p>
<div class="two">
<div><h4 class="r">Pattern 1</h4><p>Two-stage pulley motion: after one particle lands, the second stage was set up with the old acceleration.</p></div>
<div><h4 class="r">Pattern 2</h4><p>Tension left out of one particle's equation.</p></div>
</div>
<h3>The fix, every time</h3>
<div class="chain"><span>Force diagram for EACH particle</span><i>→</i><span>F = ma for each</span><i>→</i><span>Add to remove T</span><i>→</i><span>New stage: T = 0, new a</span></div>
<div class="note tip"><b>Redo list</b>Weak-topic bank Q1–Q4 (ON2021/43/Q6, MJ2024/42/Q7, ON2023/42/Q6, the tow-bar question). The tow-bar one is worked on a card below.</div>""", sec="Start"))
    C.append(M.build()[2])  # modelling words
    C += from_main("3 Newton's laws")
    C.append(card("we-n4", S, "Tow-bar breaks on a hill", "Worked example", r"""
<h2>Car and trailer: before and after the tow-bar breaks</h2>
<p><b>Q (Weak-topic bank Q4):</b> A car (1400 kg) tows a trailer (600 kg) up a hill, \(\sin\alpha = 0.1\), by a light rigid tow-bar. Driving force 3500 N; resistances 300 N (car), 200 N (trailer). (a) Find \(a\) and the tension. [3] At 15 m s⁻¹ the tow-bar breaks; the driving force is unchanged. (b) Find how far the trailer goes up the hill before instantaneous rest. [2] (c) Find the distance between car and trailer at that instant. [3]</p>
<ol class="steps">
<li>""" + tg("M1") + r""" System, up the hill positive: \(3500 - 300 - 200 - 2000(10)(0.1) = 2000a\) ⇒ \(a = 0.5\ \text{m s}^{-2}\) """ + tg("A1") + r"""</li>
<li>""" + tg("M1") + r""" Trailer: \(T - 200 - 600 = 600(0.5)\) ⇒ \(T = 1100\ \text{N}\) """ + tg("A1") + r"""</li>
<li>""" + tg("M1") + r""" (b) Trailer alone, \(T = 0\): \(-200 - 600 = 600a\) ⇒ \(a = -\frac43\). \(0 = 15^2 - 2(\frac43)s\) ⇒ \(s = 84.4\ \text{m}\) """ + tg("A1") + r"""</li>
<li>""" + tg("M1") + r""" (c) Trailer's time to rest: \(t = 15 \div \frac43 = 11.25\) s. Car alone: \(3500 - 300 - 1400 = 1400a\) ⇒ \(a = \frac97\).</li>
<li>""" + tg("M1") + r""" Car: \(s = 15(11.25) + \frac12(\frac97)(11.25^2) = 250.1\) m.</li>
<li>Gap \(= 250.1 - 84.4 = 166\ \text{m}\) """ + tg("A1") + r"""</li>
</ol>
<div class="note trap"><b>Where marks went before</b>Keeping \(a = 0.5\) after the break. Two new bodies ⇒ two new \(F = ma\) equations, and the car's own weight component only (1400 N, not 2000 N).</div>""", sec="Worked example · " + S))
    C.append(traps([
        ("Mass for weight", r"Forces in N: \(W = 10m\)."),
        ("Different T either side of a smooth pulley", "Light string, smooth pulley ⇒ one T."),
        ("Tension missing from one particle's equation", "Draw each particle separately; T acts on both."),
        ("Tension kept after the string goes slack", "Particle lands ⇒ T = 0; new acceleration."),
        ("System equation round a pulley", "Write F = ma for each particle and add instead."),
        ("Friction = μmg on a slope", r"\(\mu R = \mu mg\cos\theta\) (± angled forces)."),
        ("Negative tow-bar force ignored", "Negative T means thrust: say so."),
    ], "Exam technique"))
    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · Newton's laws</h2>
<p class="lede">Do these on paper or in "Write your working", then reveal.</p>""" +
        pq("Q1 · Newton exercise Q1", 6, r"A bobsled starts at the top of a 60 m slope inclined at 12°, speed 5 m s⁻¹, and slides straight down. (a) With no resistance, find its speed at the bottom. (b) If instead \(\mu = 0.03\), find the time to reach the bottom.",
           r"(a) \(a = 10\sin12° = 2.079\); \(v^2 = 25 + 2(2.079)(60)\) ⇒ \(v = 16.6\ \text{m s}^{-1}\). (b) \(a = 10(\sin12° - 0.03\cos12°) = 1.786\); \(60 = 5t + 0.893t^2\) ⇒ \(t = 5.86\) s.") +
        pq("Q2 · Newton exercise Q3", 9, r"A van (4500 kg) tows a trailer (750 kg) down a hill, \(\sin\theta = 0.05\), by a light rigid tow-bar. Resistances: van 2500 N, trailer 300 N. (a) Tension is 450 N: find the trailer's acceleration and the van's driving force. (b) Uphill, \(\sin\alpha = 0.09\), driving force 9100 N, 20 m s⁻¹ at the bottom: find \(a\), the tension, and the speed after 375 m.",
           r"(a) Trailer: \(450 + 375 - 300 = 750a\) ⇒ \(a = 0.7\); van: \(D + 2250 - 2500 - 450 = 4500(0.7)\) ⇒ \(D = 3850\) N. (b) \(9100 - 4725 - 2800 = 5250a\) ⇒ \(a = 0.3\); trailer: \(T - 675 - 300 = 225\) ⇒ \(T = 1200\) N; \(v^2 = 400 + 225\) ⇒ \(v = 25\ \text{m s}^{-1}\).") +
        pq("Q3 · Newton exercise Q4", 6, r"P and Q (each \(m\) kg) are on a line of greatest slope, \(\sin\theta = 0.6\). AB = 0.75 m is smooth, BC is rough with \(\mu = 0.25\). P is released from rest at A and Q from rest at B at the same instant. (a) Verify P reaches B after 0.5 s at 3 m s⁻¹. (b) Find when they collide.",
           r"(a) Smooth: \(a = 6\); \(0.75 = 3t^2\) ⇒ \(t = 0.5\), \(v = 3\). (b) On BC both have \(a = 6 - 0.25(8) = 4\). Q: \(s = 2t^2\); P: \(s = 3(t - 0.5) + 2(t - 0.5)^2\). Equal ⇒ \(t = 1\) s.") +
        pq("Q4 · Lift", 4, r"A 60 kg man stands in a lift of mass 400 kg. The lift accelerates upwards at 1.5 m s⁻². Find the tension in the cable and the reaction between the man and the floor.",
           r"Whole: \(T - 4600 = 460(1.5)\) ⇒ \(T = 5290\ \text{N}\). Man: \(R - 600 = 60(1.5)\) ⇒ \(R = 690\ \text{N}\).") +
        pq("Q5 · Table edge pulley", 5, r"A 4 kg block on a rough horizontal table (\(\mu = 0.2\)) is joined by a light string over a smooth pulley at the edge to a 1 kg particle hanging freely. Released from rest, find \(a\) and \(T\).",
           r"Block: \(T - 0.2(40) = 4a\). Hanging: \(10 - T = a\). Add: \(2 = 5a\) ⇒ \(a = 0.4\ \text{m s}^{-2}\), \(T = 9.6\ \text{N}\)."),
        sec="Practice · " + S))
    C.append(summary([
        ("Newton II", r"\(F_{\text{res}} = ma\): (forces with a) − (forces against) = ma"),
        ("Slope, sliding", r"\(ma = mg\sin\theta - \mu mg\cos\theta\) (down)"),
        ("Lift", r"\(R - mg = ma\) (up positive)"),
        ("Connected", "System for a, simplest single body for T"),
        ("Pulley", "Same T both sides, same |a|; each particle's + is its own direction of motion"),
        ("Slack string", "T = 0 ⇒ free motion with the current speed"),
        ("Towing", "Negative T ⇒ thrust"),
    ], "Diagram for each particle? T in both equations? New stage ⇒ new a?"))
    F = flash("Newton") + [
        ["Newton", "Tow-bar breaks: what changes for each vehicle?", "T = 0; write a new F = ma for each with only its own weight component and resistance."],
        ["Newton", "Block on rough table joined to a hanging mass: two equations?", "Block: T − μmg = m₁a. Hanging: m₂g − T = m₂a."],
    ]
    Q = quiz("Newton") + [
        {"s": "Newton", "q": "Car 1400 kg + trailer 600 kg up a hill sinα = 0.1. D = 3500 N, resistances 300 N and 200 N. Acceleration?",
         "o": ["1.5 m s⁻²", "0.5 m s⁻²", "1.0 m s⁻²", "0.25 m s⁻²"], "c": 1,
         "e": "3500 − 500 − 2000 = 2000a ⇒ a = 0.5. A forgets the weight component (2000 N)."},
        {"s": "Newton", "q": "4 kg block on a rough table (μ = 0.2) pulled by a hanging 1 kg mass. Tension?",
         "o": ["10 N", "8 N", "9.6 N", "2 N"], "c": 2,
         "e": "a = (10 − 8)/5 = 0.4; hanging mass: 10 − T = 0.4 ⇒ T = 9.6 N."},
    ]
    return C, F, Q


# ================================================================ 4. Momentum
def momentum():
    S = "Momentum"
    C = [cover("p", "Momentum",
               "From the Momentum note and the updated tutorial (MJ2020–MJ2023 past-paper questions).",
               [(1, "core principle"), (3, "worked examples"), (5, "practice Qs")],
               ["p = mv", "Conservation", "Coalescing", "Chains + SUVAT"])]
    C.append(card("big", "Start", "The big picture", "Overview", r"""
<h2>One equation, one sign convention</h2>
<div class="formula">Total momentum before = total momentum after</div>
<p class="lede">Almost every mark here is lost on signs, not algebra. Pick a positive direction, write it on the diagram, and sign every velocity.</p>
<div class="tw"><table>
<tr><th>Variation</th><th>What to add</th></tr>
<tr><td class="k">Speeds equal / one is double the other</td><td>Two cases: same direction or opposite. Both can be valid.</td></tr>
<tr><td class="k">Chain of collisions</td><td>One CoM equation per collision.</td></tr>
<tr><td class="k">"No further collision"</td><td>Compare velocities after: the one behind must not be faster.</td></tr>
<tr><td class="k">Before / after on a slope or rough floor</td><td>SUVAT or \(F = ma\) to get the impact speed, then CoM, then motion after.</td></tr>
</table></div>
<div class="note link"><b>Tracker</b>3 marks lost on Set 4 Q4 (ON2022/41/Q2). Redo it after this deck.</div>""", sec="Start"))
    C += from_main("4 Momentum")
    C.append(card("we-m3", S, "Pile driver: CoM then F = ma", "Worked example", r"""
<h2>Object hits a post and they move together</h2>
<p><b>Q (ON2021/43/Q1):</b> A 120 kg object is dropped onto a 40 kg post and hits it at 8 m s⁻¹, staying in contact. (a) Find their speed just after impact. [2] (b) A constant resistance of 4800 N acts. Find how far the post is driven into the ground. [3]</p>
<ol class="steps">
<li>""" + tg("M1") + r""" (a) Down positive. CoM, coalescing: \(120(8) + 40(0) = 160v\) ⇒ \(v = 6\ \text{m s}^{-1}\) """ + tg("A1") + r"""</li>
<li>""" + tg("M1") + r""" (b) Combined body, down positive: \(1600 - 4800 = 160a\) ⇒ \(a = -20\ \text{m s}^{-2}\)</li>
<li>""" + tg("M1") + r""" \(0 = 6^2 + 2(-20)s\)</li>
<li>\(s = 0.9\ \text{m}\) """ + tg("A1") + r"""</li>
</ol>
<div class="note trap"><b>Trap</b>Forgetting the weight (1600 N) of the combined body in part (b). It still acts while the post is moving.</div>""", sec="Worked example · " + S))
    C.append(traps([
        ("Speed used as velocity", "Sign every velocity from one chosen positive direction."),
        ("Only one case when 'speeds equal'", "Try both: same direction and opposite directions."),
        (r"\(\Delta p\) for a rebound as \(m(v - u)\) with both positive", r"Rebound 3 → 6 the other way: \(\Delta p = m(6 - (-3)) = 9m\)."),
        ("One CoM for a chain", "One equation per collision."),
        ("Assuming KE is conserved", "Find KE before and after separately."),
        ("Ignoring weight after coalescing", "The combined body still has weight 10(m₁ + m₂)."),
    ], "Exam technique"))
    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · Momentum</h2>
<p class="lede">Do these on paper or in "Write your working", then reveal.</p>""" +
        pq("Q1 · Momentum note", 3, r"A 2 kg particle at 5 m s⁻¹ hits a stationary 8 kg particle. Afterwards the 2 kg particle moves at 3 m s⁻¹ in the reverse direction. Find the speed of the 8 kg particle.",
           r"\(2(5) + 0 = 2(-3) + 8v\) ⇒ \(v = 2\ \text{m s}^{-1}\).") +
        pq("Q2 · Momentum note", 4, r"A (0.01 kg), B (0.06 kg), C (0.12 kg) are at rest in a line on a smooth surface, B between. A is given 4 m s⁻¹ towards B, rebounds at 2 m s⁻¹; B then hits C and comes to rest. Find C's speed.",
           r"\(0.04 = -0.02 + 0.06v_B\) ⇒ \(v_B = 1\). \(0.06(1) = 0.12v_C\) ⇒ \(v_C = 0.5\ \text{m s}^{-1}\).") +
        pq("Q3 · MJ2023/43/Q1", 4, r"P (0.1 kg) is projected at 4 m s⁻¹ towards Q (0.4 kg), which is at rest. After the collision P and Q have equal speeds. Find the two possible speeds of P.",
           r"Same direction: \(0.4 = 0.5v\) ⇒ \(v = 0.8\ \text{m s}^{-1}\). P rebounds: \(0.4 = -0.1v + 0.4v\) ⇒ \(v = \frac43 = 1.33\ \text{m s}^{-1}\).") +
        pq("Q4 · MJ2021/41/Q3", 6, r"P (0.1 kg), Q (0.2 kg), R (0.5 kg) are at rest in a line on a smooth plane. P is projected at 5 m s⁻¹ towards Q and rebounds at 1 m s⁻¹. (a) Find Q's speed. (b) Q then hits R, which moves off at \(V\) m s⁻¹. Given that P and Q don't collide again, find the greatest \(V\).",
           r"(a) \(0.5 = -0.1 + 0.2v_Q\) ⇒ \(v_Q = 3\). (b) \(0.6 = 0.2w + 0.5V\). No further collision needs \(w \ge -1\) (Q not catching P), so \(V \le \frac{0.6 + 0.2}{0.5} = 1.6\ \text{m s}^{-1}\).") +
        pq("Q5 · Momentum note", 4, r"Carts A (1.2 kg) and B (2.4 kg) move the same way at 9 and 3 m s⁻¹. A collides with B and slows to 1 m s⁻¹. Find B's new velocity and the KE lost.",
           r"\(10.8 + 7.2 = 1.2 + 2.4v\) ⇒ \(v = 7\ \text{m s}^{-1}\). KE before \(= 59.4\) J, after \(= 0.6 + 58.8 = 59.4\) J ⇒ no KE lost."),
        sec="Practice · " + S))
    C.append(summary([
        ("Momentum", r"\(p = mv\) (N s), a vector"),
        ("Conservation", r"\(m_1u_1 + m_2u_2 = m_1v_1 + m_2v_2\)"),
        ("Coalesce", r"\(m_1u_1 + m_2u_2 = (m_1 + m_2)v\)"),
        ("Change of momentum", r"\(m(v - u)\), signed"),
        ("KE lost", "KE before − KE after"),
        ("No further collision", "rear particle's velocity ≤ front particle's"),
    ], "Positive direction written? Every velocity signed? Answer gives speed AND direction if asked?"))
    F = flash("Momentum") + [
        ["Momentum", "'After the collision the speeds are equal.' How many cases?", "Two: same direction, or one rebounds."],
        ["Momentum", "Condition for no further collision between P (behind) and Q?", "v_P ≤ v_Q (with signs)."],
    ]
    Q = quiz("Momentum") + [
        {"s": "Momentum", "q": "120 kg object hits a 40 kg post at 8 m s⁻¹ and stays in contact. Common speed?",
         "o": ["8 m s⁻¹", "6 m s⁻¹", "4 m s⁻¹", "2 m s⁻¹"], "c": 1,
         "e": "120(8) = 160v ⇒ v = 6 m s⁻¹."},
        {"s": "Momentum", "q": "P (0.1 kg) at 4 m s⁻¹ hits Q (0.4 kg) at rest; P rebounds with speed equal to Q's. P's speed?",
         "o": ["0.8 m s⁻¹", "1.33 m s⁻¹", "1 m s⁻¹", "2 m s⁻¹"], "c": 1,
         "e": "0.4 = −0.1v + 0.4v ⇒ v = 4/3. 0.8 is the same-direction case."},
    ]
    return C, F, Q


# ================================================================ 5. Work, energy & power
def energy():
    S = "Work, energy &amp; power"
    C = [cover("E", "Work, energy &amp; power",
               "From the Work, Energy &amp; Power note and tutorials, plus the energy questions in your weak-topic bank.",
               [(2, "concepts"), (3, "worked examples"), (5, "practice Qs")],
               ["Work done", "KE + PE", "Work–energy", "P = Dv"])]
    C.append(card("weak", "Start", "Your weak spot here", "Overview", r"""
<h2>11 marks lost: a force missing from the energy equation</h2>
<p class="lede">Sets 4 and 5 each lost 3 marks on Q7 (MJ2018/43/Q4, MJ2019/41/Q3) for the same reason.</p>
<h3>Before every work–energy equation, list:</h3>
<div class="tw"><table>
<tr><th>Force</th><th>Its work</th></tr>
<tr><td class="k">Driving force / pull</td><td>\(Ds\), or \(Pt\) at constant power, or \(Fs\cos\theta\) at an angle</td></tr>
<tr><td class="k">Friction / resistance</td><td>\(\mu R \times s\), with \(R\) found by resolving (not \(mg\))</td></tr>
<tr><td class="k">Weight</td><td>As PE: \(mg \times\) vertical height</td></tr>
<tr><td class="k">Normal reaction</td><td>0 (perpendicular to motion)</td></tr>
</table></div>
<div class="formula">Work in − work against = ΔKE + ΔPE</div>""", sec="Start"))
    C += from_main("5 Work, energy & power")
    C.append(card("we-e3", S, "Constant power up a hill", "Worked example", r"""
<h2>Work–energy with power and a varying resistance</h2>
<p><b>Q (based on MJ2023/41/Q7c):</b> The 1200 kg car reaches the bottom of a hill of length 316 m inclined at \(\theta\), \(\sin\theta = \frac1{20}\), at 20 m s⁻¹. Power stays 16 kW; the work done against resistance on the hill is 128 400 J; the climb takes 15 s. Find the speed at the top. [6]</p>
<ol class="steps">
<li><b>List the forces that do work:</b> engine (in), resistance (against), weight (PE). \(R\) does none.</li>
<li>""" + tg("B1") + r""" Engine: \(Pt = 16\,000 \times 15 = 240\,000\ \text{J}\)</li>
<li>""" + tg("B1") + r""" PE gain \(= 1200(10)(316 \times \frac1{20}) = 189\,600\ \text{J}\)</li>
<li>""" + tg("M1", "A1") + r""" \(240\,000 - 128\,400 = \frac12(1200)(v^2 - 20^2) + 189\,600\)</li>
<li>\(600(v^2 - 400) = -78\,000\) ⇒ \(v^2 = 270\)</li>
<li>\(v = 16.4\ \text{m s}^{-1}\) """ + tg("A1") + r"""</li>
</ol>
<div class="note trap"><b>Why not F = ma?</b>The resistance isn't constant, so there's no single acceleration. Only energy works here, and that's the signal.</div>""", sec="Worked example · " + S))
    C.append(traps([
        ("A force missing from the equation", "List every force first: driving, resistance, weight."),
        ("Slope length used as height", r"\(h = d\sin\theta\)."),
        (r"\(P = Fv\) with the resultant force", "F is the driving force; then use F = ma."),
        ("kW not converted", "×1000."),
        (r"Friction work as \(\mu mg s\) with an angled pull", r"Resolve: \(R = mg - P\sin\alpha\)."),
        ("Max speed with a ≠ 0", "Steady/max speed ⇒ a = 0 ⇒ D = resistance (+ mg sinθ uphill)."),
    ], "Exam technique"))
    C.append(card("pr", "Practice", "Practice questions", "Practice", r"""
<h2>Practice · Work, energy &amp; power</h2>
<p class="lede">Do these on paper or in "Write your working", then reveal.</p>""" +
        pq("Q1 · MJ2023/41/Q2", 6, r"P (0.4 kg) is projected vertically upwards from the ground at 10 m s⁻¹. (a) Find the greatest height. (b) On first hitting the ground it loses 7.2 J and bounces vertically. Find the time between the first and second impacts.",
           r"(a) \(0 = 100 - 20h\) ⇒ \(h = 5\) m. (b) KE at impact \(= 20\) J, after \(= 12.8\) J ⇒ \(v = 8\); time \(= 2(8)/10 = 1.6\) s.") +
        pq("Q2 · Energy note", 3, r"A crate of mass 50 kg slides across a rough horizontal floor from 3 m s⁻¹ to rest in 4 m. Find \(\mu\).",
           r"KE lost \(= 225\) J \(= \mu(500)(4)\) ⇒ \(\mu = 0.113\).") +
        pq("Q3 · Energy note", 4, r"A car of mass 800 kg on a level road, resistance 0.5 N per kg, engine at 4 kW. Find (a) the acceleration at 8 m s⁻¹, (b) the maximum speed.",
           r"Resistance \(= 400\) N. (a) \(D = 500\); \(100 = 800a\) ⇒ \(a = 0.125\ \text{m s}^{-2}\). (b) \(4000/v = 400\) ⇒ \(v = 10\ \text{m s}^{-1}\).") +
        pq("Q4 · Power on a slope", 5, r"A car of mass 1000 kg drives up a hill, \(\sin\theta = 0.05\), against a resistance of 600 N. The engine works at 30 kW. Find (a) the acceleration at 15 m s⁻¹, (b) the greatest steady speed up the hill.",
           r"(a) \(D = 2000\); \(2000 - 600 - 500 = 1000a\) ⇒ \(a = 0.9\ \text{m s}^{-2}\). (b) \(D = 1100\) ⇒ \(v = 30\,000/1100 = 27.3\ \text{m s}^{-1}\).") +
        pq("Q5 · Missing-force check", 5, r"A 2 kg block starts from rest on a rough horizontal floor (\(\mu = 0.25\)). A 20 N force at 30° above the horizontal pulls it 5 m. Use work–energy to find its speed.",
           r"WD by pull \(= 20\cos30° \times 5 = 86.60\) J. \(R = 20 - 20\sin30° = 10\) N ⇒ friction WD \(= 0.25(10)(5) = 12.5\) J. \(\frac12(2)v^2 = 74.10\) ⇒ \(v = 8.61\ \text{m s}^{-1}\)."),
        sec="Practice · " + S))
    C.append(summary([
        ("Work", r"\(W = Fs\cos\theta\) (J)"),
        ("Energy", r"\(KE = \frac12mv^2\), \(PE = mgh\), \(h = d\sin\theta\)"),
        ("Work–energy", r"WD in − WD against = \(\Delta KE + \Delta PE\)"),
        ("Friction work", r"\(\mu R \times d\)"),
        ("Power", r"\(P = \frac{W}{t} = Dv\)"),
        ("Max speed", r"\(a = 0\): \(D = \) resistance \(\pm mg\sin\theta\)"),
        ("Constant power for t", r"engine work \(= Pt\)"),
    ], "Every force that does work listed? Height, not slope length? kW → W?"))
    F = flash("Energy", "Power") + [
        ["Energy", "Which force never does work on a particle sliding along a surface?", "The normal reaction (it's perpendicular to the motion)."],
        ["Power", "Engine at constant power P for t seconds: work done?", "Pt."],
        ["Energy", "When must you use energy rather than F = ma?", "When a force isn't constant and only its work is given."],
    ]
    Q = quiz("Energy", "Power") + [
        {"s": "Power", "q": "1000 kg car, hill sinθ = 0.05, resistance 600 N, 30 kW. Max steady speed uphill?",
         "o": ["50 m s⁻¹", "27.3 m s⁻¹", "15 m s⁻¹", "60 m s⁻¹"], "c": 1,
         "e": "D = 600 + 500 = 1100 ⇒ v = 30 000/1100 = 27.3. A forgets the weight component."},
        {"s": "Energy", "q": "2 kg block, 20 N pull at 30° above horizontal, μ = 0.25, 5 m from rest. Friction's work?",
         "o": ["25 J", "12.5 J", "20 J", "10 J"], "c": 1,
         "e": "R = 20 − 10 = 10 N, so friction = 2.5 N and WD = 12.5 J. A uses R = mg."},
    ]
    return C, F, Q


DECKS = [
    # builder, file, meta
    (forces, "deck-maths-m1-forces.html",
     {"title": "Forces & Equilibrium Deck", "short": "M1 Forces", "bar": "Forces & equilibrium", "code": "9709 · Paper 4 · Ch 1", "key": "deck-9709-m1-forces"}),
    (kinematics, "deck-maths-m1-kinematics.html",
     {"title": "Kinematics Deck", "short": "M1 Kinematics", "bar": "Kinematics", "code": "9709 · Paper 4 · Ch 2", "key": "deck-9709-m1-kinematics"}),
    (newton, "deck-maths-m1-newton.html",
     {"title": "Newton's Laws Deck", "short": "M1 Newton", "bar": "Newton's laws of motion", "code": "9709 · Paper 4 · Ch 3", "key": "deck-9709-m1-newton"}),
    (momentum, "deck-maths-m1-momentum.html",
     {"title": "Momentum Deck", "short": "M1 Momentum", "bar": "Momentum", "code": "9709 · Paper 4 · Ch 4", "key": "deck-9709-m1-momentum"}),
    (energy, "deck-maths-m1-energy.html",
     {"title": "Work, Energy & Power Deck", "short": "M1 Energy", "bar": "Work, energy & power", "code": "9709 · Paper 4 · Ch 5", "key": "deck-9709-m1-energy"}),
]


def write():
    for fn, out, meta in DECKS:
        cards, F, Q = fn()
        tech = next(c for c in M.build() if c["id"] == "tech")  # whole-paper exam technique, kept from the old P4 deck
        cards.insert(next(i for i, c in enumerate(cards) if c["id"] == "pr"), tech)
        topic = meta["bar"]
        for c in cards:  # one contents group for the topic's own concept + example cards
            if c["group"] not in ("Start", "Exam", "Practice", "Summary"):
                c["group"] = topic
        html = engine.render(meta, cards, F, Q, math=True).replace("<b>Paper 1 quiz</b>", "<b>Topic quiz</b>")
        (HERE / out).write_text(unique_markers(html), encoding="utf8")
        we = sum(c["kind"] == "Worked example" for c in cards)
        pqn = sum(c["body"].count('class="pq"') for c in cards)
        print(out, len(cards), "cards,", we, "WE,", pqn, "PQ,", len(F), "flash,", len(Q), "quiz")


if __name__ == "__main__":
    write()
