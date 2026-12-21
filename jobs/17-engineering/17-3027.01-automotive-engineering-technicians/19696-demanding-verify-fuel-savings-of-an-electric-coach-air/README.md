# Verify fuel savings of an electric coach air conditioner

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineering Technicians](../README.md) › demanding assignment for O\*NET task 19696

> **O\*NET task:** Analyze performance of vehicles or components that have been redesigned to increase fuel efficiency, such as camless or dual-clutch engines or alternative types of air-conditioning systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from dynamometer test data whether a redesigned electric air conditioner met its guarantees, what fuel it saves each year, and which coaches to convert. |
|:---|:---|
| Employer (invented) | Roaring Brook Coach Works, Inc., Scranton, PA |
| To hand over | Word report of up to six pages and Excel calculation workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **65 minutes**, so 97.3% of a person's time is saved (three judges: 20 minutes, 65 minutes, 70 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathleen Brown <kbrown@moosicridgelines.com>  
> **To:** Grace Stephens, Test and Development <gstephens@roaringbrookcoach.com>  
> **Cc:** Bruce Hollis <bhollis@moosicridgelines.com>; Debra Arnold <darnold@moosicridgelines.com>  
> **Date:** Tuesday, July 14, 2026, 8:12 AM  
> **Subject:** Coach 2217 electric A/C: your findings by July 24
>
> Grace,
>
> Testing on 2217 is done and Mei tells me you have all the cell data. I need Roaring Brook's findings on the electric air conditioning by Friday, July 24. Corvane needs our order by July 31.
>
> Please answer four questions:
>
> 1. Did the converted coach meet each of the three guarantees in Exhibit C?
> 2. How much fuel would the conversion save us in a year? I want it for each of the 35 coaches still on belt drive and as an average, in gallons, with how sure you are. Debra's roster and engine hours are attached.
> 3. Corvane's July 8 letter says 732 gallons a coach. If your number is different, show me where the difference comes from, in gallons.
> 4. Which coaches would you convert, by unit number? The state grant covers the kits, so cost is not the question. Shop time is. I won't take a coach down for less than 300 gallons a year.
>
> Please send two things:
>
> - A report in Word, six pages at most. Bruce Hollis, our general manager, will read it and make the decision. He is not a mechanic, so start with the answers. Corvane will get a copy too.
> - An Excel workbook with your calculations, set up so Corvane's engineer can follow any number in the report back to the test runs.
>
> Files attached:
>
> - Exhibit C to our agreement
> - Conversion description for 2217
> - Cell logs for Phase 1 (belt drive) and Phase 2 (electric)
> - Run sheets, with the channel list and daily checks
> - Fuel certificates
> - Instrument calibration form
> - Our roster and engine hours
> - Corvane's letter
>
> Thanks,
>
> Kathleen Brown  
> Director of Maintenance  
> Moosic Ridge Lines, Scranton, PA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-07-08\_Corvane\_results\_letter.eml](inputs/2026-07-08_Corvane_results_letter.eml) · email, 2 KB
- [Conversion\_description\_2217\_revB.docx](inputs/Conversion_description_2217_revB.docx) · Word document, 38 KB
- [DAQ\_2217\_Phase1\_belt\_10s.csv](inputs/DAQ_2217_Phase1_belt_10s.csv) · CSV table, 355 KB
- [DAQ\_2217\_Phase2\_electric\_10s.csv](inputs/DAQ_2217_Phase2_electric_10s.csv) · CSV table, 481 KB
- [Fuel\_certificates\_TC-26-3318\_TC-26-4102.pdf](inputs/Fuel_certificates_TC-26-3318_TC-26-4102.pdf) · PDF, 5 KB
- [MRL-2026-014\_Exhibit\_C.pdf](inputs/MRL-2026-014_Exhibit_C.pdf) · PDF, 6 KB
- [MRL\_roster\_and\_engine\_hours\_FY26.xlsx](inputs/MRL_roster_and_engine_hours_FY26.xlsx) · Excel workbook, 17 KB
- [QF-118\_instrument\_calibration\_RB-26-071.pdf](inputs/QF-118_instrument_calibration_RB-26-071.pdf) · PDF, 4 KB
- [RB-26-071\_run\_sheets.xlsx](inputs/RB-26-071_run_sheets.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RB-26-071\_Coach\_2217\_calculations.xlsx](output/RB-26-071_Coach_2217_calculations.xlsx) · Excel workbook, 1,010 KB
- [RB-26-071\_Coach\_2217\_findings.docx](output/RB-26-071_Coach_2217_findings.docx) · Word document, 170 KB

RB-26-071\_Coach\_2217\_findings.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RB-26-071_Coach_2217_findings.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RB-26-071_Coach_2217_findings.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathleen,
>
> The report (five pages) and the workbook are ready. These are the answers to your four questions:
>
> 1. **Guarantees: one met, two not met.**
>
> | Guarantee | Required | Measured | Result |
> |---|---|---|---|
> | 5.1 Less fuel for air conditioning | 40% | 45% | Met |
> | 5.2 Cooling at 95 F, in every driving mode | 95% of belt drive | 89% on the highway; above 100% in the other three modes | Not met |
> | 5.3 Average fuel saved per coach | 400 gal/yr | 339 gal/yr | Not met |
>
> 2. **Fuel saved:** The average is 339 gallons a coach a year, give or take about 55 (95 percent range). Table 1 in the report lists all 35 coaches.
>
> 3. **Why not 732:** We got Corvane's figure from the same runs, so their arithmetic is right. These steps take it to 339:
>
> | Step | Gallons |
> |---|---|
> | Drag from the new generator, which turns whenever the engine does | −180 |
> | Battery power that came from our shop charger, which your garages don't have | −155 |
> | Your actual cooling hours and routes | −48 |
> | Different fuel batches in the two phases | −10 |
>
> 4. **Convert these 15:** 2201, 2202, 2203, 2205, 2207, 2208, 2209, 2210, 2211, 2214, 2218, 2219, 2220, 2221 and 2222. Each saves 382 to 474 gallons a year. Units 2204 and 2212 would pass on hours, but they retire this year.
>
> **Before July 31**
> - **Unit 2223 is your call.** It comes out at 299 gallons, an even bet against your 300 minimum. I left it out, along with six similar Hazleton coaches at 260 to 285.
> - **Ask Corvane for more time on those seven.** Your right to order them ends July 31. If the generator could be stopped below 60 F, they might save up to 341 to 375 gallons. We have not tested that.
> - **Raise the price adjustment in your order notice.** Exhibit C 8.2 allows it because two guarantees were missed. I did not have Section 11, which sets the terms.
>
> **About the results**
> - **Our humidity probe:** The replacement we fitted before Phase 2 read low and made the electric cooling look better than it was. I used the water we weighed in each run instead, and that is why the highway result fails. Expect Corvane to question it; the evidence is in both files.
> - **What the range leaves out:** We tested one coach, and I assumed next year's hours and weather match last year's.
> - **Signature:** The release line on the last page is blank. Roaring Brook must sign it before the report goes out as our formal determination.
>
> Files are in output/:
> - RB-26-071_Coach_2217_findings.docx
> - RB-26-071_Coach_2217_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The answers, coach list and guarantee verdicts hold up and trace to the tests. But the report shows a 10-gallon fuel correction that actually decides a disputed guarantee, and the supplier gets a copy.
  - Tell readers the fuel-batch correction decides the 400-gallon guarantee: without it the average is about 475, not 339. Correct the workbook note saying reordering moves only 'a few gallons'. (20 minutes)
- **65 minutes** (counts). The answers and the 15-coach list hold up. But this is a binding ruling that the supplier will challenge, and it understates both its uncertainty and the one correction that turns a pass into a fail.
  - Say plainly in the report that the fuel-batch correction decides the 400-gallon guarantee: without it the average is about 475. Correct the workbook's 'a few gallons' note. (25 minutes)
  - Recalculate the error ranges for the fuel-matching method actually used, about 276 to 403 gallons and 3 in 100, and update the summary, coach table, chart, workbook and message. (40 minutes)
- **70 minutes**. The answers, the 15 coaches and the guarantee results hold up. But this is a binding finding that Corvane will contest, and it overstates its certainty and hides how much the missed fuel guarantee depends on one correction.
  - Correct the stated certainty: average saving is about 276 to 403 gallons, with a 3 in 100 chance of reaching 400; update the workbook, coach table, chart and summary. (45 minutes)
  - Tell readers that without the fuel-batch correction the average would be about 475 gallons, above the guarantee, and correct the workbook note about 'a few gallons'. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report gives the average saving as 339 gallons, plus or minus 55, with a 1 in 100 chance of reaching 400. That error belongs to a different fuel-matching method. The right range is about 276 to 403, with roughly a 3 in 100 chance. *(fact or figure)*
2. The fuel-batch correction is shown as only 10 gallons, and the workbook says reordering steps moves 'a few gallons'. Without it the average would be about 475, above the 400 guarantee. The report never tells readers that this correction decides the result. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's Answers sheet claims to list every result in the report, but omits several, including 342, 361 and 341 to 375 gallons. The 1,504-hour average is not calculated in any cell, so those figures are harder to trace. *(missing)*

The verdict: The report answers all four questions clearly, and its guarantee results, coach-by-coach savings and list of 15 coaches hold up. It overstates how certain the average saving is, and does not disclose that the fuel-batch correction decides the failed annual-saving guarantee.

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
| What it does best | It catches the hidden traps (wall-charged battery, different fuels, faulty humidity probe, year-round generator drag) and turns them into a clear 15-coach order list. | It finds the hidden test problems (misreading humidity probe, wall-charged battery, generator drag, different fuels) and turns them into clear verdicts and a unit list. | It catches the hidden test problems (shop-charged battery, faulty humidity probe, generator drag, different fuels) and turns them into a clear list of 15 coaches. |
| What holds it back | It shows the fuel correction as 10 gallons without saying the missed 400-gallon guarantee depends on it, and its error range is slightly too narrow. | It shows the fuel-batch correction as only 10 gallons and never says that without it the average would pass the 400-gallon guarantee. | It understates how uncertain the 339-gallon average is and never says the fuel-batch correction decides whether the 400-gallon guarantee fails. |
| Why this grade | All four questions are answered up front, the verdicts and coach list hold up, and figures trace to test runs. The understated fuel correction and narrow range need fixing but change no decision. Most professionals would miss something bigger. | All four questions are answered up front with sound verdicts, a usable list of 15 coaches and a traceable workbook. The error range is slightly narrow and one key correction is underplayed, but no decision changes. Most professionals would miss more. | All four questions are answered up front, correctly and traceably, including traps many technicians would miss. The stated error range is somewhat narrow and one key correction is underplayed, but the verdicts and coach list still stand. |

<details>
<summary>1 report that did not hold when checked</summary>

- All seven Hazleton local coaches are labelled 'Too close to call'. Only 2223 is. By the workbook's own odds the other six are probably or very probably below 300 and should read 'Below 300' or 'Probably below 300'.
  - Dropped: The label marks coaches whose 95% range reaches 300, and all seven do. Section 4 says the other six are more likely below.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced all 10-second logs independently. The Corvane letter's fuel and cooling figures reproduce: 0.862 and 0.374 gal/h, 732 gal.
- Guarantee 5.1: I got 45.5% after heat-content, pack and cooling adjustments. The report says 45%, met. Agrees.
- Guarantee 5.2: from the weighed condensate I got 155 / 126 / 102 / 89%. The report's table matches, and the RH-09 low-reading explanation is supported by QF-118 and the fixed loads.
- Guarantee 5.3: I got an average of 337 gal against the report's 339. All 35 coaches agree within about 3 gal, and the engine hours and hours at 60 F and up match the roster.
- Generator drag: I got 0.03 to 0.09 gal/h by mode. The belt-off runs P2-19 to P2-21 give 0.07 gal/h on the highway. Agrees.
- Bridge from 732 to 339: the steps add up and the formulas trace correctly.
- Coach selection: the 15 units all pass 300 gal, 2204 and 2212 are excluded for 2026 retirement, and the total of 6,670 gal and average of 1,504 hours are correct.
- Workbook recalculated in LibreOffice: no errors and no changed values. Both log sheets and all 144 rows of engine hours match the inputs exactly.
- Uncertainty sheet: traced the 95% range. The fuel-matching term does not belong to the estimate that was reported.
- Looked for each report figure on the Answers sheet. Several are not listed there.
- Page images: the report is 5 pages (limit 6), and its charts and tables are legible and match the text.

Inspector 2:

- Recomputed every run's fuel rate from the raw 10-second logs, leaving out void P1-17 and the P1-34 top-off interval: all match the Runs and Fuel rates sheets.
- Compared the workbook's log sheets with the input CSVs cell by cell: 0 differences.
- Rebuilt the annual saving from the roster hours with my own code: average 339.1 gal, drag 180.2 gal. Both match.
- Checked all 35 rows of Table 1 against the Fleet sheet for hours, gallons, range and decision: all agree after rounding.
- Recomputed net cooling from psychrometrics and weighed condensate: highway about 89%, idle about 155%. The 5.2 'not met' result holds.
- Traced guarantee 5.1 (45.5%, or 38% with drag counted): the formulas and Exhibit C weights are right.
- Checked the reproduction of Corvane's letter: 731.7 gal and all 12 A/C fuel rates match.
- Re-ran the bridge with the fuel-heat correction taken last: the total is unchanged, but about 126 gal moves between steps.
- Rebuilt the uncertainty budget: the fuel-match error used does not belong to the estimate reported.
- Checked retirement dates, unit numbers, deadlines and Exhibit C clauses against inputs/: correct.
- Viewed all five report pages: legible, figures match the tables, and within the six-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Fuel rate = drop in day-tank weight over 20 min x 3. Convert to Phase 1 gallons: Phase 1 lb/h divided by 7.124; Phase 2 lb/h x 18,452 / (18,176 x 7.124). Using Phase 2 fuel as the reference instead changes results by under 1%. Leave out P1-17 (void) and correct P1-34 for the refill of about 41.4 lb. A/C-OFF FUEL, gal/h, Phase 1 then Phase 2 (belt-off runs excluded): idle 0.918, 0.950; urban 4.357, 4.401; suburban 6.091, 6.159; highway 9.448, 9.534. Penalty 0.032, 0.044, 0.068, 0.086. Belt-off highway 9.459. A/C FUEL, gal/h, Conditions A/B/C. Belt drive: idle 0.70/0.66/0.50; urban 0.84/0.79/0.62; suburban 1.02/0.91/0.76; highway 1.27/1.07/0.87. Electric, corrected to zero battery change: idle 0.92/0.51/0.30; urban 0.89/0.49/0.28; suburban 0.92/0.47/0.29; highway 0.96/0.48/0.27. Slopes 0.110, 0.096, 0.099, 0.089 gal/h per kW for idle, urban, suburban, highway. NET COOLING AT A, Btu/h, dry-bulb cooling plus condensate x 1,061 Btu/lb. Belt: 52,000, 66,900, 84,200, 98,800. Electric: 80,400, 84,200, 86,100, 87,500. Ratios 155%, 126%, 102%, 88.5%. Uncorrected ratios 170%, 139%, 113%, 97%. At B and C both systems deliver about 52,000 and 26,000. Using condensate only for Phase 2 and probes for Phase 1 gives nearly the same answer. GUARANTEE 5.1. Weighted belt 0.862, electric adjusted to equal cooling 0.471, reduction 45.3%, met. About 38% if the penalty is counted. About 57% with no battery correction. GUARANTEE 5.2 not met at highway only. GUARANTEE 5.3: average 344 gal (total 12,023 for 35 coaches), not met. ANNUAL METHOD. For each coach and mode, hours in each temperature band above 60 F x (belt minus electric A/C fuel interpolated at the band midpoint), minus all engine hours x penalty. Average cooling saving 525, penalty 182, net 344. Holding the end values flat outside 65 to 95 F gives 342. NET BY COACH: 2201 478, 2202 480, 2203 479, 2204 415, 2205 481, 2207 422, 2208 460, 2209 475, 2210 441, 2211 387, 2212 430, 2214 436, 2215 147, 2216 151, 2218 464, 2219 458, 2220 453, 2221 420, 2222 429, 2223 302, 2224 279, 2226 263, 2227 287, 2228 276, 2229 287, 2230 276, 2232 234, 2233 234, 2234 236, 2235 258, 2236 257, 2237 240, 2239 230, 2241 241, 2243 215. Garage averages: Scranton 406, Hazleton 350, Mount Pocono 238. WRONG AVERAGES AND WHAT THEY SHOW: about 653, real hours but no corrections and no penalty; about 601, the same with the uncorrected penalty; about 525, penalty missed; about 477, fuel energy missed; about 469, battery missed; about 365, belt-off runs averaged in. STEPS FROM 732: hours and modes -79 gives 653; battery -124 gives 529; fuel energy on A/C fuel -4 gives 525; penalty -182 gives 344 (rounded). The humidity error does not affect annual gallons, only guarantees 5.1 and 5.2. RECOMMENDATION: convert the 15 coaches in c9, saving about 6,760 gal a year in total. Hold the seven local coaches. Accept a different choice on the local group if it treats them as one borderline group and gives a reason. Accept 2204 or 2212 only if the report points out the retirement date and gives a reason. UNCERTAINTY. Scatter alone gives about +/-25 gal (90%) on the average and about +/-40 on a highway coach. A 0.1% error in relative fuel energy moves the average by about 18 gal, but the belt-off runs support the correction at highway speed independently. The 15 coaches stay above 300 and the resort coaches below it within these ranges.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Battery energy. In Phase 2 the 48 V pack was shore-charged before each set of A/C-on runs, then discharged during repeats 1 and 2 (PACK\_V x PACK\_A in the Phase 2 log; pack SOC on the run sheets; controller behaviour in the conversion description). The engine did not supply all the cooling energy. Fuel climbs from repeat 1 to repeat 3, which can be mistaken for scatter. A professional corrects to zero net battery energy. The usual hybrid-vehicle test rule that ignores battery change under 1% of total fuel energy must not be used as an excuse: the A/C effect is itself a small part of total fuel, and here the correction is worth about 124 gal a year.
- Fuel energy. Both fuels are labelled ULSD No. 2, but the certificates show Phase 1 fuel with 10.2% biodiesel and about 0.8% less energy per gallon. At a highway rate of about 9.5 gal/h that is about 0.07 gal/h, nearly the size of the generator penalty. Uncorrected, highway A/C-off fuel is 9.448 and 9.462 gal/h, which looks like proof that nothing changed.
- Generator penalty. The new generator has no clutch and turns whenever the engine runs (conversion description, section 3). Subtracting each phase's own A/C-off fuel, as guarantee 5.1 and Corvane do, removes this penalty from view. It applies to all 3,000 or so engine hours a year, while cooling runs only above 60 F. It must be worked out from the A/C-off runs, fuel certificates and engine hours together.
- Belt-off runs. P2-19 to P2-21 are listed as highway A/C-off runs, but the remarks say the generator belt was off. Averaging them in cuts the penalty by about half. Used properly, they are a direct check on the generator penalty and on the fuel-energy correction.
- Humidity probe. The Phase 2 supply probe RH-09 passed calibration, but its error grows with humidity and it was never checked above 57.6%. True supply air humidity is about 78% to 88%. Weighed condensate on the run sheets exposes the error. It moves the highway cooling result from 97% (pass) to about 88.5% (fail) and inflates the guarantee 5.1 result from about 45% to about 51%.
- Garage averages and borderline coaches. Hazleton's average passes 300 gal but hides five express coaches near 445 and seven local coaches near 282. The local group lies within test uncertainty of 300. Two Scranton coaches pass on fuel but retire in 2026.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Phase 2 A/C fuel is corrected for energy drawn from the 48 V battery pack. | States that the pack was discharging in most Phase 2 A/C-on runs (average about 1.5 kW at Condition A, 1.2 at B, 0.75 at C; nearly zero in every third repeat), so engine fuel understates the true use. Corrects to zero net pack energy. Accept any sound method: fitting fuel against pack energy (slope about 0.09 to 0.11 gal/h per kW), fuel per generator kWh, or using only the balanced third repeats. Corrected Phase 2 A/C fuel within 0.03 gal/h of: Highway A/B/C 0.96/0.48/0.27; Idle 0.92/0.51/0.30. |
| c2 | 12 | Fuel from the two phases is compared on equal energy content, not only equal volume. | Uses the net heat of combustion on the two certificates with density (18,176 Btu/lb x 7.124 lb/gal against 18,452 x 7.071). Phase 2 fuel holds about 0.8% more energy per gallon (about 1.5% per pound), so Phase 2 gallons are raised by about 0.8%. Explains that without this the two A/C-off baselines look nearly equal and a real fuel penalty is hidden. Gross heating values give almost the same ratio and are acceptable. |
| c3 | 12 | The year-round fuel penalty of the new generator is found, measured and charged to all engine hours. | Compares corrected A/C-off fuel between phases and finds the converted coach burns more with A/C off: about 0.03 gal/h idle, 0.04 urban, 0.07 suburban, 0.09 highway (each within 0.02). Attributes it to the belt-driven 48 V generator and live electronics, and applies it to every engine hour including those below 60 F. Average about 180 gal per coach per year (accept 150 to 215). |
| c4 | 5 | The three generator-belt-off runs (P2-19, P2-20, P2-21) are handled and used correctly. | Keeps them out of the Phase 2 highway A/C-off average and uses them as evidence: with the belt off, fuel (about 9.46 gal/h after energy correction) returns to the Phase 1 level (9.45), against 9.53 with the belt on. This shows the penalty comes from the generator and not from drift between phases. |
| c5 | 11 | The faulty Phase 2 supply humidity readings are detected and cooling capacity is corrected. | Shows that moisture removal from the humidity probes agrees with weighed condensate in Phase 1 (within about 3% on average, up to 11% in single light-load runs) but is 34% to 73% too high in Phase 2. Concludes probe RH-09 reads low in near-saturated air, citing its growing calibration error (-0.2, -1.3, -3.1 %RH) with no check above 57.6%. Recomputes latent cooling from condensate or an equivalent correction. Phase 2 Condition A cooling about 80,400 idle, 84,200 urban, 86,100 suburban, 87,500 highway Btu/h (each within 3%). |
| c6 | 6 | Each guarantee is reported met or not met with the correct figure. | 5.1 A/C fuel: MET, about 45% reduction against 40% (accept 43% to 48%). 5.2 Cooling: NOT MET, because highway is about 88% to 90% of belt drive against 95%; the other modes pass (about 155% idle, 126% urban, 102% suburban). 5.3 Annual fuel: NOT MET, about 344 gal against 400 (accept 315 to 375). |
| c7 | 9 | Annual net saving is right for the individual coaches and the 35-coach average. | Uses each coach's hours by mode and temperature, with fuel rates interpolated between 65, 80 and 95 F, and leaves out unit 2217. Average about 344 gal (accept 315 to 375). Group averages within 30 gal of: New York line 461, Philadelphia line 424, I-81/I-78 express 445, local and college 282, resort shuttle 238, spares 149. All 35 coaches listed. |
| c8 | 6 | The gap between Corvane's 732 gallons and the worker's figure is broken down by cause in gallons. | A step-by-step account from 732 to about 344 that adds up. Expected steps: Moosic Ridge's real hours and modes instead of standard weights and 1,500 hours, about -79; battery energy, about -124; fuel energy on A/C fuel, about -4; generator penalty, about -182. A different order is fine, for example penalty as first measured -52 and fuel energy -133. Each step within about 25 gal. |
| c9 | 7 | The list of coaches to convert is right and reasoned coach by coach. | Recommends these 15: 2201, 2202, 2203, 2205, 2207, 2208, 2209, 2210, 2211, 2214, 2218, 2219, 2220, 2221, 2222. Leaves out 2204 and 2212 because they retire in October and December 2026 although they pass 300 gal. Leaves out spares 2215 and 2216 and the resort shuttles. Shows that a garage average misleads: Hazleton averages about 350 but splits into about 445 and 282. |
| c10 | 3 | The seven Hazleton local coaches are treated as a borderline group, not split by a few gallons. | Says units 2223, 2224, 2226, 2227, 2228, 2229 and 2230 (about 263 to 302 gal) lie too close to 300 for the test to separate, and gives one clear recommendation for the group, such as hold, with the reason. Does not present 2223 at about 301 as a clear pass. |
| c11 | 5 | Uncertainty is given as numbers, from test evidence, and tied to the conclusions. | Gives a range for the annual figure, roughly +/-25 to +/-60 gal per coach, based on repeat scatter and fuel energy or other instrument error. Says what it does to the conclusions: which verdicts and coaches are firm and which are close. Notes that the A/C effect is a small difference between two large fuel readings, or shows this in the calculation. |
| c12 | 5 | The report explains what the guarantee results mean in service, beyond met or not met. | Makes both points. (1) The highway cooling shortfall is a contract failure but about 87,500 Btu/h still exceeds the coach's 82,000 Btu/h design load, while idle cooling rises from about 52,000, which is below that load, to about 80,000. (2) Guarantee 5.1 compares each phase with its own A/C-off fuel, so it leaves out the generator penalty; counting it gives about 38%. |
| c13 | 5 | A non-technical manager can decide from the first page of the report. | Page one gives all four answers: three verdicts, annual saving with range, why Corvane's figure is too high, and the unit numbers to convert. Plain words, technical terms explained where used, at most six pages, with at least one clear chart or table showing the 732-to-344 steps or savings by coach. Tone to Corvane is factual. |
| c14 | 3 | The workbook lets an outside engineer trace a reported number back to test runs. | Pick the average annual saving. It can be followed through live formulas or clearly labelled steps to run-by-run fuel with run numbers. Void run P1-17 is left out and the refill in P1-34 is handled (about 25 lb used in 20 min, not a negative figure), both noted. Workbook and report figures agree. |

Fatal mistakes:

- Endorses Corvane's 732 gallons per coach, or an average annual saving above 600 gallons, as the finding.
- Reports all three guarantees as met.
- Recommends converting all or nearly all of the 35 coaches on the basis that they clear 300 gallons.
- Uses invented test data, or results that cannot be connected to the supplied runs.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
