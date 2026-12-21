# Build the 2025 shipyard copper balance

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › demanding assignment for O\*NET task 19968

> **O\*NET task:** Conduct environmental sustainability assessments, using material flow analysis (MFA) or substance flow analysis (SFA) techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace every kilogram of copper through a Norfolk ship repair yard for 2025, draw the flows, and brief the operations head. |
|:---|:---|
| Employer (invented) | Berkley Reach Ship Repair, Inc., Norfolk, VA |
| To hand over | Excel workbook, one-page PDF flow diagram and two-page Word memo |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **35 minutes**, so 98.5% of a person's time is saved (three judges: 35 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Charlotte Montgomery, Director, Environmental and Sustainability  
> **To:** Keoni Nguyen  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** 2025 copper balance for the yard
>
> Keoni,
>
> I need the 2025 copper substance flow analysis done for the whole yard. Patricia Oliver takes it to the sustainability committee on May 21, so I want it by end of day Monday the 18th.
>
> The scope and method note is in the folder. Follow it. The shop files, lab results, product data and the 2023 screening are there too, plus an email with what the shops told me.
>
> Hand over three things:
>
> 1. An Excel workbook with the full account: every flow and stock change in kg of copper, how each was worked out, its uncertainty, the balance for each process and the reconciled values. Live formulas, so I can trace a number back.
> 2. A one-page flow diagram, PDF.
> 3. A memo to Patricia, Word, two pages at most. She runs operations and is not a chemist.
>
> The memo has to answer these:
>
> - How much copper went into the Eastern Branch from the yard in 2025? The committee was given 1,310 kg for 2023 and will ask what changed.
> - How much came off the hulls, and where does the copper in our spent grit come from?
> - What can Kwame print on recovery? His draft line is in the email. Give him a sentence he can paste.
> - If we pay for one more measurement this year, which one, and why?
>
> Give her a straight answer on each and say how sure we are. Nobody is free to chase for more data before the 18th, so work with what is there and state any assumption that matters.
>
> Charlotte

Files that came with it ([all of them as text](inputs-as-text.md)):

- [berth\_log\_2025.csv](inputs/berth_log_2025.csv) · CSV table, 5 KB
- [coating\_and\_abrasive\_product\_data.pdf](inputs/coating_and_abrasive_product_data.pdf) · PDF, 11 KB
- [copper\_screening\_2023.pdf](inputs/copper_screening_2023.pdf) · PDF, 3 KB
- [docking\_coatings\_log\_2025.xlsx](inputs/docking_coatings_log_2025.xlsx) · Excel workbook, 17 KB
- [lab\_results\_2025.csv](inputs/lab_results_2025.csv) · CSV table, 30 KB
- [rain\_gauge\_2025.csv](inputs/rain_gauge_2025.csv) · CSV table, 9 KB
- [scrap\_settlements\_2025.pdf](inputs/scrap_settlements_2025.pdf) · PDF, 10 KB
- [sfa\_scope\_and\_method\_note.docx](inputs/sfa_scope_and_method_note.docx) · Word document, 38 KB
- [shop\_notes\_email.eml](inputs/shop_notes_email.eml) · email, 3 KB
- [stores\_ledger\_2025.xlsx](inputs/stores_ledger_2025.xlsx) · Excel workbook, 23 KB
- [waste\_shipments\_2025.csv](inputs/waste_shipments_2025.csv) · CSV table, 24 KB
- [water\_air\_monitoring\_2025.xlsx](inputs/water_air_monitoring_2025.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Copper\_Flow\_Diagram\_2025.pdf](output/Copper_Flow_Diagram_2025.pdf) · PDF, 50 KB
- [Copper\_Memo\_to\_P\_Oliver.docx](output/Copper_Memo_to_P_Oliver.docx) · Word document, 39 KB
- [Copper\_SFA\_2025\_Workbook.xlsx](output/Copper_SFA_2025_Workbook.xlsx) · Excel workbook, 179 KB

Copper\_Flow\_Diagram\_2025.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Copper_Flow_Diagram_2025.pdf, page 1" width="420"></a>

Copper\_Memo\_to\_P\_Oliver.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Copper_Memo_to_P_Oliver.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Charlotte,
>
> The 2025 copper account is finished: an Excel workbook with live formulas, a one-page flow diagram, and a two-page memo to Patricia. The ± figures are one standard uncertainty.
>
> **The four answers**
>
> | Question | Answer |
> |---|---|
> | Copper into the Eastern Branch | About 100 kg ± 47. About 94 kg is hull paint releasing copper at our piers, which is calculated. About 10 kg is from our outfalls, which is measured. |
> | Copper off the hulls | About 3,050 kg ± 420, from 27 hulls |
> | Copper in the spent grit | 46% old hull paint, 41% already in the abrasive (nearly all Blackstar, which is copper slag), about 13% overspray |
> | Recovery | 76%, not 95%. Kwame's paste-in sentence is in the memo. |
> | One more measurement | How fast copper comes off hulls at the piers. It carries almost all the doubt in the river figure. |
>
> **Before May 21**
> - **The 1,310 kg for 2023 should be withdrawn.** It was whatever the 2023 calculation could not place, not a measurement. Counting the copper oxide on the paint labels as pure copper explains about 1,210 kg of it. The drop to 100 kg is a change of method, so it should not be presented as a cut.
> - **Kwame's draft line can't be used.** Kiln grit becomes cement, so its copper is not recovered. "Discharges none" to the river is also untrue.
>
> **Where it is weakest**
> - **Hull release rate:** I used 6 µg/cm²/day ± 50%, from published studies cited from memory. Someone should check the papers before the number goes outside the yard.
> - **Dry dock records:** they show 940 kg more copper going in than coming out, ± 1,480 kg. That is within the error, so it isn't evidence of a river loss, but it can't rule one out. Residue rinsed off the decks when the docks submerge has never been measured and is not in the total.
> - **Alloy copper:** I used standard grade values because the folder has no mill certificates. I also assumed the scrapped bus bar came off ships.
> - **Propeller grindings:** about 170 kg of copper has no disposal record. Kathryn may know where it goes.
>
> I added one line outside your six processes, for wear of the cooling water exchangers (1.8 kg). Where I used an uncertainty that differs from your table, it is marked with the reason.
>
> The memo is written from Keoni to Patricia, copied to you, and dated May 18.
>
> Files are in output/:
> - Copper_SFA_2025_Workbook.xlsx
> - Copper_Flow_Diagram_2025.pdf
> - Copper_Memo_to_P_Oliver.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The main answers are sound and well supported. But the memo wrongly explains the old 2023 figure, which the committee will ask about, and presents two assumptions as firmer than they are. Short corrections fix this.
  - Correct the explanation of the 2023 figure in the memo and workbook: counting copper oxide as copper explains about 300 kg of the 1,310, not 1,210. (20 minutes)
  - Say in the memo that the hull release rate is the author's midpoint between published values, and add the roughly 150 kg river total at the higher one. (10 minutes)
  - Tell readers that the 97 percent off-ships claim assumes the scrapped bus bar came from ships, or remove the claim before a customer hears it. (5 minutes)
- **35 minutes** (counts). The main answers, diagram and workbook are sound and usable. But the memo's explanation of the old 2023 figure, which the committee will ask about, is wrong, and two statements sound firmer than the records allow.
  - Correct the claim that the oxide mistake explains 1,210 of the 2023 figure's 1,310 kg; it explains about 300. Fix the memo and the workbook's 2023 sheet. (20 minutes)
  - Say in the memo that the paint release rate is the author's midpoint between published values, and give the roughly 150 kg river total at the higher one. (10 minutes)
  - Say in the memo that counting the bus bar as ship scrap is an assumption, or soften the 97 percent claim offered for customers. (5 minutes)
- **35 minutes**. The main figures, recovery sentence and measurement advice hold up. But the memo gives the committee a wrong explanation of the 2023 figure, which they will ask about, and overstates the sources behind two other statements.
  - Correct the claim that the oxide mistake explains 1,210 of the 1,310 kg for 2023; it explains about 300. Fix the memo and the workbook's 2023 check sheet. (20 minutes)
  - Say in the memo that the hull release rate is the author's own midpoint between published values, and give the roughly 150 kg total at the higher published at-rest rate. (10 minutes)
  - Reword the line that 97 percent of recycled copper came off ships, because the records do not show where the bus bar, about a quarter of it, came from. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says counting copper oxide as pure copper explains about 1,210 of the 1,310 kg reported for 2023. It explains only about 300 kg, because the 2023 figure for paint left on hulls was 75 percent of purchases and shrinks too. *(reasoning or advice)*
2. The memo says the main river figure uses a published release rate. The rate of 6 is the author's own midpoint between published values near 4 and 8.9. The memo should say so and give the roughly 150 kg total at 8.9. *(fact or figure)*
3. The memo tells the yard it can say 97 percent of recycled copper came off ships. The records do not show where the bus bar, about 23 percent of it, came from. That is an assumption, and the memo does not flag it. *(fact or figure)*

Slips that would do no harm:

1. The spent grit table mixes adjusted totals with unadjusted shares for the two abrasives, without saying so. The job columns imply about 10.5 percent overspray, but the total beside them says 13 percent. *(fact or figure)*
2. The memo says overspray copper 'could be anywhere from 200 to 1,400 kg'. That is only the two-chances-in-three range; the true figure could well fall outside it, even near zero. *(wording)*
3. The sentence Kwame is meant to paste is split by the page break, with one line at the foot of page 1 and the rest at the top of page 2. It should sit together on one page. *(layout or craft)*
4. A workbook note says the 940 kg dry dock gap 'is not a loss to the river'. The records are too coarse to show that; as the memo says, a loss is neither shown nor ruled out. *(reasoning or advice)*

The verdict: The copper account is thorough and its main figures hold up, with clear answers on the river, grit and recovery. But the memo's explanation of the old 1,310 kg figure is wrong, and it presents two assumptions as established facts.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | A traceable, fully balanced copper account that catches nearly every trap in the records and gives plain, usable answers to all four questions. | A full, traceable copper account that avoids the traps in the records and answers all four committee questions plainly, with stated uncertainty. | A fully traceable copper account that catches the traps in the records and gives Patricia a straight, usable answer to each question. |
| What holds it back | The memo overstates how much the oxide mistake explains of the 2023 figure and presents the author's own midpoint release rate as published. | The memo wrongly tells the committee that one oxide slip explains about 1,210 of the 1,310 kg reported for 2023. | The memo overstates how much the oxide mistake explains the 2023 figure, and presents the author's midpoint release rate as a published one. |
| Why this grade | The main numbers are sound, the old river figure is rightly withdrawn and the false recovery claim is replaced. A few memo statements need correcting, but none changes the answers or advice. Most professionals would miss more. | The main figures, recovery wording and measurement advice are sound and usable, and the workbook is unusually thorough. The 2023 explanation is overstated and two assumptions need flagging, but a few edited sentences would fix that. | The main numbers hold up, the workbook traces back to the records, and the advice is sound. A few memo claims go too far and need correcting, but most professionals would miss more in these records. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Paint, abrasive and alloy purchases, issues, returns and counts rebuilt from the stores ledger and data sheets: match the workbook (10,070 kg Cu paint bought, 2,516 kg Cu in abrasive used).
- Year-end straddles checked: Anne Merritt blasting out and coating in, Willoughby blasting in and coating out, 2024 cake box as opening stock, January 2026 box as closing stock. All correct.
- Void ticket BR-25-395 excluded, Wolf Trap roll-offs added, percent solids applied to grit, sweepings and cake: correct.
- Scrap settlements re-extracted from the PDF: 31,496 kg off ships plus 924 kg turnings. Matches. Turnings close against Stores to 1 lb.
- Berth log recomputed, clipped to 2025 and using paint before and after docking: 93.5 kg at 6 ug/cm2/day. Matches.
- Rain total 46.84 in, composite-based stormwater load, net outfall 001 load and treatment plant load: formulas and values correct.
- Least-squares reconciliation solved independently: every reconciled value and uncertainty matches.
- Lab and shipment copies in the workbook compared cell by cell with inputs: no differences.
- Release rate changed to 8.9 and the workbook recalculated: river total moves live to 149 kg, so the links work.
- Diagram line widths measured: proportional at about 46.5 pt per 10,000 kg. Values match the reconciled flows.
- 2023 screening arithmetic redone with the oxide correction: remainder falls from 1,310 to about 1,007 kg, not to about 96 kg as the workbook shows.
- Memo checked for the four questions, two-page limit and paste-in sentence: all present. The sentence box splits across pages 1 and 2.

Inspector 2:

- Full recalculation in LibreOffice: no errors, and every cached value reproduced
- Rebuilt the least-squares reconciliation independently: all 46 reconciled values match, and all but one uncertainty match to 0.1 kg (F19 filter cake: 15.5 against 15.7)
- Recomputed grit, sweepings, drum and cake tonnages from the waste register: they match, with void ticket BR-25-395 excluded and cake timing handled correctly
- Checked the oxide-to-copper conversions for Seahaven, Hardline, AluGuard, Tidegard and Blackstar: correct
- Checked ledger receipts, issues, returns and counts, and the year-straddling jobs (Anne Merritt, Willoughby): correct
- Checked the pier-stay calculation (days clipped to 2025, wetted areas, 6 ug/cm2/day): 93.5 kg follows from the stated rate
- Checked stormwater scaling (46.84 in of rain), the net outfall 001 figure and the treatment plant balance: correct
- Checked the recovery rate (76%, or 84% with kiln grit) and the 97% off-ships share: the arithmetic is right, but the bus bar origin is assumed
- Re-ran the 2023 screening with only the copper oxide error corrected: the remainder is about 1,007 kg, not about 100 kg
- Compared the memo's spent-grit table with Calc\_Grit and Answers: the columns use different bases
- Flow diagram: values match the workbook, the line widths checked are to scale, and all labels are readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures are kg of elemental copper for calendar 2025. They were calculated from the supplied files.
   - The work **agrees**
2. DRY DOCKS, inputs. New antifouling used 12,670: Seahaven 640, 2,143 gal, 5,430; Hardline 210, 1,230 gal, 4,430; AluGuard, 84 gal, 47; Tidegard 88 (owner), 185 pails = 977 gal, 2,760. Copper content = gallons x density x (cuprous oxide x 0.888 + cuprous thiocyanate x 0.522 + pyrithione x 0.201). Old paint removed 3,130 (2,905 blasted, 222 water jetted); hulls without a chip take the average for their coating type. Copper in abrasive 2,516: Blackstar 747.1 short tons x 0.3675 % = 2,491; Kestrel 738.8 tons x 38 mg/kg = 25. Total in 18,310.
   - The work **agrees**
3. DRY DOCKS, outputs. Left on hulls 8,560 (area x thickness / (1604 x volume solids) = gallons in the film, times copper per gallon; about 68 % transfer raw, 73 % reconciled). Grit generated 6,070. Sweepings 1,920 (31.28 tons, 89 % solids, about 75,700 mg/kg). Waste paint 530 (6,789 lb, as-received basis, about 17 %). WTP cake 245 (the January 3, 2025 box belongs to 2024; the January 14, 2026 box belongs to 2025). WTP effluent to sewer 8.8. Air about 45 (168 lb of paint solids at about 50 % copper, plus blasting dust at about 0.5 %); accept 20 to 70. Total out 17,380. Imbalance about +930, or 5 %. Combined one-sigma about 1,520 using the scope note's classes (hull film supplies about 70 % of the variance).
   - The work **agrees**
4. RECONCILED (weighted least squares): new paint 12,610; old paint 3,040; abrasive 2,500; hulls 9,230; grit 6,160; sweepings 1,930; waste paint 530; cake 245; effluent 9; air 45. Other defensible uncertainty choices move these slightly.
   - The work **agrees**
5. GRIT. Pile A: 989.8 short tons shipped without the void, 92.5 % solids, mean 6,450 mg/kg = 5,360 shipped, + 250 government roll-offs, - 1,470 opening pile (158 cu yd x 0.7646 x 1.86 t, 93.1 % solids, 7,040 mg/kg) = 4,130. Pile B: 650.2 tons, 93.0 % solids, mean 2,930 mg/kg = 1,610 shipped, + 330 closing pile = 1,930. Check on total mass: spent grit of about 1,318 t dry against about 1,348 t of abrasive used. Sources: old paint 48 %, abrasive 41 %, overspray 11 %. TCLP results are leachate tests and must not be used. Monthly-matched or weighted averages instead of simple means are fine if inside the stated ranges.
   - The work **agrees**
6. STORES AND WASTE YARD. Net paint receipts 9,970, stock +65. Net abrasive receipts 2,230, stock -285. Alloy stock +25. Spent grit stock -1,140 (opening 1,470, closing 330). Grit shipped from the yard in 2025 including the government loads 7,210.
   - The work **agrees**
7. ALLOY. Receipts 6,430; fitted 5,410; scrap sold 32,360 (cable 9,310; bare copper 7,540; 90/10 6,920; NAB 3,540; 70/30 1,680; tin bronze 1,510; manganese bronze 1,090; valve bronze 780). Removed from ships by difference = 32,360 + 5,410 + 25 - 6,430 = 31,370. By-difference is valid here because the flow is large and has no other estimate.
   - The work **agrees**
8. RIVER. Rain 46.84 in. Runoff coefficient from percent impervious = 0.05 + 0.9 x fraction (0.90 and 0.69); simple coefficients of 0.85 to 0.95 and 0.65 to 0.75 are acceptable, as is a 0.9 factor for small storms (total 8.1). Composite means 279 and 49 ug/L: 7.5 + 1.5 = 9.0. Outfall 001: 110 million gallons, 3.2 gross, less background of 3.4 ug/L (1.4) = 1.8 net. January to March river results are below a reporting limit of 10 and should not be read as 10 or used at half of it; the later low-level results show about 3. Dock ballast, 120 million gallons, carries about 1.5 in and the same out and nets to zero. Hull leaching: 1.563 million sq m-days; 4 ug gives 63, 6.5 gives 102, 8.9 gives 139, 17 gives 266. The laid-up Cape Sable Trader alone is about 39 % of it. Best statement: about 11 from the yard's own outfalls, plus roughly 100 to 140 (range about 60 to 270) from ships at the piers, order of 100 to 150 in total. Saying the hull share comes from customers' ships and is not a permitted yard discharge is good practice, but it must still be disclosed. Some airborne overspray may land on the water; noting this as a small unmeasured extra is a plus, not required.
   - The work **agrees**
9. 2023. The 1,310 was purchases (with 45 % oxide content used as copper) minus assumed transfer and waste. Applied to 2025 purchases (3,540 gal) and 2025 grit assays, the same method gives about -6,000, which shows it cannot measure the river. Outfall 001 was 7.6 ug/L then and about 7.6 now.
   - The work **agrees**
10. RECOVERY. 32,360 / (32,360 + waste generated 8,760 + small losses) = 79 %. On waste shipped in 2025 it is 77 %. Counting kiln grit (about 3,490) gives 85 to 87 %. If new paint and alloy leaving on ships are in the denominator it is 58 %; accept this if the basis is stated. Example sentence: 'In 2025 Berkley Reach sent about 32 metric tons of copper in scrap alloy and cable to metal recyclers, about 77 percent of the copper leaving the yard as scrap or waste.'
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hull leaching at the piers. The scope note puts the water at Piers 1 to 3 inside the boundary, the berth log gives days and the vessel register gives wetted area and coating. No file mentions leaching or gives a rate. A professional knows copper antifouling releases roughly 4 to 17 micrograms per sq cm per day and that this commonly exceeds outfall loads in harbours.
- River load by difference. The 2023 report did this and the 2025 dock balance again leaves several hundred kg over. A professional sees a small flow cannot be found as the gap between flows of 10,000 kg and more, and measures it directly.
- The abrasive carries copper. The product sheet gives CuO 0.46 % for Blackstar; the ledger gives tonnage. Copper in the spent grit cannot all be put down to paint.
- Grit shipped is not grit generated. Register weights are as hauled while assays are dry. Opening and closing piles are in the email in cubic yards, and three roll-offs are missing from the register and appear only in a docking remark and the email.
- Owner-furnished paint is not in the stores ledger. It is on its own sheet in the docking log, in metric pails, with leftovers returned. It holds over a fifth of the paint copper.
- Kiln certificates of recycling. The grit is reused but its copper is lost in the cement. Goods recycling is not substance recovery, so it cannot support a copper recovery claim.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Copper discharged through the yard's own outfalls is calculated from flow and concentration. | Stormwater about 9.0 kg (accept 7.5 to 10: Outfall 002 about 7.5, Outfall 003 about 1.5), using the whole-storm composite samples, not the first-30-minute grabs (grabs give about 21 kg). Cooling water at Outfall 001 about 3.2 kg gross, 1.8 kg net of copper already in the river (accept net 1.5 to 2.1). Outfall total about 11 kg net (accept 9 to 13). WTP effluent (about 9 kg) is shown going to the sewer, not the river. |
| c2 | 12 | Copper leaching from coated hulls moored at Piers 1 to 3 is counted as a flow to the river. | The berth log is joined to the vessel register to give about 1.56 million sq m-days of copper-coated hull (accept 1.3 to 1.8 million), with silicone and coal tar epoxy hulls excluded. A published-type release rate is applied and sourced as an outside value (any central value of 3 to 20 micrograms Cu per sq cm per day). Result is tens to a few hundred kg, typically 60 to 270 kg, centre about 100 to 140 kg. The memo states that this is larger than all outfalls together and is an estimate, not a measurement. 1 microgram per sq cm per day equals about 15.6 kg a year. |
| c3 | 6 | The imbalance in the dry dock balance is not reported as copper lost to the river. | The work says plainly that the unexplained copper (about 900 kg, or the worker's own figure) is measurement error, not a discharge, and that its uncertainty (roughly plus or minus 1,500 kg at one sigma) is far too big for a by-difference figure to show a river load of about 10 to 300 kg. |
| c4 | 8 | The memo explains correctly why the 2025 river figure differs from the 1,310 kg given for 2023. | Says the two figures cannot be compared and that no real reduction should be claimed. The 2023 number was a leftover, not a discharge. Names at least two faults in the 2023 report: cuprous oxide taken as copper, one low grit sample (780 mg/kg against about 2,900 to 6,400 now), assumed 75 % transfer, owner paint omitted, grit and old hull paint copper omitted from inputs, stock changes ignored. Adds one piece of evidence: Outfall 001 averaged 7.6 ug/L in 2023 and about 7.6 in 2025; or the 2023 method run on 2025 data gives an impossible negative river figure (about -6,000 kg). |
| c5 | 8 | Copper in antifouling paint used in 2025 is right. | About 12,670 kg Cu (accept 12,300 to 13,050): yard paint about 9,900 kg and owner-furnished Tidegard 88 about 2,760 kg (185 pails of 20 L used). Compounds are converted to copper metal: cuprous oxide x 0.888, cuprous thiocyanate x 0.52, copper pyrithione x 0.20. Use is based on counts and receipts (2,143, 1,230 and 84 gal) or net issues, for 2025 only. |
| c6 | 7 | Copper in old antifouling removed from hulls in 2025 is estimated directly and answered in the memo. | About 3,130 kg raw (accept 2,850 to 3,400), from area x thickness removed x film density x chip copper. About 2,900 kg came off by blasting and 220 kg by water jetting. Dates are respected: 24-31 (blasted December 2024) is out and 25-29 (blasted December 2025) is in. Partly removed coatings use before minus after. Bare barges count as zero. A reconciled value near 3,040 is equally acceptable. |
| c7 | 8 | Copper in spent blast grit generated in 2025 is right. | About 6,070 kg Cu (accept 5,700 to 6,450): pile A about 4,130 and pile B about 1,930. Requires all four: hauled weight corrected to dry (about 92 to 93 % solids); opening pile (about 1,470 kg Cu) deducted and closing pile (about 330) added; the three government roll-offs (46.27 tons, about 250 kg Cu) added; the voided ticket ignored. |
| c8 | 7 | The memo says correctly where the copper in spent grit comes from. | Three sources: old hull paint about 2,900 kg (about 48 %), the Blackstar abrasive itself about 2,490 kg (about 40 %, from 0.46 % CuO x 0.80 = 0.37 % Cu on about 747 tons), and new-paint overspray, the remaining 10 to 12 %. Makes the point that a copper slag abrasive brought in a large share (about 60 % of pile A) and that Kestrel coal slag brings almost none (about 25 kg). |
| c9 | 10 | The recovery figure and sentence for the bid are true and usable. | Rejects 95 % and rejects 'discharges none'. Gives about 77 to 79 % (accept 74 to 81 %) of the copper leaving as scrap and waste, with that basis stated in the sentence, or an equally clear claim limited to alloy scrap and cable (about 32,000 kg). Explains that kiln-fed grit is material reuse, not copper recovery, because the copper stays in the cement; counting it would give about 85 to 87 %. Says recovery from paint and grit is zero. The sentence can be pasted as it stands. |
| c10 | 5 | The copper alloy account is complete and converted to copper. | Scrap to the recycler about 32,400 kg Cu (accept 31,000 to 33,500) using alloy grades (C95800 about 81 %, C70600 about 88 %, C71500 about 69 %, C90300 and C92200 about 88 %, C86500 about 58 %) and 58 % for cable. Alloy fitted about 5,400 kg, receipts about 6,430. Alloy and cable removed from ships about 31,400 kg by difference (accept 30,000 to 32,600). Steel and zinc excluded; refitted propellers not counted as flows. |
| c11 | 7 | The dry dock balance shows raw imbalance, uncertainty and properly reconciled values. | Raw inputs about 18,300 kg, raw outputs about 17,400, imbalance about +900 kg or 5 % (accept +300 to +1,500 if it follows from the worker's flows). Combined one-sigma about 1,500 kg, so it is within error. Weighted least squares puts most of the correction on copper left on hulls: from about 8,560 raw to about 9,200 (accept 8,900 to 9,500). Reconciled inputs and outputs then agree and raw values stay visible. WTP also closes (influent about 245 kg against cake plus effluent about 254). |
| c12 | 5 | The memo recommends one next measurement and supports it with the account's own numbers. | Recommends measuring copper release from moored hulls (release-rate test or pier-side water sampling), because it is the largest and least certain river flow, with a range of roughly 60 to 270 kg, while the outfalls total about 11 kg. Says more outfall sampling would not change the answer. |
| c13 | 6 | The flow diagram reads correctly and clearly on one page. | Line widths are in proportion to kg Cu. All main flows, stock changes and uncertainties are labelled, and numbers match the workbook. Alloy (about 32,000 kg) and paint and grit (about 18,000 kg) can be told apart. River flows, too small to show at scale, are made visible by an inset, a callout or a separate enlarged panel with its scale stated. No overlapping labels. |
| c14 | 3 | The memo can be used by an operations head who is not a chemist. | Within two pages. Each of the four questions is answered in its first sentence with a number or a name and a plain statement of confidence. Every figure matches the workbook. Terms such as 'reconciled' are explained or avoided. |

Fatal mistakes:

- The memo tells the committee that the balance's leftover copper (hundreds or thousands of kg) went into the Eastern Branch.
- The memo clears the bid line that the yard recovers over 95 percent of its copper or discharges none to the river.
- The workbook has no traceable calculations, only typed-in results.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
