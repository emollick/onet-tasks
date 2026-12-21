# Determine what drives a desert reservoir's evaporation

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › demanding assignment for O\*NET task 20210

> **O\*NET task:** Conduct meteorological research into the processes or determinants of atmospheric phenomena, weather, or climate.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from two years of platform data how much a desert reservoir evaporated, what caused the increase, and what loss rate to use. |
|:---|:---|
| Employer (invented) | Lower Basin Water and Power Administration, Las Vegas, NV |
| To hand over | Word research memo (six pages at most) and Excel workbook |
| Time a person needs from scratch | **46 hours** (three estimates: 46, 46, 50) |
| Left for a person after the AI | **60 minutes**, so 97.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 55 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carl Friedman, Chief, Hydrometeorology Research Branch  
> **To:** Layla Rojas  
> **Date:** Thursday, June 11, 2026, 7:48 AM  
> **Subject:** Echo Wash evaporation: what is driving it
>
> Layla,
>
> I need you to take the Echo Wash evaporation question start to finish. Janice's email and Bobby Le's memo are in the folder. Bobby has evaporation going up 14 percent in the second year and puts it down to hotter air. Janice has to settle the loss rate for the August operating study, and she wants our finding on the physics before she does.
>
> Please work out:
>
> 1. How much water the lake evaporated in each of the two reporting years (April 2024 to March 2025, April 2025 to March 2026), by month and for the year, and how much it changed. Give it in mm and acre-feet, with the annual figures in feet as well. Tell us how sure you are of the level and of the change.
> 2. What controls evaporation at Echo Wash, and what caused the change between the two years. Put a number on each factor. Say where the energy for any extra evaporation came from.
> 3. What Janice should enter for the annual rate, and whether she should add the temperature escalator.
>
> Two things to hand over:
>
> - A research memo in Word, addressed to Janice, from you through me. Six pages at most, figures included. She will read the first page closely and her contractors' consultants will read the rest, so put the answer up front and the method where a specialist can check it.
> - An Excel workbook with the monthly results for both years, the energy budget, the breakdown of the change, and the choices you made along the way. The 30-minute processing can stay in your own code. Summarize the steps and constants in the workbook so someone could repeat them.
>
> The platform files are straight off the logger. Betty's README covers the fields and Jerry's station description covers the site and the service log. Everything we have is in the folder, and there are no more data coming before Janice decides.
>
> I need both by end of day Thursday, June 18.
>
> Carl

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-06-09\_Reyes\_to\_Friedman.eml](inputs/2026-06-09_Reyes_to_Friedman.eml) · email, 2 KB
- [EWR\_PLAT\_flux30\_20240401-20250416.dat](inputs/EWR_PLAT_flux30_20240401-20250416.dat) · DAT file, 2.1 MB
- [EWR\_PLAT\_flux30\_20250416-20260331.dat](inputs/EWR_PLAT_flux30_20250416-20260331.dat) · DAT file, 1.9 MB
- [EWR\_platform\_station\_description.pdf](inputs/EWR_platform_station_description.pdf) · PDF, 67 KB
- [EWR\_reservoir\_operations.xlsx](inputs/EWR_reservoir_operations.xlsx) · Excel workbook, 8 KB
- [EWR\_shore\_station\_monthly.csv](inputs/EWR_shore_station_monthly.csv) · CSV table, 1 KB
- [EWR\_thermistor\_daily\_mean.csv](inputs/EWR_thermistor_daily_mean.csv) · CSV table, 72 KB
- [IRGA\_side\_by\_side\_Apr2025.xlsx](inputs/IRGA_side_by_side_Apr2025.xlsx) · Excel workbook, 24 KB
- [README\_EWR\_data.txt](inputs/README_EWR_data.txt) · text, 2 KB
- [RO-26-118\_Le\_Echo\_Wash\_evaporation\_rate.docx](inputs/RO-26-118_Le_Echo_Wash_evaporation_rate.docx) · Word document, 92 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Echo\_Wash\_evaporation\_memo.docx](output/Echo_Wash_evaporation_memo.docx) · Word document, 386 KB
- [Echo\_Wash\_evaporation\_workbook.xlsx](output/Echo_Wash_evaporation_workbook.xlsx) · Excel workbook, 102 KB

Echo\_Wash\_evaporation\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Echo_Wash_evaporation_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Echo_Wash_evaporation_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carl,
>
> The Echo Wash memo to Janice (five pages) and the workbook are ready for your review.
>
> **What Janice should do:** keep the rate at 6.2 feet a year, and leave out the temperature escalator.
>
> | Gross evaporation | 2024-25 | 2025-26 | Change |
> |---|---|---|---|
> | Feet | 6.17 | 6.56 | +0.39 |
> | mm | 1,881 | 1,999 | +118 |
> | Acre-feet | 60,480 | 64,260 | +3,780 |
>
> - **Size of the change:** the increase was about 6 percent, with a 95 percent range of roughly 4 to 8. About half of Bobby's 14 percent comes from the gas analyzer change in April 2025. The old analyzer read 7 percent lower than the new one.
> - **Cause:** it was wind, not heat. October to March supplied 109 of the 118 mm, with wind over the lake up 28 percent and the air slightly cooler. The hotter April to September added 8 mm.
> - **Energy source:** 43 percent came from heat stored in the lake, which ended the year 1.3 degC cooler. The lake cannot give that up every year. The rest came from net radiation (27 percent), heat taken from the air (25 percent), and inflow and release (6 percent).
> - **Sureness of the level:** with the lake neither gaining nor losing heat, the best estimate is 6.3 feet. The likely range is 6.0 to 6.7, and the 95 percent range is 5.7 to 7.0. The 0.1 foot above 6.2 is too small for these data to support a change.
>
> **Before you sign, please check these:**
>
> 1. **The level depends on a judgment.** The corrected flux measurements give only 5.55 and 5.92 feet, because they account for 90 percent of the available heat. I used the energy budget for the level. The consultants are most likely to press here. The change is about the same either way.
> 2. **We can't say whether the windy winter was unusual.** If winters like 2025-26 are normal, the rate is nearer 6.5 feet, about 2,600 acre-feet a year more than now. A longer wind record from an open site would settle it.
> 3. **Some of the error sizes are my estimates.** One example is the 3 percent for a single platform standing for the whole lake. They are listed in the workbook.
> 4. **We don't have the basis for the 2009 rate.** Our agreement with 6.2 is therefore not independent confirmation of it.
>
> The dashboard still shows uncorrected values, so nobody should compare the two years on it.
>
> Layla
>
> Files are in output/:
> - Echo_Wash_evaporation_memo.docx
> - Echo_Wash_evaporation_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question with a clear rate, a range and checkable figures. The first page overstates one point but gives the caveat and windy-winter figure right beside it. The remaining slips would not change the decision.
- **Nothing** (the middle answer). The rate, the escalator answer and the cause are sound and can be checked. One page-one heading is too firm, but the text beneath it admits windy winters may recur and gives the resulting figure. The decision stays the same.
- **Nothing**. It answers all three questions with checkable figures and one rate to enter. Page 1 is slightly overconfident, but it also gives the windy-winter figure and admits two years cannot settle it. The small slips change no decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **55 minutes**
  - Rewrite the page 1 bullet, matching later passages and cover message to say about 70 percent of the increase would persist if windy winters continue, which two years cannot rule out. (20 minutes)
  - Label the range as measurement error only in memo, workbook and message, add a wider one covering which winter is typical, and soften the claim that 7.1 is ruled out. (35 minutes)
- **60 minutes** (counts)
  - Reword the page 1 point, matching passages and cover message: about 70 percent of the increase would continue if windy winters do, and two years cannot show whether they will. (25 minutes)
  - Label the range as measurement error only, work out and state a wider one covering which winter is typical, and soften the rejection of 7.1 in memo, workbook and message. (35 minutes)
- **60 minutes**
  - Rewrite the page 1 point, and matching wording elsewhere, to say about 0.28 of the 0.39 foot rise would continue if windy winters recur, which two years cannot rule out. (25 minutes)
  - Label the range as measurement error only, add the wider range allowing for windy winters (up to about 7.15 feet), and reject 7.1 on its faulty basis, in memo, workbook and message. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 says flatly that the lake "will not do this every year" and stresses the 43 percent drawn from stored heat. The memo's own figures show about 70 percent of the increase would persist if windy winters continued, which two years cannot rule out. *(reasoning or advice)*
2. The 5.7 to 7.0 foot "95 percent range" covers measurement error only, and the memo does not say so. Not knowing which winter is typical widens it; around the memo's own windy-winter figure, the same margin would just include the rejected 7.1. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the lake stores heat from April to August. The workbook shows it also gains heat in February and March of both years, so the storage season is February to August. No totals are affected. *(fact or figure)*

The verdict: The evaporation totals, the finding that wind rather than heat drove the rise, and the advice to keep 6.2 feet without an escalator all hold up. Page 1 is too certain that the rise will not recur, and its range omits winter-to-winter variation.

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
| What it does best | It finds that an instrument change faked half the 14 percent rise, then shows by independent methods that winter wind caused the real 6 percent. | It catches the analyzer change, desert-wind bias and sheltered ramp gauge, then shows wind and stored heat, not hot air, drove a 6 percent rise. | It finds the instrument change, desert-wind bias and heat-budget gap, then shows with three agreeing methods that wind, not heat, drove a 6 percent rise. |
| What holds it back | Page one is too sure the increase will not repeat, and its 95 percent range leaves out uncertainty about which winter is typical. | Page 1 says too firmly the lake won't repeat this every year, and never says its 95 percent range leaves out not knowing which winter is typical. | Page one says too flatly that the increase will not recur, and its 95 percent range leaves out uncertainty about which winter is typical. |
| Why this grade | It gives a clear, usable rate, rejects the temperature escalator with evidence, and catches the instrument, wind-direction and stored-heat problems many would miss. The overconfident line on page one is softened by the caveats beside it. | It gives a clear number and a sound reason to reject the escalator, backed by a checkable workbook. Page 1 is overconfident about repeat years, but it names the windy-winter alternative and the advice still holds. | It gives Janice one usable rate, a clear no on the escalator, and checkable physics most specialists would only partly work out. The overconfident page-one wording needs a small edit but does not change the advice. |

<details>
<summary>1 report that did not hold when checked</summary>

- "Three calculations agree" presents the +113 mm and +104 mm results as separate support, but they largely share the same data. The 4 to 8 percent range is also narrower than the error of the adopted energy-budget method alone, and the memo does not say it comes from combining two methods.
  - Dropped: One fixed coefficient serves both years, so the formula's change does come from weather. Section 6 discloses the gap filling; the workbook shows the combined error.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reprocessed both logger files (density terms, sonic humidity correction, ×1.070 tie, 240-337.5° cut, bulk fill): I got 1,689 and 1,804 mm. The memo's direct flux values are 1,693 and 1,806. Matches.
- Rebuilt the monthly lake energy budget independently (area-weighted thermistor string, 18.52 m mean depth, advection, Bowen ratio): about 1,880 and 1,992 mm. The memo adopts 1,881 and 1,999. Matches within a few mm.
- Reproduced the RO-26-118 dashboard totals of 1,332 and 1,516 mm, every month. Matches.
- Side-by-side file: 601 pairs, means 96.6 and 103.9 W/m², ratio 0.930, r² 0.916. Matches.
- Re-ran the four-factor breakdown in every order. Oct-Mar: wind +158, surface temperature -102, humidity +28, air temperature +19. Apr-Sep: -5, +134, -33, -81. Matches Table 3 within 2 mm.
- Formula responses: wind +10% gives +10.6%, water +1 degC gives +15.8%, air +1 degC gives -5.5%. Formula r² is 0.964. Matches.
- Monthly change correlations (percent evaporation change): -0.68 with air temperature and +0.89 with wind. Days over 6 m/s: 14 and 33. Land winds 44% of the time, gaps 47%. All match.
- Extra Oct-Mar wind by direction: most comes from 270° to 360°, as the memo says.
- Lake mean temperatures 11.14, 11.39 and 10.05 degC, and release temperatures 8.1 and 6.6 degC. Match.
- Hand energy balance for +1 degC air all year: about 0.14 to 0.2 ft once the lake adjusts. Agrees with the memo's 0.1 to 0.2 ft.
- Traced formulas in Summary, Monthly, Energy\_budget, Change, Rate and Uncertainty: links and unit conversions are sound, and the memo tables agree with the workbook.
- Looked at all five memo page images and the first 12 of the 14 workbook page images: charts are readable and match the text. The memo is within the six-page limit, and everything asked for is present.

Inspector 2:

- Reprocessed both logger files independently (density terms, sonic humidity correction, 1.0703 tie, 240 to 337.5 deg cut, bulk fill): 1,686 and 1,804 mm, against 1,693 and 1,806 mm in the work. Agrees.
- Dashboard method reproduced: monthly totals match RO-26-118 (1,332 and 1,516 mm).
- Side-by-side: 601 pairs, ratio 0.930 as logged, r2 0.916. Both match. The shortfall is similar across wind speed, flux size and time of day.
- Land-wind share 44.1 percent, filled share 47.4 percent, bulk formula r2 0.964. Wind-sector ratios (low of about 0.54 at 300 deg) match the Checks sheet.
- Lake mean temperature recalculated from the thermistor string and area table: 11.14, 11.39 and 10.05 degC. Matches.
- Energy budget formulas traced by month and year. Storage, advection, Bowen closure, the mm, feet and acre-feet conversions and the energy shares are all consistent.
- Factor breakdown re-run over every order of the four factors: wind -5/+159, surface temperature +135/-101, humidity -34/+28, air temperature -81/+19 mm (Apr-Sep/Oct-Mar). Agrees with Table 3 within a few mm.
- Days over 6 m/s in October to March: 14 and 33. Confirmed.
- Most of the extra October to March wind came from the west to north-northeast sector. Confirmed.
- Correlation of the monthly evaporation change: about -0.68 with air temperature and +0.89 with wind. Matches the memo.
- Rate options, ranges, escalator arithmetic and a rough equilibrium check of the 0.1 to 0.2 ft per degC response: all reasonable and consistent.
- Memo is five pages, inside the six-page limit. All five page images are readable and the figures match the tables. The requested workbook contents are present.
- Memo text compared with the workbook's monthly storage terms: one wrong statement about which months the lake stores heat.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER IS REACHED. (1) Convert each analyzer's covariance to a vapor flux (open-path: density correction, small here, about +0.7 W/m2; enclosed-path: multiply by dry air density and 0.622). (2) Remove 0.51\*T\*E/density from the sonic covariance to get true sensible heat. (3) Drop winds from about 250 to 335 degrees. (4) Fit evaporation to wind times specific humidity difference, by stability class and by analyzer, and fill the gaps. (5) Build the annual energy budget and scale latent plus sensible heat to it, keeping their ratio.
   - The work **agrees**
2. MEASURED AFTER STEPS 1-4, BEFORE CLOSURE: latent heat 122.2 and 139.6 W/m2 (1,572 and 1,796 mm). This is still 14 percent apart because the analyzer change is still in it.
   - The work **differs, and the work is right**: It removes the analyzer offset first, giving 1,693 and 1,806 mm; its untied run (1,607 and 1,776) is shown separately.
3. ANNUAL ENERGY BUDGET, W/m2 (2024-25 / 2025-26 / change): net radiation 125.2 / 127.5 / +2.4. Storage change +0.6 / -3.2 / -3.8. Net advected heat, after heat leaving in evaporated water, +15.2 / +16.0 / +0.8. Bowen ratio -0.046 / -0.055. Closure 0.83 / 0.90. Corrected latent heat 146.5 / 155.3 / +8.8. Corrected sensible heat about -6.7 / -8.5 / -1.8. The shares of the +8.8 are storage 3.8 (about 43 percent), net radiation 2.4, sensible heat 1.8 to 2.1, advected heat 0.8.
   - The work **agrees**
4. ANNUAL EVAPORATION. 2024-25: 1,882 mm, 6.17 ft, 60,500 acre-ft. 2025-26: 1,995 mm, 6.55 ft, 64,200 acre-ft. Change +114 mm, +6.0 percent, +0.37 ft, about 3,650 acre-ft. Two-year mean 1,939 mm, 6.36 ft. Taking out the storage change leaves about 1,890 and 1,954 mm.
   - The work **agrees**
5. MONTHLY, mm, April to March. 2024-25: 140, 199, 218, 246, 240, 224, 183, 145, 92, 62, 51, 86. 2025-26: 139, 202, 227, 242, 241, 223, 222, 162, 103, 78, 65, 98. These sum a few mm above the annual figures because of rounding and the two weeks of the old analyzer in the second year. Individual months may differ by 10 to 15 percent with method, more in winter. The pattern to look for is a July-August peak, almost no change from April to September, and gains every month from October to March. June to August: 704 and 711 mm. October to March: 618 and 728 mm.
   - The work **agrees**
6. DRIVERS. Changing one factor at a time from year one to year two, averaged over all orders: wind +148 mm (104 to 192 by order), air humidity -1 (-32 to +30), water surface temperature +31 (4 to 57), air temperature through stability -58 (-69 to -46). These add to about +119 mm. A monthly log breakdown gives wind +156, humidity 0, water temperature +2, stability and remainder -39. If the lake is allowed to cool in response, wind alone is worth about +90 mm. That is also acceptable if explained. Warmer, moister summer air adds a little longwave radiation (at most about 15-20 mm). Saying so is a good sign, not an error. Daily evaporation with the season removed correlates about 0.8 with wind and about -0.2 with air temperature. Platform wind: 3.71 and 4.20 m/s for the year.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Solving for evaporation as the budget remainder gives 1,868 and 1,984 mm. Scaling by month, or assigning the gap to latent heat only, is acceptable. Multiplying the first record by the overlap ratio alone fixes the change (about 6 to 7 percent) but not the level.
   - The work **agrees**
8. HOW COMMON SLIPS SHOW UP (year one / year two, mm). Dashboard values: 1,332 / 1,516. No closure: 1,572 / 1,796. No advected heat: 1,677 / 1,777. Advected heat from 0 degC without evaporated water: 1,948 / 2,065. Storage not weighted by area: 1,882 / 2,060, change +178. Storage ignored: 1,890 / 1,953, change +63. No sonic humidity correction: 1,819 / 1,927. Some of these totals fall inside the accepted range, so check the method under its own criterion too.
   - The work **agrees**
9. RECOMMENDATION. Enter about 6.4 ft (accept 6.2 to 6.5), range about 6.0 to 6.8. Do not use 7.1 ft. Do not add the temperature escalator. Two years cannot show whether the windier cool season will return.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The gas analyzer changed on 16 April 2025, two weeks into the second year (station description, log and file headers). The open-path unit read about 7 percent lower than its replacement (side-by-side workbook), so the memo's claim that the bias cancels in the ratio is false. A professional measures the offset from the overlap or from energy closure in each period.
- The flux level needs an energy budget joined from four files: radiation from the platform files, temperatures from the thermistor file, area by depth and flows from the operations workbook. Storage must be weighted by area. Heat advected by inflow and release is about 10 percent of the budget, and the heat that leaves in evaporated water matters if temperatures are counted from 0 degC.
- The platform is only 95 to 210 m from shore between about 255 and 330 degrees (Table 1 of the station description). With sensors 3.2 m up, the flux source area reaches roughly 300 m or more, so those winds carry a land signal. The strong, high-evaporation northwest winds also come from there, so the gaps are not random. A professional screens them and fills from wind and vapor pressure difference.
- The covariance column supplies sonic temperature, not air temperature. Over water the humidity part is as large as the true sensible heat and must be removed. The two files also carry water vapor in different units, and only the open-path file needs the density correction.
- Air temperature and evaporation correlate strongly because both follow the seasons. The hot second summer brought almost no extra evaporation. The increase came in October to March with stronger winds. The pan and the sheltered boat ramp anemometer appear to support the memo but do not represent the open lake.
- The lake lost heat over the second year, which supplied about 40 percent of the extra evaporation. A one-time draw on stored heat should not be built into a permanent rate.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Corrected annual evaporation for both years is right, in mm, feet and acre-feet. | 2024-25 about 1,880 mm (accept 1,800-1,960), 6.2 ft, 60,500 acre-ft. 2025-26 about 1,995 mm (accept 1,910-2,080), 6.5 ft, 64,200 acre-ft. Unit conversions agree with the mm given (9,800 acres). |
| c2 | 10 | States the real year-to-year increase, well below the 14 percent claimed. | Increase about 115 mm, 6 percent, 3,700 acre-ft. Accept 75-150 mm or 4-8 percent. |
| c3 | 10 | Shows that the April 2025 gas analyzer change inflated the dashboard increase. | Says the bias was not the same in both years, so the ratio 1,516/1,332 is not valid, and proves it with a number: side-by-side ratio IRGA1/IRGA2 about 0.93 (accept 0.91-0.95), or energy closure about 0.83 before against 0.90 after. Says that about half the apparent rise is instrumental. |
| c4 | 8 | Annual energy budget is complete and sets the evaporation level, including heat carried by inflow and release. | Fluxes are scaled to, or evaporation is solved from, net radiation minus storage plus advected heat. Net radiation about 125 and 128 W/m2 (within 2). Net advected heat about +15 and +16 W/m2 (accept 12-19), after allowing for heat leaving in the evaporated water, or by using a base temperature near the lake surface temperature. |
| c5 | 6 | Lake heat storage change is weighted by lake area at each depth. | Uses the area-capacity table with the thermistor profile. Annual storage change about +0.6 W/m2 in 2024-25 (accept 0 to +1.5) and about -3.2 W/m2 in 2025-26 (accept -2.5 to -4). |
| c6 | 5 | Gives separate, reasoned uncertainty for the level and for the change. | Level uncertain by roughly 5-10 percent in each year (about 100-200 mm). Change uncertain by roughly 30-80 mm, smaller because shared errors cancel. Names the main sources. Notes that two years cannot establish a trend. |
| c7 | 6 | Sensible heat is corrected for humidity in the sonic temperature, and each analyzer's units are handled correctly. | Removes the water vapor part of the sonic covariance, so annual sensible heat is negative: about -5 to -7 W/m2 in 2024-25 and -7 to -9 in 2025-26 (after or before closure scaling). Applies the density (WPL) correction to the open-path file only, and converts the mole fraction covariance in the second file using dry air. |
| c8 | 7 | Rejects flux data from winds over land and fills the gaps from wind and vapor pressure difference. | Excludes winds from about 250 to 335 degrees (shore 95-210 m away; limits may differ by 15 degrees), roughly 40 percent of the record. Fills gaps with a bulk or mass transfer relation, or an equivalent one using the platform weather, and says that averaging would miss the strong northwest winds. |
| c9 | 10 | Identifies stronger cool-season wind over the lake as the main cause, with a number. | Wind is the largest driver: about +150 mm by itself (accept 100-190, or 80-110 if the lake is allowed to cool in response). Other factors are numbered too: humidity close to zero over the year (-35 to +35 mm), and air stability negative. Platform wind rose about 13 percent for the year, and about 28 percent in October to March. |
| c10 | 7 | Shows that hotter air did not cause the increase, using timing and physics. | June to August was about 1.3 degC hotter over the lake, yet evaporation changed by only about +6 mm (accept -15 to +30). At least 80 percent of the rise fell in October to March (about +110 mm). Explains that the r of 0.91 is the shared seasonal cycle, and that air warmer than the water makes the air stable and slows evaporation. |
| c11 | 7 | Traces the extra energy largely to heat drawn from the lake, which cannot repeat every year. | Splits the extra latent heat of about 9 W/m2: storage about 4 (accept 35-55 percent), net radiation about 2.4, sensible heat about 2, advected heat about 1. Says that the lake ended March 2026 colder, so this part of the increase is a one-time draw. |
| c12 | 4 | Explains why the pan and the boat ramp wind do not support the hot-air explanation. | Pan: shallow, stores almost no heat and sits in hot dry desert air, so it follows air temperature and peaks in June or July, unlike the lake. Boat ramp wind: the rock wall shelters it from west to north-northeast, the direction of the stronger winds, so its 3 percent rise says little about the lake. |
| c13 | 6 | Gives Janice one defensible rate and a clear answer on the escalator. | One number between 6.2 and 6.5 ft (about 6.4 is the two-year mean; keeping 6.2 is acceptable if shown to be within the uncertainty), with a range. Rejects 7.1 ft. Rejects the temperature escalator and gives the reason. |
| c14 | 4 | Memo puts the answer on page one for a non-specialist, and the workbook lets a specialist repeat the work. | First page gives amount, cause and rate in plain words. Figures have labeled axes and units and show the month-by-month change or its causes. Memo is six pages or fewer. Memo and workbook figures agree. Workbook lists constants and processing steps. |

Fatal mistakes:

- Recommends 7.1 feet a year, or any rate of 6.9 feet or more, as supported by the data.
- Concludes that hotter air caused the increase.
- Reports the uncorrected dashboard totals (about 1,332 and 1,516 mm) as the lake's actual evaporation.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
