# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SWP-2026-017\_Check\_Calculations.xlsx

[Open the file](output/SWP-2026-017_Check_Calculations.xlsx) · Excel workbook, 1.1 MB

**Sheet: Summary**

| Check calculations: Halvorson Road Boat &amp; RV Storage |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Town of Halvorson SWP-2026-017 \| THWR project 26-108 \| Enclosure to review letter dated December 18, 2026 |   |   |   |   |   |   |   |   |   |
| Standards checked by calculation. "Application" columns show what the applicant used; "Our check" columns show the limit and value under Article 6. Plan and document items are in the letter. |   |   |   |   |   |   |   |   |   |
| Section | Check | Application: limit | Application: value | Met? | Our check: limit | Our check: value | Met? | Unit | Sheet |
| 6.06(a) | Peak rate, DP-1 (tributary), 2-year | 6.11 | 3.86 | Yes | 6.0288 | 3.8248 | Yes | cfs | Peaks, part 1 |
| 6.06(a) | Peak rate, DP-1 (tributary), 10-year | 13.73 | 10.31 | Yes | 13.5673 | 10.223 | Yes | cfs | Peaks, part 1 |
| 6.06(a) | Peak rate, DP-1 (tributary), 100-year | 29.71 | 25.63 | Yes | 29.3787 | 25.426 | Yes | cfs | Peaks, part 1 |
| 6.06(a) | Peak rate, DP-2 (road ditch), 2-year | 3.06 | 4.37 | No | 3.0116 | 4.3412 | No | cfs | Peaks, part 1 |
| 6.06(a) | Peak rate, DP-2 (road ditch), 10-year | 6.75 | 8.94 | No | 6.6538 | 8.8729 | No | cfs | Peaks, part 1 |
| 6.06(a) | Peak rate, DP-2 (road ditch), 100-year | 14.42 | 18.15 | No | 14.2467 | 18.0028 | No | cfs | Peaks, part 1 |
| 6.07(a) | Treatment volume | 7332.6 | 7892 | Yes | 12124.2 | 7892 | No | cf | Volume |
| 6.08(b)(1) | Bottom above seasonally high water table | 3 | 6.1 | Yes | 3 | 1.2 | No | ft | Groundwater |
| 6.08(b)(2) | Design infiltration rate | 0.2 | 0.4 | Yes | 0.2 | 0.14 | No | in/hr | Infiltration |
| 6.08(d) | Drawdown of the treatment volume | 48 | 30 | Yes | 48 | 85.7143 | No | hr | Infiltration |
| 6.10(a) | Freeboard, as drawn | 1 | 1.07 | Yes | 1 | 1.0775 | Yes | ft | Basin |
| 6.10(b) | Emergency overflow above high water, as drawn | 0 | 0.07 | Yes | 0 | 0.0775 | Yes | ft | Basin |
| 6.10(c) | Lowest floor above high water | 2 | 3.37 | Yes | 2 | 3.3775 | Yes | ft | Basin |
| 6.10(d) | Steepest side slope | 3 | 3 | Yes | 3 | 3 | Yes | H:1V | Basin |
| 6.13(b) | Financial assurance | 68400 | 68400 | Yes | 85500 | 68400 | No | \$ | Security &amp; dates |
| Method and limits of the check |   |   |   |   |   |   |   |   |   |
| Peak flows. We used the applicant's areas, curve numbers and travel paths after rebuilding them from TR-55 (Runoff sheet), then ran our own NRCS unit-hydrograph and storage-indication routing in this workbook with the Type II storm. A second method, the TR-55 graphical peak, is on the Peaks sheet. … |   |   |   |   |   |   |   |   |   |
| Both methods and the applicant's own numbers give the same answer at each discharge point: DP-1 passes and DP-2 fails in all three storms. |   |   |   |   |   |   |   |   |   |
| Freeboard and overflow pass for the basin as drawn, with less than 0.1 ft to spare. Holding the required volume in the present basin shape (Peaks, Case C) does not pass. |   |   |   |   |   |   |   |   |   |
| Not checked: capacity of the 24-in road culvert. The application has no culvert inverts, slope or total drainage area. |   |   |   |   |   |   |   |   |   |
| Blue text is typed input with its source. Black text is formula. The Rating and Hyd sheets are the working pages behind Peaks. |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs from the application and Article 6 |   |   |   |
|---|---|---|---|
| Blue cells are typed from the source named beside them. Every other sheet reads from here. |   |   |   |
| Design storms |   |   |   |
| Item | Value | Unit | Source |
| 2-year, 24-hour depth | 2.5 | in | Section 6.05(a) |
| 10-year, 24-hour depth | 3.7 | in | Section 6.05(a) |
| 100-year, 24-hour depth | 5.9 | in | Section 6.05(a) |
| New impervious surface |   |   |   |
| Item | Value | Unit | Source |
| Roofs, 3 x 9,000 sf | 0.62 | ac | Form SW-1 item 3; report Table 4; C2 site data |
| Bituminous, main lot (to Basin 1) | 1.02 | ac | Report Table 4; C2 |
| Bituminous, entrance drive and front lot (to road ditch) | 0.38 | ac | Report Table 4; C2 |
| Compacted aggregate storage yard, 240 x 240 ft | 1.32 | ac | C2 ("8 in Class 5 aggregate, compacted"); left out of report Table 4 |
| Treatment depth | 1 | in | Section 6.07(a) |
| Basin 1 and outlet OCS-1 |   |   |   |
| Item | Value | Unit | Source |
| Basin bottom | 1344 | ft | C3 |
| Lowest outlet (orifice invert) | 1345 | ft | C3; report Section 5 |
| Orifice diameter in the report and model | 6 | in | Report Section 5; model export, Basin-1 tab |
| Orifice diameter on the plans | 8 | in | C3, OCS-1 detail |
| Weir slot crest | 1346.2 | ft | C3; report Section 5 |
| Weir slot width | 1.5 | ft | C3; report Section 5 |
| Emergency overflow | 1348 | ft | C2, C3 |
| Emergency overflow width | 20 | ft | C2, C3 |
| Berm top | 1349 | ft | C3 |
| 100-year high water level, applicant | 1347.93 | ft | Report Table 2; model export, Peaks tab |
| Lowest building floor (Building C) | 1351.3 | ft | C2 |
| Steepest side slope (outside of berm) | 3 | H:1V | C3 section (4:1 inside, 3:1 outside) |
| Orifice coefficient | 0.6 | - | Model export, Basin-1 tab |
| Weir coefficient, slot | 3 | - | Model export, Basin-1 tab |
| Weir coefficient, emergency overflow | 2.6 | - | Our assumption (broad-crested). Used only if water passes el 1348.0 |
| Limits in Article 6 |   |   |   |
| Item | Value | Unit | Source |
| Least separation above seasonally high water table | 3 | ft | Section 6.08(b)(1) |
| Least design infiltration rate | 0.2 | in/hr | Section 6.08(b)(2) |
| Factor applied to lowest field rate | 0.5 | - | Section 6.08(c) |
| Longest drawdown | 48 | hr | Section 6.08(d), 6.09(a) |
| Least freeboard, berm over 100-year level | 1 | ft | Section 6.10(a) |
| Least height of floor over 100-year level | 2 | ft | Section 6.10(c) |
| Steepest slope allowed | 3 | H:1V | Section 6.10(d) |
| Least filter media depth | 18 | in | Section 6.09(a) |
| Financial assurance, share of estimate | 1.25 | - | Section 6.13(b) |
| Applicant's results used for comparison |   |   |   |
| Item | Value | Unit | Source |
| Required treatment volume, applicant | 7333 | cf | Report Table 4 |
| Treatment volume provided, applicant | 7892 | cf | Report Table 4 |
| Design infiltration rate, applicant | 0.4 | in/hr | Report Section 7 |
| Drawdown, applicant | 30 | hr | Report Section 7 |
| Groundwater separation, applicant | 6.1 | ft | Report Section 7 |

**Sheet: Volume**

| Treatment volume (Section 6.07) |   |   |   |
|---|---|---|---|
| 1.0 inch over all new impervious surface. Storage counted from the facility bottom to its lowest outlet. |   |   |   |
| Surface | Area (ac) | Counted by applicant | Comment |
| Roofs | 0.62 | Yes |   |
| Bituminous, main lot | 1.02 | Yes |   |
| Bituminous, entrance drive and front lot | 0.38 | Yes | Drains to DP-2, not to Basin 1. Allowed only under 6.07(c). |
| Compacted aggregate storage yard | 1.32 | No | Impervious under 6.02 and 6.05(c) |
| New impervious surface, Section 6.02 | 3.34 | 2.02 | Column C: applicant's total |
| Required and provided |   |   |   |
| Item | Our check | Applicant | Comment |
| Required volume (cf) | 12124.2 | 7332.6 | Area x 1.0 in |
| Provided in Basin 1, bottom to lowest outlet (cf) | 7892 | 7892 | el 1344.0 to 1345.0, average end area |
| Surplus or (shortfall) (cf) | -4232.2 | 559.4 |   |
| Provided as share of required | 0.6509 | 1.0763 |   |
| Standard met? | No | Yes | Section 6.07(a), (b) |
| Where the required volume comes from |   |   |   |
| Item | Volume (cf) | Area (ac) | Comment |
| From surfaces that drain to Basin 1 | 10744.8 | 2.96 | Basin 1 is short of this too, before the drive and front lot are added |
| From the drive and front lot (DP-2 side) | 1379.4 | 0.38 | May be provided elsewhere on the property if it cannot practicably reach a facility, 6.07(c) |
| What the required volume means for the present basin shape |   |   |   |
| Item | Value | Unit | Comment |
| Elevation at which the present basin holds the required volume | 1345.46 | ft | Solved in the 1345 to 1346 step. Valid while the result falls in that step. |
| Rise of the lowest outlet needed to hold it | 0.4589 | ft | Routed as Case C on the Peaks sheet. A test of how much room there is, not a proposed design. |

**Sheet: Groundwater**

| Separation to seasonally high water table (Sections 6.02, 6.08(b)(1), 6.09(b)) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The seasonally high water table is the higher of the top of mottling and any measured water level. |   |   |   |   |   |   |   |   |   |
| Boring | In basin footprint? | Ground (ft) | Depth to mottling (ft) | Depth to 24-hr water (ft) | Mottling el (ft) | Measured water el (ft) | Seasonally high water table (ft) | Bottom el 1344.0 above it (ft) | 3.0 ft met? |
| SB-3 | Yes | 1347.3 | 4.8 | 9.4 | 1342.5 | 1337.9 | 1342.5 | 1.5 | No |
| SB-4 | Yes | 1345.9 | 3.1 | 8.2 | 1342.8 | 1337.7 | 1342.8 | 1.2 | No |
| SB-1 | No | 1352.3 | 3.7 | 12.6 | 1348.6 | 1339.7 | 1348.6 | n/a | for information |
| SB-2 | No | 1351.6 | 3.9 | 12.2 | 1347.7 | 1339.4 | 1347.7 | n/a | for information |
| SB-5 | No | 1351.7 | 4.2 | 12 | 1347.5 | 1339.7 | 1347.5 | n/a | for information |
| Source: ISG 26-0419, Table 1 and boring logs. Borings SB-3 and SB-4 were drilled September 10, 2026. ISG notes the levels were read at the end of a dry late summer and that water should be expected to perch above them. |   |   |   |   |   |   |   |   |   |
| Result |   |   |   |   |   |   |   |   |   |
| Least separation in the footprint (ft) |   |   |   |   | 1.2 | Applicant: 6.1 ft, from the 24-hour water levels |   |   |   |
| Infiltration allowed on separation? |   |   |   |   | No | Section 6.08(b)(1) |   |   |   |
| Lowest bottom elevation with 3.0 ft at both borings (ft) |   |   |   |   | 1345.8 | Separation only. The measured rate would still rule out infiltration. |   |   |   |
| If the basin becomes a filter (Section 6.09) |   |   |   |   |   |   |   |   |   |
| Media bottom with the surface at el 1344.0 and 18 in of media (ft) |   |   |   |   | 1342.5 | Least media depth in 6.09(a) |   |   |   |
| Media bottom above seasonally high water table (ft) |   |   |   |   | -0.3 | Negative means below it |   |   |   |
| Liner required at that elevation? |   |   |   |   | Yes | Section 6.09(b) |   |   |   |
| Lowest media bottom that avoids a liner (ft) |   |   |   |   | 1345.8 | Filter surface would then be at least 1.5 ft higher |   |   |   |
| Outlet pipe invert at OCS-1 (ft) |   |   |   |   | 1343.5 | C3. Above the media bottom in row 18, so an underdrain could not drain to it |   |   |   |

**Sheet: Infiltration**

| Design infiltration rate and drawdown (Section 6.08(b)(2), (c), (d)) |   |   |   |   |   |
|---|---|---|---|---|---|
| Readings from ISG 26-0419, Table 2. The design rate is one-half of the lowest rate measured in the footprint. |   |   |   |   |   |
| Elapsed time (min) | IT-1 drop (in) | IT-1 rate (in/hr) | IT-2 drop (in) | IT-2 rate (in/hr) |   |
| 30 | 0.38 | 0.76 | 0.24 | 0.48 |   |
| 60 | 0.33 | 0.66 | 0.2 | 0.4 |   |
| 90 | 0.3 | 0.6 | 0.17 | 0.34 |   |
| 120 | 0.28 | 0.56 | 0.15 | 0.3 |   |
| 150 | 0.26 | 0.52 | 0.14 | 0.28 |   |
| 180 | 0.26 | 0.52 | 0.14 | 0.28 |   |
| 210 | 0.26 | 0.52 | 0.14 | 0.28 |   |
| 240 | 0.26 | 0.52 | 0.14 | 0.28 |   |
| Field rate, average of last four readings |   | 0.52 |   | 0.28 |   |
| Design rate and drawdown |   |   |   |   |   |
| Item | Our check | Applicant | Limit | Our check meets it? | Comment |
| Field rate used (in/hr) | 0.28 | 0.4 |   |   | Applicant averaged the two tests |
| Design infiltration rate (in/hr) | 0.14 | 0.4 | 0.2 | No | 6.08(b)(2), (c). Applicant applied no factor |
| Pool depth, bottom to lowest outlet (in) | 12 | 12 |   |   | el 1344.0 to 1345.0 |
| Drawdown time (hr) | 85.7143 | 30 | 48 | No | 6.08(d) |
| Deepest pool that drains in 48 hours (in) | 6.72 | 19.2 |   |   | For information. The rate itself already rules out infiltration. |
| Tests and borings under 6.08(a): two borings and two tests are in the footprint; both test pits were dug to el 1344.0; the borings reach el 1331.3 (SB-3) and 1329.9 (SB-4), more than 5 ft below the bottom. Met. |   |   |   |   |   |

**Sheet: Basin**

| Basin 1 stage, storage, freeboard and overflow (Section 6.10) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stage and area from sheet C3 and report Appendix B. |   |   |   |   |   |   |
| Level | Elevation (ft) | Area (sf) | Cumulative storage (cf) | Applicant storage (cf) | Difference (cf) |   |
| Basin bottom | 1344 | 7000 | 0 | 0 | 0 |   |
| Orifice invert, lowest outlet | 1345 | 8784 | 7892 | 7892 | 0 |   |
|   | 1346 | 10696 | 17632 | 17632 | 0 |   |
|   | 1347 | 12736 | 29348 | 29348 | 0 |   |
| Emergency overflow | 1348 | 14904 | 43168 | 43168 | 0 |   |
| Berm top | 1349 | 17200 | 59220 | 59220 | 0 |   |
| Freeboard, overflow, floors and slopes |   |   |   |   |   |   |
| Item | Limit | Applicant | Met? | Our check | Met? | Comment |
| 100-year high water level (ft) |   | 1347.93 |   | 1347.92 |   | Ours: Case A, as modeled |
| Freeboard, berm top over high water (ft) | 1 | 1.07 | Yes | 1.0775 | Yes | 6.10(a) |
| Emergency overflow over high water (ft) | 0 | 0.07 | Yes | 0.0775 | Yes | 6.10(b). Riprap on C2 |
| Lowest floor over high water (ft) | 2 | 3.37 | Yes | 3.3775 | Yes | 6.10(c). Building C |
| Steepest side slope (H:1V) | 3 | 3 | Yes | 3 | Yes | 6.10(d) |
| These checks pass for the basin as drawn, with less than 0.1 ft to spare on freeboard and overflow. They must be run again for the revised basin: see Case C on the Peaks sheet, where holding the required volume in the present shape puts the 100-year level over the emergency overflow. |   |   |   |   |   |   |

**Sheet: Runoff**

| Curve numbers, travel time and runoff depth |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rebuilds the applicant's subcatchment inputs from their parts, then computes runoff depth by the NRCS equation. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cover | TR-55 CN | EX-1 (ac) | EX-2 (ac) | PR-1 (ac) | PR-2 (ac) | PR-3 (ac) |   |   |   |   |   |   |   |
| Woods, good, HSG D | 77 | 6.1 | 0.9 | 0 | 0.85 | 3.35 |   |   |   |   |   |   |   |
| Meadow, HSG D | 78 | 2.42 | 2.98 | 0 | 1.7 | 0.38 |   |   |   |   |   |   |   |
| Lawn, good, HSG D | 80 | 0 | 0 | 2.03 | 0.75 | 0 |   |   |   |   |   |   |   |
| Gravel surface, HSG D | 91 | 0 | 0 | 1.32 | 0 | 0 |   |   |   |   |   |   |   |
| Roof, bituminous | 98 | 0 | 0 | 1.64 | 0.38 | 0 |   |   |   |   |   |   |   |
| Area (ac) |   | 8.52 | 3.88 | 4.99 | 3.68 | 3.73 |   |   |   |   |   |   |   |
| Composite CN |   | 77.284 | 77.768 | 88.8257 | 80.2418 | 77.1019 |   |   |   |   |   |   |   |
| Applicant CN |   | 77.3 | 77.8 | 88.8 | 80.2 | 77.1 |   |   |   |   |   |   |   |
| S (in) = 1000/CN - 10 |   | 2.9393 | 2.8588 | 1.258 | 2.4623 | 2.9699 |   |   |   |   |   |   |   |
| Time of concentration (min), below |   | 24.043 | 21.7542 | 10 | 11.6839 | 19.1052 |   |   |   |   |   |   |   |
| Applicant Tc (min) |   | 24 | 21.7 | 10 | 11.7 | 19.1 |   |   |   |   |   |   |   |
| Area balance: existing |   | 12.4 | ac |   |   |   |   |   |   |   |   |   |   |
| Area balance: proposed |   | 12.4 | ac. Both equal the 12.40-ac parcel. |   |   |   |   |   |   |   |   |   |   |
| Curve numbers match TR-55 for HSG D in good condition, so existing land is not overstated (6.05(d)). CN 91 for the aggregate yard is allowed for peak rates (6.05(c)). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time of concentration, TR-55 (2-year depth in the sheet-flow equation) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Node | Sheet flow n | Length (ft) | Slope | Sheet (min) | Shallow (min) | Channel (min) | Tc (min) |   | Shallow length (ft) | Slope | K (fps) | Channel (ft) | V (fps) |
| EX-1 | 0.4 | 100 | 0.025 | 22.2204 | 1.8226 | 0 | 24.043 |   | 330 | 0.035 | 16.13 |   |   |
| EX-2 | 0.24 | 100 | 0.015 | 18.1139 | 1.307 | 2.3333 | 21.7542 |   | 200 | 0.025 | 16.13 | 350 | 2.5 |
| PR-1 | - | - | - | - | - | - | 10 |   | 10-min minimum, direct entry (accepted) |   |   |   |   |
| PR-2 | 0.24 | 50 | 0.025 | 8.481 | 0.8695 | 2.3333 | 11.6839 |   | 150 | 0.02 | 20.33 | 350 | 2.5 |
| PR-3 | 0.4 | 100 | 0.04 | 18.4121 | 0.6931 | 0 | 19.1052 |   | 150 | 0.05 | 16.13 |   |   |
| No sheet-flow length exceeds 100 ft (6.05(d)). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Runoff depth and volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Storm | Rain (in) | EX-1 (in) | EX-2 (in) | PR-1 (in) | PR-2 (in) | PR-3 (in) | DP-2 existing (cf) | DP-2 proposed (cf) | DP-2 change |   |   |   |   |
| 2-year | 2.5 | 0.7537 | 0.7767 | 1.4417 | 0.9016 | 0.7451 | 10939.6 | 12044.4 | 0.101 |   |   |   |   |
| 10-year | 3.7 | 1.6005 | 1.6345 | 2.5267 | 1.8146 | 1.5878 | 23021.4 | 24239.6 | 0.0529 |   |   |   |   |
| 100-year | 5.9 | 3.4199 | 3.4677 | 4.6195 | 3.7156 | 3.4019 | 48840.8 | 49634.8 | 0.0163 |   |   |   |   |
| Article 6 limits the peak rate at DP-2, not the total volume. The volume change is shown because the neighbor asked how much water reaches the ditch. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Peaks**

| Peak rates at each discharge point (Section 6.06) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Applicant's peaks against our unit-hydrograph run (sheets UH, Rating, Hyd\_\*) and the TR-55 graphical method. |   |   |   |   |   |   |   |   |   |   |
| 1. Compliance at each discharge point |   |   |   |   |   |   |   |   |   |   |
| Discharge point and storm | Applicant existing (cfs) | Applicant proposed (cfs) | Change (cfs) | Change (%) | Met? | Our existing (cfs) | Our proposed (cfs) | Change (cfs) | Change (%) | Met? |
| DP-1 tributary, 2-year | 6.11 | 3.86 | -2.25 | -0.3682 | Yes | 6.0288 | 3.8248 | -2.2039 | -0.3656 | Yes |
| DP-1 tributary, 10-year | 13.73 | 10.31 | -3.42 | -0.2491 | Yes | 13.5673 | 10.223 | -3.3442 | -0.2465 | Yes |
| DP-1 tributary, 100-year | 29.71 | 25.63 | -4.08 | -0.1373 | Yes | 29.3787 | 25.426 | -3.9527 | -0.1345 | Yes |
| DP-2 road ditch, 2-year | 3.06 | 4.37 | 1.31 | 0.4281 | No | 3.0116 | 4.3412 | 1.3296 | 0.4415 | No |
| DP-2 road ditch, 10-year | 6.75 | 8.94 | 2.19 | 0.3244 | No | 6.6538 | 8.8729 | 2.2191 | 0.3335 | No |
| DP-2 road ditch, 100-year | 14.42 | 18.15 | 3.73 | 0.2587 | No | 14.2467 | 18.0028 | 3.756 | 0.2636 | No |
| Sum of both, 2-year (not a standard) | 9.17 | 8.23 | -0.94 | -0.1025 | n/a | 9.0404 | 8.166 | -0.8744 | -0.0967 | n/a |
| Sum of both, 10-year (not a standard) | 20.48 | 19.25 | -1.23 | -0.0601 | n/a | 20.2211 | 19.096 | -1.1251 | -0.0556 | n/a |
| Sum of both, 100-year (not a standard) | 44.13 | 43.78 | -0.35 | -0.0079 | n/a | 43.6254 | 43.4288 | -0.1966 | -0.0045 | n/a |
| Report Table 3 compares only the sums in the last three rows. Section 6.06(a) applies at each discharge point. DP-1 "ours" is Case A, the 6-in orifice in the applicant's model. |   |   |   |   |   |   |   |   |   |   |
| 2. Time of peak in the road ditch (DP-2), our run |   |   |   |   |   |   |   |   |   |   |
| Storm | Existing (hr) | Proposed (hr) | Earlier by (min) |   |   |   |   |   |   |   |
| 2-year | 12.14 | 12.04 | 6 |   |   |   |   |   |   |   |
| 10-year | 12.14 | 12.04 | 6 |   |   |   |   |   |   |   |
| 100-year | 12.12 | 12.02 | 6 |   |   |   |   |   |   |   |
| 3. Basin 1 outlet cases |   |   |   |   |   |   |   |   |   |   |
| Case and storm | Orifice (in) | Orifice invert (ft) | Weir crest (ft) | Applicant outflow (cfs) | Our outflow (cfs) | Applicant high water (ft) | Our high water (ft) | DP-1 total (cfs) | DP-1 existing, ours (cfs) | DP-1 met? |
| Case A (as modeled, 6 in), 2-year | 6 | 1345 | 1346.2 | 1.09 | 1.0927 | 1346.29 | 1346.29 | 3.8248 | 6.0288 | Yes |
| Case A (as modeled, 6 in), 10-year | 6 | 1345 | 1346.2 | 4.17 | 4.1704 | 1346.95 | 1346.95 | 10.223 | 13.5673 | Yes |
| Case A (as modeled, 6 in), 100-year | 6 | 1345 | 1346.2 | 11.76 | 11.7189 | 1347.93 | 1347.92 | 25.426 | 29.3787 | Yes |
| Case B (as drawn on C3, 8 in), 2-year | 8 | 1345 | 1346.2 |   | 1.5571 |   | 1346.19 | 4.3882 | 6.0288 | Yes |
| Case B (as drawn on C3, 8 in), 10-year | 8 | 1345 | 1346.2 |   | 4.5285 |   | 1346.87 | 10.6448 | 13.5673 | Yes |
| Case B (as drawn on C3, 8 in), 100-year | 8 | 1345 | 1346.2 |   | 11.8294 |   | 1347.81 | 25.5471 | 29.3787 | Yes |
| Case C (test, outlet raised), 2-year | 6 | 1345.46 | 1346.66 |   | 0.95 |   | 1346.68 | 3.7848 | 6.0288 | Yes |
| Case C (test, outlet raised), 10-year | 6 | 1345.46 | 1346.66 |   | 3.6635 |   | 1347.33 | 9.6604 | 13.5673 | Yes |
| Case C (test, outlet raised), 100-year | 6 | 1345.46 | 1346.66 |   | 14.9599 |   | 1348.2 | 28.7287 | 29.3787 | Yes |
| Case C, 100-year freeboard to berm top (ft) |   |   |   |   |   |   | 0.7953 | No | 1.0 ft, 6.10(a) |   |
| Case C, emergency overflow over high water (ft) |   |   |   |   |   |   | -0.2047 | No | 0 ft, 6.10(b) |   |
| Case B shows that the orifice mismatch does not break the rate limit at DP-1 and lowers the 100-year level slightly. Case C lifts the orifice and weir together, in the present basin shape, to the elevation that holds the required volume. It is a test of the room available, not a proposed design. |   |   |   |   |   |   |   |   |   |   |
| 4. Peak by node: applicant, our unit-hydrograph run and TR-55 graphical method |   |   |   |   |   |   |   |   |   |   |
| Node and storm | Applicant (cfs) | Our UH run (cfs) | UH vs applicant | Ia/P used | Runoff (in) | log qu | TR-55 (cfs) | TR-55 vs applicant | PR-2 at or below EX-2? |   |
| EX-1, 2-year | 6.11 | 6.0288 | -0.0133 | 0.2351 | 0.7537 | 2.7193 | 5.2571 | -0.1396 |   |   |
| EX-1, 10-year | 13.73 | 13.5673 | -0.0119 | 0.1589 | 1.6005 | 2.7489 | 11.9502 | -0.1296 |   |   |
| EX-1, 100-year | 29.71 | 29.3787 | -0.0112 | 0.1 | 3.4199 | 2.7717 | 26.911 | -0.0942 |   |   |
| EX-2, 2-year | 3.06 | 3.0116 | -0.0158 | 0.2287 | 0.7767 | 2.7439 | 2.6109 | -0.1467 |   |   |
| EX-2, 10-year | 6.75 | 6.6538 | -0.0142 | 0.1545 | 1.6345 | 2.7719 | 5.86 | -0.1319 |   |   |
| EX-2, 100-year | 14.42 | 14.2467 | -0.012 | 0.1 | 3.4677 | 2.7924 | 13.0349 | -0.0961 |   |   |
| PR-1, 2-year | 9.93 | 9.8469 | -0.0084 | 0.1006 | 1.4417 | 2.9324 | 9.6205 | -0.0312 |   |   |
| PR-1, 10-year | 17.17 | 17.0126 | -0.0092 | 0.1 | 2.5267 | 2.9326 | 16.8667 | -0.0177 |   |   |
| PR-1, 100-year | 30.54 | 30.2261 | -0.0103 | 0.1 | 4.6195 | 2.9326 | 30.8377 | 0.0097 |   |   |
| PR-2, 2-year | 4.37 | 4.3412 | -0.0066 | 0.197 | 0.9016 | 2.8791 | 3.9242 | -0.102 |   |   |
| PR-2, 10-year | 8.94 | 8.8729 | -0.0075 | 0.1331 | 1.8146 | 2.8978 | 8.2456 | -0.0777 |   |   |
| PR-2, 100-year | 18.15 | 18.0028 | -0.0081 | 0.1 | 3.7156 | 2.9075 | 17.266 | -0.0487 |   |   |
| PR-3, 2-year | 2.98 | 2.9488 | -0.0105 | 0.2376 | 0.7451 | 2.7686 | 2.5486 | -0.1448 |   |   |
| PR-3, 10-year | 6.68 | 6.5966 | -0.0125 | 0.1605 | 1.5878 | 2.7965 | 5.7919 | -0.133 |   |   |
| PR-3, 100-year | 14.42 | 14.2848 | -0.0094 | 0.1007 | 3.4019 | 2.8182 | 13.0448 | -0.0954 |   |   |
| PR-2 with lawn as drawn, 2-year | - | - | - | 0.2009 | 0.885 | 2.8779 | 3.8418 | - | No |   |
| PR-2 with lawn as drawn, 10-year | - | - | - | 0.1358 | 1.791 | 2.897 | 8.1242 | - | No |   |
| PR-2 with lawn as drawn, 100-year | - | - | - | 0.1 | 3.6837 | 2.9075 | 17.1178 | - | No |   |
| TR-55 Type II coefficients (Exhibit 4-II) |   |   |   |   |   |   |   |   |   |   |
| Ia/P | C0 | C1 | C2 |   |   |   |   |   |   |   |
| 0.1 | 2.5532 | -0.6151 | -0.164 |   |   |   |   |   |   |   |
| 0.3 | 2.4653 | -0.6226 | -0.1166 |   |   |   |   |   |   |   |
| 0.35 | 2.419 | -0.6159 | -0.0882 |   |   |   |   |   |   |   |
| 0.4 | 2.3641 | -0.5986 | -0.0562 |   |   |   |   |   |   |   |
| 0.45 | 2.2924 | -0.57 | -0.0228 |   |   |   |   |   |   |   |

… (5 more rows in the original file)

(2 charts on this sheet)

**Sheet: Security &amp; dates**

| Financial assurance and review clock (Sections 6.13(b), 6.15) |   |   |
|---|---|---|
| Amounts from Form SW-1 item 4. |   |   |
| Item | Value | Comment |
| Basin, forebay and berm | 41200 | Form SW-1 item 4 |
| Outlet structure and pipe | 11900 |   |
| Erosion and sediment control | 15300 |   |
| Estimated cost | 68400 | Matches the form. Will change with the redesign. |
| Required, 125 percent | 85500 | Section 6.13(b) |
| Offered, letter of credit | 68400 | Form SW-1 item 4 |
| Shortfall at the present estimate | 17100 |   |
| Review clock | Date | Comment |
| Application received | 2026-11-16 | Form SW-1 |
| 60th day | 2027-01-15 | Section 6.15. Matches the form. |
| Planning Commission | 2027-01-07 | Form SW-1 |
| Town Board | 2027-01-12 | Form SW-1 |
| Last day to give extension notice | 2027-01-14 | Before the first 60 days end |
| 60th day plus a full 60-day extension | 2027-03-16 | Longest single extension in Section 6.15 |

**Sheet: UH**

| Type II rainfall and unit hydrograph ordinates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NRCS dimensionless unit hydrograph (peak factor 484) at a 0.02-hr step, stored in reverse order for the convolution on the Hyd sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Node | EX-1 | EX-2 | PR-1 | PR-2 | PR-3 |   |   |   |   |   |
| Time step (hr) | 0.02 |   |   | Tp (hr) = D/2 + 0.6 Tc | 0.2504 | 0.2275 | 0.11 | 0.1268 | 0.2011 |   |   |   |   |   |
|   |   |   |   | Sum of raw ordinates | 16.724 | 15.2046 | 7.3516 | 8.4735 | 13.4294 |   |   |   |   |   |
| Time (hr) | P/P24 | t/Tp | q/qp | k (reversed) | EX-1 raw | EX-2 raw | PR-1 raw | PR-2 raw | PR-3 raw | EX-1 cfs/in | EX-2 cfs/in | PR-1 cfs/in | PR-2 cfs/in | PR-3 cfs/in |
| 0 | 0 | 0 | 0 | 63 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.1 | 0.001 | 0.1 | 0.03 | 62 | 0.0005 | 0 | 0 | 0 | 0 | 0.0125 | 0 | 0 | 0 | 0 |
| 0.2 | 0.002 | 0.2 | 0.1 | 61 | 0.0013 | 0 | 0 | 0 | 0 | 0.033 | 0 | 0 | 0 | 0 |
| 0.3 | 0.003 | 0.3 | 0.19 | 60 | 0.0021 | 0 | 0 | 0 | 0 | 0.0535 | 0 | 0 | 0 | 0 |
| 0.4 | 0.0041 | 0.4 | 0.31 | 59 | 0.0029 | 0 | 0 | 0 | 0 | 0.074 | 0 | 0 | 0 | 0 |
| 0.5 | 0.0051 | 0.5 | 0.47 | 58 | 0.0037 | 0 | 0 | 0 | 0 | 0.0945 | 0 | 0 | 0 | 0 |
| 0.6 | 0.0062 | 0.6 | 0.66 | 57 | 0.0045 | 0 | 0 | 0 | 0 | 0.115 | 0 | 0 | 0 | 0 |
| 0.7 | 0.0072 | 0.7 | 0.82 | 56 | 0.0053 | 0.0008 | 0 | 0 | 0 | 0.137 | 0.01 | 0 | 0 | 0 |
| 0.8 | 0.0083 | 0.8 | 0.93 | 55 | 0.0063 | 0.0017 | 0 | 0 | 0 | 0.1616 | 0.0213 | 0 | 0 | 0 |
| 0.9 | 0.0094 | 0.9 | 0.99 | 54 | 0.0072 | 0.0025 | 0 | 0 | 0 | 0.1862 | 0.0326 | 0 | 0 | 0 |
| 1 | 0.0105 | 1 | 1 | 53 | 0.0082 | 0.0034 | 0 | 0 | 0 | 0.2108 | 0.0439 | 0 | 0 | 0 |
| 1.1 | 0.0116 | 1.1 | 0.99 | 52 | 0.0092 | 0.0043 | 0 | 0 | 0 | 0.2354 | 0.0552 | 0 | 0 | 0 |
| 1.2 | 0.0127 | 1.2 | 0.93 | 51 | 0.0101 | 0.0052 | 0 | 0 | 0 | 0.26 | 0.067 | 0 | 0 | 0 |
| 1.3 | 0.0138 | 1.3 | 0.86 | 50 | 0.0111 | 0.0063 | 0 | 0 | 0.0003 | 0.2861 | 0.0806 | 0 | 0 | 0.0037 |
| 1.4 | 0.015 | 1.4 | 0.78 | 49 | 0.0127 | 0.0073 | 0 | 0 | 0.0013 | 0.3271 | 0.0941 | 0 | 0 | 0.0176 |
| 1.5 | 0.0161 | 1.5 | 0.68 | 48 | 0.0143 | 0.0084 | 0 | 0 | 0.0023 | 0.3681 | 0.1077 | 0 | 0 | 0.0315 |
| 1.6 | 0.0173 | 1.6 | 0.56 | 47 | 0.0164 | 0.0094 | 0 | 0 | 0.0032 | 0.4211 | 0.1213 | 0 | 0 | 0.0455 |
| 1.7 | 0.0184 | 1.7 | 0.46 | 46 | 0.0188 | 0.0105 | 0 | 0 | 0.0042 | 0.4826 | 0.1349 | 0 | 0 | 0.0594 |
| 1.8 | 0.0196 | 1.8 | 0.39 | 45 | 0.0212 | 0.0119 | 0 | 0 | 0.0053 | 0.5457 | 0.153 | 0 | 0 | 0.074 |
| 1.9 | 0.0208 | 1.9 | 0.33 | 44 | 0.0244 | 0.0137 | 0 | 0 | 0.0065 | 0.6278 | 0.1756 | 0 | 0 | 0.0907 |
| 2 | 0.022 | 2 | 0.28 | 43 | 0.0276 | 0.0156 | 0 | 0 | 0.0077 | 0.7098 | 0.2009 | 0 | 0 | 0.1074 |
| 2.1 | 0.0232 | 2.2 | 0.207 | 42 | 0.0315 | 0.0183 | 0 | 0 | 0.0089 | 0.8095 | 0.2348 | 0 | 0 | 0.1241 |
| 2.2 | 0.0244 | 2.4 | 0.147 | 41 | 0.0359 | 0.0209 | 0 | 0 | 0.0101 | 0.9223 | 0.2687 | 0 | 0 | 0.1408 |
| 2.3 | 0.0257 | 2.6 | 0.107 | 40 | 0.0404 | 0.0244 | 0 | 0 | 0.0114 | 1.038 | 0.3135 | 0 | 0 | 0.1599 |
| 2.4 | 0.0269 | 2.8 | 0.077 | 39 | 0.0464 | 0.0279 | 0 | 0 | 0.0134 | 1.1918 | 0.3587 | 0 | 0 | 0.1878 |
| 2.5 | 0.0281 | 3 | 0.055 | 38 | 0.0524 | 0.0323 | 0 | 0 | 0.0156 | 1.3457 | 0.4155 | 0 | 0 | 0.2184 |
| 2.6 | 0.0294 | 3.2 | 0.04 | 37 | 0.06 | 0.0371 | 0 | 0 | 0.0186 | 1.54 | 0.4777 | 0 | 0 | 0.2602 |
| 2.7 | 0.0306 | 3.4 | 0.029 | 36 | 0.0687 | 0.0427 | 0 | 0 | 0.0218 | 1.7657 | 0.5491 | 0 | 0 | 0.3046 |
| 2.8 | 0.0319 | 3.6 | 0.021 | 35 | 0.0777 | 0.0493 | 0 | 0 | 0.0257 | 1.9962 | 0.6339 | 0 | 0 | 0.3603 |
| 2.9 | 0.0332 | 3.8 | 0.015 | 34 | 0.0897 | 0.0563 | 0 | 0 | 0.03 | 2.3039 | 0.7239 | 0 | 0 | 0.4198 |
| 3 | 0.0345 | 4 | 0.011 | 33 | 0.1017 | 0.0659 | 0 | 0 | 0.0355 | 2.6116 | 0.8483 | 0 | 0 | 0.4964 |
| 3.1 | 0.0358 | 4.5 | 0.005 | 32 | 0.1159 | 0.0756 | 0 | 0 | 0.0413 | 2.9763 | 0.9727 | 0 | 0 | 0.5777 |
| 3.2 | 0.0371 | 5 | 0 | 31 | 0.1319 | 0.0883 | 0 | 0.0011 | 0.0487 | 3.3866 | 1.1358 | 0 | 0.0245 | 0.6822 |
| 3.3 | 0.0384 |   |   | 30 | 0.1482 | 0.1015 | 0 | 0.0027 | 0.0567 | 3.8074 | 1.3055 | 0 | 0.059 | 0.7944 |
| 3.4 | 0.0398 |   |   | 29 | 0.1722 | 0.1172 | 0 | 0.0043 | 0.0677 | 4.4228 | 1.5079 | 0 | 0.0936 | 0.9476 |
| 3.5 | 0.0411 |   |   | 28 | 0.1962 | 0.1348 | 0 | 0.006 | 0.0792 | 5.0381 | 1.7341 | 0 | 0.1318 | 1.109 |
| 3.6 | 0.0425 |   |   | 27 | 0.223 | 0.155 | 0.0009 | 0.0079 | 0.0941 | 5.7265 | 1.9947 | 0.0311 | 0.1732 | 1.318 |
| 3.7 | 0.0439 |   |   | 26 | 0.2521 | 0.1814 | 0.0027 | 0.0098 | 0.1097 | 6.4752 | 2.334 | 0.0933 | 0.2147 | 1.5365 |
| 3.8 | 0.0452 |   |   | 25 | 0.2817 | 0.208 | 0.0045 | 0.0122 | 0.1296 | 7.2358 | 2.6754 | 0.1555 | 0.2662 | 1.815 |
| 3.9 | 0.0466 |   |   | 24 | 0.3216 | 0.24 | 0.0066 | 0.0155 | 0.1508 | 8.2614 | 3.0882 | 0.2271 | 0.3387 | 2.1112 |
| 4 | 0.048 |   |   | 23 | 0.3679 | 0.2721 | 0.0088 | 0.0202 | 0.1806 | 9.4493 | 3.5009 | 0.3018 | 0.4423 | 2.5291 |
| 4.1 | 0.0494 |   |   | 22 | 0.4201 | 0.3131 | 0.011 | 0.0262 | 0.2112 | 10.7905 | 4.0288 | 0.3764 | 0.5746 | 2.9575 |
| 4.2 | 0.0508 |   |   | 21 | 0.4829 | 0.3625 | 0.0146 | 0.0339 | 0.2475 | 12.4027 | 4.664 | 0.5009 | 0.7418 | 3.4659 |
| 4.3 | 0.0523 |   |   | 20 | 0.5633 | 0.4195 | 0.0199 | 0.0435 | 0.2852 | 14.4681 | 5.3966 | 0.6813 | 0.952 | 3.9942 |
| 4.4 | 0.0538 |   |   | 19 | 0.6591 | 0.49 | 0.0268 | 0.0554 | 0.336 | 16.9296 | 6.3039 | 0.9177 | 1.2141 | 4.7046 |
| 4.5 | 0.0553 |   |   | 18 | 0.7425 | 0.5815 | 0.036 | 0.0728 | 0.3966 | 19.0701 | 7.4808 | 1.232 | 1.5939 | 5.5536 |
| 4.6 | 0.0568 |   |   | 17 | 0.8139 | 0.6858 | 0.0482 | 0.0949 | 0.4689 | 20.9039 | 8.8229 | 1.6488 | 2.0782 | 6.566 |
| 4.7 | 0.0583 |   |   | 16 | 0.8755 | 0.7737 | 0.065 | 0.1224 | 0.57 | 22.4879 | 9.9537 | 2.2244 | 2.6805 | 7.9825 |
| 4.8 | 0.0598 |   |   | 15 | 0.9312 | 0.8453 | 0.0879 | 0.1574 | 0.6879 | 23.9185 | 10.8747 | 3.0083 | 3.4472 | 9.6321 |
| 4.9 | 0.0614 |   |   | 14 | 0.9792 | 0.9086 | 0.1179 | 0.2047 | 0.7859 | 25.1492 | 11.69 | 4.0349 | 4.483 | 11.0045 |
| 5 | 0.063 |   |   | 13 | 0.9962 | 0.9644 | 0.1579 | 0.2618 | 0.8648 | 25.5865 | 12.4078 | 5.4038 | 5.7324 | 12.1094 |
| 5.1 | 0.0646 |   |   | 12 | 0.9958 | 0.9945 | 0.2136 | 0.3347 | 0.9338 | 25.5777 | 12.7952 | 7.3108 | 7.3285 | 13.0757 |
| 5.2 | 0.0662 |   |   | 11 | 0.9771 | 0.9967 | 0.28 | 0.4359 | 0.9906 | 25.0963 | 12.823 | 9.5818 | 9.5435 | 13.8712 |
| 5.3 | 0.0679 |   |   | 10 | 0.9285 | 0.9774 | 0.3791 | 0.5878 | 0.9995 | 23.848 | 12.5746 | 12.9728 | 12.8711 | 13.9958 |

… (87 more rows in the original file)

**Sheet: Rating**

| Basin 1 stage, storage and discharge for routing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Three outlet cases. The dark header row gives the outlet used in each case. Change the blue cells to test another outlet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case A. As modeled: 6-in orifice |   |   |   |   |   |   | Case B. As drawn on C3: 8-in orifice |   |   |   |   |   |   | Case C. Test: outlet raised to hold the required volume |   |
| Orifice (in) |   | 6 |   |   |   |   | Orifice (in) |   | 8 |   |   |   |   | Orifice (in) |   |
| Orifice invert |   | 1345 |   |   |   |   | Orifice invert |   | 1345 |   |   |   |   | Orifice invert |   |
| Weir crest |   | 1346.2 |   |   |   |   | Weir crest |   | 1346.2 |   |   |   |   | Weir crest |   |
| Below a full orifice, flow is scaled by (head/diameter)^1.5, which reproduces the applicant's table. The outlet pipe is not a control. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Elev (ft) | Storage above outlet (cf) | Orifice (cfs) | Weir (cfs) | Overflow (cfs) | Total out (cfs) | 2S/dt + O (cfs) | Elev (ft) | Storage above outlet (cf) | Orifice (cfs) | Weir (cfs) | Overflow (cfs) | Total out (cfs) | 2S/dt + O (cfs) | Elev (ft) | Storage above outlet (cf) |
| 1345 | 0 | 0 | 0 | 0 | 0 | 0 | 1345 | 0 | 0 | 0 | 0 | 0 | 0 | 1345.46 | 0 |
| 1345.05 | 441.59 | 0.0149 | 0 | 0 | 0.0149 | 12.2813 | 1345.05 | 441.59 | 0.0199 | 0 | 0 | 0.0199 | 12.2863 | 1345.5 | 429.524 |
| 1345.1 | 887.96 | 0.0423 | 0 | 0 | 0.0423 | 24.7078 | 1345.1 | 887.96 | 0.0564 | 0 | 0 | 0.0564 | 24.7219 | 1345.55 | 862.794 |
| 1345.15 | 1339.11 | 0.0777 | 0 | 0 | 0.0777 | 37.2752 | 1345.15 | 1339.11 | 0.1036 | 0 | 0 | 0.1036 | 37.3011 | 1345.59 | 1299.81 |
| 1345.2 | 1795.04 | 0.1196 | 0 | 0 | 0.1196 | 49.9818 | 1345.2 | 1795.04 | 0.1594 | 0 | 0 | 0.1594 | 50.0217 | 1345.64 | 1740.57 |
| 1345.25 | 2255.75 | 0.1671 | 0 | 0 | 0.1671 | 62.8269 | 1345.25 | 2255.75 | 0.2228 | 0 | 0 | 0.2228 | 62.8826 | 1345.68 | 2185.08 |
| 1345.3 | 2721.24 | 0.2197 | 0 | 0 | 0.2197 | 75.8097 | 1345.3 | 2721.24 | 0.2929 | 0 | 0 | 0.2929 | 75.8829 | 1345.72 | 2633.34 |
| 1345.35 | 3191.51 | 0.2768 | 0 | 0 | 0.2768 | 88.9299 | 1345.35 | 3191.51 | 0.3691 | 0 | 0 | 0.3691 | 89.0222 | 1345.77 | 3085.34 |
| 1345.4 | 3666.56 | 0.3382 | 0 | 0 | 0.3382 | 102.187 | 1345.4 | 3666.56 | 0.451 | 0 | 0 | 0.451 | 102.3 | 1345.81 | 3541.08 |
| 1345.45 | 4146.39 | 0.4036 | 0 | 0 | 0.4036 | 115.581 | 1345.45 | 4146.39 | 0.5381 | 0 | 0 | 0.5381 | 115.716 | 1345.86 | 4000.58 |
| 1345.5 | 4631 | 0.4727 | 0 | 0 | 0.4727 | 129.112 | 1345.5 | 4631 | 0.6303 | 0 | 0 | 0.6303 | 129.269 | 1345.9 | 4463.82 |
| 1345.55 | 5120.39 | 0.5178 | 0 | 0 | 0.5178 | 142.751 | 1345.55 | 5120.39 | 0.7271 | 0 | 0 | 0.7271 | 142.96 | 1345.95 | 4930.8 |
| 1345.6 | 5614.56 | 0.5593 | 0 | 0 | 0.5593 | 156.519 | 1345.6 | 5614.56 | 0.8285 | 0 | 0 | 0.8285 | 156.788 | 1345.99 | 5401.53 |
| 1345.65 | 6113.51 | 0.5979 | 0 | 0 | 0.5979 | 170.418 | 1345.65 | 6113.51 | 0.9342 | 0 | 0 | 0.9342 | 170.754 | 1346.03 | 5876.09 |
| 1345.7 | 6617.24 | 0.6342 | 0 | 0 | 0.6342 | 184.446 | 1345.7 | 6617.24 | 1.0177 | 0 | 0 | 1.0177 | 184.83 | 1346.08 | 6354.63 |
| 1345.75 | 7125.75 | 0.6685 | 0 | 0 | 0.6685 | 198.606 | 1345.75 | 7125.75 | 1.0849 | 0 | 0 | 1.0849 | 199.022 | 1346.12 | 6837.17 |
| 1345.8 | 7639.04 | 0.7011 | 0 | 0 | 0.7011 | 212.897 | 1345.8 | 7639.04 | 1.1482 | 0 | 0 | 1.1482 | 213.344 | 1346.17 | 7323.71 |
| 1345.85 | 8157.11 | 0.7323 | 0 | 0 | 0.7323 | 227.319 | 1345.85 | 8157.11 | 1.2081 | 0 | 0 | 1.2081 | 227.794 | 1346.21 | 7814.25 |
| 1345.9 | 8679.96 | 0.7622 | 0 | 0 | 0.7622 | 241.872 | 1345.9 | 8679.96 | 1.2652 | 0 | 0 | 1.2652 | 242.375 | 1346.26 | 8308.78 |
| 1345.95 | 9207.59 | 0.791 | 0 | 0 | 0.791 | 256.557 | 1345.95 | 9207.59 | 1.3199 | 0 | 0 | 1.3199 | 257.086 | 1346.3 | 8807.31 |
| 1346 | 9740 | 0.8188 | 0 | 0 | 0.8188 | 271.374 | 1346 | 9740 | 1.3723 | 0 | 0 | 1.3723 | 271.928 | 1346.34 | 9309.83 |
| 1346.05 | 10277.4 | 0.8456 | 0 | 0 | 0.8456 | 286.328 | 1346.05 | 10277.4 | 1.4229 | 0 | 0 | 1.4229 | 286.905 | 1346.39 | 9816.35 |
| 1346.1 | 10819.8 | 0.8716 | 0 | 0 | 0.8716 | 301.422 | 1346.1 | 10819.8 | 1.4717 | 0 | 0 | 1.4717 | 302.022 | 1346.43 | 10326.9 |
| 1346.15 | 11367.4 | 0.8969 | 0 | 0 | 0.8969 | 316.657 | 1346.15 | 11367.4 | 1.5189 | 0 | 0 | 1.5189 | 317.279 | 1346.48 | 10841.4 |
| 1346.2 | 11920 | 0.9215 | 0 | 0 | 0.9215 | 332.033 | 1346.2 | 11920 | 1.5647 | 0 | 0 | 1.5647 | 332.676 | 1346.52 | 11359.9 |
| 1346.25 | 12477.8 | 0.9454 | 0.0503 | 0 | 0.9957 | 347.6 | 1346.25 | 12477.8 | 1.6092 | 0.0503 | 0 | 1.6595 | 348.264 | 1346.57 | 11882.4 |
| 1346.3 | 13040.6 | 0.9688 | 0.1423 | 0 | 1.1111 | 363.35 | 1346.3 | 13040.6 | 1.6525 | 0.1423 | 0 | 1.7948 | 364.034 | 1346.61 | 12408.9 |
| 1346.35 | 13608.5 | 0.9916 | 0.2614 | 0 | 1.253 | 379.268 | 1346.35 | 13608.5 | 1.6947 | 0.2614 | 0 | 1.9561 | 379.971 | 1346.65 | 12939.4 |
| 1346.4 | 14181.6 | 1.0138 | 0.4025 | 0 | 1.4163 | 395.35 | 1346.4 | 14181.6 | 1.7359 | 0.4025 | 0 | 2.1384 | 396.072 | 1346.7 | 13473.9 |
| 1346.45 | 14759.8 | 1.0357 | 0.5625 | 0 | 1.5982 | 411.591 | 1346.45 | 14759.8 | 1.7761 | 0.5625 | 0 | 2.3386 | 412.332 | 1346.74 | 14012.4 |
| 1346.5 | 15343 | 1.057 | 0.7394 | 0 | 1.7964 | 427.991 | 1346.5 | 15343 | 1.8154 | 0.7394 | 0 | 2.5548 | 428.749 | 1346.79 | 14554.9 |
| 1346.55 | 15931.4 | 1.0779 | 0.9318 | 0 | 2.0097 | 444.547 | 1346.55 | 15931.4 | 1.8539 | 0.9318 | 0 | 2.7857 | 445.323 | 1346.83 | 15101.4 |
| 1346.6 | 16524.8 | 1.0985 | 1.1384 | 0 | 2.2369 | 461.259 | 1346.6 | 16524.8 | 1.8916 | 1.1384 | 0 | 3.03 | 462.052 | 1346.88 | 15651.9 |
| 1346.65 | 17123.3 | 1.1186 | 1.3584 | 0 | 2.477 | 478.126 | 1346.65 | 17123.3 | 1.9286 | 1.3584 | 0 | 3.287 | 478.936 | 1346.92 | 16206.4 |
| 1346.7 | 17727 | 1.1384 | 1.591 | 0 | 2.7294 | 495.146 | 1346.7 | 17727 | 1.9649 | 1.591 | 0 | 3.5559 | 495.973 | 1346.96 | 16764.9 |
| 1346.75 | 18335.8 | 1.1579 | 1.8355 | 0 | 2.9934 | 512.32 | 1346.75 | 18335.8 | 2.0005 | 1.8355 | 0 | 3.836 | 513.162 | 1347.01 | 17327.4 |
| 1346.8 | 18949.6 | 1.177 | 2.0914 | 0 | 3.2684 | 529.646 | 1346.8 | 18949.6 | 2.0355 | 2.0914 | 0 | 4.1269 | 530.505 | 1347.05 | 17894 |
| 1346.85 | 19568.5 | 1.1959 | 2.3582 | 0 | 3.5541 | 547.125 | 1346.85 | 19568.5 | 2.0699 | 2.3582 | 0 | 4.4281 | 547.999 | 1347.1 | 18464.9 |
| 1346.9 | 20192.6 | 1.2144 | 2.6355 | 0 | 3.8499 | 564.755 | 1346.9 | 20192.6 | 2.1037 | 2.6355 | 0 | 4.7392 | 565.645 | 1347.14 | 19040 |
| 1346.95 | 20821.8 | 1.2327 | 2.9228 | 0 | 4.1555 | 582.538 | 1346.95 | 20821.8 | 2.137 | 2.9228 | 0 | 5.0599 | 583.442 | 1347.19 | 19619.4 |
| 1347 | 21456 | 1.2507 | 3.2199 | 0 | 4.4706 | 600.471 | 1347 | 21456 | 2.1698 | 3.2199 | 0 | 5.3898 | 601.39 | 1347.23 | 20203.1 |
| 1347.05 | 22095.5 | 1.2684 | 3.5265 | 0 | 4.7949 | 618.559 | 1347.05 | 22095.5 | 2.2021 | 3.5265 | 0 | 5.7286 | 619.493 | 1347.27 | 20791 |
| 1347.1 | 22740.4 | 1.2859 | 3.8422 | 0 | 5.1281 | 636.807 | 1347.1 | 22740.4 | 2.234 | 3.8422 | 0 | 6.0761 | 637.755 | 1347.32 | 21383.1 |
| 1347.15 | 23390.8 | 1.3032 | 4.1668 | 0 | 5.4699 | 655.214 | 1347.15 | 23390.8 | 2.2654 | 4.1668 | 0 | 6.4321 | 656.176 | 1347.36 | 21979.5 |
| 1347.2 | 24046.6 | 1.3202 | 4.5 | 0 | 5.8202 | 673.78 | 1347.2 | 24046.6 | 2.2963 | 4.5 | 0 | 6.7963 | 674.756 | 1347.41 | 22580.1 |
| 1347.25 | 24707.8 | 1.337 | 4.8417 | 0 | 6.1787 | 692.505 | 1347.25 | 24707.8 | 2.3269 | 4.8417 | 0 | 7.1686 | 693.495 | 1347.45 | 23185 |
| 1347.3 | 25374.4 | 1.3536 | 5.1916 | 0 | 6.5452 | 711.389 | 1347.3 | 25374.4 | 2.357 | 5.1916 | 0 | 7.5486 | 712.392 | 1347.49 | 23794.1 |
| 1347.35 | 26046.4 | 1.37 | 5.5496 | 0 | 6.9196 | 730.43 | 1347.35 | 26046.4 | 2.3868 | 5.5496 | 0 | 7.9364 | 731.447 | 1347.54 | 24407.5 |
| 1347.4 | 26723.8 | 1.3863 | 5.9154 | 0 | 7.3017 | 749.63 | 1347.4 | 26723.8 | 2.4162 | 5.9154 | 0 | 8.3316 | 750.66 | 1347.58 | 25025.1 |
| 1347.45 | 27406.7 | 1.4023 | 6.2889 | 0 | 7.6912 | 768.989 | 1347.45 | 27406.7 | 2.4453 | 6.2889 | 0 | 8.7342 | 770.032 | 1347.63 | 25647 |
| 1347.5 | 28095 | 1.4181 | 6.67 | 0 | 8.0882 | 788.505 | 1347.5 | 28095 | 2.474 | 6.67 | 0 | 9.144 | 789.561 | 1347.67 | 26273.1 |
| 1347.55 | 28788.7 | 1.4338 | 7.0585 | 0 | 8.4923 | 808.179 | 1347.55 | 28788.7 | 2.5024 | 7.0585 | 0 | 9.5609 | 809.247 | 1347.72 | 26903.5 |

… (29 more rows and more columns in the original file)

**Sheet: Hyd\_2yr**

| 2-year storm: rainfall excess, hydrographs and Basin 1 routing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All flows in cfs at a 0.02-hr step to hour 14. Basin 1 starts full to the lowest outlet with no infiltration (6.06(b)). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rain (in) |   | 2.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Rainfall excess in the step (in) |   |   |   |   | Subcatchment flow (cfs) |   |   |   |   | Case A: 6-in orifice, as modeled |   |
| Maximum |   |   |   |   |   |   |   |   | 6.0288 | 3.0116 | 9.8469 | 4.3412 | 2.9488 |   |   |
| Step | Time (hr) | P/P24 | Rain (in) | EX-1 | EX-2 | PR-1 | PR-2 | PR-3 | EX-1 | EX-2 | PR-1 | PR-2 | PR-3 | 2S/dt+O | Rating row |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 0.02 | 0.0002 | 0.0005 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2 | 0.04 | 0.0004 | 0.001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 3 | 0.06 | 0.0006 | 0.0015 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 4 | 0.08 | 0.0008 | 0.002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 5 | 0.1 | 0.001 | 0.0025 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 6 | 0.12 | 0.0012 | 0.003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 7 | 0.14 | 0.0014 | 0.0035 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 8 | 0.16 | 0.0016 | 0.004 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 9 | 0.18 | 0.0018 | 0.0045 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 10 | 0.2 | 0.002 | 0.005 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 11 | 0.22 | 0.0022 | 0.0055 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 12 | 0.24 | 0.0024 | 0.006 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 13 | 0.26 | 0.0026 | 0.0065 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 14 | 0.28 | 0.0028 | 0.007 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 15 | 0.3 | 0.003 | 0.0075 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 16 | 0.32 | 0.0032 | 0.008 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 17 | 0.34 | 0.0034 | 0.0086 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 18 | 0.36 | 0.0037 | 0.0092 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 19 | 0.38 | 0.0039 | 0.0097 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 20 | 0.4 | 0.0041 | 0.0103 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 21 | 0.42 | 0.0043 | 0.0107 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 22 | 0.44 | 0.0045 | 0.0112 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 23 | 0.46 | 0.0047 | 0.0118 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 24 | 0.48 | 0.0049 | 0.0123 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 25 | 0.5 | 0.0051 | 0.0127 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 26 | 0.52 | 0.0053 | 0.0133 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 27 | 0.54 | 0.0055 | 0.0138 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 28 | 0.56 | 0.0058 | 0.0144 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 29 | 0.58 | 0.006 | 0.0149 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 30 | 0.6 | 0.0062 | 0.0155 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 31 | 0.62 | 0.0064 | 0.016 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 32 | 0.64 | 0.0066 | 0.0165 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 33 | 0.66 | 0.0068 | 0.017 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 34 | 0.68 | 0.007 | 0.0175 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 35 | 0.7 | 0.0072 | 0.018 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 36 | 0.72 | 0.0074 | 0.0186 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 37 | 0.74 | 0.0076 | 0.0191 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 38 | 0.76 | 0.0079 | 0.0197 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 39 | 0.78 | 0.0081 | 0.0202 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 40 | 0.8 | 0.0083 | 0.0208 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 41 | 0.82 | 0.0085 | 0.0213 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 42 | 0.84 | 0.0087 | 0.0219 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 43 | 0.86 | 0.009 | 0.0224 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 44 | 0.88 | 0.0092 | 0.023 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 45 | 0.9 | 0.0094 | 0.0235 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 46 | 0.92 | 0.0096 | 0.024 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 47 | 0.94 | 0.0098 | 0.0246 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 48 | 0.96 | 0.0101 | 0.0251 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 49 | 0.98 | 0.0103 | 0.0257 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 50 | 1 | 0.0105 | 0.0262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 51 | 1.02 | 0.0107 | 0.0268 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 52 | 1.04 | 0.0109 | 0.0273 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 53 | 1.06 | 0.0112 | 0.0279 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

… (647 more rows and more columns in the original file)

… (2 more sheets in the original file: Hyd\_10yr, Hyd\_100yr)

## SWP-2026-017\_Review\_Letter.docx

[Open the file](output/SWP-2026-017_Review_Letter.docx) · Word document, 43 KB

December 18, 2026

Harold Friedman, Zoning Administrator  
Town of Halvorson

**Re:** SWP-2026-017, Halvorson Road Boat & RV Storage, for Halvorson Road Storage LLC  
Reviewed: stormwater report and plans C1 to C4 (October 30, 2026), model export (October 29, 2026), geotechnical report ISG 26-0419 (September 25, 2026), Form SW-1 (November 13, 2026)

Dear Mr. Friedman:

#### Recommendation

We recommend **revision and resubmittal** under Section 6.14(a)(3) of Article 6. Much of the application meets the ordinance, but three problems need design changes:

- **More water to the road ditch.** Peak flow to the Halvorson Road ditch rises by 26 to 43 percent in the three design storms. Section 6.06(a) allows no increase at any discharge point.

- **Infiltration is prohibited at Basin 1.** The basin bottom is 1.2 ft above the seasonally high water table, where 3.0 ft is required. The soil is also too slow: 0.14 inch per hour, where 0.2 is the minimum (Section 6.08(b)).

- **Treatment volume is 4,232 cubic feet (cf) short.** The compacted aggregate yard was left out of the impervious area (Sections 6.02 and 6.07(a)).

Approval with conditions is not open to the Town, because the fixes change the basin’s type, size and outlet and the drainage to the ditch (Section 6.14(b)). Denial is not warranted now: the applicant has not declined to revise, and Section 6.09 gives a path for sites where infiltration is prohibited (Section 6.14(c)).

**What the Town needs to do.** Send the applicant a written extension notice by **Thursday, January 14, 2027**, giving the reason and the length. The 60-day period ends January 15, before a revised design can be submitted and reviewed. Under Minn. Stat. 15.99, a request not denied in time is approved; please confirm the notice with the Town’s attorney. Please also forward this letter to Ms. Hicks and ask the applicant to confirm in writing that it will revise the application. It should not be approved at the January meetings.

#### Compliance summary

| **Section**     | **Standard**                                                            | **Submitted / our check**                                                                                                                              | **Met?**    |
|-----------------|-------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| 6.04            | Application contents                                                    | Form, report, plans, borings, tests and cost estimate received. Maintenance agreement may follow.                                                      | Yes         |
| 6.05, 6.06(b)   | Storms, methods and start of basin routing                              | Town depths, NRCS method, Type II storm. Our rebuilt curve numbers and travel times match. Routing starts at the orifice, with no infiltration credit. | Yes         |
| 6.06(a)         | No increase in peak flow at the tributary (DP-1)                        | 2-yr 6.11 to 3.86 cubic feet per second (cfs); 10-yr 13.73 to 10.31; 100-yr 29.71 to 25.63. Our run agrees within 2%.                                  | Yes         |
| 6.06(a)         | No increase in peak flow at the road ditch (DP-2)                       | Rises in all three storms. See comment 1.                                                                                                              | **No**      |
| 6.07(a), (b)    | Treatment volume, 1.0 inch over new impervious surface                  | Report: 7,892 cf provided, 7,333 cf required. Our check: 12,124 cf required.                                                                           | **No**      |
| 6.08(a)         | Two borings and two tests in the footprint                              | SB-3, SB-4, IT-1 and IT-2. Depths and test elevation meet the rule.                                                                                    | Yes         |
| 6.08(b)(1)      | Bottom 3.0 ft above seasonally high water table                         | Report: 6.1 ft. Our check: 1.5 ft at SB-3, 1.2 ft at SB-4.                                                                                             | **No**      |
| 6.08(b)(2), (c) | Design infiltration rate at least 0.2 in/hr                             | Report: 0.40 in/hr. Our check: 0.14 in/hr.                                                                                                             | **No**      |
| 6.08(d)         | Drains within 48 hours                                                  | Report: 30 hours. Our check: 86 hours.                                                                                                                 | **No**      |
| 6.08(b)(3), (e) | No fueling or repair runoff; pretreatment                               | None proposed on site. Forebay for the main lot, 9-ft grass strip for the yard.                                                                        | Yes         |
| 6.10(a), (b)    | Berm 1.0 ft over 100-year level; armored overflow at or above it        | 1.07 ft of freeboard. Overflow at el 1348.0 is 0.07 ft above the 100-year level. Recheck after redesign (comment 4).                                   | Yes         |
| 6.10(c), (d)    | Floors 2.0 ft over 100-year level; slopes 3:1 or flatter                | Lowest floor is 3.37 ft above. Slopes are 4:1 inside, 3:1 outside.                                                                                     | Yes         |
| 6.11            | No work within 50 ft of the stream’s ordinary high water level (OHWL)   | Grading stays 53 ft away. One silt fence row scales inside the buffer (comment 6).                                                                     | **In part** |
| 6.12(a)         | Perimeter control, doubled toward the tributary; exit; ditch protection | Exit and ditch checks shown. Fence is single north of the buildings.                                                                                   | **No**      |
| 6.12(b)         | Soil stabilized in 7 days on land draining to the tributary             | C4 note 2 says 14 days.                                                                                                                                | **No**      |
| 6.13(b)         | Financial assurance, 125% of estimate                                   | \$68,400 offered. \$85,500 required at the present estimate.                                                                                           | **No**      |

#### Comments for the applicant

“Report” is the October 30 stormwater report. Our calculations are in the enclosed workbook.

1.  **Road ditch peak flow, DP-2 (Section 6.06(a) not met).**

> Report Table 3 adds the two discharge points together. The ordinance applies at each one. Appendix A shows the increase at DP-2, where the entrance drive and front lot (0.38 ac) sheet drain to the ditch with no control (C2, note 2):

| **Storm** | **Existing = limit (cfs)** | **Proposed (cfs)** | **Increase** | **Our check (cfs)** | **Met?** |
|-----------|----------------------------|--------------------|--------------|---------------------|----------|
| 2-year    | 3.06                       | 4.37               | 43%          | 3.01 to 4.34        | **No**   |
| 10-year   | 6.75                       | 8.94               | 32%          | 6.65 to 8.87        | **No**   |
| 100-year  | 14.42                      | 18.15              | 26%          | 14.25 to 18.00      | **No**   |

> **Options.** Article 6 sets the limit, not the method. The applicant may send some or all of this pavement to the north side, detain it on the south side, pave less, or combine these. DP-1 has 2.25, 3.42 and 4.08 cfs of room as now designed. A south-side basin would have to meet Section 6.10, and there are no borings on that side.
>
> **Submit:** revised C2 and report, with existing and proposed peaks at each discharge point in place of Table 3. Also correct the PR-2 lawn area: the model has 0.75 ac, but the disturbance limit on C2 leaves about 0.2 ac. That correction alone does not cure DP-2.

2.  **Infiltration at Basin 1 (Sections 6.08(b)(1), (b)(2) and (d) not met).**

> Report Section 7 measures separation from the 24-hour water levels. Section 6.02 uses the higher of mottling and measured water. Mottling is at el 1342.5 in SB-3 and el 1342.8 in SB-4 (ISG Table 1), which leaves 1.5 and 1.2 ft below the el 1344.0 bottom. The report also averages the two field rates. Section 6.08(c) takes one-half of the lowest: 0.28 / 2 = 0.14 in/hr. At that rate the 12-inch pool takes 86 hours to drain. The separation and the rate each prohibit infiltration on their own.
>
> **Options.** Section 6.09 requires filtration instead: at least 18 inches of engineered media with an underdrain, drained within 48 hours, with pretreatment. A wet pond is not accepted here (Section 6.09(c)). Raising the basin would restore infiltration only with a bottom at el 1345.8 or higher and new tests at that elevation with a lowest rate of at least 0.40 in/hr.
>
> **Elevations to watch.** With the surface at el 1344.0, the media bottom is el 1342.5 or lower. That is below the seasonally high water table, so a liner is required (Section 6.09(b)), and below the el 1343.5 outlet pipe invert on C3. A media bottom at el 1345.8 or higher needs no liner.
>
> **Submit:** a filter design with media, underdrain, liner and outlet elevations, pretreatment sizes and drawdown.

3.  **Treatment volume (Section 6.07(a) not met).**

> Report Table 4 counts 2.02 ac and calls the aggregate yard pervious. C2 shows the yard as 8 inches of compacted Class 5. Compacted aggregate used for storage is impervious (Sections 6.02 and 6.05(c)); curve number 91 remains acceptable for peak rates. With the 1.32-ac yard the total is 3.34 ac and the required volume is 12,124 cf. Basin 1 holds 7,892 cf below its orifice.
>
> **Options.** Enlarge the facility, add a second one on the property, or reduce new impervious surface. The 1,379 cf from the drive and front lot may be provided elsewhere only if that runoff cannot practicably reach a facility (Section 6.07(c)).
>
> **Submit:** corrected Table 4 and Form SW-1 item 3, and the reason for any use of Section 6.07(c).

4.  **Basin level after the redesign (Section 6.10(a), (b)).**

> The basin passes as drawn with only 0.07 ft to spare. If the orifice and weir were simply raised 0.46 ft to hold 12,124 cf in the present shape, our routing puts the 100-year level near el 1348.2. That is over the el 1348.0 overflow and leaves 0.8 ft of freeboard. A higher outlet alone is not enough.
>
> **Submit:** new 2-, 10- and 100-year routing, stage-storage table, freeboard, overflow and floor checks. For a filter, we will read “lowest outlet” in Sections 6.06(b) and 6.07(b) as the lowest outlet above the filter surface, not the underdrain. Include underdrain flow in the DP-1 peaks.

5.  **Orifice size does not match.**

> The report and model use a 6-inch orifice. C3 shows 8 inches. The 8-inch size would still pass at DP-1 (our run: up to 0.6 cfs more), but the plans must match the model. **Submit:** one size on C3, in the report and in the model.

6.  **Plan corrections for the tributary (Sections 6.11 and 6.12(a), (b)).**

> **Submit** a revised C4 that (a) changes note 2 from 14 to 7 days for land draining to the tributary; (b) doubles the silt fence north of the buildings, about 340 ft now shown single; and (c) moves the outer fence row north of the basin, which scales about 45 ft from the OHWL, out of the 50-ft buffer. On C2, give the size of the riprap apron at the 24-inch outlet. The pipe ends about 60 ft from the OHWL, which leaves about 10 ft before the buffer.

#### Items to close before a permit is issued

- **Maintenance agreement (Section 6.13(a)).** Not yet submitted. The Town must approve it, and the owner must sign and record it with the county. It should cover the final facility, including any filter media and underdrain.

- **Financial assurance (Section 6.13(b)).** 125 percent of the \$68,400 estimate is \$85,500, so the offer is \$17,100 short. Recalculate it on the revised design.

- **MPCA construction stormwater permit (Section 6.12(c)).** Not yet applied for. Proof of coverage must be filed before any ground is disturbed.

#### Neighbor comments

Curtis Black, 4403 Halvorson Road, wrote on December 2 about the ditch and culvert (Section 6.14(d)).

**Will less water reach the ditch on his side? No, not as designed.** The total for the whole property goes down only because the north side, which drains to the stream, goes down. On the road side, the property’s peak flow to the ditch goes up by about 43 percent in a 2-year storm, 32 percent in a 10-year storm and 26 percent in a 100-year storm, and it arrives about six minutes sooner. The total amount of water goes up by 2 to 10 percent. The cause is the one he names: the driveway and front lot slope to the road, and nothing holds that water back.

**Which way does the pond drain when it fills? North, to the stream.** Its outlet pipe and its emergency overflow both discharge on that side, away from the road culvert and his driveway.

**What happens next?** The ordinance does not allow a higher peak flow to the ditch. We recommend that the Town not approve the project until the design shows no increase in any of the three storms.

**Will that fix the flooding he has now? No.** It would keep the project from raising the peak. It would not enlarge the culvert. The application does not give the culvert’s capacity or the full area draining to it, and we did not assess them. The Town may wish to look at the culvert separately. Lights and traffic are outside this review.

#### Schedule

**January 7, 2027** Planning Commission. Present this letter; no approval.

**January 12** Town Board. If the applicant declines to revise, the Board should consider denial here (Section 6.14(c)).

**January 14** Last day to send the extension notice (Section 6.15).

**January 15** 60-day period ends.

**January 29** Suggested resubmittal date, to leave time for review and both meetings.

**March 16** Latest decision date if the Town extends by the full 60 days.

Sincerely,

Soo-ah Roberts, PH  
Principal Hydrologist  
Thompson Hill Water Resources, Inc.

Enclosure: check calculations (Excel workbook)  
cc: Svetlana Hicks, PE, Cloquet River Civil, PLLC (forwarded by the Town)
