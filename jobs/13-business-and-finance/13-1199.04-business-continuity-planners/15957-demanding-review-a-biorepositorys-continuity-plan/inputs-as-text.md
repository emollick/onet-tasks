# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BLK-BCP-01\_Rev4.docx

[Open the file](inputs/BLK-BCP-01_Rev4.docx) · Word document, 45 KB

**Business Continuity Plan**

Blackland Biostorage LLC  
9710 Burleson Cove, Suite 140, Austin, TX

| **Document** | **Revision** | **Approved**    | **Approved by**                  | **Plan owner**                    | **Next review** |
|--------------|--------------|-----------------|----------------------------------|-----------------------------------|-----------------|
| BLK-BCP-01   | 4            | 14 January 2025 | Susan Elliott, Managing Director | Kimberly Choi, Operations Manager | January 2026    |

Printed copies: hall binder (by the Hall 120 door), dock binder, and one at the home of each person named in section 3.

| **Rev** | **Date**        | **Change**                                                                                                      |
|---------|-----------------|-----------------------------------------------------------------------------------------------------------------|
| 1       | 6 May 2018      | First issue                                                                                                     |
| 2       | 22 March 2021   | Rewritten after the February 2021 freeze. Generator section added                                               |
| 3       | 9 October 2023  | Blanco Vista added as reciprocal site. LIMS moved to nightly off-site copy                                      |
| 4       | 14 January 2025 | Contacts corrected after the November 2024 tabletop. Relocation order redone for 2025 fees. Fuel contract added |

#### 1. Purpose and scope

This plan says how Blackland Biostorage protects client specimens and gets back to normal working after an interruption. It covers Suite 140 and everything stored in it: ultra-low freezers in Hall 120, the liquid nitrogen units in Cryo Room 118, the two walk-ins, the specimen records in LIMS, and the people who work here.

It is written to be used from the binder. Sections 5 to 9 each cover one kind of event. Start at the section that fits what has happened. Section 4 says how the plan is started.

##### 1.1 What we protect, in order

- People: staff, visitors, emergency services and neighbors.

- Specimens that clients have placed with us.

- Records that say what each specimen is and where it sits.

- The ability to receive, ship and bill.

#### 2. Objectives and planning assumptions

| **Service**                    | **Must be working again within**               | **How**                                                       |
|--------------------------------|------------------------------------------------|---------------------------------------------------------------|
| Ultra-low storage, -80 °C      | No interruption. Nothing above -60 °C          | Standby power, then held cold for 24 hours, then Blanco Vista |
| Cryogenic storage, vapor phase | No interruption. Nothing above -150 °C         | Manual top-up                                                 |
| Walk-in freezer and cooler     | 4 hours                                        | Standby power                                                 |
| Specimen records (LIMS)        | 24 hours. No more than one day of entries lost | Restore from off-site copy                                    |
| Receiving and shipping         | 3 working days                                 | Reschedule couriers                                           |
| Billing                        | 10 working days                                | Accounting is hosted                                          |

##### 2.1 Assumptions

- All cold storage is on the standby circuit.

- GEN-1 runs the building’s cold storage for 72 hours on a full tank (Appendix C). The tank is kept at 90% or above.

- Building air-conditioning is a comfort load and is not carried by the generator.

- An ultra-low freezer with no power holds for 24 hours if the door stays shut. This is the maker’s figure for the weakest model we own.

- Del Valle Fuel & Power refuels us within 12 hours of a call.

- At least two people can reach the site within one hour at any time.

- Austin Energy restores most outages within 4 hours. The February 2021 freeze is our worst case: 61 hours without utility power.

#### 3. Roles

Each role has a named holder. The alternate steps in when the holder cannot be reached within 15 minutes.

| **Role**            | **Holder**          | **Alternate**       | **Duties**                                                              |
|---------------------|---------------------|---------------------|-------------------------------------------------------------------------|
| Incident lead       | Kimberly Choi       | David Hall          | Starts the plan, sets priorities, keeps the log, closes the event       |
| Power and equipment | David Hall          | None                | Generator, transfer switch, fuel, freezer faults, landlord, electrician |
| Specimen moves      | Agnieszka Whitfield | Joshua Bennett      | Dry ice, shippers, van, custody papers, Blanco Vista                    |
| Cryo                | Joshua Bennett      | Tamika Day          | LNV units, nitrogen supply                                              |
| Records             | Yuki Lawrence       | Agnieszka Whitfield | LIMS, network, rack maps                                                |
| Client contact      | Kimberly Choi       | David Hall          | Calls and written notices to clients                                    |
| Quality             | Olivia Black        | Susan Elliott       | Decides whether material is fit for use after an event                  |
| Executive           | Susan Elliott       | Kimberly Choi       | Spending, contracts, press, insurance                                   |

Spending during an event: the incident lead may commit up to \$2,500. Anything above that needs Susan Elliott.

#### 4. Starting the plan

##### 4.1 How we find out

Frostline Telemetry watches every unit. On a utility loss or a temperature alarm, Frostline calls the on-call technician, who has 10 minutes to acknowledge. During working hours whoever notices first tells the incident lead.

##### 4.2 Levels

| **Level** | **Meaning**                                                          | **Who is called**                                  |
|-----------|----------------------------------------------------------------------|----------------------------------------------------|
| 1         | One unit or one system affected, no threat to other material         | On-call technician, role holder                    |
| 2         | Utility power lost, or more than one unit affected                   | Incident lead, power and equipment, specimen moves |
| 3         | Standby power failed, building unusable, or material being relocated | Everyone                                           |

##### 4.3 First call

- Say what has happened, when, and what is affected.

- Say who is on site.

- Agree the level.

- Start the event log (Appendix E). Write times in 24-hour clock.

##### 4.4 Working safely

- Call 911 first for fire, injury or a suspected gas release.

- Do not enter a flooded room until the power to it is off.

- Gloves, face shield and closed shoes for any cryogen or dry ice.

- No one drives through moving water or on iced roads to reach the site.

#### 5. Utility power loss

The generator starts within 15 seconds and picks up all cold storage. From that point the job is to check, watch and refuel.

| **Step** | **Action**                                                                                                                                                                                 | **Who**             | **When**                                         |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|--------------------------------------------------|
| 5.1      | Acknowledge the Frostline call and go to site                                                                                                                                              | On-call technician  | Within 10 minutes; on site within 60             |
| 5.2      | Confirm GEN-1 is running and ATS-1 shows EMERGENCY                                                                                                                                         | Power and equipment | On arrival                                       |
| 5.3      | Keep freezer doors shut. Put up the DO NOT OPEN cards                                                                                                                                      | On-call technician  | On arrival                                       |
| 5.4      | Enter Cryo Room 118 and read the level on LNV-1, -2 and -3. The auto-fill valves are closed while power is out, so top up each unit by hand from the supply cylinder. Repeat every 4 hours | On-call technician  | Within 30 minutes of arrival, then every 4 hours |
| 5.5      | Read the Frostline screen. Write down any unit above -70 °C                                                                                                                                | On-call technician  | Hourly                                           |
| 5.6      | Read the fuel gauge. When the tank is down to one quarter, call Del Valle for fuel                                                                                                         | Power and equipment | Every 4 hours                                    |
| 5.7      | Tell staff and the landlord what is going on                                                                                                                                               | Incident lead       | Every 4 hours                                    |
| 5.8      | When utility power is back and steady for 5 minutes, let ATS-1 retransfer. Go to section 12                                                                                                | Power and equipment | \-                                               |

No client contact is needed while the generator is carrying the load and no unit has alarmed.

#### 6. Standby power fails

This section applies if GEN-1 does not start, stops, or is about to run out of fuel while utility power is still out. With doors shut, every freezer stays cold for 24 hours. Use that time.

| **Step** | **Action**                                                                                                                               | **Who**             | **When**          |
|----------|------------------------------------------------------------------------------------------------------------------------------------------|---------------------|-------------------|
| 6.1      | Try one manual start from the GEN-1 panel. If it fails, call Del Valle’s service line                                                    | Power and equipment | At once           |
| 6.2      | Call level 3. Everyone who can travel safely comes in                                                                                    | Incident lead       | Within 15 minutes |
| 6.3      | Order 500 lb of dry ice from Montopolis Carbonic. This holds the hall for 24 hours. Delivery is within 4 hours, day or night             | Specimen moves      | Within 1 hour     |
| 6.4      | Spread the dry ice evenly, one 20 lb bag to each freezer, top shelf. Keep the hall doors and the roll-up door closed to hold the cold in | Specimen moves      | On delivery       |
| 6.5      | If power is not expected back within 12 hours, start section 7                                                                           | Incident lead       | Hour 12           |
| 6.6      | Use BU-1 and BU-2 for any unit that fails first                                                                                          | Specimen moves      | As needed         |

#### 7. Relocation to Blanco Vista Laboratories, San Marcos

Blanco Vista stores our material when we cannot hold temperature. All ultra-low material can be moved within 8 hours using the cargo van and the six validated shippers.

| **Step** | **Action**                                                                                                             | **Who**        |
|----------|------------------------------------------------------------------------------------------------------------------------|----------------|
| 7.1      | Call Blanco Vista, 512-555-0126. Give number of boxes and arrival time                                                 | Specimen moves |
| 7.2      | Print the rack manifest for each freezer from LIMS. If LIMS is down, use the monthly paper rack map in the dock binder | Records        |
| 7.3      | Move freezers in the order in Appendix B                                                                               | Specimen moves |
| 7.4      | Pack each shipper with 45 lb of dry ice. Ventilate the van. Driver’s window stays open                                 | Specimen moves |
| 7.5      | Sign custody over at the door. Bring one copy back                                                                     | Specimen moves |
| 7.6      | Update LIMS locations on the day                                                                                       | Records        |

#### 8. Nitrogen supply problem

Montopolis Carbonic swaps two supply cylinders every Tuesday. If a delivery is missed:

- Call the Montopolis account desk on 512-555-0148 and ask for a next-day cylinder.

- Put both cylinders on line and note their levels.

- Call the Incident lead if either LNV unit reaches its low-fill alarm with no cylinder on site.

#### 9. LIMS or network loss

| **Step** | **Action**                                                                                          | **Who**        | **When**              |
|----------|-----------------------------------------------------------------------------------------------------|----------------|-----------------------|
| 9.1      | Confirm whether it is the network, the host or the application                                      | Records        | Within 1 hour         |
| 9.2      | Switch receiving to paper form F-12. No material goes into a freezer without a paper location entry | Specimen moves | At once               |
| 9.3      | If ransomware is suspected, pull the network cable from the host and leave it powered on            | Records        | At once               |
| 9.4      | Restore the last clean nightly copy to the loaner laptop in lockbox 1                               | Records        | Within 24 hours       |
| 9.5      | Check 40 boxes against the rack map before releasing the system                                     | Quality        | Before use            |
| 9.6      | Enter the paper forms in date order                                                                 | Specimen moves | Within 2 working days |

#### 10. Building cannot be used

Fire, flood, structural damage or an order to leave. People leave first and meet at the flagpole on Burleson Cove. Nobody goes back in for specimens until the Austin Fire Department says so. When entry is allowed, the incident lead and quality manager walk the building together, photograph each area, and decide which units can be moved. The landlord’s emergency number is 512-555-0183. The insurer’s claims number is in lockbox 1.

#### 11. Telling clients

The incident lead decides whether clients are told. A client is told if one of its units passes the -60 °C alarm point, or if material is lost or damaged. Contact is by email, on the next working day unless the incident lead decides otherwise. The quality manager keeps the notice log.

##### 11.1 What a notice says

- What happened and when, start and end.

- Which units and which of the client’s material were affected.

- Highest temperature reached and for how long, with the record attached.

- What we have done and when they will hear from us next.

Do not guess at causes. Do not say that material is unaffected until Quality has decided.

#### 12. Back to normal

- Leave freezer doors shut until every unit has been at or below -75 °C for 2 hours.

- Check that every unit has power at its own display.

- Return relocated material in full shippers, with custody papers both ways.

- Quality reviews the temperature record for each unit that alarmed and signs its disposition.

- Incident lead holds a 30-minute review within 5 working days and writes down actions with names and dates.

#### 13. Testing and upkeep

| **What**              | **How often**                        | **Who**       |
|-----------------------|--------------------------------------|---------------|
| Generator run         | Monthly, 30 minutes                  | David Hall    |
| Exercise of this plan | Every 12 months                      | Kimberly Choi |
| LIMS restore test     | Every 12 months                      | Yuki Lawrence |
| Alarm call-out test   | Every 6 months                       | Kimberly Choi |
| Review of this plan   | Every 12 months, and after any event | Kimberly Choi |
| Training record       | Quarterly check                      | Olivia Black  |

#### Appendix A. Contacts

| **Who**                   | **Number**   | **For**                                   |
|---------------------------|--------------|-------------------------------------------|
| Susan Elliott             | 512-555-0141 | Managing Director                         |
| Kimberly Choi             | 512-555-0118 | Operations Manager                        |
| David Hall                | 512-555-0172 | Facilities                                |
| Olivia Black              | 512-555-0136 | Quality                                   |
| Agnieszka Whitfield       | 512-555-0109 | Sample logistics                          |
| Yuki Lawrence             | 254-555-0187 | IT and LIMS                               |
| Joshua Bennett            | 512-555-0163 | Technician                                |
| Tamika Day                | 512-555-0155 | Technician                                |
| Del Valle Fuel & Power    | 512-555-0190 | Fuel, generator service, rentals. DV-2217 |
| Montopolis Carbonic       | 512-555-0148 | Nitrogen and dry ice. Account 20881       |
| Blanco Vista Laboratories | 512-555-0126 | Reciprocal storage, any hour              |
| Tannehill Electric Co.    | 512-555-0175 | Panels and circuits                       |
| Walnut Creek Mechanical   | 512-555-0152 | Rooftop units                             |
| Landlord, emergency       | 512-555-0183 | Building                                  |
| Frostline Telemetry       | 512-555-0199 | Alarm service. Account BLK-0417           |

#### Appendix B. Relocation order

Ranked by monthly storage fee at 1 January 2025. Move every unit for one client before starting the next.

| **Order** | **Client**                  | **Units**                              |
|-----------|-----------------------------|----------------------------------------|
| 1         | Lantana Genomics (Tier 1)   | ULT-01, ULT-02, ULT-05, ULT-06, ULT-18 |
| 2         | Mesquite Diagnostics        | ULT-09, ULT-10                         |
| 3         | Caprock Veterinary Research | ULT-12, ULT-13                         |
| 4         | Sabinal Biologics           | ULT-15, ULT-16                         |
| 5         | Lavaca Therapeutics         | ULT-03, ULT-04                         |
| 6         | Colony Creek Environmental  | ULT-17                                 |
| 7         | Balcones Cohort Study       | ULT-07, ULT-08, ULT-11                 |
| 8         | Comal Virology Institute    | ULT-14                                 |

#### Appendix C. Standby power


… (the rest is in the original file)

## Electrical\_panels\_and\_generator\_Jul2026.pdf

[Open the file](inputs/Electrical_panels_and_generator_Jul2026.pdf) · PDF, 47 KB

```
--- page 1 of 3 ---
Tannehill Electric Co.  |  Job 26-1184  |  Blackland Biostorage, Suite 140
Page 1
Tannehill Electric Co.
Austin, TX  |  TECL 31877
Blackland Biostorage LLC, 9710 Burleson Cove, Suite 140
Panel labels and as-found schedules after field check, 22 July 2026. Job 26-1184. Checked by R. Ochoa for D. Hall.
Drawing not to scale.
Utility
Austin Energy, 208Y/120 V
400 A service
MDP
400 A, 3 ph
Suite 140 main
GEN-1
60 kW standby, diesel
208Y/120 V
ATS-1
225 A, 3 ph
Normal / emergency
EP-1
225 A, 60 circuit
Hall 120 north wall
See schedule
LP-1
200 A, 42 circuit
Corridor
See schedule
LP-2
100 A, 24 circuit
Hall 120 south wall
See schedule
Field notes. ATS-1 exercised by hand, OK. EP-1 bus and main 225 A. EP-1 has 17 open positions, 44 to 60. There is no
connection point for a roll-up generator at ATS-1 or EP-1.

--- page 2 of 3 ---
Tannehill Electric Co.  |  Job 26-1184  |  Blackland Biostorage, Suite 140
Page 2
EP-1   208Y/120 V, 3 ph, 225 A, 60 circuit   Fed from ATS-1
Pos.
P
A
Load
Pos.
P
A
Load
1/3
2
20
ULT-01 receptacle
25
1
20
ULT-17 receptacle
2/4
2
20
ULT-02 receptacle
26
1
20
ULT-18 receptacle
5/7
2
20
ULT-03 receptacle
27
1
20
ULT-19 receptacle
6/8
2
20
ULT-04 receptacle
28
1
20
ULT-20 receptacle
9/11
2
20
ULT-05 receptacle
29
1
20
ULT-23 receptacle
10/12
2
20
ULT-06 receptacle
30
1
20
ULT-24 receptacle
13/15
2
20
ULT-07 receptacle
31
1
20
BU-1 receptacle
14/16
2
20
ULT-08 receptacle
32
1
20
BU-2 receptacle
17
1
20
ULT-09 receptacle
33/35/37
3
30
WIF-1 walk-in freezer, -20 °C (condensing
unit on roof)
18
1
20
ULT-10 receptacle
34/36/38
3
20
WIC-1 walk-in cooler, 2-8 °C (condensing
unit on roof)
19
1
20
ULT-11 receptacle
39
1
20
IT closet 106: LIMS host, network,
Frostline gateway
20
1
20
ULT-12 receptacle
40
1
20
Egress lighting, door access, cameras
21
1
20
ULT-13 receptacle
41
1
20
LNV-1, -2, -3 level controllers
22
1
20
ULT-14 receptacle
42
1
20
Front office 101-104 receptacles
23
1
20
ULT-15 receptacle
43
1
20
Kit build room 109 receptacles
24
1
20
ULT-16 receptacle
Positions 44-60 open. Labels replaced 22 July 2026.
LP-1   208Y/120 V, 3 ph, 200 A, 42 circuit   Fed from MDP
Pos.
P
A
Load
Pos.
P
A
Load
1/3/5
3
50
RTU-2, Hall 120 (roof)
18
1
20
Offices lighting
2/4/6
3
50
RTU-1, Hall 120 (roof)
19
1
20
Exterior and sign
7/9/11
3
25
RTU-3, offices and kit build (roof)
20
1
20
Conference room 107
8/10
2
30
Water heater
21
1
20
Corridor receptacles
12
1
20
Restrooms, janitor
22
1
20
EF-1 restroom exhaust
13
1
20
Break room receptacles
24
1
20
EF-2 exhaust, Cryo Room 118
14
1
20
Break room refrigerator
26
1
20
OX-1 oxygen monitor, Cryo Room 118
15
1
20
Hall 120 general lighting, north
28
1
20
Receptacles, Cryo Room 118
16
1
20
Hall 120 general lighting, south
23, 25,
27, 29-42
Spare or open
17
1
20
Dock lighting, roll-up door operator
LP-2   208Y/120 V, 3 ph, 100 A, 24 circuit   Fed from MDP
Pos.
P
A
Load
Pos.
P
A
Load
1
1
20
Hall 120 receptacles, south wall
7/9
2
20
Freezer receptacle, bay 21 (Feb 2026)
2
1
20
Hall 120 receptacles, south wall
11/13
2
20
Freezer receptacle, bay 22 (Feb 2026)
3/5
2
20
Floor scrubber charger
8
1
20
Freezer receptacle, bay 25 (Apr 2026)
4
1
20
Pallet wrapper
10
1
20
Freezer receptacle, bay 26 (Apr 2026)
6
1
20
Label printers
12, 14-24
Open

--- page 3 of 3 ---
Tannehill Electric Co.  |  Job 26-1184  |  Blackland Biostorage, Suite 140
Page 3
GEN-1 data, copied from the unit nameplate and maker sheet
Item
Value
Set
Corvane D60, serial 60-221874, installed 2017, 1,106 h (meter 22 July)
Standby rating
60 kW / 75 kVA, 0.8 pf, 208Y/120 V, at up to 40 °C (104 °F) ambient
Fuel
No. 2 diesel, sub-base tank, 180 gal nominal
Usable fuel
162 gal of 180. Suction tube stops 18 gal above the tank floor
Fuel gauge
Reads total gallons in tank
Motor starting
Set will start a single 10 hp three-phase load on top of 45 kW running load. Ask for a load test before adding
motors
Electrical load
15 kW (25%)
30 kW (50%)
45 kW (75%)
60 kW (100%)
Fuel burn, gal/h
1.7
2.9
4.1
5.4
Unit prices for work on these panels
Asked for by K. Choi for the file. Good for 90 days from 22 July 2026. Tax included.
Item
Price
Lead time
Move or add one branch circuit to EP-1, 1-pole or 2-pole, 20 A, breaker and conduit
within the suite
$395 each
About one week from go-ahead.
Breakers in stock
Add one 3-pole circuit up to 60 A to EP-1, with feeder to roof
$6,900 each
4 to 5 weeks from order, breaker
and roof disconnect. Includes load
and start test on GEN-1
Roll-up generator connection box at ATS-1
$11,400
10 to 12 weeks
Load bank test of GEN-1, 2 hours
$850
Two weeks
Minimum one power-off visit of 20 minutes per circuit moved. Freezer can stay shut.
```

## Equipment\_register\_Jul2026.xlsx

[Open the file](inputs/Equipment_register_Jul2026.xlsx) · Excel workbook, 11 KB

**Sheet: ULT freezers**

| Ultra-low freezers, Hall 120 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All uprights, 480 two-inch boxes each. Setpoint -80 C. Clamp-meter averages are over 48 h with the hall at 22 C. |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Make / model | Serial | Installed | Volts | Nameplate A | Nameplate kVA | Avg kW metered 8-10 Jul 2026 | Max ambient, C (maker) | Maker warm-up, h: -80 to 0 C, full, 22 C room | Circuit | Last PM | Notes |
| ULT-01 | Kelvane UL-700 | K7-44604 | 2017-05-12 | 208 | 12 | 2.5 | 0.94 | 32 | 30 | EP1-1/3 | 2026-04-14 |   |
| ULT-02 | Kelvane UL-700 | K7-48254 | 2017-05-18 | 208 | 12 | 2.5 | 0.89 | 32 | 30 | EP1-2/4 | 2026-05-22 |   |
| ULT-03 | Kelvane UL-700 | K7-50835 | 2017-05-14 | 208 | 12 | 2.5 | 0.93 | 32 | 30 | EP1-5/7 | 2026-01-01 |   |
| ULT-04 | Kelvane UL-700 | K7-57459 | 2018-02-12 | 208 | 12 | 2.5 | 0.96 | 32 | 30 | EP1-6/8 | 2026-01-27 |   |
| ULT-05 | Kelvane UL-700 | K7-56961 | 2018-02-13 | 208 | 12 | 2.5 | 0.9 | 32 | 30 | EP1-9/11 | 2026-07-17 |   |
| ULT-06 | Kelvane UL-700 | K7-76809 | 2018-09-04 | 208 | 12 | 2.5 | 0.92 | 32 | 30 | EP1-10/12 | 2026-03-20 | Compressor fan noisy, watch |
| ULT-07 | Kelvane UL-700 | K7-25581 | 2018-09-03 | 208 | 12 | 2.5 | 0.95 | 32 | 30 | EP1-13/15 | 2026-05-08 |   |
| ULT-08 | Kelvane UL-700 | K7-73847 | 2019-01-16 | 208 | 12 | 2.5 | 0.87 | 32 | 30 | EP1-14/16 | 2026-07-26 |   |
| ULT-09 | Kelvane UL-700E | K7E-34624 | 2020-06-17 | 115 | 12 | 1.38 | 0.51 | 32 | 24 | EP1-17 | 2026-05-26 |   |
| ULT-10 | Kelvane UL-700E | K7E-18043 | 2020-06-03 | 115 | 12 | 1.38 | 0.48 | 32 | 24 | EP1-18 | 2026-06-15 |   |
| ULT-11 | Kelvane UL-700E | K7E-53623 | 2021-03-22 | 115 | 12 | 1.38 | 0.5 | 32 | 24 | EP1-19 | 2026-05-24 |   |
| ULT-12 | Kelvane UL-700E | K7E-76065 | 2021-03-09 | 115 | 12 | 1.38 | 0.52 | 32 | 24 | EP1-20 | 2026-06-12 |   |
| ULT-13 | Kelvane UL-700E | K7E-41210 | 2021-03-19 | 115 | 12 | 1.38 | 0.49 | 32 | 24 | EP1-21 | 2026-01-20 |   |
| ULT-14 | Kelvane UL-700E | K7E-71280 | 2022-04-08 | 115 | 12 | 1.38 | 0.51 | 32 | 24 | EP1-22 | 2026-01-13 | Door gasket replaced 13 Mar 2026 |
| ULT-15 | Kelvane UL-700E | K7E-14217 | 2022-04-18 | 115 | 12 | 1.38 | 0.49 | 32 | 24 | EP1-23 | 2026-06-15 |   |
| ULT-16 | Kelvane UL-700E | K7E-91040 | 2022-11-20 | 115 | 12 | 1.38 | 0.5 | 32 | 24 | EP1-24 | 2026-07-15 |   |
| ULT-17 | Norrsken V80 | NV-32255 | 2023-08-20 | 115 | 10 | 1.15 | 0.37 | 35 | 38 | EP1-25 | 2026-01-11 |   |
| ULT-18 | Norrsken V80 | NV-96648 | 2023-08-09 | 115 | 10 | 1.15 | 0.35 | 35 | 38 | EP1-26 | 2026-06-18 |   |
| ULT-19 | Norrsken V80 | NV-65804 | 2025-06-17 | 115 | 10 | 1.15 | 0.36 | 35 | 38 | EP1-27 | 2026-01-12 |   |
| ULT-20 | Norrsken V80 | NV-25841 | 2025-06-20 | 115 | 10 | 1.15 | 0.36 | 35 | 38 | EP1-28 | 2026-01-17 |   |
| ULT-21 | Kelvane UL-700 | K7-25869 | 2026-02-08 | 208 | 12 | 2.5 | 0.93 | 32 | 30 | LP2-7/9 | 2026-07-10 | Bought used |
| ULT-22 | Kelvane UL-700 | K7-47245 | 2026-02-10 | 208 | 12 | 2.5 | 0.91 | 32 | 30 | LP2-11/13 | 2026-05-12 | Bought used |
| ULT-23 | Norrsken V80 | NV-57771 | 2026-03-17 | 115 | 10 | 1.15 | 0.36 | 35 | 38 | EP1-29 | 2026-07-10 |   |
| ULT-24 | Norrsken V80 | NV-28896 | 2026-03-13 | 115 | 10 | 1.15 | 0.36 | 35 | 38 | EP1-30 | 2026-07-10 |   |
| ULT-25 | Norrsken V80 | NV-46810 | 2026-04-17 | 115 | 10 | 1.15 | 0.37 | 35 | 38 | LP2-8 | 2026-06-15 |   |
| ULT-26 | Norrsken V80 | NV-36696 | 2026-04-11 | 115 | 10 | 1.15 | 0.35 | 35 | 38 | LP2-10 | 2026-05-01 |   |
| BU-1 | Kelvane UL-700E | K7E-56089 | 2021-11-15 | 115 | 12 | 1.38 | 0.5 | 32 | 24 | EP1-31 | 2026-02-09 | Backup |
| BU-2 | Kelvane UL-700E | K7E-95737 | 2021-11-18 | 115 | 12 | 1.38 | 0.5 | 32 | 24 | EP1-32 | 2026-07-23 | Backup |

**Sheet: LN2 and walk-ins**

| Cryogenic and walk-in units |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Unit | Description | Location | LN2 when full, L | LN2 at low-fill setpoint, L | Static evaporation, L/day (lid closed, no fill) | Avg kW | Needs power for | Notes |
| LNV-1 | Vapor-phase storage freezer | Cryo Room 118 | 205 | 118 | 6.9 | 0.10 (controller) | Level controller and auto-fill valve only | Fill valve fails closed |
| LNV-2 | Vapor-phase storage freezer | Cryo Room 118 | 205 | 124 | 7.2 | 0.10 (controller) | Level controller and auto-fill valve only | Lavaca PBMC, racks A-D |
| LNV-3 | Vapor-phase storage freezer | Cryo Room 118 | 160 | 96 | 5.8 | 0.10 (controller) | Level controller and auto-fill valve only | Comal, Balcones cell lines |
| LC-A / LC-B | Two 230 L liquid supply cylinders | Cryo Room 118 | 230 | - | - | - | - | Swapped Tuesdays, Montopolis Carbonic. One on line, one standby |
| WIF-1 | Walk-in freezer, -20 C | Room 112 | - | - | - | 3.6 | Refrigeration | Reagents, gel packs, enzyme lots. Condensing unit on roof |
| WIC-1 | Walk-in cooler, 2-8 C | Room 113 | - | - | - | 1.9 | Refrigeration | Kits. Condensing unit on roof |
| EF-2 | Exhaust fan, 600 cfm | Cryo Room 118 | - | - | - | 0.75 | Runs continuously | Only mechanical exhaust in the room |
| OX-1 | Fixed oxygen monitor, two heads, horn and strobe | Cryo Room 118 | - | - | - | 0.05 | Line powered, no battery | Alarm 19.5%. Sensor cells replaced Feb 2026 |

**Sheet: Rooms**

| Rooms |   |   |   |   |
|---|---|---|---|---|
| Room | Use | Floor, sq ft | Ceiling, ft | Cooling / ventilation |
| Hall 120 | ULT freezers (28) | 2900 | 14 | RTU-1 and RTU-2, lead/lag. Outside air through the RTU dampers only |
| Cryo Room 118 | LNV-1 to -3, supply cylinders | 210 | 10 | EF-2 exhaust. No window, one door |
| Room 112 / 113 | Walk-ins | 420 | 10 | Hall transfer grille |
| Room 109 | Kit build | 340 | 9 | RTU-3 |
| Rooms 101-107 | Offices, IT closet, break room | 1480 | 9 | RTU-3 |
| Dock | One 10 ft roll-up door, opens to hall | 260 | 14 | None |

**Sheet: Transport kit**

| Transport and protective kit |   |   |
|---|---|---|
| Item | Qty | Detail |
| Validated -80 shippers | 6 | 24 boxes each, qualified 10 h with 45 lb dry ice |
| Cargo van | 1 | Takes all six shippers strapped. Keys in lockbox 2 |
| Insulated gloves, face shields, aprons | 4 sets | Dock cabinet |
| Portable oxygen meter | 1 | Clip-on. Calibration lapsed 30 Apr 2026 |
| Portable CO2 meter | 0 | - |
| Roll carts | 3 |   |

## Freezer\_contents\_and\_client\_terms.xlsx

[Open the file](inputs/Freezer_contents_and_client_terms.xlsx) · Excel workbook, 10 KB

**Sheet: By freezer**

| Freezer contents, ULT units |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| LIMS export 14 Aug 2026, A. Whitfield. Every box is under its own rack barcode, so contents can be re-racked within a client without relabelling. |   |   |   |   |   |   |   |
| Unit | Client | Material | Boxes | Box capacity | % full | Client holds a duplicate? | Notes |
| ULT-01 | Lantana Genomics | Purified DNA extracts, TE buffer | 431 | 480 | 0.9 | Yes | Duplicate aliquots at client, Houston |
| ULT-02 | Lantana Genomics | Purified DNA extracts, TE buffer | 447 | 480 | 0.93 | Yes | Duplicate aliquots at client, Houston |
| ULT-03 | Lavaca Therapeutics | Study LVT-204: EDTA plasma for PK and phosphoprotein assays | 310 | 480 | 0.65 | No | Subjects off study; cannot be redrawn |
| ULT-04 | Lavaca Therapeutics | Study LVT-204: whole-blood RNA tubes | 345 | 480 | 0.72 | No | Subjects off study; cannot be redrawn |
| ULT-05 | Lantana Genomics | Purified DNA extracts, TE buffer | 452 | 480 | 0.94 | Yes | Duplicate aliquots at client, Houston |
| ULT-06 | Lantana Genomics | Purified DNA extracts, TE buffer | 418 | 480 | 0.87 | Yes | Duplicate aliquots at client, Houston |
| ULT-07 | Balcones Cohort Study | Plasma and RNA lysates, 2009-2019 draws | 402 | 480 | 0.84 | No | 31% of donors deceased |
| ULT-08 | Balcones Cohort Study | Snap-frozen tissue, for RNA work | 371 | 480 | 0.77 | No |   |
| ULT-09 | Mesquite Diagnostics | Purchased serum QC panels | 466 | 480 | 0.97 | n/a | Catalogue items; reorder 3-4 weeks |
| ULT-10 | Mesquite Diagnostics | Purchased serum QC panels | 439 | 480 | 0.91 | n/a | Catalogue items; reorder 3-4 weeks |
| ULT-11 | Balcones Cohort Study | PBMC pellets and RNA lysates | 388 | 480 | 0.81 | No |   |
| ULT-12 | Caprock Veterinary Research | Bovine serum, antibody titers | 405 | 480 | 0.84 | Yes | Second aliquot at client, Lubbock |
| ULT-13 | Caprock Veterinary Research | Bovine serum, antibody titers | 377 | 480 | 0.79 | Yes | Second aliquot at client, Lubbock |
| ULT-14 | Comal Virology Institute | Live viral field isolates, low passage | 290 | 480 | 0.6 | No | BSL-2. Titer-critical |
| ULT-15 | Sabinal Biologics | Retention samples, lots 2016-2018 | 458 | 480 | 0.95 | n/a | Retention ended 31 Dec 2025. Destruction form sent 12 Jan, not yet signed by client |
| ULT-16 | Sabinal Biologics | Retention samples, lots 2018-2019 | 423 | 480 | 0.88 | n/a | Retention ended 31 Dec 2025. Destruction form sent 12 Jan, not yet signed by client |
| ULT-17 | Colony Creek Environmental | eDNA extracts, creek monitoring | 296 | 480 | 0.62 | Partial | 2024 onward duplicated |
| ULT-18 | Lantana Genomics | Purified DNA extracts, TE buffer | 440 | 480 | 0.92 | Yes | Duplicate aliquots at client, Houston |
| ULT-19 | Lantana Genomics | Purified DNA extracts, TE buffer | 402 | 480 | 0.84 | Yes | Duplicate aliquots at client, Houston |
| ULT-20 | Caprock Veterinary Research | Ovine serum, antibody titers | 351 | 480 | 0.73 | Yes | Second aliquot at client, Lubbock |
| ULT-21 | Lavaca Therapeutics | Study LVT-204: whole-blood RNA tubes and plasma, cohort 5 | 216 | 480 | 0.45 | No | Opened Feb for the Q2 shipments; intake came in lower than forecast |
| ULT-22 | Mesquite Diagnostics | Bulk pooled plasma, commercial | 408 | 480 | 0.85 | n/a | Purchased; supplier holds stock |
| ULT-23 | Colony Creek Environmental | eDNA extracts, creek monitoring | 334 | 480 | 0.7 | Partial | 2024 onward duplicated |
| ULT-24 | Lantana Genomics | DNA sequencing libraries | 287 | 480 | 0.6 | Yes | Can be remade from duplicates |
| ULT-25 | Caprock Veterinary Research | Bovine serum, antibody titers | 288 | 480 | 0.6 | Yes | Second aliquot at client, Lubbock |
| ULT-26 | Colony Creek Environmental | Bulk soil cores, frozen | 310 | 480 | 0.65 | n/a | Re-collectable from fixed plots |
| BU-1 | Comal Virology Institute | Live viral field isolates, low passage | 124 | 480 | 0.26 | No | Overflow from ULT-14 since 9 Mar while its gasket was replaced (done 13 Mar) |
| BU-2 | - | Empty, running at -80 | 0 | 480 | 0 | - | Backup unit |

**Sheet: Client terms**

| Client terms that touch continuity |   |   |   |   |
|---|---|---|---|---|
| Summary from the signed agreements. O. Black, 3 Aug 2026 |   |   |   |   |
| Client | Storage fee, \$/month | ULT units | Event notice terms in the storage agreement | Other terms that touch continuity |
| Lantana Genomics | 7150 | 7 | Any unit with its material above -40 C for more than 4 h: notify within 24 h | Tier 1 (paid option, in the fee): "Client Material shall be included in the first relocation group" |
| Mesquite Diagnostics | 3600 | 3 | Loss of material only | None |
| Lavaca Therapeutics | 3300 | 3 | See Exhibit C (separate PDF) | See Exhibit C. Also LNV-2, racks A-D |
| Caprock Veterinary Research | 2900 | 4 | Loss of material only | None |
| Sabinal Biologics | 2450 | 2 | Loss of material only | Storage continues month to month until destruction is authorized |
| Colony Creek Environmental | 1900 | 3 | Loss of material only | None |
| Balcones Cohort Study | 1800 | 3 | Any unit with its material above -60 C, any duration: notify within 24 h | Grant-funded; no other repository holds the set |
| Comal Virology Institute | 1450 | 2 | Loss of utility power to the building for more than 2 h, or any unit above -60 C: notify by next business day | BSL-2 handling. Cell lines in LNV-3 |

**Sheet: Notice log**

| Client notice log, from 1 Aug 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Complete to 14 Aug 2026. One row per client per notice. |   |   |   |   |   |   |
| Date | Event | Client | Sent | How | By | Ref |
| 2025-10-02 | ULT-12 door ajar, peak -61 C | Caprock | 2 Oct 11:40 | Email, courtesy | O. Black | N-25-07 |
| 2026-01-24 | Utility loss from 21:40 (ice), on generator | Lavaca | 25 Jan 00:35 | Phone + email | O. Black | N-26-01 |
| 2026-01-24 | Utility loss from 21:40 (ice), on generator | Comal | 25 Jan 08:10 | Email | O. Black | N-26-02 |
| 2026-01-24 | Written report, January utility loss | Lavaca | 29 Jan 15:20 | Email, PDF | O. Black | N-26-01a |
| 2026-03-09 | ULT-14 gasket; part moved to BU-1 | Comal | 9 Mar 14:05 | Email | A. Whitfield | N-26-03 |
| 2026-04-21 | LC-B supply cylinder vent frosting, swapped | Lavaca | 21 Apr 10:15 | Email, courtesy | O. Black | N-26-04 |
| 2026-07-09 | RTU-1 out for compressor, RTU-2 carrying hall | Lavaca | 9 Jul 13:30 | Email, courtesy | O. Black | N-26-05 |
| 2026-07-15 | RTU-1 back in service | Lavaca | 15 Jul 17:10 | Email, courtesy | O. Black | N-26-06 |

## HVAC\_service\_report\_WC-26-3390.pdf

[Open the file](inputs/HVAC_service_report_WC-26-3390.pdf) · PDF, 45 KB

```
Walnut Creek Mechanical  |  WC-26-3390
Page 1
Walnut Creek Mechanical
Service report WC-26-3390   |   Closed 15 July 2026   |   Technician: L. Garza
Customer
Site contact
Equipment
Blackland Biostorage LLC
9710 Burleson Cove, Suite 140, Austin, TX
David Hall, 512-555-0172
RTU-1 and RTU-2, 7.5-ton packaged
rooftop units, two-stage, 208 V 3 ph,
serving Hall 120
Call
RTU-1 down on stage 1, 8 July. Compressor grounded. Replaced compressor, contactor and filter drier, 9 to 15
July.
Work and readings
Date
Unit
Work or reading
9 Jul
RTU-1
Locked out 09:40. Refrigerant recovered, 11.2 lb
9 Jul
RTU-2
Set to run alone, both stages available. Filters changed, coils rinsed
10 Jul
RTU-2
Both stages on at 15:30. Supply air 13.1 °C, return 24.9 °C. 25.8 A average per leg, 8.4 kW at the
disconnect with indoor fan
13 Jul
RTU-2
Both stages on at 14:50. 8.4 kW. Head pressure normal for outdoor 38 °C
14 Jul
RTU-1
New compressor set, evacuated to 350 microns, held
15 Jul
RTU-1
Charged, started, both stages good. Back to lead/lag 16:20
Notes for the customer
1. RTU-2 carried the hall by itself from 09:40 on 9 July to 16:20 on 15 July. Customer portal shows hall high of
25.6 °C over that time. Outdoor high was 38.4 °C (101 °F) on 12 July. All freezers were running.
2. RTU-2 disconnect has a generator inlet and manual transfer switch left by the last tenant (208 V 3 ph, 60 A cam
type). Tried on 13 July with our truck generator. Transfers and runs correctly, right rotation. RTU-1 has no inlet.
3. Outside-air dampers on both units close when the unit is off.
4. RTU-1 condenser fan motor is original. Expect to replace it within two years.
Labor
Parts
Total
Terms
19.5 h
Compressor, contactor, drier, refrigerant
$5,284.16
Net 30. Paid 31 July, check
2207
```

## Lavaca\_ExhibitC\_and\_2026\_attestation.pdf

[Open the file](inputs/Lavaca_ExhibitC_and_2026_attestation.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
LT-SSA-0093  |  Exhibit C and form VQ-118
Page 1
Exhibit C. Storage conditions and continuity
Storage Services Agreement LT-SSA-0093 between Lavaca Therapeutics, Inc. (“Client”) and Blackland
Biostorage LLC (“Facility”), effective 1 April 2023
C.1 Temperature. Client Material assigned to ultra-low storage is kept at or below -65 °C. Client Material
assigned to cryogenic storage is kept at or below -150 °C.
C.2 Notifiable Event. Each of the following is a Notifiable Event: (a) any storage unit holding Client Material is
above its C.1 limit for more than 30 consecutive minutes; (b) utility power to the Facility is lost for more than 2
hours, whether or not standby power operates; (c) Client Material is lost, thawed or cannot be located.
C.3 Notice. Facility tells Client’s vendor quality contact by telephone and email within 4 hours of the Notifiable
Event, and sends a written report with temperature records within 5 business days. Where Facility finds later that a
Notifiable Event occurred, the 4 hours run from the time it is found.
C.4 Planned moves. Facility gives 2 business days’ notice by email before it moves Client Material to another
storage unit. Client may object only for a stated scientific reason.
C.5 Emergency moves. C.4 does not apply where a move is needed to protect Client Material. Facility tells Client
of the move within the time in C.3.
C.6 Annual attestation. Once a year, on Client’s form, an officer of Facility attests to the state of its continuity
arrangements on the date of signing. An attestation with exceptions is acceptable if each exception states the actual
position, the interim protection and a date for correction. A statement the officer knew or should have known to be
untrue is a material breach.
C.7 Other clients. Nothing in this Exhibit gives Client priority over other clients of Facility in an emergency.
Facility ranks material on the risk of irrecoverable loss.
Client vendor quality contact: Cheryl Hudson, Lavaca Therapeutics, 737-555-0160. Email: as held by Facility’s
quality manager

--- page 2 of 2 ---
LT-SSA-0093  |  Exhibit C and form VQ-118
Page 2
Annual continuity attestation, 2026
Form VQ-118 rev C  |  Facility: Blackland Biostorage LLC  |  Agreement LT-SSA-0093  |  Return to Cheryl
Hudson by Friday 28 August 2026
For each statement mark Yes or No as at the date of signing. Where the answer is No, or is Yes only with a
qualification, give the exception: actual position, interim protection, date for correction.
No.
Statement
Yes / No
Exception
1
Management has reviewed and approved the Facility’s continuity plan
within the last 12 months.
2
Every unit holding Client Material is connected to standby power.
3
Standby power can run the storage loads for at least 72 hours without
refueling.
4
Client Material stays within the C.1 limits for as long as the Facility is
running on standby power, in summer design conditions.
5
The standby power system is tested every month under load.
6
The continuity plan has been exercised within the last 12 months, and
actions from the exercise are tracked.
7
Client has been told of every Notifiable Event in the last 12 months.
8
Empty, powered backup capacity is at least 10% of occupied
ultra-low units.
9
Cryogenic units can hold temperature for at least 7 days with no
electrical power and no liquid nitrogen delivery.
10
Temperature alarms are monitored around the clock and reach Facility
staff when utility power is out.
11
Specimen location records are copied off site daily, and a restore has
been proven within the last 12 months.
I am an officer of the Facility. The answers above are true on the date I sign.
Signature ______________________   Name and title ______________________   Date ___________
```

## Outage\_14May\_closeout.eml

[Open the file](inputs/Outage_14May_closeout.eml) · email, 1 KB

```
From: David Hall <dhall@blacklandbiostorage.com>
To: Kimberly Choi <kchoi@blacklandbiostorage.com>
Cc: Susan Elliott <selliott@blacklandbiostorage.com>
Date: Fri, 15 May 2026 07:48:12 -0500
Subject: Yesterday's outage - closing it out

Kimberly,

Closing out yesterday so it's written down somewhere.

Utility dropped 13:10, Austin Energy says a feeder fault up the road. Gen picked up in 12 seconds and carried the building until 16:00. I let it cool down and we were normal by 16:05. Averaged 24 kW on the panel, 38.6 peak when everything grabbed at once, so there's loads left in a 60.

Frostline never alarmed. Alarm point is -60 and nothing got there. I pulled the temps off the portal and dropped the csv in the continuity folder, didn't go through it line by line. Hall got stuffy so Joshua and I had the roll-up open for the last half hour.

No client notices needed since nothing went out of range. Olivia was at the Houston audit and I told her so when she got back.

I'd say that counts as our live test for the year. No actions from me.

On fuel, used about 7 gallons. Will get Del Valle out at some point, not urgent.

David

David Hall | Facilities and Equipment
Blackland Biostorage LLC | 512-555-0172
```

## Staff\_training\_oncall.xlsx

[Open the file](inputs/Staff_training_oncall.xlsx) · Excel workbook, 9 KB

**Sheet: Staff**

| Staff and availability |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Name | Job | Hours | Drive to site, min | Mobile | Leave and travel, Aug-Oct 2026 | Notes |
| Susan Elliott | Managing director | Full time | 25 | 512-555-0141 | 14-16 Sep, Boston | Signs contracts and spending |
| Kimberly Choi | Operations manager | Full time | 20 | 512-555-0118 | Out 22 Aug 2026 to 4 Jan 2027 | No calls while on leave |
| David Hall | Facilities and equipment | Full time | 50 | 512-555-0172 | 29 Aug-13 Sep, out of the country | Bastrop |
| Olivia Black | Quality manager | Full time | 20 | 512-555-0136 | 9 Oct |   |
| Agnieszka Whitfield | Sample logistics lead | Full time | 30 | 512-555-0109 | None |   |
| Yuki Lawrence | IT and LIMS | Part time, remote | 110 | 254-555-0187 | None | Waco. On site first Wednesday of the month |
| Joshua Bennett | Repository technician | Full time | 15 | 512-555-0163 | 25-27 Sep | Lives closest |
| Tamika Day | Repository technician | Full time | 35 | 512-555-0155 | None |   |

**Sheet: Training**

| Training record |   |   |   |   |   |
|---|---|---|---|---|---|
| Date of last completion. Generator course is half a day on site with Del Valle or with David. |   |   |   |   |   |
| Name | Generator manual start and transfer switch (2-yr) | LN2 and oxygen deficiency (annual) | Dry ice handling (2-yr) | Shipper packing / van | BSL-2 |
| Susan Elliott | - | - | - | - | - |
| Kimberly Choi | - | 2025-10-06 | - | - | - |
| David Hall | 2025-11-18 | 2025-10-06 | - | - | - |
| Olivia Black | - | 2025-10-06 | - | - | 2026-01-14 |
| Agnieszka Whitfield | - | 2025-10-06 | 2025-06-03 | 2025-06-03 | 2026-01-14 |
| Yuki Lawrence | - | - | - | - | - |
| Joshua Bennett | 2023-03-11 | 2025-10-06 | 2025-06-03 | 2025-06-03 | 2026-01-14 |
| Tamika Day | - | 2025-10-06 | 2025-06-03 | 2025-06-03 | 2026-01-14 |

**Sheet: On-call rota**

| On-call rota |   |
|---|---|
| Issued 22 Jun 2026 |   |
| Week starting (Mon) | On call, 17:00-08:00 and weekends |
| 2026-08-17 | Joshua Bennett |
| 2026-08-24 | Tamika Day |
| 2026-08-31 | David Hall |
| 2026-09-07 | Agnieszka Whitfield |
| 2026-09-14 | Joshua Bennett |
| 2026-09-21 | Tamika Day |
| 2026-09-28 | Kimberly Choi |
| 2026-10-05 | David Hall |
| 2026-10-12 | Agnieszka Whitfield |
| 2026-10-19 | Joshua Bennett |
| 2026-10-26 | Tamika Day |

**Sheet: Drills and tests**

| Drills and tests since Rev 3 |   |   |   |   |
|---|---|---|---|---|
| Monthly generator tests are in the generator run log. |   |   |   |   |
| Date | What | Who | Result | Open actions |
| 2024-11-12 | Tabletop, plan Rev 3. Scenario: ransomware on LIMS | All staff | 90 min. Contact list out of date; fixed in Rev 4 | None |
| 2025-06-17 | LIMS restore test | Y. Lawrence | Restored to loaner laptop in 3 h 40 min | None |
| 2026-02-10 | Call-tree test, evening | K. Choi | 7 of 8 answered within 30 min. YL called back next morning | None |
| 2026-06-09 | LIMS restore test | Y. Lawrence | Full restore from the off-site nightly copy to loaner laptop, 3 h 10 min. Rack map checked against 40 boxes, all matched | None |
| 2026-08-03 | Alarm call-out test (Frostline), ULT-09 probe warmed | K. Choi | Choi acknowledged in 4 min | None |

## Supplier\_agreements\_2025-26.pdf

[Open the file](inputs/Supplier_agreements_2025-26.pdf) · PDF, 38 KB

```
--- page 1 of 3 ---
Blackland Biostorage LLC  |  Continuity folder, supplier agreements
Page 1
Del Valle Fuel & Power
Fuel and rental agreement DV-2217  |  Customer: Blackland Biostorage LLC  |  Term: 1 February 2025 to 31
January 2028
1. Fuel. No. 2 diesel, dyed, delivered into the tank at Suite 140. $4.30 per gallon through 31 December 2026. Each
delivery carries a $95 trip charge and a 50-gallon minimum charge.
2. Ordering. Orders are taken at 512-555-0190 at any hour. We deliver within 24 hours of the order, every day of
the year.
3. Declared disasters. When the Governor or the Travis County Judge has declared a disaster covering the site,
clause 2 is suspended. Fuel is allocated first to hospitals, nursing facilities, public safety and water utilities, and
then to other customers in order of request. No delivery time is promised.
4. Tank access. Customer keeps the fill point clear and has someone on site to unlock the gate.
5. Rentals. Towable generators are rented at the rates in Schedule B. Prices include tax, cables and hookup by our
driver.
Schedule B. Towable generators
Set
Typical use
4-week rate
Weekly rate
Delivery /
pickup
Own tank
25 kW, 208 V 3 ph,
cam type
One packaged rooftop unit
to 10 tons
$1,725
$640
$180 each way
About 40 h at
one-third load
70 kW, 208 V 3 ph,
cam type
Small building, needs a
connection box
$3,950
$1,480
$240 each way
About 24 h at half
load
On call-out, a set in stock is delivered 4 to 6 hours after the order. Sets are not reserved without a paid rental.
Clause 3 applies to rentals. A set on rent at the site stays with the customer through a disaster. Fuel for rental sets
is at clause 1 rates; the first tank is included.
Signed 24 January 2025: S. Elliott for Blackland Biostorage. C. Mireles for Del Valle Fuel & Power.

--- page 2 of 3 ---
Blackland Biostorage LLC  |  Continuity folder, supplier agreements
Page 2
Montopolis Carbonic
Account letter, 6 February 2026  |  Account 20881, Blackland Biostorage LLC
Thank you for renewing. Your terms for 2026 are below.
Item
Terms
Liquid nitrogen
Two 230 L cylinders swapped each Tuesday. Extra cylinder next working day
Dry ice, delivered
Monday to Friday. Order by 14:00 for delivery the same day, within 4 hours
Dry ice, collected
Counter open Monday to Friday 07:00 to 18:00, Saturday 08:00 to 12:00. About 20 minutes
from your site
Outside those hours
Plant closed. No emergency line
Account limit
1,000 lb of dry ice per calendar day, delivered and collected together
Price
$1.10 per lb, pellets or 10 lb blocks
You asked what it takes to hold an upright -80 freezer with no power. Our rule for an upright of your size is 100
lb spread over the shelves at the start, then 50 lb every 12 hours. The first charge needs to go in while the freezer
is still cold. It will not pull a warm freezer back down.
Please read the safety sheet that comes with each order.
B. Trevino, accounts

--- page 3 of 3 ---
Blackland Biostorage LLC  |  Continuity folder, supplier agreements
Page 3
Memorandum of understanding
Between Blackland Biostorage LLC, Austin, and Blanco Vista Laboratories, San Marcos
1. Purpose. Each party will store frozen material for the other when the other cannot hold temperature at its own
site.
2. Space. Each party keeps two upright -80 °C freezers empty and cold for this purpose. Together the two at
Blanco Vista take 960 two-inch boxes. No space beyond this is promised.
3. Access. Call 512-555-0126 at any hour. Blanco Vista will have someone on the door within 60 minutes. The
drive from Suite 140 is about 40 minutes.
4. What may be sent. Human, animal and environmental specimens handled at BSL-1, and human specimens
under standard precautions. Blanco Vista cannot accept cultured or isolated pathogens.
5. Paperwork. A rack-level LIMS manifest travels with each load. Custody is signed over at the door.
6. Power at Blanco Vista. San Marcos utility service, with a natural gas generator that carries the freezer room
and its air-conditioning.
7. Term. 3 March 2025 to 2 March 2027. Either party may end it on 60 days’ notice.
Signed: S. Elliott, Blackland Biostorage LLC, 3 March 2025. M. Arredondo, Blanco Vista Laboratories, 3 March
2025.
```

## frostline\_site\_config.txt

[Open the file](inputs/frostline_site_config.txt) · text, 5 KB

```
FROSTLINE TELEMETRY  |  Site configuration report
Account: Blackland Biostorage LLC (BLK-0417)      Generated: 2026-08-14 09:22 CDT      User: kchoi
============================================================================================

1. GATEWAY
   Gateway GW-2, IT closet 106.  Power: circuit EP1-39  |  UPS fitted, 45 min rated
   Uplink: building network; LTE modem on failure (last failover test 2026-08-03, pass)
   Heartbeat to Frostline cloud every 60 s. Heartbeat lost 10 min -> CALL, rule R-01
   Alarms and call-outs are placed from the Frostline cloud, not from the gateway

2. PROBES
   Probe        Description                     Low     High  Delay min  Rule
   ULT-01       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-02       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-03       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-04       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-05       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-06       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-07       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-08       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-09       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-10       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-11       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-12       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-13       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-14       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-15       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-16       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-17       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-18       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-19       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-20       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-21       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-22       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-23       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-24       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-25       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   ULT-26       ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   BU-1         ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   BU-2         ULT upright, centre probe     -95.0    -60.0         15  R-02 CALL
   LNV-1        Vapor, top of rack                -   -150.0         15  R-02 CALL
   LNV-2        Vapor, top of rack                -   -150.0         15  R-02 CALL
   LNV-3        Vapor, top of rack                -   -150.0         15  R-02 CALL
   LNV-1/2/3 LVL LN2 low level              low-fill        -         30  R-02 CALL
   WIF-1        Walk-in freezer               -30.0    -12.0         30  R-02 CALL
   WIC-1        Walk-in cooler                  1.5      8.5         30  R-02 CALL
   HALL120-AMB  Hall ambient                   10.0     38.0         30  R-02 CALL
   OX-1 relay   Cryo Room O2 low                  -  contact          0  R-02 CALL

3. EVENT RULES
   R-01  Heartbeat lost 10 min ................ CALL list A
   R-02  Probe out of range past delay ........ CALL list A
   R-03  Utility lost, generator running ...... EMAIL facilities@blacklandbiostorage.com (info, no acknowledgement)
   R-04  Utility lost, generator not at voltage after 60 s ... CALL list A
   R-05  Utility restored ..................... EMAIL facilities@blacklandbiostorage.com (info, no acknowledgement)
   R-06  Generator fuel below 25% ............. EMAIL facilities@blacklandbiostorage.com (info, no acknowledgement)

4. CALL LIST A  (24 h, same order every day; next contact after 20 min without acknowledgement)
   1  K. Choi      512-555-0118
   2  D. Hall      512-555-0172
   3  J. Bennett   512-555-0163
   4  S. Elliott   512-555-0141
   then repeats from 1

   facilities@ is delivered to: dhall@blacklandbiostorage.com

5. LAST 12 MONTHS, EVENTS RAISED
   2025-10-02 10:52  R-02  no alarm (ULT-12 peak -61.2, inside limit); note added by user
   2026-01-24 21:40  R-03  EMAIL
   2026-01-25 09:00  R-05  EMAIL
   2026-05-14 13:10  R-03  EMAIL
   2026-05-14 16:00  R-05  EMAIL
   2026-08-03 09:15  R-02  CALL  test, ULT-09, acknowledged K. Choi 4 min

End of report
```

## frostline\_temps\_2026-05-14.csv

[Open the file](inputs/frostline_temps_2026-05-14.csv) · CSV table, 28 KB

| local\_time | power\_source | OUTDOOR\_C | HALL120\_AMB\_C | ULT-01\_C | ULT-02\_C | ULT-03\_C | ULT-04\_C | ULT-05\_C | ULT-06\_C | ULT-07\_C | ULT-08\_C | ULT-09\_C | ULT-10\_C | ULT-11\_C | ULT-12\_C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-05-14 12:00 | UTILITY | 29.8 | 21.5 | -80.1 | -79.7 | -79.7 | -79.1 | -80.7 | -80.7 | -80.3 | -80.9 | -80.0 | -80.6 | -80.3 | -79.7 |
| 2026-05-14 12:05 | UTILITY | 29.7 | 21.4 | -79.5 | -80.0 | -80.2 | -79.6 | -80.4 | -80.3 | -80.0 | -81.0 | -80.3 | -80.2 | -79.6 | -79.7 |
| 2026-05-14 12:10 | UTILITY | 29.8 | 21.6 | -79.3 | -80.4 | -80.2 | -80.0 | -80.2 | -79.9 | -80.0 | -80.9 | -80.5 | -79.7 | -79.5 | -79.9 |
| 2026-05-14 12:15 | UTILITY | 29.6 | 21.7 | -79.1 | -80.5 | -79.8 | -80.0 | -80.0 | -79.7 | -80.1 | -80.1 | -80.7 | -79.7 | -79.5 | -79.9 |
| 2026-05-14 12:20 | UTILITY | 29.9 | 21.8 | -79.5 | -80.8 | -79.6 | -80.3 | -80.4 | -79.9 | -80.5 | -80.1 | -80.7 | -80.0 | -79.8 | -79.6 |
| 2026-05-14 12:25 | UTILITY | 29.9 | 21.8 | -80.0 | -80.5 | -79.3 | -80.3 | -80.9 | -80.2 | -80.8 | -79.8 | -80.4 | -80.5 | -80.3 | -78.9 |
| 2026-05-14 12:30 | UTILITY | 30.0 | 21.8 | -79.9 | -80.1 | -79.1 | -79.9 | -81.0 | -80.8 | -81.1 | -80.3 | -80.0 | -80.8 | -80.5 | -78.8 |
| 2026-05-14 12:35 | UTILITY | 29.9 | 21.8 | -80.1 | -79.8 | -79.0 | -79.7 | -81.3 | -80.8 | -80.6 | -80.5 | -80.0 | -80.8 | -80.3 | -78.9 |
| 2026-05-14 12:40 | UTILITY | 29.9 | 21.7 | -79.8 | -79.8 | -79.5 | -79.5 | -76.6 | -81.0 | -80.3 | -80.9 | -80.1 | -80.4 | -80.2 | -79.1 |
| 2026-05-14 12:45 | UTILITY | 30.2 | 21.5 | -79.2 | -79.6 | -80.1 | -79.4 | -77.8 | -80.6 | -79.7 | -80.9 | -80.6 | -79.9 | -79.5 | -79.2 |
| 2026-05-14 12:50 | UTILITY | 30.1 | 21.4 | -79.3 | -79.8 | -80.4 | -79.2 | -79.0 | -79.9 | -79.9 | -80.6 | -80.7 | -79.7 | -79.6 | -79.7 |
| 2026-05-14 12:55 | UTILITY | 30.3 | 21.3 | -79.3 | -79.9 | -80.3 | -79.8 | -80.3 | -80.1 | -80.4 | -80.2 | -81.0 | -79.8 | -79.8 | -80.0 |
| 2026-05-14 13:00 | UTILITY | 29.9 | 21.3 | -79.9 | -80.5 | -79.8 | -80.0 | -80.0 | -79.7 | -80.7 | -80.0 | -80.2 | -80.2 | -80.1 | -80.0 |
| 2026-05-14 13:05 | UTILITY | 30.1 | 21.4 | -80.4 | -80.5 | -79.4 | -80.2 | -80.6 | -80.4 | -81.1 | -80.0 | -79.9 | -80.7 | -80.5 | -79.7 |
| 2026-05-14 13:10 | GENERATOR | 30.1 | 21.6 | -80.3 | -80.8 | -79.4 | -80.5 | -80.5 | -80.8 | -80.9 | -80.4 | -80.0 | -80.8 | -80.6 | -79.3 |
| 2026-05-14 13:15 | GENERATOR | 30.0 | 22.2 | -79.9 | -80.5 | -79.2 | -80.1 | -81.1 | -80.9 | -80.4 | -80.8 | -80.2 | -80.7 | -80.1 | -79.2 |
| 2026-05-14 13:20 | GENERATOR | 30.2 | 22.6 | -79.6 | -80.1 | -79.2 | -79.8 | -80.9 | -80.9 | -80.0 | -80.9 | -80.6 | -80.3 | -79.8 | -78.6 |
| 2026-05-14 13:25 | GENERATOR | 30.4 | 23.1 | -79.3 | -80.0 | -79.7 | -79.6 | -81.1 | -80.6 | -79.9 | -81.0 | -80.9 | -79.8 | -79.4 | -79.0 |
| 2026-05-14 13:30 | GENERATOR | 30.3 | 23.6 | -79.4 | -79.4 | -80.0 | -79.5 | -80.8 | -80.2 | -79.9 | -80.7 | -80.7 | -79.7 | -79.4 | -79.3 |
| 2026-05-14 13:35 | GENERATOR | 30.5 | 24.2 | -79.7 | -79.8 | -80.3 | -79.2 | -80.5 | -79.7 | -80.7 | -80.2 | -80.3 | -79.7 | -80.1 | -79.7 |
| 2026-05-14 13:40 | GENERATOR | 30.4 | 24.6 | -79.9 | -79.8 | -80.1 | -79.6 | -80.3 | -79.9 | -80.7 | -79.8 | -79.9 | -80.3 | -80.6 | -79.7 |
| 2026-05-14 13:45 | GENERATOR | 30.1 | 25.1 | -80.2 | -79.9 | -79.9 | -79.9 | -80.0 | -80.5 | -81.1 | -80.0 | -79.9 | -80.5 | -80.6 | -80.0 |
| 2026-05-14 13:50 | GENERATOR | 30.6 | 25.5 | -80.1 | -80.3 | -79.3 | -79.9 | -80.4 | -80.5 | -80.8 | -80.5 | -80.2 | -80.8 | -80.2 | -79.8 |
| 2026-05-14 13:55 | GENERATOR | 30.5 | 26.0 | -79.7 | -80.6 | -79.0 | -80.5 | -80.6 | -80.9 | -80.4 | -80.6 | -80.8 | -80.6 | -79.7 | -79.3 |
| 2026-05-14 14:00 | GENERATOR | 30.6 | 26.3 | -79.3 | -80.8 | -79.3 | -80.2 | -80.9 | -80.9 | -79.8 | -81.3 | -80.9 | -80.1 | -79.7 | -79.3 |
| 2026-05-14 14:05 | GENERATOR | 30.5 | 26.8 | -79.2 | -80.3 | -79.2 | -80.0 | -81.2 | -80.4 | -80.0 | -81.0 | -80.7 | -79.6 | -79.6 | -79.0 |
| 2026-05-14 14:10 | GENERATOR | 30.6 | 27.2 | -79.5 | -80.2 | -79.6 | -80.0 | -80.9 | -80.1 | -80.2 | -80.5 | -80.3 | -79.7 | -79.9 | -79.0 |
| 2026-05-14 14:15 | GENERATOR | 30.6 | 27.6 | -79.8 | -79.8 | -80.3 | -79.4 | -80.7 | -79.6 | -80.6 | -79.8 | -79.9 | -80.1 | -80.1 | -79.1 |
| 2026-05-14 14:20 | GENERATOR | 30.8 | 27.9 | -80.3 | -79.6 | -80.1 | -79.4 | -80.1 | -79.9 | -80.8 | -79.9 | -80.0 | -80.6 | -80.4 | -79.3 |
| 2026-05-14 14:25 | GENERATOR | 30.6 | 28.3 | -80.1 | -79.5 | -80.3 | -79.3 | -80.1 | -80.3 | -81.2 | -80.0 | -80.2 | -81.0 | -80.7 | -79.9 |
| 2026-05-14 14:30 | GENERATOR | 30.6 | 28.7 | -80.0 | -79.7 | -79.5 | -79.4 | -80.1 | -80.5 | -80.6 | -80.7 | -80.6 | -80.8 | -80.2 | -79.8 |
| 2026-05-14 14:35 | GENERATOR | 30.8 | 29.1 | -79.7 | -80.1 | -79.3 | -80.0 | -80.1 | -80.8 | -80.0 | -81.1 | -81.0 | -80.4 | -79.7 | -79.8 |
| 2026-05-14 14:40 | GENERATOR | 30.7 | 29.3 | -79.3 | -80.4 | -79.1 | -80.3 | -80.7 | -80.9 | -79.9 | -81.1 | -80.7 | -80.0 | -79.4 | -79.7 |
| 2026-05-14 14:45 | GENERATOR | 30.8 | 29.7 | -79.2 | -80.6 | -79.2 | -80.2 | -81.0 | -80.7 | -79.8 | -80.7 | -80.1 | -79.7 | -80.0 | -79.3 |
| 2026-05-14 14:50 | GENERATOR | 30.8 | 30.0 | -79.9 | -80.9 | -79.4 | -80.1 | -81.2 | -80.4 | -80.4 | -80.2 | -79.7 | -79.8 | -80.2 | -79.0 |
| 2026-05-14 14:55 | GENERATOR | 30.8 | 30.3 | -80.2 | -80.6 | -79.9 | -80.0 | -81.3 | -80.0 | -80.7 | -79.9 | -80.0 | -80.3 | -80.6 | -78.9 |
| 2026-05-14 15:00 | GENERATOR | 30.8 | 30.7 | -80.5 | -80.1 | -80.0 | -79.5 | -80.8 | -79.8 | -81.0 | -80.0 | -80.3 | -80.6 | -80.4 | -78.9 |
| 2026-05-14 15:05 | GENERATOR | 30.9 | 30.8 | -80.0 | -79.7 | -80.2 | -79.5 | -80.4 | -80.1 | -80.7 | -80.4 | -80.8 | -80.8 | -80.3 | -79.1 |
| 2026-05-14 15:10 | GENERATOR | 30.8 | 31.3 | -79.8 | -79.6 | -79.9 | -79.3 | -80.1 | -80.6 | -80.3 | -81.0 | -80.7 | -80.5 | -79.7 | -79.5 |
| 2026-05-14 15:15 | GENERATOR | 30.9 | 31.6 | -79.3 | -79.7 | -79.5 | -79.3 | -80.0 | -80.8 | -80.0 | -81.0 | -80.8 | -80.3 | -79.7 | -79.8 |
| 2026-05-14 15:20 | GENERATOR | 30.6 | 31.8 | -79.1 | -79.7 | -79.0 | -79.5 | -80.2 | -80.9 | -79.9 | -81.0 | -80.1 | -79.8 | -79.3 | -80.3 |
| 2026-05-14 15:25 | GENERATOR | 31.1 | 32.0 | -79.5 | -80.1 | -78.8 | -79.8 | -80.7 | -80.6 | -79.7 | -80.2 | -79.6 | -79.7 | -80.1 | -79.7 |
| 2026-05-14 15:30 | GENERATOR | 30.7 | 32.2 | -79.8 | -80.4 | -79.1 | -80.1 | -80.9 | -79.9 | -80.0 | -80.0 | -79.8 | -79.8 | -80.3 | -79.2 |
| 2026-05-14 15:35 | GENERATOR | 30.8 | 32.6 | -79.7 | -80.1 | -79.1 | -79.6 | -80.5 | -79.5 | -80.5 | -79.6 | -79.9 | -80.1 | -80.5 | -78.9 |
| 2026-05-14 15:40 | GENERATOR | 30.9 | 32.9 | -79.3 | -79.8 | -79.2 | -79.4 | -80.3 | -79.3 | -80.4 | -79.3 | -80.3 | -80.4 | -80.2 | -78.6 |
| 2026-05-14 15:45 | GENERATOR | 30.8 | 33.1 | -78.8 | -79.5 | -79.2 | -78.9 | -79.6 | -79.1 | -79.8 | -79.6 | -80.2 | -80.3 | -79.5 | -78.6 |
| 2026-05-14 15:50 | GENERATOR | 30.7 | 33.3 | -78.0 | -79.0 | -79.0 | -78.2 | -79.1 | -79.3 | -79.0 | -79.7 | -80.1 | -80.0 | -79.1 | -78.5 |
| 2026-05-14 15:55 | GENERATOR | 30.5 | 33.4 | -77.8 | -78.5 | -78.5 | -77.9 | -78.5 | -79.3 | -78.5 | -79.5 | -79.6 | -79.4 | -78.9 | -78.7 |
| 2026-05-14 16:00 | UTILITY | 30.9 | 33.7 | -77.8 | -77.7 | -77.6 | -77.7 | -78.4 | -79.3 | -78.3 | -79.2 | -79.0 | -78.9 | -79.2 | -78.9 |
| 2026-05-14 16:05 | UTILITY | 30.7 | 33.3 | -77.8 | -77.5 | -77.1 | -77.6 | -78.3 | -78.6 | -78.1 | -78.4 | -79.0 | -78.6 | -79.2 | -78.9 |
| 2026-05-14 16:10 | UTILITY | 30.7 | 32.0 | -78.0 | -77.6 | -76.8 | -77.4 | -78.3 | -78.1 | -78.2 | -77.9 | -79.1 | -79.1 | -79.6 | -78.9 |
| 2026-05-14 16:15 | UTILITY | 30.8 | 30.9 | -78.0 | -78.0 | -77.0 | -78.0 | -78.7 | -77.5 | -78.7 | -77.8 | -79.5 | -79.6 | -79.2 | -78.5 |
| 2026-05-14 16:20 | UTILITY | 30.9 | 30.0 | -78.0 | -78.5 | -77.6 | -78.3 | -79.4 | -78.1 | -79.1 | -78.2 | -79.9 | -79.9 | -79.3 | -78.5 |
| 2026-05-14 16:25 | UTILITY | 30.9 | 29.0 | -77.8 | -78.6 | -77.9 | -78.4 | -79.4 | -78.4 | -78.8 | -78.7 | -79.8 | -80.0 | -79.1 | -78.7 |
| 2026-05-14 16:30 | UTILITY | 30.6 | 28.2 | -77.5 | -79.0 | -78.7 | -78.3 | -79.1 | -78.7 | -78.4 | -79.1 | -79.8 | -79.7 | -79.0 | -78.4 |
| 2026-05-14 16:35 | UTILITY | 30.8 | 27.5 | -78.1 | -78.9 | -78.9 | -78.3 | -78.8 | -79.2 | -78.2 | -79.6 | -79.6 | -79.6 | -79.6 | -78.8 |
| 2026-05-14 16:40 | UTILITY | 30.7 | 26.9 | -78.4 | -78.7 | -78.7 | -78.0 | -78.5 | -79.5 | -78.6 | -79.5 | -79.7 | -79.6 | -80.4 | -79.0 |
| 2026-05-14 16:45 | UTILITY | 30.5 | 26.4 | -78.8 | -78.6 | -78.2 | -78.0 | -78.9 | -79.6 | -79.0 | -79.1 | -80.3 | -80.0 | -80.6 | -79.6 |
| 2026-05-14 16:50 | UTILITY | 30.9 | 25.9 | -79.3 | -78.3 | -78.1 | -78.4 | -79.2 | -79.2 | -79.7 | -79.1 | -80.8 | -80.3 | -80.5 | -79.7 |

… (62 more rows and more columns in the original file)

## generator\_run\_log.csv

[Open the file](inputs/generator_run_log.csv) · CSV table, 2 KB

| date | start | reason | run\_min | avg\_kW\_on\_EP1 | peak\_kW | tank\_gal\_before | tank\_gal\_after | by | remarks |
|---|---|---|---|---|---|---|---|---|---|
| 2025-02-11 | 10:20 | FUEL DELIVERY |   |   |   | 83 | 171 | DH | 88 gal, Del Valle tkt 40718 |
| 2025-03-03 | 08:31 | Monthly test | 30 | 0.0 | 0.0 | 171 | 171 | DH | ok. No transfer |
| 2025-04-07 | 08:37 | Monthly test | 30 | 0.0 | 0.0 | 171 | 170 | DH | ok |
| 2025-05-05 | 08:33 | Monthly test | 30 | 0.0 | 0.0 | 170 | 170 | DH | ok |
| 2025-06-02 | 08:37 | Monthly test | 30 | 0.0 | 0.0 | 170 | 169 | DH | ok, battery 13.1 V |
| 2025-07-14 | 08:35 | Monthly test | 30 | 0.0 | 0.0 | 169 | 169 | DH | holiday wk, ran Mon 14th instead |
| 2025-08-04 | 08:31 | Monthly test | 30 | 0.0 | 0.0 | 169 | 168 | DH | ok. No transfer |
| 2025-09-01 | 08:36 | Monthly test | 30 | 0.0 | 0.0 | 168 | 168 | JB | ok. No transfer |
| 2025-10-06 | 08:33 | Monthly test | 30 | 0.0 | 0.0 | 168 | 167 | DH | ok, coolant topped |
| 2025-11-03 | 08:36 | Monthly test | 30 | 0.0 | 0.0 | 167 | 167 | DH | ok |
| 2025-12-01 | 08:34 | Monthly test | 30 | 0.0 | 0.0 | 167 | 167 | DH | ok |
| 2026-01-05 | 08:33 | Monthly test | 30 | 0.0 | 0.0 | 167 | 166 | DH | ok |
| 2026-01-24 | 21:40 | UTILITY LOSS (ice) | 680 | 22.7 | 37.9 | 166 | 140 | DH/OB | Back on utility 09:00 25 Jan. Hall got down to 17 C, outside -6. No issues. Notices sent by OB |
| 2026-02-02 | 08:30 | Monthly test | 30 | 0.0 | 0.0 | 140 | 139 | DH | ok, block heater on |
| 2026-03-02 | 08:32 | Monthly test | 30 | 0.0 | 0.0 | 139 | 139 | DH | ok. No transfer |
| 2026-04-06 | 08:30 | Monthly test | 30 | 0.0 | 0.0 | 139 | 138 | DH | ok, air filter changed |
| 2026-05-04 | 08:35 | Monthly test | 30 | 0.0 | 0.0 | 138 | 138 | DH | ok |
| 2026-05-14 | 13:10 | UTILITY LOSS (feeder fault) | 175 | 24.0 | 38.6 | 138 | 131 | DH | 12 s to pick up. Utility back 16:00, retransfer + cooldown 16:05 |
| 2026-06-01 | 08:30 | Monthly test | 30 | 0.0 | 0.0 | 131 | 130 | DH | ok |
| 2026-07-06 | 08:31 | Monthly test | 30 | 0.0 | 0.0 | 130 | 130 | DH | ok |
| 2026-08-03 | 08:38 | Monthly test | 30 | 0.0 | 0.0 | 130 | 130 | DH | ok. No transfer |
