# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Well\_6\_Calculations.xlsx

[Open the file](output/Well_6_Calculations.xlsx) · Excel workbook, 956 KB

**Sheet: Summary**

| Well 6 design: answers and checks |   |   |   |
|---|---|---|---|
| Heronwood Resort Utilities, Eastside Wellfield. Everything here is a live link. Values follow the blue cells on the Inputs and Scenarios tabs. |   |   |   |
| Design | Value | Unit | Worked out on |
| Count on from Well 6 | 1200 | gpm | Demand |
| Finished depth | 420 | ft bls | WellBuild, Log, WaterQuality |
| 16 in casing seat | 260 | ft bls | WellBuild |
| 24 in surface casing seat | 70 | ft bls | WellBuild |
| Share of the test hole the finished well keeps | 0.5241 |   | Log, PumpTest |
| Drawdown at 1,200 gpm, finished well | 45.2634 | ft | PumpTest |
| Well 6 design static el, 2046 | 25.7 | ft | Levels |
| Worst pumping level at 1,200 gpm | 99.1018 | ft bls | Scenarios run A1 |
| Bowl head, Well 4 out | 180.31 | ft | Scenarios run F1 |
| Bowl head, all on | 195.339 | ft | Scenarios run A1 |
| Pump | 12MC, 4 stage |   | PumpSelect |
| Speed at those two duties | 55.0 and 56.5 | Hz | PumpSelect |
| Highest brake hp at 1,200 gpm | 71.8563 | hp | PumpSelect |
| Highest brake hp at 60 Hz | 89.57 | hp | PumpSelect |
| Motor | 100 | hp | PumpSelect |
| Top of bowls | 125.7 | ft bls | PumpSelect |
| Top of casing | 73.6 | ft el | WellBuild |
| Raw water needed, 2046 maximum day | 3550.97 | gpm | Demand |
| Firm capacity with Well 6 at 1,200 | 3570.94 | gpm | Demand |
| Firm capacity with Well 6 at 60 Hz | 3710.17 | gpm | Demand |
| Net gain to the system on a maximum day | 726.09 | gpm | Demand |
| Checks |   |   |   |
| Check | Result |   | Detail |
| Solver balanced in every run (error under 0.05 ft) | OK |   | Largest error 0.0022 ft |
| Model agrees with SCADA within 2 percent, every well | OK |   | Largest well error 0.9% |
| Firm capacity covers the 2046 maximum day | OK |   | Margin 20 gpm at 1,200; 159 gpm at 60 Hz |
| Brake hp within a 100 hp motor at any flow | OK |   | 90 hp |
| Speed 45 to 60 Hz at every normal duty | OK |   | 50.2 to 56.5 Hz at 1,200 gpm |
| Bowls 20 ft below worst pumping level | OK |   | 26.6 ft at 1,200 gpm |
| Bowls hang inside the 16 in casing | OK |   |   |
| Flowmeter in casing agrees with the pump rate | OK |   | 0.998 of 520 gpm |
| Duty heads add up from their parts | OK |   |   |
| 2046 average day inside the 3.20 mgd permit | OK |   | 3.07 mgd |
| How much could go wrong (Well 4 out, 2046) |   |   |   |
| If this happens | Total at 1,200 gpm | Total at 60 Hz | Against the need |
| Wells 1-5 bowls worn 5 percent | 3437.7 | 3579.76 | Met by turning Well 6 up |
| Main J5-J4 rougher, C 90 | 3534.84 | 3655.37 | Met by turning Well 6 up |
| Water 3.2 ft lower (the P reading taken as real) | 3508.24 | 3641.39 | Met by turning Well 6 up |
| Finished well 25 percent worse than predicted | 3570.94 | 3676.31 | Met at 1,200 gpm |
| Finished well at fitted values (less well loss) | 3570.94 | 3721.79 | Met at 1,200 gpm |
| S1 to S4 all at once | 3333.48 | 3421.03 | SHORT by 130 gpm even at 60 Hz |
| Tabs |   |   |   |
| Inputs, PumpCurves | Source data |   |   |
| Levels | Design water level |   |   |
| Log | Flowmeter: which zones make the water |   |   |
| PumpTest | Test hole, then finished well |   |   |
| Demand | Firm capacity |   |   |
| Scenarios, Solver | Wellfield model and its runs |   |   |
| PumpSelect, QuoteCheck | Pump, motor, setting; Sunland quote |   |   |
| WellBuild | Casing, cement, elevations |   |   |
| WaterQuality | Chloride and TDS |   |   |
| Assumptions | What to check before sealing |   |   |

**Sheet: Inputs**

| Inputs: every number taken from the folder, with its source |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue on cream = typed in from a source document or a design choice. Black = formula. Change a blue cell and everything downstream follows. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Wells (Eastside\_wellfield\_data.xlsx, Wells tab; Well 6 from TH-6 report and PumpTest tab) |   |   |   |   |   |   |   |   |   |   |   |
| Well | East (ft) | North (ft) | Ground el (ft) | Static el, 14 Oct 2026, all off (ft) | B (ft/gpm) | C (ft/gpm²) | Permit nameplate (gpm) | Lateral L (ft) | Lateral ID (in) | Lateral C | Note |
| Well 1 | 0 | 0 | 66.8 | 38.9 | 0.0245 | 0 | 1000 | 140 | 10 | 105 |   |
| Well 2 | 1150 | 820 | 67.4 | 38.6 | 0.041 | 0 | 750 | 610 | 8 | 95 | Retired once Well 6 is in service |
| Well 3 | 1500 | -350 | 68.1 | 38.5 | 0.0232 | 0 | 1200 | 220 | 10 | 105 |   |
| Well 4 | 3300 | -150 | 68.7 | 38 | 0.0168 | 0 | 1600 | 160 | 12 | 120 |   |
| Well 5 | 4650 | 600 | 68.4 | 37.6 | 0.0218 | 0 | 1200 | 250 | 10 | 120 |   |
| Well 6 | 5300 | -900 | 69.2 | 37.5 | 0.0273 | 0 | 1600 | 1180 | 12 | 135 | Static, B and C are for the FINISHED well (260 to 420 ft), not the test hole |
| 2. Raw water main (same file, Raw water piping tab) |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Length (ft) | ID (in) | C |   |   |   |   |   |   |   |   |
| J5 to J4 | 1460 | 12 | 105 | 1984 ductile iron, no replacement in the 10-year plan |   |   |   |   |   |   |   |
| J4 to J3 | 1890 | 16 | 110 |   |   |   |   |   |   |   |   |
| J3 to J1 | 1560 | 16 | 100 |   |   |   |   |   |   |   |   |
| J1 to aerator | 720 | 20 | 110 |   |   |   |   |   |   |   |   |
| 3. Constants and criteria |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Source / reason |   |   |   |   |   |   |   |   |
| Aerator water surface el (free discharge) | 106 | ft | Wellfield data, piping tab |   |   |   |   |   |   |   |   |
| Station loss at 1,000 gpm (column, head, meter, valves), varies as Q² | 5 | ft | Wellfield data, piping tab. New wells get the Well 4 assembly |   |   |   |   |   |   |   |   |
| Transmissivity, Wells 1 to 5 interval (about 230 to 430 ft) | 11000 | ft²/day | TH-6 report, section 7 |   |   |   |   |   |   |   |   |
| Leakance | 0.0002 | 1/day | TH-6 report, section 7 |   |   |   |   |   |   |   |   |
| 1 gpm in cubic feet per day | 192.5 | ft³/d | Unit conversion |   |   |   |   |   |   |   |   |
| Leakage factor B = sqrt(T / leakance) | 7416.2 | ft | Hantush-Jacob |   |   |   |   |   |   |   |   |
| Ground elevation at Well 6 | 69.2 | ft | Site survey and TH-6 report |   |   |   |   |   |   |   |   |
| TH-6 measuring point elevation | 71.3 | ft | Site survey and transducer file |   |   |   |   |   |   |   |   |
| Base flood elevation (1 percent) | 70.6 | ft | Site survey note 3 |   |   |   |   |   |   |   |   |
| Highest observed water, Hurricane Ian 2022 | 70.1 | ft | Site survey note 4 |   |   |   |   |   |   |   |   |
| Plant use, share of raw water | 0.03 |   | K. Ivanova email 12 Nov. Goes to sewer |   |   |   |   |   |   |   |   |
| Bowls below worst pumping level | 20 | ft | K. Ivanova email 12 Nov |   |   |   |   |   |   |   |   |
| Largest motor the feeder, transformer and generator carry | 100 | hp | S. Rahman email 13 Nov |   |   |   |   |   |   |   |   |
| Lowest normal running frequency | 45 | Hz | S. Rahman email 13 Nov |   |   |   |   |   |   |   |   |
| Highest running frequency | 60 | Hz | S. Rahman email 13 Nov |   |   |   |   |   |   |   |   |
| Motor speed at 60 Hz | 1770 | rpm | S. Rahman email 13 Nov |   |   |   |   |   |   |   |   |
| Regional decline, 2026 to 2046 | 2.4 | ft | CUP 3487-11, section 4. Excludes our own wells |   |   |   |   |   |   |   |   |
| DESIGN FLOW, Well 6 | 1200 | gpm | Design choice. See Summary and Demand |   |   |   |   |   |   |   |   |
| Casing seat, Well 6 | 260 | ft bls | Design choice. See WellBuild |   |   |   |   |   |   |   |   |
| Finished depth, Well 6 | 420 | ft bls | Design choice. See WellBuild |   |   |   |   |   |   |   |   |
| Final casing OD | 16 | in | Design choice; matches permit |   |   |   |   |   |   |   |   |
| Final casing wall | 0.375 | in | Design choice |   |   |   |   |   |   |   |   |
| Pump column length below discharge head | 130 | ft | Design choice: thirteen 10 ft joints |   |   |   |   |   |   |   |   |
| Top of 16 in casing, el | 73.6 | ft | WellBuild section 1 |   |   |   |   |   |   |   |   |
| 4. Interference coefficients, ft of drawdown per gpm = 192.5 K0(r/B) / (2 pi T). Steady state, because levels hold within two days (report section 7) |   |   |   |   |   |   |   |   |   |   |   |
| Distance between wells (ft) | Well 1 | Well 2 | Well 3 | Well 4 | Well 5 | Well 6 |   |   |   |   |   |
| Well 1 | 0 | 1412.41 | 1540.29 | 3303.41 | 4688.55 | 5375.87 |   |   |   |   |   |
| Well 2 | 1412.41 | 0 | 1221.23 | 2358.69 | 3506.91 | 4492.32 |   |   |   |   |   |
| Well 3 | 1540.29 | 1221.23 | 0 | 1811.08 | 3290.14 | 3839.6 |   |   |   |   |   |
| Well 4 | 3303.41 | 2358.69 | 1811.08 | 0 | 1544.34 | 2136 |   |   |   |   |   |
| Well 5 | 4688.55 | 3506.91 | 3290.14 | 1544.34 | 0 | 1634.78 |   |   |   |   |   |
| Well 6 | 5375.87 | 4492.32 | 3839.6 | 2136 | 1634.78 | 0 |   |   |   |   |   |
| Drawdown at row well per gpm at column well | Well 1 | Well 2 | Well 3 | Well 4 | Well 5 | Well 6 |   |   |   |   |   |
| Well 1 | 0 | 0.005 | 0.0048 | 0.0028 | 0.0021 | 0.0018 |   |   |   |   |   |
| Well 2 | 0.005 | 0 | 0.0054 | 0.0037 | 0.0027 | 0.0021 |   |   |   |   |   |
| Well 3 | 0.0048 | 0.0054 | 0 | 0.0044 | 0.0029 | 0.0025 |   |   |   |   |   |
| Well 4 | 0.0028 | 0.0037 | 0.0044 | 0 | 0.0048 | 0.0039 |   |   |   |   |   |
| Well 5 | 0.0021 | 0.0027 | 0.0029 | 0.0048 | 0 | 0.0046 |   |   |   |   |   |
| Well 6 | 0.0018 | 0.0021 | 0.0025 | 0.0039 | 0.0046 | 0 |   |   |   |   |   |
| Hazen-Williams: h = 10.44 L Q^1.852 / (C^1.852 D^4.8704), h and L in ft, Q in gpm, D in inches. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Levels**

| Design water level: how low the aquifer gets on a 2046 dry-season maximum day |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| District well OR-1142 carries 24 years of record. It is tied to Well 6 by the one morning when both were read with all our wells off (14 Oct 2026). |   |   |   |   |   |   |   |
| Step | Unit | Value | Where it comes from | OR-1142 record |   |   |   |
| Lowest clean OR-1142 reading, 2003 to 2026 | ft | 31.9 | Minimum of column I, which leaves out readings marked P (May 2019, 28.7 ft: a nearby well was pumping) | Date | Level (ft NAVD88) | Remark | Clean reading |
| Date of that reading |   | 2012-05-12 | End of the dry season, when our maximum days also fall (Easter to Memorial Day) | 2003-01-19 | 38.4 |   | 38.4 |
| OR-1142 on 14 Oct 2026 | ft | 41.3 | District record, same day as the all-wells-off levels | 2003-02-14 | 37.1 |   | 37.1 |
| Level change, 14 Oct 2026 to worst dry season | ft | -9.4 |   | 2003-03-15 | 37.3 |   | 37.3 |
| Further regional decline to 2046 | ft | -2.4 | CUP staff report, section 4 | 2003-04-11 | 35.6 |   | 35.6 |
| Total change applied to every well's 14 Oct static | ft | -11.8 |   | 2003-05-10 | 34.8 |   | 34.8 |
| Shut-in level of the upper zone at TH-6, below MP | ft | 33.8 | Packer tests PT-1 and PT-2 (both 33.8 ft) | 2003-06-09 | 36.1 |   | 36.1 |
| Well 6 static el, 14 Oct 2026, FINISHED well | ft | 37.5 | Uses the packer reading, not the open hole. The open hole read higher because the salty zone below was holding it up | 2003-07-11 | 37.7 |   | 37.7 |
| Open-hole static el that morning (do not use) | ft | 38.5717 | Transducer. About 1 ft too high for the finished well | 2003-08-15 | 39.2 |   | 39.2 |
| WELL 6 DESIGN STATIC EL, 2046 dry season | ft | 25.7 |   | 2003-09-12 | 41.1 |   | 41.1 |
| Same, depth below land surface | ft | 43.5 |   | 2003-10-14 | 40 |   | 40 |
| Highest OR-1142 reading (sets the low-head check) | ft | 43 | Used with no regional decline for the lowest pump speed | 2003-11-14 | 39.3 |   | 39.3 |
| Lowest reading if the P reading were kept | ft | 28.7 | For information. It would lower the design level 3.2 ft; run as sensitivity S3 | 2003-12-11 | 38.8 |   | 38.8 |
|   |   |   |   | 2004-01-17 | 39.7 |   | 39.7 |
|   |   |   |   | 2004-02-09 | 39.2 |   | 39.2 |
|   |   |   |   | 2004-03-15 | 38.2 |   | 38.2 |
|   |   |   |   | 2004-04-12 | 37.7 |   | 37.7 |
|   |   |   |   | 2004-05-20 | 36.5 |   | 36.5 |
|   |   |   |   | 2004-06-16 | 38.1 |   | 38.1 |
|   |   |   |   | 2004-07-19 | 39.8 |   | 39.8 |
|   |   |   |   | 2004-08-20 | 42 |   | 42 |
|   |   |   |   | 2004-09-15 | 42.7 |   | 42.7 |
|   |   |   |   | 2004-10-12 | 42.5 |   | 42.5 |
|   |   |   |   | 2004-11-20 | 40.9 |   | 40.9 |
|   |   |   |   | 2004-12-20 | 40.7 |   | 40.7 |
|   |   |   |   | 2005-01-15 | 38.3 |   | 38.3 |
|   |   |   |   | 2005-02-16 | 38 |   | 38 |
|   |   |   |   | 2005-03-16 | 37.5 |   | 37.5 |
|   |   |   |   | 2005-04-16 | 36.2 |   | 36.2 |
|   |   |   |   | 2005-05-18 | 35.9 |   | 35.9 |
|   |   |   |   | 2005-06-12 | 37.5 |   | 37.5 |
|   |   |   |   | 2005-07-18 | 39.4 |   | 39.4 |
|   |   |   |   | 2005-08-13 | 40.3 |   | 40.3 |
|   |   |   |   | 2005-09-12 | 41.4 |   | 41.4 |
|   |   |   |   | 2005-10-16 | 40.9 |   | 40.9 |
|   |   |   |   | 2005-11-09 | 39.8 |   | 39.8 |
|   |   |   |   | 2005-12-15 | 39.9 |   | 39.9 |
|   |   |   |   | 2006-01-18 | 39 |   | 39 |
|   |   |   |   | 2006-02-17 | 37.9 |   | 37.9 |
|   |   |   |   | 2006-03-13 | 37.8 |   | 37.8 |
|   |   |   |   | 2006-04-10 | 36.4 |   | 36.4 |
|   |   |   |   | 2006-05-12 | 35.4 |   | 35.4 |
|   |   |   |   | 2006-06-19 | 36.7 |   | 36.7 |
|   |   |   |   | 2006-07-19 | 38.7 |   | 38.7 |
|   |   |   |   | 2006-08-11 | 40.1 |   | 40.1 |
|   |   |   |   | 2006-09-11 | 41.2 |   | 41.2 |
|   |   |   |   | 2006-10-15 | 40.6 |   | 40.6 |
|   |   |   |   | 2006-11-16 | 40.2 |   | 40.2 |
|   |   |   |   | 2006-12-17 | 39.4 |   | 39.4 |
|   |   |   |   | 2007-01-11 | 37.9 |   | 37.9 |
|   |   |   |   | 2007-02-09 | 37.2 |   | 37.2 |
|   |   |   |   | 2007-03-11 | 36.4 |   | 36.4 |
|   |   |   |   | 2007-04-12 | 33.9 |   | 33.9 |
|   |   |   |   | 2007-05-18 | 32.4 |   | 32.4 |
|   |   |   |   | 2007-06-12 | 33.2 |   | 33.2 |
|   |   |   |   | 2007-07-20 | 38 |   | 38 |
|   |   |   |   | 2007-08-10 | 39 |   | 39 |

… (231 more rows in the original file)

(1 chart on this sheet)

**Sheet: Log**

| Geophysical log and flowmeter reduction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flow = line-speed-corrected velocity x hole area from the caliper. Net flow (pumped minus static) shows how much each zone gives, with the natural upflow taken out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth (ft bls) | Caliper (in) | Gamma (API) | Res (ohm-m) | Fluid cond (uS/cm) | Temp (F) | Spinner static (ft/min) | Spinner pumped (ft/min) | Bore dia (in) | Area (ft²) | Static flow (gpm) | Pumped flow (gpm) | Net flow (gpm) | Reamed bore (in) |   |   |
| 20 | 17.85 | 19.4 | 62.26 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Temporary casing seat (ft bls) | 232 |
| 20.5 | 17.85 | 19.19 | 63.52 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Temporary casing ID (in) | 13.25 |
| 21 | 17.71 | 18.19 | 62.82 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Pump rate during log (gpm) | 520 |
| 21.5 | 17.7 | 17.47 | 62.44 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 22 | 17.79 | 18.19 | 62.25 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Flow at quiet stations between the fractures |   |
| 22.5 | 18.06 | 16.94 | 64.44 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Station | From (ft) |
| 23 | 18.35 | 17.33 | 60.57 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | In temporary casing | 135 |
| 23.5 | 18.71 | 18.05 | 60.11 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Hard limestone (casing seat) | 253 |
| 24 | 18.91 | 17.59 | 57.54 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Below 268-288 fracture | 290 |
| 24.5 | 19.06 | 16.1 | 54.99 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Below 300-322 fracture | 324 |
| 25 | 19.18 | 15.01 | 53.6 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Below 342-356 fracture | 358 |
| 25.5 | 19.22 | 15.6 | 54.13 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Dense dolostone, whole bed | 420 |
| 26 | 19.47 | 15.16 | 55.31 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Below 480-496 cavern | 498 |
| 26.5 | 19.59 | 16 | 58.05 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Below 556-570 fracture | 573 |
| 27 | 19.66 | 18.36 | 60.57 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 27.5 | 19.78 | 18.32 | 57.68 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 28 | 19.77 | 15.68 | 60.54 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | What each interval gives (difference between stations) |   |
| 28.5 | 19.78 | 16.49 | 59.26 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Interval | Net flow (gpm) |
| 29 | 19.88 | 16.65 | 60.25 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | 232 to 260: friable sand-maker, to be cased off | 13.1162 |
| 29.5 | 20.05 | 15.79 | 60.1 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | 268 to 288 fracture | 93.4568 |
| 30 | 20.27 | 17.38 | 62.83 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | 300 to 322 fracture | 62.5173 |
| 30.5 | 20.35 | 18.03 | 62.16 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | 342 to 356 fracture | 53.8023 |
| 31 | 20.42 | 16.65 | 62.88 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | 398 to 412 fracture | 62.4457 |
| 31.5 | 20.32 | 16.29 | 62.82 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | 480 to 496 cavern (salty) | 160.438 |
| 32 | 20.4 | 17.08 | 63.32 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | 556 to 570 fracture (salty) | 73.8135 |
| 32.5 | 20.44 | 17.48 | 64.43 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 33 | 20.55 | 20.06 | 60.58 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | FINISHED WELL, 260 to 420 ft | 272.222 |
| 33.5 | 20.66 | 21.08 | 61.95 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Plugged off, below 420 ft | 234.251 |
| 34 | 20.76 | 19.61 | 63.16 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Check: casing flow / pump rate | 0.9984 |
| 34.5 | 20.74 | 19.49 | 62.49 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 35 | 20.77 | 18.2 | 65.74 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Natural upflow through the open hole |   |
| 35.5 | 20.77 | 16.49 | 65.54 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Upflow in the dense bed, no pumping (gpm) | 38.1005 |
| 36 | 20.66 | 16.7 | 61.82 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Days open, 17 Oct 2026 to plugging | 86 |
| 36.5 | 20.57 | 19.45 | 60.34 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Salty water moved up (million gal) | 4.7184 |
| 37 | 20.79 | 18.13 | 58.37 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 | Assumes plugging starts 11 Jan 2027 |   |
| 37.5 | 20.85 | 17.1 | 57.78 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 38 | 21 | 17.98 | 58.12 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 38.5 | 20.75 | 19 | 59.17 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 39 | 20.65 | 18.35 | 61.72 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 39.5 | 20.42 | 19.32 | 62.29 |   |   |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 40 | 20.59 | 20.48 | 60.32 | 471.92 | 74.11 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 40.5 | 20.64 | 20.19 | 67.56 | 480.98 | 74.14 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 41 | 20.87 | 19.86 | 68.37 | 478.48 | 74.13 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 41.5 | 20.94 | 18.83 | 63.68 | 484.62 | 74.13 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 42 | 20.79 | 18.64 | 68.18 | 480.54 | 74.16 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 42.5 | 20.64 | 20.11 | 67.35 | 483.2 | 74.17 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 43 | 20.46 | 21.02 | 64.71 | 477.5 | 74.12 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 43.5 | 20.46 | 21.19 | 62.67 | 480.67 | 74.11 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 44 | 20.46 | 22.25 | 62.21 | 482.35 | 74.14 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 44.5 | 20.48 | 22.08 | 58.81 | 481.99 | 74.12 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 45 | 20.35 | 21.06 | 59.08 | 476.83 | 74.14 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 45.5 | 20.41 | 20.61 | 57.22 | 475.69 | 74.14 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 46 | 20.44 | 18.57 | 58.73 | 472.75 | 74.16 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 46.5 | 20.45 | 19.2 | 60.4 | 471.13 | 74.18 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 47 | 20.24 | 19.5 | 62.19 | 471.02 | 74.19 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 47.5 | 20.17 | 18.47 | 61.27 | 475.9 | 74.14 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |
| 48 | 20.12 | 17.99 | 61.32 | 486.01 | 74.14 |   |   | 13.25 | 0.9575 |   |   |   | 30 |   |   |

… (1,140 more rows and more columns in the original file)

**Sheet: PumpTest**

| TH-6 pumping test reduction, then conversion to the finished well |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Step 1: turn psi into depth to water, checked by tape. Step 2: fit the test hole. Step 3: keep only the part of the aquifer the finished well will tap. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Probe calibration against the tape |   |   |   |   |   |   |   | Time (EDT) | Probe (psi) | Temp (F) | Flow (gpm) | Tape (ft) | Field note | Hours from 09:00 14 Oct | Depth to water below MP (ft) |
| Measuring point el (ft) |   |   | 71.3 |   |   |   |   | 2026-10-14 08:00 | 37.567 | 75.6 |   | 32.74 | All five Heronwood wells off since 06:00 13 Oct | -1 | 32.7287 |
| Probe depth below MP (ft) |   |   | 119.5 |   |   |   |   | 2026-10-14 08:10 | 37.563 | 75.5 |   |   |   | -0.8333 | 32.7379 |
| Tape reading | Probe (psi) | Tape (ft) | ft per psi |   |   |   |   | 2026-10-14 08:20 | 37.565 | 75.5 |   |   |   | -0.6667 | 32.7333 |
| 2026-10-14 08:00 | 37.567 | 32.74 | 2.3095 |   |   |   |   | 2026-10-14 08:30 | 37.569 | 75.6 |   |   |   | -0.5 | 32.7241 |
| 2026-10-14 08:50 | 37.579 | 32.68 | 2.3103 |   |   |   |   | 2026-10-14 08:40 | 37.56 | 75.7 |   |   |   | -0.3333 | 32.7449 |
| 2026-10-14 10:50 | 34.388 | 40.07 | 2.3098 |   |   |   |   | 2026-10-14 08:50 | 37.579 | 75.6 |   | 32.68 |   | -0.1667 | 32.701 |
| 2026-10-14 12:50 | 32.219 | 45.07 | 2.3101 |   |   |   |   | 2026-10-14 09:00 | 37.413 | 75.6 | 509 |   | Step 1 | 0 | 33.0844 |
| 2026-10-14 14:50 | 29.911 | 50.41 | 2.3099 |   |   |   |   | 2026-10-14 09:02 | 34.989 | 75.6 | 505 |   |   | 0.0333 | 38.6833 |
| 2026-10-14 16:50 | 27.444 | 56.11 | 2.3098 |   |   |   |   | 2026-10-14 09:04 | 34.895 | 75.6 | 505 |   |   | 0.0667 | 38.9004 |
| 2026-10-15 | 37.427 | 33.07 | 2.3093 |   |   |   |   | 2026-10-14 09:06 | 34.834 | 75.7 | 506 |   |   | 0.1 | 39.0413 |
| 2026-10-15 10:00 | 30.26 | 49.64 | 2.3087 |   |   |   |   | 2026-10-14 09:08 | 34.773 | 75.7 | 500 |   |   | 0.1333 | 39.1822 |
| 2026-10-15 15:00 | 29.746 | 50.77 | 2.3106 |   |   |   |   | 2026-10-14 09:10 | 34.753 | 75.5 | 502 |   |   | 0.1667 | 39.2284 |
| 2026-10-15 20:00 | 29.595 | 51.15 | 2.3095 |   |   |   |   | 2026-10-14 09:12 | 34.728 | 75.7 | 500 |   |   | 0.2 | 39.2862 |
| 2026-10-16 01:00 | 29.547 | 51.21 | 2.3112 |   |   |   |   | 2026-10-14 09:14 | 34.694 | 75.5 | 501 |   |   | 0.2333 | 39.3647 |
| 2026-10-16 08:50 | 29.472 | 51.46 | 2.3086 |   |   |   |   | 2026-10-14 09:16 | 34.676 | 75.6 | 501 |   |   | 0.2667 | 39.4063 |
| Conversion used, average (theory at 75.6 F is about 2.31) |   |   | 2.3098 |   |   |   |   | 2026-10-14 09:18 | 34.648 | 75.6 | 504 |   |   | 0.3 | 39.4709 |
|   |   |   |   |   |   |   |   | 2026-10-14 09:20 | 34.633 | 75.6 | 499 |   |   | 0.3333 | 39.5056 |
| B. Test hole, open 232 to 620 ft |   |   |   |   |   |   |   | 2026-10-14 09:22 | 34.616 | 75.6 | 500 |   |   | 0.3667 | 39.5449 |
| Open-hole static, average before pumping (ft below MP) |   |   | 32.7283 |   |   |   |   | 2026-10-14 09:24 | 34.599 | 75.7 | 500 |   |   | 0.4 | 39.5841 |
| End of step, last 24 minutes | From (hr) | To (hr) | Flow Q (gpm) | Drawdown s (ft) | s/Q (ft/gpm) | B Q + C Q² (ft) | Error (ft) | 2026-10-14 09:26 | 34.603 | 75.7 | 497 |   |   | 0.4333 | 39.5749 |
| Step 1 | 1.58 | 1.99 | 503.75 | 7.3472 | 0.0146 | 7.3716 | 0.0244 | 2026-10-14 09:28 | 34.595 | 75.6 | 508 |   |   | 0.4667 | 39.5934 |
| Step 2 | 3.58 | 3.99 | 802.167 | 12.3471 | 0.0154 | 12.3084 | -0.0387 | 2026-10-14 09:30 | 34.585 | 75.6 | 510 |   |   | 0.5 | 39.6165 |
| Step 3 | 5.58 | 5.99 | 1097.67 | 17.6688 | 0.0161 | 17.6149 | -0.054 | 2026-10-14 09:32 | 34.558 | 75.5 | 509 |   |   | 0.5333 | 39.6788 |
| Step 4 | 7.58 | 7.99 | 1395.08 | 23.3074 | 0.0167 | 23.3756 | 0.0682 | 2026-10-14 09:34 | 34.558 | 75.7 | 505 |   |   | 0.5667 | 39.6788 |
|   |   |   |   |   |   |   |   | 2026-10-14 09:36 | 34.54 | 75.6 | 510 |   |   | 0.6 | 39.7204 |
| B after 2 hours, intercept of s/Q against Q (ft/gpm) |   |   | 0.0134 |   |   |   |   | 2026-10-14 09:38 | 34.533 | 75.7 | 503 |   |   | 0.6333 | 39.7366 |
| C, slope (ft/gpm²) |   |   | 0 |   |   |   |   | 2026-10-14 09:40 | 34.52 | 75.6 | 502 |   |   | 0.6667 | 39.7666 |
| 24-hour test, last 2 hours: flow (gpm) |   |   | 1101.75 |   |   |   |   | 2026-10-14 09:42 | 34.518 | 75.6 | 497 |   |   | 0.7 | 39.7712 |
| 24-hour test, last 2 hours: drawdown (ft) |   |   | 18.6649 |   |   |   |   | 2026-10-14 09:44 | 34.507 | 75.6 | 491 |   |   | 0.7333 | 39.7966 |
| B after 24 hours = (s - C Q²)/Q (ft/gpm) |   |   | 0.0143 |   |   |   |   | 2026-10-14 09:46 | 34.509 | 75.7 | 498 |   |   | 0.7667 | 39.792 |
|   |   |   |   |   |   |   |   | 2026-10-14 09:48 | 34.493 | 75.6 | 499 |   |   | 0.8 | 39.829 |
| C. How much of the aquifer the finished well keeps: three independent answers |   |   |   |   |   |   |   | 2026-10-14 09:50 | 34.495 | 75.6 | 502 |   |   | 0.8333 | 39.8243 |
| 1. Flowmeter: share from 260 to 420 ft (USED) |   |   | 0.5241 |   |   |   |   | 2026-10-14 09:52 | 34.484 | 75.6 | 504 |   |   | 0.8667 | 39.8497 |
| 2. Heads: the open hole sat between the two zones (upper 33.8, lower 31.4 ft below MP) | 31.4 | 33.8 | 0.5535 |   |   |   |   | 2026-10-14 09:54 | 34.477 | 75.7 | 503 |   |   | 0.9 | 39.8659 |
| 3. Transmissivity: Wells 1-5 zone (11,000) / whole test hole, from the curve fit in section E |   | 20400 | 0.5392 |   |   |   |   | 2026-10-14 09:56 | 34.474 | 75.6 | 505 |   |   | 0.9333 | 39.8728 |
| The flowmeter share is used because it alone leaves out the 232 to 260 ft interval that will be cased off. It is also the lowest of the three. |   |   |   |   |   |   |   | 2026-10-14 09:58 | 34.465 | 75.6 | 507 |   |   | 0.9667 | 39.8936 |
|   |   |   |   |   |   |   |   | 2026-10-14 10:00 | 34.452 | 75.6 | 502 |   |   | 1 | 39.9237 |
| D. Finished well, 260 to 420 ft |   |   |   |   |   |   |   | 2026-10-14 10:02 | 34.457 | 75.6 | 509 |   |   | 1.0333 | 39.9121 |
| Share kept, f |   |   | 0.5241 |   |   |   |   | 2026-10-14 10:04 | 34.451 | 75.6 | 504 |   |   | 1.0667 | 39.926 |
| Formation loss scales as 1/f, because the same aquifer loss applies to a smaller thickness |   |   |   |   |   |   |   | 2026-10-14 10:06 | 34.456 | 75.6 | 499 |   |   | 1.1 | 39.9144 |
| Well loss scales as 1/f². This assumes the turbulence is at the fractures, so it is the safe side; reaming should do better |   |   |   |   |   |   |   | 2026-10-14 10:08 | 34.453 | 75.6 | 507 |   |   | 1.1333 | 39.9213 |
| Design multiplier on B (1.00 = as computed) |   |   | 1 |   |   |   |   | 2026-10-14 10:10 | 34.436 | 75.6 | 503 |   |   | 1.1667 | 39.9606 |
| Design multiplier on C (1.00 = as computed) |   |   | 1 |   |   |   |   | 2026-10-14 10:12 | 34.452 | 75.5 | 499 |   |   | 1.2 | 39.9237 |
| Check on B from theory: 192.5 K0(rw/B)/(2 pi T), rw = 7.375 in |   |   | 0.0265 |   |   |   |   | 2026-10-14 10:14 | 34.44 | 75.6 | 502 |   |   | 1.2333 | 39.9514 |
|   |   |   |   |   |   |   |   | 2026-10-14 10:16 | 34.422 | 75.6 | 496 |   |   | 1.2667 | 39.9929 |
| B, finished well (ft/gpm) |   |   | 0.0273 |   |   |   |   | 2026-10-14 10:18 | 34.426 | 75.7 | 505 |   |   | 1.3 | 39.9837 |
| C, finished well (ft/gpm²) |   |   | 0 |   |   |   |   | 2026-10-14 10:20 | 34.427 | 75.6 | 503 |   |   | 1.3333 | 39.9814 |
| Drawdown from own pumping (ft) | 1,100 gpm | 1,200 gpm | 1,400 gpm | 1,600 gpm |   |   |   | 2026-10-14 10:22 | 34.4 | 75.5 | 505 |   |   | 1.3667 | 40.0438 |
| Finished well | 40.538 | 45.2634 | 55.2342 | 65.8984 |   |   |   | 2026-10-14 10:24 | 34.412 | 75.7 | 501 |   |   | 1.4 | 40.016 |
| Test hole (what the quote and the 1,600 gpm idea rest on) | 18.6307 | 20.6101 | 24.7118 | 29.0039 |   |   |   | 2026-10-14 10:26 | 34.411 | 75.6 | 502 |   |   | 1.4333 | 40.0184 |
| E. Curve fit run outside Excel (Python, SciPy least squares; Hantush-Jacob leaky aquifer, all steps superposed, plus C Q²) |   |   |   |   |   |   |   | 2026-10-14 10:28 | 34.418 | 75.6 | 498 |   |   | 1.4667 | 40.0022 |
| Result | Unit | Value |   |   |   |   |   | 2026-10-14 10:30 | 34.409 | 75.7 | 499 |   |   | 1.5 | 40.023 |
| Transmissivity of the whole open hole, 232 to 620 ft | ft²/day | 20400 |   |   |   |   |   | 2026-10-14 10:32 | 34.41 | 75.7 | 503 |   |   | 1.5333 | 40.0207 |
| r²S (effective radius squared x storativity) | ft² | 0 |   |   |   |   |   | 2026-10-14 10:34 | 34.392 | 75.6 | 503 |   |   | 1.5667 | 40.0622 |
| r/B |   | 0 |   |   |   |   |   | 2026-10-14 10:36 | 34.4 | 75.6 | 498 |   |   | 1.6 | 40.0438 |
| C | ft/gpm² | 0 |   |   |   |   |   | 2026-10-14 10:38 | 34.393 | 75.7 | 505 |   |   | 1.6333 | 40.0599 |
| Fitted static | ft below MP | 32.71 |   |   |   |   |   | 2026-10-14 10:40 | 34.4 | 75.6 | 504 |   |   | 1.6667 | 40.0438 |

… (593 more rows and more columns in the original file)

**Sheet: Demand**

| What the wells must deliver: firm capacity test |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Firm capacity = everything running except the largest well, with Well 2 gone. Raw water = finished water / (1 - plant use). |   |   |   |   |   |   |   |   |   |
| Year | Average day (mgd) | Maximum day (mgd) | Ratio | Raw needed, avg day (mgd) | Raw needed, max day (gpm) | Firm, as today with Well 2, no Well 6 (gpm) | Firm, Well 2 gone, no Well 6 (gpm) | Firm, with Well 6 at design flow (gpm) | Margin with Well 6 (gpm) |
| 2026 | 2.01 | 3.36 | 1.6716 | 2.0722 | 2405.5 | 3082.79 | 2717.13 | 3617.17 | 1211.67 |
| 2028 | 2.14 | 3.57 | 1.6682 | 2.2062 | 2555.84 | 3077.28 | 2712.66 | 3612.55 | 1056.71 |
| 2030 | 2.27 | 3.79 | 1.6696 | 2.3402 | 2713.34 | 3071.77 | 2708.2 | 3607.93 | 894.581 |
| 2032 | 2.36 | 3.94 | 1.6695 | 2.433 | 2820.73 | 3066.26 | 2703.73 | 3603.3 | 782.569 |
| 2035 | 2.54 | 4.24 | 1.6693 | 2.6186 | 3035.51 | 3058 | 2697.04 | 3596.37 | 560.858 |
| 2038 | 2.68 | 4.47 | 1.6679 | 2.7629 | 3200.17 | 3049.74 | 2690.34 | 3589.43 | 389.261 |
| 2040 | 2.77 | 4.62 | 1.6679 | 2.8557 | 3307.56 | 3044.23 | 2685.88 | 3584.81 | 277.25 |
| 2043 | 2.88 | 4.8 | 1.6667 | 2.9691 | 3436.43 | 3035.97 | 2679.18 | 3577.88 | 141.45 |
| 2046 | 2.98 | 4.96 | 1.6644 | 3.0722 | 3550.97 | 3027.7 | 2672.49 | 3570.94 | 19.9675 |
| Firm columns: Well 4 out, dry-season level, regional decline spread evenly from 2026 to 2046. |   |   |   |   |   |   |   |   |   |
| The 2046 test |   |   | First year short (straight line between forecast years) | Year |   |   |   |   |   |
| Raw water needed on the 2046 maximum day (gpm) | 3550.97 |   | Well 2 kept, no Well 6 | 2035.39 |   |   |   |   |   |
| Wells 1 + 3 + 5 together in run F1, Well 4 out (gpm) | 2370.94 |   | Well 2 gone, no Well 6 | 2029.94 |   |   |   |   |   |
| Their permit nameplate (gpm): what it would look like on paper | 3400 |   |   |   |   |   |   |   |   |
| Well 6 flow that just meets the need (gpm), between runs R1100 and F1 | 1171.45 |   |   |   |   |   |   |   |   |
| DESIGN FLOW (gpm) | 1200 |   |   |   |   |   |   |   |   |
| Firm total at design flow: Well 4 out (gpm) | 3570.94 |   |   |   |   |   |   |   |   |
| Firm total: Well 1 out | 3735.87 |   |   |   |   |   |   |   |   |
| Firm total: Well 3 out | 3816.98 |   |   |   |   |   |   |   |   |
| Firm total: Well 5 out | 3994.98 |   |   |   |   |   |   |   |   |
| Firm total: Well 6 out | 3695.63 |   |   |   |   |   |   |   |   |
| FIRM CAPACITY (smallest of the five) | 3570.94 |   |   |   |   |   |   |   |   |
| Margin at design flow (gpm) | 19.9675 |   |   |   |   |   |   |   |   |
| Firm capacity, finished water (mgd) | 4.9879 |   |   |   |   |   |   |   |   |
| Firm total with Well 6 at 60 Hz, Well 4 out (gpm): reserve in the pump | 3710.17 |   |   |   |   |   |   |   |   |
| Margin at 60 Hz (gpm) | 159.196 |   |   |   |   |   |   |   |   |
| Extra water the system gets from Well 6 on a maximum day, all running (gpm) | 726.09 |   |   |   |   |   |   |   |   |
| of which Well 5 gives back (gpm) | 249.571 |   |   |   |   |   |   |   |   |
| Average day raw in 2046 (mgd) against 3.20 allowed | 3.0722 |   |   |   |   |   |   |   |   |
| Highest month/average ratio the 3.95 mgd monthly limit allows in 2046 | 1.2857 |   |   |   |   |   |   |   |   |

**Sheet: Scenarios**

| Scenario table: inputs on the left (blue), answers from the Solver tab on the right |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one steady-state run of the whole wellfield. Change a blue cell and that run re-solves. Runs C1 to C6 prove the model against SCADA. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | What it is | W1 on | W2 on | W3 on | W4 on | W5 on | W6 on | OR-1142 level (ft) | Regional decline (ft) | Well 6 mode | Well 6 setpoint (gpm) | Bowl | Stages | Hz | Wells 1-5 bowl head factor |
| C1 | Calibration: SCADA 2026-05-12 07:15 | 1 | 1 | 1 | 1 | 1 | 0 | 35 | 0 |   |   |   |   |   | 1 |
| C2 | Calibration: SCADA 2026-05-12 22:40 | 1 | 0 | 1 | 1 | 1 | 0 | 35 | 0 |   |   |   |   |   | 1 |
| C3 | Calibration: SCADA 2026-05-13 03:30 | 1 | 0 | 1 | 0 | 1 | 0 | 35 | 0 |   |   |   |   |   | 1 |
| C4 | Calibration: SCADA 2026-08-17 14:00 | 1 | 1 | 1 | 1 | 1 | 0 | 40.6 | 0 |   |   |   |   |   | 1 |
| C5 | Calibration: SCADA 2026-08-18 01:45 | 0 | 0 | 1 | 1 | 0 | 0 | 40.6 | 0 |   |   |   |   |   | 1 |
| C6 | Calibration: SCADA 2026-10-21 10:30 | 1 | 0 | 1 | 1 | 1 | 0 | 41.2 | 0 |   |   |   |   |   | 1 |
| F1 | FIRM 2046: Well 4 out, Well 6 at design flow | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
| F2 | Firm check: Well 1 out | 0 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
| F3 | Firm check: Well 3 out | 1 | 0 | 0 | 1 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
| F5 | Firm check: Well 5 out | 1 | 0 | 1 | 1 | 0 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
| F6 | Firm check: Well 6 out | 1 | 0 | 1 | 1 | 1 | 0 | 31.9 | 2.4 |   |   |   |   |   | 1 |
| A1 | MAXIMUM DAY 2046: all five running, Well 6 at design flow | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
| R800 | System curve, Well 4 out, Well 6 at 800 | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 800 |   |   |   | 1 |
| R1000 | System curve, Well 4 out, Well 6 at 1,000 | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1000 |   |   |   | 1 |
| R1100 | System curve, Well 4 out, Well 6 at 1,100 | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1100 |   |   |   | 1 |
| R1400 | System curve, Well 4 out, Well 6 at 1,400 | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1400 |   |   |   | 1 |
| R1600 | System curve, Well 4 out, Well 6 at 1,600 | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1600 |   |   |   | 1 |
| X800 | System curve, all on, Well 6 at 800 | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | SET | 800 |   |   |   | 1 |
| X1000 | System curve, all on, Well 6 at 1,000 | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | SET | 1000 |   |   |   | 1 |
| X1400 | System curve, all on, Well 6 at 1,400 | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | SET | 1400 |   |   |   | 1 |
| X1600 | System curve, all on, Well 6 at 1,600 | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | SET | 1600 |   |   |   | 1 |
| P12MC4 | SELECTED PUMP: 12MC 4 stage at 60 Hz, Well 4 out | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12MC | 4 | 60 | 1 |
| Q12MC4 | SELECTED PUMP: 12MC 4 stage at 60 Hz, all on | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12MC | 4 | 60 | 1 |
| P12MC3 | One stage fewer: 12MC 3 stage at 60 Hz, Well 4 out | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12MC | 3 | 60 | 1 |
| Q12MC3 | One stage fewer: 12MC 3 stage at 60 Hz, all on | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12MC | 3 | 60 | 1 |
| P12HC3 | SUNLAND QUOTE PUMP: 12HC 3 stage at 60 Hz, Well 4 out | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12HC | 3 | 60 | 1 |
| Q12HC3 | SUNLAND QUOTE PUMP: 12HC 3 stage at 60 Hz, all on | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12HC | 3 | 60 | 1 |
| P14MC2 | 14 in bowl: 14MC 2 stage at 60 Hz, Well 4 out | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 14MC | 2 | 60 | 1 |
| Q14MC2 | 14 in bowl: 14MC 2 stage at 60 Hz, all on | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 14MC | 2 | 60 | 1 |
| L1 | Highest water, Well 6 alone at design flow (lowest head) | 0 | 0 | 0 | 0 | 0 | 1 | 43 | 0 | SET | 1200 |   |   |   | 1 |
| L2 | Highest water, Well 6 alone, 45 Hz (lowest flow) | 0 | 0 | 0 | 0 | 0 | 1 | 43 | 0 | CURVE |   | 12MC | 4 | 45 | 1 |
| S1a | Wells 1-5 bowls worn 5 percent: at design flow | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 0.95 |
| S1b | Wells 1-5 bowls worn 5 percent: 12MC 4 stage, 60 Hz | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12MC | 4 | 60 | 0.95 |
| S2a | Main J5-J4 rougher, C 90: at design flow | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
| S2b | Main J5-J4 rougher, C 90: 12MC 4 stage, 60 Hz | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12MC | 4 | 60 | 1 |
| S3a | Water 3.2 ft lower (the P reading taken as real): at design flow | 1 | 0 | 1 | 0 | 1 | 1 | 28.7 | 2.4 | SET | 1200 |   |   |   | 1 |
| S3b | Water 3.2 ft lower (the P reading taken as real): 12MC 4 stage, 60 Hz | 1 | 0 | 1 | 0 | 1 | 1 | 28.7 | 2.4 | CURVE |   | 12MC | 4 | 60 | 1 |
| S4a | Finished well 25 percent worse than predicted: at design flow | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
| S4b | Finished well 25 percent worse than predicted: 12MC 4 stage, 60 Hz | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12MC | 4 | 60 | 1 |
| S5a | Finished well at fitted values (less well loss): at design flow | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
| S5b | Finished well at fitted values (less well loss): 12MC 4 stage, 60 Hz | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | CURVE |   | 12MC | 4 | 60 | 1 |
| S6a | S1 to S4 all at once: at design flow | 1 | 0 | 1 | 0 | 1 | 1 | 28.7 | 2.4 | SET | 1200 |   |   |   | 0.95 |
| S6b | S1 to S4 all at once: 12MC 4 stage, 60 Hz | 1 | 0 | 1 | 0 | 1 | 1 | 28.7 | 2.4 | CURVE |   | 12MC | 4 | 60 | 0.95 |
| E1 | Today: no Well 6, Well 2 still on, Well 4 out, no decline | 1 | 1 | 1 | 0 | 1 | 0 | 31.9 | 0 |   |   |   |   |   | 1 |
| E2 | Same, 2046 levels | 1 | 1 | 1 | 0 | 1 | 0 | 31.9 | 2.4 |   |   |   |   |   | 1 |
| E3 | No Well 6, Well 2 gone, Well 4 out, no decline | 1 | 0 | 1 | 0 | 1 | 0 | 31.9 | 0 |   |   |   |   |   | 1 |
| E4 | Same, 2046 levels | 1 | 0 | 1 | 0 | 1 | 0 | 31.9 | 2.4 |   |   |   |   |   | 1 |
| E5 | With Well 6 at design flow, Well 4 out, no decline | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 0 | SET | 1200 |   |   |   | 1 |
| M1 | Idea for later: J5-J4 main replaced with 16 in, all on | 1 | 0 | 1 | 1 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
| M2 | Same, Well 4 out | 1 | 0 | 1 | 0 | 1 | 1 | 31.9 | 2.4 | SET | 1200 |   |   |   | 1 |
|   | Largest error in any run (ft) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calibration: model against SCADA (Eastside\_wellfield\_data.xlsx, SCADA snapshots) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Reading |   |   |   |   |   |   | Error 1 | Error 2 | Error 3 | Error 4 | Error 5 |   |   |   |
| C1 | 2026-05-12 07:15 |   |   |   |   |   |   | -0.0089 | -0.0015 | -0.0025 | -0.007 | -0.0051 |   |   |   |
| C2 | 2026-05-12 22:40 |   |   |   |   |   |   | -0.004 |   | 0.0016 | 0.0057 | -0.0031 |   |   |   |
| C3 | 2026-05-13 03:30 |   |   |   |   |   |   | 0.0027 |   | -0.0054 |   | -0.001 |   |   |   |
| C4 | 2026-08-17 14:00 |   |   |   |   |   |   | 0.0048 | -0.003 | -0.004 | -0.0012 | 0.0044 |   |   |   |

… (9 more rows and more columns in the original file)

**Sheet: Solver**

| Solver: twelve passes per run, each row one pass, all live formulas |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each running well must balance: pump head = lift from pumping level to aerator + station loss + pipe loss. Every pass moves each flow by 0.8 x error / slope. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns: Q = flow (gpm). m = flow in main, h = loss in main (ft). LS = lateral + station loss. PW = pumping level el. RH = bowl head required. PH = bowl head the pump makes. ER = PH - RH. SL = slope used for the next pass (ft/gpm). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C1:  Calibration: SCADA 2026-05-12 07:15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well 1 | Well 2 | Well 3 | Well 4 | Well 5 | Well 6 |   |   |   |   |   |   |   |   |   |
| On | 1 | 1 | 1 | 1 | 1 | 0 |   |   |   |   |   |   |   |   |   |
| Static el (ft) | 32.6 | 32.3 | 32.2 | 31.7 | 31.3 | 31.2 |   |   |   |   |   |   |   |   |   |
| Shutoff head (ft) | 152 | 142 | 166 | 194 | 178 | 0 |   |   |   |   |   |   |   |   |   |
| a (ft/gpm²) | 0.0001 | 0.0001 | 0 | 0 | 0.0001 | 0 |   |   |   |   |   |   |   |   |   |
| B (ft/gpm) | 0.0245 | 0.041 | 0.0232 | 0.0168 | 0.0218 | 0.0273 |   |   |   |   |   |   |   |   |   |
| C (ft/gpm²) | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Pass | Q 1 | Q 2 | Q 3 | Q 4 | Q 5 | Q 6 | Flow J5-J4 | Flow J4-J3 | Flow J3-J1 | Flow J1-Aer | Loss J5-J4 | Loss J4-J3 | Loss J3-J1 | Loss J1-Aer | LS 1 |
| 1 | 900 | 900 | 900 | 900 | 900 | 0 | 900 | 1800 | 3600 | 4500 | 4.5188 | 4.7722 | 16.9649 | 3.3465 | 5.103 |
| 2 | 801.033 | 591.073 | 826.475 | 1166.09 | 845 | 0 | 845 | 2011.09 | 3428.64 | 4229.67 | 4.0207 | 5.8602 | 15.4998 | 2.9837 | 4.057 |
| 3 | 783.393 | 450.092 | 822.222 | 1236.43 | 831.772 | 0 | 831.772 | 2068.2 | 3340.52 | 4123.91 | 3.9049 | 6.1721 | 14.77 | 2.847 | 3.8829 |
| 4 | 783.442 | 399.638 | 829.938 | 1262.9 | 831.298 | 0 | 831.298 | 2094.19 | 3323.77 | 4107.21 | 3.9008 | 6.3166 | 14.6332 | 2.8257 | 3.8834 |
| 5 | 784.377 | 384.365 | 833.83 | 1271.42 | 831.174 | 0 | 831.174 | 2102.6 | 3320.79 | 4105.17 | 3.8997 | 6.3636 | 14.609 | 2.8231 | 3.8925 |
| 6 | 784.778 | 380.084 | 835.241 | 1274 | 830.974 | 0 | 830.974 | 2104.97 | 3320.29 | 4105.07 | 3.898 | 6.3769 | 14.6049 | 2.823 | 3.8964 |
| 7 | 784.906 | 378.901 | 835.694 | 1274.75 | 830.844 | 0 | 830.844 | 2105.59 | 3320.18 | 4105.09 | 3.8969 | 6.3804 | 14.604 | 2.823 | 3.8977 |
| 8 | 784.943 | 378.574 | 835.834 | 1274.97 | 830.785 | 0 | 830.785 | 2105.75 | 3320.16 | 4105.1 | 3.8964 | 6.3813 | 14.6038 | 2.823 | 3.8981 |
| 9 | 784.953 | 378.483 | 835.876 | 1275.03 | 830.761 | 0 | 830.761 | 2105.79 | 3320.15 | 4105.1 | 3.8962 | 6.3815 | 14.6037 | 2.823 | 3.8982 |
| 10 | 784.956 | 378.458 | 835.888 | 1275.05 | 830.753 | 0 | 830.753 | 2105.8 | 3320.15 | 4105.11 | 3.8961 | 6.3816 | 14.6037 | 2.823 | 3.8982 |
| 11 | 784.957 | 378.451 | 835.892 | 1275.06 | 830.75 | 0 | 830.75 | 2105.81 | 3320.15 | 4105.11 | 3.8961 | 6.3816 | 14.6037 | 2.823 | 3.8982 |
| 12 | 784.957 | 378.449 | 835.893 | 1275.06 | 830.749 | 0 | 830.749 | 2105.81 | 3320.15 | 4105.11 | 3.8961 | 6.3816 | 14.6037 | 2.823 | 3.8982 |
| C2:  Calibration: SCADA 2026-05-12 22:40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well 1 | Well 2 | Well 3 | Well 4 | Well 5 | Well 6 |   |   |   |   |   |   |   |   |   |
| On | 1 | 0 | 1 | 1 | 1 | 0 |   |   |   |   |   |   |   |   |   |
| Static el (ft) | 32.6 | 32.3 | 32.2 | 31.7 | 31.3 | 31.2 |   |   |   |   |   |   |   |   |   |
| Shutoff head (ft) | 152 | 142 | 166 | 194 | 178 | 0 |   |   |   |   |   |   |   |   |   |
| a (ft/gpm²) | 0.0001 | 0.0001 | 0 | 0 | 0.0001 | 0 |   |   |   |   |   |   |   |   |   |
| B (ft/gpm) | 0.0245 | 0.041 | 0.0232 | 0.0168 | 0.0218 | 0.0273 |   |   |   |   |   |   |   |   |   |
| C (ft/gpm²) | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Pass | Q 1 | Q 2 | Q 3 | Q 4 | Q 5 | Q 6 | Flow J5-J4 | Flow J4-J3 | Flow J3-J1 | Flow J1-Aer | Loss J5-J4 | Loss J4-J3 | Loss J3-J1 | Loss J1-Aer | LS 1 |
| 1 | 900 | 0 | 900 | 900 | 900 | 0 | 900 | 1800 | 2700 | 3600 | 4.5188 | 4.7722 | 9.9578 | 2.2137 | 5.103 |
| 2 | 829.463 | 0 | 900.47 | 1263.6 | 895.587 | 0 | 895.587 | 2159.19 | 3059.66 | 3889.12 | 4.4779 | 6.6844 | 12.5529 | 2.5541 | 4.3454 |
| 3 | 804.489 | 0 | 876.65 | 1288.36 | 863.375 | 0 | 863.375 | 2151.74 | 3028.39 | 3832.87 | 4.1842 | 6.6417 | 12.3164 | 2.4861 | 4.0915 |
| 4 | 799.908 | 0 | 872.712 | 1299.42 | 855.743 | 0 | 855.743 | 2155.16 | 3027.87 | 3827.78 | 4.1159 | 6.6613 | 12.3125 | 2.48 | 4.0457 |
| 5 | 798.995 | 0 | 871.741 | 1302.9 | 853.417 | 0 | 853.417 | 2156.32 | 3028.06 | 3827.05 | 4.0952 | 6.668 | 12.3139 | 2.4791 | 4.0367 |
| 6 | 798.808 | 0 | 871.467 | 1303.96 | 852.682 | 0 | 852.682 | 2156.64 | 3028.11 | 3826.92 | 4.0887 | 6.6698 | 12.3143 | 2.479 | 4.0348 |
| 7 | 798.768 | 0 | 871.386 | 1304.29 | 852.451 | 0 | 852.451 | 2156.74 | 3028.12 | 3826.89 | 4.0866 | 6.6704 | 12.3144 | 2.479 | 4.0344 |
| 8 | 798.76 | 0 | 871.362 | 1304.39 | 852.378 | 0 | 852.378 | 2156.76 | 3028.13 | 3826.89 | 4.086 | 6.6705 | 12.3144 | 2.4789 | 4.0343 |
| 9 | 798.758 | 0 | 871.355 | 1304.42 | 852.356 | 0 | 852.356 | 2156.77 | 3028.13 | 3826.88 | 4.0858 | 6.6706 | 12.3144 | 2.4789 | 4.0343 |
| 10 | 798.758 | 0 | 871.353 | 1304.43 | 852.349 | 0 | 852.349 | 2156.77 | 3028.13 | 3826.88 | 4.0857 | 6.6706 | 12.3144 | 2.4789 | 4.0343 |
| 11 | 798.758 | 0 | 871.352 | 1304.43 | 852.346 | 0 | 852.346 | 2156.77 | 3028.13 | 3826.88 | 4.0857 | 6.6706 | 12.3144 | 2.4789 | 4.0343 |
| 12 | 798.758 | 0 | 871.352 | 1304.43 | 852.346 | 0 | 852.346 | 2156.78 | 3028.13 | 3826.88 | 4.0857 | 6.6706 | 12.3144 | 2.4789 | 4.0343 |
| C3:  Calibration: SCADA 2026-05-13 03:30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well 1 | Well 2 | Well 3 | Well 4 | Well 5 | Well 6 |   |   |   |   |   |   |   |   |   |
| On | 1 | 0 | 1 | 0 | 1 | 0 |   |   |   |   |   |   |   |   |   |
| Static el (ft) | 32.6 | 32.3 | 32.2 | 31.7 | 31.3 | 31.2 |   |   |   |   |   |   |   |   |   |
| Shutoff head (ft) | 152 | 142 | 166 | 194 | 178 | 0 |   |   |   |   |   |   |   |   |   |
| a (ft/gpm²) | 0.0001 | 0.0001 | 0 | 0 | 0.0001 | 0 |   |   |   |   |   |   |   |   |   |
| B (ft/gpm) | 0.0245 | 0.041 | 0.0232 | 0.0168 | 0.0218 | 0.0273 |   |   |   |   |   |   |   |   |   |
| C (ft/gpm²) | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Pass | Q 1 | Q 2 | Q 3 | Q 4 | Q 5 | Q 6 | Flow J5-J4 | Flow J4-J3 | Flow J3-J1 | Flow J1-Aer | Loss J5-J4 | Loss J4-J3 | Loss J3-J1 | Loss J1-Aer | LS 1 |
| 1 | 900 | 0 | 900 | 0 | 900 | 0 | 900 | 900 | 1800 | 2700 | 4.5188 | 1.3219 | 4.6994 | 1.2993 | 5.103 |
| 2 | 846.977 | 0 | 959.752 | 0 | 964.864 | 0 | 964.864 | 964.864 | 1924.62 | 2771.59 | 5.1404 | 1.5038 | 5.3197 | 1.3639 | 4.5279 |
| 3 | 831.847 | 0 | 968.474 | 0 | 973.974 | 0 | 973.974 | 973.974 | 1942.45 | 2774.29 | 5.2307 | 1.5302 | 5.4113 | 1.3663 | 4.37 |
| 4 | 828.256 | 0 | 970.221 | 0 | 975.61 | 0 | 975.61 | 975.61 | 1945.83 | 2774.09 | 5.2469 | 1.535 | 5.4288 | 1.3661 | 4.3329 |
| 5 | 827.446 | 0 | 970.603 | 0 | 975.915 | 0 | 975.915 | 975.915 | 1946.52 | 2773.96 | 5.25 | 1.5358 | 5.4323 | 1.366 | 4.3246 |
| 6 | 827.266 | 0 | 970.691 | 0 | 975.971 | 0 | 975.971 | 975.971 | 1946.66 | 2773.93 | 5.2505 | 1.536 | 5.4331 | 1.366 | 4.3227 |

… (1,037 more rows and more columns in the original file)

**Sheet: PumpCurves**

| Pump curves: Wells 1 to 5 as tested, and the Garrick &amp; Lyle catalog bowls |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every curve fits H = H0 - a Q² with H0 at shutoff. a is least squares; the error column shows how good the fit is. |   |   |   |   |   |   |   |   |   |   |   |   |
| Existing wells, full speed (2025 wire-to-water tests) |   |   |   |   |   | Fitted constants |   |   |   |   |   |   |
| Well | Flow (gpm) | Bowl head (ft) | Bowl eff (%) | Fit (ft) | Error (ft) | Well | H0 (ft) | a (ft/gpm²) | Max error (ft) |   |   |   |
| Well 1 | 0 | 152 |   | 152 | 0 | Well 1 | 152 | 0.0001 | 0.0265 |   |   |   |
| Well 1 | 240 | 148.5 | 46 | 148.474 | -0.0265 | Well 2 | 142 | 0.0001 | 0.03 |   |   |   |
| Well 1 | 420 | 141.2 | 68 | 141.2 | 0.0002 | Well 3 | 166 | 0 | 0.0427 |   |   |   |
| Well 1 | 560 | 132.8 | 77 | 132.8 | 0.0003 | Well 4 | 194 | 0 | 0.0392 |   |   |   |
| Well 1 | 700 | 122 | 80 | 122 | 0.0004 | Well 5 | 178 | 0.0001 | 0.0173 |   |   |   |
| Well 1 | 840 | 108.8 | 77 | 108.801 | 0.0006 |   |   |   |   |   |   |   |
| Well 1 | 980 | 93.2 | 68 | 93.2008 | 0.0008 |   |   |   |   |   |   |   |
| Well 2 | 0 | 142 |   | 142 | 0 |   |   |   |   |   |   |   |
| Well 2 | 200 | 138.3 | 43 | 138.3 | 0.0002 |   |   |   |   |   |   |   |
| Well 2 | 340 | 131.3 | 63 | 131.308 | 0.0077 |   |   |   |   |   |   |   |
| Well 2 | 450 | 123.3 | 72 | 123.27 | -0.03 |   |   |   |   |   |   |   |
| Well 2 | 560 | 113 | 75 | 112.994 | -0.0061 |   |   |   |   |   |   |   |
| Well 2 | 670 | 100.5 | 72 | 100.48 | -0.0205 |   |   |   |   |   |   |   |
| Well 2 | 780 | 85.7 | 63 | 85.7267 | 0.0267 |   |   |   |   |   |   |   |
| Well 3 | 0 | 166 |   | 166 | 0 |   |   |   |   |   |   |   |
| Well 3 | 300 | 161.8 | 47 | 161.765 | -0.0351 |   |   |   |   |   |   |   |
| Well 3 | 510 | 153.8 | 68 | 153.761 | -0.0393 |   |   |   |   |   |   |   |
| Well 3 | 680 | 144.2 | 77 | 144.241 | 0.0412 |   |   |   |   |   |   |   |
| Well 3 | 850 | 132 | 80 | 132.002 | 0.0019 |   |   |   |   |   |   |   |
| Well 3 | 1020 | 117 | 77 | 117.043 | 0.0427 |   |   |   |   |   |   |   |
| Well 3 | 1190 | 99.4 | 68 | 99.3637 | -0.0363 |   |   |   |   |   |   |   |
| Well 4 | 0 | 194 |   | 194 | 0 |   |   |   |   |   |   |   |
| Well 4 | 400 | 189.2 | 47 | 189.161 | -0.0392 |   |   |   |   |   |   |   |
| Well 4 | 690 | 179.6 | 68 | 179.6 | 0.0002 |   |   |   |   |   |   |   |
| Well 4 | 920 | 168.4 | 77 | 168.4 | 0.0004 |   |   |   |   |   |   |   |
| Well 4 | 1150 | 154 | 80 | 154.001 | 0.0006 |   |   |   |   |   |   |   |
| Well 4 | 1380 | 136.4 | 77 | 136.401 | 0.0009 |   |   |   |   |   |   |   |
| Well 4 | 1610 | 115.6 | 68 | 115.601 | 0.0012 |   |   |   |   |   |   |   |
| Well 5 | 0 | 178 |   | 178 | 0 |   |   |   |   |   |   |   |
| Well 5 | 300 | 173 | 47 | 173.017 | 0.0173 |   |   |   |   |   |   |   |
| Well 5 | 510 | 163.6 | 68 | 163.6 | -0.0001 |   |   |   |   |   |   |   |
| Well 5 | 680 | 152.4 | 77 | 152.4 | -0.0002 |   |   |   |   |   |   |   |
| Well 5 | 850 | 138 | 80 | 138 | -0.0003 |   |   |   |   |   |   |   |
| Well 5 | 1020 | 120.4 | 77 | 120.4 | -0.0004 |   |   |   |   |   |   |   |
| Well 5 | 1190 | 99.6 | 68 | 99.5994 | -0.0006 |   |   |   |   |   |   |   |
| Catalog bowls, per stage at 1,770 rpm (GL\_turbine\_catalog\_sec400.pdf) |   |   |   |   |   |   |   |   |   |   |   |   |
| Bowl | Flow (gpm) | Head (ft/stage) | Bowl eff (%) | Brake hp / stage | NPSHr (ft) | Bowl | H0 (ft) | a (ft/gpm²) | Max error (ft) | Bowl OD (in) | Thrust K (lb/ft) | Min submergence (in) |
| 10MC | 0 | 58 |   |   |   | 10MC | 58 | 0 | 0.0452 | 9.63 | 5.1 | 24 |
| 10MC | 350 | 55.3 | 52.6 | 9.3 | 6.9 | 12MC | 80 | 0 | 0.0472 | 11.63 | 7.9 | 30 |
| 10MC | 500 | 52.4 | 66.2 | 10 | 8 | 12HC | 76 | 0 | 0.0276 | 11.75 | 10.8 | 38 |
| 10MC | 650 | 48.6 | 75.5 | 10.6 | 9.5 | 14MC | 118 | 0 | 0.0374 | 13.88 | 10.2 | 32 |
| 10MC | 700 | 47.1 | 77.7 | 10.7 | 10.1 |   |   |   |   |   |   |   |
| 10MC | 800 | 43.8 | 80.5 | 11 | 11.6 |   |   |   |   |   |   |   |
| 10MC | 900 | 40 | 81.5 | 11.2 | 13.2 | Column friction, 10 in column with 1-11/16 in shaft (ft per 100 ft) |   |   |   |   |   |   |
| 10MC | 1000 | 35.8 | 80.1 | 11.3 | 15.1 | Flow (gpm) | ft / 100 ft |   |   |   |   |   |
| 10MC | 1100 | 31.1 | 76.1 | 11.4 | 17.2 | 600 | 0.68 |   |   |   |   |   |
| 10MC | 1150 | 28.6 | 73 | 11.4 | 18.3 | 800 | 1.16 |   |   |   |   |   |
| 10MC | 1250 | 23.3 | 64.9 | 11.3 | 20.8 | 1000 | 1.75 |   |   |   |   |   |
| 12MC | 0 | 80 |   |   |   | 1200 | 2.45 |   |   |   |   |   |
| 12MC | 500 | 76.2 | 55.3 | 17.4 | 8.7 | 1400 | 3.26 |   |   |   |   |   |
| 12MC | 700 | 72.5 | 68.6 | 18.7 | 10 | 1600 | 4.18 |   |   |   |   |   |
| 12MC | 900 | 67.6 | 77.7 | 19.7 | 11.9 | 1800 | 5.19 |   |   |   |   |   |
| 12MC | 1000 | 64.6 | 80.8 | 20.2 | 13 |   |   |   |   |   |   |   |
| 12MC | 1100 | 61.4 | 82.9 | 20.6 | 14.3 | Coupling OD, 10 in column (in) |   |   |   | 11.75 |   |   |
| 12MC | 1250 | 56 | 84 | 21 | 16.5 | Line shaft loss, 1-11/16 in (hp/100 ft) |   |   |   | 0.9 |   |   |
| 12MC | 1400 | 49.9 | 82.4 | 21.4 | 19 |   |   |   |   |   |   |   |

… (25 more rows in the original file)

**Sheet: PumpSelect**

| Pump, motor and setting |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Head follows H = stages x (H0 n² - a Q²), n = Hz/60. Efficiency is read from the catalog at Q/n. Brake hp includes 0.9 hp per 100 ft line shaft loss. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Duty points (from Scenarios) |   |   |   |   |   |   |   |   |   |   |   |
| Condition | Flow (gpm) | Bowl head (ft) | Static lift to aerator (ft) | Own drawdown (ft) | Interference (ft) | Main + lateral (ft) | Station (ft) | Sum (ft) | Pumping level (ft bls) |   |   |
| Firm, Well 4 out | 1200 | 180.31 | 80.3 | 45.2634 | 6.9011 | 40.6452 | 7.2 | 180.31 | 95.6646 |   |   |
| All on, maximum day | 1200 | 195.339 | 80.3 | 45.2634 | 10.3384 | 52.2372 | 7.2 | 195.339 | 99.1018 |   |   |
| 1,600 gpm, Well 4 out | 1600 | 218.402 | 80.3 | 65.8984 | 6.3635 | 53.0396 | 12.8 | 218.402 | 115.762 |   |   |
| 1,600 gpm, all on | 1600 | 232.584 | 80.3 | 65.8984 | 9.5481 | 64.0377 | 12.8 | 232.584 | 118.947 |   |   |
| Highest water, Well 6 alone | 1200 | 135.628 | 66.8 | 45.2634 | 0 | 16.3646 | 7.2 | 135.628 | 75.2634 |   |   |
| 2. Bowls compared at the design flow |   |   |   |   |   |   |   |   |   |   |   |
| Bowl and stages | Stages | Hz, firm duty | Hz, all on | Eff, firm (%) | Eff, all on (%) | Brake hp, firm | Brake hp, all on | Highest brake hp on curve, 60 Hz | Gap to casing, each side (in) | Flow at 60 Hz, Well 4 out (gpm) | Verdict |
| 10MC, 8 stage | 8 | 58.1799 | 59.1735 | 65.9091 | 67.5924 | 84.071 | 88.7445 | 92.37 | 2.81 |   | No. At 1,200 gpm it runs far past its best point, 15 points less efficient, 8 stages |
| 12MC, 3 stage | 3 | 60.8257 | 62.6515 | 83.5139 | 83.2609 | 66.5954 | 72.2642 | 67.47 | 1.81 | 1166.19 | No. Needs more than 60 Hz at both duties and firm capacity falls just short |
| 12MC, 4 stage | 4 | 54.9873 | 56.5039 | 83.3665 | 83.7413 | 66.7111 | 71.8563 | 89.57 | 1.81 | 1403.48 | YES. Duty sits at best efficiency, about 55 Hz, with speed in hand |
| 12HC, 3 stage | 3 | 58.3525 | 60.3517 | 74.7621 | 73.4406 | 74.2542 | 81.7707 | 81.87 | 1.75 | 1281.96 | No (quoted pump). Runs far left of best efficiency and runs out of speed on the maximum day |
| 14MC, 2 stage | 2 | 60.0658 | 61.9448 | 85.2763 | 84.6219 | 65.2432 | 71.1208 | 72.37 | 0.685 | 1197.15 | No. Efficient, but too tight in 16 in casing and no speed in hand |
| Gap of 1 in or more per side wanted (casing two nominal sizes over the bowl). 14MC would need an 18 or 20 in casing. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Can any catalog bowl make 1,600 gpm on 100 hp? |   |   |   |   |   |   |   |   |   |   |   |
| Bowl | Stages needed, all on | Eff at 1,600, Well 4 out (%) | Brake hp, Well 4 out | Eff at 1,600, all on (%) | Brake hp, all on | Over 100 hp? |   |   |   |   |   |
| 12MC | 6 | 72.3605 | 123.119 | 73.8992 | 128.334 | Yes, both cases |   |   |   |   |   |
| 12HC | 5 | 83.4831 | 106.872 | 83.3172 | 113.96 | Yes, both cases |   |   |   |   |   |
| 14MC | 4 | 76.4133 | 116.651 | 77.6499 | 122.192 | Yes, both cases |   |   |   |   |   |
| 4. Selected pump, 12MC 4 stage: curves by speed |   |   |   |   |   |   |   |   |   |   |   |
| Flow (gpm) | Head 60 Hz (ft) | Head 55 Hz | Head 50 Hz | Head 45 Hz | Eff 60 Hz (%) | Brake hp 60 Hz | System, Well 4 out (ft) | System, all on (ft) |   |   |   |
| 0 | 320 | 268.889 | 222.222 | 180 |   |   |   |   |   |   |   |
| 500 | 304.643 | 253.532 | 206.865 | 164.643 | 55.3 | 70.7271 |   |   |   |   |   |
| 800 | 280.687 | 229.576 | 182.909 | 140.687 | 73.15 | 78.6879 | 147.867 | 163.368 |   |   |   |
| 1000 | 258.573 | 207.462 | 160.795 | 118.573 | 80.8 | 81.9821 | 163.363 | 178.671 |   |   |   |
| 1100 | 245.673 | 194.562 | 147.895 | 105.673 | 82.9 | 83.4891 | 171.657 |   |   |   |   |
| 1200 | 231.545 | 180.434 | 133.767 | 91.5448 | 83.6333 | 85.0661 | 180.31 | 195.339 |   |   |   |
| 1400 | 199.603 | 148.492 | 101.825 | 59.6026 | 82.4 | 86.8091 | 198.67 | 213.328 |   |   |   |
| 1600 | 162.746 | 111.635 | 64.9685 | 22.7463 | 75.1 | 88.728 | 218.402 | 232.584 |   |   |   |
| 1750 | 131.879 | 80.768 | 34.1013 | -8.1209 | 65.9 | 89.6069 |   |   |   |   |   |
| 5. Setting, speed range, motor |   |   |   |   |   |   |   |   |   |   |   |
| Worst pumping level at design flow, all on (ft bls) | 99.1018 |   |   |   |   |   |   |   |   |   |   |
| Plus operations allowance (ft) | 20 | Keith: bowls 20 ft below worst pumping level |   |   |   |   |   |   |   |   |   |
| Bowls at least this deep (ft bls) | 119.102 |   |   |   |   |   |   |   |   |   |   |
| Underside of discharge head, el (ft) | 73.5 | Sole plate |   |   |   |   |   |   |   |   |   |
| TOP OF BOWLS, with 130 ft of column (ft bls) | 125.7 | Thirteen 10 ft joints |   |   |   |   |   |   |   |   |   |
| Top of bowls, el (ft) | -56.5 |   |   |   |   |   |   |   |   |   |   |
| Bowls below worst pumping level at design flow (ft) | 26.5982 | Meets the 20 ft rule |   |   |   |   |   |   |   |   |   |
| Same with the pump at 60 Hz, all on (ft) | 19.5962 | About 20 ft, even with the pump flat out |   |   |   |   |   |   |   |   |   |
| Most drawdown allowed in the finished-well test at 1,200 gpm, 24 h (ft) | 51.8616 | Acceptance limit. Above it, lower the bowls |   |   |   |   |   |   |   |   |   |
| Predicted drawdown in that test (ft) | 45.2634 |   |   |   |   |   |   |   |   |   |   |
| NPSH available at first stage, at least (ft) | 59.4982 | Atmosphere 33.9 ft, vapor pressure 1.0 ft at 76 F |   |   |   |   |   |   |   |   |   |
| NPSH required near 1,300 gpm equivalent (ft) | 14.9916 | Catalog |   |   |   |   |   |   |   |   |   |
| Catalog minimum submergence (ft) | 2.5 | 30 in |   |   |   |   |   |   |   |   |   |
| Hz at highest water, Well 6 alone, design flow | 50.2089 | Must be 45 or more |   |   |   |   |   |   |   |   |   |
| Lowest setpoint that stays at 45 Hz at highest water (gpm) | 995.53 | Below this, cycle the well |   |   |   |   |   |   |   |   |   |
| Highest brake hp at design flow | 71.8563 | For Sara |   |   |   |   |   |   |   |   |   |
| Highest brake hp anywhere on the 60 Hz curve | 89.57 | For Sara |   |   |   |   |   |   |   |   |   |
| MOTOR (hp) | 100 | Next standard size above the worst brake hp |   |   |   |   |   |   |   |   |   |
| Fits the 100 hp limit? | Yes |   |   |   |   |   |   |   |   |   |   |
| Column friction in 130 ft at design flow (ft) | 3.185 | Already inside the 7.2 ft station loss. Not added again |   |   |   |   |   |   |   |   |   |
| Down thrust at shutoff, 60 Hz (lb) | 3676 | K x head + shaft at 7.6 lb/ft + impellers at an assumed 40 lb each |   |   |   |   |   |   |   |   |   |
| Discharge flange centerline, el (ft) | 75.2 |   |   |   |   |   |   |   |   |   |   |
| Pressure at flange, all on at design flow (psi) | 35.9468 | Lift above flange + pipe losses |   |   |   |   |   |   |   |   |   |
| Pressure at flange, closed valve, 60 Hz, highest water (psi) | 122.944 | Rating check for head and flange |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: QuoteCheck**

| Sunland quote SP-26-1183 checked against the real well |   |   |   |
|---|---|---|---|
| 12HC, 3 stage, 1,600 gpm at 165 ft, 82 percent, 100 hp, 110 ft setting, \$148,600, valid to December 18. |   |   |   |
| Item | Quote | Finished well | Comment |
| Flow (gpm) | 1600 | 1200 | The design flow |
| Bowl head the pump makes at 1,600 gpm, 60 Hz (ft) | 165 | 165.171 | Catalog agrees with the quote |
| Bowl head needed at 1,600 gpm, Well 4 out (ft) | 165 | 218.402 | Quote used the October level and the test-hole drawdown |
| Bowl head needed at 1,600 gpm, all on (ft) | 165 | 232.584 |   |
| Own drawdown at 1,600 gpm (ft) | 29.0039 | 65.8984 | Test hole against finished well |
| Pumping level at 1,600 gpm, all on (ft bls) |   | 118.947 |   |
| Setting (ft) | 110 | 125.7 | At 1,600 gpm the water would be below the quoted bowls |
| What the quoted pump would really pump, Well 4 out (gpm) | 1600 | 1281.96 | At 60 Hz, 2046 dry season |
| What it would really pump, all on (gpm) | 1600 | 1181.47 | Short of 1,200 |
| Firm total with the quoted pump (gpm) |   | 3627.53 | It would meet the firm test, narrowly and with no speed in hand |
| Bowls below pumping level, all on at 60 Hz, 110 ft setting (ft) |   | 11.7522 | Operations wants 20 ft |
| Bowl efficiency at 1,200 gpm, firm duty (%) | 82 | 74.7621 | Against the 12MC in the next row |
| Same, 12MC 4 stage (%) |   | 83.3665 |   |
| Extra power to pump 1,200 gpm with the quoted pump |   | 0.1131 | Every hour it runs |
| Answer: do not sign. The bowl model, stages and setting are all wrong for the finished well. |   |   |   |

**Sheet: WellBuild**

| Well construction: elevations, casing, grout and plug |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Depths are below land surface (el 69.2). Volumes use the caliper log and the reamed diameters, with contingency shown separately. |   |   |   |   |   |   |
| 1. Wellhead elevations |   |   |   |   |   |   |
| Rule |   | El (ft) | Basis |   |   |   |
| Base flood + 3 ft (Recommended Standards for Water Works practice) |   | 73.6 | Governs |   |   |   |
| Highest observed water + 2 ft |   | 72.1 |   |   |   |   |
| Finished apron + 1 ft |   | 70.7 |   |   |   |   |
| Apron, top, at 0.5 ft over ground |   | 69.7 |   |   |   |   |
| TOP OF 16 IN CASING |   | 73.6 | Highest of the three rules |   |   |   |
| Pedestal and sole plate, underside of discharge head |   | 73.5 | Casing stands 1.2 in above it inside the head base |   |   |   |
| Discharge flange centerline (assumed; match certified head drawing) |   | 75.2 | Confirm against CP-2291 piping |   |   |   |
| 2. Hole and casing schedule |   |   |   |   |   |   |
| Item |   | Value | Unit | El (ft) |   | Reason |
| Surface casing OD |   | 24 | in |   |   | Holds the caving sand at 22 to 58 ft |
| Surface casing ID (3/8 in wall) |   | 23.25 | in |   |   |   |
| Surface casing seat |   | 70 | ft bls | -0.8 |   | 12 ft into the stiff Hawthorn clay that starts at 58 ft |
| Surface hole depth |   | 70 | ft bls | -0.8 |   |   |
| Surface hole diameter |   | 30 | in |   |   | 3 in of grout all round |
| Hole for 16 in casing |   | 22 | in |   |   | 3 in of grout all round |
| 16 in casing seat |   | 260 | ft bls | -190.8 |   | In the hard, gauge-hole limestone at 251 to 268 ft |
| Base of friable sand-making limestone |   | 251 | ft bls | -181.8 |   | Lithologic log; caliper opens to 16 in at 236 to 251 |
| First fracture of the production zone |   | 268 | ft bls | -198.8 |   | Caliper and flowmeter |
| Seat into hard rock |   | 9 | ft |   |   |   |
| Hard rock left below the seat |   | 8 | ft |   |   |   |
| Open hole diameter (14-3/4 in bit) |   | 14.75 | in |   |   | Largest bit through 15.25 in ID |
| Finished depth |   | 420 | ft bls | -350.8 |   | 2 ft below the last fresh fracture zone, in dense dolostone |
| Plug in dense dolostone, 420 to 474 ft |   | 54 | ft |   |   | PT-3 made only 2.5 gpm here: this is the seal |
| Casing ID (in) |   | 15.25 | in |   |   |   |
| 3. Cement and fill volumes |   |   |   |   |   |   |
| Stage | From (ft) | To (ft) | Volume (ft³) | With contingency (ft³) | Sacks at 1.18 ft³ | How it is figured |
| Plug stage 1: neat cement | 620 | 498 | 73.7157 | 110.573 | 94 | Caliper area x 0.5 ft steps. The log stops at 618 ft |
| Plug stage 2: washed pea gravel across the cavern | 498 | 478 | 31.1264 | 46.6896 |   | Caliper area x 0.5 ft steps |
| Plug stage 3: neat cement with accelerator | 478 | 460 | 10.0432 | 15.0649 | 13 | Caliper area x 0.5 ft steps |
| Plug stage 4: neat cement, dressed to 420 | 460 | 420 | 22.2213 | 33.332 | 29 | Caliper area x 0.5 ft steps |
| 24 in surface casing, 30 in hole | 70 | 0 | 123.7 | 185.55 | 158 |   |
| 16 in casing, 260 to 216 ft (below the cavity) | 260 | 216 | 54.7161 | 82.0741 | 70 | Caliper, or 22 in if larger, less casing OD |
| 16 in casing, 216 to 196 ft (the cavity) | 216 | 196 | 37.3236 | 55.9854 | 48 | Caliper maximum 27 in. The cavity may take far more, so bid it as a unit price |
| 16 in casing, 196 to 70 ft | 196 | 70 | 156.687 | 235.03 | 200 | Caliper, or 22 in if larger, less casing OD |
| 16 in casing, 70 ft to surface, inside 24 in | 70 | 0 | 108.643 | 162.965 | 139 |   |
| Contingency on cement (1.5 = 50 percent) |   |   | 1.5 |   |   |   |
| Yield, neat cement at 5.2 gal/sack (ft³) |   |   | 1.18 |   |   |   |
| Final casing OD (in) |   | 16 |   |   |   |   |
| Temporary sand fill to protect the open hole, 420 to 262 ft (ft³, no contingency) |   |   | 134.994 |   |   |   |
| 4. Checks |   |   |   |   |   |   |
| Check |   | Value | Limit | Result |   |   |
| Collapse: grout 15.6 lb/gal outside, water inside, full 260 ft lift (psi) |   | 98.1552 | 445.055 | OK |   | Limit = elastic collapse (Timoshenko), E 30,000,000 psi, safety factor 2 |
| Velocity in 16 in casing at design flow (ft/s) |   | 2.108 | 5 | OK |   | Rule of thumb for flow to the intake |
| Velocity in open hole at design flow (ft/s) |   | 2.2533 | 5 | OK |   |   |
| Bowl to casing, each side (in) |   | 1.81 | 1 | OK |   | 11.63 in bowl |
| Column coupling to casing, each side (in) |   | 1.75 | 1.315 | OK |   | 1 in sounding tube is 1.315 in OD |
| Grout thickness, each side (in) |   | 3 | 2 | OK |   |   |
| Distance to the 8 in gravity sewer (ft) |   | 133 | 100 | OK |   | Survey. 100 ft sanitary setback to be confirmed with the permit |

… (2 more sheets in the original file: WaterQuality, Assumptions)

## Well\_6\_Construction\_Drawing.pdf

[Open the file](output/Well_6_Construction_Drawing.pdf) · PDF, 155 KB

```
WELL SECTION
Vertical 1 in = 68 ft. Widths 1 in = 20 in (stretched). Depths are feet below land surface (bls), el 69.2 ft NAVD88.
DEPTH
ft bls
EL
ft
0
69.2
40
29.2
80
-10.8
120
-50.8
160
-90.8
200
-130.8
240
-170.8
280
-210.8
320
-250.8
360
-290.8
400
-330.8
440
-370.8
480
-410.8
520
-450.8
560
-490.8
600
-530.8
620
-550.8
GEOLOGY
(TH-6 log)
Sand, fine, loose
Silty sand, shell. CAVES
HAWTHORN. Stiff olive
clay
Clay and dolosilt, tight.
Phosphate gravel 118 to
124
OCALA LIMESTONE.
White, chalky, soft
CAVITY, part sand-filled.
Circulation lost
Limestone, soft to
moderate
Friable limestone. MAKES
SAND
Hard limestone, few pores
AVON PARK. Vuggy,
fractured
Hard limestone, fractured
300 to 322
Dolostone, fractured 342 to
356
Dolostone, brown
Dolostone, fractured 398 to
412
DENSE DOLOSTONE,
massive. Natural seal: 2.5
gpm in packer test
Cavernous. SALTY
Dolostone with gypsum
nodules. SALTY: chloride
372, TDS 1,180 mg/L
Fractured. SALTY
Dolostone, limestone,
gypsum
VOID
Static Oct 2026
31.7 ft, el 37.5
Static, dry 2046
43.5 ft, el 25.7
Deepest pumping
level, 1,200 gpm
99.1 ft, el -29.9
34% of flow
23% of flow
20% of flow
23% of flow
PRODUCTION ZONE
four fracture zones
24 in OD x 3/8 in wall steel surface casing, 0
to 70 ft (el -0.8), 12 ft into stiff clay
30 in hole to 70 ft. Cement to surface, stage 5
16 in OD x 3/8 in wall (15.25 in ID) steel
casing, el 73.6 down to 260 ft (el -190.8).
Centralizers every 40 ft, top and shoe
10 in column, 130 ft, in thirteen 10 ft joints.
Water-lubricated 1-11/16 in line shaft
Two 1 in sounding tubes strapped to column,
open at 124 ft
TOP OF BOWLS 125.7 ft (el -56.5). 12MC, 4
stage
10 ft suction pipe and strainer, end at about
141 ft
22 in hole, 70 to 260 ft. Cement 3 in thick all
round, stages 6 to 8
CAVITY 196 to 214 ft. Cement as its own
stage, paid by unit price. Do not leave it open
behind casing
Friable limestone 236 to 251 ft made the sand
in the test. Casing shuts it off
CASING SEAT 260 ft (el -190.8), 9 ft into
hard limestone
14-3/4 in open hole, 260 to 418 ft. Ream
TH-6. Reverse air, no mud
FINISHED DEPTH 420 ft (el -350.8). Top of
cement plug
Cement plug, stages 3 and 4, in existing 9-7/8
in hole. 54 ft of it is in dense dolostone
Washed pea gravel across cavern, 478 to
498 ft, stage 2
Neat cement 498 to 620 ft, stage 1
Bottom of test hole 620 ft (el -550.8)
WELLHEAD DETAIL
1 in = 3.3 ft
100 hp
VHS
Top of casing 73.6
Base flood 70.6
Apron 69.7
Ground 69.2
Ian 70.1
Solid steel VHS motor
head, NRR
DISCHARGE FLANGE
12 in, Class 150,
center el 75.2. LIMIT
OF THIS DRAWING
Sole plate, gasketed, el
73.5. Casing stands 1.2
in above it
Reinforced pedestal, 3.5
ft square, on ground, not
on casing
6 in apron, 8 ft square,
sloped away
24 in casing, cut off
under pedestal
Casing vent, 2 in, turned
down, 24-mesh screen,
opening above el 73.6
Two sounding tubes,
capped, locked: tape and
transducer
SECTION AT COLUMN, 100 ft
1 in = 20 in
22 in hole, cement
16 in casing, 15.25 in ID
Coupling 11.75 in: 1.75 in clear
Bowls 11.63 in: 1.81 in clear
Tubes 1.315 in OD, set apart
PUMP AND MOTOR SCHEDULE
Pump
Line-shaft vertical turbine, water lubricated, NSF/ANSI 61
Bowls
Garrick & Lyle 12MC, 4 stage, 11.63 in OD, full-diameter impellers (9.06
in). Or equal
Design point
1,200 gpm at 180 ft bowl head, about 55 Hz
Maximum-day point
1,200 gpm at 195 ft bowl head, about 56.5 Hz
Full speed
1,200 gpm at 232 ft, 1,770 rpm, 60 Hz. Shutoff 320 ft
Bowl efficiency
83 percent or better at both duty points
Speed range
45 to 60 Hz. Flow setpoint from SCADA; keep 1,000 gpm or more
Brake hp
72 at 1,200 gpm. 90 highest anywhere at 60 Hz
Motor
100 hp, 480 V, 3 phase, 1,770 rpm, vertical hollow shaft, inverter duty, 1.0
service factor, non-reverse ratchet, shaft ground
Down thrust
About 3,700 lb at shutoff. Bearing rated 5,000 lb or more
Column and shaft
10 in x 130 ft, 10 ft joints; 1-11/16 in stainless shaft; rubber bearings with
automatic prelube before every start
Discharge head
10 in column x 12 in Class 150 flange. Pressure 36 psi running, 123 psi
closed valve
Low-level cutoff
Stop pump at 115 ft (el -45.8) from transducer
For pricing. Engineer confirms bowls from the finished-well test before release.
HOLE AND CASING SCHEDULE
Item
Size
Depth, ft bls
Length
Weight
Surface hole
30 in
0 to 70
70 ft
-
Surface casing
24 in OD x 0.375
0 to 70
70 ft
94.6 lb/ft
Ream for casing
22 in
70 to 260
190 ft
-
Final casing
16 in OD x 0.375
El 73.6 to 260
265 ft
62.6 lb/ft
Ream open hole
14-3/4 in
260 to 418
158 ft
-
Clean out
9-7/8 in, existing
418 to 420
2 ft
-
Pull and salvage
14 in temporary
0 to 232
232 ft
-
CEMENT AND FILL SCHEDULE (depths in ft bls)
Stage
From
To
Material
Net ft³
+50% ft³
Sacks
1 plug
620
498
Neat cement, Type II
74
111
94
2 plug
498
478
Washed pea gravel, 3/8 in
31
47
-
3 plug
478
460
Neat, 2% calcium chloride
10
15
13
4 plug
460
420
Neat cement, Type II
22
33
29
5 24 in
70
0
Neat cement, Type II
124
186
158
6 16 in
260
216
Neat cement, Type II
55
82
70
7 cavity
216
196
Neat; lifts as Engineer directs.
UNIT PRICE
37
56
48
8 16 in
196
70
Neat cement, Type II
157
235
200
8 16 in
70
0
Neat cement, Type II
109
163
139
Cement: ASTM C150 Type II, 5.2 gal/sack, 15.6 lb/gal, 1.18 ft³/sack. Volumes from caliper log. Place
by tremie, bottom up. Let each stage set 24 hours (stage 3: 12 hours) and tag it. Stage 6: pump
through the shoe.
CONSTRUCTION SEQUENCE
-
HOLD. District approval for the plug before step 1. Well construction permit and
District answer on changed depths before step 8.
1
Leave 14 in temporary casing (seat 232 ft) in place. Tag bottom at 620 ft.
2
Salty water flows UP this hole at about 38 gpm. Stop it before placing cement: add potable
water at 125 gpm or more and hold the level within 31 ft of the top of temporary casing (el
40.3 or higher) until stage 3 sets.
3
Place plug stages 1 to 4. Tag at 420 ft. Pump off the salty water until conductance is
steady. Report levels, conductance.
4
HOLD. Engineer accepts plug. Static level should drop about 1 ft from the open-hole
level.
5
Fill hole with clean silica sand, 420 to 262 ft (135 ft³), then bentonite pellets to 260 ft, to
keep mud and cement out of the production zone.
6
Pull temporary casing and packer. Drill 30 in to 70 ft. Set and cement 24 in casing.
7
Ream 22 in to 260 ft with mud. Expect lost circulation at 196 to 214 ft. Run caliper.
8
Set 16 in casing. Cement stages 6, 7, 8 to surface. Pressure-test casing 50 psi, 1 hour,
before drilling out.
9
Drill out shoe, clean out sand, ream 14-3/4 in to 418 ft by reverse air, clean to 420 ft. DO
NOT drill the plug.
10
Develop until clear. Video and caliper. Plumbness and alignment to AWWA A100: 40 ft
dummy to 150 ft.
11
Test: four 2 hour steps (600, 900, 1,200, 1,400 gpm), recover, then 24 hours at 1,200 gpm.
Sample as listed in note 3.
12
HOLD. Engineer confirms bowls, stages and setting. Cap and lock the well until the
pump arrives. Install, disinfect (AWWA C654), clear for service.
NOTES
1 Location: TH-6, plant grid E 5,300 N -900, center of the 100 x 100 ft parcel. 8 in gravity sewer
is 133 ft east. Flood zone AE.
2 Steel casing ASTM A53 Grade B or A139 Grade B, new, beveled, full-penetration welds.
Water-contact materials NSF/ANSI 61.
3 Accept the finished well if, at 1,200 gpm after 24 hours: drawdown is 51 ft or less; sand
averages 1 mg/L or less, never over 5 after 15 minutes; conductance is steady at about 600
µS/cm or less; chloride is 75 mg/L or less. Predicted: 45 ft, 44 mg/L.
4 Discharge test water to the stormwater system only under a current short-term permit.
5 All motor, vent, tube and electrical openings above el 73.6.
6 Give unit prices for: cavity cement (per sack), lost-circulation material, development past 24
hours, rig standby.
7 Bowl length (5 ft), suction end (141 ft) and flange center (el 75.2) are assumed. Match the
certified pump drawing and the CP-2291 piping.
8 Raw main, meter, check valve, isolation valve and sample tap downstream of the flange are by
others (CP-2291 and the Well 4 standard assembly).
9 Permits, setbacks and Florida rule citations to be confirmed by Engineer before sealing.
HERONWOOD RESORT UTILITIES
Eastside Wellfield, Orlando, Florida
WELL 6
WELL CONSTRUCTION AND PUMP
Project
CP-2304
Date
December 4, 2026
Scale
As shown, 11 x 17
Designed
Drawn
Checked
FOR PRICING AND ENGINEER REVIEW.
Not for construction until sealed.
Sheet 1 of 1
Engineer's seal
```

## Well\_6\_Design\_Memo.docx

[Open the file](output/Well_6_Design_Memo.docx) · Word document, 267 KB

**Well 6 design memo**

**To:** Guadalupe Simpson; Marisol Chavez, P.E. **Copy:** Timothy Vasquez, Keith Ivanova, Leticia, Sara Rahman  
**From:** \[name to be added\] **Date:** December 4, 2026 **Project:** CP-2304, Eastside Wellfield

#### 1. The answer

**Finish TH-6 as a 420 ft well and count on 1,200 gpm (1.7 mgd), not 1,600.** With our most important well out of service and Well 2 gone, 1,200 gpm just covers the 2046 maximum day. The bottom 200 ft of the hole is salty and has to be sealed with cement. That part gave 45 percent of the water in the October test.

| **What to build** |                                                                                                                                                                      |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Well              | 24 in surface casing to 70 ft. 16 in steel casing to 260 ft, cemented to the surface. 14-3/4 in open hole from 260 to 420 ft. Cement plug from 420 ft down to 620 ft |
| Pump              | Water-lubricated line-shaft turbine, Garrick & Lyle 12MC, 4 stage. 10 in column. Top of bowls at 126 ft                                                              |
| Motor             | 100 hp, 1,770 rpm, on a VFD. It runs at about 55 Hz. Highest brake hp is 72 at 1,200 gpm and 90 at 60 Hz                                                             |
| Wellhead          | Top of casing at el 73.6 ft, 3 ft above the 100-year flood. Discharge flange 12 in, center el 75.2 ft                                                                |

**What Guadalupe can tell the committee on December 8:**

> “Well 6 will be a 1,200 gpm well. That is enough to meet our busiest day in 2046 with our most important well out of service. We had hoped for 1,600. The test hole showed that nearly half of its water comes from a salty zone we must seal off. We will confirm the final number with a test of the finished well, before we buy the pump.”

She should also know that 1,200 gpm at the well is not 1,200 gpm more for the system. On a maximum day with every well running, Well 6 raises the total by about 730 gpm. It shares the 12 in main of 1984 with Well 5, and that pushes Well 5 down from about 825 to 575 gpm.

**Leticia: do not sign Kimberly’s quote.** It is for the wrong pump. Let it lapse on December 18 and ask her to quote the pump above. Section 5 has the reasons. And yes, bring Huckabee back in January, starting with the cement plug (section 6).

#### 2. Why the well stops at 420 ft

(picture)

*Figure 1. Flowmeter results with the natural upflow taken out, and packer-test chloride. Blue is kept; red is sealed off.*

**Salt.** Below 474 ft the water carries 372 mg/L of chloride and 1,180 mg/L of dissolved solids (TDS). With the whole hole open, chloride in the pumped water rose from 194 to 229 mg/L in 24 hours and was still climbing. On that trend it passes the 250 mg/L standard after about four days of pumping. TDS was already 772 mg/L against a standard of 500. Our plant cannot take salt out. Plugged at 420 ft, Well 6 should make about 44 mg/L chloride and 300 mg/L TDS, much like the other wells.

**Permit.** We have no allocation from the Lower Floridan. The deep zone has its own water level and chemistry, and may be counted as Lower Floridan. The plug removes the question. It also protects us from Condition 14, which can force cutbacks if chloride rises 50 mg/L.

**A natural seal.** The dolostone from 418 to 474 ft is dense and made only 2.5 gpm in its packer test. The plug goes there.

**Sand.** Keith was right about the sand tester: it was still at 7.2 mg/L after 24 hours. The likely source is the crumbly limestone at 236 to 251 ft. The permit’s estimated casing depth of 240 ft would leave most of it open. Casing to 260 ft shuts it off and sits in 9 ft of hard rock. We lose about 3 percent of the water.

**This is urgent.** Salty water is flowing up the open hole now, at about 38 gpm, into the zone we want to use. By mid-January that is nearly 5 million gallons. It should pump back out, but every week adds more. If the District agrees and Huckabee can come in December, plug it then.

#### 3. How much the finished well will give

The test hole’s 1,396 gpm with 23 ft of drawdown does not carry over. The flowmeter shows that the interval we keep, 260 to 420 ft, has 52 percent of the hole’s capacity. Two independent checks, from water levels and from the aquifer test on Well 4, give 55 and 54 percent. So the water level drops more than twice as far for the same flow.

| **Drawdown in Well 6 from its own pumping** | **Test hole** | **Finished well** |
|---------------------------------------------|---------------|-------------------|
| At 1,200 gpm                                | 21 ft         | 45 ft             |
| At 1,600 gpm                                | 29 ft         | 66 ft             |

**Design water level.** District well OR-1142 hit its lowest clean reading, 31.9 ft, in May 2012. That is the season when our maximum days fall. I left out the lower May 2019 reading because a nearby well was pumping at the time. Tied to Well 6 and lowered 2.4 ft for the District’s 2046 forecast, it puts the resting level at el 25.7 ft, or 43.5 ft down. At 1,200 gpm with all wells on, the pumping level is 99 ft down.

**Timothy’s test.** The 2046 maximum day is 4.96 mgd finished. Adding Keith’s 3 percent plant use makes 3,551 gpm of raw water. I modeled all the wells, pumps and mains together. The model matches all six SCADA readings within 1 percent for every well.

| **2046 maximum day, dry season, Well 4 out**                     | **gpm**   |
|------------------------------------------------------------------|-----------|
| Wells 1, 3 and 5, running flat out (permit nameplates say 3,400) | 2,371     |
| Well 6                                                           | 1,200     |
| **Firm capacity**                                                | **3,571** |
| Needed                                                           | 3,551     |
| Margin (Well 6 turned up to 60 Hz: 159 gpm)                      | 20        |

Well 4 is the worst well to lose. Losing any other leaves more water. The margin at 1,200 gpm is thin, so the pump is sized to go to about 1,400 gpm on a bad day. That covers any one of these: 5 percent wear in the old pumps, a rougher 1984 main, a water level 3 ft lower, or a finished well 25 percent worse than predicted. If all four happened together, we would be 130 gpm short.

**Why not 1,600?** It would need 218 to 233 ft of bowl head and 107 to 114 hp with the best pump in the catalog. Sara has room for one 100 hp motor. Going to 125 hp means a new transformer and a second generator, about 46 weeks away and not in the budget. For all that, firm capacity would grow by only about 270 gpm.

#### 4. The pump

(picture)

*Figure 2. The selected pump against what the finished well needs in the 2046 dry season.*

The four-stage 12MC runs at best efficiency (83 percent) at the design flow. Three stages fall just short of firm capacity even at 60 Hz. The 14 in bowl is efficient but leaves only 0.7 in of space each side in 16 in casing. The motor stays under 100 hp at any flow. Sara, for your one-line: one 100 hp motor, 90 brake hp at most.

| **Keith asked for**                       | **What he gets**                                                                                  |
|-------------------------------------------|---------------------------------------------------------------------------------------------------|
| Another Well 4                            | Same type of pump and the same assembly, with 16 in casing and less flow                          |
| Line shaft, water lube only               | Yes, with automatic prelube before each start                                                     |
| Flow setpoint from SCADA                  | Yes. Set it at 1,200 gpm. Below about 1,000 gpm in wet season, cycle the well to stay above 45 Hz |
| Bowls 20 ft below the worst pumping level | 27 ft below at 1,200 gpm, and just under 20 ft with everything flat out at 60 Hz                  |
| A way to drop a tape                      | Two sounding tubes: one for the tape, one for a transducer                                        |
| Well 2 plugged the same month             | Yes, but only after Well 6 is cleared and running                                                 |

#### 5. Leticia’s question: the quote

Kimberly’s pump does what she says: 1,600 gpm at 165 ft. But she worked from the October water level and the open test hole. The finished well needs at least 218 ft at 1,600 gpm. In our system her pump would deliver about 1,280 gpm with Well 4 out, and 1,180 on a maximum day with every well on. It would pass the firm test on paper. I would still turn it down:

- **Power.** At 1,200 gpm it runs at 75 percent efficiency, not 82, and uses 11 percent more power than the 12MC.

- **No reserve.** It is at full speed on a maximum day and still short of 1,200 gpm.

- **Setting.** At 110 ft, its bowls would be only 12 ft below the pumping level.

- **Timing.** The pump should be confirmed by the finished-well test. Once bowls are cast, we own them.

The January foundry slot is not worth chasing. With Well 2 still running, today’s wells meet firm demand until about 2035. Ask Kimberly now for a price on the 12MC, 4 stage, 100 hp, 130 ft column, with bowls released only on our written word after the test.

#### 6. What happens when

The order matters more than the dates. The dates are my estimates, and assume the District answers by mid-January.

| **When**                 | **What**                                                                                                                                                                                                                                                                         | **Who**          |
|--------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| Now                      | Let the quote lapse and ask for a new one. Ask the District to approve the plug and the changed depths (260 and 420 ft, not 240 and 620) under Condition 16. Apply for the well construction permit. Get Huckabee’s price from the drawing, and extend the rig hold past January | Marisol, Leticia |
| January                  | Huckabee plugs 620 to 420 ft **first**. Check the seal, then protect the good zone with sand                                                                                                                                                                                     | Huckabee         |
| Late January to February | Pull the temporary casing. Set and cement the 24 in and 16 in casings. **Do not set the 16 in casing until the permit and the District’s answer are in hand**                                                                                                                    | Huckabee         |
| March                    | Ream, develop, video. Step test, then 24 hours at 1,200 gpm. Sample                                                                                                                                                                                                              | Huckabee, Keith  |
| Late March               | Confirm stages and setting. Tell Guadalupe the tested number. **Then order the pump**                                                                                                                                                                                            | Marisol, Leticia |
| April to October         | Submittals, then 22 weeks for the pump. Sara’s electrical work. CP-2291 main finished                                                                                                                                                                                            | Sara, Sunland    |
| About November 2027      | Install, disinfect, clear, start up. Plug Well 2 that month under its own District permit (the limit is 180 days)                                                                                                                                                                | Keith            |

**Pass or fail for the finished well:** at 1,200 gpm after 24 hours, drawdown no more than 51 ft (45 predicted), sand averaging 1 mg/L or less, and chloride no more than 75 mg/L. More drawdown than that means lowering the bowls, not giving up the 1,200.

**Do not plug Well 2 early.** Without both Well 2 and Well 6, firm capacity runs short around 2030.

#### 7. What I assumed, and what to check before sealing

- **Capacity of the finished well** is a prediction until it is tested. I used the most cautious of the three estimates.

- **Florida rules** were not in the folder. Casing, cement, flood height and the 100 ft sewer setback (we have 133 ft) follow general practice. Check them against Chapters 62-532 and 62-555, F.A.C., and the District’s well rules.

- **The flange** height and 12 in size are my choices. Check them against the CP-2291 plans.

- **Station loss** (7.2 ft at 1,200 gpm) is the Well 4 figure and is assumed to include 130 ft of column.

- **Timothy:** the forecast has no maximum month. In 2046 the 3.95 mgd monthly limit holds only if the peak month is under about 1.29 times the average.

- **The cavity** at 196 to 214 ft may take much more cement than calculated. The drawing makes it a unit-price item.

Calculations are in Well_6_Calculations.xlsx and construction details are on Well_6_Construction_Drawing.pdf.
