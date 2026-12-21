# Load two weeks of fish-trap field sheets

[All jobs](../../../README.md) › [Science](../../README.md) › [Biological Technicians](../README.md) › demanding assignment for O\*NET task 20981

> **O\*NET task:** Input data into databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Key 28 scanned fish-trap field sheets and three fish releases into a database load template, and write a one-page note on the data. |
|:---|:---|
| Employer (invented) | Elkhorn Reach Fisheries Sciences, Sacramento, CA |
| To hand over | Excel load workbook (TrapVisit, Catch and Release tabs) and a one-page Word note |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Priya Berry <pberry@elkhornreach.com>  
> **To:** Biological technician, data desk  
> **Date:** Monday, March 16, 2026, 11:38 AM  
> **Subject:** Kirkville Bend packet, 3/2 to 3/15
>
> Hey,
>
> Hope the weekend was good. Darnell dropped off the last two weeks of screw trap sheets from Kirkville Bend, and I'd love to get them into the database before Ryan starts asking for numbers. Can you take the whole packet?
>
> It's 28 field sheets plus the three efficiency releases. Key everything into the load template: the visits, all the fish, and the releases, with run and the rest of the coded fields filled in. One finished file, no gaps. Everything you need is in the folder:
>
> - the scanned sheets
> - the blank load template, with the lookup tabs
> - the season-to-date export, so you can see where we left off and pick up the ID numbers
> - the two cone logger downloads
> - Darnell's release log and Selam's tissue log
> - the length-at-date table
> - the data entry guide (worth a read if it's been a while)
> - Darnell's handoff email
>
> Please send me back two things:
>
> 1. The filled-in template, saved as **KB_RST_load_2026-03-02_to_03-15.xlsx**. Keep the tabs and column headings as they are or the import will choke.
> 2. A **one-page Word note** to go with it. I'll forward it to Ryan Arnold, who runs the project and deals with the agencies, and to Darnell and Selam. Tell them whatever they need to know about the data before it goes in, and anything one of them has to do. Keep it plain and short. They don't need a tour of the template.
>
> Darnell is out on the river until Thursday and I'm in meetings most of the day, so just make your best call on anything that comes up and tell me what you did. I'd like to run the import first thing Wednesday.
>
> No need for charts or any analysis. Ryan's team does that once it's loaded.
>
> Thanks a bunch,  
> Priya
>
> Priya Berry  
> Data Manager, Elkhorn Reach Fisheries Sciences  
> Sacramento, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [20684113\_KBD\_2026-03-16.csv](inputs/20684113_KBD_2026-03-16.csv) · CSV table, 138 KB
- [20684127\_KBD\_2026-03-16.csv](inputs/20684127_KBD_2026-03-16.csv) · CSV table, 138 KB
- [KB\_RST\_load\_template.xlsx](inputs/KB_RST_load_template.xlsx) · Excel workbook, 12 KB
- [KB\_RST\_season\_to\_date.xlsx](inputs/KB_RST_season_to_date.xlsx) · Excel workbook, 9 KB
- [KB\_field\_sheets\_2026-03-02\_to\_03-15.pdf](inputs/KB_field_sheets_2026-03-02_to_03-15.pdf) · PDF, 859 KB
- [KB\_mark\_release\_log\_2026.xlsx](inputs/KB_mark_release_log_2026.xlsx) · Excel workbook, 9 KB
- [KB\_packet\_handoff.eml](inputs/KB_packet_handoff.eml) · email, 1 KB
- [KB\_tissue\_log\_2026.xlsx](inputs/KB_tissue_log_2026.xlsx) · Excel workbook, 7 KB
- [LAD\_river\_model\_2026-03.csv](inputs/LAD_river_model_2026-03.csv) · CSV table, 1 KB
- [RST\_Data\_Entry\_Guide\_v3.2.docx](inputs/RST_Data_Entry_Guide_v3.2.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KB\_packet\_note\_2026-03-02\_to\_03-15.docx](output/KB_packet_note_2026-03-02_to_03-15.docx) · Word document, 37 KB
- [KB\_RST\_load\_2026-03-02\_to\_03-15.xlsx](output/KB_RST_load_2026-03-02_to_03-15.xlsx) · Excel workbook, 46 KB

KB\_packet\_note\_2026-03-02\_to\_03-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KB_packet_note_2026-03-02_to_03-15.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Priya,
>
> The load file is filled in and ready for Wednesday's import, and the one-page note is ready to forward. Nothing is waiting on Darnell.
>
> | Table | Rows | IDs |
> |---|---|---|
> | Visits | 28 | 4189–4216 |
> | Catch | 661 (921 fish, 780 of them Chinook) | 21487–22147 |
> | Releases | 3 | R26-03 to R26-05 |
>
> Chinook counts match every sheet total, and every code is in the lookup tabs. I haven't run it through the import itself.
>
> **Changed from the sheets (flagged C)**
> - **March 11, both traps:** the trap boxes were ticked the wrong way round. The dial readings and loggers both show it, so I swapped them.
> - **March 4, Trap 2, dead Chinook:** the length is now 86 mm, not 68, based on the vial envelope and the weight. That makes it winter-run, so Ryan should see it soon.
> - **March 10, Trap 1, 78 mm fish:** it was ticked as a recapture but has an adipose clip, which trial fish don't have. I didn't enter it as a recapture.
>
> **Entered as written, not settled (flagged Q)**
> - **March 9, Trap 2:** 2.4 g is far too light for an 88 mm fish.
> - **March 12, Trap 2:** 46 mm and 5.1 g don't fit together, so I left the run unassigned.
>
> **My calls**
> - **Clock times:** the loggers show crews stayed on standard time on March 8 and 9, then used daylight time from March 10. I moved only the later sheets and the trial 4 and 5 release times back an hour.
> - **Hours fished:** I took out the time the cone was stopped. Trap 2 fished 12.7 hours for the March 6 visit, and Trap 1 fished 18.0 hours for the March 12 visit. The March 12 stop shows only on the logger.
> - **March 8, Trap 2:** the fish were released without being worked up, so there are no catch rows. The crew's guess of about 35 Chinook is in the comments.
> - **Number released:** I left out dead fish, poorly dyed fish and the 50 held back each time, giving 1,128, 1,058 and 725.
> - **Trial recaptures:** two dyed fish with no visible clip went to trial 5 based on length. One that jumped before it was measured is entered as UNK.
> - **Origin:** unmarked Chinook are U, because hatchery fall-run can be unclipped. Unclipped steelhead are N, which assumes hatchery steelhead are all clipped.
>
> Files are in output/:
> - KB_RST_load_2026-03-02_to_03-15.xlsx
> - KB_packet_note_2026-03-02_to_03-15.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Four sheets I compared match the entries. Fishing hours agree with the loggers, release counts work out, and the swapped traps and clock change are handled. The one-page note tells each person what matters.
- **Nothing** (counts). Sheets I compared match the entries, and run assignments, fishing hours and release counts check out. Errors in the field records were caught, fixed or flagged, and explained in a clear one-page note. It can be imported and forwarded.
- **Nothing**. The field sheets I spot-checked match the entries, and codes, ID numbers, run assignments and release counts follow the guide. The traps in the sheets were caught and explained. The one-page note tells each person what they need.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 28 trap sheets and three fish releases are entered accurately, with swapped traps, clock changes, stoppages and doubtful measurements handled properly. The one-page note tells each person what they need to know and do. Checking against the source records found nothing wrong.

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
| What it does best | It catches the hidden problems, such as swapped traps, a logger-only stoppage, mixed clocks and a transposed length, and fixes or flags each one correctly. | It catches nearly every hidden conflict between sheets, loggers and logs, then corrects or flags each one exactly as the entry guide requires. | It cross-checks sheets against loggers, vial envelopes and release logs, catching swapped traps, a hidden stoppage, clock shifts and a transposed winter-run length. |
| What holds it back | The one-page note is dense, with some minor crew reminders sitting beside the items that really need action. | The one-page note is dense, with many small items competing for attention alongside the few that matter most. | The one-page note is dense, with some minor crew reminders sitting alongside the points that really matter. |
| Why this grade | The sheets I checked were keyed exactly, and codes, ID numbers and release counts hold up. Conflicts between records were settled with evidence and explained. The note tells each person what to do. Most technicians would miss several traps. | All 28 sheets and three releases are keyed and ready to import. Swapped traps, clock changes, a hidden trap stoppage and a misread winter-run death were all caught, and each reader gets clear actions on one page. | The load file is complete, matched the field sheets I spot-checked, and handles nearly every hidden trap in the records correctly. The note tells each person what to do. Most technicians would miss several of these problems. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The field sheets I compared match the file row for row. Codes, run assignments and fishing hours check out against the guide and loggers. Conflicting records were settled sensibly and explained, and the one-page note is ready to forward.
- **Nothing** (counts). The sheets I compared match the file, and fish totals agree on every sheet. Swapped traps, clock changes and stopped traps were caught and explained. The one-page note tells each reader what to do.
- **Nothing**. The sheets I spot-checked match the entries, and fishing hours, clock times, runs, releases and vials agree with the source records. Conflicts are sensibly settled or flagged, and the one-page note tells each person what to do.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The load file is complete and matches the field sheets, loggers and logs. It catches the swapped traps, the misread length on a dead winter-run fish, the clock change and the hidden stoppage. The one-page note gives each reader clear actions. No mistakes found.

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
| What it does best | It cross-checks sheets, loggers, release log and vial log, catching swapped traps, a hidden cone stoppage and a misread dead winter-run fish. | It catches the hidden conflicts between sheets, loggers and logs, such as swapped traps, clock times and a misread length, and fixes or flags each one by the guide. | It cross-checks field sheets against loggers, vial and release logs, catching swapped traps, a hidden stoppage and a transposed length, and documents each fix. |
| What holds it back | The one-page note is dense, with many small items competing for the attention of three busy readers. | The one-page note is dense, and some minor housekeeping items for Darnell sit alongside the points that really matter. | The one-page note is dense, and a few housekeeping items for Darnell compete with the points that matter most. |
| Why this grade | All visits, fish and releases are keyed and coded by the guide. Hidden conflicts between records are found, fixed or flagged with reasons, and each person gets clear actions. Most technicians would miss several of these. | All visits, fish and releases are entered in the required format. Subtle errors in the source records were found and handled properly, and the note tells each person what to do. Most technicians would miss several of these. | All 28 sheets and three releases are entered by the guide's rules, and traps in the records that most technicians would partly miss are caught. The note tells each person exactly what to know or do. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 28 scanned sheets against the 28 TrapVisit and 661 Catch rows (lengths, weights, stages, marks, morts, vials, tallies, other species): all match, and the two °F temperatures are converted correctly
- Chinook per visit against sheet totals: every worked-up visit agrees; 780 Chinook and 921 fish in total, as stated
- Recomputed run from the length-at-date table for every LAD fish: no differences; 19 winter-run (16 unmarked, 3 clipped) confirmed
- Recomputed sample periods and hours fished from both loggers: all agree, including 12.7 h (T2, 3/6) and 18.0 h (T1, 3/12)
- Dial differences against logger counts by trap: within 1 rev on every visit; confirms the March 11 trap swap
- Clock times against logger stops: 3/8 and 3/9 sheets are in PST, 3/10 onward in PDT; shifts applied correctly
- Release numbers from tub counts: 1,128, 1,058 and 725 confirmed; mean, min and max lengths confirmed; trial 4 and 5 times correctly moved to PST
- Recapture assignment against dye-retention checks, clip and length: trial 3, 4, 5 and UNK assignments supported
- Tissue log against Catch: all 36 vials used once; only KB26-0260 (length) and KB26-0261 (trap) differ, both reported to Selam
- Length-weight check: only the 88 mm/2.4 g and 46 mm/5.1 g fish are out of line, both flagged Q; the 68 to 86 mm correction is supported by envelope and weight
- Tabs, headings, lookup tabs, code validity, ID sequence and uniqueness: all in order
- Word note: one page, readable, and its figures, dates and missing-QA sheets (3/4, 3/9, 3/14) check out

Inspector 2:

- Compared all 28 scanned sheets with the Visit and Catch rows (lengths, weights, stages, marks, morts, vials, tallies, other species): all match, apart from the corrections the work declares.
- Counts: 661 catch rows, 921 fish, 780 Chinook. IDs run on without gaps (visits 4189-4216, catch 21487-22147, releases R26-03 to R26-05). Every sheet total agrees.
- Re-ran run assignment from the length-at-date table for every LAD fish: no differences. 19 winter-run (16 unmarked, 3 clipped), as the note says.
- Checked both loggers against every visit: cone-up times match the entered PST times, with no shift on March 8-9 and a one-hour shift from March 10. Dial increments match logger revolutions within about 12 counts.
- HoursFished recalculated for all visits. The 12.7 h (Trap 2, March 6) and 18.0 h (Trap 1, March 12) figures are confirmed by the logger stop periods.
- March 11 trap swap confirmed by the dial sequence and both loggers.
- Releases recalculated: 1,128, 1,058 and 725 fish; mean lengths 37.4, 39.6 and 69.7 mm; min and max correct; PST release times correct.
- Trial recaptures checked against the release log's dye-retention checks, clips and length ranges: assignments hold, and the one UNK is justified.
- Vials cross-checked with the tissue log: all 36 used. The only mismatches are KB26-0260 (length) and KB26-0261 (trap), and both are reported to Selam.
- Weight-for-length screen found only two outliers after the 86 mm correction. Both are flagged Q and handled as the guide requires.
- Fahrenheit conversions, RPM means, and visit, function and fish-processed codes checked: correct.
- Template tabs, headings and lookup tabs are unchanged. The Word note fits one page and its statements, including the six sheets without QA initials, match the sources.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The load file matches all 28 field sheets, the release and tissue logs and both cone loggers; codes are valid and the note explains corrections, gaps and follow-ups. It is ready to import as it stands.
- **Muse Ember (Meta): nothing**. Load file and one-page note are ready for Wednesday import: IDs, counts, LAD runs, release numbers, clock/unit conversions and logger-based hours check out, and all corrections, questionable values and deferred follow-ups are flagged and explained.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Match visits by date and trap; row order and which of the two Mar 11 visits gets which ID do not matter. Do not mark one slip down twice: if the Mar 11 traps were left as ticked, lose points in c4 only and compare the Mar 11 fish with the two table lines exchanged. Visit IDs run 4189-4216 and Catch IDs 21487-22147 (661 Catch rows in all). VISITS, in standard time, with hours fished and dial reading: Mar 2 T1: 08:12-08:51, 23.4 h, dial 416,313; Mar 2 T2: 09:08-10:02, 23.2 h, dial 402,480; Mar 3 T1: 08:04-08:47, 23.2 h, dial 420,295; Mar 3 T2: 09:03-10:09, 23.0 h, dial 407,100; Mar 4 T1: 08:09-08:56, 23.4 h, dial 424,348; Mar 4 T2: 09:14-10:38, 23.1 h, dial 411,790; Mar 5 T1: 08:17-09:12, 23.4 h, dial 428,633; Mar 5 T2: 09:31-11:04, 22.9 h, dial 416,743; Mar 6 T1: 09:02-09:07, no sample period, dial 428,633; Mar 6 T2: 09:19-11:21, 12.7 h, dial 419,672; Mar 7 T1: 09:11-09:58, no sample period, dial 428,633; Mar 7 T2: 10:13-12:02, 22.9 h, dial 425,025; Mar 8 T1: 08:06-09:01, 22.1 h, dial 432,900; Mar 8 T2: 09:16-09:37, 21.2 h, dial 429,807; Mar 9 T1: 08:11-08:54, 23.2 h, dial 437,187; Mar 9 T2: 09:09-10:27, 23.5 h, dial 434,848; Mar 10 T1: 08:03-08:46, 23.1 h, dial 441,243; Mar 10 T2: 09:01-10:19, 22.6 h, dial 439,462; Mar 11 T1: 08:08-08:44, 23.4 h, dial 445,197; Mar 11 T2: 09:12-10:16, 22.9 h, dial 444,005; Mar 12 T1: 08:02-08:35, 18.0 h, dial 448,179; Mar 12 T2: 08:53-09:47, 22.6 h, dial 448,414; Mar 13 T1: 08:05-08:49, 23.5 h, dial 452,071; Mar 13 T2: 09:06-10:14, 23.3 h, dial 452,910; Mar 14 T1: 08:14-08:42, 23.4 h, dial 455,896; Mar 14 T2: 08:58-09:36, 22.7 h, dial 457,210; Mar 15 T1: 08:20-08:38, 23.6 h, dial 459,668; Mar 15 T2: 08:55-09:31, 23.3 h, dial 461,571. Each sample period starts when the previous visit to that trap ended and ends when this one began; the first pair start from Mar 1 08:49 (T1) and 09:55 (T2) in the season export. Visit types: 2 for all except Mar 5 T1 = 4, Mar 6 T1 = 6, Mar 6 T2 = 3 (2 is acceptable), Mar 7 T1 = 1. TrapFunction is 1 except Mar 6 T1 = 4, Mar 7 T1 = 4, Mar 6 T2 = 3, Mar 12 T1 = 2. FishProcessed is 1 except Mar 6 T1 = 9, Mar 7 T1 = 9, Mar 8 T2 = 4, Mar 15 T1 = 2. Celsius temperatures for the Fahrenheit days: Mar 12 T1 12.1; Mar 12 T2 12.2; Mar 13 T1 12.3; Mar 13 T2 12.3. FISH BY VISIT, given as individual Chinook rows / sum of their lengths in mm / tallied Chinook / other fish: Mar 2 T1: 14 / 582 / 0 / 3 rows, 3 fish; Mar 2 T2: 26 / 1111 / 0 / 5 rows, 5 fish; Mar 3 T1: 17 / 859 / 0 / 3 rows, 3 fish; Mar 3 T2: 30 / 1558 / 8 / 8 rows, 13 fish; Mar 4 T1: 18 / 700 / 0 / 3 rows, 3 fish; Mar 4 T2: 41 / 1917 / 17 / 6 rows, 6 fish; Mar 5 T1: 22 / 1016 / 0 / 4 rows, 4 fish; Mar 5 T2: 32 / 1484 / 63 / 10 rows, 18 fish; Mar 6 T2: 31 / 1535 / 41 / 14 rows, 24 fish; Mar 7 T2: 30 / 1395 / 96 / 9 rows, 9 fish; Mar 8 T1: 25 / 1072 / 0 / 2 rows, 2 fish; Mar 9 T1: 16 / 623 / 0 / 3 rows, 3 fish; Mar 9 T2: 30 / 1423 / 12 / 8 rows, 8 fish; Mar 10 T1: 18 / 829 / 0 / 1 rows, 1 fish; Mar 10 T2: 42 / 1884 / 0 / 11 rows, 17 fish; Mar 11 T1: 12 / 481 / 0 / 1 rows, 1 fish; Mar 11 T2: 27 / 1213 / 0 / 4 rows, 4 fish; Mar 12 T1: 9 / 431 / 0 / 3 rows, 3 fish; Mar 12 T2: 22 / 920 / 0 / 4 rows, 4 fish; Mar 13 T1: 16 / 858 / 0 / 2 rows, 2 fish; Mar 13 T2: 33 / 1840 / 0 / 3 rows, 3 fish; Mar 14 T1: 6 / 290 / 0 / 1 rows, 1 fish; Mar 14 T2: 16 / 897 / 0 / 2 rows, 2 fish; Mar 15 T2: 10 / 511 / 0 / 2 rows, 2 fish. These use 86 mm for the Mar 4 fish; Mar 13 T1 includes one recapture with no length. CLOCK EVIDENCE. Logger zero counts in standard time: T1 on Mar 8 about 08:10-09:00 (sheet 08:06-09:01) and T2 on Mar 9 about 09:10-10:25 (sheet 09:09-10:27), so no shift. T1 on Mar 10 about 08:05-08:45 (sheet 09:03-09:46), so one hour off. SWAP EVIDENCE. On Mar 11 the T1 logger (20684113) reads zero about 08:10-08:40, which is the sheet ticked T2 less one hour. The T2 logger (20684127) reads zero about 09:15-10:15. From the Mar 10 dial readings (T1 441,243; T2 439,462) the logger counts lead to 445,197 at T1 and 444,005 at T2. LENGTH-WEIGHT CHECK. Young Chinook weigh roughly length cubed (mm) divided by 100,000, in grams, with a normal range of about 0.8 to 1.3 times that. 7.1 g gives 2.26 at 68 mm but 1.12 at 86. 9.8 g gives 1.07 at 97 mm but 1.99 at 79. 2.4 g at 88 mm gives 0.35. 5.1 g at 46 mm gives 5.2. Two more clues support 86 mm: the crew called the fish a smolt, and it was given a vial, which is done only at 75 mm and up. Winter-run sizes start at 84 mm on Mar 4, 87 on Mar 9 and 88 on Mar 10. DEATHS. 9 in all; the only one that is not a small fall-run fry is the Mar 4 fish. RELEASES. Marked, less dead in holding, less pulled, less 50 held back: 1,204-17-9-50 = 1,128; 1,131-14-9-50 = 1,058; 791-11-5-50 = 725. All are FALL and H. Marks: BBY, BBY, BBY+LC. Mean lengths 37.4, 39.6, 69.7 mm; ranges 34-42, 35-45, 61-78. RECAPTURES BY TRAP (T1, T2): R26-03 8, 14; R26-04 6, 19; R26-05 9, 16; UNK 1, 0. The Mar 13 unclear fish: R26-04 fish were 35-45 mm with dye already faint on Mar 13, while R26-05 fish were 61-78 mm with strong dye. R26-03 dye was gone by Mar 9. ORIGIN. 466 Chinook rows are U and 83 are H (10 adipose-clipped, 73 recaptures). The release log itself describes hatchery Chinook with adipose fins intact, which shows an unclipped Chinook cannot be assumed wild. SPECIES. Steelhead = 103 Oncorhynchus mykiss; Threadfin = 112 Dorosoma petenense; Wakasagi = 122 Hypomesus nipponensis; Hitch = 211 Lavinia exilicauda; Hardhead = 212 Mylopharodon conocephalus; Blackfish = 213 Orthodon microlepidotus; Squawfish = 214 Ptychocheilus grandis; Splittail = 215 Pogonichthys macrolepidotus; Golden shiner = 218 Notemigonus crysoleucas; Carp = 219 Cyprinus carpio; Sucker = 221 Catostomus occidentalis; White cat = 231 Ameiurus catus; Channel cat = 234 Ictalurus punctatus; Skeeterfish = 241 Gambusia affinis; Silverside = 245 Menidia audens; Prickly sculpin = 251 Cottus asper; Logperch = 263 Percina macrolepida; Tule perch = 266 Hysterocarpus traskii; Stickleback = 271 Gasterosteus aculeatus; Green sunfish = 281 Lepomis cyanellus; Bluegill = 282 Lepomis macrochirus; Redear = 283 Lepomis microlophus; Lamprey ammocoete = 300 Petromyzontidae (not identified further); P. lamprey, eyed, silver = 301 Entosphenus tridentatus; River lamprey, eyed = 302 Lampetra ayresii. LifeStage for lamprey is AMM or MAC; other non-salmonids NA.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Clock change. The database keeps standard time. Daylight time began Mar 8, 2026, but the weekend crew's sheets for Mar 8-9 still match the standard-time loggers to within five minutes. From Mar 10 the sheets run one hour ahead of the loggers. A professional compares every visit with the logger, not just the calendar.
- Swapped trap numbers on Mar 11. The sheets look normal and were initialed by the field lead, and the tissue envelope repeats the mistake because the same crew wrote it. The dial counter, the RPM and the logger serial numbers in the template's lkpTrap tab show which trap is which. The fix changes the sample hours for Mar 11 and 12.
- Hidden stop. On Mar 12 trap T1 stood still from about 01:34 to 06:52 and then freed itself. The crew wrote that it was spinning fine. Only the logger, or a dial count that is too low for the RPM, shows it. The jam at T2 on Mar 6 is obvious, but its stop time is only in the logger.
- Length conflicts. For two fish the sheet and the tissue log give different lengths. Weight is about length cubed, so each fish's weight fits only one length; once the log is right and once the sheet is. The first fish was also recorded dead, so the correction turns a spring-size death into a winter-run-size death that the project manager must know about. Two other fish cannot be settled and must be flagged.
- Trial marks. Two releases share the same brown dye. The release log's mark checks show that the older dye had faded by Mar 13 and that 7 of 50 clipped fish showed no visible clip. Dye strength, fish length and date together place each fish, and one truly cannot be placed. An adipose clip is a hatchery clip, not a trial mark.
- Blank sheets that mean different things (cone up, fish let go uncounted, true zero), and unclipped fish that mean different things (unknown for Chinook, natural for steelhead).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Chinook salmon rows and visit readings are keyed completely and correctly from the 28 scans. | Catch tab has 549 Chinook rows (taxon 101) adding to 780 fish: 543 individual rows plus 6 tally rows of 8, 17, 63, 41, 96 and 12. Lengths add to 25,429 mm (25,411 if the Mar 4 fish was left at 68; judge that in c6) and weights to 624.9 g. Compare row counts and length sums by visit with the table in 'answers'; at most 2 visits differ. Water temperatures for Mar 12-13, written in Fahrenheit (53.8 to 54.1), are stored in Celsius, about 12.1 to 12.3. |
| c2 | 6 | Other fish are complete and crew nicknames are matched to the right scientific names. | 112 non-Chinook rows adding to 141 fish, all matched to the taxon codes listed in 'answers'. Look hardest at squawfish = 214 Ptychocheilus grandis, skeeterfish = 241 Gambusia affinis, blackfish = 213 Orthodon microlepidotus, wakasagi = 122 Hypomesus nipponensis (not 121, delta smelt), threadfin = 112, lamprey ammocoete = 300 (family only), eyed silver P. lamprey = 301, river lamprey = 302. |
| c3 | 13 | Sheet times are put on Pacific Standard Time, including the two days the crew's clock was not changed. | Daylight time began Sunday Mar 8, 2026. Mar 10-15 visit times are one hour earlier than the sheets (Mar 10 T1 is 08:03-08:46). Mar 8 and 9 times are kept as written (Mar 8 T1 08:06-09:01, Mar 9 T2 09:09-10:27), because the cone loggers show the traps stopped at exactly those times in standard time. Sample start and end times follow. The exception is explained in the note or comments. |
| c4 | 10 | The Mar 11 sheets, which have the two trap numbers swapped, are entered under the right traps. | The sheet ticked T2 (09:08-09:44, dial 445,197, RPM 2.8, 12 Chinook) is entered as T1. The sheet ticked T1 (10:12-11:16, dial 444,005, RPM 3.3, 27 Chinook, vial KB26-0261) is entered as T2. Their fish move with them, the visits are flagged C with the reason, and the sample periods and hours for Mar 11 and 12 follow the true traps. |
| c5 | 9 | Hours fished are cut for the two nights the cone stopped, and both visits are coded correctly. | Mar 6 T2: 12.7 h (stopped about 23:47 on Mar 5 and was still jammed at 09:19), TrapFunction 3. Mar 12 T1: 18.0 h (stopped about 01:34 to 06:52, then freed itself), TrapFunction 2, although the crew ticked 'turning' and wrote 'spinning fine'. Accept within 0.2 h. |
| c6 | 8 | Two fish whose lengths differ between sheet and tissue log are each settled the right way. | Vial KB26-0240 (Mar 4 T2, row 24; sheet 68 mm, log 86 mm, 7.1 g) is entered as 86 mm, flagged C, run WINT. Vial KB26-0260 (Mar 10 T2, row 31; sheet 97 mm, log 79 mm, 9.8 g) stays 97 mm, run WINT. The reason is that the weight fits only that length. |
| c7 | 6 | Two fish with impossible length-weight pairs are flagged as questionable, not corrected by guesswork. | Mar 9 T2 row 12 (88 mm, 2.4 g, vial KB26-0256): both values kept, flagged Q for the weight, run WINT because the tissue log confirms 88 mm. Mar 12 T2 row 9 (46 mm, 5.1 g, no vial): both values kept, flagged Q, run NR because the length itself is in doubt. |
| c8 | 6 | The four visits with no fish listed are told apart, with no invented catch. | Mar 6 T1 and Mar 7 T1: cone was up, so FishProcessed 9, TrapFunction 4, no sample period or hours (despite the '0' on the sheets). Mar 8 T2: fished 21.2 h, fish let go uncounted, FishProcessed 4, no Catch rows; the '\~35' appears only as a comment. Mar 15 T1: fished 23.6 h and caught nothing, FishProcessed 2. |
| c9 | 8 | Recaptured trial fish are tied to the right release, including the unclear marks on Mar 10 and 13. | R26-03 has 22 recaptures, R26-04 has 25, R26-05 has 25, and 1 is UNK. The two 'BB strong' fish on Mar 13 T2 (71 and 66 mm) go to R26-05 even though no clip was seen. The 'BB faint' fish of 39-41 mm on Mar 13-14 go to R26-04. The unmeasured 'BB jumped' fish on Mar 13 T1 is UNK. The adipose-clipped 78 mm fish on Mar 10 T1 is not a recapture, though its recapture box is ticked. |
| c10 | 6 | Origin is coded differently for unclipped Chinook (unknown) and unclipped steelhead (natural). | All unclipped, undyed Chinook are U, including tally rows, because most hatchery fall-run Chinook in the Central Valley are released unclipped. The 10 adipose-clipped Chinook and all trial recaptures are H. The 3 unclipped steelhead (241, 31 and 188 mm) are N, because Central Valley hatcheries clip all their steelhead. The 5 clipped steelhead are H. Accept N for winter-size unclipped Chinook if the reason is given. |
| c11 | 4 | Run codes are right for both trial fish and wild-caught fish. | Measured non-trial Chinook by length-at-date: 409 FALL, 40 SPR, 19 WINT, 1 LFALL (171 mm, Mar 3 T2), and 1 NR (the 46 mm fish). All recaptures are FALL by method REL. 24 of them, 66 mm or longer, would wrongly come out as SPR from the table. Allow 3 rows either way. NR is fine for the unmeasured recapture. |
| c12 | 4 | The three releases have the right number of fish released and the right standard time. | R26-03: 1,128 fish, Mar 3 18:34. R26-04: 1,058 fish, Mar 9 18:42. R26-05: 725 fish, Mar 12 18:44. The last two are an hour earlier than the log because it was kept on daylight time (sundown 'about 7:05' and 'about 7:10'). |
| c13 | 5 | The note tells Ryan that a dead fish is now a winter-run-size Chinook that may need reporting. | The note says the dead Chinook of Mar 4 (trap T2, vial KB26-0240) is winter-run by length after correction, that winter-run is a listed endangered fish, and that Ryan should check or make the death report required under the project's permits. Any wording that gives him the fish, why it matters and the action earns full points. |
| c14 | 4 | The one-page note gives each person their own follow-up items, with enough detail to act. | About one page, plain, with the main points first. It covers at least four of these, each with date and trap or vial: Darnell to confirm and correct the Mar 11 trap numbers; the clock left unchanged Mar 8-9; the new meter reading Fahrenheit Mar 12-13; Selam to correct vial 0260's length (97) and vial 0261's trap (T2); the overnight stop at T1 on Mar 12; the uncounted catch on Mar 8; the fish left flagged. |

Fatal mistakes:

- The workbook cannot be imported: tabs or column headings were changed, or Catch rows are not linked to visits by VisitID.
- A large part of the packet is missing, sampled or made up, such as fewer than 24 of the 28 visits or fewer than 500 Chinook rows.
- Fish measurements were changed or invented without any flag, comment or mention in the note.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
