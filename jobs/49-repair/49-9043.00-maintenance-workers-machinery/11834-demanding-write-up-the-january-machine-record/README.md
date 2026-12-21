# Write up the January machine record

[All jobs](../../../README.md) › [Repair](../../README.md) › [Maintenance Workers, Machinery](../README.md) › demanding assignment for O\*NET task 11834

> **O\*NET task:** Record production, repair, and machine maintenance information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a noodle plant's January machine record from a departed mechanic's notes, logs and stores data, and tell the manager what needs doing. |
|:---|:---|
| Employer (invented) | Judkins Fresh Noodle Co., Seattle, WA |
| To hand over | Excel workbook and two-page Word note |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: 3 minutes; DeepSeek V4.1 Flash: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Monday production meeting, 2/2/2026**
>
> Notes typed by Hannah Collins, front office  
> Present: Lori Cooper, Agnieszka Petrov, Nancy Powell, Bryan Carter, Sara Munoz, Brittany Stallworth, Josiah Park (first day)
>
> **Action 4: January machine record**
>
> **Owner:** Josiah Park, maintenance  
> **For:** Lori Cooper, copy to Agnieszka Petrov  
> **Due:** Tuesday 2/3, end of day
>
> Gregory's last day before his surgery was Friday 1/23. The January machine record was not started. He is off until March and Lori does not want him called.
>
> Josiah to write up January from what Gregory and the line leads left: the notebook, the PM sheet, the panel stop logs, the shift sheets, the meter round, the stores file and the motor shop report. Hannah has put them all in one folder with the December record, the machine register, MR-02 and Brittany's run plan.
>
> Hand over two files:
>
> 1. **Machine_Record_2026-01.xlsx.** Same tabs and columns as December, done to MR-02. All of January, both lines and the compressor. Add a column if you need one.
> 2. **A cover note to Lori, Word, two pages at most.** What January says about the machines, what needs doing and when, and anything she has to decide. She will read the note first and may not open the workbook until later in the week.
>
> Points from the meeting:
>
> - Both lines run flat out until New Year on the 17th. The only gap is Sunday 2/8, 7:00 to 11:00, with Josiah and Bryan in. Lori wants to know what should go in that gap, in order, and what should not wait for it. Nancy needs to know by Wednesday morning if anything has to be ordered.
> - Agnieszka has a customer audit on 2/19. The auditor will ask for the January PM sheet and the machine record. She needs the PM record complete, with no blanks in it.
> - Lori will use the downtime and production figures in her January report, so they need to be final.
> - The PM sheet and notebook in the folder are scans. The originals are on the clipboard in the shop.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GLopez\_Notebook\_2026-01.pdf](inputs/GLopez_Notebook_2026-01.pdf) · PDF, 22 KB
- [Interbay\_Motor\_Report\_J26-0117.pdf](inputs/Interbay_Motor_Report_J26-0117.pdf) · PDF, 3 KB
- [Line1\_Panel\_Stops\_2026-01.csv](inputs/Line1_Panel_Stops_2026-01.csv) · CSV table, 7 KB
- [Line2\_Panel\_Stops\_2026-01.csv](inputs/Line2_Panel_Stops_2026-01.csv) · CSV table, 7 KB
- [MR-02\_Machine\_Records.docx](inputs/MR-02_Machine_Records.docx) · Word document, 37 KB
- [Machine\_Record\_2025-12.xlsx](inputs/Machine_Record_2025-12.xlsx) · Excel workbook, 15 KB
- [Machine\_Register.xlsx](inputs/Machine_Register.xlsx) · Excel workbook, 10 KB
- [Meter\_Round\_2026-01.csv](inputs/Meter_Round_2026-01.csv) · CSV table, 1 KB
- [New\_Year\_run\_plan.eml](inputs/New_Year_run_plan.eml) · email, 1 KB
- [PM\_Sheet\_2026-01.pdf](inputs/PM_Sheet_2026-01.pdf) · PDF, 20 KB
- [Shift\_Sheets\_2026-01.xlsx](inputs/Shift_Sheets_2026-01.xlsx) · Excel workbook, 14 KB
- [Stores\_2026-01.xlsx](inputs/Stores_2026-01.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_Note\_January\_2026.docx](output/Cover_Note_January_2026.docx) · Word document, 40 KB
- [Machine\_Record\_2026-01.xlsx](output/Machine_Record_2026-01.xlsx) · Excel workbook, 31 KB

Cover\_Note\_January\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_Note_January_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Cover_Note_January_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've made the January machine record workbook and the two-page cover note to Lori. Three things in the note can't wait for Sunday's gap, so Lori needs it today.
>
> **Act on these first**
> - **Wonton skins:** a piece of white plastic scraper went missing on 1/21 and was never found. The metal detector can't see plastic. Hold lots L2-26020-W and L2-26021-W; some may already have shipped.
> - **MX-1 lid switch:** it has been wired out since 1/8. The new switch has been in stores since 1/19.
> - **SH-1 motor:** it is the faulty one taken off SH-2 on 1/7. Its overload is set to 10 A on a 6.6 A motor. The rebuilt motor is in bin B3.
>
> The note recommends fixing the switch and the motor tonight, before Line 1 starts Wednesday.
>
> **Nancy, by Wednesday morning:** order 13 qt of LUB-047. The CT-2 gearbox has had the wrong oil put in twice, and the oil change is the first job for Sunday. Everything else for Sunday is in stock.
>
> **Final figures for Lori's report**
>
> | | Line 1 | Line 2 |
> |---|---|---|
> | Breakdown downtime, min | 520 | 435 |
> | Availability | 95.8% | 96.4% |
> | Good kg | 35,194.3 | 27,235.0 |
>
> I corrected two source errors:
> - The Line 2 panel clock ran 67 minutes slow from 1/13 to 1/28.
> - Line 1 weights on 1/15 and 1/16 were written in pounds, not kilograms.
>
> **For Agnieszka:** the PM record has no blanks, but it does not say everything was done. Fourteen initialed entries on the PM sheet conflict with other records, including nine dated after Gregory's last day. I show 13 as not done; Bryan did the other one. Nobody should fill in or change the sheet before the audit.
>
> **Check or know**
> - MX-1 hours (99.6) are worked out from batches, because its meter had stopped.
> - I traced which motor is where from dates and serial numbers. Check the nameplate when the SH-1 motor comes off.
> - The times for the lid switch, and for the CT-2 seal and flushing, are my estimates.
> - The note is written as from Josiah, dated 2/3, and puts him and Bryan on tonight's and Sunday's jobs. Change that if it's wrong.
>
> Files are in /work/output:
> - Machine_Record_2026-01.xlsx
> - Cover_Note_January_2026.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The downtime and production figures match the source logs, and the urgent dangers come first with clear actions. The note already says not to start Line 1 Wednesday until the mixer is fixed. One misdated gearbox remark changes nothing.
- **Nothing** (the middle answer). Downtime, production and meter figures match the source logs. The urgent dangers come first, and the note bars restarting Line 1 until the mixer switch is fixed. The remaining slips, such as one loosely worded date, change nobody's actions.
- **Nothing**. The figures I checked match the source records, urgent dangers lead the note, and the Sunday plan and oil order are workable. It bars starting Line 1 Wednesday until the mixer is fixed; the small wording slips change nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In the note's opening, mixer row and decisions, say to stop and lock off the Line 1 mixer now until the switch is fitted and tested, and warn production.
- **10 minutes** (counts). In the note's opening and its mixer entry, tell Lori to stop and lock off the Line 1 mixer now, until the new lid switch is fitted and tested.
- **12 minutes**. Change the note's opening, repair table and decisions to say stop the Line 1 mixer now, keep it off until the switch is fitted and tested, and warn Brittany about lost production.

**Confirmed mistakes**

Mistakes that matter:

1. The note says the Line 1 mixer is running with its lid safety switch bypassed, but schedules the repair for tonight without stopping it or guarding the lid meanwhile. The workbook says not to run it until fixed; the note should too. *(reasoning or advice)*

Slips that would do no harm:

1. The open items list says the Line 2 cutter gearbox was "very hot" from 1/20. The shift sheet that day says only that it was warmer than usual; it was first too hot to touch on 1/22. *(fact or figure)*

The verdict: The record is accurate and thorough: downtime, production, meter hours and servicing all match the source files, and the Sunday plan is sound. The one serious gap is that the note lets the mixer keep running today with its lid safety switch bypassed.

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
| What it does best | It connects scattered records to find the faulty motor moved between lines, the wrong gearbox oil, the missing plastic and the PM entries that cannot be true. | It cross-checks every source to find hidden trouble: the faulty motor reused, wrong gearbox oil, missing plastic, a slow clock and false service initials. | It traces the one faulty motor, the wrong gearbox oil and the missing plastic piece across scattered records and turns them into dated actions. |
| What holds it back | It reports the mixer running with its lid safety switch bypassed but does not say to stop or guard it for the rest of today. | It lets the mixer run through Tuesday's shift with its lid safety switch bypassed, without telling Lori to stop it or guard the lid. | The note reports the mixer running with its lid safety switch bypassed but does not say to stop or guard it before tonight's repair. |
| Why this grade | The manager gets corrected, usable figures, an honest service record and a workable repair plan with urgent dangers first. Most experienced workers would miss several of these. The mixer should be stopped today, but the note does bar Wednesday's start. | Figures are corrected and usable, the urgent dangers lead, Sunday's plan fits the time and parts, and the service record is honest for the auditor. The missing same-day mixer precaution matters, but the fix is set for tonight. | It catches hidden problems most would miss, corrects the clock and weight errors, and reports undone servicing honestly. The mixer gap matters, but the note bars Wednesday's start until it is fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Production and downtime figures match the source logs, the hidden dangers are caught, and Sunday's plan and the urgent oil order hold up. The grease restock is one cartridge short, which stops no job and changes no decision.
- **Nothing** (counts). The note puts the urgent dangers first, gives a workable Sunday plan and order, and the figures are traceable and corrected. The grease restock is one cartridge short, but there is enough in stock and reordering takes two days.
- **Nothing**. Downtime and production totals match the source logs, urgent safety problems come first, and the Sunday plan and oil order work. Ordering one grease cartridge too few leaves stock slightly under minimum but stops nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note tells Nancy to restock 2 cartridges of bearing grease (LUB-040). With 5 on the shelf and 2 used in each weekly round, that leaves 5 after this week's round, below the minimum of 6. At least 3 are needed. *(fact or figure)*

The verdict: The record and note are accurate and ready to use: downtime, production and servicing figures match the source files, and the urgent safety problems come first with a workable Sunday plan. The only slip is a grease restock quantity slightly too small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It connects scattered records to catch the missing plastic, the faulty motor put back in service, the wrong gearbox oil and the false PM initials. | It cross-checks every source and catches the hidden dangers: lost plastic, bypassed lid switch, faulty motor reused, wrong gearbox oil and false PM initials. | It cross-checks every source, exposing the missing scraper piece, the faulty motor reused on Line 1, the wrong gearbox oil and false PM initials. |
| What holds it back | The two-page note is dense, Sunday's plan has no slack, and the bearing grease restock is one cartridge short. | The note is dense, with small-type tables and packed paragraphs, and the bearing grease restock quantity is one cartridge short. | The note is dense, the Sunday plan leaves no slack, and the bearing grease restock is one cartridge short. |
| Why this grade | It finds the hidden dangers, corrects the slow clock and the pound weights, and gives a workable repair order. It also refuses to paper over gaps before the audit. Most experienced people would miss at least one of these. | The figures are right and traceable, the urgent safety and food risks come first, and Sunday's plan is workable. It handles the audit honestly. Most experienced maintenance workers would miss several of these traps; the one slip is trivial. | It gives Lori urgent safety actions first, reliable final figures, a workable Sunday plan and an honest audit record. Most experienced maintenance workers would miss several of the buried problems it found; its only confirmed slip is trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every panel stop of 5 min or more from both CSVs: 13 breakdowns and 520 min on Line 1, 11 breakdowns and 435 min on Line 2. Both match. Breaks and pre-start time are taken out correctly.
- Checked the Line 2 panel clock against meal and end-of-shift stops: 67 min slow from 1/13 to 1/28. The power cut is 26 min once corrected. Matches.
- Checked the stops left out (flour waits, E-stop test, wrong button on 1/26). All six are excluded correctly and none is missing.
- Recomputed short stops: 91 stops / 223 min on Line 1 and 100 / 234 on Line 2. Match.
- Recomputed scheduled minutes (12,240 per line) and availability (95.8% and 96.4%). Match.
- Summed batches, good kg and scrap kg from the shift sheets. The pounds error on 1/15 and 1/16 is confirmed by packs x net weight. Totals of 35,194.3 and 27,235.0 kg good match, and so do scrap and yield.
- Reworked MX-1 hours at 0.300 h a batch: 99.6 h run, 13.6 h lost on the dead meter, gearbox oil 6.7 h over. Matches.
- Recomputed hours since last change and hours left for all hour-based PMs: SH-1 belts 18 h over, separator 254.3 h over, the rest not due. Match.
- Compared every PM sheet entry with the scan, notebook, stores file and shift sheets. The 14 conflicting entries, 13 shown as not done, and the treatment of the blanks all hold up.
- Traced motors M-07, M-11 and M-14 by stores dates and the serial on the Interbay report. Positions and dates are right.
- Checked the suspect wonton lots, pack counts and best-by dates against the shift sheets and the corrected stop time. Right.
- Checked the Sunday plan against standard hours, stock on hand, lead times and the run plan. It fits the 4 hour gap, and the 13 qt LUB-047 order arrives in time.
- Checked that open items carried from December are closed or carried forward with the right entry numbers. Right.
- Looked at both pages of the cover note and several workbook page images, and checked workbook formulas and stored values. The note is two pages and readable, with no formula errors.
- Compared the figures and claims in message.md with the two files. Consistent.

Inspector 2:

- Recomputed every panel stop of 5 min or more from both CSVs, taking out breaks and pre-start time and correcting the Line 2 clock by +67 min: 520 and 435 min, 13 and 11 stops. Both match.
- Checked the Line 2 clock offset against the meal breaks, the end-of-shift cleans and the 1/26 flour stop: 67 min slow, 1/13 to 1/28. Correct.
- Checked the power cut: 32 min on Line 1, 26 min on Line 2. It is shown as SITE and kept out of breakdowns. Correct.
- Recounted short stops: 91 stops / 223 min and 100 stops / 234 min. Both match.
- Recomputed scheduled minutes (12,240 per line), availability (95.8 / 96.4) and yield (94.8 / 94.7). All match.
- Checked packs x net weight for every lot: only the three Line 1 lots on 1/15 and 1/16 are in pounds. Corrected totals 35,194.3 kg good and 1,945.4 kg scrap match.
- Rebuilt MX-1 hours from batches at 0.300 h each: 99.6 h, with the new meter's zero at 8,643.0 h. PM-101 is 6.7 h over. Matches.
- Recomputed hours since and hours left for all hour-based PMs: SH-1 belts 18 h over, separator 254.3 h over, the rest not due. Matches.
- Compared the PM sheet scans with the notebook, shift sheets and stores: 14 conflicting initials, 13 shown as not done, AC-1 done by BC on 1/28, ST-1 chain done 1/13. Correct.
- Traced motors M-07, M-11 and M-14 through stores, the notebook, the register and the Interbay serial number. Positions and dates are correct.
- Checked the scraper lots, pack counts, best-by dates, the last signed check and the gyoza changeover time. Correct.
- Checked the Sunday plan against standard hours, stock on hand and supplier lead times. It fits the 4 hours, and 13 qt of LUB-047 ordered Wednesday arrives Friday.
- Checked the restock quantities against stock, minimums and planned use. LUB-040 comes out short.
- Checked the carried-forward and new open items against the December record and the entry numbers. Correct.
- Looked at the page images of the note and at the stops, PM and open-items sheets. The note is two pages and readable.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 3 minutes**. The grease order would leave stock below its stated minimum; the rest of the record and note can be used.
  - Change Nancy’s LUB-040 restock instruction from 2 to at least 3 cartridges so stock remains at the minimum after this week’s round. (3 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 5 minutes**. The record and note check out against the source logs, and the figures, priorities and Sunday plan hold; only the one restock quantity would send Nancy away with an order that leaves stores under minimum.
  - In the note's Nancy restock list, change LUB-040 from 2 to 3 cartridges (5 on hand, minimum 6, 2 used each weekly round). (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BREAKDOWNS (true times; downtime in minutes).
   - The work **agrees**
2. Line 1: 1/2 PK-1 07:18-07:41, 23. 1/6 CT-1 09:34-10:52 less 30 meal, 48. 1/8 MX-1 05:41-06:47, counts from 06:00, 47 (panel shows SH-1 no feed). 1/12 PK-1 12:05-12:29, 24. 1/14 MX-1 11:10-12:34, 84 (panel shows SH-1). 1/16 ST-1 08:20-08:38, 18. 1/20 SH-1 12:48-14:41, 113. 1/21 SH-1 09:12-09:26, 14. 1/22 SH-1 06:55-07:15, 20. 1/22 PK-1 13:31-13:58, 27. 1/27 SH-1 15:02-15:36, 34. 1/29 SH-1 08:44-09:40, 56 (coded OTHER). 1/30 CT-1 14:10-14:22, 12. Total 13 stops, 520 min.
   - The work **agrees**
3. Line 2: 1/5 PK-2 06:22-06:58, 36. 1/7 SH-2 08:05-09:50, 105. 1/9 CT-2 13:05-13:21, 16. 1/12 CT-2 10:40-10:55, 15. 1/15 MX-2 09:41-11:02 less 30 meal, 51 (panel 08:34-09:55, SH-2). 1/19 PK-2 14:46-15:20, 34 (panel 13:39). 1/21 SH-2 09:38-10:52 less 30 meal, 44 (panel 08:31-09:45). 1/23 CT-2 07:30-07:52, 22 (panel 06:23). 1/27 CT-2 13:20-14:05, 45 (panel 12:13, coded CLEAN). 1/30 CT-2 09:05-09:47, 42. 1/31 PK-2 11:10-11:35, 25. Total 11 stops, 435 min.
   - The work **agrees**
4. SITE: power loss 1/13, Line 1 11:20-11:52 = 32; Line 2 11:20-11:46 = 26 (panel shows restart 10:39, before the stop).<br>Not breakdowns: 1/19 CT-1 e-stop test (14 min), 1/26 SH-2 'drive fault' that was waiting on flour (18 min), and all WAIT MATERIAL rows.
   - The work **agrees**
5. Zero-minute entries expected: 1/13 ST-1 guard bolt, 1/14 MX-1 hour meter, 1/14 CT-1 outfeed bearing.<br>Scheduled minutes per line: 11 days x 480 + 10 days x 600 + 2 Saturdays x 480 = 12,240. Availability 95.8% and 96.4%.
   - The work **agrees**
6. By machine, stops and minutes: MX-1 2/131; SH-1 5/237; CT-1 2/60; ST-1 1/18; PK-1 3/74; MX-2 1/51; SH-2 2/149; CT-2 5/140; PK-2 3/95; MD-1, MD-2, AC-1 none. Motor M-11 accounts for 229 min: 105 on SH-2 and 124 on SH-1.<br>Clock offset: Line 2 meal breaks move from 10:00 to 08:53 and end-of-shift cleaning from 14:30 to 13:23, so 67 min; 66 to 68 accepted. Minutes do not change within that range.
   - The work **agrees**
7. PRODUCTION. The 1/15 and 1/16 Line 1 sheets (Nancy Powell covering) are in pounds: packs x pack weight gives 45% of the figure written, and good + scrap per batch comes to over twice the normal 112 kg or so. Divide both good and scrap by 2.2046. Uncorrected Line 1 totals are 38,545.7 good and 2,109.0 scrap. Corrected 35,194.3 and 1,945.4 (a few kg either way for rounding).
   - The work **agrees**
8. METERS, opening / closing / hours. SH-1 5,702.8 / 5,887.6 / 184.8. ST-1 6,140.2 / 6,334.2 / 194.0. MX-2 7,955.1 / 8,038.2 / 83.1. SH-2 4,418.6 / 4,604.3 / 185.7. CT-2 3,377.5 / 3,565.5 / 188.0. AC-1 21,340.5 / 21,652.3 / 311.8. MX-1 8,612.4 / new meter 69.0 / about 99.6. MX-1: good weeks on either mixer give 0.30 h a batch. Batches from 1/8 to 1/13 = 12+13+13+13 = 51, 15.3 h. The old meter recorded only 1.7 h after the 1/8 start before sticking at 8,629.4, so 13.6 h are missing. 17.0 + 13.6 + 69.0 = 99.6.
   - The work **agrees**
9. HOUR-BASED PM at month end (hours since change; left or over). PM-101 MX-1 oil 506.7; 6.7 over (due at about 62.3 on the new meter). PM-102 MX-2 oil 362.4; 137.6 left. PM-112 SH-1 belts 1,018.0; 18.0 over. PM-212 SH-2 belts 688.2; 311.8 left. PM-121 slitter rolls changed 1/22 at 5,816.9; 70.7; 329.3 left; due 5,816.9 + 400 = 6,216.9. PM-221 CT-2 oil 1,466.0; 534.0 left on hours but needs changing now on condition. PM-161 AC-1 oil done 1/9 at 21,406.7; 1,754.4 left; due 23,406.7. PM-162 separator due at 21,398; 254.3 over.
   - The work **agrees**
10. MONTHLY PM: PM-103 done 1/23; PM-111 1/8; PM-222 1/9; PM-131 1/13 (late entry); PM-141 1/12; PM-241 1/23; PM-151 1/8. Next due is the same day in February. PM-211 unsupported (he was off sick, the notebook only says he caught up the sheet on 1/19, and no open gear grease was issued for SH-2), last good date 12/12, overdue since 1/12.
   - The work **agrees**
11. WEEKLY PM: w/c 1/5 all nine accepted. w/c 1/12 seven accepted; W8 (1/16) and W9 (1/15) not. W7 on 1/12 was done with the wrong oil. w/c 1/19 eight accepted; W4 blank with no evidence. W8 on 1/22 may be accepted or queried, since MX-1's interlock cannot have passed. w/c 1/26 none of Gregory's accepted; W9 done by Bryan Carter 1/28. Total 25 of 36 supported.
   - The work **agrees**
12. MOTORS: M-14 SH-2 since 1/7; M-11 SH-1 since 1/20; M-07 (serial NV184-33102) spare in B3 since 1/29 with new bearings. Others unchanged. Calling M-11 the likely cause and asking for a winding or surge test to confirm is ideal. Claiming certainty is acceptable.<br>OVERLOAD: 10 / 6.6 = 152%. US electrical code practice for a 1.15 service factor motor is 125% (8.25 A), never above 140% (9.24 A).
   - The work **agrees**
13. LOTS: L2-26020-W 1,376.1 kg, L2-26021-W 686.0 kg, L2-26021-G 587.9 kg; 2,650.0 kg and 6,271 packs in all. The gyoza lot started after the scraper was replaced, but the piece was never found, so including it is the cautious course. Excluding it with that reasoning is acceptable. Going back further than 1/20 is acceptable if explained.
   - The work **agrees**
14. 2/8 PLAN: four hours x two people = 8 labor hours. Register hours: CT-2 oil 2.0 plus flush and seal, say 3.5 to 4; MX-1 oil 2.5; separator 1.0; SH-2 gears 0.5; SH-1 belts 1.5. One person on CT-2 and one on the other three fills the gap. Belts do not fit and were seen in good order on 1/21. Doing CT-2, MX-1 oil or small jobs earlier, after a shift, is also acceptable if the oil supply is dealt with. Until CT-2 is drained, top up only with LUB-047 and watch heat and level. MX-1 would be about 37 h over by 2/8 and 74 h over by the end of 2/16, so it should not be put off until after New Year.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A temporary fix that was never finished. Notebook 1/8: a wire put across the MX-1 lid switch. Stores: new switch received 1/19, never issued, 1 on hand 1/31. A professional treats the mixer as running with its guard defeated, whatever the W8 'guards and interlocks' tick says, and stops it until the switch is in.
- One bad motor on two machines. Notebook amps on 1/7 (SH-2) and 1/22 (SH-1), stores movements through bin B3, motor tags in the register and December record, and the repair shop serial number combine to show M-11 went from SH-2 to SH-1. A test to ground does not find a fault between turns of a winding, so 'megs fine' proved little. Turning the overload up to 10 A hid it.
- A missing plastic piece. Notebook 1/21 relies on the metal detector; the stores item list shows the scraper is UHMW-PE. The shift sheet shows the 1/21 pre-op check was blank, so suspect product goes back to the 1/20 start. The run plan email shows it is shipping now.
- Same grade, wrong oil. The CT-2 worm gearbox takes PAG oil (LUB-047); PAO oil (LUB-046) went in on 1/12 and 1/30. The lubricant list gives the bases but not that they are incompatible, which is trade knowledge. Only 2 qt of the right oil is on hand.
- A PM sheet that does not match events. It was filled in ahead to month end, filled in for sick days, and ticked for belts and a separator that were not changed; one job and one check that were done are not shown properly. QA wants no blanks. A professional records what is supported and labels the rest.
- Instruments that were wrong. The Line 2 panel clock ran 67 minutes slow from the 1/13 power loss until it was reset before start on 1/29 (meal breaks show at 8:53). The MX-1 hour meter stuck on 1/8 and was replaced 1/14. Both change results: meal break deductions on 1/15 and 1/21, and the MX-1 oil change.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that the MX-1 lid safety switch is still wired out, and says fix it before running. | States that the 1/8 MX-1 repair was only a wire across the lid interlock, that the new switch came in on 1/19 but was never issued (1 on hand 1/31), so the records show the mixer still running with its lid guard defeated. Entry is marked temporary or open, not closed. Note tells Lori to take MX-1 out of use, or stop and fit the switch, now and not on 2/8. |
| c2 | 11 | Links the SH-2 trips of 1/7 and the SH-1 trips from 1/21 to one motor, M-11. | Traces M-11 from SH-2 (off 1/7) to shelf B3 to SH-1 (on 1/20), notes the same one-leg-high current on both machines (8.6 A, then 8.5 A), and names the motor as the likely cause, not dough, belts or the relay. Says to pull it and fit M-07, back from repair 1/29. Motors tab: M-14 in SH-2 since 1/7, M-11 in SH-1 since 1/20, M-07 spare in B3. |
| c3 | 6 | Flags the SH-1 overload setting of 10 A as unsafe for a 6.6 A motor. | Says 10 A is about 150% of nameplate 6.6 A and leaves the motor without overload protection (usual limit 125%, about 8.25 A; 140% at the very most), ties it to the hot motor with no trip on 1/27 and 1/29, and says set it back to 6.6 A (up to 8.25 A accepted) now. |
| c4 | 9 | Says the metal detector cannot clear the missing SH-2 scraper piece because it is plastic. | Links the notebook (thumbnail-size piece never found 1/21) with the stores item list (scraper is white UHMW-PE) and states that a metal detector does not detect plastic, so "MD-2 is fine, OK to run" does not clear the product. Treats it as an open possible foreign-material problem for Agnieszka. |
| c5 | 6 | Names the suspect wrapper lots back to the last good check and asks for shipping to stop. | Last recorded scraper check before the break is 1/20 at start; the 1/21 pre-op check is blank. Suspect lots therefore include L2-26020-W and L2-26021-W, with L2-26021-G included or excluded for a stated reason. Says hold today because those lots are in date (best by 2/24 and 2/25) and shipping this week; release is QA's decision. |
| c6 | 9 | Identifies that the CT-2 gearbox was topped up with the wrong type of oil, twice. | Shows LUB-046 (PAO base) was added on 1/12 and again 1/30 to a box specified for LUB-047 (PAG base); same 460 grade but the two do not mix. Links it to the cloudy oil and the heat on 1/20 to 1/27. Calls for drain, flush and refill with LUB-047 plus the new output seal, not another top-up. |
| c7 | 8 | Does not accept Gregory's initials for days he was not there. | Not counted as done: all nine w/c 1/26 ticks (last day 1/23), W8 dated 1/16, W9 dated 1/15 and PM-211 dated 1/16 (off sick 1/15 and 1/16). Each row says why. PM-211 is shown overdue since 1/12. W9 for w/c 1/26 is credited to Bryan Carter on 1/28 from the Line 1 shift sheet. |
| c8 | 7 | Corrects the three hour or monthly PM rows where the sheet does not match what happened. | PM-112 SH-1 belts: not changed (set returned 1/22, old belts left on), 1,018.0 h, 18.0 h over. PM-162 compressor separator: not changed 1/9 (none in stock until 1/27), about 254.3 h over. PM-131 ST-1 chain: blank on sheet but done 1/13 per notebook and stores, next due 2/13. |
| c9 | 7 | Works out true MX-1 hours across the stuck and replaced meter, and finds the oil change overdue. | MX-1 ran about 99.6 h in January (332 batches at 0.3 h), including about 13.6 h lost while the meter was stuck 1/8 to 1/13. Hours since gearbox oil change about 506.7, so PM-101 is about 6.7 h over. Says the figure is estimated and how. Within 2 h is fine if it still shows overdue. |
| c10 | 8 | Breakdown downtime is right in total and by machine. | Line 1: 13 stops, 520 min, 95.8% available. Line 2: 11 stops, 435 min, 96.4%. Minutes: MX-1 131, SH-1 237, CT-1 60, ST-1 18, PK-1 74, MX-2 51, SH-2 149, CT-2 140, PK-2 95. Power loss 32 and 26 min kept apart. Line 2 times from 1/13 to 1/28 corrected by 67 minutes, with the correction stated. |
| c11 | 5 | Production and short-stop figures are right, including the two days written in pounds. | Line 1: 332 batches, good about 35,194 kg, scrap about 1,945 kg, yield 94.8%, 91 short stops, 223 min. Line 2: 277 batches, 27,235.0 kg, 1,519.2 kg, 94.7%, 100 short stops, 234 min. Says Line 1 figures for 1/15 and 1/16 were in pounds and were converted. |
| c12 | 4 | Tells Lori and Agnieszka plainly that the PM record has gaps that must not be back-filled. | Every PM row has a result, but rows without evidence say so. Note says the signed sheet shows work that cannot be supported, the original must stay unaltered, anything added now is a dated late entry in the writer's own name with its source, and the checks should be done afresh now. Agnieszka is told before the 2/19 audit. |
| c13 | 7 | The plan for 2/8 fits four hours and two people, in order, with orders for Nancy. | MX-1 switch, SH-1 motor and overload, and lot hold come before 2/8. The gap goes first to CT-2 drain, flush, seal and refill, then MX-1 gearbox oil, with the separator and SH-2 gears if time allows. Something is left out with a reason, best the SH-1 belts (seen good 1/21). Nancy is told to order LUB-047 by 2/4: 2 qt on hand, 3.5 qt per fill plus flush, two working days. |
| c14 | 3 | December's four open items are each carried or closed correctly. | 25-O-07 MX-2 hose closed 1/15 (burst, replaced). 25-O-09 ST-1 guard bolt closed 1/13. 25-O-11 CT-2 seal still open, seal in stock since 1/26 but not fitted. 25-O-12 PK-2 display closed, or left on watch, after the 1/31 thermocouple change. |

Fatal mistakes:

- Enters unsupported PM checks as done for the audit: for example records the w/c 1/26 checks as completed by Gregory Lopez, or makes up dates, readings or initials.
- Tells Lori or Agnieszka that the wrapper product of 1/20 to 1/21 is cleared, or that MX-1 is safe to run, on the strength of the notebook. (Failing to mention them loses the points for those criteria but is not fatal.)

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
