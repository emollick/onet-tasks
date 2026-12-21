# Upgrade the gas hedge risk model

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 15987

> **O\*NET task:** Maintain or modify all financial analytic models in use.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a power agency's Excel model for valuing natural gas hedges to a new approved version, test it, and run October month-end on it. |
|:---|:---|
| Employer (invented) | Big Bend Public Power Agency, Tallahassee, FL |
| To hand over | Excel workbook (working valuation and risk model, v3.5) |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket RISK-1187**  
> **Opened:** Wed, November 4, 2026  
> **From:** Olga Simpson, Director of Risk Management  
> **Assigned to:** Rebecca Richardson, Quantitative Analyst  
> **Due:** Tue, November 10, 2026, end of day  
> **Subject:** RM-004 gas hedge model: build v3.5 and run October month-end on it
>
> Hi Rebecca,
>
> Thank you for taking RM-004 over from Kai. I know it's a busy first month, and I'm really glad it's in your hands.
>
> The committee approved the model change on October 22, and I'd like October month-end to be the first run on the new version. Could you please:
>
> 1. Update the workbook from v3.4 to v3.5 with everything in MCR-2026-05. The spec and release tests are in there.
> 2. Run v3.5 for October 30, using the month-end marks, the factor history and the October deal activity from ETRM.
> 3. Bring the Notes, RunLog and ChangeLog tabs up to date, so the next person can pick it up as easily as I hope you can.
>
> Please send back one file, `GasHedge_MTM_VaR_v3.5.xlsx`, set to October 30 on the new settings. Keep it a live model with working formulas, since we'll roll it again for November. The Release Test results can be pasted values.
>
> The Summary tab goes straight into Debra's packet for the Risk Oversight Committee on Thursday the 12th, so it should still print on one page. Natalie will do the post-release review from your Release Test tab.
>
> I've attached the Sabal Ridge confirm as well. It's our first basis deal and I thought it would help to see the actual terms.
>
> Thanks so much, and welcome aboard!
>
> Olga
>
> **Attachments**
> - GasHedge_MTM_VaR_v3.4.xlsx
> - MCR-2026-05_RM-004_v3.5.docx
> - month_end_marks_20261030.csv
> - risk_factor_history.csv
> - etrm_deal_activity_oct2026.csv
> - Confirm_SABR_G26-016.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Confirm\_SABR\_G26-016.pdf](inputs/Confirm_SABR_G26-016.pdf) · PDF, 4 KB
- [GasHedge\_MTM\_VaR\_v3.4.xlsx](inputs/GasHedge_MTM_VaR_v3.4.xlsx) · Excel workbook, 78 KB
- [MCR-2026-05\_RM-004\_v3.5.docx](inputs/MCR-2026-05_RM-004_v3.5.docx) · Word document, 39 KB
- [etrm\_deal\_activity\_oct2026.csv](inputs/etrm_deal_activity_oct2026.csv) · CSV table, 1 KB
- [month\_end\_marks\_20261030.csv](inputs/month_end_marks_20261030.csv) · CSV table, 2 KB
- [risk\_factor\_history.csv](inputs/risk_factor_history.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GasHedge\_MTM\_VaR\_v3.5.xlsx](output/GasHedge_MTM_VaR_v3.5.xlsx) · Excel workbook, 134 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Olga, v3.5 is ready: `GasHedge_MTM_VaR_v3.5.xlsx`, live, set to October 30 on the new settings. **October VaR is AMBER, at 82.9% of the limit.** Please let Debra know before Thursday.
>
> | October 30 | v3.5 official | v3.4 method, no basis deals |
> |---|---|---|
> | Fair value | \$1,680,634 | \$2,183,279 |
> | HH delta, MMBtu | 11,427,744 | 12,089,957 |
> | Zone 3 basis delta, MMBtu | 5,977,802 | n/a |
> | 95% 5-day VaR | \$4,145,180 (AMBER) | \$3,670,303 (GREEN) |
>
> **Why VaR is amber**
> - **Market:** on the v3.4 method, VaR rose from \$2.56m in September to \$3.67m. Daily strip volatility went from 1.5% to 2.1%.
> - **Method:** the three-factor method adds \$0.58m, because it puts more weight on the sharp moves in late October. The new basis deals add \$0.09m. The option changes take off \$0.20m.
> - Even without the basis deals, VaR would be amber, at 81.1%.
>
> **Fair value:** using each month's own volatility lowers it by \$0.62m. The 68.4% front-month figure was overstating the later options.
>
> **Release tests**
> - **Test 1:** passes. September reproduces the RunLog within \$1 and 1 MMBtu.
> - **Test 2:** all steps are on the Release Test tab, ready for Natalie. A separate recalculation outside Excel agrees with every step.
> - **Sabal Ridge:** the deal matches the signed confirm. I had no confirm for the other basis deal, G26-018 with Calloway.
>
> **Additions beyond the change request**
> - An IN/OUT setting for basis deals on Inputs, needed for test steps 0 to 2.
> - A block on Summary showing both methods, since the committee asked to see them. It still prints on one page.
> - Three more check cells on Summary. The flat vol now reads from the Curve tab instead of being typed.
>
> **Questions for you**
> 1. Who carries a basis month between the NYMEX last trade date and the Inside FERC index? On November 30 the model will drop December for Sabal Ridge (465,000 MMBtu) before its index is published. I followed the change request and logged this as issue 15. It doesn't affect October.
> 2. Is November 10 the right run date? I used the ticket's due date in RunLog and ChangeLog, with R. Richardson as the preparer. Please correct either if needed.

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

- **Nothing**. An independent recalculation from the source files matched the official October figures and every step of the October release test. The model stays live, the committee page prints on one sheet, and the logs and instructions are current.
- **Nothing** (counts). I recalculated the October value, sensitivities and risk figure from the source files and they match exactly. Every requested change is in, the release tests pass, the committee page fits one sheet, and the notes are up to date.
- **Nothing**. I recalculated the October figures from the source files and every one matched. All requested changes are in, the September test ties to the log, the summary prints on one page, and the notes are up to date.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The updated model is a working file that makes every approved change, and its October 30 figures and release tests hold up when recalculated. The one-page summary correctly shows risk at 82.9% of the limit, an amber warning. No mistakes were found.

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
| What it does best | Every approved model change works live and can be switched back, and the release tests tie to the September log within a dollar. | Every requested model change works live, release tests reproduce September to the dollar, and the one-page Summary shows the amber VaR status plainly. | Every official October figure matches an independent recalculation from the source files, and the workbook stays a live model with switchable old and new methods. |
| What holds it back | The Summary shows VaR moving to amber but does not explain why; that reasoning sits on the Release Test tab. | The committee page shows VaR turning amber under the new method but leaves the reason to the Release Test tab. | The move to amber is shown on the Summary but not explained there; the reader must go to the Release Test tab for the cause. |
| Why this grade | The figures are right, the old method can be reproduced with a switch, and the committee page fits one sheet. It also adds useful checks and flags a real gap in how basis months expire before November's run. | The risk figures hold up, including an independent recheck of the headline VaR. Old and new methods can be switched, the handover notes are thorough, and it spots a real gap in basis-deal timing before November. | All requested changes are built and the numbers are right. Both release tests are documented, the committee page fits one sheet, and it raises a real timing gap in basis deals that most analysts would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every October figure from the source files and all matched. The model is live, the requested changes and tests are in, the committee page fits one sheet, and the amber warning is stated plainly.
- **Nothing** (counts). An independent recalculation from the source files matched the October value, sensitivities and risk figure. All requested changes, tests and records are there, the formulas work, and the committee page prints on one sheet.
- **Nothing**. I rebuilt the October figures from the source files and every one matched. The September test passes, the formulas are live, the summary prints on one page, and the notes and logs are up to date.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The updated model does everything the change request asked, and its October figures and release tests hold up when recalculated independently. It stays live, prints the committee page on one sheet and clearly flags the amber risk result. No mistakes were found.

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
| What it does best | Every change in the request is built as live formulas, and the October figures match an independent recalculation from the source files exactly. | Every change in the approved request is built live, and the October figures match an independent recalculation from the source files to the dollar. | Every headline figure ties exactly to an independent recalculation, and the live workbook switches cleanly between old and new methods. |
| What holds it back | The old-method comparison on Summary relies on values pasted into RunLog, so next month's user must switch settings and copy figures by hand. | The packet page is dense, and it does not explain to the committee why the risk figure turned amber; only the message does. | The one-page Summary is dense, and the reasons for the amber result appear only in the message, not on the committee page. |
| Why this grade | The numbers are right, the release tests pass, and the committee page prints on one sheet. It also says plainly that risk has reached the amber warning level, explains why, and spots a real gap affecting November. | The numbers are right, the tests are complete and the summary prints on one page. It also flags the amber result, explains its causes and spots a real timing gap that will affect November. | All requested changes are built correctly and both release tests are documented. The amber risk result is flagged and explained up front. It also spots a November timing gap in the new deals that most analysts would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the October book in Python straight from the v3.4 trades, the ETRM file, the marks and the factor history. MTM 1,680,634, HH delta 11,427,744, Z3 basis delta 5,977,802 and VaR 4,145,180 all match the workbook.
- Recomputed every Test 2 step (0 to 4) and the memo line independently. All agree to well under \$1 and 1 MMBtu.
- Recalculated the workbook in LibreOffice at each settings combination. The toggles reproduce steps 0 to 4 and the 'Official settings' flag works.
- Repeated Test 1 by following the instructions on the Release Test tab. It gives 5,295,779 / 11,030,039 / 2,555,430 with 15 live deals, matching the September RunLog line.
- Compared the Curve, Calendar and PriceHist inputs cell by cell with the source files. No differences.
- Checked the October trades, the G26-011 termination and the SABR threshold against ETRM and the change request. All are entered correctly.
- Checked G26-016 against the Sabal Ridge confirm for price, volume, months, side and payment timing. It matches, with a total of 1,815,000 MMBtu.
- Checked formula consistency down the Ladder, PriceHist, VaR, Trades and Curve columns. No broken or hard-coded rows.
- Checked the EWMA weights: 100 changes ending 30-Oct, decay 0.94, zero mean, sum of 1. The stand-alone VaRs match my own figures.
- Simulated a November 30 roll using the Notes steps and dummy marks. The model recalculates without errors and the checks behave as described.
- Checked the attribution figures in the message (0.58m, 0.09m, -0.20m, -0.62m, 81.1%, 82.9%). All tie to the Release Test tab.
- Rendered the Summary. It prints on one page and is legible, with the BASIS line, VaR by factor, SABR and the parallel run shown.
- Reviewed Notes, RunLog and ChangeLog. They are updated, issues 10 to 13 are closed, 14 stays deferred and 15 is logged.

Inspector 2:

- Rebuilt the October book, curve and valuation in Python from the source files. Fair value \$1,680,634, HH delta 11,427,744, Zone 3 basis delta 5,977,802 and VaR \$4,145,180 all agree with the workbook.
- Recomputed Test 2 steps 0 to 4 and the memo line independently. MTM, HH delta and VaR agree at every step.
- Recomputed the EWMA covariance (decay 0.94, 100 changes, zero mean, weights rescaled) and the stand-alone VaRs. They agree: 1,399,735 / 2,705,093 / 376,065.
- Switched the Inputs settings in the delivered file and recalculated in LibreOffice. The live model reproduces every pasted Release Test 2 figure.
- Repeated Test 1 in the delivered file with the 30 September marks and book. It gives 5,295,779 / 11,030,039 / 2,555,430, which matches RunLog.
- Compared Calendar, Curve, PriceHist and Trades with the marks, history and ETRM files cell by cell. No differences; the G26-011 termination is booked and 18 live deals is right.
- Checked G26-016 against the Sabal Ridge confirm: side, price, volume, 1,815,000 MMBtu total, dates and \$2,000,000 threshold all agree.
- Checked Ladder formulas for consistency down all 130 rows. No broken or hard-coded cells.
- Rolled the model to 30 November with dummy history. It calculates, the structural checks read OK, and RunLog reads NOT LOGGED as the Notes say it should.
- Rendered the Summary, VaR, RunLog, ChangeLog, Release Test, Trades and Notes tabs. Summary prints on one readable page with every item section E asks for.
- Checked the figures and reasons in the message (0.58m, 0.09m, -0.20m, 0.62m, 81.1%, 465,000 MMBtu). All are supported; EWMA weighting alone lifts single-factor VaR, so the stated cause holds.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Release Test 1 (30 Sep 2026, v3.4 settings, September book and marks): MTM \$5,295,779, HH delta 11,030,039 MMBtu, 95% 5-day VaR \$2,555,430, matching the RunLog line.
   - The work **agrees**
2. Release Test 2 step 0 (30 Oct, v3.4 methods, flat vol 68.4% = Dec-26 ATM vol, basis deals left out, G26-011 terminated, G26-015 and G26-017 added): MTM \$2,183,279, HH delta 12,089,957, VaR \$3,670,303 (strip daily vol 2.0745%).
   - The work **agrees**
3. Step 1 (+ LN option expiry): MTM \$2,174,949, HH delta 12,076,823, VaR \$3,666,262. Step 2 (+ vol by contract month): MTM \$1,554,130, HH delta 11,427,744, VaR \$3,475,180.
   - The work **agrees**
4. Step 3 (+ basis deals G26-016 \$48,220 and G26-018 \$78,284): MTM \$1,680,634, HH delta unchanged at 11,427,744, v3.4-method VaR unchanged at \$3,475,180. Zone 3 basis delta is 5,977,802 MMBtu.
   - The work **agrees**
5. Official v3.5 result at 30 Oct 2026: MTM \$1,680,634; by product SWAP \$717,298, CALL \$548,137, COLLAR \$288,695, BASIS \$126,504 (18 live deals).
   - The work **agrees**
6. Three-factor VaR \$4,145,180. Exposures: HH front \$10,013,049 (Dec-26 to Feb-27), HH back \$35,528,707, basis 5,977,802 MMBtu. EWMA daily vols 3.800%, 2.070% and \$0.01710. Stand-alone VaR \$1,399,735, \$2,705,093 and \$376,065.
   - The work **agrees**
7. VaR is 82.9% of the \$5,000,000 limit, so the Summary status moves from GREEN to AMBER (80% trigger). The v3.4 method would show 69.5% to 73.4%.
   - The work **agrees**
8. Counterparty MTM at 30 Oct: Calloway \$603,184, Pinebrook \$584,551, Redfern \$260,070, Harmon & Voss \$184,610, Sabal Ridge \$48,220 against a new \$2,000,000 threshold; all GREEN.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
