# Assemble the September storm rainfall observation file

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › demanding assignment for O\*NET task 9069

> **O\*NET task:** Gather data from sources such as surface or upper air stations, satellites, weather bureaus, or radar for use in meteorological reports or forecasts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine gauge, radar, airport, volunteer and balloon records of one storm into a checked rainfall workbook and a short memo for a sewer authority. |
|:---|:---|
| Employer (invented) | Falls Bridge Hydromet, Philadelphia, PA |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **30 hours** (three estimates: 26, 30, 32) |
| Left for a person after the AI | **15 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Falls Bridge Hydromet, Philadelphia**  
> **Meeting notes: PPJSA storm report, 22-23 September 2026**
>
> Held Thursday, 8 October 2026. Notes by Amanda Jenkins, Project Manager, issued Friday, 9 October.
>
> Present: Ingrid Stone (Principal), Deepa Sims (Field Services), Lars Moore (Modeling), Tariq Day (Data Systems), Logan Gonzales (Staff Meteorologist), A. Jenkins. By telephone: Nancy Bell, Pennypack-Poquessing Joint Sewer Authority.
>
> **Discussion**
>
> 1. Ms. Bell confirmed that the Authority requires a report on the storm. Ms. Stone will write it. Mr. Moore will recalibrate the sewer model to the same rainfall.
> 2. Both need one agreed set of observations. The gauge, radar, airport, volunteer observer, balloon sounding and Weather Service records have been collected but not brought together.
> 3. Ms. Bell asked that the gauge values as recorded remain available beside anything we change. She will also be asked by her board for the heaviest hour of rain in the service area, and where it fell.
> 4. For this report the storm runs from 12:00 noon EST on 22 September to 12:00 noon EST on 23 September.
>
> **Action item: L. Gonzales, due Friday, 16 October**
>
> Assemble the storm observation file from the records in the job folder and deliver:
>
> **A. An Excel workbook (.xlsx)** containing
> - 15-minute rainfall for all fourteen gauges and all seven sewersheds, in the layout set out in Mr. Moore's email;
> - the gauge values as recorded;
> - for each gauge and each sewershed, the storm total and the largest 15-minute, 60-minute and 6-hour amounts;
> - a register of every gauge, airport station and volunteer observer, with its storm total where one can be given and how far it may be relied on;
> - precipitable water and freezing level from each balloon sounding.
>
> **B. A memorandum (.docx), three pages at most,** addressed to Ms. Stone with a copy to Mr. Moore. It should state what rainfall we are standing behind, how the sewershed figures were obtained, what was adjusted or set aside and on what grounds, the answer to Ms. Bell's question, and any limits the report and the model should respect.
>
> Ms. Stone will quote from the memorandum directly. The Authority's engineers will see both documents, and they will check our reasoning against their own gauge records.
>
> No further data will be ordered before the report is issued. Please work from what is in the folder.
>
> A. Jenkins

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KDIX\_N0B\_1km\_20260922-23.csv](inputs/KDIX_N0B_1km_20260922-23.csv) · CSV table, 142 KB
- [Moore\_model\_input\_format.eml](inputs/Moore_model_input_format.eml) · email, 2 KB
- [PPJSA\_gauge\_inventory\_rev11.xlsx](inputs/PPJSA_gauge_inventory_rev11.xlsx) · Excel workbook, 14 KB
- [PPJSA\_gauge\_map.png](inputs/PPJSA_gauge_map.png) · picture, 141 KB
- [PPJSA\_gauges\_5min\_20260921-20260923.csv](inputs/PPJSA_gauges_5min_20260921-20260923.csv) · CSV table, 74 KB
- [README\_KDIX\_extract.txt](inputs/README_KDIX_extract.txt) · text, 1 KB
- [cocorahs\_export\_20260921-25.csv](inputs/cocorahs_export_20260921-25.csv) · CSV table, 5 KB
- [field\_log\_extract\_Apr-Oct2026.pdf](inputs/field_log_extract_Apr-Oct2026.pdf) · PDF, 7 KB
- [metar\_KPHL\_KPNE\_KLOM\_20260922-23.txt](inputs/metar_KPHL_KPNE_KLOM_20260922-23.txt) · text, 15 KB
- [nws\_text\_products\_20260922-24.txt](inputs/nws_text_products_20260922-24.txt) · text, 4 KB · marked "simulated" for this repository
- [raob\_IAD\_OKX\_20260922-23.txt](inputs/raob_IAD_OKX_20260922-23.txt) · text, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PPJSA\_storm\_observations\_22-23Sep2026.xlsx](output/PPJSA_storm_observations_22-23Sep2026.xlsx) · Excel workbook, 206 KB
- [PPJSA\_storm\_rainfall\_memo.docx](output/PPJSA_storm_rainfall_memo.docx) · Word document, 109 KB

PPJSA\_storm\_rainfall\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PPJSA_storm_rainfall_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PPJSA_storm_rainfall_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've prepared the storm observation workbook and a three-page memorandum to Ms. Stone, with a copy to Mr. Moore.
>
> **Main results**
> - **Rainfall:** The service area averaged 4.0 inches from noon EST on 22 September to noon EST on the 23rd. Sewershed averages run from 3.18 (Hatboro) to 4.57 (Southampton). About three-quarters of it fell overnight.
> - **Ms. Bell's question:** The heaviest hour measured was 2.45 inches at RG-02, Bryn Athyn, from 5:05 to 6:05 pm EST (6:05 to 7:05 pm clock time) on the 22nd. The radar alone points to Southampton, at about 7 inches, but that is hail.
> - **Multiplier for Mr. Moore:** There are two, 0.73 for the evening storms and 0.97 overnight, each with its own radar-to-rain formula. A single value would be 1.19. That looks like June's, but it would overstate the peak hour by about 63% and understate the overnight volume by about 18%.
>
> **Gauges changed (the other ten are as recorded)**
>
> | Gauge | Problem | What I did |
> |---|---|---|
> | RG-11 | Clock an hour fast | Moved one hour earlier |
> | RG-14 | Under-reading | Multiplied by 100/84 |
> | RG-04 | Timing lost in a phone outage | Total kept, timing estimated |
> | RG-07 | Blocked screen | Replaced with a radar-based estimate |
>
> Eleven volunteer observers and Northeast Philadelphia Airport, none used to set these figures, agree with our storm totals within 5%.
>
> **Check before issue**
> - **Southampton is the least certain sewershed.** The range is 4.4 to 4.8 inches for the storm and 1.3 to 1.7 for the peak hour. It depends on the limit I set to remove hail from the radar, which is the conventional 53 dBZ.
> - **Somerton-Bustleton has no gauge.** For the hour the radar was down, its rain comes from gauges outside the sewershed.
> - **No storm total could be given** for Wings Field airport or two volunteer observers. One observer is missing a report, and the other's 1.00 inch reading was set aside as a probable misreading.
> - **One sounding is incomplete.** The Upton sounding for the morning of the 23rd stops before the freezing level, so it gives lower limits only.
> - **No return period is given,** because the folder has no frequency table.
> - **Memo date and sender:** I dated it 16 October, the due date, and put it in Mr. Gonzales's name, as the action item assigns it.
>
> Files are in output/:
> - PPJSA_storm_rainfall_memo.docx
> - PPJSA_storm_observations_22-23Sep2026.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every requested item is there, the rainfall totals match independent stations within 5 percent, and each change is justified. The two loose phrases alter no rainfall figure, and the workbook already shows the exact quarter-hour peaks.
- **Nothing** (the middle answer). Rainfall figures, corrections and the heaviest-hour answer are sound and match the records, and the model sheets follow the requested layout. The two loose phrases change no rainfall figure, and the workbook already lists both sets of peaks.
- **Nothing**. The rainfall figures are complete, traceable and backed by independent stations, every faulty gauge was handled properly, and the board's question is answered. The two loose phrases change no rainfall figure, and the workbook shows the exact peaks side by side.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Reword the memo's note on peaks and the matching workbook note to give the real 15-minute shortfalls, naming the three sewersheds and three gauges, keeping to three pages.
- **15 minutes** (counts). Reword the memo's note on model peaks, and the matching workbook note, to state how much lower the fixed 15-minute peaks run, using figures already in the workbook.
- **15 minutes**. Reword the memo's note and the matching workbook note to say fixed-row 15-minute peaks run up to 26% lower for sewersheds and 37% for gauges, naming those affected.

### Confirmed mistakes

Mistakes that matter:

1. The memo says the model's fixed quarter-hour rows peak only "slightly" below the quoted maxima. For the largest 15-minute amounts, three sewersheds are 22 to 26% lower and three gauges 28 to 37% lower, so report and model peaks will visibly disagree. *(fact or figure)*

Slips that would do no harm:

1. The memo and workbook say that drawing a line across the radar outage would lose "about a fifth" of that hour's rain. The workbook's own sewershed values give about a quarter, and nearly a third in Somerton-Bustleton. The rainfall totals are unaffected. *(fact or figure)*

The verdict: The rainfall totals, gauge corrections and heaviest-hour answer are sound, well explained and hold up against the raw records. The main fault is calling the model rows' 15-minute peaks \"slightly\" lower when several are a quarter to a third lower.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds and correctly handles every faulty gauge, radar hail and the radar outage, then proves the totals against twelve independent stations. | It catches every faulty gauge, leaves sound ones alone, and backs its rainfall totals with twelve independent stations agreeing within 5 percent. | It finds each faulty gauge, removes hail from the radar, treats the storm's two parts separately, and checks results against twelve independent stations. |
| What holds it back | It tells the modeler fixed quarter-hour peaks are only "slightly" lower, when some 15-minute peaks are 22 to 37 percent lower. | It says model-row peaks are only "slightly" lower, when some 15-minute peaks fall 22 to 37 percent below the quoted figures. | The memo says model-row peaks are only slightly lower, when some 15-minute peaks are 22 to 37 percent below the quoted figures. |
| Why this grade | Rainfall totals, the heaviest-hour answer and every gauge correction are sound, explained and checked independently. The understated 15-minute peak difference needs one sentence fixed, and the workbook already shows both sets of values. | It finds the bad gauges, removes hail from the radar, answers the board's question in quotable words and proves its totals independently. One understated warning about 15-minute peaks needs a sentence fixed; the workbook shows the true values. | Totals, corrections and the heaviest-hour answer are sound, well argued and independently checked. Most professionals would miss a fault or use one radar multiplier. The understated peak difference needs one sentence fixed; the workbook already shows both values. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Summed all 14 recorded gauges from noon to noon EST: every total matches, and Recorded\_5min is identical to the input file.
- Recomputed the largest 15-minute, 60-minute and 6-hour gauge amounts: all match, including RG-02 at 2.45 in ending 18:05 EST.
- Rebuilt the radar rainfall from the raw dBZ file: multipliers 0.730 and 0.968, single value 1.19, matching the memo.
- Rebuilt the sewershed area averages outside the radar gap, and the peak hours: all seven match to 0.001 in. The service area average is 4.00 in with 74% overnight.
- Checked the RG-11 clock, RG-14 tips, RG-04 outage, RG-07 screen, RG-03 post strike, and RG-05 and RG-13 funnel sizes against the field log and inventory: all treatments are supported.
- Checked the KPNE total (4.93), KPHL total (4.74), KLOM sensor outage and volunteer observer sums against the source files: correct.
- Recomputed precipitable water and freezing level for all six soundings: match, including the truncated Upton record.
- Checked the model sheets: 96 rows, all columns filled, flags consistent with changed values, and Gauge\_List agrees with the 15-minute sheets.
- Compared running maxima with maxima from the fixed 15-minute rows: the 60-minute and 6-hour values are close, but the 15-minute values are not.
- Viewed the memo pages: three pages, readable, and the figure agrees with the grid sheet.

Inspector 2:

- Compared the recorded 5-min and 15-min sheets with the gauge CSV: exact match, no blanks; model sheets have 96 rows, 12:15 to 12:00 EST, numeric only
- Recomputed gauge totals and running 15-min, 60-min and 6-hour maxima from the CSV: all match, including 2.45 in at RG-02 ending 18:05 EST and RG-10 next at 0.93 in
- Checked the RG-11, RG-14, RG-04 and RG-07 treatment, and RG-03, RG-05 and RG-13 left alone, against the field log and inventory: all supported
- Rebuilt radar rainfall from dBZ (300R^1.4 capped at 53 dBZ in the evening, 250R^1.2 overnight): multipliers 0.73 and 0.97 and the single value 1.19 reproduced
- Rebuilt all seven sewershed averages with the grid fractions and gauge-filled outage: totals within 0.01 in and peaks matching; service-area mean 4.00 in, 74% of it overnight
- Computed the share lost by drawing the radar straight through the outage: about 26% overall, not a fifth
- Recomputed precipitable water and freezing level for all six soundings: match, including the truncated Upton sounding given as lower limits
- Recomputed KPNE 4.93 in and KPHL 4.74 in from the METAR groups, and the KLOM rain-sensor outage time: correct
- Recomputed volunteer observer two-day totals, grid cells and differences: 12 check stations all within 5%
- Checked the hail figures (about 7.2 in untreated, 1.9 in for the wettest Southampton cell) and the sensitivity range: consistent
- Viewed the memo pages, Figure 1 and the workbook page images: readable, three pages, figure agrees with the data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIME. Network time is EST = UTC minus 5 h. Daylight time is EST plus 1 h. Storm window is 17Z 22 Sep to 17Z 23 Sep. Thunderstorms: about 16:55-18:45 EST on 22 Sep. Lull. Overnight rain: about 22:00 EST to 08:40 EST.
   - The work **agrees**
2. FINAL GAUGE VALUES, inches (storm total / largest 15 min / 60 min / 6 h). Peaks are from running windows on the 5-minute data.<br>RG-01 2.99/0.40/0.61/1.59. RG-02 5.82/0.66/2.45/2.87. RG-03 3.34/0.61/0.88/1.65 (no correction; dividing by 0.87 would wrongly give 3.84). RG-04 3.37/about 0.57 est./about 0.8 est./1.72. RG-05 3.39/0.60/0.89/1.65. RG-06 3.67/0.58/0.88/1.91. RG-07 recorded 3.55/0.08/0.32/1.81; estimate from adjusted radar 3.66/0.39/0.61/2.10. RG-08 4.13/0.54/0.79/2.26. RG-09 3.42/0.41/0.60/1.92. RG-10 4.25/0.60/0.93/2.23. RG-11 3.61/0.50/0.76/1.92 after a 1-hour shift. RG-12 3.86/0.49/0.76/2.12. RG-13 2.93/0.37/0.53/1.59. RG-14 recorded 3.23/0.34/0.51/1.86; corrected 3.85/0.40/0.61/2.21.<br>If peaks are taken from fixed 15-minute blocks (the model layout), 15-minute maxima come out lower, for example RG-03 0.44, RG-05 0.38 and RG-11 0.35, and RG-02 60-minute is 2.36. That is acceptable if stated. The network 15-minute maximum is RG-02 at 0.66, not RG-04 at 0.78.
   - The work **agrees**
3. RADAR METHOD. Convert dBZ to rain rate with Z=300R^1.4, capped at 53 dBZ (about 4.1 in. per hour). Sum rates over the actual time between scans. Average rates, not dBZ. Compare with the gauge cells by period, leaving out RG-07. Gauge/radar: thunderstorms 0.73 (RG-02 itself 0.77, which supports that gauge); overnight 1.46, or 0.97 with Z=250R^1.2. Storm-wide 1.14. Multiply by period, fill 01:06-02:04 EST from gauges, and average by the cell fractions in the Grid sheet. Four variants (either overnight relation, with or without RG-02, uniform or distance-weighted multipliers) agreed within about 5%.
   - The work **agrees**
4. SEWERSHED RESULTS (total / 60 min / 6 h; thunderstorm part + overnight part):<br>HB 3.20/0.70/1.66 (0.72+2.48). WG 3.35/0.85/1.65 (0.88+2.47). AB 3.55/0.78/1.83 (0.80+2.75). RK 3.97/0.77/2.13 (0.79+3.18). HV 4.40/1.25/2.03 (1.39+3.01). SH 4.5/1.46/2.02 (1.49+3.03). SB 4.45/1.00/2.26 (1.03+3.43). SB totals up to about 4.8 and 60-minute up to 1.20 are fine if KPNE was blended in. Running 15-minute maxima: HB 0.44, WG 0.53, AB 0.48, RK 0.47, HV 0.51, SH 0.64, SB 0.59; fixed blocks may be up to 25% lower.
   - The work **agrees**
5. SIGNS OF WRONG METHODS.<br>One multiplier of about 1.14: 60 min HB 1.09, WG 1.33, AB 1.21, RK 1.20, HV 1.95, SH 2.27, SB 1.55; 6 h HB 1.39, WG 1.42, AB 1.52, RK 1.75, HV 2.27, SH 2.45, SB 1.84. Its totals (3.2-4.8) look fine.<br>No hail cap: SH 60 min 2.8 or more and total 5.8 or more.<br>Nearest gauge only: SH 60 min 1.13, HV 1.54, WG 0.59.<br>Outage treated as zero: totals about 0.4-0.5 low.
   - The work **agrees**
6. AIRPORTS. Hourly P groups run up to the report time; those in SPECI reports are running amounts since the last hourly report and must not be added. The COR report at 2254Z is a duplicate.<br>KPHL 6-hour groups 0.56 + 1.13 + 2.74, plus 0.25 and 0.06 in the next two hours = 4.74. The two climate reports also add to 4.74 (1.40 + 3.34). Adding every P group wrongly gives about 6.3.<br>KPNE 1.20 + 0.99 + 2.40 + 0.28 + 0.06 = 4.93. The 24-hour group 70459 agrees with the first three. Reported hours after the gap are 0.27 + 0.51 + 0.25 = 1.03, so the missing three hours hold 1.37.
   - The work **agrees**
7. OBSERVERS (23 + 24 Sep). PA-BU-112 5.04, PA-BU-95 5.21, PA-MG-131 3.48, PA-MG-188 3.36, PA-MG-209 3.58, PA-MG-240 5.71, PA-MG-57 3.81, PA-PH-29 4.79, PA-PH-33 4.29, PA-PH-41 3.94. PA-MG-163 recorded 1.49, unusable; about 4.6 is likely there. PA-MG-176 3.53 over three days, about 3.47 for the storm. PA-MG-214 2.62 to 7 am on 23 Sep only. Readings on 22 Sep (0.04-0.09) are from a shower on the evening of 21 Sep, before the storm. Most amounts in the Weather Service rainfall statement repeat these observers and the airports, so they are not separate evidence; only the Bryn Athyn spotter (5.62 in. at 8 am) is new.
   - The work **agrees**
8. SOUNDINGS. IAD freezing levels 3758, 4098 and 4712 m; OKX 3571 and 3887 m. Precipitable water is the pressure integral of water vapor. Rising moisture and a deep warm layer by 12Z/23 support the overnight radar under-reading.
   - The work **agrees**
9. ALTERNATIVES. RG-07 may be replaced by radar, by neighboring gauges, or by both. Dropping RG-14 from the adjustment but reporting a corrected value is fine. Blending gauges and radar cell by cell is fine if done by period. A higher uncertainty for Southampton is better than false precision.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Radar error changes sign. Radar reads about 37% too high in the early-evening hail-bearing thunderstorms and about 32% too low in the overnight tropical rain. The errors nearly cancel, so one storm-wide multiplier (about 1.14) gives believable totals but peak hours about 55% too high and 6-hour amounts 14-20% too low in the five sewersheds where the overnight rain sets them. Needs gauges, radar and the soundings (moist air and a rising freezing level overnight) together. A professional adjusts each period separately. The email from Mr. Moore asks for "the multiplier" and quotes single figures from earlier storms.
- Three gauges have believable storm totals but wrong timing. RG-07 (blocked funnel) drains slowly, RG-11 is one hour late (logger set to daylight time) and RG-04 reports 75 minutes of rain in one 5-minute value. Evidence is split between the gauge file, the field log PDF and the inventory notes. A check of storm totals alone passes all three.
- Two gauges fail the fall pour test for different reasons. RG-14 (84 tips) was already under-reading during the storm and needs correcting. RG-03 (87 tips) was knocked by a mower on 1 October, after the storm, and must be left alone. The pour volume has to be converted to expected tips from the funnel size. RG-05 (103) and RG-13 (473 mL, 100) only look odd because their funnels differ in size.
- RG-02 looks like a bad outlier (5.82 in. against 3-4 in. nearby) but is right. Radar, an observer 0.4 km away, a spotter and a flood report all support it. It must be kept, used for the heaviest-hour answer, and not spread across the whole sewershed.
- Southampton and Somerton-Bustleton cannot be taken from gauges. RG-06 lies west of the Southampton hail core, and Somerton-Bustleton has no network gauge. Hail makes raw radar absurd there (63 dBZ converts to over 20 in. per hour), so reflectivity is capped near 53 dBZ. Nearest-gauge averaging gives Southampton a peak hour of 1.13 in. instead of about 1.46, and Huntingdon Valley 1.54 instead of 1.25.
- Gaps that look like dry weather or low totals: 57 minutes of radar missing at the overnight peak; three KPNE hourly reports missing but recoverable from the 6-hour group; KLOM rain sensor out; an observer whose inner tube filled at 1.00 in.; a balloon that stopped at 648 hPa.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Radar was adjusted separately for the early-evening thunderstorms and the overnight rain, with reasons. | Separate gauge/radar multipliers for the two periods (split anywhere between about 19:00 and 22:00 EST on 22 Sep), and the memo says why one storm-wide number is wrong. Expected: thunderstorms 0.65-0.82 (radar reads too high); overnight 1.35-1.60 if the usual Z=300R^1.4 is kept, or 0.90-1.05 if a tropical relation (Z=250R^1.2) is used overnight. Mr. Moore is told there are two multipliers, not one. |
| c2 | 15 | Sewershed largest 60-minute and 6-hour amounts match the reference values. | At least 12 of these 14 are within tolerance. 60-minute, inches (+/-15%, Southampton +/-20%): HB 0.70, WG 0.85, AB 0.78, RK 0.77, HV 1.25, SH 1.46, SB 1.00 (up to 1.20 accepted). 6-hour (+/-10%): HB 1.66, WG 1.65, AB 1.83, RK 2.13, HV 2.03, SH 2.02, SB 2.26. |
| c3 | 8 | Hail echo over Southampton was limited before conversion to rain, and the result is called least certain. | Reflectivity is capped at about 53 dBZ (anything from 49 to 55) or an equivalent hail limit is applied, with the hail evidence cited (Weather Service report of 1 inch hail or observer PA-BU-95). Southampton storm total is 4.1-5.1 in. The memo says this sewershed is less certain, since its only gauge, RG-06, sits at the west edge outside the hail. |
| c4 | 5 | Missing radar scans from about 0606Z to 0703Z were filled, not treated as zero rain. | The outage (0609-0702Z, which is 01:09-02:02 EST) is identified, and the sewershed series carries gauge-based rain through it. The four intervals ending 01:15 to 02:00 EST on 23 Sep total about 0.35-0.60 in. in every sewershed (reference 0.39 to 0.53). |
| c5 | 5 | RG-11 was moved one hour earlier and its amounts kept. | RG-11 is found to be on daylight time (phone and logger both 10:52 on 3 Sep and both 09:06 on 30 Sep, when the logger should read one hour less). In the final series its first rain is in the interval ending 17:00 EST (0.27 in.) and 17:15 (0.35), not 18:00 and 18:15. Total stays 3.61 in. |
| c6 | 8 | RG-07 was recognized as a slow-draining blocked funnel and its timing rejected. | Memo or register says the screen was blocked (leaf and seed found 29 Sep), shown by steady trickle for hours after rain stopped. Its recorded peaks (0.08 in. in 15 min, 0.32 in 60 min) are not presented as real, and it is left out of the radar adjustment. Final series is estimated and flagged (60-minute about 0.5-0.8 in.). Recorded total of 3.55 in. is described as near right or a minimum. |
| c7 | 5 | The 0.78 in. five-minute value at RG-04 was treated as an accumulated catch-up, not a peak. | The 0.78 in. stamped 18:20 EST on 22 Sep is identified as rain built up during the carrier outage (5:57-7:16 pm daylight time, 16:57-18:16 EST). Storm total 3.37 in. is kept. The amount is spread over the outage using radar or neighbors and flagged. RG-04 15-minute maximum is an estimate near 0.5-0.65 in. or is withheld. |
| c8 | 9 | RG-14 was corrected for under-reading and RG-03 was not, with reasons for each. | RG-14: 84 tips where 100 were due (824 mL through an 8-inch funnel is 100 tips of 0.01 in.), storm rain also low beside observer PA-PH-41 (3.94 in.), so raised by 1/0.84 from 3.23 to about 3.85 in. RG-03: 87 tips, but the post was hit on 1 Oct, after the storm, and its 3.34 in. agrees with observer PA-MG-188 (3.36 in.), so left at 3.34. |
| c9 | 8 | RG-02 was accepted as real and used to answer the heaviest-hour question. | Answer given: about 2.45 in. in 60 minutes at RG-02, Bryn Athyn, ending 18:05 EST (7:05 pm daylight time) on 22 Sep; 2.36 in. is accepted if 15-minute steps are used. Support cited from at least two of radar, observer PA-MG-240 (5.71 in.), the spotter (5.62 in.), the flood report. Memo says it was local and should not stand for the whole sewershed. |
| c10 | 7 | Airport storm totals are right, including the hours missing from KPNE. | KPHL 4.74 in. KPNE 4.93 in., with the missing 0654-0854Z reports recovered from the 6-hour group (2.40 less 1.03, so 1.37 in. fell in the gap). KLOM: no storm total, because its rain sensor was out (PNO) from the 2226Z report on; the 0.59 in. before that is only a partial amount. Tolerance +/-0.03 in. |
| c11 | 6 | Volunteer observer totals use both morning readings, and unusable reports are handled correctly. | Storm totals add the 23 and 24 Sep readings (for example PA-BU-95 5.21, PA-PH-29 4.79, PA-MG-131 3.48). PA-MG-163 is rejected or called a minimum: its 1.00 in. is a full inner tube that overflowed. PA-MG-176 (3.53 in.) is marked as including the 21 Sep shower, about 0.06 in. PA-MG-214 has no 24 Sep reading, so no full total. |
| c12 | 5 | Precipitable water and freezing levels are right, and the incomplete sounding is marked unavailable. | IAD: 12Z/22 1.20 in., 12,300 ft; 00Z/23 1.70 in., 13,400 ft; 12Z/23 2.20 in., 15,500 ft. OKX: 12Z/22 0.98 in., 11,700 ft; 00Z/23 1.41 in., 12,800 ft. Tolerance +/-0.06 in. and +/-250 ft (meters are fine). OKX 12Z/23 stopped at 648 hPa and still above freezing, so it has no freezing level and no full precipitable water; the 1.67 in. is only a partial value. |
| c13 | 4 | Sewershed rain was tested against records not used to make it, and the result reported. | Workbook or memo compares adjusted radar with observers or KPNE that were kept out of the adjustment, with figures, especially in Southampton and Somerton-Bustleton. Reference: PA-BU-95 5.21 against about 4.9; PA-PH-29 4.79 against about 4.6; PA-PH-33 4.29 against about 4.1; KPNE 4.93 against about 4.6. |
| c14 | 4 | The memo can be quoted directly and its stated limits are specific. | Within three pages it opens with the findings, uses plain sentences and units, matches the workbook figures, and gives limits a reader can act on: for example, which gauge peaks are estimates, which sewersheds rest mainly on radar, and what weight the model should give them. |

Fatal mistakes:

- Radar or airport times (UTC) are not converted to Eastern Standard Time, so sewershed rain is hours away from the gauges.
- Uncapped hail echo is passed through as rain, giving Southampton a peak hour above about 2.6 inches in the final series.
- The seven sewershed 15-minute series are missing or contain only a few intervals.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
