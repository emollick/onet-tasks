# QC the spring well logger records

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologic Technicians](../README.md) › everyday assignment for O\*NET task 22303

> **O\*NET task:** Perform quality control checks on data to be used by hydrologists.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Correct and check three months of hourly water level records from five observation wells against hand measurements, then deliver final daily values for a hydrologist. |
|:---|:---|
| Employer (invented) | Hogback Well & Monitoring, Inc., Rapid City, SD |
| To hand over | Excel workbook with daily and hourly levels, tape checks, corrections log and hydrographs |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Harvey <mharvey@hogbackwell.com>  
> **To:** Dylan Roberts <droberts@hogbackwell.com>  
> **Cc:** Brian Romero <bromero@hogbackwell.com>  
> **Date:** Wed, June 10, 2026, 10:52 AM  
> **Subject:** Elk Creek water levels, March 10 to June 9, need QC by Friday
>
> Dylan,
>
> Between meetings so this is quick. Brian pulled the Lower Elk Creek loggers yesterday and the raw files are in the folder: five wells plus the barometer. I need the period QC'd and ready for Adaeze Green by Friday morning. She's the hydrologist on the PW-2 drawdown work and loads our daily values straight into her analysis, so they have to be right before they leave here.
>
> Same as last time. Correct the records per the office QC rules, check them against Brian's tapes, flag what needs flagging. The rules, well info, tape history, PW-2 run log and last period's final dailies are all in the network book. Brian's three field sheets are in the PDF. Read his remarks, a few things happened out there this spring.
>
> Send me one Excel workbook, LEC_water_levels_Mar-Jun_2026.xlsx, with:
>
> - Daily: all five wells in one list, 3/11 through 6/8, same columns as the Dec-Mar tab
> - Hourly: a tab per well with the raw reading, baro, correction, final depth and elevation, and flag
> - Tape checks: logger against tape for every visit, before and after correction
> - Corrections: what you changed, which hours, how much, and why. Adaeze reads this one, so plain sentences please
> - Hydrographs: one chart per well, final record with the tape points on it, and the uncorrected record behind it where we corrected for offset or drift
>
> No separate report. If you had to make a call on something, put it in Corrections.
>
> Thanks. Back at my desk around 4.
>
> Martha
>
> Martha Harvey  
> Monitoring Manager, Hogback Well & Monitoring, Inc.  
> Rapid City, SD

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LEC-1\_1074412\_20260609.csv](inputs/LEC-1_1074412_20260609.csv) · CSV table, 71 KB
- [LEC-2\_1074415\_20260609.csv](inputs/LEC-2_1074415_20260609.csv) · CSV table, 73 KB
- [LEC-3\_1068830\_20260609.csv](inputs/LEC-3_1068830_20260609.csv) · CSV table, 73 KB
- [LEC-4\_V20618\_20260609.csv](inputs/LEC-4_V20618_20260609.csv) · CSV table, 71 KB
- [LEC-5\_1074419\_20260609.csv](inputs/LEC-5_1074419_20260609.csv) · CSV table, 71 KB
- [LEC-BARO\_2051177\_20260609.csv](inputs/LEC-BARO_2051177_20260609.csv) · CSV table, 73 KB
- [LEC\_field\_sheets\_Mar-Jun\_2026.pdf](inputs/LEC_field_sheets_Mar-Jun_2026.pdf) · PDF, 9 KB
- [LEC\_well\_network\_book.xlsx](inputs/LEC_well_network_book.xlsx) · Excel workbook, 30 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LEC\_water\_levels\_Mar-Jun\_2026.xlsx](output/LEC_water_levels_Mar-Jun_2026.xlsx) · Excel workbook, 773 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Martha,
>
> The workbook is ready: all five wells, 3/11 through 6/8, 450 daily rows in the same columns as the Dec-Mar tab. After correction, every well is within 0.02 ft of Brian's tapes at every visit.
>
> **What changed**
> - **LEC-2:** The cable slipped on 5/12 at 07:00, and Brian found the clamp loose on 6/9. I moved everything after that 0.48 ft deeper. Those 28 days are graded F.
> - **LEC-3:** The logger read shallow by 0.08 ft on 4/21 and 0.16 ft on 6/9, with no cause in the notes or the record. I treated it as drift and prorated it. Days from 4/5 on are F.
> - **LEC-5:**
>   - The clock ran an hour ahead from 4/21 because the laptop was on daylight time, so I moved the stamps back.
>   - I removed and filled seven spikes.
>   - The battery gap leaves no daily values for 5/22, 5/23 and 5/24.
> - **LEC-4:** The riser cut needed no correction to depths below land surface. I used the old measuring point before the cut and the new one after.
> - **All but LEC-4:** Three hours of baro on 4/21 are filled and flagged.
>
> The May 19-20 storm rise in LEC-1 and LEC-4 and the PW-2 drawdown in LEC-3 are real, so I left them in.
>
> **Two calls to look at before it goes to Adaeze** (both are in Corrections)
> 1. **LEC-2 slip:** PW-2 shut off about an hour before the jump. I still call it a slip. LEC-2 doesn't respond at other PW-2 starts and stops, the level never came back, and the size matches the cable and the tape.
> 2. **LEC-3 drift:** The straight-line correction is an assumption. If the calibration shows something else, that record should be redone.
>
> **For the office**
> - Brian's 6/9 sheet doesn't say whether the laptop was put back on MST. If it wasn't, the loggers he started that day may also be an hour ahead. Please have him check.
> - The April and June tapes still need to go into the network book. I didn't change the book.
> - I left the "QC by" name off the Daily tab, so add it if you want it there as last time.
>
> The workbook is at `output/LEC_water_levels_Mar-Jun_2026.xlsx`.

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

- **Nothing**. I recalculated every daily and hourly value from the raw files and they matched. The slipped cable, sensor drift, clock error, cut pipe and data gaps were all handled by the office rules and explained plainly.
- **Nothing** (counts). I recalculated every hourly and daily value from the raw files under the office rules, and all matched. The slipped cable, clock error, spikes, gaps and cut well pipe are handled correctly and explained plainly.
- **Nothing**. I recalculated every hourly and daily value from the raw files and all matched. The slipped cable, sensor drift, clock error, spikes and gaps were handled by the office rules and explained plainly. All requested tabs and charts are there.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook can be used as it stands. Recalculating all five wells from the raw files gave the same hourly and daily levels, corrections and grades. The slipped cable, sensor drift, clock error and cut riser are handled correctly and explained plainly. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every daily value holds up on recalculation, and each field problem is caught, corrected under the office rules and explained plainly. | Every field problem (slipped cable, sensor drift, daylight-time clock, cut riser, barometer gap) is caught, corrected by the office rules and explained plainly. | It catches every field problem (slipped cable, sensor drift, daylight-time clock, cut riser) and corrects each by the office rules, with plain reasons. |
| What holds it back | Hourly results are pasted values rather than live formulas, so a checker must rebuild the math to trace a correction. | Hourly and daily values are pasted numbers rather than live formulas, so a reviewer cannot trace the calculation by clicking through cells. | Hourly values are typed in rather than live formulas, and on the LEC-3 chart the corrected and uncorrected lines are hard to tell apart. |
| Why this grade | All five wells' daily figures matched an independent recalculation. It caught the slipped cable, sensor drift, wrong clock, cut riser, spikes and gaps, kept the real storm rise, and explained each decision clearly enough to use immediately. | I recalculated the daily values from the raw files and they matched. All the traps in the field notes were handled correctly, every requested tab is there, and the judgment calls are explained so the hydrologist can trust them. | All five wells are corrected properly, match the hand measurements, and give daily values the hydrologist can load as they are. Each decision is explained plainly. Most technicians would miss or mishandle at least one of this spring's traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every daily value from the raw files and all matched. The slipped cable, sensor drift, clock error, cut riser and data gaps were handled by the office rules and explained plainly. All requested tabs and charts are there.
- **Nothing** (counts). Recalculating the daily values from the raw files gave the same numbers. The office rules were followed, each field problem was handled correctly, every requested tab is there, and the judgment calls are explained plainly.
- **Nothing**. Recalculating from the raw files reproduced the daily values to within rounding. The slipped cable, sensor drift, clock error, cut riser and gaps were handled by the office rules and explained plainly. All requested tabs and charts are there.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is correct and ready to use. Every hourly and daily value matched an independent recalculation from the raw files, the cable slip, sensor drift and clock error are handled by the office rules, and the reasons are plainly explained. No mistakes were found.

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
| What it does best | Every trap in the field notes is caught and corrected by the office rules, and the daily values match an independent recalculation. | It catches every field problem, including the slipped cable, sensor drift, clock error and cut riser, and corrects each one by the office rules. | It catches every field problem, including the slipped cable, sensor drift, daylight-time clock and cut riser, and corrects each one by the office rules. |
| What holds it back | Hourly tabs hold typed-in values rather than live formulas, and the LEC-3 chart's before and after lines are hard to tell apart. | The LEC-3 daily remarks repeat a drift note on every row, which adds clutter to the table the hydrologist loads. | Hourly and daily results are pasted as fixed values rather than live formulas, so a reviewer cannot trace or rerun the corrections in the workbook. |
| Why this grade | All 450 daily rows check out. The slipped cable, sensor drift, wrong clock, cut riser and data gaps are each handled correctly and explained plainly. Most technicians would miss or under-explain at least one of these. | I recalculated the daily values from the raw files and they matched to rounding. All the traps in the field notes were handled correctly, explained plainly, and the uncertain calls were raised before release. | Recalculating the daily values from the raw files matched throughout. Every trap in the field notes was handled correctly, the reasons are in plain sentences, and the uncertain calls are flagged. It could go to the hydrologist as is. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all five hourly records from the raw CSVs (baro at 0.33456, clock fix, spikes, gaps, reference, step, drift): all 10,928 hourly rows match on final depth, elevation, correction and E flags, with 0 differences
- Recomputed all 450 daily rows (mean, elevation, hours used, hours estimated, grade, M days): 0 differences
- LEC-2 slip: the record jumps 0.47 ft between 06:00 and 07:00 on 5/12 and the 6/9 tape is off by 0.484 ft; step size, start hour and F grade follow the rules
- LEC-3 drift: 0.082 ft on 4/21 and 0.155 ft on 6/9, prorated by time; the change from G to F on 4/5 is correct
- LEC-4 riser cut: the measuring point change and the lower logger cancel below land surface; both 4/21 tapes and the 6/9 tape check within 0.02 ft
- LEC-5: one-hour clock shift from 4/21 17:00 MST, seven spikes, 3-hour fill and 61-hour blank all confirmed
- Baro gap 4/21 18:00 to 20:00 is filled by straight line and flagged in the four non-vented wells
- Tape checks: tape runs, times, clocks and formulas agree with the three field sheets; no formula errors
- Corrections tab: hour counts, dates, spike table, storm rise sizes, PW-2 stop at 06:02 on 5/12 and the 1 to 2 ft LEC-3 drawdown all confirmed
- Rendered the five hydrographs: final record and tape points show on each, the uncorrected record shows behind LEC-2 and LEC-3, nothing is clipped, and the LEC-5 gap is blank
- Message claims compared with the workbook and inputs: they agree, and all requested tabs are present

Inspector 2:

- Rebuilt all five hourly records from the raw CSVs (baro, clock, reference, spikes, gaps, step and drift): every final depth matches to rounding, with no differences over 0.005 ft
- Compared hourly flags A, C, T, E, M and their combinations with my own for every hour: no mismatches
- Recalculated all 450 daily rows (mean, elevation, hours used, estimated count, M days): all match
- Grades: the first LEC-3 day over 0.05 ft is 4/5 and the 28 LEC-2 days from 5/12 are F, as stated
- LEC-2 step: the record jumps 0.468 ft at 5/12 07:00 and is 0.484 ft off the 6/9 tape; hour count of 676 is right
- LEC-3 drift: 0.082 ft on 4/21 and 0.155 ft on 6/9, prorated correctly between visits
- LEC-5: clock shift from 4/21 17:00, 1,114 hours, seven spikes, 3-hour fill and 61-hour gap all confirmed
- LEC-4 measuring point change on 4/21 handled correctly; tapes before and after the cut both check
- Tape checks tab: tape runs, times, clocks, MP heights and formulas agree with the field sheets and network book
- LEC-2 against the PW-2 run log: no response at the other starts and stops, so the slip reasoning holds
- Storm rise amounts and times for LEC-1 and LEC-4 in Corrections match the record
- Rendered all five hydrographs: ranges, tape points, uncorrected lines and the LEC-5 gap are correct and readable
- All requested tabs are present and the statements in the message check out

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LEC-2: cable slipped; raw reading steps up about 0.47 ft at 2026-05-12 07:00 MST. Logger minus tape on 6/9 is about -0.48 ft (4/21 checked at -0.01). Apply a step of about +0.48 ft to depth to water from 5/12 07:00 to the end; days from 5/12 through 6/8 (28 days) grade F, the other 62 G.
   - The work **agrees**
2. LEC-3: sensor drift, no field cause found. Logger minus tape is about -0.08 ft on 4/21 and -0.155 ft on 6/9. Prorate linearly 0 to +0.08 (3/10 to 4/21), then +0.08 to +0.155 (4/21 to 6/9). Correction passes 0.05 ft early on 4/5, so 3/11-4/4 grade G (25 days) and 4/5-6/8 grade F (65 days). The 1 to 2 ft daily drawdowns match the PW-2 run log and stay in.
   - The work **agrees**
3. LEC-4: vented logger, so no barometric correction. Riser cut 0.35 ft on 4/21: use MP 3414.03 ft before and 3413.68 ft after. Cable length from the rim did not change, so the same constant holds and all checks agree within about 0.01 ft; no offset correction, 90 days grade G. Mean daily elevation runs from 3402.20 ft (3/11) to 3402.80 ft (6/8) with a peak of 3403.79 ft on 5/21.
   - The work **agrees**
4. LEC-5: clock was set to daylight time on 4/21, so stamps after the restart (first one 18:00) move back 1 hour to MST. With that fixed the tape checks are within about 0.01 ft and no offset is needed.
   - The work **agrees**
5. LEC-5: seven single-hour spikes removed and filled (MST: 3/19 02:00, 3/30 15:00, 4/13 08:00, 5/2 22:00, 5/11 04:00, 5/17 13:00, 5/21 19:00). The 3-hour gap on 4/3 01:00-03:00 is filled. The 61-hour gap 5/22 04:00 to 5/24 16:00 MST stays blank, so 5/22 (4 values), 5/23 (0) and 5/24 (7) have no daily mean, grade M; 87 days grade G.
   - The work **agrees**
6. LEC-1: checks within 0.01 ft at both visits, no correction, 90 days grade G. The 2.5 ft rise on 5/19-5/20 is real (LEC-4 rose about 0.9 ft at the same time, and the field sheet notes the storm and debris line) and must be kept. Daily mean elevation peaks at 3388.68 ft on 5/21.
   - The work **agrees**
7. Out-of-water readings removed: LEC-1 4/21 09:00, LEC-3 4/21 12:00, LEC-4 4/21 14:00 (filled, E), and the trailing readings LEC-2 6/9 11:00 and LEC-5 6/9 16:00 MST. Barometer is missing 4/21 18:00-20:00; fill by straight line and flag those hours E at the four non-vented wells.
   - The work **agrees**
8. Daily mean elevation on 3/11 and 6/8 (ft NAVD88, about +/-0.02): LEC-1 3385.37, 3386.32; LEC-2 3379.56, 3379.20; LEC-3 3318.65, 3317.57; LEC-4 3402.20, 3402.80; LEC-5 3453.45, 3453.24. The list has 450 rows, 447 with values.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
