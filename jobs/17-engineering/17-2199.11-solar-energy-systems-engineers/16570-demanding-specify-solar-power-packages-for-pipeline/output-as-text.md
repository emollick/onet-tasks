# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Director\_SP-E-3420\_RevA.docx

[Open the file](output/Note_to_Director_SP-E-3420_RevA.docx) · Word document, 38 KB

Palmetto Bend Gas Transmission Company

**Note to the Director of Engineering**

**To** Jeanette Lindqvist, Director of Engineering

**From** Electrical & Controls Engineering

**Date** August 28, 2026

**Subject** Approval of SP-E-3420 Rev A, PV power packages for 22 remote sites

Please approve SP-E-3420 Rev A for release to four integrators on September 8. Your approval also covers the four decisions below. Decisions 1 to 3, and part of 4, depart from ES-E-310 and need your approval before we issue.

**Main finding.** Our existing PV sites go down in winter because five days of battery is too short for Gulf coast and Piney Woods weather. The batteries are sound. We ran the ES-E-310 method through the 2013–2024 weather record. It predicts all 21 low-battery outages logged in that period, and gives 98.4% availability on the coast against the 99.95% SCADA needs. We therefore sized from the record. With the three sizes specified (7, 11 and 4 units), none of the 20 PV sites loses Priority 1 power in those 12 years.

**Decisions for your approval**

| **Decision**                                                                                                            | **Reason**                                                                                                                                                                            | **If not approved**                                                                           |
|-------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| **1. Lithium iron phosphate battery** in place of lead-acid (4.1, 4.2)                                                  | The flood platform carries 1,500 lb. Lead-acid gives 7.5 kWh there; MLV-011 needs 25. Blocks weigh 50 lb, not 132. Charging voltage does not climb in cold weather and reset the RTU. | All six flood-zone sites need larger platforms: new pier design, soil borings, about 14 weeks |
| **2. Loads dropped in stages** in place of one disconnect at 23.0 V (5.3)                                               | At 23.0 V the new valve actuators will not start, and one disconnect takes the valve and RTU with everything else. Two strokes per valve are now held back.                           | Valves would have less than the two stored strokes they have today                            |
| **3. Methanol pump treated as Priority 1**; cathodic protection dropped first (3.1)                                     | The line at MS-131 plugged on the second morning without the pump. Corrosion accepts 14 days without cathodic protection.                                                             | Pump may be off for days in a freeze                                                          |
| **4. MS-109 and MLV-026 charged from utility power**, not PV. At MS-109 the battery is below clause 3.5: 28 kWh, not 32 | MS-109 needs 1.6 times what its wind-limited array can supply; a line is 0.2 mile away. At MLV-026, pines we may not cut shade the pad all winter; a line is 1.1 miles away.          | Both sites stay on gas equipment                                                              |

**What you need to know**

- **Snow is the main remaining risk.** The weather record is snow-free. If we assume snow stays on the array until a thaw, MLV-074 and MS-152 lose the methanol pump and measurement for up to three days in three or four winters of the 12, and the RTU after the first day. MLV-074 is a rupture-mitigation valve and could not then be closed remotely. The warning comes about three days ahead; Operations needs a plan to clear the array or bring a portable charger.

- **MLV-011 is at its limit.** Wind and platform allow nothing larger. With 10% less sun and 10% more load, its pump would be off for 38 hours once in 12 years.

- **Valve heaters use more than the load list says:** 27% of the time at the pilot, not 10%, and about 78% of January in the Panhandle. The sizes allow for it.

- **These would be our first lithium batteries.** Process Safety does not object, but asks for listed equipment and a word with the county fire marshals.

- **Cold strokes are unproven.** Every pilot stroke was made at 52 °F or warmer on a generator. We will repeat the test in frost at the first sites.

- **ES-E-310 clause 3.5 needs revision,** and the 14 existing PV sites were built to it. Neither is in this work.

**What PBGT must do**

Before September 8: add drawings C-2207 and C-2214 to the request for quotation, and check our assumed pole fit and enclosure size (60 × 36 in.) against them. After approval: request utility service quotes for the two sites (none exist), call the fire marshals, arrange an installation contractor, and run larger actuator cable at MLV-011 and MLV-055. Gas operators stay in place until each package passes its site tests.

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## SP-E-3420\_Design\_Basis.xlsx

[Open the file](output/SP-E-3420_Design_Basis.xlsx) · Excel workbook, 8.5 MB

**Sheet: Read me**

| SP-E-3420 design basis workbook |   |
|---|---|
| Stand-alone PV power packages, 22 remote sites. Supports SP-E-3420 Revision A. EWR-26-0417. |   |
| Read first | Results: each site, each test, pass or fail. Then Decisions. |
| How to use | Change a blue cell on Inputs or Sites. Everything recalculates except cells shaded grey, which are recorded results or copied data. |
| Inputs | Factors, device watts, derates, package sizes |
| Sites | Register data, device quantities, assigned size |
| Loads | Design load, battery requirement, Schedule B set points |
| Monthly | Array to load ratio, design month, recovery |
| Results | Tests by site, stress and snow cases |
| Size matrix | Why each size was chosen |
| Voltage | Device limits, actuator cable, module voltage |
| Battery and platform | Battery types, weight, flood elevation |
| Area classification | Division 2 sites |
| Shading MLV-026 | Trees |
| Pilot | Heater duty from the pilot log |
| Back-test | Five-day method against the outage log |
| Requirement trace | Specification item to calculation |
| Decisions | Decisions, assumptions, conflicts |
| Checks | Hourly cross-check |
| Sim PSX to Sim PYX | Daily balance, one block of columns per site |
| Weather | 12-year record |
| Method | Energy(today) = energy(yesterday) + irradiation x array kW x derate x 0.90 − loads, between zero and full. Energy is counted above the Group B set point, with the battery at end of life and the array at year 20. Where it would fall below zero, Group B load is not served and counts as lost hours. |
| Prepared / checked | Names to be entered by PBGT |

**Sheet: Results**

| Results by site: tests and recorded check cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live tests of the size assigned on sheet Sites. Green = passes. MS-109 and MLV-026 are shown on the largest array the pole may carry, to show why they cannot run on PV. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Size | Source | Array / load, lowest month (≥1.2) | Recovery in 15 d (≥90%) | Battery covers 5 d + 3 d + reserve? (margin ≥0) | Priority 1 + methanol availability (≥99.95%) | Longest loss, h (≤24 at pump sites) | Lowest energy above reserve, kWh | … as share of usable (≥10%) | GC availability (≥97%) | Longest GC gap, h (≤46) | CP availability (≥97%) | Longest CP gap, d (≤14) | ALL TESTS | Warnings in 12 years |
| MLV-003 | 1 | PV | 4.7267 | 3.6316 | 6.5119 | 1 | 0 | 4.4636 | 0.3188 | - | - | - | - | PASS | 0 |
| MLV-007 | 1 | PV | 3.7039 | 3.3625 | 5.1165 | 1 | 0 | 2.0657 | 0.1475 | - | - | - | - | PASS | 2 |
| MLV-011 | 2 | PV | 2.0797 | 1.1957 | 12.8551 | 1 | 0 | 3.1649 | 0.113 | - | - | - | - | PASS | 2 |
| MLV-012 | 1 | PV | 4.7267 | 3.6316 | 6.5119 | 1 | 0 | 4.4636 | 0.3188 | - | - | - | - | PASS | 0 |
| MS-104 | 2 | PV | 2.0532 | 1.1813 | 15.8232 | 1 | 0 | 5.8914 | 0.2104 | - | - | - | - | PASS | 2 |
| MS-109 | 2 | Utility | 0.6381 | -1.3062 | -3.924 | 0.9639 | 222.764 | 0 | 0 | 0.5857 | 1656 | 0.2279 | 145 | NOT ON PV | 119 |
| MLV-021 | 1 | PV | 4.01 | 3.4733 | 5.5815 | 1 | 0 | 3.0743 | 0.2196 | - | - | - | - | PASS | 1 |
| MLV-024 | 2 | PV | 3.2517 | 1.6021 | 17.4361 | 1 | 0 | 14.3708 | 0.5132 | - | - | - | - | PASS | 0 |
| MLV-026 | 2 | Utility | 0.6927 | -0.3645 | 10.8193 | 0.9584 | 415.485 | 0 | 0 | - | - | - | - | NOT ON PV | 13 |
| MS-118 | 2 | PV | 2.0296 | 1.1737 | 15.6338 | 1 | 0 | 12.7226 | 0.4544 | - | - | - | - | PASS | 0 |
| MLV-033 | 1 | PV | 4.6269 | 3.8128 | 6.1137 | 1 | 0 | 4.7589 | 0.3399 | - | - | - | - | PASS | 0 |
| MLV-036 | 2 | PV | 2.1226 | 1.2863 | 12.4569 | 1 | 0 | 5.5583 | 0.1985 | - | - | - | - | PASS | 1 |
| MLV-038 | 2 | PV | 2.7511 | 1.548 | 14.5062 | 1 | 0 | 6.2895 | 0.2246 | - | - | - | - | PASS | 1 |
| MS-125 | 3 | PV | 2.0617 | 2.0971 | 10.4972 | 1 | 0 | 9.6476 | 0.3446 | - | - | 0.997 | 6 | PASS | 0 |
| MLV-052 | 1 | PV | 3.6528 | 4.5966 | 2.1045 | 1 | 0 | 3.8494 | 0.275 | - | - | - | - | PASS | 1 |
| MLV-055 | 3 | PV | 3.3596 | 3.7217 | 6.8417 | 1 | 0 | 10.8958 | 0.3891 | - | - | - | - | PASS | 2 |
| MS-141 | 3 | PV | 2.5769 | 3.2411 | 9.1375 | 1 | 0 | 14.0865 | 0.5031 | 1 | 0 | - | - | PASS | 0 |
| MLV-058 | 1 | PV | 4.9688 | 5.0554 | 4.9598 | 1 | 0 | 7.4833 | 0.5345 | - | - | - | - | PASS | 0 |
| MLV-071 | 2 | PV | 3.3059 | 2.0183 | 15.7381 | 1 | 0 | 19.6863 | 0.7031 | - | - | - | - | PASS | 0 |
| MLV-074 | 3 | PV | 2.4612 | 2.7533 | 3.0468 | 1 | 0 | 12.8833 | 0.4601 | - | - | - | - | PASS | 5 |
| MLV-077 | 2 | PV | 2.2695 | 1.5493 | 11.6866 | 1 | 0 | 15.5616 | 0.5558 | - | - | - | - | PASS | 0 |
| MS-152 | 2 | PV | 1.6752 | 1.1164 | 7.1971 | 1 | 0 | 8.8097 | 0.3146 | - | - | - | - | PASS | 3 |
| Grey columns S to V are recorded results, not formulas. Reproduce the stress case with kPV = 0.90 and kLoad = 1.10, and the snow case with SnowOn = 1, on sheet Inputs. Then set them back. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stress case: every PV site stays at or above 99.95%. MLV-011 shows one 38-hour loss, longer than the 24 hours the methanol pump allows; 90 sq ft and the 1,500 lb platform leave no room for a larger package. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Snow case: the record is snow-free, so this is an assumed rule, not data. MLV-074 and MS-152 fall to 99.82% and 99.88%, with losses of up to three days in four winters of the 12 (MLV-074) and three (MS-152). No standard size removes it. The low-energy warning comes about three days earlier. … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Warning column: the four days assume no sun at all and January load. With any sun the time is longer; in a hard freeze with snow on the array it is about three days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Decisions**

| Decisions, assumptions and conflicts in the supplied documents |   |   |   |
|---|---|---|---|
| Decisions |   |   |   |
| No. | Decision | Basis | Effect or consequence |
| D1 | Size the battery from the 12-year daily record, not from five days. Keep ES-E-310 3.5 as a minimum. | Sheet Back-test: five days gives 98.4% on the coast and 99.0% in Piney Woods. SA-2026-077 asks 99.95%. | Batteries of 14 and 28 kWh usable. ES-E-310 3.5 is met and exceeded at all 20 PV sites, so no departure there. |
| D2 | MS-109 and MLV-026 do not run on PV. Same Size 2 package, charged from utility service (Option U). | MS-109: 148 mph limits it to 90 sq ft, which supplies about 0.6 of the load. Line is 0.2 mi away. MLV-026: 65 ft pines 60 ft south hide the sun from about 10 November to 1 February, and may not be cut. Line is 1.1 mi away. | Needs the Director’s approval. Both sites stay on gas equipment until service is in. At MS-109 the battery is below ES-E-310 3.5 (5 d + 3 d = 32 kWh against 28): about six days for Priority 1, after GC and CP are dropped. |
| D3 | Lithium iron phosphate battery. Departure from ES-E-310 4.1 and 4.2. | Platform carries 1,500 lb: lead-acid gives about 7.5 kWh there. All six flood-zone sites need more, from about 9.5 kWh (MLV-003) to 24.8 (MLV-011). 50 lb blocks can be changed by hand. Charging voltage does not rise in the cold (RTU resets at MLV-072, MS-151). Lead-acid banks at MS-133 lasted 3 to … | Needs the Director’s approval. Process Safety has no objection in principle; asks for a listed battery and management system and a word with the county fire marshal. Must not be charged below 0 C: heating is specified. |
| D4 | Four load groups dropped in stages by remaining energy. Departure from ES-E-310 5.3 (one disconnect at 23.0 V). | At 23.0 V, with cable sized to ES-E-310 6.2, a starting actuator sees less than 21.6 V at every valve site (sheet Voltage, column K) and its contactor drops out. One disconnect also takes the valve, the RTU and the pump together. LFP voltage is nearly flat, so voltage is a poor measure. | Needs the Director’s approval. CP opens first, then GC, then measurement, methane and methanol, then RTU and communications. Valve circuits are never opened. |
| D5 | Methanol pump treated as Priority 1. CP is dropped before all other loads. | Corrosion: MS-131 plugged on the second morning in February 2021. CP may be off 14 days; the pipe holds its polarization. Load list has both as Priority 2. | Departure from ES-E-310 3.1. Pump not off more than 24 h at a time in the record. CP longest gap six days at MS-125. |
| D6 | Keep 24 h of RTU, communications, valve electronics and heater after Group B opens, then keep a valve reserve for two strokes per actuator. | SA-2026-077: gas operators hold two strokes with no outside power, and Operations will not accept less. The seven RMVs must close within 30 minutes of a rupture being identified, which needs the RTU and communications as well as the actuator. Reserve is set at 5% of usable energy plus the strokes, … | Uses 2.4 to 4.8 kWh of the battery at valve sites. Covers all valves, not only the seven RMVs. |
| D7 | Two spare contacts: 1 = low-energy warning, set at four days of January load; 2 = tamper. | SA-2026-077 section 3 asks. Voltage gives no warning. Three arrays stolen or stripped in the Brush Country. | None to five warnings per site in 12 years on the base record (sheet Results). An inlet for a portable charger is specified, item 6.4, because Operations already sends generator trailers. |
| D8 | Keep the 50 V limit. One module type under 50 V, all in parallel. | ES-E-310 5.2. Sheet Voltage. | Rules out 132- and 144-cell modules and any series string. |
| D9 | Division 2 construction at MLV-036, MS-118 and MS-152 only (Option H). Array area up to 180 sq ft there. | Sheet Area classification. All three are below 140 mph. The larger area lets bidders use pulse-width controllers, so at least three makes exist. | Other sites are unclassified. |
| D10 | One tilt, 45 degrees, all sites. | ES-E-310 3.8 allows a group tilt if checked. Sheet Monthly: within 4% of the best tabulated tilt in December and January. Pier checked to 50 degrees. | One mount for all. |
| D11 | Size the actuator cable for the 38 A start. | Sheet Voltage. 2 AWG is not enough at MLV-011 (210 ft) and MLV-055 (165 ft). | PBGT work: 1/0 AWG at MLV-011 and 1 AWG at MLV-055, spliced to 2 AWG tails. ES-E-310 6.2 is met. |
| D12 | First four units: MLV-007, MLV-011, MLV-036 and MLV-074. | All four are rupture-mitigation valves. Between them they cover all three sizes, the platform, Division 2, the longest cable and the coldest site. | At site by 26 February 2027. |
| D13 | Supplier delivers complete, factory-tested packages. PBGT installs. | Neither the request nor Supply Chain says who installs. Operations has 11 technicians and no crane. | PBGT needs an installation contractor with a lifting truck. |
| Assumptions to confirm |   |   |   |
| No. | Assumption | Why it was needed | If wrong |
| A1 | Enclosure not larger than 60 x 36 in. in plan; pole 8-inch nominal pipe. | C-2207 and C-2214 were not supplied. | Correct items 5.33 and 6.10 before issue. |
| A2 | Electronics and racks weigh 150 lb. | No figure supplied. | Platform total for Size 2 is about 1,300 lb, so 200 lb is in hand. |
| A3 | Field cable loss 2%, own consumption 8 W, compartment heat loss 2.5 W/K. | No figures supplied. The last two are limits in the specification. | Change on sheet Inputs. |
| A4 | Open horizon at all sites but MLV-026. | Register mentions trees only there. MLV-021 is in Exposure B, which suggests trees or buildings. | Check MLV-021 for winter shade before its unit is released. |
| A5 | Pines at MLV-026 stand in a continuous line. | Register gives height and distance, not length. | A gap would help only near the gap. The site would still fall short. |
| A6 | Snow rule: array covered on a day at or below 0 C with under 2.0 kWh/m2, and stays covered until a day above 0 C. | The record is for a snow-free surface. | Recorded cases on sheet Results. |
| A7 | Valve heater has its own terminals, apart from the actuator motor. | Data sheet says own thermostat, not own terminals. | If shared, the heater stays on in Group V and uses the valve reserve at up to 1 kWh a day per actuator. |
| A8 | Heater duty at other sites follows air temperature as at the pilot. | Only the pilot has been measured. | Wind at exposed sites may raise it. The stress case adds 10% to loads. |
| Conflicts found in the supplied documents |   |   |   |
| No. | Conflict | Which was used | Why |
| C1 | Load list: heater at 10% duty (4 W). Pilot log: 27% November to March, 50% in January. | Pilot log, with air temperature by site. | Measured. In the Panhandle the heater runs about 78% of January. |
| C2 | Load list adds 20% spare to every load. ES-E-310 3.2 adds it to electronics only. | ES-E-310. | It is the standard. |
| C3 | Outage log: “batteries are good” and yet sites go down. | Both are right. | Sheet Back-test. |
| C4 | GC-1 trips at 27.5 V and CV is limited to 27.6 V, but the battery charges at 28.4 V or more. | Regulated 24 V output (Option R), two converters. | CV is Priority 1, so ES-E-310 5.1 requires redundancy. |
| C5 | “All five stroke tests passed” at the pilot. | Treated as no evidence for cold or low battery. | All at 11 C or warmer, on a generator. Low battery is covered by factory test T2, cold by site test S3. |
| C6 | SA-2026-077 allows Priority 2 97%; Corrosion will not accept the pump off into a second day; CP may be off 14 days; GC 48 h less 2 h warm-up. | The stricter of each. | Average availability does not limit the length of one outage. |
| C7 | Request says 22 stand-alone PV packages. | 20 PV and 2 utility-charged. | D2. |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue on cream = input. Change one here and every sheet recalculates (about 640,000 formulas; allow several seconds). |   |   |   |   |   |   |   |   |   |
| General | Value | Unit |   |   |   |   |   |   | Source / basis |
| Spare capacity, electronics only | 0.2 | - |   |   |   |   |   |   | ES-E-310 3.2. Not applied to heaters, pump or CP. (LL-IGR-001 applies it to every row.) |
| DC/DC converter efficiency | 0.94 | - |   |   |   |   |   |   | ES-E-310 3.2. Applies to CV and GC-1, whose supply limit is below the bus maximum. |
| Field cable loss factor on all loads | 1.02 | - |   |   |   |   |   |   | Assumed 2%. ES-E-310 6.2 allows 5% at rated current; most circuits run well below it. |
| Package own consumption | 8 | W |   |   |   |   |   |   | Assumed limit for controllers, gateway and battery management. SP-E-3420 item 4.4. |
| Valve space heater, power when on | 40 | W |   |   |   |   |   |   | DS-IGR-010 (VA-1); confirmed by pilot log (40 W step). |
| Heater thermostat, equivalent switching temperature | 9.25 | C |   |   |   |   |   |   | Fitted to MLV-022 pilot log, sheet Pilot. Heater is on below this air temperature. |
| Battery compartment heat loss coefficient | 2.5 | W/K |   |   |   |   |   |   | Design limit, about 75 mm of foam. SP-E-3420 item 5.24. |
| Battery held at or above | 5 | C |   |   |   |   |   |   | Lithium iron phosphate may not be charged below 0 C (Component survey). |
| Charge efficiency for energy balance | 0.9 | - |   |   |   |   |   |   | ES-E-310 3.6. Applied here to all array energy, which is conservative. |
| Permitted depth of discharge, LFP | 0.9 | - |   |   |   |   |   |   | Component survey |
| End-of-life capacity fraction | 0.8 | - |   |   |   |   |   |   | Component survey; ES-E-310 4.1 |
| Battery temperature factor | 0.95 | - |   |   |   |   |   |   | Component survey, LFP at 0 C. Battery is held at 5 C, so conservative. |
| Reserve: hours that control loads run after Group B opens | 24 | h |   |   |   |   |   |   | Decision D6 |
| Group C opens at, fraction of energy above reserve | 0.35 | - |   |   |   |   |   |   | Decision D4 |
| Group D opens at, fraction of energy above reserve | 0.5 | - |   |   |   |   |   |   | Decision D4 |
| Reclose hysteresis, fraction of energy above reserve | 0.1 | - |   |   |   |   |   |   | Decision D4 |
| Low-energy warning, days of January load above reserve | 4 | d |   |   |   |   |   |   | Decision D7 |
| Energy per valve stroke, design | 22 | Wh |   |   |   |   |   |   | 16 A x 26.5 V x 90 s = 10.6 Wh; pilot measured about 10 Wh; doubled for a slow cold stroke |
| Error allowed on remaining-energy reading | 0.05 | - |   |   |   |   |   |   | SP-E-3420 item 5.28 |
| CHECK CASE multiplier on array output | 1 | - |   |   |   |   |   |   | Leave at 1.00. Set 0.90 for the stress case. |
| CHECK CASE multiplier on loads | 1 | - |   |   |   |   |   |   | Leave at 1.00. Set 1.10 for the stress case. |
| CHECK CASE snow rule, 1 = on | 0 | - |   |   |   |   |   |   | Leave at 0. The weather record is snow-free; see sheet Results, snow case. |
| Snow rule: array covered on a day that stays at or below 0 C with irradiation below | 2 | kWh/m2 |   |   |   |   |   |   | Assumed. Array stays covered, output zero, until a day above 0 C. |
| Devices: average watts at device terminals |   |   |   |   |   |   |   |   |   |
| Tag and device | Design W, each | Load list W | Class | Spare 20%? | Converter? | Group | Min V | Max V | Basis for design value |
| RTU-1  Remote terminal unit | 7.2 | 7.2 | E | Y | N | A | 9 | 30 | Data sheet. Resets above 30.2 V |
| CM-1  Cellular modem | 4.8 | 4.8 | E | Y | N | A | 9 | 36 | Data sheet |
| ST-1  Satellite terminal | 21 | 21 | E | Y | N | A | 12 | 32 | Data sheet, 1-minute poll |
| XMT  Pressure / temperature transmitter | 0.8 | 0.8 | E | Y | N | B | 10.5 | 30 | Data sheet |
| FC-1  Flow computer with ultrasonic meter | 17 | 17 | E | Y | N | B | 18 | 30 | Data sheet, per run |
| MM-1  Methane point monitor | 9.5 | 9.5 | E | Y | N | B | 18 | 32 | Data sheet |
| CV  Control valve actuator, modulating | 12 | 12 | E | Y | Y | B | 20.4 | 27.6 | Pilot estimate. 27.6 V maximum, so fed at regulated 24 V |
| VA-1  Mainline valve actuator, electronics | 5.5 | 5.5 | E | Y | N | A | 21.6 | 31.2 | Data sheet |
| VA-1H  Mainline valve actuator, heater | 40 | 4 | H | N | N | A | 21.6 | 31.2 | Full 40 W whenever the thermostat is closed; share of time from air temperature. Load list used 10% duty |
| CIP-1  Methanol injection pump, Nov-Mar | 21.7 | 21.7 | M | N | N | B | 22 | 31 | 62 W at 35%. Pilot log confirms 35%, not temperature dependent |
| GC-1  Gas chromatograph | 48 | 48 | C | Y | Y | C | 21 | 27 | Trips at 27.5 V, so fed at regulated 24 V |
| CP-1  Cathodic protection converter | 72 | 72 | D | N | N | D | 20 | 32 | Data sheet |
| Array derates by district (ES-E-310 Table 1) |   |   |   |   |   |   |   |   |   |
| Station | Code | Soiling | Temperature, winter | Mismatch, wiring | Controller | Aging, year 20 | Product used | Product, exact | Note |
| Matagorda Coast | PSX | 0.95 | 0.97 | 0.94 | 0.95 | 0.86 | 0.71 | 0.7077 | Table 1 rounds the product to two places; same here |
| Piney Woods | CXO | 0.95 | 0.97 | 0.94 | 0.95 | 0.86 | 0.71 | 0.7077 | Table 1 rounds the product to two places; same here |
| Brush Country | COT | 0.93 | 0.965 | 0.94 | 0.95 | 0.86 | 0.69 | 0.6892 | Table 1 rounds the product to two places; same here |
| Trans-Pecos | FST | 0.9 | 0.97 | 0.94 | 0.95 | 0.86 | 0.67 | 0.6704 | Table 1 rounds the product to two places; same here |
| Panhandle | PYX | 0.93 | 0.965 | 0.94 | 0.95 | 0.86 | 0.69 | 0.6892 | Table 1 rounds the product to two places; same here |
| Standard package sizes |   |   |   |   |   |   |   |   |   |
|   | Size 1 | Size 2 | Size 3 | Unit |   |   |   |   | Basis |
| Array rating for calculation, STC | 1.72 | 1.72 | 2.88 | kW |   |   |   |   | Size 1 and 2: 4 x 430 W modules of 21.0 sq ft = 84 sq ft. Size 3: 6 x 480 W or 7 x 430 W |
| Battery blocks used for calculation | 8 | 16 | 16 | no. |   |   |   |   | 2.56 kWh, 50 lb each (Component survey). Size 2 and 3 battery is twice Size 1 |
| Battery rated energy | 20.48 | 40.96 | 40.96 | kWh |   |   |   |   | At 25 C |
| Usable energy, end of life | 14 | 28 | 28 | kWh |   |   |   |   | SP-E-3420 item 4.2 |
| Valve reserve, at sites with a mainline valve | 0.75 | 1.5 | 1.5 | kWh |   |   |   |   | SP-E-3420 item 4.14. Must not be less than the next line |
| check: reading error + 2 strokes on 2 actuators (1 on Size 1) | 0.744 | 1.488 | 1.488 | kWh |   |   |   |   | Strokes must survive the worst reading error |
| Net charging power at STC, required of supplier | 1530 | 1530 | 2570 | W |   |   |   |   | Array STC x wiring 0.94 x controller 0.95 (the two derates the supplier controls). SP-E-3420 item 4.1 |

**Sheet: Sites**

| Sites, device quantities and size assignment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Register Rev 6 and LL-IGR-001 Rev C. The size in column H may be changed (1, 2 or 3) to test another package at a site. |   |   |   |   |   |   |   |   |   |   | Class | E | E | E | E |
|   |   |   |   |   |   |   |   |   |   |   | Design W each | 8.8128 | 5.8752 | 25.704 | 0.9792 |
| Site | Name | County | Type | RMV | Station | Wind, mph | Size | Power source | Module limit, sq ft | Array in calc, kW | Battery usable, kWh | RTU-1 | CM-1 | ST-1 | XMT |
| MLV-003 | Tres Palacios East | Matagorda | Mainline valve | N | PSX | 152 | 1 | PV | 90 | 1.72 | 14 | 1 | 1 |   | 3 |
| MLV-007 | Caney Creek | Matagorda | Mainline valve | Y | PSX | 150 | 1 | PV | 90 | 1.72 | 14 | 1 | 1 |   | 3 |
| MLV-011 | Linnville Bayou | Brazoria | Mainline valve | Y | PSX | 150 | 2 | PV | 90 | 1.72 | 28 | 1 |   | 1 | 3 |
| MLV-012 | Jones Creek | Brazoria | Mainline valve | N | PSX | 155 | 1 | PV | 90 | 1.72 | 14 | 1 | 1 |   | 3 |
| MS-104 | Markham Interconnect | Matagorda | Meter station | - | PSX | 148 | 2 | PV | 90 | 1.72 | 28 | 1 | 1 |   | 4 |
| MS-109 | Old Ocean Delivery | Brazoria | Meter station | - | PSX | 148 | 2 | Utility | 90 | 1.72 | 28 | 1 |   | 1 | 6 |
| MLV-021 | Peach Creek | Montgomery | Mainline valve | N | CXO | 130 | 1 | PV | 180 | 1.72 | 14 | 1 | 1 |   | 3 |
| MLV-024 | Dacus | Montgomery | Mainline valve | Y | CXO | 124 | 2 | PV | 180 | 1.72 | 28 | 1 | 1 |   | 3 |
| MLV-026 | Big Creek | San Jacinto | Mainline valve (dual) | N | CXO | 126 | 2 | Utility | 180 | 3.44 | 28 | 1 | 1 |   | 3 |
| MS-118 | Roans Prairie Receipt | Grimes | Meter station | - | CXO | 122 | 2 | PV | 180 | 1.72 | 28 | 1 | 1 |   | 5 |
| MLV-033 | Fowlerton | La Salle | Mainline valve | N | COT | 118 | 1 | PV | 180 | 1.72 | 14 | 1 | 1 |   | 3 |
| MLV-036 | San Miguel Creek | McMullen | Mainline valve | Y | COT | 118 | 2 | PV | 180 | 1.72 | 28 | 1 |   | 1 | 3 |
| MLV-038 | Derby | Frio | Mainline valve (dual) | Y | COT | 115 | 2 | PV | 180 | 1.72 | 28 | 1 | 1 |   | 3 |
| MS-125 | Three Rivers Receipt | Live Oak | Meter station | - | COT | 121 | 3 | PV | 180 | 2.88 | 28 | 1 | 1 |   | 4 |
| MLV-052 | Coyanosa Draw | Pecos | Mainline valve | N | FST | 112 | 1 | PV | 180 | 1.72 | 14 | 1 |   | 1 | 3 |
| MLV-055 | Tunas Creek | Pecos | Mainline valve (dual) | Y | FST | 112 | 3 | PV | 180 | 2.88 | 28 | 1 |   | 1 | 3 |
| MS-141 | Gomez Plant Tailgate | Pecos | Meter station | - | FST | 112 | 3 | PV | 180 | 2.88 | 28 | 1 | 1 |   | 5 |
| MLV-058 | Hovey Road | Pecos | Mainline valve | N | FST | 112 | 1 | PV | 180 | 1.72 | 14 | 1 | 1 |   | 3 |
| MLV-071 | Wolf Creek | Ochiltree | Mainline valve | N | PYX | 114 | 2 | PV | 180 | 1.72 | 28 | 1 | 1 |   | 3 |
| MLV-074 | Kiowa Creek | Lipscomb | Mainline valve (dual) | Y | PYX | 114 | 3 | PV | 180 | 2.88 | 28 | 1 |   | 1 | 3 |
| MLV-077 | Higgins | Lipscomb | Mainline valve | N | PYX | 114 | 2 | PV | 180 | 1.72 | 28 | 1 | 1 |   | 3 |
| MS-152 | Perryton South Receipt | Ochiltree | Meter station | - | PYX | 114 | 2 | PV | 180 | 1.72 | 28 | 1 | 1 |   | 4 |
| Count, PV sites |   |   |   |   |   | Size 1 | 7 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Size 2 | 9 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Size 3 | 4 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Utility | 2 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Loads**

| Design loads, battery requirement and set points by site |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All values at the battery bus, with spare, converter, cable and own consumption included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Station | Electronics and own use, W | Valve heaters when on, W | Methanol pump, W avg Nov-Mar | GC, W | CP, W | Priority 1 + methanol, January, kWh/d | GC + CP, kWh/d | Load list Rev C design, kWh/d | Design basis, January, all loads, kWh/d | 5 d Priority 1 + methanol, kWh | 3 d GC + CP, kWh | Control loads for hold time, kWh | Valve reserve, kWh | Required usable, kWh |
| MLV-003 | PSX | 32.3576 | 40.8 | 0 | 0 | 0 | 1.0106 | 0 | 0.6883 | 1.0106 | 5.0528 | 0 | 1.6853 | 0.75 | 7.4881 |
| MLV-007 | PSX | 43.9856 | 40.8 | 0 | 0 | 0 | 1.2896 | 0 | 0.9619 | 1.2896 | 6.4482 | 0 | 1.6853 | 0.75 | 8.8835 |
| MLV-011 | PSX | 63.8144 | 40.8 | 22.134 | 0 | 0 | 2.2967 | 0 | 2.0534 | 2.2967 | 11.4837 | 0 | 2.1612 | 1.5 | 15.1449 |
| MLV-012 | PSX | 32.3576 | 40.8 | 0 | 0 | 0 | 1.0106 | 0 | 0.6883 | 1.0106 | 5.0528 | 0 | 1.6853 | 0.75 | 7.4881 |
| MS-104 | PSX | 74.6663 | 0 | 22.134 | 0 | 0 | 2.3265 | 0 | 2.1715 | 2.3265 | 11.6323 | 0 | 0.5445 | 0 | 12.1768 |
| MS-109 | PSX | 153.695 | 0 | 22.134 | 62.5021 | 73.44 | 4.2231 | 3.2626 | 7.465 | 7.4858 | 21.1157 | 9.7878 | 1.0204 | 0 | 31.924 |
| MLV-021 | CXO | 32.3576 | 40.8 | 0 | 0 | 0 | 1.1966 | 0 | 0.6883 | 1.1966 | 5.9832 | 0 | 1.6853 | 0.75 | 8.4185 |
| MLV-024 | CXO | 43.9856 | 40.8 | 0 | 0 | 0 | 1.4757 | 0 | 0.9619 | 1.4757 | 7.3786 | 0 | 1.6853 | 1.5 | 10.5639 |
| MLV-026 | CXO | 50.7176 | 81.6 | 22.134 | 0 | 0 | 2.5709 | 0 | 1.8605 | 2.5709 | 12.8546 | 0 | 2.826 | 1.5 | 17.1807 |
| MS-118 | CXO | 75.6455 | 0 | 22.134 | 0 | 0 | 2.3643 | 0 | 2.1946 | 2.3643 | 11.8217 | 0 | 0.5445 | 0 | 12.3662 |
| MLV-033 | COT | 32.3576 | 40.8 | 0 | 0 | 0 | 1.0902 | 0 | 0.6883 | 1.0902 | 5.451 | 0 | 1.6853 | 0.75 | 7.8863 |
| MLV-036 | COT | 63.8144 | 40.8 | 22.134 | 0 | 0 | 2.3764 | 0 | 2.0534 | 2.3764 | 11.8819 | 0 | 2.1612 | 1.5 | 15.5431 |
| MLV-038 | COT | 50.7176 | 81.6 | 0 | 0 | 0 | 1.8335 | 0 | 1.2355 | 1.8335 | 9.1677 | 0 | 2.826 | 1.5 | 13.4938 |
| MS-125 | COT | 74.6663 | 0 | 22.134 | 0 | 73.44 | 2.3341 | 1.7626 | 4.2451 | 4.0967 | 11.6706 | 5.2877 | 0.5445 | 0 | 17.5028 |
| MLV-052 | FST | 52.1864 | 40.8 | 0 | 0 | 0 | 1.7969 | 0 | 1.1549 | 1.7969 | 8.9843 | 0 | 2.1612 | 0.75 | 11.8955 |
| MLV-055 | FST | 70.5464 | 81.6 | 22.134 | 0 | 0 | 3.2713 | 0 | 2.327 | 3.2713 | 16.3564 | 0 | 3.3019 | 1.5 | 21.1583 |
| MS-141 | FST | 91.2711 | 0 | 22.134 | 62.5021 | 0 | 2.7636 | 1.5001 | 3.9226 | 4.2636 | 13.8178 | 4.5002 | 0.5445 | 0 | 18.8625 |
| MLV-058 | FST | 32.3576 | 40.8 | 0 | 0 | 0 | 1.321 | 0 | 0.6883 | 1.321 | 6.6049 | 0 | 1.6853 | 0.75 | 9.0402 |
| MLV-071 | PYX | 32.3576 | 40.8 | 0 | 0 | 0 | 1.8153 | 0 | 0.6883 | 1.8153 | 9.0766 | 0 | 1.6853 | 1.5 | 12.2619 |
| MLV-074 | PYX | 70.5464 | 81.6 | 22.134 | 0 | 0 | 4.0303 | 0 | 2.327 | 4.0303 | 20.1513 | 0 | 3.3019 | 1.5 | 24.9532 |
| MLV-077 | PYX | 43.9856 | 40.8 | 22.134 | 0 | 0 | 2.6256 | 0 | 1.5869 | 2.6256 | 13.1281 | 0 | 1.6853 | 1.5 | 16.3134 |
| MS-152 | PYX | 81.3983 | 40.8 | 22.134 | 0 | 0 | 3.5235 | 0 | 2.4451 | 3.5235 | 17.6176 | 0 | 1.6853 | 1.5 | 20.8029 |
| MS-109 does not carry the 5 d + 3 d requirement; on utility charging the battery only rides through outages. See Decisions, D2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load list difference: heater at 10% duty instead of thermostat duty; 20% spare on heaters, pump and CP; no converter, cable or own-consumption losses. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Monthly**

| Monthly means, design month and recovery |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ES-E-310 3.3, 3.4 and 3.7. Means are live from sheet Weather. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plane-of-array irradiation, 45 deg, kWh/m2-day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |   |   |
| PSX |   | 3.9114 | 3.9271 | 4.3573 | 4.3464 | 4.6559 | 4.9791 | 5.0533 | 5.1738 | 5.2276 | 4.9811 | 4.4137 | 3.9286 |   |   |
| CXO |   | 3.9294 | 4.2766 | 4.6172 | 4.7599 | 4.8338 | 5.2486 | 5.0594 | 5.1095 | 5.2258 | 5.0476 | 4.1434 | 4.0984 |   |   |
| COT |   | 4.2503 | 4.3902 | 4.8949 | 4.6299 | 4.8622 | 5.0586 | 5.1981 | 5.4602 | 5.4846 | 5.4823 | 4.583 | 4.854 |   |   |
| FST |   | 5.6956 | 5.7086 | 6.2473 | 6.1971 | 5.9138 | 5.7645 | 5.7591 | 5.9551 | 6.0121 | 6.1743 | 5.7555 | 5.6931 |   |   |
| PYX |   | 5.0568 | 5.2481 | 5.5903 | 5.6354 | 5.7988 | 5.9056 | 5.9476 | 6.0131 | 5.9249 | 5.843 | 5.2946 | 4.8403 |   |   |
| Valve heater duty, share of time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |   |   |
| PSX |   | 0.2356 | 0.1899 | 0.0371 | 0.0006 | 0 | 0 | 0 | 0 | 0 | 0.0012 | 0.0506 | 0.2321 |   |   |
| CXO |   | 0.411 | 0.2785 | 0.0986 | 0.0243 | 0 | 0 | 0 | 0 | 0 | 0.0199 | 0.1871 | 0.3504 |   |   |
| COT |   | 0.3091 | 0.1772 | 0.0597 | 0.0024 | 0 | 0 | 0 | 0 | 0 | 0.0148 | 0.1063 | 0.3163 |   |   |
| FST |   | 0.5132 | 0.4534 | 0.2461 | 0.0748 | 0.0041 | 0 | 0 | 0 | 0.007 | 0.1329 | 0.3168 | 0.5101 |   |   |
| PYX |   | 0.7835 | 0.7136 | 0.5354 | 0.2641 | 0.0519 | 0.0015 | 0 | 0.0005 | 0.0455 | 0.2492 | 0.5609 | 0.7552 |   |   |
| Battery compartment heat, W average |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |   |   |
| PSX |   | 0.1354 | 0.3352 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.128 |   |   |
| CXO |   | 0.7349 | 0.5771 | 0.0491 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0472 | 1.0833 |   |   |
| COT |   | 0.455 | 0.469 | 0.0054 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0201 | 0.538 |   |   |
| FST |   | 1.7433 | 1.635 | 0.1129 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2028 | 1.7184 |   |   |
| PYX |   | 11.3152 | 6.4281 | 2.4083 | 0.0045 | 0 | 0 | 0 | 0 | 0 | 0.122 | 2.6507 | 8.5353 |   |   |
| Tilt check: recorded mean irradiation in December and January at each tilt (kWh/m2-day). 45 degrees is within 4% of the best at every station. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station |   | 30 deg | 45 deg | 60 deg | 45 vs best |   |   |   |   |   |   |   |   |   |   |
| PSX |   | 3.73 | 3.92 | 3.91 | 1 |   |   |   |   |   |   |   |   |   |   |
| CXO |   | 3.78 | 4.01 | 4.04 | 0.9926 |   |   |   |   |   |   |   |   |   |   |
| COT |   | 4.3 | 4.55 | 4.56 | 0.9978 |   |   |   |   |   |   |   |   |   |   |
| FST |   | 5.23 | 5.69 | 5.82 | 0.9777 |   |   |   |   |   |   |   |   |   |   |
| PYX |   | 4.46 | 4.95 | 5.15 | 0.9612 |   |   |   |   |   |   |   |   |   |   |
| Ratio of array output to design load, all priorities, by month. Required: not less than 1.2 in the lowest month (ES-E-310 3.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Station | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | Lowest | Array, kWh/d in that month |
| MLV-003 | PSX | 4.7267 | 4.9412 | 6.5456 | 6.8296 | 7.3216 | 7.8298 | 7.9464 | 8.136 | 8.2205 | 7.8209 | 6.5241 | 4.7645 | 4.7267 | 4.7766 |
| MLV-007 | PSX | 3.7039 | 3.8377 | 4.8728 | 5.0252 | 5.3861 | 5.7599 | 5.8457 | 5.9852 | 6.0474 | 5.7557 | 4.8768 | 3.7306 | 3.7039 | 4.7766 |
| MLV-011 | PSX | 2.0797 | 2.1251 | 2.5349 | 3.4643 | 3.7125 | 3.9701 | 4.0293 | 4.1254 | 4.1683 | 3.9687 | 2.5517 | 2.0922 | 2.0797 | 4.7766 |
| MLV-012 | PSX | 4.7267 | 4.9412 | 6.5456 | 6.8296 | 7.3216 | 7.8298 | 7.9464 | 8.136 | 8.2205 | 7.8209 | 6.5241 | 4.7645 | 4.7267 | 4.7766 |
| MS-104 | PSX | 2.0532 | 2.0572 | 2.2904 | 2.962 | 3.1729 | 3.3931 | 3.4437 | 3.5258 | 3.5625 | 3.3945 | 2.3201 | 2.0624 | 2.0532 | 4.7766 |
| MS-109 | PSX | 0.6381 | 0.6402 | 0.7111 | 0.7636 | 0.818 | 0.8747 | 0.8878 | 0.9089 | 0.9184 | 0.8751 | 0.7203 | 0.6409 | 0.6381 | 4.7766 |
| MLV-021 | CXO | 4.01 | 4.9122 | 6.4493 | 7.2625 | 7.6013 | 8.2536 | 7.956 | 8.0348 | 8.2178 | 7.7429 | 5.2655 | 4.3685 | 4.01 | 4.7986 |
| MLV-024 | CXO | 3.2517 | 3.8909 | 4.8888 | 5.3849 | 5.5918 | 6.0717 | 5.8528 | 5.9107 | 6.0453 | 5.7332 | 4.0805 | 3.5129 | 3.2517 | 4.7986 |
| MLV-026 | CXO | 0.7056 | 2.727 | 4.8243 | 7.5455 | 7.7652 | 8.7455 | 8.2453 | 8.5305 | 9.01 | 7.2833 | 1.2754 | 0.6927 | 0.6927 | 1.7046 |
| MS-118 | CXO | 2.0296 | 2.2124 | 2.4015 | 3.2018 | 3.2515 | 3.5305 | 3.4032 | 3.4369 | 3.5152 | 3.3953 | 2.1552 | 2.1094 | 2.0296 | 4.7986 |
| MLV-033 | COT | 4.6269 | 5.42 | 6.956 | 7.0546 | 7.4305 | 7.7307 | 7.944 | 8.3444 | 8.3818 | 8.2245 | 6.1726 | 5.241 | 4.6269 | 5.0442 |
| MLV-036 | COT | 2.1226 | 2.3183 | 2.7385 | 3.5823 | 3.7677 | 3.9199 | 4.0281 | 4.2311 | 4.25 | 4.2083 | 2.5096 | 2.415 | 2.1226 | 5.0442 |
| MLV-038 | COT | 2.7511 | 3.3073 | 4.3541 | 4.4971 | 4.7406 | 4.9322 | 5.0682 | 5.3237 | 5.3475 | 5.2207 | 3.8145 | 3.1148 | 2.7511 | 5.0442 |
| MS-125 | COT | 2.0617 | 2.1294 | 2.3807 | 2.5884 | 2.7182 | 2.8281 | 2.9061 | 3.0526 | 3.0662 | 3.0649 | 2.2288 | 2.3534 | 2.0617 | 8.4461 |
| MLV-052 | FST | 3.6528 | 3.7901 | 4.812 | 5.3867 | 5.424 | 5.3039 | 5.299 | 5.4793 | 5.5016 | 5.1464 | 4.2312 | 3.6586 | 3.6528 | 6.5637 |
| MLV-055 | FST | 3.3596 | 3.4952 | 4.45 | 6.5 | 6.7081 | 6.5696 | 6.5635 | 6.7869 | 6.7968 | 6.0993 | 3.8972 | 3.365 | 3.3596 | 10.9903 |
| MS-141 | FST | 2.5777 | 2.5851 | 2.8536 | 3.2401 | 3.092 | 3.0139 | 3.0111 | 3.1136 | 3.1434 | 3.2282 | 2.6276 | 2.5769 | 2.5769 | 10.9853 |
| MLV-058 | FST | 4.9688 | 5.2219 | 7.0565 | 8.4031 | 8.7308 | 8.5541 | 8.5462 | 8.837 | 8.8435 | 7.8475 | 6.0756 | 4.9803 | 4.9688 | 6.5637 |
| MLV-071 | PYX | 3.3059 | 3.8219 | 4.8831 | 6.4603 | 8.3178 | 9.0086 | 9.0893 | 9.1831 | 8.5636 | 6.7754 | 4.5224 | 3.3381 | 3.3059 | 6.0014 |
| MLV-074 | PYX | 2.4933 | 2.7618 | 3.3354 | 5.0665 | 6.4207 | 6.9197 | 6.9806 | 7.0531 | 6.6065 | 5.3165 | 3.1069 | 2.4612 | 2.4612 | 9.6187 |
| MLV-077 | PYX | 2.2857 | 2.5527 | 3.0589 | 5.0886 | 6.2199 | 6.6303 | 6.6864 | 6.7567 | 6.3914 | 5.3237 | 2.8565 | 2.2695 | 2.2695 | 5.7445 |
| MS-152 | PYX | 1.7032 | 1.866 | 2.1633 | 3.0232 | 3.4335 | 3.5851 | 3.6132 | 3.652 | 3.5192 | 3.1514 | 2.0285 | 1.6752 | 1.6752 | 5.7445 |
| Recovery: required not less than 90% (ES-E-310 3.7). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Size matrix**

| Every site tested in every size |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recorded results from the same method, run outside this workbook; spot-check by changing column H on sheet Sites. Chosen size: the smallest that passes every test, moved up one where snow requires it and a larger size cures it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Size | Chosen | Array / load | Recovery | Battery margin, kWh | Availability | Longest loss, h | Lowest energy, kWh | GC gap, h | CP gap, d | Stress availability | Snow availability | Fails |
| MLV-003 | 1 | chosen | 4.7267 | 3.6316 | 6.5119 | 1 | 0 | 4.4636 | - | - | 1 | 1 |   |
| MLV-003 | 2 |   | 4.7267 | 1.8158 | 19.7619 | 1 | 0 | 17.7136 | - | - | 1 | 1 |   |
| MLV-003 | 3 |   | 4.7267 | 1.8158 | 19.7619 | 1 | 0 | 17.7136 | - | - | 1 | 1 | array exceeds 90 sq ft |
| MLV-007 | 1 | chosen | 3.7039 | 3.3625 | 5.1165 | 1 | 0 | 2.0657 | - | - | 1 | 1 |   |
| MLV-007 | 2 |   | 3.7039 | 1.6812 | 18.3665 | 1 | 0 | 15.3157 | - | - | 1 | 1 |   |
| MLV-007 | 3 |   | 3.7039 | 1.6812 | 18.3665 | 1 | 0 | 15.3157 | - | - | 1 | 1 | array exceeds 90 sq ft |
| MLV-011 | 1 |   | 2.0797 | 2.3913 | -0.3949 | 0.9985 | 90.037 | 0 | - | - | 0.9968 | 0.9985 | 5 d + 3 d + reserve; availability; pump off over 24 h; under 10% left on worst day |
| MLV-011 | 2 | chosen | 2.0797 | 1.1957 | 12.8551 | 1 | 0 | 3.1649 | - | - | 0.9996 | 1 |   |
| MLV-011 | 3 |   | 2.0797 | 1.1957 | 12.8551 | 1 | 0 | 3.1649 | - | - | 0.9996 | 1 | array exceeds 90 sq ft |
| MLV-012 | 1 | chosen | 4.7267 | 3.6316 | 6.5119 | 1 | 0 | 4.4636 | - | - | 1 | 1 |   |
| MLV-012 | 2 |   | 4.7267 | 1.8158 | 19.7619 | 1 | 0 | 17.7136 | - | - | 1 | 1 |   |
| MLV-012 | 3 |   | 4.7267 | 1.8158 | 19.7619 | 1 | 0 | 17.7136 | - | - | 1 | 1 | array exceeds 90 sq ft |
| MS-104 | 1 |   | 2.0532 | 2.3627 | 1.8232 | 0.9992 | 53.562 | 0 | - | - | 0.9982 | 0.9992 | availability; pump off over 24 h; under 10% left on worst day |
| MS-104 | 2 | chosen | 2.0532 | 1.1813 | 15.8232 | 1 | 0 | 5.8914 | - | - | 0.9999 | 1 |   |
| MS-104 | 3 |   | 2.0532 | 1.1813 | 15.8232 | 1 | 0 | 5.8914 | - | - | 0.9999 | 1 | array exceeds 90 sq ft |
| MS-109 | 1 |   | 0.6381 | -2.6124 | -17.924 | 0.9436 | 252.485 | 0 | 1200 | 69 | 0.9011 | 0.9436 | array ratio; recovery; 5 d + 3 d + reserve; availability; pump off over 24 h; under 10% left on worst day; GC gap; CP gap |
| MS-109 | 2 | utility | 0.6381 | -1.3062 | -3.924 | 0.9639 | 222.764 | 0 | 1656 | 145 | 0.9225 | 0.9639 | array ratio; recovery; 5 d + 3 d + reserve; availability; pump off over 24 h; under 10% left on worst day; GC gap; CP gap |
| MS-109 | 3 |   | 0.6381 | -1.3062 | -3.924 | 0.9639 | 222.764 | 0 | 1656 | 145 | 0.9225 | 0.9639 | array exceeds 90 sq ft; array ratio; recovery; 5 d + 3 d + reserve; availability; pump off over 24 h; under 10% left on worst day; GC gap; CP gap (run with 1.72 kW, the most 90 sq ft holds) |
| MLV-021 | 1 | chosen | 4.01 | 3.4733 | 5.5815 | 1 | 0 | 3.0743 | - | - | 1 | 1 |   |
| MLV-021 | 2 |   | 4.01 | 1.7367 | 18.8315 | 1 | 0 | 16.3243 | - | - | 1 | 1 |   |
| MLV-021 | 3 |   | 6.7145 | 3.297 | 18.8315 | 1 | 0 | 21.1127 | - | - | 1 | 1 |   |
| MLV-024 | 1 |   | 3.2517 | 3.2042 | 4.1861 | 1 | 0 | 1.1208 | - | - | 0.9999 | 0.9998 | under 10% left on worst day |
| MLV-024 | 2 | chosen | 3.2517 | 1.6021 | 17.4361 | 1 | 0 | 14.3708 | - | - | 1 | 1 |   |
| MLV-024 | 3 |   | 5.4447 | 3.1624 | 17.4361 | 1 | 0 | 19.1592 | - | - | 1 | 1 |   |
| MLV-026 | 1 |   | 0.3464 | -1.5509 | -2.4307 | 0.8548 | 1334.19 | 0 | - | - | 0.8325 | 0.8548 | array ratio; recovery; 5 d + 3 d + reserve; availability; pump off over 24 h; under 10% left on worst day (in tree shade) |
| MLV-026 | 2 | utility | 0.3464 | -0.7755 | 10.8193 | 0.8723 | 1196.41 | 0 | - | - | 0.8488 | 0.8723 | array ratio; recovery; availability; pump off over 24 h; under 10% left on worst day (in tree shade) |
| MLV-026 | 3 |   | 0.6927 | -0.3645 | 10.8193 | 0.9584 | 415.485 | 0 | - | - | 0.9282 | 0.9584 | array ratio; recovery; availability; pump off over 24 h; under 10% left on worst day (in tree shade, 8 x 430 W) |
| MS-118 | 1 |   | 2.0296 | 2.3473 | 1.6338 | 0.9999 | 11.2021 | 0 | - | - | 0.9992 | 0.9996 | under 10% left on worst day |
| MS-118 | 2 | chosen | 2.0296 | 1.1737 | 15.6338 | 1 | 0 | 12.7226 | - | - | 1 | 1 |   |
| MS-118 | 3 |   | 3.3983 | 2.734 | 15.6338 | 1 | 0 | 19.617 | - | - | 1 | 1 |   |
| MLV-033 | 1 | chosen | 4.6269 | 3.8128 | 6.1137 | 1 | 0 | 4.7589 | - | - | 1 | 1 |   |
| MLV-033 | 2 |   | 4.6269 | 1.9064 | 19.3637 | 1 | 0 | 18.0089 | - | - | 1 | 1 |   |
| MLV-033 | 3 |   | 7.7473 | 3.5466 | 19.3637 | 1 | 0 | 22.6512 | - | - | 1 | 1 |   |
| MLV-036 | 1 |   | 2.1226 | 2.5726 | -0.7931 | 0.9994 | 54.1726 | 0 | - | - | 0.9988 | 0.9991 | 5 d + 3 d + reserve; availability; pump off over 24 h; under 10% left on worst day |
| MLV-036 | 2 | chosen | 2.1226 | 1.2863 | 12.4569 | 1 | 0 | 5.5583 | - | - | 1 | 1 |   |
| MLV-036 | 3 |   | 3.5542 | 2.9265 | 12.4569 | 1 | 0 | 13.3811 | - | - | 1 | 1 |   |
| MLV-038 | 1 |   | 2.7511 | 3.096 | 1.2562 | 0.9995 | 47.505 | 0 | - | - | 0.9994 | 0.9993 | under 10% left on worst day |
| MLV-038 | 2 | chosen | 2.7511 | 1.548 | 14.5062 | 1 | 0 | 6.2895 | - | - | 1 | 1 |   |
| MLV-038 | 3 |   | 4.6064 | 3.1882 | 14.5062 | 1 | 0 | 12.427 | - | - | 1 | 1 |   |
| MS-125 | 1 |   | 1.2313 | 0.9137 | -3.5028 | 0.999 | 46.6717 | 0 | - | 17 | 0.9981 | 0.9987 | 5 d + 3 d + reserve; availability; pump off over 24 h; under 10% left on worst day; CP gap |
| MS-125 | 2 |   | 1.2313 | 0.4568 | 10.4972 | 1 | 1.3096 | 0 | - | 14 | 0.9998 | 0.9996 | recovery; under 10% left on worst day |
| MS-125 | 3 | chosen | 2.0617 | 2.0971 | 10.4972 | 1 | 0 | 9.6476 | - | 6 | 1 | 1 |   |
| MLV-052 | 1 | chosen | 3.6528 | 4.5966 | 2.1045 | 1 | 0 | 3.8494 | - | - | 1 | 0.9999 |   |
| MLV-052 | 2 |   | 3.6528 | 2.2983 | 15.3545 | 1 | 0 | 17.0994 | - | - | 1 | 1 |   |
| MLV-052 | 3 |   | 6.1164 | 4.4326 | 15.3545 | 1 | 0 | 20.8232 | - | - | 1 | 1 |   |
| MLV-055 | 1 |   | 2.0065 | 3.1748 | -6.4083 | 0.9995 | 56.493 | 0 | - | - | 0.9993 | 0.9992 | 5 d + 3 d + reserve; availability; pump off over 24 h; under 10% left on worst day |
| MLV-055 | 2 |   | 2.0065 | 1.5874 | 6.8417 | 1 | 0 | 1.686 | - | - | 0.9998 | 0.9998 | under 10% left on worst day |
| MLV-055 | 3 | chosen | 3.3596 | 3.7217 | 6.8417 | 1 | 0 | 10.8958 | - | - | 1 | 1 |   |
| MS-141 | 1 |   | 1.539 | 2.2156 | -4.8625 | 0.9999 | 15.4346 | 0 | 168 | - | 0.9996 | 0.9995 | 5 d + 3 d + reserve; under 10% left on worst day; GC gap |
| MS-141 | 2 |   | 1.539 | 1.1078 | 9.1375 | 1 | 0 | 7.3886 | 96 | - | 1 | 1 | GC gap |
| MS-141 | 3 | chosen | 2.5769 | 3.2411 | 9.1375 | 1 | 0 | 14.0865 | 0 | - | 1 | 1 |   |
| MLV-058 | 1 | chosen | 4.9688 | 5.0554 | 4.9598 | 1 | 0 | 7.4833 | - | - | 1 | 1 |   |
| MLV-058 | 2 |   | 4.9688 | 2.5277 | 18.2098 | 1 | 0 | 20.7333 | - | - | 1 | 1 |   |
| MLV-058 | 3 |   | 8.3199 | 4.662 | 18.2098 | 1 | 0 | 22.6118 | - | - | 1 | 1 |   |
| MLV-071 | 1 |   | 3.3059 | 4.0365 | 2.4881 | 1 | 0 | 6.4363 | - | - | 1 | 0.9981 | snow case below 99.95%; Size 2 cures it |
| MLV-071 | 2 | chosen | 3.3059 | 2.0183 | 15.7381 | 1 | 0 | 19.6863 | - | - | 1 | 1 |   |
| MLV-071 | 3 |   | 5.5355 | 3.9697 | 15.7381 | 1 | 0 | 22.1067 | - | - | 1 | 1 |   |

… (9 more rows in the original file)

**Sheet: Voltage**

| Voltage: devices, actuator cable and array |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ES-E-310 section 5 and 6; DS-IGR-010. |   |   |   |   |   |   |   |   |   |   |   |
| Terminal box limits | Value | Unit |   |   |   |   |   |   |   |   |   |
| Maximum, continuous | 29 | V |   |   |   |   |   |   |   |   |   |
| Maximum, instantaneous | 30 | V |   |   |   |   |   |   |   |   |   |
| Minimum, Group V energized | 24 | V |   |   |   |   |   |   |   |   |   |
| Actuator minimum at its terminals | 21.6 | V |   |   |   |   |   |   |   |   |   |
| Actuator starting current | 38 | A |   |   |   |   |   |   |   |   |   |
| Actuator running current | 16 | A |   |   |   |   |   |   |   |   |   |
| Conductor temperature for sizing | 50 | C |   |   |   |   |   |   |   |   |   |
| Battery absorption, LFP | 28.4 | V |   |   |   |   |   |   |   |   |   |
| Device supply window against terminal box limits |   |   |   |   |   |   |   |   |   |   |   |
| Device | Min V | Max V | Fed at | High V | Low V | OK high? | OK low? |   |   |   |   |
| RTU-1  Remote terminal unit | 9 | 30 | bus | 29 | 24 | yes | yes |   |   |   |   |
| CM-1  Cellular modem | 9 | 36 | bus | 29 | 24 | yes | yes |   |   |   |   |
| ST-1  Satellite terminal | 12 | 32 | bus | 29 | 24 | yes | yes |   |   |   |   |
| XMT  Pressure / temperature transmitter | 10.5 | 30 | bus | 29 | 24 | yes | yes |   |   |   |   |
| FC-1  Flow computer with ultrasonic meter | 18 | 30 | bus | 29 | 24 | yes | yes |   |   |   |   |
| MM-1  Methane point monitor | 18 | 32 | bus | 29 | 24 | yes | yes |   |   |   |   |
| CV  Control valve actuator, modulating | 20.4 | 27.6 | 24.0 V ±2% | 24.48 | 23.52 | yes | yes |   |   |   |   |
| VA-1  Mainline valve actuator, electronics | 21.6 | 31.2 | bus | 29 | 24 | yes | yes |   |   |   |   |
| VA-1H  Mainline valve actuator, heater | 21.6 | 31.2 | bus | 29 | 24 | yes | yes |   |   |   |   |
| CIP-1  Methanol injection pump, Nov-Mar | 22 | 31 | bus | 29 | 24 | yes | yes |   |   |   |   |
| GC-1  Gas chromatograph | 21 | 27 | 24.0 V ±2% | 24.48 | 23.52 | yes | yes |   |   |   |   |
| CP-1  Cathodic protection converter | 20 | 32 | bus | 29 | 24 | yes | yes |   |   |   |   |
| Lead-acid with temperature compensation: 2.40 V x 12 cells = 28.8 V at 25 C, rising about 0.005 V per cell per C. At -12 C (10 F) that is |   |   |   |   |   |   |   | 31.02 | V |   |   |
| Existing sites MLV-072 and MS-151 logged 30.7 to 30.9 V on mornings of 6 to 11 F while the RTU reset. RTU-1 resets above 30.2 V. LFP is charged at 28.4 V, not compensated, so this cannot recur. |   |   |   |   |   |   |   |   |   |   |   |
| Actuator field cable (by PBGT): size for the 38 A start, not only 5% at 16 A |   |   |   |   |   |   |   |   |   |   |   |
| Site | Route, ft | Actuators | Max loop ohm, 5% at 16 A | Max loop ohm, 38 A start | Allowed ohm/1,000 ft at 20 C | Cable, AWG | Drop at 38 A, hot, V | At actuator, V | OK? | Today’s rules: bus at 23.0 V, cable for 5% at 16 A only. At actuator, V | Note |
| MLV-003 | 48 | 1 | 0.075 | 0.0632 | 0.5885 | 6 | 1.9983 | 22.0017 | yes | 21.0017 |   |
| MLV-007 | 62 | 1 | 0.075 | 0.0632 | 0.4556 | 4 | 1.6329 | 22.3671 | yes | 20.4189 |   |
| MLV-011 | 210 | 1 | 0.075 | 0.0632 | 0.1345 | 1/0 | 2.141 | 21.859 | yes | 20.3237 | Larger than 2 AWG: splice to 2 AWG tails at the actuator |
| MLV-012 | 40 | 1 | 0.075 | 0.0632 | 0.7062 | 6 | 1.6652 | 22.3348 | yes | 21.3348 |   |
| MLV-021 | 44 | 1 | 0.075 | 0.0632 | 0.642 | 6 | 1.8317 | 22.1683 | yes | 21.1683 |   |
| MLV-024 | 55 | 1 | 0.075 | 0.0632 | 0.5136 | 6 | 2.2897 | 21.7103 | yes | 20.7103 |   |
| MLV-026 | 50 | 2 | 0.075 | 0.0632 | 0.565 | 6 | 2.0815 | 21.9185 | yes | 20.9185 |   |
| MLV-033 | 45 | 1 | 0.075 | 0.0632 | 0.6277 | 6 | 1.8734 | 22.1266 | yes | 21.1266 |   |
| MLV-036 | 58 | 1 | 0.075 | 0.0632 | 0.487 | 4 | 1.5276 | 22.4724 | yes | 20.5854 |   |
| MLV-038 | 74 | 2 | 0.075 | 0.0632 | 0.3817 | 4 | 1.949 | 22.051 | yes | 21.051 |   |
| MLV-052 | 52 | 1 | 0.075 | 0.0632 | 0.5432 | 6 | 2.1648 | 21.8352 | yes | 20.8352 |   |
| MLV-055 | 165 | 2 | 0.075 | 0.0632 | 0.1712 | 1 | 2.1028 | 21.8972 | yes | 20.3365 | Larger than 2 AWG: splice to 2 AWG tails at the actuator |
| MLV-058 | 41 | 1 | 0.075 | 0.0632 | 0.689 | 6 | 1.7069 | 22.2931 | yes | 21.2931 |   |
| MLV-071 | 47 | 1 | 0.075 | 0.0632 | 0.601 | 6 | 1.9566 | 22.0434 | yes | 21.0434 |   |
| MLV-074 | 80 | 2 | 0.075 | 0.0632 | 0.3531 | 4 | 2.107 | 21.893 | yes | 20.893 |   |
| MLV-077 | 46 | 1 | 0.075 | 0.0632 | 0.6141 | 6 | 1.915 | 22.085 | yes | 21.085 |   |
| MS-152 | 38 | 1 | 0.075 | 0.0632 | 0.7434 | 6 | 1.582 | 22.418 | yes | 21.418 |   |
| Column K is below 21.6 V at every valve site: the contactor drops out on starting. Even with 2 AWG it is below 21.6 V at MLV-011 (19.6 V) and MLV-055 (20.3 V). |   |   |   |   |   |   |   |   |   |   |   |
| Conductor table, ES-E-310 Table 3 (ohm per 1,000 ft at 20 C) |   |   |   |   |   |   |   |   |   |   |   |
| AWG | ohm/1,000 ft |   |   |   |   |   |   |   |   |   |   |
| 6 | 0.49 |   |   |   |   |   |   |   |   |   |   |
| 4 | 0.31 |   |   |   |   |   |   |   |   |   |   |
| 2 | 0.19 |   |   |   |   |   |   |   |   |   |   |
| 1 | 0.15 |   |   |   |   |   |   |   |   |   |   |
| 1/0 | 0.12 |   |   |   |   |   |   |   |   |   |   |
| 2/0 | 0.1 |   |   |   |   |   |   |   |   |   |   |
| Array module: cold open-circuit voltage against 50 V, and hot operating voltage against battery charging |   |   |   |   |   |   |   |   |   |   |   |
| Coldest cell | -30 | C  (record low -28.7 C, Panhandle) |   |   |   |   |   |   |   |   |   |
| Hot cell: 48 C air + NOCT rise at 1,000 W/m2 | 78 | C  (118 F in shade logged at MS-133) |   |   |   |   |   |   |   |   |   |
| Voc upper tolerance | 0.03 |   |   |   |   |   |   |   |   |   |   |
| Hot wiring loss | 0.02 |   |   |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: Battery and platform**

| Battery type, weight and flood elevation |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| PS-2026-118 section 2, Component survey, ES-E-310 section 4. |   |   |   |   |   |   |   |   |
| Limit | Value | Unit |   |   |   |   |   |   |
| Platform C-2214 capacity | 1500 | lb |   |   |   |   |   |   |
| Empty enclosure, typical | 350 | lb |   |   |   |   |   |   |
| Electronics, racks, cable (assumed) | 150 | lb |   |   |   |   |   |   |
| Left for batteries | 1000 | lb |   |   |   |   |   |   |
| Battery type | Block rated, kWh | Block, lb | Depth of discharge | End-of-life | Temperature factor, Gulf | Usable per block, kWh | Most on platform, usable kWh | Reading |
| VRLA AGM (ES-E-310 4.1) | 2.28 | 132 | 0.8 | 0.8 | 0.86 | 1.2549 | 7.5295 | Blocks go in pairs. A 132 lb block is heavy for two people, more so at a platform 5 to 6 ft up. |
| Lithium iron phosphate | 2.56 | 50 | 0.9 | 0.8 | 0.95 | 1.751 | 35.0208 | Chosen. |
| Nickel-cadmium pocket plate (20 cells) | 4.8 | 480 | 1 | 0.8 | 0.92 | 3.5328 | 7.0656 | 30.0 V charging at 20 C, higher when cold: over RTU limit. 30-week delivery misses February 2027. |
| What the two coastal Size 2 sites need (12-year record, no loss) compared with lead-acid on the platform |   |   |   |   |   |   |   |   |
| Site | Least usable battery, kWh | VRLA blocks for that | VRLA weight, lb | LFP blocks, Size 2 | LFP weight, lb | Platform total with LFP, lb |   |   |
| MLV-011 | 24.8 | 20 | 2640 | 16 | 800 | 1300 |   |   |
| MS-104 | 22.1 | 18 | 2376 | 16 | 800 | 1300 |   |   |
| Underside of battery and electronics at flood-zone sites |   |   |   |   |   |   |   |   |
| Site | Zone | BFE, ft | Pad grade, ft | Underside elevation, ft | Height above pad, ft | Basis |   |   |
| MLV-003 | AE | 12 | 8.5 | 14 | 5.5 | BFE + 2 ft |   |   |
| MLV-011 | AE | 17 | 12.5 | 19 | 6.5 | BFE + 2 ft |   |   |
| MLV-012 | AE | 13 | 12 | 15 | 3 | BFE + 2 ft |   |   |
| MS-104 | AE | 31 | 28 | 33 | 5 | BFE + 2 ft |   |   |
| MLV-021 | AE | 71 | 68 | 73 | 5 | BFE + 2 ft |   |   |
| MLV-036 | A | - | 244 | 247 | 3 | No BFE published: pad + 3 ft |   |   |

**Sheet: Area classification**

| Hazardous area at each package pad |   |   |   |   |   |
|---|---|---|---|---|---|
| Distances from register Rev 6; extents from ES-E-105 as given in PS-2026-118. |   |   |   |   |   |
| Site | Nearest release source | Pad edge to source, ft | Division 2 extent, ft | Pad in Division 2? | Result |
| MLV-003 | Valve / flanges | 26 | 15 | no | Unclassified |
| MLV-007 | Valve / flanges | 31 | 15 | no | Unclassified |
| MLV-011 | Relief / blowdown vent | 44 | 25 | no | Unclassified |
| MLV-012 | Valve / flanges | 22 | 15 | no | Unclassified |
| MS-104 | Pig launcher closure | 38 | 25 | no | Unclassified |
| MS-109 | Relief / blowdown vent | 41 | 25 | no | Unclassified |
| MLV-021 | Valve / flanges | 24 | 15 | no | Unclassified |
| MLV-024 | Valve / flanges | 28 | 15 | no | Unclassified |
| MLV-026 | Valve / flanges | 22 | 15 | no | Unclassified |
| MS-118 | Relief / blowdown vent | 17 | 25 | YES | Option H, whole package. Part of the pad is inside the extent. |
| MLV-033 | Valve / flanges | 25 | 15 | no | Unclassified |
| MLV-036 | Pig launcher closure | 19 | 25 | YES | Option H, whole package. Part of the pad is inside the extent. |
| MLV-038 | Valve / flanges | 27 | 15 | no | Unclassified |
| MS-125 | Relief / blowdown vent | 52 | 25 | no | Unclassified |
| MLV-052 | Valve / flanges | 30 | 15 | no | Unclassified |
| MLV-055 | Relief / blowdown vent | 36 | 25 | no | Unclassified |
| MS-141 | Relief / blowdown vent | 60 | 25 | no | Unclassified |
| MLV-058 | Valve / flanges | 24 | 15 | no | Unclassified |
| MLV-071 | Valve / flanges | 26 | 15 | no | Unclassified |
| MLV-074 | Valve / flanges | 29 | 15 | no | Unclassified |
| MLV-077 | Valve / flanges | 23 | 15 | no | Unclassified |
| MS-152 | Valve / flanges | 11 | 15 | YES | Option H, whole package. Part of the pad is inside the extent. |
| GC sample vents (5 ft) at MS-109 and MS-141 are not at the pads, which are 41 and 60 ft from the nearest source. LFP gives off no hydrogen in normal service, so the package adds no source of its own. |   |   |   |   |   |

**Sheet: Pilot**

| Pilot MLV-022, November 2025 to March 2026: heater duty and load check |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Daily values reduced from the hourly log. Measured duty = (load x bus voltage − pump − 29.5 W electronics) / 40 W. |   |   |   |   |   |   |   |   |   |
| Date | Tmin, C | Tmax, C | Measured duty | Model duty | Difference | Finding | Value | Load list | Unit |
| 2025-11-01 | 13.556 | 22.167 | 0.004 | 0 | -0.004 | Heater duty, measured, November to March | 0.2749 | 0.1 | of time |
| 2025-11-02 | 8.944 | 21.667 | 0.007 | 0.0991 | 0.0921 | Heater duty, January | 0.5014 | 0.1 | of time |
| 2025-11-03 | 10.111 | 17.333 | 0.004 | 0 | -0.004 | Model duty, same days | 0.2685 |   | of time |
| 2025-11-04 | 7.222 | 14.889 | 0.346 | 0.3439 | -0.0021 | Root-mean-square difference, daily | 0.0507 |   | of time |
| 2025-11-05 | 10.667 | 17.833 | 0.006 | 0 | -0.006 | Electronics, heater off and pump removed | 29.5199 | 29.4 | W |
| 2025-11-06 | 8.667 | 18.833 | 0.005 | 0.154 | 0.149 | Pump run time | 0.3496 | 0.35 | of time |
| 2025-11-07 | 13.056 | 22.889 | 0.006 | 0 | -0.006 | Pump run time below 0 C | 0.3518 |   | of time |
| 2025-11-08 | 15.611 | 25.833 | 0.007 | 0 | -0.007 | Heater step | 39.8154 | 40 | W |
| 2025-11-09 | 10.5 | 24.222 | 0.006 | 0 | -0.006 |   |   |   |   |
| 2025-11-10 | 17.944 | 26 | 0.008 | 0 | -0.008 | Stroke tests (hour records) |   |   |   |
| 2025-11-11 | 10.722 | 21.611 | 0.006 | 0 | -0.006 | Hour | Air, C | Bus, V | Strokes |
| 2025-11-12 | 3 | 18.444 | 0.444 | 0.4389 | -0.0051 | 2025-11-18 10:00:00 | 19.3 | 27.23 | 2 |
| 2025-11-13 | 4.667 | 11.667 | 0.599 | 0.6001 | 0.0011 | 2025-12-16 11:00:00 | 18.7 | 27.35 | 2 |
| 2025-11-14 | 3 | 13.278 | 0.575 | 0.5694 | -0.0056 | 2026-01-20 10:00:00 | 11.2 | 26.84 | 2 |
| 2025-11-15 | 8.556 | 16.611 | 0.365 | 0.1897 | -0.1753 | 2026-02-17 14:00:00 | 25.4 | 27.34 | 2 |
| 2025-11-16 | 16.722 | 24.667 | 0.005 | 0 | -0.005 | 2026-03-17 09:00:00 | 11.8 | 27.09 | 2 |
| 2025-11-17 | 11 | 22 | 0.005 | 0 | -0.005 |   |   |   |   |
| 2025-11-18 | 13.111 | 23.056 | 0.006 | 0 | -0.006 | All five strokes were made at 11 C or warmer, at 26.8 V or more, from a generator trailer. |   |   |   |
| 2025-11-19 | 13.778 | 24.278 | 0.005 | 0 | -0.005 | They do not show that the valve strokes when cold or on a low battery. Factory test T2 covers low battery; site test S3 is repeated below 0 C. |   |   |   |
| 2025-11-20 | 13.333 | 26.167 | 0.007 | 0 | -0.007 | Heater switches on near 8 C air and off near 11 C. A single 9.25 C threshold reproduces it. |   |   |   |
| 2025-11-21 | 13 | 27.056 | 0.004 | 0 | -0.004 | 21 hours are missing on 4 and 5 December 2025; the part days are left out. |   |   |   |
| 2025-11-22 | 15.278 | 27.778 | 0.007 | 0 | -0.007 |   |   |   |   |
| 2025-11-23 | 12.389 | 24.667 | 0.003 | 0 | -0.003 |   |   |   |   |
| 2025-11-24 | 11.056 | 22.278 | 0.005 | 0 | -0.005 |   |   |   |   |
| 2025-11-25 | 7.944 | 20.889 | 0.274 | 0.2058 | -0.0682 |   |   |   |   |
| 2025-11-26 | 11.778 | 24.889 | 0.003 | 0 | -0.003 |   |   |   |   |
| 2025-11-27 | 8.111 | 16.222 | 0.21 | 0.2445 | 0.0345 |   |   |   |   |
| 2025-11-28 | 4.833 | 16.278 | 0.421 | 0.4267 | 0.0057 |   |   |   |   |
| 2025-11-29 | -0.611 | 13.778 | 0.61 | 0.6209 | 0.0109 |   |   |   |   |
| 2025-11-30 | -0.389 | 11.278 | 0.755 | 0.7262 | -0.0288 |   |   |   |   |
| 2025-12-01 | 1.778 | 13.889 | 0.594 | 0.5752 | -0.0188 |   |   |   |   |
| 2025-12-02 | 5.778 | 19.5 | 0.349 | 0.3356 | -0.0134 |   |   |   |   |
| 2025-12-03 | 5.556 | 13.222 | 0.474 | 0.4885 | 0.0145 |   |   |   |   |
| 2025-12-06 | 11 | 19.167 | 0.005 | 0 | -0.005 |   |   |   |   |
| 2025-12-07 | 14 | 27.111 | 0.007 | 0 | -0.007 |   |   |   |   |
| 2025-12-08 | 10.111 | 24.278 | 0.007 | 0 | -0.007 |   |   |   |   |
| 2025-12-09 | 16.222 | 24.944 | 0.005 | 0 | -0.005 |   |   |   |   |
| 2025-12-10 | 13.722 | 21.333 | 0.007 | 0 | -0.007 |   |   |   |   |
| 2025-12-11 | 6.111 | 21.056 | 0.249 | 0.3031 | 0.0541 |   |   |   |   |
| 2025-12-12 | 7.444 | 16.889 | 0.244 | 0.2881 | 0.0441 |   |   |   |   |
| 2025-12-13 | 8.056 | 17.111 | 0.254 | 0.2366 | -0.0174 |   |   |   |   |
| 2025-12-14 | 5.111 | 15.333 | 0.5 | 0.4391 | -0.0609 |   |   |   |   |
| 2025-12-15 | 8.444 | 23.333 | 0.265 | 0.1495 | -0.1155 |   |   |   |   |
| 2025-12-16 | 9.611 | 21.056 | 0.004 | 0 | -0.004 |   |   |   |   |
| 2025-12-17 | 14.556 | 23.778 | 0.006 | 0 | -0.006 |   |   |   |   |
| 2025-12-18 | 9.778 | 19.444 | 0.007 | 0 | -0.007 |   |   |   |   |
| 2025-12-19 | 4.944 | 14.944 | 0.461 | 0.4557 | -0.0053 |   |   |   |   |
| 2025-12-20 | 5.611 | 17 | 0.368 | 0.3824 | 0.0144 |   |   |   |   |
| 2025-12-21 | 3.333 | 12.889 | 0.592 | 0.5766 | -0.0154 |   |   |   |   |
| 2025-12-22 | 2.333 | 11.389 | 0.849 | 0.6769 | -0.1721 |   |   |   |   |
| 2025-12-23 | 8 | 18.278 | 0.356 | 0.2268 | -0.1292 |   |   |   |   |
| 2025-12-24 | 9.722 | 18.5 | 0.006 | 0 | -0.006 |   |   |   |   |
| 2025-12-25 | 2.222 | 14.833 | 0.501 | 0.5366 | 0.0356 |   |   |   |   |
| 2025-12-26 | 11.222 | 18.333 | 0.029 | 0 | -0.029 |   |   |   |   |
| 2025-12-27 | 5.444 | 18.111 | 0.38 | 0.3693 | -0.0107 |   |   |   |   |
| 2025-12-28 | 9.722 | 21.778 | 0.006 | 0 | -0.006 |   |   |   |   |
| 2025-12-29 | 6.222 | 19.944 | 0.257 | 0.3113 | 0.0543 |   |   |   |   |

… (92 more rows in the original file)

… (10 more sheets in the original file: Back-test, Shading MLV-026, Requirement trace, Checks, Sim PSX, Sim CXO, Sim COT, Sim FST, Sim PYX, Weather)

## SP-E-3420\_RevA\_PV\_Power\_Packages.docx

[Open the file](output/SP-E-3420_RevA_PV_Power_Packages.docx) · Word document, 183 KB

**SPECIFICATION SP-E-3420**

**Stand-Alone Photovoltaic Power Packages for Remote Sites**

Instrument Gas Replacement Program

Palmetto Bend Gas Transmission Company, Houston, Texas

| **Revision** | **Date** | **Description**      | **Prepared** | **Checked** | **Approved** |
|--------------|----------|----------------------|--------------|-------------|--------------|
| A            |          | Issued for quotation |              |             |              |

**Contents**

1 Scope and supply limits 2

2 Terms 3

3 Site and service conditions 4

4 Performance requirements 4

5 Component requirements 6

6 Interfaces 7

7 Options 8

8 Verification 8

9 Documentation and delivery 10

10 Information required with the quotation 11

Schedule A Package sizes and sites 12

Schedule B Load-control set points by site 13

Schedule C Terminal box circuits and connected loads 14

Schedule D Data registers 16

#### 1 Scope and supply limits

**1.1** This specification covers 22 stand-alone 24 V DC power packages in three standard sizes. They supply electric valve actuators, instruments and telemetry at remote gas pipeline sites.

**1.2** Twenty packages are charged by a photovoltaic array. Two packages, at MS-109 and MLV-026, are charged from a utility service (Option U) and have no array.

**1.3** The sizes, quantities and options are those of Table 1 and Table 2. Schedule A states the size and options for each site.

Table 1. Standard package sizes

|                                                                | **Size 1** | **Size 2**                        | **Size 3** |
|----------------------------------------------------------------|------------|-----------------------------------|------------|
| Net charging power, not less than (item 4.1)                   | 1,530 W    | 1,530 W                           | 2,570 W    |
| Usable battery energy at end of life, not less than (item 4.2) | 14.0 kWh   | 28.0 kWh                          | 28.0 kWh   |
| Gross module area, not more than (item 5.3)                    | 90 sq ft   | 90 sq ft; 180 sq ft with Option H | 180 sq ft  |
| Valve actuator circuits                                        | 1          | 2                                 | 2          |
| Quantity with array                                            | 7          | 9                                 | 4          |
| Quantity with Option U                                         | –          | 2                                 | –          |

Table 2. Options and quantities

| **Option** | **Description**                    | **Size 1** | **Size 2** | **Size 3** | **Sites**                                           |
|------------|------------------------------------|------------|------------|------------|-----------------------------------------------------|
| H          | Suitable for Class I, Division 2   | –          | 3          | –          | MLV-036, MS-118, MS-152                             |
| R          | Regulated 24 V output              | –          | 4          | 2          | MS-104, MS-109, MS-118, MS-125, MS-141, MS-152      |
| E          | Elevated platform                  | 3          | 3          | –          | MLV-003, MLV-011, MLV-012, MLV-021, MLV-036, MS-104 |
| U          | Utility charging in place of array | –          | 2          | –          | MLV-026, MS-109                                     |

**1.4** PBGT has set the energy values from its own load and weather study and is responsible for them. The supplier is responsible for meeting the values in this specification and is not asked to repeat the study.

**1.5** The division of supply is that of Table 3 and Figure 1.

Table 3. Supply limits

| **Item**                                                                                               | **Supplier** | **PBGT** |
|--------------------------------------------------------------------------------------------------------|--------------|----------|
| Modules, mount and fasteners, to fit the top of the pole                                               | ●            |          |
| Array cable and its conduit, 40 ft per package, from array to enclosure                                | ●            |          |
| Enclosure with battery, charge control, load control and monitoring, assembled and tested at the works | ●            |          |
| Terminal box on the package, with fuses and terminals                                                  | ●            |          |
| Anchor bolts for the enclosure                                                                         | ●            |          |
| Package ground bar with one lug for 2/0 AWG                                                            | ●            |          |
| Register map, set points and configuration files                                                       | ●            |          |
| Delivery to each site                                                                                  | ●            |          |
| Factory tests, instruments and load banks                                                              | ●            |          |
| Pole, drilled pier, pad and elevated platform                                                          |              | ●        |
| Off-loading and installation at site                                                                   |              | ●        |
| Field cable and conduit from the terminal box to the devices                                           |              | ●        |
| RTU, actuators, instruments, pump and all other loads, and RTU programming                             |              | ●        |
| Site grounding grid and the conductor to the package ground bar                                        |              | ●        |
| 120 V service to a disconnect at the pad (Option U)                                                    |              | ●        |
| Site tests, using the supplier’s written procedure                                                     |              | ●        |
| Contact with county fire marshals                                                                      |              | ●        |

(picture: Block diagram: array, charge control and battery feed a 24 V bus; five load groups at the terminal box feed PBGT devices.)

Figure 1. Package and supply limits

#### 2 Terms

**2.1** “Shall” states a requirement on the supplier. “Will” states what PBGT does. “Should” states a preference and is not scored.

Table 4. Terms

| **Term**               | **Meaning**                                                                                                                                               |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Usable energy**      | Energy the battery delivers to the load at the end of its service life, at its lowest temperature, down to the permitted depth of discharge.              |
| **Remaining energy**   | The part of usable energy still in the battery at a given moment, in kWh.                                                                                 |
| **Net charging power** | See item 4.1.                                                                                                                                             |
| **Battery block**      | The smallest unit that can be replaced: cells, management system and case.                                                                                |
| **First article**      | The first package built of each size, and the first built with each of Options H, R and U.                                                                |
| **Verification codes** | I inspection, A analysis, T test, D demonstration. T followed by a number is a factory test in Table 8. S followed by a number is a site test in Table 9. |

#### 3 Site and service conditions

**3.1** The package shall meet every requirement in the conditions of Table 5. Verified by: A.

Table 5. Conditions at all sites

| **Condition**         | **Value**                                                                                        |
|-----------------------|--------------------------------------------------------------------------------------------------|
| **Air temperature**   | −30 °C to 48 °C (−22 °F to 118 °F), in shade                                                     |
| **Hot day**           | Air temperature cycling from 30 °C to 48 °C, with 1,000 W/m² peak sun on the enclosure and array |
| **Cold day**          | Mean air temperature −21 °C, lowest −30 °C                                                       |
| **Humidity and rain** | Up to 100%, condensing; wind-driven rain                                                         |
| **Altitude**          | Up to 3,500 ft                                                                                   |
| **Salt**              | Nearest salt water 3 miles                                                                       |
| **Dust**              | Blowing caliche dust and sand                                                                    |
| **Snow**              | Drifts to the full height of the enclosure                                                       |
| **Design wind**       | Schedule A. ASCE 7-22, Risk Category III                                                         |
| **Attendance**        | Two visits a year. A site may be out of reach for a week                                         |

Table 6. Temperature record by district, 2013 to 2024, for information

| **District**    | **Lowest, °C** | **Highest, °C** | **Mean daily low in January, °C** | **Mean irradiation at 45° in the lowest month, kWh/m² per day** |
|-----------------|----------------|-----------------|-----------------------------------|-----------------------------------------------------------------|
| Matagorda Coast | −10.4          | 38.7            | 9.6                               | 3.91                                                            |
| Piney Woods     | −15.5          | 40.9            | 5.6                               | 3.93                                                            |
| Brush Country   | −13.8          | 45.1            | 6.7                               | 4.25                                                            |
| Trans-Pecos     | −22.4          | 42.6            | 0.7                               | 5.69                                                            |
| Panhandle       | −28.7          | 40.6            | −5.5                              | 4.84                                                            |

#### 4 Performance requirements

| **Item**                              | **Requirement**                                                                                                                                                                                                                                                                                               | **Verified by** |
|---------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **Energy**                            |                                                                                                                                                                                                                                                                                                               |                 |
| **4.1**                               | Net charging power shall be not less than 1,530 W for Size 1 and Size 2, and 2,570 W for Size 3. Net charging power is the DC power delivered to the battery bus with the array at standard test conditions (1,000 W/m², 25 °C cell) and the battery at 26.5 V, after mismatch, wiring and controller losses. | A; T9; S2       |
| **4.2**                               | Usable battery energy at end of life shall be not less than 14.0 kWh for Size 1, and 28.0 kWh for Size 2 and Size 3. Usable energy = rated energy × permitted depth of discharge (not more than 0.90) × end-of-life fraction (not more than 0.80) × temperature factor (not more than 0.95).                  | A; T1           |
| **4.3**                               | Rated battery energy at 25 °C shall be not less than 20.4 kWh for Size 1, and 40.9 kWh for Size 2 and Size 3.                                                                                                                                                                                                 | T1              |
| **4.4**                               | The package’s own consumption shall be not more than 8 W, averaged over 24 hours without charging, battery heating excluded.                                                                                                                                                                                  | T7              |
| **Voltage**                           |                                                                                                                                                                                                                                                                                                               |                 |
| **4.5**                               | Voltage at the terminal box shall be not more than 29.0 V in continuous operation, in every charging state and at every air temperature from −30 °C to 48 °C.                                                                                                                                                 | T3              |
| **4.6**                               | Voltage at the terminal box shall be not more than 30.0 V at any instant, including sudden loss of the battery at full charging power.                                                                                                                                                                        | T3              |
| **4.7**                               | Voltage at the terminal box shall be not less than 24.0 V until half of the valve reserve of item 4.14 has been used. This applies with the actuator load of item 4.8, one battery block out of service and battery cells at 5 °C.                                                                            | T2              |
| **4.8**                               | Each valve actuator circuit shall supply 38 A for 1.5 s followed by 16 A for 90 s. Size 1 shall do this on one circuit with 8 A of other load. Size 2 and Size 3 shall do it on two circuits starting at the same instant, with 25 A of other load.                                                           | T2              |
| **4.9**                               | Voltage to ground or between conductors shall not exceed 50 V DC anywhere in the package, array included. For the array this is the module’s open-circuit voltage at its upper tolerance, corrected to −30 °C cell temperature.                                                                               | A; S1           |
| **4.10**                              | With 48 °C air and 1,000 W/m² on the array, the charge controllers shall hold the battery at its absorption voltage.                                                                                                                                                                                          | A; T10          |
| **Load control**                      |                                                                                                                                                                                                                                                                                                               |                 |
| **4.11**                              | Loads shall be connected in the groups of Table 7. Each group shall have its own disconnect.                                                                                                                                                                                                                  | I; T4           |
| **4.12**                              | Groups shall be disconnected in the order D, C, B, A as remaining usable energy falls to the set points in Schedule B.                                                                                                                                                                                        | T4; S4          |
| **4.13**                              | Group V shall not be disconnected by the load control. Only its own fuse and the battery’s own protection shall interrupt it.                                                                                                                                                                                 | I; T4           |
| **4.14**                              | After Group A has opened, the energy remaining in the battery shall be available to Group V alone. It shall be not less than 0.75 kWh for Size 1 and 1.5 kWh for Size 2 and Size 3.                                                                                                                           | A; T4           |
| **4.15**                              | Each group shall reconnect automatically when remaining energy has risen above its set point by 10% of usable energy.                                                                                                                                                                                         | T4              |
| **4.16**                              | Set points shall be adjustable at site over the range 0 to 100% of usable energy.                                                                                                                                                                                                                             | D; T4           |
| **4.17**                              | If the remaining-energy measurement fails, the load control shall raise an alarm and shall operate on bus voltage at set points proposed by the supplier and approved by PBGT.                                                                                                                                | T4              |
| **4.18**                              | Loss of the remaining-energy measurement shall not by itself disconnect any group.                                                                                                                                                                                                                            | T4              |
| **Failures and unattended operation** |                                                                                                                                                                                                                                                                                                               |                 |
| **4.19**                              | No single failure of a charge controller, battery block or voltage converter shall interrupt Group V, Group A or Group B.                                                                                                                                                                                     | A; T6           |
| **4.20**                              | The array shall charge the battery through at least two independent controllers.                                                                                                                                                                                                                              | I               |
| **4.21**                              | With one controller out of service the package shall deliver not less than 40% of the net charging power in item 4.1.                                                                                                                                                                                         | A; T6           |
| **4.22**                              | The package shall restart without attendance and without an external source when the array is illuminated, from any battery condition, including battery protection open.                                                                                                                                     | T5              |
| **4.23**                              | The package shall operate for six months without a visit.                                                                                                                                                                                                                                                     | A               |
| **4.24**                              | The package shall contain no air filter and no fan.                                                                                                                                                                                                                                                           | I               |
| **4.25**                              | The package shall operate for 72 hours with snow drifted to the full height of the enclosure.                                                                                                                                                                                                                 | A               |
| **4.26**                              | Service life of array, mount and enclosure shall be not less than 20 years in the conditions of Table 5.                                                                                                                                                                                                      | A               |
| **4.27**                              | The battery shall keep not less than 80% of its rated energy for not less than 10 years in the conditions of Table 5.                                                                                                                                                                                         | A               |
| **4.28**                              | An item that may have to be replaced in service shall weigh not more than 55 lb and shall be removable by two people without lifting equipment.                                                                                                                                                               | I; T13          |

Table 7. Load groups

| **Group** | **Loads**                                                                    | **Disconnected**      |
|-----------|------------------------------------------------------------------------------|-----------------------|
| **D**     | Cathodic protection                                                          | First                 |
| **C**     | Gas chromatograph                                                            | Second                |
| **B**     | Transmitters, flow computers, methane monitor, control valves, methanol pump | Third                 |
| **A**     | RTU, cellular modem or satellite terminal, valve actuator heaters            | Fourth                |
| **V**     | Valve actuator power                                                         | Never by load control |

#### 5 Component requirements

| **Item**            | **Requirement**                                                                                                                                                                                         | **Verified by** |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **Array and mount** |                                                                                                                                                                                                         |                 |
| **5.1**             | Modules shall be listed to UL 61730-1 and UL 61730-2 and qualified to IEC 61215-1 and IEC 61215-2.                                                                                                      | I               |
| **5.2**             | One module model shall be used on all package sizes.                                                                                                                                                    | I               |
| **5.3**             | Gross module area (length × width × quantity) shall be not more than 90 sq ft on Size 1 and Size 2, and not more than 180 sq ft on Size 3. On Size 2 with Option H it shall be not more than 180 sq ft. | I               |
| **5.4**             | Modules shall be fixed at 45° ±2° from horizontal, facing due south.                                                                                                                                    | I               |
| **5.5**             | The mount shall carry the whole array on one 8-inch pipe pole supplied by PBGT.                                                                                                                         | I               |
| **5.6**             | Mount and modules shall withstand ASCE 7-22 wind loads, Risk Category III: 155 mph, Exposure D, for Size 1 and Size 2; 121 mph, Exposure C, for Size 3; 122 mph, Exposure C, for Size 2 with Option H.  | A               |
| **5.7**             | Modules shall be qualified to IEC 61701 for salt mist. Mount fasteners shall be Type 316 stainless steel.                                                                                               | I               |
| **5.8**             | Module and mount fasteners shall require a non-standard tool for removal.                                                                                                                               | I               |
| **5.9**             | Array cable shall be enclosed in metal conduit from the back of the array to the enclosure.                                                                                                             | I               |
| **5.10**            | A supervised loop shall run with the array cable and through every module frame. Cutting it shall open Contact 2 within 10 s.                                                                           | T11             |
| **5.11**            | Openings behind the modules shall be closed against nesting birds.                                                                                                                                      | I               |
| **5.12**            | Module output warranted by the manufacturer shall be not less than 86% of rating after 20 years.                                                                                                        | I               |
| **Charge control**  |                                                                                                                                                                                                         |                 |
| **5.13**            | Charge controllers shall be listed to UL 1741.                                                                                                                                                          | I               |
| **5.14**            | One controller model shall be used on all package sizes. Units with Option H may use a second model.                                                                                                    | I               |
| **5.15**            | Charging voltage shall follow the battery manufacturer’s limits. Temperature compensation shall be disabled.                                                                                            | I; T3           |
| **Battery**         |                                                                                                                                                                                                         |                 |
| **5.16**            | The battery shall be lithium iron phosphate.                                                                                                                                                            | I               |
| **5.17**            | Battery blocks, each with its battery management system, shall be listed to UL 1973.                                                                                                                    | I               |
| **5.18**            | The battery shall be made of blocks connected in parallel, each with its own management system and means of isolation. Size 1 shall have not fewer than 8 blocks, Size 2 and Size 3 not fewer than 16.  | I               |
| **5.19**            | One block model shall be used on all package sizes.                                                                                                                                                     | I               |
| **5.20**            | The battery shall not be charged when any cell is below 0 °C.                                                                                                                                           | T5              |
| **5.21**            | The battery shall be kept at or above 5 °C while Group B is connected, at air temperatures down to a daily mean of −21 °C.                                                                              | A; T8           |
| **5.22**            | Battery heaters shall be fed from the battery bus under the package’s control, not from an individual block. Total heater power shall be not more than 200 W.                                           | I; T8           |
| **5.23**            | When a cell is below 0 °C and the array is producing, array power shall warm the battery before charging starts.                                                                                        | T5              |
| **5.24**            | Heat loss from the battery compartment shall be not more than 2.5 W per kelvin of difference between cell and air temperature.                                                                          | T8              |
| **5.25**            | No cell shall exceed 50 °C on the hot day of Table 5.                                                                                                                                                   | A; T10          |
| **5.26**            | The battery compartment shall be separate from the electronics and vented to outdoors.                                                                                                                  | I               |
| **5.27**            | Blocks shall have passed UN 38.3. The test summary shall be supplied.                                                                                                                                   | I               |
| **5.28**            | The remaining-energy reading shall be within 5% of usable energy after 14 days without a full charge.                                                                                                   | A; T4           |
| **Enclosure**       |                                                                                                                                                                                                         |                 |
| **5.29**            | The electronics enclosure and terminal box shall be NEMA 250 Type 4X, in aluminum or Type 316 stainless steel.                                                                                          | I               |
| **5.30**            | Cooling shall be passive, with a sun shield on top and on the south and west sides.                                                                                                                     | I               |
| **5.31**            | No electronic component shall exceed its rated temperature at full net charging power on the hot day of Table 5.                                                                                        | A; T10          |
| **5.32**            | The enclosure and its anchors shall withstand the wind loads of item 5.6 for the package size.                                                                                                          | A               |
| **5.33**            | The enclosure shall be not larger than 60 in × 36 in in plan.                                                                                                                                           | I               |
| **5.34**            | The complete enclosure with battery shall weigh not more than 1,500 lb.                                                                                                                                 | T13             |
| **5.35**            | Doors shall have a hasp for a PBGT padlock and shall hold open at 90° or more.                                                                                                                          | I               |
| **Electrical**      |                                                                                                                                                                                                         |                 |
| **5.36**            | The system shall be 24 V DC nominal, negative grounded at one point in the enclosure.                                                                                                                   | I; T12          |
| **5.37**            | Every battery block and every circuit in Schedule C shall have its own DC-rated fuse or breaker, with an interrupting rating not less than the calculated short-circuit current.                        | A               |
| **5.38**            | Surge protective devices listed to UL 1449 shall be fitted on the array circuit and on the terminal box bus.                                                                                            | I               |
| **5.39**            | Wiring shall comply with NFPA 70, Articles 480, 690 and 706 as applicable.                                                                                                                              | I               |
| **5.40**            | Live parts shall be covered so that they cannot be touched with the enclosure open.                                                                                                                     | I               |

#### 6 Interfaces

| **Item**                    | **Requirement**                                                                                                                                    | **Verified by** |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **Terminal box**            |                                                                                                                                                    |                 |
| **6.1**                     | The package shall have one terminal box on its exterior with the circuits in Schedule C.                                                           | I               |
| **6.2**                     | Terminals for valve actuator circuits shall accept 6 AWG to 1/0 AWG copper. All others shall accept 14 AWG to 8 AWG.                               | I               |
| **6.3**                     | The terminal box shall have a removable gland plate for PBGT conduit on its underside.                                                             | I               |
| **6.4**                     | The package shall have a covered, polarized inlet for charging the battery from a portable 24 V DC source at up to 50 A.                           | D               |
| **Data**                    |                                                                                                                                                    |                 |
| **6.5**                     | The package shall be a Modbus RTU slave on RS-485, with settable address and 9,600 or 19,200 baud.                                                 | T11             |
| **6.6**                     | The package shall provide the registers in Schedule D, not more than 24 in number, refreshed at least once a minute.                               | T11; S5         |
| **6.7**                     | Contact 1, dry, closed when healthy, shall open when remaining energy falls to the low-energy warning in Schedule B, and on loss of package power. | T11; S5         |
| **6.8**                     | Contact 2, dry, closed when healthy, shall open when the tamper loop is cut or an enclosure door is opened.                                        | T11; S5         |
| **6.9**                     | The package shall store hourly values of every register for at least 13 months, retrievable at site with a laptop.                                 | D; T11          |
| **Foundation and platform** |                                                                                                                                                    |                 |
| **6.10**                    | The mount shall fit the pole of PBGT drawing C-2207: 8-inch nominal pipe.                                                                          | I               |
| **6.11**                    | The enclosure shall stand on a concrete or gravel pad, or on the platform of PBGT drawing C-2214 with Option E.                                    | I               |

#### 7 Options

Each option applies only at the sites shown in Schedule A. All other requirements remain in force unless an item below says otherwise.

| **Item**                                         | **Requirement**                                                                                                                                                                        | **Verified by** |
|--------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **Option H: suitable for Class I, Division 2**   |                                                                                                                                                                                        |                 |

… (the rest is in the original file)
