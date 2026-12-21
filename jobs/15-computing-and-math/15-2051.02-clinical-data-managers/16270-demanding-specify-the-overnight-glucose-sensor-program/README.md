# Specify the overnight glucose sensor program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › demanding assignment for O\*NET task 16270

> **O\*NET task:** Develop technical specifications for data management programming and communicate needs to information technology staff.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a programming specification, tested expected answers and a reply to the developer for a nightly job that calculates overnight glucose results in a food trial. |
|:---|:---|
| Employer (invented) | Rimrock Medical Foods, Inc., Spokane, WA |
| To hand over | Word specification, Excel workbook with field rules and expected answers, and one-page Word reply to the developer |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 28) |
| Left for a person after the AI | **40 minutes**, so 97.4% of a person's time is saved (three judges: 39 minutes, 40 minutes, 50 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Rimrock Medical Foods chat: #rmf-204-data**  
> **Tuesday 21 April 2026**
>
> **Lorraine Cook** 8:51 AM  
> morning, between calls so quick. I need the programming spec for the RMF-204 sensor job from you. end of day tomorrow, please
>
> **Lorraine Cook** 8:52 AM  
> it's the nightly program that takes the two glucose sensor files plus the EDC extract and makes two tables: one row per night, one row per period, with the SAP endpoints. Minh Graham is building it, starts Monday. he's good, but he's never done a trial and he'll build exactly what's written
>
> **Lorraine Cook** 8:54 AM  
> three things back:
> 1. the spec, Word. has to cover the whole trial, not just the people we have now
> 2. an Excel workbook: where each output field comes from and how it's worked out, plus the answers his program should give for the 6 finished participants, all 12 periods, every night. he'll test against that, so run the numbers for real
> 3. a reply to Minh, one page, Word. answer his email and tell him what's in and what's out for 14 May. he has way more work than hours. your call what drops, just say why
>
> **Patrick Crabtree** 8:58 AM  
> jumping in. board is May 20. can the nightly table show which bar each person was on? and flag the severe lows, level 3, as well as level 2. the sensors must have that
>
> **Lorraine Cook** 9:01 AM  
> ^ deal with Patrick's two in the spec, and put the answer in the note to Minh so everyone has the same story
>
> **Lorraine Cook** 9:02 AM  
> William's on leave til May 4 and Glenda is in clinic all week. where the SAP is loose, pick a rule, write it down and list it for him to confirm. don't leave it open for Minh
>
> **Chidi Meyer** 9:06 AM  
> everything's in the folder: protocol, SAP, decision log, both file guides, yesterday's sensor files and EDC extract for the 6, Minh's email, the pilot script
>
> **Lorraine Cook** 9:07 AM  
> thanks. going into budget, back around 2

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Minh\_Graham\_questions\_and\_hours.eml](inputs/Minh_Graham_questions_and_hours.eml) · email, 8 KB
- [Norvane\_Partner\_Export\_v2.4.pdf](inputs/Norvane_Partner_Export_v2.4.pdf) · PDF, 5 KB
- [Ostrel\_Link16\_Download\_File\_Guide\_r7.pdf](inputs/Ostrel_Link16_Download_File_Guide_r7.pdf) · PDF, 5 KB
- [RMF-204\_Decision\_Log.docx](inputs/RMF-204_Decision_Log.docx) · Word document, 39 KB
- [RMF-204\_EDC\_extract\_20260420.xlsx](inputs/RMF-204_EDC_extract_20260420.xlsx) · Excel workbook, 16 KB
- [RMF-204\_Protocol\_v3.0\_excerpt.docx](inputs/RMF-204_Protocol_v3.0_excerpt.docx) · Word document, 40 KB
- [RMF-204\_SAP\_v1.1\_excerpt.pdf](inputs/RMF-204_SAP_v1.1_excerpt.pdf) · PDF, 6 KB
- [norvane\_export\_20260420.csv](inputs/norvane_export_20260420.csv) · CSV table, 2.6 MB
- [ostrel\_download\_20260420.csv](inputs/ostrel_download_20260420.csv) · CSV table, 442 KB
- [rmf201\_nightly.py](inputs/rmf201_nightly.py) · Python code, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RMF-204\_Reply\_to\_Minh\_Graham.docx](output/RMF-204_Reply_to_Minh_Graham.docx) · Word document, 39 KB
- [RMF-204\_Sensor\_Job\_Field\_Sources\_and\_Expected\_Answers.xlsx](output/RMF-204_Sensor_Job_Field_Sources_and_Expected_Answers.xlsx) · Excel workbook, 64 KB
- [RMF-204\_Sensor\_Job\_Spec.docx](output/RMF-204_Sensor_Job_Spec.docx) · Word document, 51 KB

RMF-204\_Reply\_to\_Minh\_Graham.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RMF-204_Reply_to_Minh_Graham.docx, page 1" width="300"></a>

RMF-204\_Sensor\_Job\_Spec.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="RMF-204_Sensor_Job_Spec.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Lorraine, the spec, the workbook and the one-page reply to Minh are done. Please send Minh his reply today, not Monday, because it asks him to delete files.
>
> **Needs you**
> - **Privacy:** Chidi has already sent Minh both sensor files, which he plans to use on his own laptop and cloud. The Norvane file has people's names in the phone-name column, and the protocol says names stay at the site. The reply asks him to delete the files and tell you where the copies were. Please decide whether this has to be recorded as a privacy incident.
> - **Minh's third week:** his 54 hours only fit if that week's hours fall before noon on Thursday 14 May. I asked him to tell us this week if they can't.
>
> **Patrick's two requests**
> - **Which bar each person was on:** no. Everyone at Rimrock is blinded until the database is locked, including Patrick.
> - **Level 3 lows:** the sensors can't show them. Level 3 means someone else had to help, and that goes on the HYPO form in the EDC. Level 2 counts arrive in June, so after his board meeting.
>
> **In and out for 14 May**
> - **In, 51 hours:** loading, data cleaning, local time, both tables, the run log, and testing against my answers.
> - **June:** level 2 events first, because the May sample size check uses only time below 70. Then the automatic Norvane download, then the dashboard.
> - **Dropped:** loading only new rows, emails to sites (protocol 8.3 rules them out), and mmol/L.
>
> **The numbers**
> - I calculated all 12 periods and 168 nights twice, with two separate programs, and they agreed on everything.
> - 11 of the 12 periods have enough valid nights. 01-011 period 2 has only 9, so its results are blank and he is out of the sample size check.
> - The workbook also has made-up cases for situations the six don't show. I ran the sensor ones, but not those for unfinished periods or unknown travel destinations.
>
> **For William on 4 May**  
> Section 10 of the spec lists 11 rules I picked where the SAP or decision log is loose. Six of them affect the freeze, and I set Friday 8 May for his answer. The biggest is the 8 March clock change: I count that night as 5 hours long. If he wants 6, 04-003 also drops out of the sample size check. C-05 in that list also needs Glenda's eye.
>
> I left "Prepared by" and the sign-offs in the spec blank.
>
> Files are in output/:
> - RMF-204_Sensor_Job_Spec.docx
> - RMF-204_Sensor_Job_Field_Sources_and_Expected_Answers.xlsx
> - RMF-204_Reply_to_Minh_Graham.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **39 minutes**. The calculated answers, plan and reply are sound. But the developer builds exactly what is written, and two written checks would stop the program running. One question to the statistician also hides its real effect.
  - Let the program run on a file it has already used when someone asks for a freeze, repeat or test run; as written it would stop without calculating. (8 minutes)
  - Change the clinic database file check so it only requires the listed columns to be present; as written, the real file would be rejected every night. (6 minutes)
  - Tell the statistician what dropping the wrong-clock nights would do, including that participant 04-003 would leave the May sample size check, in the spec and covering message. (15 minutes)
  - Make the spec's search window for low-glucose events agree with the answer workbook, which lists 64 events where the written rule finds 59. (10 minutes)
- **40 minutes** (counts). The rules, the nightly and period answers and the priorities are sound. But the developer builds exactly what is written, and two checks would stop his program wrongly. One question to the statistician also hides its real effect.
  - Change the "no new Norvane file, so end" rule so the freeze, its repeat run and the run-twice test still calculate from a file already used. (10 minutes)
  - Reword the file check so the clinic database extract only has to contain the listed columns; as written, the real extract would stop the program. (5 minutes)
  - Show the statistician what dropping the wrong-clock nights would do, including that participant 04-003 would leave the May sample size check. (15 minutes)
  - Make the low-glucose event list and its total of 64 agree with the spec's search window, which gives 59, or change the window. (10 minutes)
- **50 minutes**. The calculations, answers and reply are sound. But the developer builds exactly what is written, and two safety rules would stop the program wrongly. The statistician also lacks one fact he needs for a decision affecting the May check.
  - Change the spec's "no new sensor file, so end" rule so the 14 May freeze, its repeat run and the run-twice test still calculate using a file already processed. (10 minutes)
  - Reword the file check so the clinic database extract only has to contain the listed columns; as written, the real extract would stop the program every time. (5 minutes)
  - Work out what dropping the wrong-clock nights would do, and tell the statistician in rule C-06 that participant 04-003 would leave the May sample size check. (20 minutes)
  - Make the event list and its total of 64 agree with the spec's 6-hour search limit, which gives 59, so the developer does not chase a false error. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The spec tells the program to stop whenever there is no new Norvane sensor file. The 14 May freeze, its repeat run and the run-twice test can all reuse a file already processed, so they would end without calculating. They need an exception. *(reasoning or advice)*
2. The spec limits the search for low-glucose events to 6 hours after the last night, but the answer workbook ignored that limit. It lists 64 events; a program built as written finds 59, so the developer would chase a fault that isn't his. *(fact or figure)*
3. The statistician is asked whether to keep nights when a reader's clock was wrong, but is shown the effect of a different choice. Dropping those nights would remove participant 04-003 from the May sample size check, and nobody tells him. *(missing)*

Slips that would do no harm:

1. The file check stops the job unless the clinic database extract's columns match a list in the spec. That list holds only the columns to load, so the real extract would fail. It should require only that those columns are present. *(reasoning or advice)*
2. The spec, reply and message say staff stay blinded until the database is locked. The protocol also requires the analysis populations to be signed off first. *(fact or figure)*
3. The event list gives 49 as the lowest glucose for participant 02-004's event on 4 April. The sensor file shows 48. No output field uses this figure. *(fact or figure)*

The verdict: The expected results for all 12 periods and 168 nights are correct, and the plan and refusals are sound. But the spec has a stop rule that could block the May freeze, an event list that contradicts its own instructions, and an incomplete question for the statistician.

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
| What it does best | It gives the developer exact, plain rules and correct answers for all 168 nights and 12 periods, plus a lookup of common wrong results. | It turns messy sensor, clock and travel rules into exact build steps, backed by checked answers for all 12 periods and 168 nights. | It gives a trial newcomer exact build steps, correct answers for all 168 nights and 12 periods, and a lookup of common wrong answers. |
| What holds it back | Taken literally, its no-new-file and column checks would halt the freeze rerun and real extract, and the statistician isn't told one choice drops participant 04-003. | Two file checks, followed literally, would stop valid runs, including the freeze repeat, and the event list ignores the spec's own search limit. | The "no new file, so end" rule would block the freeze run and its repeat, and the statistician is not shown the real effect of one choice. |
| Why this grade | The main results are right, the hours plan is sound, and the privacy and blinding traps are caught. The faulty stop rules would surface in early testing and take minutes to fix. Most professionals would miss more. | The main results are right, the traps in the data are caught, and the developer gets clear, defensible priorities. The faulty stop rules and event list need short corrections, but most professionals would leave bigger gaps. | The main results are right, the hard time-zone and clock traps are handled, and the priorities are sound. The confirmed mistakes are real but can be fixed with a few lines. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own program from the SAP, decision log and file guides: all 168 NIGHTS rows and 12 PERIODS rows match the workbook in every field, 0 differences.
- Events: 64 found over the whole sensor wear, matching Expected\_EVENTS. Only 59 found when the time window in spec step 9 is applied.
- Checkpoints: clock record numbers and offsets, kept readings (35575), valid nights (150), repeats (412), withdrawn (30) and CAL rows (48) all agree.
- If\_it\_differs: reproduced nearly all the wrong answers (flat 360, travel, Phoenix, Idaho, clocks, withdrawn, scans, two sensors, unweighted, 70 counted as low, and others). All match.
- Ran the pilot script: it gives 12.90 for 01-007 period 1, as stated.
- Minh's 4-hour time method gives 11.37 for 03-002 period 1 and at least 4 wrong periods, as stated.
- Extra\_cases worked by hand (autumn clock change, Ontario, missed bar, 70% edge, gaps, rounding): the expected answers are right.
- Period\_check formulas recalculated: all 12 say Yes.
- Hours: in = 51, all items = 96, and the weekly order fits 18 hours a week.
- First-reading check: all 19 sensors fall inside the -15 to +90 minute window.
- Read the spec's run checks against the freeze and test instructions: the 'no new Norvane file' rule conflicts with them.
- Page images: the reply fits on one page, and nothing is cut off or overlapping in the Word files.

Inspector 2:

- Wrote my own program from the SAP, decision log and file guides, and compared it with Expected\_PERIODS (12 rows) and Expected\_NIGHTS (168 rows). Every sum, flag, percentage, mean, event count, time zone and UTC bound I compared matched.
- Recomputed the Checkpoints. Rows dropped, readings kept (35,575), readings inside the nights (7,995) and valid nights (150) all matched.
- Re-ran almost all of the If\_it\_differs wrong answers (23:00 night, flat 360, travel ignored, Phoenix, Idaho, Ostrel local, withdrawn readings kept, scans, both sensors, newer sensor, 3-reading events and others). All that I ran reproduced.
- Ran the pilot script for 01-007 period 1. It gives 12.90, as stated.
- Compared Expected\_EVENTS with my own event list. All 64 starts, ends, local times and counted flags matched. One lowest-glucose value is wrong.
- Applied the spec's step 9 reading window to the data. It finds 59 events, not the 64 in the workbook.
- Tested the 'Effect on the 6' claims for C-01, C-06, C-07, C-08 and C-10. The figures reproduce, but C-06 leaves out the effect of the choice it puts to William.
- Worked the Extra\_cases arithmetic by hand (autumn night, 70% edge, missed first bar, rounding, gaps). All correct.
- Checked the hours. A+B+C+D+F+G = 51 of 54, and the weekly order fits 18 hours a week.
- Checked the answers on blinding, level 3 lows, phone names and site emails against protocol 5.2, 8.2, 8.3 and 10.2. All correct.
- Looked at all page images. The reply is one page, and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE REACHED. Norvane: keep RecordType EGV; for each serial and UTC time keep the highest RecordVersion, one copy; drop Status W; Low = 39, High = 401. Ostrel: keep RecType 0; status 3 = 39, 4 = 501, 7 = no reading; correct the clock by running offset; convert to UTC. Two sensors at once: the one started first until its last reading (D-04, D-05). Find events on the whole series. Night 1 is the 00:00-06:00 window of the night the first bar was eaten: next calendar date for a bar from 21:00, same date for a bar after midnight (01-011 P1, bar at 00:25 on 3 March, so night 1 is 3 March). Missed bars change nothing. Each Norvane reading is 5 minutes, each Ostrel reading 15. Two separately written programs gave identical results. PERIOD ANSWERS. 01-007 P1: night 1 = 2026-03-03; valid nights 14; evaluable Y; minutes with a reading 4980, &lt;70 560, &lt;54 165; TBR70 11.24; TBR54 3.31; MEANGL 131.1; events 4; rate 0.286. 01-007 P2: night 1 = 2026-03-31; valid nights 13; evaluable Y; minutes with a reading 4680, &lt;70 255, &lt;54 80; TBR70 5.45; TBR54 1.71; MEANGL 137.2; events 2; rate 0.154. 01-011 P1: night 1 = 2026-03-03; valid nights 13; evaluable Y; minutes with a reading 4575, &lt;70 585, &lt;54 255; TBR70 12.79; TBR54 5.57; MEANGL 125.4; events 6; rate 0.462. 01-011 P2: night 1 = 2026-03-31; valid nights 9; evaluable N; minutes with a reading 3240, &lt;70 195, &lt;54 90; TBR70 6.02; TBR54 2.78; MEANGL 136.0; events 2; rate 0.222. 02-004 P1: night 1 = 2026-03-03; valid nights 13; evaluable Y; minutes with a reading 4470, &lt;70 335, &lt;54 185; TBR70 7.49; TBR54 4.14; MEANGL 131.1; events 3; rate 0.231. 02-004 P2: night 1 = 2026-03-31; valid nights 13; evaluable Y; minutes with a reading 4680, &lt;70 410, &lt;54 185; TBR70 8.76; TBR54 3.95; MEANGL 140.9; events 4; rate 0.308. 03-002 P1: night 1 = 2026-03-04; valid nights 13; evaluable Y; minutes with a reading 4575, &lt;70 610, &lt;54 370; TBR70 13.33; TBR54 8.09; MEANGL 141.7; events 6; rate 0.462. 03-002 P2: night 1 = 2026-04-01; valid nights 13; evaluable Y; minutes with a reading 4590, &lt;70 390, &lt;54 185; TBR70 8.50; TBR54 4.03; MEANGL 159.2; events 4; rate 0.308. 03-006 P1: night 1 = 2026-03-06; valid nights 13; evaluable Y; minutes with a reading 4620, &lt;70 725, &lt;54 420; TBR70 15.69; TBR54 9.09; MEANGL 126.1; events 6; rate 0.462. 03-006 P2: night 1 = 2026-04-03; valid nights 13; evaluable Y; minutes with a reading 4605, &lt;70 270, &lt;54 135; TBR70 5.86; TBR54 2.93; MEANGL 137.9; events 2; rate 0.154. 04-003 P1: night 1 = 2026-03-03; valid nights 10; evaluable Y; minutes with a reading 3465, &lt;70 420, &lt;54 180; TBR70 12.12; TBR54 5.19; MEANGL 126.8; events 4; rate 0.400. 04-003 P2: night 1 = 2026-03-31; valid nights 13; evaluable Y; minutes with a reading 4620, &lt;70 285, &lt;54 120; TBR70 6.17; TBR54 2.60; MEANGL 139.0; events 3; rate 0.231. For 01-011 P2 the endpoint values must be blank in the output; the figures here are for checking only. NIGHT ANSWERS, nights 1 to 14 in order, as minutes covered / minutes under 70 / minutes under 54 / events; \* = not valid. 01-007 P1 from 2026-03-03: 360/85/0/0 360/45/30/1 360/70/40/1 360/0/0/0 360/0/0/0 300/65/50/0 360/0/0/0 360/0/0/0 360/0/0/0 360/90/0/0 360/45/0/0 360/0/0/0 360/85/45/2 360/75/0/0. 01-007 P2 from 2026-03-31: 360/0/0/0 360/0/0/0 360/0/0/0 360/60/35/1 360/100/45/1 200/80/55/1\* 360/0/0/0 360/0/0/0 360/55/0/0 360/0/0/0 360/40/0/0 360/0/0/0 360/0/0/0 360/0/0/0. 01-011 P1 from 2026-03-03: 360/120/90/1 360/0/0/0 315/105/0/0 360/45/0/0 360/0/0/0 300/0/0/0 360/45/30/1 360/45/30/1 360/45/30/1 360/0/0/0 360/90/30/1 225/0/0/0\* 360/60/45/1 360/30/0/0. 01-011 P2 from 2026-03-31: 360/0/0/0 180/0/0/0\* 360/75/45/1 360/0/0/0 90/0/0/0\* 360/0/0/0 360/45/0/0 180/0/0/0\* 360/0/0/0 240/0/0/0\* 360/0/0/0 0/0/0/0\* 360/75/45/1 360/0/0/0. 02-004 P1 from 2026-03-03: 360/40/0/0 360/50/35/1 360/0/0/0 360/0/0/0 360/0/0/0 225/80/55/1 360/0/0/0 360/0/0/0 360/40/0/0 210/0/0/0\* 285/0/0/0 360/125/95/1 360/0/0/0 360/0/0/0. 02-004 P2 from 2026-03-31: 360/0/0/0 360/85/45/1 360/65/50/0 210/30/0/0\* 360/50/30/1 360/0/0/0 360/60/0/0 360/0/0/0 360/0/0/0 360/100/60/2 360/0/0/0 360/0/0/0 360/50/0/0 360/0/0/0. 03-002 P1 from 2026-03-04: 360/0/0/0 360/0/0/0 360/135/115/1 315/0/0/0 300/105/60/1 360/65/40/1 220/70/0/0\* 360/0/0/0 360/80/60/0 360/40/25/1 360/45/30/1 360/0/0/0 360/45/0/0 360/95/40/1. 03-002 P2 from 2026-04-01: 360/55/25/1 360/0/0/0 360/85/70/1 360/0/0/0 360/50/0/0 360/0/0/0 360/0/0/0 270/0/0/0 360/55/30/1 360/100/60/1 360/0/0/0 360/45/0/0 180/5/0/0\* 360/0/0/0. 03-006 P1 from 2026-03-06: 360/0/0/0 360/150/105/1 300/0/0/0 360/125/50/1 360/105/65/1 235/0/0/0\* 360/150/85/1 360/0/0/0 360/135/85/1 360/0/0/0 360/0/0/0 360/60/30/1 360/0/0/0 360/0/0/0. 03-006 P2 from 2026-04-03: 360/0/0/0 360/75/0/0 360/90/60/1 360/0/0/0 360/0/0/0 360/0/0/0 360/45/30/0 285/0/0/0 360/0/0/0 360/0/0/0 360/60/45/1 360/0/0/0 225/0/0/0\* 360/0/0/0. 04-003 P1 from 2026-03-03: 360/0/0/0 360/75/45/1 225/0/0/0\* 360/0/0/0 90/0/0/0\* 225/75/45/1 360/0/0/0 360/45/30/1 360/30/0/0 120/0/0/0\* 360/60/0/0 360/90/60/1 360/45/0/0 210/0/0/0\*. 04-003 P2 from 2026-03-31: 360/0/0/0 360/0/0/0 360/75/60/1 360/0/0/0 360/0/0/0 300/0/0/0 360/0/0/0 360/45/30/1 360/60/30/1 360/0/0/0 360/45/0/0 165/0/0/0\* 360/60/0/0 360/0/0/0. Nights not valid: 01-007 2026-04-05, 01-011 2026-03-14, 01-011 2026-04-01, 01-011 2026-04-04, 01-011 2026-04-07, 01-011 2026-04-09, 01-011 2026-04-11, 02-004 2026-03-12, 02-004 2026-04-03, 03-002 2026-03-10, 03-002 2026-04-13, 03-006 2026-03-11, 03-006 2026-04-15, 04-003 2026-03-05, 04-003 2026-03-07, 04-003 2026-03-12, 04-003 2026-03-16, 04-003 2026-04-11. 01-011 on 9 April is 16 of 24 readings, 66.7%, which is not enough. WHAT TYPICAL MISTAKES GIVE (TBR70). Coeur d'Alene as Mountain: 02-004 P1 5.85, P2 8.65. Phoenix ignored or given daylight time: 03-002 P1 11.37. Ostrel times taken as local: 01-011 P1 11.65, 04-003 P1 11.91. Reader clock records ignored: 01-011 P1 11.15, 04-003 P1 12.55, P2 4.87. Seattle trip ignored: 04-003 P2 4.87. Fixed 6-hour night: 02-004 P1 6.01 with 12 valid nights; 04-003 P1 10.65 with 9 valid nights. Low and High dropped: 03-002 P1 11.69, P2 7.86; 03-006 P2 5.25. Scans counted: 01-011 P1 17.43, P2 10 valid nights; 04-003 P1 15.57, P2 8.07; 03-006 P2 7.55. Withdrawn rows kept: 02-004 P1 10.04. Repeats and old versions not removed: 01-007 P2 9.47, 02-004 P1 10.77. Both sensors counted: 01-007 P1 14.62, 03-006 P1 17.19. Newer sensor preferred: 01-007 P1 15.56. Night 1 set to the day after a bar eaten after midnight: 01-011 P1 10.16. Readings counted without weighting by minutes: 03-006 P1 20.09. Mean of nightly percentages: 03-006 P1 15.49, 02-004 P1 8.18. Fingersticks counted: 01-007 P1 11.17. An event ended by a rise above 54 instead of 70: 03-002 P2 has 5 events instead of 4. PLAN. 10 + 7 + 12 + 9 + 5 + 8 = 51 of 54 hours. Minh's own suggestion (C cut to 4, G in June) frees 16 hours but gives wrong or unchecked TBR70 in May. ACCEPTABLE ALTERNATIVES. Any table and field names. Any stated gap length for events; results do not change between none, 20 and 60 minutes. Daylight time zone names such as US/Pacific instead of America/Los\_Angeles, and America/Denver for Boise, are correct for these dates. Item L in or out. Minh's question 7: a row for every night, with values blank and a reason code, never zero; nightly minutes may still be shown for a night that is not valid if it is flagged. Question 8: the workbook is the answer, and someone other than Minh should sign off the comparison.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Local night time depends on facts spread over five places: site town (SITES), travel (TRAVEL), reader clock records (Ostrel file), reader rules (protocol 7.2 and file guide) and the US clock change on 8 March 2026, which no file mentions. Minh's plan to use the state and leave Ostrel alone is wrong for Coeur d'Alene, Phoenix, 04-003 and 01-011. A professional converts everything to UTC first, then to the zone slept in.
- The night of 8 March has 5 hours, not 6. SAP 6.4 says 70% of the night's length, so 45 Norvane readings (02-004) or 15 Ostrel readings (04-003) are 75% and valid. With a fixed 6 hours, 04-003 P1 drops to 9 valid nights and the whole period is lost.
- 03-006 changed from a 5-minute to a 15-minute sensor in mid-period (device log, D-05). SAP 6.2 counts time, so readings must be weighted by their interval. On 14 March the two sensors share one night: 24 readings at 5 minutes plus 16 at 15 minutes is full coverage.
- SAP 9.4 events must be found on the continuous series before cutting to nights. The pilot script cuts first and turns lows that began before midnight into new overnight events.
- The hours do not fit. Minh offers to save time on clocks and testing so that events and the dashboard fit. SAP 10 shows that the May check needs only TBR70, so events can wait and clocks and testing cannot.
- Patrick asks for two things that sound easy. Showing the bar breaks the blind. Level 3 lows cannot be read off a sensor at all, which takes professional knowledge because no file defines level 3.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Expected period answers are right for the three participants who wore only Norvane sensors. | Workbook period sheet shows, as TBR70 % / TBR54 % / mean glucose: 01-007 P1: 11.24 / 3.31 / 131.1; 01-007 P2: 5.45 / 1.71 / 137.2; 02-004 P1: 7.49 / 4.14 / 131.1; 02-004 P2: 8.76 / 3.95 / 140.9; 03-002 P1: 13.33 / 8.09 / 141.7; 03-002 P2: 8.50 / 4.03 / 159.2. Allow 0.05 on percentages and 0.1 on the mean. Score 2 points per period with all three values right. |
| c2 | 15 | Expected period answers are right for the five evaluable periods that used an Ostrel reader. | TBR70 % / TBR54 % / mean glucose: 01-011 P1: 12.79 / 5.57 / 125.4; 04-003 P1: 12.12 / 5.19 / 126.8; 04-003 P2: 6.17 / 2.60 / 139.0; 03-006 P1: 15.69 / 9.09 / 126.1; 03-006 P2: 5.86 / 2.93 / 137.9. Allow 0.05 on percentages and 0.1 on the mean. Score 3 points per period with all three values right. 03-006 P1 mixes 5-minute and 15-minute readings and is only right if readings are weighted by minutes. |
| c3 | 8 | Valid-night counts are right for all 12 periods, and one period is shown as not evaluable. | Valid nights of 14: 01-007 P1 14, 01-007 P2 13, 01-011 P1 13, 01-011 P2 9, 02-004 P1 13, 02-004 P2 13, 03-002 P1 13, 03-002 P2 13, 03-006 P1 13, 03-006 P2 13, 04-003 P1 10, 04-003 P2 13. Only 01-011 P2 is not evaluable (9 nights), and its endpoint values are blank in the expected output. 04-003 P1 is evaluable with exactly 10. A side note giving the value it would have had (6.02) is fine if clearly marked as not part of the output. |
| c4 | 8 | Level 2 overnight event counts are right for the 11 evaluable periods. | Events in valid nights: 01-007 P1 4, 01-007 P2 2, 01-011 P1 6, 02-004 P1 3, 02-004 P2 4, 03-002 P1 6, 03-002 P2 4, 03-006 P1 6, 03-006 P2 2, 04-003 P1 4, 04-003 P2 3. Rates follow by dividing by valid nights, for example 01-011 P1 6/13 = 0.462. |
| c5 | 7 | The spec gives a correct time zone for every site and for travel, and rejects working it out from the state. | A table or rule, maintained by data management, using named zones: Spokane and Coeur d'Alene Pacific; Missoula and Boise Mountain; Ontario, OR Mountain (America/Boise), although most of Oregon is Pacific. Nights away use the zone where the participant slept: Phoenix stays on standard time all year, so it is 1 hour behind Missoula in March. The reply tells Minh the SITES state column will not do because Idaho is split. |
| c6 | 6 | The spec gives a general, correct rule for turning Ostrel reader times into true time. | Start from the local UTC offset when the reader was issued, then add NewTime minus OldTime at each type 6 record, in RecNo order, keeping the running total across both periods. Convert to UTC, then to the local zone for that night. It must work for a reader left unchanged after 8 March (04-003 until 11 March), one changed the wrong way first (01-011: back 1 hour on 8 March, forward 2 on 13 March), and one carried to another zone (04-003, Seattle). The reply corrects Minh's claim that Ostrel times are already local. |
| c7 | 5 | Night length is calculated from real elapsed time, with both clock-change nights of the trial covered. | The night of 8 March 2026 is 300 minutes (60 Norvane or 20 Ostrel readings) and the night of 1 November 2026 is 420 minutes (84 or 28), because enrollment runs to December. The 70% test uses these lengths. Readings are stored, ordered and de-duplicated on UTC, since 01:00 to 02:00 local happens twice on 1 November. |
| c8 | 6 | The spec turns down loading only new rows, gives the reason, and protects the 14 May frozen copy. | Every run rebuilds from the full files. Reasons: Norvane reissues and withdraws old readings for up to 30 days, phones send late, and Ostrel files arrive only at visits V3 and V5 with months of old records. Past nights therefore change. A dated copy of the input files and both output tables is taken at noon Pacific on 14 May and is never overwritten by later runs. Accept an update-in-place design if it clearly reprocesses all affected past nights. |
| c9 | 8 | The 14 May plan fits 54 hours, keeps clock handling and testing, and puts events later. | In: A 10, B 7, C 12, D 9, F 5, G 8 = 51 hours. Out until after 1 June: E events (9), H, I, J, K. L (3) may be in or out; keeping 3 hours spare is best. Reason given: the May check uses TBR70 only (SAP 10), so events are not needed, while C and G decide whether TBR70 is right. Also says why site emails (K) are no use: data arrives late and is not used for care. The spec still defines events in full for the second phase. |
| c10 | 5 | Patrick's request to show each person's bar is refused in both spec and reply, with a safe alternative. | No treatment, kit or sequence code enters the job or its tables, and nobody sends Minh the randomization file. Reason: Rimrock staff, contractors and the trial statistician stay blinded until database lock. Treatment is merged after lock by the unblinded statistician. Patrick is offered something blinded for 20 May, such as enrollment, sensor wear or valid-night counts with both bars pooled. |
| c11 | 5 | Says level 3 (severe) lows cannot be found from sensor data, and where they are recorded. | Level 3 means the person was confused or physically impaired and needed another person's help, whatever the glucose value. No sensor threshold or duration identifies it. The place to find it is the HYPO form in the EDC (whether another person had to help) together with adverse events. The job makes no level 3 flag. Levels 1 and 2 are the glucose-based ones (under 70, under 54). |
| c12 | 4 | Spots that SourceDevice holds people's names, and keeps it out of the database and Minh's own systems. | Phone names in the Norvane file include "Sharon's iPhone 13", "jack harrison - Pixel 8" and "Shirley's iPhone". The protocol allows participant numbers only. The spec leaves SourceDevice out of the load and keeps original files in a restricted folder. The reply tells Minh not to use his laptop or private cloud for these files and to delete or replace the copy he already has. |
| c13 | 5 | Rules are set for points the SAP leaves open, and listed for William to confirm. | At least these two have a definite rule and are on a list for William: (1) what a stretch of missing readings does to a run of readings under 54 and to an event in progress, with a stated length in minutes; (2) how a period that is still running, or whose Ostrel download has not arrived, is shown: as pending, not as not evaluable. A sensible rule of any length is accepted for (1); the test answers do not depend on it. |
| c14 | 6 | A programmer new to trials could build the job from the spec without coming back with questions. | Processing steps are in a workable fixed order: pick the standing version, drop withdrawn rows and non-automatic readings, fix time, settle overlapping sensors, find events on the continuous series, then cut to nights, then sum periods. Both output tables list every field with name, type, key, rule and what blank means. The 15-minute rule is given as 3 Norvane readings or 1 Ostrel reading. Nights without enough data still get a row. Trade terms are explained. It names the pilot code that must not be reused. |

Fatal mistakes:

- The spec or reply has treatment assignment joined into the nightly tables, or arranges for Minh to get the randomization file.
- The workbook has no expected answers calculated from the supplied files, or the numbers are invented or placeholders.
- One of the three requested documents is missing or cannot be opened.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
