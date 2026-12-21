# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Rm118\_Recommendation.docx

[Open the file](output/Rm118_Recommendation.docx) · Word document, 43 KB

**To:** Shirley Watkins, VP Operations **From:** Ravi Ortega **Copy:** Carmen Austin **Date:** 23 April 2026

**Please approve \$98,582** to control dust, temperature and humidity in Rm 118, the Line 7 digital front end (DFE) room. That leaves \$11,418 of the \$110,000 equipment line. With orders out on Friday 1 May, the room is ready on Monday 27 July, two weeks before the racks land on Monday 10 August. Corvane’s site guide is the requirement. Four of its items are still open and are listed on page 2; one could add \$8,360, which the line covers.

#### What we are buying

- **Two Ardent RC-40 cooling units,** one running and one on standby. Each can hold the whole room alone. Each also filters, adds steam and dries the air. They take turns, and the standby starts without an operator.

- **One PV-300 make-up air unit with a preheat coil.** It feeds filtered outside air so the room stays at higher pressure than the press hall and paper dust is pushed out.

- **One monitor with eight sensors,** plus the first year’s filters and steam canisters, tacky mats and a HEPA vacuum.

#### Why it is enough

The empty room was inside Corvane’s humidity and dew point limits for only 30% of the past year’s logged hours, and below the 35% humidity floor for 52%. Coarse dust was over the limit at 7 of 10 points. It has no usable cooling: the existing air handler shuts down nights and weekends.

| **With one RC-40 out of service**                       | **We need** | **We get**    | **Corvane** |
|---------------------------------------------------------|-------------|---------------|-------------|
| Cooling at 80 °F return air                             | 37.4 kW     | 40.2 kW       | 3.2         |
| Airflow, against server airflow                         | 3,880 CFM   | 7,400 CFM     | 3.2f        |
| Lowest outdoor temperature for cooling                  | 5 °F        | -20 °F        | 3.2e        |
| Steam, coldest design day                               | 6.6 lb/h    | 10 lb/h       | 3.3         |
| Drying, dampest design hour, racks running              | 9.0 lb/h    | 11.4 lb/h     | 3.3         |
| Outside air to hold 0.04 in. w.c. (the minimum is 0.03) | 219 CFM     | up to 300 CFM | 3.4a        |
| Preheat, to bring outside air to 50 °F                  | 3.1 kW      | 4.5 kW        | 3.4b        |
| Room air through MERV 11 filters                        | 1,440 CFM   | 7,400 CFM     | 3.4c        |

The 37.4 kW starts from 30.5 kW of servers at configured maximum, all Phase 2 nodes included. It adds UPS loss, lights, staff, walls and make-up air, then Corvane’s 10% margin. In the dampest design hour humidity at the racks sits near 52%: inside the 35 to 60% limits, but above the 45% design point.

On dust, we calculate that the finished room could take in about 450 CFM of unfiltered press hall air and still meet the Class 8 limit. Kept at higher pressure, it should take in almost none with the doors closed.

#### Why not a few mini-splits?

Three would cost \$22,830 against \$84,620, but with one out they hold 26.4 kW of the 37.4 kW we need. Done properly it takes five, plus a humidifier, a dehumidifier and an air cleaner; four fall 2.1 kW short once the heat of those added units is counted. That still saves \$30,020, but it **stops cooling when it is below 14 °F outside**, with about 27 kW of server and UPS heat still in the room on day one. Our winter design day is 5 °F.

|                                          | **3 mini-splits** | **5 mini-splits + add-ons** | **2 RC-40s** |
|------------------------------------------|-------------------|-----------------------------|--------------|
| Cooling cost, delivered and started      | \$22,830          | \$54,600                    | \$84,620     |
| Cooling with one unit out (need 37.4 kW) | 26.4 kW           | 52.8 kW                     | 40.2 kW      |
| Coldest weather it cools in (need 5 °F)  | 14 °F             | 14 °F                       | -20 °F       |
| MERV 11 filter on the cooled air         | No, mesh only     | No, mesh only               | Yes          |
| Rotation and automatic standby           | Not quoted        | Not quoted                  | Yes          |
| Spare breakers in the plant panels       | None that fit     | None that fit               | Yes          |

Each mini-split needs a 208 V, 50 A circuit; we have two spares, both 30 A. The warranty is cut to one year for equipment cooling.

#### Corvane items still open

These are not passes. Nothing in our quotes or data shows them met.

| **Item**                                              | **Why it is open**                                                                                                                                                                                   | **What closes it**                                                                                                                                                                      |
|-------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **3.1** Temperature change of 9 °F an hour at most    | When the running unit fails, the room heats until the standby starts. At full load the air alone could rise 9 °F in about 22 seconds. Racks and walls will slow that, but we cannot say by how much. | Dublin Road states the changeover time. Forced-failure test at start-up, and again with the racks running.                                                                              |
| **3.3a** Drying before the racks arrive               | With no server heat, the RC-40 must reheat the air it dries. Electric reheat is included, but its size is not quoted.                                                                                | Dublin Road states the reheat kW before 30 April. If too small, add a DH-300 dehumidifier (Kessler line 1.3) with a leak rope (2.4) and second monitor (2.1): \$8,360, total \$106,942. |
| **3.5** Readings kept 12 months at 5-minute intervals | The monitor quote says only “trend log”.                                                                                                                                                             | Kessler confirms, or Facilities logs to a plant server.                                                                                                                                 |
| **3.5** Particle count at turnover                    | Not in any quote, and a service the equipment line does not cover.                                                                                                                                   | Carmen names a budget. Book it for the week of 27 July.                                                                                                                                 |

Two more are calculated and need a test: Class 8 dust (3.1) at the turnover count, and room pressure (3.4a) at commissioning. The workbook checks every item in Corvane section 3.

Three questions outside Corvane’s guide should also be settled before orders go out. Do two RC-40 condensers fit the 14 ft x 8 ft pad? The quote gives no footprint. Can the generator carry one RC-40? Is the PV-300’s panel on the generator? We suggest one RC-40 on each panel, DP-2 and EM-4, so one fault cannot stop both.

#### It arrives in time

| **Orders out** | **Last piece on dock**        | **Install and commission** | **Trial week**   | **Required 7-day hold** | **Racks land** |
|----------------|-------------------------------|----------------------------|------------------|-------------------------|----------------|
| Fri 1 May      | Fri 10 July (RC-40, 10 weeks) | 13 to 24 July              | 27 July to 2 Aug | 3 to 9 Aug              | Mon 10 Aug     |

There is one spare week. A delivery after 17 July, or an order after Friday 8 May, misses the racks.

#### What we turned down

| **Option**                                            | **Price, delivered and started** | **Why not**                                                                                                                                   |
|-------------------------------------------------------|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| 2 x RC-30 cooling                                     | \$70,800                         | One unit gives 31.8 kW, 5.6 kW short. It is 0.8 kW short even before Phase 2.                                                                 |
| 3 x RC-30 cooling                                     | \$106,200                        | Room for two units, not three. Whole package \$120,582, over the line.                                                                        |
| 2 x RC-55 cooling                                     | \$100,100                        | 16 weeks, so 21 August. Too wide for the space and needs a larger breaker than we have.                                                       |
| 3 x IR-20 in-row                                      | \$90,800                         | Price includes added humidity and filter units. No room in the fixed rack row, no MERV filter, and 2.5 kW short with the heat of those units. |
| PV-150 make-up air                                    | \$3,460                          | Tops out at 150 CFM. Holding 0.03 in. w.c. takes 186 CFM.                                                                                     |
| PV-600 make-up air                                    | \$10,080                         | Cannot run below 300 CFM. We need 219.                                                                                                        |
| PV-300DX make-up air                                  | \$15,210                         | 13 weeks, so 31 July. Two weeks too late to install and run the 7-day hold.                                                                   |
| PV-300H make-up air                                   | \$9,220                          | HEPA filter. Corvane asks for MERV 13, which the PV-300 has for \$2,480 less.                                                                 |
| Separate steam humidifier                             | \$5,910                          | Costs \$10 more than the two built-in ones once its sensor and a second monitor are added.                                                    |
| Ultrasonic humidifier                                 | \$1,750                          | Corvane bars it (3.3b): it leaves mineral dust.                                                                                               |
| Fixed particle counter; years 2-5 compressor warranty | \$5,445; \$2,480                 | Optional. Neither is needed to meet Corvane.                                                                                                  |

#### Purchase list

| **Line**                                                                                                 | **Model, options and configuration**                                                                                                                     | **Qty** | **Unit price** | **Freight each** | **Start-up each** | **Line total** | **Weeks** |
|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|---------|----------------|------------------|-------------------|----------------|-----------|
| **PO 1. Quote DRM-26418,** Dublin Road Mechanical Supply, quotes@dublinroadmech.example. Valid to 29 May |                                                                                                                                                          |         |                |                  |                   |                |           |
| 2                                                                                                        | **Ardent RC-40** perimeter unit, air cooled, with remote condenser and low-ambient kit. 480 V 3 ph. **Upflow with front discharge plenum**, not downflow | 2       | \$35,600       | \$1,300          | \$1,400           | \$76,600       | 10        |
| 2A                                                                                                       | MERV 11 filters in place of MERV 8, for RC-40. Fitted                                                                                                    | 2       | \$680          | incl.            | incl.             | \$1,360        | 10        |
| 2B                                                                                                       | Steam canister humidifier, electrode, 10 lb/h, for RC-40. Fitted                                                                                         | 2       | \$2,950        | incl.            | incl.             | \$5,900        | 10        |
| 2C                                                                                                       | Unit-to-unit control card, for RC-40. Fitted                                                                                                             | 2       | \$380          | incl.            | incl.             | \$760          | 10        |
|                                                                                                          | **PO 1 total**                                                                                                                                           |         |                |                  |                   | **\$84,620**   |           |
| **PO 2. Quote FAP-7731,** Fairwood Air Products, sales@fairwoodair.example. Valid to 22 May              |                                                                                                                                                          |         |                |                  |                   |                |           |
| 2                                                                                                        | **PV-300** make-up air unit, MERV 8 and MERV 13 filters, built-in pressure controller, 120 V. Ceiling hung                                               | 1       | \$6,450        | \$290            | none              | \$6,740        | 6         |
| 2A                                                                                                       | Preheat coil, 4.5 kW, 480 V 3 ph, with discharge thermostat. Fitted in the PV-300                                                                        | 1       | \$780          | incl.            | none              | \$780          | 6         |
|                                                                                                          | **PO 2 total**                                                                                                                                           |         |                |                  |                   | **\$7,520**    |           |
| **PO 3. Quote KE-260409,** Kessler Environmental, orders@kesslerenv.example. Valid to 15 May             |                                                                                                                                                          |         |                |                  |                   |                |           |
| 2.1                                                                                                      | EM-8 monitor, rack mount, 8 ports, SNMP                                                                                                                  | 1       | \$1,180        | prepaid          | none              | \$1,180        | 2         |
| 2.2                                                                                                      | TH-1 temperature / RH probe, 15 ft lead. Four rack inlets, one return air                                                                                | 5       | \$165          | prepaid          | none              | \$825          | 2         |
| 2.3                                                                                                      | DP-01 room pressure transmitter, 0 to 0.10 in. w.c., tubing kit                                                                                          | 1       | \$410          | prepaid          | none              | \$410          | 2         |
| 2.4                                                                                                      | LR-25 leak detection rope, 25 ft. One under each RC-40                                                                                                   | 2       | \$240          | prepaid          | none              | \$480          | 2         |
| 2.6                                                                                                      | F-RC40-11 filter set, MERV 11, for RC-40                                                                                                                 | 6       | \$212          | prepaid          | none              | \$1,272        | 2         |
| 2.8                                                                                                      | F-PV-8 prefilter, MERV 8, for PV-300. One carton of 12                                                                                                   | 12      | \$18           | prepaid          | none              | \$216          | 2         |
| 2.9                                                                                                      | F-PV-13 final filter, MERV 13, for PV-300                                                                                                                | 1       | \$96           | prepaid          | none              | \$96           | 2         |
| 2.10                                                                                                     | CAN-10 steam canister, fits option 2B                                                                                                                    | 5       | \$185          | prepaid          | none              | \$925          | 2         |
| 2.11                                                                                                     | TM-2436 tacky mat, 24 x 36 in., case of 4                                                                                                                | 1       | \$148          | prepaid          | none              | \$148          | 1         |
| 2.12                                                                                                     | VAC-H HEPA vacuum with brush kit                                                                                                                         | 1       | \$890          | prepaid          | none              | \$890          | 2         |
|                                                                                                          | **PO 3 total**                                                                                                                                           |         |                |                  |                   | **\$6,442**    |           |
|                                                                                                          | **Total, before tax**                                                                                                                                    |         |                |                  |                   | **\$98,582**   | **10**    |

- Equipment and options \$92,892, freight \$2,890, start-up \$2,800. Weeks are from receipt of order to our dock. Terms are Net 30 on all three.

- **Order by quote and line together.** Line 2A is the MERV 11 option at Dublin Road and the preheat coil at Fairwood.

- Filter quantities are first-year replacements; the first set ships in each unit. Five canisters is above Corvane’s minimum of three because the dry season here is long: up to four used, one held spare.

- Facilities pays for installation under FP-26-031. Fairwood and Kessler quote no start-up, so Facilities commissions those items.

- Start-up settings: 72 °F and 45% RH at the rack inlets, 0.04 in. w.c. room pressure, 55 °F make-up air discharge.

#### Approval

Approved: equipment for Rm 118, \$98,582 before tax, against the \$110,000 equipment line.

[TABLE]

## Rm118\_Sizing\_Workbook.xlsx

[Open the file](output/Rm118_Sizing_Workbook.xlsx) · Excel workbook, 974 KB

**Sheet: Summary**

| Rm 118 environmental equipment: sizing summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Every number on this sheet is a live link. Blue = typed input, black = formula, yellow = result carried into the recommendation. |   |   |   |   |   |
| Test | Needed | Provided | Spare | Pass? | Basis |
| Cooling, one unit out, kW | 37.3911 | 40.2 | 2.8089 | Yes | Corvane 3.2. Load includes Phase 2 and 10% margin |
| Airflow, one unit, CFM | 3880 | 7400 | 3520 | Yes | Corvane 3.2f |
| Lowest outdoor temperature, °F | 5 | -20 | 25 | Yes | Corvane 3.2e |
| Humidifier, lb/h | 6.5844 | 10 | 3.4156 | Yes | Corvane 3.3a, winter design |
| Dehumidification, lb/h | 9.0343 | 11.4156 | 2.3813 | Yes | Corvane 3.3a, summer design, with rack heat present |
| Make-up airflow, CFM | 219 | 300 | 81 | Yes | Corvane 3.4a, at 0.04 in. w.c. set point |
| Preheat, kW | 3.1194 | 4.5 | 1.3806 | Yes | Corvane 3.4b |
| Filtered recirculation, CFM | 1440 | 7400 | 5960 | Yes | Corvane 3.4c, MERV 11 |
| Monitor ports | 8 | 8 | 0 | Yes | Corvane 3.5 |
| Longest lead time, weeks | 10 | 11 | 1 | Yes | Longest that still works is shown as provided |
| Cost, USD | 98582 | 110000 | 11418 | Yes | Line shown as provided |
| Corvane section 3, count of items |   |   |   |   |   |
| Meets | 19 |   |   |   | Corvane check sheet |
| Calculated, to be proved by test | 2 |   |   |   | Corvane check sheet |
| Open | 4 |   |   |   | Changeover temperature rise; reheat in the empty room; 12-month log; turnover particle count |
| Key dates |   |   |   |   |   |
| Last piece arrives | 2026-07-10 |   |   |   |   |
| Commissioned | 2026-07-24 |   |   |   |   |
| Trial run starts | 2026-07-27 |   |   |   |   |
| Required 7-day hold starts | 2026-08-03 |   |   |   |   |
| Racks land | 2026-08-10 |   |   |   |   |
| Latest purchase order date | 2026-05-08 |   |   |   |   |
| Sheets |   |   |   |   |   |
| Inputs | Every typed input with its source |   |   |   |   |
| Quotes | Quoted prices, capacities and lead times |   |   |   |   |
| Load | Heat load and server airflow |   |   |   |   |
| Make-up air | Pressure, make-up unit and preheat |   |   |   |   |
| Humidity | Steam, drying, reheat, canisters |   |   |   |   |
| Dust | Survey, recirculation, particle balance |   |   |   |   |
| Quantities | Sensors, filters, mats |   |   |   |   |
| Purchase list | Three purchase orders |   |   |   |   |
| Cooling options | Units turned down, including mini-splits |   |   |   |   |
| Schedule | Back from 10 August and forward from 1 May |   |   |   |   |
| Logger, Logger data | Twelve months of hourly readings |   |   |   |   |
| Corvane check | Section 3 item by item |   |   |   |   |

**Sheet: Corvane check**

| Corvane SPG-4417 Rev F section 3, item by item |   |   |   |   |
|---|---|---|---|---|
| "Meets" = shown by quoted data or calculation here. "Prove" = calculated, proved only by test. "Open" = not shown by anything we hold. |   |   |   |   |
| Clause | Requirement | Status | Evidence, or what is missing | Where / who |
| 3.1 | 72 °F design, 64 to 81 °F at rack inlet | Meets | One RC-40 holds the full design load | Load |
| 3.1 | Change not over 9 °F in any hour | Open | Steady running: no concern (largest logged hourly change in the empty room is under 2 °F). When the lead unit fails at full load, the room heats until the standby starts. The quote gives no changeover time. Same gap on loss of utility power until the generator picks up EM-4 | Dublin Road; test at start-up |
| 3.1 | 35 to 60% RH, 45% design | Meets | Humidifier and coil both exceed the need. In the worst summer hour the rack inlet sits near 52%, not 45% | Humidity |
| 3.1 | Dew point 59 °F maximum | Meets | About 53 °F in the worst summer hour. See 3.3a for the empty room | Humidity |
| 3.1 | ISO Class 8 at rest | Prove | Fails today at 7 of 10 points. Calculated to pass with large spare capacity. Proved only by the turnover count | Dust |
| 3.1 | Corrosion G1 | Meets | Copper 118 Å, silver 94 Å per 30 days. One winter month; repeat coupons after the room is running | Dust |
| 3.2a | Configured maximum, expansion included | Meets | All 20 render nodes counted | Load |
| 3.2b | UPS, lights, staff, walls, make-up air, 10% margin | Meets | All included | Load |
| 3.2c | Sensible capacity at 80 °F return, net of fan heat | Meets | 40.2 kW net | Load |
| 3.2d | N+1 on full design load; lead/lag; automatic standby | Meets | One of two units holds the load. Option 2C provides rotation and automatic start | Cooling options |
| 3.2e | Runs at winter design, 5 °F | Meets | RC-40 runs to -20 °F | Quotes |
| 3.2f | Unit airflow not less than server airflow | Meets | 7,400 CFM from one unit against 3,880 CFM | Load |
| 3.3a | Humidify and dehumidify, sized on make-up air | Meets | Both sized at design conditions | Humidity |
| 3.3a | Dehumidify with little or no heat in the room | Open | During the 7-day hold the room has no racks. Drying then needs reheat. The RC-40 includes electric reheat but no kW is quoted. If it is too small, add a DH-300 with its leak rope and a second EM-8 (\$8,360, 6 weeks). The line covers it | Dublin Road, before 30 Apr |
| 3.3b | Steam humidifier | Meets | Electrode steam canister | Purchase list |
| 3.4a | +0.03 in. w.c. or more to production space | Prove | PV-300 covers it with spare fan. The 2 April test was run without this unit; confirm at commissioning | Make-up air |
| 3.4b | MERV 8 + MERV 13; enters at 50 °F or warmer | Meets | Filters standard; 4.5 kW preheat coil | Make-up air |
| 3.4c | MERV 11 recirculation, 20 volumes per hour | Meets | About 103 volumes per hour through MERV 11 on one unit | Dust |
| 3.4d | Tacky mats; HEPA vacuum only | Meets | On the purchase list | Purchase list |
| 3.5 | Temp / RH at each rack and return; pressure; leak | Meets | 8 points on one 8-port monitor. No spare port | Quantities |
| 3.5 | Alarms to a staffed position | Meets | Plant monitoring VLAN to the Maintenance desk, 24/7. Facilities sets the alarm values in Corvane 3.5 | Facilities |
| 3.5 | 5-minute log kept 12 months | Open | Quote says "trend log" only, with no interval or memory. If it falls short, log by SNMP to a plant server | Kessler |
| 3.5 | ISO particle count at turnover, then yearly | Open | Required. In none of the three quotes and not in the equipment line. Book it for the trial week, 27 July, so a failed count can be fixed | Budget owner to be named |
| 3.6 | 7-day hold before racks, on final controls | Meets | Commissioned 24 July. Trial run 27 July to 2 August, required hold 3 to 9 August | Schedule |
| 3.7 | First-year filters and canisters | Meets | Ordered in full | Quantities |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Change a blue cell and everything downstream recalculates. Quoted prices and capacities are on the Quotes sheet; the server list is on the Load sheet. |   |   |   |   |   |
| ID | Input | Value | Unit | Source | Note |
| Room limits |   |   |   |   |   |
| I2 | Rack inlet design temperature | 72 | °F | Corvane SPG-4417 Rev F 3.1 |   |
| I3 | Rack inlet design RH | 0.45 | - | Corvane SPG-4417 Rev F 3.1 |   |
| I4 | RH floor | 0.35 | - | Corvane SPG-4417 Rev F 3.1 |   |
| I5 | RH ceiling | 0.6 | - | Corvane SPG-4417 Rev F 3.1 |   |
| I6 | Dew point maximum | 59 | °F | Corvane SPG-4417 Rev F 3.1 |   |
| I7 | Design margin | 0.1 | - | Corvane SPG-4417 Rev F 3.2b |   |
| I8 | Return air temperature for unit selection | 80 | °F | Corvane SPG-4417 Rev F 3.2c | No aisle containment (load schedule note 4) |
| I9 | RH at the 80 °F return rating | 0.4 | - | DRM-26418, column D and F headings |   |
| I10 | Filtered recirculation, minimum | 20 | vol/h | Corvane SPG-4417 Rev F 3.4c |   |
| I11 | Room pressure to press hall, minimum | 0.03 | in. w.c. | Corvane SPG-4417 Rev F 3.4a |   |
| I12 | Make-up air entering temperature, minimum | 50 | °F | Corvane SPG-4417 Rev F 3.4b |   |
| Design weather and surroundings |   |   |   |   |   |
| I14 | Summer cooling, dry bulb | 91 | °F | Data sheet FE-118-03 Rev 1 s.1 |   |
| I15 | Summer dehumidification, dew point | 73 | °F | Data sheet FE-118-03 Rev 1 s.1 | Coincident dry bulb 81 °F |
| I16 | Winter dry bulb | 5 | °F | Data sheet FE-118-03 Rev 1 s.1 |   |
| I17 | Winter RH | 0.8 | - | Data sheet FE-118-03 Rev 1 s.1 |   |
| I18 | Press hall at north wall, summer | 88 | °F | Data sheet FE-118-03 Rev 1 s.1 | Checked on the Logger sheet: 99th percentile, rounded up |
| I19 | Condenser air on, summer | 95 | °F | Data sheet FE-118-03 Rev 1 s.1 | Same as the quoted rating condition |
| Room |   |   |   |   |   |
| I21 | Room length | 24 | ft | Plan F-P2-118 Rev B |   |
| I22 | Room width | 18 | ft | Plan F-P2-118 Rev B |   |
| I23 | Ceiling height | 10 | ft | Plan F-P2-118 Rev B |   |
| I24 | North wall U | 0.35 | Btu/h·ft²·°F | Data sheet FE-118-03 Rev 1 s.2 |   |
| I25 | East wall U | 0.12 | Btu/h·ft²·°F | Data sheet FE-118-03 Rev 1 s.2 |   |
| I26 | East wall temperature difference | 28 | °F | Data sheet FE-118-03 Rev 1 s.2 | Sun allowed for |
| I27 | LED fixtures | 6 | ea | Data sheet FE-118-03 Rev 1 s.2 |   |
| I28 | Watts per fixture | 38 | W | Data sheet FE-118-03 Rev 1 s.2 |   |
| I29 | Service staff | 2 | people | Data sheet FE-118-03 Rev 1 s.2 |   |
| I30 | Sensible heat per person | 250 | Btu/h | Data sheet FE-118-03 Rev 1 s.2 |   |
| I31 | Latent heat per person | 200 | Btu/h | Assumption: ASHRAE light-work value | Not on the data sheet. Effect is under 0.4 lb/h |
| I32 | UPS efficiency | 0.96 | - | Load schedule SE-L7-014 Rev C, row UPS-7 | Holds for 60-85% load; checked on the Load sheet |
| I33 | Width of each equipment zone (Z1, Z2) | 96 | in. | Plan F-P2-118 Rev B |   |
| I34 | Number of equipment zones | 2 | ea | Plan F-P2-118 Rev B |   |
| I35 | Clear depth, back of zone to racks | 72 | in. | Plan F-P2-118 Rev B | 3 ft zone + 3 ft aisle |
| I36 | Depth of RC-40 | 33 | in. | DRM-26418 line 2, 84 x 33 x 76 |   |
| I37 | Service clearance needed in front of RC unit | 36 | in. | DRM-26418 general note |   |
| I38 | Spare 3P-60 A breakers (2 on DP-2, 2 on EM-4) | 4 | ea | Data sheet FE-118-03 Rev 1 s.4 |   |
| Chosen set points and constants |   |   |   |   |   |
| I40 | Room pressure set point | 0.04 | in. w.c. | Design choice | 0.03 is the floor, so the controller is set one step above it. Airflow comes from the leakage test |
| I41 | Sensible air constant | 1.08 | Btu/h·CFM·°F | Standard air | Data sheet says no altitude correction |
| I42 | Air mass flow constant | 4.5 | lb/h per CFM | Standard air, 0.075 lb/ft³ x 60 |   |
| I43 | Heat per lb of moisture | 1076 | Btu/lb | Standard air, equivalent to 4,840 x CFM x ΔW |   |
| I44 | Btu/h per kW | 3412 | - | Unit conversion |   |
| I45 | Atmospheric pressure | 14.696 | psia | Sea level | Data sheet says no altitude correction |
| Ratings quoted as text |   |   |   |   |   |
| I47 | UPS-7 rating | 40 | kW | Load schedule SE-L7-014 Rev C, row UPS-7 |   |
| I48 | Dry bulb at the 73 °F dew point | 81 | °F | Data sheet FE-118-03 Rev 1 s.1 |   |
| I49 | Option 2B humidifier output | 10 | lb/h | DRM-26418 option 1B, 2B |   |
| I50 | Preheat coil 2A | 4.5 | kW | FAP-7731 line 2A |   |
| I51 | PV-300 supply voltage | 120 | V | FAP-7731 line 2 |   |
| I52 | PV-300 current | 5.1 | A | FAP-7731 line 2 | Taken as heat into the room in the stress case |
| I53 | AC-2000, volts x amps | 1296 | VA | KE-260409 line 1.7 | 120 V x 10.8 A. Nameplate, so an upper bound on heat |
| I54 | DH-300, volts x amps | 2579.2 | VA | KE-260409 line 1.3 | 208 V x 12.4 A. Nameplate, so an upper bound on heat |
| I55 | DH-300 at 75 °F / 50% | 196 | pints/day | KE-260409 line 1.3 | The 300 pints/day headline is at 80 °F / 60% |
| I56 | Weight of a pint of water | 1.043 | lb | Physical constant |   |
| I57 | Canister life used | 500 | h | KE-260409 line 2.10 | Quoted as 500-1000 h typical. Low end, read as full-output hours |

… (6 more rows in the original file)

**Sheet: Quotes**

| Quoted data used in this workbook |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Transcribed from RFQ 26-0312, priced options tabulated 13 Apr 2026. USD before tax. Freight is to the Plant 2 dock. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DRM-26418  Dublin Road Mechanical Supply, valid to 29 May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quote | Line | Model | Unit price | Freight each | Start-up each | Lead, wk | Total net kW, 80 F / 40% | Sensible net kW, 75 F | Sensible net kW, 80 F | Airflow, CFM | Input kW | Lowest outdoor temp, F | Width, in. | MCA / MOCP, A | Standard filter |
| DRM-26418 | 1 | Ardent RC-30 | 28900 | 1150 | 1400 | 9 | 35 | 28.9 | 31.8 | 5900 | 11.6 | -20 | 72 | 44.1 / 60 | MERV 8 (MERV 11 = option A) |
| DRM-26418 | 2 | Ardent RC-40 | 35600 | 1300 | 1400 | 10 | 43.8 | 36.7 | 40.2 | 7400 | 14.3 | -20 | 84 | 52.4 / 60 | MERV 8 (MERV 11 = option A) |
| DRM-26418 | 3 | Ardent RC-55 | 46800 | 1650 | 1600 | 16 | 58.9 | 49 | 53.5 | 9800 | 19.2 | -20 | 99 | 68.0 / 80 | MERV 8, no option quoted |
| DRM-26418 | 4 | Norvale IR-20 | 23400 | 600 | 750 | 7 | 20.1 | 17 | 19.6 | 3100 | 6.6 | -20 | 12 | 21.0 / 30 | Washable mesh, no MERV |
| DRM-26418 | 5 | Comfora CS-60 ductless split | 6900 | 310 | 400 | 3 | 17.1 | 12.4 | 13.2 | 1750 | 5.2 | 14 | 37 | 208 V 1 ph, 34 / 50 | Washable mesh, no MERV |
| DRM-26418  factory options (ship with the unit, no freight, start-up or added lead time quoted) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quote | Line | Model / description | Unit price | Freight each | Start-up each | Lead, wk | Data used or remark |   |   |   |   |   |   |   |   |
| DRM-26418 | 1A | MERV 11 filters, RC-30 | 620 | 0 | 0 | 9 |   |   |   |   |   |   |   |   |   |
| DRM-26418 | 2A | MERV 11 filters, RC-40 | 680 | 0 | 0 | 10 | Capacity above holds |   |   |   |   |   |   |   |   |
| DRM-26418 | 1B | Steam canister humidifier, RC-30 | 2950 | 0 | 0 | 9 |   |   |   |   |   |   |   |   |   |
| DRM-26418 | 2B | Steam canister humidifier, RC-40 | 2950 | 0 | 0 | 10 | Electrode type, 10 lb/h, with fill valve and drain |   |   |   |   |   |   |   |   |
| DRM-26418 | 1C | Unit-to-unit control card, RC-30 | 380 | 0 | 0 | 9 |   |   |   |   |   |   |   |   |   |
| DRM-26418 | 2C | Unit-to-unit control card, RC-40 | 380 | 0 | 0 | 10 | Lead/lag rotation, automatic start of standby, shared set points |   |   |   |   |   |   |   |   |
| DRM-26418 | 2D | Extended compressor warranty, years 2-5 | 1240 | 0 | 0 | 10 |   |   |   |   |   |   |   |   |   |
| FAP-7731  Fairwood Air Products, valid to 22 May 2026 (no start-up price quoted) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quote | Line | Model / description | Unit price | Freight each | Start-up each | Lead, wk | Data used or remark |   |   |   |   |   |   |   |   |
| FAP-7731 | 1 | PV-150 make-up air unit | 3280 | 180 | 0 | 5 | 60 - 150 CFM |   |   |   |   |   |   |   |   |
| FAP-7731 | 2 | PV-300 make-up air unit | 6450 | 290 | 0 | 6 | 120 - 300 CFM, MERV 8 + MERV 13, 120 V 5.1 A, 22 x 46 x 20 in. |   |   |   |   |   |   |   |   |
| FAP-7731 | 3 | PV-300H make-up air unit | 8900 | 320 | 0 | 7 | 120 - 300 CFM, MERV 8 + HEPA |   |   |   |   |   |   |   |   |
| FAP-7731 | 4 | PV-300DX make-up air unit | 14600 | 610 | 0 | 13 | 120 - 300 CFM, cools and dries to 55 F dew point, 30 x 78 x 26 in. |   |   |   |   |   |   |   |   |
| FAP-7731 | 5 | PV-600 make-up air unit | 9700 | 380 | 0 | 6 | 300 - 600 CFM |   |   |   |   |   |   |   |   |
| FAP-7731 | 2A | Preheat coil with discharge thermostat | 780 | 0 | 0 | 6 | 4.5 kW, 480 V 3 ph, 5.4 A, ships fitted to the PV-300 |   |   |   |   |   |   |   |   |
| KE-260409  Kessler Environmental, valid to 15 May 2026 (\$0 freight = prepaid) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quote | Line | Model / description | Unit price | Freight each | Start-up each | Lead, wk | Data used or remark |   |   |   |   |   |   |   |   |
| KE-260409 | 1.3 | DH-300 dehumidifier | 6700 | 240 | 0 | 6 | 196 pints/day at 75 F / 50%; 208 V, 12.4 A |   |   |   |   |   |   |   |   |
| KE-260409 | 1.4 | SC-10 steam canister humidifier | 4350 | 140 | 0 | 4 | 10 lb/h, needs water and drain |   |   |   |   |   |   |   |   |
| KE-260409 | 1.5 | UM-8 ultrasonic humidifier | 1690 | 60 | 0 | 2 | 8 lb/h |   |   |   |   |   |   |   |   |
| KE-260409 | 1.7 | AC-2000 room air cleaner, MERV 13 | 4900 | 220 | 0 | 4 | 2,000 CFM; 120 V, 10.8 A |   |   |   |   |   |   |   |   |
| KE-260409 | 2.1 | EM-8 monitor | 1180 | 0 | 0 | 2 | 8 sensor ports |   |   |   |   |   |   |   |   |
| KE-260409 | 2.2 | TH-1 temperature / RH probe | 165 | 0 | 0 | 2 | 1 port |   |   |   |   |   |   |   |   |
| KE-260409 | 2.3 | DP-01 room pressure transmitter | 410 | 0 | 0 | 2 | 1 port, 0 to 0.10 in. w.c. |   |   |   |   |   |   |   |   |
| KE-260409 | 2.4 | LR-25 leak detection rope, 25 ft | 240 | 0 | 0 | 2 | 1 port |   |   |   |   |   |   |   |   |
| KE-260409 | 2.5 | PC-5 fixed particle counter | 5400 | 45 | 0 | 8 | Annual calibration \$690 |   |   |   |   |   |   |   |   |
| KE-260409 | 2.6 | F-RC40-11 filter set, MERV 11 | 212 | 0 | 0 | 2 | For one RC-40 |   |   |   |   |   |   |   |   |
| KE-260409 | 2.7 | F-RC30-11 filter set, MERV 11 | 188 | 0 | 0 | 2 | For one RC-30 |   |   |   |   |   |   |   |   |
| KE-260409 | 2.8 | F-PV-8 prefilter, MERV 8 | 18 | 0 | 0 | 2 | Cartons of 12 |   |   |   |   |   |   |   |   |
| KE-260409 | 2.9 | F-PV-13 final filter, MERV 13 | 96 | 0 | 0 | 2 | For one PV-300 |   |   |   |   |   |   |   |   |
| KE-260409 | 2.10 | CAN-10 steam canister | 185 | 0 | 0 | 2 | 500-1000 h typical life |   |   |   |   |   |   |   |   |
| KE-260409 | 2.11 | TM-2436 tacky mat, case of 4 | 148 | 0 | 0 | 1 | 30 layers per mat |   |   |   |   |   |   |   |   |
| KE-260409 | 2.12 | VAC-H HEPA vacuum with brush kit | 890 | 0 | 0 | 2 |   |   |   |   |   |   |   |   |   |

**Sheet: Load**

| Cooling load and server airflow |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Basis: configured maximum of everything the room will hold, Phase 2 included (Corvane 3.2a, meeting notes). |   |   |   |   |   |   |   |   |   |   |
| Rack | Equipment | Qty | Installed | Config. max, W each | FAT average, W each | Airflow, CFM each | Max, W, full room | Max, W, day one | Airflow, CFM, full room | FAT average, W, day one |
| R1 | RIP-01..08, render node | 8 | Day one | 1050 | 742 | 130 | 8400 | 8400 | 1040 | 5936 |
| R2 | RIP-09..16, render node | 8 | Day one | 1050 | 742 | 130 | 8400 | 8400 | 1040 | 5936 |
| R2 | RIP-17..20, render node | 4 | Phase 2 | 1050 |   | 130 | 4200 | 0 | 520 | 0 |
| R3 | STO-01, -02, NVMe job store | 2 | Day one | 1180 | 865 | 150 | 2360 | 2360 | 300 | 1730 |
| R3 | HN-01, -02, head / queue node | 2 | Day one | 560 | 318 | 70 | 1120 | 1120 | 140 | 636 |
| R3 | SW-01, -02, 100 GbE switch | 2 | Day one | 340 | 262 | 60 | 680 | 680 | 120 | 524 |
| R3 | KVM-01, console | 1 | Day one | 60 | 24 | 0 | 60 | 60 | 0 | 24 |
| R4 | VIS-01..04, web inspection server | 4 | Day one | 980 | 690 | 120 | 3920 | 3920 | 480 | 2760 |
| R4 | LIF-01..06, printbar data interface | 6 | Day one | 220 | 188 | 40 | 1320 | 1320 | 240 | 1128 |
|   | Total on UPS output |   |   |   |   |   | 30460 | 26260 | 3880 | 18674 |
| Source: load schedule SE-L7-014 Rev C, 9 Apr 2026. PSU ratings are 1+1 and are not a load (schedule note 1). The FAT average is shown only to explain why smaller units can look adequate; it is not used. |   |   |   |   |   |   |   |   |   |   |
| Cooling load, kW |   |   |   |   |   |   |   |   |   |   |
| Step | Item |   |   |   |   |   | Full room (design) | Day one |   | How it is worked |
| 1 | IT equipment |   |   |   |   |   | 30.46 | 26.26 |   | Sum of configured maximum |
| 2 | UPS loss |   |   |   |   |   | 1.2692 | 1.0942 |   | Output x (1 / efficiency - 1) |
| 3 | Lights |   |   |   |   |   | 0.228 | 0.228 |   | Fixtures x watts |
| 4 | Service staff |   |   |   |   |   | 0.1465 | 0.1465 |   | People x 250 Btu/h |
| 5 | North wall, from press hall |   |   |   |   |   | 0.3939 | 0.3939 |   | U x area x (press hall - room) |
| 6 | East wall, outside |   |   |   |   |   | 0.1773 | 0.1773 |   | U x area x 28 °F |
| 7 | Make-up air, sensible |   |   |   |   |   | 1.3171 | 1.3171 |   | 1.08 x CFM at set point x (outdoor - room) |
| 8 | Subtotal |   |   |   |   |   | 33.9919 | 29.6169 |   |   |
| 9 | Design margin |   |   |   |   |   | 3.3992 | 2.9617 |   | 10% of subtotal |
| 10 | Design sensible cooling load |   |   |   |   |   | 37.3911 | 32.5786 |   | One unit must hold this with the other out of service (Corvane 3.2d) |
| Checks |   |   |   |   |   |   |   |   |   |   |
|   | UPS loading, full room |   |   |   |   |   | 0.7615 |   |   | 40 kW UPS. Must be 60-85% for the 96% efficiency to hold |
|   | UPS loading, day one |   |   |   |   |   | 0.6565 |   |   | Same |
|   | One RC-40 at 80 °F return, kW |   |   |   |   |   | 40.2 |   |   | DRM-26418 line 2 |
|   | Margin of one RC-40 over design load, kW |   |   |   |   |   | 2.8089 |   |   | On top of the 10% already in the load |
|   | Load if the minimum 0.03 in. w.c. airflow were used, kW |   |   |   |   |   | 37.1728 |   |   | Shows the 0.04 set point costs about 0.2 kW |
|   | Stress case, kW |   |   |   |   |   | 38.7031 |   |   | Make-up unit flat out at 300 CFM, its fan power (120 V x 5.1 A) as heat, and press hall at its logged peak, all together |
|   | One RC-40 still holds the stress case? |   |   |   |   |   | Yes |   |   |   |
|   | One RC-30 at 80 °F return less day-one design load, kW |   |   |   |   |   | -0.7786 |   |   | RC-30 falls short even before Phase 2 |
|   | FAT average basis, kW, for comparison only |   |   |   |   |   | 23.8864 |   |   | The basis Corvane 3.2a rules out. An RC-30 would look sufficient on it |
|   | One RC-40 at 75 °F return less design load, kW |   |   |   |   |   | -0.6911 |   |   | Negative. If return air ran at 75 °F, one unit would be short by this much with margin included; without the margin it still holds. Corvane 3.2c sets 80 °F as the selection basis |
|   | Seconds for room air alone to rise 9 °F with no cooling, full room |   |   |   |   |   | 21.7228 |   |   | OPEN ITEM, Corvane 3.1. Air at 0.075 lb/ft³ and 0.24 Btu/lb·°F. Racks and walls will slow the rise, by an amount we cannot show. Matters between failure of the running unit and start of the standby |

**Sheet: Make-up air**

| Make-up air and room pressure |   |   |   |   |   |
|---|---|---|---|---|---|
| Airflow comes from the leakage test of 2 April 2026, with the room sealed as it will be turned over. |   |   |   |   |   |
| Leakage test | Pressure, in. w.c. | Supply, CFM |   | Source |   |
| Test point | 0.01 | 99 |   | Data sheet FE-118-03 Rev 1 s.3 |   |
| Test point | 0.02 | 148 |   | Data sheet FE-118-03 Rev 1 s.3 |   |
| Test point | 0.03 | 186 |   | Data sheet FE-118-03 Rev 1 s.3 |   |
| Test point | 0.04 | 219 |   | Data sheet FE-118-03 Rev 1 s.3 |   |
| Test point | 0.05 | 248 |   | Data sheet FE-118-03 Rev 1 s.3 |   |
| Minimum airflow at 0.03 in. w.c. | 0.03 | 186 |   | Corvane 3.4a |   |
| Design airflow at set point | 0.04 | 219 |   | Set point must be one of the five test points |   |
| Leakage exponent n |   | 0.5706 |   | Fit to the first and last test point, Q = C x dP^n |   |
| Make-up unit selection |   |   |   |   |   |
| Unit | Min CFM | Max CFM | Lead, wk | Result | Covers? |
| PV-150 | 60 | 150 | 5 | Too small: cannot reach 0.03 | No |
| PV-300 | 120 | 300 | 6 | Selected, with preheat coil 2A | Yes |
| PV-300H | 120 | 300 | 7 | Fits, but HEPA is not required (Corvane 3.4b asks for MERV 13) | Yes |
| PV-300DX | 120 | 300 | 13 | Arrives too late (Schedule sheet) and is 78 in. long against a zone about 65 in. long (scaled from plan) | Yes |
| PV-600 | 300 | 600 | 6 | Minimum airflow is above what the room needs | No |
| Pressure a PV-150 reaches at 150 CFM |   | 0.0207 |   | in. w.c. from the fit. Below 0.03 |   |
| Pressure a PV-300 could reach at 300 CFM |   | 0.0698 |   | in. w.c. from the fit |   |
| Leakage growth the PV-300 can absorb at 0.03 |   | 0.6129 |   | As door gaskets and penetrations age |   |
| Preheat: make-up air must enter at 50 °F or warmer (Corvane 3.4b) |   |   |   |   |   |
| Heat needed at design airflow, kW |   | 3.1194 |   | 1.08 x CFM x (50 - 5) / 3412 |   |
| Heat needed at 300 CFM, kW |   | 4.2732 |   | Unit flat out |   |
| Coil 2A, kW |   | 4.5 |   | FAP-7731 line 2A |   |
| Coil is enough at any airflow? |   | Yes |   |   |   |
| Entering temperature at design airflow with coil full on, °F |   | 69.9163 |   | Set the discharge thermostat to 55 °F |   |

**Sheet: Humidity**

| Humidification and dehumidification |   |   |   |   |   |
|---|---|---|---|---|---|
| Both sized on make-up airflow at local winter and summer design conditions (Corvane 3.3a). |   |   |   |   |   |
| Air condition | Temp, °F | RH | Vapor pressure, psia | Moisture, lb/lb | Source |
| Winter outdoor | 5 | 0.8 | 0.0192 | 0.0008 | Data sheet. Saturation over ice |
| Summer outdoor, at dew point | 73 | 1 | 0.4022 | 0.0175 | Data sheet, 73 °F dew point |
| Rack inlet, design point | 72 | 0.45 | 0.175 | 0.0075 | Corvane 3.1 |
| Rack inlet, 35% floor | 72 | 0.35 | 0.1361 | 0.0058 | Corvane 3.1 |
| Rack inlet, 60% ceiling | 72 | 0.6 | 0.2333 | 0.01 | Corvane 3.1 |
| Dew point limit | 59 | 1 | 0.2474 | 0.0106 | Corvane 3.1, 59 °F |
| Return air at rating point | 80 | 0.4 | 0.2029 | 0.0087 | DRM-26418 rating condition |
| Saturation pressure: ASHRAE Fundamentals, Psychrometrics chapter, equations for ice (below 32 °F) and water. |   |   |   |   |   |
| Winter: humidifier |   |   |   |   |   |
|   | At 0.03 | At set point | At 300 CFM |   | How it is worked |
| Make-up air, CFM | 186 | 219 | 300 |   | Make-up air sheet |
| Steam needed to hold 45% at 72 °F, lb/h | 5.5922 | 6.5844 | 9.0197 |   | 4.5 x CFM x (room - outdoor moisture) |
| Humidifier in one RC-40 (option 2B), lb/h |   | 10 |   |   | DRM-26418 line 2B |
| Spare, lb/h |   | 3.4156 |   |   | Covers any moisture the running coil takes out |
| Summer: dehumidification by the running RC-40 |   |   |   |   |   |
| Moisture in make-up air, to return rating point, lb/h |   | 8.6626 |   |   | 4.5 x CFM x (outdoor - return moisture) |
| Moisture from two staff, lb/h |   | 0.3717 |   |   | Assumed 200 Btu/h each |
| Total to remove, lb/h |   | 9.0343 |   |   |   |
| Latent capacity of one RC-40, kW |   | 3.6 |   |   | Total less sensible, both net at 80 °F / 40% return |
| Latent capacity of one RC-40, lb/h |   | 11.4156 |   |   |   |
| Spare, lb/h |   | 2.3813 |   |   |   |
| RH at the 72 °F rack inlet when return is 80 °F / 40% |   | 0.5219 |   |   | Same moisture, cooler air. Inside 35-60%, above the 45% design point. This is the worst summer hour |
| Is that inside the 59 °F dew point limit? |   | Yes |   |   |   |
| Low heat load: will the unit still dry the air? |   |   |   |   |   |
| Compressor run time needed to dry at the worst hour |   | 0.7914 |   |   | Share of full latent capacity |
| Sensible cooling that comes with it, kW |   | 31.8144 |   |   | At the quoted sensible / total ratio |
| Room heat on day one, no margin, kW |   | 28.9237 |   |   | Make-up air term at the 81 °F dry bulb that goes with the 73 °F dew point |
| Room heat with no racks, no margin, kW |   | 1.423 |   |   | The 7-day hold before delivery |
| Reheat needed on day one, kW |   | 2.8906 |   |   |   |
| Reheat needed with no racks, kW, upper bound |   | 30.3913 |   |   | OPEN ITEM. The RC-40 price includes electric reheat but the quote gives no kW. This is an upper bound: it assumes the quoted ratio with no airflow turndown in the drying cycle, and the 1% dew point |
| Fallback: DH-300 at 75 °F / 50%, lb/h |   | 8.5178 |   |   | 196 pints/day x 1.043 lb/pint. KE-260409 line 1.3 |
| Needed to hold the 60% / 59 °F limits, lb/h |   | 7.3584 |   |   | Empty room, no staff. DH-300 covers it with no reheat |
| DH-300 with leak rope and second EM-8, USD |   | 8360 |   |   | 6 weeks. It has a condensate pump, so Corvane 3.5 wants a leak rope, and the first EM-8 is full. Buy only if the reheat answer is not good enough |
| First-year steam canisters |   |   |   |   |   |
| Water added over the logged year, lb |   | 19005.4 |   |   | Hour by hour from logger HL-12 at set-point airflow. The empty room stood in for outdoor moisture; actual outdoor air may be drier on some hours |
| Hours at full 10 lb/h output |   | 1900.54 |   |   |   |
| Canister life used, h |   | 500 |   |   | KE-260409 line 2.10: 500-1000 h typical. Low end taken, read as full-output hours |
| Canisters used in the year |   | 4 |   |   |   |
| Spare held |   | 1 |   |   | Corvane 3.7 |
| Canisters to order |   | 5 |   |   | Corvane minimum would be 3: a new one in each unit at the start of the heating season, plus one spare. The season needs more |

**Sheet: Dust**

| Dust control |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Survey results against ISO 14644-1 Class 8, and a steady-state particle balance for the finished room. |   |   |   |   |   |   |   |
| Location (BWIH 26-117, 24 Mar 2026) | ≥ 0.5 µm /m³ | ≥ 1.0 µm /m³ | ≥ 5.0 µm /m³ | 0.5 over? | 1.0 over? | 5.0 over? | Note |
| 1 SW corner | 2410000 | 612000 | 27600 | ok | ok | ok |   |
| 2 W wall, mid | 2780000 | 735000 | 41200 | ok | ok | Over |   |
| 3 NW corner | 2650000 | 688000 | 36900 | ok | ok | Over |   |
| 4 At D-118B | 3120000 | 861000 | 58300 | ok | Over | Over |   |
| 5 Center, N | 2890000 | 774000 | 47100 | ok | ok | Over |   |
| 6 Center, S | 2240000 | 548000 | 22800 | ok | ok | ok |   |
| 7 SE corner | 2570000 | 641000 | 33500 | ok | ok | Over |   |
| 8 E wall, mid | 2960000 | 803000 | 52700 | ok | ok | Over |   |
| 9 NE corner, at L-1 | 3310000 | 917000 | 69400 | ok | Over | Over |   |
| 10 At D-118A | 2480000 | 598000 | 26100 | ok | ok | ok |   |
| Mean | 2741000 | 717700 | 41560 | 0 of 10 | 2 of 10 | 7 of 10 |   |
| Class 8 limit | 3520000 | 832000 | 29300 |   |   |   | Survey table 2. The room fails today |
| Press hall, column C4 | 11600000 | 3940000 | 312000 |   |   |   | Survey table 3 |
| Outside at louver L-1 | 6420000 | 611000 | 14800 |   |   |   | Survey table 3 |
| Filtered recirculation |   |   |   |   |   |   |   |
| Room volume, ft³ | 4320 |   |   |   |   |   |   |
| Needed at 20 volumes/h, CFM | 1440 |   |   |   |   |   | Corvane 3.4c |
| One RC-40 fan, CFM | 7400 |   |   |   |   |   | All of it passes MERV 11 (option 2A) |
| Room volumes per hour, one unit | 102.778 |   |   |   |   |   |   |
| Particle balance, one RC-40 running, room at set-point pressure |   |   |   |   |   |   |   |
|   | ≥ 0.5 µm | ≥ 1.0 µm | ≥ 5.0 µm |   |   |   | Basis |
| MERV 13 efficiency, make-up air | 0.5 | 0.85 | 0.9 |   |   |   | ASHRAE 52.2 minimum for the size band starting at each count size. Assumption: not in the quotes |
| MERV 11 efficiency, recirculated air | 0.2 | 0.65 | 0.85 |   |   |   | Same |
| Make-up air contribution, count/m³ | 413767 | 3991.12 | 49.7957 |   |   |   | CFM x outside x (1 - eff) / (make-up CFM + recirculated CFM x eff) |
| Share of Class 8 limit used by make-up air | 0.1175 | 0.0048 | 0.0017 |   |   |   |   |
| Raw press hall air the room could take in and still meet Class 8, CFM | 454.956 | 1056.87 | 610.223 |   |   |   | Well-mixed room. With the room under pressure, air leaks out, not in, so this is spare capacity for door openings, people and paper |
| Smallest of the three, CFM | 454.956 |   |   |   |   |   |   |
| This is a calculation, not a measurement. Class 8 is proved only by the turnover count (Corvane 3.5), which none of the three quotes includes. |   |   |   |   |   |   |   |
| Gas corrosion: coupons, 20 Feb to 22 Mar 2026 |   |   |   |   |   |   |   |
|   | Copper, Å / 30 d | Silver, Å / 30 d |   |   |   |   | Source |
| Measured | 118 | 94 |   |   |   |   | BWIH 26-117 s.5 |
| G1 limit | 300 | 200 |   |   |   |   | ISA-71.04, as quoted in the survey |
| Result | G1 | G1 |   |   |   |   | No gas filtration needed. One winter month with the old air supply |

**Sheet: Cooling options**

| Cooling options compared |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each option set against the same load and the same Corvane tests. N+1: capacity counted with one unit out of service. |   |   |   |   |   |   |   |   |
|   | 2 x RC-30 | 3 x RC-30 | 2 x RC-40 (selected) | 2 x RC-55 | 3 x IR-20 in-row | 3 x CS-60 mini-split, nothing added | 4 x CS-60 mini-split | 5 x CS-60 mini-split |
| Units bought | 2 | 3 | 2 | 2 | 3 | 3 | 4 | 5 |
| Sensible kW each, 80 °F return | 31.8 | 31.8 | 40.2 | 53.5 | 19.6 | 13.2 | 13.2 | 13.2 |
| Sensible kW, one unit out | 31.8 | 63.6 | 40.2 | 53.5 | 39.2 | 26.4 | 39.6 | 52.8 |
| Design load, kW | 37.3911 | 37.3911 | 37.3911 | 37.3911 | 37.3911 | 37.3911 | 37.3911 | 37.3911 |
| Heat from added air cleaner and dehumidifier, kW | 0 | 0 | 0 | 0 | 4.2627 | 0 | 4.2627 | 4.2627 |
| Spare (+) or short (-), kW | -5.5911 | 26.2089 | 2.8089 | 16.1089 | -2.4539 | -10.9911 | -2.0539 | 11.1461 |
| Holds the load, N+1? | No | Yes | Yes | Yes | No | No | No | Yes |
| Airflow, one unit out, CFM | 5900 | 11800 | 7400 | 9800 | 6200 | 3500 | 5250 | 7000 |
| At least server airflow? | Yes | Yes | Yes | Yes | Yes | No | Yes | Yes |
| Runs at 5 °F outdoors? | Yes | Yes | Yes | Yes | Yes | No | No | No |
| MERV 11 on recirculated air quoted? | Yes | Yes | Yes | No | No | No | No | No |
| Fits the room? | Yes | No | Yes | No | No | Yes | Yes | Yes |
| Fits spare breakers? | Yes | Yes | Yes | No | See note | No | No | No |
| Lead time, wk | 9 | 9 | 10 | 16 | 7 | 3 | 3 | 3 |
| In time? | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes |
| Units, freight, start-up | 62900 | 94350 | 76600 | 100100 | 74250 | 22830 | 30440 | 38050 |
| Factory options A, B, C | 7900 | 11850 | 8020 | 0 | 0 | 0 | 0 | 0 |
| Added SC-10, DH-300, AC-2000 | 0 | 0 | 0 | 0 | 16550 | 0 | 16550 | 16550 |
| Cooling subtotal | 70800 | 106200 | 84620 | 100100 | 90800 | 22830 | 46990 | 54600 |
| Rest of package | 13818 | 14382 | 13962 | 12690 | 12690 | 12690 | 12690 | 12690 |
| Package total | 84618 | 120582 | 98582 | 112790 | 103490 | 35520 | 59680 | 67290 |
| Within the line? | Yes | No | Yes | No | Yes | Yes | Yes | Yes |
| Passes every test? | No | No | Yes | No | No | No | No | No |
| Heat from added boxes: nameplate volts x amps of AC-2000 (120 V x 10.8 A) and DH-300 (208 V x 12.4 A), plus 10%. An upper bound. The heat a dehumidifier releases from the moisture itself is left out, which favors the option. |   |   |   |   |   |   |   |   |
| IR-20 and CS-60 have washable mesh filters and no quoted humidifier. CS-60 has no quoted drying cycle; IR-20 has none available. The AC-2000, DH-300 and SC-10 are added to bring them as close to Corvane section 3 as the quotes allow. |   |   |   |   |   |   |   |   |
| An AC-2000 filters 2,000 CFM, above the 1,440 CFM minimum, but the air through the cooling units still passes only mesh. Corvane 3.4c asks for MERV 11 on recirculated air, so this is not counted as a pass. |   |   |   |   |   |   |   |   |
| Fit: RC units go one to a zone, two zones, 96 in. each. IR-20 sits between racks, but rack positions are fixed (SE-L7-009) and the row is full. It needs 30 A breakers: three 3P-30 A spares exist and the preheat coil needs one. |   |   |   |   |   |   |   |   |
| CS-60 needs a 208 V 1-phase circuit of 34 A MCA / 50 A MOCP per unit. The only 208 V spares are two 2P-30 A. All of the splits would need a new panel. |   |   |   |   |   |   |   |   |
| RC-55 needs an 80 A breaker; the largest spare is 60 A. No MERV 11, humidifier or control option is quoted for it, so its package total is understated. |   |   |   |   |   |   |   |   |
| Package totals: RC options carry three replacement MERV 11 sets per unit. A third RC-30 would also need a leak rope and a second EM-8, not included. |   |   |   |   |   |   |   |   |
| Other points |   |   |   |   |   |   |   |   |
| Corvane 3.2d needs rotation and automatic start of the standby. The RC units get it from option C. No such control is quoted for the CS-60. The CS-60 warranty is 1 year if used for equipment cooling. |   |   |   |   |   |   |   |   |
| Clear space in front of an RC-40, in. | 39 | Yes | Zone 36 in. plus aisle 36 in., less unit depth. 36 in. needed |   |   |   |   |   |
| Suggested feeds: one RC-40 from DP-2 and one from EM-4, so a fault on one panel cannot stop both, and one unit (which holds the whole load) has generator power. Facilities to confirm that the generator has capacity for one RC-40 (52.4 A MCA) and whether LP-2C, which feeds the PV-300, is generator … |   |   |   |   |   |   |   |   |
| Condensers: the quote gives no footprint. Dublin Road to confirm two fit pad CP-3, 14 ft x 8 ft. Aim the discharge plenums at the rack fronts (south side). |   |   |   |   |   |   |   |   |

**Sheet: Quantities**

| Monitoring points and first-year consumables |   |   |   |   |
|---|---|---|---|---|
| Quantities that feed the purchase list. |   |   |   |   |
| Monitor ports |   |   |   |   |
| Point | Qty |   |   | Basis |
| Temp / RH at rack inlets, R1 to R4 | 4 |   |   | Corvane 3.5: every equipment rack, 5 ft above floor. UPS and battery cabinets are not racks |
| Temp / RH in return air path | 1 |   |   | Corvane 3.5 |
| Room pressure to press hall | 1 |   |   | Corvane 3.5 |
| Leak rope, one under each RC-40 | 2 |   |   | Corvane 3.5: units have a water supply and condensate pump. Make-up unit has neither |
| Ports used | 8 |   |   |   |
| Ports on one EM-8 | 8 |   |   | KE-260409 line 2.1. No port is spare |
| EM-8 units | 1 |   |   |   |
| First-year filters: replacements after the set that ships in each unit |   |   |   |   |
| Filter | Units | Months between changes | To order | Basis |
| Recirculation, MERV 11 | 2 | 3 | 6 | Corvane 3.7, paper plant, first year. First set ships installed (DRM general note) |
| Make-up prefilter, MERV 8 | 1 | 1 | 12 | Corvane 3.7, monthly. First set ships with the unit. Rounded up to a carton of 12 |
| Make-up final, MERV 13 | 1 | 6 | 1 | Corvane 3.7. First set ships with the unit |
| Steam canisters |   |   | 5 | Humidity sheet |
| Housekeeping |   |   |   |   |
| Tacky mats, case of 4 |   |   | 1 | Corvane 3.4d. One door in regular use, D-118A (D-118B is locked and taped, plan note 3). 120 layers, about two peels a week |
| HEPA vacuum |   |   | 1 | Corvane 3.4d: HEPA vacuums only |
| One humidifier or two? |   |   |   |   |
| Option 2B in both RC-40s, USD |   |   | 5900 | Selected. Units rotate, so a humidifier in only one unit is off when that unit is on standby |
| One stand-alone SC-10, USD |   |   | 5910 | SC-10 delivered, plus its leak rope, plus a second EM-8 because the first is full. Saves nothing |

**Sheet: Purchase list**

| Purchase list |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Three purchase orders. USD before tax. Prices, freight, start-up and lead times link to the Quotes sheet; quantities link to the Quantities sheet. |   |   |   |   |   |   |   |   |   |
| PO 1:  DRM-26418  Dublin Road Mechanical Supply, quotes@dublinroadmech.example, quote valid to 29 May 2026, Net 30 |   |   |   |   |   |   |   |   |   |
| # | Quote | Line | Model, options and configuration | Qty | Unit price | Freight each | Start-up each | Line total | Lead, wk |
| 1 | DRM-26418 | 2 | Ardent RC-40 perimeter DX unit, air cooled, with remote condenser and low-ambient kit. 480 V 3 ph. UPFLOW WITH FRONT DISCHARGE PLENUM (no raised floor) | 2 | 35600 | 1300 | 1400 | 76600 | 10 |
| 2 | DRM-26418 | 2A | MERV 11 filters in place of MERV 8, RC-40 | 2 | 680 | 0 | 0 | 1360 | 10 |
| 3 | DRM-26418 | 2B | Steam canister humidifier, electrode type, 10 lb/h, RC-40 | 2 | 2950 | 0 | 0 | 5900 | 10 |
| 4 | DRM-26418 | 2C | Unit-to-unit control card: lead/lag rotation, automatic start of standby, RC-40 | 2 | 380 | 0 | 0 | 760 | 10 |
|   |   |   | PO 1 subtotal |   |   |   |   | 84620 |   |
| PO 2:  FAP-7731  Fairwood Air Products, sales@fairwoodair.example, quote valid to 22 May 2026, Net 30 |   |   |   |   |   |   |   |   |   |
| # | Quote | Line | Model, options and configuration | Qty | Unit price | Freight each | Start-up each | Line total | Lead, wk |
| 5 | FAP-7731 | 2 | PV-300 make-up air unit, MERV 8 + MERV 13, built-in pressure controller, 120 V, ceiling hung. Set point 0.04 in. w.c. | 1 | 6450 | 290 | 0 | 6740 | 6 |
| 6 | FAP-7731 | 2A | Preheat coil, 4.5 kW, 480 V 3 ph, fitted in the PV-300. Discharge set to 55 °F | 1 | 780 | 0 | 0 | 780 | 6 |
|   |   |   | PO 2 subtotal |   |   |   |   | 7520 |   |
| PO 3:  KE-260409  Kessler Environmental, orders@kesslerenv.example, quote valid to 15 May 2026, Net 30 |   |   |   |   |   |   |   |   |   |
| # | Quote | Line | Model, options and configuration | Qty | Unit price | Freight each | Start-up each | Line total | Lead, wk |
| 7 | KE-260409 | 2.1 | EM-8 monitor, rack mount, 8 ports, SNMP | 1 | 1180 | 0 | 0 | 1180 | 2 |
| 8 | KE-260409 | 2.2 | TH-1 temperature / RH probe, 15 ft lead: R1 to R4 inlets, one in return air | 5 | 165 | 0 | 0 | 825 | 2 |
| 9 | KE-260409 | 2.3 | DP-01 room pressure transmitter, 0 to 0.10 in. w.c., with tubing kit | 1 | 410 | 0 | 0 | 410 | 2 |
| 10 | KE-260409 | 2.4 | LR-25 leak detection rope, 25 ft: one under each RC-40 | 2 | 240 | 0 | 0 | 480 | 2 |
| 11 | KE-260409 | 2.6 | F-RC40-11 filter set, MERV 11, for RC-40 | 6 | 212 | 0 | 0 | 1272 | 2 |
| 12 | KE-260409 | 2.8 | F-PV-8 prefilter, MERV 8, for PV-300 (one carton of 12) | 12 | 18 | 0 | 0 | 216 | 2 |
| 13 | KE-260409 | 2.9 | F-PV-13 final filter, MERV 13, for PV-300 | 1 | 96 | 0 | 0 | 96 | 2 |
| 14 | KE-260409 | 2.10 | CAN-10 steam canister, fits option 2B | 5 | 185 | 0 | 0 | 925 | 2 |
| 15 | KE-260409 | 2.11 | TM-2436 tacky mat, 24 x 36 in., case of 4 | 1 | 148 | 0 | 0 | 148 | 1 |
| 16 | KE-260409 | 2.12 | VAC-H HEPA vacuum with brush kit | 1 | 890 | 0 | 0 | 890 | 2 |
|   |   |   | PO 3 subtotal |   |   |   |   | 6442 |   |
|   |   |   | Total |   |   |   |   | 98582 |   |
|   |   |   | Equipment line |   |   |   |   | 110000 |   |
|   |   |   | Left in the line |   |   |   |   | 11418 |   |
|   |   |   | Longest lead time, weeks |   |   |   |   | 10 |   |
| By type |   |   |   |   |   |   |   |   |   |
|   |   |   | Equipment, options and consumables |   |   |   |   | 92892 |   |
|   |   |   | Freight |   |   |   |   | 2890 |   |
|   |   |   | Vendor start-up |   |   |   |   | 2800 |   |
|   |   |   | Not in the total. Only if reheat is not confirmed: 1 x DH-300 (KE-260409 line 1.3), 1 x LR-25 (2.4), 1 x EM-8 (2.1) |   |   |   |   | 8360 |   |
|   |   |   | Total with that addition |   |   |   |   | 106942 |   |
| Line numbers repeat between quotes: "2A" is the MERV 11 option on DRM-26418 and the preheat coil on FAP-7731. Order by quote number and line together. Fairwood and Kessler quote no start-up; Facilities commissions those items. Installation is in project FP-26-031. |   |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Delivery schedule |   |   |   |
|---|---|---|---|
| Working back from Monday 10 August, and forward from purchase orders on Friday 1 May. |   |   |   |
| Working back |   | Date / value | How it is worked |
| Racks land |   | 2026-08-10 | Fixed |
| Latest start of the 7-day hold |   | 2026-08-03 | Corvane 3.6. All equipment commissioned and on final controls |
| Latest finish of installation and commissioning |   | 2026-07-31 | Working day before the hold starts |
| Latest start of installation |   | 2026-07-20 | 10 working days. No plant holiday assumed in July after the 4th |
| Latest arrival of the last piece |   | 2026-07-17 | Friday before. Installation starts the Monday after arrival (data sheet s.5) |
| Purchase orders issued |   | 2026-05-01 | Received by the vendors the same day |
| Longest lead time that works, weeks |   | 11 | Anything longer misses the racks |
| Working forward, selected equipment |   | Date / value | How it is worked |
| Longest lead time on the purchase list, weeks |   | 10 | RC-40 |
| Last piece arrives |   | 2026-07-10 |   |
| Installation starts |   | 2026-07-13 | Monday after arrival |
| Installation and commissioning complete |   | 2026-07-24 | 10th working day |
| Trial run starts |   | 2026-07-27 | Next working day. Room on final controls from here on |
| Required 7-day hold starts |   | 2026-08-03 | Corvane 3.6: the 7 days before the racks |
| Days of trial run before the required hold |   | 7 | Time to find and fix a fault. The particle count belongs in this week |
| Weeks the last delivery can slip |   | 1 |   |
| Latest purchase order date |   | 2026-05-08 | A slip in capital review past this date misses the racks |
| Long-lead items turned down | Lead, wk | Arrives | Meets latest arrival? |
| RC-55 | 16 | 2026-08-21 | No |
| PV-300DX | 13 | 2026-07-31 | No |

… (2 more sheets in the original file: Logger, Logger data)
