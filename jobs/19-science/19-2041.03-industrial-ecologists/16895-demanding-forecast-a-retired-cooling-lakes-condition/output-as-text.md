# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Mound\_Slough\_forecast\_model.xlsx

[Open the file](output/Mound_Slough_forecast_model.xlsx) · Excel workbook, 8.9 MB

**Sheet: Start here**

| Mound Slough Reservoir: condition forecast, 2030 to 2041 |   |   |
|---|---|---|
| Working model behind the memo to the Lands Committee. Options A, B and C from term sheet draft 3 (November 20, 2026). |   |   |
| To rerun it when the terms change |   |   |
| If this changes | Do this | Where |
| Option B floor level | Type the new level for each month in the Option B column. Use a higher level for February to July only, if that is what is agreed. | Assumptions, E60 to E71 |
| Option C pumping target, pump size or yearly limit | Type the new level by month, the new ac-ft per day (1 cfs = 1.983), or the new yearly limit. | Assumptions, F60 to F71; F52; F53 |
| Water-right amendment is late or refused | Set the first year pumping is allowed under Option C. 2099 means never. | Assumptions, F55 |
| The Trust gets its own stored-water contract | Enter the yearly volume for Option C. | Assumptions, F54 |
| Gas unit runs more or less | Change the MWh for Option B. | Assumptions, E51 |
| River flow thresholds in an amended certificate | Change the two cfs values. | Assumptions, H19 and H20 |
| A new survey of the bar | Enter the new high point in Plant Datum (GPS elevation + 0.90 ft). | Assumptions, H40 |
| A measured seepage rate | Enter it as ac-ft a month per foot of head, then check the fit on Calibration. | Assumptions, H11 |
| Then read Results. Excel recalculates the whole file in a few seconds. The memo numbers are the central case (case 2, no entries in column H). The Sensitivity sheet does not update; see the note on it. |   |   |
| What is in the file |   |   |
| Sheet | What it holds | Live or fixed |
| Assumptions | Every input, with worse, central and better values and a source for each; option terms; lake shape; custom weather. | Inputs |
| Results | 2032 and 2041 by option, year-by-year table, charts. | Live |
| One weather run | Month-by-month picture for any single weather history you pick. | Live |
| Sensitivity | What moves the answer, ranges, and the effect of changes to the deal. | Fixed |
| Judgments and gaps | What we assumed, what did not add up, what is missing. | Text |
| Tidewrack check | Reproduces the Tidewrack dry case, then adds seepage. | Live |
| Calibration | Fit to the 2012-2026 record: water, salt, phosphorus, algae. | Live |
| Start\_2030, Bar survey, Sediment, Fish | Supporting calculations. | Live |
| Years | Each option x year x weather run, with the rookery test. | Live |
| Sim\_A, Sim\_B, Sim\_C | The monthly model. Identical formulas; only the option terms differ. | Live |
| Weather, River daily | Bluestem site record and river flow. | Data |
| How the model works |   |   |
| Each month: lake storage + rain + slough inflow + pumping - evaporation - seepage - plant use = new storage. Anything above 68.0 ft spills. Level and area come from the 2010 survey table. |   |   |
| Dissolved solids and phosphorus are carried with the water. Phosphorus also settles to the mud and comes back out of it in warm months; the store in the mud runs down slowly. |   |   |
| Each option is run through 41 weather histories: 1985-1996 weather, 1986-1997 weather, and so on. River flow on those same days decides when pumping is allowed. The middle result is "ordinary"; the result 1 history in 10 falls below is "dry". |   |   |
| Rookery: if the lowest level from March to July is no higher than the bar plus the depth coyotes have waded, that season is lost. Two losses within four years count as the colony gone for good. |   |   |
| Colors: yellow = input; green = value in use or key result; grey sheet tabs = workings you should not need to touch. |   |   |
| Self-checks |   |   |
| Check | Result | Expected |
| Option A: water in less water out less change in storage (ac-ft) | 0 | 0 |
| Option B: water in less water out less change in storage (ac-ft) | 0 | 0 |
| Option C: water in less water out less change in storage (ac-ft) | 0 | 0 |
| Tidewrack dry case reproduced with no seepage (ft PD) | 65.5 | 65.5, as in their Figure 1 |
| Case being run | Central case and draft 3 terms, as reported in the memo | Central case |

**Sheet: Assumptions**

| Assumptions: change things here |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. To change one number, type it in "Your value" (column H). To run the whole set pessimistic or optimistic, change the case in C4. Everything else recalculates. |   |   |   |   |   |   |   |   |   |   |   |
| Case to run (1 = worse for the lake, 2 = central, 3 = better for the lake) |   | 2 | Central case and draft 3 terms, as reported in the memo |   |   |   |   |   |   |   |   |
| Assumption | Name used in formulas | Unit | Worse | Central | Better | VALUE IN USE | Your value | Where it comes from |   |   |   |
| LAKE AND WATER BALANCE |   |   |   |   |   |   |   |   |   |   |   |
| Lake level on January 1, 2030 | StartStage | ft PD | 67 | 67.5 | 68 | 67.5 |   | Term sheet, section 2. |   |   |   |
| Open-water evaporation as a share of pan evaporation | PanK | ratio | 0.76 | 0.73 | 0.7 | 0.73 |   | Fitted to the 2012-2026 operating record together with seepage and plant use (Calibration). Tidewrack used 0.70. |   |   |   |
| Extra evaporation for a warmer climate | EvapMult | multiplier | 1.05 | 1 | 1 | 1 |   | Site air temperature has risen about 0.4 F per decade since 1985, but pan evaporation and rain show no trend, so the central case adds nothing. |   |   |   |
| Seepage per foot of water above outside ground | SeepRate | ac-ft/month/ft | 33 | 30 | 28 | 30 |   | Salt balance gives about 30, water balance 30 to 33 (Calibration). At 67.6 ft, 30 means about 3,460 ac-ft a year. South drains alone carry 630 gpm, about 1,000 ac-ft a year, at that level. |   |   |   |
| Ground level outside the levee | GroundEl | ft PD | 58 | 58 | 58 | 58 |   | A. Olson email, December 2, 2026. The three toe-drain readings fit a straight line from this level. |   |   |   |
| Plant water use | PlantUse | gal/kWh | 0.52 | 0.495 | 0.47 | 0.495 |   | Fitted (Calibration). Matters for Option B only. Tidewrack used 0.71, which includes the seepage. Assumes the converted unit keeps its steam cycle. |   |   |   |
| Slough inflow adjustment | SloughMult | multiplier | 0.85 | 1 | 1.1 | 1 |   | 1.0 = runoff behaves as it did in 2012-2026. |   |   |   |
| Slough runoff: rain threshold | SloughThr | in/month | 2.4 | 2.4 | 2.4 | 2.4 |   | Fitted to the metered weir record; fills in 1985-2011, when there was no weir record. Gives the same long-term mean as Tidewrack (about 1,740 ac-ft a year). |   |   |   |
| Slough runoff per inch above threshold | SloughSlope | ac-ft/in | 75.7 | 75.7 | 75.7 | 75.7 |   | As above. Misses the metered months by about 33 ac-ft on average. |   |   |   |
| Runoff from exposed lakebed, relative to the pasture | BedRunoff | ratio | 0 | 1 | 1.5 | 1 |   | Judgment. Dry lakebed inside the levees is assumed to shed rain like the slough pasture (about a third of rainfall). |   |   |   |
| RIVER PUMPING RULES |   |   |   |   |   |   |   |   |   |   |   |
| Minimum river flow to pump, March-June | ThrSpring | cfs | 2000 | 2000 | 2000 | 2000 |   | Certificate 12-9417A, condition 5C. |   |   |   |
| Minimum river flow to pump, July-February | ThrRest | cfs | 1500 | 1500 | 1500 | 1500 |   | Certificate 12-9417A, condition 5C. |   |   |   |
| Share of allowed days the Option C pump actually runs | PumpAvail | ratio | 0.85 | 1 | 1 | 1 |   | Central case takes the pump at its full rating every allowed day. One refurbished pump with no spare will do somewhat worse. |   |   |   |
| WATER QUALITY |   |   |   |   |   |   |   |   |   |   |   |
| River dissolved solids, permit water | RivTDSp | mg/L | 419 | 419 | 419 | 419 |   | Volume-weighted, months with no contract water, 2012-2026. |   |   |   |
| River dissolved solids, contract water | RivTDSc | mg/L | 514 | 514 | 514 | 514 |   | Volume-weighted, months with contract water (low river). |   |   |   |
| River phosphorus, permit water | RivTPp | ug/L | 293 | 293 | 293 | 293 |   | As above. |   |   |   |
| River phosphorus, contract water | RivTPc | ug/L | 262 | 262 | 262 | 262 |   | As above. |   |   |   |
| Slough dissolved solids | SloughTDS | mg/L | 150 | 150 | 150 | 150 |   | Nine samples in 2018-19. Thin. |   |   |   |
| Slough phosphorus | SloughTP | ug/L | 300 | 250 | 200 | 250 |   | Nine samples in 2018-19. Thin. |   |   |   |
| Rain dissolved solids | RainTDS | mg/L | 10 | 10 | 10 | 10 |   | Typical coastal value; judgment. Minor. |   |   |   |
| Phosphorus falling from the air | DepP | mg/m2/yr | 30 | 30 | 30 | 30 |   | Backed out of the Tidewrack load figure. Minor. |   |   |   |
| Dissolved solids on January 1, 2030 | StartTDS | mg/L | 1200 | 1010 | 900 | 1010 |   | Start\_2030 sheet: today about 1,200, easing after Unit 1 closes in 2027. |   |   |   |
| Total phosphorus on January 1, 2030 | StartTP | ug/L | 75 | 64 | 55 | 64 |   | Average of December and January samples, 2023-2026. The lake forgets this within a year. |   |   |   |
| Settling rate of phosphorus | SettleV | m/yr | 15 | 17.3 | 20 | 17.3 |   | Fitted to 177 months of lake phosphorus (Calibration). |   |   |   |
| Phosphorus released from the mud at 84 F | SedRelease | mg/m2/month | 135 | 158 | 186 | 158 |   | Fitted jointly with settling; move the two together. (Settling 15 goes with 135, 20 with 186.) |   |   |   |
| How fast mud release rises with temperature | SedTheta | per F | 1.046 | 1.042 | 1.0385 | 1.042 |   | Fitted. |   |   |   |
| Mud release after closure, relative to today | SedMult | multiplier | 1.15 | 1 | 0.85 | 1 |   | Judgment. A cooler lake pulls this down; losing the circulating pumps, so less oxygen at the bottom, pushes it up. |   |   |   |
| Phosphorus in the top 4 in. of mud that can be released | SedPool0 | kg | 102000 | 79000 | 55000 | 79000 |   | Trust cores, October 2023 (Sediment sheet). Central: loosely sorbed + iron-bound. Worse: adds organic. Better: only the part above the deep background. |   |   |   |
| Phosphorus buried for good each year at today's store | NetRet | kg/yr | 3150 | 4200 | 5250 | 4200 |   | External load less what leaves in seepage and releases (Calibration). |   |   |   |
| ROOKERY |   |   |   |   |   |   |   |   |   |   |   |
| High point of the easiest crossing, January 2024 | Sill2024 | ft PD | 64.4 | 64.4 | 64.4 | 64.4 |   | Trust GPS survey, 63.50 ft NAVD88 + 0.90 ft (Bar survey). Not 63.5 ft PD. |   |   |   |
| How fast the bar is rising | BarRise | ft/yr | 0.08 | 0.0577 | 0 | 0.0577 |   | 2010 to 2024 surveys. Better case: the rise was all Harvey mud and has stopped. |   |   |   |
| Water depth at which coyotes crossed | CrossDepth | ft | 1.6 | 1.3 | 1.2 | 1.3 |   | Warden log: crossed June 3-4, 2011 at 1.3 ft. No crossing seen at 1.6 ft (May 28, 2011) or 1.75 ft (June 30, 2023). |   |   |   |
| Years the colony needs to recover | RecoverYrs | years | 4 | 4 | 4 | 4 |   | 2011 loss, back near old numbers in 2015. A second loss inside this window is counted as the colony gone for good (state biologist, log entry 2012-05-05). |   |   |   |
| FISH |   |   |   |   |   |   |   |   |   |   |   |
| Coldest 3-day lake temperature that ends the tilapia | FishKillT | F | 48.8 | 47.1 | 44.2 | 47.1 |   | Kettner Pond stock vanished in the winter it reached 47.1 F. About half the lake's tilapia died at 44.2 F in December 2022. |   |   |   |
| How much warmer the unheated lake stays than Kettner Pond | FishOffset | F | 0 | 0.8 | 0.8 | 0.8 |   | December 2022, both units off: lake 44.2 F, pond 43.4 F. |   |   |   |
| OPTION TERMS: change these when the term sheet changes |   |   |   |   |   |   |   |   |   |   |   |
| The three options run through identical formulas. Only this block makes them differ, so any option can be rewritten here. |   |   |   |   |   |   |   |   |   |   |   |
| Term |   | Unit | Option A | Option B | Option C |   |   | Where it comes from |   |   |   |
| Plant output in the season |   | MWh/yr | 0 | 910000 | 0 |   |   | Term sheet, Option B. A planning number, not a commitment (A. Olson). |   |   |   |
| River pump capacity |   | ac-ft/day | 0 | 89.26 | 29.75 |   |   | B: 45 cfs, certificate 3B. C: 15 cfs, A. Olson and term sheet. |   |   |   |
| Most water pumped under the permit in a year |   | ac-ft/yr | 0 | 28000 | 3500 |   |   | B: certificate limit. C: Trust operating budget, term sheet. |   |   |   |
| Most contract (stored) water in a year |   | ac-ft/yr | 0 | 99999 | 0 |   |   | B: Bluestem keeps the contract; its volume limit is not in the folder, so none is set. C: not assignable, and ends December 31, 2029. |   |   |   |
| First year pumping is allowed |   | year | 2030 | 2030 | 2030 |   |   | C: set later to test a slow water-right amendment; set to 2099 if the amendment is refused. |   |   |   |
| Last year pumping is allowed |   | year | 2041 | 2041 | 2041 |   |   | B: term ends December 31, 2041. |   |   |   |
| Level the pumps hold, by month (ft PD). 52 = no pumping. |   |   |   |   |   |   |   |   |   |   |   |
| Month | Month no. |   | Option A | Option B | Option C | Share of plant output |   |   | A: storage (ac-ft) | B: storage (ac-ft) | C: storage (ac-ft) |
| January | 1 |   | 52 | 65.5 | 67 | 0 |   | B: floor of 65.5 ft at all times (term sheet). The model assumes Bluestem does what it has promised and no more. C: pump below 67.0 ft. | 0 | 12532.5 | 15925 |
| February | 2 |   | 52 | 65.5 | 67 | 0 |   |   | 0 | 12532.5 | 15925 |
| March | 3 |   | 52 | 65.5 | 67 | 0 |   |   | 0 | 12532.5 | 15925 |
| April | 4 |   | 52 | 65.5 | 67 | 0 |   |   | 0 | 12532.5 | 15925 |
| May | 5 |   | 52 | 65.5 | 67 | 0.1682 |   | Plant output share follows Unit 2, May to September, 2012-2026. | 0 | 12532.5 | 15925 |

… (36 more rows in the original file)

**Sheet: Results**

| Results by option |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live. Ordinary = the middle of 41 replays of 1985-2025 weather. Dry = only 1 replay in 10 is worse that year. 2011 repeat = the drought of record falls in that very year. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Central case and draft 3 terms, as reported in the memo |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Now | Option A: full closure |   | Option B: seasonal gas unit |   | Option C: Trust pumps |   | Tidewrack |   |   |   |   |   |   |
|   | Unit | 2024-26 | 2032 | 2041 | 2032 | 2041 | 2032 | 2041 | 2032 |   |   |   |   |   |   |
| LAKE LEVEL AND SIZE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Level, ordinary year (average) | ft PD | 67.6318 | 66.062 | 64.8344 | 65.9754 | 65.8969 | 67.1774 | 67.1774 | within 1 ft of full |   |   |   |   |   |   |
| Area, ordinary year | acres | 2388.72 | 2242.01 | 2092.07 | 2234.01 | 2229.8 | 2350.08 | 2350.08 |   |   |   |   |   |   |   |
| Level, dry year (1 in 10) | ft PD |   | 63.6553 | 61.9416 | 65.6215 | 65.6039 | 66.0399 | 65.951 |   |   |   |   |   |   |   |
| Area, dry year | acres |   | 1914 | 1588.95 | 2198.91 | 2196.53 | 2242.01 | 2240.52 |   |   |   |   |   |   |   |
| Level, wet year (1 in 10) | ft PD |   | 67.513 | 66.3495 | 66.7984 | 66.7984 | 67.6402 | 67.5602 |   |   |   |   |   |   |   |
| Lowest month if 2011 repeats that year | ft PD |   | 61.5669 | 60.7316 | 65.5 | 65.5 | 63.9921 | 63.9921 | 65.5 |   |   |   |   |   |   |
| Area in that month | acres |   | 1503.88 | 1299.24 | 2182.5 | 2182.5 | 1978.53 | 1978.53 |   |   |   |   |   |   |   |
| Level if every year is average | ft PD |   | 66.2424 | 64.7047 | 65.6437 | 65.6437 | 67.0888 | 67.0888 | 68 |   |   |   |   |   |   |
| ROOKERY |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bar high point | ft PD | 64.4 | 64.8812 | 65.4005 | 64.8812 | 65.4005 | 64.8812 | 65.4005 | 63.6 |   |   |   |   |   |   |
| Lake level at which coyotes can cross | ft PD | 65.7 | 66.1812 | 66.7005 | 66.1812 | 66.7005 | 66.1812 | 66.7005 | 63.6 |   |   |   |   |   |   |
| Lowest level March-July, ordinary year | ft PD |   | 65.7548 | 64.4861 | 65.5 | 65.5 | 67 | 67 |   |   |   |   |   |   |   |
| Water over the bar then, ordinary year | ft |   | 0.8736 | -0.9144 | 0.6188 | 0.0995 | 2.1188 | 1.5995 |   |   |   |   |   |   |   |
| Chance coyotes can cross in that year | % |   | 0.6098 | 0.9756 | 0.7561 | 0.9756 | 0.1707 | 0.3415 | 0% |   |   |   |   |   |   |
| Chance of at least one lost season by then | % |   | 0.7317 | 1 | 0.8537 | 1 | 0.2683 | 1 | 0% |   |   |   |   |   |   |
| Chance the colony is gone for good by then | % |   | 0.4878 | 1 | 0.6098 | 1 | 0.0976 | 0.878 | 0% |   |   |   |   |   |   |
| NUTRIENTS AND ALGAE (yearly averages, ordinary year) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total phosphorus | ug/L | 87.4735 | 65.079 | 47.8131 | 69.2775 | 54.4068 | 67.9581 | 52.981 | 20 |   |   |   |   |   |   |
| Total phosphorus, June-September | ug/L | 114.925 | 88.4219 | 65.4539 | 95.5983 | 77.7443 | 90.2436 | 69.4382 |   |   |   |   |   |   |   |
| Chlorophyll-a | ug/L | 49.6029 | 30.6768 | 20.1401 | 33.4093 | 24.0237 | 32.5439 | 23.1685 | below 8 |   |   |   |   |   |   |
| Chlorophyll-a, June-September | ug/L | 70.4667 | 46.6122 | 30.9182 | 51.8508 | 39.1035 | 47.9278 | 33.5151 |   |   |   |   |   |   |   |
| Water clarity (Secchi) | ft | 2.0191 | 2.4775 | 3.229 | 2.348 | 2.8897 | 2.3871 | 2.9564 | above 6 |   |   |   |   |   |   |
| Mud phosphorus store left | % of 2023 |   | 0.8795 | 0.6166 | 0.8953 | 0.6851 | 0.8912 | 0.6643 | not considered |   |   |   |   |   |   |
| DISSOLVED SOLIDS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average, ordinary year | mg/L | 1206.79 | 768.802 | 266.859 | 867.375 | 521.948 | 715.51 | 341.372 | declining |   |   |   |   |   |   |
| Average, dry year (1 in 10) | mg/L |   | 1182.53 | 482.937 | 1071.95 | 743.545 | 923.036 | 511.239 |   |   |   |   |   |   |   |
| Highest month if 2011 repeats that year | mg/L |   | 1803.93 | 660.544 | 1216.74 | 813.794 | 1247.65 | 592.075 |   |   |   |   |   |   |   |
| FISH |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chance the tilapia are gone or nearly so | % |   | 0.745 | 0.9958 | 0.745 | 0.9958 | 0.745 | 0.9958 | no change |   |   |   |   |   |   |
| PUMPING (yearly, over 2030-2041) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pumped under the permit, average | ac-ft |   |   | 0 |   | 1072.74 |   | 1647.57 | 0 |   |   |   |   |   |   |
| Contract water, average | ac-ft |   |   | 0 |   | 1051.39 |   | 0 | 0 |   |   |   |   |   |   |
| Contract water, heaviest year | ac-ft |   |   | 0 |   | 7204.42 |   | 0 | 0 |   |   |   |   |   |   |
| Share of years the yearly pumping limit is reached | % |   |   | 0 |   | 0 |   | 0.1768 |   |   |   |   |   |   |   |
| Pumping figures are 12-year averages, shown under 2041. Tidewrack looked only at closure without pumping (Option A); its rookery figures are for "every case examined". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How sure we are: see the Sensitivity sheet and the memo. The 41 replays share the same years, so treat percentages as rough odds, not precise probabilities. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year by year (feeds the charts) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | A ordinary | A dry | A wet | A nesting low, ordinary | A chance crossed by then | A TP | A TDS | B ordinary | B dry | B wet | B nesting low, ordinary | B chance crossed by then | B TP | B TDS | C ordinary |
| 2030 | 67.0941 | 66.2113 | 67.6946 | 66.7236 | 0.1707 | 70.6893 | 965.792 | 66.8142 | 66.2752 | 67.4576 | 66.421 | 0.2439 | 71.6945 | 1008.41 | 67.2131 |
| 2031 | 66.5802 | 64.2631 | 67.5467 | 65.9775 | 0.561 | 67.3323 | 878.749 | 66.1518 | 65.6723 | 67.1838 | 65.5088 | 0.6829 | 70.7775 | 978.143 | 67.2367 |
| 2032 | 66.062 | 63.6553 | 67.513 | 65.7548 | 0.7317 | 65.079 | 768.802 | 65.9754 | 65.6215 | 66.7984 | 65.5 | 0.8537 | 69.2775 | 867.375 | 67.1774 |
| 2033 | 65.6678 | 63.0643 | 67.2614 | 65.3457 | 0.878 | 62.6086 | 681.483 | 65.8969 | 65.6039 | 66.7984 | 65.5 | 0.9268 | 67.3566 | 787.192 | 67.1774 |
| 2034 | 65.4378 | 62.9047 | 67.1608 | 65.0635 | 0.9268 | 60.4372 | 600.194 | 65.8969 | 65.6039 | 66.7984 | 65.5 | 0.9756 | 65.6103 | 747.516 | 67.1774 |
| 2035 | 65.3826 | 62.8191 | 66.7377 | 64.8337 | 1 | 58.1475 | 507.362 | 65.8969 | 65.6039 | 66.7984 | 65.5 | 1 | 63.4373 | 665.071 | 67.1774 |
| 2036 | 65.1709 | 62.5144 | 66.6672 | 64.7397 | 1 | 56.2343 | 458.931 | 65.8969 | 65.6039 | 66.7984 | 65.5 | 1 | 61.9269 | 626.825 | 67.1774 |
| 2037 | 65.1293 | 62.4838 | 66.6187 | 64.6182 | 1 | 54.5311 | 409.509 | 65.8969 | 65.6039 | 66.7984 | 65.5 | 1 | 60.1593 | 604.118 | 67.1774 |
| 2038 | 65.0476 | 62.2324 | 66.5761 | 64.5475 | 1 | 52.7188 | 369.614 | 65.8969 | 65.6039 | 66.7984 | 65.5 | 1 | 58.5333 | 582.592 | 67.1774 |
| 2039 | 64.9583 | 62.0918 | 66.3731 | 64.5685 | 1 | 50.9664 | 324.506 | 65.8969 | 65.6039 | 66.7984 | 65.5 | 1 | 57.0097 | 549.027 | 67.1774 |
| 2040 | 64.9277 | 61.9954 | 66.3795 | 64.5685 | 1 | 49.4011 | 299.116 | 65.8969 | 65.6039 | 66.7984 | 65.5 | 1 | 55.5651 | 534.369 | 67.1774 |
| 2041 | 64.8344 | 61.9416 | 66.3495 | 64.4861 | 1 | 47.8131 | 266.859 | 65.8969 | 65.6039 | 66.7984 | 65.5 | 1 | 54.4068 | 521.948 | 67.1774 |

… (more columns in the original file)

(6 charts on this sheet)

**Sheet: One weather run**

| Look at one weather run |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick which past year plays the part of 2030 (or Custom). 2009 puts the 2011 drought in 2032; 2000 puts it in 2041. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2030 is played by | 2009 |   | 25 | run number |   |   |   |   |   |   |   |   |
| Month | A: level (ft PD) | B: level | C: level | Crossing level | A: TDS (mg/L) | B: TDS | C: TDS | A: TP (ug/L) | B: TP | C: TP | Weather year | Choices |
| 2030-01 | 67.3582 | 67.3582 | 67.3582 | 66.0658 | 1012.64 | 1012.64 | 1012.64 | 52.2183 | 52.2183 | 52.2183 | 2009 | 1985 |
| 2030-02 | 67.1158 | 67.1158 | 67.1158 | 66.0658 | 1031.67 | 1031.67 | 1031.67 | 47.1712 | 47.1712 | 47.1712 | 2009 | 1986 |
| 2030-03 | 67.3737 | 67.3737 | 67.3737 | 66.0658 | 981.831 | 981.831 | 981.831 | 51.1724 | 51.1724 | 51.1724 | 2009 | 1987 |
| 2030-04 | 67.2006 | 67.2006 | 67.2006 | 66.0658 | 990.392 | 990.392 | 990.392 | 55.9635 | 55.9635 | 55.9635 | 2009 | 1988 |
| 2030-05 | 66.9197 | 66.8201 | 67 | 66.0658 | 1014.39 | 1029.33 | 1007.5 | 63.7085 | 64.2498 | 65.2956 | 2009 | 1989 |
| 2030-06 | 66.9015 | 66.6869 | 67 | 66.0658 | 1003.39 | 1035.86 | 995.145 | 76.724 | 77.9176 | 77.9532 | 2009 | 1990 |
| 2030-07 | 66.5381 | 66.1983 | 66.9401 | 66.0658 | 1042.31 | 1099.88 | 1006.02 | 92.9574 | 95.0376 | 98.9511 | 2009 | 1991 |
| 2030-08 | 66.5542 | 66.0894 | 67 | 66.0658 | 1025.51 | 1104.27 | 986.96 | 96.8256 | 99.3975 | 101.066 | 2009 | 1992 |
| 2030-09 | 66.2337 | 65.6305 | 66.8232 | 66.0658 | 1061.21 | 1168.26 | 1005.98 | 94.746 | 97.3448 | 100.038 | 2009 | 1993 |
| 2030-10 | 66.0566 | 65.5 | 66.8778 | 66.0658 | 1074.4 | 1176.79 | 996.531 | 81.5131 | 83.5357 | 89.5232 | 2009 | 1994 |
| 2030-11 | 66.195 | 65.6593 | 67.007 | 66.0658 | 1034.77 | 1129.5 | 964.066 | 64.3983 | 65.034 | 69.9129 | 2009 | 1995 |
| 2030-12 | 66.4923 | 65.9914 | 67.2973 | 66.0658 | 972.897 | 1056.58 | 912.53 | 52.1808 | 52.2246 | 55.8916 | 2009 | 1996 |
| 2031-01 | 67.3264 | 66.8279 | 68 | 66.1235 | 852.807 | 916.73 | 810.51 | 45.924 | 45.9808 | 48.0415 | 2010 | 1997 |
| 2031-02 | 67.1751 | 66.6833 | 67.8398 | 66.1235 | 857.949 | 922.55 | 815.093 | 41.7127 | 41.6291 | 43.2766 | 2010 | 1998 |
| 2031-03 | 66.9168 | 66.4339 | 67.5695 | 66.1235 | 875.485 | 942.475 | 830.664 | 42.9536 | 42.9723 | 43.9908 | 2010 | 1999 |
| 2031-04 | 66.6094 | 66.136 | 67.2492 | 66.1235 | 901.778 | 972.458 | 853.916 | 49.1783 | 49.4377 | 49.7204 | 2010 | 2000 |
| 2031-05 | 66.0767 | 65.5 | 66.9657 | 66.1235 | 964.884 | 1060.53 | 890.292 | 63.3814 | 65.3395 | 68.6769 | 2010 | 2001 |
| 2031-06 | 66.4247 | 65.7656 | 67.3002 | 66.1235 | 902.373 | 1004.98 | 840.181 | 78.0508 | 80.8467 | 80.2384 | 2010 | 2002 |
| 2031-07 | 65.9775 | 65.5 | 66.8582 | 66.1235 | 953.795 | 1059.2 | 881.586 | 92.5647 | 101.809 | 93.8746 | 2010 | 2003 |
| 2031-08 | 65.8483 | 65.5 | 66.7983 | 66.1235 | 958.845 | 1061.63 | 881.49 | 100.846 | 112.308 | 102.676 | 2010 | 2004 |
| 2031-09 | 65.3896 | 65.5 | 66.3582 | 66.1235 | 1015.49 | 1092.05 | 927.695 | 98.0896 | 114.069 | 99.635 | 2010 | 2005 |
| 2031-10 | 65.3332 | 65.5 | 66.5061 | 66.1235 | 1009.05 | 1078.72 | 906.531 | 81.3746 | 91.4659 | 87.3446 | 2010 | 2006 |
| 2031-11 | 65.2875 | 65.5 | 66.8316 | 66.1235 | 1000.35 | 1064.41 | 872.989 | 63.4518 | 70.2656 | 75.6072 | 2010 | 2007 |
| 2031-12 | 65.2686 | 65.5 | 67 | 66.1235 | 986.346 | 1047.65 | 850.165 | 49.5416 | 54.0334 | 62.0414 | 2010 | 2008 |
| 2032-01 | 65.0142 | 65.5 | 67 | 66.1812 | 1013 | 1046.96 | 851.779 | 41.4608 | 50.0796 | 55.4224 | 2011 | 2009 |
| 2032-02 | 64.8834 | 65.5 | 67 | 66.1812 | 1020.69 | 1039.87 | 847.754 | 40.4747 | 48.6164 | 52.1784 | 2011 | 2010 |
| 2032-03 | 64.5219 | 65.5 | 66.8348 | 66.1812 | 1073.84 | 1047.77 | 867.2 | 44.395 | 57.6659 | 55.9189 | 2011 | 2011 |
| 2032-04 | 64.0704 | 65.5 | 66.3535 | 66.1812 | 1158.3 | 1071.27 | 918.256 | 50.4432 | 67.1886 | 57.0874 | 2011 | 2012 |
| 2032-05 | 63.811 | 65.5 | 66.3382 | 66.1812 | 1198.5 | 1080.17 | 922.755 | 62.4034 | 79.6952 | 70.4389 | 2011 | 2013 |
| 2032-06 | 63.5334 | 65.5 | 66.05 | 66.1812 | 1246.3 | 1099.13 | 952.523 | 85.597 | 101.409 | 87.5644 | 2011 | 2014 |
| 2032-07 | 62.8641 | 65.5 | 65.386 | 66.1812 | 1418.24 | 1147.57 | 1043.48 | 104.192 | 125.378 | 104.182 | 2011 | 2015 |
| 2032-08 | 62.4158 | 65.5 | 64.899 | 66.1812 | 1558.45 | 1181.6 | 1116.95 | 112.643 | 134.43 | 112.465 | 2011 | 2016 |
| 2032-09 | 61.9634 | 65.5 | 64.4105 | 66.1812 | 1735.96 | 1215.48 | 1205.87 | 106.921 | 131.018 | 108.56 | 2011 | 2017 |
| 2032-10 | 61.7241 | 65.5 | 64.1802 | 66.1812 | 1803.1 | 1216.74 | 1242.46 | 84.0412 | 106.37 | 88.5657 | 2011 | 2018 |
| 2032-11 | 61.6721 | 65.5 | 64.1008 | 66.1812 | 1792.78 | 1205.32 | 1241.95 | 58.7521 | 78.3275 | 64.6923 | 2011 | 2019 |
| 2032-12 | 61.5669 | 65.5 | 63.9921 | 66.1812 | 1803.93 | 1195.01 | 1247.65 | 44.5864 | 61.3991 | 49.9367 | 2011 | 2020 |
| 2033-01 | 62.1115 | 65.8539 | 64.7659 | 66.2389 | 1548.7 | 1112.67 | 1082.39 | 41.3883 | 48.876 | 52.7174 | 2012 | 2021 |
| 2033-02 | 62.7886 | 66.4064 | 65.7659 | 66.2389 | 1278.29 | 1005.79 | 927.273 | 41.5276 | 43.4664 | 54.0504 | 2012 | 2022 |
| 2033-03 | 62.8676 | 66.4155 | 66.0481 | 66.2389 | 1233.26 | 988.721 | 890.045 | 44.5818 | 45.199 | 56.3294 | 2012 | 2023 |
| 2033-04 | 62.6695 | 66.1815 | 66.1267 | 66.2389 | 1271.43 | 1010.05 | 885.365 | 54.535 | 53.9965 | 66.8776 | 2012 | 2024 |
| 2033-05 | 62.711 | 66.0431 | 66.301 | 66.2389 | 1238.58 | 1017.74 | 862.042 | 64.8311 | 63.5924 | 74.2451 | 2012 | 2025 |
| 2033-06 | 62.4017 | 65.5391 | 65.9464 | 66.2389 | 1317.92 | 1084.86 | 898.645 | 79.9512 | 78.8929 | 83.5879 | 2012 | Custom |
| 2033-07 | 62.4826 | 65.5 | 65.9206 | 66.2389 | 1271.41 | 1084.17 | 889.476 | 88.1354 | 90.1893 | 88.6963 | 2012 |   |
| 2033-08 | 62.0389 | 65.5 | 65.3927 | 66.2389 | 1412.32 | 1117.66 | 951.79 | 94.0481 | 107.899 | 94.5715 | 2012 |   |
| 2033-09 | 61.8099 | 65.5 | 65.133 | 66.2389 | 1467.87 | 1131.75 | 979.293 | 88.8917 | 105.982 | 91.0865 | 2012 |   |
| 2033-10 | 61.5521 | 65.5 | 64.8689 | 66.2389 | 1534.82 | 1135.31 | 1009.15 | 73.0873 | 91.2845 | 78.0479 | 2012 |   |
| 2033-11 | 61.6745 | 65.5349 | 64.9112 | 66.2389 | 1462.42 | 1110.76 | 985.291 | 54.7117 | 68.7641 | 60.7049 | 2012 |   |
| 2033-12 | 61.4787 | 65.5 | 64.7107 | 66.2389 | 1506.46 | 1109.67 | 1004.37 | 40.6734 | 56.0959 | 46.9867 | 2012 |   |
| 2034-01 | 61.4031 | 65.5 | 64.6808 | 66.2966 | 1506.5 | 1097.96 | 997.551 | 31.9007 | 45.3859 | 38.9555 | 2013 |   |
| 2034-02 | 61.3455 | 65.5 | 64.7195 | 66.2966 | 1503.44 | 1087.68 | 984.379 | 31.667 | 42.0233 | 39.0315 | 2013 |   |
| 2034-03 | 61.4015 | 65.5 | 65.0532 | 66.2966 | 1456.19 | 1073.27 | 937.924 | 41.837 | 46.2692 | 52.3323 | 2013 |   |
| 2034-04 | 61.017 | 65.5 | 64.9731 | 66.2966 | 1592.94 | 1082.85 | 958.532 | 49.1598 | 60.5488 | 61.7957 | 2013 |   |
| 2034-05 | 62.0497 | 66.0056 | 66.0295 | 66.2966 | 1211.31 | 989.266 | 825.246 | 70.47 | 67.8833 | 76.3033 | 2013 |   |
| 2034-06 | 61.517 | 65.5 | 65.8518 | 66.2966 | 1357.48 | 1064.52 | 857.077 | 82.5471 | 84.6123 | 91.3326 | 2013 |   |
| 2034-07 | 61.1017 | 65.5 | 65.4012 | 66.2966 | 1493.22 | 1086.38 | 906.323 | 93.1469 | 106.455 | 97.5114 | 2013 |   |
| 2034-08 | 60.7757 | 65.5 | 65.0144 | 66.2966 | 1620.46 | 1110.63 | 952.89 | 97.8123 | 116.227 | 100.873 | 2013 |   |

… (88 more rows in the original file)

(3 charts on this sheet)

**Sheet: Sensitivity**

| Sensitivity: what moves the answer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FIXED TABLE, December 2026 terms. Produced outside Excel by a copy of this model that matches the Results sheet. It does not update. To test one line yourself, enter the change on Assumptions and read Results. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Ranges once weather and the unknowns are combined |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 400 draws of the uncertain assumptions between their worse and better values, each run through all 41 weather histories. "Low" and "High" hold 8 of 10 outcomes. For the two chances, "Middle" is the average over all draws. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Option | Year | Low | Middle | High |   |   |   |   |   |   |   |   |   |
| Average lake level (ft PD) | A | 2032 | 63.3666 | 65.9232 | 67.4665 |   |   |   |   |   |   |   |   |   |
| Average lake level (ft PD) | A | 2041 | 61.6323 | 64.4227 | 66.167 |   |   |   |   |   |   |   |   |   |
| Average lake level (ft PD) | B | 2032 | 65.6 | 65.9142 | 66.7889 |   |   |   |   |   |   |   |   |   |
| Average lake level (ft PD) | B | 2041 | 65.5959 | 65.8568 | 66.7677 |   |   |   |   |   |   |   |   |   |
| Average lake level (ft PD) | C | 2032 | 65.8469 | 67.0842 | 67.6368 |   |   |   |   |   |   |   |   |   |
| Average lake level (ft PD) | C | 2041 | 65.7767 | 67.076 | 67.5753 |   |   |   |   |   |   |   |   |   |
| Lake area (acres) | A | 2032 | 1856.92 | 2227.47 | 2374.65 |   |   |   |   |   |   |   |   |   |
| Lake area (acres) | A | 2041 | 1513.46 | 2033.66 | 2257.44 |   |   |   |   |   |   |   |   |   |
| Lake area (acres) | B | 2032 | 2195.99 | 2230.77 | 2317.06 |   |   |   |   |   |   |   |   |   |
| Lake area (acres) | B | 2041 | 2195.45 | 2224.6 | 2315.25 |   |   |   |   |   |   |   |   |   |
| Lake area (acres) | C | 2032 | 2225.17 | 2342.16 | 2389.13 |   |   |   |   |   |   |   |   |   |
| Lake area (acres) | C | 2041 | 2217.79 | 2341.46 | 2383.9 |   |   |   |   |   |   |   |   |   |
| Total phosphorus, yearly average (ug/L) | A | 2032 | 59.6898 | 64.8134 | 70.3871 |   |   |   |   |   |   |   |   |   |
| Total phosphorus, yearly average (ug/L) | A | 2041 | 41.7653 | 47.106 | 52.92 |   |   |   |   |   |   |   |   |   |
| Total phosphorus, yearly average (ug/L) | B | 2032 | 62.2652 | 69.5931 | 78.6499 |   |   |   |   |   |   |   |   |   |
| Total phosphorus, yearly average (ug/L) | B | 2041 | 48.3801 | 55.5564 | 64.4059 |   |   |   |   |   |   |   |   |   |
| Total phosphorus, yearly average (ug/L) | C | 2032 | 61.4773 | 68.1423 | 75.2634 |   |   |   |   |   |   |   |   |   |
| Total phosphorus, yearly average (ug/L) | C | 2041 | 46.2379 | 52.6897 | 59.4515 |   |   |   |   |   |   |   |   |   |
| Dissolved solids, yearly average (mg/L) | A | 2032 | 590.788 | 817.707 | 1311.86 |   |   |   |   |   |   |   |   |   |
| Dissolved solids, yearly average (mg/L) | A | 2041 | 219.312 | 286.19 | 520.937 |   |   |   |   |   |   |   |   |   |
| Dissolved solids, yearly average (mg/L) | B | 2032 | 694.958 | 899.474 | 1109.79 |   |   |   |   |   |   |   |   |   |
| Dissolved solids, yearly average (mg/L) | B | 2041 | 436.098 | 549.21 | 756.567 |   |   |   |   |   |   |   |   |   |
| Dissolved solids, yearly average (mg/L) | C | 2032 | 575.371 | 749.515 | 984.77 |   |   |   |   |   |   |   |   |   |
| Dissolved solids, yearly average (mg/L) | C | 2041 | 283.555 | 358.253 | 525.423 |   |   |   |   |   |   |   |   |   |
| Chance of at least one lost nesting season by then | A | 2032 | 0.6341 | 0.7255 | 0.8049 |   |   |   |   |   |   |   |   |   |
| Chance of at least one lost nesting season by then | A | 2041 | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |
| Chance of at least one lost nesting season by then | B | 2032 | 0.8293 | 0.8729 | 0.9024 |   |   |   |   |   |   |   |   |   |
| Chance of at least one lost nesting season by then | B | 2041 | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |
| Chance of at least one lost nesting season by then | C | 2032 | 0.1951 | 0.2827 | 0.3659 |   |   |   |   |   |   |   |   |   |
| Chance of at least one lost nesting season by then | C | 2041 | 0.9756 | 0.9888 | 1 |   |   |   |   |   |   |   |   |   |
| Chance the colony is gone for good by then | A | 2032 | 0.3902 | 0.4793 | 0.5366 |   |   |   |   |   |   |   |   |   |
| Chance the colony is gone for good by then | A | 2041 | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |
| Chance the colony is gone for good by then | B | 2032 | 0.5122 | 0.6347 | 0.7561 |   |   |   |   |   |   |   |   |   |
| Chance the colony is gone for good by then | B | 2041 | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |
| Chance the colony is gone for good by then | C | 2032 | 0.0732 | 0.1127 | 0.1707 |   |   |   |   |   |   |   |   |   |
| Chance the colony is gone for good by then | C | 2041 | 0.5366 | 0.8159 | 1 |   |   |   |   |   |   |   |   |   |
| 2. One change at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Worse" and "better" are the columns on Assumptions. "Everything at once" is harsher or kinder than the record supports and is there only to mark the edges. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What changed | Option | Level 2032, ordinary (ft) | Level 2041, ordinary (ft) | Level 2041, dry (ft) | TP 2032 (ug/L) | TP 2041 (ug/L) | TDS 2041 (mg/L) | Lost season by 2032 | Colony gone by 2032 | Lost season by 2041 | Colony gone by 2041 | Permit water (ac-ft/yr) | Contract water (ac-ft/yr) | Contract, heaviest year (ac-ft) |
| WHOLE SET |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Central case | A | 66.062 | 64.8344 | 61.9416 | 65.079 | 47.8131 | 266.859 | 0.7317 | 0.4878 | 1 | 1 | 0 | 0 | 0 |
| Central case | B | 65.9754 | 65.8969 | 65.6039 | 69.2775 | 54.4068 | 521.948 | 0.8537 | 0.6098 | 1 | 1 | 1072.74 | 1051.39 | 7204.42 |
| Central case | C | 67.1774 | 67.1774 | 65.951 | 67.9581 | 52.981 | 341.372 | 0.2683 | 0.0976 | 1 | 0.878 | 1647.57 | 0 | 0 |
| Everything worse at once | A | 64.3026 | 61.0707 | 58.5969 | 75.4653 | 63.9987 | 475.861 | 1 | 0.9024 | 1 | 1 | 0 | 0 | 0 |
| Everything worse at once | B | 65.7094 | 65.7094 | 65.5341 | 83.6117 | 78.0215 | 680.293 | 1 | 0.9756 | 1 | 1 | 2136.1 | 1454.48 | 8206.91 |
| Everything worse at once | C | 66.6697 | 66.618 | 64.8756 | 80.9497 | 73.2229 | 462 | 0.8049 | 0.4146 | 1 | 1 | 2588.14 | 0 | 0 |
| Everything better at once | A | 66.7605 | 66.3321 | 63.5866 | 52.652 | 29.796 | 235.207 | 0.2927 | 0.122 | 1 | 0.878 | 0 | 0 | 0 |
| Everything better at once | B | 66.2895 | 66.1922 | 65.6882 | 54.3603 | 34.849 | 438.383 | 0.561 | 0.1707 | 1 | 1 | 654.645 | 793.093 | 6676.63 |
| Everything better at once | C | 67.3471 | 67.3471 | 66.4453 | 54.069 | 33.5703 | 282.78 | 0.0488 | 0 | 0.2683 | 0.2195 | 1183.61 | 0 | 0 |
| CHANGES TO THE DEAL |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B: floor 67.0 ft February-July, 65.5 ft otherwise | B | 66.9364 | 66.9364 | 66.554 | 71.5002 | 57.9133 | 517.955 | 0 | 0 | 0 | 0 | 2161.73 | 639.616 | 4582.07 |
| B: floor 66.5 ft February-July, 65.5 ft otherwise | B | 66.4867 | 66.4867 | 66.1429 | 70.8799 | 56.6768 | 513.769 | 0 | 0 | 0.9756 | 0.9512 | 1805.41 | 645.237 | 5573.83 |
| B: floor 67.0 ft all year | B | 67.2264 | 67.2264 | 67.0646 | 71.1363 | 57.8437 | 524.017 | 0 | 0 | 0 | 0 | 1872.54 | 1349.83 | 7908.93 |
| C: pump to 68.0 ft, same 3,500 ac-ft limit | C | 67.7983 | 67.8074 | 66.5193 | 71.5614 | 58.5685 | 358.54 | 0.0976 | 0.0244 | 0.5122 | 0.3171 | 3250.81 | 0 | 0 |
| C: contract water added, up to 5,000 ac-ft a year | C | 67.2687 | 67.2687 | 67.0497 | 68.0115 | 52.4373 | 373.539 | 0 | 0 | 0 | 0 | 910.073 | 1124.99 | 5000 |

… (75 more rows in the original file)

**Sheet: Judgments and gaps**

| Judgments, conflicts in the record, and gaps |   |   |   |
|---|---|---|---|
| What we assumed where the folder was silent or disagreed with itself, and what it would change. |   |   |   |
| No. | Subject | What we found or assumed | What it changes |
| 1 | Seepage is real and large | Tidewrack did not measure it and folded it into plant water use. The toe drains run all the time; the lake kept losing about 300 ac-ft a month when no unit was running (November 2022, April 2023); and the salt balance cannot close without it. Three separate lines of evidence agree on roughly 3,400 … | Turns a surplus of about 2,300 ac-ft in an average year into a shortfall of about 1,600. Everything about Option A follows from this. |
| 2 | Two elevation systems | The 2024 GPS survey is in NAVD88. Plant Datum is 0.90 ft higher (A. Olson; also the Notes sheet in the operating workbook). All levels here are Plant Datum. | Without the correction the bar appears to have dropped 0.1 ft. It has risen 0.8 ft. |
| 3 | Coyotes need shallow water, not dry ground | They crossed in June 2011 at gauge 64.9 with about 1.3 ft on the bar. The test is bar height + 1.3 ft. At 1.6 ft and 1.75 ft no crossing was seen. | The Option B floor of 65.5 ft was set from the 2011 gauge reading. On the 2024 bar the same crossing happens at 65.7 ft. |
| 4 | The bar keeps rising | Assumed 0.058 ft a year, the 2010-2024 average. Two surveys cannot show whether the rise was steady or mostly Harvey (the log notes new mud in September 2017). | Decides much of the Option C rookery result: if the rise has stopped, the chance the colony is gone by 2041 falls from about 9 in 10 to about 1 in 4. It does not rescue A or B. |
| 5 | One crossing empties the island | Based on one event, June 2011. Two losses within four years are treated as the end of the colony, on the state biologist's remark in the 2012 log entry. | Timing of colony loss. The physical access result does not depend on it. |
| 6 | Option B: Bluestem does what it has promised | Modeled at the 65.5 ft floor, with no credit for voluntary pumping. Contract water is assumed available without limit; the volume is not in the folder. | If Bluestem held 67 ft by choice, the rookery would do far better. Nothing in the term sheet requires it. |
| 7 | Option C: the water right must be amended first | The certificate allows diversion only for steam-electric cooling. With no plant, pumping for the lake needs a Commission amendment. The central case assumes that is granted, at the same priority and flow limits, by January 1, 2030. Counsel should confirm. | Refused: Option C becomes Option A with a pump it cannot use. Two years late: see Sensitivity. |
| 8 | Option C: senior calls and watermaster orders | Not modeled. The right dates from 1974. | Option C is somewhat flattered in dry years. |
| 9 | Permission to hold the water at all | The same certificate authorizes the impoundment. The term sheet conveys it only under Option C and says Bluestem keeps it under B. It is silent under A. | Legal, not physical. Listed as a question for Bluestem and counsel. |
| 10 | 2011 cannot be used as a test | The gauge fell 0.9 ft from June 18 to October 12, 2011. Evaporation less rain would take about 1.4 ft, before any seepage or plant use. Water must have been added that nobody has recorded. Bluestem's supplied record starts in 2012. | The model is tested on 2012-2026 instead. The June 2011 gauge and bar depths agree with each other and with the survey, so the crossing depth stands. |
| 11 | Weather | 1985-2025 replayed. Air temperature is rising about 0.4 F a decade; rain, pan evaporation and the number of pumping days show no significant trend, so none is added. | A 5 percent rise in evaporation lowers Option A by about 0.7 ft in 2041. |
| 12 | Lake shape is from 2010 | Not resurveyed. Cores suggest about 0.02 ft a year of fill in open water. | Small for level and area. Depths in 2041 may be half a foot less than the table implies. |
| 13 | Seepage below 66 ft | The operating record covers 66.1 to 68.0 ft. Below that we rely on the 2011 toe-drain reading at 63.9 ft, which fits the same straight line. | Option A bottom levels are less certain than its early decline. |
| 14 | Runoff from exposed lakebed | Assumed to run off like the pasture. | Without it Option A is about 1 ft lower in 2041. |
| 15 | Phosphorus from the mud | Not measured directly. Inferred from 177 months of lake samples and sized with the 2023 cores. In 2023 the summer bloom reached its usual level after the river pumps had been off all spring. | Central to the nutrient forecast. Tidewrack did not have the cores. |
| 16 | Algae and clarity | Chlorophyll and Secchi depth are read from their relation to phosphorus in this lake, 2012-2026. A shallower lake with more wind-stirred mud could be murkier than that. | Treat clarity as an upper estimate, most of all under Option A. |
| 17 | Fish | Kettner Pond is used as the unheated stand-in. Bass and shad catches in 2021-2023, when tilapia were scarce, are the only guide to what follows. | Direction is firm. Numbers for bass and shad are not forecast. |
| 18 | Gas conversion | Assumed to keep the present steam cycle, so the same water use per MWh. A combined-cycle unit would use less. | Small. |
| 19 | Start in 2030 | Dissolved solids are assumed to ease from about 1,200 to about 1,000 mg/L by 2030, after Unit 1 closes. | Matters for the first three or four years only. |
| 20 | After 2041 | Option B's pumping duty and Option B itself end December 31, 2041. Bluestem keeps the pumps and the water right. | From 2042 an Option B lake would follow the Option A path. Not modeled. |
| 21 | Records that do agree | Pumping totals in certificate Exhibit B match the operating workbook in all 14 years. No month shows permit pumping above 45 cfs on allowed days. | Supports using the operating record as it stands. |

**Sheet: Tidewrack check**

| Where we part from Tidewrack: one missing number |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The same 24-month dry case (lake full, then 2011 and 2012 weather, no pumping) run twice. With no seepage we land on Tidewrack's 65.5 ft. Put the seepage back and the lake goes about 2 ft lower. |   |   |   |   |   |   |   |   |
| Setting | Tidewrack | This forecast |   |   |   | Average year, lake nearly full, plant closed (ac-ft) | Tidewrack | This forecast (at 67.6 ft) |
| Evaporation / pan | 0.7 | 0.73 |   |   |   | Rain on the lake | 9790 | 9656.8 |
| Seepage (ac-ft/month/ft) | 0 | 30 |   |   |   | Slough inflow | 1740 | 1730.37 |
| Lakebed runoff | 0 | 1 |   |   |   | Evaporation | -9230 | -9492.7 |
| Starting level (ft PD) | 68 | 68 |   |   |   | Seepage | 0 | -3456 |
|   |   |   |   |   |   | Surplus or (shortfall) | 2300 | -1561.53 |
| Lowest level (ft PD) | 65.488 | 63.3176 |   |   |   |   |   |   |
| Month | Weather row | Tidewrack: storage | Tidewrack: stage | Ours: storage | Ours: stage |   |   |   |
| 0 |   | 18260 | 68 | 18260 | 68 |   |   |   |
| 1 | 313 | 17923.2 | 67.8558 | 17598.9 | 67.7169 |   |   |   |
| 2 | 314 | 17849.4 | 67.8241 | 17236.7 | 67.5617 |   |   |   |
| 3 | 315 | 17248.1 | 67.5666 | 16315.5 | 67.1672 |   |   |   |
| 4 | 316 | 16404.1 | 67.2052 | 15171.3 | 66.6772 |   |   |   |
| 5 | 317 | 16052.8 | 67.0547 | 14523.6 | 66.3998 |   |   |   |
| 6 | 318 | 15654 | 66.884 | 13847.4 | 66.1102 |   |   |   |
| 7 | 319 | 14444.8 | 66.3661 | 12367.9 | 65.4222 |   |   |   |
| 8 | 320 | 13651.5 | 66.0263 | 11335 | 64.9338 |   |   |   |
| 9 | 321 | 12805.6 | 65.6291 | 10298.9 | 64.4439 |   |   |   |
| 10 | 322 | 12512.8 | 65.4907 | 9809.92 | 64.2127 |   |   |   |
| 11 | 323 | 12534.7 | 65.501 | 9640.78 | 64.1328 |   |   |   |
| 12 | 324 | 12507 | 65.488 | 9412.3 | 64.0247 |   |   |   |
| 13 | 325 | 13451.4 | 65.9345 | 10183.2 | 64.3892 |   |   |   |
| 14 | 326 | 14907.3 | 66.5642 | 11433.7 | 64.9805 |   |   |   |
| 15 | 327 | 15201.2 | 66.69 | 11501.8 | 65.0127 |   |   |   |
| 16 | 328 | 14931.4 | 66.5745 | 11024.9 | 64.7872 |   |   |   |
| 17 | 329 | 15112.8 | 66.6522 | 10996.5 | 64.7738 |   |   |   |
| 18 | 330 | 14576.1 | 66.4223 | 10280.8 | 64.4354 |   |   |   |
| 19 | 331 | 14780.9 | 66.51 | 10305.7 | 64.4472 |   |   |   |
| 20 | 332 | 13934.7 | 66.1476 | 9313.54 | 63.9741 |   |   |   |
| 21 | 333 | 13617 | 66.0115 | 8848.53 | 63.7151 |   |   |   |
| 22 | 334 | 13284 | 65.8553 | 8371.18 | 63.4491 |   |   |   |
| 23 | 335 | 13590.4 | 66.0002 | 8495.22 | 63.5182 |   |   |   |
| 24 | 336 | 13377.7 | 65.8996 | 8135.07 | 63.3176 |   |   |   |

(1 chart on this sheet)

**Sheet: Calibration**

| Calibration: how well the model explains 2012 to 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Metered record on the left, model check on the right. Fit statistics in column AC. If you change a fitted assumption, look here to see whether it still matches the record. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Net generation, both units (MWh) | River pumping (ac-ft) | Contract part (ac-ft) | Slough inflow (ac-ft) | Releases (ac-ft) | Stage, end (ft PD) | Rain (in) | Pan evap. (in) | Mean air (F) | Lake TDS (mg/L) | Lake TP (ug/L) | Chl-a (ug/L) | Secchi (ft) | River TDS (mg/L) | River TP (ug/L) |
| 2012-01 | 643496 | 885 | 0 | 261 | 260 | 67.74 | 5.44 | 2.4 | 54.1 | 1240 | 80.3 | 37.7 | 2.23 | 436 | 260 |
| 2012-02 | 599579 | 0 | 0 | 332 | 180 | 67.81 | 7.88 | 2.66 | 56.3 | 1197 | 63 | 26.1 | 2.77 |   |   |
| 2012-03 | 461926 | 650 | 0 | 115 | 0 | 67.79 | 4.14 | 4.58 | 63.9 | 1210 | 65 | 45 | 1.9 | 437 | 273 |
| 2012-04 | 469289 | 920 | 0 | 30 | 0 | 67.61 | 2.6 | 5.94 | 72.3 | 1230 | 73.3 | 48 | 2 | 406 | 301 |
| 2012-05 | 658986 | 1520 | 0 | 145 | 260 | 67.68 | 4.88 | 6.7 | 75.5 | 1210 | 108 | 66.1 | 1.6 | 363 | 367 |
| 2012-06 | 762705 | 1790 | 0 | 32 | 0 | 67.57 | 2.57 | 7.9 | 81.7 | 1237 | 125 | 72.7 | 1.53 | 405 | 310 |
| 2012-07 | 880366 | 1810 | 935 | 199 | 260 | 67.62 | 5.35 | 7.6 | 82 | 1250 | 142.3 | 94.4 | 1.13 | 512 | 251 |
| 2012-08 | 875986 | 2650 | 2225 | 6 | 140 | 67.59 | 1.68 | 8.77 | 82.8 | 1290 | 148 | 89.2 | 1.17 | 492 | 235 |
| 2012-09 | 723811 | 1680 | 1625 | 52 | 260 | 67.5 | 2.96 | 7.03 | 79.6 | 1347 | 141.3 | 87.4 | 1.2 | 531 | 277 |
| 2012-10 | 616375 | 1935 | 1935 | 19 | 140 | 67.59 | 2.1 | 5.68 | 71.5 | 1347 | 136 | 94.3 | 1.1 | 557 | 272 |
| 2012-11 | 564657 | 1280 | 1280 | 79 | 140 | 67.73 | 3.75 | 3.61 | 61.9 | 1333 | 103 | 52.3 | 1.83 | 600 | 247 |
| 2012-12 | 636996 | 1155 | 0 | 0 | 140 | 67.55 | 0.77 | 2.72 | 54.4 | 1367 | 89.7 | 35.4 | 2.5 | 450 | 240 |
| 2013-01 | 610832 | 1710 | 1435 | 10 | 260 | 67.64 | 1.91 | 2.77 | 50.4 | 1360 | 79.7 | 35.5 | 2.3 | 541 | 233 |
| 2013-02 | 536261 | 980 | 665 | 20 | 260 | 67.47 | 2.24 | 3.28 | 55.6 | 1370 | 73.7 | 33.8 | 2.5 | 490 | 317 |
| 2013-03 | 284176 | 1435 | 0 | 98 | 220 | 67.74 | 3.72 | 4.98 | 65.2 | 1330 | 78.3 | 44.8 | 1.97 | 397 | 305 |
| 2013-04 | 248804 | 1080 | 0 | 0 | 260 | 67.51 | 1.2 | 6.41 | 69.3 | 1347 | 84 | 53.8 | 1.73 | 412 | 228 |
| 2013-05 | 692413 | 345 | 0 | 540 | 220 | 67.64 | 9.7 | 6.53 | 75.4 | 1293 | 96 | 48.4 | 2.03 | 394 | 303 |
| 2013-06 | 788696 | 2650 | 0 | 3 | 260 | 67.65 | 1.59 | 8.61 | 82 | 1323 | 119 | 83.8 | 1.27 | 395 | 265 |
| 2013-07 | 828433 | 2335 | 195 | 19 | 180 | 67.58 | 2.28 | 8.54 | 84.5 | 1340 | 144 | 90.5 | 1.27 | 390 | 275 |
| 2013-08 | 807617 | 2650 | 2310 | 29 | 220 | 67.68 | 2.55 | 8.24 | 84.6 | 1367 | 159.3 | 86.9 | 1.13 | 487 | 244 |
| 2013-09 | 751602 | 1810 | 1810 | 83 | 220 | 67.72 | 3.76 | 7.15 | 78.1 | 1387 | 149 | 89.2 | 1.27 | 594 | 222 |
| 2013-10 | 588997 | 30 | 30 | 358 | 220 | 67.55 | 7.12 | 5.58 | 72.6 | 1387 | 111 | 56 | 1.67 |   |   |
| 2013-11 | 541927 | 435 | 435 | 255 | 140 | 67.64 | 6.26 | 3.56 | 62 | 1360 | 89.3 | 49.2 | 1.87 | 550 | 251 |
| 2013-12 | 642123 | 1700 | 270 | 0 | 180 | 67.63 | 0.73 | 2.86 | 56.2 | 1357 | 83.7 | 32.6 | 2.43 | 463 | 258 |
| 2014-01 | 617176 | 1075 | 0 | 99 | 260 | 67.67 | 3.86 | 2.46 | 53.8 | 1343 | 74.7 | 32.8 | 2.3 | 472 | 300 |
| 2014-02 | 532651 | 1595 | 0 | 3 | 140 | 67.74 | 1.56 | 3.43 | 58.5 | 1317 | 81 | 31.4 | 2.33 | 512 | 298 |
| 2014-03 | 263115 | 525 | 405 | 95 | 180 | 67.68 | 3.73 | 4.74 | 61.5 | 1360 | 74 | 42.7 | 2.07 | 516 | 218 |
| 2014-04 | 242780 | 285 | 0 | 164 | 260 | 67.58 | 5 | 5.38 | 70.5 | 1323 | 69.7 | 38.1 | 2.43 | 380 | 294 |
| 2014-05 | 663733 | 1785 | 0 | 160 | 260 | 67.74 | 4.7 | 6.73 | 75.3 | 1297 | 94 | 50 | 1.77 | 373 | 270 |
| 2014-06 | 780282 | 2170 | 1520 | 18 | 220 | 67.62 | 2.19 | 7.97 | 80 | 1310 | 120 | 73.4 | 1.5 | 480 | 267 |
| 2014-07 | 877159 | 1945 | 1945 | 63 | 180 | 67.53 | 3.37 | 7.99 | 84.7 | 1373 | 134.7 | 78.5 | 1.33 | 494 | 216 |
| 2014-08 | 865096 | 2265 | 2265 | 159 | 180 | 67.74 | 4.73 | 7.46 | 84.1 | 1370 | 147 | 76.9 | 1.43 | 597 | 240 |
| 2014-09 | 739759 | 870 | 610 | 344 | 140 | 67.78 | 6.77 | 6.48 | 80.6 | 1330 | 122.3 | 74.4 | 1.4 | 466 | 257 |
| 2014-10 | 582060 | 0 | 0 | 282 | 220 | 67.56 | 6.82 | 5.34 | 71 | 1340 | 105.3 | 73.9 | 1.3 |   |   |
| 2014-11 | 480980 | 1590 | 0 | 2 | 260 | 67.56 | 1.51 | 3.98 | 63.6 | 1360 | 91 | 50.1 | 2.03 | 478 | 250 |
| 2014-12 | 607248 | 985 | 0 | 53 | 220 | 67.48 | 3.03 | 2.89 | 53.6 | 1367 | 80.3 | 30.9 | 2.5 | 451 | 274 |
| 2015-01 | 584542 | 0 | 0 | 643 | 410 | 67.85 | 10.33 | 2.01 | 53.5 | 1227 | 61 | 26.4 | 2.87 |   |   |
| 2015-02 | 511580 | 0 | 0 | 374 | 425 | 67.83 | 7.52 | 2.68 | 55 | 1213 | 55.7 | 21.8 | 2.87 |   |   |
| 2015-03 | 398064 | 220 | 0 | 121 | 0 | 67.7 | 4.31 | 4.34 | 64.7 | 1217 | 56.7 | 28.5 | 2.6 | 398 | 308 |
| 2015-04 | 382147 | 1175 | 0 | 16 | 0 | 67.61 | 2.09 | 5.78 | 68.5 | 1217 | 71.7 | 40.3 | 2.03 | 406 | 259 |
| 2015-05 | 581519 | 1170 | 0 | 88 | 0 | 67.52 | 3.45 | 6.74 | 75.3 | 1270 | 93.3 | 49.1 | 2.13 | 475 | 326 |
| 2015-06 | 692655 | 2190 | 0 | 35 | 220 | 67.59 | 2.71 | 7.15 | 77 | 1267 | 120.7 | 70.8 | 1.4 | 447 | 310 |
| 2015-07 | 737995 | 1670 | 0 | 104 | 260 | 67.54 | 4.35 | 7.4 | 85.5 | 1290 | 130.3 | 93.7 | 1.17 | 460 | 211 |
| 2015-08 | 768573 | 2650 | 240 | 29 | 260 | 67.69 | 2.52 | 7.73 | 83.6 | 1280 | 154 | 91.4 | 1.23 | 430 | 295 |
| 2015-09 | 644565 | 0 | 0 | 462 | 180 | 67.84 | 10.56 | 5.18 | 76.2 | 1220 | 123.7 | 73.7 | 1.47 |   |   |
| 2015-10 | 507147 | 0 | 0 | 337 | 0 | 67.83 | 7.5 | 4.93 | 72.3 | 1197 | 106 | 56.2 | 1.7 |   |   |
| 2015-11 | 448217 | 0 | 0 | 433 | 680 | 67.9 | 9.32 | 3.17 | 61.9 | 1150 | 76.3 | 38.8 | 2.07 |   |   |
| 2015-12 | 549022 | 190 | 0 | 0 | 0 | 67.44 | 1.13 | 2.69 | 54.2 | 1213 | 64.7 | 24.7 | 2.7 | 398 | 223 |
| 2016-01 | 528212 | 1010 | 0 | 118 | 0 | 67.65 | 4.01 | 2.56 | 53.5 | 1177 | 68.3 | 31.8 | 2.53 | 401 | 297 |
| 2016-02 | 471318 | 430 | 0 | 103 | 0 | 67.57 | 3.79 | 3.07 | 58.2 | 1183 | 61.3 | 21.5 | 2.83 | 387 | 305 |
| 2016-03 | 209398 | 985 | 0 | 0 | 0 | 67.55 | 1.18 | 4.61 | 65.5 | 1170 | 64.7 | 34.6 | 2.4 | 427 | 323 |
| 2016-04 | 184301 | 845 | 0 | 67 | 0 | 67.64 | 3.5 | 5.58 | 68.2 | 1177 | 77.3 | 36.1 | 2.2 | 472 | 245 |
| 2016-05 | 519082 | 1250 | 0 | 88 | 0 | 67.67 | 3.65 | 6.78 | 75.3 | 1200 | 94 | 53.5 | 1.67 | 366 | 330 |
| 2016-06 | 646173 | 0 | 0 | 868 | 495 | 67.89 | 11.98 | 6.95 | 81.1 | 1107 | 95.7 | 53.6 | 1.77 |   |   |
| 2016-07 | 747962 | 0 | 0 | 555 | 0 | 67.81 | 8.94 | 7.72 | 86 | 1093 | 107 | 60.3 | 1.7 |   |   |
| 2016-08 | 687871 | 1230 | 0 | 66 | 0 | 67.56 | 3.09 | 8.09 | 85.1 | 1143 | 128.3 | 76.7 | 1.4 | 448 | 262 |
| 2016-09 | 611332 | 1990 | 1325 | 24 | 0 | 67.7 | 2.38 | 6.56 | 80.8 | 1157 | 135.7 | 90 | 1.27 | 542 | 313 |

… (121 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: Start\_2030**

| Where the lake stands on January 1, 2030 |   |   |   |   |
|---|---|---|---|---|
| Unit 1 closes at the end of 2027. With half the plant gone, less river water is pumped and the salt starts to wash out before title passes. |   |   |   |   |
| Level held (ft PD) |   | 67.5 |   |   |
| Area (acres) |   | 2377.5 |   |   |
| Storage (ac-ft) |   | 17092.5 |   |   |
| Rain, average year (ac-ft) |   | 9622.4 |   |   |
| Evaporation (ac-ft) |   | 9458.88 |   |   |
| Seepage (ac-ft) |   | 3420 |   |   |
| Slough inflow (ac-ft) |   | 1730.37 |   |   |
| Releases (ac-ft), 2023-2025 average |   | 785 |   |   |
| Generation 2027, both units (MWh) |   | 4700000 |   |   |
| Generation 2028 and 2029, Unit 2 only (MWh) |   | 2350000 |   |   |
| River TDS, all water (mg/L) |   | 467 |   |   |
| TDS at the end of 2026 (mg/L) |   | 1200 |   |   |
| Year | River pumping needed (ac-ft) | TDS at year end (mg/L) | Washout rate (per year) | Level it is heading to (mg/L) |
| 2027 | 9450.88 | 1185.65 | 0.246 | 1134.21 |
| 2028 | 5881 | 1087.97 | 0.246 | 737.742 |
| 2029 | 5881 | 1011.59 | 0.246 | 737.742 |
| TDS on January 1, 2030 (mg/L) |   | 1011.59 |   |   |
| TP on January 1, 2030 (ug/L) |   | 64.4167 |   |   |
| Generation from 2027 on is our assumption, set at recent rates. Average weather is assumed for 2027 to 2029. |   |   |   |   |

**Sheet: Bar survey**

| The bar between the west shore and Kettle Island |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same three lines surveyed in 2010 (Plant Datum) and 2024 (NAVD88). Plant Datum = NAVD88 + 0.90 ft. Compared without that correction, the bar looks unchanged; with it, the bar has come up 0.8 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Datum correction (ft) | 0.9 |   |   |   |   |   |
| Station, ft (T1) | T1 2010 PD | T1 2024 NAVD88 | T1 2024 PD | Station (T2) | T2 2010 PD | T2 2024 NAVD88 | T2 2024 PD | Lowest point on the easiest line (T2) |   |   | Station (T3) | T3 2010 PD | T3 2024 NAVD88 | T3 2024 PD |
| 0 | 68.94 | 68.2 | 69.1 | 0 | 68.68 | 67.83 | 68.73 | 2010 (ft PD) | 63.6 |   | 0 | 68.81 | 67.9 | 68.8 |
| 30 | 67.22 | 66.74 | 67.64 | 26 | 67.52 | 66.83 | 67.73 | 2024 (ft PD) | 64.4 |   | 30 | 66.74 | 66.34 | 67.24 |
| 60 | 65.56 | 65.16 | 66.06 | 51 | 66.34 | 65.94 | 66.84 | Rise (ft/yr) | 0.0577 |   | 60 | 64.65 | 64.61 | 65.51 |
| 90 | 65.32 | 64.95 | 65.85 | 77 | 65.77 | 65.4 | 66.3 | T1 low point, 2010 / 2024 | 62.30 / 63.50 |   | 90 | 64.57 | 64.58 | 65.48 |
| 120 | 65.14 | 64.91 | 65.81 | 102 | 65.39 | 65.21 | 66.11 | T3 low point, 2010 / 2024 | 61.20 / 62.30 |   | 120 | 64.47 | 64.41 | 65.31 |
| 150 | 64.87 | 64.58 | 65.48 | 128 | 65.18 | 64.94 | 65.84 | Check: warden's rod, June 30, 2023 | 64.35 |   | 150 | 64.19 | 64.28 | 65.18 |
| 180 | 64.66 | 64.47 | 65.37 | 154 | 65.01 | 64.65 | 65.55 | Check: west shore end of T2, 2024 less 2010 | 0.05 |   | 180 | 64.03 | 64.08 | 64.98 |
| 210 | 64.48 | 64.15 | 65.05 | 179 | 64.8 | 64.5 | 65.4 |   |   |   | 210 | 63.89 | 64.05 | 64.95 |
| 240 | 64.23 | 64.06 | 64.96 | 205 | 64.48 | 64.23 | 65.13 | The rod reading (21 in. of water at gauge 66.1) puts the high point at 64.35 ft, within an inch of the corrected survey. The shore end of the line has not moved, so the correction is right. |   |   | 240 | 63.81 | 63.99 | 64.89 |
| 270 | 64.08 | 63.86 | 64.76 | 230 | 64.32 | 64.01 | 64.91 |   |   |   | 270 | 63.69 | 63.72 | 64.62 |
| 300 | 63.65 | 63.8 | 64.7 | 256 | 64.07 | 64.08 | 64.98 |   |   |   | 300 | 63.5 | 63.55 | 64.45 |
| 330 | 63.28 | 63.56 | 64.46 | 282 | 64 | 63.7 | 64.6 |   |   |   | 330 | 63.27 | 63.3 | 64.2 |
| 360 | 62.92 | 63.25 | 64.15 | 307 | 63.71 | 63.62 | 64.52 |   |   |   | 360 | 63.02 | 63.29 | 64.19 |
| 390 | 62.69 | 62.83 | 63.73 | 333 | 63.6 | 63.5 | 64.4 |   |   |   | 390 | 62.68 | 63.06 | 63.96 |
| 420 | 62.3 | 62.6 | 63.5 | 358 | 63.8 | 63.56 | 64.46 |   |   |   | 420 | 62.37 | 62.62 | 63.52 |
| 450 | 62.64 | 62.65 | 63.55 | 384 | 64.04 | 63.78 | 64.68 | Year | Bar high point (ft PD) | Level at which coyotes can cross | 450 | 61.99 | 62.26 | 63.16 |
| 480 | 62.96 | 63.04 | 63.94 | 410 | 64.14 | 64.04 | 64.94 | 2030 | 64.7658 | 66.0658 | 480 | 61.58 | 61.97 | 62.87 |
| 510 | 63.35 | 63.17 | 64.07 | 435 | 64.4 | 63.94 | 64.84 | 2031 | 64.8235 | 66.1235 | 510 | 61.2 | 61.4 | 62.3 |
| 540 | 63.64 | 63.42 | 64.32 | 461 | 64.61 | 64.28 | 65.18 | 2032 | 64.8812 | 66.1812 | 540 | 61.66 | 61.51 | 62.41 |
| 570 | 63.98 | 63.6 | 64.5 | 486 | 64.81 | 64.61 | 65.51 | 2033 | 64.9389 | 66.2389 | 570 | 61.95 | 61.97 | 62.87 |
| 600 | 64.27 | 63.92 | 64.82 | 512 | 64.91 | 64.59 | 65.49 | 2034 | 64.9966 | 66.2966 | 600 | 62.34 | 62.33 | 63.23 |
| 630 | 64.16 | 63.93 | 64.83 | 538 | 65.22 | 64.93 | 65.83 | 2035 | 65.0543 | 66.3543 | 630 | 62.62 | 62.76 | 63.66 |
| 660 | 64.37 | 64.21 | 65.11 | 563 | 65.49 | 65.19 | 66.09 | 2036 | 65.112 | 66.412 | 660 | 63.02 | 62.99 | 63.89 |
| 690 | 64.6 | 64.18 | 65.08 | 589 | 65.76 | 65.42 | 66.32 | 2037 | 65.1697 | 66.4697 | 690 | 63.33 | 63.3 | 64.2 |
| 720 | 64.72 | 64.47 | 65.37 | 614 | 67.92 | 67.37 | 68.27 | 2038 | 65.2274 | 66.5274 | 720 | 63.57 | 63.47 | 64.37 |
| 750 | 64.85 | 64.74 | 65.64 | 640 | 70.25 | 69.55 | 70.45 | 2039 | 65.2851 | 66.5851 | 750 | 63.66 | 63.65 | 64.55 |
| 780 | 65.05 | 64.86 | 65.76 |   |   |   |   | 2040 | 65.3428 | 66.6428 | 780 | 63.89 | 63.92 | 64.82 |
| 810 | 65.15 | 64.93 | 65.83 |   |   |   |   | 2041 | 65.4005 | 66.7005 | 810 | 64.1 | 64.17 | 65.07 |
| 840 | 67.43 | 66.82 | 67.72 |   |   |   |   |   |   |   | 840 | 64.17 | 64.23 | 65.13 |
| 870 | 70.6 | 69.76 | 70.66 |   |   |   |   |   |   |   | 870 | 64.43 | 64.46 | 65.36 |
|   |   |   |   |   |   |   |   |   |   |   | 900 | 66.99 | 66.31 | 67.21 |
|   |   |   |   |   |   |   |   |   |   |   | 930 | 70.61 | 69.57 | 70.47 |

(1 chart on this sheet)

**Sheet: Sediment**

| Phosphorus stored in the lake bed |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gulf Analytical report 2311-0862, cores of October 10, 2023. Mass = concentration x solids x wet density x thickness, weighted by the area each core stands for. |   |   |   |   |   |   |   |   |   |   |   |   |
| Core | Area (ac) | Interval (cm) | Thickness (cm) | Solids (% wet) | Wet density (g/cm3) | Loosely sorbed P | Iron-bound P | Organic P (NaOH-nrP) | Dry mud (kg/m2) | Sorbed + iron (g/m2) | Above background (g/m2) | Organic above background (g/m2) |
| C1 | 310 | 0-2 | 2 | 15.5 | 1.09 | 43 | 472 | 269 | 3.379 | 1.7402 | 1.4124 | 0.5812 |
| C1 | 310 | 2-5 | 3 | 20.9 | 1.13 | 34 | 355 | 182 | 7.0851 | 2.7561 | 2.0688 | 0.6022 |
| C1 | 310 | 5-10 | 5 | 28.2 | 1.18 | 24 | 252 | 179 | 16.638 | 4.5921 | 2.9782 | 1.3643 |
| C1 | 310 | 10-20 | 10 | 35.3 | 1.25 | 8 | 89 | 97 | 44.125 | 4.2801 | 0 | 0 |
| C2 | 620 | 0-2 | 2 | 15.2 | 1.09 | 31 | 397 | 218 | 3.3136 | 1.4182 | 1.1101 | 0.4473 |
| C2 | 620 | 2-5 | 3 | 21.3 | 1.13 | 26 | 333 | 194 | 7.2207 | 2.5922 | 1.9207 | 0.8015 |
| C2 | 620 | 5-10 | 5 | 27.2 | 1.18 | 21 | 219 | 162 | 16.048 | 3.8515 | 2.3591 | 1.2678 |
| C2 | 620 | 10-20 | 10 | 37.2 | 1.25 | 8 | 85 | 83 | 46.5 | 4.3245 | 0 | 0 |
| C3 | 760 | 0-2 | 2 | 14.8 | 1.09 | 34 | 422 | 197 | 3.2264 | 1.4712 | 1.168 | 0.3678 |
| C3 | 760 | 2-5 | 3 | 21 | 1.13 | 30 | 349 | 200 | 7.119 | 2.6981 | 2.0289 | 0.8329 |
| C3 | 760 | 5-10 | 5 | 28 | 1.18 | 21 | 239 | 165 | 16.52 | 4.2952 | 2.7423 | 1.3546 |
| C3 | 760 | 10-20 | 10 | 36.6 | 1.25 | 6 | 88 | 83 | 45.75 | 4.3005 | 0 | 0 |
| C4 | 440 | 0-2 | 2 | 16 | 1.09 | 38 | 412 | 196 | 3.488 | 1.5696 | 1.2557 | 0.3662 |
| C4 | 440 | 2-5 | 3 | 20.8 | 1.13 | 30 | 341 | 200 | 7.0512 | 2.616 | 1.9814 | 0.7686 |
| C4 | 440 | 5-10 | 5 | 27.2 | 1.18 | 22 | 219 | 171 | 16.048 | 3.8676 | 2.4232 | 1.2838 |
| C4 | 440 | 10-20 | 10 | 37 | 1.25 | 8 | 82 | 91 | 46.25 | 4.1625 | 0 | 0 |
| C5 | 290 | 0-2 | 2 | 20.6 | 1.14 | 20 | 205 | 136 | 4.6968 | 1.0568 | 0.8172 | 0.4227 |
| C5 | 290 | 2-5 | 3 | 28.8 | 1.19 | 17 | 182 | 108 | 10.2816 | 2.046 | 1.5217 | 0.6375 |
| C5 | 290 | 5-10 | 5 | 34.8 | 1.24 | 10 | 125 | 79 | 21.576 | 2.9128 | 1.8124 | 0.712 |
| C5 | 290 | 10-20 | 10 | 48.9 | 1.31 | 4 | 47 | 46 | 64.059 | 3.267 | 0 | 0 |
| Lake total, top 10 cm (about 4 in.), kg P |   |   |   |   |   |   |   |   |   |   |   |   |
| Central: loosely sorbed + iron-bound |   |   |   |   |   |   | 78560.8 |   |   |   |   |   |
| Better: only the part above the 10-20 cm background |   |   |   |   |   |   | 54844.4 |   |   |   |   |   |
| Worse: central + organic above background |   |   |   |   |   |   | 102317 |   |   |   |   |   |
| Outside phosphorus load today (kg/yr) |   |   |   |   |   |   | 4777 |   |   |   |   |   |
| Years of outside load held in the top 4 in. |   |   |   |   |   |   | 16.4456 |   |   |   |   |   |

**Sheet: Fish**

| Fish: winter cold and the tilapia |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue tilapia cannot live through a cold winter here without plant heat. No option heats the lake from October to April. |   |   |   |   |   |   |   |   |   |   |
| Winter | Coldest 3-day air (F) | Kettner Pond low (F) | Lake intake low (F) | Discharge arm low (F) | Units | Remarks | Winter ending | Coldest 3-day air, Nov-Mar (F) | Unheated lake low, estimated (F) | Cold enough to end tilapia |
| 2012-13 | 36.7 | 46.8 | 52.6 | 62.9 | Both on |   | 1986 | 35.7 | 47.1528 | 0 |
| 2013-14 | 37.1 | 47.1 | 53.2 | 64.1 | Both on |   | 1987 | 39.5 | 49.5947 | 0 |
| 2014-15 | 41.4 | 50.2 | 55.7 | 65.9 | Both on |   | 1988 | 37.4 | 48.2452 | 0 |
| 2015-16 | 40.2 | 49.3 | 54.7 | 65.1 | Both on |   | 1989 | 40.2 | 50.0445 | 0 |
| 2016-17 | 38 | 47.7 | 53.4 | 64.1 | Both on |   | 1990 | 24.1 | 39.6985 | 1 |
| 2017-18 | 29.8 | 42.8 | 48.8 | 59.9 | Both on | A few hundred dead at south levee, live fish packed in MS-1 arm | 1991 | 37.6 | 48.3737 | 0 |
| 2018-19 | 36.6 | 47 | 51.7 | 58.7 | Both on |   | 1992 | 30.5 | 43.8112 | 1 |
| 2019-20 | 43.1 | 51.1 | 55.5 | 64.2 | Both on |   | 1993 | 35.7 | 47.1528 | 0 |
| 2020-21 | 23.6 | 38.6 | 39.4 | 42.5 | Both tripped 2/14 | Levee to levee tilapia kill. Contractor hauled 61 tons. Also some mullet, armored catfish | 1994 | 38 | 48.6308 | 0 |
| 2021-22 | 29 | 41.7 | 47.1 | 58.5 | Both on | Fish packed in MS-1 arm, no kill seen | 1995 | 46 | 53.7716 | 0 |
| 2022-23 | 31.2 | 43.4 | 44.2 | 44.2 | Both off | Dec 23-26. Tilapia kill, est. half of fish. Dead along north levee for two weeks | 1996 | 30.2 | 43.6184 | 1 |
| 2023-24 | 32.6 | 44.1 | 48.4 | 56.6 | Both on |   | 1997 | 32.7 | 45.2249 | 1 |
| 2024-25 | 33.4 | 45.1 | 49.5 | 57.3 | Both on |   | 1998 | 32 | 44.7751 | 1 |
| 2025-26 | 30.7 | 43.5 | 48 | 55.1 | Both on | No kill seen | 1999 | 37.4 | 48.2452 | 0 |
|   |   |   |   |   |   |   | 2000 | 38.6 | 49.0163 | 0 |
|   |   |   |   |   |   |   | 2001 | 39.4 | 49.5304 | 0 |
| Pond low = a + b x air: b | 0.6426 |   |   |   |   |   | 2002 | 30.2 | 43.6184 | 1 |
| a | 23.4117 |   |   |   |   |   | 2003 | 40.2 | 50.0445 | 0 |
| Correlation | 0.9983 |   |   |   |   |   | 2004 | 44.8 | 53.0005 | 0 |
|   |   |   |   |   |   |   | 2005 | 34.7 | 46.5102 | 1 |
|   |   |   |   |   |   |   | 2006 | 36.7 | 47.7954 | 0 |
| Share of winters cold enough | 0.3659 |   |   |   |   |   | 2007 | 43.9 | 52.4222 | 0 |
| Winters without heat by mid-2032 | 3 |   |   |   |   |   | 2008 | 37.4 | 48.2452 | 0 |
| Winters without heat by the end of 2041 | 12 |   |   |   |   |   | 2009 | 38.9 | 49.2091 | 0 |
| Chance tilapia are gone or nearly so by 2032 | 0.745 |   |   |   |   |   | 2010 | 37.7 | 48.438 | 0 |
| Chance by 2041 | 0.9958 |   |   |   |   |   | 2011 | 30.9 | 44.0683 | 1 |
| Title passes January 1, 2030, so the first unheated winter is already under way. Winters are treated as independent. |   |   |   |   |   |   | 2012 | 41.8 | 51.0727 | 0 |
|   |   |   |   |   |   |   | 2013 | 36.7 | 47.7954 | 0 |
|   |   |   |   |   |   |   | 2014 | 37.1 | 48.0524 | 0 |
| Survey (April) | Tilapia (fish/hr) | Bass (fish/hr) | Shad (fish/hr) | Tilapia share of biomass (%) |   |   | 2015 | 41.4 | 50.8156 | 0 |
| 2013 | 188 | 41 | 96 | 54 |   |   | 2016 | 40.2 | 50.0445 | 0 |
| 2014 | 201 | 38 | 104 | 51 |   |   | 2017 | 38 | 48.6308 | 0 |
| 2015 | 176 | 44 | 111 | 49 |   |   | 2018 | 29.8 | 43.3614 | 1 |
| 2016 | 195 | 40 | 99 | 53 |   |   | 2019 | 36.6 | 47.7311 | 0 |
| 2017 | 214 | 36 | 118 | 57 |   |   | 2020 | 43.1 | 51.9081 | 0 |
| 2018 | 182 | 39 | 107 | 49 |   |   | 2021 | 23.6 | 39.3772 | 1 |
| 2019 | 209 | 42 | 113 | 52 |   |   | 2022 | 29 | 42.8473 | 1 |
| 2020 | 221 | 37 | 109 | 47 |   |   | 2023 | 31.2 | 44.261 | 1 |
| 2021 | 9 | 45 | 131 | 4 |   |   | 2024 | 32.6 | 45.1607 | 1 |
| 2022 | 84 | 52 | 140 | 27 |   |   | 2025 | 33.4 | 45.6748 | 1 |
| 2023 | 47 | 49 | 127 | 17 |   |   | 2026 | 30.7 | 43.9397 | 1 |
| 2024 | 118 | 43 | 119 | 36 |   |   |   |   |   |   |
| 2025 | 171 | 41 | 104 | 55 |   |   |   |   |   |   |
| 2026 | 186 | 39 | 108 | 50 |   |   |   |   |   |   |
| Average 2013-2020 | 198.25 | 39.625 | 107.125 | 51.5 |   |   |   |   |   |   |
| Average 2021-2023 (tilapia knocked back) | 46.6667 | 48.6667 | 132.667 | 16 |   |   |   |   |   |   |

… (6 more sheets in the original file: Years, Sim\_A, Sim\_B, Sim\_C, Weather, River daily)

## Mound\_Slough\_memo\_to\_Lands\_Committee.docx

[Open the file](output/Mound_Slough_memo_to_Lands_Committee.docx) · Word document, 247 KB

**MEMO**

**To:** Lands Committee, Lower Brazos Prairie Trust (Billy Armstrong)

**From:** Tamika Li

**Cc:** Marisol Thompson, Tiffany Huang, Anna Reed

**Date:** December 12, 2026, for the January 14, 2027 meeting

**Re:** Mound Slough Reservoir: what we would own in 2032 and 2041

#### The short answer

**As the term sheet is written, we do not expect the Kettle Island rookery to last to 2041 under any of the three options.** Option C gives it the best odds. Changes to the terms could turn that around under B or C; see “What to ask Bluestem for” below.

The main reason is that **the lake leaks**. Near full, about 3,500 acre-feet a year seeps out, and the river pumps have been making it up. With the plant closed and no pumping, an average year brings in about 11,400 acre-feet of rain and runoff and takes out about 12,900. The lake falls.

- **Option A (full closure).** The lake drops about 1.5 feet by 2032 and nearly 3 feet by 2041 in ordinary weather. A drought like 2011 would shrink it to between 1,300 and 1,500 acres.

- **Option B (seasonal gas unit).** Bluestem’s pumps stop the lake from falling below 65.5 feet, and most years it would sit near that. This is the steadiest lake in a drought. The floor is too low for the rookery.

- **Option C (Trust pumps).** The lake holds near 67 feet in ordinary years and drops in droughts, when the river is too low to pump. It also needs a state approval we do not have: the water right allows pumping only to cool a steam power plant. **Without that amendment, Option C becomes Option A.**

Under all three, the lake stays green through 2041, gets less salty, and loses its tilapia.

#### What we would own

|                                               | **Today** | **A 2032** | **A 2041**   | **B 2032** | **B 2041**   | **C 2032** | **C 2041**    |
|-----------------------------------------------|-----------|------------|--------------|------------|--------------|------------|---------------|
| **Level, ordinary year** (ft)                 | 67.6      | 66.1       | 64.8         | 66.0       | 65.9         | 67.2       | 67.2          |
| Size (acres)                                  | 2,390     | 2,240      | 2,090        | 2,230      | 2,230        | 2,350      | 2,350         |
| **Level, dry year** (ft)                      | –         | 63.7       | 61.9         | 65.6       | 65.6         | 66.0       | 66.0          |
| Size (acres)                                  | –         | 1,910      | 1,590        | 2,200      | 2,200        | 2,240      | 2,240         |
| **Lowest if 2011 repeats** (ft)               | –         | 61.6       | 60.7         | 65.5       | 65.5         | 64.0       | 64.0          |
| **Phosphorus** (ug/L)                         | 87        | 65         | 48           | 69         | 54           | 68         | 53            |
| Summer algae (chlorophyll, ug/L)              | 70        | 47         | 31           | 52         | 39           | 48         | 34            |
| **Dissolved solids** (mg/L), ordinary         | 1,210     | 770        | 270          | 870        | 520          | 720        | 340           |
| Dissolved solids, dry year                    | –         | 1,180      | 480          | 1,070      | 740          | 920        | 510           |
| **Tilapia gone or nearly so**                 | no        | 3 in 4     | near certain | 3 in 4     | near certain | 3 in 4     | near certain  |
| **Rookery:** at least one season lost by then | –         | 3 in 4     | near certain | 5 in 6     | near certain | 1 in 4     | near certain  |
| Colony gone for good by then                  | –         | 1 in 2     | near certain | 3 in 5     | near certain | 1 in 10    | about 9 in 10 |

*Feet on the pump house gauge; full is 68.0. From 41 replays of past weather and river flow: “ordinary” is the middle result, only 1 year in 10 is drier than “dry”. Phosphorus and algae are for ordinary years. C assumes the water right is amended by 2030.*

(picture: Three line charts of lake level 2030 to 2041 for options A, B and C, in ordinary and dry years, with a dashed line showing the level below which coyotes can reach the island.)

*Figure 1. Average lake level each year. The rookery odds above use the lowest level from March through July.*

#### The rookery

In June 2011 coyotes waded to the island through about 1.3 feet of water, with the gauge at 64.9. The colony was lost that season and took four years to come back. The state biologist said a second bad year would likely have finished it.

**Option B’s floor was set six-tenths of a foot above that 2011 reading. The bar has since come up eight-tenths.** Tiffany’s 2024 survey used a different elevation system from the plant gauge; once converted, the high point of the bar is 64.4 feet, against 63.6 in 2010. Opal Ross’s rod reading in June 2023 agrees to within an inch. On today’s bar, coyotes could make the same crossing at 65.7 feet. If the bar keeps rising at that rate, they could cross at 66.2 in 2032 and 66.7 in 2041. At 65.5 feet, Option B would leave about 7 inches of water on the bar in 2032 and about an inch in 2041.

(picture: Left: profile of the bar between shore and island in 2010 and 2024 with the Option B floor. Right: forecast phosphorus by option compared with today and with Tidewrack’s figure of 20.)

*Figure 2. Left: the shallow bar, surveyed in 2010 and 2024. Right: phosphorus in an ordinary year under each option.*

**Option C** keeps a safe depth in ordinary years. The danger is drought. The pump may run only when the river is above set flows, and in 2011 that was true on 85 days all year and only 2 after May. One choice is ours to make: pumping to 68 feet instead of 67 whenever the river allows, within the same 3,500 acre-foot yearly limit, would cut the chance that the colony is gone by 2041 from about 9 in 10 to about 1 in 3. It would roughly double the pumping.

#### Water quality and fish

**Algae.** Tidewrack is right that the river brings about four-fifths of the phosphorus coming in. But the lake bed holds roughly 16 years’ worth of that supply, and warm weather releases it. In 2023 the river pumps were off from February to late May and the August reading was 142, against a usual August of 137. The mud will feed the lake for decades. Expect slow improvement and two to three feet of clarity, not clear water and plant beds.

**Dissolved solids** fall as seepage carries salt out and less river water comes in. A bad drought would interrupt that: under Option A, a 2011 repeat in 2032 would push them to about 1,800 for a few months.

**Fish.** Tilapia are half the fish by weight, and plant heat is what carries them through winter. No option heats the lake from October to April. In our own unheated Kettner Pond they died out in the first winter. Expect a large die-off in one of the first few winters, then a bass and shad lake. Bass catches held up when tilapia crashed in 2021 to 2023, and so did the rookery. Under Option A a severe drought would leave less than a third of today’s water, and broader fish kills become likely.

#### How sure we are

| **Part**          | **Confidence**                                                             | **Why, and the likely range**                                                                                                                                                                                                                                       |
|-------------------|----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lake level        | **High** that it falls without pumping. **Moderate** on how far.           | Three separate checks point to the leak: the drains that never stop, the lake’s salt, and months with no unit running when it still lost about 300 acre-feet. In 2041, Option A’s ordinary level could be 63.7 to 65.0; B and C stay within about 0.1 of the table. |
| Phosphorus, algae | **High** that the lake stays green. **Moderate** on the numbers.           | Our model tracks 14 years of samples closely. In 2041: A 42 to 53, B 48 to 64, C 46 to 59.                                                                                                                                                                          |
| Dissolved solids  | **Moderate**                                                               | Fits the record well, but the slough was sampled only nine times. In 2041: A 220 to 520, B 440 to 760, C 280 to 530.                                                                                                                                                |
| Fish              | **High** that tilapia go. **Low** on what follows.                         | Three winters of kills and the pond agree. No forecast of bass or shad numbers.                                                                                                                                                                                     |
| Rookery, A and B  | **High** that coyotes can cross. **Moderate** on when the colony gives up. | Holds even if the bar never rises another inch. The birds’ response rests on one event, in 2011.                                                                                                                                                                    |
| Rookery, C        | **Low**                                                                    | If the bar has stopped rising, the chance the colony is gone by 2041 drops from about 9 in 10 to 1 in 4. Two surveys cannot tell us. State approval is also uncertain.                                                                                              |

#### Where we stand on the Tidewrack outlook

We agree on rain, runoff, the river’s share of incoming phosphorus, the 2010 bar height, and that dissolved solids decline. Using Tidewrack’s settings, our model gives its dry-case low of 65.5 feet exactly. We part ways on four points:

| **Subject**      | **Tidewrack**                                                | **This forecast**               | **Why we differ**                                                                                                                                                                              |
|------------------|--------------------------------------------------------------|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lake level       | Stays within the top foot; surplus of 2,300 acre-feet a year | Falls; shortfall of about 1,600 | Tidewrack did not measure seepage and counted it as plant water use, so it vanished on paper when the plant closed. Its balance “closes” because the plant figure was solved to make it close. |
| Rookery          | An island in every case                                      | Reachable on foot under A and B | It used the 2010 bar and assumed coyotes need dry ground. They waded in 2011.                                                                                                                  |
| Phosphorus, 2032 | 20; clear water                                              | 65 (Option A)                   | It left out the lake bed. Our 2023 cores were not available to it.                                                                                                                             |
| Fish             | No change                                                    | Tilapia lost                    | It read winter temperatures from a heated lake.                                                                                                                                                |

#### What to ask Bluestem for before January 21

Ashley Olson is out until the new year, so these should go to Bluestem’s negotiators now. Items 1 to 3 change the forecast.

1.  **A nesting-season floor in Option B.** Hold 67.0 feet from March 1 through July 31, filling in February, and tie it to the bar: never less than 1.6 feet over its high point, resurveyed every few years. With 67.0, no season was lost in any of our 41 weather histories. It takes about 680 acre-feet a year more pumping, on top of about 2,100.

2.  **Lower the bar before we take title,** while Bluestem controls the lake, to about 62 feet and outside nesting season. That removed every lost season under B and C. Under A it buys time, but the colony was still gone by 2041 in two histories out of three. It needs an engineer, probably a permit, and a price; we have none of these.

3.  **Water rights in writing.** For C: will Bluestem apply now to amend the certificate, and may we walk away if it is refused? The present stored-water contract cannot move to us, so will Bluestem help us seek a new one? About 1,100 acre-feet a year on average, and up to 5,000 in a drought, kept the rookery safe in every history. For A and B: who holds the right to impound the lake once we own it? Our lawyers should check all of this.

4.  **What happens after 2041 in Option B.** Bluestem’s duty to pump ends and it keeps the pumps and the water right. From then on the lake would behave like Option A.

5.  **The first winters.** Title passes January 1, 2030, the day after the last plant heat. The 2021 die-off took a contractor hauling 61 tons of fish. Ask Bluestem to cover cleanup for the first three winters.

6.  **Records.** Dam safety inspection reports, including the wet spots off the east levee; monthly toe drain readings from now on; 2011 pumping and generation; the volume limit in the stored-water contract.

What the changes do for the rookery, all else as in the term sheet:

| **Chance the colony is gone by 2041**             | **Option A** | **Option B**         | **Option C**         |
|---------------------------------------------------|--------------|----------------------|----------------------|
| As the term sheet is written                      | near certain | near certain         | about 9 in 10        |
| Nesting-season floor of 67.0 feet                 | –            | none of 41 histories | –                    |
| New stored-water contract                         | –            | –                    | none of 41 histories |
| Our pump holds 68 feet instead of 67 (our choice) | –            | –                    | about 1 in 3         |
| Bar lowered to 62 feet and stays there            | about 2 in 3 | none of 41 histories | none of 41 histories |

*“None of 41” means none in the weather we replayed, with our best estimates for the bar and the coyotes. It is not a guarantee.*

#### What this rests on

No new field work was done. We assumed Bluestem does only what the term sheet requires, that future weather resembles 1985 to 2025, and that the bar keeps rising at its 2010 to 2024 rate. We did not price pumping, levee upkeep or dam safety. The 2011 gauge readings do not square with evaporation that summer, so some pumping probably went unrecorded; we tested the model on 2012 to 2026 instead. The workbook lists every assumption and can be rerun when the terms change.
