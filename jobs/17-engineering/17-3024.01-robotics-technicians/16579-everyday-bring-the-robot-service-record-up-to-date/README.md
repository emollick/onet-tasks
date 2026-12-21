# Bring the robot service record up to date

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Technicians](../README.md) › everyday assignment for O\*NET task 16579

> **O\*NET task:** Maintain service records of robotic equipment or automated production systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Post five weeks of maintenance tickets to a foundry's robot service workbook, update its maintenance schedule, and issue a one-page list of upcoming work. |
|:---|:---|
| Employer (invented) | Overland Investment Castings, Fort Collins, CO |
| To hand over | Updated Excel service record and one-page PDF due list |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Robot service record, yours as of today**  
> Tuesday, January 20, 2026
>
> I'm on the new autoclave install full time from this morning, so the robot books are yours. The log is posted through ticket 3186 (12/12). The meters tab stops at 12/15. Everything since then is in the folder and needs posting.
>
> What I need:
>
> 1. **Robot_Service_Record.xlsx brought up to date** through yesterday's meter readings. Post tickets 3187 to 3207, then bring the meters, run rates, PM schedule, spares, open items and backup info into line with them. Same workbook, same tabs, keep the formulas live. Save it as `Robot_Service_Record_2026-01-19.xlsx`.
> 2. **The PM Due List for Roy Foster**, as of 1/19. Refresh the Due List tab and send it as a one-page PDF too. Roy has Saturday 2/7 as a down day for the whole plant and will build it off your list. Mark which jobs come due before 2/7 and can't wait for it.
>
> In the folder:
>
> - the workbook as I left it
> - shop tickets 3187 to 3207
> - St. Vrain's report from the shutdown visit on the dip robot
> - Monday meter readings, 12/15 to 1/19
> - Peggy's email on parts received
> - MR-07, our rules for keeping the record. Follow it. Betty pulls this workbook for the ISO audit in February.
>
> Ticket 3187 also says one of the December lines went on the wrong robot. Fix that the MR-07 way.
>
> Leave existing open items under the names they have. Put new ones under whoever has to act. Both files go in the Robot Records folder by end of day. Roy wants the list for his Wednesday morning meeting.
>
> Terry Snyder

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MR-07\_Robot\_Service\_Records.docx](inputs/MR-07_Robot_Service_Records.docx) · Word document, 38 KB
- [Parts\_received\_PTucker\_2026-01-16.eml](inputs/Parts_received_PTucker_2026-01-16.eml) · email, 1 KB
- [Robot\_Service\_Record.xlsx](inputs/Robot_Service_Record.xlsx) · Excel workbook, 52 KB
- [Shop\_Tickets\_3187-3207.pdf](inputs/Shop_Tickets_3187-3207.pdf) · PDF, 54 KB
- [St\_Vrain\_FSR-25-1148.pdf](inputs/St_Vrain_FSR-25-1148.pdf) · PDF, 35 KB
- [meter\_readings\_2025-12-15\_to\_2026-01-19.csv](inputs/meter_readings_2025-12-15_to_2026-01-19.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PM\_Due\_List\_2026-01-19.pdf](output/PM_Due_List_2026-01-19.pdf) · PDF, 29 KB
- [Robot\_Service\_Record\_2026-01-19.xlsx](output/Robot_Service_Record_2026-01-19.xlsx) · Excel workbook, 57 KB

PM\_Due\_List\_2026-01-19.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PM_Due_List_2026-01-19.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Terry,
>
> The record is posted through ticket 3207 and the 1/19 meter readings. Roy's PM Due List is done as a one-page PDF and matches the Due List tab. I can't reach the Robot Records folder from here, so both files still need to be copied there today.
>
> **For Roy: 17 jobs on the list**
> - **Before 2/7:** 11 are due before then and are shaded. Three of those are already overdue:
>   - R-04 cabinet filter, due 12/24. Filters are on the shelf.
>   - R-01 reducer grease, due 1/5. Only J4 is left.
>   - C-01 monthly, due 1/18.
> - **Two to plan early:**
>   - R-04 annual is 4 hours and due Wednesday 1/28.
>   - Tank 1 bearing and seal run out of hours about Thursday 2/5, two days before the down day. Tank 2 took 4.5 hours down.
> - **OK on 2/7:** the other 6, about 10.5 labor hours. The R-01 main board battery is one of them, and it isn't due in until 2/4.
>
> **Needs someone to act**
> - **R-02 payload:** it got the same steel fingers that tripped R-03, and no ticket shows the payload was checked. I'd do it at the monthly due Thursday 1/22 (OI-26-02, Tyrone).
> - **St. Vrain, R-01 J4:** no return visit is booked, and their quote SV-Q-0093 isn't in the folder. They say J4 is OK to run until then. It stays under your name on OI-25-07.
> - **Peggy needs these stock numbers.** All are below minimum with nothing on order:
>   - 10-101 encoder batteries, 4 on hand, minimum 8
>   - 10-104 PLC battery, 0 on hand
>   - 20-203 union seal kit, 0 on hand
>   - 20-204 jaw set, 0 on hand
>   - 60-601 UR annual kit: the last one goes to R-02, and R-03 needs one by 3/11.
>
> **Calls I made**
> - **December correction:** line 2743 is untouched. COR line 2772 puts ticket 3181 on R-03 at 9,953 hours. I dated it 1/20, the day it was posted, and it notes you found it 12/15. R-03 cups now run from 12/3 and R-02 cups from 12/15.
> - **No PM credit for part jobs:** R-01 grease, R-04 filter and the tank bearings keep their old Last done dates. What's left is in Open Items.
> - **Ticket 3202 had no meter:** I used the Monday 1/5 reading, 23,931, marked M.
> - **Down hours over two shifts:** I counted only 06:00 to 22:00, so ticket 3188 is 3.75 hours and ticket 3204 is 1.75.
> - **New open items:** shop work went to Tyrone because you're on the autoclave, and the jaw set went to Peggy. Change any that are wrong.
>
> One gap Betty may ask about: no ticket covers fitting the steel fingers on R-02 and R-03.
>
> Files are in output/:
> - Robot_Service_Record_2026-01-19.xlsx
> - PM_Due_List_2026-01-19.pdf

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

- **Nothing**. Every ticket is posted by the house rules, the wrong-robot entry is properly corrected, and dates, stock and run rates check out. The one-page list clearly tells Roy what cannot wait for February 7.
- **Nothing** (counts). Every ticket is posted, the wrong-robot line is corrected by the house rules, and stock, meters and due dates match the source papers. The one-page list clearly tells Roy which jobs cannot wait for 2/7.
- **Nothing**. All the tickets, meter readings, parts and corrections are posted as the shop's rules require. The figures check out against the source papers, and Roy's one-page list correctly shows which jobs cannot wait for February 7.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The service record is fully and correctly brought up to date, with the wrong-robot entry corrected by the shop's own rules. The one-page list shows Roy which 11 jobs fall due before the February 7 down day. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It credits only fully completed maintenance, leaving the partly done grease, air filter and tank bearing jobs open, with what is left spelled out. | It withholds maintenance credit on half-finished jobs, corrects the wrong-robot line by the rules, and tells Roy exactly what work is left. | All 21 tickets are posted by the rules, with partial jobs left uncredited and the wrong-robot entry corrected without touching the original line. |
| What holds it back | Three parts below minimum with nothing on order show only as REORDER, with no open item or note asking purchasing to buy them. | The due list packs long notes into small print, and the low spares still needing orders are not called out to anyone. | Several parts now below minimum have nothing on order, and nobody is told plainly to buy them. |
| Why this grade | Every ticket is posted by the house rules, the wrong-robot entry is corrected properly, and dates, stock and downtime check out. The one-page list tells Roy what cannot wait, with practical advice most would leave out. | Every ticket, meter, spare part and due date I checked agrees with the source papers and the shop's rules. It avoids the traps most people would hit, and Roy can plan his down day straight from the one-page list. | The downtime, run rates, stock counts and due dates I checked hold up, and the usual traps were avoided. The one-page list shows the production manager what cannot wait for February 7. Most technicians would slip somewhere here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Tickets, meters, run rates, due dates, stock and the wrong-robot correction all check out against the source papers and house rules. Roy's one-page list is accurate. The one misworded stock remark doesn't change what gets ordered.
- **Nothing** (counts). Every ticket, meter reading, part count and due date checked matches the source papers, and the December mistake was corrected by the rules. The one slip, calling a kit below minimum, still leads to the right order.
- **Nothing**. Tickets, meters, run rates, due dates, stock and the December correction all check out against the source papers and house rules. The one slip, a kit called below minimum, still leads to the right order.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says all five parts listed for Peggy are below minimum stock. The cobot annual kit (60-601) is at its minimum: one on hand, minimum one. Ordering another is still right, because R-02 will use the last one. *(fact or figure)*

The verdict: The service record is posted fully and correctly under the plant's rules, and the one-page due list clearly marks the 11 jobs that can't wait for the down day. The only slip is calling one spare kit below minimum when it is at minimum.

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
| What it does best | It posts every ticket by the plant's own rules, refusing credit for half-done jobs and correcting the wrong-robot entry without altering it. | It posts all 21 tickets by the MR-07 rules, withholding credit for part-done jobs and handling the correction, voided ticket and two-shift downtime properly. | Every ticket is posted by the record rules, with part-finished jobs left uncredited and the wrong-robot line corrected without touching the original. |
| What holds it back | The message is dense, and it says the cobot annual kit is below minimum stock when it is exactly at minimum. | The message wrongly says the last cobot annual kit is already below minimum stock, and some due-list notes are dense for a quick meeting. | The message says all five parts for Peggy are below minimum, but the cobot annual kit is exactly at its minimum. |
| Why this grade | The records follow the plant's rules and stand ready for audit. The one-page list shows Roy what cannot wait for the down day. Most technicians would miss at least one of the traps handled correctly here. | The records follow the company's rules through many easy-to-miss traps. The one-page list tells the production manager what cannot wait for the down day. Most technicians would miss at least one of these details. | The record is audit-ready and avoids traps most people would hit, such as night-time downtime and half-done jobs. Roy's one-page list shows clearly what cannot wait for the down day. The only slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Tickets 3187 to 3207 against log lines 2749 to 2771: dates, meters, parts, labor, techs, one line per asset and the VOID line all match.
- Down hours recalculated on 06:00 to 22:00 production time: all match, including 3188 at 3.75, 3204 at 1.75 and 3207 at 4.5.
- COR line 2772 against MR-07 section 4: original ticket 3181, right asset R-03, meter 9,953, old and new values stated, labor, parts and down hours blank. Line 2743 is unchanged.
- Cell-by-cell comparison with the original workbook: no posted log line was altered and the formulas are still live, with no error values.
- Run rates recalculated from the last eight RUN weeks: R-01 67.6, R-02 54.8, R-03 42.6, R-04 49.9, R-05 57.0, C-01 84.3, S-01 70.5. All match.
- PM Schedule last done date, meter and ticket against the latest credited log line for every PM ID: all agree. Part jobs R01-D, R04-E and S01-C are correctly not credited.
- Next due dates and status: exactly 17 lines are OVERDUE or DUE, and 11 fall before 2/7. The Due List tab and PDF match.
- Spares received, used, on hand and on order against tickets and Peggy's email: all correct.
- Meters tab against the CSV, and Assets backup files and dates against the tickets: all correct.
- Open items: closures, progress notes, numbering and new rows agree with the ticket follow-ups and the St. Vrain report.
- PDF: one landscape letter page, readable, nothing cut off. Labor total of 10.5 hr for 2/7 checks.
- Message claims against the workbook: one wrong statement, about stock number 60-601.

Inspector 2:

- Service Log: all 21 tickets checked against the ticket PDF. There are 23 new lines plus the COR line, numbered 2749 to 2772. Dates, meters, parts, labor and techs all match, and no earlier line was altered.
- Down hours recalculated on the 06:00 to 22:00 weekday rule: 3188 = 3.75, 3204 = 1.75, and the rest match. The Downtime tab totals are right (Dec 10.5, Jan 14.25).
- Wrong-robot correction: line 2743 is untouched. The COR line is under ticket 3181 on R-03 at 9,953, with labor, parts and down hours blank. R02-C and R03-C are both put right.
- Meters: all 35 new readings match the CSV, with the right RUN or SHUTDOWN flags.
- Run rates recalculated over the last 8 RUN weeks: 67.6, 54.8, 42.6, 49.9, 57.0, 84.3, 70.5. All match the Assets tab.
- PM Schedule: formulas are intact. Credits agree with the tickets. R01-D, R04-E and S01-C are correctly left uncredited because the work was only partly done.
- Due List: the 17 OVERDUE or DUE lines match the schedule, in date order. The split of 11 before 2/7 and 6 OK on 2/7 is right, and so are the 10.5 hr total and the weekdays quoted.
- PDF: one landscape page, readable, and it matches the Due List tab.
- Spares: received and used quantities agree with Peggy's email and the tickets. On-hand and REORDER formulas are live and correct.
- Open Items: existing owners are kept, closures and dates match the tickets, and every ticket follow-up is covered.
- Backup names and dates on the Assets tab match the newest backups on the tickets.
- Message claims checked against the files. One is wrong, on stock 60-601.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Service Log: 24 new lines, 2749 to 2772. Tickets 3187-3207 give 23 (3193 and 3195 cover two assets each, 3192 is one VOID line) plus one COR line. The COR line is under ticket 3181, asset R-03, and corrects line 2743: the 12/3/25 cup and filter change was on R-03 at 9,953 hrs, not R-02. Line 2743 itself stays as posted. Ticket 3202 has no meter, so it takes the 1/5 Monday reading, 23,931, source M.
   - The work **agrees**
2. Down hours, counting only Mon-Fri 06:00-22:00: 3187 0.75, 3188 3.75 (overnight), 3189 1.25, 3191 2.25, 3194 0.5, 3200 1.75, 3201 2.25, 3202 1.0, 3204 1.75 (overnight), 3205 2.5, 3206 0.5, 3207 4.5, all others 0. Downtime tab totals: December 2025 10.50, January 2026 14.25.
   - The work **agrees**
3. PM lines credited: R02-C (3187); R04-C, R04-F (3189); C01-A, C01-D (3190); R05-G (3191); R02-A, R03-A (3193); R04-A, R05-A, R05-E (3195); R01-C, R01-H (3196); R01-A, R01-B, R01-E (3197); S01-A, S01-B (3198); C01-B, C01-C, C01-E (3199); R03-D (3200); R04-G (3201); R05-F (3203); R01-F (3205). The correction moves R03-C to 12/3/25 at 9,953 hrs, so it next falls due 3/6/26 and is off the list.
   - The work **agrees**
4. PM lines NOT credited because only part was done: R01-D reducer grease (J4 left, plug seized, per FSR-25-1148), R04-E cabinet filter (blown out, not replaced, 3195), S01-C turntable bearings and seals (tank 2 only, 3207). Last-done dates stay at 1/5/23, 6/24/25 and 1/3/25, with the rest carried as open items.
   - The work **agrees**
5. Run rates, average of last eight RUN weeks to 1/19/26 (weeks ending 12/29 and 1/5 are SHUTDOWN and left out): R-01 67.6, R-02 54.8, R-03 42.6, R-04 49.9, R-05 57.0, C-01 84.2, S-01 70.5 hr/wk.
   - The work **differs, and the work is right**: C-01 averages exactly 84.25, which rounds normally to the work's 84.3, not 84.2. The other six match.
6. Due List as of 1/19/26, through 3/2/26, has 17 lines. Overdue: R04-E 12/24, R01-D 1/5 (J4 only, about 3 hrs, St. Vrain brings parts), C01-A 1/18. Due before 2/7: R02-A and R03-A 1/22, R04-A and R05-A 1/23, R04-B 1/28, R01-A and S01-A 2/2, S01-C 2/5 (tank 1 only). On or after 2/7: R02-B 2/11, R02-D 2/12, S01-D 2/13, R01-G 2/16, R05-B 2/25, R02-C 2/26. So 11 lines come due before the down day.
   - The work **agrees**
7. Spares: REORDER on 10-101 D cells (4 on hand, min 8), 10-102 CMOS battery (0, PO 5527 promised 2/4), 10-104 PLC battery (0), 20-203 union seal kit (0), 20-204 jaw set (0). Other on-hand figures include 20-201 cups 22, 30-302 filters 4, 50-503 bearing 1, 50-504 seal 1. PO 5519 and 5523 cleared from On order. The CMOS battery for R01-G is the only listed part not in stock on 1/19.
   - The work **agrees**
8. Open Items: close OI-25-10 jacket (3197), OI-25-11 carrier 14 (3204) and OI-25-12 SMB battery (3189). Keep open with progress notes OI-25-07 grease (J4 left), OI-25-08 bollard (second hit, 3206) and OI-25-09 A6 weep (no worse, 3195). Add R-04 filter, R-01 J3 grease re-sample (870 ppm), S-01 tank 2 bearing (opened 3198, closed 3207), R-02 payload check, R-01 jaw set, S-01 tank 1 bearing and seal. Newest backups on Assets: R01\_2025-12-30, R03\_2026-01-05, R04\_2025-12-17, R05\_2026-01-09, C01\_2026-01-02; R-02 unchanged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
