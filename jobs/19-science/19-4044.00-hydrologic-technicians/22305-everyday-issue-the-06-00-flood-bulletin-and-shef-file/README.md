# Issue the 06:00 flood bulletin and SHEF file

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologic Technicians](../README.md) › everyday assignment for O\*NET task 22305

> **O\*NET task:** Provide real time data to emergency management and weather service personnel during flood events.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn overnight stream gage, rain and field data into a flood bulletin for county emergency managers and a coded data file for the National Weather Service. |
|:---|:---|
| Employer (invented) | Harker Creek Conservancy District, Cincinnati, OH |
| To hand over | Flood bulletin (PDF) and SHEF data file (text) |
| Time a person needs from scratch | **3 hours** (three estimates: 3, 3, 3.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: 10 minutes; GPT-6.1 Terra: 10 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Hunter <ahunter@harkercreekcd.org>  
> **To:** Mei Kim <mkim@harkercreekcd.org>  
> **Cc:** Ethan Rios; Tuan Valdez  
> **Date:** Wednesday, October 14, 2026, 6:09 AM  
> **Subject:** Bulletin No. 3 and the 1000Z SHEF file
>
> Mei,
>
> Justin went home after Bulletin 2, so the 06:00 issue is yours. I need two files by 7:30:
>
> 1. Flood Bulletin No. 3, data as of 06:00 EDT, as a PDF.
> 2. The SHEF file for NWS covering 0500Z through 1000Z, as a .txt.
>
> Caleb Parker at County EMA will use the bulletin for his 8:00 briefing. He will be looking at Lockard Avenue, the basin, and which roads are affected. Kathleen Jordan at NWS Wilmington loads the SHEF file straight into their system, so keep it in the same form as the last one. She also asked for Ethan's flood measurement at Vance Mill: the flow, and how it compares with our rating. Put that in the data notes.
>
> Everything is in the folder:
>
> - base station export, pulled just after 06:00
> - Ethan's field log and his measurement sheet from overnight
> - Bulletin 2 and the 0400Z SHEF file
> - station tables (datums, flood stages, shifts, ratings, basin capacity)
> - procedure FD-3
>
> Ethan's log has a correction for the West Fork gage that reaches back into what we sent at midnight. Mill Hill Drive is off the air and he read the staff there. FD-3 covers both cases.
>
> Lay the bulletin out like No. 2. The next one is the 12:00 issue, and Justin will be back for it.
>
> I am heading to the basin with Tuan. Leave both files in the folder and I will send them from there.
>
> Agnieszka

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ADCP\_meas\_87\_HKVO1\_20261014.pdf](inputs/ADCP_meas_87_HKVO1_20261014.pdf) · PDF, 4 KB
- [FD-3\_flood\_bulletins\_and\_SHEF.docx](inputs/FD-3_flood_bulletins_and_SHEF.docx) · Word document, 37 KB
- [HCCD\_20261014\_0400Z\_shef.txt](inputs/HCCD_20261014_0400Z_shef.txt) · text, 1 KB
- [HCCD\_Bulletin\_02\_20261014\_0000EDT.docx](inputs/HCCD_Bulletin_02_20261014_0000EDT.docx) · Word document, 113 KB
- [HCCD\_station\_tables.xlsx](inputs/HCCD_station_tables.xlsx) · Excel workbook, 27 KB
- [field\_log\_Rios\_20261013-14.pdf](inputs/field_log_Rios_20261013-14.pdf) · PDF, 3 KB
- [telemetry\_20261013\_0400Z\_to\_20261014\_1000Z.csv](inputs/telemetry_20261013_0400Z_to_20261014_1000Z.csv) · CSV table, 58 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HCCD\_20261014\_1000Z\_shef.txt](output/HCCD_20261014_1000Z_shef.txt) · text, 1 KB
- [HCCD\_Bulletin\_03\_20261014\_0600EDT.pdf](output/HCCD_Bulletin_03_20261014_0600EDT.pdf) · PDF, 232 KB

HCCD\_Bulletin\_03\_20261014\_0600EDT.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="HCCD_Bulletin_03_20261014_0600EDT.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HCCD_Bulletin_03_20261014_0600EDT.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> Bulletin No. 3 and the 1000Z SHEF file are ready to send. The main points at 06:00:
>
> - **Lockard Avenue:** 22.24 ft, in Moderate flood and rising, up 0.45 ft in the last hour. It is 1.76 ft below Major.
> - **Ridgeway Basin:** 707.01 ft, above Notice 2, at 67% of storage. It rose 0.14 ft in the last hour and is 4.99 ft below the spillway crest.
> - **Vance Mill:** 15.03 ft, in Minor flood and falling. It was in Moderate from 02:15 to 04:45.
> - **Ethan's measurement at Vance Mill:** 5,600 cfs against 6,020 cfs from the rating, so 7% below. That is over the 5% limit in FD-3, so a new shift of -0.52 ft replaces +0.04 ft from 02:52 on.
> - **Dunlop Pike:** the correction changes Bulletin 2. The midnight stage is 10.70 ft, not 10.35 ft, so the gage had reached Minor when we reported that none had. The old and new values are in the data notes, and the 0300Z and 0400Z values are resent in the SHEF file.
> - **Mill Hill Drive:** I used Ethan's 05:40 staff reading of 2.62 ft. The 0900Z and 1000Z hours go to NWS as missing.
>
> **Please check before you send:**
> 1. **County EMA and the basin:** the basin reached Notice 2 at 03:45, and that level calls for telling County EMA. Nothing in the folder shows anyone has, so Caleb may need a call before his briefing.
> 2. **Road closures:** the Front St closure comes from our stage table, not a field report. The Vance Mill Rd closure is from Ethan's log at 02:15, and I have no word on whether it has reopened. The bulletin says both.
> 3. **Trash rack:** the bulletin says it was about a quarter blocked and being raked at 04:35. You and Tuan will see whether that still holds.
> 4. **Issue time:** the header reads "For issue by 07:30 EDT" because I don't know when you will send it.
>
> **For Justin at 12:00:** the -0.52 ft shift is not yet in the station tables, and the office box on Ethan's measurement sheet is still blank. The drift pile is causing the backwater, so the shift may not hold once it clears.
>
> Files are in output/:
> - HCCD_Bulletin_03_20261014_0600EDT.pdf
> - HCCD_20261014_1000Z_shef.txt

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

- **Nothing**. I recalculated the water levels, flows, rain, crossings and basin figures from the raw data and they match. The gage correction, outage and flood measurement follow the procedure, and both files keep the previous format.
- **Nothing** (counts). I recalculated the water levels, flows, rainfall and level crossings from the raw data and they match. The West Fork correction, the staff reading and the flood measurement follow the procedure. Both files can be sent.
- **Nothing**. I recalculated the levels, flows, rainfall and crossing times from the raw readings, and they match. The midnight correction, the broken gage and the flood measurement follow the procedure, and both files can be sent now.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both files are ready to send. River levels, flows, rain and basin storage match the raw gage data, the midnight error at Dunlop Pike is openly corrected, and the summary puts Lockard Avenue, the basin and affected roads up front. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every stage, flow, rain total, crossing and correction I recomputed matches the raw data and procedure, including the new Vance Mill shift and the resent West Fork hours. | Every stage, flow, crossing and correction checks out against the raw data, including the new Vance Mill shift and the corrected Dunlop Pike hours. | Every stage, flow, crossing and rain figure I recomputed matched, including the gage correction, the mid-event shift change and the resent midnight values. |
| What holds it back | The summary and data notes are dense paragraphs, so a briefer must read closely to pull out roads and key changes. | The summary and data notes are dense, so the emergency manager must read closely to pull out road status before his briefing. | The summary and data notes are dense paragraphs, so a briefer must read closely to pull out road and correction details. |
| Why this grade | Both files can go out as they are. The numbers check out, the overnight gage correction and outage are handled by procedure, and Lockard Avenue, the basin and roads are clearly covered without overclaiming. | Both files can go out as they are. The traps (sensor correction, dead gage, mid-flood rating shift, resent hours) are all handled by procedure, where most people under this deadline would slip on at least one. | Both files can go out as they are. The corrections that usually trip people up under deadline are all right, roads and the basin are clearly covered, and unconfirmed closures are honestly labelled. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. River levels, flows, rain totals, corrections and the weather service file match the source records. The loose phrase about County EMA being told misleads little: its reader is County EMA, and the message flags the call.
- **Nothing** (counts). I recalculated the water levels, flows, rain totals and corrections from the source data and they hold. The loose "County EMA is told" wording goes to the county itself, and the cover message flags the missing call.
- **Nothing**. River levels, flows, rain and corrections match the source records, and both files follow the required form. The loose "County EMA is told" wording goes to that very office, and the cover message flags the call.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The bulletin's basin summary says "County EMA is told", which reads as though the county emergency office has been notified. The source table only instructs staff to tell them, and nothing shows a call was made. The cover message does flag the missing call. *(wording)*

The verdict: The bulletin and data file are accurate and ready to use: stages, flows, rain, the new Vance Mill shift and the midnight correction all check out. One phrase wrongly suggests the county emergency office has already been told about the basin.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It carries the gage correction, new flow shift and telemetry outage correctly through both files, including resent values and changes to Bulletin 2. | It carries the gage correction, new flow shift and telemetry outage correctly through both files, including the resent midnight values. | Every stage, flow, shift and correction checks out, and the midnight error is openly corrected in both the bulletin and the SHEF file. |
| What holds it back | The basin line says "County EMA is told", which could read as if the county had already been notified when nothing shows that. | The basin line says County EMA "is told", which could read as a completed notification when nothing shows anyone called. | The basin summary says "County EMA is told", which could read as though the emergency office had already been notified. |
| Why this grade | Both files can be sent as they stand. The figures I checked match the source data, the procedure's hard cases are handled correctly, and the cover note flags what needs a call. Most technicians under this deadline would miss something. | Both files can go out as they are. The tricky corrections are handled by the district's own procedure, the earlier bulletin's error is openly corrected, and the cover note flags what needs checking. One phrase is slightly misleading. | Both files can be sent as they are. The tricky parts, a sensor correction, a dead gage and a new flow adjustment, are all handled correctly, and the message flags what still needs a phone call. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Stages, elevations, 1-hour changes, trends, event highs and feet to next level, recomputed from the telemetry with the +0.35 ft Dunlop Pike correction (22:30 Tue to 01:15 Wed): all match
- Flows recomputed from the ratings and shifts, with the Vance Mill shift changing at 02:52: every bulletin and SHEF flow matches to 3 significant figures
- Meas. 87: rating at 17.03 + 0.04 ft gives 6,016 cfs; 5,600 cfs is 6.9% below; the rating stage for 5,600 cfs is 16.51 ft, so the new shift is -0.52 ft: matches
- Basin: 652 ac-ft of 977 ac-ft is 67%, and 4.99 ft below the crest: matches
- Level crossings since 00:00 recomputed from the 15-minute data: all 12 rows match in time, level and reading, and none is missing
- Rain totals for 1, 3, 6 and 24 h and since the event opened, plus the Sutter Run total to 04:15: all match
- SHEF file: line format, start hours, hourly HG/QR/HP/PPH values, M for missing hours, the .A staff reading at 0940Z and the .ER resends for 03Z and 04Z all agree with FD-3 and the last file
- Bulletin 2 corrections for Dunlop Pike (10.35 to 10.70 ft, 2,370 to 2,550 cfs, Action reached at 22:45, Minor at 00:00): correct
- Effects and road statements checked against the Thresholds sheet and the field log: they agree, except the County EMA wording reported below
- Page images and hydrographs: readable, the curves match the data, and the section order follows Bulletin 2

Inspector 2:

- Recomputed stage, elevation, flow, 1-hour change, trend, event high, level and feet to next level for all six stream gages from the raw export, datums, shifts and ratings: all match the bulletin.
- Applied the +0.35 ft Dunlop Pike correction from 22:30 Tue through 01:15 Wed: 23:00 = 8.86 ft, 00:00 = 10.70 ft, flow 2,550 cfs, Action reached 22:45 at 8.32 ft. All match the data notes and the .ER lines.
- Checked Meas. 87: transect totals sum, mean is 5,600 cfs, mean gage height 17.03 ft. The rating with +0.04 ft gives 6,016 cfs (6,020), so the measurement is 6.9% low and the new shift is -0.52 ft from 02:52. All match.
- Ridgeway Basin: 707.01 ft gives 652 ac-ft, 67% of 977 ac-ft, 4.99 ft below the crest. Matches.
- Regenerated the levels-crossed list from the 15-minute readings: all 12 crossings, times and readings match, with none missing or extra.
- Rain totals for 1, 3, 6 and 24 hours and since the event opened, plus Sutter Run 3.58 in to 04:15: all match the accumulator differences.
- Compared every SHEF value for 05Z to 10Z with my own calculation, including the shift change at Vance Mill from 07Z: all match to 3 significant figures.
- SHEF form: same headers, line order and .E syntax as the 0400Z file. Missing hours are M, the staff reading is on an .A line at 0940Z (2.62 ft, 0.072 kcfs), .ER lines are at the end, and the file is plain ASCII.
- Checked the effects text, road closures and field observations against the Thresholds sheet and the field log: they agree, and the source of each closure is stated.
- Looked at all three page images and compared them with Bulletin 2: same sections and layout, tables and hydrographs readable, and curves agree with the data.
- Checked the claims in the covering message against the files and inputs: they hold, and the open points (EMA notice, closures, issue time) are flagged.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. The bulletin and SHEF are complete and all figures check out; the only problem is the basin summary's claim that County EMA has been told, when no call has been made.
  - Make the Notice 2 call to County EMA and change the basin summary's 'County EMA is told' to 'to be notified' (or record the call), then re-export the PDF. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 10 minutes**. The cover message flags the uncertainty, but the bulletin itself suggests County EMA has already been notified about the basin.
  - Correct the basin summary to say County EMA notification is required but unconfirmed, unless someone verifies that notification occurred. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Stream gages at 06:00 EDT (1000Z): Stillwell Road 9.23 ft, 651.41 ft NAVD88, 1,610 cfs, -1.03 ft in 1 h, Action, high 11.44 at 02:45. Vance Mill Road 15.03 ft, 576.76, 4,250 cfs, -1.18, Minor, high 17.18 at 03:15. Lockard Avenue 22.24 ft, 490.44, stage only, +0.45 and rising, Moderate, 1.76 ft below Major, high is the 06:00 reading. Dunlop Pike 8.11 ft, 663.51, 1,420 cfs, -1.34, Action, high 11.88 at 02:00. Pell Run 4.69 ft, 653.46, 223 cfs, +0.01 steady, Action, high 4.69 at 05:15.
   - The work **agrees**
2. Vance Mill measurement 87: 5,600 cfs at mean gage height 17.03 ft. Rating 9 with the +0.04 shift gives 6,020 cfs, so the measurement is 7.0% below the rating. That is over 5%, so the new shift is 16.51 - 17.03 = -0.52 ft, replacing +0.04 from 02:52 EDT. Flows from 03:00 on use it; 01:00 and 02:00 keep +0.04. With the old shift the 06:00 flow would wrongly be 4,600 cfs.
   - The work **agrees**
3. West Fork at Dunlop Pike correction: +0.35 ft on 22:30 Tue through 01:15 Wed. 23:00 becomes 8.86 ft / 1,710 cfs (was 8.51 / 1,570) and 00:00 becomes 10.70 ft / 2,550 cfs (was 10.35 / 2,370). Bulletin 2 needs correcting in the data notes: Action was reached at 22:45, not 23:00, and the gage was at Minor (10.5 ft) at 00:00, not Action.
   - The work **agrees**
4. Sutter Run at Mill Hill Drive: last telemetry 04:15. Bulletin uses the staff reading 2.62 ft at 05:40 (591.68 ft NAVD88, about 71.9 cfs with the -0.10 shift), marked staff, 1-hour change blank, below Action; high 6.32 at 00:00. Rain is 3.58 in since the event opened, through 04:15, other columns blank. SHEF has M at 09Z and 10Z for HG, QR and PPH, plus .A SUTO1 20261014 Z DH0940/HG 2.62/QR 0.072.
   - The work **agrees**
5. Ridgeway Basin at 06:00: pool 707.01 ft, +0.14 ft in 1 h, rising, 652 ac-ft (interpolated from the capacity table), 67% of the 977 ac-ft at spillway crest, 4.99 ft below crest, Notice 2.
   - The work **agrees**
6. Levels crossed after 00:00 Wed: Vance Mill Minor 00:15, Moderate 02:15, back below Moderate 04:45; Stillwell Minor 00:45, below Minor 05:15; Basin Notice 1 00:45, Notice 2 03:45; Lockard Minor 01:30, Moderate 03:30; Sutter Run below Action 03:15; Dunlop Pike below Minor 04:15.
   - The work **agrees**
7. Rain at 06:00 (1 h / 3 h / 6 h / 24 h / since 13:00 Tue, in): Stillwell 0.04/0.11/0.92/4.23/4.17; Vance Mill 0.04/0.13/1.04/3.90/3.83; Dunlop Pike 0.04/0.11/1.07/5.24/5.20; Ridgeway 0.04/0.13/1.19/4.49/4.43.
   - The work **agrees**
8. SHEF file has 17 .E lines starting 20261014 Z DH05 with six hourly values each, for example HKVO1 HG 15.10/16.32/17.11/16.99/16.21/15.03 and QR 4.650/5.490/5.660/5.570/5.020/4.250, the .A staff line, and two revision lines at the end: .ER WFHO1 20261014 Z DH03/HG/DIH1/8.86/10.70 and .ER WFHO1 20261014 Z DH03/QR/DIH1/1.710/2.550.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
