# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ARB\_MTBE\_memo.docx

[Open the file](output/ARB_MTBE_memo.docx) · Word document, 455 KB

**MEMO**

**To:** Beverly Williamson, Director of Water and Utilities  
**From:** Eric Singh, Senior Water Resources Engineer  
**Date:** September 25, 2026  
**Subject:** MTBE and the plant wells: what protects them, and our position for October 1

#### The answer

**Neither plan holds. I recommend we do not support the three shallow wells until an old irrigation well on Tract 14 is sealed, and that we do not rely on shutting off W-2 alone.** MTBE is reaching our deep sand down that well, number 11 on Jack Weber's inventory ("Map 11"). It is an open hole through the clay, and it sits 240 ft upstream of where Dos Puentes wants to pump. The plan that holds has three parts:

1.  **Seal Map 11** by January 31, 2027. Dos Puentes does this under its Tract 14 access agreement.

2.  **Rest W-2** from January 1, 2027. Mason is right about this part. W-1, W-3 and later W-4 carry the plant. W-2 returns January 1, 2035 if it samples clean.

3.  **Build one deep interceptor well, IW-1,** on our land at plant grid (5650, 3980), pumping 60 gpm to the City sewer from July 1, 2027 to December 31, 2036. It catches the MTBE that is already in the deep sand.

On this plan the highest MTBE in any well serving the plant is 2.2 ug/L, against William's limit of 5. All four runs go to the end of 2046.

| **Run**                            | **W-1**                        | **W-2**                                                                                        | **W-3**                                                     | **W-4**                                                      | **Holds?** |
|------------------------------------|--------------------------------|------------------------------------------------------------------------------------------------|-------------------------------------------------------------|--------------------------------------------------------------|------------|
| **1. Mason's rates, nothing done** | Not detectable                 | **Over Sep 2027.** Peak 48, Sep 2030. Under again Feb 2046                                     | Not detectable                                              | Not detectable                                               | **No**     |
| **2. Dos Puentes wells as drawn**  | Not detectable                 | **Over Sep 2027.** Peak 70, Dec 2030. Under again Nov 2046                                     | Not detectable                                              | Not detectable                                               | **No**     |
| **3. W-2 off, wait**               | Peak 3.1, Mar 2036. Never over | Off. Sand at the well is over from Jul 2027, peaks at 153 in Apr 2032, still 24 at end of 2046 | **Over Aug 2033.** Peak 8.9, Oct 2036. Under again Apr 2042 | **Over Feb 2034.** Peak 13.7, Sep 2037. Under again Jan 2046 | **No**     |
| **4. Recommended**                 | Peak 0.3, Jun 2033. Never over | Off 2027 to 2034. Sand peaks at 17, Jun 2030. Back on 2035, peak 2.2, Jul 2036                 | Peak 1.0, Apr 2034. Never over                              | Peak 1.4, Jan 2035. Never over                               | **Yes**    |

MTBE in ug/L. "Not detectable" is under 0.2. Yearly values for every well are in the workbook.

**What to say on October 1:** we will support shallow recovery at the Dos Puentes site, in this order. Map 11 is sealed first. The City's 60 gpm goes to IW-1 through 2030. From 2031 Dos Puentes gets half of it for RW-1 to RW-3, and all of it from 2037 if the City renews.

**How sure I am:** very sure of the cause and that W-2 goes over without action, probably between April 2027 and January 2028. Fairly sure that the recommended plan holds. Less sure of exact values at W-3 and W-4. One test of Map 11 before October 1 would settle most of what is left (last page).

#### How the MTBE is getting in

The clay between the two sands is sound. Map 11 goes straight through it. Four separate measurements agree that shallow water is running down the hole at about 12.7 gpm:

- **Water in the casing.** It stands at 79.7 ft, between the shallow sand (87.9) and the deep sand (76.0), and is as salty at 205 ft as at 45 ft. That happens only if shallow water is flowing down the full length.

- **Salt in W-2.** Chloride rose from 527 to 605 mg/L after 2008. W-1 and W-3 have not moved. It takes 12 to 13 gpm of shallow water reaching W-2 to do that.

- **Shallow water levels.** Jin's model read high at every shallow well, worst at MW-7, which is 57 ft from Map 11. Adding the open hole, and changing nothing else, removes the error.

- **MTBE at MW-9D.** It rose from 0.6 to 12.3 ug/L in 19 months while its chloride stayed flat. Water carried down during drilling would have faded. W-2 itself read 0.37 in June and 0.60 in August, its first detections.

(picture: Cross-section showing Map 11 connecting the shallow and deep sands through the clay)

**Figure 1.** West to east slice from the leak to W-2. Jack found Map 11 open to 209 ft, slotted from 52 to 206 ft, with no plugging report.

This also changes how to read two points in the August 28 letter. MW-9S and MW-10 are clean because the plume goes down the hole before it gets to them, and not because it has stopped. I see no sign that the MTBE is breaking down either: TBA, its breakdown product, stays at 1.1 to 1.3 percent of MTBE from the leak to MW-7.

#### The model and how well it fits

I kept Jin's layers, sands, clay and edge levels as they were and reproduced his computed levels to 0.01 ft. I refined the grid to 20 ft around the leak and Map 11, added the open hole, the leak (November 2020 to June 2022, then weakening as MW-1 and MW-2 show) and MTBE movement. I then fitted it to every sample and water level we have, starting from the 2004 wellfield start-up. The code is a 3-D finite-difference program written for this job and checked against known solutions. Everything needed to rerun it is in the zip.

(picture: Four plots of model against measured MTBE and chloride)

**Figure 2.** Model against field data. The W-2 chloride record is 22 years long and tests the travel time from Map 11 to W-2 directly: about four years to first arrival.

| **Check**                                        | **Result**                                                                                                            |
|--------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| **Water levels, 16 monitoring wells and Map 11** | Average error 0.01 ft, typical error 0.05 ft, largest 0.15 ft. Before the open hole was added: 0.67, 0.74 and 1.26 ft |
| **MTBE, 76 detections**                          | Middle value of model over measured is 1.01. 72 of 76 are within a factor of 1.5                                      |
| **MTBE, 149 non-detects**                        | Model is under 0.5 ug/L at 146. The other three are at MW-4, near 1 ug/L                                              |
| **Chloride at W-2, yearly, 2005 to 2026**        | Typical error 2 mg/L on a rise of 78 mg/L                                                                             |

The weakest fit is the first year at MW-6 and MW-7, where levels were still low. It does not affect the plant wells.

#### Runs 1 to 3: why neither plan holds

(picture: Four panels of forecast MTBE for Runs 1 to 4)

**Figure 3.** MTBE at the four plant wells. Dotted lines are the deep sand at a well that is switched off.

**Run 1, nothing done.** W-2 goes over in September 2027. It shields the others by pulling the MTBE to itself, and nothing reaches W-1, W-3 or W-4. But the spec takes W-2 off the header at that point. After that Run 1 turns into Run 3, and W-3 and W-4 go over in 2033 and 2034. Mason's higher rates in 2028 also raise the flow down Map 11 from 13.5 to 20 gpm.

**Run 2, Dos Puentes wells as drawn.** The wells sit downstream of the hole. They slow the flow down it by a quarter to a third, and they also draw the plume to it faster and leave less clean water to dilute it. W-2 peaks higher than if nothing were done, 70 against 48. Running both ideas together is worse still: W-4 peaks at 18.

**Run 3, W-2 off and wait.** It buys about six years. With W-2 off, the MTBE moves on to the other three. From early 2034 both W-3 and W-4 are over, and W-1 alone cannot supply 1,900 gpm. So it does cost us something: two of the three wells the plant would then depend on. The packing shed's well stays clean in every run.

#### Run 4: what to build and do

| **What**          | **Where**                                | **Details**                                                                                                                                                                                                                                                    | **By when**                                         | **Who**                                 |
|-------------------|------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|-----------------------------------------|
| **Test Map 11**   | (4110, 3930)                             | Camera, flow log, MTBE samples at 45 and 150 ft                                                                                                                                                                                                                | Before Oct 1 if the estate agrees; Oct 31 at latest | Dos Puentes, we attend                  |
| **Seal Map 11**   | (4110, 3930)                             | Cement from 209 ft to surface. Pressure-grout behind the casing through the clay (90 to 117 ft), because the slots run through it. About 1,400 gallons of water with MTBE in it will be displaced and must go to the sewer or be hauled. State plugging report | Jan 31, 2027                                        | Dos Puentes                             |
| **Rest W-2**      | W-2                                      | Off the header. Sampled monthly with a small pump, because the main pump's water would have nowhere to go                                                                                                                                                      | Jan 1, 2027                                         | Mason                                   |
| **Pilot borings** | x = 5650, y about 3700 to 4300           | Three deep wells to find the centre of the plume before IW-1 is set                                                                                                                                                                                            | Mar 31, 2027                                        | Us                                      |
| **Build IW-1**    | (5650, 3980), 50 ft inside our west line | Screen both deep sands, about 115 to 200 ft. Steel casing cemented through the clay. 60 gpm, every day                                                                                                                                                         | Pumping Jul 1, 2027, to Dec 31, 2036                | Us; cost to be settled with Dos Puentes |

| **Yearly average, gpm**     | **W-1** | **W-2** | **W-3** | **W-4**   | **Plant total** | **IW-1 to sewer** |
|-----------------------------|---------|---------|---------|-----------|-----------------|-------------------|
| **2027**                    | 575     | off     | 575     | not built | 1,150           | 60 from Jul 1     |
| **2028 to 2034, each year** | 633     | off     | 633     | 633       | 1,900           | 60                |
| **2035 and 2036**           | 475     | 475     | 475     | 475       | 1,900           | 60                |
| **2037 to 2046, each year** | 475     | 475     | 475     | 475       | 1,900           | off               |

(picture: Two maps: the shallow plume with the Dos Puentes wells, and the deep plume with IW-1 and the plant wells)

**Figure 4.** Where the wells are. Colours as in Figure 1. Pilot borings along our west line will confirm the position of IW-1.

**It fits the limits we were given.** Demand is met every year with each well between 250 and 650 gpm. Sewer flow is 60 gpm, MTBE in it peaks at about 190 ug/L against 2,000, and pumping ends with the City's ten-year term. Chloride stays under 610 mg/L against 700. IW-1 is clear of the trailer yard.

**Why all three parts.** Drop one and either a well goes over or the margin goes:

| **Left out**                                               | **Result**                                                                                |
|------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| **No interceptor (seal, W-2 off)**                         | Under 5 on paper, but W-4 reaches 4.7                                                     |
| **No seal (interceptor, W-2 off)**                         | Under 5, W-4 reaches 3.4, but only if the City renews past 2036, and W-2 never comes back |
| **W-2 kept running (seal and interceptor)**                | W-2 over in Oct 2027, peak 9.6, under in Mar 2030                                         |
| **No interceptor, Dos Puentes wells instead, W-2 running** | W-2 over in Sep 2027, peak 29, under in Nov 2030                                          |

**W-2 stays off until 2035** although its sand drops under 5 in 2032. Switched on in 2033 it would pull leftover MTBE back and reach 4.6. It still has to pass William's four clean monthly samples first.

**Sealing leaves the shallow plume for Dos Puentes to clean up.** About 300 kg of MTBE stays in the shallow sand. Untreated, it crosses our west line in late 2036 and is near 2,500 ug/L there by 2046. The plant wells are cased through that sand, but we should not accept it. Their three wells work well once the hole is shut. At 10 gpm each from 2031 and 20 gpm each from 2037, the plume never reaches our line, and the plant wells stay under 2.7. That is Run 4b in the workbook.

#### How sure I am, and what would change my mind

I re-ran everything with 21 other sets of model values that still fit the field data. In Run 1, W-2 goes over between April 2027 and January 2028 and peaks at 44 to 52. In Run 3, W-4 peaks at 12 to 17 and W-3 at 8 to 10. In Run 4 the highest in any working well is 1.8 to 3.4. I also tested Run 4 with things going wrong. Highest MTBE in a well serving the plant:

| **If this happens**                                                   | **Highest, ug/L (limit 5)**       |
|-----------------------------------------------------------------------|-----------------------------------|
| **Seal six months late / a year late**                                | 3.0 / 4.0                         |
| **IW-1 six months late / a year late**                                | 2.6 / 3.2                         |
| **IW-1 130 ft off the centre of the plume, north / south**            | 3.0 / 3.3                         |
| **IW-1 manages only 40 gpm**                                          | 3.2                               |
| **Leak at the site stops weakening**                                  | 2.2, no change                    |
| **Seal and IW-1 both six months late, IW-1 off centre and at 40 gpm** | 5.7 at W-2 after 2035; others 3.5 |
| **2 percent of the flow still gets past the seal**                    | 7.6 at W-2 after 2035; others 1.4 |
| **10 percent gets past, and W-2 is therefore left off**               | 4.0 at W-4                        |

**The seal matters most, and MW-9D will tell us if it is tight.** With a tight seal MW-9D falls under 1 ug/L by the end of 2033. With even 2 percent getting past, it levels off near 11. If it levels off, the hole is re-grouted and W-2 stays off. The other wells stay under the limit either way.

I would change my recommendation if:

- **Map 11 does not behave as I expect.** The test should show 12 to 13 gpm going down and about 1,400 ug/L of MTBE deep in the casing. No downward flow, or no MTBE, means my explanation is wrong and we stop.

- **Shallow levels do not recover after sealing.** MW-7 should rise about 1.2 ft and the other shallow wells 0.5 to 0.9 ft within a few weeks. If not, the seal leaks or there is another open hole.

- **W-2 runs ahead of the forecast.** I expect about 0.9 ug/L on October 1 and 1.5 at year end. At 2.5 we should switch it off that day.

- **The pilot borings put the plume elsewhere,** or W-3 or W-4 passes 2.5 ug/L. IW-1 would then move, or we would ask the City for more flow.

#### What you should know before you commit

- **There is no spare capacity with W-2 off.** Three wells at 633 gpm are 17 gpm each under their limit. If one is down, we are short. If W-4 is late we are short from January 1, 2028. Mason needs to accept this.

- **Sample every plant well monthly from now.** Add total dissolved solids. It has not been measured, and the August field reading at W-2 suggests it may be close to the 1,900 mg/L limit.

- **Two other old wells on Jack's list, numbers 8 and 24, were never found.** Nothing in the data points to either. Number 8 is about 1,200 ft north of the plume and worth a proper search.

- **The model has not seen W-2 off.** Flow with W-2 resting is computed, not observed, which is why I trust W-3 and W-4 least. I have not estimated costs.

## ARB\_MTBE\_model\_files.zip

[Open the file](output/ARB_MTBE_model_files.zip) · ZIP archive, 707 KB

```
ARB_MTBE_model/README.txt  (4,031 bytes)
ARB_MTBE_model/code/verify.py  (3,438 bytes)
ARB_MTBE_model/code/history.py  (5,210 bytes)
ARB_MTBE_model/code/calibrate.py  (1,961 bytes)
ARB_MTBE_model/code/ensemble.py  (1,489 bytes)
ARB_MTBE_model/code/export_inputs.py  (3,022 bytes)
ARB_MTBE_model/code/kernel.c  (8,606 bytes)
ARB_MTBE_model/code/runs.py  (5,407 bytes)
ARB_MTBE_model/code/arbmodel.py  (13,197 bytes)
ARB_MTBE_model/code/scenario.py  (5,213 bytes)
ARB_MTBE_model/code/kernel_py.py  (3,007 bytes)
ARB_MTBE_model/model_inputs/calibration_jacobian.npz  (27,788 bytes)
ARB_MTBE_model/model_inputs/source_cells.csv  (425 bytes)
ARB_MTBE_model/model_inputs/grid_x_edges.csv  (2,087 bytes)
ARB_MTBE_model/model_inputs/general_heads.csv  (39,357 bytes)
ARB_MTBE_model/model_inputs/source_concentration.csv  (5,723 bytes)
ARB_MTBE_model/model_inputs/grid_y_edges_south_to_north.csv  (1,079 bytes)
ARB_MTBE_model/model_inputs/parameters.json  (129 bytes)
ARB_MTBE_model/model_inputs/map11_open_borehole.csv  (162 bytes)
ARB_MTBE_model/model_inputs/pumping_schedule.csv  (8,973 bytes)
ARB_MTBE_model/model_inputs/layers.csv  (492 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_08.csv  (102,290 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_03.csv  (136,406 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_04.csv  (139,962 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_06.csv  (102,290 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_10.csv  (112,085 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_02.csv  (139,789 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_05.csv  (102,290 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_04.csv  (102,290 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_06.csv  (122,748 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_03.csv  (81,832 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_07.csv  (102,290 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_09.csv  (158,131 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_07.csv  (81,832 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_02.csv  (102,290 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_10.csv  (155,989 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_08.csv  (81,832 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_03.csv  (102,290 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_01.csv  (81,832 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_04.csv  (81,832 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_09.csv  (112,085 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_01.csv  (133,192 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_08.csv  (153,539 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_09.csv  (91,627 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_02.csv  (81,832 bytes)
ARB_MTBE_model/model_inputs/arrays/Kh_layer_01.csv  (81,832 bytes)
ARB_MTBE_model/model_inputs/arrays/top_of_model.csv  (133,640 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_05.csv  (81,832 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_06.csv  (122,571 bytes)
ARB_MTBE_model/model_inputs/arrays/Kv_layer_10.csv  (91,627 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_05.csv  (131,683 bytes)
ARB_MTBE_model/model_inputs/arrays/bottom_layer_07.csv  (155,884 bytes)
ARB_MTBE_model/results/run_3_monthly.csv  (70,914 bytes)
ARB_MTBE_model/results/run_1_monthly.csv  (63,638 bytes)
ARB_MTBE_model/results/run_4b_monthly.csv  (83,464 bytes)
ARB_MTBE_model/results/run_2_monthly.csv  (77,989 bytes)
ARB_MTBE_model/results/run_1b_monthly.csv  (70,775 bytes)
ARB_MTBE_model/results/run_4_monthly.csv  (73,046 bytes)
ARB_MTBE_model/results/head_check.csv  (696 bytes)
ARB_MTBE_model/results/ensemble_parameter_sets.csv  (4,877 bytes)
ARB_MTBE_model/results/summary_all_cases.csv  (12,192 bytes)
ARB_MTBE_model/data/ARB_wellfield_flow_model_v3.xlsx  (113,777 bytes)
ARB_MTBE_model/data/Plant_wells_monthly_2004-2026.csv  (20,704 bytes)
ARB_MTBE_model/data/Lab_results_2022-2026.csv  (106,899 bytes)
ARB_MTBE_model/data/Monitoring_wells_and_water_levels.xlsx  (11,887 bytes)
```

## ARB\_MTBE\_model\_results.xlsx

[Open the file](output/ARB_MTBE_model_results.xlsx) · Excel workbook, 98 KB

**Sheet: Read me**

| MTBE at the plant wells: model fit and forecasts |   |
|---|---|
| September 2026. Goes with the memo of 25 September 2026. |   |
| Sheet | What it holds |
| Summary | Each run and well: when it goes over the limit, how high, when it comes back under |
| Yearly MTBE | Highest level in each year and level on 31 December, every well, every run |
| Pumping | What each well pumps each year, checked against demand and the 60 gpm sewer limit |
| Monthly MTBE | Month-end values behind the yearly table |
| Fit MTBE | Model against every MTBE sample |
| Fit chloride | Model against chloride at W-2 and MW-9D |
| Fit water levels | Model against levels, with the v3 result beside it |
| Options tried | Eight other combinations |
| What if | Run 4 with delays, a leaking seal, a misplaced interceptor and so on; grid checks |
| Uncertainty | Spread of results from other parameter sets that fit the data |
| Model set-up | Parameters and where each came from |
| Other limits | Chloride, TBA and City sewer checks |
| Code checks | Tests of the code against known answers |
| Runs |   |
| Run 1 | Mason's pumping plan, nothing done |
| Run 1b | As Run 1, but W-2 is pulled 1 Oct 2027 when it goes over |
| Run 2 | Dos Puentes wells RW-1 to RW-3 at 20 gpm each from 1 Jul 2027 |
| Run 3 | W-2 off from 1 Jan 2027, nothing else |
| Run 4 | Recommended: seal Map 11, interceptor IW-1, W-2 off 2027 to 2034 |
| Run 4b | As Run 4, sewer shared with RW-1 to RW-3 from 2031 |
| Units | Coordinates: plant grid, ft. MTBE: ug/L. Rates: gallons per minute, yearly average. Blue figures are inputs that can be changed; the checks follow them. |

**Sheet: Summary**

| Which plan keeps every well under the limit? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Peaks are read from sheet Yearly MTBE. Dates come from the month-end results. "In service" counts only months when the well is pumping to the plant. |   |   |   |   |   |   |   |
| MTBE limit at each wellhead, ug/L (WS-014 rev 6) | 5 |   |   |   |   |   |   |
| Run | Well | First over the limit | Peak, ug/L | When | Back under the limit | Highest while in service, ug/L | Result |
| Run 1. Mason's pumping plan, nothing done | W-1 | never | 0 | - | - | 0 | Holds |
|   | W-2 | Sep 2027 | 48.343 | Sep 2030 | Feb 2046 | 48.34 | Fails while in service |
|   | W-3 | never | 0 | - | - | 0 | Holds |
|   | W-4 | never | 0 | - | - | 0 | Holds |
| Run 1b. As Run 1, but W-2 is pulled 1 Oct 2027 when it goes over | W-1 | never | 2.934 | Jul 2036 | - | 2.93 | Holds |
|   | W-2 | Sep 2027 | 153.331 | Mar 2032 | not by Dec 2046 | 5.4 | Fails while in service |
|   | W-3 | May 2033 | 8.984 | Sep 2036 | Apr 2042 | 8.98 | Fails while in service |
|   | W-4 | Feb 2034 | 13.528 | Oct 2037 | Jan 2046 | 13.53 | Fails while in service |
| Run 2. Dos Puentes wells RW-1 to RW-3 at 20 gpm each from 1 Jul 2027 | W-1 | never | 0 | - | - | 0 | Holds |
|   | W-2 | Sep 2027 | 70.251 | Dec 2030 | Nov 2046 | 70.25 | Fails while in service |
|   | W-3 | never | 0 | - | - | 0 | Holds |
|   | W-4 | never | 0 | - | - | 0 | Holds |
| Run 3. W-2 off from 1 Jan 2027, nothing else | W-1 | never | 3.064 | Mar 2036 | - | 3.06 | Holds |
|   | W-2 | Jul 2027 | 152.843 | Apr 2032 | not by Dec 2046 | 1.47 | Holds |
|   | W-3 | Aug 2033 | 8.914 | Oct 2036 | Apr 2042 | 8.91 | Fails while in service |
|   | W-4 | Feb 2034 | 13.741 | Sep 2037 | Jan 2046 | 13.74 | Fails while in service |
| Run 4. Recommended: seal Map 11, interceptor IW-1, W-2 off 2027 to 2034 | W-1 | never | 0.27 | Jun 2033 | - | 0.27 | Holds |
|   | W-2 | Aug 2027 | 17.455 | Jun 2030 | May 2032 | 2.2 | Holds |
|   | W-3 | never | 0.988 | Apr 2034 | - | 0.99 | Holds |
|   | W-4 | never | 1.387 | Jan 2035 | - | 1.39 | Holds |
| Run 4b. As Run 4, sewer shared with RW-1 to RW-3 from 2031 | W-1 | never | 0.272 | May 2033 | - | 0.27 | Holds |
|   | W-2 | Aug 2027 | 17.455 | Jun 2030 | May 2032 | 2.65 | Holds |
|   | W-3 | never | 0.936 | Mar 2034 | - | 0.94 | Holds |
|   | W-4 | never | 1.582 | Jan 2035 | - | 1.58 | Holds |
| "Peak" includes months when the well is off and the value is the level in the sand at that well. |   |   |   |   |   |   |   |
| Run 1 cannot be operated as written: WS-014 takes W-2 off the header within 24 hours of a result over 5. Run 1b shows what then happens to the other wells. |   |   |   |   |   |   |   |
| A value shown as 0.00 is under 0.005 ug/L; the laboratory detection limit is 0.2 ug/L. |   |   |   |   |   |   |   |

**Sheet: Yearly MTBE**

| MTBE at every well, every run: highest level in each year, ug/L |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| White = well on. Grey = well off, value is the MTBE in the deep sand at that well. Orange = over the limit in Summary!B4. 2026 covers September to December. Values are month-end. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Run 1 |   |   |   | Run 1b |   |   |   | Run 2 |   |   |   | Run 3 |   |   |
| Year | W-1 | W-2 | W-3 | W-4 | W-1 | W-2 | W-3 | W-4 | W-1 | W-2 | W-3 | W-4 | W-1 | W-2 | W-3 |
| 2026 | 0 | 1.475 | 0 | 0 | 0 | 1.475 | 0 | 0 | 0 | 1.475 | 0 | 0 | 0 | 1.475 | 0 |
| 2027 | 0 | 7.52 | 0 | 0 | 0 | 12.808 | 0 | 0 | 0 | 7.494 | 0 | 0 | 0 | 6.686 | 0 |
| 2028 | 0 | 28.052 | 0 | 0 | 0 | 41.812 | 0 | 0 | 0 | 27.845 | 0 | 0 | 0.007 | 26.828 | 0.004 |
| 2029 | 0 | 45.02 | 0 | 0 | 0.024 | 87.185 | 0.097 | 0 | 0 | 52.038 | 0 | 0 | 0.1 | 72.187 | 0.087 |
| 2030 | 0 | 48.343 | 0 | 0 | 0.236 | 132.844 | 0.725 | 0.024 | 0 | 70.251 | 0 | 0 | 0.465 | 126.118 | 0.497 |
| 2031 | 0 | 47.436 | 0 | 0 | 0.802 | 153.046 | 2.105 | 0.37 | 0 | 69.914 | 0 | 0 | 1.155 | 152.2 | 1.598 |
| 2032 | 0 | 42.422 | 0 | 0 | 1.578 | 153.331 | 4.138 | 1.746 | 0 | 57.253 | 0 | 0 | 1.934 | 152.843 | 3.555 |
| 2033 | 0 | 37.102 | 0 | 0 | 2.268 | 145.117 | 6.295 | 4.572 | 0 | 44.635 | 0 | 0 | 2.553 | 145.175 | 5.856 |
| 2034 | 0 | 32.595 | 0 | 0 | 2.717 | 128.16 | 7.992 | 8.273 | 0 | 37.311 | 0 | 0 | 2.924 | 128.125 | 7.737 |
| 2035 | 0 | 28.986 | 0 | 0 | 2.914 | 110.769 | 8.851 | 11.471 | 0 | 33.09 | 0 | 0 | 3.06 | 110.619 | 8.731 |
| 2036 | 0 | 25.904 | 0 | 0 | 2.934 | 95.846 | 8.984 | 13.209 | 0 | 29.989 | 0 | 0 | 3.064 | 95.607 | 8.914 |
| 2037 | 0 | 22.988 | 0 | 0 | 2.905 | 84.025 | 8.913 | 13.528 | 0 | 26.957 | 0 | 0 | 3.005 | 83.742 | 8.865 |
| 2038 | 0 | 20.128 | 0 | 0 | 2.767 | 74.908 | 8.4 | 13.454 | 0 | 23.724 | 0 | 0 | 2.838 | 74.637 | 8.378 |
| 2039 | 0 | 17.357 | 0 | 0 | 2.563 | 67.578 | 7.616 | 12.682 | 0 | 20.41 | 0 | 0 | 2.616 | 67.36 | 7.603 |
| 2040 | 0 | 14.773 | 0 | 0 | 2.338 | 61.199 | 6.744 | 11.449 | 0 | 17.261 | 0 | 0 | 2.378 | 61.047 | 6.733 |
| 2041 | 0 | 12.448 | 0 | 0 | 2.117 | 55.193 | 5.9 | 10.085 | 0 | 14.44 | 0 | 0 | 2.147 | 55.105 | 5.888 |
| 2042 | 0 | 10.43 | 0 | 0 | 1.913 | 49.324 | 5.144 | 8.782 | 0 | 12.026 | 0 | 0 | 1.937 | 49.284 | 5.131 |
| 2043 | 0 | 8.71 | 0 | 0 | 1.731 | 43.556 | 4.493 | 7.612 | 0 | 10 | 0 | 0 | 1.751 | 43.545 | 4.48 |
| 2044 | 0 | 7.261 | 0 | 0 | 1.571 | 37.993 | 3.945 | 6.594 | 0 | 8.316 | 0 | 0 | 1.588 | 37.997 | 3.931 |
| 2045 | 0 | 6.047 | 0 | 0 | 1.43 | 32.758 | 3.488 | 5.72 | 0 | 6.918 | 0 | 0 | 1.444 | 32.769 | 3.474 |
| 2046 | 0 | 5.04 | 0 | 0 | 1.304 | 27.993 | 3.113 | 4.981 | 0 | 5.763 | 0 | 0 | 1.316 | 28.004 | 3.1 |
| MTBE on 31 December of each year, ug/L |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Run 1 |   |   |   | Run 1b |   |   |   | Run 2 |   |   |   | Run 3 |   |   |
| Year | W-1 | W-2 | W-3 | W-4 | W-1 | W-2 | W-3 | W-4 | W-1 | W-2 | W-3 | W-4 | W-1 | W-2 | W-3 |
| 2026 | 0 | 1.475 | 0 | 0 | 0 | 1.475 | 0 | 0 | 0 | 1.475 | 0 | 0 | 0 | 1.475 | 0 |
| 2027 | 0 | 7.52 | 0 | 0 | 0 | 12.808 | 0 | 0 | 0 | 7.494 | 0 | 0 | 0 | 6.686 | 0 |
| 2028 | 0 | 28.052 | 0 | 0 | 0 | 41.812 | 0 | 0 | 0 | 27.845 | 0 | 0 | 0.007 | 26.828 | 0.004 |
| 2029 | 0 | 45.02 | 0 | 0 | 0.024 | 87.185 | 0.097 | 0 | 0 | 52.038 | 0 | 0 | 0.1 | 72.187 | 0.087 |
| 2030 | 0 | 47.731 | 0 | 0 | 0.236 | 132.844 | 0.725 | 0.024 | 0 | 70.208 | 0 | 0 | 0.465 | 126.118 | 0.497 |
| 2031 | 0 | 42.887 | 0 | 0 | 0.802 | 153.046 | 2.105 | 0.37 | 0 | 58.535 | 0 | 0 | 1.155 | 152.2 | 1.598 |
| 2032 | 0 | 37.528 | 0 | 0 | 1.578 | 146.337 | 4.138 | 1.746 | 0 | 45.482 | 0 | 0 | 1.934 | 146.393 | 3.555 |
| 2033 | 0 | 32.94 | 0 | 0 | 2.268 | 129.683 | 6.295 | 4.572 | 0 | 37.777 | 0 | 0 | 2.553 | 129.658 | 5.856 |
| 2034 | 0 | 29.266 | 0 | 0 | 2.717 | 112.171 | 7.992 | 8.273 | 0 | 33.383 | 0 | 0 | 2.924 | 112.03 | 7.737 |
| 2035 | 0 | 26.156 | 0 | 0 | 2.914 | 96.991 | 8.851 | 11.471 | 0 | 30.241 | 0 | 0 | 3.06 | 96.758 | 8.731 |
| 2036 | 0 | 23.233 | 0 | 0 | 2.912 | 84.911 | 8.936 | 13.209 | 0 | 27.223 | 0 | 0 | 3.015 | 84.63 | 8.884 |
| 2037 | 0 | 20.369 | 0 | 0 | 2.782 | 75.599 | 8.457 | 13.483 | 0 | 24.005 | 0 | 0 | 2.855 | 75.326 | 8.433 |
| 2038 | 0 | 17.586 | 0 | 0 | 2.582 | 68.153 | 7.688 | 12.772 | 0 | 20.689 | 0 | 0 | 2.636 | 67.93 | 7.675 |
| 2039 | 0 | 14.983 | 0 | 0 | 2.358 | 61.718 | 6.818 | 11.562 | 0 | 17.517 | 0 | 0 | 2.398 | 61.561 | 6.807 |
| 2040 | 0 | 12.634 | 0 | 0 | 2.135 | 55.695 | 5.969 | 10.199 | 0 | 14.663 | 0 | 0 | 2.166 | 55.602 | 5.957 |
| 2041 | 0 | 10.59 | 0 | 0 | 1.929 | 49.82 | 5.205 | 8.888 | 0 | 12.215 | 0 | 0 | 1.954 | 49.776 | 5.192 |
| 2042 | 0 | 8.845 | 0 | 0 | 1.745 | 44.04 | 4.545 | 7.705 | 0 | 10.158 | 0 | 0 | 1.766 | 44.027 | 4.531 |
| 2043 | 0 | 7.374 | 0 | 0 | 1.584 | 38.454 | 3.988 | 6.674 | 0 | 8.447 | 0 | 0 | 1.601 | 38.458 | 3.974 |
| 2044 | 0 | 6.142 | 0 | 0 | 1.441 | 33.185 | 3.524 | 5.788 | 0 | 7.026 | 0 | 0 | 1.455 | 33.196 | 3.51 |
| 2045 | 0 | 5.119 | 0 | 0 | 1.314 | 28.378 | 3.142 | 5.039 | 0 | 5.853 | 0 | 0 | 1.327 | 28.39 | 3.129 |
| 2046 | 0 | 4.268 | 0 | 0 | 1.2 | 24.086 | 2.83 | 4.409 | 0 | 4.88 | 0 | 0 | 1.21 | 24.096 | 2.817 |

… (more columns in the original file)

**Sheet: Pumping**

| What each well pumps, gpm, yearly average |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant wells must total 1,150 gpm in 2027 and 1,900 gpm from 2028. Sewer total must not pass 60 gpm. Where a rate changes inside a year the cell is the average for that year. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run 4. Recommended: seal Map 11, interceptor IW-1, W-2 off 2027 to 2034 |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | W-1 | W-2 | W-3 | W-4 | Plant total | Demand | Meets demand | IW-1 | Sewer total | Within 60 |   |   |
| 2027 | 575 | 0 | 575 | 0 | 1150 | 1150 | yes | 30.25 | 30.25 | yes |   |   |
| 2028 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes | 60 | 60 | yes |   |   |
| 2029 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes | 60 | 60 | yes |   |   |
| 2030 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes | 60 | 60 | yes |   |   |
| 2031 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes | 60 | 60 | yes |   |   |
| 2032 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes | 60 | 60 | yes |   |   |
| 2033 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes | 60 | 60 | yes |   |   |
| 2034 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes | 60 | 60 | yes |   |   |
| 2035 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 60 | 60 | yes |   |   |
| 2036 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 60 | 60 | yes |   |   |
| 2037 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| 2038 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| 2039 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| 2040 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| 2041 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| 2042 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| 2043 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| 2044 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| 2045 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| 2046 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes | 0 | 0 | yes |   |   |
| Run 1. Mason's pumping plan, nothing done |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | W-1 | W-2 | W-3 | W-4 | Plant total | Demand | Meets demand |   |   |   |   |   |
| 2027 | 380 | 400 | 370 | 0 | 1150 | 1150 | yes |   |   |   |   |   |
| 2028 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2029 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2030 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2031 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2032 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2033 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2034 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2035 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2036 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2037 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2038 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2039 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2040 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2041 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2042 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2043 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2044 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2045 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| 2046 | 475 | 475 | 475 | 475 | 1900 | 1900 | yes |   |   |   |   |   |
| Run 1b. As Run 1, but W-2 is pulled 1 Oct 2027 when it goes over |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | W-1 | W-2 | W-3 | W-4 | Plant total | Demand | Meets demand |   |   |   |   |   |
| 2027 | 429.15 | 299.18 | 421.67 | 0 | 1150 | 1150 | yes |   |   |   |   |   |
| 2028 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2029 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2030 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2031 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2032 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2033 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2034 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2035 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2036 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2037 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |
| 2038 | 633.33 | 0 | 633.33 | 633.33 | 1899.99 | 1900 | yes |   |   |   |   |   |

… (76 more rows in the original file)

**Sheet: Monthly MTBE**

| MTBE at month end, ug/L, all runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Also shown: MTBE in the recovery well discharge to the sewer. Blank = no discharge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Run 1 |   |   |   | Run 1b |   |   |   | Run 2 |   |   |   |   | Run 3 |   |
| Month | W-1 | W-2 | W-3 | W-4 | W-1 | W-2 | W-3 | W-4 | W-1 | W-2 | W-3 | W-4 | To sewer | W-1 | W-2 |
| 2026-09-30 | 0 | 0.851 | 0 | 0 | 0 | 0.851 | 0 | 0 | 0 | 0.851 | 0 | 0 |   | 0 | 0.851 |
| 2026-10-31 | 0 | 1.033 | 0 | 0 | 0 | 1.033 | 0 | 0 | 0 | 1.033 | 0 | 0 |   | 0 | 1.033 |
| 2026-11-30 | 0 | 1.235 | 0 | 0 | 0 | 1.235 | 0 | 0 | 0 | 1.235 | 0 | 0 |   | 0 | 1.235 |
| 2026-12-31 | 0 | 1.475 | 0 | 0 | 0 | 1.475 | 0 | 0 | 0 | 1.475 | 0 | 0 |   | 0 | 1.475 |
| 2027-01-31 | 0 | 1.753 | 0 | 0 | 0 | 1.753 | 0 | 0 | 0 | 1.753 | 0 | 0 |   | 0 | 2.503 |
| 2027-02-28 | 0 | 2.041 | 0 | 0 | 0 | 2.041 | 0 | 0 | 0 | 2.041 | 0 | 0 |   | 0 | 3.076 |
| 2027-03-31 | 0 | 2.399 | 0 | 0 | 0 | 2.399 | 0 | 0 | 0 | 2.399 | 0 | 0 |   | 0 | 3.575 |
| 2027-04-30 | 0 | 2.784 | 0 | 0 | 0 | 2.784 | 0 | 0 | 0 | 2.784 | 0 | 0 |   | 0 | 3.984 |
| 2027-05-31 | 0 | 3.226 | 0 | 0 | 0 | 3.226 | 0 | 0 | 0 | 3.226 | 0 | 0 |   | 0 | 4.362 |
| 2027-06-30 | 0 | 3.696 | 0 | 0 | 0 | 3.696 | 0 | 0 | 0 | 3.696 | 0 | 0 |   | 0 | 4.699 |
| 2027-07-31 | 0 | 4.226 | 0 | 0 | 0 | 4.226 | 0 | 0 | 0 | 4.221 | 0 | 0 | 0.516 | 0 | 5.032 |
| 2027-08-31 | 0 | 4.802 | 0 | 0 | 0 | 4.802 | 0 | 0 | 0 | 4.794 | 0 | 0 | 1.727 | 0 | 5.359 |
| 2027-09-30 | 0 | 5.405 | 0 | 0 | 0 | 5.405 | 0 | 0 | 0 | 5.393 | 0 | 0 | 3.485 | 0 | 5.674 |
| 2027-10-31 | 0 | 6.073 | 0 | 0 | 0 | 9.058 | 0 | 0 | 0 | 6.057 | 0 | 0 | 7.015 | 0 | 6.005 |
| 2027-11-30 | 0 | 6.763 | 0 | 0 | 0 | 11.161 | 0 | 0 | 0 | 6.742 | 0 | 0 | 12.729 | 0 | 6.334 |
| 2027-12-31 | 0 | 7.52 | 0 | 0 | 0 | 12.808 | 0 | 0 | 0 | 7.494 | 0 | 0 | 20.578 | 0 | 6.686 |
| 2028-01-31 | 0 | 9.351 | 0 | 0 | 0 | 15.557 | 0 | 0 | 0 | 9.319 | 0 | 0 | 25.346 | 0 | 7.533 |
| 2028-02-29 | 0 | 10.786 | 0 | 0 | 0 | 17.735 | 0 | 0 | 0 | 10.746 | 0 | 0 | 28.258 | 0 | 8.433 |
| 2028-03-31 | 0 | 12.36 | 0 | 0 | 0 | 19.888 | 0 | 0 | 0 | 12.311 | 0 | 0 | 29.03 | 0 | 9.524 |
| 2028-04-30 | 0 | 13.939 | 0 | 0 | 0 | 21.918 | 0 | 0 | 0 | 13.881 | 0 | 0 | 28.439 | 0 | 10.719 |
| 2028-05-31 | 0 | 15.625 | 0 | 0 | 0 | 24.032 | 0 | 0 | 0 | 15.554 | 0 | 0 | 27.059 | 0 | 12.11 |
| 2028-06-30 | 0 | 17.301 | 0 | 0 | 0 | 26.142 | 0 | 0 | 0 | 17.218 | 0 | 0 | 25.453 | 0.001 | 13.619 |
| 2028-07-31 | 0 | 19.072 | 0 | 0 | 0 | 28.425 | 0 | 0 | 0 | 18.974 | 0 | 0 | 23.81 | 0.001 | 15.356 |
| 2028-08-31 | 0 | 20.874 | 0 | 0 | 0 | 30.835 | 0 | 0 | 0 | 20.759 | 0 | 0 | 22.325 | 0.002 | 17.284 |
| 2028-09-30 | 0 | 22.638 | 0 | 0 | 0 | 33.305 | 0 | 0 | 0 | 22.505 | 0 | 0 | 21.096 | 0.002 | 19.338 |
| 2028-10-31 | 0 | 24.469 | 0 | 0 | 0 | 36.011 | 0 | 0 | 0 | 24.313 | 0 | 0 | 20.051 | 0.003 | 21.659 |
| 2028-11-30 | 0 | 26.237 | 0 | 0 | 0 | 38.784 | 0 | 0 | 0 | 26.058 | 0 | 0 | 19.232 | 0.005 | 24.101 |
| 2028-12-31 | 0 | 28.052 | 0 | 0 | 0 | 41.812 | 0 | 0 | 0 | 27.845 | 0 | 0 | 18.561 | 0.007 | 26.828 |
| 2029-01-31 | 0 | 29.841 | 0 | 0 | 0 | 45.004 | 0.001 | 0 | 0 | 29.61 | 0 | 0 | 18.028 | 0.009 | 29.758 |
| 2029-02-28 | 0 | 31.425 | 0 | 0 | 0.001 | 48.024 | 0.002 | 0 | 0 | 31.183 | 0 | 0 | 17.642 | 0.012 | 32.577 |
| 2029-03-31 | 0 | 33.136 | 0 | 0 | 0.001 | 51.515 | 0.003 | 0 | 0 | 32.91 | 0 | 0 | 17.295 | 0.015 | 35.883 |
| 2029-04-30 | 0 | 34.738 | 0 | 0 | 0.002 | 55.03 | 0.005 | 0 | 0 | 34.585 | 0 | 0 | 17.016 | 0.02 | 39.261 |
| 2029-05-31 | 0 | 36.33 | 0 | 0 | 0.002 | 58.792 | 0.009 | 0 | 0 | 36.35 | 0 | 0 | 16.769 | 0.025 | 42.926 |
| 2029-06-30 | 0 | 37.804 | 0 | 0 | 0.003 | 62.547 | 0.013 | 0 | 0 | 38.131 | 0 | 0 | 16.555 | 0.032 | 46.634 |
| 2029-07-31 | 0 | 39.25 | 0 | 0 | 0.005 | 66.529 | 0.02 | 0 | 0 | 40.086 | 0 | 0 | 16.348 | 0.039 | 50.621 |
| 2029-08-31 | 0 | 40.612 | 0 | 0 | 0.007 | 70.598 | 0.029 | 0 | 0 | 42.193 | 0 | 0 | 16.143 | 0.048 | 54.754 |
| 2029-09-30 | 0 | 41.844 | 0 | 0 | 0.01 | 74.599 | 0.041 | 0 | 0 | 44.397 | 0 | 0 | 15.943 | 0.059 | 58.882 |
| 2029-10-31 | 0 | 43.02 | 0 | 0 | 0.014 | 78.789 | 0.056 | 0 | 0 | 46.855 | 0 | 0 | 15.735 | 0.071 | 63.266 |
| 2029-11-30 | 0 | 44.058 | 0 | 0 | 0.018 | 82.903 | 0.074 | 0 | 0 | 49.359 | 0 | 0 | 15.525 | 0.084 | 67.609 |
| 2029-12-31 | 0 | 45.02 | 0 | 0 | 0.024 | 87.185 | 0.097 | 0 | 0 | 52.038 | 0 | 0 | 15.304 | 0.1 | 72.187 |
| 2030-01-31 | 0 | 45.861 | 0 | 0 | 0.031 | 91.454 | 0.123 | 0 | 0 | 54.75 | 0 | 0 | 15.074 | 0.118 | 76.838 |
| 2030-02-28 | 0 | 46.515 | 0 | 0 | 0.039 | 95.285 | 0.151 | 0 | 0 | 57.163 | 0 | 0 | 14.86 | 0.136 | 81.107 |
| 2030-03-31 | 0 | 47.117 | 0 | 0 | 0.049 | 99.495 | 0.186 | 0.001 | 0 | 59.722 | 0 | 0 | 14.617 | 0.158 | 85.902 |
| 2030-04-30 | 0 | 47.58 | 0 | 0 | 0.061 | 103.524 | 0.225 | 0.001 | 0 | 62.022 | 0 | 0 | 14.377 | 0.182 | 90.56 |
| 2030-05-31 | 0 | 47.937 | 0 | 0 | 0.075 | 107.625 | 0.27 | 0.002 | 0 | 64.155 | 0 | 0 | 14.126 | 0.209 | 95.355 |
| 2030-06-30 | 0 | 48.172 | 0 | 0 | 0.09 | 111.517 | 0.318 | 0.002 | 0 | 65.941 | 0 | 0 | 13.878 | 0.237 | 99.969 |
| 2030-07-31 | 0 | 48.307 | 0 | 0 | 0.108 | 115.446 | 0.373 | 0.004 | 0 | 67.468 | 0 | 0 | 13.622 | 0.269 | 104.683 |
| 2030-08-31 | 0 | 48.343 | 0 | 0 | 0.129 | 119.262 | 0.434 | 0.006 | 0 | 68.658 | 0 | 0 | 13.364 | 0.304 | 109.312 |
| 2030-09-30 | 0 | 48.294 | 0 | 0 | 0.151 | 122.833 | 0.497 | 0.009 | 0 | 69.488 | 0 | 0 | 13.115 | 0.339 | 113.683 |
| 2030-10-31 | 0 | 48.166 | 0 | 0 | 0.177 | 126.378 | 0.569 | 0.012 | 0 | 70.024 | 0 | 0 | 12.86 | 0.379 | 118.055 |
| 2030-11-30 | 0 | 47.98 | 0 | 0 | 0.205 | 129.649 | 0.643 | 0.017 | 0 | 70.251 | 0 | 0 | 12.615 | 0.42 | 122.118 |
| 2030-12-31 | 0 | 47.731 | 0 | 0 | 0.236 | 132.844 | 0.725 | 0.024 | 0 | 70.208 | 0 | 0 | 12.366 | 0.465 | 126.118 |
| 2031-01-31 | 0 | 47.436 | 0 | 0 | 0.27 | 135.835 | 0.812 | 0.033 | 0 | 69.914 | 0 | 0 | 12.121 | 0.513 | 129.884 |
| 2031-02-28 | 0 | 47.136 | 0 | 0 | 0.303 | 138.351 | 0.896 | 0.043 | 0 | 69.458 | 0 | 0 | 11.903 | 0.558 | 133.061 |
| 2031-03-31 | 0 | 46.773 | 0 | 0 | 0.343 | 140.919 | 0.994 | 0.056 | 0 | 68.772 | 0 | 0 | 11.667 | 0.61 | 136.316 |
| 2031-04-30 | 0 | 46.397 | 0 | 0 | 0.383 | 143.178 | 1.094 | 0.072 | 0 | 67.956 | 0 | 0 | 11.443 | 0.663 | 139.189 |

… (188 more rows and more columns in the original file)

**Sheet: Fit MTBE**

| Fit to MTBE, every sample since July 2022, ug/L |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| "ND" = not detected at 0.2 ug/L. Field duplicates are left out of the fit and listed at the foot. |   |   |   |   |   |   |
| Samples |   |   |   | 225 |   |   |
| Detections |   |   |   | 76 |   |   |
| Median model / measured |   |   |   | 1.009 |   |   |
| RMS error of log10 (0.10 is about 26 percent) |   |   |   | 0.128 |   |   |
| Detections within a factor of 1.5 |   |   |   | 72 |   |   |
| Non-detects |   |   |   | 149 |   |   |
| Non-detects where the model is over 0.5 ug/L |   |   |   | 3 |   |   |
| Well | Date | Measured | Flag | Model | Model / measured | Log10 error |
| MW-1 | 2022-07-26 | 19100 |   | 19127.5 | 1.0014 | 0.0006 |
| MW-2 | 2022-07-26 | 18700 |   | 19232.5 | 1.0285 | 0.0122 |
| MW-3 | 2022-07-26 | 0.2 | ND | 0.013 |   |   |
| MW-1 | 2022-10-18 | 19600 |   | 18398.4 | 0.9387 | -0.0275 |
| MW-2 | 2022-10-18 | 19800 |   | 18513.7 | 0.935 | -0.0292 |
| MW-3 | 2022-10-18 | 0.2 | ND | 0.024 |   |   |
| MW-4 | 2022-10-18 | 0.2 | ND | 0 |   |   |
| MW-5 | 2022-10-18 | 0.2 | ND | 0 |   |   |
| MW-6 | 2022-10-18 | 1890 |   | 3064.36 | 1.6214 | 0.2099 |
| MW-7 | 2022-10-18 | 0.88 | J | 0.143 | 0.1625 | -0.7891 |
| MW-8 | 2022-10-18 | 0.2 | ND | 0 |   |   |
| MW-1 | 2023-01-17 | 22000 |   | 17610.6 | 0.8005 | -0.0966 |
| MW-2 | 2023-01-17 | 19100 |   | 17734.4 | 0.9285 | -0.0322 |
| MW-3 | 2023-01-17 | 0.2 | ND | 0.041 |   |   |
| MW-4 | 2023-01-17 | 0.2 | ND | 0 |   |   |
| MW-5 | 2023-01-17 | 0.2 | ND | 0 |   |   |
| MW-6 | 2023-01-17 | 3030 |   | 4456.63 | 1.4708 | 0.1676 |
| MW-7 | 2023-01-17 | 2.5 |   | 0.768 | 0.3072 | -0.5126 |
| MW-8 | 2023-01-17 | 0.2 | ND | 0 |   |   |
| MW-1 | 2023-04-12 | 17000 |   | 16897.1 | 0.9939 | -0.0026 |
| MW-2 | 2023-04-12 | 16600 |   | 17026.6 | 1.0257 | 0.011 |
| MW-3 | 2023-04-12 | 0.2 | ND | 0.06 |   |   |
| MW-4 | 2023-04-12 | 0.2 | ND | 0 |   |   |
| MW-5 | 2023-04-12 | 0.2 | ND | 0 |   |   |
| MW-6 | 2023-04-12 | 4290 |   | 5804.49 | 1.353 | 0.1313 |
| MW-7 | 2023-04-12 | 5.9 |   | 2.675 | 0.4534 | -0.3435 |
| MW-8 | 2023-04-12 | 0.2 | ND | 0 |   |   |
| MW-1 | 2023-07-18 | 15100 |   | 16114.9 | 1.0672 | 0.0283 |
| MW-2 | 2023-07-18 | 15100 |   | 16248.7 | 1.0761 | 0.0318 |
| MW-3 | 2023-07-18 | 0.2 | ND | 0.085 |   |   |
| MW-4 | 2023-07-18 | 0.2 | ND | 0 |   |   |
| MW-5 | 2023-07-18 | 0.2 | ND | 0 |   |   |
| MW-6 | 2023-07-18 | 5640 |   | 7303.05 | 1.2949 | 0.1122 |
| MW-7 | 2023-07-18 | 13.1 |   | 9.027 | 0.6891 | -0.1617 |
| MW-8 | 2023-07-18 | 0.2 | ND | 0 |   |   |
| MW-1 | 2023-10-10 | 15700 |   | 15462.9 | 0.9849 | -0.0066 |
| MW-2 | 2023-10-10 | 15400 |   | 15598.8 | 1.0129 | 0.0056 |
| MW-3 | 2023-10-10 | 0.2 | ND | 0.109 |   |   |
| MW-4 | 2023-10-10 | 0.2 | ND | 0 |   |   |
| MW-5 | 2023-10-10 | 0.2 | ND | 0 |   |   |
| MW-6 | 2023-10-10 | 6860 |   | 8507.91 | 1.2402 | 0.0935 |
| MW-7 | 2023-10-10 | 25.3 |   | 20.868 | 0.8248 | -0.0836 |
| MW-8 | 2023-10-10 | 0.2 | ND | 0 |   |   |
| MW-1 | 2024-02-27 | 14000 |   | 14427 | 1.0305 | 0.013 |
| MW-10 | 2024-02-27 | 0.2 | ND | 0 |   |   |
| MW-11 | 2024-02-27 | 0.2 | ND | 0 |   |   |
| MW-12 | 2024-02-27 | 0.2 | ND | 0 |   |   |
| MW-2 | 2024-02-27 | 14500 |   | 14563.8 | 1.0044 | 0.0019 |
| MW-3 | 2024-02-27 | 0.2 | ND | 0.151 |   |   |
| MW-4 | 2024-02-27 | 0.2 | ND | 0.001 |   |   |

… (193 more rows in the original file)

**Sheet: Fit chloride**

| Fit to chloride, mg/L |   |   |   |   |
|---|---|---|---|---|
| Chloride is the salt tracer for shallow water in the deep sand. Background taken as 527 in W-2 and 520 in MW-9D; shallow sand 2,903 (average of MW-1 to MW-8). 2004, the start-up year (534 mg/L), is left out. |   |   |   |   |
| Mean error, mg/L |   |   | -1.6833 |   |
| RMS error, mg/L |   |   | 5.6847 |   |
| Shallow water needed in W-2 to explain its chloride, gpm (2020 to 2026) |   |   | 12.5076 |   |
| Well | Date | Measured | Model | Model minus measured |
| MW-9D | 2025-01-14 | 673 | 671.3 | -1.7 |
| MW-9D | 2025-04-15 | 672 | 671.3 | -0.7 |
| MW-9D | 2025-07-15 | 681 | 671.3 | -9.7 |
| MW-9D | 2025-10-14 | 678 | 671.3 | -6.7 |
| MW-9D | 2026-01-13 | 696 | 671.3 | -24.7 |
| MW-9D | 2026-04-14 | 669 | 671.3 | 2.3 |
| MW-9D | 2026-07-14 | 662 | 671.3 | 9.3 |
| MW-9D | 2026-08-18 | 678 | 671.3 | -6.7 |
| W-2 (annual) | 2005 | 527.6 | 527 | -0.6 |
| W-2 (annual) | 2006 | 528.2 | 527 | -1.2 |
| W-2 (annual) | 2007 | 527.3 | 528.7 | 1.4 |
| W-2 (annual) | 2008 | 544.4 | 539.1 | -5.3 |
| W-2 (annual) | 2009 | 557.3 | 554.5 | -2.8 |
| W-2 (annual) | 2010 | 564.5 | 565.1 | 0.6 |
| W-2 (annual) | 2011 | 571.9 | 570.2 | -1.7 |
| W-2 (annual) | 2012 | 569.9 | 572.4 | 2.5 |
| W-2 (annual) | 2013 | 586.8 | 587.7 | 0.9 |
| W-2 (annual) | 2014 | 591.7 | 591.2 | -0.5 |
| W-2 (annual) | 2015 | 592.8 | 591.3 | -1.5 |
| W-2 (annual) | 2016 | 593.7 | 593.9 | 0.2 |
| W-2 (annual) | 2017 | 597.2 | 597 | -0.2 |
| W-2 (annual) | 2018 | 597.2 | 599 | 1.8 |
| W-2 (annual) | 2019 | 601.2 | 600.5 | -0.7 |
| W-2 (annual) | 2020 | 604.2 | 601.9 | -2.3 |
| W-2 (annual) | 2021 | 602.1 | 603 | 0.9 |
| W-2 (annual) | 2022 | 604.6 | 603.9 | -0.7 |
| W-2 (annual) | 2023 | 608.6 | 604.6 | -4 |
| W-2 (annual) | 2024 | 604.1 | 605.1 | 1 |
| W-2 (annual) | 2025 | 605.8 | 605.5 | -0.3 |
| W-2 (annual) | 2026 | 605.1 | 605.7 | 0.6 |

**Sheet: Fit water levels**

| Fit to water levels, ft NAVD88 |   |   |   |   |   |
|---|---|---|---|---|---|
| Measured = average of all rounds October 2022 to August 2026, after taking out the round-to-round shift common to all wells. v3 = Jin Brown's model as left, no open well. |   |   |   |   |   |
| Mean error, ft |   |   | 0.0065 |   | 0.6656 |
| RMS error, ft |   |   | 0.0494 |   | 0.7436 |
| Largest error, ft |   |   | 0.15 |   | 1.26 |
| Well | Measured | This model | Error | v3, no open well | Error |
| MW-1 | 89.2 | 89.19 | -0.01 | 89.9 | 0.7 |
| MW-10 | 87.84 | 87.84 | 0 | 88.67 | 0.83 |
| MW-11 | 87.47 | 87.46 | -0.01 | 88.15 | 0.68 |
| MW-12 | 87.88 | 87.91 | 0.03 | 88.68 | 0.8 |
| MW-13D | 82.06 | 82.14 | 0.08 | 81.98 | -0.08 |
| MW-13S | 90 | 90.04 | 0.04 | 90.57 | 0.57 |
| MW-14S | 87.23 | 87.21 | -0.02 | 87.82 | 0.59 |
| MW-2 | 89.16 | 89.13 | -0.03 | 89.86 | 0.7 |
| MW-3 | 89.72 | 89.68 | -0.04 | 90.29 | 0.57 |
| MW-4 | 88.93 | 88.88 | -0.05 | 89.67 | 0.74 |
| MW-5 | 88.81 | 88.77 | -0.04 | 89.58 | 0.77 |
| MW-6 | 88.72 | 88.68 | -0.04 | 89.54 | 0.82 |
| MW-7 | 87.93 | 87.95 | 0.02 | 89.19 | 1.26 |
| MW-8 | 88.29 | 88.32 | 0.03 | 89.21 | 0.92 |
| MW-9D | 76 | 76.15 | 0.15 | 75.88 | -0.12 |
| MW-9S | 87.95 | 87.95 | 0 | 88.85 | 0.9 |
| Map 11 casing | 79.7 | 79.7 | 0 |   |   |

**Sheet: Options tried**

| Other combinations tried, MTBE in ug/L |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each was run the same way from the same starting point. Off wells are not counted. IW-1 and RW-1 to RW-3 run to the end of 2046 here, which needs the City to renew after 2036. |   |   |   |   |   |   |   |   |
| Case | W-1 highest in service | W-2 highest in service | W-3 highest in service | W-4 highest in service | Highest at any well in service | W-2 first over 5 | Holds? | Sewer MTBE, highest |
| Seal Map 11 only, W-2 on (Mason's pumping plan) | 0 | 28.98 | 0 | 0 | 28.98 | Sep 2027 | No | - |
| Seal Map 11 only, W-2 off throughout | 1.12 | 1.47 | 2.79 | 4.66 | 4.66 | not in service over 5 | Yes, thin margin | - |
| Dos Puentes wells with W-2 off (both ideas together), Map 11 open | 3.85 | 1.47 | 11.55 | 17.9 | 17.9 | not in service over 5 | No | 36 |
| Dos Puentes wells and Map 11 sealed, W-2 on | 0 | 28.98 | 0 | 0 | 28.98 | Sep 2027 | No | 577 |
| Dos Puentes wells and Map 11 sealed, W-2 off throughout | 1.12 | 1.47 | 2.79 | 4.65 | 4.65 | not in service over 5 | Yes, thin margin | 577 |
| Interceptor only, W-2 off throughout, Map 11 open | 0.59 | 1.47 | 2.49 | 3.44 | 3.44 | not in service over 5 | Yes, thin margin | 301 |
| Interceptor and seal, W-2 on throughout | 0 | 9.64 | 0 | 0 | 9.64 | Oct 2027 | No | 194 |
| Interceptor and seal, W-2 off throughout (no return) | 0.27 | 1.47 | 0.99 | 1.44 | 1.47 | not in service over 5 | Yes | 192 |

**Sheet: What if**

| Run 4 under things going wrong, and the source-strength test, MTBE in ug/L |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Run 4 unless the case says otherwise. In these cases W-2 comes back on 1 January 2035 even where sampling would keep it off. |   |   |   |   |   |   |   |   |
| Case | W-1 highest in service | W-2 highest in service | W-3 highest in service | W-4 highest in service | Highest at any well in service | W-2 first over 5 | Holds? | Sewer MTBE, highest |
| Run 4 as recommended | 0.27 | 2.2 | 0.99 | 1.39 | 2.2 | not in service over 5 | Yes | 192 |
| Seal six months late (31 July 2027) | 0.32 | 2.98 | 1.17 | 1.57 | 2.98 | not in service over 5 | Yes | 230 |
| Seal a year late (31 January 2028) | 0.37 | 3.96 | 1.39 | 1.7 | 3.96 | not in service over 5 | Yes, thin margin | 266 |
| Seal leaks 10 percent of today's rate | 0.33 | 22.53 | 1.29 | 1.52 | 22.53 | Jan 2035 | No | 196 |
| Interceptor six months late (1 January 2028) | 0.39 | 2.58 | 1.3 | 1.86 | 2.58 | not in service over 5 | Yes | 200 |
| Interceptor a year late (1 July 2028) | 0.57 | 3.23 | 1.81 | 2.52 | 3.23 | not in service over 5 | Yes | 223 |
| Interceptor at 40 gpm | 0.43 | 3.18 | 1.38 | 2.13 | 3.18 | not in service over 5 | Yes | 215 |
| Interceptor 130 ft north of plan (y = 4110) | 0.29 | 3.02 | 1.8 | 1.84 | 3.02 | not in service over 5 | Yes | 146 |
| Interceptor 130 ft south of plan (y = 3850) | 0.36 | 3.32 | 1.05 | 1.83 | 3.32 | not in service over 5 | Yes, thin margin | 166 |
| Interceptor stopped 31 December 2032 | 0.27 | 2.54 | 0.95 | 1.65 | 2.54 | not in service over 5 | Yes | 192 |
| W-2 back two years early (1 January 2033) | 0.27 | 4.59 | 0.85 | 0.45 | 4.59 | not in service over 5 | Yes, thin margin | 192 |
| W-2 kept on until 30 June 2027 | 0.19 | 3.66 | 1.12 | 1.29 | 3.66 | not in service over 5 | Yes, thin margin | 191 |
| Seal leaks 10 percent and W-2 never goes back on | 0.89 | 1.47 | 2.76 | 4.02 | 4.02 | not in service over 5 | Yes, thin margin | 196 |
| Seal leaks 2 percent of today's rate | 0.28 | 7.61 | 1.04 | 1.42 | 7.61 | Jan 2035 | No | 192 |
| Several things go wrong at once: seal and interceptor each six months late, interceptor 130 ft off line and at 40 gpm | 0.66 | 5.71 | 2.82 | 3.48 | 5.71 | Nov 2035 | No | 181 |
| Run 1, source stops weakening after August 2026 | 0 | 48.34 | 0 | 0 | 48.34 | Sep 2027 | No | - |
| Run 3, source stops weakening after August 2026 | 3.13 | 1.47 | 9.08 | 13.88 | 13.88 | not in service over 5 | No | - |
| Run 4, source stops weakening after August 2026 | 0.27 | 2.2 | 0.99 | 1.39 | 2.2 | not in service over 5 | Yes | 192 |
| Grid and solver checks |   |   |   |   |   |   |   |   |
| Case | W-1 highest in service | W-2 highest in service | W-3 highest in service | W-4 highest in service | Highest at any well in service | W-2 first over 5 | Holds? | Sewer MTBE, highest |
| 12 layers instead of 10, Run 1 | 0 | 48.27 | 0 | 0 | 48.27 | Sep 2027 | No | - |
| 12 layers instead of 10, Run 3 | 3.06 | 1.47 | 8.89 | 13.69 | 13.69 | not in service over 5 | No | - |
| 12 layers instead of 10, Run 4 | 0.27 | 2.21 | 0.98 | 1.38 | 2.21 | not in service over 5 | Yes | 191 |
| Dispersion cap removed (disp\_cap = 5), Run 1 | 0 | 47.78 | 0 | 0 | 47.78 | Sep 2027 | No | - |
| Dispersion cap removed (disp\_cap = 5), Run 3 | 3.32 | 1.53 | 9.04 | 13.3 | 13.3 | not in service over 5 | No | - |
| Dispersion cap removed (disp\_cap = 5), Run 4 | 0.3 | 2.3 | 1.04 | 1.42 | 2.3 | not in service over 5 | Yes | 183 |
| How MW-9D shows whether the seal is tight (Run 4, MTBE in ug/L on 1 January) |   |   |   |   |   |   |   |   |
| Flow still getting past the seal | 2028 | 2030 | 2032 | 2033 | 2034 | 2035 | MW-7 level in 2027, ft |   |
| None | 27.8 | 17 | 3.4 | 1.4 | 0.6 | 0.2 | 89.18 |   |
| 2 percent of the open-hole capacity | 27.9 | 20.8 | 12.4 | 11.6 | 11.2 | 10.8 | 89.15 |   |
| 10 percent of the open-hole capacity | 28.3 | 32.9 | 35.4 | 36.3 | 36 | 34.5 | 89.03 |   |

**Sheet: Uncertainty**

| 21 other parameter sets that still fit the field data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 sets drawn at random around the fitted set; 21 kept (misfit under 330; fitted set about 150). Each kept set was run through Runs 1 to 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result | Lowest | Middle | Highest | Fitted set |   |   |   |   |   |   |   |   |   |   |   |
| Run 1: W-2 peak, ug/L | 43.921 | 48.9876 | 51.9253 | 48.34 |   |   |   |   |   |   |   |   |   |   |   |
| Run 1: W-2 first over 5 | 2027-04-22 00:51 | 2027-09-06 11:24 | 2028-01-09 13:29 | 2027-09-10 20:08 |   |   |   |   |   |   |   |   |   |   |   |
| Run 2: W-2 peak, ug/L | 65.4939 | 70.5994 | 79.1273 | 70.25 |   |   |   |   |   |   |   |   |   |   |   |
| Run 2: W-2 first over 5 | 2027-04-22 00:51 | 2027-09-06 22:23 | 2028-01-09 22:59 | 2027-09-11 07:30 |   |   |   |   |   |   |   |   |   |   |   |
| Run 3: W-1 peak, ug/L | 2.6981 | 3.0506 | 3.6557 | 3.06 |   |   |   |   |   |   |   |   |   |   |   |
| Run 3: W-3 peak, ug/L | 8.0433 | 8.9361 | 10.1936 | 8.91 |   |   |   |   |   |   |   |   |   |   |   |
| Run 3: W-3 first over 5 | 2032-09-04 00:30 | 2033-07-31 07:18 | 2034-05-09 23:24 | 2033-08-16 08:10 |   |   |   |   |   |   |   |   |   |   |   |
| Run 3: W-4 peak, ug/L | 12.0493 | 13.6861 | 16.6503 | 13.74 |   |   |   |   |   |   |   |   |   |   |   |
| Run 3: W-4 first over 5 | 2033-02-17 13:52 | 2033-12-25 02:35 | 2034-12-28 04:08 | 2034-02-02 22:24 |   |   |   |   |   |   |   |   |   |   |   |
| Run 4: W-1 highest in service, ug/L | 0.2065 | 0.2613 | 0.3785 | 0.27 |   |   |   |   |   |   |   |   |   |   |   |
| Run 4: W-2 highest in service, ug/L | 1.7826 | 2.2337 | 3.3666 | 2.2 |   |   |   |   |   |   |   |   |   |   |   |
| Run 4: W-3 highest in service, ug/L | 0.7971 | 0.9448 | 1.2115 | 0.99 |   |   |   |   |   |   |   |   |   |   |   |
| Run 4: W-4 highest in service, ug/L | 0.9875 | 1.2128 | 1.6734 | 1.39 |   |   |   |   |   |   |   |   |   |   |   |
| Parameter sets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | Misfit | n\_sh | n\_dp | aL | aLd | aT | aTd | aV | Cs | lam\_s | cond\_sh | cond\_dp | Kmult\_dp | Kmult\_sh | Kvclay |
| 1 | 195.8 | 0.2248 | 0.2338 | 40.72 | 55.16 | 1.457 | 6.4 | 0.1022 | 36720 | 0.2385 | 293 | 1732 | 0.9942 | 0.985 | 0 |
| 2 | 218.6 | 0.2318 | 0.2215 | 38.55 | 61.15 | 1.656 | 6.383 | 0.0098 | 39590 | 0.2198 | 292.8 | 1333 | 0.9723 | 1.001 | 0 |
| 3 | 230.3 | 0.2286 | 0.2178 | 37.95 | 72.24 | 1.732 | 6.724 | 0.1083 | 40930 | 0.2431 | 302.9 | 1278 | 1.015 | 0.9739 | 0 |
| 4 | 259.2 | 0.2379 | 0.2372 | 37.04 | 65.97 | 1.572 | 6.363 | 0.1059 | 37090 | 0.1975 | 317.9 | 1384 | 1.037 | 1.052 | 0 |
| 5 | 280.9 | 0.2567 | 0.1948 | 42.12 | 70.87 | 1.666 | 6.089 | 0.2961 | 36090 | 0.1998 | 344 | 770.9 | 0.982 | 1.062 | 0 |
| 6 | 291.1 | 0.2412 | 0.2004 | 39.6 | 76.08 | 1.969 | 7.099 | 0.0314 | 40520 | 0.2694 | 303.1 | 1004 | 1.024 | 0.9912 | 0 |
| 7 | 233.2 | 0.2314 | 0.2372 | 40.74 | 96.81 | 1.522 | 6.729 | 0.0224 | 37430 | 0.1923 | 318.5 | 1221 | 1.015 | 0.9971 | 0 |
| 8 | 296.3 | 0.2315 | 0.2379 | 39.71 | 51.6 | 1.449 | 7.835 | 0.1225 | 41150 | 0.3477 | 290.9 | 1238 | 1.028 | 1.008 | 0 |
| 9 | 225.8 | 0.2329 | 0.1967 | 37.57 | 47.11 | 1.612 | 6.092 | 0.1459 | 38960 | 0.2579 | 316.5 | 1035 | 0.9735 | 1.016 | 0 |
| 10 | 230.1 | 0.2177 | 0.2146 | 35.83 | 91.59 | 1.495 | 6.61 | 0.0384 | 37980 | 0.2196 | 320.8 | 1104 | 0.9505 | 0.9544 | 0 |
| 11 | 200 | 0.2228 | 0.2148 | 35.44 | 47.95 | 1.701 | 6.97 | 0.0669 | 39190 | 0.2766 | 312.7 | 1298 | 1.009 | 0.9586 | 0 |
| 12 | 209.1 | 0.2196 | 0.2317 | 37.93 | 61.77 | 1.503 | 6.557 | 0.0723 | 35080 | 0.1848 | 299.7 | 1643 | 0.9697 | 0.9853 | 0 |
| 13 | 215.3 | 0.2195 | 0.2026 | 36.72 | 65.98 | 1.602 | 6.316 | 0.1186 | 32180 | 0.1875 | 298.6 | 1164 | 1.028 | 0.9995 | 0 |
| 14 | 267.4 | 0.2282 | 0.2268 | 38.29 | 50.81 | 1.836 | 6.755 | 0.1778 | 38430 | 0.231 | 306 | 1243 | 1.016 | 0.9765 | 0 |
| 15 | 262.6 | 0.2254 | 0.2439 | 34.19 | 78.54 | 1.529 | 7.391 | 0.023 | 40490 | 0.2549 | 335 | 1157 | 1.023 | 0.9917 | 0 |
| 16 | 254.3 | 0.2231 | 0.2147 | 36.38 | 89.18 | 1.496 | 6.558 | 0.3136 | 38300 | 0.2893 | 327.6 | 998.4 | 0.9752 | 1.004 | 0 |
| 17 | 197.5 | 0.2226 | 0.2051 | 39.75 | 77.4 | 1.438 | 6.342 | 0.0138 | 36570 | 0.2309 | 281.5 | 1277 | 1.009 | 0.9819 | 0 |
| 18 | 238.3 | 0.2274 | 0.1914 | 38.34 | 116.8 | 1.474 | 7.035 | 0.1895 | 33650 | 0.1765 | 326.9 | 898.3 | 0.9962 | 1.004 | 0 |
| 19 | 319.7 | 0.2474 | 0.2076 | 41.21 | 52.31 | 1.385 | 6.229 | 0.0216 | 40000 | 0.2337 | 332.1 | 860.1 | 1.022 | 1.049 | 0 |
| 20 | 240.6 | 0.2369 | 0.2179 | 36.01 | 99.08 | 1.701 | 6.876 | 0.0778 | 36240 | 0.2 | 307.7 | 1308 | 1.018 | 1.032 | 0 |
| 21 | 299.2 | 0.2397 | 0.1899 | 37.44 | 51.05 | 1.556 | 7.008 | 0.0793 | 38930 | 0.2231 | 291.2 | 1088 | 0.9485 | 1.023 | 0 |

… (more columns in the original file)

**Sheet: Model set-up**

| What is in the model |   |   |   |
|---|---|---|---|
| Item | Value | Units | Where it comes from |
| Layers, sands, clay, levels at the edges, recharge | as v3 |   | Jin Brown's v3 workbook, unchanged. v3 reproduced to 0.01 ft at all eight calibration wells |
| Grid | 106 x 193 x 10 | rows, columns, layers | Refined to 20 ft round the leak and Map 11, 40 to 60 ft to W-2, up to 200 ft at the edges |
| Clay vertical conductivity | 0 | ft/day | v3; cores and pumping test 2.3E-05 to 5E-05 |
| Map 11 open well, shallow side | 317 | ft2/day | Fitted: water stands at 79.7 ft, shallow levels, W-2 chloride |
| Map 11 open well, deep side | 1100 | ft2/day | Fitted as above |
| Flow down Map 11, 2026 | 12.7 | gpm | Computed |
| Effective porosity, shallow sand | 0.228 |   | Fitted; core total porosity 0.37 |
| Effective porosity, deep sand | 0.219 |   | Fitted; core total porosity 0.36 to 0.39 |
| Effective porosity, clay | 0.4 |   | Assumed, no effect on results |
| Spreading along flow, shallow / deep | 38 / 65 | ft | Fitted |
| Spreading sideways, shallow / deep | 1.55 / 6.7 | ft | Fitted |
| Spreading up and down | 0.06 | ft | Weakly set by the data |
| Source, upper half of shallow sand, 23 Nov 2020 to 30 Jun 2022 | 37500 | ug/L | Fitted; direct push July 2022 gave 38,000 to 44,000 |
| Source area | 100 x 100 | ft | x 3260 to 3360, y 3840 to 3940. Letter says about 80 x 80 centred on MW-1; enlarged 20 ft south and east so it reaches MW-2, which reads the same as MW-1 |
| Weakening of source after June 2022 | 0.185 | per year | Fitted to MW-1 and MW-2; halves every 3.7 years |
| MTBE breakdown | 0 | per day | TBA stays at 1.1 to 1.3 percent of MTBE from MW-1 to MW-7, so no sign of breakdown |
| MTBE held back by the sand | none |   | Organic carbon under 0.0002 |
| Packing shed well | 70 | gpm | v3, assumed unchanged to 2046 |
| Plant pumping 2004 to Aug 2026 | average by period |   | Plant records: 2004 to 2012 and 2013 to 2026 averages (yearly rates vary by under 2 percent) |
| Water levels | steady for each pumping period |   | Deep sand storage about 2E-04: levels settle in days, MTBE takes years |

… (2 more sheets in the original file: Other limits, Code checks)

## MTBE\_transport\_memo.docx

[Open the file](output/MTBE_transport_memo.docx) · Word document, 568 KB

**MEMORANDUM**

**To:** Beverly Williamson, Director of Water and Utilities

**From:** Eric Singh, Senior Water Resources Engineer

**Date:** September 25, 2026

**Subject:** MTBE and the plant wells: transport model results and the position for October 1

#### The answer

**Neither proposal protects the plant.** An open 1961 irrigation well on Tract 14 (map no. 11) is carrying shallow water, and the MTBE in it, through the clay into our deep sand at about 14 gpm. MTBE has already reached W-2: 0.6 ug/L on August 18. The three shallow wells leave that hole open. Shutting W-2 off sends the MTBE on to W-3 and W-4.

**Position for October 1: do not support the three-well system as drawn. Support it with these changes, in this order:**

1.  **Plug the Tract 14 well by December 31, 2026.** Dos Puentes holds the access agreement.

2.  **Shut W-2 off on January 1, 2027.** W-1 and W-3 carry 2027 at 575 gpm each. W-1, W-3 and W-4 carry 633 gpm each from January 2028 through 2035. W-2 returns in January 2036.

3.  **Pump a new deep recovery well on our land, RD-1, at 50 gpm** to the City sewer. Plant grid (5900, 4030), from July 1, 2027 through December 31, 2036.

4.  **Pump one of Dos Puentes’ three wells, RW-2, at 10 gpm** at the location they drew (4350, 3850), from July 1, 2027, only after the Tract 14 well is plugged.

| **Run**                         | **W-1**                     | **W-2**                                                               | **W-3**                                                  | **W-4 (on from 2028)**                                    |
|---------------------------------|-----------------------------|-----------------------------------------------------------------------|----------------------------------------------------------|-----------------------------------------------------------|
| **1. Nothing done**             | never over; below 0.1       | Over **Aug 2027**; peak **46** (May 2030); under Mar 2044             | never over; below 0.1                                    | never over; below 0.1                                     |
| **2. Dos Puentes’ three wells** | never over; below 0.1       | Over **Aug 2027**; peak **62** (Oct 2030); under Feb 2045             | never over; below 0.1                                    | never over; below 0.1                                     |
| **3. W-2 off (Mason)**          | never over; peak 2.2 (2036) | Off. Groundwater there reaches 155 and is still 19 at the end of 2046 | Over **Oct 2033**; peak **8** (Apr 2036); under Feb 2041 | Over **Dec 2033**; peak **13** (Feb 2037); under Sep 2044 |
| **4. Recommended**              | never over; peak 0.2 (2033) | Off 2027 to 2035; **peak 2.0** after it returns (2037)                | never over; peak 1.2 (2034)                              | never over; peak 1.9 (2035)                               |

MTBE in ug/L against William’s limit of 5.0 at each well. Dates are when the model crosses the limit.

**How sure.** PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER

#### What is happening underground

Dos Puentes’ letter is right that the clay is intact in every boring. The path is a well, not the clay. The Tract 14 well stands 810 ft east of the release and 57 ft from MW-7. Its casing is slotted from 52 to 206 ft, so it is open to both sands. Five separate measurements point to it:

- **Water level.** It stands at 79.7 ft in the casing, between the shallow sand (about 88 ft) and the deep sand (about 76 ft). Water is moving through.

- **Salt in the casing.** Conductivity is about 9,600 all the way to 205 ft. That is shallow water. Our wells read about 2,600.

- **Salt at W-2.** Chloride rose from about 530 to 605 mg/L after 2008. W-1 and W-3 have not moved from 520. The extra salt equals about 14 gpm of shallow water.

- **Jin’s v3 flow model** read high at every shallow well, worst at MW-7. Adding the open well cut the average error from 0.66 to 0.07 ft. I changed nothing else in v3.

- **MW-9D.** Its chloride has held near 675 mg/L, against about 520 in clean deep water, and its MTBE doubled from January to July 2026. Water carried down by drilling would have faded.

MW-9S and MW-10 are clean because the open well takes the water before it reaches them. The plume has not stopped. MTBE is not breaking down to any degree I can see: its main breakdown product stays near 1 percent of the MTBE from the source to MW-7.

(picture: Figure 1. The open well links the two sands. Top: plan view. Bottom: section. Colors show modelled MTBE on January 1, 2027.)

*Figure 1. The open well links the two sands. Top: plan view. Bottom: section. Colors show modelled MTBE on January 1, 2027.*

#### How well the model matches the field data

I rebuilt v3 (it reproduces Jin’s reported levels to 0.01 ft), refined the grid to 20 ft near the plume, added the open well, and fitted the MTBE and chloride history. Of 233 MTBE results, 218 agree within a factor of 1.5, or are below detection in both. Water levels agree within 0.2 ft at all 16 monitoring wells.

(picture: Figure 2. Fit to field data. Dots are measured, lines are the model, open triangles are non-detects. MTBE axes are logarithmic.)

*Figure 2. Fit to field data. Dots are measured, lines are the model, open triangles are non-detects. MTBE axes are logarithmic.*

Two misses matter. The model puts 1 to 2 ug/L at MW-3, upgradient, which has never had a detection. It also reads MW-7 about 30 percent low in July 2026 (760 against 1,070). The fit at MW-9D and W-2, which controls our wells, is within about 15 percent. W-2 has only two detections so far, and both were used in the fit, so they do not test it independently.

#### The three runs you asked for

(picture: Figure 3. MTBE at the plant wells. The scale is logarithmic: each gridline is ten times the one below. Dashed red: W-2 is off and the line is the groundwater around it.)

*Figure 3. MTBE at the plant wells. The scale is logarithmic: each gridline is ten times the one below. Dashed red: W-2 is off and the line is the groundwater around it.*

**1. Nothing done.** W-2 goes over in August 2027 and stays over for more than 16 years. It draws in the whole deep plume, which is why the other three stay clean. When W-4 starts and the plant pumps 1,900 gpm, the leak down the open well grows from 14 to about 23 gpm.

**2. Dos Puentes’ three wells.** W-2 still goes over in August 2027, and peaks higher. The wells sit 240 ft beyond the open well. They pull the plume toward it faster, and most of the MTBE still goes down the hole: the three wells together never recover water above about 110 ug/L. They also use the whole 60 gpm the City allows.

**3. W-2 off.** The deep plume passes W-2 and splits. W-3 and W-4 both go over in late 2033, with Line 4 depending on them. The two could not be shut down without losing two-thirds of supply. Around the idle W-2, chloride reaches about 920 mg/L and MTBE 155 ug/L, so it would not be available as a backup.

#### What holds: the recommended plan

| **Period**                  | **W-1** | **W-2** | **W-3** | **W-4**      | **Plant total** | **RD-1 (deep)** | **RW-2 (shallow)** |
|-----------------------------|---------|---------|---------|--------------|-----------------|-----------------|--------------------|
| **2027**                    | 575     | off     | 575     | not equipped | 1,150           | 50 from July 1  | 10 from July 1     |
| **2028 to 2035, each year** | 634     | off     | 633     | 633          | 1,900           | 50              | 10                 |
| **2036**                    | 475     | 475     | 475     | 475          | 1,900           | 50              | 10                 |
| **2037 to 2046, each year** | 475     | 475     | 475     | 475          | 1,900           | off             | 10\*               |

Average gpm. \*Needs the City to renew its authorization, which ends December 31, 2036.

**It meets all three tests.** Demand is met every year. Every pump runs between 250 gpm and its limit. Recovery totals 60 gpm, and the mixed discharge stays under 400 ug/L against the City’s 2,000. No well in service goes above 2.0 ug/L MTBE or 560 mg/L chloride. The year-by-year check is in the workbook.

**Plugging the Tract 14 well.** Clean it out to the bottom (about 209 ft). Because the casing is slotted through the clay, cement inside it is not enough: perforate across the clay, about 90 to 117 ft, and pressure-grout outside the casing. Then cement it bottom to top, about 200 sacks. Some 1,300 gallons of MTBE-bearing water will be displaced and must be hauled away, because the City authorization does not start until January 1, 2027.

**RD-1.** It catches the MTBE already in the deep sand. Set and pressure-grout a steel casing into the clay before drilling deeper, as was done at MW-9D, so that we do not make a second hole. Screen both deep sands, about 115 to 195 ft. The ground there is clear and west of the trailer yard.

**RW-2.** Once the hole is plugged, the shallow plume will start moving east again. With no shallow pumping, the model puts about 5,000 ug/L at MW-10 in the 2030s and takes the plume under our land. At 10 gpm, RW-2 holds it.

**Bringing W-2 back.** January 2036 is the planning date. The test is William’s rule, applied to the idle well: four monthly samples in a row under 2.5 ug/L.

| **If this changes**                             | **Highest W-3 / W-4** | **W-2 when pumping** | **Holds?**             |
|-------------------------------------------------|-----------------------|----------------------|------------------------|
| **Plug only; keep Mason’s rates**               | below 0.1 / below 0.1 | 30                   | No                     |
| **Plug and shut W-2, no recovery wells**        | 2.9 / 5.2             | 4.9                  | No                     |
| **Shut W-2 and recover, but never plug**        | 3.1 / 4.2             | 36                   | No                     |
| **Full plan, but W-2 left on**                  | below 0.1 / below 0.1 | 13                   | No                     |
| **Full plan, plug six months late**             | 1.5 / 2.4             | 2.7                  | Yes                    |
| **Full plan, recovery wells six months late**   | 1.4 / 2.3             | 2.1                  | Yes                    |
| **Full plan, 30 gpm to each recovery well**     | 1.7 / 3.0             | 3.0                  | Yes, less margin       |
| **Full plan, plug leaks (about 3 gpm gets by)** | 1.8 / 2.5             | 27                   | Only with W-2 kept off |

**The weak point is spare capacity.** From 2028 through 2035 the plan runs three wells at 633 of their 650 gpm, the same as Mason’s idea. If one fails, the plant is about 600 gpm short and W-2 cannot fill in.

#### How sure I am, and what would change my mind

PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER PLACEHOLDER
