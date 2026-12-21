# Code a week of machine traffic counts

[All jobs](../../../README.md) › [Transport](../../README.md) › [Traffic Technicians](../README.md) › everyday assignment for O\*NET task 8640

> **O\*NET task:** Gather and compile data from hand count sheets, machine count tapes, or radar speed checks and code data for computer input.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn ten stations' recorder tapes, set sheets and hand counts into a fixed-width load file and a matching count summary workbook for a regional planning agency. |
|:---|:---|
| Employer (invented) | Thread Creek Engineering & Survey, Inc., Flint, MI |
| To hand over | Fixed-width load file and Excel count summary |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lori Santos <lsantos@threadcreekeng.com>  
> **To:** Joseph Young <jyoung@threadcreekeng.com>  
> **Date:** Friday, October 9, 2026, 7:42 AM  
> **Subject:** Batch 2641: code and compile for TRPC
>
> Joseph,
>
> Elizabeth and Gary pulled the last of the recorders yesterday, so batch 2641 is ready to code. Ten stations, set Monday the 5th and picked up Thursday the 8th. I need the two files that go to Leticia Weber at Tri-Rivers:
>
> 1. TR2641.txt, the load file
> 2. TR2641_Summary.xlsx, the count summary
>
> Attached:
>
> - Batch2641_Recorder_Tapes.txt: all ten downloads, one after another
> - Batch2641_Set_Sheets.pdf: one per station
> - Batch2641_Hand_Counts.pdf: the one-hour check counts, not yet totaled
> - TRPC_Count_Submittal_Guide_Rev7.pdf: their rules and record layouts
> - TRPC_Station_List_2026.xlsx
> - TR2640.txt: last week's load file, which they accepted, if you want to see the layout filled in
>
> Follow the guide to the letter. Read every set sheet before you touch that station's tape. The hose layouts are not all the same, and the crews wrote down what went wrong.
>
> All ten stations go in both files, including any we can't use. In the remarks on the Batch sheet, say what you did to each station's data and why. Be specific, with times: "bad hose" is not a remark. Gary will schedule resets from that sheet, so anything that needs a recount must be plain to see.
>
> The volumes, AADTs and hand counts in the summary have to match the load file exactly. Check the record count and control total before you send it to me. Date the file the day you finish it.
>
> I want both by noon Tuesday. I review them that afternoon, and they go to Leticia on Wednesday.
>
> Lori
>
> Lori Santos, P.E.  
> Traffic Data Manager  
> Thread Creek Engineering & Survey, Inc., Flint, MI

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Batch2641\_Hand\_Counts.pdf](inputs/Batch2641_Hand_Counts.pdf) · PDF, 57 KB
- [Batch2641\_Recorder\_Tapes.txt](inputs/Batch2641_Recorder_Tapes.txt) · text, 64 KB
- [Batch2641\_Set\_Sheets.pdf](inputs/Batch2641_Set_Sheets.pdf) · PDF, 50 KB
- [TR2640.txt](inputs/TR2640.txt) · text, 3 KB
- [TRPC\_Count\_Submittal\_Guide\_Rev7.pdf](inputs/TRPC_Count_Submittal_Guide_Rev7.pdf) · PDF, 145 KB
- [TRPC\_Station\_List\_2026.xlsx](inputs/TRPC_Station_List_2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TR2641.txt](output/TR2641.txt) · text, 6 KB
- [TR2641\_Summary.xlsx](output/TR2641_Summary.xlsx) · Excel workbook, 39 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lori,
>
> Both files for batch 2641 are ready for your review: `TR2641.txt` and `TR2641_Summary.xlsx`. All ten stations are in both. The load file has 66 records and a control total of 87,994. I re-read it by column position, and the volumes, AADTs and hand counts match the summary exactly.
>
> | Station | Road | Status | AADT | Last AADT | What to know |
> |---|---|---|---|---|---|
> | 250114 | Belsay | 1 | 7,400 | 7,100 | Clean |
> | 250121 | Genesee | 1 | 6,400 | 6,800 | Hose A was SB; set 60 ft N of the usual spot |
> | 250126 | Irish | 1 | 8,700 | 8,600 | NB by subtraction |
> | **250139** | **Atherton** | **9** | **None** | 3,600 | **Recount needed** |
> | 250143 | Stanley | 1 | 1,500 | 1,500 | Clock 1 hour slow; all times moved 1 hour later |
> | 250207 | Elms | 1 | 4,700 | 4,500 | SB by subtraction |
> | 250218 | Morrish | 2 | 5,100 | 5,300 | Tuesday only |
> | 250224 | Duffield | 1 | 930 | 840 | Hose A was SB |
> | 250233 | Maple | 1 | 6,000 | 6,100 | Raw axles halved, hour by hour |
> | 250241 | Reid | 1 | 2,800 | 2,050 | Change flag Y, up 36.6%; EB by subtraction |
>
> **For Gary**
> - **250139 needs a recount.** The WB hose recorded zero from 18:00 Monday through pickup, so there is no usable day. Elizabeth noted rough pavement that would not hold nails, so the reset needs a better way to anchor the hose.
> - **250218 does not need a recount.** A mower cut the SB hose Wednesday, and the count was zero from 13:45 on. TRPC accepts one usable day.
> - **Three recorders need attention before they go out again:** 3298 (clock on standard time), 3317 (won't take divide by 2) and 3301 (keypad sticking). This list is not in the summary, since that goes to Leticia.
>
> **Please check**
> 1. **File date.** I dated the load file October 9, 2026, the day of your request. My computer's clock reads December 11, which doesn't fit your schedule. If you want another date, change columns 28–35 of the first line.
> 2. **Reid Rd (250241).** Its tape has site code 000000. I matched it by recorder 3301 and the 14:30 Monday start. Gary's note about new apartments is the likely reason for the increase.
> 3. **Addition to the Batch sheet.** Below the station table I added the hand counts by direction, so you can check them against the load file. The guide doesn't ask for this block.
>
> All ten hand counts are within 3.0 percent of the recorders; the limit is 10.
>
> Joseph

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

- **Nothing**. Rebuilding the volumes and peak hours from the recorder downloads gave the same figures. Clock, hose and raw-axle problems were handled by the rules, both files agree, and the recount is plain to see.
- **Nothing** (counts). Rebuilding the traffic volumes from the raw recorder downloads gave the same hourly figures and control total. Broken hoses, the slow clock and the odd recorder setting were handled by the rules, and the recount is easy to see.
- **Nothing**. Rebuilding the counts from the recorder downloads gave the same volumes, check counts, peaks and totals. Both files agree, the layout follows the guide, and the one station needing a recount is plain to see, with times and reasons.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both files are ready to send. The volumes, daily traffic estimates, hand counts and peak hours match the recorder tapes, the load file follows the required layout, and the remarks clearly explain each correction and the one station needing a recount.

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
| What it does best | Every hourly volume, peak hour and recorder check count matches the tapes, with each station's hose, clock and axle problems handled correctly. | Every hourly volume, hand count and peak hour I recomputed from the recorder tapes matched, including the stations needing subtraction, clock shift and axle halving. | Every field problem was handled correctly, and the hourly volumes, peaks, record count and control total match a fresh recalculation from the tapes. |
| What holds it back | The Batch sheet is very wide, so its remarks print small and take effort to read on paper. | The Batch sheet is very wide with small print and long remarks, so it is hard to read when printed. | The Batch sheet is very wide with small remarks text, and peak volumes are typed in rather than traceable to 15-minute data. |
| Why this grade | I recalculated the volumes and peaks from the raw recorder tapes and all matched. It avoided every trap in the field notes, flagged the one recount clearly, and explained each station with times. Most technicians would slip somewhere. | Both files follow the agency's rules and agree with each other and the raw data. Every field problem was handled correctly and explained with times, and the one recount is unmistakable. Most technicians would slip somewhere. | Both files are ready to send. The slow clock, raw axle counts, subtracted lanes and failed hoses were all handled by the rules, remarks give exact times, and the one recount stands out. Most technicians would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the volumes, peak hours and hand counts from the field records and they match both files. The file layout and totals check out, and the one station needing a recount is plainly marked with reasons and times.
- **Nothing** (counts). I recalculated the load file's hourly volumes, check counts, totals and peak hours from the raw recordings, and they match. Each station's field problem was handled by the rules, and the one recount is plain to see.
- **Nothing**. I recomputed the hourly volumes, peak hours and recorder check counts from the recorder tapes, and they match. The unusable station is clearly marked for recount, the remarks are specific, and the assumed file date is openly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both files can be relied on: every hourly volume, daily average, hand count and peak hour volume matches the recorder data and the agency's rules. The station needing a recount is plain to see, and no mistakes were found.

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
| What it does best | Every hourly volume, hand count and control total matches the recorder tapes, with each station's hose layout and fault handled correctly. | Every trap in the field sheets was handled correctly, and the load file and summary agree exactly on volumes, AADTs and hand counts. | Every hourly volume, hand-count hour and peak hour matches the raw tapes, with each hose, clock and raw-axle quirk handled correctly. |
| What holds it back | The Batch sheet is very wide with small remarks text, and the recorder repair notes for Gary appear only in the message. | The Batch sheet prints very small with long remarks, and the file date is left for Lori to confirm. | The Batch sheet is very wide with small, dense remarks, and the file date is left for Lori to confirm. |
| Why this grade | I recomputed the counts from the raw tapes and everything matched. It caught the slow clock, raw-axle recorder, swapped hoses and failed hoses, explained each with times, and made the one recount obvious. Most professionals would slip somewhere. | Both files follow the agency's rules, with swapped hoses, a slow clock, raw axle counts and failed hoses treated correctly. The recount is obvious, remarks give times, and testing found no mistake that matters. | I rebuilt the counts from the raw recordings and all matched. Every trap in the field notes was caught, the failed station is unmistakable, and the remarks give exact times. Most technicians would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every hourly directional volume from the tapes with each set sheet's hose layout (swapped hoses, subtraction, 1-hour clock shift, halved raw axles): all V records match the load file
- Checked the load file layout by column: record lengths, record order, direction and day-of-week codes, agency name, trailer 66 records and control total 87,994 all correct
- Totaled the 20 hand-count blocks from the PDF: all C records match, and the same-hour recorder counts match the tapes, including the clock shift at 250143 and halving at 250233
- Recomputed all AADTs, factors by class and rural/urban group, percent changes and change flags: all match, and only 250241 is Y at +36.6%
- Checked usable days: 250139 WB is zero from 18:00 Mon to pickup (status 9), and 250218 SB is zero from 13:45 Wed (status 2). No other station has a dead hose or missing interval on Tue or Wed
- Recomputed the AM and PM peak hours, volumes, highest 15 minutes and PHF for every usable day: all match
- Compared the summary sheets with the load file and the station list (road, class, recorder, last AADT and year): they agree
- Compared the Batch remarks and the message with the set sheets and tapes: times, causes, recount flag and hand-count percentages are supported
- Viewed the Batch page and a station page image and all set sheet sketches: the pages are readable, the recount is highlighted, and hose assignments agree with the sketches

Inspector 2:

- Recomputed all 34 V records (hourly and daily) from the raw tapes, using each set sheet's hose layout, subtraction, 1-hour clock shift and divide-by-1 halving: all match
- Load file structure: record lengths 35/32/42/148/15, field positions, record order, direction codes and weekday codes all agree with Guide Section 6
- Trailer: 66 lines and a control total of 87,994, both confirmed
- Axle and seasonal factors, AADT rounding, status codes and change flags for all ten stations: all match my own calculation
- Hand counts totalled from the sheets (tallies checked on the page images) and matched to recorder counts for the same hour: all 20 C records are right, largest difference 2.97 percent
- Peak hour start times, volumes and peak hour factors for all station-days, including the half-up rounding at 250233: all match
- Summary workbook against load file (volumes, AADTs, hand counts): no differences, and the formulas trace correctly
- Remarks checked against set sheets and tapes: 250139 WB zero from 18:00 Mon, 250218 SB zero from 13:45 Wed, 250143 clock, 250241 site code and apartments are all accurate
- Page images p1 to p9: readable, nothing cut off, recount row easy to see
- File date of 20261009 is an assumption, but the message says so and gives the columns to change; not counted as a mistake

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TR2641.txt has 66 records: 1 H, 10 S, 20 C, 34 V, 1 T. V records come from 8 stations x 2 days x 2 directions plus Morrish 1 day x 2. Control total is 87,994, so the trailer is T00006600087994.
   - The work **agrees**
2. AADTs (avg of day total x axle factor x Oct seasonal factor, rounded): 250114 7,400; 250121 6,400; 250126 8,700; 250143 1,500; 250207 4,700; 250218 5,100; 250224 930; 250233 6,000; 250241 2,800; 250139 none.
   - The work **agrees**
3. Two-way daily axle pairs Tue 10/6, Wed 10/7: 250114 7,885/7,974; 250121 6,768/6,952; 250126 9,427/9,347; 250143 1,627/1,597; 250207 4,974/5,167; 250218 5,444/not usable; 250224 996/982; 250233 6,591/6,273; 250241 3,052/2,938.
   - The work **agrees**
4. 250139 Atherton is status 9, recount: hose B (WB) reads zero from 18:00 Monday 10/5 to pickup, so neither day is usable. It goes in with one S and two C records, AADT zeros, no V records. 250218 Morrish is status 2: hose B (SB) was cut during the 13:30 interval on Wednesday 10/7, so only Tuesday is used.
   - The work **agrees**
5. 250126 Irish, 250207 Elms and 250241 Reid have hose B across both lanes, so the second direction is B minus A (Irish NB, Elms SB, Reid EB). Adding A and B would overstate the two-way volume.
   - The work **agrees**
6. 250143 Stanley: recorder clock was 1 hour slow, so all times move forward 1 hour (local midnight is recorder 23:00 the day before). 250233 Maple: recorder stored raw axles, so each hourly directional total is halved, with halves rounded up.
   - The work **agrees**
7. Change flag is Y only for 250241 Reid: 2,800 against 2,050 in 2022, up 36.6%. The set sheet notes new apartments west of the station. The next largest change is Duffield, up 10.7%.
   - The work **agrees**
8. Hand check differences, two-way, all within 10%: 250114 +0.7%; 250121 +3.0%; 250126 +1.9%; 250139 +0.4%; 250143 +0.5%; 250207 +2.8%; 250218 -0.8%; 250224 -2.4%; 250233 +0.3%; 250241 +0.1%. Example: Belsay hand 393, recorder 402, 402 x .984 = 395.6.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
