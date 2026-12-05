#!/usr/bin/env python3
"""Generate engine/REVIEW.md: the checklist for verifying the cards.

Regenerate after adding or editing a card:
    python3 engine/make_review_checklist.py
"""
import json, glob, pathlib, datetime

HERE = pathlib.Path(__file__).resolve().parent
cards = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(str(HERE / "cards" / "*.json")))]

L = []
L.append("# Card review checklist\n")
L.append("> **Provenance, stated plainly.** Every card below was written by Claude from its own")
L.append("> general knowledge. Claude did **not** read Lehninger, and did **not** read the papers")
L.append("> listed under `sources`. Those citations are *where a claim should be verifiable*, not")
L.append("> *where it came from*. Until a card is checked, treat every number in it as unverified.\n")
L.append(f"_Generated {datetime.date.today().isoformat()} — {len(cards)} cards, "
         f"{sum(1 for c in cards if c['review']['status'] == 'reviewed')} reviewed._\n")
L.append("## How to mark a card reviewed\n")
L.append("In the card's JSON, set:\n")
L.append('```json\n"review": { "status": "reviewed", "by": "Mery Mendoza", "date": "2026-12-05",\n'
         '             "notes": "checked against Lehninger ch. N and <paper>" }\n```\n')
L.append("Then `python3 engine/build_index.py` and, once all are done,")
L.append("`python3 engine/build_index.py --strict-review` in CI so an unreviewed card fails the build.\n")
L.append("---\n")

for c in cards:
    done = c["review"]["status"] == "reviewed"
    L.append(f"## {'[x]' if done else '[ ]'} `{c['id']}` — {c['title']}\n")
    prov = c["review"].get("provenance", "claude-memory")
    label = {"claude-memory": "written by an AI from its own knowledge — citations are "
                              "*where to verify*, not where it came from",
             "claude-sourced": "drafted by an AI while reading retrieved sources — better "
                               "grounded, still unverified",
             "human-written": "written by a person with domain expertise"}[prov]
    L.append(f"**Provenance:** `{prov}` — {label}\n")
    L.append(f"**Specifically check:** {c['review']['notes']}\n")
    L.append("**Claims most likely to be wrong** (numbers are what students quote back):\n")
    for k in c["key_points"]:
        L.append(f"- [ ] {k}")
    L.append("")
    if c.get("across_prokaryotes"):
        L.append("- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea\n")
    if (c.get("contrast") or {}).get("explanation"):
        L.append("- [ ] the eukaryote contrast\n")
    L.append("**Sources listed on the card:**\n")
    for s in c.get("sources", []):
        ref = s["label"]
        if s.get("doi"):
            ref += f"  ·  doi:{s['doi']}"
        L.append(f"- {ref}")
    L.append("\n**Translations** — the Spanish and Portuguese say the same thing; a correction here")
    L.append("needs the same correction in `i18n.es` and `i18n.pt`.\n")
    L.append("---\n")

(HERE / "REVIEW.md").write_text("\n".join(L), encoding="utf-8")
n_claims = sum(len(c["key_points"]) for c in cards)
print(f"wrote {HERE / 'REVIEW.md'} — {len(cards)} cards, {n_claims} individual claims to check")
