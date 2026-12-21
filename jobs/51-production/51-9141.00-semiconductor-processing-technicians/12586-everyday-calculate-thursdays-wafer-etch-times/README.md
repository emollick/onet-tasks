# Calculate Thursday's wafer etch times

[All jobs](../../../README.md) › [Production](../../README.md) › [Semiconductor Processing Technicians](../README.md) › everyday assignment for O\*NET task 12586

> **O\*NET task:** Calculate etching time based on thickness of material to be removed from wafers or crystals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how long each silicon wafer in three lots must stay in the etch baths, and set the times out as printed bench pages. |
|:---|:---|
| Employer (invented) | Switzer Mesa Transducers, Inc., Flagstaff, AZ |
| To hand over | Excel workbook with three bench pages and a calculation tab |
| Time a person needs from scratch | **3.5 hours** (three estimates: 3.5, 3.5, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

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

- [KOH\_etch\_times\_2026-05-14.xlsx](output/KOH_etch_times_2026-05-14.xlsx) · Excel workbook, 36 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> William, the etch times workbook is ready for the etch folder. The first three tabs are Helen's bench pages, one printed page per run. The fourth, "Working", has the rates and live formulas for Dmitri. It runs to six pages, so Nancy only needs to print the first three tabs.
>
> | Run | Goes in | Time |
> |---|---|---|
> | 2604-17 finish, K1 | 10 wafers | First out at 37.5 min, last at 42.5 |
> | 2604-21 finish, K1 | 12 wafers | Eleven out between 60.5 and 65.5 min, W02 at 153.5 |
> | 2605-03 BOE, then first etch in K2 | 12 wafers | BOE 6 min 45 s, then KOH 297 min (4 h 57 min) |
>
> Expected diaphragms are about 22 µm on 2604-17 and 48 µm on 2604-21, with every site inside limits. 2605-03 should have roughly 63 to 71 µm of silicon left. The wafer-by-wafer figures are on the run pages.
>
> **Helen should know before she starts:**
> - **2604-17 W09 stays out, tagged HOLD ENG.** It is wedged by 5.0 µm and the limits are only 4.0 µm wide, so no time works. W07 is already scrap.
> - **2604-21 W02 stays in alone for 88 minutes after the rest.** It came out of the first etch at 180 min and still has about 218 µm of silicon. K1 is tied up until it is out.
> - **2604-21 W05 will average 49.2 µm, not 48.** Its W site is thin, so I timed it to the midpoint, as the work instruction allows.
>
> **For Dmitri to check tonight:**
> - **2604-21 rate:** I corrected for the heater fault from the K1 chart. The 277 min first etch was worth about 255 min at 80 °C, giving 1.108 µm/min. Without the correction, most wafers would finish near 42 µm, below the 45 µm limit. W02's own depth gives 1.112, which agrees.
> - **How I averaged it:** The work instruction doesn't say whether to average the rate factor or the temperature. I averaged the factor. The other way takes at most half a minute off the eleven wafers and 1 minute off W02, all still in limits.
> - **2605-03 rate:** K2 has a new mix with no product run on it yet, so I used Tuesday's coupon rate, 1.120 µm/min.
>
> "Minutes from dip" means from when the holders are fully under the KOH, not from the HF dip. The pages say so.
>
> Files are in output:
> - KOH_etch_times_2026-05-14.xlsx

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

- **Nothing**. I recalculated the finish etch times and checked the oxide and first-etch times. All follow the written procedure. The cold-tank correction is right, the unusable wafer is clearly flagged, and each run prints on one page.
- **Nothing** (counts). Recalculating from the raw readings gave the same time for every wafer. The cold-bath correction, the wafer to hold back and the long-running wafer are all handled, and each run prints on one clear page.
- **Nothing**. The times follow the written procedure, allow correctly for the tank's cold spell, and keep the one unsuitable wafer out. Each run prints on one clear page, and the working is there to check.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The etch times, expected thicknesses and hold instructions are correct and follow the shop's procedure, including the correction for the cold bath. Each run has a clear one-page bench sheet, and the working can be checked line by line. Nothing is wrong with it.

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
| What it does best | It corrects the cold first etch from the heater chart, then cross-checks the result against the early-pulled wafer and past runs. | It corrects the cold-bath etch rate from the chart, so the second lot's wafers finish inside limits instead of too thin. | It corrects the cold-bath etch rate point by point from the chart, then cross-checks it against the one wafer pulled early. |
| What holds it back | The working tab is long and dense for someone checking it from a hotel that night. | The working tab is dense with small print, and the reason W02 can safely stay in alone is explained only there. | The working tab is dense and prints small, with the key 22-plus-40 µm reserve reading explained only in a line of text. |
| Why this grade | Every time follows the shop's written procedure and the traps were caught: the cold bath, the new chemical mix, the wedged wafer and the under-etched wafer. The bench pages are clear, one per run, and ready to tape up. | Every time follows the written procedure and checks out. It catches the cold bath, the wedged wafer, the short-etched wafer and the new chemical mix. Each run fits one clear bench page, with live working behind it. | Every time follows the written procedure and avoids the traps: the cold bath, the wedged wafer, the short-etched wafer and the new chemical mix. Each run fits one clear bench page, and the working can be checked. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The times follow the work instruction. I recalculated the cold-tank correction from the chart and it matches. The wafers needing special handling are flagged on their own pages, and each run prints on one clear page.
- **Nothing** (counts). Recalculating from the raw readings gives the same times for every wafer, including the heater fault correction. The wafer to hold back is flagged on its page, and each run prints clearly on one page.
- **Nothing**. The times follow the work instruction, correct for Tuesday's cold bath, and use the right rates. The wafer that must stay out and the one needing far longer are flagged on clear, one-page bench sheets.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The etch times, expected thicknesses and held wafers all check out against the readings, tank chart and work instruction, including the correction for the heater failure. Each run prints on one clear bench page, and nothing was found wrong.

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
| What it does best | It corrects the cold first etch point by point from the heater chart, then proves the rate against the wafer pulled early. | It corrects the cold first etch properly from the heater chart and cross-checks the result against the wafer pulled early. | It corrects the cold first etch properly from the tank chart and cross-checks the resulting rate against a wafer pulled early. |
| What holds it back | The working tab is dense and prints over six small-type pages, which makes checking it from a hotel slower than it could be. | The Working tab is dense and prints small across six pages, though it is meant for on-screen checking. | The working tab is dense and prints over six pages, so checking it from a hotel takes some effort. |
| Why this grade | Every time follows the work instruction, and the awkward wafers are all caught and flagged on the right page. The bench sheets can be taped up as they are, and the engineer can trace each number. | The times I recalculated matched. It holds the wedged wafer, times the uneven one correctly and keeps the short-etched one in longer. The bench pages are clear, and the working can be checked line by line. | Every time follows the shop's written procedure and checks out. It catches the uneven wafer, the under-etched wafer and the heater fault, and gives the operator clean one-page sheets. Most professionals would miss or under-explain something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Typed-in data: every thickness, depth and oxide reading in Working, plus all 56 K1 chart points from 07:35 to 12:10 on 5/12, matched the input files with no differences.
- 2604-17 rate: mean E1 depth of 332.66 µm over 11 wafers in 300 min gives 1.1089 µm/min. The 5/13 chart averages 80.01 °C, so no correction is right.
- 2604-21 rate: my own integration of the chart with the section 6 factors gives 254.9 equivalent min and 1.108 µm/min. W02 alone gives 1.112. Both match.
- Finish times, pull order and expected average, thinnest and thickest sites: recomputed for all 23 wafers with depths, and all match. W05 is correctly timed on the midpoint and W09 is correctly held.
- 2605-03 BOE: 4955 Å at 890 Å/min plus 20% is 400.9 s, which rounds up to 405 s (6 min 45 s). Correct; it uses the thermal rate, not TEOS.
- 2605-03 KOH: (395 − 22 − 40) / 1.12 is 297.3, rounded down to 297 min. Correct, and the silicon-left figures match for all 12 wafers.
- Side claims all check out: uncorrected rate 1.020 finishing near 42 µm, half a minute and 1 min effect of the other averaging method, W02 1.2% rate margin, K1-07 rate band 1.104 to 1.114, largest spread 2.2 µm on 2605-03.
- Formulas trace correctly from Working to the run pages, and the cells with no cached value are intentional blanks for W07, W09 and empty cells.
- Layout: each run tab prints on one portrait page, Working runs to six pages as the message says, and all nine page images are legible with nothing cut off.
- Work instruction steps (HF dip, pull timing, 1 hour limit, HOLD ENG tag with five readings, scrap note) are on the right pages and match WI-ET-014 Rev F.

Inspector 2:

- 2604-17: recalculated the lot rate (332.66 µm / 300 min = 1.1089) and every wafer's time and expected diaphragm. All 10 match, in the right pull order.
- 2604-17 W09: the 5.0 µm spread fails on both the average and the midpoint method, so HOLD ENG is right. Its five readings on the page are correct, and W07 is correctly left out as scrap.
- 2604-21: integrated the K1 chart against the WI factor table from 07:35 to 12:12. I got 254.887 equivalent min and 1.1082 µm/min, the same as the workbook. W02 is correctly left out of the rate average.
- 2604-21: all 12 times and diaphragms match. W05 fails on the average (W site 44.5) and passes on the midpoint at 62.5 min. W02 at 153.5 min is right, 88 min after the rest.
- Chart values in the Working tab match the CSV at every 5-minute point. The 12:12 value is a sound interpolation.
- Message claims on rate: no correction gives finishes near 42 µm, W02's own rate is 1.112, and averaging temperature shifts times by at most 0.5 min (1 min on W02), all still in limits. All confirmed.
- 2605-03 BOE: 4955 Å at 890 Å/min (latest thermal check, not TEOS) plus 20% is 400.9 s, rounded up to 6 min 45 s. Correct.
- 2605-03 KOH: (395.0 - 22 - 40) / 1.120 = 297.3, rounded down to 297 min. The coupon rate is the right one for the new K2-08 mix, and the 62.8 to 71.3 µm remaining averages match.
- Traced the Working formulas and the links to the run pages. They are live and point to the right rows, and no input copying errors were found.
- Viewed all nine page images: each run fits one readable page, Working prints on six pages as stated, and nothing is cut off or overlapping.
- Checked the bench instructions (HF dip, 1 hour limit, quench timing, 10 s per holder, limits) against WI-ET-014 Rev F. They agree.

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

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/12586-calculate-thursdays-wafer-etch-times/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/12586-calculate-koh-etch-times-for-three-wafer/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
