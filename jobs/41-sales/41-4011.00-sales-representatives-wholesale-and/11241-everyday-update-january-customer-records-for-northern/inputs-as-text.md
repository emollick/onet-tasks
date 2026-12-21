# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CRM\_Record\_Standard\_SOP-SO-114\_r7.pdf

[Open the file](inputs/CRM_Record_Standard_SOP-SO-114_r7.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
SOP-SO-114 rev 7   CRM Record Standard
Page 1
CRM Record Standard
Ardmore-Pryce Instrument Company, Sales Operations. SOP-SO-114, rev 7, effective 2025-09-01. Applies to all
field and inside technical sales.
1. Load workbook
• One row per record added or changed. Action is A for a new record, U for a change to an existing one.
Records are never deleted.
• On an A row fill every field you have. On a U row fill the key (Acct ID, Contact ID or Serial No) and only the
fields that change. The loader leaves blank cells alone. To empty a field, enter #N/A.
• Multi-value fields (Applications, Gases of Concern) are overwritten whole. Enter the full list as it should read,
separated by a semicolon and a space.
• New accounts and contacts take temporary keys NEW-A01, NEW-C01 and so on. Use the same key
wherever the record is referred to in the workbook.
• Dates are real dates, shown yyyy-mm-dd. Source is the document behind the row: call date, SO number or
RMA number.
• The loader does not calculate. Next Call Due, Next Sensor Due, Next Sensor and Warranty End must be
worked out before loading.
2. Accounts
• Status. Active: has bought from us. Prospect: has not. Inactive: closed, nothing in use. Merged: see below.
• Duplicates and absorbed customers. If two records are the same customer, or one customer has been
taken into another, keep the lower Acct ID. On the other set Status to Merged, fill Merged Into, and empty
Next Call Due. Move all its contacts and units, whatever their status, to the surviving account.
• Change of name or owner. Same site and same people: keep the Acct ID, change the name, and put
"Formerly" and the old name in Remarks.
• Last Contact is the last two-way contact of any kind. An unanswered voicemail does not count. Next Call
Due is Last Contact plus 30 days for tier A, 90 for B, 180 for C. New prospects start at tier C.
• Gases of Concern. Every gas that is stored or used on the site, or that the work or the material gives off in
normal running, whether or not we have an instrument on it. Take a gas off when its source has gone. O2
covers oxygen deficiency and enrichment: inert gas, cryogens, confined space.
• Applications. Every code in section 6 that fits the site today.
• Cal Method is how the customer calibrates our instruments. Leave it empty for prospects. Competitor
Installed is the brand, while it is in use.
3. Contacts
• One record per person. If a person is in twice, keep the lower Contact ID and set the other to Duplicate.
• A person who has gone is set to Left. Do not overwrite the record with the successor. Add the successor as
new.
• A person who moves with the work to another of our accounts keeps the Contact ID and changes Acct ID.
• Role is the first of these that fits: Decision (approves the purchase), Safety, Purchasing, Technical (uses or
looks after the instruments), Accounts Payable.
• A shared mailbox is entered with Last Name "Shared Mailbox" and its function in Title.
4. Installed base
• Serialized products only. Sensors, gas, filters and other consumables are not entered as units. Nothing is
entered before it ships. A unit belongs to the end user, whoever bought it.

--- page 2 of 3 ---
SOP-SO-114 rev 7   CRM Record Standard
Page 2
• Location is where the customer keeps the unit, in the customer's words. If nobody has told us, enter "Not
reported".
• Sensors. S1 to S4 follow the order of the letters in the part number (section 5). Installed is the ship date on a
new unit. When a sensor is changed, it is the date of the change, or the RMA closed date if the depot did it.
Only the sensors changed get a new date.
• Next Sensor Due is the earliest of installed date plus service life over all sensors in the unit, in calendar
months. Next Sensor is the sensor that sets it. If several fall on the same day, list them in channel order with
a slash, e.g. CO/H2S.
• SG2 units have no replaceable sensor. Next Sensor Due is ship date plus 24 months for every gas and Next
Sensor is UNIT. FC8 and DK2 have no sensors and both fields stay empty.
• Warranty End is ship date plus the period in section 5. Sensor changes do not move it.
• Warranty exchange. The old unit is Retired. The new unit is added with the RMA closed date as Ship Date,
the RMA number as SO No, the old serial in Replaces Serial, and the old unit's Warranty End. Use Replaces
Serial for nothing else.
• Last Verified is the latest date that one of us saw the unit, the depot received it or closed the RMA on it, or
the customer listed it in writing. On a new unit it starts as the ship date. A phone call does not count.
• Wrong serial. The serial is the key and cannot be edited. Set the wrong record to Entered in Error and add
the right one, carrying over the history.
Status
Use when
In Service
In use by the customer
Spare
Working, held in reserve
At Depot
Received by our depot, RMA open
Out of Service
On site, not in use, may come back
Lost
Cannot be recovered or found, and customer has given it up
Retired
Finished: scrapped, traded in, exchanged, used for parts or past life and thrown out
Entered in Error
Record should never have existed
When a unit goes to Lost, Retired or Entered in Error, empty Next Sensor Due and Next Sensor so it drops off
the renewal list.
5. Part numbers, service life and warranty
Family
Product
Number reads as
Warranty
PX4
Portable, up to four gases
PX4-[ch 1][ch 2][ch 3][ch 4]-[P pump / D diffusion]
24 months
SG2
Portable, single gas, throwaway
SG2-[gas]
24 months
FT7
Fixed head, single gas
FT7-[gas]
18 months
FC8
Controller for FT7 heads
FC8-[number of channels]
18 months
DK2
Docking station for PX4 and SG2
DK2-[number of bays]
12 months
Letter
Sensor
CRM type
Life, months
L
Combustible, methane cal
LEL
36
V
Combustible, propane cal
LEL-P
36
I
Combustible, infrared
LEL-IR
60
O
Oxygen
O2
24
C
Carbon monoxide
CO
36
H
Hydrogen sulfide
H2S
36

--- page 3 of 3 ---
SOP-SO-114 rev 7   CRM Record Standard
Page 3
Letter
Sensor
CRM type
Life, months
N
Nitrogen dioxide
NO2
24
A
Ammonia
NH3
18
K
Chlorine
CL2
24
S
Sulfur dioxide
SO2
24
E
Carbon dioxide, infrared
CO2
60
T
Ethylene oxide
ETO
24
W
Hydrogen cyanide
HCN
24
G
Hydrogen
H2
24
X
Channel not fitted
leave empty
-
6. Codes
Application
Meaning
BAT
Battery charging or battery room
BEV
Beverage carbonation and dispense gas
BULK
Bulk organics in storage: wood pellets, grain, silage
COM
Boilers, furnaces, kilns
CSE
Confined space entry
DIS
Disinfection with chlorine gas from cylinders (not liquid hypochlorite)
ELS
Gas-insulated electrical switchgear
HAZ
Fire and hazmat response
LAB
Laboratory, inert and cryogenic gas
LKG
Gas leak survey
PRC
Process or packing gas, including dry ice
REF
Refrigeration machinery room, any refrigerant
STR
Sterilization
VEH
Engine vehicles run indoors
WWT
Water or wastewater treatment
Gases: C3H8, CH4, CL2, CO, CO2, ETO, H2, H2O2, H2S, HCN, NH3, NO2, O2, RFG (halocarbon refrigerant,
any), SF6, SO2.
7. Activities and tasks
• One activity per customer per call, visit or email exchange. An unanswered call is logged as Attempt. Contact
ID is the main person dealt with.
• Subject up to 60 characters. Summary up to 255 characters: what was learned or agreed that the next person
to call will need. Not a copy of the notes, and not a list of record changes.
• Tasks: everything we still owe the customer, and every appointment still ahead, at month end. Things
promised and since done are not entered. One row each, with the date we gave the customer. If no date was
given, use the last working day of the month after the call.
```

## CRM\_load\_template.xlsx

[Open the file](inputs/CRM_load_template.xlsx) · Excel workbook, 10 KB

**Sheet: Accounts**

| Action | Acct ID | Account Name | Status | Segment | Tier | Street | City | State | Zip | Main Phone | Applications | Gases of Concern | Cal Method | Competitor Installed | Last Contact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Contacts**

| Action | Contact ID | Acct ID | First Name | Last Name | Title | Role | Office Phone | Mobile | Email | Status | Remarks | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Installed Base**

| Action | Serial No | Acct ID | Part No | Ship Date | SO No | Status | Location | S1 Type | S1 Installed | S2 Type | S2 Installed | S3 Type | S3 Installed | S4 Type | S4 Installed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Activities**

| Acct ID | Contact ID | Date | Type | Subject | Summary |
|---|---|---|---|---|---|

**Sheet: Tasks**

| Acct ID | Contact ID | Task | Due Date | Owner | From Activity Date |
|---|---|---|---|---|---|

**Sheet: Lists**

| Action | Account Status | Tier | Segment | Cal Method | Contact Role | Contact Status | Unit Status | Activity Type | Task Owner | Applications | Gases |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | Active | A | Agriculture | Manual | Decision | Active | In Service | Visit | C Lindqvist | BAT | C3H8 |
| U | Prospect | B | Education | Dock | Safety | Left | Spare | Phone | Inside Sales NM-02 | BEV | CH4 |
|   | Inactive | C | Electric Utility | Depot | Purchasing | Duplicate | At Depot | Email |   | BULK | CL2 |
|   | Merged |   | Fire / Rescue | Distributor | Technical |   | Out of Service | Attempt |   | COM | CO |
|   |   |   | Food &amp; Beverage |   | Accounts Payable |   | Lost |   |   | CSE | CO2 |
|   |   |   | Fuel Distribution |   |   |   | Retired |   |   | DIS | ETO |
|   |   |   | Government |   |   |   | Entered in Error |   |   | ELS | H2 |
|   |   |   | Healthcare |   |   |   |   |   |   | HAZ | H2O2 |
|   |   |   | Manufacturing |   |   |   |   |   |   | LAB | H2S |
|   |   |   | Mining / Remediation |   |   |   |   |   |   | LKG | HCN |
|   |   |   | Municipal Utility |   |   |   |   |   |   | PRC | NH3 |
|   |   |   | Oil &amp; Gas |   |   |   |   |   |   | REF | NO2 |
|   |   |   | Recreation |   |   |   |   |   |   | STR | O2 |
|   |   |   | Telecom |   |   |   |   |   |   | VEH | RFG |
|   |   |   | Transportation |   |   |   |   |   |   | WWT | SF6 |
|   |   |   |   |   |   |   |   |   |   |   | SO2 |

## Call\_notes\_Jan2026\_Lindqvist.docx

[Open the file](inputs/Call_notes_Jan2026_Lindqvist.docx) · Word document, 41 KB

**Call notes, January 2026**

C. Lindqvist, NM-02

**Mon 1/5 High Mesa Propane** (phone, Carla)

Bobtail 2 unit (0512) won't hold zero on O2, second time since fall. Still in warranty. She's shipping it to the depot and I told her to expect an exchange, not a repair. Owe her a call when the new one lands.

**Tue 1/6 Lower Chama Valley WSD** (visit, Steven)

Ray Archuleta retired 12/31. Steven has the superintendent job now, same title Ray had, and he signs. His numbers are the same. New operator to add: Denise Vigil, Operator I, cell 505-555-0140, dvigil@lowerchamawsd.org. She does the bump tests.

Five PX4s on the books, saw four: 0412, 0413, 0415, 0416. 0414 went down the wet well at Lift Station 3 before Thanksgiving and nobody is going in after it. 0413 rides in Denise's truck now ("LS route").

Fixed: headworks and digester gallery heads good, controller good. They're off gas chlorine. Bulk hypo since December, last cylinder went back to the supplier 12/18. The head in the old chlorine room is dead and Steven is scrapping it.

We have them in CRM twice. The other one came from a web store order in '24, three H2S singles and a dock. Same plant, same people. Steven says drop the mailvalle address and use the district one. Saw the dock and singles 5521 and 5523 in the plant lab. 5522 is in somebody's truck, he thinks.

Wants a quote on two more PX4-LOCH-P. Also wants one of us at their confined space refresher on 3/10. Owe him a yes or no on that by 2/20.

**Wed 1/7 Truchas Peak RMC** (visit, Leticia and Andre)

Leticia is Director of Facilities & Biomedical Engineering now, so Andre's shop is under her. Same phones and email.

The EtO sterilizers are gone, pulled in November. Sterile Processing runs two hydrogen peroxide plasma units instead. Both EtO heads are off the wall and going out with the e-waste, 1901 and 1902, looked at them in the box.

Andre put a new O2 cell in the MRI scan room head on 12/19. Calibrated fine with me standing there. MRI equipment room head, boiler room head and controller all OK.

She asked what we'd put in Sterile Processing for the peroxide, and where. Told her by 2/13.

**Thu 1/8 Raton Basin Gas Gathering** (visit, Raymond and Kelly)

They've been bought. As of 1/1 the name is Purgatoire Midstream - Raton Basin. Same yard, same phones. Everybody's email is now first.last@purgatoiremidstream.com. Joan Petrie in AP was let go 12/31, invoices go to the parent's shared AP box, ap@purgatoiremidstream.com, no phone.

Eleven PX4s at the Raton yard, 0640 through 0650, saw them all. The other five are at North compressor, didn't get up there. Brought three back for the depot: 0643 drifts, 0648 has been under a truck tire, 0650 fails bump on O2 and CO.

Twelve new H2S singles ship today for field ops. They replace the twelve from January '24, which run out next week.

Raymond needs our W-9 and insurance cert for the new parent's vendor setup by 1/23. The five at North have O2 coming due and he wants a depot slot for them in March. Owe him dates by 2/27.

**Fri 1/9 Sangre Norte Electric** (phone, Nathan)

Asking about his six at the depot, crews are short. Told him back the week of the 12th.

**Fri 1/9 Rincon Valley Schools** (LVM)

Left voicemail for Harold, annual check-in.

**Mon 1/12 Rincon Valley Schools** (phone, Marvin Tafoya)

Call back on Harold's line from Marvin Tafoya. Harold Cordova retired at Christmas and Marvin is Maintenance Director. Same desk number, cell 505-555-0141, mtafoya@rinconvalleyschools.org.

They opened a new bus barn in the fall. Diesels idle in there with the doors shut on cold mornings and there is no detection in it. Walk-through set for 2/12 at 10.

**Tue 1/13 Picacho Valley Fire** (visit, Larry)

Capt. Joe Maes runs the meters now. Title is Captain / Equipment Officer, cell 575-555-0144, jmaes@picachofire.org. Larry still signs for everything.

Tierra Blanca VFD dissolved 12/31 and is now Picacho Station 3. Orlando Medina came over as Captain, Station 3. Same cell, omedina@picachofire.org. The old Tierra Blanca station phone is shut off, so use the district main number for him. He looks after the meters out there but doesn't buy. Their two PX4s came with them.

Went through every meter with Joe. His list is in the folder and it's right, use it for where things are and for sensor changes, they do their own. 0777 is finished, board is fried. One of the HCN units is wrong in our system: the plate says P2420-0336 and we have 0363. One medic single, 7315, got lost on a call.

Larry is ordering a dock today. He wants a list of every sensor coming due this year for his budget, by 2/13. Inside can run that once the records are fixed.

**Wed 1/14 Moreno Ridge** (visit, Floyd)

Floyd has a new cell, 575-555-0145. Dan Kessler is gone, purchasing is Trish Ortega, same desk line, tortega@morenoridge.com.

Rink: the ammonia chiller was pulled in August. New packaged chiller in the same room runs R-513A. Both old NH3 heads are still on the wall with the power off and he doesn't want to toss them. The ice resurfacer is propane and nothing is watching the rink. He asked if the two NH3 heads can be re-sensored for that. I'll ask the factory, didn't give him a date.

Garage: both CO heads and the NO2 head reading, controller OK. Snowcats are all still diesel. NO2 sensor is past due and he knows it. Saw all three portables.

**Thu 1/15 Mesa Alta Precision** (visit, Layla and Tomas)

Greg Pruitt left in November. Layla Torres is the new EHS Manager, has Greg's desk and cell numbers, ltorres@mesaaltafab.com. She signs the POs now. Tomas is still the hands-on guy.

All four O2 heads working. 2212 is not in Weld bay 1 any more, it's in the new laser room, where they run nitrogen assist gas. Controller OK. They've also put lift truck charging in the back of Bldg C, flooded lead-acid, six chargers. PO is in for two more O2 heads and a head for the charging area.

Saw two of the three portables, 0140 and 0142. 0141 was out on a job.

Layla wants a written cal schedule for the new heads once they're in. No rush, she said.

**Fri 1/16 Lower Chama Valley WSD** (email, Steven)

Sent the quote for two PX4-LOCH-P. PO came back the same afternoon.

**Tue 1/20 Cabresto, Red Dome** (visit, Abebe)

The ten new PX4s came in through Duke City. All ten are in use, went through them with Abebe: 0118 to 0123 water crew, 0124 to 0127 drill crew. Two new docks in the safety trailer, saw both. They bump and cal on the docks from here on.

Of the eight 2021 units, six are boxed up for trade-in. He's keeping 0224 and 0226 as spares in the safety trailer. Saw those two.

New water treatment building started up in December. They feed NaHS to drop the metals out, and the totes sit in a closed room. He asked about fixed heads for it. Owe him a head layout by 2/18.

**Wed 1/21 Cold Fork Brewing** (visit, Jesse)

They've moved. Everything is at 1450 Paseo del Norte Rd, Taos 87571, same phone. Both CO2 heads came along: 3021 in the new bright tank room, 3022 in the cold room. The new one, 3310, is up in the fermentation cellar. All three reading.

The Nordhaven wall unit stayed behind in the old building, so it's all ours now.

They put in a nitrogen generator for the nitro line, in a closet off the cellar, nothing watching it. Told him a CO2 head won't help there. Owe him the right head and where to hang it by 2/6.

**Thu 1/22 Comanche Creek Meats** (visit, Phil)

All four NH3 heads reading low, engine room pair the worst. Put the two new sensor modules in 2044 and 2045, calibrated, good. Blast freezer and loading dock came up with a cal and he'll run those until there's budget. Controller OK.

They started packing with dry ice in the ship room in December, a couple of pallets a day, and he asked what they need in there. Owe him an answer by 2/18.

**Thu 1/22 Northern Sierra College** (visit, Hannah Brandt)

Elaine Whitaker moved to Arizona. Hannah Brandt is Chemistry Lab Manager since 1/12, same desk line, hbrandt@northernsierra.edu.

New cryo lab in Rm 118, LN2 dewars. The four O2 singles on order are for that room. Saw 0390 and 0391. Took 0392 for the depot, display is dead. 0393 was out with Victor. Depot needs a PO before they touch 0392 and Hannah is chasing it. Check with her 2/5.

**Thu 1/22 Purgatoire (Raton Basin)** (email, Raymond)

He has the W-9 and cert, vendor setup is done. New singles are handed out to field ops and the old twelve went in the recycling drum.

**Fri 1/23 High Mesa Propane** (phone, Carla)

Exchange unit landed, it's on Bobtail 2 and zeroing fine. She's happy.

**Mon 1/26 Tusas Mountain Pellet Mill** (visit, Thomas Woods. NEW)

Not in the system. 14 Mill Spur Rd, Tres Piedras 87577, main 575-555-0150. Thomas Woods, Plant Manager, cell 575-555-0151, twoods@tusaspellet.com. He makes the call on equipment.

Wood pellets, two bulk silos and a closed storage building. People go down in the silo pits to clear bridging. They own two Nordhaven 4-gas units, neither calibrated since 2024. Nothing of ours. Showing him a PX4 on 2/19 at 9.

**Tue 1/27 Sangre Norte Electric** (visit, Nathan and Wes)

All six are back from the depot and with their crews. Saw all ten units. The other four have O2 cells overdue and he'll send them in. Owe him RMA numbers by 2/6.

New Arroyo Seco substation went live in December. SF6 breakers, and a closed battery room with flooded lead-acid. The two new PX4s shipping this week go to the Arroyo Seco crew. Wes asked what we have for the battery room and for SF6. We don't make SF6, I'll find him somebody. Told him an answer on both by 2/10.

**Wed 1/28 Mesa Alta Precision** (phone, Layla)

All three new heads are up and talking to the controller. 2871 laser room, 2872 Weld bay 1, 2880 battery charging.

**Thu 1/29 Lower Chama Valley WSD** (phone, Steven)

Both new PX4s arrived. 0205 is on Truck 3, 0206 is at the plant lab.

**Thu 1/29 Ojo Azul** (LVM)

Left voicemail for Monica about this year's cal. Try again 2/4.

**Fri 1/30 Picacho Valley Fire** (phone, Joe)

Dock is set up at Station 1 and they'll cal everything on it now. I'm doing dock training at drill night 2/17, 6:30.

## Depot\_RMA\_NM-02\_Jan2026.csv

[Open the file](inputs/Depot_RMA_NM-02_Jan2026.csv) · CSV table, 3 KB

| RMA No | Acct ID | Customer | Serial No | Part No | Received | Reported Fault | Work Done | Parts Used | Closed | Disposition | Replacement Serial |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R25-1187 | 104027 | Sangre Norte Electric Cooperative | P2324-0901 | PX4-LOCH-P | 2025-12-18 | Fails bump, O2 low | Sensor replaced, calibrated | SN-O2 | 2026-01-13 | RETURNED TO CUSTOMER |   |
| R25-1188 | 104027 | Sangre Norte Electric Cooperative | P2324-0902 | PX4-LOCH-P | 2025-12-18 | Fails bump, O2 low, LEL slow | Sensor replaced, calibrated | SN-O2; SN-LEL | 2026-01-13 | RETURNED TO CUSTOMER |   |
| R25-1189 | 104027 | Sangre Norte Electric Cooperative | P2324-0904 | PX4-LOCH-P | 2025-12-18 | Fails bump, O2 low | Sensor replaced, calibrated | SN-O2 | 2026-01-13 | RETURNED TO CUSTOMER |   |
| R25-1190 | 104027 | Sangre Norte Electric Cooperative | P2324-0905 | PX4-LOCH-P | 2025-12-18 | Fails bump, O2 low | Sensor replaced, calibrated | SN-O2 | 2026-01-13 | RETURNED TO CUSTOMER |   |
| R25-1191 | 104027 | Sangre Norte Electric Cooperative | P2324-0907 | PX4-LOCH-P | 2025-12-18 | Fails bump, O2 low, LEL slow | Sensor replaced, calibrated | SN-O2; SN-LEL | 2026-01-13 | RETURNED TO CUSTOMER |   |
| R25-1192 | 104027 | Sangre Norte Electric Cooperative | P2324-0908 | PX4-LOCH-P | 2025-12-18 | Fails bump, O2 low | Sensor replaced, calibrated | SN-O2 | 2026-01-13 | RETURNED TO CUSTOMER |   |
| R26-0014 | 104078 | High Mesa Propane | P2443-0512 | PX4-VOXX-D | 2026-01-09 | O2 will not hold zero, repeat | Main board fault, warranty exchange |   | 2026-01-20 | WARRANTY REPLACEMENT | P2603-0188 |
| R26-0022 | 104130 | Ocate Mesa Regional Landfill Authority | P2336-0629 | PX4-LOCH-P | 2026-01-12 | CO and H2S no response | Sensor replaced, calibrated | SN-CO; SN-H2S | 2026-01-19 | RETURNED TO CUSTOMER |   |
| R26-0025 | 104085 | Raton Basin Gas Gathering LLC | P2405-0643 | PX4-LOCH-D | 2026-01-13 | Drift | No fault found, calibrated |   | 2026-01-21 | RETURNED TO CUSTOMER |   |
| R26-0026 | 104085 | Raton Basin Gas Gathering LLC | P2405-0648 | PX4-LOCH-D | 2026-01-13 | Crushed | Beyond economical repair, customer declined |   | 2026-01-21 | SCRAPPED |   |
| R26-0027 | 104085 | Raton Basin Gas Gathering LLC | P2405-0650 | PX4-LOCH-D | 2026-01-13 | O2 and CO fail bump | Sensor replaced, calibrated | SN-O2; SN-CO | 2026-01-23 | RETURNED TO CUSTOMER |   |
| R26-0031 | 104147 | Northern Frontier Gas Utility | P2402-0742 | PX4-LOCH-P | 2026-01-15 | Low flow alarm | Pump and filter replaced, calibrated | PM-PX4; FL-PX4 | 2026-01-22 | RETURNED TO CUSTOMER |   |
| R26-0044 | 104059 | Cabresto Environmental Services - Red Dome Site | P2114-0220 | PX4-LOCH-P | 2026-01-26 | Trade-in on SO 4463207 | None |   | 2026-01-28 | TRADE-IN, SCRAPPED |   |
| R26-0045 | 104059 | Cabresto Environmental Services - Red Dome Site | P2114-0221 | PX4-LOCH-P | 2026-01-26 | Trade-in on SO 4463207 | None |   | 2026-01-28 | TRADE-IN, SCRAPPED |   |
| R26-0046 | 104059 | Cabresto Environmental Services - Red Dome Site | P2114-0222 | PX4-LOCH-P | 2026-01-26 | Trade-in on SO 4463207 | None |   | 2026-01-28 | TRADE-IN, SCRAPPED |   |
| R26-0047 | 104059 | Cabresto Environmental Services - Red Dome Site | P2114-0223 | PX4-LOCH-P | 2026-01-26 | Trade-in on SO 4463207 | None |   | 2026-01-28 | TRADE-IN, SCRAPPED |   |
| R26-0048 | 104059 | Cabresto Environmental Services - Red Dome Site | P2114-0225 | PX4-LOCH-P | 2026-01-26 | Trade-in on SO 4463207 | None |   | 2026-01-28 | TRADE-IN, SCRAPPED |   |
| R26-0049 | 104059 | Cabresto Environmental Services - Red Dome Site | P2114-0227 | PX4-LOCH-P | 2026-01-26 | Trade-in on SO 4463207 | None |   | 2026-01-28 | TRADE-IN, SCRAPPED |   |
| R26-0052 | 104097 | Northern Sierra College | P2236-0392 | PX4-LOCH-D | 2026-01-27 | Display dead | Evaluated, waiting on customer PO |   |   | OPEN |   |

## NM-02\_CRM\_export\_2026-02-02.xlsx

[Open the file](inputs/NM-02_CRM_export_2026-02-02.xlsx) · Excel workbook, 34 KB

**Sheet: Accounts**

| Acct ID | Account Name | Status | Segment | Tier | Street | City | State | Zip | Main Phone | Applications | Gases of Concern | Cal Method | Competitor Installed | Last Contact | Next Call Due |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 104018 | Lower Chama Valley Water &amp; Sanitation District | Active | Municipal Utility | B | 41 State Road 74 | Hernandez | NM | 87537 | 505-555-0101 | CSE; WWT; DIS | CH4; H2S; O2; CL2 | Manual |   | 2025-10-14 | 2026-01-12 |
| 104027 | Sangre Norte Electric Cooperative | Active | Electric Utility | A | 220 Cruz Alta Yard Rd | Taos | NM | 87571 | 575-555-0101 | CSE | O2; CH4; CO; H2S | Depot |   | 2025-12-16 | 2026-01-15 |
| 104031 | Moreno Ridge Ski Resort | Active | Recreation | B | 10 Ridge Village Dr | Angel Fire | NM | 87710 | 575-555-0104 | CSE; VEH; REF | O2; CH4; H2S; CO; NO2; NH3 | Manual |   | 2025-09-23 | 2025-12-22 |
| 104036 | Truchas Peak Regional Medical Center | Active | Healthcare | B | 1010 Hospital Loop | Española | NM | 87532 | 505-555-0105 | STR; LAB; COM | ETO; O2; CO | Depot |   | 2025-10-02 | 2025-12-31 |
| 104044 | Picacho Valley Fire &amp; Rescue District | Active | Fire / Rescue | A | 15 Camino del Parque | Peñasco | NM | 87553 | 575-555-0108 | HAZ; CSE | O2; CH4; CO; H2S; HCN | Manual |   | 2025-12-09 | 2026-01-08 |
| 104052 | Mesa Alta Precision Fabrication | Active | Manufacturing | B | 4200 West Mesa Rd, Bldg C | Los Alamos | NM | 87544 | 505-555-0109 | LAB; CSE | O2 | Manual |   | 2025-08-27 | 2025-11-25 |
| 104059 | Cabresto Environmental Services - Red Dome Site | Active | Mining / Remediation | B | Highway 38, MM 7 | Questa | NM | 87556 | 575-555-0112 | CSE | O2; CH4; CO | Manual |   | 2025-11-19 | 2026-02-17 |
| 104070 | Cold Fork Brewing Co. | Active | Food &amp; Beverage | C | 118 Bent Alley | Taos | NM | 87571 | 575-555-0115 | BEV | CO2 | Manual | Nordhaven | 2025-06-11 | 2025-12-08 |
| 104078 | High Mesa Propane | Active | Fuel Distribution | C | 2280 Romeroville Frontage Rd | Las Vegas | NM | 87701 | 505-555-0113 | LKG | C3H8 | Manual |   | 2025-09-30 | 2026-03-29 |
| 104085 | Raton Basin Gas Gathering LLC | Active | Oil &amp; Gas | A | 905 Sugarite Ave | Raton | NM | 87740 | 575-555-0118 | LKG; CSE; PRC | CH4; CO; CO2; H2S; O2 | Depot |   | 2025-12-04 | 2026-01-03 |
| 104091 | Rincon Valley School District | Active | Education | C | 77 County Road 12 | Mora | NM | 87732 | 505-555-0117 | COM | CO | Manual |   | 2025-07-22 | 2026-01-18 |
| 104097 | Northern Sierra College | Active | Education | C | 901 University Hill | Las Vegas | NM | 87701 | 505-555-0119 | LAB | O2; H2; CO2 | Depot |   | 2025-09-10 | 2026-03-09 |
| 104103 | Cumbres Pass Narrow Gauge Shops | Active | Transportation | C | 500 Terrace Ave | Chama | NM | 87520 | 575-555-0125 | CSE; VEH | O2; CH4; CO; H2S | Manual |   | 2025-09-17 | 2026-03-16 |
| 104106 | Cerro Vista Timber Co. | Active | Manufacturing | C | Highway 64, MM 188 | Cimarron | NM | 87714 | 575-555-0127 | COM | CO | Manual |   | 2025-07-09 | 2026-01-05 |
| 104110 | Ojo Azul Hot Springs Resort | Active | Recreation | C | 50 Los Baños Dr | Ojo Caliente | NM | 87549 | 505-555-0123 | DIS | CL2 | Manual |   | 2025-08-05 | 2026-02-01 |
| 104115 | Rio Hondo Arriba Mutual Domestic Water Assn | Active | Municipal Utility | C | PO Box 112 | Arroyo Seco | NM | 87514 | 575-555-0129 | DIS | CL2 | Manual |   | 2025-05-20 | 2025-11-16 |
| 104118 | Turquoise Peak Telephone Cooperative | Active | Telecom | B | 640 Paseo Sur | Taos | NM | 87571 | 575-555-0131 | CSE | O2; CH4; CO; H2S | Depot |   | 2025-12-11 | 2026-03-11 |
| 104122 | Comanche Creek Meats | Active | Food &amp; Beverage | B | 3100 Seventh St Ext | Las Vegas | NM | 87701 | 505-555-0126 | REF | NH3 | Manual |   | 2025-10-29 | 2026-01-27 |
| 104126 | Sierra Grande Correctional Facility | Active | Government | C | 1 Facility Rd | Springer | NM | 87747 | 575-555-0133 | COM; CSE | CO; O2; CH4; H2S | Manual |   | 2025-08-19 | 2026-02-15 |
| 104130 | Ocate Mesa Regional Landfill Authority | Active | Municipal Utility | B | Highway 120, MM 14 | Wagon Mound | NM | 87752 | 505-555-0129 | CSE; LKG | CH4; H2S; CO2; O2 | Depot |   | 2025-11-12 | 2026-02-10 |
| 104133 | Valle Alto Creamery | Active | Food &amp; Beverage | C | 27 Dairy Ln | Velarde | NM | 87582 | 505-555-0131 | REF | NH3 | Manual |   | 2025-06-24 | 2025-12-21 |
| 104137 | Costilla Plains Greenhouses | Active | Agriculture | C | Highway 522 | Questa | NM | 87556 | 575-555-0136 | PRC | CO2 | Manual |   | 2025-04-30 | 2025-10-27 |
| 104139 | Gallinas Canyon Water Users Assn | Active | Municipal Utility | C | PO Box 38 | Las Vegas | NM | 87701 | 505-555-0133 | DIS; CSE | CL2; O2; H2S | Manual |   | 2025-07-16 | 2026-01-12 |
| 104144 | Tierra Blanca Volunteer Fire Department | Active | Fire / Rescue | C | County Road 69, Stn 1 | Peñasco | NM | 87553 | 575-555-0122 | HAZ | O2; CH4; CO; H2S | Manual |   | 2025-03-18 | 2025-09-14 |
| 104147 | Northern Frontier Gas Utility | Active | Oil &amp; Gas | A | 1200 Railroad Ave | Raton | NM | 87740 | 575-555-0138 | LKG; CSE | CH4; CO; O2; H2S | Dock |   | 2026-01-02 | 2026-02-01 |
| 104150 | Wheeler View Lodge | Active | Recreation | C | 88 Sutton Pl | Taos | NM | 87571 | 575-555-0141 | COM; DIS | CO | Manual |   | 2025-03-06 | 2025-09-02 |
| 104155 | Jicarilla Rim Drilling | Inactive | Oil &amp; Gas | C | PO Box 901 | Chama | NM | 87520 | 575-555-0143 | CSE | O2; CH4; H2S; CO | Manual |   | 2023-10-12 |   |
| 104158 | El Rito Canyon Clinic | Prospect | Healthcare | C | 1 Clinic Rd | El Rito | NM | 87530 | 505-555-0136 | COM | CO |   |   | 2025-05-07 | 2025-11-03 |
| 104160 | Coyote Creek Aggregates | Active | Mining / Remediation | C | Highway 434, MM 22 | Mora | NM | 87732 | 505-555-0138 | CSE; VEH | CO; NO2; O2 | Manual |   | 2025-10-08 | 2026-04-06 |
| 104163 | LOWER CHAMA VLY WSD - TREATMENT PLT | Active | Municipal Utility | C | 41 SR 74 | Hernandez | NM | 87537 | 505-555-0101 |   |   |   |   | 2024-09-05 | 2025-03-04 |

… (more columns in the original file)

**Sheet: Contacts**

| Contact ID | Acct ID | First Name | Last Name | Title | Role | Office Phone | Mobile | Email | Status | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| C-30112 | 104018 | Ray | Archuleta | Utilities Superintendent | Decision | 505-555-0101 | 505-555-0102 | rarchuleta@lowerchamawsd.org | Active |   |
| C-30113 | 104018 | Steven | Contreras | Lead Operator | Technical | 505-555-0101 | 505-555-0103 | scontreras@lowerchamawsd.org | Active |   |
| C-30114 | 104018 | Beatriz | Lucero | Office Manager | Purchasing | 505-555-0101 |   | office@lowerchamawsd.org | Active |   |
| C-30131 | 104027 | Nathan | Gurule | Safety &amp; Training Coordinator | Safety | 575-555-0101 | 575-555-0102 | ngurule@sangrenorte.coop | Active |   |
| C-30132 | 104027 | Paula | Espinosa | Purchasing Agent | Purchasing | 575-555-0101 |   | pespinosa@sangrenorte.coop | Active |   |
| C-30133 | 104027 | Wes | Halvorson | Line Superintendent | Decision | 575-555-0101 | 575-555-0103 | whalvorson@sangrenorte.coop | Active |   |
| C-30140 | 104031 | Floyd | Bradley | Lift &amp; Vehicle Maintenance Manager | Decision | 575-555-0104 | 575-555-0105 | fbradley@morenoridge.com | Active |   |
| C-30141 | 104031 | Dan | Kessler | Purchasing | Purchasing | 575-555-0106 |   | dkessler@morenoridge.com | Active |   |
| C-30152 | 104036 | Leticia | Hussain | Facilities Manager | Decision | 505-555-0105 | 505-555-0106 | lhussain@truchaspeakrmc.org | Active |   |
| C-30153 | 104036 | Andre | Baca | Biomedical Technician | Technical | 505-555-0107 |   | abaca@truchaspeakrmc.org | Active |   |
| C-30154 | 104036 | Sylvia | Trujillo | Buyer | Purchasing | 505-555-0108 |   | strujillo@truchaspeakrmc.org | Active |   |
| C-30161 | 104044 | Larry | Weber | Fire Chief | Decision | 575-555-0108 | 575-555-0109 | lweber@picachofire.org | Active |   |
| C-30162 | 104044 | Gina | Romero | District Clerk | Purchasing | 575-555-0108 |   | clerk@picachofire.org | Active |   |
| C-30171 | 104052 | Greg | Pruitt | EHS Manager | Safety | 505-555-0109 | 505-555-0110 | gpruitt@mesaaltafab.com | Active |   |
| C-30172 | 104052 | Tomas | Duran | Shop Foreman | Technical | 505-555-0109 | 505-555-0111 | tduran@mesaaltafab.com | Active |   |
| C-30180 | 104059 | Abebe | Nichols | Site Industrial Hygienist | Safety | 575-555-0112 | 575-555-0113 | anichols@cabrestoenv.com | Active |   |
| C-30181 | 104059 | Roy | Maestas | Site Manager | Decision | 575-555-0112 | 575-555-0114 | rmaestas@cabrestoenv.com | Active |   |
| C-30190 | 104070 | Jesse | Quintana | Head Brewer | Decision | 575-555-0115 | 575-555-0116 | jesse@coldforkbrewing.com | Active |   |
| C-30201 | 104078 | Carla | Montaño | Operations Manager | Decision | 505-555-0113 | 505-555-0114 | carla@highmesapropane.com | Active |   |
| C-30202 | 104078 | Dale | Ritchie | Service Tech | Technical | 505-555-0113 | 505-555-0115 |   | Active |   |
| C-30210 | 104085 | Raymond | Salazar | Field Operations Supervisor | Decision | 575-555-0118 | 575-555-0119 | rsalazar@ratonbasingas.com | Active |   |
| C-30211 | 104085 | Kelly | Dunn | Safety Specialist | Safety | 575-555-0118 | 575-555-0120 | kdunn@ratonbasingas.com | Active |   |
| C-30212 | 104085 | Joan | Petrie | Accounts Payable | Accounts Payable | 575-555-0121 |   | ap@ratonbasingas.com | Active |   |
| C-30220 | 104091 | Harold | Cordova | Maintenance Director | Decision | 505-555-0117 | 505-555-0118 | hcordova@rinconvalleyschools.org | Active |   |
| C-30230 | 104097 | Elaine | Whitaker | Chemistry Lab Manager | Technical | 505-555-0120 |   | ewhitaker@northernsierra.edu | Active |   |
| C-30231 | 104097 | Victor | Padilla | Risk &amp; Safety Officer | Safety | 505-555-0121 | 505-555-0122 | vpadilla@northernsierra.edu | Active |   |
| C-30245 | 104103 | Walt | Jaramillo | Shop Superintendent | Decision | 575-555-0125 | 575-555-0126 | wjaramillo@cumbrespassshops.org | Active |   |
| C-30247 | 104106 | Lori | Fenn | Mill Manager | Decision | 575-555-0127 | 575-555-0128 | lfenn@cerrovistatimber.com | Active |   |
| C-30240 | 104110 | Monica | Arellano | Facilities Supervisor | Decision | 505-555-0123 | 505-555-0124 | marellano@ojoazulsprings.com | Active |   |
| C-30248 | 104115 | Eloy | Mondragon | Operator | Technical | 575-555-0129 | 575-555-0130 |   | Active |   |
| C-30250 | 104118 | Becky | Stroud | Outside Plant Manager | Decision | 575-555-0131 | 575-555-0132 | bstroud@turquoisepeak.coop | Active |   |
| C-30255 | 104118 | Ernest | Vigil | Safety Lead | Safety | 575-555-0131 |   | evigil@turquoisepeak.coop | Active |   |
| C-30251 | 104122 | Phil | Sandoval | Refrigeration Supervisor | Technical | 505-555-0126 | 505-555-0127 | psandoval@comanchecreekmeats.com | Active |   |
| C-30252 | 104122 | Rosa | Benavidez | Plant Manager | Decision | 505-555-0126 | 505-555-0128 | rbenavidez@comanchecreekmeats.com | Active |   |
| C-30258 | 104126 | Dwight | Olson | Physical Plant Manager | Decision | 575-555-0133 | 575-555-0134 | dolson@sierragrandecf.org | Active |   |
| C-30259 | 104130 | Teresa | Naranjo | Landfill Supervisor | Decision | 505-555-0129 | 505-555-0130 | tnaranjo@ocatelandfill.org | Active |   |
| C-30260 | 104133 | Pete | Abeyta | Maintenance | Technical | 505-555-0131 | 505-555-0132 | maint@vallealtocreamery.com | Active |   |
| C-30262 | 104137 | Anneke | Vos | Grower | Decision | 575-555-0136 | 575-555-0137 | anneke@costillaplains.com | Active |   |
| C-30264 | 104139 | Lloyd | Gonzales | Board President | Decision | 505-555-0133 | 505-555-0134 |   | Active |   |
| C-30270 | 104144 | Orlando | Medina | Chief | Decision | 575-555-0122 | 575-555-0123 | tbvfd@mailvalle.net | Active |   |
| C-30266 | 104147 | Christine | Ahlberg | Gas Operations Manager | Decision | 575-555-0138 | 575-555-0139 | cahlberg@northernfrontiergas.com | Active |   |
| C-30267 | 104147 | Manny | Chavez | Leak Survey Lead | Technical | 575-555-0138 | 575-555-0140 | mchavez@northernfrontiergas.com | Active |   |
| C-30273 | 104150 | Tim | Ruckert | Chief Engineer | Technical | 575-555-0141 | 575-555-0142 | engineering@wheelerviewlodge.com | Active |   |
| C-30276 | 104155 | Buddy | Sikes | Yard Manager | Decision | 575-555-0143 |   |   | Left |   |
| C-30279 | 104158 | Nora | Valdez | Clinic Administrator | Decision | 505-555-0136 | 505-555-0137 | nvaldez@elritocanyonclinic.org | Active |   |
| C-30281 | 104160 | Gil | Pacheco | Pit Foreman | Technical | 505-555-0138 | 505-555-0139 | gpacheco@coyotecreekagg.com | Active |   |
| C-31877 | 104163 | S | CONTRERAS |   | Technical |   | 505-555-0103 | stevec.hernandez@mailvalle.net | Active | Web store registration |

**Sheet: Installed Base**

| Serial No | Acct ID | Part No | Ship Date | SO No | Status | Location | S1 Type | S1 Installed | S2 Type | S2 Installed | S3 Type | S3 Installed | S4 Type | S4 Installed | Next Sensor Due |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F2306-1180 | 104018 | FT7-H | 2023-02-15 | 4416688 | In Service | Headworks | H2S | 2023-02-15 |   |   |   |   |   |   | 2026-02-15 |
| F2306-1181 | 104018 | FT7-L | 2023-02-15 | 4416688 | In Service | Digester gallery | LEL | 2023-02-15 |   |   |   |   |   |   | 2026-02-15 |
| F2306-1182 | 104018 | FT7-K | 2023-02-15 | 4416688 | In Service | Chlorine room | CL2 | 2025-02-11 |   |   |   |   |   |   | 2027-02-11 |
| K2306-0231 | 104018 | FC8-04 | 2023-02-15 | 4416688 | In Service | Control room |   |   |   |   |   |   |   |   |   |
| P2310-0412 | 104018 | PX4-LOCH-P | 2023-03-14 | 4417023 | In Service | Truck 1 | LEL | 2023-03-14 | O2 | 2025-03-20 | CO | 2023-03-14 | H2S | 2023-03-14 | 2026-03-14 |
| P2310-0413 | 104018 | PX4-LOCH-P | 2023-03-14 | 4417023 | In Service | Truck 2 | LEL | 2023-03-14 | O2 | 2025-03-20 | CO | 2023-03-14 | H2S | 2023-03-14 | 2026-03-14 |
| P2310-0414 | 104018 | PX4-LOCH-P | 2023-03-14 | 4417023 | In Service | Truck 3 | LEL | 2023-03-14 | O2 | 2025-03-20 | CO | 2023-03-14 | H2S | 2023-03-14 | 2026-03-14 |
| P2310-0415 | 104018 | PX4-LOCH-P | 2023-03-14 | 4417023 | In Service | Plant lab | LEL | 2023-03-14 | O2 | 2025-03-20 | CO | 2023-03-14 | H2S | 2023-03-14 | 2026-03-14 |
| P2310-0416 | 104018 | PX4-LOCH-P | 2023-03-14 | 4417023 | In Service | Collections crew | LEL | 2023-03-14 | O2 | 2025-03-20 | CO | 2023-03-14 | H2S | 2023-03-14 | 2026-03-14 |
| P2324-0901 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | At Depot | Crew 1 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| P2324-0902 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | At Depot | Crew 1 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| P2324-0903 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | In Service | Crew 2 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| P2324-0904 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | At Depot | Crew 2 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| P2324-0905 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | At Depot | Crew 3 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| P2324-0906 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | In Service | Crew 3 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| P2324-0907 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | At Depot | Crew 4 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| P2324-0908 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | At Depot | Crew 4 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| P2324-0909 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | In Service | Crew 5 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| P2324-0910 | 104027 | PX4-LOCH-P | 2023-06-20 | 4421190 | In Service | Crew 5 | LEL | 2023-06-20 | O2 | 2023-06-20 | CO | 2023-06-20 | H2S | 2023-06-20 | 2025-06-20 |
| F2342-1511 | 104031 | FT7-C | 2023-10-24 | 4428015 | In Service | Snowcat garage E | CO | 2023-10-24 |   |   |   |   |   |   | 2026-10-24 |
| F2342-1512 | 104031 | FT7-C | 2023-10-24 | 4428015 | In Service | Snowcat garage W | CO | 2023-10-24 |   |   |   |   |   |   | 2026-10-24 |
| F2342-1513 | 104031 | FT7-N | 2023-10-24 | 4428015 | In Service | Snowcat garage E | NO2 | 2023-10-24 |   |   |   |   |   |   | 2025-10-24 |
| F2342-1514 | 104031 | FT7-A | 2023-10-24 | 4428015 | In Service | Rink chiller room N | NH3 | 2025-04-22 |   |   |   |   |   |   | 2026-10-22 |
| F2342-1515 | 104031 | FT7-A | 2023-10-24 | 4428015 | In Service | Rink chiller room S | NH3 | 2025-04-22 |   |   |   |   |   |   | 2026-10-22 |
| K2342-0307 | 104031 | FC8-08 | 2023-10-24 | 4428015 | In Service | Garage office |   |   |   |   |   |   |   |   |   |
| P2342-0820 | 104031 | PX4-LOCH-D | 2023-10-24 | 4428015 | In Service | Lift maintenance | LEL | 2023-10-24 | O2 | 2023-10-24 | CO | 2023-10-24 | H2S | 2023-10-24 | 2025-10-24 |
| P2342-0821 | 104031 | PX4-LOCH-D | 2023-10-24 | 4428015 | In Service | Lift maintenance | LEL | 2023-10-24 | O2 | 2023-10-24 | CO | 2023-10-24 | H2S | 2023-10-24 | 2025-10-24 |
| P2342-0822 | 104031 | PX4-LOCH-D | 2023-10-24 | 4428015 | In Service | Utilities | LEL | 2023-10-24 | O2 | 2023-10-24 | CO | 2023-10-24 | H2S | 2023-10-24 | 2025-10-24 |
| F2330-1901 | 104036 | FT7-T | 2023-08-01 | 4423377 | In Service | Sterile Processing 1 | ETO | 2023-08-01 |   |   |   |   |   |   | 2025-08-01 |
| F2330-1902 | 104036 | FT7-T | 2023-08-01 | 4423377 | In Service | Sterile Processing 2 | ETO | 2023-08-01 |   |   |   |   |   |   | 2025-08-01 |
| F2330-1904 | 104036 | FT7-O | 2023-08-01 | 4423377 | In Service | MRI equipment room | O2 | 2023-08-01 |   |   |   |   |   |   | 2025-08-01 |
| F2330-1905 | 104036 | FT7-O | 2023-08-01 | 4423377 | In Service | MRI scan room | O2 | 2023-08-01 |   |   |   |   |   |   | 2025-08-01 |
| F2330-1906 | 104036 | FT7-C | 2023-08-01 | 4423377 | In Service | Boiler room | CO | 2023-08-01 |   |   |   |   |   |   | 2026-08-01 |
| K2330-0288 | 104036 | FC8-08 | 2023-08-01 | 4423377 | In Service | Plant ops office |   |   |   |   |   |   |   |   |   |
| P2240-0771 | 104044 | PX4-LOCH-P | 2022-10-11 | 4409852 | In Service | Station 1 | LEL | 2022-10-11 | O2 | 2022-10-11 | CO | 2022-10-11 | H2S | 2022-10-11 | 2024-10-11 |
| P2240-0772 | 104044 | PX4-LOCH-P | 2022-10-11 | 4409852 | In Service | Station 1 | LEL | 2022-10-11 | O2 | 2022-10-11 | CO | 2022-10-11 | H2S | 2022-10-11 | 2024-10-11 |
| P2240-0773 | 104044 | PX4-LOCH-P | 2022-10-11 | 4409852 | In Service | Station 1 | LEL | 2022-10-11 | O2 | 2022-10-11 | CO | 2022-10-11 | H2S | 2022-10-11 | 2024-10-11 |
| P2240-0774 | 104044 | PX4-LOCH-P | 2022-10-11 | 4409852 | In Service | Station 1 | LEL | 2022-10-11 | O2 | 2022-10-11 | CO | 2022-10-11 | H2S | 2022-10-11 | 2024-10-11 |
| P2240-0775 | 104044 | PX4-LOCH-P | 2022-10-11 | 4409852 | In Service | Station 2 | LEL | 2022-10-11 | O2 | 2022-10-11 | CO | 2022-10-11 | H2S | 2022-10-11 | 2024-10-11 |
| P2240-0776 | 104044 | PX4-LOCH-P | 2022-10-11 | 4409852 | In Service | Station 2 | LEL | 2022-10-11 | O2 | 2022-10-11 | CO | 2022-10-11 | H2S | 2022-10-11 | 2024-10-11 |
| P2240-0777 | 104044 | PX4-LOCH-P | 2022-10-11 | 4409852 | In Service | Station 2 | LEL | 2022-10-11 | O2 | 2022-10-11 | CO | 2022-10-11 | H2S | 2022-10-11 | 2024-10-11 |
| P2240-0778 | 104044 | PX4-LOCH-P | 2022-10-11 | 4409852 | In Service | Station 2 | LEL | 2022-10-11 | O2 | 2022-10-11 | CO | 2022-10-11 | H2S | 2022-10-11 | 2024-10-11 |
| S2416-7310 | 104044 | SG2-C | 2024-04-23 | 4434871 | In Service | Medic bags | CO | 2024-04-23 |   |   |   |   |   |   | 2026-04-23 |
| S2416-7311 | 104044 | SG2-C | 2024-04-23 | 4434871 | In Service | Medic bags | CO | 2024-04-23 |   |   |   |   |   |   | 2026-04-23 |
| S2416-7312 | 104044 | SG2-C | 2024-04-23 | 4434871 | In Service | Medic bags | CO | 2024-04-23 |   |   |   |   |   |   | 2026-04-23 |
| S2416-7313 | 104044 | SG2-C | 2024-04-23 | 4434871 | In Service | Medic bags | CO | 2024-04-23 |   |   |   |   |   |   | 2026-04-23 |
| S2416-7314 | 104044 | SG2-C | 2024-04-23 | 4434871 | In Service | Medic bags | CO | 2024-04-23 |   |   |   |   |   |   | 2026-04-23 |
| S2416-7315 | 104044 | SG2-C | 2024-04-23 | 4434871 | In Service | Medic bags | CO | 2024-04-23 |   |   |   |   |   |   | 2026-04-23 |
| S2416-7316 | 104044 | SG2-C | 2024-04-23 | 4434871 | In Service | Medic bags | CO | 2024-04-23 |   |   |   |   |   |   | 2026-04-23 |
| S2416-7317 | 104044 | SG2-C | 2024-04-23 | 4434871 | In Service | Medic bags | CO | 2024-04-23 |   |   |   |   |   |   | 2026-04-23 |
| P2420-0334 | 104044 | PX4-LOCW-P | 2024-05-21 | 4436120 | In Service | Station 1 | LEL | 2024-05-21 | O2 | 2024-05-21 | CO | 2024-05-21 | HCN | 2024-05-21 | 2026-05-21 |
| P2420-0335 | 104044 | PX4-LOCW-P | 2024-05-21 | 4436120 | In Service | Station 1 | LEL | 2024-05-21 | O2 | 2024-05-21 | CO | 2024-05-21 | HCN | 2024-05-21 | 2026-05-21 |
| P2420-0337 | 104044 | PX4-LOCW-P | 2024-05-21 | 4436120 | In Service | Station 1 | LEL | 2024-05-21 | O2 | 2024-05-21 | CO | 2024-05-21 | HCN | 2024-05-21 | 2026-05-21 |
| P2420-0363 | 104044 | PX4-LOCW-P | 2024-05-21 | 4436120 | In Service | Station 1 | LEL | 2024-05-21 | O2 | 2024-05-21 | CO | 2024-05-21 | HCN | 2024-05-21 | 2026-05-21 |
| F2418-2210 | 104052 | FT7-O | 2024-05-07 | 4435502 | In Service | Glovebox room | O2 | 2024-05-07 |   |   |   |   |   |   | 2026-05-07 |
| F2418-2211 | 104052 | FT7-O | 2024-05-07 | 4435502 | In Service | LN2 fill station | O2 | 2024-05-07 |   |   |   |   |   |   | 2026-05-07 |
| F2418-2212 | 104052 | FT7-O | 2024-05-07 | 4435502 | In Service | Weld bay 1 | O2 | 2024-05-07 |   |   |   |   |   |   | 2026-05-07 |
| F2418-2213 | 104052 | FT7-O | 2024-05-07 | 4435502 | In Service | Weld bay 2 | O2 | 2024-05-07 |   |   |   |   |   |   | 2026-05-07 |
| K2418-0340 | 104052 | FC8-08 | 2024-05-07 | 4435502 | In Service | Foreman office |   |   |   |   |   |   |   |   |   |

… (154 more rows and more columns in the original file)

## Picacho\_meter\_list\_2026-01-13.xlsx

[Open the file](inputs/Picacho_meter_list_2026-01-13.xlsx) · Excel workbook, 6 KB

**Sheet: Meters**

| Picacho Valley Fire &amp; Rescue - gas meters |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Checked by J. Maes 1/13/2026, all three stations |   |   |   |   |   |   |
| Stn | Kept on | Meter | Serial | Sensors changed | Date changed | Notes |
| 1 | Engine 1 | PX4 4 gas | P2240-0771 | all 4 | 2025-10-18 |   |
| 1 | Engine 1 | PX4 4 gas | P2240-0772 | all 4 | 2025-10-18 |   |
| 1 | Rescue 1 | PX4 4 gas | P2240-0773 | O2 | 2025-10-18 |   |
| 1 | Rescue 1 | PX4 w/ HCN | P2420-0334 |   |   |   |
| 1 | Chief 1 | PX4 w/ HCN | P2420-0335 | O2, HCN | 2025-11-22 | HCN kept failing bump |
| 1 | Engine 1 | PX4 w/ HCN | P2420-0336 |   |   |   |
| 1 | Medic 1 | CO single | S2416-7310 |   |   |   |
| 1 | Medic 1 | CO single | S2416-7311 |   |   |   |
| 1 | Medic 2 | CO single | S2416-7312 |   |   |   |
| 1 | Engine 1 | Thermal camera | TC-48817 |   |   | battery weak |
| 2 | Engine 2 | PX4 4 gas | P2240-0775 | all 4 | 2025-10-18 |   |
| 2 | Engine 2 | PX4 4 gas | P2240-0776 | O2, LEL | 2025-10-18 |   |
| 2 | Parts shelf | PX4 4 gas | P2240-0777 |   |   | dead board, robbed for parts |
| 2 | Tender 2 | PX4 4 gas | P2240-0778 |   |   | original sensors |
| 2 | Engine 2 | PX4 w/ HCN | P2420-0337 |   |   |   |
| 2 | Medic 3 | CO single | S2416-7313 |   |   |   |
| 2 | Medic 3 | CO single | S2416-7314 |   |   |   |
| 3 | Engine 3 | PX4 4 gas | P2331-0605 | O2 | 2025-12-06 | was TBVFD |
| 3 | Engine 3 | PX4 4 gas | P2331-0606 |   |   | was TBVFD, never been done |
| 3 | Brush 3 | PX4 4 gas | P2240-0774 | O2 | 2025-10-18 | moved from Stn 1 |
| 3 | Engine 3 | CO single | S2416-7316 |   |   |   |
| 3 | Brush 3 | CO single | S2416-7317 |   |   |   |

## Shipments\_NM-02\_Jan2026.csv

[Open the file](inputs/Shipments_NM-02_Jan2026.csv) · CSV table, 8 KB

| SO No | Cust PO | Order Date | Ship Date | Sold-To ID | Sold-To Name | End User ID | End User Name | Line | Part No | Description | Qty | Serial No | Line Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4463082 | C Lindqvist verbal | 2026-01-07 | 2026-01-09 | 104122 | Comanche Creek Meats | 104122 | Comanche Creek Meats | 1 | SN-NH3-FT7 | Sensor module NH3, FT7 | 2 |   | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2204 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2205 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2206 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2207 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2208 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2209 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2210 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2211 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2212 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2213 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2214 | SHIPPED |
| 4463118 | PM-00017 | 2026-01-05 | 2026-01-08 | 104085 | Raton Basin Gas Gathering LLC | 104085 | Raton Basin Gas Gathering LLC | 1 | SG2-H | SG2 single gas H2S, 24 mo | 1 | S2601-2215 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0118 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0119 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0120 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0121 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0122 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0123 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0124 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0125 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0126 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2602-0127 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 2 | DK2-4 | DK2 dock, 4 bay | 1 | D2602-0036 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 2 | DK2-4 | DK2 dock, 4 bay | 1 | D2602-0037 | SHIPPED |
| 4463207 | DC-88140 | 2025-12-29 | 2026-01-12 | 100087 | Duke City Safety Supply | 104059 | Cabresto Environmental Services - Red Dome Site | 3 | CG-441-58 | Cal gas CH4/O2/CO/H2S, 58 L | 4 |   | SHIPPED |
| 4463251 | PVFR-2026-02 | 2026-01-13 | 2026-01-14 | 104044 | Picacho Valley Fire &amp; Rescue District | 104044 | Picacho Valley Fire &amp; Rescue District | 1 | DK2-4 | DK2 dock, 4 bay | 1 | D2602-0041 | SHIPPED |
| 4463251 | PVFR-2026-02 | 2026-01-13 | 2026-01-14 | 104044 | Picacho Valley Fire &amp; Rescue District | 104044 | Picacho Valley Fire &amp; Rescue District | 2 | CG-441-58 | Cal gas CH4/O2/CO/H2S, 58 L | 2 |   | SHIPPED |
| 4463266 | CF 1126 | 2026-01-09 | 2026-01-15 | 104070 | Cold Fork Brewing Co. | 104070 | Cold Fork Brewing Co. | 1 | FT7-E | FT7 fixed head CO2 | 1 | F2602-3310 | SHIPPED |
| 4463290 | MA-20714 | 2026-01-14 | 2026-01-20 | 104052 | Mesa Alta Precision Fabrication | 104052 | Mesa Alta Precision Fabrication | 1 | FT7-O | FT7 fixed head O2 | 1 | F2602-2871 | SHIPPED |
| 4463290 | MA-20714 | 2026-01-14 | 2026-01-20 | 104052 | Mesa Alta Precision Fabrication | 104052 | Mesa Alta Precision Fabrication | 1 | FT7-O | FT7 fixed head O2 | 1 | F2602-2872 | SHIPPED |
| 4463290 | MA-20714 | 2026-01-14 | 2026-01-20 | 104052 | Mesa Alta Precision Fabrication | 104052 | Mesa Alta Precision Fabrication | 2 | FT7-G | FT7 fixed head H2 | 1 | F2602-2880 | SHIPPED |
| 4463344 | 2026-011 | 2026-01-16 | 2026-01-21 | 104163 | LOWER CHAMA VLY WSD - TREATMENT PLT | 104163 | LOWER CHAMA VLY WSD - TREATMENT PLT | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2603-0205 | SHIPPED |
| 4463344 | 2026-011 | 2026-01-16 | 2026-01-21 | 104163 | LOWER CHAMA VLY WSD - TREATMENT PLT | 104163 | LOWER CHAMA VLY WSD - TREATMENT PLT | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2603-0206 | SHIPPED |
| 4463361 | CPNG-3390 | 2026-01-19 | 2026-01-22 | 104103 | Cumbres Pass Narrow Gauge Shops | 104103 | Cumbres Pass Narrow Gauge Shops | 1 | PX4-LOCH-D | PX4 4-gas LEL/O2/CO/H2S, diffusion | 1 | P2603-0231 | SHIPPED |
| 4463361 | CPNG-3390 | 2026-01-19 | 2026-01-22 | 104103 | Cumbres Pass Narrow Gauge Shops | 104103 | Cumbres Pass Narrow Gauge Shops | 1 | PX4-LOCH-D | PX4 4-gas LEL/O2/CO/H2S, diffusion | 1 | P2603-0232 | SHIPPED |
| 4463398 | NSC P0058213 | 2026-01-20 | 2026-01-26 | 104097 | Northern Sierra College | 104097 | Northern Sierra College | 1 | SG2-O | SG2 single gas O2, 24 mo | 1 | S2603-1140 | SHIPPED |
| 4463398 | NSC P0058213 | 2026-01-20 | 2026-01-26 | 104097 | Northern Sierra College | 104097 | Northern Sierra College | 1 | SG2-O | SG2 single gas O2, 24 mo | 1 | S2603-1141 | SHIPPED |
| 4463398 | NSC P0058213 | 2026-01-20 | 2026-01-26 | 104097 | Northern Sierra College | 104097 | Northern Sierra College | 1 | SG2-O | SG2 single gas O2, 24 mo | 1 | S2603-1142 | SHIPPED |
| 4463398 | NSC P0058213 | 2026-01-20 | 2026-01-26 | 104097 | Northern Sierra College | 104097 | Northern Sierra College | 1 | SG2-O | SG2 single gas O2, 24 mo | 1 | S2603-1143 | SHIPPED |
| 4463440 | SN-41877 | 2026-01-22 | 2026-01-29 | 104027 | Sangre Norte Electric Cooperative | 104027 | Sangre Norte Electric Cooperative | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2604-0061 | SHIPPED |
| 4463440 | SN-41877 | 2026-01-22 | 2026-01-29 | 104027 | Sangre Norte Electric Cooperative | 104027 | Sangre Norte Electric Cooperative | 1 | PX4-LOCH-P | PX4 4-gas LEL/O2/CO/H2S, pump | 1 | P2604-0062 | SHIPPED |
| 4463440 | SN-41877 | 2026-01-22 |   | 104027 | Sangre Norte Electric Cooperative | 104027 | Sangre Norte Electric Cooperative | 2 | DK2-4 | DK2 dock, 4 bay | 1 |   | BACKORDER |
| 4463455 | CM 1/28 | 2026-01-28 | 2026-01-30 | 104078 | High Mesa Propane | 104078 | High Mesa Propane | 1 | CG-C3H8-58 | Cal gas C3H8 50% LEL / O2, 58 L | 2 |   | SHIPPED |
