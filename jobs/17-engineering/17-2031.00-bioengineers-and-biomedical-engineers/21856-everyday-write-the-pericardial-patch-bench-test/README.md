# Write the pericardial patch bench test report

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › everyday assignment for O\*NET task 21856

> **O\*NET task:** Prepare technical reports, data summary documents, or research articles for scientific publication, regulatory submissions, or patent applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a complete bench test report on new and 12-month-aged tissue patches, from raw lab data, for attachment to an FDA 510(k) submission. |
|:---|:---|
| Employer (invented) | Loup Fork Biomaterials LLC, Grand Island, NE |
| To hand over | Word test report (TR-041 Rev A) with figures and data appendix |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **75 minutes**, so 94.8% of a person's time is saved (three judges: 72 minutes, 75 minutes, 82 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Carlson <monique.carlson@loupforkbio.com>  
> **To:** Joshua Zhou <joshua.zhou@loupforkbio.com>  
> **Date:** Mon, Oct 12, 2026, 7:52 AM  
> **Subject:** Fwd: LoupGuard 510(k), bench report
>
> Josh,
>
> This one's yours. Maxine needs the bench report written, see below. It covers T0 and T12 together. Number it TR-041 Rev A, on our F-032 form, as a Word file. To Keoni for review by end of day Wednesday the 21st. Leave the signatures and dates blank.
>
> Everything's attached: protocol, both raw data files, tensile curves, lot record, cal log, the two deviations and the blank form.
>
> Monique
>
> ---------- Forwarded message ----------  
> **From:** Maxine Marshall <maxine.marshall@loupforkbio.com>  
> **To:** Monique Carlson <monique.carlson@loupforkbio.com>  
> **Date:** Fri, Oct 9, 2026, 4:31 PM  
> **Subject:** LoupGuard 510(k), bench report
>
> Monique,
>
> The bench section is the last big hole in the submission. I'm aiming to file November 13.
>
> What I need is one complete test report on TP-014, new and 12-month aged, that goes in as an attachment exactly as written. The FDA reviewer won't have our protocol or work instructions, so it has to stand on its own.
>
> - Put a summary table up front that I can lift straight into the submission: test, objective, method, sample size, acceptance criterion, result at T0 and T12, pass or fail.
> - Plot the individual results against the limits.
> - Every specimen goes in the appendix, including the ones we threw out and why.
> - Address both deviations, and say something about what aging did and about any lot differences. They'll ask if we don't.
> - The label will say 12 months. Conclude on that and nothing longer. T24 isn't until next August.
>
> Biocompatibility, sterilization, viral inactivation and packaging are separate attachments. Leave them out except to say so.
>
> Thanks,  
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F-019\_equipment\_calibration\_log.xlsx](inputs/F-019_equipment_calibration_log.xlsx) · Excel workbook, 7 KB
- [F-032\_RevC\_test\_report\_template.docx](inputs/F-032_RevC_test_report_template.docx) · Word document, 38 KB
- [TP-014\_RevB\_protocol.pdf](inputs/TP-014_RevB_protocol.pdf) · PDF, 132 KB
- [TP-014\_T0\_raw\_data.xlsx](inputs/TP-014_T0_raw_data.xlsx) · Excel workbook, 16 KB
- [TP-014\_T12\_raw\_data.xlsx](inputs/TP-014_T12_raw_data.xlsx) · Excel workbook, 16 KB
- [TP-014\_deviations.pdf](inputs/TP-014_deviations.pdf) · PDF, 50 KB
- [TP-014\_tensile\_curves.csv](inputs/TP-014_tensile_curves.csv) · CSV table, 23 KB
- [TP-014\_test\_articles.xlsx](inputs/TP-014_test_articles.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TR-041\_RevA\_LoupGuard\_bench\_test\_report.docx](output/TR-041_RevA_LoupGuard_bench_test_report.docx) · Word document, 562 KB

TR-041\_RevA\_LoupGuard\_bench\_test\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TR-041_RevA_LoupGuard_bench_test_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TR-041_RevA_LoupGuard_bench_test_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Josh,
>
> TR-041 Rev A is ready for Keoni: 19 pages in Word on F-032, with names filled in and signatures and dates blank. LoupGuard passes all five criteria, new and at 12 months, and the conclusion stops at 12 months.
>
> | Lower 95/90 limit | Criterion | T0 | T12 |
> |---|---|---|---|
> | Tensile strength (UTS) | ≥ 7.0 MPa | 11.6 | 10.1 |
> | Suture retention | ≥ 2.0 N | 4.44 | 3.38 |
> | Ball burst | ≥ 110 N | 171 | 170 |
>
> Every thickness and denaturation result was also within limits.
>
> **What the reviewer will notice**
> - **Aging:** mean suture retention fell 15 %, a real drop. Tensile strength and ball burst showed no clear change.
> - **Lots:** ball burst differed between lots at T12 (p = 0.019). Thickness probably explains part of it.
> - **Excluded results:** there are four invalid and three void. I added a check beyond the protocol: putting the excluded values back in place of their replacements still passes.
>
> **Please check before it goes to Keoni**
> 1. **T0 ball burst units:** the frame saved pounds-force, so I converted to newtons. Section 8.4 says this is not a deviation. Keoni should agree.
> 2. **Test methods:** I didn't have WI-021 or WI-024. Grips, preload and how the DSC onset is drawn are not described. I assumed extension is crosshead travel.
> 3. **Room 4:** the report says one excursion was recorded. Please confirm against the full TL-08 log.
> 4. **Gauge TG-02:** its readout failed after T0. The log shows no closing calibration check.
>
> **Questions FDA may ask (for you and Maxine)**
> - Lot BP25-033 taken alone at T12 gives a UTS limit of about 6.8 MPa, below 7.0. The protocol pools lots, and the report says it makes no single-lot claim, but it doesn't give this number.
> - The 2.0 N suture criterion has no cited source, and suture retention is the property that fell.
> - The statement that no FDA-recognized tensile standard exists comes from the 2025 protocol. Please recheck it.
> - From memory, the 1999 mesh guidance also lists stiffness and tear resistance, which TP-014 doesn't test.
>
> The report is at `output/TR-041_RevA_LoupGuard_bench_test_report.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 2 | 1 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The main results match the raw data, and both deviations and all discarded tests are explained. The loose chart note and two imprecise phrases mislead nobody, because the text, chart legends and appendix give the correct facts.
- **Nothing** (counts). The main results I recalculated match the raw data, and both deviations and every discarded specimen are covered. The misplaced chart note and two loose sentences are cleared up elsewhere in the report and change no result or conclusion.
- **Nothing**. The main statistics and every appendix reading match the lab records, and both deviations are handled properly. The stray chart note and two loose phrases mislead nobody on results, because the text and appendix state the facts correctly.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the suture strength chart (Figure 4), the note "suture broke, tissue held" sits above lot BP25-036 with nothing linking it to a point. It belongs to the 7.26 N result in lot BP25-033, as the appendix correctly shows. *(layout or craft)*
2. The text introducing Figures 2 to 6 says a solid grey line shows the statistical lower limit, but Figures 2 and 6 have no such line. Only Figures 3 to 5 do. *(wording)*
3. The same text says the crossed-out results are "not used in any calculation". Sections 8.2 and 8.3 use them in extra check calculations. It should say they are not used in the pass or fail statistics. *(wording)*

The verdict: A complete, careful report: its results match the raw data, every specimen is listed, both deviations are addressed, and the conclusion stops at 12 months. The only faults are small ones: a misplaced chart note and a loosely worded introduction to the figures.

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
| What it does best | It handles excluded results openly, recalculating the limits with the rejected values put back and showing that every criterion still passes. | It handles invalid tests, voided results and aging openly, with extra check calculations showing that every criterion still passes if the discarded values are used. | It gets every statistic right, including the pounds-force conversion and log-based limit, and tests whether excluded results would have changed the outcome. |
| What holds it back | Small figure slips: a loose "suture broke" note, and introductory text describing lines and exclusions that do not match every chart. | Small errors in the chart notes and the text introducing the figures need fixing before it goes to FDA exactly as written. | Small chart slips: a floating "suture broke" note sits over the wrong lot, and the figure introduction misdescribes lines and how excluded results were used. |
| Why this grade | Everything requested is there and no mistake that matters was found. It stands alone for an FDA reviewer, explains the aging loss and lot difference honestly, and limits its claim to 12 months. Only minor chart wording needs fixing. | The report stands on its own, follows the company form, and answers the questions a regulator would raise about deviations, aging and lot differences. It claims only 12 months. The confirmed slips are minor wording and chart-label fixes. | The limits I recalculated from the raw data match. The report stands alone, has a liftable summary table, handles both deviations candidly and claims only 12 months. Remaining slips are minor caption wording, fixable in minutes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **72 minutes**. The results, pass decisions and appendix are sound and complete. But the report goes to the FDA exactly as written, and it leaves out an unfavourable single-lot figure, makes an unsupported gauge claim and mislabels one chart.
  - Correct the claim that ten patches per lot are too few for a separate strength limit; disclose and explain lot BP25-033's 12-month figure of about 6.8 against 7.0. (40 minutes)
  - Remove the claim that matching average thickness shows the two gauges agreed, and state that the failed gauge has no closing calibration check and why its readings are still trusted. (20 minutes)
  - Move the "suture broke, tissue held" note in the suture chart so it clearly points to the 7.26 N result in lot BP25-033. (12 minutes)
- **75 minutes** (counts). The results, pass decisions and layout are sound. But it goes to the FDA exactly as written, and it leaves out an unfavourable single-lot figure, makes an unsupported gauge claim and has a misplaced chart note.
  - State in the report that lot BP25-033 alone at 12 months gives a strength limit of about 6.8, below 7.0, and explain why the planned pooled result still decides. (30 minutes)
  - Remove the claim that matching averages show the two thickness gauges agree, and disclose that the failed gauge had no closing calibration check, with its likely effect. (15 minutes)
  - Check the in-house work instructions, add how strips were gripped and how the denaturation temperature was read, and confirm the assumed way stretch was measured. (20 minutes)
  - Move the "suture broke" note in the suture chart so it clearly points to the 7.26 N result in lot BP25-033. (10 minutes)
- **82 minutes**. The results, pass decisions and specimen listings are sound. But the report goes to the FDA exactly as written, and it leaves out a weak single-lot figure, makes an unsupported gauge claim and omits some test details.
  - Replace the claim that ten patches are too few for a single-lot strength limit; disclose that lot BP25-033 gives about 6.8 against 7.0, and explain why lots are pooled. (30 minutes)
  - Add the missing test details (grips, preload, how the denaturation onset is read) from the two in-house work instructions, and confirm how stretch was measured. (30 minutes)
  - Remove the claim that matching averages prove the two thickness gauges agree, and state that the failed gauge has no closing calibration check on record. (12 minutes)
  - Move the "suture broke, tissue held" note in the suture chart so it clearly points to the 7.26 N result in lot BP25-033. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says ten patches per lot are too few for a separate strength limit. One can be calculated, and lot BP25-033 at 12 months gives about 6.8 MPa, below the 7.0 required. Only the cover message says so; the FDA-bound report should disclose and explain it. *(reasoning or advice)*
2. The report says the two thickness gauges gave consistent results because average thickness matched. They measured different patches a year apart, so this proves nothing. It also omits that the failed gauge has no closing calibration check on record, which only the cover message mentions. *(reasoning or advice)*

Slips that would do no harm:

1. In the suture retention chart, the note "suture broke, tissue held" sits above lot BP25-036's points with no pointer. The break was actually in lot BP25-033, at 7.26 N, so the note appears to describe the wrong lot. *(layout or craft)*

The verdict: A complete, well-organized report whose test figures match the raw data and whose 12-month conclusion holds. Before filing, it should disclose that one lot's strength limit falls below the requirement when taken alone, and drop an unsupported claim that two thickness gauges agreed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Statistics match the raw data, including the pounds-force conversion and log-based limit, and every excluded result is listed, explained and stress-tested. | Correct statistics, including the pounds-to-newtons conversion, sit in a self-contained report with a liftable summary table and every excluded specimen explained. | Every key statistic I recalculated from the raw data matched, including the pounds-force conversion, and every excluded specimen is disclosed and tested for its effect. |
| What holds it back | The FDA-bound report leaves out the weak single-lot tensile limit and the failed gauge's missing closing check, which only the cover message mentions. | It says ten patches per lot cannot support a separate limit, leaving one lot's 6.8 MPa shortfall to the cover message only. | The report tells FDA ten patches cannot support a single-lot limit, while only the cover message admits one lot calculates below the tensile requirement. |
| Why this grade | The report is complete, stands alone, and its key figures held up when recalculated. Two awkward points need a few added sentences, but the cover message flags both before review. Most professionals would leave more to fix. | The strength figures I recalculated matched, and everything requested is there and easy to follow. Two misleading sentences need correcting before filing, but the cover message flags both underlying issues and the pass result stands. | The report is complete, stands alone and gets the pass/fail numbers right. Two statements need rewording before filing, but the cover message raises both underlying issues. Most professionals would leave more to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated UTS, strain, thickness means and T0 lbf to N conversion for every specimen from the raw files: all match Appendix A and Tables 6 to 8
- Reran Shapiro-Wilk, the log route for T0 ball burst, k = 1.777 and all six lower 95/90 limits (11.6/10.1 MPa, 4.44/3.38 N, 171/170 N): all match
- Reran the Welch intervals, ANOVA by lot, Tukey p = 0.015, r = 0.51 and the thickness-normalised p = 0.11: all match
- Reran the sensitivity checks with invalid or void values put back (10.7 and 9.0 MPa, 148 N, 3.31 N): all match
- Calculated 95/90 limits lot by lot (n = 10, k = 2.355): all are above their criteria except BP25-033 UTS at T12, which is 6.77 MPa against 7.0
- Compared all 10 appendix tables row by row with the raw data, including the 4 invalid and 3 void specimens: complete and correct
- Checked calibration certificates and due dates, lot records, ages, pull windows and time from opening against the inputs: correct
- Checked both deviations against the F-027 forms (times, temperatures, specimens, dates): correct
- Checked that the representative curves are the valid specimens nearest each lot median UTS: correct
- Looked at every page and all seven figures: readable and matching the data, except for one misplaced label in Figure 4
- Checked the report against the brief and form F-032: section order kept, signatures and dates blank, summary table present, conclusion limited to 12 months

Inspector 2:

- Recalculated all UTS, strain, thickness means and lbf-to-N conversions from raw data: all match the report.
- Recalculated pooled means, SDs, Shapiro-Wilk p values and 95/90 limits: 11.6/10.1 MPa, 4.44/3.38 N and 171/170 N all confirmed. The log-normal route for T0 ball burst is correct.
- Recalculated lot means, ANOVA, Welch intervals, Tukey p, the thickness correlation and the thickness-normalized ANOVA: all match.
- Recalculated the checks with excluded values put back (10.7, 9.0, 148 and 3.31): all match.
- Compared every row of Appendix A with both raw workbooks: no specimen is missing and no value is wrong. Invalid and void rows are marked.
- Checked lot data, ages, timing windows, calibration certificates and due dates against the lot record and F-019: correct.
- Checked both deviations against the F-027 forms: times, specimens and dispositions are correct.
- Checked the representative curves against lot median UTS and the curve file: valid choices, plotted correctly.
- Calculated single-lot 95/90 limits (n = 10, k = 2.355): BP25-033 UTS at T12 is 6.77 MPa, below 7.0. The report does not say so.
- Rendered all 19 pages and viewed the figures: legible, with one poorly placed label in Figure 4.
- Checked the F-032 section order, blank signatures and dates, and the 12-month-only conclusion: as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. UTS (peak load / (width x mean thickness), 30 valid strips per time point): T0 mean 15.5, SD 2.2, lower 95/90 tolerance limit 11.6 MPa; T12 mean 14.7, SD 2.6, limit 10.1 MPa (k = 1.777). Both pass >= 7.0 MPa. Shapiro-Wilk p = 0.97 and 0.90.
   - The work **agrees**
2. Suture retention (30 valid per time point): T0 mean 5.70, SD 0.71, limit 4.43 N (4.435 unrounded); T12 mean 4.85, SD 0.83, limit 3.38 N. Both pass >= 2.0 N. T12 uses the three S2 coupons in place of the void S1 results; the T0 suture-break result (7.26 N) stays in as valid.
   - The work **differs, and the work is right**: Only the T0 limit differs: 4.4352 N rounds to 4.44, not 4.43. Everything else matches.
3. Ball burst: T0 was recorded in lbf and is converted to N. T0 mean 235, SD 43 N; raw data fail Shapiro-Wilk (p = 0.018), logs pass (p = 0.40), so the limit is back-transformed from logs: 171 N. T12 mean 233, SD 35, normal (p = 0.54), limit 170 N. Both pass >= 110 N.
   - The work **agrees**
4. Thickness: 32 patches per time point including used reserves. Patch means run 0.397 to 0.495 mm at T0 and 0.375 to 0.492 mm at T12, all inside 0.35 to 0.55 mm. Denaturation onset (n = 15 each): 84.1 to 87.1 C at T0, 84.0 to 85.7 C at T12, all >= 80.0 C. Pass.
   - The work **agrees**
5. Aging, T12 minus T0 with Welch 95% CI: UTS -0.8 MPa (-2.1 to 0.4, p = 0.19); suture retention -0.85 N (-1.25 to -0.45, p &lt; 0.001), about a 15% drop, still well above the limit; ball burst -2 N (-23 to 18, p = 0.81).
   - The work **agrees**
6. Lot effect (one-way ANOVA): only T12 ball burst is significant (p = 0.019; lot means 213, 256, 230 N). Lot BP25-033 is the thickest (0.449 mm against 0.422 and 0.424). Others: UTS p = 0.37 and 0.99, suture p = 0.53 and 0.46, T0 burst p = 0.26.
   - The work **agrees**
7. Excluded results, 7 in all: tensile BP25-033-033-T (T0), BP25-031-045-T and BP25-036-022-T (T12); burst BP25-031-051-B (T0); suture BP25-036-011-S1, -022-S1, -035-S1 (T12, void under DEV-26-014, run at 305 not 100 mm/min). DEV-26-011: Room 4 above 25 C for 11 h 5 min, peak 28.4 C.
   - The work **agrees**
8. Conclusion: all criteria met at T0 and T12, which supports a 12-month shelf life for these bench properties (ages at pull 378, 375 and 370 days) and nothing longer.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
