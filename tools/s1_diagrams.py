"""SVG helpers for the S1 statistics decks: normal curves, histograms, box plots, tree diagrams,
cumulative frequency curves. Colours come from engine CSS classes so they follow the theme."""
from math import exp

W, H = 320, 200
DEFS = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
        'orient="auto-start-reverse"><path class="arh" d="M0,0 L10,5 L0,10 z"/></marker></defs>')


def _svg(parts, aria, h=H):
    return f'<svg viewBox="0 0 {W} {h}" role="img" aria-label="{aria}">{DEFS}{"".join(parts)}</svg>'


def fig(svg, caption=None):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure class="dg"><div class="pnl">{svg}</div>{cap}</figure>'


def fig2(a, b, ta="", tb="", caption=None):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<figure class="dg multi"><div class="pnl"><p class="ptitle">{ta}</p>{a}</div>'
            f'<div class="pnl"><p class="ptitle">{tb}</p>{b}</div>{cap}</figure>')


# ---------------------------------------------------------------- normal curve
def normal(shade=(), ticks=(), aria="normal curve", lines=(), cls="fa"):
    """shade: list of (z0, z1) in z-units (use ±3.6 for tails). ticks: list of (z, label)."""
    X0, X1, BASE, TOP = 20, 300, 165, 30
    zx = lambda z: X0 + (z + 3.6) / 7.2 * (X1 - X0)
    f = lambda z: BASE - (BASE - TOP) * exp(-z * z / 2)
    P = []
    for a, b in shade:
        n = 40
        pts = [(zx(a + (b - a) * i / n), f(a + (b - a) * i / n)) for i in range(n + 1)]
        d = f"{zx(a):.1f},{BASE} " + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f" {zx(b):.1f},{BASE}"
        P.append(f'<polygon class="{cls}" points="{d}"/>')
    curve = " L".join(f"{zx(-3.6 + 7.2 * i / 120):.1f},{f(-3.6 + 7.2 * i / 120):.1f}" for i in range(121))
    P.append(f'<path class="k d" d="M{curve}"/>')
    P.append(f'<path class="ax" d="M{X0},{BASE} L{X1},{BASE}"/>')
    for z, lab in ticks:
        P.append(f'<path class="g" d="M{zx(z):.1f},{BASE + 4} L{zx(z):.1f},{f(z):.1f}"/>')
        P.append(f'<text class="t-ax" x="{zx(z):.1f}" y="{BASE + 18}" text-anchor="middle">{lab}</text>')
    for z, txt, dy in lines:  # free labels above the curve
        P.append(f'<text class="t-d" x="{zx(z):.1f}" y="{f(min(abs(z), 3)) - 8 + dy:.1f}" text-anchor="middle">{txt}</text>')
    return _svg(P, aria)


# ---------------------------------------------------------------- histogram
def histogram(classes, xlab="x", aria="histogram", ymax=None):
    """classes: list of (lower, upper, freq). Bars drawn with frequency density."""
    X0, X1, BASE, TOP = 44, 304, 160, 22
    lo, hi = classes[0][0], classes[-1][1]
    fds = [f / (b - a) for a, b, f in classes]
    ymax = ymax or max(fds) * 1.15
    xx = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
    yy = lambda v: BASE - v / ymax * (BASE - TOP)
    P = []
    for (a, b, f), d in zip(classes, fds):
        P.append(f'<rect class="fa" x="{xx(a):.1f}" y="{yy(d):.1f}" width="{xx(b) - xx(a):.1f}" height="{BASE - yy(d):.1f}"/>')
        P.append(f'<rect class="k d" x="{xx(a):.1f}" y="{yy(d):.1f}" width="{xx(b) - xx(a):.1f}" height="{BASE - yy(d):.1f}" style="stroke-width:1.6"/>')
        P.append(f'<text class="t-sm" x="{(xx(a) + xx(b)) / 2:.1f}" y="{yy(d) - 4:.1f}" text-anchor="middle">{d:g}</text>')
    edges = sorted({c[0] for c in classes} | {c[1] for c in classes})
    for e in edges:
        P.append(f'<text class="t-ax" x="{xx(e):.1f}" y="{BASE + 15}" text-anchor="middle">{e:g}</text>')
    P.append(f'<path class="ax" d="M{X0},{TOP - 8} L{X0},{BASE} L{X1 + 8},{BASE}"/>')
    P.append(f'<text class="t-axl" x="{X0 - 4}" y="{TOP - 12}" text-anchor="start">Frequency density</text>')
    P.append(f'<text class="t-axl" x="{X1 + 8}" y="{BASE + 32}" text-anchor="end">{xlab}</text>')
    return _svg(P, aria)


# ---------------------------------------------------------------- box plots
def boxplots(rows, lo, hi, step, xlab="", aria="box-and-whisker plots"):
    """rows: list of (label, (min, LQ, med, UQ, max))."""
    X0, X1 = 70, 304
    xx = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
    P, y = [], 34
    for lab, (a, q1, m, q3, b) in rows:
        P.append(f'<text class="t-axl" x="{X0 - 8}" y="{y + 5}" text-anchor="end">{lab}</text>')
        P.append(f'<path class="k d" style="stroke-width:2" d="M{xx(a):.1f},{y} L{xx(q1):.1f},{y} M{xx(q3):.1f},{y} L{xx(b):.1f},{y} '
                 f'M{xx(a):.1f},{y - 7} L{xx(a):.1f},{y + 7} M{xx(b):.1f},{y - 7} L{xx(b):.1f},{y + 7}"/>')
        P.append(f'<rect class="fa" x="{xx(q1):.1f}" y="{y - 14}" width="{xx(q3) - xx(q1):.1f}" height="28"/>')
        P.append(f'<rect class="k d" style="stroke-width:2" x="{xx(q1):.1f}" y="{y - 14}" width="{xx(q3) - xx(q1):.1f}" height="28"/>')
        P.append(f'<path class="k d" style="stroke-width:2.6" d="M{xx(m):.1f},{y - 14} L{xx(m):.1f},{y + 14}"/>')
        y += 50
    base = y - 14
    P.append(f'<path class="ax" d="M{X0 - 6},{base} L{X1 + 6},{base}"/>')
    v = lo
    while v <= hi + 1e-9:
        P.append(f'<path class="ax" d="M{xx(v):.1f},{base} L{xx(v):.1f},{base + 4}"/>')
        P.append(f'<text class="t-ax" x="{xx(v):.1f}" y="{base + 17}" text-anchor="middle">{v:g}</text>')
        v += step
    P.append(f'<text class="t-axl" x="{X1 + 6}" y="{base + 32}" text-anchor="end">{xlab}</text>')
    return _svg(P, aria, h=base + 40)


# ---------------------------------------------------------------- tree diagram
def tree(first, second, aria="tree diagram"):
    """first: [(label, prob)], second: list (per first branch) of [(label, prob)]. Probabilities as text."""
    P = []
    x0, x1, x2 = 16, 128, 250
    n2 = sum(len(s) for s in second)
    h = max(170, 34 * n2 + 20)
    ys2 = [20 + (h - 40) * i / max(n2 - 1, 1) for i in range(n2)]
    k = 0
    for (lab, p), sub in zip(first, second):
        mine = ys2[k:k + len(sub)]
        y1 = sum(mine) / len(mine)
        P.append(f'<line class="k d" style="stroke-width:1.8" x1="{x0}" y1="{h / 2:.1f}" x2="{x1}" y2="{y1:.1f}"/>')
        P.append(f'<text class="t-sm" x="{(x0 + x1) / 2 - 4:.1f}" y="{(h / 2 + y1) / 2 - 5:.1f}" text-anchor="middle">{p}</text>')
        P.append(f'<text class="t-pt" x="{x1 + 5}" y="{y1 + 4:.1f}">{lab}</text>')
        for (l2, p2), y2 in zip(sub, mine):
            P.append(f'<line class="k s" style="stroke-width:1.8" x1="{x1 + 22}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}"/>')
            P.append(f'<text class="t-sm" x="{(x1 + 22 + x2) / 2:.1f}" y="{(y1 + y2) / 2 - 5:.1f}" text-anchor="middle">{p2}</text>')
            P.append(f'<text class="t-pt" x="{x2 + 5}" y="{y2 + 4:.1f}">{l2}</text>')
        k += len(sub)
    return _svg(P, aria, h=int(h))


# ---------------------------------------------------------------- cumulative frequency
def cumfreq(points, xlab="x", aria="cumulative frequency graph", guides=()):
    """points: [(upper boundary, cf)] starting with (lowest boundary, 0). guides: [(cf, label)]."""
    X0, X1, BASE, TOP = 44, 300, 160, 22
    xs = [p[0] for p in points]
    lo, hi, N = xs[0], xs[-1], points[-1][1]
    xx = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
    yy = lambda v: BASE - v / N * (BASE - TOP)
    P = [f'<path class="ax" d="M{X0},{TOP - 8} L{X0},{BASE} L{X1 + 8},{BASE}"/>']
    d = " L".join(f"{xx(x):.1f},{yy(c):.1f}" for x, c in points)
    P.append(f'<path class="k d" d="M{d}"/>')
    for x, c in points:
        P.append(f'<circle class="pt" cx="{xx(x):.1f}" cy="{yy(c):.1f}" r="3"/>')
        P.append(f'<text class="t-ax" x="{xx(x):.1f}" y="{BASE + 15}" text-anchor="middle">{x:g}</text>')
    for c, lab in guides:
        # straight-line interpolation along the plotted polygon
        for (xa, ca), (xb, cb) in zip(points, points[1:]):
            if ca <= c <= cb and cb > ca:
                xv = xa + (c - ca) / (cb - ca) * (xb - xa)
                P.append(f'<path class="g" d="M{X0},{yy(c):.1f} L{xx(xv):.1f},{yy(c):.1f} L{xx(xv):.1f},{BASE}"/>')
                P.append(f'<text class="t-ax" x="{X0 - 5}" y="{yy(c) + 4:.1f}" text-anchor="end">{c:g}</text>')
                P.append(f'<text class="t-d" x="{xx(xv) + 7:.1f}" y="{yy(c) + 15:.1f}">{lab}</text>')
                break
    P.append(f'<text class="t-ax" x="{X0 - 5}" y="{yy(N) + 4:.1f}" text-anchor="end">{N:g}</text>')
    P.append(f'<text class="t-axl" x="{X0 - 4}" y="{TOP - 12}">Cumulative frequency</text>')
    P.append(f'<text class="t-axl" x="{X1 + 8}" y="{BASE + 32}" text-anchor="end">{xlab}</text>')
    return _svg(P, aria)
