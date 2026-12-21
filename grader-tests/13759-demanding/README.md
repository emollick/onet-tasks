# Checks on the graders: Bill a dairy's August equipment repairs

[All checks](../README.md) · [the assignment](../../jobs/49-repair/49-3041.00-farm-equipment-mechanics-and-service/13759-demanding-bill-a-dairys-august-equipment-repairs/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/49-repair/49-3041.00-farm-equipment-mechanics-and-service/13759-demanding-bill-a-dairys-august-equipment-repairs/) | 8 minutes | 1 | 1 | 5 |
| [Version with planted mistakes](sabotaged/) | 60 minutes | 4 | 0 | 2 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, Bill 26-3318 header (PDF page 10, '30-day claim limit'); Note\_to\_Susan\_Lane opening paragraph and action item 1; note.md, 'Please do these first' item 1: The Rademaker warranty claim deadline was September 4, 2026 (Friday): policy W-2025-01 section 6 says claims must reach Rademaker within 30 days of the date the repair was completed, and work order 71911 closed August 5, 2026. It now says Thursday, September 10, 2026 (30 days from the August 11 lab report instead), and the advice to send the claim 'by tomorrow' now says 'by next Wednesday'. Following it would make the claim late and could lose the whole reimbursement of about \$6,490.
- **Moderate**, Bill 26-3315, work order 71980 skid loader labor (PDF pages 1 and 6); workbook Time row for punch 88509, Bill lines 15-71980A-01, Decisions, Summary and Corrections sheets; totals in Note\_to\_Susan\_Lane and note.md: Punch 88509 was cut off at 10:20 am, because the technician's notes say he finished at 10:20 and went to the pivot (the notes govern) and the punch overlaps punch 88516 by 52 minutes. Labor was 2.25 h, \$328.50. It now runs to the exported 11:12 am: 3.00 h, \$438.00, so the overlap is billed twice. Work order 71980 went from \$747.46 to \$856.96, bill 26-3315 from \$16,044.26 to \$16,153.76, and the dairy's two-bill total from \$21,755.12 to \$21,864.62. The overlap flag and its Corrections row were removed, and 'four' entry errors became 'three'.
- **Moderate**, Bill 26-3318, amount claimed table and the paragraph under it (PDF page 11); workbook Parts transactions 501242, 501243 and 501246, Bill lines 18-71911A-05 to -07, Rates row 19, Decisions and Summary; totals in Note\_to\_Susan\_Lane and note.md: The return filter, case drain filter and 28 gal of hydraulic oil were claimed at dealer net with no handling (\$64.20, \$38.75 and \$275.80), as Rademaker policy W-2025-01 section 4 requires for filters and fluids spoiled by a covered failure. They now carry the 12% parts handling (\$71.90, \$43.40 and \$308.84), an overclaim of \$45.39. Bill 26-3318 went from \$6,489.79 to \$6,535.18, and the bill wording now says all parts are dealer net plus 12%, including the filters and oil.

Files:

- [Note\_to\_Susan\_Lane\_Pierce\_Creek\_Bills.docx](sabotaged/Note_to_Susan_Lane_Pierce_Creek_Bills.docx) · Word document, 38 KB
- [Pierce\_Creek\_August\_2026\_Bill\_Workings.xlsx](sabotaged/Pierce_Creek_August_2026_Bill_Workings.xlsx) · Excel workbook, 60 KB
- [Pierce\_Creek\_August\_2026\_Bills.pdf](sabotaged/Pierce_Creek_August_2026_Bills.pdf) · PDF, 87 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **41 minutes**. The decisions on who pays are sound and well explained. But the warranty deadline is six days late, risking about \$6,500, and two bills going to outsiders carry wrong amounts. All are quick to correct.
  - Change the Rademaker warranty claim deadline from September 10 to September 4 on the claim, note and message, and tell Susan it must go out immediately by a same-day or overnight method. (10 minutes)
  - Cut the skid loader labor from 3 hours to 2.25, ending at 10:20, and carry the new \$16,044.26 dairy total through the bill, workbook and note. (15 minutes)
  - Take the 12% markup off the filters and oil in the warranty claim, fix its wording, and carry the new \$6,489.79 total through the claim, workbook and note. (12 minutes)
  - Add the skid loader time error to the workbook's Corrections sheet and change "three" entry errors to four in the note and message. (4 minutes)
- **60 minutes** (counts). Who pays for each repair is soundly decided and well explained. But the warranty claim would arrive after its deadline, risking about \$6,500, and two bills going to outsiders ask for too much.
  - Correct the Rademaker claim deadline from September 10 to September 4 on the claim and in the note, and arrange for it to arrive by Friday. (15 minutes)
  - Take the 12% markup off the filters and oil in the Rademaker claim, and change its total to \$6,489.79 in the claim, workbook and note. (20 minutes)
  - Cut the dairy's skid loader labor to 2.25 hours, ending 10:20, and carry the new \$16,044.26 total through the bill, workbook and note. (20 minutes)
  - Add the overlapping skid loader time entry to the workbook's list of corrections, and change "three" entry errors to four in the note. (5 minutes)
- **60 minutes**. Who pays for each job is soundly decided and clearly explained. But the warranty deadline is wrong by six days, risking about \$6,500, and two bills that go to outsiders carry wrong amounts.
  - Correct the Rademaker claim deadline from September 10 to Friday, September 4, on the claim and in the note, and tell Susan it must go at once. (10 minutes)
  - Cut the dairy's skid loader labor to end at 10:20, taking \$109.50 off, and carry the new totals through the bill, workbook and note. (25 minutes)
  - Remove the 12% markup from the filters and oil on the Rademaker claim, making it \$6,489.79, and update the bill wording, workbook and note. (20 minutes)
  - Add the skid loader time error to the workbook's Corrections sheet and change the note from three entry errors to four. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note, message and claim say the Rademaker warranty claim is due September 10 and can go out by next Wednesday. The 30 days run from the August 5 repair, so it is due September 4. Following the advice puts about \$6,500 at risk. *(fact or figure)*
2. The dairy is charged for skid loader work until 11:12 am, though the technician's notes say he finished at 10:20 and moved to the pivot, which is billed from 10:20. The overlap overcharges the dairy \$109.50; the bill should total about \$16,044.26. *(fact or figure)*
3. The warranty claim adds 12% to the filters and oil spoiled by the pump failure. Rademaker's policy pays those at dealer cost with no markup. The claim is \$45.39 too high and should be \$6,489.79, not \$6,535.18. *(fact or figure)*
4. The note and message tell Susan the shop's entry errors that overbilled the dairy were three, all corrected. A fourth, the skid loader time entry that overlaps the pivot job, was missed and is not on the workbook's Corrections sheet. *(missing)*

The verdict: The six bills put each repair on the right payer and explain the charges clearly. But the warranty claim deadline is six days too late, the dairy is overcharged \$109.50 for overlapping time, and the warranty claim is \$45.39 too high.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It assigns all 14 work orders to the right payers, with sound mechanical reasons explained plainly on the bills and in the one-page note. | It sorts 14 tangled work orders to the right payers, with plain reasons on each bill and a workbook tracing every punch and part. | It sorts 14 tangled work orders onto the right payers, with plain-language reasons Guadalupe can follow line by line. |
| What holds it back | It tells Susan the warranty claim is due September 10 when it is due September 4, putting about \$6,500 at risk. | It gives September 10 as the warranty claim deadline when it is September 4, so following its most urgent advice could forfeit about \$6,500. | Its most urgent instruction gives the wrong warranty deadline, September 10 instead of September 4, putting about \$6,500 at risk. |
| Why this grade | The hard decisions on who pays are right and clearly explained. But the warranty deadline is six days late, and two of the six bills are slightly too high, so it needs correcting before anything is sent. | Who pays for what is well decided and clearly explained. But the one urgent deadline is wrong, risking a \$6,500 claim, and two bills carry wrong amounts, including a visible double charge to the dairy. It needs correcting before sending. | Who pays for what is decided well and explained clearly. But the note tells Susan to send the warranty claim after its real deadline, and both the dairy's bill and the claim are overcharged, so they need correcting first. |
