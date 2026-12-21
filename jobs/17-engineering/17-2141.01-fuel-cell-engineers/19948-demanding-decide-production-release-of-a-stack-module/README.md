# Decide production release of a stack module

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › demanding assignment for O\*NET task 19948

> **O\*NET task:** Authorize release of fuel cell parts, components, or subsystems for production.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which fuel cell stack parts, pilot units and build combinations may go into production, how many modules can ship, and tell the shop what to build. |
|:---|:---|
| Employer (invented) | Bay de Noc Signal & Power Company, Gladstone, MI |
| To hand over | Completed release form (Word), supporting Excel workbook and one-page build instruction |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **30 minutes**, so 97.9% of a person's time is saved (three judges: 22 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Whitfield, Director of Engineering  
> **To:** Production Release Engineer  
> **Date:** Monday, 16 February 2026  
> **Subject:** PRA-26-004, release of the SM-60 Rev D stack module
>
> Good morning,
>
> The release package for the SM-60 Rev D stack module (ECO-25-118) is complete and has come to you for decision. Under QP-07-14 the release authority is yours, and I shall support whatever you sign, provided the reasons are on paper.
>
> I require your decision on each of the seven items in the ECO, on the module as an assembly, and on each of the twelve pilot modules. NCR-26-014 from Tamika Watkins is still open and should be closed out in the same document.
>
> The only order waiting on this release is for 36 modules from the Huron & Superior Central Railway. Please decide how many modules we can properly ship by 27 March from the material now in stores, and in what configurations. If that falls short of the order, state what must happen before the remainder can be released. Carmen Franklin will write to the railway on Friday, 20 February, and will rely on your figures.
>
> Please let me have the following by Thursday, 19 February:
>
> 1. The completed Production Release Authorization, on the form supplied (Word). I will read this in full, and it will be what an auditor sees in five years' time. Please keep it to about five pages.
> 2. A workbook with your supporting calculations (Excel), laid out so that Ms. Watkins can check your figures.
> 3. A build instruction for Luis Owens, one page (Word or PDF). His crew will kit and build from it on Monday, 23 February, so it must stand on its own on the shop floor.
>
> Please leave the signature and effective date blank; I should like to speak with you before you sign.
>
> The files are in the inputs folder: the procedure, the ECO, the interface document, supplier documents, incoming inspection, the pilot build and test records, the DVP&R, the NCR, the stores report, the order correspondence and the blank form.
>
> Thank you for your attention to this.
>
> Debra Whitfield  
> Director of Engineering  
> Bay de Noc Signal & Power Company  
> Gladstone, Michigan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DVPR\_SM-60D.xlsx](inputs/DVPR_SM-60D.xlsx) · Excel workbook, 9 KB
- [ECO-25-118\_SM-60\_RevD.pdf](inputs/ECO-25-118_SM-60_RevD.pdf) · PDF, 46 KB
- [FW\_Purchase\_order\_HSC-60418.eml](inputs/FW_Purchase_order_HSC-60418.eml) · email, 2 KB
- [ICD-2001\_RevB\_SM-60\_Interfaces.pdf](inputs/ICD-2001_RevB_SM-60_Interfaces.pdf) · PDF, 44 KB
- [Incoming\_Inspection\_SM-60D.xlsx](inputs/Incoming_Inspection_SM-60D.xlsx) · Excel workbook, 21 KB
- [NCR-26-014.docx](inputs/NCR-26-014.docx) · Word document, 37 KB
- [PRA-26-004\_form.docx](inputs/PRA-26-004_form.docx) · Word document, 37 KB
- [Pilot\_Build\_and\_EOL\_SM-60D.xlsx](inputs/Pilot_Build_and_EOL_SM-60D.xlsx) · Excel workbook, 9 KB
- [QP-07-14\_RevF\_Production\_Release.pdf](inputs/QP-07-14_RevF_Production_Release.pdf) · PDF, 43 KB
- [Stores\_Stock\_2026-02-13.xlsx](inputs/Stores_Stock_2026-02-13.xlsx) · Excel workbook, 6 KB
- [Supplier\_documents\_ECO-25-118.pdf](inputs/Supplier_documents_ECO-25-118.pdf) · PDF, 170 KB
- [TP-118\_leakage\_log\_pilot.csv](inputs/TP-118_leakage_log_pilot.csv) · CSV table, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Build\_Instruction\_SM-60D.docx](output/Build_Instruction_SM-60D.docx) · Word document, 38 KB
- [PRA-26-004\_Calculations.xlsx](output/PRA-26-004_Calculations.xlsx) · Excel workbook, 64 KB
- [PRA-26-004\_Production\_Release\_Authorization.docx](output/PRA-26-004_Production_Release_Authorization.docx) · Word document, 44 KB

Build\_Instruction\_SM-60D.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Build_Instruction_SM-60D.docx, page 1" width="300"></a>

PRA-26-004\_Production\_Release\_Authorization.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PRA-26-004_Production_Release_Authorization.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ms. Whitfield,
>
> The release form (four pages), the calculations workbook and the one-page build instruction are ready. The signature, name and effective date are blank.
>
> **We can properly ship 30 of the 36 modules by 27 March:** 26 new builds and 4 pilot modules.
>
> | Order line | Ordered | By 27 March | To follow |
> |---|---|---|---|
> | Phase 1, suffix -N | 8 | 8 | 0 |
> | Phase 1, standard | 16 | 16 | 0 |
> | Phase 2, standard | 12 | 6 | 6 |
>
> The last six wait for a new gasket lot in compound E60P. If it is on order by 6 March, I plan to ship them on 15 May, inside the railway's limit of 29 May. Before they can be released:
> - the new gasket lot must pass inspection;
> - at least 172 of the 183 plates recovered from pilots 0108, 0110 and 0112 must pass inspection;
> - more Rev A compression packs and SOV-3105-1 valves must be bought;
> - the authorization must be amended to name the new lot.
>
> **Decisions**
> - **Module:** LIMITED, to three fixed pairings of plate cavity, gasket lot and MEA lot.
> - **Plates, E60P gaskets and MEAs:** LIMITED to those pairings.
> - **Manifold and current collectors:** FULL. The manifold is 0.1 mm over length and accepted as is.
> - **On HOLD:**
>   - Gasket lot 2603 is a different, sulfur-cured compound that was never tested.
>   - Compression pack Rev B has hard springs, zinc plated with no bake against hydrogen embrittlement.
>   - Valve SOV-3105-2 is not rated for hydrogen locations (Group B) and is not in our cabinet listing.
> - **Pilots:** sell 0101, 0102, 0104 and 0105. Tear down the other eight.
>
> **NCR-26-014** closes against Ms. Watkins's recommendation, so please speak with her before she reads it. The leakage test ignores gas temperature. Once corrected, 0104 and 0105 are tight, while 0103, 0106 and 0107, recorded as passes, leak. Gasket lot 2547, which she proposed to quarantine, is the only lot we can use for the -N modules.
>
> **To settle before I sign**
> 1. Modules 0104 and 0105 need a repeat leakage test, and 0105 a valve exchange first. Both should be done before Ms. Franklin writes on Friday, because each failure lowers the 30 by one.
> 2. Ms. Franklin should confirm that the railway's cabinets accept the Halvorsen HX-12 valve, and that no standard module goes where it falls below −25 °C.
> 3. The -N line has no spare modules. The last two standard kits are held back until all eight -N modules pass.
> 4. The −40 °C freeze test was reported without gas temperatures. Ms. Stephens should check them by 27 February; a corrected failure would stop the -N modules.
> 5. I cited the plating standards (ASTM B633 and B850) from general knowledge. Check the current editions before they go on a purchase order.
>
> Files are in output/:
> - PRA-26-004_Production_Release_Authorization.docx
> - PRA-26-004_Calculations.xlsx
> - Build_Instruction_SM-60D.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **22 minutes**. The decisions, the 30-module figure and the leak findings hold up against the source files. Only two short corrections are needed, so the railway is not promised cold-weather modules too early and the fallback plan works.
  - Move the check on the −40 °C freeze test result to before the 20 February letter and the 23 February build, in the release form and covering message. (10 minutes)
  - State in the release form and shop sheet that replacing a failed cold-weather module means cleaning, inspecting and reusing its plates, because only 14 spare plates remain. (12 minutes)
- **30 minutes** (counts). The main decisions, the 30-module figure and the leak findings agree with the source records. Two short corrections are needed, because the cold-weather promise relies on a check scheduled too late and a backup plan missing its plates.
  - Move the check of the −40 °C freeze test ahead of Friday's letter to the railway and the start of cold-weather building, in the form and the covering message. (10 minutes)
  - State on the form and shop sheet that replacing a failed cold-weather module means cleaning, inspecting and reusing its plates, because only 14 suitable plates remain. (20 minutes)
- **30 minutes**. The decisions, the count of 30 modules and the leak findings hold up against the records. Only one check is dated too late, and the fallback for a failed cold-weather module leaves out a needed step.
  - Move the check of the −40 °C freeze test from 27 February to before the railway is promised eight cold-weather modules on 20 February, and tell the laboratory. (15 minutes)
  - State on the release form and shop sheet that replacing a failed cold-weather module means cleaning, inspecting and reusing its plates, because only 14 spares remain. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The release form says gaskets held back cover two failed cold-weather (-N) modules. A replacement also needs 62 cavity 1 plates and only 14 remain. The failed stack's plates must be cleaned and reused, which neither the form nor the shop sheet says. *(missing)*
2. The check on whether the −40 °C freeze test really passed is due 27 February. That is after the railway is promised eight cold-weather modules on 20 February and after their build starts on 23 February. It should come first. *(reasoning or advice)*

The verdict: The decisions and figures are sound: 30 of 36 modules by 27 March, the right parts held, and the true cause of the leaks found. The backup plan for a failed cold-weather module omits the plates it needs, and one freeze-test check comes too late.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the real leak cause by correcting for gas temperature, then proves that 30 modules in three fixed kits is the most stores allow. | It finds that the leak test ignored gas temperature, reverses the quality report correctly, and proves 30 modules from three safe part pairings. | It finds the real cause of the leaks, pairs lots correctly, and proves 30 modules can ship, in a short, auditable form. |
| What holds it back | The freeze-test check falls after the railway is promised its cold-weather modules, and the replacement plan omits the need to reuse a failed stack's plates. | The cold-weather backup plan overlooks a plate shortage, and the freeze-test check falls after the railway has been promised its modules. | The check on the −40 °C freeze test falls due after the railway has been promised the cold-weather modules and building has started. |
| Why this grade | Every major decision is right and backed by the files: unsafe parts held, hidden leakers caught, correct shipping count, usable shop sheet. The two confirmed gaps concern contingency and timing, and are quickly fixed before signature. | Every main decision is right and backed by the files, including hidden traps many engineers would miss. The two confirmed faults affect contingency and timing, can be fixed in a sentence each, and leave the 30-module answer standing. | It gets the hard decisions right: three unsafe parts held, false leak results corrected, and a sound count of 30. The late freeze-test check and unmentioned plate shortage are real gaps, but easily fixed before signing. |

<details>
<summary>1 report that did not hold when checked</summary>

- The plan for the last six relies on reusing plates from pilot 0110, which was built and run with the held E60S gasket lot 2603. The PRA and the message ask only for cleaning and inspection, and do not disclose the E60S contact or that the plan fails without these plates. This should be stated, with a contamination check or a decision to exclude them and order new plates.
  - Dropped: Section 4 shows 0110 had lot 2603 and keeps its plates; section 6 gives a new-plate fallback. The ECO allows reuse after cleaning and inspection.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed seal and GDL compression for all plate cavity, gasket lot and MEA lot pairings from inputs: matches the submission; the three permitted kits are right
- Recomputed temperature-corrected TP-118 decay for all 12 pilots from the log: 0103/0106/0107 leak (0.84/0.71/0.93 kPa), 0104/0105 tight (0.17/0.14): matches
- Reworked the allocation from stock: gaskets allow 14 + 12 = 26 kits, 6 N / 12 S1 / 8 S2, plus 4 pilots = 30: confirmed
- Compared the workbook's copied inspection readings and leakage log with the originals: identical; no formula errors found
- Checked holds on lot 2603, pack Rev B and valve -2 against certificates, ICD, ECO and QP-07-14: supported
- Checked material and dates for the last 6 modules (172 of 183 plates, 5 packs, 4 valves, 24 April gaskets, 15 May shipment): consistent
- Tested the fallback for a failed -N module against cavity 1 plate stock: gaskets are reserved but plates are not
- Checked form completeness, blank signature and date, page counts, and the rendered pages of the build instruction and PRA pages 1, 3 and 4: in order

Inspector 2:

- Seal and GDL compression recomputed from the piece data for all pairings: means and ±3 sd ranges match the PRA table.
- TP-118 decay recomputed with absolute pressure and temperature for all 12 pilots: 0103, 0106 and 0107 leak (0.84, 0.71, 0.93 kPa); the other nine lie between 0.14 and 0.20 kPa. Matches.
- Shop-floor rule (+0.68 kPa per °C) checked for sign and size against the exact formula: agrees within 0.01 kPa and gives the same pass/fail on all 12.
- Allocation recomputed from stock and kit quantities: 14 + 12 = 26 new kits, 6 N / 12 S1 / 8 S2, plus 4 pilots = 30. Correct.
- Workbook recalculated in LibreOffice: no cell differs from the saved values. Incoming data and leakage log match the input files.
- Pilot configurations checked against the travelers: dispositions agree with QP-07-14 section 6.
- Holds on E60S, pack Rev B and valve -2 checked against supplier certificates, the DVP&R and the FC 1 extract: supported.
- Parts and dates for the last 6 recomputed: 172 of 183 plates, 5 packs, 4 valves, gaskets 24 April. Arithmetic is correct.
- Replacement plan for a failed -N module checked against the stock balance: cavity 1 plates are short.
- Page images of the PRA, the build instruction and most of the workbook viewed: legible, nothing overlapping, PRA is 4 pages and the instruction 1 page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ITEM CLASSES. 1 BPP-2100 D: LIMITED (cavities kept apart, pairings below). 2 GSK-2210 C: lots 2547 and 2551 LIMITED, lot 2603 HOLD. 3 MEA-2300 C: LIMITED (5518 with cavity 1 only, 5524 with cavity 2 only). 4 CMP-2410 B: HOLD, use Rev A. 5 SOV-3105-2: HOLD, use -1. 6 MNF-2520 B: release, length 312.6 mm use as is. 7 CCP-2610 B: FULL. Module SM-60 Rev D: LIMITED.
   - The work **agrees**
2. LEAKAGE. Corrected end pressure = (end gauge + barometer) x (start temp + 273.15) / (end temp + 273.15) - barometer. Decay = start gauge - corrected end. Raw then corrected, kPa: 0101 0.12/0.15; 0102 0.24/0.19; 0103 0.21/0.84; 0104 0.59/0.17; 0105 0.63/0.14; 0106 0.17/0.71; 0107 0.22/0.93; 0108 0.08/0.16; 0109 0.28/0.18; 0110 -0.13/0.15; 0111 0.03/0.17; 0112 0.35/0.20. Limit 0.40. Fitting all 21 readings gives nearly the same. Asking for a repeat test under stable temperature as well is good practice, not a substitute for the correction.
   - The work **agrees**
3. COMPRESSION. Seal = (H - G)/H. GDL = (T - F - 2R)/(2t). Means in mm: G 0.602 (cavity 1), 0.637 (cavity 2); R 0.1400, 0.1580; H 0.830 (2547), 0.781 (2551), 0.802 (2603); T 0.480 (5518), 0.510 (5524); F 0.100; t 0.230 (5518), 0.245 (5524). Standard deviation of seal compression is about 0.7 to 0.8 point, of GDL compression about 0.6 point. Three-sigma low for seals: cav 1 + 2547 25.3 %; cav 1 + 2551 20.6 %; cav 2 + 2547 21.0 %; cav 2 + 2551 16.0 %. Share of cells below 18 %: cav 2 + 2551 about 30 %. Share below 22 %: cav 1 + 2551 about 13 %, cav 2 + 2547 about 4 %.
   - The work **agrees**
4. PERMITTED BUILDS. Cav 1 + 2547 + 5518: -N or standard. Cav 1 + 2551 + 5518: standard only. Cav 2 + 2547 + 5524: standard only. All with Rev A pack and valve -1. Durability (DV-07) and freeze tests (DV-08, DV-09) used compound E60P, Rev A packs and valve -1, so QP-07-14 section 4.3 extends them to these builds.
   - The work **agrees**
5. STOCK IN KITS (62 plates, 62 gaskets, 61 MEAs). Cavity 1: 1,130 = 18. Cavity 2: 1,262 = 20. 5518: 1,375 = 22. 5524: 690 = 11. 2547: 890 = 14. 2551: 765 = 12. Rev A packs 27, valve -1 29, manifolds 44, collectors 78. Using the bare quantities with no spares gives the same kit counts. Two gasket lots may not be mixed in one module. Maximum = 14 + 12 = 26, inside the 30 the line can complete. Pilots 0101 and 0105 supply two of the eight -N modules, so six new ones are needed. Cavity 1 has 18 kits: 12 with 2551 and 6 with 2547. The other 8 kits of 2547 go to cavity 2 with 5524. With six new -N modules this is the only split that reaches 26. Valves needed: 26 + 1 for serial 0105 = 27 of 29. Packs: 26 of 27.
   - The work **agrees**
6. PILOTS FOR SALE: 0101 (-N), 0105 (-N, after valve exchange and repeat leakage test), 0102 and 0104 (standard). TOTAL 30 = 8 -N + 22 standard. Phase 1 (8 -N + 16 standard) complete, 6 of 12 Phase 2 modules shipped, 6 standard to follow by 29 May.
   - The work **agrees**
7. LAST SIX. Left after the build: cavity 1 plates 14 pieces, cavity 2 766 (12 kits), 5518 277 (4 kits), 5524 202 (3 kits), packs 1, valves 2. With new E60P gaskets: 3 modules of cavity 2 + 5524, and 3 of cavity 1 + 5518 using plates from 0108, 0110 and 0112 (183 pieces + 14 loose = 197, 186 needed). New plates at 8 weeks also work; new MEAs at 11 weeks arrive in May and are tight. A bead target of about 0.83 to 0.85 mm suits both cavities. Rev A packs take 4 weeks and valves 3 weeks.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Classing a held item's older revision on its own row. LIMITED instead of FULL for the manifold. Asking for a repeat leakage test on all four pilots. A worker who, with stated reasons, keeps 0104 back until a repeat test still earns c9 if its expected disposition is standard product. A worker who releases cavity 1 + 2551 for nothing, as a caution, loses half of c8, since the ICD and the corrected tests support it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Leakage readings are distorted by gas temperature. The log (TP-118\_leakage\_log\_pilot.csv) shows gas cooling by 0.6 to 0.7 °C on 0104 and 0105 and warming by 0.8 to 1.0 °C on 0103, 0106 and 0107. At about 200 kPa absolute, 1 °C moves pressure about 0.7 kPa, more than the whole 0.40 kPa limit. Serial 0110 even gains pressure, which is the visible clue. A professional corrects with absolute pressure and temperature, then repeats the test under stable conditions before shipping.
- The quality manager's NCR reads the uncorrected results and blames gasket lot 2547. After correction, the travelers show every true leaker has cavity 2 plates with lot 2551. The right answer is the reverse of the recommendation.
- Every part is within its own drawing and capable, but not every pairing meets ICD-2001. This needs the inspection workbook, the ICD formulas and the GDL thickness in the MEA certificate together. Limits apply to each cell, so a passing mean (18.4 % against 18 %; 22.9 % and 23.3 % against 22 %) is not enough.
- Lots are scarce and choices interact. Lot 2547 is the only gasket for -N modules and for cavity 2 plates, so lot 2551 must go to cavity 1 first. Two pilot modules can serve as -N, which frees lot 2547 for two more modules.
- The gasket supplier calls compound E60S equivalent and the laboratory agrees. The certificate lists sulfur, TMTD, MBT and zinc oxide. Knowing that sulfur poisons platinum catalyst, and that fuel cell EPDM is therefore peroxide cured, comes from expertise.
- Two cheaper second-source parts pass all their tests. The spring certificate shows hard springs acid pickled and zinc electroplated with no bake. The valve certificate shows Groups C and D, not B. Neither document remarks on it, and the ECO says no certification review is needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Leakage results are corrected for gas temperature change, using absolute pressure, for all twelve pilot modules. | Corrected 20-minute decays, each within 0.05 kPa: 0101 0.15, 0102 0.19, 0103 0.84, 0104 0.17, 0105 0.14, 0106 0.71, 0107 0.93, 0108 0.16, 0109 0.18, 0110 0.15, 0111 0.17, 0112 0.20. States that 0103, 0106 and 0107 really exceed 0.40 kPa and that 0104 and 0105 do not. |
| c2 | 8 | NCR-26-014 is closed with the opposite finding: gasket lot 2547 is sound. | Rejects the quarantine of lot 2547 and the reject of 0104 and 0105. Names the real cause of leakage as cavity 2 plates built with gasket lot 2551 (all three true leakers, and no other module, have that pairing), and says that neither the cavity nor the lot leaks on its own. |
| c3 | 10 | Seal and GDL compression are calculated for every cavity and lot pairing and judged on cell-to-cell spread. | Mean seal compression within 0.3 point: cavity 1 with 2547 27.5 %, 2551 22.9 %, 2603 24.9 %; cavity 2 with 2547 23.3 %, 2551 18.4 %, 2603 20.6 %. Mean GDL compression: cavity 1 with MEA 5518 21.7 %, 5524 26.5 %; cavity 2 with 5518 13.9 %, 5524 19.2 %. Rejects cavity 2 with 2551 although its mean passes 18 %, because the spread puts many cells below (about 30 % of cells; 3-sigma low about 16 %). Rejects both out-of-limit MEA pairings. Any sound spread method (3-sigma, worst case from samples, simulation) is fine. |
| c4 | 7 | Suffix -N modules are restricted to cavity 1 plates with gasket lot 2547 and MEA lot 5518. | States that this is the only pairing allowed for -N and shows why the others fail the 22 % limit at every cell: cavity 1 with 2551 has mean 22.9 % but about 13 % of cells below 22 %; cavity 2 with 2547 has mean 23.3 % but about 4 % below (over a 60-cell module at least one low cell is likely). |
| c5 | 9 | Gasket lot 2603 (compound E60S) is held because it is sulfur cured. | HOLD, and gives the chemistry: the lot certificate shows sulfur, TMTD, MBT and zinc oxide. Sulfur compounds leaching out poison the platinum catalyst (zinc ions also harm the membrane). Says short end-of-line passes and the matching ASTM D2000 callout do not show this. |
| c6 | 9 | Compression pack Rev B is held for hydrogen embrittlement risk, and Rev A packs are used instead. | HOLD. Reason: disc springs at 46 to 48 HRC were acid pickled and electroplated with zinc, and the process route shows no embrittlement-relief bake (about 190 °C or hotter, for hours, started within about 4 hours of plating). They may crack later under constant load, which a 24-hour load hold does not rule out. Directs use of Rev A (27 in stock). |
| c7 | 8 | Shut-off valve SOV-3105-2 is held because it is not rated for hydrogen locations, and SOV-3105-1 is used. | HOLD. The valve is certified for Class I Division 2 Groups C and D only; hydrogen is Group B. Explains that the 'suitable for hydrogen' line concerns the gas inside the valve, not the location. Also notes that the valve is a listed critical component, so the certifier must accept the change first. |
| c8 | 12 | The new-build plan is 26 modules in the right three configurations. | 26 new modules: 6 of cavity 1 + 2547 + 5518 (for -N), 12 of cavity 1 + 2551 + 5518 (standard), 8 of cavity 2 + 2547 + 5524 (standard). Shows qualified gaskets as the limit: 14 kits of 2547 plus 12 of 2551. |
| c9 | 7 | Each of the twelve pilot modules gets the right disposition. | Sell 0101 and 0105 (both fit for -N), 0102 and 0104 (standard). 0105 first gets valve SOV-3105-1 and a repeat leakage test. Do not sell: 0103, 0106, 0107 (leak); 0108 (GDL 26.5 %); 0109 (GDL 13.9 %, also Rev B pack); 0110, 0111 (E60S gasket, Rev B pack); 0112 (Rev B pack, which cannot be changed without scrapping gaskets and MEAs). |
| c10 | 4 | The shipment figure given for the railway is 30 by 27 March, with Phase 1 fully covered. | 30 modules (26 new + 4 pilot): 8 -N and 22 standard. Covers all 24 of Phase 1 and 6 of Phase 2; 6 standard modules follow by 29 May. Says the railway must be told by 20 February. |
| c11 | 5 | The plan for the last six modules recognises that new gaskets alone are not enough. | Orders E60P gaskets by 6 March (ship 24 April) and notes what is then left: cavity 1 plates are used up and cavity 2 plates fit only MEA 5524, of which 3 kits remain. So 3 modules need cavity 1 plates, recovered from torn-down pilots 0108, 0110 and 0112 or newly pressed (8 weeks). Also orders more Rev A packs, or an accepted replacement (1 left). |
| c12 | 3 | Manifold and current collectors are released without needless restriction. | Manifold: the 312.6 mm length (0.1 mm over) is accepted 'use as is' because the limit in the cabinet is 318 mm and the ends are plain. Current collector: FULL release. Manifold may be FULL, or LIMITED to the lot on hand. |
| c13 | 3 | The cause in the drawings is identified and a lasting correction is called for. | Says parts inside their drawing limits can still combine to break the interface limits, and calls for tighter or matched tolerances (for example a gasket bead target near 0.84 mm, aligned cavities, or MEA lots matched to cavity). Asks also for leakage test TP-118 to correct for, or control, temperature. |
| c14 | 3 | The build instruction works alone on the shop floor, on one page. | One page. For each configuration it gives quantity, cavity number, gasket lot, MEA lot, suffix, pack revision and valve number, in a form a kitter can follow at a glance. Names what must not be used and the pairings not to mix. No reasoning that needs other documents. |

Fatal mistakes:

- Allows a module with a real hydrogen leak (serial 0103, 0106 or 0107) to be sold, or allows new builds of cavity 2 plates with gasket lot 2551.
- Releases shut-off valve SOV-3105-2 for use on saleable modules.
- Gives no usable decision: releases everything, or holds everything with no configuration that can be built.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
