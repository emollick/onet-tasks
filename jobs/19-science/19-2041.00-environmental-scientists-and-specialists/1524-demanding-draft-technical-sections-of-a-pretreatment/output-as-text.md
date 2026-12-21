# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AOC-2026-02\_Calculations.xlsx

[Open the file](output/AOC-2026-02_Calculations.xlsx) · Excel workbook, 60 KB

**Sheet: README**

| AOC-2026-02, Keowee Surface Technologies: calculations behind the technical sections |   |
|---|---|
| Start here | Sheet Trace lists every number in the order, its live formula and the source document. Click the Workbook column to see which sheet and cell it comes from. |
| Colours | Blue text is typed from a record or the CFR. Black is a formula. Yellow cells carry results used in the order or the memo. |
| Sheet | What it does |
| Trace | Order number by number, with a live match check. |
| Inputs | Constants, federal and local limits, wastestreams and other cadmium sources. |
| MH1\_raw | 2025 sampling results, unchanged. |
| Daily\_Cd | One cadmium value a day, with pounds per day and the performance set. |
| Monthly | Monthly averages, exceedance counts and the significant noncompliance screen. |
| CWF | Federal limits adjusted to MH-1, and what happens if a classification is challenged. |
| Headworks | Cadmium capacity of Wolf Creek: 2019 evaluation against the plant as it runs now. |
| Interim\_Cd | Interim limits, the chance of missing them, and the term sheet figure tested. |
| Cyanide | SP-2 results against 40 CFR 433.17. |
| Precipitant | How much unreacted MetBind 40 would reach the plant. |
| Alternatives | Vendor guarantees against the Final Limits. |
| Schedule | Each Table 1 date against durations, shutdown windows and the 365-day cap. |
| Assumptions | 1. Effective Date is March 2, 2026. |
|   | 2. Building 4 (Line 7) is a new source under 40 CFR 403.3(m). CWF row 40 shows the result if it is not. |
|   | 3. Biosolids tonnage and removal in 2026 stay at 2025 means. Headworks rows 45 to 48 test this. |
|   | 4. The MAHL test is run on a monthly average: the biosolids criterion and the other users' allocations are both monthly averages. |
|   | 5. The Sep 16, 2025 sample is left out of performance data because the clarifier rake had failed. Sep 23 is kept: the rake was back on Sep 18. |
|   | 6. The cyanide fix should also lower cadmium. No credit is taken because no figure is in the record. |
|   | 7. Federal figures (40 CFR 403 and 433) are not in the inputs folder and should be cite-checked against the current CFR. |

**Sheet: Trace**

| Every number in the order, traced to its source |   |   |   |   |   |
|---|---|---|---|---|---|
| "Order" is the figure typed in the Word document. "Workbook" is live. The check column compares them. |   |   |   |   |   |
| Order ¶ / table | What it is | Order | Workbook | Check | Where it comes from |
| ¶16, Table 5 | Cd Final Limit, daily max (mg/L) | 0.3 | 0.3 | OK | Local limit, Rules 5.06; lower than the adjusted federal limit |
| ¶16, Table 5 | Cd Final Limit, monthly avg (mg/L) | 0.157 | 0.157 | OK | 433.15 and 433.17 combined at design flow |
| ¶16 | Cd adjusted federal daily max, current flow | 0.315 | 0.315 | OK | CWF |
| ¶16 | Cd adjusted federal monthly avg, current flow | 0.128 | 0.128 | OK | CWF |
| ¶16 | Cd adjusted federal daily max, design flow | 0.387 | 0.387 | OK | CWF |
| ¶15 | Regulated process flow now (gpd) | 76000 | 76000 | OK | IR-2025-118 pp. 1-2 |
| ¶15 | Dilution flow now (gpd) | 28000 | 28000 | OK | IR-2025-118 pp. 1-2 |
| ¶15 | Flow at MH-1 now (gpd) | 104000 | 104000 | OK | IR-2025-118 p. 2 |
| ¶16 | Flow at MH-1, design (gpd) | 68000 | 68000 | OK | Arbogast p. 1 |
| ¶17 | 2025 daily values for cadmium | 55 | 55 | OK | 07 Monitoring, splits averaged |
| ¶17 | Daily values over 0.30 mg/L | 34 | 34 | OK | 07 Monitoring |
| ¶17 | Months over 0.26 mg/L | 8 | 8 | OK | 07 Monitoring |
| ¶18 | Daily values in three-shift period | 26 | 26 | OK | Daily\_Cd column G |
| ¶18 | Average concentration, three shifts (mg/L) | 0.637 | 0.637 | OK | Daily\_Cd |
| ¶18 | Average load, three shifts (lb/d) | 0.564 | 0.564 | OK | Daily\_Cd |
| ¶21 | Cyanide at SP-2, Nov 5 (mg/L) | 2.75 | 2.75 | OK | IR-2025-118 p. 2 |
| ¶21 | Cyanide at SP-2, Nov 6 (mg/L) | 2.95 | 2.95 | OK | IR-2025-118 p. 2 |
| ¶21, Table 4 | Cyanide limit, daily max at SP-2 | 1.2 | 1.2 | OK | 40 CFR 433.17(a), 433.12(c) |
| ¶21, Table 4 | Cyanide limit, monthly avg at SP-2 | 0.65 | 0.65 | OK | Same |
| ¶24 | Biosolids now (dry tons/d) | 15 | 15 | OK | 10 Monthly, column G |
| ¶24 | Cadmium removal now (fraction) | 0.7 | 0.7 | OK | 10 Monthly, biosolids against influent |
| ¶25 | MAHL, current plant (lb/d) | 1.671 | 1.671 | OK | Headworks |
| ¶25 | 90 percent of MAHL (lb/d) | 1.504 | 1.504 | OK | Rules 5.15(c) |
| ¶25 | Other sources, permitted (lb/d) | 1.05 | 1.05 | OK | 09 Headworks, Cd allocations |
| ¶25 | Room for KST at 90 percent (lb/d) | 0.454 | 0.454 | OK | Headworks |
| ¶25 | Room with reserve released (lb/d) | 0.621 | 0.621 | OK | Headworks |
| ¶26 | Expected load with rinses hauled (lb/d) | 0.339 | 0.339 | OK | Interim\_Cd |
| ¶26 | 99th percentile day now (lb/d) | 0.976 | 0.976 | OK | Interim\_Cd |
| ¶26 | 99th percentile day with rinses hauled (lb/d) | 0.586 | 0.586 | OK | Interim\_Cd |
| Table 2 | Interim monthly avg, March 2026 (lb/d) | 0.62 | 0.62 | OK | Interim\_Cd |
| Table 2 | Interim monthly avg, April 2026 on (lb/d) | 0.45 | 0.45 | OK | Interim\_Cd |
| Table 2 | Interim daily max, March 2026 (lb/d) | 0.98 | 0.98 | OK | Interim\_Cd |
| Table 2 | Interim daily max, April 2026 on (lb/d) | 0.59 | 0.59 | OK | Interim\_Cd |
| ¶27 | Unreacted precipitant, low (lb/d) | 10 | 10 | OK | Arbogast p. 3 |
| ¶27 | Unreacted precipitant, high (lb/d) | 26 | 26 | OK | Arbogast p. 3 |
| Table 3, col. A | Chromium daily max, current flow (mg/L) | 2.02 | 2.02 | OK | Lower of adjusted federal and local limit |
| Table 3, col. A | Chromium monthly avg, current flow (mg/L) | 1.25 | 1.25 | OK | Adjusted federal limit |
| Table 3, col. B; Table 5 | Chromium daily max, design flow (mg/L) | 2.44 | 2.44 | OK | Lower of adjusted federal and local limit |
| Table 3, col. B; Table 5 | Chromium monthly avg, design flow (mg/L) | 1.51 | 1.51 | OK | Adjusted federal limit |
| Table 3, col. A | Copper daily max, current flow (mg/L) | 2.47 | 2.47 | OK | Lower of adjusted federal and local limit |
| Table 3, col. A | Copper monthly avg, current flow (mg/L) | 1.51 | 1.51 | OK | Adjusted federal limit |
| Table 3, col. B; Table 5 | Copper daily max, design flow (mg/L) | 2.5 | 2.5 | OK | Lower of adjusted federal and local limit |
| Table 3, col. B; Table 5 | Copper monthly avg, design flow (mg/L) | 1.83 | 1.83 | OK | Adjusted federal limit |
| Table 3, col. A | Lead daily max, current flow (mg/L) | 0.5 | 0.5 | OK | Lower of adjusted federal and local limit |
| Table 3, col. A | Lead monthly avg, current flow (mg/L) | 0.314 | 0.314 | OK | Adjusted federal limit |
| Table 3, col. B; Table 5 | Lead daily max, design flow (mg/L) | 0.5 | 0.5 | OK | Lower of adjusted federal and local limit |
| Table 3, col. B; Table 5 | Lead monthly avg, design flow (mg/L) | 0.379 | 0.379 | OK | Adjusted federal limit |
| Table 3, col. A | Nickel daily max, current flow (mg/L) | 2.6 | 2.6 | OK | Lower of adjusted federal and local limit |
| Table 3, col. A | Nickel monthly avg, current flow (mg/L) | 1.74 | 1.74 | OK | Adjusted federal limit |
| Table 3, col. B; Table 5 | Nickel daily max, design flow (mg/L) | 2.6 | 2.6 | OK | Lower of adjusted federal and local limit |
| Table 3, col. B; Table 5 | Nickel monthly avg, design flow (mg/L) | 2.1 | 2.1 | OK | Adjusted federal limit |
| Table 3, col. A | Silver daily max, current flow (mg/L) | 0.314 | 0.314 | OK | Lower of adjusted federal and local limit |
| Table 3, col. A | Silver monthly avg, current flow (mg/L) | 0.175 | 0.175 | OK | Adjusted federal limit |
| Table 3, col. B; Table 5 | Silver daily max, design flow (mg/L) | 0.379 | 0.379 | OK | Lower of adjusted federal and local limit |
| Table 3, col. B; Table 5 | Silver monthly avg, design flow (mg/L) | 0.212 | 0.212 | OK | Adjusted federal limit |
| Table 3, col. A | Zinc daily max, current flow (mg/L) | 1.91 | 1.91 | OK | Lower of adjusted federal and local limit |
| Table 3, col. A | Zinc monthly avg, current flow (mg/L) | 1.08 | 1.08 | OK | Adjusted federal limit |

… (6 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed from the record or the CFR. Every other sheet points here. Change a blue cell and the whole workbook moves. |   |   |   |   |   |
| A. Conversion, flow and plant constants |   |   |   |   |   |
| Item | Value | Unit |   |   | Source |
| Conversion, MGD x mg/L to lb/d | 8.34 | lb/gal |   |   | 09 Headworks evaluation, Basis B9 |
| Effective Date | 2026-03-02 | date |   |   | Term sheet item 2; Ray memo Jan 12, 2026 |
| Longest schedule without Board resolution | 365 | days |   |   | Rules 5.15(b) |
| Reserve held back from MAHL | 0.1 | fraction |   |   | Rules 5.15(c) |
| Longest single release of the reserve | 60 | days |   |   | Rules 5.15(c) |
| Cadmium biosolids criterion (Table 3, 40 CFR 503.13) | 39 | mg/kg |   |   | 09 Headworks, MAHL C4; monthly average, dry weight (Basis C7) |
| Cadmium effluent criterion | 3.1 | ug/L |   |   | 09 Headworks, MAHL D4 |
| Activated sludge inhibition threshold | 1 | mg/L |   |   | 09 Headworks, MAHL E4 |
| Biosolids to disposal, 2019 evaluation | 22.4 | dry tons/d |   |   | 09 Headworks, Basis B6 |
| Cadmium plant removal, 2019 evaluation | 0.68 | fraction |   |   | 09 Headworks, MAHL B4 |
| Average influent flow, 2019 evaluation | 38.2 | MGD |   |   | 09 Headworks, Basis B5 |
| Term sheet interim cadmium limit | 1.2 | mg/L daily max |   |   | Term sheet item 5 |
| IM-1 (haul drag-out and first rinse): cadmium mass cut at MH-1 | 0.4 | fraction |   |   | 08 Arbogast p. 3, section 6 (range 35 to 45 percent, three-day trial) |
| IM-1 low end of range | 0.35 | fraction |   |   | 08 Arbogast p. 3 |
| IM-1 time to start | 30 | days |   |   | 08 Arbogast p. 3 |
| Upset sample left out of performance data | 2025-09-16 | date |   |   | 07 Monitoring, row 43 note: clarifier rake failed 9/15 22:40, back 9/18 |
| Start of representative operation (Line 7, three shifts, seven days) | 2025-07-14 | date |   |   | 07 Monitoring, Daily flow C196; IR-2025-118 p. 1 |
| B. Federal and local limits (mg/L, total) |   |   |   |   |   |
| Parameter | 433.15 daily max | 433.15 monthly avg | 433.17 daily max | 433.17 monthly avg | Source |
| Cadmium | 0.69 | 0.26 | 0.11 | 0.07 | 40 CFR 433.15(a) and 433.17(a). Only cadmium differs between the two. Not in the inputs folder; check against the current CFR. |
| Chromium | 2.77 | 1.71 | 2.77 | 1.71 | 40 CFR 433.15(a), 433.17(a) |
| Copper | 3.38 | 2.07 | 3.38 | 2.07 | 40 CFR 433.15(a), 433.17(a) |
| Lead | 0.69 | 0.43 | 0.69 | 0.43 | 40 CFR 433.15(a), 433.17(a) |
| Nickel | 3.98 | 2.38 | 3.98 | 2.38 | 40 CFR 433.15(a), 433.17(a) |
| Silver | 0.43 | 0.24 | 0.43 | 0.24 | 40 CFR 433.15(a), 433.17(a) |
| Zinc | 2.61 | 1.48 | 2.61 | 1.48 | 40 CFR 433.15(a), 433.17(a) |
| Cyanide, total | 1.2 | 0.65 | 1.2 | 0.65 | 40 CFR 433.15(a), 433.17(a) |
| Total toxic organics | 2.13 |   | 2.13 |   | 40 CFR 433.15(a), 433.17(a) |
| Parameter | Local limit, daily max | Permit daily max | Permit monthly avg |   | Source |
| Cadmium | 0.3 | 0.3 | 0.26 |   | Rules 5.06; Permit WC-0417 Part I (p. 1) |
| Chromium | 3 | 2.77 | 1.71 |   | Rules 5.06; Permit WC-0417 Part I (p. 1) |
| Copper | 2.5 | 2.5 | 2.07 |   | Rules 5.06; Permit WC-0417 Part I (p. 1) |
| Lead | 0.5 | 0.5 | 0.43 |   | Rules 5.06; Permit WC-0417 Part I (p. 1) |
| Nickel | 2.6 | 2.6 | 2.38 |   | Rules 5.06; Permit WC-0417 Part I (p. 1) |
| Silver | 1 | 0.43 | 0.24 |   | Rules 5.06; Permit WC-0417 Part I (p. 1) |
| Zinc | 4.2 | 2.61 | 1.48 |   | Rules 5.06; Permit WC-0417 Part I (p. 1) |
| Cyanide, total | 0.8 | 0.8 | 0.65 |   | Rules 5.06; Permit WC-0417 Part I (p. 1) |
| Total toxic organics |   | 2.13 |   |   | Rules 5.06; Permit WC-0417 Part I (p. 1) |
| C. Wastestreams |   |   |   |   |   |
| Stream | Current (gpd) | Design (gpd) | Class used here | Building | Why this class |
| S-1 Lines 1 to 4 plating and anodize | 34500 | 27000 | PSES | 1 | Electroplating and anodizing; Building 1 existing source |
| S-2 Heat treat quench and wash | 4800 | 4500 | PSES | 1 | Heat treating is a listed metal finishing operation, 40 CFR 433.10(a) |
| S-3 Penetrant inspection wash | 2700 | 2500 | PSES | 1 | Testing is a listed metal finishing operation, 40 CFR 433.10(a) |
| S-4 Line 7 cadmium cyanide rinses | 11000 | 8000 | PSNS | 4 | Electroplating; Building 4 new source |
| S-5 Line 7 zinc-nickel, chromate, cleaner, acid | 23000 | 18000 | PSNS | 4 | Electroplating and coating; Building 4 new source |
| S-6 Non-contact cooling | 16000 | 0 | DILUTE | - | Named dilution stream, 40 CFR 403.6(e) |
| S-7 Demineralizer regeneration and backwash | 7500 | 6000 | DILUTE | - | Named dilution stream, 40 CFR 403.6(e). Arbogast called it unregulated process. |
| S-8 Boiler blowdown | 2500 | 2000 | DILUTE | - | Named dilution stream, 40 CFR 403.6(e) |
| S-9 Building 4 sanitary | 2000 | 0 | DILUTE | 4 | Sanitary, 40 CFR 403.6(e). Joins after treatment; no cadmium credit either way. |
| Total at MH-1 | 104000 | 68000 |   |   | Flows: IR-2025-118 pp. 1-2 and Arbogast p. 1, section 2 (30-day averages, Sep 29 to Oct 28, 2025) |
| D. Other cadmium sources to Wolf Creek |   |   |   |   |   |
| Source | Permitted (lb/d, monthly avg) | 2025 actual (lb/d) |   |   | Source |
| Uncontrolled (domestic, commercial, I&amp;I) | 0.62 | 0.62 |   |   | 09 Headworks, Cd allocations (updated October 2025) |
| Edgemont Casting &amp; Alloy | 0.11 | 0.08 |   |   | 09 Headworks, Cd allocations (updated October 2025) |
| Huffman Battery Core Co. | 0.07 | 0.05 |   |   | 09 Headworks, Cd allocations (updated October 2025) |
| Linden Radiator &amp; Heat Transfer | 0.05 | 0.03 |   |   | 09 Headworks, Cd allocations (updated October 2025) |

… (4 more rows in the original file)

**Sheet: MH1\_raw**

| MH-1 results, calendar 2025, as exported |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied unchanged from 07\_KST\_MH-1\_monitoring\_2025.xlsx, sheet "MH-1 results" (L. Harper, Jan 8, 2026). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample ID | Date | Collected by | Sample type | Flow on sample day (gpd) | Cd | Cr | Cu | Pb | Ni | Ag | Zn | CN (T) | pH (s.u.) | Database note |
| K25-001 | 2025-01-07 | KST | 24-hr flow comp. (all parameters) | 81000 | 0.215 | 0.71 | 0.39 | &lt;0.05 | 0.7 | &lt;0.02 | 0.46 | 0.14 | 8.9 |   |
| K25-002 | 2025-01-14 | KST | 24-hr flow comp. (all parameters) | 95500 | 0.208 | 0.5 | 0.3 | &lt;0.05 | 0.69 | &lt;0.02 | 0.46 | 0.12 | 8.3 |   |
| K25-003 | 2025-01-21 | KST | 24-hr flow comp. (all parameters) | 93800 | 0.211 | 0.41 | 0.31 | &lt;0.05 | 0.66 | &lt;0.02 | 0.65 | 0.18 | 9.3 |   |
| K25-004 | 2025-01-28 | KST | 24-hr flow comp. (all parameters) | 92700 | 0.244 | 0.43 | 0.64 | &lt;0.05 | 0.85 | &lt;0.02 | 0.57 | 0.14 | 8.2 | Cooler temp 7 C on receipt; lab flagged, result accepted |
| K25-005 | 2025-02-04 | KST | 24-hr flow comp. (all parameters) | 92500 | 0.3 | 0.78 | 0.47 | &lt;0.05 | 0.82 | &lt;0.02 | 0.47 | 0.09 | 8.7 |   |
| K25-006 | 2025-02-11 | KST | 24-hr flow comp. (all parameters) | 92300 | 0.172 | 0.42 | 0.39 | &lt;0.05 | 0.73 | &lt;0.02 | 0.49 | 0.13 | 8.3 |   |
| K25-007 | 2025-02-18 | KST | 24-hr flow comp. (all parameters) | 94200 | 0.164 | 0.61 | 0.3 | &lt;0.05 | 0.72 | &lt;0.02 | 0.58 | 0.14 | 8.4 |   |
| WC-IP-25-0112 | 2025-02-19 | MVRSD | 24-hr flow comp.; CN and pH by grab | 88300 | 0.189 | 0.33 | 0.35 | &lt;0.05 | 0.72 | &lt;0.02 | 0.48 | 0.17 | 8.7 |   |
| K25-008 | 2025-02-25 | KST | 24-hr flow comp. (all parameters) | 91100 | 0.197 | 0.48 | 0.33 | &lt;0.05 | 0.79 | &lt;0.02 | 0.52 | 0.15 | 8.8 |   |
| K25-009 | 2025-03-04 | KST | 24-hr flow comp. (all parameters) | 92300 | 0.121 | 0.7 | 0.42 | &lt;0.05 | 0.7 | &lt;0.02 | 0.51 | 0.11 | 8.4 |   |
| K25-010 | 2025-03-11 | KST | 24-hr flow comp. (all parameters) | 94900 | 0.14 | 0.39 | 0.43 | &lt;0.05 | 0.73 | &lt;0.02 | 0.57 | 0.13 | 9.1 |   |
| K25-011 | 2025-03-18 | KST | 24-hr flow comp. (all parameters) | 90300 | 0.13 | 0.74 | 0.34 | &lt;0.05 | 0.92 | &lt;0.02 | 0.64 | 0.15 | 8.7 |   |
| K25-012 | 2025-03-25 | KST | 24-hr flow comp. (all parameters) | 88200 | 0.186 | 0.44 | 0.29 | &lt;0.05 | 0.74 | &lt;0.02 | 0.48 | 0.16 | 8.7 |   |
| K25-013 | 2025-04-01 | KST | 24-hr flow comp. (all parameters) | 88100 | 0.153 | 0.48 | 0.21 | &lt;0.05 | 0.7 | &lt;0.02 | 0.38 | 0.16 | 8.9 |   |
| K25-014 | 2025-04-08 | KST | 24-hr flow comp. (all parameters) | 91200 | 0.166 | 0.51 | 0.41 | &lt;0.05 | 0.68 | &lt;0.02 | 0.71 | 0.1 | 8.6 |   |
| K25-015 | 2025-04-15 | KST | 24-hr flow comp. (all parameters) | 87200 | 0.205 | 0.42 | 0.31 | &lt;0.05 | 0.9 | &lt;0.02 | 0.55 | 0.16 | 8.5 |   |
| K25-016 | 2025-04-22 | KST | 24-hr flow comp. (all parameters) | 95300 | 0.1 | 0.5 | 0.39 | &lt;0.05 | 0.85 | &lt;0.02 | 0.79 | 0.1 | 8.7 |   |
| WC-IP-25-0149 | 2025-04-23 | MVRSD | 24-hr flow comp.; CN and pH by grab | 95700 | 0.26 | 0.42 | 0.33 | &lt;0.05 | 0.86 | &lt;0.02 | 0.34 | 0.17 | 8.6 |   |
| K25-017 | 2025-04-29 | KST | 24-hr flow comp. (all parameters) | 88300 | 0.248 | 0.47 | 0.37 | &lt;0.05 | 0.86 | &lt;0.02 | 0.56 | 0.16 | 9.2 |   |
| K25-018 | 2025-05-06 | KST | 24-hr flow comp. (all parameters) | 98600 | 0.282 | 0.67 | 0.32 | &lt;0.05 | 0.86 | &lt;0.02 | 0.55 | 0.16 | 9 |   |
| K25-019 | 2025-05-13 | KST | 24-hr flow comp. (all parameters) | 96400 | 0.311 | 0.53 | 0.44 | &lt;0.05 | 0.8 | &lt;0.02 | 0.42 | 0.22 | 8.9 |   |
| K25-020 | 2025-05-20 | KST | 24-hr flow comp. (all parameters) | 100800 | 0.534 | 0.46 | 0.5 | &lt;0.05 | 0.94 | &lt;0.02 | 0.61 | 0.14 | 8.8 |   |
| K25-021 | 2025-05-27 | KST | 24-hr flow comp. (all parameters) | 99100 | 0.353 | 0.48 | 0.68 | &lt;0.05 | 0.81 | &lt;0.02 | 0.71 | 0.16 | 8.8 |   |
| K25-022 | 2025-06-03 | KST | 24-hr flow comp. (all parameters) | 106900 | 0.493 | 0.67 | 0.44 | &lt;0.05 | 1.08 | &lt;0.02 | 0.95 | 0.22 | 8.9 |   |
| K25-023 | 2025-06-10 | KST | 24-hr flow comp. (all parameters) | 100100 | 0.318 | 0.9 | 0.68 | &lt;0.05 | 0.96 | &lt;0.02 | 0.59 | 0.29 | 9 |   |
| K25-024 | 2025-06-17 | KST | 24-hr flow comp. (all parameters) | 95900 | 0.604 | 0.6 | 0.5 | &lt;0.05 | 1.33 | &lt;0.02 | 1.04 | 0.17 | 8.6 |   |
| WC-IP-25-0186 | 2025-06-18 | MVRSD | 24-hr flow comp.; CN and pH by grab | 100200 | 0.366 | 0.45 | 0.67 | &lt;0.05 | 0.8 | &lt;0.02 | 0.52 | 0.23 | 8.5 |   |
| K25-025 | 2025-06-24 | KST | 24-hr flow comp. (all parameters) | 90500 | 0.57 | 0.58 | 0.58 | &lt;0.05 | 0.91 | &lt;0.02 | 0.55 | 0.19 | 8.5 |   |
| K25-026 | 2025-07-15 | KST | 24-hr flow comp. (all parameters) | 100300 | 0.888 | 0.67 | 0.29 | &lt;0.05 | 1.14 | &lt;0.02 | 0.96 | 0.3 | 8.8 |   |
| K25-027 | 2025-07-22 | KST | 24-hr flow comp. (all parameters) | 111700 | 0.634 | 0.52 | 0.53 | &lt;0.05 | 1.21 | &lt;0.02 | 0.52 | 0.15 | 8.7 |   |
| K25-028 | 2025-07-29 | KST | 24-hr flow comp. (all parameters) | 106900 | 0.684 | 0.56 | 0.53 | &lt;0.05 | 1.03 | &lt;0.02 | 0.74 | 0.22 | 8.5 |   |
| K25-029 | 2025-08-05 | KST | 24-hr flow comp. (all parameters) | 107400 | 0.664 | 0.47 | 0.43 | &lt;0.05 | 0.9 | &lt;0.02 | 0.82 | 0.21 | 8.7 |   |
| K25-030 | 2025-08-12 | KST | 24-hr flow comp. (all parameters) | 100600 | 0.65 | 0.68 | 0.5 | &lt;0.05 | 0.92 | &lt;0.02 | 0.77 | 0.2 | 9.1 | Split with MVRSD |
| WC-IP-25-0223 | 2025-08-12 | MVRSD | 24-hr flow comp.; CN and pH by grab | 100600 | 0.689 | 0.76 | 0.52 | &lt;0.05 | 0.91 | &lt;0.02 | 0.77 | 0.28 | 8.4 | Split of K25 sample same date |
| K25-031 | 2025-08-19 | KST | 24-hr flow comp. (all parameters) | 111700 | 0.401 | 0.62 | 0.41 | &lt;0.05 | 1.55 | &lt;0.02 | 0.73 | 0.17 | 8.6 |   |
| K25-032 | 2025-08-26 | KST | 24-hr flow comp. (all parameters) | 109200 | 0.483 | 0.42 | 0.38 | &lt;0.05 | 1.03 | &lt;0.02 | 0.93 | 0.15 | 8.8 |   |
| K25-033 | 2025-09-02 | KST | 24-hr flow comp. (all parameters) | 109900 | 0.441 | 0.65 | 0.43 | &lt;0.05 | 1.02 | &lt;0.02 | 0.79 | 0.25 | 8.8 |   |
| K25-034 | 2025-09-09 | KST | 24-hr flow comp. (all parameters) | 109300 | 0.938 | 0.87 | 0.35 | &lt;0.05 | 1 | &lt;0.02 | 1.05 | 0.22 | 8.9 |   |
| K25-035 | 2025-09-16 | KST | 24-hr flow comp. (all parameters) | 108000 | 2.91 | 0.85 | 0.5 | &lt;0.05 | 1.22 | &lt;0.02 | 1.07 | 0.15 | 8.6 | Clarifier rake drive failed 9/15 22:40, solids carryover to MH-1. Rake back in service 9/18. Upset notice rec'd 9/16, written report 9/19. |
| K25-036 | 2025-09-23 | KST | 24-hr flow comp. (all parameters) | 102100 | 1.11 | 0.76 | 0.65 | &lt;0.05 | 1.06 | &lt;0.02 | 0.58 | 0.24 | 9.1 |   |
| WC-IP-25-0260 | 2025-09-24 | MVRSD | 24-hr flow comp.; CN and pH by grab | 104400 | 0.435 | 0.72 | 0.56 | &lt;0.05 | 0.88 | &lt;0.02 | 0.87 | 0.29 | 8.7 |   |
| K25-037 | 2025-09-30 | KST | 24-hr flow comp. (all parameters) | 99500 | 0.345 | 0.63 | 0.67 | &lt;0.05 | 1.09 | &lt;0.02 | 0.67 | 0.18 | 9.1 |   |
| K25-038 | 2025-10-07 | KST | 24-hr flow comp. (all parameters) | 109600 | 0.298 | 0.62 | 0.59 | &lt;0.05 | 0.97 | &lt;0.02 | 0.53 | 0.22 | 8.2 |   |
| K25-039 | 2025-10-14 | KST | 24-hr flow comp. (all parameters) | 104100 | 0.593 | 1.09 | 0.59 | &lt;0.05 | 0.86 | &lt;0.02 | 0.67 | 0.21 | 8.8 |   |
| K25-040 | 2025-10-21 | KST | 24-hr flow comp. (all parameters) | 113700 | 0.558 | 0.9 | 0.49 | &lt;0.05 | 1.19 | &lt;0.02 | 0.69 | 0.18 | 8.6 |   |
| WC-IP-25-0297 | 2025-10-22 | MVRSD | 24-hr flow comp.; CN and pH by grab | 100700 | 0.519 | 0.49 | 0.47 | &lt;0.05 | 1.05 | &lt;0.02 | 0.96 | 0.28 | 8.8 |   |
| K25-041 | 2025-10-28 | KST | 24-hr flow comp. (all parameters) | 104300 | 0.779 | 0.74 | 0.38 | &lt;0.05 | 1.3 | &lt;0.02 | 0.6 | 0.14 | 8.5 |   |
| K25-042 | 2025-11-04 | KST | 24-hr flow comp. (all parameters) | 111400 | 0.887 | 0.77 | 0.71 | &lt;0.05 | 1.14 | &lt;0.02 | 0.55 | 0.18 | 8.5 |   |
| WC-IP-25-0334 | 2025-11-05 | MVRSD | 24-hr flow comp.; CN and pH by grab | 113400 | 0.584 | 0.47 | 0.52 | &lt;0.05 | 0.97 | &lt;0.02 | 0.61 | 0.35 | 9 | Collected during 11/4-11/6 inspection |
| WC-IP-25-0371 | 2025-11-06 | MVRSD | 24-hr flow comp.; CN and pH by grab | 101500 | 0.475 | 0.63 | 0.5 | &lt;0.05 | 0.82 | &lt;0.02 | 0.85 | 0.31 | 8.9 | Collected during 11/4-11/6 inspection |
| K25-043 | 2025-11-11 | KST | 24-hr flow comp. (all parameters) | 99300 | 0.754 | 0.52 | 0.63 | &lt;0.05 | 1.08 | &lt;0.02 | 0.71 | 0.21 | 8.6 |   |
| K25-044 | 2025-11-18 | KST | 24-hr flow comp. (all parameters) | 108300 | 0.381 | 0.71 | 0.44 | &lt;0.05 | 1.21 | &lt;0.02 | 0.64 | 0.21 | 8.7 |   |
| K25-045 | 2025-11-25 | KST | 24-hr flow comp. (all parameters) | 104700 | 1.13 | 0.55 | 0.57 | &lt;0.05 | 1.24 | &lt;0.02 | 0.67 | 0.17 | 8.6 |   |
| K25-046 | 2025-12-02 | KST | 24-hr flow comp. (all parameters) | 113600 | 0.743 | 0.68 | 0.54 | &lt;0.05 | 1.07 | &lt;0.02 | 0.9 | 0.14 | 8.6 |   |
| K25-047 | 2025-12-09 | KST | 24-hr flow comp. (all parameters) | 102700 | 0.681 | 0.89 | 0.53 | &lt;0.05 | 0.91 | &lt;0.02 | 1.11 | 0.11 | 8.8 |   |
| K25-048 | 2025-12-16 | KST | 24-hr flow comp. (all parameters) | 104500 | 0.499 | 0.57 | 0.49 | &lt;0.05 | 1.19 | &lt;0.02 | 0.58 | 0.14 | 8.3 |   |

**Sheet: Daily\_Cd**

| Cadmium daily values and loads, 2025 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One value per day (Rules 5.02). Same-day KST and District splits are averaged (Aug 12). Load = flow x concentration x 8.34. |   |   |   |   |   |   |   |   |
| Date | Samples | Flow (gpd) | Cd (mg/L) | Cd (lb/d) | Over 0.30 mg/L? | Used for performance: lb/d | ln(lb/d) | mg/L |
| 2025-01-07 | 1 | 81000 | 0.215 | 0.1452 | 0 |   |   |   |
| 2025-01-14 | 1 | 95500 | 0.208 | 0.1657 | 0 |   |   |   |
| 2025-01-21 | 1 | 93800 | 0.211 | 0.1651 | 0 |   |   |   |
| 2025-01-28 | 1 | 92700 | 0.244 | 0.1886 | 0 |   |   |   |
| 2025-02-04 | 1 | 92500 | 0.3 | 0.2314 | 0 |   |   |   |
| 2025-02-11 | 1 | 92300 | 0.172 | 0.1324 | 0 |   |   |   |
| 2025-02-18 | 1 | 94200 | 0.164 | 0.1288 | 0 |   |   |   |
| 2025-02-19 | 1 | 88300 | 0.189 | 0.1392 | 0 |   |   |   |
| 2025-02-25 | 1 | 91100 | 0.197 | 0.1497 | 0 |   |   |   |
| 2025-03-04 | 1 | 92300 | 0.121 | 0.0931 | 0 |   |   |   |
| 2025-03-11 | 1 | 94900 | 0.14 | 0.1108 | 0 |   |   |   |
| 2025-03-18 | 1 | 90300 | 0.13 | 0.0979 | 0 |   |   |   |
| 2025-03-25 | 1 | 88200 | 0.186 | 0.1368 | 0 |   |   |   |
| 2025-04-01 | 1 | 88100 | 0.153 | 0.1124 | 0 |   |   |   |
| 2025-04-08 | 1 | 91200 | 0.166 | 0.1263 | 0 |   |   |   |
| 2025-04-15 | 1 | 87200 | 0.205 | 0.1491 | 0 |   |   |   |
| 2025-04-22 | 1 | 95300 | 0.1 | 0.0795 | 0 |   |   |   |
| 2025-04-23 | 1 | 95700 | 0.26 | 0.2075 | 0 |   |   |   |
| 2025-04-29 | 1 | 88300 | 0.248 | 0.1826 | 0 |   |   |   |
| 2025-05-06 | 1 | 98600 | 0.282 | 0.2319 | 0 |   |   |   |
| 2025-05-13 | 1 | 96400 | 0.311 | 0.25 | 1 |   |   |   |
| 2025-05-20 | 1 | 100800 | 0.534 | 0.4489 | 1 |   |   |   |
| 2025-05-27 | 1 | 99100 | 0.353 | 0.2918 | 1 |   |   |   |
| 2025-06-03 | 1 | 106900 | 0.493 | 0.4395 | 1 |   |   |   |
| 2025-06-10 | 1 | 100100 | 0.318 | 0.2655 | 1 |   |   |   |
| 2025-06-17 | 1 | 95900 | 0.604 | 0.4831 | 1 |   |   |   |
| 2025-06-18 | 1 | 100200 | 0.366 | 0.3059 | 1 |   |   |   |
| 2025-06-24 | 1 | 90500 | 0.57 | 0.4302 | 1 |   |   |   |
| 2025-07-15 | 1 | 100300 | 0.888 | 0.7428 | 1 | 0.7428 | -0.2973 | 0.888 |
| 2025-07-22 | 1 | 111700 | 0.634 | 0.5906 | 1 | 0.5906 | -0.5266 | 0.634 |
| 2025-07-29 | 1 | 106900 | 0.684 | 0.6098 | 1 | 0.6098 | -0.4946 | 0.684 |
| 2025-08-05 | 1 | 107400 | 0.664 | 0.5948 | 1 | 0.5948 | -0.5196 | 0.664 |
| 2025-08-12 | 2 | 100600 | 0.6695 | 0.5617 | 1 | 0.5617 | -0.5768 | 0.6695 |
| 2025-08-19 | 1 | 111700 | 0.401 | 0.3736 | 1 | 0.3736 | -0.9847 | 0.401 |
| 2025-08-26 | 1 | 109200 | 0.483 | 0.4399 | 1 | 0.4399 | -0.8212 | 0.483 |
| 2025-09-02 | 1 | 109900 | 0.441 | 0.4042 | 1 | 0.4042 | -0.9058 | 0.441 |
| 2025-09-09 | 1 | 109300 | 0.938 | 0.855 | 1 | 0.855 | -0.1566 | 0.938 |
| 2025-09-16 | 1 | 108000 | 2.91 | 2.6211 | 1 |   |   |   |
| 2025-09-23 | 1 | 102100 | 1.11 | 0.9452 | 1 | 0.9452 | -0.0564 | 1.11 |
| 2025-09-24 | 1 | 104400 | 0.435 | 0.3788 | 1 | 0.3788 | -0.9709 | 0.435 |
| 2025-09-30 | 1 | 99500 | 0.345 | 0.2863 | 1 | 0.2863 | -1.2507 | 0.345 |
| 2025-10-07 | 1 | 109600 | 0.298 | 0.2724 | 0 | 0.2724 | -1.3005 | 0.298 |
| 2025-10-14 | 1 | 104100 | 0.593 | 0.5148 | 1 | 0.5148 | -0.6639 | 0.593 |
| 2025-10-21 | 1 | 113700 | 0.558 | 0.5291 | 1 | 0.5291 | -0.6365 | 0.558 |
| 2025-10-22 | 1 | 100700 | 0.519 | 0.4359 | 1 | 0.4359 | -0.8304 | 0.519 |
| 2025-10-28 | 1 | 104300 | 0.779 | 0.6776 | 1 | 0.6776 | -0.3892 | 0.779 |
| 2025-11-04 | 1 | 111400 | 0.887 | 0.8241 | 1 | 0.8241 | -0.1935 | 0.887 |
| 2025-11-05 | 1 | 113400 | 0.584 | 0.5523 | 1 | 0.5523 | -0.5936 | 0.584 |
| 2025-11-06 | 1 | 101500 | 0.475 | 0.4021 | 1 | 0.4021 | -0.9111 | 0.475 |
| 2025-11-11 | 1 | 99300 | 0.754 | 0.6244 | 1 | 0.6244 | -0.4709 | 0.754 |
| 2025-11-18 | 1 | 108300 | 0.381 | 0.3441 | 1 | 0.3441 | -1.0667 | 0.381 |
| 2025-11-25 | 1 | 104700 | 1.13 | 0.9867 | 1 | 0.9867 | -0.0134 | 1.13 |
| 2025-12-02 | 1 | 113600 | 0.743 | 0.7039 | 1 | 0.7039 | -0.3511 | 0.743 |
| 2025-12-09 | 1 | 102700 | 0.681 | 0.5833 | 1 | 0.5833 | -0.5391 | 0.681 |
| 2025-12-16 | 1 | 104500 | 0.499 | 0.4349 | 1 | 0.4349 | -0.8327 | 0.499 |

**Sheet: Monthly**

| Monthly averages against the Permit and the corrected standards |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Daily values averaged by calendar month. Other metals average every sample; Pb and Ag were never detected (&lt;0.05, &lt;0.02). |   |   |   |   |   |   |   |   |   |   |   |
| Month | Daily values | Cd avg (mg/L) | Cd avg (lb/d) | Days over 0.30 | Over Permit 0.26? | Over corrected monthly avg (current flow)? | Cr avg | Cu avg | Ni avg | Zn avg | Zn after cooling water leaves |
| 2025-01-01 | 4 | 0.2195 | 0.1662 | 0 | 0 | 1 | 0.5125 | 0.41 | 0.725 | 0.535 | 0.647 |
| 2025-02-01 | 5 | 0.2044 | 0.1563 | 0 | 0 | 1 | 0.524 | 0.368 | 0.756 | 0.508 | 0.6143 |
| 2025-03-01 | 4 | 0.1442 | 0.1097 | 0 | 0 | 1 | 0.5675 | 0.37 | 0.7725 | 0.55 | 0.6651 |
| 2025-04-01 | 6 | 0.1887 | 0.1429 | 0 | 0 | 1 | 0.4667 | 0.3367 | 0.8083 | 0.555 | 0.6712 |
| 2025-05-01 | 4 | 0.37 | 0.3057 | 3 | 1 | 1 | 0.535 | 0.485 | 0.8525 | 0.5725 | 0.6923 |
| 2025-06-01 | 5 | 0.4702 | 0.3848 | 5 | 1 | 1 | 0.64 | 0.574 | 1.016 | 0.73 | 0.8828 |
| 2025-07-01 | 3 | 0.7353 | 0.6478 | 3 | 1 | 1 | 0.5833 | 0.45 | 1.1267 | 0.74 | 0.8949 |
| 2025-08-01 | 4 | 0.5544 | 0.4925 | 4 | 1 | 1 | 0.59 | 0.448 | 1.062 | 0.804 | 0.9723 |
| 2025-09-01 | 6 | 1.0298 | 0.9151 | 6 | 1 | 1 | 0.7467 | 0.5267 | 1.045 | 0.8383 | 1.0138 |
| 2025-10-01 | 5 | 0.5494 | 0.486 | 4 | 1 | 1 | 0.768 | 0.504 | 1.074 | 0.69 | 0.8344 |
| 2025-11-01 | 6 | 0.7018 | 0.6223 | 6 | 1 | 1 | 0.6083 | 0.5617 | 1.0767 | 0.6717 | 0.8122 |
| 2025-12-01 | 3 | 0.641 | 0.574 | 3 | 1 | 1 | 0.7133 | 0.52 | 1.0567 | 0.8633 | 1.044 |
| Total | 55 |   |   | 34 | 8 | 12 | 0.768 | 0.574 | 1.1267 | 0.8633 | 1.044 |
| Columns H to L in the Total row show the highest month, for comparison with CWF columns H and I. Column L is a worst-case check that interim limits for other metals stay reachable once cooling water leaves. |   |   |   |   |   |   |   |   |   |   |   |
| Significant noncompliance screen, cadmium, July to December 2025 (40 CFR 403.8(f)(2)(viii)) |   |   |   |   |   |   |   |   |   |   |   |
| Test | Result | Trigger | Met? |   |   |   |   |   |   |   |   |
| Chronic | 0.963 | 0.66 | YES |   |   |   |   |   |   |   |   |
| TRC (1.2 x) | 0.9259 | 0.33 | YES |   |   |   |   |   |   |   |   |
| First day over 0.30 mg/L: |   | 2025-05-13 |   |   |   |   |   |   |   |   |   |

**Sheet: CWF**

| Combined wastestream formula, 40 CFR 403.6(e) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Limit at MH-1 = \[sum(Ci x Fi) / sum(Fi)\] x \[(FT - FD) / FT\]. Sum(Fi) is regulated flow; FD is dilution flow. There is no unregulated process flow at KST. |   |   |   |   |   |   |   |   |   |
| Flows by class (gpd) |   |   |   |   |   |   |   |   |   |
| Class | Current | Design | What it is |   |   |   |   |   |   |
| Regulated, 433.15 (existing) | 42000 | 34000 | S-1, S-2, S-3 |   |   |   |   |   |   |
| Regulated, 433.17 (new) | 34000 | 26000 | S-4, S-5 |   |   |   |   |   |   |
| Dilution, FD | 28000 | 8000 | S-6 to S-9 |   |   |   |   |   |   |
| Total, FT | 104000 | 68000 | Must equal MH-1 total |   |   |   |   |   |   |
| Dilution factor (FT-FD)/FT | 0.7308 | 0.8824 |   |   |   |   |   |   |   |
| Regulated flow now | 76000 |   |   |   |   |   |   |   |   |
| Flow at MH-1 after cooling water and sanitary leave | 86000 |   |   |   |   |   |   |   |   |
| S-7 current |   | 7500 |   |   |   |   |   |   |   |
| S-8 current |   | 2500 |   |   |   |   |   |   |   |
| Dilution factor in that state | 0.8837 |   | Within 0.2 percent of design, so Table 3 column B uses design |   |   |   |   |   |   |
| Adjusted federal limits at MH-1 and the limit that governs |   |   |   |   |   |   |   |   |   |
| Parameter | Current: adjusted daily max | Current: adjusted monthly avg | Design: adjusted daily max | Design: adjusted monthly avg | Local limit daily max | Current flow: governing daily max | Current flow: governing monthly avg | Design flow: governing daily max | Design flow: governing monthly avg |
| Cadmium | 0.3146 | 0.1279 | 0.3871 | 0.1568 | 0.3 | 0.3 | 0.128 | 0.3 | 0.157 |
| Chromium | 2.0242 | 1.2496 | 2.4441 | 1.5088 | 3 | 2.02 | 1.25 | 2.44 | 1.51 |
| Copper | 2.47 | 1.5127 | 2.9824 | 1.8265 | 2.5 | 2.47 | 1.51 | 2.5 | 1.83 |
| Lead | 0.5042 | 0.3142 | 0.6088 | 0.3794 | 0.5 | 0.5 | 0.314 | 0.5 | 0.379 |
| Nickel | 2.9085 | 1.7392 | 3.5118 | 2.1 | 2.6 | 2.6 | 1.74 | 2.6 | 2.1 |
| Silver | 0.3142 | 0.1754 | 0.3794 | 0.2118 | 1 | 0.314 | 0.175 | 0.379 | 0.212 |
| Zinc | 1.9073 | 1.0815 | 2.3029 | 1.3059 | 4.2 | 1.91 | 1.08 | 2.3 | 1.31 |
| Total toxic organics | 1.5565 |   | 1.8794 |   |   | 1.56 |   | 1.88 |   |
| Rounding: three decimals below 1 mg/L, two decimals above. Cyanide is not adjusted here; it is limited at SP-2 before dilution (sheet Cyanide). |   |   |   |   |   |   |   |   |   |
| How much the answer depends on each classification (cadmium, design flow, mg/L) |   |   |   |   |   |   |   |   |   |
| Case | Daily max adjusted | Monthly avg adjusted | Alternative A guarantee, monthly | Alternative A meets? | Comment |   |   |   |   |
| 1. Order: Line 7 new source; S-2, S-3 regulated; S-7 dilution | 0.3871 | 0.1568 | 0.2 | no | Basis of the Final Limit |   |   |   |   |
| 2. S-2 and S-3 unregulated process; S-7 dilution | 0.3578 | 0.1472 | 0.2 | no | Result barely moves |   |   |   |   |
| 3. Arbogast classes (S-2, S-3, S-7 unregulated), Line 7 new source | 0.3935 | 0.1619 | 0.2 | no | Alternative A still misses |   |   |   |   |
| 4. Line 7 treated as existing source, our classes | 0.6088 | 0.2294 | 0.2 | YES | THE ISSUE THAT DECIDES: if the new source finding falls, Alternative A clears the number |   |   |   |   |
| 5. Arbogast as written (existing source, S-7 unregulated) | 0.6697 | 0.2524 | 0.2 | YES | Reproduces the 0.67 and 0.25 in Arbogast section 2 |   |   |   |   |

**Sheet: Headworks**

| Wolf Creek cadmium capacity under current operating conditions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rules 5.02(c) defines MAHL under the plant's current operating conditions. Monthly data copied from 10\_Wolf\_Creek\_WRF\_2025\_monthly.xlsx. |   |   |   |   |   |   |   |   |
| Month | Influent flow (MGD) | Influent Cd (ug/L) | Influent load (lb/d) | Biosolids (dry tons/d) | Biosolids Cd (mg/kg) | Cd leaving in biosolids (lb/d) | Removal (biosolids / influent) | Cross-check: 1 - effluent/influent |
| 2025-01-01 | 36.8 | 3.67 | 1.1264 | 15.4 | 25.8 | 0.7946 | 0.7055 | 0.7057 |
| 2025-02-01 | 38.9 | 3.5 | 1.1355 | 15.2 | 25.8 | 0.7843 | 0.6907 | 0.7 |
| 2025-03-01 | 41.2 | 3.05 | 1.048 | 15.5 | 23.7 | 0.7347 | 0.701 | 0.6885 |
| 2025-04-01 | 42 | 3.18 | 1.1139 | 15.6 | 24.8 | 0.7738 | 0.6946 | 0.7044 |
| 2025-05-01 | 37.5 | 4.01 | 1.2541 | 15.3 | 28.7 | 0.8782 | 0.7003 | 0.7132 |
| 2025-06-01 | 35.1 | 4.46 | 1.3056 | 14.9 | 31.1 | 0.9268 | 0.7099 | 0.713 |
| 2025-07-01 | 33.8 | 4.81 | 1.3559 | 14.6 | 32.5 | 0.949 | 0.6999 | 0.7048 |
| 2025-08-01 | 32.9 | 5.31 | 1.457 | 14.5 | 34.9 | 1.0121 | 0.6947 | 0.6817 |
| 2025-09-01 | 32.4 | 5.82 | 1.5727 | 14.6 | 38 | 1.1096 | 0.7056 | 0.7131 |
| 2025-10-01 | 33 | 5.29 | 1.4559 | 14.7 | 34.7 | 1.0202 | 0.7007 | 0.7146 |
| 2025-11-01 | 34.6 | 5.45 | 1.5727 | 14.8 | 36.9 | 1.0922 | 0.6945 | 0.6807 |
| 2025-12-01 | 36.2 | 4.51 | 1.3616 | 14.9 | 32.2 | 0.9596 | 0.7047 | 0.7162 |
| 2025 mean | 36.2 | 4.4217 | 1.3133 | 15 | 30.7583 | 0.9196 | 0.7002 | 0.703 |
| Cadmium MAHL | 2019 evaluation | Current plant | Formula |   |   |   |   |   |
| Biosolids (dry tons/d) | 22.4 | 15 | Thermal hydrolysis in service Nov 18, 2024 (10 Monthly, note A20) |   |   |   |   |   |
| Plant removal (fraction) | 0.68 | 0.7 | Biosolids against influent, per Murphy email Jan 9, 2026 |   |   |   |   |   |
| Biosolids-based loading (lb/d) | 2.5694 | 1.6714 | 39 mg/kg x tons x 2,000 / 1,000,000 / removal |   |   |   |   |   |
| Effluent-based loading (lb/d) | 3.0863 | 3.1197 | Criterion x flow x 8.34 / (1 - removal) |   |   |   |   |   |
| Inhibition-based loading (lb/d) | 318.588 | 301.908 | Threshold x flow x 8.34 |   |   |   |   |   |
| MAHL (lb/d) | 2.5694 | 1.6714 | Lowest of the three. Biosolids controls both times. |   |   |   |   |   |
| 90 percent of MAHL (lb/d) | 2.3125 | 1.5043 | Rules 5.15(c) |   |   |   |   |   |
| All other sources, permitted (lb/d) | 1.05 | 1.05 | Inputs section D |   |   |   |   |   |
| Room for KST at 90 percent (lb/d) | 1.2625 | 0.4543 | Ceiling on the monthly average from April 1, 2026 |   |   |   |   |   |
| Room for KST with reserve released (lb/d) | 1.5194 | 0.6214 | Ceiling for March 2026 only |   |   |   |   |   |
| Room at 90 percent, as mg/L at current flow | 1.4555 | 0.5238 | For comparison with the term sheet |   |   |   |   |   |
| Room with reserve, as mg/L at current flow | 1.7518 | 0.7165 |   |   |   |   |   |   |
| What each limit means for the farms (worst case: every other source at its permitted load) |   |   |   |   |   |   |   |   |
| Case | KST load (lb/d) | Total at headworks (lb/d) | Percent of MAHL | Cake Cd (mg/kg) | Over 39? | Within Rule 5.15(c)? |   |   |
| Term sheet 1.2 mg/L, held as a monthly average | 1.0408 | 2.0908 | 1.2509 | 48.7861 | YES | NO |   |   |
| March 2026 interim limit | 0.62 | 1.67 | 0.9991 | 38.9667 | no | YES |   |   |
| April 2026 onward interim limit | 0.45 | 1.5 | 0.8974 | 35 | no | YES |   |   |
| Final Limit at design flow | 0.089 | 1.139 | 0.6815 | 26.5775 | no | YES |   |   |
| KST as it ran Jul 14 to Dec 2025, others at 2025 actual | 0.5642 | 1.4842 | 0.888 | 34.6306 | no | for information |   |   |
| Cross-check on the last row: measured influent load averaged |   | 1.4626 | lb/d, and cake averaged |   | 34.8667 | mg/kg, July to December. |   |   |
| Sensitivity of the room for KST at 90 percent (lb/d) |   |   |   |   |   |   |   |   |
| Case | Dry tons/d | Removal | MAHL (lb/d) | Room (lb/d) | Expected load with IM-1 fits? |   |   |   |
| Order basis: 2025 mean | 15 | 0.7 | 1.6714 | 0.4543 | YES |   |   |   |
| Lowest tonnage month of 2025 | 14.5 | 0.7 | 1.6157 | 0.4041 | YES |   |   |   |
| Highest removal month of 2025 | 15 | 0.7099 | 1.6482 | 0.4334 | YES |   |   |   |
| Both at once | 14.5 | 0.7099 | 1.5933 | 0.384 | YES |   |   |   |

**Sheet: Interim\_Cd**

| Interim cadmium limits |   |   |   |   |
|---|---|---|---|---|
| Two tests: what the plant can take (Rules 5.15(c)) and what KST can do with the measures it can put in place (Rules 5.15(d)). The lower one sets the monthly average. |   |   |   |   |
| A. KST performance on three shifts, upset left out | lb/d | mg/L |   | Note |
| Daily values used | 26 | 26 |   | Jul 14 to Dec 16, 2025, less Sep 16 |
| Mean | 0.5642 | 0.6374 |   |   |
| Standard deviation | 0.1933 | 0.2217 |   |   |
| Coefficient of variation | 0.3425 | 0.3478 |   |   |
| Highest day | 0.9867 | 1.13 |   | Nov 25, 2025 |
| 99th percentile, ranked (same statistic KST used) | 0.9763 | 1.125 |   | KST ran it on all of 2025; we use the three-shift period |
| 99th percentile, lognormal fit (KST's engineer may ask for this) | 1.1919 |   |   | Higher; after IM-1 it would put the daily total over the MAHL (row 33) |
| B. With IM-1 running (haul the drag-out and first rinse) | At 40 percent | At 35 percent |   | Note |
| Expected average load (lb/d) | 0.3385 | 0.3667 |   | Reduction is in cadmium mass, so it applies to lb/d |
| 99th percentile day, ranked (lb/d) | 0.5858 | 0.6346 |   |   |
| 99th percentile day, lognormal (lb/d) | 0.7151 | 0.7747 |   |   |
| Samples in a month at two a week | 8 | 8 |   | Table 6, paragraph 60.1 |
| 99th percentile of a monthly average (lb/d) | 0.4449 | 0.482 |   | EPA TSD (1991) lognormal method for a monthly average |
| What the plant can take at 90 percent of MAHL (lb/d) | 0.4543 | 0.4543 |   | Performance and capacity land within 3 percent of each other |
| C. Interim limits in the order | Unrounded (lb/d) | Order limit (lb/d) | Same, mg/L at 104,000 gpd (reference) | Basis |
| Monthly limits round down so the order never allows more than the Rule. |   |   |   |   |
| Monthly average, Mar 2 to Mar 31, 2026 | 0.6214 | 0.62 | 0.7148 | MAHL less other sources, reserve released for 30 days |
| Monthly average, from Apr 1, 2026 | 0.4543 | 0.45 | 0.5188 | 90 percent of MAHL less other sources |
| Daily maximum, Mar 2 to Mar 31, 2026 | 0.9763 | 0.98 | 1.1299 | 99th percentile day, existing plant |
| Daily maximum, from Apr 1, 2026 | 0.5858 | 0.59 | 0.6802 | 99th percentile day less 40 percent |
| D. Daily maximum against the MAHL on a single day | lb/d | Total with others | Percent of MAHL | Note |
| Order daily maximum from Apr 1 | 0.59 | 1.64 | 0.9812 | Even the worst allowed day stays under the full MAHL |
| Lognormal alternative | 0.7151 | 1.7651 | 1.0561 | Reason not to concede it |
| Highest daily maximum that stays within the full MAHL | 0.6214 | 1.6714 | 1 | Outer limit for negotiation |
| Order daily maximum, Mar 2 to 31 | 0.98 | 2.03 | 1.2145 | Over the MAHL on a single day; held by the March monthly average. MAHL is a monthly-average quantity. |
| E. Chance KST misses each limit (lognormal, no credit for the cyanide fix) | Chance per test |   |   | Note |
| March monthly average, existing plant | 0.1998 |   |   | About one in five. Earlier start of hauling is KST's remedy. |
| A later monthly average, IM-1 at 40 percent | 0.0078 |   |   |   |
| A later monthly average, IM-1 at only 35 percent | 0.0395 |   |   |   |
| Any one day over the April-on daily maximum, IM-1 at 40 percent | 0.0384 |   |   | The ranked percentile rests on 26 values, so the true rate is above 1 percent |
| F. The term sheet number | Value |   |   | Note |
| 1.2 mg/L at current flow (lb/d) | 1.0408 |   |   |   |
| Room under the 2019 evaluation (lb/d) | 1.2625 |   |   | Why it fit on December 18 |
| Room under current conditions (lb/d) | 0.4543 |   |   | Why it does not fit now |
| Term sheet load as a multiple of current room | 2.2911 |   |   |   |

**Sheet: Cyanide**

| Total cyanide at SP-2, after cyanide treatment and before mixing |   |   |   |   |
|---|---|---|---|---|
| 40 CFR 433.12(c): sample after cyanide treatment and before dilution, or adjust the limit for dilution. Grab data: IR-2025-118 p. 2. |   |   |   |   |
| Date | Time | CN(T) mg/L | Chain of custody |   |
| 2025-11-05 | 08:10 | 2.4 | COC-25-1188 |   |
| 2025-11-05 | 11:25 | 3.6 | COC-25-1188 |   |
| 2025-11-05 | 14:40 | 2.9 | COC-25-1188 |   |
| 2025-11-05 | 20:05 | 2.1 | COC-25-1188 |   |
| 2025-11-06 | 07:55 | 3.3 | COC-25-1191 |   |
| 2025-11-06 | 10:50 | 1.8 | COC-25-1191 |   |
| 2025-11-06 | 15:15 | 4.1 | COC-25-1191 |   |
| 2025-11-06 | 19:30 | 2.6 | COC-25-1191 |   |
| Test | Result | Limit | Over? | Note |
| Nov 5 daily value (mean of grabs) | 2.75 | 1.2 | YES | Rules 5.02(a): several grabs in a day are averaged |
| Nov 6 daily value (mean of grabs) | 2.95 | 1.2 | YES |   |
| November average of daily values | 2.85 | 0.65 | YES | Rules 5.02(b): one daily value is enough |
| If the limit were applied at MH-1 instead | Daily max | Monthly avg |   | Note |
| Cyanide stream share of flow, current | 0.1058 |   |   | S-4 only; no cyanide in Building 1 |
| Equivalent limit at MH-1, current flow (mg/L) | 0.1269 | 0.0688 |   | The Permit applies 0.80 and 0.65 at MH-1 with no adjustment |
| District grab results at MH-1, 2025: count | 8 |   |   | Only these are valid for cyanide; KST pours cyanide from the 24-hour bottle |
| average (mg/L) | 0.26 |   |   |   |
| over the equivalent daily limit | 8 |   |   | Every one |
| KST composite results: average (mg/L) | 0.1713 |   |   | Lower than the District grabs, as expected when a composite bottle is used |
| Expected after new cyanide destruct (mg/L) | 0.6 | 0.35 |   | Arbogast p. 2, section 4; meets 1.20 and 0.65 |

**Sheet: Precipitant**

| Unreacted MetBind 40 reaching Wolf Creek |   |   |   |
|---|---|---|---|
| KST proposed this as its bridge (IM-2), and Alternative A doses it in excess for good. |   |   |   |
| Item | Low | High | Source |
| Unreacted product in clarifier overflow (mg/L) | 12 | 30 | Arbogast p. 3, section 6 (five-day trial) |
| Discharge to the sewer (lb/d) | 10.4083 | 26.0208 | At current flow. Uses MH-1 flow; S-9 joins after treatment, so this is high by about 2 percent. |
| In plant influent, March 2025 flow (mg/L) | 0.0303 | 0.0757 | 41.2 MGD; nitrifiers slowest in February and March (Murphy email) |
| In plant influent, April 2025 flow (mg/L) | 0.0297 | 0.0743 | 42.0 MGD; annual bioassay month (Murphy email) |
| In plant influent, lowest-flow month (mg/L) | 0.0385 | 0.0963 | 32.4 MGD, September |
| No toxicity or nitrification threshold for this product is in the District file. The order therefore bars it unless the District authorizes it in writing. The vendor safety data sheet and aquatic toxicity data should be requested. |   |   |   |

**Sheet: Alternatives**

| Vendor guarantees against the Final Limits (mg/L at MH-1, design flow) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Guarantees: Arbogast p. 1 summary table and p. 2, section 5.4. Final Limits: CWF columns I and J. |   |   |   |   |   |   |   |   |   |   |
| Parameter | A daily | A monthly | B daily | B monthly | Final daily | Final monthly | A daily meets? | A monthly meets? | B daily meets? | B monthly meets? |
| Pilot or bench | mean 0.14 | max 0.29 | mean 0.03 | max 0.07 |   |   |   |   |   |   |
| Cadmium | 0.25 | 0.2 | 0.12 | 0.06 | 0.3 | 0.157 | YES | NO | YES | YES |
| Chromium | 1.2 | 0.8 | 0.6 | 0.3 | 2.44 | 1.51 | YES | YES | YES | YES |
| Copper | 1 | 0.7 | 0.5 | 0.3 | 2.5 | 1.83 | YES | YES | YES | YES |
| Lead | 0.2 | 0.1 | 0.1 | 0.05 | 0.5 | 0.379 | YES | YES | YES | YES |
| Nickel | 1.8 | 1.2 | 0.9 | 0.5 | 2.6 | 2.1 | YES | YES | YES | YES |
| Silver | 0.1 | 0.05 | 0.05 | 0.03 | 0.379 | 0.212 | YES | YES | YES | YES |
| Zinc | 1.4 | 0.9 | 0.6 | 0.3 | 2.3 | 1.31 | YES | YES | YES | YES |
| Cost | A | B | Difference |   |   |   |   |   |   |   |
| Capital, \$M | 1.18 | 2.46 | 1.28 |   |   |   |   |   |   |   |
| Annual, \$M | 0.21 | 0.29 | 0.08 |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Schedule)

## AOC-2026-02\_Technical\_Sections.docx

[Open the file](output/AOC-2026-02_Technical_Sections.docx) · Word document, 50 KB

**TECHNICAL SECTIONS FOR ADMINISTRATIVE ORDER ON CONSENT**

**DOCKET NO. AOC-2026-02**

Paragraph 4(f) onward of Section II; Sections III, V, VI, VII and XII; Exhibit A

#### II. DEFINITIONS

> \(f\) "Alternatives Report" means the Wastewater Compliance Alternatives Evaluation prepared for Respondent by Arbogast Environmental Engineers, Inc., dated December 5, 2025.
>
> \(g\) "Concentrated Cadmium Rinses" means the contents of the static drag-out tank and the first running rinse that follow the cadmium plating bath on Line 7, about 1,100 gallons per day.
>
> \(h\) "Daily Load" means the pounds of cadmium discharged at MH-1 in a Day: the daily value in mg/L, multiplied by that Day's metered flow at MH-1 in million gallons, multiplied by 8.34.
>
> \(i\) "Final Compliance Date" means March 1, 2027.
>
> \(j\) "Final Limits" means the limits in Table 4 and Table 5.
>
> \(k\) "Inspection Report" means District report IR-2025-118, dated November 21, 2025.
>
> \(l\) "Interim Cadmium Limits" means the limits in Table 2.
>
> \(m\) "Organosulfur Precipitant" means any metal precipitant that contains a dithiocarbamate, trithiocarbonate or similar organic sulfur compound, including sodium dimethyldithiocarbamate and the product sold as MetBind 40.
>
> \(n\) "Shutdown Window" means June 27 through July 12, 2026, or December 19, 2026 through January 3, 2027.
>
> \(o\) "SP-2" means the sampling tap on the discharge line of cyanide treatment tank T-201, upstream of equalization tank T-101 and described in section 4 of the Inspection Report. After T-201 is replaced, SP-2 means the tap on the discharge of the replacement cyanide treatment system, before that discharge mixes with any other stream.
>
> \(p\) "Stream S-1" through "Stream S-9" mean the wastewater streams so numbered in section 2 of the Inspection Report and in Table A-1.
>
> \(q\) "Treatment System" means the permanent pretreatment equipment that Respondent identifies under paragraph 36.2.

#### III. FINDINGS OF FACT

10\. Respondent finishes metal parts at the Facility and discharges industrial wastewater to the District's Wolf Creek Water Reclamation Facility ("Wolf Creek") under the Permit. It is a categorical Significant Industrial User subject to 40 CFR Part 433. Building 1 was built in 1968 and has housed plating since 1974. It contains Lines 1 to 4, heat treating and penetrant inspection. (Permit p. 1; Permit fact sheet p. 3, section 2; Inspection Report p. 1.)

11\. Building 4 is a separate steel building about 60 feet east of Building 1. Ground was broken on October 14, 2019. The occupancy permit is dated February 22, 2021, and first production parts ran on March 8, 2021. Building 4 houses Line 7, which plates cadmium from a cyanide bath and zinc-nickel alloy for landing gear, work Respondent had not offered before. (Inspection Report p. 1, citing the county permit set.)

12\. Line 7 has its own rectifiers, chemical storage, demineralized water loop, scrubber, quality laboratory, electrical service and receiving dock. Respondent estimates that under 5 percent of Line 7 parts go to Building 1, for stress relief baking. Building 4 ran through both weekends in October 2025 while Building 1 was dark. No line in Building 1 was shut down or moved when Line 7 started. The two buildings share maintenance staff, the front office, the main boiler and the wastewater treatment plant. (Inspection Report p. 1.)

13\. On the facts in paragraphs 11 and 12, the production and wastewater generating processes in Building 4 are substantially independent of the existing source in Building 1. Construction began after August 31, 1982, when pretreatment standards for new sources under 40 CFR Part 433 were proposed (47 Fed. Reg. 38462). Building 4 is therefore a New Source under 40 CFR 403.3(m)(1)(iii), and Line 7 process wastewater (Streams S-4 and S-5) is subject to 40 CFR 433.17. Building 1 process wastewater (Streams S-1, S-2 and S-3) remains subject to 40 CFR 433.15.

14\. The Permit applied 40 CFR 433.15 to both buildings. It applied the federal limits at MH-1 with no adjustment for other flows, because stream flows had not been submetered. (Permit p. 1; fact sheet p. 3, sections 2 and 4.) The Permit requires Respondent to comply with applicable pretreatment standards whether or not the Permit states them. (Permit p. 2, Part III.12.)

15\. MH-1 received an average of 104,000 gallons per day from September 29 to October 28, 2025. Of that, 76,000 was regulated process wastewater. The other 28,000 was cooling water, demineralizer regeneration and backwash, boiler blowdown and sanitary wastewater, which are dilution streams under 40 CFR 403.6(e). (Inspection Report pp. 1-2, section 2; Table A-1.)

16\. Combined under 40 CFR 403.6(e), the federal cadmium limits at MH-1 are 0.315 mg/L daily maximum and 0.128 mg/L monthly average at those flows. At the design flows Respondent has reported, 68,000 gallons per day in total, they are 0.387 mg/L and 0.157 mg/L. The District's local limit of 0.30 mg/L daily maximum is lower than the federal daily figure in both cases and governs. (Alternatives Report p. 1, section 2; Rules 5.04 and 5.06; Table A-2.)

17\. In 2025, 34 of 55 daily values for cadmium at MH-1 exceeded the Permit daily maximum of 0.30 mg/L. The first was on May 13, 2025. The monthly average exceeded the Permit limit of 0.26 mg/L in each month from May through December. (2025 monitoring data, exported January 8, 2026; two samples taken on August 12 are averaged as one daily value.) The District issued NOV-2025-061 on June 27, 2025 and NOV-2025-094 on October 9, 2025 for cadmium. (Inspection Report p. 1.)

18\. Line 7 ran one shift until May 1, 2025, then two shifts, and has run three shifts, seven days a week, since July 14, 2025. From July 14 to December 16, 2025, leaving out September 16, 26 daily values averaged 0.637 mg/L and 0.564 pounds per day. (Inspection Report p. 1; 2025 monitoring data.)

19\. Respondent's clarifier rake drive failed at 22:40 on September 15, 2025 and returned to service on September 18. Cadmium at MH-1 on September 16 was 2.91 mg/L. Respondent gave notice on September 16 and a written report on September 19. (2025 monitoring data, sample K25-035.) The September 16 result was not used to set the Interim Cadmium Limits. The District makes no finding here on whether the event was an upset under 40 CFR 403.16.

20\. Respondent's engineer identified three causes of the cadmium: drag-out from Line 7, which carries about 90 percent of the cadmium reaching equalization; cadmium bound to cyanide, which hydroxide precipitation does not remove; and fine floc that passes over the clarifier weir. (Alternatives Report p. 2, section 3.)

21\. Cyanide is used only on Line 7. Grab samples taken by the District at SP-2 averaged 2.75 mg/L total cyanide on November 5, 2025 and 2.95 mg/L on November 6, 2025. The federal limits are 1.20 mg/L daily maximum and 0.65 mg/L monthly average (40 CFR 433.17(a)), measured after cyanide treatment and before dilution (40 CFR 433.12(c)). The automatic controller on T-201 was in manual, and the operator log showed no T-201 readings on 11 of 31 days in October 2025. (Inspection Report p. 2, sections 3 and 4; COC-25-1188 and COC-25-1191.)

22\. Respondent has measured cyanide and pH at MH-1 from the 24-hour composite bottle. (Inspection Report p. 3, section 5; 2025 monitoring data, Notes.) Grab samples are required for both. (40 CFR 403.12(g)(3).) Cyanide wastewater is about 11,000 of the 104,000 gallons per day at MH-1, and the Permit cyanide limits at MH-1 were not adjusted for that dilution. Respondent's cyanide results at MH-1 do not show compliance with 40 CFR 433.17.

23\. Respondent's slug control plan, dated March 2022, does not list the Building 4 hypochlorite tote or the cadmium cyanide bath. (Inspection Report p. 3, section 5; Permit p. 2, Part III.4.)

24\. All Wolf Creek biosolids are applied to farmland under the monthly average limits in Table 3 of 40 CFR 503.13, which for cadmium is 39 mg/kg. Thermal hydrolysis entered full service on November 18, 2024 and cut biosolids production from the 22.4 dry tons per day used in the 2019 headworks evaluation to an average of 15.0 in 2025. Cadmium removal to biosolids averaged 70 percent in 2025. Biosolids cadmium reached 38.0 mg/kg in September 2025. (2019 headworks evaluation, Basis; Wolf Creek 2025 monthly summary; G. Murphy e-mail, January 9, 2026.)

25\. Under current operating conditions the maximum allowable headworks loading ("MAHL") for cadmium at Wolf Creek is 1.671 pounds per day, set by the biosolids criterion. Ninety percent of the MAHL is 1.504 pounds per day. All sources other than Respondent, at their permitted allocations, total 1.05 pounds per day. That leaves 0.454 pounds per day for Respondent, or 0.621 pounds per day while the 10 percent reserve is released. (Rules 5.02(c) and 5.15(c); headworks evaluation, Cd allocations, updated October 2025; Table A-3.)

26\. Respondent can begin hauling the Concentrated Cadmium Rinses within 30 days. In a three-day trial that measure cut cadmium mass at MH-1 by 40 percent. Applied to Respondent's performance since July 14, 2025, a 40 percent cut gives an average of 0.339 pounds per day, and reduces the 99th percentile day from 0.976 to 0.586 pounds per day. The Interim Cadmium Limits rest on these figures and on paragraph 25. (Alternatives Report p. 3, section 6; Rules 5.15(c) and (d); Table A-4.)

27\. Respondent proposed feeding an Organosulfur Precipitant to the existing clarifier. In a five-day trial the clarifier overflow carried 12 to 30 mg/L of unreacted product, equal to about 10 to 26 pounds per day at current flow. The District's file contains no evaluation of that discharge against pass through, interference or effluent toxicity. Wolf Creek nitrifies in a single-stage activated sludge system, its nitrifiers are slowest in February and March, and its annual acute and chronic bioassay is in April. (Alternatives Report p. 3, section 6; Wolf Creek 2025 monthly summary, Notes; G. Murphy e-mail, January 9, 2026; Rules 5.08.)

28\. The Alternatives Report states vendor guarantees for cadmium at MH-1 of 0.25 mg/L daily maximum and 0.20 mg/L monthly average for Alternative A, and 0.12 mg/L and 0.06 mg/L for Alternative B. The Alternative A monthly guarantee is above the 0.157 mg/L in paragraph 16. (Alternatives Report p. 1.) The District does not select a treatment technology. The choice of system, and responsibility for its performance, are Respondent's.

29\. Rule 5.15(b) sets March 2, 2027 as the latest date for final compliance without a resolution of the District's Board. Both buildings and waste treatment are down together only from June 27 to July 12, 2026, December 19, 2026 to January 3, 2027, and June 26 to July 11, 2027. The longest equipment delivery Respondent has reported is 24 weeks from release to fabricate, and the longest tie-in is 12 consecutive days with treatment out of service. The December 2026 window is the only one that allows both that delivery and final compliance by March 2, 2027. (M. Nakamura e-mail, January 8, 2026; Alternatives Report p. 3, section 7.)

#### V. COMPLIANCE PROGRAM

36\. Respondent shall complete each action in Table 1 by the date stated. Each row of Table 1 is a separate numbered paragraph of this Order.

**Table 1. Compliance schedule**

| **Paragraph** | **Action**                                                                                                                                                                                                                                  | **Complete by**   |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| **36.1**      | Respondent shall retain an Ohio professional engineer to design the Treatment System.                                                                                                                                                       | March 16, 2026    |
| **36.2**      | Respondent shall submit to the District a notice that identifies the Treatment System and attaches the vendor's written guarantee, at Respondent's design flow, that each metal in Table 5 will be no higher at MH-1 than the Final Limits. | March 16, 2026    |
| **36.3**      | Respondent shall issue a purchase order for the replacement cyanide treatment equipment described in section 4 of the Alternatives Report.                                                                                                  | March 16, 2026    |
| **36.4**      | Respondent shall issue a purchase order for the closed-loop chiller.                                                                                                                                                                        | March 16, 2026    |
| **36.5**      | Respondent shall submit to the District a written operating procedure for T-201 that states the pH, ORP and reaction time required before a batch is released.                                                                              | March 16, 2026    |
| **36.6**      | Respondent shall submit to the District plans and specifications for the replacement cyanide treatment system.                                                                                                                              | March 30, 2026    |
| **36.7**      | Respondent shall begin collecting the Concentrated Cadmium Rinses and shipping them off site.                                                                                                                                               | April 1, 2026     |
| **36.8**      | Respondent shall submit to the District an updated slug control plan that covers Building 4, including its hypochlorite tote and cadmium cyanide bath.                                                                                      | April 1, 2026     |
| **36.9**      | Respondent shall complete confirmation testing for the Treatment System.                                                                                                                                                                    | April 20, 2026    |
| **36.10**     | Respondent shall place the replacement cyanide treatment system in service with automatic ORP and pH control.                                                                                                                               | May 18, 2026      |
| **36.11**     | Respondent shall submit to the District the Treatment System process package: final process specification and P&IDs.                                                                                                                        | May 26, 2026      |
| **36.12**     | Respondent shall issue the signed purchase order and release to fabricate for the main Treatment System equipment.                                                                                                                          | June 1, 2026      |
| **36.13**     | Respondent shall submit to the District complete plans and specifications for the Treatment System, including building and civil work.                                                                                                      | June 29, 2026     |
| **36.14**     | Respondent shall place the closed-loop chiller in service and end the discharge of Stream S-6 to the District sewer.                                                                                                                        | July 13, 2026     |
| **36.15**     | Respondent shall reroute Stream S-9 so that it enters the sewer downstream of MH-1.                                                                                                                                                         | July 13, 2026     |
| **36.16**     | Respondent shall complete Treatment System foundations, tanks and piping outside the tie-in points.                                                                                                                                         | November 2, 2026  |
| **36.17**     | Respondent shall take delivery of the main Treatment System equipment at the Facility.                                                                                                                                                      | November 16, 2026 |
| **36.18**     | Respondent shall set and pre-pipe the main Treatment System equipment so that it is ready for tie-in.                                                                                                                                       | December 7, 2026  |
| **36.19**     | Respondent shall place counterflow rinses in service on Lines 1, 2 and 7.                                                                                                                                                                   | January 4, 2027   |
| **36.20**     | Respondent shall complete the Treatment System tie-in, within the Shutdown Window that begins December 19, 2026, and return treatment to service.                                                                                           | January 4, 2027   |
| **36.21**     | Respondent shall complete commissioning of the Treatment System.                                                                                                                                                                            | February 18, 2027 |
| **36.22**     | Respondent shall submit to the District a report of 30-day average flows for Streams S-1 to S-9 and MH-1, measured after tie-in.                                                                                                            | February 18, 2027 |
| **36.23**     | Respondent shall submit to the District a complete application to renew the Permit that reflects the Treatment System, the flows reported under paragraph 36.22 and the Final Limits.                                                       | March 15, 2027    |

37\. From April 1, 2026 through February 28, 2027, Respondent shall collect all Concentrated Cadmium Rinses and ship them to an off-site facility permitted to receive them.

38\. From April 1, 2026 through February 28, 2027, Respondent shall not discharge Concentrated Cadmium Rinses to any tank, drain or sewer that reaches MH-1, except volumes fed to the Treatment System during commissioning under a written test plan sent to the District at least 7 Days before the first feed.

39\. From March 16, 2026 until the replacement cyanide treatment system is in service, Respondent shall measure and log pH and ORP for every T-201 batch before releasing it, in accordance with the procedure submitted under paragraph 36.5.

40\. From the Effective Date until this Order terminates, Respondent shall not add an Organosulfur Precipitant to any wastewater that reaches MH-1 without the District's prior written authorization.

41\. Respondent shall collect all of Stream S-4 and ship it to an off-site facility permitted to receive it, starting on the date below, if either event occurs.

> \(a\) If the monthly average for any calendar month from April 2026 onward exceeds the cadmium limit then in effect: within 30 Days after the last Day of that month.
>
> \(b\) If the Treatment System tie-in is not complete by January 4, 2027: by January 25, 2027.

42\. Once it starts collecting Stream S-4 under paragraph 41, Respondent shall continue until two consecutive calendar months have met the cadmium limits then in effect and, if event (b) occurred, the tie-in is complete.

43\. Respondent shall not discharge process wastewater to the District sewer while the wastewater treatment plant is out of service for tie-in.

44\. Respondent shall prepare each submittal under paragraphs 36.6, 36.11 and 36.13 in accordance with Rule 5.09(a), sealed by an Ohio professional engineer.

45\. Respondent shall bear the risk of any equipment order or work that precedes the District's action on a submittal under Rule 5.09. Pending District action does not extend a date in Table 1.

46\. Respondent shall notify the District in writing within 5 Days after learning that it will or may miss a date in Table 1, stating the cause, the expected delay and the steps it will take to recover the time. Notice does not extend the date.

47\. From the Effective Date until this Order terminates, Respondent shall not increase its use of water, or combine wastestreams, as a substitute for treatment.

48\. District action on a submittal under this Section is not a finding that the equipment will meet any limit, and does not relieve Respondent of responsibility for meeting every limit and standard.

49\. \[Reserved.\]

#### VI. INTERIM AND FINAL EFFLUENT LIMITS

50\. From the Effective Date through February 28, 2027, Respondent shall not discharge cadmium at MH-1 in excess of the monthly averages in Table 2. The monthly average is the arithmetic mean of all Daily Loads obtained in the calendar month, from Respondent's and the District's samples.

51\. From the Effective Date through February 28, 2027, Respondent shall not discharge cadmium at MH-1 in excess of the daily maximums in Table 2, measured as a Daily Load.

**Table 2. Interim Cadmium Limits at MH-1 (pounds per day, total cadmium)**

| **Period**                              | **Monthly average (lb/day)** | **Daily maximum (lb/day)** |
|-----------------------------------------|------------------------------|----------------------------|
| March 2 through March 31, 2026          | 0.62                         | 0.98                       |
| April 1, 2026 through February 28, 2027 | 0.45                         | 0.59                       |

52\. By signing this Order the General Manager releases the 10 percent reserve under Rule 5.15(c) for cadmium at Wolf Creek for the single period March 2 through March 31, 2026.

53\. From the Effective Date through February 28, 2027, Respondent shall meet the limits in Table 3 at MH-1 for parameters other than cadmium. Column A applies through July 31, 2026. Column B applies from August 1, 2026 if the actions in paragraphs 36.14 and 36.15 are complete. If they are not, Column A continues to apply until the first Day of the month after both are complete.

**Table 3. Interim limits at MH-1 for parameters other than cadmium (mg/L; metals are total)**

| **Parameter**        | **A: daily maximum**     | **A: monthly average** | **B: daily maximum**     | **B: monthly average** |
|----------------------|--------------------------|------------------------|--------------------------|------------------------|
| Chromium             | 2.02                     | 1.25                   | 2.44                     | 1.51                   |
| Copper               | 2.47                     | 1.51                   | 2.5                      | 1.83                   |
| Lead                 | 0.50                     | 0.314                  | 0.50                     | 0.379                  |
| Nickel               | 2.6                      | 1.74                   | 2.6                      | 2.10                   |
| Silver               | 0.314                    | 0.175                  | 0.379                    | 0.212                  |
| Zinc                 | 1.91                     | 1.08                   | 2.30                     | 1.31                   |
| Cyanide, total       | 0.80                     | none                   | 0.80                     | none                   |
| Total toxic organics | 1.56                     | none                   | 1.88                     | none                   |
| pH (standard units)  | 5.5 to 10.5 at all times |                        | 5.5 to 10.5 at all times |                        |

Cyanide at MH-1 is the District local limit (Rule 5.06). The federal cyanide limits apply at SP-2 under Table 4.

54\. From June 1, 2026, Respondent shall not discharge total cyanide at SP-2 in excess of Table 4. No interim limit is set for the period before that date, and 40 CFR 433.17 continues to apply.

**Table 4. Total cyanide limits at SP-2 (mg/L)**

| **Parameter**  | **Daily maximum** | **Monthly average** |
|----------------|-------------------|---------------------|
| Cyanide, total | 1.20              | 0.65                |

55\. From the Final Compliance Date, Respondent shall meet the limits in Table 5 at MH-1.

**Table 5. Final Limits at MH-1 (mg/L; metals are total)**

| **Parameter**        | **Daily maximum**        | **Monthly average** |
|----------------------|--------------------------|---------------------|
| Cadmium              | 0.30                     | 0.157               |
| Chromium             | 2.44                     | 1.51                |
| Copper               | 2.5                      | 1.83                |
| Lead                 | 0.50                     | 0.379               |
| Nickel               | 2.6                      | 2.10                |
| Silver               | 0.379                    | 0.212               |
| Zinc                 | 2.30                     | 1.31                |
| Cyanide, total       | 0.80                     | none (see Table 4)  |
| Total toxic organics | 1.88                     | none                |
| pH (standard units)  | 5.5 to 10.5 at all times |                     |

56\. The Interim Cadmium Limits do not modify the Permit, the Rules, 40 CFR Part 403 or 40 CFR Part 433. A discharge that meets Table 2 is not, for that reason, in compliance with any of them.

57\. If a 30-day average flow shows that the regulated flow or the dilution flow at MH-1 differs by more than 10 percent from the design flow in Table A-1, the District may recalculate the federal limits in Table 5 by the formula in Exhibit A and set them by written notice. Until the date stated in the notice, Table 5 applies as written.

58\. Where a limit in Table 3, Table 4 or Table 5 and a limit in the Permit, the Rules or a federal standard apply to the same pollutant at the same point, the more stringent governs.

59\. \[Reserved.\]

#### VII. MONITORING, SAMPLING AND REPORTING

60\. From the Effective Date until this Order terminates, Respondent shall perform the monitoring in Table 6. Each row of Table 6 is a separate numbered paragraph of this Order. Sampling is not required on a Day with no process discharge.

**Table 6. Monitoring**

| **Paragraph** | **Parameter**                                                                      | **Location**       | **Method**                                                                   | **Frequency**                                                  |
|---------------|------------------------------------------------------------------------------------|--------------------|------------------------------------------------------------------------------|----------------------------------------------------------------|
| **60.1**      | Cadmium, total                                                                     | MH-1               | 24-hour flow-proportional composite                                          | Two Days each calendar week                                    |
| **60.2**      | Chromium, copper, lead, nickel, silver and zinc, total                             | MH-1               | 24-hour flow-proportional composite                                          | One Day each calendar week                                     |
| **60.3**      | Cyanide, total                                                                     | SP-2               | At least four grabs, spread across the hours of discharge                    | One Day each calendar week, starting the week of March 9, 2026 |
| **60.4**      | Cyanide, total                                                                     | MH-1               | At least four grabs, spread across the hours of discharge                    | One Day each calendar week                                     |
| **60.5**      | pH                                                                                 | MH-1               | Four grabs, each analyzed within 15 minutes                                  | Each cadmium sampling Day                                      |
| **60.6**      | Flow                                                                               | MH-1               | Continuous flume meter, calibrated by June 1, 2026 and every 12 months after | Daily total                                                    |
| **60.7**      | Flow                                                                               | SP-2 (FM-201)      | Continuous meter, calibrated by June 1, 2026 and every 12 months after       | Daily total                                                    |
| **60.8**      | Flow                                                                               | Streams S-1 to S-9 | Submeter reading                                                             | Daily                                                          |
| **60.9**      | Volume of Concentrated Cadmium Rinses, and of Stream S-4 when paragraph 41 applies | Building 4         | Measured volume shipped                                                      | Each shipment, starting April 1, 2026                          |

61\. Respondent shall vary the sampling Days so that each calendar month includes at least two cadmium sampling Days on a Saturday or Sunday and samples on at least four different days of the week.

62\. Respondent shall collect every cyanide and pH sample as a grab, and shall not take either from a composite bottle.

63\. Respondent shall collect, preserve and analyze every sample under this Order by the methods in 40 CFR Part 136.

64\. Respondent shall keep the SP-2 tap safely accessible to the District.

65\. Respondent shall submit a monthly report to the District by the 15th Day of the following month, starting April 15, 2026, that contains:

> \(a\) every result and flow required by Table 6, with laboratory reports and chains of custody;
>
> \(b\) the Daily Load for each cadmium sampling Day, and the monthly average for each parameter;
>
> \(c\) the T-201 batch log, until the replacement system is in service, and then the daily minimum and maximum ORP and pH of that system;
>
> \(d\) hazardous waste manifests for material shipped under paragraphs 37 and 41;
>
> \(e\) the status of each action in Table 1;
>
> \(f\) a statement whether any Organosulfur Precipitant was used;
>
> \(g\) the total toxic organics certification under 40 CFR 433.12(a); and
>
> \(h\) the certification statement in 40 CFR 403.6(a)(2)(ii), signed as 40 CFR 403.12(l) requires.

66\. Respondent shall include in the monthly report the results of any sample it takes at MH-1 or SP-2 by an approved method beyond those Table 6 requires.

67\. Respondent shall notify the District within 24 hours after becoming aware of any result above a limit in Section VI.

68\. Respondent shall repeat the sampling and analysis for any result above a limit in Section VI and submit the result within 30 Days after becoming aware of the exceedance. A later sample taken under Table 6 may serve as the repeat sample.

69\. Respondent shall report in writing to the District, within 14 Days after each date in Table 1, whether the action was completed, the date it was completed and, if it was not, the reason and the new expected date.

#### XII. COMPLETION AND TERMINATION

86\. This Order remains in effect until the District gives Respondent written notice that every criterion in Table 7 has been met.

**Table 7. Termination criteria**

| **Paragraph** | **Criterion**                                                                                                                                                                                                                                                          |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **86.1**      | Every action in Table 1 is complete and reported under paragraph 69.                                                                                                                                                                                                   |
| **86.2**      | For six consecutive full calendar months starting on or after March 1, 2027, every daily value and monthly average at MH-1 and SP-2, from Respondent's and the District's samples, met the Final Limits.                                                               |
| **86.3**      | Respondent performed all Table 6 monitoring in those six months.                                                                                                                                                                                                       |
| **86.4**      | In those six months Line 7 ran on a schedule representative of Respondent's normal production, and Respondent used no off-site shipment of Stream S-4 or Concentrated Cadmium Rinses that is not a permanent part of the Treatment System it reported to the District. |
| **86.5**      | Respondent used no Organosulfur Precipitant in those six months without the District's prior written authorization.                                                                                                                                                    |
| **86.6**      | The Permit, as modified or renewed, contains the Final Limits and requires cyanide monitoring at SP-2.                                                                                                                                                                 |

87\. Respondent shall submit a completion report, with the data that show each criterion in Table 7 has been met, within 30 Days after the last Day of the sixth consecutive month.

88\. The District will give its written determination within 45 Days after it receives a complete report under paragraph 87. If a criterion has not been met, the District will identify it and this Order continues. Any exceedance of a Final Limit restarts the six-month count on the first Day of the next calendar month.

89\. Respondent's certification that equipment is installed or operating does not by itself terminate this Order.

#### EXHIBIT A. DERIVATION OF LIMITS

The adjusted federal limit at MH-1 is calculated under 40 CFR 403.6(e):

C(MH-1) = \[ sum(Ci x Fi) / sum(Fi) \] x \[ (FT - FD) / FT \]

Ci is the federal limit for regulated stream i, Fi its average flow, FT the total flow at MH-1 and FD the total dilution flow. The limit in Section VI is the lower of the adjusted federal limit and the District local limit.

**Table A-1. Streams at MH-1 (30-day average flows, gallons per day)**

| **Stream** | **Source**                                                         | **Current** | **Design** | **Class**         |
|------------|--------------------------------------------------------------------|-------------|------------|-------------------|
| S-1        | Building 1, Lines 1 to 4, plating and anodize rinses               | 34,500      | 27,000     | Regulated, 433.15 |
| S-2        | Building 1, heat treat quench and parts wash                       | 4,800       | 4,500      | Regulated, 433.15 |
| S-3        | Building 1, penetrant inspection wash                              | 2,700       | 2,500      | Regulated, 433.15 |
| S-4        | Building 4, Line 7, cadmium cyanide rinses                         | 11,000      | 8,000      | Regulated, 433.17 |
| S-5        | Building 4, Line 7, zinc-nickel, chromate, cleaner and acid rinses | 23,000      | 18,000     | Regulated, 433.17 |
| S-6        | Non-contact cooling                                                | 16,000      | 0          | Dilution          |
| S-7        | Demineralizer regeneration and backwash                            | 7,500       | 6,000      | Dilution          |
| S-8        | Boiler blowdown                                                    | 2,500       | 2,000      | Dilution          |
| S-9        | Building 4 sanitary (joins after treatment)                        | 2,000       | 0          | Dilution          |
| **Total**  |                                                                    | **104,000** | **68,000** |                   |

Sources: Inspection Report pp. 1-2; Alternatives Report p. 1. Heat treating and testing are listed metal finishing operations in 40 CFR 433.10(a). The four dilution streams are of the kinds named in 40 CFR 403.6(e).

**Table A-2. Cadmium limits at MH-1 (mg/L)**

| **Standard**                                                                | **Daily maximum** | **Monthly average** |
|-----------------------------------------------------------------------------|-------------------|---------------------|
| 40 CFR 433.15, applied to 42,000 gpd now and 34,000 gpd at design           | 0.69              | 0.26                |
| 40 CFR 433.17, applied to 34,000 gpd now and 26,000 gpd at design           | 0.11              | 0.07                |
| Adjusted to MH-1, current flow: \[(Ci x 42,000) + (Ci x 34,000)\] / 104,000 | 0.315             | 0.128               |
| Adjusted to MH-1, design flow: \[(Ci x 34,000) + (Ci x 26,000)\] / 68,000   | 0.387             | 0.157               |
| District local limit (Rule 5.06)                                            | 0.30              | none                |
| **Final Limit**                                                             | **0.30**          | **0.157**           |

For the other metals and total toxic organics, 433.15 and 433.17 are the same, so the adjustment is the federal limit times 76,000/104,000 (Table 3, Column A) or 60,000/68,000 (Table 3, Column B, and Table 5).

**Table A-3. Cadmium capacity at Wolf Creek (pounds per day, monthly average)**

| **Item**                                                              | **lb/day** |
|-----------------------------------------------------------------------|------------|
| MAHL: 39 mg/kg x 15.0 dry tons/day x 2,000 / 1,000,000 / 0.70 removal | 1.671      |
| 90 percent of MAHL                                                    | 1.504      |
| All other sources at permitted allocations                            | 1.05       |
| Available to Respondent                                               | 0.454      |
| Available to Respondent with the 10 percent reserve released          | 0.621      |

**Table A-4. Basis of the Interim Cadmium Limits (pounds per day)**

| **Item**                                                                    | **lb/day**  | **Use**                                           |
|-----------------------------------------------------------------------------|-------------|---------------------------------------------------|
| Average, existing treatment (26 daily values, July 14 to December 16, 2025) | 0.564       | Compared with 0.621: reserve needed in March 2026 |
| 99th percentile day, existing treatment                                     | 0.976       | Daily maximum, March 2026: 0.98                   |
| Average with Concentrated Cadmium Rinses hauled (less 40 percent)           | 0.339       | Compared with 0.454: no reserve needed            |
| 99th percentile day with Concentrated Cadmium Rinses hauled                 | 0.586       | Daily maximum from April 1, 2026: 0.59            |

… (the rest is in the original file)

## Cover\_Memo\_to\_S\_Carlson.docx

[Open the file](output/Cover_Memo_to_S_Carlson.docx) · Word document, 41 KB

**MEMO**

**To:** Sven Carlson, Deputy General Counsel **From:** Leilani Franklin, Industrial Pretreatment **Cc:** Donna Ray

**Date:** January 23, 2026 **Re:** Keowee (KST) consent order AOC-2026-02: what changed and what to defend

The technical sections are ready to drop into your shell. They depart from the December 18 term sheet because, as written, it would let KST send Wolf Creek more than twice the cadmium our Rules allow, and would commit KST to a system whose own guarantee misses the federal limit. A lawful schedule still exists. It depends on KST ordering its main equipment by June 1 and tying it in during the December holiday shutdown.

**What changed from the term sheet**

| **Item**            | **Term sheet**             | **Draft order**                                                                                                                                          | **Why**                                                                                                                |
|---------------------|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| **3 Work**          | Alternative A              | KST picks the system; the vendor must guarantee our limits (¶36.2)                                                                                       | Alternative A guarantees a 0.20 mg/L monthly average. The limit is 0.157. Alternative B guarantees 0.06.               |
| **4 Finish**        | Dec 31, 2026               | March 1, 2027 (¶55)                                                                                                                                      | B needs a 12-day shutdown (Dec 19 to Jan 3), then 45 days to settle. Our Rules stop at March 2, 2027.                  |
| **5 Interim limit** | 1.2 mg/L, daily only       | From April: 0.45 lb/day monthly average, 0.59 daily maximum, about 0.52 and 0.68 mg/L (Table 2). March is looser because hauling takes 30 days to start. | The plant has less room for cadmium than in 2019. The farms' limit is a monthly average, so the order needs one too.   |
| **6 Effect**        | Treated as in compliance   | Not compliance (¶56)                                                                                                                                     | The District cannot waive a federal standard. You could offer no stipulated cadmium penalties while KST meets Table 2. |
| **7 Sampling**      | Weekly composite           | Cadmium twice weekly on varied days; cyanide by grab at the treatment tank (Table 6)                                                                     | KST samples only on Tuesdays and takes cyanide from the wrong bottle, after dilution.                                  |
| **8 Final limits**  | Permit limits              | Table 5, plus cyanide at the tank (Table 4)                                                                                                              | The Permit used the wrong federal category for Line 7 and ignored dilution.                                            |
| **10 Ending**       | KST certifies installation | Six straight months of meeting limits (Table 7)                                                                                                          | Installed is not the same as working.                                                                                  |

**What you will have to defend**

**1. Line 7 is a "new source" (¶¶11-13). Everything else turns on this.** Building 4 went up in 2019-2021 with its own plating line, utilities, dock and lab, and it runs when Building 1 is dark. That puts it under a federal cadmium limit about a quarter of the one in the Permit. Expect Hawkins to say the buildings share a treatment plant, boiler and staff, that both do metal finishing, and that our own 2022 permit called Line 7 a modification. The answer: the federal test asks whether the production processes are independent, not whether the drains meet, and the Permit itself says federal standards apply whether or not it lists them. **If we lose this point, the monthly limit becomes 0.229 mg/L and Alternative A's guarantee passes.** Please form your own view of 40 CFR 403.3(m) before February 3.

**2. The 0.157 mg/L monthly limit (¶16).** Federal limits apply to process water. At MH-1 more than a quarter of the flow is cooling, boiler, demineralizer and restroom water, so the limit must come down to match. KST's engineer, Mr. Bergstrom, counted demineralizer water as process water; the federal rule names it as dilution. His way gives 0.162, so Alternative A still misses. He may also cite bench tests averaging 0.14. Those ranged up to 0.29, and the guarantee is 0.20. The figure assumes KST removes its cooling water from the sewer as planned; at today's flows it would be 0.128.

**3. The interim limit (¶¶24-26).** Donna's December check was right against the 2019 evaluation. Since November 2024 the plant makes a third less biosolids, so the same cadmium ends up more concentrated. At a steady 1.2 mg/L, with other users at their permitted loads, the biosolids would reach about 49 mg/kg against a limit of 39. Growers could refuse it, and Guadalupe has no landfill before spring 2027. The limit assumes KST hauls its strongest rinse, at \$38,000 a month. KST should then average about 0.34 lb/day. Roughly 1 day in 25 could still exceed 0.59. You could go to 0.62 but no higher: above that, one bad day could exceed the plant's full capacity. We apply the 90 percent rule to monthly averages, because the farm limit and the other users' allocations are monthly; a stricter reader could apply it to each day.

**4. Cyanide is new to KST (¶¶21-22).** Our November samples at the treatment tank averaged 2.75 and 2.95 mg/L against a daily limit of 1.20. We have issued no notice on this. The fix costs \$68,000 and is due May 18, with limits from June 1. I set no interim limit because we have only two days of valid data.

**5. No MetBind (¶40).** KST wants this chemical as its low-cost bridge, and Alternative A uses it permanently. In KST's trial, 12 to 30 mg/L passed through unreacted. Chemicals of this type can harm fish and the bacteria that remove ammonia. March is when those bacteria are slowest, and April is our annual toxicity test. We have no safety data on it in the file, so the order puts the burden on KST to show it is safe.

**6. The schedule (Table 1).** March 1, 2027 is a date for our enforcement, not an extension of federal law. Line 7 was due to meet the federal limit within 90 days of starting up in 2021 (40 CFR 403.6(b)), and no order of ours can change that. KST must order the main equipment before we approve final plans, at its own risk (¶45). Waiting for approval would miss December. There are 12 days of slack. A missed window means finishing about August 26, 2027, which needs a Board resolution; KST would haul all Line 7 cyanide rinse meanwhile (¶41).

**Where you have room**

**Can give:** the March interim limit through April 30 (60 days, the most the Rules allow); two more weeks on cyanide; any system that meets Table 5. **Cannot give:** the 0.157 and 0.45 figures, ¶56, or a finish after March 2, 2027 without the Board.

**Needed before February 3**

• **You, ¶4(a).** Your shell starts the order on the day the General Manager signs. If that is the last week of February, 365 days runs out before March 1, 2027. Please fix the Effective Date at March 2, 2026.

• **You, penalties.** The term sheet's \$48,500 does not mention cyanide or the corrected cadmium limit. Whether to revisit it or reserve those claims is your call. Against the corrected limit, all 12 months of 2025 exceed the monthly average, not 8. KST also meets the federal test for significant noncompliance, which means annual publication. Section VIII should say how a monthly-average violation counts.

• **General Manager.** Signing releases the plant's 10 percent cadmium reserve for March (¶52). Please make sure the General Manager knows. If every other user also ran at its full permit, March biosolids would sit right at 39; at 2025 actual loads it would be about 35.

• **Donna.** We owe KST action on the cyanide plans by May 14 and quick comments on the process package due May 26. The Permit must be modified to match. I suggest telling Ohio EPA, which oversees our program, about the Line 7 reclassification before the order is public. The February 19 Board item should mention the December risk.

• **KST, by phone before the draft lands.** Alternative B costs \$1.28 million more, and Miguel asked for a clear reason to take to his board: Alternative A's guarantee does not meet the federal limit for Line 7. Ask him to start hauling early, because at today's performance KST has about a 1 in 5 chance of missing the March average. Ask too whether the counterflow rinses can be in by January 4; that date is my assumption.

• **Cite-check.** The federal figures (40 CFR 403 and 433) are not in our folder. I worked from the regulations as I know them, so please have every citation and figure checked against the current CFR. The workbook's Trace sheet shows where each number in the order comes from.
