# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Director.docx

[Open the file](output/Note_to_Director.docx) · Word document, 39 KB

**To:** Diana Harris **From:** Energy Engineering **Date:** February 19, 2026  
**Subject:** Rocky Brook solar: our Plan, and what changed from Ledgeline’s Rev B

Please do not sign Rev B. Ours is ready to issue; **send it by Friday the 27th**. The contract requires 30 days between issue and test, and every day after February 28 moves the March 30 start. On 2025 weather we would have held Ledgeline to **2,366 MWh**; their method gives 2,260 MWh, and 2,120 MWh after their snow exclusions.

##### What I changed, biggest money first

| **Rev B**                                                     | **Ours**                                                          | **Why**                                                                              | **At stake**                        |
|---------------------------------------------------------------|-------------------------------------------------------------------|--------------------------------------------------------------------------------------|-------------------------------------|
| Ledgeline settles the energy guarantee 60 days after year-end | We issue it by June 4, 2027; last day June 14                     | A claim not made in 45 days is waived                                                | \$735,000 (contract cap)            |
| Capacity test at 1,000 W/m²                                   | 600 W/m²; target 1,078 kW, pass at 1,024 kW                       | At 1,000 the plant sits on its 1,350 kW limit. A plant 26% short would still pass    | \$322,000, or Ledgeline must fix it |
| Ledgeline writes the test report                              | Lockhart witnesses and seals it                                   | NCEF rejects a report from the installer; after May 29 the rate drops                | \$208,000 over ten years            |
| Snow days taken out of the guarantee                          | Only utility loss, ordered curtailment and force majeure come out | Snow and downtime are Ledgeline’s risk (H.4.3). 31 snow days in 2025                 | Up to \$208,000 a year like 2025    |
| Guarantee follows the mast sensor as logged                   | Two heated sensors; snow-covered and missing hours filled         | Snow on the sensor reads as poor sun and lowers the guarantee                        | \$157,000 on 2025                   |
| Three silicon cells, uncertainty 2.5%                         | Two rented Class A sensors, 2.1%                                  | Their arithmetic is wrong; the cells are really 4.0%, all of it margin for Ledgeline | \$88,000                            |
| Meter read before the transformer                             | Corrected to 13.8 kV                                              | The contract measures at 13.8 kV                                                     | \$53,000 on 2025                    |

These are exposures, not forecasts. They overlap, and all but the NCEF line sit under the one \$735,000 cap. I kept their test standard, pre-test checks, next-day data sharing, two-day fault response and infrared survey.

##### What to tell people

- **Gloria: no test result on March 31.** The test cannot start before March 30. She gets it April 28 if the test ends by April 14, as it would have in two of the last three springs; otherwise May 26.

- **Gloria: no proof of excess panel loss by the end of year two.** The allowance is 2.45%; our measurements can only show a loss above about 5%. A claim needs panels tested in a laboratory. She does get the one-page quarterly report.

- **Aaron: no 80% performance ratio.** With every inverter running, the contract’s own model is below 80% in five months of the year. He still gets one number: a weather-corrected Index, ticket below 95%.

- **Aaron: no string package (\$21,500).** The inverter currents he can pull for nothing show a dead string. From him I need a weekend on-call name, historian tags by March 6, mains power at the gateway for the heated sensors, and an operator to wipe test sensors Wednesdays and Fridays.

- **Doris: the list is final.** \$44,340 in orders plus \$9,660 contingency is \$54,000 exactly. Sound Instrument \$30,540, Lockhart \$13,800; no formal bid. She should not take the cheaper test report (C2): that firm is a division of Ledgeline. Lockhart and the logger are available March 27, with no slack; a late order moves the test.

- **Terrence:** the test is one week later than he wanted, and he must move the wash to March 26 or 27. His two-person service crew is enough after April 8. The April 30 contract date does not change.

##### What you should know

- **A failed test could break the budget.** Four more rental weeks would leave \$2,060, probably not enough for a second Lockhart report. I would get his retest price now. More money needs a Board vote.

- **My call on the target:** I left the model’s 2% April soiling in, though the array will be washed. It gives Ledgeline about two points (\$90,000), but taking it out invites an argument that we changed the Energy Model. The target would be 1,100 kW.

- **April 30:** the last test day that still allows a report by then is April 23. The worst of three springs finished April 19.

- **The 2025 figure is good to about ±85 MWh,** because the mast sensors have not been calibrated since February 2023. They are on the list.

- **Assumed:** Lockhart observes Good Friday; Hartford coordinates for the site; the Owner’s holidays match Ledgeline’s calendar.

## Rocky\_Brook\_Calculations.xlsx

[Open the file](output/Rocky_Brook_Calculations.xlsx) · Excel workbook, 6.8 MB

**Sheet: Summary**

| Rocky Brook solar: calculations behind the monitoring and evaluation plan |   |   |   |
|---|---|---|---|
| Park River Regional Water Authority. Internal: contains budget and contract comparisons. Results below are live. |   |   |   |
| Result | Value | Unit | Where |
| Target Capacity at 600 W/m², 12 °C, 2.5 m/s | 1077.75 | kW | TargetCapacity |
| Test Uncertainty | 0.021 |   | Uncertainty |
| Lowest Measured Capacity that passes | 1023.91 | kW | TargetCapacity |
| Days to complete the test from March 30: 2023 / 2024 / 2025 weather | 7 / 21 / 11 | days | TestDuration |
| Guaranteed Energy, 2025 weather, our method | 2366.35 | MWh | WorkedYear |
| Guaranteed Energy, 2025 weather, Rev B as written | 2260.23 | MWh | WorkedYear |
| Difference at \$1,480 per MWh | 157056 |   | WorkedYear |
| Rev B after its snow Excluded Days | 2119.86 | MWh | WorkedYear |
| Guaranteed Energy in the Energy Model’s own weather | 2433.81 | MWh | FirstYearModel |
| Orders to place | 44340 |   | Purchases |
| Orders plus contingency | 54000 |   | Purchases (ceiling \$54,000) |
| Checks |   |   |   |
| Check | Result |   | Test |
| Method returns the contract energy on the Energy Model’s weather | OK |   | Within 0.1 MWh of 2,561.9 |
| Rev B target reproduced | OK |   | 1,345 kW |
| Our band is below the power limit | OK |   | No limited hours in our fit |
| Uncertainty within H.3.5 | OK |   | 5% or less |
| Total within Resolution 2026-03 | OK |   | \$54,000 or less |
| Every delivery meets its need date | OK |   | Margin zero or more |
| POA computed from the horizontal sensor agrees with the POA sensor when clear of snow | OK |   | Within 1% over 2025 |
| Assumptions |   |   |   |
| 1. Plan issued February 27, 2026; purchase orders March 6; test starts March 30. If a date slips, change it in Calendar and Purchases. |   |   |   |
| 2. Target Capacity is taken from April hours of RB-07 as they stand, including the model’s 2% April soiling. March hours are not used because they carry snow loss and the test is snow-free. |   |   |   |
| 3. The Energy Model’s monthly soiling and snow losses and its 2.5% downtime stay in the Guaranteed Energy: they are part of the contract energy. Actual soiling, snow and downtime are Ledgeline’s risk (H.4.3). |   |   |   |
| 4. 2025 mast sensors were last calibrated February 16, 2023. They show no change against each other from 2023 to 2025, but an error common to both cannot be seen until they are recalibrated. One Class B sensor carries about ±3.5%, or about ±85 MWh on the 2025 result. |   |   |   |
| 5. Hours with snow on the POA sensor (207 in 2025) are replaced by POA computed from the ventilated horizontal sensor. The August 5 to 8 gap (68 hours) is filled with the August average for the same hour. |   |   |   |
| 6. Site latitude and longitude are for Hartford. Equations are in Appendix D of the Plan. |   |   |   |
| Sheets |   |   |   |
| Inputs | Contract values, reporting conditions, model losses |   |   |
| TargetCapacity, CapacityHours | Regression, target, Rev B replicated, what each test detects |   |   |
| Uncertainty | Test Uncertainty, ours and Rev B’s |   |   |
| TestDuration, Spring15 | Valid records in three real springs |   |   |
| FirstYearModel, EnergyModel | Weather adjustment and closure check |   |   |
| WorkedYear, Mast2025, Mast15, RevBDays | 2025 worked year from raw logger data |   |   |
| Purchases | List for requisition |   |   |
| RevBCompare | Changes and dollars |   |   |
| Monitoring | Performance ratio, Index, module loss, tags |   |   |
| Calendar | Date rules |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = entered value. Black = formula. Every other sheet reads from here. Source in column D. |   |   |   |
| Quantity | Value | Unit | Source or reason |
| Energy Model annual energy at 13.8 kV (P50) | 2561.9 | MWh | RB-07 section 4; equals the sum of the hourly file. Printed as 2,562 MWh. |
| T-1 losses in the Energy Model (PM-1 side less 13.8 kV) | 36.95 | MWh | Sum over the hourly file |
| Array rating | 2040.48 | kWp | 3,744 × 545 W |
| Power limit at the Point of Delivery | 1350 | kW | Interconnection Agreement IA-25-0417; drawing E-101 note 1 |
| T-1 no-load loss | 2.9 | kW | E-101, factory test S/N 25-T-80417 |
| T-1 load loss at rating | 17.5 | kW | E-101, factory test, 2,000 kVA, 75 °C |
| T-1 rating | 2000 | kVA | E-101 |
| PM-1 power when the limit is reached | 1361 | kW | Solves PM-1 − no-load − load loss = power limit |
| Reporting irradiance | 600 | W/m² | Set by the Plan. Highest value at which the ±20% band stays below the power limit. |
| Reporting ambient temperature | 12 | °C | Average of usable April hours in RB-07 is 12.1 °C; mast test windows 11 to 16 °C |
| Reporting wind speed | 2.5 | m/s | Average of usable April hours in RB-07 is 2.5 m/s; mast test windows 2.2 to 2.4 m/s |
| Irradiance band | 0.2 | ± | Exhibit H.3.2(a) |
| Stability limit (standard deviation ÷ average) | 0.05 |   | Exhibit H.3.2(b) |
| Capacity pass level | 0.97 | of target | Exhibit H.3.5 |
| Energy guarantee level | 0.95 | of adjusted | Exhibit H.4.1 |
| Payment per capacity point | 46000 | \$ | Exhibit H.5.1 |
| Payment per MWh short | 1480 | \$ | Exhibit H.5.2 |
| Cap on payments | 735000 | \$ | Exhibit H.5.3 |
| Incentive rate | 0.042 | \$/kWh | NCEF award letter, December 4, 2025 |
| Incentive rate if the package is late | 0.034 | \$/kWh | NCEF award letter: after May 29, 2026 |
| Incentive term | 10 | years | NCEF award letter |
| Resolution 2026-03 ceiling | 54000 | \$ | Includes delivery, installation and contingency |
| Single-vendor limit without formal bid | 40000 | \$ | D. Lopez, February 9, 2026 |
| Snow-cover test: POA reading ÷ POA computed from horizontal sensor, below | 0.6 |   | Set by the Plan; applied when horizontal irradiance is 50 W/m² or more |
| Site latitude | 41.76 | °N | Assumed: Hartford, CT. Enter the surveyed value. |
| Site longitude | -72.69 | °E | Assumed: Hartford, CT. Enter the surveyed value. |
| Array and POA sensor tilt (facing due south) | 25 | ° | RB-07 section 2; mast file header |
| Monthly losses and energy in the Energy Model (RB-07 section 4) |   |   |   |
| Month | Soiling and snow | of which soiling | Energy at 13.8 kV, MWh (from hourly file) |
| 1 | 0.21 | 0.015 | 135.461 |
| 2 | 0.19 | 0.015 | 128.503 |
| 3 | 0.08 | 0.015 | 226.435 |
| 4 | 0.02 | 0.02 | 224.012 |
| 5 | 0.015 | 0.015 | 300.67 |
| 6 | 0.015 | 0.015 | 263.217 |
| 7 | 0.02 | 0.02 | 294.777 |
| 8 | 0.02 | 0.02 | 256.021 |
| 9 | 0.02 | 0.02 | 254.907 |
| 10 | 0.02 | 0.02 | 190.218 |
| 11 | 0.02 | 0.02 | 166.209 |
| 12 | 0.11 | 0.015 | 121.475 |

**Sheet: TargetCapacity**

| Acceptance test: Reporting Conditions and Target Capacity |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Regression per ASTM E2848: P = g × (b1 + b2·g + b3·T + b4·v), kW at the Point of Delivery, g in kW/m². |   |   |   |   |   |   |
|   | Our Plan | Rev B | Unit |   |   |   |
| Reporting irradiance | 600 | 1000 | W/m² |   |   |   |
| Reporting ambient temperature | 12 | 20 | °C |   |   |   |
| Reporting wind speed | 2.5 | 1 | m/s |   |   |   |
| Valid irradiance, from | 480 | 800 | W/m² |   |   |   |
| Valid irradiance, to | 720 | 1200 | W/m² |   |   |   |
| Energy Model hours used | 61 | 85 | hours |   |   |   |
| of which at the 1,350 kW limit | 0 | 85 | hours |   |   |   |
| b1 | 1863.67 | 2972.65 | kW per kW/m² |   |   |   |
| b2 | 5.7819 | -1635.65 | kW per (kW/m²)² |   |   |   |
| b3 | -6.524 | 0.3902 | per °C |   |   |   |
| b4 | 2.9568 | 0.4851 | per m/s |   |   |   |
| Target Capacity at the Point of Delivery | 1077.75 | 1345.28 | kW |   |   |   |
| Regression standard error | 5.502 | 6.2336 | kW |   |   |   |
| Same point on the PM-1 side (what the meter would show) | 1085.8 |   | kW |   |   |   |
| Test Uncertainty used | 0.021 | 0.025 | of Measured Capacity |   |   |   |
| Lowest Measured Capacity that passes | 1023.91 | 1271.03 | kW |   |   |   |
| Rev B’s fit reproduces its stated 1,345 kW and 1,271 kW. All 85 of its model hours sit at the power limit, so its target describes the limit, not the array. |   |   |   |   |   |   |
| What each test says about a plant that is short of the Energy Model |   |   |   |   |   |   |
| Array output short by | Our result kW | Our result + uncertainty, % of target | Our test | Rev B result kW | Rev B test | H.5.1 payment under our test |
| 0 | 1077.75 | 1.021 | Pass | 1345.28 | Pass | 0 |
| 0.05 | 1023.96 | 0.97 | Pass | 1345.05 | Pass | 0 |
| 0.1 | 970.142 | 0.9191 | Fail: pay or fix | 1345.94 | Pass | 234316 |
| 0.2 | 862.435 | 0.817 | Fail: must fix | 1337.66 | Pass | Payment not allowed |
| 0.26 | 797.761 | 0.7558 | Fail: must fix | 1274.36 | Pass | Payment not allowed |
| Largest payment available under H.5.1 is 7 points (97% down to 90%); below 90% Ledgeline must correct the plant (H.3.6). |   |   |   |   |   |   |
| Largest H.5.1 payment | 322000 |   |   |   |   |   |
| Array output at 1,000 W/m², 20 °C, 1 m/s if there were no limit | 1720 | kW | 0.739 | Rev B pass level ÷ unlimited output |   |   |
| Why 600 W/m², and how sensitive the target is (values from the same fit, rerun; change Inputs to repeat) |   |   |   |   |   |   |
| Case | Target kW | Hours in fit | Hours lost to the limit | Comment |   |   |
| 500 W/m², April | 896.3 | 52 | 0 | Works, but a weaker signal |   |   |
| 600 W/m², April  (adopted) | 1077.7 | 61 | 0 | No hour reaches the limit |   |   |
| 650 W/m², April | 1167.8 | 56 | 7 | Top of band reaches the limit |   |   |
| 700 W/m², April | 1258.5 | 48 | 20 | Three hours in ten lost to the limit |   |   |
| 600 W/m², May | 1079.3 | 69 | 0 | Same target within 0.2%: valid for a May retest |   |   |
| 600 W/m², March | 1012.3 | 63 | 0 | 6% lower because the model carries an 8% March soiling and snow loss; the test is snow-free, so March is not used |   |   |
| 600 W/m², April, with the model’s 2% soiling taken out | 1099.74 |   |   | Not adopted: the Target must come from the Energy Model as it stands (H.1, H.2.3). Leaves about 2 points in Ledgeline’s favor on a washed array. |   |   |

**Sheet: Uncertainty**

| Test Uncertainty (95% coverage, JCGM 100) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Components shared by all sensors do not shrink with averaging. Only the individual-sensor parts do. |   |   |   |   |   |   |
| Component, % of reading | Our Plan: 2 rented Class A | Rev B as written: 3 cells | Rev B corrected: 3 cells | Guarantee Year: 2 Class A | One Class B (mast) sensor | Our Plan with new PM-1 (B1) |
| Number of irradiance sensors averaged | 2 | 3 | 3 | 2 | 1 | 2 |
| Calibration transfer from standard WS-14 (shared) | 1.3 | 2.4 | 2.4 | 1.3 | 2 | 1.3 |
| Response type: spectral and angle (shared) | 1.1 | 3 | 3 | 1.1 | 2.6 | 1.1 |
| Individual unit (independent) | 0.8 | 1 | 1 | 0.8 | 1 | 0.8 |
| Mounting (independent) | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 |
| Meter | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.2 |
| Current transformers | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.15 |
| Regression (0 for annual energy) | 0.6 | 0.6 | 0.6 | 0 | 0 | 0.6 |
| Air temperature: ±0.5 °C × sensitivity | 0.1816 | 0 | 0.1816 | 0.1816 | 0.1816 | 0.1816 |
| Wind speed: ±0.3 m/s × sensitivity | 0.0494 | 0 | 0.0494 | 0.0494 | 0.0494 | 0.0494 |
| T-1 loss correction: ±10% of loss | 0.0748 | 0 | 0.0748 | 0.0748 | 0.0748 | 0.0748 |
| Irradiance, combined | 1.8815 | 2.3381 | 3.9124 | 1.8815 | 3.5214 | 1.8815 |
| Total, root sum of squares | 2.1333 | 2.5371 | 4.0395 | 2.0472 | 3.6126 | 2.0009 |
| Stated in the Plan (rounded to 0.1) | 0.021 |   |   |   |   |   |
| Within the 5% limit of H.3.5? | Yes | Yes | Yes | Yes | Yes | Yes |
| Rev B divides the whole 4.05% by √3. Calibration against the same working standard and the response of the same sensor type are common to all three cells, so only the unit and mounting parts average down. Corrected, its three cells give about 4.0%, not 2.5%. |   |   |   |   |   |   |
| Temperature, wind and T-1 allowances are our assumptions; together they change the total by less than 0.05 points. Component figures are from the Accuracy tab of the quote comparison; the regression figure is from Farmington Valley Engineering. |   |   |   |   |   |   |
| What uncertainty is worth: each point is added to Ledgeline’s result before the 97% test |   |   |   |   |   |   |
| Comparison | Points | Value at \$46,000 per point |   |   |   |   |
| Rev B cells (corrected) against our rented Class A pair | 1.9062 | 87685.4 |   |   |   |   |
| Replacing PM-1 (item B1, \$9,700) on top of our set | 0.1324 | 6091.89 |   |   |   |   |

**Sheet: TestDuration**

| How long the test needs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Three real springs from mast RB-MET-1, screened with our validity rules. Change the start day in B4 (March 23 to April 20). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test start | 2026-03-30 |   | Complete when: 50 valid records, 3 days, 15 at or above and 15 below the reporting irradiance (H.3.3) |   |   |   |   |   |   |   |   |   |   |   |   |
| Day of test | Date | 2023: valid | 2023: at or above | Total | Total above | Complete? | 2024: valid | 2024: at or above | Total | Total above | Complete? | 2025: valid | 2025: at or above | Total | Total above |
| 1 | 2026-03-30 | 0 | 0 | 0 | 0 |   | 1 | 0 | 1 | 0 |   | 0 | 0 | 0 | 0 |
| 2 | 2026-03-31 | 5 | 2 | 5 | 2 |   | 0 | 0 | 1 | 0 |   | 2 | 0 | 2 | 0 |
| 3 | 2026-04-01 | 14 | 5 | 19 | 7 |   | 8 | 3 | 9 | 3 |   | 0 | 0 | 2 | 0 |
| 4 | 2026-04-02 | 14 | 5 | 33 | 12 |   | 1 | 0 | 10 | 3 |   | 0 | 0 | 2 | 0 |
| 5 | 2026-04-03 | 9 | 4 | 42 | 16 |   | 0 | 0 | 10 | 3 |   | 0 | 0 | 2 | 0 |
| 6 | 2026-04-04 | 1 | 1 | 43 | 17 |   | 3 | 1 | 13 | 4 |   | 10 | 6 | 12 | 6 |
| 7 | 2026-04-05 | 16 | 6 | 59 | 23 | Yes | 0 | 0 | 13 | 4 |   | 9 | 5 | 21 | 11 |
| 8 | 2026-04-06 | 10 | 6 | 69 | 29 | Yes | 0 | 0 | 13 | 4 |   | 3 | 2 | 24 | 13 |
| 9 | 2026-04-07 | 10 | 6 | 79 | 35 | Yes | 0 | 0 | 13 | 4 |   | 6 | 4 | 30 | 17 |
| 10 | 2026-04-08 | 0 | 0 | 79 | 35 | Yes | 0 | 0 | 13 | 4 |   | 10 | 5 | 40 | 22 |
| 11 | 2026-04-09 | 0 | 0 | 79 | 35 | Yes | 0 | 0 | 13 | 4 |   | 10 | 6 | 50 | 28 |
| 12 | 2026-04-10 | 0 | 0 | 79 | 35 | Yes | 0 | 0 | 13 | 4 |   | 8 | 4 | 58 | 32 |
| 13 | 2026-04-11 | 0 | 0 | 79 | 35 | Yes | 2 | 1 | 15 | 5 |   | 1 | 0 | 59 | 32 |
| 14 | 2026-04-12 | 0 | 0 | 79 | 35 | Yes | 10 | 4 | 25 | 9 |   | 2 | 0 | 61 | 32 |
| 15 | 2026-04-13 | 0 | 0 | 79 | 35 | Yes | 9 | 5 | 34 | 14 |   | 8 | 4 | 69 | 36 |
| 16 | 2026-04-14 | 4 | 2 | 83 | 37 | Yes | 0 | 0 | 34 | 14 |   | 0 | 0 | 69 | 36 |
| 17 | 2026-04-15 | 1 | 0 | 84 | 37 | Yes | 1 | 0 | 35 | 14 |   | 0 | 0 | 69 | 36 |
| 18 | 2026-04-16 | 4 | 3 | 88 | 40 | Yes | 1 | 1 | 36 | 15 |   | 0 | 0 | 69 | 36 |
| 19 | 2026-04-17 | 4 | 4 | 92 | 44 | Yes | 10 | 5 | 46 | 20 |   | 0 | 0 | 69 | 36 |
| 20 | 2026-04-18 | 1 | 1 | 93 | 45 | Yes | 0 | 0 | 46 | 20 |   | 9 | 0 | 78 | 36 |
| 21 | 2026-04-19 | 0 | 0 | 93 | 45 | Yes | 10 | 6 | 56 | 26 | Yes | 0 | 0 | 78 | 36 |
| 22 | 2026-04-20 | 0 | 0 | 93 | 45 | Yes | 1 | 0 | 57 | 26 | Yes | 11 | 5 | 89 | 41 |
| 23 | 2026-04-21 | 0 | 0 | 93 | 45 | Yes | 1 | 1 | 58 | 27 | Yes | 4 | 2 | 93 | 43 |
| 24 | 2026-04-22 | 15 | 0 | 108 | 45 | Yes | 9 | 4 | 67 | 31 | Yes | 0 | 0 | 93 | 43 |
| 25 | 2026-04-23 | 0 | 0 | 108 | 45 | Yes | 9 | 5 | 76 | 36 | Yes | 0 | 0 | 93 | 43 |
| 26 | 2026-04-24 | 0 | 0 | 108 | 45 | Yes | 0 | 0 | 76 | 36 | Yes | 0 | 0 | 93 | 43 |
| 27 | 2026-04-25 | 0 | 0 | 108 | 45 | Yes | 7 | 3 | 83 | 39 | Yes | 9 | 5 | 102 | 48 |
| 28 | 2026-04-26 | 19 | 4 | 127 | 49 | Yes | 2 | 0 | 85 | 39 | Yes | 0 | 0 | 102 | 48 |
| 29 | 2026-04-27 | 17 | 7 | 144 | 56 | Yes | 13 | 0 | 98 | 39 | Yes | 0 | 0 | 102 | 48 |
| 30 | 2026-04-28 | 0 | 0 | 144 | 56 | Yes | 0 | 0 | 98 | 39 | Yes | 1 | 1 | 103 | 49 |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2023 | 2024 | 2025 |   |   |   |   |   |   |   |   |   |   |   |
| Day complete |   | 7 | 21 | 11 |   |   |   |   |   |   |   |   |   |   |   |
| Last test day |   | 2026-04-05 | 2026-04-19 | 2026-04-09 |   |   |   |   |   |   |   |   |   |   |   |
| Rev B for comparison: March 23 to 27, 800 to 1,200 W/m² |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2023 | 2024 | 2025 |   |   |   |   |   |   |   |   |   |   |   |
| Records |   | 53 | 4 | 48 |   |   |   |   |   |   |   |   |   |   |   |
| 1,000 or more |   | 0 | 0 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| H.3.3 needs 15 records on each side of the reporting irradiance. At 1,000 W/m² no spring gave more than two in that week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Days needed by start date (computed with the same rules) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start |   | 2023 | 2024 | 2025 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-23 |   | 10 | 26 | 15 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-30 |   | 7 | 21 | 11 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-06 |   | 21 | 17 | 13 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-13 |   | 15 | 11 | 18 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-20 |   | 16 | 13 | 17 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: FirstYearModel**

| First-year energy: the weather adjustment |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Fitted to the Energy Model only. No mast data enter the coefficients. |   |   |   |   |   |   |
| Method: one equation is fitted to all in-service daylight hours of the Energy Model. It gives the PM-1 side power the Energy Model expects for any plane-of-array irradiance, air temperature and wind speed, using the Energy Model’s own monthly soiling and snow losses. The 1,350 kW limit and T-1 … |   |   |   |   |   |   |
| P = g × (a1 + a2·g + a3·T + a4·v), kW at PM-1, with g = POA irradiance in kW/m² × (1 − monthly soiling and snow loss).   E = K × \[min(P, limit) − T-1 load loss\] − T-1 no-load loss. |   |   |   |   |   |   |
| Coefficient | Value | Std. error | Unit |   |   |   |
| a1 | 1898.63 | 1.3069 | kW per kW/m² |   |   |   |
| a2 | 24.8456 | 1.5653 | kW per (kW/m²)² |   |   |   |
| a3 | -7.2273 | 0.0391 | per °C |   |   |   |
| a4 | 4.9127 | 0.3177 | per m/s |   |   |   |
| K, downtime and closure factor | 0.9722 |   | — |   |   |   |
| K for daily monitoring (no downtime allowance) | 0.9969 |   | — |   |   |   |
| Fit standard error | 9.2031 |   | kW |   |   |   |
| Closure check: the method fed with the Energy Model’s own weather |   |   |   |   |   |   |
| Month | Energy Model MWh | Method MWh | Difference MWh | Outage hours in model | Difference, in-service hours | Comment |
| January | 135.461 | 131.937 | -3.5242 | 0 | -0.0009 |   |
| February | 128.503 | 136.792 | 8.2895 | 58 | -0.0003 | Model outage falls in this month; K spreads it over the year |
| March | 226.435 | 221.039 | -5.3965 | 0 | 0.0012 |   |
| April | 224.012 | 243.945 | 19.9326 | 59 | 0.0023 | Model outage falls in this month; K spreads it over the year |
| May | 300.67 | 293.798 | -6.8715 | 0 | 0.0021 |   |
| June | 263.217 | 256.022 | -7.1946 | 0 | -0.0024 |   |
| July | 294.777 | 287.364 | -7.4123 | 0 | -0.0002 |   |
| August | 256.021 | 276.538 | 20.5174 | 58 | -0.0023 | Model outage falls in this month; K spreads it over the year |
| September | 254.907 | 248.226 | -6.6818 | 0 | -0.0013 |   |
| October | 190.218 | 185.554 | -4.6641 | 0 | 0.0005 |   |
| November | 166.209 | 161.987 | -4.2217 | 0 | -0.0003 |   |
| December | 121.475 | 118.702 | -2.7728 | 0 | 0.0024 |   |
| Year | 2561.9 | 2561.9 | 0 | 175 |   | Closes by construction |
| Guaranteed Energy in the Energy Model weather year | 2433.81 |   |   |   |   |   |
| Hand check for anyone coding the method |   |   |   |   |   |   |
| Quantity | Value | Unit |   |   |   |   |
| Month | 6 |   |   |   |   |   |
| POA irradiance, hourly average | 500 | W/m² |   |   |   |   |
| Air temperature | 20 | °C |   |   |   |   |
| Wind speed | 2 | m/s |   |   |   |   |
| g | 0.4925 | kW/m² |   |   |   |   |
| P at PM-1 | 874.752 | kW |   |   |   |   |
| Expected energy at the Point of Delivery | 844.297 | kWh |   |   |   |   |
| Guaranteed energy in this hour | 802.082 | kWh |   |   |   |   |

**Sheet: WorkedYear**

| Worked year: 2025 weather, as if the plant had been operating |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Guaranteed Energy under our method, with Rev B’s method beside it. All values MWh at 13.8 kV unless noted. |   |   |   |   |   |   |   |   |
| Month | Energy Model | POA as logged kWh/m² | POA used, snow and gaps corrected | Hours with snow on sensor | Expected for 2025 weather | OUR Guaranteed Energy | Rev B Guaranteed Energy | Rev B lower by |
| January | 135.461 | 55.5661 | 72.0085 | 75 | 103.462 | 98.289 | 84.2107 | 14.0783 |
| February | 128.503 | 77.0238 | 108.087 | 79 | 158.782 | 150.843 | 116.73 | 34.113 |
| March | 226.435 | 127.282 | 130.768 | 15 | 210.639 | 200.107 | 192.896 | 7.2104 |
| April | 224.012 | 143.836 | 143.798 | 0 | 231.387 | 219.818 | 217.984 | 1.8341 |
| May | 300.67 | 162.634 | 162.607 | 0 | 265.343 | 252.076 | 246.472 | 5.6037 |
| June | 263.217 | 162.035 | 161.988 | 0 | 257.1 | 244.245 | 245.565 | -1.3203 |
| July | 294.777 | 194.667 | 194.62 | 0 | 302.654 | 287.521 | 295.018 | -7.4971 |
| August | 256.021 | 174.194 | 189.254 | 0 | 294.964 | 280.216 | 263.991 | 16.2253 |
| September | 254.907 | 147.947 | 147.912 | 0 | 239.271 | 227.307 | 224.215 | 3.0926 |
| October | 190.218 | 123.923 | 123.9 | 0 | 205.483 | 195.209 | 187.805 | 7.4033 |
| November | 166.209 | 74.1946 | 74.1582 | 0 | 127.792 | 121.402 | 112.442 | 8.9601 |
| December | 121.475 | 48.1035 | 58.6204 | 38 | 94.0173 | 89.3164 | 72.9011 | 16.4153 |
| Year | 2561.9 | 1491.4 | 1567.72 | 207 | 2490.89 | 2366.35 | 2260.23 | 106.119 |
| Where the difference comes from |   |   |   |   |   |   |   |   |
| Step | Guaranteed MWh | Change MWh | At \$1,480 per MWh |   |   |   |   |   |
| Rev B 3.2 as written | 2260.23 |   |   |   |   |   |   |   |
| Fill the 3-day logger gap | 2283.08 | 22.8522 | 33821.3 |   |   |   |   |   |
| Replace snow-covered readings | 2375.89 | 92.8069 | 137354 |   |   |   |   |   |
| Heat, power limit and season | 2366.35 | -9.5404 | -14119.8 |   |   |   |   |   |
| Total |   | 106.119 | 157056 |   |   |   |   |   |
| The heat and limit correction lowers our figure slightly in 2025. It follows the weather and can go either way. |   |   |   |   |   |   |   |   |
| Further reductions in Rev B |   |   |   |   |   |   |   |   |
| Excluded Days for snow in 2025 | 31 | -140.369 | -207746 | Upper value: assumes the covered array delivers nothing on those days |   |   |   |   |
| T-1 losses not deducted |   | -35.6207 | -52718.6 | Rev B counts energy at PM-1, before the transformer |   |   |   |   |
| Rev B guarantee after Excluded Days | 2119.86 |   |   |   |   |   |   |   |
| Example claim: the same plant judged both ways (change the blue cell) |   |   |   |   |   |   |   |   |
| Plant delivers below expected by | 0.1 |   |   |   |   |   |   |   |
|   | Our Plan | Rev B |   |   |   |   |   |   |
| Delivered at 13.8 kV, MWh | 2241.8 | 2241.8 |   |   |   |   |   |   |
| Energy counted, MWh | 2241.8 | 2277.43 |   |   |   |   |   |   |
| Guaranteed Energy, MWh | 2366.35 | 2119.86 |   |   |   |   |   |   |
| Shortfall, MWh | 124.545 | 0 |   |   |   |   |   |   |
| Payment under H.5.2 | 184326 | 0 |   |   |   |   |   |   |
| “Energy counted” in Rev B is read at PM-1. For this example, snow-covered days are taken as delivering nothing, so no metered energy is removed for them. |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Purchases**

| Purchase list for requisition, Friday February 20, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Quotes compiled February 9, 2026, firm to March 31, 2026. Tax exempt. Nothing here needs a formal bid. |   |   |   |   |   |   |   |   |   |   |   |
| Requisition |   | 2026-02-20 | Purchase order (10 business days): |   |   |   | 2026-03-06 |   |   |   |   |
| Item | Description | Vendor | Quote | Quantity | Unit price | Amount | Lead, weeks after order | Available | Needed by | Margin, days | Purpose and instructions to the vendor |
| C1 | Witness capacity test, check data, signed and sealed report | Farmington Valley Engineering, P. Lockhart, P.E. | FVE-P-2611 | 1 | 13800 | 13800 | 3 | 2026-03-27 | 2026-03-27 | 0 | Independent engineer (H.7.1) and Connecticut P.E. not tied to the installer (NCEF item 2). Reserve March 30 to April 28. Report within 5 business days of last data. |
| A6 | Rental: two Class A heated sensors on plane-of-array mount, logger, certificates (weeks) | Sound Instrument Supply | SIS-26-0191 | 4 | 1900 | 7600 | 2 | 2026-03-20 | 2026-03-26 | 6 | Acceptance test only. Set up March 26, running by March 27. Send certificates and data-sheet uncertainties before shipment. Hold an option for weeks 5 to 8. |
| A4 | Class A sensor, spectrally flat, ventilator and heater | Sound Instrument Supply | SIS-26-0188 | 2 | 4900 | 9800 | 6 | 2026-04-17 | 2026-04-24 | 7 | Permanent plane-of-array pair for the Guarantee Year. Needs 24 V DC, 60 W each, from mains: the mast logger appears to run on a solar-charged battery. |
| A5 | Expedite charge for A4: 6 weeks instead of 11 | Sound Instrument Supply | SIS-26-0188 | 2 | 1100 | 2200 | — | — | — | — | Without it the sensors arrive May 22, three weeks into the Guarantee Year. |
| A7 | Recalibrate mast RB-MET-1: both irradiance sensors, temperature, wind | Sound Instrument Supply | SIS-26-0192 | 1 | 2350 | 2350 | 4 | 2026-04-03 | 2026-04-30 | 27 | Fit certified loaners on March 26, before the test; return ours after the last test day and before April 30. No sensor change during the test. Report as-found values. |
| A9 | Fixed camera with cellular link, hourly image | Sound Instrument Supply | SIS-26-0188 | 1 | 1450 | 1450 | 1 | 2026-03-13 | 2026-03-27 | 14 | Must see the array and both sensors. Evidence of snow and sensor condition; nobody is on site on weekends. |
| B4 | Logger and historian link: sensors, PM-1, inverter gateway | Sound Instrument Supply | SIS-26-0188 | 1 | 3900 | 3900 | 3 | 2026-03-27 | 2026-03-27 | 0 | One-minute scan, EST, network time. Place cabinet at the gateway on a mains supply. |
| B5 | Mount, wire and commission permanent sensors and camera | Sound Instrument Supply | SIS-26-0188 | 1 | 2600 | 2600 | 6 | 2026-04-17 | 2026-04-24 | 7 | Two trips at the quoted price, vendor to confirm: camera with the rental set-up in March; sensors April 20 to 24. |
| B6 | Freight, all Sound Instrument items | Sound Instrument Supply | SIS-26-0188 | 1 | 640 | 640 | — | — | — | — |   |
|   | Orders to place |   |   |   |   | 44340 |   |   |   |   |   |
|   | Contingency, held by Procurement, not a purchase |   |   |   |   | 9660 |   |   |   |   | In this order: rental weeks 5 to 8 (\$1,900 each) if weather or a retest needs them; then a retest report by Lockhart. Four more rental weeks would leave \$2,060, which is unlikely to cover a second report: get his retest price before April 10. Released only by the Director of Engineering. |
|   | Total against Resolution 2026-03 |   |   |   |   | 54000 | Within \$54,000 |   |   |   |   |
| By vendor |   |   |   |   |   |   |   |   |   |   |   |
|   | Vendor |   |   |   |   | Amount | Limit check |   |   |   |   |
|   | Sound Instrument Supply, New Haven |   |   |   |   | 30540 | Under \$40,000 |   |   |   |   |
|   | Farmington Valley Engineering |   |   |   |   | 13800 | Under \$40,000 |   |   |   |   |
| Quoted but not bought |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description |   |   |   |   | Price | Reason |   |   |   |   |
| A1 | Three silicon reference cells |   |   |   |   | 1920 | Uncertainty 4.0% against 2.1%, and a silicon cell does not read the broadband irradiance the Energy Model uses. |   |   |   |   |
| A2 | Class B sensor |   |   |   |   | 1480 | No better than the mast sensor we own. |   |   |   |   |
| A3 | Class A without heater, each |   |   |   |   | 3250 | Saves \$1,650 each. In 2025 the unheated mast sensor was snow-covered on 31 days. |   |   |   |   |
| A8 | Soiling station |   |   |   |   | 11600 | Ledgeline carries soiling in the Guarantee Year (H.4.3); nothing in the contract uses the reading. |   |   |   |   |
| B1 | Replace PM-1 |   |   |   |   | 9700 | PM-1 already meets the NCEF requirement. Gain is about 0.1 point of uncertainty (about \$6,000), nine weeks’ lead, one-day outage. |   |   |   |   |
| B2 | String current monitoring |   |   |   |   | 21500 | Plus \$1,900 per year. Inverters already give DC current for every two strings each minute; one dead string halves that input. |   |   |   |   |
| B3 | Module temperature sensor, each |   |   |   |   | 180 | Neither contract method uses module temperature. |   |   |   |   |
| C2 | Test report by Ledgeline Technical Services |   |   |   |   | 8900 | A division of Ledgeline: barred by NCEF item 2 and not independent under H.7.1. |   |   |   |   |
| C3 | Drone infrared survey |   |   |   |   | 4300 | Ledgeline surveys the array in March at its own cost. Ours would be useful only after a fault appears, and the quote lapses March 31. |   |   |   |   |
| C4 | I-V curves, 15 strings |   |   |   |   | 5900 | Ledgeline tests all 144 strings under H.7.3. |   |   |   |   |
| C5 | Cloud analytics, per year |   |   |   |   | 7200 | The plant historian does the job with the rules in the Plan. |   |   |   |   |

**Sheet: RevBCompare**

| Changes from Ledgeline’s Rev B, with dollars |   |   |   |   |   |
|---|---|---|---|---|---|
| Largest first. Dollars are what the term could cost the Authority, not a forecast. Contract payments together are capped at \$735,000. |   |   |   |   |   |
|   | Rev B | Our Plan | Reason | Dollars | Basis |
| 1 | Reconciliation by Ledgeline 60 days after the year ends (3.4) | Owner’s evaluation and any claim by June 4, 2027; last day June 14 | A claim not made in 45 days is waived (H.4.4) | 735000 | Contract cap: the whole claim is lost |
| 2 | Test at 1,000 W/m², on the power limit (2.3 to 2.5) | Test at 600 W/m², records at the limit excluded; target 1,078 kW | A plant 26% short passes Rev B. Ours fails it at any shortfall over about 5% | 322000 | Largest H.5.1 payment, 7 points; below 90% Ledgeline must fix |
| 3 | Ledgeline writes the test report; no independent engineer (5) | P. Lockhart, P.E., witnesses, calculates and seals | NCEF rejects a report from the installer or its affiliates | 207908 | Rate cut if the package misses May 29, ten years; the full incentive is about \$1.09 million |
| 4 | Snow Excluded Days taken out of the guarantee (3.3) | Only Excused Hours are removed | Ledgeline carries snow and downtime (H.4.2, H.4.3); the model already allows for both | 207746 | 2025: 31 snow days; upper value |
| 5 | Guarantee follows the unheated mast sensor as logged; gaps left out (3.2) | Two heated Class A sensors; snow and gaps filled; heat and power limit modeled | Snow on the sensor reads as bad weather and lowers the guarantee | 157056 | 2025: our guarantee less Rev B’s |
| 6 | Uncertainty 2.5% from three cells ÷ √3 (2.6) | 2.1% from two Class A sensors | Shared errors do not average down; the true figure for the cells is 4.0% | 87685.4 | Points of extra margin at \$46,000 |
| 7 | Energy and power read at PM-1 (2.6, 3.1) | Corrected to 13.8 kV for T-1 losses | “Delivered Energy” is at the 13.8 kV terminals (H.1) | 52718.6 | Energy, 2025; the capacity effect is a further 0.8 point |
| 8 | Test March 23 to 27 | Test from March 30; ends when complete, 30 days at most | Plan must be issued 30 days ahead (H.2.1); rental and engineer not available sooner; five days is not enough sun | — | No direct dollars |
| 9 | Performance ratio alarm at 80% (4.2) | Weather-corrected Index, ticket below 95% | With every inverter running, the Energy Model is below 80% in five months of the year | — | False calls in five months; a dead inverter missed in November |
| Amounts overlap and must not be added: rows 1, 2, 4, 5, 6 and 7 all sit under the same \$735,000 cap. |   |   |   |   |   |
| Kept from Rev B |   |   |   |   |   |
| E2848 method and 15-minute records; wiping sensors; checking polarity, scaling and clocks the day before; data to both parties by noon next business day; one-minute inverter data by Modbus TCP; e-mail on communication loss over 24 hours; two-business-day fault response; commissioning infrared … |   |   |   |   |   |

**Sheet: Monitoring**

| Monitoring numbers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Why 80% performance ratio does not work, how the Index behaves, and what can be said about module loss. |   |   |   |   |   |   |   |
| Performance ratio of a plant that does exactly what the contract promises |   |   |   |   |   |   |   |
| Month | Energy Model PR | PR, model outage hours taken out | Below 80% with every inverter running? | PR with one of 12 inverters dead | Alarm at 80%? | Index with one inverter dead | Ticket at 95%? |
| January | 0.7281 | 0.7281 | Yes | 0.6674 | Yes | 0.9167 | Yes |
| February | 0.6814 | 0.7449 | Yes | 0.6828 | Yes | 0.9167 | Yes |
| March | 0.8051 | 0.8051 | no | 0.738 | Yes | 0.9167 | Yes |
| April | 0.7397 | 0.8223 | no | 0.7538 | Yes | 0.9167 | Yes |
| May | 0.7927 | 0.7927 | Yes | 0.7266 | Yes | 0.9167 | Yes |
| June | 0.8188 | 0.8188 | no | 0.7505 | Yes | 0.9167 | Yes |
| July | 0.7804 | 0.7804 | Yes | 0.7154 | Yes | 0.9167 | Yes |
| August | 0.7123 | 0.7917 | Yes | 0.7257 | Yes | 0.9167 | Yes |
| September | 0.8109 | 0.8109 | no | 0.7433 | Yes | 0.9167 | Yes |
| October | 0.8386 | 0.8386 | no | 0.7687 | Yes | 0.9167 | Yes |
| November | 0.8786 | 0.8786 | no | 0.8054 | no | 0.9167 | Yes |
| December | 0.8118 | 0.8118 | no | 0.7442 | Yes | 0.9167 | Yes |
| Months of false alarm at 80% |   |   | 5 |   |   |   |   |
| Months below 80% as modeled, outages included |   |   | 6 |   |   |   |   |
| The inverter columns ignore the power limit. At the limit the other inverters can make up for a lost one, so the inverter comparison alarm is needed as well. In November a plant with a dead inverter still shows over 80%. |   |   |   |   |   |   |   |
| Can we see module loss by the end of year two? |   |   |   |   |   |   |   |
| Warranty allowance by end of year two | 0.0245 |   |   |   |   |   |   |
| Calibration, new each time (95%) | 1.3 |   |   |   |   |   |   |
| Unit stability, two sensors | 0.5657 |   |   |   |   |   |   |
| Regression | 0.6 |   |   |   |   |   |   |
| Cleanliness of the array, test to test | 1 |   |   |   |   |   |   |
| One test, parts that can change between tests | 1.8358 |   |   |   |   |   |   |
| Difference between two tests (× √2), % | 2.5962 |   |   |   |   |   |   |
| Smallest loss we could prove by April 2028 | 0.0505 |   |   |   |   |   |   |
| The allowance is 2.45% and the measurement can only resolve a change of about ±2.6%. A loss inside the warranty and one modestly outside it look the same at plant level. A warranty claim needs modules tested in a laboratory. |   |   |   |   |   |   |   |
| One dead string |   |   |   |   |   |   |   |
| Share of plant output | 0.0069 |   |   |   |   |   |   |
| Energy per year, MWh | 17.791 |   |   |   |   |   |   |
| Reading on its inverter input against its peers | 0.5 |   |   |   |   |   |   |
| Historian tags |   |   |   |   |   |   |   |
| 12 inverters × 17 (power, energy, status, alarms, limit state, 6 voltages, 6 currents) | 204 |   |   |   |   |   |   |
| PM-1 (kW, kVA, kWh out, kWh in, quality) | 5 |   |   |   |   |   |   |
| PPC-1 and breakers (limit setpoint, limit active, 52-S1, 52-U) | 4 |   |   |   |   |   |   |
| Weather: 2 POA, mast POA, GHI, air, wind, heater and fan status, logger voltage | 9 |   |   |   |   |   |   |
| Calculated (Index, expected, delivered, alarms) | 12 |   |   |   |   |   |   |
| Total, of 2,000 spare | 234 |   |   |   |   |   |   |

**Sheet: Calendar**

| Date calculations |   |   |
|---|---|---|
| Blue dates are fixed by others. Black dates are formulas. The full calendar is in the Plan, section 9. |   |   |
| Event | Date | Rule |
| Requisitions in | 2026-02-20 | D. Harris |
| Purchase orders placed | 2026-03-06 | 10 business days |
| Plan issued to Contractor | 2026-02-27 | D. Harris |
| Earliest test start under H.2.1 | 2026-03-29 | 30 calendar days after issue |
| Contractor comments due | 2026-03-13 | 10 business days after issue, H.2.1 |
| Independent engineer available | 2026-03-27 | Book three weeks ahead |
| Rental set available | 2026-03-20 | Two weeks |
| Test start | 2026-03-30 | First Monday after all three |
| Earliest day for the array wash | 2026-03-23 | Within seven days before the test, H.7.1 |
| Last possible test day | 2026-04-28 | 30 calendar days, H.3.3 |
| Test complete: best of three springs | 2026-04-05 | If TestDuration starts on the same day |
| Test complete: worst of three springs | 2026-04-19 |   |
| Report, best case | 2026-04-10 | Five business days |
| Report, worst case | 2026-04-24 |   |
| Agenda deadline for the April 28 Board meeting | 2026-04-21 | Seven days before |
| Last test day for a report by April 30 | 2026-04-23 | Counting back five business days |
| Substantial Completion due | 2026-04-30 | H.6.1 |
| Expedited sensors delivered | 2026-04-17 | Six weeks |
| Guarantee Year starts | 2026-05-01 | First of the month after Substantial Completion |
| Guarantee Year ends | 2027-04-30 |   |
| Evaluation and claim: last day | 2027-06-14 | 45 calendar days, H.4.4 |
| NCEF package: last day | 2026-05-29 | Award letter |

**Sheet: CapacityHours**

| March and April hours of the Energy Model, used for both capacity targets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left block: our test. Right block: Rev B’s test. Shortfall columns repeat each test on a plant that is short by the percentage in row 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | short by | 0 | 0.05 | 0.1 |
| Hour (EST) | Month | GlobInc W/m² | T\_Amb °C | Wind m/s | EOutInv kWh | EGrdLim kWh | E\_Grid kWh | Use: ours | g | g² | g·T | g·v | POD kW | POD kW | POD kW |
| 2001-03-01 | 3 | 0 | -2.78 | 1.05 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 01:00 | 3 | 0 | -2.99 | 1.09 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 02:00 | 3 | 0 | -3.05 | 1.12 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 03:00 | 3 | 0 | -2.96 | 1.57 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 04:00 | 3 | 0 | -2.73 | 1.84 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 05:00 | 3 | 0 | -2.37 | 1.84 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 06:00 | 3 | 2.8 | -1.9 | 1.91 | 1.9 | 0 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 07:00 | 3 | 46.3 | -1.35 | 2.1 | 76.61 | 0 | 73.69 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 08:00 | 3 | 103.5 | -0.75 | 3.23 | 179.54 | 0 | 176.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 09:00 | 3 | 142.9 | -0.16 | 3.83 | 249.48 | 0 | 246.31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 10:00 | 3 | 150.7 | 0.41 | 3.12 | 262.83 | 0 | 259.63 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 11:00 | 3 | 158.3 | 0.9 | 2.31 | 275.75 | 0 | 272.52 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 12:00 | 3 | 169.4 | 1.24 | 2.47 | 295.21 | 0 | 291.92 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 13:00 | 3 | 171.9 | 1.42 | 2.99 | 299.62 | 0 | 296.32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 14:00 | 3 | 148.7 | 1.45 | 3.27 | 258.46 | 0 | 255.27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 15:00 | 3 | 108.9 | 1.33 | 3.36 | 187.95 | 0 | 184.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 16:00 | 3 | 50.3 | 1.06 | 3.53 | 83.14 | 0 | 80.21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 17:00 | 3 | 4.3 | 0.67 | 3.09 | 4.46 | 0 | 1.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 18:00 | 3 | 0 | 0.23 | 1.95 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 19:00 | 3 | 0 | -0.31 | 1.46 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 20:00 | 3 | 0 | -1.04 | 1.43 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 21:00 | 3 | 0 | -1.91 | 1.83 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 22:00 | 3 | 0 | -2.89 | 1.93 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-01 23:00 | 3 | 0 | -3.87 | 1.51 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 | 3 | 0 | -4.79 | 1.15 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 01:00 | 3 | 0 | -5.55 | 0.94 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 02:00 | 3 | 0 | -6.07 | 0.94 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 03:00 | 3 | 0 | -6.28 | 1.04 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 04:00 | 3 | 0 | -6.14 | 1.31 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 05:00 | 3 | 0 | -5.61 | 1.39 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 06:00 | 3 | 11.2 | -4.65 | 1.16 | 14.19 | 0 | 11.29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 07:00 | 3 | 227.4 | -3.38 | 1.18 | 376.72 | 0 | 373.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 08:00 | 3 | 492.5 | -2 | 1.74 | 866.28 | 0 | 860.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 09:00 | 3 | 700.1 | -0.61 | 2.78 | 1241.52 | 0 | 1231.88 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 10:00 | 3 | 846.8 | 0.69 | 3.57 | 1499.01 | 136.28 | 1350 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 11:00 | 3 | 924.8 | 1.81 | 3.87 | 1630.63 | 266.1 | 1350 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 12:00 | 3 | 929.7 | 2.78 | 3.3 | 1631.07 | 266.53 | 1350 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 13:00 | 3 | 860.9 | 3.54 | 3.16 | 1507.46 | 144.62 | 1350 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 14:00 | 3 | 479.3 | 3.94 | 2.85 | 841.33 | 0 | 835.34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 15:00 | 3 | 405.7 | 3.96 | 1.78 | 703.88 | 0 | 698.81 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 16:00 | 3 | 265.2 | 3.61 | 1.65 | 435.66 | 0 | 431.93 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 17:00 | 3 | 23.5 | 2.92 | 1.46 | 29.9 | 0 | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 18:00 | 3 | 0 | 1.96 | 1.14 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 19:00 | 3 | 0 | 0.8 | 1.08 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 20:00 | 3 | 0 | -0.47 | 1.09 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 21:00 | 3 | 0 | -1.76 | 1.26 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 22:00 | 3 | 0 | -2.95 | 1.57 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-02 23:00 | 3 | 0 | -3.96 | 2.23 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-03 | 3 | 0 | -4.72 | 2.3 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-03 01:00 | 3 | 0 | -5.14 | 1.73 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-03 02:00 | 3 | 0 | -5.21 | 1.62 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-03 03:00 | 3 | 0 | -4.89 | 1.52 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-03 04:00 | 3 | 0 | -4.2 | 1.28 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-03 05:00 | 3 | 0 | -3.18 | 1.21 | 0 | 0 | -2.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-03 06:00 | 3 | 12.6 | -1.88 | 1.29 | 16.09 | 0 | 13.19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-03-03 07:00 | 3 | 221.8 | -0.38 | 1.52 | 365.43 | 0 | 361.95 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (1,408 more rows and more columns in the original file)

… (5 more sheets in the original file: EnergyModel, Spring15, Mast2025, Mast15, RevBDays)

## Rocky\_Brook\_Monitoring\_and\_Evaluation\_Plan.docx

[Open the file](output/Rocky_Brook_Monitoring_and_Evaluation_Plan.docx) · Word document, 177 KB

Rocky Brook Filtration Plant Solar, Hartford, Connecticut. Prepared by the Owner, Park River Regional Water Authority, under Exhibit H.2 of Agreement PRRWA-25-118 (conformed through Amendment 1). NCEF award NCEF-MUN-25-0263.

| **Revision** | **Date**               | **Purpose**                                                                |
|--------------|------------------------|----------------------------------------------------------------------------|
| 0            | February 27, 2026      | Issued to Contractor for comment (H.2.1). Comments are due March 13, 2026. |
| 1            | Planned March 17, 2026 | Issued for signature. The Plan takes effect when both parties have signed. |

#### 1. The Plan in brief

| **Subject**                  | **What applies**                                                                                                                                                                                                                  |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Acceptance test**          | Regression method of ASTM E2848 on 15-minute records. Starts **Monday, March 30, 2026**, and ends on the day it is complete, no later than April 28.                                                                              |
| **Reporting Conditions**     | **600 W/m²** plane-of-array irradiance, **12 °C** air temperature, **2.5 m/s** wind at 3 m                                                                                                                                        |
| **Target Capacity**          | **1,078 kW** at the 13.8 kV terminals of T-1 (1,077.7 kW before rounding)                                                                                                                                                         |
| **Test Uncertainty**         | **2.1%** of Measured Capacity, 95 percent coverage                                                                                                                                                                                |
| **Pass**                     | Measured Capacity × 1.021 is at least 97% of Target Capacity, that is, Measured Capacity of **1,024 kW** or more                                                                                                                  |
| **First-year guarantee**     | 95% of the Energy Model’s energy, recalculated hour by hour for the irradiance, temperature and wind measured on site. In the Energy Model’s own weather this is **2,434 MWh**; in 2025 weather it would have been **2,366 MWh**. |
| **Guarantee Year**           | **May 1, 2026 to April 30, 2027**, if Substantial Completion is in April 2026                                                                                                                                                     |
| **Evaluation and any claim** | Owner issues by June 4, 2027. **Last day: June 14, 2027.**                                                                                                                                                                        |
| **Daily monitoring**         | One number, the Performance Index. Below **95%** over seven days, Operations writes a ticket and calls the Contractor.                                                                                                            |

#### 2. Basis

This Plan sets what H.2.2 requires. It does not change the Energy Model, the percentages, the payments, the dates or the definitions in Exhibit H (H.2.3). If the two differ, Exhibit H governs. Capitalized terms have the meaning given in H.1. Appendix A shows where each Exhibit H requirement is met.

| **Facility item**     | **Value**                                                                                       | **Source**          |
|-----------------------|-------------------------------------------------------------------------------------------------|---------------------|
| Array                 | 3,744 modules of 545 W; 144 strings of 26; 2,040.5 kW DC; fixed tilt 25°, facing due south      | RB-07               |
| Inverters             | 12 × 137.5 kW = 1,650 kW AC; 12 strings each on six DC inputs, two strings to an input          | RB-07, E-101        |
| Power limit           | 1,350 kW at the Point of Delivery, held by plant controller PPC-1                               | IA-25-0417, E-101   |
| Transformer T-1       | 2,000 kVA, 600 V to 13.8 kV; no-load loss 2.9 kW; load loss 17.5 kW at 2,000 kVA                | Factory test, E-101 |
| Production meter PM-1 | Class 0.5, with class 0.6 current transformers, on the **600 V side** of T-1                    | E-101               |
| Energy Model          | RB-07, October 2, 2025, and its hourly file: 2,561.9 MWh per year at 13.8 kV (printed as 2,562) | RB-07               |

##### 2.1 From the meter to the Point of Delivery

PM-1 is on the low-voltage side. Delivered Energy and Target Capacity are defined at the 13.8 kV terminals. Every PM-1 reading used in this Plan is corrected for T-1 losses:

> **POD = PM − 2.9 − 17.5 × (PM ÷ 2,000)² (average kW over the record)**

PM is positive when the Facility exports. The 2.9 kW no-load loss applies in every hour T-1 is energized, including at night. If the average power factor of a record is below 0.98, use PM-1 kVA in place of PM inside the bracket. The Energy Model uses the same loss figures.

| **PM-1 reading, kW**  | **0 (night)** | **500** | **1,000** | **1,085.8** | **1,361.0** |
|-----------------------|---------------|---------|-----------|-------------|-------------|
| Point of Delivery, kW | −2.9          | 496.0   | 992.7     | 1,077.7     | 1,350.0     |

#### 3. Instruments and data

##### 3.1 Instruments

**Table 1. Instruments of record**

| **Instrument**                                                                                                | **Location**                                                                               | **Used for**                                                  | **Calibration**                                                                                               | **Provided by**        |
|---------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|------------------------|
| **R1, R2**: two Class A pyranometers (ISO 9060, spectrally flat), ventilated and heated, with logger. Rented. | In the array plane at the array, 25° tilt, 180° azimuth, unshaded, each leveled on its own | Acceptance test irradiance (average of the two)               | Current certificates, in hand before March 30                                                                 | Owner                  |
| **P1, P2**: two Class A pyranometers, same type, permanent                                                    | As above. Mains-supplied 24 V DC, 60 W each. Mounted April 20 to 24                        | Guarantee Year irradiance and the Index (average of the two)  | New certificates, valid two years                                                                             | Owner                  |
| **Mast RB-MET-1**: air temperature and wind at 3 m; horizontal and plane-of-array Class B pyranometers        | 60 m east of the array                                                                     | Temperature and wind for both evaluations; back-up irradiance | Certified loaners fitted March 26 and left in place through the test; recalibrated originals back by April 30 | Owner                  |
| **PM-1**: production meter                                                                                    | 600 V, breaker 52-S1                                                                       | Power and energy                                              | Manufacturer’s test certificate; sealed                                                                       | Contractor (installed) |
| Inverters and PPC-1: power, energy, status, alarms, limit state, DC volts and amps per input                  | Contractor gateway, Modbus TCP                                                             | Validity of records, alarms                                   | —                                                                                                             | Contractor             |
| Camera, hourly image                                                                                          | View of array and P1, P2                                                                   | Snow and sensor condition                                     | —                                                                                                             | Owner                  |

Silicon reference cells are not used for either evaluation. The Energy Model’s irradiance is broadband, before reflection; a cell responds to part of the spectrum and has its own reflection loss.

##### 3.2 Placing, checking and cleaning

- Mount tilt and azimuth within 0.5° of 25° and 180°. Record the measured values and take photographs.

- R1 and R2 (or P1 and P2) must agree within 3% on 15-minute averages above 400 W/m². If they do not, find the cause before the data are used.

- During the test, wipe R1 and R2 before 8:00 local time on Monday, Wednesday and Friday: Instrument Technician on Monday, plant operator on Wednesday and Friday. Log the time.

- During the Guarantee Year, the Instrument Technician works through Appendix C’s checklist every Monday.

- Calibration is renewed when a certificate expires or when a pair drifts apart by more than 2% over a month. Recalibration is never applied backwards to data already reported; the as-found difference is stated in the next report.

##### 3.3 Data rules

- **Scan and store:** scan at one minute or faster; keep one-minute averages and 15-minute averages with standard deviation.

- **Time:** Eastern Standard Time all year, network-synchronized. The 15-minute stamp is the end of the interval. The Energy Model’s hour label is the start of the hour, so the hour 10:00 is the average of records stamped 10:15, 10:30, 10:45 and 11:00.

- **Raw data are never edited** (H.7.2). Corrections and flags go in separate columns, with a reason.

- **Access:** both parties can read all raw and processed data within one business day. During the test, the day’s file is posted by noon on the next business day.

- **Night offset:** negative irradiance is set to zero in calculations only.

- **Keeping:** interval data are kept ten years from the start of the incentive, as NCEF requires.

#### 4. Acceptance test

##### 4.1 Reporting Conditions and why they are not 1,000 W/m²

In April the Facility reaches its 1,350 kW limit at about 750 W/m². Above that, output says nothing about the array. With the ±20% band of H.3.2, reporting at 1,000 W/m² would use records from 800 to 1,200 W/m², all of them at the limit. At 600 W/m² the band is 480 to 720 W/m², which stays below the limit and still gives enough records. Temperature and wind are close to the averages of the usable April hours in the Energy Model (12.1 °C, 2.5 m/s).

(picture)

Figure 1. April hours of the Energy Model, outage hours left out.

##### 4.2 Target Capacity

The E2848 equation was fitted to the 61 April hours of the Energy Model with irradiance of 480 to 720 W/m², all inverters in service and no power limitation. March hours are not used: the model carries an 8% soiling and snow loss in March, and the test is run on a snow-free array. The model’s April soiling loss (2%) is left as it is.

> **P = g × (1,863.67 + 5.782 g − 6.5240 T + 2.9568 v)**

P is kW at 13.8 kV, g is irradiance in kW/m², T is air temperature in °C, v is wind speed in m/s. At g = 0.600, T = 12, v = 2.5: **P = 1,077.7 kW. Target Capacity is 1,078 kW.** The fit’s standard error is 5.5 kW. The same target holds for a retest in May: the model’s May hours give 1,079 kW.

##### 4.3 Before the test

The independent engineer makes the checks in Appendix B on Friday, March 27, and signs the field sheet by 8:00 local time on March 30. No record counts before the sheet is signed. If it is not signed that morning, the test starts at 00:00 on the next day after signature. The main conditions are:

- This Plan is signed, and at least 30 days have passed since it was issued (earliest start March 29).

- Contractor has delivered open-circuit voltage, short-circuit current and insulation records for all 144 strings (H.7.3).

- All 12 inverters are running, PPC-1 is set to 1,350 kW, and permission to operate is in hand.

- Contractor has washed the array on March 26 or 27. A wash before March 23 is too early for H.7.1. If the start moves more than seven days past the wash, the wash is repeated.

- March 27: polarity, scaling, clock time, PM-1 against the sum of inverters (within 2%), and R1 against R2 are checked. March 28 and 29: the data system runs unattended as a dry run.

##### 4.4 Running the test

> 1\. The test period starts at 00:00 on Monday, March 30.
>
> 2\. Keep all inverters in service. Nobody changes settings, sensors or wiring. Anything that must be touched is logged with times.
>
> 3\. Each business day by noon, the Owner posts the day’s file and a count of valid records. **Only counts are circulated; no capacity result is calculated until the test has ended.**
>
> 4\. A record is valid only if it meets every line of Table 2.
>
> 5\. The test ends at midnight on the first day when there are at least 50 valid records, from at least 3 days, with at least 15 at or above 600 W/m² and at least 15 below (H.3.3). It is not stopped earlier or run longer.
>
> 6\. All valid records in the period are used. No record is removed because its power looks wrong.

**Table 2. Valid record**

| **Condition** | **Rule**                                                                        | **Basis** |
|---------------|---------------------------------------------------------------------------------|-----------|
| Irradiance    | Average of R1 and R2 from 480 to 720 W/m²                                       | H.3.2(a)  |
| Steady sun    | Standard deviation within the record not more than 5% of its average            | H.3.2(b)  |
| In service    | All 12 inverters on line for the whole record                                   | H.3.2(c)  |
| Snow          | Array and sensors clear of snow, by camera or inspection                        | H.3.2(c)  |
| No limitation | PPC-1 and inverter limit states inactive in every minute of the record          | H.3.2(d)  |
| Complete      | At least 14 of 15 one-minute values from R1, R2, PM-1, air temperature and wind | H.3.2(d)  |
| Sensors agree | R1 and R2 within 3% of each other; not being cleaned                            | H.3.2(d)  |

**How long it will take.** Applied to mast records from the last three springs with a March 30 start, these rules complete the test in 7 days (2023), 21 days (2024) and 11 days (2025). Plan for an end between April 5 and April 19. If the test is not complete by April 28, the period closes (30 days, H.3.3) and a new one starts the next day with no records carried over.

##### 4.5 Calculating Measured Capacity

> 1\. Correct each valid record’s PM-1 power to the Point of Delivery (section 2.1).
>
> 2\. Fit P = g (b₁ + b₂ g + b₃ T + b₄ v) to the valid records by ordinary least squares.
>
> 3\. Evaluate the fit at 0.600 kW/m², 12 °C and 2.5 m/s. This is Measured Capacity.
>
> 4\. Multiply by 1.021 and divide by 1,077.7. This is the test ratio.

##### 4.6 Test Uncertainty

**Table 3. Test Uncertainty, percent of reading, 95% coverage (JCGM 100)**

| **Component**                                         | **One sensor** | **Average of two** | **Treatment**                                 |
|-------------------------------------------------------|----------------|--------------------|-----------------------------------------------|
| Calibration transfer from standard WS-14              | 1.3            | 1.30               | Same standard for both: does not average down |
| Response to spectrum and angle                        | 1.1            | 1.10               | Same sensor type: does not average down       |
| Individual unit                                       | 0.8            | 0.57               | Independent: ÷ √2                             |
| Mounting                                              | 0.8            | 0.57               | Independent: ÷ √2                             |
| PM-1 meter                                            |                | 0.50               |                                               |
| PM-1 current transformers                             |                | 0.60               |                                               |
| Regression                                            |                | 0.60               | 50 or more records                            |
| Air temperature ±0.5 °C, wind ±0.3 m/s, T-1 loss ±10% |                | 0.20               | Through the sensitivities in section 4.2      |
| **Root sum of squares**                               |                | **2.13**           | **Stated as 2.1%**; limit is 5% (H.3.5)       |

This value is fixed before the test and is not recalculated afterwards. If R1 or R2 fails, it is replaced at once. The test period keeps running, but records with one sensor are not valid.

##### 4.7 Result

| **Measured Capacity** | **Result ratio** | **Consequence**                                                                                                                                                |
|-----------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1,024 kW or more      | 97% or more      | Pass                                                                                                                                                           |
| 950 to below 1,024 kW | 90% to below 97% | Contractor may correct and retest once. If the retest is also in this range, Contractor may pay \$46,000 for each percentage point below 97%, pro rata (H.5.1) |
| Below 950 kW          | Below 90%        | Contractor must correct the Facility (H.3.6)                                                                                                                   |

Example: 1,000 kW measured gives 1,000 × 1.021 ÷ 1,077.7 = 94.7%. That is 2.26 points below 97%. After a retest with the same result, the payment would be \$104,000.

A retest follows the same rules: correction, wash, at least one clear dry-run day, then a new test period. Reporting Conditions, Target Capacity and Test Uncertainty stay the same for a retest through May 31.

##### 4.8 Report

The independent engineer (P. Lockhart, P.E., Farmington Valley Engineering) witnesses the start, checks the data and issues a signed and sealed report within five business days of the last test day. It contains: this Plan’s reference; instrument certificates; the signed field sheet; all 15-minute records with flags and the reason each record was excluded; the fit and its residual plot; Measured Capacity, ratio and result; photographs; and any departure from this Plan. For a report by April 30, the last test day must be April 23 or earlier. The sealed report goes into the NCEF package whether or not the Facility passed: NCEF sets no pass mark.

#### 5. First-year energy evaluation

##### 5.1 What is compared

> **Shortfall = Guaranteed Energy − Delivered Energy**
>
> **Guaranteed Energy = 0.95 × Σ E(h)**

Both are totals for the Guarantee Year with Excused Hours removed. E(h) is the energy the Energy Model predicts for hour h with the weather measured on site in that hour. There is no uncertainty allowance: H.4.1 gives none. If the shortfall is above zero, the payment is \$1,480 per MWh (H.5.2), up to \$735,000 together with any capacity payment (H.5.3).

##### 5.2 The weather adjustment

One equation was fitted to the in-service daylight hours of the Energy Model. For each hour:

> **g = G ÷ 1,000 × (1 − L)**
>
> **P = g × (1,898.63 + 24.80 g − 7.2273 T + 4.9127 v) not below 0 or above 1,361.0**
>
> **E = 0.97222 × \[P − 17.5 × (P ÷ 2,000)²\] − 2.9**

G is hourly average plane-of-array irradiance in W/m²; T is air temperature in °C; v is wind speed in m/s; L is the monthly loss in Table 4; P is kW at PM-1; E is kWh at 13.8 kV. 1,361.0 kW at PM-1 is the 1,350 kW limit. At night E = −2.9.

**Table 4. Monthly soiling and snow loss L, from RB-07 section 4**

|              | **Jan** | **Feb** | **Mar** | **Apr** | **May** | **Jun** | **Jul** | **Aug** | **Sep** | **Oct** | **Nov** | **Dec** |
|--------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| L, guarantee | 21.0%   | 19.0%   | 8.0%    | 2.0%    | 1.5%    | 1.5%    | 2.0%    | 2.0%    | 2.0%    | 2.0%    | 2.0%    | 11.0%   |
| Soiling only | 1.5%    | 1.5%    | 1.5%    | 2.0%    | 1.5%    | 1.5%    | 2.0%    | 2.0%    | 2.0%    | 2.0%    | 2.0%    | 1.5%    |

- **0.97222** carries the Energy Model’s own downtime (2.5% of energy), spread evenly over the year, and closes the fit. With the Energy Model’s own weather the method returns 2,561.9 MWh, the contract value, and every month’s in-service hours agree within 0.3%.

- **Soiling, snow and downtime** stay at the Energy Model’s values. What really happens on site is the Contractor’s risk (H.4.3) and is never removed from Delivered Energy.

- **The power limit** is applied to hourly averages, as in the Energy Model.

- Hand check: June, G = 500, T = 20, v = 2 gives g = 0.4925, P = 874.8 kW, E = 844.3 kWh, guaranteed 802.1 kWh.

##### 5.3 Delivered Energy

Delivered Energy is the PM-1 register difference over the Guarantee Year (export less import), less T-1 losses from section 2.1 summed over every record in which T-1 was energized. PM-1 registers are read at 00:00 on the first day of every month.

##### 5.4 Excused Hours

Only three causes count (H.1): loss of utility supply at the Point of Delivery; a curtailment ordered by the utility or by the Owner, including an Owner shutdown of the 13.8 kV bus; and Force Majeure under Article 14. The standing 1,350 kW limit is not a curtailment. Inverter faults, T-1 or breaker trips inside the Facility, maintenance, soiling and snow are not Excused Hours.

- An hour is excused in full if the cause was present for any part of it and the Facility could not deliver what it otherwise would have. It is removed from both sides.

- Evidence is needed for each: breaker 52-U status and utility notice, or PPC-1 setpoint log with the written order, or an Article 14 notice.

- The Owner keeps the log. Contractor may claim an hour within ten business days after the end of the month; the monthly summary lists every hour accepted or refused.

##### 5.5 Missing or bad data

**Table 5. Substitutes, in order**

| **Quantity**          | **1st**                                                     | **2nd**                                                                               | **3rd**                                               | **4th**                                          |
|-----------------------|-------------------------------------------------------------|---------------------------------------------------------------------------------------|-------------------------------------------------------|--------------------------------------------------|
| Irradiance            | The other permanent sensor                                  | Mast plane-of-array sensor, if clear of snow                                          | Computed from the mast horizontal sensor (Appendix D) | Average of the same clock hour in the same month |
| Air temperature, wind | Independent on-site reading, if any                         | Nearest National Weather Service station, corrected by the month’s average difference | Average of the same clock hour in the same month      | —                                                |
| PM-1 interval data    | PM-1 register difference (the annual total is not affected) | Sum of inverter energies × the month’s PM-1 to inverter ratio                         | —                                                     | —                                                |

- An hour needs at least three of its four 15-minute records. Otherwise it is missing and is filled. **Missing hours are filled, never left out.**

- A plane-of-array reading is treated as snow-covered when the horizontal sensor reads 50 W/m² or more and the plane-of-array sensor reads less than 60% of the value computed from it, or when the camera shows it.

- Every filled hour is listed. If more than 5% of daylight hours in a month are filled, the monthly summary says so and why.

##### 5.6 Worked year: 2025

The method was run on the 2025 records of mast RB-MET-1 as if the Facility had been operating. It predicts 2,491 MWh for that weather and a **Guaranteed Energy of 2,366 MWh**. The plane-of-array sensor on the mast has no heater and was snow-covered for 207 daylight hours on 31 days; those hours were computed from the horizontal sensor. A logger failure (August 5 to 8, 68 hours) was filled with the August average for the same clock hour.

(picture)

Figure 2. Guaranteed Energy by month. April and August look higher than the Energy Model because the model places outages in those months; the method spreads them over the year.

| **2025**       | **Jan** | **Feb** | **Mar** | **Apr** | **May** | **Jun** | **Jul** | **Aug** | **Sep** | **Oct** | **Nov** | **Dec** | **Year** |
|----------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|----------|
| kWh/m²         | 72      | 108     | 131     | 144     | 163     | 162     | 195     | 189     | 148     | 124     | 74      | 59      | 1,568    |
| Expected MWh   | 103     | 159     | 211     | 231     | 265     | 257     | 303     | 295     | 239     | 205     | 128     | 94      | 2,491    |
| Guaranteed MWh | 98      | 151     | 200     | 220     | 252     | 244     | 288     | 280     | 227     | 195     | 121     | 89      | 2,366    |

Example: a Facility delivering 10% less than expected would have delivered 2,241.8 MWh. Shortfall: 2,366.3 − 2,241.8 = 124.5 MWh. Payment: \$184,326.

##### 5.7 Issue and claim

The Owner issues the evaluation, not the Contractor. Draft to Contractor May 14, 2027; Contractor comments by May 28; final evaluation and any claim by June 4. A claim not made within 45 days after the Guarantee Year ends, that is by June 14, 2027, is waived (H.4.4).

#### 6. Monitoring during the Guarantee Year

##### 6.1 The one number: Performance Index

The Performance Index is delivered energy over the last seven days divided by the energy a healthy plant would have delivered in the same weather. The historian calculates it every morning at 6:00. Healthy is close to 100% in every month.

> **Index = Σ Delivered ÷ Σ E′**

E′ is E from section 5.2 with two changes: 0.99691 in place of 0.97222 (no downtime allowance), and the “soiling only” row of Table 4.

- **Below 95%: write a ticket and call the Contractor the same working day.** One inverter out of 12 takes the Index to about 92%. Normal scatter from sensors, meter and dust is about ±3%.

- Leave out Excused Hours and any day when the camera shows snow on the array. Note the snow days; they still count in the guarantee.

- If seven days bring less than 10 kWh/m², use fourteen days.

Performance ratio is not used as an alarm. It moves with temperature, snow and the power limit. With every inverter running, the Energy Model itself is between 73% and 88% by month and is below 80% in January, February, May, July and August. In November, a plant with one dead inverter would still show 80.5%.

##### 6.2 Alarms

**Table 6. Alarms set in the historian**

| **Alarm**        | **Setting**                                                                                                                        | **Goes to**                               | **Response**                                                                                            |
|------------------|------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|---------------------------------------------------------------------------------------------------------|
| Plant off        | PM-1 below 10 kW for 30 minutes with irradiance above 200 W/m²                                                                     | Text to on-call supervisor and Contractor | Call Contractor at once. Check 52-S1, 52-U and utility supply. Log the start: it may be an Excused Hour |
| Inverter low     | Any inverter below 80% of the median of the 12 for two hours with irradiance above 300 W/m²                                        | E-mail to Operations and Contractor       | Ticket next working day. Contractor responds in two business days                                       |
| Dead string      | Any of the 72 DC inputs below 70% of the median input current for two hours with irradiance above 400 W/m² and no power limitation | Weekly list to Energy Engineering         | One of two strings lost reads about 50%. Contractor corrects on next visit, within ten business days    |
| Sensors disagree | P1 and P2 more than 3% apart for two hours above 400 W/m²                                                                          | E-mail to Instrument Technician           | Inspect and clean within two working days                                                               |
| Data lost        | Any source silent for 24 hours                                                                                                     | E-mail to Operations, Contractor          | Restore within two business days                                                                        |
| Long outage      | Plant off 72 hours                                                                                                                 | Energy Engineering                        | Report to NCEF within five business days                                                                |

##### 6.3 Who looks, and when

- **Working days:** the Rocky Brook shift operator reads the Index and the alarm list at the start of the shift and initials the log.

- **Weekends and holidays:** nobody is on site. The plant-off alarm goes by text to the on-call supervisor named by the Plant Superintendent, and to the Contractor. Everything else waits for Monday, when the operator checks Friday evening to Monday morning first. This is early enough for the NCEF outage report.

- **Weekly:** Energy Engineering reviews the Index, the dead-string list and the filled hours, every Tuesday.

- **Monthly:** Energy Engineering calculates Delivered and Guaranteed Energy to date and sends the summary to both parties.

##### 6.4 Routine work

| **Task**                                                                          | **When**                                               | **Who**                            |
|-----------------------------------------------------------------------------------|--------------------------------------------------------|------------------------------------|
| Clean, inspect and log sensors (Appendix C)                                       | Every Monday                                           | Instrument Technician              |
| T-1 and 13.8 kV switchgear                                                        | On existing plant rounds                               | Operations                         |
| Walk the array: damage, growth, debris, loose ballast                             | Quarterly and after wind above 50 mph                  | Operations                         |
| Commissioning infrared survey, irradiance above 600 W/m² and all inverters loaded | March 20, 2026                                         | Contractor; report before the test |
| Inverter faults and workmanship repairs                                           | Response in two business days                          | Contractor                         |
| Cleaning or snow clearing of the array                                            | At Contractor’s choice, by arrangement with Operations | Contractor (its risk, H.4.3)       |
| Check PM-1 against the sum of inverters (within 2%)                               | Monthly                                                | Energy Engineering                 |

##### 6.5 Module degradation

The module warranty allows 2% loss in the first year and 0.45% in the second, 2.45% in all. Two plant-level tests two years apart can resolve a change of about ±2.6%. A plant-level result can therefore show excess loss only if the total is above about 5%. The Owner will repeat the capacity calculation each April with the permanent sensors and compare. If the fall since 2026 exceeds 5%, or if DC currents point to particular strings, sample modules go to an accredited laboratory, which is the evidence a warranty claim needs. Contractor’s 2026 string records are the baseline and are to be kept.

#### 7. Reports

| **Report**                   | **To**                                              | **Due**                                                                             | **Content**                                                                                               |
|------------------------------|-----------------------------------------------------|-------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| Capacity test report, sealed | Owner, Contractor, NCEF                             | Five business days after the last test day                                          | Section 4.8                                                                                               |
| Monthly summary              | Owner, Contractor                                   | 10th working day                                                                    | Delivered, expected, guaranteed to date; Excused Hours; filled hours; tickets                             |
| NCEF production report       | NCEF                                                | 10th of each month, from the first month of the incentive                           | **PM-1 readings exactly as recorded.** No correction for T-1, weather or downtime. Quote NCEF-MUN-25-0263 |
| NCEF outage report           | NCEF                                                | Five business days after an outage passes 72 hours                                  | Start, end, cause                                                                                         |
| Quarterly report, one page   | Board, through the Finance and Facilities Committee | August 14, November 13, 2026; February 12, 2027; June 4, 2027 (with the evaluation) | Appendix E                                                                                                |
| Guarantee Year evaluation    | Contractor, Board                                   | June 4, 2027; last day June 14                                                      | Section 5                                                                                                 |

##### 7.1 NCEF completion package

Target May 8, 2026. **Last day May 29, 2026**; after that the incentive falls from \$0.042 to \$0.034 per kWh. Contents: permission to operate; the sealed capacity test report by an engineer not tied to the Contractor; PM-1’s test certificate with the meter class (0.5) and transformer class (0.6); and this Plan, signed by the Owner.

#### 8. Responsibilities

| **Party**                                                                               | **Duties under this Plan**                                                                                                                  |
|-----------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| **Director of Engineering, PRRWA (D. Harris)**                                          | Issues and signs the Plan; decides on Contractor comments; issues notices, the evaluation and any claim; reports to the Board               |
| **Energy Engineering, PRRWA**                                                           | Runs the calculations, Excused Hours log, weekly and monthly reviews, NCEF and quarterly reports                                            |
| **Plant Superintendent and operators, Rocky Brook (A. Sorensen)**                       | Daily Index check, tickets, on-call name, sensor wiping Wednesday and Friday during the test, historian tags (about 235) by March 6, rounds |
| **Instrument Technician, PRRWA (H. Washington)**                                        | Mast, sensors and logger; Monday checklist, first on March 30                                                                               |
| **Independent engineer (P. Lockhart, P.E., Farmington Valley Engineering)**             | Pre-test checks, witness, independent calculation, sealed report. Paid by the Owner; not tied to the Contractor                             |
| **Contractor (Ledgeline: T. Fox, Project Manager; K. Okafor, Performance Engineering)** | String records, array wash, inverters in service, gateway data at one minute, fault response, comments within ten business days             |

#### 9. Calendar

Business days are Monday to Friday, except February 16, April 3 and May 25, 2026. Contract deadlines are in bold.

| **Date**                 | **Event**                                                                                              | **By**                                  |
|--------------------------|--------------------------------------------------------------------------------------------------------|-----------------------------------------|
| Fri Feb 20, 2026         | Purchase requisitions submitted                                                                        | Owner                                   |
| **Fri Feb 27**           | **Plan issued to Contractor (H.2.1)**                                                                  | Owner                                   |
| Mon to Tue, Mar 2 to 3   | Cable test and T-1 energization                                                                        | Contractor, Operations                  |
| Fri Mar 6                | Purchase orders placed; historian tags ready; mechanical completion                                    | Owner; Contractor                       |
| Mon to Fri, Mar 9 to 13  | Gateway, PPC-1 and PM-1 data checkout                                                                  | Contractor, Operations                  |

… (the rest is in the original file)
