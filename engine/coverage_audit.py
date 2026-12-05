import sys, json
sys.path.insert(0, 'engine')
from retrieve import Index

Q = {
"basics": ["what is a bacteria","are bacteria alive","how big is E. coli","can I see a bacterium","what is E. coli",
  "is E. coli dangerous","why is E. coli used in labs","what shape is E. coli","how many cells are in my gut",
  "what is inside a cell","what is a cell made of","how old are bacteria","what is the smallest living thing"],
"vs others": ["prokaryote vs eukaryote","how is a bacterium different from my cells","is a virus a cell",
  "bacteria vs virus","what is an archaea","do bacteria have organelles","do bacteria have a nucleus",
  "do bacteria have mitochondria","where did mitochondria come from","are bacteria plants"],
"division/growth": ["how does the cell divide","how fast do bacteria grow","how long does it take to divide",
  "do bacteria age","how do bacteria reproduce","do bacteria have sex","what is a generation time"],
"dna": ["what is DNA","how is DNA copied","how much DNA is in a cell","what is a gene","what is a plasmid",
  "what is a nucleosome","how is DNA repaired","what happens if DNA is damaged","what is a mutation",
  "what is CRISPR","how do bacteria share genes","what is horizontal gene transfer","what is a chromosome"],
"proteins": ["how are proteins made","what is a ribosome","what is a protein","how do proteins fold",
  "what happens when a protein misfolds","what is a chaperone","how are proteins destroyed","what is an enzyme",
  "how do enzymes work","what is the most abundant protein"],
"envelope": ["what is the cell wall made of","what is the cell membrane","Gram positive vs Gram negative",
  "why does the Gram stain work","what is LPS","what is a porin","what is peptidoglycan","what is the periplasm"],
"energy": ["how does the cell make energy","what is ATP","how does ATP synthase work","what is respiration",
  "what is fermentation","can bacteria live without oxygen","what do bacteria eat","what is glycolysis",
  "what is the TCA cycle","what is the proton motive force","how do bacteria get carbon"],
"transport": ["how do nutrients get in","what is active transport","how do bacteria take up iron",
  "how do proteins get out of the cell","what is an efflux pump","what happens in pure water","what is osmosis"],
"movement": ["how do bacteria move","what is a flagellum","how does the flagellar motor work","what is chemotaxis",
  "how do bacteria find food","can bacteria swim","what are pili","how do bacteria stick to things","what is a biofilm"],
"medicine": ["how do antibiotics work","why does penicillin work","what is antibiotic resistance",
  "why are some bacteria hard to kill","how do bacteria cause disease","what is an endotoxin","what is a probiotic",
  "can E. coli make you sick","what is a superbug","how does bleach kill bacteria"],
"regulation": ["how do bacteria control their genes","what is an operon","what is the lac operon",
  "how do bacteria respond to stress","what is quorum sensing","how do bacteria sense their environment",
  "what is a sigma factor","how do bacteria survive starvation","what is a heat shock response"],
"structure": ["what is the cytoplasm","how crowded is the cytoplasm","what is the nucleoid","how many proteins in a cell",
  "what holds the cell's shape","why is the cell a rod","what is a spore","do bacteria have a cytoskeleton"],
"metabolism": ["what is metabolism","how does the cell build things","where do amino acids come from",
  "how are lipids made","what is a metabolic pathway","how does the cell store energy"],
}

idx = Index("en")
gaps, weak, ok = [], [], []
for cat, qs in Q.items():
    for q in qs:
        hits = idx.search(q, limit=4)
        card = next((h for h in hits if h["kind"]=="card"), None)
        if not card:
            gaps.append((cat,q,None,0))
        elif card["score"] < 12:
            weak.append((cat,q,card["id"],card["score"]))
        else:
            ok.append((cat,q,card["id"],card["score"]))

print(f"TOTAL {sum(len(v) for v in Q.values())} questions")
print(f"  routed to a card (score>=12): {len(ok)}")
print(f"  weak match (score<12):        {len(weak)}")
print(f"  no card at all:               {len(gaps)}\n")
print("=== NO CARD ===")
for c,q,_,_ in gaps: print(f"  [{c}] {q}")
print("\n=== WEAK ===")
for c,q,cid,sc in sorted(weak, key=lambda x:x[3]): print(f"  {sc:6.1f} [{c}] {q:52} -> {cid}")
