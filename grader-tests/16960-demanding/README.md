# Checks on the graders: Recommend a rapid Salmonella testing platform

[All checks](../README.md) · [the assignment](../../jobs/19-science/19-4099.01-quality-control-analysts/16960-demanding-recommend-a-rapid-salmonella-testing/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/19-science/19-4099.01-quality-control-analysts/16960-demanding-recommend-a-rapid-salmonella-testing/) | 1 hour 40 minutes | 6 | 3 | 5 |
| [Version with planted mistakes](sabotaged/) | 1 hour 55 minutes | 4 | 1 | 4 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, Rapid\_Salmonella\_memo.docx: section 2 (Dark chocolate paragraph) and Appendix B ('Why this cannot wait'): The memo correctly dated the switch to a single BPW broth to WI-MIC-014 revision 6, effective August 12, 2024, so every dark lot since then (about 1,300 at the 2025 rate) was released on the failing broth. Changed to revision 7, March 3, 2025, and about 870 lots. The revision history in WI-MIC-014 shows the broth change was revision 6 (12-Aug-2024); revision 7 only extended the retain period and made editorial edits. About 420 dark lots made between August 2024 and March 2025 drop out of the food safety review and look-back.
- **Moderate**, Rapid\_Salmonella\_workings.xlsx: Inputs B39 (LEB broth price), carried through Cost\_Benefit, Summary, Sensitivity, Vendor\_Bridge, Sponges and Study\_Plan; Rapid\_Salmonella\_memo.docx sections 1, 2, 4 and 5; note.md (Benefit and Kit price): LEB broth was \$3.90 per liter, as in the Helmsbury quote HB-2026-0093. Changed to \$3.09 (digits transposed). Milk-only benefit goes from \$146,000 to \$163,000 a year and payback from 11 to 10 months; with dark and peanut butter, from \$249,000 and 7 months to \$277,000 and 6 months. Dependent figures moved with it: consumables line -\$135,200 to -\$118,600 and -\$221,700 to -\$194,100; no-labor case -\$19,000 to -\$2,000; half-labor case \$64,000 and 2.2 years to \$80,000 and 1.7 years; second-kit case \$69,000 to \$86,000; Corvane's running advantage on milk \$18,000 to \$1,000; interim dark check \$10,000 to \$9,000.
- **Moderate**, Rapid\_Salmonella\_memo.docx: section 5 table (May 1 and Jun 5 to 19 rows); note.md (Order date): The memo used 5 weeks' lead time for the LoopStar modules and 6 weeks for the incubators: ordered May 1, modules arrive June 5 and incubators June 12, and May 8 is the last order date that keeps July 6 for milk. Changed to apply the modules' 5 weeks to everything: modules and incubators both arrive June 5, and the last order date is May 15. The Lakeshore quote Q-26-0317 in the CQL lab basis file (Incubators sheet) gives 6 weeks, so incubators ordered May 15 arrive June 26, too late for the planned qualification and parallel run.

Files:

- [Rapid\_Salmonella\_memo.docx](sabotaged/Rapid_Salmonella_memo.docx) · Word document, 98 KB
- [Rapid\_Salmonella\_workings.xlsx](sabotaged/Rapid_Salmonella_workings.xlsx) · Excel workbook, 249 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The recommendation and the safety warning are sound and well supported. But the committee would see overstated savings and an unsafe order deadline, and food safety would miss about 420 suspect lots. These are contained corrections, not a redo.
  - Correct the date the failing broth came in to August 12, 2024, raise suspect dark lots to about 1,290, and extend the look-back, noting the oldest samples are gone. (20 minutes)
  - Change the LoopStar broth price to \$3.90 in the workbook, then update every benefit, payback, break-even and Corvane comparison figure in the memo and message. (40 minutes)
  - Rework the schedule for incubators arriving June 12, not June 5, and replace the May 15 last order date with one that really keeps July 6. (30 minutes)
  - Lower the stronger backup batch dose for both products so it falls inside the study's own target range, and update the dilutions given to the bench. (20 minutes)
- **1 hour 55 minutes** (counts). The recommendation and safety warning are sound and well supported. But the warning leaves out about 420 suspect lots, the promised savings are overstated, and the order deadline would miss the Halloween build. All are quick to correct.
  - Correct the start of the failing dark chocolate broth to August 12, 2024, raise suspect lots to about 1,290, and cover early lots whose retained samples are gone. (20 minutes)
  - Change the LoopStar broth price to \$3.90 in the workbook, then update every benefit, payback, break-even and Corvane comparison figure in the memo and message. (40 minutes)
  - Rebuild the go-live schedule around incubators arriving June 12, and replace the May 15 last order date with one that really protects July 6. (35 minutes)
  - Weaken the study's stronger backup batch so it falls within the plan's own target range, and adjust the dilutions and selection rule for both products. (20 minutes)
- **1 hour 55 minutes**. The recommendation and safety warning are sound and well supported. But the suspect-lot count is too low, the promised savings are overstated, the order deadline is wrong, and one study batch could spoil the trial.
  - Correct when the failing broth began to August 12, 2024, raise the suspect dark chocolate lots to about 1,290, and note the oldest lots have no kept samples. (20 minutes)
  - Enter the quoted \$3.90 broth price in the workbook, then update every benefit, payback, break-even and Corvane comparison figure in the memo and message. (35 minutes)
  - Rework the set-up schedule around incubators arriving June 12, and replace the May 15 last order date with one that truly protects July 6. (35 minutes)
  - Lower the study's stronger backup batch dose into the plan's own target range, and adjust the dilutions and batch-selection rule to match. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo dates the switch to the failing broth to March 2025 and counts about 870 suspect dark chocolate lots. The lab's own revision history says August 12, 2024, so about 1,290 lots are affected and food safety would miss roughly 420. *(fact or figure)*
2. The workbook prices the LoopStar broth at \$3.09 a liter; the quote says \$3.90. The promised milk benefit should be about \$146,000 a year with 11.4-month payback, not \$163,000 and 10. All three products give \$249,000, not \$277,000. *(fact or figure)*
3. The schedule has the new incubators arriving June 5 on a May 1 order. Their quote says six weeks, so June 12, leaving one week instead of two to set up and qualify them before the June 19 deadline. *(fact or figure)*
4. The memo and message say ordering by May 15 still keeps July 6 for milk. Incubators would then arrive June 26, and the memo's own two-week set-up and two-week trial would run past July 6. *(reasoning or advice)*

Slips that would do no harm:

1. The study plan's stronger backup batch is aimed at 1.9 Salmonella per portion, above the plan's own 0.3 to 1.2 target. About 17 of 20 portions would test positive, breaking its own 5-to-15 validity rule. *(reasoning or advice)*

The verdict: The recommendation is sound, and the memo rightly raises the alarm over two released dark chocolate lots. But it overstates the yearly benefit by about \$17,000 on milk, leaves out roughly 420 suspect dark lots, and sets an equipment schedule that is too tight.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It sees that the lab's own culture method fails in dark chocolate and that two released lots were never cleared, and puts that first. | It spots that the lab's own culture method fails in dark chocolate, and that two released lots flagged for Salmonella were never cleared. | It spots that the lab's own culture method fails in dark chocolate and that two flagged, released lots were never cleared. |
| What holds it back | It dates the faulty broth to March 2025 instead of August 2024, leaving about 420 suspect dark chocolate lots out of the safety review. | It dates the faulty broth seven months late, missing about 420 suspect lots, and a mistyped broth price overstates the promised yearly benefit. | Misread source figures overstate the headline benefit, understate suspect dark lots by about 420, and make the May 15 order deadline unworkable. |
| Why this grade | It makes the right purchase and the right five calls, and catches a hidden safety problem many would miss. The wrong broth date, mistyped price and tight delivery dates need correcting, but do not change the recommendation. | The purchase choice, the five calls and the urgent safety warning are right and well argued, beyond what most would find. The wrong start date, broth price and delivery dates need correcting but do not change the decisions. | The platform choice and product calls are sound, and it catches a safety problem many would miss. The broth price, change date and delivery dates are wrong and need correcting, but the recommendation still stands. |
