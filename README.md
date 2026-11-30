# Revision Hub

Tuah's A-Level revision app: swipeable decks for 9708 Economics (more subjects coming), an offline Exam Timer, and links to the Practice Tracker.

**Open it:** https://tuah1701.github.io/revision/ — in Safari on iPhone or iPad, tap Share → Add to Home Screen to install it as an app. It works offline after the first open.

## Layout
- `index.html` — the hub (home screen)
- `econ-ch*.html`, `phys-ch*.html`, `maths-p1-*.html`, `maths-p3-*.html`, `maths-m1-*.html`, `maths-s1-*.html` — one deck per topic, all in the same format (see below)
- `econ-essays.html`, `econ-essay-bank.html`, `phys-defs.html` — the only cross-topic decks (the Essay Bank grows with `/deck essay <topic>`; see `tools/essays/README.md`)
- `timer.html` — Exam Timer (built from `tools/data/timer-source.html`); every paper keeps its own clock, synced between devices through a private gist when Sync is set up
- `sw.js`, `manifest.webmanifest`, `icon-*.png`, `mathjax/` — what makes it installable and offline
- `tools/` — the generator Claude uses to build decks and the deck content

## Deck format (every topic deck)
Start (cover, big picture) → concept cards by subtopic → worked examples → common mistakes (+ exam technique) → one practice card → summary card, plus flashcards and a topic quiz. `tools/standard.py` enforces it; `tools/catalog.py` lists every deck and generates the hub shelves.

Build: `cd tools && python3 catalog.py && python3 app_build.py`, then copy `tools/revision-app/.` to the repo root.
