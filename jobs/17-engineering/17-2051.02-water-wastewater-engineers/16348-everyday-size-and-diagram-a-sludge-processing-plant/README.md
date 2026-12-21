# Size and diagram a sludge processing plant

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16348

> **O\*NET task:** Design sludge treatment plants.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out design loads, mass balance and equipment sizes for a regional sludge dewatering and lime stabilization plant, then draw its process flow diagram. |
|:---|:---|
| Employer (invented) | Briar Creek Residuals, Inc., Charlotte, NC |
| To hand over | Excel process calculations and a one-sheet process flow diagram (DXF and PDF) |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **20 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Layla Reyes <lreyes@briarcreekresiduals.com>  
> **To:** Jordan Meyer <jmeyer@briarcreekresiduals.com>  
> **Date:** Tuesday, October 13, 2026, 7:42 AM  
> **Subject:** Flat Branch process calcs and PFD, due Tuesday 10/20
>
> Jordan,
>
> I need the process calculations and the process flow diagram for Flat Branch. They go into the state non-discharge permit application, and Jason Hall at the sanitary district gets a copy for our sewer permit. I'm sealing both, so I want them by end of day Tuesday the 20th. George wants to file by the 30th.
>
> Two things:
>
> 1. **Process design calculations, Excel.** Take Carl's load log through to 2046 design loads, then the solids and water balance at annual average, max month and max week. Size everything in Section 5 of the design basis, pick the Torvane press model, and check the filtrate against the District's letter. Keep the formulas live and the inputs in one place with their sources, because I will change numbers. End with an equipment schedule I can drop into the application: tag, number of units, duty and standby, size or capacity.
>
> 2. **PFD, drawing FB-P-101.** One 11x17 sheet on our border, with every unit tagged, the streams numbered, and a stream table at annual average and max month. Send me the DXF and a PDF. Nicholas will carry the DXF forward into the P&IDs.
>
> Tags, flows and sizes have to match between the two.
>
> Everything you need is attached. The design basis is Rev. 1, and Carl and I have both been through it, so work to it. No cover memo. A couple of lines in your reply will do, and tell me which press you landed on.
>
> Layla
>
> Layla Reyes, PE  
> Director of Engineering  
> Briar Creek Residuals, Inc., Charlotte, NC
>
> **Attachments:**
> - FB-DB-01_Design_Basis_Rev1.docx
> - BCR_Load_Log_FY26.xlsx
> - Torvane_Proposal_26-0931.pdf
> - Lime_Dose_Bench_Test_Aug2026.xlsx
> - LRRSD_Acceptance_Letter_2026-09-18.pdf
> - FB_Border_11x17.dxf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BCR\_Load\_Log\_FY26.xlsx](inputs/BCR_Load_Log_FY26.xlsx) · Excel workbook, 109 KB
- [FB-DB-01\_Design\_Basis\_Rev1.docx](inputs/FB-DB-01_Design_Basis_Rev1.docx) · Word document, 40 KB
- [FB\_Border\_11x17.dxf](inputs/FB_Border_11x17.dxf) · CAD drawing (DXF), 62 KB
- [LRRSD\_Acceptance\_Letter\_2026-09-18.pdf](inputs/LRRSD_Acceptance_Letter_2026-09-18.pdf) · PDF, 3 KB
- [Lime\_Dose\_Bench\_Test\_Aug2026.xlsx](inputs/Lime_Dose_Bench_Test_Aug2026.xlsx) · Excel workbook, 7 KB
- [Torvane\_Proposal\_26-0931.pdf](inputs/Torvane_Proposal_26-0931.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FB-P-101\_PFD\_RevA.dxf](output/FB-P-101_PFD_RevA.dxf) · CAD drawing (DXF), 182 KB
- [FB-P-101\_PFD\_RevA.pdf](output/FB-P-101_PFD_RevA.pdf) · PDF, 758 KB
- [Flat\_Branch\_Process\_Calcs\_RevA.xlsx](output/Flat_Branch_Process_Calcs_RevA.xlsx) · Excel workbook, 316 KB

FB-P-101\_PFD\_RevA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FB-P-101_PFD_RevA.dxf, page 1" width="420"></a>

FB-P-101\_PFD\_RevA.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="FB-P-101_PFD_RevA.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Layla,
>
> The process calculations and FB-P-101 are ready for your review. The press is the **Torvane TSP-1200**, two duty and one standby.
>
> - **Why that model:** Feed flow governs, not solids. At max month each duty press runs at 94.7 gpm, 79% of its rating. The TSP-1000 would be fine on solids but is at 118% of its flow rating.
> - **District letter:** A max week operating day sends 120,732 gal and 971 lb TSS to the sewer, against limits of 140,000 gal and 1,200 lb. Press-hour filtrate is 224 gpm against the 100 gpm limit, so the filtrate tank is 85,000 gal.
>
> Before you seal:
>
> 1. **Do you want the blend tanks to hold three calendar days or three operating days?** I read "3 days of MM flow" as 7-day average days, which gives two 36 ft tanks and 920 scfm blowers. Three operating days of receipts would need 42 ft tanks and 1,250 scfm blowers. It is one cell on the Inputs sheet.
> 2. **Oil and grease is open.** The District's limit is 100 mg/L and neither the pilot nor the log has any data. Filtrate pH wasn't measured either, though the incoming loads run 6.5 to 7.7. One filtrate sample would cover both.
> 3. **The pumps need a daily cutoff.** At 100 gpm around the clock they would send 144,000 gal, over the daily limit. A normal max week day clears in about 20 hours, but the controls should stop at 140,000.
>
> The drawing does not update from the workbook. If you change an input that moves a size or flow, FB-P-101 has to be revised to match. I dated Rev. A 10/20/26 and left designed, drawn and checked blank.
>
> Files are in output/:
> - Flat_Branch_Process_Calcs_RevA.xlsx
> - FB-P-101_PFD_RevA.dxf
> - FB-P-101_PFD_RevA.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Loads, balance, press choice, equipment sizes and sewer check are right, and the drawing matches them. The zero-dose fault appears only if targets go beyond anything tested, and the summary would then plainly show a zero dose.
- **Nothing** (the middle answer). The loads, doses, press choice, sizes and sewer check follow the design basis, and the drawing matches the workbook. The missing warning only matters if targets go beyond anything tested, and the zero dose would show on the summary.
- **Nothing**. The calculations follow the agreed design basis, and the drawing matches them on tags, flows and sizes. The one known fault appears only if targets are raised beyond the test data, and a zero dose would be plain to see.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Make the two dose-selection cells show an error when no tested dose passes, add a polymer and a lime check to the Summary, then test with raised targets.
- **15 minutes** (counts). Change the two dose-selection formulas to show an error when no tested dose passes, add a polymer and a lime check to the Summary, and test with raised targets.
- **15 minutes**. Make the polymer and lime dose cells show an error when no tested dose passes, add a matching warning to the Summary checks, then test with unreachable targets.

**Confirmed mistakes**

Mistakes that matter:

1. If the cake or pH target is raised beyond what any test dose achieved, the workbook sets the polymer or lime dose to zero and resizes equipment from it. Every check still says OK; it should show an error or warning. *(does not work)*

The verdict: The loads, press choice, balance, equipment sizes and sewer check are right, and the drawing matches the calculations. The one fault is that the workbook silently returns a zero chemical dose if test targets are raised too far, and the engineer plans to change inputs.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Loads, balance, press choice and equipment sizes follow the design basis correctly, and the tags, flows and sizes match between workbook and drawing. | Loads, balance, press choice and equipment sizes are correct, traceable to sources, and match exactly between the live workbook and the drawing. | Loads, balance, press choice and sewer check all reproduce exactly from the raw log, and the drawing matches the workbook tag for tag. |
| What holds it back | If the cake or pH target is raised beyond the test data, the chemical dose silently drops to zero while every check still reads OK. | If targets are raised beyond the test data, the chemical dose silently drops to zero while every check still reads OK. | Raising the cake or pH target beyond the test data silently sets the chemical dose to zero while every check still reads OK. |
| Why this grade | My recalculation of the design loads matched, the sizes follow the design basis, and the drawing is clean and agrees with the workbook. The one real flaw appears only if targets are pushed beyond the test data. | My independent rerun of the load log matched its design loads, and sizes follow the design basis. The drawing is clean and agrees with the workbook. The silent zero-dose fault only appears with targets beyond the tests. | My independent recalculation matched its loads, balance and sewer figures. The drawing is clean and agrees with the spreadsheet. The zero-dose fault appears only if targets are pushed past the test data, so the submitted numbers stand. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the loads, flows, press choice and sewer check from the original records and they match. The drawing agrees with the workbook. The two known flaws appear only if certain inputs are changed, and leave today's figures correct.
- **Nothing** (the middle answer). The loads, press choice, equipment sizes and sewer check follow the design basis, and the drawing matches the workbook. The two known faults appear only if certain inputs are changed. Open questions are clearly put to Layla.
- **Nothing**. I recalculated the loads from the raw log and they match. Press choice, equipment sizes and sewer check follow the design basis, and the drawing agrees with the workbook. The known faults appear only under unlikely input changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Make both dose-selection cells show "no tested dose qualifies" and stop dependent sizes calculating, add a dose check for each to the Summary, then test with tightened criteria.
- **20 minutes** (counts). Make the polymer and lime dose cells show "no tested dose passes" instead of zero, add a check for each on the Summary, then test with tightened limits.
- **20 minutes**. Make both dose selection cells return a clear "no dose qualifies" error instead of zero, add a warning check for each on the Summary sheet, then test with tightened limits.

### Confirmed mistakes

Mistakes that matter:

1. If the polymer or lime test criteria are tightened so no tested dose passes, the workbook sets the dose to zero, shrinks equipment and still shows every check as OK. It should warn that no dose qualifies. The issued figures are unaffected. *(does not work)*

Slips that would do no harm:

1. The Summary note "Two duty, one standby" for the presses is typed text, so it stays the same when the press counts on the Inputs sheet change. It should follow those inputs. It is correct for the issued design. *(does not work)*

The verdict: The loads, balance, press choice, equipment sizes and sewer check are right, and the drawing matches the workbook. The one weakness that matters is that tightening the dose criteria too far gives a zero chemical dose with no warning.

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
| What it does best | Every load, balance, sizing and sewer figure I recalculated was right, and the workbook, equipment schedule and drawing agree on tags, flows and sizes. | Design loads, press choice, equipment sizes and sewer check are correct, live in the workbook, and match the drawing tag for tag. | Every load, balance, size and tag is correct, traced to its source, and matches between the live workbook and the drawing. |
| What holds it back | If dose criteria are tightened until no tested dose passes, the workbook silently uses zero dose and still reports every check as OK. | If test criteria are tightened until no dose passes, the workbook silently uses zero dose and still reports every check as OK. | If tightened test criteria leave no passing polymer or lime dose, the workbook silently uses zero and still shows its checks as OK. |
| Why this grade | The issued numbers are right, the press choice is sound, and the drawing is clean and matches the calculations. It also raises the real questions before sealing. The zero-dose flaw appears only under unusual input changes. | I recomputed the design loads from the raw log and they matched exactly. The sizing follows the design basis, the drawing is clean and complete, and the message raises the right questions. The zero-dose flaw leaves the issued figures untouched. | My independent check of the load log reproduced its design loads. The press choice, sizing and sewer check follow the design basis, and the drawing is ready to issue. The missing-dose warning does not affect the issued figures. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 2046 loads from the raw log in Python (accepted loads only, generator averages for NS loads, growth factors, two new generators): AA 9,639 lb/d and 55,897 gpd, MM ratio 1.307, MW ratio 1.440. All match the workbook.
- Compared the copied Load Log with the input file, 2,072 rows by 11 columns: no differences. The calculated columns use the same formulas all the way down.
- Re-derived the doses: polymer 26 lb/dry ton (run 3 fails at 22) and lime 0.20 x 1.25 = 0.25. Both match.
- Re-derived the press selection: TSP-1000 is at 118% of rated flow at MM and TSP-1200 is at 79%. TSP-1200 is correct.
- Recomputed the solids and water balance at AA, MM and MW: cake, polymer, washwater, filtrate, lime and product all match and close.
- Recomputed every Section 5 size (stations, tanks, blowers, pumps, polymer, conveyor, silo, feeder, mixer, building, filtrate tank): all match.
- Recomputed the sewer check at the MW operating day: 120,732 gal, 971 lb TSS and 20.1 h at 100 gpm. All match and are within the District letter.
- Checked the figures in the message (42 ft tanks and 1,250 scfm alternative, 144,000 gal at 24 h, pH 6.5 to 7.7): all correct.
- Compared the PFD tags, sizes and stream table with the workbook: they match. PDF and DXF text are the same.
- Audited the DXF: no errors, company layers and blocks used, STREAM\_TAG attributes filled. The PDF is 11x17 and legible, with no overlaps, and standby units are shown.
- Changed inputs and recalculated in LibreOffice: growth factor, press limit, blend day basis, sewer rate and operating days all flow through correctly. Raising the dose-selection criteria so that no dose passes gives a zero dose with no warning.

Inspector 2:

- Rebuilt the 2046 loads from the raw log (2,065 accepted, 7 rejected, 31 not sampled): AA 9,639 lb/d and 55,897 gpd, MM ratio 1.307, MW ratio 1.440, blended 2.07% TS. All match.
- Compared all 2,072 log rows (columns A to K) in the workbook with the dispatch export: no differences.
- Re-picked the doses from the pilot and bench data: polymer 26 lb active/dry ton, lime 0.20 x 1.25 = 0.25 lb/lb. Both match.
- Recomputed press loading: MM 94.7 gpm per press is 79% of the TSP-1200 rating and 118% of the TSP-1000 rating. TSP-1200 is the right pick.
- Recomputed the solids and water balance at AA, MM and MW, including polymer water, washwater and slaking water. All match, and closures are zero.
- Recomputed every Section 5 size (stations, tanks, blowers, pumps, polymer, totes, conveyor, feeder, mixer, silo, building, filtrate tank). All match.
- Recomputed the sewer check at MW operating day: 120,732 gal, 971 lb TSS, 224 gpm in press hours, 20.1 h to discharge. All match the workbook and message.
- Recalculated the workbook in LibreOffice as delivered and with three sets of changed inputs: no errors, and sizes and tags follow. Setting the blend basis to 5 gives 42 ft and 1,250 scfm, as the message says.
- Set the MM presses running to 3: the schedule changes to 3 duty and 0 standby, but the Summary note still reads two duty, one standby.
- Checked the PFD tags, sizes, 13 streams and stream table against the workbook. All match.
- Checked the DXF: opens with no audit errors, uses the company border, layers and blocks, and its text matches the PDF. The PDF is one 11x17 sheet.
- Viewed the PFD enlarged: all text is legible, line crossings are broken, standby units are shown dashed, and flow directions are right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2046 design loads: annual average about 9,640 lb/d dry solids and 55,900 gpd at 2.07% TS (1,759 dry tons/yr). From 2,065 accepted loads (7 rejected excluded, 31 unsampled filled with generator averages) times the 2046 factors, plus Lanier 190 and Twin Oaks 145 dry tons/yr. The log itself averages about 5,760 lb/d.
   - The work **agrees**
2. Peaking factors on dry solids: max month 1.31 (March 2026) and max week 1.44 (week of March 16, 2026). Max month is about 12,600 lb/d and 73,100 gpd; max week about 13,900 lb/d and 80,500 gpd, as 7-day averages.
   - The work **agrees**
3. Press: Torvane TSP-1200, three units (two duty, one standby). At max month on two presses in 45 h/week, each takes about 980 lb/h and 95 gpm. Feed flow governs: 95 gpm is over 90% of the TSP-1000 (72 gpm) and under 90% of the TSP-1200 (108 gpm). At max week on three presses each takes about 720 lb/h and 70 gpm.
   - The work **agrees**
4. Chemical doses: polymer 26 lb active per dry ton (at 22, run 3 missed both targets), about 164 lb active/d or 47 gal/d neat at max month, 3.7 gal/h neat and 10.2 gpm of 0.25% solution per press, six 275 gal totes. Quicklime 0.20 x 1.25 = 0.25 lb product per lb cake solids (at 0.15, samples B and C fell below pH 11.5 at 24 h), about 2,990 lb/d at max month.
   - The work **agrees**
5. Max month balance, 7-day average: cake 11,970 lb/d dry solids and 59,800 lb/d wet at 20%; stabilized product about 62,800 lb/d at about 25.2% TS including hydration water; filtrate and washwater about 77,100 gpd carrying 630 lb/d TSS (about 980 mg/L). Annual average: filtrate about 59,800 gpd, product about 48,100 lb/d.
   - The work **agrees**
6. Sewer check at max week, operating day: about 120,700 gal against the 140,000 gal limit and about 970 lb TSS against 1,200 lb. Both pass. Flow during pressing is about 224 gpm, over the 100 gpm limit, so the filtrate tank is needed: (120,700 - 54,000) x 1.25 = 83,400, rounded up to 85,000 gal, with two 100 gpm pumps.
   - The work **agrees**
7. Tanks and receiving: two blend tanks 36 ft diameter x 15 ft side water depth (17 ft wall), about 109,600 gal required each; blend air about 458 scfm per tank, about 916 scfm per blower, one duty and one standby; two unloading stations (about 19.8 loads/day needs 1.44).
   - The work **agrees**
8. Cake, lime and storage: conveyor about 10,250 lb/h wet cake, lime feeder about 510 lb/h, mixer about 10,770 lb/h (about 166 cu ft/h); silo 1,632 cu ft required, 1,700 cu ft provided (30 days, 44.9 tons, governs over 36 tons); storage building about 14,500 sq ft, 80 ft x 200 ft (181 ft rounded up to 20 ft bays).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
