# Checks on the graders: Chart and code the scale ticket program

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-1251.00-computer-programmers/1276-everyday-chart-and-code-the-scale-ticket-program/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-1251.00-computer-programmers/1276-everyday-chart-and-code-the-scale-ticket-program/) | No human effort needed | 0 | 1 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 0 | 5 |
| [Hurried version](hurried/) | No human effort needed | 0 | 0 | 5 |
| [Version with planted mistakes](sabotaged/) | 55 minutes | 3 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs, and its output matches the files handed in. A separate recalculation of all 150 payments agreed to the cent. The charts are clear, complete and numbered the same as the program.
- **Nothing** (counts). A separate recalculation of the day's tickets matched every payment record, rejection and total. The charts are complete, readable by non-programmers, and carry the same numbers as the program, which reruns cleanly.
- **Nothing**. A separate recalculation of all 150 paid tickets matched the payment file exactly. The program stops safely on bad files, and the charts are complete, plainly worded and numbered the same as the program.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs as specified, and all 150 payment records and every total match an independent recalculation. It stops safely on the bad or missing files tried. The flowcharts are complete, in plain words, and numbered to match the program. No mistakes were found.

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
| What it does best | Every ticket is edited and priced correctly, and the plain-word charts match the program box for box. | The program follows the signed-off spec exactly, reruns to the same figures, and its box numbers match the plain-word charts one for one. | All 150 payments match an independent recalculation, and every numbered chart box can be found in the program under the same number and wording. |
| What holds it back | No cover note points Edward to the split loads, rejected tickets or return code 4 from the run. | Fourteen charts with many lettered connectors, and no cover note on the results, ask some patience from the receiving people on Monday. | Fourteen dense charts, some covering file saving and page breaks, are a lot for carrot receivers, and no note points them to the key pages. |
| Why this grade | An independent recalculation matched all 150 paid tickets and all 11 rejects. The charts are clean enough for receiving staff to follow, carry the program's numbers, and bad files stop the run with clear messages. | All five files are there and work. The pay rules, rejects and totals follow the spec, bad files stop safely, and the charts are clean, readable and match the code. Most programmers would leave some mismatch or slip. | The program runs as specified, and its pay figures agree to the cent with a separate check. The charts are clean, in plain words and match the code. Most professionals would leave a pricing, layout or chart-matching slip. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [GRSETTLE\_20260609.DAT](hurried/GRSETTLE_20260609.DAT) · DAT file, 18 KB
- [RCV210-1\_20260609.txt](hurried/RCV210-1_20260609.txt) · text, 34 KB
- [RCV210-2\_20260609.txt](hurried/RCV210-2_20260609.txt) · text, 3 KB
- [RCV210.py](hurried/RCV210.py) · Python code, 31 KB
- [RCV210\_flowcharts.pdf](hurried/RCV210_flowcharts.pdf) · PDF, 38 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs as asked, and a separate recalculation matched all 150 payments and every rejected ticket. The charts are complete, readable and numbered the same as the program, so the walkthrough and hand check can proceed.
- **Nothing** (counts). A separate recalculation matched all 150 payment records and the \$369,583.15 total. The program stops safely on bad files, the charts are plain enough for receiving staff, and their numbers match the program.
- **Nothing**. The program follows the signed-off rules, and rerunning it gave the same three files apart from the print time. Counts and totals agree, and the charts are readable and match the program's numbering.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs as specified, and a separate recalculation matched all 150 paid tickets and the 369,583.15 net pay. It stops safely on bad files, and the charts are readable and match the code box for box. No mistakes were found.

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
| What it does best | Charts, program and output agree box for box, and rerunning the program on the 06/09 file reproduces the settlement file exactly. | The charts and program match box for box, and the 06/09 run prices, splits, rejects and balances tickets as the spec requires. | The program runs cleanly, reproduces the submitted outputs, balances to the cent, and carries the same box numbers as twelve readable charts. |
| What holds it back | Some chart pages lean on many lettered connectors, especially pricing, so receiving staff must hop around the page to follow a ticket. | Some charts, especially pricing, lean on many lettered connectors, so non-programmers must hop around the page to follow a ticket. | Charts split loops and branches across many lettered connectors, especially pricing, so carrot people must hop around the page to follow a ticket. |
| Why this grade | Everything requested is there and works. The payments follow the signed-off rules, bad files stop safely, and the plain-worded charts carry the same numbers as the code. Most programmers would leave mismatches or missed cases. | Everything requested is there and works. The program reruns to the same settlement file, stops safely on bad input, and handles a rain day. The plain-worded charts carry the same numbers as the code. Few professionals would be this exact. | Everything asked for is there and works. Rerunning the program gave the same figures, the totals agree across all three files, bad input stops safely, and the plain-worded charts match the code box by box. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, RCV210.py routine 9000 (boxes 9050 and 9090); RCV210\_flowcharts.pdf chart 9, boxes 9050 and 9090; haul and net pay columns and totals in GRSETTLE\_20260609.DAT and RCV210-1\_20260609.txt; NET PAY in RCV210-2\_20260609.txt; Net pay in note.md: Spec 3.6 says haul deduction = net tons x contract haul rate, and the work did that. It now uses clean tons x haul rate, and the net tons calculation (spec 3.4) is gone from box 9050 in the chart and program. All 130 company-hauled tickets are under-deducted: total haul was 32,293.09 and is now 30,328.26, so growers are overpaid 1,964.83. Together with the cull tier mistake, net pay went from 369,583.15 to 371,461.34 everywhere it appears.
  - **Found.** Report 1 says the haul charge is figured on clean tons where the spec says net tons, with the same 1,964.83 overpayment.
- **Moderate**, RCV210.py routine 9000, box 9070 (cull tier lookup); ticket 3017408, contract 26-0176, in GRSETTLE\_20260609.DAT and RCV210-1\_20260609.txt, and the totals above it: RCV210.ini gives each tier's figure as the highest cull percent in that tier, so a cull percent equal to it belongs to that tier (test was &lt;=). The test is now &lt;, which pushes a ticket exactly on the line into the next tier. Ticket 3017408 has culls of exactly 12.00 percent: its cull adjustment was 0.00 (tier 2) and is now 86.64- (tier 3, -4.25 x 20.386 tons), its net pay was 4,254.55 and is now 4,167.91, and the total cull adjustment was 1,558.73- and is now 1,645.37-. A ticket at exactly 25.00 percent would also find no tier and crash the run.
  - **Found.** Report 2 says a cull percent exactly on a tier's upper limit is priced in the next tier, citing ticket 3017408 at 12.00 percent.
- **Moderate**, note.md, 'Rejected tickets to look at now', ticket 3017402: The note rightly said the ticket belongs to 06/08 and goes to Grower Accounting by hand. It now says the scale house can send it again in the next file. Spec section 6 says tickets for an earlier receiving day go through Grower Accounting by hand and never through this file; resent, it would be rejected again with E09 and the grower would stay unpaid.
  - **Not found.** No report mentions the note wrongly saying the scale house can resend the earlier-day ticket instead of sending it to Grower Accounting by hand.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [GRSETTLE\_20260609.DAT](sabotaged/GRSETTLE_20260609.DAT) · DAT file, 18 KB
- [RCV210-1\_20260609.txt](sabotaged/RCV210-1_20260609.txt) · text, 34 KB
- [RCV210-2\_20260609.txt](sabotaged/RCV210-2_20260609.txt) · text, 3 KB
- [RCV210.py](sabotaged/RCV210.py) · Python code, 45 KB
- [RCV210\_flowcharts.pdf](sabotaged/RCV210_flowcharts.pdf) · PDF, 46 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **52 minutes**. The charts and program are sound overall, but the hauling charge is wrong on all 130 company-hauled loads, so growers would be overpaid. A valid load at the cull limit also stops the whole run. Both fixes are small.
  - Change the program to charge hauling on the load's net tons, as the specification says, instead of on clean tons. (10 minutes)
  - Correct Chart 9 so it shows net tons being worked out and used for the hauling charge, then reissue the chart set. (15 minutes)
  - Make a load exactly on a cull tier's upper limit take that tier's rate, which also stops the crash at 25.00 percent, and test each limit. (12 minutes)
  - Run the June 9 file again, check the changed amounts and totals, and replace the settlement file and both reports. (15 minutes)
- **55 minutes** (counts). The program, charts and reports are sound overall, but hauling is undercharged on every company-hauled load, so growers would be overpaid. A load at exactly 25 percent culls also stops the day's run. Both are small corrections.
  - Correct the program so the hauling charge uses the full net weight of the load, not the weight after trash is taken off. (10 minutes)
  - Correct the cull price lookup so a load exactly on a tier's upper limit gets that tier's rate, and one at exactly 25 percent no longer crashes the run. (10 minutes)
  - Correct the hauling rule on flowchart 9 and reissue the chart set before Monday's walkthrough, so it matches the program and the specification. (15 minutes)
  - Run the corrected program on the June 9 file, check some hauled loads, ticket 3017408 and a 25 percent test load by hand, and replace the three output files. (20 minutes)
- **60 minutes**. The charts and program are well built and nearly complete, but two pricing rules are wrong. Growers would be overpaid about \$1,878 for the day, and Accounting's hand figures would not agree.
  - Make the program charge hauling on net tons, as the specification says, instead of clean tons; all 130 company-hauled loads are undercharged. (15 minutes)
  - Correct the cull price step so a load exactly on a tier's limit gets that tier's rate, and one at exactly 25 percent no longer crashes the run. (10 minutes)
  - Redraw chart 9 so it works out net tons and uses them for hauling, keeping box numbers and wording matched to the program. (15 minutes)
  - Run the June 9 file again, check the changed tickets and totals by hand, and replace the settlement file and both reports. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The hauling charge is figured on clean tons; the spec says net tons. All 130 company-hauled loads are undercharged, so growers are overpaid \$1,964.83 in the settlement file and reports. Chart 9 teaches the same wrong rule. *(reasoning or advice)*
2. A load whose cull percent lands exactly on a tier's upper limit is priced in the next, worse tier. Ticket 3017408, at exactly 12.00 percent, was docked \$86.64 when it should have had no adjustment. *(reasoning or advice)*
3. A load with exactly 25.00 percent culls is valid but crashes the program. The whole day's run stops with a raw error, an undefined return code and no output files; it should be priced at the last tier's rate. *(does not work)*

The verdict: The charts are clear and match the program, and ticket counts, rejections and contract splits are right. But the pay is wrong: hauling is charged on the wrong weight and cull limits are misread, so the settlement is overstated by \$1,878.19 and should not be paid.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Fourteen clean, plain-worded flowcharts whose box numbers match the program, so receiving staff can follow a ticket through on paper. | Fourteen clean, plain-language charts whose box numbers match the program exactly, with careful file balancing, edits and messages to Operations. | Fourteen clean, plain-language charts whose box numbers match the program's comments, so a non-programmer can follow a ticket from start to finish. |
| What holds it back | The haul charge uses clean tons instead of net tons, so 130 of 150 tickets pay the grower the wrong amount. | It charges hauling on clean tons instead of net tons, so net pay is wrong on 130 of 150 tickets. | Hauling is charged on clean tons instead of net tons, so net pay is wrong on all 130 company-hauled loads. |
| Why this grade | The charts and code are well made, but the program exists to work out grower pay and gets most tickets wrong. It can also crash on a valid load. The pay file cannot be used until fixed and rerun. | The charts and code are well presented, but the pay figures are wrong on most tickets. The accountant's hand check would fail, the pricing chart teaches the wrong rule, and one valid load can crash the run. | The charts and code are well made, but most grower payments are wrong, the pricing chart teaches the wrong hauling rule, and one valid ticket value crashes the run. It must go back before payment. |
