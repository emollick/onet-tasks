# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Exhibit\_B\_Requirements\_rev3.docx

[Open the file](inputs/01_Exhibit_B_Requirements_rev3.docx) · Word document, 39 KB

Antelope Draw Water Conservancy District, Hudson, Colorado  
Exhibit B, revision 3, January 8, 2026. Prepared by Frances Espinoza and David Walsh.

The District delivers water to 1,480 shareholder accounts over 22 ride routes. Every item numbered R is a requirement. Items numbered S are wanted if the money reaches.

#### The whole system

| **No.** | **Requirement**                                                                                                                                                                                                                                                                                            |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-01    | One system with three parts: a field app for the ditch riders, a shareholder portal on our website, and a dispatch board. All three read and write the same records. It replaces RideLog.                                                                                                                  |
| R-02    | The new system goes into service October 1, 2026, at the end of the irrigation season. RideLog is switched off that day.                                                                                                                                                                                   |
| R-03    | Use the tablets we own (inventory, file 03). The Board struck the \$31,000 tablet line from the 2026 budget. Each rider, and each of the four desks, keeps one tablet. Tablets are not shared between routes.                                                                                              |
| R-04    | Everything runs in a web browser. Nothing is downloaded from an app store, and the District does not want device management software. Michael Little and the Board were firm on this after the 2022 phone app.                                                                                             |
| R-05    | Hosting, support life, licences and sign-in follow District Policy 7.4 (file 06).                                                                                                                                                                                                                          |
| R-06    | After handover Tammy Chavez looks after the system by herself, with Kestrel on call. She should be able to apply updates and make small changes.                                                                                                                                                           |
| R-07    | Accessibility. The portal and the staff screens should meet WCAG 2.1 AA. This can be done in a second phase, planned for spring 2027. Natalie Murphy advises that the federal web rule under ADA Title II does not reach special districts until April 26, 2027, so it need not hold up the first release. |

#### Field app

| **No.** | **Requirement**                                                                                                                                                                                                                                                               |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-08    | Works for a full trip with no signal at all. The longest trip on each route is in the ride routes file (file 04). Riders open the app, see the map, look up the last reading and make new records with no connection.                                                         |
| R-09    | Logger readings. On every route that has Stillwell LT-300 loggers the rider stands at the logger, taps a button in the app and the readings go onto the record over Bluetooth. No typing. Three of the five delivery disputes we had in 2024 came down to a mistyped reading. |
| R-10    | Map of the ditch, structures and section lines, with the rider's position, available with no signal.                                                                                                                                                                          |
| R-11    | Photos are kept exactly as the camera took them. No shrinking or re-saving. They have been used as evidence in two change-of-use cases. Our average is 4.6 MB a photo.                                                                                                        |
| R-12    | Each tablet has room for the map pack of its route plus twice the photos from that route's longest trip. Readings take up next to nothing and can be left out of the sum.                                                                                                     |
| R-13    | When a tablet gets signal again, waiting records and photos are sent by themselves. The rider should not have to open the app or remember to do anything.                                                                                                                     |
| R-14    | Nothing is lost. A record made on a tablet is still there if the battery dies, if the sign-in has run out, or if the tablet sits in the truck for three weeks before it sees a network.                                                                                       |

#### Shareholder portal and dispatch board

| **No.** | **Requirement**                                                                                                                                                                  |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-15    | Shareholders place water orders, see their balance and see deliveries to date.                                                                                                   |
| R-16    | The public pages work properly on the browsers behind at least 97 of every 100 sessions in the 2025 export (file 05). Count the export as it stands, all rows.                   |
| R-17    | Monthly delivery statement for each shareholder as a PDF they can open on the portal, save and print.                                                                            |
| R-18    | The dispatch board runs in the browser on PC-07 in the Station 2 control house. That PC stays exactly as it is through 2028 because the gate control software is licensed to it. |
| R-19    | Monthly diversion file for the State, CSV, same layout as RideLog sends now.                                                                                                     |

#### Cost

| **No.** | **Requirement**                                                                                                                                                                                                                                               |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-20    | No more than \$343,000 over the first five years of service, October 2026 through September 2031 (Resolution 2025-19). This covers everything: the build, any equipment, hosting, subscriptions and upkeep at Kestrel's rates, no matter who does the upkeep. |

#### Wanted if the money reaches

Listed in the order the riders and the Board ranked them, most wanted first.

| **No.** | **Item**                                                  |
|---------|-----------------------------------------------------------|
| S-1     | Text message to the shareholder when a water order is set |
| S-2     | Spanish version of the shareholder portal                 |
| S-3     | Live gauge charts for shareholders                        |
| S-4     | Mark-up on photos (arrow, circle, short note)             |
| S-5     | Voice notes attached to a ride record                     |

#### Revision notes

Rev 2 (Nov 19, 2025): R-12 added after the August "storage full" calls. Rev 3 (Jan 8, 2026): R-07 reworded, R-20 amount set by resolution, S list ranked.

## 02\_Exhibit\_C\_Selection\_Schedule\_BLANK.xlsx

[Open the file](inputs/02_Exhibit_C_Selection_Schedule_BLANK.xlsx) · Excel workbook, 6 KB

**Sheet: Exhibit C**

| Exhibit C: Technology selection schedule |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Antelope Draw Water Conservancy District. Project 2026-03, replacement of RideLog. |   |   |   |   |   |   |   |   |
| One selection per line. Give the exact version to be installed. Write "none published" where a product has no end date. |   |   |   |   |   |   |   |   |
| Item | What is being selected | Selected product | Version | Licence | Security fixes end (published date) | Oldest District device or browser it must run on | Why this one | Runner-up, and why not |
| 1 | Language for the browser side |   |   |   |   |   |   |   |
| 2 | User interface framework |   |   |   |   |   |   |   |
| 3 | Build tool, and the oldest browsers it is set to build for |   |   |   |   |   |   |   |
| 4 | Styles and screen components |   |   |   |   |   |   |   |
| 5 | Storage on the tablet |   |   |   |   |   |   |   |
| 6 | Opening and running with no signal |   |   |   |   |   |   |   |
| 7 | Sending waiting records and photos |   |   |   |   |   |   |   |
| 8 | Connection to the LT-300 logger |   |   |   |   |   |   |   |
| 9 | Map display |   |   |   |   |   |   |   |
| 10 | Map data and file format |   |   |   |   |   |   |   |
| 11 | Server language |   |   |   |   |   |   |   |
| 12 | Server framework |   |   |   |   |   |   |   |
| 13 | Database |   |   |   |   |   |   |   |
| 14 | Server operating system |   |   |   |   |   |   |   |
| 15 | Sign-in, staff and shareholders |   |   |   |   |   |   |   |
| 16 | Statement PDF |   |   |   |   |   |   |   |
| 17 | Charts on the dispatch board |   |   |   |   |   |   |   |
| 18 | Automated tests, including accessibility |   |   |   |   |   |   |   |
| 19 | Interface design tool |   |   |   |   |   |   |   |
| 20 | Error log and uptime check |   |   |   |   |   |   |   |

## 03\_Tablet\_and\_PC\_Inventory\_Dec2025.xlsx

[Open the file](inputs/03_Tablet_and_PC_Inventory_Dec2025.xlsx) · Excel workbook, 8 KB

**Sheet: Tablets**

| Tablet inventory |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Checked December 8 to 19, 2025, T. Chavez. Every tablet was updated to the newest system and browser it would take. |   |   |   |   |   |   |   |   |
| Free space is what is left for an app after a factory reset, updates and nothing else installed. |   |   |   |   |   |   |   |   |
| Asset tag | Model | System | Browser | Storage (GB) | Free space (GB) | Assigned to | Status | Remarks |
| T-01 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 143 | 64 | 44.1 | BC-01 | In use |   |
| T-02 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 143 | 64 | 43.7 | CR-01 | In use |   |
| T-03 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 142 | 64 | 44 | AD-01 | In use | screen protector lifting |
| T-04 | Apple iPad 6th gen (A1893) | iPadOS 17.7.10 | Safari 17.6 | 32 | 18.9 | HM-04 | In use | Otter case |
| T-05 | Samsung Galaxy Tab A7 Lite (SM-T220) | Android 14 | Chrome 143 | 32 | 15.2 | AD-03 | In use | microSD slot, empty |
| T-06 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 | 4.4 | BC-04 | In use | microSD slot, empty |
| T-07 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 143 | 64 | 43.2 | Dispatch desk, Hudson | In use | on desk stand, keyboard |
| T-08 | Samsung Galaxy Tab A7 Lite (SM-T220) | Android 14 | Chrome 143 | 32 | 14.8 | HM-03 | In use | microSD slot, empty |
| T-09 | Apple iPad mini 4 (A1538) | iPadOS 15.8.5 | Safari 15.6 | 64 | 47.5 | PR-04 | In use |   |
| T-10 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 | 4.1 | AD-04 | In use | microSD slot, empty |
| T-11 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 | 3.9 | AD-05 | In use | microSD slot, empty. Rider reports "storage full" twice in Aug |
| T-12 | Apple iPad mini 4 (A1538) | iPadOS 15.8.5 | Safari 15.6 | 64 | 48 | CR-03 | In use |   |
| T-13 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 143 | 64 | 43.9 | HM-01 | In use |   |
| T-14 | Apple iPad 5th gen (A1822) | iPadOS 16.7.12 | Safari 16.6 | 32 | 17.4 | BC-02 | In use | Chrome also installed (rider) |
| T-15 | Samsung Galaxy Tab A 8.0 2019 (SM-T290) | Android 11 | Chrome 143 | 32 | 17.6 | PR-02 | In use | microSD slot, empty |
| T-16 | Apple iPad mini 4 (A1538) | iPadOS 15.8.4 | Safari 15.6 | 64 | 46.8 | CR-05 | In use | home button sticks |
| T-17 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 | 3.6 | Shop and parts counter | In use | parts look-up only |
| T-18 | Apple iPad 5th gen (A1822) | iPadOS 16.7.12 | Safari 16.6 | 32 | 17.1 | PR-01 | In use |   |
| T-19 | Apple iPad 5th gen (A1822) | iPadOS 16.7.11 | Safari 16.6 | 32 | 16.8 | CR-02 | In use |   |
| T-20 | Apple iPad 5th gen (A1822) | iPadOS 16.7.12 | Safari 16.6 | 32 | 17.3 | PR-03 | In use |   |
| T-21 | Apple iPad 7th gen (A2197) | iPadOS 18.7.2 | Safari 18.7 | 32 | 15.9 | AD-02 | In use |   |
| T-22 | Apple iPad 6th gen (A1893) | iPadOS 17.7.10 | Safari 17.6 | 32 | 18.5 | HM-02 | In use |   |
| T-23 | Apple iPad 9th gen (A2602) | iPadOS 26.1 | Safari 26.1 | 64 | 41.3 | Front counter, shareholder services | In use | front counter, locked to stand |
| T-24 | Apple iPad 5th gen (A1822) | iPadOS 16.7.12 | Safari 16.6 | 32 | 17.2 | BC-03 | In use |   |
| T-25 | Apple iPad mini 4 (A1538) | iPadOS 15.8.5 | Safari 15.6 | 64 | 47.9 | CR-04 | In use | battery about 6 h |
| T-26 | Apple iPad 6th gen (A1893) | iPadOS 17.7.10 | Safari 17.6 | 32 | 18.8 | Station 2 control house | In use |   |
| T-27 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 139 | 64 |   |   | Out of service | battery swollen 9/2025, not worth repair, recycle |
| T-28 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 |   |   | Missing | last seen Kettle headgate 7/14/2025, presumed in the ditch |
| T-29 | Apple iPad mini 4 (A1538) | iPadOS 15.8.3 | Safari 15.6 | 64 |   |   | Out of service | run over |

**Sheet: PCs**

| PC inventory |   |   |   |   |   |
|---|---|---|---|---|---|
| Checked December 19, 2025, T. Chavez. |   |   |   |   |   |
| Asset tag | Model | System | Browser | Used by | Remarks |
| PC-01 | Dell OptiPlex 7010 | Windows 11 24H2 | Edge 143, Chrome 143 | F. Espinoza |   |
| PC-02 | Dell OptiPlex 7010 | Windows 11 24H2 | Edge 143 | D. Walsh |   |
| PC-03 | Lenovo ThinkCentre M70q | Windows 11 24H2 | Edge 143, Firefox 146 | T. Chavez |   |
| PC-04 | Lenovo ThinkCentre M70q | Windows 11 24H2 | Edge 143 | Accounts |   |
| PC-05 | Dell Latitude 5440 | Windows 11 24H2 | Edge 143, Chrome 143 | Board room |   |
| PC-06 | Dell OptiPlex 3080 | Windows 11 23H2 | Edge 142 | Front counter |   |
| PC-07 | Advantech ARK-3500 panel PC | Windows 7 SP1 Embedded | Chrome 109 | Station 2 control house | Runs the gate control software. Do not update. |
| PC-08 | Dell Latitude 5440 | Windows 11 24H2 | Edge 143 | Pool laptop |   |

## 04\_Ride\_Routes\_2025.xlsx

[Open the file](inputs/04_Ride_Routes_2025.xlsx) · Excel workbook, 7 KB

**Sheet: Routes**

| Ride routes, 2025 season |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| D. Walsh, Operations. Structures are visited once every day of the trip and each gets its full set of photos. |   |   |   |   |   |   |   |   |
| Longest trip is the number of days between leaving signal and getting it back. The 1-day routes have signal at the yard each night. |   |   |   |   |   |   |   |   |
| Route | Name | Structures visited per day | Photos per structure per visit | Longest trip without signal (days) | LT-300 loggers on route | Trips per season | Tablet now on route | Remarks |
| AD-01 | Antelope Draw Main, upper | 36 | 4 | 5 | 4 | 6 | T-03 |   |
| AD-02 | Antelope Draw Main, lower | 31 | 4 | 4 | 3 | 7 | T-21 |   |
| AD-03 | Kettle Lateral | 12 | 3 | 1 | 0 | 58 | T-05 |   |
| AD-04 | Sandhill Lateral | 16 | 3 | 1 | 0 | 61 | T-10 |   |
| AD-05 | Horse Pasture Extension | 29 | 4 | 4 | 2 | 7 | T-11 | Pedro Burton |
| BC-01 | Box Canyon Feeder | 33 | 4 | 7 | 5 | 5 | T-01 | Pack in on horseback |
| BC-02 | Box Canyon Tunnel and Siphon | 22 | 4 | 5 | 3 | 6 | T-14 | Cabin at the siphon. No road Nov to Apr |
| BC-03 | Schramm Ditch | 14 | 3 | 1 | 0 | 55 | T-24 |   |
| BC-04 | Middle Schramm | 17 | 3 | 1 | 0 | 57 | T-06 |   |
| CR-01 | Coyote Run High Line | 40 | 4 | 6 | 6 | 5 | T-02 |   |
| CR-02 | Coyote Run Low Line | 27 | 4 | 4 | 2 | 7 | T-19 |   |
| CR-03 | Wiedeman Lateral | 13 | 3 | 1 | 0 | 62 | T-12 |   |
| CR-04 | Wiedeman East | 11 | 3 | 1 | 0 | 62 | T-25 |   |
| CR-05 | Gravel Pit Turnouts | 9 | 4 | 1 | 0 | 44 | T-16 | Betty Novak rides this with the pit inspection |
| HM-01 | Horsetail Reservoir Inlet | 24 | 4 | 8 | 4 | 4 | T-13 | Rider stays up at the reservoir |
| HM-02 | Horsetail Outlet and Spillway | 18 | 4 | 3 | 2 | 9 | T-22 |   |
| HM-03 | Old Mill Ditch | 15 | 3 | 1 | 0 | 59 | T-08 |   |
| HM-04 | Mile Post Nine | 35 | 4 | 6 | 3 | 5 | T-04 |   |
| PR-01 | Prairie Ridge North | 30 | 4 | 5 | 3 | 6 | T-18 |   |
| PR-02 | Prairie Ridge South | 16 | 4 | 3 | 2 | 9 | T-15 |   |
| PR-03 | County Line Waste Ditch | 12 | 3 | 1 | 0 | 52 | T-20 |   |
| PR-04 | Fenner Turnouts | 10 | 4 | 1 | 0 | 48 | T-09 | Cell booster on the Fenner barn |

## 04a\_map\_pack\_sizes.txt

[Open the file](inputs/04a_map_pack_sizes.txt) · text, 2 KB

```
Kestrel Basin Engineers, GIS share
Trial map packs for Antelope Draw, cut Dec 16, 2025 from USGS and County public data
One vector pack per route, zoom 8 to 16, ditch and structure layers included

J:\2026\AD-2603\gis\packs> dir

 Directory of J:\2026\AD-2603\gis\packs

12/16/2025  01:09 PM        811,939,563 AD-01.pmtiles
12/16/2025  01:14 PM        643,758,176 AD-02.pmtiles
12/16/2025  01:19 PM        141,014,002 AD-03.pmtiles
12/16/2025  01:24 PM        173,282,554 AD-04.pmtiles
12/16/2025  01:29 PM        587,650,631 AD-05.pmtiles
12/16/2025  01:34 PM      1,173,675,954 BC-01.pmtiles
12/16/2025  01:39 PM      1,046,161,913 BC-02.pmtiles
12/16/2025  01:44 PM        121,698,702 BC-03.pmtiles
12/16/2025  01:49 PM        137,983,452 BC-04.pmtiles
12/16/2025  01:54 PM      1,391,211,097 CR-01.pmtiles
12/16/2025  01:59 PM      1,121,660,816 CR-02.pmtiles
12/16/2025  01:04 PM        117,132,084 CR-03.pmtiles
12/16/2025  02:09 PM        108,825,127 CR-04.pmtiles
12/16/2025  02:14 PM         95,639,317 CR-05.pmtiles
12/16/2025  02:19 PM      1,267,690,122 HM-01.pmtiles
12/16/2025  02:24 PM        402,054,710 HM-02.pmtiles
12/16/2025  02:29 PM        131,038,485 HM-03.pmtiles
12/16/2025  02:34 PM        933,673,248 HM-04.pmtiles
12/16/2025  02:39 PM        866,852,353 PR-01.pmtiles
12/16/2025  02:44 PM        370,695,119 PR-02.pmtiles
12/16/2025  02:49 PM        128,177,814 PR-03.pmtiles
12/16/2025  02:54 PM        103,045,140 PR-04.pmtiles
              22 File(s)  11,874,860,379 bytes
```

## 05\_portal\_sessions\_2025.csv

[Open the file](inputs/05_portal_sessions_2025.csv) · CSV table, 37 KB

| Month | Operating system | OS version | Browser | Browser version | Device category | Sessions |
|---|---|---|---|---|---|---|
| 2025-01 | iOS | 18.2.1 | Safari | 18.2 | mobile | 281 |
| 2025-01 | Windows | 10 | Chrome | 132.0.6834.160 | desktop | 226 |
| 2025-01 | iOS | 18.1.1 | Safari | 18.1 | mobile | 132 |
| 2025-01 | Windows | 11 | Chrome | 132.0.6834.160 | desktop | 129 |
| 2025-01 | Android | 14 | Chrome | 132.0.6834.160 | mobile | 115 |
| 2025-01 | Android | 15 | Chrome | 132.0.6834.160 | mobile | 114 |
| 2025-01 | Windows | 10 | Chrome | 131.0.6778.265 | desktop | 110 |
| 2025-01 | Windows | 11 | Edge | 132.0.3117.66 | desktop | 89 |
| 2025-01 | iOS | 17.6.1 | Safari | 17.6 | mobile | 76 |
| 2025-01 | Android | 14 | Samsung Internet | 27.0 | mobile | 70 |
| 2025-01 | iOS | 18.2.1 | Safari (in-app) | (not set) | mobile | 66 |
| 2025-01 | Windows | 11 | Chrome | 131.0.6778.265 | desktop | 65 |
| 2025-01 | Windows | 10 | Edge | 132.0.3117.66 | desktop | 65 |
| 2025-01 | Android | 15 | Chrome | 131.0.6778.265 | mobile | 59 |
| 2025-01 | Macintosh | 10.15.7 | Chrome | 132.0.6834.160 | desktop | 57 |
| 2025-01 | Android | 14 | Chrome | 131.0.6778.265 | mobile | 54 |
| 2025-01 | Windows | 11 | Edge | 131.0.3017.65 | desktop | 52 |
| 2025-01 | Macintosh | 10.15.7 | Safari | 18.2 | desktop | 49 |
| 2025-01 | iOS | 18.2.1 | Chrome | 132.0.6834.160 | mobile | 48 |
| 2025-01 | Android | 13 | Chrome | 132.0.6834.160 | mobile | 42 |
| 2025-01 | Windows | 10 | Edge | 131.0.3017.65 | desktop | 41 |
| 2025-01 | Android | 14 | Android Webview | 132.0.6834.160 | mobile | 37 |
| 2025-01 | Windows | 10 | Firefox | 134.0 | desktop | 29 |
| 2025-01 | Macintosh | 10.15.7 | Chrome | 131.0.6778.265 | desktop | 27 |
| 2025-01 | iOS | 18.1.1 | Safari (in-app) | (not set) | mobile | 26 |
| 2025-01 | Windows | 11 | Firefox | 134.0 | desktop | 24 |
| 2025-01 | Android | 13 | Chrome | 131.0.6778.265 | mobile | 23 |
| 2025-01 | Android | 14 | Android Webview | 131.0.6778.265 | mobile | 23 |
| 2025-01 | iOS | 16.7.10 | Safari | 16.6 | mobile | 23 |
| 2025-01 | Chrome OS | 16181.61.0 | Chrome | 132.0.6834.160 | desktop | 22 |
| 2025-01 | iOS | 18.2.1 | Google App | 350.1 | mobile | 21 |
| 2025-01 | iOS | 18.1.1 | Chrome | 132.0.6834.160 | mobile | 21 |
| 2025-01 | Macintosh | 10.15.7 | Safari | 18.1 | desktop | 21 |
| 2025-01 | iOS | 15.8.3 | Chrome | 125.0.6422.145 | mobile | 21 |
| 2025-01 | Android | 12 | Chrome | 132.0.6834.160 | mobile | 18 |
| 2025-01 | Windows | 7 | Chrome | 109.0.5414.120 | desktop | 15 |
| 2025-01 | iOS | 17.6.1 | Safari (in-app) | (not set) | mobile | 15 |
| 2025-01 | Android | 9 | Chrome | 132.0.6834.160 | mobile | 13 |
| 2025-01 | iOS | 15.8.3 | Chrome | 126.0.6478.153 | mobile | 13 |
| 2025-01 | iOS | 16.3.1 | Chrome | 131.0.6778.154 | mobile | 12 |
| 2025-01 | iOS | 16.7.10 | Chrome | 132.0.6834.160 | mobile | 11 |
| 2025-01 | iOS | 15.8.3 | Safari (in-app) | (not set) | mobile | 11 |
| 2025-01 | Android | 12 | Chrome | 131.0.6778.265 | mobile | 10 |
| 2025-01 | iOS | 17.6.1 | Chrome | 132.0.6834.160 | mobile | 10 |
| 2025-01 | iOS | 15.8.3 | Safari | 15.6 | mobile | 10 |
| 2025-01 | Linux | (not set) | Chrome | 132.0.6834.160 | desktop | 10 |
| 2025-01 | iOS | 18.1.1 | Google App | 350.1 | mobile | 9 |
| 2025-01 | iOS | 15.8.3 | Google App | 319.0 | mobile | 7 |
| 2025-01 | Macintosh | 10.15.7 | Safari | 16.6 | desktop | 7 |
| 2025-01 | iOS | 17.6.1 | Google App | 350.1 | mobile | 6 |
| 2025-01 | iOS | 16.1.1 | Safari | 16.1 | mobile | 6 |
| 2025-01 | iOS | 16.1.1 | Chrome | 126.0.6478.153 | mobile | 6 |
| 2025-01 | iOS | 16.2 | Safari (in-app) | (not set) | mobile | 6 |
| 2025-01 | iOS | 12.5.7 | Safari | 12.1 | mobile | 6 |
| 2025-01 | Macintosh | 10.15.7 | Safari | 15.6 | desktop | 5 |
| 2025-01 | Windows | 7 | Firefox | 115.0 | desktop | 4 |
| 2025-01 | Android | 7.0 | Chrome | 119.0.6045.193 | mobile | 3 |
| 2025-01 | Android | 6.0.1 | Chrome | 106.0.5249.126 | mobile | 3 |
| 2025-01 | Android | 5.1.1 | Samsung Internet | 19.0 | tablet | 3 |

… (691 more rows in the original file)

## 06\_District\_Policies\_5.2\_and\_7.4.pdf

[Open the file](inputs/06_District_Policies_5.2_and_7.4.pdf) · PDF, 3 KB

```
Antelope Draw WCD Policy Manual, sections 5.2 and 7.4, amended October 14, 2025
Page 1
Antelope Draw Water Conservancy District
Policy Manual (extract)
Sections 5.2 and 7.4. Adopted March 11, 2021. Last amended October 14, 2025.
5.2 Small purchases
5.2.1 The General Manager may buy small tools and equipment without Board action, up to $2,500 in total in any fiscal
year. The purchase is charged to Operations and Maintenance and is reported to the Board at its next meeting. The fiscal
year is the calendar year.
5.2.2 A purchase may not be divided to keep it under the limit.
5.2.3 Above $2,500, Board approval comes first.
5.2.4 Contracts for professional services are approved by the Board.
7.4 Information systems
7.4.1 Where systems run. District systems run on the District's virtual servers at the County data center. District records
are stored in Colorado.
7.4.2 Continuity. The District must be able to keep a system running, with all of its records, if an outside vendor raises its
price, changes its terms or closes. A system may not depend on a hosted service to work. Sign-in through the District's own
Microsoft 365 account is the one exception, and text message delivery may be bought as a service.
7.4.3 Support life. Server operating systems, language runtimes, databases and server frameworks must have a published
end date for security fixes that falls at least 18 months after the day the system goes into service. The date used is the one
published by the project or company that makes the product. Fixes carried back by somebody else do not count.
Browser-side products follow the same rule where their maker publishes an end date. A library or tool whose maker
publishes no end date may be used if it had a release in the last 12 months and no end has been announced.
7.4.4 Licences. Code that is part of the application, or is sent to a user's browser, must be under a licence that lets the
District run, change and pass on the application free of charge. GPL, AGPL and SSPL code is not accepted in the
application. LGPL and MPL libraries are accepted if used unchanged. Products that need a paid licence, a key, or a fee by
seat, developer or use are not accepted. Operating systems, database servers and browsers are outside this rule.
7.4.5 Staff sign-in. Staff sign in with their Microsoft 365 account and a second factor. No sign-in lasts longer than 24
hours. Shareholders have their own accounts and are not given Microsoft 365 accounts.
7.4.6 Records. Delivery records and photos are kept for at least ten years.
7.4.7 Control systems. Computers that run gate controls are not updated without the written agreement of the control
software vendor.
```

## 07\_Lark\_Bunting\_Digital\_Proposal\_LB-1147.pdf

[Open the file](inputs/07_Lark_Bunting_Digital_Proposal_LB-1147.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Lark Bunting Digital, Fort Collins, Colorado. LB-1147
Page 1
Lark Bunting Digital
A modern platform for Antelope Draw
Proposal LB-1147, November 24, 2025. Prepared for Frances Espinoza, General Manager. Prepared by
Svetlana Boudreaux, Principal. Valid 90 days.
What we propose
One codebase for riders, shareholders and dispatch, built on tools used by some of the largest sites in the
world and hosted for you on Lark Cloud. Your staff never patch a server again. The riders keep the tablets they
have.
Technology
Part
Our selection
Why
Language and
framework
TypeScript, React 19 and Next.js 16
Largest talent pool. Pages are rendered on the server
for speed.
Styles
Tailwind CSS 4
Fast to build, small files. Covers all modern browsers.
Records and sync
Cloud Firestore with offline persistence
turned on
Records made with no signal are saved on the tablet
and sync by themselves.
Photos
Cloud Storage for Firebase
Uploaded straight from the field app.
Map
Mapbox GL JS 3, satellite and streets
Best looking map on the market. A service worker
keeps the tiles for use with no signal. Usage stays
inside the free tier.
LT-300 loggers
Web Bluetooth
On the Android tablets it works today. On the iPads,
riders use Chrome in place of Safari, since Chrome
supports Web Bluetooth. Free, five minutes a tablet.
Charts
Highcharts
Covered by our agency licence.
Statements
HTML page with a Save as PDF button
Sign-in
Firebase Authentication with Microsoft
and email sign-in
One sign-in service for everyone.
Design
Figma
Shared link for the District to review.
Browsers
We support current browsers. Your own 2025 portal export to date shows more than 97% of sessions on
Chrome 111, Safari 16.4 or Firefox 128 and newer, so no special work is needed for older ones.
Price
Item
Price
Five years
Design and build, fixed price
$198,000 once
$198,000
Lark Cloud platform
$390 a month
$23,400
Photo storage
$0.18 per GB per month (note 2)
$14,148
Active users
150 included (note 1)
$0
Total
$235,548
Optional: WCAG 2.1 AA audit and corrections, $24,500 once.

--- page 2 of 2 ---
Lark Bunting Digital, Fort Collins, Colorado. LB-1147
Page 2
Note 1. An active user is any person who signs in at least once in a calendar month. Above 150 active users in a month, each further active
user is $5.25 for that month.
Note 2. Storage is charged on the photos held. For each service year we bill twelve months at the amount held at the end of that year. The
figure shown is for the 1,310 GB you hold today.
Note 3. Prices are fixed for five years. Platform and usage charges start at go-live. On cancellation, records are exported as JSON within 60
days.
Timetable
Contract in February 2026, riders testing in July, go-live October 1, 2026.
```

## 08\_Kestrel\_Estimating\_Sheet\_AD-2603.xlsx

[Open the file](inputs/08_Kestrel_Estimating_Sheet_AD-2603.xlsx) · Excel workbook, 11 KB

**Sheet: Rates and method**

| AD-2603 Antelope Draw: rates and method |   |   |
|---|---|---|
| Build rate, all staff | 148 | \$ per hour, 2026 |
| Contingency on build | 0.1 | added to build cost, not to upkeep |
| Upkeep rate, service year 1 | 118 | \$ per hour, October 2026 to September 2027 |
| Rise in upkeep rate | 0.03 | each service year after the first |
| Service years | 5 | October 2026 to September 2031 |
| Method |   |   |
| Five-year cost = build hours x build rate x 1.10, plus five years of upkeep hours at the rising rate, plus hosting, equipment and outside charges. |   |   |
| All build is billed before go-live. No discounting. County hosting and outside charges are held flat. |   |   |
| Pick one option for each Exhibit C item and add the fixed work. Slot 8 options marked "on top of" are added to the one named. |   |   |
| Product names are given without versions. Versions are the selector's job. |   |   |
| P. Perez, January 12, 2026 |   |   |

**Sheet: Options**

| Hours by selection |   |   |   |   |
|---|---|---|---|---|
| Item numbers follow Exhibit C. Items 11 and 12 are estimated together under 12. |   |   |   |   |
| Exhibit C item | Option | Build hours | Upkeep hours a year | Remarks |
| 1 | TypeScript | 0 | 0 | Included in screen hours |
| 1 | JavaScript | 0 | 6 | More time tracing faults later |
| 2 | Vue | 0 | 12 | We have nine Vue jobs behind us |
| 2 | React | 18 | 16 |   |
| 2 | Svelte | 30 | 16 | First job on it for us |
| 2 | Angular | 44 | 30 |   |
| 2 | Next.js (React) | 38 | 28 | Needs its own Node service running |
| 3 | Vite | 0 | 0 | Set-up is in slot 2 |
| 3 | webpack | 14 | 6 |   |
| 4 | Bootstrap | 40 | 4 |   |
| 4 | Tailwind CSS | 52 | 4 | Any version, we build the components |
| 4 | Own CSS, no library | 86 | 8 |   |
| 5 | IndexedDB with a small wrapper library | 48 | 4 |   |
| 5 | SQLite compiled to WebAssembly | 96 | 10 |   |
| 5 | PouchDB | 58 | 6 | Goes with CouchDB in slot 7 |
| 6 | Workbox | 28 | 4 |   |
| 6 | Hand-written service worker | 56 | 8 |   |
| 7 | Own send queue, resumable photo upload | 92 | 8 |   |
| 7 | CouchDB replication | 128 | 18 | Second database to run |
| 7 | Hosted sync service | 60 | 6 | Plus the vendor's charges |
| 8 | Web Bluetooth | 54 | 6 | Includes a week in the field with two loggers |
| 8 | Capacitor shell for iPads, on top of Web Bluetooth | 164 | 48 | Plus Apple developer program \$99 a year and device management \$4 per tablet per month, 14 iPads |
| 8 | Typed entry screen only | 10 | 1 |   |
| 9 | MapLibre GL JS | 44 | 4 |   |
| 9 | Leaflet | 34 | 3 |   |
| 9 | OpenLayers | 50 | 4 |   |
| 9 | Mapbox GL JS | 40 | 4 | Plus the vendor's charges, if any |
| 10 | Own map packs cut from public data | 42 | 6 | 22 packs, recut yearly |
| 10 | Vendor tile service | 16 | 3 | Plus the vendor's charges, if any |
| 12 | PHP with Laravel | 96 | 14 | Covers slot 11 as well |
| 12 | PHP with Symfony | 122 | 16 | Covers slot 11 as well. Includes 12 h bringing T. Chavez up to speed |
| 12 | Python with Django | 130 | 24 | Covers slot 11 as well |
| 12 | C# with ASP.NET Core | 140 | 26 | Covers slot 11 as well |
| 12 | Node with NestJS or Express | 132 | 26 | Covers slot 11 as well |
| 13 | MySQL | 16 | 3 | Straight carry-over from RideLog |
| 13 | MariaDB | 20 | 3 |   |
| 13 | PostgreSQL | 34 | 3 | Convert tables and reports |
| 14 | Ubuntu LTS server set-up | 10 | 6 |   |
| 15 | Microsoft Entra ID for staff, own accounts for shareholders | 48 | 4 |   |
| 15 | Third-party sign-in service | 30 | 4 | Plus the vendor's charges |
| 16 | PHP PDF library | 26 | 2 |   |
| 16 | Headless Chromium printing an HTML statement | 34 | 4 |   |
| 16 | WeasyPrint | 36 | 4 |   |
| 17 | Open-source chart library | 18 | 2 |   |
| 17 | Highcharts | 16 | 2 | Plus licence |
| 18 | Playwright with axe checks | 44 | 8 |   |
| 18 | Cypress with axe checks | 48 | 8 |   |
| 19 | Any design tool | 0 | 0 | Seats are our cost during the build |
| 20 | Self-hosted error log and uptime check | 12 | 2 |   |
| 20 | Hosted error monitoring | 6 | 1 | Plus the vendor's charges |

**Sheet: Fixed work**

| Work that is the same whatever is selected |   |   |   |
|---|---|---|---|
| A-1 and A-2 are alternatives. |   |   |   |
| Ref | Work | Build hours | Upkeep hours a year |
| F-1 | Project management and meetings | 96 | 0 |
| F-2 | Field app screens (14) | 188 | 0 |
| F-3 | Shareholder portal screens (9) | 132 | 0 |
| F-4 | Dispatch board | 74 | 0 |
| F-5 | Move RideLog records and photos, 2017 to date | 62 | 0 |
| F-6 | Monthly State diversion file | 18 | 2 |
| F-7 | Training and handover | 36 | 0 |
| F-8 | Yearly security patching and small fixes | 0 | 24 |
| A-1 | WCAG 2.1 AA, if built in from the first release | 72 | 8 |
| A-2 | WCAG 2.1 AA, if added after release | 196 | 8 |

**Sheet: S items**

| Optional items from Exhibit B |   |   |   |   |
|---|---|---|---|---|
| Ref | Item | Build hours | Upkeep hours a year | Outside charges a year (\$) |
| S-1 | Text message when a water order is set | 46 | 6 | 420 |
| S-2 | Spanish version of the shareholder portal | 38 | 5 | 0 |
| S-3 | Live gauge charts for shareholders | 92 | 12 | 0 |
| S-4 | Mark-up on photos | 24 | 2 | 0 |
| S-5 | Voice notes on a ride record | 30 | 3 | 0 |

## 09\_Stillwell\_LT-300\_Data\_Sheet.pdf

[Open the file](inputs/09_Stillwell_LT-300_Data_Sheet.pdf) · PDF, 3 KB

```
Stillwell Instruments, Loveland, Colorado. DS-300-E
Page 1
Stillwell Instruments
LT-300 Water Level and Flow Logger
Data sheet DS-300-E, August 2024. Firmware 3.x.
A sealed level logger for flumes, weirs and stilling wells. Reads every 15 minutes, stores up to 18 months and
hands its readings to a phone, tablet or PC at the structure. The logger has no cable port.
Property
Value
Range and accuracy
0 to 5 m, +/- 0.05% of full scale
Memory
52,560 readings
Battery
Lithium, 5 years at 15 minute interval
Enclosure
IP68, -20 to 60 C
Radio
Bluetooth Low Energy 5.0, GATT peripheral. No Bluetooth Classic, no Wi-Fi, no cellular
Works with
Any host with Bluetooth Low Energy 4.2 or later and software that can act as a GATT
central
Range to host
About 15 m in the open, 3 m with the well lid shut
Pairing
Six-digit passkey on the label, asked for once per host
Reading the logger from your own software
The logger advertises its serial number as LT3-nnnnnn and the Level Log service.
Item
UUID
Use
Level Log service
7e3a0001-52b4-4c1d-9a0e-3f1c5d8e0300
Primary service
Request
7e3a0002-52b4-4c1d-9a0e-3f1c5d8e0300
Write. Start time, 4 bytes, UTC
seconds
Records
7e3a0003-52b4-4c1d-9a0e-3f1c5d8e0300
Notify. 12 bytes per reading: time,
level (mm), temperature
Status
7e3a0004-52b4-4c1d-9a0e-3f1c5d8e0300
Read. Battery, clock offset, count
A week of readings (672) transfers in about 9 seconds. Every packet carries a CRC. Readings stay in the
logger until overwritten, so a transfer can be repeated.
Software
Stillwell Desk for Windows 10 and 11 reads and charts logger files. There is no Stillwell app for tablets or
phones. The protocol above is open for customers to use at no charge.
```

## 10\_Tablet\_Quote\_Q-20718.pdf

[Open the file](inputs/10_Tablet_Quote_Q-20718.pdf) · PDF, 2 KB

```
Platte Rugged Supply, quote Q-20718
Page 1
Platte Rugged Supply
Quote Q-20718
Commerce City, Colorado. January 6, 2026. Good through March 31, 2026.
For: Antelope Draw Water Conservancy District, attention David Walsh
Item
Description
Each
SM-X300-128
Samsung Galaxy Tab Active5, 8 in, 128 GB, Wi-Fi, Android 14, S Pen
$612.00
CS-A5-STR
Hand strap case with truck mount plate
$58.00
FRT
Freight, per order, any quantity up to 12
$36.00
About 100 GB is free for apps and files on a new tablet after updates. The District is exempt from sales tax. In
stock, ships in three working days. No minimum order. Orders of 25 or more: ask for a price.
```

## 11\_RideLog\_system\_notes\_TChavez.txt

[Open the file](inputs/11_RideLog_system_notes_TChavez.txt) · text, 2 KB

```
RIDELOG: HOW IT IS SET UP NOW
Tammy Chavez, information systems, Antelope Draw WCD
Updated January 7, 2026, for Kestrel

Servers
  Two virtual servers at the County data center, web and database.
  Both are Ubuntu 22.04. We can ask County IT for new ones with any
  operating system we like. They turn them around in about a week.
  County charges $96 a month for each server and $0.04 per GB per month
  for file storage. New system will need the same two servers.
  There is outbound internet from both. No containers service.

RideLog
  PHP 7.4, no framework, jQuery 1.12, written 2017 by a contractor.
  MySQL 8.0, 61 tables, 4.2 GB without the photos.
  Photos are plain files on the web server.
  Riders write on paper up the ditch and type it in when they are back.

Permit site (separate, stays)
  Laravel. I have looked after it since 2019 and have done three major
  version upgrades on it. That is most of my PHP.

What I know
  PHP every week. JavaScript, mostly jQuery and some Vue 2 on the permit
  site. SQL fine. Some Python for GIS scripts. I have not used React,
  Node on a server, or C#. I would be happy to stay with Laravel.

Photos
  1,310 GB held. The 2025 season added 292 GB. For planning use 1,310 GB
  at changeover and 292 GB more each service year, nothing deleted.

People signing in, 2025, different people per month (shareholders + staff)
  Jan    231
  Feb    214
  Mar    286
  Apr    574
  May    713
  Jun    768
  Jul    781
  Aug    752
  Sep    634
  Oct    419
  Nov    243
  Dec    222
  I expect about the same each year.

Microsoft 365
  Business Premium, all staff and riders have accounts and the
  Authenticator app.

Tablets
  All Wi-Fi only except three with SIMs. Riders connect at the yard or at
  home, or off a phone hotspot when they hit signal.
  The older Samsungs fill up. They take a microSD card. 128 GB cards are
  about $18 and I could put one in each if that gets us more room.
  I set the tablets up by hand, one at a time.

Station 2
  PC-07 sits next to the gate controls. It has County network. The
  dispatcher there wants to see orders and gate changes, not type them.
```
