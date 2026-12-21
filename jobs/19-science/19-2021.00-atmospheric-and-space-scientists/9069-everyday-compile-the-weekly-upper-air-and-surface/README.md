# Compile the weekly upper-air and surface data log

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 9069

> **O\*NET task:** Gather data from sources such as surface or upper air stations, satellites, weather bureaus, or radar for use in meteorological reports or forecasts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Gather a week of weather-balloon soundings, airport reports and launch-pad readings into the balloon company's standard weekly data workbook, marking gaps and launch-window hours. |
|:---|:---|
| Employer (invented) | Rimrock Scientific Balloon Services, Rapid City, SD |
| To hand over | Excel workbook with seven tabs and a season chart |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **4 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 3 minutes, 4 minutes, 4 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#flight-ops, Monday 14 September 2026**
>
> **Helen Alvarado** 7:42 AM  
> Need the weekly data log for 7–13 Sept. Danielle's on the recovery crew until Wednesday, so it's yours this week.
>
> **Danielle Harper** 7:46 AM  
> Everything's in the folder:
> - `raob_listing_20260907-0914.txt`: soundings for UNR, RIW, LBF, ABR
> - `NCEP_SDM_raob_notes_20260907-0914.txt`: what the SDM said about each cycle
> - `KRAP_metar_20260907-0914.txt`: airport METARs and SPECIs
> - `NUW_pad_Met10min_20260907-0913.dat`: pad logger
> - `Weekly_Data_Log_2026-08-31.xlsx`: last week's log
>
> Same tabs and columns as last week. How I do the layers, the launch window and the missing data is all on the Notes tab.
>
> **Danielle Harper** 7:48 AM  
> UNR had two releases for 12Z Wednesday. LBF and ABR each lost a flight. Bonnie swapped the pad logger battery Friday morning, so there's an hour gone there.
>
> **Helen Alvarado** 7:51 AM  
> Season tab: carry it forward, don't start a new one. Chart has to run through the 13th. The customer keeps asking where we are on turnaround and that's the page I show them.
>
> **Helen Alvarado** 7:52 AM  
> One workbook, .xlsx, named the same way: `Weekly_Data_Log_2026-09-07.xlsx`. All seven tabs filled in. I need it by end of day. Readiness meeting is 8 tomorrow, and I'm printing Summary for Aisha and the customer rep, so that one has to fit on a page.
>
> **Helen Alvarado** 7:53 AM  
> Data only. Amanda's doing the forecast separately.
>
> **Danielle Harper** 7:55 AM  
> List the gaps at the bottom of Summary like I did. Amanda reads that first.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KRAP\_metar\_20260907-0914.txt](inputs/KRAP_metar_20260907-0914.txt) · text, 14 KB
- [NCEP\_SDM\_raob\_notes\_20260907-0914.txt](inputs/NCEP_SDM_raob_notes_20260907-0914.txt) · text, 4 KB
- [NUW\_pad\_Met10min\_20260907-0913.dat](inputs/NUW_pad_Met10min_20260907-0913.dat) · DAT file, 70 KB
- [Weekly\_Data\_Log\_2026-08-31.xlsx](inputs/Weekly_Data_Log_2026-08-31.xlsx) · Excel workbook, 64 KB
- [raob\_listing\_20260907-0914.txt](inputs/raob_listing_20260907-0914.txt) · text, 309 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Weekly\_Data\_Log\_2026-09-07.xlsx](output/Weekly_Data_Log_2026-09-07.xlsx) · Excel workbook, 66 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The weekly data log for 7–13 Sept is finished, with all seven tabs filled in using the same layout as last week. The Notes tab is unchanged. I recomputed the layer winds a second way and checked the mandatory levels against the listing, and both match.
>
> **Helen: before you print**
> - **Sign-off:** "Prepared by" on Summary is blank. Add a name before it goes to Aisha and the customer rep.
> - **Printing:** Summary fits on one landscape page in my test print.
> - **Turnaround:** Season carries on from 1 August and the chart runs through the 13th. UNR 12Z winds at 50, 30, 20 and 10 hPa have all been from the west every day from the 8th. The exception is 10 hPa on the 12th, when the balloon burst early. On the 7th, 50 hPa was still from the east at 3.9 kt. That is only what was observed; I made no call on turnaround.
>
> **The week**
> - **Launch window:** 17 of 35 hours were in limits, against 27 last week. Tuesday and Wednesday had none, and Thursday had all five.
> - **Soundings:** 54 of 56 flights were received and 50 have a float layer.
>
> **Amanda: gaps**
>
> All ten are listed at the bottom of Summary. The ones most likely to matter:
> - UNR 12Z Saturday burst at 28.0 km, so it has no float layer.
> - RIW 12Z Friday has no 15–20 km wind because the GPS signal was lost.
> - UNR 12Z Wednesday uses the second release, at 1248Z.
>
> **Danielle: please check when you're back**
> - **Pad gap:** the logger runs on MST, so the missing hour is 0610–0700 MDT on Friday. I tested the 0700 hour on the KRAP wind. It is out on visibility and ceiling regardless.
> - **SPECIs:** I put each one on the row for the hour it falls in; for example, 1119Z is on the 0600 row.
> - **"Ended at" columns:** in 22 listings the termination pressure is lower than the last level listed. I logged the termination pressure with the height of the last listed level, which looks like what you did last week. In those rows the two values don't describe the same point.
>
> The file is `output/Weekly_Data_Log_2026-09-07.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All seven tabs are filled in, and the figures match the source files when recalculated. The gaps are listed, the season chart runs to the 13th and Summary fits one page. Only the preparer's name is blank.
- **Nothing** (counts). All seven tabs are filled in and match the source data when recalculated. The season chart runs through the 13th, every gap is listed, and Summary fits one page. Only the preparer's name is blank, to be signed.
- **Nothing**. Wind, surface and season figures match the source files when recalculated. Every gap is listed, the chart runs through the 13th, and Summary fits one page. Only the "Prepared by" line is blank, for signing.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The weekly log is complete and follows last week's format. Its balloon, wind, launch-window and season figures match the source files, the chart runs through the 13th, the gaps are listed, and Summary fits one page. No mistakes were found.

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
| What it does best | Every layer wind, pad reading and season value I recalculated from the raw files matched, including the awkward missing and rejected data. | Every layer wind, reported level and pad reading I recomputed matched the raw files, including the awkward cases like the double release and battery gap. | Every layer wind, level, pad reading and season value checked matches the raw files, with every trap in the data handled by the house rules. |
| What holds it back | The "Prepared by" line on the Summary is left blank, and nobody is told to fill it in before printing. | The "Prepared by" line on Summary is left blank, so someone must fill it in before it is printed for the customer. | The "Prepared by" line on the Summary is left blank, so someone must fill it in before it is printed for the customer. |
| Why this grade | All seven tabs follow last week's log and its rules, with no number errors found. Time zones, the second balloon release and the gaps are handled correctly. Most people would slip somewhere in this much hand-built data. | All seven tabs are filled by the house rules, the numbers check out against source, every data gap is listed, the season chart runs through the 13th, and Summary prints on one page. Most people would slip somewhere. | All seven tabs are filled in, the numbers recompute correctly from the source data, gaps are listed clearly, the season chart runs through the 13th and Summary fits one page. Most people would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the winds, pad readings and season figures from the source files and they match. The summary fits one page and lists every gap. Two loose phrases in the covering message don't affect the log.
- **Nothing** (the middle answer). I recalculated the workbook from the raw files and it matches. Summary fits one page and the chart runs through the 13th. The two loose wind remarks are only in the message; the blank name is an ordinary sign-off.
- **Nothing**. I rechecked the workbook's figures against the source files and they match; the turnaround chart runs through the 13th and Summary fits one page. Two loose phrases in the message don't affect it. Just sign the name line.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. Reword the message's turnaround line to say the 50 hPa wind was mostly westerly from 31 August and dipped back to easterly on the 7th; the workbook needs no change.
- **4 minutes** (counts). Reword the message to say the 50 hPa wind went back to easterly on the 7th, after westerlies on six of the previous seven days; the workbook's figures stay unchanged.
- **4 minutes**. Reword the message sentence to say the 50 hPa wind turned briefly back to easterly on the 7th, after westerlies on six of the previous seven days; the workbook needs no change.

### Confirmed mistakes

Mistakes that matter:

1. The message says the wind at 50 hPa (about 21 km up) was "still" from the east on 7 September. It had been from the west on six of the previous seven days, including the 6th, so the 7th was a brief return to easterly. *(fact or figure)*

Slips that would do no harm:

1. The message says winds at all four heights were from the west every day from the 8th, bar one missing value. At 20 hPa on 10 September the wind was nearly calm and from the north, with almost no westerly part. *(wording)*

The verdict: The workbook is complete and accurate: its soundings, layer winds, launch-window hours, season chart and gap list all match the source files. Only the covering message slips, describing the high-altitude wind change too neatly on the question the customer keeps asking.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every layer wind and mandatory level I recomputed matched the soundings, with tricky cases like the second release and pad clock handled correctly. | Every layer wind, mandatory level and launch-window hour I recomputed from the raw files matches the workbook, including the awkward cases. | Every sounding, layer wind, pad reading and launch-window call I recomputed matched the source files and followed the house rules. |
| What holds it back | The cover message misdescribes the 50 hPa wind on the 7th as "still" easterly, on the turnaround question the customer cares about. | The cover message says the 50 hPa wind was "still" easterly on the 7th, which misdescribes the turnaround the customer keeps asking about. | The cover message says the 50 hPa wind was "still" easterly on the 7th, which misdescribes the turnaround the customer is asking about. |
| Why this grade | The workbook is complete, follows last week's rules and checks out against the raw data. Summary prints on one page and all gaps are listed. The only errors are two loose sentences in the message. | The workbook is complete, follows the house method and matches the source data throughout, with all gaps listed and the chart extended. The one misleading phrase sits in the message, while the season table and chart are right. | The workbook is complete, correct and ready to print, and it handles the awkward data gaps properly. The only real slip is loose wording in the covering message; the season table and chart show the right values. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Inventory: parsed all 55 listings. Release times, termination pressures, last-level heights, status and the two missing flights all match. The second UNR release is used for 12Z on 9 Sep.
- Levels: all 784 rows checked against the listing. Every value matches, and BG, M, the SDM rejection at LBF 250 hPa and the RIW GPS wind loss are handled as Notes says.
- Layers: recalculated every vector-mean wind with the 250 m method, the 3,000 m gap rule and the top-of-layer rule. No differences.
- Surface: all 35 hours checked against the pad logger (MST converted to MDT), the :52 METARs, the T groups and the SPECIs. Values, gusts and out codes are all correct.
- Summary: daily max winds, 17 of 35 window hours (27 last week), 54 of 56 flights received and 50 float layers all confirmed. All ten gap lines are correct.
- Season: 1 Aug to 6 Sep rows are unchanged and the seven new zonal winds recalculate correctly. The chart ranges and axis run through 13 Sep, and the chart renders properly.
- Notes tab is identical to last week's. Tabs, columns and file name are as asked.
- Print test: Summary comes out on one landscape page with no cut-off text or ### cells.
- Message claims checked against the files: the counts, the pad gap time and the 22 listings with a lower termination pressure are right. The turnaround wording is not.

Inspector 2:

- Inventory: all 56 rows checked against the sounding listing for release time, termination pressure, last height and status. All match, and the UNR 12Z 9 Sep row uses the 1248Z second release.
- Levels: all 784 rows checked against the listing. Reported values match. BG, M, the RIW GPS wind loss and the LBF 250 hPa rejection are handled as Notes requires.
- Layers: all six vector means recomputed for every flight (250 m steps, 3,000 m gap rule). There were no differences beyond rounding, and the M entries are correct.
- Surface: all 35 hours rebuilt from the pad logger (MST to MDT, gust taken over the hour) and the KRAP METARs. Values and out-of-limits codes match, including the Friday 0700 hour with no pad data.
- Season: the new rows for 7 to 13 Sep recomputed and they match. Earlier rows are carried forward unchanged, and the chart ranges and axis run through 13 Sep with gaps left blank.
- Summary: max winds, hours in limits (17), received (54 of 56), float layers (50) and the ten gap lines all check. It renders on one landscape page.
- Notes tab is identical to last week's. Tabs, columns and print setup match last week's.
- message.md: claims checked against the data. Counts, the pad gap and the 22 termination-pressure rows are right. The turnaround sentence is not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Data received: 54 of 56 scheduled flights (96%). UNR 14/14, RIW 14/14, LBF 13/14 (no 00Z 8 Sep, thunderstorm), ABR 13/14 (no 00Z 11 Sep, ground equipment). The listing has 55 soundings because UNR 12Z 9 Sep has two releases; the 1248Z release (ended 7.4 hPa) is logged, not the 1110Z one (ended 412 hPa).
   - The work **agrees**
2. Flights reaching 10 hPa: 50 (UNR 13, RIW 13, LBF 12, ABR 12). Short flights: UNR 12Z 12 Sep 16.3 hPa, RIW 00Z 10 Sep 13.2 hPa, LBF 12Z 13 Sep 22.1 hPa, ABR 00Z 9 Sep 37.4 hPa. None of these four reaches 30 km, so the 25-30 km float layer is also available for 50 flights.
   - The work **agrees**
3. UNR float layer (25-30 km) vector mean at 12Z, deg/kt: 7 Sep 301/3.9, 8 Sep 262/1.9, 9 Sep 263/5.8, 10 Sep 266/3.3, 11 Sep 272/5.2, 12 Sep M, 13 Sep 277/10.8. 00Z flights, on the previous local day's line: 237/2.2, 260/2.7, 270/1.8, 271/5.3, 275/6.4, 292/5.2, 272/7.9.
   - The work **agrees**
4. Launch window hours in limits: Mon 4, Tue 0, Wed 0, Thu 5, Fri 2, Sat 2, Sun 4, total 17 of 35. Pad logger times are MST, so add one hour for MDT. Out: Mon 09 WG; Tue 05-09 WG; Wed 05-06 WGCP, 07-09 WGC; Fri 05-07 VC; Sat 05 CP, 06 C, 09 WG; Sun 09 G (pad gust 11.8 kt).
   - The work **agrees**
5. Pad record is missing for Fri 11 Sep 0700 MDT (records ending 0610 to 0700 MDT). Pad fields are M and the KRAP wind 070/4 is tested; the hour is still out on visibility 3 SM and BKN005.
   - The work **agrees**
6. Season tab, UNR 12Z zonal wind at 50/30/20/10 hPa, kt, west positive: 7 Sep -3.9/2.0/4.2/1.5; 8 Sep 9.1/2.0/1.5/5.8; 9 Sep 11.0/3.6/4.0/12.0; 10 Sep 5.0/3.0/0.1/6.3; 11 Sep 6.1/1.0/4.1/12.0; 12 Sep 11.6/5.0/2.0/blank; 13 Sep 7.3/2.8/10.8/13.6. The tab runs 1 Aug to 13 Sep, 44 rows, and the chart covers all of it.
   - The work **agrees**
7. Levels exceptions: LBF 12Z 10 Sep 250 hPa temperature and dewpoint are M (SDM rejected -24.9 C), height 10649 m and wind 295/67 kept. RIW 12Z 11 Sep has no wind at 100 and 70 hPa and its 15-20 km layer is M (wind gap 15241 to 19317 m). RIW 850 hPa is BG on every flight.
   - The work **agrees**
8. UNR 12Z maximum wind to 20 km, deg/kt/m: 7 Sep 255/50/12178; 8 Sep 245/70/10667; 9 Sep 275/80/11950; 10 Sep 300/73/11838; 11 Sep 290/39/12191; 12 Sep 255/46/10668; 13 Sep 275/50/11830.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
