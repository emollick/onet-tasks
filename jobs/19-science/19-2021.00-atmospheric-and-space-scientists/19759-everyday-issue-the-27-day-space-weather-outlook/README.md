# Issue the 27-day space weather outlook

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 19759

> **O\*NET task:** Formulate predictions by interpreting environmental data, such as meteorological, atmospheric, oceanic, paleoclimate, climate, or related information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast daily solar radio flux and geomagnetic activity for the next 27 days from solar, solar wind and geomagnetic records, and issue the customer bulletin and data file. |
|:---|:---|
| Employer (invented) | Robledo Space Environment Services, LLC, Las Cruces, NM |
| To hand over | Word bulletin and CSV data file |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **RSES Work Orders**
>
> **WO-26-0219: Rotation Outlook RO-2626**  
> Opened: Wed 25 Feb 2026, 0735 MST  
> Requested by: Carmen Lawson, Products (clawson@robledospace.com)  
> Assigned to: Outlook desk  
> Priority: High  
> Due: today, 1300 MST (2000 UTC)
>
> Bartels 2626 starts today and the outlook is yours this time. Thuy Watkins did the last one and she's on launch support until mid-March.
>
> I need the 27-day outlook for 25 February to 23 March: F10.7, Ap and largest Kp for each day, with the text that goes with them. It goes to the full customer list. The smallsat operators load the CSV straight into their drag runs, and the survey crews book field days off the storm dates, so commit to dates.
>
> Send me two files:
>
> 1. RO-2626.docx, the bulletin, same parts and look as RO-2625. Include the section on how RO-2625 did.
> 2. RO-2626.csv, the data file, same layout as RO-2625.csv.
>
> PS-07 has the rules for both.
>
> Attached:
>
> - PS-07_Rotation_Outlook.pdf: product sheet
> - RO-2625.docx and RO-2625.csv: last rotation's issue
> - DSD_BR2623-2625.txt: daily solar data, last three rotations
> - DGD_BR2623-2625.txt: daily Ap, Kp and electron flux, same period
> - L1_hourly_BR2623-2625.csv: hourly solar wind, same period
> - Disc_log_BR2625.xlsx: Kelly Morales's log of coronal holes, regions, far-side patches and CMEs
> - Disc_drawing_20260224.png: Kelly's drawing from yesterday
>
> Data runs through 2400 UTC on the 24th. Nothing newer is coming before the deadline, so issue on what's there. Put "Outlook desk" as the analyst.
>
> Carmen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DGD\_BR2623-2625.txt](inputs/DGD_BR2623-2625.txt) · text, 6 KB
- [DSD\_BR2623-2625.txt](inputs/DSD_BR2623-2625.txt) · text, 5 KB
- [Disc\_drawing\_20260224.png](inputs/Disc_drawing_20260224.png) · picture, 270 KB
- [Disc\_log\_BR2625.xlsx](inputs/Disc_log_BR2625.xlsx) · Excel workbook, 11 KB
- [L1\_hourly\_BR2623-2625.csv](inputs/L1_hourly_BR2623-2625.csv) · CSV table, 78 KB
- [PS-07\_Rotation\_Outlook.pdf](inputs/PS-07_Rotation_Outlook.pdf) · PDF, 4 KB
- [RO-2625.csv](inputs/RO-2625.csv) · CSV table, 1 KB
- [RO-2625.docx](inputs/RO-2625.docx) · Word document, 83 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RO-2626.csv](output/RO-2626.csv) · CSV table, 1 KB
- [RO-2626.docx](output/RO-2626.docx) · Word document, 86 KB

RO-2626.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RO-2626.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RO-2626.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carmen,
>
> RO-2626 is ready to issue: the bulletin (two pages) and the CSV. The daily values match in both files.
>
> **Storm days**
>
> | Date | Largest Kp | Cause | Confidence |
> |---|---|---|---|
> | 27 Feb | 5 (G1) | New hole CH 235, plus a glancing CME | M |
> | 6 Mar | 6 (G2) | CH 228 return | M |
> | 7 and 8 Mar | 5 (G1) | CH 228 return | H |
> | 9 Mar | 5 (G1) | CH 228 return | M |
> | 23 Mar | 5 (G1) | CH 233 return | M |
>
> - **Quietest spells for survey crews:** 3 to 5 March and 11 to 20 March.
> - **F10.7:** about 150 now, 160 from 2 to 5 March, 135 by mid-March, and 140 at the end.
> - **Electron flux above 1,000 pfu:** 1 and 2 March (marginal), then 9 to 13 March.
>
> **Where this departs from last rotation**
> - **F10.7 does not go back to 200.** Old Region 4345 returns on 28 February, but its far-side patch has halved in eight days.
> - **No repeat of the G4 on 10 March.** The 11 February storm came from a CME, not a recurring stream.
> - **27 February is the least settled storm date.** CH 235 has no history, and only 11 of 20 model runs have the CME hitting Earth. If it misses, the day may stop at Kp 4.
>
> **How RO-2625 did**
>
> | | F10.7 error | Ap error | Storm days hit | Missed | False alarms |
> |---|---|---|---|---|---|
> | RO-2625 | 11.9 | 8.1 | 3 | 4 | 1 |
> | 27-day recurrence | 17.0 | 9.7 | 2 | 5 | 3 |
>
> The 6 February F10.7 reading is left out under PS-07 because it was taken during a flare. The same method reproduces the recurrence line published in RO-2625.
>
> **Please check**
> 1. The driver for 27 February reads "CH 235 + CME". PS-07 doesn't cover a day with two causes. If a customer's loader needs a single entry, change it to "CH 235" in both files.
> 2. I left far-side patch FS-120 out of the forecast. Its longitude was on the visible disc from 16 to 22 February and Kelly logged no region there. She may want to look at that entry.
> 3. The blackout and S1 chances are my judgment from the region log, not model output.
>
> Files are in output/:
> - RO-2626.docx
> - RO-2626.csv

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

- **Nothing**. Both files follow the house rules and match each other. The storm dates and solar values follow from the supplied data, and the scores for last month's outlook recalculate correctly. It can go to customers as it stands.
- **Nothing** (counts). Both files follow the house rules and their daily values match. I recalculated last month's error scores and they are right. Storm dates are firm and explained by the supplied observations, so it can go to customers.
- **Nothing**. Both files follow the product rules and agree with each other. The scores for the last outlook recompute correctly, and the storm dates follow from the logged coronal holes and the solar eruption now in transit.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A sound outlook, ready to send. It commits to dated storm days, explains each from the solar records, and rightly does not repeat February's one-off severe storm. The bulletin and data file match, and the scores for the last outlook are correct.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It separates February's one-off solar eruption storm from the recurring stream, and commits to well-reasoned storm dates tied to named sources. | It reasons from current evidence instead of copying last rotation: it discounts the fading sunspot region, sets aside the one-off G4 storm, and dates each stream. | It reasons from each coronal hole, region and CME instead of copying last rotation, so the storm dates and solar flux levels are well founded. |
| What holds it back | The 27 February storm rests on a near coin-flip eruption arrival, and the text on it and some quiet spells is slightly loose. | The text is dense, and the marginal calls, such as G1 on 27 February with only 11 of 20 model runs hitting, get little plain guidance for field crews. | Uncertainty is thinly explained: field crews get little on arrival-time spread for returning streams, and the 11 to 20 March "quiet" spell includes Kp 3 days. |
| Why this grade | Scores for the last outlook check out exactly, both files follow the rules, and the forecast avoids the obvious traps: repeating February's freak storm or its high solar flux. It could go to customers as it stands. | Both files follow the house rules and agree with each other. The scores for last month's outlook recompute exactly. Storm dates are firm and well argued, avoiding the obvious trap of repeating last month's numbers. | Both files follow the house rules and match each other, and the scores for last month's outlook recompute exactly. It avoids the easy errors, such as repeating a one-off storm or last month's high solar flux. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both files follow the house rules, the daily values match, and the scores for last month's forecast recompute exactly. Storm dates follow sensibly from the logs, and the uncertain 27 February date is clearly explained.
- **Nothing** (counts). Both files follow the product rules and agree with each other. The scores for last month's outlook recompute exactly, and the storm dates follow from the logged solar features. Uncertain points are stated openly.
- **Nothing**. Both files follow the product rules and agree with each other. The scores for last month's outlook check out against the data, and the storm dates are firm and follow from the observer's log. It can be issued today.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The outlook is ready to send. It commits to storm dates the data support, rightly avoids repeating February's one-off severe storm, and scores the last issue correctly. The bulletin and data file match, and no mistakes were found.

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
| What it does best | It separates the one-off solar eruption from the recurring wind streams, so the storm dates it commits to are well reasoned and usable. | It separates the CME-driven February storm from the recurring stream, and ties every storm date to a named, correctly timed cause. | It commits to storm dates tied to named coronal holes and correctly separates last month's CME-driven G4 storm from the recurring stream. |
| What holds it back | The 27 February driver entry combines two causes, which the product sheet does not cover and a customer's loader might reject. | The combined driver entry "CH 235 + CME" departs from the product sheet's format and leaves Carmen a small decision before issue. | The 27 February driver, "CH 235 + CME", is not a form the product sheet covers, so the requester must decide on it before issue. |
| Why this grade | Both files are ready to issue and match. The scores for last month's outlook check out when recalculated. It avoids the traps in the data, commits to firm dates, and plainly flags the few uncertain points. | Both files are ready to issue, and the scores for last rotation check out exactly. It avoids the easy errors, such as repeating February's severe storm or high solar flux, and commits to well-reasoned dates. | Both files follow the house rules, and the scores for last month's outlook match my recalculation. The forecast avoids the obvious traps of copying last month's big storm and high solar flux. It is ready to issue. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the RO-2625 score from the DSD and DGD files: F10.7 error 11.9 over 26 days (6 Feb left out), Ap error 8.1, 3 hits, 4 missed, 1 false alarm. All match.
- Recomputed 27-day recurrence for the same period: 17.0, 9.7, 2 hits, 5 missed, 3 false alarms. All match. The same method also reproduces the recurrence line published in RO-2625 (21.9, 4.8, 1/4/4), as the message claims.
- Compared the bulletin table with the CSV row by row: all 27 days are identical. Header, column order, dates, weekdays, 5 sfu rounding and blank drivers follow PS-07 and RO-2625.csv.
- Checked coronal hole timing from central meridian passage plus 27.27 days and from L1 stream onsets: CH 235 late 26 Feb, CH 228 around 6 Mar, CH 231 about 16 Mar, CH 233 late 21 to 22 Mar. The forecast dates agree.
- Checked region limb dates from the log: 4358 off 1 Mar, 4361 off about 27 to 28 Feb, 4364 off 5 to 6 Mar and back about 19 Mar, 4345 on 28 Feb, central meridian 7 Mar, off 13 to 14 Mar. The text agrees.
- Checked the factual statements on far-side area (760 to 390), CME source, timing and 11 of 20 members, stream speed near 700 km/s, storms on 7 to 10 Feb, and 3,200 pfu on 10 Feb. All match the inputs.
- Checked that the 11 Feb G4 is treated as a CME and not carried forward as recurrence on 10 Mar. It is handled correctly.
- Checked the FS-120 remark: Carrington longitude 38 to 40 was on the Earth-facing disc through 16 to 22 Feb, and no region is logged there. The remark is correct.
- Viewed both pages and the chart: bars, line, red storm days and axis labels match the table, nothing overlaps, all PS-07 parts are present in order, and the length is two pages.

Inspector 2:

- Recomputed RO-2625 scores from the DSD and DGD files: F10.7 error 11.9 over 26 days with the \* day left out, Ap error 8.1, storms 3 hit, 4 missed, 1 false alarm. All match.
- Recomputed 27-day recurrence for RO-2625: 17.0, 9.7, 2/5/3. All match.
- Ran the same method on RO-2624: recurrence 21.9, 4.8, 1/4/4, as published, so the message's claim is true.
- Compared all 27 rows of the Word table and the CSV: identical in every column. Weekdays, dates, header and layout follow PS-07, and F10.7 is to the nearest 5.
- Projected coronal-hole passages and stream arrivals forward 27 days: CH 228 about 6 March midday, CH 231 about 16 March, CH 233 late 21 March. The forecast dates agree.
- Checked CH 235 and the 24 Feb CME against the disc log and drawing: late 26 Feb stream, 27 Feb 0900 +/- 10 h, 11 of 20 members. All correct.
- Checked that the 11 Feb G4 (Ap 110) was treated as a CME and not carried to 10 March. It was.
- Worked out limb and meridian dates for Regions 4345, 4358, 4361 and 4364, including the 4364 return about 19 March. All are right.
- Checked the far-side patch figures (760 to 390 millionths) and that the FS-120 longitude was on the visible disc 16 to 22 Feb. Both hold.
- Checked quoted observations: CH 228 stream 696 km/s, four storm days running, 3,200 pfu on 10 Feb, CH 231 no more than Kp 3. All match the data.
- Checked electron-flux dates against the timing of earlier streams: 1 to 2 March and 9 to 13 March are reasonable.
- Looked at both page images: all PS-07 sections are present and in order, within three pages. The chart matches the table and storm days are shaded correctly.
- Compared the message's storm table, F10.7 summary and scores with the files: consistent.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. CSV and bulletin agree day by day; statistics recompute exactly from the source data; chart matches the table; forecast reasoning is traceable to the disc log and solar wind data. The few open points are already flagged to the requester in the covering message.
- **GPT-6.1 Terra (OpenAI): nothing**. The bulletin and CSV are ready to use, with consistent daily values, supported forecast explanations and correctly calculated verification figures.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: Bartels 2626, 27 rows from 2026-02-25 (day 1) to 2026-03-23 (day 27). The same daily values appear in RO-2626.docx and RO-2626.csv, with F10.7 to the nearest 5 sfu.
   - The work **agrees**
2. Main storm period: 6 to 9 March, from the return of CH 228. Its stream began on 15 Dec, 11 Jan and 7 Feb, 27 days apart. The hole grew from 4.1 to 5.6 to 7.9 percent of the disc, and peak speeds were 622, 608 and 696 km/s. Observed Ap was 24, 33, 37 and 21 on 7 to 10 Feb. Expect Kp 5 (G1), with a chance of Kp 6, and Ap about 20 to 35 on the strongest days. Negative polarity near the equinox supports this.
   - The work **agrees**
3. 10 and 11 March (27 days after the CME storm of 11 Feb, Ap 110, Kp 8, with Ap 24 on 12 Feb) should not be forecast as a major storm. The log and the L1 shock show it was a CME from the M6.3 flare on 9 Feb, which does not recur. The right level on 10 March is the tail of the CH 228 stream, about Ap 8 to 15.
   - The work **agrees**
4. 26 to 28 February should be raised to about Ap 12 to 20, Kp 4 to 5, with low or medium confidence. CH 235 is new, near the equator, and crossed the meridian late on 23 Feb, so its stream should arrive about 26 to 27 Feb. A glancing CME is also possible on 27 Feb at 0900 UTC +/- 10 h. The values 27 days earlier (Ap 11, 8, 8 on 30 Jan to 1 Feb) do not show either.
   - The work **agrees**
5. The CH 231 return on about 15 to 17 March should be weak, about Ap 6 to 12 and Kp 3 to 4. The hole shrank from 5.2 to 3.6 to 1.6 percent, and the last stream reached only about 447 km/s with Ap 7 and 6. The CH 233 return on about 21 to 23 March should be moderate, about Ap 12 to 20 and Kp 4 to 5, because that hole has been steady at 3.4 to 3.6 percent and gave Ap 9, 12 and 15 on 22 to 24 Feb.
   - The work **agrees**
6. F10.7 starts near 145 (147 observed on 24 Feb). It rises from about 28 Feb or 1 March, when old Region 4345 (far-side patch FS-118, Carrington longitude 160) returns at the east limb, and it crosses the meridian about 7 March. The peak should be about 155 to 175 between 3 and 9 March, well below the 200 of last rotation, because the far-side area fell from 760 to 390. After the region leaves about 14 March, F10.7 falls to about 120 to 140.
   - The work **agrees**
7. Electron flux above 2 MeV should pass 1,000 pfu from about 8 or 9 March to about 13 or 14 March, one to three days after the CH 228 stream arrives. On the last rotation it passed 1,000 pfu on 10 Feb and stayed there to 14 Feb. It may come near 1,000 pfu around 25 to 27 February and at the end of the period, after the CH 233 stream.
   - The work **agrees**
8. How RO-2625 did: F10.7 mean absolute error 11.9 over 26 days (6 Feb left out because its reading is flagged \*), Ap 8.1 over 27 days. Storm days: 3 hits (7, 8, 24 Feb), 4 missed (9, 10, 11, 12 Feb), 1 false alarm (17 Feb). 27-day recurrence: F10.7 17.0, Ap 9.7, 2 hits (7, 24 Feb), 5 missed (8 to 12 Feb), 3 false alarms (16, 18, 22 Feb).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
