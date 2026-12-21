# Model river flood levels for a substation

[All jobs](../../../README.md) › [Management](../../README.md) › [Water Resource Specialists](../README.md) › everyday assignment for O\*NET task 15618

> **O\*NET task:** Perform hydrologic, hydraulic, or water quality modeling.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build and calibrate a river flood model, compare flood levels with and without proposed yard fill, and set the minimum yard grade for a riverside electric substation. |
|:---|:---|
| Employer (invented) | Penacook Light & Power Company, Manchester, NH |
| To hand over | Excel hydraulic model workbook and one-page 11 x 17 PDF water surface profile sheet |
| Time a person needs from scratch | **26 hours** (three estimates: 20, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Huang <cheryl.huang@penacookpower.com>  
> **To:** Luz Cox <luz.cox@penacookpower.com>  
> **Cc:** Terry Singh <terry.singh@penacookpower.com>  
> **Date:** Tuesday, February 10, 2026, 8:12 AM  
> **Subject:** Tannery Road Substation: flood model, need it by Wed 2/18
>
> Luz,
>
> Terry's group is raising and enlarging the yard at Tannery Road in Harwell after the December 2023 flood put water in it. They can't set the yard grade until we give them flood levels. Please build the river model and run it.
>
> What I need:
>
> 1. Calibrate to the December 18, 2023 flood.
> 2. Run the 10-, 50-, 100- and 500-year floods for existing conditions, then with the proposed yard fill in place.
> 3. Set the minimum finished yard grade per SDS-C-114.
> 4. Give the change in water level at every section, all four floods. Fatima needs the 100-year numbers for the Town floodplain application.
>
> Send back two files:
>
> - **Excel workbook.** Put the yard grade and the water levels at the site on the first sheet, so Terry can stop there. Behind that: model inputs, calibration against the high-water marks, the existing and proposed profiles, and the section hydraulics for every run. Christopher Bennett is checking it and will work a few steps by hand, so show the numbers he needs.
> - **Profile sheet, PDF, 11 x 17, one page.** It goes straight into the design package.
>
> HEC-RAS or your own standard-step solution, your choice. If you use RAS, the results still go in the workbook.
>
> Everything is attached: Susan Delgado's survey (report and workbook), Ryan's discharge memo, the Harwell Dam rating, Terry's site plan and the design standard. Ryan's discharges are final. The fill limits on the site plan are what Terry wants run.
>
> No separate report. If there's something Terry or Christopher has to know about the model, put it in a short note on the first sheet.
>
> Cheryl

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HAR-2291-C-102\_Site\_Plan.pdf](inputs/HAR-2291-C-102_Site_Plan.pdf) · PDF, 64 KB
- [HAR-2291\_Survey\_Report.pdf](inputs/HAR-2291_Survey_Report.pdf) · PDF, 6 KB
- [HAR-2291\_XS\_Survey.xlsx](inputs/HAR-2291_XS_Survey.xlsx) · Excel workbook, 28 KB
- [Harwell\_Dam\_Headwater\_Rating\_No4.pdf](inputs/Harwell_Dam_Headwater_Rating_No4.pdf) · PDF, 3 KB
- [SDS-C-114\_Flood\_Protection\_extract.pdf](inputs/SDS-C-114_Flood_Protection_extract.pdf) · PDF, 3 KB
- [WR-26-007\_Design\_Discharges.docx](inputs/WR-26-007_Design_Discharges.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HAR-2291\_Flood\_Model.xlsx](output/HAR-2291_Flood_Model.xlsx) · Excel workbook, 178 KB
- [HAR-2291\_Flood\_Profile\_Sheet.pdf](output/HAR-2291_Flood_Profile_Sheet.pdf) · PDF, 60 KB

HAR-2291\_Flood\_Profile\_Sheet.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HAR-2291_Flood_Profile_Sheet.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Cheryl,
>
> The flood model workbook and the 11 x 17 profile sheet are done. **The minimum finished yard grade is 246.6 ft NAVD88.** The 500-year level at the upstream end of the yard, plus 1.0 ft, sets it. Control house floors and the tops of equipment foundations go at 247.6 or higher.
>
> | Flood | Upstream limit of yard (XS-8), existing | Upstream limit of yard (XS-8), with fill | Largest rise in the reach (at XS-9) |
> |---|---|---|---|
> | 10-year | 241.91 | 241.91 | 0.00 ft |
> | 50-year | 243.47 | 243.53 | 0.20 ft |
> | 100-year | 244.03 | 244.15 | 0.36 ft |
> | 500-year | 245.34 | 245.57 | 0.67 ft |
>
> **For Terry**
> - **Little room in 246.6:** the calculated elevation is 246.57. A slightly different calibration that fits the high-water marks nearly as well gives 246.7. If he can afford the extra 0.1 ft, I would use 246.7.
> - **Tie line on C-102:** at 246.6 the yard meets the valley slope about 9 ft short of the line drawn. He needs to move the line or show how that strip is graded. The flood levels don't change either way.
> - **Wall location:** if the wall face moves toward the river, the model has to be rerun.
>
> **For Fatima**
> - **100-year rise:** the largest is 0.36 ft, at XS-9, which is 380 ft upstream of the yard. The Town's limit is 1.0 ft.
> - **18 Dudley Lane:** the 100-year level there goes up about 0.2 ft, so the owner may ask about it.
> - **Top of the survey:** a 0.02 ft rise remains where the survey ends, 340 ft below the Mill Street bridge. The bridge is not in the model.
>
> **For Christopher**
> - **Method:** I used my own standard-step solution, not HEC-RAS. The Hand Check sheet works any step of any run from the survey points.
> - **Calibration:** all seven marks rated Good or Excellent match within 0.11 ft, and every roughness value is inside Ryan's range. I left out HWM-7, which is rated Poor and sits higher than the next mark upstream.
> - **Datum:** the dam rating is in NGVD29, so I lowered its levels 0.71 ft to NAVD88.
>
> The drawing number, revision, date, prepared and checked boxes on the profile sheet are blank for you to fill in. Christopher should finish his check before the sheet goes into the design package.
>
> Files are in output/:
> - HAR-2291_Flood_Model.xlsx
> - HAR-2291_Flood_Profile_Sheet.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The flood levels, yard grade and supporting figures are sound and can be used. The one-page drawing cannot go straight into the design package while its number, revision, date and names are blank.
  - Fill in the empty title block on the profile sheet: drawing number, revision, date and who prepared it, with the checker's name once the check is done. (10 minutes)
- **10 minutes** (counts). The flood levels, yard grade and calibration are sound and clearly laid out for each reader. Only the drawing sheet cannot be issued yet, because its identification boxes are empty. The mislabeled what-if row changes no decision.
  - Fill in the empty title block on the profile sheet: drawing number, revision, date, who prepared it and who checked it, then save the PDF again. (10 minutes)
- **10 minutes**. The flood levels, yard grade and supporting calculations are sound and can be relied on. Only the drawing sheet's identification boxes are empty, and it cannot be issued in the design package until they are filled in.
  - Fill in the empty title block on the profile sheet: drawing number, revision, date, who prepared it and who checked it. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The profile sheet's title block is blank: no drawing number, revision, date, preparer or checker, and no note saying so. It was meant to go straight into the design package, so someone must complete it before it can be issued or tracked. *(missing)*

Slips that would do no harm:

1. One what-if row on the Calibration sheet says flow was cut off at station 340, but its figures are for a cutoff near station 371. The 500-year level should be about 245.68 ft, not 245.65. The resulting yard grade, 246.7, is unchanged. *(fact or figure)*

The verdict: The flood model is sound: an independent rebuild reproduces its water levels, and the 246.6 ft yard grade follows the company standard. The drawing sheet's title block was left blank, and one side-test row is mislabelled without changing the advice.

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
| What it does best | The yard grade is right, sits on the first sheet, and can be traced by hand back to the survey points. | The calibrated model gives a sound yard grade of 246.6 ft, and a live hand-check sheet lets the reviewer rework any step. | The live Hand Check sheet lets the checker rework any step from survey points, backing a well-calibrated model and a clear yard grade. |
| What holds it back | The profile sheet's drawing number, revision, date and sign-off boxes are blank, with no note telling anyone to fill them in. | The profile sheet's title block has no drawing number, revision, date or names, so it cannot be issued until someone fills it in. | The profile sheet's title block is blank, with no number, revision, date or preparer, so it cannot go straight into the design package. |
| Why this grade | The flood levels and yard grade hold up, the model matches the 2023 flood closely, and the checker can rework any step. Blank title boxes take minutes to fill; most professionals would deliver less. | The flood levels, calibration and yard grade are right and easy to check. The notes flag a fill-line conflict and the thin rounding margin, which many would miss. The blank title block takes minutes to fix. | The yard grade is right and easy to find, the model matches the 2023 flood marks closely, and the notes flag real design problems. The blank title block takes minutes to fill and changes no results. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the river model from the survey and matched every flood level to the hundredth of a foot. The yard grade follows the standard. The two known slips are in side tables and change no decision.
- **Nothing** (counts). I rebuilt the river calculation from the survey, and it matched every reported flood level. The yard grade follows the company standard. The two known slips sit in side tables and change no decision.
- **Nothing**. The yard grade, flood levels and changes at every section follow the standard and can be checked by hand. The two known slips sit in side tables and change no result or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. One what-if row on the Calibration sheet says flow is blocked right of station 340 at XS-6, but its results are for a cut at about station 371. The 500-year level should be 245.68 ft, not 245.65. The resulting yard grade, 246.7, is unchanged. *(fact or figure)*
2. Two cells in the calibration trials table hold a typed zero, as if the model matched the flood mark exactly. The real differences are about -0.004 ft and +0.002 ft, too small to affect the roughness chosen. *(fact or figure)*

The verdict: The flood model is sound: an independent rebuild reproduces its water levels, calibration and 246.6 ft minimum yard grade, and the notes warn how thin that margin is. The only errors are small ones in side tables, and they change no result.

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
| What it does best | It sets a correct, well-calibrated yard grade and lets the checker rework any model step by hand from the survey points. | Gives a correct, traceable yard grade, with a live hand-check sheet that lets the checker rework any step of any run from survey points. | It gives a correct, calibrated yard grade up front and lets the checker rework any step of any run from the survey data. |
| What holds it back | The "Need to know" notes on the first sheet are dense, and one sensitivity row is labelled with the wrong blocking station. | Water levels are pasted in from an outside solver, and one what-if row on the calibration sheet is mislabelled, though the yard grade is unaffected. | One what-if row misstates where flow is blocked, and the wide hydraulics table prints very small. |
| Why this grade | Everything requested is there and the flood levels hold up. It also warns that the grade barely rounds to 246.6, and that the fill line on the drawing falls short. The two known slips change nothing. | The flood levels and yard grade hold up, every requested item is there, and it warns about the thin rounding margin and a tie-line conflict on the site plan. The slips found change nothing. | The flood levels and the 246.6 ft yard grade hold up, and everything requested is there. It also warns how thin the rounding margin is and catches a site plan mismatch. The only errors found are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent standard-step model from the survey, memo, dam rating and C-102 fill limits: all nine runs match the workbook's water levels within about 0.0001 ft at all 13 sections.
- Compared energy grade, area, conveyance, channel velocity, Froude number, friction loss and critical depth for every run and section: all agree (critical depth within 0.003 ft).
- Dam rating interpolation and the 0.71 ft NGVD29 to NAVD88 shift at XS-1: correct for all five discharges.
- Yard grade: 100-year 244.15 + 2.0 = 246.15; 500-year 245.57 + 1.0 = 246.57, governs, rounds up to 246.6. This follows SDS-C-114 3.1 to 3.3.
- Calibration residuals recomputed at all ten marks: the largest Good/Excellent miss is 0.109 ft, the mean is -0.006 ft, and every n is inside the memo's range.
- Roughness trials rerun: all values match except two cells typed as 0 (reported below).
- Sensitivity table rerun: the n changes and the loss-coefficient case reproduce. For the 'no flow behind the wall at XS-6' row I got 245.68 to 245.69 at the 500-year against 245.65 shown. I could not tell which treatment was used, and both give 246.7, so I have not reported it as a mistake.
- Recalculated the workbook in LibreOffice: no values changed and there are no error cells. The Hand Check sheet closed to zero error on all 42 run and section combinations tried.
- Checked the notes to Terry and Fatima: tie points near STA 553 and 562, wall about 5 ft high, 0.19 ft rise at 18 Dudley Lane, 0.36 ft largest 100-year rise at XS-9. All are right.
- Profile sheet: one 11 x 17 page, horizontal and vertical scales measure correctly on both plots, tables match the workbook, and every item in SDS-C-114 5.4 is shown.
- Everything asked for in the brief is present, and the message's figures agree with the files.

Inspector 2:

- Wrote my own standard-step model from the survey workbook, flow memo, dam rating and C-102 fill limits. All 117 section water levels (9 runs x 13 sections) match the Hydraulics sheet within about 0.001 ft. Area, conveyance and critical elevation also match.
- Yard grade: my 500-year proposed level at XS-8 is 245.567, plus 1.0 = 246.567, rounded up to 246.6. The 100-year level plus 2.0 ft is 246.155, so the 500-year governs. The sheet is correct under SDS-C-114 3.1 to 3.3.
- Starting levels: rating interpolation and the 0.71 ft NGVD29 to NAVD88 shift are correct for all five floods.
- Survey data: every survey point is in the Geometry sheet. The bank stations, reach lengths and fill limits I compared agree with the inputs.
- Calibration: residuals at all ten marks and all six roughness trials were reproduced. All seven Good and Excellent marks are within 0.11 ft, and the n values are within the memo's ranges.
- Sensitivity table: I reproduced the cobble n 0.048, +/-10% n, top-of-range n and 0.3/0.5 loss coefficient rows to within 0.0002 ft. The XS-6 'no flow right of STA 340' row did not reproduce.
- Hand Check sheet: recalculated in LibreOffice for all 108 run and section choices. Error was zero and the record matched every time. The trial level cell also works.
- Tie line note: ground reaches 246.6 at STA 553 (XS-7) and STA 562 (XS-8), about 9 ft short of the line drawn. The wall height of about 5 ft is right.
- Largest 100-year rise is 0.36 ft at XS-9. The rise at 18 Dudley Lane is 0.19 ft. Both are as stated.
- Profile sheet: one page, 11 x 17, with stated scales that measure correctly. Table values match the workbook, every SDS-C-114 5.4 item is shown, and the sheet is legible.
- All items in the brief and SDS-C-114 5.3 are present in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Starting water levels at XS-1 (NAVD88), interpolated from Rating Table No. 4 and lowered 0.71 ft from NGVD29: 10-yr 239.54, 50-yr 240.84, 100-yr 241.41, 500-yr 242.76, December 2023 240.49 ft.
   - The work **agrees**
2. Calibration: Ryan's first-estimate n values run low against the marks, by about 0.2 to 0.55 ft in the upper reach. Raising channel n to about 0.039 (XS-1 to XS-6) and 0.046 to 0.049 (XS-7 to XS-13), all inside his ranges, brings every Good or Excellent mark within about 0.15 ft (RMS about 0.1 ft, HWM-7 excluded). HWM-7 (Poor, likely run-up) sits about 0.9 ft above the computed profile and should carry little or no weight.
   - The work **agrees**
3. Existing water surface at XS-8, the upstream limit of the yard: 10-yr about 241.9, 50-yr 243.5, 100-yr 244.05, 500-yr 245.4 ft NAVD88 (within about 0.2 ft depending on the calibration chosen).
   - The work **agrees**
4. Proposed water surface at XS-8, fill blocked from STA 329 to 571 (XS-7: STA 332 to 562): 10-yr about 241.9, 50-yr 243.55, 100-yr 244.2, 500-yr 245.6 ft NAVD88 (within about 0.2 ft).
   - The work **agrees**
5. Minimum finished yard grade about 246.6 ft NAVD88 (246.5 to 246.8 is reasonable). The 500-yr plus 1.0 ft (about 246.6) governs over the 100-yr plus 2.0 ft (about 246.2), using the proposed-condition level at XS-8, rounded up to 0.1 ft.
   - The work **agrees**
6. Largest 100-yr rise is about 0.35 ft at XS-9 (RS 3620), just upstream of the yard, not at the yard itself. It fades to about 0.2 at XS-10, 0.1 at XS-11 and 0.03 at XS-13. Rise at XS-8 is about 0.1 ft. This is under the 1.0 ft limit.
   - The work **agrees**
7. There is no change from XS-1 to XS-6, and the level drops slightly at XS-7 (about 0.1 ft at the 100-yr) because velocity rises beside the wall. The 10-yr change is zero to 0.01 ft everywhere. The largest 500-yr rise is about 0.65 ft at XS-9.
   - The work **agrees**
8. Flow is subcritical throughout, with the highest channel Froude number about 0.4. The discharge changes at XS-4: for the 100-yr, 7,870 cfs at XS-1 to XS-4 and 7,080 cfs at XS-5 to XS-13.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
