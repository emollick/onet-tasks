# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Harborside\_Security\_Design\_Workbook.xlsx

[Open the file](output/Harborside_Security_Design_Workbook.xlsx) · Excel workbook, 70 KB

**Sheet: Summary**

| Harborside Commissary and Distribution Annex: security design workbook |   |   |   |   |
|---|---|---|---|---|
| Corporate Security, March 25, 2026. Goes with the recommendation report of the same date. Basis: field survey of March 9 to 11, 2026; planning meeting of March 12; IT figures of March 13; SS-07 Rev 6; approved device list SS-07A, January 2026. |   |   |   |   |
| Result | MDF | IDF-1 | IDF-2 | Notes |
| Readers | 7 | 5 | 7 |   |
| Controller boards | 1 LM-C2, 4 LM-R2 | 1 LM-C2, 2 LM-R2 | 1 LM-C2, 4 LM-R2, 1 LM-IN16 | IDF-1 boards stay; MDF and IDF-2 are new |
| Current, every lock energized, A | 5.64 | 3.97 | 5.04 |   |
| Power supply | PS-24-10 | PS-24-6 | PS-24-10 | IDF-1 supply stays |
| Load as share of rating | 0.564 | 0.6617 | 0.504 | Limit 80 percent |
| Battery set | BAT-35 | BAT-24 | BAT-35 | All new |
| Security PoE, W | 80 | 60 | 213 | IDF-2 needs one more 24-port switch, from IT. Gate devices (40 W) run from GW-4 |
| Result | Stays | Replaced or mixed | New | Notes |
| Openings overall (47) | 14 | 13 mixed | 20 | Mixed = part stays, part is replaced or added. Stays includes six doors with no work and D01 to D08 |
| Card readers and gate reader | 0 | 8 | 11 | Seven card readers and the gate keypad are replaced |
| Locks on card doors | 3 | 8 | 6 | Three of seven electric locks stay. The replaced figure includes four key or panic-bar locks |
| Door and gate contacts | 20 | 1 | 20 | Includes the limit switch at gate 111 |
| Camera views (33) | 6 | 15 | 12 | Five sound cameras go to the spares shelf |
| Recording and licenses | Figure |   |   | Notes |
| Recorded bit rate, Mbps | 116.5 |   |   | Security may use 40 Mbps of the circuit |
| Storage, TB | 61.398 |   |   | Promenade Street has 41 TB free |
| Recorder size needed, TB | 73.6776 |   |   | One REC-96 in the Harborside MDF |
| Live viewing, Mbps | 30 |   |   | Within 40 Mbps |
| Lockmere reader licenses to buy | 8 |   |   | One block of 8; seven are short |
| Sheet | What it holds |   |   |   |
| Openings | Every opening and overhead door: what stays, what is replaced, what is new |   |   |   |
| Door operation | Who enters, hours, held-open times, who releases |   |   |   |
| Alarm points | Duress, entrapment, refrigerant and fire alarm points |   |   |   |
| Cameras | The 33 views: what stays, what is replaced, what is new |   |   |   |
| What is there today | Each camera and panel found on site, and what becomes of it |   |   |   |
| Closet loads | Controllers, power, batteries, PoE and ports |   |   |   |
| Recording and network | Storage, where to record, circuit, licenses |   |   |   |
| Integration matrix | What each event does in each system |   |   |   |
| Equipment totals | Quantities by model |   |   |   |
| To confirm | Open points, and what the design assumes |   |   |   |
| Device data | Figures used in the calculations |   |   |   |

**Sheet: Openings**

| Opening schedule: 31 numbered openings and 16 overhead doors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stays = in place and used again. Replaced = a device of the same purpose comes out and this one goes in. New = nothing of the kind there today. Mixed = part stays; see the device columns. An opening marked New has no electronic security device today. "In lock" = request-to-exit switch built into … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Location | Door | Fire label | Type | Closet | Run, ft | Opening overall | Reader in | Status | Reader out | Status | Lock | Status | Contact | Status |
| 101 | Main entrance, vestibule to lobby | AL/glass pair, exterior | None | P1 | MDF | 135 | Mixed | RDR-20 | Replaced |   |   | EL-PANIC | Replaced | Existing contact | Stays |
| 102 | Staff entrance, west side | HM single, exterior | None | P1 | MDF | 220 | Mixed | RDR-20 | Replaced |   |   | Existing strike | Stays | Existing contact | Stays |
| 103 | Driver lobby entrance, south side | HM single, exterior | None | P1 | IDF-2 | 310 | New | RDR-20 | New |   |   | ES-24 | New | DPS-C | New |
| 104 | Exit, north end of offices | HM single, exterior | None | P2 | MDF | 100 | Mixed |   |   |   |   |   |   | Existing contact | Stays |
| 105 | Exit, commissary north, easterly | HM single, exterior | None | P2 | IDF-1 | 210 | Mixed |   |   |   |   |   |   | Existing contact | Stays |
| 106 | Exit, commissary north, westerly | HM single, exterior | None | P2 | IDF-1 | 260 | Mixed |   |   |   |   |   |   | Existing contact | Stays |
| 107 | Exit, warehouse east | HM single, exterior | None | P2 | IDF-2 | 220 | Mixed |   |   |   |   |   |   | DPS-C | Replaced |
| 108 | Exit, dock east end | HM single, exterior | None | P2 | IDF-2 | 155 | Mixed |   |   |   |   |   |   | Existing contact | Stays |
| 109 | Exit, dock west end | HM single, exterior | None | P2 | IDF-2 | 210 | New |   |   |   |   |   |   | DPS-C | New |
| 110 | Refrigeration machine room, exterior | HM pair, exterior | None | P1 | IDF-1 | 170 | New | RDR-20 | New |   |   | EL-PANIC | Replaced | DPS-C | New |
| 111 | Truck gate, yard | Sliding gate with operator | n/a | V1 | IDF-2 | 550 | Mixed | RDR-LR | Replaced |   |   | Existing operator | Stays | Existing limit switch | Stays |
| 201 | Lobby to office corridor | AL/glass single | None | R1 | MDF | 100 | Mixed | RDR-20 | Replaced |   |   | EL-MORT | Replaced | Existing contact | Stays |
| 202 | MDF room | HM single | None | R2 | MDF | 45 | Mixed | RDR-20K | Replaced |   |   | Existing strike | Stays | Existing contact | Stays |
| 203 | IDF-1 | HM single | None | R2 | IDF-1 | 40 | New | RDR-20K | New |   |   | ES-24 | New | DPS-C | New |
| 204 | IDF-2 | HM single | None | R2 | IDF-2 | 40 | New | RDR-20K | New |   |   | ES-24 | New | DPS-C | New |
| 205 | Offices to warehouse | HM single | 90 min | R1 | MDF | 120 | Mixed | RDR-20 | Replaced |   |   | EL-MORT | Replaced | Existing contact | Stays |
| 206 | Offices to commissary corridor | HM single | 45 min | R1 | MDF | 80 | New | RDR-20 | New |   |   | EL-MORT | Replaced | DPS-C | New |
| 207 | Hygiene entry to commissary production | HM single, s/s clad | None | R1 | IDF-1 | 120 | Mixed | RDR-20 | Replaced |   |   | Existing strike | Stays | Existing contact | Stays |
| 208 | Commissary finished goods to warehouse | HM single | 90 min | R1 | IDF-1 | 60 | Mixed | RDR-20 | Replaced |   |   | EL-MORT | Replaced | Existing contact | Stays |
| 209 | Freezer F1 personnel door | Insulated swing | None | M0 | IDF-2 | 215 | Stays |   |   |   |   |   |   |   |   |
| 210 | Cooler C1 personnel door | Insulated swing | None | M0 | IDF-2 | 200 | Stays |   |   |   |   |   |   |   |   |
| 211 | High-value cage, personnel gate | Steel frame swing gate, mesh | None | R3 | IDF-2 | 195 | New | RDR-20K | New | RDR-20 | New | EL-MORT | Replaced | DPS-C | New |
| 212 | High-value cage, forklift gate | Sliding mesh gate | None | P3 | IDF-2 | 205 | New |   |   |   |   |   |   | DPS-S | New |
| 213 | Sanitation chemical store | HM single | None | R1 | IDF-1 | 115 | New | RDR-20 | New |   |   | ES-24 | New | DPS-C | New |
| 214 | Accounts office | WD single | None | M0 | MDF | 75 | Stays |   |   |   |   |   |   |   |   |
| 215 | Returns and recall hold room | HM single | None | R1 | IDF-2 | 185 | New | RDR-20 | New |   |   | ES-24 | New | DPS-C | New |
| 216 | Security room | HM single | None | R1 | MDF | 155 | New | RDR-20 | New |   |   | ES-24 | New | DPS-C | New |
| 217 | Training room | WD single | None | M0 | MDF | 130 | Stays |   |   |   |   |   |   |   |   |
| 218 | Maintenance shop | HM single | None | M0 | MDF | 220 | Stays |   |   |   |   |   |   |   |   |
| 219 | Driver lobby to dock | HM single | 90 min | R1 | IDF-2 | 230 | New | RDR-20 | New |   |   | EL-MORT | Replaced | DPS-C | New |
| 220 | Cooler C2 personnel door | Insulated swing | None | M0 | IDF-1 | 70 | Stays |   |   |   |   |   |   |   |   |
| D01 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 200 | Stays |   |   |   |   |   |   | Existing contact | Stays |
| D02 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 185 | Stays |   |   |   |   |   |   | Existing contact | Stays |
| D03 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 175 | Stays |   |   |   |   |   |   | Existing contact | Stays |
| D04 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 160 | Stays |   |   |   |   |   |   | Existing contact | Stays |
| D05 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 145 | Stays |   |   |   |   |   |   | Existing contact | Stays |
| D06 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 135 | Stays |   |   |   |   |   |   | Existing contact | Stays |
| D07 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 120 | Stays |   |   |   |   |   |   | Existing contact | Stays |
| D08 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 110 | Stays |   |   |   |   |   |   | Existing contact | Stays |
| D09 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 95 | New |   |   |   |   |   |   | DPS-OH | New |
| D10 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 80 | New |   |   |   |   |   |   | DPS-OH | New |
| D11 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 95 | New |   |   |   |   |   |   | DPS-OH | New |
| D12 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 110 | New |   |   |   |   |   |   | DPS-OH | New |
| D13 | Dock door with leveler | Overhead sectional, manual | None | P3 | IDF-2 | 120 | New |   |   |   |   |   |   | DPS-OH | New |
| D14 | Dock door with leveler | Overhead sectional, motor | None | P3 | IDF-2 | 135 | New |   |   |   |   |   |   | DPS-OH | New |
| D15 | Compactor door | Overhead sectional, manual | None | P3 | IDF-2 | 240 | New |   |   |   |   |   |   | DPS-OH | New |
| D16 | Drive-in ramp door | Overhead sectional, motor | None | P3 | IDF-2 | 215 | New |   |   |   |   |   |   | DPS-OH | New |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Door operation**

| Who uses each opening, and how it behaves |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the March 12 meeting. Times are local. Receiving hours = 04:00 to 22:00, Monday to Saturday. Clerk hours = 06:00 to 18:00, Monday to Saturday. Every card door opens from inside with one motion and no card, power on or off. |   |   |   |   |   |   |   |
| No. | Location | Who may enter, by card | Hours and schedule | Held-open alarm, s | Released by others | Access list kept by | Camera view called up |
| 101 | Main entrance | Office staff | Locked at all hours; opens by card or release | 30 | Reception for visitors, 08:00 to 17:00, Monday to Friday. SOC at other times, by intercom call | Site | V01 |
| 102 | Staff entrance, west side | All hourly and agency staff | Locked at all hours; opens by card | 30 | None | PeopleLine default group; sponsor form for agency staff | V03 |
| 103 | Driver lobby entrance | Dock staff, outside receiving hours | Unlocked in receiving hours. Locked at all other times, Sunday included | 30 | None | Site | V04 |
| 104 to 109 | Emergency exits | No entry | Alarm and local sounder each time a door opens, at any hour | n/a | None | n/a | 104 V29; 105 and 106 V30; 107 V31; 108 V13; 109 V10 |
| 110 | Refrigeration machine room | Refrigeration mechanics and the two contractor firms | Locked at all hours; opens by card | 30 | None | Sponsor form for the contractor firms | V28 |
| 111 | Truck gate | Company tractors, by windshield tag, without stopping | Closed at all hours; opens by tag or release. Exit loop opens it for trucks leaving | n/a | Check-in window in receiving hours; SOC at other times, by intercom call | Fleet list, from Supply Chain Facilities | V06, V07 |
| 201 | Lobby to office corridor | Office staff | Locked at all hours; opens by card or release | 30 | Reception, for visitors | Site | V02 |
| 202, 203, 204 | MDF, IDF-1, IDF-2 | IT and Corporate Security, card plus PIN; they escort contractors | Locked at all hours | 30 | None | IT and Corporate Security | 202 V33; 203 V25; 204 V20 |
| 205 | Offices to warehouse | Office and supervisory staff, from the office side | Locked from the office side; free toward the offices | 60 | None | Site | V22 |
| 206 | Offices to commissary corridor | Office and supervisory staff, from the office side | Locked from the office side; free toward the offices | 30 | None | Site | Site plan |
| 207 | Hygiene entry to production | Commissary staff who have finished hygiene training | Locked at all hours; opens by card | 30 | None | Site (EHS), reviewed each quarter | V23 |
| 208 | Finished goods to warehouse | Commissary and dispatch staff | Locked at all hours; opens by card | 60 | None | Site | V25 |
| 211 | Cage, personnel gate | Eleven named people: card plus PIN in, card out | Card out records who left. Inside lever always opens; used without a card out, it sounds the local alarm and reports to the SOC | 30 | None | Site, reviewed each quarter | V17, V16 |
| 212 | Cage, forklift gate | None. Opened from inside by the clerk | Alarm if open outside clerk hours, including if left open when they end | n/a | None | n/a | V18, V16 |
| 213 | Sanitation chemical store | Sanitation lead and crew | Locked at all hours; opens by card | 30 | None | Site, reviewed each quarter | Site plan |
| 215 | Returns and recall hold | Quality staff | Locked at all hours; opens by card | 30 | None | Site | V19 |
| 216 | Security room | Security and the site managers | Locked at all hours; opens by card | 30 | None | Corporate Security and site | Site plan |
| 219 | Driver lobby to dock | Dock staff, from the driver lobby side | Locked from the lobby side; free toward the lobby | 60 | None | Site | V05 |
| D01 to D16 | Overhead doors | None. Opened from inside | Alarm if open outside receiving hours, including if left open when they end. D15 (compactor) and D16 (ramp) follow the same hours | n/a | None | n/a | D01-D04 V10; D05-D09 V11; D10-D12 V12; D13, D14 V13; D15 V14; D16 V15 |
| 209, 210, 220 | Freezer and coolers | No access control | No lock, reader or contact. Entrapment buttons are on sheet Alarm points | n/a | n/a | n/a | n/a |
| 214, 217, 218 | Accounts, training, maintenance shop | Key only | Stay on keys | n/a | n/a | Site key list | n/a |

**Sheet: Alarm points**

| Alarm point schedule: AP-1 to AP-9 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every point takes one supervised input (end-of-line resistor at the device). All nine need new cable to the closet. The original local alarms stay in service. |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | What it is | Closet | Run, ft | Contact | Device status | Device to supply | Cable | Inputs | SOC priority | Camera view called up | What happens | Notes |
| AP-1 | Freezer F1 entrapment button | IDF-2 | 225 | Dry contact, NC | Stays | None | New | 1 | 1 | V26 | Horn sounds as now; SOC alarm; text to the shift lead | Needs a contact separate from the horn circuit: see To confirm, item 8. |
| AP-2 | Cooler C1 entrapment button | IDF-2 | 205 | Dry contact, NC | Stays | None | New | 1 | 1 | V27 | Horn sounds as now; SOC alarm; text to the shift lead | As AP-1. |
| AP-3 | Cooler C2 entrapment button | IDF-1 | 75 | Dry contact, NC | Stays | None | New | 1 | 1 | Site plan | Horn sounds as now; SOC alarm; text to the shift lead | As AP-1. No camera in cooler C2. |
| AP-4 | Refrigerant leak panel, general alarm | IDF-1 | 130 | Dry contact, NO | Stays | None | New | 1 | 1 | Site plan | Machine room horns and strobes as now; SOC alarm | Uses the spare relay. No camera inside the machine room; V28 covers door 110 from outside. |
| AP-5 | Fire alarm panel, alarm | MDF | 115 | Dry contact, NO | Stays | None | New | 1 | 1 | Site plan | SOC alarm, for information | Fire panel keeps its own central station monitoring. Spare relay; wired by the fire alarm contractor. |
| AP-6 | Fire alarm panel, trouble | MDF | 115 | Dry contact, NC | Stays | None | New | 1 | 3 | On request | SOC alarm, for information | As AP-5. |
| AP-7 | Duress button, reception desk | MDF | 125 | Supplied with the button | New | DU-1 | New | 1 | 1 | V02 | SOC alarm; no sound or light at the desk |   |
| AP-8 | Duress button, driver check-in window | IDF-2 | 260 | Supplied with the button | New | DU-1 | New | 1 | 1 | V05 | SOC alarm; no sound or light at the window |   |
| AP-9 | Duress button, cage clerk desk | IDF-2 | 230 | Supplied with the button | New | DU-1 | New | 1 | 1 | V16 | SOC alarm; no sound or light at the desk |   |

**Sheet: Cameras**

| Camera schedule: the 33 agreed views |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pixels per foot = horizontal pixels / scene width at the target. Angle needed = 2 x arctan(width / 2 / distance), and must fall inside the range of the lens. "Existing 2 MP" = the camera there today stays. No camera goes in the lunchroom, locker rooms or training room. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| View | What it has to see | Purpose | Scene width, ft | Dist-ance, ft | Angle needed, deg | Surroundings | Camera there today | Today, pixels per ft | Status | Camera to use | Pixels per ft | Minimum pixels per ft | Meets purpose | Lens, min deg | Lens, max deg |
| V01 | 101 main entrance, faces coming in | Identify | 10 | 14 | 39.3076 | Indoor | C01 | 192 | Stays | Existing 2 MP | 192 | 76 | OK | 32 | 100 |
| V02 | Lobby, reception desk and 201 | Recognize | 30 | 25 | 61.9275 | Indoor | C02 | 32 | Replaced | CAM-D4 | 89.6 | 38 | OK | 30 | 104 |
| V03 | 102 staff entrance, faces coming in | Identify | 8 | 12 | 36.8699 | Indoor | C03 | 240 | Replaced | CAM-D4 | 336 | 76 | OK | 30 | 104 |
| V04 | 103 driver lobby entrance, faces coming in | Identify | 12 | 15 | 43.6028 | Indoor | None | n/a | New | CAM-D4 | 224 | 76 | OK | 30 | 104 |
| V05 | Driver check-in window and 219 | Recognize | 15 | 12 | 64.0108 | Indoor | C04 | 64 | Replaced | CAM-D4 | 179.2 | 38 | OK | 30 | 104 |
| V06 | 111 truck gate, inbound plate, one lane | Plate | 14 | 40 | 19.8525 | Outdoor | None | n/a | New | CAM-LPR | 137.143 | n/a | OK, plate camera, lane within 16 ft | 9 | 30 |
| V07 | 111 truck gate, overview | Recognize | 60 | 70 | 46.3972 | Outdoor | None | n/a | New | CAM-B4 | 44.8 | 38 | OK | 30 | 104 |
| V08 | Truck court, west half | Observe | 150 | 110 | 68.5738 | Outdoor | C05 | 12.8 | Replaced | CAM-B8 | 25.6 | 19 | OK | 44 | 108 |
| V09 | Truck court, east half | Observe | 150 | 110 | 68.5738 | Outdoor | C06 | 12.8 | Replaced | CAM-B8 | 25.6 | 19 | OK | 44 | 108 |
| V10 | Dock, exit 109 and D01 to D04 | Recognize | 65 | 45 | 71.6753 | Indoor, 38 F | C07 | 29.5385 | Replaced | CAM-D4 | 41.3538 | 38 | OK | 30 | 104 |
| V11 | Dock, D05 to D09 | Recognize | 65 | 45 | 71.6753 | Indoor, 38 F | C08 | 29.5385 | Replaced | CAM-D4 | 41.3538 | 38 | OK | 30 | 104 |
| V12 | Dock, D10 to D12 | Recognize | 40 | 40 | 53.1301 | Indoor, 38 F | C09 | 48 | Stays | Existing 2 MP | 48 | 38 | OK | 32 | 100 |
| V13 | Dock, D13, D14 and exit 108 | Recognize | 45 | 40 | 58.7155 | Indoor, 38 F | None | n/a | New | CAM-D4 | 59.7333 | 38 | OK | 30 | 104 |
| V14 | D15 compactor door | Recognize | 20 | 18 | 58.1092 | Indoor, 38 F | None | n/a | New | CAM-D4 | 134.4 | 38 | OK | 30 | 104 |
| V15 | D16 drive-in ramp door | Recognize | 24 | 22 | 57.2209 | Indoor, 38 F | C10 | 40 | Replaced | CAM-D4 | 112 | 38 | OK | 30 | 104 |
| V16 | High-value cage interior | Recognize | 55 | 50 | 57.6216 | Indoor | None | n/a | New | CAM-D4 | 48.8727 | 38 | OK | 30 | 104 |
| V17 | 211 cage personnel gate | Identify | 8 | 10 | 43.6028 | Indoor | None | n/a | New | CAM-D4 | 336 | 76 | OK | 30 | 104 |
| V18 | 212 cage forklift gate | Identify | 14 | 16 | 47.2588 | Indoor | None | n/a | New | CAM-D4 | 192 | 76 | OK | 30 | 104 |
| V19 | 215 returns and recall hold door | Identify | 8 | 12 | 36.8699 | Indoor | None | n/a | New | CAM-D4 | 336 | 76 | OK | 30 | 104 |
| V20 | Warehouse main aisle and 204 | Observe | 60 | 100 | 33.3985 | Indoor | C11 | 32 | Stays | Existing 2 MP | 32 | 19 | OK | 32 | 100 |
| V21 | Warehouse north aisle | Observe | 60 | 100 | 33.3985 | Indoor | C12 | 16 | Replaced | CAM-D4 | 44.8 | 19 | OK | 30 | 104 |
| V22 | 205 from warehouse side | Identify | 8 | 12 | 36.8699 | Indoor | C13 | 240 | Stays | Existing 2 MP | 240 | 76 | OK | 32 | 100 |
| V23 | 207 hygiene entry | Identify | 8 | 12 | 36.8699 | Indoor, washdown | C14 | 240 | Stays | Existing 2 MP | 240 | 76 | OK | 32 | 100 |
| V24 | Commissary production floor | Observe | 90 | 75 | 61.9275 | Indoor, washdown | C15 | 21.3333 | Stays | Existing 2 MP | 21.3333 | 19 | OK | 32 | 100 |
| V25 | 208 finished goods and 203 | Recognize | 20 | 20 | 53.1301 | Indoor | C16 | 48 | Replaced | CAM-D4 | 134.4 | 38 | OK | 30 | 104 |
| V26 | Freezer F1 main aisle | Observe | 40 | 60 | 36.8699 | Freezer, -10 F | C17 | 48 | Replaced | CAM-B4 | 67.2 | 19 | OK | 30 | 104 |
| V27 | Cooler C1 interior | Observe | 50 | 45 | 58.1092 | Cooler, 34 F | None | n/a | New | CAM-B4 | 53.76 | 19 | OK | 30 | 104 |
| V28 | 110 refrigeration room, outside | Identify | 10 | 16 | 34.708 | Outdoor | C18 | 96 | Replaced | CAM-B4 | 268.8 | 76 | OK | 30 | 104 |
| V29 | North wall, exit 104 | Recognize | 40 | 45 | 47.925 | Outdoor | None | n/a | New | CAM-B4 | 67.2 | 38 | OK | 30 | 104 |
| V30 | North wall, exits 105 and 106 | Recognize | 90 | 75 | 61.9275 | Outdoor | C19 | 21.3333 | Replaced | CAM-B8 | 42.6667 | 38 | OK | 44 | 108 |
| V31 | East wall, exit 107 | Recognize | 65 | 55 | 61.1585 | Outdoor | C20 | 14.7692 | Replaced | CAM-B4 | 41.3538 | 38 | OK | 30 | 104 |
| V32 | Staff parking, west side | Observe | 160 | 130 | 63.215 | Outdoor | C21 | 6 | Replaced | CAM-B8 | 24 | 19 | OK | 44 | 108 |
| V33 | 202 MDF door | Identify | 8 | 10 | 43.6028 | Indoor | None | n/a | New | CAM-D4 | 336 | 76 | OK | 30 | 104 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cable: Stays = the Cat 6 there today is used again once it passes a certification test. New = new Cat 6 to the closet. Gate = short outdoor Cat 6 to GW-4 in the gate cabinet; the survey run of 540 to 550 ft is covered by fiber. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Camera choice: the approved camera with the fewest pixels that meets the purpose and suits the surroundings (SS-07, 8.2). CAM-D8 is not needed at any view. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: What is there today**

| What becomes of the equipment found on site |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every camera and control item in the survey. The devices at each opening are on sheet Openings. |   |   |   |   |   |   |   |
| Camera | Location | Type | Made | View | Condition | Outcome | Reason |
| C01 | Lobby, facing 101 | IP dome | 2021 | V01 | Good | Stays | IP, 2020 or later, ONVIF S and T, suits its surroundings and meets the view. |
| C02 | Lobby ceiling, SE corner | Analog dome | 2013 | V02 | Poor, soft | Removed | Analog. Only IP cameras may stay. |
| C03 | Staff entrance, facing 102 | IP dome | 2018 | V03 | Fair | Removed | Made before 2020; not allowed as a spare. |
| C04 | Driver check-in window | Analog dome | 2013 | V05 | Poor | Removed | Analog. Only IP cameras may stay. |
| C05 | South wall, truck court west | IP bullet | 2021 | V08 | Good | To spares shelf | Sound, but too few pixels for the view. |
| C06 | South wall, truck court east | IP bullet | 2021 | V09 | Good | To spares shelf | Sound, but too few pixels for the view. |
| C07 | Dock, west | IP dome | 2021 | V10 | Good | To spares shelf | Sound, but too few pixels for the view. |
| C08 | Dock, center | IP dome | 2021 | V11 | Good | To spares shelf | Sound, but too few pixels for the view. |
| C09 | Dock, D10 to D12 | IP dome | 2021 | V12 | Good | Stays | IP, 2020 or later, ONVIF S and T, suits its surroundings and meets the view. |
| C10 | Drive-in ramp D16 | Analog bullet | 2012 | V15 | Dead | Removed | Analog. Only IP cameras may stay. Dead. |
| C11 | Warehouse main aisle | IP dome | 2022 | V20 | Good | Stays | IP, 2020 or later, ONVIF S and T, suits its surroundings and meets the view. |
| C12 | Warehouse north aisle | Analog dome | 2013 | V21 | Poor | Removed | Analog. Only IP cameras may stay. |
| C13 | Warehouse side of 205 | IP dome | 2021 | V22 | Good | Stays | IP, 2020 or later, ONVIF S and T, suits its surroundings and meets the view. |
| C14 | Hygiene entry, facing 207 | IP dome, IP67 | 2021 | V23 | Good | Stays | IP, 2020 or later, ONVIF S and T, suits its surroundings and meets the view. |
| C15 | Commissary production floor | IP dome, IP67 | 2022 | V24 | Good | Stays | IP, 2020 or later, ONVIF S and T, suits its surroundings and meets the view. |
| C16 | Finished goods, facing 208 | Analog dome | 2013 | V25 | Fair | Removed | Analog. Only IP cameras may stay. |
| C17 | Freezer F1 aisle | IP dome | 2021 | V26 | Iced over, reboots | Removed | Rated to 14 F, room is at -10 F; unreliable. |
| C18 | Outside 110 | Analog bullet | 2012 | V28 | Dead | Removed | Analog. Only IP cameras may stay. Dead. |
| C19 | North wall, commissary exits | IP bullet | 2021 | V30 | Good | To spares shelf | Sound, but too few pixels for the view. |
| C20 | East wall, exit 107 | Analog bullet | 2012 | V31 | Poor | Removed | Analog. Only IP cameras may stay. Poor picture. |
| C21 | West wall, staff parking | Analog PTZ | 2012 | V32 | Pan motor seized | Removed | Analog. Only IP cameras may stay. Pan motor seized. |
| C22 | Lunchroom | Analog dome | 2013 | None | Fair | Removed | Serves no agreed view. No cameras in the lunchroom. |
| Room | Item | Quantity | Made | Firm-ware | Condition | Outcome | Reason |
| MDF | Corvane AX-4 four-door controller | 2 | 2012 | 4.1 | Support ended 2019 | Removed | Not LM-series. Replaced by one LM-C2 and four LM-R2. |
| MDF | 4 A linear supply, 12 and 24 VDC | 1 | 2012 | n/a | Fuses bypassed on two outputs | Removed | Not supervised, too small, unsafe. Replaced by PS-24-10 and BAT-35. |
| IDF-1 | LM-C2 intelligent controller, dealer label | 1 | 2021 | 1.28 | Reset to factory, released | Stays | Firmware 1.26 or later. Update to 1.32 at cutover. |
| IDF-1 | LM-R2 two-reader interface, dealer label | 2 | 2021 | 1.28 | Tested good | Stays | Both used. Update to 1.32 at cutover. |
| IDF-1 | PS-24-6 supply, 24 VDC 6 A, supervised | 1 | 2021 | n/a | 24.3 V under load | Stays | Load is within 80 percent of 6 A. |
| IDF-1 | Battery set, 7 Ah | 1 | 2021 | n/a | Date code 2021 | Removed | Over four years old and too small. Replaced by BAT-24. |
| Room 216 | Corvane server PC, Windows 7 | 1 | 2012 | n/a | 214 cardholder records | Removed | Stand-alone software is not kept. Records are not loaded; drive to IT for wiping. |
| Room 216 | DVR, 16 channel | 1 | 2013 | n/a | Two drives failed | Removed | Replaced by REC-96. Drives and camera SD cards to IT for wiping. |
| Room 216 | Burglar panel, 12 zones, keypad and dialer | 1 | 2012 | n/a | Monitored to April 30, 2026 | Removed | A guard is on post at all hours. Contacts move to the access system. |
| IDF-2 | Burglar panel expander | 1 | 2012 | n/a |   | Removed | Goes with the burglar panel. |
| Gate cabinet | Stand-alone keypad for 111 | 1 | 2019 | n/a | One shared code | Removed | Replaced by RDR-LR and IC-10. |
| Closets | Old unmanaged camera switch | 1 | n/a | n/a |   | Removed | By IT. The cameras that stay move to the managed switches. Location not in the survey. |

**Sheet: Closet loads**

| Load on each closet: controllers, power and PoE |   |   |   |   |
|---|---|---|---|---|
| Counts are read from sheets Openings, Alarm points and Cameras. Rules: boards at least 1.2 times the points in use (6.2); current at most 80 percent of the supply rating with every lock energized (7.1); batteries for four hours plus 25 percent (7.2); PoE at most 80 percent of the switch budget, … |   |   |   |   |
| 1. Controllers | MDF | IDF-1 | IDF-2 | Notes |
| Readers in use | 7 | 5 | 7 | 211 uses two, in and out |
| Alarm inputs in use | 18 | 14 | 36 | Openings plus alarm points. IDF-2 carries all 16 overhead doors |
| Relay outputs in use | 8 | 7 | 10 |   |
| LM-C2 boards | 1 | 1 | 1 | MDF and IDF-2 new. IDF-1 stays |
| LM-R2 boards | 4 | 2 | 4 | MDF four new, IDF-2 four new. IDF-1 both stay |
| LM-IN16 boards | 0 | 0 | 1 | New at IDF-2: without it the 40 inputs on the other boards fall short of 43.2 |
| Reader ports needed, 1.2 x in use | 8.4 | 6 | 8.4 |   |
| Reader ports installed | 10 | 6 | 10 |   |
| Reader ports check | OK | OK | OK | IDF-1 meets the rule exactly, with no room beyond it. Any added door there needs another LM-R2 |
| Alarm inputs needed, 1.2 x in use | 21.6 | 16.8 | 43.2 |   |
| Alarm inputs installed | 40 | 24 | 56 |   |
| Alarm inputs check | OK | OK | OK |   |
| Relay outputs needed, 1.2 x in use | 9.6 | 8.4 | 12 |   |
| Relay outputs installed | 28 | 16 | 30 |   |
| Relay outputs check | OK | OK | OK |   |
| 2. Power, 24 VDC (amps) | MDF | IDF-1 | IDF-2 | Notes |
| LM-C2 boards | 0.35 | 0.35 | 0.35 |   |
| LM-R2 boards | 1.28 | 0.64 | 1.28 |   |
| LM-IN16 boards | 0 | 0 | 0.25 |   |
| RDR-20 readers | 0.84 | 0.56 | 0.56 |   |
| RDR-20K readers with keypad | 0.18 | 0.18 | 0.36 |   |
| RDR-LR long-range reader | 0 | 0 | 0.4 | Gate reader counts on the IDF-2 supply (7.3) |
| ES-24 strikes | 0.25 | 0.5 | 0.75 |   |
| Existing strikes that stay | 0.5 | 0.25 | 0 | 0.25 A from the survey |
| EL-MORT locks | 1.2 | 0.4 | 0.8 |   |
| EL-PANIC locks | 0.9 | 0.9 | 0 |   |
| REX-P sensors | 0.03 | 0.06 | 0.09 |   |
| Existing motion sensors that stay | 0.06 | 0.03 | 0 | Current taken as REX-P |
| SND-1 sounders | 0.05 | 0.1 | 0.2 |   |
| Total current, every lock energized | 5.64 | 3.97 | 5.04 | Contacts and duress buttons draw nothing. The gate operator has its own supply |
| Cross-check: boards plus sheet Openings | 5.64 | 3.97 | 5.04 |   |
| Smallest supply rating allowed, A | 7.05 | 4.9625 | 6.3 | Total / 0.8 |
| Power supply | PS-24-10 | PS-24-6 | PS-24-10 | MDF and IDF-2 new. IDF-1 stays; its eight fused outputs must be shared out with care |
| Load as share of rating | 0.564 | 0.6617 | 0.504 | Limit 80 percent |
| Battery needed, Ah | 28.2 | 19.85 | 25.2 | Total x 4 hours x 1.25 |
| Battery set | BAT-35 | BAT-24 | BAT-35 | All three new. BAT-35 needs its own battery cabinet |
| 3. PoE and switch ports | MDF | IDF-1 | IDF-2 | Notes |
| Cameras, W | 68 | 60 | 213 | V06 and V07 run from GW-4 at the gate, not from IDF-2 |
| IC-10 intercom, W | 12 | 0 | 0 | 101 at the MDF. The gate intercom runs from GW-4 |
| Security PoE, W | 80 | 60 | 213 |   |
| PoE in use today, W | 402 | 168 | 142 | IT, March 13. Phones, wireless and printers |
| Budget of the switch there today, W | 740 | 370 | 370 | IT, March 13 |
| Total PoE on the switch there today, W | 482 | 228 | 355 |   |
| Limit, 80 percent of budget, W | 592 | 296 | 296 |   |
| PoE check on the switch there today | OK | OK | NO |   |
| Ports needed: cameras, intercom, controller, recorder | 9 | 6 | 21 | MDF: 6 cameras, intercom, LM-C2, REC-96 |
| Free ports today | 14 | 8 | 9 | IT, March 13 |
| Port check on the switch there today | OK | OK | NO | IDF-2 fails on both PoE and ports, so IT adds a switch |
| 4. Added switch and gate switch | IDF-2, added 24-port | Gate, GW-4 |   | Notes |
| Security PoE, W | 213 | 40 |   | IDF-2: all 20 cameras and the LM-C2 go on the added switch. Gate: V06, V07 and the IC-10 |
| Budget, W | 370 | 120 |   | 24-port PoE+ model stocked by IT; GW-4 from SS-07A |
| Limit, 80 percent, W | 296 | 96 |   |   |
| PoE check | OK | OK |   |   |
| Ports needed | 21 | 3 |   | GW-4 reaches IDF-2 over FO-6 on its fiber uplink |
| Ports on the switch | 24 | 4 |   |   |
| Port check | OK | OK |   |   |

**Sheet: Recording and network**

| Recording, wide area network and licenses |   |   |   |   |
|---|---|---|---|---|
| Recorded 24 hours a day at 15 frames per second, decimal terabytes. Bit rates: measured for the cameras that stay, listed for the rest. |   |   |   |   |
| 1. Storage | Kept 30 days | Kept 90 days | Total | Notes |
| Views | 21 | 12 | 33 | 90 days: gate V06, V07; dock and ramp V10 to V15; cage V16 to V18; recall hold V19 |
| Bit rate, Mbps | 80 | 36.5 | 116.5 |   |
| Storage, TB | 25.92 | 35.478 | 61.398 | Mbps x 86,400 s / 8 / 1,000,000 x days |
| Cross-check against sheet Cameras, TB |   |   | 61.398 |   |
| Recorder size needed, TB |   |   | 73.6776 | 1.2 x storage (8.4) |
| 2. Where to record | Needed | Available | Check | Notes |
| Promenade Street: circuit, Mbps | 116.5 | 40 | NO | Recording alone needs almost three times the security allowance. IT cannot raise it this year |
| Promenade Street: cluster space, TB | 61.398 | 41 | NO | Short even before the 1.2 margin |
| Harborside, one REC-96: space, TB | 73.6776 | 96 | OK | REC-48 is too small. REC-192 is more than is needed |
| Harborside, one REC-96: incoming rate, Mbps | 116.5 | 300 | OK |   |
| MDF rack space for REC-96, U | 2 | 9 | OK | IT, March 13 |
| MDF UPS, W, 30 minutes: recorder plus added PoE | 600 | 1500 | OK | REC-96 at 520 W plus the MDF cameras and intercom |
| Storage that one REC-96 could still take on, TB |   | 18.602 |   | Room for later cameras, keeping the 1.2 margin |
| Result: record at Harborside on one REC-96 in the MDF, joined to Northlight. |   |   |   |   |
| 3. Live viewing from Promenade Street | Streams | Mbps each | Mbps | Notes |
| Full streams at the highest camera rate | 4 | 6 | 24 | SS-07, 8.6 |
| Low-resolution streams | 12 | 0.5 | 6 | SS-07, 8.6 |
| Live viewing in total |   |   | 30 |   |
| Left for recorded playback within 40 Mbps |   |   | 10 | Limit all Harborside traffic to 40 Mbps in Northlight and on the circuit |
| Check against the 40 Mbps allowance |   |   | OK |   |
| 4. Recorded traffic inside the building | Cameras | Mbps |   | Notes |
| MDF | 6 | 22 |   | Closet fiber is 10 Gbps |
| IDF-1 | 5 | 20 |   | Closet fiber is 10 Gbps |
| IDF-2 | 20 | 69 |   | On the added switch |
| GW-4 | 2 | 5.5 |   | Gate, over FO-6 to IDF-2 |
| 5. Licenses | Needed | Unassigned | To obtain | Notes |
| Lockmere reader licenses | 19 | 12 | 8 | Sold in blocks of 8, so one block. One license is left over |
| Northlight camera licenses | 33 | 45 | 0 | None to buy |
| Northlight recording server | 1 | Covered | 0 | Covered by the company agreement |
| 6. Network rules for every security device |   |   |   |   |
| All devices on the security VLAN, with 802.1X certificates. The VLAN is ready on April 24. |   |   |   |   |
| No device has a direct connection to the internet. |   |   |   |   |
| The integrator connects through the IT remote access gateway only. |   |   |   |   |

**Sheet: Integration matrix**

| Integration matrix by event |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| What each event does in Lockmere (access control), Northlight (video) and at the door. Priorities are those of SS-07, 10.1. For priorities 1 and 2 the view comes up at the SOC by itself, starting 30 seconds before the event, and is bookmarked. "Site plan" = no agreed camera sees the point. |   |   |   |   |   |   |   |   |
| No. | Event | Opening or point | What sets it off | Priority | At the building | Camera view called up | Who is told | How it is connected; notes |
| Priority 1: life safety and duress |   |   |   |   |   |   |   |   |
| 1 | Duress, reception | AP-7 | Button pressed, any hour | 1 | Silent | V02 | SOC | Input at MDF |
| 2 | Duress, check-in window | AP-8 | Button pressed, any hour | 1 | Silent | V05 | SOC | Input at IDF-2 |
| 3 | Duress, cage clerk | AP-9 | Button pressed, any hour | 1 | Silent | V16 | SOC | Input at IDF-2 |
| 4 | Entrapment, freezer F1 | AP-1 | Button pressed, any hour | 1 | Horn, as now | V26 | SOC; text to shift lead | Dry contact to IDF-2 |
| 5 | Entrapment, cooler C1 | AP-2 | Button pressed, any hour | 1 | Horn, as now | V27 | SOC; text to shift lead | Dry contact to IDF-2 |
| 6 | Entrapment, cooler C2 | AP-3 | Button pressed, any hour | 1 | Horn, as now | Site plan | SOC; text to shift lead | Dry contact to IDF-1. No camera in C2 |
| 7 | Refrigerant leak | AP-4 | General alarm relay closes | 1 | Horns and strobes, as now | Site plan | SOC | Dry contact to IDF-1. V28 shows door 110 from outside, on request |
| 8 | Fire alarm | AP-5 | Alarm relay closes | 1 | Fire alarm system, as now | Site plan | SOC, for information; central station as now | Dry contact to MDF. Doors need no release: locks are fail secure and exits are free |
| Priority 2: security |   |   |   |   |   |   |   |   |
| 9 | Door forced | 101 | Opens without card, release or exit | 2 | None | V01 | SOC | Access control to video, in software |
| 10 | Door forced | 102 | Opens without card or exit | 2 | None | V03 | SOC | Access control to video, in software |
| 11 | Door forced | 103 | Opens without card or exit, outside receiving hours | 2 | None | V04 | SOC | Access control to video, in software |
| 12 | Door forced | 110 | Opens without card or exit | 2 | None | V28 | SOC | Access control to video, in software |
| 13 | Door forced | 201 | Opens without card, release or exit | 2 | None | V02 | SOC | Access control to video, in software |
| 14 | Door forced | 202 | Opens without card or exit | 2 | None | V33 | SOC | Access control to video, in software |
| 15 | Door forced | 203 | Opens without card or exit | 2 | None | V25 | SOC | Access control to video, in software |
| 16 | Door forced | 204 | Opens without card or exit | 2 | None | V20 | SOC | Access control to video, in software |
| 17 | Door forced | 205 | Opens without card or exit | 2 | None | V22 | SOC | Access control to video, in software |
| 18 | Door forced | 207 | Opens without card or exit | 2 | None | V23 | SOC | Access control to video, in software |
| 19 | Door forced | 208 | Opens without card or exit | 2 | None | V25 | SOC | Access control to video, in software |
| 20 | Door forced | 211 | Opens without card or exit | 2 | None | V17, V16 | SOC | Access control to video, in software |
| 21 | Door forced | 215 | Opens without card or exit | 2 | None | V19 | SOC | Access control to video, in software |
| 22 | Door forced | 219 | Opens without card or exit | 2 | None | V05 | SOC | Access control to video, in software |
| 23 | Door forced | 206, 213, 216 | Opens without card or exit | 2 | None | Site plan | SOC | No agreed view of these three doors |
| 24 | Exit-only door opened | 104 | Opens, any hour | 2 | Sounder at door until key reset | V29 | SOC | Access control to video, in software |
| 25 | Exit-only door opened | 105, 106 | Opens, any hour | 2 | Sounder at door until key reset | V30 | SOC | Access control to video, in software. Each door reports by its own number |
| 26 | Exit-only door opened | 107 | Opens, any hour | 2 | Sounder at door until key reset | V31 | SOC | Access control to video, in software |
| 27 | Exit-only door opened | 108 | Opens, any hour | 2 | Sounder at door until key reset | V13 | SOC | Access control to video, in software |
| 28 | Exit-only door opened | 109 | Opens, any hour | 2 | Sounder at door until key reset | V10 | SOC | Access control to video, in software |
| 29 | Overhead door open outside hours | D01 to D04 | Opens, or is still open, outside receiving hours | 2 | None | V10 | SOC | Access control to video, in software. Each door reports by its own number |
| 30 | Overhead door open outside hours | D05 to D09 | Opens, or is still open, outside receiving hours | 2 | None | V11 | SOC | Access control to video, in software. Each door reports by its own number |
| 31 | Overhead door open outside hours | D10 to D12 | Opens, or is still open, outside receiving hours | 2 | None | V12 | SOC | Access control to video, in software. Each door reports by its own number |
| 32 | Overhead door open outside hours | D13, D14 | Opens, or is still open, outside receiving hours | 2 | None | V13 | SOC | Access control to video, in software. Each door reports by its own number |
| 33 | Overhead door open outside hours | D15 | Opens, or is still open, outside receiving hours | 2 | None | V14 | SOC | Access control to video, in software. Each door reports by its own number |
| 34 | Overhead door open outside hours | D16 | Opens, or is still open, outside receiving hours | 2 | None | V15 | SOC | Access control to video, in software. Each door reports by its own number |
| 35 | Cargo gate open outside hours | 212 | Opens, or is still open, outside clerk hours | 2 | None | V18, V16 | SOC | Access control to video, in software |
| 36 | Exit from cage without a card | 211 | Inside lever used with no card out just before | 2 | Sounder at gate until key reset; gate opens freely | V17, V16 | SOC | Access control to video, in software. A card out first keeps the sounder quiet |
| 37 | Vehicle gate forced | 111 | Gate leaves closed position with no tag, release or exit loop | 2 | None | V07, V06 | SOC | Access control to video, in software |
| Priority 3: attention |   |   |   |   |   |   |   |   |
| 38 | Door held open, 30 s | 101, 102, 103, 110, 201, 202, 203, 204, 206, 207, 211, 213, 215, 216 | Open more than 30 seconds | 3 | None | On request | SOC | In Lockmere |
| 39 | Door held open, 60 s | 205, 208, 219 | Open more than 60 seconds | 3 | None | On request | SOC | In Lockmere. Cart traffic |
| 40 | Three denied cards | Any reader | Three denied cards at one reader in five minutes | 3 | None | On request | SOC | In Lockmere |
| 41 | Fire alarm trouble | AP-6 | Trouble relay opens | 3 | Fire alarm system, as now | On request | SOC, for information; central station as now | Dry contact to MDF |
| Priority 4: system condition |   |   |   |   |   |   |   |   |
| 42 | Controller offline | MDF, IDF-1, IDF-2 | LM-C2 stops reporting | 4 | None | None | SOC | Lockmere |
| 43 | Camera offline | V01 to V33 | Camera stops reporting | 4 | None | None | SOC | Northlight |
| 44 | Recorder offline | REC-96, MDF | Recorder stops reporting | 4 | None | None | SOC | Northlight |
| 45 | Supply on battery | MDF, IDF-1, IDF-2 | Power fault terminals | 4 | None | None | SOC | Own terminals on LM-C2; uses no alarm input |
| 46 | Cabinet opened | MDF, IDF-1, IDF-2 | Cabinet tamper terminals | 4 | None | None | SOC | Own terminals on LM-C2; uses no alarm input |
| Not alarms: calls, entries and schedules |   |   |   |   |   |   |   |   |
| 47 | Intercom call, main entrance | 101 | Call button | None | Release of 101 by the person who answers | V01 | Reception, 08:00 to 17:00, Monday to Friday; SOC at other times | SIP over the security VLAN. Door released from the Lockmere screen |
| 48 | Intercom call, truck gate | 111 | Call button | None | Gate opened by the person who answers | V07, V06 | Check-in window in receiving hours; SOC at other times | SIP over the security VLAN. Gate opened from the Lockmere screen |
| 49 | Company tractor at gate | 111 | Windshield tag read by RDR-LR | None | Gate opens without a stop | V06, V07 bookmarked | No one | Plate and tag read are found together in Northlight |
| 50 | Card in or out, cage | 211 | Card accepted | None | Gate unlocks (in); exit recorded (out) | V17 bookmarked | No one | Report of who went in and out, with times |
| 51 | Card accepted, other doors | All readers | Card accepted | None | Door unlocks | Door view bookmarked, if there is one | No one | Access control to video, in software |
| 52 | Visitor release | 101, 201 | Reception releases from its Lockmere screen | None | Door unlocks once | V01, V02 bookmarked | No one | Access control to video, in software |

… (9 more rows in the original file)

**Sheet: Equipment totals**

| Equipment totals by model |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counts are read from the schedules. "New" is what Tockwotton supplies. "Stays" is the same or like equipment kept in use. No spares are included. |   |   |   |   |   |   |   |   |   |
| Model | Description | MDF | IDF-1 | IDF-2 | Gate | New, to supply | Stays in use | Total in service | Notes |
| Controllers and power |   |   |   |   |   |   |   |   |   |
| LM-C2 | Intelligent controller | 1 | 1 | 1 | 0 | 2 | 1 | 3 | IDF-1 board stays, dealer label, update to 1.32 |
| LM-R2 | Two-reader interface board | 4 | 2 | 4 | 0 | 8 | 2 | 10 | Both IDF-1 boards stay, update to 1.32 |
| LM-IN16 | Input board | 0 | 0 | 1 | 0 | 1 | 0 | 1 |   |
| PS-24-10 | 24 VDC supervised supply, 10 A | 1 | 0 | 1 | 0 | 2 | 0 | 2 |   |
| PS-24-6 | 24 VDC supervised supply, 6 A | 0 | 1 | 0 | 0 | 0 | 1 | 1 |   |
| BAT-35 | Battery set, 35 Ah, own cabinet | 1 | 0 | 1 | 0 | 2 | 0 | 2 |   |
| BAT-24 | Battery set, 24 Ah | 0 | 1 | 0 | 0 | 1 | 0 | 1 | Replaces the 7 Ah set of 2021 |
| Readers, locks and door devices |   |   |   |   |   |   |   |   |   |
| RDR-20 | Card reader | 6 | 4 | 4 | 0 | 14 | 0 | 14 |   |
| RDR-20K | Card reader with keypad | 1 | 1 | 2 | 0 | 4 | 0 | 4 | 202, 203, 204 and 211 in |
| RDR-LR | Long-range vehicle reader | 0 | 0 | 0 | 1 | 1 | 0 | 1 | At gate 111, wired to IDF-2 |
| EL-PANIC | Electric latch retraction kit and panic bar | 1 | 1 | 0 | 0 | 2 | 0 | 2 | 101, 110. One active leaf each |
| EL-MORT | Electrified mortise lock | 3 | 1 | 2 | 0 | 6 | 0 | 6 | 201, 205, 206, 208, 211, 219 |
| ES-24 | Electric strike | 1 | 2 | 3 | 0 | 6 | 0 | 6 | 103, 203, 204, 213, 215, 216 |
| Existing strike | 24 VDC fail-secure strike, 0.25 A | 2 | 1 | 0 | 0 | 0 | 3 | 3 | 102, 202, 207 |
| REX-P | Motion request-to-exit sensor | 1 | 2 | 3 | 0 | 6 | 0 | 6 | Only where the lock has no switch of its own |
| Existing PIR | Motion request-to-exit sensor | 2 | 1 | 0 | 0 | 0 | 3 | 3 | 102, 202, 207. To be tested |
| SND-1 | Local door alarm sounder | 1 | 2 | 4 | 0 | 7 | 0 | 7 | 104 to 109 and 211 |
| DPS-C | Concealed door contact | 2 | 3 | 7 | 0 | 12 | 0 | 12 | Swing doors |
| DPS-S | Surface door contact | 0 | 0 | 1 | 0 | 1 | 0 | 1 | Sliding gate 212 |
| DPS-OH | Overhead door contact | 0 | 0 | 8 | 0 | 8 | 0 | 8 | D09 to D16 |
| Existing contact | Door contact | 6 | 4 | 9 | 0 | 0 | 19 | 19 | Eleven doors and D01 to D08 |
| DU-1 | Duress button | 1 | 0 | 2 | 0 | 3 | 0 | 3 |   |
| Gate 111, existing | Operator, limit switch and exit loop, one set | 0 | 0 | 0 | 1 | 0 | 1 | 1 |   |
| Plain panic bar | Inactive leaf of pair 101 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | Called for by the EL-PANIC note in SS-07A. No model listed; Tockwotton to propose one to match |
| Cameras |   |   |   |   |   |   |   |   |   |
| CAM-D4 | 4 MP dome | 3 | 1 | 12 | 0 | 16 | 0 | 16 |   |
| CAM-B4 | 4 MP bullet, infrared | 1 | 1 | 3 | 1 | 6 | 0 | 6 | V07, V26, V27, V28, V29, V31 |
| CAM-B8 | 8 MP bullet, infrared | 1 | 1 | 2 | 0 | 4 | 0 | 4 | V08, V09, V30, V32 |
| CAM-LPR | License plate camera | 0 | 0 | 0 | 1 | 1 | 0 | 1 | V06 |
| Existing 2 MP | 2 MP IP camera, 2021 or 2022 | 1 | 2 | 3 | 0 | 0 | 6 | 6 | C01, C09, C11, C13, C14, C15 |
| Cameras in all |   | 6 | 5 | 20 | 2 | 27 | 6 | 33 |   |
| Recording, intercom and gate network |   |   |   |   |   |   |   |   |   |
| REC-96 | Northlight recording server, 2U | 1 | 0 | 0 | 0 | 1 | 0 | 1 | MDF rack |
| IC-10 | SIP intercom | 1 | 0 | 0 | 1 | 2 | 0 | 2 | 101 and 111 |
| GW-4 | Hardened switch, 4 PoE+ ports | 0 | 0 | 0 | 1 | 1 | 0 | 1 | Gate cabinet; uses the 120 V there |
| FO-6 | 6-strand outdoor single-mode fiber, ft |   |   |   | 550 | 550 | 0 | 550 | IDF-2 to the gate cabinet, in the 2 in. conduit. Add slack |
| New cable, by run length |   | MDF | IDF-1 | IDF-2 | Gate | Total, ft |   |   | Notes |
| Openings | Survey run of each opening marked New, ft | 235 | 325 | 2465 | 550 | 3575 |   |   | One run for each opening; number of cables by the integrator. Gate: reader, position, loop and open command |
| Alarm points | Survey run of AP-1 to AP-9, ft | 355 | 205 | 920 | 0 | 1480 |   |   |   |
| Cameras, Cat 6 | Survey run of each view marked New, ft | 445 | 270 | 2555 | 0 | 3270 |   |   | Plus about 135 ft for the IC-10 at 101 and short outdoor leads at the gate |
| Supplied by IT |   | MDF | IDF-1 | IDF-2 | Gate | Quantity |   |   | Notes |
| 24-port PoE+ switch | 370 W, IT stock model | 0 | 0 | 1 | 0 | 1 |   |   | Carries the 20 cameras and LM-C2 at IDF-2 |
| Lockmere licenses | Reader licenses, block of 8 |   |   |   |   | 1 |   |   | Seven short: 19 needed, 12 unassigned |
| Desk phones | SIP phone for intercom calls |   |   |   |   | 2 |   |   | Reception and check-in window |
| Workstations | PC for Lockmere and Northlight, if none is there |   |   |   |   | 3 |   |   | Reception, check-in window, Security room |

**Sheet: To confirm**

| Points to confirm, and what this design assumes meanwhile |   |   |   |   |
|---|---|---|---|---|
| None of these changes the recommendation. Items 1 to 9 can change the price, so Tockwotton should settle them at its site visit and show any extra as a separate line. |   |   |   |   |
| No. | Where | What to confirm | What the design assumes | Who answers |
| 1 | 205 | The strike comes out and a mortise lock goes in. Can a mortise pocket be cut in this 90 min door without losing the fire label? | It can, under the door maker's or label service's rules. If not, a labeled door already cut for the lock is needed. | Facilities, with a fire door inspector |
| 2 | 201 | Is the aluminum stile wide enough for EL-MORT? The door has no latch today. | It is. If not, a wider-stile door or another listed lock must be agreed with Corporate Security. | Tockwotton, at site visit |
| 3 | 101, 110 | Both are pairs. SS-07 counts one contact and one exit switch. Can the inactive leaf be opened by itself? | It cannot without the active leaf showing. If it can, wire a second contact and exit switch to the same inputs; the number of inputs does not change. | Tockwotton, at site visit |
| 4 | 101, 102, 201, 202, 205, 207, 208 | Number of pairs and wire size. The survey proves at least three pairs. Reader, lock, contact and exit signal together need about five. Lock current at 101 is 0.9 A over 135 ft. | Present cable is enough. Where it is not, pull new. | Tockwotton, at site visit |
| 5 | 102, 202, 207 | Motion exit sensors. The survey marks the contacts "OK" but gives no test result for these. | They test good. If one fails, fit REX-P. | Tockwotton, at site visit |
| 6 | Cameras with Cat 6 today | The survey tested door cable, not camera cable. Thirteen runs are to be used again (six cameras that stay, seven replaced). | They certify for PoE+. If one fails, pull new. | Tockwotton, at site visit |
| 7 | V04, V16, V22, V27 | Runs of 285 to 290 ft, rounded to 5 ft, against a limit of 295 ft. | They measure within the limit. If not, move to another closet or use fiber. | Tockwotton, at site visit |
| 8 | AP-1, AP-2, AP-3 | Each button has one contact, which sounds the horn. Is there a second contact for the SOC? | A second contact or a relay can be added so that a fault on one circuit leaves the other working. | Refrigeration contractor |
| 9 | 211, 212 | Does the cage mesh run up to the ceiling or have a top? Can a hand reach the inside lever of 211 through the mesh? | The cage is closed at the top. A solid steel plate is fitted beside the lever, by Facilities. | Facilities |
| 10 | Gate cabinet | Is its 120 V supply backed up? If not, the gate cameras and intercom stop in a power cut. | Not backed up. Facilities may wish to add a small UPS. | Facilities |
| 11 | Old burglar panel | Its monitoring contract ends April 30. Between then and cutover its alarms reach no one outside the building. | Officer on post covers the gap, or the contract is extended. No cutover date is assumed. | Facilities |
| 12 | 206, 213, 216, cooler C2, machine room | No agreed view shows these points, so a priority 1 or 2 event there brings up the site plan. | The 33 agreed views stand. Later cameras fit on the recorder. | Director, Corporate Security |
| 13 | 207, 208 | Which side the reader is on. The survey does not say. | New reader goes on the same side as the present one. | Site General Manager |
| 14 | 101 | Who answers the intercom from 08:00 to 17:00. The meeting settled after-hours calls only. | Reception, Monday to Friday; the SOC at all other times. | Site General Manager |
| 15 | Site code HBR | The default access group. The code alone cannot tell office staff from hourly staff. | Default is door 102 only. The site adds all other doors by role. | HR Systems and Site General Manager |
| 16 | AP-1, AP-2, AP-3 | Who gets the text on Sunday, when there may be no shift lead. | The refrigeration check person and the officer on post. | EHS Manager |
| 17 | V27 | Cooler C1 is at 34 F, within the CAM-D4 rating, but coolers are damp and CAM-D4 is listed for dry rooms. | CAM-B4. A CAM-D4 would draw 4 W less; nothing else would change. | Director, Corporate Security |
| 18 | IDF-2 and MDF | A fiber port at IDF-2 for the gate, beside the present uplinks. | IT has one. IT has said it will patch the fiber. | IT |
| 19 | 103 | Who may open it by card outside receiving hours. The meeting did not say. | Dock staff. | Site General Manager |
| 20 | Old server, DVR, camera SD cards | Who wipes them. They hold the former owner's cardholder records and video. | IT wipes them before disposal. | IT |

**Sheet: Device data**

| Device data used in the calculations |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From SS-07A, January 12, 2026. Rows marked "Survey" are equipment that stays; figures from the March 11 survey. The other sheets look up these values. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Description | Current at 24 V, A | Reader ports | Alarm inputs | Relay outputs | Horizontal pixels | Vertical pixels | Lens, min deg | Lens, max deg | Bit rate, Mbps | PoE, W | Rated temp. | Source |
| LM-C2 | Intelligent controller | 0.35 | 2 | 8 | 4 |   |   |   |   |   |   |   | SS-07A |
| LM-R2 | Two-reader interface board | 0.32 | 2 | 8 | 6 |   |   |   |   |   |   |   | SS-07A |
| LM-IN16 | Input board | 0.25 | 0 | 16 | 2 |   |   |   |   |   |   |   | SS-07A |
| RDR-20 | Card reader | 0.14 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| RDR-20K | Card reader with keypad | 0.18 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| RDR-LR | Long-range vehicle reader | 0.4 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| REX-P | Motion request-to-exit sensor | 0.03 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| SND-1 | Local door alarm sounder | 0.05 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| DPS-C | Concealed door contact | 0 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| DPS-S | Surface door contact | 0 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| DPS-OH | Overhead door contact | 0 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| DU-1 | Duress button | 0 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| ES-24 | Electric strike | 0.25 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| EL-MORT | Electrified mortise lock | 0.4 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| EL-PANIC | Electric latch retraction kit and panic bar | 0.9 |   |   |   |   |   |   |   |   |   |   | SS-07A |
| CAM-D4 | 4 MP dome |   |   |   |   | 2688 | 1520 | 30 | 104 | 3 | 9 | 14 to 122 F | SS-07A |
| CAM-B4 | 4 MP bullet, infrared |   |   |   |   | 2688 | 1520 | 30 | 104 | 3 | 13 | -40 to 140 F | SS-07A |
| CAM-B8 | 8 MP bullet, infrared |   |   |   |   | 3840 | 2160 | 44 | 108 | 6 | 18 | -40 to 140 F | SS-07A |
| CAM-LPR | License plate camera |   |   |   |   | 1920 | 1080 | 9 | 30 | 2.5 | 15 | -40 to 140 F | SS-07A |
| Existing strike | 24 VDC fail-secure strike | 0.25 |   |   |   |   |   |   |   |   |   |   | Survey |
| Existing PIR | Motion sensor; current taken as REX-P | 0.03 |   |   |   |   |   |   |   |   |   |   | Survey |
| Existing contact | Door contact | 0 |   |   |   |   |   |   |   |   |   |   | Survey |
| Existing operator | Gate 111; own 120 V supply | 0 |   |   |   |   |   |   |   |   |   |   | Survey |
| Existing limit switch | Gate 111 | 0 |   |   |   |   |   |   |   |   |   |   | Survey |
| Existing 2 MP | 2 MP IP camera, H.264, measured |   |   |   |   | 1920 | 1080 | 32 | 100 | 4 | 10 | 14 to 122 F or wider | Survey |
| Opening type (SS-07, 4) | Readers | Inputs | Outputs |   |   |   |   |   |   |   |   |   |   |
| P1 | 1 | 2 | 1 |   |   |   |   |   |   |   |   |   |   |
| P2 | 0 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |
| P3 | 0 | 1 | 0 |   |   |   |   |   |   |   |   |   |   |
| R1 | 1 | 2 | 1 |   |   |   |   |   |   |   |   |   |   |
| R2 | 1 | 2 | 1 |   |   |   |   |   |   |   |   |   |   |
| R3 | 2 | 2 | 2 |   |   |   |   |   |   |   |   |   |   |
| V1 | 1 | 2 | 1 |   |   |   |   |   |   |   |   |   |   |
| M0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| Purpose (SS-07, 8) | Minimum pixels per ft |   |   |   |   |   |   |   |   |   |   |   |   |
| Identify | 76 |   |   |   |   |   |   |   |   |   |   |   |   |
| Recognize | 38 |   |   |   |   |   |   |   |   |   |   |   |   |
| Observe | 19 |   |   |   |   |   |   |   |   |   |   |   |   |

## Harborside\_Security\_Recommendation\_Report.docx

[Open the file](output/Harborside_Security_Recommendation_Report.docx) · Word document, 642 KB

**To:** Jonathan Stallworth, Director, Supply Chain Facilities

**From:** Corporate Security

**Date:** March 25, 2026

**With this report:** Harborside_Security_Design_Workbook.xlsx

#### 1. Recommendation

We recommend that you release the Harborside security work on the design in this report and its workbook. It meets company standard SS-07 and the requirements settled at the March 12 meeting. In answer to your four questions:

- **What can stay.** The controllers and power supply fitted on the commissary side in 2021, three of the seven electric locks, 19 of the 20 door contacts, the truck gate operator, and six of the 22 cameras. All card readers, the 2012 controllers, the burglar panel and the video recorder must go.

- **How the building is tied in.** Harborside becomes a site in the company's access control system (Lockmere) and video system (Northlight), watched by the Security Operations Center (SOC). Staff records come from PeopleLine. No stand-alone system is kept.

- **Where video is recorded.** At Harborside, on one recording server in the main closet (MDF). Promenade Street has neither the circuit capacity nor the disk space. The SOC still sees all live and recorded video.

- **What others must provide.** Your group: chiefly an answer on fire door 205, some door work, permits, and your service contractors. Information Technology: chiefly one more network switch, reader licenses, and a fiber connection for the gate. Section 5 has both lists.

**We ask you to agree to** (1) the division between what stays and what is replaced, in section 2; (2) recording at Harborside; and (3) the list for your group in section 5. Both files can then go to Tockwotton Electronic Systems for pricing.

#### 2. What stays, what is replaced, what is new

The three telecom closets are the MDF (offices and west side), IDF-1 (commissary) and IDF-2 (warehouse, dock, cage and driver lobby). Opening and view numbers are those of the March 11 survey.

| **Item**                             | **Stays**                                                       | **Replaced**                                                                              | **New**                                                              |
|--------------------------------------|-----------------------------------------------------------------|-------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| **Controllers**                      | IDF-1: one LM-C2 and two LM-R2 boards, updated to firmware 1.32 | MDF: both 2012 Corvane units, by one LM-C2 and four LM-R2                                 | IDF-2: one LM-C2, four LM-R2 and one LM-IN16                         |
| **24 V power**                       | IDF-1: PS-24-6 supply                                           | MDF: 2012 supply, by PS-24-10. IDF-1: batteries                                           | IDF-2: PS-24-10. Batteries at MDF and IDF-2                          |
| **Readers (19)**                     | None                                                            | 7 card readers, and the keypad at gate 111                                                | 11, at 103, 110, 203, 204, 206, 211 (in and out), 213, 215, 216, 219 |
| **Locks on card doors (17)**         | Strikes at 102, 202, 207                                        | 8: magnetic locks at 101, 201, 208; strike at 205; mechanical locks at 110, 206, 211, 219 | 6 strikes, at 103, 203, 204, 213, 215, 216                           |
| **Contacts on doors and gates (41)** | 11 doors, D01 to D08, and the limit switch at gate 111          | 107, broken                                                                               | 20, including D09 to D16 and cage gate 212                           |
| **Exit door sounders (7)**           | None                                                            | None                                                                                      | 104 to 109, and cage gate 211                                        |
| **Cameras (33 views)**               | 6: V01, V12, V20, V22, V23, V24                                 | 15: V02, V03, V05, V08 to V11, V15, V21, V25, V26, V28, V30 to V32                        | 12: V04, V06, V07, V13, V14, V16 to V19, V27, V29, V33               |
| **Gate 111**                         | Operator, limit switch, exit loop, conduit                      | Keypad, by a windshield tag reader                                                        | Intercom, two cameras, outdoor switch, 550 ft of fiber               |
| **Duress, intercom**                 | None                                                            | None                                                                                      | 3 duress buttons; intercoms at 101 and 111                           |

Removed and not replaced: the burglar alarm panel, the old server with its 214 cardholder records, and the lunchroom camera. The old video recorder gives way to the new one. Doors 209, 210, 214, 217, 218 and 220 have no work. No lock is added to any cold room.

##### Why equipment has to go

- **Readers.** None uses the secure OSDP wiring that SS-07 requires, and five are 125 kHz, which no company site accepts.

- **Locks.** Magnetic locks are not allowed. The strike at 205 runs on 12 V and shows no fire listing on a 90-minute door.

- **Cameras.** Eight of those serving agreed views are analog, one was made in 2018, and one is not rated for the freezer. Five others are sound but too coarse for their views: the truck court (V08, V09), the west and center dock (V10, V11) and the north wall (V30). Those five go to the spares shelf.

- **Burglar panel.** With an officer on post at all hours, its contacts belong in the access control system.

Every door in an exit path will open from inside with one motion and no card, with power on or off. The workbook shows the decision for each of the 47 openings and 33 views; Appendices A and B show them on the survey sketches.

#### 3. How the building is tied in

Figure 1 shows the connections. In practice they will work as follows.

- **Doors and video.** Any forced door, emergency exit, or dock door opened outside its hours brings its camera view up at the SOC, starting 30 seconds before the event. Each dock door reports by its own number.

- **Emergency exits 104 to 109.** The door sounds and the SOC is told each time one is opened, at any hour.

- **Truck gate 111.** Tagged company tractors are let in without stopping. Vendor drivers call by intercom: the check-in window answers in receiving hours, the SOC at other times. A plate camera records every inbound truck.

- **Cage 211 and 212.** A card and PIN to go in and a card to go out give a record of who and when. The inside lever always opens; used without a card, it sounds an alarm. Gate 212 alarms if it is open when the clerk is off duty.

- **Cold rooms, refrigerant, fire.** The entrapment buttons, the refrigerant leak panel and the fire panel report to the SOC. Their horns and the fire alarm central station contract stay as they are. An entrapment call also sends a text to the shift lead.

- **People.** From May 1, site code HBR brings new hires and transfers into Lockmere overnight, and stops cards within the hour on termination. Agency staff and contractors go in by sponsor form, for 90 days at most. Nobody from the previous owner's records is loaded.

- **Kept apart.** Time clocks, refrigeration controls and building controls are not connected.

Three doors (206, 213, 216), cooler C2 and the machine room have no agreed camera view. An alarm there brings up the site plan instead. We have not added cameras beyond the 33 agreed.

(picture: Block diagram: Harborside closets and gate cabinet connected over the company circuit to PeopleLine, Lockmere, Northlight and the SOC at Promenade Street)

Figure 1. Harborside in the company systems. Closet figures are from the workbook, sheet Closet loads.

#### 4. Where video is recorded

The 33 cameras produce 116.5 Mbps around the clock. Keeping 12 views for 90 days and 21 for 30 days takes 61.4 TB; with the margin SS-07 requires, 73.7 TB.

|                    | **Promenade Street**                                             | **Harborside (recommended)**                                                                  |
|--------------------|------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| **Circuit**        | Needs 116.5 Mbps. Security may use 40. **Does not fit**          | Recording stays in the building. Live viewing needs 30 Mbps of the 40                         |
| **Disk space**     | Needs 61.4 TB before any margin. 41 TB is free. **Does not fit** | One REC-96 server holds 96 TB, against 73.7 TB needed                                         |
| **Room and power** | Not the limit                                                    | Takes 2U of the 9U free, and 520 W of the 1,500 W the UPS can carry                           |
| **Use by the SOC** | Live and recorded                                                | Live and recorded, with 10 Mbps left for playback while live viewing is at its full allowance |

Information Technology cannot raise the 40 Mbps this year. More disk at Promenade Street would therefore not change the answer.

#### 5. What others must provide

##### Supply Chain Facilities

| **What**                                                                                                                                                                       | **Where**                            | **When**                         |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|----------------------------------|
| Answer from a fire door inspector: can the 90-minute door take a mortise lock without losing its label? If not, a labeled door already cut for the lock                        | 205                                  | Before pricing closes            |
| New door closer. Solid steel plate beside the inside lever, so it cannot be reached through the mesh                                                                           | 103; 211                             | Before those doors are cut over  |
| Floor machine charger moved out of the closet, as arranged with Ms. Cook                                                                                                       | IDF-2 (204)                          | April 3                          |
| 120 V for the new supplies, and at the gate cabinet. The survey shows no backup power at the gate; consider a small UPS                                                        | MDF, IDF-2, gate                     | Before installation              |
| Permits and any notice to the fire marshal for the change of locks                                                                                                             | All electric locks                   | Before installation              |
| Your contractors to connect their panels: fire alarm (two spare relays), refrigeration (leak relay, and a separate contact on each of three entrapment buttons), gate operator | Lobby, machine room, cold rooms, 111 | With the closet that serves each |
| A decision on burglar alarm cover. The previous owner's monitoring contract runs out on April 30; from then until cutover, only the officer on post responds                   | Whole building                       | Before April 30                  |
| Closet keys collected when the card readers go live. List of tagged company tractors                                                                                           | 202, 203, 204; 111                   | At cutover                       |

##### Information Technology

| **What**                                                                                                                                              | **Where**                                      | **When**                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|----------------------------------------|
| One more 24-port PoE+ switch (370 W). The present one would go over both its power limit (355 W against 296 W) and its free ports (21 needed, 9 free) | IDF-2                                          | Before cameras are fitted              |
| Fiber to the gate patched in                                                                                                                          | IDF-2                                          | When the fiber is pulled               |
| Security VLAN, device certificates, and ports: 9 at MDF, 6 at IDF-1, 21 at IDF-2                                                                      | All closets                                    | April 24 (date given by IT)            |
| 2U of rack space and 520 W of UPS power for the recording server                                                                                      | MDF                                            | Before installation                    |
| One block of 8 Lockmere reader licenses: 19 are needed and 12 are on hand. The 33 camera licenses come from the 45 on hand                            | Lockmere                                       | Before the last closet is cut over     |
| A phone for intercom calls, and a Lockmere and Northlight screen, where there is none now                                                             | Reception, check-in window; screen also in 216 | Before the doors and gate are cut over |
| Remote access for Tockwotton, through the IT gateway only. Security traffic held to 40 Mbps                                                           | Network                                        | Before installation                    |
| Old camera switch removed. Old server, recorder drives and camera memory cards wiped                                                                  | Closets, 216                                   | After cutover                          |

Harborside also has to give us the access lists for 207, 211 and 213, and HR Systems the HBR site code by May 1.

#### 6. Points still open

None of these changes the recommendation. The first four below could change the price, so Tockwotton should settle them at its site visit and price any extra as a separate line. All 20 points are in the workbook, sheet To confirm.

| **Point**                                                                                                                          | **What we have assumed**                                                     |
|------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| **Fire door 205** must be cut for a mortise lock.                                                                                  | The label allows it. Otherwise the door is replaced.                         |
| **Door 201** is glass in an aluminum frame with no latch today.                                                                    | The frame is wide enough for the approved mortise lock.                      |
| **Cable to be used again.** The survey proves three pairs to each door; a card door needs about five. Camera cable was not tested. | It is sufficient. Where it is not, new cable is pulled.                      |
| **Entrapment buttons** have one contact each, which sounds the horn.                                                               | A second contact or relay can be added without weakening the horn.           |
| **Main entrance intercom** from 08:00 to 17:00. The meeting settled after-hours calls only.                                        | Reception answers, Monday to Friday; the SOC at all other times.             |
| **Default access** for site code HBR.                                                                                              | Door 102 only. The site adds other doors by role.                            |
| **Entrapment text on Sundays,** when there may be no shift lead.                                                                   | It goes to the person doing the refrigeration check and the officer on post. |
| **Cooler C1 camera (V27).** The standard dome is rated for the temperature but listed for dry rooms.                               | The sealed outdoor camera. Storage is the same.                              |

#### Appendix A. Openings: what stays and what is new

(picture: Floor plan with each opening colored by decision)

Survey sketch SK-1, marked by decision. D01 to D08 keep their contacts and cable, and each gets its own alarm input.

#### Appendix B. Camera views: what stays, what is replaced, what is new

(picture: Floor plan with each camera view colored by decision)

Survey sketch SK-2, marked by decision. The camera model for each view is in the workbook, sheet Cameras.
