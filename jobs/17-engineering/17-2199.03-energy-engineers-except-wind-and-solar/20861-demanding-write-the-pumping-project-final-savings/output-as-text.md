# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_Note\_to\_Lorraine.docx

[Open the file](output/Cover_Note_to_Lorraine.docx) · Word document, 38 KB

**To:** Lorraine Edwards, PE **From:** Jordan Ramirez **Date:** January 16, 2026

**Subject:** Victoria Groves final report: what to know before you sign

Lorraine, the report is ready for you, but the result is not the one Olivia is expecting. **Verified savings are 324,944 kWh a year, 70 percent of the application. That earns \$77,986.56. Victoria Groves has already been paid \$88,704.00, so it returns \$10,717.44 within 60 days of acceptance.** Olivia has \$22,176 coming in for February. I suggest you call her before the report goes to Stephanie, because her budget is off by about \$32,900.

##### Why Bradley's tally looked right

It compared the test sheets line by line. Two wrong inputs and two gains the Agreement does not count happened to bring it back near 462,000.

| **Step**                                                                          | **kWh/yr**  |
|-----------------------------------------------------------------------------------|-------------|
| Bradley's tally (467,487 on his sheet, from rounded figures)                      | 467,396     |
| Well 7: our ultrasonic reading was 11% high (3 pipe diameters past a check valve) | −33,943     |
| B-1: the tally used the 44 Hz run; half the water is pumped at 52 Hz in summer    | −23,202     |
| Water table rose about 20 ft, which is not due to the Project (B.4)               | −59,634     |
| Well 5 rehabilitation, paid by grant GR-23-041 (7.1)                              | −25,673     |
| **Verified Annual Savings**                                                       | **324,944** |

His 54 kW demand figure also does not hold: the wells are off from 4 to 9 p.m., so the result is 21.9 kW.

##### Choices I made

- **Wells, added drawdown. This one decides the settlement.** I reset the water table to 2023 but kept the extra drawdown and friction the new pumps cause. Holding the whole 2023 lift instead gives 374,596 kWh, and the Partnership would owe Victoria Groves about \$1,199. I think that misreads B.4, since the extra lift comes from the new pumps. The report discloses it. Please be sure you agree.

- **Well 7 flow.** I used the site magmeter (1,263 gpm). A tank fill on November 12 gives 1,269, and the pump curve rules out our 1,398.

- **Well 5.** I used its 2023 specific capacity, so the rehabilitation is not counted.

- **B-1.** I used Anthony's three season speeds on 2023 monthly deliveries.

- **Costs.** I took out four ledger entries coded to this Agreement (\$21,515): the 2023 tests, spares, the SCADA license and staff time. Eligible costs are \$357,960. The incentive does not change.

##### Before you sign

- **The Well 7 reading was ours.** I suggest we issue a corrected PT-25-210 along with the report.

- **Well 5 at the board.** Olivia wants to show the lower drawdown. That came from the well cleaning, not this Project.

- **The Well 5 grant.** Nothing in the folder shows that the Partnership was told of it (7.2). Please ask Olivia.

- **B-2** saved 2,654 kWh, less than the test can resolve. The new impeller shows no gain, so the contractor should check it.

- **What I did not see.** I worked from Charlotte's ledger, not the invoices. The B-1 schedule, the summer shutoff and the tank levels rest on Anthony's email.

- **Accuracy** is about ±7 percent, and my lift allowance in it is a judgment. Even the top of that range leaves a return.

- **Your statement (Section 10)** is my draft. It says we also selected the pumps. Signature, license number, date and seal are blank.

## VGMWC\_IWEP\_24-017\_Calculations.xlsx

[Open the file](output/VGMWC_IWEP_24-017_Calculations.xlsx) · Excel workbook, 95 KB

**Sheet: ReadMe**

| Supporting calculations: IWEP 24-017 Final Report |   |
|---|---|
| Victoria Groves Mutual Water Company  \|  Pumping Plant Efficiency Project  \|  January 2026 |   |
| What this is | The calculations behind the Final Report to the Inland Water-Energy Partnership, Funding Agreement IWEP 24-017. Start at Report\_Trace: pick a number, follow the link. |
| Colors | Blue type = typed from a source record. Black type = formula. Yellow = key result. Orange = reading set aside or cost left out. |
| Rounding | Calculations carry full precision. Savings are rounded to whole kWh at each plant, then added. Tables in the report show rounded figures. |
| Report\_Trace | Headline numbers, linked to where they are worked out; count of failed checks. |
| Agreement | Terms, Exhibit A estimates and budgets, constants. |
| Tests | Both rounds of pump tests, recalculated and checked; flow used; service dates. |
| Wells | Wells 3, 5 and 7 restated at Baseline Conditions. |
| B1 | Booster B-1 by month and speed. |
| Well7\_Flow | Why the site meter is used at Well 7. |
| Savings | Savings by plant against Exhibit A; steps from the bare test sheets to the verified figure; reasons for the shortfall. |
| Demand | On-peak kW. |
| Cost\_GHG | Dollar and greenhouse gas savings. |
| Costs\_Settlement | Every ledger line with its eligibility; incentive and settlement. |
| Accuracy | Accuracy of each plant and of the total. |
| Sensitivity | What twelve readings of the records would give. |
| Curve\_Check | Check of the wells against the maker's pump curves. |
| Monthly | Deliveries and bills, 180 plant-months. |
| Bill\_Check | Tests against bills. |
| Water\_Levels | All soundings. |
| Method, in one line | Verified Annual Savings = (kWh/AF before - kWh/AF after) x 2023 deliveries, both at September 2023 conditions (Exhibit B.4). |
| Choices made | 1. Well 7 after: magnetic flowmeter in place of the ultrasonic reading.  2. Wells after: restated to the 2023 water table, keeping the added drawdown at the new flow.  3. Well 5 after: 2023 specific capacity, so the separately funded rehabilitation is not counted.  4. B-1 after: each month at its … |

**Sheet: Report\_Trace**

| Report trace: every headline number in the report and where it is worked out |   |   |   |   |
|---|---|---|---|---|
| Values on this sheet are live links. Nothing is typed here. |   |   |   |   |
| Report section | Number | Value | Unit | Worked out on |
| 1, 4 | Well 3: Verified Annual Savings | 64306 | kWh/yr | Savings!E5 |
| 1, 4 | Well 5: Verified Annual Savings | 53003 | kWh/yr | Savings!E6 |
| 1, 4 | Well 7: Verified Annual Savings | 76209 | kWh/yr | Savings!E7 |
| 1, 4 | Booster B-1: Verified Annual Savings | 128772 | kWh/yr | Savings!E8 |
| 1, 4 | Booster B-2: Verified Annual Savings | 2654 | kWh/yr | Savings!E9 |
| 1, 4 | Project: Verified Annual Savings | 324944 | kWh/yr | Savings!E10 |
| 1, 4 | Share of the application estimate | 0.7033 |   | Savings!E10/Savings!F10 |
| 1, 4 | Share of the energy these plants used in 2023 | 0.2074 |   | Savings!I10 |
| 3, 4 | Well 3: before | 522.082 | kWh/AF | Savings!B5 |
| 3, 4 | Well 3: after, Baseline Conditions | 418.363 | kWh/AF | Savings!C5 |
| 3, 4 | Well 5: before | 578.1 | kWh/AF | Savings!B6 |
| 3, 4 | Well 5: after, Baseline Conditions | 479.947 | kWh/AF | Savings!C6 |
| 3, 4 | Well 7: before | 575.885 | kWh/AF | Savings!B7 |
| 3, 4 | Well 7: after, Baseline Conditions | 478.182 | kWh/AF | Savings!C7 |
| 3, 4 | Booster B-1: before | 388.952 | kWh/AF | Savings!B8 |
| 3, 4 | Booster B-1: after, Baseline Conditions | 245.872 | kWh/AF | Savings!C8 |
| 3, 4 | Booster B-2: before | 320.76 | kWh/AF | Savings!B9 |
| 3, 4 | Booster B-2: after, Baseline Conditions | 314.285 | kWh/AF | Savings!C9 |
| 3 | Well 7 flow used | 1263 | gpm | Tests!H27 |
| 3 | Well 7 flow by tank fill | 1269.04 | gpm | Well7\_Flow!B16 |
| 3 | Effect of the Well 7 flow choice | -36017.3 | kWh/yr | Well7\_Flow!B45 |
| 3 | Wells 3, 5, 7: rise in water (Well 3) | 21.5 | ft | Wells!C37 |
| 3 | Well 5 | 23.5 | ft | Wells!D37 |
| 3 | Well 7 | 19 | ft | Wells!E37 |
| 3 | MW-1, no pump | 20.3 | ft | Water\_Levels!L8 |
| 3 | Well 5 drawdown at the new flow, 2023 well | 79.448 | ft | Wells!D21 |
| 4 | Test sheets compared directly | 467396 | kWh/yr | Savings!G15 |
| 4 | Saving the meters show now | 410251 | kWh/yr | Savings!G18 |
| 4 | Not counted: water table | 59634.5 | kWh/yr | -Savings!G19 |
| 4 | Not counted: Well 5 rehabilitation | 25672.8 | kWh/yr | -Savings!G20 |
| 5 | Peak demand reduction | 21.9 | kW | Demand!E10 |
| 6 | Annual energy cost savings | 38073.7 | \$/yr | Cost\_GHG!F10 |
| 6 | Greenhouse gas savings | 168971 | lb CO2e/yr | Cost\_GHG!G10 |
| 6 | Greenhouse gas savings | 76.644 | metric tons/yr | Cost\_GHG!G11 |
| 7 | Eligible Project Costs | 357960 | \$ | Costs\_Settlement!J33 |
| 7 | Incentive earned | 77986.6 | \$ | Costs\_Settlement!E53 |
| 7 | Installation Payment | 88704 | \$ | Costs\_Settlement!E54 |
| 7 | Final settlement | -10717.4 | \$ | Costs\_Settlement!E56 |
| 7 | Savings that match the Installation Payment | 369600 | kWh/yr | Costs\_Settlement!E57 |
| 8 | Accuracy of the total | 21977.5 | +/- kWh/yr | Accuracy!G16 |
| 8 | Accuracy of the total | 0.0676 | +/- | Accuracy!G18 |
| 8 | Outer case | 42194.3 | +/- kWh/yr | Accuracy!B30 |
| Checks | Cells reading LOOK or NO anywhere in this workbook (should be 0) | 0 |   |   |
| Report table | Contents |   |   | Sheet and cells |
| Table 1 | Results |   |   | Savings, Demand, Cost\_GHG, Costs\_Settlement, Accuracy |
| Table 2 | Service and test dates, days running |   |   | Tests, rows 36 to 39 |
| Table 3 | Well tests |   |   | Tests, columns C to H |
| Table 4 | Booster tests |   |   | Tests, columns I to N |
| Table 5 | Wells at Baseline Conditions |   |   | Wells, rows 12 to 24 |
| Table 6 | B-1 by season |   |   | B1, rows 17 to 22 |
| Table 7 | Tests and monthly meters |   |   | Bill\_Check, rows 5 to 19 |
| Table 8 | Verified Annual Savings |   |   | Savings, rows 5 to 10 |
| Table 9 | On-peak load |   |   | Demand, rows 5 to 10 |
| Table 10 | Cost and greenhouse gas savings |   |   | Cost\_GHG, rows 5 to 11 |
| Tables 11, 12 | Eligible costs and entries left out |   |   | Costs\_Settlement, rows 5 to 45 |
| Table 13 | Incentive and settlement |   |   | Costs\_Settlement, rows 49 to 58 |
| Table 14 | Accuracy |   |   | Accuracy, rows 10 to 34 |

… (5 more rows in the original file)

**Sheet: Agreement**

| Agreement terms and application estimates |   |   |   |   |
|---|---|---|---|---|
| Source: IWEP\_24-017\_Funding\_Agreement.pdf |   |   |   |   |
| Term | Value | Unit | Section |   |
| Incentive rate | 0.24 | \$/kWh | 5.1 |   |
| Reserved Amount | 110880 | \$ | cover, A.2 |   |
| Share of Eligible Project Costs (cap) | 0.5 |   | 5.2(b) |   |
| Installation Payment share | 0.8 |   | 5.3 |   |
| Greenhouse gas factor | 0.52 | lb CO2e/kWh | C.6 |   |
| Effective Date | 2024-03-04 |   | cover |   |
| Installation deadline | 2025-06-30 |   | cover |   |
| Latest Post-Installation Test | 2025-11-30 |   | 3.2 |   |
| Minimum running time before the test | 60 | days | 3.2 |   |
| Plant (Exhibit A.2) | Baseline Year deliveries, AF | Estimated savings, kWh/yr | Estimated peak reduction, kW | Budget, \$ (A.1) |
| Well 3 | 620 | 88000 | 9 | 84000 |
| Well 5 | 540 | 78000 | 10 | 71000 |
| Well 7 | 780 | 102000 | 13 | 106000 |
| Booster B-1 | 900 | 178000 | 37 | 62000 |
| Booster B-2 | 410 | 16000 | 2 | 21000 |
| Engineering, permits and testing |   |   |   | 21000 |
| Total | 3250 | 462000 | 71 | 365000 |
| Constants | Value | Unit |   |   |
| Gallons per acre-foot | 325851 | gal/AF |   |   |
| Feet of water per psi (as on the test sheets) | 2.31 | ft/psi |   |   |
| kW per horsepower | 0.7457 | kW/hp |   |   |
| Water horsepower constant | 3960 | gpm-ft/hp |   |   |
| Gallons per cubic foot | 7.4805 | gal/ft3 |   |   |
| Pounds per metric ton | 2204.62 | lb/t |   |   |

**Sheet: Tests**

| Pump test readings, September 2023 and November 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from the test sheets (PT-23-141 to 145, PT-25-208 to 212). Black = recalculated here and compared with the sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reading | Unit | Well 3 before | Well 3 after | Well 5 before | Well 5 after | Well 7 before | Well 7 after | B-1 before | B-1 after, 44 Hz | B-1 after, 52 Hz | B-1 after, 38 Hz | B-2 before | B-2 after |
| Report no. |   | PT-23-141 | PT-25-208 | PT-23-142 | PT-25-209 | PT-23-143 | PT-25-210 | PT-23-144 | PT-25-211 | PT-25-211 | PT-25-211 | PT-23-145 | PT-25-212 |
| Test date |   | 2023-09-12 | 2025-11-04 | 2023-09-12 | 2025-11-04 | 2023-09-13 | 2025-11-05 | 2023-09-14 | 2025-11-06 | 2025-11-06 | 2025-11-06 | 2023-09-14 | 2025-11-06 |
| Standing water level | ft | 182.4 | 160.9 | 196 | 172.5 | 205 | 186 |   |   |   |   |   |   |
| Pumping water level | ft | 223.9 | 217.8 | 257.3 | 219.4 | 243.8 | 234.6 |   |   |   |   |   |   |
| Suction pressure | psi |   |   |   |   |   |   | 6 | 6 | 6 | 6 | 8 | 8 |
| Discharge pressure | psi | 18 | 19.5 | 22 | 23 | 31 | 33 | 118 | 66 | 84 | 56 | 97 | 97.5 |
| Flow, portable ultrasonic | gpm | 905 | 1240 | 760 | 985 | 1010 | 1398 | 1050 | 760 | 1050 | 520 | 640 | 648 |
| Flow, site meter during the test | gpm | 893 | 1232 | 768 | 991 | 998 | 1263 | 1041 |   |   |   | 633 | 645 |
| Input power | kW | 87 | 88.3 | 80.9 | 72.2 | 107.1 | 104.8 | 75.2 | 30.8 | 53.6 | 19 | 37.8 | 37.5 |
| Recalculated from the readings above, using the ultrasonic flow |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drawdown | ft | 41.5 | 56.9 | 61.3 | 46.9 | 38.8 | 48.6 |   |   |   |   |   |   |
| Discharge head | ft | 41.58 | 45.045 | 50.82 | 53.13 | 71.61 | 76.23 |   |   |   |   |   |   |
| Total lift | ft | 265.48 | 262.845 | 308.12 | 272.53 | 315.41 | 310.83 | 258.72 | 138.6 | 180.18 | 115.5 | 205.59 | 206.745 |
| Specific capacity | gpm/ft | 21.8072 | 21.7926 | 12.398 | 21.0021 | 26.0309 | 28.7654 |   |   |   |   |   |   |
| Overall pumping plant efficiency | % | 0.52 | 0.6951 | 0.5451 | 0.7001 | 0.5601 | 0.7808 | 0.6803 | 0.644 | 0.6647 | 0.5953 | 0.6555 | 0.6727 |
| Energy per acre-foot | kWh/AF | 522.082 | 386.729 | 578.1 | 398.079 | 575.885 | 407.12 | 388.952 | 220.092 | 277.232 | 198.435 | 320.76 | 314.285 |
| Printed on the sheet: kWh/AF | kWh/AF | 522.1 | 386.7 | 578.1 | 398.1 | 575.9 | 407.1 | 389 | 220.1 | 277.2 | 198.4 | 320.8 | 314.3 |
| Printed on the sheet: total lift | ft | 265.5 | 262.8 | 308.1 | 272.5 | 315.4 | 310.8 | 258.7 | 138.6 | 180.2 | 115.5 | 205.6 | 206.7 |
| Check: both agree within 0.1 |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Flow used in the report |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow used | gpm | 905 | 1240 | 760 | 985 | 1010 | 1263 | 1050 | 760 | 1050 | 520 | 640 | 648 |
| Energy per acre-foot with the flow used | kWh/AF | 522.082 | 386.729 | 578.1 | 398.079 | 575.885 | 450.636 | 388.952 | 220.092 | 277.232 | 198.435 | 320.76 | 314.285 |
| Overall efficiency with the flow used | % | 0.52 | 0.6951 | 0.5451 | 0.7001 | 0.5601 | 0.7054 | 0.6803 | 0.644 | 0.6647 | 0.5953 | 0.6555 | 0.6727 |
| Specific capacity with the flow used | gpm/ft | 21.8072 | 21.7926 | 12.398 | 21.0021 | 26.0309 | 25.9877 |   |   |   |   |   |   |
| Site meter vs. ultrasonic | % | -0.0133 | -0.0065 | 0.0105 | 0.0061 | -0.0119 | -0.0966 | -0.0086 |   |   |   | -0.0109 | -0.0046 |
| Well 7 after (shaded): the ultrasonic reading of 1,398 gpm is set aside and the site magnetic flowmeter reading of 1,263 gpm, taken over the same test, is used. Reasons and checks are on sheet Well7\_Flow. For B-1 in 2025 the sheet says only that the magmeter was within 1% at all three speeds. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dates (3.1, 3.2) |   | Well 3 | Well 5 | Well 7 | B-1 | B-2 |   |   |   |   |   |   |   |
| Back in service |   | 2025-01-24 | 2025-02-26 | 2025-04-03 | 2025-04-02 | 2025-03-20 |   |   |   |   |   |   |   |
| Post-Installation Test |   | 2025-11-04 | 2025-11-04 | 2025-11-05 | 2025-11-06 | 2025-11-06 |   |   |   |   |   |   |   |
| Days in service before test | days | 284 | 251 | 216 | 218 | 231 |   |   |   |   |   |   |   |
| Meets deadline and 60-day rule |   | Yes | Yes | Yes | Yes | Yes |   |   |   |   |   |   |   |
| Service dates: A. Bishop e-mail, January 8, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wells**

| Wells 3, 5 and 7: savings at Baseline Conditions (Exhibit B.4) |   |   |   |   |   |
|---|---|---|---|---|---|
| Both intensities are stated at the September 2023 water table, tank pressure conditions and well condition. |   |   |   |   |   |
| Step | Unit | Well 3 | Well 5 | Well 7 | How |
| A. Before (September 2023, as measured) |   |   |   |   |   |
| Energy per acre-foot | kWh/AF | 522.082 | 578.1 | 575.885 | Measured at Baseline Conditions. No adjustment. |
| Standing water level | ft | 182.4 | 196 | 205 | Baseline Condition |
| Specific capacity | gpm/ft | 21.8072 | 12.398 | 26.0309 | Baseline Condition of the well itself |
| Total lift | ft | 265.48 | 308.12 | 315.41 | For reference |
| B. After (November 2025, as measured) |   |   |   |   |   |
| Flow used | gpm | 1240 | 985 | 1263 | Well 7 is the magnetic flowmeter reading |
| Energy per acre-foot | kWh/AF | 386.729 | 398.079 | 450.636 | At the November 2025 lift |
| Total lift | ft | 262.845 | 272.53 | 310.83 |   |
| Drawdown | ft | 56.9 | 46.9 | 48.6 |   |
| Discharge head | ft | 45.045 | 53.13 | 76.23 |   |
| Overall efficiency | % | 0.6951 | 0.7001 | 0.7054 | Held constant in the lift adjustment |
| C. After, restated at Baseline Conditions |   |   |   |   |   |
| Standing water level | ft | 182.4 | 196 | 205 | Back to the September 2023 water table |
| Drawdown at the new flow | ft | 56.9 | 79.448 | 48.6 | Wells 3, 7: as measured (the well itself has not changed). Well 5: new flow / 2023 specific capacity, so the benefit of the separately funded rehabilitation is left out (Agreement 7.1) |
| Discharge head | ft | 45.045 | 53.13 | 76.23 | As measured. The small rise since 2023 is pipe friction at the higher flow |
| Total lift at Baseline Conditions | ft | 284.345 | 328.578 | 329.83 |   |
| Energy per acre-foot at Baseline Conditions | kWh/AF | 418.363 | 479.947 | 478.182 | Measured intensity x (baseline lift / tested lift), i.e. at the measured efficiency |
| D. Verified Annual Savings |   |   |   |   |   |
| Intensity reduction | kWh/AF | 103.719 | 98.153 | 97.7035 | A less C |
| Baseline Year deliveries | AF | 620 | 540 | 780 | Exhibit A.2; agrees with the 2023 monthly record (Bill\_Check) |
| Verified Annual Savings, unrounded | kWh/yr | 64305.9 | 53002.6 | 76208.7 |   |
| Verified Annual Savings | kWh/yr | 64306 | 53003 | 76209 | Whole kWh |
| E. Savings the meters show now that are not counted |   |   |   |   |   |
| Savings at the November 2025 lift | kWh/yr | 83918.6 | 97211.4 | 97694.5 | Before any lift adjustment, with the Well 7 flow corrected |
| From the higher water table | kWh/yr | 19612.7 | 18536 | 21485.8 | Feet of rise x kWh/AF per foot x AF |
| From the Well 5 rehabilitation (GR-23-041) | kWh/yr | 0 | 25672.8 | 0 | Feet of drawdown avoided x kWh/AF per foot x AF |
| Check: counted + not counted = total |   | OK | OK | OK |   |
| Rise in standing water level | ft | 21.5 | 23.5 | 19 | September 2023 to November 2025 |
| Energy per foot of lift | kWh/AF/ft | 1.4713 | 1.4607 | 1.4498 | With the new pumps |

**Sheet: B1**

| Booster B-1: savings with the season speeds |   |   |   |   |   |
|---|---|---|---|---|---|
| Each month of Baseline Year water is charged at the speed the operator uses in that month (A. Bishop, January 8, 2026). |   |   |   |   |   |
| Month | 2023 deliveries, AF | Speed, Hz | After, kWh/AF | After, kWh | Source of deliveries |
| January | 36.6 | 38 | 198.435 | 7262.72 | Monthly sheet, row 113 |
| February | 35.8 | 38 | 198.435 | 7103.97 | Monthly sheet, row 114 |
| March | 50.8 | 44 | 220.092 | 11180.7 | Monthly sheet, row 115 |
| April | 70.6 | 44 | 220.092 | 15538.5 | Monthly sheet, row 116 |
| May | 91.9 | 44 | 220.092 | 20226.5 | Monthly sheet, row 117 |
| June | 104.9 | 52 | 277.232 | 29081.6 | Monthly sheet, row 118 |
| July | 118 | 52 | 277.232 | 32713.4 | Monthly sheet, row 119 |
| August | 121.1 | 52 | 277.232 | 33572.8 | Monthly sheet, row 120 |
| September | 103.6 | 52 | 277.232 | 28721.2 | Monthly sheet, row 121 |
| October | 74.3 | 44 | 220.092 | 16352.9 | Monthly sheet, row 122 |
| November | 55.2 | 44 | 220.092 | 12149.1 | Monthly sheet, row 123 |
| December | 37.2 | 38 | 198.435 | 7381.78 | Monthly sheet, row 124 |
| Year | 900 |   | 245.872 | 221285 | Weighted average intensity |
| By speed | AF | Share of water | kWh/AF | kWh |   |
| 52 Hz: June to September | 447.6 | 0.4973 | 277.232 | 124089 |   |
| 44 Hz: March to May, October, November | 342.8 | 0.3809 | 220.092 | 75447.7 |   |
| 38 Hz: December to February | 109.6 | 0.1218 | 198.435 | 21748.5 |   |
| Before, kWh/AF | 388.952 |   |   |   |   |
| After, weighted, kWh/AF | 245.872 |   |   |   |   |
| Baseline Year deliveries, AF | 900 |   |   |   |   |
| Check: months add to Exhibit A | OK |   |   |   |   |
| Verified Annual Savings, unrounded | 128772 |   |   |   |   |
| Verified Annual Savings, kWh/yr | 128772 |   |   |   |   |
| If all the water were pumped at | kWh/AF | Savings, kWh/yr |   |   |   |
| 52 Hz all year | 277.232 | 100548 |   |   |   |
| 44 Hz all year | 220.092 | 151974 |   |   |   |
| 38 Hz all year | 198.435 | 171466 |   |   |   |
| Implied by the application estimate | 191.174 | 178000 |   |   |   |
| The application estimate implies a lower intensity than was measured even at the slowest speed, 38 Hz. |   |   |   |   |   |
| The one-speed pump in 2023 used about the same energy per acre-foot all year (sheet Monthly), so one baseline figure fits every month. No site adjustment is needed: the zone pressure beyond the valve was 84 psi in 2023 and the pump discharged at 84 psi at the same 1,050 gpm in 2025. |   |   |   |   |   |

**Sheet: Well7\_Flow**

| Well 7: which flow reading is right |   |   |   |
|---|---|---|---|
| Four checks on the two November 5, 2025 readings. |   |   |   |
| Reading | gpm | vs. site meter | Source |
| Portable ultrasonic | 1398 | 0.1069 | PT-25-210 |
| Site magnetic flowmeter | 1263 | 0 | PT-25-210, same test |
| Tank fill, night of November 12 | 1269.04 | 0.0048 | Check 1 below |
| Check 1. Tank fill with Well 7 alone and the outlet shut |   |   |   |
| Tank inside diameter, ft | 80 |   | Drawing D-1. Vertical wall |
| Level at 9 p.m., ft | 10.3 |   | A. Bishop, January 8, 2026 |
| Level at 1 a.m., ft | 18.4 |   | same |
| Minutes | 240 |   | same |
| Volume, cubic feet | 40715 |   |   |
| Volume, gallons | 304570 |   |   |
| Average flow, gpm | 1269.04 |   |   |
| Likely error of this check | 0.0272 |   | Levels read to 0.1 ft, times to about 5 minutes (our allowance) |
| Check 2. Straight pipe ahead of each meter |   |   |   |
| Station (drawing D-4) | Distance, ft | Pipe diameters | Note |
| Well 3 ultrasonic | 9.1667 | 10.978 | Check valve to transducers |
| Well 5 ultrasonic | 8.3333 | 12.5298 | Check valve to transducers |
| Well 7 ultrasonic | 2.5 | 2.994 | Moved March 2025. Common practice for clamp-on meters is 10 diameters or more |
| Well 7 ultrasonic in 2023 | 12 | 14.3713 | 12 ft downstream of the elbow, PT-23-143 |
| Well 7 magnetic flowmeter, upstream | 7 | 8.3832 | Maker asks for 5 |
| Well 7 magnetic flowmeter, downstream | 2.5 | 2.994 | Maker asks for 2 |
| Check 3. Can the pump do it? |   |   |   |
| Quantity | At the ultrasonic flow | At the site-meter flow | Reading |
| Flow, gpm | 1398 | 1263 |   |
| Bowl head on the maker's curve, ft | 292.11 | 317.389 | Sheet Curve\_Check, Well 7 curve |
| Measured total lift, ft | 310.83 | 310.83 |   |
| Head left for column losses, ft | -18.7204 | 6.559 | Must be positive. Wells 3 and 5 show about 7 and 4 ft |
| Overall efficiency | 0.7808 | 0.7054 |   |
| Bowl efficiency x motor efficiency (upper limit) | 0.7575 | 0.7664 | Motor 95.8% nominal. A plant cannot beat its own pump and motor |
| Specific capacity, gpm/ft | 28.7654 | 25.9877 | 2023 test: 26.0. No work was done on the well itself |
| Check 4. Meter records (AFC-7940) |   |   |   |
| In-place check, August 20, 2025: transmitter error | -0.002 |   | Pass. Limit 1.0% |
| Factory wet-flow calibration at 1,500 gpm | 0.0027 |   | At 900 gpm: -0.02% |
| Effect on the result |   |   |   |
| Savings with the ultrasonic flow, kWh/yr | 112226 |   | Same lift adjustment |
| Savings with the site-meter flow, kWh/yr | 76209 |   |   |
| Change, kWh/yr | -36017.3 |   |   |
| Change in incentive, \$ | -8644.14 |   |   |

**Sheet: Savings**

| Verified Annual Savings, comparison with Exhibit A and what makes up the difference |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Report Section 4 |   |   |   |   |   |   |   |   |
| Plant | Before, kWh/AF | After at Baseline Conditions, kWh/AF | Baseline Year deliveries, AF | Verified Annual Savings, kWh | Application estimate, kWh | Difference, kWh | Difference, % | Share of use saved |
| Well 3 | 522.082 | 418.363 | 620 | 64306 | 88000 | -23694 | -0.2692 | 0.1987 |
| Well 5 | 578.1 | 479.947 | 540 | 53003 | 78000 | -24997 | -0.3205 | 0.1698 |
| Well 7 | 575.885 | 478.182 | 780 | 76209 | 102000 | -25791 | -0.2529 | 0.1697 |
| Booster B-1 | 388.952 | 245.872 | 900 | 128772 | 178000 | -49228 | -0.2766 | 0.3679 |
| Booster B-2 | 320.76 | 314.285 | 410 | 2654 | 16000 | -13346 | -0.8341 | 0.0202 |
| Total |   |   | 3250 | 324944 | 462000 | -137056 | -0.2967 | 0.2074 |
| B-2: no site adjustment is made. Suction pressure was the same in both tests and the discharge pressure differed by 0.5 psi. |   |   |   |   |   |   |   |   |
| From the bare test sheets to the verified figure, kWh/yr |   |   |   |   |   |   |   |   |
| Step | Well 3 | Well 5 | Well 7 | Booster B-1 | Booster B-2 | Total |   |   |
| Test sheets compared directly (B-1 at the first run, 44 Hz) | 83918.6 | 97211.4 | 131637 | 151974 | 2654.45 | 467396 |   |   |
| Well 7 flow: site meter in place of ultrasonic | 0 | 0 | -33942.7 | 0 | 0 | -33942.7 |   |   |
| B-1 at the speed used in each season | 0 | 0 | 0 | -23202 | 0 | -23202 |   |   |
| Saving the meters show now | 83918.6 | 97211.4 | 97694.5 | 128772 | 2654.45 | 410251 |   |   |
| Higher water table, not due to the Project | -19612.7 | -18536 | -21485.8 | 0 | 0 | -59634.5 |   |   |
| Well 5 rehabilitation, paid by another award | 0 | -25672.8 | 0 | 0 | 0 | -25672.8 |   |   |
| Verified Annual Savings | 64305.9 | 53002.6 | 76208.7 | 128772 | 2654.45 | 324944 |   |   |
| Check against table above | OK | OK | OK | OK | OK | OK |   |   |
| Why the wells fell short of Exhibit A |   |   |   |   |   |   |   |   |
| Item | Unit | Well 3 | Well 5 | Well 7 |   |   |   |   |
| Intensity the estimate expected | kWh/AF | 380.146 | 433.655 | 445.116 |   |   |   |   |
| Overall efficiency the estimate implies | % | 0.7142 | 0.7266 | 0.7247 |   |   |   |   |
| Overall efficiency measured | % | 0.6951 | 0.7001 | 0.7054 |   |   |   |   |
| Lift in the estimate (September 2023 test) | ft | 265.48 | 308.12 | 315.41 |   |   |   |   |
| Lift at the new flow, Baseline Conditions | ft | 284.345 | 328.578 | 329.83 |   |   |   |   |
| Shortfall from the added lift | kWh/yr | 16748.2 | 15548.3 | 15872.9 |   |   |   |   |
| Shortfall from efficiency below the estimate | kWh/yr | 6945.89 | 9449.09 | 9918.35 |   |   |   |   |
| Total shortfall | kWh/yr | 23694.1 | 24997.4 | 25791.3 |   |   |   |   |
| Check against G5:G7 |   | OK | OK | OK |   |   |   |   |
| Well 3: effect of keeping the 93.0% motor (premium 125 hp is 95.4%) | kWh/yr | 6525.4 |   |   |   |   |   |   |
| the same, dollars a year at the 2025 rate | \$/yr | 652.179 |   |   |   |   |   |   |
| Booster B-2: pump and motor apart |   |   |   |   |   |   |   |   |
| Item | Before | After |   |   |   |   |   |   |
| Overall efficiency | 0.6555 | 0.6727 |   |   |   |   |   |   |
| Motor nominal efficiency (nameplate) | 0.917 | 0.945 |   |   |   |   |   |   |
| Pump alone | 0.7148 | 0.7119 |   |   |   |   |   |   |
| Overall efficiency the estimate implies |   | 0.7463 |   |   |   |   |   |   |

**Sheet: Demand**

| Peak demand reduction (Exhibit B.5) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| On-peak: 4 p.m. to 9 p.m. weekdays, June through September |   |   |   |   |   |   |
| Plant | Runs on-peak? | Before, kW | After, kW | Reduction, kW | Exhibit A estimate, kW | Basis |
| Well 3 | No |   |   | 0 | 9 | Off 4 to 9 p.m. before and after (A. Bishop) |
| Well 5 | No |   |   | 0 | 10 | Off 4 to 9 p.m. before and after |
| Well 7 | No |   |   | 0 | 13 | Off 4 to 9 p.m. before and after |
| Booster B-1 | Yes | 75.2 | 53.6 | 21.6 | 37 | 52 Hz, the June to September speed |
| Booster B-2 | Yes | 37.8 | 37.5 | 0.3 | 2 | One speed |
| Total |   |   |   | 21.9 | 71 |   |
| Check on bills | Average billed kW, Jun-Sep 2023 | Jun-Sep 2025 | Reduction |   |   |   |
| Booster B-1 | 76.25 | 54.125 | 22.125 |   |   |   |
| Booster B-2 | 38.125 | 38.025 | 0.1 |   |   |   |

**Sheet: Cost\_GHG**

| Annual energy cost and greenhouse gas savings (Exhibit C.6) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 2025 energy charge / 2025 kWh for each account. Customer and demand charges left out. |   |   |   |   |   |   |
| Plant | 2025 energy charge, \$ | 2025 energy, kWh | Average energy charge, \$/kWh | Verified savings, kWh/yr | Energy cost saving, \$/yr | GHG saving, lb CO2e/yr |
| Well 3 | 24377 | 243905 | 0.0999 | 64306 | 6427.04 | 33439.1 |
| Well 5 | 19444.6 | 194372 | 0.1 | 53003 | 5302.33 | 27561.6 |
| Well 7 | 32281 | 322365 | 0.1001 | 76209 | 7631.43 | 39628.7 |
| Booster B-1 | 32582.1 | 228804 | 0.1424 | 128772 | 18337.3 | 66961.4 |
| Booster B-2 | 17191.8 | 121496 | 0.1415 | 2654 | 375.543 | 1380.08 |
| Total | 125876 | 1110942 | 0.1172 | 324944 | 38073.7 | 168971 |
| Metric tons |   |   |   |   |   | 76.644 |
| The total-row rate is the savings-weighted average. B-1's 2025 rate includes January to March, before the drive; C.6 calls for the calendar year. |   |   |   |   |   |   |
| Not counted: value to the company | kWh/yr | \$/yr |   |   |   |   |
| Higher water table | 59634.5 | 5966.04 |   |   |   |   |
| Well 5 rehabilitation | 25672.8 | 2568.26 |   |   |   |   |

**Sheet: Costs\_Settlement**

| Eligible Project Costs, incentive and final settlement |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Ledger: Project\_Cost\_Ledger.xlsx (C. Castillo), all 28 lines. The last three columns are our reading of Sections 4 and 7. |   |   |   |   |   |   |   |   |   |   |
| Invoice date | Vendor | Invoice | Description | Plant | Fund | Amount paid, \$ | Eligible? | Report category | Eligible amount, \$ | Reason if left out |
| 2023-10-06 | Box Springs Pump Testing | BST-2317 | Baseline pump tests (5 plants) and application support | All | IWEP | 6850 | No | Not eligible | 0 | Before the Effective Date of March 4, 2024 (4.1) |
| 2024-04-18 | Box Springs Pump Testing | BST-2409 | Pump selection, specifications, bid support | All | IWEP | 11400 | Yes | Engineering, permits, testing | 11400 |   |
| 2024-06-20 | Temescal Valley Pump &amp; Motor | 24-1187 | Bowl assembly, 50% deposit | Well 3 | IWEP | 19450 | Yes | Well 3 | 19450 |   |
| 2024-06-20 | Temescal Valley Pump &amp; Motor | 24-1188 | Bowl assembly, 50% deposit | Well 5 | IWEP | 17200 | Yes | Well 5 | 17200 |   |
| 2024-06-20 | Temescal Valley Pump &amp; Motor | 24-1189 | Bowl assembly, 50% deposit | Well 7 | IWEP | 23300 | Yes | Well 7 | 23300 |   |
| 2024-09-12 | Temescal Valley Pump &amp; Motor | 24-1266 | Motor, 125 hp VHS premium eff., deposit | Well 3 | IWEP | 6900 | Yes | Well 3 | 6900 |   |
| 2024-10-03 | Temescal Valley Pump &amp; Motor | 24-1301 | CO-02 credit, 125 hp motor supply deleted | Well 3 | IWEP | -6900 | Yes | Well 3 | -6900 |   |
| 2024-11-26 | Temescal Valley Pump &amp; Motor | 24-1349 | Pull pump; inspect exist. motor, new bearings, return to service | Well 3 | IWEP | 11350 | Yes | Well 3 | 11350 |   |
| 2024-12-06 | Perris Valley Well Services | PV-4410 | Mobilize, pull pump, video log, pre-rehab step test | Well 5 | GR-23-041 | 14800 | No | Not eligible | 0 | Paid by another public award (4.2, 7.1) |
| 2025-01-20 | Perris Valley Well Services | PV-4438 | Brush, bail, chemical treatment, development, post step test | Well 5 | GR-23-041 | 53650 | No | Not eligible | 0 | Paid by another public award (4.2, 7.1) |
| 2025-01-24 | Temescal Valley Pump &amp; Motor | 25-0018 | Bowl assembly balance; install, align, start-up | Well 3 | IWEP | 39550 | Yes | Well 3 | 39550 |   |
| 2025-02-14 | Arlington Flow &amp; Controls | AFC-7719 | Magnetic flowmeters, 5 ea., with register and telemetry output | All | IWEP | 31500 | Yes | Magnetic flowmeters (5) | 31500 |   |
| 2025-02-27 | Temescal Valley Pump &amp; Motor | 25-0061 | Bowl assembly balance; install, align, start-up | Well 5 | IWEP | 34850 | Yes | Well 5 | 34850 |   |
| 2025-02-27 | Temescal Valley Pump &amp; Motor | 25-0062 | Motor, 100 hp VHS premium eff. | Well 5 | IWEP | 11900 | Yes | Well 5 | 11900 |   |
| 2025-03-14 | Temescal Valley Pump &amp; Motor | 25-0077 | Motor, 150 hp VHS premium eff. | Well 7 | IWEP | 16800 | Yes | Well 7 | 16800 |   |
| 2025-03-21 | Temescal Valley Pump &amp; Motor | 25-0083 | Impeller, wear rings, mechanical seal; install | Booster B-2 | IWEP | 7350 | Yes | Booster B-2 | 7350 |   |
| 2025-03-21 | Temescal Valley Pump &amp; Motor | 25-0084 | Motor, 50 hp premium eff. | Booster B-2 | IWEP | 6480 | Yes | Booster B-2 | 6480 |   |
| 2025-04-07 | Temescal Valley Pump &amp; Motor | 25-0102 | Pull pump; bowl assembly balance; install, start-up | Well 7 | IWEP | 52300 | Yes | Well 7 | 52300 |   |
| 2025-04-07 | Temescal Valley Pump &amp; Motor | 25-0103 | Discharge piping modifications for new meter | Well 7 | IWEP | 9640 | Yes | Well 7 | 9640 |   |
| 2025-04-10 | Temescal Valley Pump &amp; Motor | 25-0109 | VFD 100 hp and inverter-duty motor | Booster B-1 | IWEP | 38900 | Yes | Booster B-1 | 38900 |   |
| 2025-04-10 | Temescal Valley Pump &amp; Motor | 25-0110 | VFD electrical installation, programming, start-up | Booster B-1 | IWEP | 17450 | Yes | Booster B-1 | 17450 |   |
| 2025-04-10 | Temescal Valley Pump &amp; Motor | 25-0111 | Spare keypad, fan kit and control board for stock | Booster B-1 | IWEP | 2485 | No | Not eligible | 0 | Spare parts and stock (4.2) |
| 2025-04-22 | City of Riverside | E25-03318 | Electrical permit, VFD | Booster B-1 | IWEP | 640 | Yes | Engineering, permits, testing | 640 |   |
| 2025-05-02 | Arlington Flow &amp; Controls | AFC-7803 | SCADA software license renewal, 2025-26 | Office | IWEP | 4200 | No | Not eligible | 0 | Operating and license cost (4.2) |
| 2025-05-30 | VGMWC | JE-0525 | Field staff time during pump change-outs, 114 hrs | All | IWEP | 7980 | No | Not eligible | 0 | Recipient's own labor (4.2) |
| 2025-07-03 | Inland Tank Service | 8842 | Forebay tank inspection, coating spot repair | Tank | District | 5600 | No | Not eligible | 0 | Not Exhibit A work; maintenance (4.1, 4.2) |
| 2025-08-22 | Arlington Flow &amp; Controls | AFC-7940 | Annual meter verification, 5 ea. | All | District | 1250 | No | Not eligible | 0 | Yearly operating and maintenance cost (4.2) |
| 2025-11-14 | Box Springs Pump Testing | BST-2531 | Post-installation pump tests (5 plants) | All | IWEP | 7900 | Yes | Engineering, permits, testing | 7900 |   |
| Total |   |   |   |   |   | 454775 |   |   | 357960 |   |
| Coded to IWEP |   |   |   |   |   | 379475 |   |   |   |   |
| IWEP-coded but not eligible |   |   |   |   |   | 21515 |   |   | OK |   |
| Category |   |   | Exhibit A budget, \$ | Eligible paid, \$ | Equal share of meters, \$ | With meters, \$ |   | Difference from budget, \$ |   |   |
| Well 3 |   |   | 84000 | 70350 | 6300 | 76650 |   | -7350 |   |   |
| Well 5 |   |   | 71000 | 63950 | 6300 | 70250 |   | -750 |   |   |
| Well 7 |   |   | 106000 | 102040 | 6300 | 108340 |   | 2340 |   |   |
| Booster B-1 |   |   | 62000 | 56350 | 6300 | 62650 |   | 650 |   |   |
| Booster B-2 |   |   | 21000 | 13830 | 6300 | 20130 |   | -870 |   |   |
| Magnetic flowmeters (5) |   |   |   | 31500 |   |   |   |   |   |   |
| Engineering, permits, testing |   |   | 21000 | 19940 |   | 19940 |   | -1060 |   |   |
| Total |   |   | 365000 | 357960 | 31500 | 357960 |   | -7040 |   |   |
| The meters came on one invoice (AFC-7719, \$31,500). The equal share of \$6,300 a plant is only so that plants can be set beside the Exhibit A budgets, which include the meters. The Well 3 motor deposit (\$6,900) and its credit cancel. |   |   |   |   |   |   |   |   |   |   |
| Incentive and settlement |   |   | How | Amount |   |   |   |   |   |   |
| Verified Annual Savings, kWh |   |   | Sheet Savings | 324944 |   |   |   |   |   |   |
| Incentive at \$0.24/kWh |   |   | 5.1 | 77986.6 |   |   |   |   |   |   |
| Limit (a): Reserved Amount |   |   | 5.2(a) | 110880 |   |   |   |   |   |   |
| Limit (b): 50% of Eligible Project Costs |   |   | 5.2(b) | 178980 |   |   |   |   |   |   |
| Incentive earned |   |   | Smallest of the three | 77986.6 |   |   |   |   |   |   |
| Installation Payment received June 27, 2025 |   |   | 5.3; ledger, Receipts | 88704 |   |   |   |   |   |   |
| Check: 80% of Reserved Amount |   |   | 5.3 | OK |   |   |   |   |   |   |
| Final settlement (negative = Recipient returns) |   |   | 5.4 | -10717.4 |   |   |   |   |   |   |
| Savings that would have earned the Installation Payment, kWh |   |   | E54 / rate | 369600 |   |   |   |   |   |   |
| Last 20% of the Reserved Amount |   |   | For the budget comparison | 22176 |   |   |   |   |   |   |

**Sheet: Accuracy**

| How accurate the verified savings are (Exhibit C.8) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Instrument accuracies are from the test sheets and the meter record. We take them as limits that hold about 19 times in 20. |   |   |   |   |   |   |   |
| Instrument allowance | Value |   |   |   |   |   | Source |
| Portable ultrasonic flow | 0.02 |   |   |   |   |   | Test sheets |
| Power analyzer | 0.01 |   |   |   |   |   | Test sheets |
| Magnetic flowmeter (Well 7 after) | 0.01 |   |   |   |   |   | Pass limit, AFC-7940. Errors found were 0.3% or less |
| Line | Well 3 | Well 5 | Well 7 | Booster B-1 | Booster B-2 | Total | Note |
| Before, kWh a year at Baseline deliveries | 323691 | 312174 | 449190 | 350057 | 131511 | 1,566,623.44 |   |
| After, kWh a year at Baseline deliveries | 259385 | 259171 | 372982 | 221285 | 128857 | 1,241,679.78 |   |
| Flow accuracy, before | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |   |   |
| Flow accuracy, after | 0.02 | 0.02 | 0.01 | 0.02 | 0.02 |   |   |
| Allowance on the lift restatement, ft | 5 | 7 | 5 | 0 | 0 |   | Our judgment. Tank level was not written down at the tests; sounder is 0.5 ft. Well 5 adds the 2023 drawdown carried to a higher flow (the 2024 step tests suggest about 5 ft more) |
| Same, kWh/yr | 4561.09 | 5521.36 | 5654.15 | 0 | 0 |   |   |
| Accuracy of savings, +/- kWh/yr | 10335.9 | 10620.6 | 12675.9 | 9260.32 | 4117 | 21977.5 | Errors taken as unrelated from test to test |
| Verified Annual Savings, kWh/yr | 64306 | 53003 | 76209 | 128772 | 2654 | 324944 |   |
| Accuracy, +/- % | 0.1607 | 0.2004 | 0.1663 | 0.0719 | 1.5512 | 0.0676 |   |
| Low | 53970.1 | 42382.4 | 63533.1 | 119512 | -1463 | 302967 |   |
| High | 74641.9 | 63623.6 | 88884.9 | 138032 | 6771 | 346921 |   |
| Incentive, low to high, \$ |   |   |   |   | 72712 | 83261.2 | F = low, G = high |
| Outer case: the same instrument error at every plant in a round |   |   |   |   |   |   |   |
| Flow, 2023 round | 31332.5 |   |   |   |   |   |   |
| Flow, 2025 round (ultrasonic plants) | 17374 |   |   |   |   |   |   |
| Flow, 2025 Well 7 meter | 3729.82 |   |   |   |   |   |   |
| Power, 2023 round | 15666.2 |   |   |   |   |   |   |
| Power, 2025 round | 12416.8 |   |   |   |   |   |   |
| Lift restatement | 9124.61 |   |   |   |   |   |   |
| Combined, +/- kWh/yr | 42194.3 |   |   |   |   |   |   |
| Combined, +/- % | 0.1299 |   |   |   |   |   |   |
| High end, kWh/yr | 367138 |   |   |   |   |   |   |
| Incentive at the high end | 88113.2 |   |   |   |   |   |   |
| Below the Installation Payment? | Yes |   |   |   |   |   |   |

… (5 more sheets in the original file: Sensitivity, Curve\_Check, Monthly, Bill\_Check, Water\_Levels)

## VGMWC\_IWEP\_24-017\_Final\_Report.docx

[Open the file](output/VGMWC_IWEP_24-017_Final_Report.docx) · Word document, 505 KB

FUNDING AGREEMENT No. IWEP 24-017

Final Report

Pumping Plant Efficiency Project

Wells 3, 5 and 7 and Boosters B-1 and B-2

[TABLE]

Sections 1 to 10 of this report follow items C.1 to C.10 of Exhibit C, in order.

#### 1. Executive summary

Victoria Groves Mutual Water Company (the Company, or the Recipient in the Agreement) upgraded five pumping plants in early 2025 with help from the Inland Water-Energy Partnership (the Program). All five were running before the June 30, 2025 deadline. All five tested lower in electricity per acre-foot, though the gain at Booster B-2 is too small to be sure of.

**The Project saves 324,944 kWh a year, 70 percent of the 462,000 kWh estimated in the application.** That is about a fifth of the energy these plants used in 2023.

Table 1. Results

| **Result**                            | **Amount**                              | **Application or limit** |
|---------------------------------------|-----------------------------------------|--------------------------|
| Verified Annual Savings               | 324,944 kWh/yr                          | 462,000 kWh/yr           |
| Accuracy of that figure               | ± 7% (about 22,000 kWh)                 |                          |
| Summer on-peak demand reduction       | 21.9 kW                                 | 71 kW                    |
| Energy cost savings                   | \$38,074 a year                         |                          |
| Greenhouse gas savings                | 168,971 lb CO2e a year (77 metric tons) |                          |
| Eligible Project Costs                | \$357,960                               | \$365,000 budget         |
| Incentive earned at \$0.24 per kWh    | \$77,986.56                             | \$110,880 limit          |
| Installation Payment already received | \$88,704.00                             |                          |
| **Final settlement**                  | **Recipient returns \$10,717.44**       |                          |

**Money.** The Program advanced 80 percent of the full amount in June 2025. The verified savings earn less than that advance, so the Company returns \$10,717.44 within 60 days after the Program accepts this report. No further payment is due to the Company.

**Why the savings are lower than the estimate.** The estimate left out the extra lift that comes with higher flow from the new pumps. It also took Booster B-1 at one slow speed all year, when half its water is pumped at the faster summer speed. Booster B-2 gained little beyond its new motor.

**What the Company sees on its meters is better than what counts.** At today's water levels the plants use about 410,000 kWh a year less than in 2023. Some 85,000 kWh of that comes from a higher water table and from the Well 5 rehabilitation, which another public program paid for. The Agreement does not count either one.

**Two choices matter most.** At Well 7 we (Box Springs Pump Testing) set aside our portable flow reading, which was about 11 percent high, and used the site flowmeter. At all three wells we restated the new tests at the 2023 water level. Section 3 gives the reasons.

##### Words used in this report

| **Term**                 | **Meaning**                                                                                                                                                               |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Acre-foot (AF)**       | Enough water to cover one acre a foot deep: 325,851 gallons.                                                                                                              |
| **kWh per acre-foot**    | The electricity it takes to move one acre-foot. Like fuel per mile: lower is better.                                                                                      |
| **Standing water level** | Depth to water in the well with the pump off.                                                                                                                             |
| **Drawdown**             | How far the water in the well drops while the pump runs. More flow means more drawdown.                                                                                   |
| **Specific capacity**    | Gallons per minute a well gives for each foot of drawdown. It shows the health of the well, not the pump.                                                                 |
| **Total lift**           | The full height the pump works against: depth to pumping water plus the pressure at the surface, in feet.                                                                 |
| **Overall efficiency**   | Share of the electricity that ends up as useful work on the water, counting both pump and motor.                                                                          |
| **Hz**                   | Drive speed. 60 Hz is full speed.                                                                                                                                         |
| **Baseline Conditions**  | The 2023 deliveries and the site conditions at the September 2023 tests: water table, well and tank. The Agreement fixes both so that only the new equipment is measured. |

#### 2. The Project as built

Three wells pump from the basin into the forebay tank. Booster B-1 lifts water from the tank to the Hill Zone and Booster B-2 to the Grove Zone.

(picture: Schematic: Wells 3, 5 and 7 feed the forebay tank; boosters B-1 and B-2 and a gravity line leave it. M marks each magnetic flowmeter.)

Figure 1. The system. M = new magnetic flowmeter. From record drawing D-1.

Table 2. Work installed

| **Plant**       | **Installed**                                                                                                      | **Back in service** | **Tested**  | **Days running** |
|-----------------|--------------------------------------------------------------------------------------------------------------------|---------------------|-------------|------------------|
| **Well 3**      | National 12-in, 5-stage bowl assembly. Existing 125 hp motor, inspected, with new bearings. 10-in flowmeter.       | Jan 24, 2025        | Nov 4, 2025 | 284              |
| **Well 5**      | National 11-in, 6-stage bowl assembly. New 100 hp motor, 95.4%. 8-in flowmeter.                                    | Feb 26, 2025        | Nov 4, 2025 | 251              |
| **Well 7**      | National 12-in, 6-stage bowl assembly. New 150 hp motor, 95.8%. 10-in flowmeter and new discharge piping.          | Apr 3, 2025         | Nov 5, 2025 | 216              |
| **Booster B-1** | 100 hp variable-frequency drive and new inverter-duty motor, 95.4%. Manual valve locked full open. 8-in flowmeter. | Apr 2, 2025         | Nov 6, 2025 | 218              |
| **Booster B-2** | New impeller, wear rings and seal. New 50 hp motor, 94.5%. 6-in flowmeter.                                         | Mar 20, 2025        | Nov 6, 2025 | 231              |

All plants were in service before June 30, 2025. All tests came after more than 60 days of running and before November 30, 2025, as Section 3 of the Agreement requires.

##### Differences from Exhibit A

1.  **Well 3 kept its old motor.** Exhibit A called for a new 125 hp premium-efficiency motor. The lead time was 26 weeks, so change order CO-02 (October 3, 2024) deleted it for a credit of \$6,900. The 93.0 percent motor was inspected, given new bearings and put back. A premium motor is 95.4 percent. We estimate the change cost about 6,500 kWh a year.

2.  **Well 7 piping and test station.** The discharge piping was changed to fit the flowmeter, as planned. The painted spot for a portable meter also moved, to 2 ft 6 in past the check valve, and a chlorine feed enclosure now stands over the 2023 spot. This affected the November test (Section 3). The enclosure is not in Exhibit A, and the Project ledger shows no charge for it.

3.  **Well 5 was rehabilitated first, under another award.** From December 2024 to January 2025 Perris Valley Well Services cleaned the well under Upper Santa Ana Groundwater Reliability Program award GR-23-041, which paid 100 percent of the \$68,450 contract. It is not Project work. Its cost and its energy savings are left out (Agreement Section 7.1). Section 7.2 asks the Recipient to tell the Program about such awards, and it is described here for that purpose.

4.  **Small items.** Stainless column bolting went in at Wells 3, 5 and 7 at no cost (CO-01). B-2 also received a new mechanical seal. A spare keypad, fan kit and control board were bought for B-1 stock and are not charged to the Project.

No pumping plant was removed from the Project.

#### 3. How the savings were measured

##### 3.1 Method

We followed the Measurement and Verification Plan in Exhibit B (IPMVP Option A). Each plant was tested before and after the work. The savings are:

**(kWh per acre-foot before − kWh per acre-foot after) × 2023 deliveries**

Both figures are stated at Baseline Conditions. Box Springs Pump Testing made both rounds of tests. Flow was read with a portable ultrasonic meter, power with a three-phase analyzer, water level with an electric sounder and pressure with a test gauge.

##### 3.2 Test results

Table 3. Well tests as measured

|                               | **Well 3 2023** | **Well 3 2025** | **Well 5 2023** | **Well 5 2025** | **Well 7 2023** | **Well 7 2025** |
|-------------------------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| Standing water level, ft      | 182.4           | 160.9           | 196.0           | 172.5           | 205.0           | 186.0           |
| Pumping water level, ft       | 223.9           | 217.8           | 257.3           | 219.4           | 243.8           | 234.6           |
| Drawdown, ft                  | 41.5            | 56.9            | 61.3            | 46.9            | 38.8            | 48.6            |
| Discharge pressure, psi       | 18.0            | 19.5            | 22.0            | 23.0            | 31.0            | 33.0            |
| Total lift, ft                | 265.5           | 262.8           | 308.1           | 272.5           | 315.4           | 310.8           |
| Flow, portable meter, gpm     | 905             | 1,240           | 760             | 985             | 1,010           | 1,398 \*        |
| Flow, site meter, gpm         | 893             | 1,232           | 768             | 991             | 998             | 1,263           |
| **Flow used, gpm**            | **905**         | **1,240**       | **760**         | **985**         | **1,010**       | **1,263**       |
| Input power, kW               | 87.0            | 88.3            | 80.9            | 72.2            | 107.1           | 104.8           |
| Overall efficiency, %         | 52.0            | 69.5            | 54.5            | 70.0            | 56.0            | 70.5            |
| **Energy, kWh/AF, as tested** | **522.1**       | **386.7**       | **578.1**       | **398.1**       | **575.9**       | **450.6**       |

\* Set aside. See Section 3.5. With the portable reading the Well 7 test sheet shows 407.1 kWh/AF and 78.1 percent.

Table 4. Booster tests

[TABLE]

In 2023 the B-1 pump made 118 psi and the partly closed valve wasted everything above the 84 psi the zone needed. At 52 Hz the pump now makes 84 psi at the same 1,050 gpm, with the valve open. Figures in Tables 3 and 4 are recalculated from the readings and may differ from the test sheets by 0.1.

##### 3.3 Wells: back to the 2023 water level

The water table rose about 20 feet between the two tests. The standing level came up 21.5 ft at Well 3, 23.5 ft at Well 5 and 19.0 ft at Well 7. Monitoring well MW-1, which has no pump, rose 20.3 ft, so the rise belongs to the basin and not to the Project. Any pump uses less energy when water is closer to the surface.

(picture: Line chart of standing water levels from 2023 to 2025 at MW-1 and Wells 3, 5 and 7. All four rise about 20 feet between the two rounds of tests.)

Figure 2. The water table rose about 20 feet between the two rounds of tests.

The bills show the same thing. From October 2023 to October 2024, with the old pumps still in place, energy per acre-foot fell 4 to 5 percent at the three wells.

Exhibit B.4 therefore has both tests stated at Baseline Conditions. We rebuilt the lift each new pump would face with the September 2023 water table, then scaled the tested energy by the ratio of the two lifts:

Table 5. New well pumps restated at Baseline Conditions

|                                           | **Well 3** | **Well 5** | **Well 7** |
|-------------------------------------------|------------|------------|------------|
| Standing water level, September 2023, ft  | 182.4      | 196.0      | 205.0      |
| Drawdown at the new flow, ft              | 56.9       | 79.4       | 48.6       |
| Discharge head at the new flow, ft        | 45.0       | 53.1       | 76.2       |
| **Total lift at Baseline Conditions, ft** | **284.3**  | **328.6**  | **329.8**  |
| Total lift as tested, ft                  | 262.8      | 272.5      | 310.8      |
| Energy as tested, kWh/AF                  | 386.7      | 398.1      | 450.6      |
| **Energy at Baseline Conditions, kWh/AF** | **418.4**  | **479.9**  | **478.2**  |

For example, at Well 3: 386.7 × 284.3 ÷ 262.8 = 418.4 kWh/AF.

- **The added drawdown stays in.** The new pumps move 25 to 37 percent more water per minute, which pulls the well down further. That is a result of the Project and takes real energy, so we did not remove it.

- **Well 5 uses the well as it was in 2023.** The rehabilitation raised specific capacity from 12.4 to 21.0 gpm per foot. Because another award paid for it, we used the 2023 figure: 985 gpm ÷ 12.4 gives 79.4 ft of drawdown, where the test showed 46.9 ft.

##### 3.4 Booster B-1: each season at its own speed

The operator runs B-1 at three stored speeds, the same since start-up in April 2025 as planned from here on. We applied the test at each speed to the 2023 deliveries for the months when that speed is used.

Table 6. B-1 energy by season

| **Speed and months**                   | **2023 deliveries, AF** | **Tested, kWh/AF** | **Energy, kWh** |
|----------------------------------------|-------------------------|--------------------|-----------------|
| 52 Hz: June to September               | 447.6                   | 277.2              | 124,089         |
| 44 Hz: March to May, October, November | 342.8                   | 220.1              | 75,448          |
| 38 Hz: December to February            | 109.6                   | 198.4              | 21,748          |
| **Year**                               | **900.0**               | **245.9**          | **221,285**     |

##### 3.5 Departures from the Plan (Exhibit B.7)

**Well 7 flow.** The Plan calls for flow from the portable ultrasonic meter. At Well 7 in November it read 1,398 gpm while the new site flowmeter read 1,263 gpm. We set the portable reading aside and used the site meter, for four reasons:

- **Pipe layout.** The portable meter sat 2 ft 6 in past the check valve, only 3 pipe diameters. These meters commonly need 10 or more to settle the flow. At Wells 3 and 5 the station has 11 and 12.5 diameters, and there the two meters agree within 1 percent. The Well 7 site meter has 8.4 diameters ahead and 3 after; its maker asks for 5 and 2.

- **The tank.** On the night of November 12, with the outlet shut, Well 7 alone raised the 80-ft tank from 10.3 to 18.4 ft in four hours. That is 1,269 gpm.

- **The pump.** At the measured lift the maker's curve cannot give 1,398 gpm (Figure 3). The reading would also mean a plant more efficient than its own pump and motor combined.

- **The meter.** It passed its in-place check on August 20, 2025 with 0.2 percent error. It also gives the well the same specific capacity as in 2023, 26.0 gpm per foot.

(picture: Pump curve for Well 7. The site flowmeter reading of 1,263 gpm lies just below the curve. The portable reading of 1,398 gpm lies above it.)

Figure 3. Well 7: the portable reading is beyond what the pump can deliver.

(picture: Well discharge piping at Wells 3, 5 and 7, with distances from check valve to portable meter station U and magnetic flowmeter M.) and site flowmeter (M) at each well. From record drawing D-4.")

Figure 4. Portable meter station (U) and site flowmeter (M) at each well. From record drawing D-4.

**Effect:** this lowers the Well 7 savings by 36,017 kWh a year, from 112,226 to 76,209, and the incentive by \$8,644.

There were no other departures. B-1 was tested at three speeds. B-2 needed no adjustment: suction pressure was the same in both tests and discharge pressure differed by 0.5 psi.

##### 3.6 Check against the monthly meters (Exhibit B.6)

Monthly readings were kept for all five plants from January 2023 to December 2025. They agree with every test within 1 percent. The record shows no water from Well 3 or Well 5 until the month after each went back in service. That does not affect the savings.

Table 7. Tests and monthly meters, kWh/AF at the water level of the day

| **Plant**          | **Before: meters, 2023** | **Before: test** | **After: meters, 2025** | **After: test** |
|--------------------|--------------------------|------------------|-------------------------|-----------------|
| Well 3             | 517.6                    | 522.1            | 385.4                   | 386.7           |
| Well 5             | 573.4                    | 578.1            | 396.8                   | 398.1           |
| Well 7             | 571.0                    | 575.9            | 450.0                   | 450.6           |
| Booster B-1, 52 Hz | 388.9                    | 389.0            | 276.5                   | 277.2           |
| Booster B-1, 44 Hz | –                        | –                | 220.6                   | 220.1           |
| Booster B-1, 38 Hz | –                        | –                | 197.8                   | 198.4           |
| Booster B-2        | 321.7                    | 320.8            | 313.9                   | 314.3           |

#### 4. Verified Annual Savings

Table 8. Verified Annual Savings and the application estimate

| **Plant**   | **Before, kWh/AF** | **After, kWh/AF** | **2023 deliveries, AF** | **Verified savings, kWh/yr** | **Estimate, kWh/yr** | **Difference** |
|-------------|--------------------|-------------------|-------------------------|------------------------------|----------------------|----------------|
| Well 3      | 522.1              | 418.4             | 620                     | 64,306                       | 88,000               | −27%           |
| Well 5      | 578.1              | 479.9             | 540                     | 53,003                       | 78,000               | −32%           |
| Well 7      | 575.9              | 478.2             | 780                     | 76,209                       | 102,000              | −25%           |
| Booster B-1 | 389.0              | 245.9             | 900                     | 128,772                      | 178,000              | −28%           |
| Booster B-2 | 320.8              | 314.3             | 410                     | 2,654                        | 16,000               | −83%           |
| **Total**   |                    |                   | **3,250**               | **324,944**                  | **462,000**          | **−30%**       |

Both intensities are at Baseline Conditions. The workbook carries full precision, so a hand check from the rounded figures may differ by a few kWh.

(picture: Bar chart of estimated and verified savings by plant.)

Figure 5. Savings by plant, kWh a year.

##### Why each plant differs from its estimate

All five are more than 10 percent below the estimate.

- **Wells 3, 5 and 7 (27, 32 and 25 percent below).** The estimate used the September 2023 lift. But the new pumps move more water, so they draw the wells down further and push against more pipe friction. The lift at Baseline Conditions is 14 to 20 ft more than the estimate allowed. That accounts for 16,748, 15,548 and 15,873 kWh of the shortfall. The rest (6,946, 9,449 and 9,918 kWh) is efficiency: the estimate implies 71 to 73 percent overall, and the plants tested at 69.5 to 70.5 percent. At Well 3 the motor that was not replaced explains nearly all of that second part.

- **Booster B-1 (28 percent below).** The estimate came from the drive vendor's calculator at a single operating point. It implies 191 kWh/AF all year, lower than we measured even at the slowest speed (198). In practice half the water is pumped in summer at 52 Hz, which takes 277. B-1 still gives the largest saving of the five and uses 37 percent less energy than before.

- **Booster B-2 (83 percent below).** The estimate assumed the pump would return to about 75 percent overall efficiency. It tested at 67.3 percent, up from 65.5. With the motors taken out at their nameplate values, the pump itself tested about the same before and after (71 percent), so the gain is essentially the new motor. The saving is smaller than the accuracy of the test, so it cannot be told apart from zero. We report it as measured.

##### What the meters show, and what counts

A reader who compares the two sets of test sheets line by line will get about 467,000 kWh, close to the application. That match is a coincidence. Figure 6 shows the steps from there to the verified figure. (The Well 7 step is 34,000 kWh here and 36,000 in Section 3.5 because here it is taken before the water-level step.)

(picture: Waterfall chart from 467 thousand kWh on the bare test sheets to 325 thousand kWh verified.)

Figure 6. From the bare test sheets to Verified Annual Savings. Rounded; the workbook has the exact steps.

The middle bar, 410,251 kWh, is what the Company is getting at today's water levels. The higher water table gives 59,634 kWh of it and the Well 5 rehabilitation 25,673 kWh. Both are real and both lower the Company's bills. Neither was paid for by this Agreement, and the water table can fall again.

**Well 5 in particular.** Drawdown fell from 61.3 to 46.9 ft even though the well now gives more water. That improvement is the work of the well cleaning. The new pump and motor account for 53,003 kWh a year.

#### 5. Peak demand

**The Project lowers summer on-peak demand by 21.9 kW.** The estimate was 71 kW. On-peak is 4 to 9 p.m. on weekdays, June through September.

Table 9. Load in the on-peak period, kW

| **Plant**           | **Runs on-peak?**   | **Before** | **After** | **Reduction** | **Estimate** |
|---------------------|---------------------|------------|-----------|---------------|--------------|
| Wells 3, 5 and 7    | No, before or after | –          | –         | 0.0           | 32           |
| Booster B-1 (52 Hz) | Yes                 | 75.2       | 53.6      | 21.6          | 37           |
| Booster B-2         | Yes                 | 37.8       | 37.5      | 0.3           | 2            |
| **Total**           |                     |            |           | **21.9**      | **71**       |

The wells have always been shut off from 4 to 9 p.m. on summer weekdays while the tank carries the load, so they give no on-peak reduction. The estimate counted 32 kW for them. The bills agree on B-1: its average billed demand for June to September fell 22.1 kW from 2023 to 2025. No incentive is paid for demand.

#### 6. Energy cost and greenhouse gas savings

Each plant's savings are priced at its own average energy charge for 2025, with no customer or demand charges.

Table 10. Annual cost and greenhouse gas savings

| **Plant**   | **Savings, kWh** | **2025 energy charge, \$/kWh** | **Cost savings, \$/yr** | **Greenhouse gas, lb CO2e/yr** |
|-------------|------------------|--------------------------------|-------------------------|--------------------------------|
| Well 3      | 64,306           | 0.0999                         | 6,427                   | 33,439                         |
| Well 5      | 53,003           | 0.1000                         | 5,302                   | 27,562                         |
| Well 7      | 76,209           | 0.1001                         | 7,631                   | 39,629                         |
| Booster B-1 | 128,772          | 0.1424                         | 18,337                  | 66,961                         |
| Booster B-2 | 2,654            | 0.1415                         | 376                     | 1,380                          |
| **Total**   | **324,944**      |                                | **38,074**              | **168,971**                    |

The greenhouse gas factor is 0.52 lb CO2e per kWh, and the total equals 76.6 metric tons. The boosters pay more per kWh because they run through the on-peak hours. These figures leave out the water table and Well 5 rehabilitation, which are worth about \$8,500 a year more at present.

#### 7. Eligible costs, incentive and settlement

Table 11. Eligible Project Costs

| **Category**                     | **Exhibit A budget** | **Eligible cost** | **Cost with equal share of meters**\* |
|----------------------------------|----------------------|-------------------|---------------------------------------|
| Well 3                           | \$84,000             | \$70,350          | \$76,650                              |
| Well 5                           | \$71,000             | \$63,950          | \$70,250                              |
| Well 7                           | \$106,000            | \$102,040         | \$108,340                             |
| Booster B-1                      | \$62,000             | \$56,350          | \$62,650                              |
| Booster B-2                      | \$21,000             | \$13,830          | \$20,130                              |
| Magnetic flowmeters (5)          | in plant budgets     | \$31,500          |                                       |
| Engineering, permits and testing | \$21,000             | \$19,940          | \$19,940                              |
| **Total**                        | **\$365,000**        | **\$357,960**     | **\$357,960**                         |

\* The meters came on one \$31,500 invoice. The last column adds \$6,300 to each plant only to compare with Exhibit A.

The Company's ledger codes \$379,475 to this Agreement. Four of those entries, \$21,515 in all, are not eligible under Section 4 and are left out:

Table 12. Ledger entries coded to this Agreement but left out

| **Entry**                                            | **Amount** | **Reason**                                       |
|------------------------------------------------------|------------|--------------------------------------------------|
| Baseline tests and application support, October 2023 | \$6,850    | Before the Effective Date of March 4, 2024 (4.1) |
| Spare keypad, fan kit and control board              | \$2,485    | Spare parts and stock (4.2)                      |
| SCADA software license renewal                       | \$4,200    | Operating and license cost (4.2)                 |
| Field staff time, 114 hours                          | \$7,980    | Recipient's own labor (4.2)                      |

Also left out are the \$68,450 Well 5 rehabilitation, paid in full by award GR-23-041, and two District-funded maintenance items: the tank coating repair (\$5,600) and the yearly meter check (\$1,250). The Well 3 motor deposit and its credit cancel. The \$11,350 spent to pull the Well 3 pump and refit its motor is counted, because it took the place of the new motor. Eligible costs include \$19,300 paid to Box Springs Pump Testing for pump selection, specifications and the November 2025 tests.

Table 13. Incentive and final settlement

| **Step**                                                     | **Amount**      |
|--------------------------------------------------------------|-----------------|
| Incentive: 324,944 kWh × \$0.24 (5.1)                        | \$77,986.56     |
| Limit (a): Reserved Amount (5.2)                             | \$110,880.00    |
| Limit (b): 50 percent of Eligible Project Costs (5.2)        | \$178,980.00    |
| **Incentive earned** (neither limit applies)                 | **\$77,986.56** |
| Less Installation Payment received June 27, 2025 (5.3)       | −\$88,704.00    |
| **Final settlement: Recipient returns to the Program (5.4)** | **\$10,717.44** |

The return is due within 60 days of acceptance. The Installation Payment would have needed 369,600 kWh of savings to be fully earned.

#### 8. How accurate the savings are

**We put the Project total within about 7 percent: 324,944 kWh, give or take about 22,000.** That range earns between \$72,700 and \$83,300. The Company has a return to make at either end.

Table 14. Accuracy by plant

|                      | **Well 3** | **Well 5** | **Well 7** | **B-1** | **B-2** | **Total** |
|----------------------|------------|------------|------------|---------|---------|-----------|
| Savings, kWh/yr      | 64,306     | 53,003     | 76,209     | 128,772 | 2,654   | 324,944   |
| Give or take, kWh/yr | 10,336     | 10,621     | 12,676     | 9,260   | 4,117   | 21,977    |
| Give or take, %      | 16%        | 20%        | 17%        | 7%      | 155%    | 7%        |

**Basis.** The test instruments are stated at 2 percent for flow and 1 percent for power. For Well 7 in 2025 we used the flowmeter's 1 percent pass limit. We take these as limits that hold about 19 times in 20. To them we added 5 to 7 ft of lift for restating the wells, our judgment, because the tank level was not recorded during the tests. We combined the errors by the square root of the sum of squares. Deliveries are fixed by the Agreement and carry no error here. Savings are a difference between two larger numbers, which is why each plant is less certain than the total.

**If the instruments were off the same way at every plant** in a round, the range widens to about 13 percent. The top of it would earn about \$88,100, still just under the Installation Payment. The monthly meters agree with the tests within 1 percent, so we think this unlikely.

**Other ways to restate the wells.** We checked the method with the maker's pump curves, which allow for the new pumps slowing a little against a deeper 2023 water level. That gives 334,384 kWh, within 3 percent. A third reading would hold the wells to the whole September 2023 lift and ignore the added drawdown and friction. It gives 374,596 kWh and an incentive of \$89,903. We did not use it: that added lift is caused by the new pumps and uses real energy.

#### 9. Keeping the savings, and lessons

##### What the Company should do

| **Action**                                                                                                                                                      | **When**                   | **Why**                                                                                                         |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|-----------------------------------------------------------------------------------------------------------------|
| Keep B-1 on its three season speeds and leave the manual valve locked open.                                                                                     | Always                     | At 52 Hz all year, B-1 savings fall from 128,772 to 100,548 kWh.                                                |
| Keep the wells off from 4 to 9 p.m. on summer weekdays.                                                                                                         | June to September          | Avoids on-peak energy and demand.                                                                               |
| Work out kWh/AF for each plant from the bill and flowmeter. Compare with Table 7 (After: meters). Look into anything more than 5 percent higher for two months. | Monthly                    | First sign of wear. At the wells allow about 1.5 kWh/AF for each foot the water table drops.                    |
| Sound all wells and MW-1 with the pump off.                                                                                                                     | Monthly                    | Separates a falling water table from a worn pump.                                                               |
| Repeat the Well 5 step test. Plan a light treatment when specific capacity falls below 17 gpm per foot.                                                         | Every two years            | The contractor expects the fouling to return. The cleaning saves about 26,000 kWh a year on top of the Project. |
| Have the flowmeters checked in place.                                                                                                                           | Yearly; next August 2026   | They are now the best flow record.                                                                              |
| Test all five pumps. At Well 7 use the site flowmeter, or mark a new portable station with at least 10 diameters of straight pipe. Write down the tank level.   | Yearly                     | Keeps tests comparable.                                                                                         |
| Ask the pump contractor to check the B-2 impeller trim and ring clearance.                                                                                      | Soon                       | The new parts show no gain so far.                                                                              |
| Fit a premium motor at Well 3.                                                                                                                                  | When the motor is next due | Worth about \$650 a year; too little to change a good motor early.                                              |

##### Lessons for other water companies

- **Estimate at the lift the new pump will make.** A stronger pump draws the well down further. Use the specific capacity, not the old lift.

- **Estimate a variable-speed drive month by month.** One operating point can miss by a quarter or more.

- **Protect the test spot.** Show the portable meter station, with its straight pipe, on the drawings before piping is moved.

- **Put in good flowmeters, and check them once against a tank.** A tank, a level gauge and a watch settled the question at Well 7.

- **Watch the water table.** A rising water table lowers energy use whether or not the pump has improved.

- **Do not spend an advance in full until savings are verified.** Final results can come in below the estimate.

- **Keep other grants apart from the start.** Separate tests before and after the Well 5 cleaning made it possible to tell its savings from those of the pump.

#### 10. Engineer's statement

I am a professional engineer registered in California. This Final Report was prepared under my direction for Funding Agreement IWEP 24-017. I have reviewed the pump tests, the operating, water level and cost records, and the calculations described here.

In my opinion the Verified Annual Savings of 324,944 kWh were determined under the Measurement and Verification Plan in Exhibit B, with the departure described in Section 3.5, and this report meets Exhibit C. My opinion rests on records supplied by the Recipient and its contractors, which I have relied on as supplied, and on tests made by Box Springs Pump Testing, Inc. Box Springs also provided pump selection, specifications and bid support for the Project.

| **Signature**                 |                                                       |
|-------------------------------|-------------------------------------------------------|
| **Name**                      | Lorraine Edwards, PE                                  |
| **Firm**                      | Box Springs Pump Testing, Inc., Riverside, California |
| **California license number** |                                                       |
| **Date**                      |                                                       |
| **Seal**                      |                                                       |

##### Records used

Funding Agreement IWEP 24-017. Box Springs test reports PT-23-141 to 145 (September 12 to 14, 2023) and PT-25-208 to 212 (November 4 to 6, 2025). Company pumping and power record, water level soundings and cost ledger, January 2023 to December 2025. Temescal Valley Pump & Motor submittals and change orders, Job 24-063. Arlington Flow & Controls meter records, AFC-7940. Perris Valley Well Services completion report, Job 24-212. Record drawings D-1 and D-4, Rev 2. Field Superintendent Anthony Bishop's written answers, January 8, 2026.
