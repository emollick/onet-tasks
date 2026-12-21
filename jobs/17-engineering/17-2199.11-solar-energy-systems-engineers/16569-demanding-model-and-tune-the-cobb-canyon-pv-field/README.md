# Model and tune the Cobb Canyon PV field

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Solar Energy Systems Engineers](../README.md) › demanding assignment for O\*NET task 16569

> **O\*NET task:** Perform computer simulation of solar photovoltaic (PV) generation system performance or energy production to optimize efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Simulate a water district's solar field, explain why it produces less than promised, and choose the tracker settings, washes and repairs that recover the most value. |
|:---|:---|
| Employer (invented) | Loma Seca Water District, San Diego, CA |
| To hand over | Word memo (three pages at most), Excel results workbook and model code |
| Time a person needs from scratch | **60 hours** (three estimates: 56, 60, 70) |
| Left for a person after the AI | **60 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 60 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams chat: Cobb Canyon PV**  
> Loma Seca Water District, San Diego  
> Thursday, February 12, 2026
>
> **Emily Kealoha** 8:41 AM  
> Morning Hiroshi! Hope the knee is healing up. I have one for you that I've been wanting to do properly for years.
>
> **Emily Kealoha** 8:43 AM  
> The Cobb Canyon field made 1,818 MWh last year. The board was told 2,016. Jeffrey gets asked about it every budget season and we've never had a good answer. Could you build an hourly (or finer) simulation of the field that reproduces what each inverter did in 2025, and use it to show where the missing energy went?
>
> **Emily Kealoha** 8:46 AM  
> Then run it on the typical year and find the setup that gets us the most value from what we already own: tracker settings for each zone, whether and when to wash, and which items on Palomar's price list to buy. Palomar's annual report has its own suggestions, so please tell us yes or no on each of those.
>
> **Joseph OBrien** 8:52 AM  
> Hi Hiroshi! There's \$8,800 for outside services on this in 2026. My sheet has the energy values and how we compare options. I also need one generation number and its dollar value for a typical year under your plan. It goes in the FY 2026-27 budget book.
>
> **Dennis Hawkins** 8:58 AM  
> Please give me wash dates I can actually book. Site access dates are in the O&M workbook.
>
> **Emily Kealoha** 9:04 AM  
> What I'd love back by Friday the 27th:
> 1. A memo to Jeffrey Williams, Word, three pages at most. He's sharp but not a solar person, and he'll take it to the board's energy committee.
> 2. An Excel workbook with the results: 2025 modeled against measured, the loss breakdown, the options you ran, and the wash dates. Please include one tab with the tracker settings exactly as Adam Riley should key them in on March 2.
> 3. The model code, so we can rerun it next year.
>
> **Emily Kealoha** 9:05 AM  
> Everything we have is in the folder. Nobody has more than that, so if you need to assume something, just say what you assumed. Thank you so much, I'm really looking forward to this one!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OM\_log\_and\_2026\_prices.xlsx](inputs/OM_log_and_2026_prices.xlsx) · Excel workbook, 13 KB
- [Palomar\_2025\_annual\_performance\_report.docx](inputs/Palomar_2025_annual_performance_report.docx) · Word document, 72 KB
- [TC-400\_configuration\_guide\_section6.pdf](inputs/TC-400_configuration_guide_section6.pdf) · PDF, 4 KB
- [asbuilt\_survey\_tracker\_rows\_2020-10.csv](inputs/asbuilt_survey_tracker_rows_2020-10.csv) · CSV table, 5 KB
- [energy\_yield\_report\_CM-19-0388.pdf](inputs/energy_yield_report_CM-19-0388.pdf) · PDF, 6 KB
- [finance\_PV\_meter\_and\_values.xlsx](inputs/finance_PV_meter_and_values.xlsx) · Excel workbook, 10 KB
- [interconnection\_agreement\_exhibit\_C.pdf](inputs/interconnection_agreement_exhibit_C.pdf) · PDF, 3 KB
- [module\_and\_inverter\_datasheets.pdf](inputs/module_and_inverter_datasheets.pdf) · PDF, 5 KB
- [pv\_historian\_2025\_15min.csv](inputs/pv_historian_2025_15min.csv) · CSV table, 1.3 MB
- [rain\_gauge\_CCTP\_daily\_2016-2025.csv](inputs/rain_gauge_CCTP_daily_2016-2025.csv) · CSV table, 57 KB
- [tracker\_controller\_export\_2026-02-06.json](inputs/tracker_controller_export_2026-02-06.json) · JSON data, 2 KB
- [typical\_year\_weather\_hourly.csv](inputs/typical_year_weather_hourly.csv) · CSV table, 295 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cobb\_Canyon\_memo\_to\_J\_Williams.docx](output/Cobb_Canyon_memo_to_J_Williams.docx) · Word document, 98 KB
- [Cobb\_Canyon\_results.xlsx](output/Cobb_Canyon_results.xlsx) · Excel workbook, 103 KB
- [model\_code/1\_calibrate.py](output/model_code/1_calibrate.py) · Python code, 5 KB
- [model\_code/2\_year\_2025.py](output/model_code/2_year_2025.py) · Python code, 6 KB
- [model\_code/3\_typical\_year.py](output/model_code/3_typical_year.py) · Python code, 14 KB
- [model\_code/4\_build\_workbook.py](output/model_code/4_build_workbook.py) · Python code, 29 KB
- [model\_code/cobb\_pv.py](output/model_code/cobb_pv.py) · Python code, 13 KB
- [model\_code/fitted\_parameters.json](output/model_code/fitted_parameters.json) · JSON data, 1 KB
- [model\_code/modeled\_vs\_measured\_2025\_15min.csv](output/model_code/modeled_vs_measured_2025_15min.csv) · CSV table, 1.4 MB
- [model\_code/README.md](output/model_code/README.md) · text, 2 KB
- [model\_code/requirements.txt](output/model_code/requirements.txt) · text, 1 KB

Cobb\_Canyon\_memo\_to\_J\_Williams.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cobb_Canyon_memo_to_J_Williams.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Cobb_Canyon_memo_to_J_Williams.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Emily, I've finished the memo to Jeffrey (three pages), the results workbook and the model code. The model matches every inverter within 0.5% in every month of 2025, and the meter within 0.1% for the year.
>
> **Why 2,016 became 1,818**
>
> | Cause | MWh |
> |---|---|
> | Rows built closer than designed and stepping downhill, with trackers still set for wide, level rows | −133 |
> | Panel aging | −45 |
> | Dust beyond the 2% the 2019 report allowed | −33 |
> | Utility cap on each inverter (118.75 kW) | −30 |
> | INV-2 outage, plus a dead string on INV-4 since June 17 | −11 |
> | Not explained | −2 |
> | Cooler panels, a sunnier year and small method differences | +56 |
>
> **The plan costs \$8,550 and returns about \$26,300 in a typical year:**
> - **Tracker settings:** new settings in all three zones, free.
> - **Purchases:** the terrain option for Zones B and C, and the INV-4 string repair.
> - **Wash:** one wash on Tuesday, August 18, booked by July 21. That is just after the hydrant closure ends.
>
> **For Joseph:** the budget figure is **1,913 MWh and \$288,900**.
>
> **Palomar's suggestions:**
> - **Backtracking off:** no. It would lose 34 MWh a year.
> - **Unity power factor:** no. It would breach the interconnection agreement.
> - **Drop the wash:** no.
> - **Terrain option:** yes for Zones B and C, no for Zone A.
>
> **Before March 2**
> - **Licenses:** the B and C settings only work once those licenses are live. If they aren't, Adam should use Table 2 on the settings tab.
> - **INV-4:** please ask Adam whether he disconnected a string on June 17. The log says the unit was off from 8:20 to 10:15. The inverter data shows it running, then losing one string at 10:15. The fault needs finding before anyone reconnects it.
>
> **For Jeffrey to decide by June 5:** a second wash needs \$1,650 beyond the budget and nets about \$960. I recommend it, but the plan works without it.
>
> **Main assumptions**
> - Rain of 0.20 inches or more in a day cleans the panels.
> - Dust keeps building at the 2025 rate in longer dry spells. If it levels off after 120 days, the wash still earns \$5,400.
> - The tracker gain is modeled, not yet measured. The settings tab lists the angles Adam should see on March 3.
> - The budget figure assumes the full plan runs all year, with panels in today's condition.
>
> The rest are on the Assumptions tab. The memo says "From: Hiroshi", so please add a surname and title. The README explains what to change for next year's rerun.
>
> Files are in output/:
> - Cobb_Canyon_memo_to_J_Williams.docx
> - Cobb_Canyon_results.xlsx
> - model_code/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The model reruns cleanly, matches the meter closely, and gives sound settings, wash dates, purchases and a budget figure. The known slips change no decision; the rerun gap is a small code fix for next year.
- **Nothing** (the middle answer). The memo, tracker settings, wash dates and budget figure answer everything asked and fit the source records. The known slips change no decision, and the rerun gap is a small code fix that can wait until next year.
- **Nothing**. The budget figure, tracker settings, wash dates and yes/no answers fit the records, and the 2025 model reran to the same results. The known slips change no decision, and the rerun gap affects one supporting tab next year.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**
  - Replace the fixed 2025 rain year, dust tab dates and file names in the scripts with one year setting, add it to the rerun instructions, and test with made-up 2026 data. (40 minutes)
  - Merge the spacing and slope rows into one 133 MWh loss in the code and workbook, correct the 'a little' note and source text, and check the total still matches. (20 minutes)
- **60 minutes** (counts)
  - Set the year once so the rain record and dust tab both follow it, add this to the rerun instructions, and prove it with a trial run on stand-in 2026 data. (40 minutes)
  - Merge the spacing and slope rows into one 133 MWh loss in the script and workbook, correct the note about step order, and check the totals still add up. (20 minutes)
- **65 minutes**
  - Replace the 2025 dates and file names fixed in the scripts with one year setting, add it to the rerun instructions, and test the whole sequence on made-up 2026 data. (45 minutes)
  - Merge the spacing and slope rows into one 133 MWh loss in the workbook and the scripts that build it, correct the note about order, and check the totals. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The instructions for rerunning the model next year are incomplete. Followed with 2026 data, the dust tab comes out blank, and correcting its dates crashes the last script, because the 2025 rain year is fixed in the code and never mentioned. *(does not work)*
2. The loss breakdown tab says the order of steps changes single figures only 'a little'. In fact it flips the ground slope from a 42 MWh gain to an 86 MWh loss. Spacing and slope should be shown as one combined 133 MWh loss. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says turning off the trackers' shade-avoiding move would lose 34 MWh, measured against today's poor settings. Nearby rows are measured against the recommended plan, where the loss is about 135 MWh and \$24,700. The change of basis is not stated; 'No' still holds. *(reasoning or advice)*
2. The memo says only a second wash would recover more energy at a profit. By its own figures, the Zone A license costs \$2,600 once and earns about \$650 a year, so it also pays back, in about four years. *(wording)*

The verdict: The model closely matches 2025 output, and the plan, budget figure, tracker settings and wash dates are sound and bookable. The weak points are rerun instructions that fail for next year and a loss table that misleads on the effect of ground slope.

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
| What it does best | It matches every inverter within 0.5% each month, then turns that model into exact tracker settings, a bookable wash date and a budget figure. | A physics model matches every inverter within 0.5% each month and leads to exact tracker settings, a bookable wash date and one budget figure. | The model matches every inverter within 0.5% each month and turns that into exact tracker settings, a bookable wash date and one budget figure. |
| What holds it back | Next year's rerun instructions miss a date fixed in the code, so someone following them gets a blank dust tab or a crash. | The rerun instructions leave out the fixed 2025 rain year, so next year's user gets a blank dust tab and then a crash. | Next year's rerun instructions miss a hard-coded 2025 rain year, so the last script fails until someone fixes the code. |
| Why this grade | It finds the real causes, including a dead string and a dirty sensor the contractor missed, and gives a sound plan within budget. The faults affect next year's rerun and one workbook note, not this year's decisions. | It explains the shortfall convincingly, catches a dead string the contractor missed, stays in budget and gives each person usable instructions. The rerun gap and a misleading note on loss order need fixing but change no decision. | Every question gets a clear, usable answer within budget, backed by a close match to 2025 records. The faults affect next year's rerun and one explanatory note, not this year's decisions. Few professionals would manage this much. |

<details>
<summary>1 report that did not hold when checked</summary>

- Both present the downhill slope as one of the things that cost 133 MWh. The work's own breakdown shows the opposite sign for that step: closer rows cost 175 MWh and the westward slope gave back 42 MWh. The memo and message show only the net figure and do not say the slope offset part of the loss.
  - Dropped: The memo openly gives one combined figure for spacing, slope and settings. Taken first, slope costs 86 MWh, so naming it as a contributing cause is fair.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran all four scripts from a copy: 1\_calibrate reproduces fitted\_parameters.json exactly, and steps 2 and 3 reproduce the memo and workbook figures (1,746.9 to 1,912.8 MWh; \$262,603 to \$288,947).
- 2025 model against historian and meter: worst inverter-month 0.42%, year +0.08% at the meter. The memo's 0.5% and 0.1% claims hold.
- Survey worked out separately: pitch about 5.20 m; slopes about -0.5, -3.5 and -6.5 degrees falling west. The gcr and cross\_slope values and signs match the TC-400 guide.
- March 3 expected TRK table recomputed with 1-minute sun positions: Table 1 and Table 2 angles agree within about 0.5 degree.
- INV-4: the historian shows it running from 08:20 to 10:15 on June 17, then about 1/15 lower from 10:15 to year end. The string-loss finding is right.
- Dust: the sensor-to-mast and inverter ratios fall about 0.1% a day and recover on July 22 and after 0.21 in of rain on Nov 14. The longest 2025 dry run is 115 days.
- Wash dates checked against access closures, weekdays and four-week notice: Aug 18 (book Jul 21), Jul 7 (Jun 9) and Sep 9 (Aug 12) are all valid.
- Energy values by season, clock time and weekend checked against VALUE\_2026: applied correctly, including daylight saving.
- Budget and ranking: \$8,550 is the best of the 216 combinations that fit \$8,800. The runner-up at \$17,608 and the payback months are correct.
- Interconnection clause C-2, IV-test mean of 95.5%, 118.75 kW cap, price list and the 2019 report figures match the inputs.
- Memo is three pages and the workbook pages render cleanly. All requested tabs are present.
- Followed the README's 2026 rerun steps on a date-shifted 2026 data set: step 4 gave a blank Dust evidence tab, then a KeyError once its dates were updated.
- Ran backtracking off against the recommended plan: 1,778 MWh and \$264,300, against 1,913 MWh and \$289,000.

Inspector 2:

- Ran all four scripts from a clean copy in about 80 s: fitted parameters matched and every workbook cell was reproduced
- Recomputed the as-built survey: 5.20 m pitch, ground cover ratio 0.386, slopes -0.5 / -3.5 / -6.5 deg. Agrees with the work
- Checked tracker sign convention, settings steps and the March 3 angle table against the TC-400 guide: correct
- Compared modeled tracker angle with the historian TRK column for 2025: mean difference 0.09 deg
- 2025 model against inverters and meter: worst inverter-month 0.42%, year +0.08%. Claims hold
- Checked tariff periods, the Pacific standard to local clock shift and the budget sum: 1,913 MWh and \$288,900 hold
- Checked wash dates against weekdays, closures, holidays and four weeks' notice: all bookable
- Checked dust rate by period, the 115-day dry run and the rain threshold against the data: supported
- INV-4 string loss and the log/historian conflict on June 17: confirmed
- Memo arithmetic, plan table, paybacks, \$8,800 budget fit and ranking of the 216 combinations: correct
- Answers to Palomar's suggestions checked against Exhibit C, the price list and model runs: sound
- Reversed the order of the spacing and slope steps in the loss walk: single steps change greatly and slope changes sign
- Simulated a 2026 rerun following the README: steps 1 to 3 run, the Dust evidence tab fails
- Viewed the memo pages and a sample of the workbook pages, including both charts: readable, no overlaps

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE MODEL. GHI and DHI turned into in-plane irradiance (Perez; Hay-Davies gives the same decisions), row-by-row shade from the survey, cell-level shade loss, wind-dependent module temperature, modules at 95.5% of nameplate (IV tests), 118.75 kW limit (125 kVA x 0.95), 1.5% transformer loss. Ranges in the criteria cover Perez and Hay-Davies, two temperature models and soiling rates of 0.088% to 0.10% a day. GEOMETRY. Rows 1 to 30 run east to west. Mean spacing 17.06 ft = 5.20 m; 2.008 / 5.20 = 0.386. Slopes falling west: zone A (rows 1-10, INV-1/2) 0.5, zone B (rows 11-20, INV-3/4) 3.5, zone C (rows 21-30, INV-5/6) 6.5 degrees. 2025 GAP, MWh at the meter (one valid order; other orders move items by a few MWh): 2019 figure 2,016; sunnier year +30; power factor limit -38; module aging and nameplate -33; closer rows and slope even with ideal settings -22; tracker settings -108; soiling beyond the 2% assumed -21 to -25; INV-4 string -9; INV-2 outage -2; small model residual; meter 1,818. Taken one at a time, removing the cause in 2025 gains: tracker settings 105 (zone A 35, B 31, C 39), all soiling 43 to 48, string 9, outage 2, unity power factor 27 to 30. TYPICAL YEAR, average of 10 rain years, change from no work (1,747 MWh, \$262,000): gcr 0.386 in all zones with no slope +20 MWh, \$3,100 (A +28, B -3.5, C -3.5); best unlicensed settings in all zones +40, \$7,400; terrain settings in all zones +100, \$16,000; string repair +16, \$2,500; one wash +45 to 51, \$7,100 to \$8,100; two washes +58 to 66, \$9,500 to \$10,800; unity power factor +15 to 18, \$2,000 to \$2,500; backtracking off -31 to -34, -\$7,700 to -\$8,400. PLANS, all with zone A at gcr 0.40 free of charge. Recommended (B and C licenses, string, one wash): +164 to 171 MWh, \$25,700 to \$26,800, cost \$8,550, net \$17,200 to \$18,200. Runner-up (C license, string, two washes): \$24,200 to \$25,700, cost \$7,850, net \$16,300 to \$17,900. With \$1,650 more (B and C licenses, string, two washes): +178 to 188 MWh, \$28,200 to \$29,800, cost \$10,450, net \$17,800 to \$19,300. A third wash adds \$1,000 to \$1,200. A zone A license adds about \$700 to \$900 a year, payback about three to four years. Simple payback on the B and C licenses is well under one year each. WASH DATES. The best single date is about August 1, which is closed. August 17 and July 10 are worth the same within about \$100 to \$400. Best pair is about July 6 and September 8. An early July booking keeps the second wash open while Jeffrey decides; this is good reasoning and earns full marks, as does August 17. ACCEPTABLE ALTERNATIVES. A lower gcr (0.25 to 0.32) for B and C as a free stopgap until licenses are active is correct. Asking Palomar for the free per-MPPT current reading to confirm the INV-4 string before paying is good practice. The free POA dome wipe at monthly visits is sensible. Sensor recalibration (\$540) and the drone survey (\$1,700) are not needed. Different loss orders or labels are fine if they are stated and add up.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The dirty reference sensor. Palomar's report shows a steady performance ratio of 77% to 82% and concludes there is no soiling. The ratio uses the row 3 POA sensor, which the O&M log (July 22) shows is wiped only with the array. A professional rebuilds in-plane irradiance from the weekly-cleaned mast instruments in the historian file and sees the sensor and the array lose about 10% together.
- Sloping ground and changed row spacing. The controller export still holds the 2019 design ratio (0.352) and zero slope. The 2020 survey, in feet, gives 5.20 m spacing and slopes of 0.5, 3.5 and 6.5 degrees falling west. The obvious fix is to correct the ratio to 0.386, which helps only zone A. Zones B and C need the slope setting, which is licensed by zone.
- How shade affects these modules. The data sheet shows 72 full cells in portrait with three diodes along the long side. A shadow one cell deep along the low edge therefore stops nearly all beam output of the whole row. The common shaded-area method gives about 12 MWh of tracker loss in place of about 105, and even makes turning backtracking off look like a gain. Only a comparison with measured early and late output exposes this.
- The hidden string. INV-4 was put back on line on June 17 after an insulation alarm and has run one string short since. The annual inverter table shows only -1.6%, because the fault covers half the year and clipping hides it at midday. It shows when INV-4 is divided by INV-3 in unclipped hours: 0.996 before, 0.930 after.
- Clipping takes back part of each gain. With 1,008 kWdc on inverters held to 118.75 kW each, cleaner modules often just reach the limit sooner. Dirt of about 4% costs only about 2.5% of energy, so flat percentages overstate washing, string repair and unity power factor.
- The money does not cover everything worth doing. Both licenses, the repair and two washes cost \$10,450 against \$8,800. The best set within budget has one wash, and the second wash is worth asking for. The hydrant closure of July 13 to August 14 also blocks the best single wash date, around August 1.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does the model reproduce each inverter's measured 2025 output? | Modeled AC output is within 2% of measured for every inverter over the year and within about 4% for nearly every month, for the same intervals. Measured 2025 is 1,818 MWh at the meter (about 1,845 MWh at the inverters). The INV-2 outage of March 9 to 14 is modeled as downtime. The blank inverter data of November 10 to 13 are treated as missing, not as zero output. The model is driven by the GHI and DHI mast instruments, or by a POA reading corrected for dirt. Any single calibration factor is stated. |
| c2 | 10 | Does it show that soiling is real and that Palomar's flat performance ratio hides it? | States that the row 3 POA sensor gets dirty and is cleaned along with the array, so a ratio built on it cannot show soiling. Shows it by comparison with GHI/DHI-based in-plane irradiance (measured over modeled POA drops from about 1.00 after rain to about 0.90 by July 20 and by November 8, and returns to 1.00 after the July 22 wash). Gives a soiling rate of 0.08% to 0.12% a day (true value 0.10%) and a 2025 loss of about 35 to 60 MWh. |
| c3 | 13 | Is the 2025 loss from wrong tracker settings sized correctly, at roughly 105 MWh? | Tracker settings cost 90 to 125 MWh in 2025 (about 5 to 7% of output), the largest single loss. The model treats a narrow shadow along the low edge of these full-cell portrait modules as losing nearly all direct-beam output of the row, not just the shaded share of area. The work checks this against measured morning or evening output, for example April 8, 8:15 AM: INV-1 54.7 kW, INV-3 7.7 kW, INV-5 7.7 kW. |
| c4 | 8 | Does it find that INV-4 has one of its 15 strings out since June 17? | Names INV-4, a permanent drop of about 6.7% (1 of 15 strings) against INV-3 in unclipped hours, starting at the June 17 insulation alarm and restart. Notes that clipping hides it at midday, so the energy loss is smaller: about 9 MWh in 2025 and 14 to 19 MWh in a full typical year. Rejects "normal scatter". |
| c5 | 8 | Does it split the 198 MWh gap into what can and cannot be recovered? | Explains the gap from 2,016 to 1,818 MWh with named amounts that add up, including: 2025 sunnier than typical (about +25 to +40 MWh), 0.95 power factor limit (about -25 to -40), module aging and nameplate (about -20 to -45, or combined with a stated model residual), closer rows and sloping ground (about -15 to -30), tracker settings, soiling, string and outage. Tells Jeffrey that 2,016 cannot be reached because it assumed 5.70 m spacing, level ground and unity power factor, and should be replaced. |
| c6 | 12 | Are the tracker settings for all three zones right and ready to key in? | Zone A: gcr 0.38 to 0.42, slope 0 (no license). Zone B: gcr 0.38 to 0.41, cross\_slope\_deg -3.5 (within 0.3), licensed. Zone C: gcr 0.38 to 0.41, cross\_slope\_deg -6.5 (within 0.3), licensed. Backtracking stays on, limit 52. Slope signs are negative because the ground falls west and the guide defines rising to the west as positive. Values rest on 5.20 m as-built pitch (17.06 ft), 2.008 m module length and surveyed slopes of 0.5, 3.5 and 6.5 degrees. |
| c7 | 5 | Does it show that correcting the row spacing ratio alone does not help zones B and C? | Runs gcr of about 0.385 with slope left at 0, by zone. Finds zone A gains about 25 to 32 MWh a year while zones B and C each lose about 3 to 4 MWh, because their mornings stay shaded and their afternoons turn back further than needed. Concludes that B and C need the terrain option, or should keep a low gcr until it is licensed. |
| c8 | 9 | Does it spend the \$8,800 on the best set of items? | Buys terrain option for zones B and C (\$5,200), one INV-4 string repair (\$1,450) and one wash (\$1,900): \$8,550 in total. Changes zone A by the free parameter edit. First-year value about \$24,500 to \$28,000, so about \$16,000 to \$19,500 net. Zone A license is declined because it adds only about \$700 to \$900 a year for \$2,600. |
| c9 | 6 | Does it find that a second wash pays but a third does not, and ask for the extra money? | Shows added value per wash: first about \$7,000 to \$9,500, second about \$2,300 to \$3,300, third about \$1,000 to \$1,300, against \$1,900 each. Asks Jeffrey for about \$1,650 above the budget (\$10,450 in total) so the second wash can be added to the full set. |
| c10 | 4 | Are the wash dates bookable and based on many years of rain, not one? | Uses the 10-year rain record or says why one year is not enough. One wash: a weekday July 1 to 10 or August 17 to 31. Two washes: one from about June 22 to July 10 and one from about August 31 to September 18. No date falls in July 13 to August 14, when there is no hydrant water. |
| c11 | 6 | Is the budget generation number right for a typical year under the recommended plan? | One number from one combined run on the typical-year file: 1,870 to 1,950 MWh and \$280,000 to \$296,000 (reference 1,917 MWh and \$289,000 with one wash; 1,934 MWh and \$292,000 with two). The starting point with no work is about 1,720 to 1,775 MWh and \$258,000 to \$267,000. Values use local clock time, with daylight saving applied to the standard-time weather file. |
| c12 | 3 | Does it say no to turning backtracking off, with its own modeled result? | Rejects the suggestion and shows a loss of about 25 to 40 MWh a year (about \$7,000 to \$9,500) in place of Palomar's claimed 55 MWh gain, because row shade costs far more than its area. |
| c13 | 3 | Does it say no to unity power factor because the interconnection agreement forbids it? | Rejects the change for now, citing Exhibit C section C-2 (fixed 0.95, written approval needed). Keeps the 118.75 kW limit in all plan numbers. May suggest a formal request, with a gain of about 13 to 32 MWh, below the 35 MWh claimed. |
| c14 | 4 | Can Jeffrey read the memo once and know the answer, the cost and the decision needed? | Within three pages, opening with why the field is short, what to buy, what it returns and what he must approve. Plain words, no unexplained solar terms, figures that match the workbook, and a fair statement of uncertainty (for example model error of a few percent and year-to-year weather). |

Fatal mistakes:

- The settings tab gives zones B or C a positive cross\_slope\_deg with no correction anywhere. Loading it would shade the rows further each morning and throw away about 110 MWh a year of the planned gain.
- The plan tells Palomar to turn backtracking off, or to set unity power factor before written approval, which would lose energy or breach the interconnection agreement.
- There is no working simulation: the results are only Palomar's figures or flat percentages applied to annual energy.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
