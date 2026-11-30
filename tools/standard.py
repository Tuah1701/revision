"""One format for every deck (the Mechanics layout).

Every deck is a single topic and runs in this order:
  Start      Cover (standard template) · Big picture / overview cards
  <subtopic> Concept cards (one contents group per subtopic; the topic name if there's only one)
  Worked examples   numbered "Worked example 1, 2, ..."
  Exam       Common mistakes (one card) · exam-technique card if the paper has one
  Practice   Practice questions (one card, Q1..Qn, Reveal all) · Past paper questions (optional)
  Summary    Summary card
and the quiz sheet is called "Topic quiz".

Decks are assembled from the existing deck modules: Parts.of() splits a module's cards into those
slots, parts from several modules can be merged (e.g. graphs into each Physics chapter), and
Parts.render() writes the finished HTML. Handwritten working (stored per deck key + card id) is
copied across automatically when a worked example or practice question moves deck or card."""
import re, json, pathlib, html as html_mod
import engine
from engine import card
from fixids import unique_markers

HERE = pathlib.Path(__file__).parent
FIG520 = ('<figure class="dg">', '<figure class="dg" style="max-width:520px">')


def div_blocks(body, cls):
    """Every top-level <div class="cls">...</div> in body (balanced over nested divs)."""
    out, i, pat = [], 0, f'<div class="{cls}">'
    while True:
        s = body.find(pat, i)
        if s < 0:
            return out
        depth = 0
        for m in re.finditer(r"<div\b|</div>", body[s:]):
            depth += 1 if m.group(0) == "<div" else -1
            if depth == 0:
                e = s + m.end()
                break
        out.append(body[s:e])
        i = e


def strip_h2(body):
    return re.sub(r"^\s*<h2>.*?</h2>\s*", "", body, count=1, flags=re.S)


class Parts:
    def __init__(self, key):
        self.key = key
        self.start = []        # overview cards after the cover
        self.cover = None
        self.concepts = []     # (subgroup, card)
        self.wes = []          # (card, src_key, src_id)
        self.mistakes = []     # (heading or None, html)
        self.exam = []         # exam-technique cards
        self.pqs = []          # (html, src_key, src_note_id)
        self.past = None
        self.summary = []      # (heading or None, html)
        self.flash, self.quiz = [], []

    # ------------------------------------------------------------ split an existing deck
    @classmethod
    def of(cls, key, cards, flash=(), quiz=(), fig520=False):
        p = cls(key)
        for c in cards:
            c = dict(c)
            if fig520:
                c["body"] = c["body"].replace(*FIG520)
            kind, cid = c["kind"], c["id"]
            if kind == "Cover":
                p.cover = c
            elif kind == "Worked example":
                p.wes.append((c, key, cid))
            elif kind in ("Traps", "Mistakes", "Common mistakes") or cid in ("traps", "mist"):
                p.mistakes.append((None, c["body"]))
            elif kind in ("Exam", "Strategy"):
                p.exam.append(c)
            elif kind == "Past papers":
                p.past = c
            elif kind == "Practice":
                for i, b in enumerate(div_blocks(c["body"], "pq")):
                    p.pqs.append((b, key, f"{cid}-q{i + 1}"))
            elif kind == "Summary" and c["group"] == "Summary":
                p.summary.append((None, c["body"]))
            elif c["group"] == "Start":
                p.start.append(c)
            else:
                p.concepts.append((c["group"], c))
        p.flash, p.quiz = list(flash), list(quiz)
        return p

    # ------------------------------------------------------------ pick out pieces
    def take_concepts(self, *ids):
        got = [x for x in self.concepts if x[1]["id"] in ids]
        self.concepts = [x for x in self.concepts if x[1]["id"] not in ids]
        got.sort(key=lambda x: ids.index(x[1]["id"]))
        return got

    def take_wes(self, *ids):
        got = [x for x in self.wes if x[0]["id"] in ids]
        self.wes = [x for x in self.wes if x[0]["id"] not in ids]
        return got

    def take_pqs(self, *nums):  # 1-based positions in this deck's practice list
        got = [self.pqs[n - 1] for n in nums]
        self.pqs = [x for i, x in enumerate(self.pqs) if i + 1 not in nums]
        return got

    # ------------------------------------------------------------ build
    def render(self, info, out):
        """info: title, bar, short, syl ('9709'), paper ('Paper 4' / 'AS'), ch, lede, chips(optional), math"""
        topic = info["bar"]
        groups = []
        for g, _ in self.concepts:
            if g not in groups:
                groups.append(g)
        single = len(groups) <= 1
        C, migrate, used = [], [], set()

        def uid(cid):
            base, n = cid, 2
            while cid in used:
                cid = f"{base}-{n}"; n += 1
            used.add(cid)
            return cid

        nconcept = len(self.concepts)
        nwe, npq = len(self.wes), len(self.pqs)
        chips = info.get("chips") or (groups if not single else [c["title"] for _, c in self.concepts][:4])
        chips = [re.sub(r"^\d+(\.\d+)?\s+", "", g) for g in chips]
        lede = info.get("lede")
        if lede is None and self.cover:
            m = re.search(r'<p class="lede">(.*?)</p>', self.cover["body"], re.S)
            lede = m.group(1) if m else ""
        st = "".join(f"<div><b>{n}</b>{w}</div>" for n, w in
                     ((nconcept, "concept cards"), (nwe, "worked examples"), (npq, "practice Qs")))
        C.append(card(uid("cover"), "Start", html_mod.unescape(info["title"]), "Cover", f"""
<p class="sec" style="margin:0">CAIE {info['syl']} · {info['paper']} · {info['subject']}</p>
<p class="cover-k">{info.get('big') or 'Ch ' + str(info['ch'])}</p>
<h1>{info['title']}</h1>
<p class="lede">{lede}</p>
<div class="stat">{st}</div>
<div class="chain">{''.join(f'<span>{c}</span>' for c in chips)}</div>
<p><a href="index.html">Open Revision Hub</a></p>
<div class="swipehint">Swipe or use the arrows · tap ☰ for contents</div>""", sec="Start"))
        for c in self.start:
            C.append(dict(c, id=uid(c["id"]), group="Start", sec="Start"))
        for g, c in self.concepts:
            g2 = topic if single else g
            C.append(dict(c, id=uid(c["id"]), group=g2, sec=g2, kind=c["kind"] if c["kind"] in ("Concept", "Definitions", "Comparison") else "Concept"))
        for i, (c, sk, sid) in enumerate(self.wes, 1):
            nid = uid(c["id"])
            title = re.sub(r"^Example\s*\d+\s*[:·]\s*", "", c["title"])
            title = title[:1].upper() + title[1:]
            c = dict(c, body=re.sub(r"<h2>\s*(Worked )?[Ee]xample\s*\d+\s*[:·]\s*", "<h2>", c["body"], count=1))
            C.append(dict(c, id=nid, group="Worked examples", sec=f"Worked example {i}", title=title))
            if (sk, sid) != (self.key, nid):
                migrate.append([f"{sk}:note:{sid}", f"{self.key}:note:{nid}"])
        if self.mistakes:
            body = ""
            for j, (h, html) in enumerate(self.mistakes):
                if j == 0 and h is None:
                    body += html
                else:
                    body += (f"<h3>{h}</h3>" if h else "") + strip_h2(html)
            C.append(card(uid("traps"), "Exam", "Common mistakes", "Mistakes", body, sec="Exam"))
        for c in self.exam:
            C.append(dict(c, id=uid(c["id"]), group="Exam", sec="Exam", kind="Exam"))
        if self.pqs:
            pid = uid("pr")
            qs = []
            for i, (b, sk, snid) in enumerate(self.pqs, 1):
                def lab(m):
                    t = re.sub(r"^Q\d+\s*·?\s*", "", m.group(2)).strip()
                    return f"{m.group(1)}Q{i}{' · ' + t if t else ''}</span>"
                qs.append(re.sub(r'(<div class="qh"><span>)(.*?)</span>', lab, b, count=1))
                if snid != "-" and (sk, snid) != (self.key, f"{pid}-q{i}"):
                    migrate.append([f"{sk}:note:{snid}", f"{self.key}:note:{pid}-q{i}"])
            C.append(card(pid, "Practice", "Practice questions", "Practice",
                          f'\n<h2>Practice questions · {topic}</h2>\n<button class="btn" type="button" data-revealall>Reveal all answers</button>\n'
                          + "\n".join(qs), sec="Practice"))
        if self.past:
            C.append(dict(self.past, id=uid(self.past["id"]), group="Practice", sec="Practice", kind="Past papers"))
        if self.summary:
            body = ""
            for j, (h, html) in enumerate(self.summary):
                body += html if (j == 0 and h is None) else (f"<h3>{h}</h3>" if h else "") + strip_h2(html)
            C.append(card(uid("sheet"), "Summary", "Summary card", "Summary", body, sec="Summary"))

        meta = {"title": f"{html_mod.unescape(info['title'])} Deck", "short": info["short"], "bar": topic,
                "code": f"{info['syl']} · {info['paper']} · " + (info.get('codetail') or f"Ch {info['ch']}"), "key": self.key}
        html = engine.render(meta, C, self.flash, self.quiz, math=info.get("math", True), migrate=migrate)
        html = unique_markers(html.replace("<b>Paper 1 quiz</b>", "<b>Topic quiz</b>"))
        (HERE / out).write_text(html, encoding="utf8")
        return {"cards": len(C), "we": nwe, "pq": npq, "concepts": nconcept, "chips": chips,
                "flash": len(self.flash), "quiz": len(self.quiz), "migrate": len(migrate)}
