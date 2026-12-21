# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MOP\_BB-26-118\_Sable\_Creek.docx

[Open the file](output/MOP_BB-26-118_Sable_Creek.docx) · Word document, 410 KB

| **Job**   | **Revision**    | **Date**         | **Standard**     |
|-----------|-----------------|------------------|------------------|
| BB-26-118 | 0, for approval | October 14, 2026 | BB-OPS-014 Rev 6 |

#### 1 Job summary

**Scope.** Put a 48 V DC plant and battery in a new rack, RR-02. Put a Norvane OX-308 OLT in existing rack RR-01. Connect power, ground, alarms, 12 PON feeders and two 10G uplinks. Pass city final by noon Friday, October 30. Building migrations start Tuesday, November 3 and are not part of this MOP.

**Site.** Sable Creek Apartments, Building C (Clubhouse), room C-104, 7410 Sable Creek Lane, Dallas 75231. Park at the side door on the east lot. Crew access is from 7:00 a.m. with the side door key. Everything now running in RR-01 stays in service.

**Permit.** 2609141062, issued October 8, 2026, approved with conditions. Expires April 6, 2027.

##### What goes in

| **Item**             | **Settled value**                                                                            |
|----------------------|----------------------------------------------------------------------------------------------|
| **Design load**      | 564 W (OLT with four XP-8 cards). Day-one load is 372 W maximum.                             |
| **DC plant**         | CS48-3 shelf with **2 rectifiers** (N+1) and 1 slot blank, on 240 V. RR-02, **RU 20-21**.    |
| **Battery**          | **One string of 4 x FT12-155** in a TK-23 tray. RR-02, **RU 1-8**. Rack ground bar at RU 10. |
| **OLT**              | OX-308 in RR-01, **RU 24-26**. Leave RU 23 and RU 27 open.                                   |
| **Feeds A and B**    | **20 A** breakers. **8 AWG**, separate blue and black for each feed, 24 ft.                  |
| **Battery circuit**  | **60 A** breaker, **4 AWG**, 8 ft.                                                           |
| **DC return ground** | One only: return bar to PBB, **4 AWG green**, 12 ft.                                         |
| **PON**              | 12 feeders, six on each line card. N1 optics. **5 dB attenuator on F12 only.**               |
| **Uplinks**          | Slot 1 X1 to ER-1 xe-0/0/2. Slot 2 X1 to ER-1 xe-0/0/3. 10G SR on OM4.                       |

##### The week

[TABLE]

**There is no spare day.** Inspections are booked one business day ahead, and the battery needs 24 hours on charge before the OLT can be powered. If any inspection or the charge slips, call Roger at once and use the table in section 8.2. The crew splits on Thursday because one person cannot work Thursday afternoon, the midnight window and the Friday inspection and still get 10 hours off (BB-OPS-014 section 6).

##### People

| **Name**            | **Role**                                                    | **Phone**    |
|---------------------|-------------------------------------------------------------|--------------|
| James Gonzales      | Lead installer. Meets the inspector, starts up the plant    | 214-555-0163 |
| Lucas Coleman       | Installer. Does the uplink window                           | 214-555-0164 |
| Roger Henry         | Senior headend technician. Call for any failed hold or test | 214-555-0158 |
| Brittany Weber      | Operations manager                                          | 214-555-0151 |
| Maria Rice          | Network desk, 24 hours. Does all configuration              | 214-555-0170 |
| Otis Parker         | Warehouse, battery delivery                                 | 214-555-0155 |
| Matthew Clark       | Master electrician, Pecan Branch Electric                   | 214-555-0136 |
| Lorraine Whitfield  | Property manager, office Mon-Fri 9-6                        | 214-555-0148 |
| Lone Star Slab Scan | Dispatch. Booking LS-3307, Mon 10/26, 8:00 a.m.             | 214-555-0182 |

##### Reference documents

Keep the first five on site with the permit card (permit condition 1).

| **Short name** | **Document**                                                                |
|----------------|-----------------------------------------------------------------------------|
| Permit         | City of Dallas permit 2609141062, issued 10/08/2026                         |
| T-101          | Telecom Room C-104, sheet T-101, rev 1, 09/28/2026                          |
| Norvane        | OX-308 Hardware Installation Guide, NV-HIG-308 Rev F, March 2026            |
| Corwell        | CS48-3 Installation and Operation Manual, CW-1148-IM Issue 4, November 2025 |
| Ironmark       | FT12 Series battery manual, IM-FT12-07, July 2025                           |
| Standard       | BB-OPS-014 Rev 6, March 16, 2026                                            |
| Survey         | Site survey BB-26-118, L. Coleman, 10/01/2026                               |

#### 2 Requirements

| **Requirement**                | **Value for this job**                                                                                          | **Source and section**                         |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| **Existing services in RR-01** | Stay in operation during the work                                                                               | T-101 note 1                                   |
| **Line-voltage work**          | Pecan Branch Electric only                                                                                      | Permit 2                                       |
| **Slab scan**                  | Tendons marked within 24 in. of each anchor. Holes at least 3 in. from a tendon                                 | Permit 3                                       |
| **RR-02 anchors**              | Four 3/8 x 3 in. wedge anchors, 2 in. embedment, 25 ft-lb                                                       | Permit 4, T-101 detail 2                       |
| **If a tendon is in the way**  | Shift RR-02 up to 4 in. east or west. No more                                                                   | T-101 detail 2                                 |
| **Firestop**                   | Listed 1-hour system, number posted, open to view until inspection 1 passes                                     | Permit 5, T-101 note 9                         |
| **Frame grounds**              | RR-02, tray, shelf and OLT bonded with copper, 6 AWG or larger                                                  | Permit 6, Corwell 4, Norvane table 5           |
| **DC return ground**           | One point only. No smaller than the largest DC conductor and never under 4 AWG. **4 AWG here**                  | Permit 7                                       |
| **Ventilation**                | 126 CFM (126 sq ft x 1 CFM), all the time, no thermostat or wall switch, running before batteries enter         | Permit 8                                       |
| **Clear space**                | 36 in. in front of and 24 in. behind each rack. Nothing stored there                                            | Permit 9, T-101 note 4                         |
| **Abandoned cable**            | 3 x 25-pair Cat 3 and 2 x RG-59 removed                                                                         | Permit 10, Survey                              |
| **Signs**                      | Battery sign outside the C-104 door with 214-555-0170. "BATTERY DISCONNECT 48 V DC" at the battery breaker      | Permit 11, Standard 6                          |
| **Torque record**              | Written record on site for inspections 2 and 3, made with a calibrated tool                                     | Permit 12                                      |
| **Energizing**                 | No AC, no DC and one battery link left out until inspection 2 passes                                            | Permit 13                                      |
| **Noise**                      | Drilling and hammering 7:00 a.m.-7:00 p.m. Monday to Friday                                                     | Permit 14                                      |
| **Inspection calls**           | By 3:00 p.m. for the next business day. Inspector comes 8:00 a.m.-noon                                          | Permit, Required inspections                   |
| **Battery reserve**            | 8 h at 564 W x 1.25 aging, to 1.75 V per cell, one string, smallest battery that works                          | Standard 3                                     |
| **Recharge and rectifiers**    | 24 h recharge at design load. N+1                                                                               | Standard 3, Corwell 3                          |
| **Initial charge**             | 2.35 V per cell for 24 h with the load off. Record kept for warranty                                            | Ironmark 5                                     |
| **Feed breakers**              | At least 125 % of feed current, 30 A maximum                                                                    | Standard 2, Norvane tables 3-4                 |
| **Voltage drop**               | Feed loop 0.5 V maximum. Battery loop 0.25 V maximum                                                            | Standard 2                                     |
| **Space around equipment**     | OLT: 1 RU open above and below. Shelf: 1 RU open above, 2 RU or more above the battery tray, bottom at RU 11-24 | Norvane table 1, Corwell table 1, T-101 note 3 |
| **Power and fiber**            | Opposite sides of the ladder rack                                                                               | T-101 note 10                                  |
| **PON loss**                   | 14 to 29 dB with 0.5 dB for the jumper. Attenuator: lowest value giving 1 dB margin                             | Norvane table 7, Standard 5                    |
| **Feeder ports**               | Two-feeder buildings split across cards. Fill from port 1. Cards balanced                                       | Standard 5                                     |
| **Live router work**           | 12:00-5:00 a.m. with the network desk on the phone                                                              | Standard 6                                     |
| **Crew hours**                 | 12 h in a day at most. 10 h off before a shift                                                                  | Standard 6                                     |

##### Where the documents differ

The strictest one governs (Standard section 1).

| **Item**               | **What they say**                                                               | **Use**                                                         |
|------------------------|---------------------------------------------------------------------------------|-----------------------------------------------------------------|
| **DC return ground**   | Corwell 4: 6 AWG minimum. Permit 7: not under 4 AWG or the largest DC conductor | 4 AWG (Permit)                                                  |
| **Clear space at OLT** | Norvane table 1: 30 in. front, 12 in. rear. T-101 note 4: 36 in. and 24 in.     | 36 in. and 24 in. (T-101)                                       |
| **Anchor hole depth**  | Permit 3: 2-1/2 in. maximum. T-101 detail 2: 2-1/4 in.                          | 2-1/4 in. (T-101), never past 2-1/2 in.                         |
| **Charge current**     | Ironmark 5: 15.5 A recommended, 31 A maximum                                    | 15.5 A (Standard 3)                                             |
| **Feed cable size**    | 10 AWG carries the current, but drops 0.72 V. Standard 2 allows 0.5 V           | 8 AWG (Standard). It is also the largest the OLT terminal takes |

#### 3 Sizing

##### 3.1 Design load and feeds

| **Step**                  | **Arithmetic**                                                    | **Result**                       |
|---------------------------|-------------------------------------------------------------------|----------------------------------|
| **Design load**           | 64 W chassis + 2 x 58 W control + 4 x 96 W XP-8 (Norvane table 4) | **564 W**                        |
| **Feed current**          | 564 W / 40.0 V                                                    | **14.1 A**                       |
| **Feed breaker**          | 14.1 A x 1.25 = 17.6 A. Next size up, and under the 30 A limit    | **20 A, each feed**              |
| **Drop on 10 AWG**        | 11.1 x 14.1 x 48 ft / 10,380                                      | 0.72 V. Fails                    |
| **Drop on 8 AWG**         | 11.1 x 14.1 x 48 ft / 16,510                                      | **0.46 V. Passes** (0.5 V)       |
| **OLT voltage at cutoff** | 42.0 V less 0.49 V cable drop at 13.4 A, all load on one feed     | 41.5 V. Above the 40.0 V minimum |

##### 3.2 Battery

| **Step**                 | **Arithmetic**                                                                                | **Result**                             |
|--------------------------|-----------------------------------------------------------------------------------------------|----------------------------------------|
| **Load per cell**        | 564 W x 1.25 / 24 cells                                                                       | **29.4 W per cell**                    |
| **8 h rating to 1.75 V** | FT12-105: 25.0 W, too small. FT12-155: 36.9 W (Ironmark table 2)                              | **FT12-155, one string**               |
| **Temperature**          | Room holds 72-75 °F                                                                           | No correction                          |
| **Weight**               | 4 x 117 lb = 468 lb on a tray rated 600 lb. With the tray, 506 lb in a 1,200 lb rack          | Passes                                 |
| **Breaker**              | Larger of 564 W / 42.0 V = 13.4 A and the 15.5 A charge limit. 15.5 x 1.25 = 19.4 A           | **60 A**, the smallest battery breaker |
| **Cable**                | 60 A breaker takes 4 to 2 AWG. 4 AWG carries 85 A. Drop 11.1 x 15.5 x 16 ft / 41,740 = 0.07 V | **4 AWG**                              |

##### 3.3 Rectifiers and AC

| **Step**             | **Arithmetic**                                                                    | **Result**                      |
|----------------------|-----------------------------------------------------------------------------------|---------------------------------|
| **Float voltage**    | 24 cells x 2.25 V                                                                 | 54.0 V                          |
| **Load current**     | 564 W / 54.0 V                                                                    | 10.4 A                          |
| **Recharge current** | 1.15 x 155 Ah / 24 h                                                              | 7.4 A                           |
| **Rectifiers**       | 17.9 A / 22.2 A = 0.81, so N = 1. Add one                                         | **2 x R1200**, blank in slot 3  |
| **AC current**       | 2 x 5.3 A at 240 V = 10.6 A. With a third rectifier later, 15.9 A x 1.25 = 19.9 A | **2-pole 30 A, 240 V** has room |

##### 3.4 Room heat and ventilation

| **Step**        | **Arithmetic**                                                           | **Result**           |
|-----------------|--------------------------------------------------------------------------|----------------------|
| **Heat**        | 1,350 W existing + 564 W OLT + 36 W rectifier loss = 1,950 W x 3.412     | 6,653 BTU/h          |
| **Cooling**     | MS-1 is 12,000 BTU/h. During recharge heat rises to about 6,840 BTU/h    | Passes, 55-57 % used |
| **Ventilation** | 14 ft x 9 ft = 126 sq ft x 1 CFM = 126 CFM needed. EF-1 measured 142 CFM | Passes by 16 CFM     |

The fan passes only if it runs all the time. On October 1 it was off, because its thermostat was set to 85 °F. Measure it again after Matt's change (step 1.12).

#### 4 Layouts and maps

##### 4.1 Rack positions

(picture: Figure 1. Rack positions, front view. RU counted from the bottom. Racks not to the same scale.)

**Figure 1. Rack positions, front view. RU counted from the bottom. Racks not to the same scale.**

##### 4.2 Power and ground connections

(picture: Figure 2. Power and ground one-line)

**Figure 2. Power and ground one-line**

**Two positions on the shelf are marked B1.** One is BATTERY B1 (60 A, cable C5). The other is LOAD BUS B, B1 (20 A, cable C3). Read the group heading before you land a cable or touch a breaker. This MOP always says BATTERY B1 or BUS B-B1.

The names in the From and To columns are the label text. At each end, the label shows the far end plus the cable number.

[TABLE]

- **Routes.** C1-C4: south side of the ladder rack, then down the right side of RR-01. G1 and G2: ladder rack, then down the north wall. C5, C6, G3, G4, G5: in the rack.

- **PBB** has 5 open two-hole positions. This job uses 2. RR-01 ground bar has 4 open. This job uses 1. One lug per position.

- **Note on G4.** Ironmark gives no torque for the tray ground point. Use the value on the tray kit sheet if there is one. If not, use 50 in-lb, which is Corwell's value for the same 1/4 in. two-hole connection. Write which one you used on sheet A.

- **Battery blocks** are numbered 1 to 4 from left to right, facing the front. The middle link is between blocks 2 and 3.

##### 4.3 OLT cards, PON ports and uplinks

(picture: Figure 3. OX-308 front view with this job's connections)

**Figure 3. OX-308 front view with this job's connections**

| **OLT port** | **Feeder** | **Building**     | **Panel port** | **Survey loss, dB** | **Attenuator** | **Loss with jumper, dB** | **Nearest limit**              |
|--------------|------------|------------------|----------------|---------------------|----------------|--------------------------|--------------------------------|
| **3/1**      | F01        | 1                | FDP-1 / 1      | 18.9                | none           | 19.4                     | 5.4 dB above the 14 dB minimum |
| **3/2**      | F03        | 3, units 301-318 | FDP-1 / 3      | 19.0                | none           | 19.5                     | 5.5 dB above the 14 dB minimum |
| **3/3**      | F05        | 4, units 401-418 | FDP-1 / 5      | 19.6                | none           | 20.1                     | 6.1 dB above the 14 dB minimum |
| **3/4**      | F07        | 5                | FDP-1 / 7      | 20.1                | none           | 20.6                     | 6.6 dB above the 14 dB minimum |
| **3/5**      | F09        | 6, units 619-636 | FDP-1 / 9      | 20.4                | none           | 20.9                     | 6.9 dB above the 14 dB minimum |
| **3/6**      | F11        | 8                | FDP-1 / 11     | 21.3                | none           | 21.8                     | 7.2 dB below the 29 dB maximum |
| **4/1**      | F02        | 2                | FDP-1 / 2      | 19.2                | none           | 19.7                     | 5.7 dB above the 14 dB minimum |
| **4/2**      | F04        | 3, units 319-336 | FDP-1 / 4      | 19.1                | none           | 19.6                     | 5.6 dB above the 14 dB minimum |
| **4/3**      | F06        | 4, units 419-436 | FDP-1 / 6      | 19.5                | none           | 20.0                     | 6.0 dB above the 14 dB minimum |
| **4/4**      | F08        | 6, units 601-618 | FDP-1 / 8      | 20.4                | none           | 20.9                     | 6.9 dB above the 14 dB minimum |
| **4/5**      | F10        | 7                | FDP-1 / 10     | 20.9                | none           | 21.4                     | 7.4 dB above the 14 dB minimum |
| **4/6**      | F12        | C, clubhouse     | FDP-1 / 12     | 10.2                | **5 dB**       | **15.7**                 | 1.7 dB above the 14 dB minimum |

- **F12.** 10.2 + 0.5 = 10.7 dB, below the 14 dB minimum. A 3 dB attenuator gives 13.7 dB and still fails. 5 dB gives 15.7 dB. Fit FA-A05 at FDP-1 port 12, between the panel and the jumper. The survey loss is to the farthest outlet. Closer ones may be a little lower, and the 1.7 dB of margin allows for that.

- **Jumpers.** FJ-AU03, SC/APC at the panel and SC/UPC at the OLT, 3 m. Never mate APC (green) to UPC (blue).

- **Ports 7 and 8** on both cards stay empty with dust caps on. Blanks stay in slots 5 and 6.

| **Uplink** | **OLT end**           | **ER-1 end** | **Optic, both ends** | **Jumper**           |
|------------|-----------------------|--------------|----------------------|----------------------|
| **U1**     | Slot 1 CSM-2, port X1 | xe-0/0/2     | SFP-10G-SR           | FJ-LM03, OM4 LC, 3 m |
| **U2**     | Slot 2 CSM-2, port X1 | xe-0/0/3     | SFP-10G-SR           | FJ-LM03, OM4 LC, 3 m |

##### 4.4 Alarm wiring

Cable AL1: one Cat 6 riser, 24 ft, north side of the ladder rack. TB2 at RR-02 RU 20 to the ALM jack, slot 1 CSM-2, RR-01 RU 24. Screw clamps at TB2, 4 in-lb, no lug. RJ-45 wired T568B at the OLT.

| **Alarm**           | **Relay** | **TB2, C contact** | **TB2, NC contact** | **ALM input** | **RJ-45 pins** | **T568B pair (C / NC)** |
|---------------------|-----------|--------------------|---------------------|---------------|----------------|-------------------------|
| **AC power fail**   | K1        | 2                  | 3                   | ALM 1         | 1 / 2          | white-orange / orange   |
| **Rectifier**       | K2        | 5                  | 6                   | ALM 2         | 3 / 6          | white-green / green     |
| **Battery**         | K3        | 8                  | 9                   | ALM 3         | 4 / 5          | blue / white-blue       |
| **DC distribution** | K4        | 11                 | 12                  | ALM 4         | 7 / 8          | white-brown / brown     |

**Use C and NC, not NO.** The relays are held energized when all is well and drop out on alarm (Corwell section 5), so NC is open in normal running and closes on alarm. That matches the OLT factory setting, open = normal and closed = alarm (Norvane section 6). Leave TB2-1, 4, 7 and 10 empty. Put no voltage on these wires.

##### 4.5 Controller settings

| **Menu** | **Setting**                | **Factory** | **Set to**    | **Why**          |
|----------|----------------------------|-------------|---------------|------------------|
| **1.1**  | Float voltage              | 54.5 V      | **54.0 V**    | 24 x 2.25 V      |
| **1.2**  | Temperature compensation   | 0 mV/°C     | **−72 mV/°C** | 24 x −3 mV       |
| **1.3**  | Boost voltage              | 56.0 V      | **56.4 V**    | 24 x 2.35 V      |
| **1.4**  | Boost time                 | 8 h         | **24 h**      | Ironmark table 5 |
| **1.5**  | Charge current limit       | 10.0 A      | **15.5 A**    | 10 % of 155 Ah   |
| **2.1**  | LVD open                   | 43.2 V      | **42.0 V**    | 24 x 1.75 V      |
| **2.2**  | LVD close                  | 51.0 V      | 51.0 V        | Leave            |
| **3.1**  | High voltage alarm         | 57.5 V      | 57.5 V        | Leave            |
| **3.2**  | Battery on discharge alarm | 50.0 V      | 50.0 V        | Leave            |
| **4.1**  | Battery capacity           | 100 Ah      | **155 Ah**    | Installed        |
| **4.2**  | Number of strings          | 1           | 1             | Installed        |

With temperature compensation on, float will read a little over 54.0 V in a cool room. Expect about 54.2 V with the battery at 72 °F and 54.1 V at 75 °F.

#### 5 Before the job

##### 5.1 Calls and notices

| **By**        | **Who**      | **Action**                                                                                                                                                                                                                                                                              | **Done** |
|---------------|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| **Tue 10/20** | Otis         | Confirm the TK-23 tray (PO 4471, due 10/19) and SR optics (PO 4468, due 10/20) are in. Tell Roger either way.                                                                                                                                                                           |          |
| **Thu 10/22** | James        | Text Lorraine (section 5.2). She needs 3 business days for a resident notice. Ask for a second side door key or approval for a lockbox. We have one key, and Lucas and James both need it on Friday. Ask also for access to C-105 (panel LP-1) all week, including the midnight window. |          |
| **Thu 10/22** | Roger        | If the tray or optics are still missing, get Brittany's decision on the fallback in section 5.3.                                                                                                                                                                                        |          |
| **Fri 10/23** | James        | Send section 5.5 to Matt and confirm 8:00 a.m. Monday. Confirm booking LS-3307 with Lone Star.                                                                                                                                                                                          |          |
| **Fri 10/23** | James        | Book the battery truck with Otis for **Tue 10/27, 12:30 p.m.** He needs a day's notice. Nothing comes earlier than that without James's call.                                                                                                                                           |          |
| **Fri 10/23** | James        | Find out how to call in inspections (phone line or online account). The permit does not say. Have the login or number ready for Monday.                                                                                                                                                 |          |
| **Fri 10/23** | James, Maria | Confirm Maria is on the desk for Fri 10/30, 12:00-5:00 a.m., and has both router ports and the OLT configuration ready.                                                                                                                                                                 |          |
| **Fri 10/23** | Lucas        | Pack the airflow meter used on the 10/01 survey. It is not truck stock. Print the permit, T-101, the three manuals and this MOP.                                                                                                                                                        |          |

##### 5.2 Text for Lorraine

"Lorraine, Blackland will be working in the clubhouse telecom room after hours on Thursday, October 29 from 11:30 p.m. to no later than 5:00 a.m. Friday, October 30. If we run over on Tuesday, October 27 we may also be there until 7:30 p.m. No drilling or loud work at those times, and no internet or TV outage is planned. Please post the resident notice and turn off the clubhouse alarm for us both nights. On Monday, October 26 the clubhouse corridor lights may be off briefly while our electrician works on the exhaust fan. James, 214-555-0163."

##### 5.3 Deliveries and fallback

- **Monday truck:** everything on the pull sheet except the four batteries. Keep it out of the clear spaces in front of and behind both racks.

- **Tuesday 12:30 p.m. truck:** 4 x FT12-155, 468 lb. They stay on the truck until hold point D is cleared.

- **If the TK-23 tray does not come:** 4 x FT12-190 and one TK-23H tray are in stock and fit RU 1-9 under the same ground bar. Weight is 536 lb on a 600 lb tray. Settings 1.5 and 4.1 become 19.0 A and 190 Ah. Breakers, cable and rectifiers do not change. This is not the smallest battery that meets the standard, so it needs Brittany's approval.

- **If the SR optics do not come:** we have 3 and need 4. Run one uplink on SR and the other on a pair of LR optics (2 in stock) with an OS2 jumper, FJ-LS03. This departs from the standard, so it needs Brittany's approval, and Maria must know.

##### 5.4 Safety

- **Battery.** It can deliver thousands of amps into a short. No rings or watches. Insulated tools, face shield and gloves. Never set a tool on the blocks. Terminal covers go on as soon as a connection is torqued.

- **Lifting.** Each block is 117 lb. Use two people or the battery lift. Never lift by the terminals.

- **Slab.** Cutting a tendon can kill someone. Nobody drills without the scan report in hand.

- **Lockout.** Crew lock on LP-1 21/23 from Monday until step 3.6. James holds the key.

- **OLT.** It has two feeds. Opening one does not kill the chassis. Wear an ESD strap for cards and modules. Never look into a fiber.

- **Working alone.** James (Thursday and Friday) and Lucas (the midnight window) call the network desk on arrival and on leaving.

- **EF-1 stays on** from Monday for as long as batteries are in the room. If it stops, stop charging and call Roger.

##### 5.5 Sheet for Matt Clark, Pecan Branch Electric

Monday, October 26, 8:00 a.m. to 2:00 p.m. Building C, side door on the east lot. Your contact on site is James Gonzales, 214-555-0163. Permit 2609141062, sheet T-101 rev 1.

| **Item**                | **What is needed**                                                                                                                                                                                                                                                                                         |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. DC plant circuit** | One 2-pole, 30 A breaker in LP-1 **spaces 21 and 23**. 240 V. Standard breaker, **not GFCI or AFCI**. 10 AWG copper or larger, with an equipment grounding conductor. Dedicated. The plant will draw 10.6 A now and up to 15.9 A later.                                                                    |
| **2. Receptacle**       | **NEMA L6-30R** on the east wall of C-104, 48 in. above the floor, within 6 ft of the power shelf. The shelf is in RR-02, about 3 ft above the floor. The rack center is 42 in. from the east wall, or 38 to 46 in. if the slab scan makes us shift it. The plant has its own 8 ft cord.                   |
| **3. Firestop**         | Seal the conduit penetration in the C-104 / C-105 wall with a listed 1-hour system. Post the system number at the penetration. Leave it open to view until inspection 1 passes on Tuesday.                                                                                                                 |
| **4. Fan EF-1**         | Remove the thermostat by the C-104 door from control. The fan must run all the time, with **no thermostat and no wall switch**. It shares circuit 13 with the corridor lights, so feed it from the unswitched side, ahead of any light switch. Label breaker 13: "EF-1 battery room fan. Do not turn off." |
| **5. Leave it off**     | **Do not energize the new circuit.** The breaker stays off with our lock on it until inspection 2 passes (permit condition 13). Do your checks with the power off.                                                                                                                                         |
| **6. Torque**           | Tighten the breaker, receptacle and ground terminations to the makers' values with a calibrated tool. Write them on sheet A in section 9 before you leave. The inspector will ask for them (permit condition 12).                                                                                          |

**Please watch for these**

- **The LP-1 main and circuit 7 must stay on.** Circuit 7 feeds UPS-1, which carries all the live equipment in RR-01. Also leave 9/11 (room cooling) on. If you need any of them off, stop and talk to James first.

- **Do not drill or anchor into the floor.** It is a post-tensioned slab.

- **Order of work.** The slab scan has the C-104 floor from 8:00 to about 9:00. Please start in C-105. Do the fan next, before we stand RR-02 under it at about 11:45.

- **Finish by 2:00 p.m.** James has to call in inspection 1 by 3:00 p.m. He will check the conduit, seal, fan and lock with you before you go.

- Please be reachable by phone Tuesday and Wednesday from 8:00 a.m. to noon, while the inspector is on site.

#### 6 Procedure

Initial each step when it is done. Shaded rows are hold points: work stops until the hold is cleared. Times are the plan. The order is fixed.

##### Monday, October 26: slab, rack, AC and OLT

James and Lucas, 7:00 a.m. to 4:30 p.m.

[TABLE]

##### Tuesday, October 27: inspection 1, DC plant and battery

James and Lucas, 7:30 a.m. to 6:00 p.m. Hard stop 7:30 p.m. If inspection 1 is not signed until noon, hold the battery truck until steps 2.3 to 2.7 are done, about 1:15 p.m., and finish about 6:45 p.m.

[TABLE]

##### Wednesday, October 28: inspection 2, start-up and initial charge

James and Lucas, 7:30 a.m. to 3:00 p.m. Times after hold E assume the latest sign-off, noon. If it comes early, start early.

[TABLE]

##### Thursday, October 29: end of charge, OLT power-up and plant tests

James, 9:00 a.m. to 6:00 p.m. Hard stop 9:00 p.m. Times assume boost started at 1:20 p.m. Wednesday.

| **Step** | **Time** | **Who** | **Action**                                                                                                                                                                                                                                     | **Initial** |
|----------|----------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **4.1**  | 9:00     | James   | Call the desk. Read boost voltage, current, temperature and time left. Write them on sheet B. Check that EF-1 is running.                                                                                                                      |             |
| **4.2**  | 9:30     | James   | Walk the job against permit inspection 3: both signs, old cable gone, firestop number posted, clear spaces empty, card signed for 1 and 2. Fix anything open.                                                                                  |             |
| **4.3**  | 10:00    | James   | **Request inspection 3 before 3:00 p.m.** for Friday morning. Do this if the charge is running normally and step 4.2 is clean.                                                                                                                 |             |
| **4.4**  | 1:20     | James   | **Boost complete, 24 full hours.** The controller goes back to float. Record the stop time. Expect 54.0-54.2 V. If boost stopped early for any reason, call Roger. The 24 h must be complete.                                                  |             |
| **4.5**  | 1:30     | James   | Both PM-48 modules out 1 in. Close BUS A-A1. Measure at PM-A, -48V to RTN: **between −40.0 and −60.0 V**, expect about −54 V. Open A1. Repeat with BUS B-B1 at PM-B. Open B1. If a reading is positive, stop and correct the polarity.         |             |
| **4.6**  | 1:45     | James   | ESD strap on. Seat both modules. Close BUS A-A1, then BUS B-B1. Both PM LEDs go solid green within 5 seconds.                                                                                                                                  |             |
| **4.7**  | 2:00     | James   | Wait about 6 minutes. **Pass: PM-A, PM-B and FAN solid green. One CSM solid green, the other blinking green.** XP-8 STATUS stays amber until Maria configures the cards. X1 stays off until Friday.                                            |             |
| **4.8**  | 2:10     | James   | Open BUS A-A1 for one minute. The OLT keeps running. Close it. Repeat with BUS B-B1. Fit the PM terminal covers.                                                                                                                               |             |
| **4.9**  | 2:30     | James   | After at least one hour on float, read each block. **Pass: 13.3-13.7 V each.** Write them on sheet B.                                                                                                                                          |             |
| **4.10** | 3:00     | James   | Meter on the AL1 plug, still out of the jack. Pins 1-2, 3-6, 4-5 and 7-8 must all be **open**.                                                                                                                                                 |             |
| **4.11** | 3:15     | James   | **AC failure test.** Open LP-1 21/23. The OLT stays up on battery. **Pass: pins 1-2 (K1) and 4-5 (K3) close.** If K3 has not closed in 10 minutes, record the bus voltage, restore AC and call Roger. Close LP-1 21/23. Both pairs open again. |             |
| **4.12** | 3:45     | James   | **Rectifier test.** Pull rectifier 2. Pins 3-6 (K2) close and the OLT is unaffected. Refit it. The controller counts 2.                                                                                                                        |             |
| **4.13** | 4:00     | James   | **Distribution test.** Trip BUS B-B1 by hand. Pins 7-8 (K4) close and the OLT runs on feed A. Reset B-B1.                                                                                                                                      |             |
| **4.14** | 4:15     | James   | Plug AL1 into ALM on the slot 1 CSM-2. Fill in sheet D.                                                                                                                                                                                        |             |
| **4.15** | 4:45     | James   | Call Maria. OLT up on both feeds, ready for midnight. Agree go or no-go. Call Lucas with the result. Put the key in the lockbox if there is no second key. Lock up by 6:00.                                                                    |             |

##### Friday, October 30, night: uplinks and alarms

Lucas, 11:30 p.m. Thursday to about 3:00 a.m. Maria on the phone throughout. The window closes at 5:00 a.m.

[TABLE]

##### Friday, October 30, morning: PON levels and final

James, 7:30 a.m. to 1:00 p.m.

| **Step**   | **Time**    | **Who** | **Action**                                                                                                                                                                                                                  | **Initial** |
|------------|-------------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **6.1**    | 7:30        | James   | Plant on float, no alarms, EF-1 running, signs up. Put out the permit card, scan report, sheets A to D and the manuals.                                                                                                     |             |

… (the rest is in the original file)

## Pull\_Sheet\_BB-26-118\_Sable\_Creek.xlsx

[Open the file](output/Pull_Sheet_BB-26-118_Sable_Creek.xlsx) · Excel workbook, 14 KB

**Sheet: Pull sheet**

| Pull sheet, job BB-26-118 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sable Creek Apartments, Building C, room C-104: OLT and DC plant. Stock count 10/09/2026. Sheet date 10/14/2026. |   |   |   |   |   |   |   |
| Load 1: Monday 10/26, crew on site 7:00 a.m. Everything except the batteries (line 5).   Load 2: Tuesday 10/27, on site 12:30 p.m. Batteries only. James confirms Monday afternoon. |   |   |   |   |   |   |   |
| Two shorts, shaded: BT-1023 tray (PO 4471, due 10/19) and OP-10SR optics (PO 4468, due 10/20). Tell Roger by end of day Tuesday 10/20 if either one is not in. |   |   |   |   |   |   |   |
| Line | Part number | Description | UOM | Quantity to pull | On hand | Short | Where used |
| Rack and anchors |   |   |   |   |   |   |   |
| 1 | RK-2344 | Rack, 2-post, 23 in., 44 RU, heavy duty, 1,200 lb | ea | 1 | 2 | 0 | RR-02. Comes with base and 12-24 screws |
| 2 | RK-3023 | Rack ground bar kit, 23 in., 1 RU | ea | 1 | 3 | 0 | RR-02, RU 10 |
| 3 | RK-3101 | Ladder rack J-bolt kit, rack top to ladder | ea | 1 | 9 | 0 | Top of RR-02 to ladder rack |
| 4 | AN-0383 | Wedge anchor, 3/8 x 3 in., zinc | ea | 4 | 60 | 0 | RR-02 base. 3/8 x 3 in. only. The slab is post-tensioned, do not send the 5 in. |
| Battery and tray |   |   |   |   |   |   |   |
| 5 | BT-0155 | Battery, VRLA 12 V, Ironmark FT12-155 | ea | 4 | 8 | 0 | RR-02 battery, one string. HOLD in Cage 1 for the Tuesday 10/27 delivery, on site 12:30 p.m. Do not send Monday |
| 6 | BT-1023 | Battery tray kit, TK-23 | ea | 1 | 0 | 1 | RR-02, RU 1-8. Goes on the Monday load. SHORT 1: comes from PO 4471 (2 ordered), due 10/19 |
| DC power plant |   |   |   |   |   |   |   |
| 7 | DC-0483 | DC power shelf, Corwell CS48-3 | ea | 1 | 2 | 0 | RR-02, RU 20-21. Keep the AC cord, temperature probe and breaker blanks in the box |
| 8 | DC-1200 | Rectifier, Corwell R1200 | ea | 2 | 5 | 0 | DC shelf, slots 1 and 2 |
| 9 | DC-1201 | Rectifier slot blank, RB-1 | ea | 1 | 6 | 0 | DC shelf, slot 3 |
| 10 | DC-2020 | Bullet breaker, 20 A, Corwell BB-20 | ea | 2 | 7 | 0 | OLT feed A (BUS A-A1) and feed B (BUS B-B1) |
| 11 | DC-2060 | Bullet breaker, 60 A, Corwell BB-60 | ea | 1 | 3 | 0 | Battery breaker, BATTERY B1 |
| OLT, from the job cage |   |   |   |   |   |   |   |
| 12 | OL-0308 | OLT chassis, Norvane OX-308 | ea | 1 | 1 | 0 | RR-01, RU 24-26 |
| 13 | OL-0320 | Control card, Norvane CSM-2 | ea | 2 | 2 | 0 | OLT slots 1 and 2 |
| 14 | OL-0330 | Line card, Norvane XP-8 | ea | 2 | 2 | 0 | OLT slots 3 and 4 |
| Cable |   |   |   |   |   |   |   |
| 15 | WR-08BLU | Cable, power, flexible stranded copper, 8 AWG, blue | ft | 55 | 265 | 0 | C1, C3: feeds A and B, -48V |
| 16 | WR-08BLK | Cable, power, flexible stranded copper, 8 AWG, black | ft | 55 | 240 | 0 | C2, C4: feeds A and B, return |
| 17 | WR-04BLU | Cable, power, flexible stranded copper, 4 AWG, blue | ft | 10 | 60 | 0 | C5: battery, -48V |
| 18 | WR-04BLK | Cable, power, flexible stranded copper, 4 AWG, black | ft | 10 | 60 | 0 | C6: battery, return |
| 19 | WR-04GRN | Cable, power, flexible stranded copper, 4 AWG, green | ft | 15 | 85 | 0 | G1: DC return bar to PBB |
| 20 | WR-06GRN | Cable, power, flexible stranded copper, 6 AWG, green | ft | 30 | 340 | 0 | G2-G5: grounds for RR-02, shelf, tray and OLT |
| 21 | WR-C6R | Cable, Cat 6, 23 AWG, riser (CMR), blue | ft | 30 | 1650 | 0 | AL1: DC plant alarms to OLT |
| Lugs |   |   |   |   |   |   |   |
| 22 | LG-08T14 | Lug, 8 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | ea | 6 | 22 | 0 | C1-C4, DC shelf end. 4 + 2 spare |
| 23 | LG-08R10 | Lug, 8 AWG, single-hole ring, #10 stud | ea | 6 | 28 | 0 | C1-C4, OLT end. 4 + 2 spare |
| 24 | LG-04T14 | Lug, 4 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | ea | 6 | 16 | 0 | C5 and C6 at the shelf, G1 both ends. 4 + 2 spare |
| 25 | LG-04S14 | Lug, 4 AWG, single-hole, 1/4 in. (M6) stud | ea | 4 | 14 | 0 | C5 and C6, battery end. 2 + 2 spare |
| 26 | LG-06T14 | Lug, 6 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | ea | 10 | 48 | 0 | G2-G5, both ends. 8 + 2 spare |
| Optics |   |   |   |   |   |   |   |
| 27 | OP-PN1 | PON optic, XGS-PON N1, SC/UPC, Norvane XFP-PON-N1 | ea | 13 | 22 | 0 | OLT ports 3/1-3/6 and 4/1-4/6. 12 + 1 spare |
| 28 | OP-10SR | SFP+ 10G SR, 850 nm, LC, SFP-10G-SR | ea | 5 | 3 | 2 | Uplinks U1 and U2, both ends. 4 + 1 spare. SHORT 2: comes from PO 4468 (4 ordered), due 10/20 |
| Fiber jumpers and attenuator |   |   |   |   |   |   |   |
| 29 | FJ-AU03 | Jumper, SM simplex, SC/APC to SC/UPC, 3 m | ea | 13 | 26 | 0 | FDP-1 ports 1-12 to OLT. 12 + 1 spare |
| 30 | FJ-LM03 | Jumper, OM4 duplex, LC to LC, 3 m | ea | 3 | 10 | 0 | Uplinks U1 and U2, OLT to ER-1. 2 + 1 spare |
| 31 | FA-A05 | Attenuator, fixed, SM, SC/APC plug-to-jack, 5 dB | ea | 1 | 4 | 0 | FDP-1 port 12, feeder F12 (clubhouse) |
| Signs and labels |   |   |   |   |   |   |   |
| 32 | SG-0012 | Door sign, "BATTERIES: 48 V DC LEAD-ACID. AUTHORIZED PERSONNEL ONLY", blank line for phone no. | ea | 1 | 5 | 0 | Outside of C-104 door. Crew writes in 214-555-0170 |
| 33 | SG-0015 | Label, "BATTERY DISCONNECT 48 V DC" | ea | 1 | 11 | 0 | DC shelf, battery breaker |
| 34 | SG-0030 | Label, "DC RETURN GROUND: DO NOT DISCONNECT" | ea | 1 | 8 | 0 | PBB, at the G1 lug |
| Cable is total cut length plus 10 %, rounded up to the next 5 ft. Lugs carry two spares of each type. Optics and jumpers carry one. See the second tab for the count. |   |   |   |   |   |   |   |
| Supplied by Pecan Branch Electric: breaker, conduit, branch wire, L6-30R receptacle, firestop. Nothing to pull for these. |   |   |   |   |   |   |   |
| Crew carries tools, heat shrink, RJ-45 plugs, ground bar hardware and lockout kit as truck stock. |   |   |   |   |   |   |   |

**Sheet: Cable and lug count**

| Cable and lug count, job BB-26-118 |   |   |   |   |   |
|---|---|---|---|---|---|
| Backup for the pull sheet. Nothing extra to pull here. Cut lengths are from the site survey, 10/01/2026. |   |   |   |   |   |
| Run | Use | Cable part | Cut length, ft | Lug, from end | Lug, to end |
| C1 | Feed A, -48V | WR-08BLU | 24 | LG-08T14 | LG-08R10 |
| C2 | Feed A, return | WR-08BLK | 24 | LG-08T14 | LG-08R10 |
| C3 | Feed B, -48V | WR-08BLU | 24 | LG-08T14 | LG-08R10 |
| C4 | Feed B, return | WR-08BLK | 24 | LG-08T14 | LG-08R10 |
| C5 | Battery, -48V | WR-04BLU | 8 | LG-04T14 | LG-04S14 |
| C6 | Battery, return | WR-04BLK | 8 | LG-04T14 | LG-04S14 |
| G1 | DC return to PBB | WR-04GRN | 12 | LG-04T14 | LG-04T14 |
| G2 | RR-02 ground bar to PBB | WR-06GRN | 12 | LG-06T14 | LG-06T14 |
| G3 | Shelf frame to RR-02 bar | WR-06GRN | 5 | LG-06T14 | LG-06T14 |
| G4 | Battery tray to RR-02 bar | WR-06GRN | 4 | LG-06T14 | LG-06T14 |
| G5 | OLT to RR-01 bar | WR-06GRN | 6 | LG-06T14 | LG-06T14 |
| AL1 | DC plant alarms to OLT | WR-C6R | 24 | none | RJ-45, truck stock |
| Cable part | Description | Total cut, ft | With 10 %, ft | Pull, ft (next 5 ft) |   |
| WR-08BLU | Cable, power, flexible stranded copper, 8 AWG, blue | 48 | 52.8 | 55 |   |
| WR-08BLK | Cable, power, flexible stranded copper, 8 AWG, black | 48 | 52.8 | 55 |   |
| WR-04BLU | Cable, power, flexible stranded copper, 4 AWG, blue | 8 | 8.8 | 10 |   |
| WR-04BLK | Cable, power, flexible stranded copper, 4 AWG, black | 8 | 8.8 | 10 |   |
| WR-04GRN | Cable, power, flexible stranded copper, 4 AWG, green | 12 | 13.2 | 15 |   |
| WR-06GRN | Cable, power, flexible stranded copper, 6 AWG, green | 27 | 29.7 | 30 |   |
| WR-C6R | Cable, Cat 6, 23 AWG, riser (CMR), blue | 24 | 26.4 | 30 |   |
| Lug part | Description | Used | Spares | Pull, ea |   |
| LG-08T14 | Lug, 8 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | 4 | 2 | 6 |   |
| LG-08R10 | Lug, 8 AWG, single-hole ring, #10 stud | 4 | 2 | 6 |   |
| LG-04T14 | Lug, 4 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | 4 | 2 | 6 |   |
| LG-04S14 | Lug, 4 AWG, single-hole, 1/4 in. (M6) stud | 2 | 2 | 4 |   |
| LG-06T14 | Lug, 6 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | 8 | 2 | 10 |   |
