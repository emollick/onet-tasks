# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Q26-0147\_Internal\_Workbook.xlsx

[Open the file](output/Q26-0147_Internal_Workbook.xlsx) · Excel workbook, 148 KB

**Sheet: Summary**

| Q26-0147 Rev 0: Ocmulgee RFQ OPC-26-0417, No. 4 Power Boiler control valves |   |   |   |
|---|---|---|---|
| Kirkwood internal. Every figure here is a live formula to the tabs behind it. |   |   |   |
|   | Base bid: order May 1 to June 18 | Order in hand by April 28 | Note |
| Valves, 12 tags, 14 valves | 163510 | 156465 | Sell |
| Freight, at cost | 3900 | 3900 |   |
| PACKAGE TOTAL DELIVERED MACON | 167410 | 160365 | Tax not included |
| Difference, early order |   | -7045 |   |
| Factory cost, valves | 118485 | 113382 | Project multipliers and surcharge |
| Gross profit, \$ | 45025.5 | 43082.7 |   |
| Gross margin, freight out | 0.2754 | 0.2754 | Floor 25% |
| Category A list | 160360 | 153455 | Must be \$145,000 on one order |
| Room over the \$145,000 | 15360.5 | 8455 | Dropping one large valve can lose the project multipliers |
| Margin if multipliers fell to standard at these prices | 0.2362 | 0.2361 | Why the quote is all tags, one order |
| Options, not in the total |   |   |   |
| FV-4101 start-up valve, each | 8840 | 8460 | Recommended to the buyer |
| Warranty extension 24/30 months | 4115 |   | Base package only |
| Spare kits, 14, at list | 3974 | 3793 |   |
| Cash |   |   |   |
| Available on the line | 74000 |   | Lisa's note less reserve |
| Down payment asked, one third | 55803.3 | 53455 | Invoiced with the order |
| Factory down payment | 35545.4 | 34014.7 | Due before release |
| Lowest point, offered terms, usual lateness | -28258.5 |   |   |
| Lowest point, offered terms, balance very late | -66581.2 |   | Every factory bill paid before any shipment money arrives |
| Lowest point, same and all options taken | -72165.9 |   |   |
| Lowest point under PT-7 as written | -122385 |   | Does not fit |
| Evaluation charge on our terms | 3962.23 |   | What RFQ s.4 adds to us |
| Checks |   |   |   |
| Job margin at or over floor | OK | OK |   |
| Category A list over \$145,000 | OK | OK |   |
| Every quoted actuator covers shutoff | OK |   |   |
| Every quoted valve passes screening | OK |   | 12 tags |
| Offered terms stay inside the line | OK |   | All three offered cases |
| Order by this date to make October 2 | 2026-06-05 |   | Lot 2, 16 weeks + 1 week transit |

**Sheet: Sizing**

| Sizing: valves quoted, every stated condition |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ISA-75.01.01 with pipe reducer effect (Fp, FLP, xTP) at the required Cv. Nominal pipe and body bores. Spec 15120 2.1: travel 80% max at maximum flow, 10% min at minimum flow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LIQUIDS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Condition | Valve key | Flow | Units | P1, psig | P2, psig | SG | Pv, psia | Pc, psia | Body d, in | Inlet pipe, in | Outlet pipe, in | FL | Kc | gpm |
| FV-4101 | Minimum | H200 3 STD 136 | 70000 | lb/h | 1125 | 668 | 0.951 | 25 | 3208 | 3 | 6 | 6 | 0.85 | 0.68 | 147.214 |
| FV-4101 | Normal | H200 3 STD 136 | 210000 | lb/h | 961 | 720 | 0.951 | 25 | 3208 | 3 | 6 | 6 | 0.85 | 0.68 | 441.64 |
| FV-4101 | Maximum | H200 3 STD 136 | 260000 | lb/h | 876 | 762 | 0.95 | 25 | 3208 | 3 | 6 | 6 | 0.85 | 0.68 | 547.368 |
| FV-4105A/B | Minimum | H200 2 AC3 11.5 | 60 | gpm | 1120 | 35 | 0.951 | 25 | 3208 | 2 | 3 | 3 | 0.97 | 1 | 60 |
| FV-4105A/B | Normal | H200 2 AC3 11.5 | 160 | gpm | 1110 | 35 | 0.951 | 25 | 3208 | 2 | 3 | 3 | 0.97 | 1 | 160 |
| FV-4105A/B | Maximum | H200 2 AC3 11.5 | 175 | gpm | 1105 | 36 | 0.951 | 25 | 3208 | 2 | 3 | 3 | 0.97 | 1 | 175 |
| AV-4115 | Minimum | H210 1 FL 4 | 2000 | lb/h | 640 | 50 | 0.788 | 654.5 | 3208 | 1 | 1.5 | 2 | 0.82 | n/a | 5.0761 |
| AV-4115 | Normal | H210 1 FL 4 | 5000 | lb/h | 640 | 50 | 0.788 | 654.5 | 3208 | 1 | 1.5 | 2 | 0.82 | n/a | 12.6904 |
| AV-4115 | Maximum | H210 1 FL 4 | 10000 | lb/h | 640 | 50 | 0.788 | 654.5 | 3208 | 1 | 1.5 | 2 | 0.82 | n/a | 25.3807 |
| TV-4121 | Minimum | H100 1 STD 4 | 9.5 | gpm | 1080 | 360 | 0.951 | 25 | 3208 | 1 | 1.5 | 1.5 | 0.87 | 0.7 | 9.5 |
| TV-4121 | Normal | H100 1 STD 4 | 21 | gpm | 960 | 360 | 0.951 | 25 | 3208 | 1 | 1.5 | 1.5 | 0.87 | 0.7 | 21 |
| TV-4121 | Maximum | H100 1 STD 4 | 32 | gpm | 905 | 360 | 0.951 | 25 | 3208 | 1 | 1.5 | 1.5 | 0.87 | 0.7 | 32 |
| LV-4140 | Minimum | H200 3 STD 136 | 60 | gpm | 108 | 30 | 0.997 | 0.6 | 3208 | 3 | 4 | 4 | 0.85 | 0.68 | 60 |
| LV-4140 | Normal | H200 3 STD 136 | 250 | gpm | 102 | 30 | 0.997 | 0.6 | 3208 | 3 | 4 | 4 | 0.85 | 0.68 | 250 |
| LV-4140 | Maximum | H200 3 STD 136 | 410 | gpm | 95 | 30 | 0.997 | 0.6 | 3208 | 3 | 4 | 4 | 0.85 | 0.68 | 410 |
| LV-4160 | Minimum | H200 4 STD 224 | 60 | gpm | 56 | 30 | 0.962 | 12.8 | 3208 | 4 | 4 | 4 | 0.85 | 0.68 | 60 |
| LV-4160 | Normal | H200 4 STD 224 | 180 | gpm | 52 | 30 | 0.962 | 12.8 | 3208 | 4 | 4 | 4 | 0.85 | 0.68 | 180 |
| LV-4160 | Maximum | H200 4 STD 224 | 290 | gpm | 48 | 30 | 0.962 | 12.8 | 3208 | 4 | 4 | 4 | 0.85 | 0.68 | 290 |
| TV-4170A/B | Minimum | H100 1.5 STD 25 | 12 | gpm | 62 | 38 | 0.997 | 0.6 | 3208 | 1.5 | 2 | 2 | 0.87 | 0.7 | 12 |
| TV-4170A/B | Normal | H100 1.5 STD 25 | 30 | gpm | 58 | 38 | 0.997 | 0.6 | 3208 | 1.5 | 2 | 2 | 0.87 | 0.7 | 30 |
| TV-4170A/B | Maximum | H100 1.5 STD 25 | 45 | gpm | 55 | 36 | 0.997 | 0.6 | 3208 | 1.5 | 2 | 2 | 0.87 | 0.7 | 45 |
| FV-4101S | Cold fill | H100 1 AC3 4 | 8000 | lb/h | 1200 | 15 | 0.951 | 25 | 3208 | 1 | 2 | 2 | 0.97 | 1 | 16.8244 |
| FV-4101S | Warm-up | H100 1 AC3 4 | 18000 | lb/h | 1190 | 60 | 0.951 | 25 | 3208 | 1 | 2 | 2 | 0.97 | 1 | 37.8549 |
| FV-4101S | Pressure raise | H100 1 AC3 4 | 30000 | lb/h | 1175 | 500 | 0.951 | 25 | 3208 | 1 | 2 | 2 | 0.97 | 1 | 63.0915 |
| FV-4101 AS SCHEDULED, AT THE START-UP STEPS IN DB-4-102 SECTION 5. This is why one valve cannot do the job. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FV-4101 | Cold fill | H200 3 STD 136 | 8000 | lb/h | 1200 | 15 | 0.951 | 25 | 3208 | 3 | 6 | 6 | 0.85 | 0.68 | 16.8244 |
| FV-4101 | Warm-up | H200 3 STD 136 | 18000 | lb/h | 1190 | 60 | 0.951 | 25 | 3208 | 3 | 6 | 6 | 0.85 | 0.68 | 37.8549 |
| FV-4101 | Pressure raise | H200 3 STD 136 | 30000 | lb/h | 1175 | 500 | 0.951 | 25 | 3208 | 3 | 6 | 6 | 0.85 | 0.68 | 63.0915 |
| FV-4101 | Handover, interp. | H200 3 STD 136 | 50000 | lb/h | 1150 | 584 | 0.951 | 25 | 3208 | 3 | 6 | 6 | 0.85 | 0.68 | 105.153 |
| FV-4101S | Handover, interp. | H100 1 AC3 4 | 45000 | lb/h | 1156 | 563 | 0.951 | 25 | 3208 | 1 | 2 | 2 | 0.97 | 1 | 94.6372 |
| Handover pressures are straight-line between the 30,000 and 70,000 lb/h steps. The start-up valve is nearly wide open at 45,000 lb/h; FV-4101 reaches 10% travel just below 50,000 lb/h. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STEAM AND GAS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Condition | Valve key | Flow | Units | P1, psig | P2, psig | Density lb/ft3, or gas SG | Inlet T, F | k | Body d, in | Inlet pipe, in | Outlet pipe, in | xT | Fk | P1, psia |
| PV-4120 | Minimum | H200 6 LN2 300 | 30000 | lb/h | 610 | 150 | 0.921 | 750 | 1.3 | 6 | 6 | 10 | 0.78 | 0.9286 | 624.5 |
| PV-4120 | Normal | H200 6 LN2 300 | 65000 | lb/h | 600 | 150 | 0.906 | 750 | 1.3 | 6 | 6 | 10 | 0.78 | 0.9286 | 614.5 |
| PV-4120 | Maximum | H200 6 LN2 300 | 98000 | lb/h | 595 | 150 | 0.898 | 750 | 1.3 | 6 | 6 | 10 | 0.78 | 0.9286 | 609.5 |
| PV-4130 | Minimum | H200 6 LN1 345 | 12000 | lb/h | 152 | 50 | 0.342 | 410 | 1.3 | 6 | 8 | 10 | 0.74 | 0.9286 | 166.5 |
| PV-4130 | Normal | H200 6 LN1 345 | 28000 | lb/h | 150 | 50 | 0.337 | 410 | 1.3 | 6 | 8 | 10 | 0.74 | 0.9286 | 164.5 |
| PV-4130 | Maximum | H200 6 LN1 345 | 43000 | lb/h | 148 | 50 | 0.333 | 410 | 1.3 | 6 | 8 | 10 | 0.74 | 0.9286 | 162.5 |
| PV-4145 | Minimum | H200 6 STD 394 | 3000 | lb/h | 52 | 10 | 0.139 | 365 | 1.3 | 6 | 8 | 10 | 0.7 | 0.9286 | 66.5 |
| PV-4145 | Normal | H200 6 STD 394 | 9000 | lb/h | 50 | 10 | 0.135 | 365 | 1.3 | 6 | 8 | 10 | 0.7 | 0.9286 | 64.5 |
| PV-4145 | Maximum | H200 6 STD 394 | 16500 | lb/h | 48 | 10 | 0.131 | 365 | 1.3 | 6 | 8 | 10 | 0.7 | 0.9286 | 62.5 |
| FV-4150 | Minimum | H200 4 STD 224 | 30000 | SCFH | 64 | 24 | 0.59 | 60 | 1.31 | 4 | 6 | 6 | 0.7 | 0.9357 | 78.5 |
| FV-4150 | Normal | H200 4 STD 224 | 180000 | SCFH | 62 | 28 | 0.59 | 60 | 1.31 | 4 | 6 | 6 | 0.7 | 0.9357 | 76.5 |
| FV-4150 | Maximum | H200 4 STD 224 | 275000 | SCFH | 60 | 32 | 0.59 | 60 | 1.31 | 4 | 6 | 6 | 0.7 | 0.9357 | 74.5 |
| PV-4155 | Minimum | H200 2 LN1 48 | 6000 | lb/h | 605 | 300 | 0.913 | 750 | 1.3 | 2 | 3 | 4 | 0.74 | 0.9286 | 619.5 |
| PV-4155 | Normal | H200 2 LN1 48 | 12000 | lb/h | 600 | 300 | 0.906 | 750 | 1.3 | 2 | 3 | 4 | 0.74 | 0.9286 | 614.5 |
| PV-4155 | Maximum | H200 2 LN1 48 | 18000 | lb/h | 595 | 300 | 0.898 | 750 | 1.3 | 2 | 3 | 4 | 0.74 | 0.9286 | 609.5 |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Natural gas: flow formula in SCFH at 60 F, compressibility taken as 1.0 (slightly conservative). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AV-4115: boiler water enters at its boiling point, so flow is choked on the choked dP, not on the full 590 psi. Outlet (64.5 psia) is below vapor pressure (654.5 psia): it flashes whatever trim is used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FV-4105: dP sits 3% under the AC3 cavitation limit at maximum flow. FV-4101S at cold fill: 1,185 psi against 1,189.5 psi. It works, but there is nothing spare if the mill runs the pump with higher suction pressure. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Travel below 10% is shown pro rata to the 10% point and is an indication only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Screening**

| Size and trim screening: what was looked at and why it was dropped |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same equations as Sizing. First line for each tag is the valve quoted. Tests: travel 80% max / 10% min, cavitation and trim limit, noise 85 dBA, body outlet Mach 0.3, body at least half the smaller line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Candidate | Cv req'd, max | Travel at max, % | Cv req'd, min | Travel at min, % | Cavitation / trim limit, max | Cavitation / trim limit, min | Factory trim noise, dBA | Body outlet velocity, ft/s | Outlet Mach | Body vs half line | RESULT | List, body + trim, \$ | Quoted? | Comment |
| FV-4101 | H200 3 STD 136 | 50.6925 | 74.2749 | 6.7173 | 22.6923 | OK | OK | n/a | n/a | n/a | OK | Pass | 7240 | Yes | Quoted for 70,000 lb/h and up. See Sizing for the start-up steps. |
| FV-4101 | H200 4 STD 224 | 50.0943 | 61.4641 | 6.7158 | 10.3013 | OK | OK | n/a | n/a | n/a | OK | Pass | 10880 |   | Works on the data sheet but barely off the 10% stop at minimum; bigger and dearer for nothing. |
| FV-4101 | H200 3 AC1 66 | 50.6925 | 76.8068 | 6.7173 | 10.1777 | OK | OK | n/a | n/a | n/a | OK | Pass | 10500 |   | Passes the data sheet, but is linear not equal %, dearer, and 1,185 psi at cold fill is over its 750 psi limit. Does not solve start-up. |
| FV-4101 | H200 4 AC3 52 | 50.0943 | 96.3351 | 6.7158 | 12.9151 | OK | OK | n/a | n/a | n/a | OK | Fail | 27580 |   | Out of travel at full load. |
| FV-4101 | H200 6 AC3 98 | 49.9677 | 50.9874 | 6.7155 | 6.8526 | OK | OK | n/a | n/a | n/a | OK | Fail | 49300 |   | Under 10% at minimum steaming; 0.5% travel at cold fill. No single valve covers 8,000 to 260,000 lb/h. |
| FV-4105A/B | H200 2 AC3 11.5 | 5.3188 | 46.2506 | 1.8098 | 15.7375 | OK | OK | n/a | n/a | n/a | OK | Pass | 11540 | Yes | Quoted. |
| FV-4105A/B | H200 2 AC1 28 | 5.5476 | 19.8128 | 1.8877 | 6.7416 | OVER TRIM LIMIT | OVER TRIM LIMIT | n/a | n/a | n/a | OK | Fail | 6870 |   | 1,069 psi drop is over the 750 psi trim limit. |
| FV-4105A/B | H200 3 AC3 28 | 5.3141 | 18.9789 | 1.8096 | 6.463 | OK | OK | n/a | n/a | n/a | OK | Fail | 18140 |   | Under 10% at minimum flow. |
| AV-4115 | H210 1 FL 4 | 2.6388 | 65.9708 | 0.5265 | 13.1626 | FLASHING | FLASHING | n/a | n/a | n/a | OK | Pass | 5940 | Yes | Quoted. H210 is the only Hallenbeck trim for flashing service. |
| AV-4115 | H210 1 FL 1.6 | 2.6388 | 164.927 | 0.5265 | 32.9064 | FLASHING | FLASHING | n/a | n/a | n/a | OK | Fail | 5940 |   | Too small. |
| AV-4115 | H210 1 FL 8 | 2.6388 | 32.9854 | 0.5265 | 6.5813 | FLASHING | FLASHING | n/a | n/a | n/a | OK | Fail | 5940 |   | Under 10% at minimum. |
| PV-4120 | H200 6 LN2 300 | 116.636 | 38.8788 | 34.8303 | 11.6101 | n/a | n/a | 82 | 584.728 | 0.286 | OK | Pass | 31150 | Yes | Quoted. |
| PV-4120 | H200 4 LN2 172 | 118.927 | 69.3686 | 34.8919 | 20.286 | n/a | n/a | 83 | 1315.64 | 0.6436 | OK | Fail | 16780 |   | Passes Cv, travel and trim noise, but the body outlet runs at Mach 0.6. Factory noise run excludes the outlet. This is the size on the schedule. |
| PV-4120 | H200 8 LN2 505 | 116.355 | 23.0108 | 34.8229 | 6.8956 | n/a | n/a | 81 | 328.91 | 0.1609 | OK | Fail | 51000 |   | Under 10% at minimum. |
| PV-4120 | H200 6 LN1 345 | 119.747 | 34.6315 | 35.7593 | 10.365 | n/a | n/a | 89 | 584.728 | 0.286 | OK | Fail | 25250 |   | 89 dBA. |
| TV-4121 | H100 1 STD 4 | 1.3373 | 71.6499 | 0.3453 | 36.9574 | OK | OK | n/a | n/a | n/a | OK | Pass | 2480 | Yes | Quoted. |
| TV-4121 | H100 1 STD 1.6 | 1.3373 | 94.949 | 0.3453 | 60.642 | OK | OK | n/a | n/a | n/a | OK | Fail | 2480 |   | Over 80% at maximum. |
| TV-4121 | H100 1 STD 10 | 1.3373 | 48.3997 | 0.3453 | 13.4945 | OK | OK | n/a | n/a | n/a | OK | Pass | 2480 |   | Also works, but sits lower in travel; Cv 4 has better range. |
| PV-4130 | H200 6 LN1 345 | 169.073 | 49.1391 | 45.6887 | 13.2431 | n/a | n/a | 83 | 470.061 | 0.2713 | OK | Pass | 18400 | Yes | Quoted. 410 F takes graphite packing. |
| PV-4130 | H200 4 LN1 192 | 176.52 | 91.8524 | 45.841 | 23.8755 | n/a | n/a | 84 | 1057.64 | 0.6104 | OK | Fail | 10470 |   | Over 80% at maximum. |
| PV-4130 | H200 8 LN1 590 | 168.088 | 28.4894 | 45.6688 | 7.7405 | n/a | n/a | 82 | 264.409 | 0.1526 | OK | Fail | 30100 |   | Under 10% at minimum. |
| PV-4130 | H200 6 STD 394 | 173.189 | 78.8256 | 46.8205 | 45.0669 | n/a | n/a | 94 | 470.061 | 0.2713 | OK | Fail | 14050 |   | 94 dBA. |
| LV-4140 | H200 3 STD 136 | 51.038 | 74.4467 | 6.7841 | 22.9266 | OK | OK | n/a | n/a | n/a | OK | Pass | 6725 | Yes | Quoted. |
| LV-4140 | H200 2 STD 59.7 | 54.5189 | 97.3155 | 6.7927 | 43.966 | OK | OK | n/a | n/a | n/a | OK | Fail | 4620 |   | Over 80% at maximum. |
| LV-4140 | H200 4 STD 224 | 50.7779 | 61.768 | 6.7835 | 10.514 | OK | OK | n/a | n/a | n/a | OK | Pass | 9650 |   | Also works, dearer, and close to the 10% stop at minimum. |
| PV-4145 | H200 6 STD 394 | 170.754 | 78.4059 | 29.0163 | 32.8822 | n/a | n/a | 82 | 462.371 | 0.2704 | OK | Pass | 12400 | Yes | Quoted. Standard trim meets the noise limit; LN1 not needed. |
| PV-4145 | H200 4 STD 224 | 177.934 | 93.6895 | 29.0523 | 47.4294 | n/a | n/a | 84 | 1040.34 | 0.6085 | OK | Fail | 7150 |   | Over 80% at maximum. |
| PV-4145 | H200 8 STD 818 | 169.76 | 59.7745 | 29.0112 | 14.1476 | n/a | n/a | 81 | 260.084 | 0.1521 | OK | Pass | 19800 |   | Also works, but dearer and needs no more capacity. |
| FV-4150 | H200 4 STD 224 | 96.8678 | 78.4305 | 9.3072 | 18.4504 | n/a | n/a | 83 | 276.624 | 0.1966 | OK | Pass | 7150 | Yes | Quoted. Close to 80% (79.7% if Fp is taken at rated Cv), still inside. |
| FV-4150 | H200 3 STD 136 | 100.648 | 91.9654 | 9.3106 | 31.2158 | n/a | n/a | 86 | 491.776 | 0.3494 | OK | Fail | 4980 |   | Over 80% at maximum. |
| FV-4150 | H200 6 STD 394 | 95.8564 | 63.3981 | 9.3062 | 7.954 | n/a | n/a | 82 | 122.944 | 0.0874 | OK | Fail | 12400 |   | Under 10% at minimum. |
| PV-4155 | H200 2 LN1 48 | 23.0859 | 48.0956 | 7.4714 | 15.5654 | n/a | n/a | 84 | 512.958 | 0.2491 | OK | Pass | 5840 | Yes | Quoted. |
| PV-4155 | H200 2 STD 59.7 | 23.4983 | 75.6799 | 7.6078 | 46.9516 | n/a | n/a | 96 | 512.958 | 0.2491 | OK | Fail | 4690 |   | 96 dBA. |
| PV-4155 | H200 3 LN1 112 | 22.8317 | 20.3855 | 7.4624 | 6.6629 | n/a | n/a | 83 | 227.981 | 0.1107 | OK | Fail | 8960 |   | Under 10% at minimum. |
| LV-4160 | H200 4 STD 224 | 67.0424 | 68.9966 | 11.5412 | 23.7047 | OK | OK | n/a | n/a | n/a | OK | Pass | 7150 | Yes | Quoted. Schedule shows 3 in. |
| LV-4160 | H200 3 STD 136 | 67.6398 | 81.8254 | 11.5443 | 36.534 | OK | OK | n/a | n/a | n/a | OK | Fail | 4980 |   | Scheduled size: 82% at maximum, over the 80% limit. |
| TV-4170A/B | H100 1.5 STD 25 | 10.3431 | 77.12 | 2.4463 | 40.4894 | OK | OK | n/a | n/a | n/a | OK | Pass | 2760 | Yes | Quoted. |
| TV-4170A/B | H100 1.5 STD 10 | 10.3431 | 103.43 | 2.4463 | 63.5628 | OK | OK | n/a | n/a | n/a | OK | Fail | 2760 |   | Out of capacity. |
| TV-4170A/B | H200 2 STD 59.7 | 10.3082 | 54.6015 | 2.4458 | 18.0454 | OK | OK | n/a | n/a | n/a | OK | Pass | 3420 |   | Also works, but dearer. |
| Outlet velocity uses downstream temperature at constant enthalpy from steam tables (about 705 F for PV-4120, 377 F PV-4130, 355 F PV-4145, 722 F PV-4155), ideal-gas volume, and nominal bore. Natural gas taken as 60 F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mach 0.3 is the limit up to which IEC 60534-8-3 trim noise can be taken as the valve noise. Above it the body outlet adds its own noise and has to be calculated; the factory did not run it (HX-26-1183 s.5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Actuators**

| Actuator shutoff check |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spec 15120 2.5: shut off against the highest upstream pressure with 0 psig downstream, 60 psig air. Ratings from HC-200 section 7. |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Actuator table row | Fails | Seat class | Shutoff dP, psi | Set by | Quoted | Rating, psi | Spare, psi | Next size down | Its rating, psi | Would it do? | Comment |
| FV-4101 | FO H200 3 4 | FO | IV | 1210.87 | Feed pump shutoff + full suction (DB s.4) | A70 | 1440 | 229.125 | A50 | 1150 | No | A50 is 61 psi short once suction pressure is added. |
| FV-4105A/B | FO H200 2 5 | FO | V | 1210.87 | Feed pump shutoff + full suction (DB s.4) | A70 | 1440 | 229.125 | A50 | 1130 | No | Quoted fail OPEN, not closed as scheduled. A50 is short either way. |
| AV-4115 | FC H210 1 all trims 5 | FC | V | 725 | Drum safety valves (DB s.3) | A50 | 1310 | 585 | A30 | 610 | No | A30 is short of the 725 psig drum relief setting. |
| PV-4120 | FC H200 6 4 | FC | IV | 700 | Header safety valve PSV-4102 (DB s.3) | A70 | 880 | 180 | A50 | 330 | No | 700 psig header relief, not 600 normal. |
| TV-4121 | FC H100 1 Cv 4 and under 5 | FC | V | 1210.87 | Feed pump shutoff + full suction (DB s.4) | A50 | 1440 | 229.125 | A30 | 780 | No | Fed from the same pumps, so same shutoff pressure. |
| PV-4130 | FC H200 6 4 | FC | IV | 185 | PSV-4122 (DB s.3) | A50 | 330 | 145 | A30 | - | No |   |
| LV-4140 | FO H200 3 4 | FO | IV | 135 | Pump DP-41 shutoff (DB s.3) | A30 | 550 | 415 | smallest |   |   |   |
| PV-4145 | FC H200 6 4 | FC | IV | 75 | PSV-4132 (DB s.3) | A50 | 330 | 255 | A30 | - | No |   |
| FV-4150 | FC H200 4 6 | FC | VI | 80 | Station relief valve / pump shutoff (DB s.3) | A30 | 205 | 125 | smallest |   |   | Soft seat, Class VI. |
| PV-4155 | FC H200 2 5 | FC | V | 700 | Header safety valve PSV-4102 (DB s.3) | A50 | 980 | 280 | A30 | 420 | No | A30 is far short at Class V. |
| LV-4160 | FO H200 4 4 | FO | IV | 80 | Station relief valve / pump shutoff (DB s.3) | A30 | 330 | 250 | smallest |   |   |   |
| TV-4170A/B | FO H100 1.5 Cv 25 4 | FO | IV | 85 | Pump shutoff (DB s.3) | A30 | 205 | 120 | smallest |   |   |   |
| FV-4101S | FC H100 1 Cv 4 and under 5 | FC | V | 1210.87 | Feed pump shutoff + full suction (DB s.4) | A50 | 1440 | 229.125 | A30 | 780 | No | Option valve. |
| FV-4105, if fail closed | FC H200 2 5 | FC | V | 1210.87 | Feed pump shutoff + full suction (DB s.4) | A70 | 1440 | 229.125 | A50 | 980 | No | For reference: scheduled action takes the same actuator at the same price. |

**Sheet: Price**

| Cost and sell build-up by tag |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cost = list x multiplier, plus surcharge on A and B. Sell = cost / (1 - target margin) by category, added and rounded up to the next \$5. May book = present book x 1.045. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | List each, present book |   |   | Net cost each, present book |   |   |   | Present book: order in hand by April 28 |   |   |   |   |
| Item | Tag | Qty | Lot | A | B | C | A incl. surcharge | B incl. surcharge | C | Cost each | Sell before rounding | UNIT, \$ | EXTENDED, \$ | Cost ext., \$ | Gross margin |
| 1 | FV-4101 | 1 | 1 | 13910 | 0 | 2032 | 6649.26 | 0 | 1422.4 | 8071.66 | 11058.7 | 11060 | 11060 | 8071.66 | 0.2702 |
| 2 | FV-4105A/B | 2 | 2 | 9250 | 6850 | 3124 | 4421.69 | 3943.41 | 2186.8 | 10551.9 | 14743.9 | 14745 | 29490 | 21103.8 | 0.2844 |
| 3 | AV-4115 | 1 | 2 | 2620 | 5940 | 2712 | 1252.41 | 3419.54 | 1898.4 | 6570.35 | 9202.04 | 9205 | 9205 | 6570.35 | 0.2862 |
| 4 | PV-4120 | 1 | 2 | 29950 | 10250 | 2617 | 14316.7 | 5900.72 | 1831.9 | 22049.3 | 30910.4 | 30915 | 30915 | 22049.3 | 0.2868 |
| 5 | TV-4121 | 1 | 1 | 5560 | 0 | 2539 | 2657.79 | 0 | 1777.3 | 4435.09 | 5969.97 | 5970 | 5970 | 4435.09 | 0.2571 |
| 6 | PV-4130 | 1 | 1 | 22080 | 0 | 2032 | 10554.7 | 0 | 1422.4 | 11977.1 | 16482.9 | 16485 | 16485 | 11977.1 | 0.2735 |
| 7 | LV-4140 | 1 | 1 | 9055 | 0 | 1867 | 4328.47 | 0 | 1306.9 | 5635.37 | 7687.28 | 7690 | 7690 | 5635.37 | 0.2672 |
| 8 | PV-4145 | 1 | 1 | 14880 | 0 | 1867 | 7112.94 | 0 | 1306.9 | 8419.84 | 11554.6 | 11555 | 11555 | 8419.84 | 0.2713 |
| 9 | FV-4150 | 1 | 1 | 9460 | 0 | 2959 | 4522.07 | 0 | 2071.3 | 6593.37 | 8936.16 | 8940 | 8940 | 6593.37 | 0.2625 |
| 10 | PV-4155 | 1 | 1 | 9700 | 0 | 2127 | 4636.79 | 0 | 1488.9 | 6125.69 | 8348.84 | 8350 | 8350 | 6125.69 | 0.2664 |
| 11 | LV-4160 | 1 | 1 | 8840 | 0 | 1867 | 4225.7 | 0 | 1306.9 | 5532.6 | 7544.54 | 7545 | 7545 | 5532.6 | 0.2667 |
| 12 | TV-4170A/B | 2 | 1 | 4450 | 0 | 1867 | 2127.19 | 0 | 1306.9 | 3434.09 | 4629.94 | 4630 | 9260 | 6868.18 | 0.2583 |
|   | Valves, 14 | 14 |   | 153455 | 29890 | 32601 |   |   |   |   |   |   | 156465 | 113382 | 0.2754 |
|   | Freight |   |   |   |   |   |   |   |   |   |   |   | 3900 | 3900 |   |
|   | PACKAGE TOTAL |   |   |   |   |   |   |   |   |   |   |   | 160365 | 117282 |   |
|   | (Row of list totals above is extended by quantity.) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | OPTION, not in the total: FV-4101 start-up valve |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opt | FV-4101S | 1 | 2 | 5220 | 3640 | 2127 | 2495.26 | 2095.48 | 1488.9 | 6079.64 | 8456.07 | 8460 | 8460 | 6079.64 | 0.2814 |

… (more columns in the original file)

**Sheet: Cost lines**

| List build-up, line by line |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One row per priced item. List and category are looked up from the Price book tab. |   |   |   |   |   |   |
| Tag | Qty | Price book key | List each, \$ | Category | Extended list, \$ | Why it is here |
| FV-4101 | 1 | H200 3 CL600 WCB | 7240 | A | 7240 | Body |
| FV-4101 | 1 | Stellite 3 | 1180 | A | 1180 | Drop over 150 psi, Spec 2.3 |
| FV-4101 | 1 | A70 | 4150 | A | 4150 | Shutoff, Spec 2.5 |
| FV-4101 | 1 | A70 handwheel | 1340 | A | 1340 | Schedule |
| FV-4101 | 1 | Digital positioner, HART, with position feedback | 1485 | C | 1485 | Spec 2.7 |
| FV-4101 | 1 | Filter regulator with gauge | 168 | C | 168 | Spec 2.7 |
| FV-4101 | 1 | 316 stainless tubing and fittings | 214 | C | 214 | Spec 2.7 |
| FV-4101 | 1 | Certified material test report, body and bonnet | 165 | C | 165 | Class 300 and up, Spec 3.3 |
| FV-4105A/B | 2 | H200 2 CL600 WCB | 4690 | A | 9380 | Body |
| FV-4105A/B | 2 | AC3 2 | 6850 | B | 13700 | Cavitation, Spec 2.3 |
| FV-4105A/B | 2 | Class V 2 | 410 | A | 820 | Schedule |
| FV-4105A/B | 2 | A70 | 4150 | A | 8300 | Shutoff, Spec 2.5 |
| FV-4105A/B | 2 | Digital positioner, HART, with position feedback | 1485 | C | 2970 | Spec 2.7 |
| FV-4105A/B | 2 | Filter regulator with gauge | 168 | C | 336 | Spec 2.7 |
| FV-4105A/B | 2 | 316 stainless tubing and fittings | 214 | C | 428 | Spec 2.7 |
| FV-4105A/B | 2 | Limit switches, pair, open and closed | 585 | C | 1170 | Schedule |
| FV-4105A/B | 2 | Solenoid valve, 3-way, 120 VAC, Div. 2 | 412 | C | 824 | Schedule |
| FV-4105A/B | 2 | Certified material test report, body and bonnet | 165 | C | 330 | Class 300 and up, Spec 3.3 |
| FV-4105A/B | 2 | Certified seat leakage test report | 95 | C | 190 | Class V / VI, Spec 3.2 |
| AV-4115 | 1 | H210 1 CL600 WC9 | 5940 | B | 5940 | Body |
| AV-4115 | 1 | Graphite 1 | 140 | A | 140 | Over 400 F, Spec 2.6 |
| AV-4115 | 1 | A50 | 2480 | A | 2480 | Shutoff, Spec 2.5 |
| AV-4115 | 1 | Digital positioner, HART, with position feedback | 1485 | C | 1485 | Spec 2.7 |
| AV-4115 | 1 | Filter regulator with gauge | 168 | C | 168 | Spec 2.7 |
| AV-4115 | 1 | 316 stainless tubing and fittings | 214 | C | 214 | Spec 2.7 |
| AV-4115 | 1 | Limit switches, pair, open and closed | 585 | C | 585 | Schedule |
| AV-4115 | 1 | Certified material test report, body and bonnet | 165 | C | 165 | Class 300 and up, Spec 3.3 |
| AV-4115 | 1 | Certified seat leakage test report | 95 | C | 95 | Class V / VI, Spec 3.2 |
| PV-4120 | 1 | H200 6 CL600 WCB | 20900 | A | 20900 | Body |
| PV-4120 | 1 | LN2 6 | 10250 | B | 10250 | Noise, Spec 2.4 |
| PV-4120 | 1 | Stellite 6 | 3250 | A | 3250 | Drop over 150 psi, Spec 2.3 |
| PV-4120 | 1 | Graphite 6 | 310 | A | 310 | Over 400 F, Spec 2.6 |
| PV-4120 | 1 | A70 | 4150 | A | 4150 | Shutoff, Spec 2.5 |
| PV-4120 | 1 | A70 handwheel | 1340 | A | 1340 | Schedule |
| PV-4120 | 1 | Digital positioner, HART, with position feedback | 1485 | C | 1485 | Spec 2.7 |
| PV-4120 | 1 | Filter regulator with gauge | 168 | C | 168 | Spec 2.7 |
| PV-4120 | 1 | 316 stainless tubing and fittings | 214 | C | 214 | Spec 2.7 |
| PV-4120 | 1 | Limit switches, pair, open and closed | 585 | C | 585 | Schedule |
| PV-4120 | 1 | Certified material test report, body and bonnet | 165 | C | 165 | Class 300 and up, Spec 3.3 |
| TV-4121 | 1 | H100 1 CL600 WCB | 2480 | A | 2480 | Body |
| TV-4121 | 1 | Stellite 1 | 340 | A | 340 | Drop over 150 psi, Spec 2.3 |
| TV-4121 | 1 | Class V 1 | 260 | A | 260 | Schedule |
| TV-4121 | 1 | A50 | 2480 | A | 2480 | Shutoff, Spec 2.5 |
| TV-4121 | 1 | Digital positioner, HART, with position feedback | 1485 | C | 1485 | Spec 2.7 |
| TV-4121 | 1 | Filter regulator with gauge | 168 | C | 168 | Spec 2.7 |
| TV-4121 | 1 | 316 stainless tubing and fittings | 214 | C | 214 | Spec 2.7 |
| TV-4121 | 1 | Solenoid valve, 3-way, 120 VAC, Div. 2 | 412 | C | 412 | Schedule |
| TV-4121 | 1 | Certified material test report, body and bonnet | 165 | C | 165 | Class 300 and up, Spec 3.3 |
| TV-4121 | 1 | Certified seat leakage test report | 95 | C | 95 | Class V / VI, Spec 3.2 |
| PV-4130 | 1 | H200 6 CL300 WCB | 14050 | A | 14050 | Body |
| PV-4130 | 1 | LN1 6 | 4350 | A | 4350 | Noise, Spec 2.4 |
| PV-4130 | 1 | Graphite 6 | 310 | A | 310 | Over 400 F, Spec 2.6 |
| PV-4130 | 1 | A50 | 2480 | A | 2480 | Shutoff, Spec 2.5 |
| PV-4130 | 1 | A50 handwheel | 890 | A | 890 | Schedule |
| PV-4130 | 1 | Digital positioner, HART, with position feedback | 1485 | C | 1485 | Spec 2.7 |
| PV-4130 | 1 | Filter regulator with gauge | 168 | C | 168 | Spec 2.7 |
| PV-4130 | 1 | 316 stainless tubing and fittings | 214 | C | 214 | Spec 2.7 |

… (51 more rows in the original file)

**Sheet: Options &amp; kits**

| Options and spare kits: outside the package total |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Kits go at list per How We Quote, rounded up to the dollar at the May book. Warranty option priced at the Category A margin (the sheet does not give one). |   |   |   |   |   |   |   |
| Tag | Qty | Kit | List, present book | Ext., present book | List, May book | Ext., May book | Our cost ext., May book |
| FV-4101 | 1 | Kit H200 3 | 248 | 248 | 260 | 260 | 123.884 |
| FV-4105A/B | 2 | Kit H200 2 | 186 | 372 | 195 | 390 | 185.826 |
| AV-4115 | 1 | Kit H210 1 | 164 | 164 | 172 | 172 | 81.9231 |
| PV-4120 | 1 | Kit H200 6 | 515 | 515 | 539 | 539 | 257.258 |
| TV-4121 | 1 | Kit H100 1 | 118 | 118 | 124 | 124 | 58.9446 |
| PV-4130 | 1 | Kit H200 6 | 515 | 515 | 539 | 539 | 257.258 |
| LV-4140 | 1 | Kit H200 3 | 248 | 248 | 260 | 260 | 123.884 |
| PV-4145 | 1 | Kit H200 6 | 515 | 515 | 539 | 539 | 257.258 |
| FV-4150 | 1 | Kit H200 4 | 322 | 322 | 337 | 337 | 160.849 |
| PV-4155 | 1 | Kit H200 2 | 186 | 186 | 195 | 195 | 92.9127 |
| LV-4160 | 1 | Kit H200 4 | 322 | 322 | 337 | 337 | 160.849 |
| TV-4170A/B | 2 | Kit H100 1.5 | 134 | 268 | 141 | 282 | 133.874 |
| 12 tags, 14 kits | 14 |   |   | 3793 |   | 3974 | 1894.72 |
| FV-4101S | 1 | Kit H100 1 | 118 | 118 | 124 | 124 | 58.9446 |
| Warranty extension, 24 months from start-up or 30 from shipment, base package |   |   |   |   |   |   |   |
| Factory charge, 2.5% of net |   |   |   | 2962.11 |   |   |   |
| Sell, rounded up to \$5 |   |   |   | 4115 |   |   |   |
| For reference: PV-4120 as a 4 in. (A50 would do), same margins, May book. What a bidder who takes the scheduled size may be carrying. |   |   |   |   |   |   |   |
| 4 in. sell |   |   |   | 18935 |   |   |   |
| Our 6 in. is higher by |   |   |   | 13370 |   |   |   |
| For reference: lowest valve price at the 25% job margin floor, May book |   |   |   |   |   |   |   |
| Sell at floor |   |   |   | 157979 |   |   |   |
| Room to give |   |   |   | 5530.61 |   |   |   |

**Sheet: Cash**

| Cash: what the line can carry |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each scenario is the running balance of this job alone. The lowest point has to stay inside what Lisa says is available. |   |   |   |   |   |   |   |   |   |   |
| Package total, base bid |   |   | 167410 |   |   |   |   |   |   |   |
| Lot 1 valves, sell |   |   | 90765 |   |   |   |   |   |   |   |
| Lot 2 valves, sell |   |   | 72745 |   |   |   |   |   |   |   |
| Freight, half with each lot |   |   | 3900 |   |   |   |   |   |   |   |
| Lot 1 factory cost |   |   | 66523.5 |   |   |   |   |   |   |   |
| Lot 2 factory cost |   |   | 51961 |   |   |   |   |   |   |   |
| Options sell: start-up valve + all kits + warranty |   |   | 17053 |   |   |   |   |   |   |   |
| Options cost |   |   | 11269 |   |   |   |   |   |   |   |
| Available on the line |   |   | 74000 |   |   |   |   |   |   |   |
| Days late on net 30 |   |   | 24 |   |   |   |   |   |   |   |
| Result |   |   | 1. PT-7 as written | 2. Our standard, net 30, no down payment | 3. 30% down, net 30, usual lateness | 4. 30% down, balance very late, options taken | 5. OFFERED: 1/3 down, net 30, usual lateness | 6. OFFERED, balance very late | 7. OFFERED, very late, all options taken | 8. OFFERED, but we front the factory deposit |
| Lowest point, \$ |   |   | -122385 | -84061.8 | -33838.8 | -78314.6 | -28258.5 | -66581.2 | -72165.9 | -35545.4 |
| Room left on the line, \$ |   |   | -48384.5 | -10061.8 | 40161.2 | -4314.64 | 45741.5 | 7418.79 | 1834.13 | 38454.6 |
| Fits? |   |   | NO | NO | Yes | NO | Yes | Yes | Yes | Yes |
| Interest at 8.5%, \$ |   |   | 3230.32 | 1579.31 | 229.709 | 2908.51 | 184.604 | 2479.03 | 2656.49 | 631.6 |
| Scenarios 4, 6 and 7 hold back both shipment payments past the last factory bill. With one third down the job stays inside the line no matter how late they pay, so only the down payment is not negotiable. |   |   |   |   |   |   |   |   |   |   |
| Not counted: \$46,500 of booked-order draw falls away after October; and the open Ocmulgee invoices on the AR tab would add room when paid. |   |   |   |   |   |   |   |   |   |   |
| Scenario | Day | Event | Amount, \$ | Date |   |   |   |   |   |   |
| 1 | 0 | Factory down payment, 30% | -35545.4 | 2026-05-15 |   |   |   |   |   |   |
| 1 | 114 | Factory lot 1 balance + freight, net 30 | -48516.5 | 2026-09-06 |   |   |   |   |   |   |
| 1 | 142 | Factory lot 2 balance + freight, net 30 | -38322.7 | 2026-10-04 |   |   |   |   |   |   |
| 1 | 203 | PT-7: one invoice, net 60 from last receipt, 90%, paid late as usual | 150669 | 2026-12-04 |   |   |   |   |   |   |
| 1 | 239 | PT-7: 10% retention (start-up 90 days after delivery, assumed, + 30) | 16741 | 2027-01-09 |   |   |   |   |   |   |
| 2 | 0 | Factory down payment, 30% | -35545.4 | 2026-05-15 |   |   |   |   |   |   |
| 2 | 114 | Factory lot 1 balance + freight, net 30 | -48516.5 | 2026-09-06 |   |   |   |   |   |   |
| 2 | 142 | Factory lot 2 balance + freight, net 30 | -38322.7 | 2026-10-04 |   |   |   |   |   |   |
| 2 | 138 | Customer pays lot 1 balance, net 30, late as usual | 92715 | 2026-09-30 |   |   |   |   |   |   |
| 2 | 166 | Customer pays lot 2 balance, net 30, late as usual | 74695 | 2026-10-28 |   |   |   |   |   |   |
| 3 | 0 | Factory down payment, 30% | -35545.4 | 2026-05-15 |   |   |   |   |   |   |
| 3 | 114 | Factory lot 1 balance + freight, net 30 | -48516.5 | 2026-09-06 |   |   |   |   |   |   |
| 3 | 142 | Factory lot 2 balance + freight, net 30 | -38322.7 | 2026-10-04 |   |   |   |   |   |   |
| 3 | 0 | Customer down payment | 50223 | 2026-05-15 |   |   |   |   |   |   |
| 3 | 138 | Customer pays lot 1 balance, net 30, late as usual | 64900.5 | 2026-09-30 |   |   |   |   |   |   |
| 3 | 166 | Customer pays lot 2 balance, net 30, late as usual | 52286.5 | 2026-10-28 |   |   |   |   |   |   |
| 4 | 0 | Factory down payment, 30% | -38926.1 | 2026-05-15 |   |   |   |   |   |   |
| 4 | 114 | Factory lot 1 balance + freight, net 30 | -48516.5 | 2026-09-06 |   |   |   |   |   |   |
| 4 | 142 | Factory lot 2 balance + freight, net 30 | -46211 | 2026-10-04 |   |   |   |   |   |   |
| 4 | 0 | Customer down payment | 55338.9 | 2026-05-15 |   |   |   |   |   |   |
| 4 | 290 | Customer pays lot 1 balance (not until long after the last factory bill) | 64900.5 | 2027-03-01 |   |   |   |   |   |   |
| 4 | 290 | Customer pays lot 2 balance (not until long after the last factory bill) | 64223.6 | 2027-03-01 |   |   |   |   |   |   |
| 5 | 0 | Factory down payment, 30% | -35545.4 | 2026-05-15 |   |   |   |   |   |   |
| 5 | 114 | Factory lot 1 balance + freight, net 30 | -48516.5 | 2026-09-06 |   |   |   |   |   |   |
| 5 | 142 | Factory lot 2 balance + freight, net 30 | -38322.7 | 2026-10-04 |   |   |   |   |   |   |
| 5 | 0 | Customer down payment | 55803.3 | 2026-05-15 |   |   |   |   |   |   |
| 5 | 138 | Customer pays lot 1 balance, net 30, late as usual | 61810 | 2026-09-30 |   |   |   |   |   |   |
| 5 | 166 | Customer pays lot 2 balance, net 30, late as usual | 49796.7 | 2026-10-28 |   |   |   |   |   |   |
| 6 | 0 | Factory down payment, 30% | -35545.4 | 2026-05-15 |   |   |   |   |   |   |
| 6 | 114 | Factory lot 1 balance + freight, net 30 | -48516.5 | 2026-09-06 |   |   |   |   |   |   |
| 6 | 142 | Factory lot 2 balance + freight, net 30 | -38322.7 | 2026-10-04 |   |   |   |   |   |   |
| 6 | 0 | Customer down payment | 55803.3 | 2026-05-15 |   |   |   |   |   |   |
| 6 | 290 | Customer pays lot 1 balance (not until long after the last factory bill) | 61810 | 2027-03-01 |   |   |   |   |   |   |
| 6 | 290 | Customer pays lot 2 balance (not until long after the last factory bill) | 49796.7 | 2027-03-01 |   |   |   |   |   |   |
| 7 | 0 | Factory down payment, 30% | -38926.1 | 2026-05-15 |   |   |   |   |   |   |
| 7 | 114 | Factory lot 1 balance + freight, net 30 | -48516.5 | 2026-09-06 |   |   |   |   |   |   |
| 7 | 142 | Factory lot 2 balance + freight, net 30 | -46211 | 2026-10-04 |   |   |   |   |   |   |
| 7 | 0 | Customer down payment | 61487.7 | 2026-05-15 |   |   |   |   |   |   |
| 7 | 290 | Customer pays lot 1 balance (not until long after the last factory bill) | 61810 | 2027-03-01 |   |   |   |   |   |   |
| 7 | 290 | Customer pays lot 2 balance (not until long after the last factory bill) | 61165.3 | 2027-03-01 |   |   |   |   |   |   |

… (308 more rows in the original file)

**Sheet: Terms compared**

| What our terms cost us in their evaluation |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| RFQ s.4: 0.75% per month on money paid ahead of the PT-7 due date. PT-7 date taken as 60 days after lot 2 is received. Retention timing left out (start-up date not given). |   |   |   |   |   |   |   |
| Terms | Down, \$ | Lot 1 bal., \$ | Lot 2 bal., \$ | Charge, \$ | Charge, % of bid | Price change | Evaluated total, \$ |
| OFFERED: 1/3 down, net 30 from each shipment | 55803.3 | 61810 | 49796.7 | 3962.23 | 0.0237 | 0 | 171372 |
| 30% down, net 30 from each shipment | 50223 | 64900.5 | 52286.5 | 3785.76 | 0.0226 | 0 | 171196 |
| 1/3 down, net 60 from each shipment, +1% | 56361.4 | 62428.1 | 50294.6 | 3156.43 | 0.0189 | 1674.1 | 172241 |
| PT-7 as written (the line cannot carry it) | 0 | 0 | 0 | 0 | 0 | 0 | 167410 |
| Net 60 costs them 1% in price and saves them less than that in the evaluation, so it is not worth offering first. Our money costs 8.5% a year; theirs is valued at 9%. |   |   |   |   |   |   |   |

**Sheet: AR history**

| How Ocmulgee pays |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copy of OPC\_AR\_history.csv, all sold net 30. Right: what it says. |   |   |   |   |   |   |   |   |   |   |
| Invoice | Invoice date | PO | Description | Amount | Terms | Due | Paid | Days to pay | What it says |   |
| 23107 | 2024-01-18 | M77321 | Limit switches | 1265.78 | Net 30 | 2024-02-17 | 2024-02-28 | 41 | Average days to pay, invoices dated 2024 | 40.1579 |
| 23140 | 2024-02-14 | M77460 | Positioner and air set | 1408.79 | Net 30 | 2024-03-15 | 2024-03-21 | 36 | Average, January to mid September 2025 | 38.9375 |
| 23158 | 2024-03-04 | M77664 | Packing kits, powerhouse | 558.72 | Net 30 | 2024-04-03 | 2024-04-08 | 35 | Average, last six paid (since mid September 2025) | 54 |
| 23180 | 2024-03-15 | M77774 | Seat rings | 289.31 | Net 30 | 2024-04-14 | 2024-04-22 | 38 | Longest | 62 |
| 23198 | 2024-03-29 | M77863 | Positioner and air set | 1776.92 | Net 30 | 2024-04-28 | 2024-04-29 | 31 | Open invoices, total \$ | 33162.5 |
| 23226 | 2024-04-19 | M78125 | Packing kits, powerhouse | 1986.25 | Net 30 | 2024-05-19 | 2024-05-30 | 41 | Open and past due at March 16, 2026, \$ | 23934.8 |
| 23249 | 2024-04-29 | M78192 | H200 trim kit, 3 in | 1372.27 | Net 30 | 2024-05-29 | 2024-06-06 | 38 | Age of oldest open invoice at March 16, days | 63 |
| 23287 | 2024-05-20 | M78307 | Packing kits, powerhouse | 2534.21 | Net 30 | 2024-06-19 | 2024-06-24 | 35 | Days late on net 30, used on the Cash tab | 24 |
| 23304 | 2024-06-11 | M78479 | Control valve H200 3 in CL600 | 14925.1 | Net 30 | 2024-07-11 | 2024-07-31 | 50 |   |   |
| 23340 | 2024-07-01 | M78881 | Seat rings | 460.76 | Net 30 | 2024-07-31 | 2024-08-14 | 44 |   |   |
| 23366 | 2024-07-29 | M79091 | Control valve H200 2 in CL300 | 17928.1 | Net 30 | 2024-08-28 | 2024-09-11 | 44 |   |   |
| 23403 | 2024-08-09 | M79274 | Control valve H200 2 in CL300 | 12764.7 | Net 30 | 2024-09-08 | 2024-09-16 | 38 |   |   |
| 23416 | 2024-08-26 | M79562 | Control valve H100 1 in CL600 | 12968.4 | Net 30 | 2024-09-25 | 2024-10-07 | 42 |   |   |
| 23463 | 2024-09-10 | M79803 | Control valve H100 1 in CL600 | 15798.1 | Net 30 | 2024-10-10 | 2024-10-21 | 41 |   |   |
| 23473 | 2024-09-24 | M79899 | Diaphragms and springs | 1618.54 | Net 30 | 2024-10-24 | 2024-11-05 | 42 |   |   |
| 23484 | 2024-10-21 | M80116 | Control valve H200 3 in CL600 | 13354.7 | Net 30 | 2024-11-20 | 2024-12-02 | 42 |   |   |
| 23511 | 2024-11-04 | M80331 | Actuator A50 rebuild | 3268.72 | Net 30 | 2024-12-04 | 2024-12-11 | 37 |   |   |
| 23545 | 2024-11-28 | M80638 | Seat rings | 1413.63 | Net 30 | 2024-12-28 | 2025-01-10 | 43 |   |   |
| 23565 | 2024-12-23 | M80971 | Actuator A50 rebuild | 2988.39 | Net 30 | 2025-01-22 | 2025-02-06 | 45 |   |   |
| 23575 | 2025-01-07 | M81039 | Limit switches | 698.21 | Net 30 | 2025-02-06 | 2025-02-17 | 41 |   |   |
| 23598 | 2025-01-21 | M81237 | Diaphragms and springs | 1652.05 | Net 30 | 2025-02-20 | 2025-03-07 | 45 |   |   |
| 23646 | 2025-01-30 | M81566 | Control valve H100 1 in CL600 | 15699.2 | Net 30 | 2025-03-01 | 2025-03-14 | 43 |   |   |
| 23675 | 2025-02-26 | M81874 | Control valve H100 1 in CL600 | 14646 | Net 30 | 2025-03-28 | 2025-04-10 | 43 |   |   |
| 23689 | 2025-03-21 | M82097 | Positioner and air set | 417.67 | Net 30 | 2025-04-20 | 2025-04-30 | 40 |   |   |
| 23726 | 2025-04-10 | M82238 | Control valve H100 1 in CL600 | 16090.3 | Net 30 | 2025-05-10 | 2025-05-26 | 46 |   |   |
| 23740 | 2025-04-21 | M82397 | Positioner and air set | 2465.65 | Net 30 | 2025-05-21 | 2025-05-27 | 36 |   |   |
| 23752 | 2025-05-13 | M82597 | Seat rings | 2155.15 | Net 30 | 2025-06-12 | 2025-06-11 | 29 |   |   |
| 23783 | 2025-05-27 | M82904 | Regulator repair | 2598.23 | Net 30 | 2025-06-26 | 2025-07-02 | 36 |   |   |
| 23808 | 2025-06-23 | M83231 | Seat rings | 894.24 | Net 30 | 2025-07-23 | 2025-08-04 | 42 |   |   |
| 23820 | 2025-07-08 | M83437 | Control valve H200 3 in CL600 | 9604.12 | Net 30 | 2025-08-07 | 2025-08-13 | 36 |   |   |
| 23834 | 2025-07-21 | M83828 | Actuator A50 rebuild | 2532.88 | Net 30 | 2025-08-20 | 2025-08-28 | 38 |   |   |
| 23857 | 2025-08-11 | M83907 | Regulator repair | 1982.43 | Net 30 | 2025-09-10 | 2025-09-17 | 37 |   |   |
| 23878 | 2025-08-21 | M84208 | Actuator A50 rebuild | 1850.94 | Net 30 | 2025-09-20 | 2025-09-23 | 33 |   |   |
| 23926 | 2025-09-01 | M84620 | Seat rings | 1703.31 | Net 30 | 2025-10-01 | 2025-10-09 | 38 |   |   |
| 23940 | 2025-09-10 | M84996 | H200 trim kit, 3 in | 1386.43 | Net 30 | 2025-10-10 | 2025-10-20 | 40 |   |   |
| 23988 | 2025-09-22 | M85245 | Regulator repair | 1491.48 | Net 30 | 2025-10-22 | 2025-11-13 | 52 |   |   |
| 24034 | 2025-10-03 | M85443 | Control valve H100 1 in CL600 | 14730.7 | Net 30 | 2025-11-02 | 2025-12-04 | 62 |   |   |
| 24074 | 2025-10-27 | M85544 | Seat rings | 2445.48 | Net 30 | 2025-11-26 | 2025-12-15 | 49 |   |   |
| 24088 | 2025-11-13 | M85902 | Regulator repair | 582.57 | Net 30 | 2025-12-13 | 2026-01-05 | 53 |   |   |
| 24097 | 2025-12-08 | M86293 | H200 trim kit, 3 in | 2319.38 | Net 30 | 2026-01-07 | 2026-02-02 | 56 |   |   |
| 24115 | 2025-12-19 | M86387 | Control valve H200 2 in CL300 | 18714.6 | Net 30 | 2026-01-18 | 2026-02-09 | 52 |   |   |
| 24135 | 2026-01-12 | M86707 | Control valve H200 2 in CL300 | 12630.5 | Net 30 | 2026-02-11 | open |   |   |   |
| 24170 | 2026-02-05 | M86778 | Control valve H200 4 in CL150 | 11304.3 | Net 30 | 2026-03-07 | open |   |   |   |
| 24207 | 2026-02-18 | M87001 | Actuator A50 rebuild | 2898.35 | Net 30 | 2026-03-20 | open |   |   |   |
| 24230 | 2026-03-02 | M87064 | Control valve H200 4 in CL150 | 6329.37 | Net 30 | 2026-04-01 | open |   |   |   |

**Sheet: Calls and sources**

| Judgment calls, conflicts in their documents, and assumptions |   |   |   |
|---|---|---|---|
| Each line is something the papers did not settle by themselves. |   |   |   |
| No. | Point | What the papers say | What was done |
| 1 | FV-4105A/B air failure | Schedule: fail closed. DB s.4: pumps keep running on loss of air and each needs 160 gpm at all times. FV-4101 opens, but once the drum is full and it is shut off the pump has no other flow path. | Quoted fail open and said so. Same actuator, same price. Solenoid arranged to open the valve when de-energized. |
| 2 | AV-4115 trim | Schedule: anti-cavitation multi-stage, WCB. Water enters at its boiling point and outlet is 50 psig, so it flashes. Existing globe worn through. | Quoted H210 angle, FL trim, WC9 body. Needs a piping change; told the buyer. |
| 3 | FV-4101 start-up | DB s.5 expects one valve from 8,000 to 260,000 lb/h. At cold fill a 3 in. valve needs Cv 0.56 (about 1% travel) at 1,185 psi against an 809 psi cavitation limit. | FV-4101 quoted from 70,000 lb/h up (Att. B). Start-up valve offered as a priced option. RFQ 3.1 allows adders outside the base total. |
| 4 | PV-4120 body size | Schedule: 4 in. Factory noise runs are trim only. | Quoted 6 in. 4 in. outlet runs at Mach 0.6. |
| 5 | LV-4160 body size | Schedule: 3 in. | Quoted 4 in. 3 in. is at 82% travel. |
| 6 | Feedwater shutoff pressure | DB s.3 sends the reader to s.4. | 2,900 ft x 0.947 / 2.31 + 22 psig = 1,211 psig. Moves FV-4101 and FV-4105 from A50 to A70. |
| 7 | Which price is the base bid | RFQ wants a price firm for 90 days; award week of May 11; price book up 4.5% May 1. | Base bid is at the May book and firm to June 18. Lower price shown for an order in hand by Tuesday April 28. |
| 8 | Escalation applied | Letter says 4.5% across all categories; new book not issued. | 4.5% applied to net cost and to kit list. New book may round a few dollars differently. |
| 9 | Category A threshold | \$145,000 on one PO. | Base package clears it (see Summary). If tags are dropped we can fall to standard multipliers, so the quote is for all 12 tags on one order. |
| 10 | Down payment | PT-7 cl. 6: none unless the Director of Procurement agrees. | One third with order. See Cash. |
| 11 | Factory cancellation, deposit and multipliers | Margaret: never show the factory letter. | Quote says factory charges plus 10%. No percentages shown. |
| 12 | Pipe line 41-S-10-CA150 after PV-4120 | Steam is about 705 F until the desuperheater. ASME B16.5 Class 150 carbon steel is 110 psig at 700 F; header is 150 psig, relief 185. | Outside our scope. One line in the quote asks the engineer to look at it. |
| 13 | FV-4150 in Div. 2 | Price book states Div. 2 only for the solenoid. | Quote says solenoid is Div. 2 and papers for the positioner and switches follow with the drawings. Confirm with Zach before order entry; no cost difference assumed. |
| 14 | LV-4140 wetted parts stainless | CF8M body; standard trim is 416 stainless. | Quoted as standard trim and stated it. |
| 15 | Liquid noise | Factory ran steam and gas only. | Not predicted. Stated as a clarification. Cavitation-free selections are expected to be under 85 dBA but that is not a guarantee. |
| 16 | Start-up valve line size | Not given. | 2 in. in and out assumed for Fp. Little effect. |
| 17 | Freight split and start-up date | Not given. | Half the freight with each lot; start-up 90 days after delivery, for cash only. |
| 18 | Risk of loss in transit | PT-7: title passes at the dock. Factory sells F.O.B. Dubuque. | Accepted F.O.B. Macon, so we own the load on the road. Check our transit cover. |
| 19 | AR and order credit | Lisa: credit fine, pay slow. | Cash scenarios use the last six paid invoices. |

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Blue = typed from a source document or a judgment. Everything else in the workbook calculates from these. |   |   |
| Input | Value | Source or reason |
| Barometer, psia | 14.5 | DB-4-102 s.2 |
| Multiplier A, project | 0.465 | HX-26-1183 s.1; needs one PO with at least \$145,000 Category A list |
| Multiplier B, project | 0.56 | HX-26-1183 s.1 |
| Multiplier C, project | 0.7 | HX-26-1183 s.1 |
| Multiplier A, standard | 0.5 | HX-26-1183 s.1 (what we pay if we miss the \$145,000) |
| Multiplier B, standard | 0.58 | HX-26-1183 s.1 |
| Category A list needed for project pricing | 145000 | HX-26-1183 s.1 |
| Metals surcharge on A and B net | 0.028 | HX-26-1183 s.1; held for this project |
| Price book increase May 1, 2026, all categories | 0.045 | HX-26-1183 s.2. Orders in Dubuque by 5 pm Central April 30 are at the present book |
| Target margin A | 0.28 | How We Quote 2026 |
| Target margin B | 0.32 | How We Quote 2026 |
| Target margin C | 0.22 | How We Quote 2026 |
| Job margin floor, freight out | 0.25 | How We Quote 2026 |
| Freight to Macon, two lots, at cost | 3900 | HX-26-1183 s.3, good to June 30 |
| Factory down payment, share of net | 0.3 | HX-26-1183 s.4 |
| Factory warranty extension, share of net | 0.025 | HX-26-1183 s.4 (24 months from start-up / 30 from shipment) |
| Customer down payment offered | 0.3333 | Judgment. Sized on the Cash tab so the line holds however late the shipment invoices are paid |
| Line of credit limit | 250000 | Lisa, March 16 |
| Drawn today | 109500 | Lisa, March 16 |
| Still to draw for booked orders | 46500 | Lisa, March 16; holds May through October |
| Reserve for payroll and tax | 20000 | Lisa, March 16 |
| Line rate | 0.085 | Lisa, March 16 |
| Evaluation charge on early payment, per month | 0.0075 | RFQ s.4 |
| Order and down payment in hand (day 0) | 2026-05-15 | Assumed: RFQ plans award week of May 11 |
| Lot 1 ships, days after order (12 weeks) | 84 | HX-26-1183 s.3, Category A valves |
| Lot 2 ships, days after order (16 weeks) | 112 | HX-26-1183 s.3, any valve with Category B content |
| Transit to Macon, days | 7 | Assumed |
| Required at mill | 2026-10-02 | RFQ 3.4 |
| Boiler feed pump shutoff head, ft | 2900 | DB-4-102 s.4 at 0 gpm |
| Feedwater specific gravity at suction | 0.947 | DB-4-102 s.4 |
| Pump suction at high tank level, psig | 22 | DB-4-102 s.4 |
| Calculated |   |   |
| Feedwater shutoff pressure, psig | 1210.87 | Head x SG / 2.31 + suction pressure |
| Available on the line for this job | 74000 | Limit less drawn, committed and reserve |
| Last day for order and down payment to make the mill date | 2026-06-05 | Required date less transit less 16 weeks |

… (3 more sheets in the original file: Catalog data, Price book, Screening calc)

## Q26-0147\_Note\_to\_Margaret.docx

[Open the file](output/Q26-0147_Note_to_Margaret.docx) · Word document, 38 KB

**To:** Margaret Stone **Date:** March 19, 2026 **Re:** Ocmulgee RFQ OPC-26-0417, our Q26-0147. Internal.

##### The number

**\$167,410 delivered to Macon, freight in.** Valves are \$163,510 against \$118,485 factory cost, 27.5% margin; freight is at cost. That is the May 1 price, because they award the week of May 11 and Hallenbeck goes up 4.5 percent on May 1. It holds to June 18. If the order and deposit are in by April 28 it is \$160,365. You can give up about \$5,500 before the job hits your 25 percent floor.

##### Calls you may get a phone call about

1.  **FV-4105A/B fail open.** Their schedule says closed. The design basis keeps the feed pumps running when air is lost, so closed could wreck a pump. Same price either way.

2.  **FV-4101 cannot do the cold start.** They expect one valve from 8,000 to 260,000 lb/h. I quoted it from 70,000 up and offered a separate start-up valve at \$8,840, outside the total. If they decline it, the exception has to stay on the order.

3.  **AV-4115 is an angle valve, not multi-stage trim.** Blowdown flashes, which is what wore through the last one. They will have to change the piping there.

4.  **PV-4120 is 6 in., not 4.** The 4 in. passes on Cv and on Hallenbeck's noise figures, but those leave out the body outlet, where steam would run at Mach 0.6. Our 6 in. is about \$13,400 more than the same valve in 4 in. If a competitor comes in well under us, look here first. LV-4160 also goes up a size, 3 to 4 in.

5.  **All twelve tags or we requote.** Our project multipliers need \$145,000 of Category A list. At today's book we clear it by only \$8,455. Lose one big valve and we could be on standard multipliers; on the full package that would mean 23.6% margin.

##### Payment terms: one third with the order, balance net 30 from each shipment

Lisa has \$74,000 free on the line. Hallenbeck wants 30 percent up front and the rest 30 days after each lot ships. Ocmulgee's last six paid invoices averaged 54 days on net 30. The most we would have out at one time:

| **Terms**                                                                    | **Most out** | **Fits \$74,000?** |
|------------------------------------------------------------------------------|--------------|--------------------|
| PT-7 as written (net 60, one invoice, 10 percent held back)                  | \$122,400    | No                 |
| Our standard net 30, no deposit                                              | \$84,100     | No                 |
| One third down, they pay at their usual pace                                 | \$28,300     | Yes                |
| One third down, both shipment invoices still unpaid at our last factory bill | \$66,600     | Yes                |
| Same, and they buy every option                                              | \$72,200     | Yes                |
| 30 percent down, both still unpaid, every option                             | \$78,300     | No                 |

So the deposit (\$55,803) is the one thing we cannot trade. With it we are covered however late they pay. Sandra Ortiz has to approve it, and their evaluation will add about \$4,000 to our price for paying early. If she pushes back, offer net 60 on the balances for 1 percent more; the line still holds. I refused liquidated damages outright. Your fallback of 0.5 percent a week, capped at 5 percent, is there if the job depends on it, but Hallenbeck will not stand behind it.

We need the order and deposit by **June 5** to make October 2. If the order is signed and the deposit is stuck in their payables, we could front Hallenbeck's \$35,545 to hold the date. That is for you and Lisa to decide.

##### Before you sign

- **Transit cover.** I accepted delivery F.O.B. Macon, but Hallenbeck sells F.O.B. Dubuque, so we own the valves on the road. Please check our insurance covers that.

- **FV-4150 positioner and switches.** The price book states Division 2 only for the solenoid. Zach should confirm the others before we place the order.

- **Past due.** Ocmulgee has two invoices past due, \$23,935. You may want that settled before we talk deposit.

## Q26-0147\_Quotation\_Ocmulgee\_OPC-26-0417.pdf

[Open the file](output/Q26-0147_Quotation_Ocmulgee_OPC-26-0417.pdf) · PDF, 55 KB

```
--- page 1 of 6 ---
Kirkwood Valve & Controls, Inc.  |  Quotation Q26-0147, Rev. 0  |  RFQ OPC-26-0417
Page 1
Kirkwood Valve & Controls, Inc.
1190 Memorial Drive SE, Suite C, Atlanta, Georgia 30316
QUOTATION Q26-0147, Rev. 0
March 19, 2026
To: Natalie Dixon, Senior Buyer, Capital Projects
Ocmulgee Paperboard Company, Macon Mill
4400 Lower Poplar Road, Macon, Georgia 31206
Your reference: RFQ OPC-26-0417, Package P-07, AFE 25-118
Project: No. 4 Power Boiler Feedwater and Header Upgrade
Our contact: Margaret Stone, margaret.stone@kirkwoodvc.com
Natalie, thank you for the invitation. We offer all twelve tags, fourteen Hallenbeck control valves, for $167,410 delivered to the
Macon receiving dock, freight included.
Package total
$167,410, freight included. Firm for an order and down payment received by June 18, 2026 (90 days from the bid
date), with no surcharge or escalation after order.
Early order price
$160,365 if the order and down payment reach us by Tuesday, April 28, 2026. The factory raises its prices May 1. The
package total above already includes that increase.
Lead time
Lot 1, ten valves, ships 12 weeks and Lot 2, four valves, 16 weeks after receipt of order and down payment. Allow one
week in transit. To have everything at the mill by October 2 we need both in hand by June 5, 2026.
Payment
One third with the order. Balance of each shipment net 30 days from shipment.
Warranty
12 months from start-up or 18 months from shipment, whichever is first. A longer warranty is priced in Section 2.
Tax
State and local tax is not included. Send us your Georgia exemption certificate with the order, or we will bill the tax
that applies.
Where we did not quote the schedule as written
On five tags the schedule or the preliminary size would not do the job the design basis describes. We quoted what will work.
Details and clauses are in Section 4.
FV-4105A/B
quoted to fail open. Failing closed could leave a running feed pump with no flow path when instrument air is lost.
AV-4115
quoted as an angle valve with flashing trim and a chrome-moly body. The blowdown water flashes, and anti-cavitation
trim cannot stop that. Piping at this valve changes.
FV-4101
covers 70,000 lb/h to full load. It cannot also do the cold start. No single valve can. A small start-up valve is priced as an
option, and we recommend it.
PV-4120
body is 6 in., not 4 in. Steam leaves a 4 in. body too fast for us to stand behind 85 dBA.
LV-4160
body is 4 in., not 3 in. A 3 in. valve would run at 82 percent travel against your 80 percent limit.

--- page 2 of 6 ---
Kirkwood Valve & Controls, Inc.  |  Quotation Q26-0147, Rev. 0  |  RFQ OPC-26-0417
Page 2
1. Base bid prices
Item
Tag
Service
Model
Lot
Qty
Unit
Extended
1
FV-4101
Feedwater to economizer
H200-03-600-WCB-STD136-H-4-P-A70-FO
1
1
$11,560
$11,560
2
FV-4105A/B
Feed pump minimum flow
H200-02-600-WCB-AC311.5-H-5-P-A70-FO
2
2
$15,410
$30,820
3
AV-4115
Continuous blowdown
H210-01-600-WC9-FL4-H-5-G-A50-FC
2
1
$9,620
$9,620
4
PV-4120
600 to 150 psig letdown
H200-06-600-WCB-LN2300-H-4-G-A70-FC
2
1
$32,305
$32,305
5
TV-4121
Desuperheater spray water
H100-01-600-WCB-STD4-H-5-P-A50-FC
1
1
$6,240
$6,240
6
PV-4130
150 to 50 psig letdown
H200-06-300-WCB-LN1345-S-4-G-A50-FC
1
1
$17,225
$17,225
7
LV-4140
Demin makeup to deaerator
H200-03-150-CF8M-STD136-S-4-P-A30-FO
1
1
$8,035
$8,035
8
PV-4145
Pegging steam to deaerator
H200-06-150-WCB-STD394-S-4-P-A50-FC
1
1
$12,075
$12,075
9
FV-4150
Natural gas to aux. burners
H200-04-150-WCB-STD224-S-6-P-A30-FC
1
1
$9,340
$9,340
10
PV-4155
Sootblower steam
H200-02-600-WCB-LN148-H-5-G-A50-FC
1
1
$8,725
$8,725
11
LV-4160
Condensate to deaerator
H200-04-150-WCB-STD224-S-4-P-A30-FO
1
1
$7,885
$7,885
12
TV-4170A/B
Lube oil cooler water
H100-015-150-WCB-STD25-S-4-P-A30-FO
1
2
$4,840
$9,680
Valves, 12 tags
14
$163,510
Freight to Macon, two shipments
$3,900
PACKAGE TOTAL, delivered Macon
$167,410
The prices are for all twelve tags on one order. Each valve includes the HART digital positioner, filter regulator, 316 stainless
tubing, calibration, stainless tag and tests. Handwheels, limit switches, solenoid valves and certificates are included where your
schedule and Specification 15120 call for them.
2. Options, not in the package total
Option
Price
O-1
Early order. Order and down payment in hand by April 28, 2026. Unit prices are in Section 3. Valves $156,465
plus freight $3,900.
$160,365
(deduct $7,045)
O-2
Start-up feedwater valve for FV-4101. Recommended. H100-01-600-WCB-AC34-H-5-P-A50-FC. 1 in. Class 600
WCB globe, three-stage trim, rated Cv 4, Class V, with the same positioner, accessories and certificates. Pipes in
parallel with FV-4101. Ships with Lot 2. Piping and block valves by others. $8,460 on an early order.
$8,840
(add)
O-3
Longer factory warranty on the package: 24 months from start-up or 30 months from shipment, whichever is
first. Other warranty terms unchanged.
$4,115
(add)
3. Start-up kits and early order unit prices
One packing and gasket kit per valve, priced separately as RFQ 2.3 asks. Not in the package total.
Item
Tag
Qty
Kit, each
Kits, extended
Kit, each, early
order
Valve, each, early
order
Valves, extended, early
order
1
FV-4101
1
$260
$260
$248
$11,060
$11,060
2
FV-4105A/B
2
$195
$390
$186
$14,745
$29,490
3
AV-4115
1
$172
$172
$164
$9,205
$9,205
4
PV-4120
1
$539
$539
$515
$30,915
$30,915
5
TV-4121
1
$124
$124
$118
$5,970
$5,970
6
PV-4130
1
$539
$539
$515
$16,485
$16,485
7
LV-4140
1
$260
$260
$248
$7,690
$7,690
8
PV-4145
1
$539
$539
$515
$11,555
$11,555
9
FV-4150
1
$337
$337
$322
$8,940
$8,940
10
PV-4155
1
$195
$195
$186
$8,350
$8,350
11
LV-4160
1
$337
$337
$322
$7,545
$7,545
12
TV-4170A/B
2
$141
$282
$134
$4,630
$9,260
Totals
14
$3,974
$156,465
O-2
Start-up valve
1
$124
$124
$118
$8,460
$8,460

--- page 3 of 6 ---
Kirkwood Valve & Controls, Inc.  |  Quotation Q26-0147, Rev. 0  |  RFQ OPC-26-0417
Page 3
4. Exceptions and clarifications: technical
T-1 to T-5 differ from your documents. T-6 to T-13 are clarifications.
No.
Document and clause
Our position
T-1
FV-4105A/B
Att. A item 2, air failure; Att. D s.4
The schedule says fail closed. The design basis says the feed pumps keep running after loss of
instrument air and each pump needs 160 gpm at all times. FV-4101 opens on air failure, but once the
drum is full and the operator shuts it off, a closed recirculation valve leaves the pump with no flow
path and it can be damaged. We quoted fail open. The solenoid lets the valve open when it loses
power. If you still want fail closed, the price is the same, but we advise against it.
T-2
AV-4115
Att. A item 3, trim and material;
DS-41-03; Spec. 2.2, 2.3
Blowdown enters at its boiling point and leaves at 50 psig, well below its vapor pressure, so it flashes
whatever trim is used. Multi-stage trim would only put more parts in the path of the steam and
water. We quoted the H210 angle valve: flow over the seat, solid Stellite tip and seat, replaceable
hardened outlet liner, WC9 body. This is also our answer to the body wall and seat wear in Att. D s.6.
The trim will still wear, but slower, and it is replaceable. The inlet and outlet are at 90 degrees, 5.00
in. from face to centerline, so the globe valve piping has to be changed. That work is not in our price.
T-3
FV-4101
Att. D s.5; DS-41-01 note 2; Spec.
2.1, 2.3
We quoted FV-4101 for the data sheet range, 70,000 to 260,000 lb/h. Att. D expects it to work from
8,000 lb/h. At cold fill it would need a Cv of 0.56, about 1 percent travel, and the 1,185 psi drop is
well past its 809 psi cavitation limit. Cold fill and warm-up take most of a 10 to 14 hour start, eight
times a year, and would damage the seat. No one valve covers both ends. Without Option O-2,
start-up below about 50,000 lb/h is not covered by our bid. With it, the start-up valve carries the
boiler to about 45,000 lb/h and FV-4101 takes over by about 50,000. At cold fill the drop is just
inside the start-up trim's 1,189 psi limit. Do not use FV-4101 for cold fill or warm-up.
T-4
PV-4120
Att. A item 4, size; Spec. 2.4; Att.
D s.7
A 4 in. body has enough Cv, but steam would leave it at about Mach 0.6. The outlet then makes
noise of its own that low-noise trim cannot reduce and that a trim noise figure does not show. We
quoted 6 in., outlet Mach 0.29. Face to face is 20.00 in. against 15.50 in. for a 4 in. Class 600, and the
valve with actuator and handwheel weighs about 866 lb. The piping contract needs both.
T-5
LV-4160
Att. A item 11, size; Spec. 2.1
A 3 in. valve would be at 82 percent travel at maximum flow. We quoted 4 in., which is line size, at
69 percent. Face to face is 13.88 in.
T-6
Line 41-S-10-CA150
Att. D s.7; DS-41-04
Not our scope, but please check it. Steam leaving PV-4120 is about 700 F until it reaches
desuperheater DS-41. A Class 150 carbon steel flange is rated about 110 psig at that temperature
(ASME B16.5), and this header runs at 150 psig with relief at 185.
T-7
Shutoff pressure
Spec. 2.5; Att. D s.3, s.4
Actuators on FV-4101, FV-4105A/B and TV-4121 are sized for 1,211 psig: 2,900 ft pump shutoff head
at 0.947 specific gravity, plus 22 psig suction.
T-8
Noise
Spec. 2.4
Predicted noise is the factory figure for the trim at maximum flow, bare pipe, IEC 60534-8-3. We
sized the bodies to keep outlet velocity at or below Mach 0.3. Noise on the liquid valves and on the
flashing blowdown valve was not predicted, and we do not guarantee it.
T-9
LV-4140
Att. A item 7, remarks
Body is CF8M (316 stainless). Trim is the factory standard 416 stainless.
T-10
FV-4150
Att. A item 9; Att. D s.2
The solenoid valve is rated for Division 2. We will submit the area classification papers for the
positioner and limit switches with the drawings.
T-11
End connections
Att. A, lines
Both ends of each valve carry the body class. At PV-4120, PV-4130 and PV-4155 the outlet line is a
lower class, so the mating flange must match the valve. Reducers, mating flanges, bolting, gaskets
and installation are by others.
T-12
Solenoid valves
Att. A
120 VAC. Loss of power sends the valve to its air failure position.
T-13
Submittals
Spec. 1.4
Our lead times include three weeks for drawings. Approval time beyond that moves shipment day
for day.
5. Exceptions and clarifications: commercial
Our price is based on these terms. Please write them on the face of the order, as PT-7 clause 1 requires.
No.
Document and clause
Our position
C-1
RFQ 3.1; PT-7 cl. 11
Prices are for all twelve tags on one order. If tags or quantities change, we will requote the package.
Other changes are accepted with the price and delivery adjusted to match.
C-2
PT-7 cl. 3 and 4
Delivery F.O.B. Macon is accepted. We ship in two lots and invoice each lot when it ships.

--- page 4 of 6 ---
Kirkwood Valve & Controls, Inc.  |  Quotation Q26-0147, Rev. 0  |  RFQ OPC-26-0417
Page 4
No.
Document and clause
Our position
C-3
PT-7 cl. 5 and 6
One third of the order value is due with the order, $55,803 on the package total. The balance of each
shipment is due net 30 days from shipment. No 10 percent holdback. We release the valves to the
factory when the down payment arrives. Clause 6 needs the Director of Procurement to agree to this
in writing on the order.
C-4
PT-7 cl. 7; RFQ 3.4
Liquidated damages are not accepted. October 2 can be met if we have the order and down
payment by June 5.
C-5
PT-7 cl. 8
Factory warranty: 12 months from start-up or 18 months from shipment, whichever is first, repair or
replacement at the factory. Removal, reinstallation and lost production are not covered. Option O-3
extends the period.
C-6
PT-7 cl. 9
No liability for lost production or other consequential damages. Our total liability under the order,
including indemnity, is limited to the order value.
C-7
PT-7 cl. 12
If you cancel, you pay the factory cancellation charges at that date plus 10 percent. The charges rise
sharply once castings are poured.
All other terms of the RFQ and its attachments are accepted as written.
For Kirkwood Valve & Controls, Inc.
Margaret Stone
Date

--- page 5 of 6 ---
Kirkwood Valve & Controls, Inc.  |  Quotation Q26-0147, Rev. 0  |  RFQ OPC-26-0417
Page 5
6. Technical schedule: valves quoted
Item
Tag
Model
Body, in
Body material
and class
Trim
Rated
Cv
FL
xT
Seat
class
Packing
Actuator, air failure, extras
1
FV-4101
H200-03-600-WCB-STD136-H-4-P-A70-FO
3
A216 WCB
Class 600 RF
Standard, equal %, Stellite seating
surfaces
136
0.85
0.70
IV
PTFE
A70, fails open, handwheel
2
FV-4105A/B
H200-02-600-WCB-AC311.5-H-5-P-A70-FO
2
A216 WCB
Class 600 RF
AC3, 3-stage anti-cavitation, linear,
hardened 440C
11.5
0.97
-
V
PTFE
A70, fails open, limit
switches, solenoid
3
AV-4115
H210-01-600-WC9-FL4-H-5-G-A50-FC
1 angle
A217 WC9
Class 600 RF
FL, flashing service, linear, solid
Stellite tip and seat
4
0.82
0.62
V
Graphite
A50, fails closed, limit
switches
4
PV-4120
H200-06-600-WCB-LN2300-H-4-G-A70-FC
6
A216 WCB
Class 600 RF
LN2, drilled low noise, linear,
Stellite seating surfaces
300
0.90
0.78
IV
Graphite
A70, fails closed,
handwheel, limit switches
5
TV-4121
H100-01-600-WCB-STD4-H-5-P-A50-FC
1
A216 WCB
Class 600 RF
Standard, equal %, Stellite seating
surfaces
4
0.87
0.68
V
PTFE
A50, fails closed, solenoid
6
PV-4130
H200-06-300-WCB-LN1345-S-4-G-A50-FC
6
A216 WCB
Class 300 RF
LN1, slotted low noise, linear, 416
stainless
345
0.88
0.74
IV
Graphite
A50, fails closed, handwheel
7
LV-4140
H200-03-150-CF8M-STD136-S-4-P-A30-FO
3
A351 CF8M
Class 150 RF
Standard, equal %, 416 stainless
136
0.85
0.70
IV
PTFE
A30, fails open, handwheel
8
PV-4145
H200-06-150-WCB-STD394-S-4-P-A50-FC
6
A216 WCB
Class 150 RF
Standard, equal %, 416 stainless
394
0.85
0.70
IV
PTFE
A50, fails closed
9
FV-4150
H200-04-150-WCB-STD224-S-6-P-A30-FC
4
A216 WCB
Class 150 RF
Standard, equal %, 416 stainless
224
0.85
0.70
VI
PTFE
A30, fails closed, limit
switches, solenoid
10
PV-4155
H200-02-600-WCB-LN148-H-5-G-A50-FC
2
A216 WCB
Class 600 RF
LN1, slotted low noise, linear,
Stellite seating surfaces
48
0.88
0.74
V
Graphite
A50, fails closed
11
LV-4160
H200-04-150-WCB-STD224-S-4-P-A30-FO
4
A216 WCB
Class 150 RF
Standard, equal %, 416 stainless
224
0.85
0.70
IV
PTFE
A30, fails open
12
TV-4170A/B
H100-015-150-WCB-STD25-S-4-P-A30-FO
1-1/2
A216 WCB
Class 150 RF
Standard, equal %, 416 stainless
25
0.87
0.68
IV
PTFE
A30, fails open
O-2
Start-up valve
H100-01-600-WCB-AC34-H-5-P-A50-FC
1
A216 WCB
Class 600 RF
AC3, 3-stage anti-cavitation, linear,
hardened 440C
4
0.97
-
V
PTFE
A50, fails closed

--- page 6 of 6 ---
Kirkwood Valve & Controls, Inc.  |  Quotation Q26-0147, Rev. 0  |  RFQ OPC-26-0417
Page 6
7. Technical schedule: performance at the data sheet conditions
Required Cv
Percent travel
Noise at maximum
flow, dBA
Shutoff
required, psi
Actuator rating,
psi
Service
Item
Tag
Minimum
Normal
Maximum
Minimum
Normal
Maximum
1
FV-4101
6.72
27.9
50.7
23
59
74
Not predicted
1,211
1,440
No cavitation
2
FV-4105A/B
1.81
4.85
5.32
16
42
46
Not predicted
1,211
1,440
No cavitation
3
AV-4115
0.53
1.32
2.64
13
33
66
Not predicted
725
1,310
Flashing, choked flow
4
PV-4120
34.8
76.7
117
12
26
39
82
700
880
Choked flow
5
TV-4121
0.35
0.84
1.34
37
60
72
Not predicted
1,211
1,440
No cavitation
6
PV-4130
45.7
108
169
13
31
49
83
185
330
Not choked
7
LV-4140
6.78
29.5
51.0
23
61
74
Not predicted
135
550
No cavitation
8
PV-4145
29.0
89.9
171
33
62
78
82
75
330
Not choked
9
FV-4150
9.31
59.0
96.9
18
65
78
83
80
205
Not choked
10
PV-4155
7.47
15.1
23.1
16
32
48
84
700
980
Not choked
11
LV-4160
11.5
37.6
67.0
24
54
69
Not predicted
80
330
No cavitation
12
TV-4170A/B
2.45
6.71
10.3
40
66
77
Not predicted
85
205
No cavitation
Option O-2 start-up valve (Att. D s.5)
Flow, lb/h
Pressure drop, psi
Required Cv
Percent travel
Cavitation limit, psi
Cold fill
8,000
1,185
0.49
12
1,189
Warm-up
18,000
1,130
1.11
28
1,179
Pressure raise
30,000
675
2.37
59
1,164
Sized by ISA-75.01.01 including the pipe reducers, with nominal bores. Actuator ratings are at 60 psig air. The quantity 2 tags are identical valves.
```
