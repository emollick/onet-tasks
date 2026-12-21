# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CTP-014\_memo\_low\_oxygen\_R2.docx

[Open the file](output/CTP-014_memo_low_oxygen_R2.docx) · Word document, 158 KB

**To:** Kathryn Stevens **From:** \[name to add\] **Date:** 20 January 2026 **Study:** CTP-014

#### The answer

**Low oxygen is neither in nor out yet. Please keep the TG-2 booking.** The quick look said 2% O₂ adds nothing to IFN-γ. The raw files do not support that. They also do not show that it is worth a tri-gas step. Round 2 should settle it before 16 March.

- **IDO1 mRNA is up 2.4-fold** with 2% O₂ on top of IFN-γ (95% limits 1.75 to 3.34, five donors). I am confident in this.

- **IDO activity is probably up, but I can’t say by how much.** At 24 h it is 1.6-fold per well, and 1.3- to 1.5-fold per cell depending on how the cells are counted. That is four donors, and the limits include no effect. It sits right around Albert’s 1.5-fold line, so treat the outcome as open.

- **Round 2 becomes eight donors, 21% against 2% O₂, read at 24 h.** It costs \$10,484, and the data are in by 25 February.

**What I need from you**

| **By**                            | **Decision**                                                                                                                                                    |
|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Wed 21 Jan**                    | Have Nicholas order four vials from Jin for Friday’s thaw: BM-2320, BM-2402, BM-2412, BM-2311. She needs two working days. These replace the lots in his draft. |
| **Fri 23 Jan, close of business** | Confirm TG-2 for slots A and B, and hold slot C. The fee is only charged for slots we use.                                                                      |
| **Mon 2 Feb**                     | Sign off the 16 March rule below and a protocol amendment: 24 h harvest, new reference genes, analysis by donor.                                                |

#### Why the quick look came out flat

Logan’s arithmetic is right and follows the protocol. I get the same numbers. Four things were hidden underneath.

1.  **Run 2 had no low oxygen.** The TG-2 probe shows the gas failing six hours in. The chamber climbed to 20% O₂ and stayed there until harvest. VEGFA, which low oxygen switches on, rose 4- to 6-fold in every other lot and did not move in these two. BM-2213 and BM-2218 have to come out.

2.  **The reference genes respond to oxygen.** GAPDH and PGK1 both rise about 2.5-fold at 2% O₂. Dividing IDO1 by them cancels the effect. geNorm picked them because they move together. TBP and YWHAZ hold still under both treatments.

3.  **Kynurenine at 72 h hit a ceiling.** Seven of eight lots ended at about 49 µM whatever the arm. That is the amount of tryptophan in α-MEM, and nobody feeds the wells. The 2% wells hold 24% more cells, so the same kynurenine over more cells looks like a drop. That is the “0.90-fold, p = 0.02”.

4.  **Twenty-four wells are not 24 results.** They come from seven donors, because BM-2204 and BM-2306 are the same person. With Run 2 out, five donors count.

| **Dual ÷ IFN-γ only**              | **Quick look** | **Corrected (95% limits)**   | **Donors** | **Protocol section 9**          |
|------------------------------------|----------------|------------------------------|------------|---------------------------------|
| **IDO1 mRNA, 72 h**                | 0.95           | **2.42** (1.75–3.34)         | 5          | Met (needs 1.5)                 |
| **Kynurenine per 10⁶ cells, 72 h** | 0.90           | 0.89 (0.70–1.12)             | 5          | Can’t be judged: at the ceiling |
| **Kynurenine per well, 24 h**      | not used       | **1.59** (0.98–2.59)         | 4          | Not a planned endpoint          |
| **Kynurenine per 10⁶ cells, 24 h** | not used       | **1.27 to 1.47** (0.81–2.36) | 4          | Not a planned endpoint          |

(picture)

Each point is one lot, mean of three wells. Left: the same Ct data with the two sets of reference genes. Right: the four lots sampled at both times, joined by lot.

#### How sure I am

**The mRNA result is solid.** All five donors are about 2-fold or higher. It holds with no reference gene at all (2.40), with B2M (2.39), and after correcting for assay efficiency (2.28).

**The activity result is a lead, not a finding.** The 24 h samples were taken for Carlos’s freeze–thaw check, only in Runs 3 and 4, and cells were not counted at 24 h. Three donors went up and one, BM-2301, did not. The tryptophan explanation uses the published α-MEM recipe (10 mg/L). It fits very well, but nobody has measured tryptophan in the spent medium.

#### Round 2

Each donor gets two plates on the same day, one at 21% and one at 2% O₂. Each plate has three wells at 50 ng/mL, which answer the oxygen question, and three at 10 ng/mL, which give Nicholas a first look at dose for \$624. Everything is harvested at 24 h, before the tryptophan runs out, and each well is counted. Albert’s 1.5-fold at 80% power needs seven donors. Eight fill both slots and leave one to lose.

| **Slot** | **Lots (one donor each, seeded at P4)** | **Thaw**   | **Prime**  | **Harvest** | **Data in** |
|----------|-----------------------------------------|------------|------------|-------------|-------------|
| **A**    | BM-2320, BM-2402, BM-2412, BM-2311      | Fri 23 Jan | Tue 3 Feb  | Wed 4 Feb   | Wed 11 Feb  |
| **B**    | BM-2503, BM-2405, BM-2213, BM-2301      | Fri 6 Feb  | Tue 17 Feb | Wed 18 Feb  | Wed 25 Feb  |
| **C**    | Held empty, in case a slot fails        | Fri 20 Feb | Tue 3 Mar  | Wed 4 Mar   | Wed 11 Mar  |

Five of the lots are new to the study. BM-2213 is back because Run 2 cost it a real test. BM-2301 and BM-2311 had the lowest and highest 24 h responses in Round 1, so together they should not tilt the result. Slot B is seeded on Monday 16 February, Presidents’ Day, so please check the building is open.

**Money.** \$10,484 of \$12,000. The other \$1,516 is for a repeat. If TG-2 fails again and we catch it before running assays, that covers three lots in slot C, which keeps us at seven donors. So Nicholas needs a full N₂ cylinder plus a spare for each slot, and the probe has to be read at the end of day 0.

**Why not the 13 January draft?** At 72 h every dose would hit the same ceiling and look equal. Each dose also had its own week, two of the three lots are one donor, and BM-2204 is a vial short.

#### The rule for 16 March

- **In** if kynurenine per 10⁶ cells at 24 h is at least 1.5-fold with the lower 95% limit above 1, and IDO1 mRNA passes the same test.

- **Out** otherwise, and we take the simpler process.

- **Dose**, either way: 10 ng/mL holds up if the limits rule out its being 1.5-fold worse than 50.

This raises the protocol’s 1.25-fold on kynurenine to Albert’s 1.5. It is a hard line: if the true gain is exactly 1.5-fold, it will come out half the time. At a true 1.75-fold it goes in about nine times in ten. If you would rather keep 1.25, please say so before slot A is primed.

#### Who asked for what

| **Who**      | **Ask**                   | **Result** | **Why**                                                                                                                                                                                                      |
|--------------|---------------------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Albert**   | Size for 1.5-fold         | In         | It sets the number of donors and the rule.                                                                                                                                                                   |
| **Albert**   | P4 v P6, every donor      | **Out**    | It doubles the plates, and TG-2 can’t hold them this quarter. P6 also takes 10 more days of culture, so slot A is already missed. It should be the first test after 16 March, before any P6 engineering run. |
| **Nicholas** | 10, 25, 50 ng/mL          | Part       | 10 against 50. A third dose needs a third plate per lot, and there are no hands or gas space for it. If 10 holds up, 25 no longer matters.                                                                   |
| **Carlos**   | 24, 48, 72 h              | Part       | 24 h is now the main readout. The faster lots run out of tryptophan at about 48 h, so later times would measure the medium.                                                                                  |
| **Logan**    | Full panel, every well    | Part       | Six assays on the 48 wells at 50 ng/mL. The full panel would cost \$6,144. Lysates from all 96 wells are kept.                                                                                               |
| **Jin**      | Rest the same few lots    | In         | Five of the eight lots are new to the study. One vial each, no retains.                                                                                                                                      |
| **You**      | Three wells per condition | In         | As in Round 1.                                                                                                                                                                                               |

#### What Round 2 will not tell you

It will not show whether the effect holds at P6, or how much activity differs at 72 h. The donor count also rests on how much four donors varied. If donors vary more than that (SD 0.60 rather than 0.44), the power falls from 89% to 66%. The workbook has every well, formula and cost behind this memo.

## CTP-014\_R1\_compiled\_R2\_plan.xlsx

[Open the file](output/CTP-014_R1_compiled_R2_plan.xlsx) · Excel workbook, 393 KB

**Sheet: Read me**

| CTP-014: Round 1 compiled, Round 2 planned |   |   |   |   |   |
|---|---|---|---|---|---|
| For K. Stevens. 20 January 2026. Goes with the memo of the same date. |   |   |   |   |   |
| What it says |   |   |   |   |   |
| Dual ÷ IFN-γ only |   | Ratio | Lower 95% | Upper 95% | Read |
| IDO1 mRNA, 72 h | 5 donors, Run 2 out, TBP + YWHAZ | 2.4164 | 1.75 | 3.3366 | Up. Solid. |
| Kynurenine per 10⁶, 72 h | 5 donors | 0.8867 | 0.7023 | 1.1194 | Not informative: substrate used up |
| Kynurenine per well, 24 h | 4 donors, not a planned endpoint | 1.5916 | 0.9762 | 2.5948 | Leans up. Not proven |
| Kynurenine per 10⁶, 24 h (estimated cells) | 4 donors, not a planned endpoint | 1.4746 | 0.9199 | 2.3637 | Leans up. Not proven |
| Kynurenine per 10⁶, 24 h (72 h count) | 4 donors, not a planned endpoint | 1.2653 | 0.8149 | 1.9649 | Lowest fair reading |
| Round 2 cost (US\$) | 10484 |   |   |   |   |
| Left of \$12,000 (US\$) | 1516 |   |   |   |   |
| Donors planned / needed | 8 / 7 |   |   |   |   |
| Following a number back |   |   |   |   |   |
| R1 comparison → R1 by lot → R1 wells → Raw qPCR, Raw kyn, Raw log. The raw tabs give the source file, tab and row or cell for each reading. Example: IDO1 for BM-2311 is R1 comparison E12, from R1 by lot rows 31 and 32, from wells S076–S078 and S082–S084. |   |   |   |   |   |
| Tabs |   |   |   |   |   |
| Tab | What is in it |   |   |   |   |
| R1 comparison | The answer, against protocol section 9, and how each correction moves it |   |   |   |   |
| R1 by lot | Arm means for each lot |   |   |   |   |
| R1 wells | All 96 wells |   |   |   |   |
| R1 oxygen | TG-2 probe log by run. Run 2 failed |   |   |   |   |
| R1 genes | Reference genes and geNorm |   |   |   |   |
| R1 ceiling | Kynurenine plate QC, the 72 h plateau, the 24 h pulls |   |   |   |   |
| R1 quick look | 12 January numbers reproduced |   |   |   |   |
| R2 plan | Design, calendar, decision rule, guards, changes from the draft |   |   |   |   |
| R2 lots | All 16 lots, eligible or not, and why |   |   |   |   |
| R2 wells | 96-well map with times and assays |   |   |   |   |
| R2 assays | Assay plates and bench clock |   |   |   |   |
| R2 cost | Cost, capacity, cost of a repeat |   |   |   |   |
| R2 power | Number of donors |   |   |   |   |
| R2 asks | Who asked for what |   |   |   |   |
| Issues | Problems in the files and how they were handled |   |   |   |   |
| Raw … | Five tabs, copied unedited |   |   |   |   |
| Conventions |   |   |   |   |   |
| Blue = typed in from a source file or an assumption. Black = formula. Yellow = headline figures. Pink = Run 2, or a limit breached. Ratios are averaged as log2 and turned back, so they are geometric means. |   |   |   |   |   |

**Sheet: R1 comparison**

| Round 1: low oxygen on top of IFN-γ, dual against IFN-γ only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every number here is a formula back to R1 by lot → R1 wells → Raw tabs. Ratios are dual ÷ IFN-γ only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Lot by lot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Donor | Run | Low-O2 valid? | IDO1 mRNA | CD274 mRNA | VEGFA mRNA | IDO1, quick-look refs | Kyn 72 h per 10⁶ | Kyn 24 h per well | Kyn 24 h per 10⁶ (est. cells) | Kyn 24 h per 10⁶ (72 h count) | log2 IDO1 | log2 CD274 | log2 VEGFA | log2 IDO1 quick look |
| BM-2204 | D-1187 | 1 | Yes | 2.9022 | 1.4053 | 3.8633 | 1.2586 | 0.8668 | – | – | – | 1.5372 | 0.4908 | 1.9498 | 0.3318 |
| BM-2209 | D-1203 | 1 | Yes | 2.1107 | 1.5052 | 3.9694 | 0.9177 | 1.2379 | – | – | – | 1.0777 | 0.5899 | 1.9889 | -0.1239 |
| BM-2213 | D-1219 | 2 | No | 0.9516 | 0.8393 | 1.0308 | 0.9583 | 0.9522 | – | – | – | -0.0715 | -0.2527 | 0.0438 | -0.0614 |
| BM-2218 | D-1242 | 2 | No | 0.8583 | 1.0495 | 0.8889 | 0.9286 | 1.0245 | – | – | – | -0.2204 | 0.0698 | -0.1699 | -0.1069 |
| BM-2301 | D-1260 | 3 | Yes | 1.9969 | 1.2711 | 5.2431 | 0.7551 | 0.8277 | 1.0549 | 0.9963 | 0.8879 | 0.9978 | 0.3461 | 2.3904 | -0.4053 |
| BM-2306 | D-1187 | 3 | Yes | 2.5362 | 1.6157 | 5.4453 | 0.9709 | 0.7902 | 1.7128 | 1.5866 | 1.3624 | 1.3427 | 0.6922 | 2.445 | -0.0427 |
| BM-2311 | D-1274 | 4 | Yes | 3.6232 | 1.5127 | 5.7156 | 1.2998 | 0.8216 | 2.2124 | 2.038 | 1.7291 | 1.8573 | 0.5971 | 2.5149 | 0.3783 |
| BM-2315 | D-1281 | 4 | Yes | 1.9886 | 1.5536 | 5.5038 | 0.6983 | 0.7867 | 1.6053 | 1.4675 | 1.2256 | 0.9917 | 0.6356 | 2.4604 | -0.5181 |
| B. One value per donor, valid runs only (BM-2204 and BM-2306 are both donor D-1187) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Donor | Valid lots |   |   | IDO1 mRNA | CD274 mRNA | VEGFA mRNA | IDO1, quick-look refs | Kyn 72 h per 10⁶ | Kyn 24 h per well | Kyn 24 h per 10⁶ (est. cells) | Kyn 24 h per 10⁶ (72 h count) | log2 … | log2 … | log2 … | log2 … |
| D-1187 | 2 |   |   | 2.7131 | 1.5068 | 4.5866 | 1.1054 | 0.8276 | 1.7128 | 1.5866 | 1.3624 | 1.4399 | 0.5915 | 2.1974 | 0.1446 |
| D-1203 | 1 |   |   | 2.1107 | 1.5052 | 3.9694 | 0.9177 | 1.2379 | – | – | – | 1.0777 | 0.5899 | 1.9889 | -0.1239 |
| D-1219 | 0 |   |   | – | – | – | – | – | – | – | – |   |   |   |   |
| D-1242 | 0 |   |   | – | – | – | – | – | – | – | – |   |   |   |   |
| D-1260 | 1 |   |   | 1.9969 | 1.2711 | 5.2431 | 0.7551 | 0.8277 | 1.0549 | 0.9963 | 0.8879 | 0.9978 | 0.3461 | 2.3904 | -0.4053 |
| D-1274 | 1 |   |   | 3.6232 | 1.5127 | 5.7156 | 1.2998 | 0.8216 | 2.2124 | 2.038 | 1.7291 | 1.8573 | 0.5971 | 2.5149 | 0.3783 |
| D-1281 | 1 |   |   | 1.9886 | 1.5536 | 5.5038 | 0.6983 | 0.7867 | 1.6053 | 1.4675 | 1.2256 | 0.9917 | 0.6356 | 2.4604 | -0.5181 |
| C. The comparison that matters |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dual ÷ IFN-γ only |   |   |   | IDO1 mRNA | CD274 mRNA | VEGFA mRNA | IDO1, quick-look refs | Kyn 72 h per 10⁶ | Kyn 24 h per well | Kyn 24 h per 10⁶ (est. cells) | Kyn 24 h per 10⁶ (72 h count) |   |   |   |   |
| Donors |   |   |   | 5 | 5 | 5 | 5 | 5 | 4 | 4 | 4 |   |   |   |   |
| Ratio (geometric mean) |   |   |   | 2.4164 | 1.4662 | 4.9603 | 0.9299 | 0.8867 | 1.5916 | 1.4746 | 1.2653 |   |   |   |   |
| Lower 95% limit |   |   |   | 1.75 | 1.3261 | 4.1183 | 0.6744 | 0.7023 | 0.9762 | 0.9199 | 0.8149 |   |   |   |   |
| Upper 95% limit |   |   |   | 3.3366 | 1.621 | 5.9743 | 1.2821 | 1.1194 | 2.5948 | 2.3637 | 1.9649 |   |   |   |   |
| p (paired, two-sided) |   |   |   | 0.0016 | 0.0005 | 0 | 0.5639 | 0.2253 | 0.0565 | 0.0791 | 0.1873 |   |   |   |   |
| SD of log2 ratio between donors |   |   |   | 0.3749 | 0.1166 | 0.2161 | 0.3732 | 0.2708 | 0.4432 | 0.4278 | 0.399 |   |   |   |   |
| D. Against protocol section 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule |   |   |   | Ratio | Needed | Lower limit | Needed | Met? | Comment |   |   |   |   |   |   |
| 1. IDO1 mRNA at least 1.5-fold |   |   |   | 2.4164 | 1.5 | 1.75 | 1 | Yes | Met once the run that lost gas is out and the reference genes are ones that do not respond to oxygen. One value per donor. |   |   |   |   |   |   |
| 2. Kynurenine per 10⁶ at least 1.25-fold (72 h, as written) |   |   |   | 0.8867 | 1.25 | 0.7023 | 1 | No | Fails as written, but cannot be judged at 72 h: nearly every primed well had used up its tryptophan (R1 ceiling). |   |   |   |   |   |   |
| Same test on the 24 h pulls (not a planned endpoint) |   |   |   | 1.4746 | 1.25 | 0.9199 | 1 | No | Points the right way. Four donors, after the fact, cells estimated: not enough to rely on. |   |   |   |   |   |   |
| E. How IDO1 gets from 0.95 to its corrected value, one change at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Analysis |   |   |   | Ratio | Lower 95% | Upper 95% | n | Unit |   |   |   |   |   |   |   |
| Quick look: GAPDH + PGK1, all four runs |   |   |   | 0.9536 | 0.796 | 1.1425 | 8 | lots |   |   |   |   |   |   |   |
| Change only the reference genes (TBP + YWHAZ) |   |   |   | 1.9173 | 1.2542 | 2.9309 | 8 | lots |   |   |   |   |   |   |   |
| Change only the runs (drop Run 2) |   |   |   | 0.9571 | 0.732 | 1.2513 | 6 | lots |   |   |   |   |   |   |   |
| Both changes |   |   |   | 2.4635 | 1.913 | 3.1724 | 6 | lots |   |   |   |   |   |   |   |
| Both changes, one value per donor (used) |   |   |   | 2.4164 | 1.75 | 3.3366 | 5 | donors |   |   |   |   |   |   |   |
| Cross-checks on the corrected value (per donor) |   |   |   | Ratio | Lower 95% | Upper 95% | n | Unit |   |   |   | log2: no reference | log2: B2M | log2: efficiency |   |
| No reference at all (equal RNA into every RT) |   |   |   | 2.4039 | 1.7255 | 3.349 | 5 | donors |   | Lot, valid runs | Donor |   |   |   |   |
| B2M as the reference (fair here: both arms are primed) |   |   |   | 2.3875 | 1.7867 | 3.1902 | 5 | donors |   | BM-2204 | D-1187 | 1.6427 | 1.657 | 1.4303 |   |
| TBP + YWHAZ, corrected for measured assay efficiency |   |   |   | 2.2791 | 1.6837 | 3.085 | 5 | donors |   | BM-2209 | D-1203 | 0.9978 | 1.07 | 1.0095 |   |
|   |   |   |   |   |   |   |   |   |   | BM-2301 | D-1260 | 1.3228 | 0.99 | 0.9178 |   |
| All of them land above 2-fold. The answer on IDO1 mRNA does not hang on the choice of TBP and YWHAZ. |   |   |   |   |   |   |   |   |   | BM-2306 | D-1187 | 1.2808 | 1.278 | 1.2562 |   |
|   |   |   |   |   |   |   |   |   |   | BM-2311 | D-1274 | 1.7622 | 1.746 | 1.7374 |   |
|   |   |   |   |   |   |   |   |   |   | BM-2315 | D-1281 | 0.7822 | 1.004 | 0.9346 |   |
|   |   |   |   |   |   |   |   |   |   | By donor |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | D-1187 |   | 1.4618 | 1.4675 | 1.3432 |   |
|   |   |   |   |   |   |   |   |   |   | D-1203 |   | 0.9978 | 1.07 | 1.0095 |   |
|   |   |   |   |   |   |   |   |   |   | D-1260 |   | 1.3228 | 0.99 | 0.9178 |   |
|   |   |   |   |   |   |   |   |   |   | D-1274 |   | 1.7622 | 1.746 | 1.7374 |   |
|   |   |   |   |   |   |   |   |   |   | D-1281 |   | 0.7822 | 1.004 | 0.9346 |   |

… (more columns in the original file)

**Sheet: R1 by lot**

| Round 1: arm means for each lot (three wells each) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain means of the three wells. Feeds R1 comparison. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Donor | Run | Low-O2 valid run? | Arm | Wells | Viable cells, 72 h | Ct GAPDH | Ct PGK1 | Ct B2M | Ct ACTB | Ct TBP | Ct YWHAZ | Ct IDO1 | Ct VEGFA | Ct CD274 |
| BM-2204 | D-1187 | 1 | Yes | Control | 3 | 461000 | 17.7842 | 21.42 | 18.8315 | 16.567 | 27.2247 | 23.0843 | 36.642 | 25.4187 | 30.2595 |
| BM-2204 | D-1187 | 1 | Yes | Hypoxia only | 3 | 563000 | 16.5693 | 20.076 | 18.745 | 17.217 | 27.2037 | 23.0003 | 36.4407 | 23.3162 | 29.8737 |
| BM-2204 | D-1187 | 1 | Yes | IFN-γ only | 3 | 420333 | 17.8002 | 21.3902 | 16.7182 | 17.366 | 27.3787 | 23.1052 | 22.4008 | 25.432 | 25.211 |
| BM-2204 | D-1187 | 1 | Yes | Dual | 3 | 496667 | 16.5498 | 20.0188 | 16.7325 | 17.9193 | 27.3098 | 22.963 | 20.7582 | 23.3767 | 24.6147 |
| BM-2209 | D-1203 | 1 | Yes | Control | 3 | 433000 | 17.0025 | 20.6635 | 18.8425 | 16.6053 | 27.0733 | 22.6242 | 36.0768 | 25.2742 | 30.7427 |
| BM-2209 | D-1203 | 1 | Yes | Hypoxia only | 3 | 485333 | 16.1865 | 19.666 | 19.1028 | 17.2672 | 27.4507 | 22.9875 | 36.83 | 23.6628 | 30.5915 |
| BM-2209 | D-1203 | 1 | Yes | IFN-γ only | 3 | 369667 | 17.122 | 20.6723 | 16.8753 | 17.447 | 27.1897 | 22.7512 | 24.2023 | 25.5493 | 25.2392 |
| BM-2209 | D-1203 | 1 | Yes | Dual | 3 | 443667 | 16.0508 | 19.5 | 16.9475 | 17.2868 | 27.2337 | 22.867 | 23.2045 | 23.6403 | 24.7292 |
| BM-2213 | D-1219 | 2 | No | Control | 3 | 472667 | 17.1647 | 20.7798 | 19.1167 | 17.7992 | 27.6385 | 23.0072 | 36.338 | 25.655 | 30.5122 |
| BM-2213 | D-1219 | 2 | No | Hypoxia only | 3 | 487333 | 17.2465 | 20.827 | 18.9525 | 17.0228 | 27.5078 | 22.9255 | 36.2962 | 25.7002 | 30.6153 |
| BM-2213 | D-1219 | 2 | No | IFN-γ only | 3 | 393667 | 17.1037 | 20.901 | 16.8297 | 17.4838 | 27.4373 | 22.9522 | 22.7868 | 25.7165 | 25.1115 |
| BM-2213 | D-1219 | 2 | No | Dual | 3 | 423000 | 16.9282 | 20.6267 | 16.7412 | 17.2823 | 27.2008 | 22.7187 | 22.6233 | 25.4377 | 25.1292 |
| BM-2218 | D-1242 | 2 | No | Control | 3 | 427000 | 17.9338 | 21.5715 | 19.2605 | 17.1747 | 27.2552 | 23.3948 | 36.6147 | 25.748 | 30.6578 |
| BM-2218 | D-1242 | 2 | No | Hypoxia only | 3 | 429333 | 17.8333 | 21.4952 | 19.0195 | 17.5727 | 27.162 | 23.2458 | 36.883 | 25.7153 | 30.5628 |
| BM-2218 | D-1242 | 2 | No | IFN-γ only | 3 | 383333 | 17.8873 | 21.5693 | 17.0373 | 17.758 | 27.2492 | 23.3462 | 22.0545 | 25.839 | 25.3018 |
| BM-2218 | D-1242 | 2 | No | Dual | 3 | 371000 | 17.9822 | 21.6277 | 17.2192 | 17.8965 | 27.2812 | 23.2403 | 22.238 | 25.972 | 25.1952 |
| BM-2301 | D-1260 | 3 | Yes | Control | 3 | 488000 | 17.494 | 21.123 | 18.7015 | 16.9408 | 27.3037 | 22.9813 | 36.3795 | 25.262 | 30.4795 |
| BM-2301 | D-1260 | 3 | Yes | Hypoxia only | 3 | 642333 | 16.579 | 19.996 | 18.8083 | 17.4675 | 27.4277 | 23.3212 | 36.839 | 23.5928 | 30.2558 |
| BM-2301 | D-1260 | 3 | Yes | IFN-γ only | 3 | 461667 | 17.9162 | 21.4588 | 16.8643 | 17.9308 | 27.4783 | 23.1505 | 21.9607 | 26.0613 | 25.385 |
| BM-2301 | D-1260 | 3 | Yes | Dual | 3 | 548667 | 16.2392 | 19.6797 | 16.5315 | 17.267 | 27.1312 | 22.8475 | 20.6378 | 23.3458 | 24.7138 |
| BM-2306 | D-1187 | 3 | Yes | Control | 3 | 450333 | 17.2485 | 20.6362 | 18.722 | 16.8365 | 27.3397 | 22.8373 | 36.3322 | 25.6292 | 30.6642 |
| BM-2306 | D-1187 | 3 | Yes | Hypoxia only | 3 | 568000 | 16.079 | 19.4118 | 18.9963 | 17.1293 | 27.4348 | 23.0515 | 35.9705 | 23.3077 | 30.2302 |
| BM-2306 | D-1187 | 3 | Yes | IFN-γ only | 3 | 395000 | 17.3423 | 20.7178 | 16.8678 | 17.4893 | 27.3687 | 22.9257 | 22.4495 | 25.8188 | 25.6653 |
| BM-2306 | D-1187 | 3 | Yes | Dual | 3 | 497000 | 16.0317 | 19.3815 | 16.865 | 17.4612 | 27.3213 | 23.0967 | 21.1687 | 23.4357 | 25.035 |
| BM-2311 | D-1274 | 4 | Yes | Control | 3 | 433333 | 17.5735 | 21.294 | 18.8637 | 16.7995 | 27.2142 | 22.7693 | 36.4655 | 25.3758 | 30.6428 |
| BM-2311 | D-1274 | 4 | Yes | Hypoxia only | 3 | 531333 | 16.2842 | 19.9515 | 19.0157 | 16.8942 | 27.3567 | 22.877 | 36.2605 | 23.0148 | 30.0798 |
| BM-2311 | D-1274 | 4 | Yes | IFN-γ only | 3 | 367000 | 17.5462 | 21.4038 | 16.7773 | 17.2758 | 27.1912 | 22.8058 | 23.1363 | 25.6318 | 25.3637 |
| BM-2311 | D-1274 | 4 | Yes | Dual | 3 | 468333 | 16.2757 | 19.9067 | 16.7612 | 17.3322 | 27.3612 | 22.826 | 21.3742 | 23.212 | 24.8617 |
| BM-2315 | D-1281 | 4 | Yes | Control | 3 | 443333 | 17.8773 | 21.5358 | 18.7997 | 17.2403 | 27.2193 | 22.8415 | 37.0953 | 25.7182 | 30.6397 |
| BM-2315 | D-1281 | 4 | Yes | Hypoxia only | 3 | 566333 | 16.5432 | 20.1092 | 18.9137 | 17.1408 | 27.181 | 22.9002 | 37.1008 | 23.5748 | 29.925 |
| BM-2315 | D-1281 | 4 | Yes | IFN-γ only | 3 | 401000 | 17.8562 | 21.4947 | 16.7853 | 17.5275 | 27.0837 | 22.7198 | 22.495 | 25.8373 | 25.2655 |
| BM-2315 | D-1281 | 4 | Yes | Dual | 3 | 524000 | 16.6075 | 20.1428 | 17.0072 | 17.9447 | 27.2768 | 22.9458 | 21.7128 | 23.5865 | 24.8395 |

… (more columns in the original file)

**Sheet: R1 wells**

| Round 1: all 96 wells |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts from Raw log, Ct from Raw qPCR, kynurenine from Raw kyn through the plate standard curve. ND = not detected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Run | Lot | Donor | Plate | Well | O2 set (%) | IFN-γ (ng/mL) | Arm | Low-O2 valid run? | Viable cells, 72 h | Viability (%) | Ct GAPDH | Ct PGK1 | Ct B2M | Ct ACTB |
| S001 | 1 | BM-2204 | D-1187 | R1-2204-N | A1 | 21 | 0 | Control | Yes | 444000 | 94.8 | 17.5215 | 21.2025 | 18.5155 | 16.5235 |
| S002 | 1 | BM-2204 | D-1187 | R1-2204-N | A2 | 21 | 0 | Control | Yes | 452000 | 95.3 | 17.9875 | 21.545 | 19.1335 | 16.4335 |
| S003 | 1 | BM-2204 | D-1187 | R1-2204-N | A3 | 21 | 0 | Control | Yes | 487000 | 93.2 | 17.8435 | 21.5125 | 18.8455 | 16.744 |
| S004 | 1 | BM-2204 | D-1187 | R1-2204-N | B1 | 21 | 50 | IFN-γ only | Yes | 419000 | 91.1 | 17.7285 | 21.384 | 16.851 | 17.298 |
| S005 | 1 | BM-2204 | D-1187 | R1-2204-N | B2 | 21 | 50 | IFN-γ only | Yes | 417000 | 92.1 | 17.7945 | 21.4405 | 16.8465 | 17.41 |
| S006 | 1 | BM-2204 | D-1187 | R1-2204-N | B3 | 21 | 50 | IFN-γ only | Yes | 425000 | 90.9 | 17.8775 | 21.346 | 16.457 | 17.39 |
| S007 | 1 | BM-2204 | D-1187 | R1-2204-H | A1 | 2 | 0 | Hypoxia only | Yes | 549000 | 95 | 16.69 | 20.055 | 18.6445 | 17.3255 |
| S008 | 1 | BM-2204 | D-1187 | R1-2204-H | A2 | 2 | 0 | Hypoxia only | Yes | 585000 | 93.7 | 16.366 | 20.0875 | 18.7215 | 17.3735 |
| S009 | 1 | BM-2204 | D-1187 | R1-2204-H | A3 | 2 | 0 | Hypoxia only | Yes | 555000 | 93.6 | 16.652 | 20.0855 | 18.869 | 16.952 |
| S010 | 1 | BM-2204 | D-1187 | R1-2204-H | B1 | 2 | 50 | Dual | Yes | 520000 | 92.6 | 16.565 | 19.9225 | 16.457 | 17.6075 |
| S011 | 1 | BM-2204 | D-1187 | R1-2204-H | B2 | 2 | 50 | Dual | Yes | 467000 | 89.4 | 16.5615 | 19.975 | 16.7905 | 18.207 |
| S012 | 1 | BM-2204 | D-1187 | R1-2204-H | B3 | 2 | 50 | Dual | Yes | 503000 | 91.9 | 16.523 | 20.159 | 16.95 | 17.9435 |
| S013 | 1 | BM-2209 | D-1203 | R1-2209-N | A1 | 21 | 0 | Control | Yes | 418000 | 93.6 | 17.2805 | 20.796 | 19.1265 | 17.177 |
| S014 | 1 | BM-2209 | D-1203 | R1-2209-N | A2 | 21 | 0 | Control | Yes | 447000 | 94 | 16.769 | 20.6215 | 18.635 | 16.0385 |
| S015 | 1 | BM-2209 | D-1203 | R1-2209-N | A3 | 21 | 0 | Control | Yes | 434000 | 91.9 | 16.958 | 20.573 | 18.766 | 16.6005 |
| S016 | 1 | BM-2209 | D-1203 | R1-2209-N | B1 | 21 | 50 | IFN-γ only | Yes | 368000 | 90.8 | 17.2485 | 20.8045 | 17.139 | 17.4465 |
| S017 | 1 | BM-2209 | D-1203 | R1-2209-N | B2 | 21 | 50 | IFN-γ only | Yes | 373000 | 90.9 | 17.081 | 20.582 | 16.744 | 17.2805 |
| S018 | 1 | BM-2209 | D-1203 | R1-2209-N | B3 | 21 | 50 | IFN-γ only | Yes | 368000 | 90.5 | 17.0365 | 20.6305 | 16.743 | 17.614 |
| S019 | 1 | BM-2209 | D-1203 | R1-2209-H | A1 | 2 | 0 | Hypoxia only | Yes | 508000 | 95.6 | 15.9665 | 19.428 | 18.931 | 17.0105 |
| S020 | 1 | BM-2209 | D-1203 | R1-2209-H | A2 | 2 | 0 | Hypoxia only | Yes | 493000 | 94 | 16.2605 | 19.7035 | 19.0465 | 17.13 |
| S021 | 1 | BM-2209 | D-1203 | R1-2209-H | A3 | 2 | 0 | Hypoxia only | Yes | 455000 | 95.3 | 16.3325 | 19.8665 | 19.331 | 17.661 |
| S022 | 1 | BM-2209 | D-1203 | R1-2209-H | B1 | 2 | 50 | Dual | Yes | 436000 | 90.2 | 16.026 | 19.307 | 16.827 | 17.816 |
| S023 | 1 | BM-2209 | D-1203 | R1-2209-H | B2 | 2 | 50 | Dual | Yes | 455000 | 93.4 | 16.205 | 19.6555 | 17.116 | 17.1525 |
| S024 | 1 | BM-2209 | D-1203 | R1-2209-H | B3 | 2 | 50 | Dual | Yes | 440000 | 91.4 | 15.9215 | 19.5375 | 16.8995 | 16.892 |
| S025 | 2 | BM-2213 | D-1219 | R2-2213-N | A1 | 21 | 0 | Control | No | 464000 | 94.9 | 17.135 | 20.841 | 19.0715 | 17.2345 |
| S026 | 2 | BM-2213 | D-1219 | R2-2213-N | A2 | 21 | 0 | Control | No | 458000 | 96.7 | 17.185 | 20.7185 | 18.9795 | 17.9845 |
| S027 | 2 | BM-2213 | D-1219 | R2-2213-N | A3 | 21 | 0 | Control | No | 496000 | 93.4 | 17.174 | 20.78 | 19.299 | 18.1785 |
| S028 | 2 | BM-2213 | D-1219 | R2-2213-N | B1 | 21 | 50 | IFN-γ only | No | 399000 | 91.3 | 17.0945 | 20.9785 | 16.887 | 17.177 |
| S029 | 2 | BM-2213 | D-1219 | R2-2213-N | B2 | 21 | 50 | IFN-γ only | No | 406000 | 94.3 | 17.2395 | 21.0595 | 17.041 | 17.8185 |
| S030 | 2 | BM-2213 | D-1219 | R2-2213-N | B3 | 21 | 50 | IFN-γ only | No | 376000 | 91.3 | 16.977 | 20.665 | 16.561 | 17.456 |
| S031 | 2 | BM-2213 | D-1219 | R2-2213-H | A1 | 2 | 0 | Hypoxia only | No | 490000 | 93.6 | 17.193 | 20.6665 | 18.9355 | 16.594 |
| S032 | 2 | BM-2213 | D-1219 | R2-2213-H | A2 | 2 | 0 | Hypoxia only | No | 484000 | 96.4 | 17.2885 | 20.948 | 19.0035 | 17.2705 |
| S033 | 2 | BM-2213 | D-1219 | R2-2213-H | A3 | 2 | 0 | Hypoxia only | No | 488000 | 94.7 | 17.258 | 20.8665 | 18.9185 | 17.204 |
| S034 | 2 | BM-2213 | D-1219 | R2-2213-H | B1 | 2 | 50 | Dual | No | 413000 | 94.1 | 16.902 | 20.4845 | 16.855 | 17.178 |
| S035 | 2 | BM-2213 | D-1219 | R2-2213-H | B2 | 2 | 50 | Dual | No | 409000 | 92.4 | 17.0745 | 20.8215 | 16.876 | 17.2465 |
| S036 | 2 | BM-2213 | D-1219 | R2-2213-H | B3 | 2 | 50 | Dual | No | 447000 | 91.6 | 16.808 | 20.574 | 16.4925 | 17.4225 |
| S037 | 2 | BM-2218 | D-1242 | R2-2218-N | A1 | 21 | 0 | Control | No | 418000 | 94.1 | 17.7185 | 21.2605 | 18.972 | 17.0745 |
| S038 | 2 | BM-2218 | D-1242 | R2-2218-N | A2 | 21 | 0 | Control | No | 428000 | 94.2 | 17.9665 | 21.7395 | 19.341 | 16.903 |
| S039 | 2 | BM-2218 | D-1242 | R2-2218-N | A3 | 21 | 0 | Control | No | 435000 | 94.7 | 18.1165 | 21.7145 | 19.4685 | 17.5465 |
| S040 | 2 | BM-2218 | D-1242 | R2-2218-N | B1 | 21 | 50 | IFN-γ only | No | 389000 | 91.8 | 17.9215 | 21.5955 | 17.1025 | 17.7465 |
| S041 | 2 | BM-2218 | D-1242 | R2-2218-N | B2 | 21 | 50 | IFN-γ only | No | 403000 | 89.6 | 17.81 | 21.416 | 16.9085 | 17.8765 |
| S042 | 2 | BM-2218 | D-1242 | R2-2218-N | B3 | 21 | 50 | IFN-γ only | No | 358000 | 92 | 17.9305 | 21.6965 | 17.101 | 17.651 |
| S043 | 2 | BM-2218 | D-1242 | R2-2218-H | A1 | 2 | 0 | Hypoxia only | No | 451000 | 94.5 | 17.5125 | 21.1855 | 18.7415 | 17.3235 |
| S044 | 2 | BM-2218 | D-1242 | R2-2218-H | A2 | 2 | 0 | Hypoxia only | No | 428000 | 95 | 18.1015 | 21.5935 | 19.168 | 17.631 |
| S045 | 2 | BM-2218 | D-1242 | R2-2218-H | A3 | 2 | 0 | Hypoxia only | No | 409000 | 95 | 17.886 | 21.7065 | 19.149 | 17.7635 |
| S046 | 2 | BM-2218 | D-1242 | R2-2218-H | B1 | 2 | 50 | Dual | No | 346000 | 92 | 18.2275 | 21.848 | 17.3345 | 18.381 |
| S047 | 2 | BM-2218 | D-1242 | R2-2218-H | B2 | 2 | 50 | Dual | No | 396000 | 93.7 | 17.759 | 21.3865 | 17.238 | 17.6225 |
| S048 | 2 | BM-2218 | D-1242 | R2-2218-H | B3 | 2 | 50 | Dual | No | 371000 | 94.2 | 17.96 | 21.6485 | 17.085 | 17.686 |
| S049 | 3 | BM-2301 | D-1260 | R3-2301-N | A1 | 21 | 0 | Control | Yes | 504000 | 95.2 | 17.5145 | 21.017 | 18.626 | 16.36 |
| S050 | 3 | BM-2301 | D-1260 | R3-2301-N | A2 | 21 | 0 | Control | Yes | 497000 | 95.3 | 17.5 | 21.063 | 18.8555 | 16.9305 |
| S051 | 3 | BM-2301 | D-1260 | R3-2301-N | A3 | 21 | 0 | Control | Yes | 463000 | 98 | 17.4675 | 21.289 | 18.623 | 17.532 |
| S052 | 3 | BM-2301 | D-1260 | R3-2301-N | B1 | 21 | 50 | IFN-γ only | Yes | 502000 | 91.3 | 17.8905 | 21.521 | 16.8555 | 17.5215 |
| S053 | 3 | BM-2301 | D-1260 | R3-2301-N | B2 | 21 | 50 | IFN-γ only | Yes | 442000 | 92.1 | 17.8535 | 21.391 | 16.9885 | 17.7375 |
| S054 | 3 | BM-2301 | D-1260 | R3-2301-N | B3 | 21 | 50 | IFN-γ only | Yes | 441000 | 91.9 | 18.0045 | 21.4645 | 16.749 | 18.5335 |
| S055 | 3 | BM-2301 | D-1260 | R3-2301-H | A1 | 2 | 0 | Hypoxia only | Yes | 665000 | 95 | 16.5665 | 20.0665 | 19.01 | 17.8165 |
| S056 | 3 | BM-2301 | D-1260 | R3-2301-H | A2 | 2 | 0 | Hypoxia only | Yes | 655000 | 95.1 | 16.666 | 20.043 | 18.74 | 17.4645 |
| S057 | 3 | BM-2301 | D-1260 | R3-2301-H | A3 | 2 | 0 | Hypoxia only | Yes | 607000 | 94.9 | 16.5045 | 19.8785 | 18.675 | 17.1215 |

… (41 more rows and more columns in the original file)

**Sheet: R1 oxygen**

| Round 1: what TG-2 actually delivered |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the independent probe (10 min interval), t0 to harvest for each run. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Lots | t0 | Harvest | Mean O2 (%) | Hours under 3% | Share of the 72 h | First reading under 3% | Mean O2, 12 h before t0 (%) | VEGFA mRNA, dual ÷ IFN-γ | GAPDH mRNA, dual ÷ IFN-γ | Low-O2 arm valid? | What happened |
| 1 | BM-2204, BM-2209 | 2025-10-07 10:05 | 2025-10-10 10:05 | 2.1147 | 70.5 | 0.9792 | 2025-10-07 11:10 | 20.7076 | 3.916 | 2.2357 | Yes | Reached 2% in about an hour and held. |
| 2 | BM-2213, BM-2218 | 2025-10-21 09:50 | 2025-10-24 09:50 | 18.2178 | 5 | 0.0694 | 2025-10-21 10:40 | 20.7199 | 0.9572 | 1.0284 | No | Lost gas at about 15:40 on day 0, six hours in, and drifted to 20% for the rest of the run. The log says a new N2 cylinder was fitted on the Friday “once plates were out”. The 2% plates spent 67 of 72 h above 3% O2, most of it at about 20%. |
| 3 | BM-2301, BM-2306 | 2025-11-04 10:20 | 2025-11-07 10:20 | 2.1625 | 70.1667 | 0.9745 | 2025-11-04 11:10 | 20.7047 | 5.3432 | 2.8164 | Yes | Held. Short door openings at 24 h and 48 h. |
| 4 | BM-2311, BM-2315 | 2025-11-18 10:00 | 2025-11-21 10:00 | 2.1734 | 70 | 0.9722 | 2025-11-18 10:50 | 20.6942 | 5.6087 | 2.3943 | Yes | Held. Short door openings on day 1. |
| Valid means the chamber was under 3% O2 for at least 90% of the priming window. The probe is the test. The cells agree independently: VEGFA and GAPDH, both switched on by low oxygen, rose in Runs 1, 3 and 4 and did not move in Run 2. Lots BM-2213 and BM-2218 therefore have no low-oxygen result in … |   |   |   |   |   |   |   |   |   |   |   |   |
| Also: TG-2 read about 20.7% through the night before t0 in all four runs. Protocol section 4 has the 2% medium equilibrating in TG-2 overnight. On this log it was not equilibrated to 2%. This is the same in every run and would, if anything, blunt the effect of low oxygen. Round 2 takes the chamber … |   |   |   |   |   |   |   |   |   |   |   |   |
| Hourly O2 in TG-2 from t0 |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | Run 1 | Run 2 | Run 3 | Run 4 |   |   |   |   |   |   |   |   |
| 0 | 8.7483 | 8.7167 | 8.745 | 8.7533 |   |   |   |   |   |   |   |   |
| 1 | 2.1633 | 2.21 | 2.2 | 2.2067 |   |   |   |   |   |   |   |   |
| 2 | 1.995 | 2.0083 | 2.02 | 2.025 |   |   |   |   |   |   |   |   |
| 3 | 1.9817 | 2.015 | 1.975 | 1.9633 |   |   |   |   |   |   |   |   |
| 4 | 2.0283 | 1.9983 | 2.03 | 1.9983 |   |   |   |   |   |   |   |   |
| 5 | 1.9983 | 2.2267 | 2.0083 | 2.0017 |   |   |   |   |   |   |   |   |
| 6 | 1.9817 | 7.215 | 1.9783 | 2.0067 |   |   |   |   |   |   |   |   |
| 7 | 2.005 | 12.0567 | 2.0083 | 1.995 |   |   |   |   |   |   |   |   |
| 8 | 2.0167 | 15.0933 | 1.9917 | 1.9733 |   |   |   |   |   |   |   |   |
| 9 | 1.9917 | 16.91 | 1.9933 | 1.9567 |   |   |   |   |   |   |   |   |
| 10 | 2.0367 | 18.0717 | 1.9833 | 1.9933 |   |   |   |   |   |   |   |   |
| 11 | 2.0083 | 18.91 | 2.0367 | 2 |   |   |   |   |   |   |   |   |
| 12 | 2 | 19.335 | 1.9967 | 1.9933 |   |   |   |   |   |   |   |   |
| 13 | 2.0183 | 19.6433 | 1.9867 | 1.9983 |   |   |   |   |   |   |   |   |
| 14 | 2.02 | 19.8117 | 1.9567 | 2.0033 |   |   |   |   |   |   |   |   |
| 15 | 2.03 | 19.9167 | 2.005 | 1.9967 |   |   |   |   |   |   |   |   |
| 16 | 2.0183 | 20.0517 | 2.01 | 2.0017 |   |   |   |   |   |   |   |   |
| 17 | 1.9867 | 20.0683 | 2.0183 | 2.0083 |   |   |   |   |   |   |   |   |
| 18 | 2.0117 | 19.9817 | 2.0233 | 2.0083 |   |   |   |   |   |   |   |   |
| 19 | 2.0117 | 20.0517 | 1.975 | 2.0317 |   |   |   |   |   |   |   |   |
| 20 | 2.0067 | 20.13 | 2.0167 | 2.0333 |   |   |   |   |   |   |   |   |
| 21 | 2 | 20.0667 | 1.995 | 2.0217 |   |   |   |   |   |   |   |   |
| 22 | 2.0067 | 20.105 | 2.0117 | 2.0067 |   |   |   |   |   |   |   |   |
| 23 | 2.005 | 20.0567 | 2.01 | 1.975 |   |   |   |   |   |   |   |   |
| 24 | 1.9717 | 20.0567 | 3.6133 | 3.725 |   |   |   |   |   |   |   |   |
| 25 | 1.9717 | 20.085 | 2.0467 | 2.0783 |   |   |   |   |   |   |   |   |
| 26 | 1.9783 | 20.1133 | 1.9917 | 4.1283 |   |   |   |   |   |   |   |   |
| 27 | 1.9883 | 20.1133 | 2.0067 | 2.09 |   |   |   |   |   |   |   |   |
| 28 | 2.0083 | 20.105 | 1.9817 | 2.0533 |   |   |   |   |   |   |   |   |
| 29 | 2.0117 | 20.1367 | 1.975 | 1.9983 |   |   |   |   |   |   |   |   |
| 30 | 2.0133 | 20.0583 | 2.0333 | 1.9883 |   |   |   |   |   |   |   |   |
| 31 | 1.9833 | 20.1233 | 2 | 1.9733 |   |   |   |   |   |   |   |   |
| 32 | 1.995 | 20.1267 | 2 | 1.9983 |   |   |   |   |   |   |   |   |
| 33 | 1.995 | 20.0867 | 1.985 | 2.0017 |   |   |   |   |   |   |   |   |
| 34 | 2.0067 | 20.1333 | 2.0117 | 1.9833 |   |   |   |   |   |   |   |   |
| 35 | 2.0033 | 20.1117 | 2.0017 | 1.9883 |   |   |   |   |   |   |   |   |
| 36 | 2.02 | 20.0633 | 1.9883 | 2.0183 |   |   |   |   |   |   |   |   |
| 37 | 2 | 20.0617 | 1.9917 | 1.9967 |   |   |   |   |   |   |   |   |
| 38 | 2.035 | 20.0767 | 2.03 | 1.9583 |   |   |   |   |   |   |   |   |
| 39 | 1.9717 | 20.1267 | 2.005 | 2.0183 |   |   |   |   |   |   |   |   |
| 40 | 1.9933 | 20.1117 | 1.97 | 2.0133 |   |   |   |   |   |   |   |   |
| 41 | 2.04 | 20.0467 | 2.0117 | 1.9983 |   |   |   |   |   |   |   |   |
| 42 | 2.0033 | 20.1017 | 1.9717 | 1.9833 |   |   |   |   |   |   |   |   |
| 43 | 2.0167 | 20.095 | 1.9917 | 2.0267 |   |   |   |   |   |   |   |   |
| 44 | 2.0333 | 20.0983 | 1.99 | 1.9733 |   |   |   |   |   |   |   |   |
| 45 | 1.98 | 20.135 | 2 | 2.0133 |   |   |   |   |   |   |   |   |
| 46 | 1.9883 | 20.1067 | 1.9983 | 2.0183 |   |   |   |   |   |   |   |   |
| 47 | 2.02 | 20.0983 | 2.0067 | 2.0067 |   |   |   |   |   |   |   |   |
| 48 | 3.1117 | 20.1567 | 3.4483 | 2.0283 |   |   |   |   |   |   |   |   |

… (24 more rows in the original file)

(1 chart on this sheet)

**Sheet: R1 genes**

| Round 1: which reference genes hold still |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Equal RNA (500 ng) went into every RT, so a raw Ct shift between arms is a direct read on each gene. |   |   |   |   |   |   |
| A. Mean Ct shift (log2 units, positive = more transcript) |   |   |   |   |   |   |
| Gene | 2% O2, primed, valid runs | 2% O2, unprimed, valid runs | 2% O2, Run 2 (no gas) | SD of O2 shift across lots, primed | IFN-γ at 21% O2 | Read |
| GAPDH | 1.3047 | 1.1231 | 0.0403 | 0.2002 | -0.0619 | Out. Oxygen-responsive (glycolytic, HIF-1 target): more than doubles at 2%. |
| PGK1 | 1.418 | 1.2437 | 0.108 | 0.2051 | -0.073 | Out. Same pathway, same shift. It moves with GAPDH, which is why geNorm likes the pair. |
| B2M | 0.0073 | -0.1368 | -0.0467 | 0.1819 | 2.0478 | Out as a general reference. IFN-γ raises it about 4-fold. Steady between O2 levels. |
| ACTB | -0.0291 | -0.3544 | 0.0315 | 0.4348 | -0.5394 | Out. Drifts with both treatments and is noisy from lot to lot. |
| TBP | 0.0094 | -0.1133 | 0.1022 | 0.1975 | -0.0135 | Used. Steady under both treatments. |
| YWHAZ | -0.0146 | -0.1666 | 0.1697 | 0.2024 | -0.0271 | Used. Steady under both treatments. |
| B. geNorm as run for the quick look: SD of pairwise Ct differences, all 96 samples |   |   |   |   |   |   |
|   | GAPDH | PGK1 | B2M | ACTB | TBP | YWHAZ |
| GAPDH | – | 0.1555 | 1.2308 | 0.7826 | 0.6983 | 0.6486 |
| PGK1 | 0.1555 | – | 1.275 | 0.8533 | 0.7775 | 0.729 |
| B2M | 1.2308 | 1.275 | – | 1.3238 | 1.0528 | 1.0487 |
| ACTB | 0.7826 | 0.8533 | 1.3238 | – | 0.4608 | 0.4433 |
| TBP | 0.6983 | 0.7775 | 1.0528 | 0.4608 | – | 0.2397 |
| YWHAZ | 0.6486 | 0.729 | 1.0487 | 0.4433 | 0.2397 | – |
| Dropped | M when dropped |   |   |   |   |   |
| B2M | 1.1862 |   |   |   |   |   |
| ACTB | 0.635 |   |   |   |   |   |
| TBP | 0.5718 |   |   |   |   |   |
| YWHAZ | 0.6888 |   |   |   |   |   |
| GAPDH + PGK1 | 0.1555 |   |   |   |   |   |
| C. Same sum without Run 2 (72 samples) |   |   |   |   |   |   |
|   | GAPDH | PGK1 | B2M | ACTB | TBP | YWHAZ |
| GAPDH | – | 0.1583 | 1.2637 | 0.8451 | 0.705 | 0.7096 |
| PGK1 | 0.1583 | – | 1.2995 | 0.9195 | 0.7869 | 0.7889 |
| B2M | 1.2637 | 1.2995 | – | 1.3562 | 1.0513 | 1.0486 |
| ACTB | 0.8451 | 0.9195 | 1.3562 | – | 0.4674 | 0.4628 |
| TBP | 0.705 | 0.7869 | 1.0513 | 0.4674 | – | 0.1824 |
| YWHAZ | 0.7096 | 0.7889 | 1.0486 | 0.4628 | 0.1824 | – |
| Dropped | M when dropped |   |   |   |   |   |
| B2M | 1.2039 |   |   |   |   |   |
| ACTB | 0.6737 |   |   |   |   |   |
| PGK1 | 0.5781 |   |   |   |   |   |
| GAPDH | 0.7073 |   |   |   |   |   |
| TBP + YWHAZ | 0.1824 |   |   |   |   |   |
| geNorm rewards genes that move together, not genes that stay still. With half the samples at 2% O2, two oxygen-driven genes look like the most stable pair. Dividing IDO1 by them takes away the oxygen effect. Leave out the failed run and the same calculation picks TBP + YWHAZ. |   |   |   |   |   |   |

**Sheet: R1 ceiling**

| Round 1: kynurenine at 72 h is pinned, 24 h is not |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Plate QC, the 72 h plateau, and the 24 h pulls from Runs 3 and 4. |   |   |   |   |   |   |   |   |   |   |
| A. Plate QC (accept ±15%) |   |   |   |   |   |   |   |   |   |   |
| Plate | Samples | Slope (OD/µM) | Intercept (OD) | R² | QC-LO (10 µM) | QC-HI (80 µM) | Pool (µM) | Pool + 50 (µM) | Spike recovery | Pass? |
| K1 | Run 1, 72 h | 0.0025 | 0.0494 | 0.9999 | 10.0896 | 79.8651 | 39.4584 | 90.3117 | 1.0171 | Pass |
| K2 | Run 2, 72 h | 0.0025 | 0.053 | 0.9998 | 9.3549 | 82.3099 | 49.9076 | 98.8093 | 0.978 | Pass |
| K3 | Run 3, 72 h | 0.0026 | 0.0462 | 0.9998 | 9.7325 | 78.189 | 50.1141 | 97.8029 | 0.9538 | Pass |
| K4 | Run 4, 72 h | 0.0027 | 0.0494 | 0.9998 | 9.9867 | 80.3228 | 48.6247 | 98.8916 | 1.0053 | Pass |
| K5 | 24 h pulls | 0.0027 | 0.047 | 0.9999 | 8.6942 | 80.8159 | 19.7898 | 70.8298 | 1.0208 | Pass |
| The assay is not what is flat. Standards read straight to 200 µM and a 50 µM spike into the 72 h pools comes back in full. |   |   |   |   |   |   |   |   |   |   |
| B. 72 h: every primed well, by arm |   |   |   |   |   |   |   |   |   |   |
| Arm | Lots | Wells | Mean kyn (µM) | Lowest | Highest | Mean cells per well | Mean nmol/10⁶ |   |   |   |
| IFN-γ only | All but BM-2209 | 21 | 48.9434 | 43.5605 | 53.3831 | 403143 | 244.017 |   |   |   |
| Dual | All but BM-2209 | 21 | 49.5506 | 46.9257 | 51.8448 | 475524 | 211.788 |   |   |   |
| IFN-γ only | BM-2209 | 3 | 25.661 | 21.1276 | 29.0118 | 369667 | 138.949 |   |   |   |
| Dual | BM-2209 | 3 | 38.1444 | 37.6845 | 38.4729 | 443667 | 172.006 |   |   |   |
| Tryptophan in α-MEM (mg/L) | 10 | Molar mass | 204.23 | µM | 48.9644 |   |   |   |   |   |
| One tryptophan makes at most one kynurenine, and no feed was given. Seven of eight lots finished at 44–53 µM whatever the arm, lot, run or cell number, which is the amount of tryptophan in the medium. So 72 h reports the medium, not the cells. The 2% wells hold about 24% more cells (valid runs), so … |   |   |   |   |   |   |   |   |   |   |
| C. 24 h pulls, Runs 3 and 4 (taken for the freeze–thaw check; 12 wells per arm) |   |   |   |   |   |   |   |   |   |   |
| Lot | Donor | IFN-γ only (µM) | Dual (µM) | Ratio per well | Ratio per 10⁶ (est. cells) | Ratio per 10⁶ (72 h count) | Dual, share of tryptophan used |   |   |   |
| BM-2301 | D-1260 | 15.7214 | 16.5844 | 1.0549 | 0.9963 | 0.8879 | 0.3387 |   |   |   |
| BM-2306 | D-1187 | 12.8858 | 22.0706 | 1.7128 | 1.5866 | 1.3624 | 0.4507 |   |   |   |
| BM-2311 | D-1274 | 10.7284 | 23.7349 | 2.2124 | 2.038 | 1.7291 | 0.4847 |   |   |   |
| BM-2315 | D-1281 | 11.4064 | 18.3104 | 1.6053 | 1.4675 | 1.2256 | 0.374 |   |   |   |
| At 24 h no well had used more than about half of the tryptophan, so the arms can still be told apart. Three donors show 1.5- to 2-fold per cell, one (BM-2301, D-1260) shows nothing, although its IDO1 mRNA was up 2-fold like the rest. |   |   |   |   |   |   |   |   |   |   |
| D. Cell number at 72 h, and kynurenine per well at 72 h |   |   |   |   |   |   |   |   |   |   |
| Lot | Donor | Low-O2 valid? | Cells, IFN-γ only | Cells, dual | Cells, ratio | Kyn per well, ratio |   |   |   |   |
| BM-2204 | D-1187 | Yes | 420333 | 496667 | 1.1816 | 1.022 |   |   |   |   |
| BM-2209 | D-1203 | Yes | 369667 | 443667 | 1.2002 | 1.4865 |   |   |   |   |
| BM-2213 | D-1219 | No | 393667 | 423000 | 1.0745 | 1.0221 |   |   |   |   |
| BM-2218 | D-1242 | No | 383333 | 371000 | 0.9678 | 0.9919 |   |   |   |   |
| BM-2301 | D-1260 | Yes | 461667 | 548667 | 1.1884 | 0.986 |   |   |   |   |
| BM-2306 | D-1187 | Yes | 395000 | 497000 | 1.2582 | 0.9925 |   |   |   |   |
| BM-2311 | D-1274 | Yes | 367000 | 468333 | 1.2761 | 1.0474 |   |   |   |   |
| BM-2315 | D-1281 | Yes | 401000 | 524000 | 1.3067 | 1.0282 |   |   |   |   |
| Donors, valid runs |   |   |   |   | 1.2373 | 1.0971 |   |   |   |   |
| Geometric mean across the five donors, BM-2204 and BM-2306 averaged first. |   |   |   |   |   |   |   |   |   |   |

**Sheet: R1 quick look**

| Round 1: the 12 January quick look, reproduced |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Same method as protocol v1.2 section 8, so the two sets of numbers can be laid side by side. |   |   |   |   |   |   |   |   |   |   |
| # | Dual well | ΔCt IDO1 (GAPDH, PGK1) | Kyn 72 h (nmol/10⁶) | # | IFN-γ only well | ΔCt IDO1 (GAPDH, PGK1) | Kyn 72 h (nmol/10⁶) |   | Recomputed | Quick look slide |
| 1 | S010 | 2.4522 | 191.942 | 1 | S004 | 2.9322 | 228.802 | IDO1, dual ÷ IFN-γ only | 0.9536 | 0.95 |
| 2 | S011 | 2.5497 | 212.882 | 2 | S005 | 2.7595 | 228.008 | p, t-test on 24 v 24 wells | 0.8034 | 0.8 |
| 3 | S012 | 2.4195 | 187.458 | 3 | S006 | 2.7252 | 226.499 | Kynurenine per 10⁶, dual ÷ IFN-γ only | 0.8958 | 0.9 |
| 4 | S022 | 5.623 | 176.481 | 4 | S016 | 5.4115 | 145.889 | p, t-test on 24 v 24 wells | 0.0212 | 0.02 |
| 5 | S023 | 5.5503 | 168.245 | 5 | S017 | 5.023 | 113.285 |   |   |   |
| 6 | S024 | 5.114 | 171.293 | 6 | S018 | 5.481 | 157.673 | The arithmetic on the slide is right and follows the protocol. What it could not see: one run had no low oxygen, the reference genes respond to oxygen, 72 h kynurenine is capped, and 24 wells from 7 donors are not 24 independent results. |   |   |
| 7 | S034 | 3.8483 | 236.87 | 7 | S028 | 3.596 | 244.185 |   |   |   |
| 8 | S035 | 4.007 | 239.186 | 8 | S029 | 3.97 | 238.016 |   |   |   |
| 9 | S036 | 3.6825 | 219.742 | 9 | S030 | 3.7875 | 248.548 |   |   |   |
| 10 | S046 | 2.3967 | 271.247 | 10 | S040 | 2.1745 | 248.418 |   |   |   |
| 11 | S047 | 2.3727 | 252.058 | 11 | S041 | 2.4245 | 250.64 |   |   |   |
| 12 | S048 | 2.5297 | 269.043 | 12 | S042 | 2.3795 | 274.371 |   |   |   |
| 13 | S058 | 2.5593 | 175.918 | 13 | S052 | 2.1027 | 201.19 |   |   |   |
| 14 | S059 | 2.7425 | 190.916 | 14 | S053 | 2.2593 | 223.28 |   |   |   |
| 15 | S060 | 2.7335 | 175.485 | 15 | S054 | 2.4575 | 230.763 |   |   |   |
| 16 | S070 | 3.388 | 206.597 | 16 | S064 | 3.4103 | 263.44 |   |   |   |
| 17 | S071 | 3.59 | 212.433 | 17 | S065 | 3.4888 | 262.971 |   |   |   |
| 18 | S072 | 3.4082 | 194.175 | 18 | S066 | 3.3592 | 249.609 |   |   |   |
| 19 | S082 | 3.5282 | 213.519 | 19 | S076 | 3.5692 | 276.055 |   |   |   |
| 20 | S083 | 3.1088 | 222.936 | 20 | S077 | 3.6138 | 253.827 |   |   |   |
| 21 | S084 | 3.212 | 201.12 | 21 | S078 | 3.801 | 246.104 |   |   |   |
| 22 | S094 | 3.2327 | 193.603 | 22 | S088 | 2.8415 | 244.842 |   |   |   |
| 23 | S095 | 3.2702 | 190.523 | 23 | S089 | 2.8047 | 243.536 |   |   |   |
| 24 | S096 | 3.51 | 189.895 | 24 | S090 | 2.8125 | 241.242 |   |   |   |

**Sheet: R2 plan**

| Round 2: the plan |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Does 2% O2 during priming raise IDO activity per cell by 1.5-fold, measured before the medium runs out of substrate? |   |   |   |   |   |   |
| A. Design |   |   |   |   |   |   |
| Question | Does 2% O2 on top of 50 ng/mL IFN-γ raise kynurenine per 10⁶ cells by 1.5-fold at 24 h? |   |   |   |   |   |
| Donors | 8 donors, one lot each, P4 at seeding. 5 lots not used in Round 1. No retains touched. Lots on R2 lots. |   |   |   |   |   |
| Layout | Two 6-well plates per lot, same day: one at 21% (HC-5), one at 2% (TG-2). On each plate three wells at 50 ng/mL and three at 10 ng/mL. Map on R2 wells. |   |   |   |   |   |
| Harvest | All wells at 24 h. Supernatant, count, then lysate from every well. |   |   |   |   |   |
| Main readout | Kynurenine per 10⁶ viable cells, counted at 24 h in the same well. |   |   |   |   |   |
| Supporting readout | IDO1, CD274, VEGFA, PGK1, TBP, YWHAZ on the 48 wells at 50 ng/mL. IDO1 and CD274 are read against TBP + YWHAZ. VEGFA and PGK1 show the cells saw low oxygen. Lysates from the other 48 wells are kept at −80 °C. |   |   |   |   |   |
| Passenger question | 10 against 50 ng/mL, same plates, same day, 8 donors. Costs \$624 and no extra plate. |   |   |   |   |   |
| Analysis | Mean of three wells, then one log2 ratio per donor, then a paired t-test across 8 donors. |   |   |   |   |   |
| B. Calendar |   |   |   |   |   |   |
|   | Order vials by | Thaw | Seed (21% O2) | Prime (t0), plates to gas | Harvest, all wells | Data back (5 working days) |
| Slot A: BM-2320, 2402, 2412, 2311 | 2026-01-21 | 2026-01-23 | 2026-02-02 | 2026-02-03 | 2026-02-04 | 2026-02-11 |
| Slot B: BM-2503, 2405, 2213, 2301 | 2026-02-04 | 2026-02-06 | 2026-02-16 | 2026-02-17 | 2026-02-18 | 2026-02-25 |
| Slot C: held for a repeat only | 2026-02-18 | 2026-02-20 | 2026-03-02 | 2026-03-03 | 2026-03-04 | 2026-03-11 |
| Go/no-go: Monday 16 March. TG-2 hold lapses at close of business Friday 23 January: confirm A and B, and keep C on hold (the fee is per slot used). Jin needs two working days for a pull. Slot B seeds on Monday 16 February, which is Presidents’ Day; check the building is open. |   |   |   |   |   |   |
| C. The rule for 16 March (replaces protocol section 9; needs K. Stevens’ sign-off before slot A is primed) |   |   |   |   |   |   |
| Call | If, across donors, dual ÷ IFN-γ only shows |   |   |   |   | Then |
| Low oxygen in | Kynurenine per 10⁶ at 24 h is at least 1.5-fold with the lower 95% limit above 1, AND IDO1 mRNA is at least 1.5-fold with the lower 95% limit above 1. |   |   |   |   | Tri-gas step goes into the engineering runs. Check at P6 first. |
| Low oxygen out | Anything else. Say which it was: real but under 1.5-fold, or not shown. |   |   |   |   | 21% O2. TG-2 released. |
| Dose, either way | 10 ng/mL counts as holding up if 10 ÷ 50 has its lower 95% limit above 0.67 (that is, not worse by as much as 1.5-fold), read at the chosen O2. |   |   |   |   | If it holds, 10 is the candidate dose for a later confirmation. If not, stay at 50. |
| D. Guards |   |   |   |   |   |   |
| Before t0 | Full N2 cylinder fitted and a full spare standing by, before each slot. TG-2 at 2.0% on the probe from the afternoon before t0, medium for the 2% plates inside it overnight. Ask for the chamber from the Monday. |   |   |   |   |   |
| During | Read the probe at 1 h, at the end of day 0 (Run 2 failed at six hours) and before harvest. |   |   |   |   |   |
| Valid run | Under 3% O2 for at least 22 of the 24 h. If not, nothing from that slot is assayed and up to three of its lots are repeated in slot C. |   |   |   |   |   |
| Ceiling | Any well over 40 µM at 24 h is flagged as close to the tryptophan limit. Report with and without that donor. Round 1 highest was 26 µM. |   |   |   |   |   |
| Same reagents | One hPL lot and one IFN-γ lot across both slots. |   |   |   |   |   |
| No peeking | Slot A is checked for validity only. Nobody calls the answer until slot B is in. |   |   |   |   |   |
| E. What changed from the 13 January draft |   |   |   |   |   |   |
| Item | Draft |   | This plan |   | Why |   |
| Oxygen | 21% only, release TG-2 |   | 21% and 2% side by side |   | Round 1 did not show that low oxygen does nothing |   |
| Harvest | 72 h |   | 24 h |   | At 72 h every dose would reach the same ceiling and look equal |   |
| Lots | BM-2204, 2306, 2311 |   | 8 lots, 8 donors |   | Two of the three are one donor. BM-2204 is also a vial short |   |
| Dose and slot | One dose per slot |   | Both doses on every plate |   | Dose and week could not have been told apart |   |
| n | 18 wells per dose |   | 8 donors |   | Wells from one lot are not independent |   |
| Reference genes | GAPDH + PGK1 |   | TBP + YWHAZ |   | The first pair responds to oxygen |   |
| Success | “No significant difference” |   | Limits set in advance (C) |   | A small or noisy study passes that test by default |   |

**Sheet: R2 lots**

| Round 2: which lots can be used, and which are |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bank count 12 January 2026 (J. Murray) against the issue rules and protocol v1.2. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Donor | Banked at | Vials left | Retains | Issuable | Passage at seeding | Mycoplasma | Sterility | Eligible for A or B? | Slot | Why | In Round 1? | Vials left after |
| BM-2204 | D-1187 | P2 | 4 | 2 | 2 | P4 | Neg | Pass | Yes | – | Same donor as BM-2306. One lot per donor, and D-1187 has already been run twice. | Yes | 4 |
| BM-2209 | D-1203 | P2 | 2 | 2 | 0 | P4 | Neg | Pass | No | – | Only the two retains are left. | Yes | 2 |
| BM-2213 | D-1219 | P2 | 6 | 2 | 4 | P4 | Neg | Pass | Yes | B | Run 2 lost gas, so this donor has never had a real low-O2 test. | Yes | 5 |
| BM-2216 | D-1228 | P2 | 11 | 2 | 9 | P4 | Neg | FAIL | No | – | Failed sterility, quarantined. | No | 11 |
| BM-2218 | D-1242 | P2 | 5 | 2 | 3 | P4 | Neg | Pass | Yes | – | Same donor as BM-2405, which has more vials and has not been used in this study. | Yes | 5 |
| BM-2301 | D-1260 | P2 | 4 | 2 | 2 | P4 | Neg | Pass | Yes | B | Round 1 donor with the lowest 24 h ratio. Brought back with the highest so the pair does not tilt the result. | Yes | 3 |
| BM-2306 | D-1187 | P2 | 7 | 2 | 5 | P4 | Neg | Pass | Yes | – | Good, but D-1187 has been run twice in Round 1. First choice if a replacement donor is needed. | Yes | 7 |
| BM-2311 | D-1274 | P2 | 5 | 2 | 3 | P4 | Neg | Pass | Yes | A | Round 1 donor with the highest 24 h ratio. See BM-2301. | Yes | 4 |
| BM-2315 | D-1281 | P2 | 2 | 2 | 0 | P4 | Neg | Pass | No | – | Only the two retains are left. | Yes | 2 |
| BM-2320 | D-1290 | P2 | 9 | 2 | 7 | P4 | Neg | Pass | Yes | A | New donor. | No | 8 |
| BM-2402 | D-1302 | P2 | 8 | 2 | 6 | P4 | Neg | Pass | Yes | A | New donor. | No | 7 |
| BM-2405 | D-1242 | P2 | 8 | 2 | 6 | P4 | Neg | Pass | Yes | B | New lot. Its donor (D-1242) was in Run 2 as BM-2218, which lost gas. | No | 7 |
| BM-2409 | D-1311 | P3 | 15 | 2 | 13 | P5 | Neg | Pass | No | – | Banked at P3, so it would be seeded at P5. Protocol caps seeding at P4. | No | 15 |
| BM-2412 | D-1317 | P2 | 10 | 2 | 8 | P4 | Neg | Pass | Yes | A | New donor. | No | 9 |
| BM-2416 | D-1325 | P2 | 9 | 2 | 7 | P4 | Retest | Pass | No | – | Mycoplasma retest due 13 Feb, after slots A and B thaw. Possible for slot C if negative. | No | 9 |
| BM-2503 | D-1338 | P2 | 11 | 2 | 9 | P4 | Neg | Pass | Yes | B | New donor. | No | 10 |
| Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lots chosen |   |   |   | 8 |   |   |   |   |   |   |   |   |   |
| Distinct donors among them |   |   |   | 8 |   |   |   |   |   |   |   |   |   |
| Chosen lots that are not eligible |   |   |   | 0 |   |   |   |   |   |   |   |   |   |
| Chosen lots not used in Round 1 |   |   |   | 5 |   |   |   |   |   |   |   |   |   |
| Retain vials touched |   |   |   | 0 |   |   |   |   |   |   |   |   |   |
| The draft’s three lots: BM-2204 and BM-2306 are the same donor, and three slots need three BM-2204 vials when two can be issued. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: R2 wells**

| Round 2: what goes in every well |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 96 wells, 16 plates, two slots. Every well: 2.0 mL medium, seeded 2.0 × 10⁵ cells at P4, harvested at 24 h. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well ID | Slot | Lot | Donor | Plate | O2 (%) | Incubator | Well | IFN-γ (ng/mL) | Prime (t0) | Harvest (24 h) | Kyn assay | Viable count | RNA lysate | qPCR, 6 assays | Kyn plate |
| R2-001 | A | BM-2320 | D-1290 | A-2320-N | 21 | HC-5 | A1 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-002 | A | BM-2320 | D-1290 | A-2320-N | 21 | HC-5 | A2 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-003 | A | BM-2320 | D-1290 | A-2320-N | 21 | HC-5 | A3 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-004 | A | BM-2320 | D-1290 | A-2320-N | 21 | HC-5 | B1 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-005 | A | BM-2320 | D-1290 | A-2320-N | 21 | HC-5 | B2 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-006 | A | BM-2320 | D-1290 | A-2320-N | 21 | HC-5 | B3 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-007 | A | BM-2320 | D-1290 | A-2320-H | 2 | TG-2 | A1 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-008 | A | BM-2320 | D-1290 | A-2320-H | 2 | TG-2 | A2 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-009 | A | BM-2320 | D-1290 | A-2320-H | 2 | TG-2 | A3 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-010 | A | BM-2320 | D-1290 | A-2320-H | 2 | TG-2 | B1 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-011 | A | BM-2320 | D-1290 | A-2320-H | 2 | TG-2 | B2 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-012 | A | BM-2320 | D-1290 | A-2320-H | 2 | TG-2 | B3 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-013 | A | BM-2402 | D-1302 | A-2402-N | 21 | HC-5 | A1 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-014 | A | BM-2402 | D-1302 | A-2402-N | 21 | HC-5 | A2 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-015 | A | BM-2402 | D-1302 | A-2402-N | 21 | HC-5 | A3 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-016 | A | BM-2402 | D-1302 | A-2402-N | 21 | HC-5 | B1 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-017 | A | BM-2402 | D-1302 | A-2402-N | 21 | HC-5 | B2 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-018 | A | BM-2402 | D-1302 | A-2402-N | 21 | HC-5 | B3 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-019 | A | BM-2402 | D-1302 | A-2402-H | 2 | TG-2 | A1 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-020 | A | BM-2402 | D-1302 | A-2402-H | 2 | TG-2 | A2 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-021 | A | BM-2402 | D-1302 | A-2402-H | 2 | TG-2 | A3 | 10 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Lysate kept | A1 |
| R2-022 | A | BM-2402 | D-1302 | A-2402-H | 2 | TG-2 | B1 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-023 | A | BM-2402 | D-1302 | A-2402-H | 2 | TG-2 | B2 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-024 | A | BM-2402 | D-1302 | A-2402-H | 2 | TG-2 | B3 | 50 | 2026-02-03 09:30 | 2026-02-04 09:30 | Yes | Yes | Yes | Yes | A1 |
| R2-025 | A | BM-2412 | D-1317 | A-2412-N | 21 | HC-5 | A1 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-026 | A | BM-2412 | D-1317 | A-2412-N | 21 | HC-5 | A2 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-027 | A | BM-2412 | D-1317 | A-2412-N | 21 | HC-5 | A3 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-028 | A | BM-2412 | D-1317 | A-2412-N | 21 | HC-5 | B1 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-029 | A | BM-2412 | D-1317 | A-2412-N | 21 | HC-5 | B2 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-030 | A | BM-2412 | D-1317 | A-2412-N | 21 | HC-5 | B3 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-031 | A | BM-2412 | D-1317 | A-2412-H | 2 | TG-2 | A1 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-032 | A | BM-2412 | D-1317 | A-2412-H | 2 | TG-2 | A2 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-033 | A | BM-2412 | D-1317 | A-2412-H | 2 | TG-2 | A3 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-034 | A | BM-2412 | D-1317 | A-2412-H | 2 | TG-2 | B1 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-035 | A | BM-2412 | D-1317 | A-2412-H | 2 | TG-2 | B2 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-036 | A | BM-2412 | D-1317 | A-2412-H | 2 | TG-2 | B3 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-037 | A | BM-2311 | D-1274 | A-2311-N | 21 | HC-5 | A1 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-038 | A | BM-2311 | D-1274 | A-2311-N | 21 | HC-5 | A2 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-039 | A | BM-2311 | D-1274 | A-2311-N | 21 | HC-5 | A3 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-040 | A | BM-2311 | D-1274 | A-2311-N | 21 | HC-5 | B1 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-041 | A | BM-2311 | D-1274 | A-2311-N | 21 | HC-5 | B2 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-042 | A | BM-2311 | D-1274 | A-2311-N | 21 | HC-5 | B3 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-043 | A | BM-2311 | D-1274 | A-2311-H | 2 | TG-2 | A1 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-044 | A | BM-2311 | D-1274 | A-2311-H | 2 | TG-2 | A2 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-045 | A | BM-2311 | D-1274 | A-2311-H | 2 | TG-2 | A3 | 10 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Lysate kept | A2 |
| R2-046 | A | BM-2311 | D-1274 | A-2311-H | 2 | TG-2 | B1 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-047 | A | BM-2311 | D-1274 | A-2311-H | 2 | TG-2 | B2 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-048 | A | BM-2311 | D-1274 | A-2311-H | 2 | TG-2 | B3 | 50 | 2026-02-03 11:00 | 2026-02-04 11:00 | Yes | Yes | Yes | Yes | A2 |
| R2-049 | B | BM-2503 | D-1338 | B-2503-N | 21 | HC-5 | A1 | 50 | 2026-02-17 09:30 | 2026-02-18 09:30 | Yes | Yes | Yes | Yes | B1 |
| R2-050 | B | BM-2503 | D-1338 | B-2503-N | 21 | HC-5 | A2 | 50 | 2026-02-17 09:30 | 2026-02-18 09:30 | Yes | Yes | Yes | Yes | B1 |
| R2-051 | B | BM-2503 | D-1338 | B-2503-N | 21 | HC-5 | A3 | 50 | 2026-02-17 09:30 | 2026-02-18 09:30 | Yes | Yes | Yes | Yes | B1 |
| R2-052 | B | BM-2503 | D-1338 | B-2503-N | 21 | HC-5 | B1 | 10 | 2026-02-17 09:30 | 2026-02-18 09:30 | Yes | Yes | Yes | Lysate kept | B1 |
| R2-053 | B | BM-2503 | D-1338 | B-2503-N | 21 | HC-5 | B2 | 10 | 2026-02-17 09:30 | 2026-02-18 09:30 | Yes | Yes | Yes | Lysate kept | B1 |
| R2-054 | B | BM-2503 | D-1338 | B-2503-N | 21 | HC-5 | B3 | 10 | 2026-02-17 09:30 | 2026-02-18 09:30 | Yes | Yes | Yes | Lysate kept | B1 |
| R2-055 | B | BM-2503 | D-1338 | B-2503-H | 2 | TG-2 | A1 | 50 | 2026-02-17 09:30 | 2026-02-18 09:30 | Yes | Yes | Yes | Yes | B1 |
| R2-056 | B | BM-2503 | D-1338 | B-2503-H | 2 | TG-2 | A2 | 50 | 2026-02-17 09:30 | 2026-02-18 09:30 | Yes | Yes | Yes | Yes | B1 |
| R2-057 | B | BM-2503 | D-1338 | B-2503-H | 2 | TG-2 | A3 | 50 | 2026-02-17 09:30 | 2026-02-18 09:30 | Yes | Yes | Yes | Yes | B1 |

… (41 more rows and more columns in the original file)

**Sheet: R2 assays**

| Round 2: assay plates and the bench day |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Both O2 arms of a lot always share a kynurenine plate and a qPCR plate. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Kynurenine plates (Round 1 layout, two lots per plate). A1 shown; A2, B1, B2 are the same with the next pairs of lots |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | STD 200 | STD 200 | QC-LO | QC-LO | R2-001 | R2-001 | R2-009 | R2-009 | R2-017 | R2-017 |   |   |
| B | STD 100 | STD 100 | QC-HI | QC-HI | R2-002 | R2-002 | R2-010 | R2-010 | R2-018 | R2-018 |   |   |
| C | STD 50 | STD 50 | POOL | POOL | R2-003 | R2-003 | R2-011 | R2-011 | R2-019 | R2-019 |   |   |
| D | STD 25 | STD 25 | POOL+50 | POOL+50 | R2-004 | R2-004 | R2-012 | R2-012 | R2-020 | R2-020 |   |   |
| E | STD 12.5 | STD 12.5 | MED | MED | R2-005 | R2-005 | R2-013 | R2-013 | R2-021 | R2-021 |   |   |
| F | STD 6.25 | STD 6.25 |   |   | R2-006 | R2-006 | R2-014 | R2-014 | R2-022 | R2-022 |   |   |
| G | STD 3.125 | STD 3.125 |   |   | R2-007 | R2-007 | R2-015 | R2-015 | R2-023 | R2-023 |   |   |
| H | STD 0 | STD 0 |   |   | R2-008 | R2-008 | R2-016 | R2-016 | R2-024 | R2-024 |   |   |
| Kyn plate | Lots |   | Well IDs |   | Read |   |   |   |   |   |   |   |
| A1 | BM-2320, BM-2402 |   | R2-001 to 024 |   | by 11 Feb |   |   |   |   |   |   |   |
| A2 | BM-2412, BM-2311 |   | R2-025 to 048 |   | by 11 Feb |   |   |   |   |   |   |   |
| B1 | BM-2503, BM-2405 |   | R2-049 to 072 |   | by 25 Feb |   |   |   |   |   |   |   |
| B2 | BM-2213, BM-2301 |   | R2-073 to 096 |   | by 25 Feb |   |   |   |   |   |   |   |
| B. qPCR: one 384-well plate per slot |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 samples (the 50 ng/mL wells) × 6 assays × 2 = 288 wells, plus 12 no-template wells = 300 of 384. Assays: IDO1, CD274, VEGFA, PGK1, TBP, YWHAZ. 500 ng RNA into each RT, as Round 1. First check: TBP and YWHAZ each shift by less than 0.3 cycles between O2 levels at 24 h, on equal RNA. |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Bench day (day 0 and day 1 run to the same clock, so every well gets 24 h) |   |   |   |   |   |   |   |   |   |   |   |   |
| Clock | Day 0 (Tuesday) |   |   |   | Day 1 (Wednesday) |   |   |   |   |   |   |   |
| 08:45 | Probe at 2.0%? If not, do not prime. |   |   |   | Probe log for the night read and saved. Under 3% all the way? |   |   |   |   |   |   |   |
| 09:30 | Prime first two lots, all four plates. Their 2% plates into TG-2 in one opening. |   |   |   | Same four plates out, both 2% plates in one opening. Supernatant, trypsin, count and lysis as protocol section 5. |   |   |   |   |   |   |   |
| 11:00 | Prime the other two lots. Second and last opening. |   |   |   | Same again for the other four. |   |   |   |   |   |   |   |
| 12:00 | Probe back under 3%? |   |   |   | Supernatants spun and at −80 °C. Lysates at −80 °C. |   |   |   |   |   |   |   |
| 17:00 | Probe read again before anyone leaves. |   |   |   | Go or no-go on assaying the slot. |   |   |   |   |   |   |   |
| Two openings each way, because each one lets the chamber above 3% for about half an hour (Round 1 log). Forty-eight wells in a morning is twice a Round 1 day: Nicholas should say if he needs the second group later than 11:00. He should also confirm he can meet the protocol limit of 5 minutes from … |   |   |   |   |   |   |   |   |   |   |   |   |

… (9 more sheets in the original file: R2 cost, R2 power, R2 asks, Issues, Raw qPCR, Raw kyn, Raw log, Raw probe, Raw std curves)
