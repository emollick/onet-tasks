# Report how two housing buildings really perform

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Architects, Except Landscape and Naval](../README.md) › demanding assignment for O\*NET task 19594

> **O\*NET task:** Gather information related to projects' environmental sustainability or operational efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Assemble the true energy, carbon, cost and comfort record of two finished apartment buildings so a committee can vote on heating for the next one. |
|:---|:---|
| Employer (invented) | Humboldt Grand Housing (nonprofit affordable housing developer and owner), Chicago, IL |
| To hand over | PDF committee report of up to six pages and an Excel workbook of the working |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 46) |
| Left for a person after the AI | **25 minutes**, so 99% of a person's time is saved (three judges: nothing, 25 minutes, 26 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct message: Doris Sandoval to Zachary Wheeler**  
> Humboldt Grand Housing, Design & Construction  
> Tuesday, November 17, 2026
>
> **Doris Sandoval** 8:41 AM  
> Zach, morning. Need you on something for the Dec 3 committee, sorry, it's a big one
>
> **Doris Sandoval** 8:42 AM  
> Andrew Bowman wants to move that Pulaski goes back to central gas because of how Sacramento is running. His email to me is in the folder, it's the first file. We start Pulaski design in January so whatever they vote is what we draw
>
> **Doris Sandoval** 8:44 AM  
> I want the real record on both finished buildings in one place. For Sacramento and Augusta: how much energy each one uses in a typical year, against what our engineers told us it would use, and against each other. Then why. Carbon and running cost too, and who ends up paying, us or residents
>
> **Doris Sandoval** 8:45 AM  
> Also what residents are telling us, as far as it has to do with the building itself
>
> **Doris Sandoval** 8:51 AM  
> Two things from you:
> 1. Report to the committee, PDF, 6 pages max including charts. Andrew is a retired banker, Melissa will read every number, the rest will read page one. Say straight out whether the record supports his motion and what Pulaski should take from these two buildings. If we don't know something, say we don't know
> 2. Excel workbook with the working behind it, so Melissa can follow any number in the report back to where it came from
>
> **Doris Sandoval** 8:53 AM  
> Folder has the ComEd and gas data, Homer's logger export, weather, the Tessera model report and commissioning report, the change log from construction, service log, survey, and the old Augusta design summary. Yasmin's property sheet has areas and who lives there
>
> **Doris Sandoval** 8:54 AM  
> That's everything we've got. Nicholas at Tessera is out until after Thanksgiving and I don't want to pay for new modeling, so work from what's there
>
> **Doris Sandoval** 9:02 AM  
> Need it by end of day Tuesday the 24th so I can read it before the holiday. I'm in closings most of the week, so make the calls you need to make and tell me what you assumed. Thanks, walking into another one now

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Fwd\_Sacramento\_kWh\_last\_12\_months.eml](inputs/01_Fwd_Sacramento_kWh_last_12_months.eml) · email, 2 KB
- [02\_Sacramento\_energy\_model\_report\_rev2.pdf](inputs/02_Sacramento_energy_model_report_rev2.pdf) · PDF, 11 KB
- [03\_ComEd\_Sacramento\_HOUSE\_hourly.csv](inputs/03_ComEd_Sacramento_HOUSE_hourly.csv) · CSV table, 498 KB
- [04\_Sacramento\_submeter\_logger\_hourly.csv](inputs/04_Sacramento_submeter_logger_hourly.csv) · CSV table, 760 KB
- [05\_Utility\_data\_Augusta\_and\_Sacramento.xlsx](inputs/05_Utility_data_Augusta_and_Sacramento.xlsx) · Excel workbook, 22 KB
- [06\_Weather\_daily\_mean\_actual\_and\_typical.csv](inputs/06_Weather_daily_mean_actual_and_typical.csv) · CSV table, 33 KB
- [07\_Property\_data\_sheet.xlsx](inputs/07_Property_data_sheet.xlsx) · Excel workbook, 11 KB
- [08\_Sacramento\_final\_commissioning\_report.docx](inputs/08_Sacramento_final_commissioning_report.docx) · Word document, 38 KB
- [09\_Sacramento\_construction\_change\_log.xlsx](inputs/09_Sacramento_construction_change_log.xlsx) · Excel workbook, 8 KB
- [10\_Service\_log\_both\_buildings.csv](inputs/10_Service_log_both_buildings.csv) · CSV table, 4 KB
- [11\_Resident\_comfort\_survey\_2026.xlsx](inputs/11_Resident_comfort_survey_2026.xlsx) · Excel workbook, 9 KB
- [12\_Augusta\_Court\_design\_energy\_summary\_2018.pdf](inputs/12_Augusta_Court_design_energy_summary_2018.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Sacramento\_Augusta\_energy\_report.pdf](output/Sacramento_Augusta_energy_report.pdf) · PDF, 417 KB
- [Sacramento\_Augusta\_energy\_workbook.xlsx](output/Sacramento_Augusta_energy_workbook.xlsx) · Excel workbook, 1.2 MB

Sacramento\_Augusta\_energy\_report.pdf (the first 2 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Sacramento_Augusta_energy_report.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Sacramento_Augusta_energy_report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Doris, I've put together the committee report (PDF, 6 pages) and the Excel workbook behind it. The record does not support Andrew's motion.
>
> **Please do this first.** Ask Homer to look at the hot water panel (P-1) at Sacramento now. The plant was switched to its backup electric elements on October 21, 2025. The part was replaced December 9, but the log never says the switch was put back, and the meters say it wasn't. That has cost us about \$18,000 through October. If he returns it to AUTO, daily hot water use should fall from about 620 kWh to under 300. If it doesn't, our explanation is wrong or the repair didn't hold, and the report needs to change before December 3.
>
> | Typical year | Augusta | Sacramento now | Sacramento, hot water corrected |
> |---|---|---|---|
> | Energy used, kBtu/sf | 49.8 | 37.9 | 29.8 |
> | Over its design | 23% | 61% | 26% |
> | Carbon, kg/sf | 3.75 | 3.98 | 2.98 |
> | Cost per apartment, total | \$972 | \$1,473 | \$1,158 |
> | Part HGH pays | \$542 | \$578 | \$262 |
>
> **Expect these points to come up:**
> - **Andrew is partly right.** On Tessera's own basis, Sacramento is 81% over design, worse than his 65%. Gas would also be cheaper to run than working heat pumps, by my estimate \$3,000 to \$7,000 a year. It would emit more carbon and move heating bills from residents to us.
> - **His committee is in the change log.** The sunshades were deleted in 2022 with "Appearance reviewed with D&C Committee." The report says only that appearance was reviewed. You may want to tell him before the meeting.
> - **Don't circulate the raw survey file.** Residents were promised that answers wouldn't be reported by apartment. I show groups only, and the smallest is five households above the garage.
>
> **What I assumed:**
> - I doubled the logger's hot water readings because its sensor setting is wrong. The ComEd meter confirms this.
> - I left out the child care center, car charging and Augusta's wireless cabinet.
> - No winter was metered with Sacramento full and the hot water heat pumps running, so the "corrected" column is a projection.
>
> **What we don't know:** construction costs for either system, the actual efficiency of the apartment heat pumps, and the cause of about 8% of Sacramento's use.
>
> The report recommends designing Pulaski all-electric with seven conditions, and includes motion wording you can use. For Melissa, the "Report figures" sheet lists the report's numbers by page, with links to the working.
>
> Files are in /work/output:
> - Sacramento_Augusta_energy_report.pdf
> - Sacramento_Augusta_energy_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers the motion plainly, finds the real cause of the jump and shows its working. The weak spots, Augusta's likely cause and the gas break-even price, are hedged or minor, and neither changes the recommendation.
- **25 minutes** (counts). The main finding, figures and recommendation hold up and answer the request. Two statements bearing directly on the gas vote are misleading, and a skeptical chair could use them to discredit the report, so fix them first.
  - Rewrite the explanation of Augusta's extra heating gas: say the cause is unknown, since the overheated apartments also face north and gas use was already high before the change. (15 minutes)
  - Correct the gas price at which savings end: about \$1.46 a therm at design efficiency, but only about \$1.17 if gas heating performs as at Augusta. (10 minutes)
- **26 minutes**. The main findings, figures and recommendation hold up and answer the request. But three statements a sceptical committee will rely on are wrong or one-sided, and should be corrected in the text before it is circulated.
  - Rewrite the explanation of Augusta's extra heating gas: the overheated apartments face north too, and gas use was equally high before the heating loop was raised, so call the cause unknown. (12 minutes)
  - Beside the \$1.46 gas price where savings end, add that it falls to about \$1.17 if gas heating performs as it does at Augusta. (7 minutes)
  - Say that the second hot water heat pump was also malfunctioning, with no repair recorded, and tell Homer to check both before resetting the switch. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report blames Augusta's 54% extra heating gas on loops that warm one side and overheat the other. The overheated apartments first logged face north, like the cold one, and gas use per degree of cold was equally high before the loop was raised. The cause is unknown. *(reasoning or advice)*
2. The report says gas stops being cheaper at about \$1.46 a therm. That holds only if gas heating runs at design efficiency. If it performs like Augusta's, the saving ends at about \$1.17, only 15% above today's \$1.02. *(fact or figure)*
3. The report says one hot water heat pump failed. The service log shows the second was also malfunctioning that day, with no repair recorded for it. The committee and whoever resets the switch should be told. *(missing)*

Slips that would do no harm:

1. The cover message says the cause of about 8% of Sacramento's use is unknown. The 8% is a share of expected use; it is about 6% of what the building uses now. The report words it correctly. *(wording)*
2. The workbook index claims to list every number in the report but omits several on page 2, including 18.0 net, 25.0 and the 47,800 sq ft floor area. The numbers are correct but cannot be looked up there. *(missing)*
3. A workbook note says boilers are Augusta's only gas users besides hot water. The corridor fresh-air unit also burns gas. The comparison with design still holds because the design figure includes it. *(fact or figure)*

The verdict: The report answers the motion clearly, finds the hot water fault behind Sacramento's jump, and its main energy, carbon and cost figures hold up. It misexplains Augusta's excess gas use, overstates gas's price cushion, and omits trouble with the second hot water heat pump.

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
| What it does best | It traces Sacramento's jump to the hot water plant left on backup elements, proves it from the meters, and gives a simple test before the vote. | It traces Sacramento's jump to the hot water switch, corrects the half-reading logger, and answers the motion plainly on page one. | It traces Sacramento's jump to hot water left on backup elements, catches the logger reading half, and gives a simple test before the vote. |
| What holds it back | It names Augusta's heating loops as the likely cause of excess gas on thin evidence, and gives only the gas break-even price that favours gas. | It names Augusta's heating loop as the likely cause of excess gas, which the record does not support, and overstates gas's price cushion. | It leans on an unproven loop explanation for Augusta's extra gas and gives only the favorable gas break-even price, about \$1.46 rather than \$1.17. |
| Why this grade | It answers the motion plainly on page one, finds the real fault and the misreading logger, compares the buildings fairly and admits unknowns. The errors are side points, partly hedged, and don't change the advice. | It finds the real fault, compares both buildings fairly, admits gas is cheaper to run, and gives usable conditions for Pulaski. The Augusta cause, gas break-even and second heat pump need correcting, but the answer stands. | It answers the motion plainly on page one, finds the real fault, concedes where gas wins, and backs figures with a traceable workbook. The errors are in secondary points, partly hedged, and don't change the advice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt Sacramento daily use from the ComEd, logger and solar files: house use less the other four channels runs at about 2x raw CH1, so doubling the hot water channel is right. Peak after the switch is 60 kW.
- Refitted hot water use: now 227.8 MWh/yr, which matches. An alternative full-occupancy-only fit gives 91.3 MWh on heat pumps against the report's 91.0, so it holds.
- Checked the energy, carbon, cost and source-energy figures against the inputs and formulas: 49.8, 37.9, 29.8, 3.75, 3.98, 2.98, \$972, \$1,473 and \$1,158 all hold.
- Walked the 35.8 to 21.7 bridge and the 69% hot water share of the year-on-year rise: correct.
- Checked the gap table against Tessera runs S1, S5 and S7: 46.8, 16.5, 3.5 and 37.3 MWh are correct.
- Checked the winter test: the March to September 2025 fit predicts November to March within 0.6%. Correct.
- Checked the Augusta gas fit, including merging the two estimated reads: 14,780 therms, heating +54%. Correct. Then compared the bills before and after the December 2024 loop raise: no change in gas per degree-day.
- Recomputed all survey group averages, counts and response rates: all match.
- Checked the gas what-if sheet: arithmetic is right, but the printed break-even gas price covers only the better of the two gas cases.
- Checked dates, dollar amounts and quotes against the service log, change log and commissioning report: they match, except that HPWH-1's fault is left out.
- Viewed all six report pages: charts and tables are legible and agree with the text. The report is within the 6-page limit.
- Scanned the workbook for error cells and index links: no errors, and the links point to the right cells.

Inspector 2:

- Recalculated the whole workbook in LibreOffice: no cell differs from the stored values, and there are no error cells
- Compared all 18,264 hourly rows, 761 daily solar and weather values, and the monthly kWh columns with inputs/: no transcription errors
- Reran the monthly and daily hot water, house meter and logger totals: hot water averages 233 kWh/day before the switch and 638 after, and doubling CH1 reconciles to the ComEd meter within about 1%
- Checked the typical-year fits (apartments, hot water, ventilation, Augusta gas and electricity): 49.8, 37.9 and 29.8 kBtu/sf hold, and the steps from 35.8 to 21.7 hold
- Checked carbon, source energy, running cost and who-pays tables against the rates in file 05: all agree
- Recomputed the survey group averages and counts (5, 38, 21 and 22 answers; 19 of 21 low summer scores): all match
- Checked the gas comparison: totals are right, but the stated break-even gas price fits only one of the two gas cases
- Checked the Augusta overheating explanation against unit exposures in file 07 and the design summary: it does not hold
- Checked service log quotations and dates: correct, except that the trouble with the second hot water heat pump is left out of the report
- Checked the report index against the report: links work, but a few printed numbers are missing
- Looked at all six report pages: within the 6-page limit, charts readable and matching the tables

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BASIS. Residential gross conditioned area: Sacramento 57,600 sf, Augusta 44,000 sf. Typical year is the TMY3 series in file 06. 3.412 kBtu/kWh, 100 kBtu/therm. LAST 12 MONTHS, SACRAMENTO (Nov 2025 to Oct 2026): house delivered 348,798 kWh; received 4,273; solar 88,300; true house load 432,825. Less child care 75,604 and EV 12,185 (logger, gaps filled at average), plus apartments 319,824 = 664,860 kWh = 39.4 kBtu/sf. MODEL: 398,500 kWh before solar = 23.6 kBtu/sf on 57,600 sf (28.4 on 47,800; 21.7 after solar). HOT WATER: channel 1 doubled. Fitting daily use to temperature for Feb 3 to Oct 20, 2025 gives 91,200 kWh in a typical year; from Oct 21, 2025 on gives 227,700. Excess 136,500 kWh a year, ratio 2.5, which is what losing a heat pump with efficiency of about 2.5 looks like. Excess from Oct 21, 2025 to Oct 31, 2026 is about 140,000 kWh, \$18,000. House load averaged 739 kWh/day in the 30 days before and 1,167 in the 30 days after, while channel 1 rose only from 116 to 319. OTHER SACRAMENTO LOADS, TYPICAL YEAR: apartments 297,900 (296,700 to 300,000 for any usual balance point; heating share about 60,000 to 92,000 and cooling 39,000 to 60,000, because the split depends on the method; the total does not); ventilation and corridors 66,200; common 44,600. TOTALS: repaired 499,800 kWh = 29.6 kBtu/sf (+25%); as running 636,400 = 37.7 (+60%). Weather adds about 28,500 kWh to the last 12 months. GAP AS RUNNING, about 238,000 kWh: hot water fault 137,000; 36 extra residents 46,800; shading and glass 16,500; unexplained about 38,000. The model adjusted for residents and as-built glass is 461,800, so a repaired building is about 8% over that. The garage ceiling defect might explain about 3,500 kWh of the rest (run S7); this is an indication only. AUGUSTA, TYPICAL YEAR: apartments 123,000 kWh; house less carrier 85,500 kWh; gas 14,800 therms (14,700 to 14,800 across usual balance points; the two estimated gas reads must be joined with the next actual read). 49.8 kBtu/sf against design 40.4 (+23%). Last 12 months, actual weather: 52.1. COMPARISON (Augusta / Sacramento now / Sacramento repaired, before solar): site 49.8 / 37.7 / 29.6 kBtu/sf; source 80.6 / 105.5 / 82.9 kBtu/sf; carbon 3.76 / 4.60 / 3.61 kg/sf; carbon per resident 2.71 / 1.98 / 1.55 t; site energy per resident 35.9 / 16.2 / 12.7 million Btu. With solar credited, Sacramento carbon is 3.96 now and 2.97 repaired. COST PER APARTMENT (same order): owner \$542 / \$774 / \$462 before solar (Sacramento after solar at the house rate \$572 / \$260); residents \$431 / \$894 / \$894; total \$973 / \$1,667 / \$1,355. Total per resident \$765 / \$697 / \$566. SURVEY: 43 Sacramento and 31 Augusta responses. Over the garage, winter 1.6 (5 answers) against 4.1 for the rest. West and southwest stacks 11 to 14, summer 1.7 (15 answers); south stacks 09 and 10, 2.3 (6); others 3.9. Augusta winter average 3.0, with comments about open windows. RECOMMENDATION: the record does not support the gas motion. Restore the hot water plant to AUTO, then confirm on the meter within days. ALTERNATIVES: 47,800 sf may be used on both sides. Degree-day or change-point methods, or scaling of clean months, are all acceptable inside the ranges given. Solar may be credited if this is done on both sides. A worker may advise deferring the vote until the reset is confirmed, if the report still says the record does not support the motion. Mention that the grid serving Illinois is expected to get cleaner (state law targets carbon-free power by 2045) is a bonus, not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hot water plant left on electric elements. Service log (file 10): set to ELEC on 10/21/2025, work order closed 12/09/2025 after a run in HAND, later checks record only water temperature. Commissioning report (file 08): ELEC stays until moved by hand and has no alarm. Logger and ComEd data (files 03, 04) show the high use never stopped. A professional trusts the meter over the closed work order.
- Logger channel 1 reads half. File 04 header has CT=200:5; file 08 lists 400:5 installed and says no load check was made. True house load (delivered less received plus solar) less the sum of channels leaves a remainder almost exactly equal to channel 1. Using the logger as given makes hot water look better than modeled and halves the fault.
- The 35.8 against 21.7 comparison mixes bases in both directions. The 21.7 is net of solar on 47,800 sf and leaves out the ground floor and EV charging; the 35.8 is delivered power only, on 63,800 sf, including child care and EV charging. Corrected, the gap is still about 60%, so the correction does not clear the building.
- No 12-month window is clean. Lease-up ran to February 2025 and the fault began in October 2025. A professional builds a typical year from parts: hot water from February to October 2025, apartments and other loads from all full-occupancy months, each adjusted to typical weather.
- The shading deletion (VE-14) and the window substitution (SR-07) sit among about 30 log entries, each with a harmless remark. Together they explain west and south overheating. The committee itself saw VE-14, which calls for tact.
- Augusta is assumed to be fine because nobody checked. Its own 2018 design figure, less the rooftop carrier load, shows about the same miss as a repaired Sacramento. It also overheats in winter, with residents opening windows.
- The comparison between buildings changes with the measure. Sacramento houses families at higher density; Augusta is studios and one-bedrooms. Per square foot the two are close in carbon and source energy; per resident Sacramento is far better.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds the Sacramento hot water plant still running on electric elements, though the repair was closed. | States that the central hot water plant was switched to electric elements (panel P-1 set to ELEC) on October 21, 2025, that the December 9, 2025 work order replaced the part but never records a return to AUTO, and that the meter data show the high use continuing through October 2026. Says it needs to be checked and reset to AUTO now, not left for the December 3 meeting. |
| c2 | 8 | Puts the right size on the hot water fault after correcting the logger's half-size reading. | Excess is about 137,000 kWh per year (accept 122,000 to 152,000), about \$17,500 a year at \$0.128 (accept \$15,500 to \$19,500). Shows that logger channel 1 reads half the true load: the logger is set for a 200:5 current transformer, the commissioning report lists 400:5, and the ComEd house meter confirms it (house load rises about 400+ kWh/day when channel 1 rises only about 200). |
| c3 | 8 | Compares Sacramento with its model on the same scope, same area and same treatment of solar. | Does all four: (1) adds back solar used on site (generation less exports, about 84,000 kWh in the last 12 months) or else treats solar the same on both sides; (2) removes the child care tenant (about 75,600 kWh); (3) removes EV charging (about 12,200 kWh); (4) uses one floor area for both sides. On 57,600 sf the model is 23.6 kBtu/sf; on 47,800 sf it is 28.4. Last 12 months, actual weather: about 665,000 kWh, 39.4 kBtu/sf on 57,600 sf (accept 37.5 to 41). |
| c4 | 8 | Estimates Sacramento's typical-year use both as it runs now and with hot water restored. | Adjusted to the typical weather year at full occupancy. As running now: about 636,000 kWh, 37.7 kBtu/sf, about 60% over the model (accept 36 to 39.5). With the hot water plant back on heat pumps: about 500,000 kWh, 29.6 kBtu/sf, about 25% over (accept 28.3 to 31 and 20% to 31%). All on 57,600 sf; equivalent values on 47,800 sf are 45.4 and 35.7. The method can be followed in the workbook. |
| c5 | 7 | Tests and rejects the claim that the heat pumps cannot carry a Chicago winter. | Says the claim is not supported and gives at least two pieces of evidence, such as: the excess is on the house meter, not apartment meters; it is as large in July as in winter (hot water about 200 kWh/day in July 2025, about 567 in July 2026; half those values if the logger is uncorrected); apartment heat pumps have no strip heat; apartment heating use is not far above the model's 62,400 kWh (fits usually give 60,000 to 92,000, depending on the method); service notes show units holding 70 F on the coldest days. Also notes that the jump only coincided with the heating season. |
| c6 | 7 | Explains the gap that remains after the hot water fault and labels what is unexplained. | Of the roughly 101,000 kWh gap left after the fault: about 47,000 kWh from more residents (134 against 98 assumed, using model run S1 at 13,000 kWh per ten residents), about 16,500 kWh from lost shading and clearer glass, and about 38,000 kWh (accept 25,000 to 50,000) openly called unexplained. Amounts taken from the sensitivity table are called estimates. |
| c7 | 6 | Links west and south overheating to two separate construction changes and the interaction between them. | Connects VE-14 (sunshades and fins deleted) and SR-07 (window solar heat gain 0.27 to 0.40) with low summer scores on the west and south sides (about 1.7 of 5 in west and southwest stacks and 2.3 on the south, against about 3.9 elsewhere). Uses the combined run S5 (+19,600 kWh cooling, +16,500 net), not the sum of S3 and S4, and notes that the model was never rerun. |
| c8 | 5 | Traces the cold second-floor apartments to garage ceiling insulation, not to the heat pumps. | Second-floor apartments over the north end of the garage score about 1.6 of 5 for winter comfort against about 4.1 elsewhere. Links this to the commissioning infrared finding CX-17 (batts hanging clear of the deck, gaps at the sprinkler main), still open with no record of correction. Reported as a group; the survey promised not to report answers by apartment. |
| c9 | 8 | Holds Augusta to the same test and finds that it also misses its design figure. | Augusta in a typical year is about 49.8 kBtu/sf (accept 48 to 51.5) against a design figure of 40.4, about 23% over (accept 18% to 28%). Carrier electricity of 30,660 kWh a year is taken out. Gas is about 14,800 therms (accept 14,300 to 15,300). Points out that Augusta misses its design by about as much as a repaired Sacramento does (about 25%). |
| c10 | 8 | Compares the buildings on several measures and says plainly that the answer depends on the measure. | Gives site energy and carbon, plus per-resident or source energy figures, for Augusta and both Sacramento states. Carbon per sf: Augusta about 3.75 kg, Sacramento now 4.6, repaired 3.6, before solar. Per resident: about 2.7, 2.0 and 1.55 tonnes. Says that Sacramento now emits more per sf than the gas building, and repaired is only slightly lower per sf but far lower per resident. Accept values within 6%. If solar is credited, this is stated. |
| c11 | 6 | Shows running cost split between owner and residents and what that means for rents. | Augusta about \$973 per apartment a year: owner \$542, residents \$431. Sacramento repaired about \$1,355: owner \$462 before solar credit (about \$260 after), residents \$894. Accept within 8%. Sacramento now adds about \$310 per apartment to the owner's cost. Says residents pay for heat at Sacramento (about \$180 to \$275 a year) and that under tax-credit rent rules a resident-paid utility comes out of the rent HGH may charge, through the utility allowance. |
| c12 | 8 | Gives a clear answer on the motion without claiming more than two buildings can prove. | Says the record does not support the motion. Also concedes that the 65% figure is about the right size (the like-for-like gap is about 60%) though the cause is wrong, that all-electric is not shown to be cheaper per apartment, and that two buildings differing in age, enclosure, apartment size and residents cannot isolate the effect of fuel. |
| c13 | 6 | Gives Pulaski specific lessons drawn from this record, not general green building advice. | At least five, each tied to a finding: alarm or time-out on backup water heating elements; hot water metering checked against the utility meter; shading and glass solar gain protected from cost cutting, with the model rerun after changes; inspection of insulation over the garage before it is covered; hot water and energy targets based on real household size (about 1.37 residents per bedroom, or about 164 people at Pulaski); separate meters for commercial tenant and EV; early decision on who pays for heat; targets stated with area and solar basis. |
| c14 | 5 | Page one and the charts let a non-technical committee member grasp the answer quickly. | Page one gives the answer on the motion, the one number to use for each building, and the hot water fault, in plain words. Charts include one that shows how the gap builds up by cause and one that shows the October 2025 step. Both are labelled with units and readable at printed size. Report is six pages or fewer, with no term left unexplained. |

Fatal mistakes:

- Tells the committee that Sacramento's apartment heat pumps failed in winter or ran on strip heat, and supports the gas motion on that ground.
- Presents Sacramento as performing close to its design with no real problem, so that the running hot water fault is not reported.
- No workbook, or a workbook whose figures contradict the report on the main results.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
