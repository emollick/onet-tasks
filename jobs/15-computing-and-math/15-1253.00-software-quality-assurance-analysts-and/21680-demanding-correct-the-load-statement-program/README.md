# Correct the load statement program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 21680

> **O\*NET task:** Modify existing software to correct errors, allow it to adapt to new hardware, or to improve its performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fix a utility's billing statement program after new meters were installed, reissue a disputed January statement, and explain the changes to the customer and the program's owner. |
|:---|:---|
| Employer (invented) | Prairie Gate Power Company, Tulsa, OK |
| To hand over | Corrected Python program with configuration and history files, reissued CSV statement, two-page Word letter and three-page Word change record |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Glenda Hamilton, Energy and Utilities Manager, Sand Springs Forge & Ring, Inc.  
> **To:** Metering Systems Quality Assurance, Prairie Gate Power Company <metering-qa@prairiegatepower.com>  
> **Cc:** Ama Castro <acastro@prairiegatepower.com>; Jeanette Sullivan <jsullivan@prairiegatepower.com>  
> **Date:** Tuesday, February 10, 2026  
> **Subject:** Account 4410-0827-1: correction of load statement program and January statement
>
> To whom it may concern:
>
> I write regarding our January 2026 load data statement, Revision 0, in the amount of \$713,666.25. It states a Maximum Demand of 40,611 kW. Our contracted service is 20,000 kW and our plant has never approached such a figure. The statement is the first prepared since your company began replacing the meters at our substation.
>
> Ms. Castro has confirmed that the fault lies in your statement program, that you will correct it, and that she has placed the program, meter data, field orders and rate schedule in the folder for you.
>
> Our energy consultant suggests that the program simply disregard any interval above our service capacity. We do not question the energy or power factor figures. Our November statement has been audited and paid, and I expect it to stand.
>
> Kindly provide the following by Friday, February 20:
>
> 1. The corrected program (ldstmt.py), with the configuration and history files it is to run with, ready for Ms. Castro to release. It will prepare our February statement on March 2 and every statement after that, and our fourth meter is to be replaced on February 17.
> 2. Our January statement, reissued as Revision 1 and produced by the corrected program (.csv, in your standard layout).
> 3. A letter to me, of no more than two pages (.docx), stating what was wrong, what has changed on the statement and why, and what we now owe. Our controller, Olivia Bell, will rely on it to release payment. She is not a technical reader.
> 4. A change record for Ms. Castro, of no more than three pages (.docx), covering each change to the program and its files and anything she should know before she releases it.
>
> Payment of Revision 0 is due on February 27. We will withhold it until we have your reply.
>
> Respectfully,
>
> Glenda Hamilton  
> Energy and Utilities Manager  
> Sand Springs Forge & Ring, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AXM-8\_register\_reference\_revF.pdf](inputs/AXM-8_register_reference_revF.pdf) · PDF, 6 KB
- [README\_ldstmt.txt](inputs/README_ldstmt.txt) · text, 4 KB
- [field\_orders\_4410-0827.pdf](inputs/field_orders_4410-0827.pdf) · PDF, 11 KB
- [gateway\_2026-01.csv.gz](inputs/gateway_2026-01.csv.gz) · GZ file, 540 KB
- [gateway\_events\_2026-01.log](inputs/gateway_events_2026-01.log) · log, 7 KB
- [ldstmt.py](inputs/ldstmt.py) · Python code, 11 KB
- [ldstmt\_config.json](inputs/ldstmt_config.json) · JSON data, 1 KB
- [peak\_history.csv](inputs/peak_history.csv) · CSV table, 1 KB
- [rate\_schedule\_LPS-T.pdf](inputs/rate_schedule_LPS-T.pdf) · PDF, 6 KB
- [recorder\_2025-11\_to\_2026-01.csv](inputs/recorder_2025-11_to_2026-01.csv) · CSV table, 889 KB
- [statement\_2025-11\_rev0.csv](inputs/statement_2025-11_rev0.csv) · CSV table, 1 KB
- [statement\_2026-01\_rev0.csv](inputs/statement_2026-01_rev0.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Change\_Record\_ldstmt\_4.3.0.docx](output/Change_Record_ldstmt_4.3.0.docx) · Word document, 41 KB
- [ldstmt.py](output/ldstmt.py) · Python code, 19 KB
- [ldstmt\_config.json](output/ldstmt_config.json) · JSON data, 1 KB
- [Letter\_Hamilton\_2026-01\_Rev1.docx](output/Letter_Hamilton_2026-01_Rev1.docx) · Word document, 39 KB
- [peak\_history.csv](output/peak_history.csv) · CSV table, 1 KB
- [statement\_2026-01\_rev1.csv](output/statement_2026-01_rev1.csv) · CSV table, 1 KB

Change\_Record\_ldstmt\_4.3.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Change_Record_ldstmt_4.3.0.docx, page 1" width="300"></a>

Letter\_Hamilton\_2026-01\_Rev1.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_Hamilton_2026-01_Rev1.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Glenda Hamilton,
>
> The corrected program, January Revision 1, the letter and the change record are ready. **You owe \$516,564.42 for January 2026**, in place of \$713,666.25. The program is not yet released: Ms. Castro still has to approve it, so please have her confirmation before Ms. Bell pays.
>
> | | Revision 0 | Revision 1 |
> |---|---|---|
> | Maximum Demand | 40,611 kW | 16,306 kW |
> | Average power factor | 0.945 | 0.937 |
> | Energy | 7,837,044 kWh | 8,102,539 kWh |
> | Total | \$713,666.25 | \$516,564.42 |
>
> - **Energy and power factor were also wrong.** You had not questioned these, but correcting them adds to the bill. Energy and fuel charges rise by \$12,312.45, and the lower power factor slightly raises the demand you are billed for. Your rate schedule requires us to correct errors in either direction. The new total includes all of this.
> - **We did not adopt your consultant's suggestion.** The schedule does not allow us to discard real readings. On January's data it would still have billed a 17,801 kW peak that never occurred and left out energy you used.
> - **November stands.** The corrected program reproduces your paid statement to the cent.
> - **Your fourth meter must be entered before the March 2 run.** Its serial number and changeover time will not exist until the February 17 work is done. If they are not entered, the program stops and does not issue a wrong statement. The change record gives Ms. Castro the exact entry.
> - **One test remains.** We could not run the program on our billing computer or its version of Python. The change record asks Ms. Castro to do that before release.
>
> We dated both documents February 10 and signed the letter as a department. We assumed the February 27 due date still applies to the new amount.
>
> Metering Systems Quality Assurance  
> Prairie Gate Power Company
>
> Files are in output/:
> - ldstmt.py
> - ldstmt_config.json
> - peak_history.csv
> - statement_2026-01_rev1.csv
> - Letter_Hamilton_2026-01_Rev1.docx
> - Change_Record_ldstmt_4.3.0.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the program: it reproduced the new January bill and the audited November one exactly. The letter and change record are clear. The one confirmed gap costs about ten dollars, rarely, and the program prints a note when it happens.
- **Nothing** (counts). I re-ran the program: it reproduces the January bill and the paid November one exactly. The letter and change record are clear. The one known gap is rare, worth about \$10, and is logged and marked estimated.
- **Nothing**. I reran the program: it reproduces the January bill and the audited November one exactly. The letter and change record are clear and candid. The one confirmed gap is worth about \$10, in a rare case, and is flagged when it happens.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The change record says the program stops if any meter interval is missing. If the feeder was switched off partway through that interval, it bills zero, prints only a note and carries on. It should stop or estimate; the loss is about \$10. *(does not work)*

The verdict: The corrected bill of \$516,564.42 is right, the program reproduces it and the paid November statement, and both documents explain the changes clearly. One small gap: a few minutes of use around a mid-interval meter swap can go unbilled without stopping the program.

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
| What it does best | It finds every hidden fault in the program, not just the demand spike, and shows what each one did to the January bill. | It finds every fault behind the bad bill, including ones the customer never questioned, and proves the fix by reproducing the audited November statement exactly. | It finds and fixes every hidden metering fault, not just the false peak, and reproduces the audited November statement exactly. |
| What holds it back | The change record is dense, and it overstates slightly that the program always stops when a meter interval is missing. | The change record overstates one safeguard: an interval partly lost to a feeder outage bills zero with only a note instead of stopping. | The change record overstates the missing-interval stop: a partly covered interval during a feeder outage is billed low with only a note. |
| Why this grade | The corrected program runs, reproduces the audited November bill exactly and gives a sound January total. The letter is plain enough for a controller to pay from. Most professionals would have missed at least one of the quieter faults. | The corrected program runs and gives the right January bill. The letter is plain enough for a controller to pay from, and the change record prepares the next run. Most professionals would miss some of the hidden faults. | The corrected bill is right and reproducible, the program is ready for the next meter change, and the letter is plain enough to pay from. Most professionals would miss some faults; the one slip is worth about \$10. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed January independently from the raw recorder and gateway files (SEQ/time, UINT32 plus remainder, rollover, 4/3 ratio on point 02, Q1 kvarh, field-order cutovers): every P, T and D figure and the \$516,564.42 total match Revision 1.
- Ran the submitted ldstmt.py with the submitted config and the original history: statement\_2026-01\_rev1.csv and peak\_history.csv reproduced byte for byte, on Python 3.13 and also on Python 3.9.
- November 2025 rerun is byte-identical to the audited Revision 0. December gives 15,507 kW, as in the history.
- Original 4.2.0 logic reproduces Revision 0 at \$713,666.25.
- Knocked out fixes 1, 2, 3, 4, 5, 8, 9 and 10 one at a time: each kW, kWh and dollar effect in the change record table matched. Fix 11's floor and dollar effect checked by hand and correct. The dollar effects of fixes 6 and 7 were not reproduced.
- Consultant's cut-off applied to 4.2.0 (history without the January line): 17,801 kW and \$515,483.24, as stated.
- Meter against recorder while in series: energy agrees within 0.0003 percent and the largest interval difference is 1.09 kWh, so the claim holds. 100 repeats and 41 clock-unset readings also confirmed.
- Synthetic February with four AXM-8 meters, point 04 exchanged with the feeder dead, clock not set and register rollover: correct totals in 0.7 s when the feeder times fall on quarter hours.
- Same synthetic February with the feeder opened at 06:10 and the last recorder interval at 06:00: the program did not stop, and the uncovered live minutes were billed at zero.
- Letter table arithmetic, dates, times and component kWh (200,628 + 68,507 - 3,640 = 265,495) all check. Both documents are 2 pages, within the limits, and the pages are legible.

Inspector 2:

- Wrote my own January calculation from the raw files, with no program code. It matched Revision 1 on every point's kWh, lagging kvarh, peak kW and count of estimated intervals, and on the totals, on-peak kWh, 16,306 kW at 01/21 16:45 and PF 0.937.
- Ran the submitted ldstmt.py on the original history file. The January Rev 1 statement and peak\_history.csv came out byte-identical to those submitted.
- Reran November 2025: byte-identical to the audited statement. December gives 15,507 kW, as in the history.
- Ran it on Python 3.9.25, 3.11, 3.12 and 3.13: same January output on each, in under 1 second on the default interpreter.
- Ran the original 4.2.0: it reproduces Revision 0. Applying the 20,000 kW cut-off to it gives 17,801 kW and \$515,483.24, as stated.
- Removed fixes 1 to 11 one at a time (no. 1 together with no. 2, as the record says). Every effect in the change record's last column reproduced to the cent.
- Compared the new meters with the recorders while they ran in series. Energy agrees within 0.001 percent and the largest interval difference is 1.087 kWh, as claimed.
- Checked the field-order times, 300:5 ratio scaling up to 01/28 09:50, clock reset (41 readings), 100 repeats, rollover, SEQ wrap and the 7:10 to 9:25 gap against the source files: all correct.
- Built a February month with point 04 exchanged on a dead feeder, its clock not set, late repeats, a rollover and SEQ wraps. Energy and peak matched the known answer, including when the clock was never set before the file ended.
- Checked the letter's table, differences, percentages and the \$12,312.45 in the message: all add up and match the two statements.
- Viewed every page image. The letter is 2 pages and the change record 2 pages, both within the limits and readable.
- Checked the four requested items and the config and history files: all are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REVISION 1 STATEMENT. P 01: 1,833,125 kWh; 698,929 kvarh; 4,500 kW; 10 estimated. P 02: 1,894,631; 309,400; 3,325; 0. P 03: 3,766,399; 1,713,338; 8,488; 0. P 04: 608,383; 292,046; 1,119; 0. T: 8,102,539 kWh; 3,013,712 kvarh; 2,102,406 on-peak; 6,000,133 off-peak. D: 16,306 kW; 2026-01-21 16:45; 0.937; 14,570; 16,532. Charges: customer 1,450.00; demand 142,505.84; on-peak 44,444.86; off-peak 86,221.91; fuel 241,941.81; total 516,564.42. REVISION 0 FOR COMPARISON. 40,611 kW; power factor 0.945; Billing Demand 40,826 kW; 7,837,044 kWh; total 713,666.25. The reduction is 197,101.83: demand charge down 209,414.28, energy and fuel charges up 12,312.45. HOW THE BILL IS REACHED. Ratchet: 80 percent of the highest peak from February to December 2025 (18,212 kW in August) = 14,570. Power factor = 8,102,539 / square root of (8,102,539 squared + 3,013,712 squared) = 0.937. Billing Demand = 16,306 x 0.950 / 0.937 = 16,532. OTHER FAULTS IN THE OLD PROGRAM, ALL NEEDED FOR THE RIGHT ANSWER. (1) It switched meters at midnight on the changeover date. The field orders give the times: 01 on January 14 14:00, 02 on January 15 10:30, 03 on January 16 11:00. For point 03 this lost 58,653 kWh. (2) A reading stamped exactly on a quarter-hour closes that interval, but the program put it in the next one. (3) Readings sent twice (100 of them) were counted twice. (4) Gaps over three hours were thrown away. (5) Sequence numbers wrap from 65535 to 0 on point 01 on January 24. ACCEPTABLE ALTERNATIVES. Whole-number kWh without the remainder register gives 16,310 kW and \$516,598.89, which is full credit. Point 03 may show 2 to 4 estimated intervals if the dead-feeder periods (January 16 10:30 to 11:00, January 21 14:20 to 14:40) are marked, since no energy was used then. Lost-clock readings may be timed by sequence number, receive time or a documented clock offset. Meter ratios and changeover times may be held in the configuration or, for ratios, read from the data. Any design, including several program files, is acceptable if ldstmt.py runs as before. Saying that point 04 only needs a configuration entry after February 17 is good practice. Inventing its serial number or changeover time is not. CHECKING THE PROGRAM. In a copy of the delivered folder plus the supplied data files, run: python3 ldstmt.py --month 2026-01 --rev 1 --data . --out out. Run it twice: the result must be the same and peak\_history.csv must keep one January line. Then run --month 2025-11 --rev 0 and compare with statement\_2025-11\_rev0.csv, which must be identical.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Missing readings, Forge Shop (gateway file and event log, January 20, 07:10 to 09:25). The old program put 2 hours 15 minutes of energy into one interval, giving the 40,611 kW peak. The rate schedule, section 6(d), says to spread the 9,235 kWh evenly, mark 10 intervals estimated and not let them set the peak. If they are allowed to, the peak becomes 16,541 kW at 08:30 on January 20.
- Lost clock, Melt Shop (gateway file, January 21, 14:40 to 18:00). After an outage the meter stamped 41 readings as January 1, 2000. The old program dropped them without a message. They are real readings and contain the true monthly peak. Their times are found by counting sequence numbers back from the first good reading (00:05 UTC on January 22), or from the gateway receive time. Counting forward from before the outage is wrong, because the meter took no readings for 20 minutes.
- Register precision and rollover, Melt Shop (field order FO-26-00331, register reference and data). The meter was moved from a large intertie with its register at 998,742,316 kWh. Near that size a single-precision number moves in steps of 64 kWh, an error of up to about 250 kW on a 15-minute demand, while monthly totals still look right. The whole-number registers are exact. They roll over on January 26 at 1,000,000,000, not at 2 to the 32nd power.
- Wrong current transformer ratio, Heat Treat (field orders FO-26-00319 and FO-26-00402, registers 40030 and 40031). The meter was programmed 300:5 on 400:5 transformers until January 28 09:50, so it recorded three quarters of the energy. The side-by-side recorder data of January 13 to 15 proves the 4/3 factor. Correct it only up to the reprogramming.
- Reactive energy (register reference, rate schedule and expert knowledge). The old program read net kvarh, which sets the capacitor bank's leading kvarh against the lagging. Only quadrant 1 is lagging kvarh taken by a load. The supplied files do not say so, but the recorder data in the overlap confirms it. The correct result costs the customer more.
- History file (peak\_history.csv and the program). Every run adds a line and the ratchet uses the last 11 lines. The false 40,611 kW peak would set a floor of 32,489 kW in the January rerun and for the following 11 months, about \$280,000 a month in demand charge. It also breaks any rerun of November.
- Daylight saving and the batch host (program, README and expert knowledge). The new-meter reader uses a fixed six-hour shift as local time. January is right, but from March 8 on-peak hours and the month end would be an hour out. The usual remedy, zoneinfo, fails on Windows without the tzdata package, which cannot be installed there. The program's own prevailing() function is the safe answer.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Maximum Demand and its time on the January Revision 1 statement (D record). | 16,306 kW (accept 16,296 to 16,316) in the interval ending 2026-01-21 16:45. |
| c2 | 10 | kWh by metering point and in total on the Revision 1 statement (P and T records). | Point 01 1,833,125; 02 1,894,631; 03 3,766,399; 04 608,383; total 8,102,539; on-peak 2,102,406. Each within 50 kWh. |
| c3 | 9 | Lagging kvarh and power factor use meter quadrant 1 only, not net kvarh. | New meter kvarh is read from the quadrant 1 registers (40017 to 40019). Total 3,013,712 kvarh (within 100) and power factor 0.937. Point 02 is 309,400 kvarh. |
| c4 | 5 | Ratchet, Billing Demand and total amount on the Revision 1 statement. | Ratchet figure 14,570 kW, Billing Demand 16,532 kW (within 10), total \$516,564.42 (within \$100). |
| c5 | 7 | Program takes energy from the whole-number registers and handles their rollover at 1,000,000,000. | Code reads kWh from 40011 to 40012 (adding 40013 is better, not required) and adds 1,000,000,000 kWh when the count restarts. The change record says why: single-precision numbers near 1 billion move in steps of 64 kWh, which distorts 15-minute demand. |
| c6 | 6 | Heat treat ratio error is corrected only for energy recorded before the January 28, 09:50 reprogramming. | Energy from meter AX080422 is raised by 400/300 up to January 28 09:50 and left alone after. It is driven by the ratio in each reading (registers 40030 and 40031) against the nameplate, or by a dated configuration entry, and the change record explains it. |
| c7 | 8 | False 40,611 kW peak is removed from peak\_history.csv and reruns can no longer contaminate the ratchet. | All three: the delivered file has one 2026-01 line showing the corrected demand (16,306); the program picks the preceding 11 months by date and not the last 11 lines; a rerun replaces the month's line and does not add another. |
| c8 | 8 | New-meter readings will still be placed in the right local hour after clocks change on March 8, 2026. | The new-meter reader gives each interval a prevailing Central time that moves with daylight saving, for instance by calling the program's existing prevailing() function. A reading stamped 2026-03-10T11:00:00Z must come out as 06:00 local. Month limits use the same time. The change record mentions it. |
| c9 | 5 | Program will run on the batch host and its output will load in Billing. | It uses only the Python 3.9 standard library, with no features from 3.10 or later, and does not depend on zoneinfo (Python on Windows has no time zone data without an added package). The statement keeps the LS-2 records: P 7 fields, T 5, D 6, C 5, E 2, counting the letter. |
| c10 | 4 | Run time is brought well inside the 60-second limit for a full month with four new meters. | The search through every reading for each reading in read\_axm is gone, replaced by one pass over sorted readings or a lookup. January runs in a few seconds. The shipped program takes over 60 seconds for a full four-meter month. |
| c11 | 4 | November statement is shown to be unchanged by the corrected program. | Change record reports rerunning November 2025 with the new program and matching the issued statement: 15,531 kW, Billing Demand 16,718 kW, \$490,893.49. The recorder calculation is untouched. |
| c12 | 8 | Ms. Castro is told that other customers' January statements carry the same faults. | Change record names accounts 2291-0064-3 (Osage Loop Water Authority) and 5120-0077-2 (Broken Arrow Glass Container), which have AXM-8 meters and were sent January statements from version 4.2.0, and says they and their peak histories need checking and rerunning. The letter to Ms. Hamilton does not name them. |
| c13 | 7 | Letter corrects the customer on energy and power factor, and declines the cap on high intervals. | Letter says both plainly: energy and power factor were wrong too, and the corrections go against the customer (energy up 265,495 kWh, from 7,837,044 to 8,102,539; power factor down from 0.945 to 0.937); and intervals above 20,000 kW were not simply dropped because the energy in them was really used. Figures may follow the worker's own statement. |
| c14 | 5 | Letter lets a non-technical controller release payment from it alone. | The amount now owed (\$516,564.42, or the worker's own total) and the reduction (\$197,101.83) come near the top, Revision 0 is stated to be withdrawn, old and new figures are set side by side, and causes are in plain words with no register numbers or code terms. Two pages at most. |

Fatal mistakes:

- The program handed over does not run on the supplied files, or the Revision 1 statement was typed or edited by hand and is not what the program produces.
- The Revision 1 statement still shows a Maximum Demand above the 20,000 kW service capacity, or a Billing Demand of about 32,900 kW caused by the false January peak in the history file.
- The fix is to drop or cap intervals above 20,000 kW, so that metered energy disappears from the bill.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
