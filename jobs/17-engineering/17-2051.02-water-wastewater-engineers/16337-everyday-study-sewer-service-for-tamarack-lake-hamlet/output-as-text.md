# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Tamarack\_Lake\_Calculation\_Workbook.xlsx

[Open the file](output/Tamarack_Lake_Calculation_Workbook.xlsx) · Excel workbook, 115 KB

**Sheet: Guide**

| Tamarack Lake sewer feasibility: calculation workbook |   |
|---|---|
| DRAFT. Supports the feasibility report to the Town of Ramsdell. April 2026 prices. Internal working file: the Parcels sheet holds lot-level records and should not be posted. |   |
| How to use it | Change blue numbers on Inputs (prices, mark-ups, loan terms, grant, criteria). Pipe sizes are blue on LPS. Summary and all four cost columns update. Look at Checks afterwards. |
| Colours | Blue on cream = typed input or source data. Black = formula. Light blue = totals. |
| Workbook checks | ALL OK |
| Summary | Four alternatives side by side, with key figures. |
| Inputs | Criteria (WWP-03 Rev. 6), April 2026 prices, financing, and layout judgments. |
| Parcels | 160 lots: EDU count and the test for which houses need a grinder pump under gravity. Internal. |
| Flow | EDU, average and peak flow, loads, pumping rates, approved connections, metered water use. |
| Sewers | Church Street and interceptor capacity, run by run. |
| Plant | Flow, load and peak tests against the permit and design. |
| Probes | 85 ledge probes turned into rock depth. |
| Gravity | Sewer layout, deeper spots, two pumping stations, rock. |
| LPS | Pressure main sizes, velocities, pump heads, flushing connections. |
| Route | Profile to Church Street and Mill Road; which point controls pressure. |
| Cost | Quantities x prices and mark-ups for all four alternatives. |
| Annual | O&amp;M, debt service, cost per EDU with and without the grant, and outside money needed. |
| Sensitivity | What moves the answer, and whether the choice holds. |
| Checks | Tie-outs to the Town letter and tests against WWP-03 limits. |
| Judgments to review |   |
| 1. Pumping rate | Gravity main station set at 120 gpm: the 116.5 gpm peak hour rounded up to 5 gpm. This is also the project peak in the existing sewers (WWP-03 3.2). |
| 2. Cove station | Placed on the Town drainage lot near N17, the nearest public land to the low point at N18. The Town says that lot is for drainage only, so it would need Town Board agreement. |
| 3. Lake outlet culvert | Gravity sewer dips to about 9.5 ft at S23 to pass under the 36-in culvert. This and the cove put about 310 LF in the 8 to 12 ft price band. |
| 4. Brook crossing | Priced at 240 ft of drilling: the surveyed 140 ft plus 50 ft each side for the pits. Set-back is an input. |
| 5. Church St manholes | Seven are replaced (22-16 to 22-22), every one that touches a replaced run. The 10-in pipe would meet existing 8-in PVC at 22-22, which passes the 80 percent test (see Sewers); design would confirm that joint. |
| 6. Flushing connections | Spaced at 600 ft along the main to Ramsdell as well as in the hamlet, because the low-pressure network runs straight to the connection. |
| 7. Rock | Average of the probes in each segment times trench width and length. Rock at pump basins, manholes and stations is left to contingency; Appendix A prices only trench rock. |
| 8. Grant | Taken as 25 percent of capital cost, as the Town asked. Actual eligibility is set by the State. |

**Sheet: Summary**

| Summary of results |   |   |   |   |
|---|---|---|---|---|
| Every figure on this sheet is a formula. |   |   |   |   |
|   | 1 Gravity, Church St | 2 Gravity, Mill Rd | 3 Low-pressure, Church St | 4 Low-pressure, Mill Rd |
| Construction cost | 9,558,951.55 | 9,040,059.77 | 6,698,951.10 | 6,210,579.33 |
| CAPITAL COST | 11470000 | 10850000 | 8040000 | 7450000 |
| Annual O&amp;M | 101073 | 102341 | 52183.4 | 53450.6 |
| Annual cost per EDU, no grant | 5095.87 | 4885.4 | 3580.35 | 3380.45 |
| Annual cost per EDU, with WIIA grant | 4085.62 | 3929.76 | 2872.21 | 2724.27 |
| Outside money needed for the target annual cost | 9,355,048.59 | 8,757,641.81 | 5,053,376.79 | 4,485,970.01 |
| as a share of capital cost | 0.8156 | 0.8072 | 0.6285 | 0.6021 |
| Capital plus 30-year present worth of O&amp;M | 13,272,062.43 | 12,674,655.64 | 8,970,390.63 | 8,402,983.85 |
| Rank by capital cost | 4 | 3 | 2 | 1 |
| Existing sewer runs over the limit on this route | 6 | 0 | 6 | 0 |
| Key figures |   |   |   |   |
| Existing developed lots | 146 |   |   |   |
| Existing EDU | 159.2 |   |   |   |
| Vacant buildable lots | 8 |   |   |   |
| Design EDU | 167.2 |   |   |   |
| Design average flow, gpd | 41800 |   |   |   |
| Project peak hour flow, gpm | 116.489 |   |   |   |
| Gravity pumping rate, gpm | 120 |   |   |   |
| Low-pressure design rate, gpm | 103.6 |   |   |   |
| Fullest Church St run: gravity rate | 1.0518 |   |   |   |
| Fullest Church St run: low-pressure rate | 0.9948 |   |   |   |
| Fullest interceptor run: gravity rate | 0.7385 |   |   |   |
| Fullest interceptor run: low-pressure rate | 0.724 |   |   |   |
| Plant flow after project, MGD | 0.6941 |   |   |   |
| share of permitted flow | 0.9255 |   |   |   |
| Homes needing a grinder pump even with gravity sewers | 53 |   |   |   |
| Highest grinder pump head, ft (limit 138) | 123.301 |   |   |   |
| Private property work, per lot (owner pays) | 5400 |   |   |   |
| Workbook checks | ALL OK |   |   |   |

**Sheet: Inputs**

| Inputs: change numbers here |   |   |   |
|---|---|---|---|
| Blue on cream = typed input. Everything else in the workbook follows. |   |   |   |
| Flow and load |   |   |   |
| Item | Value | Unit | Source / note |
| Flow per EDU | 250 | gpd | WWP-03 1.1 (2.5 persons x 100 gpd) |
| Persons per EDU | 2.5 | persons | WWP-03 1.1 |
| Flow per person | 100 | gpd | WWP-03 1.1 |
| BOD5 per person | 0.17 | lb/d | WWP-03 2.1 |
| TSS per person | 0.2 | lb/d | WWP-03 2.1 |
| Smallest vacant lot that may be built on | 10000 | sq ft | Town letter 4/22/2026 (zone R-10) |
| Existing sewers and plant |   |   |   |
| Item | Value | Unit | Source / note |
| Manning's n, existing sewers | 0.013 |   | WWP-03 3.1 |
| Deficient if future peak is above this share of full capacity | 0.8 |   | WWP-03 3.3 |
| FM-1 metered wet weather peak hour (interceptor) | 612 | gpm | Sewer file, Flow meters. Includes Church St flow |
| FM-2 metered wet weather peak hour (Church St) | 172 | gpm | Sewer file, Flow meters |
| Plant permitted flow, 12-month average | 0.75 | MGD | SPDES permit |
| Planning trigger, share of permitted flow | 0.95 |   | SPDES Special Condition 4 |
| Plant design max-month BOD5 | 1560 | lb/d | WPCF file, Permit and design |
| Plant design max-month TSS | 1700 | lb/d | WPCF file, Permit and design |
| Plant design peak hourly flow | 2.25 | MGD | WPCF file, Permit and design |
| Highest recorded peak hour | 1.71 | MGD | WPCF file, 12/18/2023 |
| Gravity layout |   |   |   |
| Item | Value | Unit | Source / note |
| Invert below road centreline, minimum | 7 | ft | WWP-03 5.1 |
| Trench below invert | 0.5 | ft | WWP-03 5.1 |
| Rock pay width, gravity trench | 4 | ft | WWP-03 5.1 |
| House needs its own grinder pump if below road by more than | 2.5 | ft | WWP-03 5.1 |
| Minimum sewer slope | 0.004 | ft/ft | WWP-03 5.1 |
| Lake outlet culvert: distance from N1 along S23 | 90 | ft | Survey field notes |
| Culvert crown below road | 4 | ft | Survey field notes |
| Culvert diameter | 3 | ft | Survey field notes (36-in CMP) |
| Clearance from culvert bottom to sewer invert (18 in. clear + pipe) | 2.3 | ft | Judgment: 1.5 ft clear, 0.7 ft sewer pipe, 0.1 ft culvert wall |
| Manhole added just upstream of culvert: distance from N1 | 100 | ft | Judgment |
| Cove station on Town drainage lot: road elevation there | 619.8 | ft | Parcel table, lot 42-3-15 |
| Wet well: pump-off level below incoming invert | 5 | ft | Judgment |
| Force mains and low-pressure mains |   |   |   |
| Item | Value | Unit | Source / note |
| Trench depth, force main and pressure main | 5.5 | ft | WWP-03 5.3, 5.4 |
| Rock pay width, force main and pressure main | 2.5 | ft | WWP-03 5.3, 5.4 |
| Pipe centreline below ground, for hydraulics | 5 | ft | Judgment (5.5 ft trench) |
| Hazen-Williams C, force main | 130 |   | WWP-03 5.3 |
| Force main inside diameter (nominal 4 in.) | 4 | in | Nominal bore |
| Hazen-Williams C, pressure sewer | 145 |   | WWP-03 5.4 |
| HDPE SDR 11 average inside diameter, 2 in. | 1.917 | in | IPS size, SDR 11 |
| HDPE SDR 11 average inside diameter, 3 in. | 2.826 | in | IPS size, SDR 11 |
| HDPE SDR 11 average inside diameter, 4 in. | 3.633 | in | IPS size, SDR 11 |
| Minimum velocity, force and pressure mains | 2 | ft/s | WWP-03 5.3, 5.4 |
| Maximum velocity, force mains | 6 | ft/s | WWP-03 5.3 |
| Low-pressure design rate: fixed part | 20 | gpm | WWP-03 5.4 |
| Low-pressure design rate: per EDU | 0.5 | gpm/EDU | WWP-03 5.4 |
| Maximum total head at any grinder pump | 138 | ft | WWP-03 5.4 |
| Grinder pump: lowest pumping level below grade at house | 6 | ft | Judgment, typical basin |
| Allowance for house service line and check valve | 5 | ft | Judgment |
| Flushing connection spacing, maximum | 600 | ft | WWP-03 5.4 |
| CR 41 hill crest: ground elevation | 664.2 | ft | Survey, force main routes |
| CR 41 hill crest: station (ft from Tamarack Rd / CR 41) | 1800 | ft | Survey, force main routes |
| Wick Brook crossing, 43+25 to 44+65 | 140 | ft | Survey, force main routes |
| Drilling set-back, each bank | 50 | ft | Judgment: entry and exit pits off the banks, room to get below the bed |
| Air valves on route, Church St | 1 | each | Hill crest near 18+00 |

… (48 more rows in the original file)

**Sheet: Parcels**

| Parcels: EDU count and grinder pump test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INTERNAL: lot-level records. From the parcel table of 4/30/2026; street addresses left out. Columns V to AB are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Use | Dwell. units | Occup. | Lot area, sq ft | Lake-front | Seg. | Road CL elev | Grade at house | Class | OWTS type | OWTS year | Repair permits | Dye test | OWTS to lake, ft | High GW, ft |
| 42-1-1 | RES | 1 | Y | 14200 | Y | S1 | 617.9 | 614.8 | Residential | ST/LF | 1968 | 2 | P | 52 | 1.5 |
| 42-1-2 | RES | 1 | S | 12580 | Y | S1 | 618.8 | 615.6 | Residential | CP | 1946 | 3 | NA | 107 | 1.5 |
| 42-1-3 | VAC |   |   | 13190 | Y | S1 | 619.8 |   | Association |   |   |   |   |   | 2 |
| 42-1-4 | RES | 1 | Y | 12630 | Y | S2 | 620.9 | 617.2 | Residential | CP | 1946 | 1 | F | 106 | 1.5 |
| 42-1-5 | RES | 1 | Y | 11680 | Y | S2 | 622 | 617.9 | Residential | ST/LF | 1961 | 1 | P | 58 | 3 |
| 42-1-6 | VAC |   |   | 15130 | Y | S3 | 623.4 |   | Private |   |   |   |   |   | 3 |
| 42-1-7 | RES | 1 | Y | 10490 | Y | S3 | 625.1 | 618 | Residential | CP | 1958 | 3 | P | 88 | 2 |
| 42-1-8 | RES | 1 | S | 15920 | Y | S4 | 626.9 | 621.6 | Residential | ST/LF | 1994 | 1 | P | 123 | 3.5 |
| 42-1-9 | RES | 1 | Y | 13860 | Y | S4 | 629 | 621.7 | Residential | CP | 1955 | 0 | NA | 57 | 2.5 |
| 42-1-10 | RES | 1 | Y | 10200 | Y | S4 | 630.4 | 620.5 | Residential | ST/LF | 1994 | 1 | F | 22 | 2 |
| 42-1-11 | RES | 2 | Y | 17220 | Y | S5 | 632.2 | 621.5 | Residential | CP | 1958 | 1 | P | 24 | 3.5 |
| 42-1-12 | RES | 1 | Y | 14490 | Y | S5 | 633.9 | 623.2 | Residential | ST/LF | 1949 | 0 | NA | 90 | 3.5 |
| 42-1-13 | RES | 1 | Y | 14710 | Y | S5 | 635.4 | 626.9 | Residential | ST/LF | 1968 | 1 | P | 79 | 4.5 |
| 42-1-14 | RES | 1 | Y | 14160 | Y | S6 | 637 | 626.4 | Residential | ST/LF | 1964 | 0 | F | 70 | 4.5 |
| 42-1-15 | RES | 1 | S | 14260 | Y | S6 | 638.7 | 623.8 | Residential | CP | 1958 | 1 | F | 28 | 2.5 |
| 42-1-16 | RES | 1 | Y | 10210 | Y | S6 | 640.2 | 623.5 | Residential | ST/LF | 1968 | 0 | P | 25 | 3.5 |
| 42-1-17 | RES | 1 | S | 9930 | Y | S7 | 641.6 | 626.3 | Residential | ST/LF | 1938 | 1 | F | 32 | 3.5 |
| 42-1-18 | RES | 1 | Y | 17760 | Y | S7 | 643.6 | 631.9 | Residential | ST/LF | 1986 | 1 | P | 121 | 4.5 |
| 42-1-19 | RES | 1 | S | 16340 | Y | S7 | 645.8 | 627 | Residential | ST/LF | 1958 | 1 | NA | 35 | 3.5 |
| 42-1-20 | RES | 1 | Y | 15010 | Y | S8 | 648.3 | 634.8 | Residential | ST/LF | 1972 | 1 | P | 124 | 3.5 |
| 42-1-21 | RES | 1 | Y | 14840 | Y | S8 | 650.8 | 634.6 | Residential | ST/LF | 2003 | 0 | P | 48 | 5.5 |
| 42-1-22 | RES | 1 | Y | 10120 | Y | S9 | 652.7 | 635.5 | Residential | CP | 1955 | 0 | P | 56 | 4.5 |
| 42-1-23 | RES | 1 | Y | 12970 | Y | S9 | 653.9 | 635.9 | Residential | ST/LF | 2018 | 0 | P | 44 | 5.5 |
| 42-1-24 | RES | 1 | Y | 10490 | Y | S9 | 654.5 | 639.2 | Residential | ST/LF | 1972 | 0 | NA | 68 | 5.5 |
| 42-1-25 | RES | 1 | Y | 13730 | Y | S10 | 654.2 | 638.2 | Residential | CP | 1958 | 1 | NA | 56 | 5 |
| 42-1-26 | RES | 1 | Y | 13710 | Y | S10 | 653.6 | 631.6 | Residential | ST/LF | 2003 | 0 | NA | 38 | 4.5 |
| 42-1-27 | RES | 1 | Y | 13080 | Y | S10 | 652.5 | 638.4 | Residential | ST/LF | 1961 | 1 | P | 55 | 6 |
| 42-1-28 | RES | 1 | Y | 13510 | Y | S11 | 651.2 | 634.2 | Residential | ST/LF | 2018 | 0 | NA | 107 | 5 |
| 42-1-29 | RES | 1 | Y | 12000 | Y | S11 | 650 | 637.4 | Residential | ST/LF | 2018 | 0 | NA | 63 | 6 |
| 42-1-30 | VAC |   |   | 13510 | Y | S11 | 648.5 |   | Association |   |   |   |   |   | 3.5 |
| 42-1-31 | RES | 1 | S | 11460 | Y | S12 | 646.7 | 634.4 | Residential | ST/LF | 1958 | 1 | F | 65 | 5 |
| 42-1-32 | RES | 1 | S | 11410 | Y | S12 | 644.9 | 633.8 | Residential | ST/LF | 1986 | 1 | NA | 135 | 4 |
| 42-1-33 | RES | 1 | S | 11120 | Y | S13 | 642.8 | 626 | Residential | ST/LF | 1964 | 2 | F | 31 | 2.5 |
| 42-1-34 | RES | 1 | S | 13370 | Y | S13 | 640.5 | 629.6 | Residential | ST/LF | 2011 | 0 | NA | 121 | 4 |
| 42-1-35 | RES | 1 | S | 11680 | Y | S14 | 638 | 623.8 | Residential | ST/LF | 2018 | 0 | P | 29 | 3.5 |
| 42-1-36 | RES | 1 | Y | 12350 | Y | S14 | 635.2 | 625.9 | Residential | CP | 1958 | 0 | P | 117 | 3 |
| 42-1-37 | RES | 1 | S | 16000 | Y | S14 | 632.1 | 621.2 | Residential | ST/LF | 1979 | 1 | P | 51 | 2.5 |
| 42-1-38 | RES | 1 | Y | 11720 | Y | S15 | 629.6 | 621.8 | Residential | CP | 1955 | 2 | P | 111 | 3.5 |
| 42-1-39 | RES | 1 | S | 14120 | Y | S15 | 627.4 | 619.6 | Residential | ST/LF | 1979 | 0 | P | 27 | 2.5 |
| 42-1-40 | RES | 1 | Y | 12320 | Y | S16 | 625.4 | 617.5 | Residential | ST/LF | 2011 | 0 | F | 42 | 2.5 |
| 42-1-41 | RES | 1 | S | 11910 | Y | S16 | 623.5 | 619.1 | Residential | ST/LF | 1986 | 2 | P | 56 | 2 |
| 42-1-42 | RES | 1 | S | 13480 | Y | S16 | 621.9 | 617 | Residential | CP | 1949 | 2 | F | 43 | 1.5 |
| 42-1-43 | RES | 1 | Y | 11000 | Y | S17 | 620.3 | 617.4 | Residential | ST/LF | 1979 | 1 | NA | 115 | 1.5 |
| 42-1-44 | RES | 1 | Y | 11410 | Y | S17 | 618.7 | 615.7 | Residential | ST/LF | 1994 | 0 | NA | 59 | 1.5 |
| 42-1-45 | VAC |   |   | 16850 | Y | S17 | 617.3 |   | Association |   |   |   |   |   | 1 |
| 42-1-46 | RES | 1 | S | 16890 | Y | S18 | 618.4 | 615 | Residential | CP | 1938 | 0 | F | 31 | 1.5 |
| 42-1-47 | RES | 1 | Y | 16080 | Y | S18 | 622.5 | 618.7 | Residential | ST/LF | 1952 | 3 | F | 125 | 2.5 |
| 42-1-48 | RES | 1 | S | 20670 | Y | S19 | 625.8 | 619.7 | Residential | CP | 1949 | 0 | NA | 41 | 3 |
| 42-1-49 | RES | 1 | Y | 12020 | Y | S19 | 631.7 | 624.8 | Residential | ST/LF | 1964 | 1 | F | 83 | 3.5 |
| 42-1-50 | RES | 1 | Y | 11770 | Y | S20 | 637 | 625.7 | Residential | CP | 1955 | 0 | NA | 38 | 3.5 |
| 42-1-51 | RES | 1 | Y | 10570 | Y | S20 | 640.5 | 624.4 | Residential | CP | 1952 | 0 | F | 28 | 2.5 |
| 42-1-52 | RES | 1 | Y | 17600 | Y | S21 | 641.2 | 625.7 | Residential | ST/LF | 2003 | 0 | P | 45 | 3.5 |
| 42-1-53 | RES | 1 | Y | 15220 | Y | S21 | 637 | 625.7 | Residential | CP | 1955 | 1 | P | 51 | 4 |
| 42-1-54 | RES | 1 | S | 13560 | Y | S22 | 631.6 | 620.4 | Residential | ST/LF | 1961 | 0 | F | 45 | 2.5 |
| 42-1-55 | RES | 1 | Y | 10160 | Y | S22 | 627.5 | 620.4 | Residential | CP | 1955 | 2 | F | 63 | 2 |
| 42-1-56 | RES | 1 | Y | 12820 | Y | S23 | 624.1 | 619.3 | Residential | CP | 1955 | 1 | P | 116 | 3 |
| 42-1-57 | NONRES |   |   | 15740 | Y | S23 | 619.8 | 616.9 | Non-residential | CP | 1946 | 5 | NA | 116 | 1 |

… (104 more rows and more columns in the original file)

**Sheet: Flow**

| Flow and load |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Equivalent dwelling units (EDU) |   |   |   |   |   |   |   |   |   |   |
| Use | Lots | Units | EDU | Avg flow, gpd |   |   |   |   |   |   |
| Homes | 141 | 145 | 145 | 36250 |   |   |   |   |   |   |
| Non-residential (restaurant, clubhouse, store, chapel, firehouse) | 5 |   | 14.2 | 3550 |   |   |   |   |   |   |
| Existing developed lots | 146 | 145 | 159.2 | 39800 |   |   |   |   |   |   |
| Vacant lots that may be built on (private, 10,000 sq ft or more) | 8 |   | 8 | 2000 |   |   |   |   |   |   |
| Design total | 154 |   | 167.2 | 41800 |   |   |   |   |   |   |
| Not counted: 3 Association lots (deed-restricted), 1 Town lot (drainage), and 2 private lots under 10,000 sq ft. |   |   |   |   |   |   |   |   |   |   |
| 2. Peak flows and loads |   |   |   |   |   |   |   |   |   |   |
|   | EDU | Avg flow, gpd | Population | Peak hour factor | Peak hour, gpm | BOD5, lb/d | TSS, lb/d |   |   |   |
| Tamarack Lake, whole project | 167.2 | 41800 | 418 | 4.013 | 116.489 | 71.06 | 83.6 |   |   |   |
| Tamarack Lake, area draining to the cove (N18) | 63 | 15750 | 157.5 | 4.1841 | 45.7635 | 26.775 | 31.5 |   |   |   |
| Approved connections not yet on line |   |   |   |   |   |   |   |   |   |   |
| Connection | EDU | Avg flow, gpd | Population | Peak hour factor | Peak hour, gpm | BOD5, lb/d | TSS, lb/d | Enters at | Church run no. | Interceptor run no. |
| WS-24-011, Church St | 14 | 3500 | 35 | 4.3436 | 10.5574 | 5.95 | 7 | MH 22-16 | 3 | 3 |
| WS-25-003, Mill Rd side | 128 | 32000 | 320 | 4.0664 | 90.3634 | 54.4 | 64 | INT-08 |   | 2 |
| WS-25-009, East trunk | 20 | 5000 | 50 | 4.3147 | 14.9816 | 8.5 | 10 | E-01 (plant only) |   |   |
| Total approved | 162 | 40500 | 405 |   | 115.902 | 68.85 | 81 |   |   |   |
| 3. Pumping rates |   |   |   |   |   |   |   |   |   |   |
|   | gpm | Basis |   |   |   |   |   |   |   |   |
| Gravity: main station at N1 | 120 | Peak hour rounded up to 5 gpm |   |   |   |   |   |   |   |   |
| Gravity: cove station near N18 | 80 | Larger of peak hour and 2 ft/s in a 4-in main |   |   |   |   |   |   |   |   |
| Low-pressure: design rate at the outlet | 103.6 | WWP-03 5.4 |   |   |   |   |   |   |   |   |
| Project peak used for existing sewers, gravity | 120 | WWP-03 3.2: pumping rate if higher |   |   |   |   |   |   |   |   |
| Project peak used for existing sewers, low-pressure | 103.6 | WWP-03 3.2 |   |   |   |   |   |   |   |   |
| 4. Design flow beside actual metered water use |   |   |   |   |   |   |   |   |   |   |
| Hamlet water use, 2025 | Q1 | Q2 | Q3 | Q4 | Year |   |   |   |   |   |
| Metered, kgal | 1640 | 2014 | 2647 | 1796 | 8097 |   |   |   |   |   |
| Days | 90 | 91 | 92 | 92 | 365 |   |   |   |   |   |
| Average, gpd | 18222.2 | 22131.9 | 28771.7 | 19521.7 | 22183.6 |   |   |   |   |   |
| Share of design flow for existing lots | 0.4578 | 0.5561 | 0.7229 | 0.4905 | 0.5574 |   |   |   |   |   |
| Year-round homes: average use per dwelling unit, gpd |   |   |   |   | 164.051 |   |   |   |   |   |
| Metered use is below design flow because 38 homes are seasonal and year-round homes use less than 250 gpd. WWP-03 counts seasonal homes in full (they tend to convert) and the 250 gpd includes normal infiltration. |   |   |   |   |   |   |   |   |   |   |
| 5. Need: counts from County and parcel records |   |   |   |   |   |   |   |   |   |   |
| Developed lots | 146 |   |   |   |   |   |   |   |   |   |
| Lots dye-tested in 2024 | 99 |   |   |   |   |   |   |   |   |   |
| Lots where dye surfaced | 33 |   |   |   |   |   |   |   |   |   |
| Lots with a repair permit since 2005 | 56 |   |   |   |   |   |   |   |   |   |
| Lots on cesspools | 40 |   |   |   |   |   |   |   |   |   |
| Lakefront developed lots | 53 |   |   |   |   |   |   |   |   |   |
| Lakefront systems closer than 100 ft to the lake | 39 |   |   |   |   |   |   |   |   |   |
| Developed lots with high groundwater within 4 ft | 63 |   |   |   |   |   |   |   |   |   |
| Seasonal homes | 38 |   |   |   |   |   |   |   |   |   |
| Developed lots with a system from before 1980 | 105 |   |   |   |   |   |   |   |   |   |

**Sheet: Sewers**

| Capacity of existing sewers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WWP-03 Section 3. Full-pipe capacity by Manning. Future peak = metered wet weather peak + approved connections at or upstream + project. Deficient if above the limit on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Church Street sewer, MH 22-14 to INT-09 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | U/S MH | D/S MH | Street | Dia, in | Mat. | Year | Length, ft | U/S invert | D/S invert | Slope | Full capacity, gpm | Metered peak, gpm | Approved peaks, gpm | % full, no project | GRAVITY future peak, gpm |
| 1 | 22-14 | 22-15 | Church St | 8 | VCP | 1958 | 242 | 616.8 | 615.3 | 0.0062 | 426.855 | 172 | 0 | 0.4029 | 292 |
| 2 | 22-15 | 22-16 | Church St | 8 | VCP | 1958 | 270 | 615.27 | 613.78 | 0.0055 | 402.767 | 172 | 0 | 0.427 | 292 |
| 3 | 22-16 | 22-17 | Church St | 8 | VCP | 1958 | 265 | 613.75 | 612.69 | 0.004 | 342.904 | 172 | 10.5574 | 0.5324 | 302.557 |
| 4 | 22-17 | 22-18 | Church St | 8 | VCP | 1958 | 256 | 612.66 | 611.87 | 0.0031 | 301.187 | 172 | 10.5574 | 0.6061 | 302.557 |
| 5 | 22-18 | 22-19 | Church St | 8 | VCP | 1958 | 270 | 611.84 | 611.08 | 0.0028 | 287.652 | 172 | 10.5574 | 0.6346 | 302.557 |
| 6 | 22-19 | 22-20 | Church St | 8 | VCP | 1958 | 251 | 611.05 | 610.22 | 0.0033 | 311.778 | 172 | 10.5574 | 0.5855 | 302.557 |
| 7 | 22-20 | 22-21 | Church St | 8 | VCP | 1958 | 268 | 610.19 | 609.12 | 0.004 | 342.584 | 172 | 10.5574 | 0.5329 | 302.557 |
| 8 | 22-21 | 22-22 | Church St | 8 | VCP | 1958 | 256 | 609.09 | 608.32 | 0.003 | 297.35 | 172 | 10.5574 | 0.6139 | 302.557 |
| 9 | 22-22 | 22-23 | Church St | 8 | PVC | 1997 | 262 | 608.29 | 606.93 | 0.0052 | 390.626 | 172 | 10.5574 | 0.4673 | 302.557 |
| 10 | 22-23 | 22-24 | Foundry Ln | 8 | PVC | 1997 | 256 | 606.9 | 605.49 | 0.0055 | 402.376 | 172 | 10.5574 | 0.4537 | 302.557 |
| 11 | 22-24 | INT-09 | Foundry Ln | 8 | PVC | 1997 | 251 | 605.46 | 602.7 | 0.011 | 568.539 | 172 | 10.5574 | 0.3211 | 302.557 |
|   | Highest / count |   |   |   |   |   |   |   |   |   |   |   |   | 0.6346 |   |
|   | LF replaced, 10-in |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | LF replaced, 12-in |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mill Road interceptor, INT-07 to plant influent INT-16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | U/S MH | D/S MH | Street | Dia, in | Mat. | Year | Length, ft | U/S invert | D/S invert | Slope | Full capacity, gpm | Metered peak, gpm | Approved peaks, gpm | % full, no project | GRAVITY future peak, gpm |
| 1 | INT-07 | INT-08 | Mill Rd / easement | 15 | RCP | 1971 | 344 | 602.95 | 602.4 | 0.0016 | 1158.91 | 612 | 0 | 0.5281 | 732 |
| 2 | INT-08 | INT-09 | Interceptor easement | 15 | RCP | 1971 | 345 | 602.38 | 601.86 | 0.0015 | 1125.22 | 612 | 90.3634 | 0.6242 | 822.363 |
| 3 | INT-09 | INT-10 | Interceptor easement | 15 | RCP | 1971 | 355 | 601.84 | 601.2 | 0.0018 | 1230.61 | 612 | 100.921 | 0.5793 | 832.921 |
| 4 | INT-10 | INT-11 | Interceptor easement | 15 | RCP | 1971 | 350 | 601.18 | 600.65 | 0.0015 | 1127.85 | 612 | 100.921 | 0.6321 | 832.921 |
| 5 | INT-11 | INT-12 | Interceptor easement | 15 | RCP | 1971 | 356 | 600.63 | 600.02 | 0.0017 | 1199.74 | 612 | 100.921 | 0.5942 | 832.921 |
| 6 | INT-12 | INT-13 | Interceptor easement | 15 | RCP | 1971 | 349 | 600 | 599.3 | 0.002 | 1298.02 | 612 | 100.921 | 0.5492 | 832.921 |
| 7 | INT-13 | INT-14 | Interceptor easement | 15 | RCP | 1971 | 352 | 599.28 | 598.72 | 0.0016 | 1156.03 | 612 | 100.921 | 0.6167 | 832.921 |
| 8 | INT-14 | INT-15 | Interceptor easement | 15 | RCP | 1971 | 347 | 598.7 | 597.94 | 0.0022 | 1356.4 | 612 | 100.921 | 0.5256 | 832.921 |
| 9 | INT-15 | INT-16 | Interceptor easement | 15 | RCP | 1971 | 334 | 597.92 | 597.25 | 0.002 | 1298.11 | 612 | 100.921 | 0.5492 | 832.921 |
|   | Highest / count |   |   |   |   |   |   |   |   |   |   |   |   | 0.6321 |   |
| FM-1 already includes Church St flow, so nothing is added twice. Runs INT-07 and INT-08 carry project flow only on the Mill Road route; from INT-09 down they carry it on either route. Replacement size is the smaller of 10 or 12 in. that meets the limit at the existing slope. Every manhole touching … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Plant**

| Capacity of the Ramsdell plant (WPCF) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| WWP-03 Section 4. Monthly data 2023-2025. |   |   |   |   |   |   |   |
| 1. Evaluation |   |   |   |   |   |   |   |
| Test | Existing | Approved | Project | Future total | Limit | % of limit | Result |
| Annual average flow, MGD (highest 12-month average) | 0.6118 | 0.0405 | 0.0418 | 0.6941 | 0.75 | 0.9255 | Within limit |
| Max-month BOD5, lb/d | 1170.49 | 68.85 | 71.06 | 1310.4 | 1560 | 0.84 | Within limit |
| Max-month TSS, lb/d | 1264.51 | 81 | 83.6 | 1429.11 | 1700 | 0.8407 | Within limit |
| Peak hour, MGD (gravity pumping rate) | 1.71 | 0.1669 | 0.1728 | 2.0497 | 2.25 | 0.911 | Within limit |
| Planning trigger (95% of permitted flow), MGD | 0.7125 |   |   |   |   |   |   |
| Room left below the trigger after project, gpd | 18366.7 |   |   |   |   |   |   |
| Same, in EDU | 73.4667 |   |   |   |   |   |   |
| Latest 12-month average (Dec 2025), MGD | 0.5873 |   |   |   |   |   |   |
| 2. Monthly record |   |   |   |   |   |   |   |
| Month | Year | Avg flow, MGD | BOD5, mg/L | TSS, mg/L | 12-month average, MGD | BOD5, lb/d | TSS, lb/d |
| Jan | 2023 | 0.616 | 214 | 224 |   | 1099.41 | 1150.79 |
| Feb | 2023 | 0.621 | 217 | 219 |   | 1123.87 | 1134.23 |
| Mar | 2023 | 0.684 | 198 | 214 |   | 1129.5 | 1220.78 |
| Apr | 2023 | 0.665 | 205 | 228 |   | 1136.95 | 1264.51 |
| May | 2023 | 0.592 | 232 | 244 |   | 1145.45 | 1204.7 |
| Jun | 2023 | 0.544 | 240 | 239 |   | 1088.87 | 1084.33 |
| Jul | 2023 | 0.526 | 236 | 242 |   | 1035.29 | 1061.62 |
| Aug | 2023 | 0.489 | 260 | 281 |   | 1060.35 | 1145.99 |
| Sep | 2023 | 0.502 | 252 | 264 |   | 1055.04 | 1105.28 |
| Oct | 2023 | 0.531 | 238 | 257 |   | 1053.99 | 1138.13 |
| Nov | 2023 | 0.564 | 241 | 254 |   | 1133.61 | 1194.76 |
| Dec | 2023 | 0.622 | 207 | 219 | 0.5797 | 1073.81 | 1136.06 |
| Jan | 2024 | 0.619 | 216 | 226 | 0.5799 | 1115.09 | 1166.72 |
| Feb | 2024 | 0.64 | 206 | 222 | 0.5815 | 1099.55 | 1184.95 |
| Mar | 2024 | 0.731 | 186 | 202 | 0.5854 | 1133.96 | 1231.5 |
| Apr | 2024 | 0.733 | 190 | 204 | 0.5911 | 1161.51 | 1247.1 |
| May | 2024 | 0.625 | 200 | 212 | 0.5938 | 1042.5 | 1105.05 |
| Jun | 2024 | 0.585 | 215 | 231 | 0.5972 | 1048.96 | 1127.03 |
| Jul | 2024 | 0.558 | 221 | 235 | 0.5999 | 1028.47 | 1093.62 |
| Aug | 2024 | 0.524 | 243 | 258 | 0.6028 | 1061.95 | 1127.5 |
| Sep | 2024 | 0.544 | 227 | 241 | 0.6063 | 1029.89 | 1093.41 |
| Oct | 2024 | 0.561 | 227 | 234 | 0.6088 | 1062.07 | 1094.83 |
| Nov | 2024 | 0.582 | 236 | 240 | 0.6103 | 1145.52 | 1164.93 |
| Dec | 2024 | 0.64 | 210 | 224 | 0.6118 | 1120.9 | 1195.62 |
| Jan | 2025 | 0.619 | 217 | 226 | 0.6118 | 1120.25 | 1166.72 |
| Feb | 2025 | 0.618 | 220 | 236 | 0.61 | 1133.91 | 1216.37 |
| Mar | 2025 | 0.69 | 196 | 211 | 0.6066 | 1127.9 | 1214.22 |
| Apr | 2025 | 0.696 | 188 | 195 | 0.6035 | 1091.27 | 1131.9 |
| May | 2025 | 0.616 | 206 | 224 | 0.6028 | 1058.31 | 1150.79 |
| Jun | 2025 | 0.545 | 231 | 245 | 0.5994 | 1049.96 | 1113.6 |
| Jul | 2025 | 0.541 | 245 | 261 | 0.598 | 1105.43 | 1177.62 |
| Aug | 2025 | 0.518 | 239 | 264 | 0.5975 | 1032.51 | 1140.51 |
| Sep | 2025 | 0.493 | 247 | 268 | 0.5933 | 1015.57 | 1101.91 |
| Oct | 2025 | 0.532 | 241 | 244 | 0.5908 | 1069.29 | 1082.6 |
| Nov | 2025 | 0.558 | 233 | 244 | 0.5888 | 1084.32 | 1135.51 |
| Dec | 2025 | 0.621 | 226 | 231 | 0.5873 | 1170.49 | 1196.38 |

**Sheet: Probes**

| Ledge probes and rock depth in trench |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Probes stopped at 15 ft (NR = no refusal). Rock depth = trench depth less depth to ledge, not below zero. |   |   |   |   |   |   |
| Probe | Seg. | Dist. from start, ft | Depth, ft | Result | Rock in gravity trench, ft | Rock in pressure-main trench, ft |
| P-01 | S1 | 75 | 15 | NR | 0 | 0 |
| P-02 | S1 | 145 | 15 | NR | 0 | 0 |
| P-03 | S1 | 220 | 15 | NR | 0 | 0 |
| P-04 | S2 | 65 | 14 | R | 0 | 0 |
| P-05 | S2 | 130 | 12.5 | R | 0 | 0 |
| P-06 | S2 | 200 | 12 | R | 0 | 0 |
| P-07 | S3 | 80 | 9 | R | 0 | 0 |
| P-08 | S3 | 155 | 10 | R | 0 | 0 |
| P-09 | S4 | 65 | 8.5 | R | 0 | 0 |
| P-10 | S4 | 130 | 7.5 | R | 0 | 0 |
| P-11 | S4 | 200 | 6.5 | R | 1 | 0 |
| P-12 | S5 | 75 | 8 | R | 0 | 0 |
| P-13 | S5 | 145 | 7 | R | 0.5 | 0 |
| P-14 | S5 | 220 | 6 | R | 1.5 | 0 |
| P-15 | S6 | 80 | 6.5 | R | 1 | 0 |
| P-16 | S6 | 160 | 7.5 | R | 0 | 0 |
| P-17 | S6 | 240 | 9.5 | R | 0 | 0 |
| P-18 | S7 | 90 | 6.5 | R | 1 | 0 |
| P-19 | S7 | 175 | 6.5 | R | 1 | 0 |
| P-20 | S7 | 265 | 7.5 | R | 0 | 0 |
| P-21 | S8 | 80 | 6.5 | R | 1 | 0 |
| P-22 | S8 | 155 | 8.5 | R | 0 | 0 |
| P-23 | S9 | 70 | 6.5 | R | 1 | 0 |
| P-24 | S9 | 135 | 9 | R | 0 | 0 |
| P-25 | S10 | 75 | 8.5 | R | 0 | 0 |
| P-26 | S10 | 145 | 8 | R | 0 | 0 |
| P-27 | S10 | 220 | 6.5 | R | 1 | 0 |
| P-28 | S11 | 75 | 6.5 | R | 1 | 0 |
| P-29 | S11 | 145 | 8 | R | 0 | 0 |
| P-30 | S11 | 220 | 6 | R | 1.5 | 0 |
| P-31 | S12 | 80 | 7.5 | R | 0 | 0 |
| P-32 | S12 | 155 | 8 | R | 0 | 0 |
| P-33 | S13 | 80 | 6 | R | 1.5 | 0 |
| P-34 | S13 | 155 | 9 | R | 0 | 0 |
| P-35 | S14 | 65 | 3 | R | 4.5 | 2.5 |
| P-36 | S14 | 130 | 11 | R | 0 | 0 |
| P-37 | S14 | 200 | 8.5 | R | 0 | 0 |
| P-38 | S15 | 65 | 9 | R | 0 | 0 |
| P-39 | S15 | 130 | 9.5 | R | 0 | 0 |
| P-40 | S15 | 200 | 8 | R | 0 | 0 |
| P-41 | S16 | 75 | 10 | R | 0 | 0 |
| P-42 | S16 | 145 | 13 | R | 0 | 0 |
| P-43 | S16 | 220 | 14 | R | 0 | 0 |
| P-44 | S17 | 65 | 15 | NR | 0 | 0 |
| P-45 | S17 | 130 | 15 | NR | 0 | 0 |
| P-46 | S17 | 200 | 15 | NR | 0 | 0 |
| P-47 | S18 | 80 | 8.5 | R | 0 | 0 |
| P-48 | S18 | 155 | 9 | R | 0 | 0 |
| P-49 | S19 | 70 | 4 | R | 3.5 | 1.5 |
| P-50 | S19 | 135 | 4.5 | R | 3 | 1 |
| P-51 | S20 | 70 | 3 | R | 4.5 | 2.5 |
| P-52 | S20 | 135 | 2.5 | R | 5 | 3 |
| P-53 | S21 | 70 | 3.5 | R | 4 | 2 |
| P-54 | S21 | 135 | 3 | R | 4.5 | 2.5 |
| P-55 | S22 | 70 | 6 | R | 1.5 | 0 |
| P-56 | S22 | 135 | 5 | R | 2.5 | 0.5 |
| P-57 | S23 | 70 | 13.5 | R | 0 | 0 |

… (29 more rows in the original file)

**Sheet: Gravity**

| Gravity layout: sewers, stations and rock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WWP-03 5.1-5.3. Sewer laid 7 ft below road, parallel to the road, from each high point to the two low points (N1 and N18). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seg. | From | To | Road | Length, ft | Elev from | Elev to | Road slope | Flows to | Future EDU | Developed lots | Basin | Grinder lots | Laterals | Avg rock depth, ft | Rock, CY |
| S1 | N1 | N2 | Lake Shore Drive | 293 | 617.6 | 620.1 | 0.0085 | N1 | 5 | 4 | N1 | 2 | 2 | 0 | 0 |
| S2 | N2 | N3 | Lake Shore Drive | 264 | 620.1 | 623.1 | 0.0114 | N2 | 5 | 5 | N1 | 2 | 3 | 0 | 0 |
| S3 | N3 | N4 | Lake Shore Drive | 235 | 623.1 | 626.7 | 0.0153 | N3 | 4 | 3 | N1 | 1 | 2 | 0 | 0 |
| S4 | N4 | N5 | Lake Shore Drive | 264 | 626.7 | 631 | 0.0163 | N4 | 6 | 6 | N1 | 3 | 3 | 0.3333 | 13.037 |
| S5 | N5 | N6 | Lake Shore Drive | 293 | 631 | 635.5 | 0.0154 | N5 | 7 | 6 | N1 | 3 | 3 | 0.6667 | 28.9383 |
| S6 | N6 | N7 | Lake Shore Drive | 323 | 635.5 | 640.4 | 0.0152 | N6 | 6 | 6 | N1 | 3 | 3 | 0.3333 | 15.9506 |
| S7 | N7 | N8 | Lake Shore Drive | 352 | 640.4 | 647.7 | 0.0207 | N7 | 6 | 6 | N1 | 3 | 3 | 0.6667 | 34.7654 |
| S8 | N8 | N9 | Lake Shore Drive | 235 | 647.7 | 652.6 | 0.0209 | N8 | 4 | 3 | N1 | 2 | 1 | 0.5 | 17.4074 |
| S9 | N9 | N10 | Lake Shore Drive | 205 | 652.6 | 654.5 | 0.0093 | N9 | 5 | 5 | N1 | 3 | 2 | 0.5 | 15.1852 |
| S10 | N10 | N11 | Lake Shore Drive | 293 | 654.5 | 652.3 | 0.0075 | N11 | 6 | 6 | N18 | 3 | 3 | 0.3333 | 14.4691 |
| S11 | N11 | N12 | Lake Shore Drive | 293 | 652.3 | 648.2 | 0.014 | N12 | 6 | 5 | N18 | 2 | 3 | 0.8333 | 36.1728 |
| S12 | N12 | N13 | Lake Shore Drive | 235 | 648.2 | 643.5 | 0.02 | N13 | 5 | 5 | N18 | 2 | 3 | 0 | 0 |
| S13 | N13 | N14 | Lake Shore Drive | 235 | 643.5 | 638 | 0.0234 | N14 | 4 | 4 | N18 | 2 | 2 | 0.75 | 26.1111 |
| S14 | N14 | N15 | Lake Shore Drive | 264 | 638 | 631 | 0.0265 | N15 | 5 | 5 | N18 | 3 | 2 | 1.5 | 58.6667 |
| S15 | N15 | N16 | Lake Shore Drive | 264 | 631 | 625.4 | 0.0212 | N16 | 5 | 5 | N18 | 2 | 3 | 0 | 0 |
| S16 | N16 | N17 | Lake Shore Drive | 293 | 625.4 | 620.5 | 0.0167 | N17 | 6 | 6 | N18 | 3 | 3 | 0 | 0 |
| S17 | N17 | N18 | Lake Shore Drive | 264 | 620.5 | 617.2 | 0.0125 | N18 | 4 | 4 | N18 | 2 | 2 | 0 | 0 |
| S18 | N18 | N19 | Lake Shore Drive | 235 | 617.2 | 623.9 | 0.0285 | N18 | 4 | 3 | N18 | 2 | 1 | 0 | 0 |
| S19 | N19 | N20 | Lake Shore Drive | 205 | 623.9 | 634.1 | 0.0498 | N19 | 5 | 4 | N18 | 2 | 2 | 3.25 | 98.7037 |
| S20 | N20 | N21 | Lake Shore Drive | 205 | 634.1 | 641.5 | 0.0361 | N20 | 4 | 4 | N18 | 2 | 2 | 4.75 | 144.259 |
| S21 | N21 | N22 | Lake Shore Drive | 205 | 641.5 | 633.9 | 0.0371 | N22 | 4 | 4 | N1 | 2 | 2 | 4.25 | 129.074 |
| S22 | N22 | N23 | Lake Shore Drive | 205 | 633.9 | 624.6 | 0.0454 | N23 | 4 | 4 | N1 | 2 | 2 | 2 | 60.7407 |
| S23 | N23 | N1 | Lake Shore Drive | 205 | 624.6 | 617.6 | 0.0341 | N1 | 4.7 | 3 | N1 | 2 | 1 | 0 | 0 |
| S24 | N4 | B1 | Birch Lane | 320 | 626.7 | 640.5 | 0.0431 | N4 | 3 | 3 | N1 | 0 | 3 | 1.3333 | 63.2099 |
| S25 | B1 | B2 | Birch Lane | 320 | 640.5 | 653.6 | 0.0409 | B1 | 7 | 7 | N1 | 0 | 7 | 2.1667 | 102.716 |
| S26 | N8 | H1 | Hemlock Road | 350 | 647.7 | 667.6 | 0.0569 | N8 | 5 | 3 | N1 | 0 | 3 | 1.8333 | 95.0617 |
| S27 | H1 | H2 | Hemlock Road | 350 | 667.6 | 687.5 | 0.0569 | H1 | 7 | 7 | N1 | 0 | 7 | 3.3333 | 172.839 |
| S28 | N14 | F1 | Fernwood Avenue | 310 | 638 | 653.1 | 0.0487 | N14 | 2 | 2 | N18 | 0 | 2 | 0.6667 | 30.6173 |
| S29 | F1 | F2 | Fernwood Avenue | 310 | 653.1 | 667.4 | 0.0461 | F1 | 7 | 7 | N18 | 0 | 7 | 2.3333 | 107.16 |
| S30 | N1 | T1 | Tamarack Road | 287 | 617.6 | 621.6 | 0.0139 | N1 | 9 | 2 | N1 | 0 | 2 | 0 | 0 |
| S31 | T1 | T2 | Tamarack Road | 287 | 621.6 | 626.1 | 0.0157 | T1 | 6 | 3 | N1 | 0 | 3 | 0 | 0 |
| S32 | T2 | T3 | Tamarack Road | 287 | 626.1 | 632.4 | 0.022 | T2 | 6.5 | 6 | N1 | 0 | 6 | 0 | 0 |
| Total |   |   |   | 8686 |   |   |   |   | 167.2 | 146 |   | 53 | 93 |   | 1265.09 |
| Manholes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey nodes (every one is a bend, junction or end; no segment is over 400 ft) |   |   |   | 32 |   |   |   |   |   |   |   |   |   |   |   |
| Added at the lake outlet culvert (S23) |   |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Added at the cove station lot (S17) |   |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Total manholes |   |   |   | 34 |   |   |   |   |   |   |   |   |   |   |   |
| Two deeper spots (invert depth below road) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Culvert: lowest sewer invert depth allowed at crossing, ft |   |   |   | 9.3 |   |   |   |   |   |   |   |   |   |   |   |
| Deepest point, manhole upstream of culvert: invert depth, ft |   |   |   | 9.5556 |   |   |   |   |   |   |   |   |   |   |   |
| Slope from culvert to N1 station |   |   |   | 0.0086 |   |   |   |   |   |   |   |   |   |   |   |
| Cove station lot: distance from low point N18, ft |   |   |   | 208 |   |   |   |   |   |   |   |   |   |   |   |
| Cove station: incoming invert elevation, ft |   |   |   | 609.368 |   |   |   |   |   |   |   |   |   |   |   |
| Cove station: invert depth below road, ft |   |   |   | 10.432 |   |   |   |   |   |   |   |   |   |   |   |
| A 7-ft sewer would hit the 36-in lake outlet culvert, whose bottom is also about 7 ft down. The sewer goes under it. At the cove the only public land is the Town drainage lot about 200 ft east of the low point, so the sewer on S17 runs back to it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stations and force mains |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Main station N1 | Cove station |   |   |   |   |   |   |   |   |   |   |
| Design pumping rate, gpm |   |   |   | 120 | 80 |   |   |   |   |   |   |   |   |   |   |
| Force main velocity, ft/s |   |   |   | 3.0637 | 2.0425 |   |   |   |   |   |   |   |   |   |   |
| Friction, ft per ft |   |   |   | 0.0105 | 0.005 |   |   |   |   |   |   |   |   |   |   |
| Force main length inside hamlet, ft |   |   |   | 861 | 853 |   |   |   |   |   |   |   |   |   |   |
| Pump-off level, elevation |   |   |   | 605.6 | 604.368 |   |   |   |   |   |   |   |   |   |   |
| Hydraulic grade to overcome at far high point |   |   |   | 659.304 | 636.5 |   |   |   |   |   |   |   |   |   |   |
| Friction to that point, ft |   |   |   | 27.9958 | 4.2352 |   |   |   |   |   |   |   |   |   |   |
| Total head with 10% for fittings, ft |   |   |   | 84.4995 | 36.7907 |   |   |   |   |   |   |   |   |   |   |
| Rock in own trench inside hamlet, CY |   |   |   | 0 | 75.9259 |   |   |   |   |   |   |   |   |   |   |

… (2 more rows and more columns in the original file)

**Sheet: LPS**

| Low-pressure layout: mains, heads and flushing connections |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WWP-03 5.4. Ordered from the outlet upstream. All pumps in a main are taken at the design rate together, so heads are on the high side. Sizes are inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seg. | Flows to | Length, ft | EDU on segment | EDU connected | Design rate, gpm | Main size, in | Inside dia., in | Velocity, ft/s | Friction, ft per 100 ft | Hydraulic grade at upper end, ft | Avg rock depth, ft | Rock, CY | Lowest house grade, ft | Highest pump head, ft |
| S32 | CR 41 | 287 | 6.5 | 167.2 | 103.6 | 4 | 3.633 | 3.2064 | 1.0461 | 681.125 | 0 | 0 | 626.4 | 65.7245 |
| S31 | S32 | 287 | 6 | 160.7 | 100.35 | 4 | 3.633 | 3.1058 | 0.9861 | 683.955 | 0 | 0 | 624.3 | 70.6547 |
| S30 | S31 | 287 | 9 | 154.7 | 97.35 | 4 | 3.633 | 3.013 | 0.9322 | 686.63 | 0 | 0 | 622.1 | 75.5303 |
| S1 | S30 | 293 | 5 | 70 | 55 | 3 | 2.826 | 2.8133 | 1.1006 | 689.855 | 0 | 0 | 614.8 | 86.0549 |
| S2 | S1 | 264 | 5 | 65 | 52.5 | 3 | 2.826 | 2.6854 | 1.0097 | 692.52 | 0 | 0 | 617.2 | 86.3205 |
| S3 | S2 | 235 | 4 | 60 | 50 | 3 | 2.826 | 2.5575 | 0.9225 | 694.688 | 0 | 0 | 618 | 87.6883 |
| S4 | S3 | 264 | 6 | 46 | 43 | 3 | 2.826 | 2.1995 | 0.6977 | 696.53 | 0 | 0 | 620.5 | 87.0301 |
| S5 | S4 | 293 | 7 | 40 | 40 | 2 | 1.917 | 4.4464 | 4.04 | 708.367 | 0 | 0 | 621.5 | 97.8672 |
| S6 | S5 | 323 | 6 | 33 | 36.5 | 2 | 1.917 | 4.0573 | 3.4098 | 719.381 | 0 | 0 | 623.5 | 106.881 |
| S7 | S6 | 352 | 6 | 27 | 33.5 | 2 | 1.917 | 3.7238 | 2.909 | 729.621 | 0 | 0 | 626.3 | 114.321 |
| S8 | S7 | 235 | 4 | 9 | 24.5 | 2 | 1.917 | 2.7234 | 1.6297 | 733.45 | 0 | 0 | 634.6 | 109.85 |
| S9 | S8 | 205 | 5 | 5 | 22.5 | 2 | 1.917 | 2.5011 | 1.3919 | 736.304 | 0 | 0 | 635.5 | 111.804 |
| S24 | S3 | 320 | 3 | 10 | 25 | 2 | 1.917 | 2.779 | 1.6918 | 700.102 | 0 | 0 | 636.4 | 74.702 |
| S25 | S24 | 320 | 7 | 7 | 23.5 | 2 | 1.917 | 2.6122 | 1.5086 | 704.93 | 0.3333 | 9.8765 | 640.5 | 75.4297 |
| S26 | S7 | 350 | 5 | 12 | 26 | 2 | 1.917 | 2.8901 | 1.8193 | 735.988 | 0.3333 | 10.8025 | 659.5 | 87.4881 |
| S27 | S26 | 350 | 7 | 7 | 23.5 | 2 | 1.917 | 2.6122 | 1.5086 | 741.268 | 1.3333 | 43.2099 | 670.7 | 81.5683 |
| S23 | S30 | 205 | 4.7 | 75.7 | 57.85 | 3 | 2.826 | 2.959 | 1.2085 | 689.108 | 0 | 0 | 616.9 | 83.2077 |
| S22 | S23 | 205 | 4 | 71 | 55.5 | 3 | 2.826 | 2.8388 | 1.1192 | 691.402 | 0.25 | 4.7454 | 620.4 | 82.0019 |
| S21 | S22 | 205 | 4 | 67 | 53.5 | 3 | 2.826 | 2.7365 | 1.0456 | 693.545 | 2.25 | 42.7083 | 625.7 | 78.8454 |
| S20 | S21 | 205 | 4 | 63 | 51.5 | 3 | 2.826 | 2.6342 | 0.9744 | 695.543 | 2.75 | 52.1991 | 624.4 | 82.1429 |
| S19 | S20 | 205 | 5 | 59 | 49.5 | 3 | 2.826 | 2.5319 | 0.9055 | 697.399 | 1.25 | 23.7269 | 619.7 | 88.6991 |
| S18 | S19 | 235 | 4 | 54 | 47 | 3 | 2.826 | 2.4041 | 0.8226 | 699.332 | 0 | 0 | 615 | 95.3322 |
| S17 | S18 | 264 | 4 | 50 | 45 | 3 | 2.826 | 2.3018 | 0.7589 | 701.336 | 0 | 0 | 615.7 | 96.6358 |
| S16 | S17 | 293 | 6 | 46 | 43 | 3 | 2.826 | 2.1995 | 0.6977 | 703.38 | 0 | 0 | 617 | 97.3799 |
| S15 | S16 | 264 | 5 | 40 | 40 | 2 | 1.917 | 4.4464 | 4.04 | 714.045 | 0 | 0 | 619.6 | 105.445 |
| S14 | S15 | 264 | 5 | 35 | 37.5 | 2 | 1.917 | 4.1685 | 3.5848 | 723.509 | 0.8333 | 20.3704 | 621.2 | 113.309 |
| S13 | S14 | 235 | 4 | 21 | 30.5 | 2 | 1.917 | 3.3904 | 2.445 | 729.255 | 0 | 0 | 626 | 114.255 |
| S12 | S13 | 235 | 5 | 17 | 28.5 | 2 | 1.917 | 3.168 | 2.1564 | 734.323 | 0 | 0 | 633.8 | 111.523 |
| S11 | S12 | 293 | 6 | 12 | 26 | 2 | 1.917 | 2.8901 | 1.8193 | 739.653 | 0 | 0 | 634.2 | 116.453 |
| S10 | S11 | 293 | 6 | 6 | 23 | 2 | 1.917 | 2.5567 | 1.4497 | 743.901 | 0 | 0 | 631.6 | 123.301 |
| S28 | S14 | 310 | 2 | 9 | 24.5 | 2 | 1.917 | 2.7234 | 1.6297 | 728.561 | 0 | 0 | 648.3 | 91.2614 |
| S29 | S28 | 310 | 7 | 7 | 23.5 | 2 | 1.917 | 2.6122 | 1.5086 | 733.238 | 0.5 | 14.3519 | 652.6 | 91.6382 |
| Total / limit |   | 8686 | 167.2 |   |   |   |   | 2.1995 |   |   |   | 221.991 |   | 123.301 |
| Main length, 2-in and 3-in, LF |   |   |   |   | 7825 |   |   |   |   |   |   |   |   |   |
| Main length, 4-in, LF |   |   |   |   | 861 |   |   |   |   |   |   |   |   |   |
| Flushing connections (ends, junctions, and not over 600 ft apart) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reach |   |   |   | Length, ft | Between ends |   |   |   |   |   |   |   |   |   |
| N1 to N4 (Birch Ln) |   |   |   | 792 | 1 |   |   |   |   |   |   |   |   |   |
| N4 to N8 (Hemlock Rd) |   |   |   | 1232 | 2 |   |   |   |   |   |   |   |   |   |
| N8 to N10 (high point) |   |   |   | 440 | 0 |   |   |   |   |   |   |   |   |   |
| N10 to N14 (Fernwood Ave) |   |   |   | 1056 | 1 |   |   |   |   |   |   |   |   |   |
| N14 to N1, by the cove |   |   |   | 2345 | 3 |   |   |   |   |   |   |   |   |   |
| Birch Ln |   |   |   | 640 | 1 |   |   |   |   |   |   |   |   |   |
| Hemlock Rd |   |   |   | 700 | 1 |   |   |   |   |   |   |   |   |   |
| Fernwood Ave |   |   |   | 620 | 1 |   |   |   |   |   |   |   |   |   |
| Ends: N10 (two), B2, H2, F2 |   |   |   |   | 5 |   |   |   |   |   |   |   |   |   |
| Junctions: N1, N4, N8, N14 |   |   |   |   | 4 |   |   |   |   |   |   |   |   |   |
| Total in hamlet |   |   |   |   | 19 |   |   |   |   |   |   |   |   |   |
| N1 to connection, Church St: between ends |   |   |   | 4763 | 7 |   |   |   |   |   |   |   |   |   |
| N1 to connection, Mill Rd: between ends |   |   |   | 7067 | 11 |   |   |   |   |   |   |   |   |   |
| Velocity check uses the WWP-03 rate. The crest of the CR 41 hill controls the outlet pressure on both routes, so the same hamlet network serves either connection point (see Route). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Route**

| Main from the hamlet to the Ramsdell sewers |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Survey stations from Tamarack Rd / CR 41. Tests whether the hill crest or a downstream point controls pressure. |   |   |   |   |   |   |   |   |
| Road | Station, ft | Ground elev, ft | Depth to ledge, ft | Rock in trench, ft | Rock since last station, CY | Pipe elev, ft | Grade needed at crest, gravity, ft | Grade needed at crest, low-press., ft |
| CR 41 | 0 | 632.4 | 7.5 | 0 | 0 | 627.4 |   |   |
| CR 41 | 250 | 636.5 | 7.5 | 0 | 0 | 631.5 |   |   |
| CR 41 | 500 | 641.1 | 7.5 | 0 | 0 | 636.1 |   |   |
| CR 41 | 750 | 646.3 | 7.5 | 0 | 0 | 641.3 |   |   |
| CR 41 | 1000 | 652.4 | 7.5 | 0 | 0 | 647.4 |   |   |
| CR 41 | 1250 | 657.3 | 5 | 0.5 | 5.787 | 652.3 |   |   |
| CR 41 | 1500 | 661.6 | 3.5 | 2 | 28.9352 | 656.6 |   |   |
| CR 41 | 1750 | 664.1 | 3.5 | 2 | 46.2963 | 659.1 |   |   |
| CR 41 | 2000 | 662.2 | 3.5 | 2 | 46.2963 | 657.2 | 659.304 | 659.292 |
| CR 41 | 2250 | 656.9 | 5 | 0.5 | 28.9352 | 651.9 | 656.634 | 656.607 |
| CR 41 | 2500 | 652.4 | 7.5 | 0 | 5.787 | 647.4 | 654.764 | 654.723 |
| CR 41 | 2750 | 647.8 | 12 | 0 | 0 | 642.8 | 652.795 | 652.738 |
| CR 41 | 3000 | 642.9 | 12 | 0 | 0 | 637.9 | 650.525 | 650.453 |
| CR 41 | 3094 | 641 | 12 | 0 | 0 | 636 | 649.614 | 649.537 |
| Church St | 3094 | 641 | 12 | 0 | 0 | 636 | 649.614 | 649.537 |
| Church St | 3250 | 638.3 | 12 | 0 | 0 | 633.3 | 648.555 | 648.469 |
| Church St | 3500 | 634.1 | 12 | 0 | 0 | 629.1 | 646.985 | 646.884 |
| Church St | 3750 | 629.8 | 12 | 0 | 0 | 624.8 | 645.316 | 645.199 |
| Church St | 3902 | 627.2 | 12 | 0 | 0 | 622.2 | 644.315 | 644.189 |
| Mill Rd | 3094 | 641 | 12 | 0 | 0 | 636 | 649.614 | 649.537 |
| Mill Rd | 3250 | 636.6 | 12 | 0 | 0 | 631.6 | 646.855 | 646.769 |
| Mill Rd | 3500 | 629.9 | 12 | 0 | 0 | 624.9 | 642.785 | 642.684 |
| Mill Rd | 3750 | 623.3 | 12 | 0 | 0 | 618.3 | 638.816 | 638.699 |
| Mill Rd | 4000 | 616.7 | 12 | 0 | 0 | 611.7 | 634.846 | 634.714 |
| Mill Rd | 4250 | 612.2 | 12 | 0 | 0 | 607.2 | 632.976 | 632.83 |
| Mill Rd | 4500 | 611.8 | 12 | 0 | 0 | 606.8 | 635.206 | 635.045 |
| Mill Rd | 4750 | 617 | 12 | 0 | 0 | 612 | 643.036 | 642.86 |
| Mill Rd | 5000 | 618.9 | 12 | 0 | 0 | 613.9 | 647.567 | 647.375 |
| Mill Rd | 5250 | 620.1 | 12 | 0 | 0 | 615.1 | 651.397 | 651.191 |
| Mill Rd | 5500 | 620.2 | 12 | 0 | 0 | 615.2 | 654.127 | 653.906 |
| Mill Rd | 5750 | 619.1 | 12 | 0 | 0 | 614.1 | 655.657 | 655.421 |
| Mill Rd | 6000 | 616.8 | 12 | 0 | 0 | 611.8 | 655.987 | 655.736 |
| Mill Rd | 6206 | 614.1 | 12 | 0 | 0 | 609.1 | 655.455 | 655.192 |
|   |   | Church St | Mill Rd |   |   |   |   |   |
| Length from CR 41 / Tamarack Rd, ft |   | 3902 | 6206 |   |   |   |   |   |
| Rock on route, CY |   | 162.037 | 162.037 |   |   |   |   |   |
| Hydraulic grade at crest, gravity, ft |   | 659.304 | 659.304 |   |   |   |   |   |
| Hydraulic grade at crest, low-pressure, ft |   | 659.292 | 659.292 |   |   |   |   |   |
| Hydraulic grade at CR 41 / Tamarack Rd, low-pressure, ft |   | 678.122 | 678.122 |   |   |   |   |   |
| Drilled length at Wick Brook, ft |   | 0 | 240 |   |   |   |   |   |
| Open trench length, ft |   | 3902 | 5966 |   |   |   |   |   |
| The gravity station head on the Gravity sheet and the LPS heads use the Mill Road column; the crest controls on both routes, so they are the same for Church Street (see Checks). |   |   |   |   |   |   |   |   |

**Sheet: Cost**

| Capital cost: all four alternatives |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AACE Class 4 opinion, April 2026 dollars, no escalation. Quantities and prices are formulas; change them on Inputs or the layout sheets. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Unit | Unit price | Qty: 1 Gravity, Church St | Qty: 2 Gravity, Mill Rd | Qty: 3 Low-pressure, Church St | Qty: 4 Low-pressure, Mill Rd | \$: 1 Gravity, Church St | \$: 2 Gravity, Mill Rd | \$: 3 Low-pressure, Church St | \$: 4 Low-pressure, Mill Rd | Where the quantity comes from |
| A. In the hamlet |   |   |   |   |   |   | 5,656,918.44 | 5,656,918.44 | 3,518,635.55 | 3,518,635.55 |   |
| 8-in sewer, invert up to 8 ft | LF | 198 | 8374.14 | 8374.14 | 0 | 0 | 1,658,079.81 | 1,658,079.81 | 0 | 0 | All road segments less the deeper footage |
| 8-in sewer, invert 8 to 12 ft | LF | 268 | 311.86 | 311.86 | 0 | 0 | 83578.4 | 83578.4 | 0 | 0 | Under the lake outlet culvert (S23) and at the cove station (S17) |
| 8-in sewer, invert 12 to 16 ft | LF | 365 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | None |
| Manholes | each | 8400 | 34 | 34 | 0 | 0 | 285600 | 285600 | 0 | 0 | Gravity sheet |
| Service laterals | each | 4300 | 93 | 93 | 0 | 0 | 399900 | 399900 | 0 | 0 | Developed lots that can drain to the street |
| Grinder pump station, simplex | each | 17200 | 53 | 53 | 145 | 145 | 911600 | 911600 | 2494000 | 2494000 | Gravity: houses too low for the sewer. Low-pressure: every developed lot but the restaurant |
| Grinder pump station, duplex | each | 27500 | 0 | 0 | 1 | 1 | 0 | 0 | 27500 | 27500 | Restaurant |
| Service stubs, vacant buildable lots | each | 2300 | 8 | 8 | 8 | 8 | 18400 | 18400 | 18400 | 18400 | Flow sheet |
| Pumping station, 100 gpm or less | each | 690000 | 1 | 1 | 0 | 0 | 690000 | 690000 | 0 | 0 | Cove station |
| Pumping station, 101 to 250 gpm | each | 925000 | 1 | 1 | 0 | 0 | 925000 | 925000 | 0 | 0 | Main station at N1 |
| Station sites | each | 55000 | 2 | 2 | 0 | 0 | 110000 | 110000 | 0 | 0 | Both stations |
| 2-in and 3-in pressure main | LF | 84 | 0 | 0 | 7825 | 7825 | 0 | 0 | 657300 | 657300 | LPS sheet |
| 4-in force or pressure main, in hamlet | LF | 128 | 1714 | 1714 | 861 | 861 | 219392 | 219392 | 110208 | 110208 | Gravity: N1 to CR 41, and cove station to N21. Low-pressure: Tamarack Rd |
| Flushing connections, in hamlet | each | 5600 | 0 | 0 | 19 | 19 | 0 | 0 | 106400 | 106400 | LPS sheet |
| Air and vacuum valves, in hamlet | each | 11500 | 0 | 0 | 4 | 4 | 0 | 0 | 46000 | 46000 | Inputs |
| Rock, in hamlet | CY | 265 | 1341.01 | 1341.01 | 221.991 | 221.991 | 355368 | 355368 | 58827.5 | 58827.5 | Probes by segment; gravity includes its two force main trenches |
| B. Hamlet to the existing sewer |   |   |   |   |   |   | 567896 | 977988 | 607096 | 1,039,587.81 |   |
| 4-in main, open trench | LF | 128 | 3902 | 5966 | 3902 | 5966 | 499456 | 763648 | 499456 | 763648 | CR 41 then Church St or Mill Rd |
| Drilled crossing, Wick Brook | LF | 560 | 0 | 240 | 0 | 240 | 0 | 134400 | 0 | 134400 | 140 ft crossing plus set-back each bank |
| Air and vacuum valves, on route | each | 11500 | 1 | 2 | 1 | 2 | 11500 | 23000 | 11500 | 23000 | Inputs |
| Flushing connections, on route | each | 5600 | 0 | 0 | 7 | 11 | 0 | 0 | 39200 | 61600 | LPS sheet, N1 to the connection |
| Rock, on route | CY | 265 | 162.037 | 162.037 | 162.037 | 162.037 | 42939.8 | 42939.8 | 42939.8 | 42939.8 | Route sheet |
| Connection to existing manhole | each | 14000 | 1 | 1 | 1 | 1 | 14000 | 14000 | 14000 | 14000 | MH 22-14 or INT-07 |
| C. Church Street sewer replacement |   |   |   |   |   |   | 790930 | 0 | 790930 | 0 |   |
| Replace 8-in with 10-in sewer | LF | 455 | 1566 | 0 | 1566 | 0 | 712530 | 0 | 712530 | 0 | Sewers sheet, deficient runs |
| Replace 8-in with 12-in sewer | LF | 485 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Sewers sheet |
| Replace manholes | each | 11200 | 7 | 0 | 7 | 0 | 78400 | 0 | 78400 | 0 | Every manhole touching a replaced run |
| Subtotal |   |   |   |   |   |   | 7,015,744.25 | 6,634,906.25 | 4,916,661.36 | 4,558,223.36 |   |
| Mobilization, bonds and insurance |   |   |   |   |   |   | 420945 | 398094 | 295000 | 273493 |   |
| Traffic control |   |   |   |   |   |   | 210472 | 199047 | 147500 | 136747 |   |
| Contingency |   |   |   |   |   |   | 1,911,790.31 | 1,808,011.95 | 1,339,790.22 | 1,242,115.87 |   |
| Construction cost |   |   |   |   |   |   | 9,558,951.55 | 9,040,059.77 | 6,698,951.10 | 6,210,579.33 |   |
| Engineering, legal and administration |   |   |   |   |   |   | 1,911,790.31 | 1,808,011.95 | 1,339,790.22 | 1,242,115.87 |   |
| Capital cost, unrounded |   |   |   |   |   |   | 11,470,741.85 | 10,848,071.72 | 8,038,741.33 | 7,452,695.20 |   |
| CAPITAL COST (nearest \$10,000) |   |   |   |   |   |   | 11470000 | 10850000 | 8040000 | 7450000 |   |
| For information: private property work, paid by owners (not in capital cost) |   |   |   |   |   |   | 788400 | 788400 | 788400 | 788400 |   |

… (3 more sheets in the original file: Annual, Sensitivity, Checks)

## Tamarack\_Lake\_Feasibility\_Report\_DRAFT.docx

[Open the file](output/Tamarack_Lake_Feasibility_Report_DRAFT.docx) · Word document, 2.2 MB

**DRAFT**

Sewer Service for Tamarack Lake

Feasibility report

Prepared for the **Town of Ramsdell**, Orange County, New York

Prepared by **Knickerbocker Water & Wastewater Co.**, Wastewater Planning

May 2026

This is a draft for company review. It has not been released by the Vice President, Wastewater, and is not sealed. Costs are planning-level opinions in April 2026 dollars.

**Contents**

[1. Executive summary 3](#executive-summary)

[2. Background and need 5](#background-and-need)

[3. Existing conditions 5](#existing-conditions)

[4. Flow and load 6](#flow-and-load)

[5. Capacity of our sewers and plant 6](#capacity-of-our-sewers-and-plant)

[6. Alternatives 8](#alternatives)

[7. Cost 11](#cost)

[8. Comparison and recommendation 14](#comparison-and-recommendation)

[9. Approvals and environmental review 15](#approvals-and-environmental-review)

[10. Schedule 16](#schedule)

[11. Next steps 16](#next-steps)

[Appendix A. Flow and load 17](#appendix-a.-flow-and-load)

[Appendix B. Sewer capacity, run by run 18](#appendix-b.-sewer-capacity-run-by-run)

[Appendix C. Plant capacity 19](#appendix-c.-plant-capacity)

[Appendix D. Gravity layout 20](#appendix-d.-gravity-layout)

[Appendix E. Low-pressure layout 22](#appendix-e.-low-pressure-layout)

[Appendix F. Quantities and capital cost 23](#appendix-f.-quantities-and-capital-cost)

[Appendix G. Annual cost and grants 24](#appendix-g.-annual-cost-and-grants)

[Appendix H. Basis and items to confirm in design 25](#appendix-h.-basis-and-items-to-confirm-in-design)

#### 1. Executive summary

**Yes, Tamarack Lake can be sewered. We recommend a low-pressure system with a grinder pump at each property, connected at Mill Road.** It would cost about \$7.45 million to build. Each household would pay about \$3,380 a year with no grant, or \$2,720 with a 25 percent State grant. Getting down to \$1,800 a year would take about \$4.5 million of outside money in all.

(picture: Map of the recommended plan from Tamarack Lake along County Route 41 and Mill Road to the interceptor and the Ramsdell plant)

Figure 1. The recommended plan: low-pressure mains in the hamlet, connected at Mill Road

##### The Board's five questions

**1. Can it be done, and is there room? Yes.** Our sewers on the Mill Road side and our treatment plant can take the hamlet, the 8 vacant lots that could still be built on, and the connections we have already approved. At Mill Road the fullest pipe would reach 72% of its capacity in a storm, under our 80 percent limit. The plant would run at 93% of its permitted yearly flow, just under the 95 percent point where the State requires a plan for growth.

**2. Gravity or low-pressure? Low-pressure.** Low-pressure costs \$3.40 million less to build and about \$1,500 less per household each year. Gravity sewers would not spare the lakefront: all 53 lakefront buildings sit too low for a street sewer and would need grinder pumps anyway. Gravity would also need two pumping stations and deeper trenches, much of them in rock.

**3. Church Street or Mill Road? Mill Road.** Six lengths of the Church Street sewer, 1,566 feet in all, would be too full and would have to be dug up and replaced with larger pipe. Going on to Mill Road is 2,304 feet longer but still costs \$590,000 less, and the Village's street stays closed up.

**4. What would it cost?** See Table 1. The figures are for a typical home, which counts as one equivalent dwelling unit (EDU). A two-family house is two EDU and pays twice.

|                                 | **Total capital cost** | **Per home per year, no grant** | **Per home per year, 25% grant** | **Outside money to reach \$1,800** |
|---------------------------------|------------------------|---------------------------------|----------------------------------|------------------------------------|
| 1\. Gravity, Church Street      | \$11.47 million        | \$5,096                         | \$4,086                          | \$9.36 million                     |
| 2\. Gravity, Mill Road          | \$10.85 million        | \$4,885                         | \$3,930                          | \$8.76 million                     |
| 3\. Low-pressure, Church Street | \$8.04 million         | \$3,580                         | \$2,872                          | \$5.05 million                     |
| **4. Low-pressure, Mill Road**  | **\$7.45 million**     | **\$3,380**                     | **\$2,724**                      | **\$4.49 million**                 |

Table 1. The four alternatives

Annual figures include loan payments, operation and maintenance, and our \$420 treatment charge. They do not include about \$40 a year for grinder pump electricity, or a one-time cost of about \$5,400 per property for house piping and closing the old tank, which the owner pays.

On the recommended plan, the 25 percent grant is worth \$1.86 million. The other \$2.62 million needed to reach \$1,800 would have to come from elsewhere. Together that is 60% of the project cost.

**5. What approvals, and how long? A little over three years to the first homes.** The main approvals are a Town sewer district with State Comptroller review, State environmental review, State and County approval of the plans, and permits for the county road and the Wick Brook wetland. If the Board decides in June 2026 and funding comes through, the first homes could hook up in fall 2029 and the last by fall 2030.

##### What the Board should know before deciding

- **Costs could move.** At this stage the usual range is 20 percent lower to 30 percent higher: \$5.96 million to \$9.69 million. Prices are April 2026. If they rise 3.5 percent a year until construction, the cost becomes about \$8.26 million.

- **Grinder pumps need electricity.** They stop in a power outage. The tank at each house holds some hours of careful water use.

- **Sewers will not by themselves guarantee an open beach.** They take the hamlet's septic systems out of the picture. Runoff and nutrients already in the lake bottom would remain.

#### 2. Background and need

The Town asked us on April 22, 2026 to study bringing public sewers to the Tamarack Lake hamlet. The State has said it will not consider a new treatment plant discharging to the lake or to Wick Brook above the bridge, so this report looks only at connecting to our Ramsdell system.

The case for sewers is strong:

- The County dye-tested 99 of the 146 developed properties in 2024. Dye surfaced at 33 of them, one in three.

- Since 2005 the County has issued septic repair permits at 56 properties.

- 40 properties still use cesspools, and 105 have systems from before 1980.

- Of 53 developed lakefront properties, 39 have their system closer than 100 feet to the lake.

- At 63 properties, groundwater comes within 4 feet of the surface in the wet season.

- The beach was closed for algae or bacteria in 2021, 2023 and 2025.

Most lots were laid out in the 1930s and 1940s. The County has told the Town that many have no room for a replacement that meets today's code. Doing nothing would leave those owners with repairs that cannot fully fix the problem.

#### 3. Existing conditions

The hamlet is 1.6 miles of Town road: Lake Shore Drive around the lake, and Birch Lane, Hemlock Road, Fernwood Avenue and Tamarack Road. It has 141 residential properties (145 homes, counting four two-family houses), 38 of them seasonal, and five non-residential properties. It is already on our public water system.

- **Ground.** The road drops to two low points: the lake outlet at Tamarack Road and the cove on the south shore. Between them it climbs to 654 feet on the north shore and 641 feet on the south shore. Lakefront houses sit 3 to 22 feet below the road.

- **Rock.** Of 85 probes, 76 hit ledge within 15 feet. The longest shallow stretch, 2.5 to 4.5 feet down, is along the south shore between the cove and the outlet.

- **Water.** The lake is normally at 612.0 feet and the mapped flood level is 614.5. Soft silt was found near the cove. A 36-inch culvert carries the lake outlet under Lake Shore Drive.

- **The way to Ramsdell.** County Route 41 climbs 32 feet from Tamarack Road to a crest with ledge 3.5 feet down, then falls to a junction where Church Street and Mill Road split. Our nearest sewers are an 8-inch pipe in Church Street and a 15-inch interceptor at the end of Mill Road. Both lead to the Ramsdell plant.

#### 4. Flow and load

We measure flow in EDU. One EDU is one typical home: 2.5 people using 250 gallons a day. Seasonal homes count in full because they tend to become year-round once sewers arrive.

|                                    | **Properties** | **EDU**   | **Average flow, gallons/day** |
|------------------------------------|----------------|-----------|-------------------------------|
| Homes (two-family count as two)    | 141            | 145.0     | 36,250                        |
| Non-residential                    | 5              | 14.2      | 3,550                         |
| **Existing developed properties**  | **146**        | **159.2** | **39,800**                    |
| Vacant lots that could be built on | 8              | 8.0       | 2,000                         |
| **Design total**                   | **154**        | **167.2** | **41,800**                    |

Table 2. Design flow from the hamlet

Eight private vacant lots of 10,000 square feet or more count. Two smaller lots, three deed-restricted Association lots and the Town drainage lot do not.

**Peak flow** is 116 gallons per minute (gpm) by our standard peaking formula. The main pumping station of a gravity system would be set at 120 gpm. For a low-pressure system our criteria give 104 gpm.

**Load** on the plant would be 71 pounds a day of organic matter (BOD) and 84 pounds of suspended solids (TSS).

**Compared with water meters.** Existing properties used about 22,200 gallons a day on average in 2025, 56% of their design flow, and 28,800 in the summer quarter, 72%. The gap is normal. Many homes are closed in winter, year-round homes use about 164 gallons a day, and the design figure allows for some groundwater leaking into pipes. The sizes in this report therefore carry a margin.

#### 5. Capacity of our sewers and plant

##### Sewers

We metered both sewers in spring 2025. The peaks used here come from a 2.1-inch storm on wet ground on March 31, 2025. To them we added the connections already approved but not yet built, then the hamlet. Our rule is that no pipe should be more than 80 percent full.

(picture: Two bar charts. Six Church Street lengths exceed 80 percent. All interceptor lengths stay below 73 percent.)

Figure 2. How full each sewer would be in a storm, low-pressure flow

- **Church Street fails.** With low-pressure flow, six of its 11 lengths would be 83% to 99% full. With gravity flow the worst would reach 105%, beyond full. A 10-inch replacement would fix it. The sewer is within the limit today; the hamlet is what overloads it.

- **Mill Road passes.** The fullest length of the interceptor would reach 72% with low-pressure flow or 74% with gravity.

##### Treatment plant

(picture: Stacked bars showing plant flow at 93 percent, BOD 84 percent, TSS 84 percent and peak hour 91 percent of limits)

Figure 3. Ramsdell plant with approved connections and Tamarack Lake

The plant passes every test. Yearly average flow would be 0.694 million gallons a day (MGD) against a permit of 0.750. The permit requires us to file a growth plan with the State at 95 percent, or 0.7125 MGD. After Tamarack Lake, about 18,400 gallons a day would be left before that point, enough for roughly 73 more homes across the whole Ramsdell system. The plant has room for this project, but not for many more like it.

#### 6. Alternatives

There are two choices to make: what goes in the streets, and where the line joins our system. That gives four combinations.

##### In the streets: gravity sewers

An 8-inch sewer would run downhill in every road, at least 7 feet deep, with 34 manholes. Because the road has two low points, two pumping stations are needed. The cove station (80 gpm) would pump up to the south shore high point. The main station at the lake outlet (120 gpm) would pump everything to Ramsdell.

(picture: Plan of the hamlet showing gravity sewers draining to a main station at the lake outlet and a cove station, with 53 lakefront grinder pumps)

Figure 4. Gravity layout

- **All 53 lakefront buildings, including the clubhouse, need their own grinder pump.** They sit more than 2.5 feet below the road. The other 93 properties would drain by gravity.

- **Rock.** About 1,340 cubic yards, six times as much as low-pressure.

- **The cove station site is a problem.** The nearest public land is the Town lot near the cove, which is reserved for drainage. The soil is soft and wet, and the electric line there is single-phase.

- **The lake outlet culvert** is in the way of a 7-foot-deep sewer. The sewer would have to go about 9.5 feet deep to pass under it.

##### In the streets: low-pressure sewers

Each property gets a small underground tank with a grinder pump. The pumps push sewage through 2-, 3- and 4-inch plastic pipes laid about 5 feet deep. The pipes follow the land, so there are no deep trenches and no pumping stations. The pumps have enough pressure to send flow over the Route 41 hill and all the way to either connection point: the hardest-working pump would see 123 feet of head against a limit of 138.

(picture: Plan of the hamlet showing 2, 3 and 4 inch pressure mains and a grinder pump at all 146 properties)

Figure 5. Low-pressure layout

The district would own and service the pumps, and the budget includes service calls and replacement. Each owner would give an easement for the tank and pay for its electricity, about \$40 a year. Most of the digging is shallow and quick, and lawns are disturbed at every property. Pumps stop when the power is out. The same is true of the 53 lakefront pumps in the gravity plan.

##### To Ramsdell: Church Street or Mill Road

Either way, a 4-inch main leaves by Tamarack Road and crosses the hill on County Route 41 in the south shoulder. The routes split at the bottom.

(picture: Two plans. Church Street route connects at manhole 22-14 and needs 1,566 feet of sewer replaced. Mill Road route drills under Wick Brook and connects at manhole INT-07)

Figure 6. The two routes from County Route 41 to our sewers

- **Church Street** is 3,902 feet from Tamarack Road. It needs 808 feet of new trench in the street, then 1,566 feet of sewer and 7 manholes replaced. About two-thirds of the replacement is in the State historic district. The street is 24 feet wide, with gas and water on both sides.

- **Mill Road** is 6,206 feet. It passes under Wick Brook by directional drilling, because the County will not allow a pipe on its bridge. For about 550 feet, on both sides of the brook, a State-mapped wetland lies within 100 feet of the road. The main would stay in the road shoulder and we have priced 240 feet of drilling to keep the pits back from the banks. No existing sewer needs replacing.

(picture: Ground profiles from Lake Shore Drive over the Route 41 crest to the Church Street and Mill Road connection points)

Figure 7. Profile of the two routes

#### 7. Cost

##### Capital cost

Table 3 and Figure 8 show the total project cost, including 25 percent contingency and 20 percent for engineering, legal and administration. These are AACE Class 4 opinions, the type used for feasibility studies. Quantities and prices are in Appendix F.

| **\$ million**                     | **1. Gravity, Church Street** | **2. Gravity, Mill Road** | **3. Low-pressure, Church Street** | **4. Low-pressure, Mill Road** |
|------------------------------------|-------------------------------|---------------------------|------------------------------------|--------------------------------|
| In the hamlet                      | 5.66                          | 5.66                      | 3.52                               | **3.52**                       |
| Main to Ramsdell                   | 0.57                          | 0.98                      | 0.61                               | **1.04**                       |
| Church Street replacement          | 0.79                          | 0.00                      | 0.79                               | **0.00**                       |
| Mark-ups and contingency           | 2.54                          | 2.41                      | 1.78                               | **1.65**                       |
| Engineering, legal, administration | 1.91                          | 1.81                      | 1.34                               | **1.24**                       |
| **Capital cost**                   | **11.47**                     | **10.85**                 | **8.04**                           | **7.45**                       |

Table 3. Capital cost summary

Mark-ups are 6 percent for mobilization, bonds and insurance, 3 percent for traffic control, and 25 percent contingency. Totals are rounded to \$10,000.

(picture: Bar chart: \$11.47, \$10.85, \$8.04 and \$7.45 million)

Figure 8. Capital cost of the four alternatives

##### Cost per household each year

The Town would borrow its share on a 30-year bond at 3.75 percent with level payments. Costs are shared among the 159.2 EDU of existing developed properties. Vacant lots pay nothing until they are built on.

| **\$ per EDU per year**           | **1. Gravity, Church Street** | **2. Gravity, Mill Road** | **3. Low-pressure, Church Street** | **4. Low-pressure, Mill Road** |
|-----------------------------------|-------------------------------|---------------------------|------------------------------------|--------------------------------|
| Loan payments, no grant           | \$4,041                       | \$3,823                   | \$2,833                            | **\$2,625**                    |
| Operation and maintenance         | \$635                         | \$643                     | \$328                              | **\$336**                      |
| Treatment charge                  | \$420                         | \$420                     | \$420                              | **\$420**                      |
| **Total, no grant**               | **\$5,096**                   | **\$4,885**               | **\$3,580**                        | **\$3,380**                    |
| Loan payments, 25% grant          | \$3,031                       | \$2,867                   | \$2,124                            | **\$1,969**                    |
| Operation, maintenance, treatment | \$1,055                       | \$1,063                   | \$748                              | **\$756**                      |
| **Total, 25% grant**              | **\$4,086**                   | **\$3,930**               | **\$2,872**                        | **\$2,724**                    |

Table 4. Annual cost per household

##### Getting to \$1,800 a year

At \$1,800 per home, after operation and treatment charges, the recommended plan could support about \$2.96 million of borrowing. The rest, **\$4.49 million or 60% of the project, would have to be money the Town does not repay.** The 25 percent grant covers \$1.86 million of that and leaves \$2.62 million to find. With gravity sewers at Mill Road the outside money needed would be \$8.76 million.

(picture: Line chart falling from \$3,380 with no grant to \$2,724 with a 25 percent grant and \$1,800 with \$4.5 million of outside money)

Figure 9. Outside money and the yearly cost per home, recommended plan

If the \$1,800 is meant to include the \$40 of pump electricity, the Town would need about \$0.1 million more.

##### What owners pay directly

House piping and closing the old tank or cesspool are work on private property, about \$5,400 per developed property, or about \$790,000 across the hamlet. It is the same for all four alternatives and is not in the figures above. The Town could ask whether grant or loan programs will help with it.

##### How sure are these numbers?

| **Recommended plan, if…**                                           | **Capital cost**   | **Per year, no grant** | **Per year, 25% grant** |
|---------------------------------------------------------------------|--------------------|------------------------|-------------------------|
| **Base case**                                                       | **\$7.45 million** | **\$3,380**            | **\$2,724**             |
| Cost comes in 20% lower                                             | \$5.96 million     | \$2,856                | \$2,331                 |
| Cost comes in 30% higher                                            | \$9.69 million     | \$4,170                | \$3,316                 |
| Prices rise 3.5% a year for 3 years                                 | \$8.26 million     | \$3,666                | \$2,938                 |
| Grinder pumps cost 30% more                                         | \$8.69 million     | \$3,817                | \$3,052                 |
| The State requires drilling past the whole wetland stretch (550 ft) | \$7.67 million     | \$3,458                | \$2,782                 |
| Bond rate is 4.75%, not 3.75%                                       | \$7.45 million     | \$3,714                | \$2,974                 |
| Pump upkeep is \$500 a year, not \$310                              | \$7.45 million     | \$3,555                | \$2,899                 |

Table 5. What could change the cost

The choice itself is steady. A grinder pump would have to cost about \$40,000, more than twice our price, before gravity cost the same. Mill Road would still be \$370,000 cheaper than Church Street even with the longer drilling.

#### 8. Comparison and recommendation

|                                  | **1. Gravity, Church Street**                 | **2. Gravity, Mill Road** | **3. Low-pressure, Church Street** | **4. Low-pressure, Mill Road** |
|----------------------------------|-----------------------------------------------|---------------------------|------------------------------------|--------------------------------|
| Capital cost                     | \$11.47 million                               | \$10.85 million           | \$8.04 million                     | **\$7.45 million**             |
| Yearly cost per home, no grant   | \$5,096                                       | \$4,885                   | \$3,580                            | **\$3,380**                    |
| Yearly operation and maintenance | \$101,100                                     | \$102,300                 | \$52,200                           | **\$53,500**                   |
| Cost over 30 years\*             | \$13.27 million                               | \$12.67 million           | \$8.97 million                     | **\$8.40 million**             |
| Pumping stations                 | 2                                             | 2                         | None                               | **None**                       |
| Grinder pumps                    | 53                                            | 53                        | 146                                | **146**                        |
| Rock to remove, cubic yards      | 1,500                                         | 1,500                     | 380                                | **380**                        |
| Church Street dug up             | 2,374 ft                                      | No                        | 2,374 ft                           | **No**                         |
| Brook and wetland permits        | No†                                           | Yes                       | No†                                | **Yes**                        |
| In a power outage                | Stations have generators; 53 homes lose pumps | Same as 1                 | All homes lose pumps               | **Same as 3**                  |

Table 6. Side by side

\* Capital plus the present value of 30 years of operation and maintenance at 3.75 percent. † Not expected for the route itself; work near the lake outlet still needs checking.

**We recommend Alternative 4: low-pressure sewers connected at Mill Road.** It is the least costly to build and the least costly per household, and it is close to the lowest to run. It avoids two pumping stations, most of the rock, and any digging in Church Street.

We weighed three drawbacks. Every property gets a pump that depends on power, where gravity would spare 93 of them. The Mill Road route needs brook and wetland permits that Church Street does not. And the first years may bring slow-moving, odorous sewage in the long main, because winter flow will be well below design. Each can be managed in design, and together they do not outweigh a saving of \$3.40 million over the best gravity plan.

#### 9. Approvals and environmental review

| **Who**                            | **What**                                                                                                               | **Why it applies**                                                                                                      |
|------------------------------------|------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| Town Board                         | Sewer district: map, plan and report; public hearing; resolution subject to permissive referendum                      | The district borrows and bills the cost                                                                                 |
| State Comptroller                  | Review of the district                                                                                                 | Required when the cost to a typical home is above the yearly State threshold. Expect it here                            |
| Town Board as lead agency          | Environmental review (SEQRA). We suggest coordinated review and treating it as a Type I action                         | Work near a State historic district, wetland and brook; also usual for State funding                                    |
| State DEC and County Health        | Approval of sewer plans; County sign-off on closing septic systems                                                     | Sewer extension to a permitted plant                                                                                    |
| State DEC                          | Freshwater wetland permit; check on stream protection permit                                                           | About 550 ft of Mill Road within 100 ft of the mapped wetland (stations 41+50 to 47+00), and the drilled brook crossing |
| US Army Corps of Engineers         | Check on nationwide permit for utility lines                                                                           | Wick Brook and wetland                                                                                                  |
| State DEC                          | Construction stormwater permit and erosion plan                                                                        | More than one acre disturbed                                                                                            |
| State Historic Preservation Office | Consultation                                                                                                           | The district begins at the Church Street junction; archaeology near the brook and lake                                  |
| Orange County highway department   | Work permit                                                                                                            | Main in County Route 41; drilling beside the County bridge                                                              |
| Town                               | Road opening and floodplain permits                                                                                    | Town roads; work near the lake flood zone                                                                               |
| Property owners                    | Easements for grinder pumps                                                                                            | 146 properties                                                                                                          |
| Company and Town                   | Service agreement; capacity reservation for 41,800 gallons a day; tariff or Public Service Commission filing if needed | Puts the plant and sewer capacity in writing                                                                            |

Table 7. Approvals for the recommended plan

This is a planning list. The Town Attorney and the agencies should confirm it. Church Street would add a Village street permit and fuller historic review, and would drop the brook crossing and Mill Road wetland permits.

Likely topics for the environmental review are construction traffic, rock removal near foundations and water mains, the wetland and brook, the historic district, and growth. Growth is limited: sewers would allow 8 more houses, and no rezoning is planned.

#### 10. Schedule

(picture: Bar schedule from June 2026 to September 2030)

Figure 10. Expected schedule if the Board decides in June 2026

The first homes could hook up in **fall 2029**, about three and a quarter years after a June 2026 decision. The last would follow by **fall 2030**. This is our planning judgment, and it assumes one normal round of funding applications. Three things could stretch it: funding awards, a referendum on the district, and the wetland permit. Construction has to avoid winter paving, so a delay of a few months can cost a full season.

#### 11. Next steps

1.  **Board:** decide on June 9 whether to go forward with low-pressure sewers connected at Mill Road.

2.  **Town and company:** agree who leads, who owns what, and how capacity is reserved.

3.  **Town:** authorize the map, plan and report for the district, and begin environmental review.

4.  **Town:** meet the State Environmental Facilities Corporation about a WIIA grant, low-interest or hardship financing, and other programs. Ask for about \$4.5 million of outside money in all.

5.  **Town, with the County:** hold an open house at the lake. Show a working grinder pump and explain easements, outages and the \$5,400 owner cost.

6.  **Company:** meet DEC and the County highway department early about the brook crossing and Route 41.

7.  **County:** continue to watch failing systems. Sewers are at least three years off.

#### Appendix A. Flow and load

| **Street**       | **Road length, ft** | **Developed properties** | **Design EDU, incl. vacant lots** | **Too low for a gravity sewer** |
|------------------|---------------------|--------------------------|-----------------------------------|---------------------------------|
| Lake Shore Drive | 5,865               | 106                      | 114.7                             | 53                              |
| Birch Lane       | 640                 | 10                       | 10.0                              | 0                               |
| Hemlock Road     | 700                 | 10                       | 12.0                              | 0                               |
| Fernwood Avenue  | 620                 | 9                        | 9.0                               | 0                               |
| Tamarack Road    | 861                 | 11                       | 21.5                              | 0                               |
| **Total**        | **8,686**           | **146**                  | **167.2**                         | **53**                          |

Table 8. Flow by street

|                                               | **EDU** | **Average flow, gpd** | **Population** | **Peak hour factor** | **Peak hour, gpm** | **BOD5, lb/day** | **TSS, lb/day** |
|-----------------------------------------------|---------|-----------------------|----------------|----------------------|--------------------|------------------|-----------------|
| Tamarack Lake, whole project                  | 167.2   | 41,800                | 418            | 4.01                 | 116.5              | 71.1             | 83.6            |
| Tamarack Lake, area draining to the cove      | 63.0    | 15,750                | 158            | 4.18                 | 45.8               | 26.8             | 31.5            |
| Approved: Church Street, enters MH 22-16      | 14.0    | 3,500                 | 35             | 4.34                 | 10.6               | 6.0              | 7.0             |
| Approved: Mill Road side, enters INT-08       | 128.0   | 32,000                | 320            | 4.07                 | 90.4               | 54.4             | 64.0            |
| Approved: East trunk, enters plant separately | 20.0    | 5,000                 | 50             | 4.31                 | 15.0               | 8.5              | 10.0            |

Table 9. Peak flows and loads

Peak hour factor = (18 + √P) / (4 + √P), P in thousands of people. 2.5 people per EDU, 100 gallons per person per day, 0.17 lb BOD5 and 0.20 lb TSS per person per day. Non-residential EDU from the highest quarter of metered use in 2025, minimum 1.0 each.

| **2025 metered water use, all properties**                | **Jan-Mar** | **Apr-Jun** | **Jul-Sep** | **Oct-Dec** | **Year** |
|-----------------------------------------------------------|-------------|-------------|-------------|-------------|----------|
| Average, gallons per day                                  | 18,222      | 22,132      | 28,772      | 19,522      | 22,184   |
| Share of design flow for existing properties (39,800 gpd) | 46%         | 56%         | 72%         | 49%         | 56%      |

Table 10. Design flow beside metered use

#### Appendix B. Sewer capacity, run by run

| **From** | **To** | **Street** | **Length, ft** | **Slope** | **Full capacity, gpm** | **Metered storm peak, gpm** | **Approved, gpm** | **Before project** | **Gravity: future gpm** | **Gravity: % full** | **Low-pressure: future gpm** | **Low-pressure: % full** |
|----------|--------|------------|----------------|-----------|------------------------|-----------------------------|-------------------|--------------------|-------------------------|---------------------|------------------------------|--------------------------|
| 22-14    | 22-15  | Church St  | 242            | 0.62%     | 427                    | 172                         | 0                 | 40%                | 292                     | 68%                 | 276                          | 65%                      |
| 22-15    | 22-16  | Church St  | 270            | 0.55%     | 403                    | 172                         | 0                 | 43%                | 292                     | 72%                 | 276                          | 68%                      |
| 22-16    | 22-17  | Church St  | 265            | 0.40%     | 343                    | 172                         | 11                | 53%                | 303                     | **88%**             | 286                          | **83%**                  |
| 22-17    | 22-18  | Church St  | 256            | 0.31%     | 301                    | 172                         | 11                | 61%                | 303                     | **100%**            | 286                          | **95%**                  |
| 22-18    | 22-19  | Church St  | 270            | 0.28%     | 288                    | 172                         | 11                | 63%                | 303                     | **105%**            | 286                          | **99%**                  |
| 22-19    | 22-20  | Church St  | 251            | 0.33%     | 312                    | 172                         | 11                | 59%                | 303                     | **97%**             | 286                          | **92%**                  |
| 22-20    | 22-21  | Church St  | 268            | 0.40%     | 343                    | 172                         | 11                | 53%                | 303                     | **88%**             | 286                          | **84%**                  |
| 22-21    | 22-22  | Church St  | 256            | 0.30%     | 297                    | 172                         | 11                | 61%                | 303                     | **102%**            | 286                          | **96%**                  |
| 22-22    | 22-23  | Church St  | 262            | 0.52%     | 391                    | 172                         | 11                | 47%                | 303                     | 77%                 | 286                          | 73%                      |
| 22-23    | 22-24  | Foundry Ln | 256            | 0.55%     | 402                    | 172                         | 11                | 45%                | 303                     | 75%                 | 286                          | 71%                      |
| 22-24    | INT-09 | Foundry Ln | 251            | 1.10%     | 569                    | 172                         | 11                | 32%                | 303                     | 53%                 | 286                          | 50%                      |

Table 11. Church Street sewer (8-inch)

| **From** | **To** | **Street** | **Length, ft** | **Slope** | **Full capacity, gpm** | **Metered storm peak, gpm** | **Approved, gpm** | **Before project** | **Gravity: future gpm** | **Gravity: % full** | **Low-pressure: future gpm** | **Low-pressure: % full** |
|----------|--------|------------|----------------|-----------|------------------------|-----------------------------|-------------------|--------------------|-------------------------|---------------------|------------------------------|--------------------------|
| INT-07   | INT-08 | Mill Rd    | 344            | 0.16%     | 1,159                  | 612                         | 0                 | 53%                | 732                     | 63%                 | 716                          | 62%                      |
| INT-08   | INT-09 | Easement   | 345            | 0.15%     | 1,125                  | 612                         | 90                | 62%                | 822                     | 73%                 | 806                          | 72%                      |
| INT-09   | INT-10 | Easement   | 355            | 0.18%     | 1,231                  | 612                         | 101               | 58%                | 833                     | 68%                 | 817                          | 66%                      |
| INT-10   | INT-11 | Easement   | 350            | 0.15%     | 1,128                  | 612                         | 101               | 63%                | 833                     | 74%                 | 817                          | 72%                      |
| INT-11   | INT-12 | Easement   | 356            | 0.17%     | 1,200                  | 612                         | 101               | 59%                | 833                     | 69%                 | 817                          | 68%                      |
| INT-12   | INT-13 | Easement   | 349            | 0.20%     | 1,298                  | 612                         | 101               | 55%                | 833                     | 64%                 | 817                          | 63%                      |

… (the rest is in the original file)
