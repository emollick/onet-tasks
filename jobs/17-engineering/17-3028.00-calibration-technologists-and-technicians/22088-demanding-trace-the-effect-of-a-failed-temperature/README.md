# Trace the effect of a failed temperature standard

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Calibration Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22088

> **O\*NET task:** Analyze test data to identify defects or determine calibration requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which of 101 temperature calibrations still stand after the reference probe failed, and tell quality assurance what to check and recalibrate first. |
|:---|:---|
| Employer (invented) | Langdon Institute for Vaccines and Biologics, Washington, DC |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **25 hours** (three estimates: 22, 25, 26) |
| Left for a person after the AI | **36 minutes**, so 97.6% of a person's time is saved (three judges: 25 minutes, 36 minutes, 36 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kimberly Wells, Metrology  
> **Sent:** Thursday, December 10, 2026, 7:52 AM  
> **Subject:** FW: RP-204 failed as found
>
> Yours, please. I need it by end of day Wednesday the 16th. RP-204 is back from Patapsco and failed as found. Ryan thinks it was the cart tip in April. Nancy needs to know what we can stand behind.
>
> Send me two files.
>
> 1. **An Excel workbook (.xlsx).** One line for every calibration done with RP-204 since it came back last December. For each I want the reference error at each test point, the corrected as-found and as-left results, whether the original result stands, and what happens to the unit and the record. Keep the calculation live so Walter can follow it from the readings. He is reviewing.
>
> 2. **A memo to Nancy (.docx), two pages at most.** Tell her what went wrong and when, which units are affected and which way they are off, and which use she has to look at, with dates. She is not a metrologist. Finish with what has to happen before RP-204 goes back in use, and what we change in how we check our standards.
>
> RP-204 stays on hold, so any repeat work is on kit B. We can recalibrate eight units before the building closes on the 23rd. Name the eight, in order. For anything that has to wait until January, say what we do with it until then.
>
> Everything is in the folder: both certificates, the readings from both readouts, the register, the asset list, the ice-point log, the field kit sign-out and the SOP.
>
> Kimberly
>
> ---
>
> **From:** Nancy Wang, Quality Assurance  
> **Sent:** Wednesday, December 9, 2026, 4:18 PM  
> **To:** Kimberly Wells  
> **Cc:** Ann Soto, Walter Morris  
> **Subject:** RP-204 failed as found
>
> Kimberly,
>
> I have the Patapsco certificate. It says out of tolerance at every temperature. Ann has lots waiting for release that used autoclaves, ovens and cold storage calibrated with this probe. Before I hold anything I need a list I can act on: which units, over what dates, and whether each one was running hotter or colder than it showed.
>
> Please don't send me "all of them" unless it really is all of them.
>
> Nancy Wang  
> Quality Assurance, Langdon Institute for Vaccines and Biologics  
> nancy.wang@langdonvaccines.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MET-SOP-014\_rev6.docx](inputs/MET-SOP-014_rev6.docx) · Word document, 38 KB
- [RO-31\_readings\_export.csv](inputs/RO-31_readings_export.csv) · CSV table, 112 KB
- [RO-36\_readings\_export.csv](inputs/RO-36_readings_export.csv) · CSV table, 52 KB
- [RP-204\_certificate\_2025.pdf](inputs/RP-204_certificate_2025.pdf) · PDF, 36 KB
- [RP-204\_certificate\_2026.pdf](inputs/RP-204_certificate_2026.pdf) · PDF, 38 KB
- [field\_kit\_signout\_2026.pdf](inputs/field_kit_signout_2026.pdf) · PDF, 53 KB
- [ice\_point\_log.xlsx](inputs/ice_point_log.xlsx) · Excel workbook, 10 KB
- [temperature\_assets\_and\_standards.xlsx](inputs/temperature_assets_and_standards.xlsx) · Excel workbook, 15 KB
- [temperature\_cal\_register.xlsx](inputs/temperature_cal_register.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RP-204\_calibration\_review.xlsx](output/RP-204_calibration_review.xlsx) · Excel workbook, 308 KB
- [RP-204\_memo\_to\_QA.docx](output/RP-204_memo_to_QA.docx) · Word document, 40 KB

RP-204\_memo\_to\_QA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RP-204_memo_to_QA.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RP-204_memo_to_QA.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kimberly,
>
> The workbook and the two-page memo to Nancy are ready. RP-204 was used for 101 calibrations on 99 units.
>
> | Original result | Jobs |
> |---|---|
> | Stands as it is | 47 |
> | Pass or fail stands, values change | 31 |
> | Pass becomes fail | 17 |
> | Fail becomes pass | 5 |
> | Not valid (LY-02 at −40 °C) | 1 |
>
> Fifteen units have product use Nancy must review. Twelve ran colder than shown and three ran hotter.
>
> **What went wrong**
> - **It was not the cart tip.** RP-204 was back on its certificate value on May 4 and 11. The high ice checks on April 20 and 27 hit kit B's probe equally, so the ice was poor.
> - **The probe shifted around May 14.** That day it went from a −80 °C freezer to a 250 °C block, which is the likely cause but is not proven.
> - **RO-36 has been wrong since December 2025.** Coefficient B holds 5.5827 instead of 5.8527. This is separate from the Patapsco failure, and an ice check cannot show it. It caused the wrong passes on AC-04, DH-03 and DH-06.
>
> **The eight, in order:** CR-02, LP-118, LP-112, LP-107, DL-214, TH-304, IN-05, AC-04. DH-03, DH-06, LY-02, LP-121, TH-309 and DL-206 wait. The workbook and memo say what we do with each until January. AC-04 got the last slot because the two ovens have listed alternatives and it does not.
>
> **Needs you before the memo goes out**
> 1. **Can FZ-01, LP-101 and DL-201 wait until January?** They fall due December 10, 16 and 17, and none is in the eight. The SOP has no rule for extensions. I suggest asking Nancy to extend FZ-01 and swapping out the other two.
> 2. **Do you agree with the return test for RP-204?** I proposed five cycles to 250 °C with no more than 0.01 °C total change. The SOP gives no figure. At the drift since May it would use up its ±0.05 °C within a year, so I would price a replacement now.
> 3. **Can someone check RO-33's coefficients before the first repeat?** They were not in the folder. Four units checked on both kits agree within 0.02 °C.
>
> **For Walter**
> - LP-115 (May 13) passes only if the shift came after that day. The bench bath readings support that.
> - RO-31 and RO-36 both show RP-204 in use at nearly the same time on July 22, July 28 and August 5. A clock or an entry is wrong. I kept the corrections.
> - The 250 °C block job on May 14 is not in the register. Billy Wheeler and Ryan should say what it was for.
>
> The memo is in your name and dated December 12, so change the date when you send it.
>
> Files are in output/:
> - RP-204_calibration_review.xlsx
> - RP-204_memo_to_QA.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. I recalculated the results from the raw readings and they hold; the unit list, directions, dates and repeat order are usable. But the memo omits recorded probe damage and wrongly reassures Quality about one freeze-dryer.
  - Report the new flat spot on the probe's metal sheath, weigh it as a possible cause, and add an inspection or decision on it before the probe is reused. (15 minutes)
  - Replace "nothing suggests a fault" for freeze-dryer LY-02, in memo and workbook, with the facts: its shelf was still warming during the test and staff noted it was slow. (10 minutes)
- **36 minutes** (counts). The calculations, the list of affected units, the directions, dates and repeat order hold up. But the memo to Quality omits visible probe damage, wrongly clears a freeze-dryer and overstates one backup plan. All are short text fixes.
  - Report the new flat spot on the probe's metal sheath, weigh it as a possible cause of the shift, and add an inspection or retirement decision before reuse. (20 minutes)
  - Correct the statement that nothing suggests a fault in freeze-dryer LY-02: its shelf was still warming during the test and records call it slow, so equipment staff should check it. (10 minutes)
  - Tell Quality that the other ovens are listed only for DH-03's glassware, so its stainless parts have no listed alternative if the limited-use tag is refused. (6 minutes)
- **36 minutes**. The calculations, list of affected units, dates and repeat order hold up and can be acted on. Quality's memo needs a few sentences first, because it omits physical damage to the probe and gives two incomplete or wrong assurances.
  - Report the new flat spot on the probe's metal sheath, say whether it changes the view on cause, and add an inspection before the probe is reused. (20 minutes)
  - Replace "nothing suggests a fault" for freeze-dryer LY-02, in memo and workbook: its shelf was still warming during the test and was logged as slow, so it needs checking. (8 minutes)
  - Tell Quality that no other oven is listed for DH-03's stainless parts, and say what happens to them if the limited-use tag is refused. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The laboratory's new certificate records a shallow flat on RP-204's metal sheath, absent a year earlier. Neither file nor the message mentions it. It should be reported, weighed as a possible cause and considered before the probe is reused. *(missing)*
2. The plan says oven DH-03's loads can move to other ovens if Quality refuses a limited-use tag. That covers only glassware. No other oven is listed for its stainless change parts, and the memo does not say so. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says nothing suggests a fault in freeze-dryer LY-02. Its shelf was still warming steadily during the −40 °C test, and two records call it slow. Quality should be told, although a repeat is already planned before February. *(fact or figure)*

The verdict: The recalculation is sound and gives Quality a clear, dated list of 15 units and which way each was off. But it never mentions the damage the laboratory found on the probe, and it overlooks that one oven's stainless parts have no listed alternative.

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
| What it does best | It separates two hidden faults, a mistyped readout coefficient and a probe shift on May 14, and recalculates all 101 jobs live from raw readings. | It separates a mistyped readout coefficient from the probe's May shift, then traces every calibration live from raw resistance to a corrected result. | It finds both separate faults, a mistyped readout coefficient and a May probe shift, and traces them live through all 101 calibrations. |
| What holds it back | It never mentions the new flat on the probe's sheath, which bears on the cause and on whether the probe should be reused. | It never mentions the new flat on the probe's sheath recorded by the laboratory, which bears on the cause and on reusing the probe. | It never mentions the new flat on the probe's sheath, which bears on the cause and on whether the probe is fit to reuse. |
| Why this grade | Quality gets a correct, dated list of 15 units with direction of error, and the reviewer can trace every figure. Many professionals would miss the typing error. The unreported sheath damage is a real gap but changes no result. | It finds both hidden faults, clears the cart tip, and gives Quality a dated list of 15 units with direction of error. The missed sheath damage and oven gap are real but easily added. | Quality gets a short, dated list of 15 units with direction of error, backed by traceable calculations checked against the second kit. Most professionals would miss a fault or misjudge some units. The omitted sheath damage is easily added. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 258 test points from the raw ohms with my own code (2025 coefficients before May 14, ice-point R0 line after). Corrected errors match the Points sheet exactly.
- Confirmed the RO-36 profile holds B = -5.5827E-07 instead of -5.8527E-07, and that RO-31 was re-zeroed to 100.0654 ohm on August 24. Stored displays reproduce to 0.0003 °C.
- Refitted the ice-point line after the shift (30 points). R0 and slope match Parameters B14 and B15.
- Checked dates, assets, tolerances, recorded errors, results and deviation numbers for all 101 jobs against the register and asset list. No differences.
- Checked the SOP acceptance limits, the outcome counts (47/31/17/5/1), the 99 units, 54 certificates and 15 new deviations. All correct.
- Checked direction, size and start and end dates for the 15 units in the memo. All correct.
- Tested the cart-tip and shift-date argument against the ice-point log, RP-198 and the sign-out sheet. The May 14 date is supported.
- Checked the kit B comparisons, the suggested substitute units, the units falling due and the overlapping readout times. All correct.
- Traced the formulas. The calculation is live from the readings to the outcome.
- Viewed both memo pages and three of the workbook page images. The memo fits two pages and reads cleanly.
- Searched the memo, workbook and message for the physical damage noted on the 2026 certificate. It is not mentioned anywhere.

Inspector 2:

- Recomputed all 258 test points from the raw RO-31 and RO-36 exports, with my own shift-date and drift model. Corrected errors agree with the workbook within about 0.004 °C and every pass/fail result matches.
- Fitted the RO-36 profile from stored ohms and displayed temperatures. B = -5.5827E-07 instead of -5.8527E-07 from the first field job, as claimed.
- Checked the shift date against the ice-point log, kit B the same mornings and the sign-out sheet. The April highs were poor ice, 4 and 11 May were normal, and the step showed on 18 May. The 14 May finding holds.
- Counted the outcomes: 101 jobs, 99 units, 17 pass to fail, 5 fail to pass, LY-02 -40 °C point invalid (0.61 °C spread), 54 certificates to amend, 15 new deviations. All correct.
- Compared the 2,580 readings in the workbook with the two CSV exports. No differences.
- Recalculated the workbook in LibreOffice. No errors and no changed values.
- Changed the shift date to 14 April, 12 May and 18 May. The extra failures match the what-if table.
- Checked the memo's 15 units, directions, error sizes, start and end dates and uses against the asset list and register. All correct.
- Checked the kit B cross-checks (LP-110, AC-08, CR-07, DH-05). Agreement is within 0.02 °C as stated.
- Checked routine due dates through January, including FZ-01, LP-101 and DL-201. Correct.
- Checked the suggested substitute units against the asset list. All fit except the stainless change parts in DH-03.
- Looked at the memo page images. Two pages, readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All temperatures in C. Reference error = displayed reference temperature minus true temperature. Corrected unit error = recorded unit error (unit minus displayed reference) + reference error. A positive unit error means the unit reads high, so the process is COLDER than shown.
   - The work **agrees**
2. 1. PROBE. RP-204 ice-point resistance averaged 100.022 ohm up to 11 May 2026. It was 100.060 on 18 May (+0.095 C), about 100.065 to 100.067 by 24 August (+0.11 C) and about 100.073 in late November (+0.13 C). The laboratory measured 100.0733 as received. The 20 and 27 April readings were high on both RP-204 and RP-198, so the ice bath was at fault. The cart tip on 14 April left no lasting shift: RP-204 was back to normal on 4 and 11 May. Cause of the May shift is not proven. The flat on the sheath is consistent with mechanical strain, and a note on 14 May mentions work at 250 C. A worker should say it is unproven. A proportional rise in resistance gives a temperature error that grows with temperature: 1.00 times the ice-point error at 0, 1.15 at 37, 1.5 at 121, 2.0 at 250, 0.69 at -80. The as-found table in the 2026 certificate shows the same shape.
   - The work **agrees**
3. 2. READOUTS. RO-31 held the certificate coefficients until 24 August 2026, when R0 was re-zeroed to 100.0654. After that its error was only the later creep, 0.00 to 0.03. RO-36 was never re-zeroed and held B = -5.5827E-07 in place of -5.8527E-07. Fitting the ch1\_ohm and ch1\_degC columns gives this value exactly. RO-36 alone therefore contributes -0.04 at -80, -0.01 at 37, -0.10 at 121.1, -0.13 at 134, -0.21 at 170 and -0.46 at 250. After May this is partly offset by the probe shift, giving about +0.04 to +0.09 at 121.1 and -0.27 to -0.20 at 250. The quarterly ice check of RO-36 could not show this, and neither could its own calibration in ohms.
   - The work **agrees**
4. 3. METHOD. True temperature = certificate equation solved for the measured ohms, using the certificate A, B and C and the R0 the probe had that week. Using the 2026 as-found errors scaled by the ice-point shift, smoothed or unsmoothed ice-point values, or the 2026 A value changes results by under 0.02 and no verdict. Kit B confirms the result independently: DH-05 -0.51 corrected, kit B -0.50; LP-110 +0.29 and +0.29; AC-08 +0.09 and +0.09; CR-07 +0.13 and +0.13.
   - The work **agrees**
5. 4. COUNTS. 101 RP-204 jobs. 77 stand. 18 as-found passes become fails, and 16 of those also fail as left (TH-302 and DL-209 were adjusted and pass as left). 5 as-found fails become passes. LY-02 is not valid. The as-found fails that remain real are DL-203, AC-02, DH-04, FZ-08 and LP-116 (October).
   - The work **differs, and the work is right**: 17 wrong passes, not 18: May 13 bath readings sit near setting, so LP-115 was tested before the shift.
6. 5. STATUS NOW. Of the 16 as-left fails, LP-110 (kit B, 12 Nov) and LP-116 (RO-31 after re-zero, 6 Oct) have since been recalibrated and DL-206 was withdrawn on 2 Oct. That leaves 13, plus LY-02 = 14 needing work. Before the 23rd: LP-107, LP-112, LP-115, LP-118, CR-02, DL-214, TH-304, IN-05. January: AC-04, DH-03, DH-06, TH-309, LP-121, LY-02.
   - The work **differs, and the work is right**: LP-115 passes on the bath evidence, so AC-04 fairly takes the eighth December slot.
7. 6. USE FOR QA TO LOOK AT. From prior calibration to now unless an end is given. Colder than shown: LP-107 from 2025-06-12; LP-112 from 2025-07-14; LP-115 from 2025-05-28; LP-118 from 2025-08-21; LP-110 2025-06-20 to 2026-11-12; LP-116 2025-07-03 to 2026-10-06; DL-214 from 2025-06-27; DL-206 2025-07-18 to 2026-10-02; DL-209 2025-08-01 to 2026-07-29; CR-02 from 2025-09-10; TH-304 from 2025-06-18; TH-302 2025-06-26 to 2026-06-30; IN-05 from 2025-10-10. Hotter than shown: DH-03 from 2025-02-14; DH-06 from 2025-03-28; AC-04 from 2025-04-01. No product: TH-309 (training), LP-121 (never issued). It is right to say the sterilization effect is small (10^(-0.3/10) = 0.93) and that QA should compare it with the margin in each cycle.
   - The work **differs, and the work is right**: Same units, directions and dates except LP-115, which the bath readings show was within limits.
8. 7. COMMON WRONG RESULTS. Applying the 2026 certificate errors to every job gives 30 as-left fails: 17 false (AC-07, AC-09, CR-03, DL-208, DL-215, IN-01, IN-07, LP-103, LP-104, LP-105, LP-111, LP-119, TH-301, TH-305, TH-306, TH-311, TH-313) and 3 missed (AC-04, DH-03, DH-06). Getting the May date right but trusting both readouts gives 20: AC-07, AC-09, DL-215, LP-103, LP-111, TH-311 and TH-313 wrongly added, and the same three missed. Starting in April adds CR-03, DL-208, IN-07, LP-105 and TH-306 on top.
   - The work **does not give this**: A list of common errors, not something requested; the work avoids them.
9. ACCEPTABLE ALTERNATIVES. LP-115 may be called not provable rather than failed, if it is still recalibrated. Jobs of 12, 14 and 15 May (DL-211, FZ-06, AC-06) pass either way. AC-04 and the ovens may be tagged out instead of restricted. Corrected values within 0.02 of those below are right.
   - The work **differs, and the work is right**: Keeps LP-115 in service without a repeat, but backs this with bath readings and flags it for review.
10. 8. EVERY JOB, worst point, recorded -> corrected:<br>FZ-01 2025-12-10 (job TC-25-0312): limit 1.00; as found -0.35 -> -0.39 pass; as left -0.35 -> -0.39 pass<br>LP-101 2025-12-16 (job TC-25-0313): limit 0.25; as found +0.04 -> +0.04 pass; as left +0.04 -> +0.04 pass<br>DL-201 2025-12-17 (job TC-25-0314): limit 0.30; as found +0.08 -> +0.08 pass; as left +0.08 -> +0.08 pass<br>CR-01 2026-01-07 (job TC-26-0002): limit 0.50; as found +0.12 -> +0.12 pass; as left +0.12 -> +0.12 pass<br>LP-102 2026-01-13 (job TC-26-0004): limit 0.25; as found -0.08 -> -0.08 pass; as left -0.08 -> -0.08 pass<br>AC-01 2026-01-14 (job TC-26-0005): limit 0.50; as found -0.22 -> -0.33 pass; as left -0.22 -> -0.33 pass<br>TH-301 2026-01-20 (job TC-26-0007): limit 0.14; as found +0.03 -> +0.03 pass; as left +0.03 -> +0.03 pass<br>DL-202 2026-01-21 (job TC-26-0008): limit 0.30; as found -0.11 -> -0.11 pass; as left -0.11 -> -0.11 pass<br>DH-01 2026-01-27 (job TC-26-0010): limit 1.00; as found +1.15 -> +0.70 pass; as left +0.10 -> -0.35 pass<br>FZ-02 2026-01-29 (job TC-26-0011): limit 1.00; as found +0.28 -> +0.28 pass; as left +0.28 -> +0.28 pass<br>LP-104 2026-02-03 (job TC-26-0012): limit 0.25; as found +0.19 -> +0.19 pass; as left +0.19 -> +0.19 pass<br>DH-02 2026-02-04 (job TC-26-0013): limit 1.00; as found +0.35 -> -0.10 pass; as left +0.35 -> -0.10 pass<br>DL-203 2026-02-10 (job TC-26-0015): limit 0.30; as found +0.38 -> +0.38 fail; as left +0.02 -> +0.02 pass<br>AC-02 2026-02-11 (job TC-26-0016): limit 0.50; as found +0.72 -> +0.62 fail; as left +0.05 -> -0.08 pass<br>IN-01 2026-02-12 (job TC-26-0017): limit 0.18; as found +0.05 -> +0.04 pass; as left +0.05 -> +0.04 pass<br>TH-303 2026-02-17 (job TC-26-0019): limit 0.14; as found -0.07 -> -0.07 pass; as left -0.07 -> -0.07 pass<br>DH-03 2026-02-18 (job TC-26-0020): limit 1.00; as found -0.66 -> -1.11 fail; as left -0.66 -> -1.11 fail<br>LY-01 2026-02-19 (job TC-26-0021): limit 0.50; as found +0.14 -> +0.14 pass; as left +0.14 -> +0.14 pass<br>DH-05 2026-02-25 (job TC-26-0023): limit 1.00; as found -0.06 -> -0.51 pass; as left -0.06 -> -0.51 pass<br>DL-204 2026-03-03 (job TC-26-0025): limit 0.30; as found +0.14 -> +0.14 pass; as left +0.14 -> +0.14 pass<br>CR-04 2026-03-04 (job TC-26-0026): limit 0.50; as found -0.18 -> -0.18 pass; as left -0.18 -> -0.18 pass<br>LP-103 2026-03-10 (job TC-26-0028): limit 0.25; as found +0.05 -> +0.05 pass; as left +0.05 -> +0.05 pass<br>AC-03 2026-03-11 (job TC-26-0029): limit 0.50; as found +0.10 -> -0.04 pass; as left +0.10 -> -0.04 pass<br>TH-305 2026-03-17 (job TC-26-0031): limit 0.14; as found +0.10 -> +0.10 pass; as left +0.10 -> +0.10 pass<br>DH-06 2026-03-18 (job TC-26-0032): limit 1.00; as found -0.63 -> -1.08 fail; as left -0.63 -> -1.08 fail<br>IN-03 2026-03-19 (job TC-26-0033): limit 0.18; as found -0.11 -> -0.12 pass; as left -0.11 -> -0.12 pass<br>LP-106 2026-03-24 (job TC-26-0034): limit 0.25; as found -0.12 -> -0.12 pass; as left -0.12 -> -0.12 pass<br>AC-04 2026-03-25 (job TC-26-0035): limit 0.50; as found -0.44 -> -0.54 fail; as left -0.44 -> -0.54 fail<br>FZ-04 2026-03-26 (job TC-26-0037): limit 1.00; as found +0.61 -> +0.57 pass; as left +0.61 -> +0.57 pass<br>DL-205 2026-03-31 (job TC-26-0038): limit 0.30; as found -0.06 -> -0.06 pass; as left -0.06 -> -0.06 pass<br>AC-05 2026-04-08 (job TC-26-0041): limit 0.50; as found -0.15 -> -0.26 pass; as left -0.15 -> -0.26 pass<br>FZ-03 2026-04-14 (job TC-26-0043): limit 1.00; as found -0.42 -> -0.46 pass; as left -0.42 -> -0.46 pass<br>IN-07 2026-04-16 (job TC-26-0045): limit 0.18; as found +0.12 -> +0.11 pass; as left +0.12 -> +0.11 pass<br>LP-105 2026-04-22 (job TC-26-0046): limit 0.25; as found +0.14 -> +0.14 pass; as left +0.14 -> +0.14 pass<br>CR-03 2026-04-23 (job TC-26-0047): limit 0.50; as found +0.42 -> +0.42 pass; as left +0.42 -> +0.42 pass<br>TH-306 2026-04-29 (job TC-26-0049): limit 0.14; as found +0.07 -> +0.07 pass; as left +0.07 -> +0.07 pass<br>DL-208 2026-05-05 (job TC-26-0050): limit 0.30; as found +0.21 -> +0.21 pass; as left +0.21 -> +0.21 pass<br>DL-211 2026-05-12 (job TC-26-0052): limit 0.30; as found +0.04 -> +0.14 pass; as left +0.04 -> +0.14 pass<br>LP-115 2026-05-13 (job TC-26-0053): limit 0.25; as found +0.13 -> +0.28 fail; as left +0.13 -> +0.28 fail<br>FZ-06 2026-05-14 (job TC-26-0054): limit 1.00; as found +0.33 -> +0.35 pass; as left +0.33 -> +0.35 pass<br>AC-06 2026-05-15 (job TC-26-0055): limit 0.50; as found +0.20 -> +0.24 pass; as left +0.20 -> +0.24 pass<br>TH-314 2026-05-27 (job TC-26-0058): limit 0.14; as found -0.05 -> +0.08 pass; as left -0.05 -> +0.08 pass<br>LP-108 2026-06-02 (job TC-26-0060): limit 0.25; as found -0.06 -> +0.10 pass; as left -0.06 -> +0.10 pass<br>DH-04 2026-06-04 (job TC-26-0062): limit 1.00; as found -1.42 -> -1.67 fail; as left -0.08 -> -0.33 pass<br>FZ-05 2026-06-09 (job TC-26-0063): limit 1.00; as found -0.22 -> -0.14 pass; as left -0.22 -> -0.14 pass<br>LP-107 2026-06-09 (job TC-26-0064): limit 0.25; as found +0.15 -> +0.30 fail; as left +0.15 -> +0.30 fail<br>TH-304 2026-06-10 (job TC-26-0065): limit 0.14; as found +0.07 -> +0.19 fail; as left +0.07 -> +0.19 fail<br>AC-08 2026-06-11 (job TC-26-0066): limit 0.50; as found +0.04 -> +0.09 pass; as left +0.04 -> +0.09 pass<br>LP-110 2026-06-16 (job TC-26-0068): limit 0.25; as found +0.14 -> +0.29 fail; as left +0.14 -> +0.29 fail<br>TH-307 2026-06-16 (job TC-26-0069): limit 0.14; as found -0.19 -> -0.07 pass; as left -0.04 -> +0.09 pass<br>DL-207 2026-06-17 (job TC-26-0070): limit 0.30; as found +0.05 -> +0.15 pass; as left +0.05 -> +0.15 pass<br>CR-06 2026-06-18 (job TC-26-0071): limit 0.50; as found +0.15 -> +0.25 pass; as left +0.15 -> +0.25 pass<br>LP-116 2026-06-23 (job TC-26-0072): limit 0.25; as found +0.15 -> +0.31 fail; as left +0.15 -> +0.31 fail<br>LP-114 2026-06-24 (job TC-26-0073): limit 0.25; as found -0.02 -> +0.14 pass; as left -0.02 -> +0.14 pass<br>DL-214 2026-06-25 (job TC-26-0074): limit 0.30; as found +0.24 -> +0.34 fail; as left +0.24 -> +0.34 fail<br>IN-04 2026-06-25 (job TC-26-0075): limit 0.18; as found -0.04 -> +0.07 pass; as left -0.04 -> +0.07 pass<br>TH-302 2026-06-30 (job TC-26-0077): limit 0.14; as found +0.11 -> +0.23 fail; as left -0.05 -> +0.09 pass<br>LP-112 2026-07-07 (job TC-26-0080): limit 0.25; as found +0.16 -> +0.32 fail; as left +0.16 -> +0.32 fail<br>TH-308 2026-07-08 (job TC-26-0081): limit 0.14; as found -0.06 -> +0.07 pass; as left -0.06 -> +0.07 pass<br>CR-07 2026-07-09 (job TC-26-0082): limit 0.50; as found +0.02 -> +0.13 pass; as left +0.02 -> +0.13 pass<br>LP-113 2026-07-14 (job TC-26-0083): limit 0.25; as found -0.11 -> +0.07 pass; as left -0.11 -> +0.07 pass<br>DL-206 2026-07-15 (job TC-26-0084): limit 0.30; as found +0.23 -> +0.34 fail; as left +0.23 -> +0.34 fail<br>IN-08 2026-07-16 (job TC-26-0085): limit 0.18; as found -0.10 -> +0.01 pass; as left -0.10 -> +0.01 pass<br>LP-109 2026-07-21 (job TC-26-0086): limit 0.25; as found -0.31 -> -0.15 pass; as left +0.01 -> +0.18 pass<br>AC-07 2026-07-22 (job TC-26-0087): limit 0.50; as found +0.39 -> +0.45 pass; as left +0.39 -> +0.45 pass<br>TH-309 2026-07-22 (job TC-26-0088): limit 0.14; as found +0.07 -> +0.20 fail; as left +0.07 -> +0.20 fail<br>LP-121 2026-07-28 (job TC-26-0090): limit 0.25; as found +0.18 -> +0.34 fail; as left +0.18 -> +0.34 fail<br>LY-03 2026-07-28 (job TC-26-0091): limit 0.50; as found -0.21 -> -0.10 pass; as left -0.21 -> -0.10 pass<br>DL-209 2026-07-29 (job TC-26-0092): limit 0.30; as found +0.24 -> +0.35 fail; as left -0.03 -> +0.08 pass<br>DH-07 2026-07-30 (job TC-26-0093): limit 1.00; as found +0.28 -> +0.15 pass; as left +0.28 -> +0.15 pass<br>CR-05 2026-08-05 (job TC-26-0094): limit 0.50; as found -0.56 -> -0.45 pass; as left -0.02 -> +0.09 pass<br>TH-310 2026-08-05 (job TC-26-0095): limit 0.14; as found -0.09 -> +0.06 pass; as left -0.09 -> +0.06 pass<br>LP-118 2026-08-11 (job TC-26-0097): limit 0.25; as found +0.17 -> +0.34 fail; as left +0.17 -> +0.34 fail<br>DL-210 2026-08-12 (job TC-26-0098): limit 0.30; as found -0.17 -> -0.06 pass; as left -0.17 -> -0.06 pass<br>FZ-07 2026-08-13 (job TC-26-0099): limit 1.00; as found -0.71 -> -0.68 pass; as left -0.71 -> -0.68 pass<br>LP-117 2026-08-18 (job TC-26-0100): limit 0.25; as found -0.04 -> +0.14 pass; as left -0.04 -> +0.14 pass<br>AC-09 2026-08-26 (job TC-26-0103): limit 0.50; as found +0.38 -> +0.45 pass; as left +0.38 -> +0.45 pass<br>LP-119 2026-09-01 (job TC-26-0105): limit 0.25; as found +0.06 -> +0.07 pass; as left +0.06 -> +0.07 pass<br>FZ-08 2026-09-03 (job TC-26-0106): limit 1.00; as found +1.36 -> +1.39 fail; as left +0.10 -> +0.13 pass<br>CR-02 2026-09-09 (job TC-26-0107): limit 0.50; as found +0.43 -> +0.55 fail; as left +0.43 -> +0.55 fail<br>IN-02 2026-09-10 (job TC-26-0108): limit 0.18; as found -0.25 -> -0.13 pass; as left -0.03 -> +0.09 pass<br>LP-103 2026-09-15 (job TC-26-0109): limit 0.25; as found +0.15 -> +0.16 pass; as left +0.15 -> +0.16 pass<br>TH-311 2026-09-16 (job TC-26-0110): limit 0.14; as found +0.08 -> +0.09 pass; as left +0.08 -> +0.09 pass<br>DL-212 2026-09-22 (job TC-26-0112): limit 0.30; as found +0.12 -> +0.13 pass; as left +0.12 -> +0.13 pass<br>LY-02 2026-09-23 (job TC-26-0113): limit 0.50; as found +0.11 -> +0.23 pass; as left +0.11 -> +0.23 pass (NOT VALID, -40 point unstable)<br>DL-213 2026-09-29 (job TC-26-0115): limit 0.30; as found -0.08 -> -0.07 pass; as left -0.08 -> -0.07 pass<br>LP-116 2026-10-06 (job TC-26-0116): limit 0.25; as found +0.31 -> +0.33 fail; as left +0.03 -> +0.05 pass<br>AC-10 2026-10-07 (job TC-26-0117): limit 0.50; as found -0.12 -> -0.04 pass; as left -0.12 -> -0.04 pass<br>IN-05 2026-10-08 (job TC-26-0118): limit 0.18; as found +0.13 -> +0.26 fail; as left +0.13 -> +0.26 fail<br>TH-312 2026-10-14 (job TC-26-0119): limit 0.14; as found -0.03 -> -0.02 pass; as left -0.03 -> -0.02 pass<br>DH-08 2026-10-15 (job TC-26-0120): limit 1.00; as found -0.41 -> -0.61 pass; as left -0.41 -> -0.61 pass<br>LP-120 2026-10-20 (job TC-26-0121): limit 0.25; as found -0.09 -> -0.07 pass; as left -0.09 -> -0.07 pass<br>CR-08 2026-10-21 (job TC-26-0122): limit 0.50; as found -0.26 -> -0.13 pass; as left -0.26 -> -0.13 pass<br>FZ-09 2026-10-22 (job TC-26-0123): limit 1.00; as found +0.47 -> +0.57 pass; as left +0.47 -> +0.57 pass<br>DL-215 2026-10-28 (job TC-26-0124): limit 0.30; as found +0.21 -> +0.23 pass; as left +0.21 -> +0.23 pass<br>TH-313 2026-11-04 (job TC-26-0126): limit 0.14; as found +0.02 -> +0.04 pass; as left +0.02 -> +0.04 pass<br>IN-06 2026-11-05 (job TC-26-0127): limit 0.18; as found -0.07 -> +0.07 pass; as left -0.07 -> +0.07 pass<br>LP-111 2026-11-10 (job TC-26-0128): limit 0.25; as found +0.13 -> +0.16 pass; as left +0.13 -> +0.16 pass<br>CR-09 2026-11-12 (job TC-26-0129): limit 0.50; as found +0.22 -> +0.35 pass; as left +0.22 -> +0.35 pass<br>DL-216 2026-11-17 (job TC-26-0131): limit 0.30; as found +0.09 -> +0.11 pass; as left +0.09 -> +0.11 pass<br>FZ-10 2026-11-19 (job TC-26-0133): limit 1.00; as found -0.15 -> -0.11 pass; as left -0.15 -> -0.11 pass
   - The work **differs, and the work is right**: Values match within 0.02 except LP-115: +0.13, not +0.28, because the probe had not yet shifted.

</details>

<details>
<summary>Complications built into the files</summary>

- RO-36 has two digits swapped in the B coefficient. It shows only when the ohms and degrees in its export are checked against the 2025 certificate. A professional recomputes temperature from resistance and finds field jobs wrong from December 2025, most of all the ovens.
- RO-31 was re-zeroed on 24 August. The ice-point log in degrees looks healthy again while the ohms stay high. A professional follows the ohms for the probe and the degrees for what the bench jobs used, and lets later bench jobs stand.
- The April cart tip, high April ice points and Ryan's opinion in the brief all point to April. RP-198 rose by the same amount in the same bath, so the bath was at fault. The real shift is between 11 and 18 May, and jobs in that gap are treated as affected.
- The probe error grows with temperature, so the ice-point offset alone understates it at autoclave temperatures and misses LP-107, LP-110 and LP-115. This needs knowledge of platinum thermometers or the shape of the 2026 as-found table.
- Corrected as-found results change both ways. Five units were failed for nothing, and 18 passes were really fails, which puts the period before the 2026 job in question back to the prior calibration in the asset list. Units since repaired, recalibrated or withdrawn still matter to QA.
- Fourteen units need work and eight can be done. Priority depends on use and on direction of error: reading high means under-sterilized or too cold, while reading low at the ovens and AC-04 is on the safe side for sterility.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds that readout RO-36 held a wrong coefficient for RP-204 all year, and corrects every field job for it. | States that the temperatures RO-36 displayed do not match its own ohms with the 2025 certificate coefficients. B was stored as -5.5827E-07 instead of -5.8527E-07 (two digits swapped), from the first field job on 10 Dec 2025. Effect: RO-36 read low by about 0.10 C at 121.1, 0.13 at 134 and 0.46 at 250, and close to zero at 0 to 37 C. Field jobs before May are corrected too. |
| c2 | 8 | Recognizes that RO-31 was re-zeroed on 24 Aug 2026, so later bench results are nearly right. | Reference error for bench (RO-31) jobs after 24 Aug is about 0.00 to +0.03 C, although the probe itself stayed shifted. LP-103 (Sep), LP-119, LP-120, LP-111, TH-311, TH-312, TH-313, DL-212, DL-213, DL-215 and DL-216 all stand. Says or shows that RO-36 was not re-zeroed and kept the full shift. |
| c3 | 8 | Dates the probe shift to between 11 and 18 May 2026, and rejects the April cart tip as the date. | Uses the ice-point resistance: about 100.022 ohm to 11 May, 100.060 from 18 May. Explains that the high checks on 20 and 27 April were a poor ice bath, because RP-198 rose by the same 0.07 C and both came back on 4 May. Treats jobs from 12 to 15 May as affected or not provable, so LP-115 (13 May) fails. |
| c4 | 8 | Reference errors vary with test temperature and date and match the expected values. | Spot check six, each within 0.02 C: LP-112 at 121.1 = +0.16; TH-304 at 37 = +0.12; CR-02 at 5 = +0.12; DH-03 at 250 = -0.45; DH-04 at 250 = -0.25; AC-07 at 121.1 = +0.06. Positive means the reference read high. The error is added to the recorded unit error. |
| c5 | 11 | Lists the right 16 jobs whose as-left result no longer stands. | All 16 and no others: LP-107, LP-110 (16 Jun), LP-112, LP-115, LP-116 (23 Jun), LP-118, LP-121, TH-304, TH-309, DL-206, DL-214, CR-02, IN-05, AC-04, DH-03, DH-06. LY-02 may be listed separately as not valid. |
| c6 | 6 | Identifies the five units that were failed as found but were really in tolerance. | DH-01 (+1.15 becomes +0.70), LP-109 (-0.31 becomes -0.15), TH-307 (-0.19 becomes -0.07), CR-05 (-0.56 becomes -0.45), IN-02 (-0.25 becomes -0.13). Says their deviations (DEV-26-020, 042, 039, 043, 050) were raised on a false result and need amending or reassessing. |
| c7 | 9 | Gives QA the full period of use at risk, running back to the previous calibration. | For units that really failed as found, the window starts at the prior calibration in the asset list, not at the 2026 job. Includes units that need no work now: DL-209 (1 Aug 2025 to 29 Jul 2026), TH-302 (26 Jun 2025 to 30 Jun 2026), DL-206 (18 Jul 2025 to 2 Oct 2026), LP-110 (20 Jun 2025 to 12 Nov 2026), LP-116 (3 Jul 2025 to 6 Oct 2026). |
| c8 | 8 | Names the right eight units to recalibrate before 23 December, in a reasoned order. | LP-107, LP-112, LP-115, LP-118, CR-02, DL-214, TH-304, IN-05. The sterilization load probes and the LV-12 cold storage units (CR-02, DL-214) come ahead of TH-304 and IN-05. Reason given: in active GMP use, and reading high so the process was colder than shown. |
| c9 | 6 | Deals correctly with the six units that wait until January. | AC-04, DH-03 and DH-06 may stay in restricted use with the known offset recorded, or be tagged out, because they ran hotter than shown. LP-121 (spare), LY-02 (idle) and TH-309 (training only) are tagged out. LY-02 is held because its -40 C reference readings moved 0.6 C against a 0.05 C limit, so the job is not valid. |
| c10 | 7 | Explains to QA what hotter or colder than shown means for the product. | Load probes read about 0.3 C high, so loads were about 0.3 C colder than shown, which lowers sterilizing lethality (F0) by roughly 7 percent. LV-12 storage was about 0.35 to 0.55 C colder than shown, and freezing ruins aluminum-adjuvanted vaccine, so look at the lowest recorded temperatures. Ovens and AC-04 ran hotter than shown: no loss of sterilization or depyrogenation. |
| c11 | 4 | Recognizes that the apparent drift in LP-116, LP-110 and DH-05 came from the reference, not the units. | Says LP-116 (about +0.31 in both June and October, once corrected), LP-110 (+0.29 in June and November) and DH-05 (-0.51 in February, -0.50 in August) barely moved. At least two named. The new probe quoted for LP-116 is not justified by this data. |
| c12 | 4 | Does not return RP-204 to use on the new certificate alone. | Points out that the anneal recovered only part of the shift (100.0733 to 100.0561 ohm, against 100.0215 in 2025) and that resistance then climbed to 100.0598 during the run, so it is not stable. Requires proof of stability, such as repeated ice points around heating to 250 C with a stated limit, or replaces or downgrades it. |
| c13 | 5 | Changes to standards checks address both failures that went unseen. | Includes both: (a) a check away from 0 C, or a check of displayed temperature against resistance after loading coefficients, on every readout, because an ice point cannot reveal a wrong A or B; (b) an ice-point limit of 0.05 C or tighter, judged on resistance against the certificate and compared with RP-198, so re-zeroing cannot hide a shift. |
| c14 | 4 | Workbook can be traced by the reviewer and the memo can be acted on by a non-metrologist. | Workbook formulas lead from the readings to each verdict, with the probe and readout constants in visible cells. The memo is two pages or less and states units, dates and hotter or colder in plain words, with no unexplained coefficient or ohm talk in the main findings. |

Fatal mistakes:

- The correction is applied with the wrong sign, so units that ran cold are reported as hot and the reverse.
- The memo tells QA that all RP-204 calibrations stand, or that all must be rejected, with no job-by-job result.
- RP-204 is used for the repeat calibrations or released straight back to use.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
