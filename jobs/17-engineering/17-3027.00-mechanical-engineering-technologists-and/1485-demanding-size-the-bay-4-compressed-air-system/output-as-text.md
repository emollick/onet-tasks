# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CAS-2601\_Capacity\_Calculation.xlsx

[Open the file](output/CAS-2601_Capacity_Calculation.xlsx) · Excel workbook, 986 KB

**Sheet: Summary**

| CAS-2601 Compressed air system: capacity summary |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every figure on this sheet is a formula. Change the yellow cells on the Inputs sheet and this sheet follows. |   |   |   |   |   |   |   |   |
| Design demand |   |   |   |   |   |   |   |   |
|   | Item | Value | Unit |   |   |   |   |   |
|   | Existing production (FT-1, no blowdown, no AC-1, no DD-1 purge) | 296.035 | scfm |   |   |   |   |   |
|   | New Bay 4 users and both blast operators | 165.9 | scfm |   |   |   |   |   |
|   | Blast nozzles, BB-1 and BB-2, worn bores | 302.104 | scfm |   |   |   |   |   |
|   | Growth | 76.4039 | scfm |   |   |   |   |   |
|   | Autoclave charging | 354.297 | scfm |   |   |   |   |   |
|   | -40 °F dryer purge | 0 | scfm |   |   |   |   |   |
|   | Design demand | 1194.74 | scfm |   |   |   |   |   |
|   | If 3.4 were kept as written | 1549.04 | scfm |   |   |   |   |   |
| Equipment capacity schedule |   |   |   |   |   |   |   |   |
| Tag | Duty | Required | Unit | Selected | At our conditions | Margin | Check | Basis |
| AC-101 | Runs. Lead and trim, variable speed | 768.43 | scfm | RV-200, 125 psig | 793.159 | 0.0322 | OK | Trim rule, or demand less AC-102 if larger |
| AC-102 | Runs when AC-101 nears full speed | 597.37 | scfm | RS-150, 125 psig | 614.744 | 0.0291 | OK | Half the demand. The pair carries it all if AC-101 is out |
| AC-103 | Standby. Locked out while two run | 597.37 | scfm | RS-150, 125 psig | 614.744 | 0.0291 | OK | Half the demand. The pair carries it all if AC-101 is out |
|   | Any one machine out, worst case | 1194.74 | scfm | Two smaller machines | 1229.49 | 0.0291 | OK | 3.6 |
|   | Normal pair, AC-101 + AC-102 | 1194.74 | scfm |   | 1407.9 | 0.1784 | OK |   |
| WR-101 | Wet receiver | 858 | gal | 1,060 gal | 1060 | 0.2354 | OK | 1 gal per acfm of trim machine |
| PF-101 | Pre-filter, 1 micron | 1194.74 | scfm | FP-1250 | 1304.17 | 0.0916 | OK | At 105 psig |
| RD-101 | Main dryer, +38 °F | 1194.74 | scfm | RD-2000 | 1311.38 | 0.0976 | OK | 120 °F inlet, 105 °F room, 105 psig |
| AF-101 | After-filter, 0.01 ppm oil | 1194.74 | scfm | FC-1250 | 1304.17 | 0.0916 | OK | At 105 psig |
| DD-101 | -40 °F branch dryer | 270.93 | scfm | BP-500 | 522.5 | 0.9285 | OK | Delivered flow, after purge |
| DR-101 | Dry receiver | 3534.18 | gal | 3,800 gal | 3800 | 0.0752 | OK | 30 s trip ride-through above 95 psig at AC-2 |
| SF-101 | Room supply fan, outdoor air | 33523 | cfm | By mechanical contract | 35000 | 0.0441 | OK | Package exhaust ducted outdoors |
| LT-1 | Booster at the leak-check station | 6 | scfm | MB-15 | 10 | 0.6667 | OK | 130 psig needed, 150 psig available |
| Other checks |   |   |   |   |   |   |   |   |
|   | Item | Value | Unit | Limit |   |   | Check | Basis |
|   | Compressor room running amps | 475 | A | 480 |   |   | OK | File 08. Two compressors plus everything else |
|   | Pressure at the AC-2 drop, normal | 104.44 | psig | 95 |   |   | OK | 3.1 |
|   | Pressure at the AC-2 drop, lowest after a trip | 95.6604 | psig | 95 |   |   | OK | 3.1 and 3.6 |
|   | Compressor discharge pressure needed | 119.5 | psig | 120 |   |   | OK | Limit is class less the 5 psi band |
|   | Compressor room rise above outdoors | 5.4327 | °F | 10 |   |   | OK | Design basis, section 2 |
|   | Leading thermocouple when CP-85 reaches pressure | 168 | °F | 180 |   |   | OK | BSP-114 step 8, at 3.5 °F/min |
|   | Spare time in each autoclave slot | 77 | min | 0 |   |   | OK | Two loads a day, 6 h 15 min slots |
|   | Trim machine / largest base step | 1.2902 |   | 1.25 |   |   | OK | Energy code, 120.6(e)1A. Confirm text |
|   | Overall | ALL OK |   |   |   |   |   |   |
|   | Dominguez DAE-25-1188, place as offered? | NO |   |   |   |   |   |   |
|   | Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Date: \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |
|   | Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Date: \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |
|   | Approved by: K. Hanson, P.E. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Date: \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells are the only cells to change (plus the yellow cells in the User list and Run log tables). scfm = 14.5 psia, 68 °F, 0% RH unless stated. |   |   |   |   |   |
| Input | Value | Unit | Source | Note | Name in formulas |
| 1  Site and reference conditions |   |   |   |   |   |
| Barometric pressure | 14.67 | psia | File 01, section 2 |   | P\_baro |
| Outdoor summer design, dry bulb | 95 | °F | File 01, section 2 |   | T\_out |
| Coincident relative humidity | 0.4 | fraction | File 01, section 2 |   | RH\_out |
| Compressor room rise above outdoors, limit | 10 | °F | File 01, section 2 | Compressor capacity is worked at this limit, so intake air is 105 °F | dT\_room |
| Reference pressure for scfm | 14.5 | psia | File 01, section 2; file 07, note 1 |   | P\_std |
| Reference temperature for scfm | 68 | °F | File 01, section 2; file 07, note 1 |   | T\_std |
| FT-1 reference pressure | 14.7 | psia | File 09 | FT-1 is not on the project reference. Convert before use | P\_ft |
| FT-1 reference temperature | 60 | °F | File 09 |   | T\_ft |
| 2  Design rules from the design basis |   |   |   |   |   |
| Sequencer set point at dry receiver DR-101 | 105 | psig | File 01, 3.1 |   | P\_set |
| Minimum at the AC-2 drop, any time | 95 | psig | File 01, 3.1 |   | P\_min |
| Growth on production demand | 0.1 | fraction | File 01, 3.3 | Not applied to autoclave charging or dryer purge | growth |
| Compressor room running limit | 480 | A | File 08 | 600 A breaker at 80%. Covers everything in the room | A\_lim |
| 3  Existing demand, FT-1 trend |   |   |   |   |   |
| Bay 3 drain blowdown, first minute excluded | 2025-12-11 10:04 | date/time | File 03 trend; file 09 | Not production. Trend steps up at 10:04 | bd\_start |
| Bay 3 drain blowdown, last minute excluded | 2025-12-11 10:21 | date/time | File 03 trend; file 09 | Trend is back to normal at 10:22 | bd\_end |
| Existing dryer DD-1 nameplate | 400 | scfm | File 09 | Removed with DD-1 | dd1\_rated |
| DD-1 purge, share of nameplate | 0.15 | fraction | ASSUMPTION. File 07, section 4 (HL heatless) | DD-1 has no purge data. Runs 24/7 and is inside the FT-1 reading, so it comes off | dd1\_purge |
| 4  Autoclaves |   |   |   |   |   |
| AC-1 shell inside diameter | 66 | in | File 04, section 1 |   | ac1\_D |
| AC-1 shell length, tangent to tangent | 14 | ft | File 04, section 1 |   | ac1\_L |
| AC-1 internals | 22 | ft³ | File 04, section 1 |   | ac1\_int |
| AC-1 tooling and parts, smallest load | 0 | ft³ | ASSUMPTION. Not given for AC-1 | Zero is the conservative end. Checked against the trend on the Autoclaves sheet | ac1\_tool |
| AC-2 shell inside diameter | 110 | in | File 04, section 1 |   | ac2\_D |
| AC-2 shell length, tangent to tangent | 24.5 | ft | File 04, section 1 |   | ac2\_L |
| AC-2 internals | 95 | ft³ | File 04, section 1 |   | ac2\_int |
| AC-2 tooling and parts, smallest load | 15 | ft³ | File 04, under the elevation | Light tool means more air to charge. Range 15 to 110 ft³ | ac2\_tool |
| Vessel gas temperature while charging | 70 | °F | File 04, BSP-114 step 1 |   | T\_gas |
| AC-1 pressurizing rate | 2.5 | psi/min | DEPARTURE from file 01, 3.4 | Design basis is 5. BSP-114 allows 1.5 to 5 | ac1\_rate |
| AC-2 pressurizing rate | 2.5 | psi/min | DEPARTURE from file 01, 3.4 | Design basis is 5. BSP-114 allows 1.5 to 5 | ac2\_rate |
| Can both autoclaves charge at the same time? | Yes | Yes / No | File 01, 3.4 | No = start permissive holds one until the other is at pressure | both |
| Pressure at which heat-up may start | 15 | psig | File 04, BSP-114 step 6 |   | P\_heat |
| Cure pressure, CP-85 | 85 | psig | File 04, BSP-114 step 3 |   | P\_cure |
| Heat-up rate, set point | 3 | °F/min | File 04, BSP-114 step 7 |   | HR\_set |
| Heat-up rate, highest allowed | 3.5 | °F/min | File 04, BSP-114 step 7 |   | HR\_max |
| Full pressure must be on before | 180 | °F | File 04, BSP-114 step 8 | Leading thermocouple. A miss scraps the load | T\_gel |
| Lowest pressurizing rate allowed | 1.5 | psi/min | File 04, BSP-114 step 4 |   | rate\_lo |
| Highest pressurizing rate allowed | 5 | psi/min | File 04, BSP-114 step 4 |   | rate\_hi |
| CP-85, pressurize start to door open, at 5 psi/min | 250 | min | File 04, note e | 4 h 10 min | t\_cp85 |
| Unload and clean | 45 | min | File 04, note e |   | t\_unload |
| Planned slot, pressurize start to ready | 375 | min | File 05, plan sheet | 06:15 to 12:30 | t\_slot |
| 5  Blast rooms |   |   |   |   |   |
| Pressure at the nozzle | 60 | psig | File 10 |   | P\_noz |
| BB-1 nozzle bore, new (No. 5) | 0.3125 | in | Files 02 and 10 |   | bb1\_bore |
| BB-2 nozzle bore, new (No. 6) | 0.375 | in | Files 02 and 10 |   | bb2\_bore |
| Bore wear at discard | 0.0625 | in | File 10 | Size on the worn bore. Enter 0 for new nozzles | wear |
| Nozzle discharge coefficient, abrasive flowing | 0.83 | - | ASSUMPTION. Trade nozzle charts | Reproduces the usual charts (No. 6 at 60 psig, about 126 cfm). Air alone, no abrasive, would be about 0.97. See Options | Cd |
| Air temperature at the nozzle | 70 | °F | ASSUMPTION. Shop temperature |   | T\_noz |
| Trigger time in the worst 15 minutes | 1 | fraction | File 10 | Panels run 25 to 30 min, trigger down | blast\_duty |
| Breathing air per blast operator | 15 | scfm | File 11 | One operator a room. No diversity | hood |
| Blast operators on plant air (BB-1 and BB-2) | 2 | each | File 11 | BB-1 comes off the bottle cart, so it is new load | n\_hood |
| 6  Compressors |   |   |   |   |   |
| Compressor pressure class | 125 | psig | Selection | Checked on the Compressors sheet | cls |
| AC-101, lead and trim machine | RV-200 | model | Selection |   | m\_101 |
| AC-102, second machine | RS-150 | model | Selection |   | m\_102 |
| AC-103, standby machine | RS-150 | model | Selection | AC-102 and AC-103 swap roles | m\_103 |

… (34 more rows in the original file)

**Sheet: Demand**

| Design demand, highest coincident 15 minutes |   |   |   |
|---|---|---|---|
| All in project scfm. |   |   |   |
| Item | Value | Unit | How |
| Existing production |   |   |   |
| Highest 15-min average, everything FT-1 saw | 601.581 | scfm | Thursday blowdown. Not production |
| Highest 15-min average, no blowdown and no AC-1 charging | 356.035 | scfm | Trend\_FT1, production-only column |
| 15 minutes ending | 2025-12-10 14:00 |   |   |
| Less DD-1 purge, goes away with DD-1 | -60 | scfm | 400 x 15%. Runs around the clock |
| Existing production | 296.035 | scfm | Includes the three lines moving to Bay 4 |
| Added production |   |   |   |
| New Bay 4 users, +38 °F air | 93.6 | scfm | User\_list |
| New Bay 4 users, -40 °F air | 42.3 | scfm | User\_list |
| Blast operators, BB-1 and BB-2 | 30 | scfm | File 11 |
| Blast nozzles, BB-1 and BB-2 | 302.104 | scfm | Blast, worn bores, both at once |
| Production before growth | 764.039 | scfm |   |
| Growth | 76.4039 | scfm | 10%, on production only |
| Not subject to growth |   |   |   |
| Autoclave charging | 354.297 | scfm | Autoclaves |
| DD-101 purge | 0 | scfm | 15% of rated for HL, none for BP |
| Design demand |   |   |   |
| DESIGN DEMAND at selected autoclave rates | 1194.74 | scfm | Compressors, RD-101, PF-101, AF-101 |
| Demand with 3.4 as written (5 psi/min, both at once) | 1549.04 | scfm | For comparison |
| -40 °F branch, DD-101 |   |   |   |
| Existing -40 °F users | 174 | scfm | From the user list. FT-1 cannot separate them |
| New Bay 4 -40 °F users and both blast operators | 72.3 | scfm |   |
| Dry air to deliver, with growth | 270.93 | scfm | Hoods at 100%, no diversity |
| Cross-check on existing demand |   |   |   |
| User list, busy 15 min, plus DD-1 purge | 580.936 | scfm | Before leaks |
| FT-1 production peak / list | 0.6129 |   | Below 100%: list users do not all peak together. FT-1 governs (3.3) |
| Sunday average, nobody in the building | 143.417 | scfm | Purge, leaks and always-on users |

**Sheet: Compressors**

| Compressor selection |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Catalog acfm is converted to project scfm at the compressor room limit. |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |   |   |
| acfm to scfm at our intake |   |   |   |   |   |   |   |   |   |
| Intake air temperature | 105 | °F | Outdoor + room rise |   |   |   |   |   |   |
| Water vapor pressure at intake | 0.3259 | psia | Outdoor moisture, unchanged in the room |   |   |   |   |   |   |
| scfm per acfm | 0.9244 |   | Dry air only |   |   |   |   |   |   |
| Pressure class |   |   |   |   |   |   |   |   |   |
| Losses, compressor to DR-101, filters at change-out | 14.5 | psi | 5 + 5 + 3.5 + room piping |   |   |   |   |   |   |
| Discharge pressure needed | 119.5 | psig |   |   |   |   |   |   |   |
| Lowest discharge pressure, selected class | 120 | psig | Class less the load/unload band |   |   |   |   |   |   |
| Class check | OK |   | 110 psig class gives only 105 psig, 100 psig class gives 95 psig |   |   |   |   |   |   |
| Selected machines |   |   |   |   |   |   |   |   |   |
| Tag and duty | Model | acfm | scfm | Amps | kW | Cooling air, cfm |   |   |   |
| AC-101, lead, variable speed | RV-200 | 858 | 793.159 | 240 | 181.5 | 18200 |   |   |   |
| AC-102, runs with AC-101 on high demand | RS-150 | 665 | 614.744 | 183 | 134.5 | 13800 |   |   |   |
| AC-103, standby, locked out with two running | RS-150 | 665 | 614.744 | 183 | 134.5 | 13800 |   |   |   |
| Checks |   |   |   |   |   |   |   |   |   |
| Capacity with the worst machine out | 1229.49 | scfm | Two smaller machines (3.6) |   |   |   |   |   |   |
| Margin, one machine out | 0.0291 |   |   |   |   |   |   |   |   |
| Capacity, normal pair AC-101 + AC-102 | 1407.9 | scfm |   |   |   |   |   |   |   |
| Margin, normal pair | 0.1784 |   |   |   |   |   |   |   |   |
| Trim machine / largest base step | 1.2902 |   | Needs 1.25. Energy code, 120.6(e)1A |   |   |   |   |   |   |
| Trim check | OK |   |   |   |   |   |   |   |   |
| Control gap | None |   | AC-102 loaded + AC-101 at minimum speed is no more than AC-101 alone at full speed |   |   |   |   |   |   |
| Largest amps, any two machines | 423 | A | Interlock keeps the third off |   |   |   |   |   |   |
| Every three-machine set worth testing, at the selected class |   |   |   |   |   |   |   |   |   |
| All three pads used. Firm = the two weakest. Amps = the two heaviest plus dryers, fan and controls. |   |   |   |   |   |   |   |   |   |
| Set | Machine 1 | Machine 2 | Machine 3 | Firm, scfm | Covers demand? | Room amps, worst pair | Inside limit? | Trim rule? | Result |
| RV-150 + RS-150 + RS-150 | RV-150 | RS-150 | RS-150 | 1211 | Yes | 423 | Yes | No | Fails |
| RS-150 + RS-150 + RS-150 | RS-150 | RS-150 | RS-150 | 1229.49 | Yes | 418 | Yes | No | Fails |
| RV-150 + RV-150 + RV-150 | RV-150 | RV-150 | RV-150 | 1192.51 | No | 428 | Yes | Yes | Fails |
| RV-200 + RS-150 + RS-150 | RV-200 | RS-150 | RS-150 | 1229.49 | Yes | 475 | Yes | Yes | Works |
| RV-200 + RV-150 + RV-150 | RV-200 | RV-150 | RV-150 | 1192.51 | No | 480 | Yes | Yes | Fails |
| RS-200 + RS-150 + RS-150 | RS-200 | RS-150 | RS-150 | 1229.49 | Yes | 479 | Yes | No | Fails |
| RV-200 + RS-200 + RS-150 | RV-200 | RS-200 | RS-150 | 1407.9 | Yes | 536 | No | No | Fails |
| RV-200 + RV-200 + RS-150 | RV-200 | RV-200 | RS-150 | 1407.9 | Yes | 532 | No | Yes | Fails |
| RV-200 + RV-200 + RV-200 | RV-200 | RV-200 | RV-200 | 1586.32 | Yes | 532 | No | Yes | Fails |
| RV-200 + RS-200 + RS-200 | RV-200 | RS-200 | RS-200 | 1608.5 | Yes | 540 | No | No | Fails |
| Why 5 psi/min cannot be bought: two 200 hp machines draw 480 to 488 A before any dryer or fan. Only one 200 hp machine is possible, so the firm pair is always two 150 hp machines. |   |   |   |   |   |   |   |   |   |

**Sheet: Treatment**

| Dryers and filters |   |   |   |
|---|---|---|---|
| Rated flow corrected to our conditions. All worked at the 105 psig set point, which is the lowest pressure in normal running. |   |   |   |
| Item | Value | Unit | How |
| RD-101 main dryer |   |   |   |
| Inlet air temperature | 120 | °F | Room + 15 °F (file 07, note 3) |
| Inlet temperature factor | 0.68 |   | File 07, section 3 |
| Inlet pressure factor | 1.015 |   | Straight line between table points |
| Ambient factor | 0.95 |   | At the room limit |
| Catalog rating needed | 1822.11 | scfm | Design demand / factors |
| Smallest model that works | RD-2000 |   | Follows the inputs |
| Capacity of selected model at our conditions | 1311.38 | scfm |   |
| Margin | 0.0976 |   |   |
| PF-101 pre-filter and AF-101 after-filter |   |   |   |
| Pressure factor | 1.0433 |   | File 07, section 6 |
| Catalog rating needed | 1145.12 | scfm |   |
| Smallest size that works | 1250 |   |   |
| PF-101 capacity at our conditions | 1304.17 | scfm |   |
| PF-101 margin | 0.0916 |   |   |
| AF-101 capacity at our conditions | 1304.17 | scfm |   |
| AF-101 margin | 0.0916 |   |   |
| DD-101 -40 °F dryer, on the branch only |   |   |   |
| Inlet air temperature | 100 | °F | RD-101 outlet. This is why DD-101 sits after RD-101 |
| Inlet temperature factor | 1 |   | File 07, section 4 |
| Inlet pressure factor | 1.045 |   |   |
| Dry air delivered by selected model | 522.5 | scfm | Inlet capacity less purge |
| Margin | 0.9285 |   | BP-500 is the smallest blower-purge unit made |
| Smallest heatless (HL) model that would work | HL-350 |   | Alternative considered |
| Plant air that HL model would burn as purge | 52.5 | scfm | Around the clock |
| Margin on compressors with that HL model | -0.0142 |   | Negative = cannot be used at the selected autoclave rates |

**Sheet: Receivers\_Piping**

| Receivers and pressure at the AC-2 drop |   |   |   |   |   |
|---|---|---|---|---|---|
| Losses by Darcy-Weisbach, friction factor by Swamee-Jain, air at the 95 psig minimum so the result is on the high side. |   |   |   |   |   |
| Pipe losses, Phase 1 sizes (M-201) |   |   |   |   |   |
| Item | M1, 6 in | M2, 4 in | M3, 3 in | D1, 2 in | Unit |
| Inside diameter (M-201) | 6.065 | 4.026 | 3.068 | 1.985 | in |
| Straight run (M-201) | 210 | 365 | 60 | 540 | ft |
| Fittings, equivalent (M-201) | 84 | 92 | 38 | 60 | ft |
| Roughness | 0.0001 | 0.0001 | 0.0001 | 0 | ft |
| Flow | 923.809 | 638.592 | 306.883 | 270.93 | scfm |
| Air density | 0.5289 | 0.5289 | 0.5289 | 0.5289 | lb/ft³ |
| Velocity | 10.762 | 16.8829 | 13.9712 | 29.4651 | ft/s |
| Reynolds number | 224758 | 234053 | 147598 | 201400 |   |
| Friction factor | 0.0175 | 0.0184 | 0.0199 | 0.0158 |   |
| Pressure loss | 0.0675 | 0.4074 | 0.0851 | 2.8376 | psi |
| Loss, DR-101 to the AC-2 drop | 0.5599 | psi | M1 + M2 + M3 |   |   |
| Normal pressure at the AC-2 drop | 104.44 | psig | Must not go below 95 |   |   |
| DR-101: ride through a trip until the standby is at full delivery |   |   |   |   |   |
| Shortfall while the standby starts | 579.995 | scfm | Design demand less the smaller machine still running |   |   |
| Time without the tripped machine | 30 | s | 10 s to call + 20 s to full delivery |   |   |
| Pressure we can give up at DR-101 | 9.4401 | psi | 105 - 95 - pipe loss |   |   |
| DR-101 volume needed | 3534.18 | gal | Shortfall x time x 14.5 / pressure drop, at 100 °F |   |   |
| Smallest size that works | 3800 | gal | Follows the inputs |   |   |
| DR-101 margin, dry receiver alone | 0.0752 |   |   |   |   |
| Margin counting WR-101 as well | 0.3751 |   | WR-101 empties through the dryer at the same time. Not relied on |   |   |
| Lowest pressure at the AC-2 drop after a trip | 95.6604 | psig | Selected DR-101, WR-101 ignored |   |   |
| WR-101: wet receiver |   |   |   |   |   |
| WR-101 volume needed | 858 | gal | 1 gal per acfm of the trim machine, energy code storage rule |   |   |
| Smallest size that works | 1060 | gal | Follows the inputs |   |   |
| WR-101 margin | 0.2354 |   |   |   |   |
| Shortest load/unload cycle, AC-101 out of service | 82.4619 | s | Worst case at half load: 4 x stored air / machine capacity, both receivers |   |   |
| Cycle check | OK |   | 60 s or longer |   |   |

**Sheet: Vent\_Elec**

| Compressor room ventilation and running amps |   |   |   |
|---|---|---|---|
| Worst running pair: AC-101 and AC-102 at full load. |   |   |   |
| Item | Value | Unit | How |
| Outdoor air with the package exhaust ducted outdoors |   |   |   |
| Cooling air through the two running packages | 32000 | cfm | File 07. Leaves by duct, must be replaced |
| Compressor intake air | 1523 | cfm | Drawn from the room (design basis, section 2) |
| OUTDOOR AIR REQUIRED | 33523 | cfm | Replacement air governs, not heat |
| SF-101 margin | 0.0441 |   |   |
| Does that air hold the room temperature? |   |   |   |
| Package heat left in the room | 43127.7 | Btu/h | 4% of input (file 07, note 5) |
| RD-101 heat | 108000 | Btu/h | Condenser air stays in the room |
| DD-101 heat | 17000 | Btu/h |   |
| SF-101 motor heat | 19087.5 | Btu/h |   |
| Btu/h per cfm per °F | 1.028 |   | Air at 95 °F |
| Room rise above outdoors | 5.4327 | °F | Limit 10 °F |
| Outdoor air if the exhaust were not ducted | 118901 | cfm | Why ducting is needed |
| SF-101 brake horsepower | 6.8833 | hp | Must be under the motor size |
| Duct static limit | 0.25 in wc |   | File 07, note 5. A booster fan would need amps we do not have |
| Running amps at 460 V |   |   |   |
| Two heaviest compressors | 423 | A | Third locked out |
| RD-101 | 17 | A |   |
| DD-101 | 19 | A |   |
| SF-101 | 11 | A | Assumed fan |
| Controls, drains, lights | 5 | A | Allowance |
| Everything except compressors | 52 | A |   |
| TOTAL RUNNING AMPS | 475 | A |   |
| Room left under the limit | 5 | A | File 08 |
| Running amps with AC-101 out of service | 418 | A |   |
| If all three ever ran | 658 | A | Over the limit and the breaker duty. Hardwired interlock required |

**Sheet: Autoclaves**

| Autoclave charging |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Constant ramp, gas at load temperature. Air vented during heat-up is ignored, which is conservative. |   |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |   |
| Free volume and charging flow |   |   |   |   |   |   |   |   |
| AC-1 free volume | 354.173 | ft³ | Shell + two 2:1 ellipsoidal heads (πD³/24 each) - internals - tooling |   |   |   |   |   |
| AC-2 free volume | 1708.54 | ft³ | Same |   |   |   |   |   |
| AC-1 air per 1 psi/min | 24.3335 | scfm | Volume / 14.5 x temperature ratio |   |   |   |   |   |
| AC-2 air per 1 psi/min | 117.385 | scfm | Same |   |   |   |   |   |
| AC-1 charging flow at the selected rate | 60.8337 | scfm |   |   |   |   |   |   |
| AC-2 charging flow at the selected rate | 293.463 | scfm |   |   |   |   |   |   |
| AC-1 at 5 psi/min (design basis) | 121.668 | scfm | For comparison |   |   |   |   |   |
| AC-2 at 5 psi/min (design basis) | 586.926 | scfm | For comparison |   |   |   |   |   |
| Charging flow in the design demand | 354.297 | scfm | Both together, or the larger if the start interlock is used |   |   |   |   |   |
| Does the selected rate stay inside BSP-114? (CP-85, AC-2) |   |   |   |   |   |   |   |   |
| Rate inside the allowed range, both vessels | OK |   | Step 4, 1.5 to 5 psi/min |   |   |   |   |   |
| Slower of the two rates | 2.5 | psi/min |   |   |   |   |   |   |
| Time to cure pressure | 34 | min | 85 psig / rate |   |   |   |   |   |
| Heat-up time before full pressure is on | 28 | min | Heat-up starts at 15 psig (step 6) |   |   |   |   |   |
| Leading thermocouple at full pressure, 3 °F/min set point | 154 | °F | Limit is 180 °F (step 8) |   |   |   |   |   |
| Leading thermocouple at full pressure, 3.5 °F/min worst case | 168 | °F | Limit is 180 °F (step 8) |   |   |   |   |   |
| Same, at 5 psi/min and 3 °F/min | 112 | °F | Where AC-1 runs today |   |   |   |   |   |
| Slowest rate that still meets step 8 at 3.5 °F/min | 2.2273 | psi/min | Do not set either PLC below this plus a margin |   |   |   |   |   |
| Warmest load start that still meets step 8 at 3.5 °F/min | 82 | °F | BSP-114 calls for 70 °F |   |   |   |   |   |
| Step 8 check | OK |   |   |   |   |   |   |   |
| Does the schedule still work? |   |   |   |   |   |   |   |   |
| Time added per load | 3 | min | Only the wait to 15 psig moves. Heat-up then overlaps the rest of the ramp |   |   |   |   |   |
| Time added if the shop waits for full pressure before heating | 17 | min | Worst case, not required by BSP-114 |   |   |   |   |   |
| Spare time in a 6 h 15 min slot | 77 | min | Plan for week of 4/20/2026, file 05 |   |   |   |   |   |
| Spare time, worst case | 63 | min | Two loads a day still fit either way |   |   |   |   |   |
| Check on the method: AC-1 at 5 psi/min, measured by FT-1 (run log, file 05) |   |   |   |   |   |   |   |   |
| Load | Recipe | Day | Parts | Pressurize start | At full pressure | Before, scfm | During, scfm | Step, scfm |
| 12-0841 | CP-85 | Mon | TR inner wall skins (2) | 2025-12-08 06:22 | 2025-12-08 06:39 | 258.07 | 392.988 | 119.889 |
| 12-0842 | CP-45 | Mon | Blocker door panels (6) | 2025-12-08 13:41 | 2025-12-08 13:50 | 340.937 | 467.004 | 130.339 |
| 12-0843 | CP-45 | Tue | Fan cowl core repair | 2025-12-09 06:17 | 2025-12-09 06:26 | 253.541 | 389.799 | 126.427 |
| 12-0844 | CP-85 | Tue | Pylon fairing laminates (3) | 2025-12-09 12:58 | 2025-12-09 13:15 | 320.143 | 453.481 | 131.176 |
| 12-0845 | CP-85 | Wed | TR inner wall skins (2) | 2025-12-10 06:31 | 2025-12-10 06:48 | 271.453 | 402.677 | 119.695 |
| 12-0846 | CP-45 | Wed | Acoustic panel bond, inlet | 2025-12-10 14:06 | 2025-12-10 14:15 | 354.113 | 447.903 | 117.826 |
| 12-0847 | CP-45 | Thu | Blocker door panels (6) | 2025-12-11 06:20 | 2025-12-11 06:29 | 252.306 | 394.603 | 128.143 |
| 12-0848 | CP-85 | Thu | Strake laminates (8) | 2025-12-11 13:12 | 2025-12-11 13:29 | 327.864 | 459.657 | 124.073 |
| 12-0849 | CP-85 | Fri | TR translating sleeve patch | 2025-12-12 06:19 | 2025-12-12 06:36 | 246.232 | 377.184 | 121.636 |
| 12-0850 | CP-45 | Fri | Fan cowl core repair | 2025-12-12 13:27 | 2025-12-12 13:36 | 313.967 | 440.926 | 125.415 |
| 12-0851 | CP-45 | Sat | Acoustic panel bond, inlet | 2025-12-13 07:04 | 2025-12-13 07:13 | 223.894 | 346.679 | 124.277 |
|   |   |   |   |   |   |   | Average | 124.445 |
|   |   |   |   |   |   |   | Calculated | 121.668 |
|   |   |   |   |   |   |   | Difference | 0.0228 |

**Sheet: Blast**

| Blast nozzle air |   |   |   |   |
|---|---|---|---|---|
| Choked flow through the worn bore, 60 psig held at the nozzle. |   |   |   |   |
| Item | BB-1 | BB-2 | Unit | How |
| Bore at discard | 0.375 | 0.4375 | in | New bore + 1/16 in |
| Nozzle pressure | 74.67 | 74.67 | psia | Gauge + barometer |
| Choked? | Yes | Yes |   | Pressure ratio above 1.893 |
| Air flow, worn bore, trigger down | 127.95 | 174.154 | scfm | 0.5318 x Cd x area x pressure / √T, lb/s, then to scfm |
| Air flow, new bore | 88.8541 | 127.95 | scfm | For comparison |
| Worst 15-minute average | 127.95 | 174.154 | scfm | 100% trigger time |
| Both rooms blasting | 302.104 | scfm |   |   |
| BB-1 was down from December 3 and due back December 17 (file 09). FT-1 has therefore been recording its real flow since then. Pull that trend and compare the step with the BB-1 figure above. It settles the largest assumption in this workbook. |   |   |   |   |

**Sheet: Options**

| What else was tested, and how far the assumptions can move |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Uses the selected compressors. All live. |   |   |   |   |   |   |   |   |
| Autoclave rates, start interlock and -40 °F dryer |   |   |   |   |   |   |   |   |
| Case | AC-1, psi/min | AC-2, psi/min | Both at once? | Purge, scfm | Demand, scfm | Firm capacity, scfm | Margin | Comment |
| A. Design basis as written | 5 | 5 | Yes | 0 | 1549.04 | 1229.49 | -0.2063 | Short by far |
| B. As written, with a start interlock | 5 | 5 | No | 0 | 1427.37 | 1229.49 | -0.1386 | Waiting does not fix it. AC-2 has to slow |
| C. Only AC-2 slowed | 5 | 2.5 | Yes | 0 | 1255.57 | 1229.49 | -0.0208 | 2% short. Passes only until the growth allowance is used |
| D. Both slowed, heatless dryer | 2.5 | 2.5 | Yes | 52.5 | 1247.24 | 1229.49 | -0.0142 | Purge takes the margin |
| E. Both slowed, blower-purge dryer | 2.5 | 2.5 | Yes | 0 | 1194.74 | 1229.49 | 0.0291 | RECOMMENDED. No waiting |
| F. Only AC-2 slowed, start interlock, blower purge | 5 | 2.5 | No | 0 | 1133.91 | 1229.49 | 0.0843 | Fallback. One vessel waits up to 34 min |
| G. Only AC-2 slowed, start interlock, heatless dryer | 5 | 2.5 | No | 52.5 | 1186.41 | 1229.49 | 0.0363 | Works, but a vessel waits |
| Sensitivity: one assumption moved at a time |   |   |   |   |   |   |   |   |
| Change | Tested value |   |   |   | Demand, scfm | Firm capacity, scfm | Margin | Comment |
| Nozzle coefficient, part way | 0.9 |   |   |   | 1222.77 | 1229.49 | 0.0055 |   |
| Nozzle coefficient, air only, no abrasive credit | 0.97 |   |   |   | 1250.79 | 1229.49 | -0.017 | Short. Use the interlock (case F) |
| Same, with case F interlock | 0.97 |   |   |   | 1189.96 | 1229.49 | 0.0332 | Covered |
| New nozzles instead of worn, share of worn flow | 0.7176 |   |   |   | 1100.91 | 1229.49 | 0.1168 | Most weeks |
| DD-1 purge lower than assumed, share of nameplate | 0.1 |   |   |   | 1216.74 | 1229.49 | 0.0105 |   |
| Compressors 1% under catalog (file 07, note 1) | 0.01 |   |   |   | 1194.74 | 1217.19 | 0.0188 |   |
| No growth | 0 |   |   |   | 1118.34 | 1229.49 | 0.0994 | First-year condition |
| Nozzle coefficient at which the margin runs out | 0.9168 |   |   |   |   |   |   |   |
| Storage it would take to keep 5 psi/min for one 17 min charge | 66203.1 | gal |   |   |   |   |   | Largest Tarrant receiver is 5,000 gal |
| The compressor order does not hinge on these. The selected set is the largest that fits under 480 A. If BB-1 measures high, the answer is the start interlock, not a bigger machine. |   |   |   |   |   |   |   |   |

**Sheet: Dominguez**

| Dominguez proposal DAE-25-1188 against our requirements |   |   |   |   |   |
|---|---|---|---|---|---|
| File 06. Tested at our selected autoclave rates, the easier test. "As written" means 5 psi/min. |   |   |   |   |   |
| Check | Needed | Offered | Unit | Result | Why |
| Pressure at DR-101, compressors at class limit, clean filters | 105 | 97 | psig | FAIL | 100 psig machines. Before any dryer loss |
| HL-1600 dryer, dry air delivered at 120 °F inlet | 1194.74 | 880 | scfm | FAIL | No refrigerated dryer ahead of it, so the 0.70 factor applies. Purge is 240 scfm around the clock |
| Two smaller compressors, after dryer purge | 1194.74 | 1137.4 | scfm | FAIL | Their 1,490 is acfm. It is about 1,377 scfm at our intake |
| Same, with 5 psi/min as written | 1549.04 | 1137.4 | scfm | FAIL |   |
| Trim machine, acfm | 943.75 | 735 | acfm | FAIL | Energy code trim rule, RV-150 against RS-150 |
| Dry receiver | 3534.18 | 1550 | gal | FAIL | Sized at 1 gal per cfm, not for a trip |
| Running amps, RS-150 + RV-150 + dryer | 480 | 389 | A | Pass | This part of the proposal is right |
| Standby interlock, LT-1 booster | Required | Not offered |   | FAIL | Files 08 and 02 |
| Place as offered? | NO |   |   |   |   |
| Offer data | Value | Unit | File |   |   |
| Compressor pressure class | 100 | psig | 06 |   |   |
| RS-150 at 100 psig | 755 | acfm | 06 |   |   |
| RV-150 at 100 psig | 735 | acfm | 06 |   |   |
| HL-1600 rated inlet flow | 1600 | scfm | 06 |   |   |
| HL purge, share of rated | 0.15 | fraction | 07 |   |   |
| Dry receiver | 1550 | gal | 06 |   |   |
| RS-150 + RV-150 + HL-1600 amps | 373 | A | 07 |   |   |

**Sheet: User\_list**

| Air user list: what is added and what FT-1 already saw |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| File 02, converted to project scfm. Busy flow = most in use at once x flow each x on-time in a busy 15 minutes. |   |   |   |   |   |   |   |   |   |   |   |
|   | scfm per L/min (ANR) | ANR is 1 bar, 20 °C, 65% RH. Moisture (under 2%) ignored | 0.0353 |   |   |   |   |   |   |   |   |
|   | scfm per Nm3/h | 0 °C, 1013 mbar to 68 °F, 14.5 psia | 0.6402 |   |   |   |   |   |   |   |   |
| Line | Area | Description | In use | Flow each | Unit | scfm each | On-time, busy 15 min | Busy flow, scfm | Dew point | Counted as | Why |
| M-01 | Bay 1 Machine | Haas VF-5 machining center, air blast and tool change | 2 | 12 | scfm | 12 | 0.6 | 14.4 | +38 °F | In FT-1 |   |
| M-02 | Bay 1 Machine | 5-axis gantry mill, spindle purge | 1 | 9 | scfm | 9 | 1 | 9 | +38 °F | In FT-1 |   |
| M-03 | Bay 1 Machine | Manual lathes, chuck clamps | 2 | 3 | scfm | 3 | 0.2 | 1.2 | +38 °F | In FT-1 |   |
| M-04 | Bay 1 Machine | Deburr bench die grinders, 1/4 in collet | 4 | 20 | scfm | 20 | 0.55 | 44 | +38 °F | In FT-1 |   |
| M-05 | Bay 1 Machine | Coolant mist collectors, pulse jet | 2 | 4 | scfm | 4 | 1 | 8 | +38 °F | In FT-1 |   |
| M-06 | Bay 1 Machine | Waterjet table, abrasive hopper and valves | 1 | 6 | scfm | 6 | 0.8 | 4.8 | +38 °F | In FT-1 |   |
| M-07 | Bay 1 Machine | Blow-off guns | 3 | 12 | scfm | 12 | 0.15 | 5.4 | +38 °F | In FT-1 |   |
| M-08 | Bay 1 Machine | CMM air bearings | 1 | 5 | scfm | 5 | 1 | 5 | +38 °F | In FT-1 |   |
| S-01 | Bay 2 Sheet metal | Rivet guns, 4X | 4 | 18 | scfm | 18 | 0.25 | 18 | +38 °F | In FT-1 |   |
| S-02 | Bay 2 Sheet metal | C-squeezers | 2 | 6 | scfm | 6 | 0.2 | 2.4 | +38 °F | In FT-1 |   |
| S-03 | Bay 2 Sheet metal | Drill motors, 90-degree and pistol | 5 | 22 | scfm | 22 | 0.25 | 27.5 | +38 °F | In FT-1 |   |
| S-04 | Bay 2 Sheet metal | Rivet shavers | 2 | 25 | scfm | 25 | 0.2 | 10 | +38 °F | In FT-1 |   |
| S-05 | Bay 2 Sheet metal | Hydro-pneumatic press brake clamps | 1 | 4 | scfm | 4 | 0.5 | 2 | +38 °F | In FT-1 |   |
| S-06 | Bay 2 Sheet metal | Positioner air motors, nacelle fixtures | 2 | 30 | scfm | 30 | 0.1 | 6 | +38 °F | In FT-1 |   |
| S-07 | Bay 2 Sheet metal | DA sanders, 6 in, composite trim benches | 2 | 17 | scfm | 17 | 0.7 | 23.8 | +38 °F | In FT-1 | Moves to Bay 4, already measured |
| S-08 | Bay 2 Sheet metal | CNC trim router CR-2 | 1 | 13.4 | scfm | 13.4 | 1 | 13.4 | +38 °F | In FT-1 | Moves to Bay 4, already measured |
| S-09 | Bay 2 Sheet metal | Hole-finishing units, core drill | 1 | 22 | scfm | 22 | 0.4 | 8.8 | +38 °F | In FT-1 | Moves to Bay 4, already measured |
| S-10 | Bay 2 Sheet metal | Blow-off guns | 4 | 12 | scfm | 12 | 0.15 | 7.2 | +38 °F | In FT-1 |   |
| S-11 | Bay 2 Sheet metal | Vacuum venturis, hold-down | 4 | 130 | L/min (ANR) | 4.5921 | 1 | 18.3685 | +38 °F | In FT-1 |   |
| C-01 | Bay 2 Bond shop | Autoclave AC-1 charge | 1 |   | see autoclave data |   |   |   | +38 °F | Own sheet | Charging air. See Autoclaves |
| C-02 | Bay 2 Bond shop | AC-1 instrument air and hold make-up | 1 | 10 | scfm | 10 | 1 | 10 | +38 °F | In FT-1 |   |
| C-03 | Bay 2 Bond shop | Bond prep room, clean blow-off | 2 | 12 | scfm | 12 | 0.2 | 4.8 | -40 °F | In FT-1 |   |
| C-04 | Bay 2 Bond shop | Oven 1 and 2 damper actuators | 2 | 1.5 | scfm | 1.5 | 0.3 | 0.9 | +38 °F | In FT-1 |   |
| C-05 | Bay 2 Bond shop | Vacuum bag leak check venturis | 3 | 95 | L/min (ANR) | 3.3558 | 1 | 10.0673 | +38 °F | In FT-1 |   |
| C-06 | Bay 2 Bond shop | Ply cutter table, pinch rollers | 1 | 5 | scfm | 5 | 0.7 | 3.5 | +38 °F | In FT-1 |   |
| P-01 | Bay 3 Paint | PB-1 HVLP guns | 2 | 18 | scfm | 18 | 0.6 | 21.6 | -40 °F | In FT-1 |   |
| P-02 | Bay 3 Paint | PB-1 painter supplied-air hoods | 4 | 15 | scfm | 15 | 1 | 60 | -40 °F | In FT-1 |   |
| P-03 | Bay 3 Paint | PB-2 HVLP guns | 1 | 18 | scfm | 18 | 0.6 | 10.8 | -40 °F | In FT-1 |   |
| P-04 | Bay 3 Paint | PB-2 painter supplied-air hoods | 2 | 15 | scfm | 15 | 1 | 30 | -40 °F | In FT-1 |   |
| P-05 | Bay 3 Paint | PR-1 bond primer booth, gravity guns | 2 | 14 | scfm | 14 | 0.6 | 16.8 | -40 °F | In FT-1 |   |
| P-06 | Bay 3 Paint | PR-1 supplied-air hoods | 2 | 15 | scfm | 15 | 1 | 30 | -40 °F | In FT-1 |   |
| P-07 | Bay 3 Paint | Paint mix room agitators | 3 | 4 | scfm | 4 | 1 | 12 | +38 °F | In FT-1 |   |
| P-08 | Bay 3 Paint | Booth make-up air damper actuators | 6 | 0.5 | scfm | 0.5 | 0.5 | 1.5 | +38 °F | In FT-1 |   |
| P-09 | Bay 3 Paint | DA sanders, paint prep | 4 | 17 | scfm | 17 | 0.5 | 34 | +38 °F | In FT-1 |   |
| B-01 | Bay 3 Blast | BB-1 blast room, pressure pot, one No. 5 nozzle (5/16 in) | 1 |   | not on nameplate |   |   |   | +38 °F | Own sheet | BB-1 was down all trend week (file 09), so FT-1 missed it. See Blast |
| B-02 | Bay 3 Blast | BB-1 dust collector pulse jets | 1 | 6 | scfm | 6 | 1 | 6 | +38 °F | In FT-1 | Own timer, ran all week though BB-1 was down. Not added again |
| B-03 | Bay 3 Blast | Small glove-box cabinet, suction gun | 1 | 28 | scfm | 28 | 0.4 | 11.2 | +38 °F | In FT-1 |   |
| G-01 | General | Shipping stapler and strapping tools | 2 | 5 | scfm | 5 | 0.2 | 2 | +38 °F | In FT-1 |   |
| G-02 | General | Dock levelers and door operators | 1 | 6 | scfm | 6 | 0.1 | 0.6 | +38 °F | In FT-1 |   |
| G-03 | General | Wastewater AOD pumps, 1 in | 1 | 24 | scfm | 24 | 0.6 | 14.4 | +38 °F | In FT-1 |   |
| G-04 | General | Maintenance shop drops | 2 | 20 | scfm | 20 | 0.15 | 6 | +38 °F | In FT-1 |   |
| G-05 | General | HVAC pneumatic controls, original building | 1 | 3 | scfm | 3 | 1 | 3 | +38 °F | In FT-1 |   |
| G-06 | General | Inspection bench gauging | 2 | 2.5 | scfm | 2.5 | 0.5 | 2.5 | +38 °F | In FT-1 |   |
| B4-01 | Bay 4 Trim | DA sanders, 6 in | 2 | 17 | scfm | 17 | 0.7 | 23.8 | +38 °F | Added |   |
| B4-02 | Bay 4 Assembly | Drill motors, pistol | 2 | 22 | scfm | 22 | 0.15 | 6.6 | +38 °F | Added |   |
| B4-03 | Bay 4 Lay-up | Vacuum venturis, hold-down and bag check | 4 | 120 | L/min (ANR) | 4.2389 | 1 | 16.9555 | +38 °F | Added |   |
| B4-04 | Bay 4 Trim | CNC trim router CR-3, spindle purge and clamps | 1 | 21 | Nm3/h | 13.4445 | 1 | 13.4445 | +38 °F | Added |   |
| B4-05 | Bay 4 Autoclave | AC-2 circulation fan shaft seal purge | 1 | 12 | scfm | 12 | 1 | 12 | +38 °F | Added |   |
| B4-06 | Bay 4 Paint | PB-3 HVLP guns, touch-up booth | 1 | 18 | scfm | 18 | 0.6 | 10.8 | -40 °F | Added |   |
| B4-07 | Bay 4 Paint | PB-3 painter supplied-air hoods | 2 | 15 | scfm | 15 | 1 | 30 | -40 °F | Added |   |
| B4-08 | Bay 4 General | Blow-off guns | 2 | 12 | scfm | 12 | 0.15 | 3.6 | +38 °F | Added |   |
| B4-09 | Bay 4 Assembly | Duct leak-check station LT-1 | 1 | 6 | scfm | 6 | 0.5 | 3 | +38 °F | Added | Flow is at plant pressure. Booster MB-15 at the tool makes 130 psig |
| B4-10 | Bay 4 Autoclave | AC-2 door seal and lock ring actuators | 1 | 2 | scfm | 2 | 0.1 | 0.2 | +38 °F | Added |   |
| B4-11 | Bay 4 Lay-up | Film adhesive table, clean blow-off | 1 | 5 | scfm | 5 | 0.3 | 1.5 | -40 °F | Added |   |
| B4-12 | Bay 4 | Allowance for leakage on new Bay 4 piping and drops | 1 | 8 | scfm | 8 | 1 | 8 | +38 °F | Added | K. Hanson allowance, full time |

… (12 more rows in the original file)

… (2 more sheets in the original file: Trend\_FT1, Tarrant)

## CAS-2601\_Submittal\_Memo.docx

[Open the file](output/CAS-2601_Submittal_Memo.docx) · Word document, 42 KB

**NORMANDIE AEROSTRUCTURES REPAIR, INC.**

**MEMORANDUM**

**TO:** Kathryn Hanson, P.E., Facilities Engineering Manager

**FROM:** Mechanical Engineering Technician, Facilities Engineering

**DATE:** January 21, 2026

**RE:** CAS-2601, equipment capacities for the new compressed air system

#### Recommendation

Approve the equipment below for purchase: **one RV-200 and two RS-150 compressors, all 125 psig class**, with a refrigerated main dryer and a separate -40 °F dryer on the paint and bond branch. Two compressors run and the third stands by. With any one compressor out, the other two cover the full design demand of 1,195 scfm. The room draws 475 A against Sanjay's 480 A.

**It works only if both autoclaves pressurize at 2.5 psi/min instead of 5.** At 5 psi/min the demand is 1,549 scfm. The most we can have with one machine out, inside 480 A and on three pads, is 1,229 scfm. This is my only departure from the design basis. Both vessels still turn two loads a day, and either can start at any time.

**Dominguez proposal DAE-25-1188: no.** Madison should not place it as offered. It cannot hold our 105 psig, and its dryer is too small at our inlet temperature.

#### Equipment capacity schedule

| **Tag** | **Duty**                                | **Required**   | **Selected**        | **At our conditions** | **Margin** |
|---------|-----------------------------------------|----------------|---------------------|-----------------------|------------|
| AC-101  | Runs. Lead and trim, variable speed     | 768 scfm       | RV-200, 125 psig    | 793 scfm              | 3.2%       |
| AC-102  | Runs when AC-101 nears full speed       | 597 scfm       | RS-150, 125 psig    | 615 scfm              | 2.9%       |
| AC-103  | Standby. Swaps roles with AC-102        | 597 scfm       | RS-150, 125 psig    | 615 scfm              | 2.9%       |
|         | **Any one compressor out (worst case)** | **1,195 scfm** | **AC-102 + AC-103** | **1,229 scfm**        | **2.9%**   |
|         | Normal running pair                     | 1,195 scfm     | AC-101 + AC-102     | 1,408 scfm            | 17.8%      |
| WR-101  | Wet receiver                            | 858 gal        | 1,060 gal           | 1,060 gal             | 23.5%      |
| PF-101  | Pre-filter                              | 1,195 scfm     | FP-1250             | 1,304 scfm            | 9.2%       |
| RD-101  | Main dryer, +38 °F                      | 1,195 scfm     | RD-2000             | 1,311 scfm            | 9.8%       |
| AF-101  | After-filter, 0.01 ppm oil              | 1,195 scfm     | FC-1250             | 1,304 scfm            | 9.2%       |
| DD-101  | -40 °F dryer, branch D1 only            | 271 scfm       | BP-500 blower purge | 523 scfm              | 92.9%      |
| DR-101  | Dry receiver                            | 3,534 gal      | 3,800 gal           | 3,800 gal             | 7.5%       |
| SF-101  | Outdoor air supply fan                  | 33,523 cfm     | Not a Tarrant item  | 35,000 cfm            | 4.4%       |

Also buy the SQ-4 sequencer and one MB-15 electric booster. The booster sits at leak-check station LT-1, which needs 130 psig, and runs on Bay 4 power. One tool used three times a week does not justify raising the whole plant. AC-101's requirement is set by the energy code trim rule (assumption 2).

**Pressure.** The 125 psig class is needed. With filters due for change, the compressors must deliver 119.5 psig to hold 105 psig at DR-101. They start loading at 120. The AC-2 drop sees 104 psig normally and no less than 95.7 psig after a compressor trip.

**Ventilation.** The room needs 33,500 cfm of outdoor air. Duct each package's cooling air outdoors, at 0.25 in wc or less. The room then runs 5 °F above outdoors. Without ducts it would need about 119,000 cfm. Put the outdoor air intake away from the dock, as Angela asked.

**DD-101.** Tee it off after RD-101, AF-101 and the FT-1 meter. A heatless dryer would burn about 53 scfm of purge, and that puts us short with a compressor out.

#### Where the demand comes from

| **Highest coincident 15 minutes**        | **scfm**  | **Basis**                                                                                   |
|------------------------------------------|-----------|---------------------------------------------------------------------------------------------|
| Existing production                      | 296       | FT-1 in project scfm, without the Thursday blowdown, AC-1 charging or old DD-1 purge        |
| New Bay 4 users and both blast operators | 166       | User list, less the three lines moving from Bay 2 (already in FT-1)                         |
| BB-1 and BB-2 nozzles                    | 302       | Both at 60 psig, both worn to the discard limit, trigger down. BB-1 was down all trend week |
| Growth, 10% of production                | 76        | Design basis 3.3                                                                            |
| AC-1 and AC-2 charging together          | 354       | 2.5 psi/min. Would be 709 at 5 psi/min                                                      |
| **Design demand**                        | **1,195** | **Lines are rounded, so they may not add exactly**                                          |

#### The departure, for Amy Wood and Winona Russell

**Where and why.** Design basis 3.4 asks for 5 psi/min on AC-2. Two 200 hp compressors draw 480 A or more before any dryer or fan, so only one can be on the feed. LADWP is 16 to 20 months out. Tanks would not help, because it would take about 66,000 gallons. A start interlock alone does not fix it either. Slowing only AC-2 still leaves us 2% short, so AC-1 slows as well.

**Cost to Amy.** About 3 minutes a load. Heat-up may start at 15 psig, which comes 3 minutes later, and the rest of the ramp overlaps heat-up. If the shop waits for full pressure before heating, the cost is 17 minutes on a CP-85 load. The planned 6 h 15 min slots still have over an hour spare either way. The rate is inside BSP-114 (1.5 to 5 psi/min), so no customer approval is needed.

She does give up some safety on step 8. Full pressure now arrives with the leading thermocouple near 154 °F at the normal heat-up rate and 168 °F at the fastest allowed. It is about 112 °F today. The limit is 180 °F, and a miss scraps the load. Nobody should set a ramp below 2.5 psi/min to save air.

**Cost to Winona.** None once the system is running. Both rooms can blast at the same time on both shifts, and neither waits. The sizing does rely on her Monday gauging and on scrapping nozzles at 1/16 in over.

#### Why not the Dominguez package

The 100 psig machines can give at most 97 psig at DR-101 with clean filters, and we need 105. The HL-1600 sees 120 °F air with no refrigerated dryer ahead of it and burns 240 scfm of purge, so it delivers 880 scfm. We need 1,195. With one machine out, the compressors net 1,137 scfm after purge. Their "10% in hand" sets catalog acfm against a demand estimate that leaves out the purge. The 1,550 gal receiver is also too small to ride through a trip.

#### Decisions I need from you

|     | **Decision**       | **My recommendation**                                                                                                                                                                                                                                                                                                                                    |
|-----|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Autoclave rate     | Approve 2.5 psi/min as the maximum in both PLCs. Settle it with Amy before the order goes out, because the equipment depends on it.                                                                                                                                                                                                                      |
| 2   | Purchase           | Have Madison ask Dominguez for a firm quote on this schedule. They say two days. I have no price for this set, and the \$418,600 does not apply to it.                                                                                                                                                                                                   |
| 3   | Electrical         | Have Sanjay design a hardwired interlock that allows any two compressors and never three (658 A). Have him wire both autoclave start permissives to the SQ-4 too, left off for now. They are the fallback in assumption 1. If only one compressor is ever left, hold autoclave starts first, then blasting. Breathing air goes last, as Angela requires. |
| 4   | Air until start-up | Compressors take 14 to 16 weeks. An order today arrives April 29 to May 13, and the autoclave plan starts AC-2 on April 20. Hold AC-2 and BB-2 production until start-up, or ask Dominguez to price a rental that does not use this feed.                                                                                                                |

#### Assumptions to know before you sign

1.  **Blast nozzle air is an estimate (302 scfm), from the usual trade charts.** The 2.9% margin with a machine out is gone if the real figure is more than 10% higher. BB-1 was due back on December 17, so Bryan can read its true flow off FT-1 now, with the bore gauged the same day. If it is high, the compressor order stays the same. We would turn on the start interlock and put AC-1 back to 5 psi/min. That gives 8.4% margin on today's estimate, but one autoclave could wait up to 34 minutes for the other.

2.  **Energy code.** The February filing falls under the 2025 California Energy Code. I sized AC-101 to its compressor trim rule, Section 120.6(e), as I know it: variable-speed capacity at least 1.25 times the largest fixed-speed step. An RV-150 fails that rule and the RV-200 passes at 1.29. The code text is not in the folder, so please have it confirmed before the order.

3.  **Amps.** Of the 475 A, 16 A is my allowance for a 7.5 hp supply fan and controls. Only 5 A is left, so nothing else can go on this feed.

4.  **Old DD-1 purge.** I took 60 scfm (15% of nameplate) out of the FT-1 reading. Its actual purge is not documented.

5.  **No spare dryers.** Design basis 3.6 covers compressors only. If DD-101 is down, paint, primer, bond prep and both blast rooms lose breathing air.

6.  **DR-101 is 19 ft 1 in tall.** I have no ceiling height. If it does not fit, it can stand outdoors.

The calculation workbook has every input, source and alternative behind these figures.

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ K. Hanson, P.E. Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
