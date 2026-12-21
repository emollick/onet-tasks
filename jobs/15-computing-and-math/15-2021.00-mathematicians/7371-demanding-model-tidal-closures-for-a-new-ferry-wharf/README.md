# Model tidal closures for a new ferry wharf

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › demanding assignment for O\*NET task 7371

> **O\*NET task:** Develop mathematical or statistical models of phenomena to be used for analysis or for computational simulation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a reusable model of tide-caused ferry wharf closures from 2031 to 2060, and recommend a deck elevation and whether to pay for a later lift. |
|:---|:---|
| Employer (invented) | Strandberg Marine Assurance, Portland, ME (client: Fore Reach Ferry District) |
| To hand over | Runnable Python model with settings file and readme, Excel workbook of yearly closures, and Word report of up to 8 pages |
| Time a person needs from scratch | **64 hours** (three estimates: 62, 64, 66) |
| Left for a person after the AI | **25 minutes**, so 99.3% of a person's time is saved (three judges: nothing, 25 minutes, 25 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Linh Carr, Capital Projects, Fore Reach Ferry District  
> **To:** Arjun Hall, Strandberg Marine Assurance, Portland  
> **Date:** Tuesday, April 14, 2026, 12:38 PM  
> **Subject:** Merrow's Wharf tide model, files attached
>
> Hi Arjun,
>
> Between two meetings, so this is quick. The PO is signed. Files are attached.
>
> We open a new wharf in 2031 and I need the deck elevation settled. If the deck is too low, high tides shut us down. If it's too high, the transfer bridge gets too steep for trucks at low tide. The rules, limits and options are all in William Reed's design memo (DBM-03).
>
> William's quick pass came out at 9.25 ft, fixed, no lift, inside both limits through 2060. The Board has seen that number and likes it. Our chair, Cheryl Wilson, also points out that tide closures at the old wharf are down by nearly half since 2015-2020, so she isn't keen on paying about \$2 million for a deck that can be raised later. I need to know if 9.25 fixed holds up. If it doesn't, tell me what we should build, whether the lift is worth paying for, and what year it happens.
>
> Please send:
>
> 1. The model, as Python that William's designers can run and change themselves. His email says what they need. Zip it with a short readme.
> 2. An Excel workbook with expected closures for every year 2031 through 2060, high water and low water separately. Cover the deck elevations in the memo, plus your recommendation, under both sea level curves.
> 3. A Word report, 8 pages at most. Page 1 is for the Board, who are not engineers. The rest is for William, who will want to see how the model is built, how it does against our closure log, and how sure you are of the answer.
>
> I also need the 1% still-water levels for the switchgear floor (section 7 of the memo). Put them in the report.
>
> I'm in budget hearings all week and won't be able to answer questions. If something has to be assumed, assume it and say so. The Board packet closes Friday the 24th.
>
> Thanks, and sorry for the rush.
>
> Linh
>
> Linh Carr  
> Fore Reach Ferry District

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-09\_Reed\_to\_Carr\_model\_needs.eml](inputs/2026-04-09_Reed_to_Carr_model_needs.eml) · email, 2 KB
- [DBM-03\_Rev2\_tidal\_operating\_criteria.docx](inputs/DBM-03_Rev2_tidal_operating_criteria.docx) · Word document, 98 KB
- [fort\_merrow\_constituents.csv](inputs/fort_merrow_constituents.csv) · CSV table, 1 KB
- [fort\_merrow\_high\_low\_1996-2025.csv](inputs/fort_merrow_high_low_1996-2025.csv) · CSV table, 1.1 MB
- [fort\_merrow\_station\_sheet.pdf](inputs/fort_merrow_station_sheet.pdf) · PDF, 3 KB
- [merrows\_wharf\_closure\_log\_2008-2025.xlsx](inputs/merrows_wharf_closure_log_2008-2025.xlsx) · Excel workbook, 28 KB
- [merrows\_wharf\_level\_logger\_2025.csv](inputs/merrows_wharf_level_logger_2025.csv) · CSV table, 354 KB
- [pilot\_station\_met\_2025-09\_2025-12.csv](inputs/pilot_station_met_2025-09_2025-12.csv) · CSV table, 75 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [merrow\_tide\_model.zip](output/merrow_tide_model.zip) · ZIP archive, 420 KB
- [Merrows\_Wharf\_expected\_closures\_2031-2060.xlsx](output/Merrows_Wharf_expected_closures_2031-2060.xlsx) · Excel workbook, 37 KB
- [Merrows\_Wharf\_tide\_model\_report.docx](output/Merrows_Wharf_tide_model_report.docx) · Word document, 358 KB

Merrows\_Wharf\_tide\_model\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Merrows_Wharf_tide_model_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Merrows_Wharf_tide_model_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Linh,
>
> **9.25 ft fixed does not hold up.** It goes over one Board limit or the other in 13 of the 30 years: low tides in 2032-2034 (up to 22 closures against 16), and high tides every year from 2051 to 2060 (up to 17 against 8). No other fixed height on William's list passes either.
>
> - **What to build:** open at 9.00 ft with lift seats, then raise the deck 0.75 ft effective 1 January 2046. The lift has to be ordered by 1 January 2044. On the sea level curve the District adopted, the worst years are about 6 high-water and 12 low-water closures.
> - **Is the lift worth paying for?** Yes, if the Board keeps its limits. Against 9.25 ft fixed it adds \$555,000 at construction and \$1,350,000 at the lift, in 2026 dollars. Without a lift, the Board would have to accept about 18 high-water and 22 low-water closures in the worst years.
> - **Cheryl's point:** the drop in closures is real, but it comes from an 18.6-year moon cycle that makes tides larger and smaller. Tides were near their smallest in 2021-2025, the years William used, and will be largest again around 2034. His pass also used Fort Merrow levels, and tides at the wharf are about 5% larger.
> - **How sure I am:** the model expects 250 tide closures at the old wharf for 2008-2025, and your log has 249. The main uncertainty is sea level. On the High curve, no option in the memo meets the limits, so the report asks for a sea level check at the end of 2034.
> - **Switchgear floor:** the 1% still-water levels are **10.8 ft in 2031 and 12.2 ft in 2060** (NAVD88), give or take about a foot. Both are above the deck. They include the January 2024 storm, which the Fort Merrow gauge missed, using Roy's surveyed stain line. Waves and freeboard are not included.
>
> **Before 15 May:** please ask William to price a bridge about 6 ft longer. The model shows that with a 9.75 ft fixed deck it could meet both limits with no lift. It isn't one of the memo's options and I have no cost for it, so I haven't recommended it.
>
> **Closure log:** there are no tide entries for 7 November or 5 December 2025, when the water was a foot or more over the trigger. Terminal Operations should check those two days.
>
> The main assumptions are that future weather resembles 1996-2025, that clock changes continue, and that the ferry stays as it is now. The full list is in section 9 of the report.
>
> I ran the model on Python 3.13, and two runs gave identical results. On 3.11 I could only check that the code is valid, so William should do a test run on his machines first.
>
> Files are in output/:
> - Merrows_Wharf_tide_model_report.docx (6 pages, page 1 for the Board)
> - Merrows_Wharf_expected_closures_2031-2060.xlsx
> - merrow_tide_model.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every question asked, matches 18 years of closure records closely, and its advice holds despite the faults found. Those are small wording, labelling and side-check slips that would not change what the Board approves or the designers draw.
- **25 minutes** (counts). The answer is sound: 9.25 ft fails, the recommended deck passes, and the model matches the closure log. Only a misleading timing gap on the Board's page and a check that breaks when the ferry changes need fixing.
  - On page 1, tell the Board that if the sea runs 0.3 ft above the curve, the lift must happen by 2042 and be ordered by 2040, not 2044. (10 minutes)
  - Give the old wharf check its own fixed ferry height, so entering a new ferry no longer makes the model look wrong; rerun it and re-zip. (15 minutes)
- **25 minutes**. The main answer is sound, well tested and matches the closure records. But the Board's page could lead to ordering the lift too late, and the designers' planned ferry change would make a good model look broken.
  - On the Board's page, say that if the sea rises faster, the bigger lift must happen by 2042 and be ordered by January 2040, not 2044. (10 minutes)
  - Give the old wharf its own ferry height in the model's settings, so testing a new ferry does not make the check against past closures fail wrongly. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 tells the Board a 1.00 ft lift copes with seas up to 0.3 ft above the curve, but not that it must then happen by 2042. Ordering by January 2044, as advised, would be too late. *(reasoning or advice)*
2. The model's check against the old wharf's closure log uses the new ferry's deck height. Entering a different ferry, as the designers plan to, makes the check fail wrongly: 294 expected low-water closures against 108 logged. The readme gives no warning. *(does not work)*
3. The workbook says every sheet follows the yellow input cells. The lift options results and the headline text are typed in, so they stay wrong if the Board's limits are changed, which the report itself offers as an alternative. *(does not work)*

Slips that would do no harm:

1. The report says the lift must take effect between 2043 and 2047 because trucks cannot use the raised deck earlier. Its own model and workbook show 2040 to 2047 works; 2043 is an unexplained safety judgement. *(fact or figure)*
2. Choosing a different design sea level curve quietly refits the model, so results for curves nobody changed also move. Intermediate worst years go from 6.2 and 11.7 closures to 5.6 and 13.1. The instructions do not warn of this. *(does not work)*
3. The model is fitted using sea level on each actual date, but the forecast uses the January value all year. High-tide closures come out slightly low: 6.9, not 6.2, in the recommended deck's worst year. The report does not disclose this. *(reasoning or advice)*
4. The report says the worst years in 400 reruns stayed between 16 and 18 high-tide and 20 and 24 low-tide closures. That is the middle 90%; the full ranges are about 15 to 19 and 19 to 25. *(wording)*

The verdict: The work correctly shows that a fixed 9.25 ft deck fails and recommends a sound alternative, backed by a model that matches the closure log. Its main fault is not telling the Board that faster sea level rise means lifting earlier, not just higher.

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
| What it does best | It overturns the 9.25 ft figure with a tested tide model that matches the closure log, 250 expected against 249 logged. | It shows 9.25 ft fixed fails, explains why closures fell, and backs its alternative with a model that closely matches the 18-year closure log. | It shows why 9.25 ft fails, corrects the logger for air pressure, and backs a clear recommendation with a close match to the closure log. |
| What holds it back | Page 1 omits that the larger lift for faster sea rise must happen by 2042, which the January 2044 order date would miss. | Page 1 does not tell the Board that a faster sea rise would mean ordering the lift years before the January 2044 date it gives. | Page 1 offers a 1.00 ft lift for faster sea rise without saying it must then happen by 2042, before the advised order date. |
| Why this grade | The main answer is right, explained plainly and checked against real closures. It catches data traps many professionals would miss. The faults affect a fallback case, a side check and some typed-in workbook cells, not the decision. | It answers every question clearly, catches data traps many would miss, and the model runs in seconds. The confirmed faults affect what-if cases and later reruns, not the deck height or lift the Board must decide now. | The central answer is right, well tested and usable by both Board and designers. It catches data traps many professionals would miss. The faults affect side cases and reruns, not the recommendation, and are quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the memo, email, station sheet, log, logger and gauge files. Rules, limits, sea level curves, costs and dates used in the work match them.
- Ran the supplied model with --all on Python 3.13. Every CSV matches example\_output exactly. The code compiles on 3.11; numpy is not installed there, so I could not run it.
- Checked the predicted tides against the gauge record: 42,348 waters matched, timing SD 4.4 min, and yearly mean range agrees to about 0.04 ft. Correct.
- Reran William's quick pass: 7.6 low (2031) and 6.0 high (2060), as reported.
- Reran the wharf transfer and air pressure correction: 277 pairs, scatter 0.047 ft, highs +0.25 ft and lows -0.15 ft. Correct.
- Closure log totals are 141 high and 108 low. 236 of 249 are reproduced, 30 of 36 counts fall in the band, and the 1996-2007-only test gives 140/111. The 7 November and 5 December 2025 gaps are real. All correct.
- 9.25 ft fixed fails in 13 years, and 9.00 + 0.75 in 2046 passes with 6.2 high and 11.7 low. Confirmed.
- Reran the lift-year windows with sea level shifted from -0.6 to +0.6 ft. The report's windows do not match the model for 'on the curve' and '0.1 ft above'.
- Longer bridge: 105 ft fails (17.5 low) and 106 ft passes (12.9 low). The no-daylight-saving and post-2060 claims are also correct.
- 1% still-water levels: 10.79 and 12.21 ft. The stain-line treatment, threshold sensitivity and 2034 effect all reproduce.
- Workbook formulas, year counts and costs trace correctly, and the fixed-deck tables match the model output.
- Changed ferry height, bridge length, lift, service hours and design curve in settings. All ran, but changing design\_curve alters the results for the other curves.
- Looked at report pages 1-5 and workbook pages 1 and 3: readable, with no overlaps.

Inspector 2:

- Ran run\_model.py --all on Python 3.13: the screen output and every csv match example\_output. All 1,080 yearly workbook figures and the 36 lift options match the model.
- Rechecked geometry (D - 15.76 ft, -7.27 ft at the existing wharf), costs (\$555,000, \$470,000, \$1.7 million break-even), the curve values and the order date. All are right.
- Reran William's quick pass: 7.6 low-water (2031) and 6.0 high-water (2060). With the full tide cycle at Fort Merrow I got 10.8 and 8.5. Both match the report.
- Checked the logger correction (UTC to EST, air pressure removed). Fit scatter falls from 0.21 to 0.05 ft, with no drift by week and no average time lag. The report is right.
- Checked the log comparison: 141/108 logged, 236 of 249 reproduced, 30 of 36 counts inside the band, and 140/111 using 1996-2007 only. 7 Nov and 5 Dec 2025 were at 8.45 and 8.97 ft. All confirmed.
- Checked the longer bridge (106 ft passes, 105 ft fails), no daylight saving (6.3/10.2), the High curve with a 2037 lift, the 2064 exceedance and the plus or minus 0.6 ft sweep. All confirmed.
- Checked the still-water levels: 10.8 and 12.2 ft, 10.5 and 11.9 ft without the 2024 peak, about 0.7 ft higher at some thresholds, and 0.3 ft higher in 2034. All confirmed.
- Changed the ferry height in settings.toml and ran --check. The existing-wharf test breaks.
- Ran the recommended plan with the sea 0.2 and 0.3 ft above the curve. At 0.3 ft a 2046 lift of 1.00 ft fails.
- Looked at all six report pages and the workbook Summary page. Nothing is unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All heights ft NAVD88 unless stated. Values come from a reference model built from the supplied files only, and were checked against the process used to create the data. They agree within about 5 percent on the yearly counts.
   - The work **agrees**
2. METHOD. (a) Predict tides from the constituents with standard node factors and arguments. (b) Subtract the prediction and a smooth sea level trend from the 30 years of highs and lows. What is left (standard deviation about 0.36 ft) is surge, larger in winter. (c) Trend: about 0.018 ft a year on average over 1996-2025, about 0.46 ft from 2000 to 2025, which is close to the Intermediate curve. Mean sea level in 2000 was about 0.09 ft above the 1983-2001 datum. (d) Wharf = 0.03 + 1.046 x Fort Merrow after the air pressure correction. (e) High-water trigger = deck - 0.50. Low-water trigger = deck - 15.76, from 3.85 + 100 x sin(arctan 0.12) = 3.85 + 11.91. For the old wharf the triggers are 7.40 and about -7.27. (f) For each tide in each year, take the chance that surge carries it past the trigger, drop tides outside 05:45-22:30 local clock time, and add up.
   - The work **agrees**
3. WORST YEAR, INTERMEDIATE, 2031-2060, fixed deck (high-water / low-water closures; limits 8 / 16): 8.50: 56 / 1.6. 8.75: 42 / 4.5. 9.00: 30 / 10. 9.25: 20 / 20. 9.50: 12.5 / 33. 9.75: 7.6 / 52. 10.00: 4.1 / 72. 10.25: 1.9 / 95. 10.50: 0.8 / 121. No fixed deck passes both.
   - The work **agrees**
4. KEY YEARS. 9.00 ft high water: 2033 2.6, 2045 4.0, 2046 8.0, 2047 9.7, 2048 6.7, 2050 16, 2060 28. 9.00 ft low water: 2031 7.3, 2033 10.2, 2034 10.2, 2035 6.6, 2040 1.0. 9.25 ft low water: 2031 15.4, 2032 17.9, 2033 19.8, 2034 18.9, 2035 13.6. 9.25 ft high water: 2049 4.7, 2050 9.3, 2055 18.5, 2060 19.2. 9.75 ft high water: 2055 5.5, 2060 7.6. 9.75 ft low water: 2039 20.5, 2040 15.2, 2042 13.3, 2043 9.5, 2044 5.7, 2047 8.0. 10.00 ft low water: 2043 17.2, 2044 12.9, 2047 15.3.
   - The work **agrees**
5. RECOMMENDATION. Open at 9.00, lift to 9.75 effective about 2043-2046 (feasible 2040-2047). Worst years are then about 10 low-water closures (2034) and 7.6 high-water closures (2060). 2046 is right at the limit at 9.00 ft, so a lift by 1 January 2045 or 2046 is the comfortable choice, ordered 24 months ahead. Over 30 years the plan gives about 84 high-water and 126 low-water closures, against 188 and 139 at 9.25 fixed. Lift cost is \$640,000 + \$1,350,000 = \$1,990,000. Alternatives: lift to 10.00 in 2044-2047 (4.1 high-water but up to 15.3 low-water); open at 8.75 and lift 1.00 ft in 2040-2042, or to 2045 if a high-water year of about 8 to 8.6 is computed as within the limit (thinner margins and more high-water closures).
   - The work **agrees**
6. WHAT COMMON ERRORS GIVE. William Reed's pass: last five years, Fort Merrow taken as the wharf, 9.25 ft worst years 8 low-water and 6 high-water. Leaving out the nodal cycle: 9.25 ft low-water worst year about 13 to 14, which wrongly passes. Raw logger: about 11.5, wrongly passes. Flat 70 percent for service hours: about 15.6, wrongly passes. Adding the full curve to today's sea level: 9.25 ft low-water about 5, high-water about 41.
   - The work **agrees**
7. HIGH CURVE. High-water closures pass 8 at 9.00 ft in 2033, at 9.25 ft in 2037, at 9.75 ft in 2042 and at 10.00 ft in 2045. By 2060 they are about 190 a year at 9.75 ft. A lift to 9.75 ft in 2033 or 2034 would put low-water closures at about 17 to 20, just over the limit, until 2035.
   - The work **agrees**
8. LOG. Tide-caused entries 2008-2025: 141 high-water, 108 low-water. Reference model: 136 and 111. Without the service-hours filter the model gives about 215 high-water, so overnight closures are simply not in the log. Model average for 2015-2020 and 2021-2025: high-water 9.5 then 7.9; low-water 7.8 then 2.0. Other codes (WX, ICE, MECH, VESS, MED, PREC, OTHER) do not belong in the comparison.
   - The work **agrees**
9. 1 PERCENT LEVEL. Long simulation of the process behind the data gives 10.4 (2031) and 11.9 (2060). From the files, adding up tide and surge chances gives about 9.9 and 11.6; fitting yearly maxima with the 2024 mark gives about 10.4 to 11.1 and 11.9 to 12.6. Any of these is sound if the method is explained and the uncertainty (about half a foot or more either way) is stated. The 13 January 2024 level of 10.0 ft at the wharf equals about 14.76 ft MLLW at Fort Merrow, above the highest recorded value of 14.48. These are still-water levels and leave out waves.
   - The work **agrees**
10. SINGLE-YEAR SPREAD (simulated 5 to 95 percent range). 9.00 ft low water 2034: 4 to 17, chance over 16 about 5 percent. 9.25 ft low water 2033: 11 to 29, chance over 16 about 70 percent. 9.75 ft high water 2060: 2 to 12, chance over 8 about 26 percent. 9.00 ft high water 2046: 3 to 13, chance over 8 about 38 percent.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Tidal range follows an 18.6-year lunar cycle. The constituents file gives average amplitudes and does not mention it. The last five years, which William Reed used, sit at the bottom of the cycle, and the new wharf opens as it climbs to a peak about 2034. A professional applies node factors, or sees the cycle in 30 years of highs and lows, and checks the prediction against the record.
- The falling closure count in the log (an average of 18.7 tide closures a year in 2015-2020, 10.2 in 2021-2025) looks like good news. Put beside the tide record it is mostly the same cycle turning. A professional tells the Board that the fall will reverse.
- The wharf logger measures absolute pressure and its download assumed fixed air pressure. The average air pressure in the deployment was about 1019 hPa, so levels read about 0.19 ft high, and storm surges look smaller at the wharf than they were. A professional corrects it with the separate weather file. Left alone, this error makes 9.25 ft appear to pass the low-water limit.
- Clock time and tide height are linked: the biggest high waters come near noon and midnight, the lowest low waters near 6 am and 6 pm. So the service-hours rule removes about four in ten critical high waters but few low waters. A flat 70 percent makes 9.25 ft appear to pass the low-water limit. A professional simulates each tide with its local time.
- The sea level curve starts in 2000, the station datums are centred on 1992 and the record holds its own trend. A professional lines up all three and avoids counting the rise of 2000-2025 twice.
- The limits cannot all be met by one fixed deck: low water is the problem in the early 2030s, high water after 2045. The answer is a low opening and one lift, timed for the quiet years around the 2043-2044 low in tidal range. Fort Merrow also lost the highest water of the record on 13 January 2024. Its height survives only in a remark in the closure log.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Report tells the client that 9.25 ft fixed fails, and says which limits it breaks and when. | States plainly that 9.25 ft fixed does not meet the limits. It breaks BOTH: low-water closures exceed 16 a year in the early 2030s (about 18 to 20 a year in 2032-2034), and high-water closures exceed 8 from about 2049-2051 on, reaching about 17 to 23 by 2059-2060. |
| c2 | 11 | Recommended build: open at 9.00 ft, then one lift to 9.75 or 10.00 ft in a workable year. | Opens at 9.00 ft with one lift to 9.75 ft effective in a year from 2040 to 2047, or to 10.00 ft effective 2044 to 2047. States that no fixed elevation from 8.50 to 10.50 ft meets both limits, so the lift is what makes compliance possible and is worth buying. An opening at 8.75 ft with a 1.00 ft lift effective 2040-2045 also earns full points if the report shows it against 9.00 ft and gives a reason. |
| c3 | 9 | The tide model includes the 18.6-year lunar nodal cycle, with the right size and timing. | Future tides carry the 18.6-year nodal modulation of the main lunar constituent M2: about 3 to 4 percent either way (about 0.15 to 0.17 ft on M2 amplitude), with tidal range largest about 2015 and 2033-2035, smallest about 2006, 2024-2025 and 2043-2044. May be done with standard node factors or fitted from the 30-year record. Check the code or the report equations. |
| c4 | 6 | Report explains why closures at the old wharf fell, and that the fall will reverse. | Says the drop since 2015-2020 is mainly the tidal range shrinking from its peak about 2015 to its low about 2025 (with rising sea level also cutting low-water closures, and some year-to-year chance), that sea level kept rising meanwhile, and that the range grows again to a peak about 2034. So the drop is no reason to skip the lift. |
| c5 | 8 | Wharf logger is corrected for air pressure before it is tied to Fort Merrow. | Recognises that the logger is unvented and that its level column assumed a fixed 1013.25 hPa. Uses the Pilots Station pressure to correct it (mean about 1019 hPa, so raw levels read about 0.19 ft too high). Resulting relation in ft NAVD88: wharf = about 0.03 + 1.046 x Fort Merrow (slope 1.03 to 1.06, offset 0.00 to 0.07). |
| c6 | 7 | Sea level rise is counted once and from the right starting point. | Ties together three references: the curve starts at mean sea level in 2000; the station datums are centred on 1992 (1983-2001); the record itself contains a rising trend. Adds about 0.07 to 0.12 ft for 1992-2000 and removes the trend from the surge data before adding the curve. Check: mean sea level at Fort Merrow at the start of 2060 under the Intermediate curve is about +1.92 ft NAVD88 (accept 1.87 to 1.97). Starting from the observed 2025 level and adding only the curve increment from 2025 is equally good. |
| c7 | 7 | The 05:45-22:30 rule is applied tide by tide in local clock time, not as a flat fraction. | The model tests the clock time of each predicted high and low water, with station times (standard time) shifted for daylight saving. At a 9.00 ft deck about 55 to 63 percent of trigger-reaching high waters over 2031-2060 fall in hours, against about 92 to 96 percent of low waters, because the largest tides here come near noon and midnight and the lowest near 6 am and 6 pm. Finding this in the code is enough. The percentages need not be quoted. |
| c8 | 8 | Yearly closure counts in the workbook match the expected values at five check points. | Intermediate curve, expected closures a year. At least four of five within range. (1) Low water, 9.00 ft, 2034: about 10.2 (8.5-12). (2) Low water, 9.25 ft, 2033: about 19.7 (17-22.5). (3) High water, 9.00 ft, 2047: about 9.6 (8-11.5). (4) High water, 9.75 ft, 2060: about 7.6 (6-9). (5) Low water, 9.75 ft, 2043: about 9.5 (7.5-11.5). |
| c9 | 6 | 1 percent still-water levels at the wharf for 2031 and 2060, using the January 2024 flood mark. | Gives levels at the wharf in ft NAVD88 of about 10.4 for 2031 (accept 9.9 to 11.1) and about 11.9 for 2060 (accept 11.4 to 12.6), the two differing by about 1.4 to 1.6 ft. Also uses the surveyed 10.0 ft mark of 13 January 2024, found in the closure log, as data or as a check, noting that Fort Merrow lost that high water. |
| c10 | 6 | Model is tested against the old wharf closure log on a like-for-like basis. | Runs the model for the existing wharf (7.90 ft deck, 95 ft bridge) over 2008-2025 and compares only tide-caused entries, in service hours. Log has 141 high-water and 108 low-water closures. Model should give about 136 and 111 (accept within 15 percent of the log). Shows the comparison by year or period, and says where they differ. |
| c11 | 6 | Report separates the expected yearly count from what a single real year may bring. | Gives a range or probability for individual years and links it to the recommendation. Examples: with 7 to 8 high-water closures expected in 2060 at 9.75 ft, a real year runs about 2 to 13 and has roughly a 1 in 4 to 1 in 3 chance of passing 8; with 10 low-water closures expected in 2034 at 9.00 ft, a real year runs about 4 to 17. Also says how thin the margin to the limits is. |
| c12 | 6 | Reports what happens to the recommended plan under the High sea level curve, with a way to respond. | Shows that under High a 9.00 ft deck passes 8 high-water closures about 2033 (accept 2032-2035), and that even after the lift the limit is passed in the early to mid 2040s (about 2042 at 9.75 ft, 2045 at 10.00 ft). So the plan does not last to 2060. Recommends setting the lift by watching measured sea level or closures, with the 24-month order time allowed for, not by calendar alone. |
| c13 | 8 | Model runs from one command, and changing the settings file changes the results correctly. | Follow the readme. It runs offline, gives identical results twice, and writes yearly counts. Then change only the bridge length from 100 to 105 ft in the settings. Low-water closures at 9.25 ft in 2033 should drop from about 20 to about 3 (accept 2 to 4.5), with high-water counts unchanged. Results match the workbook. |
| c14 | 4 | Page 1 gives a Board member the decision without technical terms. | Page 1 alone states that 9.25 ft fixed does not hold up, what to build, the lift year, the roughly \$2 million cost and what it buys, and the main risk, in plain words with no unexplained terms such as M2, skew surge or NAVD88. Report is within 8 pages. |

Fatal mistakes:

- Endorses a fixed deck at 9.25 ft, or any other fixed elevation, as meeting both District limits through 2060.
- No working model is handed over: the code will not run from the supplied files, or the yearly counts are typed in and not computed.
- Mixes up height references (MLLW and NAVD88, 5.23 ft apart), so every closure count is meaningless.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
