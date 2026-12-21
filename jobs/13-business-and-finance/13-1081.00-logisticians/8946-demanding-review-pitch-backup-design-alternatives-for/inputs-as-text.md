# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CabinetTemps\_HoursByBand.xlsx

[Open the file](inputs/CabinetTemps_HoursByBand.xlsx) · Excel workbook, 6 KB

**Sheet: Hours by band**

| Axis cabinet air temperature – hours in band, 1 Jun 2025 to 31 May 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| SCADA tag PIT\_CAB\_T1 (cabinet, beside the backup pack). Site value = average of all turbines reporting. 8,760 h per site. |   |   |   |   |   |
| Band, °C | Double Mountain | Rio Escondido | Caprock Mesa | Llano Viejo | Sand Hollow |
| -20 to -15 | 0 | 0 | 17 | 6 | 0 |
| -15 to -10 | 5 | 0 | 61 | 29 | 6 |
| -10 to -5 | 25 | 0 | 177 | 107 | 26 |
| -5 to 0 | 90 | 8 | 370 | 275 | 84 |
| 0 to 5 | 246 | 49 | 686 | 585 | 225 |
| 5 to 10 | 496 | 196 | 947 | 872 | 465 |
| 10 to 15 | 788 | 548 | 1027 | 1110 | 811 |
| 15 to 20 | 1022 | 1035 | 1164 | 1214 | 1027 |
| 20 to 25 | 1193 | 1295 | 1113 | 1172 | 1132 |
| 25 to 30 | 1251 | 1476 | 1085 | 1134 | 1157 |
| 30 to 35 | 1164 | 1426 | 910 | 1001 | 1184 |
| 35 to 40 | 978 | 1281 | 601 | 664 | 1012 |
| 40 to 45 | 731 | 845 | 361 | 372 | 769 |
| 45 to 50 | 469 | 426 | 162 | 156 | 505 |
| 50 to 55 | 208 | 140 | 60 | 51 | 233 |
| 55 to 60 | 70 | 31 | 15 | 12 | 91 |
| 60 to 65 | 20 | 4 | 4 | 0 | 27 |
| 65 to 70 | 4 | 0 | 0 | 0 | 6 |
| Total hours | 8760 | 8760 | 8760 | 8760 | 8760 |
| Annual mean, °C | 27.1 | 29.2 | 19.7 | 20.9 | 27.6 |
| Fleet mean, weighted by turbine count: 24.9 °C |   |   |   |   |   |
| Cabinets are unheated and uncooled. Summer highs are with the nacelle parked in sun. |   |   |   |   |   |

## CallNotes\_PreBoard\_2026-06-04.docx

[Open the file](inputs/CallNotes_PreBoard_2026-06-04.docx) · Word document, 38 KB

#### Call notes: pitch backup change, Cross Timbers fleet

On the call: Yolanda Carter, Vernon Brown, Patricia Gonzalez (Cross Timbers); Josiah Burke, Mary Flores, Marcus Valdez, Evelyn Herrera, Gregory Murphy (Barton Ridge). Zachary Schultz sent apologies, at a supplier audit in Houston.

##### Where people are

- Josiah walked through the three alternatives. He would take B at all five sites. He sees C as the fallback if the board wants more stored energy.

- Vernon said his site leads like A. It is the box they know, the PM techs can fit it, and there is no programme to plan around. He asked twice whether A would really change anything for his people. Josiah: charge setting only.

- Yolanda has no fixed view. She wants one recommendation her board can vote on, and does not want to reopen this in two years.

- Evelyn reminded everyone that the vote can be “approve as amended”. Amendments have to be in writing before the meeting.

##### Double Mountain

- Vernon: the store roof is being replaced in August, so packs will sit in the machine shop for about three weeks.

- He expects a busy autumn there. The last big pack change at Double Mountain was the 2022 to 2023 one.

- Hail on 12 May took out nacelle anemometers on eleven turbines. Claim is open. Not related to this change.

##### Budget and planning

- Finance on both sides is working up the money for all three alternatives. Patricia will bring that to the board herself.

- Patricia gave the 2027 to 2029 asset plan headlines. Caprock Mesa gets new met masts in 2027. Rio Escondido substation relay work is in October 2027, one weekend, no turbine access impact. The Sand Hollow repower was approved by her investment committee on 19 May: the existing machines come down from 1 April 2029, about twelve a month in turbine-number order, last one out by the end of August. The scrap buyer takes hubs complete, cabinets included.

- Llano Viejo lease extension is signed through 2041.

##### Supply

- Mary: Kestrel will not move the last order date. She has asked twice. The allocation in their letter is for all of Barton Ridge, but no other customer runs this pack.

- Mary: last-time-buy order needs a quantity from Cross Timbers and Barton Ridge together by the last week of July. It cannot be cancelled or returned.

- Kestrel can split the shipments to suit.

##### Actions

- Zachary: support-side review of the three alternatives, to Yolanda. Yolanda to write to him with what she needs.

- Marcus: send Zachary the crew and charger board information.

- Patricia: finance comparison for 9 July.

- Vernon: confirm machine shop has shelf space in August.

## Datasheets\_PitchBackupPacks.pdf

[Open the file](inputs/Datasheets_PitchBackupPacks.pdf) · PDF, 8 KB

```
--- page 1 of 4 ---
ECP-2026-0417 supplier data set
Page 1
Kestrel Standby Power
KSP-216-7: VRLA backup pack (present pack)
Parameter
Value
Configuration
18 monoblocs, 12 V 7.2 Ah, AGM
Nominal voltage
216 V
Float voltage
245 V at 25 °C
Design life, to 80% capacity
8 years at 20 °C
Operating temperature
-20 to +55 °C
Storage
18 months maximum, refresh charge every 90 days
Mass
47 kg
Transport
Non-spillable, vibration and pressure tested
Notes
1. Discontinued. See PDN-26-014.
2. Datasheet rev 9, March 2021.

--- page 2 of 4 ---
ECP-2026-0417 supplier data set
Page 2
Altamont Reserve Power
TP216-9: pure-lead VRLA pack (Alternative A)
Parameter
Value
Configuration
18 monoblocs in series, 12 V 9 Ah, thin-plate pure lead, AGM
Nominal voltage
216 V
Float voltage
245 to 247 V at 25 °C
Design life, to 80% capacity
10 years at 20 °C, float service
Random failure rate
0.2% per year per monobloc, float service, 25 °C
Operating temperature
-40 to +60 °C
Storage
24 months maximum at 25 °C, refresh charge every 6 months
Mass
52 kg
Lead time
10 weeks
Transport
Non-spillable, vibration and pressure tested
Notes
1. One open or shorted monobloc disables the pack.
2. Do not mix with other battery models in the same system.
3. Datasheet TP216-9 issue 3, January 2026.

--- page 3 of 4 ---
ECP-2026-0417 supplier data set
Page 3
Nordhaven Capacitor
NX-243: ultracapacitor pack (Alternative B)
Parameter
Value
Configuration
6 modules NX-40.5 in series, each 15 cells of 1,200 F, 2.7 V, acetonitrile
electrolyte
Rated voltage (maximum)
243 V
Recommended working voltage
225 V
Stored energy at rated voltage
109 Wh per pack, 1.2 Wh per cell
Projected life
12 years at 25 °C and working voltage
End-of-life point
20% loss of capacitance or 100% rise in ESR
Module MTBF
3,200,000 hours at 40 °C and working voltage
Operating temperature
-40 to +65 °C
Charging
Constant current, 10 A maximum, then constant voltage. An empty pack
looks like a short circuit to the charger.
Mass
34 kg
Lead time
16 weeks for spares, any quantity
Storage
Store discharged with shorting link fitted. No refresh charge needed.
Notes
1. Pack MTBF is not published. Any failed module takes the pack out of service. Modules are not field-replaceable.
2. Never exceed rated voltage. Overvoltage shortens life and can open the cell vent.
3. Condition is checked by constant-current discharge, measuring capacitance and ESR. Battery conductance
testers and amp-hour capacity testers do not give a valid reading.
4. A disconnected pack can hold dangerous voltage for days. Discharge it through resistor set NX-DR1 and fit the
shorting link before handling. NX-DR1 and the NX-T5 tester are ordered separately, lead time 22 weeks.
5. Transport documents are available from Nordhaven on request.
6. Datasheet NX-243 rev D, February 2026.

--- page 4 of 4 ---
ECP-2026-0417 supplier data set
Page 4
Corvane Energy
LF205-10: lithium iron phosphate pack (Alternative C)
Parameter
Value
Configuration
64 cells in series, LiFePO4, 10 Ah, internal battery management system
(BMS)
Nominal voltage
205 V
Stored energy
2.05 kWh per pack
Projected calendar life
10 years at 25 °C, to 80% capacity
Pack MTBF
600,000 hours at 40 °C
Operating temperature, discharge
-20 to +60 °C
Operating temperature, charge
0 to +55 °C. The BMS blocks charging outside this range.
Charger interface
CAN bus to BMS is required. The pack will not close its contactor without it.
Mass
26 kg
Lead time
20 weeks for spares
Storage
30 to 50% charge, check every 6 months
Transport testing
UN 38.3 test summary available
Notes
1. No internal heater. Heater option LF205-10H is in development, no release date.
2. The BMS logs are read over CAN with the Corvane service tool.
3. Datasheet LF205-10 rev 2, March 2026.
```

## ECP-2026-0417\_RevB.docx

[Open the file](inputs/ECP-2026-0417_RevB.docx) · Word document, 40 KB

#### ECP-2026-0417 Rev B: Pitch backup energy pack replacement

| **Item**               | **Entry**                                                                                             |
|------------------------|-------------------------------------------------------------------------------------------------------|
| **Originator**         | Josiah Burke, Pitch and Hub Systems Engineering                                                       |
| **Product**            | BR 2.3-108 turbine, axis cabinet 4420-1100-02, backup pack 4420-1170-03                               |
| **Customer and fleet** | Cross Timbers Renewable Partners, five sites, 412 turbines, 1,236 packs                               |
| **Class**              | Class 1 (customer approval required)                                                                  |
| **Decision**           | Joint change board, Thursday 9 July 2026. Chair: Evelyn Herrera                                       |
| **Revision history**   | A: 11 May 2026, first issue. B: 3 June 2026, rollout dates and Section 6 added; supplier data updated |

##### 1. Reason for change

Each blade has its own axis cabinet with one backup pack. On loss of grid the pack drives the blade to feather. The pack is a safety item: a turbine with a failed pack on any axis stays shut down until it is replaced.

Kestrel Standby Power is closing the line that makes the present VRLA pack (notice PDN-26-014). Separately, confirmed pack failures over the last three years run at 0.12 per turbine-year across the fleet, against the 0.06 that the amended service agreement will require.

##### 2. Alternatives considered

All three fit the existing cabinet, mounting rails and P1 power connector. Supplier datasheets are attached separately.

|                                         | **Alt A**                                          | **Alt B**                           | **Alt C**                                  |
|-----------------------------------------|----------------------------------------------------|-------------------------------------|--------------------------------------------|
| **Technology**                          | Pure-lead VRLA, 18 monoblocs in series             | Ultracapacitor, 6 modules in series | Lithium iron phosphate, 64 cells in series |
| **Supplier, model**                     | Altamont Reserve Power TP216-9                     | Nordhaven Capacitor NX-243          | Corvane Energy LF205-10                    |
| **Mass per pack**                       | 52 kg (present pack 47 kg)                         | 34 kg                               | 26 kg                                      |
| **Emergency feathers per charge**       | More than 10                                       | 3                                   | More than 30                               |
| **Design life**                         | 10 years                                           | 12 years                            | 10 years                                   |
| **Failures per turbine-year (3 packs)** | 0.006                                              | 0.008                               | 0.044                                      |
| **Charge setting**                      | 246 V float, set on the board trim                 | 225 V, set by pitch firmware 6.0    | BMS-controlled over CAN, firmware 6.1      |
| **How fitted**                          | At the normal 48-month change, by site technicians | Retrofit programme                  | Retrofit programme                         |
| **First production units**              | February 2027                                      | April 2027                          | April 2027                                 |

Barton Ridge will fund type-certificate amendment for one alternative only. The other two will be closed when the board decides.

##### 3. Engineering assessment

- Alternative A is the smallest change. It keeps a wear-out battery in the hub and the replacement visits that go with it.

- Alternative B removes the battery. The fleet mean cabinet temperature is 24.9 °C and the datasheet life is stated at 25 °C, so the full 12 years is expected. Packs fitted in 2027 will outlast the service agreement (31 December 2036) and no scheduled replacement is planned.

- Alternative C has the most stored energy and the lowest mass. The operating range of -20 to +60 °C covers all five sites. The failure rate is higher than A or B but inside the 0.06 limit.

**Engineering preference: Alternative B, all five sites.**

##### 4. Effect on configuration and support (Alternative B)

| **Area**                       | **Effect stated by Engineering**                                                                                                           |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| **Form, fit, function**        | Unaffected. Same envelope, rails and P1/J1 connector, so the new pack plugs straight in.                                                   |
| **Part number**                | 4420-1170-03 retained. Pack rolls from Rev C to Rev D. Axis cabinet stays 4420-1100-02.                                                    |
| **Existing stock**             | Rev C packs to be used to exhaustion. Rev C and Rev D may share a bin.                                                                     |
| **Applicability**              | All 412 turbines. Pitch firmware 6.0 required, loaded at the same visit. No other hardware change.                                         |
| **Spares**                     | One pack per site, five in total. Expected failures are 0.008 x 412 = 3.3 per year for the fleet, so one per site covers more than a year. |
| **Test and support equipment** | No change. Sites keep the BT-40 battery tester.                                                                                            |
| **Transport and storage**      | Not a battery, so no dangerous-goods requirements apply. Ship and store as general electrical parts.                                       |
| **Manuals and training**       | Service manual SM-4420 to be revised to Rev H. Two-hour e-learning for site technicians.                                                   |
| **Disposal**                   | Removed Rev C packs to lead recycler, as today.                                                                                            |

##### 5. Milestones (Alternative B)

| **Milestone**                                              | **Date**          |
|------------------------------------------------------------|-------------------|
| **Change board approval**                                  | 9 July 2026       |
| **Nordhaven production order**                             | 3 August 2026     |
| **First article inspection**                               | 22 January 2027   |
| **Type-certificate amendment issued**                      | 19 March 2027     |
| **Turbine sets delivered, 40 per month (3 packs per set)** | From 1 April 2027 |
| **First turbine retrofitted, Double Mountain**             | 5 April 2027      |
| **SM-4420 Rev H released**                                 | 30 August 2027    |
| **Site technician training complete**                      | 30 September 2027 |
| **Last turbine retrofitted**                               | 28 January 2028   |

##### 6. Rollout (Alternatives B and C)

Two crews, one turbine per crew per working day, 43 turbines a month. Sites in the order below, starting with the largest site and the shortest drive from the Sweetwater regional store.

| **Order** | **Site**        | **Turbines** | **Planned start** |
|-----------|-----------------|--------------|-------------------|
| **1**     | Double Mountain | 118          | 5 April 2027      |
| **2**     | Caprock Mesa    | 96           | 28 June 2027      |
| **3**     | Llano Viejo     | 64           | 3 September 2027  |
| **4**     | Rio Escondido   | 74           | 19 October 2027   |
| **5**     | Sand Hollow     | 60           | 13 December 2027  |

##### 7. Last-time buy of the present pack

Average use over the last 12 months was 10.5 packs per month. From 1 August 2026 to the last retrofit is 18 months, so 189 packs are needed. Proposed order: 192 packs (8 lots of 24).

##### 8. Review status

| **Function**                        | **Name**        | **Status**                          |
|-------------------------------------|-----------------|-------------------------------------|
| **Engineering**                     | Josiah Burke    | Submitted 3 June 2026               |
| **Purchasing**                      | Mary Flores     | Supplier data confirmed 2 June 2026 |
| **Field service planning**          | Marcus Valdez   | Comments sent separately            |
| **Product support logistics**       | Zachary Schultz | Open                                |
| **Customer engineering and supply** | Yolanda Carter  | Open                                |

## Email\_MValdez\_CrewsAndBoards\_2026-06-05.eml

[Open the file](inputs/Email_MValdez_CrewsAndBoards_2026-06-05.eml) · email, 2 KB

```
From: Marcus Valdez <marcus.valdez@bartonridgewind.com>
To: Zachary Schultz <zachary.schultz@bartonridgewind.com>
Cc: Josiah Burke <josiah.burke@bartonridgewind.com>
Date: Fri, 05 Jun 2026 16:42:00 -0500
Subject: Crew and board info for the pitch backup review

Zachary,

As promised on the call you missed. Crew capacity workbook is attached to the change folder. Those day counts are what we really get, averaged over five years, so half the time it is a bit worse.

Charger boards, since someone will ask. If you order 4420-1215 today you get Rev F. Purchasing quoted 50 weeks from order to the first batch, then about 60 boards a month. We have none in stock. We only buy them when a board dies, so nobody has an order in. Swapping the three boards in a turbine adds half a crew-day. I have put that in the workbook too.

Two other things:

- The crews cannot be in two places. One commissioning engineer, one hoist set, so they go site by site. They can leave a site partly done and come back, but they lose the advantage of knowing the place.
- For testers, each site has one BT-40 and they are all in calibration through spring 2027. I looked up what it measures: amp-hours and conductance, nothing else.

Double Mountain asked whether they can borrow packs from Caprock Mesa in the autumn. I told them to talk to you.

Marcus

Marcus Valdez
Field Service Planning, Barton Ridge Wind Systems, Austin
```

## FieldService\_CrewCapacity.xlsx

[Open the file](inputs/FieldService_CrewCapacity.xlsx) · Excel workbook, 7 KB

**Sheet: Climbable days**

| Hub-entry days available per retrofit crew, by month |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weekday shifts with hub entry permitted (wind, lightning, ice), five-year average. Already net of holidays and of the annual PM programme. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crew-days per crew. Rev. 2 Jun 2026, field service planning |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
| Double Mountain | 11 | 11 | 8 | 8 | 10 | 15 | 18 | 18 | 17 | 15 | 14 | 12 | 157 |
| Rio Escondido | 12 | 12 | 9 | 8 | 11 | 16 | 18 | 17 | 14 | 15 | 14 | 13 | 159 |
| Caprock Mesa | 7 | 7 | 6 | 7 | 9 | 14 | 17 | 18 | 16 | 14 | 11 | 8 | 134 |
| Llano Viejo | 8 | 9 | 6 | 7 | 10 | 15 | 15 | 16 | 15 | 13 | 10 | 8 | 132 |
| Sand Hollow | 11 | 11 | 7 | 7 | 10 | 15 | 17 | 16 | 15 | 14 | 12 | 11 | 146 |

**Sheet: Crews and tasks**

| Retrofit crews and task standards |   |   |
|---|---|---|
| Item | Value | Note |
| Hub-qualified retrofit crews | 2 | 3 people each. No further crews before 2029: hub-entry and rescue tickets take about a year and the PM programme has first call on new people. |
| Deployment | One site at a time | The two crews share one commissioning engineer and one hoist set. They can move mid-month; the move fits in weekend time. |
| Change pack on all 3 axes, one turbine (Alt B or C) | 1.0 crew-day | Includes lockout, cabinet wiring, firmware load, functional feather test. |
| Replace 3 charger boards, same visit | +0.5 crew-day | Only where the board has to be changed. |
| Like-for-like pack change (4420-1170-03 or Alt A) | Done by site PM techs | Not retrofit crew time. |
| Splitting a turbine | Allowed across two days | Turbine stays locked out overnight. |

## Kestrel\_PDN-26-014.pdf

[Open the file](inputs/Kestrel_PDN-26-014.pdf) · PDF, 3 KB

```
PDN-26-014  |  KSP-216-7
Page 1
Kestrel Standby Power
Product discontinuation notice PDN-26-014
28 May 2026
Barton Ridge Wind Systems, Purchasing, Austin, Texas
Attention: Mary Flores
Dear Ms. Flores,
Kestrel is closing the assembly line for pack KSP-216-7 (your part number 4420-1170-03 Rev C). The twelve-volt
monobloc used in this pack has also been discontinued, and we will not be offering a successor.
Term
Detail
Last order date
31 July 2026. Orders are firm, non-cancellable and non-returnable.
Order quantity
Multiples of 24 packs
Allocation to Barton Ridge
Up to 480 packs. Other customers have taken the rest of the final run.
Shipments
September to December 2026, split as you request. Last shipment 11 December 2026.
Final production
Packs are built to order in each shipment month, September to November 2026. The last
packs will be built in November 2026.
Open orders
PO 4500718826 (48 packs, July 2026) ships as planned and is not part of the allocation.
Storage life
18 months from month of manufacture, with refresh charging. Kestrel does not support
installation of older packs.
Warranty
12 months from shipment
After 11 December 2026 we will have no monoblocs, cases or test fixtures for this model and cannot repair or
rebuild returned packs.
We are sorry for the inconvenience and thank you for many years of business.
Customer programs, Kestrel Standby Power
```

## PitchBackup\_AsMaintained\_2026-05-31.xlsx

[Open the file](inputs/PitchBackup_AsMaintained_2026-05-31.xlsx) · Excel workbook, 57 KB

**Sheet: Turbines**

| Pitch backup – as-maintained configuration, BR 2.3-108 fleet |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Owner: Cross Timbers Renewable Partners   \|   Extract from CMMS 31-May-2026   \|   412 turbines |   |   |   |   |   |   |   |   |
| One row per turbine. Charger board revision is the same in all three axis cabinets of a turbine. |   |   |   |   |   |   |   |   |
| Turbine | Site | Commissioned | Model | Axis cabinet P/N (x3) | Charger board (x3) | Pitch controller firmware | Last annual PM | Remarks |
| DM-001 | Double Mountain | 2014-07-25 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2026-01-23 |   |
| DM-002 | Double Mountain | 2014-08-16 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-07-07 |   |
| DM-003 | Double Mountain | 2014-08-19 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-01-30 |   |
| DM-004 | Double Mountain | 2014-08-12 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-10-27 |   |
| DM-005 | Double Mountain | 2014-08-18 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-03-23 |   |
| DM-006 | Double Mountain | 2014-08-10 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2025-11-26 |   |
| DM-007 | Double Mountain | 2014-08-21 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-02-04 |   |
| DM-008 | Double Mountain | 2014-08-18 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-05-06 |   |
| DM-009 | Double Mountain | 2014-08-22 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2025-09-08 |   |
| DM-010 | Double Mountain | 2014-08-26 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-04-06 |   |
| DM-011 | Double Mountain | 2014-09-03 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-04-27 |   |
| DM-012 | Double Mountain | 2014-08-21 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-11-20 |   |
| DM-013 | Double Mountain | 2014-08-27 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2026-05-15 |   |
| DM-014 | Double Mountain | 2014-09-14 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-08-05 |   |
| DM-015 | Double Mountain | 2014-09-10 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2025-08-07 |   |
| DM-016 | Double Mountain | 2014-09-03 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-01-15 |   |
| DM-017 | Double Mountain | 2014-09-11 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-07-02 |   |
| DM-018 | Double Mountain | 2014-09-04 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2025-10-31 |   |
| DM-019 | Double Mountain | 2014-09-10 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-01-23 |   |
| DM-020 | Double Mountain | 2014-09-19 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-01-27 |   |
| DM-021 | Double Mountain | 2014-09-18 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-12-11 |   |
| DM-022 | Double Mountain | 2014-09-19 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2026-03-30 |   |
| DM-023 | Double Mountain | 2014-09-17 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2026-04-10 |   |
| DM-024 | Double Mountain | 2014-09-23 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-05-14 |   |
| DM-025 | Double Mountain | 2014-09-26 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2025-11-03 |   |
| DM-026 | Double Mountain | 2014-09-30 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2026-02-04 |   |
| DM-027 | Double Mountain | 2014-10-04 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-06-20 |   |
| DM-028 | Double Mountain | 2014-10-13 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-10-22 |   |
| DM-029 | Double Mountain | 2014-10-10 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2025-09-12 |   |
| DM-030 | Double Mountain | 2014-10-19 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2026-05-15 |   |
| DM-031 | Double Mountain | 2014-10-17 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-05-21 |   |
| DM-032 | Double Mountain | 2014-10-16 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-10-03 |   |
| DM-033 | Double Mountain | 2014-10-16 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev D | 5.0.4 | 2025-11-19 |   |
| DM-034 | Double Mountain | 2014-10-25 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2025-11-21 |   |
| DM-035 | Double Mountain | 2014-10-14 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-11-06 |   |
| DM-036 | Double Mountain | 2014-10-31 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev D | 5.0.4 | 2026-02-24 |   |
| DM-037 | Double Mountain | 2014-11-02 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-10-10 |   |
| DM-038 | Double Mountain | 2014-11-03 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-07-10 | PLC battery replaced |
| DM-039 | Double Mountain | 2014-10-28 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-07-07 |   |
| DM-040 | Double Mountain | 2014-11-02 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-09-24 |   |
| DM-041 | Double Mountain | 2014-11-03 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-12-11 |   |
| DM-042 | Double Mountain | 2014-11-22 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-11-26 |   |
| DM-043 | Double Mountain | 2014-11-22 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-10-15 |   |
| DM-044 | Double Mountain | 2014-11-12 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-08-14 |   |
| DM-045 | Double Mountain | 2014-11-21 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-12-09 |   |
| DM-046 | Double Mountain | 2014-11-20 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2025-10-23 |   |
| DM-047 | Double Mountain | 2014-11-25 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-03-26 |   |
| DM-048 | Double Mountain | 2014-11-22 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-02-09 |   |
| DM-049 | Double Mountain | 2014-12-06 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2026-03-03 |   |
| DM-050 | Double Mountain | 2014-11-30 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-12-16 |   |
| DM-051 | Double Mountain | 2014-12-08 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev D | 5.0.4 | 2026-04-21 |   |
| DM-052 | Double Mountain | 2014-12-02 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev D | 5.0.4 | 2025-09-26 |   |
| DM-053 | Double Mountain | 2014-11-29 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-11-28 |   |
| DM-054 | Double Mountain | 2014-12-04 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2025-06-27 |   |
| DM-055 | Double Mountain | 2014-12-09 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev E | 5.2.1 | 2025-07-11 |   |
| DM-056 | Double Mountain | 2014-12-07 | BR 2.3-108 | 4420-1100-02 | 4420-1215 Rev F | 5.2.3 | 2026-02-04 |   |

… (356 more rows in the original file)

**Sheet: Packs installed**

| Backup packs installed, by axis |   |   |   |   |
|---|---|---|---|---|
| Pack P/N 4420-1170-03 Rev C. 1,236 positions. Install date is the date the 48-month clock started. |   |   |   |   |
| Turbine | Site | Axis | Pack serial | Installed |
| DM-001 | Double Mountain | A | K7-2318722 | 2023-01-02 |
| DM-001 | Double Mountain | B | K7-2521803 | 2025-08-29 |
| DM-001 | Double Mountain | C | K7-2218140 | 2022-07-12 |
| DM-002 | Double Mountain | A | K7-2521413 | 2025-01-01 |
| DM-002 | Double Mountain | B | K7-2521821 | 2025-09-10 |
| DM-002 | Double Mountain | C | K7-2521683 | 2025-05-02 |
| DM-003 | Double Mountain | A | K7-2521858 | 2025-10-10 |
| DM-003 | Double Mountain | B | K7-2218154 | 2022-07-22 |
| DM-003 | Double Mountain | C | K7-2521606 | 2025-03-12 |
| DM-004 | Double Mountain | A | K7-2420481 | 2024-05-15 |
| DM-004 | Double Mountain | B | K7-2218203 | 2022-08-18 |
| DM-004 | Double Mountain | C | K7-2218201 | 2022-08-17 |
| DM-005 | Double Mountain | A | K7-2521784 | 2025-08-14 |
| DM-005 | Double Mountain | B | K7-2622021 | 2026-03-06 |
| DM-005 | Double Mountain | C | K7-2218157 | 2022-08-02 |
| DM-006 | Double Mountain | A | K7-2218175 | 2022-08-10 |
| DM-006 | Double Mountain | B | K7-2521908 | 2025-11-21 |
| DM-006 | Double Mountain | C | K7-2319316 | 2023-07-25 |
| DM-007 | Double Mountain | A | K7-2218179 | 2022-08-12 |
| DM-007 | Double Mountain | B | K7-2218191 | 2022-08-16 |
| DM-007 | Double Mountain | C | K7-2319494 | 2023-09-15 |
| DM-008 | Double Mountain | A | K7-2218171 | 2022-08-09 |
| DM-008 | Double Mountain | B | K7-2218232 | 2022-08-24 |
| DM-008 | Double Mountain | C | K7-2218193 | 2022-08-16 |
| DM-009 | Double Mountain | A | K7-2218172 | 2022-08-09 |
| DM-009 | Double Mountain | B | K7-2218209 | 2022-08-19 |
| DM-009 | Double Mountain | C | K7-2218181 | 2022-08-12 |
| DM-010 | Double Mountain | A | K7-2218165 | 2022-08-05 |
| DM-010 | Double Mountain | B | K7-2521809 | 2025-09-01 |
| DM-010 | Double Mountain | C | K7-2521836 | 2025-09-16 |
| DM-011 | Double Mountain | A | K7-2521421 | 2025-01-03 |
| DM-011 | Double Mountain | B | K7-2218212 | 2022-08-19 |
| DM-011 | Double Mountain | C | K7-2218247 | 2022-08-29 |
| DM-012 | Double Mountain | A | K7-2218185 | 2022-08-12 |
| DM-012 | Double Mountain | B | K7-2521742 | 2025-07-07 |
| DM-012 | Double Mountain | C | K7-2218205 | 2022-08-18 |
| DM-013 | Double Mountain | A | K7-2521800 | 2025-08-28 |
| DM-013 | Double Mountain | B | K7-2521818 | 2025-09-09 |
| DM-013 | Double Mountain | C | K7-2218242 | 2022-08-26 |
| DM-014 | Double Mountain | A | K7-2622012 | 2026-03-02 |
| DM-014 | Double Mountain | B | K7-2218221 | 2022-08-22 |
| DM-014 | Double Mountain | C | K7-2218266 | 2022-09-05 |
| DM-015 | Double Mountain | A | K7-2218237 | 2022-08-24 |
| DM-015 | Double Mountain | B | K7-2521693 | 2025-05-07 |
| DM-015 | Double Mountain | C | K7-2218226 | 2022-08-23 |
| DM-016 | Double Mountain | A | K7-2622003 | 2026-02-18 |
| DM-016 | Double Mountain | B | K7-2218289 | 2022-09-13 |
| DM-016 | Double Mountain | C | K7-2420769 | 2024-07-19 |
| DM-017 | Double Mountain | A | K7-2421348 | 2024-12-06 |
| DM-017 | Double Mountain | B | K7-2218214 | 2022-08-19 |
| DM-017 | Double Mountain | C | K7-2318984 | 2023-03-07 |
| DM-018 | Double Mountain | A | K7-2521872 | 2025-10-24 |
| DM-018 | Double Mountain | B | K7-2319365 | 2023-08-11 |
| DM-018 | Double Mountain | C | K7-2218261 | 2022-09-01 |
| DM-019 | Double Mountain | A | K7-2521672 | 2025-04-18 |
| DM-019 | Double Mountain | B | K7-2521861 | 2025-10-20 |
| DM-019 | Double Mountain | C | K7-2521787 | 2025-08-18 |

… (1,179 more rows in the original file)

## SM-4420\_RevG\_Section7\_Extract.pdf

[Open the file](inputs/SM-4420_RevG_Section7_Extract.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SM-4420 Rev G  |  Section 7 extract
Page 1
Service Manual SM-4420 Rev G
Section 7: Backup energy pack (extract)
BR 2.3-108 pitch system. Issued 14 October 2024.
7.1 Description
Each axis cabinet (4420-1100-02) holds one backup pack (4420-1170-03) and one charger board (4420-1215). The
pack is 18 twelve-volt VRLA monoblocs in series, 108 cells, 216 V nominal. It connects to the board through the
two-pole P1 connector. The connector is common to all pitch power circuits and is not coded.
7.2 Charging
The pack is float charged at 245 V (2.27 V per cell). A pack held below 238 V will sulfate and lose capacity.
Charger board
Output
Control
4420-1215 Rev D
238 to 250 V, hand trim
Constant voltage only. No current limit. Trips on undervoltage if
the pack is below 150 V at switch-on. Firmware cannot change the
output.
4420-1215 Rev E
150 to 250 V, set by
firmware
Constant current then constant voltage. Current limit 1 to 10 A.
Starts into a fully discharged pack.
4420-1215 Rev F
150 to 250 V, set by
firmware
As Rev E, plus CAN port for an external battery management
system.
All revisions mount and connect the same way. Rev F is the only revision now in production.
7.3 Replacement interval
7.3.1 Replace each pack no later than 48 months after it was installed. Do not extend. The clock belongs to the
pack, not to the axis position.
7.3.2 At the annual PM, check each pack with the BT-40 tester. Replace it if measured capacity is below 70 percent.
The pack maker’s rated end of life is 80 percent.
7.3.3 All three axes of a turbine must carry packs of the same part number. Never run mixed part numbers in one
turbine.
7.4 Storage
7.4.1 Give stored packs a refresh charge every 90 days.
7.4.2 Do not install a pack more than 18 months after its month of manufacture. Scrap it through the lead recycler.
The limit applies to packs that have not been in service.
7.5 Reuse of removed packs
7.5.1 A pack taken out in working order may go back into service at any site if it tests at 85 percent capacity or better
on the bench and has at least 6 months left on its 48-month clock. Keep it on the 90-day refresh charge while it is in
store.
7.5.2 The 48-month clock keeps running from the original installation date.
7.6 Reason codes for pack removals
Code
Meaning
SCHED-48
Scheduled change, 48-month limit
CAP-FAIL
Failed the annual capacity check
FLT-CONF
Removed for a fault, failure confirmed on the bench
FLT-NFF
Removed for a fault, no fault found, same pack put back

--- page 2 of 2 ---
SM-4420 Rev G  |  Section 7 extract
Page 2
Code
Meaning
LTG-DMG
Lightning damage
7.7 Safety
Lock out the turbine and the axis cabinet before opening P1. The pack is live at all times and holds up to 250 V DC.
Two people are needed to lift the pack.
```

## ServiceAgreement\_SA-1180\_AnnexD.pdf

[Open the file](inputs/ServiceAgreement_SA-1180_AnnexD.pdf) · PDF, 3 KB

```
SA-1180 Amendment 4, Annex D
Page 1
Service Agreement SA-1180, Amendment 4
Annex D: Pitch backup support requirements
Between Cross Timbers Renewable Partners (Owner) and Barton Ridge Wind Systems (Service Provider).
Amendment 4 effective 1 March 2026.
D.1 Scope and term
D.1.1 This Annex covers the backup energy packs and their chargers in all BR 2.3-108 turbines at Double Mountain,
Rio Escondido, Caprock Mesa, Llano Viejo and Sand Hollow.
D.1.2 The Agreement runs to 31 December 2036.
D.2 Performance standard
D.2.1 From 1 January 2029, confirmed pack failures at each Site shall not exceed 0.06 per turbine per year,
averaged over the calendar year. Removals with no fault found do not count.
D.2.2 From 1 January 2029, the packs in service at each Site shall be of a design whose life to the manufacturer’s
stated end-of-life point, in the conditions at that Site, is at least 60 months.
D.2.3 D.2.1 and D.2.2 do not apply to a turbine during the last 12 months before it is permanently taken out of
service.
D.3 Spares and restoration
D.3.1 The Service Provider shall return a turbine stopped by a pack fault to service within 48 hours.
D.3.2 Each Site shall hold its own pack spares. The quantity held shall give at least a 95 percent probability that the
Site does not run out during one replenishment lead time, with every failed pack reordered as it is used. Stock at
another Site or at a regional store may not be counted.
D.4 Planned outages
D.4.1 No elective turbine outage is permitted from 1 March to 31 May in any year. Work to restore a failed turbine,
the annual PM and the 48-month pack change are not elective.
D.4.2 Retrofits and upgrades are elective work.
D.5 Buildings and stores
D.5.1 Lithium-ion batteries held in any O&M building shall not exceed 10 kWh in total, counting new, returned and
quarantined units. This limit is set by the Owner’s property insurer.
D.5.2 Lead-acid batteries may be stored in the battery room up to its posted limit of 60 packs.
D.6 Removed material
D.6.1 Title to removed packs passes to the Service Provider, who is responsible for reuse, recycling or disposal and
for the records.
D.7 Changes
D.7.1 A Class 1 change to equipment under this Annex needs approval of the joint change board.
```

## Storeroom\_PitchPacks\_2026-05-29.xlsx

[Open the file](inputs/Storeroom_PitchPacks_2026-05-29.xlsx) · Excel workbook, 9 KB

**Sheet: On hand**

| Pitch backup packs in stores – P/N 4420-1170-03 |   |   |   |   |   |
|---|---|---|---|---|---|
| Physical count 29-May-2026. Status: A = available, Q = quarantine (failed, awaiting core return). |   |   |   |   |   |
| Location | Pack serial | Manufactured | Last refresh charge | Status | Remarks |
| Caprock Mesa | K7-2491003 | 2024-07-12 | 2026-04-06 | A |   |
| Caprock Mesa | K7-2591014 | 2025-10-25 | 2026-04-01 | A |   |
| Caprock Mesa | K7-2491028 | 2024-07-13 | 2026-04-05 | A |   |
| Caprock Mesa | K7-2691045 | 2026-03-12 | 2026-03-29 | A |   |
| Caprock Mesa | K7-2491052 | 2024-07-01 | 2026-05-03 | A |   |
| Caprock Mesa | K7-2591073 | 2025-08-13 | 2026-05-01 | A |   |
| Caprock Mesa | K7-2591085 | 2025-12-28 | 2026-05-11 | A |   |
| Caprock Mesa | K7-2691096 | 2026-03-05 | 2026-03-27 | A |   |
| Caprock Mesa | K7-2591108 | 2025-12-04 | 2026-04-04 | A |   |
| Caprock Mesa | K7-2691123 | 2026-02-05 | 2026-04-14 | A |   |
| Caprock Mesa | K7-2691134 | 2026-01-08 | 2026-05-16 | A |   |
| Caprock Mesa | K7-2491147 | 2024-05-29 | 2026-04-21 | A |   |
| Caprock Mesa | K7-2591158 | 2025-01-28 |   | Q |   |
| Caprock Mesa | K7-2591173 | 2025-12-13 | 2026-03-26 | A |   |
| Caprock Mesa | K7-2491188 | 2024-10-03 | 2026-04-19 | A |   |
| Caprock Mesa | K7-2591195 | 2025-08-04 | 2026-03-31 | A |   |
| Double Mountain | K7-2591208 | 2025-08-21 | 2026-04-14 | A |   |
| Double Mountain | K7-2691227 | 2026-03-23 | 2026-05-19 | A |   |
| Double Mountain | K7-2491237 | 2024-05-27 | 2026-04-11 | A |   |
| Double Mountain | K7-2691254 | 2026-01-30 | 2026-04-30 | A |   |
| Double Mountain | K7-2591260 | 2025-08-24 | 2026-03-21 | A |   |
| Double Mountain | K7-2591281 | 2025-08-03 | 2026-04-27 | A |   |
| Double Mountain | K7-2691287 | 2026-02-23 | 2026-03-21 | A |   |
| Double Mountain | K7-2591302 | 2025-10-04 | 2026-03-15 | A |   |
| Double Mountain | K7-2691320 | 2026-04-13 | 2026-04-16 | A |   |
| Double Mountain | K7-2491325 | 2024-05-22 | 2026-05-16 | A |   |
| Double Mountain | K7-2591343 | 2025-10-20 | 2026-04-29 | A |   |
| Double Mountain | K7-2591357 | 2025-12-04 | 2026-03-06 | A |   |
| Double Mountain | K7-2491367 | 2024-08-28 |   | Q |   |
| Double Mountain | K7-2691377 | 2026-01-25 | 2026-04-03 | A |   |
| Double Mountain | K7-2491394 | 2024-12-04 |   | Q |   |
| Double Mountain | K7-2491406 | 2024-03-20 |   | Q |   |
| Double Mountain | K7-2591423 | 2025-12-24 | 2026-04-08 | A |   |
| Double Mountain | K7-2591435 | 2025-12-01 | 2026-03-19 | A |   |
| Double Mountain | K7-2491445 | 2024-09-11 |   | Q |   |
| Double Mountain | K7-2691455 | 2026-01-20 | 2026-03-13 | A |   |
| Double Mountain | K7-2591473 | 2025-12-23 | 2026-03-22 | A |   |
| Double Mountain | K7-2491483 | 2024-10-10 | 2026-04-04 | A |   |
| Double Mountain | K7-2491500 | 2024-11-01 | 2026-04-15 | A |   |
| Double Mountain | K7-2591514 | 2025-11-26 | 2026-04-12 | A |   |
| Double Mountain | K7-2491523 | 2024-07-28 | 2026-05-03 | A |   |
| Double Mountain | K7-2691541 | 2026-02-25 | 2026-04-27 | A |   |
| Double Mountain | K7-2591550 | 2025-10-20 | 2026-03-06 | A |   |
| Double Mountain | K7-2491563 | 2024-10-08 | 2026-05-07 | A |   |
| Double Mountain | K7-2691578 | 2026-04-01 | 2026-04-03 | A |   |
| Double Mountain | K7-2691592 | 2026-03-02 | 2026-05-03 | A |   |
| Double Mountain | K7-2491606 | 2024-07-24 | 2026-05-17 | A |   |
| Llano Viejo | K7-2691619 | 2026-04-04 | 2026-05-08 | A |   |
| Llano Viejo | K7-2591625 | 2025-12-18 | 2026-04-16 | A |   |
| Llano Viejo | K7-2591640 | 2025-11-15 | 2026-04-04 | A |   |
| Llano Viejo | K7-2491658 | 2024-10-04 | 2026-05-12 | A |   |
| Llano Viejo | K7-2491665 | 2024-10-28 | 2026-05-03 | A |   |
| Llano Viejo | K7-2591676 | 2025-11-17 | 2026-04-02 | A |   |
| Llano Viejo | K7-2591694 | 2025-08-03 | 2026-04-19 | A |   |
| Llano Viejo | K7-2591708 | 2025-10-24 | 2026-05-02 | A |   |
| Llano Viejo | K7-2591721 | 2025-11-02 | 2026-04-05 | A |   |
| Llano Viejo | K7-2591735 | 2025-12-14 | 2026-03-30 | A |   |

… (37 more rows in the original file)

**Sheet: Open orders**

| Open purchase orders, P/N 4420-1170-03 |   |   |   |   |   |
|---|---|---|---|---|---|
| PO | Supplier | Qty | Promised | Deliver to | Remarks |
| 4500718826 | Kestrel Standby Power | 48 | 2026-07-15 | Sweetwater regional store | Confirmed by supplier 1-Jun. Separate from any last-time buy. |

## WO\_PitchPackRemovals\_2021-01\_to\_2026-05.csv

[Open the file](inputs/WO_PitchPackRemovals_2021-01_to_2026-05.csv) · CSV table, 152 KB

| wo\_number | date\_removed | site | turbine | axis | pack\_serial | date\_installed | age\_months | reason\_code | bench\_capacity\_pct | disposition |
|---|---|---|---|---|---|---|---|---|---|---|
| WO-210401 | 2021-01-08 | Llano Viejo | LV-048 | C | K7-1713645 | 2017-01-15 | 47.8 | SCHED-48 | 86.9 | SCRAP-CORE |
| WO-210412 | 2021-01-08 | Llano Viejo | LV-049 | B | K7-1713652 | 2017-01-25 | 47.4 | SCHED-48 | 85.3 | SCRAP-CORE |
| WO-210414 | 2021-01-08 | Llano Viejo | LV-050 | A | K7-1713658 | 2017-01-25 | 47.4 | SCHED-48 | 84.3 | SCRAP-CORE |
| WO-210421 | 2021-01-13 | Double Mountain | DM-061 | B | K7-1814121 | 2018-08-17 | 28.9 | FLT-CONF | 22.7 | SCRAP-CORE |
| WO-210432 | 2021-01-13 | Sand Hollow | SH-028 | C | K7-1713887 | 2017-07-04 | 42.3 | FLT-CONF |   | SCRAP-CORE |
| WO-210440 | 2021-01-14 | Double Mountain | DM-042 | C | K7-1814514 | 2018-11-16 | 26.0 | FLT-CONF | 24.1 | SCRAP-CORE |
| WO-210444 | 2021-01-14 | Llano Viejo | LV-048 | B | K7-1713643 | 2017-01-15 | 48.0 | SCHED-48 | 86.2 | SCRAP-CORE |
| WO-210454 | 2021-01-14 | Llano Viejo | LV-049 | C | K7-1713656 | 2017-01-25 | 47.6 | SCHED-48 | 83.3 | SCRAP-CORE |
| WO-210458 | 2021-01-14 | Llano Viejo | LV-050 | C | K7-1713665 | 2017-01-25 | 47.6 | SCHED-48 | 85.0 | SCRAP-CORE |
| WO-210468 | 2021-01-15 | Llano Viejo | LV-049 | A | K7-1713649 | 2017-01-25 | 47.7 | SCHED-48 | 83.0 | SCRAP-CORE |
| WO-210472 | 2021-01-18 | Double Mountain | DM-002 | A | K7-1713676 | 2017-02-02 | 47.5 | SCHED-48 | 78.3 | SCRAP-CORE |
| WO-210481 | 2021-01-20 | Double Mountain | DM-011 | A | K7-1814128 | 2018-08-20 | 29.0 | FLT-CONF | 56.4 | SCRAP-CORE |
| WO-210486 | 2021-01-20 | Double Mountain | DM-043 | A | K7-1814550 | 2018-11-28 | 25.8 | CAP-FAIL | 61.0 | SCRAP-CORE |
| WO-210496 | 2021-01-21 | Caprock Mesa | CM-024 | B | K7-2016226 | 2020-03-13 | 10.3 | CAP-FAIL | 52.3 | SCRAP-CORE |
| WO-210500 | 2021-01-22 | Llano Viejo | LV-050 | B | K7-1713660 | 2017-01-25 | 47.9 | SCHED-48 | 80.9 | SCRAP-CORE |
| WO-210507 | 2021-01-22 | Llano Viejo | LV-052 | A | K7-1713679 | 2017-02-05 | 47.5 | SCHED-48 | 84.4 | SCRAP-CORE |
| WO-210512 | 2021-01-22 | Llano Viejo | LV-052 | B | K7-1713681 | 2017-02-05 | 47.5 | SCHED-48 | 88.2 | SCRAP-CORE |
| WO-210519 | 2021-01-25 | Llano Viejo | LV-053 | B | K7-1713691 | 2017-02-09 | 47.5 | SCHED-48 | 87.6 | SCRAP-CORE |
| WO-210531 | 2021-01-26 | Llano Viejo | LV-054 | B | K7-1713700 | 2017-02-10 | 47.5 | SCHED-48 | 82.5 | SCRAP-CORE |
| WO-210535 | 2021-01-27 | Llano Viejo | LV-051 | A | K7-1713666 | 2017-02-01 | 47.8 | SCHED-48 | 87.1 | SCRAP-CORE |
| WO-210541 | 2021-01-29 | Llano Viejo | LV-051 | B | K7-1713671 | 2017-02-01 | 47.9 | SCHED-48 | 85.1 | SCRAP-CORE |
| WO-210551 | 2021-01-29 | Llano Viejo | LV-053 | A | K7-1713689 | 2017-02-09 | 47.6 | SCHED-48 | 80.9 | SCRAP-CORE |
| WO-210557 | 2021-01-29 | Llano Viejo | LV-054 | C | K7-1713704 | 2017-02-10 | 47.6 | SCHED-48 | 83.5 | SCRAP-CORE |
| WO-210565 | 2021-02-02 | Llano Viejo | LV-056 | A | K7-1713715 | 2017-02-14 | 47.6 | SCHED-48 | 86.3 | SCRAP-CORE |
| WO-210573 | 2021-02-03 | Llano Viejo | LV-052 | C | K7-1713686 | 2017-02-05 | 47.9 | SCHED-48 | 85.7 | SCRAP-CORE |
| WO-210575 | 2021-02-03 | Llano Viejo | LV-055 | C | K7-1713711 | 2017-02-13 | 47.7 | SCHED-48 | 86.1 | SCRAP-CORE |
| WO-210582 | 2021-02-03 | Llano Viejo | LV-056 | C | K7-1713720 | 2017-02-14 | 47.6 | SCHED-48 | 82.5 | SCRAP-CORE |
| WO-210590 | 2021-02-04 | Rio Escondido | RE-055 | C | K7-2015923 | 2020-01-17 | 12.6 | FLT-NFF | 97.3 | RTS-SAME-AXIS |
| WO-210596 | 2021-02-05 | Llano Viejo | LV-054 | A | K7-1713698 | 2017-02-10 | 47.8 | SCHED-48 | 85.1 | SCRAP-CORE |
| WO-210608 | 2021-02-05 | Llano Viejo | LV-055 | A | K7-1713706 | 2017-02-13 | 47.7 | SCHED-48 | 86.8 | SCRAP-CORE |
| WO-210611 | 2021-02-05 | Llano Viejo | LV-057 | A | K7-1713735 | 2017-02-25 | 47.3 | SCHED-48 | 84.8 | SCRAP-CORE |
| WO-210619 | 2021-02-05 | Sand Hollow | SH-056 | C | K7-1713732 | 2017-02-19 | 47.5 | SCHED-48 | 74.9 | SCRAP-CORE |
| WO-210624 | 2021-02-09 | Double Mountain | DM-087 | B | K7-1814069 | 2018-07-24 | 30.6 | LTG-DMG |   | SCRAP-CORE |
| WO-210633 | 2021-02-09 | Llano Viejo | LV-053 | C | K7-1713693 | 2017-02-09 | 48.0 | SCHED-48 | 82.0 | SCRAP-CORE |
| WO-210641 | 2021-02-09 | Llano Viejo | LV-056 | B | K7-1713719 | 2017-02-14 | 47.8 | SCHED-48 | 81.9 | SCRAP-CORE |
| WO-210645 | 2021-02-09 | Rio Escondido | RE-061 | C | K7-2015987 | 2020-01-31 | 12.3 | FLT-NFF | 91.2 | RTS-SAME-AXIS |
| WO-210655 | 2021-02-12 | Sand Hollow | SH-004 | C | K7-1713724 | 2017-02-14 | 47.9 | SCHED-48 | 73.0 | SCRAP-CORE |
| WO-210663 | 2021-02-18 | Llano Viejo | LV-057 | B | K7-1713740 | 2017-02-25 | 47.8 | SCHED-48 | 83.2 | SCRAP-CORE |
| WO-210670 | 2021-02-18 | Sand Hollow | SH-056 | B | K7-1713730 | 2017-02-19 | 48.0 | SCHED-48 | 76.7 | SCRAP-CORE |
| WO-210677 | 2021-02-19 | Double Mountain | DM-037 | B | K7-1713755 | 2017-03-07 | 47.5 | SCHED-48 | 76.3 | SCRAP-CORE |
| WO-210685 | 2021-02-19 | Llano Viejo | LV-058 | C | K7-1713751 | 2017-03-04 | 47.6 | SCHED-48 | 82.5 | SCRAP-CORE |
| WO-210691 | 2021-02-19 | Llano Viejo | LV-059 | A | K7-1713756 | 2017-03-09 | 47.4 | SCHED-48 | 80.6 | SCRAP-CORE |
| WO-210695 | 2021-02-22 | Caprock Mesa | CM-012 | A | K7-2016039 | 2020-02-13 | 12.3 | CAP-FAIL | 57.5 | SCRAP-CORE |
| WO-210703 | 2021-02-23 | Llano Viejo | LV-057 | C | K7-1713741 | 2017-02-25 | 47.9 | SCHED-48 | 87.1 | SCRAP-CORE |
| WO-210711 | 2021-02-24 | Llano Viejo | LV-058 | A | K7-1713744 | 2017-03-04 | 47.7 | SCHED-48 | 83.6 | SCRAP-CORE |
| WO-210719 | 2021-02-24 | Llano Viejo | LV-059 | B | K7-1713761 | 2017-03-09 | 47.6 | SCHED-48 | 87.9 | SCRAP-CORE |
| WO-210722 | 2021-02-26 | Llano Viejo | LV-060 | A | K7-1713766 | 2017-03-13 | 47.5 | SCHED-48 | 85.2 | SCRAP-CORE |
| WO-210730 | 2021-02-26 | Llano Viejo | LV-060 | C | K7-1713773 | 2017-03-13 | 47.5 | SCHED-48 | 88.2 | SCRAP-CORE |
| WO-210736 | 2021-03-01 | Llano Viejo | LV-058 | B | K7-1713748 | 2017-03-04 | 47.9 | SCHED-48 | 83.4 | SCRAP-CORE |
| WO-210746 | 2021-03-01 | Sand Hollow | SH-057 | A | K7-1713776 | 2017-03-18 | 47.4 | SCHED-48 | 75.0 | SCRAP-CORE |
| WO-210750 | 2021-03-04 | Llano Viejo | LV-061 | C | K7-1713790 | 2017-03-22 | 47.4 | SCHED-48 | 84.8 | SCRAP-CORE |
| WO-210758 | 2021-03-05 | Double Mountain | DM-025 | B | K7-1814295 | 2018-10-03 | 29.0 | FLT-CONF |   | SCRAP-CORE |
| WO-210765 | 2021-03-05 | Llano Viejo | LV-060 | B | K7-1713769 | 2017-03-13 | 47.7 | SCHED-48 | 83.6 | SCRAP-CORE |
| WO-210775 | 2021-03-05 | Sand Hollow | SH-057 | B | K7-1713778 | 2017-03-18 | 47.6 | SCHED-48 | 76.1 | SCRAP-CORE |
| WO-210780 | 2021-03-08 | Double Mountain | DM-064 | C | K7-1713793 | 2017-03-24 | 47.5 | SCHED-48 | 77.5 | SCRAP-CORE |
| WO-210786 | 2021-03-09 | Llano Viejo | LV-059 | C | K7-1713764 | 2017-03-09 | 48.0 | SCHED-48 | 83.5 | SCRAP-CORE |
| WO-210793 | 2021-03-09 | Llano Viejo | LV-062 | C | K7-1713801 | 2017-03-24 | 47.5 | SCHED-48 | 84.2 | SCRAP-CORE |
| WO-210804 | 2021-03-12 | Caprock Mesa | CM-070 | B | K7-2016856 | 2020-07-24 | 7.6 | FLT-NFF | 96.2 | RTS-SAME-AXIS |
| WO-210809 | 2021-03-12 | Double Mountain | DM-045 | A | K7-1814503 | 2018-11-15 | 27.9 | FLT-CONF | 24.8 | SCRAP-CORE |

… (1,570 more rows in the original file)
