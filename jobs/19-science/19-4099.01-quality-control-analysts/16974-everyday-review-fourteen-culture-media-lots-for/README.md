# Review fourteen culture media lots for release

[All jobs](../../../README.md) › [Science](../../README.md) › [Quality Control Analysts](../README.md) › everyday assignment for O\*NET task 16974

> **O\*NET task:** Interpret test results, compare them to established specifications and control limits, and make recommendations on appropriateness of data for release.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a week of quality test results for 14 lots of laboratory culture media and recommend whether each lot can ship, must wait or should be refused. |
|:---|:---|
| Employer (invented) | Chartiers Prepared Media, Inc., Pittsburgh, PA |
| To hand over | Excel workbook (completed lot release review form) |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Release meeting, Friday, July 17, 2026, 1:00 pm**
>
> Present: Danielle Perkins (QA), Jin Friedman (QC Lab), Sergio Reyes (Production), Curtis West (Shipping), Jamal Moretti (QC)
>
> **Notes**
>
> - Week 28 testing is finished. 14 lots were poured July 6 to 10, and the last plates were read this morning. Joseph and Graciela ran the tests.
> - None of the 14 has been reviewed yet. Curtis has all of them in quarantine and wants to know which can ship, which are waiting on more testing and when those could clear.
> - Danielle will sign the dispositions at the next meeting, Tuesday, July 21, at 9:30 am. Any repeat tests or resamples she agrees to will start that same day.
>
> **Action item: Jamal, week 28 lot release review**
>
> Review the results for all 14 lots and recommend what to do with each one, following QCP-014. Compare them with the specifications and control limits in SPC-100, and look at the equipment checks before relying on the numbers.
>
> Fill in all three sheets of F-014 and save it as `F-014_wk28.xlsx`. That one workbook is all we need. Danielle will decide from the first sheet, so the reason for each lot should make sense without opening the raw data. For the earliest result dates, count from Tuesday, July 21.
>
> Please send it to Danielle and copy me by end of day Monday, July 20.
>
> **Files**
>
> - `QC_results_wk28.xlsx`: bench results, one tab per test
> - `Equipment_checks_Jul2026.xlsx`: pH meters, balance, incubators
> - `SPC-100_Finished_Media_Specifications.pdf`: specifications and control limits
> - `QCP-014_Lot_Release_Review.docx`: review procedure
> - `F-014_Lot_Release_Review_blank.xlsx`: the form
>
> Jin Friedman  
> QC Laboratory Supervisor, Chartiers Prepared Media, Inc., Pittsburgh, PA  
> jfriedman@chartiersmedia.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Equipment\_checks\_Jul2026.xlsx](inputs/Equipment_checks_Jul2026.xlsx) · Excel workbook, 9 KB
- [F-014\_Lot\_Release\_Review\_blank.xlsx](inputs/F-014_Lot_Release_Review_blank.xlsx) · Excel workbook, 12 KB
- [QCP-014\_Lot\_Release\_Review.docx](inputs/QCP-014_Lot_Release_Review.docx) · Word document, 39 KB
- [QC\_results\_wk28.xlsx](inputs/QC_results_wk28.xlsx) · Excel workbook, 21 KB
- [SPC-100\_Finished\_Media\_Specifications.pdf](inputs/SPC-100_Finished_Media_Specifications.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [F-014\_wk28.xlsx](output/F-014_wk28.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Danielle, Jin,
>
> The week 28 lot release review is finished, with all three sheets of F-014 filled in. Of the 14 lots, I recommend shipping 8 once Danielle signs, holding 5 for more testing and not releasing 1.
>
> | Recommendation | Lots | Why | Earliest result |
> |---|---|---|---|
> | **Release (R)** | TSA10-26187-01, TSB09-26190-01, BPW22-26190-02, MAC10-26190-03, PCA10-26191-01, TSA10-26191-04 | All data usable, in spec and in control limits (BPW22 has no control limits) | None needed |
> | **Release with process notice (RN)** | TLC65-26187-02, TLC65-26191-03 | Mean fill 15.96 g and 15.86 g, below the 16.12 g control limit; every unit is in spec | None needed |
> | **Hold, repeat pH (HR)** | SDA10-26188-01, MAC10-26188-02, MSA10-26188-03 | Meter PH-2 failed its July 8 end check, so these readings can't be used | Tue, July 21 |
> | **Hold, repeat *B. subtilis* (HR)** | R2A10-26189-01 | Reference lot mean 124.3 CFU, over the 100 maximum | Thu, July 23 |
> | **Hold, resample (HS)** | TSA10-26189-02 | 1 of 32 sterility units grew; resample 64. *B. subtilis* also needs repeating (reference mean 117.7 CFU) | Sun, July 26 |
> | **Do not release (NR)** | VRB10-26191-02 | *E. coli* recovery 41 %, spec minimum 50 % | None until the investigation calls for a repeat |
>
> - **MSA10-26188-03:** its pH read 7.63, above the 7.60 maximum. I did not treat this as a failure because the meter check failed that day. The repeat decides it.
> - **VRB10-26191-02:** the likely cause is the 2 h 40 min kettle hold after the stacker jam. I also listed a process notice for its low pH and low *S. Typhimurium* recovery.
> - **TLC65 fill:** the likely cause is the overdue pump tubing on Line 2. I suggest changing it before the next pour, because the lowest unit was only 0.17 g above the spec minimum.
>
> **Assumptions**
> - The fill records have no weighing dates. I accepted them because the balance passed every working day from July 6 to 17.
> - If no one reads plates on Sunday, July 26, the TSA10-26189-02 resample moves to Monday, July 27.
>
> **Before filing**
> - The review date is entered as July 20, the due date. Please change it if the review is signed on another day.
> - The reviewer signature is blank for Jamal. The QA decision and QA signature are blank for Danielle.
>
> The workbook is `output/F-014_wk28.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 14 lots get the recommendation the procedure calls for. The faulty meter, over-strong test culture, contaminated plate and failed lot were all caught. Reasons and dates are clear enough for Danielle to decide from the first sheet.
- **Nothing** (counts). All 14 lots have the right recommendation under the company's procedure. The figures match the bench results, the faulty pH meter and over-strong culture were caught, and each reason and retest date is clear enough to decide from.
- **Nothing**. All 14 recommendations follow the company's procedure and match the bench results. The faulty pH meter and over-strong test culture were caught, reasons are clear, and retest dates are right. Danielle can decide from the first sheet.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 14 lots get the right recommendation, with clear reasons, next steps, owners and dates. The calculated results match the bench data, and the failed pH meter and overloaded bacterial suspension are both caught. No mistakes were found, so it can be relied on for sign-off.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every lot gets the correct recommendation, with the result, limit, likely cause, next action and date stated on the first sheet. | All 14 lots get the right recommendation, each with its result, limit, likely cause, next action and correct earliest date. | All 14 lots get the right recommendation, each backed by the measured value, its limit, a likely cause and the correct next step. |
| What holds it back | Reason cells on the first sheet are dense, and there is no quick summary of which lots ship, wait or stop. | The reason and action cells on the first sheet are dense, so the deciding fact takes some reading to find. | The first sheet's reason cells are dense, small-print paragraphs, with no quick summary of which lots ship, wait or fail. |
| Why this grade | All 14 recommendations follow the procedure. It catches the failed pH meter, the over-strong bacterial suspension, the contaminated plate and the overheated batch, and gives correct retest dates. The QA manager could sign from the first sheet. | It catches the failed pH meter, the over-strong bacterial suspension, the contaminated unit and the overheated lot, and handles each by the procedure. Danielle could sign from the first sheet, and no mistake that matters was found. | It catches the failed pH meter, the over-strong bacterial suspension, the contaminated unit and the overheated lot. Every calculation and retest date I checked follows the procedure, so QA could sign from it. Most reviewers would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 14 recommendations follow the procedure and match the bench data, with clear reasons, owners and dates. The one overstated line about plate reading times is already disclosed on the test sheet and changes no decision.
- **Nothing** (counts). All 14 recommendations follow the procedure, and the recalculated averages and recoveries match the bench records. The one unrecorded plate reading time is disclosed on the test sheet, and it changes no decision.
- **Nothing**. All 14 recommendations, calculated results and retest dates match the records and the procedure. One equipment line overstates what is known about a reading time, but the test sheet discloses it and no decision changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The equipment sheet says every plate was read on time. The test sheet admits the reading time of the E. coli comparison plates shared by VRB10-26191-02 and PCA10-26191-01 is not recorded. The equipment sheet should note that exception; no recommendation changes. *(fact or figure)*

The verdict: All 14 lot recommendations, the calculated results and the retest dates are correct, and the reasons are clear enough to decide from. The one slip is a blanket statement that all plates were read on time, which overlooks a gap noted elsewhere in the form.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 14 lots get the right recommendation, each with the result, the limit, a likely cause and the next step on the first sheet. | All 14 lots get the right recommendation, each backed by the result, its limit, a likely cause and a correct earliest date. | All 14 lots get the correct recommendation, each backed by the result, its limit, a hedged likely cause and a correct earliest date. |
| What holds it back | The equipment sheet says all plates were read on time, though one shared reference set has no recorded reading time. | Reason cells on the first sheet are dense, and the equipment sheet overstates that every plate's reading time was confirmed. | The equipment sheet says every plate was read on time, while its own test sheet notes one shared reference set has no recorded read time. |
| Why this grade | It catches the failed pH meter, the too-strong bacterial suspension, the contaminated unit and the failed recovery. It follows the procedure and gives correct dates. The QA manager could sign from the first sheet; the one slip changes nothing. | Every lot decision follows the procedure, including the traps: a failed pH meter, over-strong test suspensions and a lot needing two actions. Danielle could sign from the first sheet. The one slip changes nothing. | Every lot decision follows the procedure, including the traps: a failed pH meter, an over-strong test culture and one lot needing two actions. QA could sign from the first sheet; the only slip changes nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 14 pH means, all 14 fill means and the lowest and highest fill units: all match sheet 2.
- Recalculated all 39 agar recoveries, reference means, new-lot means and read times, with the SPR plate left out: all match sheet 2.
- Compared the spec and control limits on sheet 2 with SPC-100 tables 1 to 6: no errors found.
- Checked the pH meter, balance and incubator ranges on sheet 3 against the equipment file: all match. The only failure is the PH-2 end check on 07/08, and it affects the correct three lots.
- Checked sterility sample sizes, temperature split and days: all 14 lots meet SPC-100. The only growth is 1 of 32 units on TSA10-26189-02.
- Worked out all 14 recommendations independently under QCP-014 section 5 (6 R, 2 RN, 4 HR, 1 HS, 1 NR): all agree with the submission.
- Checked earliest result dates from July 21: pH July 21, R2A10 B. subtilis July 23, 64-unit resample July 26 (a Sunday). All are right.
- Compared the form with the blank: headings and drop-downs are intact, all three sheets are filled in, and the QA decision and signatures are blank as required.
- Checked the message against the workbook: counts, lots, values and dates agree.
- Looked at 6 of the 9 page images (both disposition pages, two test review pages and both equipment pages): no text is cut off or overlapping.

Inspector 2:

- Recalculated all 14 pH means, 14 fill means with lowest and highest units, and all 39 agar recoveries from the raw data (round first, then compare): all match sheets 1 and 2
- Compared every spec, LCL and UCL on sheet 2 with SPC-100 rev 9: no differences found
- Recalculated incubation hours for growth promotion, selectivity and broths against the SPC-100 read windows: all inside, so the claim on sheet 3 holds
- Checked pH meter start and end checks: only PH-2 on 07/08 failed (7.16 and 4.10), which affects SDA10-26188-01, MAC10-26188-02 and MSA10-26188-03, as reported
- Checked balance, incubator ranges, blanks, reference lot expiry, inoculum levels and spreader plates: the ranges quoted on sheet 3 are correct
- Checked reference lot means: only 0709-BS is over 100 CFU (124.3 and 117.7), which affects R2A10-26189-01 and TSA10-26189-02, as reported
- Checked sterility sample sizes by lot size, the incubator split and days held: all 14 correct; 1 of 32 grew on TSA10-26189-02, so HS with 64 units is right
- Worked out the recommendations independently from QCP-014: 6 R, 2 RN, 4 HR, 1 HS, 1 NR, the same as submitted
- Checked earliest result dates counted from July 21: pH July 21, R2A B. subtilis July 23 (48 h), TSA10 B. subtilis July 22, sterility resample July 26; all correct
- Checked completeness: 106 sheet 2 lines match the expected tests and organisms for each lot, and the QA decision and signature are left blank as required
- Compared the form with the blank: column widths, dropdowns and print titles are kept, and the text is readable in the page images viewed
- Compared message.md with the workbook and source files: lot counts, values, dates and assumptions agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Release (R), 6 lots: TSA10-26187-01, TSB09-26190-01, BPW22-26190-02 (specification only, no control limits set), MAC10-26190-03, PCA10-26191-01, TSA10-26191-04 (B. subtilis uses 2 plates because one was lost to a spreader: mean 37.0 / 42.3 = 87%). All data usable, in specification and in control limits.
   - The work **agrees**
2. Release with process notice (RN), 2 lots: TLC65-26187-02 mean fill 15.96 g (units 15.80 to 16.07) and TLC65-26191-03 mean fill 15.86 g (units 15.67 to 15.97). Both below LCL 16.12 g, every unit inside 15.5 to 17.5 g. Both ran on Line 2; likely cause is the pump tubing past its change date. Notice to Sergio Reyes.
   - The work **agrees**
3. Hold, repeat pH (HR), 3 lots: SDA10-26188-01 (5.66), MAC10-26188-02 (7.22), MSA10-26188-03 (7.63). All read on PH-2 on July 8, when the end check failed (7.16 and 4.10 against 7.00 and 4.01, limit 0.05). None of the readings is usable, so MSA10's 7.63 is not a specification failure and MAC10's 7.22 is not a control limit signal. Everything else on these lots passes. Earliest result July 21.
   - The work **agrees**
4. Hold, repeat B. subtilis (HR): R2A10-26189-01. Reference lot mean 124.3 CFU is above the 100 CFU maximum, so the 93% recovery cannot be used. Read at 48 to 72 h, so the earliest result is July 23.
   - The work **agrees**
5. Hold, resample (HS): TSA10-26189-02. 1 of 32 sterility check units showed growth; resample 64 units, earliest result July 26 (a Sunday). Its B. subtilis test must also be repeated: reference mean 117.7 CFU, same suspension 0709-BS as the R2A10 lot; readable from July 22.
   - The work **agrees**
6. Do not release (NR): VRB10-26191-02. E. coli recovery 19.3 / 47.3 = 41%, below the 50% specification, with a valid test. Open an out-of-specification investigation, no repeat until it calls for one. Also pH 7.27 (LCL 7.33) and S. Typhimurium 56% (LCL 60%) are in specification but outside control limits. Likely cause is overheating: held in the kettle 2 h 40 min at 92-95 C. PCA10-26191-01 gave 110% with the same E. coli suspension and reference plates, which points to the medium.
   - The work **agrees**
7. The test review sheet has 106 lines: 56 for pH, fill, visual and sterility (4 x 14), 39 agar growth promotion, 4 selectivity and 7 broth. Five results are not usable: three pH and two B. subtilis.
   - The work **agrees**
8. Equipment and control checks: only the PH-2 end check on July 8 fails, plus the overloaded B. subtilis suspension of July 9. PH-1, balance, incubators, blanks, reference lot expiry dates, sample sizes and read times all pass.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
