# Build the monthly room closure report program

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mining and Geological Engineers, Including Mining Safety Engineers](../README.md) › everyday assignment for O\*NET task 3572

> **O\*NET task:** Design, develop, and implement computer applications for use in mining operations such as mine design, modeling, or mapping or for monitoring mine conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python program that turns a salt mine's roof-to-floor closure readings into the monthly status report and station map, then run it for May 2026. |
|:---|:---|
| Employer (invented) | Calumet Salt Company, Chicago, IL (Conneaut Mine, Ohio) |
| To hand over | Python program with settings file and one-page how-to, plus the May report (Excel workbook, DXF map, PDF map) |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ground control meeting, Thu May 28, 2026**  
> Present: Heather Castillo, Austin Kealoha, Denise Henry, Hiroshi Rose (by phone from Conneaut)  
> Notes: H. Castillo
>
> **Closure report**
> - Hiroshi builds the monthly report by hand and colors a print for the map. Two days' work each time. Agreed to replace it with a program.
> - May round finished yesterday. Nobody has worked it up yet.
>
> **Action item (you): write the program and run May with it. Due Fri June 5.**
>
> - Python script Hiroshi can run from the command line each month. Give it a report date and the last report date, and it turns out the full report in GC-07 section 7.6.
> - Inputs as they are now: reading log export, station register, Denise's base map. The log export is cumulative, so next month's file will be this one plus new rows. Don't change the input files.
> - Output: an Excel workbook (status table, trend charts, queries) and the station map as DXF, plus a PDF of the map for the wall, 11 x 17.
> - Follow the calculations in section 7 exactly. Trigger levels and window lengths go in a settings file, not in the code. We review them in July.
> - Check it against April. Hiroshi's April report (4/29, last report 4/1) is right, and the program should give the same numbers and levels.
> - The mine PC has Python 3.11 with pandas, numpy, openpyxl, matplotlib and ezdxf. IT won't add anything else.
> - Hiroshi isn't a programmer. Include one page on how to run it and what to do when it stops with an error.
>
> **Hand over:** one zip with the script, settings file, how-to page (.docx or .pdf), and the May report (report date 5/27, last report 4/29): workbook, DXF and PDF map. In your cover note, tell Austin and me anything in May we need to act on now.
>
> Files attached:
> - closure_readings_log.csv
> - GC-REG-02_station_register.xlsx
> - GC-07_Section_7_closure_monitoring.pdf
> - CM-BASE-01_mine_base_map.dxf
> - Closure_Report_2026-04-29.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CM-BASE-01\_mine\_base\_map.dxf](inputs/CM-BASE-01_mine_base_map.dxf) · CAD drawing (DXF), 193 KB
- [Closure\_Report\_2026-04-29.xlsx](inputs/Closure_Report_2026-04-29.xlsx) · Excel workbook, 15 KB
- [GC-07\_Section\_7\_closure\_monitoring.pdf](inputs/GC-07_Section_7_closure_monitoring.pdf) · PDF, 7 KB
- [GC-REG-02\_station\_register.xlsx](inputs/GC-REG-02_station_register.xlsx) · Excel workbook, 10 KB
- [closure\_readings\_log.csv](inputs/closure_readings_log.csv) · CSV table, 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Closure\_Report\_Program\_and\_May\_2026.zip](output/Closure_Report_Program_and_May_2026.zip) · ZIP archive, 416 KB

Covering note. The graders had it too.

> Heather, Austin,
>
> **Act now: E7-05 is Red (East 7, #4 entry at XC8).** Please don't wait for the June 5 handover. GC-07 calls for a barricade and no travel through the opening, and Austin told the same shift. There is no re-entry until the ground control engineer has inspected it, and it is read daily.
> - **Why it's Red:** the current rate is 3.87 mils/day against 1.94 before, an acceleration ratio of 2.00. Red starts at 1.75.
> - **Trend:** the last four intervals ran 2.5, 3.4, 3.9 and 4.4 mils/day. Dropping either May reading still leaves it Red.
>
> **Inspect within 7 days (by June 3, counting from the report date):**
>
> | Station | Reason |
> |---|---|
> | E7-06 | New Yellow, acceleration ratio 1.52. It is about 350 ft from E7-05 in the same entry, so look at the two together. |
> | E9-03 | New Yellow, 10.34 mils/day in a New opening. Slowing. |
> | E8-03 | New Yellow, 3.64 mils/day. It is slowing too, but it passed 180 days and now falls under the Established limits. |
> | MN-06, W6-04 | Still Yellow, on rate and on strain. |
>
> **Also in May:**
> - **E6-03** is Not rated and overdue. Stockpiled salt has blocked it since the April 28 reading, so access needs clearing.
> - **E7-02** lost its old roof pin when the back scaled off. It rates Green, but have someone look at the back there. Its total includes a 0.020 in estimate for the pin change.
> - **E8-04** becomes Established on May 30. At its present 3.55 mils/day it turns Yellow that day, before the next report.
> - **W6-02**'s May 27 reading (243.072) was left out, probably swapped digits for 234.072. It stays Green on its earlier readings. Read it again next round.
>
> May totals are 1 Red, 5 Yellow, 31 Green and 2 Not rated.
>
> **April check:** the program matches Hiroshi's April status table in every cell for all 38 stations. The trend data and the query also match.
>
> **For Hiroshi and the July review:**
> - **Pin changes:** when old and new pins are read on the same day, I count them as one point in the rate. GC-07 doesn't say, but MN-03's April ratio only matches that way. I'd add it to the procedure.
> - **Station names:** "E7-5" and "E7-6" in the May 12 log were taken as E7-05 and E7-06. The program lists fixes like these on the Queries sheet, and it stops if a station isn't in the register.
> - **Additions:** I added an Overdue column and a sheet listing the settings used.
> - **Not tested on the mine PC:** the calculations and workbook ran on Python 3.11, but the map only on a newer version. Hiroshi should run April there first; the how-to page gives the command.
> - **Before issuing:** "Issued by" on the May report is blank for him to fill in.
>
> Files are in output/:
> - Closure_Report_Program_and_May_2026.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The program runs, matches every station figure in April's report, and gives a sound May workbook and map. But the note telling managers about the dangerous opening, which was specifically asked for, is missing.
  - Write the missing cover note: lead with station E7-05, now Red (barricade, stop travel, tell the superintendent that shift), then the new Yellow stations and the unread one. (12 minutes)
- **15 minutes** (counts). The program runs, matches April's report exactly, and the May workbook and maps are sound. But the requested note telling managers what is urgent is missing, and one location now needs closing off immediately.
  - Write the missing cover note, leading with station E7-05 now Red: barricade it, stop travel, tell the superintendent the same shift; then list the Yellow stations and the blocked, overdue one. (15 minutes)
- **15 minutes**. The program runs, matches April's numbers and levels, and the May workbook and maps are sound. But the requested note telling managers what to act on now is missing, and one spot needs closing immediately.
  - Write the missing cover note: station E7-05 is Red, so barricade it, stop travel and tell the superintendent this shift; then list the Yellow inspections and the blocked station E6-03. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The requested cover note on urgent May items is not in the files. It should lead with station E7-05, now Red: barricade it, stop travel and tell the superintendent the same shift. Managers must find this in the workbook or map. *(missing)*

The verdict: The program runs, matches the April report exactly, and produces a correct May workbook and maps with clear instructions. The requested cover note is missing, so nothing tells the managers directly that one station has gone Red and must be barricaded.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | worse | worse | worse |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | The program runs cleanly, reproduces the April report exactly, and works up May correctly, including misnamed stations, changed pins and a bad reading. | The program runs cleanly, reproduces every April figure and level exactly, and catches the May log problems without changing the input files. | The program runs cleanly, reproduces the April report's numbers and levels, and handles May's bad readings, pin change and misnamed stations correctly. |
| What holds it back | The requested cover note is missing, so nobody directly tells the managers that E7-05 is Red and must be barricaded now. | The requested cover note is missing, so nothing tells the managers directly to barricade station E7-05, now Red, the same shift. | The requested cover note is missing, so nothing tells the managers directly that E7-05 is Red and must be barricaded now. |
| Why this grade | The program, workbook, maps and how-to page all work, and April matches exactly. The urgent-items note is missing, a real safety gap, but the Red station and its response are plain on the map and status table. | The program, workbook, maps and one-page guide work and match April exactly. The missing urgent note is a real safety gap, though the Red station and its response are plain in the workbook and the map flags it. | The program, May report, map and how-to page are correct and ready to use, and April checks out. The urgent warning has no cover note, but the Red station heads the map's action list and is marked in the workbook. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program ran cleanly, reproduced every figure in April's trusted report, and regenerated the May status table exactly. Workbook, map and instructions are complete, and the note puts the one dangerous location first.
- **Nothing** (counts). The program ran, matched every number in the trusted April report, and reproduced the May one. The map, charts, settings file and instructions are complete, and the cover note puts the one dangerous spot first.
- **Nothing**. The program runs, matches every cell of April's status table, and reproduces the May report. The dangerous location is correctly flagged. Maps, charts, instructions and the cover note are clear and complete.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs, reproduces the April report exactly and works up May correctly. The cover note rightly leads with the one opening that must be barricaded now. The workbook, maps and one-page guide are complete and usable, and no mistakes were found.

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
| What it does best | The program reproduces April's report exactly, handles every trap in the May data, and the note leads with the one Red station needing a barricade. | The program reproduces April's status table exactly, and the cover note opens with the one Red station and what must be done there now. | The program reproduces April's status table exactly, and the note puts the one Red station first with the required barricade and no-travel response. |
| What holds it back | The map step was not tested on the mine PC's Python 3.11 setup, so Hiroshi must confirm it on first run. | The map step was not tested on Python 3.11, the mine PC's version, so Hiroshi has to prove it there first. | The map part was not tested on the mine PC's Python version, so Hiroshi must prove it there himself. |
| Why this grade | I ran it: April's numbers and levels match, the input files stay unchanged, and May flags the dangerous opening correctly. The map, workbook and one-page guide are ready to use, and the cover note says what to do first. | I ran the program: April matched the trusted report in every status cell, and May reproduced. It handles misnamed stations, pin changes and a bad reading, the map is clear, and the safety warning comes first. | I ran it: April matches the trusted report in every cell, and May ran cleanly and handled the messy log entries. The map, workbook and how-to page are ready to use, and urgent hazards are flagged clearly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent recalculation of April (4/29) from the log and register: all 38 stations match Hiroshi's report for class, last reading, closure, strain, rates, ratio and level
- Independent recalculation of May (5/27): all 39 stations match the submitted Status sheet; 1 Red, 5 Yellow, 31 Green, 2 Not rated
- Ran the script for 4/29 against 4/1: the status values, trend data and the one query match the April workbook, as the message claims
- Ran the script for 5/27 against 4/29: same levels and the same 11 queries as delivered; the log, register and base map were byte-identical afterwards
- Ran the whole program, map included, on Python 3.11 with ezdxf 1.1.3: it completed, with the same levels and a correct map
- Ran a made-up June log (May file plus new rows): it completed and the queries covered the right dates
- Error cases (bad date, dates in the wrong order, station not in the register): each stopped with a clear message
- Queries sheet against the log: NR entries, reread, pin change estimate (0.020 in), three missing temperatures, left-out W6-02 reading, overdue E6-03 and name fixes are all there and correct
- Cover note claims: E7-05 interval rates, still Red with either May reading dropped (ratios 2.02 and 1.86), E7-06 about 350 ft away, E8-04 Established and Yellow on May 30, and the MN-03 same-day pin rule all check out
- DXF: base map layers and entity counts unchanged, stations at register coordinates on one layer per level, labels correct, audit clean
- PDF map: one 11 x 17 landscape page, 1 in = 400 ft scale correct, labels readable, colors and side list match the workbook
- Settings file holds every trigger level and window in GC-07 section 7 with the right values
- Trend charts: all six Yellow and Red stations are charted and legible
- How-to page: fits one page, and its commands and error advice match what the program does

Inspector 2:

- Wrote a separate GC-07 sec. 7 calculation: all 38 April stations match Hiroshi's report, and all 39 May stations match the submitted workbook (class, total, strain, rates, ratio, level)
- Reran the program for April: Status table, Trends data and Queries match Hiroshi's April workbook cell for cell, except the 'Issued by' line
- Reran the program for May: every cell of the workbook matches the submitted one, and the input files were unchanged (checksums)
- Ran five earlier report dates (Oct 2025 to Apr 1 2026) and a made-up June log with new rows added: the status tables match my own calculation
- Checked the cover note: E7-05 3.87/1.94 = 2.00 Red, interval rates, still Red with either May reading dropped, 350 ft to E7-06, E8-04 Established May 30, E7-02 0.020 in estimate, W6-02 reading left out. All correct
- Checked May Queries against the log: not read, pin change, reread, 3 missing temperatures, left-out reading, overdue and name fixes are all listed
- DXF: base entities and layers unchanged, 39 stations at register coordinates on the correct level layers, retired W5 stations left off, no audit errors
- PDF map is 17 x 11 in, one page; colors, labels and rates match the status table and can be read
- Trend charts: one for each of the 6 Red and Yellow stations, with correct data
- Error cases (missing date, dates reversed, unknown station, pin set going back, missing map) stop with clear messages
- Changing trigger and window values in the settings file changes the results as expected
- How-to page is one page and its commands and error messages match the program; the script compiles on Python 3.11 (full run was on 3.13)

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. April check (report date 4/29/2026, last report 4/1/2026): all 38 stations reproduce Hiroshi's report; 0 Red, 4 Yellow (MN-06, E7-05, W6-04, E8-06), 32 Green, 2 Not rated (E9-03, E9-04). E9-05 does not appear (installed 5/13); the W5 stations were retired 2/10/2026.
   - The work **agrees**
2. May run (5/27/2026, last report 4/29/2026): 39 active stations; 1 Red, 5 Yellow, 31 Green, 2 Not rated.
   - The work **agrees**
3. E7-05 is Red in May, up from Yellow: current rate 3.87 mils/day against a prior rate of 1.94, ratio 2.00 (red at 1.75). Its rate alone is Yellow. Total closure 1.629 in, strain 0.68%. Section 7.5 calls for barricading, telling the superintendent the same shift, engineer inspection and daily readings, so the cover note should lead with it. The 5/12 readings for E7-05 and E7-06 are logged as E7-5 and E7-6 and must be matched to those stations.
   - The work **agrees**
4. May Yellow stations: MN-06 (rate 3.51, Established); E7-06 (rate 2.81 over 1.84, ratio 1.52, was Green, next to E7-05); W6-04 (strain 1.06%, total 2.540 in); E8-03 (rate 3.64, was Green, changed because the opening passed 180 days and is now Established at 198 days); E9-03 (rate 10.34, New opening, no prior rate, was Not rated).
   - The work **agrees**
5. E8-06 improves from Yellow to Green (rate 7.05, New opening at 127 days, limit 8.0).
   - The work **agrees**
6. May Not rated: E6-03 (not read 5/12 and 5/26, only two readings in the window, last accepted 4/28, 29 days, so also Overdue) and E9-05 (installed 5/13, only two readings).
   - The work **agrees**
7. May queries (4/30 to 5/27): W6-02 reading of 243.072 in on 5/27 left out (about 9 in from the last accepted L of 234.115 in, digits look transposed from 234.072), station still Green at 0.89 mils/day on three readings; E6-03 not read twice and overdue; E7-02 new pins 5/12 with an estimated 0.020 in added over 14 days; E9-01 reread 5/13; no temperature on E8-04 5/12, W6-06 5/13 and E7-04 5/26 (74 F used).
   - The work **agrees**
8. Corrections that must be in the numbers: tape zero constants by date (TE-02 -0.006 to +0.023 on 11/17/2025; TE-01 0.000 to +0.017 on 2/9/2026), temperature correction to 68 F, Mains stations logged as M-xx before September 2025 mapped to MN-xx, closure carried across pin changes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
