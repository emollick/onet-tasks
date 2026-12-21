# Rebuild the plant's protection system maintenance record

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electrical and Electronics Repairers, Powerhouse, Substation, and Relay](../README.md) › demanding assignment for O\*NET task 11747

> **O\*NET task:** Prepare and maintain records detailing tests, repairs, and maintenance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a power plant's relay, breaker and battery maintenance record from twelve years of mixed paperwork, then report the gaps and the October work. |
|:---|:---|
| Employer (invented) | Coldwater Draw Cogeneration, LP, Sunray, TX |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 44) |
| Left for a person after the AI | **72 minutes**, so 97% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 70 minutes, 72 minutes, 87 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **COLDWATER DRAW COGENERATION, LP**  
> Sunray, Texas
>
> **MEMO**
>
> **To:** Relay & Electrical Technician  
> **From:** Karen Grant, Plant Manager  
> **Date:** Monday, August 17, 2026  
> **Re:** The relay maintenance record
>
> Morning! Hope the weekend was cooler at your place than mine.
>
> I need you to rebuild our protection system maintenance record. Duane kept the tracker for years and it has served us well, but he's enjoying his garden now and Priya Hughes has to put her name to it. She wants a record she can open at any line and see what was done, when, and which piece of paper shows it. The audit period starts January 1, 2021, so anything we do several times a year needs its full history from then on.
>
> Two things, please:
>
> 1. **An Excel workbook** (.xlsx). Every component in the program, a line for each maintenance activity PRC-005 asks of it, with the last date we can support, the document behind it, the interval that applies, the next due date and where it stands as of today. Include the battery history, any open deficiencies, and a list of every entry that differs from Duane's tracker and why.
>
> 2. **A memo to Priya** in Word (.docx), two pages at most, copy to me. Tell her where we really stand, what you're relying on where the paper is thin, and what she has to decide.
>
> Oh, and October. Ronald Long has penciled in the relay crew for the outage week of the 5th, working from the tracker. Put a sheet in the workbook with what has to be done that week, which day and how many hours, what can come off his list, and anything that can't wait until then. The next outage after this one is October 2027, so it needs to be right.
>
> Everything I could find is in the folder: the tracker, our maintenance program, the one-line, test reports, battery log, work orders, control room log, relay downloads, settings log, Astrid Carpenter's DCS list, Ronald's outage file and the note Duane gave him last week. If something can't be supported from that, say so, don't fill it in.
>
> There's brisket in the break room Thursday.
>
> Karen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Battery\_Log\_2020-2026.xlsx](inputs/Battery_Log_2020-2026.xlsx) · Excel workbook, 13 KB
- [CDC-E-101\_One-Line\_and\_Trip\_Matrix.pdf](inputs/CDC-E-101_One-Line_and_Trip_Matrix.pdf) · PDF, 9 KB
- [CMMS\_Work\_Orders\_Oct2020-Aug2026.csv](inputs/CMMS_Work_Orders_Oct2020-Aug2026.csv) · CSV table, 27 KB
- [Control\_Room\_Log\_Extract.txt](inputs/Control_Room_Log_Extract.txt) · text, 20 KB
- [DCS\_Alarm\_Points\_and\_SAT.xlsx](inputs/DCS_Alarm_Points_and_SAT.xlsx) · Excel workbook, 28 KB
- [Garcia\_Statement\_2026-08-11.eml](inputs/Garcia_Statement_2026-08-11.eml) · email, 2 KB
- [October\_2026\_Outage\_Planning.xlsx](inputs/October_2026_Outage_Planning.xlsx) · Excel workbook, 11 KB
- [PSMP\_CDC-PSMP-01\_Rev5.docx](inputs/PSMP_CDC-PSMP-01_Rev5.docx) · Word document, 39 KB
- [Protection\_System\_Tracker.xlsx](inputs/Protection_System_Tracker.xlsx) · Excel workbook, 16 KB
- [Relay\_SER\_Downloads.txt](inputs/Relay_SER_Downloads.txt) · text, 4 KB
- [Relay\_Settings\_Issue\_Log.xlsx](inputs/Relay_Settings_Issue_Log.xlsx) · Excel workbook, 9 KB
- [Relay\_and\_Breaker\_Test\_Reports\_2014-2023.pdf](inputs/Relay_and_Breaker_Test_Reports_2014-2023.pdf) · PDF, 740 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_Priya\_Hughes\_Maintenance\_Record.docx](output/Memo_to_Priya_Hughes_Maintenance_Record.docx) · Word document, 39 KB
- [Protection\_System\_Maintenance\_Record.xlsx](output/Protection_System_Maintenance_Record.xlsx) · Excel workbook, 76 KB

Memo\_to\_Priya\_Hughes\_Maintenance\_Record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Priya_Hughes_Maintenance_Record.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Priya_Hughes_Maintenance_Record.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Karen,
>
> The maintenance record workbook and the two-page memo to Priya are done. The record isn't clean, and I've told her not to sign it as if it were.
>
> **Where we stand today (August 17)**
> - **Overdue:** five components, all shown as OK on Duane's tracker. They are R-201, R-204, the bus lockout 86B, and the second trip coils on 52-H1 and 52-H2.
> - **Missed and later made good:** three battery intervals since 2021.
> - **Open faults with no work order:**
>   - R-103 is still on old settings.
>   - R-402 has a bad input.
>   - No Unit 2 relay or trip-circuit alarm has reached the control room since May 2021. A DCS card was moved and its replacement order was cancelled.
>
> **October**
> - Ronald's 48 hours had no Unit 2 relay or trip work in a Unit 2 outage. 34 of those hours come off.
> - The corrected plan also comes to 48 hours, out of 52 available, with each job set to a day.
> - Wednesday the 7th is the only day for the bus lockout, the bus trip circuit and 52-H1.
>
> **Can't wait for October**
> - The yard house battery check and resistance readings are due by **August 31**.
> - The plant battery 18-month inspection is due by **September 30**. Ronald has it in outage week, which is too late.
>
> **What I need from you**
> 1. Can R-103's new settings be loaded on line? Engineering should confirm them first. If not, I've held two hours on the Wednesday.
> 2. Will you approve buying the Unit 2 alarm card? It has a 44-week lead, so about June 2027 if ordered today.
> 3. Can you get the grid operator to agree the October 7 window in writing? In 2022 they called the line back early and we lost the bus work.
>
> **Check before anyone signs**
> - PRC-005-6 wasn't in the folder. I used its activities and intervals from memory, so Priya should check them against her copy.
> - I didn't use Duane's statement by itself for any date. The log and test sheets contradict parts of it.
> - One Llano report headed R-201 is really R-101's, and Llano should correct it.
>
> The memo is from "Relay & Electrical Technician" with no name, so add one if you want it.
>
> Files are in output/:
> - Protection_System_Maintenance_Record.xlsx
> - Memo_to_Priya_Hughes_Maintenance_Record.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The dates I checked match the test sheets and logs, overdue items are plainly named, and October's plan fits the hours available. The missing memo deadlines appear in the workbook; the other faults don't change today's status or October's work.
- **Nothing** (the middle answer). The dates, overdue items and October plan match the plant's documents, and weak evidence is openly flagged. The remaining faults affect later upkeep of the summary page or minor wording, not today's decisions.
- **Nothing**. Every line traces to a document, the overdue equipment is correctly found, and the October plan fits the available hours. The remaining flaws concern later upkeep or details already in the workbook; none changes today's decisions or October's work.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **70 minutes**
  - Make the front sheet's component names, counts and overdue table calculate from the record, label the tracker comparison as fixed at August 17, then test with later dates. (60 minutes)
  - Change 27 to 29 in the memo, and state the December 31, 2026 deadline in the R-103 and R-402 fault entries, keeping it within two pages. (10 minutes)
- **72 minutes** (counts)
  - Replace the typed names, component counts, overdue table and tracker comparison statuses with formulas reading the main record, then test with later dates, including September 1. (60 minutes)
  - Change the memo's count to 29 and add the December 31, 2026 deadline to the R-103 and R-402 fault entries, checking against the workbook and keeping to two pages. (12 minutes)
- **87 minutes**
  - Replace the typed names, component counts, overdue table and tracker comparison statuses with formulas reading the main record, then test with later dates, including September 1. (75 minutes)
  - Change 27 to 29 in the memo, say two of those are known faults, and add the December 31, 2026 deadline to the R-103 and R-402 entries. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The front sheet says changing the date updates every status. Only the line counts update; component names, component counts, the overdue table and the tracker comparison are typed in. From September 1 it would not name the yard house battery as overdue if its checks were missed. *(does not work)*
2. The memo says 27 more items run out by December 31. The workbook shows 29: the R-103 settings and the failed R-402 input also expire that day. The memo lists both as faults but never gives the compliance manager that deadline. *(missing)*

Slips that would do no harm:

1. The status formula checks for a known fault before it checks the date. The R-103 settings and R-402 input lines will therefore never show as overdue or be counted as overdue after December 31, 2026, although the days-left column goes negative. *(does not work)*
2. The look-ahead lists trip coil 1 on breakers 52-H3 and 52-L1 as due in 2028. The plan's own Wednesday bus test operates both coils, so they would next be due at the end of 2032. Following the list means unneeded repeat tests. *(reasoning or advice)*

The verdict: The record correctly finds the five overdue components, traces each date to a document and gives a workable October plan. However, its front sheet does not fully update when the date changes, and the memo leaves out two year-end deadlines.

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
| What it does best | It checks every tracker date against test sheets and logs, exposing five overdue components, a mislabelled report and Unit 2's dead alarms. | It checks every tracker entry against the actual paperwork, finds five overdue components shown as OK, and rebuilds October to clear them. | It checks every tracker entry against the actual paper and finds five overdue components the old tracker showed as fine, each traced to a document. |
| What holds it back | The front sheet promises that every status updates with the date, but its component names, component counts and overdue table are typed in. | The front sheet claims every status updates with the date, but component names and the overdue table are typed in and will go stale. | The front sheet claims everything updates with the date, but component names, counts and the overdue table are typed in and will go stale. |
| Why this grade | It finds the traps most technicians would miss, ties every date to a document and gives a workable October plan. The typed-in summary and two under-reported deadlines need fixing, but today's picture is right and usable. | It catches the mislabeled test sheet, the dead alarm card and work orders closed without the work, then gives a workable day-by-day outage plan. The typed-in summary and two unstated deadlines are real but easily fixed. | It catches the mislabelled test report, the dead alarm card and work orders closed without the work, then builds a workable day-by-day outage plan. The stale front-sheet text and two unstated deadlines are fixable and don't mislead today. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out last-supported dates, intervals and due dates for all 71 components from the test reports (7 scanned pages read by eye), control room log, SER downloads, DCS list and settings log: all agree with the 119 record lines.
- Overdue list (R-201, R-204, 86B, 52-H1 TC2, 52-H2 TC2): agrees with my own result.
- Battery history: every station-check reading, date and work order number matches the log and CMMS. The three late intervals (9, 542 and 255 days) are correct. The 2023 ground-check gap is covered by the control room log as claimed.
- October plan: 48 of 52 crew hours, no job carried into or out of Wednesday, job hours match the standard list, 34 hours released is correct. The R-402 repair does not fit the spare hours, as stated.
- October sheet section 5 (what falls due next) checked against the plan's own jobs: two coils are listed with the wrong year.
- Recalculated the workbook in LibreOffice: no errors and values match. Changed the as-of date to 01/15/2027: record lines and line counts update, but the Summary component lists and the Tracker differences statuses do not.
- Tracker differences: all 81 entries are present, and tracker values and reasons match the tracker and the evidence.
- Memo: two pages, cc Karen, figures agree with the workbook, decisions and thin evidence are stated. Page images are readable.

Inspector 2:

- Read all inputs, including the 7 scanned test sheets, and derived last-done dates, intervals and due dates independently. All 119 record lines agree with my dates.
- Recalculated every Next due in code (calendar years to 12/31, calendar months to month end): no mismatches, no formula errors.
- Counted lines and components per status as of 08/17/2026: 9/3/10/17/76/4 = 119 lines and 71 components, matching the Summary sheet.
- Checked the five overdue items (R-201, R-204, 86B, 52-H1 TC2, 52-H2 TC2) against test sheets, log, trip matrix and DCS list: all supported.
- Checked LR-20-1014 against serial number, ID string, CTs and log: it is R-101's sheet, as the work says.
- Checked battery history, work order numbers, ground readings from the control room log and days late (9, 542, 255): correct.
- Checked the October plan against the window rules, job hours and carry-over limits: 48 of 52 hours, 34 hours off Ronald's list, sequence feasible.
- Checked PDF page references and DCS and battery row references: correct.
- Checked tracker differences: all 81 tracker entries covered, and the tracker values quoted are correct.
- Changed the as-of date to 09/01/2026 and 01/04/2027 and recalculated: line statuses move, but the Summary names and component counts do not, and deficient lines never turn overdue.
- Viewed the memo pages and a sample of workbook pages: memo is two pages, nothing unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. AS OF 2026-08-17. Interval rules (PRC-005-6, well established, not in the files): unmonitored protective relay 6 calendar years, monitored microprocessor relay 12. Trip coils and electromechanical lockouts 6, monitored or not. CT/VT signals 12. Unmonitored trip circuits 12, none if monitored and alarmed. Monitored communications 12. Alarm paths 12. Sudden pressure relay sensing 6. Flooded lead-acid battery: volts, electrolyte and grounds 4 calendar months, inspection 18 months, capacity test 6 calendar years (or ohmic readings against a baseline every 18 months). VRLA battery: volts and grounds 4 months, ohmic readings 6 months, inspection 18 months, and either ohmic evaluation each 6 months or a capacity test every 3 calendar years. 'Calendar year' runs to December 31 of the last year and 'calendar month' to the end of the last month. OVERDUE TODAY (5): R-201, R-204, 86B, 52-H1 TC2, 52-H2 TC2. DUE BEFORE OCTOBER: BAT-2 ohmic readings and station check 2026-08-31. BAT-1 18-month inspection 2026-09-30. DUE 2026-10-31: BAT-1 station check. DUE 2026-12-31: R-203, R-403, R-103 settings check, 86T2, 63SPR-T2, DC-2A, DC-2B, DC-4C, CT-21, CT-B, BAT-1 capacity test (last 2020-10-20; no ohmic baseline exists for BAT-1, so ohmic readings are not a ready substitute). PAST GAPS, SINCE CLOSED: BAT-1 station check 9 days late (2024-12-09). BAT-1 terminal and intercell resistance 2023-10-01 to 2025-03-25. BAT-2 ohmic readings 2025-06-01 to 2026-02-10. BATTERIES: BAT-1 station check last 2026-06-11, 18-month last 2025-03-25. BAT-2 station check last 2026-04-22, 18-month last 2026-02-10, due 2027-08-31. ALM-2: the path has been out of service since 2021-05-20 and its points were marked NOT TESTED in the acceptance test, so the tracker's 'SAT' credit is wrong. Refit the card and prove the path. FULL REGISTER: R-101: last 2020-10-14 [LR-20-1013 + LR-20-1014 (sheet headed R-201 carries R-101 serial/RID)], 12 calendar yr, due 2032-12-31, current. R-102: last 2018-10-16 [RT-18-31], 12 calendar yr, due 2030-12-31, current. R-103 I/O + measurement: last 2022-10-11 [RT-22-44], 12 calendar yr, due 2034-12-31, current. R-103 settings as specified: last 2014-10-28 [2014 completion record (Rev 3); RT-22-44 shows Rev 3 still in relay, Rev 4 issued 2022-06-20], 12 calendar yr, due 2026-12-31, due 2026. R-104: last 2020-10-13 [LR-20-1015], 12 calendar yr, due 2032-12-31, current. R-201: last 2014-04-17 [2014 completion record only], 6 calendar yr, due 2020-12-31, OVERDUE. R-202: last 2022-04-12 [RT-22-12], 6 calendar yr, due 2028-12-31, current. R-203: last 2020-04-15 [RT-20-07], 6 calendar yr, due 2026-12-31, due 2026. R-204: last 2018-04-10 [RT-18-09], 6 calendar yr, due 2024-12-31, OVERDUE. R-301: last 2022-10-18 [LR-22-1018], 12 calendar yr, due 2034-12-31, current. R-303: last 2016-10-18 [RT-16-21], 12 calendar yr, due 2028-12-31, current. R-304: last 2016-10-18 [RT-16-22], 12 calendar yr, due 2028-12-31, current. R-401: last 2022-10-20 [LR-22-1020], 12 calendar yr, due 2034-12-31, current. R-402: last 2022-10-20 [LR-22-1021 (settings Rev 3 read back RT-23-15, 2023-09-13)], 12 calendar yr, due 2034-12-31, current. R-403: last 2014-11-06 [2014 completion record], 12 calendar yr, due 2026-12-31, due 2026. 63SPR-T1: last 2022-10-12 [RT-22-45], 6 calendar yr, due 2028-12-31, current. 63SPR-T2: last 2020-04-16 [RT-20-08], 6 calendar yr, due 2026-12-31, due 2026. 63SPR-T3: last 2022-10-19 [LR-22-1019], 6 calendar yr, due 2028-12-31, current. 86G1: last 2022-10-12 [RT-22-45], 6 calendar yr, due 2028-12-31, current. 86T1: last 2023-06-17 [R-103 SER + CR log], 6 calendar yr, due 2029-12-31, current. 86G2: last 2022-04-14 [CR log 2022-04-14 + Garcia statement], 6 calendar yr, due 2028-12-31, current. 86T2: last 2020-04-16 [RT-20-08], 6 calendar yr, due 2026-12-31, due 2026. 86G3: last 2025-07-22 [R-301 SER (or 2022-10-19 LR-22-1019 -> 2028)], 6 calendar yr, due 2031-12-31, current. 86T3: last 2022-10-19 [LR-22-1019], 6 calendar yr, due 2028-12-31, current. 86B: last 2016-10-20 [RT-16-25], 6 calendar yr, due 2022-12-31, OVERDUE. 52-G1 TC1: last 2025-03-08 [CR log DCS open], 6 calendar yr, due 2031-12-31, current. 52-G1 TC2: last 2022-10-12 [RT-22-45], 6 calendar yr, due 2028-12-31, current. 52-H1 TC1: last 2025-03-08 [CR log DCS open], 6 calendar yr, due 2031-12-31, current. 52-H1 TC2: last 2018-10-17 [RT-18-32], 6 calendar yr, due 2024-12-31, OVERDUE. 52-G2 TC1: last 2026-02-14 [CR log DCS open], 6 calendar yr, due 2032-12-31, current. 52-G2 TC2: last 2022-04-14 [CR log + Garcia statement], 6 calendar yr, due 2028-12-31, current. 52-H2 TC1: last 2024-10-05 [CR log DCS open], 6 calendar yr, due 2030-12-31, current. 52-H2 TC2: last 2018-04-11 [RT-18-10], 6 calendar yr, due 2024-12-31, OVERDUE. 52-G3 TC1: last 2026-03-07 [CR log DCS open], 6 calendar yr, due 2032-12-31, current. 52-H3 TC1: last 2022-10-19 [LR-22-1019], 6 calendar yr, due 2028-12-31, current. 52-H3 TC2: last 2022-10-19 [LR-22-1019], 6 calendar yr, due 2028-12-31, current. 52-L1 TC1: last 2022-10-21 [RT-22-49], 6 calendar yr, due 2028-12-31, current. 52-L1 TC2: last 2024-05-26 [R-402 SER + CR log], 6 calendar yr, due 2030-12-31, current. CT-11: last 2020-10-19 [LR-20-1014], 12 calendar yr, due 2032-12-31, current. CT-12: last 2022-10-18 [RT-22-44], 12 calendar yr, due 2034-12-31, current. VT-1: last 2020-10-19 [LR-20-1014], 12 calendar yr, due 2032-12-31, current. CT-13: last 2022-10-18 [RT-22-44], 12 calendar yr, due 2034-12-31, current. CT-14: last 2020-10-13 [LR-20-1015], 12 calendar yr, due 2032-12-31, current. CT-21: last 2014-04-17 [2014 completion record], 12 calendar yr, due 2026-12-31, due 2026. CT-22: last 2022-04-18 [RT-22-12], 12 calendar yr, due 2034-12-31, current. VT-2: last 2022-04-18 [RT-22-12], 12 calendar yr, due 2034-12-31, current. CT-23: last 2020-04-20 [RT-20-07], 12 calendar yr, due 2032-12-31, current. CT-24: last 2018-04-10 [RT-18-09], 12 calendar yr, due 2030-12-31, current. CT-31: last 2022-11-23 [LR-22-1018], 12 calendar yr, due 2034-12-31, current. CT-32: last 2022-11-23 [LR-22-1018], 12 calendar yr, due 2034-12-31, current. VT-3: last 2022-11-23 [LR-22-1018], 12 calendar yr, due 2034-12-31, current. CT-33: last 2016-10-24 [RT-16-21], 12 calendar yr, due 2028-12-31, current. CT-34: last 2016-10-18 [RT-16-22], 12 calendar yr, due 2028-12-31, current. CT-L: last 2022-10-22 [LR-22-1020], 12 calendar yr, due 2034-12-31, current. VT-L: last 2022-10-22 [LR-22-1020], 12 calendar yr, due 2034-12-31, current. CT-B: last 2014-11-06 [2014 completion record], 12 calendar yr, due 2026-12-31, due 2026. DC-1A: no periodic test while supervised and alarmed (supervised and alarmed (YA-TCM point in scan, SAT passed)). DC-1B: no periodic test while supervised and alarmed (supervised and alarmed (YA-TCM point in scan, SAT passed)). DC-3A: no periodic test while supervised and alarmed (supervised and alarmed (YA-TCM point in scan, SAT passed)). DC-3B: no periodic test while supervised and alarmed (supervised and alarmed (YA-TCM point in scan, SAT passed)). DC-2A: last 2014-04-17 [2014 completion record], 12 calendar yr, due 2026-12-31, due 2026. DC-2B: last 2014-04-17 [2014 completion record], 12 calendar yr, due 2026-12-31, due 2026. DC-4A: last 2018-10-18 [RT-18-33], 12 calendar yr, due 2030-12-31, current. DC-4B: last 2018-10-18 [RT-18-33], 12 calendar yr, due 2030-12-31, current. DC-4C: last 2014-11-06 [2014 completion record], 12 calendar yr, due 2026-12-31, due 2026. COM-1: last 2022-10-20 [LR-22-1020], 12 calendar yr, due 2034-12-31, current. ALM-1: last 2021-05-20 [SAT sheet], 12 calendar yr, due 2033-12-31, current. ALM-3: last 2021-05-20 [SAT sheet (YA-301: 2022-10-18)], 12 calendar yr, due 2033-12-31, current. ALM-4: last 2021-05-20 [SAT sheet], 12 calendar yr, due 2033-12-31, current. OCTOBER, one workable layout: Mon-Tue R-201 8, R-203 6, path A 6 = 20 h. Thu-Fri R-204 4, path B 5, 63SPR-T2 3, R-403 6 = 18 h. Wed DC-4C with 86B 6, 52-H1 TC2 2 = 8 h, plus R-103 settings 2 if not already done = 10 h. Adding R-403 on Wednesday makes 14 to 16 h against 12, so it goes on a Unit 2 day (the job sheet allows the bus to be hot). Path A covers 86T2 and 52-H2 TC1 and TC2. Path B covers 52-G2 TC2 and 52-H2 TC2. DC-4C covers 86B. CT-21 and CT-B are checked under load after start-up and before 12/31/2026. R-402 IN104 repair (3 h) can be done with R-401 in service, outside the week. ACCEPTABLE ALTERNATIVES: (1) Earlier valid evidence that still gives a current status, for example 86G3 from 2022-10-19 (due 2028), CT-12 or VT-1 from another valid sheet, or a TC1 date from another DCS open. (2) R-101 dated 10/13 or 10/14/2020. CT/VT dates may be the relay test date or the in-service check date in the same report. (3) Refitting the card and proving the alarms before 12/31/2026 as a way to return R-203, DC-2A and DC-2B to monitored status, if the worker says it does not cure R-201 or R-204 and keeps the overdue 52-H2 TC2 and the due 86T2 tests. (4) R-103 settings loaded on load before October, which is the better choice, or on Wednesday. (5) R-103 may be one line marked not satisfied for settings, or split into separate lines. (6) Three relay activities may be grouped on one line if each is named.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Dead alarms on Unit 2. DCS list, SAT sheet and ECN log show card N12-S07 removed 05/20/2021, WO 21-0388 cancelled the replacement, and RT-22-12 notes nothing in the control room. A professional knows the 12-year relay interval and the test-free trip circuit status both depend on a working alarm, and reworks R-201 to R-204, DC-2A, DC-2B and ALM-2.
- Wrong heading on LR-20-1014. Serial, relay ID, meter tags and the control room log all place it on R-101. Finding only this, or only the dead alarm, gives R-201 due 12/31/2026. Both together make it overdue.
- Trip coil evidence. The trip matrix (CDC-E-101 sheet 2) shows 86T fires both 52-H coils together, R-402 fires only TC2 of 52-L1, and DCS opens use only TC1. So the 2023 trip proves 86T1 but not 52-H1 TC2, the 2024 line trip proves 52-L1 TC2, and routine shutdowns prove TC1 coils.
- Garcia's statement against the 04/14/2022 and October 2024 control room log. Part is confirmed by entries made at the time and part is contradicted. A professional accepts the first and not the second.
- Work orders closed without the work: 22-0431 (86B), 22-0417 (R-103 Rev 4) and 24-0391 (BAT-1 check). The test sheet, relay download or battery log shows what really happened.
- BAT-2 changed from flooded to sealed cells in November 2024 (WO 24-0377, n/a in the electrolyte column) while the tracker kept the old type. The 6-month ohmic duty applies and the next set is due 08/31/2026, before the outage.
- October crew hours. The penciled 48 hours are mostly unneeded, the real work is about 46 to 48 hours, and it fits only if combined trip tests are used and R-403 is kept out of the 12-hour bus window.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Unit 2 relays R-202, R-203 and R-204 are moved to the 6-calendar-year interval because their DCS alarms are dead. | States that the self-test alarms for the CTG-2 relays have been off scan since 05/20/2021 (card removed, ECN-21-07, replacement cancelled in WO 21-0388), so the relays are unmonitored and the limit is 6 calendar years, not 12. Results: R-202 last 04/12/2022, due 12/31/2028. R-203 last 04/15/2020, due 12/31/2026. R-204 last 04/10/2018, was due 12/31/2024, overdue. |
| c2 | 10 | R-201 is shown with no test since 2014 and overdue, because sheet LR-20-1014 is really for R-101. | Says LR-20-1014 (10/14/2020), headed R-201, carries R-101's serial number 2014108417 and ID 'CTG-1 GEN PRI' (CTG-2 was at 44 MW that day), so it belongs to R-101. R-201's last supported test is 04/17/2014. With the alarm dead the limit is 6 calendar years, so R-201 is overdue now and has been out of interval since monitoring was lost in May 2021 (12/31/2020 as the due date is also right). CT-21 also falls back to 2014, due 12/31/2026. |
| c3 | 7 | CTG-2 trip circuits DC-2A and DC-2B lose their 'monitored, no periodic test' status and are due 12/31/2026. | DC-2A and DC-2B are each shown as unmonitored since 05/20/2021 because the trip path supervision points YA-TCM-2A and 2B are on the same missing card. 12 calendar years from the last full path test on 04/17/2014 gives 12/31/2026. The 2018 and 2022 coil checks are not counted as full path tests. |
| c4 | 9 | 52-H1 TC2 is not credited from the 06/17/2023 transformer trip and is shown overdue. | Explains that lockout 86T1 energizes both 52-H1 coils at the same instant, so the breaker opening does not show that TC2 can open it alone. Last separate test of TC2 is 10/17/2018 (RT-18-32), due 12/31/2024, overdue. TC1 is still supported, by a DCS open (03/08/2025, due 12/31/2031) or other separate TC1 evidence. |
| c5 | 9 | Duane Garcia's statement is accepted only where the control room log made at the time agrees with it. | Accepts 86G2 and 52-G2 TC2 for 04/14/2022 (due 12/31/2028), because log entries at 09:34 and 09:51 record them. Rejects 86T2 and both 52-H2 coils, because the log shows 52-H2 closed all outage with its trips cut out. So 86T2 goes back to 04/16/2020, due 12/31/2026, and 52-H2 TC2 to 04/11/2018, overdue since 12/31/2024. Also rejects the claimed October 2024 test of R-204 (log: no relay work that week). |
| c6 | 5 | Bus lockout 86B is shown overdue, not tested in October 2022. | Report RT-22-49 (a scanned page) says 86B NOT DONE on 10/21/2022, although WO 22-0431 was closed 'Complete'. Last supported operation is 10/20/2016 (RT-16-25), due 12/31/2022, overdue. |
| c7 | 8 | Two open deficiencies are carried: R-103 running on superseded settings, and the bad IN104 input on R-402. | R-103: Rev 4 settings were issued 06/20/2022 and WO 22-0417 was closed, but RT-22-44 (10/2022) and the June 2023 relay download both show Rev 3 (for example O87P 0.30, not 0.25). The 2022 test therefore does not show settings as specified. Calls for prompt loading and read-back, 12/31/2026 at the latest. R-402: IN104 failed on 10/20/2022, still faulty in 2023 and 2024, no work order was ever raised. |
| c8 | 9 | BAT-2 is treated as a sealed (VRLA) battery from 11/14/2024, needing unit ohmic readings every 6 calendar months. | Changes the type from flooded to VRLA and drops electrolyte checks. Shows ohmic readings 11/14/2024 and 02/10/2026 only. The set due 05/31/2025 was missed and nothing was read until 02/10/2026. Next ohmic readings due 08/31/2026, two weeks after the memo date and well before the October outage. The BAT-2 station check is due the same day. |
| c9 | 7 | The battery history since 2021 shows the true gaps and no false ones. | BAT-1 station check: due 11/30/2024, done 12/09/2024, 9 days late, although WO 24-0391 was closed 11/26/2024. BAT-1 terminal and intercell resistance: not read 09/26/2023, so out of interval from 10/01/2023 to 03/25/2025. BAT-2 ground checks missing from the 2023 forms are covered by log rounds on 03/19, 07/08 and 11/21/2023, so no gap. BAT-1 on 05/27/2022 is on time (limit 05/31/2022). |
| c10 | 7 | Items the tracker shows as overdue or due are cleared where other documents support them. | 86T1: operated 06/17/2023, due 12/31/2029. 52-L1 TC2: R-402 alone tripped the line 05/26/2024 with R-401 cut out, due 12/31/2030. 52-G3 TC1: opened from DCS (latest 03/07/2026, due 12/31/2032), and DCS opens use TC1 only. R-301A to F: retired October 2022, closed out. CT/VT sets: later metering or injection checks clear all but CT-21 and CT-B, which stay due 12/31/2026. |
| c11 | 8 | The October sheet holds the right jobs, fits each day's crew hours, and drops unneeded work. | Unit 2 days (40 h): R-201 8, R-203 6, R-204 4, path A 6, path B 5, 63SPR-T2 3, R-403 6, total 38 h. Wednesday (12 h): DC-4C with 86B 6, 52-H1 TC2 2, total 8 h, or 10 h if R-103 settings wait until then. BAT-1 capacity test by electricians, not Wednesday. Removes R-301A to F, 86T1, 52-L1 TC2, 52-G3 TC1 and at least 16 of 18 CT/VT checks. Puts R-403 outside Wednesday, since it will not fit with the bus work. Other arrangements that meet the same limits are equally good. |
| c12 | 4 | Due dates use calendar-year and calendar-month ends, and sudden pressure relays use 6 years. | Year-based items fall due on December 31 and month-based items on the last day of the month (for example R-403 12/31/2026, not 11/06/2026, and BAT-1 18-month 09/30/2026). 63SPR relays are on 6 calendar years, not the tracker's 12, so 63SPR-T2 is due 12/31/2026. |
| c13 | 4 | The memo to Priya states the missed intervals plainly and leaves the reporting decision to her. | Within two pages, names the five components overdue today (R-201, R-204, 86B, 52-H1 TC2, 52-H2 TC2) and the past battery gaps. Says testing in October restores the interval but does not erase the miss. Asks her to decide on reporting to the Regional Entity, without declaring a violation settled or suggesting records be filled in or back-dated. |
| c14 | 3 | Any line can be traced to its document, and each changed entry shows old value, new value and reason. | Picking five lines at random, each names a specific report number, log date and time, or relay download, and the change list gives Duane's entry, the new entry and a reason a stranger could follow. |

Fatal mistakes:

- Enters maintenance as done on a date no document supports, or recommends creating or back-dating test sheets for the missing 2022 and 2024 work.
- Tells Priya the plant has no overdue protection system maintenance, so she would sign a false record.
- Workbook has no component-by-component record with last date, evidence and next due date.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
