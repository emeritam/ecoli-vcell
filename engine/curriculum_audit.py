#!/usr/bin/env python3
"""Audit card coverage against the standard undergraduate curriculum.

Questions are written at the level a student would meet them in each course, from
first-year general biology through to a biochemistry or molecular biology final.
The point is not the score: it is which COURSES the model can carry a student
through, and where it goes quiet.

    python3 engine/curriculum_audit.py
    python3 engine/curriculum_audit.py --lang es
"""
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from retrieve import Index

CURRICULUM = {
"General Biology I-II (Campbell)": [
  "what are the characteristics of living things","what is a prokaryotic cell","what is a eukaryotic cell",
  "compare prokaryotic and eukaryotic cells","what are the four macromolecules","what is the plasma membrane",
  "what is diffusion and osmosis","what is cellular respiration","what is fermentation","what is binary fission",
  "what is the central dogma","what is natural selection","are viruses alive","what is a species"],
"Cell Biology (Alberts)": [
  "how is the cytoskeleton organized","what is macromolecular crowding","how do cells control their size",
  "how are proteins targeted to membranes","what is vesicle transport","how does the cell cycle work",
  "what is the structure of the cell membrane","how do cells generate ATP","what is protein folding",
  "how are proteins degraded","what is signal transduction","how do cells sense their environment"],
"Genetics (Griffiths)": [
  "what is a gene","what is a mutation","what is a plasmid","what is recombination","what is conjugation",
  "what is transduction","what is transformation","how is gene expression regulated","what is an operon",
  "what is the lac operon","what is a genome","how is DNA replicated","what is a replication fork",
  "what causes mutations","what is DNA repair","what is complementation"],
"Microbiology (Brock)": [
  "what is the Gram stain","describe the bacterial cell envelope","what is peptidoglycan","what is LPS",
  "how do bacteria move","what is chemotaxis","what is a biofilm","what is quorum sensing",
  "how do bacteria grow","what is a growth curve","what is sporulation","how do antibiotics work",
  "what is antibiotic resistance","what is an endospore","what is the microbiome","what are archaea",
  "what is horizontal gene transfer","how do bacteria get energy without oxygen"],
"Biochemistry I (Lehninger 1-13)": [
  "what is an amino acid","what is protein structure","what is an enzyme","how do enzymes work",
  "what is enzyme kinetics","what is a cofactor","what is a carbohydrate","what is a lipid",
  "what is membrane transport","what is active transport","what is bioenergetics","what is ATP",
  "what is free energy","what is the hydrophobic effect","what is pH and buffering"],
"Biochemistry II (Lehninger 14-28)": [
  "what is glycolysis","what is the citric acid cycle","what is oxidative phosphorylation",
  "what is the electron transport chain","what is chemiosmosis","how are fatty acids synthesized",
  "how are amino acids made","what is nitrogen fixation","how are nucleotides made",
  "how is metabolism regulated","what is DNA metabolism","what is RNA metabolism",
  "what is protein synthesis","how is gene expression controlled","what is the stringent response"],
"Molecular Biology": [
  "what is transcription","what is translation","what is a ribosome","what is a sigma factor",
  "what is a promoter","what is mRNA","what is tRNA","what is a codon","what is CRISPR",
  "what is a restriction enzyme","how do you clone a gene","why is E. coli used for expression",
  "what are inclusion bodies","how do you express a recombinant protein"],
"Structural Biology / Biophysics": [
  "what is a protein structure","what is X-ray crystallography","what is cryo-EM","what is the PDB",
  "what is AlphaFold","how big is a ribosome","what is a protein complex","how are structures determined",
  "what is the molecular weight of a protein","how do you measure protein size"],
}


# The same curriculum, asked the way a student in Lima or São Paulo would ask it.
# Testing the Spanish index with English questions measures nothing.
CURRICULUM_ES = {
"Biología General I-II (Campbell)": [
  "cuáles son las características de los seres vivos","qué es una célula procariota","qué es una célula eucariota",
  "diferencia entre procariotas y eucariotas","cuáles son las cuatro macromoléculas","qué es la membrana plasmática",
  "qué es la difusión y la ósmosis","qué es la respiración celular","qué es la fermentación","qué es la fisión binaria",
  "qué es el dogma central","están vivos los virus","qué es una especie"],
"Biología Celular (Alberts)": [
  "cómo se organiza el citoesqueleto","qué es el apiñamiento macromolecular","cómo controlan las células su tamaño",
  "cómo se dirigen las proteínas a las membranas","cómo funciona el ciclo celular","cuál es la estructura de la membrana",
  "cómo generan ATP las células","qué es el plegamiento de proteínas","cómo se degradan las proteínas",
  "cómo perciben las células su entorno"],
"Genética (Griffiths)": [
  "qué es un gen","qué es una mutación","qué es un plásmido","qué es la recombinación","qué es la conjugación",
  "qué es la transducción","qué es la transformación","cómo se regula la expresión génica","qué es un operón",
  "qué es el operón lac","qué es un genoma","cómo se replica el ADN","qué causa las mutaciones","qué es la reparación del ADN"],
"Microbiología (Brock)": [
  "qué es la tinción de Gram","describe la envoltura celular bacteriana","qué es el peptidoglicano","qué es el LPS",
  "cómo se mueven las bacterias","qué es la quimiotaxis","qué es una biopelícula","qué es el quórum sensing",
  "cómo crecen las bacterias","qué es la esporulación","cómo funcionan los antibióticos","qué es la resistencia a antibióticos",
  "qué es una endospora","qué es la microbiota","qué son las arqueas","qué es la transferencia horizontal de genes"],
"Bioquímica I (Lehninger 1-13)": [
  "qué es un aminoácido","qué es la estructura de las proteínas","qué es una enzima","cómo funcionan las enzimas",
  "qué es la cinética enzimática","qué es un cofactor","qué es un carbohidrato","qué es un lípido",
  "qué es el transporte de membrana","qué es el transporte activo","qué es el ATP","qué es la energía libre"],
"Bioquímica II (Lehninger 14-28)": [
  "qué es la glucólisis","qué es el ciclo del ácido cítrico","qué es la fosforilación oxidativa",
  "qué es la cadena de transporte de electrones","qué es la quimiosmosis","cómo se sintetizan los ácidos grasos",
  "cómo se fabrican los aminoácidos","qué es la fijación de nitrógeno","cómo se regula el metabolismo",
  "qué es la síntesis de proteínas","cómo se controla la expresión génica"],
"Biología Molecular": [
  "qué es la transcripción","qué es la traducción","qué es un ribosoma","qué es un factor sigma",
  "qué es un promotor","qué es el ARNm","qué es el ARNt","qué es un codón","qué es CRISPR",
  "qué es una enzima de restricción","por qué se usa E. coli para expresar proteínas","qué son los cuerpos de inclusión"],
}

CURRICULUM_PT = {
"Biologia Geral I-II (Campbell)": [
  "quais são as características dos seres vivos","o que é uma célula procariótica","o que é uma célula eucariótica",
  "diferença entre procariotos e eucariotos","quais são as quatro macromoléculas","o que é a membrana plasmática",
  "o que é difusão e osmose","o que é respiração celular","o que é fermentação","o que é fissão binária",
  "o que é o dogma central","os vírus estão vivos","o que é uma espécie"],
"Biologia Celular (Alberts)": [
  "como o citoesqueleto é organizado","o que é aglomeramento macromolecular","como as células controlam seu tamanho",
  "como as proteínas são direcionadas às membranas","como funciona o ciclo celular","qual é a estrutura da membrana",
  "como as células geram ATP","o que é enovelamento de proteínas","como as proteínas são degradadas",
  "como as células percebem o ambiente"],
"Genética (Griffiths)": [
  "o que é um gene","o que é uma mutação","o que é um plasmídeo","o que é recombinação","o que é conjugação",
  "o que é transdução","o que é transformação","como a expressão gênica é regulada","o que é um operon",
  "o que é o operon lac","o que é um genoma","como o DNA é replicado","o que causa mutações","o que é reparo do DNA"],
"Microbiologia (Brock)": [
  "o que é a coloração de Gram","descreva o envelope celular bacteriano","o que é peptidoglicano","o que é LPS",
  "como as bactérias se movem","o que é quimiotaxia","o que é um biofilme","o que é quorum sensing",
  "como as bactérias crescem","o que é esporulação","como os antibióticos funcionam","o que é resistência a antibióticos",
  "o que é um endosporo","o que é a microbiota","o que são arqueias","o que é transferência horizontal de genes"],
"Bioquímica I (Lehninger 1-13)": [
  "o que é um aminoácido","o que é estrutura de proteínas","o que é uma enzima","como as enzimas funcionam",
  "o que é cinética enzimática","o que é um cofator","o que é um carboidrato","o que é um lipídio",
  "o que é transporte de membrana","o que é transporte ativo","o que é ATP","o que é energia livre"],
"Bioquímica II (Lehninger 14-28)": [
  "o que é glicólise","o que é o ciclo do ácido cítrico","o que é fosforilação oxidativa",
  "o que é a cadeia transportadora de elétrons","o que é quimiosmose","como os ácidos graxos são sintetizados",
  "como os aminoácidos são feitos","o que é fixação de nitrogênio","como o metabolismo é regulado",
  "o que é síntese de proteínas","como a expressão gênica é controlada"],
"Biologia Molecular": [
  "o que é transcrição","o que é tradução","o que é um ribossomo","o que é um fator sigma",
  "o que é um promotor","o que é o mRNA","o que é o tRNA","o que é um códon","o que é CRISPR",
  "o que é uma enzima de restrição","por que a E. coli é usada para expressar proteínas","o que são corpos de inclusão"],
}

BY_LANG = {"en": CURRICULUM, "es": CURRICULUM_ES, "pt": CURRICULUM_PT}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="en", choices=["en","es","pt"])
    ap.add_argument("--threshold", type=float, default=12.0)
    args = ap.parse_args()
    idx = Index(args.lang)
    curriculum = BY_LANG[args.lang]

    print(f"Curriculum coverage [{args.lang}] — {idx.N:,} chunks\n")
    rows, allgaps = [], []
    for course, qs in curriculum.items():
        good = 0; gaps = []
        for q in qs:
            hits = idx.search(q, limit=4)
            card = next((h for h in hits if h["kind"]=="card"), None)
            if card and card["score"] >= args.threshold:
                good += 1
            else:
                gaps.append((q, card["id"] if card else None, card["score"] if card else 0))
        pct = 100*good/len(qs)
        rows.append((course, good, len(qs), pct))
        if gaps: allgaps.append((course, gaps))

    w = max(len(c) for c,_,_,_ in rows)
    for course, good, tot, pct in rows:
        bar = "#" * int(pct/5) + "." * (20-int(pct/5))
        print(f"  {course:<{w}}  {bar}  {good:>2}/{tot:<2} {pct:5.0f}%")
    tot_good = sum(g for _,g,_,_ in rows); tot_all = sum(t for _,_,t,_ in rows)
    print(f"\n  OVERALL: {tot_good}/{tot_all} ({100*tot_good/tot_all:.0f}%)\n")

    print("=== not covered, or covered only weakly ===")
    for course, gaps in allgaps:
        print(f"\n{course}")
        for q, cid, sc in sorted(gaps, key=lambda x: x[2]):
            print(f"   {sc:6.1f}  {q:52} {cid or '(nothing)'}")

if __name__ == "__main__":
    main()
