# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Line4\_Kill\_Step\_Study\_Design.docx

[Open the file](output/Line4_Kill_Step_Study_Design.docx) · Word document, 207 KB

**Line 4 Oven Kill-Step Study: Design**

Vulcan Ridge Foods, Inc., Birmingham Bakery. Items TF-210, TF-214, TF-221, TF-226, TF-231 and TF-238  
To: Sara Rogers, Tidewater & Finch Coffee Company  
For review by: Willie Andrews, process authority, 21 September 2026  
Requirement: TF-FSQ-031 revision 4  
Calculations: Line4_Kill_Step_Study_Workbook.xlsx; sheet names are given in \[brackets\]  
Prepared by: \[name and date to be added\]

#### 1 The design in short

We will challenge one item, **TF-226**, with *Enterococcus faecium* NRRL B-2354 in the peanut butter filling. There will be six runs on the production oven, three on 10 October and three on 17 October, with 12 inoculated baked bars counted from each. All of them ride in lane 12, the coldest. Every bar is cut open at the oven exit and its filling is in cold buffer within 15 seconds.

The main test is that the one-sided 95 % lower confidence bound on the mean reduction of *E. faecium* is **6.6 log10** or more. In this filling that equals 5.0 log10 of *Salmonella*, because the surrogate dies faster than *Salmonella* at baking temperatures. Two supporting tests are in section 8.

**The limits TF-226 runs to now do not hold.** At the 8.5 min low limit the filling in lane 12 gets a calculated 2.5 to 2.8 log10 of *Salmonella* inside the oven. The low limit has to rise to **10.35 min** and the target from 9.5 to **10.5 min**. That costs **9.5 % of the line rate on TF-226**. The other five items keep their speed.

Table 1. What can be said about each item if the study passes

[TABLE]

The cocoa, coating, drizzle and pecans need their own supplier controls in your file. They are 0.8 % of TF-221 and 13 % of TF-238.

#### 2 Limits: why today’s do not hold, and what the new ones cost

Figure 1. Calculated kill in TF-226 filling, lane 12, filling at aw 0.42 \[TF226_bake, TF226_design\]

(picture)

The kill is the sum, over the bake, of Δt × 10^((T − 80)/z) / D80. T is the June logger temperature every 5 seconds; D80 and z are the laboratory’s values for the filling. It counts time inside the oven only. The cooling conveyor has no limits or records, so section 3.3 of your standard gives it no credit. The everyday bake is not the concern: at 9.5 min with zones at set point the same filling calculates to 7.2 log10. The concern is what the limits would allow.

##### Floyd Huang’s question about the July pilot

The pilot’s 5.4 log10 at 7.0 min does not show room in the 8.5 min limit \[Pilot\].

- The 5.4 was worked from a target start count of 8.40, and counted on KF agar, which misses heat-injured cells. With the start count actually measured (7.93) and the split-plate correction (0.49), it is **4.5**.

- Only about **1.7** of that is calculated to have happened in the oven. The bars went whole into ice slurry about 20 seconds after the exit with centres near 87 °C, and kept killing. The broth culture may also have been easier to kill.

- The bars rode in lanes 5 and 8, not in lane 12. The wet inoculum had raised the filling from aw 0.46 to 0.53, which makes both organisms easier to kill. The driest filling the kettle makes is 0.42.

- It is a figure for *E. faecium*, not for *Salmonella*.

Table 2. Limits to run to afterwards \[Limits_cost\]

[TABLE]

All other limits stay as they are in OP-L4-OVN-012. The maximum damper opening of 45 % is the study condition.

##### What it costs

- **Rate.** 42,400 bars an hour at target falls to 38,400, a loss of 9.5 %. Floyd’s rule of 5 % per half minute gives 10 %. On the 2026 forecast of 17.2 million bars that is about 43 more oven hours a year at full band.

- **Alarms.** The zone alarm sits 1 °C below the normal ±4 °C burner cycle instead of 2. Each trip wastes at least one oven of bars, 6,720. We do not know how often it would have tripped, so Oven Engineering will check the historian by 30 September.

**Why not something cheaper?** Tighter temperature cannot replace time. Even with the alarm at −5 °C, the tightest the burners can hold, 9.25 min gives 4.3. A limit of 10.0 min would need a 9.65 min study. That predicts 4.8, below 5.0 before any confidence margin comes off, and there is no line time for a repeat before January.

We recommend bringing in the new limits as soon as the design is accepted, not after the study. The cost would start then. The historian check will also show whether any TF-226 has been baked near the old limits.

#### 3 Why TF-226 stands for all six

A single challenged item has to be the hardest one. We compared all six at the edge of their own limits: lane 12, low-limit bake, zones at the low alarm, coldest permitted entry, driest permitted dough or filling \[Items\].

Table 3. Calculated Salmonella kill inside the oven, coldest lane, limits at their edge

| **Item**                   | **Where**             | **Kill (log10)** | **Basis**                                                                                                                                                   |
|----------------------------|-----------------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **TF-226 as studied**      | Peanut butter filling | **5.7**          | June trace at 10.0 min, corrected to study settings                                                                                                         |
| **TF-226 at new limits**   | Peanut butter filling | 6.7              | Same trace, read at 10.35 min                                                                                                                               |
| **TF-210, TF-238**         | Centre of dough       | 7.1              | Own dough. TF-238 has no trace of its own; same dough, size, weight and limits as TF-210                                                                    |
| **TF-221**                 | Centre of batter      | 7.2              | Own batter                                                                                                                                                  |
| **TF-214**                 | Centre of dough       | 7.6              | Own dough. The centre reaches about 91 °C and the laboratory tested to 85. With no credit for rates above 85 °C it is 4.7, hence the extra D-value at 90 °C |
| **TF-231, low limit 10.0** | Blueberry filling     | 9.4              | Own filling. At today’s 9.5 min it is 6.4, less than TF-226 at its new limits                                                                               |

Peanut butter filling is the hard case because it is dry (aw 0.46 against 0.72 to 0.84 elsewhere) and because heat gains on *Salmonella* slowly in it (z of 15.5 °C against 9 to 11). The dough around the filling is not a concern: at 2.5 mm depth it gets more than 60 log10 by calculation, even at 8.5 min in lane 12. A second challenged item would cost 110 minutes of line time a day, and so at least one of the three runs.

#### 4 Study settings

Table 4. Settings for every run

| **Setting**               | **Study**                                                   | **Rule for counting the run**                                                        |
|---------------------------|-------------------------------------------------------------|--------------------------------------------------------------------------------------|
| **Bake time**             | 10.0 min (4.20 m/min)                                       | Each bar is in buffer within 10.35 min of entering the oven                          |
| **Zone set points**       | 198 / 216 / 209 °C                                          | Each zone’s mean, from first test bar in to last out, at or below 199 / 217 / 210 °C |
| **Exhaust damper**        | 45 % open                                                   | 45 % throughout                                                                      |
| **Band load**             | Full, with plain TF-226                                     | Loaded 20 min before the first test bar, so the zones settle                         |
| **Bars**                  | Hand-filled; production dough; target 45 g and 30 % filling | Each bar weighed; none under 45.0 g before baking                                    |
| **Entry temperature**     | 19 to 20 °C                                                 | No bar above 20 °C                                                                   |
| **Filling aw when baked** | 0.41                                                        | 0.40 to 0.42, measured on a spare bar from each lot                                  |

**Why 10.0 min supports a limit of 10.35.** The filling goes on dying until it meets cold buffer, and no one can do that inside the oven. So we count the seconds outside as part of the bake: 10.0 min, plus up to 0.1 min of band drift, plus up to 15 seconds to the buffer, is never more than 10.35. In June the centre was still rising at the exit, from 93.2 °C to 93.6 °C over those 15 seconds, so they stand in fairly for time in the oven.

The study should deliver 5.7 log10 of *Salmonella* at the centre of the filling on our low estimate, and 6.1 if the small differences between June zone readings are only noise \[TF226_design\].

#### 5 Organism and inoculum

##### E. faecium needs a conversion in this filling

The laboratory called *E. faecium* a suitable surrogate because its D-value at 80 °C is higher than that of *Salmonella* in all five materials. In peanut butter filling that reverses above 83 °C, and most of the kill happens above that. At 90 °C the D-values are 0.39 min for *E. faecium* and 0.52 min for *Salmonella*. Counting *E. faecium* log for log would overstate the result.

We therefore multiply by K, the calculated *Salmonella* kill divided by the calculated *E. faecium* kill on the same temperature trace. At study settings K is 0.78, with a lower 95 % bound of 0.76 \[Pass_number\]. It stays 0.75 to 0.80 across the conditions we expect.

##### Inoculum

**Preparation I‑2**: lawn-grown on TSAYE, pelleted, suspended in peanut oil and mixed through the whole filling at 10 g per kg. It is then held five days at 25 °C at aw 0.41. It adds no water, and it matches how the laboratory made the filling for the D-values. The start count when baked will be 7.7 to 8.2 log10 CFU/g. Each of the six lots is grown separately, and only filling is inoculated.

The broth culture (I‑1) is rejected because its water makes the filling easier to sterilize. The talc culture (I‑3) starts at 7.2 at best and may arrive at 6.6, which cannot show a 6.6 log10 reduction with a margin \[Count_range\].

#### 6 Where the samples sit, and how many

Figure 2. Test section of the band, every run

(picture)

- **Across the band: lane 12.** It had the lowest product temperature of the lanes logged in all 25 June passes with a sound lane 12 thermocouple, and about 77 % of lane 1’s kill. The May air survey points to lane 1, but it was taken over an empty band; product temperature decides. Lanes 10 and 11 have never been logged, so the September passes will check them.

- **In the product: the filling**, where the kill is lowest.

- **Along the band:** one bar every 1.5 m (21 seconds), so each of two cutters has about 43 seconds a bar and the group spans several minutes of burner cycling.

- **Temperature:** a logger in every run, with seven thermocouples in lane 12 filling, two in lane 11 and one off centre, all in plain bars.

Table 5. Samples per run \[Samples\]

| **Sample**                  | **Per run** | **Six runs** | **Purpose**                                       |
|-----------------------------|-------------|--------------|---------------------------------------------------|
| **Baked, inoculated**       | 12          | 72           | The result. The standard asks for nine            |
| **Unbaked, inoculated**     | 6           | 36           | Start count. Same bars, cutting, bags and journey |
| **Baked, not inoculated**   | 1           | 6            | Background                                        |
| **Unbaked, not inoculated** | 1           | 6            | Background of the filling                         |
| **Total**                   | 20          | 120          | Fills the 60 places held each Sunday              |

**The run is the replicate, not the bar.** Bars in one run share a lot, an oven setting and a half hour, and the July pilot showed most of the spread lies between runs. Its run means had a standard deviation of 0.36. Six runs give a margin of 0.29 log10 below the mean; three runs, the minimum in the standard, would give 0.60.

Runs start at 07:15, 08:50 and 10:25, and the last test bar is out at 11:00 \[Run_schedule\]. A fourth start at 12:00 would finish at 12:35, after Kyle Haddad’s 12:30 limit. The laboratory can make only three lots a week in any case.

#### 7 Taking, moving and counting the samples

- **At the exit.** The crew of four works from the operator side, next to lane 12. One lifts the bar, two take turns to cut it and squeeze the filling out, and one times, weighs and seals. The filling goes straight into a tared laboratory bag holding 90 mL of buffer at 2 °C, which brings it to about 7 °C at once. Whole bars are not chilled: their centres stay hot enough to kill for minutes.

- **What counts.** 10 g or more, in buffer within 15 seconds. One bar holds about 13.5 g of filling and gives one sample. The three spare bars replace any that are late, short or broken. That decision is made on the platform, before any count is known.

- **Travel.** Bags go into a logged cooler at 4 °C or below, to reach Athens on Sunday morning. The first samples of the day must be plated by 19:45 on Sunday, 36 hours after they are taken.

- **Counting.** Baked bars by method **E‑4**: TSAYE with an esculin-iron overlay, 10 mL plated, detection limit 1 CFU/g. It uses the same medium as the D-values and can show a reduction of at least 7.7 log10. E‑3 stops at 6.7, and KF and E‑2 at 5.7. The MPN (E‑5) is limited to 18 a day, six a run. Unbaked controls are counted by E‑2.

- **Blank plates.** Many baked bars may show no colonies. Each is entered as 1 CFU/g, which can only understate the kill.

- **Afterwards.** Spare inoculated bars and the plain bars around them are bagged and destroyed. The band and platform are sanitized and swabbed before Sunday’s product.

#### 8 The pass number

For each run: the mean log10 count of its six unbaked controls, less the mean log10 count of its 12 baked bars. The six run results give a mean and a standard deviation s. The lower bound is the mean less t × s / √n, with t = 2.015 for six runs. All three tests below must hold \[Pass_number, section 3\].

Table 6. Acceptance

| **Test**                                                       | **Number**                                                                                 | **Expected, low estimate** |
|----------------------------------------------------------------|--------------------------------------------------------------------------------------------|----------------------------|
| **1. Lower 95 % bound, E. faecium**                            | **6.6 log10 or more.** This is 5.0 / 0.76, rounded up                                      | 7.0                        |
| **2. Lower 95 % bound, Salmonella**                            | **5.0 log10 or more**, each run multiplied by the lower-bound K from its own lane 12 trace | 5.3                        |
| **3. Calculated Salmonella kill at the centre of the filling** | **5.0 log10 or more in every run**, from the mean lane 12 trace                            | 5.7                        |

The October resistance results may raise the 6.6; they will not lower it. A run is dropped only for breaking a rule in Table 4, for a cooler above 4 °C, for plating after 36 hours, or for fewer than nine valid bars or three sound lane 12 traces. At least four runs must count, and n and t follow the number that do.

Test 3 is there because a 10 g sample takes in the whole filling, whose edges run hotter than its centre. One misplaced June thermocouple suggests the count could read up to about 1 log10 above the true centre.

We put the chance of passing at about 83 % on the low estimate and 98 % on the higher one. The logger passes in September will show which is right before any lot is used.

#### 9 What has to be finished before the first run

Table 7. Dates \[Before_first_run\]

[TABLE]

If the recalculation falls short, no lot goes on the band and we come back to Willie Andrews with a longer bake. There is little room for one: the high limit is 10.75 min.

Counts are complete about 21 October. Laboratory cost at quoted prices is \$25,736, without the holding check or courier. The six runs waste about 212 minutes of plain TF-226, some 143,000 bars.

#### 10 Assumptions, and points for the process authority

##### Points we ask Willie Andrews to rule on

- Seconds outside the oven counted as bake time, on the basis in section 4.

- Whole filling as the sample, with a calculated centre as the third test. The laboratory’s smallest portion is 10 g, so the centre alone cannot be counted.

- Study bars at target weight. Bars up to 46 g and filling up to 32 % are within specification and will heat more slowly. We have no June data for them; the 29 September pass measures two.

##### Assumptions

Table 8. What we have assumed, and what would change it

| **Assumption**                                                                                                                                     | **Effect if wrong**                                                                                   | **Settled by**                                                                    |
|----------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| z in the filling is the same at aw 0.41 as at 0.46. Only 80 °C was tested at 0.41                                                                  | Changes K, the pass number and every TF-226 figure                                                    | D-values, 8 October                                                               |
| D-values run straight on above the highest temperature tested (90 °C for fillings, 85 °C for doughs)                                               | As above. For the doughs it matters most for TF-214                                                   | D-values, 8 October, for TF-226 and TF-214                                        |
| Dry doughs and blueberry filling gain resistance as peanut butter filling does (about 10 % in D for 0.02 aw)                                       | Moves Table 3 by about 1 log10. The gap to TF-226 as studied is 1.4 or more                           | Not planned. Tests at low aw can be added at \$1,900 per material and temperature |
| Corrections for entry and zone temperature worked from June traces taken near 22 °C                                                                | About 0.4 log10 for each. Only one sound lane 12 trace exists at 10.0 min                             | Logger passes, 29 September                                                       |
| The drying surface of a bar is no safer a place for *Salmonella* than its centre, because it is hotter. The laboratory report does not cover crust | Would add a location to test                                                                          | Process authority                                                                 |
| Ten working days’ notice for lots runs to release, not to the start of growth                                                                      | First three lots would miss 10 October                                                                | A call to the laboratory before 21 September                                      |
| Run-to-run spread is like July’s                                                                                                                   | On the low estimate the study still passes with a standard deviation up to 0.83, against 0.36 in July | The study                                                                         |

## Line4\_Kill\_Step\_Study\_Workbook.xlsx

[Open the file](output/Line4_Kill_Step_Study_Workbook.xlsx) · Excel workbook, 233 KB

**Sheet: Summary**

| Line 4 kill-step study: key numbers |   |   |   |
|---|---|---|---|
| Every number here is linked to the sheet that calculates it. Blue = input from the source files. Blue on yellow = assumption. Green = result used in the design. |   |   |   |
| Number | Value | Unit | Where it comes from |
| Salmonella kill in TF-226 filling at today's 8.5 min limit, bars entering at 22 °C, aw 0.42 | 2.824 | log10 | TF226\_bake. Lane 12, inside the oven only |
| Same, with every other limit at its edge | 2.4881 | log10 | TF226\_bake |
| Same filling in ordinary production: 9.5 min, zones at set point | 7.2466 | log10 | TF226\_bake |
| New low limit for TF-226 bake time | 10.35 | min | Limits\_cost |
| Salmonella kill at the new limits, all at their edge | 6.7454 | log10 | TF226\_design |
| Salmonella kill expected in the study, low estimate | 5.6867 | log10 | TF226\_design |
| Salmonella kill expected in the study, June-average estimate | 6.0771 | log10 | TF226\_design |
| E. faecium dies faster than Salmonella in this filling above | 83.284 | °C | D\_and\_z |
| Conversion K, Salmonella per E. faecium | 0.7805 |   | Pass\_number |
| PASS NUMBER, lower 95 % bound on mean E. faecium reduction | 6.6 | log10 | Pass\_number. Equals 5.0 of Salmonella |
| Largest reduction the count can show, worst start count | 7.7 | log10 | Count\_range. I-2 inoculum, method E-4 |
| Runs and baked inoculated samples per run | 6 x 12 |   | Run\_schedule, Samples |
| Chance of passing, low to June-average estimate | 83% to 98% |   | Pass\_number. Narrowed by the logger passes before any lot is used |
| Lane 12 was coldest in this many of the 25 June passes with a sound lane 12 tip | 25 | passes | Lethality. HP26-16 is left out: its lane 12 tip was off centre |
| Lane 12 kill as a fraction of lane 1 | 0.7677 |   | Lethality |
| Loss of rate on TF-226 | 0.0952 |   | Limits\_cost |
| Extra oven hours a year on TF-226 | 42.6587 | h | Limits\_cost |
| Laboratory cost | 25736 | \$ | Before\_first\_run |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Change a blue cell and the rest of the workbook follows. |   |   |   |
| Oven and band | Value | Unit | Source or reason |
| Heated length | 42 | m | L4-OVN-G01 |
| Lanes | 12 |   | L4-OVN-G01 |
| Bar pitch along the band | 0.075 | m | L4-OVN-G01 |
| Study settings, TF-226 | Value | Unit | Source or reason |
| Study bake time | 10 | min | Design choice. Same as June trials HP26-15 and -16 |
| Bake time control | 0.1 | min | OP-L4-OVN-012, normal control |
| Longest time from oven exit to cold buffer | 15 | s | Design choice. Later bars are not counted |
| Usual time from oven exit to cold buffer | 12 | s | To be shown in the rehearsal on 29 September |
| Entry temperature of study bars, middle of 19 to 20 | 19.5 | °C | Design choice |
| Mean zone reading above set point in the June low-limit passes, TF-226 | 0.25 | °C | From the trial log. The study uses the same set points (198 / 216 / 209), so the same offset is expected |
| New running limits, TF-226 | Value | Unit | Source or reason |
| Entry temperature low limit | 20 | °C | Design choice. Was 18 |
| Bake time low limit | 10.35 | min | Study bake + control band + longest time to cold buffer |
| Zone low alarm below set point | 5 | °C | Design choice. Was 6 |
| Correcting a June trace to other conditions | Value | Unit | Source or reason |
| Temperature the filling or centre is heading for | 101 | °C | Fitted to the lane 12 low-limit traces, 100.5 to 104. Used only to shrink an entry temperature difference as the bar heats |
| Change in product temperature rise per 1 °C of zone temperature | 0.0086 | fraction | Lane 12 at 555 s, set point passes (HP26-13, -14) against low-limit passes (HP26-17, -18). Damper also changed (35 to 45 %), so this overstates the zone effect a little |
| Uncertainty of a predicted Salmonella kill (1 standard deviation) | 0.3 | log10 | Logger ±0.5 °C taken as two standard deviations gives about 0.2; the rest is trace-to-trace and resistance fit |
| Water activity | Value | Unit | Source or reason |
| Filling aw in the study | 0.41 |   | Target 0.41, accepted 0.40 to 0.42. The lowest the kettle gives is 0.42 |
| Lowest filling aw in production | 0.42 |   | PD-L4-TF rev 9 |
| Rise in ln D per 1.00 fall in aw, used for doughs and blueberry filling | 4.7694 | per aw | BORROWED: steeper of the two slopes in Table 7 (peanut butter filling). No low-aw data exist for matrices A, B, C or E |
| Statistics | Value | Unit | Source or reason |
| Runs | 6 |   | Two dates, three runs each |
| Inoculated baked samples per run | 12 |   | Standard asks for at least nine |
| Reduction of Salmonella required | 5 | log10 | TF-FSQ-031, 3.1 and 3.2 |

**Sheet: D\_and\_z**

| Thermal resistance (CPL-26-0417) and the surrogate conversion |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Individual D-values typed from Tables 2 to 7. Fits are least squares on log10 D against temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Matrix | T (°C) | Salm. rep 1 | rep 2 | rep 3 | E. fae. rep 1 | rep 2 | rep 3 | Salm. log10 D | rep 2 | rep 3 | E. fae. log10 D | rep 2 | rep 3 |
| A | 70 | 6.96 | 7.02 | 6.86 | 13.93 | 13.41 | 14.23 | 0.8426 | 0.8463 | 0.8363 | 1.144 | 1.1274 | 1.1532 |
| A | 75 | 2.12 | 1.99 | 2.18 | 4.29 | 4.21 | 4.32 | 0.3263 | 0.2989 | 0.3385 | 0.6325 | 0.6243 | 0.6355 |
| A | 80 | 0.589 | 0.623 | 0.659 | 1.31 | 1.37 | 1.38 | -0.2299 | -0.2055 | -0.1811 | 0.1173 | 0.1367 | 0.1399 |
| A | 85 | 0.186 | 0.183 | 0.188 | 0.423 | 0.423 | 0.418 | -0.7305 | -0.7375 | -0.7258 | -0.3737 | -0.3737 | -0.3788 |
| B | 70 | 10.65 | 9.58 | 9.93 | 16.27 | 16.68 | 17.31 | 1.0273 | 0.9814 | 0.9969 | 1.2114 | 1.2222 | 1.2383 |
| B | 75 | 3.4 | 3.14 | 3.48 | 5.49 | 5.88 | 6.16 | 0.5315 | 0.4969 | 0.5416 | 0.7396 | 0.7694 | 0.7896 |
| B | 80 | 1.07 | 1.16 | 1.08 | 1.97 | 1.99 | 2.03 | 0.0294 | 0.0645 | 0.0334 | 0.2945 | 0.2989 | 0.3075 |
| B | 85 | 0.349 | 0.383 | 0.363 | 0.733 | 0.671 | 0.662 | -0.4572 | -0.4168 | -0.4401 | -0.1349 | -0.1733 | -0.1791 |
| C | 70 | 5.89 | 5.62 | 5.68 | 12.24 | 11.84 | 10.95 | 0.7701 | 0.7497 | 0.7543 | 1.0878 | 1.0734 | 1.0394 |
| C | 75 | 1.62 | 1.48 | 1.59 | 3.41 | 3.4 | 3.27 | 0.2095 | 0.1703 | 0.2014 | 0.5328 | 0.5315 | 0.5145 |
| C | 80 | 0.418 | 0.42 | 0.425 | 1.04 | 0.922 | 0.968 | -0.3788 | -0.3768 | -0.3716 | 0.017 | -0.0353 | -0.0141 |
| C | 85 | 0.109 | 0.119 | 0.114 | 0.282 | 0.295 | 0.274 | -0.9626 | -0.9245 | -0.9431 | -0.5498 | -0.5302 | -0.5622 |
| D | 75 | 4.87 | 4.95 | 4.74 | 7 | 6.92 | 6.81 | 0.6875 | 0.6946 | 0.6758 | 0.8451 | 0.8401 | 0.8331 |
| D | 80 | 2.35 | 2.3 | 2.23 | 2.64 | 2.6 | 2.7 | 0.3711 | 0.3617 | 0.3483 | 0.4216 | 0.415 | 0.4314 |
| D | 85 | 1.12 | 1.03 | 1.14 | 1.03 | 1.04 | 0.996 | 0.0492 | 0.0128 | 0.0569 | 0.0128 | 0.017 | -0.0017 |
| D | 90 | 0.512 | 0.534 | 0.522 | 0.399 | 0.374 | 0.398 | -0.2907 | -0.2725 | -0.2823 | -0.399 | -0.4271 | -0.4001 |
| E | 75 | 2.94 | 2.83 | 3.28 | 5.47 | 5.5 | 5.33 | 0.4683 | 0.4518 | 0.5159 | 0.738 | 0.7404 | 0.7267 |
| E | 80 | 1.07 | 0.994 | 1.08 | 1.98 | 2.01 | 2.06 | 0.0294 | -0.0026 | 0.0334 | 0.2967 | 0.3032 | 0.3139 |
| E | 85 | 0.37 | 0.374 | 0.361 | 0.725 | 0.745 | 0.73 | -0.4318 | -0.4271 | -0.4425 | -0.1397 | -0.1278 | -0.1367 |
| E | 90 | 0.128 | 0.126 | 0.131 | 0.256 | 0.271 | 0.282 | -0.8928 | -0.8996 | -0.8827 | -0.5918 | -0.567 | -0.5498 |
| Matrix | Component |   | D80 Salm. (min) | z Salm. (°C) | D80 E. fae. (min) | z E. fae. (°C) | Highest T tested | E. fae. tougher below (°C) | D ratio E/S at 80 | D ratio E/S at 90 | D ratio E/S at 93 |   |   |
| A | Oat bar dough |   | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 85 | whole range | 2.1641 | 2.3682 | 2.4331 |   |   |
| B | Ginger molasses cookie dough |   | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 85 | whole range | 1.8129 | 1.9655 | 2.0138 |   |   |
| C | Cocoa brownie batter-dough |   | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 85 | whole range | 2.3188 | 2.655 | 2.765 |   |   |
| D | Peanut butter filling |   | 2.3027 | 15.508 | 2.652 | 12.0253 | 90 | 83.284 | 1.1517 | 0.7492 | 0.6585 |   |   |
| E | Blueberry filling |   | 1.0509 | 10.9528 | 2.0021 | 11.4865 | 90 | whole range | 1.9052 | 2.1006 | 2.1631 |   |   |
| Only in the peanut butter filling does E. faecium lose its advantage: above the temperature in column I it dies faster than Salmonella. The laboratory compared D-values at 80 °C only. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The calculations use these fitted values. They agree with Table 1 of the report to rounding. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Effect of water activity, matrix D at 80 °C (Table 7, means of three) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | aw | Salm. D (min) | E. fae. D (min) | Relative to 0.46, Salm. | Relative to 0.46, E. fae. |   |   |   |   |   |   |   |   |
|   | 0.41 | 2.62 | 3.02 | 1.1441 | 1.1396 |   |   |   |   |   |   |   |   |
|   | 0.42 | 2.5504 | 2.9421 | 1.1137 | 1.1102 |   |   |   |   |   |   |   |   |
|   | 0.46 | 2.29 | 2.65 | 1 | 1 |   |   |   |   |   |   |   |   |
|   | 0.53 | 1.64 | 1.86 | 0.7162 | 0.7019 |   |   |   |   |   |   |   |   |
|   | 0.41 | 2.62 | 3.02 | 1.1441 | 1.1396 |   |   |   |   |   |   |   |   |
| Row 42 is the driest production filling, row 45 the study filling; both interpolated on log D (good from 0.41 to 0.46). z at 0.41 and 0.42 is taken as z at 0.46 until the October resistance results: ASSUMPTION. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spread about the fitted lines, matrix D |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Salmonella | E. faecium |   |   |   |   |   |   |   |   |   |   |
| Residual SD of log10 D |   | 0.0132 | 0.0096 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Traces**

| June 2026 product temperatures (°C), one column per channel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L4\_Heat\_Penetration\_June2026.csv re-laid side by side. Time is seconds from oven entry. HP26-05 CH02 read OPEN from 300 s; those cells are blank and the channel is not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial | HP26-01 | HP26-01 | HP26-01 | HP26-01 | HP26-02 | HP26-02 | HP26-02 | HP26-02 | HP26-03 | HP26-03 | HP26-03 | HP26-03 | HP26-04 | HP26-04 | HP26-04 |
| Channel | CH01 | CH02 | CH03 | CH04 | CH01 | CH02 | CH03 | CH04 | CH01 | CH02 | CH03 | CH04 | CH01 | CH02 | CH03 |
| Item | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 | TF-210 |
| Lane | 1 | 4 | 9 | 12 | 1 | 4 | 9 | 12 | 1 | 4 | 9 | 12 | 1 | 4 | 9 |
| Location | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre | Geometric centre |
| Time (s) | °C | °C | °C | °C | °C | °C | °C | °C | °C | °C | °C | °C | °C | °C | °C |
| 0 | 21.7 | 21.8 | 21.6 | 21.7 | 21.8 | 21.8 | 21.9 | 22 | 22.5 | 22.4 | 22.3 | 22.4 | 22.7 | 22.7 | 22.6 |
| 5 | 21.7 | 21.6 | 21.7 | 21.7 | 22 | 22 | 21.8 | 21.9 | 22.4 | 22.4 | 22.4 | 22.4 | 22.8 | 22.7 | 22.7 |
| 10 | 21.8 | 21.7 | 21.8 | 21.8 | 21.9 | 21.9 | 21.9 | 21.9 | 22.5 | 22.4 | 22.4 | 22.3 | 22.7 | 22.7 | 22.7 |
| 15 | 21.7 | 21.7 | 21.7 | 21.7 | 22 | 21.9 | 21.9 | 21.9 | 22.4 | 22.4 | 22.5 | 22.4 | 22.7 | 22.7 | 22.6 |
| 20 | 21.8 | 21.6 | 21.7 | 21.7 | 22 | 21.9 | 21.9 | 21.9 | 22.4 | 22.5 | 22.3 | 22.4 | 22.8 | 22.7 | 22.7 |
| 25 | 21.8 | 21.8 | 21.7 | 21.7 | 21.9 | 21.9 | 22 | 21.9 | 22.3 | 22.3 | 22.2 | 22.3 | 22.7 | 22.8 | 22.8 |
| 30 | 21.8 | 21.8 | 21.8 | 21.8 | 22 | 22.1 | 22 | 22.1 | 22.6 | 22.5 | 22.4 | 22.5 | 22.8 | 22.8 | 22.9 |
| 35 | 22 | 21.9 | 22 | 21.9 | 22.2 | 22.1 | 22.2 | 22.2 | 22.6 | 22.5 | 22.6 | 22.5 | 22.8 | 22.9 | 23 |
| 40 | 22.1 | 22.3 | 22.2 | 22.2 | 22.3 | 22.4 | 22.3 | 22.4 | 22.7 | 22.8 | 22.7 | 22.7 | 23.2 | 23.1 | 23.1 |
| 45 | 22.4 | 22.5 | 22.5 | 22.4 | 22.5 | 22.7 | 22.6 | 22.6 | 23.1 | 23.1 | 23 | 23 | 23.5 | 23.4 | 23.4 |
| 50 | 22.9 | 22.7 | 22.8 | 22.7 | 23 | 23.1 | 23 | 22.9 | 23.4 | 23.4 | 23.4 | 23.5 | 23.9 | 23.6 | 23.8 |
| 55 | 23.2 | 23.3 | 23.3 | 23.3 | 23.5 | 23.5 | 23.5 | 23.4 | 23.8 | 24 | 24 | 23.8 | 24.1 | 24.2 | 24.2 |
| 60 | 23.7 | 23.8 | 23.7 | 23.8 | 23.9 | 24 | 24.1 | 24 | 24.4 | 24.4 | 24.4 | 24.3 | 24.6 | 24.7 | 24.8 |
| 65 | 24.5 | 24.5 | 24.5 | 24.5 | 24.7 | 24.7 | 24.6 | 24.6 | 24.9 | 25 | 24.9 | 25 | 25.3 | 25.2 | 25.3 |
| 70 | 25.1 | 25.1 | 25.2 | 25.1 | 25.4 | 25.4 | 25.2 | 25.3 | 25.5 | 25.8 | 25.7 | 25.6 | 26 | 26 | 25.9 |
| 75 | 25.8 | 26 | 25.8 | 25.8 | 26.1 | 26.1 | 26 | 26 | 26.4 | 26.3 | 26.4 | 26.3 | 26.7 | 26.7 | 26.7 |
| 80 | 26.7 | 26.7 | 26.7 | 26.6 | 26.9 | 27 | 26.8 | 26.9 | 27.2 | 27.3 | 27.3 | 27.1 | 27.5 | 27.5 | 27.4 |
| 85 | 27.6 | 27.7 | 27.6 | 27.5 | 27.8 | 27.8 | 27.8 | 27.7 | 28.1 | 28.1 | 28 | 27.9 | 28.4 | 28.4 | 28.3 |
| 90 | 28.6 | 28.6 | 28.6 | 28.5 | 28.6 | 28.8 | 28.7 | 28.6 | 28.9 | 29 | 28.9 | 28.8 | 29.1 | 29.3 | 29.3 |
| 95 | 29.5 | 29.6 | 29.6 | 29.4 | 29.8 | 29.8 | 29.7 | 29.5 | 29.9 | 29.8 | 29.8 | 29.8 | 30.2 | 30.1 | 30.2 |
| 100 | 30.7 | 30.7 | 30.5 | 30.5 | 30.7 | 30.9 | 30.7 | 30.6 | 30.8 | 31.1 | 30.8 | 30.6 | 31.1 | 31.1 | 31.1 |
| 105 | 31.7 | 31.8 | 31.5 | 31.5 | 31.8 | 31.8 | 31.8 | 31.8 | 31.9 | 32 | 31.8 | 31.6 | 32.1 | 32.3 | 32.2 |
| 110 | 32.8 | 32.9 | 32.7 | 32.5 | 32.9 | 33 | 32.9 | 32.7 | 32.8 | 32.9 | 32.9 | 32.7 | 33.1 | 33.3 | 33.2 |
| 115 | 33.9 | 34 | 33.9 | 33.7 | 34 | 34.2 | 34 | 33.9 | 34 | 34.1 | 34 | 33.7 | 34.2 | 34.3 | 34.2 |
| 120 | 35 | 35.2 | 35 | 34.7 | 35.1 | 35.3 | 35.2 | 34.9 | 35.1 | 35.2 | 35.1 | 34.7 | 35.3 | 35.4 | 35.3 |
| 125 | 36.1 | 36.3 | 36.1 | 35.9 | 36.3 | 36.6 | 36.3 | 36.1 | 36.2 | 36.4 | 36.1 | 35.9 | 36.4 | 36.5 | 36.5 |
| 130 | 37.3 | 37.5 | 37.3 | 37.2 | 37.5 | 37.6 | 37.5 | 37.3 | 37.3 | 37.3 | 37.4 | 37 | 37.6 | 37.6 | 37.5 |
| 135 | 38.6 | 38.6 | 38.6 | 38.3 | 38.7 | 38.8 | 38.6 | 38.4 | 38.4 | 38.6 | 38.3 | 38.1 | 38.5 | 38.7 | 38.6 |
| 140 | 39.7 | 40 | 39.6 | 39.3 | 39.7 | 40.1 | 39.8 | 39.6 | 39.5 | 39.7 | 39.4 | 39.3 | 39.9 | 39.9 | 39.8 |
| 145 | 40.8 | 41 | 41 | 40.6 | 41 | 41.3 | 41 | 40.7 | 40.6 | 40.9 | 40.7 | 40.3 | 40.9 | 41 | 40.9 |
| 150 | 42.2 | 42.2 | 42 | 41.8 | 42.2 | 42.4 | 42.1 | 41.9 | 41.8 | 41.9 | 41.7 | 41.4 | 42 | 42.3 | 42.1 |
| 155 | 43.2 | 43.4 | 43.2 | 43 | 43.5 | 43.6 | 43.4 | 43 | 42.9 | 43.1 | 43 | 42.5 | 43.1 | 43.4 | 43.1 |
| 160 | 44.4 | 44.6 | 44.4 | 44 | 44.7 | 44.7 | 44.5 | 44.2 | 44 | 44.3 | 44 | 43.7 | 44.4 | 44.5 | 44.3 |
| 165 | 45.6 | 45.8 | 45.5 | 45.3 | 45.7 | 46 | 45.7 | 45.4 | 45 | 45.3 | 45.1 | 44.8 | 45.4 | 45.7 | 45.4 |
| 170 | 46.7 | 46.9 | 46.7 | 46.4 | 47 | 47.2 | 46.9 | 46.5 | 46.3 | 46.4 | 46.1 | 45.8 | 46.3 | 46.7 | 46.5 |
| 175 | 48 | 48.1 | 47.9 | 47.4 | 48 | 48.3 | 48.1 | 47.6 | 47.3 | 47.7 | 47.4 | 46.8 | 47.6 | 47.8 | 47.6 |
| 180 | 49.1 | 49.2 | 49.1 | 48.6 | 49.3 | 49.5 | 49.2 | 48.8 | 48.4 | 48.6 | 48.4 | 47.9 | 48.7 | 48.9 | 48.8 |
| 185 | 50.3 | 50.5 | 50.1 | 49.7 | 50.5 | 50.5 | 50.3 | 49.7 | 49.6 | 49.8 | 49.6 | 49 | 49.7 | 50 | 49.7 |
| 190 | 51.4 | 51.5 | 51.2 | 50.8 | 51.6 | 51.7 | 51.4 | 51 | 50.6 | 50.9 | 50.6 | 50.1 | 50.9 | 51.1 | 50.8 |
| 195 | 52.5 | 52.8 | 52.5 | 51.8 | 52.6 | 52.9 | 52.5 | 52 | 51.8 | 51.9 | 51.7 | 51.1 | 51.9 | 52.2 | 51.9 |
| 200 | 53.6 | 53.8 | 53.6 | 53 | 53.7 | 53.9 | 53.7 | 53.2 | 52.9 | 53 | 52.7 | 52.2 | 53 | 53.3 | 53 |
| 205 | 54.7 | 55 | 54.7 | 54.1 | 54.8 | 55.1 | 54.7 | 54.2 | 53.9 | 54.1 | 53.8 | 53.3 | 54.1 | 54.3 | 54 |
| 210 | 55.7 | 56 | 55.6 | 55.2 | 55.8 | 56.2 | 55.7 | 55.2 | 54.8 | 55.2 | 54.9 | 54.3 | 55.2 | 55.5 | 55.1 |
| 215 | 56.8 | 57.1 | 56.8 | 56.3 | 57 | 57.2 | 56.8 | 56.3 | 55.9 | 56.2 | 55.9 | 55.4 | 56.1 | 56.4 | 56.1 |
| 220 | 57.9 | 58.2 | 57.7 | 57.2 | 57.8 | 58.3 | 57.9 | 57.3 | 57 | 57.4 | 56.9 | 56.3 | 57.1 | 57.6 | 57.1 |
| 225 | 58.9 | 59.1 | 58.9 | 58.3 | 58.9 | 59.2 | 58.8 | 58.2 | 58 | 58.3 | 57.8 | 57.3 | 58.1 | 58.4 | 58.1 |
| 230 | 60 | 60.2 | 60 | 59.2 | 60.1 | 60.4 | 59.9 | 59.3 | 59 | 59.3 | 58.9 | 58.2 | 59.3 | 59.7 | 59.1 |
| 235 | 60.9 | 61.3 | 60.9 | 60.1 | 61.1 | 61.4 | 61 | 60.3 | 59.9 | 60.3 | 59.8 | 59.3 | 60.1 | 60.5 | 60.2 |
| 240 | 61.9 | 62.2 | 61.9 | 61.2 | 62.1 | 62.5 | 62 | 61.4 | 60.8 | 61.4 | 61 | 60.2 | 61.1 | 61.5 | 61.1 |
| 245 | 63 | 63.3 | 63 | 62.2 | 63 | 63.5 | 63 | 62.2 | 61.9 | 62.2 | 61.9 | 61.3 | 62.1 | 62.4 | 62 |
| 250 | 64 | 64.3 | 63.8 | 63.2 | 64.1 | 64.3 | 64.1 | 63.2 | 62.8 | 63.2 | 62.8 | 62 | 63 | 63.5 | 62.9 |
| 255 | 65 | 65.3 | 65.1 | 64.2 | 65 | 65.3 | 64.9 | 64.2 | 63.8 | 64.2 | 63.6 | 63.1 | 64 | 64.4 | 63.9 |

… (135 more rows and more columns in the original file)

**Sheet: Lethality**

| Kill inside the oven, calculated for every June channel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Log10 reduction = sum of 10^((T-80)/z)/D over time, 5 s steps, trapezoid rule, from oven entry to oven exit. Nothing after the exit is credited (TF-FSQ-031, 3.3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Uses the D and z reported for the component at its normal water activity. No allowance yet for low filling aw or cold entry: see TF226\_bake, TF226\_design and Items. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial | Item | Zones | Bake (min) | Channel | Lane | Location | Tip depth (mm) | Entry (°C) | Exit time (s) | D80 Salm. | z | D80 E. fae. | z | T at exit (°C) | Salmonella kill (log10) |
| HP26-01 | TF-210 | Set point | 9 | CH01 | 1 | Geometric centre | 7.4 | 21.7 | 540 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 94.8 | 66.3199 |
| HP26-01 | TF-210 | Set point | 9 | CH02 | 4 | Geometric centre | 7.2 | 21.7 | 540 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 95.4 | 75.3773 |
| HP26-01 | TF-210 | Set point | 9 | CH03 | 9 | Geometric centre | 7.2 | 21.7 | 540 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 95 | 66.0362 |
| HP26-01 | TF-210 | Set point | 9 | CH04 | 12 | Geometric centre | 7.3 | 21.7 | 540 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 93.7 | 50.5579 |
| HP26-02 | TF-210 | Set point | 9 | CH01 | 1 | Geometric centre | 7.5 | 21.9 | 540 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 95 | 66.9724 |
| HP26-02 | TF-210 | Set point | 9 | CH02 | 4 | Geometric centre | 7.4 | 21.9 | 540 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 95.6 | 77.3143 |
| HP26-02 | TF-210 | Set point | 9 | CH03 | 9 | Geometric centre | 7.1 | 21.9 | 540 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 94.9 | 64.6016 |
| HP26-02 | TF-210 | Set point | 9 | CH04 | 12 | Geometric centre | 7.3 | 21.9 | 540 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 93.7 | 49.8655 |
| HP26-03 | TF-210 | Low limit | 8 | CH01 | 1 | Geometric centre | 7.2 | 22.4 | 480 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 89.5 | 14.0802 |
| HP26-03 | TF-210 | Low limit | 8 | CH02 | 4 | Geometric centre | 7.4 | 22.4 | 480 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 89.9 | 16.1579 |
| HP26-03 | TF-210 | Low limit | 8 | CH03 | 9 | Geometric centre | 7.3 | 22.4 | 480 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 89.3 | 13.7532 |
| HP26-03 | TF-210 | Low limit | 8 | CH04 | 12 | Geometric centre | 7.3 | 22.4 | 480 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 88.2 | 10.6481 |
| HP26-04 | TF-210 | Low limit | 8 | CH01 | 1 | Geometric centre | 7.3 | 22.7 | 480 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 89.5 | 14.383 |
| HP26-04 | TF-210 | Low limit | 8 | CH02 | 4 | Geometric centre | 7.3 | 22.7 | 480 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 90.2 | 16.4944 |
| HP26-04 | TF-210 | Low limit | 8 | CH03 | 9 | Geometric centre | 7 | 22.7 | 480 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 89.6 | 14.3504 |
| HP26-04 | TF-210 | Low limit | 8 | CH04 | 12 | Geometric centre | 7.3 | 22.7 | 480 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 88.1 | 10.3787 |
| HP26-05 | TF-214 | Set point | 8.5 | CH01 | 1 | Geometric centre | 6.3 | 22 | 510 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 97.6 | 58.3093 |
| HP26-05 | TF-214 | Set point | 8.5 | CH02 | 4 | Geometric centre | 6.4 | 22 | 510 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | n/a | n/a |
| HP26-05 | TF-214 | Set point | 8.5 | CH03 | 9 | Geometric centre | 6.2 | 22 | 510 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 97.6 | 57.8981 |
| HP26-05 | TF-214 | Set point | 8.5 | CH04 | 12 | Geometric centre | 6.2 | 22 | 510 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 96.2 | 43.7934 |
| HP26-06 | TF-214 | Set point | 8.5 | CH01 | 1 | Geometric centre | 6.3 | 22.2 | 510 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 97.8 | 60.7215 |
| HP26-06 | TF-214 | Set point | 8.5 | CH02 | 4 | Geometric centre | 6.3 | 22.2 | 510 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 97.9 | 64.1914 |
| HP26-06 | TF-214 | Set point | 8.5 | CH03 | 9 | Geometric centre | 6.3 | 22.2 | 510 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 97.5 | 57.5959 |
| HP26-06 | TF-214 | Set point | 8.5 | CH04 | 12 | Geometric centre | 6.4 | 22.2 | 510 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 96.3 | 45.2469 |
| HP26-07 | TF-214 | Low limit | 7.5 | CH01 | 1 | Geometric centre | 6.3 | 21.5 | 450 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 92.5 | 14.58 |
| HP26-07 | TF-214 | Low limit | 7.5 | CH02 | 4 | Geometric centre | 6.4 | 21.5 | 450 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 93 | 15.8388 |
| HP26-07 | TF-214 | Low limit | 7.5 | CH03 | 9 | Geometric centre | 6.2 | 21.5 | 450 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 92.3 | 13.8983 |
| HP26-07 | TF-214 | Low limit | 7.5 | CH04 | 12 | Geometric centre | 6.3 | 21.5 | 450 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 91.2 | 10.9312 |
| HP26-08 | TF-214 | Low limit | 7.5 | CH01 | 1 | Geometric centre | 6.2 | 22.1 | 450 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 92.6 | 14.9825 |
| HP26-08 | TF-214 | Low limit | 7.5 | CH02 | 4 | Geometric centre | 6.3 | 22.1 | 450 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 93 | 15.7752 |
| HP26-08 | TF-214 | Low limit | 7.5 | CH03 | 9 | Geometric centre | 6.2 | 22.1 | 450 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 92.4 | 14.2354 |
| HP26-08 | TF-214 | Low limit | 7.5 | CH04 | 12 | Geometric centre | 6.3 | 22.1 | 450 | 1.1025 | 10.4153 | 1.9987 | 10.8106 | 91.1 | 10.667 |
| HP26-09 | TF-221 | Set point | 11.5 | CH01 | 1 | Geometric centre | 9.1 | 22 | 690 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 92.1 | 67.524 |
| HP26-09 | TF-221 | Set point | 11.5 | CH02 | 4 | Geometric centre | 9.2 | 22 | 690 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 92.3 | 73.2537 |
| HP26-09 | TF-221 | Set point | 11.5 | CH03 | 9 | Geometric centre | 9 | 22 | 690 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 91.7 | 61.9819 |
| HP26-09 | TF-221 | Set point | 11.5 | CH04 | 12 | Geometric centre | 9.1 | 22 | 690 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 90.5 | 47.7919 |
| HP26-10 | TF-221 | Set point | 11.5 | CH01 | 1 | Geometric centre | 9.1 | 22.3 | 690 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 91.8 | 64.1317 |
| HP26-10 | TF-221 | Set point | 11.5 | CH02 | 4 | Geometric centre | 8.9 | 22.3 | 690 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 92.1 | 70.2671 |
| HP26-10 | TF-221 | Set point | 11.5 | CH03 | 9 | Geometric centre | 9 | 22.3 | 690 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 91.9 | 64.3493 |
| HP26-10 | TF-221 | Set point | 11.5 | CH04 | 12 | Geometric centre | 9.1 | 22.3 | 690 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 90.8 | 48.9466 |
| HP26-11 | TF-221 | Low limit | 10.5 | CH01 | 1 | Geometric centre | 9 | 21.4 | 630 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 86.8 | 14.7461 |
| HP26-11 | TF-221 | Low limit | 10.5 | CH02 | 4 | Geometric centre | 8.8 | 21.4 | 630 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 87.1 | 15.9463 |
| HP26-11 | TF-221 | Low limit | 10.5 | CH03 | 9 | Geometric centre | 8.9 | 21.4 | 630 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 86.5 | 13.492 |
| HP26-11 | TF-221 | Low limit | 10.5 | CH04 | 12 | Geometric centre | 9.2 | 21.4 | 630 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 85.4 | 10.2656 |
| HP26-12 | TF-221 | Low limit | 10.5 | CH01 | 1 | Geometric centre | 8.9 | 22.3 | 630 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 87 | 15.2671 |
| HP26-12 | TF-221 | Low limit | 10.5 | CH02 | 4 | Geometric centre | 8.9 | 22.3 | 630 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 87.4 | 16.7411 |
| HP26-12 | TF-221 | Low limit | 10.5 | CH03 | 9 | Geometric centre | 8.9 | 22.3 | 630 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 86.7 | 14.5503 |
| HP26-12 | TF-221 | Low limit | 10.5 | CH04 | 12 | Geometric centre | 9.1 | 22.3 | 630 | 0.4212 | 8.8125 | 0.9767 | 9.2941 | 85.6 | 11.2901 |
| HP26-13 | TF-226 | Set point | 9.5 | CH01 | 1 | Filling, centre | 6.9 | 21.6 | 570 | 2.3027 | 15.508 | 2.652 | 12.0253 | 96.9 | 10.0032 |
| HP26-13 | TF-226 | Set point | 9.5 | CH02 | 4 | Filling, centre | 7 | 21.6 | 570 | 2.3027 | 15.508 | 2.652 | 12.0253 | 97.1 | 10.3565 |
| HP26-13 | TF-226 | Set point | 9.5 | CH03 | 9 | Filling, centre | 6.9 | 21.6 | 570 | 2.3027 | 15.508 | 2.652 | 12.0253 | 96.7 | 9.6233 |
| HP26-13 | TF-226 | Set point | 9.5 | CH04 | 12 | Filling, centre | 7.1 | 21.6 | 570 | 2.3027 | 15.508 | 2.652 | 12.0253 | 95.3 | 7.9158 |
| HP26-13 | TF-226 | Set point | 9.5 | CH05 | 4 | Dough layer | 2.5 | 21.6 | 570 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 99.4 | 340.12 |
| HP26-13 | TF-226 | Set point | 9.5 | CH06 | 12 | Dough layer | 2.5 | 21.6 | 570 | 0.6227 | 9.5313 | 1.3475 | 9.9006 | 97.6 | 214.912 |
| HP26-14 | TF-226 | Set point | 9.5 | CH01 | 1 | Filling, centre | 6.9 | 21.5 | 570 | 2.3027 | 15.508 | 2.652 | 12.0253 | 96.9 | 10.0432 |
| HP26-14 | TF-226 | Set point | 9.5 | CH02 | 4 | Filling, centre | 7 | 21.5 | 570 | 2.3027 | 15.508 | 2.652 | 12.0253 | 97.2 | 10.3743 |

… (79 more rows and more columns in the original file)

**Sheet: TF226\_bake**

| TF-226: calculated Salmonella kill in the filling, lane 12, against bake time |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All rows are the lane 12 filling-centre channel. Kill inside the oven only. |   |   |   |   |   |   |   |   |   |   |   |
| Trial | Zones | Bake (min) | Entry (°C) | Zones above old low alarm, mean (°C) | Alpha | Beta | Corrected T at exit (°C) | As logged, aw 0.46 | As logged, aw 0.42 | Edge of today's limits: 18 °C entry, zones at -6, aw 0.42 | Note |
| HP26-15 | Low limit | 10 | 22.2 | 1 | -5.183 | 1.0443 | 92.1437 | 6.6931 | 6.0432 | 5.028 | June pass used for the study prediction |
| HP26-16 | Low limit | 10 | 22.2 | 0 | n/a | n/a | n/a | n/a | n/a | n/a | Lane 12 tip off centre. Not used |
| HP26-17 | Low limit | 9.25 | 22.2 | 0.6667 | -5.2497 | 1.0473 | 91.4147 | 4.853 | 4.3818 | 3.7227 |   |
| HP26-18 | Low limit | 9.25 | 22.3 | 0.3333 | -5.4513 | 1.0516 | 91.4035 | 4.77 | 4.3068 | 3.7542 |   |
| HP26-19 | Low limit | 8.5 | 22.5 | 0 | -5.7898 | 1.0573 | 89.7924 | 3.1446 | 2.8392 | 2.4947 | Today's low limit for bake time |
| HP26-20 | Low limit | 8.5 | 22.3 | 0 | -5.5184 | 1.0546 | 89.7154 | 3.111 | 2.8089 | 2.4816 | Today's low limit for bake time |
| HP26-21 | Low limit | 7 | 22.2 | -0.3333 | -5.45 | 1.0563 | 84.8642 | 1.0281 | 0.9283 | 0.8085 |   |
| HP26-22 | Low limit | 7 | 21.8 | 0.3333 | -4.7807 | 1.045 | 84.5657 | 1.0119 | 0.9136 | 0.7674 |   |
| HP26-13 | Set point | 9.5 | 21.6 | 6 |   |   |   | 7.9158 | 7.1472 |   | Today's target, zones at set point: ordinary production |
| HP26-14 | Set point | 9.5 | 21.5 | 6 |   |   |   | 8.1362 | 7.3461 |   | Today's target, zones at set point: ordinary production |
| Reading: today's 8.5 min limit does not give 5.0 log in the filling. Ordinary production at 9.5 min and set point does. It is the limit that fails, not the everyday bake. |   |   |   |   |   |   |   |   |   |   |   |
| Could tighter temperature replace longer time? 9.25 min with zones at -5 °C and 20 °C entry, aw 0.42: |   |   |   |   |   |   |   |   |   |   |   |
| HP26-17 |   |   |   |   | -2.8849 | 1.0309 |   |   |   | 4.2683 |   |
| HP26-18 |   |   |   |   | -3.0828 | 1.0351 |   |   |   | 4.3028 |   |
| No. Burners cycle ±4 °C, so -5 is the highest low alarm they can hold, and 9.25 min still falls short of 5.0. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: TF226\_design**

| TF-226: predicted kill in the study and at the new limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Starts from HP26-15 CH04, the only sound lane 12 trace at 10.0 min (HP26-16 lane 12 had its tip 3.9 mm below the top face, so it is not used). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The trace is corrected for entry temperature and zone temperature (method on Inputs), then integrated. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario |   | June trace as logged |   |   | Study, low estimate |   |   | Study, June-average estimate |   |   | New running limits, edge |   |   |
| Entry (°C) |   | 22.2 |   |   | 19.5 |   |   | 19.5 |   |   | 20 |   |   |
| Zones above old low alarm (°C) |   | 1 |   |   | 0.25 |   |   | 1 |   |   | 1 |   |   |
| D80 Salmonella (min) |   | 2.3027 |   |   | 2.62 |   |   | 2.62 |   |   | 2.5504 |   |   |
| D80 E. faecium (min) |   | 2.652 |   |   | 3.02 |   |   | 3.02 |   |   | 2.9421 |   |   |
| Alpha |   | 0 |   |   | -3.3132 |   |   | -3.4607 |   |   | -2.8198 |   |   |
| Beta |   | 1 |   |   | 1.0276 |   |   | 1.0343 |   |   | 1.0279 |   |   |
| Time read at (s) |   | 600 |   |   | 612 |   |   | 612 |   |   | 621 |   |   |
| Salmonella kill (log10) |   | 6.6931 |   |   | 5.6867 |   |   | 6.0771 |   |   | 6.7454 |   |   |
| E. faecium kill (log10) |   | 8.7207 |   |   | 7.2865 |   |   | 7.9455 |   |   | 8.9353 |   |   |
| Salm. / E. fae. |   | 0.7675 |   |   | 0.7805 |   |   | 0.7648 |   |   | 0.7549 |   |   |
| Low estimate: takes the zone readings of HP26-15 (+1.0 °C above the old alarm) at face value and corrects down to the June average of +0.25 °C. June-average estimate: treats the 1 °C differences between readings as noise. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The trace left the oven at 600 s. Later points were logged in air at the exit; the centre was still rising, so they stand in for the same seconds inside the oven. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time (s) | HP26-15 CH04 (°C) | T (°C) | Salm. (log10) | E. fae. (log10) | T (°C) | Salm. (log10) | E. fae. (log10) | T (°C) | Salm. (log10) | E. fae. (log10) | T (°C) | Salm. (log10) | E. fae. (log10) |
| 0 | 22.1 | 22.1 | 0 | 0 | 19.3972 | 0 | 0 | 19.3966 | 0 | 0 | 19.8972 | 0 | 0 |
| 5 | 22.1 | 22.1 | 0 | 0 | 19.3972 | 0 | 0 | 19.3966 | 0 | 0 | 19.8972 | 0 | 0 |
| 10 | 22.2 | 22.2 | 0 | 0 | 19.5 | 0 | 0 | 19.5 | 0 | 0 | 20 | 0 | 0 |
| 15 | 22.3 | 22.3 | 0 | 0 | 19.6028 | 0 | 0 | 19.6034 | 0 | 0 | 20.1028 | 0 | 0 |
| 20 | 22.1 | 22.1 | 0 | 0 | 19.3972 | 0 | 0 | 19.3966 | 0 | 0 | 19.8972 | 0 | 0 |
| 25 | 22.3 | 22.3 | 0 | 0 | 19.6028 | 0 | 0 | 19.6034 | 0 | 0 | 20.1028 | 0 | 0 |
| 30 | 22.3 | 22.3 | 0 | 0 | 19.6028 | 0 | 0 | 19.6034 | 0 | 0 | 20.1028 | 0 | 0 |
| 35 | 22.5 | 22.5 | 0 | 0 | 19.8083 | 0 | 0 | 19.8103 | 0 | 0 | 20.3084 | 0 | 0 |
| 40 | 22.6 | 22.6 | 0.0001 | 0 | 19.911 | 0 | 0 | 19.9137 | 0 | 0 | 20.4112 | 0 | 0 |
| 45 | 22.9 | 22.9 | 0.0001 | 0 | 20.2193 | 0 | 0 | 20.224 | 0 | 0 | 20.7195 | 0 | 0 |
| 50 | 23.3 | 23.3 | 0.0001 | 0 | 20.6304 | 0 | 0 | 20.6377 | 0 | 0 | 21.1307 | 0 | 0 |
| 55 | 23.9 | 23.9 | 0.0001 | 0 | 21.247 | 0 | 0 | 21.2582 | 0 | 0 | 21.7475 | 0.0001 | 0 |
| 60 | 24.3 | 24.3 | 0.0001 | 0 | 21.658 | 0.0001 | 0 | 21.672 | 0.0001 | 0 | 22.1586 | 0.0001 | 0 |
| 65 | 25 | 25 | 0.0001 | 0 | 22.3773 | 0.0001 | 0 | 22.3959 | 0.0001 | 0 | 22.8782 | 0.0001 | 0 |
| 70 | 25.7 | 25.7 | 0.0001 | 0 | 23.0967 | 0.0001 | 0 | 23.1199 | 0.0001 | 0 | 23.5977 | 0.0001 | 0 |
| 75 | 26.5 | 26.5 | 0.0001 | 0 | 23.9188 | 0.0001 | 0 | 23.9473 | 0.0001 | 0 | 24.4201 | 0.0001 | 0 |
| 80 | 27.2 | 27.2 | 0.0001 | 0 | 24.6381 | 0.0001 | 0 | 24.6713 | 0.0001 | 0 | 25.1396 | 0.0001 | 0 |
| 85 | 28.2 | 28.2 | 0.0001 | 0 | 25.6657 | 0.0001 | 0 | 25.7056 | 0.0001 | 0 | 26.1675 | 0.0001 | 0 |
| 90 | 29 | 29 | 0.0002 | 0 | 26.4878 | 0.0001 | 0 | 26.533 | 0.0001 | 0 | 26.9898 | 0.0001 | 0 |
| 95 | 30.1 | 30.1 | 0.0002 | 0 | 27.6182 | 0.0001 | 0 | 27.6707 | 0.0001 | 0 | 28.1206 | 0.0001 | 0 |
| 100 | 31.2 | 31.2 | 0.0002 | 0 | 28.7486 | 0.0001 | 0 | 28.8084 | 0.0001 | 0 | 29.2513 | 0.0001 | 0 |
| 105 | 32.1 | 32.1 | 0.0002 | 0 | 29.6734 | 0.0001 | 0 | 29.7392 | 0.0001 | 0 | 30.1764 | 0.0002 | 0 |
| 110 | 33.3 | 33.3 | 0.0003 | 0 | 30.9066 | 0.0002 | 0 | 30.9803 | 0.0002 | 0 | 31.4099 | 0.0002 | 0 |
| 115 | 34.3 | 34.3 | 0.0003 | 0 | 31.9342 | 0.0002 | 0 | 32.0146 | 0.0002 | 0 | 32.4378 | 0.0002 | 0 |
| 120 | 35.4 | 35.4 | 0.0004 | 0 | 33.0646 | 0.0002 | 0 | 33.1523 | 0.0002 | 0 | 33.5685 | 0.0002 | 0 |
| 125 | 36.6 | 36.6 | 0.0004 | 0 | 34.2977 | 0.0002 | 0 | 34.3934 | 0.0002 | 0 | 34.802 | 0.0003 | 0 |
| 130 | 37.7 | 37.7 | 0.0005 | 0.0001 | 35.4281 | 0.0003 | 0 | 35.5311 | 0.0003 | 0 | 35.9327 | 0.0003 | 0 |
| 135 | 38.9 | 38.9 | 0.0005 | 0.0001 | 36.6613 | 0.0003 | 0 | 36.7722 | 0.0003 | 0 | 37.1662 | 0.0004 | 0 |
| 140 | 40 | 40 | 0.0006 | 0.0001 | 37.7916 | 0.0004 | 0 | 37.9099 | 0.0004 | 0 | 38.297 | 0.0004 | 0 |
| 145 | 41.1 | 41.1 | 0.0007 | 0.0001 | 38.922 | 0.0005 | 0.0001 | 39.0476 | 0.0005 | 0.0001 | 39.4277 | 0.0005 | 0.0001 |
| 150 | 42.3 | 42.3 | 0.0009 | 0.0001 | 40.1552 | 0.0005 | 0.0001 | 40.2887 | 0.0005 | 0.0001 | 40.6612 | 0.0006 | 0.0001 |
| 155 | 43.5 | 43.5 | 0.001 | 0.0001 | 41.3883 | 0.0006 | 0.0001 | 41.5298 | 0.0006 | 0.0001 | 41.8947 | 0.0007 | 0.0001 |
| 160 | 44.6 | 44.6 | 0.0012 | 0.0002 | 42.5187 | 0.0007 | 0.0001 | 42.6675 | 0.0008 | 0.0001 | 43.0254 | 0.0008 | 0.0001 |
| 165 | 45.7 | 45.7 | 0.0014 | 0.0002 | 43.6491 | 0.0009 | 0.0001 | 43.8052 | 0.0009 | 0.0001 | 44.1561 | 0.001 | 0.0001 |
| 170 | 46.8 | 46.8 | 0.0016 | 0.0003 | 44.7794 | 0.001 | 0.0002 | 44.9429 | 0.001 | 0.0002 | 45.2868 | 0.0011 | 0.0002 |
| 175 | 47.9 | 47.9 | 0.0019 | 0.0003 | 45.9098 | 0.0012 | 0.0002 | 46.0806 | 0.0012 | 0.0002 | 46.4175 | 0.0013 | 0.0002 |
| 180 | 49 | 49 | 0.0022 | 0.0004 | 47.0402 | 0.0014 | 0.0002 | 47.2183 | 0.0015 | 0.0002 | 47.5482 | 0.0016 | 0.0003 |
| 185 | 50 | 50 | 0.0026 | 0.0005 | 48.0678 | 0.0017 | 0.0003 | 48.2525 | 0.0017 | 0.0003 | 48.5761 | 0.0019 | 0.0003 |
| 190 | 51 | 51 | 0.0031 | 0.0006 | 49.0955 | 0.002 | 0.0004 | 49.2868 | 0.002 | 0.0004 | 49.6041 | 0.0022 | 0.0004 |
| 195 | 52.1 | 52.1 | 0.0036 | 0.0007 | 50.2258 | 0.0023 | 0.0004 | 50.4245 | 0.0024 | 0.0005 | 50.7348 | 0.0026 | 0.0005 |
| 200 | 53.1 | 53.1 | 0.0042 | 0.0009 | 51.2535 | 0.0028 | 0.0005 | 51.4588 | 0.0028 | 0.0006 | 51.7627 | 0.0031 | 0.0006 |
| 205 | 54.1 | 54.1 | 0.005 | 0.0011 | 52.2811 | 0.0032 | 0.0007 | 52.493 | 0.0033 | 0.0007 | 52.7906 | 0.0036 | 0.0008 |
| 210 | 55 | 55 | 0.0058 | 0.0013 | 53.2059 | 0.0038 | 0.0008 | 53.4239 | 0.0039 | 0.0008 | 53.7157 | 0.0042 | 0.0009 |

… (126 more rows in the original file)

**Sheet: Items**

| All six items compared at the edge of their limits, coldest lane |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each low-limit trace for lane 12 is corrected to the coldest permitted entry and to the zone low alarm, then integrated with D raised for the driest permitted dough or filling. Salmonella, inside the oven only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Trial | Low limit used (min) | Read at (s) | Entry logged (°C) | Entry limit (°C) | Zones above low alarm (°C) | aw below normal | D80 Salm. | D at driest aw | z | Alpha | Beta | T at exit, corrected (°C) | Kill as logged (log10) | Kill at edge of limits (log10) |
| TF-210 | HP26-03 | 8 | 480 | 22.4 | 18 | 0.6667 | 0.02 | 0.6227 | 0.685 | 9.5313 | -5.5189 | 1.0499 | 87.0867 | 10.6481 | 7.1161 |
| TF-210 | HP26-04 | 8 | 480 | 22.7 | 18 | 0.3333 | 0.02 | 0.6227 | 0.685 | 9.5313 | -5.9939 | 1.057 | 87.1277 | 10.3787 | 7.1371 |
| TF-214 | HP26-07 | 7.5 | 450 | 21.5 | 18 | 0.3333 | 0.02 | 1.1025 | 1.2128 | 10.4153 | -4.3825 | 1.041 | 90.5608 | 10.9312 | 8.3722 |
| TF-214 | HP26-08 | 7.5 | 450 | 22.1 | 18 | 0.6667 | 0.02 | 1.1025 | 1.2128 | 10.4153 | -5.1157 | 1.046 | 90.1711 | 10.667 | 7.6316 |
| TF-221 | HP26-11 | 10.5 | 630 | 21.4 | 18 | 0.3333 | 0.02 | 0.4212 | 0.4634 | 8.8125 | -4.2504 | 1.0397 | 84.5431 | 10.2656 | 7.2185 |
| TF-221 | HP26-12 | 10.5 | 630 | 22.3 | 18 | -0.3333 | 0.02 | 0.4212 | 0.4634 | 8.8125 | -5.5856 | 1.0576 | 84.9492 | 11.2901 | 8.2776 |
| TF-231 | HP26-25 | 9.5 | 570 | 22.1 | 18 | -0.6667 | 0.03 | 1.0509 | 1.2125 | 10.9528 | -5.3812 | 1.058 | 88.7783 | 8.1231 | 6.4377 |
| TF-231 | HP26-26 | 9.5 | 570 | 22.4 | 18 | -0.6667 | 0.03 | 1.0509 | 1.2125 | 10.9528 | -5.789 | 1.062 | 88.7298 | 8.2579 | 6.4651 |
| TF-231 | HP26-25 | 10 | 600 | 22.1 | 18 | -0.6667 | 0.03 | 1.0509 | 1.2125 | 10.9528 | -5.3812 | 1.058 | 90.0479 | 11.727 | 9.4425 |
| TF-231 | HP26-26 | 10 | 600 | 22.4 | 18 | -0.6667 | 0.03 | 1.0509 | 1.2125 | 10.9528 | -5.789 | 1.062 | 90.1104 | 11.9452 | 9.5144 |
| Lowest of two passes |   |   | Salmonella kill (log10) | No credit for rates above tested T | Highest T tested (°C) | Above TF-226 as studied by |   |   |   |   |   |   |   |   |   |
| TF-226 as studied (low estimate) |   |   | 5.6867 |   |   | 0 |   |   |   |   |   |   |   |   |   |
| TF-226 at its new limits |   |   | 6.7454 |   |   | 1.0587 |   |   |   |   |   |   |   |   |   |
| TF-210 and TF-238 |   |   | 7.1161 | 6.2973 | 85 | 1.4294 |   |   |   |   |   |   |   |   |   |
| TF-214 |   |   | 7.6316 | 4.7345 | 85 | 1.9449 |   |   |   |   |   |   |   |   |   |
| TF-221 |   |   | 7.2185 | 7.2185 | 85 | 1.5318 |   |   |   |   |   |   |   |   |   |
| TF-231 at today's limit |   |   | 6.4377 | 6.4377 | 90 | 0.7509 |   |   |   |   |   |   |   |   |   |
| TF-231 at the new limit |   |   | 9.4425 | 9.4397 | 90 | 3.7558 |   |   |   |   |   |   |   |   |   |
| TF-214 is the one item whose 5.0 depends on D-values above the highest temperature tested (85 °C; its centre reaches about 91 °C). One more D-value at 90 °C is on the order list for that reason. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TF-231 at today's 9.5 min limit comes out close to TF-226 at its new limits. Moving its low limit to 10.0 min, half a minute under an unchanged target, takes that doubt away. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The low-aw correction for every item here is borrowed from the peanut butter filling (Inputs). No resistance data exist for these materials below their normal aw. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Pilot**

| July 2026 pilot re-read |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| What 5.4 log becomes when the start count and the medium are put right, and the run-to-run spread used for sample size. |   |   |   |   |   |   |   |   |   |
| Run | Date | Sample | Lane | Row | Survivors, KF (log10 CFU/g) | Reduction as reported | From 5.4 log to what was measured | log10 | Where it comes from |
| P1 | 2026-07-14 | P1-01 | 5 | 1 | 2.46 | 5.94 | Mean reduction as reported | 5.4253 | 8.40 target less KF count |
| P1 | 2026-07-14 | P1-02 | 8 | 1 | 2.32 | 6.08 | Start count: travelled controls, TSAYE | 7.9325 | Not the 8.40 target |
| P1 | 2026-07-14 | P1-03 | 5 | 2 | 2.75 | 5.65 | KF misses this much that TSAYE recovers | 0.485 | Eight split samples. Heat-injured cells do not grow on KF |
| P1 | 2026-07-14 | P1-04 | 8 | 2 | 2.45 | 5.95 | Reduction of E. faecium, put right | 4.4728 | Applies the split-sample difference to all 32 bars |
| P1 | 2026-07-14 | P1-05 | 5 | 3 | 2.09 | 6.31 | E. faecium kill calculated to oven exit, lanes 4 and 9 | 1.6871 | June 7.0 min passes, D at aw 0.53. Lanes 5 and 8 were not logged |
| P1 | 2026-07-14 | P1-06 | 8 | 3 | 2.59 | 5.81 | Difference: kill after the oven, or a weaker culture | 2.7857 | Whole bars went to slurry 20 s after exit with a centre near 87 °C. Broth culture, not equilibrated |
| P1 | 2026-07-14 | P1-07 | 5 | 4 | 3.11 | 5.29 |   |   |   |
| P1 | 2026-07-14 | P1-08 | 8 | 4 | 2.92 | 5.48 |   |   |   |
| P2 | 2026-07-14 | P2-01 | 5 | 1 | 3.19 | 5.21 | Spread between and within runs | Mean survivors | SD within run |
| P2 | 2026-07-14 | P2-02 | 8 | 1 | 2.88 | 5.52 | P1 | 2.5863 | 0.3304 |
| P2 | 2026-07-14 | P2-03 | 5 | 2 | 3.24 | 5.16 | P2 | 3.0925 | 0.4092 |
| P2 | 2026-07-14 | P2-04 | 8 | 2 | 3.61 | 4.79 | P3 | 3.4075 | 0.4097 |
| P2 | 2026-07-14 | P2-05 | 5 | 3 | 2.29 | 6.11 | P4 | 2.8125 | 0.3609 |
| P2 | 2026-07-14 | P2-06 | 8 | 3 | 3.46 | 4.94 | SD of run means (used for sample size) | 0.3552 | Four passes, three lots. P1 and P2 shared a lot |
| P2 | 2026-07-14 | P2-07 | 5 | 4 | 2.89 | 5.51 | Pooled SD between bars in a run | 0.379 |   |
| P2 | 2026-07-14 | P2-08 | 8 | 4 | 3.18 | 5.22 | SD between runs after removing bar-to-bar spread | 0.3289 | Most of the spread is between runs, so the run is the replicate |
| P3 | 2026-07-15 | P3-01 | 5 | 1 | 3 | 5.4 |   |   |   |
| P3 | 2026-07-15 | P3-02 | 8 | 1 | 3.13 | 5.27 |   |   |   |
| P3 | 2026-07-15 | P3-03 | 5 | 2 | 3.53 | 4.87 | Other reasons the pilot cannot set a limit: bars in lanes 5 and 8, not lane 12; filling at aw 0.53 when baked |   |   |
| P3 | 2026-07-15 | P3-04 | 8 | 2 | 3.88 | 4.52 | (D of E. faecium 1.86 min against 2.94 at 0.42); no logger in the runs; result in E. faecium, not Salmonella. |   |   |
| P3 | 2026-07-15 | P3-05 | 5 | 3 | 3.23 | 5.17 |   |   |   |
| P3 | 2026-07-15 | P3-06 | 8 | 3 | 4.06 | 4.34 |   |   |   |
| P3 | 2026-07-15 | P3-07 | 5 | 4 | 2.93 | 5.47 |   |   |   |
| P3 | 2026-07-15 | P3-08 | 8 | 4 | 3.5 | 4.9 |   |   |   |
| P4 | 2026-07-16 | P4-01 | 5 | 1 | 3.46 | 4.94 |   |   |   |
| P4 | 2026-07-16 | P4-02 | 8 | 1 | 3.01 | 5.39 |   |   |   |
| P4 | 2026-07-16 | P4-03 | 5 | 2 | 2.55 | 5.85 |   |   |   |
| P4 | 2026-07-16 | P4-04 | 8 | 2 | 2.45 | 5.95 |   |   |   |
| P4 | 2026-07-16 | P4-05 | 5 | 3 | 2.71 | 5.69 |   |   |   |
| P4 | 2026-07-16 | P4-06 | 8 | 3 | 3.08 | 5.32 |   |   |   |
| P4 | 2026-07-16 | P4-07 | 5 | 4 | 2.4 | 6 |   |   |   |
| P4 | 2026-07-16 | P4-08 | 8 | 4 | 2.84 | 5.56 |   |   |   |
| Unbaked controls that travelled (TSAYE) |   |   |   |   |   |   |   |   |   |
| P1 |   |   |   |   | 7.95 |   |   |   |   |
| P1 |   |   |   |   | 8.05 |   |   |   |   |
| P1 |   |   |   |   | 7.85 |   |   |   |   |
| P2 |   |   |   |   | 7.93 |   |   |   |   |
| P2 |   |   |   |   | 7.93 |   |   |   |   |
| P2 |   |   |   |   | 7.94 |   |   |   |   |
| P3 |   |   |   |   | 7.94 |   |   |   |   |
| P3 |   |   |   |   | 8.05 |   |   |   |   |
| P3 |   |   |   |   | 7.78 |   |   |   |   |
| P4 |   |   |   |   | 7.95 |   |   |   |   |
| P4 |   |   |   |   | 7.89 |   |   |   |   |
| P4 |   |   |   |   | 7.93 |   |   |   |   |
| Same bag on two media: KF, TSAYE |   |   |   |   |   |   |   |   |   |
| P1-02 |   |   |   |   | 2.32 | 2.68 |   |   |   |
| P1-06 |   |   |   |   | 2.59 | 3.23 |   |   |   |
| P2-02 |   |   |   |   | 2.88 | 3.07 |   |   |   |
| P2-06 |   |   |   |   | 3.46 | 4.08 |   |   |   |
| P3-02 |   |   |   |   | 3.13 | 3.65 |   |   |   |
| P3-06 |   |   |   |   | 4.06 | 4.65 |   |   |   |
| P4-02 |   |   |   |   | 3.01 | 3.48 |   |   |   |
| P4-06 |   |   |   |   | 3.08 | 3.57 |   |   |   |

**Sheet: Count\_range**

| Can the count show the pass number? Inoculum and method against the range needed |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Log10 CFU/g of filling. The largest reduction a method can show is the start count less its detection limit. |   |   |   |   |   |   |   |
| Inoculum | After mixing, low | After mixing, high | Fall while held, worst | Loss in transit | Start count, worst | Start count, best | Decision |
| I-1 Broth, in peptone | not stated | 8.5 | 0 | 0.1 | 7.9325 | 8.5 | Rejected. The water in it took the filling from aw 0.46 to 0.53 in July |
| I-2 Lawn, in oil | 8.1 | 8.4 | 0.3 | 0.1 | 7.7 | 8.2 | CHOSEN. Adds no water. Same preparation as the laboratory used for the D-values |
| I-3 Lawn, on talc | 7 | 7.5 | 0.3 | 0.1 | 6.6 | 7.2 | Rejected. Starts too low |
| Counting method | Detection limit (CFU/g) | log10 | Most per day | Most per run at 3 runs | Largest reduction, I-2 worst | Largest reduction, I-3 worst | Decision |
| E-1 KF agar | 100 | 2 | 60 | 20 | 5.7 | 4.6 | Rejected. Misses injured cells, and runs out of range |
| E-2 TSAYE, 0.1 mL | 100 | 2 | 60 | 20 | 5.7 | 4.6 | Unbaked controls and blanks only |
| E-3 TSAYE, 1 mL | 10 | 1 | 60 | 20 | 6.7 | 5.6 | Rejected. Runs out at about the pass number |
| E-4 TSAYE, 10 mL | 1 | 0 | 40 | 13 | 7.7 | 6.6 | CHOSEN for baked bars. Same medium as the D-values |
| E-5 MPN | 0.3 | -0.5229 | 18 | 6 | 8.2229 | 7.1229 | Rejected. Six per run at most; standard asks nine. Interval is a fifth to four times the value |
| Reduction the count must be able to show | 6.8922 | Pass number plus the expected margin for six runs |   |   |   |   |   |
| Portion |   |   |   |   |   |   |   |
| Filling in one bar at target, g | 13.5 | 45 g bar, 30 % filling |   |   |   |   |   |
| Filling in the lightest permitted bar, g | 12.32 | 44 g, 28 % |   |   |   |   |   |
| Smallest portion the laboratory accepts, g | 10 | One bar gives one 10 g portion. A 25 g portion would need two bars and take longer to cool |   |   |   |   |   |
| Temperature just after 10 g of filling at 93 °C meets 90 mL at 2 °C | 6.5936 | Heat capacity of filling taken as 2.0 J/g °C |   |   |   |   |   |

**Sheet: Pass\_number**

| Pass number, number of runs, and the calculation of the result |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 1  Converting E. faecium to Salmonella |   |   |   |   |   |   |   |   |
| Salmonella kill in the study, low estimate | 5.6867 |   |   |   |   |   |   |   |
| E. faecium kill in the study, low estimate | 7.2865 |   |   |   |   |   |   |   |
| Conversion K = Salmonella kill / E. faecium kill | 0.7805 | Same trace, each organism with its own D and z |   |   |   |   |   |   |
| Temperature at which most of the kill happens (°C) | 88.3294 | Average over the bake weighted by lethal rate |   |   |   |   |   |   |
| Standard error of log10 K from the D-value fits | 0.0068 |   |   |   |   |   |   |   |
| K, lower 95 % bound | 0.7586 |   |   |   |   |   |   |   |
| Required Salmonella reduction (log10) | 5 |   |   |   |   |   |   |   |
| Same thing in E. faecium = required / K lower bound | 6.5909 |   |   |   |   |   |   |   |
| PASS NUMBER: lower 95 % bound on mean E. faecium reduction must reach | 6.6 | Can rise with the October resistance data or a hotter trace. Does not fall below this |   |   |   |   |   |   |
| 2  Number of runs |   |   |   |   |   |   |   |   |
| SD of run means, E. faecium (July pilot) | 0.3552 |   |   |   |   |   |   |   |
| Runs | 6 |   |   |   |   |   |   |   |
| Expected mean E. faecium reduction, low estimate | 7.2865 |   |   |   |   |   |   |   |
| One-sided 95 % t value | 2.015 |   |   |   |   |   |   |   |
| Margin below the mean = t x SD / root n | 0.2922 |   |   |   |   |   |   |   |
| Expected lower bound, E. faecium, low estimate | 6.9943 |   |   |   |   |   |   |   |
| Expected lower bound, June-average estimate | 7.4078 | Capped at what the count can show from the worst start count |   |   |   |   |   |   |
| Chance of passing, low estimate | 0.8314 | Normal approximation. Before the logger passes |   |   |   |   |   |   |
| Chance of passing, June-average estimate | 0.9754 | Whole-filling samples should read higher than the centre, which is not counted here |   |   |   |   |   |   |
| Largest SD of run means that still passes, low estimate | 0.8345 |   |   |   |   |   |   |   |
| Runs | 3 | 4 | 5 | 6 |   |   |   |   |
| Margin (log10 E. faecium) | 0.5987 | 0.4179 | 0.3386 | 0.2922 |   |   |   |   |
| Expected lower bound, low estimate | 6.6877 | 6.8686 | 6.9479 | 6.9943 |   |   |   |   |
| 3  Result. Uses the counts on Samples when they are entered; until then shows planning values |   |   |   |   |   |   |   |   |
| Run | Start count, mean log10 | Baked bars, mean log10 | Bars counted | E. faecium reduction | K lower bound for the run | Salmonella reduction | Calculated centre kill, Salmonella | Source |
| R1 | 7.95 | 0.6635 | 0 | 7.2865 | 0.7586 | 5.5276 | 5.6867 | planning |
| R2 | 7.95 | 0.6635 | 0 | 7.2865 | 0.7586 | 5.5276 | 5.6867 | planning |
| R3 | 7.95 | 0.6635 | 0 | 7.2865 | 0.7586 | 5.5276 | 5.6867 | planning |
| R4 | 7.95 | 0.6635 | 0 | 7.2865 | 0.7586 | 5.5276 | 5.6867 | planning |
| R5 | 7.95 | 0.6635 | 0 | 7.2865 | 0.7586 | 5.5276 | 5.6867 | planning |
| R6 | 7.95 | 0.6635 | 0 | 7.2865 | 0.7586 | 5.5276 | 5.6867 | planning |
| Mean |   |   |   | 7.2865 |   | 5.5276 |   |   |
| SD of run means (pilot value until counts are entered) |   |   |   | 0.3552 |   | 0.2694 |   |   |
| Lower 95 % confidence bound |   |   |   | 6.9943 |   | 5.306 |   |   |
| Test |   |   |   | reaches pass no. |   | 5.0 reached | 5.0 in every run |   |
| All three tests must hold. Columns F and H are planning values (yellow); overwrite them with K and the centre kill calculated from each run's own lane 12 trace. Leave the counts of a dropped run blank: n and t follow the runs that count. |   |   |   |   |   |   |   |   |
| 4  How far a whole-filling count can read above the true centre (why the third test is there) |   |   |   |   |   |   |   |   |
| E. faecium kill at the centre, HP26-15 lane 12 | 8.7207 |   |   |   |   |   |   |   |
| E. faecium kill 3.1 mm above centre, HP26-16 lane 12 | 11.9964 | The misplaced tip, 3.9 mm below the top face of a 14 mm bar |   |   |   |   |   |   |
| Filling as a fraction of the bar cross-section | 0.3 |   |   |   |   |   |   |   |
| Extra kill per unit of cross-section moving out from the centre | 16.7023 | ASSUMES the kill rises with the square of distance from the centre, same shape as the bar |   |   |   |   |   |   |
| Whole filling reads higher than centre by up to (log10 E. faecium) | 1.0621 | One pair of readings. The 29 September pass measures it properly |   |   |   |   |   |   |

**Sheet: Limits\_cost**

| Limits for TF-226 and TF-231, and what they cost |   |   |   |   |
|---|---|---|---|---|
| TF-226 | Today | New | Change | Reason |
| Bake time low limit (min) | 8.5 | 10.35 | 1.85 | Today's limit calculates to about 2.5 to 2.8 log of Salmonella in the filling, lane 12 |
| Bake time target (min) | 9.5 | 10.5 | 1 | Leaves 0.15 min down to the low limit and 0.25 up to the high, against control of ±0.1 |
| Bake time high limit (min) | 10.75 | 10.75 | 0 | No change. Filling weeps at 11, not at 10.75 (N. McCoy) |
| Zone low alarm, below set point (°C) | 6 | 5 | -1 | Study set points of 198 / 216 / 209 read up to 1 °C high in June, so the study can support 199 / 217 / 210 and no lower |
| Entry temperature low limit (°C) | 18 | 20 | 2 | All 26 June passes entered at 21.4 °C or more, so no cost is expected |
| Filling aw, lowest | 0.42 | 0.42 | 0 | No change to the number. It becomes a recorded check on every kettle batch |
| TF-231 | Today | New | Change | Reason |
| Bake time low limit (min) | 9.5 | 10 | 0.5 | Keeps TF-231 clearly above TF-226. Target stays at 10.5, so no speed is lost |
| What it costs on TF-226 | Today | New | Change | How worked |
| Bars in the oven at one time | 6720 | 6720 | 0 | 42 m, 75 mm pitch, 12 lanes. Also what one low-alarm trip wastes, at least |
| Band speed at target (m/min) | 4.4211 | 4 | -0.4211 |   |
| Bars per hour at target | 42442.1 | 38400 | -4042.11 | Full band, no stops |
| Rate, percent | 1 | 0.9048 | -0.0952 | F. Huang's rule of 5 % per half minute gives 10 %. The exact figure is a little lower |
| 2026 forecast, bars | 17200000 | 17200000 | 0 | PD-L4-TF rev 9 |
| Oven hours for a year's volume | 405.258 | 447.917 | 42.6587 | At 100 % efficiency. Real hours will be higher by the line's own efficiency |
| For comparison: 10.0 min as the running limit |   |   |   |   |
| A study that supports 10.0 min would have to bake 9.65 min. Predicted Salmonella kill at 9.65 min + 12 s, low estimate (log10): |   |   |   |   |
| Salmonella kill | 4.8207 | Below 5.0 before any confidence margin is taken off |   |   |

… (3 more sheets in the original file: Run\_schedule, Samples, Before\_first\_run)
