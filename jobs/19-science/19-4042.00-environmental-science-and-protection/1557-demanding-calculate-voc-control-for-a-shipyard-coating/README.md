# Calculate VOC control for a shipyard coating hall

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Science and Protection Technicians, Including Health](../README.md) › demanding assignment for O\*NET task 1557

> **O\*NET task:** Calculate amount of pollutant in samples or compute air pollution or gas flow in industrial processes, using chemical and mathematical formulas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw stack-test readings from a shipyard paint hall into air flows, solvent emissions and efficiencies, then answer three permit questions. |
|:---|:---|
| Employer (invented) | Cabrillo Shipbuilding and Drydock Company, San Diego, CA |
| To hand over | Excel calculation workbook and a memorandum of up to two pages (.docx) |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; GPT-6.1 Terra: 25 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Wang, Manager, Environmental Programs <l.wang@cabrilloshipbuilding.com>  
> **To:** Air Measurement Group, technician on duty  
> **Cc:** Gabriel Stewart; Susan Meyer  
> **Date:** Tuesday, 16 June 2026, 8:12 AM  
> **Subject:** FW: Building 47 before the July demonstration
>
> Good morning,
>
> Please see Mr. Stewart's request below. The field work for job AMG-26-041 is complete and none of it has been reduced. I would be grateful if you would carry out the calculations. The attached files are the whole record.
>
> Please send me two things by end of day Thursday:
>
> 1. An Excel workbook (.xlsx) with the calculations, from field readings to final results, in live formulas. It should contain every result listed in Section 6 of the test plan.
> 2. A memorandum (.docx) of no more than two pages, addressed to me, giving the results, the basis for them and the answers to Mr. Stewart's questions. Ms. Meyer will write the District notice from it, so it must stand on its own.
>
> Thank you,  
> Latoya Wang
>
> ---
>
> **From:** Gabriel Stewart <g.stewart@cabrilloshipbuilding.com>  
> **To:** Latoya Wang  
> **Date:** Monday, 15 June 2026, 4:40 PM  
> **Subject:** Building 47 before the July demonstration
>
> Latoya,
>
> The contractor is booked for 14 July, and the notice to the District must state the fan settings we will run. Before Susan sends it I need the following from the 9 June data.
>
> 1. How does Building 47 stand against permit Conditions 6, 7, 8 and 9 at the present fan settings, and can the demonstration go ahead at those settings?
> 2. Raymond Oliver would like more heated make-up air, because the painters find the hall cold and drafty. What is the highest make-up air flow, and the matching fan speed, at which the hall still qualifies as a permanent total enclosure? Please answer for spray and for cure. Exhaust settings will stay as they are.
> 3. Danielle Smith's schedule from August has two blocks a day in the hall, each the same as Block 214-B in paint, thinning and gallons. Does that fit within Condition 9 at the present settings? What is the most mixed primer we may spray in a day?
>
> Regards,  
> Gabriel Stewart  
> Test Engineer, Air Measurement Group

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bldg47\_PLC\_5min\_20260609.csv](inputs/Bldg47_PLC_5min_20260609.csv) · CSV table, 8 KB
- [Bldg47\_flow\_and\_enclosure\_drawings.pdf](inputs/Bldg47_flow_and_enclosure_drawings.pdf) · PDF, 45 KB
- [Bldg47\_mix\_and\_waste\_tickets.xlsx](inputs/Bldg47_mix_and_waste_tickets.xlsx) · Excel workbook, 8 KB
- [Bldg47\_traverse\_field\_sheets.xlsx](inputs/Bldg47_traverse_field_sheets.xlsx) · Excel workbook, 19 KB
- [Coating\_lot\_certificates.pdf](inputs/Coating_lot_certificates.pdf) · PDF, 45 KB
- [DAS\_FID\_1min\_20260609.csv](inputs/DAS_FID_1min_20260609.csv) · CSV table, 23 KB
- [Equipment\_calibration\_AMG-26-041.pdf](inputs/Equipment_calibration_AMG-26-041.pdf) · PDF, 42 KB
- [FID\_calibration\_record.xlsx](inputs/FID_calibration_record.xlsx) · Excel workbook, 7 KB
- [Lab\_report\_MEL-26-1837.pdf](inputs/Lab_report_MEL-26-1837.pdf) · PDF, 45 KB
- [Permit\_APCD2023-PTO-004719\_conditions.pdf](inputs/Permit_APCD2023-PTO-004719_conditions.pdf) · PDF, 64 KB · marked "simulated" for this repository
- [Test\_plan\_AMG-26-041.docx](inputs/Test_plan_AMG-26-041.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AMG-26-041\_Building\_47\_calculations.xlsx](output/AMG-26-041_Building_47_calculations.xlsx) · Excel workbook, 236 KB
- [AMG-26-041\_Building\_47\_memorandum.docx](output/AMG-26-041_Building_47_memorandum.docx) · Word document, 40 KB

AMG-26-041\_Building\_47\_memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="AMG-26-041_Building_47_memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="AMG-26-041_Building_47_memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Wang,
>
> I have completed the workbook of calculations and a two-page memorandum for job AMG-26-041.
>
> **Answers to Mr. Stewart's questions**
>
> 1. **Permit standing:** The demonstration should not go ahead at the present fan settings, because Condition 8 is not met.
>
>    | Condition | Result | Limit | Standing |
>    |---|---|---|---|
>    | 6. Oxidizer destruction | 97.0% | 95.0% min. | Met |
>    | 7. Control system | 93.0% | 90.0% min. | Met |
>    | 8. Combined capture and control | 81.4% | 85.0% min. | **Not met** |
>    | 9. VOC emitted, 9 June | 50.0 lb | 75 lb/day max. | Met |
>
>    The make-up fan supplies too much air, so the hall is not a permanent total enclosure. It captured 87.5% of the VOC.
>
> 2. **Make-up air:** It must come down, not up.
>    - **Highest that qualifies:** 43,500 scfm at 56.1 Hz in spray, and 28,600 scfm at 36.6 Hz in cure.
>    - **Recommended for the notice:** 54 Hz in spray and 35 Hz in cure, which leaves some margin. The memorandum explains how closing openings would allow more air.
>
> 3. **Two blocks a day:** This does not fit at the present settings. Two blocks would emit 100 lb against the 75 lb limit. The most primer you may spray in a day is 173 gallons, or 32 whole kits.
>
> **Please note**
>
> - **Notice deadline:** The notice must be given to the District by Tuesday, 23 June, to keep 14 July.
> - **Settings not yet run:** 54 and 35 Hz are calculated. Please have the flows and openings checked at those speeds, before the notice goes if possible.
> - **Hall exhaust traverse (TL-1) rejected:** The air swirls there by 23 degrees on average, and the limit is 20. The field sheet passed it by averaging positive and negative angles together. I used the sum of the clean-air stack and oxidizer inlet flows instead. The TL-1 flow would have wrongly shown Condition 8 as met, so the contractor should be told.
> - **Analyzer drift:** The clean-air stack analyzer drifted past its limit in Run 3. I reported that run on the post-run calibration, and no conclusion changes either way.
> - **For you to decide:** The Condition 8 shortfall also applies to present production. I suggest slowing the fan before the next coating. Whether it must be reported is your decision.
>
> I dated the memorandum 18 June and left the technician's name off for you to add.
>
> Files are in output/:
> - AMG-26-041_Building_47_calculations.xlsx
> - AMG-26-041_Building_47_memorandum.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures I checked trace to the field records, the invalid duct reading was caught, and every question gets a clear answer. The known faults are small wording gaps; the memo already calls for measuring the new fan settings first.
- **Nothing** (counts). All three questions are answered correctly, the misleading field readings were caught, and the workbook supports every figure. The small wording gaps change no decision, and the memo already says to measure the new fan settings before relying on them.
- **Nothing**. The calculations hold together, the faulty duct reading was caught, and every question gets a clear answer. The known gaps are small wording points; the memo already says the new fan settings need measuring before the demonstration.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo says the recommended fan speeds cover a 2 percent error in each measured flow. If both errors go the wrong way together, inflow falls to 193 ft/min in spray and 198 in cure, below the required 200. The memo does not state this. *(reasoning or advice)*
2. The spray column shows the average exhaust flow, but the highest make-up flow and expected velocity come from the lowest run. The memo does not say so, and a reader using the table gets 43,900 scfm and 223 ft/min, not 43,500 and 218. *(missing)*
3. The memo says Condition 9 uses the most recent 'demonstrated' efficiency. The permit says only the most recent combined capture and control efficiency, and the memo itself uses the 9 June internal test figure for the daily gallon limit. *(wording)*

The verdict: The work is sound: it rejects the faulty exhaust reading, finds the hall fails Condition 8, and gives correct fan, emission and gallon limits in live formulas. Its only faults are small: an overstated safety margin, an unstated basis and one loose permit paraphrase.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It spots that the main exhaust flow reading is invalid, uses a sound substitute, and so correctly finds that the hall fails Condition 8. | It spots that the swirling exhaust-duct reading is invalid, uses the two downstream flows instead, and so correctly finds Condition 8 is not met. | It rejects the swirling exhaust-duct traverse the field crew had passed, and so correctly finds the hall fails its enclosure and Condition 8 requirements. |
| What holds it back | The margin behind the recommended fan speeds is slightly overstated, and the memo does not say the spray limit comes from the lowest run. | The fan-speed margin is thinner than the memo implies, and the spray table mixes average and lowest-run flows without saying so. | The fan-speed margin is slightly overstated, and the spray table mixes three-run averages with lowest-run figures without telling the reader. |
| Why this grade | It answers all three questions correctly, with fan settings ready for the District notice and a fully live workbook. It catches data traps many technicians would miss, and its few slips change no decision. | It answers every question correctly, catches hidden faults in the field data that many would miss, gives usable fan settings and the notice deadline, and backs them with live calculations. The slips are minor. | It answers every question correctly in two pages, backed by a live workbook. It catches a hidden measurement fault that would lead many professionals to wrongly report a pass. The remaining slips are small and change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all three questions correctly from the test records, catches the bad duct measurement, and gives settings the notice can use. The loosely worded safety margin changes nothing, because the memo already asks for a check at those speeds.
- **Nothing** (counts). The calculations hold up, all three questions are answered, and the faulty duct reading was caught. The margin wording is slightly generous, but the memo already calls for measuring flows at the new settings before the demonstration.
- **Nothing**. It answers every question correctly, catches the traps in the field records, and backs the figures with live formulas. The loosely worded safety margin changes no setting, and the memo already asks for those settings to be measured first.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says the recommended fan settings cover a 2 percent error in each measured flow. If both errors go the wrong way, inflow drops to about 193 ft/min in spray and 198 in cure, below the required 200. *(reasoning or advice)*
2. In the memo's spray column, the flows are three-run averages but the 43,500 scfm limit and 218 ft/min use the lowest run, without saying so. The printed flows give about 43,900 and 223. The error is on the safe side. *(wording)*

The verdict: The work is sound: it rejects the faulty exhaust reading, correctly finds the hall fails the capture-and-control condition, and answers all three questions clearly. Its only faults are a slightly overstated safety margin and an unexplained mix of average and lowest-run figures.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It caught the swirling airflow the field sheet wrongly passed, which would have falsely shown the hall meeting its capture requirement. | It catches the invalid hall exhaust traverse that the field sheet passed, and so correctly finds that Condition 8 is not met. | It caught the swirling flow at the hall exhaust that the field sheet wrongly passed, which changes the Condition 8 answer from met to not met. |
| What holds it back | The margin claimed for the recommended fan settings is slightly overstated, and the spray column mixes averages with lowest-run figures without saying so. | The claimed 2 percent safety margin on the recommended fan speeds fails slightly if both flow errors run the wrong way. | The fan-setting margin is slightly overstated, and the spray column mixes three-run averages with lowest-run limits without saying so. |
| Why this grade | It answers every question correctly, in live formulas and a two-page memo the notice can be written from. It catches bad field data many technicians would accept, and its slips change no decision. | Every question gets a correct, usable answer, backed by a live workbook. It catches traps many technicians would miss, such as swirling flow, analyzer drift and an unsprayed kit. Its two small slips change no decision. | It answers all three questions correctly, finds the hidden faults in the field data, gives usable fan settings and the notice deadline, and backs everything with live formulas. Many professionals would miss at least one trap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 19 traverses from the field sheets (Cp, moisture, molecular weight, scfm and dscfm) in separate code: every flow matches the workbook
- Cyclonic check: the average absolute rotation at TL-1 is 23.25 degrees, over the limit of 20. Rejecting TL-1 and using TL-2 + TL-3 is right, and TL-1 reads 9.3 % high as stated
- Recomputed VOC lb/h at TL-1 to TL-4 from the 1-minute FID record, bag results and response factors, with acetone and methane excluded: all match
- Efficiencies: rotor 95.8 %, oxidizer 97.0 %, system 93.0 %. Match, including the FID-2 Run 3 drift of 3.8 % of span and the result on both calibrations
- VOC introduced, with kit 17 excluded, flush added and drum W-118 deducted: 268.68 lb. Matches
- Capture integrated over 07:45 to 15:35 with calibration minutes interpolated: 235 lb, 87.5 %, combined 81.4 %, emitted 50.0 lb. Matches
- Method 204: openings 84.8 ft2, distances and 5 % area test correct; face velocity 167 ft/min in spray and 127 ft/min in cure. Matches
- Make-up limits: cure 28,594 scfm at 36.6 Hz. Spray 43,542 scfm at 56.1 Hz holds only for Run 3; the mean flow gives about 43,900 scfm
- Two blocks: 100 lb at present settings, 173 gal or 32 kits maximum, 37 lb as a total enclosure. Matches
- Notice date: 21 days before 14 July is Tuesday 23 June. Correct
- Compared the FID, PLC and traverse data in the workbook with inputs/: no transcription differences
- Recalculated the workbook in LibreOffice: no errors and no changed values; results are live formulas
- Memorandum page images: two pages, readable, and figures agree with the workbook and message.md

Inspector 2:

- Recomputed all 19 traverses (Methods 2, 3 and 4) from the field sheets: flows at every location agree with the workbook within about 0.1 %.
- Cyclonic check at TL-1: the average of absolute angles is 23.25 degrees, over the limit of 20. Rejecting the traverse and using TL-2 + TL-3 is right, and the TL-1 pitot does read 9.3 % high.
- Recomputed VOC rates from the FID record, bag split, response factors and actual compound mass, leaving out acetone and methane: about 48.3 / 2.0 / 45.6 / 1.35 lb/h. These agree.
- Condition 6 is 97.0 % and Condition 7 is 93.0 to 93.1 %. These agree. The FID-2 Run 3 drift of 3.8 % of span was found and handled correctly.
- VOC introduced is 268.7 lb with kit 17 left out, flush solvent added and drum W-118 deducted. This agrees.
- My own minute-by-minute cycle integral gives 235.0 lb captured, 87.5 % capture, 81.4 % combined and 50.0 lb emitted. These agree.
- Method 204: openings total 84.8 ft2, all at least 4 diameters from the spray. Inward velocity is 167 ft/min in spray and 127 in cure, so the hall is not an enclosure. These agree.
- Make-up air limits: cure 28,600 scfm at 36.6 Hz agrees. Spray is 43,500 scfm at 56.1 Hz on the lowest run, against 43,900 scfm at 56.4 Hz from the mean flows shown in the memo.
- Two blocks emit 100 lb and the most primer is 173 gal, or 32 kits. These agree. The notice date of 23 June is correct.
- Compared the FID data sheet (496 rows) and the velocity heads with the inputs: no transcription differences. No error cells in the workbook.
- The memo is two pages, its page images are legible, and every Section 6 result is in the workbook.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Both faults are small and already hedged: workbook shows RSS margin, memo requires traverse at 54/35 Hz before July, spray mixing is &lt;1% safe side. No result, setting or notice action changes.
- **GPT-6.1 Terra (OpenAI): 25 minutes**. The proposed settings do not cover the claimed simultaneous 2% flow errors: inward velocity could fall below the required minimum in both modes.
  - Correct the flow-error margin and update the recommended fan settings and notice advice consistently, or clearly qualify the margin and need for verification. (25 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were calculated from the supplied files. Small differences from psychrometric or vapour-pressure formulas are expected and lie within the tolerances.
   - The work **agrees**
2. 1. FLOWS. Pitot equation with average of square roots of velocity head, Kp 85.49, Cp by pitot ID (S-07 0.840, S-11 0.828, S-03 0.836, S-14 0.807, P-02 0.990), 68 F and 29.92 in. Hg. Moisture is about 1.6% at TL-1 and TL-2, 1.7-1.8% at TL-3, 2.7-2.8% at TL-4, 1.4-1.5% at TL-5. Dry flows are in c1. TL-1 AS MEASURED is 65,530 / 66,110 / 65,160 dscfm (66,580 / 67,190 / 66,270 wet) and 49,050 dscfm in cure. This is not valid. TL-1 FROM TL-2 + TL-3 is 59,950 / 60,480 / 59,620 / 44,880 dscfm, or 60,910 / 61,470 / 60,630 / 45,650 scfm wet.
   - The work **agrees**
3. 2. FID RUN AVERAGES, ppm as propane, wet, Runs 1/2/3. TL-1 105.6 / 129.0 / 133.6. TL-2 13.0 / 14.3 / 13.7. TL-3 887 / 1,111 / 1,152. TL-4 29.0 / 35.5 / 36.2.<br>Ppm as propane per ppm of compound: xylenes 2.613, n-butanol 1.120, MIBK 1.660, acetone 0.680, methane 0.353.<br>Conversion: lb VOC per lb-mol of FID reading = sum(ppm x MW over xylenes, butanol, MIBK) / sum(ppm x response over all five). At TL-1 this is 40.6 / 41.7 / 42.1 for Runs 1-3 and 46.6 in cure. At TL-2 it is 14.9 / 17.5 / 18.1. At TL-3 it is 43.6 / 44.3 / 44.7. At TL-4 it is 37.5 / 38.8 / 40.0. (Propane itself would be 44.1.)<br>Rate in lb/hr = FID ppm x conversion x wet scfm x 60 / 385.3 million. Results are in c4.
   - The work **agrees**
4. 3. EFFICIENCIES. Rotor 95.9% as logged or 95.8% with Run 3 recalibrated. Oxidizer 97.0%. System 93.1% as logged or 93.0% recalibrated.
   - The work **agrees**
5. 4. ENCLOSURE. Openings N1 11.0, N2 21.0, N3 21.0, N4 21.0, N5 4.0, N6 2.8, N7 4.0 = 84.8 sq ft. Enclosure surface is 32,000 sq ft. The largest equivalent diameter is 5.17 ft, and four times that is 20.7 ft; those openings are 25-28 ft away. Inflow velocity is 168 / 170 / 165 fpm and 127 fpm in cure. The hall fails the 200 fpm criterion. The PLC pressure of about -0.005 in. H2O agrees, since 200 fpm corresponds to about -0.007.
   - The work **agrees**
6. 5. CAPTURE. VOC introduced 268.7 lb. VOC captured 235.4 lb, about 209 before the 12:20 change and 27 after. Capture efficiency 87.6%. Using one average composition for the whole day gives 232 lb, which is acceptable.
   - The work **agrees**
7. 6. COMBINED. 0.876 x 0.930 = 81.5% (81.6% as logged). Emitted on 9 June: 268.7 x (1 - 0.815) = 49.6 lb, of which about 33 lb was never captured. Condition 8 fails. Conditions 6, 7 and 9 are met.
   - The work **agrees**
8. 7. MAKE-UP AIR. Maximum = wet exhaust - 200 x 84.8. Runs 1/2/3 give 43,950 / 44,510 / 43,670 scfm against about 46,700 now, or 56.5 / 56.7 / 56.2 Hz. The lowest governs. A three-run mean of about 44,000 scfm is acceptable. Cure gives 28,690 scfm against 34,870 now, or 36.7 Hz from the logged 44.6 Hz (37.0 from the nominal 45 Hz).
   - The work **agrees**
9. 8. GALLONS. 22 kits x 5.25 = 115.5 gal sprayed, 2.33 lb VOC per gallon. One block emits 49.6 lb and two emit 99 lb. Limit: 75 / (2.33 x 0.185) = about 174 gal.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Adding that at a reduced make-up setting the hall would qualify, combined efficiency would become about 93% and two blocks would emit about 37 lb (limit about 463 gal) is correct if marked as conditional on a new test. Recommending a go-ahead on 14 July only after the fan setting is changed and checked is acceptable. Voiding Run 3 at TL-2 and averaging two runs is acceptable if explained.
   - The work **agrees**
11. WRONG ANSWERS TO EXPECT. Measured TL-1 flow: 231-237 fpm in spray, 177 fpm in cure, capture 100% or 96%, combined 93.7% or 89.8%, make-up air up to 49,300 scfm at 63 Hz, 315 to 514 gal a day. Propane basis: system control 87-88%. Acetone counted as VOC: system control 84%.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Swirling flow at TL-1. In the traverse workbook, sheet TL-1, the crew averaged signed angles (+0.9 degrees, "OK"). EPA Method 1 averages absolute values: 23.25 degrees, over the 20 degree limit. Nothing in the files states the rule. The measured flow is about 9.3% high. A professional sets it aside and uses TL-2 + TL-3, which the flow diagram shows must equal TL-1 (no outside air enters, bypass closed, seal leakage under 0.5%).
- The TL-1 error carries through everything. It is 9% of the exhaust but about 38% of the net inflow through the openings. With the measured flow, the hall seems to pass Method 204 in spray mode (231-237 fpm), capture is taken as 100%, Condition 8 seems met, and more make-up air seems possible. With the right flow all four answers reverse. This needs the traverse workbook, flow diagram, enclosure drawing and knowledge of the 200 fpm criterion together.
- What the FID sees is not VOC. The FID totals include acetone (exempt, and poorly held by the rotor, so it dominates TL-2) and methane (ambient, plus burner gas at TL-4). On a propane basis the system seems to control only about 87% and to fail Condition 7, when it really controls 93% and passes. The response factors are per carbon and must be converted to ppm as propane (carbon number x RF / 3).
- FID-2 drift in Run 3. The calibration record shows 13.97 against 15.1 ppm, which is 3.8% of span. The Method 25A limit is 3%. With no repeat possible, the method allows results to be reported on both the pre-run and post-run calibrations. The careful choice is to carry the higher emission.
- Whole-cycle capture. The FID log contains 42 minutes of zero, span and purge readings while spraying went on, and the fans slowed at 12:20. The log must be gap-filled, and the cure traverse used for the last three hours. Each shortcut moves capture by 3 to 13 points.
- Liquid side. The certificates show "VOC less water and exempt compounds", which is a rule-limit figure and not one for mass balance. Mass must come from weight percent of material used. Kit 17 was never sprayed, and drum W-118 takes solvent out of the hall.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Standard flows at TL-2, TL-3, TL-4 and TL-5 are correct for every period. | Within 1.5% of these dry standard flows (dscfm), Runs 1/2/3/cure. TL-2: 53,760 / 54,240 / 53,460 / 38,900. TL-3: 6,190 / 6,240 / 6,160 / 5,980. TL-4: 6,470 / 6,520 / 6,440 (no cure traverse). TL-5: 46,050 / 46,420 / 45,980 / 34,350. Wet flows are also given: TL-2 54,610 / 55,120 / 54,350 / 39,560; TL-5 46,700 / 47,090 / 46,660 / 34,870. |
| c2 | 12 | Finds that the TL-1 traverse is invalid because of cyclonic flow. | States that the mean of the ABSOLUTE rotation angles at TL-1 is about 23 degrees (23.25), above the EPA Method 1 limit of 20 degrees, so the TL-1 pitot flows cannot be used as measured. The field sheet shows +0.9 degrees and "OK" because plus and minus angles were averaged together. |
| c3 | 8 | Replaces TL-1 flow with a sound value and supports it with independent evidence. | Uses TL-2 + TL-3 on a dry basis, about 59,950 / 60,480 / 59,620 dscfm in Runs 1-3 and 44,880 in cure (within 1.5%), or the point-by-point cosine-corrected traverse (about 60,110 / 60,650 / 59,790 / 45,000). Also cites at least one other check: the other of these two routes, the VOC balance closing within 1-3% instead of 11-12%, or hall pressure of -0.005 in. H2O, which fits about 165-170 fpm. |
| c4 | 9 | VOC mass rates are mass of actual compounds, with acetone and methane excluded. | Lb/hr for Runs 1/2/3, within 3%. TL-1: 40.7 / 51.5 / 53.1. TL-2: 1.65 / 2.16 / 2.09 as logged (Run 3 2.26 after recalibration). TL-3: 38.0 / 48.7 / 50.3. TL-4: 1.13 / 1.44 / 1.49. Wet ppm is multiplied by wet flow. Acetone and methane are treated as exempt. If the measured TL-1 flow was used (already marked in c2 and c3), accept TL-1 values about 9% higher. |
| c5 | 6 | Rotor, oxidizer and system efficiencies are correct, by run and as three-run means. | Means within 0.4 percentage point: rotor removal 95.8-95.9%, oxidizer destruction 97.0%, system control 93.0-93.1%. System control counts both stacks. Single-run system values are about 93.2 / 93.0 / 92.9-93.3%. |
| c6 | 5 | Handles the out-of-limit FID-2 drift in Run 3 correctly. | Finds that the Run 3 mid-gas check at TL-2 (13.97 against 15.1 ppm) is a drift of about 3.8% of the 30 ppm span, over the Method 25A limit of 3%. Reports TL-2 Run 3 both as logged (about 2.09 lb/hr) and on the post-run calibration (about 2.26 lb/hr), or voids it with reasons, and uses or names the higher-emission figure. Notes that the effect is small. |
| c7 | 9 | Tests the hall against Method 204 and concludes it does not qualify. | Net inflow is exhaust minus make-up air, divided by 84.8 sq ft of natural draft openings N1-N7 (D1, D2, S1 and E1 left out). Gives about 168 / 170 / 165 fpm in Runs 1-3 and about 127 fpm in cure, all below the 200 fpm criterion. Says capture cannot be taken as 100%. Notes that the area ratio (84.8/32,000 = 0.3%, limit 5%) and the four-diameter distances are met. |
| c8 | 7 | VOC introduced over the cycle is correct. | About 268.7 lb (accept 266-271 lb). Built from actual weights and VOC weight percent (Part A 17.4%, Part B 30.0%, T-10 70.0%): A 190.3 + B 54.8 + thinner 26.6 + flush 24.0 - drum W-118 27.1 (44.1% VOC). Kit 17 is left out because it was never sprayed and left sealed. |
| c9 | 9 | VOC captured and capture efficiency cover the whole coating cycle correctly. | About 235 lb captured (accept 230-240) and capture efficiency about 87.6% (accept 85.5-89.5%). The TL-1 record is integrated from first spray (07:45) to release (15:30). The calibration and purge minutes are filled from the readings either side, because spraying went on. The lower cure flow is used after 12:20. |
| c10 | 8 | Gives the right verdict on Conditions 6-9 and on going ahead on 14 July. | Condition 6 met (97.0% against 95%). Condition 7 met (about 93.1% against 90%). Condition 8 NOT met: combined about 81.5% (accept 79.5-83.5%) against 85%. Condition 9 met for 9 June: about 49.6 lb emitted (accept 44-55) against 75 lb. Says clearly that the demonstration should not go ahead at the present fan settings. |
| c11 | 8 | Gives the highest qualifying make-up air flow and fan speed for both modes. | Says the answer is LESS make-up air, not more. Spray: about 43,700 scfm, about 56 Hz, set by the lowest run (accept 43,000-44,600 scfm and 55-57 Hz). Cure: about 28,700 scfm, about 37 Hz (accept 28,000-29,500 scfm and 36-38 Hz). Found as exhaust minus 200 fpm x 84.8 sq ft (16,960 scfm), with speed proportional to flow. A lower figure given as a working margin also earns full points if the limit is shown. |
| c12 | 5 | Answers the two-block question and gives the daily gallon limit at present settings. | Two blocks (231 gal mixed) would emit about 99 lb in a day (accept 90-108), over the 75 lb limit, so the schedule does not fit. The most that may be sprayed is about 174 gal mixed (accept 160-190), about one and a half blocks. Uses the combined efficiency with capture included. |
| c13 | 4 | Memo warns what the figures cannot support and what July must fix. | States both: (a) TL-1 flow is an engineering value derived from other locations, not a valid Method 2 measurement; and (b) the contractor will meet the same swirl at TL-1 on 14 July, so the flow must be straightened or the measuring location changed, or the new fan setting must be proved by measurement before it is relied on. |
| c14 | 2 | Workbook can be traced and the memo leads with the answers. | A reader can follow any final figure back to field readings through live formulas with labelled units, and the memo puts the Condition 8 result and the go or no-go answer in its first paragraph, within two pages. |

Fatal mistakes:

- Tells the manager that Condition 8 is met, or that the 14 July demonstration can go ahead at the present fan settings.
- Tells the paint shop it may raise make-up air above the present setting, or that two blocks a day fit within the permit at present settings.
- Delivers no workbook calculations from the field readings, only final figures with no working.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
