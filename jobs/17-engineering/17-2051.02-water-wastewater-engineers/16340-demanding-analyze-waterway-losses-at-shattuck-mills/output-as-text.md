# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Shattuck\_Mills\_waterway\_calculations.xlsx

[Open the file](output/Shattuck_Mills_waterway_calculations.xlsx) · Excel workbook, 881 KB

**Sheet: Read me**

| Shattuck Mills Station: waterway loss calculations |   |
|---|---|
| Companion to the report of June 2026. All elevations are station datum. All units are US customary. |   |
| What this is | Calculations behind the report "Efficiency of the waterway". Every result in the report comes from a cell here. |
| Order of calculation | Test data &gt; Test reduction (loss coefficients) &gt; Head loss (Question 1) &gt; Daily (one row a day) &gt; Energy (Question 2) &gt; Recovery and Lining request (Question 3). Profile holds the figure. |
| Colors | Yellow with blue text: typed input. Green: main result. Black: formula. Columns A to M of Daily and the Test data sheet are data as received. |
| To use it after the next test | 1. Paste the new 1-minute readings into Test data. Keep the column order. |
|   | 2. On Test reduction, list the run names in column A, mark each Zero (units shut) or Load in B, and mark Y or N for an air pocket in C. There is room for 26 runs. |
|   | 3. On Inputs, enter the transmitter elevations. If the FM-1 console has been set to 108.00 in, type 1 over the formula for "Flow factor for the test readings". |
|   | 4. Read the change from 2016 on Test reduction (rows 37 to 41) and on Head loss. Row 44 averages the pocket runs of 2026; point it at the new pocket runs, or set it to 0 if there are none. |
|   | 5. To bring the energy up to date, paste new daily data into Daily columns A to M (1,096 rows) and change the water years on Energy row 5. For FM-1 data recorded after the correction, set "Flow factor for the daily FM-1 record" to 1. Do not mix corrected and uncorrected days. |
|   | 6. Look at FM-1 check. The gage ratio should be within 2% of the factor in use. |
| Method, head | Loss between taps is the difference in total head: level (transmitter elevation + psig x 144/62.4, less the zero found with the units shut) plus velocity head from the bore at that tap. |
| Method, energy | A head loss of h ft on a day costs (net kWh that day) x h / (net head at T4). It is capped at the room left under 90,000 kWh. On days at 99% of the limit or more it is zero. |
| Method, water | Water above 30 cfs at the Bypass Gage is valued at that day's average kWh per cfs, within unit capacity and the export limit. A check with the station's efficiency curve gives a figure within about 5%. |
| Method, racks | Debris loss each day is pond minus gate well, less velocity head in the gate slot, less clean-rack loss. Columns AO to AT rerun the same daily build-up of debris with the racks raked whenever the loss passes the trigger. |
| Data repaired | Missing FM-1 (3 days): gages used. Missing gate well level (30 Nov to 2 Dec 2024): previous day's debris loss carried. Surge tank level frozen 19 to 25 Jan 2024: default pocket loss used. |
| Not modelled | Switching between one and two units, water surges, and losses from T4 to the turbines (these are counted in unit efficiency, as on SM-DS-01). |
| Main results | Value |
| Head lost, pond to T4, flow A | 4.59 ft at 250 cfs |
| Head lost, pond to T4, flow B | 4.84 ft at 500 cfs |
| Change in riveted pipe since 2016 | 0.6% |
| Water passing the dam | 855 MWh a year |
| Air pocket | 234 MWh a year |
| Recommended work, together | 929 MWh a year |
| Lining, achievable | 26 MWh a year |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Yellow cells with blue text are typed inputs. Everything else in the workbook is calculated from them and from the two pasted data sheets. |   |   |   |
| Item | Value | Unit | Source or reason |
| Constants |   |   |   |
| Gravity | 32.174 | ft/s2 | Standard |
| Unit weight of water | 62.4 | lb/ft3 | Value used in the 2026 test report, section 5 |
| kW per (cfs x ft) at 100% efficiency | 0.0846 | kW | 62.4 lb/ft3 divided by 737.562 ft-lb/s per kW |
| Geometry |   |   |   |
| Riveted pipe bore, at T1 and T2 | 120 | in | SM-C-104 Rev B |
| Welded pipe bore, at T3 | 108 | in | SM-C-104 Rev B |
| Penstock bore, at T4 | 102 | in | SM-C-104 Rev B |
| Head gate passage area | 110 | sq ft | SM-C-104 note 4: 10 ft wide x 11 ft high. Gate well level is read here, behind the racks |
| Area at T1, T2 | 78.5398 | sq ft |   |
| Area at T3 | 63.6173 | sq ft |   |
| Area at T4 | 56.745 | sq ft |   |
| Length T1 to T2 | 2080 | ft | SM-C-104 note 5 |
| Gross rack area | 384 | sq ft | SM-DS-01: two bays 12 ft x 16 ft |
| Transmitter elevations, 2026 test |   |   |   |
| PT-1 elevation | 826.4 | ft | Test report 26-0417, Table 1 |
| PT-2 elevation | 824.1 | ft | Test report 26-0417, Table 1 |
| PT-3 elevation | 811.05 | ft | Test report 26-0417, Table 1 |
| PT-4 elevation | 741.8 | ft | Test report 26-0417, Table 1 |
| FM-1 flow meter |   |   |   |
| Pipe ID set in the FM-1 console | 102 | in | Test report Table 2. This is the bore at STA 30+50, where the meter was first planned |
| Pipe ID where FM-1 is installed | 108 | in | STA 27+00 (work order 3410; inspection notes 2023) is in the 9 ft 0 in pipe. Confirmed on sheet FM-1 check |
| Flow factor for the test readings | 1.1211 |   | Flow is path velocity x area, so the error is the ratio of areas. Set to 1 for a test run after the console is corrected |
| Flow factor for the daily FM-1 record | 1.1211 |   | Applies to all FM-1 data from 18 Aug 2021 until the console is corrected |
| Station operation |   |   |   |
| Maximum net export | 3750 | kW | SM-DS-01, Interconnection Agreement Schedule B. All hours |
| Daily energy at the export limit | 90000 | kWh |   |
| A day counts as at the limit above this share | 0.99 |   | Judgment. At or above this, saved head or water earns nothing. To see results without the limit, set the export limit to 99999 |
| Maximum flow, two units | 540 | cfs | 2016 memo, observation 4 |
| Maximum flow, one unit | 270 | cfs | SM-DS-01 |
| Minimum flow, one unit | 78 | cfs | SM-DS-01 |
| Daily record: handling of gaps |   |   |   |
| Surge tank level stuck from | 2024-01-19 |   | Work order 3541. The level is replaced by the default pocket loss below |
| Surge tank level stuck to | 2024-01-25 |   | Work order 3541 |
| Default pocket loss when level is missing | 3.4 | ft | Equals the fall of the pipe over the 85 ft rust band (STA 24+40 to 25+25 at 4.00%); matches the test and the daily record |
| Flow above which the pocket is absent | 325 | cfs | Daily record: pocket loss disappears on days averaging more than about 325 cfs |
| Smallest daily pocket loss counted | 0.5 | ft | Judgment. Below this is scatter in the daily levels |
| Water passing the dam |   |   |   |
| License minimum flow at the Bypass Gage | 30 | cfs | Article 403. Leakage and spill count (Article 404) |
| License minimum through the notch, 1 Apr to 30 Nov | 20 | cfs | Article 405. Leakage and spill do not count |
| Operating margin on both minimums | 3 | cfs | Judgment. See sheet Recovery for the basis |
| Gate 1 leakage | 2.1 | cfs | Allen, 8 Sept 2025 |
| Gate 2 leakage | 10.6 | cfs | Allen, 8 Sept 2025 |
| Gate 3 leakage | 2.3 | cfs | Allen, 8 Sept 2025 |
| Gate 2 leakage after seal repair | 1 | cfs | Allen recommendation 1: 1 cfs or less |
| Recovery |   |   |   |
| Share of pocket loss recovered with AV-2 in service | 0.95 |   | Judgment. The 2016 test, with AV-2 working, shows no pocket at 249 cfs. 5% allowed for starts and valve down time |
| Rack loss at which racks are raked | 0.4 | ft | Proposed trigger, measured net of velocity head and clean-rack loss. Not applied on days at the export limit |
| Hazen-Williams C quoted for the lining | 140 |   | CR-27-03, Lockridge Q-2291. This is a value for smooth pipe |
| Hazen-Williams C judged achievable | 110 |   | Judgment. Usual handbook value for NEW riveted pipe. A 1/8 in lining follows the 1/2 in plate laps and 7/8 in rivet heads; it does not remove them |

**Sheet: Head loss**

| Question 1: head loss in each part, pond to T4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change the two flows in yellow to get the table at any other flow. |   |   |   |   |   |   |   |
| Part | 2026 at flow A (ft) | 2026 at flow B (ft) | 2016 at flow A (ft) | 2016 at flow B (ft) | Change at A (ft) | Change at B (ft) | Note |
| Flow (cfs) | 250 | 500 | 250 | 500 |   |   |   |
| Racks, clean | 0.0278 | 0.1111 |   |   |   |   | 2016 memo gives about 0.1 ft at full load |
| Head gate and transition, racks to T1 | 0.0508 | 0.2031 |   |   |   |   |   |
| Subtotal, pond to T1 | 0.0786 | 0.3143 | 0.0776 | 0.3103 | 0.001 | 0.0039 | Compared with 2016 as one reach |
| Riveted pipe, T1 to T2 | 0.6789 | 2.7157 | 0.675 | 2.7001 | 0.0039 | 0.0156 |   |
| Welded pipe, T2 to T3, without air | 0.2798 | 1.1193 | 0.2783 | 1.1131 | 0.0016 | 0.0062 |   |
| Air pocket below AV-2 | 3.3837 | 0 | 0 | 0 | 3.3837 | 0 | Test mean. Present up to about 325 cfs, then swept away |
| Penstock, T3 to T4 | 0.1717 | 0.6869 | 0.1742 | 0.6969 | -0.0025 | -0.01 |   |
| Total, pond to T4, racks clean | 4.5928 | 4.8362 | 1.2051 | 4.8204 | 3.3877 | 0.0158 |   |
| Added by debris on the racks, average in service | 0.4349 | 0.522 |   |   |   |   | Mean of daily record, flows within 25 cfs. Not part of the test, when the racks were clean |
| Total in service, average debris | 5.0277 | 5.3582 |   |   |   |   |   |
| Hazen-Williams C of riveted pipe | 103.467 | 97.886 | 103.79 | 98.1918 |   |   | The test report gives 87 to 93 because it used uncorrected flow |
| Gross rack velocity at maximum turbine flow (ft/s) | 1.4062 |   |   |   |   |   | Article 408 limit is 2.5 ft/s, 1 ft in front of the racks |

**Sheet: Energy**

| Question 2: what each loss costs, MWh per year |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each loss is taken by itself: the extra energy if that loss alone were removed. Days at the export limit count as zero. |   |   |   |   |   |   |
| Loss | WY 2023 | WY 2024 | WY 2025 | Average year | Share of net output | Note |
| Water year | 2023 | 2024 | 2025 |   |   |   |
| Net output of the station | 19915.6 | 17253.2 | 16148.4 | 17772.4 | 1 | Day totals at the point of interconnection |
| Head losses |   |   |   |   |   |   |
| Racks (clean), head gate and entrance | 17.7018 | 13.2954 | 15.6326 | 15.5433 | 0.0009 |   |
| Debris on the racks | 49.0534 | 44.1435 | 53.7212 | 48.9727 | 0.0028 |   |
| Riveted pipe | 147.61 | 113.065 | 133.035 | 131.237 | 0.0074 | About half of the uncapped figure in row 21: at high flow the station is at its export limit and lost head costs nothing |
| Welded pipe | 63.0348 | 47.3571 | 55.682 | 55.358 | 0.0031 |   |
| Air pocket below AV-2 | 204.842 | 261.906 | 236.632 | 234.46 | 0.0132 | Measured each day from the surge tank level |
| Penstock | 38.6936 | 29.0619 | 34.1707 | 33.9754 | 0.0019 |   |
| Water passing the dam that the units could have used |   |   |   |   |   |   |
| Above the 30 cfs license minimum, station running | 728.03 | 862.154 | 845.308 | 811.831 | 0.0457 | Limited to unit capacity (540 cfs; 270 with Unit 2 out) and to the export limit. Average kWh per cfs for the day |
| Low-water shutdowns that 30 cfs at the dam would have avoided | 0 | 14.128 | 113.926 | 42.6847 | 0.0024 | Station off with river 108 cfs or more: the units need 78 cfs, and 78 + 30 = 108. At present it stops below about 123 |
| Water, total | 728.03 | 876.283 | 959.235 | 854.516 | 0.0481 |   |
| Total of all rows | 1248.97 | 1385.11 | 1488.11 | 1374.06 | 0.0773 | Slightly overstated: on days near the export limit the losses compete for the same room |
| Supporting figures |   |   |   |   |   |   |
| Days at the export limit | 72 | 42 | 28 | 47.3333 |   |   |
| Riveted pipe if there were no export limit (MWh) | 336.091 | 220.366 | 204.982 | 253.813 |   |   |
| Days with an air pocket | 188 | 252 | 243 | 227.667 |   | Out of the days on line, next row |
| Days on line | 350 | 365 | 352 | 355.667 |   |   |
| Mean Bypass Gage reading on days without spill (cfs) | 45.028 | 45.0754 | 45.0131 | 45.0388 |   | Days on line, Bypass Gage below 50 cfs |
| Planned outage 11 to 24 Sept 2023: output forgone (MWh) | 466.267 | 0 | 0 | 155.422 |   | Not counted above: the pipeline was empty, so the water could not have gone through the units. One event, 2023 only |
| kWh per cfs-day at 78 to 95 cfs | 150.298 |   |   |   |   | All three years. Used for the low-water days |

**Sheet: Recovery**

| Question 3: what can realistically be recovered |   |   |   |   |   |
|---|---|---|---|---|---|
| MWh per year, average of water years 2023 to 2025 |   |   |   |   |   |
| Loss | Costs now | Recoverable | Left | Share recovered | Work |
| Water passing the dam: step 1, reset the notch | 854.516 | 494.766 | 359.75 | 0.579 | Notch to the settings in rows 23 and 24. No outage and no materials |
| Water passing the dam: step 2, gate 2 seals, notch reset again | 359.75 | 190.292 | 169.457 | 0.529 | Gate 2 side and bottom seals and sill grout, then notch to the setting in row 25 |
| Air pocket below AV-2 | 234.46 | 222.737 | 11.723 | 0.95 | Open and rebuild AV-2 |
| Debris on the racks | 48.9727 | 23.6843 | 25.2884 | 0.4836 | Rake at the trigger, not by the calendar |
| Riveted pipe | 131.237 | 26.1033 | 105.133 | 0.1989 | Lining, if it were done, at the C judged achievable. Not recommended |
| Racks (clean), head gate and entrance | 15.5433 | 0 | 15.5433 | 0 | None. As in 2016 |
| Welded pipe | 55.358 | 0 | 55.358 | 0 | None. As in 2016 |
| Penstock | 33.9754 | 0 | 33.9754 | 0 | None. As in 2016 |
| Recommended work, sum of rows 5 to 8 |   | 931.479 |   |   |   |
| Recommended work done together, limited each day by the export limit |   | 929.461 |   | 0.0523 | Column E here is the share of present net output |
| Rakings a year: now | 15 |   |   |   |   |
| Rakings a year: at the trigger | 22.3333 |   |   |   |   |
| Pond minus gate well at which to rake, at 250 cfs (ft) | 0.5081 |   |   |   | What the operator sees: the trigger plus clean-rack loss plus velocity head in the gate slot |
| Pond minus gate well at which to rake, at 500 cfs (ft) | 0.8322 |   |   |   |   |
| Water at the dam: settings |   |   |   |   |   |
| Case | Notch (cfs) | Leakage (cfs) | Bypass Gage (cfs) |   |   |
| Now | 30 | 15 | 45 |   |   |
| Step 1, 1 April to 30 November | 23 | 15 | 38 |   |   |
| Step 1, 1 December to 31 March | 18 | 15 | 33 |   |   |
| Step 2, after gate 2 repair, all year | 27.6 | 5.4 | 33 |   |   |
| If gate 2 is sealed while the notch is still at the step 1 summer setting | 23 | 5.4 | 28.4 |   | BELOW the 30 cfs minimum. Raise the notch before the stoplogs go in |
| Basis of the operating margin |   |   |   |   |   |
| Lowest daily Bypass Gage reading, station running (cfs) | 43.2 | 1.8388 |   |   | Column C: below the mean |
| Lowest daily pond level, station running (ft) | 845.89 |   |   |   |   |
| Head on the 4 ft notch at step 1 summer setting (ft) | 1.4393 |   |   |   | Sharp-crested weir, C = 3.33, no end contractions. An estimate: the notch has its own staff calibration |
| Drop in notch flow at that pond level (cfs) | 2.5857 |   |   |   | The margin covers this. Compliance is hourly and the file holds only daily means, so check with hourly data |

**Sheet: Lining request**

| CR-27-03: the benefit claimed for the lining, step by step |   |   |   |
|---|---|---|---|
| Each row changes one thing from the row above. |   |   |   |
| Step | Share of riveted loss removed | MWh per year | What changes |
| As filed in CR-27-03 | 0.5588 | 465.848 | Loss 2.69 ft, C from 90 to 140, full load every hour of the year. The arithmetic is right for those figures (469 in the request, by rounding) |
| With the true flow (C today is not 90) | 0.4846 | 403.945 | C from the corrected test, sheet Head loss |
| With actual daily flows in place of full load all year | 0.4846 | 122.986 | The station averages about half of full load, and loss falls with the square of flow |
| With the export limit | 0.4846 | 64.9243 | At full load the controller holds 3,750 kW. Recovered head is spilled as water, not sold as energy |
| With the C judged achievable in riveted pipe | 0.1943 | 26.1033 | The laps and rivet heads stay |
| Energy given up by a nine-week (63-day) outage |   |   |   |
| Water year | Least MWh in any 63 days |   |   |
| 2023 | 1356.57 |   | 2023 includes the two-week outage of September 2023, so it is low |
| 2024 | 1798.31 |   |   |
| 2025 | 962.78 |   |   |
| Least of the three (MWh) | 962.78 |   |   |
| Years of gain needed to replace it, at the C quoted | 14.8293 |   |   |
| Years of gain needed to replace it, at the C achievable | 36.8834 |   |   |
| Is the riveted pipe rougher than in 2016? |   |   |   |
| As filed: rise in loss at equal flow | 0.2646 |   | Compares an uncorrected 2026 flow with a 2016 current-meter flow |
| Corrected: change in loss coefficient, T1 to T2 | 0.0058 |   | Within the accuracy of the two flow measurements (2% and 1% in flow, about 5% in loss) |

**Sheet: FM-1 check**

| Is the flow right? Four checks on FM-1 |   |   |   |
|---|---|---|---|
| If any check disagrees after the console is corrected, find out why before using the flow. |   |   |   |
| Check | Path 1 / value | Path 2 / value | What it shows |
| 1. The meter's own path lengths |   |   |   |
| Path length in console (in) | 152.71 | 152.78 |   |
| Path angle (deg) | 45 | 45 |   |
| Bore implied, length x sin(angle) (in) | 107.982 | 108.032 | The taped paths fit a 108 in pipe. They cannot fit in a 102 in pipe at 45 degrees. |
| 2. Location |   |   |   |
| FM-1 is at STA 27+00 (WO 3410, 20 July 2021; inspection, Sept 2023) | 108 |   | SM-C-104: the bore is 108 in from STA 21+60 to 29+40, and 102 in below 29+40. |
| 3. River gages, all running days with an FM-1 reading |   |   |   |
| Gage below tailrace minus Bypass Gage, sum (cfs-days) | 299471 |   |   |
| FM-1 as recorded, sum (cfs-days) | 267361 |   |   |
| Ratio, gages to FM-1 | 1.1201 |   | No tributary enters between the dam and the lower gage. Both gages were checked by direct measurement in 2022 and 2024, within 2%. |
| Ratio of areas, 108 in to 102 in | 1.1211 |   |   |
| 4. Station efficiency in the test (water to wire) |   |   |   |
| Best possible: turbine 90.5% x generator 95.5% x transformer and service 98% | 0.847 |   | SM-DS-01 |
| Best run, corrected flow | 0.8458 |   | Matches. The units are performing as they did when the runners were new. |
| Best run, FM-1 as read | 0.9482 |   | Not possible. |

**Sheet: Profile**

| Data for the report figure: energy and hydraulic grade lines |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Pond at El 846.0, racks clean, air pocket present at flow A. Friction is spread evenly between taps. Flows A and B are set on sheet Head loss. |   |   |   |   |   |   |   |   |   |   |
| Station (ft) | Feature | Centerline (ft) | Bore (in) | Crown (ft) | EGL, flow A | HGL, flow A | EGL, flow B | HGL, flow B | Head above crown, A | Head above crown, B |
| 0 | Behind racks | 832 | gate | 837.5 | 845.972 | 845.892 | 845.889 | 845.568 | 8.3919 | 8.0678 |
| 60 | T1, end of transition | 831 | 120 | 836 | 845.921 | 845.764 | 845.686 | 845.056 | 9.764 | 9.0559 |
| 300 |   | 828 | 120 | 833 | 845.843 | 845.686 | 845.372 | 844.743 | 12.6856 | 11.7426 |
| 600 | AV-1 | 830.2 | 120 | 835.2 | 845.745 | 845.588 | 844.981 | 844.351 | 10.3877 | 9.1509 |
| 1000 |   | 825.6 | 120 | 830.6 | 845.615 | 845.457 | 844.458 | 843.829 | 14.8572 | 13.2286 |
| 1400 | BO-1 | 821 | 120 | 826 | 845.484 | 845.327 | 843.936 | 843.306 | 19.3266 | 17.3064 |
| 1800 |   | 825 | 120 | 830 | 845.354 | 845.196 | 843.414 | 842.784 | 15.196 | 12.7841 |
| 2140 | T2 | 828.4 | 120 | 833.4 | 845.242 | 845.085 | 842.97 | 842.34 | 11.6851 | 8.9402 |
| 2160 | Joint, 10 ft side | 828.6 | 120 | 833.6 | 845.235 | 845.078 | 842.941 | 842.312 | 11.4779 | 8.7115 |
| 2161 | Joint, 9 ft side | 828.6 | 108 | 833.1 | 845.235 | 844.995 | 842.94 | 841.98 | 11.895 | 8.8799 |
| 2440 | AV-2, summit | 834.5 | 108 | 839 | 845.135 | 844.895 | 842.539 | 841.58 | 5.8949 | 2.5796 |
| 2525 | Lower end of air pocket | 831.1 | 108 | 835.6 | 841.721 | 841.481 | 842.418 | 841.458 | 5.8807 | 5.8576 |
| 2700 | FM-1 | 824.1 | 108 | 828.6 | 841.658 | 841.418 | 842.166 | 841.207 | 12.8179 | 12.6065 |
| 2920 | T3 | 815.3 | 108 | 819.8 | 841.579 | 841.339 | 841.851 | 840.891 | 21.539 | 21.0907 |
| 2940 | Surge tank, 9 ft side | 814.5 | 108 | 819 | 841.565 | 841.325 | 841.796 | 840.836 | 22.3252 | 21.8358 |
| 2941 | Surge tank, 8.5 ft side | 814.5 | 102 | 818.75 | 841.564 | 841.263 | 841.793 | 840.586 | 22.5129 | 21.8364 |
| 3050 | TB-3 | 783 | 102 | 787.25 | 841.49 | 841.188 | 841.494 | 840.287 | 53.938 | 53.037 |
| 3170 | T4 | 745 | 102 | 749.25 | 841.407 | 841.106 | 841.164 | 839.957 | 91.8556 | 90.7072 |
| 3190 | Bifurcation | 742 | 102 | 746.25 | 841.394 | 841.092 | 841.109 | 839.902 | 94.8419 | 93.6523 |

(1 chart on this sheet)

**Sheet: Test reduction**

| 2026 test: run means, zero correction, total head and losses |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Loss = difference in total head (level + velocity head), after zero correction with the units shut. Flow corrected by the FM-1 factor on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Type | Pocket | FM-1 (cfs) | Pond (ft) | Gate well (ft) | PT-1 (psig) | PT-2 (psig) | PT-3 (psig) | PT-4 (psig) | Tailwater (ft) | Net output (kW) | True flow (cfs) | Level T1 (ft) | Level T2 (ft) | Level T3 (ft) |
| S-1 | Zero |   | 0 | 846.035 | 846.026 | 8.5596 | 9.4133 | 15.2875 | 45.2087 | 735.413 | 0 | 0 | 846.153 | 845.823 | 846.329 |
| 1 | Load | Y | 89.99 | 846.029 | 846.014 | 8.541 | 9.3463 | 13.6854 | 43.5999 | 735.42 | 657.5 | 100.888 | 846.11 | 845.668 | 842.632 |
| 2 | Load | Y | 134.85 | 846.033 | 845.994 | 8.5167 | 9.2668 | 13.6827 | 43.5713 | 735.406 | 1102.4 | 151.181 | 846.054 | 845.485 | 842.625 |
| 3 | Load | Y | 180.19 | 846.025 | 845.956 | 8.4849 | 9.1522 | 13.4439 | 43.2993 | 735.419 | 1538.1 | 202.012 | 845.981 | 845.221 | 842.074 |
| 4 | Load | Y | 222.63 | 846.027 | 845.915 | 8.4508 | 9.011 | 13.2529 | 43.0659 | 735.406 | 1855.1 | 249.592 | 845.902 | 844.895 | 841.634 |
| 5 | Load | Y | 267.91 | 846.02 | 845.864 | 8.4025 | 8.833 | 13.046 | 42.8209 | 735.418 | 2161.5 | 300.356 | 845.79 | 844.484 | 841.156 |
| 6 | Load | N | 315.09 | 846.022 | 845.803 | 8.3476 | 8.6152 | 14.1782 | 43.8998 | 735.408 | 2686.8 | 353.25 | 845.664 | 843.981 | 843.769 |
| 7 | Load | N | 356.67 | 846.028 | 845.746 | 8.2985 | 8.394 | 13.865 | 43.5258 | 735.409 | 3072.7 | 399.865 | 845.55 | 843.471 | 843.046 |
| 8 | Load | N | 402.89 | 846.029 | 845.671 | 8.2272 | 8.1179 | 13.4927 | 43.0709 | 735.408 | 3438.7 | 451.683 | 845.386 | 842.834 | 842.187 |
| 9 | Load | N | 444.43 | 845.999 | 845.558 | 8.1355 | 7.8215 | 13.071 | 42.5935 | 735.408 | 3697.4 | 498.254 | 845.174 | 842.15 | 841.214 |
| 10 | Load | N | 357.81 | 846.03 | 845.751 | 8.2909 | 8.3856 | 13.8588 | 43.5243 | 735.414 | 3082.9 | 401.143 | 845.533 | 843.451 | 843.032 |
| 11 | Load | N | 268.56 | 846.003 | 845.842 | 8.4036 | 8.8306 | 14.4741 | 44.2479 | 735.409 | 2235.2 | 301.085 | 845.793 | 844.478 | 844.452 |
| 12 | Load | N | 223.91 | 846.025 | 845.909 | 8.4468 | 9.0139 | 14.7218 | 44.5501 | 735.414 | 1921.4 | 251.027 | 845.893 | 844.901 | 845.023 |
| 13 | Load | N | 177.42 | 846.008 | 845.941 | 8.4882 | 9.1499 | 14.9163 | 44.778 | 735.41 | 1563 | 198.907 | 845.988 | 845.215 | 845.472 |
| 14 | Load | Y | 133.44 | 846.042 | 846.005 | 8.5251 | 9.2734 | 14.9603 | 44.8432 | 735.413 | 1119.6 | 149.601 | 846.073 | 845.5 | 845.574 |
| 15 | Load | Y | 177.98 | 846.012 | 845.948 | 8.4852 | 9.1496 | 13.4504 | 43.3066 | 735.345 | 1519.8 | 199.535 | 845.981 | 845.215 | 842.089 |
| 16 | Load | Y | 224.48 | 845.988 | 845.874 | 8.4356 | 8.9929 | 13.2216 | 43.0253 | 735.347 | 1865 | 251.666 | 845.867 | 844.853 | 841.561 |
| 17 | Load | N | 443.74 | 846.025 | 845.588 | 8.1464 | 7.8332 | 13.0872 | 42.6163 | 735.339 | 3692 | 497.48 | 845.199 | 842.177 | 841.251 |
| 18 | Load | N | 311.28 | 846.06 | 845.839 | 8.3745 | 8.6593 | 14.2145 | 43.9381 | 735.348 | 2660.5 | 348.978 | 845.726 | 844.083 | 843.853 |
| S-2 | Zero |   | 0 | 846.028 | 846.026 | 8.5557 | 9.409 | 15.2842 | 45.2057 | 735.349 | 0 | 0 | 846.144 | 845.813 | 846.321 |
|   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Zero correction: mean of (level minus pond) over the runs of type Zero. It is subtracted from every level. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zero, ft |   |   |   |   | -0.0055 |   |   |   |   |   |   |   | 0.1169 | -0.2135 | 0.2935 |
| Loss coefficients, h = k x Q squared (least squares through the origin) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part |   |   | k, 2026 | k, 2016 | Change | Scatter of fit (ft) | Runs used |   |   |   |   |   |   |   |   |
| Racks, clean |   |   | 0 |   |   | 0.0053 | 18 |   |   |   |   |   |   |   |   |
| Pond to T1 |   |   | 0 | 0 | 0.0127 | 0.0081 | 18 |   |   |   |   |   |   |   |   |
| T1 to T2 |   |   | 0 | 0 | 0.0058 | 0.0088 | 18 |   |   |   |   |   |   |   |   |
| T2 to T3 |   |   | 0 | 0 | 0.0056 | 0.0167 | 10 |   |   |   |   |   |   |   |   |
| T3 to T4 |   |   | 0 | 0 | -0.0144 | 0.0152 | 18 |   |   |   |   |   |   |   |   |
| Racks are included in Pond to T1. T2 to T3 uses only the runs marked N in the Pocket column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pocket loss in the test, mean of the runs with a full pocket (1 to 5, 15, 16), ft |   |   |   |   |   |   |   |   |   |   |   | 3.3837 |   |   |   |
| Run 14 (150 cfs, falling load) shows a small loss: the pocket was starting to re-form. It is left out of the T2 to T3 fit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How to set the Pocket column after a new test: mark Y where column X is clearly above zero, N elsewhere. With AV-2 in service every run should be N. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 2016 test**

| 2016 baseline (Herrera memo, 12 July 2016) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Losses as reported: total head, zero-corrected, racks raked, both air valves in service. Flow by current meter, plus or minus 2%. |   |   |   |   |   |   |
| Run | Flow (cfs) | Pond to T1 (ft) | T1 to T2 (ft) | T2 to T3 (ft) | T3 to T4 (ft) | Pond to T4 (ft) |
| 1 | 152 | 0.04 | 0.25 | 0.11 | 0.05 | 0.45 |
| 2 | 249 | 0.07 | 0.67 | 0.29 | 0.17 | 1.2 |
| 3 | 303 | 0.11 | 0.98 | 0.4 | 0.26 | 1.75 |
| 4 | 352 | 0.15 | 1.33 | 0.56 | 0.34 | 2.38 |
| 5 | 451 | 0.25 | 2.21 | 0.92 | 0.59 | 3.97 |
| 6 | 503 | 0.32 | 2.73 | 1.11 | 0.69 | 4.85 |

**Sheet: Test data**

| 2026 test: 1-minute readings (SFT job 26-0417, as received) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| For the next test: paste the new readings over this block, same columns. Rows to 1000 are read. |   |   |   |   |   |   |   |   |   |   |
| Run | Time | FM-1 (cfs) | Pond (ft) | Gate well (ft) | PT-1 (psig) | PT-2 (psig) | PT-3 (psig) | PT-4 (psig) | Tailwater (ft) | Net output (kW) |
| S-1 | 2026-04-14 07:20 | 0 | 846.03 | 846.02 | 8.563 | 9.41 | 15.272 | 45.208 | 735.41 | 0 |
| S-1 | 2026-04-14 07:21 | 0 | 846.03 | 846.02 | 8.549 | 9.412 | 15.278 | 45.197 | 735.39 | 0 |
| S-1 | 2026-04-14 07:22 | 0 | 846.04 | 846.03 | 8.566 | 9.412 | 15.291 | 45.211 | 735.43 | 0 |
| S-1 | 2026-04-14 07:23 | 0 | 846.04 | 846.02 | 8.558 | 9.418 | 15.293 | 45.22 | 735.42 | 0 |
| S-1 | 2026-04-14 07:24 | 0 | 846.04 | 846.04 | 8.554 | 9.415 | 15.286 | 45.213 | 735.41 | 0 |
| S-1 | 2026-04-14 07:25 | 0 | 846.03 | 846.02 | 8.564 | 9.408 | 15.289 | 45.201 | 735.4 | 0 |
| S-1 | 2026-04-14 07:26 | 0 | 846.03 | 846.01 | 8.565 | 9.414 | 15.281 | 45.211 | 735.41 | 0 |
| S-1 | 2026-04-14 07:27 | 0 | 846.03 | 846.04 | 8.552 | 9.406 | 15.285 | 45.209 | 735.41 | 0 |
| S-1 | 2026-04-14 07:28 | 0 | 846.04 | 846.03 | 8.564 | 9.426 | 15.3 | 45.2 | 735.45 | 0 |
| S-1 | 2026-04-14 07:29 | 0 | 846.04 | 846.03 | 8.561 | 9.412 | 15.3 | 45.217 | 735.4 | 0 |
| 1 | 2026-04-14 08:10 | 90.6 | 846.03 | 846.02 | 8.539 | 9.351 | 13.686 | 43.597 | 735.44 | 661 |
| 1 | 2026-04-14 08:11 | 91.2 | 846.03 | 846.03 | 8.561 | 9.35 | 13.683 | 43.599 | 735.41 | 667 |
| 1 | 2026-04-14 08:12 | 89.5 | 846.03 | 846.02 | 8.525 | 9.34 | 13.669 | 43.596 | 735.42 | 659 |
| 1 | 2026-04-14 08:13 | 90.3 | 846.03 | 846 | 8.541 | 9.343 | 13.678 | 43.593 | 735.43 | 656 |
| 1 | 2026-04-14 08:14 | 88.5 | 846.02 | 845.99 | 8.545 | 9.34 | 13.697 | 43.603 | 735.42 | 646 |
| 1 | 2026-04-14 08:15 | 89.9 | 846.03 | 846.01 | 8.536 | 9.344 | 13.683 | 43.607 | 735.45 | 656 |
| 1 | 2026-04-14 08:16 | 90.2 | 846.04 | 846.03 | 8.55 | 9.351 | 13.692 | 43.607 | 735.4 | 658 |
| 1 | 2026-04-14 08:17 | 90.1 | 846.03 | 846 | 8.543 | 9.338 | 13.69 | 43.606 | 735.4 | 659 |
| 1 | 2026-04-14 08:18 | 90.4 | 846.03 | 846.02 | 8.545 | 9.353 | 13.697 | 43.591 | 735.42 | 662 |
| 1 | 2026-04-14 08:19 | 89.2 | 846.02 | 846.02 | 8.525 | 9.353 | 13.679 | 43.6 | 735.41 | 651 |
| 2 | 2026-04-14 08:55 | 134.7 | 846.04 | 845.99 | 8.532 | 9.259 | 13.691 | 43.576 | 735.37 | 1101 |
| 2 | 2026-04-14 08:56 | 134.6 | 846.04 | 845.98 | 8.519 | 9.262 | 13.686 | 43.573 | 735.39 | 1101 |
| 2 | 2026-04-14 08:57 | 135 | 846.02 | 845.98 | 8.504 | 9.275 | 13.689 | 43.562 | 735.41 | 1100 |
| 2 | 2026-04-14 08:58 | 134.1 | 846.02 | 845.98 | 8.512 | 9.265 | 13.686 | 43.561 | 735.43 | 1098 |
| 2 | 2026-04-14 08:59 | 134.7 | 846.02 | 845.98 | 8.509 | 9.248 | 13.66 | 43.553 | 735.43 | 1101 |
| 2 | 2026-04-14 09:00 | 135.4 | 846.04 | 846.01 | 8.523 | 9.266 | 13.67 | 43.578 | 735.37 | 1110 |
| 2 | 2026-04-14 09:01 | 135.2 | 846.03 | 846 | 8.515 | 9.259 | 13.685 | 43.574 | 735.43 | 1102 |
| 2 | 2026-04-14 09:02 | 135.9 | 846.04 | 846.02 | 8.516 | 9.263 | 13.683 | 43.577 | 735.39 | 1112 |
| 2 | 2026-04-14 09:03 | 134.2 | 846.03 | 845.99 | 8.513 | 9.275 | 13.682 | 43.577 | 735.42 | 1101 |
| 2 | 2026-04-14 09:04 | 134.7 | 846.05 | 846.01 | 8.524 | 9.296 | 13.695 | 43.582 | 735.42 | 1098 |
| 3 | 2026-04-14 09:40 | 180.3 | 846.01 | 845.97 | 8.484 | 9.161 | 13.429 | 43.299 | 735.43 | 1534 |
| 3 | 2026-04-14 09:41 | 180.5 | 846.04 | 845.97 | 8.486 | 9.167 | 13.452 | 43.297 | 735.4 | 1535 |
| 3 | 2026-04-14 09:42 | 179.6 | 846.02 | 845.96 | 8.474 | 9.15 | 13.447 | 43.304 | 735.43 | 1527 |
| 3 | 2026-04-14 09:43 | 178.4 | 846.03 | 845.94 | 8.485 | 9.168 | 13.457 | 43.326 | 735.42 | 1525 |
| 3 | 2026-04-14 09:44 | 181.5 | 846.03 | 845.95 | 8.475 | 9.15 | 13.444 | 43.299 | 735.41 | 1553 |
| 3 | 2026-04-14 09:45 | 179.3 | 846.03 | 845.98 | 8.492 | 9.143 | 13.435 | 43.288 | 735.41 | 1536 |
| 3 | 2026-04-14 09:46 | 180.4 | 846.02 | 845.95 | 8.491 | 9.128 | 13.452 | 43.291 | 735.43 | 1543 |
| 3 | 2026-04-14 09:47 | 181 | 846.03 | 845.96 | 8.491 | 9.149 | 13.437 | 43.307 | 735.42 | 1545 |
| 3 | 2026-04-14 09:48 | 180.7 | 846.02 | 845.94 | 8.489 | 9.155 | 13.434 | 43.299 | 735.42 | 1544 |
| 3 | 2026-04-14 09:49 | 180.2 | 846.02 | 845.94 | 8.482 | 9.151 | 13.452 | 43.283 | 735.42 | 1539 |
| 4 | 2026-04-14 10:25 | 222.6 | 846.01 | 845.9 | 8.468 | 9.012 | 13.254 | 43.051 | 735.38 | 1857 |
| 4 | 2026-04-14 10:26 | 221.2 | 846.03 | 845.92 | 8.451 | 9.008 | 13.247 | 43.078 | 735.41 | 1848 |
| 4 | 2026-04-14 10:27 | 221.4 | 846.02 | 845.9 | 8.445 | 9.015 | 13.256 | 43.062 | 735.4 | 1846 |
| 4 | 2026-04-14 10:28 | 222.4 | 846.03 | 845.92 | 8.447 | 8.994 | 13.262 | 43.062 | 735.41 | 1859 |
| 4 | 2026-04-14 10:29 | 224.7 | 846.04 | 845.93 | 8.446 | 9.015 | 13.261 | 43.049 | 735.39 | 1865 |
| 4 | 2026-04-14 10:30 | 221.4 | 846.03 | 845.92 | 8.443 | 9.01 | 13.259 | 43.082 | 735.41 | 1856 |
| 4 | 2026-04-14 10:31 | 222.7 | 846.03 | 845.92 | 8.456 | 9.007 | 13.24 | 43.083 | 735.41 | 1859 |
| 4 | 2026-04-14 10:32 | 225.4 | 846.03 | 845.91 | 8.477 | 9.01 | 13.239 | 43.068 | 735.44 | 1861 |
| 4 | 2026-04-14 10:33 | 222.5 | 846.03 | 845.92 | 8.432 | 9.018 | 13.269 | 43.069 | 735.41 | 1847 |
| 4 | 2026-04-14 10:34 | 222 | 846.02 | 845.91 | 8.443 | 9.021 | 13.242 | 43.055 | 735.4 | 1853 |
| 5 | 2026-04-14 11:15 | 266.6 | 846.03 | 845.88 | 8.402 | 8.844 | 13.055 | 42.82 | 735.41 | 2148 |
| 5 | 2026-04-14 11:16 | 268.4 | 846.03 | 845.87 | 8.386 | 8.844 | 13.057 | 42.817 | 735.41 | 2157 |
| 5 | 2026-04-14 11:17 | 267.6 | 846.04 | 845.88 | 8.402 | 8.854 | 13.05 | 42.831 | 735.41 | 2159 |
| 5 | 2026-04-14 11:18 | 267.8 | 846.02 | 845.88 | 8.4 | 8.843 | 13.051 | 42.846 | 735.45 | 2159 |
| 5 | 2026-04-14 11:19 | 269.5 | 846.02 | 845.86 | 8.405 | 8.825 | 13.047 | 42.812 | 735.4 | 2174 |
| 5 | 2026-04-14 11:20 | 267 | 846 | 845.84 | 8.406 | 8.824 | 13.048 | 42.818 | 735.4 | 2169 |
| 5 | 2026-04-14 11:21 | 266.9 | 846.03 | 845.87 | 8.437 | 8.841 | 13.05 | 42.852 | 735.4 | 2156 |

… (143 more rows in the original file)

**Sheet: Daily**

| Daily record, water years 2023 to 2025, with energy calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to M are the operations file as received (blank = no record; -99.99 removed). Columns N onward are formulas. kWh columns are limited to the room left under the export limit that day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As received |   |   |   |   |   |   |   |   |   |   |   |   | Flow, limit and head |   |   |
| Date | Gage below tailrace (cfs) | Bypass Gage (cfs) | FM-1 (cfs) | Pond (ft) | Gate well (ft) | Surge tank (ft) | Tailwater (ft) | Net energy (kWh) | Unit 1 (h) | Unit 2 (h) | Notch set (cfs) | Remarks | Water year | On line | Flow through units (cfs) |
| 2022-10-01 | 172 | 45.4 | 115.3 | 845.97 | 845.87 | 842.08 | 734.11 | 21920 | 0 | 24 | 30 |   | 2023 | 1 | 129.264 |
| 2022-10-02 | 171 | 45.1 | 117.3 | 846.01 | 845.87 | 842.14 | 734.09 | 22290 | 0 | 24 | 30 |   | 2023 | 1 | 131.506 |
| 2022-10-03 | 196 | 45.4 | 132.5 | 846.06 | 846.01 | 841.96 | 734.15 | 26220 | 0 | 24 | 30 | Racks raked | 2023 | 1 | 148.547 |
| 2022-10-04 | 239 | 45 | 172.7 | 845.99 | 845.89 | 841.7 | 734.33 | 35550 | 0 | 24 | 30 |   | 2023 | 1 | 193.615 |
| 2022-10-05 | 211 | 45.1 | 153.9 | 846.07 | 846 | 842.04 | 734.25 | 31640 | 0 | 24 | 30 |   | 2023 | 1 | 172.538 |
| 2022-10-06 | 215 | 45.2 | 151.9 | 846 | 845.93 | 841.87 | 734.25 | 30480 | 0 | 24 | 30 |   | 2023 | 1 | 170.296 |
| 2022-10-07 | 210 | 44.7 | 154 | 845.97 | 845.88 | 842.1 | 734.26 | 30660 | 0 | 24 | 30 |   | 2023 | 1 | 172.65 |
| 2022-10-08 | 169 | 45.8 | 111.8 | 846.01 | 845.95 | 842.2 | 734.11 | 20870 | 0 | 24 | 30 |   | 2023 | 1 | 125.34 |
| 2022-10-09 | 155 | 45.1 | 97.3 | 846.07 | 846.01 | 842.43 | 733.96 | 17550 | 0 | 24 | 30 |   | 2023 | 1 | 109.084 |
| 2022-10-10 | 178 | 46 | 115.9 | 845.98 | 845.86 | 842.01 | 734.1 | 22060 | 0 | 24 | 30 |   | 2023 | 1 | 129.936 |
| 2022-10-11 | 173 | 45.5 | 117.7 | 846.01 | 845.86 | 842.25 | 734.12 | 22450 | 0 | 24 | 30 |   | 2023 | 1 | 131.954 |
| 2022-10-12 | 192 | 45 | 132.3 | 846.06 | 845.85 | 841.73 | 734.17 | 26140 | 0 | 24 | 30 |   | 2023 | 1 | 148.322 |
| 2022-10-13 | 190 | 45.5 | 124.4 | 845.95 | 845.74 | 841.97 | 734.17 | 24240 | 0 | 24 | 30 |   | 2023 | 1 | 139.466 |
| 2022-10-14 | 178 | 43.5 | 115.6 | 845.96 | 845.75 | 841.95 | 734.07 | 22020 | 0 | 24 | 30 |   | 2023 | 1 | 129.6 |
| 2022-10-15 | 168 | 44.4 | 112.2 | 846.02 | 845.81 | 842.16 | 734.09 | 21120 | 0 | 24 | 30 |   | 2023 | 1 | 125.788 |
| 2022-10-16 | 189 | 45.5 | 130.5 | 845.96 | 845.6 | 841.88 | 734.16 | 25350 | 0 | 24 | 30 |   | 2023 | 1 | 146.304 |
| 2022-10-17 | 214 | 45.9 | 149.8 | 845.95 | 845.46 | 841.36 | 734.28 | 30140 | 0 | 24 | 30 |   | 2023 | 1 | 167.942 |
| 2022-10-18 | 197 | 45.5 | 138.4 | 846.01 | 845.56 | 841.53 | 734.25 | 27510 | 0 | 24 | 30 |   | 2023 | 1 | 155.161 |
| 2022-10-19 | 200 | 45.1 | 137.7 | 845.98 | 845.54 | 841.83 | 734.16 | 27420 | 0 | 24 | 30 |   | 2023 | 1 | 154.376 |
| 2022-10-20 | 202 | 44.1 | 143.8 | 845.97 | 845.48 | 841.63 | 734.24 | 28960 | 0 | 24 | 30 |   | 2023 | 1 | 161.215 |
| 2022-10-21 | 212 | 45.2 | 148.2 | 845.94 | 845.45 | 841.44 | 734.2 | 29860 | 0 | 24 | 30 |   | 2023 | 1 | 166.148 |
| 2022-10-22 | 233 | 45.7 | 158.2 | 846.05 | 845.5 | 841.47 | 734.28 | 32440 | 0 | 24 | 30 |   | 2023 | 1 | 177.359 |
| 2022-10-23 | 249 | 44.1 | 190.1 | 845.97 | 845.2 | 840.84 | 734.42 | 38350 | 0 | 24 | 30 |   | 2023 | 1 | 213.123 |
| 2022-10-24 | 274 | 45.4 | 201.1 | 846.06 | 845.15 | 840.82 | 734.44 | 41480 | 0 | 24 | 30 |   | 2023 | 1 | 225.455 |
| 2022-10-25 | 256 | 45.3 | 188.4 | 845.99 | 845.18 | 841.03 | 734.43 | 39160 | 0 | 24 | 30 |   | 2023 | 1 | 211.217 |
| 2022-10-26 | 246 | 44.2 | 181.3 | 846.03 | 845.32 | 841.07 | 734.4 | 37250 | 0 | 24 | 30 |   | 2023 | 1 | 203.257 |
| 2022-10-27 | 237 | 43.8 | 170.5 | 846.03 | 845.37 | 841.15 | 734.37 | 35280 | 0 | 24 | 30 |   | 2023 | 1 | 191.149 |
| 2022-10-28 | 261 | 45 | 201.3 | 846.05 | 845.18 | 840.92 | 734.39 | 40970 | 0 | 24 | 30 |   | 2023 | 1 | 225.679 |
| 2022-10-29 | 314 | 44.9 | 239.9 | 845.96 | 844.71 | 840 | 734.53 | 45000 | 24 | 24 | 30 |   | 2023 | 1 | 268.954 |
| 2022-10-30 | 357 | 44.2 | 278.5 | 846.04 | 844.35 | 839.15 | 734.73 | 53400 | 24 | 24 | 30 |   | 2023 | 1 | 312.228 |
| 2022-10-31 | 394 | 43.6 | 317.2 | 846.02 | 845.77 | 843.52 | 734.8 | 65180 | 24 | 24 | 30 | Racks raked | 2023 | 1 | 355.615 |
| 2022-11-01 | 391 | 44 | 315.8 | 846.05 | 845.75 | 843.46 | 734.8 | 64730 | 24 | 24 | 30 |   | 2023 | 1 | 354.046 |
| 2022-11-02 | 406 | 44.5 | 336.7 | 846 | 845.62 | 843.05 | 734.82 | 68800 | 24 | 24 | 30 |   | 2023 | 1 | 377.477 |
| 2022-11-03 | 339 | 47.3 | 261.8 | 845.98 | 845.75 | 842.35 | 734.66 | 50990 | 24 | 24 | 30 |   | 2023 | 1 | 293.506 |
| 2022-11-04 | 343 | 45.6 | 269.3 | 846 | 845.34 | 839.99 | 734.7 | 52780 | 24 | 24 | 30 |   | 2023 | 1 | 301.914 |
| 2022-11-05 | 279 | 44.8 | 213.3 | 846.01 | 845.56 | 841.16 | 734.47 | 43760 | 24 | 0 | 30 |   | 2023 | 1 | 239.132 |
| 2022-11-06 | 289 | 44.7 | 208.3 | 846.01 | 845.59 | 841.21 | 734.47 | 42170 | 24 | 0 | 30 |   | 2023 | 1 | 233.527 |
| 2022-11-07 | 271 | 44.9 | 203.3 | 845.95 | 845.53 | 841.14 | 734.42 | 41930 | 24 | 0 | 30 |   | 2023 | 1 | 227.921 |
| 2022-11-08 | 317 | 45.4 | 242.3 | 845.96 | 845.18 | 840.21 | 734.63 | 46230 | 24 | 24 | 30 |   | 2023 | 1 | 271.644 |
| 2022-11-09 | 344 | 45.9 | 264.8 | 846.01 | 844.93 | 840.02 | 734.65 | 50970 | 24 | 24 | 30 |   | 2023 | 1 | 296.869 |
| 2022-11-10 | 297 | 45.8 | 219.5 | 845.98 | 845.21 | 840.81 | 734.52 | 44510 | 24 | 0 | 30 |   | 2023 | 1 | 246.083 |
| 2022-11-11 | 302 | 45.4 | 244.9 | 845.99 | 845.05 | 840.03 | 734.56 | 46230 | 24 | 24 | 30 |   | 2023 | 1 | 274.559 |
| 2022-11-12 | 342 | 45.6 | 264.5 | 846.04 | 844.7 | 839.79 | 734.6 | 50940 | 24 | 24 | 30 |   | 2023 | 1 | 296.533 |
| 2022-11-13 | 380 | 44.4 | 293.2 | 845.95 | 845.75 | 843.7 | 734.75 | 60210 | 24 | 24 | 30 | Racks raked | 2023 | 1 | 328.709 |
| 2022-11-14 | 342 | 44.2 | 264.5 | 845.97 | 845.77 | 842.5 | 734.6 | 51960 | 24 | 24 | 30 |   | 2023 | 1 | 296.533 |
| 2022-11-15 | 353 | 45.2 | 282.5 | 846.06 | 845.85 | 843.96 | 734.74 | 57310 | 24 | 24 | 30 |   | 2023 | 1 | 316.713 |
| 2022-11-16 | 405 | 44.6 | 327.6 | 846.03 | 845.72 | 843.21 | 734.83 | 67640 | 24 | 24 | 30 |   | 2023 | 1 | 367.275 |
| 2022-11-17 | 400 | 43.2 | 307.2 | 846.03 | 845.73 | 843.53 | 734.81 | 63250 | 24 | 24 | 30 |   | 2023 | 1 | 344.404 |
| 2022-11-18 | 419 | 44.3 | 332.3 | 845.97 | 845.45 | 842.8 | 734.87 | 68380 | 24 | 24 | 30 |   | 2023 | 1 | 372.544 |
| 2022-11-19 | 445 | 45.1 | 370.7 | 846.05 | 845.11 | 841.91 | 734.95 | 76160 | 24 | 24 | 30 |   | 2023 | 1 | 415.594 |
| 2022-11-20 | 395 | 44.4 | 318.9 | 846.05 | 845.32 | 842.95 | 734.84 | 65480 | 24 | 24 | 30 |   | 2023 | 1 | 357.521 |
| 2022-11-21 | 308 | 44.8 | 227.4 | 845.97 | 845.59 | 842.75 | 734.56 | 46080 | 24 | 0 | 30 |   | 2023 | 1 | 254.94 |
| 2022-11-22 | 305 | 45.1 | 230 | 846 | 845.57 | 840.76 | 734.62 | 45590 | 24 | 0 | 30 |   | 2023 | 1 | 257.855 |
| 2022-11-23 | 287 | 45.2 | 216.4 | 846.07 | 845.56 | 840.93 | 734.52 | 44060 | 24 | 0 | 30 |   | 2023 | 1 | 242.608 |
| 2022-11-24 | 266 | 44.9 | 218.3 | 846.01 | 845.46 | 840.99 | 734.51 | 44080 | 24 | 0 | 30 |   | 2023 | 1 | 244.738 |
| 2022-11-25 | 286 | 44.9 | 217.6 | 846 | 845.41 | 841.16 | 734.5 | 44020 | 24 | 0 | 30 |   | 2023 | 1 | 243.953 |

… (1,040 more rows and more columns in the original file)

## Shattuck\_Mills\_waterway\_report.docx

[Open the file](output/Shattuck_Mills_waterway_report.docx) · Word document, 255 KB

**Shattuck Mills Station: efficiency of the waterway**

Report to the Capital Committee, meeting of 18 June 2026  
From: Joshua Marshall, Senior Hydraulic Engineer. To: Cynthia Long, Director of Engineering. 12 June 2026

#### Summary

**The lining should not go ahead.** The riveted pipe loses no more head today than it did in 2016. It looked worse only because the station flow meter has been set up with the wrong pipe size and reads 11% low. Lining would recover about 26 MWh a year, not the 469 MWh in the request.

The waterway does waste energy, but in other places, and the remedies are small jobs:

- **Too much water goes past the dam.** The license requires 30 cfs (cubic feet per second) below the dam. We have been passing 45. The gate that releases the 30 was set when the spillway gates were tight. Spillway gate 2 has leaked since February 2021, and the setting was never reduced to allow for it. This is the largest loss.

- **Air is trapped at the high point of the pipeline.** The valve that lets it out, AV-2, was shut off in November 2019 because it dripped and iced a walkway. It was never repaired. At low and moderate flows the trapped air takes 3.4 ft of head, five times what the riveted pipe takes at 250 cfs.

Together with better-timed raking of the intake racks, putting these right would return about **930 MWh a year, 5% of what the station produces**. None of it has to wait for the September outage.

**Table 1. Where the energy goes, in an average year (water years 2023 to 2025; station output 17,772 MWh)**

| **Loss**                                         | **Costs now, MWh** | **Can be recovered, MWh** | **Work**                                                     |
|--------------------------------------------------|--------------------|---------------------------|--------------------------------------------------------------|
| Water passing the dam beyond the license minimum | 855                | 685                       | Reset the notch gate now; renew the gate 2 seals this summer |
| Air pocket at AV-2                               | 234                | 223                       | Reopen AV-2 now; rebuild it before September                 |
| Debris on the racks                              | 49                 | 24                        | Rake when a set loss is reached                              |
| Riveted pipe                                     | 131                | 26, by lining             | None. Lining is not recommended                              |
| Entrance, welded pipe and penstock               | 105                | 0                         | None. As good as in 2016                                     |
| **Total, and total for the recommended work**    | **1,374**          | **929**                   |                                                              |

**The Committee is asked to** decline capital request CR-27-03 and to support the program in section 5.

**The September outage** should be used to inspect and recoat the inside of the pipe at AV-2. AV-2 must be working before the pipe is drained, because it also protects the pipe from vacuum.

**License.** The flow meter error means turbine flows recorded since August 2021 are too low. Corrected records must be filed if those flows went into our annual reports. The new notch settings need care but no approval. Section 6 lists every license point for Ms. Edwards.

#### 1. The flow meter reads low

Every comparison with 2016 depends on flow, so this comes first. FM-1 works out flow from water speed and pipe area. Its console holds a pipe diameter of 102 in, the size at station (STA) 30+50, where the meter was first meant to go. It was built at STA 27+00, where the pipe is 108 in. True flow is the reading times (108/102)², or **1.121**. Three independent checks agree:

- The path lengths taped by the vendor (152.71 and 152.78 in at 45 degrees) fit a 108 in pipe.

- Over three years the river gages show 1.120 times the FM-1 flow passing through the units.

- With FM-1 as read, the station would be 95% efficient from water to wire. The equipment can reach 85% at best. With corrected flow the best test run gives 85%, so the units themselves are still performing well.

The April 2026 test used FM-1. All flows in this report are corrected. The test’s highest load, reported as 444 cfs, was 498 cfs.

#### 2. Head lost in each part, and its condition

**Table 2. Head lost from the pond to Tap T4, in feet (total head; racks clean)**

| **Part**                              | **250 cfs, 2026** | **250 cfs, 2016** | **500 cfs, 2026** | **500 cfs, 2016** | **Condition**      |
|---------------------------------------|-------------------|-------------------|-------------------|-------------------|--------------------|
| Racks, head gate and entrance (to T1) | 0.08              | 0.08              | 0.31              | 0.31              | Unchanged          |
| Riveted pipe (T1 to T2)               | 0.68              | 0.68              | 2.72              | 2.70              | Unchanged          |
| Welded pipe (T2 to T3)                | 0.28              | 0.28              | 1.12              | 1.11              | Unchanged          |
| Air pocket below AV-2 (T2 to T3)      | 3.38              | 0.00              | 0.00              | 0.00              | **New since 2016** |
| Penstock (T3 to T4)                   | 0.17              | 0.17              | 0.69              | 0.70              | Unchanged          |
| **Total**                             | **4.59**          | **1.21**          | **4.84**          | **4.82**          |                    |

Debris adds to this in service: on average 0.4 ft near 250 cfs and 0.5 ft near 500 cfs, and as much as 1.8 ft.

**Racks, head gate and entrance.** Sound. Clean racks account for 0.1 ft at 500 cfs. The head gate opens clear of the passage (tested September 2024).

**Riveted pipe.** At equal flow the loss is within 1% of 2016, well inside the accuracy of the two tests. The 2023 inspection found 0.47 to 0.49 in of the original 0.50 in plate, light tubercles and no repairs needed. The coal-tar coating is near the end of its life. That is a question of corrosion, not of energy.

**Welded pipe and AV-2.** The pipe is as it was; the air is new. In April the pocket was present in every run up to 300 cfs as load was raised. At 353 cfs the water swept it out over about 40 minutes and the surge tank rose 3 ft. After a night on one unit it was back. The test report averages runs with and without air, which hides this. The 2023 inspection found a rust band along the top of the pipe from AV-2 for 85 ft downstream. The pipe falls 3.4 ft over that length, which is the head lost (Figure 1). The daily surge tank levels show the same 3.4 ft on most days below about 325 cfs, some 228 days a year.

**Penstock.** Unchanged, and the coating was good on camera in 2023.

(picture: Two-panel profile of the pipeline. Energy and hydraulic grade lines at 250 and 500 cfs fall from the pond at El 846.0. At 250 cfs both lines drop 3.4 ft just below AV-2.)

**Figure 1. Pipeline profile with energy grade line (EGL) and hydraulic grade line (HGL), racks clean, as tested in April 2026.** The EGL is the total head left in the water. The HGL is the level water would stand at in an open tube; it is lower by the velocity head. Upper panel: the lines enlarged. Lower panel: the whole profile, vertical scale exaggerated.

#### 3. Energy lost, and what can be recovered

**Table 3. Energy cost by water year, and realistic recovery, MWh**

| **Loss**                                | **2023** | **2024** | **2025** | **Average year** | **Recoverable** |
|-----------------------------------------|----------|----------|----------|------------------|-----------------|
| Water past the dam, station running     | 728      | 862      | 845      | 812              |                 |
| Water past the dam, low-water shutdowns | 0        | 14       | 114      | 43               |                 |
| **Water past the dam, total**           | **728**  | **876**  | **959**  | **855**          | **685**         |
| Air pocket below AV-2                   | 205      | 262      | 237      | 234              | 223             |
| Debris on the racks                     | 49       | 44       | 54       | 49               | 24              |
| Riveted pipe                            | 148      | 113      | 133      | 131              | 26 (lining)     |
| Welded pipe                             | 63       | 47       | 56       | 55               | 0               |
| Penstock                                | 39       | 29       | 34       | 34               | 0               |
| Racks (clean), head gate, entrance      | 18       | 13       | 16       | 16               | 0               |

**The export limit matters.** The station may not send out more than 3,750 kW. On about 47 days a year it is at that limit, and saved head or water would earn nothing. Those days count as zero here. This halves the cost of the riveted pipe, whose loss is greatest at high flow.

**Water past the dam.** Gate leakage was measured at 15 cfs in August 2025, of which gate 2 is 10.6. The notch adds its fixed 30. The excess 15 cfs is worth 812 MWh a year while the station runs. It also stopped the station on ten days when the river was low but could have supplied both 30 cfs at the dam and the 78 cfs one unit needs. Recovery comes in two steps:

- **Reset the notch: 495 MWh a year.** From April to November at least 20 cfs must pass through the notch itself, and leakage does not count toward that. I propose 23 cfs, which puts 38 cfs at the Bypass Gage. From December to March the notch can go to 18, for 33 cfs at the gage.

- **Renew the gate 2 seals and reset again: a further 190 MWh a year.** Total leakage should fall to about 5.4 cfs. The notch then goes to 27.6 cfs, for 33 at the gage all year. Repairing the gate while leaving the notch at 30 would lose part of the gain.

Both settings keep 3 cfs in hand. I estimate that a pond 0.1 ft below normal takes 2.6 cfs off the notch flow. That margin accounts for the energy I do not count as recoverable.

**Air pocket.** With AV-2 working, as in 2016, the pocket should not form. I allow 5% for starts and for time when the valve is down.

**Racks.** The racks are raked about 15 times a year, sometimes after six weeks or more. I propose raking when debris costs 0.4 ft. The operator would see pond minus gate well of **0.5 ft at 250 cfs, or 0.8 ft at 500 cfs**. Run against the daily record, this means about 22 rakings a year and halves the loss. On days at the export limit raking earns no energy, but it should still be done before the debris loss reaches about 1.5 ft: at full flow the water pressure at the top of the pipe at AV-2 is only about 2.5 ft, and heavy debris could let air in.

#### 4. The lining request, CR-27-03

Mr. Reid is right that the station makes less from the river than it did, and his arithmetic follows from the test report as issued. The figures he was given do not hold:

**Table 4. From 469 MWh to 26 MWh**

| **Change made**                  | **MWh a year** | **Reason**                                                                                                                                                           |
|----------------------------------|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| As filed                         | 469            | Roughness coefficient C from 90 to 140, at full load every hour of the year                                                                                          |
| True flow                        | 404            | C today is 98, the same as in 2016. The 27% rise disappears                                                                                                          |
| Actual daily flows               | 123            | The station averages about half of full load                                                                                                                         |
| Export limit                     | 65             | At full load the controller holds 3,750 kW, so recovered head earns nothing                                                                                          |
| **C achievable in riveted pipe** | **26**         | A C of 140 is for smooth pipe. A 1/8 in lining follows the 1/2 in plate edges every 7 ft and the 7/8 in rivet heads. I use 110, the usual value for new riveted pipe |

Even at the contractor’s C of 140 the gain is 65 MWh a year. The work also needs the pipe empty for nine weeks. In the driest nine weeks of these three years the station still made 963 MWh. I would look again if the next test shows the riveted pipe losing over 10% more than in 2016. Recoating to protect the steel should be planned separately, on the evidence of plate thickness.

#### 5. What to do, and in what order

The outage of 14 to 25 September is needed only for work inside the pipe. Everything else can go ahead with the station running.

**Table 5. Recommended program**

|     | **Action**                                                                                                                                                                                                                                                                                                                                                               | **When**                    |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| 1   | **Reset the notch to 23 cfs**, once Ms. Edwards has confirmed the settings and the Bypass Gage rating check is done. Set it by the gage, and review it after every gate inspection.                                                                                                                                                                                      | June                        |
| 2   | **Correct FM-1.** Set Pipe ID to 108.00 in. Check it against the river gages. Correct the record back to 18 August 2021.                                                                                                                                                                                                                                                 | June                        |
| 3   | **Reopen AV-2.** Open its 6 in gate valve slowly at steady load with a crew present. The fault was a drip, which does no harm in summer. If water runs freely, close it and go straight to the rebuild. Check success from the surge tank: at 250 cfs it should rise about 3.4 ft.                                                                                       | June                        |
| 4   | **Start raking at the trigger** in section 3.                                                                                                                                                                                                                                                                                                                            | June                        |
| 5   | **Rebuild AV-2** (float and seat). Repair the heat tape and insulate, so that ice does not cause it to be shut again. The gate valve below it holds, so the pipe can stay full. **It must be working before the pipe is drained on 14 September.**                                                                                                                       | By end of August            |
| 6   | **Gate 2 seals and sill grout**, behind stoplogs, four days. **Raise the notch to 28 cfs before the stoplogs go in.** At 23 cfs with the leak stopped, only about 28 cfs would pass, below the license minimum.                                                                                                                                                          | July or August, at low flow |
| 7   | **In the outage:** inspect the AV-2 nozzle and gate valve from inside, and replace the gate valve if it does not seal. Measure plate thickness and recoat the rusted crown, STA 24+40 to 25+25. Tape the bore at FM-1. Survey plate thickness and coating in the riveted pipe, including the two weeping rivets at STA 9+35. Refill slowly and see both air valves vent. | 14 to 25 September          |
| 8   | **If gate 2 is not yet done,** set the notch to 18 cfs for the winter, and back to 23 on 1 April.                                                                                                                                                                                                                                                                        | 1 December                  |
| 9   | **Repeat the tap readings** at about 250 and 500 cfs to confirm the result.                                                                                                                                                                                                                                                                                              | After the outage            |

**Safety point.** AV-2 also lets air in when the pipe drains. In September 2023 the pipe was drained with AV-2 shut off. That should not be repeated, because vacuum could buckle the 3/8 in welded shell. If AV-2 is not working by 14 September, do not drain the pipe until another way to admit air at the high point is in place.

#### 6. License points for Compliance

| **Article**                  | **Point**                                                                                                                                                                                                 | **Needed**                                                            |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| 406, turbine flow            | FM-1 has recorded 10.8% below true flow since 18 August 2021. I have not seen the filed reports. If they used FM-1, those covering 2021 to 2025 are in error.                                             | Corrected records to be submitted                                     |
| 406, gage checks             | Both ratings must be measured at least once in two years. The last checks logged were 11 June 2024 (below tailrace) and 12 June 2024 (Bypass Gage). The log I have, to 19 May 2026, shows none since.     | **Due now.** Confirm or arrange at once                               |
| 403 and 404, minimum flow    | Lowest daily mean in the three years was 43 cfs, so there is room to reduce. Compliance is hourly, and I had only daily means. The hourly record should be watched after each change.                     | Record each notch change. Report any hour below 30 cfs within 10 days |
| 405, fish passage            | Notch stays at 23 cfs or more from 1 April to 30 November, against a minimum of 20. Below that only from December to March.                                                                               | None, if the settings are kept                                        |
| 403, 405 and 407, past event | On 27 August 2025 the notch was shut for 90 minutes and the Bypass Gage settled at 15.2 cfs. The State agency had agreed. I have seen no notice to the Commission.                                        | Confirm the 10-day notice was given                                   |
| 401, 402, 408                | Run-of-river operation is not affected: the same water reaches the river below the tailrace. No pond drawdown is planned. Rack velocity at 540 cfs is 1.4 ft/s on the gross area, against a limit of 2.5. | None                                                                  |

#### 7. Assumptions and limits

- An average year is the mean of water years 2023 to 2025. The two-week inspection outage of September 2023 (about 466 MWh) is left out, because the pipe was empty.

- Each loss is costed by itself. The recommended items add to 931 MWh singly and 929 done together; the lining is in neither. I judge the cost figures good to about 10%. The rack and lining recoveries depend more on judgment.

- Gate leakage is taken as steady at the August 2025 figures, and as no more than 1 cfs at gate 2 after repair, as the inspector advises.

- The 3 cfs margin, the 0.4 ft raking trigger and the lined C of 110 are my choices. Each is one cell in the workbook and can be changed.

- Station levels showed offsets of up to 0.3 ft with the units shut. They have been removed. Short gaps in the records were filled as the workbook states.
