#!/usr/bin/env python3
"""Diff two ingredients.json files and say what actually changed.

The weekly rebuild regenerates everything, so a plain `git diff` on a 5 MB JSON is
unreadable and mostly noise (sphere coordinates shift when a structure is re-picked).
This compares the two bundles at the level a biologist cares about:

  * ingredients added or removed
  * proteins that gained an experimental structure, i.e. AlphaFold -> PDB  (the headline)
  * proteins that fell back from PDB to AlphaFold                          (worth a look)
  * a different PDB entry chosen for the same protein
  * copy numbers that moved by more than a threshold

Writes GitHub Actions outputs: changed, upgraded, downgraded, stamp.

    python3 tools/weekly_report.py --old OLD.json --new NEW.json \
        --markdown report.md --json report.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path

COPY_CHANGE_FACTOR = 1.25      # report a copy number only if it moved this much


def load(path: Path) -> dict:
    if not path or not Path(path).exists():
        return {}
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def index(bundle: dict) -> dict[str, dict]:
    """id -> the fields worth diffing. Deliberately drops spheres and coordinates."""
    out: dict[str, dict] = {}
    for ing in bundle.get("ingredients", []):
        members = ing.get("members") or []
        copies = ing.get("copies_per_cell")
        if copies is None and members:
            copies = min((m.get("copies_per_cell") or 0) for m in members)
        out[ing["id"]] = {
            "id": ing["id"],
            "name": ing.get("name", ""),
            "kind": ing.get("kind"),
            "compartment": ing.get("compartment"),
            "source": ing.get("source"),
            "pdb_id": ing.get("pdb_id"),
            "copies": float(copies or 0),
            "n_members": len(members),
            "radius_A": ing.get("encapsulating_radius_A"),
        }
    return out


def gha(key: str, value: str) -> None:
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"{key}={value}\n")


def short(name: str, n: int = 52) -> str:
    name = (name or "").split("(")[0].strip()
    return name if len(name) <= n else name[: n - 1] + "…"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--old")
    ap.add_argument("--new", required=True)
    ap.add_argument("--markdown")
    ap.add_argument("--json", dest="json_out")
    args = ap.parse_args()

    new_bundle = load(Path(args.new))
    if not new_bundle:
        print(f"ERROR: {args.new} is missing or empty", file=sys.stderr)
        return 1

    old = index(load(Path(args.old))) if args.old else {}
    new = index(new_bundle)

    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    common = sorted(set(old) & set(new))

    upgraded, downgraded, restructured, recounted = [], [], [], []
    for k in common:
        a, b = old[k], new[k]
        if a["source"] != b["source"]:
            (upgraded if b["source"] == "pdb" else downgraded).append((k, a, b))
        elif a["pdb_id"] != b["pdb_id"] and b["source"] == "pdb":
            restructured.append((k, a, b))
        if a["copies"] > 0 and b["copies"] > 0:
            ratio = b["copies"] / a["copies"]
            if ratio >= COPY_CHANGE_FACTOR or ratio <= 1 / COPY_CHANGE_FACTOR:
                recounted.append((k, a, b))

    first_run = not old
    changed = bool(first_run or added or removed or upgraded or downgraded
                   or restructured or recounted)

    counts = {
        "ingredients": len(new),
        "from_pdb": sum(1 for v in new.values() if v["source"] == "pdb"),
        "from_alphafold": sum(1 for v in new.values() if v["source"] == "afdb"),
        "assemblies": sum(1 for v in new.values() if v["kind"] == "assembly"),
    }

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    L: list[str] = []
    L.append(f"### Weekly rebuild — {stamp}")
    L.append("")
    if first_run:
        L.append("First run: no previous bundle to compare against.")
        L.append("")
    L.append(f"**{counts['ingredients']} ingredients** — "
             f"{counts['from_pdb']} experimental, {counts['from_alphafold']} AlphaFold, "
             f"{counts['assemblies']} curated assemblies.")
    L.append("")

    if not changed:
        L.append("No change since the last rebuild.")
    else:
        if upgraded:
            L.append(f"#### Gained an experimental structure ({len(upgraded)})")
            L.append("")
            L.append("| gene | protein | now |")
            L.append("|---|---|---|")
            for k, a, b in upgraded[:40]:
                L.append(f"| `{k}` | {short(b['name'])} | {b['pdb_id'] or '—'} |")
            if len(upgraded) > 40:
                L.append(f"| … | _{len(upgraded) - 40} more_ | |")
            L.append("")
        if downgraded:
            L.append(f"#### Fell back to AlphaFold ({len(downgraded)})")
            L.append("")
            for k, a, b in downgraded[:20]:
                L.append(f"- `{k}` — was {a['pdb_id']}, now predicted. "
                         f"Worth checking whether the entry was withdrawn or the "
                         f"coverage threshold rejected it.")
            L.append("")
        if restructured:
            L.append(f"#### Different PDB entry chosen ({len(restructured)})")
            L.append("")
            for k, a, b in restructured[:25]:
                L.append(f"- `{k}` — {a['pdb_id']} → {b['pdb_id']}")
            if len(restructured) > 25:
                L.append(f"- _{len(restructured) - 25} more_")
            L.append("")
        if added:
            L.append(f"#### New ingredients ({len(added)})")
            L.append("")
            for k in added[:25]:
                L.append(f"- `{k}` — {short(new[k]['name'])}")
            if len(added) > 25:
                L.append(f"- _{len(added) - 25} more_")
            L.append("")
        if removed:
            L.append(f"#### Dropped ({len(removed)})")
            L.append("")
            for k in removed[:25]:
                L.append(f"- `{k}` — {short(old[k]['name'])}")
            if len(removed) > 25:
                L.append(f"- _{len(removed) - 25} more_")
            L.append("")
        if recounted:
            L.append(f"#### Copy numbers moved by more than {int((COPY_CHANGE_FACTOR - 1) * 100)}% "
                     f"({len(recounted)})")
            L.append("")
            for k, a, b in recounted[:20]:
                L.append(f"- `{k}` — {a['copies']:,.0f} → {b['copies']:,.0f}")
            if len(recounted) > 20:
                L.append(f"- _{len(recounted) - 20} more_")
            L.append("")

    report_md = "\n".join(L)
    print(report_md)

    if args.markdown:
        Path(args.markdown).write_text(report_md, encoding="utf-8")
    if args.json_out:
        Path(args.json_out).write_text(json.dumps({
            "stamp": stamp,
            "changed": changed,
            "first_run": first_run,
            "counts": counts,
            "upgraded": [k for k, _, _ in upgraded],
            "downgraded": [k for k, _, _ in downgraded],
            "restructured": [{"id": k, "from": a["pdb_id"], "to": b["pdb_id"]}
                             for k, a, b in restructured],
            "added": added,
            "removed": removed,
        }, indent=2), encoding="utf-8")

    gha("changed", "true" if changed else "false")
    gha("upgraded", str(len(upgraded)))
    gha("downgraded", str(len(downgraded)))
    gha("stamp", stamp)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
