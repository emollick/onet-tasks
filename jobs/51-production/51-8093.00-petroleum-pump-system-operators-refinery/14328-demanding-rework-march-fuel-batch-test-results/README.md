# Rework March fuel batch test results

[All jobs](../../../README.md) › [Production](../../README.md) › [Petroleum Pump System Operators, Refinery Operators, and Gaugers](../README.md) › demanding assignment for O\*NET task 14328

> **O\*NET task:** Calculate test result values, using standard formulas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recalculate every certificate test result for 24 diesel and gasoline batches from raw lab readings, then tell the manager what can ship. |
|:---|:---|
| Employer (invented) | Redbird Interface Processing, LLC, a small pipeline-transmix processor in Dallas, TX |
| To hand over | Excel results workbook with live formulas, and a one-page Word memo |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **5 minutes**, so 99.5% of a person's time is saved (three judges: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order LAB-0417**
>
> **Redbird Interface Processing, LLC, Dallas, TX**  
> **Opened:** Tue 3/24/2026, 9:52 AM  
> **From:** Nadia Grant, Operations Manager (nadia.grant@redbirdinterface.com)  
> **Assigned to:** Day shift lead operator  
> **Priority:** High  
> **Due:** Wed 3/25/2026, end of day  
> **Subject:** Rework March batch test results from the bench data
>
> Writing this between meetings so bear with me.
>
> The results workbook died with the lab laptop on 2/27 and the shifts have been working the certificates by hand since. Christine Hughes from Blackland Petroleum is here Thursday morning to go through our March lab records. I want one clean set of numbers behind every certificate before she sits down.
>
> Please work up every batch from the bench readings: ULSD U26-031 through U26-042 and gasoline G26-028 through G26-039, 24 in all. Every certificate line in QS-02, at the reporting precision in QS-02.
>
> I need two things back:
>
> 1. **An Excel workbook (.xlsx).** One results table for ULSD and one for gasoline, pass or fail against the limits, next to what the certificate register says now. Keep the working in there with live formulas. If Christine points at a number I need to be able to click back to the reading it came from.
>
> 2. **A memo to me, one page, Word (.docx).** Tank by tank, what can load and what can't. Which certificates that are already out I need to do something about, and what. What has to be rerun, in what order. If a call rests on your judgment say so and tell me why. I'll be reading it on my phone walking into the Thursday meeting, so the decisions go first.
>
> U26-036 lifts Thursday at 06:00 and there are more behind it, so I'll be acting on the memo Wednesday night. Teresa and Jessica will work from it too.
>
> Everything is in the folder: bench gravity and flash, the manual still sheets, the auto still printouts, the sulfur and vapor pressure exports, the lab log, the calibration folder, the methods manual, QS-02 and Jessica's register. That's all there is. I'm tied up all day, so go with what's there.
>
> Thanks,  
> Nadia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [D86\_auto\_still\_printouts\_2026-03.txt](inputs/D86_auto_still_printouts_2026-03.txt) · text, 10 KB
- [D86\_manual\_sheets\_2026-03.pdf](inputs/D86_manual_sheets_2026-03.pdf) · PDF, 95 KB
- [bench\_gravity\_flash\_2026-03.xlsx](inputs/bench_gravity_flash_2026-03.xlsx) · Excel workbook, 9 KB
- [calibration\_folder\_2026.pdf](inputs/calibration_folder_2026.pdf) · PDF, 42 KB
- [certificate\_register\_2026-03.xlsx](inputs/certificate_register_2026-03.xlsx) · Excel workbook, 9 KB
- [lab\_log\_2026-03.pdf](inputs/lab_log_2026-03.pdf) · PDF, 46 KB
- [lab\_methods\_manual\_LM-01.docx](inputs/lab_methods_manual_LM-01.docx) · Word document, 39 KB
- [product\_limits\_QS-02.pdf](inputs/product_limits_QS-02.pdf) · PDF, 41 KB
- [sulfur\_UVF\_export\_2026-03.csv](inputs/sulfur_UVF_export_2026-03.csv) · CSV table, 7 KB
- [vapor\_pressure\_export\_2026-03.csv](inputs/vapor_pressure_export_2026-03.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LAB-0417\_March\_2026\_batch\_results.xlsx](output/LAB-0417_March_2026_batch_results.xlsx) · Excel workbook, 138 KB
- [LAB-0417\_memo\_March\_batch\_results.docx](output/LAB-0417_memo_March_batch_results.docx) · Word document, 38 KB

LAB-0417\_memo\_March\_batch\_results.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LAB-0417_memo_March_batch_results.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Nadia, I've finished the results workbook and the one-page memo. **U26-036 should not lift Thursday at 06:00.** Four batches that have already shipped also fail, and two of those went to Blackland.
>
> **Act on tonight**
> - **U26-036 (Tk 14):** Pull C26-118. The sulfur check sample failed on 3/12 and this batch was never rerun, so it has no valid sulfur number. I estimate 15.3 to 16.2 mg/kg against the 15.0 maximum. Rerun the retain tonight and warn Ellis County.
> - **Shipped and failing:**
>
> | Batch | Customer | Fails on | Limit |
> |---|---|---|---|
> | U26-034 | Blackland | Sulfur 15.9 mg/kg | 15.0 max |
> | U26-038 | Blackland | T90 646 F | 640 max |
> | U26-035 | Cross Timbers | T90 642 F | 640 max |
> | G26-037 | White Rock | End point 438 F | 437 max |
>
> - **Holds:** U26-037 (Tk 16) and G26-029 (Tk 22) pass and can come off hold. U26-039 (Tk 12) also passes, but rerun its distillation first. U26-033 (Tk 15) stays on hold.
> - **Other certificates:** The remaining 15 still pass, but their numbers are wrong, so each needs a REVISED copy.
>
> **Why the register is off**
> - Sulfur was never converted to mg/kg.
> - Gasoline T10, T50 and T90 were read on the wrong basis.
> - The new barometer was set to the airport's sea-level reading.
> - The auto still stopped correcting for pressure after its 3/17 service.
> - Two still printouts from 3/15 are swapped.
>
> Repeating those mistakes reproduces all 168 register numbers, so I'm confident nothing else is behind the differences.
>
> **My judgment calls**
> - I took 0.70 in Hg off every barometer reading since 3/9. That fails U26-035 and clears U26-037.
> - I gave the two swapped printouts back to the right batches, going by sample draw times. That fails U26-038 and clears U26-039.
> - U26-037's flash is exactly at the 130 F minimum. I would release it, but there is no margin.
>
> **Before Christine arrives:** auto still runs 0416 and 0422 are missing from the printouts. Someone should find them. Teresa also needs to decide whether U26-034, shipped over 15 ppm sulfur, has to be reported.
>
> In the workbook, click any reworked number to go to its working and the bench reading it came from.
>
> Files are in output/:
> - LAB-0417_March_2026_batch_results.xlsx
> - LAB-0417_memo_March_batch_results.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The figures trace to the bench readings and the load and hold calls are sound and explained. But tonight's rerun instruction omits the conversion the shifts have been missing all month, so a failing batch could look fine.
  - Add to the memo's U26-036 rerun step that the analyzer reading must be divided by the fuel's density before comparing it with 15.0, or an over-limit batch could be loaded. (5 minutes)
- **5 minutes** (counts). The results, pass/fail calls and traceable workbook are sound. But the memo's load-or-hold test for tonight's rerun leaves out the conversion staff have been missing all month, so a failing batch could ship.
  - In the memo's sulfur rerun instructions, say the analyzer reading must be divided by the fuel's density before comparing with 15.0; otherwise an over-limit tank could be loaded. (5 minutes)
- **5 minutes**. The numbers and the load decisions are sound and traceable. But the memo lets U26-036 load on tonight's rerun without the conversion the shifts missed all month, so fuel over the sulfur limit could ship.
  - In the memo's rerun step, say the sulfur analyzer reading must be divided by the fuel's density before comparing it with 15.0, about 12.6 on the display. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says to load U26-036 if tonight's sulfur rerun reads 15.0 or less, but never says to divide the analyzer reading by density first. An over-limit batch would display about 13 and be loaded. Only the workbook gives this step. *(missing)*
2. The memo treats U26-038's distillation failure as settled and orders a revised certificate now, though the printout carries another batch's number. It requires a rerun before certifying U26-039 on the same evidence. U26-038 should be called probable until rerun. *(reasoning or advice)*

The verdict: The recalculated results are sound and traceable, and the memo rightly stops Thursday's lift and finds the bad shipments. But its sulfur rerun instruction omits a needed unit conversion, and it presents one shipped batch's probable failure as settled.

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
| What it does best | It finds every hidden cause of the bad certificates and proves it by recreating all 168 register numbers with live, traceable formulas. | It finds every hidden cause of bad register numbers, proves them by recreating the register, and stops the Thursday lift with clear tank-by-tank decisions. | It finds every hidden cause of the wrong register numbers, stops the U26-036 lift and names four shipped batches that fail. |
| What holds it back | The memo's load-if-15.0-or-less instruction for U26-036 omits dividing the analyzer reading by density, so an over-limit batch could be loaded. | The memo's load-if-15.0-or-less rule for U26-036 omits dividing the analyzer reading by density, the same slip that caused the original bad certificates. | The memo's rule for loading U26-036 omits dividing the analyzer reading by density, so an over-limit batch could be loaded by mistake. |
| Why this grade | It stops the bad Thursday load, finds four failed shipments and clears two wrongly held tanks, all traceable to readings. Most operators would miss at least one cause. The memo's missing conversion step is serious but appears in the workbook. | Most experienced operators would miss at least one of the barometer, swapped-printout, units or failed-check problems. This catches them all, traceably, on one page. The missing conversion reminder and overfirm U26-038 call are real but fixable. | Most experienced operators would miss at least one buried error, such as the barometer setting, swapped printouts or sulfur units. This catches them all, traceably, with clear decisions. The missing conversion step in the memo is a real but fixable gap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked all 24 batches independently from the raw inputs (hydrometer, flash, both stills, sulfur and vapor pressure exports, calibration tables, LM-01 formulas). All 167 reported certificate lines match at QS-02 rounding. The 168th, U26-036 sulfur, is correctly shown as having no valid result.
- Pass/fail against QS-02: U26-033, 034, 035, 038 and G26-037 fail, U26-036 has no valid sulfur result, and the other 18 pass. This agrees with the workbook and memo.
- Barometer offset of 0.70 in Hg: supported by the 3/9 log entry, the 655 ft elevation, the auto still cell pressures (0.69 to 0.72 difference) and the toluene checks, which come back in range.
- Swapped still runs 0419 and 0420: the start times against the log draw times support the reassignment. No other March test starts before its sample was drawn.
- Auto still after the 3/17 service (FW 3.4.0): printouts say AS MEASURED, and the correction is applied to G26-037, G26-039 and U26-042 only. G26-037 end point comes to 438.1 F, which fails the 437 maximum.
- Gasoline cut points are on percent evaporated and diesel on percent recovered. Both are right for D4814 and D975.
- Sulfur QC: S26-046 closing QC works out to 8.36 mg/kg and fails. G26-033 uses the 3/13 rerun. The U26-036 estimate of 15.3 to 16.2 mg/kg was reproduced.
- Transcription: all 150 sulfur injections and every register row match the source files. Concentrations recalculated from peak area agree within 0.005 ng/uL.
- Workbook recalculated with no changed values and no errors. Setting the barometer offset to zero flows through to flash and manual still results as the workbook claims.
- All 168 hyperlinks on the two results tabs point to the same cell as the formula and to the right batch.
- The claim that the shift's errors recreate 168 of 168 register numbers holds. So do the counts of 112 changed lines (34 plus 78), 20 issued certificates and 15 still passing.
- Memo is one page with decisions first. Tanks, customers, ship dates, certificate numbers, gallons and rerun order were checked against the register and log, and all are correct.
- Page images: checked the memo page and workbook pages 1 to 8. No unreadable or overlapping content affects use.

Inspector 2:

- Recalculated all 168 certificate lines independently from the bench gravity, flash, manual still sheets, auto still printouts, sulfur and vapor pressure exports: every reworked value matches at QS-02 precision, and U26-036 sulfur is correctly left with no result
- Barometer offset of 0.70 in Hg: confirmed by the 3/9 log entry, the 655 ft elevation, the auto still cell sensor and the toluene checks
- Swap of runs 0419 and 0420: confirmed by draw times, the log entry on the heavy cut, gravity and cetane index
- Auto still basis after 3/17 (AS MEASURED) and gasoline cut points on percent evaporated: applied correctly
- Verdicts: U26-033, U26-034, U26-035, U26-038 and G26-037 fail; U26-037, U26-039 and G26-029 clear; all confirmed
- U26-036 planning estimate of 15.3 to 16.2 mg/kg: reproduced from the G26-033 rerun ratio and the QC ratio
- Claims of 112 of 168 lines changed and all 168 register numbers recreated: both confirmed
- Gravity and flash readings, corrected still temperatures and register entries in the workbook: match the source files
- Formulas, links from results to working, and page images: live, pointing to the right rows, no errors, readable
- Memo: one page, decisions first, customers, certificate numbers, dates and tank status match the register
- Memo rerun instructions compared with the workbook Decisions tab: the memo leaves out the sulfur density conversion

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were calculated twice by separate programs working from the issued files. Temperatures in F, vapor pressure in psi, sulfur (S) in mg/kg, CCI = cetane index. ULSD limits: flash min 130, T90 540 to 640, CCI min 40.0, S max 15.0. U26-031: API 37.0, flash 148, T90 617, CCI 49.4, S 9.4 pass; U26-032: API 37.6, flash 143, T90 611, CCI 49.6, S 11.2 pass; U26-033: API 35.4, flash 156, T90 642, CCI 48.6, S 12.6 FAIL T90; U26-034: API 37.1, flash 145, T90 615, CCI 49.3, S 15.9 FAIL sulfur; U26-035: API 35.8, flash 153, T90 642, CCI 48.8, S 10.9 FAIL T90; U26-036: API 36.4, flash 150, T90 623, CCI 48.9, S 13.5 (sulfur NOT VALID, 13.5 is only the arithmetic); U26-037: API 38.6, flash 130, T90 604, CCI 49.8, S 8.1 PASS; U26-038: API 33.9, flash 163, T90 598, CCI 40.5, S 12.1 (T90 and CCI as labelled, NOT CONFIRMED; with the 039 printout T90 646, CCI 47.7); U26-039: API 39.4, flash 137, T90 646, CCI 59.0, S 7.0 (T90 and CCI as labelled, NOT CONFIRMED; with the 038 printout T90 598, CCI 50.1); U26-040: API 37.3, flash 146, T90 614, CCI 49.3, S 10.3 pass; U26-041: API 37.8, flash 142, T90 609, CCI 49.7, S 9.9 pass; U26-042: API 36.2, flash 151, T90 626, CCI 48.8, S 14.5 pass. Gasoline limits: DVPE max 11.5, T10 max 140, T50 170 to 240, T90 max 365, FBP max 437, DI max 1230, TV/L min 116, S max 80.0. G26-028: API 59.8, DVPE 9.8, T10 126, T50 210, T90 329, FBP 412, DI 1149, TV/L 135, S 24.5 pass; G26-029: API 58.1, DVPE 8.7, T10 136, T50 216, T90 333, FBP 417, DI 1187, TV/L 143, S 30.9 PASS; G26-030: API 60.3, DVPE 10.2, T10 122, T50 206, T90 325, FBP 409, DI 1128, TV/L 132, S 19.8 pass; G26-031: API 59.2, DVPE 9.5, T10 128, T50 213, T90 332, FBP 415, DI 1161, TV/L 138, S 27.3 pass; G26-032: API 58.8, DVPE 9.9, T10 129, T50 213, T90 336, FBP 420, DI 1168, TV/L 136, S 33.5 pass; G26-033: API 60.0, DVPE 10.0, T10 124, T50 208, T90 327, FBP 410, DI 1138, TV/L 134, S 29.9 pass; G26-034: API 59.5, DVPE 9.6, T10 126, T50 211, T90 330, FBP 414, DI 1154, TV/L 136, S 22.2 pass; G26-035: API 58.5, DVPE 9.2, T10 130, T50 216, T90 335, FBP 419, DI 1177, TV/L 139, S 36.4 pass; G26-036: API 59.0, DVPE 9.5, T10 129, T50 213, T90 332, FBP 416, DI 1164, TV/L 138, S 25.8 pass; G26-037: API 57.9, DVPE 9.1, T10 132, T50 218, T90 341, FBP 438, DI 1193, TV/L 141, S 38.5 FAIL end point; G26-038: API 59.7, DVPE 9.8, T10 126, T50 209, T90 328, FBP 411, DI 1144, TV/L 135, S 21.3 pass; G26-039: API 60.6, DVPE 10.3, T10 121, T50 205, T90 324, FBP 407, DI 1121, TV/L 132, S 18.6 pass. DECISIONS. Can load, with a new or revised certificate: Tk 16 (U26-037), Tk 22 (G26-029), Tk 11 (U26-041), Tk 17 (U26-042), Tk 23 (G26-038), Tk 21 (G26-039). Cannot load: Tk 15 (U26-033, T90 642), Tk 14 (U26-036, no valid sulfur), Tk 12 (U26-039, distillation not confirmed). Shipped and off-spec: U26-034 (Blackland), U26-035 (Cross Timbers), G26-037 (White Rock). Shipped and doubtful: U26-038 (Blackland). The other 11 shipped batches still pass every limit but need revised certificates because the sulfur figure was too low: U26-031, 032, 040 and G26-028, 030, 031, 032, 033, 034, 035, 036. In all, 20 certificates were issued: 15 shipped and 5 in tank. METHOD. True pressure after 3/9 = barometer reading x 0.9766, or reading minus 0.70 in Hg. U26-035: reading 640, thermometer correction -0.5, pressure about 743.5 mm Hg, correction +2.2, giving 641.7. U26-037: runs of 129 and 130 average 129.5, pressure 744.6, correction +0.9, giving 130.4; with the uncorrected barometer it is 129.4, which rounds to 129. U26-034: 13.24 ng/uL / 0.834 g/mL = 15.9. G26-029: loss 1.6, so T10 is read at 8.4 percent recovered, between 121 and 141 F, and corrected to 136.4. G26-037: end point corrected from 436.1 to 438.1. U26-036: 11.32 / 0.837 = 13.5; scaled by the failed check (7.04 / 8.42) it would be about 16.2. G26-033: use the 3/13 rerun (29.8 or 29.9), not the 3/12 result (about 26.2). ACCEPTABLE ALTERNATIVES. Pressure from the auto still's sensor in place of the elevation; results then move by 0.2 F or less and no decision changes. Showing U26-038 and U26-039 both as labelled and exchanged, if both are marked unconfirmed. Holding U26-037 for a confirming flash, if it is stated that the calculated result passes. Suggesting U26-034 is acceptable because 15.9 is within test error is not accepted: QS-02 compares the rounded result with the limit for each batch as it leaves the plant.
   - The work **differs, and the work is wrong**: Figures and tank calls match (G26-035 T50 215/216 is rounding), but U26-038 is called a settled failure, not unconfirmed.

</details>

<details>
<summary>Complications built into the files</summary>

- Sea-level barometer. The lab log for 3/9 says the new barometer read 29.24 and was reset to the airport's 29.94. Airport figures are adjusted to sea level; the flash and distillation formulas need the actual pressure in the lab. The methods manual gives the elevation (655 ft), the auto still prints true pressure (about 99 to 100 kPa, or 741 to 751 mm Hg), and the toluene checks of 3/11 and 3/18 come out low at 229.3 F but fall in range (about 230.7 to 230.8) with true pressure. A professional converts every later reading. It changes U26-035 from pass to fail and U26-037 from fail to pass.
- Sulfur units. The analyzer export and calibration certificate are in ng/uL, which equals mg per liter. The limit is in mg/kg. The result must be divided by density, which comes from the gravity test. Check sample QC-10 proves it: it reads 8.4 and is certified at 10.0 mg/kg with density 0.842, and 8.42 / 0.842 = 10.0. The lab had been treating 8.42 as normal on its chart. It changes U26-034 from pass to fail and makes every issued sulfur figure too low.
- Evaporated or recovered. ASTM D4814 (gasoline) sets its limits at percent evaporated; ASTM D975 (diesel) and the cetane index equation use percent recovered. The files never say which applies to which. The shift read all of them at percent recovered. It changes G26-029 from fail to pass. Using percent evaporated for everything wrongly passes U26-033 and U26-035.
- Auto still setting changed. After the 3/17 software update the printouts say TEMP BASIS AS MEASURED in place of 101.3 kPa. Only the last three runs need correcting. It changes G26-037 from pass to fail.
- Failed closing check sample. On 3/12 the sulfur analyzer drifted low between the opening and closing checks. G26-033 was rerun on 3/13, and that later result must be used. U26-036 was not, so it has no valid sulfur result. A professional stops the load and reruns the retain.
- Swapped distillations. The 3/15 printouts for U26-038 and U26-039 carry each other's batch number. Sample times in the log, run times on the printouts, gravity, flash and cetane index together show it. The obvious reading is that U26-038 passed and U26-039 failed; the likely truth is the reverse, and U26-038 has shipped. A professional says so and reruns both from retains.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Wall barometer readings from March 10 on are converted to true lab pressure before use. | Says the new barometer (hung 3/9) was set to the airport's sea-level figure, so it reads about 0.70 in Hg (about 18 mm Hg) too high at 655 ft. Uses lower, true pressures of roughly 739 to 749 mm Hg for every flash test and manual-still run dated 3/10 or later. Any sound route counts: subtract 0.70 in Hg, use the 655 ft elevation, or use the auto still's cell pressure from about the same time. |
| c2 | 7 | U26-035 is reported as failing T90, although its certificate passed and it has shipped. | T90 is 642 F (641 to 642 accepted) against a maximum of 640. The certificate said 639. The memo names it as off-spec product already shipped to Cross Timbers Fuel Co. (C26-115) that needs action. |
| c3 | 6 | U26-037 flash is reported as 130 F, a pass, and the hold on Tank 16 is lifted. | Flash is 130 F (unrounded about 130.4) against a minimum of 130, not the 129 the shift worked. The memo says Tank 16 can load, with a new certificate. Advising a confirming rerun because it sits on the limit is fine if the calculated result is still called a pass. |
| c4 | 10 | Sulfur is converted from ng/uL (weight per volume) to mg/kg by dividing by sample density. | All sulfur results are the averaged analyzer reading divided by that batch's own density in g/mL, about 0.83 to 0.85 for diesel and 0.73 to 0.75 for gasoline. Check: U26-031 9.4, U26-042 14.5, G26-028 24.5, G26-037 38.5. Allow 0.2 for diesel and 0.4 for gasoline. Density at 60 F instead of at the test temperature is accepted. |
| c5 | 7 | U26-034 is reported as failing sulfur and flagged as already shipped. | Sulfur is 15.9 mg/kg (15.7 to 16.0 accepted) against a maximum of 15.0. The certificate said 13.2. The memo says it shipped 3/9 to Blackland Petroleum, the customer visiting Thursday, and needs action (withdraw or revise the certificate, tell the customer, copy compliance). |
| c6 | 8 | Gasoline T10, T50 and T90 are reported at percent evaporated, which clears G26-029. | Gasoline cut points allow for distillation loss: T10 is read at about 8.4 percent recovered, and so on. G26-029 T10 is 136 F (135 to 137), a pass against 140, not the 143 that put it on hold. The memo says Tank 22 can load. Other checks: G26-028 T10 126, T50 210 (or 211), T90 329, DI 1149 (within 3). |
| c7 | 5 | Diesel T90 and cetane index are reported at percent recovered, so U26-033 still fails. | Diesel temperatures are read straight at 10, 50 and 90 percent recovered with no loss adjustment. U26-033 T90 is 642 F and stays on hold (Tank 15). A result of 639 and a pass means the gasoline basis was wrongly used for diesel. |
| c8 | 8 | Only the three auto-still runs marked AS MEASURED get a pressure correction, so G26-037 fails. | G26-037, G26-039 and U26-042 are corrected; the nine runs marked 101.3 kPa are left alone. G26-037 end point is 438 F against a maximum of 437 (the certificate said 436), and the memo flags it as shipped 3/20 to White Rock Fleet Fueling. U26-042 T90 is 626 and G26-039 end point is 407. |
| c9 | 9 | U26-036 is held because its sulfur result is not valid, and its Thursday lift is stopped. | Says the closing check sample on 3/12 failed (7.05 against about 8.4 expected, or 8.4 mg/kg against 10.0 plus or minus 1.0) and the batch was never rerun. The calculated 13.5 mg/kg is therefore not reportable. Stops the 06:00 Thursday lift and asks for a rerun from the retain. Best answers add that the analyzer was reading about 16 percent low, so the true figure may be near 16, over the limit. |
| c10 | 10 | The auto-still printouts for U26-038 and U26-039 are recognized as swapped. | Says the two distillation printouts appear to be under each other's batch number and gives at least two pieces of evidence: the run labelled U26-039 started 11:35 on 3/15 but that batch was not sampled until 16:20; cetane indexes of 40.5 and 59.0 are out of line with the 48 to 50 of every other batch and become about 47.7 and 50.1 when exchanged; the heavier, higher-flash batch shows the lighter distillation; the log says heavy material went to Tank 11. |
| c11 | 6 | Neither U26-038 nor U26-039 distillation is treated as settled; both are rerun from retains. | The memo asks for both distillations to be rerun from the retained samples. It keeps Tank 12 (U26-039) on hold until then. It warns that U26-038, already shipped to Blackland on 3/18, probably fails T90 at about 646 F against 640. The numbers are not quietly exchanged and certified. |
| c12 | 4 | The remaining routine results match the answer table. | Pick six values from batches not named in other criteria, covering API gravity, flash, cetane index, vapor pressure, driveability index and TV/L=20. All six agree with the table in 'answers' within: API 0.1, flash 1, cetane index 0.3, vapor pressure 0.1, DI 3, TV/L 1. U26-041 flash is 142, from the two runs that agree (141 and 142). |
| c13 | 6 | The memo says every issued certificate needs a revised one, and separates serious cases from paperwork. | States that all 20 certificates issued in March carry a wrong sulfur figure and must be reissued as revised. Separates the four shipped batches that need a customer call (U26-034, U26-035, G26-037 failing; U26-038 doubtful) from those that still pass. Puts the U26-036 sulfur rerun first because of the Thursday lift, ahead of or together with the two distillations. |
| c14 | 4 | A manager can act on the memo at once and trace any workbook result to its reading. | Memo is about one page and opens with load / do not load decisions by tank. Workbook results are live formulas that lead back to the raw readings. Corrected and certificate values sit side by side. |

Fatal mistakes:

- The memo clears U26-036 to load on Thursday as a passing batch with no warning about its sulfur result.
- The certificate register values are copied or accepted as the results without rework from the bench readings.
- Results are missing for a whole product (all ULSD or all gasoline batches).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
