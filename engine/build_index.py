#!/usr/bin/env python3
"""Validate the process cards and build the retrieval corpus the Q&A engine answers from.

The engine answers from two kinds of material and nothing else:

  * process cards — curated, reviewed, and each bound to a scene state
  * ingredient facts — derived straight from output/ingredients.json

That is the whole point of the design. The model picks and explains; it does not
supply the biology. So this script is strict: a card that names an ingredient id which
is not in the bundle fails the build, because at runtime it would silently highlight
nothing and the explanation would point at an empty cell.

    python3 engine/build_index.py
    python3 engine/build_index.py --strict-review   # also fail on unreviewed cards
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
CARDS = HERE / "cards"
OUT = HERE / "index"
DEFAULT_BUNDLE = REPO / "ecoli-vcell-data-0.1.1" / "output" / "ingredients.json"

REQUIRED = ["id", "title", "aliases", "summary", "key_points", "ingredients",
            "scene", "sources", "review"]

COMPARTMENT_NAMES = {
    "CYTO": "cytoplasm",
    "IM": "inner membrane",
    "PERI": "periplasm",
    "OM": "outer membrane",
    "EXT": "extracellular",
    "NUC": "nucleoid",
}

STOP = set("""a an and are as at be by for from has have in is it its of on or that the to with
this these those was were will can could which what how why when where who whom whose do does""".split())


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", (text or "").lower())
            if t not in STOP and len(t) > 1]


# ------------------------------------------------------------------ validation

def validate_card(card: dict, valid_ids: set[str], path: Path) -> list[str]:
    errs: list[str] = []
    cid = card.get("id", path.stem)

    for key in REQUIRED:
        if key not in card:
            errs.append(f"{cid}: missing required field '{key}'")

    if "id" in card and not re.fullmatch(r"[a-z0-9-]+", card["id"]):
        errs.append(f"{cid}: id must be lower-case slug")
    if "id" in card and card["id"] != path.stem:
        errs.append(f"{cid}: id does not match filename '{path.name}'")

    if len(card.get("summary", "")) < 40:
        errs.append(f"{cid}: summary is too short to be useful")
    if len(card.get("key_points", [])) < 2:
        errs.append(f"{cid}: needs at least two key points")
    if not card.get("sources"):
        errs.append(f"{cid}: needs at least one source")

    # the check that matters
    missing = [i for i in card.get("ingredients", []) if i not in valid_ids]
    if missing:
        errs.append(f"{cid}: ingredient ids not in the bundle: {', '.join(sorted(missing))}")

    scene = card.get("scene") or {}
    bad_hl = [i for i in scene.get("highlight", []) if i not in valid_ids]
    if bad_hl:
        errs.append(f"{cid}: scene.highlight ids not in the bundle: {', '.join(sorted(bad_hl))}")
    for n, step in enumerate(scene.get("steps") or [], 1):
        bad = [i for i in step.get("highlight", []) if i not in valid_ids]
        if bad:
            errs.append(f"{cid}: step {n} highlights unknown ids: {', '.join(sorted(bad))}")
        if not step.get("caption"):
            errs.append(f"{cid}: step {n} has no caption")

    return errs


def check_related(cards: dict[str, dict]) -> list[str]:
    errs = []
    for cid, c in cards.items():
        for r in c.get("related", []):
            if r not in cards:
                errs.append(f"{cid}: related card '{r}' does not exist")
    return errs


# ------------------------------------------------------------------ corpus

def ingredient_chunk(ing: dict) -> dict:
    members = ing.get("members") or []
    genes = [m.get("gene") for m in members if m.get("gene")]
    copies = ing.get("copies_per_cell")
    if copies is None and members:
        copies = min((m.get("copies_per_cell") or 0) for m in members)

    compartment = COMPARTMENT_NAMES.get(ing.get("compartment"), ing.get("compartment"))
    source = ing.get("source")
    structure = (f"experimental structure PDB {ing['pdb_id'].upper()}"
                 if source == "pdb" and ing.get("pdb_id")
                 else "AlphaFold predicted model")

    name = (ing.get("name") or "").split("(")[0].strip()
    parts = [name, ("assembly " if ing.get("kind") == "assembly" else "gene ") + ing["id"]]
    if len(genes) > 1:
        parts.append("subunits " + ", ".join(genes[:12]))
    parts.append(f"located in the {compartment}")
    if copies:
        parts.append(f"about {int(copies):,} copies per cell")
    if ing.get("mass_da"):
        parts.append(f"mass {int(ing['mass_da']):,} Da")
    if ing.get("encapsulating_radius_A"):
        parts.append(f"radius {ing['encapsulating_radius_A'] / 10:.1f} nm")
    parts.append(structure)

    text = ". ".join(parts) + "."
    return {
        "kind": "ingredient",
        "id": ing["id"],
        "title": name or ing["id"],
        "text": text,
        "compartment": compartment,
        "copies": int(copies or 0),
        "radius_nm": round((ing.get("encapsulating_radius_A") or 25.0) / 10.0, 2),
        "is_assembly": ing.get("kind") == "assembly",
        "terms": sorted(set(tokenize(" ".join([name, ing["id"]] + genes + [compartment])))),
    }


def card_chunk(card: dict) -> dict:
    body = " ".join([
        card["title"],
        " ".join(card.get("aliases", [])),
        card.get("summary", ""),
        " ".join(card.get("key_points", [])),
        " ".join((card.get("contrast") or {}).get("not_in_ecoli", [])),
        (card.get("contrast") or {}).get("explanation", ""),
    ])
    return {
        "kind": "card",
        "id": card["id"],
        "title": card["title"],
        "text": card.get("summary", ""),
        "aliases": card.get("aliases", []),
        "reviewed": (card.get("review") or {}).get("status") == "reviewed",
        "terms": sorted(set(tokenize(body))),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", default=str(DEFAULT_BUNDLE))
    ap.add_argument("--strict-review", action="store_true",
                    help="fail if any card is still a draft (use once cards are reviewed)")
    args = ap.parse_args()

    bundle_path = Path(args.bundle)
    if not bundle_path.exists():
        print(f"ERROR: {bundle_path} not found", file=sys.stderr)
        return 1
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    ingredients = bundle.get("ingredients", [])
    valid_ids = {i["id"] for i in ingredients}
    print(f"bundle: {len(ingredients)} ingredients (generated {bundle.get('generated')})")

    card_files = sorted(CARDS.glob("*.json"))
    if not card_files:
        print(f"ERROR: no cards in {CARDS}", file=sys.stderr)
        return 1

    cards: dict[str, dict] = {}
    errors: list[str] = []
    drafts: list[str] = []

    for path in card_files:
        try:
            card = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{path.name}: invalid JSON — {e}")
            continue
        errors.extend(validate_card(card, valid_ids, path))
        if (card.get("review") or {}).get("status") != "reviewed":
            drafts.append(card.get("id", path.stem))
        cards[card.get("id", path.stem)] = card

    errors.extend(check_related(cards))

    if errors:
        print(f"\n{len(errors)} validation error(s):\n", file=sys.stderr)
        for e in errors:
            print(f"  ✗ {e}", file=sys.stderr)
        return 1

    print(f"cards: {len(cards)} valid — {', '.join(sorted(cards))}")
    if drafts:
        msg = f"{len(drafts)} card(s) still marked draft: {', '.join(sorted(drafts))}"
        if args.strict_review:
            print(f"ERROR: {msg}", file=sys.stderr)
            return 1
        print(f"  note: {msg}")
        print("  the engine will serve these with a visible 'not yet reviewed' caveat")

    chunks = [card_chunk(c) for c in cards.values()]
    chunks += [ingredient_chunk(i) for i in ingredients]

    # Inverted index. The corpus is small enough (a few thousand short chunks) that a
    # term index in the browser beats standing up a vector database, and it is
    # debuggable: you can see exactly why a chunk matched.
    inverted: dict[str, list[int]] = {}
    for n, ch in enumerate(chunks):
        for t in set(ch.get("terms", []) or tokenize(ch["text"])):
            inverted.setdefault(t, []).append(n)

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "corpus.json").write_text(json.dumps({
        "generated_from": bundle.get("generated"),
        "organism": bundle.get("organism"),
        "chunks": [{k: v for k, v in c.items() if k != "terms"} for c in chunks],
        "inverted": inverted,
    }, separators=(",", ":")), encoding="utf-8")

    (OUT / "cards.json").write_text(json.dumps(
        {cid: c for cid, c in sorted(cards.items())}, indent=2), encoding="utf-8")

    n_terms = len(inverted)
    size = (OUT / "corpus.json").stat().st_size / 1e6
    print(f"\nwrote {OUT / 'corpus.json'} — {len(chunks):,} chunks, {n_terms:,} terms, {size:.1f} MB")
    print(f"wrote {OUT / 'cards.json'} — {len(cards)} cards")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
