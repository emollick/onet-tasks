# Model six RFID read points for setup

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16368 of [Radio Frequency Identification Device Specialists](../../../jobs/17-engineering/17-2072.01-radio-frequency-identification-device/README.md)

> **O\*NET task:** Create simulations or models of radio frequency identification device (RFID) systems to provide information for selection and configuration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/17-engineering/17-2072.01-radio-frequency-identification-device/16368-everyday-model-the-linen-dock-rfid-portals/README.md).

| What was asked | Build an Excel radio model of six RFID read points at a new depot, then use it to choose antennas and cable and set each reader. |
|:---|:---|
| Employer (invented) | Burlingame Returnable Packaging, Grand Rapids, MI |
| To hand over | Excel workbook with live model, combination table, settings sheet and order list |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Montgomery, Director of Operations (rmontgomery@burlingamereturnables.com)  
> **To:** Isabella Nguyen, RFID Systems Specialist  
> **Cc:** Roy Cole  
> **Date:** Monday, February 9, 2026, 8:12 AM  
> **Subject:** 36th Street read points: RF model and settings by Thursday noon
>
> Isabella,
>
> Roy has finished the 36th Street survey. I need the RF model for all six read points, in one Excel workbook (.xlsx), built to ENG-014 Rev C. Roy and I go through it at 2:00 Thursday. Selam orders antennas and cable Friday, and Ethan hangs them the week of March 2.
>
> The workbook must have:
>
> 1. The model. Every antenna to every tag position, out and back, plus stray tags, read time, FCC limits and reader supply. Use live formulas. On Thursday I will change load speeds, tag counts, cable lengths and the antenna and cable picks, and the mode, port powers and pass/fail must follow. No macros.
> 2. A table of all six antenna and cable combinations at each read point, with cost and pass or fail. Where one fails, name every check it failed. If it fails on read time, you can stop there.
> 3. A settings sheet for Ethan, one printed page. For each reader port: antenna model, cable type and length, and power setting. For each reader: mode, session and starting Q. He keys in exactly what is on that page, so it must match the model.
> 4. An order list for Selam: antennas by model, cable assemblies by read point, port and length, and the total cost. The readers are already here.
>
> Take the survey dimensions as final. Roy measured everything twice. If a result is close to a limit, show me the number, not just "pass."
>
> I do not need a cover memo.
>
> Attached:
> - 36th_St_read_point_survey.xlsx
> - BRP-36-RF01_read_point_layout.pdf
> - ENG-014_RF_model_standard_RevC.docx
> - ENG-021_RFID_parts_list_Rev7.pdf
> - tag_bench_sweep_2026-01.csv (Brian's January bench run)
>
> Rebecca

Files that came with it ([all of them as text](inputs-as-text.md)):

- [36th\_St\_read\_point\_survey.xlsx](inputs/36th_St_read_point_survey.xlsx) · Excel workbook, 11 KB
- [BRP-36-RF01\_read\_point\_layout.pdf](inputs/BRP-36-RF01_read_point_layout.pdf) · PDF, 53 KB
- [ENG-014\_RF\_model\_standard\_RevC.docx](inputs/ENG-014_RF_model_standard_RevC.docx) · Word document, 39 KB
- [ENG-021\_RFID\_parts\_list\_Rev7.pdf](inputs/ENG-021_RFID_parts_list_Rev7.pdf) · PDF, 4 KB
- [tag\_bench\_sweep\_2026-01.csv](inputs/tag_bench_sweep_2026-01.csv) · CSV table, 55 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [36th\_St\_RF\_model.xlsx](output/36th_St_RF_model.xlsx) · Excel workbook, 175 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Rebecca,
>
> The RF model workbook is done. All six read points have an antenna and cable combination that passes ENG-014, and the order comes to **\$3,764.80**: \$2,488.00 for 18 antennas and \$1,276.80 for 18 cable assemblies.
>
> | Read point | Pick (lowest cost that passes) | Mode | Cost | Closest to a limit |
> |---|---|---|---|---|
> | RP-1 Door 1 | PA-9 / LMR-240 | 2 | \$752.75 | Read time 1.59×, needs 1.50× |
> | RP-2 Door 2 | PC-6 / LMR-400 | 3 | \$664.75 | Reader supply 1.25 dB under max |
> | RP-3 Door 3 | PA-9 / LMR-400 | 2 | \$1,124.20 | Read time 1.59×; reader supply 1.00 dB under max |
> | RP-4 Wash line | PN-12 / LMR-240 | 4 | \$636.75 | FCC EIRP 2.93 dB under, needs 0.50 |
> | RP-5 Wrapper | PA-9 / LMR-240 | 4 | \$347.05 | Stray tag in Lane B 3.60 dB, needs 3.00 |
> | RP-6 Cage door | PC-6 / LMR-240 | 4 | \$239.30 | Reader supply 0.50 dB under max |
>
> The weakest tag at every read point sits at 6.1 to 6.2 dB on the forward link, against a minimum of 6. That is by design, because ENG-014 sets the lowest power that works.
>
> **For Thursday**
> - **Doors 1 and 3 have little room on speed or tag count.** They pass up to 280 ft/min (3.2 mph) or 107 tags. The posted limit is 3 mph and loads carry 98 tags. Past either figure, no combination on the parts list passes at those two doors.
> - **Door 2 does not match its neighbors.** The cheaper PC-6 passes there, but at Doors 1 and 3 it fails on the staged loads in Lanes A and C. PA-9 / LMR-240 also passes at Door 2, for \$88.00 more, if you want it to match Door 1.
> - **What to change:** the yellow cells on the Summary sheet. If a pick fails, Ethan's sheet shows HOLD in place of that reader's settings, and Selam's order list carries a HOLD warning.
>
> **For Selam on Friday**
> - RP-2 and RP-6 cables need RP-TNC at the antenna end; the rest need N. I assumed both cost the same.
> - Cables ordered Friday should arrive February 25 or 26. The parts list gives no lead time for antennas, so she needs to confirm that before the March 2 install.
> - Mounting hardware is not on the parts list, so it is not in the order.
>
> **Please confirm:** ENG-014 does not state the FCC limits themselves. I used 30 dBm conducted and 36 dBm EIRP, the standard limits for a reader hopping on at least 50 channels.
>
> I tested the workbook in LibreOffice with 11 sets of changed inputs, and it matched a separate calculation each time. I have not opened it in Excel itself. It needs Excel 2019 or later.
>
> The workbook is `output/36th_St_RF_model.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the calculations separately and all 36 combinations, costs and power settings matched. Changing speeds, tag counts, cable lengths and picks updated everything correctly. The settings page and order list agree with the model.
- **Nothing** (counts). A separate recalculation gave the same equipment picks, power settings and \$3,764.80 order total. Changing speeds, tag counts, cable lengths and picks updated everything correctly, and the installer's page and order list match the model.
- **Nothing**. An independent recalculation matched every combination's power, pass or fail and cost. Changing speeds, tag counts, cable lengths and picks updated everything correctly. The settings page and order list match the model and are ready to use.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook picks the cheapest passing antenna and cable at all six read points, with correct settings and a correct \$3,764.80 order. Results stayed right when speeds, tag counts, cable lengths and picks were changed. No mistakes were found.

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
| What it does best | All 36 combinations, port powers and costs are right, and changing an input updates the settings and order pages, marking failures HOLD. | Changing any input correctly updates mode, port powers, pass/fail, installer settings and the order, and failing read points are marked HOLD. | All 36 combinations match an independent recalculation, and changed inputs flow live to settings, costs and pass/fail, with HOLD shown when a pick fails. |
| What holds it back | The combinations table and some calculation sheets are very wide, so they print small and are hard to read on paper. | The wide summary and combinations sheets print very small, and helper calculation sheets add bulk for a reader tracing the numbers. | The Summary and calculation sheets are wide and dense, so they print small and take some orientation to follow in a meeting. |
| Why this grade | I rebuilt the calculation separately and every pick, power setting and cost matched. Changing speeds, tag counts and parts worked live. The installer and buyer pages are ready to use, and near-limit results show their numbers. | All four requested parts are there and follow the company standard. My test changes flowed through correctly. Near-limit results show real numbers, and the settings and order pages can be used as they are. Few professionals would deliver this much. | I rebuilt the calculation separately and every pick, power setting and cost agreed. Changing inputs updates everything correctly. The installer page and order list are ready to use, and near-limit results show their numbers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the ENG-014 Rev C model separately in Python from the survey, parts list and bench CSV. All 36 combinations match on cost, mode, required power, margins, pass/fail and failed checks.
- The lowest-cost pick at each read point matches mine: RP-1 PA-9/LMR-240, RP-2 PC-6/LMR-400, RP-3 PA-9/LMR-400, RP-4 PN-12/LMR-240, RP-5 PA-9/LMR-240, RP-6 PC-6/LMR-240.
- All 18 port settings, plus mode, session and starting Q on the Settings sheet, match my model and the Summary sheet.
- Compared the Survey sheet's read point and tag position rows, and all 765 bench rows, with the inputs by code: no differences. Read antenna and stray tag rows by eye: they match.
- Tag thresholds and backscatter loss use only the 902-928 MHz points, with the worst or most sensitive value taken as ENG-014 requires.
- Changed speeds, tag counts, supply, cable lengths and antenna/cable picks in 9 scenarios and recalculated in LibreOffice. Combinations, port settings, pass/fail and lowest-cost pick matched my model every time, with no error cells.
- When a pick fails, the Settings and Order list headers change to HOLD, and the workbook's own cross-checks still read OK.
- Order list: 18 antennas at \$2,488.00 plus 18 cable assemblies (520 ft) at \$1,276.80 gives \$3,764.80. Lengths, prices, connectors and the 25/26 February cable date are right.
- Rendered to PDF: the Settings sheet prints on one page, and the Summary, Combinations, Settings and Order list pages are readable with nothing cut off.
- File is .xlsx with live formulas. Close results are shown as numbers with amber flags.

Inspector 2:

- Built an independent Python model from ENG-014, ENG-021, the survey and the bench CSV. All 36 combinations match on cost, mode, required power, port settings, stray margins and failed checks.
- Lowest-cost passing picks match at all six read points: RP-1 PA-9/LMR-240, RP-2 PC-6/LMR-400, RP-3 PA-9/LMR-400, RP-4 PN-12/LMR-240, RP-5 PA-9/LMR-240, RP-6 PC-6/LMR-240.
- Tag thresholds and backscatter loss, limited to 902-928 MHz and worst or most sensitive as required, match the CSV for TL-D, TL-W, PL and RK. All 765 bench rows were copied without differences.
- Compared the Survey sheet (positions, facings, load loss, isolation, cable runs) and the parts and rules figures with the inputs; no differences found.
- Changed speeds, times, tag counts, supplies, all 18 cable lengths and the picks in 14 random scenarios and recalculated in LibreOffice. Mode, port powers, Q, pass/fail, named failures, best pick and order total matched the independent model every time, with no formula errors.
- Settings sheet matches the model on all 18 ports, plus mode, session (S1, with S2 at RP-5) and starting Q. It prints on one page and shows HOLD when a pick fails.
- Order list: 10 PA-9, 2 PN-12, 6 PC-6 and 18 assemblies totalling 520 ft come to \$3,764.80, which matches. Connector ends match ENG-021, and the cable arrival date is right for 8 working days.
- FCC limits (30 dBm conducted, 36 dBm EIRP, each held 0.5 dB under) and the PoE and PoE+ port limits are applied correctly at the rounded settings.
- Close results are shown as numbers and flagged: read time 1.59 at RP-1 and RP-3, stray margin 3.60 dB at RP-5, supply margin 1.00 dB at RP-3 and 0.50 dB at RP-6.
- Viewed the rendered Summary, Combinations (first page), Settings, Order list, Tag links (first page), Stray links and Notes pages. Nothing was clipped, overlapping or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Bench figures, 902-928 MHz only (worst threshold / most sensitive threshold / worst backscatter loss): TL-D -16.2 / -18.1 dBm / 8.2 dB; TL-W -11.6 / -14.1 / 10.3; PL -15.8 / -17.5 / 8.6; RK -11.2 / -13.9 / 11.0. Max, min and max across three samples in the CSV.
   - The work **agrees**
2. Lowest-cost passing picks: RP-1 PA-9 + LMR-240 (\$752.75); RP-2 PC-6 + LMR-400 (\$664.75); RP-3 PA-9 + LMR-400 (\$1,124.20); RP-4 PN-12 + LMR-240 (\$636.75); RP-5 PA-9 + LMR-240 (\$347.05); RP-6 PC-6 + LMR-240 (\$239.30). Found by running all six combinations at each read point against every ENG-014 check.
   - The work **agrees**
3. Port settings, dBm, ports in order: RP-1 27.25, 27.00, 29.25, 29.00; RP-2 29.25, 29.00, 30.25, 30.00; RP-3 28.00, 28.00, 29.00, 28.75; RP-4 25.25, 25.75; RP-5 29.50, 29.75; RP-6 29.00, 29.50. Common antenna-terminal power needed is 25.48, 28.00, 25.48, 23.96, 27.88 and 27.73 dBm; each port adds its cable loss and 0.5 dB, rounded up to 0.25 dB.
   - The work **agrees**
4. Mode / session / starting Q: RP-1 mode 2, S1, Q7; RP-2 mode 3, S1, Q7; RP-3 mode 2, S1, Q7; RP-4 mode 4, S1, Q4; RP-5 mode 4, S2, Q6; RP-6 mode 4, S1, Q3. Slowest mode with zone time at least 1.5 x inventory time; Q from 98, 12, 49 and 6 tags.
   - The work **agrees**
5. Tight results: door read time with PA-9 is 0.920 s against 0.865 s needed (mode 2), and with PC-6 1.625 s against 1.431 s (mode 3). Smallest stray margins on the picks, against 3 dB: RP-5 Lane B 3.60 dB, RP-3 Lane C 4.64 dB, RP-1 Lane A 4.74 dB. Highest EIRP is 34.11 dBm at RP-5, against 35.5 dBm.
   - The work **agrees**
6. Cheaper combinations that fail: RP-1 PC-6/LMR-240 on reader supply and stray, PC-6/LMR-400 on stray; RP-2 PC-6/LMR-240 on reader supply (31.75 dBm against 31.50); RP-3 PC-6 with either cable on supply and stray, PA-9/LMR-240 on supply (31.50 against 30.00); RP-4 PC-6/LMR-240 on supply and stray, PC-6/LMR-400 and both PA-9 on stray; RP-5 PC-6 with either cable on supply, FCC and stray. RP-6 has none cheaper.
   - The work **agrees**
7. Dearer failures: PN-12 fails read time at all three doors in every mode (0.496 s against 0.642 s in mode 1); PN-12 fails stray at RP-5 (2.73 and 2.68 dB); PN-12 fails FCC and stray at RP-6 (terminal power over 26.5 dBm for 9 dBi linear gain). The eight dearer passes are RP-1 PA-9/400, RP-2 PA-9/240 and PA-9/400, RP-4 PN-12/400, RP-5 PA-9/400, and at RP-6 PC-6/400, PA-9/240 and PA-9/400.
   - The work **agrees**
8. Order: 10 PA-9, 2 PN-12, 6 PC-6; 10 LMR-240 assemblies totaling 179 ft and 8 LMR-400 assemblies totaling 341 ft; total \$3,764.80 without readers.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
