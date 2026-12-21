# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_project\_notes.docx

[Open the file](inputs/01_project_notes.docx) · Word document, 37 KB

#### Network refresh: what we have and what we're after

Nicholas Vasquez, IT and facilities. Working notes, last touched 12 October 2026.

##### Why now

Most of the switches date from 2014 and the access points from 2015. The handhelds drop their sessions in and around the freezers every shift. The compressor gallery has eaten two switches in three years. The insurance renews on 1 January and they've started asking about old network gear.

##### Wish list

- 10-gig links between the closets.

- Wi-Fi 7.

- One dashboard for everything, if we can get it.

- Handhelds that stay connected from the truck doors to the back of Freezer 1.

- No more power injectors on the PTZ cameras.

- Anything we buy should still be getting security updates five years from now (end of 2031).

- Room to grow. With everything on it running flat out, each closet should still have at least 20% of its ports and 20% of its PoE budget free. In the MDF I count the two switches together.

##### Going in with this project

Six more cameras, Ostrel D40, already bought. They take PoE. The drops are pulled.

| Closet | Cameras        | Watching                                  |
|--------|----------------|-------------------------------------------|
| IDF-A  | CAM-A7, A8, A9 | Truck court, driver entry, Dock 1 staging |
| IDF-B  | CAM-B4         | Freezer 1 aisle 10                        |
| IDF-C  | CAM-C5, C6     | Dock 2 stair, Freezer 2 aisle 3           |

The vendor says to allow 12 Mbps for each D40. The recorder (VMS01) is in the MDF.

Fifteen new access points in the positions on the September survey. All eleven old ones come down.

##### Not changing

- Firewall, servers, phones and internet service.

- The 36 TK-70 handhelds. They're good until 2029.

- The refrigeration controllers, the truck scale indicator and the ammonia alarm panel.

- The UPS units, all new in 2025. I checked them and the circuits; they have room for a full load of PoE in every closet.

- The closets stay where they are.

##### Dates

- Judith signs on Friday 30 October. Purchase orders go out Monday 2 November.

- Freezer shutdown: Thanksgiving weekend. Earl has the details.

- Insurance renewal: 1 January 2027.

##### Port list

The spreadsheet has a tab for each closet, a row for each port. I pulled link and last-seen from the switches on 9 October and the PoE draw on 12 August. If a port hasn't seen anything in over a year, treat it as dead. The "old" access points are in there as well.

## 02\_port\_and\_device\_list.xlsx

[Open the file](inputs/02_port_and_device_list.xlsx) · Excel workbook, 21 KB

**Sheet: MDF**

| MDF - office server closet, Building 1 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Switch | Port | Jack | Device | Location | Link now | PoE class | Draw W (12 Aug 2026) | VLAN | Run m | Last seen | Notes |
| MDF-SW1 | 1 | M-01 | Phone x201 | Front desk | 1000/full | 2 | 3.1 | 20 Voice | 38 | 2026-10-08 | PC daisy-chained |
| MDF-SW1 | 2 | M-02 | Phone x202 | Sales 1 | 1000/full | 2 | 4 | 20 Voice | 24 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 3 | M-03 | Phone x203 | Sales 2 | 1000/full | 2 | 3.5 | 20 Voice | 38 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 4 | M-04 | Phone x204 | Sales 3 | 1000/full | 2 | 3 | 20 Voice | 58 | 2026-10-08 | PC daisy-chained |
| MDF-SW1 | 5 | M-05 | Phone x205 | Accounting 1 | 1000/full | 2 | 3.2 | 20 Voice | 31 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 6 | M-06 | Phone x206 | Accounting 2 | 1000/full | 2 | 3.7 | 20 Voice | 60 | 2026-10-08 | PC daisy-chained |
| MDF-SW1 | 7 | M-07 | Phone x207 | GM office | 1000/full | 2 | 3.8 | 20 Voice | 14 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 8 | M-08 | Phone x208 | Dispatch 1 | 1000/full | 2 | 4.1 | 20 Voice | 56 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 9 | M-09 | Phone x209 | Dispatch 2 | 1000/full | 2 | 3.3 | 20 Voice | 15 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 10 | M-10 | Phone x210 | Dispatch 3 | 1000/full | 2 | 4.1 | 20 Voice | 23 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 11 | M-11 | Phone x211 | QA office | 1000/full | 2 | 3.1 | 20 Voice | 60 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 12 | M-12 |   |   | down |   |   |   |   |   |   |
| MDF-SW1 | 13 | M-13 |   |   | down |   |   |   |   |   |   |
| MDF-SW1 | 14 | M-14 | Phone x212 | HR | 1000/full | 2 | 3.6 | 20 Voice | 30 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 15 |   |   |   | down |   |   |   |   |   |   |
| MDF-SW1 | 16 |   |   |   | down |   |   |   |   |   |   |
| MDF-SW1 | 17 | M-17 | Phone x213 | Conference | 1000/full | 2 | 3.5 | 20 Voice | 53 | 2026-10-07 |   |
| MDF-SW1 | 18 |   |   |   | down |   |   |   |   |   |   |
| MDF-SW1 | 19 | M-19 | Phone x214 | Purchasing | 1000/full | 2 | 3.8 | 20 Voice | 21 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 20 | M-20 | Phone x215 | Customs desk | 1000/full | 2 | 3.2 | 20 Voice | 16 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 21 | M-21 | Phone x216 | IT bench | 1000/full | 2 | 3.9 | 20 Voice | 32 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 22 | M-22 | Phone x217 | Break room | 1000/full | 2 | 2.7 | 20 Voice | 27 | 2026-10-07 |   |
| MDF-SW1 | 23 | M-23 | Phone x218 | Reception hall | 1000/full | 2 | 3.7 | 20 Voice | 37 | 2026-10-09 |   |
| MDF-SW1 | 24 | M-24 | Phone x219 | Compliance | 1000/full | 2 | 3.4 | 20 Voice | 22 | 2026-10-09 | PC daisy-chained |
| MDF-SW1 | 25 | M-25 | PC-Sales9 | Old sales bay | down |   |   |   |   | 2024-11-06 |   |
| MDF-SW1 | 26 | M-26 | Phone x220 | Spare office 2 | 1000/full | 2 | 2.8 | 20 Voice | 15 | 2026-10-08 |   |
| MDF-SW1 | 27 |   |   |   | down |   |   |   |   |   |   |
| MDF-SW1 | 28 | M-28 | AP-1 (old) | Office east | 1000/full | 4 | 9.8 | 1 Mgmt | 38 | 2026-10-09 | AP310 |
| MDF-SW1 | 29 | M-29 | AP-2 (old) | Office west | 1000/full | 4 | 10.1 | 1 Mgmt | 44 | 2026-10-09 | AP310 |
| MDF-SW1 | 30 | M-30 | Temp laptop | Conference | down |   |   |   |   | 2025-06-12 |   |
| MDF-SW1 | 31 | M-31 | AP-3 (old) | Conference | 1000/full | 4 | 9.1 | 1 Mgmt | 27 | 2026-10-09 | AP310 |
| MDF-SW1 | 32 | M-32 | CAM-O1 | Front entry | 100/full | 3 | 5.1 | 40 Cameras | 33 | 2026-10-09 | D20 |
| MDF-SW1 | 33 | M-33 | CAM-O2 | Parking NE | 100/full | 3 | 5.6 | 40 Cameras | 58 | 2026-10-08 | D20 |
| MDF-SW1 | 34 | M-34 | CAM-O3 | Parking SW | 100/full | 3 | 5.4 | 40 Cameras | 71 | 2026-10-09 | D20 |
| MDF-SW1 | 35 | M-35 | Phone x225 (old) | Spare office 1 | down |   |   |   |   | 2025-03-03 |   |
| MDF-SW1 | 36 | M-36 |   |   | down |   |   |   |   |   |   |
| MDF-SW1 | 37 | M-37 | CAM-O4 | Server closet | 100/full | 3 | 4.9 | 40 Cameras | 8 | 2026-10-09 | D20 |
| MDF-SW1 | 38 | M-38 | HV01 nic1 | Rack | 1000/full |   |   | 10 Servers | 3 | 2026-10-09 |   |
| MDF-SW1 | 39 | M-39 | Fax ATA | Copy alcove | down |   |   |   |   | 2023-08-14 |   |
| MDF-SW1 | 40 | M-40 | HV01 nic2 | Rack | 1000/full |   |   | 10 Servers | 3 | 2026-10-07 |   |
| MDF-SW1 | 41 | M-41 | HV02 nic1 | Rack | 1000/full |   |   | 10 Servers | 3 | 2026-10-09 |   |
| MDF-SW1 | 42 | M-42 | HV02 nic2 | Rack | 1000/full |   |   | 10 Servers | 3 | 2026-10-09 |   |
| MDF-SW1 | 43 | M-43 | VMS01 nic1 (camera recorder) | Rack | 1000/full |   |   | 40 Cameras | 3 | 2026-10-09 |   |
| MDF-SW1 | 44 | M-44 | VMS01 nic2 (camera recorder) | Rack | 1000/full |   |   | 40 Cameras | 3 | 2026-10-09 |   |
| MDF-SW1 | 45 | M-45 | BKUP01 nic1 | Rack | 1000/full |   |   | 10 Servers | 3 | 2026-10-09 |   |
| MDF-SW1 | 46 | M-46 | BKUP01 nic2 | Rack | 1000/full |   |   | 10 Servers | 3 | 2026-10-07 |   |
| MDF-SW1 | 47 | M-47 | HV01 iLO | Rack | 1000/full |   |   | 1 Mgmt | 3 | 2026-10-09 |   |
| MDF-SW1 | 48 |   |   |   | down |   |   |   |   |   |   |
| MDF-SW2 | 1 | M-49 | HV02 iLO | Rack | 1000/full |   |   | 1 Mgmt | 3 | 2026-10-09 |   |
| MDF-SW2 | 2 | M-50 | VMS01 iLO | Rack | 1000/full |   |   | 1 Mgmt | 3 | 2026-10-09 |   |
| MDF-SW2 | 3 | M-51 | NAS01 lan1 | Rack | 1000/full |   |   | 10 Servers | 3 | 2026-10-09 |   |
| MDF-SW2 | 4 | M-52 | NAS01 lan2 | Rack | 1000/full |   |   | 10 Servers | 3 | 2026-10-09 |   |
| MDF-SW2 | 5 | M-53 |   |   | down |   |   |   |   |   |   |
| MDF-SW2 | 6 | M-54 |   |   | down |   |   |   |   |   |   |
| MDF-SW2 | 7 | M-55 | Firewall port 2 (inside) | Rack | 1000/full |   |   | Trunk | 3 | 2026-10-09 |   |
| MDF-SW2 | 8 | M-56 | Firewall port 3 (scanner DMZ) | Rack | 1000/full |   |   | 30 Handhelds | 3 | 2026-10-08 |   |
| MDF-SW2 | 9 | M-57 | ISP NTE mgmt | Rack | 100/full |   |   | 1 Mgmt | 3 | 2026-10-08 |   |
| MDF-SW2 | 10 | M-58 | PRN-Sales | Copy alcove | 1000/full |   |   | 10 Office | 21 | 2026-10-09 |   |

… (14 more rows in the original file)

**Sheet: IDF-A**

| IDF-A - Dock 1 mezzanine, Building 1 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Switch | Port | Jack | Device | Location | Link now | PoE class | Draw W (12 Aug 2026) | VLAN | Run m | Last seen | Notes |
| A-SW1 | 1 | A-01 | CAM-A1 | Dock door 1-3 | 100/full | 3 | 5.2 | 40 Cameras | 41 | 2026-10-09 | D20 |
| A-SW1 | 2 | A-02 | CAM-A2 | Dock door 4-6 | 100/full | 3 | 5 | 40 Cameras | 52 | 2026-10-09 | D20 |
| A-SW1 | 3 | A-03 | CAM-A3 | Dock door 7-9 | 100/full | 3 | 5.5 | 40 Cameras | 66 | 2026-10-09 | D20 |
| A-SW1 | 4 | A-04 |   |   | down |   |   |   |   |   |   |
| A-SW1 | 5 | A-05 | CAM-A4 | Pallet wrap | 100/full | 3 | 4.8 | 40 Cameras | 38 | 2026-10-08 | D20 |
| A-SW1 | 6 | A-06 |   |   | down |   |   |   |   |   |   |
| A-SW1 | 7 | A-07 | CAM-A5 | Receiving desk | 100/full | 3 | 5.1 | 40 Cameras | 29 | 2026-10-09 | D20 |
| A-SW1 | 8 | A-08 |   |   | down |   |   |   |   |   |   |
| A-SW1 | 9 | A-09 | Phone x236 | Old cage | down |   |   |   |   | 2024-09-27 |   |
| A-SW1 | 10 | A-10 | CAM-A6 | Truck scale | 100/full | 3 | 5.9 | 40 Cameras | 83 | 2026-10-08 | D20 |
| A-SW1 | 11 |   |   |   | down |   |   |   |   |   |   |
| A-SW1 | 12 | A-12 | PTZ-1 | Truck court N | 100/full |   |   | 40 Cameras | 78 | 2026-10-09 | PTZ-60H on 60 W injector INJ-1 (at rack) |
| A-SW1 | 13 | A-13 | PTZ-2 | Truck court S | 100/full |   |   | 40 Cameras | 86 | 2026-10-09 | PTZ-60H on 60 W injector INJ-2 (at rack) |
| A-SW1 | 14 | A-14 |   |   | down |   |   |   |   |   |   |
| A-SW1 | 15 | A-15 | Phone x231 | Receiving desk | 1000/full | 2 | 3.1 | 20 Voice | 28 | 2026-10-08 |   |
| A-SW1 | 16 |   |   |   | down |   |   |   |   |   |   |
| A-SW1 | 17 | A-17 | Phone x232 | Dock lead | 1000/full | 2 | 3.4 | 20 Voice | 46 | 2026-10-07 |   |
| A-SW1 | 18 | A-18 | Phone x233 | Driver window | 1000/full | 2 | 2.9 | 20 Voice | 35 | 2026-10-09 |   |
| A-SW1 | 19 |   |   |   | down |   |   |   |   |   |   |
| A-SW1 | 20 | A-20 | Phone x234 | Maintenance | 1000/full | 2 | 3.3 | 20 Voice | 57 | 2026-10-07 |   |
| A-SW1 | 21 |   |   |   | down |   |   |   |   |   |   |
| A-SW1 | 22 | A-22 | DOOR-A1 reader/strike | Driver entry | 100/full | 3 | 6.2 | 45 Access ctl | 34 | 2026-10-09 |   |
| A-SW1 | 23 | A-23 | DOOR-A2 reader/strike | Dock man-door | 100/full | 3 | 6 | 45 Access ctl | 61 | 2026-10-09 |   |
| A-SW1 | 24 | A-24 | Truck scale indicator | Scale house | 10/half |   |   | 60 Plant | 88 | 2026-10-07 | 2006 unit, stays |
| A-SW1 | 25 | A-25 | LBL-A1 | Receiving desk | 100/full |   |   | 10 Office | 30 | 2026-10-09 | Label printer |
| A-SW1 | 26 | A-26 |   |   | down |   |   |   |   |   |   |
| A-SW1 | 27 |   |   |   | down |   |   |   |   |   |   |
| A-SW1 | 28 | A-28 | LBL-A2 | Pallet wrap | 100/full |   |   | 10 Office | 39 | 2026-10-08 | Label printer |
| A-SW1 | 29 | A-29 |   |   | down |   |   |   |   |   |   |
| A-SW1 | 30 |   |   |   | down |   |   |   |   |   |   |
| A-SW1 | 31 | A-31 | LBL-A4 | Old cage | down |   |   |   |   | 2024-09-30 |   |
| A-SW1 | 32 | A-32 | LBL-A3 | Dock door 7-9 | 100/full |   |   | 10 Office | 64 | 2026-10-09 | Label printer |
| A-SW1 | 33 | A-33 | PC-Dock1 | Receiving desk | 1000/full |   |   | 10 Office | 29 | 2026-10-09 |   |
| A-SW1 | 34 | A-34 | PC-Dock2 | Dock lead | 1000/full |   |   | 10 Office | 46 | 2026-10-07 |   |
| A-SW1 | 35 |   |   |   | down |   |   |   |   |   |   |
| A-SW1 | 36 | A-36 | PC-Dock3 | Driver window | 1000/full |   |   | 10 Office | 35 | 2026-10-09 |   |
| A-SW1 | 37 | A-37 |   |   | down |   |   |   |   |   |   |
| A-SW1 | 38 | A-38 | PC-Dock4 | Maintenance | 1000/full |   |   | 10 Office | 57 | 2026-10-09 |   |
| A-SW1 | 39 | A-39 | Time clock | Dock hallway | 100/full |   |   | 10 Office | 44 | 2026-10-09 |   |
| A-SW1 | 40 | A-40 | UPS-A card | Closet | 100/full |   |   | 1 Mgmt | 2 | 2026-10-08 |   |
| A-SW1 | 41 | A-41 |   |   | down |   |   |   |   |   |   |
| A-SW1 | 42 | A-42 | AP-4 (old) | Dock 1 north | 1000/full | 4 | 10.9 | 1 Mgmt | 48 | 2026-10-08 | AP310 in heated box |
| A-SW1 | 43 | A-43 | PC-Dock5 | Old cage | down |   |   |   |   | 2024-09-30 |   |
| A-SW1 | 44 | A-44 |   |   | down |   |   |   |   |   |   |
| A-SW1 | 45 | A-45 | AP-5 (old) | Dock 1 center | 1000/full | 4 | 11.2 | 1 Mgmt | 37 | 2026-10-09 | AP310 in heated box |
| A-SW1 | 46 | A-46 | Vendor kiosk | Driver window | down |   |   |   |   | 2025-05-19 |   |
| A-SW1 | 47 | A-47 | AP-6 (old) | Dock 1 south | 1000/full | 4 | 10.4 | 1 Mgmt | 62 | 2026-10-09 | AP310 in heated box |
| A-SW1 | 48 | A-48 |   |   | down |   |   |   |   |   |   |

**Sheet: IDF-B**

| IDF-B - compressor gallery, Building 2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Switch | Port | Jack | Device | Location | Link now | PoE class | Draw W (12 Aug 2026) | VLAN | Run m | Last seen | Notes |
| B-SW1 | 1 | B-01 | Rack controller 1 (refrig) | Engine room | 10/half |   |   | 60 Plant | 18 | 2026-10-09 | Not being replaced before 2028 |
| B-SW1 | 2 | B-02 | Rack controller 2 (refrig) | Engine room | 100/full |   |   | 60 Plant | 19 | 2026-10-09 |   |
| B-SW1 | 3 | B-03 |   |   | down |   |   |   |   |   |   |
| B-SW1 | 4 | B-04 | Evap zone ctl 1 | Freezer 1 penthouse 1 | 100/full |   |   | 60 Plant | 44 | 2026-10-09 |   |
| B-SW1 | 5 | B-05 | Evap zone ctl 2 | Freezer 1 penthouse 2 | 100/full |   |   | 60 Plant | 52 | 2026-10-09 |   |
| B-SW1 | 6 | B-06 | Evap zone ctl 3 | Freezer 1 penthouse 3 | 100/full |   |   | 60 Plant | 61 | 2026-10-07 |   |
| B-SW1 | 7 | B-07 | Evap zone ctl 4 | Freezer 1 penthouse 4 | 100/full |   |   | 60 Plant | 69 | 2026-10-09 |   |
| B-SW1 | 8 |   |   |   | down |   |   |   |   |   |   |
| B-SW1 | 9 | B-09 | Evap zone ctl 5 | Freezer 1 penthouse 5 | 100/full |   |   | 60 Plant | 77 | 2026-10-09 |   |
| B-SW1 | 10 | B-10 | VFD gateway 1 | Engine room | 100/full |   |   | 60 Plant | 22 | 2026-10-09 |   |
| B-SW1 | 11 | B-11 | VFD gateway 2 | Engine room | 100/full |   |   | 60 Plant | 24 | 2026-10-08 |   |
| B-SW1 | 12 | B-12 | Engine room HMI | Engine room | 100/full |   |   | 60 Plant | 15 | 2026-10-09 |   |
| B-SW1 | 13 | B-13 | UPS-B card | Closet | 100/full |   |   | 1 Mgmt | 2 | 2026-10-08 |   |
| B-SW1 | 14 | B-14 | Contractor laptop | Engine room | down |   |   |   |   | 2025-04-08 |   |
| B-SW1 | 15 | B-15 | CAM-B1 | Engine room | 100/full | 3 | 5 | 40 Cameras | 21 | 2026-10-09 | D20 |
| B-SW1 | 16 | B-16 | CAM-B2 | Freezer 1 vestibule | 100/full | 3 | 6.1 | 40 Cameras | 47 | 2026-10-09 | D20 |
| B-SW1 | 17 | B-17 | CAM-B3 | Freezer 1 aisle 1 | 100/full | 3 | 6.3 | 40 Cameras | 63 | 2026-10-07 | D20 |
| B-SW1 | 18 | B-18 |   |   | down |   |   |   |   |   |   |
| B-SW1 | 19 | B-19 | PTZ-4 | Rail siding | 100/full |   |   | 40 Cameras | 58 | 2026-10-09 | PTZ-60H on 60 W injector INJ-4 (at rack) |
| B-SW1 | 20 | B-20 | Old chart recorder GW | Engine room | down |   |   |   |   | 2023-12-11 |   |
| B-SW1 | 21 | B-21 | AP-7 (old) | Freezer 1 west | 1000/full | 4 | 11.6 | 1 Mgmt | 55 | 2026-10-07 | AP310 in heated box |
| B-SW1 | 22 | B-22 | AP-8 (old) | Freezer 1 mid | 1000/full | 4 | 11.3 | 1 Mgmt | 67 | 2026-10-09 | AP310 in heated box |
| B-SW1 | 23 |   |   |   | down |   |   |   |   |   |   |
| B-SW1 | 24 | B-24 | AP-9 (old) | Freezer 1 vestibule | 1000/full | 4 | 10.8 | 1 Mgmt | 46 | 2026-10-09 | AP310 in heated box |

**Sheet: IDF-C**

| IDF-C - Dock 2 office closet, Building 2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Switch | Port | Jack | Device | Location | Link now | PoE class | Draw W (12 Aug 2026) | VLAN | Run m | Last seen | Notes |
| C-SW1 | 1 | C-01 | CAM-C1 | Dock 2 door 1-2 | 100/full | 3 | 5.3 | 40 Cameras | 36 | 2026-10-08 | D20 |
| C-SW1 | 2 | C-02 | CAM-C2 | Dock 2 door 3-4 | 100/full | 3 | 5.2 | 40 Cameras | 49 | 2026-10-09 | D20 |
| C-SW1 | 3 | C-03 |   |   | down |   |   |   |   |   |   |
| C-SW1 | 4 | C-04 | CAM-C3 | Freezer 2 vestibule | 100/full | 3 | 6 | 40 Cameras | 42 | 2026-10-09 | D20 |
| C-SW1 | 5 |   |   |   | down |   |   |   |   |   |   |
| C-SW1 | 6 | C-06 | CAM-C4 | Blast cell hall | 100/full | 3 | 5.7 | 40 Cameras | 57 | 2026-10-09 | D20 |
| C-SW1 | 7 | C-07 | Test AP | Dock 2 | down |   |   |   |   | 2025-07-29 |   |
| C-SW1 | 8 |   |   |   | down |   |   |   |   |   |   |
| C-SW1 | 9 | C-09 | PTZ-3 | Wharf face | 100/full |   |   | 40 Cameras | 74 | 2026-10-07 | PTZ-60H on 60 W injector INJ-3 (at rack) |
| C-SW1 | 10 | C-10 | Phone x241 | Dock 2 office | 1000/full | 2 | 3.2 | 20 Voice | 12 | 2026-10-09 | PC daisy-chained |
| C-SW1 | 11 |   |   |   | down |   |   |   |   |   |   |
| C-SW1 | 12 | C-12 | Phone x247 | Blast cell hall | down |   |   |   |   | 2024-10-02 |   |
| C-SW1 | 13 |   |   |   | down |   |   |   |   |   |   |
| C-SW1 | 14 | C-14 | Phone x242 | Dock 2 lead | 1000/full | 2 | 3 | 20 Voice | 27 | 2026-10-09 | PC daisy-chained |
| C-SW1 | 15 | C-15 | Phone x243 | Blast cell hall | 1000/full | 2 | 3.5 | 20 Voice | 53 | 2026-10-09 | PC daisy-chained |
| C-SW1 | 16 | C-16 | DOOR-C1 reader/strike | Dock 2 man-door | 100/full | 3 | 6.1 | 45 Access ctl | 31 | 2026-10-07 |   |
| C-SW1 | 17 | C-17 | NH3 alarm panel | Dock 2 office | 10/half |   |   | 60 Plant | 14 | 2026-10-08 | Ammonia alarm, stays |
| C-SW1 | 18 | C-18 | LBL-C1 | Dock 2 office | 100/full |   |   | 10 Office | 11 | 2026-10-09 | Label printer |
| C-SW1 | 19 | C-19 | UPS-C card | Closet | 100/full |   |   | 1 Mgmt | 2 | 2026-10-07 |   |
| C-SW1 | 20 | C-20 |   |   | down |   |   |   |   |   |   |
| C-SW1 | 21 | C-21 | PC-Dock2 temp | Dock 2 office | down |   |   |   |   | 2025-01-17 |   |
| C-SW1 | 22 |   |   |   | down |   |   |   |   |   |   |
| C-SW1 | 23 | C-23 | AP-10 (old) | Dock 2 | 1000/full | 4 | 10.7 | 1 Mgmt | 33 | 2026-10-09 | AP310 in heated box |
| C-SW1 | 24 | C-24 | AP-11 (old) | Freezer 2 | 1000/full | 4 | 11.5 | 1 Mgmt | 51 | 2026-10-08 | AP310 in heated box |

**Sheet: Switches**

| Name | Closet | Make / model | Serial | Bought | PoE budget W | SFP/SFP+ slots | Uplink now | Optics fitted now | Notes |
|---|---|---|---|---|---|---|---|---|---|
| MDF-SW1 | MDF | Calder CX3200-48P | CDR3J2207K | 2023-04-18 | 740 | 4 SFP+ | - | 2 x SFP-1G-SX, 1 x DAC to SW2 | Firmware 12.4.3, April 2023 PO 23-0117 |
| MDF-SW2 | MDF | Calder CX2900-24P | CDR0F1884A | 2014-09-03 | 370 | 4 SFP | DAC to SW1 | DAC |   |
| A-SW1 | IDF-A | Calder CX2900-48P | CDR0F2051B | 2014-09-03 | 740 | 4 SFP | 1G to MDF-SW1 slot 1 | SFP-1G-SX | Fan tray replaced 2021 |
| B-SW1 | IDF-B | Calder CX2900-24P | CDR1B0417C | 2025-08-21 | 370 | 4 SFP | 1G to MDF-SW1 slot 2 | SFP-1G-SX | Bought refurbished after the July 2025 failure; the one before it lasted 14 months |
| C-SW1 | IDF-C | Calder CX2900-24P | CDR0F1902A | 2014-09-03 | 370 | 4 SFP | 1G to B-SW1 | SFP-1G-SX |   |

**Sheet: APs now**

| AP | Closet | Model | Bought | Standards | Notes |
|---|---|---|---|---|---|
| AP-1 | MDF | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz |   |
| AP-2 | MDF | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz |   |
| AP-3 | MDF | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz |   |
| AP-4 | IDF-A | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz | Heated box, heater dead |
| AP-5 | IDF-A | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz | Heated box |
| AP-6 | IDF-A | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz | Heated box |
| AP-7 | IDF-B | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz | Heated box |
| AP-8 | IDF-B | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz | Heated box, frosts over |
| AP-9 | IDF-B | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz | Heated box |
| AP-10 | IDF-C | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz | Heated box |
| AP-11 | IDF-C | Calder AP310 | 2015-10 | 802.11ac Wave 1, 2.4/5 GHz | Heated box, heater dead |

**Sheet: Cameras**

| Model | Type | On site | PoE | Max W at camera | Operating range | Heater |
|---|---|---|---|---|---|---|
| Ostrel D20 | Fixed dome 1080p | 17, incl. 4 office | 802.3af, class 3 | 12.95 | -30 to 50 C | Small IR/heater load included in max |
| Ostrel D40 | Fixed dome 4K | 6 in the storeroom, for this project | 802.3af, class 3 | 12.95 | -30 to 50 C | Small IR/heater load included in max |
| Ostrel PTZ-60H | Pan-tilt-zoom, outdoor | 4 | 802.3bt Type 3, class 6 | 51 | -40 to 50 C with heater; -10 to 50 C without | 40 W heater and blower, comes on below 5 C. On less than class 6 power the heater stays off. |

**Sheet: Handhelds**

| Item | Detail |
|---|---|
| Model | Tarvik TK-70 cold-storage handheld |
| Count | 36 (30 in use, 6 spares/charging) |
| Bought | March 2024, five-year cover to March 2029 |
| Radio | 802.11a/b/g/n/ac (Wi-Fi 5), 2x2, 2.4 GHz and 5 GHz |
| 5 GHz channels | 36-48, 52-64, 100-144, 149-165 |
| Security | WPA2-Personal, WPA2-Enterprise, WPA3-Enterprise (128-bit) |
| Roaming | 802.11r fast transition, 802.11k, OKC; roam trigger set at -70 dBm |
| Use | Terminal session to the warehouse system, about 30 kbps each. Session drops if a roam takes longer than about 3 seconds. |
| On site now | SSID SCS-SCAN, 5 GHz only, WPA2-Enterprise |

## 03\_site\_survey\_SWC-2609.pdf

[Open the file](inputs/03_site_survey_SWC-2609.pdf) · PDF, 51 KB

```
--- page 1 of 4 ---
SEBAGO WIRELESS & CABLING   |   Site survey SWC-2609
Stroudwater Cold Storage Co., 41 Turner Wharf Road, Portland, ME   |   Issued 18 September 2026
Page 1
Wireless and closet survey
Client
Stroudwater Cold Storage Co., attn. Nicholas Vasquez
Site
41 Turner Wharf Road, Portland, ME. Building 1 (offices, Dock 1) and Building 2 (Freezers 1 and 2, Dock 2,
compressor gallery)
On site
8 and 9 September 2026
Scope
Access point positions, closet conditions, cable drops for the access points and cameras going in this fall.
Equipment selection is by the client.
Radio design basis
•  5 GHz coverage at -65 dBm or better at handheld height, with a second AP at -70 dBm or better everywhere a lift truck
drives. 20 MHz channels.
•  Modelled with a generic 4x4 5 GHz access point at 17 dBm. Any 4x4 5 GHz product with comparable antennas holds the
plan.
•  Freezer aisles are 11 m high, steel racked, with product to the top beam. Aisle APs use 60-degree patch antennas pointing
down the aisle. Docks use omni antennas.
•  Lift trucks cross between docks and freezers all shift. One truck was timed passing from Dock 2 into Freezer 1 and out to
Dock 1 in under four minutes.
•  Both freezers are insulated metal panel, floor to roof. No cellular or GPS reception inside either one.
•  Fifteen APs in all: three office, four on Dock 1, five in Freezer 1, two in Freezer 2, one on Dock 2.
Existing wireless
Eleven Calder AP310 units from 2015. Those in the docks and freezers are indoor units inside heated plastic boxes. Two
heaters are dead and one box frosts over. At the Freezer 1 vestibule and the Dock 2 door, handhelds were seen at -78 dBm
before the next AP was usable.
Drops
Cat6A drops for every new AP position and for the six added cameras were pulled in June 2026 to the closets shown in the
AP schedule. Wire map and length were checked; certification was not ordered. Lengths in this report are patch panel to
far-end jack.

--- page 2 of 4 ---
SEBAGO WIRELESS & CABLING   |   Site survey SWC-2609
Stroudwater Cold Storage Co., 41 Turner Wharf Road, Portland, ME   |   Issued 18 September 2026
Page 2
Site plan
Offices
Dock 1
Freezer 1  (-10 F)
Freezer 2  (-10 F)
Comp.
gallery
Dock 2
MDF
IDF-A
IDF-B
IDF-C
O1
O2
O3
D1
D2
D3
D4
F1
F2
F3
F4
F5
F6
F7
D5
PTZ-1
PTZ-2
PTZ-3
PTZ-4 (rail siding)
MDF to IDF-B: 6-strand multimode, yard duct bank
Closet
New AP position
PTZ camera (existing)
Fiber MDF to IDF-B
Fiber IDF-B to IDF-C
Fiber MDF to IDF-A
Schematic. Not to scale, and cable routes run through ceiling spaces, penthouses and wall chases that are not drawn. Use the length tables.

--- page 3 of 4 ---
SEBAGO WIRELESS & CABLING   |   Site survey SWC-2609
Stroudwater Cold Storage Co., 41 Turner Wharf Road, Portland, ME   |   Issued 18 September 2026
Page 3
Access point schedule
AP
Position
Air temperature, F
Antenna
Drop lands at
Drop length, m
O1
Office east
65 to 75
internal
MDF
38
O2
Office west
65 to 75
internal
MDF
44
O3
Conference
65 to 75
internal
MDF
27
D1
Dock 1 north
18 to 70
omni
IDF-A
48
D2
Dock 1 center
18 to 70
omni
IDF-A
37
D3
Dock 1 south
18 to 70
omni
IDF-A
62
D4
Dock 1 staging
18 to 70
omni
IDF-A
71
F1
Freezer 1 aisle 2
-15 to 0
patch
IDF-B
55
F2
Freezer 1 aisle 4
-15 to 0
patch
IDF-B
67
F3
Freezer 1 aisle 6
-15 to 0
patch
IDF-B
74
F4
Freezer 1 aisle 8
-15 to 0
patch
IDF-B
86
F5
Freezer 1 aisle 10 (far east)
-15 to 0
patch
IDF-B
118
F6
Freezer 2 aisle 1
-15 to 0
patch
IDF-C
51
F7
Freezer 2 aisle 3
-15 to 0
patch
IDF-C
63
D5
Dock 2
18 to 70
omni
IDF-C
33
Closets
MDF
IDF-A
IDF-B
IDF-C
Where
Office server closet
Dock 1 mezzanine
Compressor gallery
Dock 2 office closet
Enclosure
Open 4-post rack
Wall cabinet, louvred,
locking
Wall cabinet, NEMA 12,
gasketed, no fan, 24 x 30 x 18 in
Wall cabinet, louvred,
locking
Power
2 x 120 V 20 A
120 V 20 A
120 V 20 A
120 V 20 A
UPS
2 x 2200 VA (2025)
2200 VA (2025)
2200 VA (2025), outside the
cabinet
2200 VA (2025)
Rack space free
14 U
5 U
6 U
7 U
Temp sensor
On rack
Wall beside cabinet
Wall beside cabinet
Wall beside cabinet
Wall, 9 Sept 14:20
22.1 C
24.6 C
34.1 C
20.8 C
Inside cabinet, same
time
-
29.8 C
43.4 C
25.3 C
Fiber landed
All MDF ends
12-strand, LC
6-strand from MDF and 6-strand
to IDF-C, both SC
6-strand, SC

--- page 4 of 4 ---
SEBAGO WIRELESS & CABLING   |   Site survey SWC-2609
Stroudwater Cold Storage Co., 41 Turner Wharf Road, Portland, ME   |   Issued 18 September 2026
Page 4
Building 2 drop lengths
Nicholas asked whether any Building 2 drops could land at either closet. Existing lengths were read with a tester. Lengths to
the other closet are by measuring wheel along a usable route, with slack, and would be new cable.
Drop
Location
Lands now at
Length now, m
To other closet, m
Rack controller 1 (refrig)
Engine room
IDF-B
18
121
Rack controller 2 (refrig)
Engine room
IDF-B
19
122
Evap zone ctl 1
Freezer 1 penthouse 1
IDF-B
44
118
Evap zone ctl 2
Freezer 1 penthouse 2
IDF-B
52
112
Evap zone ctl 3
Freezer 1 penthouse 3
IDF-B
61
107
Evap zone ctl 4
Freezer 1 penthouse 4
IDF-B
69
104
Evap zone ctl 5
Freezer 1 penthouse 5
IDF-B
77
103
VFD gateway 1
Engine room
IDF-B
22
125
VFD gateway 2
Engine room
IDF-B
24
127
Engine room HMI
Engine room
IDF-B
15
119
CAM-B1
Engine room
IDF-B
21
123
CAM-B2
Freezer 1 vestibule
IDF-B
47
105
CAM-B3
Freezer 1 aisle 1
IDF-B
63
109
PTZ-4
Rail siding
IDF-B
58
84
CAM-B4 (new)
Freezer 1 aisle 10
IDF-B
81
86
AP F1 (new)
Freezer 1 aisle 2
IDF-B
55
116
AP F2 (new)
Freezer 1 aisle 4
IDF-B
67
108
AP F3 (new)
Freezer 1 aisle 6
IDF-B
74
97
AP F4 (new)
Freezer 1 aisle 8
IDF-B
86
88
AP F5 (new)
Freezer 1 aisle 10 (far east)
IDF-B
118
71
CAM-C1
Dock 2 door 1-2
IDF-C
36
129
CAM-C2
Dock 2 door 3-4
IDF-C
49
118
CAM-C3
Freezer 2 vestibule
IDF-C
42
103
CAM-C4
Blast cell hall
IDF-C
57
131
PTZ-3
Wharf face
IDF-C
74
142
DOOR-C1 reader/strike
Dock 2 man-door
IDF-C
31
124
NH3 alarm panel
Dock 2 office
IDF-C
14
107
LBL-C1
Dock 2 office
IDF-C
11
106
CAM-C5 (new)
Dock 2 stair
IDF-C
44
112
CAM-C6 (new)
Freezer 2 aisle 3
IDF-C
66
137
AP F6 (new)
Freezer 2 aisle 1
IDF-C
51
121
AP F7 (new)
Freezer 2 aisle 3
IDF-C
63
139
AP D5 (new)
Dock 2
IDF-C
33
104
Freezer 1 APs are fed through the penthouse, so the run to F5 at the far east end is longer than the plan suggests. Phones and closet equipment not listed.
```

## 04\_fiber\_test\_report.pdf

[Open the file](inputs/04_fiber_test_report.pdf) · PDF, 42 KB

```
SEBAGO WIRELESS & CABLING   |   Fiber test report SWC-2609-F
Tested 9 September 2026   |   Light source and power meter, encircled flux launch; OTDR on failed strand
Page 1
Fiber test report
Stroudwater Cold Storage Co. Three existing cables tested end to end at the patch panels. Connectors cleaned before test. Loss limit is
the cabling standard's allowance for the measured length and connector count.
Cables
Cable
From / to
Strands
Connectors
Length, m
Installed
Jacket print as read
F-01
MDF to IDF-A
12
LC
68
2016
OFNP 50/125 LASER OPT MMF OM3 12F
F-02
MDF to IDF-B (yard duct
bank)
6
SC
248
1999
62.5/125 MMF OFNR FDDI GRADE 160/500
MHZ-KM 6F 0199
F-03
IDF-B to IDF-C
6
SC
85
1999
62.5/125 MMF OFNR FDDI GRADE 160/500
MHZ-KM 6F 0199
Results
Cable
Strand
Length, m
Loss 850 nm,
dB
Loss 1300 nm,
dB
Limit 850
Limit 1300
Result
F-01
1
68
0.51
0.52
1.74
1.60
PASS
F-01
2
68
0.68
0.40
1.74
1.60
PASS
F-01
3
68
0.50
0.47
1.74
1.60
PASS
F-01
4
68
0.57
0.47
1.74
1.60
PASS
F-01
5
68
0.59
0.42
1.74
1.60
PASS
F-01
6
68
0.47
0.37
1.74
1.60
PASS
F-01
7
68
0.58
0.49
1.74
1.60
PASS
F-01
8
68
0.57
0.49
1.74
1.60
PASS
F-01
9
68
0.60
0.52
1.74
1.60
PASS
F-01
10
68
0.63
0.40
1.74
1.60
PASS
F-01
11
68
0.50
0.35
1.74
1.60
PASS
F-01
12
68
0.47
0.51
1.74
1.60
PASS
F-02
1
248
1.74
0.97
2.37
1.87
PASS
F-02
2
248
1.54
0.95
2.37
1.87
PASS
F-02
3
248
1.54
1.00
2.37
1.87
PASS
F-02
4
248
1.68
0.97
2.37
1.87
PASS
F-02
5
248
11.42
10.87
2.37
1.87
FAIL
F-02
6
248
1.73
1.01
2.37
1.87
PASS
F-03
1
85
0.85
0.62
1.80
1.63
PASS
F-03
2
85
0.98
0.67
1.80
1.63
PASS
F-03
3
85
0.90
0.62
1.80
1.63
PASS
F-03
4
85
1.04
0.59
1.80
1.63
PASS
F-03
5
85
0.84
0.67
1.80
1.63
PASS
F-03
6
85
0.86
0.71
1.80
1.63
PASS
Remarks
•  F-02 strand 5: OTDR shows a 9.6 dB event at 131 m, at the mid-yard handhole. Looks like a crushed or bent fiber. Not repaired.
•  F-02 duct bank: one 1 1/4 in innerduct is empty end to end. A pull string was blown through and tied off.
•  Switch optics in service now on F-02 strands 1-2 and F-03 strands 1-2. F-01 strands 1-2 in service. Other strands dark.
•  No test was made of active equipment.
```

## 05\_closet\_temps\_oct25\_sep26.csv

[Open the file](inputs/05_closet_temps_oct25_sep26.csv) · CSV table, 371 KB

| timestamp | idf\_a\_c | idf\_b\_c | idf\_c\_c | dock1\_c | freezer1\_c |
|---|---|---|---|---|---|
| 2025-10-01 00:00 | 19.0 | 28.6 | 20.0 | 6.2 | -22.1 |
| 2025-10-01 01:00 | 18.9 | 28.7 | 19.9 | 5.2 | -23.4 |
| 2025-10-01 02:00 | 18.2 | 28.0 | 19.6 | 4.6 | -19.8 |
| 2025-10-01 03:00 | 17.9 | 27.7 | 19.7 | 4.3 | -22.6 |
| 2025-10-01 04:00 | 18.0 | 27.4 | 19.2 | 5.5 | -23.5 |
| 2025-10-01 05:00 | 18.7 | 28.2 | 19.8 | 5.1 | -24.0 |
| 2025-10-01 06:00 | 18.5 | 29.3 | 20.1 | 5.8 | -23.5 |
| 2025-10-01 07:00 | 18.5 | 29.0 | 19.9 | 5.9 | -22.1 |
| 2025-10-01 08:00 | 19.8 | 30.1 | 20.4 | 7.7 | -22.7 |
| 2025-10-01 09:00 | 20.2 | 30.2 | 20.4 | 7.3 | -22.2 |
| 2025-10-01 10:00 | 20.3 | 31.1 | 21.1 | 7.2 | -19.8 |
| 2025-10-01 11:00 | 20.9 | 31.4 | 20.7 | 7.8 | -22.6 |
| 2025-10-01 12:00 | 20.9 | 32.5 | 21.0 | 7.4 | -23.0 |
| 2025-10-01 13:00 | 21.4 | 32.1 | 21.1 | 8.5 | -22.6 |
| 2025-10-01 14:00 | 21.6 | 32.8 | 20.9 | 8.6 | -22.5 |
| 2025-10-01 15:00 | 22.4 | 32.6 | 21.2 | 8.2 | -23.7 |
| 2025-10-01 16:00 | 22.0 | 32.7 | 21.2 | 9.1 | -23.0 |
| 2025-10-01 17:00 | 21.7 | 32.6 | 21.1 | 9.0 | -23.3 |
| 2025-10-01 18:00 | 21.0 | 31.8 | 20.9 | 8.1 | -20.2 |
| 2025-10-01 19:00 | 20.7 | 30.8 | 20.9 | 7.5 | -22.3 |
| 2025-10-01 20:00 | 19.5 | 30.0 | 20.7 | 6.5 | -22.3 |
| 2025-10-01 21:00 | 19.7 | 29.7 | 20.2 | 5.4 | -23.4 |
| 2025-10-01 22:00 | 18.6 | 28.6 | 20.7 | 5.4 | -22.5 |
| 2025-10-01 23:00 | 18.4 | 28.3 | 19.6 | 4.1 | -23.5 |
| 2025-10-02 00:00 | 18.2 | 27.6 | 19.6 | 4.7 | -23.1 |
| 2025-10-02 01:00 | 18.0 | 27.9 | 19.5 | 5.1 | -22.3 |
| 2025-10-02 02:00 | 17.3 | 26.9 | 20.0 | 3.7 | -18.8 |
| 2025-10-02 03:00 | 17.9 | 27.5 | 19.5 | 4.2 | -24.1 |
| 2025-10-02 04:00 | 18.4 | 27.3 | 19.6 | 5.1 | -23.3 |
| 2025-10-02 05:00 | 17.7 | 27.4 | 19.6 | 4.7 | -23.1 |
| 2025-10-02 06:00 | 18.7 | 28.1 | 20.0 | 5.3 | -22.6 |
| 2025-10-02 07:00 | 18.2 | 28.1 | 20.1 | 5.0 | -23.7 |
| 2025-10-02 08:00 | 19.1 | 28.6 | 20.1 | 6.4 | -22.9 |
| 2025-10-02 09:00 | 19.7 | 30.0 | 20.4 | 6.2 | -22.9 |
| 2025-10-02 10:00 | 20.0 | 29.9 | 20.4 | 5.8 | -19.1 |
| 2025-10-02 11:00 | 20.1 | 31.1 | 20.5 | 7.1 | -21.9 |
| 2025-10-02 12:00 | 20.6 | 30.8 | 20.6 | 6.3 | -22.4 |
| 2025-10-02 13:00 | 20.8 | 31.2 | 21.1 | 7.2 | -23.5 |
| 2025-10-02 14:00 | 20.4 | 31.2 | 20.8 | 6.9 | -23.3 |
| 2025-10-02 15:00 | 21.0 | 32.4 | 21.2 | 7.0 | -22.4 |
| 2025-10-02 16:00 | 21.1 | 31.2 | 21.1 | 7.7 | -22.5 |
| 2025-10-02 17:00 | 20.4 | 31.2 | 20.6 | 7.2 | -22.1 |
| 2025-10-02 18:00 | 20.7 | 31.5 | 20.5 | 7.3 | -20.2 |
| 2025-10-02 19:00 | 20.3 | 31.5 | 20.7 | 7.5 | -23.2 |
| 2025-10-02 20:00 | 19.7 | 30.9 | 20.5 | 7.2 | -22.7 |
| 2025-10-02 21:00 | 19.8 | 29.9 | 20.4 | 6.4 | -22.3 |
| 2025-10-02 22:00 | 19.2 | 29.9 | 20.1 | 5.7 | -21.8 |
| 2025-10-02 23:00 | 19.2 | 28.9 | 20.4 | 5.7 | -21.7 |
| 2025-10-03 00:00 | 18.8 | 28.5 | 20.1 | 5.6 | -23.3 |
| 2025-10-03 01:00 | 18.6 | 28.3 | 19.5 | 5.5 | -22.9 |
| 2025-10-03 02:00 | 18.6 | 28.2 | 19.4 | 4.6 | -19.4 |
| 2025-10-03 03:00 | 17.7 | 27.4 | 19.4 | 5.0 | -22.3 |
| 2025-10-03 04:00 | 18.0 | 27.2 | 19.7 | 5.1 | -22.9 |
| 2025-10-03 05:00 | 17.7 | 27.9 | 20.2 | 5.6 | -23.6 |
| 2025-10-03 06:00 | 18.3 | 28.4 | 20.0 | 5.1 | -22.6 |
| 2025-10-03 07:00 | 19.1 | 29.5 | 20.0 | 6.7 | -23.2 |
| 2025-10-03 08:00 | 20.0 | 30.7 | 20.7 | 6.2 | -23.2 |
| 2025-10-03 09:00 | 20.8 | 31.3 | 20.8 | 7.9 | -23.2 |
| 2025-10-03 10:00 | 20.9 | 31.2 | 21.0 | 7.7 | -19.9 |

… (8,701 more rows in the original file)

## 06\_uplink\_hourly\_sep2026.csv

[Open the file](inputs/06_uplink_hourly_sep2026.csv) · CSV table, 137 KB

| hour | link | speed\_mbps | avg\_in\_mbps | avg\_out\_mbps | peak5m\_in\_mbps | peak5m\_out\_mbps | in\_crc\_errors | out\_discards |
|---|---|---|---|---|---|---|---|---|
| 2026-09-01 00:00 | MDF-SW1:1 / A-SW1 | 1000 | 72.1 | 12.3 | 79.8 | 21.6 | 0 | 0 |
| 2026-09-01 00:00 | MDF-SW1:2 / B-SW1 | 1000 | 104.0 | 15.2 | 132.8 | 26.0 | 226 | 0 |
| 2026-09-01 00:00 | B-SW1 / C-SW1 | 1000 | 50.4 | 6.7 | 68.3 | 13.1 | 0 | 0 |
| 2026-09-01 01:00 | MDF-SW1:1 / A-SW1 | 1000 | 63.2 | 14.3 | 85.0 | 19.4 | 0 | 0 |
| 2026-09-01 01:00 | MDF-SW1:2 / B-SW1 | 1000 | 96.5 | 15.0 | 112.7 | 17.3 | 101 | 0 |
| 2026-09-01 01:00 | B-SW1 / C-SW1 | 1000 | 53.0 | 6.6 | 58.9 | 9.4 | 0 | 0 |
| 2026-09-01 02:00 | MDF-SW1:1 / A-SW1 | 1000 | 65.4 | 8.8 | 133.4 | 20.5 | 0 | 0 |
| 2026-09-01 02:00 | MDF-SW1:2 / B-SW1 | 1000 | 100.4 | 17.0 | 144.1 | 30.4 | 372 | 0 |
| 2026-09-01 02:00 | B-SW1 / C-SW1 | 1000 | 55.9 | 8.5 | 73.4 | 27.2 | 0 | 0 |
| 2026-09-01 03:00 | MDF-SW1:1 / A-SW1 | 1000 | 69.2 | 12.7 | 86.0 | 13.3 | 0 | 0 |
| 2026-09-01 03:00 | MDF-SW1:2 / B-SW1 | 1000 | 104.5 | 15.7 | 111.8 | 21.1 | 168 | 0 |
| 2026-09-01 03:00 | B-SW1 / C-SW1 | 1000 | 56.6 | 13.7 | 72.5 | 32.2 | 0 | 0 |
| 2026-09-01 04:00 | MDF-SW1:1 / A-SW1 | 1000 | 66.0 | 18.3 | 90.0 | 22.2 | 0 | 0 |
| 2026-09-01 04:00 | MDF-SW1:2 / B-SW1 | 1000 | 99.7 | 17.8 | 141.4 | 38.6 | 217 | 0 |
| 2026-09-01 04:00 | B-SW1 / C-SW1 | 1000 | 48.8 | 11.3 | 86.0 | 28.1 | 0 | 0 |
| 2026-09-01 05:00 | MDF-SW1:1 / A-SW1 | 1000 | 78.3 | 15.0 | 94.8 | 22.7 | 0 | 0 |
| 2026-09-01 05:00 | MDF-SW1:2 / B-SW1 | 1000 | 132.0 | 16.4 | 177.3 | 25.1 | 282 | 0 |
| 2026-09-01 05:00 | B-SW1 / C-SW1 | 1000 | 59.5 | 33.4 | 118.4 | 37.7 | 1 | 0 |
| 2026-09-01 06:00 | MDF-SW1:1 / A-SW1 | 1000 | 74.0 | 14.4 | 156.4 | 28.3 | 0 | 0 |
| 2026-09-01 06:00 | MDF-SW1:2 / B-SW1 | 1000 | 133.9 | 24.8 | 236.1 | 42.0 | 103 | 0 |
| 2026-09-01 06:00 | B-SW1 / C-SW1 | 1000 | 73.8 | 20.1 | 103.3 | 53.2 | 0 | 0 |
| 2026-09-01 07:00 | MDF-SW1:1 / A-SW1 | 1000 | 87.5 | 47.9 | 134.5 | 94.5 | 0 | 0 |
| 2026-09-01 07:00 | MDF-SW1:2 / B-SW1 | 1000 | 121.2 | 20.3 | 158.0 | 78.5 | 492 | 0 |
| 2026-09-01 07:00 | B-SW1 / C-SW1 | 1000 | 65.2 | 10.8 | 90.5 | 36.5 | 0 | 0 |
| 2026-09-01 08:00 | MDF-SW1:1 / A-SW1 | 1000 | 82.0 | 23.5 | 124.8 | 46.5 | 0 | 0 |
| 2026-09-01 08:00 | MDF-SW1:2 / B-SW1 | 1000 | 143.0 | 24.7 | 234.7 | 56.9 | 141 | 0 |
| 2026-09-01 08:00 | B-SW1 / C-SW1 | 1000 | 65.5 | 51.1 | 109.1 | 81.9 | 0 | 0 |
| 2026-09-01 09:00 | MDF-SW1:1 / A-SW1 | 1000 | 89.3 | 13.1 | 176.5 | 21.4 | 0 | 0 |
| 2026-09-01 09:00 | MDF-SW1:2 / B-SW1 | 1000 | 137.0 | 24.6 | 173.6 | 33.7 | 239 | 0 |
| 2026-09-01 09:00 | B-SW1 / C-SW1 | 1000 | 66.5 | 26.1 | 117.5 | 67.5 | 0 | 0 |
| 2026-09-01 10:00 | MDF-SW1:1 / A-SW1 | 1000 | 85.0 | 19.0 | 109.0 | 39.9 | 0 | 0 |
| 2026-09-01 10:00 | MDF-SW1:2 / B-SW1 | 1000 | 125.5 | 19.0 | 287.2 | 38.4 | 143 | 0 |
| 2026-09-01 10:00 | B-SW1 / C-SW1 | 1000 | 61.5 | 20.1 | 158.4 | 46.4 | 0 | 0 |
| 2026-09-01 11:00 | MDF-SW1:1 / A-SW1 | 1000 | 80.0 | 30.0 | 142.4 | 82.4 | 0 | 0 |
| 2026-09-01 11:00 | MDF-SW1:2 / B-SW1 | 1000 | 126.1 | 27.9 | 179.4 | 44.2 | 198 | 0 |
| 2026-09-01 11:00 | B-SW1 / C-SW1 | 1000 | 59.4 | 43.0 | 80.9 | 86.0 | 0 | 0 |
| 2026-09-01 12:00 | MDF-SW1:1 / A-SW1 | 1000 | 80.9 | 14.2 | 203.9 | 28.7 | 0 | 0 |
| 2026-09-01 12:00 | MDF-SW1:2 / B-SW1 | 1000 | 121.8 | 36.2 | 222.9 | 66.5 | 476 | 0 |
| 2026-09-01 12:00 | B-SW1 / C-SW1 | 1000 | 60.6 | 19.2 | 66.7 | 44.1 | 0 | 0 |
| 2026-09-01 13:00 | MDF-SW1:1 / A-SW1 | 1000 | 80.7 | 28.9 | 107.7 | 35.7 | 0 | 0 |
| 2026-09-01 13:00 | MDF-SW1:2 / B-SW1 | 1000 | 129.6 | 20.5 | 205.5 | 39.7 | 265 | 0 |
| 2026-09-01 13:00 | B-SW1 / C-SW1 | 1000 | 65.3 | 18.5 | 111.5 | 70.2 | 0 | 0 |
| 2026-09-01 14:00 | MDF-SW1:1 / A-SW1 | 1000 | 81.5 | 25.2 | 151.7 | 44.9 | 0 | 0 |
| 2026-09-01 14:00 | MDF-SW1:2 / B-SW1 | 1000 | 134.3 | 26.5 | 177.0 | 60.4 | 253 | 0 |
| 2026-09-01 14:00 | B-SW1 / C-SW1 | 1000 | 53.6 | 27.5 | 85.6 | 42.7 | 0 | 0 |
| 2026-09-01 15:00 | MDF-SW1:1 / A-SW1 | 1000 | 89.3 | 17.0 | 169.9 | 57.6 | 0 | 0 |
| 2026-09-01 15:00 | MDF-SW1:2 / B-SW1 | 1000 | 133.1 | 23.1 | 232.4 | 41.1 | 299 | 0 |
| 2026-09-01 15:00 | B-SW1 / C-SW1 | 1000 | 62.9 | 14.7 | 122.4 | 28.3 | 0 | 0 |
| 2026-09-01 16:00 | MDF-SW1:1 / A-SW1 | 1000 | 73.9 | 12.5 | 148.3 | 69.0 | 0 | 0 |
| 2026-09-01 16:00 | MDF-SW1:2 / B-SW1 | 1000 | 118.1 | 34.7 | 214.3 | 45.2 | 158 | 0 |
| 2026-09-01 16:00 | B-SW1 / C-SW1 | 1000 | 64.4 | 37.6 | 98.4 | 49.8 | 0 | 0 |
| 2026-09-01 17:00 | MDF-SW1:1 / A-SW1 | 1000 | 79.3 | 13.2 | 139.5 | 23.2 | 0 | 0 |
| 2026-09-01 17:00 | MDF-SW1:2 / B-SW1 | 1000 | 133.0 | 23.7 | 296.8 | 68.1 | 110 | 0 |
| 2026-09-01 17:00 | B-SW1 / C-SW1 | 1000 | 61.5 | 14.8 | 121.2 | 35.3 | 0 | 0 |
| 2026-09-01 18:00 | MDF-SW1:1 / A-SW1 | 1000 | 65.7 | 8.4 | 106.3 | 23.6 | 0 | 0 |
| 2026-09-01 18:00 | MDF-SW1:2 / B-SW1 | 1000 | 94.0 | 15.5 | 103.5 | 24.3 | 245 | 0 |
| 2026-09-01 18:00 | B-SW1 / C-SW1 | 1000 | 43.9 | 6.2 | 54.3 | 9.0 | 0 | 0 |
| 2026-09-01 19:00 | MDF-SW1:1 / A-SW1 | 1000 | 54.9 | 11.1 | 81.3 | 15.0 | 0 | 0 |
| 2026-09-01 19:00 | MDF-SW1:2 / B-SW1 | 1000 | 96.1 | 14.0 | 121.8 | 30.9 | 102 | 0 |

… (2,101 more rows in the original file)

## 07\_Calder\_product\_guide.pdf

[Open the file](inputs/07_Calder_product_guide.pdf) · PDF, 40 KB

```
--- page 1 of 3 ---
CALDER NETWORKS   |   Campus product guide, small and mid-size sites
Document CN-PG-0926, September 2026. Specifications subject to change.
Page 1
CX3200 access switches
Fixed-configuration gigabit access switches with PoE+ and 10-gigabit uplinks. Stack up to four over the SFP+ ports.
CX3200-24P
CX3200-48P
Copper ports
24 x 10/100/1000BASE-T, auto-negotiating, half
or full duplex at 10/100
48 x 10/100/1000BASE-T, auto-negotiating, half
or full duplex at 10/100
PoE
802.3af/at, up to 30 W per port
802.3af/at, up to 30 W per port
PoE budget
370 W
740 W
Uplinks
4 x SFP+ (1G or 10G)
4 x SFP+ (1G or 10G)
Power supply
Internal, fixed
Internal, fixed
Operating temperature
0 to 45 C at air inlet
0 to 45 C at air inlet
Humidity
5 to 90%, non-condensing
5 to 90%, non-condensing
Cooling
Two fans, side to side
Three fans, side to side
Size
1U x 12.2 in deep
1U x 14.6 in deep
CX3400 access switches
Multigigabit and higher-power PoE for new access points, pan-tilt-zoom cameras and building devices. Stacks with CX3200.
CX3400-24U
CX3400-24X
CX3400-48X
Copper ports
1-24: 100M/1G/2.5GBASE-T
1-16: 10/100/1000BASE-T, half or full
duplex at 10/100
17-24: 100M/1G/2.5G/5GBASE-T
1-40: 10/100/1000BASE-T, half or full
duplex at 10/100
41-48: 100M/1G/2.5G/5GBASE-T
PoE per port
1-24: 802.3bt, 60 W
1-16: 802.3at, 30 W
17-24: 802.3bt, 60 W
1-40: 802.3at, 30 W
41-48: 802.3bt, 60 W
Uplinks
4 x SFP+ (1G or 10G)
4 x SFP+ (1G or 10G)
4 x SFP+ (1G or 10G)
Supply bays
2
2
2
Supplied with
1 x PSU-1100
1 x PSU-600
1 x PSU-1100
Operating
temperature
0 to 45 C at air inlet
0 to 45 C at air inlet
0 to 45 C at air inlet
Humidity
5 to 90%, non-condensing
5 to 90%, non-condensing
5 to 90%, non-condensing
Size
1U x 16.1 in
1U x 16.1 in
1U x 17.8 in
CX3400 PoE budget by supply
Switch
Supplies
Mode
PoE budget, 100-127 V
PoE budget, 200-240 V
CX3400-24X
1 x PSU-600
-
370 W
370 W
CX3400-24X
2 x PSU-600
Combined
740 W
740 W
CX3400-24X
2 x PSU-600
Redundant
370 W
370 W
CX3400-24U / 48X
1 x PSU-1100
-
740 W
740 W
CX3400-24U / 48X
2 x PSU-1100
Combined
1,080 W
1,440 W
CX3400-24U / 48X
2 x PSU-1100
Redundant
740 W
740 W
In combined mode, if one supply fails the switch removes PoE by port priority until the load fits the remaining supply. PoE power is allocated by
negotiated class unless the port is set otherwise.

--- page 2 of 3 ---
CALDER NETWORKS   |   Campus product guide, small and mid-size sites
Document CN-PG-0926, September 2026. Specifications subject to change.
Page 2
Transceivers and cables
Part
Standard
Wavelength
Connector
Media and headline reach
Temp, C
SFP-10G-SR
10GBASE-SR
850 nm
LC duplex
Multimode, to 400 m on OM4
0 to 70
SFP-10G-LRM
10GBASE-LRM
1310 nm
LC duplex
Multimode, to 220 m
0 to 70
SFP-10G-LR
10GBASE-LR
1310 nm
LC duplex
Single-mode, to 10 km
0 to 70
SFP-1G-SX
1000BASE-SX
850 nm
LC duplex
Multimode, to 550 m on OM2
0 to 70
SFP-1G-LX
1000BASE-LX
1310 nm
LC duplex
Single-mode to 10 km; multimode also
supported
0 to 70
DAC-10G-1M
SFP+ direct attach
-
-
Twinax, 1 m
0 to 70
Reach depends on fiber grade. See IEEE 802.3 for other grades. All SFP+ ports on CX3200 and CX3400 accept the 1G and 10G parts above. Calder
switches accept Calder-coded parts only. Links to other makers' switches work when both ends use the same IEEE standard.
Indoor access points
AP640
AP730
Wi-Fi
Wi-Fi 6 (802.11ax), 2.4 GHz 2x2, 5 GHz 4x4
Wi-Fi 7 (802.11be), 2.4 GHz 2x2, 5 GHz 4x4, 6 GHz 4x4
6 GHz operation (US)
-
Low-power indoor
Uplink
1 x 100M/1G/2.5G
1 x 100M/1G/2.5G/5G
Power
802.3at class 4, 25.5 W max at AP
802.3bt class 6, 47 W max at AP. On class 4: 6 GHz
radio off, 5 GHz 2x2
Antennas
Internal
Internal
Operating temperature
0 to 50 C
0 to 50 C
Enclosure
Plastic, indoor
Plastic, indoor
Hardened access points
AP670E
AP735E
Wi-Fi
Wi-Fi 6 (802.11ax), 2.4 GHz 2x2, 5 GHz 4x4
Wi-Fi 7 (802.11be), 2.4 GHz 2x2, 5 GHz 4x4, 6 GHz 4x4
6 GHz operation (US)
-
Standard power under automated frequency
coordination; AP position from built-in GPS
Uplink
1 x 100M/1G/2.5G
1 x 100M/1G/2.5G/5G
Power
802.3at class 4, 25.5 W max at AP
802.3bt class 6, 51 W max at AP. On class 4: 6 GHz
radio off, 5 GHz 2x2
Antennas
4 x N-type; order ANT-P (60-degree patch) or
ANT-O (omni) kit, one per AP
6 x N-type; order ANT-P or ANT-O kit, one per AP
Operating temperature
-40 to 65 C
-40 to 60 C
Enclosure
Cast aluminum, IP67, mount included
Cast aluminum, IP67, mount included
Running the access points
•  AP6xx and AP7xx models run as a self-managed cluster of up to 32 APs. Models can be mixed in one cluster. No
controller and no license.
•  WPA2 and WPA3, Personal and Enterprise; 802.11k, 802.11v and 802.11r within a cluster.
•  One cluster is managed from one web page. Switches are managed from the stack's own page or from any SNMPv3 tool.

--- page 3 of 3 ---
CALDER NETWORKS   |   Campus product guide, small and mid-size sites
Document CN-PG-0926, September 2026. Specifications subject to change.
Page 3
Software features, all current models
Feature
CX3200
CX3400
802.1X and MAC authentication per port
Yes
Yes
RADIUS and TACACS+ administrator login
Yes
Yes
SSH v2, HTTPS, SNMPv3; Telnet and HTTP can be disabled
Yes
Yes
Remote syslog
Yes
Yes
VLANs, routed VLAN interfaces, IPv4 and IPv6 access lists
Yes
Yes
Link aggregation (802.3ad), including across stack members
Yes
Yes
License
None
None
Lifecycle status, September 2026
Product
Status
Last order
Security updates end
CX2900 all models
End of support
30 June 2021
30 June 2026
AP310
End of support
31 December 2019
31 December 2024
CX3200 all models
Current
Not announced
Not before 31 December 2032
CX3400 all models
Current
Not announced
Not before 31 December 2034
AP640, AP670E
Current
Not announced
Not before 31 December 2032
AP730, AP735E
Current
Not announced
Not before 31 December 2034
```

## 08\_Northforge\_HS\_series.pdf

[Open the file](inputs/08_Northforge_HS_series.pdf) · PDF, 45 KB

```
NORTHFORGE INDUSTRIAL NETWORKS   |   HS series managed switches
Data sheet NF-HS-R7, August 2026
Page 1
HS series hardened managed switches
Fanless, conformal-coated switches for plants, pump stations and roadside cabinets. Cast housing used as the heat sink. Rack or wall mounting.
HS-2028
HS-2012
Copper ports
1-16: 10/100/1000BASE-T, PoE+ 30 W
17-20: 10/100/1000BASE-T, 802.3bt 60 W
21-24: 10/100/1000BASE-T, no PoE
1-8: 10/100/1000BASE-T, PoE+ 30 W
Duplex
Half or full at 10/100
Half or full at 10/100
Fiber ports
4 x SFP+ (1G or 10G)
4 x SFP (1G)
Supply input
54 V DC, two terminals (A and B)
54 V DC, two terminals (A and B)
Switch's own draw
26 W
14 W
Ambient temperature
-40 to 70 C, no fan
-40 to 75 C, no fan
Humidity
5 to 95%, conformal coated
5 to 95%, conformal coated
Size
1U x 11 in, ears supplied
5.1 x 6.0 x 4.2 in, rail mount
Warranty
5 years
5 years
PoE budget
Switch
Supply
Ambient to 50 C
Ambient above 50 to 70 C
HS-2028
1 x HPS-480
360 W
240 W
HS-2028
2 x HPS-480 (A and B)
360 W
240 W
HS-2028
1 x HPS-240
190 W
130 W
HS-2012
1 x HPS-240
190 W
130 W
HS-2012
1 x HPS-480
240 W
180 W
Budget is the total at the switch ports. Two supplies give a second feed. They do not add PoE budget.
Supplies
Part
Output
Input
Temperature
HPS-240
54 V DC, 240 W
100-240 V AC
-25 to 70 C
HPS-480
54 V DC, 480 W
100-240 V AC
-25 to 70 C, 400 W above 50 C
Transceivers
Part
Standard
Connector
Headline reach
Temp, C
HSFP-1G-SX
1000BASE-SX, 850 nm
LC duplex
Multimode, to 550 m
-40 to 85
HSFP-1G-LX
1000BASE-LX, 1310 nm
LC duplex
Single-mode to 10 km; multimode supported
-40 to 85
HSFP-10G-SR
10GBASE-SR, 850 nm
LC duplex
Multimode, to 300 m
-40 to 85
HSFP-10G-LRM
10GBASE-LRM, 1310 nm
LC duplex
Multimode, to 220 m
-40 to 85
Software
•  802.1X and MAC authentication, RADIUS and TACACS+ administrator login, SSH v2, HTTPS, SNMPv3, remote syslog.
•  VLANs, IPv4 access lists, link aggregation (802.3ad), ring protection, port power priority.
•  Web page and command line on each switch. No license. No cloud service.
Lifecycle
Product
Status
Security updates
HS-2012, HS-2028
Current since 2024
At least to 31 December 2034
HS-1624P
Last sold 31 March 2026. No 802.1X.
To 31 March 2028
```

## 09\_Meridell\_proposal\_and\_datasheets.pdf

[Open the file](inputs/09_Meridell_proposal_and_datasheets.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
MERIDELL   |   Proposal by Eastern Prom Technologies, Portland, ME
Proposal EPT-0926-31   |   28 September 2026   |   Prices good through 30 October 2026
Page 1
One dashboard for the whole wharf
Prepared for Nicholas Vasquez, Stroudwater Cold Storage Co. Prepared by Anita Jensen.
Thank you for the walk-through and the webinar time. This proposal replaces every switch and access point on the site with
Meridell cloud-managed equipment: 10-gigabit links between all four closets, Wi-Fi 7 throughout, and one browser page for all
of it. We can ship within two weeks of order.
Part
Where
Qty
Each
Total
MS-48HP
MDF and Dock 1 closet
2
$3,350
$6,700
MS-24HP
MDF, compressor gallery, Dock 2 office
3
$1,980
$5,940
MR57
Offices and docks
8
$695
$5,560
MR86
Freezers
7
$1,290
$9,030
MX-10G-SR
Links between closets, two per link
12
$140
$1,680
LIC-3Y
Three-year licenses, 5 switches and 15 APs
20
$7,020
Proposal total, before tax
$35,930
Existing PTZ power injectors are reused. Mounting and cabling by others. Freight included. 5.5% Maine sales tax applies to equipment.
Why customers choose Meridell
•  One dashboard for switches and wireless, from anywhere.
•  Firmware installs itself in a window you pick.
•  Alerts and 12 months of event history included.
•  Voted easiest to manage by small IT teams in our 2025 customer survey.
License prices, per device
Device
1 year
3 years
5 years
48-port switch
$210
$540
$850
24-port switch
$130
$330
$520
Access point
$130
$330
$520
Every device needs a current license. After a 30-day grace period, unlicensed access points stop serving clients and unlicensed switches can no longer be
changed or updated. Renewals at the list price in force at the time.

--- page 2 of 2 ---
MERIDELL   |   Proposal by Eastern Prom Technologies, Portland, ME
Proposal EPT-0926-31   |   28 September 2026   |   Prices good through 30 October 2026
Page 2
MS switches
MS-24HP / MS-48HP
MS-24MX / MS-48MX
Copper ports
24 or 48 x 10/100/1000BASE-T
24 or 48 x 100M/1G/2.5G/5GBASE-T
PoE
802.3at, 30 W per port
802.3bt, 60 W per port
PoE budget
370 W / 740 W
740 W / 740 W
Uplinks
4 x SFP+ (1G or 10G)
4 x SFP+ (1G or 10G)
Supply
Internal, fixed
Internal, fixed
Operating temperature
0 to 45 C
0 to 45 C
Price
$1,980 / $3,350
$4,390 / $6,190
802.1X, MAC authentication,
access lists
Yes
Yes
Administrator login
Dashboard, with two-step login
Dashboard, with two-step login
Security updates
While licensed, to at least December 2033
While licensed, to at least December 2033
MR access points
MR57
MR86
Wi-Fi
Wi-Fi 7; 2.4 GHz 2x2, 5 GHz 4x4, 6 GHz 4x4
Wi-Fi 7; 2.4 GHz 2x2, 5 GHz 4x4, 6 GHz 4x4
6 GHz operation (US)
Low-power indoor
Standard power under automated frequency
coordination
Power
802.3bt class 6, 45 W max. On class 4: 6 GHz off,
5 GHz 2x2
802.3bt class 6, 51 W max. On class 4: 6 GHz off, 5
GHz 2x2
Antennas
Internal
N-type, omni set included; MANT-D 60-degree patch
kit $190
Operating temperature
0 to 40 C
-40 to 55 C, IP67
Price
$695
$1,290
Roaming
802.11k/v/r between Meridell APs in one network
802.11k/v/r between Meridell APs in one network
Optics
Part
Standard
Media and headline reach
Price
MX-10G-SR
10GBASE-SR
Multimode, to 400 m
$140
MX-1G-SX
1000BASE-SX
Multimode, to 550 m
$70
MX-1G-LX
1000BASE-LX
Single-mode to 10 km; multimode supported
$130
Meridell does not offer a hardened switch. The dashboard shows Meridell equipment only.
```

## 10\_Presumpscot\_price\_list\_PQ-26-4471.xlsx

[Open the file](inputs/10_Presumpscot_price_list_PQ-26-4471.xlsx) · Excel workbook, 7 KB

**Sheet: Price list**

| PRESUMPSCOT NETWORK SUPPLY |   |   |   |   |
|---|---|---|---|---|
| Westbrook, ME   \|   Account: Stroudwater Cold Storage Co.  (SCS-118) |   |   |   |   |
| Budgetary price list PQ-26-4471   \|   5 October 2026   \|   Prices hold through 4 November 2026 |   |   |   |   |
| Prepared by Luis James |   |   |   |   |
| Part no. | Description | Unit price | Lead time from PO | Remarks |
| Calder switches |   |   |   |   |
| CX3200-24P | 24x1G PoE+ 370W, 4xSFP+ | 2395 | 2 wks |   |
| CX3200-48P | 48x1G PoE+ 740W, 4xSFP+ | 3980 | 2 wks | You have one of these (S/N CDR3J2207K, reg. 2023) |
| CX3400-24U | 24x2.5G bt, 4xSFP+, one PSU-1100 | 5150 | 3 wks |   |
| CX3400-24X | 16x1G PoE+ / 8x5G bt, 4xSFP+, one PSU-600 | 4480 | 3 wks | Second PSU-600 ordered separately |
| CX3400-48X | 40x1G PoE+ / 8x5G bt, 4xSFP+, one PSU-1100 | 6720 | 3 wks | Second PSU-1100 ordered separately |
| PSU-600 | 600W AC supply, CX3400-24X | 495 | Stock |   |
| PSU-1100 | 1100W AC supply, CX3400-24U/48X | 690 | Stock |   |
| Calder wireless |   |   |   |   |
| AP640 | Indoor Wi-Fi 6 2x2+4x4, int. antennas | 545 | 1 wk |   |
| AP730 | Indoor Wi-Fi 7 tri-radio, int. antennas | 915 | 2 wks |   |
| AP670E | Hardened Wi-Fi 6, ext. antennas | 1095 | 8 wks | Factory backorder, firm 8 wks |
| AP735E | Hardened Wi-Fi 7 tri-radio, ext. antennas | 1690 | 4 wks | Needs bt power for all radios |
| ANT-P | Antenna kit, 60 deg patch, -40C (one AP) | 165 | Stock | AP670E / AP735E |
| ANT-O | Antenna kit, omni set, -40C (one AP) | 120 | Stock | AP670E / AP735E |
| Calder optics |   |   |   |   |
| SFP-10G-SR | 10GBASE-SR | 195 | Stock |   |
| SFP-10G-LRM | 10GBASE-LRM | 340 | 1 wk |   |
| SFP-10G-LR | 10GBASE-LR | 420 | Stock |   |
| SFP-1G-SX | 1000BASE-SX | 90 | Stock |   |
| SFP-1G-LX | 1000BASE-LX | 160 | Stock |   |
| DAC-10G-1M | SFP+ direct attach, 1 m | 75 | Stock |   |
| Northforge industrial |   |   |   |   |
| HS-2028 | 28-port hardened, 20 PoE (4 bt), 4xSFP+, no supply | 5640 | 5-6 wks | Order with HPS supply |
| HS-2012 | 12-port hardened, 8 PoE+, 4xSFP, no supply | 2690 | 2 wks |   |
| HS-1624P | 24-port PoE+ hardened - CLOSEOUT, 2 left | 3250 | Stock | End of sale March 2026. As is, no returns |
| HPS-240 | 54V 240W supply, rail or wall mount, cord included | 245 | Stock |   |
| HPS-480 | 54V 480W supply, rail or wall mount, cord included | 385 | Stock |   |
| HSFP-1G-SX | 1000BASE-SX, -40 to 85C | 145 | Stock |   |
| HSFP-1G-LX | 1000BASE-LX, -40 to 85C | 235 | Stock |   |
| HSFP-10G-SR | 10GBASE-SR, -40 to 85C | 290 | 2 wks |   |
| HSFP-10G-LRM | 10GBASE-LRM, -40 to 85C | 465 | 3 wks |   |
| Cords and misc |   |   |   |   |
| MCP-625-SCLC-2M | Mode conditioning cord, 62.5/125, SC-LC duplex, 2 m | 62 | 1 wk |   |
| PC-OM1-SCLC-3M | Patch cord, 62.5/125, SC-LC duplex, 3 m | 18 | Stock |   |
| PC-OM3-LCLC-3M | Patch cord, 50/125 OM3, LC-LC duplex, 3 m | 16 | Stock |   |
| PC-OS2-LCLC-3M | Patch cord, 9/125 OS2, LC-LC duplex, 3 m | 15 | Stock |   |
| PC-6A-1M | Copper patch, Cat6A, 1 m | 5 | Stock |   |
| INJ-BT60 | 60W bt injector, single port | 89 | Stock |   |
| Freight included on orders over \$5,000. |   |   |   |   |
| Maine sales tax 5.5% not included. |   |   |   |   |
| Calder: limited lifetime hardware warranty with next-business-day ship; firmware and security updates included while the product is supported. No subscription. |   |   |   |   |
| Northforge: five-year warranty; firmware and security updates included while the product is supported. |   |   |   |   |
| Stock items ship same week, subject to prior sale. Returns within 30 days, unopened, except closeout. |   |   |   |   |

## 11\_Back\_Cove\_Systems\_price\_list.pdf

[Open the file](inputs/11_Back_Cove_Systems_price_list.pdf) · PDF, 36 KB

```
BACK COVE SYSTEMS   |   Networking and power, Portland, ME
Price list BC-3390   |   7 October 2026   |   Good through 6 November 2026
Page 1
Price list BC-3390
For: Nicholas Vasquez, Stroudwater Cold Storage Co. Per your request, unit pricing on the Calder and Northforge items. Tell us quantities and we will
write it up. Flat freight charge of $185 per order, any size. Maine sales tax of 5.5% on equipment is extra.
Part no.
Description
Unit price
Lead time
Calder switches
CX3200-24P
24x1G PoE+ 370W, 4xSFP+
$2,520.00
Stock
CX3200-48P
48x1G PoE+ 740W, 4xSFP+
$4,140.00
Stock
CX3400-24U
24x2.5G bt, 4xSFP+, one PSU-1100
$5,390.00
4 wks
CX3400-24X
16x1G PoE+ / 8x5G bt, 4xSFP+, one PSU-600
$4,690.00
3 wks
CX3400-48X
40x1G PoE+ / 8x5G bt, 4xSFP+, one PSU-1100
$7,010.00
4 wks
PSU-600
600W AC supply, CX3400-24X
$520.00
Stock
PSU-1100
1100W AC supply, CX3400-24U/48X
$725.00
2 wks
Calder wireless
AP640
Indoor Wi-Fi 6 2x2+4x4, int. antennas
$565.00
Stock
AP730
Indoor Wi-Fi 7 tri-radio, int. antennas
$950.00
Stock
AP670E
Hardened Wi-Fi 6, ext. antennas
$1,165.00
2 wks
AP735E
Hardened Wi-Fi 7 tri-radio, ext. antennas
$1,760.00
3 wks
ANT-P
Antenna kit, 60 deg patch, -40C (one AP)
$170.00
Stock
ANT-O
Antenna kit, omni set, -40C (one AP)
$125.00
Stock
Calder optics
SFP-10G-SR
10GBASE-SR
$205.00
Stock
SFP-10G-LRM
10GBASE-LRM
$355.00
1 wk
SFP-10G-LR
10GBASE-LR
$440.00
Stock
SFP-1G-SX
1000BASE-SX
$95.00
Stock
SFP-1G-LX
1000BASE-LX
$170.00
Stock
DAC-10G-1M
SFP+ direct attach, 1 m
$80.00
Stock
Northforge industrial
HS-2028
28-port hardened, 20 PoE (4 bt), 4xSFP+, no supply
$5,890.00
4 wks
HS-2012
12-port hardened, 8 PoE+, 4xSFP, no supply
$2,810.00
3 wks
HPS-240
54V 240W supply, rail or wall mount, cord included
$255.00
Stock
HPS-480
54V 480W supply, rail or wall mount, cord included
$400.00
1 wk
HSFP-1G-SX
1000BASE-SX, -40 to 85C
$150.00
Stock
HSFP-1G-LX
1000BASE-LX, -40 to 85C
$245.00
Stock
HSFP-10G-SR
10GBASE-SR, -40 to 85C
$300.00
2 wks
HSFP-10G-LRM
10GBASE-LRM, -40 to 85C
$480.00
3 wks
Cords and misc
MCP-625-SCLC-2M
Mode conditioning cord, 62.5/125, SC-LC duplex, 2 m
$66.00
1 wk
PC-OM1-SCLC-3M
Patch cord, 62.5/125, SC-LC duplex, 3 m
$19.00
Stock
PC-OM3-LCLC-3M
Patch cord, 50/125 OM3, LC-LC duplex, 3 m
$17.00
Stock
PC-OS2-LCLC-3M
Patch cord, 9/125 OS2, LC-LC duplex, 3 m
$16.00
Stock
PC-6A-1M
Copper patch, Cat6A, 1 m
$5.50
Stock
INJ-BT60
60W bt injector, single port
$92.00
Stock
Lead times run from receipt of purchase order. Stock shown as of the date above. AP670E: 20 on an inbound shipment, not yet allocated. Manufacturers' warranties pass through to the
buyer. Unopened returns accepted within 15 days, 15% restocking.
```

## 12\_FW\_network\_refresh\_what\_do\_you\_need.eml

[Open the file](inputs/12_FW_network_refresh_what_do_you_need.eml) · email, 5 KB

```
From: Nicholas Vasquez <nvasquez@stroudwatercoldstorage.com>
To: Brittany Andrews <bandrews@stroudwatercoldstorage.com>
Date: Mon, 12 Oct 2026 16:52:08 -0400
Subject: Fwd: Network refresh - what do you need from it?

Everyone's answers below. Also, Sebago gave me these over the phone for anything we need done, good through year end:

  New or rerouted Cat6A drop in Building 2, tested     $465 each
  Hang an AP in a freezer, old one taken down          $190 each
  Hang an AP on a dock, old one taken down             $120 each
  Lift rental, shutdown weekend                        $640 flat
  Clean and retest the fiber after cutover             $350 flat
  New 12-strand single-mode, MDF to IDF-B, in the
    empty innerduct, terminated and tested           $8,900

The single-mode couldn't happen before late January. They're booked. No tax on their labor. We'll hang the three office ones ourselves.

Nick

---------- Forwarded message ----------
From: Shirley Coleman <scoleman@stroudwatercoldstorage.com>
Date: Fri, Oct 9, 2026 at 2:14 PM
Subject: RE: Network refresh - what do you need from it?
To: Nicholas Vasquez <nvasquez@stroudwatercoldstorage.com>

Nick,

The board approved $50,000 in 2026 capital. That has to cover everything: equipment, freight, sales tax (5.5%, we are not exempt), outside labor, and five years of any licenses or support, paid up front. I can't carry any of it into 2027, and there is no second request this year. If a later phase makes sense I can put it in the 2027 capital plan, which goes to the board in February.

Please have the comparison show five years, not just the purchase price.

Shirley Coleman
Controller

---------- Forwarded message ----------
From: Layla Gomez <lgomez@stroudwatercoldstorage.com>
Date: Thu, Oct 8, 2026 at 10:31 AM
Subject: RE: Network refresh - what do you need from it?
To: Nicholas Vasquez <nvasquez@stroudwatercoldstorage.com>

Hi Nick,

From the cyber policy renewal, effective January 1, 2027. These are the parts that touch network equipment, copied as written:

  4.1  No switch, router, firewall or wireless access point in service shall be past the manufacturer's end of security updates.
  4.2  Network ports outside locked offices shall require device authentication (802.1X or MAC authentication).
  4.3  Refrigeration and life-safety systems shall be on a separate network segment with access lists or a firewall between it and other segments.
  4.4  Administrator access to network equipment shall use individual logins checked against a central directory, over encrypted protocols.
  4.5  Network equipment shall send logs to a central collector, kept 12 months.

I sign the attestation the week of December 14, but it speaks as of January 1. 4.1 is the one they told me they will ask for proof on.

Layla
Compliance and Safety

---------- Forwarded message ----------
From: Harold Greene <hgreene@stroudwatercoldstorage.com>
Date: Wed, Oct 7, 2026 at 6:48 AM
Subject: Re: Network refresh - what do you need from it?
To: Nicholas Vasquez <nvasquez@stroudwatercoldstorage.com>

Nick,

Gallery cabinet stays shut. It's gasketed because of the oil mist and because we hose that floor down every week. No vents, no fan holes.

Rack controller 1 and the ammonia panel only talk 10 meg half duplex. So does the truck scale, Earl tells me. Last time somebody put a new switch in they sat dark until we put the old one back. I need them up. No money for new controllers before 2028.

I can give you the gallery for two hours any Sunday morning. I'd just want to know the week before.

Harold
Refrigeration

---------- Forwarded message ----------
From: Earl Lockhart <elockhart@stroudwatercoldstorage.com>
Date: Tue, Oct 6, 2026 at 5:22 PM
Subject: Re: Network refresh - what do you need from it?
To: Nicholas Vasquez <nvasquez@stroudwatercoldstorage.com>

Both freezers are empty and warmed up for the defrost from 6 AM Friday Nov 27 to 6 PM Sunday Nov 29. That's the only time you can put a lift in those aisles until next November. Whatever is going up in there has to be here by Wednesday the 25th at noon, because receiving is closed after that. Docks you can do any night.

What I need is the guns staying on. They drop going between the dock and the freezer, and way down the far end of Freezer 1. Guys are keying pallets in by hand.

The injectors on the yard cameras die every winter. I had no picture on the rail siding for most of February.

Earl
```
