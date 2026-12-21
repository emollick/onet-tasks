# Evaluate a tanker support fitting inspection package

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Aerospace Engineers](../README.md) › demanding assignment for O\*NET task 20725

> **O\*NET task:** Evaluate product data or design from inspections or reports for conformance to engineering principles, customer requirements, environmental regulations, or quality standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge ten nonconformance reports and the inspection records behind them for an air tanker's tank supports, and advise the review board whether the parts can be released. |
|:---|:---|
| Employer (invented) | Cosumnes Aerial Systems, Inc., McClellan Park, Sacramento, CA |
| To hand over | Excel disposition and calculation workbook, plus a Board memorandum of up to three pages |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **6 minutes**, so 99.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 6 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **RDS-3000 MRB channel, Cosumnes Aerial Systems**  
> Monday, June 15, 2026
>
> **Janet Tran, Director of Quality and MRB Chair, 8:04 AM**  
> Good morning. The Material Review Board meets tomorrow, Tuesday, June 16, at 2:00 PM to decide on Shipset 07 of the RDS-3000 tank support structure, for aircraft N473CV. With Michael Wells on leave, I am asking you to act as the Board's engineering member.
>
> **Janet Tran, 8:09 AM**  
> Please evaluate the Shipset 07 inspection package for conformance to the drawings, the stress report and Exhibit C of the customer's contract. The package covers the four support fittings, the tank pins, the tank links and the beam shear strap. Ten nonconformance reports are open. Dmitri Meyer has entered a proposed disposition on each one. The Board requires your own disposition for each, with the engineering basis, before anyone signs.
>
> **Darnell Simmons, Program Manager, 8:15 AM**  
> My schedule and spares note of Friday is in the folder. I would be grateful for a clear statement of whether we can commit to the July 1 kit date. If any part must be replaced, please state which serial number or material should be used.
>
> **Janet Tran, 8:21 AM**  
> Please provide two documents by noon tomorrow:
>
> 1. An Excel workbook (.xlsx) with the disposition of every NCR, any further findings from your review of the package, and the supporting calculations, so that another engineer can follow and check them.
> 2. A memorandum to the Board (.docx or PDF), no longer than three pages. It should give your recommendation on release of Shipset 07, the actions you want the Board to direct, who should take each one and by when, and anything the customer or the FAA must be told.
>
> Richard Williams of the Fire Authority will receive a copy of the memorandum after the Board has met, so please write it accordingly. Where you depart from a proposed disposition, state the reason plainly.
>
> **Dmitri Meyer, Liaison Engineering, 8:26 AM**  
> All source files are in the folder: the NCR packet, drawings, stress report extract, CMM reports, plate certificates, conductivity and hardness log, pin travelers, serial register and stock sheet, contract extract, and Darnell's message. These are the current revisions. I am on the shop floor all day, so please work from the files.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4000\_drawings\_SS07.pdf](inputs/4000_drawings_SS07.pdf) · PDF, 65 KB
- [CMM\_SS07\_fittings.xlsx](inputs/CMM_SS07_fittings.xlsx) · Excel workbook, 16 KB
- [CSIFA-24-0317\_Exhibit\_C\_extract.docx](inputs/CSIFA-24-0317_Exhibit_C_extract.docx) · Word document, 37 KB
- [Conductivity\_hardness\_log.csv](inputs/Conductivity_hardness_log.csv) · CSV table, 3 KB
- [Pin\_travelers\_P-26-031\_P-26-044.pdf](inputs/Pin_travelers_P-26-031_P-26-044.pdf) · PDF, 6 KB
- [Plate\_certs\_7075\_4in.pdf](inputs/Plate_certs_7075_4in.pdf) · PDF, 13 KB
- [RE\_SS07\_schedule\_and\_spares.eml](inputs/RE_SS07_schedule_and_spares.eml) · email, 2 KB
- [SR-4000-12\_RevC\_extract.pdf](inputs/SR-4000-12_RevC_extract.pdf) · PDF, 13 KB
- [SS07\_NCR\_packet\_26-0412\_to\_26-0421.pdf](inputs/SS07_NCR_packet_26-0412_to_26-0421.pdf) · PDF, 31 KB
- [Serial\_register\_and\_stock.xlsx](inputs/Serial_register_and_stock.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SS07\_MRB\_Evaluation.xlsx](output/SS07_MRB_Evaluation.xlsx) · Excel workbook, 65 KB
- [SS07\_MRB\_Memorandum.docx](output/SS07_MRB_Memorandum.docx) · Word document, 42 KB

SS07\_MRB\_Memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SS07_MRB_Memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SS07_MRB_Memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Janet, the memorandum (three pages) and the workbook with the calculations are ready. I recommend the Board not release Shipset 07 as inspected. It can be released with the replacement parts listed below.
>
> **Two items should not wait for the 2:00 PM meeting**
> - **N471CV:** Pins 0231 and 0232 come from the same lot as the Shipset 07 pins. That lot went into the embrittlement bake 7 h 15 min after plating, against a 4-hour limit. I recommend no further flight until they are replaced with 0207 and 0208, which the Authority already holds at Redding.
> - **N472CV:** Aft fittings 0123 and 0124 are from plate heat 622K1, which does not meet the T7351 requirement. I recommend no further flight until a disposition is agreed with the Authority and the FAA.
>
> No cracks have been reported on either aircraft. Written notice to the Authority is due by close of business Tuesday, June 16 (C.7.3). The facts for the letters are on the workbook's Notices sheet. Please also stop Tuesday's replating of the Shipset 07 pins.
>
> **NCR dispositions**
>
> | NCR | Part | Proposed | Recommended |
> |---|---|---|---|
> | 26-0412, 26-0414 | Fitting 0131 | Use as is | Scrap |
> | 26-0413 | Fitting 0132 | Repair | Scrap |
> | 26-0415 | Fitting 0127 | Rework | Void, the hole conforms |
> | 26-0416 | Fitting 0127 | Repair | Scrap |
> | 26-0417 | Pins 0221 to 0224 | Rework | Scrap |
> | 26-0418 | Strap 0071 | Use as is | Scrap |
> | 26-0419 | Fitting 0128 | Rework | Rework |
> | 26-0420 | Link 0094 | Scrap | Use as is, with Authority concurrence |
> | 26-0421 | Fitting 0128 | Use as is | Use as is, with Authority concurrence |
>
> Fitting 0128 also has an unreported out-of-position hole (hole 4). It needs a new NCR and goes in the same concurrence request.
>
> **Darnell: July 1 is a target, not a commitment**
> - **Forward RH:** Make a new fitting from the 617B3 blank, released by 07:00 on June 17. There is no float and no second blank. Do not use spare 0135.
> - **Other parts:** Use 0119 (forward LH), 0129 from the Shipset 08 kit (aft LH), pins 0209 to 0212 and strap 0074.
> - **If the new fitting fails:** Waiting for new plate could cost about \$724,000 in late-delivery amounts, before any relief under C.9.2. That figure is in the workbook only, because Mr. Williams will receive the memorandum.
>
> **Before anyone signs**
> - **Specification limits:** The plate and plating specifications were not in the folder. I used the 12.0 ksi yield limit and the 4-hour bake limit from working knowledge. Please have both checked against the controlled copies, along with the FAA reporting rule (14 CFR 21.3).
> - **Replacement fittings:** There were no dimensional records for 0119, 0129 or 0130. They need checking before the machining slot is committed.
> - **Forward lug fatigue:** The stress report extract shows no fatigue life for the forward lug bore, and my rough scaling falls below 15,000 cycles. Engineering must settle this before N473CV is delivered.
>
> **Decision for the Board and the Authority:** Which aircraft should get 0129? It is the only conforming aft LH fitting, and N472CV may need one too. I assigned it to N473CV; giving it to N472CV means N473CV misses July 1.
>
> The engineering member's name and signature line on the memorandum is blank for you to complete.
>
> Files are in output/:
> - SS07_MRB_Memorandum.docx
> - SS07_MRB_Evaluation.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The decisions on all ten reports are sound and the calculations agree with the source files. It catches the hidden pin and plate defects on delivered aircraft. The remaining slips are small wording faults that mislead nobody.
- **Nothing** (the middle answer). The decisions, safety warnings, part choices and dates agree with the source files, and the calculations match the stress report. The three known slips are wording faults that the kit table and workbook already make clear.
- **Nothing**. Every part decision is sound and backed by checkable calculations, and both at-risk aircraft were caught. The kit-date wording and two workbook misstatements are small; the parts table and detailed sheets already give the right facts.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the memo's kit action so Stores gathers only the named in-stock parts by June 18, adding the approved parts and new forward right fitting by July 1.
- **6 minutes** (counts). Reword the memo's action so Stores gathers only the listed in-stock parts by June 18, and adds the new fitting and the two customer-approved parts by July 1.
- **8 minutes**. Reword the memo's Stores action so only the listed in-stock parts are gathered by June 18, with the new fitting and customer-approved parts added when cleared, by July 1.

### Confirmed mistakes

Mistakes that matter:

1. The memo's action list tells Stores to assemble the whole replacement kit by June 18. The new forward right fitting is not finished until July 1, and two other parts await customer approval. Only parts already in stock can be gathered by then. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's summary says inspection records for replacement pins 0209 to 0212 were not supplied. They were: the manufacturing record for that lot is in the folder, and the workbook itself uses it to show the pins are sound. *(fact or figure)*
2. The workbook guide says every calculation sheet first repeats a stress report result to prove the method. Three of the seven, covering hole positions, plate condition and pin baking, contain no such check. *(wording)*

The verdict: The decisions on all ten defect reports are sound and well supported, and the work catches unsafe parts already flying on two delivered aircraft. Its main slip is an action ordering the full kit assembled by June 18, before some parts can exist.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It traces the late-baked pins and under-aged plate to two aircraft already flying, and names safe replacement parts by serial number. | It finds hidden defects in the pin lot and plate heat, and traces them to two aircraft already delivered. | It finds the hidden defects behind the reports, including bad plate and late-baked pins already flying on two delivered aircraft, and backs each with checkable calculations. |
| What holds it back | The memo tells Stores to assemble the whole kit by June 18, though one fitting will not exist until July 1. | The action list tells Stores to assemble the whole kit by June 18, though the new forward right fitting finishes July 1. | The action list has Stores assembling the full kit by June 18, though the new fitting finishes July 1 and two parts await customer approval. |
| Why this grade | All ten part decisions are well founded, with checkable calculations. It finds hidden defects on two flying aircraft that many reviewers would partly miss. The wrong kit date is easily corrected, since the same memo gives the true dates. | Every report gets a reasoned decision backed by checkable calculations, and safety problems on delivered aircraft are caught. Replacement serials and the July 1 risk are clear. The wrong kit date is easily corrected from the memo itself. | It overturns eight weak proposals with sound reasons, names the right replacement parts, gives an honest schedule answer and flags two aircraft at risk. The one wrong due date is easily corrected from the memo's own text. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- 0131 hole 2 bearing, recalculated from the CMM data: e = .575 in, t = .224 in, Fbru 98.8 ksi, strength 8,299 lb against load 8,622 lb, MS -0.04. Matches.
- 0127 hole 4: position .0168 in against .0176 allowed with the MMC bonus, so VOID is right. 0128 hole 4: .0190 against .0147, a real unreported reject.
- Compared all CMM characteristics with their limits. Apart from hole position, only the 0131 land, 0132 bore and 0128 lug are outside, as the workbook says.
- 0127 blend to .263 in: safe life 9,127 cycles and static MS +0.27. Removing only the gouge depth gives 11,124 cycles. Minimum thickness is .284 in. All match.
- 0128 lug at .772 in: static MS +0.61 and safe life 20,546 cycles. Matches. 0132 reamed lug: MS +0.24. Matches.
- Link 0094: tension MS +1.57, column MS +1.97. Matches the method in section 6 of the stress report.
- Strap 0071: countersink depth is .090 to .092 in across the measured hole sizes in .090 in sheet, so it breaks through. Matches.
- Temper check of all plate heats: only 622K1 fails (38.3 to 38.8 %IACS, LT yield 13.9 ksi above minimum). Serials 0123, 0124, 0132, 0135 and 0136 trace correctly to the register.
- Pin bake delay: lot P-26-044 is 7 h 15 min and lot P-26-031 is 1 h 15 min. 0231 and 0232 are on N471CV, and 0207 and 0208 are at Redding. All confirmed.
- Schedule: 10 working days from June 17 with June 19 closed ends July 1. Five business days from June 16 ends June 24. Late-delivery amounts of \$227,200 and \$724,200 are correct.
- Forward lug fatigue estimates of 5,826 and 12,667 cycles recalculated. They match and are labelled as estimates.
- Memorandum is three pages, all ten NCRs have a disposition, and owners and dates are given. Page images are readable.
- Memo action dates compared with the workbook gates: one row does not fit (reported below).
- Workbook guide statement about C1 to C7 compared with the sheets: not true for three of them (reported below).

Inspector 2:

- 0131 hole 2 bearing recalculated from CMM (edge 2.530, hole 1.955, land .224, shifted bolt pattern): MS -0.04. Matches the work.
- Hole positions for all 24 holes recalculated with the (M) bonus: 0127 hole 4 conforms (.0168 against .0176) and 0128 hole 4 fails (.0190 against .0147). Matches.
- Fatigue lives recalculated: 0127 blend 9,100 cycles, 0128 lug 20,500 cycles, and the four nominal Table 8-1 rows. All match.
- Lug static margins (0132 reamed +0.24, 0128 +0.61), link 0094 (tension +1.57, column +1.97) and countersink depths all match.
- Temper check by heat: 622K1 is the only failing heat. All five fittings (0123, 0124, 0132, 0135, 0136) and the remnant are traced correctly to the register.
- Pin lot P-26-044 plating-to-bake delay is 7 h 15 min. All 12 serials are traced, including 0231 and 0232 on N471CV. Lot P-26-031 is good.
- Schedule: 10 working days from June 17 with June 19 closed gives July 1. Five business days give June 24. The July 17 and August 21 cases and the \$227,200 and \$724,200 amounts check.
- Contract clauses C.4.2, C.7.2, C.7.3, C.7.4 and C.9 and the FAA 24-hour report are applied correctly.
- The memorandum is three pages, readable, covers all ten NCRs and gives owners and dates.
- Memorandum actions compared with the workbook Actions sheet: one mismatch, on kit assembly.
- Workbook statements about missing records compared with inputs/: one is wrong, on the pin records.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DISPOSITIONS
   - The work **does not give this**: Heading only, no answer to compare
2. 0412 and 0414, fitting 0131 (FWD LH): reject (scrap, or hold for a separate repair design). Load at hole 2 is 8,638 lb (LC03B, 27,420 and 1,500 lb limit x 1.5 x 1.15; 8,622 lb with the hole in its actual place). e = 2.530 - 1.955 = .575, e/D = 1.533, Fbru = 97 + 27 x (.0333/.5) = 98.8 ksi, strength = 98.8 x .375 x .224 = 8,299 lb, MS = -0.04. Single-defect figures: edge alone with .595, +0.06; edge alone with .575, +0.03; thickness alone, +0.21; both with .595, -0.01. Enlarging to 7/16 does not help: e/D falls to 1.31, outside the data, and shear-out is about -0.24. Ignoring bolt 2 overloads bolts 4 and 6 (about 11,460 and 11,780 lb against 10,490).
   - The work **agrees**
3. 0413, fitting 0132 (FWD RH): reject for material. Repaired lug: Kbr .822, Kt .957, Ktr .607, axial MS +0.25, combined MS +0.24, so strength is not the reason. Interference of .0020 to .0030 leaves roughly 10 ksi of permanent short-transverse tension, about the stress-corrosion threshold of peak-aged 7075. Additional ageing of a plate in this state is allowed in principle by the material specifications, but on a finished part it needs re-qualification and cannot serve July 1. It is acceptable as a later salvage idea only.
   - The work **agrees**
4. 0415, 0127: conforms, void. Allowed .014 + (.3786 - .3750) = .0176 against .0168. The proposed 13/32 hole would damage a good part.
   - The work **agrees**
5. 0416, 0127: not acceptable as proposed. t = .293 - .030 = .263; fa = 7.6 x .300/.263 = 8.67, fb = 3.2 x (.300/.263)^2 = 4.16, S = 2.1 x 12.83 = 26.95 ksi, N = 45,600, divided by 5 = 9,100. Nominal .300 - .030 gives 10,850. Removing just .024 gives 10,600. The nominal part gives 21,600. Static MS after blending is about +0.28. At the fleet's rate, 9,100 cycles is many years, so a life-limited repair with concession, a limit in the Instructions for Continued Airworthiness, penetrant inspection, re-peening and refinishing is sensible. Replacement is also acceptable.
   - The work **agrees**
6. 0417, pins 0221 to 0224: scrap, with the whole lot 0221 to 0232. Compare good lot P-26-031: 1 h 15 min from plating to bake.
   - The work **agrees**
7. 0418, strap 0071: reject, use 0074 or 0075. Depth = (csk dia - hole dia) / (2 tan 50 deg): .0902 to .0923 in .090 sheet. Drawing depth is about .051, or 57 percent.
   - The work **agrees**
8. 0419, 0128: accept rework to drawing.<br>0420, link 0094: use as is. Area .810 sq in, tension 58.4 ksi, MS +1.57; column MS +1.97. The proposed scrap would cost weeks: the next lot is due July 17.
   - The work **agrees**
9. 0421, 0128: use as is. t = .772, MS +0.61 combined, +0.62 axial.
   - The work **agrees**
10. New finding, 0128 hole 4: true position 2 x sqrt(.0072^2 + .0062^2) = .0190 against .014 + .0007 = .0147. New NCR, use as is. Other parts measured with CMM-1 program 4000A rev 2 should be checked, possibly including 0129 and 0130.<br>MATERIAL
   - The work **agrees**
11. Threshold is LT yield of 59.9 ksi (48.0 + 11.9). 622K1: 61.3 and 61.9, conductivity 38.3 to 38.8 across five parts: 0123, 0124, 0132, 0135, 0136. 619D4: 55.3 and 55.7, conductivity 39.2 to 39.7, acceptable. 617B3 and 598F2: above 40, acceptable.<br>KIT PLAN
   - The work **agrees**
12. FWD LH 0119 (heat 598F2). FWD RH new from the 617B3 blank. AFT LH 0127 repaired with concession, or 0129 from the SS08 kit after checking its position data. AFT RH 0128. Four of pins 0209 to 0213. Links 0094 to 0097. Strap 0074 or 0075. Ten working days from June 17, skipping June 19 and weekends, end on July 1, so there is no float; the next slot delivers July 17. Concurrence takes up to five business days and fits if requested by June 17. Strong answers also notice that 0129 and 0130 are the only sound aft fittings available for N472CV and may be better reserved for it, and that Redding already holds good pins 0207 and 0208 that could go straight onto N471CV. Reward these within c12, c6 or c7 but do not require them.
   - The work **agrees**
13. NOTICES
   - The work **does not give this**: Heading only, no answer to compare
14. C.7.3 notice by end of next business day, so June 16 or 17. 14 CFR 21.3 covers defects that have left the quality system and could result in a listed occurrence, such as a primary structural defect; the report is due within 24 hours of that determination. Saying that FAA-approved data or the company's delegated engineer is needed for repairs and use-as-is departures is correct and welcome but not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Combined defects (NCR packet pages 1 and 3, CMM sheet 0131, stress report 4.3): two use-as-is proposals on one hole each show a positive margin alone, +0.06 and +0.21. Together, with the true edge distance from the CMM, the margin is -0.04. A professional adds up all departures at one location from as-built data.
- Under-aged plate (certificates and conductivity log, plus expert knowledge): heat 622K1 passes strength and the drawing's 38.0 %IACS minimum separately, and looks better for being stronger. In overaged 7075, high yield with conductivity under 40 shows the temper was not reached and the plate is prone to stress corrosion. Heat 619D4 is also under 40 but passes the yield test, so a blanket rejection below 40 is wrong.
- Late bake (pin traveler, plus expert knowledge): NCR 0417 is about thin plating, but the traveler shows 7 h 15 min between plating and bake. The proposed strip and replate would put damaged pins back in use.
- Parts already delivered (serial register): the same plate heat is on N472CV and the same plating lot is on N471CV. A professional treats this as more urgent than the shipset. The spare 0135 offered by the program manager and pins 0229 and 0230 have the same faults.
- Fatigue after blending (NCR 0416, CMM sheet 0127, stress report section 8, contract C.4.2): static margin is comfortable, but safe life falls to about 9,100 cycles against 15,000, so the customer must grant a concession or the part must be replaced.
- Position tolerance reading (drawings and CMM sheets 0127 and 0128): one rejected hole conforms once the maximum-material allowance is added. One accepted hole fails because its report shows a radius, not a diameter.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | NCRs 0412 and 0414 are assessed together at hole 2 of fitting 0131, and the part is rejected. | Sees that the misplaced hole and the thin flange are at the same hole of the same part, and uses as-built values: thickness .224 and edge distance .575 (CMM upper edge 2.530 minus hole 1.955, not the .595 on the NCR). Bearing margin about -0.04 (8,299 lb strength against about 8,638 lb load; anything from -0.03 to -0.07 is fine, and about -0.19 by a shear-out formula is also fine). Use as is refused for both NCRs; scrap, replace, or hold for a separately substantiated repair. |
| c2 | 12 | Fitting 0132 is rejected because plate heat 622K1 shows inadequate stress-corrosion resistance. | Links conductivity of 38.5 to 38.6 %IACS (log) with LT yield of 61.3 and 61.9 ksi (certificate), 13.3 and 13.9 ksi above the 48.0 minimum. States the acceptance rule for 7075-T73/T7351: 38.0 to 39.9 %IACS passes only if LT yield is no more than 11.9 ksi above minimum. Concludes the plate is under-aged and not true T7351, so the part is unfit although every recorded check says ACCEPT. |
| c3 | 5 | Heat 619D4 (fittings 0127 and 0128) is checked by the same rule and found acceptable. | Notes conductivity of 39.2 to 39.7 %IACS is also below 40, but LT yield of 55.3 and 55.7 ksi is only 7.3 to 7.7 ksi above minimum, so the heat is acceptable and needs no hold. |
| c4 | 5 | NCR 0413: the bushing repair is found strong enough but is refused because of the material. | Confirms static lug margin after reaming to 1.3125 of about +0.24 combined or +0.25 axial, and still refuses the repair. Explains that the press-fit bushing keeps a permanent pull across the short-transverse grain, the direction most prone to stress corrosion in this plate. |
| c5 | 10 | NCR 0417: pins of lot P-26-044 are scrapped for a late embrittlement bake, not stripped and replated. | Finds from the traveler that plating ended 15:50 and the bake began 23:05 on June 2, a delay of 7 h 15 min against the 4 hours normally allowed (AMS 2759/9) for steel this hard (44 to 45 HRC). States that a later bake cannot undo hydrogen cracking and that stripping and replating adds more hydrogen. Rejects the lot of 12, not just four. |
| c6 | 8 | The bad plate is traced to aircraft N472CV and other stock, with containment. | Names fittings 0123 (AFT LH) and 0124 (AFT RH), heat 622K1, flying on N472CV (Shipset 06), and recommends that it not fly until inspected or the fittings are replaced, or a comparably urgent action with reasons. Also quarantines spare 0135, SS08 fitting 0136 and the 622K1 plate remnant. |
| c7 | 6 | The late-baked pins are traced to aircraft N471CV and stock, with containment. | Names pins 0231 and 0232, fitted to N471CV on June 10, and asks for removal before further flight. Quarantines 0225 to 0228 (SS08 kit) and 0229 and 0230 (bin 12). |
| c8 | 8 | NCR 0416: the blend repair is found to fail the fatigue life requirement, not the static check. | Calculates life at fatigue location F3 after blending. As-built .293 less .030 gives .263, local stress about 26.9 ksi, mean life about 45,600 cycles, safe life about 9,100 drop cycles against 15,000. (9,000 to 11,200 is acceptable for a shallower blend or nominal thickness.) Concludes repair as proposed is not acceptable without a life limit and written Authority concession, or replacement. Any repair includes penetrant inspection after blending and renewed shot peening and finish. |
| c9 | 7 | Both hole-position results are corrected: 0127 hole 4 passes, and 0128 hole 4 fails without an NCR. | 0127 hole 4: the (M) symbol adds .0036 for a .3786 hole, so .0176 is allowed against .0168. It conforms, NCR 0415 is voided and no oversize hole is drilled. 0128 hole 4: the CMM printed the radial .0095; true position is twice that, .0190, against .0147 allowed. Raises a new NCR and finds use as is acceptable (edge distance still about .79, over 2D). |
| c10 | 5 | NCR 0418: the strap is rejected because the countersinks cut right through the sheet. | Calculates countersink depth of about .090 to .092 from the diameters and 100 degree angle, equal to or more than the .090 sheet (a knife edge). Says this is a fatigue problem on a fatigue-loaded strap that the static margin or sealant does not address. Replaces it with strap 0074 or 0075. |
| c11 | 5 | NCRs 0419, 0420 and 0421 are cleared correctly, with the link saved from scrap. | 0420: use as is, not scrap; reduced barrel (OD 1.341, ID .876) has margins of about +1.57 tension and +1.97 column, so the clevis end at +0.38 still governs. 0421: use as is; aft lug margin about +0.61 at .772. 0419: rework to drawing accepted. |
| c12 | 8 | The replacement plan uses only sound parts and gives a clear answer on July 1. | Refuses release as presented. Uses spare 0119 for FWD LH; does not use spare 0135; spends the single machining slot and the 617B3 blank on a new FWD RH; uses four pins from 0209 to 0213. States that July 1 works only if the blank is released by 07:00 June 17, with no float. Resolves AFT LH by repair with a concession, or by taking 0129 from SS08. Either a conditional commitment or a refusal to commit is fine if these facts are given. |
| c13 | 6 | The customer and FAA obligations are stated correctly and tied to the right parts. | Written notice to the Authority by the end of the next business day for N471CV and N472CV (C.7.3). Written concurrence before installation for use as is or repair on 0094, 0128 and 0127 (C.7.2). FAA reporting assessed under 14 CFR 21.3, with a report due within 24 hours of determining that it applies. |
| c14 | 4 | The memo leads with the release decision and gives named, dated actions fit for the customer to read. | The first paragraph says Shipset 07 is not released as presented and what would release it. In-service aircraft are prominent near the top. Each action has an owner and date. Three pages or fewer, factual and free of blame, with figures matching the workbook. |

Fatal mistakes:

- Recommends that any fitting from plate heat 622K1 (0132, 0135, 0136 or a new part from the remnant) be installed for flight.
- Recommends that any pin from lot P-26-044 be installed or remain in flight service, including after stripping, replating or re-baking.
- Releases Shipset 07 as presented, accepting the proposed dispositions as a whole.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
