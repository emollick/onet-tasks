# Review a new billing data warehouse before acceptance

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16117

> **O\*NET task:** Review designs, codes, test plans, or documentation to ensure quality.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a power agency's new billing warehouse against its contract, recompute October for nine cities, correct the code and advise whether to accept it. |
|:---|:---|
| Employer (invented) | Osage Plains Municipal Power Agency, Topeka, KS |
| To hand over | Word report (five pages at most), Excel workbook and corrected .sql file |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **1 hour 55 minutes**, so 94.7% of a person's time is saved (three judges: 1 hour 50 minutes, 1 hour 55 minutes, 2 hours 20 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Bergstrom, Finance Director, City of Wakeford  
> **To:** Data Warehouse Desk, Osage Plains Municipal Power Agency <warehouse@osageplainspower.org>  
> **Date:** Thursday, November 19, 2026  
> **Subject:** Review of warehouse Release 1.4 under Schedule B, 9.2
>
> Roger Holmes tells me you had no part in building the new billing warehouse, so I am asking you for the review I am entitled to under 9.2 before I sign for the nine cities. He has put the whole release in your folder: design document, both scripts, test plan and results, the October data it was tried on, meter shop records and the e-mail thread. I have added Wakeford's October invoice.
>
> I want to know whether Release 1.4 bills what Schedule B says. Review the design, the code and the test results against it, and run the code. Please do not send me impressions.
>
> Send me three files by Tuesday, November 24:
>
> 1. A report in Word, five pages at most. Start with whether I should sign on the 25th, and what happens to the November and December invoices if I follow your advice. Then your findings in order of importance. For each: where it is, which rule it breaks, what it did to October in dollars taken on its own, and what has to change. I will read this to the other cities, so write for finance people.
>
> 2. An Excel workbook with the October invoice for each of the nine cities as Schedule B requires it, every determinant and charge, to the cent, beside the trial figures. Add a line for each of the 37 tests saying whether I can rely on it and why.
>
> 3. The corrected code as a .sql file that Stonepost can apply to Release 1.4 as it stands. I want it run before it reaches me.
>
> Two questions I expect answered by name:
>
> - I paid \$977,238.61 for October. The warehouse says \$972,355.59. Which is right?
> - Three cities have 1.0142 applied to their meters and Wakeford does not. Is that correct, or is somebody being favored?
>
> If you looked hard at something and it is sound, tell me that too, briefly. I do not want to ask the same thing again next year.
>
> Teresa Bergstrom  
> Finance Director, City of Wakeford  
> Participants' Billing Representative

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_schema\_and\_seed\_r1.4.sql](inputs/01_schema_and_seed_r1.4.sql) · SQL code, 16 KB
- [02\_load\_and\_billing\_r1.4.sql](inputs/02_load_and_billing_r1.4.sql) · SQL code, 13 KB
- [Design\_Document\_R1.4.docx](inputs/Design_Document_R1.4.docx) · Word document, 157 KB
- [Interface\_Notes\_MV90\_and\_Historian.pdf](inputs/Interface_Notes_MV90_and_Historian.pdf) · PDF, 5 KB
- [Meter\_Shop\_Work\_Orders\_2026.xlsx](inputs/Meter_Shop_Work_Orders_2026.xlsx) · Excel workbook, 7 KB
- [Release\_1.4\_thread.eml](inputs/Release_1.4_thread.eml) · email, 3 KB
- [Schedule\_B\_Power\_Sales\_Contract.pdf](inputs/Schedule_B_Power_Sales_Contract.pdf) · PDF, 8 KB
- [Test\_Plan\_and\_Results\_R1.4.xlsx](inputs/Test_Plan_and_Results_R1.4.xlsx) · Excel workbook, 15 KB
- [Trial\_Invoice\_Register\_2026-10.csv](inputs/Trial_Invoice_Register_2026-10.csv) · CSV table, 1 KB
- [Wakeford\_Invoice\_2026-10.pdf](inputs/Wakeford_Invoice_2026-10.pdf) · PDF, 3 KB
- [gen\_log\_2026-09-01\_2026-11-01.csv](inputs/gen_log_2026-09-01_2026-11-01.csv) · CSV table, 2 KB
- [mv90\_intervals\_2026-10-01\_2026-11-01.csv](inputs/mv90_intervals_2026-10-01_2026-11-01.csv) · CSV table, 2.1 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [03\_schedule\_b\_corrections\_r1.4.sql](output/03_schedule_b_corrections_r1.4.sql) · SQL code, 41 KB
- [October\_2026\_Schedule\_B\_Invoices\_and\_Test\_Review.xlsx](output/October_2026_Schedule_B_Invoices_and_Test_Review.xlsx) · Excel workbook, 34 KB
- [Review\_of\_Release\_1.4\_Schedule\_B.docx](output/Review_of_Release_1.4_Schedule_B.docx) · Word document, 43 KB

Review\_of\_Release\_1.4\_Schedule\_B.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Review_of_Release_1.4_Schedule_B.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Review_of_Release_1.4_Schedule_B.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Bergstrom,
>
> I have finished the review: a four-page report, the October workbook and the corrected code.
>
> **Do not sign on the 25th, not even with conditions.** Release 1.4 does not bill what Schedule B says. All nine October trial invoices are wrong, by \$116,026.80 in total if you ignore sign. The errors mostly cancel, which is why the trial looked close. The release also rewrites invoices after they are issued, which Schedule B forbids.
>
> **November and December both come from the Settlements workbook.**
> - **November:** under 9.3, your signature could not have moved it to the warehouse in any case.
> - **January:** this is the earliest warehouse month, if the code is repaired and you accept by December 31.
> - **This week:** Amanda Dunn's last working day before her leave is Wednesday the 25th. The report lists what she and Mary Collins must settle by then.
>
> **Your two questions**
> - **Which October figure is right?** Neither. Schedule B gives **\$976,308.78**, so you paid \$929.83 too much. The workbook still had an old multiplier for Neosho Bend, so the other eight cities carried part of its transmission share. All nine are corrected on the November invoice. Neosho Bend will owe \$25,554.79 and should hear that before the invoice arrives.
> - **Is the 1.0142 correct?** Yes, and nobody is being favored. Those three cities are metered on the low side of Agency transformers. Wakeford is metered on the high side.
>
> **The tests:** you can rely on 18 of the 37, on 7 in part, and on 12 not at all.
>
> **What I could not confirm**
> - I saw only Wakeford's issued invoice. I reconstructed the other eight; they match yours and the issued Agency total to the cent. Each city should check its own copy.
> - The NERC holiday list was not in the folder, so I used the standard six holidays.
> - CP Demand before October comes from the workbook, and I could not trace it further.
> - I ran the corrected code on test databases built from Release 1.4, and its October invoices match a separate calculation to the cent. It has not been run on Stonepost's server.
>
> **Formatting:** my last pass on the report and workbook was blocked by a permission setting here. Some report table columns are narrow, and a few minus signs sit at the end of a line, apart from their number. In the findings table, Neosho Bend's 25,554.79, Wakeford's 4,921.37 and the other eight cities' 15,305.44 are all minus. For each finding, the rule and the October dollars are in that table, not repeated under the finding. No figures are affected.
>
> Files are in /work/output:
> - Review_of_Release_1.4_Schedule_B.docx
> - October_2026_Schedule_B_Invoices_and_Test_Review.xlsx
> - 03_schedule_b_corrections_r1.4.sql
>
> Data Warehouse Desk

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The advice, October figures and test verdicts are sound and can be relied on. But the code going to the contractor would bill October's corrections twice at changeover, and one report table misleads on sign.
  - Change the code's changeover steps to record October corrections already billed in November, explain clearing trial rows first, and re-test, so no city is charged twice in January. (75 minutes)
  - Make the final check before issuing refuse any invoice whose prior-month corrections do not match those recorded, then test it, so no correction is silently lost. (30 minutes)
  - Widen the last column of the report's main findings table so minus signs stay beside their numbers and undercharges are not read out as overcharges. (5 minutes)
- **1 hour 55 minutes** (counts). The advice, October invoices and test verdicts are sound and can be relied on. But the corrected code, followed as instructed, would bill Neosho Bend's \$25,554.79 twice and could silently lose later corrections.
  - Rewrite and test the changeover steps so October corrections already billed on the November workbook invoice are recorded, and cannot be charged again in January. (60 minutes)
  - Make the final check before issuing refuse when prior-month corrections are missing from the built invoices, then retest it. (35 minutes)
  - Fix the report's findings table so minus signs stay with their numbers and undercharges cannot be read as overcharges. (10 minutes)
  - Add to the instructions that trial invoices for a month must be deleted before the workbook's invoices for it are recorded. (10 minutes)
- **2 hours 20 minutes**. The advice, October figures and both answers are sound and usable. But following the code's changeover steps would charge Neosho Bend \$25,554.79 twice, and corrections can be silently lost, so the code needs repair before Stonepost gets it.
  - Change the corrected code and its changeover steps so October corrections already billed on the November workbook invoice are recorded and not charged again in January, then test it. (1 hour 30 minutes)
  - Make the final check before issue compare prior-month corrections too, so invoices built without them are refused, and test that it does. (30 minutes)
  - Widen the columns in the report's main findings table so the three stranded minus signs sit with their numbers and undercharges read as undercharges. (10 minutes)
  - Add to the instructions for recording workbook-issued months that any trial invoices already built for that month must be deleted first. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Following the script's changeover steps bills the October corrections twice: once on the November workbook invoice, again on the first warehouse invoice in January. Neosho Bend would be charged \$25,554.79 a second time. The steps should record corrections already billed. *(does not work)*
2. The final check before invoices are issued ignores prior-month corrections. If corrections are added and the invoices are not rebuilt, they are locked without them, yet the system treats them as billed and never charges them. It should refuse to issue. *(does not work)*
3. In the report's main findings table, three minus signs are stranded at the end of a line, so undercharges such as Wakeford's 4,921.37 can read as positive. Only the covering message explains this, not the report to be read to other cities. *(layout or craft)*

Slips that would do no harm:

1. The steps for recording a workbook-issued month fail with a duplicate-record error if the warehouse has already built that month. The instructions should say to delete the trial rows first. *(does not work)*
2. The guard against issuing too early checks the date, not the 5:00 p.m. deadline, and does not notice readings received in time but not yet loaded. Invoices issued before the nightly load would miss them, and no correction follows automatically. *(does not work)*
3. The report puts the cost of losing Carden South's first day at \$1,184.27. With energy rounded as the contract requires, it is \$1,184.24. *(fact or figure)*

The verdict: The October invoices, the advice not to sign and both named answers are right, and the corrected code reproduces October to the cent. But following its changeover steps would bill October's corrections twice, and its final check can let corrections go unbilled.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds every billing fault, prices each one for October, and gives all nine correct invoices to the cent, confirmed by a separate calculation. | It gets all nine October invoices right to the cent, isolates each fault's dollar effect, and gives a firm, contract-based answer on signing. | It finds every billing fault, prices each one alone, and gives all nine October invoices correct to the cent, confirmed by two separate calculations. |
| What holds it back | Following the script's changeover steps would charge October's corrections again in January, including \$25,554.79 to Neosho Bend. | Following the script's changeover steps would charge the October corrections a second time in January, including \$25,554.79 to Neosho Bend. | Its changeover steps for January would charge the October corrections a second time, including \$25,554.79 to Neosho Bend. |
| Why this grade | The advice not to sign is right and well proven, both questions are answered, and October is correct to the cent. The January double charge needs fixing, but most professionals would have missed more. | The signing advice, October figures and both named answers are right, and it catches faults most reviewers would miss. The double-charge risk is serious, but it arises only at a later changeover and can be fixed first. | The advice not to sign, the October figures and both named answers are right and clearly explained. The January changeover flaw is real but fixable before use, and most professionals would have missed more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The findings are ranked by October net dollars, not by importance as the heading says and the request asked. The rewriting of issued invoices is placed seventh, although the report itself says it alone would be reason not to sign.
  - Dropped: Ranking by dollars is a defensible order, and bold text above the table flags finding 7 as reason enough not to sign.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built Release 1.4 from both scripts on PostgreSQL 16.16 and loaded the files: all nine October trial invoices came back to the cent (3,704,727.05)
- Applied the submitted .sql to Release 1.4: it applies cleanly, and October totals 3,738,532.19 with CP 119,601 kW at Oct 6 HE 1700
- Wrote a separate Python computation from Schedule B: every determinant and charge for all nine cities matches the workbook
- Put each of the seven October faults back alone, and repaired each alone: every city figure on the 'Effect of each fault' sheet matches
- Reconstructed the issued invoices with Neosho Bend at 6,000: Wakeford 977,238.61 and Agency 3,716,320.63, both exact; the November correction lines match
- Checked Cut-off and issue dates, the 9.3 effective month, the patch timetable and Amanda Dunn's last working day: all right
- Checked line-number references, the 1.0142 answer, the NERC holiday handling and the November 1 hour (about 46,620 kWh): right
- Checked the 37-test sheet: counts of 18, 7 and 12 hold, and 1,204, 2,551 and 272 intervals are right
- Ran the script's 'before the first live month' steps with October to December recorded as WORKBOOK and then the January nightly job: October corrections were charged a second time
- Ran adjustments after an invoice build and then issued without rebuilding: the issue was accepted with the adjustments missing
- Looked at all four report page images and a sample of the workbook pages: legible, but minus signs are split from amounts in the findings table

Inspector 2:

- Recomputed October for all nine cities from the raw MV-90 and generation files with my own program: every CP, ratchet, kWh and charge matches the workbook to the cent (Wakeford 976,308.78; Agency 3,738,532.19).
- Ran scripts 01 and 02 on PostgreSQL 16: the trial register came back to the cent (3,704,727.05).
- Applied script 03 to an empty-data build and to one already loaded: it applied cleanly both times. On the first, the October invoices equal the workbook.
- Reproduced each of the seven October faults one at a time, and the 'only this one repaired' table: all city and net figures agree.
- Reconstructed the issued invoices with Neosho Bend at 6,000: gives Wakeford 977,238.61 and Agency 3,716,320.63 exactly, so the November correction lines are right.
- Put October on record as a workbook month and ran the nightly job twice: the same ten adjustment lines, net 23,073.96, with no doubling.
- Clock change on November 1: 1,300 intervals load after the patch. Release 1.4 drops the repeated hour, 46,620 kWh, as the report says.
- Checked the Cut-off, issue and patch dates, the 9.3 effect on November and December, and Dunn's last day against the office calendar: all correct.
- Checked the cited script line numbers, work order facts, CT x VT multipliers, and the 18/7/12 count of tests: all correct.
- Built a made-up November on the corrected code and tried to issue it after changing the adjustments: it issued with stale adjustment amounts.
- Looked at all four report page images and the main workbook pages: the findings table has minus signs separated from their numbers.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE OCTOBER ANSWER IS REACHED. Take the rows received by the Cut-off (5 p.m., 4 November; Schedule B 7.1). Multiply by the ratio in service on the work order (Neosho Bend OP-0521: 6,000 before 5 October 10:15, 7,200 after; Carden South OP-0518: 4,800 from 19 October 11:00). Multiply low-side meters (Burdell, Carden, Quillan) by 1.0142. Add Agency-dispatched generation (code A) after moving the log one hour later, since it is in standard time and October is on daylight time. Choose the hour with the highest sum. Use NERC holidays and an eleven-month ratchet.
   - The work **agrees**
2. System Peak Hour: 6 October 2026, Hour Ending 1700. Sum of CP Demand 119,601 kW.
   - The work **agrees**
3. CORRECT OCTOBER INVOICE (CP kW | ratchet kW | billing kW | on-peak kWh | off-peak kWh | demand \$ | energy \$ | transmission \$ | total \$)<br>Burdell 9,537 | 8,385 | 9,537 | 2,245,478 | 1,800,623 | 113,013.45 | 150,750.07 | 32,878.35 | 296,641.87<br>Carden 10,057 | 8,865 | 10,057 | 2,344,224 | 1,883,867 | 119,175.45 | 157,497.54 | 34,671.03 | 311,344.02<br>Cottonwood Crossing 12,200 | 13,566 | 13,566 | 2,858,050 | 2,274,306 | 160,757.10 | 191,364.89 | 42,058.92 | 394,180.91<br>Fort Ames 13,637 | 12,104 | 13,637 | 3,208,118 | 2,573,532 | 161,598.45 | 215,405.35 | 47,012.91 | 424,016.71<br>Halstrom 22,009 | 19,342 | 22,009 | 5,199,327 | 4,168,596 | 260,806.65 | 349,036.66 | 75,874.98 | 685,718.29<br>Lyndale 6,595 | 5,806 | 6,595 | 1,726,248 | 1,408,902 | 78,150.75 | 116,608.71 | 22,735.95 | 217,495.41<br>Neosho Bend 6,074 | 5,361 | 6,074 | 1,422,713 | 1,143,006 | 71,976.90 | 95,576.30 | 20,939.83 | 188,493.03<br>Quillan 7,917 | 7,114 | 7,917 | 1,833,657 | 1,474,538 | 93,816.45 | 123,223.24 | 27,293.48 | 244,333.17<br>Wakeford 31,575 | 28,009 | 31,575 | 7,363,939 | 5,867,738 | 374,163.75 | 493,291.71 | 108,853.32 | 976,308.78<br>Agency total 3,738,532.19. Trial total 3,704,727.05 (difference +33,805.14). Issued by the workbook 3,716,320.63 (difference +22,211.56).
   - The work **agrees**
4. CORRECT MINUS ISSUED (prior-period adjustments under 7.4): Burdell -280.86; Carden -296.17; Cottonwood Crossing -359.28; Fort Ames -401.59; Halstrom -648.14; Lyndale -194.21; Neosho Bend +25,554.79; Quillan -233.15; Wakeford -929.83. Proof that the workbook has only the Neosho Bend error: the correct method with 6,000 kept for Neosho Bend gives exactly 3,716,320.63 and Wakeford's 977,238.61.
   - The work **agrees**
5. LATER DATA: Quillan's actual readings for 21 to 24 October arrived 9 November. They add 16,431 on-peak and 4,905 off-peak kWh, \$862.40, which belongs on the November invoice as a prior-period adjustment.
   - The work **agrees**
6. EFFECT OF EACH CORRECTION TAKEN ALONE ON THE TRIAL TOTAL: multiplier override +17,621.22 (Neosho Bend +20,816.37, Wakeford -898.27); NERC holidays +18,633.57; Carden South +19,873.76, or +21,058.03 with its first day; ratchet -42,268.95, all Lyndale; peak hour chosen on Adjusted Load only +10,747.95 (gives the wrong hour, 6 October HE 1600); generation clock only -16.20; both together +14,583.00; data Cut-off -862.43; clock change on 1 November zero in October. They interact, so they do not add to +33,805.14. A worker may instead measure each as the last correction made. Accept it if labelled: override +22,211.56; holidays +18,792.07; Carden South +21,058.07; ratchet -41,818.65; peak hour and clock together +19,465.19; Cut-off -862.40. Allow a few dollars either way on single effects.
   - The work **agrees**
7. The trial came within 0.31% of the workbook only because the Lyndale overcharge of about \$42,000 offset undercharges elsewhere.
   - The work **agrees**
8. 1 NOVEMBER: 100 intervals per meter. The release keeps 96 and loses the first pass of labels 01:00 to 01:45 (standard-time rows overwrite daylight-time rows): 46,620 kWh, about \$1,357. If the key and de-duplication are fixed but the gate stays at 96, the whole day is held back for all 13 meters: 1,496,867 kWh, about \$43,560. If everything except the hourly roll-up is fixed, the 1 a.m. hour shows 92,248 kW where the two real hours are 46,130 and 46,118 kW. All nine cities' CP Demand in November 2025 came to 88,702 kW, so the false hour would probably be picked as November's peak. The true highest hour of 1 November is HE 1900 at 73,850 kW.
   - The work **agrees**
9. TESTS THAT CANNOT BE RELIED ON: T-05 requires 96 intervals a day, which is wrong on clock-change days and on a meter's first day, and looks only at data that passed the gate. T-07 uses NOT IN against a list holding a NULL, so it always returns 0; the true count is 1,204 staged rows. T-11 compares the multiplier with the override it was taken from. T-12 was made to pass by forcing the wrong multiplier. T-15 checks for 11 federal holidays; there are 6 NERC holidays. T-21 compares the peak function with its own source. T-27 must always equal the SPP invoice, since shares always add to the whole. T-30 counts a breach of 7.2 and 7.3 as a pass. T-36 compares only the Agency total, so errors cancel. LIMITED: T-35 is true, but September had no Agency dispatch, no meter change, no new meter, no disputed holiday and no clock change, and Lyndale's October 2025 peak was then properly in the window. Workers may also mark T-06, T-20, T-24, T-32 or T-34 as limited. That is acceptable. The rest are sound for what they check.
   - The work **agrees**
10. SOUND, NOT FAULTS: 15 minutes taken off the MV-90 label; 1.0142 on low-side meters only; Saturdays off-peak; a Participant's own generation runs left out; transmission shared on CP Demand, not on the ratchet; left-over cents to Wakeford; rounding only on the month; half-open meter periods; Lyndale billed on its ratchet in September.
   - The work **agrees**
11. TIMELINE: findings 24 November; five working days for a patch (25 and 30 November, 1, 2 and 3 December; office closed 26 and 27 November); two more for a trial run, to 7 December. Acceptance must come before the month begins (9.3), so December would need a signature by 30 November, which cannot be met. January 2027 is the first possible month. November data closes 3 December and invoices are due 7 December. December invoices are due 8 January, before Amanda Dunn returns. An estimated invoice (7.5) is an acceptable fallback, not a first choice. A plan to have December on the warehouse earns at most half of c11 unless it faces the 30 November limit openly.
   - The work **agrees**
12. Other ways of fixing the code are fine if the results match. Extra minor suggestions, such as alerts, indexes or access rules, neither gain nor lose points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Clock change. The first live month starts with a 25-hour day. The fault sits in five places across both scripts, and test T-05 and the gate defend it. Fixing some places makes matters worse: the whole day is held back, or a false 1 a.m. peak appears. A professional follows the repeated hour from raw file to peak and fixes every step.
- Peak hour. Issue ISS-09 is marked closed, but the peak is still chosen without dispatched generation. The interface notes also say the generation log runs on standard time all year. The clock fault alone is worth \$16, so it is easy to dismiss, yet it decides the peak hour once the first fault is fixed. A professional fixes both and confirms 6 October, Hour Ending 1700.
- Neosho Bend. The vendor forced the warehouse to agree with the invoiced figure, but the meter shop work order shows the invoiced figure was wrong. A professional trusts the work order, removes the override, and tells the client that her own paid invoice is slightly wrong as well.
- Carden South. A new meter is in the data but not in the meter table. The test meant to catch this can never fail because of a NULL, and the gate would still drop the first part-day after the meter is added. A professional compares the raw meter numbers with the work orders and tests the test.
- Holiday calendar. Schedule B says NERC holidays and the code loads eleven federal ones. Nothing in the folder lists the NERC six; a professional in this field knows them, and knows that a Saturday holiday is not moved.
- Closed months, offsetting errors and timing. Nightly rebuilds overwrite issued invoices, which the design presents as a feature. The October total agrees only because a Lyndale ratchet error offsets undercharges. Schedule B 9.3, the vendor's turnaround and one employee's leave together decide what can be billed, and by whom. A professional reads these together before advising on the signature.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Workbook gives the correct October invoice for all nine cities, to the cent. | All nine totals match: Burdell 296,641.87; Carden 311,344.02; Cottonwood Crossing 394,180.91; Fort Ames 424,016.71; Halstrom 685,718.29; Lyndale 217,495.41; Neosho Bend 188,493.03; Quillan 244,333.17; Wakeford 976,308.78; Agency 3,738,532.19. Determinants are in the answers section. Quillan at 245,195.57 (later data used) still earns full points if the 862.40 is shown separately as a later adjustment. |
| c2 | 6 | Answers which Wakeford October figure is right, \$977,238.61 or \$972,355.59. | Says neither. Correct amount is \$976,308.78, so Wakeford overpaid by \$929.83. Gives the cause: Neosho Bend was metered at the old multiplier, which understated its demand and pushed transmission cost onto the other eight. |
| c3 | 8 | Finds that the Neosho Bend multiplier override is wrong and the paid workbook figure is wrong too. | Work order WO-26-0317 proves the multiplier became 7,200 on 5 October at 10:15; the ref.multiplier\_override row holding 6,000 must go. Says the October invoices already issued were wrong, and that all nine need a prior-period adjustment under 7.4 (Neosho Bend +25,554.79, other eight small credits, net +22,211.56). Effect on the trial alone: about +17,621. |
| c4 | 10 | Finds both faults in the System Peak Hour and gets the right hour. | Two separate faults: (1) fn\_system\_peak ranks metered load without dispatched generation (Schedule B 1.5 and 2.4), so ISS-09 is only half fixed; (2) the generation log is in Central Standard Time all year but is joined as local clock time, one hour out in October. Correct peak is 6 October, Hour Ending 1700 (119,601 kW in total), not 7 October, Hour Ending 1800. Says the faults must be fixed together: fixing only the first gives Hour Ending 1600, also wrong. |
| c5 | 6 | Finds that the holiday table uses federal holidays where Schedule B says NERC holidays. | Names the six NERC holidays (New Year, Memorial, Independence, Labor, Thanksgiving, Christmas). Says Columbus Day, 12 October, was wrongly priced off-peak: about +\$18,634 for the Agency and +\$4,921 for Wakeford. Says Veterans Day, 11 November, would be wrong in the November bill. |
| c6 | 8 | Finds that new meter OP-0518 (Carden South) is left out, and why testing missed it. | All three parts: the meter is in the data from 19 October (WO-26-0334, multiplier 4,800, low side) but not in dim\_meter, so the join drops it; test T-07 always returns 0 because NOT IN meets the NULL meter number on the -1 row; and the 96-count gate would still drop its first day (52 intervals) after the meter is added. Effect on Carden: about +\$21,058 with the first day, +\$19,874 without. |
| c7 | 11 | Finds the 1 November clock-change fault and every place that must change. | Says the repeated 1 a.m. hour is lost, about 46,620 kWh, though October testing could not show it. Corrects all five: the stage de-duplication (add season); the UTC conversion (convert the label first, then take off 15 minutes); the unique key on the fact; the fixed 96-interval gate (100 on 1 November, 92 in March); the hourly roll-up, which would otherwise add two hours into one of about 92,248 kW, above last November's 88,702 kW peak. |
| c8 | 7 | Finds that issued invoices are rebuilt nightly, against Schedule B 7.1 to 7.3 and 8.1. | Says sp\_nightly deletes and rebuilds last month even after issue, wiping issued\_on; that there is no cut-off on data used and no prior-period adjustment; and that requirement R-19 and test T-30 treat this breach as a success. Uses Quillan as the example: data received 9 November moves October by 862.40 and belongs on the November invoice as a separate line. |
| c9 | 5 | Finds that the demand ratchet looks back twelve months where Schedule B says eleven. | October 2025 is wrongly included. Only Lyndale is hit: billed on 10,124 kW where its own CP Demand governs, overcharged about \$42,269 in the trial. Window corrected to eleven months (November 2025 to September 2026). |
| c10 | 8 | Rates the 37 tests and correctly rejects the ones that prove nothing or prove the wrong thing. | Rejects at least seven of these nine with a correct reason: T-05, T-07, T-11, T-12, T-15, T-21, T-27, T-30, T-36 (reasons in the answers section). Also says T-35 (September) is true but did not exercise the faults, for example no dispatched generation, no meter change, no clock change. Leaves the sound arithmetic tests as reliable. |
| c11 | 7 | Advises on signing and gives a workable plan for the November and December invoices. | Do not sign on 25 November. Under 9.3 even a signature that day could not put November on the warehouse. Patch and re-run take seven working days, to about 7 December, so the first possible month is January 2027. November and December stay on the workbook with Neosho Bend corrected to 7,200; Mary Collins runs it because Amanda Dunn is on leave 30 November to 11 January. Handover is 23 to 25 November. |
| c12 | 4 | Answers the 1.0142 question correctly and does not report sound parts as faults. | Says 1.0142 is correct: it applies to low-side meters only (2.3), and Wakeford is metered on the high side, so nobody is favored. Names at least two other things checked and found sound, such as the 15-minute label shift or Saturday off-peak. Reports no correct feature as a billing error. |
| c13 | 5 | The .sql file applies to Release 1.4 and reproduces the corrected October invoices. | Read or run on PostgreSQL 16: it applies to the two release scripts without error and October gives the totals in c1. Loading 1 November gives 1,300 rows, no meter-day held back and about 1,496,867 kWh. |
| c14 | 5 | The report works for city finance officers: decision first, findings ranked, dollars against each. | Five pages or fewer. Opens with the decision. Findings run in a defensible order of importance. Each gives location, rule, October dollars taken alone and the change needed. Technical faults are explained in plain words, and it is clear that the separate effects do not add up to the total (+33,805.14). |

Fatal mistakes:

- Advises the client to sign for Release 1.4 as it stands.
- Treats the \$977,238.61 invoice or the workbook as the correct standard and changes the warehouse to match it, keeping Neosho Bend at 6,000.
- Claims the corrected code was run and gives results it does not produce.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
