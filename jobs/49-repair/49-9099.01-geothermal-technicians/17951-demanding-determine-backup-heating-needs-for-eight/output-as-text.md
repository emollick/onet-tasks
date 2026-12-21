# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RB\_Calculation\_Workbook\_WO26-1163.xlsx

[Open the file](output/RB_Calculation_Workbook_WO26-1163.xlsx) · Excel workbook, 5.1 MB

**Sheet: Read me**

| Rouge Bend residences: auxiliary and emergency heating and cooling |   |
|---|---|
| Calculation workbook for work order 26-1163. Supports the determination memo of 27 April 2026. |   |
| How to follow it |   |
| 1 | Start at Summary. It gives each determination, the temperature reached and the output required. Every figure is a live formula. |
| 2 | Open a residence sheet. The top gives its values and results. Below are the hour-by-hour runs: COLD-100 from row 50, HOT-100 from row 178, single failure from row 308, outage from row 330. Runs sit side by side (A, B, C, D). |
| 3 | Model fit shows where each building value came from. It reads the BAS winter and BAS summer sheets, which hold the full trends. |
| 4 | Electrical holds generator loading, motor starting and service checks. Options compares measures. Emails checked answers Ms. Pierce and Mr. Chavez. |
| 5 | To test a change, edit a blue or yellow cell on Inputs. Added heat and cooling are in Inputs H43:I50. |
| The method in five lines |   |
| a | Heat to the house each hour = heat taken from the loop (gpm x temperature drop x 485) + 3.412 x panel kW less the loop pump. Heater kW is inside the panel reading. |
| b | A fit of that heat against indoor-outdoor difference, time of day and sun gives each house's real heat loss and gains. The cool-down of 24 January gives its heat storage. |
| c | A fit of loop temperature against heat taken gives how far the loop falls under load, over about 4 hours and about 2 days. |
| d | The planning weather is then run through hour by hour: loop temperature, unit output from the KV tables times the measured ratio, heat loss, new space temperature. |
| e | Single failure and outage start at 73°F, with the loop as the cold event has left it. |
| Assumptions to know about |   |
| i | Basswood HP-2 is repaired, Hawthorn's loop is restored to 21 percent methanol, and Catalpa's ERV stays repaired. January as-found runs are on their own sheets. |
| ii | Portable heaters are not credited. Equipment with no power in an outage is not credited. |
| iii | No credit is taken for the ERV stopping in an outage. The January record does not show one that could be measured. |
| iv | Wind is not in the weather files. The fits hold the average wind of January 2026. |
| v | The trial outputs (yellow, block D in heating, block C in cooling) were found by goal seek. If inputs change, seek again: Data, What-If Analysis, Goal Seek, set the check cell to 71 or 77. |
| vi | Outputs are given in MBtu/h and kW. No makes are chosen and no costs are given. |
| Colors |   |
| Blue | Typed from a source document |
| Black | Formula |
| Yellow | Assumption, judgment or trial value |
| Green | Result carried to Summary or the memo |

**Sheet: Summary**

| Determinations under ENV-014 Rev 3 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Live from the residence sheets. The memo quotes this page. |   |   |   |   |   |   |   |   |   |   |   |
| Determination by residence and condition |   |   |   |   |   |   |   |   |   |   |   |
| ID | Residence | Condition 1, heating (71°F) | Condition 1, cooling (77°F) | Condition 2, single failure (65°F) | Condition 3, 24 h outage (65°F) |   |   |   |   |   |   |
| RB-ALD | Alder | Not required | Not required | Not required | Required, existing provision not adequate |   |   |   |   |   |   |
| RB-BAS | Basswood | Not required | Not required | Not required | Required, existing provision not adequate |   |   |   |   |   |   |
| RB-CAT | Catalpa | Not required | Not required | Required, existing provision not adequate | Required, existing provision not adequate |   |   |   |   |   |   |
| RB-DOG | Dogwood | Required, existing provision not adequate | Not required | Required, existing provision not adequate | Required, existing provision not adequate |   |   |   |   |   |   |
| RB-ELM | Elmwood | Required, existing provision not adequate | Required, existing provision not adequate | Required, existing provision not adequate | Required, existing provision not adequate |   |   |   |   |   |   |
| RB-HAW | Hawthorn | Not required | Not required | Required, existing provision adequate | Required, existing provision not adequate |   |   |   |   |   |   |
| RB-JUN | Juniper | Required, existing provision not adequate | Not required | Required, existing provision not adequate | Required, existing provision not adequate |   |   |   |   |   |   |
| RB-LIN | Linden | Not required | Not required | Not required | Required, existing provision not adequate |   |   |   |   |   |   |
| Basswood, Catalpa and Hawthorn are judged with HP-2 repaired, the ERV repaired (done) and the antifreeze restored. Dogwood Condition 2 calculates a hair above 65°F, inside the error of the method, so it is treated as not met. |   |   |   |   |   |   |   |   |   |   |   |
| Space temperature, °F: today and after the work |   |   |   |   |   |   |   |   |   |   |   |
| ID | Residence | Cond. 1 heating, today (lowest) | after | Cond. 1 cooling, today (highest) | after | Cond. 2 today (lowest) | after | Cond. 3 today (lowest) | after | Full hours above 65°F in an outage, no heat |   |
| RB-ALD | Alder | 73 | 73 | 75 | 75 | 68.3522 | 68.3522 | 44.3719 | 73 | 6 |   |
| RB-BAS | Basswood | 73 | 73 | 75 | 75 | 68.0574 | 68.0574 | 43.9938 | 73 | 6 |   |
| RB-CAT | Catalpa | 73 | 73 | 75 | 75 | 61.9168 | 68.8008 | 45.881 | 73 | 6 |   |
| RB-DOG | Dogwood | 68.9738 | 73 | 75 | 75 | 65.1479 | 67.774 | 39.9634 | 70.5029 | 5 |   |
| RB-ELM | Elmwood | 69.0956 | 73 | 78.1522 | 76.2334 | 61.9456 | 65.7726 | 30.296 | 70.1556 | 3 |   |
| RB-HAW | Hawthorn | 73 | 73 | 75 | 75 | 68.9329 | 68.9329 | 43.888 | 73 | 6 |   |
| RB-JUN | Juniper | 67.3395 | 73 | 75 | 75 | 58.1217 | 67.259 | 37.8989 | 69.5756 | 4 |   |
| RB-LIN | Linden | 73 | 73 | 75 | 75 | 67.8938 | 67.8938 | 43.3881 | 73 | 5 |   |
| Output required |   |   |   |   |   |   |   |   |   |   |   |
| ID | Residence | Cond. 1 heating: least total heater output, MBtu/h | kW | To hold 73°F, MBtu/h | Cond. 1 cooling: least added, MBtu/h | kW | Cond. 2: least heater output with the units left, MBtu/h | kW | Cond. 3: steady heat needed for 24 h, MBtu/h | kW | To be provided |
| RB-ALD | Alder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 48.2201 | 14.1325 | Both heat pumps on the generator |
| RB-BAS | Basswood | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 50.7423 | 14.8717 | Both heat pumps on the generator, after HP-2 is repaired |
| RB-CAT | Catalpa | 0 | 0 | 0 | 0 | 0 | 15.9398 | 4.6717 | 37.9142 | 11.112 | Standby circulator, 24 gpm; both heat pumps on the generator |
| RB-DOG | Dogwood | 2.88 | 0.8441 | 12.8428 | 0 | 0 | 0 | 0 | 62.326 | 18.2667 | 4.8 kW (16.4 MBtu/h) heater in each heat pump, one at a time; both heat pumps on the generator |
| RB-ELM | Elmwood | 41.34 | 12.1161 | 55.5686 | 10.06 | 2.9484 | 36.2448 | 10.6227 | 114.775 | 33.6385 | West unit: 30 MBtu/h (8.8 kW) heating at -17°F, 18 MBtu/h (5.3 kW) sensible cooling at 101°F; both heat pumps and the existing heaters on the generator |
| RB-HAW | Hawthorn | 0 | 0 | 0 | 0 | 0 | 24.8508 | 7.2834 | 50.7257 | 14.8669 | Antifreeze restored; both heat pumps on the generator |
| RB-JUN | Juniper | 5.48 | 1.6061 | 15.9698 | 0 | 0 | 44.485 | 13.0378 | 70.5016 | 20.6628 | Standby circulator, 30 gpm; 4.8 kW (16.4 MBtu/h) heater in each heat pump, one at a time; both heat pumps on the generator |
| RB-LIN | Linden | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 41.1961 | 12.0739 | Dryer DR-2 off the transfer switch; both heat pumps on the generator |
| Elmwood figures in Conditions 1 and 2 are total heater output. It has 36.9 MBtu/h in all, and 12.3 MBtu/h left if HP-1's blower fails. Catalpa, Hawthorn and Juniper in Condition 2 are with both heat pumps lost. |   |   |   |   |   |   |   |   |   |   |   |
| As found in January, for comparison |   |   |   |   |   |   |   |   |   |   |   |
| ID | Residence | Cond. 1 heating, lowest | Cond. 2, lowest | Cond. 3, lowest, both units on generator |   |   |   |   |   |   |   |
| RB-CAT | Catalpa, ERV wheel stopped | 67.2783 | 58.3087 | 69.6045 |   |   |   |   |   |   |   |
| RB-BAS | Basswood, HP-2 weak | 73 | 65.4245 | 72.2378 |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = value typed from a source document. Black = formula. Yellow = my assumption or judgment; change it here and every sheet follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Residence and equipment data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Residence | Use | Residents | Conditioned area, sq ft | Heat pump model (two per house) | Flow center type | Flow per unit, gpm | Loop pump input, kW | Heater in HP-1, catalog kW | Heater in HP-2, catalog kW | HVAC voltage | Heater output at job voltage, HP-1, MBtu/h | Heater output at job voltage, HP-2, MBtu/h | Antifreeze methanol %, design | 2017 heat loss, MBtu/h per °F |
| RB-ALD | Alder | Assisted living | 10 | 7050 | KV060 | 1 | 15 | 0.52 | 0 | 0 | 240 | 0 | 0 | 21 | 1.05 |
| RB-BAS | Basswood | Skilled nursing | 10 | 7050 | KV060 | 2 | 15 | 0.62 | 4.8 | 0 | 240 | 16.3776 | 0 | 21 | 1.07 |
| RB-CAT | Catalpa | Assisted living | 8 | 6100 | KV048 | 3 | 12 | 0.48 | 0 | 0 | 240 | 0 | 0 | 21 | 0.815 |
| RB-DOG | Dogwood | Assisted living | 10 | 7400 | KV060 | 1 | 15 | 0.52 | 0 | 0 | 240 | 0 | 0 | 21 | 1.165 |
| RB-ELM | Elmwood | Memory care | 12 | 9800 | KV072 | 2 | 18 | 0.9 | 9.6 | 4.8 | 208 | 24.6028 | 12.3014 | 21 | 1.3 |
| RB-HAW | Hawthorn | Skilled nursing | 10 | 7050 | KV060 | 3 | 10.5 | 0.48 | 9.6 | 4.8 | 240 | 32.7552 | 16.3776 | 21 | 1.065 |
| RB-JUN | Juniper | Skilled nursing | 10 | 7600 | KV060 | 3 | 15 | 0.52 | 0 | 0 | 240 | 0 | 0 | 21 | 1.25 |
| RB-LIN | Linden | Assisted living | 8 | 6100 | KV048 | 2 | 12 | 0.55 | 0 | 0 | 240 | 0 | 0 | 21 | 0.815 |
| Sources: register extract 03/30/2026, M-701 Rev 4, block loads 17-042, KV-ED-17C Section 7, GN-210. Elmwood heaters sit on 208 V, so they give (208/240)² = 75 percent of catalog output; the panel meter confirms it (Model fit, row 46). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Constants, limits and assumptions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Note | Value | Unit |   |   |   |   |   |   |   |   |   |   |   |   |
| Heat carried by antifreeze, K | KV-ED-17C p.2 | 485 | Btu/h per gpm °F |   |   |   |   |   |   |   |   |   |   |   |   |
| kW to MBtu/h |   | 3.412 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition 1 lowest space temperature | ENV-014 3.1 | 71 | °F |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition 1 highest space temperature | ENV-014 3.1 | 77 | °F |   |   |   |   |   |   |   |   |   |   |   |   |
| Conditions 2 and 3 lowest space temperature | ENV-014 3.2, 3.3 | 65 | °F |   |   |   |   |   |   |   |   |   |   |   |   |
| Winter setpoint | ENV-014 4.1 | 73 | °F |   |   |   |   |   |   |   |   |   |   |   |   |
| Summer setpoint | ENV-014 4.1 | 75 | °F |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean outdoor temperature, 7 days before COLD-100 | Weather file header | 16 | °F |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean outdoor temperature, 7 days before HOT-100 | Weather file header | 76 | °F |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean sun, 7 days before COLD-100 | Mean of January trend | 0.061 | kW/m² |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean sun, 7 days before HOT-100 | Mean of July trend | 0.264 | kW/m² |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop response time, fast | Fitted to January trends; same in all eight fields | 4.3 | h |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop response time, slow | Fitted to January trends; same in all eight fields | 46 | h |   |   |   |   |   |   |   |   |   |   |   |   |
| Sun release time | Fitted to July trends; same in all eight houses | 2.2 | h |   |   |   |   |   |   |   |   |   |   |   |   |
| Catalpa extra heat loss while ERV wheel was stopped | 300 cfm x 1.08 x 0.70 recovery / 1000 (WO 26-0453) | 0.2268 | MBtu/h per °F |   |   |   |   |   |   |   |   |   |   |   |   |
| Heat-loss multiplier (sensitivity) | 1.00 = as measured. Try 1.05 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heat-storage multiplier (sensitivity) | 1.00 = as measured. Try 0.93 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Judgment band | A result within this of the limit is treated as not met; it is about the error in the method | 0.5 | °F |   |   |   |   |   |   |   |   |   |   |   |   |
| Methanol factor at 21 % (design) | KV-ED-17C Section 4, interpolated | 0.9684 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Methanol factor at 10 % (Hawthorn now) | KV-ED-17C Section 4; 25°F freeze point = 10 % | 0.985 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Generator soft-start inrush, share of locked rotor amps | GN-210 | 0.4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What is added, and what is left after the worst single failure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Residence | Worst single component | Heat pumps left, today | Heater left, today, MBtu/h | Heat pumps left, after work | Heater left, after work, MBtu/h | Added heat, after work, MBtu/h | Added sensible cooling, after work, MBtu/h | Heaters allowed on the generator, after work, MBtu/h | Why this component |   |   |   |   |   |
| RB-ALD | Alder | One heat pump, or its circulator | 1 | 0 | 1 | 0 | 0 | 0 | 0 | Each heat pump has its own circulator and half the field. Losing either side costs half. |   |   |   |   |   |
| RB-BAS | Basswood | Blower or compressor circuit of HP-1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | HP-1 is the stronger unit today, and its blower also carries the only heater. Standby circulator starts by itself. |   |   |   |   |   |
| RB-CAT | Catalpa | Circulator P-1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | One circulator serves both heat pumps. Failed 12/03/2024 (WO 24-2944). |   |   |   |   |   |
| RB-DOG | Dogwood | One heat pump, or its circulator | 1 | 0 | 1 | 16.4 | 16.4 | 0 | 0 | Each side has its own circulator and two of the four live circuits. |   |   |   |   |   |
| RB-ELM | Elmwood | Blower of HP-1 | 1 | 12.3014 | 1 | 42.3014 | 30 | 18 | 36.9042 | Takes HP-1 and the larger heater with it. Leaves HP-2 and the small heater. Standby circulator starts by itself. |   |   |   |   |   |
| RB-HAW | Hawthorn | Circulator P-1 | 0 | 49.1328 | 0 | 49.1328 | 0 | 0 | 0 | One circulator serves both heat pumps. The heaters and blowers still run. |   |   |   |   |   |
| RB-JUN | Juniper | Circulator P-1 | 0 | 0 | 1 | 16.4 | 16.4 | 0 | 0 | One circulator serves both heat pumps. No heater in the house. |   |   |   |   |   |
| RB-LIN | Linden | One heat pump | 1 | 0 | 1 | 0 | 0 | 0 | 0 | Standby circulator starts by itself (proved 02/18/2025, WO 25-0512). |   |   |   |   |   |
| After work: Catalpa and Juniper have a standby circulator, so the worst failure becomes one heat pump. Dogwood and Juniper heat is fitted so that one 4.8 kW heater stays usable whichever heat pump is lost. Elmwood gets one separate heating and cooling unit for the west addition. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Catalog**

| Catalog data used (KV-ED-17C) and capacity at each residence's flow |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| MBtu/h and kW, full load, before the antifreeze correction. Typed from the bulletin; the lower blocks interpolate for flow. |   |   |   |   |   |   |   |   |   |   |
| Heating capacity, full load, 70°F entering air |   |   |   |   |   |   |   |   |   |   |
| Model | Flow, gpm | 20 | 25 | 30 | 35 | 40 | 50 | 60 |   |   |
| KV048 | 7.2 | 28 | 30.6 | 33.3 | 36.1 | 38.9 | 44.8 | 50.8 |   |   |
| KV048 | 9.6 | 28.7 | 31.4 | 34.1 | 37 | 39.9 | 45.9 | 52.1 |   |   |
| KV048 | 12 | 29.3 | 32 | 34.8 | 37.7 | 40.6 | 46.8 | 53.1 |   |   |
| KV060 | 9 | 35 | 38.3 | 41.6 | 45.1 | 48.6 | 56 | 63.5 |   |   |
| KV060 | 12 | 35.9 | 39.2 | 42.7 | 46.2 | 49.8 | 57.4 | 65.1 |   |   |
| KV060 | 15 | 36.6 | 40 | 43.5 | 47.1 | 50.8 | 58.5 | 66.4 |   |   |
| KV072 | 10.8 | 40.8 | 44.6 | 48.5 | 52.5 | 56.6 | 65.2 | 74 |   |   |
| KV072 | 14.4 | 41.8 | 45.7 | 49.7 | 53.8 | 58.1 | 66.9 | 75.9 |   |   |
| KV072 | 18 | 42.6 | 46.6 | 50.7 | 54.9 | 59.2 | 68.2 | 77.4 |   |   |
| Heating input, full load, kW (loop pump not included) |   |   |   |   |   |   |   |   |   |   |
| Model |   | 20 | 25 | 30 | 35 | 40 | 50 | 60 |   |   |
| KV048 |   | 2.69 | 2.75 | 2.81 | 2.87 | 2.94 | 3.08 | 3.22 |   |   |
| KV060 |   | 3.34 | 3.41 | 3.49 | 3.57 | 3.65 | 3.82 | 4 |   |   |
| KV072 |   | 3.94 | 4.02 | 4.12 | 4.21 | 4.31 | 4.51 | 4.72 |   |   |
| Cooling, full load, 75°F DB / 63°F WB, rated flow: total (TC), sensible (SC), kW |   |   |   |   |   |   |   |   |   |   |
| Model | Item | 60 | 70 | 80 | 85 | 90 | 95 | 100 | 105 | 110 |
| KV048 | TC | 51.8 | 49.9 | 47.7 | 46.4 | 45 | 43.4 | 41.8 | 40 | 38.1 |
| KV048 | SC | 36.5 | 35.9 | 35.1 | 34.6 | 34.1 | 33.4 | 32.7 | 31.9 | 31 |
| KV048 | kW | 2.21 | 2.46 | 2.75 | 2.92 | 3.11 | 3.31 | 3.53 | 3.76 | 4.01 |
| KV060 | TC | 64.8 | 62.4 | 59.6 | 58 | 56.2 | 54.3 | 52.2 | 50 | 47.6 |
| KV060 | SC | 45.6 | 44.9 | 43.9 | 43.3 | 42.6 | 41.8 | 40.9 | 39.9 | 38.8 |
| KV060 | kW | 2.75 | 3.05 | 3.42 | 3.63 | 3.86 | 4.11 | 4.38 | 4.67 | 4.98 |
| KV072 | TC | 75.5 | 72.7 | 69.4 | 67.6 | 65.5 | 63.3 | 60.8 | 58.2 | 55.5 |
| KV072 | SC | 53.1 | 52.3 | 51.1 | 50.4 | 49.6 | 48.7 | 47.6 | 46.5 | 45.2 |
| KV072 | kW | 3.24 | 3.6 | 4.04 | 4.28 | 4.55 | 4.85 | 5.17 | 5.51 | 5.88 |
| Heating capacity at each residence's flow, one unit, MBtu/h |   |   |   |   |   |   |   |   |   |   |
| ID | Flow, gpm | 20 | 25 | 30 | 35 | 40 | 50 | 60 |   |   |
| RB-ALD | 15 | 36.6 | 40 | 43.5 | 47.1 | 50.8 | 58.5 | 66.4 |   |   |
| RB-BAS | 15 | 36.6 | 40 | 43.5 | 47.1 | 50.8 | 58.5 | 66.4 |   |   |
| RB-CAT | 12 | 29.3 | 32 | 34.8 | 37.7 | 40.6 | 46.8 | 53.1 |   |   |
| RB-DOG | 15 | 36.6 | 40 | 43.5 | 47.1 | 50.8 | 58.5 | 66.4 |   |   |
| RB-ELM | 18 | 42.6 | 46.6 | 50.7 | 54.9 | 59.2 | 68.2 | 77.4 |   |   |
| RB-HAW | 10.5 | 35.45 | 38.75 | 42.15 | 45.65 | 49.2 | 56.7 | 64.3 |   |   |
| RB-JUN | 15 | 36.6 | 40 | 43.5 | 47.1 | 50.8 | 58.5 | 66.4 |   |   |
| RB-LIN | 12 | 29.3 | 32 | 34.8 | 37.7 | 40.6 | 46.8 | 53.1 |   |   |
| Flow correction in cooling (below rated flow, Section 3; 0.984 on SC and 0.969 on TC at 60 percent flow) |   |   |   |   |   |   |   |   |   |   |
| ID | Flow share | SC factor | TC factor |   |   |   |   |   |   |   |
| RB-ALD | 1 | 1 | 1 |   |   |   |   |   |   |   |
| RB-BAS | 1 | 1 | 1 |   |   |   |   |   |   |   |
| RB-CAT | 1 | 1 | 1 |   |   |   |   |   |   |   |
| RB-DOG | 1 | 1 | 1 |   |   |   |   |   |   |   |
| RB-ELM | 1 | 1 | 1 |   |   |   |   |   |   |   |
| RB-HAW | 0.7 | 0.988 | 0.9768 |   |   |   |   |   |   |   |
| RB-JUN | 1 | 1 | 1 |   |   |   |   |   |   |   |
| RB-LIN | 1 | 1 | 1 |   |   |   |   |   |   |   |
| Antifreeze factor on cooling, methanol 20 percent: 0.995 (Section 4). Applied on each residence sheet. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Weather**

| Planning events COLD-100 and HOT-100, as issued (no margin added) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Planning\_Weather\_Events\_2026.csv, rev 3, 2026-02-27 |   |   |   |   |   |   |   |   |   |   |   |   |
| Event hour | Day | Hour of day | COLD-100 outdoor, °F | COLD-100 sun, W/m² | Mean of 8 h from here, °F | Event hour | Day | Hour of day | HOT-100 outdoor, °F | HOT-100 sun, W/m² | Coldest eight hours start at event hour |   |
| 1 | 1 | 0 | 15.3 | 0 | 11.7 | 1 | 1 | 0 | 75.3 | 0 | 75 |   |
| 2 | 1 | 1 | 14.3 | 0 | 10.9375 | 2 | 1 | 1 | 74.6 | 0 |   |   |
| 3 | 1 | 2 | 13.2 | 0 | 10.25 | 3 | 1 | 2 | 74 | 0 | Mean of those eight hours, °F |   |
| 4 | 1 | 3 | 11.8 | 0 | 9.7875 | 4 | 1 | 3 | 73.6 | 0 | -16.0875 |   |
| 5 | 1 | 4 | 10.7 | 0 | 9.5125 | 5 | 1 | 4 | 73.7 | 0 |   |   |
| 6 | 1 | 5 | 9.8 | 0 | 9.4125 | 6 | 1 | 5 | 73.1 | 0 | Lowest / mean outdoor, COLD-100, °F |   |
| 7 | 1 | 6 | 9.4 | 0 | 9.4375 | 7 | 1 | 6 | 73 | 44 | -17.4 | -5.11 |
| 8 | 1 | 7 | 9.1 | 0 | 9.5125 | 8 | 1 | 7 | 73.8 | 193 |   |   |
| 9 | 1 | 8 | 9.2 | 23 | 9.625 | 9 | 1 | 8 | 75.9 | 356 | Highest / mean outdoor, HOT-100, °F |   |
| 10 | 1 | 9 | 8.8 | 72 | 9.6875 | 10 | 1 | 9 | 78.7 | 513 | 100.8 | 86.6492 |
| 11 | 1 | 10 | 9.5 | 119 | 9.6875 | 11 | 1 | 10 | 81.6 | 651 |   |   |
| 12 | 1 | 11 | 9.6 | 154 | 9.45 | 12 | 1 | 11 | 84.6 | 758 |   |   |
| 13 | 1 | 12 | 9.9 | 171 | 9.05 | 13 | 1 | 12 | 87 | 828 |   |   |
| 14 | 1 | 13 | 10 | 168 | 8.4 | 14 | 1 | 13 | 89.7 | 855 |   |   |
| 15 | 1 | 14 | 10 | 145 | 7.5125 | 15 | 1 | 14 | 91.4 | 837 |   |   |
| 16 | 1 | 15 | 10 | 106 | 6.475 | 16 | 1 | 15 | 93.1 | 775 |   |   |
| 17 | 1 | 16 | 9.7 | 57 | 5.2625 | 17 | 1 | 16 | 93.3 | 675 |   |   |
| 18 | 1 | 17 | 8.8 | 10 | 3.9 | 18 | 1 | 17 | 92.6 | 543 |   |   |
| 19 | 1 | 18 | 7.6 | 0 | 2.4875 | 19 | 1 | 18 | 91 | 388 |   |   |
| 20 | 1 | 19 | 6.4 | 0 | 1.0625 | 20 | 1 | 19 | 89.3 | 225 |   |   |
| 21 | 1 | 20 | 4.7 | 0 | -0.4 | 21 | 1 | 20 | 87.4 | 71 |   |   |
| 22 | 1 | 21 | 2.9 | 0 | -1.825 | 22 | 1 | 21 | 85.2 | 0 |   |   |
| 23 | 1 | 22 | 1.7 | 0 | -3.1125 | 23 | 1 | 22 | 83.1 | 0 |   |   |
| 24 | 1 | 23 | 0.3 | 0 | -4.3 | 24 | 1 | 23 | 81.5 | 0 |   |   |
| 25 | 2 | 0 | -1.2 | 0 | -5.35 | 25 | 2 | 0 | 80.3 | 0 |   |   |
| 26 | 2 | 1 | -2.5 | 0 | -6.2125 | 26 | 2 | 1 | 79.1 | 0 |   |   |
| 27 | 2 | 2 | -3.8 | 0 | -6.8375 | 27 | 2 | 2 | 78 | 0 |   |   |
| 28 | 2 | 3 | -5.3 | 0 | -7.2125 | 28 | 2 | 3 | 76.9 | 0 |   |   |
| 29 | 2 | 4 | -6.7 | 0 | -7.3375 | 29 | 2 | 4 | 76.5 | 0 |   |   |
| 30 | 2 | 5 | -7.4 | 0 | -7.2 | 30 | 2 | 5 | 75.7 | 0 |   |   |
| 31 | 2 | 6 | -7.8 | 0 | -6.9 | 31 | 2 | 6 | 76.1 | 46 |   |   |
| 32 | 2 | 7 | -8.1 | 0 | -6.5375 | 32 | 2 | 7 | 77.1 | 203 |   |   |
| 33 | 2 | 8 | -8.1 | 47 | -6.1625 | 33 | 2 | 8 | 79 | 375 |   |   |
| 34 | 2 | 9 | -7.5 | 145 | -5.8125 | 34 | 2 | 9 | 81.4 | 540 |   |   |
| 35 | 2 | 10 | -6.8 | 238 | -5.6 | 35 | 2 | 10 | 84.6 | 685 |   |   |
| 36 | 2 | 11 | -6.3 | 307 | -5.525 | 36 | 2 | 11 | 87.8 | 798 |   |   |
| 37 | 2 | 12 | -5.6 | 341 | -5.675 | 37 | 2 | 12 | 91 | 872 |   |   |
| 38 | 2 | 13 | -5 | 335 | -6.0375 | 38 | 2 | 13 | 93.5 | 900 |   |   |
| 39 | 2 | 14 | -4.9 | 289 | -6.6 | 39 | 2 | 14 | 95.6 | 881 |   |   |
| 40 | 2 | 15 | -5.1 | 212 | -7.3125 | 40 | 2 | 15 | 97.2 | 816 |   |   |
| 41 | 2 | 16 | -5.3 | 115 | -8.05 | 41 | 2 | 16 | 97.2 | 710 |   |   |
| 42 | 2 | 17 | -5.8 | 20 | -8.8125 | 42 | 2 | 17 | 96.1 | 571 |   |   |
| 43 | 2 | 18 | -6.2 | 0 | -9.6125 | 43 | 2 | 18 | 94.8 | 409 |   |   |
| 44 | 2 | 19 | -7.5 | 0 | -10.4 | 44 | 2 | 19 | 92.8 | 237 |   |   |
| 45 | 2 | 20 | -8.5 | 0 | -11.1 | 45 | 2 | 20 | 90.7 | 74 |   |   |
| 46 | 2 | 21 | -9.5 | 0 | -11.75 | 46 | 2 | 21 | 88.6 | 0 |   |   |
| 47 | 2 | 22 | -10.6 | 0 | -12.3375 | 47 | 2 | 22 | 86.4 | 0 |   |   |
| 48 | 2 | 23 | -11 | 0 | -12.8125 | 48 | 2 | 23 | 84.2 | 0 |   |   |
| 49 | 3 | 0 | -11.4 | 0 | -13.325 | 49 | 3 | 0 | 83.1 | 0 |   |   |
| 50 | 3 | 1 | -12.2 | 0 | -13.7125 | 50 | 3 | 1 | 82.2 | 0 |   |   |
| 51 | 3 | 2 | -12.5 | 0 | -13.85 | 51 | 3 | 2 | 81.1 | 0 |   |   |
| 52 | 3 | 3 | -13.1 | 0 | -13.825 | 52 | 3 | 3 | 80.2 | 0 |   |   |
| 53 | 3 | 4 | -13.7 | 0 | -13.4875 | 53 | 3 | 4 | 79.7 | 0 |   |   |
| 54 | 3 | 5 | -14.2 | 0 | -12.875 | 54 | 3 | 5 | 79.1 | 0 |   |   |
| 55 | 3 | 6 | -14.4 | 0 | -12.0125 | 55 | 3 | 6 | 79.5 | 46 |   |   |
| 56 | 3 | 7 | -15.1 | 0 | -11.0375 | 56 | 3 | 7 | 80.9 | 203 |   |   |
| 57 | 3 | 8 | -14.5 | 58 | -9.975 | 57 | 3 | 8 | 83.1 | 375 |   |   |

… (63 more rows in the original file)

**Sheet: Model fit**

| What the buildings' own records say: heat loss, gains, storage, loop and unit output |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a least-squares fit (LINEST) to that residence's block on the BAS sheets. No 2017 figure is used in the examination. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Winter, January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Residence | Heat loss, MBtu/h per °F | Base gain, MBtu/h | Extra gain 07:00 to 21:00 | Sun gain, MBtu/h per kW/m² | Scatter of fit, MBtu/h | Heat storage, MBtu per °F | Hours used for storage | Loop rest temp., °F | Loop drop, fast, °F per MBtu/h | Loop drop, slow, °F per MBtu/h | Scatter of loop fit, °F | HP-1 output / table | HP-2 output / table | 2017 heat loss, MBtu/h per °F |
| RB-ALD | Alder | 0.858 | 4.3973 | 2.2172 | 5.6825 | 2.1934 | 45.4549 | 5 | 47.5233 | 0.1228 | 0.1983 | 0.1884 | 0.95 | 0.9582 | 1.05 |
| RB-BAS | Basswood | 0.9272 | 6.9633 | 2.0347 | 9.0812 | 2.2241 | 46.4181 | 7 | 47.1769 | 0.1244 | 0.1864 | 0.1765 | 0.9477 | 0.5744 | 1.07 |
| RB-CAT | Catalpa | 0.9364 | 4.9505 | 2.3703 | 4.1133 | 2.266 | 38.8074 | 13 | 47.0328 | 0.1596 | 0.225 | 0.1897 | 0.9498 | 0.9553 | 0.815 |
| RB-DOG | Dogwood | 1.0858 | 8.9292 | 1.7468 | 5.3329 | 2.256 | 46.0234 | 11 | 51.574 | 0.2189 | 0.3054 | 0.2388 | 0.9467 | 0.9531 | 1.165 |
| RB-ELM | Elmwood | 1.7803 | 9.7127 | 1.739 | 3.712 | 6.9808 | 56.1797 | 13 | 47.3845 | 0.1058 | 0.1638 | 0.1892 | 0.9461 | 0.9494 | 1.3 |
| RB-HAW | Hawthorn | 0.9327 | 8.012 | 2.0411 | 4.2247 | 1.9304 | 46.0276 | 4 | 45.3928 | 0.1529 | 0.2192 | 0.1735 | 0.9647 | 0.9703 | 1.065 |
| RB-JUN | Juniper | 1.1796 | 8.0365 | 2.1208 | 1.5438 | 2.6296 | 47.4555 | 12 | 47.3816 | 0.1325 | 0.1834 | 0.1877 | 0.9497 | 0.9535 | 1.25 |
| RB-LIN | Linden | 0.7815 | 8.712 | 1.714 | 5.5861 | 1.7872 | 35.9423 | 6 | 47.4793 | 0.159 | 0.2376 | 0.173 | 0.9487 | 0.9583 | 0.815 |
| Reading it: Basswood HP-2 gives about 0.57 of table while every other unit gives about 0.95, which is right for 21 percent methanol and 73°F return air. Catalpa loses far more than Linden, its twin, because its ERV wheel was stopped. Elmwood loses far more than 2017 because of the 2021 west … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Storage: heat lost or gained divided by the rate of temperature change, 24 January, in full outage hours and full-load recovery hours. It already holds whatever the stopped ERV did in the outage, so no separate credit is taken for that. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Values used in the examination (winter) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Residence | Heat loss, MBtu/h per °F | Base gain | Day gain | Sun gain | Heat storage, MBtu per °F | HP-1 output / table | HP-2 output / table | Correction made |   |   |   |   |   |   |
| RB-ALD | Alder | 0.858 | 4.3973 | 2.2172 | 5.6825 | 45.4549 | 0.9541 | 0.9541 | None |   |   |   |   |   |   |
| RB-BAS | Basswood | 0.9272 | 6.9633 | 2.0347 | 9.0812 | 46.4181 | 0.9477 | 0.9477 | HP-2 taken as repaired, equal to HP-1. As-found case on its own sheet. |   |   |   |   |   |   |
| RB-CAT | Catalpa | 0.7096 | 4.9505 | 2.3703 | 4.1133 | 38.8074 | 0.9526 | 0.9526 | Less the ERV loss now repaired (WO 26-0453). Confirm from the trend since 02/12/2026. |   |   |   |   |   |   |
| RB-DOG | Dogwood | 1.0858 | 8.9292 | 1.7468 | 5.3329 | 46.0234 | 0.9499 | 0.9499 | None |   |   |   |   |   |   |
| RB-ELM | Elmwood | 1.7803 | 9.7127 | 1.739 | 3.712 | 56.1797 | 0.9478 | 0.9478 | None |   |   |   |   |   |   |
| RB-HAW | Hawthorn | 0.9327 | 8.012 | 2.0411 | 4.2247 | 46.0276 | 0.9512 | 0.9512 | Loop taken as restored to 21 % methanol. |   |   |   |   |   |   |
| RB-JUN | Juniper | 1.1796 | 8.0365 | 2.1208 | 1.5438 | 47.4555 | 0.9516 | 0.9516 | None |   |   |   |   |   |   |
| RB-LIN | Linden | 0.7815 | 8.712 | 1.714 | 5.5861 | 35.9423 | 0.9535 | 0.9535 | None |   |   |   |   |   |   |
| Summer, July 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Residence | Heat gain, MBtu/h per °F | Base gain, MBtu/h | Extra gain 07:00 to 21:00 | Sun gain, MBtu/h per kW/m² | Scatter of fit, MBtu/h | Loop rest temp., °F | Loop rise, fast, °F per MBtu/h | Loop rise, slow, °F per MBtu/h | Scatter of loop fit, °F | Highest space temp. recorded, °F | Highest EWT recorded, °F |   |   |   |
| RB-ALD | Alder | 0.8299 | 8.418 | 4.6715 | 21.7132 | 1.7563 | 60.8059 | 0.1325 | 0.1854 | 0.1559 | 75.2 | 76.1 |   |   |   |
| RB-BAS | Basswood | 0.8162 | 7.3582 | 2.6321 | 30.0081 | 1.975 | 60.5587 | 0.1316 | 0.1954 | 0.1647 | 75.2 | 76.9 |   |   |   |
| RB-CAT | Catalpa | 0.7214 | 7.3159 | 3.2765 | 21.6573 | 1.8525 | 60.8686 | 0.1622 | 0.2327 | 0.1584 | 75.2 | 77.5 |   |   |   |
| RB-DOG | Dogwood | 0.9864 | 8.3482 | 1.4438 | 30.6347 | 1.7775 | 58.2268 | 0.2192 | 0.3081 | 0.1946 | 75.2 | 86.6 |   |   |   |
| RB-ELM | Elmwood | 1.5246 | 8.2437 | 2.9742 | 106.87 | 3.5521 | 62.2259 | 0.1095 | 0.1657 | 0.2323 | 76.4 | 92.6 |   |   |   |
| RB-HAW | Hawthorn | 0.8158 | 8.2053 | 4.1035 | 27.0154 | 1.4339 | 60.5547 | 0.1494 | 0.2087 | 0.1795 | 75.2 | 78.7 |   |   |   |
| RB-JUN | Juniper | 1.0919 | 8.9046 | 2.6858 | 23.4234 | 1.7962 | 60.6225 | 0.1295 | 0.1926 | 0.1829 | 75.2 | 76.9 |   |   |   |
| RB-LIN | Linden | 0.689 | 7.3127 | 2.2855 | 23.7511 | 1.6354 | 60.7313 | 0.1623 | 0.2332 | 0.1619 | 75.2 | 77.4 |   |   |   |
| Elmwood heaters at 208 V, checked on the panel meter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel kW, both units and both heaters full on, less panel kW with heaters off |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measured heater input, kW |   |   |   |   |   |   | 10.8177 |   |   |   |   |   |   |   |   |
| Catalog 14.4 kW at 240 V, corrected to 208 V |   |   |   |   |   |   | 10.816 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Alder**

| Alder (RB-ALD): hour-by-hour examination |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each hour: new space temperature = old + (heat pump + heater - loss) / storage. Heat pumps run first, heaters make up the rest, both stop at setpoint. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building and equipment values |   |   |   | Loop before the cold event (7 days at 16°F) |   |   |   |   | Results |   |   |   |   |   |   |
| Heat loss, MBtu/h per °F |   | 0.858 |   | Step | EWT, °F | Table position | Loop heat, MBtu/h |   | Result |   |   |   |   | Value | Unit |
| Base gain, MBtu/h |   | 4.3973 |   | 1 | 32 | 3.4 | 30.8523 |   | Cond. 1 heating, lowest space temp., heat pumps alone |   |   |   |   | 73 | °F |
| Extra day gain, MBtu/h |   | 2.2172 |   | 2 | 37.619 | 4.5238 | 31.5752 |   | Cond. 1 heating, lowest, with heaters in place today |   |   |   |   | 73 | °F |
| Sun gain, MBtu/h per kW/m² |   | 5.6825 |   | 3 | 37.3869 | 4.4774 | 31.5472 |   | Cond. 1 heating, lowest, after the work |   |   |   |   | 73 | °F |
| Heat storage, MBtu per °F |   | 45.4549 |   | 4 | 37.3959 | 4.4792 | 31.5483 |   | Least heater output to hold 71°F (trial input, block D) |   |   |   |   | 0 | MBtu/h |
| Loop rest temperature, °F |   | 47.5233 |   | 5 | 37.3955 | 4.4791 | 31.5482 |   | check: lowest space temp. with that output |   |   |   |   | 73 | °F |
| Loop drop, fast, °F per MBtu/h |   | 0.1228 |   | 6 | 37.3955 | 4.4791 | 31.5483 |   | Heater output to hold 73°F throughout |   |   |   |   | 0 | MBtu/h |
| Loop drop, slow, °F per MBtu/h |   | 0.1983 |   |   |   |   |   |   | Highest heat loss in COLD-100 at 73°F |   |   |   |   | 72.9024 | MBtu/h |
| HP-1 output / table |   | 0.9541 |   |   |   |   |   |   | Lowest output of both heat pumps in COLD-100 |   |   |   |   | 86.3767 | MBtu/h |
| HP-2 output / table |   | 0.9541 |   | Loop before the hot event (7 days at 76°F) |   |   |   |   | Lowest loop EWT in COLD-100 |   |   |   |   | 32.4537 | °F |
| Heaters in place, MBtu/h |   | 0 |   | Step | EWT, °F | Table position | Heat to loop, MBtu/h |   | Water leaving the units at that point, about |   |   |   |   | 29.0819 | °F |
| Heat added by the work, MBtu/h |   | 0 |   | 1 | 72 | 2.2 | 28.7375 |   | Cond. 1 cooling, highest space temp., today |   |   |   |   | 75 | °F |
| Separate half field per unit (Type 1)? 1 = yes |   | 1 |   | 2 | 69.9404 | 1.994 | 28.7308 |   | Cond. 1 cooling, highest, after the work |   |   |   |   | 75 | °F |
| Cooling: heat gain, MBtu/h per °F |   | 0.8299 |   | 3 | 69.9383 | 1.9938 | 28.7308 |   | Least added cooling to hold 77°F (trial input) |   |   |   |   | 0 | MBtu/h |
| Cooling: base gain |   | 8.418 |   | 4 | 69.9383 | 1.9938 | 28.7308 |   | check: highest space temp. with that cooling |   |   |   |   | 75 | °F |
| Cooling: extra day gain |   | 4.6715 |   | 5 | 69.9383 | 1.9938 | 28.7308 |   | Highest sensible gain in HOT-100 |   |   |   |   | 52.0935 | MBtu/h |
| Cooling: sun gain |   | 21.7132 |   | 6 | 69.9383 | 1.9938 | 28.7308 |   | Sensible cooling available, lowest |   |   |   |   | 87.5737 | MBtu/h |
| Cooling: loop rest temp., °F |   | 60.8059 |   |   |   |   |   |   | Highest loop EWT in HOT-100 |   |   |   |   | 78.931 | °F |
| Cooling: loop rise, fast |   | 0.1325 |   |   |   |   |   |   | Cond. 2, lowest in 8 h, no heater |   |   |   |   | 68.3522 | °F |
| Cooling: loop rise, slow |   | 0.1854 |   |   |   |   |   |   | Cond. 2, lowest, with the heater left today |   |   |   |   | 68.3522 | °F |
| Cooling added by the work, MBtu/h |   | 0 |   |   |   |   |   |   | Cond. 2, lowest, after the work |   |   |   |   | 68.3522 | °F |
|   |   |   |   |   |   |   |   |   | Heater output needed over the 8 h to hold 65°F |   |   |   |   | 0 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest in 24 h, as wired today |   |   |   |   | 44.3719 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, one heat pump |   |   |   |   | 62.5004 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, both heat pumps, no heaters |   |   |   |   | 73 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, 9.6 kW heater alone |   |   |   |   | 58.3843 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, after the work |   |   |   |   | 73 | °F |
|   |   |   |   |   |   |   |   |   | Steady heat needed over the 24 h to hold 65°F |   |   |   |   | 48.2201 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Full hours above 65°F with no heat |   |   |   |   | 6 | h |
| CONDITION 1, HEATING: COLD-100, all equipment in service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | A. Heat pumps alone |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | HP-1, HP-2 running |   | 1 | 1 | Heaters, MBtu/h |   | 0 |   |   |
| Event hour | Hour of day | Outdoor, °F | Sun, kW/m² | Sun released | Gains, MBtu/h |   | Loop EWT, °F | Table position | Heat pump output available | Heat loss, net | Heat pump heat | Heater heat | Space at end of hour, °F | Heat from loop | Loop fast state |
|   |   |   |   |   |   |   | Start |   |   |   |   |   | 73 |   | 31.5483 |
| 1 | 0 | 15.3 | 0 | 0 | 4.3973 |   | 37.3955 | 4.4791 | 93.2576 | 45.1071 | 45.1071 | 0 | 73 | 33.1972 | 31.8904 |
| 2 | 1 | 14.3 | 0 | 0 | 4.3973 |   | 37.3465 | 4.4693 | 93.1884 | 45.965 | 45.965 | 0 | 73 | 33.8223 | 32.2913 |
| 3 | 2 | 13.2 | 0 | 0 | 4.3973 |   | 37.2877 | 4.4575 | 93.1054 | 46.9088 | 46.9088 | 0 | 73 | 34.5089 | 32.7514 |
| 4 | 3 | 11.8 | 0 | 0 | 4.3973 |   | 37.219 | 4.4438 | 93.0083 | 48.1099 | 48.1099 | 0 | 73 | 35.3832 | 33.2975 |
| 5 | 4 | 10.7 | 0 | 0 | 4.3973 |   | 37.1362 | 4.4272 | 92.8914 | 49.0537 | 49.0537 | 0 | 73 | 36.0657 | 33.8719 |
| 6 | 5 | 9.8 | 0 | 0 | 4.3973 |   | 37.0474 | 4.4095 | 92.766 | 49.8259 | 49.8259 | 0 | 73 | 36.6208 | 34.4423 |
| 7 | 6 | 9.4 | 0 | 0 | 4.3973 |   | 36.9571 | 4.3914 | 92.6385 | 50.169 | 50.169 | 0 | 73 | 36.8601 | 34.944 |
| 8 | 7 | 9.1 | 0 | 0 | 6.6145 |   | 36.8746 | 4.3749 | 92.5221 | 48.2092 | 48.2092 | 0 | 73 | 35.4088 | 35.0404 |
| 9 | 8 | 9.2 | 0.023 | 0.0084 | 6.6623 |   | 36.8486 | 4.3697 | 92.4853 | 48.0757 | 48.0757 | 0 | 73 | 35.3071 | 35.0957 |
| 10 | 9 | 8.8 | 0.072 | 0.0316 | 6.7943 |   | 36.8283 | 4.3657 | 92.4567 | 48.2868 | 48.2868 | 0 | 73 | 35.4593 | 35.1712 |
| 11 | 10 | 9.5 | 0.119 | 0.0635 | 6.9756 |   | 36.8052 | 4.361 | 92.424 | 47.5049 | 47.5049 | 0 | 73 | 34.882 | 35.1112 |
| 12 | 11 | 9.6 | 0.154 | 0.0966 | 7.1634 |   | 36.8015 | 4.3603 | 92.4188 | 47.2314 | 47.2314 | 0 | 73 | 34.6806 | 35.0218 |
| 13 | 12 | 9.9 | 0.171 | 0.1238 | 7.3178 |   | 36.8025 | 4.3605 | 92.4202 | 46.8195 | 46.8195 | 0 | 73 | 34.3783 | 34.8883 |
| 14 | 13 | 10 | 0.168 | 0.1399 | 7.4096 |   | 36.8104 | 4.3621 | 92.4313 | 46.6419 | 46.6419 | 0 | 73 | 34.249 | 34.7557 |
| 15 | 14 | 10 | 0.145 | 0.1418 | 7.4202 |   | 36.8189 | 4.3638 | 92.4434 | 46.6314 | 46.6314 | 0 | 73 | 34.2424 | 34.6492 |
| 16 | 15 | 10 | 0.106 | 0.1287 | 7.3459 |   | 36.8244 | 4.3649 | 92.4512 | 46.7056 | 46.7056 | 0 | 73 | 34.2977 | 34.5762 |
| 17 | 16 | 9.7 | 0.057 | 0.1025 | 7.1971 |   | 36.8258 | 4.3652 | 92.4531 | 47.1119 | 47.1119 | 0 | 73 | 34.5962 | 34.5804 |
| 18 | 17 | 8.8 | 0.01 | 0.0687 | 7.005 |   | 36.8165 | 4.3633 | 92.44 | 48.0761 | 48.0761 | 0 | 73 | 35.3029 | 34.7303 |
| 19 | 18 | 7.6 | 0 | 0.0436 | 6.8624 |   | 36.7865 | 4.3573 | 92.3977 | 49.2483 | 49.2483 | 0 | 73 | 36.1594 | 35.0268 |
| 20 | 19 | 6.4 | 0 | 0.0277 | 6.7719 |   | 36.7352 | 4.347 | 92.3252 | 50.3684 | 50.3684 | 0 | 73 | 36.9744 | 35.431 |
| 21 | 20 | 4.7 | 0 | 0.0176 | 6.7144 |   | 36.6674 | 4.3335 | 92.2295 | 51.8844 | 51.8844 | 0 | 73 | 38.0771 | 35.98 |
| 22 | 21 | 2.9 | 0 | 0.0112 | 4.4607 |   | 36.5776 | 4.3155 | 92.1027 | 55.6824 | 55.6824 | 0 | 73 | 40.8499 | 36.9905 |
| 23 | 22 | 1.7 | 0 | 0.0071 | 4.4375 |   | 36.4198 | 4.284 | 91.8798 | 56.7351 | 56.7351 | 0 | 73 | 41.5962 | 37.9462 |

… (281 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: Basswood**

| Basswood (RB-BAS): hour-by-hour examination |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each hour: new space temperature = old + (heat pump + heater - loss) / storage. Heat pumps run first, heaters make up the rest, both stop at setpoint. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building and equipment values |   |   |   | Loop before the cold event (7 days at 16°F) |   |   |   |   | Results |   |   |   |   |   |   |
| Heat loss, MBtu/h per °F |   | 0.9272 |   | Step | EWT, °F | Table position | Loop heat, MBtu/h |   | Result |   |   |   |   | Value | Unit |
| Base gain, MBtu/h |   | 6.9633 |   | 1 | 32 | 3.4 | 31.6909 |   | Cond. 1 heating, lowest space temp., heat pumps alone |   |   |   |   | 73 | °F |
| Extra day gain, MBtu/h |   | 2.0347 |   | 2 | 37.325 | 4.465 | 32.4036 |   | Cond. 1 heating, lowest, with heaters in place today |   |   |   |   | 73 | °F |
| Sun gain, MBtu/h per kW/m² |   | 9.0812 |   | 3 | 37.1035 | 4.4207 | 32.3756 |   | Cond. 1 heating, lowest, after the work |   |   |   |   | 73 | °F |
| Heat storage, MBtu per °F |   | 46.4181 |   | 4 | 37.1122 | 4.4224 | 32.3767 |   | Least heater output to hold 71°F (trial input, block D) |   |   |   |   | 0 | MBtu/h |
| Loop rest temperature, °F |   | 47.1769 |   | 5 | 37.1118 | 4.4224 | 32.3767 |   | check: lowest space temp. with that output |   |   |   |   | 73 | °F |
| Loop drop, fast, °F per MBtu/h |   | 0.1244 |   | 6 | 37.1118 | 4.4224 | 32.3767 |   | Heater output to hold 73°F throughout |   |   |   |   | 0 | MBtu/h |
| Loop drop, slow, °F per MBtu/h |   | 0.1864 |   |   |   |   |   |   | Highest heat loss in COLD-100 at 73°F |   |   |   |   | 76.5748 | MBtu/h |
| HP-1 output / table |   | 0.9477 |   |   |   |   |   |   | Lowest output of both heat pumps in COLD-100 |   |   |   |   | 85.1122 | MBtu/h |
| HP-2 output / table |   | 0.9477 |   | Loop before the hot event (7 days at 76°F) |   |   |   |   | Lowest loop EWT in COLD-100 |   |   |   |   | 31.9498 | °F |
| Heaters in place, MBtu/h |   | 16.3776 |   | Step | EWT, °F | Table position | Heat to loop, MBtu/h |   | Water leaving the units at that point, about |   |   |   |   | 28.4461 | °F |
| Heat added by the work, MBtu/h |   | 0 |   | 1 | 72 | 2.2 | 28.6185 |   | Cond. 1 cooling, highest space temp., today |   |   |   |   | 75 | °F |
| Separate half field per unit (Type 1)? 1 = yes |   | 0 |   | 2 | 69.9175 | 1.9918 | 28.612 |   | Cond. 1 cooling, highest, after the work |   |   |   |   | 75 | °F |
| Cooling: heat gain, MBtu/h per °F |   | 0.8162 |   | 3 | 69.9154 | 1.9915 | 28.612 |   | Least added cooling to hold 77°F (trial input) |   |   |   |   | 0 | MBtu/h |
| Cooling: base gain |   | 7.3582 |   | 4 | 69.9154 | 1.9915 | 28.612 |   | check: highest space temp. with that cooling |   |   |   |   | 75 | °F |
| Cooling: extra day gain |   | 2.6321 |   | 5 | 69.9154 | 1.9915 | 28.612 |   | Highest sensible gain in HOT-100 |   |   |   |   | 55.3606 | MBtu/h |
| Cooling: sun gain |   | 30.0081 |   | 6 | 69.9154 | 1.9915 | 28.612 |   | Sensible cooling available, lowest |   |   |   |   | 87.4293 | MBtu/h |
| Cooling: loop rest temp., °F |   | 60.5587 |   |   |   |   |   |   | Highest loop EWT in HOT-100 |   |   |   |   | 79.6566 | °F |
| Cooling: loop rise, fast |   | 0.1316 |   |   |   |   |   |   | Cond. 2, lowest in 8 h, no heater |   |   |   |   | 68.0574 | °F |
| Cooling: loop rise, slow |   | 0.1954 |   |   |   |   |   |   | Cond. 2, lowest, with the heater left today |   |   |   |   | 68.0574 | °F |
| Cooling added by the work, MBtu/h |   | 0 |   |   |   |   |   |   | Cond. 2, lowest, after the work |   |   |   |   | 68.0574 | °F |
|   |   |   |   |   |   |   |   |   | Heater output needed over the 8 h to hold 65°F |   |   |   |   | 0 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest in 24 h, as wired today |   |   |   |   | 43.9938 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, one heat pump |   |   |   |   | 62.5544 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, both heat pumps, no heaters |   |   |   |   | 73 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, 9.6 kW heater alone |   |   |   |   | 57.5537 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, after the work |   |   |   |   | 73 | °F |
|   |   |   |   |   |   |   |   |   | Steady heat needed over the 24 h to hold 65°F |   |   |   |   | 50.7423 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Full hours above 65°F with no heat |   |   |   |   | 6 | h |
| CONDITION 1, HEATING: COLD-100, all equipment in service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | A. Heat pumps alone |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | HP-1, HP-2 running |   | 1 | 1 | Heaters, MBtu/h |   | 0 |   |   |
| Event hour | Hour of day | Outdoor, °F | Sun, kW/m² | Sun released | Gains, MBtu/h |   | Loop EWT, °F | Table position | Heat pump output available | Heat loss, net | Heat pump heat | Heater heat | Space at end of hour, °F | Heat from loop | Loop fast state |
|   |   |   |   |   |   |   | Start |   |   |   |   |   | 73 |   | 32.3767 |
| 1 | 0 | 15.3 | 0 | 0 | 6.9633 |   | 37.1118 | 4.4224 | 92.2369 | 46.5372 | 46.5372 | 0 | 73 | 34.1294 | 32.7404 |
| 2 | 1 | 14.3 | 0 | 0 | 6.9633 |   | 37.0596 | 4.4119 | 92.1635 | 47.4644 | 47.4644 | 0 | 73 | 34.8023 | 33.1682 |
| 3 | 2 | 13.2 | 0 | 0 | 6.9633 |   | 36.9967 | 4.3993 | 92.0754 | 48.4843 | 48.4843 | 0 | 73 | 35.5414 | 33.6606 |
| 4 | 3 | 11.8 | 0 | 0 | 6.9633 |   | 36.9231 | 4.3846 | 91.9722 | 49.7825 | 49.7825 | 0 | 73 | 36.4824 | 34.2461 |
| 5 | 4 | 10.7 | 0 | 0 | 6.9633 |   | 36.8344 | 4.3669 | 91.8478 | 50.8024 | 50.8024 | 0 | 73 | 37.2168 | 34.8625 |
| 6 | 5 | 9.8 | 0 | 0 | 6.9633 |   | 36.7393 | 4.3479 | 91.7143 | 51.6369 | 51.6369 | 0 | 73 | 37.8139 | 35.4749 |
| 7 | 6 | 9.4 | 0 | 0 | 6.9633 |   | 36.6426 | 4.3285 | 91.5788 | 52.0078 | 52.0078 | 0 | 73 | 38.0709 | 36.0136 |
| 8 | 7 | 9.1 | 0 | 0 | 8.998 |   | 36.5546 | 4.3109 | 91.4553 | 50.2513 | 50.2513 | 0 | 73 | 36.7722 | 36.171 |
| 9 | 8 | 9.2 | 0.023 | 0.0084 | 9.0743 |   | 36.5196 | 4.3039 | 91.4062 | 50.0823 | 50.0823 | 0 | 73 | 36.6434 | 36.269 |
| 10 | 9 | 8.8 | 0.072 | 0.0316 | 9.2853 |   | 36.4929 | 4.2986 | 91.3687 | 50.2422 | 50.2422 | 0 | 73 | 36.7565 | 36.3702 |
| 11 | 10 | 9.5 | 0.119 | 0.0635 | 9.5751 |   | 36.4656 | 4.2931 | 91.3305 | 49.3033 | 49.3033 | 0 | 73 | 36.0657 | 36.307 |
| 12 | 11 | 9.6 | 0.154 | 0.0966 | 9.8751 |   | 36.4619 | 4.2924 | 91.3253 | 48.9106 | 48.9106 | 0 | 73 | 35.7778 | 36.1972 |
| 13 | 12 | 9.9 | 0.171 | 0.1238 | 10.1219 |   | 36.4654 | 4.2931 | 91.3302 | 48.3855 | 48.3855 | 0 | 73 | 35.3943 | 36.0306 |
| 14 | 13 | 10 | 0.168 | 0.1399 | 10.2687 |   | 36.4777 | 4.2955 | 91.3475 | 48.1461 | 48.1461 | 0 | 73 | 35.2209 | 35.8626 |
| 15 | 14 | 10 | 0.145 | 0.1418 | 10.2855 |   | 36.4911 | 4.2982 | 91.3662 | 48.1293 | 48.1293 | 0 | 73 | 35.2104 | 35.7272 |
| 16 | 15 | 10 | 0.106 | 0.1287 | 10.1668 |   | 36.5006 | 4.3001 | 91.3795 | 48.2479 | 48.2479 | 0 | 73 | 35.2986 | 35.6383 |
| 17 | 16 | 9.7 | 0.057 | 0.1025 | 9.929 |   | 36.5041 | 4.3008 | 91.3845 | 48.764 | 48.764 | 0 | 73 | 35.6766 | 35.6463 |
| 18 | 17 | 8.8 | 0.01 | 0.0687 | 9.6221 |   | 36.4942 | 4.2988 | 91.3706 | 49.9053 | 49.9053 | 0 | 73 | 36.5102 | 35.8255 |
| 19 | 18 | 7.6 | 0 | 0.0436 | 9.3941 |   | 36.4599 | 4.292 | 91.3224 | 51.246 | 51.246 | 0 | 73 | 37.4859 | 36.17 |
| 20 | 19 | 6.4 | 0 | 0.0277 | 9.2494 |   | 36.4013 | 4.2803 | 91.2403 | 52.5033 | 52.5033 | 0 | 73 | 38.3966 | 36.632 |
| 21 | 20 | 4.7 | 0 | 0.0176 | 9.1576 |   | 36.3248 | 4.265 | 91.133 | 54.1714 | 54.1714 | 0 | 73 | 39.6043 | 37.2488 |
| 22 | 21 | 2.9 | 0 | 0.0112 | 7.0646 |   | 36.2246 | 4.2449 | 90.9925 | 57.9334 | 57.9334 | 0 | 73 | 42.3376 | 38.3047 |
| 23 | 22 | 1.7 | 0 | 0.0071 | 7.0276 |   | 36.0593 | 4.2119 | 90.7606 | 59.0831 | 59.0831 | 0 | 73 | 43.1489 | 39.3098 |

… (281 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: Catalpa**

| Catalpa (RB-CAT): hour-by-hour examination |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each hour: new space temperature = old + (heat pump + heater - loss) / storage. Heat pumps run first, heaters make up the rest, both stop at setpoint. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building and equipment values |   |   |   | Loop before the cold event (7 days at 16°F) |   |   |   |   | Results |   |   |   |   |   |   |
| Heat loss, MBtu/h per °F |   | 0.7096 |   | Step | EWT, °F | Table position | Loop heat, MBtu/h |   | Result |   |   |   |   | Value | Unit |
| Base gain, MBtu/h |   | 4.9505 |   | 1 | 32 | 3.4 | 24.3047 |   | Cond. 1 heating, lowest space temp., heat pumps alone |   |   |   |   | 73 | °F |
| Extra day gain, MBtu/h |   | 2.3703 |   | 2 | 37.6859 | 4.5372 | 24.8803 |   | Cond. 1 heating, lowest, with heaters in place today |   |   |   |   | 73 | °F |
| Sun gain, MBtu/h per kW/m² |   | 4.1133 |   | 3 | 37.4646 | 4.4929 | 24.8604 |   | Cond. 1 heating, lowest, after the work |   |   |   |   | 73 | °F |
| Heat storage, MBtu per °F |   | 38.8074 |   | 4 | 37.4722 | 4.4944 | 24.8611 |   | Least heater output to hold 71°F (trial input, block D) |   |   |   |   | 0 | MBtu/h |
| Loop rest temperature, °F |   | 47.0328 |   | 5 | 37.4719 | 4.4944 | 24.8611 |   | check: lowest space temp. with that output |   |   |   |   | 73 | °F |
| Loop drop, fast, °F per MBtu/h |   | 0.1596 |   | 6 | 37.4719 | 4.4944 | 24.8611 |   | Heater output to hold 73°F throughout |   |   |   |   | 0 | MBtu/h |
| Loop drop, slow, °F per MBtu/h |   | 0.225 |   |   |   |   |   |   | Highest heat loss in COLD-100 at 73°F |   |   |   |   | 58.9845 | MBtu/h |
| HP-1 output / table |   | 0.9526 |   |   |   |   |   |   | Lowest output of both heat pumps in COLD-100 |   |   |   |   | 69.0564 | MBtu/h |
| HP-2 output / table |   | 0.9526 |   | Loop before the hot event (7 days at 76°F) |   |   |   |   | Lowest loop EWT in COLD-100 |   |   |   |   | 32.4967 | °F |
| Heaters in place, MBtu/h |   | 0 |   | Step | EWT, °F | Table position | Heat to loop, MBtu/h |   | Water leaving the units at that point, about |   |   |   |   | 29.1338 | °F |
| Heat added by the work, MBtu/h |   | 0 |   | 1 | 72 | 2.2 | 25.4648 |   | Cond. 1 cooling, highest space temp., today |   |   |   |   | 75 | °F |
| Separate half field per unit (Type 1)? 1 = yes |   | 0 |   | 2 | 70.9246 | 2.0925 | 25.4604 |   | Cond. 1 cooling, highest, after the work |   |   |   |   | 75 | °F |
| Cooling: heat gain, MBtu/h per °F |   | 0.7214 |   | 3 | 70.9229 | 2.0923 | 25.4604 |   | Least added cooling to hold 77°F (trial input) |   |   |   |   | 0 | MBtu/h |
| Cooling: base gain |   | 7.3159 |   | 4 | 70.9229 | 2.0923 | 25.4604 |   | check: highest space temp. with that cooling |   |   |   |   | 75 | °F |
| Cooling: extra day gain |   | 3.2765 |   | 5 | 70.9229 | 2.0923 | 25.4604 |   | Highest sensible gain in HOT-100 |   |   |   |   | 46.7504 | MBtu/h |
| Cooling: sun gain |   | 21.6573 |   | 6 | 70.9229 | 2.0923 | 25.4604 |   | Sensible cooling available, lowest |   |   |   |   | 69.6729 | MBtu/h |
| Cooling: loop rest temp., °F |   | 60.8686 |   |   |   |   |   |   | Highest loop EWT in HOT-100 |   |   |   |   | 80.885 | °F |
| Cooling: loop rise, fast |   | 0.1622 |   |   |   |   |   |   | Cond. 2, lowest in 8 h, no heater |   |   |   |   | 61.9168 | °F |
| Cooling: loop rise, slow |   | 0.2327 |   |   |   |   |   |   | Cond. 2, lowest, with the heater left today |   |   |   |   | 61.9168 | °F |
| Cooling added by the work, MBtu/h |   | 0 |   |   |   |   |   |   | Cond. 2, lowest, after the work |   |   |   |   | 68.8008 | °F |
|   |   |   |   |   |   |   |   |   | Heater output needed over the 8 h to hold 65°F |   |   |   |   | 15.9398 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest in 24 h, as wired today |   |   |   |   | 45.881 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, one heat pump |   |   |   |   | 64.1276 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, both heat pumps, no heaters |   |   |   |   | 73 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, 9.6 kW heater alone |   |   |   |   | 62.3985 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, after the work |   |   |   |   | 73 | °F |
|   |   |   |   |   |   |   |   |   | Steady heat needed over the 24 h to hold 65°F |   |   |   |   | 37.9142 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Full hours above 65°F with no heat |   |   |   |   | 6 | h |
| CONDITION 1, HEATING: COLD-100, all equipment in service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | A. Heat pumps alone |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | HP-1, HP-2 running |   | 1 | 1 | Heaters, MBtu/h |   | 0 |   |   |
| Event hour | Hour of day | Outdoor, °F | Sun, kW/m² | Sun released | Gains, MBtu/h |   | Loop EWT, °F | Table position | Heat pump output available | Heat loss, net | Heat pump heat | Heater heat | Space at end of hour, °F | Heat from loop | Loop fast state |
|   |   |   |   |   |   |   | Start |   |   |   |   |   | 73 |   | 24.8611 |
| 1 | 0 | 15.3 | 0 | 0 | 4.9505 |   | 37.4719 | 4.4944 | 74.5539 | 35.9947 | 35.9947 | 0 | 73 | 26.4251 | 25.1856 |
| 2 | 1 | 14.3 | 0 | 0 | 4.9505 |   | 37.4126 | 4.4825 | 74.4883 | 36.7043 | 36.7043 | 0 | 73 | 26.9402 | 25.5497 |
| 3 | 2 | 13.2 | 0 | 0 | 4.9505 |   | 37.3446 | 4.4689 | 74.4132 | 37.4849 | 37.4849 | 0 | 73 | 27.5064 | 25.9557 |
| 4 | 3 | 11.8 | 0 | 0 | 4.9505 |   | 37.2674 | 4.4535 | 74.3279 | 38.4783 | 38.4783 | 0 | 73 | 28.2274 | 26.4271 |
| 5 | 4 | 10.7 | 0 | 0 | 4.9505 |   | 37.1765 | 4.4353 | 74.2275 | 39.2589 | 39.2589 | 0 | 73 | 28.7905 | 26.9175 |
| 6 | 5 | 9.8 | 0 | 0 | 4.9505 |   | 37.0802 | 4.416 | 74.1211 | 39.8976 | 39.8976 | 0 | 73 | 29.2485 | 27.4012 |
| 7 | 6 | 9.4 | 0 | 0 | 4.9505 |   | 36.9832 | 4.3966 | 74.0138 | 40.1814 | 40.1814 | 0 | 73 | 29.4461 | 27.8255 |
| 8 | 7 | 9.1 | 0 | 0 | 7.3208 |   | 36.8951 | 4.379 | 73.9165 | 38.024 | 38.024 | 0 | 73 | 27.8561 | 27.8318 |
| 9 | 8 | 9.2 | 0.023 | 0.0084 | 7.3554 |   | 36.8818 | 4.3764 | 73.9018 | 37.9185 | 37.9185 | 0 | 73 | 27.7774 | 27.8205 |
| 10 | 9 | 8.8 | 0.072 | 0.0316 | 7.4509 |   | 36.872 | 4.3744 | 73.891 | 38.1068 | 38.1068 | 0 | 73 | 27.9143 | 27.84 |
| 11 | 10 | 9.5 | 0.119 | 0.0635 | 7.5822 |   | 36.8568 | 4.3714 | 73.8742 | 37.4788 | 37.4788 | 0 | 73 | 27.4528 | 27.7596 |
| 12 | 11 | 9.6 | 0.154 | 0.0966 | 7.7181 |   | 36.8601 | 4.372 | 73.8779 | 37.2719 | 37.2719 | 0 | 73 | 27.3016 | 27.6646 |
| 13 | 12 | 9.9 | 0.171 | 0.1238 | 7.8299 |   | 36.8667 | 4.3733 | 73.8851 | 36.9473 | 36.9473 | 0 | 73 | 27.0644 | 27.5401 |
| 14 | 13 | 10 | 0.168 | 0.1399 | 7.8964 |   | 36.8793 | 4.3759 | 73.8991 | 36.8098 | 36.8098 | 0 | 73 | 26.965 | 27.4207 |
| 15 | 14 | 10 | 0.145 | 0.1418 | 7.904 |   | 36.8917 | 4.3783 | 73.9128 | 36.8022 | 36.8022 | 0 | 73 | 26.9606 | 27.3253 |
| 16 | 15 | 10 | 0.106 | 0.1287 | 7.8503 |   | 36.9005 | 4.3801 | 73.9225 | 36.856 | 36.856 | 0 | 73 | 27.0009 | 27.258 |
| 17 | 16 | 9.7 | 0.057 | 0.1025 | 7.7425 |   | 36.9047 | 4.3809 | 73.9271 | 37.1766 | 37.1766 | 0 | 73 | 27.2362 | 27.2534 |
| 18 | 17 | 8.8 | 0.01 | 0.0687 | 7.6035 |   | 36.8979 | 4.3796 | 73.9196 | 37.9542 | 37.9542 | 0 | 73 | 27.8052 | 27.3679 |
| 19 | 18 | 7.6 | 0 | 0.0436 | 7.5003 |   | 36.8695 | 4.3739 | 73.8883 | 38.909 | 38.909 | 0 | 73 | 28.5017 | 27.6032 |
| 20 | 19 | 6.4 | 0 | 0.0277 | 7.4347 |   | 36.8187 | 4.3637 | 73.8321 | 39.8261 | 39.8261 | 0 | 73 | 29.168 | 27.9279 |
| 21 | 20 | 4.7 | 0 | 0.0176 | 7.3931 |   | 36.7507 | 4.3501 | 73.757 | 41.0741 | 41.0741 | 0 | 73 | 30.0744 | 28.3733 |
| 22 | 21 | 2.9 | 0 | 0.0112 | 4.9964 |   | 36.6594 | 4.3319 | 73.6561 | 44.7481 | 44.7481 | 0 | 73 | 32.7534 | 29.2822 |
| 23 | 22 | 1.7 | 0 | 0.0071 | 4.9797 |   | 36.4816 | 4.2963 | 73.4596 | 45.6164 | 45.6164 | 0 | 73 | 33.3668 | 30.1297 |

… (281 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: Dogwood**

| Dogwood (RB-DOG): hour-by-hour examination |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each hour: new space temperature = old + (heat pump + heater - loss) / storage. Heat pumps run first, heaters make up the rest, both stop at setpoint. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building and equipment values |   |   |   | Loop before the cold event (7 days at 16°F) |   |   |   |   | Results |   |   |   |   |   |   |
| Heat loss, MBtu/h per °F |   | 1.0858 |   | Step | EWT, °F | Table position | Loop heat, MBtu/h |   | Result |   |   |   |   | Value | Unit |
| Base gain, MBtu/h |   | 8.9292 |   | 1 | 32 | 3.4 | 37.0863 |   | Cond. 1 heating, lowest space temp., heat pumps alone |   |   |   |   | 68.9738 | °F |
| Extra day gain, MBtu/h |   | 1.7468 |   | 2 | 32.1294 | 3.4259 | 37.1079 |   | Cond. 1 heating, lowest, with heaters in place today |   |   |   |   | 68.9738 | °F |
| Sun gain, MBtu/h per kW/m² |   | 5.3329 |   | 3 | 32.1181 | 3.4236 | 37.106 |   | Cond. 1 heating, lowest, after the work |   |   |   |   | 73 | °F |
| Heat storage, MBtu per °F |   | 46.0234 |   | 4 | 32.1191 | 3.4238 | 37.1061 |   | Least heater output to hold 71°F (trial input, block D) |   |   |   |   | 2.88 | MBtu/h |
| Loop rest temperature, °F |   | 51.574 |   | 5 | 32.119 | 3.4238 | 37.1061 |   | check: lowest space temp. with that output |   |   |   |   | 71.0062 | °F |
| Loop drop, fast, °F per MBtu/h |   | 0.2189 |   | 6 | 32.119 | 3.4238 | 37.1061 |   | Heater output to hold 73°F throughout |   |   |   |   | 12.8428 | MBtu/h |
| Loop drop, slow, °F per MBtu/h |   | 0.3054 |   |   |   |   |   |   | Highest heat loss in COLD-100 at 73°F |   |   |   |   | 88.8982 | MBtu/h |
| HP-1 output / table |   | 0.9499 |   |   |   |   |   |   | Lowest output of both heat pumps in COLD-100 |   |   |   |   | 75.4335 | MBtu/h |
| HP-2 output / table |   | 0.9499 |   | Loop before the hot event (7 days at 76°F) |   |   |   |   | Lowest loop EWT in COLD-100 |   |   |   |   | 24.5675 | °F |
| Heaters in place, MBtu/h |   | 0 |   | Step | EWT, °F | Table position | Heat to loop, MBtu/h |   | Water leaving the units at that point, about |   |   |   |   | 20.9796 | °F |
| Heat added by the work, MBtu/h |   | 16.4 |   | 1 | 72 | 2.2 | 29.6448 |   | Cond. 1 cooling, highest space temp., today |   |   |   |   | 75 | °F |
| Separate half field per unit (Type 1)? 1 = yes |   | 1 |   | 2 | 73.8593 | 2.3859 | 29.6518 |   | Cond. 1 cooling, highest, after the work |   |   |   |   | 75 | °F |
| Cooling: heat gain, MBtu/h per °F |   | 0.9864 |   | 3 | 73.863 | 2.3863 | 29.6518 |   | Least added cooling to hold 77°F (trial input) |   |   |   |   | 0 | MBtu/h |
| Cooling: base gain |   | 8.3482 |   | 4 | 73.863 | 2.3863 | 29.6518 |   | check: highest space temp. with that cooling |   |   |   |   | 75 | °F |
| Cooling: extra day gain |   | 1.4438 |   | 5 | 73.863 | 2.3863 | 29.6518 |   | Highest sensible gain in HOT-100 |   |   |   |   | 60.0594 | MBtu/h |
| Cooling: sun gain |   | 30.6347 |   | 6 | 73.863 | 2.3863 | 29.6518 |   | Sensible cooling available, lowest |   |   |   |   | 84.1717 | MBtu/h |
| Cooling: loop rest temp., °F |   | 58.2268 |   |   |   |   |   |   | Highest loop EWT in HOT-100 |   |   |   |   | 91.8918 | °F |
| Cooling: loop rise, fast |   | 0.2192 |   |   |   |   |   |   | Cond. 2, lowest in 8 h, no heater |   |   |   |   | 65.1479 | °F |
| Cooling: loop rise, slow |   | 0.3081 |   |   |   |   |   |   | Cond. 2, lowest, with the heater left today |   |   |   |   | 65.1479 | °F |
| Cooling added by the work, MBtu/h |   | 0 |   |   |   |   |   |   | Cond. 2, lowest, after the work |   |   |   |   | 67.774 | °F |
|   |   |   |   |   |   |   |   |   | Heater output needed over the 8 h to hold 65°F |   |   |   |   | 0 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest in 24 h, as wired today |   |   |   |   | 39.9634 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, one heat pump |   |   |   |   | 55.2801 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, both heat pumps, no heaters |   |   |   |   | 70.5029 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, 9.6 kW heater alone |   |   |   |   | 53.1213 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, after the work |   |   |   |   | 70.5029 | °F |
|   |   |   |   |   |   |   |   |   | Steady heat needed over the 24 h to hold 65°F |   |   |   |   | 62.326 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Full hours above 65°F with no heat |   |   |   |   | 5 | h |
| CONDITION 1, HEATING: COLD-100, all equipment in service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | A. Heat pumps alone |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | HP-1, HP-2 running |   | 1 | 1 | Heaters, MBtu/h |   | 0 |   |   |
| Event hour | Hour of day | Outdoor, °F | Sun, kW/m² | Sun released | Gains, MBtu/h |   | Loop EWT, °F | Table position | Heat pump output available | Heat loss, net | Heat pump heat | Heater heat | Space at end of hour, °F | Heat from loop | Loop fast state |
|   |   |   |   |   |   |   | Start |   |   |   |   |   | 73 |   | 37.1061 |
| 1 | 0 | 15.3 | 0 | 0 | 8.9292 |   | 32.119 | 3.4238 | 85.54 | 53.721 | 53.721 | 0 | 73 | 38.6189 | 37.42 |
| 2 | 1 | 14.3 | 0 | 0 | 8.9292 |   | 32.0404 | 3.4081 | 85.4325 | 54.8068 | 54.8068 | 0 | 73 | 39.3855 | 37.8279 |
| 3 | 2 | 13.2 | 0 | 0 | 8.9292 |   | 31.9363 | 3.3873 | 85.2902 | 56.0012 | 56.0012 | 0 | 73 | 40.225 | 38.3253 |
| 4 | 3 | 11.8 | 0 | 0 | 8.9292 |   | 31.8075 | 3.3615 | 85.114 | 57.5213 | 57.5213 | 0 | 73 | 41.2929 | 38.941 |
| 5 | 4 | 10.7 | 0 | 0 | 8.9292 |   | 31.6462 | 3.3292 | 84.8933 | 58.7156 | 58.7156 | 0 | 73 | 42.1194 | 39.6005 |
| 6 | 5 | 9.8 | 0 | 0 | 8.9292 |   | 31.4705 | 3.2941 | 84.6529 | 59.6929 | 59.6929 | 0 | 73 | 42.786 | 40.2615 |
| 7 | 6 | 9.4 | 0 | 0 | 8.9292 |   | 31.2907 | 3.2581 | 84.407 | 60.1272 | 60.1272 | 0 | 73 | 43.0617 | 40.8425 |
| 8 | 7 | 9.1 | 0 | 0 | 10.676 |   | 31.1274 | 3.2255 | 84.1836 | 58.7061 | 58.7061 | 0 | 73 | 42.0122 | 41.0852 |
| 9 | 8 | 9.2 | 0.023 | 0.0084 | 10.7208 |   | 31.0458 | 3.2092 | 84.072 | 58.5527 | 58.5527 | 0 | 73 | 41.8865 | 41.2515 |
| 10 | 9 | 8.8 | 0.072 | 0.0316 | 10.8447 |   | 30.9823 | 3.1965 | 83.9852 | 58.8632 | 58.8632 | 0 | 73 | 42.0961 | 41.4267 |
| 11 | 10 | 9.5 | 0.119 | 0.0635 | 11.0149 |   | 30.9161 | 3.1832 | 83.8947 | 57.9329 | 57.9329 | 0 | 73 | 41.418 | 41.4249 |
| 12 | 11 | 9.6 | 0.154 | 0.0966 | 11.1911 |   | 30.8937 | 3.1787 | 83.864 | 57.6482 | 57.6482 | 0 | 73 | 41.2101 | 41.3804 |
| 13 | 12 | 9.9 | 0.171 | 0.1238 | 11.336 |   | 30.8826 | 3.1765 | 83.8487 | 57.1775 | 57.1775 | 0 | 73 | 40.8715 | 41.2748 |
| 14 | 13 | 10 | 0.168 | 0.1399 | 11.4222 |   | 30.8874 | 3.1775 | 83.8554 | 56.9827 | 56.9827 | 0 | 73 | 40.7332 | 41.1624 |
| 15 | 14 | 10 | 0.145 | 0.1418 | 11.4321 |   | 30.895 | 3.179 | 83.8658 | 56.9728 | 56.9728 | 0 | 73 | 40.7276 | 41.0722 |
| 16 | 15 | 10 | 0.106 | 0.1287 | 11.3624 |   | 30.8982 | 3.1796 | 83.8702 | 57.0425 | 57.0425 | 0 | 73 | 40.778 | 41.0112 |
| 17 | 16 | 9.7 | 0.057 | 0.1025 | 11.2227 |   | 30.8951 | 3.179 | 83.8658 | 57.5079 | 57.5079 | 0 | 73 | 41.1101 | 41.0317 |
| 18 | 17 | 8.8 | 0.01 | 0.0687 | 11.0425 |   | 30.8722 | 3.1744 | 83.8346 | 58.6654 | 58.6654 | 0 | 73 | 41.933 | 41.2187 |
| 19 | 18 | 7.6 | 0 | 0.0436 | 10.9087 |   | 30.8079 | 3.1616 | 83.7466 | 60.1022 | 60.1022 | 0 | 73 | 42.9471 | 41.5774 |
| 20 | 19 | 6.4 | 0 | 0.0277 | 10.8237 |   | 30.6999 | 3.14 | 83.5988 | 61.4901 | 61.4901 | 0 | 73 | 43.9165 | 42.0627 |
| 21 | 20 | 4.7 | 0 | 0.0176 | 10.7697 |   | 30.5584 | 3.1117 | 83.4053 | 63.3899 | 63.3899 | 0 | 73 | 45.243 | 42.7226 |
| 22 | 21 | 2.9 | 0 | 0.0112 | 8.9887 |   | 30.3707 | 3.0741 | 83.1486 | 67.1253 | 67.1253 | 0 | 73 | 47.8664 | 43.7899 |
| 23 | 22 | 1.7 | 0 | 0.0071 | 8.967 |   | 30.0776 | 3.0155 | 82.7477 | 68.45 | 68.45 | 0 | 73 | 48.7423 | 44.8175 |

… (281 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: Elmwood**

| Elmwood (RB-ELM): hour-by-hour examination |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each hour: new space temperature = old + (heat pump + heater - loss) / storage. Heat pumps run first, heaters make up the rest, both stop at setpoint. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building and equipment values |   |   |   | Loop before the cold event (7 days at 16°F) |   |   |   |   | Results |   |   |   |   |   |   |
| Heat loss, MBtu/h per °F |   | 1.7803 |   | Step | EWT, °F | Table position | Loop heat, MBtu/h |   | Result |   |   |   |   | Value | Unit |
| Base gain, MBtu/h |   | 9.7127 |   | 1 | 32 | 3.4 | 64.6683 |   | Cond. 1 heating, lowest space temp., heat pumps alone |   |   |   |   | 49.7616 | °F |
| Extra day gain, MBtu/h |   | 1.739 |   | 2 | 29.9511 | 2.9902 | 64.0282 |   | Cond. 1 heating, lowest, with heaters in place today |   |   |   |   | 69.0956 | °F |
| Sun gain, MBtu/h per kW/m² |   | 3.712 |   | 3 | 30.1237 | 3.0247 | 64.0828 |   | Cond. 1 heating, lowest, after the work |   |   |   |   | 73 | °F |
| Heat storage, MBtu per °F |   | 56.1797 |   | 4 | 30.109 | 3.0218 | 64.078 |   | Least heater output to hold 71°F (trial input, block D) |   |   |   |   | 41.34 | MBtu/h |
| Loop rest temperature, °F |   | 47.3845 |   | 5 | 30.1102 | 3.022 | 64.0784 |   | check: lowest space temp. with that output |   |   |   |   | 71.0069 | °F |
| Loop drop, fast, °F per MBtu/h |   | 0.1058 |   | 6 | 30.1101 | 3.022 | 64.0784 |   | Heater output to hold 73°F throughout |   |   |   |   | 55.5686 | MBtu/h |
| Loop drop, slow, °F per MBtu/h |   | 0.1638 |   |   |   |   |   |   | Highest heat loss in COLD-100 at 73°F |   |   |   |   | 150.695 | MBtu/h |
| HP-1 output / table |   | 0.9478 |   |   |   |   |   |   | Lowest output of both heat pumps in COLD-100 |   |   |   |   | 95.0709 | MBtu/h |
| HP-2 output / table |   | 0.9478 |   | Loop before the hot event (7 days at 76°F) |   |   |   |   | Lowest loop EWT in COLD-100 |   |   |   |   | 29.3355 | °F |
| Heaters in place, MBtu/h |   | 36.9042 |   | Step | EWT, °F | Table position | Heat to loop, MBtu/h |   | Water leaving the units at that point, about |   |   |   |   | 25.4955 | °F |
| Heat added by the work, MBtu/h |   | 30 |   | 1 | 72 | 2.2 | 64.608 |   | Cond. 1 cooling, highest space temp., today |   |   |   |   | 78.1522 | °F |
| Separate half field per unit (Type 1)? 1 = yes |   | 0 |   | 2 | 80.005 | 3.001 | 64.7082 |   | Cond. 1 cooling, highest, after the work |   |   |   |   | 76.2334 | °F |
| Cooling: heat gain, MBtu/h per °F |   | 1.5246 |   | 3 | 80.0326 | 3.0065 | 64.7089 |   | Least added cooling to hold 77°F (trial input) |   |   |   |   | 10.06 | MBtu/h |
| Cooling: base gain |   | 8.2437 |   | 4 | 80.0328 | 3.0066 | 64.7089 |   | check: highest space temp. with that cooling |   |   |   |   | 76.9947 | °F |
| Cooling: extra day gain |   | 2.9742 |   | 5 | 80.0328 | 3.0066 | 64.7089 |   | Highest sensible gain in HOT-100 |   |   |   |   | 134.977 | MBtu/h |
| Cooling: sun gain |   | 106.87 |   | 6 | 80.0328 | 3.0066 | 64.7089 |   | Sensible cooling available, lowest |   |   |   |   | 96.134 | MBtu/h |
| Cooling: loop rest temp., °F |   | 62.2259 |   |   |   |   |   |   | Highest loop EWT in HOT-100 |   |   |   |   | 96.7792 | °F |
| Cooling: loop rise, fast |   | 0.1095 |   |   |   |   |   |   | Cond. 2, lowest in 8 h, no heater |   |   |   |   | 60.3763 | °F |
| Cooling: loop rise, slow |   | 0.1657 |   |   |   |   |   |   | Cond. 2, lowest, with the heater left today |   |   |   |   | 61.9456 | °F |
| Cooling added by the work, MBtu/h |   | 18 |   |   |   |   |   |   | Cond. 2, lowest, after the work |   |   |   |   | 65.7726 | °F |
|   |   |   |   |   |   |   |   |   | Heater output needed over the 8 h to hold 65°F |   |   |   |   | 36.2448 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest in 24 h, as wired today |   |   |   |   | 30.296 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, one heat pump |   |   |   |   | 45.6359 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, both heat pumps, no heaters |   |   |   |   | 59.0636 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, 9.6 kW heater alone |   |   |   |   | 37.735 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, after the work |   |   |   |   | 70.1556 | °F |
|   |   |   |   |   |   |   |   |   | Steady heat needed over the 24 h to hold 65°F |   |   |   |   | 114.775 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Full hours above 65°F with no heat |   |   |   |   | 3 | h |
| CONDITION 1, HEATING: COLD-100, all equipment in service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | A. Heat pumps alone |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | HP-1, HP-2 running |   | 1 | 1 | Heaters, MBtu/h |   | 0 |   |   |
| Event hour | Hour of day | Outdoor, °F | Sun, kW/m² | Sun released | Gains, MBtu/h |   | Loop EWT, °F | Table position | Heat pump output available | Heat loss, net | Heat pump heat | Heater heat | Space at end of hour, °F | Heat from loop | Loop fast state |
|   |   |   |   |   |   |   | Start |   |   |   |   |   | 73 |   | 64.0784 |
| 1 | 0 | 15.3 | 0 | 0 | 9.7127 |   | 30.1101 | 3.022 | 96.2791 | 93.0131 | 93.0131 | 0 | 73 | 65.8389 | 64.4437 |
| 2 | 1 | 14.3 | 0 | 0 | 9.7127 |   | 30.0653 | 3.0131 | 96.2077 | 94.7935 | 94.7935 | 0 | 73 | 67.084 | 64.9916 |
| 3 | 2 | 13.2 | 0 | 0 | 9.7127 |   | 29.9969 | 2.9994 | 96.099 | 96.7518 | 96.099 | 0 | 72.9884 | 67.9845 | 65.6126 |
| 4 | 3 | 11.8 | 0 | 0 | 9.7127 |   | 29.9178 | 2.9836 | 95.976 | 99.2236 | 95.976 | 0 | 72.9306 | 67.8724 | 66.0815 |
| 5 | 4 | 10.7 | 0 | 0 | 9.7127 |   | 29.8555 | 2.9711 | 95.8792 | 101.079 | 95.8792 | 0 | 72.838 | 67.784 | 66.4347 |
| 6 | 5 | 9.8 | 0 | 0 | 9.7127 |   | 29.806 | 2.9612 | 95.8023 | 102.517 | 95.8023 | 0 | 72.7185 | 67.7138 | 66.7002 |
| 7 | 6 | 9.4 | 0 | 0 | 9.7127 |   | 29.7663 | 2.9533 | 95.7406 | 103.016 | 95.7406 | 0 | 72.589 | 67.6576 | 66.8988 |
| 8 | 7 | 9.1 | 0 | 0 | 11.4517 |   | 29.7342 | 2.9468 | 95.6905 | 101.581 | 95.6905 | 0 | 72.4842 | 67.6119 | 67.0468 |
| 9 | 8 | 9.2 | 0.023 | 0.0084 | 11.4828 |   | 29.7077 | 2.9415 | 95.6495 | 101.185 | 95.6495 | 0 | 72.3856 | 67.5745 | 67.1563 |
| 10 | 9 | 8.8 | 0.072 | 0.0316 | 11.5691 |   | 29.6857 | 2.9371 | 95.6153 | 101.635 | 95.6153 | 0 | 72.2785 | 67.5433 | 67.2366 |
| 11 | 10 | 9.5 | 0.119 | 0.0635 | 11.6875 |   | 29.6672 | 2.9334 | 95.5864 | 100.08 | 95.5864 | 0 | 72.1985 | 67.5169 | 67.2948 |
| 12 | 11 | 9.6 | 0.154 | 0.0966 | 11.8102 |   | 29.6512 | 2.9302 | 95.5617 | 99.6366 | 95.5617 | 0 | 72.126 | 67.4944 | 67.3362 |
| 13 | 12 | 9.9 | 0.171 | 0.1238 | 11.9111 |   | 29.6374 | 2.9275 | 95.5401 | 98.8725 | 95.5401 | 0 | 72.0666 | 67.4747 | 67.3649 |
| 14 | 13 | 10 | 0.168 | 0.1399 | 11.9711 |   | 29.6251 | 2.925 | 95.5211 | 98.5288 | 95.5211 | 0 | 72.0131 | 67.4574 | 67.3841 |
| 15 | 14 | 10 | 0.145 | 0.1418 | 11.9779 |   | 29.6142 | 2.9228 | 95.504 | 98.4266 | 95.504 | 0 | 71.9611 | 67.4418 | 67.3961 |
| 16 | 15 | 10 | 0.106 | 0.1287 | 11.9294 |   | 29.6042 | 2.9208 | 95.4885 | 98.3825 | 95.4885 | 0 | 71.9096 | 67.4277 | 67.4026 |
| 17 | 16 | 9.7 | 0.057 | 0.1025 | 11.8322 |   | 29.595 | 2.919 | 95.4743 | 98.9222 | 95.4743 | 0 | 71.8482 | 67.4147 | 67.4051 |
| 18 | 17 | 8.8 | 0.01 | 0.0687 | 11.7068 |   | 29.5865 | 2.9173 | 95.4611 | 100.541 | 95.4611 | 0 | 71.7578 | 67.4026 | 67.4046 |
| 19 | 18 | 7.6 | 0 | 0.0436 | 11.6136 |   | 29.5786 | 2.9157 | 95.4487 | 102.609 | 95.4487 | 0 | 71.6303 | 67.3913 | 67.4019 |
| 20 | 19 | 6.4 | 0 | 0.0277 | 11.5544 |   | 29.5711 | 2.9142 | 95.437 | 104.578 | 95.437 | 0 | 71.4676 | 67.3807 | 67.3975 |
| 21 | 20 | 4.7 | 0 | 0.0176 | 11.5169 |   | 29.5639 | 2.9128 | 95.4259 | 107.352 | 95.4259 | 0 | 71.2553 | 67.3706 | 67.3919 |
| 22 | 21 | 2.9 | 0 | 0.0112 | 9.7541 |   | 29.5571 | 2.9114 | 95.4153 | 111.942 | 95.4153 | 0 | 70.9612 | 67.3609 | 67.3855 |
| 23 | 22 | 1.7 | 0 | 0.0071 | 9.7389 |   | 29.5506 | 2.9101 | 95.4052 | 113.57 | 95.4052 | 0 | 70.6378 | 67.3517 | 67.3784 |

… (281 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: Hawthorn**

| Hawthorn (RB-HAW): hour-by-hour examination |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each hour: new space temperature = old + (heat pump + heater - loss) / storage. Heat pumps run first, heaters make up the rest, both stop at setpoint. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building and equipment values |   |   |   | Loop before the cold event (7 days at 16°F) |   |   |   |   | Results |   |   |   |   |   |   |
| Heat loss, MBtu/h per °F |   | 0.9327 |   | Step | EWT, °F | Table position | Loop heat, MBtu/h |   | Result |   |   |   |   | Value | Unit |
| Base gain, MBtu/h |   | 8.012 |   | 1 | 32 | 3.4 | 31.0248 |   | Cond. 1 heating, lowest space temp., heat pumps alone |   |   |   |   | 73 | °F |
| Extra day gain, MBtu/h |   | 2.0411 |   | 2 | 33.8491 | 3.7698 | 31.2873 |   | Cond. 1 heating, lowest, with heaters in place today |   |   |   |   | 73 | °F |
| Sun gain, MBtu/h per kW/m² |   | 4.2247 |   | 3 | 33.7514 | 3.7503 | 31.2738 |   | Cond. 1 heating, lowest, after the work |   |   |   |   | 73 | °F |
| Heat storage, MBtu per °F |   | 46.0276 |   | 4 | 33.7564 | 3.7513 | 31.2745 |   | Least heater output to hold 71°F (trial input, block D) |   |   |   |   | 0 | MBtu/h |
| Loop rest temperature, °F |   | 45.3928 |   | 5 | 33.7561 | 3.7512 | 31.2745 |   | check: lowest space temp. with that output |   |   |   |   | 73 | °F |
| Loop drop, fast, °F per MBtu/h |   | 0.1529 |   | 6 | 33.7562 | 3.7512 | 31.2745 |   | Heater output to hold 73°F throughout |   |   |   |   | 0 | MBtu/h |
| Loop drop, slow, °F per MBtu/h |   | 0.2192 |   |   |   |   |   |   | Highest heat loss in COLD-100 at 73°F |   |   |   |   | 76.0211 | MBtu/h |
| HP-1 output / table |   | 0.9512 |   |   |   |   |   |   | Lowest output of both heat pumps in COLD-100 |   |   |   |   | 77.3261 | MBtu/h |
| HP-2 output / table |   | 0.9512 |   | Loop before the hot event (7 days at 76°F) |   |   |   |   | Lowest loop EWT in COLD-100 |   |   |   |   | 27.7895 | °F |
| Heaters in place, MBtu/h |   | 49.1328 |   | Step | EWT, °F | Table position | Heat to loop, MBtu/h |   | Water leaving the units at that point, about |   |   |   |   | 22.9749 | °F |
| Heat added by the work, MBtu/h |   | 0 |   | 1 | 72 | 2.2 | 29.8653 |   | Cond. 1 cooling, highest space temp., today |   |   |   |   | 75 | °F |
| Separate half field per unit (Type 1)? 1 = yes |   | 0 |   | 2 | 71.2493 | 2.1249 | 29.8613 |   | Cond. 1 cooling, highest, after the work |   |   |   |   | 75 | °F |
| Cooling: heat gain, MBtu/h per °F |   | 0.8158 |   | 3 | 71.2479 | 2.1248 | 29.8613 |   | Least added cooling to hold 77°F (trial input) |   |   |   |   | 0 | MBtu/h |
| Cooling: base gain |   | 8.2053 |   | 4 | 71.2479 | 2.1248 | 29.8613 |   | check: highest space temp. with that cooling |   |   |   |   | 75 | °F |
| Cooling: extra day gain |   | 4.1035 |   | 5 | 71.2479 | 2.1248 | 29.8613 |   | Highest sensible gain in HOT-100 |   |   |   |   | 55.2425 | MBtu/h |
| Cooling: sun gain |   | 27.0154 |   | 6 | 71.2479 | 2.1248 | 29.8613 |   | Sensible cooling available, lowest |   |   |   |   | 85.8947 | MBtu/h |
| Cooling: loop rest temp., °F |   | 60.5547 |   |   |   |   |   |   | Highest loop EWT in HOT-100 |   |   |   |   | 81.7715 | °F |
| Cooling: loop rise, fast |   | 0.1494 |   |   |   |   |   |   | Cond. 2, lowest in 8 h, no heater |   |   |   |   | 60.9749 | °F |
| Cooling: loop rise, slow |   | 0.2087 |   |   |   |   |   |   | Cond. 2, lowest, with the heater left today |   |   |   |   | 68.9329 | °F |
| Cooling added by the work, MBtu/h |   | 0 |   |   |   |   |   |   | Cond. 2, lowest, after the work |   |   |   |   | 68.9329 | °F |
|   |   |   |   |   |   |   |   |   | Heater output needed over the 8 h to hold 65°F |   |   |   |   | 24.8508 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest in 24 h, as wired today |   |   |   |   | 43.888 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, one heat pump |   |   |   |   | 61.1368 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, both heat pumps, no heaters |   |   |   |   | 73 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, 9.6 kW heater alone |   |   |   |   | 57.5207 | °F |
|   |   |   |   |   |   |   |   |   | Cond. 3, lowest, after the work |   |   |   |   | 73 | °F |
|   |   |   |   |   |   |   |   |   | Steady heat needed over the 24 h to hold 65°F |   |   |   |   | 50.7257 | MBtu/h |
|   |   |   |   |   |   |   |   |   | Full hours above 65°F with no heat |   |   |   |   | 6 | h |
| CONDITION 1, HEATING: COLD-100, all equipment in service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | A. Heat pumps alone |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | HP-1, HP-2 running |   | 1 | 1 | Heaters, MBtu/h |   | 0 |   |   |
| Event hour | Hour of day | Outdoor, °F | Sun, kW/m² | Sun released | Gains, MBtu/h |   | Loop EWT, °F | Table position | Heat pump output available | Heat loss, net | Heat pump heat | Heater heat | Space at end of hour, °F | Heat from loop | Loop fast state |
|   |   |   |   |   |   |   | Start |   |   |   |   |   | 73 |   | 31.2745 |
| 1 | 0 | 15.3 | 0 | 0 | 8.012 |   | 33.7562 | 3.7512 | 85.1876 | 45.804 | 45.804 | 0 | 73 | 32.7782 | 31.5865 |
| 2 | 1 | 14.3 | 0 | 0 | 8.012 |   | 33.7014 | 3.7403 | 85.1147 | 46.7367 | 46.7367 | 0 | 73 | 33.4375 | 31.9706 |
| 3 | 2 | 13.2 | 0 | 0 | 8.012 |   | 33.6326 | 3.7265 | 85.0231 | 47.7627 | 47.7627 | 0 | 73 | 34.1611 | 32.4251 |
| 4 | 3 | 11.8 | 0 | 0 | 8.012 |   | 33.5498 | 3.71 | 84.9129 | 49.0684 | 49.0684 | 0 | 73 | 35.0821 | 32.9764 |
| 5 | 4 | 10.7 | 0 | 0 | 8.012 |   | 33.4483 | 3.6897 | 84.7776 | 50.0944 | 50.0944 | 0 | 73 | 35.7994 | 33.5622 |
| 6 | 5 | 9.8 | 0 | 0 | 8.012 |   | 33.3384 | 3.6677 | 84.6313 | 50.9338 | 50.9338 | 0 | 73 | 36.3814 | 34.1471 |
| 7 | 6 | 9.4 | 0 | 0 | 8.012 |   | 33.2263 | 3.6453 | 84.4821 | 51.3069 | 51.3069 | 0 | 73 | 36.6294 | 34.6622 |
| 8 | 7 | 9.1 | 0 | 0 | 10.0531 |   | 33.1243 | 3.6249 | 84.3462 | 49.5456 | 49.5456 | 0 | 73 | 35.3556 | 34.8061 |
| 9 | 8 | 9.2 | 0.023 | 0.0084 | 10.0886 |   | 33.0855 | 3.6171 | 84.2945 | 49.4168 | 49.4168 | 0 | 73 | 35.2576 | 34.8998 |
| 10 | 9 | 8.8 | 0.072 | 0.0316 | 10.1868 |   | 33.0552 | 3.611 | 84.2542 | 49.6917 | 49.6917 | 0 | 73 | 35.4489 | 35.0137 |
| 11 | 10 | 9.5 | 0.119 | 0.0635 | 10.3216 |   | 33.0213 | 3.6043 | 84.209 | 48.904 | 48.904 | 0 | 73 | 34.8816 | 34.9863 |
| 12 | 11 | 9.6 | 0.154 | 0.0966 | 10.4612 |   | 33.012 | 3.6024 | 84.1966 | 48.6712 | 48.6712 | 0 | 73 | 34.714 | 34.9298 |
| 13 | 12 | 9.9 | 0.171 | 0.1238 | 10.576 |   | 33.0082 | 3.6016 | 84.1916 | 48.2765 | 48.2765 | 0 | 73 | 34.4319 | 34.8265 |
| 14 | 13 | 10 | 0.168 | 0.1399 | 10.6443 |   | 33.0132 | 3.6026 | 84.1982 | 48.115 | 48.115 | 0 | 73 | 34.3175 | 34.7209 |
| 15 | 14 | 10 | 0.145 | 0.1418 | 10.6521 |   | 33.0193 | 3.6039 | 84.2063 | 48.1072 | 48.1072 | 0 | 73 | 34.3129 | 34.6362 |
| 16 | 15 | 10 | 0.106 | 0.1287 | 10.5969 |   | 33.0224 | 3.6045 | 84.2105 | 48.1624 | 48.1624 | 0 | 73 | 34.3527 | 34.5774 |
| 17 | 16 | 9.7 | 0.057 | 0.1025 | 10.4862 |   | 33.0216 | 3.6043 | 84.2095 | 48.5528 | 48.5528 | 0 | 73 | 34.6311 | 34.5885 |
| 18 | 17 | 8.8 | 0.01 | 0.0687 | 10.3435 |   | 33.009 | 3.6018 | 84.1927 | 49.535 | 49.535 | 0 | 73 | 35.3297 | 34.7423 |
| 19 | 18 | 7.6 | 0 | 0.0436 | 10.2374 |   | 32.9716 | 3.5943 | 84.1428 | 50.7603 | 50.7603 | 0 | 73 | 36.1974 | 35.0442 |
| 20 | 19 | 6.4 | 0 | 0.0277 | 10.1701 |   | 32.9077 | 3.5815 | 84.0577 | 51.9468 | 51.9468 | 0 | 73 | 37.0327 | 35.4569 |
| 21 | 20 | 4.7 | 0 | 0.0176 | 10.1274 |   | 32.8233 | 3.5647 | 83.9454 | 53.5751 | 53.5751 | 0 | 73 | 38.1788 | 36.0217 |
| 22 | 21 | 2.9 | 0 | 0.0112 | 8.0591 |   | 32.7107 | 3.5421 | 83.7954 | 57.3222 | 57.3222 | 0 | 73 | 40.828 | 37.019 |
| 23 | 22 | 1.7 | 0 | 0.0071 | 8.0419 |   | 32.52 | 3.504 | 83.5415 | 58.4587 | 58.4587 | 0 | 73 | 41.6009 | 37.9697 |

… (281 more rows and more columns in the original file)

(2 charts on this sheet)

… (14 more sheets in the original file: Juniper, Linden, Catalpa as found, Basswood as found, C3 start hour, Electrical, Options, Emails checked, Other calcs, Check 24 Jan, Sensitivity, Work and site checks, BAS winter, BAS summer)

## RB\_Determination\_Memo\_WO26-1163.docx

[Open the file](output/RB_Determination_Memo_WO26-1163.docx) · Word document, 131 KB

**To** Terry Lockhart, Vice President, Facilities and Real Estate

**From** Geothermal technician, Central Maintenance

**Copies** Glenda Marshall, Dennis Webb, Linh Matthews

**Date** 27 April 2026

**Subject** Auxiliary and emergency heating and cooling, Rouge Bend residences (WO 26-1163)

#### What I found

**The largest gap is heat during a power outage, and all eight residences have it.** None has any heat when utility power fails. In the planning cold (COLD-100, down to −17°F) each would fall below 65°F within 4 to 7 hours, and to between 30 and 46°F after a day. The answer is to put the heat pumps already in each house on its generator. No larger generator is needed.

**With power on, three residences fall short: Elmwood, Juniper and Dogwood.** Elmwood is also short of cooling. At Juniper and Catalpa, one failed loop pump stops all the heat.

**Two faults should be repaired now, whatever is decided on capital:** a weak heat pump at Basswood and thin antifreeze at Hawthorn.

**For the May capital list, I ask you to approve:**

- Both heat pumps connected to the generator at all eight residences.

- One separate heating and cooling unit for the west addition at Elmwood.

- A 4.8 kW heater in each heat pump at Juniper and Dogwood, interlocked so that one runs at a time.

- A standby loop pump at Juniper and Catalpa.

No residence needs a 10 or 15 kW heater added.

**Figure 1. Lowest space temperature in each residence, today and after the work**

(picture)

#### Determination for each residence and condition

**Table 1. Determinations under ENV-014, section 5.1, with the temperature reached today**

| **Residence** | **Condition 1: cold, power on (71°F or above)**      | **Condition 1: heat, power on (77°F or below)**      | **Condition 2: worst single failure, 8 hours (65°F or above)** | **Condition 3: no utility power, 24 hours (65°F or above)** |
|---------------|------------------------------------------------------|------------------------------------------------------|----------------------------------------------------------------|-------------------------------------------------------------|
| **Alder**     | Not required (73°F)                                  | Not required (75°F)                                  | Not required (68°F)                                            | **Required, existing provision not adequate** (44°F)        |
| **Basswood**  | Not required (73°F)                                  | Not required (75°F)                                  | Not required (68°F)                                            | **Required, existing provision not adequate** (44°F)        |
| **Catalpa**   | Not required (73°F)                                  | Not required (75°F)                                  | **Required, existing provision not adequate** (62°F)           | **Required, existing provision not adequate** (46°F)        |
| **Dogwood**   | **Required, existing provision not adequate** (69°F) | Not required (75°F)                                  | **Required, existing provision not adequate** (65.1°F)\*       | **Required, existing provision not adequate** (40°F)        |
| **Elmwood**   | **Required, existing provision not adequate** (69°F) | **Required, existing provision not adequate** (78°F) | **Required, existing provision not adequate** (62°F)           | **Required, existing provision not adequate** (30°F)        |
| **Hawthorn**  | Not required (73°F)                                  | Not required (75°F)                                  | Required, existing provision adequate (69°F)                   | **Required, existing provision not adequate** (44°F)        |
| **Juniper**   | **Required, existing provision not adequate** (67°F) | Not required (75°F)                                  | **Required, existing provision not adequate** (58°F)           | **Required, existing provision not adequate** (38°F)        |
| **Linden**    | Not required (73°F)                                  | Not required (75°F)                                  | Not required (68°F)                                            | **Required, existing provision not adequate** (43°F)        |

\*Dogwood calculates at 65.1°F in Condition 2. My figures can be out by about half a degree, so I have treated it as not met. Basswood and Hawthorn are judged with their repairs made, and Catalpa with the repair of 12 February. Conditions 2 and 3 are for heating only (ENV-014 3.4).

The worst single failure is the shared loop pump at Catalpa, Hawthorn and Juniper, and one heat pump at Alder, Basswood, Dogwood and Linden. At Elmwood it is the blower of heat pump HP-1, which also takes out the larger heater.

#### What is to be done, and the output required

**Table 2. Work and output for Conditions 1 and 2**

| **Residence**     | **To be provided**                                                                                                                                                                | **Least output by calculation**                                                                                                      | **Why**                                                                                                                                        |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **Elmwood**       | One separate unit for the west addition: **30 MBtu/h (8.8 kW) of heat at −17°F** and **18 MBtu/h (5.3 kW) of sensible cooling at 101°F**. Not fed from the present loop or ducts. | Cooling: 10 MBtu/h (2.9 kW). Heat, beyond the heaters in place: 4 MBtu/h (1.3 kW) in Condition 1; 24 MBtu/h (7.0 kW) in Condition 2. | The 2021 addition was hung on the old units. One new unit answers cold, heat and failure together; larger heaters would do nothing for summer. |
| **Juniper**       | Standby loop pump, 30 gpm, automatic start. **4.8 kW (16.4 MBtu/h) heater in each heat pump**, one at a time.                                                                     | Condition 1: 5.5 MBtu/h (1.6 kW) to stay at 71°F; 16 MBtu/h (4.7 kW) to hold 73°F. Condition 2 by heater alone: 44 MBtu/h (13 kW).   | One pump serves both units. A 13 kW heater would overload the 200 A service, so the standby pump is preferred.                                 |
| **Dogwood**       | **4.8 kW (16.4 MBtu/h) heater in each heat pump**, one at a time.                                                                                                                 | Condition 1: 2.9 MBtu/h (0.8 kW) to stay at 71°F; 13 MBtu/h (3.8 kW) to hold 73°F.                                                   | Two of six ground loop circuits were abandoned in 2025, so the loop runs colder. Heaters are quicker and surer than new bores.                 |
| **Catalpa**       | Standby loop pump, 24 gpm, automatic start.                                                                                                                                       | By heater instead: 16 MBtu/h (4.7 kW).                                                                                               | One pump serves both units; it failed in December 2024. A standby pump keeps a heat pump running with margin.                                  |
| **Basswood**      | Repair heat pump HP-2. No added output.                                                                                                                                           | None                                                                                                                                 | HP-2 gives about 60 percent of the heat HP-1 gives. Unrepaired, the house would meet Condition 2 only just (65.4°F).                           |
| **Hawthorn**      | Restore antifreeze to 15°F protection. No added output.                                                                                                                           | None: the 14.4 kW in place covers the 7.3 kW needed if its one loop pump fails.                                                      | Protected only to 25°F since the November leak. In COLD-100 water would leave the units near 23°F and could freeze them.                       |
| **Alder, Linden** | Nothing for Conditions 1 and 2.                                                                                                                                                   | None                                                                                                                                 | Both hold with margin.                                                                                                                         |

**Table 3. Condition 3: heat needed and generator load, both heat pumps running**

| **Residence** | **Steady heat needed, MBtu/h (kW)** | **Heat available, MBtu/h (kW)** | **Lowest temperature after the work** | **Lowest with a 10 kW heater on the generator instead** | **Generator load, kW, of natural gas rating** |
|---------------|-------------------------------------|---------------------------------|---------------------------------------|---------------------------------------------------------|-----------------------------------------------|
| **Alder**     | 48 (14.1)                           | 86 (25)                         | 73°F                                  | 58°F                                                    | 17.6 of 19.5                                  |
| **Basswood**  | 51 (14.9)                           | 85 (25)                         | 73°F                                  | 58°F                                                    | 18.2 of 19.5                                  |
| **Catalpa**   | 38 (11.1)                           | 69 (20)                         | 73°F                                  | 62°F                                                    | 15.3 of 18                                    |
| **Dogwood**   | 62 (18.3)                           | 75 (22)                         | 71°F                                  | 53°F                                                    | 18.8 of 19.5                                  |
| **Elmwood**   | 115 (33.6)                          | 132 (39)                        | 70°F                                  | 38°F                                                    | 30.8 of 36                                    |
| **Hawthorn**  | 51 (14.9)                           | 77 (23)                         | 73°F                                  | 58°F                                                    | 18.3 of 19.5                                  |
| **Juniper**   | 71 (20.7)                           | 82 (24)                         | 70°F                                  | 50°F                                                    | 18.6 of 19.5                                  |
| **Linden**    | 41 (12.1)                           | 68 (20)                         | 73°F                                  | 61°F                                                    | 17.0 of 19.5                                  |

Each compressor needs a soft starter, and the two must start at least 60 seconds apart. Elmwood also needs its two existing heaters on the generator, with the kitchen range circuit held off while they run (35.5 kW if it is not). The new west unit stays off the generator. Linden needs dryer DR-2 (4.9 kW) taken off the generator. I prefer heat pumps to heaters here because they give more than twice the heat for less generator load.

#### Where I agree and disagree with Ms. Pierce

- **Elmwood: agree.** The west rooms are short of heat and cooling. The 15 kW of heaters there delivers only 10.8 kW, because the building has 208 volt power.

- **Basswood: agree with the complaint, not the 15 kW heater.** The east suites are cool because HP-2 is weak. Repair it and no added heat is needed.

- **Catalpa: disagree.** The house is not undersized. Its ventilation heat-recovery wheel had stopped, probably for most of the winter, and was repaired on 12 February. The need is a standby pump, not a heater.

- **Linden: agree that it needs heat in an outage, not that it needs a larger generator.** Moving one dryer frees enough capacity.

- **Leaving Alder, Dogwood, Hawthorn and Juniper alone: disagree.** All four lose heat in an outage, and Dogwood and Juniper are short in COLD-100. Dogwood held setpoint this winter, but the low was only −2°F and its loop had already fallen to 27°F.

- **A 15 kW heater everywhere: disagree.** It does not fit the units at Catalpa and Linden or the electrical service at Juniper. One written procedure for all houses is still a good aim.

#### Where I agree and disagree with Mr. Chavez

- **Agree:** Dogwood, Elmwood and Juniper are short on heat; Hawthorn's heaters are enough for a failure; heaters start more easily than compressors.

- **Every house is a little short: disagree.** Measured this January, the other five have enough with the repairs made. He used 2017 losses, which leave out the Elmwood addition, and certified ratings rather than site output. Where Dogwood and Juniper are short, 4.8 kW is enough; a 10 kW kit would overload the service at Juniper.

- **Heaters on the generators: disagree.** A 10 kW heater would leave every house below 65°F (Table 3). It would also overload every set but Elmwood's once its blower is counted. The set sizes he quotes are propane ratings; on our natural gas they are 18, 19.5 and 36 kW.

- **Two heat pumps mean redundancy: disagree for Catalpa, Hawthorn and Juniper.** One loop pump serves both units there.

#### Order of work

Repairs come first, then Elmwood cooling before the late July heat, then winter work broadly in order of how cold each house would get.

| **Finish by (2026)**      | **Residence**                                    | **Work**                                                               | **Lead**       |
|---------------------------|--------------------------------------------------|------------------------------------------------------------------------|----------------|
| **Fri 8 May**             | Linden                                           | Dryer DR-2 off the generator.                                          | Webb           |
| **Fri 15 May**            | Hawthorn                                         | Antifreeze restored (about 40 gal of methanol; measure before dosing). | Matthews       |
| **Fri 22 May**            | Basswood                                         | HP-2 diagnosed and repaired; by 19 June if major parts are needed.     | Matthews       |
| **Fri 29 May**            | All                                              | Site checks below completed.                                           | Webb, Matthews |
| **Fri 17 July**           | Elmwood                                          | West unit in service. This is tight; until then keep the blinds down.  | Matthews, Webb |
| **Fri 28 Aug, 11 Sept**   | Juniper, then Catalpa                            | Standby loop pumps.                                                    | Matthews       |
| **Fri 18, 25 Sept**       | Juniper, then Dogwood                            | 4.8 kW heaters, locked out when on generator.                          | Webb           |
| **Fri 2, 9, 16 Oct**      | Elmwood, Juniper, Dogwood                        | Heat pumps on generator, one house a week.                             | Webb           |
| **Fri 23, 30 Oct, 6 Nov** | Hawthorn and Basswood; Linden and Alder; Catalpa | Heat pumps on generator.                                               | Webb           |
| **Fri 20 Nov**            | All                                              | Two-hour test with utility power off at all eight houses together.     | Webb, Matthews |

**If the list has to be cut,** keep this order: generator connections; the Elmwood unit; Juniper pump and heaters; Catalpa pump; Dogwood heaters. The generator connections close a gap at every house.

#### What can only be settled on site

None of these should hold up your decision; they decide how the work is fitted. The full list is in the workbook.

- **Gas supply.** All eight generators together could draw about 2,800 cu ft/h at full load. In January they ran at about half load. If the gas service is short, piping work joins the generator job.

- **Transfer switches.** Confirm ratings, and whether heat pumps may share a switch with life-safety loads or need their own. Prove the second compressor start by test.

- **Catalpa.** Check the trend since 12 February. If heat loss has not dropped to about Linden's, Catalpa also needs a 4.8 kW heater.

- **Juniper and Elmwood electrical services.** Both are close to their limits; confirm before equipment is ordered.

**How sure I am.** The results rest on each house's own January and July records, not the 2017 estimates. The method reproduces the lowest temperature of the 24 January outage within half a degree in every house. If heat loss were 5 percent higher than measured, no "not required" above would change. The tightest finished result is Elmwood after a failure, at 66°F; the same 5 percent would bring it just under 65°F.
