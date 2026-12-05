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

LANGS = ["en", "es", "pt"]

COMPARTMENT_NAMES = {
    "en": {"CYTO": "cytoplasm", "IM": "inner membrane", "PERI": "periplasm",
           "OM": "outer membrane", "EXT": "extracellular", "NUC": "nucleoid"},
    "es": {"CYTO": "citoplasma", "IM": "membrana interna", "PERI": "periplasma",
           "OM": "membrana externa", "EXT": "extracelular", "NUC": "nucleoide"},
    "pt": {"CYTO": "citoplasma", "IM": "membrana interna", "PERI": "periplasma",
           "OM": "membrana externa", "EXT": "extracelular", "NUC": "nucleoide"},
}

#: One fact sentence per language. Protein names are left in standard nomenclature -
#: GroEL and the 70S ribosome are called that in a Spanish or Portuguese biochemistry
#: course too - but everything around them is translated, including the number format.
FACT = {
    "en": {"gene": "gene {}", "assembly": "assembly {}", "subunits": "subunits {}",
           "where": "located in the {}", "copies": "about {} copies per cell",
           "mass": "mass {} Da", "radius": "radius {} nm",
           "pdb": "experimental structure PDB {}", "afdb": "AlphaFold predicted model"},
    "es": {"gene": "gen {}", "assembly": "complejo {}", "subunits": "subunidades {}",
           "where": "se encuentra en el {}", "copies": "unas {} copias por célula",
           "mass": "masa {} Da", "radius": "radio {} nm",
           "pdb": "estructura experimental PDB {}", "afdb": "modelo predicho por AlphaFold"},
    "pt": {"gene": "gene {}", "assembly": "complexo {}", "subunits": "subunidades {}",
           "where": "encontra-se no {}", "copies": "cerca de {} cópias por célula",
           "mass": "massa {} Da", "radius": "raio {} nm",
           "pdb": "estrutura experimental PDB {}", "afdb": "modelo predito por AlphaFold"},
}

STOP = {
    "en": """a an and are as at be by for from has have in is it its of on or that the to with
this these those was were will can could which what how why when where who whom whose do does
many much big long there about into make makes made work works happen happens inside tell me
explain show give between like some any more most other same each""",
    "es": """el la los las un una unos unas de del al a en y o que se su sus es son era eran ser
estar esta este esto estos estas por para con sin sobre como cual cuales cuanto cuanta cuantos
cuantas que quien quienes donde cuando porque por_que cómo qué dónde cuándo cuánto cuántos hay
tiene tienen hace hacen pasa pasan dentro dime explica muestra dame entre mas más otro otra
otros otras mismo misma cada algo alguna algunos muy tan tambien también""",
    "pt": """o a os as um uma uns umas de do da dos das ao aos em no na nos nas e ou que se seu
sua seus suas é são era eram ser estar esta este isto estes estas por para com sem sobre como
qual quais quanto quanta quantos quantas quem onde quando porque por_que quê há tem têm faz
fazem acontece acontecem dentro diga explique mostre entre mais outro outra outros outras mesmo
mesma cada algo alguma alguns muito tão também""",
}
STOP = {k: set(v.split()) for k, v in STOP.items()}

#: Bridges a Spanish or Portuguese question to the English protein vocabulary that
#: UniProt gives us. Without this, "cuántos ribosomas" never reaches "ribosome".
TERM_BRIDGE = {
    "ribosoma": "ribosome", "ribosomas": "ribosome", "ribossomo": "ribosome",
    "ribossomos": "ribosome", "porina": "porin", "porinas": "porin",
    "membrana": "membrane", "proteina": "protein", "proteína": "protein",
    "proteinas": "protein", "proteínas": "protein", "enzima": "enzyme",
    "enzimas": "enzyme", "cromosoma": "chromosome", "cromossomo": "chromosome",
    "nucleoide": "nucleoid", "citoplasma": "cytoplasm", "periplasma": "periplasm",
    "flagelo": "flagellar", "chaperona": "chaperone", "chaperonina": "chaperonin",
    "polimerasa": "polymerase", "polimerase": "polymerase", "girasa": "gyrase",
    "girase": "gyrase", "ligasa": "ligase", "ligase": "ligase",
    "helicasa": "helicase", "helicase": "helicase", "sintasa": "synthase",
    "sintase": "synthase", "transportador": "transporter", "receptor": "receptor",
    "division": "division", "división": "division", "divisao": "division",
    "divisão": "division", "replicacion": "replication", "replicación": "replication",
    "replicacao": "replication", "replicação": "replication",
    "transcripcion": "transcription", "transcripción": "transcription",
    "transcricao": "transcription", "transcrição": "transcription",
    "traduccion": "translation", "traducción": "translation",
    "traducao": "translation", "tradução": "translation",
    "pared": "wall", "parede": "wall", "septo": "septum",
}


def tokenize(text: str, lang: str = "en") -> list[str]:
    stop = STOP.get(lang, STOP["en"])
    return [t for t in re.findall(r"[a-z0-9áéíóúüñãõâêôçà]+", (text or "").lower())
            if t not in stop and len(t) > 1]


def fmt_int(n: int, lang: str) -> str:
    """1,234 in English; 1.234 in Spanish and Portuguese."""
    s = f"{int(n):,}"
    return s if lang == "en" else s.replace(",", ".")


def fmt_dec(x: float, lang: str, places: int = 1) -> str:
    s = f"{x:.{places}f}"
    return s if lang == "en" else s.replace(".", ",")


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

def ingredient_chunk(ing: dict, lang: str) -> dict:
    f = FACT[lang]
    members = ing.get("members") or []
    genes = [m.get("gene") for m in members if m.get("gene")]
    copies = ing.get("copies_per_cell")
    if copies is None and members:
        copies = min((m.get("copies_per_cell") or 0) for m in members)

    compartment = COMPARTMENT_NAMES[lang].get(ing.get("compartment"), ing.get("compartment"))
    is_assembly = ing.get("kind") == "assembly"
    structure = (f["pdb"].format(ing["pdb_id"].upper())
                 if ing.get("source") == "pdb" and ing.get("pdb_id") else f["afdb"])

    name = (ing.get("name") or "").split("(")[0].strip()
    parts = [name, (f["assembly"] if is_assembly else f["gene"]).format(ing["id"])]
    if len(genes) > 1:
        parts.append(f["subunits"].format(", ".join(genes[:12])))
    parts.append(f["where"].format(compartment))
    if copies:
        parts.append(f["copies"].format(fmt_int(copies, lang)))
    if ing.get("mass_da"):
        parts.append(f["mass"].format(fmt_int(ing["mass_da"], lang)))
    if ing.get("encapsulating_radius_A"):
        parts.append(f["radius"].format(fmt_dec(ing["encapsulating_radius_A"] / 10, lang)))
    parts.append(structure)

    return {
        "kind": "ingredient",
        "id": ing["id"],
        "title": name or ing["id"],
        "text": ". ".join(parts) + ".",
        "compartment": compartment,
        "copies": int(copies or 0),
        "radius_nm": round((ing.get("encapsulating_radius_A") or 25.0) / 10.0, 2),
        "is_assembly": is_assembly,
        # Gene and protein names are the same in every language, so they stay in the
        # term list for all of them; only the surrounding words are localized.
        "terms": sorted(set(tokenize(" ".join([name, ing["id"]] + genes + [compartment]), lang))),
    }


def card_chunk(card: dict, lang: str) -> dict:
    loc = (card.get("i18n") or {}).get(lang) if lang != "en" else None
    title = (loc or {}).get("title") or card["title"]
    summary = (loc or {}).get("summary") or card.get("summary", "")
    aliases = (loc or {}).get("aliases") or card.get("aliases", [])
    key_points = (loc or {}).get("key_points") or card.get("key_points", [])
    contrast_text = ((loc or {}).get("contrast")
                     or (card.get("contrast") or {}).get("explanation", ""))

    body = " ".join([
        title, " ".join(aliases), summary, " ".join(key_points),
        " ".join((card.get("contrast") or {}).get("not_in_ecoli", [])),
        contrast_text,
    ])
    return {
        "kind": "card",
        "id": card["id"],
        "title": title,
        "text": summary,
        "aliases": aliases,
        "translated": lang == "en" or bool(loc),
        "reviewed": (card.get("review") or {}).get("status") == "reviewed",
        "terms": sorted(set(tokenize(body, lang))),
    }


def build_corpus(cards: dict, ingredients: list, lang: str) -> dict:
    chunks = [card_chunk(c, lang) for c in cards.values()]
    chunks += [ingredient_chunk(i, lang) for i in ingredients]

    inverted: dict[str, list[int]] = {}
    for n, ch in enumerate(chunks):
        for t in ch["terms"]:
            inverted.setdefault(t, []).append(n)

    return {
        "lang": lang,
        "chunks": [{k: v for k, v in c.items() if k != "terms"} for c in chunks],
        "inverted": inverted,
        "stop": sorted(STOP[lang]),
        "bridge": {} if lang == "en" else TERM_BRIDGE,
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

    OUT.mkdir(parents=True, exist_ok=True)
    total = 0
    for lang in LANGS:
        corpus = build_corpus(cards, ingredients, lang)
        # English keeps the plain filename so anything already pointing at it still works.
        name = "corpus.json" if lang == "en" else f"corpus.{lang}.json"
        (OUT / name).write_text(json.dumps(corpus, separators=(",", ":"), ensure_ascii=False),
                                encoding="utf-8")
        size = (OUT / name).stat().st_size / 1e6
        missing = [c["id"] for c in corpus["chunks"]
                   if c["kind"] == "card" and not c.get("translated")]
        total += size
        note = f" — {len(missing)} card(s) untranslated: {', '.join(missing)}" if missing else ""
        print(f"  {lang}: {len(corpus['chunks']):,} chunks, "
              f"{len(corpus['inverted']):,} terms, {size:.1f} MB{note}")

    (OUT / "cards.json").write_text(
        json.dumps({cid: c for cid, c in sorted(cards.items())}, indent=2, ensure_ascii=False),
        encoding="utf-8")

    print(f"\nwrote {OUT} — {len(LANGS)} languages, {total:.1f} MB total, "
          f"{len(cards)} cards")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
