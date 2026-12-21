# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dock\_Module\_Rule\_Load\_2026-06-08.xlsx

[Open the file](output/Dock_Module_Rule_Load_2026-06-08.xlsx) · Excel workbook, 14 KB

**Sheet: README**

| Dock Scheduling Module - Rule Load Workbook |   |   |
|---|---|---|
| Version 3.2 blank, prepared by M. Estrada, WMS Administration, 5 May 2026 |   |   |
| The module reads the five tabs after this one. Keep tab names, column headings and column order as they are. Start data in row 2. Do not merge cells. |   |   |
| Times are text in 24-hour form, hh:mm. Lengths are whole minutes. |   |   |
| Tab | Column | What goes in it |
| LOAD\_TYPES | TYPE\_CODE, DESCRIPTION | Already filled. Do not change the codes. |
| LOAD\_TYPES | CTN\_FROM, CTN\_TO | Carton range. Only for types split by carton count. Leave blank otherwise, or for no upper limit. |
| LOAD\_TYPES | SLOT\_MIN | Standard slot, not counting any meal break. |
| LOAD\_TYPES | MODE | LIVE or DROP |
| LOAD\_TYPES | CREWS | Crews needed |
| LOAD\_TYPES | FIRST\_START, LAST\_END | Earliest start and latest end of a regular booking for this type |
| LOAD\_TYPES | ALERT\_MIN | Minutes after free time starts at which the supervisor is warned. LIVE types only. |
| DOOR\_MATRIX | one column per type | Y if the type may be worked at that door, N if not. Every cell needs a Y or an N. |
| APPT\_TEMPLATE | SLOT\_ID | S01, S02 and so on, in order of start time |
| APPT\_TEMPLATE | DAYS | MF for Monday to Friday |
| APPT\_TEMPLATE | DOOR | Door ID as in DOOR\_MATRIX |
| APPT\_TEMPLATE | START, END | Clock times the door is taken. A block that crosses a meal break includes the break. |
| APPT\_TEMPLATE | TYPE\_CODE | A code from LOAD\_TYPES, or ANYVAN for a reserved van slot |
| APPT\_TEMPLATE | MODE, CREWS | As in LOAD\_TYPES. ANYVAN is LIVE. |
| APPT\_TEMPLATE | RESERVED | Y or N |
| PRIORITY\_RULES | SEQ | 1 is highest |
| PRIORITY\_RULES | CONDITION, TIE\_BREAK, NOTE | Plain text, 120 characters at most. TIE\_BREAK says who goes first among trucks in the same class. |
| EXCEPTION\_CODES | CODE | Up to 8 letters or digits. You choose them. The gate and office pick from this list. |
| EXCEPTION\_CODES | TRIGGER, ACTION | Plain text, 200 characters at most |
| EXCEPTION\_CODES | FROM\_MIN, TO\_MIN | Minutes from the appointment time when the trigger is a time window, early as a negative. Blank otherwise. |
| EXCEPTION\_CODES | OWNER | Role, not a person's name |
| EXCEPTION\_CODES | SOP\_RULE | Number of the matching business rule in the SOP |

**Sheet: LOAD\_TYPES**

| TYPE\_CODE | DESCRIPTION | CTN\_FROM | CTN\_TO | SLOT\_MIN | MODE | CREWS | FIRST\_START | LAST\_END | ALERT\_MIN |
|---|---|---|---|---|---|---|---|---|---|
| PLT | Full palletized van |   |   | 90 | LIVE | 1 | 06:30 | 18:30 | 90 |
| MIX | Mixed van, part palletized |   |   | 120 | LIVE | 1 | 06:30 | 18:30 | 90 |
| LTL | Less-than-truckload delivery |   |   | 60 | LIVE | 1 | 08:00 | 14:00 | 30 |
| FLT | Flatbed or step-deck |   |   | 90 | LIVE | 1 | 06:30 | 12:00 | 90 |
| HAZ | Placarded load |   |   | 120 | LIVE | 1 | 06:30 | 14:00 | 90 |
| FLRS | Floor-loaded container, small | 1 | 1000 | 180 | DROP | 2 | 06:30 | 22:30 |   |
| FLRL | Floor-loaded container, large | 1001 |   | 270 | DROP | 2 | 06:30 | 22:30 |   |

**Sheet: DOOR\_MATRIX**

| DOOR | PLT | MIX | LTL | FLT | HAZ | FLRS | FLRL |
|---|---|---|---|---|---|---|---|
| D01 | N | N | N | N | N | N | N |
| D02 | N | Y | Y | N | N | N | N |
| D03 | N | Y | Y | N | N | N | N |
| D04 | Y | Y | N | N | N | N | N |
| D05 | Y | Y | N | N | N | N | N |
| D06 | Y | Y | N | N | N | N | N |
| D07 | N | N | N | N | N | N | N |
| D08 | Y | Y | N | N | N | N | N |
| D09 | N | Y | Y | N | N | N | N |
| D10 | N | N | N | N | Y | N | N |
| D11 | N | N | N | N | N | Y | Y |
| D12 | N | N | N | N | N | Y | Y |
| YP1 | N | N | N | Y | N | N | N |
| YP2 | N | N | N | Y | N | N | N |

**Sheet: APPT\_TEMPLATE**

| SLOT\_ID | DAYS | DOOR | START | END | TYPE\_CODE | MODE | CREWS | RESERVED |
|---|---|---|---|---|---|---|---|---|
| S01 | MF | D09 | 06:30 | 08:30 | MIX | LIVE | 1 | N |
| S02 | MF | YP1 | 06:30 | 08:00 | FLT | LIVE | 1 | N |
| S03 | MF | YP2 | 06:30 | 08:00 | FLT | LIVE | 1 | N |
| S04 | MF | D05 | 07:00 | 08:30 | PLT | LIVE | 1 | N |
| S05 | MF | D06 | 07:00 | 08:30 | PLT | LIVE | 1 | N |
| S06 | MF | D10 | 07:00 | 09:00 | HAZ | LIVE | 1 | N |
| S07 | MF | D02 | 07:30 | 09:30 | MIX | LIVE | 1 | N |
| S08 | MF | D08 | 08:00 | 09:30 | PLT | LIVE | 1 | N |
| S09 | MF | YP1 | 08:00 | 09:30 | FLT | LIVE | 1 | N |
| S10 | MF | D04 | 08:30 | 10:00 | PLT | LIVE | 1 | N |
| S11 | MF | D06 | 08:30 | 10:30 | ANYVAN | LIVE | 1 | Y |
| S12 | MF | D05 | 09:00 | 10:30 | PLT | LIVE | 1 | N |
| S13 | MF | D03 | 09:30 | 10:30 | LTL | LIVE | 1 | N |
| S14 | MF | D09 | 09:30 | 10:30 | LTL | LIVE | 1 | N |
| S15 | MF | D12 | 09:30 | 13:00 | FLRS | DROP | 2 | N |
| S16 | MF | D02 | 11:00 | 12:00 | LTL | LIVE | 1 | N |
| S17 | MF | D03 | 11:00 | 12:00 | LTL | LIVE | 1 | N |
| S18 | MF | D10 | 11:00 | 13:00 | HAZ | LIVE | 1 | N |
| S19 | MF | D09 | 11:30 | 12:30 | LTL | LIVE | 1 | N |
| S20 | MF | D04 | 12:00 | 14:00 | ANYVAN | LIVE | 1 | Y |
| S21 | MF | D06 | 12:00 | 14:00 | MIX | LIVE | 1 | N |
| S22 | MF | D05 | 12:30 | 14:00 | PLT | LIVE | 1 | N |
| S23 | MF | D08 | 12:30 | 14:00 | PLT | LIVE | 1 | N |
| S24 | MF | D02 | 13:00 | 14:00 | LTL | LIVE | 1 | N |
| S25 | MF | D09 | 13:00 | 14:00 | LTL | LIVE | 1 | N |
| S26 | MF | D02 | 15:00 | 17:00 | MIX | LIVE | 1 | N |
| S27 | MF | D05 | 15:00 | 16:30 | PLT | LIVE | 1 | N |
| S28 | MF | D03 | 15:30 | 17:30 | MIX | LIVE | 1 | N |
| S29 | MF | D06 | 15:30 | 17:00 | PLT | LIVE | 1 | N |
| S30 | MF | D04 | 16:30 | 18:00 | PLT | LIVE | 1 | N |
| S31 | MF | D08 | 16:30 | 18:30 | ANYVAN | LIVE | 1 | Y |
| S32 | MF | D11 | 17:00 | 22:00 | FLRL | DROP | 2 | N |
| S33 | MF | D08 | 19:00 | 21:00 | ANYVAN | LIVE | 1 | Y |
| S34 | MF | D12 | 19:00 | 22:00 | FLRS | DROP | 2 | N |

**Sheet: PRIORITY\_RULES**

| SEQ | CONDITION | TIE\_BREAK | NOTE |
|---|---|---|---|
| 1 | Placarded load | Earlier appointment time, then earlier gate-in time | Worked at Door 10, 1st shift only. Does not bump a truck that is already docked. |
| 2 | Truck on time for its appointment (30 minutes before to 30 minutes after) | Earlier appointment time, then earlier gate-in time | A hot PO does not bump this truck. |
| 3 | Truck carrying a hot PO from the current inventory control list | Earlier gate-in time | Lists come out at 05:30 and 14:00. First claim on an open reserved slot. |
| 4 | Late truck (31 to 120 minutes after its appointment) | Earlier gate-in time | Needs an open reserved slot that day; otherwise it rebooks. |
| 5 | Truck without an appointment | Earlier gate-in time | Reserved slot only, after hot POs and late trucks; otherwise it books the next open slot and leaves. |

**Sheet: EXCEPTION\_CODES**

| CODE | TRIGGER | FROM\_MIN | TO\_MIN | ACTION | OWNER | SOP\_RULE |
|---|---|---|---|---|---|---|
| EARLY | Arrives more than 30 minutes before its appointment |   | -31 | Truck waits in the staging lane. Supervisor may take it early only if a suitable door and crew are idle and no on-time truck is waiting. | Receiving supervisor | BR-24 |
| LATE | Van or LTL truck arrives 31 to 120 minutes after its appointment | 31 | 120 | Slot is lost. Truck takes a reserved slot that day if one is open after hot POs; otherwise it rebooks. LTL is worked at Door 2, 3 or 9. | Receiving supervisor | BR-25 |
| LATEFLT | Flatbed or step-deck arrives 31 to 120 minutes after its appointment | 31 | 120 | Slot is lost. Use an open reserved slot's crew at a yard pad if the truck can be on the pad by 09:00; otherwise it rebooks. | Receiving supervisor | BR-29 |
| LATEHAZ | Placarded load arrives 31 to 120 minutes after its appointment, at or before 12:00 | 31 | 120 | Slot is lost. Use an open reserved slot's crew at Door 10 if the truck can be docked by 12:00; otherwise it rebooks and leaves. | Receiving supervisor | BR-29 |
| NOSHOW | Truck is more than 120 minutes late or never arrives | 121 |   | Record a no-show against the carrier. The carrier rebooks. | Receiving clerk | BR-26 |
| NOSHOW3 | Third no-show by the same carrier in a calendar month |   |   | Receiving clerk reports it to the Transportation Manager, who takes it up with the carrier. | Transportation Manager | BR-27 |
| NOAPPT | Truck other than a parcel carrier arrives without an appointment |   |   | Truck may have a reserved slot if one is open after hot POs and late trucks. Otherwise it books the next open slot and leaves. | Receiving supervisor | BR-28 |
| NOPO | No open PO matches the bill of lading |   |   | Keep the truck off the door. Receiving clerk contacts inventory control, who have 30 minutes to answer. No answer or no PO: refuse the load; the carrier rebooks. | Receiving clerk | BR-41 |
| MISLONG | Load is not what was booked and needs a longer slot than it has |   |   | Treat as a late truck. Receiving clerk corrects the load type and records the mismatch against the vendor. | Receiving supervisor | BR-44 |
| MISDROP | Load is not what was booked and should have been a drop |   |   | Ask the carrier to drop it. If the carrier cannot, the load rebooks. Receiving clerk records the mismatch against the vendor. | Receiving supervisor | BR-45 |
| MISOK | Load is not what was booked but fits the slot it has |   |   | Keep the slot. Work the load at a door allowed for its actual type. Receiving clerk records the mismatch against the vendor. | Receiving supervisor | BR-46 |
| HAZHRS | Placarded load arrives before 06:30 or after 12:00, too late to finish by 14:00 |   |   | Do not admit it to the yard. Carrier rebooks for the next receiving day. Guard tells the receiving supervisor and the EHS Coordinator. | Guard | BR-48 |
| WIND | Sustained wind of 25 mph or more on the yard anemometer |   |   | Stop unloading sheet goods and panels on the yard pads. Only the EHS Coordinator or the 1st-shift receiving supervisor restarts the work. | Receiving supervisor, 1st shift | BR-51 |

## WH-SOP-014\_RevC\_DRAFT\_Inbound\_Receiving.docx

[Open the file](output/WH-SOP-014_RevC_DRAFT_Inbound_Receiving.docx) · Word document, 57 KB

Hueco Ranch & Home Supply Co., El Paso Distribution Center

| **Document no.** | WH-SOP-014                               | **Revision**   | C (DRAFT)             |
|------------------|------------------------------------------|----------------|-----------------------|
| **Effective**    | 8 June 2026 (planned)                    | **Supersedes** | Rev B, 16 August 2021 |
| **Prepared by**  | Logistics Engineering (name to be added) | **Standard**   | DC-STD-001 Rev D      |

**Approval**

| **Name**         | **Title**                                       | **Signature** | **Date** |
|------------------|-------------------------------------------------|---------------|----------|
| Frank Banks      | Director, El Paso DC                            |               |          |
| Otis Pruitt      | Receiving Supervisor, 1st shift                 |               |          |
| Carmen Hussain   | Receiving Supervisor, 2nd shift                 |               |          |
| Winona Ward      | Transportation Manager                          |               |          |
| Christine Thomas | Inventory Control Manager                       |               |          |
| Luis Marquez     | Environmental Health & Safety (EHS) Coordinator |               |          |

#### 1. Purpose

This procedure sets one way to book, receive and release inbound trucks at the El Paso DC. It gives both shifts the same rules for appointments, doors, slot lengths and the order in which trucks are worked. The settings in the dock scheduling module follow the same rules.

#### 2. Scope

**Covered:** all inbound vendor freight arriving at the south dock, Doors 1 to 12, and the two yard pads. It applies to 1st shift (06:00 to 14:30) and 2nd shift (14:30 to 23:00), Monday to Friday.

**Not covered:** store returns and outbound freight, which use the north dock under WH-SOP-021. Parcel carriers are covered only by BR-01.

#### 3. Definitions

| **Term**                 | **Meaning**                                                                                               |
|--------------------------|-----------------------------------------------------------------------------------------------------------|
| **Appointment**          | A booked start time at the dock for one truck.                                                            |
| **Block**                | The time a dropped container holds a door and its crews.                                                  |
| **Crew**                 | The receivers assigned to one load. A floor-loaded container takes two crews.                             |
| **D01 to D12, YP1, YP2** | Door and yard pad codes in the module. D04 is Door 4. YP1 and YP2 are the yard pads.                      |
| **Docked**               | The dock restraint is engaged, or the truck is set on the pad.                                            |
| **Door time**            | The time from docked to released.                                                                         |
| **Drop**                 | The driver leaves the container in the drop row (16 spots) and goes. It is unloaded later.                |
| **Free time**            | The minutes a carrier waits or unloads before it can charge detention.                                    |
| **Gate in**              | The time the guard shack logs the truck in.                                                               |
| **Hot PO**               | A purchase order on the current inventory control list of urgent freight.                                 |
| **Last free day**        | The last calendar day a dropped container can stay before the carrier charges per diem.                   |
| **Live**                 | The driver stays while the truck is unloaded.                                                             |
| **Module**               | The dock scheduling module in the warehouse management system (WMS).                                      |
| **Placarded load**       | A load carrying hazard placards, such as farm chemicals.                                                  |
| **Receiving day**        | Monday to Friday.                                                                                         |
| **Released**             | The paperwork is signed and the restraint is released. The door is free.                                  |
| **Reserved slot**        | One of four daily van slots held for hot POs, late trucks and trucks without an appointment. Code ANYVAN. |
| **Slot**                 | The length of time a load type is given at a door.                                                        |
| **Staging lane**         | The waiting lane south of the dock, with room for eight trucks.                                           |

**Load type codes**

| **Code** | **Load**                                               | **Unloaded with**                                    |
|----------|--------------------------------------------------------|------------------------------------------------------|
| **PLT**  | Full palletized van                                    | Counterbalance lift truck (needs a 40,000 lb door)   |
| **MIX**  | Mixed van, part palletized, part loose cartons         | Electric pallet jack                                 |
| **LTL**  | Less-than-truckload delivery                           | Electric pallet jack                                 |
| **FLT**  | Flatbed or step-deck                                   | Rough-terrain lift, on a yard pad                    |
| **HAZ**  | Placarded load                                         | Counterbalance lift truck or pallet jack, at Door 10 |
| **FLRS** | Floor-loaded container, small: 1,000 cartons or fewer  | By hand, to the conveyor                             |
| **FLRL** | Floor-loaded container, large: more than 1,000 cartons | By hand, to the conveyor                             |

#### 4. Responsibilities

| **Role**                  | **Responsible for**                                                                                   |
|---------------------------|-------------------------------------------------------------------------------------------------------|
| **Guard**                 | Logs gate in, checks for placards, and directs each truck to the staging lane or drop row.            |
| **Receiving clerk**       | Confirms bookings, checks in drivers, matches POs, enters released times and keeps the receiving log. |
| **Receiving supervisor**  | Decides which truck is next, and assigns doors and crews by the rules in section 5.                   |
| **Receiver**              | Checks seals, secures the trailer, unloads, counts and signs for freight.                             |
| **Inventory control**     | Sends the hot PO list and answers PO questions from the receiving clerk.                              |
| **Transportation office** | Enters last free days, checks detention invoices and follows up no-shows with carriers.               |
| **EHS Coordinator**       | Is told of placarded loads turned away, and may restart work stopped for wind.                        |
| **WMS Administrator**     | Keeps the module settings in line with this procedure.                                                |
| **Logistics Engineering** | Reworks slot lengths and slot counts twice a year.                                                    |
| **Carriers and vendors**  | Book appointments and give complete booking details.                                                  |

#### 5. Business rules

The last column names the role that applies the rule. “Supervisor” means the receiving supervisor on shift.

##### 5.1 Booking

| **Rule**  | **Decision**                                                                                                                                   | **Applied by**        |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| **BR-01** | Every inbound truck must have an appointment, except parcel carriers. Parcel carriers use Door 1 at their standing 09:00 and 15:00 deliveries. | Receiving clerk       |
| **BR-02** | Carriers and vendors must book in the dock module’s web portal. The receiving clerk may enter a booking by hand only when the portal is down.  | Receiving clerk       |
| **BR-03** | A booking must be made by 12:00 on the receiving day before the appointment. The cut-off for a Monday appointment is 12:00 on Friday.          | Receiving clerk       |
| **BR-04** | The receiving clerk must not confirm a booking until it has every item listed for it in Table 1.                                               | Receiving clerk       |
| **BR-05** | The Transportation office must enter the last free day on every container booking.                                                             | Transportation office |

**Table 1. What a booking must have (BR-04)**

| **Booking**               | **Items needed**                                             |
|---------------------------|--------------------------------------------------------------|
| **Every booking**         | PO number(s), carrier, load type, pallet count, carton count |
| **Containers, also**      | Container number, seal number                                |
| **Placarded loads, also** | UN number, copy of the shipping paper                        |

##### 5.2 Slots, doors and crews

| **Rule**  | **Decision**                                                                                                                                                                                                   | **Applied by**    |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| **BR-06** | A floor-loaded container with 1,000 cartons or fewer must be booked as FLRS. One with more than 1,000 cartons must be booked as FLRL.                                                                          | Receiving clerk   |
| **BR-07** | Each load type must be given the standard slot in Table 2, the same length on both shifts.                                                                                                                     | Receiving clerk   |
| **BR-08** | A load type whose standard slot is longer than the live free time in the carrier’s contract must be booked as a drop. If the slot fits within the free time, it must be booked live. Table 2 gives the result. | Receiving clerk   |
| **BR-09** | A placarded load must never be dropped, whatever the slot and free time show.                                                                                                                                  | Receiving clerk   |
| **BR-10** | A load must be worked only at a door or pad listed for its type in Table 2. Door 10 is kept clear of everything except placarded loads. Door 7 is not a receiving door.                                        | Supervisor        |
| **BR-11** | A floor-loaded container must have two crews for its whole block. Every other load has one crew, including work on the yard pads.                                                                              | Supervisor        |
| **BR-12** | Receiving must have seven crews on 1st shift and five on 2nd shift. They must not be lent to putaway, except under BR-35.                                                                                      | Supervisor        |
| **BR-13** | A regular appointment must start and end inside the hours for its type in Table 2.                                                                                                                             | Receiving clerk   |
| **BR-14** | A live appointment must not run across a meal break, 10:30 to 11:00 or 18:30 to 19:00.                                                                                                                         | Receiving clerk   |
| **BR-15** | A container block may run across a meal break. When it does, 30 minutes must be added to the block.                                                                                                            | Supervisor        |
| **BR-16** | No appointment or container block may run across the shift change, 14:00 to 15:00.                                                                                                                             | Supervisor        |
| **BR-17** | No more than three trucks may have the same start time, reserved slots included. Container blocks do not count.                                                                                                | Receiving clerk   |
| **BR-18** | The slots offered each day, Monday to Friday, must be those in Appendix B.                                                                                                                                     | WMS Administrator |
| **BR-19** | The four reserved van slots in Appendix B must be held open. They are not offered for booking.                                                                                                                 | Receiving clerk   |
| **BR-20** | Dropped containers must be worked in order of last free day, earliest first.                                                                                                                                   | Supervisor        |
| **BR-21** | An FLRL container must be given an FLRL block. An FLRS container may be given either block.                                                                                                                    | Supervisor        |
| **BR-22** | A dropped container must be empty, and the drayage carrier told so, by the end of the last free day. Free days are calendar days.                                                                              | Receiving clerk   |

**Table 2. Slot, mode, crews and doors by load type**

| **Code** | **Slot (min)** | **Mode** | **Crews** | **Doors or pads**           | **Hours for regular appointments** |
|----------|----------------|----------|-----------|-----------------------------|------------------------------------|
| **PLT**  | 90             | Live     | 1         | Doors 4, 5, 6 or 8          | 06:30 to 18:30                     |
| **MIX**  | 120            | Live     | 1         | Doors 2, 3, 4, 5, 6, 8 or 9 | 06:30 to 18:30                     |
| **LTL**  | 60             | Live     | 1         | Doors 2, 3 or 9             | 08:00 to 14:00                     |
| **FLT**  | 90             | Live     | 1         | YP1 or YP2                  | 06:30 to 12:00                     |
| **HAZ**  | 120            | Live     | 1         | Door 10                     | 06:30 to 14:00                     |
| **FLRS** | 180            | Drop     | 2         | Doors 11 or 12              | 06:30 to 22:30                     |
| **FLRL** | 270            | Drop     | 2         | Doors 11 or 12              | 06:30 to 22:30                     |

Slot: 80th percentile of door time, rounded up to the next half hour. Source: receiving log, 16 March to 24 April 2026, 30 receiving days. Container slots do not include a meal break. Mode: slot compared with live free time in the 2026 carrier contracts, as of 28 April 2026 (60 minutes for LTL, 120 minutes for all others). Doors: sheet FAC-112, checked 20 April 2026. Appendix C has the figures.

##### 5.3 On arrival

| **Rule**  | **Decision**                                                                                                                                                                                                                                                      | **Applied by**                          |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| **BR-23** | A truck is on time from 30 minutes before to 30 minutes after its appointment. The slot must be held for the full 30 minutes after.                                                                                                                               | Guard                                   |
| **BR-24** | A truck more than 30 minutes early must wait in the staging lane. The supervisor may take it early only if a suitable door and crew are idle and no on-time truck is waiting.                                                                                     | Supervisor                              |
| **BR-25** | A truck 31 to 120 minutes late loses its slot. It must be given a reserved slot that day if one is open, otherwise it rebooks.                                                                                                                                    | Supervisor                              |
| **BR-26** | A truck more than 120 minutes late, or that never arrives, must be recorded as a no-show. The carrier rebooks.                                                                                                                                                    | Receiving clerk                         |
| **BR-27** | A carrier’s third no-show in a calendar month must be reported to the Transportation Manager, who takes it up with the carrier.                                                                                                                                   | Receiving clerk, Transportation Manager |
| **BR-28** | A truck without an appointment may have a reserved slot if one is open after hot POs and late trucks have been served. Otherwise it books the next open slot and leaves.                                                                                          | Supervisor                              |
| **BR-29** | A flatbed or placarded load that takes a reserved slot must use that slot’s crew at a yard pad or Door 10, and must finish inside the hours in Table 2. With the slots in Appendix B, a flatbed must be on the pad by 09:00 and a placarded load docked by 12:00. | Supervisor                              |
| **BR-30** | An LTL truck that takes a reserved slot must use that slot’s crew at Door 2, 3 or 9.                                                                                                                                                                              | Supervisor                              |

##### 5.4 Who goes next

| **Rule**  | **Decision**                                                                                                                                                                                                                                    | **Applied by** |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| **BR-31** | When a door and crew come free and more than one truck is waiting, the supervisor must take them in this order: (1) placarded loads; (2) trucks on time for their appointment; (3) hot POs; (4) late trucks; (5) trucks without an appointment. | Supervisor     |
| **BR-32** | Within a class, placarded loads and on-time trucks must go by appointment time, then gate-in time. Hot POs, late trucks and trucks without an appointment must go by gate-in time.                                                              | Supervisor     |
| **BR-33** | A hot PO is one on the inventory control list sent at 05:30 and 14:00. It must be given first claim on an open reserved slot.                                                                                                                   | Supervisor     |
| **BR-34** | A hot PO must not bump a truck that is docked or on time.                                                                                                                                                                                       | Supervisor     |
| **BR-35** | If no truck has claimed a reserved slot 60 minutes before it starts, the supervisor may give that crew to the next container or to putaway.                                                                                                     | Supervisor     |

##### 5.5 Times and detention

| **Rule**  | **Decision**                                                                                                                                                                          | **Applied by**                   |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| **BR-36** | Live free time starts at the later of gate in and appointment time. If the truck is more than 30 minutes late it starts when docked. If there is no appointment it starts at gate in. | Transportation office            |
| **BR-37** | The module must warn the supervisor 30 minutes before live free time runs out: 30 minutes after free time starts for LTL, 90 minutes after for every other live load.                 | WMS Administrator                |
| **BR-38** | Gate in, docked and released times must be entered as they happen: gate in by the guard, docked by the receiver, released by the receiving clerk.                                     | Guard, receiver, receiving clerk |
| **BR-39** | A truck’s papers must not be handed back until its released time has been entered.                                                                                                    | Receiving clerk                  |
| **BR-40** | A detention invoice may be paid only when the gate in, docked and released times and the appointment record support it.                                                               | Transportation office            |

##### 5.6 Load problems and safety stops

| **Rule**  | **Decision**                                                                                                                                                               | **Applied by**                         |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| **BR-41** | A truck with no matching open PO must stay off the door. Inventory control has 30 minutes to answer the receiving clerk.                                                   | Receiving clerk                        |
| **BR-42** | After 17:00 the receiving clerk must contact inventory control through its on-call phone.                                                                                  | Receiving clerk                        |
| **BR-43** | If there is no answer in 30 minutes, or no PO, the load must be refused and rebooked.                                                                                      | Receiving clerk                        |
| **BR-44** | A load that is not what was booked and needs a longer slot than it has must be treated as a late truck.                                                                    | Supervisor                             |
| **BR-45** | A load that is not what was booked and should have been a drop: the supervisor must ask the carrier to drop it. If the carrier cannot, the load rebooks.                   | Supervisor                             |
| **BR-46** | A load that is not what was booked but fits the slot it has keeps the slot. It must be worked at a door listed for its actual type.                                        | Supervisor                             |
| **BR-47** | Every load that is not what was booked must be recorded as a mismatch against the vendor.                                                                                  | Receiving clerk                        |
| **BR-48** | A placarded load must not be admitted to the yard outside 06:30 to 14:00, or when it cannot be finished by 14:00. With a 120-minute slot, that means no entry after 12:00. | Guard                                  |
| **BR-49** | A placarded load turned away at the gate must be rebooked for the next receiving day. The cut-off in BR-03 does not apply to it.                                           | Receiving clerk                        |
| **BR-50** | A placarded trailer must never be left unattended in the yard.                                                                                                             | Guard                                  |
| **BR-51** | Unloading of sheet goods and panels on the yard pads must stop at a sustained 25 mph on the yard anemometer.                                                               | Supervisor, 1st shift                  |
| **BR-52** | Only the EHS Coordinator or the 1st-shift receiving supervisor may restart work stopped for wind.                                                                          | EHS Coordinator; supervisor, 1st shift |

##### 5.7 Upkeep

| **Rule**  | **Decision**                                                                                                                                      | **Applied by**        |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| **BR-53** | Slot lengths and slot counts must be reworked every January and July from the latest six weeks of the receiving log, by the method in Appendix C. | Logistics Engineering |

#### 6. Procedure

##### 6.1 Booking

6.1.1 The carrier or vendor enters the booking in the web portal (BR-01, BR-02, BR-03).

6.1.2 The receiving clerk checks the booking against Table 1 (BR-04).

6.1.3 The receiving clerk checks that the load type code matches the load and carton count (BR-06).

6.1.4 The Transportation office enters the last free day on a container booking (BR-05).

6.1.5 The receiving clerk confirms a live load to an open slot for its type in Appendix B (BR-18).

6.1.6 The receiving clerk confirms a container to the drop row.

##### 6.2 Planning the shift

6.2.1 Inventory control sends the hot PO list (BR-33).

6.2.2 The receiving clerk marks the hot POs on the day’s bookings.

6.2.3 The receiving supervisor assigns a crew to each slot in Appendix B (BR-11, BR-12).

6.2.4 The receiving supervisor assigns a container to each container block (BR-20, BR-21).

6.2.5 The receiving supervisor decides the use of the crew for a reserved slot that nobody has claimed (BR-35).

##### 6.3 Arrival and check-in

6.3.1 The guard checks the truck for placards before opening the gate (BR-48).

6.3.2 The guard enters the gate-in time in the module (BR-38).

6.3.3 The guard compares the gate-in time with the appointment (BR-23).

6.3.4 The guard picks the matching code from section 7 if the truck is not on time or not booked.

6.3.5 The guard gives the driver a yard ticket.

6.3.6 The guard directs a container to the drop row and any other truck to the staging lane.

6.3.7 The driver checks in at the receiving office window with the bill of lading.

6.3.8 The receiving clerk matches the PO number on the bill of lading to an open PO (BR-41).

6.3.9 The receiving clerk compares the load on the bill of lading with the booking (BR-47).

##### 6.4 Door assignment

6.4.1 The receiving supervisor picks the next truck when a door and crew come free (BR-31, BR-32).

6.4.2 The receiving supervisor assigns the door or pad (BR-10).

6.4.3 The receiving clerk sends the driver to that door or pad.

6.4.4 The receiving supervisor calls for a container to be moved from the drop row to its door when its block starts.

##### 6.5 Seal check

6.5.1 For sealed trailers and containers, the receiver checks the seal number against the bill of lading.

6.5.2 The receiver then cuts the seal.

##### 6.6 Trailer securement

*Carried over word for word from Rev B, section 6.2.*

6.6.1 The driver backs to the door, sets the brakes and shuts off the engine.

6.6.2 The driver hands the keys to the receiving office. The keys stay on the office key board until release.

6.6.3 The receiver engages the dock restraint and confirms the inside light is green. If the restraint will not engage, the receiver chocks both rear wheels and tells the supervisor before anyone enters the trailer.

6.6.4 For a dropped trailer or container, the receiver also places a nose stand under the front and fits a glad-hand lock.

6.6.5 The receiver inspects the trailer floor before a lift truck enters.

6.6.6 Nobody stands on the yard pads within 20 feet of a flatbed while a lift truck is working it.

##### 6.7 Unloading and count

6.7.1 The receiver enters the docked time in the module (BR-38).

6.7.2 The receiver unloads the freight with the equipment listed for its type in section 3.

6.7.3 The receiver counts pallets or cartons.

6.7.4 The receiver notes shortages and damage on the bill of lading before signing.

6.7.5 The receiver signs the bill of lading.

##### 6.8 Release

6.8.1 The receiver leaves the trailer.

6.8.2 The receiver raises the leveler.

6.8.3 The receiver releases the restraint.

6.8.4 The receiver takes the signed papers to the receiving office.

6.8.5 The receiving clerk enters the released time in the module (BR-38).

6.8.6 The receiving clerk returns the keys and signed papers to the driver (BR-39).

6.8.7 The receiving clerk tells the drayage carrier when a dropped container is empty (BR-22).

##### 6.9 Detention invoices

6.9.1 The Transportation office checks the invoice against the gate-in, docked and released times and the appointment record (BR-40, BR-36).

6.9.2 The Transportation office pays or disputes the invoice.

#### 7. Exceptions

The guard shack and receiving office pick the code from this list in the module. The codes and wording match the module settings. Minutes are counted from the appointment time.

| **Code**    | **What happened**                                                                  | **What to do**                                                                                                                                                    | **Owner**              | **Rule** |
|-------------|------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|----------|
| **EARLY**   | Arrives more than 30 minutes before its appointment                                | Truck waits in the staging lane. Supervisor may take it early only if a suitable door and crew are idle and no on-time truck is waiting.                          | Supervisor             | BR-24    |
| **LATE**    | Van or LTL truck arrives 31 to 120 minutes after its appointment                   | Slot is lost. Truck takes a reserved slot that day if one is open after hot POs; otherwise it rebooks. LTL is worked at Door 2, 3 or 9.                           | Supervisor             | BR-25    |
| **LATEFLT** | Flatbed or step-deck arrives 31 to 120 minutes after its appointment               | Slot is lost. Use an open reserved slot's crew at a yard pad if the truck can be on the pad by 09:00; otherwise it rebooks.                                       | Supervisor             | BR-29    |
| **LATEHAZ** | Placarded load arrives 31 to 120 minutes after its appointment, at or before 12:00 | Slot is lost. Use an open reserved slot's crew at Door 10 if the truck can be docked by 12:00; otherwise it rebooks and leaves.                                   | Supervisor             | BR-29    |
| **NOSHOW**  | Truck is more than 120 minutes late or never arrives                               | Record a no-show against the carrier. The carrier rebooks.                                                                                                        | Receiving clerk        | BR-26    |
| **NOSHOW3** | Third no-show by the same carrier in a calendar month                              | Receiving clerk reports it to the Transportation Manager, who takes it up with the carrier.                                                                       | Transportation Manager | BR-27    |
| **NOAPPT**  | Truck other than a parcel carrier arrives without an appointment                   | Truck may have a reserved slot if one is open after hot POs and late trucks. Otherwise it books the next open slot and leaves.                                    | Supervisor             | BR-28    |
| **NOPO**    | No open PO matches the bill of lading                                              | Keep the truck off the door. Receiving clerk contacts inventory control, who have 30 minutes to answer. No answer or no PO: refuse the load; the carrier rebooks. | Receiving clerk        | BR-41    |
| **MISLONG** | Load is not what was booked and needs a longer slot than it has                    | Treat as a late truck. Receiving clerk corrects the load type and records the mismatch against the vendor.                                                        | Supervisor             | BR-44    |
| **MISDROP** | Load is not what was booked and should have been a drop                            | Ask the carrier to drop it. If the carrier cannot, the load rebooks. Receiving clerk records the mismatch against the vendor.                                     | Supervisor             | BR-45    |
| **MISOK**   | Load is not what was booked but fits the slot it has                               | Keep the slot. Work the load at a door allowed for its actual type. Receiving clerk records the mismatch against the vendor.                                      | Supervisor             | BR-46    |
| **HAZHRS**  | Placarded load arrives before 06:30 or after 12:00, too late to finish by 14:00    | Do not admit it to the yard. Carrier rebooks for the next receiving day. Guard tells the receiving supervisor and the EHS Coordinator.                            | Guard                  | BR-48    |
| **WIND**    | Sustained wind of 25 mph or more on the yard anemometer                            | Stop unloading sheet goods and panels on the yard pads. Only the EHS Coordinator or the 1st-shift receiving supervisor restarts the work.                         | Supervisor, 1st shift  | BR-51    |

If the web portal is down, the receiving clerk enters bookings by hand under BR-02.

#### 8. Records

| **Record**                                                                                       | **Where kept**    | **How long** |
|--------------------------------------------------------------------------------------------------|-------------------|--------------|
| Receiving log, with gate in, docked and released times                                           | Dock module (WMS) | Two years    |
| Signed bills of lading                                                                           | Receiving office  | Two years    |
| Appointment records, with booking details, shipping paper copies, exception codes and mismatches | Dock module (WMS) | Two years    |

#### 9. Revision history

| **Rev** | **Date**              | **Main changes**                                                                                                                                                                                                                                                     |
|---------|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A**   | 5 March 2018          | First issue                                                                                                                                                                                                                                                          |
| **B**   | 16 August 2021        | Yard pads added. Securement steps in 6.2 rewritten after EHS review.                                                                                                                                                                                                 |
| **C**   | 8 June 2026 (planned) | Appointments required. One set of rules for both shifts: slot lengths, live or drop, doors, order of work, late and unbooked trucks, detention times. Daily appointment template and dock chart added. Rewritten to DC-STD-001. Securement steps unchanged, now 6.6. |

#### Appendix A. Dock chart

**1. Which door, and for how long**

| **Load**                                     | **Door**                  | **Time at door**  | **Live or drop** | **Appointments run**        |
|----------------------------------------------|---------------------------|-------------------|------------------|-----------------------------|
| **Full palletized van** (PLT)                | **4, 5, 6 or 8**          | **90 min**        | Live             | 06:30 to 18:30              |
| **Mixed van** (MIX)                          | **2, 3, 4, 5, 6, 8 or 9** | **120 min**       | Live             | 06:30 to 18:30              |
| **LTL delivery** (LTL)                       | **2, 3 or 9**             | **60 min**        | Live             | 08:00 to 14:00              |
| **Flatbed or step-deck** (FLT)               | **Yard pad YP1 or YP2**   | **90 min**        | Live             | 06:30 to 12:00              |
| **Placarded load** (HAZ)                     | **10**                    | **120 min**       | Live             | 06:30 to 14:00              |
| **Container, 1,000 cartons or fewer** (FLRS) | **11 or 12**              | **180 min** \*    | Drop only        | 06:30 to 22:30              |
| **Container, over 1,000 cartons** (FLRL)     | **11 or 12**              | **270 min** \*    | Drop only        | 06:30 to 22:30              |
| **Parcel carriers**                          | **1**                     | Standing delivery | Live             | 09:00 and 15:00, no booking |

\* Add 30 minutes if the block crosses the meal break, 10:30 to 11:00 or 18:30 to 19:00. Door 10 stays clear of everything but placarded loads. Door 7 is not a receiving door.

**2. When the truck arrives**

| **Truck is…**                              | **Example: 09:00 appointment** | **What to do**                                                                                                                    |
|--------------------------------------------|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| **Early**, by more than 30 min             | Before 08:30                   | Wait in the staging lane. Supervisor may take it early only if a suitable door and crew are idle and no on-time truck is waiting. |

… (the rest is in the original file)
