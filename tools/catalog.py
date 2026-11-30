"""Every deck in the Revision app, one topic per deck, all in the standard (Mechanics) format.
Builds all deck HTML into tools/ and regenerates the subject shelves in revision-hub.html.

Usage: python3 catalog.py      then python3 app_build.py ../mathjax/tex-svg.js

To add a deck: build its Parts (see standard.py), call add(...) with the deck's subject, paper,
chapter number and file name. The hub tile is generated from the same entry."""
import re, json, html, pathlib
import standard
from standard import Parts, HERE
from engine import card

DECKS = []   # hub entries, in shelf order


def add(subject, tab, parts, info, out, local):
    stats = parts.render(info, out)
    DECKS.append(dict(subject=subject, tab=tab, ch=info["ch"], title=info["title"], local=local, out=out,
                      paper=info["paper"], **stats))
    print(f"{local:28} {stats['cards']:3} cards {stats['we']:2} WE {stats['pq']:2} PQ "
          f"{stats['flash']:3} flash {stats['quiz']:2} quiz  migrate {stats['migrate']}")


def regroup(items, name):
    return [(name, c) for _, c in items]


# =================================================================== Economics 9708
def economics():
    import bei, price
    flash1 = json.loads((HERE / "data/ch1-flash.json").read_text(encoding="utf8"))
    p = Parts.of("deck-9708-ch1", bei.build(), flash1, bei.QUIZ)
    p.exam = [c for c in p.exam if c["id"] != "ex1"]  # generic essay marking: lives in the Essay technique deck
    add("econ", None, p, dict(title="Basic economic ideas &amp; resource allocation", bar="Basic economic ideas",
                              short="Econ Ch1", syl="9708", paper="AS", subject="Economics", ch=1, math=False),
        "deck-econ-ch1.html", "econ-ch1.html")

    flash2 = json.loads((HERE / "data/ch2-flash.json").read_text(encoding="utf8")) + price.EXTRA_FLASH
    p = Parts.of("deck-9708-ch2", price.build(), flash2, price.QUIZ)
    add("econ", None, p, dict(title="The price system &amp; the microeconomy", bar="The price system",
                              short="Econ Ch2", syl="9708", paper="AS", subject="Economics", ch=2),
        "deck-econ-ch2.html", "econ-ch2.html")

    import gov_micro
    p = Parts.of("deck-9708-ch3", gov_micro.build(), gov_micro.FLASH, gov_micro.QUIZ)
    add("econ", None, p, dict(title="Government microeconomic intervention", bar="Government intervention",
                              short="Econ Ch3", syl="9708", paper="AS", subject="Economics", ch=3),
        "deck-econ-ch3.html", "econ-ch3.html")


# =================================================================== Physics 9702
def physics():
    import phys_ch1, phys_ch2, phys_ch3, phys_ch4, phys_ch5, phys_deformation as P6
    import phys_graphs as G, phys_definitions as D

    g = Parts.of("deck-9702-graphs", G.build(), G.FLASH, G.QUIZ, fig520=True)
    d = Parts.of("deck-9702-defs", D.build(), D.FLASH, D.QUIZ)
    gcards = {c["id"]: c for c in G.build()}
    dcards = {c["id"]: c for c in D.build()}

    def defcard(*ids):
        """Definitions from Afiq's sheet as the chapter's first concept card(s), relabelled for the chapter deck."""
        out = []
        for i in ids:
            c = dict(next(c for _, c in d.concepts if c["id"] == i))
            c["body"] = re.sub(r"<i>Ch \d+</i>", "<i>exam wording</i>", c["body"])
            if c["kind"] == "Definitions":
                c["body"] = re.sub(r"<h2>.*?</h2>", "<h2>Definitions to learn word for word</h2>", c["body"], count=1)
                c["title"] = "Definitions to learn"
            c["kind"] = "Concept"
            out.append(("Definitions", c))
        d.concepts = [x for x in d.concepts if x[1]["id"] not in ids]
        return out

    def gmist(*idx):
        lis = re.findall(r"<li>.*?</li>", gcards["mist"]["body"], re.S)
        return ("Graph mistakes", "<ul>" + "".join(lis[i] for i in idx) + "</ul>")

    def dmist(*idx):
        rows = re.findall(r"<tr><td.*?</tr>", dcards["mist"]["body"], re.S)
        return ("Definition mistakes", '<div class="tw"><table><tr><th>Mistake</th><th>Fix</th></tr>'
                + "".join(rows[i] for i in idx) + "</table></div>")

    def gsum(*idx):
        rows = re.findall(r"<tr><td.*?</tr>", gcards["sum"]["body"], re.S)
        return ("Graphs", '<div class="tw"><table><tr><th>Situation</th><th>Key graph feature</th></tr>'
                + "".join(rows[i] for i in idx) + "</table></div>")

    def gflash(*topics):
        return [f for f in g.flash if f[0] in topics], [q for q in g.quiz if q["s"] in topics]

    def dflash(chs, label):
        f = [[label] + x[1:] for x in d.flash if x[0] in chs]
        q = [dict(x, s=label) for x in d.quiz if x["s"] in chs]
        return f, q

    dpq = {n: d.pqs[n - 1] for n in range(1, len(d.pqs) + 1)}
    gpq = {n: g.pqs[n - 1] for n in range(1, len(g.pqs) + 1)}
    used_d = set()

    def info(ch, title, bar, short):
        return dict(title=title, bar=bar, short=short, syl="9702", paper="AS", subject="Physics", ch=ch)

    # ---- Ch 1 Physical quantities & units (+ measurement definitions, estimates)
    p = Parts.of("deck-9702-ch1", phys_ch1.build(), phys_ch1.FLASH, phys_ch1.QUIZ)
    p.concepts = defcard("ch1-0", "est", "ch2-0") + p.concepts
    f, q = dflash(("Ch 1", "Ch 2"), "Definitions"); p.flash += f; p.quiz += q
    f, q = dflash(("Estimate",), "Estimates"); p.flash += f
    add("phys", None, p, info(1, "Physical quantities &amp; units", "Physical quantities & units", "Phys Ch1"),
        "deck-phys-ch1.html", "phys-ch1.html")

    # ---- Ch 2 Kinematics (+ kinematics, free-fall and drag graphs)
    p = Parts.of("deck-9702-ch2", phys_ch2.build(), phys_ch2.FLASH, phys_ch2.QUIZ, fig520=True)
    c2 = {c["id"]: c for _, c in p.concepts}
    dc = defcard("ch3-0")
    notes = "".join(standard.div_blocks(c2["defs"]["body"], "note tip")) + "".join(standard.div_blocks(c2["defs"]["body"], "note link"))
    dc[0][1]["body"] += notes
    heavier = "".join(b for b in standard.div_blocks(c2["term"]["body"], "note link") + standard.div_blocks(c2["term"]["body"], "note tip"))
    rexp = dict(gcards["r-explain"]); rexp["body"] = rexp["body"].replace(*standard.FIG520) + heavier
    gc = {c["id"]: c for _, c in g.concepts}
    gbig = dict(g.start[0], kind="Concept")
    p.concepts = (dc
                  + [("Motion graphs", x) for x in [gbig] + [gc[i] for i in ("k-st", "k-tan", "k-vt", "k-chg", "k-area", "k-at", "k-trio")]]
                  + [("SUVAT", c2["suvat"]), ("SUVAT", c2["stop"])]
                  + [("Free fall", c2["ff"])] + [("Free fall", gc[i]) for i in ("f-ff", "f-up", "f-bounce", "f-lin")]
                  + [("Air resistance", gc["r-drag"]), ("Air resistance", rexp)] + [("Air resistance", gc[i]) for i in ("r-sky", "r-fluid", "r-airliq")]
                  + [("Projectiles", c2["proj"]), ("Projectiles", c2["range"]), ("Projectiles", gc["f-proj"])])
    p.wes += g.take_wes("we1", "we2")
    p.pqs += [gpq[n] for n in (1, 2, 3, 4, 5, 11)]
    p.mistakes.append(gmist(0, 1, 3, 4, 5, 6, 7, 9))
    p.summary.append(gsum(0, 1, 2, 3, 4, 5, 6))
    f, q = gflash("Kinematics", "Free fall", "Projectile", "Drag"); p.flash += f; p.quiz += q
    f, q = dflash(("Ch 3",), "Definitions"); p.flash += f; p.quiz += q
    add("phys", None, p, info(2, "Kinematics", "Kinematics", "Phys Ch2"), "deck-phys-ch2.html", "phys-ch2.html")

    # ---- Ch 3 Dynamics (+ momentum and force graphs)
    p = Parts.of("deck-9702-ch3", phys_ch3.build(), phys_ch3.FLASH, phys_ch3.QUIZ, fig520=True)
    p.concepts = defcard("ch4-0") + p.concepts + [("Graphs", gc[i]) for i in ("d-fa", "d-pt", "d-ft", "d-step", "d-coll")]
    p.wes += g.take_wes("we3", "we3b")
    p.pqs += [gpq[n] for n in (6, 7, 8)] + [dpq[1]]; used_d.add(1)
    p.mistakes += [gmist(2), dmist(7)]
    p.summary.append(gsum(7, 8))
    f, q = gflash("Dynamics"); p.flash += f; p.quiz += q
    f, q = dflash(("Ch 4",), "Definitions"); p.flash += f; p.quiz += q
    add("phys", None, p, info(3, "Dynamics", "Dynamics", "Phys Ch3"), "deck-phys-ch3.html", "phys-ch3.html")

    # ---- Ch 4 Forces, density & pressure
    p = Parts.of("deck-9702-ch4", phys_ch4.build(), phys_ch4.FLASH, phys_ch4.QUIZ)
    p.concepts = defcard("ch5-0") + p.concepts + [("Graphs", gc["p-press"])]
    p.wes += d.take_wes("we1")
    p.mistakes.append(dmist(0))
    p.summary.append(gsum(9))
    f, q = gflash("Pressure"); p.flash += f; p.quiz += q
    f, q = dflash(("Ch 5",), "Definitions"); p.flash += f; p.quiz += q
    add("phys", None, p, info(4, "Forces, density &amp; pressure", "Forces, density & pressure", "Phys Ch4"),
        "deck-phys-ch4.html", "phys-ch4.html")

    # ---- Ch 5 Work, energy & power
    p = Parts.of("deck-9702-ch5", phys_ch5.build(), phys_ch5.FLASH, phys_ch5.QUIZ, fig520=True)
    p.concepts = defcard("ch6-0") + p.concepts + [("Graphs", gc[i]) for i in ("w-fs", "w-eh", "w-et", "w-kev", "w-pow")]
    p.wes += g.take_wes("we4")
    p.pqs += [gpq[n] for n in (9, 10)] + [dpq[2]]; used_d.add(2)
    p.mistakes += [gmist(8), dmist(3)]
    p.summary.append(gsum(10, 11))
    f, q = gflash("Energy", "Power"); p.flash += f; p.quiz += q
    f, q = dflash(("Ch 6",), "Definitions"); p.flash += f; p.quiz += q
    add("phys", None, p, info(5, "Work, energy &amp; power", "Work, energy & power", "Phys Ch5"),
        "deck-phys-ch5.html", "phys-ch5.html")

    # ---- Ch 6 Deformation of solids
    p = Parts.of("deck-9702-deformation", P6.build(), P6.FLASH, P6.QUIZ, fig520=True)
    p.concepts = defcard("ch9-0") + p.concepts
    p.pqs += [dpq[3]]; used_d.add(3)
    p.mistakes.append(dmist(1))
    f, q = dflash(("Ch 9",), "Definitions"); p.flash += f; p.quiz += q
    add("phys", None, p, info(6, "Deformation of solids", "Deformation of solids", "Phys Ch6"),
        "deck-phys-deformation.html", "phys-deformation.html")

    # ---- Definitions for chapters that don't have a deck yet (waves → d.c. circuits)
    rest = Parts("deck-9702-defs")
    rest.start = d.start
    rest.concepts = []
    for g_, c in d.concepts:
        c = dict(c, body=re.sub(r"<i>Ch \d+</i>", "<i>exam wording</i>", c["body"]))
        c["body"] = re.sub(r"<h2>Chapter \d+: ", "<h2>", c["body"])
        rest.concepts.append((re.sub(r"^Ch \d+ · ", "", g_), c))
    rest.wes = d.wes
    names = {"Ch 14": "Waves", "Ch 15": "Superposition", "Ch 17": "Electric fields", "Ch 19": "Current", "Ch 20": "D.C. circuits"}
    rest.pqs = [(re.sub(r"Ch \d+", lambda m: names.get(m.group(0), m.group(0)), b, count=1), k, n)
                for n2, (b, k, n) in dpq.items() if n2 not in used_d]
    rest.mistakes = [dmist(2, 4, 5, 6)]
    rest.summary = d.summary
    keep = {"Ch 14", "Ch 15", "Ch 17", "Ch 19", "Ch 20", "Compare"}
    rest.flash = [[names.get(f[0], f[0])] + f[1:] for f in d.flash if f[0] in keep]
    rest.quiz = [dict(q, s=names.get(q["s"], q["s"])) for q in d.quiz if q["s"] in keep]
    rest.cover = d.cover
    add("phys", "later", rest, dict(title="Definitions · Waves to D.C. circuits", bar="Definitions: later chapters",
                                    short="Phys Defs", syl="9702", paper="AS", subject="Physics", ch="later", big="Def", codetail="Definitions",
                                    lede="Exact mark-scheme wording for the chapters that don't have their own deck yet. "
                                         "Each set moves into its chapter's deck when that deck is built.",
                                    chips=["Waves", "Superposition", "Electric fields", "Current", "D.C. circuits"], math=False),
        "deck-phys-defs.html", "phys-defs.html")


# =================================================================== Maths 9709 · Paper 4 Mechanics
def mechanics():
    import m1_topics as T, m1_mechanics as M
    tech = next(c for c in M.build() if c["id"] == "tech")
    info = lambda ch, title, bar, short: dict(title=title, bar=bar, short=short, syl="9709", paper="Paper 4",
                                              subject="Mechanics", ch=ch)
    specs = [
        (T.forces, "deck-9709-m1-forces", 1, "Forces &amp; equilibrium", "Forces & equilibrium", "M1 Forces", "maths-m1-forces.html"),
        (T.kinematics, "deck-9709-m1-kinematics", 2, "Kinematics", "Kinematics", "M1 Kinematics", "maths-m1-kinematics.html"),
        (T.newton, "deck-9709-m1-newton", 3, "Newton's laws of motion", "Newton's laws of motion", "M1 Newton", "maths-m1-newton.html"),
        (T.momentum, "deck-9709-m1-momentum", 4, "Momentum", "Momentum", "M1 Momentum", "maths-m1-momentum.html"),
        (T.energy, "deck-9709-m1-energy", 5, "Work, energy &amp; power", "Work, energy & power", "M1 Energy", "maths-m1-energy.html"),
    ]
    for fn, key, ch, title, bar, short, local in specs:
        cards, F, Q = fn()
        p = Parts.of(key, cards, F, Q)
        p.concepts = regroup(p.concepts, bar)
        p.exam.append(tech)
        if fn is T.newton:  # the pulley deck is part of Newton's laws (connected particles)
            import m4_pulley as R
            r = Parts.of("deck-9709-pulley", R.build(), R.FLASH, R.QUIZ)
            p.concepts = regroup(p.concepts, "Newton's laws") + [("Force on a pulley", c) for c in r.start] + regroup(r.concepts, "Force on a pulley")
            p.wes += r.wes
            p.pqs += r.pqs
            p.mistakes += [("Force on a pulley", h) for _, h in r.mistakes]
            p.summary += [("Force on a pulley", h) for _, h in r.summary]
            p.flash += r.flash; p.quiz += r.quiz
        add("maths", "m1", p, info(ch, title, bar, short), local.replace("maths-", "deck-maths-"), local)


# =================================================================== Maths 9709 · Paper 1 (split by syllabus topic)
def pure1():
    import p1_pure as P1
    from p3_extra import pq
    cards = P1.build()
    src = Parts.of("deck-9709-p1", cards, P1.FLASH, P1.QUIZ)
    byid = {c["id"]: c for c in cards}
    words, tech = byid["words"], byid["tech"]
    big_rows = re.findall(r"<tr><td.*?</tr>", byid["big"]["body"], re.S)
    trap_rows = re.findall(r"<tr><td.*?</tr>", byid["traps"]["body"], re.S)
    sheet_rows = re.findall(r"<tr><td.*?</tr>", byid["sheet"]["body"], re.S)
    last_line = standard.div_blocks(byid["sheet"]["body"], "note tip")
    weak = {1: "Discriminant inequalities: marks lost in all three tracked P1 papers. Bracket \\(k\\)-terms and finish with the inequality.",
            2: "Ranges: write the range in terms of \\(f(x)\\), and match \\(f^{-1}\\)'s sign to the domain.",
            3: "Coordinate algebra: finishing the simultaneous equations is where the tracked marks went.",
            5: "Missing solutions: transform the interval first, then list every candidate.",
            6: "Linked AP/GP questions: set up both conditions before solving."}
    extra = {4: [pq("Sector", 4, "A sector \\(OAB\\) has radius 8 cm and angle 1.2 radians. Find its perimeter and its area.",
                    "Arc \\(= 8(1.2) = 9.6\\) cm, so perimeter \\(= 8 + 8 + 9.6 = 25.6\\) cm. Area \\(= \\tfrac12(8^2)(1.2) = 38.4\\ \\text{cm}^2\\)."),
                 pq("Arc and area", 4, "A sector has arc length 15 cm and area 60 cm². Find the radius and the angle in radians.",
                    "\\(A = \\tfrac12 r s\\): \\(60 = \\tfrac12 r(15) \\Rightarrow r = 8\\) cm. \\(\\theta = s/r = 15/8 = 1.875\\) rad.")]}
    topics = [
        # ch, group, flash topic, title, short, PQ numbers, trap rows, sheet rows
        (1, "1.1 Quadratics", "Quadratics", "Quadratics", "P1 Quadratics", (1, 2, 3), (0, 1), (0,)),
        (2, "1.2 Functions", "Functions", "Functions", "P1 Functions", (4, 5), (2, 3), (1,)),
        (3, "1.3 Coordinate geometry", "Coordinates", "Coordinate geometry", "P1 Coordinates", (6, 7), (4,), (2, 3)),
        (4, "1.4 Circular measure", "Circular measure", "Circular measure", "P1 Radians", (8,), (5,), (4,)),
        (5, "1.5 Trigonometry", "Trig", "Trigonometry", "P1 Trig", (9, 10), (6, 7), (5,)),
        (6, "1.6 Series", "Series", "Series", "P1 Series", (11, 12, 13), (8,), (6,)),
        (7, "1.7 Differentiation", "Differentiation", "Differentiation", "P1 Diff", (14, 15), (9,), (7,)),
        (8, "1.8 Integration", "Integration", "Integration", "P1 Integration", (16, 17), (9, 10, 11), (8,)),
    ]
    for ch, grp, top, title, short, pqn, ti, si in topics:
        name = title.lower().split()[0]
        key = f"deck-9709-p1-{name}"
        row = re.findall(r"<td[^>]*>(.*?)</td>", big_rows[ch - 1], re.S)
        note = f'<div class="note trap"><b>Your weak spot</b>{weak[ch]}</div>' if ch in weak else ""
        bigc = card("big", "Start", "The big picture", "Overview", f"""
<h2>The core tool: {row[2]}</h2>
<p class="lede">Syllabus {row[0].split()[0]} · your notes {row[1]}. Paper 1: 75 marks in 1 h 50 min, about 1.4 min per mark.</p>{note}""", sec="Start")
        p = Parts(key)
        p.start = [bigc, words]
        p.concepts = [(title, c) for g, c in src.concepts if g == grp]
        p.wes = [w for w in src.wes if w[0]["group"] == grp]
        p.pqs = [src.pqs[n - 1] for n in pqn] + [(b, key, "-") for b in extra.get(ch, [])]
        p.mistakes = [(None, '<h2>Where the marks go in this topic</h2><div class="tw"><table><tr><th>Mistake</th><th>Fix</th></tr>'
                       + "".join(trap_rows[i] for i in ti) + "</table></div>")]
        p.exam = [tech]
        p.summary = [(None, '<h2>Learn these</h2><div class="tw"><table><tr><th>Topic</th><th>Must know</th></tr>'
                      + "".join(sheet_rows[i] for i in si) + "</table></div>" + "".join(last_line))]
        p.flash = [f for f in src.flash if f[0] in (top, "Exam")]
        p.quiz = [q for q in src.quiz if q["s"] == top]
        add("maths", "p1", p, dict(title=title, bar=title, short=short, syl="9709", paper="Paper 1",
                                   subject="Pure Mathematics 1", ch=ch),
            f"deck-maths-p1-{name}.html", f"maths-p1-{name}.html")


# =================================================================== Maths 9709 · Paper 3 (split by chapter)
def pure3():
    import p3_core as P3, p3_extra as X
    src = Parts.of("deck-9709-p3-ch1-5", P3.build(), P3.FLASH, P3.QUIZ)
    traps = standard.div_blocks(next(c for c in P3.build() if c["id"] == "traps")["body"], "note trap")
    sheet = next(c for c in P3.build() if c["id"] == "sheet")["body"]
    rows = re.findall(r"<tr><td.*?</tr>", sheet, re.S)
    timing = '<div class="note tip"><b>Timing</b>Paper 3: 75 marks in 1 h 50 min ≈ 1.5 min per mark.</div>'
    chapters = [
        # ch, group in source, flash/quiz topic, title, bar, short, WEs, PQ numbers, trap idx, sheet rows, local
        (1, "1 Algebra", "Algebra", "Algebra", "Algebra", "P3 Algebra", ("we1",), (1, 2), (0, 1), (0, 1, 2), "maths-p3-algebra.html"),
        (2, "2 Logs & exp", "Logs", "Logarithmic &amp; exponential functions", "Logs & exponentials", "P3 Logs", ("we2",), (3, 4), (2,), (3,), "maths-p3-logs.html"),
        (3, "3 Trig", "Trig", "Trigonometry", "Trigonometry", "P3 Trig", ("we3",), (5,), (3,), (4, 5), "maths-p3-trig.html"),
        (4, "4 Differentiation", "Diff", "Differentiation", "Differentiation", "P3 Diff", ("we4",), (6,), (4,), (6, 7), "maths-p3-diff.html"),
        (5, "5 Integration", "Int", "Integration", "Integration", "P3 Integration", ("we5",), (7,), (5,), (8, 9), "maths-p3-integration.html"),
    ]
    for ch, grp, top, title, bar, short, wes, pqn, ti, si, local in chapters:
        key = "deck-9709-p3-" + local.split("-")[-1].replace(".html", "")
        p = Parts(key)
        p.start = [X.BIG[ch]]
        p.concepts = [(bar, c) for g, c in src.concepts if g == grp]
        p.wes = [w for w in src.wes if w[0]["id"] in wes] + [(c, key, c["id"]) for c in X.WES.get(ch, [])]
        p.pqs = [src.pqs[n - 1] for n in pqn] + [(b, key, "-") for b in X.PQS.get(ch, [])]
        p.mistakes = [(None, "<h2>Where the marks go in this topic</h2>" + "".join(traps[i] for i in ti))]
        p.summary = [(None, '<h2>Everything to remember</h2><div class="tw"><table><tr><th>Idea</th><th>Key result</th></tr>'
                      + "".join(rows[i] for i in si) + "</table></div>" + timing)]
        p.flash = [f for f in src.flash if f[0] == top]
        p.quiz = [q for q in src.quiz if q["s"] == top]
        add("maths", "p3", p, dict(title=title, bar=bar, short=short, syl="9709", paper="Paper 3",
                                   subject="Pure Mathematics 3", ch=ch, lede=X.LEDE[ch]),
            local.replace("maths-", "deck-maths-"), local)


# =================================================================== Maths 9709 · Paper 5 Statistics
def stats():
    import s1_data, s1_pc, s1_prob, s1_drv, s1_normal
    for mod, ch, title, bar, short, name in [
        (s1_data, 1, "Representation of data", "Representation of data", "S1 Data", "data"),
        (s1_pc, 2, "Permutations &amp; combinations", "Permutations & combinations", "S1 P&C", "pc"),
        (s1_prob, 3, "Probability", "Probability", "S1 Probability", "prob"),
        (s1_drv, 4, "Discrete random variables", "Discrete random variables", "S1 DRV", "drv"),
        (s1_normal, 5, "The normal distribution", "The normal distribution", "S1 Normal", "normal"),
    ]:
        p = Parts.of(f"deck-9709-s1-{name}", mod.build(), mod.FLASH, mod.QUIZ)
        add("maths", "s1", p, dict(title=title, bar=bar, short=short, syl="9709", paper="Paper 5",
                                   subject="Probability &amp; Statistics 1", ch=ch),
            f"deck-maths-s1-{name}.html", f"maths-s1-{name}.html")


# =================================================================== cross-topic decks (kept as they are)
def cross_topic():
    import essay, essaybank
    essay.write()
    essaybank.write()


# =================================================================== hub shelves
def tile(dk, big=None):
    d = ", ".join(re.sub(r"&(?!amp;)", "&amp;", c) for c in dk["chips"])
    return (f'<a class="tile" href="{dk["local"]}"><span class="big">{big or dk["ch"]}</span>'
            f'<span class="k">Deck · {dk["paper"]}</span><b>Ch {dk["ch"]} · {dk["title"]}</b>'
            f'<span class="d">{d} · {dk["cards"]} cards · {dk["we"]} worked examples · {dk["pq"]} practice Qs</span></a>')


def grid(tiles, empty):
    if not tiles:
        return f'<div class="empty">{empty}</div>'
    return '<div class="grid">\n        ' + "\n        ".join(tiles) + "\n      </div>"


def write_hub():
    hub = (HERE / "revision-hub.html").read_text(encoding="utf8")
    by = lambda s, t=None: [tile(d) for d in DECKS if d["subject"] == s and d["tab"] == t]
    econ = f"""<section style="--c:var(--econ)">
    <div class="sh"><h2>Economics</h2><span class="code">9708</span></div>
    {grid(by("econ"), "No decks yet. Try <code>/deck econ government microeconomic intervention</code>")}
    <h3 class="xh">Essays · all topics</h3>
    <div class="grid">
      <a class="tile" href="https://claude.ai/code/artifact/31acac57-ce47-4e2f-9fb6-be4a409e475c" target="_blank" rel="noopener"><span class="big">P2</span><span class="k">Deck · Essays</span><b>Essay technique</b><span class="d">Marking, structure, PEEL paragraphs, evaluation, conclusions · 19 cards</span></a>
      <a class="tile" href="econ-essay-bank.html"><span class="big">11</span><span class="k">Deck · Essay Bank</span><b>Model essays, every topic</b><span class="d">What to recycle + model answers for all 11 topics · add more with /deck essay</span></a>
    </div>
  </section>"""
    later = [d for d in DECKS if d["subject"] == "phys" and d["tab"] == "later"][0]
    phys = f"""<section style="--c:var(--phys)">
    <div class="sh"><h2>Physics</h2><span class="code">9702</span></div>
    {grid(by("phys"), "No decks yet.")}
    <h3 class="xh">Chapters without a deck yet</h3>
    <div class="grid">
      <a class="tile" href="{later['local']}"><span class="k">Definitions · {later['paper']}</span><b>Waves → D.C. circuits</b><span class="d">Waves, superposition, electric fields, current, d.c. circuits · each set moves into each chapter's deck when it's built</span></a>
    </div>
  </section>"""
    tabs = [("p1", "Pure 1", "No Pure 1 decks yet."),
            ("p3", "Pure 3", "No Pure 3 decks yet."),
            ("m1", "Mechanics", "No Mechanics decks yet."),
            ("s1", "Statistics", "No Statistics decks yet.")]
    panels = "\n".join(f"""    <div class="panel" role="tabpanel" id="p-{t}" aria-labelledby="t-{t}" data-panel="{t}">
      {grid(by("maths", t), e)}
    </div>""" for t, _, e in tabs)
    buttons = "\n".join(f'      <button type="button" role="tab" id="t-{t}" aria-controls="p-{t}" data-tab="{t}">{n}</button>' for t, n, _ in tabs)
    maths = f"""<section style="--c:var(--maths)">
    <div class="sh"><h2>Mathematics</h2><span class="code">9709</span></div>
    <div class="tabs" role="tablist" aria-label="Maths papers" data-tabs="maths">
{buttons}
    </div>
{panels}
  </section>"""
    secs = re.findall(r"<section style=\"--c:var\(--(\w+)\)\">.*?</section>", hub, re.S)
    new = {"econ": econ, "phys": phys, "maths": maths}
    hub = re.sub(r"<section style=\"--c:var\(--(econ|phys|maths)\)\">.*?</section>", lambda m: new[m.group(1)], hub, flags=re.S)
    if ".xh{" not in hub:
        hub = hub.replace("</style>", ".xh{font:600 12px/1.4 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:18px 0 8px}\n</style>", 1)
    (HERE / "revision-hub.html").write_text(hub, encoding="utf8")


def build_all():
    economics(); physics(); pure1(); pure3(); mechanics(); stats(); cross_topic()
    write_hub()
    (HERE / "data/decks.json").write_text(json.dumps(
        {d["out"]: d["local"] for d in DECKS}, indent=1), encoding="utf8")


if __name__ == "__main__":
    build_all()
