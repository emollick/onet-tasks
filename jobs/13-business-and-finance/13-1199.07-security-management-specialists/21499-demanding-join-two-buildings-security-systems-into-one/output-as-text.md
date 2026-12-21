# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Annex and Main build workbook.xlsx

[Open the file](output/Annex%20and%20Main%20build%20workbook.xlsx) · Excel workbook, 95 KB

**Sheet: Start here**

| Annex and Main: build workbook for St. Francis Systems |   |   |
|---|---|---|
| Goes with the report to the Board dated 21 August 2026. Nothing here is released until the Board has decided on 25 August. Order goes out 26 August; crew on site from 27 August. |   |   |
| Sheet | What it gives you | How to read it |
| Doors | Every door in the survey: lock, reader, controller, port, what it does in a fire | "As found" is the 10-11 August walk. "Finished" is what you build |
| Controller ports | Every reader port, used and empty, finished state | Wire to this sheet |
| Cameras | Every camera: model, address, days of video kept, date | Yellow rows are replaced; green rows are new views |
| Alarm points | Annex panel points 1 to 24, areas and types; Main panel changes | Point number = old zone number for 1 to 12 |
| What triggers what | One row per event; one column per system | This is the programming brief |
| Cardholders | 42 people, new card number, what it opens | One card each |
| Access levels | Levels by door and hours | ALL DOORS 24X7 is not used for anyone |
| Cards to cancel | Cards and accounts to switch off, with dates | Start before any Annex door is added to Corvane |
| Power and storage | Switch power, lock supply, battery backup, disk space | Live formulas; change the white input cells |
| Cost | Line by line from SF-2608-31 | Prices are looked up from the Price list sheet |
| Price list | All 42 lines of the installer's price list | As quoted 12 August, good for 45 days (26 September) |
| Options and later | His two packages compared, and what waits with its price |   |
| Work order | Tasks, dates, crew hours, what must come first | Dates assume an order on 26 August |
| Tests | Acceptance tests to sign | All must pass before 5 October, with the exceptions shown |
| Equipment out | 14 devices to remove and account for | Serial numbers to be filled in as they come down |
| Five rules for the crew |   |   |
| 1. Fire release first | The relay-to-supply wire (D-02), the B-01 push-button (D-01) and the removal of the B-04 and B-12 magnets are done and tested BEFORE any door board is reloaded. | Reloading MR-1 ends the release that Keystep gives today. |
| 2. No ALL DOORS | Nobody holds ALL DOORS 24X7 before B-01 is added to Corvane. | That built-in level takes in each new door, so twelve cards would open the vault. |
| 3. Tell Mr. Novak | Two working days' notice before each change to the door system and for both tests. | Crowley Fire &amp; Alarm, report 26-1193, comment 3. |
| 4. Nothing from LookNorth joins | No LookNorth or Aurient device is added to Halden, reused, or left powered. | See Equipment out. |
| 5. The vault opens from inside | B-06 keeps its free lever. Nothing is fitted that could hold a person in. | The record of leaving comes from the inside reader and the local sounder. |
| Check on site before you build (not shown in the survey or data sheets) |   |   |
| Door contacts | The survey shows one contact per door, wired to the alarm. Corvane needs its own door-position input at B-01, B-02, B-03, B-05 and B-06 to record forced, held and EXIT WITHOUT CARD. | Check for a second contact or a spare pole at each door. If there is none, price it before 2 September; it is not on the price list. |
| Lock supply outputs | Only outputs 1 (B-01), 4 (B-04) and 8 (B-12) are recorded. | Trace and label the rest. Read the battery date; replace the set if it is over four years old. |
| Cylinders | Keyed cylinders are recorded only at B-01, B-12 and B-13. D-05 is carried for ten doors. | Where a lock has no cylinder, do not charge the line. B-08, B-09 and B-10 must have working keys before MR-4 and MR-5 come off Keystep. |
| Main contents of each level | The Corvane export gives level names, not door lists. The door lists on Access levels are my proposal. | Print the Corvane level report and compare before 1 September. S. Phillips settles differences on specimen doors. |
| Switch | NL-24P-370 is taken to reserve power by class, like the switch it replaces. Fibre module type is not on the sheet. | Confirm before 2 September so V. Rice has the right modules. |
| Annex panel | The insurer asks for a listed control unit and a listed central station. | Send the B32 listing with the order acknowledgement. J. Abebe gets the same from Midsouth. |
| Annex internet path | The B32 must not report through Main. | V. Rice confirms the Annex firewall has its own internet line. If it does not, tell A. Gomez before 9 September. |
| New equipment | Norrland, Halden, NL switches, Brightline and Corvane parts must not be covered equipment under FAR 52.204-25. | Written statement from each maker with the order acknowledgement. |
| Door station licence | Carried as one Halden licence (one per IP address). | If it does not take one, order 10 of V-06, not 11; \$175 less. |
| B-12 view | No camera looks straight at B-12. AC-07 and one lens of AC-11 are the nearest. | Aim AC-07 at the vault door first. Record how much of B-12 it shows. |

**Sheet: Doors**

| Doors: 30 in the survey, plus the overhead dock door |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Finished state: 17 Main doors and 5 Annex doors on Corvane, 23 readers, 22 of 24 door licences used. Shaded blue = specimen-area door (encrypted reader, encrypted wiring). Yellow = reader comes off or never had one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Door | Building | Location | Type / fire rating | Electric lock hardware | Lock action, as found | Lock action, finished | Work at this door | Price codes | Reader, as found | Reader, finished | Reader wiring, finished | Controller and port, as found | Controller, finished | Port, finished | Who may open it, and how |
| M-01 | Main | Front entrance | Aluminum storefront, single | Electrified lever | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-1 / 1 | CV8-1 | 1 | All staff; cleaning crew evenings; visiting engineers and HVAC on the day |
| M-02 | Main | Lobby to lab corridor | Hollow metal, 45 min | Electrified lever | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-1 / 2 | CV8-1 | 2 | Lab, custody, site-wide |
| M-03 | Main | Staff entrance, east | Hollow metal, exterior | Electric strike | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-1 / 3 | CV8-1 | 3 | All staff; cleaning crew evenings |
| M-04 | Main | Screening lab | Hollow metal, not rated | Electric strike | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-1 / 4 | CV8-1 | 4 | Lab, site-wide |
| M-05 | Main | Confirmation lab | Hollow metal, not rated | Electric strike | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-1 / 5 | CV8-1 | 5 | Lab, site-wide |
| M-06 | Main | Extraction lab | Hollow metal, 45 min | Electrified lever | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-1 / 6 | CV8-1 | 6 | Lab, site-wide |
| M-07 | Main | Reagent store | Hollow metal, 90 min | Electrified lever | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-1 / 7 | CV8-1 | 7 | Lab, site-wide |
| M-08 | Main | Administration corridor | Wood, not rated | Electric strike | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-1 / 8 | CV8-1 | 8 | Administration, site-wide; cleaning crew evenings |
| M-09 | Main | Records room | Wood, 20 min | Electric strike | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-2 / 1 | CV8-2 | 1 | Administration, records, site-wide |
| M-10 | Main | Server room | Hollow metal, not rated | Electric strike | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-2 / 2 | CV8-2 | 2 | Site-wide |
| M-11 | Main | North staff exit | Hollow metal, exterior | Electrified exit device trim | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-2 / 3 | CV8-2 | 3 | All staff |
| M-12 | Main | Quality office suite | Wood, not rated | Electric strike | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-2 / 4 | CV8-2 | 4 | Records (Standards Chemist), site-wide |
| M-13 | Main | Break room to courtyard | Aluminum, exterior | Electric strike | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV8-2 / 5 | CV8-2 | 5 | All staff; cleaning crew evenings |
| M-14 | Main | Receiving dock personnel door | Hollow metal, exterior | Electric strike | Fail-secure | Fail-secure | None. Keeps its reader; new cards work on it | - | CR-20 | CR-20 (stays) | Wiegand | CV4L-1 / 1 | CV4L-1 | 1 | Custody, route couriers, site-wide |
| M-15 | Main | Accessioning | Hollow metal, not rated | Electric strike | Fail-secure | Fail-secure | Move to CV8-2. Change reader to encrypted. | A-08, A-09, A-11 | CR-20 | CR-60 | OSDP Secure Channel | CV4L-1 / 2 | CV8-2 | 6 | Custody, site-wide |
| M-16 | Main | Specimen storage | Hollow metal, 45 min | Electrified lever | Fail-secure | Fail-secure | Move to CV8-2. Change reader to encrypted. | A-08, A-09, A-11 | CR-20 | CR-60 | OSDP Secure Channel | CV4L-1 / 3 | CV8-2 | 7 | Custody, site-wide |
| M-17 | Main | Reference standards room | Hollow metal, 45 min | Electrified lever | Fail-secure | Fail-secure | Move to CV8-2. Change reader to encrypted. | A-08, A-09, A-11 | CR-20 | CR-60 | OSDP Secure Channel | CV4L-1 / 4 | CV8-2 | 8 | Reference standards level only (5 people) |
| B-01 | Annex | Front entrance, lobby | Aluminum storefront, pair | Two magnetic locks, 600 lb, 24 V DC | Fail-safe | Fail-safe (magnets stay) | Magnet power through LPS-10 output 1, jumper FAI. Add push-button with 30 s timer in series on output 1, within 5 ft of the door, 40-48 in. high, marked PUSH TO EXIT. Keep motion sensor. Rekey night deadbolt. Reset reader to our key. | D-01, D-02, D-05, A-04, A-11 | KR-40 | KR-40 (stays) | OSDP Secure Channel | MR-1 / 1 | MR-1 | 1 | Annex entry level. Visitors: door station calls Main |
| B-02 | Annex | Staff entrance, west | Hollow metal, exterior | Electric strike | Fail-secure | Fail-secure | Reset reader to our key. Rekey. | D-05, A-04, A-11 | KR-40 | KR-40 (stays) | OSDP Secure Channel | MR-1 / 2 | MR-1 | 2 | Annex entry level |
| B-03 | Annex | Receiving dock personnel door | Hollow metal, exterior | Electric strike | Fail-secure | Fail-secure | Move from MR-2 to MR-5. Reset reader to our key. Rekey. | D-05, A-04, A-11 | KR-40 | KR-40 (stays) | OSDP Secure Channel | MR-2 / 1 | MR-5 | 1 | Annex dock level. Couriers are let in by staff |
| B-04 | Annex | Lobby to corridor | Wood, not rated | One magnetic lock, 600 lb, 24 V DC | Fail-safe | No lock | Switch off the magnet on 25 August. Remove magnet, reader and motion sensor; patch frame. | D-04 | KR-40 | None | - | MR-2 / 2 | None | - | Not locked |
| B-05 | Annex | Accessioning (was compounding) | Hollow metal, not rated | Electric strike | Fail-secure | Fail-secure | Move from MR-3 to MR-5. Reset reader to our key. Rekey. | D-05, A-04, A-11 | KR-40 | KR-40 (stays) | OSDP Secure Channel | MR-3 / 1 | MR-5 | 2 | Annex accessioning level (12 people) |
| B-06 | Annex | Specimen vault (was narcotics room) | Hollow metal, 90 min, label intact | Electric strike, field-selectable action | Fail-safe | FAIL-SECURE (change) | Turn strike screw to fail-secure and reset. Add CR-60 inside as exit reader. Add local sounder inside. LPS jumper HOLD. Rekey; two keys only, sealed. | D-03, D-05, D-06, A-04, A-08, A-11 | KR-40 | KR-40 outside (entry), CR-60 inside (exit) | OSDP Secure Channel, both | MR-3 / 2 | MR-3 | 1 entry, 2 exit | Vault level only (6 people). TWO different vault cards within 15 seconds |
| B-07 | Annex | Receiving to corridor | Hollow metal, not rated | None | - | No lock | None | - | None | None | - | - | None | - | Not locked |
| B-08 | Annex | IT closet | Hollow metal, not rated | Electric strike | Fail-secure | Fail-secure, strike idle | Reader dead after MR-4 leaves Keystep; blank it. Rekey. | D-05 | KR-40 | None in use (KR-40 left on wall, blanked) | - | MR-4 / 1 | None | - | Key: V. Rice, A. Gomez, Facilities Technician. Alarm area 3 always set |
| B-09 | Annex | Administration suite | Wood, not rated | Electric strike | Fail-secure | Fail-secure, strike idle | Blank reader. Rekey. | D-05 | KR-40 | None in use (KR-40 left on wall, blanked) | - | MR-4 / 2 | None | - | Key, issued by A. Gomez |
| B-10 | Annex | Training room | Wood, not rated | Electric strike | Fail-secure | Fail-secure, strike idle | Blank reader. Rekey. | D-05 | KR-40 | None in use (KR-40 left on wall, blanked) | - | MR-5 / 1 | None | - | Key, issued by A. Gomez |
| B-11 | Annex | Restrooms | Wood | None | - | No lock | None | - | None | None | - | - | None | - | Not locked |
| B-12 | Annex | Rear exit, east end of corridor | Hollow metal, exterior | One magnetic lock, 600 lb, 24 V DC | Fail-safe | Mechanical only | Switch off the magnet on 25 August. Remove magnet, reader and motion sensor; patch frame. Rekey outside cylinder. | D-04, D-05 | KR-40 | None: exit only | - | MR-5 / 2 | None | - | Nobody from outside. Keys held by A. Gomez only |
| B-13 | Annex | Mechanical room, outside door | Hollow metal, exterior | None | - | Mechanical only | Rekey | D-05 | None | None | - | - | None | - | Key: Facilities; HVAC engineer let in by staff |
| OH | Annex | Overhead dock door | Overhead, hand-chain | None | - | Padlock inside | None | - | None | None | - | - | None | - | Opened from inside only |

… (more columns in the original file)

**Sheet: Controller ports**

| Controller ports, finished state |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One reader per port. 13 of 16 ports used on the CV-8 pair becomes 16 of 16; the CV-4L keeps one door; three re-used Annex boards are full. |   |   |   |   |   |   |   |   |
| Controller | Where | Port | Door | Location | Reader | Wiring | Changed? | Note |
| CV8-1 | Main server room | 1 | M-01 | Front entrance | CR-20 | Wiegand | No |   |
| CV8-1 | Main server room | 2 | M-02 | Lobby to lab corridor | CR-20 | Wiegand | No |   |
| CV8-1 | Main server room | 3 | M-03 | Staff entrance, east | CR-20 | Wiegand | No |   |
| CV8-1 | Main server room | 4 | M-04 | Screening lab | CR-20 | Wiegand | No |   |
| CV8-1 | Main server room | 5 | M-05 | Confirmation lab | CR-20 | Wiegand | No |   |
| CV8-1 | Main server room | 6 | M-06 | Extraction lab | CR-20 | Wiegand | No |   |
| CV8-1 | Main server room | 7 | M-07 | Reagent store | CR-20 | Wiegand | No |   |
| CV8-1 | Main server room | 8 | M-08 | Administration corridor | CR-20 | Wiegand | No |   |
| CV8-2 | Main server room | 1 | M-09 | Records room | CR-20 | Wiegand | No |   |
| CV8-2 | Main server room | 2 | M-10 | Server room | CR-20 | Wiegand | No |   |
| CV8-2 | Main server room | 3 | M-11 | North staff exit | CR-20 | Wiegand | No |   |
| CV8-2 | Main server room | 4 | M-12 | Quality office suite | CR-20 | Wiegand | No |   |
| CV8-2 | Main server room | 5 | M-13 | Break room to courtyard | CR-20 | Wiegand | No |   |
| CV8-2 | Main server room | 6 | M-15 | Accessioning | CR-60 | OSDP Secure Channel | Yes | From CV4L-1 port 2. Set this port to OSDP. Old reader kept until the new one reads |
| CV8-2 | Main server room | 7 | M-16 | Specimen storage | CR-60 | OSDP Secure Channel | Yes | From CV4L-1 port 3. Set this port to OSDP. Old reader kept until the new one reads |
| CV8-2 | Main server room | 8 | M-17 | Reference standards room | CR-60 | OSDP Secure Channel | Yes | From CV4L-1 port 4. Set this port to OSDP. Old reader kept until the new one reads |
| CV4L-1 | Main server room | 1 | M-14 | Receiving dock personnel door | CR-20 | Wiegand | No | Runs on Corvane 7.9 LTS; would go dark on 8.x |
| CV4L-1 | Main server room | 2 | empty | - | - | - | Yes | Freed. Wiegand only: do not use for a specimen door |
| CV4L-1 | Main server room | 3 | empty | - | - | - | Yes | Freed. Wiegand only: do not use for a specimen door |
| CV4L-1 | Main server room | 4 | empty | - | - | - | Yes | Freed. Wiegand only: do not use for a specimen door |
| MR-1 (-O) | Annex IT closet | 1 | B-01 | Front entrance, lobby | KR-40 | OSDP Secure Channel | Wiring | Remove the fire relay pair from the board input; it goes to LPS-10 |
| MR-1 (-O) | Annex IT closet | 2 | B-02 | Staff entrance, west | KR-40 | OSDP Secure Channel | Wiring |   |
| MR-3 (-O) | Annex IT closet | 1 | B-06 entry | Specimen vault (was narcotics room) | KR-40 | OSDP Secure Channel | Yes | Two-person rule on. Entry reader moves from port 2 to port 1 |
| MR-3 (-O) | Annex IT closet | 2 | B-06 exit | Specimen vault (was narcotics room) | CR-60 | OSDP Secure Channel | Yes | New reader inside the vault. Spare relay on this board drives the sounder |
| MR-5 (-O) | Annex IT closet | 1 | B-03 | Receiving dock personnel door | KR-40 | OSDP Secure Channel | Yes | From MR-2 port 1 |
| MR-5 (-O) | Annex IT closet | 2 | B-05 | Accessioning (was compounding) | KR-40 | OSDP Secure Channel | Yes | From MR-3 port 1 |
| MR-2 (-K) | Annex IT closet | 1-2 | removed | - | - | - | Yes | Keyed to Keystep at the factory; cannot be changed. Remove after B-03 has moved |
| MR-4 (-K) | Annex IT closet | 1-2 | removed | - | - | - | Yes | Same. B-08 and B-09 go to key |
| Order of board work in the Annex (one board a day, so there is always a working way in) |   |   |   |   |   |   |   |   |
| Mon 21 Sep: MR-5. B-10 goes to key; B-03 and B-05 land on MR-5 and join Corvane. B-01 and B-02 still on Keystep. |   |   |   |   |   |   |   |   |
| Tue 22 Sep: MR-3. Vault: strike to fail-secure, exit reader, sounder, two-person rule. B-01 and B-02 still on Keystep. |   |   |   |   |   |   |   |   |
| Wed 23 Sep: MR-1. B-01 and B-02 join Corvane. MR-2 and MR-4 switched off. Keystep no longer used. |   |   |   |   |   |   |   |   |
| Door licences (one per door; a door with two readers counts once) |   |   |   |   |   |   |   |   |
| Owned |   | 24 |   |   |   |   |   |   |
| Main doors |   | 17 |   |   |   |   |   |   |
| Annex doors |   | 5 |   | B-01, B-02, B-03, B-05, B-06 |   |   |   |   |
| Left |   | 2 |   |   |   |   |   |   |

**Sheet: Cameras**

| Cameras: 22 in Main, 13 in the Annex, 1 door station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All recorded continuously. Specimen-area views keep 120 days (DR-101, the longest live contract); all others 30. DR-088 asked for 180 but ended on 31 January 2025. Yellow = replaced because the maker is covered by FAR 52.204-25; green = new view. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Building | View | Make and model, as found | Maker by network address (scan 6 Aug) | Finished model | Price code | IP address | Specimen area view | Days of video kept | Mbps | Mbps from | Disk needed, TB | PoE class | PoE watts reserved | Cable run, ft |
| MC-01 | Main | Front walk and entrance | Norrland N3-B4 | Norrland | Norrland N3-B4 (stays) | - | 10.10.30.11 | N | 30 | 3.1 | measured | 1.0044 | - | - | 201 |
| MC-02 | Main | Main lobby | Norrland N2-D3 | Norrland | Norrland N2-D3 (stays) | - | 10.10.30.12 | N | 30 | 2.2 | measured | 0.7128 | - | - | 223 |
| MC-03 | Main | Parking lot, south | Norrland N3-B4 | Norrland | Norrland N3-B4 (stays) | - | 10.10.30.13 | N | 30 | 3.3 | measured | 1.0692 | - | - | 124 |
| MC-04 | Main | Parking lot, east | Norrland N3-B4 | Norrland | Norrland N3-B4 (stays) | - | 10.10.30.14 | N | 30 | 3 | measured | 0.972 | - | - | 182 |
| MC-05 | Main | Staff entrance, east | Norrland N2-D3 | Norrland | Norrland N2-D3 (stays) | - | 10.10.30.15 | N | 30 | 2.4 | measured | 0.7776 | - | - | 150 |
| MC-06 | Main | Administration corridor | Norrland N2-D3 | Norrland | Norrland N2-D3 (stays) | - | 10.10.30.16 | N | 30 | 1.9 | measured | 0.6156 | - | - | 96 |
| MC-07 | Main | Lab corridor, west | Norrland N2-D3 | Norrland | Norrland N2-D3 (stays) | - | 10.10.30.17 | N | 30 | 2.3 | measured | 0.7452 | - | - | 108 |
| MC-08 | Main | Lab corridor, east | Norrland N2-D3 | Norrland | Norrland N2-D3 (stays) | - | 10.10.30.18 | N | 30 | 2.2 | measured | 0.7128 | - | - | 218 |
| MC-09 | Main | Records room | Norrland N3-D4 | Norrland | Norrland N3-D4 (stays) | - | 10.10.30.19 | N | 30 | 1.8 | measured | 0.5832 | - | - | 63 |
| MC-10 | Main | Server room | Norrland N3-D4 | Norrland | Norrland N3-D4 (stays) | - | 10.10.30.20 | N | 30 | 1.6 | measured | 0.5184 | - | - | 239 |
| MC-11 | Main | North exit | Norrland N2-D3 | Norrland | Norrland N2-D3 (stays) | - | 10.10.30.21 | N | 30 | 2.5 | measured | 0.81 | - | - | 210 |
| MC-12 | Main | Accessioning bench, north | Norrland N3-D4 | Norrland | Norrland N3-D4 (stays) | - | 10.10.30.22 | Y | 120 | 2.9 | measured | 3.7584 | - | - | 92 |
| MC-13 | Main | Accessioning bench, south | Norrland N3-D4 | Norrland | Norrland N3-D4 (stays) | - | 10.10.30.23 | Y | 120 | 2.7 | measured | 3.4992 | - | - | 116 |
| MC-14 | Main | Receiving dock, inside | Aurient AV-T4M turret | Hangzhou Hikvision | Norrland N3-D4 | V-05 | 10.10.30.24 | Y | 120 | 2.8 | data sheet | 3.6288 | - | - | 124 |
| MC-15 | Main | Specimen storage, aisle 1 | Norrland N2-D3 | Norrland | Norrland N2-D3 (stays) | - | 10.10.30.25 | Y | 120 | 2.6 | measured | 3.3696 | - | - | 142 |
| MC-16 | Main | Specimen storage, aisle 2 | Norrland N2-D3 | Norrland | Norrland N2-D3 (stays) | - | 10.10.30.26 | Y | 120 | 2.8 | measured | 3.6288 | - | - | 119 |
| MC-17 | Main | Reference standards room | Norrland N3-D4 | Norrland | Norrland N3-D4 (stays) | - | 10.10.30.27 | Y | 120 | 2.5 | measured | 3.24 | - | - | 95 |
| MC-18 | Main | Specimen corridor | Norrland N3-D4 | Norrland | Norrland N3-D4 (stays) | - | 10.10.30.28 | Y | 120 | 3 | measured | 3.888 | - | - | 92 |
| MC-19 | Main | Receiving dock, outside | Norrland N3-B4 | Norrland | Norrland N3-B4 (stays) | - | 10.10.30.29 | N | 30 | 3.2 | measured | 1.0368 | - | - | 227 |
| MC-20 | Main | Courtyard door | Norrland N2-D3 | Norrland | Norrland N2-D3 (stays) | - | 10.10.30.30 | N | 30 | 2.1 | measured | 0.6804 | - | - | 194 |
| MC-21 | Main | Reagent store | Norrland N3-D4 | Norrland | Norrland N3-D4 (stays) | - | 10.10.30.31 | N | 30 | 2 | measured | 0.648 | - | - | 153 |
| MC-22 | Main | Generator pad | Norrland N3-B4 | Norrland | Norrland N3-B4 (stays) | - | 10.10.30.32 | N | 30 | 2.9 | measured | 0.9396 | - | - | 153 |
| AC-01 | Annex | Front entrance, outside | LookNorth LN-B4 bullet | Zhejiang Dahua | Norrland N3-B4 | V-02 | 10.20.30.11 | N | 30 | 3 | data sheet | 0.972 | 4 | 30 | 212 |
| AC-02 | Annex | Lobby | LookNorth LN-D4 dome | Zhejiang Dahua | Norrland N3-D4 | V-01 | 10.20.30.12 | N | 30 | 2.8 | data sheet | 0.9072 | 3 | 15.4 | 118 |
| AC-03 | Annex | Staff entrance, outside | LookNorth LN-B4 bullet | Zhejiang Dahua | Norrland N3-B4 | V-02 | 10.20.30.13 | N | 30 | 3 | data sheet | 0.972 | 4 | 30 | 231 |
| AC-04 | Annex | Dock, outside | LookNorth LN-B4 bullet | Zhejiang Dahua | Norrland N3-B4 | V-02 | 10.20.30.14 | N | 30 | 3 | data sheet | 0.972 | 4 | 30 | 204 |
| AC-05 | Annex | Receiving, inside | LookNorth LN-D4 dome | Zhejiang Dahua | Norrland N3-D4 | V-01 | 10.20.30.15 | Y | 120 | 2.8 | data sheet | 3.6288 | 3 | 15.4 | 168 |
| AC-06 | Annex | Corridor, west end | LookNorth LN-D4 dome | Zhejiang Dahua | Norrland N3-D4 | V-01 | 10.20.30.16 | N | 30 | 2.8 | data sheet | 0.9072 | 3 | 15.4 | 142 |
| AC-07 | Annex | Corridor at vault door | LookNorth LN-D4 dome | Zhejiang Dahua | Norrland N3-D4 | V-01 | 10.20.30.17 | Y | 120 | 2.8 | data sheet | 3.6288 | 3 | 15.4 | 74 |
| AC-08 | Annex | Accessioning, north bench | LookNorth LN-D4 dome | Zhejiang Dahua | Norrland N3-D4 | V-01 | 10.20.30.18 | Y | 120 | 2.8 | data sheet | 3.6288 | 3 | 15.4 | 121 |
| AC-09 | Annex | Vault, aisle 1 | LookNorth LN-D4 dome | Zhejiang Dahua | Norrland N3-D4 | V-01 | 10.20.30.19 | Y | 120 | 2.8 | data sheet | 3.6288 | 3 | 15.4 | 88 |
| AC-10 | Annex | IT closet | LookNorth LN-D4 dome | Zhejiang Dahua | Norrland N3-D4 | V-01 | 10.20.30.20 | N | 30 | 2.8 | data sheet | 0.9072 | 3 | 15.4 | 26 |
| AC-11 | Annex | Parking lot (4-lens) | LookNorth LN-M4 multi-lens | Zhejiang Dahua | Norrland N3-M4 | V-03 | 10.20.30.21 | N | 30 | 8 | data sheet | 2.592 | 4 | 30 | 287 |
| AC-12 | Annex | Accessioning, south bench | none | - | Norrland N3-D4 | V-01 | 10.20.30.22 | Y | 120 | 2.8 | data sheet | 3.6288 | 3 | 15.4 | 133 |
| AC-13 | Annex | Vault, aisle 2 | none | - | Norrland N3-D4 | V-01 | 10.20.30.23 | Y | 120 | 2.8 | data sheet | 3.6288 | 3 | 15.4 | 97 |
| DS-01 | Annex | Front entrance, outside (door station) | LookNorth LN-VTO2 | Zhejiang Dahua | Norrland N-DS2 | V-12 | 10.20.30.40 | N | not recorded | 0 | - | 0 | 3 | 15.4 | - |
| Total |   |   |   |   |   |   |   |   |   | 98 |   | 66.8412 |   | 274 |   |
| IP addresses for replacements are the ones already in use; AC-12, AC-13 are proposed. V. Rice confirms all addresses on the security network. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Main can go to 120 / 30 days now, on the disks it has. See Power and storage, part B. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All cameras and servers take time from one clock source (V. Rice), so a door record and its clip carry the same time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Alarm points**

| Annex alarm panel: new Brightline B32 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 17 points used of 24. The B32 is its own listed panel with its own battery and two ways to report, so a fault in Main cannot silence the Annex. It replaces the Sentry S32, last heard from on 30 June. |   |   |   |   |   |   |   |   |
| Point | Device | Lands on | Area | Point type | End-of-line resistor | Price code | Work date | What the central station does / note |
| 1 | B-01 door contact | B32 on board | 1 Annex general | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Calls police and the call list when the area is set |
| 2 | B-02 door contact | B32 on board | 1 Annex general | Burglary delayed | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Delay lets a key-holder reach the keypad if the card link is down |
| 3 | B-03 door contact | B32 on board | 1 Annex general | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Calls police and the call list when the area is set |
| 4 | B-12 door contact | B32 on board | 1 Annex general | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Also an on-screen notice in Corvane at every opening, set or not |
| 5 | B-13 door contact | B32 on board | 1 Annex general | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Also an on-screen notice in Corvane at every opening |
| 6 | Overhead dock door contact | B32 on board | 1 Annex general | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Also an on-screen notice in Corvane at every opening |
| 7 | Lobby glass-break | B32 on board | 1 Annex general | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Calls police and the call list when the area is set |
| 8 | Corridor motion, west | B32 on board | 1 Annex general | Burglary delayed | Change 2.2 k to 1 k | I-05 | 2026-09-10 | On the path from B-02 to the keypad |
| 9 | Corridor motion, east | B-EX8 no. 1 | 1 Annex general | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Calls police and the call list when the area is set |
| 10 | B-06 vault door contact | B-EX8 no. 1 | 2 Vault | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Vault area is disarmed only by the second valid card |
| 11 | Vault motion | B-EX8 no. 1 | 2 Vault | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Calls police and the call list when the area is set |
| 12 | IT closet motion | B-EX8 no. 1 | 3 IT closet | Burglary instant | Change 2.2 k to 1 k | I-05 | 2026-09-10 | Always set; disarm by personal code at the keypad before opening B-08 with a key |
| 13 | Freezer ULT-01, dry alarm contact | B-EX8 no. 1 | 4 Freezers (never disarmed) | 24-hour supervisory | 1 k, new | I-08 | 2026-09-17 | Calls the freezer list at any hour. Reaches two people from the vault list, because the vault takes two to open |
| 14 | Freezer ULT-02, dry alarm contact | B-EX8 no. 1 | 4 Freezers (never disarmed) | 24-hour supervisory | 1 k, new | I-08 | 2026-09-17 | Calls the freezer list at any hour. Reaches two people from the vault list, because the vault takes two to open |
| 15 | Freezer ULT-03, dry alarm contact | B-EX8 no. 1 | 4 Freezers (never disarmed) | 24-hour supervisory | 1 k, new | I-08 | 2026-09-17 | Calls the freezer list at any hour. Reaches two people from the vault list, because the vault takes two to open |
| 16 | Freezer ULT-04, dry alarm contact | B-EX8 no. 1 | 4 Freezers (never disarmed) | 24-hour supervisory | 1 k, new | I-08 | 2026-09-17 | Calls the freezer list at any hour. Reaches two people from the vault list, because the vault takes two to open |
| 17 | Freezer ULT-05, dry alarm contact | B-EX8 no. 2 | 4 Freezers (never disarmed) | 24-hour supervisory | 1 k, new | I-08 | 2026-09-17 | Calls the freezer list at any hour. Reaches two people from the vault list, because the vault takes two to open |
| 18 | Spare | B-EX8 no. 2 | - | - | - | - | - | Fit 1 k resistor or leave unprogrammed |
| 19 | Spare | B-EX8 no. 2 | - | - | - | - | - | Fit 1 k resistor or leave unprogrammed |
| 20 | Spare | B-EX8 no. 2 | - | - | - | - | - | Fit 1 k resistor or leave unprogrammed |
| 21 | Spare | B-EX8 no. 2 | - | - | - | - | - | Fit 1 k resistor or leave unprogrammed |
| 22 | Spare | B-EX8 no. 2 | - | - | - | - | - | Fit 1 k resistor or leave unprogrammed |
| 23 | Spare | B-EX8 no. 2 | - | - | - | - | - | Fit 1 k resistor or leave unprogrammed |
| 24 | Spare | B-EX8 no. 2 | - | - | - | - | - | Fit 1 k resistor or leave unprogrammed |
| Panel and reporting |   |   |   |   |   |   |   |   |
| Annex reporting |   | Dual-path communicator (I-02): Annex internet line and LTE cellular, both supervised. Not through Main. |   |   |   |   |   |   |
| Annex address |   | 10.20.40.40 proposed, on the security network, for the Corvane driver only. The panel reports whether or not Corvane can see it. |   |   |   |   |   |   |
| Keypad |   | Corridor, beside B-02. Each person has an own code; no shared code. |   |   |   |   |   |   |
| Main B128 |   | Stays. Firmware 2.9 to 3.1 or later (I-07), needed by the Corvane driver. No points move. Check that the Main freezer points are type 24-hour supervisory. |   |   |   |   |   |   |
| Corvane |   | Driver I-06 shows both panels on one screen and carries the disarm-by-card command. |   |   |   |   |   |   |
| Sentry S32 |   | Remove after the B32 has sent a test signal. Cancel its phone line and 3G account (J. Abebe). |   |   |   |   |   |   |
| Fire panel FW-50 |   | Separate and unchanged. Keeps its own cellular reporting to Midsouth. |   |   |   |   |   |   |
| Not used: B-IPX |   | It only extends Main's panel. If the link or Main fails, the Annex stops reporting, which endorsement 14 forbids. |   |   |   |   |   |   |
| Freezer call order |   | J. Stewart, then 1018, 1019, 1033, 1034, S. Phillips. Midsouth keeps calling until two have answered. J. Stewart confirms the order and the phone numbers. |   |   |   |   |   |   |

**Sheet: What triggers what**

| What each system does when something happens in another |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| "Nothing" is deliberate: that system is not meant to react. The last column shows what still works if the server or the link between buildings is down. |   |   |   |   |   |   |   |   |   |
| No. | When this happens | Doors and locks | Corvane record and screen | Cameras (Halden) | Intrusion alarm | Fire alarm | Central station | Who does what | Needs server or link? |
| Normal use |   |   |   |   |   |   |   |   |   |
| 1 | A valid card at B-01, B-02 or B-03 | That door unlocks | Person, door, time | Clip linked: door's camera | Area 1 disarms on the first valid card | Nothing | Nothing | - | Door works from board memory. Link to clip, disarm by card and live record wait for the server; use keypad code |
| 2 | A card that is not allowed, any door | Stays locked | Refused, with reason | Clip linked | Nothing | Nothing | Nothing | A. Gomez reviews weekly | No |
| 3 | A valid card at M-15, M-16, M-17 or B-05 | That door unlocks | Person, door, time | Clip linked: camera on Doors sheet | Main: as today. B-05: nothing | Nothing | Nothing | - | Door no; clip link yes |
| 4 | One vault card at B-06, no second within 15 seconds | Stays locked | Two-person entry not completed | Clip linked: AC-07 | Area 2 stays set | Nothing | Nothing | - | No |
| 5 | Two different vault cards at B-06 within 15 seconds | Vault unlocks | Both names, time in | Clip linked: AC-07 | Area 2 disarms on the second card only | Nothing | Nothing | - | Door no; disarm yes |
| 6 | Vault card at the inside reader, door opens | Lever is free; reader does not control it | Name, time out | Clip linked: AC-09 | Nothing | Nothing | Nothing | Each person cards out, every time | No; record uploads later |
| 7 | Visitor presses the door station at B-01 | Person in Main can open B-01 | Opening logged | Live call at the Halden workstation | Nothing | Nothing | Nothing | Main front desk answers | Yes. If down: posted phone number |
| 8 | Push-button at B-01 | Magnets lose power for 30 seconds | Door opened from inside | Nothing | Nothing | Nothing | Nothing | - | No. Wired in series with the lock |
| 9 | Last person leaves the Annex | - | Area shown as set | Nothing | Set area 1 (and 2) at the keypad, or from Corvane | Nothing | Receives setting if reporting is on | Last person out. A. Gomez checks the screen | Keypad no; Corvane yes |
| Something is wrong |   |   |   |   |   |   |   |   |   |
| 10 | B-06 opens from inside with no card out in the last 10 seconds | Door opens; nobody is held | EXIT WITHOUT CARD, on screen | AC-09 and AC-07 called up | Nothing (area already disarmed) | Nothing | Nothing | S. Phillips or A. Gomez asks who and notes it the same day | Yes for log and sounder. If down, contact at point 10 and video still show it |
| 11 | A Corvane door is forced or held open | - | Forced / held alarm, on screen | Door's camera called up | If the area is set: burglary alarm | Nothing | If the area is set: calls police and list | A. Gomez or front desk looks at the camera | Screen yes; alarm no |
| 12 | B-12, B-13 or the overhead door opens | Mechanical; no effect | Point opens, on screen, any hour | Continuous video; find by time | If area 1 is set: burglary alarm | Nothing | If set: calls police and list | Front desk checks it was one of us | Screen yes; alarm no |
| 13 | Burglary alarm in the Annex | No change. Doors stay locked | Alarm on screen | Nearest camera by time | B32 sounds and reports by both paths | Nothing | Calls police and list | Call list. Nobody enters alone | No |
| 14 | A freezer warms up, any hour | Vault still takes two cards | Point in alarm, on screen | AC-09, AC-13 to look | Supervisory signal from point 13-17. Never disarmed | Nothing | Calls the freezer list until two answer | Two people from the vault list attend | No. B32 reports on its own |
| 15 | A card is lost | Card refused once switched off | Card disabled | Nothing | Nothing | Nothing | Nothing | Holder tells A. Gomez or V. Rice at once; switched off the same hour | Yes. If link is down, boards learn when it returns |
| Fire |   |   |   |   |   |   |   |   |   |
| 16 | Fire alarm in the Annex (any pull, smoke, heat or waterflow) | B-01 magnets lose power at LPS-10 and the door is open. B-12 push bar, B-02, B-03, B-05, B-06, B-08 to B-10 levers always free. VAULT AND ACCESSIONING STAY LOCKED from the corridor | Openings logged as they happen. Corvane unlocks nothing | Continuous video; AC-01, AC-07, AC-09 by time | No change. Intrusion points keep working | FW-50 sounds, stops the air handler (R1), opens R2 | FW-50 reports on its own cellular | Everyone out. Nobody goes back for a card. Fire department gets the sealed vault key from the key box if there is one | No. One relay, one wire, one supply, all in the Annex |
| 17 | Annex fire panel is reset | B-01 locks again at once | - | Nothing | Nothing | R2 closes | Restore signal | A. Gomez checks B-01 is shut and locked; S. Phillips checks the vault records | No |
| 18 | Fire alarm in Main | No electric release needed: every Main door is free from inside. No effect on the Annex | Openings logged | Continuous video | Nothing | Main panel as today | As today | As today | No |
| Power, network and server |   |   |   |   |   |   |   |   |   |
| 19 | Mains power lost in the Annex | LPS-10 battery holds B-01; estimate 12 hours or more. Strikes stay locked, levers free | Boards run on their backup; confirm what feeds them | Run on the UPS; see Power and storage | B32 on own battery, 24 hours | FW-50 on own battery | AC-loss signals from B32 and FW-50 | V. Rice, A. Gomez. J. Stewart: freezers have no standby generator that I know of | No |
| 20 | LPS-10 battery runs out, or the supply fails | B-01 opens. All other doors stay locked outside | B-01 position, if running | Nothing | Point 1 alarms if opened while set | - | Burglary signal if opened | Throw the night deadbolt once the building is empty | No |
| 21 | Link between the buildings is cut | Annex doors work from memory, two-person rule included (both readers on one board) | Annex shown offline; records upload on return | Annex video is NOT recorded while the link is down | B32 still reports by its own two paths | Nothing | As normal | V. Rice. If over 1 hour in working hours, two people log vault entry on paper | This is the loss of the link |
| 22 | Power or network lost in Main | Annex doors and fire release carry on | Server down: no live record until it returns | No recording in either building if the recorder is down | Both panels report on their own | Both as normal | As normal | V. Rice | This is the loss of the server |
| 23 | Annex internet line is down | No effect | No effect | No effect | B32 reports by cellular; path-trouble signal | Nothing | Receives trouble signal | V. Rice | No |

**Sheet: Cardholders**

| Who gets a card, and what it opens |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 people: 36 on the roster of 14 August and the 6 approved non-employees. One dual-technology card each; it works on the old readers in Main and the encrypted readers in both buildings. 50 cards ordered, numbers 5001-5050. Green = vault list. Names as given on the roster. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Emp. / ref | Name | Title or role | Department or company | Main card today | Main level today | Keystep user today | New levels in Corvane | New card no. | Annex outside doors | Accessioning B-05 | Vault B-06 | Card handed over | Change from today |
| 1002 | Arthur Wheeler | President and Laboratory Director | Management | 4001 | ALL DOORS 24X7 | DRT-1002 | SITE-WIDE MAIN, REFERENCE STANDARDS, ANNEX ENTRY, ANNEX ACCESSIONING | 5001 | B-01, B-02 | Yes | - | 2026-09-17 | Loses ALL DOORS 24X7. Annex, but not the vault. |
| 1004 | Denise Black | Chief Operating Officer | Management | 4003 | ALL DOORS 24X7 | DRT-1004 | SITE-WIDE MAIN, ANNEX ENTRY | 5002 | B-01, B-02 | - | - | 2026-09-17 | Loses ALL DOORS 24X7. No longer opens M-17. Annex, but not the vault. |
| 1005 | (with HR) | Deputy Laboratory Director | Management | 4004 | ALL DOORS 24X7 | - | SITE-WIDE MAIN, REFERENCE STANDARDS, ANNEX ENTRY, ANNEX ACCESSIONING | 5003 | B-01, B-02 | Yes | - | 2026-09-17 | Loses ALL DOORS 24X7. Annex, but not the vault. |
| 1007 | Silvia Phillips | Quality and Custody Manager | Quality | 4007 | ALL DOORS 24X7 | DRT-1007 | SITE-WIDE MAIN, REFERENCE STANDARDS, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING, ANNEX VAULT | 5004 | B-01, B-02, B-03 | Yes | YES | 2026-09-17 | Loses ALL DOORS 24X7. Vault, with a second person. |
| 1009 | (with HR) | Certifying Scientist | Confirmation | 4008 | LAB GENERAL | - | LAB GENERAL | 5005 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1010 | (with HR) | Certifying Scientist | Confirmation | 4009 | LAB GENERAL | - | LAB GENERAL | 5006 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1011 | Vernon Rice | IT Administrator | IT | 4010 | ALL DOORS 24X7 | DRT-1011 | SITE-WIDE MAIN, ANNEX ENTRY | 5007 | B-01, B-02 | - | - | 2026-09-17 | Loses ALL DOORS 24X7. No longer opens M-17. Annex, but not the vault. |
| 1013 | Janet Abebe | Contracts and HR Administrator | Administration | 4011 | ADMIN | - | ADMIN | 5008 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1014 | (with HR) | Accounts Specialist | Administration | 4014 | ADMIN | - | ADMIN | 5009 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1016 | Julia Stewart | Specimen Storage Lead | Specimen Custody | 4016 | ALL DOORS 24X7 | DRT-1016 | SITE-WIDE MAIN, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING, ANNEX VAULT | 5010 | B-01, B-02, B-03 | Yes | YES | 2026-09-17 | Loses ALL DOORS 24X7. No longer opens M-17. Vault, with a second person. |
| 1018 | (with HR) | Custody Technician II | Specimen Custody | 4017 | ALL DOORS 24X7 | DRT-1018 | CUSTODY AREAS, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING, ANNEX VAULT | 5011 | B-01, B-02, B-03 | Yes | YES | 2026-09-17 | Loses ALL DOORS 24X7. Same level as the other Custody Technician II. No longer opens M-17. Vault, with a second person. |
| 1019 | (with HR) | Custody Technician II | Specimen Custody | 4024 | CUSTODY AREAS | - | CUSTODY AREAS, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING, ANNEX VAULT | 5012 | B-01, B-02, B-03 | Yes | YES | 2026-09-17 | Vault, with a second person. |
| 1021 | (with HR) | LC-MS Analyst | Confirmation | 4025 | LAB GENERAL | - | LAB GENERAL | 5013 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1022 | (with HR) | LC-MS Analyst | Confirmation | 4026 | LAB GENERAL | - | LAB GENERAL | 5014 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1024 | (with HR) | Extraction Chemist | Extraction | 4027 | LAB GENERAL | - | LAB GENERAL | 5015 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1025 | (with HR) | Extraction Chemist | Extraction | 4028 | LAB GENERAL | - | LAB GENERAL | 5016 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1027 | (with HR) | Quality Deputy | Quality | 4030 | ALL DOORS 24X7 | - | SITE-WIDE MAIN, REFERENCE STANDARDS, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING | 5017 | B-01, B-02, B-03 | Yes | - | 2026-09-17 | Loses ALL DOORS 24X7. Annex, but not the vault. |
| 1028 | (with HR) | Screening Analyst | Screening | 4033 | LAB GENERAL | - | LAB GENERAL | 5018 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1030 | (with HR) | Screening Analyst | Screening | 4035 | LAB GENERAL | - | LAB GENERAL | 5019 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1031 | (with HR) | Screening Analyst | Screening | 4036 | LAB GENERAL | - | LAB GENERAL | 5020 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1033 | (with HR) | Custody Technician I | Specimen Custody | 4037 | CUSTODY AREAS | - | CUSTODY AREAS, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING, ANNEX VAULT | 5021 | B-01, B-02, B-03 | Yes | YES | 2026-09-17 | Vault, with a second person. |
| 1034 | (with HR) | Custody Technician I | Specimen Custody | 4038 | CUSTODY AREAS | - | CUSTODY AREAS, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING, ANNEX VAULT | 5022 | B-01, B-02, B-03 | Yes | YES | 2026-09-17 | Vault, with a second person. |
| 1036 | (with HR) | Client Services Rep | Administration | 4041 | ADMIN | - | ADMIN | 5023 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1037 | (with HR) | Client Services Rep | Administration | 4044 | ADMIN | - | ADMIN | 5024 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1038 | Adaeze Gomez | Security and Facilities Specialist | Facilities | 4048 | ALL DOORS 24X7 | DRT-1038 | SITE-WIDE MAIN, ANNEX ENTRY, ANNEX DOCK | 5025 | B-01, B-02, B-03 | - | - | 2026-09-17 | Loses ALL DOORS 24X7. No longer opens M-17. Annex, but not the vault. |
| 1040 | (with HR) | Facilities Technician | Facilities | 4049 | ALL DOORS 24X7 | DRT-1040 | SITE-WIDE MAIN, ANNEX ENTRY, ANNEX DOCK | 5026 | B-01, B-02, B-03 | - | - | 2026-09-17 | Loses ALL DOORS 24X7. No longer opens M-17. Annex, but not the vault. |
| 1041 | (with HR) | Accessioner | Specimen Custody | 4050 | CUSTODY AREAS | DRT-1041 | CUSTODY AREAS, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING | 5027 | B-01, B-02, B-03 | Yes | - | 2026-09-17 | Annex, but not the vault. |
| 1042 | (with HR) | Accessioner | Specimen Custody | 4071/4051 | CUSTODY AREAS | - | CUSTODY AREAS, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING | 5028 | B-01, B-02, B-03 | Yes | - | 2026-09-17 | Has two live cards; 4071 goes off now. Annex, but not the vault. |
| 1044 | (with HR) | LC-MS Analyst | Confirmation | 4052 | LAB GENERAL | - | LAB GENERAL | 5029 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1046 | (with HR) | Extraction Chemist | Extraction | 4053 | LAB GENERAL | - | LAB GENERAL | 5030 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1047 | (with HR) | Accessioner (evening) | Specimen Custody | 4054 | CUSTODY AREAS | - | CUSTODY AREAS, ANNEX ENTRY, ANNEX DOCK, ANNEX ACCESSIONING | 5031 | B-01, B-02, B-03 | Yes | - | 2026-09-17 | Annex, but not the vault. |
| 1049 | (with HR) | Screening Analyst | Screening | 4059 | LAB GENERAL | - | LAB GENERAL | 5032 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1050 | (with HR) | Standards Chemist | Quality | 4060 | LAB + RECORDS | - | LAB + RECORDS, REFERENCE STANDARDS | 5033 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1052 | (with HR) | Client Services Rep | Administration | 4061 | ADMIN | - | ADMIN | 5034 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1053 | (with HR) | Extraction Technician | Extraction | 4062 | LAB GENERAL | - | LAB GENERAL | 5035 | - | - | - | 2026-09-22 | New card, same Main doors. No Annex access until the job needs it. |
| 1055 | (with HR) | Courier Driver | Specimen Custody | 4066 | CUSTODY AREAS | - | CUSTODY AREAS, ANNEX ENTRY, ANNEX DOCK | 5036 | B-01, B-02, B-03 | - | - | 2026-09-17 | Annex, but not the vault. |
| C-02 | - | Cleaning crew lead | Ridge Commercial Cleaning | 4081 | ALL DOORS 24X7 | DRT-C-02 | CLEANING, EVENINGS | 5037 | - | - | - | 2026-09-22 | Loses ALL DOORS 24X7. No lab, specimen or Annex door; let in and escorted there. |
| C-05 | - | Cleaning crew | Ridge Commercial Cleaning | 4084 | ESCORTED | - | CLEANING, EVENINGS | 5038 | - | - | - | 2026-09-22 | Same as the crew lead. |
| C-07 | - | Route courier | Tri-Rivers Medical Courier | 4085 | RECEIVING | - | RECEIVING | 5039 | - | - | - | 2026-09-22 | Main dock only. Let in by staff at B-03. |
| C-08 | - | Route courier (relief) | Tri-Rivers Medical Courier | 4088 | RECEIVING | - | RECEIVING | 5040 | - | - | - | 2026-09-22 | Main dock only. Let in by staff at B-03. |
| C-11 | - | HVAC technician | Cash River Mechanical | 4091 | ESCORTED | DRT-C-11 | VISIT DAY | 5041 | - | - | - | 2026-09-22 | Card kept at the Main front desk, switched on for the visit. Keystep card goes. |
| C-12 | - | Instrument service engineer | Analytical Field Service Co. | 4098 | ESCORTED | - | VISIT DAY | 5042 | - | - | - | 2026-09-22 | Card kept at the Main front desk, switched on for the visit. |
| Counts |   |   |   |   |   |   |   |   |   |   |   |   |   |
| People with a card |   |   | 42 |   |   |   |   |   |   |   |   |   |   |
| May enter the Annex |   |   | 17 |   |   |   |   |   |   |   |   |   |   |
| May enter Accessioning B-05 |   |   | 12 |   |   |   |   |   |   |   |   |   |   |
| May enter the vault B-06 |   |   | 6 |   |   |   |   |   |   |   |   |   |   |
| Spare cards from two packs |   |   | 8 |   |   |   |   |   |   |   |   |   |   |
| Card numbers 5001-5050 do not appear in either list. Corvane treats the card number alone as the key, so two live cards can never share a number. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 17 blank proximity cards on the shelf (4164-4180) are not to be issued. They cannot open a specimen door and can be copied. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vault list: S. Phillips, 13 August 2026. Nobody is added without her signature. The President, COO, IT and Security are not on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Access levels**

| Access levels, door by door |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A person's access is the sum of their levels. Main door lists are proposed: the Corvane export names the levels but not their doors. Compare with the Corvane level report before loading. Hours are my assumption where the folder is silent. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Door | Location | SITE-WIDE MAIN | LAB GENERAL | LAB + RECORDS | ADMIN | CUSTODY AREAS | REFERENCE STANDARDS | RECEIVING | CLEANING, EVENINGS | VISIT DAY | ANNEX ENTRY | ANNEX DOCK | ANNEX ACCESSIONING | ANNEX VAULT |
|   | Hours | Always | Always | Always | Always | Always | Always | Daily 6 am-10 pm | Mon-Fri 5-10 pm | Mon-Fri 7 am-6 pm, card on for the day | Always | Always | Always | Always; two people |
|   | People holding it | 9 | 13 | 1 | 5 | 8 | 5 | 2 | 2 | 2 | 17 | 13 | 12 | 6 |
| M-01 | Front entrance | Yes | Yes | Yes | Yes | Yes |   |   | Yes | Yes |   |   |   |   |
| M-02 | Lobby to lab corridor | Yes | Yes | Yes |   | Yes |   |   |   |   |   |   |   |   |
| M-03 | Staff entrance, east | Yes | Yes | Yes | Yes | Yes |   |   | Yes |   |   |   |   |   |
| M-04 | Screening lab | Yes | Yes | Yes |   |   |   |   |   |   |   |   |   |   |
| M-05 | Confirmation lab | Yes | Yes | Yes |   |   |   |   |   |   |   |   |   |   |
| M-06 | Extraction lab | Yes | Yes | Yes |   |   |   |   |   |   |   |   |   |   |
| M-07 | Reagent store | Yes | Yes | Yes |   |   |   |   |   |   |   |   |   |   |
| M-08 | Administration corridor | Yes |   |   | Yes |   |   |   | Yes |   |   |   |   |   |
| M-09 | Records room | Yes |   | Yes | Yes |   |   |   |   |   |   |   |   |   |
| M-10 | Server room | Yes |   |   |   |   |   |   |   |   |   |   |   |   |
| M-11 | North staff exit | Yes | Yes | Yes | Yes | Yes |   |   |   |   |   |   |   |   |
| M-12 | Quality office suite | Yes |   | Yes |   |   |   |   |   |   |   |   |   |   |
| M-13 | Break room to courtyard | Yes | Yes | Yes | Yes | Yes |   |   | Yes |   |   |   |   |   |
| M-14 | Receiving dock personnel door | Yes |   |   |   | Yes |   | Yes |   |   |   |   |   |   |
| M-15 | Accessioning | Yes |   |   |   | Yes |   |   |   |   |   |   |   |   |
| M-16 | Specimen storage | Yes |   |   |   | Yes |   |   |   |   |   |   |   |   |
| M-17 | Reference standards room |   |   |   |   |   | Yes |   |   |   |   |   |   |   |
| B-01 | Front entrance, lobby |   |   |   |   |   |   |   |   |   | Yes |   |   |   |
| B-02 | Staff entrance, west |   |   |   |   |   |   |   |   |   | Yes |   |   |   |
| B-03 | Receiving dock personnel door |   |   |   |   |   |   |   |   |   |   | Yes |   |   |
| B-05 | Accessioning (was compounding) |   |   |   |   |   |   |   |   |   |   |   | Yes |   |
| B-06 | Specimen vault (was narcotics room) |   |   |   |   |   |   |   |   |   |   |   |   | 2 people |
| NO DOORS and ALL DOORS 24X7 are built in and cannot be edited. Nobody holds ALL DOORS 24X7 after 1 September: it takes in every new door, the vault included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| By key, not card: B-08 (V. Rice, A. Gomez, Facilities Technician); B-09 and B-10 (issued by A. Gomez); B-13 (Facilities). B-12 opens from inside only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M-17 is taken out of the site-wide level because DEA-registered standards are kept there. S. Phillips to confirm the five holders. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cards to cancel**

| Cards and accounts to switch off |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Part 1: Main, five cards, now. Part 2: Keystep, 58 live MedArk users, now. Part 3: our own old cards, on handover. Nothing from Keystep is imported into Corvane. |   |   |   |   |   |   |   |
| System | Card no. | Holder | Level or group | State in export | Last used | Switch off by | Why / note |
| Part 1. Main: five live cards nobody should hold (Corvane) |   |   |   |   |   |   |   |
| Corvane | 4071 | EMP 1042, Accessioner | CUSTODY AREAS | Active | 2026-02-19 | 2026-08-24 | Second card of EMP 1042, who uses 4051 |
| Corvane | 4073 | EMP 1012, Accounts Manager | ALL DOORS 24X7 | Active | 2026-04-06 | 2026-08-24 | Not on the roster. Held every door at all hours. HR: was 6 April after the leaving date? |
| Corvane | 4076 | EMP 1029, Screening Analyst | LAB GENERAL | Active | 2026-06-09 | 2026-08-24 | Not on the roster. HR: was 9 June after the leaving date? |
| Corvane | 4078 | EMP 1043, Accessioner | CUSTODY AREAS | Active | 2026-03-19 | 2026-08-24 | Not on the roster. HR: was 19 March after the leaving date? |
| Corvane | 4099 | NON-EMP C-09, Project electrician | ESCORTED | Active | 2025-11-06 | 2026-08-24 | Not on the approved list of non-employees |
| Part 2. Annex: 63 MedArk users (Keystep). 58 live, 5 already suspended. None used since 23 June |   |   |   |   |   |   |   |
| Keystep | 20138 | MSI-134-05, Pharmacist | Narcotics | Active | 2026-05-22 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 20232 | MSI-199-57, Compounding Technician | Narcotics | Active | 2026-05-07 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 20275 | MSI-246-15, Nurse Liaison | Narcotics | Active | 2025-10-13 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 20159 | MSI-343-25, Compounding Technician | Narcotics | Active | 2026-05-01 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 20240 | MSI-450-36, Pharmacy Manager | Narcotics | Active | 2026-06-11 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 20209 | MSI-561-20, Intake Coordinator | Narcotics | Active | 2025-12-12 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 4112 | MSI-584-47, Intake Coordinator | Narcotics | Active | 2025-09-30 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 20295 | MSI-686-09, Pharmacist | Narcotics | Active | 2025-08-31 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 20371 | MSI-738-52, Billing Specialist | Narcotics | Active | 2026-06-14 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 20397 | MSI-845-11, Warehouse | Narcotics | Active | 2025-11-12 | 2026-08-24 | Group name suggests the old narcotics room, now the vault. |
| Keystep | 20357 | MSI-106-32, Delivery Driver | Pharmacy Core | Active | 2025-10-31 | 2026-08-24 |   |
| Keystep | 4030 | MSI-112-10, Pharmacy Technician | Pharmacy Core | Active | 2025-11-24 | 2026-08-24 | Number also exists in Corvane. |
| Keystep | 20313 | MSI-186-08, Intake Coordinator | Staff 24/7 | Active | 2025-10-13 | 2026-08-24 |   |
| Keystep | 20386 | MSI-188-40, Nurse Liaison | Pharmacy Core | Active | 2025-09-11 | 2026-08-24 |   |
| Keystep | 4040 | MSI-232-49, Pharmacist | Staff 24/7 | Active | 2026-06-19 | 2026-08-24 |   |
| Keystep | 20367 | MSI-241-03, Intake Coordinator | Office Hours | Active | 2026-04-15 | 2026-08-24 |   |
| Keystep | 20231 | MSI-302-27, Nurse Liaison | Staff 24/7 | Active | 2026-06-20 | 2026-08-24 |   |
| Keystep | 4139 | MSI-309-54, Pharmacy Manager | Office Hours | Active | 2025-08-29 | 2026-08-24 |   |
| Keystep | 20117 | MSI-323-37, Pharmacy Technician | Staff 24/7 | Active | 2025-09-26 | 2026-08-24 |   |
| Keystep | 20228 | MSI-347-16, Warehouse | Staff 24/7 | Active | 2025-08-05 | 2026-08-24 |   |
| Keystep | 20130 | MSI-375-01, Delivery Driver | Staff 24/7 | Active | 2026-03-27 | 2026-08-24 |   |
| Keystep | 20366 | MSI-378-29, Warehouse | Office Hours | Active | 2025-08-15 | 2026-08-24 |   |
| Keystep | 20167 | MSI-388-02, Warehouse | Staff 24/7 | Active | 2025-12-22 | 2026-08-24 |   |
| Keystep | 20199 | MSI-423-56, Warehouse | Staff 24/7 | Active | 2026-03-18 | 2026-08-24 |   |
| Keystep | 4128 | MSI-424-18, Nurse Liaison | Pharmacy Core | Active | 2026-06-05 | 2026-08-24 | Number also exists in Corvane. |
| Keystep | 4159 | MSI-424-48, Pharmacy Technician | Staff 24/7 | Active | 2026-02-12 | 2026-08-24 |   |
| Keystep | 20242 | MSI-428-22, Pharmacy Technician | Office Hours | Active | 2026-06-04 | 2026-08-24 |   |
| Keystep | 4032 | MSI-434-33, Nurse Liaison | Staff 24/7 | Active | 2026-02-21 | 2026-08-24 |   |
| Keystep | 20364 | MSI-443-38, Compounding Technician | Office Hours | Active | 2025-07-13 | 2026-08-24 |   |
| Keystep | 20415 | MSI-484-53, Delivery Driver | Staff 24/7 | Active | 2025-09-23 | 2026-08-24 |   |
| Keystep | 20374 | MSI-499-34, Pharmacy Technician | Pharmacy Core | Active | 2026-02-11 | 2026-08-24 |   |
| Keystep | 20296 | MSI-541-17, Nurse Liaison | Staff 24/7 | Active | 2025-08-31 | 2026-08-24 |   |
| Keystep | 20306 | MSI-569-46, Delivery Driver | Pharmacy Core | Active | 2026-02-19 | 2026-08-24 |   |
| Keystep | 4132 | MSI-573-12, Pharmacy Manager | Staff 24/7 | Active | 2026-01-18 | 2026-08-24 | Number also exists in Corvane. |
| Keystep | 20158 | MSI-609-43, Nurse Liaison | Office Hours | Active | 2026-06-23 | 2026-08-24 |   |
| Keystep | 20398 | MSI-610-51, Pharmacy Technician | Staff 24/7 | Active | 2025-10-07 | 2026-08-24 |   |
| Keystep | 20185 | MSI-657-45, Pharmacy Technician | Staff 24/7 | Active | 2025-09-23 | 2026-08-24 |   |
| Keystep | 20166 | MSI-659-07, Warehouse | Pharmacy Core | Active | 2025-12-27 | 2026-08-24 |   |
| Keystep | 20204 | MSI-672-00, Pharmacy Technician | Staff 24/7 | Active | 2026-05-21 | 2026-08-24 |   |
| Keystep | 20343 | MSI-704-04, Pharmacist | Pharmacy Core | Active | 2026-01-17 | 2026-08-24 |   |
| Keystep | 20217 | MSI-715-13, Pharmacy Technician | Staff 24/7 | Active | 2025-10-14 | 2026-08-24 |   |
| Keystep | 4012 | MSI-719-44, Delivery Driver | Office Hours | Active | 2025-12-02 | 2026-08-24 |   |
| Keystep | 20261 | MSI-740-21, Pharmacy Manager | Office Hours | Active | 2025-11-06 | 2026-08-24 |   |
| Keystep | 20288 | MSI-745-26, Pharmacy Manager | Staff 24/7 | Active | 2025-07-10 | 2026-08-24 |   |
| Keystep | 20412 | MSI-754-41, Compounding Technician | Staff 24/7 | Active | 2026-01-21 | 2026-08-24 |   |
| Keystep | 20197 | MSI-756-24, Compounding Technician | Staff 24/7 | Active | 2026-02-09 | 2026-08-24 |   |
| Keystep | 20258 | MSI-794-23, Billing Specialist | Office Hours | Active | 2026-06-16 | 2026-08-24 |   |
| Keystep | 20281 | MSI-803-50, Billing Specialist | Staff 24/7 | Active | 2025-08-12 | 2026-08-24 |   |
| Keystep | 20352 | MSI-805-39, Intake Coordinator | Office Hours | Active | 2025-07-08 | 2026-08-24 |   |
| Keystep | 20241 | MSI-828-19, Pharmacy Technician | Staff 24/7 | Active | 2026-04-29 | 2026-08-24 |   |

… (28 more rows in the original file)

**Sheet: Power and storage**

| Power and storage figures |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| White cells with blue figures are inputs. Everything else calculates. |   |   |   |   |   |   |
| A. Annex camera switch: power over the cable (PoE) |   |   |   |   |   |   |
| Device | Count | Class | Watts reserved each | Most drawn each, W | Reserved, W | Note |
| N3-D4 dome | 9 | 3 | 15.4 | 8.9 | 138.6 | Class 3 reserves 15.4 W, class 4 reserves 30 W at the switch (802.3at) |
| N3-B4 bullet | 3 | 4 | 30 | 17.5 | 90 |   |
| N3-M4 multi-lens | 1 | 4 | 30 | 24 | 30 |   |
| N-DS2 door station | 1 | 3 | 15.4 | 9 | 15.4 |   |
| Reserved in all | 14 |   |   |   | 274 |   |
| Most it can draw in all |   |   |   |   | 165.6 | Used for the battery figure in part D |
| Switch there today, NL-24P-190 |   |   |   |   | 190 | Too small: would refuse ports |
| New switch, NL-24P-370 |   |   |   |   | 370 | Enough |
| Left on the new switch |   |   |   |   | 96 | Room for about six more domes |
| Main camera switch, NL-48P-740 |   |   |   |   | no change | 22 ports in use before and after; MC-14 swaps one for one |
| B. Recorder disk space (HR-12, RAID 6) |   |   |   |   |   |   |
|   | Main today | Main, new days, same disks | Both buildings, finished |   | Unit | Note |
| Specimen views, data rate | 19.6 | 19.6 | 36.1 |   | Mbps | Today includes MC-14 at its measured 3.1 |
| All other views, data rate | 36.5 | 36.5 | 61.9 |   | Mbps |   |
| Days kept, specimen views | 60 | 120 | 120 |   | days | Longest live contract: DR-101 |
| Days kept, all other views | 60 | 30 | 30 |   | days | S. Phillips, item 4 |
| Disk needed | 36.3528 | 37.2276 | 66.8412 |   | TB | 1 Mbps for one day = 0.0108 TB |
| Drives fitted, 8 TB each | 8 | 8 | 12 |   | drives | Four more with V-10; all 12 bays full |
| Space after RAID 6 | 48 | 48 | 80 |   | TB | Two drives' worth goes to protection |
| Usable with 10 percent left free | 43.2 | 43.2 | 72 |   | TB |   |
| Fits? | Yes | Yes | Yes |   |   |   |
| Room left inside the 10 percent rule | 6.8472 | 5.9724 | 5.1588 |   | TB | About one more specimen dome. Beyond that: the 96 TB shelf (V-11, \$9,240) |
| If all rates ran 5 percent high |   |   | 70.1833 |   | TB | Still fits. Measure the Annex cameras for 7 days after 5 October and put the real rates in Cameras, column K |
| Recorder input, all cameras |   |   | 98 |   | Mbps | Recorder takes 400 |
| Why 60 days today is not enough: live contracts and the days they ask for |   |   |   |   |   |   |
| Contract | Days of video | Access records | Today: 60 days | Finished: 120 days | Type | Note |
| DR-101 Arkansas community supervision program | 120 | 2 years | short | meets | State prime | Sets the figure |
| DR-104 Dept. of Veterans Affairs, Network Contracting Office 16 (36C25624D0071) | 90 | 2 years | short | meets | Federal prime |   |
| DR-108 Craighead-area school districts pool | 30 | 1 year | meets | meets | Local prime |   |
| DR-109 Delta Opioid Surveillance Project, via state university | 0 | - | meets | meets | Federal grant subaward |   |
| DR-112 Tri-State Poultry Processors | 60 | 1 year | meets | meets | Commercial |   |
| DR-113 St. Francis Basin Trucking Pool | 90 | 2 years | short | meets | Commercial |   |
| DR-115 Regional hospital reference work | 90 | 1 year | short | meets | Commercial |   |
| DR-088 Correctional health vendor | 180 | 3 years | - | - | Commercial | Ended 31 January 2025; not counted |
| DR-118 Family court panel, 2nd district | 90 | 2 years | short | meets | Local prime |   |
| DR-120 Rice mill employers' group | 30 | 1 year | meets | meets | Commercial |   |
| DR-121 Coroners' reference panel (6 counties) | 90 | 2 years | short | meets | Local prime |   |
| Keep access records at least | 2 years |   |   |   |   | Longest live contract. Corvane history is kept through the upgrade; no automatic deletion under 2 years |
| C. Lock power supply LPS-10 (24 V, 10 A, 12 Ah battery) |   |   |   |   |   |   |
|   | Count today | Count finished | Amps each | Today, A | Finished, A | Note |
| Magnetic locks | 4 | 2 | 0.3375 | 1.35 | 0.675 | Worked back from the 3.1 A on the data sheet with every lock energized, less seven strikes |
| Strikes in use | 7 | 4 | 0.25 | 1.75 | 1 | B-02, B-03, B-05, B-06. B-08, B-09, B-10 idle |
| Every lock energized at once |   |   |   | 3.1 | 1.675 | Supply is good for 10 A |
| Steady load, nobody using a door |   |   |   | 1.6 | 0.675 | Today the fail-safe vault strike draws all the time; finished, only the two B-01 magnets do |
| Hours on battery, at 70 percent of 12 Ah |   |   |   | 5.25 | 12.4444 | Estimate. Battery date not recorded; test on 1 October |
| Output jumpers |   |   |   |   |   | Output 1 (B-01): FAI. Outputs 4 and 8: empty. All others: HOLD. Remove the wire link across the FAI terminals |
| D. Annex battery backup (1500 VA UPS, batteries 2/2025) and other batteries |   |   |   |   |   |   |
|   |   |   |   |   | Figure | Note |
| Cameras and door station, most they draw |   |   |   |   | 165.6 | From part A |
| Switch itself, boards and panel network parts |   |   |   |   | 60 | Allowance; not on the sheets |
| Load, W |   |   |   |   | 225.6 | Well under a 1500 VA unit. Run time depends on the model, which is not recorded: time it on 1 October |
| Annex alarm panel B32 |   |   |   |   | 24 hours | Own battery, data sheet |
| Fire panel FW-50 |   |   |   |   | 24 V 12 Ah | Dated 6/2024, load test passed 14 July |
| Freezers |   |   |   |   | none known | No Annex generator appears in the folder. The panel will call; someone must still move or cool the specimens. J. Stewart to write the plan |

**Sheet: Cost**

| Cost, line by line |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prices come from the Price list sheet. Change a quantity and the total follows. The Count column re-counts quantities from the other sheets where that is possible. |   |   |   |   |   |   |   |   |
| Code | Item | For | Qty | Material \$ each | Hours each | Cost \$ | Can be here by | Count |
| Doors and cards |   |   |   |   |   |   |   |   |
| A-01 | Upgrade Corvane 7.2 to any current 7.x release (licence covered by your support agreement) | Corvane server, Main. 7.2 to 7.6, then 7.6 to 7.9 LTS | 1 | 0 | 12 | 1260 | 2026-09-02 | - |
| A-04 | Load Corvane firmware on an existing MR-52-O board, configure and commission | MR-1, MR-3, MR-5 (the three -O boards) | 3 | 0 | 3 | 945 | nothing to order | - |
| A-08 | CR-60 encrypted reader on existing or short new cable | M-15, M-16, M-17, and B-06 inside (exit) | 4 | 325 | 2.5 | 2350 | 2026-09-16 | 4 |
| A-09 | Move an existing door to another controller in the same room | M-15, M-16, M-17 from CV4L-1 to CV8-2 ports 6, 7, 8 | 3 | 0 | 2 | 630 | nothing to order | 3 |
| A-10 | Dual-technology cards (125 kHz + encrypted smart), pack of 25 | 50 cards, numbers 5001-5050, facility code 112. 42 people, 8 spare | 2 | 230 | 0 | 460 | 2026-09-16 | - |
| A-11 | Reader configuration kit: your own site key, OSDP enabled, all smart readers | KR-40 at B-01, B-02, B-03, B-05, B-06, and the four CR-60 | 1 | 140 | 4 | 560 | 2026-09-09 | - |
| D-01 | Door release push-button with timer, at door | B-01 | 1 | 88 | 2 | 298 | 2026-09-02 | 1 |
| D-02 | Wire fire alarm relay to lock power supply; joint test with fire alarm contractor | Fire panel relay R2 to LPS-10 FAI terminals | 1 | 240 | 4 | 660 | 2026-09-02 | - |
| D-03 | Change strike action, reset and test door | B-06, to fail-secure | 1 | 0 | 1 | 105 | nothing to order | 1 |
| D-04 | Remove magnetic lock and reader, patch frame | B-04 and B-12 | 2 | 0 | 2 | 420 | nothing to order | 2 |
| D-05 | Rekey lock cylinder | B-01 (night deadbolt), B-02, B-03, B-05, B-06, B-08, B-09, B-10, B-12, B-13 | 10 | 38 | 0.5 | 905 | 2026-09-02 | 10 |
| D-06 | Local sounder at door | B-06, inside | 1 | 65 | 1 | 170 | 2026-09-02 | 1 |
|   |   | Doors and cards, subtotal |   |   |   | 8763 |   |   |
| Cameras and video |   |   |   |   |   |   |   |   |
| V-01 | Norrland N3-D4 dome on existing cable | AC-02, 05, 06, 07, 08, 09, 10, 12, 13 | 9 | 565 | 2 | 6975 | 2026-09-23 | 9 |
| V-02 | Norrland N3-B4 bullet on existing cable | AC-01, 03, 04 | 3 | 645 | 2 | 2565 | 2026-09-23 | 3 |
| V-03 | Norrland N3-M4 multi-lens on existing cable | AC-11 | 1 | 1480 | 3 | 1795 | 2026-09-23 | 1 |
| V-04 | New camera cable run | AC-12, AC-13 | 2 | 185 | 3 | 1000 | 2026-09-02 | - |
| V-05 | Install a camera you already own on existing cable | MC-14, using the N3-D4 on our shelf | 1 | 0 | 2 | 210 | nothing to order | 1 |
| V-06 | Halden device licence | 13 Annex cameras and 1 door station = 36 devices in all; 25 licences owned | 11 | 175 | 0 | 1925 | 2026-09-02 | 11 |
| V-07 | Upgrade Halden 2023 R3 to 2024 R2 (covered by your support agreement) | Halden server, Main | 1 | 0 | 8 | 840 | 2026-09-02 | - |
| V-09 | Corvane/Halden plug-in, licence and setup | Links door records to clips | 1 | 1950 | 8 | 2790 | 2026-09-02 | - |
| V-10 | Recorder disk kit: four 8 TB drives in the four empty bays, array expanded in place | HR-12 recorder, Main | 1 | 2900 | 4 | 3320 | 2026-09-09 | - |
| V-12 | Norrland N-DS2 video door station | B-01 outside, replaces the LN-VTO2 | 1 | 1390 | 4 | 1810 | 2026-09-16 | 1 |
| N-01 | NL-24P-370 network switch, 24 ports, 370 W PoE | Annex IT closet, replaces the NL-24P-190 | 1 | 1480 | 3 | 1795 | 2026-09-09 | - |
|   |   | Cameras and video, subtotal |   |   |   | 25025 |   |   |
| Alarm |   |   |   |   |   |   |   |   |
| I-01 | Brightline B32 panel with keypad | Annex IT closet; keypad in the corridor by B-02 | 1 | 1240 | 14 | 2710 | 2026-09-09 | - |
| I-02 | Dual-path (internet and cellular) communicator for B32 | Annex B32 | 1 | 410 | 2 | 620 | 2026-09-09 | - |
| I-03 | B-EX8 eight-point expander | Annex B32; 17 points need 8 + 8 + 8 | 2 | 145 | 2 | 710 | 2026-09-09 | - |
| I-05 | Reconnect an existing alarm device, change end-of-line resistor, test | Annex zones 1 to 12; 2.2 k resistor changed to 1 k | 12 | 4 | 0.5 | 678 | nothing to order | 12 |
| I-06 | Corvane driver for Brightline panels, licence and setup | Both panels, B128 and B32 | 1 | 1250 | 8 | 2090 | 2026-09-02 | - |
| I-07 | Firmware update, B128 | Main B128, firmware 2.9 to 3.1 or later | 1 | 0 | 2 | 210 | nothing to order | - |
| I-08 | Freezer alarm contact wired to panel | ULT-01 to ULT-05 | 5 | 40 | 1.5 | 987.5 | 2026-09-02 | 5 |
|   |   | Alarm, subtotal |   |   |   | 8005.5 |   |   |
| General |   |   |   |   |   |   |   |   |
| G-02 | Project management, commissioning, training and record documents | Two lots, as in his Option 1: two buildings, and a record set the assessors will read | 2 | 0 | 24 | 5040 | nothing to order | - |
|   |   | General, subtotal |   |   |   | 5040 |   |   |
|   |   | TOTAL TO ORDER |   |   |   | 46833.5 |   |   |
|   |   | Crew hours in the total |   |   | 211.5 |   |   |   |
| Against the Board's limit |   |   |   |   |   |   |   |   |
|   |   | Voted, 21 July 2026 |   |   |   | 55000 |   |   |
|   |   | Kept back; released only by the President |   |   |   | -5000 |   |   |
|   |   | May be planned against |   |   |   | 50000 |   |   |
|   |   | This order |   |   |   | -46833.5 |   |   |
|   |   | Left unspent |   |   |   | 3166.5 |   |   |
|   |   | Payable with the order, 40 percent |   |   |   | 18733.4 |   |   |
|   |   | Balance on completion |   |   |   | 28100.1 |   |   |
| Yearly charges, reported separately as the Board asked |   |   |   |   |   |   |   |   |
|   |   | From this price list | None. The \$3,180 connector and the \$1,900 Keystep account are not bought. |   |   |   |   |   |
|   |   | Annex alarm monitoring at Midsouth, with the cellular plan | Not in the folder. J. Abebe to get a quote by 2 September. The old S32 phone line and 3G account are cancelled against it. |   |   |   |   |   |
|   |   | Halden support | Already held, to 30 June 2027. Covers this upgrade. |   |   |   |   |   |
|   |   | Corvane support | Already held. Covers this upgrade. End date not in the folder; V. Rice to confirm. |   |   |   |   |   |
| Not priced by the installer; meant to come out of the money left unspent |   |   |   |   |   |   |   |   |
|   |   | Crowley Fire &amp; Alarm, second release test | D-02 covers our side of one joint test. Ask Mr. Novak for his charge for both visits. |   |   |   |   |   |
|   |   | Fibre modules and patch leads, security network | V. Rice to check stock. |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Price list**

| Installer's price list, SF-2608-31, 12 August 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied line by line. Labor \$105 an hour. Prices include sales tax. Weeks run from 26 August. |   |   |   |   |   |   |   |
| Code | Item | Unit | Material \$ | Hours | Price \$ | Weeks | Can be here by |
| A-01 | Upgrade Corvane 7.2 to any current 7.x release (licence covered by your support agreement) | lot | 0 | 12 | 1260 | 1 | 2026-09-02 |
| A-02 | Upgrade Corvane 7.2 to 8.1, licence conversion included | lot | 6900 | 20 | 9000 | 2 | 2026-09-09 |
| A-03 | Corvane door licence | door | 125 | 0 | 125 | 1 | 2026-09-02 |
| A-04 | Load Corvane firmware on an existing MR-52-O board, configure and commission | board | 0 | 3 | 315 | - | nothing to order |
| A-05 | CV-4 four-door controller, installed and commissioned | each | 2480 | 10 | 3530 | 9 | 2026-10-28 |
| A-06 | CV-8 eight-door controller, installed and commissioned | each | 3960 | 14 | 5430 | 9 | 2026-10-28 |
| A-07 | MR-52-O board, new | each | 1190 | 5 | 1715 | 14 | 2026-12-02 |
| A-08 | CR-60 encrypted reader on existing or short new cable | each | 325 | 2.5 | 587.5 | 3 | 2026-09-16 |
| A-09 | Move an existing door to another controller in the same room | door | 0 | 2 | 210 | - | nothing to order |
| A-10 | Dual-technology cards (125 kHz + encrypted smart), pack of 25 | pack | 230 | 0 | 230 | 3 | 2026-09-16 |
| A-11 | Reader configuration kit: your own site key, OSDP enabled, all smart readers | lot | 140 | 4 | 560 | 2 | 2026-09-09 |
| A-12 | Keystep-to-Corvane cloud connector (plus \$3,180 a year subscription) | lot | 1800 | 10 | 2850 | 2 | 2026-09-09 |
| D-01 | Door release push-button with timer, at door | each | 88 | 2 | 298 | 1 | 2026-09-02 |
| D-02 | Wire fire alarm relay to lock power supply; joint test with fire alarm contractor | lot | 240 | 4 | 660 | 1 | 2026-09-02 |
| D-03 | Change strike action, reset and test door | door | 0 | 1 | 105 | - | nothing to order |
| D-04 | Remove magnetic lock and reader, patch frame | door | 0 | 2 | 210 | - | nothing to order |
| D-05 | Rekey lock cylinder | each | 38 | 0.5 | 90.5 | 1 | 2026-09-02 |
| D-06 | Local sounder at door | each | 65 | 1 | 170 | 1 | 2026-09-02 |
| V-01 | Norrland N3-D4 dome on existing cable | each | 565 | 2 | 775 | 4 | 2026-09-23 |
| V-02 | Norrland N3-B4 bullet on existing cable | each | 645 | 2 | 855 | 4 | 2026-09-23 |
| V-03 | Norrland N3-M4 multi-lens on existing cable | each | 1480 | 3 | 1795 | 4 | 2026-09-23 |
| V-04 | New camera cable run | each | 185 | 3 | 500 | 1 | 2026-09-02 |
| V-05 | Install a camera you already own on existing cable | each | 0 | 2 | 210 | - | nothing to order |
| V-06 | Halden device licence | each | 175 | 0 | 175 | 1 | 2026-09-02 |
| V-07 | Upgrade Halden 2023 R3 to 2024 R2 (covered by your support agreement) | lot | 0 | 8 | 840 | 1 | 2026-09-02 |
| V-08 | Upgrade Halden 2023 R3 to 2025 R2 | lot | 2400 | 12 | 3660 | 1 | 2026-09-02 |
| V-09 | Corvane/Halden plug-in, licence and setup | lot | 1950 | 8 | 2790 | 1 | 2026-09-02 |
| V-10 | Recorder disk kit: four 8 TB drives in the four empty bays, array expanded in place | lot | 2900 | 4 | 3320 | 2 | 2026-09-09 |
| V-11 | External 12-bay storage shelf, 96 TB raw | each | 8400 | 8 | 9240 | 5 | 2026-09-30 |
| V-12 | Norrland N-DS2 video door station | each | 1390 | 4 | 1810 | 3 | 2026-09-16 |
| V-13 | Licence plate camera and reader software | lot | 3650 | 12 | 4910 | 5 | 2026-09-30 |
| N-01 | NL-24P-370 network switch, 24 ports, 370 W PoE | each | 1480 | 3 | 1795 | 2 | 2026-09-09 |
| I-01 | Brightline B32 panel with keypad | each | 1240 | 14 | 2710 | 2 | 2026-09-09 |
| I-02 | Dual-path (internet and cellular) communicator for B32 | each | 410 | 2 | 620 | 2 | 2026-09-09 |
| I-03 | B-EX8 eight-point expander | each | 145 | 2 | 355 | 2 | 2026-09-09 |
| I-04 | B-IPX network expander, extends a B128 to another building | each | 690 | 6 | 1320 | 2 | 2026-09-09 |
| I-05 | Reconnect an existing alarm device, change end-of-line resistor, test | device | 4 | 0.5 | 56.5 | - | nothing to order |
| I-06 | Corvane driver for Brightline panels, licence and setup | lot | 1250 | 8 | 2090 | 1 | 2026-09-02 |
| I-07 | Firmware update, B128 | lot | 0 | 2 | 210 | - | nothing to order |
| I-08 | Freezer alarm contact wired to panel | freezer | 40 | 1.5 | 197.5 | 1 | 2026-09-02 |
| G-01 | Visitor check-in kiosk for lobby | each | 2800 | 10 | 3850 | 4 | 2026-09-23 |
| G-02 | Project management, commissioning, training and record documents | lot | 0 | 24 | 2520 | - | nothing to order |

… (4 more sheets in the original file: Options and later, Work order, Tests, Equipment out)

## Annex and Main recommendation to the Board.docx

[Open the file](output/Annex%20and%20Main%20recommendation%20to%20the%20Board.docx) · Word document, 390 KB

Recommendation to the Board, for decision on Tuesday, August 25, 2026  
To: Denise Black. From: Adaeze Gomez, Security and Facilities Specialist. August 21, 2026

#### The recommendation

**Run the Annex from the door and camera systems we already own in Main, brought up to date but not to the newest release. Give the Annex its own alarm panel. Replace every Annex camera.**

The order comes to **\$46,833.50**, inside the \$50,000 that may be planned against. It adds no yearly charge from the installer. One yearly cost is still to be quoted: Midsouth's monitoring of the Annex alarm.

The work can be finished and tested by **Friday, October 2**, before the first specimens on October 5 and the assessors on October 19. I have used Christopher's prices but neither of his packages. The first costs \$74,802, and its door controllers would arrive on October 28. The second leaves us with two separate door records.

The Board is asked to:

1.  Approve the order of \$46,833.50 to St. Francis Systems, to be placed Wednesday, August 26, with 40 percent (\$18,733.40) paid then.

2.  Leave the \$5,000 reserve untouched, and keep the other \$3,166.50 for the small charges listed under "Cost" that nobody has priced yet.

3.  Agree that the items under "What waits" are not done this year.

#### Four things that should not wait for Tuesday

1.  **Our VA contract is at risk from cameras we already have.** Fourteen devices were made by Dahua or Hikvision and sold under other names: 11 Annex cameras, the Annex recorder, the Annex door station, and one camera in Main (MC-14, receiving dock, in use since March 2024). Vernon and Janet looked at the rule on grant purchases. The VA contract carries a wider one, FAR 52.204-25: an agency may not renew a contract with a company that **uses** this equipment, whether or not the VA work touches it. The renewal letter is due in mid-October. The clause also asks a contractor that finds such equipment in use to tell the contracting officer within one business day. Janet should call counsel today. Whether we must report, and what we say, is for counsel to decide; I am not a lawyer. If counsel wants the Annex devices unplugged sooner, we can do it, because nothing is stored there yet.

2.  **Main keeps specimen video for 60 days. Six live contracts ask for more:** five for 90 days and one (DR-101) for 120. Vernon can change this on Monday without buying anything: 120 days for specimen views, 30 for the rest. Video already erased cannot be recovered.

3.  **The Annex is not secure today.** Fifty-eight MedArk cards are still live there, and its alarm last reached the central station on June 30. Janet holds the login and can suspend the cards on Monday. In Main, five cards should go off the same day; one belongs to a former employee and opens every door.

4.  **Two Annex doors can stay locked in a fire.** At Mr. Novak's test in July, the lobby-to-corridor door (B-04) and the rear exit (B-12) did not release with the network cable out. I will give him notice today and have both magnets switched off on Tuesday. The rear exit still latches and opens on its push bar.

#### What stays, what goes, what is new

|                       | **Stays**                                                                                         | **Goes**                                                                                        | **New**                                                                                                                                    |
|-----------------------|---------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| **Doors**             | Corvane, the door system in Main. All three Main controllers. Three of the five Annex door boards | Keystep. The two Annex boards that only work with Keystep. Magnets and readers at B-04 and B-12 | Corvane 7.9, with security fixes until December 2029. Fire release by wire. Push-button at the front door                                  |
| **Cards and readers** | Annex readers on five doors, reset to our own key. Present readers on 14 Main doors               | Every MedArk card. Our 42 old cards, as new ones are handed out                                 | One card for each of 42 people, good in both buildings. Encrypted readers on Main's three specimen doors. A second reader inside the vault |
| **Cameras**           | Halden, the video system. 21 Main cameras                                                         | The 14 devices above                                                                            | 13 Annex cameras, including Silvia's two new views. Door station. Larger camera switch. Halden 2024 R2                                     |
| **Video storage**     | The recorder in Main                                                                              |                                                                                                 | Four more disks. Specimen views kept 120 days, all others 30                                                                               |
| **Alarm**             | Main's panel. The Annex fire panel                                                                | The Annex's old Sentry panel                                                                    | A panel for the Annex alone, with 12 sensors moved across and the five freezers wired in                                                   |

#### How it connects

Two spare fiber strands between the buildings become a closed network for security only. Over it, the Annex doors, cameras and alarm panel report to the servers in Main, so there is one door log and one screen. A door record at any specimen door opens its video clip directly.

Three things never depend on that network:

- **The fire release** is a wire inside the Annex.

- **Each building's alarm** has its own panel and reports to Midsouth by internet and by cellular. This is what the insurer asks for.

- **The Annex doors** keep their card list in memory, so cards and the two-person rule still work if the link is down.

The next page shows the whole arrangement. The vault, Accessioning, staff, dock and front doors are on card. The rear exit opens only from inside. The lobby-to-corridor door has no lock. The IT closet, administration suite and training room go to keys for now.

The workbook that goes with this report lists every door, camera, card, port, test and price for Christopher's crew.

#### How the systems connect when the work is done

(picture: Diagram: Main door, video and alarm systems linked to the Annex door boards, cameras and alarm panel over a closed fiber network; fire panel wired directly to the lock power supply; each alarm panel reports separately to Midsouth Central Station.)

#### Why this way and not the others

|                                | **Recommended** | **Option 1, One platform**                                      | **Option 2, Bridge**                            |
|--------------------------------|-----------------|-----------------------------------------------------------------|-------------------------------------------------|
| **Price as offered**           | \$46,833.50     | \$74,802.00                                                     | \$22,638.00                                     |
| **Price with the gaps filled** | same            | \$85,239.50, without kiosk and plate camera                     | \$40,780.50                                     |
| **Yearly, installer's list**   | None            | None                                                            | \$5,080                                         |
| **Annex on the Main card**     | September 23    | After October 28                                                | September, but the Annex keeps its own door log |
| **Federal camera rule met**    | Yes             | No. Keeps all 14 devices                                        | No. Keeps all 14 devices                        |
| **Insurer's condition met**    | Yes             | No. Extends Main's panel, so a fault in Main silences the Annex | No. Same fault                                  |
| **Main's cameras all kept**    | Yes             | No. Nine go dark                                                | Yes                                             |
| **Specimen doors encrypted**   | Yes             | Yes                                                             | No                                              |

"Gaps filled" adds lawful cameras, a separate Annex alarm panel, freezer wiring and wired fire release.

**The calendar decides the doors.** New controllers take nine weeks and new boards fourteen. Keystep ends on September 30, and the old boards refuse every card 72 hours later. Three boards already on the Annex wall can be moved to Corvane. They give six reader positions, exactly enough for the front, staff and dock doors, Accessioning, and the vault with a reader on each side.

**The newest release would cost us equipment that works.** Corvane 8 drops one of our Main controllers, and Halden 2025 drops nine Main cameras. Corvane 7.9 and Halden 2024 R2 drop nothing, are covered by our support agreements, and work together.

I am also declining two of Christopher's suggestions:

- **Fire release through Corvane.** It would depend on the server and the link, which is how two doors failed in July. Instead, one wire from the fire panel makes the lock power supply cut the front door's magnets itself.

- **Vault readers on the old copper cable.** We do not need the stopgap, because the Annex boards can do the job. The cable also has too few wires for two readers, a lock and a door contact. The three open ports he would use are needed for Main's specimen doors.

#### What each of you asked for

| **Who**    | **Asked for**                                             | **Answer**                                                                                                                           |
|------------|-----------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Silvia** | Every way in, Accessioning and the vault on the Main card | **Yes, by September 23.** B-12, B-13 and the dock's overhead door do not open by card; each reports if it opens.                     |
| **Silvia** | Two people to enter the vault; a record in and out        | **Yes.** Two different cards within 15 seconds. A reader inside records who leaves.                                                  |
| **Silvia** | Vault locked on the inside until people card out          | **No.** Nobody may be held in by a lock. If the door opens without a card out, a sounder goes, the cameras come up and it is logged. |
| **Silvia** | Encrypted cards and wiring at specimen doors              | **Yes,** before October 19: M-15, M-16, M-17, B-05 and B-06, and the other three Annex card doors as well.                           |
| **Silvia** | 120-day video, clips linked to records, two new views     | **Yes.** By October 19 Main will hold about 116 days; the Annex starts September 24.                                                 |
| **Silvia** | The vault must not stand open in a fire                   | **Yes.** It stays locked from the corridor and always opens from inside.                                                             |
| **Julia**  | A call if a freezer warms at night                        | **Yes.** Wired as they arrive, the week of September 14. The call must reach two people, since the vault takes two.                  |
| **Vernon** | Keep the Annex cameras                                    | **No:** the VA contract. His fiber network is used as proposed.                                                                      |
| **Arthur** | Newest version; same readers everywhere                   | **Not now.** See "What waits."                                                                                                       |
| **Arthur** | Lobby kiosk; licence plate camera                         | **Not now.** Neither is needed for the assessors, the insurer or a contract.                                                         |

#### The vault, and what happens in a fire

Six people may enter, always in pairs. Corvane's built-in "all doors" level adds every new door to itself, so twelve present cards, including the cleaning crew lead's, would have opened the vault the day it joined. Nobody will hold that level after September 1. Arthur, Denise, Vernon and I are not on the vault list. The workbook also says which Main doors each card opens. Those lists are my proposal, because Corvane's export names each level but not its doors. I will check them against Corvane before they are loaded.

In a fire alarm, only the front door (B-01) needs to be released, because it is held by magnets and has no latch. Every other Annex door opens from inside by hand, with no power. Mr. Novak advised putting all the card doors on the release, the vault included. I recommend against that: it would unlock the specimens and add nothing to anyone's way out. The vault lock must also be set to stay locked without power, or its door loses its fire rating. I will ask him to confirm his agreement in writing at the first test.

#### Cost

|                                                                  | **Amount**      |
|------------------------------------------------------------------|-----------------|
| **Doors, readers and cards**                                     | \$8,763.00      |
| **Cameras, door station, storage and video software**            | \$25,025.00     |
| **Annex alarm panel, sensors and freezers**                      | \$8,005.50      |
| **Project management, testing, training and records (two lots)** | \$5,040.00      |
| **Order to St. Francis Systems, tax included**                   | **\$46,833.50** |
| **Left of the \$50,000**                                         | \$3,166.50      |

**Not yet priced:** Mr. Novak's charge for two fire-release tests, fiber parts for Vernon, Midsouth's set-up fee, and extra door contacts if the Annex doors need them. I would pay these from the \$3,166.50. Counsel's fee is separate.

**Yearly:** nothing from the installer's list. Midsouth's monitoring of the Annex alarm, with its cellular line, must be quoted. The old alarm's phone line and the Keystep account end.

##### What waits for a later year

| **In the order I would buy it**                                                 | **Today's price** | **Why it can wait**                                                                                               |
|---------------------------------------------------------------------------------|-------------------|-------------------------------------------------------------------------------------------------------------------|
| **IT closet, administration suite and training room in the Annex back on card** | \$3,655           | They go to keys in September. The IT closet also has a camera and a motion alarm. The controller takes nine weeks |
| **Encrypted readers on the other 14 Main doors**                                | \$11,755          | The new card works on the present readers. Silvia agrees these can wait                                           |
| **Newest Corvane and Halden**                                                   | \$19,635          | Corvane 7.9 is supported until December 2029. The price includes nine replacement cameras                         |
| **Licence plate camera**                                                        | \$4,910           | The lots keep their cameras. This is the first choice if theft returns                                            |
| **Visitor kiosk**                                                               | \$3,850           | Appearance, not protection                                                                                        |

#### Order of work

| **Dates**     | **Work**                                                                                                                                    | **Why then**                                               |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| **Aug 21-25** | Counsel. Old cards off. Video to 120 days. Two magnets off                                                                                  | Costs nothing                                              |
| **Aug 26-27** | Order placed. MC-14 replaced with the spare on our shelf                                                                                    | First covered camera out                                   |
| **Sep 1-4**   | "All doors" level retired. Corvane and Halden updated. Fire release wired. B-04 and B-12 cleared. Locks rekeyed. **First fire test, Sep 4** | Fire release must be safe before any door board is touched |
| **Sep 8-11**  | Annex alarm panel live. New switch. Disks added                                                                                             | Before the freezers come                                   |
| **Sep 14-22** | Freezers wired as they arrive. New cards handed out                                                                                         | Cards due Sep 16                                           |
| **Sep 21-23** | Annex doors move to Corvane, one board a day. **Second fire test, Sep 24**                                                                  | A week before Keystep ends                                 |
| **Sep 24-29** | Annex cameras, specimen views first. Main's three specimen doors                                                                            | Cameras due Sep 23                                         |
| **Sep 30**    | Last covered device off. Keystep ends                                                                                                       | Before the VA letter                                       |
| **Oct 1-2**   | Full test, then **go or no-go**                                                                                                             | Specimens wait if it fails                                 |
| **Oct 5-16**  | First specimens. Training, corrections, folder for the assessors                                                                            | Assessors on site Oct 19-20                                |

The tight spot is the cameras: they are due September 23, with a week to fit them. If they are late, we move three Main cameras into the Annex specimen rooms for a few days at \$210 each way. We do not connect the old ones.

#### What each of us needs to do

| **Who**    | **What**                                                                                                                                              | **By**               |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| **Denise** | Sign the order and the 40 percent payment                                                                                                             | Aug 26               |
|            | Chair the go or no-go with Silvia and me                                                                                                              | Oct 2                |
| **Janet**  | Call counsel about FAR 52.204-25, and about what our statements in SAM, the federal contractor register, say now                                      | Aug 21               |
|            | Suspend the MedArk cards with me. Ask HR when the three former employees left                                                                         | Aug 24               |
|            | Open the Annex alarm account at Midsouth and get the yearly price. Send the insurer proof when it reports                                             | Sep 2, Sep 11        |
|            | Save our own Keystep records since June 26, then let the account end                                                                                  | Sep 30               |
| **Arthur** | Do not sign a new SAM statement until counsel agrees and the last device is out                                                                       | Before the VA letter |
| **Vernon** | Switch off five Main cards. Change video days after checking nothing is on legal hold                                                                 | Aug 24               |
|            | Set up the security network. Confirm the Annex has its own internet line. Identify two unknown devices on the Annex network                           | Sep 4                |
| **Silvia** | Accept the vault exit arrangement in writing. Confirm who may open the reference standards room (I propose five)                                      | Aug 31               |
| **Julia**  | Hand me the cards from the drawer. Give Midsouth a freezer call list drawn from the vault six. Write down where specimens go if the Annex loses power | Aug 24, Sep 9, Oct 2 |
| **Adaeze** | Give Mr. Novak two working days' notice of each change. Run the job with Christopher. Sign the tests                                                  | Aug 21 on            |

#### What I have assumed, and what could still go wrong

- **Parts arrive in the weeks Christopher quotes.** If Annex cards or readers slip past September 28, people would need to be let in by key after October 3. Specimens would wait.

- **Annex video needs the fiber link.** If it is cut, the doors and alarm carry on but the Annex is not recorded until it is mended. I accept that this year.

- **The survey shows no standby generator for the Annex freezers.** The alarm will call someone. It will not keep them cold.
