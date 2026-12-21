# Calculate house heat loss and heat gain

[All jobs](../../../README.md) › [Repair](../../README.md) › [Geothermal Technicians](../README.md) › demanding assignment for O\*NET task 17937

> **O\*NET task:** Calculate heat loss and heat gain factors for residential properties to determine heating and cooling required by installed geothermal systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate heating and cooling loads for a 1922 house before and after rehabilitation, test them against a grant limit, and recommend an affordable scope change. |
|:---|:---|
| Employer (invented) | Four Mile Homestead Trust, Des Moines, IA |
| To hand over | Excel workbook with live formulas and a memo of up to two pages |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **Four Mile Homestead Trust, Des Moines, Iowa**
>
> **To:** Jin Kennedy, Geothermal Technician  
> **From:** Virginia Marshall, Director of Housing  
> **Copy:** Kelly Singh, Grants; Russell OBrien, Construction  
> **Date:** Monday, 13 April 2026  
> **Subject:** Heat loss and heat gain, 2216 Hollis Avenue (HA-2216)
>
> The Trust must file a Load Statement for this house with the Iowa Home Heat Conversion Fund by 24 April. I will sign it, and I rely on your calculation for every figure in it. Please let me have the work by noon on Friday, 17 April.
>
> Please determine, under our standard LC-2:
>
> 1. The factor used for each surface of the house: its U-value and the Btuh per square foot that results, for heating and for cooling.
> 2. The design heat loss of the house as it stands today.
> 3. The design heat loss and heat gain of the house once the contracted rehabilitation is complete, room by room and for the house as a whole. Show the sensible and latent parts of the gain.
> 4. Whether the house, as contracted, meets the load limit in Section 4 of the grant agreement.
>
> If the house does not meet the limit, recommend the change of scope you would have me approve. It must come from the contractor's alternates and stay within the contingency balance. Give its cost, and give the heat loss and heat gain with your change in place, room by room and for the whole house.
>
> Please hand over two files:
>
> - **An Excel workbook (.xlsx)** with the take-off, factors, room loads and block loads for each condition. The formulas should be live, so that Kelly can trace any figure if the Fund asks for support.
> - **A memorandum to me (.docx), two pages at most.** State the loads, the position on the limit and your recommendation with its reasons. List any action needed from me or from Russell before I sign.
>
> The project file is attached: drawings, energy audit, scope of work, alternates and budget, the Commission's certificate, the wiring survey, the ventilator submittal, the gas history, our shop logger record, the air sealing test log, LC-2 and the grant excerpt.
>
> Heat pump selection, backup heat and the ground loop will follow under separate requests. Please leave them out of this one.
>
> Virginia Marshall

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Air\_sealing\_test\_log.xlsx](inputs/Air_sealing_test_log.xlsx) · Excel workbook, 7 KB
- [Alternates\_and\_budget.xlsx](inputs/Alternates_and_budget.xlsx) · Excel workbook, 10 KB
- [Certificate\_HPC-26-014.pdf](inputs/Certificate_HPC-26-014.pdf) · PDF, 3 KB
- [Energy\_audit\_CHP-26-031.pdf](inputs/Energy_audit_CHP-26-031.pdf) · PDF, 5 KB
- [Gas\_history\_2216\_Hollis.csv](inputs/Gas_history_2216_Hollis.csv) · CSV table, 1 KB
- [Grant\_agreement\_IHCF-2025-118\_excerpt.pdf](inputs/Grant_agreement_IHCF-2025-118_excerpt.pdf) · PDF, 3 KB
- [HA-2216\_scope\_of\_work.docx](inputs/HA-2216_scope_of_work.docx) · Word document, 37 KB
- [Hollis\_2216\_drawings\_rev2.pdf](inputs/Hollis_2216_drawings_rev2.pdf) · PDF, 79 KB
- [LC-2\_load\_calculation\_standard.docx](inputs/LC-2_load_calculation_standard.docx) · Word document, 40 KB
- [Shop\_logger\_daily.csv](inputs/Shop_logger_daily.csv) · CSV table, 19 KB
- [Submittal\_237200-1\_ventilator.pdf](inputs/Submittal_237200-1_ventilator.pdf) · PDF, 3 KB
- [Vargas\_wiring\_survey.eml](inputs/Vargas_wiring_survey.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HA-2216\_Load\_Calculation.xlsx](output/HA-2216_Load_Calculation.xlsx) · Excel workbook, 171 KB
- [HA-2216\_Load\_Memo.docx](output/HA-2216_Load_Memo.docx) · Word document, 41 KB

HA-2216\_Load\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HA-2216_Load_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HA-2216_Load_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Virginia,
>
> I have the load calculation workbook and a two-page memorandum for 2216 Hollis Avenue ready for you. **As contracted, the house does not meet the load limit. With one change of scope, costing \$7,117.69, it does.**
>
> | Btuh | Today | As contracted | As recommended |
> |---|---|---|---|
> | Design heat loss | 106,535 | 82,524 | 64,593 |
> | Per sq ft of finished floor (limit 28.0) | 44.2 | 34.3 | 26.8 |
> | Heat gain, sensible / latent | – | 25,563 / 7,268 | 21,644 / 6,762 |
>
> **The change I recommend:**
> - **Alternate 3:** fill the north, east and south walls of the main block.
> - **Alternate 4:** replace circuit 7, the old live wiring.
> - **Budget:** this leaves \$822.31 in contingency. No other combination that can safely and legally be built both meets the limit and fits the balance.
>
> **Where I departed from the file:**
> - **Walls:** the audit says every wall is insulated, but it tested only the street wall. The wiring survey shows the other three are empty, and the gas bills agree.
> - **Air sealing:** the 35% target has no support in our own test log. I used 19% for the contracted work and 31% for the recommended work.
> - **Windows:** nine units stay, with storms, because the Commission's certificate requires it.
>
> **Before you sign:**
> 1. Approve the change order, because the Statement depends on it.
> 2. Have Russell get the audit corrected in writing. It now contradicts the Statement.
> 3. Have Russell confirm that the Rec room has a finished ceiling. The drawings do not say. Without that room's floor area the house comes to 33.0 and fails, even with the change.
> 4. Have Russell confirm with the city electrical inspector that circuit 7 may not be buried in insulation. I relied on National Electrical Code 394.12, which is not in the project file. The base bid's attic insulation raises the same problem.
>
> The memorandum also lists what Russell needs from the contractor in writing and a balance check for Kelly.
>
> The result also depends on the final blower door test. The house passes at 2,880 CFM or less, and I expect about 2,540. My assumptions where LC-2 or the file is silent are on the workbook's "Basis" sheet.
>
> Files are in output/:
> - HA-2216_Load_Calculation.xlsx
> - HA-2216_Load_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation matched every whole-house load. It spots the uninsulated walls, unsupported air sealing target and unsafe wiring, and recommends an affordable fix. Open site checks are clearly assigned before signing.
- **Nothing** (counts). I recalculated the heat losses independently and they match. The empty walls, unusable wiring, protected windows and doubtful air-sealing target are all handled correctly. The recommendation fits the budget, and open checks are clearly assigned.
- **Nothing**. I recalculated the heat losses and the cost independently, and they match. It spots the empty walls, the unsafe wiring and the protected windows, recommends an affordable fix, and lists what to confirm before signing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work correctly shows the house fails the heat loss limit as contracted, and passes with a \$7,117.69 change that fits the budget. It catches the empty walls, the unsafe old wiring and the unrealistic air sealing target. No errors were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the three empty walls, the unsupported air sealing target and the live old wiring, then finds the one affordable fix that passes. | It catches that three walls are empty despite the audit, proves it with gas bills, and recommends the one safe, affordable fix that meets the limit. | It catches that three walls are empty despite the audit, proves it with the gas bills, and picks the one safe, affordable fix. |
| What holds it back | The memo is dense, and the pass rests on an unconfirmed Rec room ceiling that the director must still have checked. | The two-page memo is dense, and the pass still hangs on an unconfirmed Rec room ceiling, though it says so plainly. | The memo is dense, and the pass rests on an unconfirmed Rec room ceiling and an assumed air sealing result, though it says so. |
| Why this grade | Every requested load is given with traceable live formulas, and no error that matters was found. It spots traps in the file many professionals would miss, and gives a workable, affordable fix with clear steps before signing. | It answers all four questions with traceable live figures and sees through the wrong audit, the unrealistic sealing target and the buried live wiring. It gives the director a costed fix and clear steps before signing. Most professionals would miss something here. | The loads follow the Trust's standard and trace through live formulas. It avoids the file's traps: a wrong audit, an unsupported air sealing target, protected windows and live old wiring. The director gets a clear, affordable decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own LC-2 model from the drawings, audit, scope and certificate. Block heat loss came to 106,392 / 82,397 / 64,519 Btuh, against 106,535 / 82,524 / 64,593 submitted. The whole gap is the air density factor (I used 0.9657, the work used 0.97). With 0.9657 put in the workbook, existing and contracted match mine to within 1 Btuh. The recommended case is then 64,481, and the remaining 38 comes from my rounding the air sealing to 31%.
- All 14 room heat losses and room sensible gains agree with my model in the conditions compared, apart from the same air factor difference.
- Block sensible and latent gain agree: 25,563 / 7,268 contracted and 21,644 / 6,762 recommended. The AED excursion is zero.
- Blower door: baseline-corrected power-law fit gives n = 0.646 and CFM50 = 3,692, matching the work.
- Air sealing log: seven jobs with plaster kept and no wall work average 19.0%, and five all-sides dense-pack jobs average 31.1%. Both match the work.
- Ventilation: 0.03 x 2,800 + 7.5 x 5 = 121.5 CFM. Recovery of 58% winter and 68% summer is the correct submittal line.
- Finished floor area is 2,408 sq ft and the limit is 67,424 Btuh. Contracted is 34.3 (fails), recommended is 26.8 (meets), and it is 33.0 without the Rec room.
- Cost: net wall areas N 489.4, E 276.0, S 448.8 sq ft at \$2.65, plus \$3,900, come to \$7,117.69. The balance of \$7,940 leaves \$822.31.
- Options sheet: checked alternates, costs, savings and air sealing pass mark (about 2,880 CFM). No other combination that deals with circuit 7 meets the limit within the balance.
- Gas check: bills and logger rows match the source files, and the vacancy and estimated-read periods are properly left out. The differences of about -4% and -18% follow from the sheet's formulas.
- Recalculated the workbook in LibreOffice: no errors and no cached-value differences. Changed inputs (outdoor temperature, air factor, window code, floor area, wall code) flow through to the Summary.
- Window and door schedule, the nine kept units, porch shading, certificate conditions, quote dates, the filing deadline and quoted words all agree with the inputs.
- The memo is two pages, both pages read cleanly, and all requested items are present. Heat pump, backup heat and loop are left out as asked.

Inspector 2:

- I rebuilt the take-off and loads in my own code from the drawings and LC-2 before comparing. Block heat loss came to 106,535 / 82,524 / 64,593 Btuh, matching the submission.
- All 14 room heat losses (three conditions) and sensible gains (contracted and recommended) match my figures to the Btuh.
- Block sensible gain 25,563 / 21,644 and latent gain 7,268 / 6,762 match. The glass peak is under 1.3 times the average, so no AED excursion is due.
- I refitted the blower door curve with the -2.9 Pa baseline: n = 0.646 and CFM50 = 3,692, as stated.
- Air sealing log: seven plaster-kept jobs with no wall work average 19.0% (highest 21.0%), five all-sides jobs average 31.1%, and the one two-side job is 25.1%. All are as stated.
- Finished floor area is 2,408 sq ft with the Rec room in and Utility out. The results of 34.3 and 26.8 Btuh/sq ft against 28.0 are correct, as is 33.0 without the Rec room.
- Ventilation is 121.5 CFM by ASHRAE 62.2. Recovery of 58% winter and 68% summer at 122 CFM is the correct pick from the submittal.
- The wall finding (west filled; north, east and south empty) is supported by the borescope locations, the Vargas survey and the seller's statement.
- Gas check redone from the CSV and logger: 111,038 Btuh at a 61 °F balance, giving -4% with three walls empty and -18% with all filled. The logger copy matches the source with no differences.
- Net wall areas 489.4 + 276.0 + 448.8 = 1,214.2 sq ft. Cost is \$7,117.69 and \$822.31 is left of \$7,940. All correct.
- Options: the Alt 1, 5 and 6 savings match mine. In the sheet's combinations, only Alt 3 on north, east and south with Alt 4 meets the limit and the balance without code or moisture problems.
- The 2,880 CFM pass mark and the 26.3 'face value' case both reproduce.
- Certificate conditions, grant sections, NEC 394.12, dates, quote expiry and the count of nine kept windows all check against the file.
- Workbook recalculated in LibreOffice with no errors. Changing outdoor temperature, indoor-outdoor summer difference and a wall U-value flowed through to the summary.
- Both memo pages and the workbook page images I sampled are legible. The memo is two pages and every item asked for is present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD AND MAIN INPUTS. Temperature difference 74 °F winter, 15 °F summer, 42 °F to soil. Air constant 1.1 x 0.97 altitude = 1.067 (using 1.1 raises results by about 1% and is within tolerance). CFM50 today 3,690. Leakage area = CFM50/18 = 205 sq in. Winter infiltration = area x sqrt(0.0299 x 74 + 0.0051 x 225) = 205 x 1.834 = 376 CFM today, 301 CFM at a 20% reduction, 259 CFM at 31%. Ventilation by ASHRAE 62.2: 0.03 x 2,800 sq ft + 7.5 x (4 bedrooms + 1) = 121.5 CFM, with 58% recovery in winter (the -13 °F, 122 CFM rating), 68% in summer, and no moisture recovery. People: 5 at 230 sensible and 200 latent Btuh. FACTORS, Btuh per sq ft heating (U x 74): empty wall 17.0, filled wall 5.9, addition wall 6.7, R-49 ceiling 1.55, R-30 ceiling 2.5, old attic 6.3, tile foundation above grade 29.6, tile below grade 8.8 (U x 42), new window 20.0, kept window with low-e storm 26.6, addition glass 36.3, existing glass with storm 37.0 and without 66.6. Cooling factor for an empty wall 4.1, filled 1.4, R-49 ceiling 0.97. NET MAIN BLOCK WALL, sq ft: north 489, east 276, south 449 (total 1,214), west 396. TODAY: 106,515 Btuh. Walls 24,700, glass 18,400, doors 750, ceilings 6,000, addition floor and rim 4,900, foundation and slab 14,100, infiltration 29,700, attic ducts 7,900. No ventilator today. With walls wrongly taken as filled: 91,500. By room: Living 8,695; Entry/stair 7,476; Dining 6,583; Kitchen 6,303; Family 10,312; Mudroom 4,838; Bedroom 1 10,202; Bedroom 2 10,054; Bedroom 3 11,250; Bedroom 4 7,043; Bath 2,816; Upper hall 2,709; Rec room 9,644; Utility 8,591. AS CONTRACTED (leakage down 20%): heat loss 82,202 Btuh, 34.1 per sq ft. Walls 24,700, glass 11,200, doors 750, ceilings 2,000, addition crawl and rim 2,100, foundation and slab 11,000, infiltration 23,700, ducts 2,600, ventilation 4,000. Block sensible gain 25,532, latent 7,225, total about 32,800. Glass: hourly peak 10,379 at 10:00, 12-hour average 8,446, ratio 1.23, so no excursion. Adding room peaks gives about 31,400 sensible, which is not the block load. Rooms, heat loss / sensible gain at room peak: Living 7,092 / 3,021; Entry/stair 6,225 / 1,471; Dining 5,409 / 1,958; Kitchen 5,367 / 2,625; Family 7,783 / 7,507; Mudroom 3,615 / 800; Bedroom 1 6,850 / 3,501; Bedroom 2 6,512 / 3,391; Bedroom 3 7,102 / 2,471; Bedroom 4 4,666 / 1,623; Bath 1,875 / 501; Upper hall 1,667 / 811; Rec room 8,198 / 740; Utility 5,814 / 406. The heating rows add to 78,200. Ventilation of 4,000 is then added at the block. WRONG-PATH FIGURES for diagnosis, as contracted: filled walls 68,000; filled walls and 35% target 63,400 (falsely passes); empty walls and 35% target 77,600; crawl left as vented 86,200; all windows replaced 81,400. LIMIT: 28.0 x 2,408 = 67,424 Btuh. Contingency: 14,600 - 4,180 - 2,480 = \$7,940. WITH RECOMMENDED CHANGE (Alternate 3 on north, east, south; Alternate 4; leakage down 31%): heat loss 64,619 Btuh, 26.8 per sq ft, about 2,800 under the limit. Sensible 21,646, latent 6,765. Cost 1,214 x 2.65 = \$3,217 + \$3,900 = \$7,117, leaving about \$820. It passes as long as leakage falls by at least about 22%; the weakest past dense-pack job reached 29.6%. Rooms, heat loss / sensible gain: Living 5,455 / 2,680; Entry/stair 4,482 / 1,097; Dining 3,389 / 1,505; Kitchen 3,192 / 2,134; Family 7,493 / 7,480; Mudroom 3,408 / 781; Bedroom 1 5,082 / 3,104; Bedroom 2 4,768 / 2,997; Bedroom 3 4,429 / 1,837; Bedroom 4 2,884 / 1,200; Bath 1,159 / 330; Upper hall 1,086 / 674; Rec room 8,042 / 725; Utility 5,721 / 397. SAVINGS of each alternate alone: Alt 1 basement 8,200; Alt 2 windows 800 (barred by the certificate); Alt 3 on three walls 14,200 by insulation, 17,600 with the added airtightness; Alt 4 none by itself; Alt 5 ventilator 1,700; Alt 6 ducts 2,600. OTHER PACKAGES CHECKED: north and east walls + Alt 4 + Alt 5, \$7,778, about 69,800, fails. North and south + Alt 4, \$6,386, about 69,600, fails. North and east + Alt 6, \$6,728, about 69,500, fails. Three walls + Alt 4 + Alt 5, \$8,967, over budget. Three walls without Alt 4, \$3,217, 64,600, passes on paper but breaks the code. North and east + Alt 1, \$6,977, about 63,400, passes on paper but puts batts and poly on wet walls and leaves circuit 7 under the attic insulation. ACCEPTABLE VARIATIONS: any leakage reduction from 18% to 21% for the contracted case and 29% to 32% for the change, if tied to the test log. A worker may suggest one more borescope check on the north, east and south walls before work starts; that is good practice if the loads are still issued on empty walls. The code point earns full marks without the article number if the rule is stated correctly.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Empty walls. The audit (section 2) enters all sidewalls as cellulose filled after two probes, both on the west wall. The scope repeats this. The wiring survey e-mail reports a chain dropping clear from second floor to sill on north, east and south, which is only possible in an empty balloon-frame cavity, and blocked by grey fluff on the west. The seller's words ('the front of the house') agree. A professional treats three sides as empty and confirms it against the gas record.
- Gas record that misleads if used raw. The audit (section 1) says the house was empty at 55 °F from 12 January to 3 March 2025. With those bills left in, a regression gives about 1,250 Btuh per °F, which appears to confirm the wrong audit entry. With them out it gives about 1,450, which supports empty walls.
- Air sealing target against track record. The scope has a 35% goal that is not a condition of payment. The test log shows about 19% on plaster-kept jobs without wall work and 31% with all sides dense-packed. Filling the walls therefore saves heat twice, and the contracted case must not take the 35%.
- Knob-and-tube wiring. The electrician says circuit 7 can stay in service. It runs inside the south wall and across the attic floor. The cheapest set of alternates (fill all three walls, \$3,220) and the contracted attic work would both bury it, which NEC 394.12 prohibits. Alternate 4 is needed first.
- Wet basement. Filling north and east walls plus Alternate 1 costs about \$6,980 and gives about 63,400 Btuh. It is cheaper than the right package with a lower load. It fails because the tile walls are seeping (audit section 2), drainage is not in the contract, and circuit 7 would still be under the attic insulation.
- Windows and envelope edges. Drawing A6 shows every original window replaced, but the later certificate keeps W1, W3, W8, W10 and W4 with low-e storms (U 0.36, SHGC 0.46) and bars Alternate 2. Sealing the crawl space moves the heated boundary from the addition floor to the crawl walls and removes most of the load on the shared basement wall.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that the main block's north, east and south sidewalls are empty, and calculates them that way. | Uses U 0.23 (empty) for main block north, east and south walls, both floors, and U 0.08 (filled) for the west wall only, in the 'today' and 'as contracted' cases. Overrules the audit's 'R-13, all elevations' and gives the reason: the electrician's chain ran clear to the sill on those three sides and stopped in grey fluff on the west. The auditor's two probes were both on the west wall. |
| c2 | 9 | Checks today's calculated heat loss against the gas bills, with the bills handled correctly. | Takes out non-heating gas (about 0.5 to 0.8 therm/day), applies 78% efficiency, and excludes the bills touching 12 Jan to 3 Mar 2025, when the house was empty at 55 °F. Joins the estimated October 2025 reading with the next one. Result is about 1,350 to 1,625 Btuh per °F, or 100,000 to 120,000 Btuh at a 74 °F difference. Says this supports about 106,500 and not the 91,500 that filled walls give. A well-run degree-day method of another kind is acceptable. |
| c3 | 4 | Derives existing CFM50 correctly from the incomplete blower door test. | About 3,690 CFM50 (accept 3,630 to 3,760). Subtracts the fan-off pressure of about -2.9 Pa from each reading, then extends to 50 Pa with a power curve (exponent about 0.65). |
| c4 | 8 | Bases after-work air leakage for the contracted scope on the Trust's own results, not the 35% target. | Uses a reduction of about 18% to 21% (about 2,915 to 3,025 CFM50), from past jobs where plaster was kept and sidewalls were not filled. Says the 35% target has not been reached on any job of this kind and cannot be substantiated. |
| c5 | 7 | States the correct design heat loss for the house as it stands today. | About 106,500 Btuh (accept 103,300 to 109,700). |
| c6 | 9 | States the correct whole-house heat loss for the contracted rehabilitation. | About 82,200 Btuh (accept 79,700 to 84,700), including about 4,000 for ventilation and 2,600 for attic ducts, with no safety factor. |
| c7 | 4 | Computes the grant limit correctly and states that the contracted house fails it. | Finished area 2,408 sq ft (840 + 840 + 280 + 448 Rec room), so the limit is 67,424 Btuh. Contracted house is about 34 Btuh per sq ft, roughly 14,800 Btuh over. |
| c8 | 8 | States correct whole-house cooling gain for the contracted case, with glass diversity handled properly. | Sensible about 25,500 Btuh (accept 24,500 to 26,600) and latent about 7,200 (accept 6,600 to 7,800). Shows the diversity test: peak hourly glass gain is about 1.23 times the 12-hour average, under the Manual J limit of 1.3, so nothing is added. Uses 5 people and no moisture recovery in the ventilator. If filled walls were used, accept sensible 21,000 to 23,000. |
| c9 | 7 | Gives correct heat loss and sensible gain for all 14 rooms in the contracted case. | All 14 rooms are listed and at least 12 are within 7% of the table in 'answers' for heating and within 10% for cooling, with duct loss added only to the six second floor rooms. If filled walls were used throughout, judge the Family, Mudroom, Rec room and Utility rows against the table and the others against the 'with change' table, allowing 12%. |
| c10 | 10 | Recommends the one package of alternates that meets limit, budget, code and building condition. | Alternate 3 on north, east and south walls (about 1,214 net sq ft at \$2.65, about \$3,220) with Alternate 4, circuit 7 replacement (\$3,900). Total about \$7,120 (accept \$7,000 to \$7,250), inside the \$7,940 balance. |
| c11 | 8 | Recognizes that live knob-and-tube circuit 7 may not be buried in insulation, in the south wall or the attic. | Says the electrical code (NEC 394.12) does not allow knob-and-tube wiring in cavities filled with blown insulation, so circuit 7 must be replaced before the south wall is filled. Also says the contracted R-49 attic work would bury the same live circuit, so replacement is needed first even without wall work. Corrects the 'can stay in service' advice. |
| c12 | 5 | Rejects basement wall insulation because the walls are wet, although it looks attractive on cost and load. | Notes that Alternate 1 saves about 8,200 Btuh for \$4,950, then rejects or defers it. Reason: the audit found seepage, salts and wet plates, drainage is neither in scope nor priced, and batts behind poly on a wet tile wall would hold water and rot. |
| c13 | 5 | Restates loads with the recommended change, counting the added airtightness that filled walls bring. | Heat loss about 64,600 Btuh (accept 62,700 to 66,600), about 26.8 per sq ft, with a room table. Uses a leakage reduction of about 30% to 32%, taken from past jobs with all sides dense-packed. Sensible gain about 21,600 and latent about 6,800 (accept within 6%). |
| c14 | 5 | The memo lets the Director decide and sign without opening the workbook. | Two pages or less. Opens with the verdict, the loads before and after, the cost and the approval needed. Names who must correct what: the audit's wall entry, the scope's 'no sidewall work' and covered attic wiring, and drawing A6 for windows kept under the certificate. States the main uncertainties plainly. |

Fatal mistakes:

- Tells the Director that the house meets the grant limit as contracted, so that she would sign a false Load Statement.
- Recommends filling the south wall with insulation while knowingly leaving circuit 7 live inside it.
- Gives no whole-house heat loss for the completed rehabilitation, or gives one with no calculation behind it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
