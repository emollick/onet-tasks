# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## P47\_Selection\_Calculations.xlsx

[Open the file](output/P47_Selection_Calculations.xlsx) · Excel workbook, 587 KB

**Sheet: Read\_Me**

| Plant 47, Bellingham: supporting calculations for the technology selection memorandum |   |
|---|---|
| Prepared under ER-014 Rev. 4. Prices in 2026 dollars. |   |
| Purpose | The main figures in the memorandum can be followed from Memo\_Trace to its calculation and from there to an input. |
| Color code | Blue: typed input. Black: formula on the same sheet. Green: formula that draws on another sheet. Yellow fill: result used in the memorandum. |
| Memo\_Trace | Index of memorandum figures |
| Inputs | Rules, limits, dimensions, reaction data and assumptions, with sources |
| Prices | Unit price book and vendor prices |
| Data\_Logs | Contacts read from the 42 boring logs |
| Soil\_Calc | Soil results and mass per square foot by sample |
| Area\_Grid | 2 ft grid that assigns area to each boring |
| Source\_Mass | Source area, source mass, share by soil type, untreated share, test T2 |
| Water\_Levels | Daily levels, gradients and temperature |
| Data\_Slug, Data\_GW | Conductivity tests; groundwater results |
| Hydraulics | Design conductivity, gradient, water level, temperature |
| Boundary | Plume width, barrier length, trench depth |
| Barrier\_Design | Residence time and iron thickness |
| Heating\_Design | Heated volume, energy, schedule |
| Pump\_Treat | Pumping rate for the alternative at the boundary |
| Screening | Permanganate, vapor extraction, biological treatment, plume clearance |
| Capital | Direct capital by part |
| Cost\_Comparison | All-in capital and net present cost for five trains |
| Threshold\_Tests | Tests T1 to T5 for each train |
| To test a change | Change a blue cell on Inputs. The dimensions set here (heated depth, barrier length, depth and thickness) and all costs follow. |

**Sheet: Memo\_Trace**

| Where each memorandum figure comes from |   |   |   |   |
|---|---|---|---|---|
| Values in column C are live links to the calculation sheets. |   |   |   |   |
| Figure | Memo section | Value | Where it is calculated | Inputs it rests on |
| All-in capital, recommended | 1 | 3,075,010.96 | Cost\_Comparison!B13 | Capital; Palouse and Skagit proposals; price book |
| Net present cost, recommended | 1 | 3,699,919.05 | Cost\_Comparison!B52 | ER-014 Section 5.2 |
| Left in the allotment | 1 | 124989 | Cost\_Comparison!B14 | Olson memorandum |
| Source mass (lb) | 2 | 332.299 | Source\_Mass!B35 | Database Soil\_VOC, Geotech; boring logs |
| Source mass in drift | 2 | 0.7138 | Source\_Mass!B47 | As above |
| Source mass in silt | 2 | 0.1826 | Source\_Mass!B45 | As above |
| Source mass in sand | 2 | 0.1037 | Screening!B17 | As above |
| MW-4 PCE, March 2026, share of baseline | 3 | 0.919 | Screening!E14 | Database GW\_VOC |
| Most permanganate could remove | 3 | 0.0912 | Screening!B18 | SBI-23-071; Source\_Mass |
| Extraction screen flooded, share of year | 3 | 0.4548 | Screening!B26 | Daily water levels; SBE-0347-06 |
| Vinyl chloride left after 196 days, bench (µg/L) | 3 | 3.25 | Screening!B31 | FATL-26-0117 Table 4 |
| Travel time, bio line to wells (days) | 3 | 31.1085 | Screening!B35 | Hydraulics |
| Share of source mass above the silt lens | 3 | 0.0414 | Screening!B25 | Source\_Mass |
| Vinyl chloride the yard option could send to the barrier (µg/L) | 3 | 427.958 | Screening!B40 | Database GW\_VOC; FATL-26-0117 Table 4 |
| Iron thickness that would need (ft) | 3 | 4.4608 | Barrier\_Design!B54 | Barrier\_Design |
| Pumping rate, yearly mean (gpm) | 3 | 3.9204 | Pump\_Treat!B8 | Pump\_Treat |
| Heated volume (cu yd) | 4 | 1851.85 | Heating\_Design!B6 | Drawing C-101; depth set from Soil\_VOC |
| Source mass removed | 4 | 0.8935 | Source\_Mass!B42 | Palouse 95 percent target |
| Source mass removed if heated to 18 ft | 4 | 0.2599 | Source\_Mass!B43 | Palouse basis |
| Palouse schedule (days) | 4 | 217 | Heating\_Design!B9 | Palouse Section 3 |
| Room returned | 4 | 2027-11-18 | Heating\_Design!B10 | Hill email |
| Days in hand | 4 | 27 | Heating\_Design!B11 | Hill email |
| Plume edge, west (X) | 4 | 130.424 | Boundary!B17 | Database GW\_VOC |
| Plume edge, east (X) | 4 | 297.625 | Boundary!B18 | Database GW\_VOC |
| Gravelly sand conductivity (ft/day) | 4 | 36.0413 | Hydraulics!B6 | Database Slug\_Tests |
| Highest 7-day gradient | 4 | 0.0089 | Hydraulics!B9 | Daily water levels |
| Highest water on barrier line (ft bgs) | 4 | 3.0644 | Hydraulics!B13 | Daily water levels |
| Temperature factor | 4 | 2.4284 | Barrier\_Design!B34 | FATL-26-0117; daily record |
| Residence time needed, deep section (h) | 4 | 101.992 | Barrier\_Design!B41 | FATL-26-0117 Table 6; Boundary |
| Residence time provided, deep, highest gradient (h) | 4 | 112.28 | Barrier\_Design!B42 | Hydraulics |
| Margin, deep section, highest gradient | 4 | 1.1009 | Barrier\_Design!B43 | As above |
| Margin, deep section, mean gradient | 4 | 1.5159 | Barrier\_Design!B45 | As above |
| Margin, shallow west | 4 | 1.2981 | Barrier\_Design!C43 | As above |
| Margin, shallow east | 4 | 1.4819 | Barrier\_Design!D43 | As above |
| Iron (tons) | 4 | 720.9 | Cost\_Comparison!B92 | Capital |
| Compliance wells clear by | 4 | 2029-02-09 08:09 | Screening!B48 | Screening |
| Earliest clearance without a barrier | 4 | 2035-01-14 11:31 | Screening!B51 | Screening |
| Barrier price as quoted | 4 | 456732 | Cost\_Comparison!B89 | SBI-26-118 |
| Barrier price at the scope set here | 4 | 1,024,124.50 | Cost\_Comparison!C89 | SBI-26-118 rates |
| Pumping rate, peak (gpm) | 5 | 5.3983 | Pump\_Treat!B7 | Pump\_Treat |
| Net present cost, pump and treat train | 5 | 4,384,821.42 | Cost\_Comparison!C52 | Price book |
| Year the barrier becomes cheaper | 5 | 9 | Cost\_Comparison!B84 | Cost\_Comparison |
| All-in capital, pump and treat train | 5 | 2,226,535.42 | Cost\_Comparison!C13 | Price book |
| Untreated source area (sq ft) | 6 | 1912 | Source\_Mass!B37 | Source\_Mass |
| Untreated source mass (lb) | 6 | 18.0066 | Source\_Mass!B38 | Source\_Mass |
| Outside the treated volume, share | 6 | 0.0595 | Source\_Mass!B41 | Source\_Mass |
| Share outside the room, low estimate | 6 | 0.0304 | Source\_Mass!C52 | Source\_Mass rows 52 to 56 |
| Share outside the room, high estimate | 6 | 0.1238 | Source\_Mass!C56 | Source\_Mass rows 52 to 56 |
| T2 result at the high end | 6 | 0.8278 | Source\_Mass!D56 | Source\_Mass row 56 |
| Margin, deep section, activation-energy case, mean gradient | 8 | 1.3419 | Barrier\_Design!B48 | Barrier\_Design row 48 |
| Outside share at which T2 would fail | 8 | 0.1579 | Source\_Mass!B48 | Source\_Mass row 48 |
| Storm drain below water, share of year | 8 | 0.263 | Hydraulics!B21 | Hydraulics |
| Margin, deep, activation-energy case | 8 | 0.9746 | Barrier\_Design!B47 | Barrier\_Design row 47 |
| Overrun that uses up the allotment | 8 | 0.0406 | Cost\_Comparison!B59 | Cost\_Comparison row 59 |

**Sheet: Threshold\_Tests**

| Threshold tests, ER-014 Section 4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pass/fail entries driven by a calculation are formulas; the rest are judgments with the reason given in the memorandum. |   |   |   |   |   |   |   |
| Test | Requirement | A: Heating + barrier | B: Heating + pump and treat | C: Heating + yard bio + barrier | D: Permanganate + barrier | E: Heating + bio barrier | Calculation or evidence |
| T1 | Cleanup levels met by 31 Dec 2031 and held | Pass | Pass | Fail | Pass | Fail | Barrier\_Design rows 43 and 53; Screening rows 33 to 35 and 48 |
| T2 | 80 percent of source mass in 36 months | Pass | Pass | Pass | Fail | Pass | Source\_Mass row 42; Screening row 18 |
| T3 | No by-product above cleanup level; no vapor hazard | Pass | Pass | Fail | Not shown | Fail | Vinyl chloride for C and E. Chromium reached 96 µg/L at MW-4 and 58 µg/L at MW-5 in the pilot for D |
| T4 | Within plant operating limits | Pass | Pass | Pass | Pass | Pass | Heating\_Design rows 11 and 14. Barrier also needs six weeks or less in the strip |
| T5 | All-in capital within \$3,200,000 | Pass | Pass | Fail | Pass | Pass | Cost\_Comparison row 14 |
|   | All five passed? | Yes | Yes | No | No | No |   |
|   | Net present cost (\$) | 3,699,919.05 | 4,384,821.42 | 4,189,086.33 | 2,415,506.10 | 3,210,980.51 |   |

**Sheet: Cost\_Comparison**

| Capital and net present cost of each train |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| ER-014 Section 5: 20 years, 3.0 percent real, capital at time zero, costs at year end, no escalation, no contingency on operating cost. |   |   |   |   |   |   |
| Train | A | B | C | D | E | Basis |
| Description | Heating + barrier | Heating + pump and treat | Heating + yard bio + barrier | Permanganate + barrier | Heating + bio barrier |   |
| Capital (\$) |   |   |   |   |   |   |
| Source part | 1,251,669.26 | 1,251,669.26 | 1,251,669.26 | 257118 | 1,251,669.26 |   |
| Truck yard part | 0 | 0 | 286000 | 0 | 0 |   |
| Boundary part | 1,077,884.50 | 435100 | 1,077,884.50 | 1,077,884.50 | 190286 |   |
| Direct capital | 2,329,553.76 | 1,686,769.26 | 2,615,553.76 | 1,335,002.90 | 1,441,954.97 |   |
| Engineering and oversight, 12 percent | 279546 | 202412 | 313866 | 160200 | 173035 |   |
| Contingency, 20 percent | 465911 | 337354 | 523111 | 267001 | 288391 |   |
| All-in capital | 3,075,010.96 | 2,226,535.42 | 3,452,530.96 | 1,762,203.83 | 1,903,380.57 |   |
| Allotment less all-in capital | 124989 | 973465 | -252531 | 1,437,796.17 | 1,296,619.43 |   |
| Within the allotment? | Yes | Yes | No | Yes | Yes |   |
| Annual and periodic costs (\$ each) |   |   |   |   |   |   |
| Source groundwater confirmation, years 1 to 5 (M-03) | 14800 | 14800 | 14800 | 0 | 14800 | Trains with heating |
| Injection program sampling, years 1 to 5 (M-04) | 0 | 0 | 0 | 21000 | 0 | Five years assumed |
| Plume monitoring in the truck yard, years 1 to 20 (N-01) | 11200 | 11200 | 11200 | 11200 | 11200 |   |
| Barrier sampling and report, years 1 to 20 (M-02) | 16400 | 0 | 16400 | 16400 | 16400 |   |
| Pump and treat: operation, supplies, sampling, years 1 to 20 (T-04, T-05, T-07) | 0 | 105000 | 0 | 0 | 0 | No equipment replacement is priced, which favors pump and treat |
| Pump and treat: sewer charge, years 1 to 20 (T-06) | 0 | 24314.9 | 0 | 0 | 0 | Pump\_Treat |
| Restore upgradient face of barrier, year 12 (SD-6) | 208888 | 0 | 208888 | 208888 | 0 | Skagit \$135,000 scaled from 2,800 sq ft of face to the face set here |
| Repeat yard injection, year 3 (SC-2) | 0 | 0 | 122000 | 0 | 0 |   |
| Repeat bio barrier injection, every second year (SE-2) | 0 | 0 | 0 | 0 | 113143 | Scaled to 18 wells; years 2 to 20 |
| Cash flow by year (\$) |   |   |   |   |   |   |
| Year | A | B | C | D | E | Discount factor |
| 0 | 3,075,010.96 | 2,226,535.42 | 3,452,530.96 | 1,762,203.83 | 1,903,380.57 | 1 |
| 1 | 42400 | 155315 | 42400 | 48600 | 42400 | 0.9709 |
| 2 | 42400 | 155315 | 42400 | 48600 | 155543 | 0.9426 |
| 3 | 42400 | 155315 | 164400 | 48600 | 42400 | 0.9151 |
| 4 | 42400 | 155315 | 42400 | 48600 | 155543 | 0.8885 |
| 5 | 42400 | 155315 | 42400 | 48600 | 42400 | 0.8626 |
| 6 | 27600 | 140515 | 27600 | 27600 | 140743 | 0.8375 |
| 7 | 27600 | 140515 | 27600 | 27600 | 27600 | 0.8131 |
| 8 | 27600 | 140515 | 27600 | 27600 | 140743 | 0.7894 |
| 9 | 27600 | 140515 | 27600 | 27600 | 27600 | 0.7664 |
| 10 | 27600 | 140515 | 27600 | 27600 | 140743 | 0.7441 |
| 11 | 27600 | 140515 | 27600 | 27600 | 27600 | 0.7224 |
| 12 | 236488 | 140515 | 236488 | 236488 | 140743 | 0.7014 |
| 13 | 27600 | 140515 | 27600 | 27600 | 27600 | 0.681 |
| 14 | 27600 | 140515 | 27600 | 27600 | 140743 | 0.6611 |
| 15 | 27600 | 140515 | 27600 | 27600 | 27600 | 0.6419 |
| 16 | 27600 | 140515 | 27600 | 27600 | 140743 | 0.6232 |
| 17 | 27600 | 140515 | 27600 | 27600 | 27600 | 0.605 |
| 18 | 27600 | 140515 | 27600 | 27600 | 140743 | 0.5874 |
| 19 | 27600 | 140515 | 27600 | 27600 | 27600 | 0.5703 |
| 20 | 27600 | 140515 | 27600 | 27600 | 140743 | 0.5537 |
| Net present cost | 3,699,919.05 | 4,384,821.42 | 4,189,086.33 | 2,415,506.10 | 3,210,980.51 |   |
| Present value of annual and periodic cost | 624908 | 2,158,286.00 | 736555 | 653302 | 1,307,599.95 |   |
| Check: capital + NPV function | 0 | 0 | 0 | 0 | 0 |   |
| Cost of running, years 1 to 5, per year | 42400 | 155315 | 42400 | 48600 | 42400 |   |
| Cost of running, years 6 to 20, per year (ordinary year) | 27600 | 140515 | 27600 | 27600 | 27600 |   |
| Heating + barrier less heating + pump and treat: net present cost | -684902 |   |   |   |   |   |
| Direct cost overrun that would use up the allotment, after contingency (of direct capital) | 0.0406 |   |   |   |   |   |
| Cumulative present cost, by year of operation | A | B | A less B |   |   |   |
| 0 | 3,075,010.96 | 2,226,535.42 | 848476 |   |   |   |
| 1 | 3,116,176.01 | 2,377,326.55 | 738849 |   |   |   |
| 2 | 3,156,142.08 | 2,523,725.71 | 632416 |   |   |   |
| 3 | 3,194,944.08 | 2,665,860.81 | 529083 |   |   |   |
| 4 | 3,232,615.93 | 2,803,856.05 | 428760 |   |   |   |

… (24 more rows in the original file)

**Sheet: Capital**

| Direct capital by part of the remedy |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Quantities are formulas. Prices come from the Prices sheet. |   |   |   |   |   |   |
| Electrical resistance heating, former solvent room |   |   |   |   |   |   |
| Code | Item | Quantity | Unit | Price | Amount | Quantity basis |
| PT-1 | Palouse lump sum | 1 | lump sum | 468000 | 468000 | Holds for 1,500 to 5,000 sq ft and to 30 ft |
| PT-2 | Palouse volume rate | 1851.85 | cu yd | 305 | 564815 | Heating\_Design |
| P-01 | Reroute the 4-in PVC process drain overhead | 1 | lump sum | 28500 | 28500 | Crosses the room at about Y 258, 3.2 ft below slab; PVC would soften |
| W-01 | Abandon PVC wells in the heated area | 7 | each | 1850 | 12950 | MW-2, MW-3, MW-4; pilot points SVE-1, AS-1, VMP-1, VMP-2 (assumed still in place) |
| W-03 | Stainless replacements for MW-2, MW-3, MW-4 | 3 | each | 7900 | 23700 | Needed for the source monitoring in M-03 |
| P-03 | Temporary 600 A feeder | 1 | lump sum | 19500 | 19500 |   |
| P-04 | Electricity for heating | 361111 | kWh | 0.094 | 33944.4 | By owner under the Palouse terms |
| P-02 | Outside linen storage | 9 | month | 5200 | 46800 | 1 April to 15 December 2027, rounded up |
| P-05 | Continuous indoor air monitor | 8 | month | 2400 | 19200 | Through installation, heating and cooling |
| W-06 | Sub-slab vapor probes around the room | 6 | each | 680 | 4080 | Assumption |
| D-05 | Indoor air and sub-slab samples | 24 | each | 395 | 9480 | Assumption: 8 points, 3 rounds |
| D-02 | Independent confirmation borings | 6 | each | 2650 | 15900 | Assumption: to prove test T2; additional to Palouse sampling |
| C-01 | Potholing at the drain | 2 | each | 1450 | 2900 | Assumption |
| C-02 | Private locate | 1 | day | 1900 | 1900 | Assumption |
|   | Direct capital |   |   |   | 1,251,669.26 |   |
| Granular iron barrier, boundary |   |   |   |   |   |   |
| Code | Item | Quantity | Unit | Price | Amount | Quantity basis |
| SD-1 | Mobilization | 1 | lump sum | 168000 | 168000 |   |
| SD-2 | Trench, shallow sections, 18 in | 1995 | sq ft | 58 | 115710 | Length x depth |
| SD-3 | Trench, deep section, 36 in | 2337.5 | sq ft | 67 | 156612 | Length x depth |
| SD-4 | Iron, shallow sections | 210.9 | ton | 780 | 164502 | Length x iron height x thickness x 160 lb/cu ft |
| SD-4 | Iron, deep section | 510 | ton | 780 | 397800 | As above |
| SD-5 | Storm drain crossing at X 228 | 1 | each | 21500 | 21500 |   |
| M-01 | Six performance wells | 1 | lump sum | 27600 | 27600 |   |
| C-01 | Potholing: storm drain, water, gas, electric | 4 | each | 1450 | 5800 | Assumption |
| C-02 | Private locate | 2 | day | 1900 | 3800 | Assumption |
| C-03 | Asphalt replacement along the trench | 1440 | sq ft | 11.5 | 16560 | Assumption: 8 ft wide; not in the Skagit price |
|   | Direct capital |   |   |   | 1,077,884.50 |   |
| Pump and treat, boundary |   |   |   |   |   |   |
| Code | Item | Quantity | Unit | Price | Amount | Quantity basis |
| W-05 | Extraction wells | 3 | each | 27500 | 82500 | Assumption |
| T-01 | Treatment skid, 10 gpm | 1 | lump sum | 236000 | 236000 |   |
| T-02 | Start-up | 1 | lump sum | 34000 | 34000 |   |
| T-03 | Sewer connection and metering | 1 | lump sum | 29500 | 29500 |   |
| C-07 | Yard pipe | 300 | lin ft | 145 | 43500 | Assumption |
| C-01 | Potholing | 4 | each | 1450 | 5800 | Assumption |
| C-02 | Private locate | 2 | day | 1900 | 3800 | Assumption |
|   | Direct capital |   |   |   | 435100 |   |
| Permanganate, former solvent room, sized for sand at the 14-day demand |   |   |   |   |   |   |
| Code | Item | Quantity | Unit | Price | Amount | Quantity basis |
| SA-1 | Option A, two events | 1 | lump sum | 168000 | 168000 |   |
| SA-2 | Additional permanganate | 7884 | lb | 7.6 | 59918.4 | Screening |
| P-02 | Outside linen storage | 2 | month | 5200 | 10400 | Assumption: one month per event |
| D-02 | Independent confirmation borings | 6 | each | 2650 | 15900 | As for heating |
| C-01 | Potholing at the drain | 2 | each | 1450 | 2900 | Assumption |
|   | Direct capital |   |   |   | 257118 |   |
| Biological treatment, truck yard |   |   |   |   |   |   |
| Code | Item | Quantity | Unit | Price | Amount | Quantity basis |
| SC-1 | Option C, first event | 1 | lump sum | 286000 | 286000 | As quoted to 18 ft; misses the gravelly sand, so this is a low figure |
|   | Direct capital |   |   |   | 286000 |   |
| Biological barrier, boundary, lengthened to the same 180 ft |   |   |   |   |   |   |
| Code | Item | Quantity | Unit | Price | Amount | Quantity basis |
| SE-1 | Option E, scaled by number of wells | 1.2857 | factor | 148000 | 190286 | 18 wells in place of 14; deeper wells in the channel would add cost |
|   | Direct capital |   |   |   | 190286 |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Blue = typed input. Black = formula on this sheet. Green = formula drawing on another sheet. "Assumption" marks a judgment made here, not a site measurement. |   |   |   |
| Item | Value | Unit | Source or basis |
| Rules and limits |   |   |   |
| Capital allotment, all-in | 3200000 | \$ | Olson memorandum, 8 May 2026 |
| Engineering and oversight | 0.12 | of direct | ER-014 Section 2 |
| Contingency | 0.2 | of direct | ER-014 Section 2 |
| Real discount rate | 0.03 | per year | ER-014 Section 5.2 |
| Source area threshold, PCE at any depth | 10 | mg/kg | ER-014 Section 2 |
| Source mass to be removed within 36 months | 0.8 | fraction | ER-014 Section 4, test T2 |
| Largest untreated share the Program Manager may accept | 0.1 | fraction | ER-014 Section 6.2 |
| Cleanup level, PCE | 5 | µg/L | Ecology opinion letter, 12 Feb 2026 |
| Cleanup level, TCE | 5 | µg/L | Ecology opinion letter, 12 Feb 2026 |
| Cleanup level, cis-1,2-DCE | 16 | µg/L | Ecology opinion letter, 12 Feb 2026 |
| Cleanup level, vinyl chloride | 0.2 | µg/L | Ecology opinion letter, 12 Feb 2026 |
| Cleanup level, dissolved chromium | 50 | µg/L | Ecology opinion letter, 12 Feb 2026 |
| Cleanup levels to be met by | 2031-12-31 | date | Ecology opinion letter, 12 Feb 2026 |
| Room available from | 2027-04-01 | date | Hill email, 14 May 2026 |
| Room returned by | 2027-12-15 | date | Hill email, 14 May 2026 |
| Longest closure of the strip south of the easement | 6 | weeks | Hill email, 14 May 2026 |
| Spare power at 480 V, three-phase | 900 | A | Hill email, 14 May 2026 |
| Source area and heating |   |   |   |
| Room, west wall X | 186 | ft | Drawing P47-C-101 |
| Room, east wall X | 236 | ft | Drawing P47-C-101 |
| Room, south wall Y | 250 | ft | Drawing P47-C-101 |
| Room, north wall Y | 300 | ft | Drawing P47-C-101 |
| Outside the room, distance a boring is taken to represent | 12 | ft | Assumption: about half the typical boring spacing. Sensitivity on Source\_Mass. |
| Underside of slab | 0.6 | ft | Boring logs |
| Depth to which the deepest sample (24.5 ft) is carried | 25.5 | ft | Assumption: sample depth plus 1 ft |
| Heated interval, top | 4 | ft below slab | Palouse PTR-2026-041, Section 1 |
| Heated interval, base | 24 | ft below slab | Set here: PCE reaches 33 mg/kg at 22.5 ft and is below 1 mg/kg at 24.5 ft |
| Heated interval base as quoted by Palouse | 18 | ft below slab | Palouse PTR-2026-041, Section 1 |
| Reduction inside the heated volume | 0.95 | fraction | Palouse target (95 percent or better; 14-project mean 97 percent) |
| Energy | 195 | kWh/cu yd | Palouse PTR-2026-041, Section 1 |
| Electrode and vapor recovery installation | 42 | days | Palouse Section 3 |
| Heating, 4 to 18 ft | 112 | days | Palouse Section 3 |
| Added heating per extra foot | 3 | days/ft | Palouse Section 3 |
| Cooling, sampling, removal | 45 | days | Palouse Section 3 |
| Room preparation before the electrode rig (drain reroute, well abandonment) | 14 | days | Assumption |
| Heating service | 600 | A | Palouse Section 1 |
| Boundary |   |   |   |
| Barrier, west end X | 125 | ft | Set here from Boundary sheet |
| West step: shallow to deep X | 180 | ft | Set here: PB-2 is the last boring with drift at normal depth |
| East step: deep to shallow X | 265 | ft | Set here: PB-5 is the first boring with drift back at normal depth |
| Barrier, east end X | 305 | ft | Set here from Boundary sheet |
| Barrier centerline Y | 77 | ft | Set here: on the line of borings PB-1 to PB-5 |
| Compliance wells Y | 64 | ft | Wells table |
| Property line Y | 60 | ft | Drawing P47-C-101 |
| South edge of sewer easement Y | 88 | ft | Drawing P47-C-101 |
| Top of iron | 2.5 | ft bgs | Set here: 0.6 ft above the highest daily water level |
| Trench base, shallow sections | 21 | ft bgs | Set here: at least 2 ft into drift |
| Trench base, deep section | 27.5 | ft bgs | Set here: at least 2 ft into drift at PB-3 |
| Iron thickness, shallow sections | 1.5 | ft | Set here: 18-inch cutter |
| Iron thickness, deep section | 3 | ft | Set here: 36-inch cutter, widest single pass in SBI-26-118 |
| Ground elevation on the barrier line | 60.6 | ft NAVD88 | PB-1 to PB-5 logs (60.6 to 60.7) |
| Top of gravelly sand in the deep section | 17 | ft bgs | PB-3 16.8, MW-13D 16.9, PB-4 17.2 |
| Iron porosity | 0.5 | fraction | Fairhaven Part C |
| Iron bulk density | 160 | lb/cu ft | Fairhaven Part C; SBI-26-118 |
| Column temperature | 23 | °C | Fairhaven Part C |
| Rate change per 10 °C | 2 | factor | Assumption: common rule for chlorinated ethenes on iron |

… (28 more rows in the original file)

**Sheet: Prices**

| Unit prices |   |   |   |   |   |
|---|---|---|---|---|---|
| Part 1 copies the HTS 2026 unit price book. Part 2 lists the vendor prices. |   |   |   |   |   |
| Code | Category | Item | Unit | Price | Basis |
| W-01 | Wells | Abandon 2-in monitoring well, grout in place, report | each | 1850 | 2025 awards |
| W-02 | Wells | Monitoring well, 2-in PVC, to 25 ft, flush mount, yard | each | 4600 | 2025 awards |
| W-03 | Wells | Monitoring well, 2-in stainless steel, to 25 ft, inside building | each | 7900 | 2026 quote |
| W-04 | Wells | Monitoring well, 2-in PVC, to 25 ft, inside building | each | 5700 | 2026 quote |
| W-05 | Wells | Extraction well, 6-in, to 27 ft, with pump and pitless adapter | each | 27500 | Plant 12, 2025 |
| W-06 | Wells | Sub-slab vapor probe, installed | each | 680 | 2025 awards |
| D-01 | Drilling and sampling | Direct-push boring in yard to 25 ft, 8 soil VOC samples | each | 1900 | 2025 awards |
| D-02 | Drilling and sampling | Direct-push boring inside building to 25 ft, 8 soil VOC samples | each | 2650 | Plant 47, 2025 |
| D-03 | Drilling and sampling | Groundwater sample, VOC by 8260D, low-flow, per well | each | 310 | Lab agreement |
| D-04 | Drilling and sampling | Groundwater sample, VOC and geochemistry, low-flow, per well | each | 520 | Lab agreement |
| D-05 | Drilling and sampling | Indoor air or sub-slab sample, TO-15 | each | 395 | Lab agreement |
| C-01 | Civil | Utility potholing, vacuum excavation | each | 1450 | 2025 awards |
| C-02 | Civil | Private utility locate, one day | day | 1900 | 2025 awards |
| C-03 | Civil | Asphalt removal and replacement, 4-in | sq ft | 11.5 | 2026 quote |
| C-04 | Civil | Concrete slab removal and replacement, 7-in | sq ft | 38 | Plant 31, 2024 |
| C-05 | Civil | Open excavation, sloped or boxed, to 12 ft | cu yd | 64 | 2025 awards |
| C-06 | Civil | Sheet pile shoring | sq ft | 71 | Plant 8, 2024 |
| C-07 | Civil | Utility trench with 4-in HDPE pipe, yard | lin ft | 145 | 2025 awards |
| P-01 | Plant services | Reroute floor or process drain overhead, 4-in, steel, with lift station | lump sum | 28500 | Plant 31, 2024 |
| P-02 | Plant services | Temporary outside linen storage, climate controlled, 2,500 sq ft | month | 5200 | 2026 quote |
| P-03 | Plant services | 480 V feeder, 600 A, temporary, to 200 ft | lump sum | 19500 | 2026 quote |
| P-04 | Plant services | Electricity, general service rate | kWh | 0.094 | Plant 47 bills |
| P-05 | Plant services | Indoor air monitor, continuous, rental with telemetry | month | 2400 | 2026 quote |
| T-01 | Pump and treat | Treatment skid, 10 gpm, air stripper, carbon polish, iron sequestrant, controls, enclosure | lump sum | 236000 | Plant 12, 2025 |
| T-02 | Pump and treat | Start-up and commissioning | lump sum | 34000 | Plant 12, 2025 |
| T-03 | Pump and treat | Sewer connection and metering station | lump sum | 29500 | City tariff |
| T-04 | Pump and treat | Operator labor, maintenance and parts | year | 74000 | Plant 12, 2025 |
| T-05 | Pump and treat | Carbon, sequestrant and power | year | 18500 | Plant 12, 2025 |
| T-06 | Pump and treat | Sewer discharge, treated groundwater | gallon | 0.0118 | City tariff |
| T-07 | Pump and treat | System sampling and reporting | year | 12500 | Plant 12, 2025 |
| V-01 | Vapor | SVE well, 4-in, inside building | each | 6900 | 2026 quote |
| V-02 | Vapor | Blower skid, 200 scfm, with knockout and controls | lump sum | 74000 | Plant 5, 2024 |
| V-03 | Vapor | Vapor carbon, 2,000-lb vessel, change-out | each | 8700 | 2025 awards |
| M-01 | Performance monitoring | Reactive barrier: 6 performance wells, installed | lump sum | 27600 | 2025 awards |
| M-02 | Performance monitoring | Reactive or biological barrier: annual sampling and report | year | 16400 | Plant 22, 2025 |
| M-03 | Performance monitoring | Source area: confirmation groundwater sampling and report, years 1 to 5 | year | 14800 | Plant 31, 2025 |
| M-04 | Performance monitoring | Injection program: annual sampling and report | year | 21000 | Plant 22, 2025 |
| N-01 | Natural attenuation | Plume monitoring, 8 interior wells, annual with geochemistry and report | year | 11200 | Plant 22, 2025 |
| Vendor prices (firm to 31 December 2026) |   |   |   |   |   |
| PT-1 | Palouse | Design, mobilization, power unit, treatment, start-up, demobilization | lump sum | 468000 | PTR-2026-041 Section 2 |
| PT-2 | Palouse | Electrode installation, operation, vapor recovery, reporting | cubic yard | 305 | PTR-2026-041 Section 2 |
| SA-1 | Skagit A | Permanganate, two events | lump sum | 168000 | SBI-26-118 Option A |
| SA-2 | Skagit A | Additional permanganate, delivered and injected | lb | 7.6 | SBI-26-118 Option A |
| SB-1 | Skagit B | Biological treatment, room, first event | lump sum | 176000 | SBI-26-118 Option B |
| SB-2 | Skagit B | Repeat injection, years 2 and 4 | each | 84000 | SBI-26-118 Option B |
| SC-1 | Skagit C | Biological treatment, truck yard, first event | lump sum | 286000 | SBI-26-118 Option C |
| SC-2 | Skagit C | Repeat injection, year 3 | each | 122000 | SBI-26-118 Option C |
| SD-1 | Skagit D | Mobilization, one-pass trencher and crew | lump sum | 168000 | SBI-26-118 Option D |
| SD-2 | Skagit D | Trench, 12 to 24 in wide | sq ft of face | 58 | SBI-26-118 Option D |
| SD-3 | Skagit D | Trench, 30 and 36 in wide | sq ft of face | 67 | SBI-26-118 Option D |
| SD-4 | Skagit D | Granular iron, delivered and placed | ton | 780 | SBI-26-118 Option D |
| SD-5 | Skagit D | Storm drain crossing | each | 21500 | SBI-26-118 Option D |
| SD-6 | Skagit D | Restore upgradient face, year 12, for the quoted barrier | each | 135000 | SBI-26-118 Option D |
| SE-1 | Skagit E | Biological barrier, 14 wells and first event | lump sum | 148000 | SBI-26-118 Option E |
| SE-2 | Skagit E | Repeat injection, every second year, 14 wells | each | 88000 | SBI-26-118 Option E |
| SV-1 | Samish Bay | Vapor extraction and sparging, direct capital | lump sum | 392000 | SBE-0347-06 Table 5 |
| SV-2 | Samish Bay | Operation, per year for four years | year | 88000 | SBE-0347-06 Table 5 |

**Sheet: Source\_Mass**

| Source area and source mass |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mass per square foot at each boring (Soil\_Calc) times the area nearest that boring (Area\_Grid). Chloroethenes = PCE + TCE + cis-1,2-DCE. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dry density (pcf), mean of Geotech table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sand | 110 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Silt lens | 98 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drift | 101 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Boring | X (ft) | Y (ft) | Highest PCE (mg/kg) | In source area (1/0) | Upper sand (lb/sq ft) | Silt (lb/sq ft) | Lower sand (lb/sq ft) | Drift (lb/sq ft) | Total (lb/sq ft) | In heated interval (lb/sq ft) | In quoted interval (lb/sq ft) | Area inside room (sq ft) | Area outside room (sq ft) | Mass inside (lb) | Mass outside (lb) |
| SB-1 | 194 | 305 | 6.9 | 0 | 0.0001 | 0.0003 | 0.0001 | 0.0019 | 0.0024 | 0.0024 | 0.0006 | 0 | 0 | 0 | 0 |
| SB-2 | 209 | 306 | 3.87 | 0 | 0.0001 | 0.0004 | 0.0001 | 0.001 | 0.0016 | 0.0015 | 0.0006 | 0 | 0 | 0 | 0 |
| SB-3 | 224 | 304 | 5.42 | 0 | 0.0001 | 0.0004 | 0.0002 | 0.0014 | 0.0021 | 0.0021 | 0.0006 | 0 | 0 | 0 | 0 |
| SB-4 | 248 | 304 | 17.6 | 1 | 0.0002 | 0.0014 | 0.0003 | 0.0048 | 0.0068 | 0.0067 | 0.0019 | 0 | 448 | 0 | 3.0266 |
| SB-5 | 177 | 279 | 4.54 | 0 | 0.0001 | 0.0006 | 0.0001 | 0.0012 | 0.002 | 0.002 | 0.0009 | 0 | 0 | 0 | 0 |
| SB-6 | 194 | 281 | 356 | 1 | 0.0044 | 0.02 | 0.0062 | 0.09 | 0.1206 | 0.1197 | 0.0372 | 316 | 8 | 38.1185 | 0.965 |
| SB-7 | 211 | 281 | 513 | 1 | 0.0128 | 0.0499 | 0.0152 | 0.1449 | 0.2229 | 0.2216 | 0.0765 | 396 | 0 | 88.2608 | 0 |
| SB-8 | 228 | 281 | 276 | 1 | 0.0047 | 0.0157 | 0.01 | 0.0973 | 0.1278 | 0.1271 | 0.0327 | 352 | 0 | 44.9892 | 0 |
| SB-9 | 245 | 280 | 18.8 | 1 | 0.0005 | 0.0025 | 0.0007 | 0.0059 | 0.0096 | 0.0095 | 0.0036 | 0 | 392 | 0 | 3.756 |
| SB-10 | 176 | 263 | 7.26 | 0 | 0.0001 | 0.0003 | 0.0002 | 0.0019 | 0.0024 | 0.0024 | 0.0005 | 0 | 0 | 0 | 0 |
| SB-11 | 196 | 264 | 583 | 1 | 0.0052 | 0.0117 | 0.0063 | 0.125 | 0.1483 | 0.1476 | 0.0226 | 304 | 0 | 45.0726 | 0 |
| SB-12 | 209 | 261 | 509 | 1 | 0.0063 | 0.0416 | 0.0124 | 0.1298 | 0.19 | 0.189 | 0.0587 | 228 | 0 | 43.327 | 0 |
| SB-13 | 224 | 262 | 417 | 1 | 0.0053 | 0.0367 | 0.0094 | 0.1099 | 0.1613 | 0.1604 | 0.0505 | 324 | 0 | 52.2485 | 0 |
| SB-14 | 176 | 247 | 6.82 | 0 | 0.0001 | 0.0002 | 0.0001 | 0.0015 | 0.0019 | 0.0019 | 0.0004 | 0 | 0 | 0 | 0 |
| SB-15 | 195 | 245 | 16.9 | 1 | 0.0003 | 0.0009 | 0.0005 | 0.0039 | 0.0056 | 0.0055 | 0.0016 | 64 | 268 | 0.3554 | 1.4882 |
| SB-16 | 210 | 246 | 42.2 | 1 | 0.0007 | 0.0024 | 0.0009 | 0.011 | 0.015 | 0.0149 | 0.0038 | 64 | 172 | 0.9606 | 2.5816 |
| SB-17 | 226 | 248 | 30.3 | 1 | 0.0006 | 0.0025 | 0.0011 | 0.0062 | 0.0104 | 0.0103 | 0.004 | 92 | 212 | 0.9598 | 2.2116 |
| SB-18 | 246 | 247 | 20.4 | 1 | 0.0003 | 0.0017 | 0.0006 | 0.0071 | 0.0097 | 0.0096 | 0.0031 | 0 | 412 | 0 | 3.9776 |
| SB-19 | 263 | 273 | 6.28 | 0 | 0.0001 | 0.0003 | 0.0002 | 0.0017 | 0.0023 | 0.0023 | 0.0006 | 0 | 0 | 0 | 0 |
| SB-20 | 214 | 234 | 5.21 | 0 | 0.0001 | 0.0002 | 0.0001 | 0.0014 | 0.0018 | 0.0018 | 0.0004 | 0 | 0 | 0 | 0 |
| Total |   |   |   |   |   |   |   |   |   |   |   | 2140 | 1912 | 314.292 | 18.0066 |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source mass, whole source area | 332.299 | lb |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source area | 4052 | sq ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source area outside the room | 1912 | sq ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source mass outside the room | 18.0066 | lb |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of source mass outside the room | 0.0542 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of room mass within the heated interval | 0.9944 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of source mass outside the treated volume (beside, above and below it) | 0.0595 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source mass removed: heating to the base set here | 0.8935 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source mass removed: heating to 18 ft as quoted | 0.2599 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of source mass in upper sand | 0.0414 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share in silt lens | 0.1826 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share in lower sand | 0.0623 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share in drift | 0.7138 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Untreated share at which heating at 95 percent would no longer reach 80 percent | 0.1579 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How sensitive is the untreated share to the method? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Method | Outside mass (lb) | Share | T2 result |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside limit 8 ft from a boring | 9.8516 | 0.0304 | 0.916 |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside limit 10 ft from a boring | 14.3909 | 0.0438 | 0.9033 |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside limit 12 ft from a boring | 18.0066 | 0.0542 | 0.8935 |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside limit 15 ft from a boring | 28.5591 | 0.0833 | 0.866 |   |   |   |   |   |   |   |   |   |   |   |   |
| No distance limit (grid edge) | 44.3961 | 0.1238 | 0.8278 |   |   |   |   |   |   |   |   |   |   |   |   |
| The source limit is not closed to the north and east of SB-4 or to the south-east of SB-18: no boring below 10 mg/kg lies beyond them. Soil cores also tend to miss separate liquid, so total mass is a low estimate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Heating\_Design**

| Electrical resistance heating: volume, power and time |   |   |   |
|---|---|---|---|
| Palouse rates applied to the interval set here. |   |   |   |
| Item | Value | Unit | Note |
| Room area | 2500 | sq ft |   |
| Heated volume | 1851.85 | cu yd |   |
| Heated volume as quoted | 1296.3 | cu yd |   |
| Energy | 361111 | kWh |   |
| Palouse schedule, start of installation to equipment out | 217 | days |   |
| Room returned, with preparation from 1 April | 2027-11-18 |   |   |
| Days in hand before 15 December 2027 | 27 | days |   |
| Heating starts | 2027-05-27 |   |   |
| Heating ends | 2027-10-04 |   |   |
| Power left for the plant | 300 | A |   |
| Average load | 115.741 | kW |   |

**Sheet: Boundary**

| Plume width, barrier length and trench depth |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Highest result on record at each boundary point, with log-linear interpolation to the cleanup level. Duplicates included. |   |   |   |   |   |   |
| Location | X (ft) | PCE (µg/L) | TCE (µg/L) | cis-DCE (µg/L) | VC (µg/L) | March 2026 PCE |
| MW-11 | 100 | 0.5 | 0.5 | 0.5 | 0.1 | 0.5 |
| MW-12 | 150 | 22 | 2.34 | 5.31 | 0.217 | 14 |
| PB-2 | 180 | 205 | 21 | 47 | 3.1 |   |
| MW-13 | 205 | 476 | 56.3 | 119 | 9.93 | 376 |
| MW-13D | 209 | 672 | 58.4 | 111 | 8.97 | 610 |
| PB-3 | 205 | 590 | 55 | 98 | 6.9 |   |
| PB-4 | 235 | 430 | 44 | 91 | 6.1 |   |
| MW-14 | 260 | 126 | 16.1 | 36.3 | 1.63 | 95 |
| MW-15 | 310 | 1.73 | 0.5 | 0.5 | 0.1 | 1.1 |
| MW-11 and the MW-15 vinyl chloride results are non-detects; the reporting limit is used, which places the edges farther out. |   |   |   |   |   |   |
| Plume edges |   |   |   |   |   |   |
| West edge, PCE at 5 µg/L | 130.424 | X, ft |   |   |   |   |
| East edge, PCE at 5 µg/L | 297.625 | X, ft |   |   |   |   |
| East edge, vinyl chloride at 0.2 µg/L | 297.583 | X, ft |   |   |   |   |
| Barrier beyond the west edge | 5.4238 | ft |   |   |   |   |
| Barrier beyond the east edge | 7.375 | ft |   |   |   |   |
| Barrier length | 180 | ft |   |   |   |   |
| Length of shallow sections | 95 | ft |   |   |   |   |
| Length of deep section | 85 | ft |   |   |   |   |
| PCE passing the east end of the barrier as quoted (X 275) | 34.8075 | µg/L | 140 ft centered on MW-13 = X 135 to X 275 |   |   |   |
| Depth to drift and embedment |   |   |   |   |   |   |
| Boring | X (ft) | Drift top (ft bgs) | Trench base (ft bgs) | Into drift (ft) | Base as quoted | Quoted: into drift (ft) |
| PB-1 | 125 | 17.6 | 21 | 3.4 | 20 | 2.4 |
| MW-12 | 150 | 17.9 | 21 | 3.1 | 20 | 2.1 |
| PB-2 | 180 | 18.7 | 21 | 2.3 | 20 | 1.3 |
| PB-3 | 205 | 25.2 | 27.5 | 2.3 | 20 | -5.2 |
| MW-13D | 209 | 25 | 27.5 | 2.5 | 20 | -5 |
| PB-4 | 235 | 24.5 | 27.5 | 3 | 20 | -4.5 |
| MW-14 | 260 | 18.6 | 27.5 | 8.9 | 20 | 1.4 |
| PB-5 | 265 | 18.4 | 21 | 2.6 | 20 | 1.6 |
| MW-15 | 310 | 17.3 | 21 | 3.7 | 20 | 2.7 |
| Open gravelly sand below the quoted base at PB-3 | 5.2 | ft |   |   |   |   |
| Width of the strip, property line to easement | 28 | ft | A trench wider than 36 in needs two passes and a 35 ft strip (SBI-26-118), so 36 in is the limit here |   |   |   |

**Sheet: Hydraulics**

| Hydraulic design values |   |   |   |
|---|---|---|---|
| Conductivity, gradient, water level and temperature used for the boundary design. |   |   |   |
| Item | Value | Unit | Note |
| Conductivity, outwash sand, geometric mean | 19.9023 | ft/day | 18 tests; 1 cm/s = 2,834.65 ft/day |
| Conductivity, gravelly sand, geometric mean | 36.0413 | ft/day | 6 tests at MW-13D, PB-3 and PB-4 |
| Conductivity, gravelly sand, highest test | 39.9686 | ft/day |   |
| Mean gradient, last 365 days | 0.0065 | ft/ft | MW-3 to MW-13, 1 June 2025 to 31 May 2026 |
| Highest 7-day mean gradient | 0.0089 | ft/ft | MW-9 to MW-13, the pair nearest the barrier |
| Highest daily water level at MW-13 | 57.42 | ft NAVD88 |   |
| Lowest daily water level at MW-13 | 52.14 | ft NAVD88 |   |
| Highest water level on the barrier line | 57.5356 | ft NAVD88 |   |
| Depth to highest water on the barrier line | 3.0644 | ft bgs |   |
| Depth to lowest water on the barrier line | 8.376 | ft bgs |   |
| Iron above the highest water | 0.5644 | ft |   |
| Lowest groundwater temperature at MW-13 | 10.2 | °C |   |
| Shallowest water below the room (MW-3) | 2.75 | ft below slab |   |
| Deepest water below the room (MW-3) | 9 | ft below slab |   |
| Share of the last year with water below 8 ft, the base of the extraction screen | 0.2521 |   |   |
| Share of the last year with water above 5.4 ft | 0.4548 |   | Extraction raised water 1.9 ft in the pilot, so at 5.4 ft the 3.5 to 8 ft screen is flooded |
| Share of the last year with water above the storm drain invert at the barrier | 0.263 |   | Invert 4 ft bgs, drawing P47-C-101 |
| Highest groundwater velocity in sand below the room | 0.7082 | ft/day | Palouse needs extra electrodes above about 1 ft/day |
| Mean groundwater velocity, sand | 0.5143 | ft/day |   |
| Mean groundwater velocity, gravelly sand | 0.9314 | ft/day |   |

**Sheet: Barrier\_Design**

| Iron thickness |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sequential first-order decay of PCE, TCE, cis-1,2-DCE and vinyl chloride with Fairhaven half-lives and yields, corrected to groundwater temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rates at 23 °C (per hour) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | PCE | TCE | cis-DCE | VC |   |   |   |   |   |   |   |   |   |   |   |
| k = ln 2 / half-life | 0.4951 | 0.4077 | 0.1612 | 0.1118 |   |   |   |   |   |   |   |   |   |   |   |
| Influent cases (µg/L) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Deep section | West shallow | East shallow | Fairhaven sample | Yard bio feed |   |   |   |   |   |   |   |   |   |   |
| PCE | 672 | 205 | 126 | 368 | 0 |   |   |   |   |   |   |   |   |   |   |
| TCE | 58.4 | 21 | 16.1 | 42 | 0 |   |   |   |   |   |   |   |   |   |   |
| cis-1,2-DCE | 119 | 47 | 36.3 | 90 | 0 |   |   |   |   |   |   |   |   |   |   |
| Vinyl chloride | 9.93 | 3.1 | 1.63 | 5.6 | 427.958 |   |   |   |   |   |   |   |   |   |   |
| Coefficients of the decay chain (µmol/L) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PCE | 4.0523 | 1.2362 | 0.7598 | 2.2191 | 0 |   |   |   |   |   |   |   |   |   |   |
| TCE: PCE term | -1.8371 | -0.5604 | -0.3444 | -1.006 | 0 |   |   |   |   |   |   |   |   |   |   |
| TCE: TCE term | 2.2815 | 0.7202 | 0.467 | 1.3257 | 0 |   |   |   |   |   |   |   |   |   |   |
| DCE: PCE term | 0.1346 | 0.0411 | 0.0252 | 0.0737 | 0 |   |   |   |   |   |   |   |   |   |   |
| DCE: TCE term | -0.2264 | -0.0715 | -0.0463 | -0.1315 | 0 |   |   |   |   |   |   |   |   |   |   |
| DCE: DCE term | 1.3194 | 0.5152 | 0.3956 | 0.9863 | 0 |   |   |   |   |   |   |   |   |   |   |
| VC: PCE term | -0.0028 | -0.0009 | -0.0005 | -0.0015 | 0 |   |   |   |   |   |   |   |   |   |   |
| VC: TCE term | 0.0062 | 0.0019 | 0.0013 | 0.0036 | 0 |   |   |   |   |   |   |   |   |   |   |
| VC: DCE term | -0.2153 | -0.0841 | -0.0645 | -0.1609 | 0 |   |   |   |   |   |   |   |   |   |   |
| VC: VC term | 0.3708 | 0.1326 | 0.0899 | 0.2485 | 6.8473 |   |   |   |   |   |   |   |   |   |   |
| Residence time needed at 23 °C (h), read from the table below |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PCE | 10 | 7.75 | 6.75 | 8.75 | 0 |   |   |   |   |   |   |   |   |   |   |
| TCE | 9 | 5.75 | 4.5 | 7.5 | 0 |   |   |   |   |   |   |   |   |   |   |
| cis-1,2-DCE | 13 | 7 | 5.5 | 11.25 | 0 |   |   |   |   |   |   |   |   |   |   |
| Vinyl chloride | 42 | 32.25 | 28.25 | 38 | 68.75 |   |   |   |   |   |   |   |   |   |   |
| Controlling | 42 | 32.25 | 28.25 | 38 | 68.75 |   |   |   |   |   |   |   |   |   |   |
| Temperature correction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slower reaction in the ground, factor | 2.4284 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same, from activation energy (sensitivity) | 2.7431 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thickness check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Deep section | West shallow | East shallow |   |   |   |   |   |   |   |   |   |   |   |   |
| Conductivity (ft/day) | 36.0413 | 19.9023 | 19.9023 |   |   |   |   |   |   |   |   |   |   |   |   |
| Iron thickness (ft) | 3 | 1.5 | 1.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Residence time needed in the ground (h) | 101.992 | 78.3156 | 68.602 |   |   |   |   |   |   |   |   |   |   |   |   |
| Residence time provided at highest gradient (h) | 112.28 | 101.664 | 101.664 |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin at highest gradient | 1.1009 | 1.2981 | 1.4819 |   |   |   |   |   |   |   |   |   |   |   |   |
| Residence time provided at mean gradient (h) | 154.606 | 139.988 | 139.988 |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin at mean gradient | 1.5159 | 1.7875 | 2.0406 |   |   |   |   |   |   |   |   |   |   |   |   |
| Thickness needed at highest gradient (ft) | 2.7251 | 1.1555 | 1.0122 |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin, activation-energy case, highest gradient | 0.9746 | 1.1492 | 1.3119 |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin, activation-energy case, mean gradient | 1.3419 | 1.5824 | 1.8065 |   |   |   |   |   |   |   |   |   |   |   |   |
| Check of the barrier as quoted against the deep section |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Residence time provided at highest gradient in gravelly sand | 37.4267 | h |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of the residence time needed | 0.367 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yard bio feed: residence time needed in the ground | 166.952 | h | Compare with row 42 (deep section) |   |   |   |   |   |   |   |   |   |   |   |   |
| Yard bio feed: thickness needed at highest gradient | 4.4608 | ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deep section margin at the highest gravelly sand test and highest gradient | 0.9927 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Concentration against residence time at 23 °C (µg/L) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Deep section |   |   |   | West shallow |   |   |   | East shallow |   |   |   | Fairhaven sample |   |   |
| Time (h) | PCE | TCE | DCE | VC | PCE | TCE | DCE | VC | PCE | TCE | DCE | VC | PCE | TCE | DCE |
| 0 | 672 | 58.4 | 119 | 9.93 | 205 | 21 | 47 | 3.1 | 126 | 16.1 | 36.3 | 1.63 | 368 | 42 | 90 |
| 0.25 | 593.764 | 57.4501 | 114.556 | 9.8059 | 181.133 | 20.4016 | 45.2352 | 3.0736 | 111.331 | 15.4228 | 34.9359 | 1.6307 | 325.156 | 40.5089 | 86.6277 |
| 0.5 | 524.637 | 56.044 | 110.282 | 9.6796 | 160.045 | 19.694 | 43.5372 | 3.0458 | 98.3694 | 14.7084 | 33.6227 | 1.6297 | 287.301 | 38.862 | 83.3816 |
| 0.75 | 463.557 | 54.2897 | 106.171 | 9.5514 | 141.412 | 18.9071 | 41.9029 | 3.0165 | 86.9169 | 13.9725 | 32.3581 | 1.627 | 253.853 | 37.1094 | 80.2562 |
| 1 | 409.589 | 52.2772 | 102.213 | 9.4216 | 124.949 | 18.0659 | 40.3296 | 2.9861 | 76.7979 | 13.2275 | 31.1401 | 1.6228 | 224.298 | 35.2922 | 77.2463 |
| 1.25 | 361.903 | 50.0816 | 98.4019 | 9.2904 | 110.402 | 17.1908 | 38.8146 | 2.9544 | 67.8569 | 12.4839 | 29.967 | 1.6172 | 198.185 | 33.4441 | 74.3472 |
| 1.5 | 319.77 | 47.7646 | 94.7316 | 9.158 | 97.5488 | 16.2986 | 37.3556 | 2.9218 | 59.9568 | 11.7496 | 28.8369 | 1.6103 | 175.112 | 31.592 | 71.5544 |
| 1.75 | 282.541 | 45.3768 | 91.1959 | 9.0247 | 86.1919 | 15.4028 | 35.9502 | 2.8882 | 52.9765 | 11.0312 | 27.7483 | 1.6022 | 154.725 | 29.7576 | 68.8638 |

… (473 more rows and more columns in the original file)

… (8 more sheets in the original file: Pump\_Treat, Screening, Soil\_Calc, Area\_Grid, Water\_Levels, Data\_Logs, Data\_Slug, Data\_GW)

## P47\_Selection\_Memorandum.docx

[Open the file](output/P47_Selection_Memorandum.docx) · Word document, 372 KB

**Halvorsen Textile Services, Inc.** \| Environmental Remediation Program

**SELECTION MEMORANDUM**

**To:** Dmitri Taylor, Remediation Program Manager

**From:** Arthur Stewart, Environmental Engineering Technologist

**Date:** 19 June 2026

**Subject:** Plant 47, Bellingham: recommended cleanup remedy

#### 1. Recommendation

I recommend that HTS build the remedy in Table 1 and Figure 1 in 2027. Its all-in capital is **\$3,075,000**, which is \$125,000 below the \$3,200,000 allotment. Its net present cost over 20 years is **\$3,700,000**. It passes all five threshold tests of ER-014. One other combination passes, heating with pump and treat at the boundary, and it costs \$685,000 more in net present cost.

Table 1. Recommended remedy

| **Part of the site**                 | **Technology**                                       | **What is built**                                                    | **Direct capital** |
|--------------------------------------|------------------------------------------------------|----------------------------------------------------------------------|--------------------|
| Source below the former solvent room | Electrical resistance heating                        | The whole 50 ft by 50 ft room, heated from 4 to 24 ft below the slab | \$1,252,000        |
| Plume under the truck yard           | No active treatment                                  | Yearly monitoring of eight existing wells                            | \$0                |
| Property boundary                    | Barrier of granular iron across the groundwater path | 180 ft long, 21 to 27.5 ft deep, with iron 18 to 36 inches thick     | \$1,078,000        |

Three decisions are needed:

1.  **Departure from ER-014 (you, with Mr. Olson’s concurrence).** About 6 percent of the source mass lies where we cannot treat it until 2031. You may accept up to 10 percent. My high estimate is 12 percent, so I suggest that Mr. Olson also concur.

2.  **Capital (the Committee, 25 June).** Approve \$3,075,000 for the recommended remedy. Name heating with pump and treat, at \$2,227,000, as the fallback if final design cannot confirm the barrier (Section 8).

3.  **Contracts (you).** Sign both vendors by 31 December 2026, when their prices lapse.

#### 2. What the site data show

- **Most of the solvent is in clay and silt.** The source area holds about 330 lb of chloroethenes. Of this, 71 percent is in the clay (glaciomarine drift) that starts about 18 ft below the slab, 18 percent is in a silt lens at 10 to 11 ft, and 10 percent is in sand. A technology that reaches only the sand cannot meet the 80 percent removal test.

- **The source is wider than the room.** Soil above 10 mg/kg tetrachloroethene (PCE) extends under the clean linen aisle, the first tunnel washer and a spot north of it.

- **Groundwater rises and speeds up in winter.** Below the room it ranges from 2.8 to 9.0 ft below the slab. The gradient toward the creek peaks at 0.0089, against a yearly mean of 0.0065.

- **A deep, fast channel crosses the boundary.** Between about X 180 and X 265, gravelly sand reaches 25 ft below ground. It carries water almost twice as fast as the sand above, and it holds the highest boundary result: 610 µg/L PCE at MW-13D in March 2026, against a cleanup level of 5.

#### 3. Screening

T1 to T5 are the five threshold tests of ER-014, set out in Table 4. X and Y are plant grid coordinates in feet.

Table 2. Screening result for each technology

| **Technology**                                      | **Where**  | **Result**                               | **Evidence**                                                                                                                                                                                                                                                                   |
|-----------------------------------------------------|------------|------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Electrical resistance heating                       | Source     | Carried                                  | Heats clay and silt as readily as sand. Fits the room, the power supply and the 2027 window.                                                                                                                                                                                   |
| Permanganate injection                              | Source     | Carried for comparison; fails T2         | Reaches sand only, so it could remove at most 9 percent of the source mass. PCE rebounded after the pilot.                                                                                                                                                                     |
| Vapor extraction and air sparging                   | Source     | Dropped                                  | The extraction wells reach soil above the silt, which holds 4 percent of the mass, and their screens would be flooded about 45 percent of the year. Only 21 percent of the sparged helium was recovered, and it surfaced up to 40 ft away, so vapor could enter the work area. |
| Biological treatment                                | Source     | Dropped                                  | Reaches sand only. Makes vinyl chloride and methane below an occupied building.                                                                                                                                                                                                |
| Excavation                                          | Source     | Dropped                                  | The plant allows no open excavation inside. Columns stand on shallow footings.                                                                                                                                                                                                 |
| Biological treatment                                | Truck yard | Carried for comparison; fails T1, T3, T5 | Could send about 430 µg/L vinyl chloride to the barrier. That needs 4.5 ft of iron; 3 ft is the most we can place.                                                                                                                                                             |
| No active treatment, with monitoring                | Truck yard | Carried                                  | The barrier intercepts the plume before the compliance wells.                                                                                                                                                                                                                  |
| Granular iron barrier                               | Boundary   | Carried                                  | Fairhaven’s column test brought every compound to its cleanup level. Needs a larger barrier than quoted.                                                                                                                                                                       |
| Biological barrier                                  | Boundary   | Carried for comparison; fails T1, T3     | The bench test still held 3.25 µg/L vinyl chloride after 196 days at 22 °C; the level is 0.2. Water reaches the wells in about 31 days.                                                                                                                                        |
| Pump and treat                                      | Boundary   | Carried                                  | Proven equipment. About 4 gpm on average, within the 10 gpm skid in our price book.                                                                                                                                                                                            |
| Boundary treatment alone, or source treatment alone | Whole site | Dropped                                  | Ecology will not accept containment alone, and it fails T2. Without boundary treatment, the wells would not clear before about 2035.                                                                                                                                           |

##### Why not permanganate, after a 95 percent reduction in 2023?

The 95 percent figure was real but temporary, and it described water in sand. The last sample in the report was taken while permanganate was still in the well. Our later sampling shows PCE at MW-4 climbing back from 1,050 µg/L to 19,300 µg/L by March 2026, which is 92 percent of the starting level. The soil cores explain it: PCE in sand fell by 88 percent, but in the silt and clay it hardly changed (226 to 209 mg/kg at 10.7 ft; 318 to 331 mg/kg at 18.8 ft). The clay took no flow at 60 psi.

The quoted dose is also too small. Fairhaven found that sand uses 3.8 g/kg in 14 days and was still consuming, against the 1.2 g/kg in the quote. The pilot also released chromium: 96 µg/L at MW-4 and 58 µg/L at MW-5, against a cleanup level of 50. It had faded to 2 to 3 µg/L by 2026.

#### 4. Basis of design

##### Source: electrical resistance heating

Palouse priced the room from 4 to 18 ft, which stops at the top of the clay and would remove only 26 percent of the source mass. PCE is still 33 mg/kg at 22.5 ft and falls below 1 mg/kg at 24.5 ft, so I set the base at 24 ft. This raises the volume from 1,296 to 1,852 cubic yards at the same firm rate. At Palouse’s 95 percent target, **89 percent of the whole source mass is removed**, against the 80 percent required.

The work takes 217 days. With two weeks of preparation from 1 April 2027, the room is returned on 18 November, 27 days before Ms. Hill’s deadline. Heating draws 600 A of the 900 A spare. Vapor is held under vacuum, the slab is sealed and indoor air is monitored continuously. The PVC process drain and the PVC wells in the room would soften, so the price includes an overhead reroute and stainless replacement wells.

##### Boundary: granular iron barrier

Skagit’s layout would not protect the compliance wells. Its 20 ft trench leaves 5.2 ft of contaminated gravelly sand open below it, its iron starts below the winter water table, and its 38-hour residence time comes from a warm laboratory column. Table 3 gives the corrected basis.

Table 3. Barrier as quoted and as set here

| **Item**              | **As quoted** | **Set here**                                          | **Reason**                                                                                  |
|-----------------------|---------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Length                | 140 ft        | 180 ft (X 125 to X 305)                               | Plume edges at X 130 and X 298 from the highest results on record                           |
| Trench base           | 20 ft         | 27.5 ft from X 180 to 265; 21 ft elsewhere            | At least 2 ft into clay at every boring on the line                                         |
| Top of iron           | 8 ft          | 2.5 ft                                                | Highest water is 3.1 ft below ground                                                        |
| Water speed           | 0.128 ft/day  | 0.32 ft/day in the channel; 0.18 in sand (Darcy flux) | Channel conductivity 36 ft/day; winter gradient                                             |
| Residence time needed | 38 hours      | 102 hours in the channel; up to 78 in sand            | Higher concentrations at MW-13 and MW-13D; reaction 2.4 times slower at 10 °C than at 23 °C |
| Iron thickness        | 12 inches     | 36 inches in the channel; 18 inches elsewhere         | Gives 112 and 102 hours in the fastest week; 155 hours in the channel at the yearly mean    |
| Iron                  | 134 tons      | 721 tons                                              | Follows from the above                                                                      |
| Vendor price, direct  | \$457,000     | \$1,024,000                                           | Skagit’s firm unit rates                                                                    |

The channel section is the tightest part of this design. In the fastest week of winter it gives 1.10 times the time needed, and at the yearly mean 1.5 times. Thirty-six inches is the limit: wider iron needs two passes and a 35 ft working strip, and we have 28 ft between the easement and the property line. Vinyl chloride sets the time. Six performance wells will show how the iron is working, and the cost includes restoring its upgradient face in year 12. With the barrier in by the end of September 2027, I expect the compliance wells to clear by about early 2029, well before 31 December 2031.

##### Truck yard: no active treatment

The barrier intercepts the plume, so treating the yard is not needed to meet the 2031 date. Biological treatment there would add \$286,000 of direct capital, break the allotment and overload the iron with vinyl chloride. Once the source is heated, the plume should weaken over several years. Water that has already crossed the boundary (118 µg/L PCE at MW-16 in March 2026) will not pass through the iron. It should flush toward the creek once the barrier cuts off its supply.

Figure 1. Recommended remedy in plan and in section along the boundary

(picture)

#### 5. Threshold tests and cost comparison

A train is a complete set of technologies for the three parts of the site. All five trains use the same 20-year period and 3.0 percent real discount rate. D and E cost less than the recommended train, but neither would clean up the site as required.

Table 4. Trains compared (2026 dollars)

|                                 | **A: Heating + barrier (recommended)** | **B: Heating + pump and treat** | **C: Heating + yard biological + barrier** | **D: Permanganate + barrier** | **E: Heating + biological barrier** |
|---------------------------------|----------------------------------------|---------------------------------|--------------------------------------------|-------------------------------|-------------------------------------|
| T1 Cleanup levels by 2031       | Pass                                   | Pass                            | Fail                                       | Pass                          | Fail                                |
| T2 80 percent removed           | Pass                                   | Pass                            | Pass                                       | Fail                          | Pass                                |
| T3 No new hazard                | Pass                                   | Pass                            | Fail                                       | Not shown                     | Fail                                |
| T4 Plant limits                 | Pass                                   | Pass                            | Pass                                       | Pass                          | Pass                                |
| T5 Within allotment             | Pass                                   | Pass                            | Fail                                       | Pass                          | Pass                                |
| Direct capital (\$)             | 2,330,000                              | 1,687,000                       | 2,616,000                                  | 1,335,000                     | 1,442,000                           |
| **All-in capital (\$)**         | **3,075,000**                          | **2,227,000**                   | **3,453,000**                              | **1,762,000**                 | **1,903,000**                       |
| Yearly cost, years 1 to 5 (\$)  | 42,000                                 | 155,000                         | 42,000                                     | 49,000                        | 42,000                              |
| Yearly cost, years 6 to 20 (\$) | 28,000                                 | 141,000                         | 28,000                                     | 28,000                        | 28,000                              |
| Periodic cost (\$)              | 209,000 in year 12                     | None                            | 122,000 in year 3; 209,000 in year 12      | 209,000 in year 12            | 113,000 every second year           |
| **Net present cost (\$)**       | **3,700,000**                          | **4,385,000**                   | **4,189,000**                              | **2,416,000**                 | **3,211,000**                       |

- **B passes all five tests but costs more to own.** It saves \$848,000 of capital but costs about \$141,000 a year to run, against \$28,000 for A. A becomes the cheaper of the two from year 9.

- **C** is over the allotment, and its vinyl chloride would pass through the barrier. **D** leaves the silt and clay untreated. “Not shown” means that the pilot’s chromium release has not been shown to be safe at full scale. **E** would release vinyl chloride at the compliance wells.

Table 5. All-in capital of the recommended train

| **Item**                                                         | **Amount (\$)** |
|------------------------------------------------------------------|-----------------|
| Palouse: heating at its firm rates                               | 1,033,000       |
| Drain reroute, well sealing and replacement, feeder, electricity | 119,000         |
| Outside linen storage, nine months                               | 47,000          |
| Air monitoring, confirmation borings, utility checks             | 53,000          |
| Skagit: barrier at its firm rates                                | 1,024,000       |
| Performance wells, utility checks, asphalt                       | 54,000          |
| **Direct capital**                                               | **2,330,000**   |
| Engineering and oversight, 12 percent                            | 280,000         |
| Contingency, 20 percent                                          | 466,000         |
| **All-in capital**                                               | **3,075,000**   |

#### 6. Departure from ER-014

**What is left and where.** About 1,900 square feet of source area lies outside the room: under the clean linen aisle, under machine 1 of the tunnel washer line, and around boring SB-4 to the north. It holds about 18 lb. With thin layers above and below the heated interval, 5.9 percent of the source mass is outside the treated volume. Depending on how far each boring is taken to represent, the area outside the room holds 3 percent to 12 percent. Even at 12 percent, the remedy removes 83 percent of the source mass and passes T2.

**Why.** The aisle can close only for single weekends, and no drilling is allowed between or under the machines. Palouse states that heat does little useful work beyond the electrode field.

**What controls it.** Groundwater from this area flows south to the boundary within the length of the barrier.

**When it can be treated.** The washer line is due for replacement in July 2031, when the floor will be clear for about three weeks. I suggest that we bore the area beforehand where access allows, choose a method from the results, and put the work in the fiscal 2031 budget. No cost for it is included here.

#### 7. Order of construction

Table 6. Sequence

| **When**                     | **Work**                                                                                                                                                                          |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| July to December 2026        | Final design and barrier checks (Section 8). Sign Palouse and Skagit by 31 December.                                                                                              |
| 1 to 14 April 2027           | Take over the room and move the linen to outside storage. Reroute the process drain, starting at the washer line, within the 72-hour limit on stopping it. Abandon the PVC wells. |
| 15 April to 18 November 2027 | Install electrodes (42 days), heat from 27 May to 4 October (130 days), then cool, sample and clear the room (45 days). Return it by 15 December at the latest.                   |
| August and September 2027    | Build the barrier while water is low. Close the strip for no more than six weeks.                                                                                                 |
| 2028 onward                  | Sample the source, plume and barrier wells each year. Treat the remaining source area from July 2031.                                                                             |

#### 8. Main uncertainties, and what would change the recommendation

- **Barrier thickness in the channel.** If cold water slows the iron more than I assumed (2.7 times rather than 2.4), the channel section falls just short in the fastest week of winter (0.97 of the time needed), though not at the yearly mean (1.3). **Change to train B if** design borings, conductivity tests and a cold column test on MW-13D water show that more than 36 inches is needed. Train B fits the allotment.

- **Capital headroom.** Beyond the 20 percent contingency, direct cost can grow only 4.1 percent before the allotment is spent. **Change to train B if** firm contract prices exceed it.

- **Time in the strip.** Skagit gives three to four weeks for its smaller barrier. Scaled by length, ours takes about four to five weeks; scaled by trench area, it could take just over six. **Change to train B if** Skagit will not commit in writing to six weeks.

- **Size of the source.** No clean boring lies beyond SB-4 to the north and east, or SB-18 to the south-east. Heating would no longer reach 80 percent if more than about 16 percent of the mass lay outside the treated volume. **Reconsider the source treatment if** new borings show that.

- **Storm drain.** The 12-inch drain crosses the barrier and lies below the water table for about a quarter of the year, so water could follow its bedding through the line. The crossing needs a tight collar. We should sample the drain in winter 2026–27.

- **Heat near the washer line.** Soil within about 5 ft of the room may reach 60 to 80 °C. Machine 1 stands about 5 ft from the east wall. The structural design should check the footings and floor for movement.

#### 9. Assumptions

- Reaction rates on iron halve for every 10 °C of cooling.

- Outside the room, each boring represents soil up to 12 ft away.

- Skagit’s \$135,000 to restore the iron face in year 12 is scaled to the larger trench face.

- The pilot extraction and sparge wells and vapor points are still in the room and must be sealed.

- The price includes items the vendors left out, such as asphalt, potholing, air sampling and confirmation borings. I set their quantities.

- Pump and treat uses three wells at 1.5 times the natural flow. No equipment is replaced in 20 years, which favors it.

The attached workbook holds the calculations. Its Memo_Trace sheet links the main figures above to their sources.
