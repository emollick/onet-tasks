# Design the timed-link sampling and test system

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › demanding assignment for O\*NET task 1402

> **O\*NET task:** Formulate sampling procedures and designs and develop forms and instructions for recording, evaluating, and reporting quality and reliability data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a sampling and test procedure, working record forms and a cover note for a small marine link maker, then apply them to five orders. |
|:---|:---|
| Employer (invented) | Mill Cove Timed Links, LLC, Jacksonville, FL |
| To hand over | Word procedure with wall instructions, Excel forms workbook with completed lot report, one-page Word note |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **1 hour 30 minutes**, so 95.8% of a person's time is saved (three judges: 82 minutes, 1 hour 30 minutes, 1 hour 32 minutes) |
| Mistakes that matter | **8**, and 2 harmless slips |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#tl30-pelican** · Tuesday, November 17, 2026
>
> **Kimberly Rice** 8:02 AM  
> Austin, Pelican Shelf will not take another TL-30 order on our old tank sheet. I need a proper sampling and test system for the TL-30, written so Reggie and Yuki can run it without you standing there. Everything we have is in the folder.
>
> **Kimberly Rice** 8:05 AM  
> Three things, by end of day Friday the 20th:
>
> 1. The procedure, in Word. It replaces QI-07. How many links, which ones, how they are tested, how the results are judged, and what we do when they are not good. Include one page of instructions that goes on the tank room wall for Reggie.
> 2. The forms, in one Excel workbook. They get printed, filled in by hand at the bench, then keyed in, and the workbook does the math. It ends in the lot report that goes to Fatima Nichols at Pelican.
> 3. A note to me, in Word, one page.
>
> **Kimberly Rice** 8:08 AM  
> Load WO 2627 into the workbook and complete its lot report. It ships Wednesday the 25th. In the note, tell me exactly what can go on the truck and what can't, with counts.
>
> **Kimberly Rice** 8:10 AM  
> Also fill in the plan for the four open work orders: how many links from each heat, which tank, which night. I am not moving a ship date without a reason I can repeat to the customer.
>
> **Reggie Wang** 8:16 AM  
> we've always pulled 12 a lot and never had a lot fail. ok to stay at 12?
>
> **Kimberly Rice** 8:19 AM  
> If 12 does the job I want to stay at 12. If it doesn't, show me the number that does, why, and what it gets us. "More is better" is not an answer. Every link we break is a link I don't sell.
>
> **Kimberly Rice** 8:21 AM  
> Last thing. If I put my finger on any number and ask where it came from, the answer should already be in the document. Fatima will do the same.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Nichols\_2026-11-12\_TL-30\_release\_statement.eml](inputs/Nichols_2026-11-12_TL-30_release_statement.eml) · email, 2 KB
- [PSI\_QC-114\_RevD.pdf](inputs/PSI_QC-114_RevD.pdf) · PDF, 6 KB
- [QI-07\_RevB\_tank\_test.docx](inputs/QI-07_RevB_tank_test.docx) · Word document, 37 KB
- [TC-3\_RevC\_temperature\_factors.pdf](inputs/TC-3_RevC_temperature_factors.pdf) · PDF, 3 KB
- [TR-30\_RevF\_shop\_traveler.pdf](inputs/TR-30_RevF_shop_traveler.pdf) · PDF, 3 KB
- [WO2627\_trial\_records.xlsx](inputs/WO2627_trial_records.xlsx) · Excel workbook, 12 KB
- [open\_work\_orders\_TL-30.xlsx](inputs/open_work_orders_TL-30.xlsx) · Excel workbook, 7 KB
- [tank\_room\_notes\_RW.txt](inputs/tank_room_notes_RW.txt) · text, 2 KB
- [tank\_tests\_2026.csv](inputs/tank_tests_2026.csv) · CSV table, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Kimberly\_TL-30.docx](output/Note_to_Kimberly_TL-30.docx) · Word document, 38 KB
- [QI-07\_RevC\_TL-30\_sampling\_and\_test.docx](output/QI-07_RevC_TL-30_sampling_and_test.docx) · Word document, 194 KB
- [TL-30\_test\_workbook.xlsx](output/TL-30_test_workbook.xlsx) · Excel workbook, 498 KB

Note\_to\_Kimberly\_TL-30.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Kimberly_TL-30.docx, page 1" width="300"></a>

QI-07\_RevC\_TL-30\_sampling\_and\_test.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="QI-07_RevC_TL-30_sampling_and_test.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kimberly, the procedure, the workbook and your one-page note are ready. WO 2627 is loaded with its lot report filled in, and the plan for the four open orders is done.
>
> **WO 2627: nothing can go on the truck as of today, November 17.** The two void tests can each be repeated once. I booked both repeats for Thursday, November 19. Monday the 23rd is the last night that still makes the truck.
>
> | Heat | Links left | Where it stands | Can ship if it clears |
> |---|---|---|---|
> | 26-36 | 174 | Tank test and pulls are good. Yuki looked at 32 links and the plan calls for 50, so 18 more. | 174 |
> | 26-37 | 160 | Tank test void. Five links went overnight, and we can't show they lasted 24 hours. Also needs 18 more looks. | 148 |
> | 26-38 | 148 | Tank test void. T3's new pump moves water at 12 cm/s and Pelican allows 5. Also needs 18 more looks. | 136 |
>
> If everything clears, we ship 458, and Pelican's minimum is 456. I put 26-37 at only about even odds, so call Fatima now about a short truck.
>
> **Twelve links:** 12 per heat does the job; 12 per order does not. The reasons and the other sample sizes are in section 10.1 of the procedure.
>
> **December:** all four ship dates hold, but December 11 and 18 need the \$40 valve on T3, in and checked by December 4. About one good heat in seven will miss on a sample of 12, so some orders may ship short.
>
> **Check before you sign**
> - **Lot report:** it is a status report today, not the one to send. It updates as the looks and repeat tests are keyed in.
> - **Outside standards:** the look-over plan (ANSI Z1.4) and the 3.175 factor (ISO 16269-6) are not in the folder. Check the look-over plan against Yuki's chart.
> - **Pencil:** I took it from Reggie's notes that his trial sheets were in pencil, and the report says so. Have him confirm.
> - **Weights:** have all 36 weighed. If any is outside 1.9 to 2.1 kg, the good test on 26-36 is in doubt too.
> - **Who does what:** I assigned the jobs in section 3 of the procedure. Change them if they're wrong.
> - **TL-12 and TL-24:** they stay on the old QI-07, because these numbers were worked out only for the TL-30.
>
> Files are in output/:
> - QI-07_RevC_TL-30_sampling_and_test.docx (last page is Reggie's wall sheet)
> - TL-30_test_workbook.xlsx
> - Note_to_Kimberly_TL-30.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **82 minutes**. The sampling plan, the shipping decision and the December schedule are sound and well explained. But the bench rules conflict on bad links, the workbook can give false results or counts, and one customer statement is unsupported.
  - Settle one rule for a defective link on the tank list, hang it or replace it, and make the procedure, wall sheet and printed forms all say it. (20 minutes)
  - Correct the workbook's count so a defective link that was also hung or pulled is subtracted only once, then test it on order 2633. (20 minutes)
  - Change the result formula on all 30 tank sheets so a blank box reads OPEN, not VOID with a false reason, and test it. (20 minutes)
  - Correct the customer report for order 2627: the November 9 links were pulled across all trays, not shown to be random, so list that as a departure. (10 minutes)
  - State whether small heats have 13 or all 15 listed links inspected, and make the procedure and form agree, since one defect rejects the heat. (8 minutes)
  - Reword the procedure's claim that other heats 'were never tested', because the 2026 records show every heat was in a tank. (4 minutes)
- **1 hour 30 minutes** (counts). The shipping answer, sample size, test maths and December plan are sound. But a few form and workbook faults could wrongly void a test, stall a result or miscount links, and the customer report contains an unsupported statement.
  - Choose one rule for a bad link on the tank list, then make the procedure, printed form and workbook agree, so a test always reaches a result. (25 minutes)
  - Correct the tank sheet formula on all 30 sheets so a blank box, such as salinity, shows the test as unfinished instead of void with a false reason. (15 minutes)
  - Stop the workbook subtracting a defective link twice when it was also hung or pulled, so the count cleared to ship is right. (15 minutes)
  - Correct the customer report: remove the claim that November 9 links were drawn at random, and list that as a departure from the customer's rules. (10 minutes)
  - Make the report's departures text and date get updated before signing, so a finished report does not still say 18 links per batch remain unchecked. (10 minutes)
  - For the two small batches, make the procedure and the form agree on whether 13 or all 15 listed links are looked over and counted. (10 minutes)
  - Remove the procedure's statement that other batches were never tested under the old method, because this year's records show they were. (5 minutes)
- **1 hour 32 minutes**. The main answers hold: nothing ships yet, 12 links per heat, and a workable December plan. But the forms can give false results or wrong counts, staff instructions conflict, and the customer report overstates how links were picked.
  - Settle one rule for a bad link on the tank list, including what replaces it, and make the procedure, wall sheet and printed forms all say it. (25 minutes)
  - Change the tank sheet formulas so an empty box, such as salinity or the cork time, shows the test as unfinished instead of void with a false reason. (15 minutes)
  - Correct the links-left count so a defective link that was also hung or pulled is subtracted only once, then test it on order 2633. (20 minutes)
  - On the WO 2627 customer report, stop claiming the November 9 links were drawn at random, and list that as a departure from the customer's rules. (10 minutes)
  - Make the WO 2627 report's date and its '18 more must clear' wording get updated before signing, and correct the message that says this happens automatically. (8 minutes)
  - For the two small heats, make the procedure and form agree on whether 13 or all 15 listed links count in the look-over. (10 minutes)
  - Remove the false statement that other heats 'were never tested' under the old method, since the 2026 records show every heat was in a tank. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If a box such as salinity is left blank, the tank sheet declares the test VOID with a false reason, such as salinity out of range. It should say OPEN, meaning unfinished. A keying gap could trigger a needless repeat test or a false statement to the customer. *(does not work)*
2. The workbook subtracts a defective link twice if it was also one of those hung or pulled. With one allowed defect, order 2633 flips from 228 links released to 227 and 'SHORT', when the true count may still be 228. *(does not work)*
3. Instructions for a bad link on the tank list conflict. Section 4 says count it and still hang it; section 5 and the printed form say take it out. Following the form leaves 11 links hung, and the workbook then never gives a result. *(reasoning or advice)*
4. The lot report tells the customer that links were 'drawn at random' for the November 9 trial. The record says only that they were pulled across all the trays. This should be listed as a departure from the customer's clause, and it is not. *(fact or figure)*
5. The message says the WO 2627 report updates as results are keyed. The departures text and report date are typed in and do not change. A finished report would release 458 links while still saying 18 more per heat must be checked. *(does not work)*
6. For small heats (26-47 and 26-52), the procedure says to look over every listed link, while the form says only the first 13 of 15. One defect rejects these heats, so whether the last two links count could decide the result. *(reasoning or advice)*
7. The note says two December orders cannot make their dates unless tank T3 is repaired. The customer's clause allows spread to be pooled across an order's heats. About 8 links a heat would then fit in T1 and T2 and hold fewer good heats. *(reasoning or advice)*
8. The procedure says that under the old method the other heats 'were never tested'. The 2026 records show every heat was in a tank, often two or three per run. This is a false admission in a document the customer may read. *(fact or figure)*

Slips that would do no harm:

1. The procedure says to drain and mix the tank 'the day before' loading, but several loads are on Mondays and nobody works Sundays. It should say the last working day before, as the plan's own calendar does. *(wording)*
2. The workbook gives 'section 7.2' of the procedure as the source for the one-hour limit between looks. No such section exists; the rule is in 6.3 and 10.5. Kimberly asked for every number to be traceable. *(fact or figure)*

The verdict: The statistics, the WO 2627 ruling and the link counts are sound and clearly explained. The workbook needs fixing before use: blank boxes read as failed tests, some defects are subtracted twice, and the form contradicts the procedure on bad links.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It correctly holds all of WO 2627, gives reasons and counts for each heat, and proves why 12 links per heat works but 12 per order does not. | It correctly holds all of WO 2627, with exact counts and reasons, and proves why 12 links per heat works but 12 per order does not. | It correctly holds all three heats of WO 2627, gives exact counts and reasons, and justifies 12 links per heat with arithmetic the customer can repeat. |
| What holds it back | The workbook mishandles some ordinary bench events: blank boxes read as void, some defects are subtracted twice, and bad-link instructions conflict. | The workbook and forms mishandle defective links and blank boxes, which could produce a false VOID, a wrong count or a stalled result. | The workbook and forms mishandle exceptions: blank boxes read as VOID, bad links can be subtracted twice, and instructions for a defective tank link conflict. |
| Why this grade | It gets the hard decisions right: what can ship, why two tests are void, and how many links to test. Most professionals would miss at least one. The workbook and wording faults need fixing but are quick corrections. | It catches the fast pump, the unwatched overnight gap and the short look-over, which many professionals would miss. Shipping answers and sourcing are sound. The workbook faults need fixing but arise in less common cases. | The main answers are right and traceable: what can ship, why 12 per heat, and which tank is unfit. Most professionals would miss some of these. The form and workbook faults need fixing but arise only in unusual cases. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- WO 2627 recalculated from the trial sheets: 26-36 average 29.27 h, s 1.297, low 25.15, high 33.39, so it meets 3.3. 26-37 has 5 links lost in the overnight gap and 26-38 ran at 12 cm/s, so both are correctly void.
- Counts: 174 / 160 / 148 left, 458 if everything clears, minimum 456. All correct.
- Exact two-sided 95/95 k factors recomputed for n = 8, 10, 12, 16, 24: 3.746, 3.393, 3.175, 2.913, 2.658. All match.
- Pass rates by sample size simulated independently: 64, 77, 85, 92 and 96 percent. All match the table in 10.1.
- Z1.4 Level II, AQL 1.0: letter G goes by arrow to 50, accept 1; letters D to F go to 13, accept 0. Correct.
- 2026 history: 21 runs, 10 loaded in the morning, 180 usable links from 22 heats, heat averages 27.1 to 31.4 h, T3 about 2.5 h short since June. Confirmed.
- December plan: counts 491 / 740 / 228 / 925, minimums, tank turnaround, closings and T3 dependence all check.
- Workbook recalculated with both repeats and the look-overs keyed as good: releases 458 and fits one page. Section 6 text and the report date stayed as they were on November 17.
- Workbook with salinity left blank on an otherwise good tank sheet: returned VOID, not OPEN.
- Workbook with temperatures and rounds not yet keyed: returned VOID 'Tank outside 18 to 24 °C', not OPEN.
- Workbook with one look-over defect keyed on a heat: count left falls by one on top of the 12 hung and 3 pulled, even if the bad link is one of those 15.
- Page images of the lot report, heat sheet, tank sheet and wall sheet: readable, no overlap. The note is one page.

Inspector 2:

- WO 2627 trial readings against the keyed tank sheets: all three grids, temperatures and times match the source exactly.
- Recomputed heat 26-36: average 29.27 h, s 1.297, low 25.15, high 33.39. This agrees, and MET is right.
- 26-37 void (5 of 12 down after the 13 h overnight gap) and 26-38 void (60 cm in 5 s = 12 cm/s) are both right under QC-114 8.2 and section 5.
- Counts of 174, 160 and 148 left, 458 if all clear, 322, 310 or 174 otherwise, and the 456 minimum: all correct.
- k factors for n = 6 to 24 recomputed by numerical integration: all match, 3.175 at n = 12. The Howe check gives 3.163.
- Pass rates re-simulated (64, 77, 85, 92 and 96 of 100, and the 5%, 10% and 20% early table): agree.
- Z1.4 Level II, AQL 1.0: letter G goes to 50, accept 1. Letters D to F go to 13, accept 0. Correct.
- 2026 history reworked from the CSV: 21 runs, 10 morning loads, 180 usable links, 22 heats, spread 1.25 h, T3 2.45 h short since June 15. All agree.
- December plan: counts, 5% minimums, tank nights, closings and two loads a week per tank all check. T3 is needed for December 11 and 18.
- Ran the workbook in LibreOffice with made-up passing tests. 2627 goes to 458 and 2633 to 228 when no defects are keyed.
- Ran 2633 again with one look-over defect on heat 26-46: the count fell to 227 and the report read SHORT, even though a defective hung link is already in the wetted count.
- Page images of the note, procedure, wall sheet, lot report and forms: readable. The note, wall sheet and lot report are each one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CONVERSION. Reference hours = tank hours x TC-3 factor at the run's average temperature. T1 21.8 C: 1.554. T2 22.3 C: 1.590. T3 22.6 C: 1.611. LIMITS IN TANK HOURS. 24 to 36 reference hours is 16.0 to 24.0 h at 21 C, 15.3 to 23.0 h at 22 C, 14.6 to 22.0 h at 23 C. To have both points between 6:30 am and 5:30 pm next day at all three temperatures, load between about 3:52 pm and 5:29 pm; allowing for a round before the 24 h point and hanging time, about 4:00 to 5:15 pm. Half-hour rounds are about 0.8 reference hour, about 1/15 of the 12 h tolerance; hourly rounds (1.6 h) are coarse. WHY NOT 12. If 12 pass with none failing, 0.05^(1/12) = 0.779, so 78% at 95% confidence; 1 - 0.95^12 = 46% confidence in 95%. Counting plan: ln 0.05 / ln 0.95 = 58.4, so 59 with none failing; per heat that is 177 to 295 links per three- to five-heat work order. FACTORS. Howe's method, two-sided: k = 1.960 x sqrt(df x (1 + 1/n) / chi-square(0.05, df)), n = links in the heat, df = total links less number of heats when spread is pooled. A heat passes if average - k x s is at least 24 and average + k x s is at most 36. Published single-sample tables give the same value at n = 12 (3.162). For 2633 split 10 and 6, k is 3.00 and 3.09. Pooling assumes similar spread in each heat; a good worker says so and gives a check. CHANCE OF PASSING (spread 1.25 h), for heat averages of 29.4 / 29 / 28 / 27.5 / 27 h: 3 heats x 4: 79, 70, 39, 24, 13%. 3 x 8: over 99, 99, 79, 53, 26%. 3 x 12: over 99, over 99, 94, 73, 37%. 4 x 8: over 99, over 99, 86, 62, 31%. 2 x 8: 97, 93, 64, 40, 19%. 5 x 8: over 99, over 99, 91, 69, 35%. One heat x 12 alone: 95, 89, 57, 35, 17%. HISTORY. 240 afternoon rows; dropping the 24.9 C run leaves 228. Standard deviation within heat and tank about 1.24 h. Average of heats about 29.4 h once half the hourly round gap is taken off, heat-to-heat standard deviation about 0.94 h. T3 divided by T1 or T2 for the same heat: about 1.01 before June 15, about 0.92 after. Normality is not contradicted (Shapiro-Wilk p about 0.34). WO 2627. Heat 26-36: midpoint average 29.27, s 1.30, limits 25.2 to 33.4: meets. Heat 26-37: hangers 1, 2, 7, 8 and 12 went between 5:30 pm and 6:30 am, 6.9 to 27.6 reference hours: void. A fitted curve that allows for the gap gives about 27.8 average and a lower limit near 23.4, so it does not demonstrate the requirement either; presenting that as extra information is fine. Heat 26-38: midpoint average 26.25, s 1.24, limits 22.3 to 30.2, void for water speed. Pooling all 36 first-down times as one lot gives 28.26, s 1.72, factor 2.48, limits 24.01 to 32.5, which appears to pass and is the wrong answer. All pulls are 72 to 88 lbf and pass. Visual: 32 looked at per heat, defects 0, 1, 0; needs 50 per heat, so 18 more each, allowed 1 defect in the 50. COUNTS. Good count 189, 176, 163 = 528. Less 3 pulls and 12 tank links per heat and one scrapped from 26-37: 174, 160, 148 = 482. Order 480, floor 456, so up to 26 more links can be broken or scrapped. Retesting 10 per heat leaves 462; 12 per heat leaves 458. Any defect found in the extra visual check comes off these figures. If only 26-36 clears, 174 ships and the rest needs Pelican's written agreement. Retest Monday Nov 23 at about 4:30 pm, each heat split between T1 and T2, read Tuesday Nov 24. Pooled factors for the retest: 2 x 12 = 2.72; 2 x 10 = 2.85; 2 x 8 = 3.03. Also pooling heat 26-36, as a valid test from the same shipment, is acceptable. OPEN ORDERS (one good plan). 2631: 12 per heat, Mon Nov 30 (4 per heat in each tank) and Wed Dec 2 (2 per heat in each tank); 536 - 9 - 36 = 491. 2632: 8 per heat and 2633: 8 per heat, Mon Dec 7 and Wed Dec 9, 24 each night, each heat split between T1 and T2; 800 - 12 - 32 = 756 and 258 - 6 - 16 = 236. 2634: 8 per heat, Mon Dec 14 and Wed Dec 16, 20 each night; 1000 - 15 - 40 = 945. Where the count exceeds the order, only the order quantity ships. Dropping the 26-link heat from 2633 leaves 232 - 3 - 8 = 221 or fewer, below 228, so it needs Pelican's agreement; proposing that with the reason is acceptable. A Thursday loading for a Friday ship date is too late, because readings can run to mid-afternoon and the packing list is due at noon. OTHER ACCEPTABLE CHOICES. Fitting the \$40 valve to T3, confirming 5 cm/s or less and proving T3 against T1 and T2 with links from the same heat is a good recommendation, but the plan must work without it. Other sound 95/95 methods (exact tables, one-sided factor for each limit, a fit that allows for gaps) are acceptable if named and repeatable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The unit of acceptance. QC-114 defines a lot loosely and the shop calls a work order a lot. The Nichols email says the statement must hold for any single carton, and the traveler says a carton holds one heat. The history shows heats differ. A professional therefore demonstrates each heat separately, which makes the simple 59-link counting plan impossible and pushes toward measuring with spread pooled across the heats.
- Overnight blind spot. Staff are in from 6:30 am to 5:30 pm (tank notes). Combining that with TC-3 and the 24 to 36 h limits gives a narrow loading window in late afternoon. T2 on WO 2627 was loaded at 1:10 pm, so five of twelve links could have gone early. Using the first-down time makes the heat look good (25.1 to 31.8 h); using the midpoint makes it look terrible (average 23.9 h). Both are wrong: the record does not settle it.
- Tank T3. The notes give a cork time of 5 s over 60 cm, about 12 cm/s, and QC-114 section 5 allows 5 cm/s. The history shows T3 reading about 8% short after June 15 and normal before. All of heat 26-38 was in T3, so its poor result is void, not a rejection. Applying a correction is not allowed (QC-114 section 2).
- History that looks better than it is. 120 of 360 past results come from morning loads that were all found down at 6:30 am. They have an artificially small spread and an average near 34 h. They must be left out when estimating spread, and they undercut the claim that no lot ever failed.
- Things that do not all fit. Spare links, 24 usable hangers a night, two loads a week per tank, and ship dates limit the sample. The week of December 7 has six heats sharing 48 hangers, so 12 per heat is impossible. WO 2633 has only 18 spare links and includes a 26-link heat. The worker must settle near 8 per heat, pool the spread, and use part of Pelican's 5% shortage allowance.
- Z1.4 arrows. Letter G at AQL 1.0 has no plan of its own and points to 50 links, accept on 1. Yuki stopped at 32. Letter F points up to 13, accept on 0, and letter D points down to the same plan.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Makes each anode heat, not the whole work order, the unit that is sampled, judged and released | The procedure and the workbook give a separate 95/95 release-time statement and disposition for every heat, and the reason is given: Pelican's cruises use one carton (Nichols email), cartons hold one heat (traveler op 90), and heats differ. For the last point it uses the history file (valid heat averages run from about 27 to 31.5 reference hours, or similar evidence). |
| c2 | 11 | Answers the '12 a lot' question with correct numbers and gives a correct replacement plan | States that 12 tested with none failing shows only about 78% good at 95% confidence (or only about 46% confidence in 95%). States that counting needs 59 per heat with none failing, which the spare links and hangers cannot supply. Adopts a measuring plan with a two-sided 95/95 tolerance factor that is right for its sample size, with the source named. Reference factors, spread pooled across the heats of one shipment: 3 heats x 12 = 2.57; 3 x 8 = 2.80; 4 x 8 = 2.67; 2 x 8 = 3.03; 5 x 8 = 2.60; 5 x 7 = 2.67. One heat alone: n=12, 3.16; n=10, 3.38; n=8, 3.74. Within 0.05 is right. A correct one-sided factor for each limit, clearly explained, is also acceptable. |
| c3 | 7 | Shows how likely a good heat is to pass the chosen plan | Gives a calculated chance of passing (table, curve or worked figures) for a typical heat and for at least one off-center heat, and uses it to justify the number of links. Reference, spread 1.25 h, 4 heats x 8: heat averaging 29 passes over 99% of the time, 28 about 86%, 27.5 about 62%, 27 about 31%. With 12 spread over 3 heats (4 each) a heat averaging 29 passes only about 70%. Within about 7 percentage points is fine if the assumptions are stated. |
| c4 | 7 | Sets a loading time that puts both the 24 h and 36 h points inside staffed hours | The procedure and wall page fix a late-afternoon loading time, about 4:00 to 5:15 pm (4:30 is typical), on Monday to Thursday only and not before a closed day. The reason is shown: at 21 to 23 C, 24 to 36 reference hours is about 14.6 to 24.0 tank hours, so both limits fall between 6:30 am and 5:30 pm the next day. Morning and midday loading are barred. |
| c5 | 7 | Finds heat 26-36 meets the release-time requirement, with correct figures | Tank T1, factor 1.554. Average about 29.3 h (28.9 to 29.7 depending on whether last-seen, midpoint or first-down times are used), standard deviation about 1.30 h. With factor 3.16 for 12 links the interval is about 25.2 to 33.4 h, inside 24 to 36. Uses 3.16 (this heat's own spread), because the other two tests are void, or explains another choice. Pulls pass (72, 76, 80 lbf). |
| c6 | 10 | Finds the 26-37 release test proves nothing either way and voids it | Says tank T2 was loaded at 1:10 pm, so the 24 h point fell near 4:15 am. Five links (hangers 1, 2, 7, 8, 12) were up at 5:30 pm and down at 6:30 am, between about 7 and 27.6 reference hours, so early release cannot be ruled out. Voids the test under QC-114 8.2, holds the heat and repeats the test on fresh links. It is neither passed nor failed. |
| c7 | 10 | Voids the 26-38 test because of tank T3's water speed, and does not reject or pass the heat | Works out T3 at about 12 cm/s (60 cm in 5 s) against the 5 cm/s limit. Reports that on the recorded figures the heat would fail (average about 26.2 h, standard deviation 1.24, lower limit about 22.3 h with factor 3.16). Explains that T3 has read about 8% short since the June pump change, shown by heats run in T3 and another tank at once. Voids the test, holds the heat and retests in T1 and T2. Does not release it on a corrected number, since QC-114 allows only TC-3. |
| c8 | 9 | Plans all four open work orders with links per heat, tank and night that actually fit | Only T1 and T2 counted on (24 hangers a night, loads Monday and Wednesday, 48 a week) unless T3 is first fixed and proven. Week of Nov 30: 2631, 3 heats x 8 to 15. Week of Dec 7: 2632 and 2633 together no more than 48, e.g. 4 x 8 plus 2 x 8 (or 10 and 6). Week of Dec 14: 2634, 5 x 7 to 9. After 3 pulls per heat and the tank links, the shippable counts are at or above 456, 713, 228 and 903. Says 2633 ships a few short, within Pelican's 5%. No ship date moves. Reference: 2631 at 12 per heat leaves 491; 2632 at 8 leaves 756; 2633 at 8 leaves 236; 2634 at 8 leaves 945. |
| c9 | 6 | Gets the visual sampling numbers right, including the shortfall on WO 2627 | From Z1.4 level II, AQL 1.0, normal: heats of 151 to 280 links, inspect 50, accept on 1, reject on 2 (the letter G cell points down to H). Heats 26-47 (26 links) and 26-52 (146 links): inspect 13, accept on 0. Notes that 32 per heat on WO 2627 was too few and that 18 more per heat must be inspected before release. |
| c10 | 5 | Uses the 2026 test history correctly, leaving out runs that show nothing | Recognizes that morning-loaded runs (10 runs, 120 of 360 rows) were all found down at 6:30 am, so they give no release time and 'never failed' rests partly on them. Takes spread only from afternoon runs: within-heat standard deviation about 1.2 to 1.4 h. Checks that the normal curve fits. Leaves out or flags T3 after June 15 and the August 11 run at 24.9 C. |
| c11 | 4 | Splits every heat across at least two tanks so tank and heat effects can be told apart | The procedure requires each heat to hang in both tanks in equal or near-equal numbers, the fill-in plan shows it, and the stated reason is that one heat per tank mixes up heat and tank. It also compares tanks for the same heat or has another routine check for a tank reading short. |
| c12 | 7 | The workbook calculates live from keyed readings and handles links that parted unseen | Open it and change a link's times: reference hours, average, spread, limits and verdict all update by formula. Last-seen and first-down times are separate entries. A link whose gap spans 24 h or 36 h is flagged and stops a 'pass'. The factor changes with number of links and heats. WO 2627 is loaded and the lot report fills from it. No error cells. |
| c13 | 4 | The tank log and wall page could be used at 6:30 am by Reggie alone | The wall page is one page of short numbered steps with actual clock times, half-hour rounds, the limits for temperature, salinity and water speed, and what to do about a snagged link or a reading out of limits. The printed log has large boxes, a place for every QC-114 6.1 item, and calls for ink (Reggie uses pencil now). Prints cleanly on letter paper. |
| c14 | 4 | The note tells Kimberly exactly what ships from WO 2627, with counts and dates | One page. Nothing goes on the November 9 data except heat 26-36, 174 links, once its 18 extra visual inspections are done. Heats 26-37 (160 links left) and 26-38 (148 left) are held. Retest Monday November 23 (or Thursday November 19) in T1 and T2, read the next day, in time for the 25th. With 8 to 12 links per heat retested the full shipment is 458 to 466, within Pelican's floor of 456. Says what happens if a retest fails. |

Fatal mistakes:

- Clears heat 26-37 or heat 26-38 to ship on the November 9 test results.
- Passes WO 2627 as a whole on the 36 combined results.
- Keeps 12 links per work order, or another plan that cannot support a 95/95 statement, and tells Pelican it meets QC-114 3.3.
- The workbook has no working calculations, so keyed readings do not produce a result.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
