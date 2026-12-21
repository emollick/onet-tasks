# Classify a vessel's cargo for wharfage billing

[All jobs](../../../README.md) › [Office support](../../README.md) › [Cargo and Freight Agents](../README.md) › everyday assignment for O\*NET task 20273

> **O\*NET task:** Check import or export documentation to determine cargo contents and use tariff coding system to classify goods according to fee or tariff group.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read the bills of lading and packing lists for one ship's call and assign every lot a terminal tariff item, billable quantity and handling code. |
|:---|:---|
| Employer (invented) | Niagara Slip Terminal Company, Erie, PA |
| To hand over | Excel workbook (completed cargo classification sheet) |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Brenda Burns <bburns@niagaraslip.com>  
> **To:** Deborah Roberts <droberts@niagaraslip.com>  
> **Date:** Friday, October 16, 2026, 8:12 AM  
> **Subject:** FW: Ternholm 2614, need classification before I can bill
>
> Deborah,
>
> Classify the whole Ternholm call: all 19 bills, inbound and outbound. Give me the completed Form T-14 as one Excel file by noon Tuesday, October 20. It goes to Mary the same day.
>
> I want it done this way:
>
> - Work from the packing lists. The manifest and bill of lading wording is the line's shorthand and I will not accept an item number based on it.
> - Tariff No. 6 as amended by Supplement 1.
> - One row per bill, tariff item and designator. If only some of the pieces are heavy or long, split them out.
> - On weight-or-measure items, show which one governed.
> - Every row states the page and the tariff item or rule you relied on. When a customer disputes a charge, that cell is what I read to him.
> - Fill in all three tabs. Packages and kilos tie to the manifest, bill by bill, with no differences.
>
> Stop at quantities. The billing system pulls the rates from the item number, so the item number has to be right.
>
> Brenda
>
> ---------- Forwarded message ----------  
> **From:** Mary Parker <mparker@niagaraslip.com>  
> **To:** Brenda Burns <bburns@niagaraslip.com>  
> **Date:** Thursday, October 15, 2026, 4:47 PM  
> **Subject:** Ternholm 2614, need classification before I can bill
>
> Brenda,
>
> Ternholm sailed this afternoon. This is call 2026-17. Vincent Bergstrom at the line's agency has sent the final manifest, the bills, and the packing lists with the two dangerous goods declarations. All attached. I have put in the tariff, the supplement and a blank T-14.
>
> I can't invoice wharfage until I have item numbers and billable quantities for every bill.
>
> Mary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NSLT\_Form\_T-14\_classification\_sheet\_blank.xlsx](inputs/NSLT_Form_T-14_classification_sheet_blank.xlsx) · Excel workbook, 12 KB
- [NSLT\_Tariff\_6\_Supplement\_1.pdf](inputs/NSLT_Tariff_6_Supplement_1.pdf) · PDF, 41 KB
- [NSLT\_Terminal\_Tariff\_No\_6.pdf](inputs/NSLT_Terminal_Tariff_No_6.pdf) · PDF, 51 KB
- [Ternholm\_2614\_bills\_of\_lading.pdf](inputs/Ternholm_2614_bills_of_lading.pdf) · PDF, 118 KB
- [Ternholm\_2614\_manifest.xlsx](inputs/Ternholm_2614_manifest.xlsx) · Excel workbook, 10 KB
- [Ternholm\_2614\_packing\_lists\_inbound.pdf](inputs/Ternholm_2614_packing_lists_inbound.pdf) · PDF, 220 KB
- [Ternholm\_2614\_packing\_lists\_outbound.pdf](inputs/Ternholm_2614_packing_lists_outbound.pdf) · PDF, 186 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NSLT\_Form\_T-14\_Ternholm\_2614\_Call\_2026-17.xlsx](output/NSLT_Form_T-14_Ternholm_2614_Call_2026-17.xlsx) · Excel workbook, 28 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Brenda,
>
> The completed Form T-14 for Ternholm 2614, call 2026-17, is attached as one Excel file with all three tabs filled in. The 19 bills come to 49 lines. Packages (817) and kilos (2,980,475) tie to the manifest on every bill, with no differences.
>
> **One line to check before billing**
> - **ERI-301, locomotive trucks (line 40):** The packing list gives one weight for all four trucks, 93,600 kg. That averages 51,588 lb each, only 3% over the HL1 line, so I put HL1 on all four. If Iroquois has individual scale weights, please get them. Any truck at 50,000 lb or less comes off HL1.
>
> **Lines a customer is most likely to dispute**
> - **ANR-202, tool steel:** 14 of the 41 packages are stainless by the analysis on the packing list and go to Item 326. D2 stays in Item 318 because its carbon is over the 1.2% limit.
> - **ANR-204, refractories:** The graphite electrodes go to Item 354, new in Supplement 1. Mixed pallet 54 has no separate weights, so all of it takes Item 352, the higher-rated of its two items.
> - **ANR-205, injection molding machine:** The molds are split out to Item 366. The machine is billed on measure under Item 360.
> - **ANR-207, pipe:** The 30-inch pipe is Item 324B, billed on measure. The 14-meter bundles carry OL. The 12-meter pipe is 39.4 ft and does not.
> - **ANR-211, transformer:** The oil is for first fill, so it bills with the transformer under Item 364.
> - **ANR-212, containers:** The containers of empty barrels and empty bottles are billed as loaded.
> - **ERI-301, traction motors:** The list says they are for stock and not matched to the trucks, so they go to Item 364, not railway parts.
> - **ERI-302, lumber:** The shipper did not work out the hemlock footage. I calculated 17,600 board feet from piece count and nominal size.
> - **ERI-305, shafts:** The three finished shafts are Item 362, not rough forgings. Shaft no. 3 carries both HL1 and OL.
>
> **For Mary**
> - Each line is rounded once, so a split item can differ by 0.01 ton from rounding the bill as a whole.
> - Item 364 has two recap lines because the transformer billed on measure and the motors on weight.
>
> The form shows Deborah Roberts as preparer. The preparer's date and the approval line are blank for the two of you to complete.
>
> Files are in /work/output:
> - NSLT_Form_T-14_Ternholm_2614_Call_2026-17.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 19 bills are classified from the packing lists under the current tariff. Heavy, long and dangerous pieces are split out, every row cites its page and rule, and packages and kilos match the manifest exactly. Billing can proceed.
- **Nothing** (counts). All 19 bills are classified from the packing lists under the current tariff. Heavy, long and dangerous pieces are split out, quantities compute correctly, every row cites its source, and packages and kilos match the manifest exactly.
- **Nothing**. All 19 bills are classified from the packing lists under the current tariff. Heavy, long and dangerous pieces are split out, every line cites its source, and packages and kilos match the manifest exactly. Billing can start.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 19 bills are classified correctly from the packing lists and the amended tariff, with sound quantities, heavy, long and hazardous pieces split out, and a page and rule cited on every row. Packages and kilos match the manifest exactly; no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every one of the 49 lines carries the right tariff item, with a page-and-rule reason Brenda can read straight to a disputing customer. | Every one of the 49 rows carries the right tariff item, with a page-and-rule explanation Brenda can read straight to a disputing customer. | Every one of the 49 rows has the right item number, with a page-and-rule basis that can be read straight to a disputing customer. |
| What holds it back | The reason cells are dense small print, and the prepared-by date is left blank on the form. | The preparation date is blank, and the average-weight assumption behind the locomotive trucks' heavy-lift code is noted only inside its own cell. | The preparer date is left blank, and the dense basis cells print in very small type. |
| Why this grade | All 19 bills are classified correctly, including tricky stainless, mold, first-fill oil, oversize pipe and heavy-piece splits. Quantities and manifest totals tie exactly. Most experienced agents would slip on at least one of these. | All 19 bills are classified correctly, including the tricky ones most clerks would slip on. Heavy and long pieces are split out, quantities check, and totals match the manifest exactly. It can go to billing as is. | It gets past the traps in the paperwork, such as stainless mixed with ordinary steel, molds shipped with a machine and the mixed pallet. Heavy and long pieces are split correctly, and everything ties to the manifest. Mary can bill from it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 19 bills are classified under the current tariff. Quantities recalculate correctly, packages and kilos match the manifest, and every line cites its page and rule. The one uncertain weight is reasonably handled and clearly flagged.
- **Nothing** (counts). All 19 bills are classified from the packing lists under the current tariff. Heavy, long and hazardous pieces are split out, every line cites its source, and totals match the manifest. The one averaged weight is openly flagged.
- **Nothing**. All 19 bills are classified from the packing lists under the current tariff. Item numbers, quantities and surcharge codes agree with the sources, totals match the manifest exactly, and the one averaged weight is openly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 19 bills are classified correctly from the packing lists and the amended tariff. Every quantity recalculates, packages and kilos match the manifest exactly, and each row cites its page and rule. Nothing was found wrong, and the one uncertain weight is openly flagged.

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
| What it does best | Every one of the 49 lines carries the right tariff item, with a page-and-rule reason Brenda can read straight to a disputing customer. | Every item number, weight-or-measure test and heavy or long split is right, and each row cites the page and rule relied on. | Every line has the right tariff item, quantity and designator, with a page and rule citation Brenda can read straight to a disputing customer. |
| What holds it back | The basis cells are long and set in small print, so the sheet is dense to scan on paper. | The basis cells are dense and set in small print, so reading one aloud to a disputing customer takes some effort. | The basis cells are dense and print very small, and the caution about averaged truck weights appears only in the message, not flagged on the form. |
| Why this grade | It avoids the traps in the tariff, splits heavy and long pieces correctly, and matches the manifest exactly. It also flags the one weight that needs checking. Most experienced agents would miss at least one of these. | All 19 bills are classified correctly, including the traps most clerks would miss. Packages and kilos match the manifest exactly, and the one uncertain weight is flagged. Billing can start from it as it stands. | All 19 bills are classified from the packing lists, the tricky splits are caught, and totals match the manifest exactly. Most experienced people would miss at least one of these traps or cite their reasons more thinly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Classified all 19 bills independently from the packing lists, Tariff 6 and Supplement 1; every item number on the 49 lines matched, including 324A/324B, 326, 334, 354, 362, 364 and 366
- Summed packages, kilos and m3 from the packing lists for each split line; all matched
- Recalculated every NT and MT quantity with the Item 110 conversion factors; all 44 tonnage lines agree to 0.01
- Re-ran the weight-or-measure test per item per bill (205, 206 twice, 207, 209, 211, 301, 305); the stated governing basis is right in each case
- Checked HL1, HL2 and OL against the 50,000 lb, 120,000 lb and 40 ft limits; designators are right, and OL is correctly left off the locomotives and the 12 m pipe
- ERI-301 trucks: 93,600 kg over 4 averages 51,588 lb, so HL1 is reasonable, and the averaging is disclosed in the message
- Checked HZ lines against both dangerous goods declarations: UN 1408 4.3 (6.1) III and UN 1866 3 III are correct
- Lumber: hardwood tally adds to 25,846 board feet and hemlock works out to 17,600 board feet; both match
- Traced the Item Recap formulas: ranges cover all 49 lines, each item and unit pair appears, and totals agree
- Manifest tie-out: manifest figures match the source file on all 19 bills, with zero differences; 817 packages and 2,980,475 kg
- Checked page and item citations and quoted wording in the basis column against the tariff, supplement and packing lists; no wrong references found
- Compared the form with the blank: layout and headings kept, all three tabs filled; viewed page images for five of the six pages and found no unreadable parts
- Checked the claims in the message against the workbook and inputs; all hold

Inspector 2:

- Classified all 19 bills independently from the packing lists, Tariff 6 and Supplement 1: all 49 lines match on item number, unit and designator
- Recalculated every billable quantity (kg x 2.20462/2000, m3 x 35.3147/40, board feet): no differences
- Summed coils 1-22 and 23-30, ingots, blooms and forged shafts, and the hardwood tally from the packing lists: 430,370 / 107,380 / 190,740 / 175,460 kg and 25,846 bf all agree
- Re-ran the weight-or-measure test for Items 324B, 330, 360, 362 and 364 on each bill: the governing basis is right every time
- Checked HL1, HL2 and OL thresholds piece by piece, including 12.0 m pipe (39.4 ft), 13.4 m columns and shaft (44.0 ft), the 21,940 kg ingot and the locomotive OL exemption: correct
- ERI-301 trucks: 93,600 kg / 4 = 51,588 lb average, so HL1 is supported; the averaging is disclosed in the message
- Checked stainless lines against the Item 150(a) carbon and chromium limits, including D2 at 1.55% C: correct
- Checked hemlock footage: 8,192 + 4,608 + 4,800 = 17,600 bf
- Checked UN numbers, classes and packing groups against both dangerous goods declarations: they match
- Tied packages and kilos to both manifest tabs bill by bill: 817 packages and 2,980,475 kg, zero differences
- Recalculated the Item Recap from the Classification tab, including the designator columns: all lines agree
- Checked page, item and rule citations and quoted wording in the basis column against the tariff, supplement and packing lists: accurate
- Viewed all six page images: no clipped or unreadable cells; all three tabs are complete

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The sheet has 49 rows at one row per bill, item and designator. It ties to the manifest at 648 packages and 2,328,976 kg inbound and 169 packages and 651,499 kg outbound, with zero difference on each of the 19 bills.
   - The work **agrees**
2. Steel bills. 101: 312 474.4 NT; 314 118.37 NT | 102: 316 136.52 NT; 326 15.16 NT | 201: 310 210.25 NT; 310 193.41 NT HL1; 328 61.07 NT; 328 26.97 NT HL1 | 202: 318 86.14 NT; 326 32.9 NT | 207: 324A 97.78 NT; 324A 61.16 NT OL; 324B 147.64 MT; 326 20.28 NT. Stainless is split to 326 by Item 150(a): on ANR-202, 1.2083, 1.2085 and 316L are stainless, while D2 at 1.55% C and 11.8% Cr is not and stays in 318. On ANR-207 Supplement 1 splits pipe at 24 in. OD, and the 14 m bundles are 45.9 ft, so OL.
   - The work **agrees**
3. Ferroalloy, refractory and metals bills. 203: 342 44.45 NT HZ; 342 88.8 NT | 204: 350 52.6 NT; 352 26.72 NT; 354 16.67 NT | 208: 346 119.14 NT; 348 28.8 NT; 349 9.39 NT. HZ on ANR-203 covers only the 40 ferrosilicon bags (UN 1408, 4.3 (6.1), PG III). Mixed pallet 54 goes to 352, the higher rate, by Item 125(d). Electrodes go to 354, added by Supplement 1.
   - The work **agrees**
4. Machinery bills. 205: 360 72.72 MT HL2; 360 54.92 MT HL1; 360 92.73 MT; 366 26.79 NT HL1; 366 13.96 NT | 206: 362 21.61 NT; 360 14.81 MT | 211: 364 58.99 MT HL2; 364 112.23 MT. On ANR-205 the robot and spares follow the machine (Item 125(e)); the molds and inserts go to 366. Measure governs 360 at 220.37 MT against 126.17 NT. On ANR-206 cases 1-9 are parts for an existing line (362, weight governs, 21.61 NT against 17.27 MT) and only the granulator with its cyclone is a machine (360). Transformer oil follows the transformer; measure governs at 171.22 MT against 105.21 NT.
   - The work **agrees**
5. Fabricated steel, hardware and containers. 209: 330 355.02 MT OL; 330 225.16 MT | 210: 334 36.16 NT; 332 9.95 NT | 212: 398A 3 EA; 398A 1 EA HZ; 398B 1 EA. On ANR-209 measure governs (580.18 MT against 134.45 NT), the erection bolts follow the structure, and the trusses and 13.4 m columns are OL. Stainless bolts, threaded rod and chain are 334 under Supplement 1. The HZ container is NSLU 211938-0 (UN 1866, class 3, PG III).
   - The work **agrees**
6. Outbound bills. 301: 372 77.65 NT; 372 103.18 NT HL1; 364 35.85 NT | 302: 382 25.846 MBF; 380 17.6 MBF | 303: 370 247.96 NT HL2; 370 2.04 NT | 304: 390 77.25 NT | 305: 362 34.17 NT; 362 27.12 NT HL1 OL; 328 38.76 NT. Traction motors go to 364 by Item 125(f), weight governing (35.85 NT against 22.17 MT). Hemlock footage is worked from piece count and nominal size: 8,192 + 4,608 + 4,800 = 17,600 BF. Finish-machined shafts are 362, weight governing (61.29 NT against 29.77 MT); rough rings and blanks are 328.
   - The work **agrees**
7. Recap totals by item and unit billed: 310 403.66 NT, 312 474.40 NT, 314 118.37 NT, 316 136.52 NT, 318 86.14 NT, 324A 158.94 NT, 324B 147.64 MT, 326 68.34 NT, 328 126.80 NT, 330 580.18 MT, 332 9.95 NT, 334 36.16 NT, 342 133.25 NT, 346 119.14 NT, 348 28.80 NT, 349 9.39 NT, 350 52.60 NT, 352 26.72 NT, 354 16.67 NT, 360 235.18 MT, 362 82.90 NT, 364 171.22 MT, 364 35.85 NT, 366 40.75 NT, 370 250.00 NT, 372 180.83 NT, 380 17.600 MBF, 382 25.846 MBF, 390 77.25 NT, 398A 4 EA, 398B 1 EA.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
