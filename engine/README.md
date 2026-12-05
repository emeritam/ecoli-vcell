# Q&A engine

A question-answering layer over the virtual cell. A learner asks *"how does the cell
divide?"* or *"what is a nucleosome?"* in plain language; they get an explanation, the
cell moves and highlights the molecules involved, and they can open any of those
molecules as a 3D structure.

Nothing here answers from a language model's own knowledge of biology. That is the
whole design.

## Why it is built this way

A model asked about *E. coli* cell division will produce a fluent answer with no help
from us. It will also, sooner or later, produce a fluent answer that is wrong, and a
learner has no way to tell the two apart. Since this is a teaching tool that is the
failure that matters most.

So the engine splits the job:

| Who | Does |
|---|---|
| **Process cards** | Hold the biology. Curated, cited, reviewable, each bound to a scene state. |
| **`ingredients.json`** | Holds the numbers. Copy numbers, masses, compartments, structures — all measured or deposited. |
| **The model** | Works out which card the question is about, explains it at the right level, and drives the viewer. |

The model picks and phrases. It never supplies a fact. If retrieval comes back empty
it is instructed to say the model does not cover that yet, rather than improvise.

## Layout

```
engine/
├── cards/                   process cards, one JSON file each
├── schema/
│   └── process_card.schema.json
├── index/                   generated — do not edit
│   ├── corpus.json          3,498 chunks + inverted index (~1.2 MB)
│   └── cards.json           all cards in one file for the front end
├── build_index.py           validates cards, builds the corpus
├── retrieve.py              reference search_knowledge + routing self-test
├── tools.json               tool contract and system prompt for the model
└── README.md
```

## Process cards

A card is one reviewable explanation of one process. The fields that carry the weight:

- **`aliases`** — every way a learner might ask, *including wrong-organism phrasings*.
  `mitosis` is an alias of `binary-fission` on purpose. Someone asking about mitosis in
  a bacterium should land on the right card and be told what E. coli does instead, not
  be told they asked a bad question.
- **`ingredients`** — ids from `output/ingredients.json`. Validated at build time: a
  card naming an id that is not in the bundle **fails the build**, because at runtime
  it would silently highlight nothing.
- **`scene.steps`** — the walkthrough. This is the bridge between a free-form question
  and a correct picture: the model chooses the card, and the *card* drives the camera
  and the highlights. However the question was worded, the visuals are the ones a
  person wrote and checked.
- **`contrast`** — what E. coli does *not* have, and what it uses instead. This turns
  the most common category of confused question into the most useful answer in the
  tool.
- **`review`** — `draft` or `reviewed`, with who and when. Draft cards are served with
  a visible caveat. **All four cards currently ship as `draft`.**

> The four cards here were drafted by Claude from general knowledge and are **not yet
> checked against their cited sources**. Each one's `review.notes` names the specific
> claims most worth verifying. Set `review.status` to `reviewed` once you have been
> through it, and run `build_index.py --strict-review` in CI when you want unreviewed
> cards to fail the build instead of warning.

Watch out for one thing when writing cards: subunit genes that belong to a curated
assembly are **not** separate ingredients. There is no `rpoB`, no `gyrA`, no `tufA` and
no `hupA` — they are folded into `rnap`, `gyrase`, `ef_tu` and `hu`. The build will tell
you if you get this wrong.

## Languages

The engine answers in **English, Spanish and Portuguese**. A card holds its translations
in an `i18n` block beside the English, so one file is one process in three languages:

```json
"i18n": {
  "es": { "title": "...", "summary": "...", "key_points": [...],
          "contrast": "...", "not_in_ecoli": [...], "aliases": [...] },
  "pt": { ... }
}
```

`build_index.py` writes one corpus per language — `corpus.json`, `corpus.es.json`,
`corpus.pt.json` — and the page loads only the one in use. They cannot share an index:
a Spanish question has to match Spanish terms.

Two details worth knowing before you add a language:

- **Protein names are not translated.** GroEL, FtsZ and the 70S ribosome are called
  that in a Spanish or Portuguese biochemistry course. Only the sentence around them is
  localized, along with compartment names and number formatting (`136.908` rather than
  `136,908`).
- **`TERM_BRIDGE` in `build_index.py`** maps everyday Spanish and Portuguese words onto
  the English vocabulary UniProt gives us — `ribosoma` and `ribossomos` to `ribosome`,
  `girasa` to `gyrase`. Without it a question in Spanish never reaches the molecules.
  Add entries as you notice gaps.

`retrieve.py --selftest` runs routing cases in all three languages.

## Build and test

```bash
python3 engine/build_index.py            # validate cards, rebuild the corpus
python3 engine/build_index.py --strict-review
python3 engine/retrieve.py --selftest    # check that questions route to the right card
python3 engine/retrieve.py "what is a nucleosome"
```

`retrieve.py --selftest` is the test worth running in CI. It asserts that 15 phrasings —
including `mitosis`, `histones`, `is there a nucleus` and `mRNA splicing` — land on the
intended card. Add a line to `SELFTESTS` whenever you add a card.

Retrieval is a plain inverted index with idf weighting, with cards scored above single
proteins. At a few thousand short chunks this beats a vector database on every axis
that matters here: it runs in the browser, it needs no service, and you can see exactly
why a chunk matched.

## Wiring it up

Two pieces are still to build:

**1. A backend.** An API key cannot live in browser JavaScript, so the model call needs
a small server — one Cloudflare Worker or Vercel function is enough. It takes the
learner's message plus conversation history, calls the model with `tools.json`, runs
`search_knowledge` / `get_card` / `get_ingredient` against `corpus.json` server-side,
and streams back the text plus any scene commands. The heavy assets keep coming from
Pages; only the chat round-trip goes through the worker.

**2. A scene bridge.** The viewer needs to expose the scene tools so the panel can call
them:

```js
window.vcell = {
  highlight(ids, label) {},
  focus(region) {},
  playSteps(cardId, step) {},
  loadStructure(id) {},
  listCompartment(compartment, limit) {}
}
```

`viewer.html` already does the hard parts of all of these — it packs, it identifies a
clicked molecule, it searches genes and it toggles layers. The bridge is mostly a thin
named wrapper over functions that exist, so that the panel never reaches into viewer
internals and the two can be changed independently.

## Adding a card

1. Copy an existing card in `cards/`. Filename must equal the `id`.
2. Fill in `summary`, `key_points` and `detail`; add `aliases` generously, especially
   eukaryotic phrasings.
3. List `ingredients` using real ids. Check with
   `python3 engine/retrieve.py "<gene>" --kind ingredient`.
4. Add `scene.steps` if the process has an order worth walking through.
5. Cite your sources. Leave `review.status` as `draft` until someone has checked it.
6. Run `build_index.py`, then add a routing case to `SELFTESTS` in `retrieve.py`.

Good candidates next: chemotaxis, the proton-motive force and ATP synthesis, the lac
operon, peptidoglycan synthesis and how beta-lactams break it, protein export through
SecYEG, the heat-shock response, and iron uptake through TonB-dependent receptors —
all of which have ingredients already in the bundle.
