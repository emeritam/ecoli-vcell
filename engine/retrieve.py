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
def corpus_path(lang="en"):
    return HERE / "index" / ("corpus.json" if lang == "en" else f"corpus.{lang}.json")

class Index:
    """Mirrors the JavaScript in engine/preview: same stop list, same plural handling,
    same term bridge, same card boost. Kept in Python so routing can be tested in CI
    without a headless browser."""

    def __init__(self, lang: str = "en"):
        path = corpus_path(lang)
        data = json.loads(path.read_text(encoding="utf-8"))
        self.lang = lang
        self.chunks = data["chunks"]
        self.inverted = data["inverted"]
        self.stop = set(data.get("stop") or [])
        self.bridge = data.get("bridge") or {}
        self.N = len(self.chunks)

    def tokenize(self, text):
        return [t for t in re.findall(r"[a-z0-9áéíóúüñãõâêôçà]+", (text or "").lower())
                if t not in self.stop and len(t) > 1]

    def variants(self, t):
        out = [t]
        if t in self.bridge:
            out.append(self.bridge[t])
        if t.endswith("ies") and len(t) > 4:
            out.append(t[:-3] + "y")
        elif t.endswith("es") and len(t) > 3:
            out.append(t[:-2])
        if t.endswith("s") and len(t) > 3:
            out.append(t[:-1])
        else:
            out.append(t + "s")
        return out

    def search(self, query: str, kind: str = "any", limit: int = 6) -> list[dict]:
        terms = self.tokenize(query)
        if not terms:
            return []

        scores: dict[int, float] = {}
        for t in terms:
            seen = set()
            for n, v in enumerate(self.variants(t)):
                if v in seen:
                    continue
                seen.add(v)
                postings = self.inverted.get(v)
                if not postings:
                    continue
                # idf: a term in half the corpus says almost nothing; a rare gene name
                # says a lot. A bridged or pluralised guess counts for less.
                idf = math.log(1 + self.N / len(postings)) * (1.0 if n == 0 else 0.7)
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


SELFTESTS_ES = [
    ("cómo se divide la célula", "binary-fission"),
    ("fisión binaria", "binary-fission"),
    ("mitosis", "binary-fission"),
    ("qué es un nucleosoma", "nucleoid-organization"),
    ("hay núcleo", "nucleoid-organization"),
    ("histonas", "nucleoid-organization"),
    ("cómo se copia el ADN", "dna-replication"),
    ("fragmentos de Okazaki", "dna-replication"),
    ("cómo se fabrican las proteínas", "transcription-translation"),
    ("qué hace el ribosoma", "transcription-translation"),
    ("de qué está hecha la pared celular", "cell-envelope"),
    ("por qué funciona la penicilina", "antibiotics-and-resistance"),
    ("qué es una bacteria", "what-is-a-bacterium"),
    ("qué es un plásmido", "living-together"),
    ("qué es una chaperona", "protein-quality-control"),
    ("cómo se mueven las bacterias", "chemotaxis-and-motility"),
    ("cómo entran los nutrientes", "membrane-transport"),
    ("tienen mitocondrias las bacterias", "energy-and-atp"),
    ("qué es un centro hierro-azufre", "metals-and-metalloproteins"),
    ("por qué la célula necesita hierro", "metals-and-metalloproteins"),
    ("por qué E. coli", "ecoli-in-the-lab"),
]

SELFTESTS_PT = [
    ("como a célula se divide", "binary-fission"),
    ("fissão binária", "binary-fission"),
    ("mitose", "binary-fission"),
    ("o que é um nucleossomo", "nucleoid-organization"),
    ("existe núcleo", "nucleoid-organization"),
    ("histonas", "nucleoid-organization"),
    ("como o DNA é copiado", "dna-replication"),
    ("fragmentos de Okazaki", "dna-replication"),
    ("como as proteínas são feitas", "transcription-translation"),
    ("o que faz o ribossomo", "transcription-translation"),
    ("do que é feita a parede celular", "cell-envelope"),
    ("por que a penicilina funciona", "antibiotics-and-resistance"),
    ("o que é uma bactéria", "what-is-a-bacterium"),
    ("o que é um plasmídeo", "living-together"),
    ("o que é uma chaperona", "protein-quality-control"),
    ("como as bactérias se movem", "chemotaxis-and-motility"),
    ("como os nutrientes entram", "membrane-transport"),
    ("bactérias têm mitocôndrias", "energy-and-atp"),
    ("o que é um centro ferro-enxofre", "metals-and-metalloproteins"),
    ("por que a célula precisa de ferro", "metals-and-metalloproteins"),
    ("por que E. coli", "ecoli-in-the-lab"),
]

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
    ("what is the cell wall made of", "cell-envelope"),
    ("Gram positive", "cell-envelope"),
    ("why does penicillin work", "antibiotics-and-resistance"),
    ("what is a bacteria", "what-is-a-bacterium"),
    ("prokaryote vs eukaryote", "what-is-a-bacterium"),
    ("what is the cytoplasm", "what-is-a-bacterium"),
    ("what is a biofilm", "living-together"),
    ("what is a plasmid", "living-together"),
    ("what is a chaperone", "protein-quality-control"),
    ("what is a mutation", "dna-damage-and-mutation"),
    ("what is an operon", "gene-regulation"),
    ("how do bacteria move", "chemotaxis-and-motility"),
    ("what is an enzyme", "enzymes-and-metabolism"),
    ("how do nutrients get in", "membrane-transport"),
    ("ABC transporter", "membrane-transport"),
    ("do bacteria have mitochondria", "energy-and-atp"),
    ("how does the cell make ATP", "energy-and-atp"),
    ("proton motive force", "energy-and-atp"),
    ("what is an iron sulfur cluster", "metals-and-metalloproteins"),
    ("why does the cell need iron", "metals-and-metalloproteins"),
    ("what is EXAFS", "metals-and-metalloproteins"),
    ("how do you express a protein in E. coli", "ecoli-in-the-lab"),
    ("why is my protein insoluble", "ecoli-in-the-lab"),
    ("what is the T7 promoter", "ecoli-in-the-lab"),
    ("how do we know what proteins look like", "where-these-shapes-come-from"),
]


def selftest(idx: Index, cases=None) -> int:
    failures = 0
    for query, expect in (cases or SELFTESTS):
        hits = idx.search(query, limit=3)
        top_card = next((h["id"] for h in hits if h["kind"] == "card"), None)
        ok = top_card == expect
        if not ok:
            failures += 1
        print(f"  {'ok ' if ok else 'FAIL'}  {query!r:38} -> {top_card}"
              + ("" if ok else f"   (expected {expect})"))
    n = len(cases or SELFTESTS)
    print(f"  {n - failures}/{n} routed correctly\n")
    return failures


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="*")
    ap.add_argument("--kind", default="any", choices=["any", "card", "ingredient"])
    ap.add_argument("--limit", type=int, default=6)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--lang", default="en", choices=["en", "es", "pt"])
    args = ap.parse_args()

    if args.selftest:
        failures = 0
        for lang, cases in (("en", SELFTESTS), ("es", SELFTESTS_ES), ("pt", SELFTESTS_PT)):
            if not corpus_path(lang).exists():
                print(f"ERROR: {corpus_path(lang)} missing — run build_index.py", file=sys.stderr)
                return 1
            idx = Index(lang)
            print(f"[{lang}] routing self-test against {idx.N:,} chunks")
            failures += selftest(idx, cases)
        print("ALL PASS" if not failures else f"{failures} FAILURE(S)")
        return 1 if failures else 0

    if not corpus_path(args.lang).exists():
        print(f"ERROR: {corpus_path(args.lang)} missing — run build_index.py", file=sys.stderr)
        return 1
    idx = Index(args.lang)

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
