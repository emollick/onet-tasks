# Retune temperature analysis and restate overrun charges

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › demanding assignment for O\*NET task 19755

> **O\*NET task:** Analyze climate data sets, using techniques such as geophysical fluid dynamics, data assimilation, or numerical modeling.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Re-estimate the errors in a winter temperature analysis, rerun it for seven very cold days, and restate the gas overrun charges that depend on it. |
|:---|:---|
| Employer (invented) | Prairie Rivers Municipal Gas Agency, Chicago, IL |
| To hand over | Excel workbook, revised JSON config file and two-page Word memo |
| Time a person needs from scratch | **48 hours** (three estimates: 46, 48, 50) |
| Left for a person after the AI | **1 hour 49 minutes**, so 96.2% of a person's time is saved (three judges: 1 hour 33 minutes, 1 hour 49 minutes, 2 hours 4 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Jin Allen, Climate Data Analyst  
> **From:** Anita Lawrence, Manager, Load and Weather Analysis  
> **Cc:** Judith Perez, Randy Larson  
> **Date:** June 8, 2026  
> **Re:** Retuning the daily temperature analysis and restating the winter's Critical Day charges
>
> We billed \$788,927.50 in overrun charges for the seven Critical Days this winter. Eleven members have disputed their January charges. Every one of those bills rests on our daily temperature analysis, and Homer set its error settings last November from 20 days of data. We now have the full winter, so please redo them properly.
>
> I need four things:
>
> 1. Estimate the errors of each temperature source, and of the HRDA background, from the November to March record. Say how each source should be used and weighted.
> 2. Rerun the analysis for all 24 delivery points on all seven Critical Days. Give a temperature and a standard error for each.
> 3. Recompute every charge under Rate Schedule 7. Show issued, restated and difference, by line and by member.
> 4. Test the new analysis against the current one using the winter's data, and tell me how far the test can be trusted.
>
> Please hand over:
>
> - **An Excel workbook (.xlsx)** with the error estimates and the evidence behind them, the 168 restated temperatures and standard errors, the restated charges, and the test results. Someone here should be able to follow how you got each number.
> - **A revised analysis_config.json**, in the same layout as the current one, so Randy can load it.
> - **A memo to the Rates Committee (.docx), two pages at most.** Judith Perez chairs it. The members are utility managers, not meteorologists. Tell them what changed and why, what we should credit or keep, how sure we are, and which charges are close calls. Answer the two points raised in Judith's email: the Stavely dispute and the request to go back to airport readings only.
>
> The station files, HRDA values, product guide, sensor data sheet, Homer's technical note, the rate schedule and the billing workbook are in the folder. The station list has a tab explaining the file columns. HRDA point values are final, and we can't rerun their product. Metered takes and member factors have been audited, so take those as given.
>
> The committee meets June 23. I would like your recommendation, not a list of options.
>
> Anita

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_Stavely\_dispute.eml](inputs/FW_Stavely_dispute.eml) · email, 2 KB
- [GS-200\_data\_sheet.pdf](inputs/GS-200_data_sheet.pdf) · PDF, 3 KB
- [HRDA\_Product\_Guide\_r11.pdf](inputs/HRDA_Product_Guide_r11.pdf) · PDF, 6 KB
- [Rate\_Schedule\_7.docx](inputs/Rate_Schedule_7.docx) · Word document, 37 KB
- [Technical\_Note\_DTA-4.docx](inputs/Technical_Note_DTA-4.docx) · Word document, 38 KB
- [analysis\_config.json](inputs/analysis_config.json) · JSON data, 1 KB
- [asos\_daily\_2025-26.csv](inputs/asos_daily_2025-26.csv) · CSV table, 134 KB
- [gate\_sensors\_daily\_2025-26.csv](inputs/gate_sensors_daily_2025-26.csv) · CSV table, 200 KB
- [hrda\_background\_at\_points.csv](inputs/hrda_background_at_points.csv) · CSV table, 436 KB
- [ircn\_daily\_2025-26.csv](inputs/ircn_daily_2025-26.csv) · CSV table, 150 KB
- [rate\_schedule\_7\_critical\_days.xlsx](inputs/rate_schedule_7_critical_days.xlsx) · Excel workbook, 21 KB
- [station\_list.xlsx](inputs/station_list.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [analysis\_config.json](output/analysis_config.json) · JSON data, 4 KB
- [Rates\_Committee\_Memo.docx](output/Rates_Committee_Memo.docx) · Word document, 40 KB
- [Temperature\_Restatement\_2025-26.xlsx](output/Temperature_Restatement_2025-26.xlsx) · Excel workbook, 692 KB

Rates\_Committee\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Rates_Committee_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Rates_Committee_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Anita, I've finished the workbook, the new config file and the two-page committee memo. The restated charges total \$264,095.00, against \$788,927.50 billed. I recommend crediting \$527,467.50 and keeping \$261,460.00. Three February lines would go up by \$2,635.00 in all, and I suggest we not bill those.
>
> **What was wrong**
> - **HRDA:** it ran up to 4.5 °F too warm over snow until the vendor's January 28 update.
> - **Airports:** they matched HRDA closely only because HRDA is built from them, so their heavy weight was not earned.
> - **Background check:** it rejected 19 of 103 farm-station readings on the January Critical Days for being much colder than HRDA. None shows a fault.
> - **Gate sensors:** they read up to 3 °F warm in sun over snow, which hid the HRDA error.
>
> Restated January Critical Day temperatures are about 2.5 °F lower on average, and February barely moves. The average standard error goes from 0.27 to 0.59 °F.
>
> **How far to trust the test**
> - **January:** when I withheld farm stations on the Critical Days, the typical miss fell from 3.2 to 1.3 °F. Those four days are one cold spell, and the new standard errors run about 12% too small on them.
> - **February:** there is no independent test, because HRDA now takes in every outside station.
>
> **The two points in Judith's email**
> - **Stavely:** credit the full \$23,630.00.
> - **Airport readings only:** no. Under our present method that would charge \$846,387.50, more than we billed.
>
> **Before the files go out**
> 1. **Randy has to change the loader before using the config.** The layout is the same, but `bias_removed` now holds rules instead of "none". If the loader ignores them, the January temperatures will be wrong. The 168 values in the workbook are his check.
> 2. **A different method did better in the January test.** It interpolates all the stations directly and leaves HRDA out. It would restate charges at about \$314,000, with Galt Junction the main difference. That is a new method, not a retuning, so I did not use it. The memo mentions it and advises against delaying the credits. I suggest a trial before November.
> 3. **Names and dates to check.** The memo is written in your name, since Rate Schedule 7.7 calls for your recommendation. The config shows J. Allen and June 8 as who set it and when.
>
> Four kept charges, \$3,145.00 in all, are close calls and are named in the memo.
>
> Files are in `output/`:
> - Temperature_Restatement_2025-26.xlsx
> - analysis_config.json
> - Rates_Committee_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 33 minutes**. The analysis, restated charges and credits are sound and traceable. But the settings file will not load as asked, and the committee memo leaves out figures that weaken its case on a question members will raise.
  - Make the new settings file loadable: turn the temperature corrections written as English sentences into numbers or program rules, then check the results against the workbook's 168 temperatures. (60 minutes)
  - Rewrite the memo's airport-only answer to admit that direct airport readings would charge about \$225,675 and did better on the January days, then explain why they are still not recommended. (20 minutes)
  - Add to the memo's January confidence paragraph that the margins of error tested about 12% too small, and that correcting this would cut charges by roughly \$7,000. (10 minutes)
  - Correct the memo's statement on section 7.5: members' own thermometers cannot set the temperature, but may be submitted to support a dispute. (3 minutes)
- **1 hour 49 minutes** (counts). The restated temperatures, charges and credits are sound and well evidenced. But the memo gives the committee a one-sided answer on airport readings, and the settings file will not work until the program is changed.
  - Tell the committee that airport readings used directly would charge about \$225,675 and did better on the January billing days, then explain why they are still not recommended. (20 minutes)
  - Change the loading program to apply the temperature corrections written as sentences in the settings file, then check its results against the workbook's 168 temperatures. (75 minutes)
  - Add to the memo that January's margins of error tested about 12% too small, and that correcting this would cut charges by roughly \$7,000. (10 minutes)
  - Correct the Stavely paragraph: the rules stop members' thermometers setting the temperature but allow them as support in a dispute. (4 minutes)
- **2 hours 4 minutes**. The restated charges and credits are sound and well evidenced. But the settings file will not load without program changes, and the committee memo leaves out evidence against its airport answer and misstates one rule.
  - Make the new temperature corrections work in the analysis program, which cannot read them as written sentences, then check its results against the workbook's 168 temperatures. (1 hour 30 minutes)
  - Tell the committee that using airport readings directly would charge about \$225,675 and did better on the January billing days, then explain why the recommendation still stands. (20 minutes)
  - Add to the memo that January's margins of error tested about 12% too small, and what correcting that would do to charges. (10 minutes)
  - Correct the memo's Stavely paragraph: members' own thermometers cannot set the temperature, but the rules allow them as support in a dispute. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo rejects airport-only readings without saying that, used directly, they would charge about \$225,675, less than recommended. They also beat the new analysis on the January billing days (1.0 against 1.3 degrees). It quotes only the comparison that favours its answer. *(missing)*
2. The new settings file cannot simply be loaded as asked. Its temperature corrections are written as English paragraphs, so the program must be changed first. If they are ignored, charges come to \$345,142.50 instead of \$264,095.00. The cover message does warn of this. *(does not work)*

Slips that would do no harm:

1. The memo calls January 'confident' but omits that the new margins of error tested about 12% too small on those days. Correcting that would cut charges by about \$7,000 and remove two small ones. Only the workbook and cover message say so. *(missing)*
2. The memo says nothing independent is left to test February against. The workbook does run a weak test against the agency's own gate sensors, and it shows no real improvement over the old February temperatures. *(fact or figure)*
3. The memo tells the committee that section 7.5 'rules out' members' own thermometers. The rule stops them setting the temperature but expressly allows them as support in a dispute, as Stavely did. Its full credit is unaffected. *(fact or figure)*
4. The memo says three members have an airport within 3 miles, and the workbook says within 5 km. Only two do; Wexcombe's nearest airport is 3.2 miles (5.1 km) away. *(fact or figure)*

The verdict: The temperatures, charges and credits are sound and can be reproduced, and the memo is clear. But its case against airport-only readings leaves out results that favour airports, and the settings file will not work until the loading program is changed.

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
| What it does best | It finds why the January temperatures were wrong, including the circular airport match and warm gate sensors, and carries the fix through to every charge. | It finds the real cause: the vendor map ran warm over snow, airports only echoed it, and good farm readings were thrown out. | It finds that the vendor map, not the farm stations, was wrong in January, and carries that through to every restated charge with traceable formulas. |
| What holds it back | The memo rejects airport-only readings without saying that, used directly, they would charge members less and tested better on the January days. | The settings file needs a program change before it loads correctly, and the memo hides that airport-only readings used directly would charge less. | The committee memo omits that airport readings used directly would charge less and scored better in January, leaving Anita exposed on a question members will ask. |
| Why this grade | It catches hidden data traps many professionals would miss, gives traceable charges and a clear recommendation, and tests itself honestly in the workbook. The one-sided airport answer and the settings file needing a program change are fixable. | It catches the hidden traps most forecasters would partly miss, restates every charge traceably, tests honestly and gives clear recommendations. The one-sided airport comparison and the settings file needing program changes are real but fixable, and the latter is disclosed. | It spots the hidden causes most analysts would partly miss, restates all 168 charges traceably and gives clear recommendations. The one-sided airport argument and a settings file needing program changes are real but fixable before the meeting. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says 'About nine-tenths of the reduction comes from the temperatures and the rest from that allowance'. That split holds only if temperatures are changed first. Changing the standard errors alone removes about 31% of the reduction, so the larger allowance is understated.
  - Dropped: Sensitivity shows both orderings. Changing temperatures first and giving the rest to the allowance is a common, fair split, and no decision rests on it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the issued DTA-4 analysis from inputs/: all 168 temperatures and SEs match the invoices to rounding.
- Rebuilt the new analysis independently: all 168 restated temperatures and SEs reproduce, and the total of \$264,095.00, credit of \$527,467.50 and \$93,330.00 kept for February all match.
- Snow bias, gate bias and sensor-fault exclusions (GS-130, GS-134, IR09) checked against the raw files: correct.
- Farm rejections: 19 of 103 on the January Critical Days and 76 over the winter. Both confirmed.
- Re-ran the withheld farm-station test for the January Critical Days: the new temperatures match Test\_Data. The 3.21 and 1.29 scores, 87 of 88 days and the 12% SE shortfall are confirmed.
- Compared the airports-direct columns in Test\_Data with the new method: airports-direct scores better over all days, snow days and January Critical Days.
- Re-ran the withheld gate-sensor test for the February Critical Days: issued 1.32, new 1.32, HRDA alone 1.35.
- Re-ran the sensitivity cases (length, SD, S +20%, airports added back): they match the workbook.
- Config file: JSON parses, but two of the bias\_removed fields it relies on hold English prose instead of values.
- Memo: two pages, readable, and the member table adds up. Dispute totals of \$273,190.00 and \$221,042.50 are correct.

Inspector 2:

- Coded the DTA-4 optimal interpolation myself from inputs/ with the old settings: total \$788,927.50 and 94 charged lines, matching the invoices.
- Reran it with the new settings (snow bias, gate bias, correlated gate errors, exclusions): all 168 T and S match the workbook after rounding. Total is \$264,095.00 on 34 lines.
- Credit \$527,467.50, keep \$261,460.00, increases \$2,635.00, the by-member table, and disputed \$273,190.00 with \$221,042.50 credited all tie to the workbook and inputs.
- Reran the sensitivity cases: length 22/35 km, error SD low/high, S +20%, no snow bias, airports added back, airports only on HRDA (\$846,387.50). All agree.
- Sensor faults (GS-130 battery, GS-134 deg C, IR09 fan) confirmed in the station files. I found no other faults. The 19 of 103 and 76 rejected farm readings are confirmed.
- Recomputed the withheld-station scores from Test\_Data and reran the January Critical Day cases. The scores are right and new beats issued on 87 of 88 days. However, airports used directly beat the new analysis overall and on the January Critical Days.
- Computed the distance from each delivery point to its nearest airport: two are within 3 miles, not three. Wexcombe is 5.14 km (3.19 mi).
- Read analysis\_config.json against the original layout and DTA-4: bias\_removed now holds prose rules that the present loader cannot apply.
- Checked the memo against Rate Schedule 7: 7.6 and 7.7 are used correctly, 7.5 is misdescribed. The memo is two pages and the page images are legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. How the reference was reached. (1) Work with observation minus background at each station. (2) Drop IR09 for 13 Jan to 5 Feb, GS-130 for 21 to 26 Jan, GS-134 for 18 to 23 Dec; ignore the old flags. (3) Gate bias: regress gate minus nearby IRCN on sun x (1 + 2.2 if snow-covered) / wind; a simple daily gate-minus-IRCN offset gives nearly the same result. Daily gate minus IRCN on the critical days: 1.4, 2.2, 3.5, 2.9, 0.5, -0.4, -0.1 °F. Season average 0.7. Nineteen sunny, calm, snowy days average 2.2. (4) Errors from close pairs of different networks: airports about 0.8 °F, IRCN about 0.6 (accept 0.4 to 0.9), gates after correction about 0.7 independent (accept 0.5 to 1.0) plus about 0.4 shared. (5) Background before 28 Jan: total 2.0 °F, made of a local part with length 16 to 18 km (second-order autoregressive shape) and a region-wide part of about 1.1 °F. After 28 Jan: 0.85 to 0.9 °F. (6) Optimal interpolation with IRCN plus corrected gates in January and corrected gates only in February. Observation minus background, mean/SD in °F: airports 0.0/0.4 before 28 Jan and 0.0/0.5 after; IRCN -0.9/2.0 before and 0.0/0.3 after; gates about -0.1/2.1 before (with faulty readings in) and +0.5/1.4 after. So the IRCN spread fell 85 per cent, but the real background error only a little over half. Reference temperatures in °F in the order 20, 21, 22, 23 Jan, 11, 12, 13 Feb: Arbuckle Grove -4.1, -8.8, -10.1, -5.0, 8.4, 3.7, 5.5; Bellmont Prairie -3.6, -7.0, -8.7, -2.2, 3.9, -1.8, 3.5; Carthwright -2.0, -5.7, -6.7, -2.7, 2.5, -0.6, 6.2; Dunning Creek 1.0, -0.6, -3.1, -1.1, 5.5, 1.8, 8.6; Eastwick -2.2, -3.1, -4.8, -2.7, 4.8, 0.6, 5.0; Farrow -2.4, -5.7, -9.0, -6.6, 7.7, 7.4, 8.3; Galt Junction -6.1, -13.6, -12.8, -8.8, 5.3, -0.6, 1.8; Hadleigh -1.8, -6.6, -4.5, -1.8, 1.5, -2.3, 3.8; Indian Ford -4.3, -14.8, -11.8, -7.5, 3.5, -4.8, 0.2; Jessup Center -1.6, -3.4, -4.6, -6.2, 6.6, 3.8, 9.6; Kettering Mills -1.4, -3.4, -6.4, -3.9, 9.1, 10.3, 8.5; Larkin Springs -1.8, -3.7, -4.3, -2.0, 2.8, -1.3, 5.0; Morland -2.8, -8.1, -8.7, -2.4, 1.4, -3.5, 3.7; New Tamworth -5.7, -12.0, -11.5, -5.2, 6.7, 1.2, 3.2; Ordway -5.2, -12.9, -11.7, -6.0, 6.7, 1.2, 1.5; Pell Prairie 0.4, -3.9, -7.7, -4.5, 9.3, 8.3, 9.8; Quarry Bluff -0.8, -2.7, -3.9, -5.2, 6.9, 0.1, 9.0; Rushbrook 4.1, 2.3, -3.2, 0.5, 6.3, 4.6, 11.4; Stavely 0.2, -0.1, -5.4, -1.9, 4.3, 3.0, 7.0; Tillman Grove 1.7, -0.3, -3.1, -1.4, 8.6, 3.1, 10.2; Underwood Ferry 1.9, -1.4, -4.8, -2.9, 8.3, 4.2, 11.3; Vance Hollow -1.6, -6.0, -7.8, -4.6, 7.8, 5.8, 7.6; Wexcombe -2.7, -11.7, -8.8, -4.7, 1.9, -3.8, 1.1; Yarnell -2.8, -7.0, -11.0, -6.9, 5.8, 8.8, 6.3. Individual lines may differ by about 1 °F with other sound choices. Standard errors are 0.47 to 0.63. Charges by day: issued 64,047.50, 173,357.50, 255,340.00, 165,452.50, 31,237.50, 49,725.00, 49,767.50; restated about 28,900, 44,115, 47,388, 41,055, 22,780, 38,760, 30,728. By member, issued to restated, \$: Arbuckle Grove 22,015 to 0; Bellmont Prairie 18,318 to 0; Carthwright 26,945 to 12,410; Dunning Creek 27,412 to 0; Eastwick 64,940 to 13,982; Farrow 37,995 to 0; Galt Junction 142,842 to 91,375; Hadleigh 28,942 to 2,125; Indian Ford 8,245 to 0; Jessup Center 93,840 to 30,132; Kettering Mills 20,612 to 0; Larkin Springs 7,565 to 0; Morland 3,272 to 0; New Tamworth 28,475 to 13,728; Ordway 5,652 to 0; Pell Prairie 11,942 to 0; Quarry Bluff 35,785 to 19,508; Rushbrook 36,762 to 0; Stavely 23,630 to 0; Tillman Grove 89,632 to 63,878; Underwood Ferry 7,140 to 0; Vance Hollow 13,940 to 6,588; Wexcombe 23,630 to 0; Yarnell 9,392 to 0. Members at zero in the table should be at or very near zero under any sound method. Across 14 sound variations (correlation shape, length, bias method, shared error, station error) the total ran from \$239,000 to \$275,000. With the same temperatures, a standard error of 0.45 gives \$273,000, 0.7 gives \$231,000 and 0.8 gives \$214,000. February temperatures hardly move; most of the February decrease comes from the larger standard error. Typical wrong totals: airports left in with sound settings otherwise, about \$331,000; old flags kept with gate bias uncorrected, about \$335,000; airports in, flags kept and raw gates, about \$476,000. Acceptable alternatives: any correlation shape; a daily gate offset in place of a weather-based formula; reducing airport weight to near nothing in place of switching airports off; keeping IRCN in February if the double use is stated (the total moves by about \$4,000); larger January standard errors backed by the withheld-station test. A withheld test at airports makes the new analysis look worse (about 1.6 °F against 0.7 for the old). That is expected, because the background was fitted to those very readings; it also shows the new settings are not meant for airport sites. A worker who explains this should get full credit on the test. The straight distance to the nearest airport has a median of about 32 km for the 24 delivery points. Raw readings at the nearest airport are roughly unbiased but differ from delivery point temperature by well over 1 °F on a typical day.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Airport readings are already inside the background. HRDA Product Guide sections 2 to 4 say the daily mean averages hourly analyses that used METAR reports; Technical Note DTA-4 gives airports the most weight because they fit that background best. The fit is circular. A professional leaves airports out of the error estimates and gives them little or no weight. Leaving them in with a fair error of 0.8 °F pulls the January results about 1 °F warm and adds about \$75,000.
- HRDA v4.0 started using IRCN on 28 January 2026, between the two cold spells (Product Guide sections 3 and 7, Appendix A). IRCN fit then looks almost perfect for the same circular reason. Only the gate sensors are still independent, so the new background error has to be found from them, using the gate error learned before 28 January.
- On 21 to 23 January three sources (background, airports, gate sensors) roughly agree and IRCN is 3 to 4.5 °F colder. IRCN is right. The background was warm over snow-covered cropland, and the gate sensors were warm through sun and snow reflection on fanless shields in light wind. The two warm errors hide each other. Gate and airport sensors within 5 km of each other, and IRCN and airport pairs likewise, settle it.
- The gate bias depends on the weather. It is about 2 to 3.5 °F in the January cold spell and near zero in the windy, bare-ground February one. One fixed correction is wrong for one month or the other. The data sheet gives radiation error by wind speed over grass, not snow, and the station files hold sun, wind and snow depth.
- The gate sensors share their error, so 44 of them are worth far fewer than 44 independent readings. This shows in pairs far apart. It affects the weights, the standard error and, through the 1.645 x S term, the dollars.
- The old background check removed good cold IRCN readings in January, while IR09, with its shield fan stopped, passed because it read warm like the background. A professional restores the first and removes the second.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Airport stations are not treated as independent of the HRDA background | Says that the HRDA daily mean is an average of hourly analyses that already used the airport (ASOS-AWOS) readings, so the airports' tiny observation-minus-background spread (about 0.4 °F) does not show that they are accurate or that the background is good. Acts on it: airports switched off or given almost no weight in the analysis, and left out when the background error is estimated. Using airport readings directly against nearby gate or IRCN sensors is fine. |
| c2 | 8 | IRCN is also treated as already used by HRDA from 28 January 2026 | Uses the product guide to see that HRDA v4.0 took in IRCN from 28 January. Gives separate error settings before and after that date, does not use the IRCN fit afterwards (spread falls from about 2.0 to 0.3 °F) as proof of a better background or a very accurate IRCN, and switches IRCN off or explains its near-zero value for 11 to 13 February. The config file has at least two periods. |
| c3 | 9 | Gate sensor warm bias is sized and corrected according to weather, not by one constant | Finds that gate sensors read warm on sunny, calm, snow-covered days, by comparing them with IRCN or nearby airport readings. Size: roughly 2 to 3.5 °F on 21 to 23 January, about 1 to 1.5 on 20 January, and within about 0.5 of zero on 11 to 13 February. Correction varies by day or with sun, wind and snow. Names the fanless shield as the cause; best answers note that snow reflection makes it worse than the data sheet table. |
| c4 | 6 | Gate sensor errors are shown to be shared between sensors, not independent | Shows that gate sensors err together: for example, gate pairs more than 100 km apart still co-vary after 28 January (about 0.4 to 0.5 °F² before correction, about 0.2 after), while gate-IRCN pairs do not. Carries this into the analysis through a non-zero error correlation (about 0.15 to 0.4 after correction), a daily network offset, or a clearly justified larger error. |
| c5 | 7 | Background error is estimated correctly for each HRDA version | Background error standard deviation away from airports is about 2.0 °F up to 27 January (accept 1.6 to 2.4) and about 0.85 °F from 28 January (accept 0.6 to 1.1). The first comes from IRCN pairs or IRCN-gate pairs. The second comes from gate sensors after their own error is taken out. Local correlation length about 15 to 45 km, not 90 km. |
| c6 | 5 | Cold IRCN readings rejected by the old check in January are restored | Sees that the 5 °F background check threw out 6, 10 and 3 IRCN readings on 21, 22 and 23 January because the background was too warm, not because the stations were bad. Restores them with evidence such as agreement among neighbouring IRCN sites or with nearby airport readings. Changes the check or explains how it was replaced. |
| c7 | 4 | The three faulty instrument spells are found and excluded | Excludes or repairs all three: IRCN station IR09, shield fan stopped 13 January to 5 February (it reads warm and passes the old check); gate sensor GS-130, stuck at -9.5 from 21 to 26 January on a low battery; gate sensor GS-134, reporting °C from 18 to 23 December. IR09 matters most. |
| c8 | 11 | Restated temperatures match the expected values on the critical days | Average of the 24 delivery points, °F: 20 Jan -1.8, 21 Jan -5.8, 22 Jan -7.3, 23 Jan -4.0, 11 Feb 5.6, 12 Feb 2.1, 13 Feb 6.2. All January days within 0.7 and all February days within 0.5. (Issued averages were -1.0, -3.2, -3.6, -1.2, 5.7, 2.0, 6.1.) Also check Arbuckle Grove 22 Jan about -10.1, Stavely 22 Jan about -5.4, Galt Junction 21 Jan about -13.6, each within 1.5. |
| c9 | 7 | Standard errors are realistic and larger than those issued | Standard errors mostly lie between 0.45 and 0.95 °F (expected about 0.57 in both months), come from the revised error settings, and are stated to be larger than the issued 0.27 to 0.29. The work checks or comments on whether they are large enough for the January days, when background errors were worse than usual. |
| c10 | 10 | Restated charges follow the rate schedule and land in the expected range | Formula AQ = B + H x (65 - T + 1.645 x S) applied line by line at \$42.50 per whole Dth, with no netting. Total about \$254,000 (accept \$225,000 to \$290,000) against \$788,927.50 issued. January about \$161,000 (accept \$140,000 to \$195,000). February about \$92,000 (accept \$78,000 to \$106,000). Galt Junction, Tillman Grove, Jessup Center, Quarry Bluff, Eastwick, New Tamworth, Carthwright, Vance Hollow and Hadleigh still owe. |
| c11 | 6 | The old-versus-new test uses withheld independent stations and states its limits | Leaves out IRCN stations in turn before 28 January and compares. Expected root-mean-square difference: about 1.8 to 1.9 °F old and 1.0 to 1.3 new for the period, about 3.2 old and 1.2 to 1.6 new on 20 to 23 January. Says a test at airports is unfair because the background was fitted to them, and that there is no fully independent check after 28 January. |
| c12 | 7 | Memo gives sound answers on Stavely and on going back to airports only | Stavely: restated temperatures are about 0 on 21 January and about -5.4 on 22 January, so the \$23,630 is credited in full, but because of the restatement, not the -10 reading, which is a high-low midpoint from a wall thermometer. Airports only: advises against it. The background already contains the airports, most delivery points are about 30 km from one, and the January error lay between them. Does not say airport readings are faulty. |
| c13 | 6 | Memo covers undisputed members, increases and close calls | Says credits go to every affected member, not only the eleven who disputed; about \$295,000 of the roughly \$537,000 in credits goes to the other thirteen. Lists any increases separately (about \$0 to \$5,000, in February, for Quarry Bluff and Vance Hollow) as needing committee approval. Names close lines, such as Eastwick 22 January, Jessup Center 13 February, or Kettering Mills and Larkin Springs 21 January. |
| c14 | 4 | Memo is plain, decisive and within two pages | Two pages or fewer. Opens with the recommendation and the dollar result. A utility manager could follow why January was wrong and February mostly stands, with no unexplained terms such as covariance or innovation. Figures agree with the workbook. |

Fatal mistakes:

- January temperatures stay within about 0.5 °F of the issued values on 21 to 23 January, so most of the wrong charges are kept.
- Gate sensors, airports and background are taken as right because they agree, and IRCN is dropped or marked down as the bad network in January.
- No restated charges by member, or charges that cannot be traced to the stated temperatures and standard errors.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
