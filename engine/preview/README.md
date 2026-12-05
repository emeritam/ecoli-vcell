# Preview

A standalone demo of the Q&A engine: a whole-cell view with a chat panel beside it.

Open `engine/preview/index.html` from a local web server (the page fetches
`../index/corpus.json`, so `file://` will not work):

```bash
python3 -m http.server 8000      # from the repo root
# then open http://localhost:8000/engine/preview/
```

## What it is for

Two things, and it is honest about being neither of them in the end:

1. **A reference implementation of the scene bridge.** The `window.vcell` object near
   the bottom of the file implements `highlight`, `focus`, `playSteps`,
   `clearHighlight` and `listCompartment` exactly as `engine/README.md` specifies. When
   those same functions are implemented on top of `viewer.html`, the chat panel plugs in
   with no changes.
2. **A JavaScript port of `retrieve.py`.** The same idf scoring and the same card
   boost, running in the browser against `index/corpus.json`.

## What is a stand-in

The 3D scene here is **not** `viewer.html`. It is a sphere-impostor renderer that draws
every ingredient as a single shaded sphere at its real radius, which lets it show the
whole cell — 420,000 of the 6.7 million molecules, subsampled proportionally with at
least one of every species — instead of a slab. It has none of the real coarse-grained
shapes, no packing and no collision tests. `viewer.html` is better at everything except
total count; this exists to demonstrate the interaction, not to replace it.

## The model call

The chat calls Claude through the artifact `sample` capability, which exists **only when
this page is served as a Claude artifact**. On GitHub Pages, or from a local server,
there is no such capability, so the panel falls back to reading the matched card out
directly. Retrieval, card routing, the provenance line and all the scene control still
work in that mode — only the natural-language answer is missing.

For a version that answers properly from Pages, the backend described in
`engine/README.md` is what is needed: a small worker holding the API key, with the page
calling it instead of `claude.use('sample')`.

## Placement

Compartment placement is approximate and belongs to this preview, not to the pipeline:
cytoplasmic molecules anywhere inside the inner membrane, nucleoid molecules inside a
central ellipsoid, membrane molecules on their respective shells. The one piece of real
biology is that ribosomes are excluded from the nucleoid, which is why the yellow
chromosome sits in a blue-free region when you look at the cut face.

The outer membrane at real copy numbers — Lpp at ~400,000, OmpA at ~200,000 — forms a
completely opaque crust, so the cell is cut open by default. That is not a rendering
artefact; it is what the numbers give you.
