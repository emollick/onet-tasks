# Calculate Thursday's wafer etch times

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 12586 of [Semiconductor Processing Technicians](../../../jobs/51-production/51-9141.00-semiconductor-processing-technicians/README.md)

> **O\*NET task:** Calculate etching time based on thickness of material to be removed from wafers or crystals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/51-production/51-9141.00-semiconductor-processing-technicians/12586-everyday-calculate-thursdays-wafer-etch-times/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Work out how long each silicon wafer in three lots must stay in the etch baths, and set the times out as printed bench pages. |
|:---|:---|
| Employer (invented) | Switzer Mesa Transducers, Inc., Flagstaff, AZ |
| To hand over | Excel workbook with three bench pages and a calculation tab |
| Time a person needs from scratch | **3.5 hours** (three estimates: 3.5, 3.5, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nancy Fowler <nfowler@switzermesatx.com>  
> **To:** William Pierce <wpierce@switzermesatx.com>  
> **Date:** Wednesday, May 13, 2026, 2:22 PM  
> **Subject:** FW: etch times for Thursday
>
> William, can you take this one? Dmitri is about to board and I'm in with the auditors until 5. Helen starts dipping at 7 tomorrow and needs the times in hand. One Excel workbook, one printed page per run so she can tape them up at the bench. Save it to the etch folder and I'll print them on my way out. Thanks!!
>
> Nancy
>
> ---------- Forwarded message ----------  
> **From:** Dmitri Haddad <dhaddad@switzermesatx.com>  
> **To:** Nancy Fowler <nfowler@switzermesatx.com>  
> **Date:** Wednesday, May 13, 2026, 2:06 PM  
> **Subject:** etch times for Thursday
>
> Nancy,
>
> Three runs for tomorrow and I won't get to the times before my flight. Somebody needs to work them out from Winona's readings:
>
> 1. 2604-17 (ST-15), finish etch, K1, first in.
> 2. 2604-21 (ST-100), finish etch, K1, after 17 is out.
> 3. 2605-03 (ST-15), window oxide clear in BOE, then first etch in K2.
>
> For the two finish runs Helen needs minutes from dip for each wafer, listed in the order they come out, and the diaphragm we expect to end up with on each one. For 2605-03 she needs the BOE time and the KOH time, plus roughly how much silicon each wafer will have left.
>
> 21 had its first etch on Tuesday when the K1 heater dropped out, so it ran cool for a good part of it. The chart is attached. K1 has held 80 since the relay was changed, and both tanks will be at 80.0 tomorrow.
>
> Put the rate and the working on a separate tab so I can check it from the hotel tonight. Anything that shouldn't go in, put it on that run's page so Helen sees it.
>
> Dmitri
>
> Attached: WI-ET-014_rev_F_KOH_cavity_etch.pdf, etch_metrology_0513.xlsx, wet_bench_log_2026.xlsx, K1_chart_export_0512-0513.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [K1\_chart\_export\_0512-0513.csv](inputs/K1_chart_export_0512-0513.csv) · CSV table, 7 KB
- [WI-ET-014\_rev\_F\_KOH\_cavity\_etch.pdf](inputs/WI-ET-014_rev_F_KOH_cavity_etch.pdf) · PDF, 44 KB
- [etch\_metrology\_0513.xlsx](inputs/etch_metrology_0513.xlsx) · Excel workbook, 10 KB
- [wet\_bench\_log\_2026.xlsx](inputs/wet_bench_log_2026.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [etch\_times\_0514.xlsx](output/etch_times_0514.xlsx) · Excel workbook, 34 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> The etch times for Thursday are in one workbook. Print only the first three tabs; each is one page for Helen. Dmitri's working is on the last two tabs, with the readings and live formulas.
>
> | Run | Times | Expected result | Stays out |
> |---|---|---|---|
> | 1. 2604-17 finish, K1 | 37.5 to 42.5 min, 10 wafers | 21.9 to 22.3 µm average | W09 and W07 |
> | 2. 2604-21 finish, K1 | 60.5 to 65.5 min for 11 wafers, 153.5 min for W02 | 47.7 to 49.2 µm average | None |
> | 3. 2605-03, BOE then K2 | BOE 6 min 45 s, KOH 297 min (4 h 57 min) | About 63 to 71 µm left | None |
>
> **On the pages for Helen**
> - **2604-17 W09:** it is wedged 5.0 µm across and the limits are 4.0 µm apart, so no time works. It gets tagged HOLD ENG, with its five readings on the page.
> - **2604-17 W07:** it cracked on unload and is scrap.
> - **2604-21 W05:** its W site is thin, so it is timed to the midpoint of its thinnest and thickest sites, as the work instruction says. It finishes at 49.2 µm average, with every site inside limits.
>
> **For Dmitri to check tonight**
> 1. **2604-21 W02:** it came out of the first etch at 180 min and still has 218 µm. The work instruction gives no reason to hold it, so it goes in with the lot and stays in 88 min after the others. That ties up K1 for just over 2½ hours. If you'd rather not run it, leave it out; the other times don't change.
> 2. **2604-21 rate:** I corrected for the cool stretch reading by reading from the chart, which gives 1.108 µm/min at 80 °C. 2604-17 gives 1.109 on the same mix. Using the average bath temperature (78.4 °C) instead would make the times about half a minute shorter, or about a minute for W02.
> 3. **2605-03 first etch:** I read "leave 40 µm for the finish etch" as 40 µm still to remove above the 22 µm target, not 40 µm of silicon left. Past ST-15 runs in the log match that. The K2 rate is from Tuesday's coupons, because no product has run on that mix yet.
>
> Files are in output:
> - etch_times_0514.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every time from the readings, tank chart and shop procedure, and all matched. The bad wafers are held out and flagged, each run prints on one page, and the working is on separate tabs.
- **Nothing** (counts). I recalculated the etch times from the readings and temperature chart, and they match. The right wafers are held out or flagged, each run prints on one page, and the working is there to check.
- **Nothing**. The times follow the written procedure and match the readings. The cool run is properly corrected, the uneven wafer is held out, and each run prints on one clear page with the working shown separately.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The etch times, expected thicknesses and held-out wafers for all three runs follow the written procedure and match the readings, including the correction for the tank that ran cool. Each run has a clear one-page bench sheet, with traceable working behind it. No mistakes found.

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
| What it does best | Corrects Tuesday's cool run reading by reading from the chart, then cross-checks the rate against W02 and the sister lot. | It corrects the cool run's etch rate reading by reading from the chart, then gives every wafer a correct pull time on a clean bench page. | Every etch time is right, including the cool-bath correction, the early-pulled wafer and the thin-sided wafer, with live formulas the engineer can check. |
| What holds it back | The working tab is dense, with tiny print and long formulas, so checking it from a hotel takes some effort. | The working tab prints very small, and the reading of the 40 µm reserve is explained only there, not raised as a question. | The wide working tab prints very small, and the reading of the 40 µm reserve is explained only there. |
| Why this grade | Every time follows the shop's written procedure, including the awkward wafers: one held out, one timed early, one left in much longer. The bench pages are clear, one per run, and the working can be checked. | I recomputed the key rates and they match. It catches every trap: the wedged wafer, the early-pulled wafer, the thin site and the right oxide rate. The pages can be taped up and used as they are. | The times follow the shop's written procedure and avoid the traps in the data. Each run has one clear bench page with pull order, held wafers and warnings. Many experienced people would miss at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Transcription: every thickness, depth and oxide reading on the Working tab matches etch\_metrology\_0513.xlsx, and every chart reading matches the K1 CSV.
- 2604-17 rate: 332.66 µm / 300 min = 1.1089 µm/min over 11 wafers (W07 scrapped), which matches.
- 2604-21 rate: I integrated the WI section 6 factor over 07:35 to 12:12 and got 0.9201, so 254.9 equivalent minutes and 1.1083 µm/min. The work has 0.9202 and 1.1082. W02 is correctly left out of the average.
- 2604-17 times: all 10 recomputed times, pull order, average diaphragms and site ranges match. W09 fails both by average (19.7/24.7) and by midpoint (19.5/24.5), so HOLD ENG is right, and its five readings are on the page.
- 2604-21 times: all 12 match. W05 needs the midpoint rule (62.5 min) because the average puts its W site at 44.5. W02 at 153.5 min keeps all five sites in limits, so it belongs in the run.
- BOE: 4955 Å at the 5/11 thermal rate of 890 Å/min plus 20% gives 400.9 s, rounded up to 405 s, which matches.
- 2605-03 KOH: (395.0 - 22 - 40) / 1.120 = 297.3, rounded down to 297 min. Reading the 40 µm as silicon for the finish etch to remove fits the log (first etches 297 to 302 min, finish etches 45 to 48 µm) and is stated on the Working tab.
- 2605-03 silicon left: average and thinnest-site figures recomputed for all 12 wafers, and they match.
- Formulas: a recalculation in LibreOffice gave the same values as those stored in the file.
- Notes: W02's extra 88 min, 2 h 33 min 30 s, W05 a minute early, the 1% rate sensitivity and the 0.6% average-temperature comparison all check out.
- Completeness and print: there is one portrait page per run, set to fit one page, plus separate working and chart tabs. The page images are legible with no overlaps.

Inspector 2:

- Recalculated the 2604-17 rate from the raw readings: 332.656 µm / 300 min = 1.1089 µm/min over 11 full-time wafers. Matches.
- Recalculated the 2604-21 rate by integrating the K1 chart from 07:35 to 12:12 with the section 6 table. Factor is 0.9201 and the rate at 80 °C is 1.1083, against 0.9202 and 1.1082 in the work. Matches.
- Checked W02 of 2604-21 over its own 180 min: 1.112 µm/min, consistent with the lot rate.
- Recalculated every finish-etch time, pull order, average and site range for both lots, including the half-minute rounding. All match.
- Applied the site-limit rules in WI 5.4 and 5.5. 2604-17 W09 fails both ways and is held with its five readings. 2604-21 W05 goes to the midpoint at 62.5 min. Both are correct.
- Checked the 2604-21 W02 long pull: 218.26 µm left gives 153.5 min, 88 min after W03, or 2 h 33 min 30 s. Correct.
- Recalculated BOE time: 4955 Å at 890 Å/min (thermal, 5/11) plus 20% = 400.9 s, rounded up to 405 s. Correct.
- Recalculated the K2 first etch: (395.0 - 22 - 40) / 1.120 = 297.3, rounded down to 297 min. Log history for ST-15 and ST-100 first etches supports this reading of the 40 µm reserve.
- Recalculated silicon left on each 2605-03 wafer, average and thinnest site. All match.
- Compared all thickness, depth and oxide readings in the Working tab with the metrology file by code: no differences. Chart readings match the CSV, and the added 12:12 pull row is explained.
- Traced the formulas, ranges and lookups in all five tabs. No errors or broken references found.
- Checked the page images and print setup. Each run prints on one legible page, and the working is on separate tabs.
- Checked the notes on the run pages (pull spacing, HF dip, 1-hour limit, scrapped W07) against the WI, log and metrology. All are supported.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lot 2604-17 finish rate: 1.108 to 1.109 µm/min at 80 °C. Mean first-etch depth is 332.7 µm over 300 min, and the May 13 chart averages 80.0 °C, so no real correction is needed.
   - The work **agrees**
2. Lot 2604-17 finish times in pull order, minutes: W03 37.5; W11 40.0; W04, W08, W12 40.5; W02, W05, W10 41.5; W01 42.0; W06 43.0 (42.5 if the rate is taken as 1.109). Time = (mean thickness - mean depth - 22.0) / rate, to the nearest half minute. Expected average diaphragm 21.7 to 22.2 µm, all sites within 20 to 24.
   - The work **agrees**
3. Lot 2604-17 wafers left out: W07 is scrap (cracked). W09 is HOLD ENG: remaining silicon by site is 66.1, 68.8, 66.5, 63.8, 65.5 µm, a 5.0 µm spread that cannot fit the 4.0 µm window by either timing rule.
   - The work **agrees**
4. Lot 2604-21 finish rate at 80 °C: about 1.11 µm/min (1.107 to 1.115 acceptable). Mean first-etch depth without W02 is 282.5 µm over 277 min, 1.020 raw. The K1 chart from 07:35 to 12:12 averages about 78.4 °C, factor about 0.915, giving 1.114. Averaging the factor point by point gives 0.921 and 1.107. Using 1.020 uncorrected makes the times about 5 to 6 min too long (14 min for W02) and is wrong.
   - The work **agrees**
5. Lot 2604-21 finish times in pull order at 1.114 µm/min, minutes: W04, W07 60.5; W01 61.0; W05 62.0; W09, W10, W11 62.5; W08 63.0; W12 63.5; W06 64.5; W03 65.0; W02 153.0. At 1.107 they run up to 0.5 min longer (W02 154.0). W02 is long because it came out of the first etch at 180 min with 218.3 µm left. Expected average diaphragm about 48 µm, except W05.
   - The work **agrees**
6. Lot 2604-21 W05 is timed to the midpoint of its thinnest and thickest sites (114.9 and 119.6 µm left), because timing to the average (about 63 min) would put the W site near 44.5 µm, under the 45.0 limit. At 62.0 min it finishes about 45.8 to 50.5 µm, average about 49.3.
   - The work **agrees**
7. Lot 2605-03 BOE window clear: 6 min 45 s. Thickest oxide 4,955 Å (W04) / 890 Å/min thermal rate of May 11 x 1.2 = 401 s, rounded up to 405 s. The TEOS rate does not apply.
   - The work **agrees**
8. Lot 2605-03 first etch in K2: 297 min (4 h 57 min). Thinnest reading 395.0 µm (W08) - 22 - 40 = 333.0 µm, at 1.120 µm/min from the K2-08 coupons (mean 67.2 µm in 60 min). Depth removed is about 332.6 µm; average silicon left runs from about 62.8 µm (W08) to 71.3 µm (W01).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
