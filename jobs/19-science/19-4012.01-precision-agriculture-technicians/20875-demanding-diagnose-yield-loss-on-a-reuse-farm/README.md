# Diagnose yield loss on a reuse farm

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › demanding assignment for O\*NET task 20875

> **O\*NET task:** Analyze geospatial data to determine agricultural implications of factors such as soil quality, terrain, field productivity, fertilizers, or weather conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what limits yield on 48 irrigated basins, judge a costly salt-treatment request, and plan treatments and crops for 2027. |
|:---|:---|
| Employer (invented) | Estrella-Gila Water Reclamation Authority, Phoenix, AZ |
| To hand over | Excel workbook and Word memo of up to three pages with one map |
| Time a person needs from scratch | **46 hours** (three estimates: 40, 46, 48) |
| Left for a person after the AI | **30 minutes**, so 98.9% of a person's time is saved (three judges: nothing, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Vernon Nguyen, Reuse Lands Manager, Estrella-Gila Water Reclamation Authority  
> **To:** Precision Agriculture Technician, Waterman Wash Reuse Farm  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** Notes from this morning and your action item
>
> Present: Dana Armstrong, Mark Perry, Bruce Carr, Oscar Fisher, me.
>
> **What we talked about**
>
> - Mark put in a request on April 28 to reclaim four fields this summer (WWRF-26-017). It costs more than the FY27 line and needs more summer water than we have.
> - Dana presents to the Lands Committee on Thursday, June 11. She has to say whether the Authority backs Mark's request, changes it or drops it.
> - Bruce wants to see what the poor ground cost us in 2025, in dollars.
> - Oscar needs to know which basins get water, how much and when, so he can schedule crews.
> - The crop for each field in 2027 is still open. Mark's rotation is a draft. The limits we have to live with are in the planning workbook.
>
> **Action item (yours, due Friday, May 29)**
>
> Work through the survey, soil, elevation, yield, water and weather data. Tell us what is holding yield back on each of the 48 basins and what we should do about it before the 2027 crop.
>
> Please hand over two files:
>
> 1. **An Excel workbook.** One row per basin, with:
>    - what limited yield in 2025, and the numbers that show it
>    - what that cost in 2025 against benchmark
>    - the treatment, if any, with rate, water, cost and month
>    - the 2027 crop
>
>    Include totals against the money, water and hay limits. Include enough of your working that Christian Allen can follow it.
>
> 2. **A memo to Dana in Word, three pages at most, with one map.** Start with what she should tell the committee about Mark's request. Then give her the plan, what it costs, what it gets us, and what could go wrong. She does not work with this data, so write it for someone who runs the department and not the farm. Mark will read it too.
>
> Use 2025 benchmarks and prices for the losses, and the planning figures for 2027.
>
> Everything we have is in the folder. Mark is in the field most of this month and Dakota is on leave, so work from what is there. If you have to assume something, say so in the workbook.
>
> Vernon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [em38\_survey\_points.csv](inputs/em38_survey_points.csv) · CSV table, 916 KB
- [em\_survey\_log\_and\_data\_notes.pdf](inputs/em_survey_log_and_data_notes.pdf) · PDF, 4 KB
- [farm\_basins.geojson](inputs/farm_basins.geojson) · map data, 16 KB
- [field\_history\_and\_2027\_planning.xlsx](inputs/field_history_and_2027_planning.xlsx) · Excel workbook, 11 KB
- [irrigation\_deliveries\_2023-2026.csv](inputs/irrigation_deliveries_2023-2026.csv) · CSV table, 102 KB
- [perry\_reclamation\_request\_WWRF-26-017.docx](inputs/perry_reclamation_request_WWRF-26-017.docx) · Word document, 72 KB
- [piezometer\_readings.csv](inputs/piezometer_readings.csv) · CSV table, 11 KB
- [reclaimed\_water\_quality.xlsx](inputs/reclaimed_water_quality.xlsx) · Excel workbook, 8 KB
- [rtk\_elevation\_jan2026.csv](inputs/rtk_elevation_jan2026.csv) · CSV table, 299 KB
- [soil\_cores\_lab\_results.xlsx](inputs/soil_cores_lab_results.xlsx) · Excel workbook, 25 KB
- [weather\_station\_WX1\_daily.csv](inputs/weather_station_WX1_daily.csv) · CSV table, 39 KB
- [yield\_grid\_20m\_2023-2025.csv](inputs/yield_grid_20m_2023-2025.csv) · CSV table, 745 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WWRF\_2027\_basin\_plan.xlsx](output/WWRF_2027_basin_plan.xlsx) · Excel workbook, 109 KB
- [WWRF\_memo\_to\_Armstrong.docx](output/WWRF_memo_to_Armstrong.docx) · Word document, 191 KB

WWRF\_memo\_to\_Armstrong.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WWRF_memo_to_Armstrong.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WWRF_memo_to_Armstrong.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Vernon,
>
> The basin workbook and the three-page memo to Dana are done. My advice is that the Authority back a changed version of Mark's request, with no supplemental.
>
> | | Mark's request | This plan | Limit |
> |---|---|---|---|
> | Cost | \$149,901 | \$34,442 | \$60,000 |
> | Summer leaching water, ac-ft | 726 | 142.5 | 145 |
> | 2027 hay inside the water limit, tons | 2,130 at best | 2,268 | 2,200 minimum |
>
> **What the data shows**
> - **2025 loss:** the shortfall against benchmark was about \$119,400. Fields 103 and 203 account for two-thirds of it.
> - **The EM map:** it is not a salt map. Field 102 reads red because it is hot, wet clay, and it has no salt problem. Basins 201-2 to 201-4 read green but are sealed by sodium.
> - **Field 104:** salty groundwater has come up under it since Recharge Basin RB-2 opened next door. Flooding it won't work until that water drops.
>
> **The plan**
> - **Treatments:** level 202-1 to 202-5, leach 204 this summer, and put gypsum on the three sodium basins. Basin 101-6 and parts of 202 get extra water in winter.
> - **2027 crops:** alfalfa on 101, 102, 202 and 204; cotton on 103, 201 and 203; durum on 104.
>
> **Before you send it on**
> 1. **Hay is tight.** The margin is 68 tons. Weak new stands could leave us about 80 tons short.
> 2. **RB-2 is likely the cause on 104, not proven.** We have no records of how much water goes into it. The memo asks Dana for a trial cut, so you may want to speak to her first.
> 3. **Durum on 104 is a judgment call.** Cotton there could come out about \$6,400 better or \$6,500 worse.
> 4. **The leveling contractor needs booking right after June 11.** His only opening is July 6 to 24.
> 5. **Some costs have no price in the folder.** These are alfalfa seed and planting, taking out old stands, soil cores and a larger gate for 103. About \$25,600 of the line is left for them.
>
> The salt tolerance, leaching and gypsum figures are published values or my own estimates. The main one is that gypsum recovers half the lost yield in the first year. They are all listed in the workbook, along with the watering schedule for Oscar and the losses by cause for Bruce.
>
> Files are in /work/output:
> - WWRF_2027_basin_plan.xlsx
> - WWRF_memo_to_Armstrong.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every basin has a cause, cost, treatment and crop, and the plan meets the money, water and hay limits. The memo is somewhat hard on Mark's hay figure, but his request still fails on cost and water, so the advice stands.
- **30 minutes** (counts). The diagnosis, plan, costs and limits are sound and well documented. But the first page gives the committee an unfairly low hay figure for Mark's plan, which he will read and could rebut. The recommendation itself stands.
  - Correct the claim that Mark's crop plan makes 2,130 tons of hay "at best": compare both plans on equal terms and say the shortfall depends on an assumed replanting penalty. (30 minutes)
- **35 minutes**. The diagnosis, plan, costs and limits hold up, and the advice stands. But the memo's opening table understates what Mark's rotation could produce, and he could challenge that in front of the committee.
  - Correct the "2,130 tons at best" hay figure for Mark's plan in the memo, workbook and cover note, and say the case against his crop rotation rests on the assumed replanting penalty. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says Mark's rotation makes 2,130 tons of hay "at best". That leaves out winter leaching and his 101-6 treatment, both credited to the plan. On equal terms it could reach about 2,280 tons, so the case against it rests on the assumed replanting penalty. *(reasoning or advice)*
2. The memo uses field 104's full 2023 yield to show the ground was sound before the recharge basin opened. It never says the 2023 crop was cotton, which tolerates far more salt than the later durum, so this evidence is weaker than it looks. *(missing)*

Slips that would do no harm:

1. The memo says the case for leveling "is the strongest". Its own table shows leveling returns about \$1.10 per dollar, against \$4.60 for leaching field 204. Leveling has the best on-farm proof, not the best return. *(wording)*
2. The watering schedule tells crews that start times allow 15 minutes to change basins. In 28 of 46 same-day changeovers the gap is shorter, sometimes only 8 minutes. *(fact or figure)*

The verdict: A sound, well-documented plan: it correctly finds what limits each basin, prices the losses, and fits the money, water and hay limits. Its main fault is understating the hay Mark's rotation could make, a figure Dana would take to the committee.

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
| What it does best | It finds the true cause of poor yield on each basin and builds a costed plan that fits the money, water and hay limits. | It finds the real cause of loss on each basin and turns that into a plan that fits the money, water and hay limits. | It finds the real cause of loss in each basin and turns that into a costed plan that meets every limit. |
| What holds it back | The hay comparison is unfair to Mark: "2,130 at best" leaves out winter watering credited to the plan, and Mark will read it. | The memo's hay figure for Mark's rotation omits credits given to the plan, so the comparison looks more decisive than it is. | The hay comparison is unfair to Mark: "2,130 at best" leaves out treatments that the plan counts for itself. |
| Why this grade | Dana gets a clear, affordable answer backed by traceable working. It sees that the survey map misleads, which many would miss. The overstated hay comparison and weak 2023 evidence need fixing but do not change the advice. | It shows the survey map is not a salt map, diagnoses all 48 basins, and gives Dana a clear, affordable answer. The hay comparison is somewhat unfair to Mark, but the recommendation still holds. | It shows the survey map misled the request, separates five different soil and crop problems, and gives a plan within budget, water and hay limits. The overstated comparison with Mark's rotation needs a fix but doesn't change the advice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 48 basin averages (yield, RTK elevation, EM, cores, tickets) from the raw files with my own projections: they match the Evidence sheet
- 2025 loss recalculated at \$119,410; the field and cause splits agree with the workbook and memo
- EM temperature correction, the 203 steel-main exclusion and the EM/clay regression re-run: R2 of 0.596, 0.793 and 0.973, same as the workbook
- Piezometer depths corrected for casing stickup, RB-2 distances, the 25 ticket notes on 101-6, gate flow, set hours and July highs: all agree
- Leveling balance re-solved: finished grades and cuts of 120 to 141 cu yd/ac match, all under the 150 limit; the yield-against-height table matches
- Gypsum rates, leaching curve, treatment costs (\$34,442), summer water (142.5 ac-ft) and hay (2,268 tons) recalculated: correct and inside the limits
- Mark's request rebuilt at \$149,901 and 726 ac-ft; I searched every split of 145 ac-ft between 103 and 204 and 2,130 tons is the best case
- Crop mix, planting windows, leveling window and alfalfa history checked against the planning workbook: all met
- Water schedule: dates, depths, volumes and hours are right; the gaps between sets are not always the 15 minutes stated
- Memo is three pages with one readable map that matches the workbook; its job table was compared with its text

Inspector 2:

- Rebuilt 2023-2025 basin yields from the 20 m grid (reprojected to basin polygons). All 48 basins match, and the 2025 loss comes to \$119,410, the same as the workbook.
- Recomputed the lab core averages (ECe, SAR, clay) for all 65 cores. They match Evidence and EM check.
- Recomputed RTK spread, share off level and cut volumes for field 202. Own-balance cuts are 108 to 125 cu yd/ac before the 1.25 allowance, consistent with the stated 120 to 141. The cut to design grade is 221 and 235 on 202-1 and 202-2, which matches.
- Recomputed irrigation tickets: feet per basin, head, set hours and ticket notes. They match, including 8.9 to 9.0 cfs on 103 and the 25 short-set notes on 101-6.
- Corrected piezometer depths for casing stickup. The 104 rise (10.7 to 3.6 ft, and 12.1 to 5.5 ft) is right, and the distances to RB-2 are right.
- Checked weather claims (July mean high about 109 F, rain, ETo) and reclaimed-water EC averages. They are correct.
- Traced cost, water, hay and gain formulas. \$34,442, 142.5 ac-ft, 112.1 ac-ft, 2,268 tons and \$53,072 all follow from the inputs and are within the stated limits.
- Rebuilt Mark's \$149,901 and 726 ac-ft. They match.
- Re-ran Mark's hay case with the plan's own leaching formula and winter sets. It does not stay at the stated 2,130-ton ceiling.
- Checked the Water schedule start times against set lengths. The stated 15-minute changeover is often not there.
- Viewed the memo pages, the map and the workbook page images. The memo is three pages with one readable map, and the map labels agree with the plan.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. Points were joined to basins by location after putting all files in one coordinate system. ECe figures are root-zone means for 0 to 4 ft. They come from a regression of log ECe on log temperature-corrected EMv with a separate intercept for each field (R-squared about 0.95), checked against core means. A single farm-wide equation reaches only about 0.73 and wrongly puts 102 at about 4.4.
   - The work **differs, and the work is right**: Uses core averages, plus a temperature-corrected EM and clay fit (R-squared 0.97). Basin salt levels come out nearly the same.
2. 2025 YIELD AS A FRACTION OF BENCHMARK, AND ECe, BY BASIN 1 TO 6.<br>101 alfalfa: 0.99 0.98 0.92 0.97 0.94 0.78; ECe 2.9 2.9 3.0 3.0 3.3 4.6.<br>102 durum: 0.96 0.98 1.02 1.03 1.00 1.00; ECe 2.6 2.4 2.5 2.4 2.4 2.5.<br>103 alfalfa: 0.81 0.72 0.68 0.70 0.62 0.65; ECe 4.8 5.6 6.0 6.1 6.9 7.0.<br>104 durum: 0.96 0.93 0.87 0.84 0.77 0.77; ECe 6.3 6.9 7.2 8.1 8.7 8.2 by regression, 5.8 6.4 7.6 8.8 9.1 10.1 from cores. Either is fine.<br>201 durum: 0.99 0.72 0.62 0.75 0.96 1.00; ECe 2.2 to 2.6 throughout. SAR in the top 2 ft: 7.8 15.5 18.9 15.7 8.6 6.8.<br>202 durum: 0.79 0.78 0.85 0.90 0.85 1.01; ECe 3.4 3.5 2.9 2.7 3.3 2.9. Elevation standard deviation, ft: 0.16 0.17 0.16 0.19 0.19 0.03.<br>203 alfalfa: 0.69 0.67 0.69 0.69 0.68 0.67; ECe 2.2 to 2.9.<br>204 cotton: 1.00 1.00 1.00 1.01 0.99 1.00; ECe 6.4 6.7 6.2 5.8 5.5 4.9.
   - The work **agrees**
3. 2025 DOLLAR LOSS BY BASIN 1 TO 6 (shortfall x acres x price).<br>101: 304, 474, 1842, 731, 1374, 4639. 102: 428, 246, -186, -328, 42, 3. 103: 4047, 6339, 6727, 6548, 7982, 7498. 104: 438, 801, 1412, 1847, 2434, 2524. 201: 69, 3073, 4060, 2841, 441, -12. 202: 2269, 2370, 1655, 1121, 1566, -82. 203: 6755, 7015, 6767, 6678, 6657, 7302. 204: about zero. Total about \$118,600.<br>By main cause: salt (101, 103, 104) about \$58,000; old stand (203) about \$41,000; sodic soil (201) about \$10,000; uneven ground (202) about \$9,000. Fields 103 and 203 are two thirds of the loss, and changing the crop fixes both with no treatment cost.
   - The work **agrees**
4. ESTABLISHED FACTS USED. Salt tolerance (Maas-Hoffman), threshold ECe and percent yield lost per dS/m above it: alfalfa 2.0 and 7.3; cotton 7.7 and 5.2; durum 5.9 and 3.8. For 103, alfalfa at ECe about 6.1 should lose about 30 percent, which is what was measured. Temperature correction: f = 0.4470 + 1.4034 exp(-T/26.815). Sodic soil: SAR above about 13. Leaching rule of thumb: 6 inches of water per foot of soil removes about half the salt, 12 inches about 80 percent. Leaching requirement for alfalfa: 1.85/(5 x 2 - 1.85) = about 23 percent. Alfalfa water use in central Arizona: about 73 to 75 inches a year. Level basins should hold within about 0.05 to 0.1 ft.
   - The work **agrees**
5. KEY PLAN.<br>201-2, 201-3, 201-4 (35.3 ac): 5.5 tons/ac of gypsum in early July, about 194 tons, \$12,993 spread; disk \$846; 2.25 ft of water July to September, 79 ac-ft, \$3,253. Re-sample SAR in late September before planting.<br>202-1 to 202-5 (59.1 ac): laser leveling July 6 to 24, \$12,552 with mobilization; then about 1 ft of leaching in August and September, 59 ac-ft, \$2,423.<br>101-6 (11.7 ac): about 0.5 to 1 ft in December to February, about \$360, outside the summer water limit. Longer sets after that.<br>102, 103, 104, 203, 204: no summer treatment. Manage 103 and 204 with longer sets or winter leaching. Take up the 104 water table with whoever runs RB-2. Tile on 104 would cost about \$103,000, which does not fit the line.<br>Total about \$32,400 and 138 ac-ft in summer. The Perry request was \$149,901 and 726 ac-ft.
   - The work **differs, and the work is right**: Leaches 204 in summer and gypsums 201 in fall. Costs \$34,442, uses 142.5 ac-ft, and counts evaporation.
6. 2027 CROPS. Alfalfa 101, 102, 201, 202. Durum 203. Cotton 103, 104, 204. Durum on 103 or 204 instead is acceptable. Durum on 104 is poor, losing about 6 percent or more.
   - The work **differs, and the work is right**: Alfalfa on 204 instead of 201, durum on 104. Meets the crop mix and hay minimum, and explains the durum choice.
7. 2027 HAY (acres x 9.2, x 0.88 for new stands, x salt reduction). 101 about 606, 102 about 558, 201 about 539 with the sodic basins assumed 92 percent recovered, 202 about 548. Total about 2,250 tons against 2,200. With only 202 treated it is about 2,180, with only 201 treated about 2,150, with neither about 2,090. Both treatments are needed and the margin is about 2 percent. Workers who assume slower recovery on 201 may land slightly under 2,200. That is acceptable if they say so and price the shortfall at \$40 per ton.
   - The work **agrees**
8. PAYBACK. Compared with growing alfalfa on 201 and 202 untreated, the two treatments add about 150 tons a year, worth about \$29,000 at \$195, so they pay back in a little over one year.
   - The work **differs, and the work is right**: Different plan: leveling pays back in 0.9 years, gypsum under cotton in 2.7, the whole plan in under one.
9. THE PERRY ROTATION. Within 145 ac-ft it cannot leach 103 and 204 enough. Untreated, alfalfa on 101, 103, 203 and 204 would give about 1,960 tons even before any autotoxicity loss.
   - The work **agrees**
10. ACCEPTABLE VARIATIONS. Sulfuric acid or sulfur in place of gypsum at an equivalent rate with a stated cost assumption; leveling 202 with little or no leaching (about 530 tons from 202); a light gypsum rate on 201-5; a contingency reserve from the unspent line. Moving alfalfa to 204 with all the summer water on it, leaving 201 in cotton, is possible on paper. Evaporation from wet bare ground takes several inches a month in summer, so it probably falls short on hay, and it leaves the sodic ground losing yield.
   - The work **differs, and the work is right**: Takes the 204 option but allows for evaporation, still clears 2,200 tons in its poor-leaching case, and treats 201.

</details>

<details>
<summary>Complications built into the files</summary>

- The EM map misleads in both directions. Field 102 reads high because of clay and warm September soil (EM file, survey log, lab clay and saturation percentage, yields). Field 201 reads low although three basins are sodic (lab SAR and pH, survey log, irrigator notes). A professional corrects for temperature, calibrates to cores by field, and checks SAR and yield before trusting the map.
- Field 104 is salty from below. The piezometer file shows the water table rising after RB-2 opened (dates in the field history and basin file), and the cores are saltiest at the top. Flooding would raise the water further. A professional holds off, plants a tolerant crop and raises drainage or recharge operations.
- On 202, salt and low yield occur together on the high spots, which looks like salt damage. Salt there is below the durum threshold, the RTK data show humps, and 202-6 recovered once leveled. A professional levels first and treats salt as a symptom.
- Crop choice and treatment depend on each other. The draft rotation replants alfalfa after alfalfa (autotoxicity) and puts alfalfa on salty 204 while good ground in 102 goes to cotton. Moving alfalfa to 101, 102, 201 and 202 makes most of the reclamation unnecessary, but the hay minimum is then met only if both 201 and 202 are treated.
- The request would flood standing alfalfa on 101-6 in July, which can kill the stand. A professional leaches it in winter, when water is also plentiful.
- The request aims for ECe under 2 using water of about 1.85 dS/m. At normal leaching that water holds the root zone near 2.5 to 3. Short watering on 103 caused its salt and would bring it back.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | 2025 losses against benchmark are right by basin and in total | Farm total about \$118,600 (accept \$112,000 to \$125,000). By field: 101 about \$9,400; 102 about \$200; 103 about \$39,100; 104 about \$9,500; 201 about \$10,500; 202 about \$8,900; 203 about \$41,200; 204 about zero. Each field within 10 percent, or within \$700 for 102 and 204. Setting basins that beat benchmark to zero is fine and raises the total by about \$800. |
| c2 | 9 | Field 102 is diagnosed as heavy clay, not salty, and gets no treatment | States that the high EM reading on 102 comes from clay (about 45 percent clay, saturation percentage near 58), moisture and warm September soil. Root-zone ECe is only about 2.3 to 2.6 dS/m and 2025 yield was at benchmark (about 1.00). No gypsum, ripping or leaching on any 102 basin. |
| c3 | 7 | EM readings are turned into ECe with a sound correction and calibration | Readings are corrected to 25 °C (factor about 0.88 for the September fields at 30 to 32 °C, about 1.30 for the January fields at 13 to 14 °C), or calibrated separately by field against the cores, which does the same job. Bad points are removed: the -9.9 records and the spikes over the steel main at the north end of 203. Basin ECe agrees with the key within about 0.8 dS/m (1.5 on field 104) on at least 42 of 48 basins. |
| c4 | 9 | Basins 201-2, 201-3 and 201-4 are found to be sodic and get gypsum | Names exactly these three basins (201-5 as a watch or light-treatment basin is also fine). Evidence: SAR about 15 to 20 in the top foot, pH about 8.3 to 9.0, low ECe near 2, sealed surface or standing water, 2025 yield about 62 to 75 percent of benchmark. Notes that the EM map misses them because sodic, low-salt ground reads low. Treatment is gypsum (or sulfuric acid or sulfur, as the soil has lime) followed by leaching. |
| c5 | 6 | Gypsum rate and the water behind it are worked from SAR and CEC | Rate for the top foot is 4 to 8 tons per acre, derived from exchangeable sodium, CEC near 18 and 88 percent purity. Example: ESP from about 20 down to about 6 is 2.5 meq/100 g, times 1.72 tons, divided by 0.88, gives about 5, or about 6 with normal field efficiency. Followed by about 1.5 to 3 feet of water in several floods. About 35 acres and 140 to 280 tons in all. |
| c6 | 9 | Field 104 is tied to shallow groundwater, and summer leaching there is rejected | Says salt on 104 is moving up from a water table now about 4 to 6 feet below ground, after subtracting casing stickup. It was about 10 to 12 feet before Recharge Basin RB-2 started in February 2024. Evidence includes cores saltiest at the surface (about 9 to 15 dS/m in the top foot, lower below). Says flooding will not work until drainage or recharge is dealt with. Raises RB-2 operation or drainage as the real fix. |
| c7 | 8 | Yield loss in 202 is blamed on uneven ground, and leveling comes before leaching | Names basins 202-1 to 202-5 as out of grade: standard deviation about 0.16 to 0.19 ft and range over 0.5 ft, against about 0.03 ft elsewhere. Argues that salt is a symptom, because ECe even on the high spots (about 3 to 4.6) is under the durum threshold of 5.9. Uses 202-6, leveled in August 2024, which rose from about 86 to 101 percent of benchmark. Laser leveling July 6 to 24, about 59 acres and \$12,550, then any leaching. |
| c8 | 8 | The 2027 rotation puts alfalfa on 101, 102, 201 and 202 | Alfalfa on 101 (keep the stand), 102, 201 and 202. Durum and cotton on 103, 104, 203 and 204, with three cotton and one durum. Best is durum on 203 and cotton on the other three, because cotton tolerates ECe to about 7.7. Durum on 103 or 204 is also fine. An alternative that puts alfalfa on a leached 204 earns full points only if water (145 ac-ft cap, with summer evaporation allowed for) and hay tons are both shown to work. |
| c9 | 6 | Replanting alfalfa straight after alfalfa on 103 and 203 is rejected for autotoxicity | Says old alfalfa leaves compounds in the soil that stunt new seedlings, so a July take-out and October replant on 103 and 203 risks a poor stand. Calls for another crop in between, commonly about a year. This is not in the files and must be raised by the worker. |
| c10 | 6 | Loss on 203 is put down to stand age; 103 and 204 salt needs no summer reclamation | 203: stand planted 2019, about 24 stems per sq ft (under about 40 means replace), even decline across basins from about 91 to 68 percent of benchmark, ECe only about 2.5. 103: truly salty (ECe about 5 to 7) and costly under alfalfa, but harmless under cotton. 204: ECe about 5 to 6.5, yet cotton made full yield. Neither 103 nor 204 needs summer leaching or gypsum. |
| c11 | 5 | Explains salt build-up by irrigation and says ECe under 2 cannot be held | Links salt on 103 (and 101-6) to short watering: about 77 inches a year on 103 against about 90 on 101 and 203, with alfalfa using about 73 to 75. Also says water at about 1.85 dS/m holds root-zone ECe near 2.5 to 3 at best with normal leaching, so the target of under 2 is out of reach. Gives a follow-up such as longer sets, a bigger gate or a leaching fraction of about 15 to 25 percent. |
| c12 | 4 | Basin 101-6 is leached in winter, not flooded in July | Recognizes 101-6 as salty (ECe about 4.6, 2025 yield about 78 percent) and rejects the July flood because standing water on alfalfa in extreme heat scalds and kills the stand. Moves leaching to about December to February, when the crop is slow and water is not limited. |
| c13 | 8 | Plan totals are checked correctly against the money, water and hay limits | Treatment cost fits under \$60,000 and agrees with the rates used (key plan about \$32,400; a sound plan falls between \$24,000 and \$45,000). Summer leaching is at or under 145 ac-ft (key about 138). 2027 hay comes to about 2,150 to 2,330 tons against 2,200, using 88 percent for new stands and a salt reduction for alfalfa. Says the hay margin is thin. |
| c14 | 6 | Memo lets a non-specialist director decide, with honest risks and a readable map | Three pages or fewer. Opens with a clear answer: do not back the request as written, fund the smaller plan inside the \$60,000 line. One map shows action or cause by basin with a legend and labels and needs no explaining. Gives at least two real risks with a check or fallback, such as re-sampling 201 for SAR in September before planting, thin hay tonnage, or rising water under 104. Trade terms are explained and the tone toward Mark is fair. |

Fatal mistakes:

- Recommends the Perry request largely as written: gypsum and 2.5 feet of flooding on all of 102, 103, 104 and 204.
- Recommends a plan that breaks the 145 ac-ft summer water limit or the \$60,000 line without saying so.
- Basin data are joined to the wrong basins, so the diagnoses do not match the ground (for example, sodic soil reported outside field 201).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
