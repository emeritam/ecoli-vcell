#!/usr/bin/env python3
"""Reference implementation of search_knowledge, and a way to test routing from the shell.

The browser panel reimplements this same scoring in JavaScript against the same
corpus.json; keeping a Python copy means card routing can be tested in CI without a
headless browser.

    python3 engine/retrieve.py "how does the cell divide"
    python3 engine/retrieve.py "what is a nucleosome" --limit 4
    python3 engine/retrieve.py --selftest
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "index" / "corpus.json"

STOP = set("""a an and are as at be by for from has have in is it its of on or that the to with
this these those was were will can could which what how why when where who whom whose do does""".split())


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", (text or "").lower())
            if t not in STOP and len(t) > 1]


class Index:
    def __init__(self, path: Path = CORPUS):
        data = json.loads(path.read_text(encoding="utf-8"))
        self.chunks = data["chunks"]
        self.inverted = data["inverted"]
        self.N = len(self.chunks)

    def search(self, query: str, kind: str = "any", limit: int = 6) -> list[dict]:
        terms = tokenize(query)
        if not terms:
            return []

        scores: dict[int, float] = {}
        for t in terms:
            postings = self.inverted.get(t)
            if not postings:
                continue
            # idf: a term in half the corpus says almost nothing; a rare gene name says a lot
            idf = math.log(1 + self.N / len(postings))
            for i in postings:
                scores[i] = scores.get(i, 0.0) + idf

        results = []
        for i, s in scores.items():
            ch = self.chunks[i]
            if kind != "any" and ch["kind"] != kind:
                continue
            # A card that covers the question beats a single protein that merely
            # mentions one of its words. Learners ask about processes far more often
            # than about one molecule, and the cards are the reviewed material.
            if ch["kind"] == "card":
                s *= 2.2
                if any(a.lower() in query.lower() for a in ch.get("aliases", [])):
                    s *= 2.0
            elif ch.get("is_assembly"):
                s *= 1.3
            results.append((s, ch))

        results.sort(key=lambda r: -r[0])
        return [{"score": round(s, 3), **{k: v for k, v in c.items() if k != "terms"}}
                for s, c in results[:limit]]


SELFTESTS = [
    ("how does the cell divide", "binary-fission"),
    ("binary fission", "binary-fission"),
    ("what is the Z ring", "binary-fission"),
    ("mitosis", "binary-fission"),
    ("what is a nucleosome", "nucleoid-organization"),
    ("how is the DNA packaged", "nucleoid-organization"),
    ("is there a nucleus", "nucleoid-organization"),
    ("histones", "nucleoid-organization"),
    ("how is DNA copied", "dna-replication"),
    ("Okazaki fragments", "dna-replication"),
    ("origin of replication", "dna-replication"),
    ("how are proteins made", "transcription-translation"),
    ("what does the ribosome do", "transcription-translation"),
    ("mRNA splicing", "transcription-translation"),
    ("RNA polymerase", "transcription-translation"),
]


def selftest(idx: Index) -> int:
    failures = 0
    for query, expect in SELFTESTS:
        hits = idx.search(query, limit=3)
        top_card = next((h["id"] for h in hits if h["kind"] == "card"), None)
        ok = top_card == expect
        if not ok:
            failures += 1
        print(f"  {'ok ' if ok else 'FAIL'}  {query!r:38} -> {top_card}"
              + ("" if ok else f"   (expected {expect})"))
    print(f"\n{len(SELFTESTS) - failures}/{len(SELFTESTS)} routed correctly")
    return 1 if failures else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="*")
    ap.add_argument("--kind", default="any", choices=["any", "card", "ingredient"])
    ap.add_argument("--limit", type=int, default=6)
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if not CORPUS.exists():
        print(f"ERROR: {CORPUS} missing — run engine/build_index.py first", file=sys.stderr)
        return 1
    idx = Index()

    if args.selftest:
        print(f"routing self-test against {idx.N:,} chunks\n")
        return selftest(idx)

    if not args.query:
        ap.error("give a query, or --selftest")

    for h in idx.search(" ".join(args.query), args.kind, args.limit):
        tag = "CARD" if h["kind"] == "card" else "    "
        print(f"{h['score']:7.2f} {tag} {h['id']:22} {h['title'][:46]}")
        if h["kind"] == "ingredient":
            print(f"{'':14}{h['text'][:110]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
