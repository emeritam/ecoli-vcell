# Card review checklist

> **Provenance, stated plainly.** Every card below was written by Claude from its own
> general knowledge. Claude did **not** read Lehninger, and did **not** read the papers
> listed under `sources`. Those citations are *where a claim should be verifiable*, not
> *where it came from*. Until a card is checked, treat every number in it as unverified.

_Generated 2026-12-05 — 18 cards, 0 reviewed._

## How to mark a card reviewed

In the card's JSON, set:

```json
"review": { "status": "reviewed", "by": "Mery Mendoza", "date": "2026-12-05",
             "notes": "checked against Lehninger ch. N and <paper>" }
```

Then `python3 engine/build_index.py` and, once all are done,
`python3 engine/build_index.py --strict-review` in CI so an unreviewed card fails the build.

---

## [ ] `antibiotics-and-resistance` — Antibiotics, and why they stop working

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** CORRECTED 2026-12-05 after a sourced fact-check (PubMed/PMC) that found four substantive errors: humans have no gyrase; trimethoprim's target DHFR DOES exist in humans; antibiotic-induced endotoxin release is highest with slow filamenting lysis, not fast killing; and murA was wrongly listed as a beta-lactam target (it is fosfomycin's). Target protection added as a fifth resistance mechanism. The added sources were retrieved and read by that fact-check, not by the AI that wrote this card. STILL AWAITING HUMAN REVIEW — the clinical content in particular. Unresolved: no sourced figure for the concentration at which lipid A is detected.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Every antibiotic exploits a difference between bacterial and human cells — sometimes absolute, often only a matter of degree
- [ ] The commonest targets are the wall, the 70S ribosome, gyrase, RNA polymerase and folate synthesis
- [ ] You have no gyrase and no dihydropteroate synthase; you DO have dihydrofolate reductase, so trimethoprim works on affinity, not absence
- [ ] Resistance works five ways: destroy the drug, pump it out, change the target, protect the target, keep it out
- [ ] Resistance genes travel between species on plasmids, so resistance need not evolve twice
- [ ] A Gram-negative cell starts with an outer membrane and efflux pumps already in its favour
- [ ] Antibiotic-induced endotoxin release is highest with slow, filamenting killing — not with fast killing

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Walsh 2003, Antibiotics: Actions, Origins, Resistance, ASM Press
- Blair et al. 2015, Molecular mechanisms of antibiotic resistance, Nat Rev Microbiol 13:42  ·  doi:10.1038/nrmicro3380
- D'Costa et al. 2011, Antibiotic resistance is ancient, Nature 477:457  ·  doi:10.1038/nature10388
- Raetz & Whitfield 2002, Lipopolysaccharide endotoxins, Annu Rev Biochem 71:635  ·  doi:10.1146/annurev.biochem.71.110601.135414
- Lepper et al. 2002, Clinical implications of antibiotic-induced endotoxin release in septic shock, Intensive Care Med 28:824  ·  doi:10.1007/s00134-002-1330-6
- Wilson et al. 2020, Target protection as a key antibiotic resistance mechanism, Nat Rev Microbiol 18:637  ·  doi:10.1038/s41579-020-0386-z
- Ranjitkar et al. 2019, Target (MIC) and PBP binding of beta-lactams in E. coli, mSphere 4:e00074-19  ·  doi:10.1128/mSphere.00074-19
- Campbell et al. 2001, Structural mechanism for rifampicin inhibition of bacterial RNA polymerase, Cell 104:901  ·  doi:10.1016/s0092-8674(01)00286-0
- Klobucar et al. 2021, Chemical screens in E. coli and the outer membrane permeability barrier, ACS Chem Biol 16:929  ·  doi:10.1021/acschembio.1c00179

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `binary-fission` — How E. coli divides

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge and not yet checked against the cited sources. Verify the divisome assembly order and the Min/SlmA description before this is shown to learners.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] The division machine is a ring of FtsZ, a tubulin relative, on the inside of the inner membrane
- [ ] FtsZ filaments treadmill around the ring rather than contracting
- [ ] Min oscillation and nucleoid occlusion together place the ring at midcell
- [ ] FtsI and FtsW build the new wall; amidases then cut it to separate the daughters
- [ ] There is no spindle, no centrosome and no mitosis — the chromosome is moved by other means

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Bi & Lutkenhaus 1991, FtsZ ring structure associated with division in Escherichia coli, Nature 354:161  ·  doi:10.1038/354161a0
- Bisson-Filho et al. 2017, Treadmilling by FtsZ filaments drives peptidoglycan synthesis and bacterial cell division, Science 355:739  ·  doi:10.1126/science.aak9973
- Du & Lutkenhaus 2017, Assembly and activation of the Escherichia coli divisome, Trends in Microbiology 25:781  ·  doi:10.1016/j.tim.2017.04.008
- EcoCyc: cell division

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `cell-envelope` — The cell envelope: membranes and wall

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. Check the peptidoglycan thickness, the porin size cutoff and the Lpp copy number against the cited reviews and against Lehninger ch. 11 before use.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Three layers: inner membrane, periplasm with a thin peptidoglycan wall, outer membrane
- [ ] The inner membrane does the work a mitochondrion does in your cells
- [ ] The wall is one giant covalently linked molecule, holding shape against several atmospheres of turgor
- [ ] The outer membrane carries LPS on its outer face and is a serious permeability barrier
- [ ] Porins are the way in, with a size cutoff around 600 Da
- [ ] Beta-lactams attack wall cross-linking; efflux pumps push drugs back out

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Silhavy, Kahne & Walker 2010, The bacterial cell envelope, Cold Spring Harb Perspect Biol 2:a000414  ·  doi:10.1101/cshperspect.a000414
- Vollmer, Blanot & de Pedro 2008, Peptidoglycan structure and architecture, FEMS Microbiol Rev 32:149  ·  doi:10.1111/j.1574-6976.2007.00094.x
- Nikaido 2003, Molecular basis of bacterial outer membrane permeability revisited, Microbiol Mol Biol Rev 67:593  ·  doi:10.1128/MMBR.67.4.593-656.2003
- Lehninger Principles of Biochemistry, chapter 11 (Biological Membranes and Transport) and chapter 7 (Carbohydrates), for membrane architecture and peptidoglycan chemistry

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `chemotaxis-and-motility` — Swimming and sensing: how the cell finds food

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. Check the motor speed, the switching time and the claim about diffusion beating swimming at short range (Purcell) before use.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] The flagellar motor is driven by the proton gradient directly, not by ATP
- [ ] Counter-clockwise rotation bundles the flagella and the cell runs; a reversal makes it tumble
- [ ] The cell cannot steer: it biases a random walk by tumbling less when conditions improve
- [ ] Receptor methylation is a short-term memory, letting the cell compare now with a second ago
- [ ] At this scale inertia is irrelevant — stop pushing and the cell stops instantly
- [ ] Pili are for sticking, not swimming; FimH grips mannose on host surfaces

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Berg 2003, The rotary motor of bacterial flagella, Annu Rev Biochem 72:19  ·  doi:10.1146/annurev.biochem.72.121801.161737
- Berg & Brown 1972, Chemotaxis in Escherichia coli analysed by three-dimensional tracking, Nature 239:500  ·  doi:10.1038/239500a0
- Purcell 1977, Life at low Reynolds number, Am J Phys 45:3  ·  doi:10.1119/1.10903
- Parkinson, Hazelbauer & Falke 2015, Signaling and sensory adaptation in Escherichia coli chemoreceptors, Trends Microbiol 23:257  ·  doi:10.1016/j.tim.2015.03.003

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `dna-damage-and-mutation` — Damage, repair and mutation

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. The layered error-rate figures and the per-genome mutation rate are the numbers most worth checking against Lehninger ch. 25.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Accuracy is built in three layers: selection, proofreading, then mismatch repair
- [ ] Mismatch repair knows which strand is new because it is not yet methylated
- [ ] Mutation is not a malfunction — it is the raw material evolution works on
- [ ] RecA repairs broken forks by recombination and triggers the SOS response
- [ ] Under heavy damage the cell deliberately switches on sloppy polymerases to survive
- [ ] Restriction enzymes and CRISPR are the cell's defences against viruses

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Friedberg et al., DNA Repair and Mutagenesis, 2nd ed., ASM Press
- Schlacher & Goodman 2007, Lessons from 50 years of SOS DNA-damage-induced mutagenesis, Nat Rev Mol Cell Biol 8:587  ·  doi:10.1038/nrm2198
- Barrangou et al. 2007, CRISPR provides acquired resistance against viruses in prokaryotes, Science 315:1709  ·  doi:10.1126/science.1138140
- Lehninger Principles of Biochemistry, chapter 25 (DNA Metabolism)

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `dna-replication` — Copying the chromosome

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. Check the fork rate, Okazaki fragment length and the Tus/ter description before use.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] One origin, two forks, bidirectional around a circular chromosome
- [ ] About 1,000 bases per second per fork; around 40 minutes for the whole genome
- [ ] The beta sliding clamp is what makes Pol III fast and processive
- [ ] Lagging strand is built as Okazaki fragments, then Pol I and ligase tidy the joins
- [ ] Gyrase handles the supercoiling ahead; topoisomerase IV unlinks the finished copies
- [ ] At fast growth, new rounds start before the old ones finish — multifork replication

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Kornberg & Baker, DNA Replication, 2nd ed., University Science Books
- Reyes-Lamothe et al. 2010, Stoichiometry and architecture of active DNA replication machinery in Escherichia coli, Science 328:498  ·  doi:10.1126/science.1185757
- Fossum et al. 2007, Organization of sister origins and replisomes for multifork replication in Escherichia coli, EMBO J 26:4514  ·  doi:10.1038/sj.emboj.7601871
- EcoCyc: DNA replication

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `ecoli-in-the-lab` — E. coli in the lab: why this organism, and what it costs

**Provenance:** `claude-sourced` — drafted by an AI while reading retrieved sources — better grounded, still unverified

**Specifically check:** Drafted while reading the cited sources; every number here comes from one of them. SOURCED AND SOLID: genome figures and the 38% unannotated share (Blattner 1997); T7 promoter absence in E. coli, >50% total cell protein in <=3 h, and basal-polymerase plasmid instability (Studier & Moffatt 1986); the lactose/glucose/aeration behaviour and the several-fold auto-induction advantage (Studier 2005); host death on induction and the selection of C41/C43 (Miroux & Walker 1996); the conditional role of codon usage (Supek & Smuc 2010); DsbA as periplasmic oxidase with the oxidised form less stable (Li & Hu 2002). LEAST CONFIDENT / NOT VERIFIED HERE: (1) the claim that the cytoplasm is a reducing compartment is implied by the DsbA/periplasm logic but I did not retrieve a source for it, and trxA/trxB/grxA are listed as ingredients on that reasoning alone; (2) E. coli's lack of N-linked glycosylation is stated in the contrast section from general knowledge only - my search for a Campylobacter/E. coli glycosylation-transfer source returned nothing, so this needs a citation or removal; (3) 'many lineages have never been grown in culture' in across_prokaryotes is unsourced and deliberately carries no number; (4) the Bacillus secretion advantage and the claim that thermophilic proteins are over-represented among solved structures are both unsourced here - the second overlaps where-these-shapes-come-from, which makes a similar point about the PDB being a sample of what was tractable; (5) the DsbA citation is a Chinese-language paper with no DOI, found via PubMed - it supports the claim but a stronger English-language reference would be better. NOT COVERED, deliberately: His-tag and IMAC purification, doubling time, and plasmid copy number, because I could not source figures for them and rule 3 says leave them out rather than estimate.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] The K-12 genome is 4,639,221 bp with 4,288 protein-coding genes; 38% had no attributed function when published
- [ ] T7 promoters do not occur naturally in E. coli, so a T7 construct is silent until T7 RNA polymerase is supplied
- [ ] An induced target can exceed 50% of total cell protein in three hours or less
- [ ] The leakiness of the same system is why toxic constructs will not clone — basal polymerase destabilises the plasmid before induction
- [ ] Over-production frequently kills the host; C41(DE3) and C43(DE3) were selected from the survivors
- [ ] Unintended induction in rich media comes from traces of lactose — which is also what auto-induction media exploit deliberately
- [ ] Rare codons matter mainly when the 5' mRNA structure is weak; they are not a general explanation for poor expression
- [ ] Disulfide-bonded targets go to the periplasm, where DsbA forms the bonds

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Blattner et al. 1997, The complete genome sequence of Escherichia coli K-12, Science 277:1453  ·  doi:10.1126/science.277.5331.1453
- Studier & Moffatt 1986, Use of bacteriophage T7 RNA polymerase to direct selective high-level expression of cloned genes, J Mol Biol 189:113  ·  doi:10.1016/0022-2836(86)90385-2
- Studier 2005, Protein production by auto-induction in high density shaking cultures, Protein Expr Purif 41:207  ·  doi:10.1016/j.pep.2005.01.016
- Miroux & Walker 1996, Over-production of proteins in Escherichia coli: mutant hosts that allow synthesis of some membrane proteins and globular proteins at high levels, J Mol Biol 260:289  ·  doi:10.1006/jmbi.1996.0399
- Supek & Smuc 2010, On relevance of codon usage to expression of synthetic and natural genes in Escherichia coli, Genetics 185:1129  ·  doi:10.1534/genetics.110.115477
- Kachhawaha et al. 2023, Bioprocessing of recombinant proteins from Escherichia coli inclusion bodies, Prep Biochem Biotechnol 53:728  ·  doi:10.1080/10826068.2022.2155835
- Li & Hu 2002, Redox properties and conformational changes of DsbA protein from Escherichia coli periplasm, Acta Biochim Biophys Sin 34:583

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `energy-and-atp` — Where the energy comes from

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. Check the bo3 vs bd oxygen-affinity and pumping-stoichiometry claims, and the fermentation product list, against Unden & Bongaerts and Lehninger ch. 19.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] No mitochondria: the inner membrane is the respiratory membrane
- [ ] Electrons flow through a quinone pool; protons are pumped out; the gradient is the battery
- [ ] The proton-motive force also drives transport and spins the flagellum directly
- [ ] The chain is modular — E. coli rebuilds it for high oxygen, low oxygen, or none at all
- [ ] ATP synthase is a rotary motor, and it runs backwards when the cell needs it to
- [ ] With no acceptor it ferments, yielding far less ATP and a diagnostic mix of acids

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Unden & Bongaerts 1997, Alternative respiratory pathways of Escherichia coli, Biochim Biophys Acta 1320:217  ·  doi:10.1016/S0005-2728(97)00034-0
- Boyer 1997, The ATP synthase — a splendid molecular machine, Annu Rev Biochem 66:717  ·  doi:10.1146/annurev.biochem.66.1.717
- Mitchell 1961, Coupling of phosphorylation to electron and hydrogen transfer by a chemi-osmotic type of mechanism, Nature 191:144  ·  doi:10.1038/191144a0
- Lehninger Principles of Biochemistry, chapters 13 (Bioenergetics), 19 (Oxidative Phosphorylation) and 14 (Glycolysis and Fermentation)

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `enzymes-and-metabolism` — Enzymes and the chemistry of growing

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. The 10^10 rate-enhancement figure, the glycolysis ATP/NADH yields and the claim that E. coli makes all twenty amino acids are the three to check first — Lehninger ch. 6 and 14 cover all of them.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Enzymes lower the activation barrier; they never change which way a reaction goes
- [ ] Specificity comes from the active site; many enzymes need a metal or vitamin-derived cofactor
- [ ] Glycolysis is shared by essentially every organism on Earth
- [ ] The TCA cycle is as much a supplier of building blocks as a source of energy
- [ ] Given glucose and ammonium, E. coli builds all 20 amino acids and every nucleotide itself
- [ ] Long pathways exist so energy comes in usable amounts and can be regulated at single steps

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Nelson & Cox, Lehninger Principles of Biochemistry, chapters 6 (Enzymes), 14 (Glycolysis), 16 (The Citric Acid Cycle), 21-22 (Biosynthesis)
- Neidhardt, Ingraham & Schaechter, Physiology of the Bacterial Cell: A Molecular Approach, Sinauer
- EcoCyc: E. coli metabolic pathways
- Bar-Even et al. 2011, The moderately efficient enzyme, Biochemistry 50:4402  ·  doi:10.1021/bi2002289

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `gene-regulation` — Deciding which genes to use

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. Check the number of two-component systems in E. coli and the ppGpp/DksA mechanism against the cited reviews and Lehninger ch. 28.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Control is mostly at transcription — there is no nucleus and messages live only minutes
- [ ] An operon reads several genes of one pathway from a single promoter, so they switch on together
- [ ] The lac operon computes 'lactose AND NOT glucose' using LacI and CRP: a logic gate made of proteins
- [ ] Swapping a sigma factor changes which promoters the polymerase can see, moving hundreds of genes at once
- [ ] Two-component systems sense the outside: a membrane kinase phosphorylates a DNA-binding partner
- [ ] ppGpp shuts down ribosome production within seconds of starvation
- [ ] Quorum sensing lets a population switch on genes only worth expressing in a crowd

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Jacob & Monod 1961, Genetic regulatory mechanisms in the synthesis of proteins, J Mol Biol 3:318  ·  doi:10.1016/S0022-2836(61)80072-7
- Browning & Busby 2016, Local and global regulation of transcription initiation in bacteria, Nat Rev Microbiol 14:638  ·  doi:10.1038/nrmicro.2016.103
- Potrykus & Cashel 2008, (p)ppGpp: still magical?, Annu Rev Microbiol 62:35  ·  doi:10.1146/annurev.micro.62.081307.162903
- Lehninger Principles of Biochemistry, chapter 28 (Regulation of Gene Expression)

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `living-together` — Plasmids, biofilms and life in a community

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. Check the gut bacterial count (Sender 2016 revised the old 10:1 figure), the E. coli share of gut flora, and the probiotic statement, which should stay cautious.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Most bacteria live in biofilms, not free-swimming, and biofilms resist antibiotics far better
- [ ] Plasmids are independent DNA circles that move between cells, often between species
- [ ] Conjugation, transformation and transduction all move genes sideways, so a bacterial genome is a river with tributaries
- [ ] E. coli K-12 has had its F plasmid removed, which is part of why it is a safe lab strain
- [ ] E. coli does not sporulate — it waits out hard times with the RpoS stress programme
- [ ] Persisters survive antibiotics by not growing, which is not the same as being resistant
- [ ] Your gut holds 10^13-10^14 bacteria; E. coli is a normal and minor member of that community

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Flemming & Wingender 2010, The biofilm matrix, Nat Rev Microbiol 8:623  ·  doi:10.1038/nrmicro2415
- Thomas & Nielsen 2005, Mechanisms of, and barriers to, horizontal gene transfer between bacteria, Nat Rev Microbiol 3:711  ·  doi:10.1038/nrmicro1234
- Sender, Fuchs & Milo 2016, Revised estimates for the number of human and bacteria cells in the body, PLoS Biol 14:e1002533  ·  doi:10.1371/journal.pbio.1002533
- Lewis 2010, Persister cells, Annu Rev Microbiol 64:357  ·  doi:10.1146/annurev.micro.112408.134306

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `membrane-transport` — Getting things in and out

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. The 'quarter of the inner membrane proteome' figure and the Tat folded-substrate claim are the two most worth checking.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Around a quarter of the inner membrane proteome is transport machinery
- [ ] Paid for with ATP (ABC transporters) or with the proton gradient (LacY and relatives)
- [ ] The PTS phosphorylates sugars as they enter so they cannot leak back out
- [ ] TonB and ExbBD transduce energy across the periplasm to power outer membrane uptake
- [ ] SecYEG exports unfolded proteins; Tat exports already-folded ones
- [ ] MscL and MscS are pressure-relief valves that open on membrane tension

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Nikaido 2003, Molecular basis of bacterial outer membrane permeability revisited, Microbiol Mol Biol Rev 67:593  ·  doi:10.1128/MMBR.67.4.593-656.2003
- Davidson et al. 2008, Structure, function, and evolution of bacterial ATP-binding cassette systems, Microbiol Mol Biol Rev 72:317  ·  doi:10.1128/MMBR.00031-07
- Booth & Blount 2012, The MscS and MscL families of mechanosensitive channels act as microbial emergency release valves, J Bacteriol 194:4802  ·  doi:10.1128/JB.00576-12
- Lehninger Principles of Biochemistry, chapter 11 (Biological Membranes and Transport)

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `metals-and-metalloproteins` — Metals: the atoms the cell cannot make

**Provenance:** `claude-sourced` — drafted by an AI while reading retrieved sources — better grounded, still unverified

**Specifically check:** Drafted while reading the cited sources. Mery is an XAS specialist - the XAS paragraph is the one she should rewrite outright, and it is written deliberately plainly so there is something to push against. SOURCED AND SOLID: 'almost half of all enzymes' and the geological/habitat variation in metal availability (Waldron 2009); IscR as a [2Fe-2S] regulator repressing iscRSUA, with repression reduced in assembly-null strains (Schwartz 2001); IscU/SufB scaffolds, IscA/SufA and ErpA carriers, target-dependent routes and SufA bypassing ErpA (Vinella 2013); zinc inhibiting biogenesis but not pre-assembled clusters, with cysteine-to-serine abolishing zinc binding (Li 2019); anaerobic copper accumulation, the 0.2 mM CuCl2 figure, and Fe-S specificity of the effect (Tan 2017); the mitochondrial ISC contrast, three-step mechanism, ~20 components and >10 essential genes (Lill & Freibert 2020; Lill & Muhlenhoff 2005); XAS element specificity, XANES/EXAFS division, minimal sample prep, access to spectroscopically silent Zn(II)/Cu(I), and the averaging limitation (Zhang 2019; Ward 2014). LEAST CONFIDENT / NOT VERIFIED HERE: (1) the whole enterobactin and TonB-ExbBD paragraph is written from general knowledge - I could not retrieve a source for enterobactin biosynthesis, FepA recapture, or TonB energisation in the time available, so every claim in it needs a citation before use, and no number appears in it on purpose; (2) likewise Fur as the global iron regulator and bacterioferritin/ferritin as iron stores - stated without a retrieved source; (3) across_prokaryotes is the weakest section: the anaerobe/archaeal Fe-S reliance, nitrogenase molybdenum, archaeal tungsten, and the Gram-positive surface-lipoprotein route are all unsourced here, though the final sentence about geological variation is Waldron 2009; (4) IscR is described as 'encoded immediately upstream of the assembly genes', which is Schwartz 2001's wording for iscRSUA - note that iscS and iscU are NOT present in this repository's ingredients bundle, so the prose names them but the ingredients list cannot, which may read oddly in the viewer; (5) the claim that oxygen destroys exposed Fe-S clusters is general knowledge used to motivate the anaerobe contrast and is not cited. CHECK AGAINST THE BUNDLE: cusB is listed in the bundle as CYTO, which looks like a compartment annotation error upstream rather than a card problem - it is not used here.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Almost half of all enzymes must associate with a particular metal to function
- [ ] Metals cannot be synthesised — only acquired, sensed and placed correctly
- [ ] E. coli builds Fe-S clusters with two parallel systems, Isc and Suf, assembling on IscU or SufB scaffolds and delivering through carriers IscA/SufA and ErpA
- [ ] IscR is itself a [2Fe-2S] protein that represses the assembly operon, so the cell regulates assembly using the product of assembly
- [ ] Iron is abundant but unavailable: enterobactin scavenges it, FepA takes it back in, and TonB-ExbBD pays for transport the outer membrane cannot pay for itself
- [ ] Zinc and copper poison the cell specifically, by occupying the thiol sites where iron belongs and blocking Fe-S assembly — pre-assembled clusters survive
- [ ] Copper does this far more severely without oxygen, where E. coli accumulates more of it
- [ ] XAS is element-specific, needs no crystal, and reaches Zn(II) and Cu(I) that other spectroscopies cannot — but it averages over every site in the sample

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Waldron, Rutherford, Ford & Robinson 2009, Metalloproteins and metal sensing, Nature 460:823  ·  doi:10.1038/nature08300
- Schwartz et al. 2001, IscR, an Fe-S cluster-containing transcription factor, represses expression of Escherichia coli genes encoding Fe-S cluster assembly proteins, PNAS 98:14895  ·  doi:10.1073/pnas.251550898
- Vinella et al. 2013, In vivo [Fe-S] cluster acquisition by IscR and NsrR, two stress regulators in Escherichia coli, Mol Microbiol 87:493  ·  doi:10.1111/mmi.12135
- Li et al. 2019, Zinc toxicity and iron-sulfur cluster biogenesis in Escherichia coli, Appl Environ Microbiol 85:e01967-18  ·  doi:10.1128/AEM.01967-18
- Tan et al. 2017, Anaerobic copper toxicity and iron-sulfur cluster biogenesis in Escherichia coli, Appl Environ Microbiol 83:e00867-17  ·  doi:10.1128/AEM.00867-17
- Lill & Freibert 2020, Mechanisms of mitochondrial iron-sulfur protein biogenesis, Annu Rev Biochem 89:471  ·  doi:10.1146/annurev-biochem-013118-111540
- Lill & Muhlenhoff 2005, Iron-sulfur-protein biogenesis in eukaryotes, Trends Biochem Sci 30:133  ·  doi:10.1016/j.tibs.2005.01.006
- Zhang 2019, X-ray absorption spectroscopy of metalloproteins, Methods Mol Biol 1876:179  ·  doi:10.1007/978-1-4939-8864-8_12
- Ward et al. 2014, X-ray absorption spectroscopy of metalloproteins, Methods Mol Biol 1122:171  ·  doi:10.1007/978-1-62703-794-5_12

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `nucleoid-organization` — The chromosome and how it is packed

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. The ~400 topological domains figure and the macrodomain description are the two claims most worth checking against Lioy 2018 and Valens 2004 before use.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] One circular chromosome, about 4.64 Mbp, roughly 1.5 mm of DNA in a cell about 2 µm long
- [ ] No nucleus, no nuclear envelope, no histones and no nucleosomes
- [ ] Compaction comes from supercoiling, nucleoid-associated proteins, macrodomains and crowding
- [ ] HU, IHF, H-NS, Fis and Dps are the main architectural proteins, each bending or bridging differently
- [ ] The nucleoid is ribosome-depleted, which is visible in this model
- [ ] Transcription and translation happen in the same space — a ribosome can start on an mRNA still being made

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Blattner et al. 1997, The complete genome sequence of Escherichia coli K-12, Science 277:1453  ·  doi:10.1126/science.277.5331.1453
- Dillon & Dorman 2010, Bacterial nucleoid-associated proteins, nucleoid structure and gene expression, Nat Rev Microbiol 8:185  ·  doi:10.1038/nrmicro2261
- Lioy et al. 2018, Multiscale structuring of the E. coli chromosome by nucleoid-associated and condensin proteins, Cell 172:771  ·  doi:10.1016/j.cell.2017.12.027
- Valens et al. 2004, Macrodomain organization of the Escherichia coli chromosome, EMBO J 23:4330  ·  doi:10.1038/sj.emboj.7600434

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `protein-quality-control` — Folding, chaperones and disposal

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. Check the 'roughly a tenth of proteins pass through GroEL' figure and the tmRNA tagging description before use.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Crowding is the problem: in a cell a half-folded chain is likely to stick to a neighbour first
- [ ] DnaK gives chains repeated chances; GroEL encloses one in a cage where nothing can stick to it
- [ ] About a tenth of E. coli proteins pass through GroEL, and some cannot fold without it
- [ ] ClpB pulls proteins back out of aggregates so folding can be retried after heat shock
- [ ] ATP-driven proteases pull substrates through a narrow pore — the pore is what keeps them safe
- [ ] Inclusion bodies at the bench are expression outrunning the chaperones

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Hartl, Bracher & Hayer-Hartl 2011, Molecular chaperones in protein folding and proteostasis, Nature 475:324  ·  doi:10.1038/nature10317
- Sauer & Baker 2011, AAA+ proteases: ATP-fueled machines of protein destruction, Annu Rev Biochem 80:587  ·  doi:10.1146/annurev-biochem-060408-172623
- Anfinsen 1973, Principles that govern the folding of protein chains, Science 181:223  ·  doi:10.1126/science.181.4096.223
- Lehninger Principles of Biochemistry, chapters 4 (Three-Dimensional Structure of Proteins) and 27 (Protein Metabolism)

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `transcription-translation` — Reading genes: transcription and translation

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. Elongation rates and subunit protein counts are the claims most worth checking. Consider splitting into two cards once there are enough of them.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] Core RNA polymerase plus a sigma factor finds the promoter; swapping sigmas switches whole programmes
- [ ] Transcription runs at about 40 to 80 nucleotides per second; translation at about 15 to 20 amino acids per second
- [ ] The peptide bond is formed by ribosomal RNA, so the ribosome is a ribozyme
- [ ] EF-Tu delivers tRNAs and EF-G translocates; both are among the most abundant proteins in the cell
- [ ] Transcription and translation are coupled — no nucleus separates them
- [ ] Bacterial mRNA lives only minutes, so the cell can change its mind quickly

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Browning & Busby 2016, Local and global regulation of transcription initiation in bacteria, Nat Rev Microbiol 14:638  ·  doi:10.1038/nrmicro.2016.103
- Rodnina 2018, Translation in prokaryotes, Cold Spring Harb Perspect Biol 10:a032664  ·  doi:10.1101/cshperspect.a032664
- Nissen et al. 2000, The structural basis of ribosome activity in peptide bond synthesis, Science 289:920  ·  doi:10.1126/science.289.5481.920
- Li et al. 2014, Quantifying absolute protein synthesis rates, Cell 157:624  ·  doi:10.1016/j.cell.2014.02.033

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `what-is-a-bacterium` — What a bacterium is, and what it is made of

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** Written by Claude from general knowledge. The composition percentages, protein count and crowding figure should be checked against Cell Biology by the Numbers and Lehninger ch. 1 — they are the numbers most likely to be quoted back.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] A rod about 2 µm long: a hundred end to end span a human hair
- [ ] About 4 million protein molecules of ~4,000 kinds in one cubic micrometre
- [ ] The cytoplasm is 20-30% macromolecule by volume — a gel, not a solution
- [ ] Over half the dry weight is protein; DNA is only about 3%
- [ ] No nucleus and essentially no organelles: everything shares one space
- [ ] 'Prokaryote' covers Bacteria and Archaea, and eukaryotes arose from within the archaea
- [ ] A virus is not a cell — it has no metabolism and cannot reproduce alone

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Neidhardt, Ingraham & Schaechter, Physiology of the Bacterial Cell: A Molecular Approach, Sinauer
- Milo & Phillips, Cell Biology by the Numbers, Garland Science
- Ellis 2001, Macromolecular crowding: obvious but underappreciated, Trends Biochem Sci 26:597  ·  doi:10.1016/S0968-0004(01)01938-7
- Woese, Kandler & Wheelis 1990, Towards a natural system of organisms, PNAS 87:4576  ·  doi:10.1073/pnas.87.12.4576
- Lehninger Principles of Biochemistry, chapter 1 (The Foundations of Biochemistry)

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---

## [ ] `where-these-shapes-come-from` — Where these shapes come from

**Provenance:** `claude-memory` — written by an AI from its own knowledge — citations are *where to verify*, not where it came from

**Specifically check:** DRAFTED FOR MERY TO REWRITE. The counts (1,506/1,988, 1,181 X-ray, 236 cryo-EM, 71 NMR, median 2.10 A) are computed from this repository's own ingredients.json and structures.csv and are correct as of 2026-12-05 — but they change on every weekly rebuild, so either keep them approximate or generate them. Everything else is Claude's general knowledge and this is the card where Mery's own expertise should replace it outright.

**Claims most likely to be wrong** (numbers are what students quote back):

- [ ] 1,506 of the 3,494 species come from experimental structures; 1,988 are AlphaFold predictions
- [ ] So 57% of the species in this cell have never actually been observed
- [ ] Of the experimental ones: ~1,181 X-ray, ~236 cryo-EM, ~71 NMR
- [ ] Median resolution 2.10 Å; 576 better than 2.0 Å, 15 worse than 4.0 Å
- [ ] A prediction is a very good guess, not a measurement, and it will not tell you about ligands, states or disorder
- [ ] Everything here is coarse-grained to spheres — real sizes and positions, not real atoms

- [ ] the *Beyond E. coli* section — species claims about Gram-positives and archaea

- [ ] the eukaryote contrast

**Sources listed on the card:**

- Berman et al. 2000, The Protein Data Bank, Nucleic Acids Res 28:235  ·  doi:10.1093/nar/28.1.235
- Jumper et al. 2021, Highly accurate protein structure prediction with AlphaFold, Nature 596:583  ·  doi:10.1038/s41586-021-03819-2
- Varadi et al. 2022, AlphaFold Protein Structure Database, Nucleic Acids Res 50:D439  ·  doi:10.1093/nar/gkab1061
- Kühlbrandt 2014, The resolution revolution, Science 343:1443  ·  doi:10.1126/science.1251652
- Noble et al. 2018, Assessing the quality of macromolecular structures, or: how good is my structure?  ·  doi:10.1107/S2059798317017557

**Translations** — the Spanish and Portuguese say the same thing; a correction here
needs the same correction in `i18n.es` and `i18n.pt`.

---
