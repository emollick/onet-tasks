# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MBACTF\_associates.gpkg

[Open the file](output/MBACTF_associates.gpkg) · map data, 204 KB

**Table: about\_this\_file** (6 rows)

| fid | topic | text |
|---|---|---|
| 1 | What this is | Ag theft list for Task Force associates, thefts from January 2021 through January 31, 2026. Limited to Schedule B of agreement MBACTF-2025-03. |
| 2 | incidents | One row for each theft: number, month, year, county, township and range. Township is blank where the report does not fix it. |
| 3 | property | What was taken in each theft: category, description, VIN, PIN or serial number, and whether it is missing or recovered. Match to incidents on incident\_no. thefts\_and\_property puts the two together. |
| 4 | Two generators | In MB-2023-034 one of two Honda generators was recovered and the report does not say which. Both show Missing until that is known. |
| 5 | If you find something | Do not go after it yourself. Call the sheriff's office and give the incident number and the VIN or serial number. |
| 6 | Sharing | Do not pass this file on or release from it. Press and public requests go to the Task Force commander. |

**Table: incidents** (467 rows)

| fid | incident\_no | month | year | county | township | range |
|---|---|---|---|---|---|---|
| 1 | MB-2021-001 | January | 2021 | Big Horn | T4S | R31E |
| 2 | MB-2021-002 | January | 2021 | Yellowstone | T3N | R29E |
| 3 | MB-2021-003 | January | 2021 | Stillwater | T3N | R21E |
| 4 | MB-2021-004 | January | 2021 | Big Horn | T5S | R35E |
| 5 | MB-2021-005 | January | 2021 | Stillwater | T2N | R21E |
| 6 | MB-2021-006 | January | 2021 | Yellowstone | T2N | R25E |
| 7 | MB-2021-007 | January | 2021 | Carbon | T5S | R22E |
| 8 | MB-2021-008 | February | 2021 | Yellowstone | T3N | R24E |
| 9 | MB-2021-009 | February | 2021 | Big Horn | T7S | R36E |
| 10 | MB-2021-010 | February | 2021 | Yellowstone | T4N | R33E |
| 11 | MB-2021-011 | February | 2021 | Yellowstone | T1N | R26E |
| 12 | MB-2021-012 | February | 2021 | Big Horn | T9S | R32E |
| 13 | MB-2021-013 | February | 2021 | Yellowstone | T2N | R31E |
| 14 | MB-2021-014 | March | 2021 | Yellowstone | T2N | R30E |
| 15 | MB-2021-015 | March | 2021 | Stillwater | T3N | R22E |

… (452 more rows in the original file)

**Table: property** (534 rows)

| fid | incident\_no | category | description | make | model | model\_year | color | head\_count | brand | vin\_pin\_or\_serial | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | MB-2021-001 | Dump trailer | 2021 Big Tex 14LX dump trailer, green | Big Tex | 14LX dump trailer | 2021 | Green |   |   | 16VCX2027M3096868 | Recovered |
| 2 | MB-2021-002 | GPS receiver | John Deere StarFire 3000 receiver | John Deere | StarFire 3000 receiver |   |   |   |   | PCGT319A013883 | Recovered |
| 3 | MB-2021-003 | Cattle | 20 yearling heifers, brand LAZY 9 RIGHT RIB |   |   |   |   | 20 | LAZY 9 RIGHT RIB |   | Missing |
| 4 | MB-2021-004 | Cattle | 7 Black Angus pairs, brand LAZY M RIGHT HIP |   |   |   |   | 7 | LAZY M RIGHT HIP |   | Missing |
| 5 | MB-2021-005 | Skid steer | Bobcat S650 skid steer | Bobcat | S650 skid steer |   |   |   |   | AL1614745 | Missing |
| 6 | MB-2021-006 | Side-by-side | 2014 Polaris Ranger XP 1000, white | Polaris | Ranger XP 1000 | 2014 | White |   |   | 4XARTE998E8097350 | Missing |
| 7 | MB-2021-006 | Welder | Miller Bobcat 260 welder/generator | Miller | Bobcat 260 welder/generator |   |   |   |   | MF21078122 | Missing |
| 8 | MB-2021-007 | Horses | 3 geldings, brand LAZY C RIGHT RIB |   |   |   |   | 3 | LAZY C RIGHT RIB |   | Missing |
| 9 | MB-2021-008 | Cattle | 19 black steers, brand K OVER D LEFT HIP |   |   |   |   | 19 | K OVER D LEFT HIP |   | Missing |
| 10 | MB-2021-009 | Cattle | 8 yearling heifers, brand LAZY V LEFT HIP |   |   |   |   | 8 | LAZY V LEFT HIP |   | Missing |
| 11 | MB-2021-010 | Stock trailer | 2018 Wilson Ranch Hand stock trailer, 24 ft | Wilson | Ranch Hand stock trailer, 24 ft | 2018 |   |   |   | 1W1MAF2A5JB083718 | Recovered |
| 12 | MB-2021-011 | Side-by-side | 2019 Polaris Ranger XP 1000, white | Polaris | Ranger XP 1000 | 2019 | White |   |   | 4XARTE999K8048279 | Recovered |
| 13 | MB-2021-012 | Batteries | Batteries from equipment |   |   |   |   |   |   |   | Missing |
| 14 | MB-2021-013 | Side-by-side | 2017 Polaris Ranger XP 1000, green | Polaris | Ranger XP 1000 | 2017 | Green |   |   | 4XARTE998H8024077 | Missing |
| 15 | MB-2021-014 | Stock trailer | 2015 Featherlite 8107 stock trailer | Featherlite | 8107 stock trailer | 2015 |   |   |   | 4FGL16203FC036034 | Missing |

… (519 more rows in the original file)

**Table: townships** (370 rows)

| fid | geom | township | range | county |
|---|---|---|---|---|
| 1 | (binary) | T9S | R18E | Carbon |
| 2 | (binary) | T9S | R19E | Carbon |
| 3 | (binary) | T9S | R20E | Carbon |
| 4 | (binary) | T9S | R21E | Carbon |
| 5 | (binary) | T9S | R22E | Carbon |
| 6 | (binary) | T9S | R23E | Carbon |
| 7 | (binary) | T9S | R24E | Carbon |
| 8 | (binary) | T9S | R25E | Carbon |
| 9 | (binary) | T9S | R26E | Big Horn |
| 10 | (binary) | T9S | R27E | Big Horn |
| 11 | (binary) | T9S | R28E | Big Horn |
| 12 | (binary) | T9S | R29E | Big Horn |
| 13 | (binary) | T9S | R30E | Big Horn |
| 14 | (binary) | T9S | R31E | Big Horn |
| 15 | (binary) | T9S | R32E | Big Horn |

… (355 more rows in the original file)

## MBACTF\_intelligence\_RESTRICTED.sqlite

[Open the file](output/MBACTF_intelligence_RESTRICTED.sqlite) · SQLite database, 60 KB

**Table: about\_this\_file** (7 rows)

| fid | topic | text |
|---|---|---|
| 1 | What this is | The intelligence file of the Midland Basin Ag Crime Task Force, operated under 28 CFR Part 23 (agreement section 3.3). Separate from the incident file. |
| 2 | Who may have it | The commander and the people she names in writing. Not for deputies' laptops, not for associates. A card may go only to a law enforcement officer who needs it for a case and has the right to see it. |
| 3 | Every time a card is shared | Write it in dissemination\_log: card, date, to whom, agency, why. |
| 4 | What was loaded | 37 of 60 cards. 23 were held back and are listed in cards\_held\_back by number and reason, without names. The original spreadsheet was not changed. |
| 5 | Notes removed | Three cards carried a note about politics or religion that had no tie to the crime. The note was left out and the card marked. |
| 6 | Review dates | review\_due is five years from the date entered or from the last proper review. A proper review has a name, a date and a reason to keep the card, and was done before the five years ran out. Saving or correcting a card is not a review. |
| 7 | Each quarter | Change the dates in settings, then open q4\_cards\_due\_for\_review and cards\_overdue. Remove a card from the file on the day it goes overdue. Give Elijah Wallace the new card numbers and dates for the incident file. |

**Table: settings** (2 rows)

| fid | name | value | what\_it\_does |
|---|---|---|---|
| 1 | review\_from | 2026-02-20 | Start of the review window; also the date overdue is measured from |
| 2 | review\_to | 2026-06-30 | End of the review window |

**Table: cards** (37 rows)

| fid | card\_id | entered | subject | dob | submitting\_agency | basis\_for\_entry | related\_case | source\_reliability | information\_validity | handling | notes | loading\_note | counted\_from | review\_due | file\_last\_saved\_not\_a\_review |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | IC-0024 | 2015-10-05 | Bobbi Kilgallen | 1970-09-11 | Stillwater Co SO | CI and a second source both name subject as the buyer for stolen saddles out of three counties. |   | B | 2 | LES | Goes by a nickname, see deputy. |   | 2024-03-12 | 2029-03-12 | 2024-03-12 |
| 2 | IC-0029 | 2016-09-20 | Monte Gainey | 1986-04-17 | Carbon Co SO | Pickup and gooseneck photographed leaving a lease the night 11 pairs went missing. Plate confirmed. |   | C | 3 | LES |   |   | 2021-06-08 | 2026-06-08 | 2021-06-09 |
| 3 | IC-0032 | 2017-05-09 | Wesley Birdsall | 1979-11-04 | Carbon Co SO | Two inspectors saw subject hauling cattle without brand papers, brands matched a reported loss. |   | B | 3 | LES |   |   | 2021-05-03 | 2026-05-03 | 2021-05-03 |
| 4 | IC-0035 | 2017-11-28 | Jesse Dearinger | 1966-10-13 | Big Horn Co SO | Cut fence and tire tracks led to subject's lease, hide with owner's brand recovered there. |   | B | 3 | LES - restricted | Drives a gray 2500 pickup, MT plate in file. |   | 2022-10-04 | 2027-10-04 | 2022-10-04 |
| 5 | IC-0039 | 2018-03-12 | Garth Leatherwood | 1976-03-01 | Stillwater Co SO | Two inspectors saw subject hauling cattle without brand papers, brands matched a reported loss. |   | B | 2 | LES |   |   | 2022-11-15 | 2027-11-15 | 2022-11-21 |
| 6 | IC-0052 | 2019-08-02 | Jeb McAnally | 1973-11-05 | Yellowstone Co SO | Cell phone extraction in a closed copper case shows subject arranging scrap sales. |   | D | 2 | LES |   |   | 2024-02-06 | 2029-02-06 | 2024-02-06 |
| 7 | IC-0060 | 2020-01-16 | Travis Cardwell | 1975-10-07 | Carbon Co SO | Pleaded to possession of stolen property in a Yellowstone County case. Found with two more trailers on the place after sentencing. |   | B | 3 | LES | Seasonal work at feedlots. |   | 2024-10-22 | 2029-10-22 | 2024-10-23 |
| 8 | IC-0068 | 2020-06-30 | Nathan Culpepper | 1978-01-17 | Treasure Co SO | Pickup and gooseneck photographed leaving a lease the night 11 pairs went missing. Plate confirmed. |   | D | 2 | LES |   |   | 2025-04-09 | 2030-04-09 | 2025-04-09 |
| 9 | IC-0073 | 2020-10-13 | Nolan Sizemore | 1967-04-19 | Carbon Co SO | Two inspectors saw subject hauling cattle without brand papers, brands matched a reported loss. |   | B | 2 | LES |   |   | 2025-09-23 | 2030-09-23 | 2025-09-24 |
| 10 | IC-0080 | 2021-02-24 | Dustin Brackeen | 1973-05-26 | Yellowstone Co SO | Phone recovered from arrestee in YC21-00108 has messages from subject arranging price and pickup for the polaris ranger. | YC21-00108 | B | 3 | LES |   |   | 2021-02-24 | 2026-02-24 | 2021-03-02 |
| 11 | IC-0084 | 2021-02-27 | Virgil Hollabaugh | 1979-04-03 | Stillwater Co SO | Listed the bobcat s650 from SC21-0056 online, photos show the same damage described by owner. Listing pulled when deputy asked for a serial number. | SC21-0056 | B | 2 | LES - restricted |   |   | 2021-02-27 | 2026-02-27 | 2021-04-08 |
| 12 | IC-0088 | 2021-04-14 | Vance Oglesby | 1975-03-23 | Yellowstone Co SO | Seen by stock inspector loading at the pasture in YC21-00935 the evening before it was reported. Gave a false ranch name. | YC21-00935 | C | 3 | LES - restricted | Goes by a nickname, see deputy. |   | 2021-04-14 | 2026-04-14 | 2021-07-13 |
| 13 | IC-0091 | 2021-05-27 | Bart Stallcup | 1984-06-02 | Yellowstone Co SO | Phone recovered from arrestee in YC21-00374 has messages from subject arranging price and pickup for the polaris ranger. | YC21-00374 | D | 3 | LES |   |   | 2021-05-27 | 2026-05-27 | 2021-05-28 |
| 14 | IC-0094 | 2021-06-22 | Alvin Tidwell | 1974-06-17 | Yellowstone Co SO | Seen by stock inspector loading at the pasture in YC21-01150 the evening before it was reported. Gave a false ranch name. | YC21-01150 | C | 2 | LES - restricted |   |   | 2021-06-22 | 2026-06-22 | 2021-09-20 |
| 15 | IC-0098 | 2021-09-09 | Wyatt Prewitt | 1974-10-03 | Yellowstone Co SO | Sold two items at a Billings auction yard under another person's name within a week of YC21-00485. Clerk identified him from a photo line-up. | YC21-00485 | B | 2 | LES | Has a storage unit in Laurel. |   | 2021-09-09 | 2026-09-09 | 2021-09-09 |

… (22 more rows in the original file)

**Table: review\_log** (10 rows)

| fid | card\_id | date | by\_whom | entry | counts\_as\_review |
|---|---|---|---|---|---|
| 1 | IC-0024 | 2019-11-19 | L. Carter | Retain, charges pending in district court on the related case. | 1 |
| 2 | IC-0032 | 2021-05-03 | K. Ramos | Still active. New contact with submitting agency this year ties him to trailer sales, retain. | 1 |
| 3 | IC-0029 | 2021-06-08 | K. Ramos | Reviewed with submitting deputy. Continues to associate with known buyer, two new sightings at sale barn lot. Retain 5 yrs. | 1 |
| 4 | IC-0035 | 2022-10-04 | L. Carter | Retain. Named again by second source in open case. | 1 |
| 5 | IC-0039 | 2022-11-15 | K. Ramos | Retain, charges pending in district court on the related case. | 1 |
| 6 | IC-0052 | 2024-02-06 | K. Ramos | Retain, charges pending in district court on the related case. | 1 |
| 7 | IC-0024 | 2024-03-12 | K. Ramos | Reviewed with submitting deputy. Continues to associate with known buyer, two new sightings at sale barn lot. Retain 5 yrs. | 1 |
| 8 | IC-0060 | 2024-10-22 | K. Ramos | Retain. Named again by second source in open case. | 1 |
| 9 | IC-0068 | 2025-04-09 | K. Ramos | Reviewed with submitting deputy. Continues to associate with known buyer, two new sightings at sale barn lot. Retain 5 yrs. | 1 |
| 10 | IC-0073 | 2025-09-23 | L. Carter | Reviewed with submitting deputy. Continues to associate with known buyer, two new sightings at sale barn lot. Retain 5 yrs. | 1 |

**Table: cards\_held\_back** (23 rows)

| fid | card\_id | why | detail | decision | decided\_by | decided\_on |
|---|---|---|---|---|---|---|
| 1 | IC-0020 | Five years ran out | Five years ran out October 9, 2023; reviewed November 5, 2024, after it had lapsed |   |   |   |
| 2 | IC-0026 | Five years ran out | Five years ran out April 6, 2021; no review on the log |   |   |   |
| 3 | IC-0027 | Five years ran out | Five years ran out June 21, 2021; reviewed March 8, 2022, after it had lapsed |   |   |   |
| 4 | IC-0031 | Five years ran out | Five years ran out February 15, 2022; no review on the log |   |   |   |
| 5 | IC-0036 | Five years ran out | Five years ran out February 13, 2023; reviewed January 30, 2024, after it had lapsed |   |   |   |
| 6 | IC-0043 | Five years ran out | Five years ran out July 24, 2023; no review on the log |   |   |   |
| 7 | IC-0044 | Five years ran out | Five years ran out October 30, 2023; log entry is not a review (no reviewer, or no reason to keep) |   |   |   |
| 8 | IC-0045 | Five years ran out | Five years ran out March 5, 2024; no review on the log |   |   |   |
| 9 | IC-0048 | Five years ran out | Five years ran out June 11, 2024; log entry is not a review (no reviewer, or no reason to keep) |   |   |   |
| 10 | IC-0055 | Five years ran out | Five years ran out October 17, 2024; no review on the log |   |   |   |
| 11 | IC-0059 | Five years ran out | Five years ran out December 3, 2024; log entry is not a review (no reviewer, or no reason to keep) |   |   |   |
| 12 | IC-0064 | Five years ran out | Five years ran out February 11, 2025; no review on the log |   |   |   |
| 13 | IC-0065 | Five years ran out | Five years ran out May 19, 2025; no review on the log |   |   |   |
| 14 | IC-0069 | Five years ran out | Five years ran out August 18, 2025; log entry is not a review (no reviewer, or no reason to keep) |   |   |   |
| 15 | IC-0070 | Five years ran out | Five years ran out September 29, 2025; no review on the log |   |   |   |

… (8 more rows in the original file)

**Table: dissemination\_log** (0 rows)

| fid | card\_id | date | given\_to | agency | need\_to\_know\_reason | given\_by |
|---|---|---|---|---|---|---|

## MBACTF\_members.gpkg

[Open the file](output/MBACTF_members.gpkg) · map data, 1.2 MB

**Table: about\_this\_file** (10 rows)

| fid | topic | text |
|---|---|---|
| 1 | What this is | Theft records of the Midland Basin Ag Crime Task Force, January 2021 through January 31, 2026, brought together from six sources. Built for delivery February 20, 2026 under agreement MBACTF-2025-03. |
| 2 | Who may have it | Member sheriff's offices and district livestock inspectors only. It holds owners' names, phone numbers and some driver's license numbers. Associates get their own file, MBACTF\_associates.gpkg. |
| 3 | What is not in it | The intelligence cards. They are in a separate restricted file because 28 CFR Part 23 limits who may see them. This file carries only card numbers and review dates (intel\_review\_calendar). |
| 4 | Where to start | Open saved\_questions. Each row names a view (q1\_..., q2\_... and so on). Open the view to see the answer; it recalculates every time. |
| 5 | Main tables | incidents = one row per theft (map layer). items = one row per physical item. thefts\_items = which items went in which theft. recoveries = every report that something turned up (map layer where a place is known). |
| 6 | Following a row back | source\_rows lists every row received and what became of it. raw\_... tables hold the sources exactly as sent. records shows which reports were matched into each incident; matches shows why. |
| 7 | Report groups | Reports of the same event share a report\_group (RG-). If the event is a countable theft it also has an incident\_no (MB-). Unfounded and out-of-area reports keep a report group but have no incident number. |
| 8 | Locations | Each incident says how its location was obtained (loc\_how), which record it came from, and how close it can be relied on (loc\_accuracy\_mi, in miles). Mailing addresses and ZIP code points from claims were never used as theft locations. |
| 9 | GPS units | Units 1 and 2 switch between UTM zones 12 and 13; Unit 3 is locked on zone 12. Unit 2 was on the old NAD27 datum until its spring 2024 repair. All points were converted to WGS84, and all check shots at the Huntley mark then fall within about 30 feet. |
| 10 | Each quarter | Change count\_to, review\_from and review\_to in settings. Add new rows to incidents, items, thefts\_items, records and recoveries. New reports must be matched to existing incidents by a person before they are added. Never reuse an incident number. |

**Table: settings** (6 rows)

| fid | name | value | what\_it\_does |
|---|---|---|---|
| 1 | count\_from | 2021-01-01 | First date counted |
| 2 | count\_to | 2026-01-31 | Last date counted; also the as-of date for missing items |
| 3 | review\_from | 2026-02-20 | Start of the card review window |
| 4 | review\_to | 2026-06-30 | End of the card review window |
| 5 | camera\_miles | 1 | Distance for the camera trailer question, in miles |
| 6 | tieline\_score | 0.85 | Score at which TieLine would merge without a person looking |

**Table: incidents** (467 rows)

| fid | geom | incident\_no | date\_from | date\_to | year | month | county | township | range | township\_known | owner | what\_kind | attempt\_only | reported\_by | report\_numbers |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | MB-2021-001 | 2021-01-17 | 2021-01-17 | 2021 | 1 | Big Horn | T4S | R31E | 1 | Marlene Gaustad | Dump trailer | 0 | Sheriff's office report | BH-21-004 |
| 2 | (binary) | MB-2021-002 | 2021-01-18 | 2021-01-19 | 2021 | 1 | Yellowstone | T3N | R29E | 1 | Midthun Farms | GPS receiver | 0 | Sheriff's office report | YC21-00207 |
| 3 | (binary) | MB-2021-003 | 2021-01-19 | 2021-01-22 | 2021 | 1 | Stillwater | T3N | R21E | 1 | Heidi Whitlatch | Cattle | 0 | Sheriff's office report | SC21-0078 |
| 4 | (binary) | MB-2021-004 | 2021-01-26 | 2021-01-27 | 2021 | 1 | Big Horn | T5S | R35E | 1 | Rhonda Lundquist | Cattle | 0 | Sheriff's office report | BH-21-007 |
| 5 | (binary) | MB-2021-005 | 2021-01-08 | 2021-01-08 | 2021 | 1 | Stillwater | T2N | R21E | 1 | Sjostrom Cattle Co | Skid steer | 0 | Sheriff's office report | SC21-0056 \| PSM-21-00118 |
| 6 | (binary) | MB-2021-006 | 2021-01-11 | 2021-01-12 | 2021 | 1 | Yellowstone | T2N | R25E | 1 | Will Sandvik | Side-by-side, Welder | 0 | Sheriff's office report | YC21-00108 \| PSM-21-00134 |
| 7 | (binary) | MB-2021-007 | 2021-01-10 | 2021-01-10 | 2021 | 1 | Carbon | T5S | R22E | 1 | Myrna Rukstad | Horses | 0 | Sheriff's office report | CB21-0028 \| 1-0212 |
| 8 | (binary) | MB-2021-008 | 2021-02-05 | 2021-02-06 | 2021 | 2 | Yellowstone | T3N | R24E | 1 | Veltkamp Farms | Cattle | 0 | Sheriff's office report | YC21-00234 \| 1-0216 \| PSM-21-00140 |
| 9 | (binary) | MB-2021-009 | 2021-02-13 | 2021-02-13 | 2021 | 2 | Big Horn | T7S | R36E | 1 | Ike Kallevig | Cattle | 0 | Inspector only | 1-0217 |
| 10 | (binary) | MB-2021-010 | 2021-02-18 | 2021-02-18 | 2021 | 2 | Yellowstone | T4N | R33E | 1 | Don Fandrich | Stock trailer | 0 | Sheriff's office report | YC21-00351 \| 2-1386 |
| 11 | (binary) | MB-2021-011 | 2021-02-21 | 2021-02-21 | 2021 | 2 | Yellowstone | T1N | R26E | 1 | Lindstrand Brothers Ranch | Side-by-side | 0 | Sheriff's office report | YC21-00374 |
| 12 | (binary) | MB-2021-012 | 2021-02-04 | 2021-02-05 | 2021 | 2 | Big Horn | T9S | R32E | 1 | Mackin Brothers Ranch | Batteries | 0 | Sheriff's office report | BH-21-011 |
| 13 | (binary) | MB-2021-013 | 2021-02-10 | 2021-02-11 | 2021 | 2 | Yellowstone | T2N | R31E | 1 | Naegele Brothers Ranch | Side-by-side | 0 | Sheriff's office report | YC21-00275 |
| 14 | (binary) | MB-2021-014 | 2021-03-18 | 2021-03-21 | 2021 | 3 | Yellowstone | T2N | R30E | 1 | Scheidecker Ranch | Stock trailer | 0 | Sheriff's office report | YC21-00701 \| 3-0062 |
| 15 | (binary) | MB-2021-015 | 2021-03-27 | 2021-03-29 | 2021 | 3 | Stillwater | T3N | R22E | 1 | Stubrud Land &amp; Livestock | Stock trailer | 0 | Sheriff's office report | SC21-0104 |

… (452 more rows and more columns in the original file)

**Table: items** (537 rows)

| fid | item\_id | kind | description | make | model | model\_year | model\_year\_basis | color | head\_count | brand | quantity | number | number\_basis | identifying\_marks | pair\_group |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | IT-0001 | Skid steer | Bobcat S650 skid steer | Bobcat | S650 skid steer |   |   |   |   |   |   | AL1614745 | As reported |   |   |
| 2 | IT-0002 | Horses | 3 geldings, brand LAZY C RIGHT RIB |   |   |   |   |   | 3 | LAZY C RIGHT RIB |   |   |   |   |   |
| 3 | IT-0003 | Side-by-side | 2014 Polaris Ranger XP 1000, white | Polaris | Ranger XP 1000 | 2014 | as reported | White |   |   |   | 4XARTE998E8097350 | A source typed the letter O or I; VINs use only zero and one |   |   |
| 4 | IT-0004 | Welder | Miller Bobcat 260 welder/generator | Miller | Bobcat 260 welder/generator |   |   |   |   |   |   | MF21078122 | As reported |   |   |
| 5 | IT-0005 | Dump trailer | 2021 Big Tex 14LX dump trailer, green | Big Tex | 14LX dump trailer | 2021 | from 10th character of the VIN | Green |   |   |   | 16VCX2027M3096868 | As reported |   |   |
| 6 | IT-0006 | GPS receiver | John Deere StarFire 3000 receiver | John Deere | StarFire 3000 receiver |   |   |   |   |   |   | PCGT319A013883 | As reported |   |   |
| 7 | IT-0007 | Cattle | 20 yearling heifers, brand LAZY 9 RIGHT RIB |   |   |   |   |   | 20 | LAZY 9 RIGHT RIB |   |   |   |   |   |
| 8 | IT-0008 | Cattle | 7 Black Angus pairs, brand LAZY M RIGHT HIP |   |   |   |   |   | 7 | LAZY M RIGHT HIP |   |   |   |   |   |
| 9 | IT-0009 | Batteries | Batteries from equipment |   |   |   |   |   |   |   | 4 |   |   |   |   |
| 10 | IT-0010 | Cattle | 19 black steers, brand K OVER D LEFT HIP |   |   |   |   |   | 19 | K OVER D LEFT HIP |   |   |   |   |   |
| 11 | IT-0011 | Side-by-side | 2017 Polaris Ranger XP 1000, green | Polaris | Ranger XP 1000 | 2017 | as reported | Green |   |   |   | 4XARTE998H8024077 | As reported |   |   |
| 12 | IT-0012 | Cattle | 8 yearling heifers, brand LAZY V LEFT HIP |   |   |   |   |   | 8 | LAZY V LEFT HIP |   |   |   |   |   |
| 13 | IT-0013 | Stock trailer | 2018 Wilson Ranch Hand stock trailer, 24 ft | Wilson | Ranch Hand stock trailer, 24 ft | 2018 | as reported |   |   |   |   | 1W1MAF2A5JB083718 | As reported |   |   |
| 14 | IT-0014 | Side-by-side | 2019 Polaris Ranger XP 1000, white | Polaris | Ranger XP 1000 | 2019 | as reported | White |   |   |   | 4XARTE999K8048279 | As reported | KENT LINDSTRAND NAME PLATE ATTACHED |   |
| 15 | IT-0015 | Stock trailer | 2016 Featherlite 8107 stock trailer | Featherlite | 8107 stock trailer | 2016 | as reported |   |   |   |   | 4FGL16202GC013605 | As reported |   |   |

… (522 more rows and more columns in the original file)

**Table: thefts\_items** (530 rows)

| fid | incident\_no | item\_id | est\_value |
|---|---|---|---|
| 1 | MB-2021-001 | IT-0005 |   |
| 2 | MB-2021-002 | IT-0006 | 7450 |
| 3 | MB-2021-003 | IT-0007 | 33000 |
| 4 | MB-2021-004 | IT-0008 |   |
| 5 | MB-2021-005 | IT-0001 | 39750 |
| 6 | MB-2021-006 | IT-0003 | 16400 |
| 7 | MB-2021-006 | IT-0004 | 5000 |
| 8 | MB-2021-007 | IT-0002 | 4950 |
| 9 | MB-2021-008 | IT-0010 | 36100 |
| 10 | MB-2021-009 | IT-0012 |   |
| 11 | MB-2021-010 | IT-0013 | 20600 |
| 12 | MB-2021-011 | IT-0014 | 17850 |
| 13 | MB-2021-012 | IT-0009 |   |
| 14 | MB-2021-013 | IT-0011 | 20650 |
| 15 | MB-2021-014 | IT-0021 | 11900 |

… (515 more rows in the original file)

**Table: recoveries** (94 rows)

| fid | geom | recovery\_id | item\_id | pair\_group | recovered\_on | source | source\_record | number\_as\_given | how\_matched | note | lon | lat |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 |   | RV-001 | IT-0005 |   | 2021-02-17 | East county card | BH-21-004 | 16V CX202 7M3 096868 | Listed on the same line | Recovered 2/17/21 |   |   |
| 2 |   | RV-002 | IT-0006 |   | 2021-02-27 | Sheriff's records export | YC21-00207 | PCGT319A013883 | Full number | Property line marked RECOVERED |   |   |
| 3 | (binary) | RV-003 | IT-0014 |   | 2021-04-10 | Sheriff's records export | YC21-00844 | 4XARTE999K8048279 | Full number | Located during unrelated warrant. | -107.75 | 46.0055 |
| 4 | (binary) | RV-004 | IT-0023 |   | 2021-04-25 | Sheriff's records export | CB21-0050 | 4FGL1620XLC044479 | Full number | Found parked behind abandoned house. | -108.741 | 45.5511 |
| 5 |   | RV-005 | IT-0020 |   | 2021-05-08 | Sheriff's records export | YC21-00617 | 1W1MAF2A2KB015913 | Full number | Property line marked RECOVERED |   |   |
| 6 |   | RV-006 | IT-0025 |   | 2021-05-15 | Sheriff's records export | YC21-00935 | 4P5CC2028G1082006 | Full number | Property line marked RECOVERED |   |   |
| 7 |   | RV-007 | IT-0013 |   | 2021-07-11 | Sheriff's records export | YC21-00351 | 1W1MAF2A5JB083718 | Full number | Property line marked RECOVERED |   |   |
| 8 |   | RV-008 | IT-0015 |   | 2021-07-17 | Sheriff's records export | YC21-00448 | 4FGL16202GC013605 | Full number | Property line marked RECOVERED |   |   |
| 9 |   | RV-009 | IT-0017 |   | 2021-07-19 | East county card | BH-21-013 | 1W1MAF2A8JB081302 | Listed on the same line | Wilson Ranch Hand stock trlr recovered 7/19/21 |   |   |
| 10 |   | RV-010 | IT-0049 |   | 2021-09-11 | Sheriff's records export | YC21-01669 | 3JBLKAX43GJ047864 | Full number | Property line marked RECOVERED |   |   |
| 11 |   | RV-011 | IT-0056 |   | 2021-09-12 | Prairie Shield claim | PSM-21-00344 | EAMT-1629516 | Listed on the same line | RECOV\_DT on claim line |   |   |
| 12 | (binary) | RV-012 | IT-0050 |   | 2021-10-04 | Sheriff's records export | YC21-01924 | \*\*\*\*\*\*\*\*\*E8095828 | Last eight characters (only one match) | VIN plate partly ground off, last eight legible. Located during unrelated warrant. | -108.781 | 45.8794 |
| 13 | (binary) | RV-013 | IT-0045 |   | 2021-10-22 | Sheriff's records export | YC21-02017 | MF17041241 | Full number | Located during unrelated warrant. | -107.842 | 45.8949 |
| 14 |   | RV-014 | IT-0071 |   | 2021-11-21 | East county card | BH-21-031 | PCGT316A078288 | Listed on the same line | JD Starfire globe recovered 11/21/21 |   |   |
| 15 | (binary) | RV-015 | IT-0062 |   | 2021-12-22 | Sheriff's records export | CB21-0290 | \*\*\*\*\*\*\*\*\*M8017974 | Last eight characters (only one match) | VIN plate partly ground off, last eight legible. Located during unrelated warrant. | -108.87 | 45.5675 |

… (79 more rows in the original file)

**Table: records** (684 rows)

| fid | record\_no | source | owner\_as\_given | report\_group | incident\_no | outcome |
|---|---|---|---|---|---|---|
| 1 | SC21-0056 | Sheriff's records export | SJOSTROM CATTLE CO | RG-0001 | MB-2021-005 | Counted |
| 2 | PSM-21-00118 | Prairie Shield claim | SJOSTROM CATTLE CO | RG-0001 | MB-2021-005 | Counted |
| 3 | CB21-0028 | Sheriff's records export | RUKSTAD, MYRNA | RG-0002 | MB-2021-007 | Counted |
| 4 | 1-0212 | Inspector GPS log | Myrna Rukstad | RG-0002 | MB-2021-007 | Counted |
| 5 | YC21-00108 | Sheriff's records export | SANDVIK, WILL | RG-0003 | MB-2021-006 | Counted |
| 6 | PSM-21-00134 | Prairie Shield claim | WILL &amp; SPOUSE SANDVIK | RG-0003 | MB-2021-006 | Counted |
| 7 | BH-21-004 | East county card | Marlene Gaustad | RG-0004 | MB-2021-001 | Counted |
| 8 | YC21-00207 | Sheriff's records export | MIDTHUN FARMS | RG-0005 | MB-2021-002 | Counted |
| 9 | SC21-0078 | Sheriff's records export | WHITLATCH, HEIDI | RG-0006 | MB-2021-003 | Counted |
| 10 | BH-21-007 | East county card | Rhonda Lundquist | RG-0007 | MB-2021-004 | Counted |
| 11 | BH-21-011 | East county card | Mackin Brothers Ranch | RG-0008 | MB-2021-012 | Counted |
| 12 | YC21-00234 | Sheriff's records export | VELTKAMP FARMS | RG-0009 | MB-2021-008 | Counted |
| 13 | 1-0216 | Inspector GPS log | S. Veltkamp | RG-0009 | MB-2021-008 | Counted |
| 14 | PSM-21-00140 | Prairie Shield claim | VELTKAMP FARMS | RG-0009 | MB-2021-008 | Counted |
| 15 | YC21-00275 | Sheriff's records export | NAEGELE BROTHERS RANCH | RG-0010 | MB-2021-013 | Counted |

… (669 more rows in the original file)

**Table: matches** (228 rows)

| fid | record\_a | record\_b | report\_group | what\_agrees | days\_apart | miles\_apart |
|---|---|---|---|---|---|---|
| 1 | 1-0212 | CB21-0028 | RG-0002 | case number quoted; owner; kind of property; head count | 0.8 | 0.01 |
| 2 | 1-0216 | PSM-21-00140 | RG-0009 | owner; kind of property; head count | 1.4 |   |
| 3 | 1-0216 | YC21-00234 | RG-0009 | case number quoted; owner; kind of property; head count | 1.2 | 0.39 |
| 4 | 1-0225 | MU-21-005 | RG-0036 | case number quoted; owner; kind of property | 1.6 | 0.18 |
| 5 | 1-0225 | PSM-21-00281 | RG-0036 | owner; kind of property | 1.6 | 0.01 |
| 6 | 1-0230 | YC21-01754 | RG-0045 | owner; kind of property | 1.2 | 0.01 |
| 7 | 1-0235 | SC21-0266 | RG-0067 | owner; kind of property | 0.2 | 0.01 |
| 8 | 1-0247 | YC22-00967 | RG-0098 | owner; kind of property | 0.9 | 0.52 |
| 9 | 1-0251 | YC22-01373 | RG-0108 | same number; case number quoted; owner; kind of property | 1.1 | 0.01 |
| 10 | 1-0254 | MU-22-014 | RG-0116 | same number; owner; kind of property | 1.6 | 0.04 |
| 11 | 1-0263 | YC23-00037 | RG-0141 | same number; owner; kind of property | 0.6 | 0.01 |
| 12 | 1-0269 | PSM-23-00215 | RG-0150 | owner; kind of property; head count | 0.9 | 0 |
| 13 | 1-0269 | YC23-00191 | RG-0150 | case number quoted; owner; kind of property; head count | 0.1 | 0.27 |
| 14 | 1-0270 | BH-23-012 | RG-0164 | owner; kind of property; head count | 0.7 | 0.09 |
| 15 | 1-0275 | BH-23-015 | RG-0185 | same number; owner; kind of property | 0.6 | 0.09 |

… (213 more rows in the original file)

**Table: camera\_places** (6 rows)

| fid | geom | place | where\_it\_is | lat | lon |
|---|---|---|---|---|---|
| 1 | (binary) | A | Pompeys Pillar, frontage road pullout | 45.985 | -107.985 |
| 2 | (binary) | B | Huntley Project, canal bridge | 45.935 | -108.225 |
| 3 | (binary) | C | Hwy 3 south of Broadview | 46.075 | -108.845 |
| 4 | (binary) | D | Rapelje Road north of Columbus | 45.7 | -109.235 |
| 5 | (binary) | E | US 310 pullout north of Fromberg | 45.41 | -108.89 |
| 6 | (binary) | F | Old Hwy 87 north of Hardin | 45.796 | -107.59 |

**Table: townships** (370 rows)

| fid | geom | township | range | county |
|---|---|---|---|---|
| 1 | (binary) | T9S | R18E | Carbon |
| 2 | (binary) | T9S | R19E | Carbon |
| 3 | (binary) | T9S | R20E | Carbon |
| 4 | (binary) | T9S | R21E | Carbon |
| 5 | (binary) | T9S | R22E | Carbon |
| 6 | (binary) | T9S | R23E | Carbon |
| 7 | (binary) | T9S | R24E | Carbon |
| 8 | (binary) | T9S | R25E | Carbon |
| 9 | (binary) | T9S | R26E | Big Horn |
| 10 | (binary) | T9S | R27E | Big Horn |
| 11 | (binary) | T9S | R28E | Big Horn |
| 12 | (binary) | T9S | R29E | Big Horn |
| 13 | (binary) | T9S | R30E | Big Horn |
| 14 | (binary) | T9S | R31E | Big Horn |
| 15 | (binary) | T9S | R32E | Big Horn |

… (355 more rows in the original file)

**Table: inspector\_points** (231 rows)

| fid | geom | waypoint | gps\_unit | local\_time | kind | utm\_zone\_used | datum\_used | lon | lat |
|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 1-0212 | 1 | 2021-01-11 19:20 | THEFT | 12 | WGS84 | -109.046 | 45.4168 |
| 2 | (binary) | 1-0214 | 1 | 2021-01-15 09:32 | CHECK | 12 | WGS84 | -108.246 | 45.9285 |
| 3 | (binary) | 2-1383 | 2 | 2021-01-18 08:07 | CHECK | 12 | NAD27 | -108.246 | 45.9285 |
| 4 | (binary) | 3-0055 | 3 | 2021-01-21 07:24 | CHECK | 12 | WGS84 | -108.246 | 45.9285 |
| 5 | (binary) | 1-0216 | 1 | 2021-02-07 09:34 | THEFT | 12 | WGS84 | -108.703 | 46.0378 |
| 6 | (binary) | 1-0217 | 1 | 2021-02-13 14:54 | THEFT | 13 | WGS84 | -107.334 | 45.198 |
| 7 | (binary) | 2-1386 | 2 | 2021-02-19 11:32 | THEFT | 13 | NAD27 | -107.581 | 46.1216 |
| 8 | (binary) | 2-1389 | 2 | 2021-03-06 20:56 | THEFT | 13 | NAD27 | -107.885 | 46.2023 |
| 9 | (binary) | 3-0057 | 3 | 2021-03-07 16:51 | THEFT | 12 | WGS84 | -108.573 | 45.9539 |
| 10 | (binary) | 1-0220 | 1 | 2021-03-14 08:13 | CHECK | 12 | WGS84 | -108.246 | 45.9285 |
| 11 | (binary) | 3-0059 | 3 | 2021-03-14 09:18 | CHECK | 12 | WGS84 | -108.246 | 45.9285 |
| 12 | (binary) | 2-1390 | 2 | 2021-03-15 08:01 | CHECK | 12 | NAD27 | -108.246 | 45.9285 |
| 13 | (binary) | 3-0062 | 3 | 2021-03-22 09:48 | THEFT | 12 | WGS84 | -107.997 | 45.9092 |
| 14 | (binary) | 3-0063 | 3 | 2021-03-30 17:17 | THEFT | 12 | WGS84 | -108.718 | 45.8709 |
| 15 | (binary) | 3-0066 | 3 | 2021-04-18 09:37 | ESTRAY | 12 | WGS84 | -107.303 | 46.1405 |

… (216 more rows in the original file)

**Table: raw\_rms\_cases** (350 rows)

| fid | source\_row | CASE\_NO | SUPP | AGENCY | REPORTED | OCC\_FROM | OCC\_TO | OFFENSE | DISPO | VICTIM | LOC\_TEXT | COUNTY | X\_COORD | Y\_COORD | GEO\_METHOD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | SC21-0056 | 0 | STILLWATER CO SO | 2021-01-08 11:42 | 2021-01-08 08:00 | 2021-01-08 10:00 | THEFT - FELONY | OPEN | SJOSTROM CATTLE CO | APPROX 5 MI SE OF RAPELJE | STILLWATER | 2,055,753.30 | 613728 | GPS |
| 2 | 3 | CB21-0028 | 0 | CARBON CO SO | 2021-01-11 00:23 | 2021-01-10 12:15 | 2021-01-10 23:15 | THEFT - FELONY | OPEN | RUKSTAD, MYRNA | APPROX 6 MI SW OF JOLIET | CARBON | 2,085,179.50 | 425858 | ADDR |
| 3 | 4 | YC21-00108 | 0 | YELLOWSTONE CO SO | 2021-01-12 09:11 | 2021-01-11 20:00 | 2021-01-12 07:00 | THEFT - FELONY | INACTIVE | SANDVIK, WILL | APPROX 7 MI SE OF ACTON | YELLOWSTONE | 2,206,119.40 | 594540 | ADDR |
| 4 | 5 | YC21-00207 | 0 | YELLOWSTONE CO SO | 2021-01-19 08:29 | 2021-01-18 21:45 | 2021-01-19 07:45 | THEFT - FELONY | INACTIVE | MIDTHUN FARMS | APPROX 4 MI E OF WORDEN | YELLOWSTONE | 2,328,157.70 | 631141 | ADDR |
| 5 | 6 | SC21-0078 | 0 | STILLWATER CO SO | 2021-01-22 10:08 | 2021-01-19 19:15 | 2021-01-22 09:15 | THEFT - FELONY | OPEN | WHITLATCH, HEIDI | APPROX 8 MI E OF RAPELJE | STILLWATER | 2,074,201.10 | 627489 | ADDR |
| 6 | 7 | YC21-00234 | 0 | YELLOWSTONE CO SO | 2021-02-06 12:41 | 2021-02-05 18:30 | 2021-02-06 05:30 | THEFT - FELONY | OPEN | VELTKAMP FARMS | SEC 2 T3N R24E, LEASE GROUND | YELLOWSTONE | 2,169,048.50 | 653770 | SEC |
| 7 | 8 | YC21-00275 | 0 | YELLOWSTONE CO SO | 2021-02-11 16:14 | 2021-02-10 22:00 | 2021-02-11 09:00 | THEFT - FELONY | OPEN | NAEGELE BROTHERS RANCH | APPROX 6 MI SE OF POMPEYS PILLAR | YELLOWSTONE | 2,387,601.80 | 621195 | ADDR |
| 8 | 9 | YC21-00351 | 0 | YELLOWSTONE CO SO | 2021-02-19 03:32 | 2021-02-18 08:00 | 2021-02-18 20:00 | THEFT - FELONY | CLEARED ARREST | FANDRICH, DON | APPROX 1 MI SW OF CUSTER | YELLOWSTONE | 2,454,802.00 | 688341 | GPS |
| 9 | 10 | YC21-00374 | 0 | YELLOWSTONE CO SO | 2021-02-22 00:43 | 2021-02-21 08:30 | 2021-02-21 17:30 | THEFT - FELONY | OPEN | LINDSTRAND BROTHERS RANCH | APPROX 2 MI NE OF BILLINGS | YELLOWSTONE | 2,234,239.70 | 565581 | GPS |
| 10 | 11 | YC21-00448 | 0 | YELLOWSTONE CO SO | 2021-03-06 15:29 | 2021-03-06 00:45 | 2021-03-06 12:45 | THEFT - FELONY | INACTIVE | FLATEN, RAY | APPROX 5 MI E OF ACTON | YELLOWSTONE | 2,204,111.00 | 622659 | GPS |
| 11 | 12 | YC21-00485 | 0 | YELLOWSTONE CO SO | 2021-03-06 20:54 | 2021-03-06 06:15 | 2021-03-06 17:15 | THEFT - FELONY | INACTIVE | ERLENBUSH, EARL | APPROX 15 MI N OF POMPEYS PILLAR | YELLOWSTONE | 2,377,246.50 | 716001 | ADDR |
| 12 | 13 | YC21-00560 | 0 | YELLOWSTONE CO SO | 2021-03-07 22:22 | 2021-03-07 19:00 | 2021-03-07 21:00 | THEFT - MISDEMEANOR | OPEN | ZUPANIK BROTHERS RANCH | APPROX 5 MI NE OF BILLINGS | YELLOWSTONE | 2,237,805.10 | 581610 | ADDR |
| 13 | 14 | YC21-00617 | 0 | YELLOWSTONE CO SO | 2021-03-17 21:22 | 2021-03-16 08:00 | 2021-03-17 20:00 | THEFT - FELONY | OPEN | LEIKAM, ANITA | APPROX 8 MI N OF POMPEYS PILLAR | YELLOWSTONE | 2,362,019.30 | 680134 | ADDR |
| 14 | 15 | YC21-00617 | 1 | YELLOWSTONE CO SO | 2021-03-28 21:22 | 2021-03-16 08:00 | 2021-03-17 20:00 | THEFT - FELONY | OPEN | LEIKAM, ANITA | APPROX 8 MI N OF POMPEYS PILLAR | YELLOWSTONE | 2,362,019.30 | 680134 | ADDR |
| 15 | 16 | YC21-00701 | 0 | YELLOWSTONE CO SO | 2021-03-21 18:44 | 2021-03-18 21:00 | 2021-03-21 11:00 | THEFT - FELONY | INACTIVE | SCHEIDECKER RANCH | SEC 21 T2N R30E | YELLOWSTONE | 2,348,556.40 | 608880 | SEC |

… (335 more rows and more columns in the original file)

**Table: raw\_rms\_property** (372 rows)

| fid | source\_row | CASE\_NO | LINE | OWNER | DESCR | SERIAL\_VIN | EST\_VALUE | STATUS | STATUS\_DT |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | SC21-0056 | 1 | SJOSTROM CATTLE CO | BOBCAT S650 SKID STEER | AL1614745 | 39750 | STOLEN |   |
| 2 | 3 | CB21-0028 | 1 | RUKSTAD, MYRNA | 3 HORSES, GELDINGS, BRAND LAZY C RIGHT RIB |   | 4950 | STOLEN |   |
| 3 | 4 | YC21-00108 | 1 | SANDVIK, WILL | 2014 POLARIS RANGER XP 1000 WHI | 4XARTE998E8O97350 | 16400 | STOLEN |   |
| 4 | 5 | YC21-00108 | 2 | SANDVIK, WILL | MILLER BOBCAT 260 WELDER/GENERATOR | MF21078122 | 5000 | STOLEN |   |
| 5 | 6 | YC21-00207 | 1 | MIDTHUN FARMS | JOHN DEERE STARFIRE 3000 RECEIVER | PCGT319A013883 | 7450 | RECOVERED | 2021-02-27 |
| 6 | 7 | SC21-0078 | 1 | WHITLATCH, HEIDI | 20 HD YEARLING HEIFERS, BRAND LAZY 9 RIGHT RIB |   | 33000 | STOLEN |   |
| 7 | 8 | YC21-00234 | 1 | VELTKAMP FARMS | 19 HD BLK STEERS 600#, BRAND K OVER D LEFT HIP |   | 36100 | STOLEN |   |
| 8 | 9 | YC21-00275 | 1 | NAEGELE BROTHERS RANCH | 2017 POLARIS RANGER XP 1000 GRN | 4XARTE998H8024077 | 20650 | STOLEN |   |
| 9 | 10 | YC21-00351 | 1 | FANDRICH, DON | 2018 WILSON RANCH HAND STOCK TRAILER 24FT | 1W1MAF2A5JB083718 | 20600 | RECOVERED | 2021-07-11 |
| 10 | 11 | YC21-00374 | 1 | LINDSTRAND BROTHERS RANCH | 2019 POLARIS RANGER XP 1000 WHI, KENT LINDSTRAND NAME PLATE ATTACHED | 4XARTE999K8048279 | 17850 | STOLEN |   |
| 11 | 12 | YC21-00448 | 1 | FLATEN, RAY | 2016 FEATHERLITE 8107 STOCK TRAILER | 4FGL16202GC013605 | 14700 | RECOVERED | 2021-07-17 |
| 12 | 13 | YC21-00485 | 1 | ERLENBUSH, EARL | 2017 FEATHERLITE 8107 STOCK TRAILER, EARL ERLENBUSH NAME PLATE ATTACHED | 4FGL16206HC049864 | 12650 | STOLEN |   |
| 13 | 14 | YC21-00560 | 1 | ZUPANIK BROTHERS RANCH | 4 BATTERIES FROM PARKED EQUIPMENT |   | 550 | STOLEN |   |
| 14 | 15 | YC21-00617 | 1 | LEIKAM, ANITA | 2019 WILSON RANCH HAND STOCK TRAILER 24FT | 1W1MAF2A2KB015913 | 17300 | RECOVERED | 2021-05-08 |
| 15 | 16 | YC21-00701 | 1 | SCHEIDECKER RANCH | 2015 FEATHERLITE 8107 STOCK TRAILER | 4FGL16203FC036034 | 11900 | STOLEN |   |

… (357 more rows in the original file)

**Table: raw\_rms\_codes** (10 rows)

| fid | source\_row | FIELD | CODE | MEANING |
|---|---|---|---|---|
| 1 | 2 | SUPP | 0 | Original report |
| 2 | 3 | SUPP | 1 and up | Supplement to the same case |
| 3 | 4 | X\_COORD, Y\_COORD |   | Montana State Plane, NAD83, international feet |
| 4 | 5 | GEO\_METHOD | ADDR | Matched to an address point by dispatch, normally within 50 yards |
| 5 | 6 | GEO\_METHOD | GPS | Read from the patrol unit or phone at the scene |
| 6 | 7 | GEO\_METHOD | SEC | Center of the section named in LOC\_TEXT |
| 7 | 8 | GEO\_METHOD | NONE | No coordinate assigned |
| 8 | 9 | COUNTY |   | County of the reporting agency |
| 9 | 10 | REPORTED, OCC\_FROM, OCC\_TO |   | Local time |
| 10 | 11 | STATUS | STOLEN / RECOVERED / NOT STOLEN | Property status at time of export |

**Table: raw\_east\_cards** (140 rows)

| fid | source\_row | Card\_no | County | Date\_occurred | Date\_reported | Owner | Where | What\_was\_taken | Serial\_VIN | Value | Remarks | Keyed\_by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | BH-21-004 | Big Horn | 1/17/21 | 1/19/21 | Marlene Gaustad | SW4NW4 Sec 4 T4S R31E | Big Tex 14LX dump trailer, green | 16V CX202 7M3 096868 | 11300 | Recovered 2/17/21 | DD |
| 2 | 3 | BH-21-007 | Big Horn | 1/26/21 - 1/27/21 | 1/29/21 | Rhonda Lundquist | SW NW 35-5S-35E | 7 head blk pairs, brand LAZY M RIGHT HIP |   | 16450 | Open, see deputy notes | DD |
| 3 | 4 | BH-21-011 | Big Horn | 2/4/21 or 2/5/21 | 2/5/21 | Mackin Brothers Ranch | SE4NE4 Sec 9 T9S R32E | 4 batteries out of parked combines |   | 900 | Open, see deputy notes | DD |
| 4 | 5 | BH-21-013 | Big Horn | 3/7/21 - 3/8/21 | 3/8/21 | Delores Preshinger | NE1/4 of SE1/4, Sec. 20, T1S R32E | 4 batteries out of parked combines; Wilson 24' aluminum stock trailer | none; 1W1MAF2A8JB081302 | 23250 | Wilson Ranch Hand stock trlr recovered 7/19/21 | DD |
| 5 | 6 | TR-21-003 | Treasure | 4/22/21 - 4/24/21 | 4/26/21 | Tom Cantrell | SE SE 20-5N-34E | 350 gal dyed diesel out of bulk tank |   | 600 |   | DD |
| 6 | 7 | TR-21-004 | Treasure | 4/27/21 - 4/28/21 | 4/28/21 | Irene Tiensvold | NW4SE4 Sec 19 T7N R37E | Polaris Ranger side by side, gray | 4XA RTE99 4L8 032878 | 15550 | Insp notified | DD |
| 7 | 8 | MU-21-001 | Musselshell | 5/4/21 - 5/6/21 | 5/6/21 | Jerilyn Severtson | NW NE 13-8N-28E | 24 head red hfrs, brand 7J LEFT SHOULDER |   | 45600 |   | DD |
| 8 | 9 | MU-21-005 | Musselshell | 6/6/21 - 6/7/21 | 6/9/21 | Rod Eklund | 4-10N-29E | Miller Bobcat 260 welder off service truck, "Eklund 406-555-0113" Painted On Side | MF21097266 | 4450 | Called in by neighbor | DD |
| 9 | 10 | BH-21-014 | Big Horn | 6/29/21 | 6/29/21 | Hank Yegen | NW SE 27-6S-31E, shop yard | 13 head baldy cows, brand G BAR G LEFT SHOULDER |   | 27300 | Insp notified | DD |
| 10 | 11 | BH-21-016 | Big Horn | 7/6/21 - 7/8/21 | 7/9/21 | Hank Fritzler | NE1/4 of SE1/4, Sec. 27, T6S R30E, off county road | Honda 7000 generator; Miller Bobcat 260 welder off service truck | EAMT 1482340; MF17041241 | 10150 | No leads | DD |
| 11 | 12 | BH-21-020 | Big Horn | 7/21/21 - 7/23/21 | 7/23/21 | Mark Foxley | SE NE 34-8S-39E, off county road | 16 head red hfrs, brand G BAR 6 LEFT SHOULDER |   | 30400 | No leads | DD |
| 12 | 13 | BH-21-022 | Big Horn | 10/1/21 - 10/2/21 | 10/2/21 | Rita Jellison | NE SW 36-2N-37E | Polaris Ranger side by side, gray; Deere Starfire GPS globe off tractor | 4XARTE990M8017974; PCGT320A065398 | 27050 | No leads | DD |
| 13 | 14 | BH-21-025 | Big Horn | 10/1/21 | 10/1/21 | Wanken Farms | NW1/4 of NE1/4, Sec. 35, T6S R36E | 8 head yrlg hfrs, brand N BAR N LEFT SHOULDER |   | 13200 | Open | DD |
| 14 | 15 | BH-21-029 | Big Horn | 10/10/21 - 10/11/21 | 10/12/21 | Leland Moldenhauer | SW4SW4 Sec 20 T4S R35E | 2 saddles &amp; misc tack from barn |   | 7150 |   | DD |
| 15 | 16 | MU-21-006 | Musselshell | 10/28/21 | 10/30/21 | Rita Grinde | SE NW 16-9N-28E | Deere Starfire GPS globe off tractor | PCGT321A011626 | 9200 | Recovered 2/6/22 | DD |

… (125 more rows in the original file)

**Table: raw\_inspector\_log** (231 rows)

| fid | source\_row | wpt | unit | time | E | N | county | kind | ref | owner | item | serial | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 1-0212 | 1 | 2021-01-12T02:20:48Z | 652914 | 5031111 | Carbon | THEFT | cb21-0028 | Myrna Rukstad | 3 hd geldings brand LAZY C RIGHT RIB |   |   |
| 2 | 3 | 1-0214 | 1 | 2021-01-15T16:32:50Z | 713516 | 5089797 | Yellowstone | CHECK |   |   |   |   | mark at scale house |
| 3 | 4 | 2-1383 | 2 | 2021-01-18T15:07:13Z | 713576 | 5089584 | Yellowstone | CHECK |   |   |   |   | mark at scale house |
| 4 | 5 | 3-0055 | 3 | 2021-01-21T14:24:12Z | 713513 | 5089792 | Yellowstone | CHECK |   |   |   |   | mark at scale house |
| 5 | 6 | 1-0216 | 1 | 2021-02-07T16:34:27Z | 677768 | 5100814 | Yellowstone | THEFT | yc21-00234 | S. Veltkamp | 19 hd blk steers brand K OVER D LEFT HIP |   | no tracks |
| 6 | 7 | 1-0217 | 1 | 2021-02-13T21:54:11Z | 316707 | 5007590 | Big Horn | THEFT |   | Ike Kallevig | 8 hd yrlg hfrs brand LAZY V LEFT HIP |   | no tracks |
| 7 | 8 | 2-1386 | 2 | 2021-02-19T18:32:04Z | 300619 | 5110589 | Yellowstone | THEFT | yc21-00351 | D. Fandrich | Wilson Ranch Hand stock trlr | 1W1MAF2A5JB083718 |   |
| 8 | 9 | 2-1389 | 2 | 2021-03-07T03:56:26Z | 277465 | 5120356 | Yellowstone | THEFT | YC 485/21 | Earl Erlenbush | Featherlite stock trlr, alum | 4fgl16206hc049864 | owner present |
| 9 | 10 | 3-0057 | 3 | 2021-03-07T23:51:06Z | 688063 | 5091793 | Yellowstone | THEFT |   | Ray Flaten | Featherlite stock trlr, alum | 4FGL16202GC013605 | gate cut |
| 10 | 11 | 1-0220 | 1 | 2021-03-14T14:13:12Z | 713515 | 5089794 | Yellowstone | CHECK |   |   |   |   | mark at scale house |
| 11 | 12 | 3-0059 | 3 | 2021-03-14T15:18:03Z | 713514 | 5089791 | Yellowstone | CHECK |   |   |   |   | mark at scale house |
| 12 | 13 | 2-1390 | 2 | 2021-03-15T14:01:22Z | 713576 | 5089585 | Yellowstone | CHECK |   |   |   |   | mark at scale house |
| 13 | 14 | 3-0062 | 3 | 2021-03-22T15:48:32Z | 732910 | 5088344 | Yellowstone | THEFT | yc21-00701 | Scheidecker Ranch | Featherlite stock trlr, alum |   | tracks to N gate |
| 14 | 15 | 3-0063 | 3 | 2021-03-30T23:17:16Z | 677081 | 5082240 | Yellowstone | THEFT | 21-00751 YC | R. Vinje | 3 hd yrlg hfrs brand D OVER D LEFT SHOULDER |   | owner present |
| 15 | 16 | 3-0066 | 3 | 2021-04-18T15:37:23Z | 785552 | 5116308 | Treasure | ESTRAY |   |   | 3 hd baldy str |   | held, no brand |

… (216 more rows in the original file)

**Table: raw\_claims** (150 rows)

| fid | source\_row | CLAIM\_NO | LINE | INSURED | MAIL\_CITY | MAIL\_ZIP | LOSS\_DT | RPT\_DT | LOSS\_COUNTY | LOSS\_LOC | ITEM | SERIAL | PAID | LE\_REPORT | LAT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | PSM-21-00118 | 1 | SJOSTROM CATTLE CO | COLUMBUS | 59019 | 2021-01-08 | 2021-01-20 | STILLWATER | SHOP YARD 5 MI SE RAPELJE | SKID STR BOBCAT S650 | AL1614745 | 32970 | sc21-0056 | 45.6799 |
| 2 | 3 | PSM-21-00134 | 1 | WILL &amp; SPOUSE SANDVIK | HUNTLEY | 59037 | 2021-01-12 | 2021-01-13 | YELLOWSTONE | PASTURE 7 MI SE ACTON | UTV POLARIS RANGER 1000 2014 | 4XARTE998E8-097350 | 15080 | YES | 45.8767 |
| 3 | 4 | PSM-21-00134 | 2 | WILL &amp; SPOUSE SANDVIK | HUNTLEY | 59037 | 2021-01-12 | 2021-01-13 | YELLOWSTONE | PASTURE 7 MI SE ACTON | WELDER MILLER BOBCAT 260 | MF21078122 | 4040 | YES | 45.8767 |
| 4 | 5 | PSM-21-00140 | 1 | VELTKAMP FARMS | LAUREL | 59044 | 2021-02-06 | 2021-02-10 | YELLOWSTONE | 8 MI N OF ACTON | LIVESTOCK 19 HD |   | 31510 | YC21-00234 | 45.5711 |
| 5 | 6 | PSM-21-00158 | 1 | ZUPANIK BROTHERS RANCH | BROADVIEW | 59015 | 2021-03-07 | 2021-03-08 | YELLOWSTONE | 5 MI NE OF BILLINGS | BATTERIES (4) |   | 0 | filed w/ SO | 46.1013 |
| 6 | 7 | PSM-21-00190 | 1 | RAY BEKKER | LAUREL | 59044 | 2021-04-03 | 2021-04-05 | YELLOWSTONE | SHOP YARD 6 MI NW SHEPHERD | SADDLES (2) AND TACK |   | 3990 | YC21-00812 | 46.016 |
| 7 | 8 | PSM-21-00231 | 1 | PETE &amp; SPOUSE ODEGARD | LAUREL | 59044 | 2021-04-18 | 2021-04-19 | YELLOWSTONE | PASTURE 5 MI NW ACTON | LIVESTOCK HORSES 3 |   | 4960 | YC21-01006 | 45.7037 |
| 8 | 9 | PSM-21-00270 | 1 | PARRISH RANCH | ABSAROKEE | 59001 | 2021-05-13 | 2021-05-20 | STILLWATER | SHOP YARD 4 MI SE COLUMBUS | SADDLES (2) AND TACK |   | 5820 | YES | 45.5306 |
| 9 | 10 | PSM-21-00281 | 1 | EKLUND ROD | ROUNDUP | 59072 | 2021-06-07 | 2021-06-21 | MUSSELSHELL | SHOP YARD 9 MI N MUSSELSHELL | WELDER MILLER BOBCAT 260 | MF21097266 | 3050 | mu-21-005 | 46.6473 |
| 10 | 11 | PSM-21-00299 | 1 | IVERSLIE FARMS | COLUMBUS | 59019 | 2021-07-15 | 2021-07-26 | STILLWATER | PASTURE 6 MI NW REED POINT | UTV POLARIS RANGER 1000 2014 | 4XARTE993E8095828 |   | YES | 45.6509 |
| 11 | 12 | PSM-21-00310 | 1 | MARK &amp; SPOUSE FOXLEY | HARDIN | 59034 | 2021-07-23 | 2021-07-28 | BIG HORN | PASTURE 26 MI SE LODGE GRASS | LIVESTOCK 16 HD |   | 26220 |   | 45.7551 |
| 12 | 13 | PSM-21-00337 | 1 | MASSEY BRETT | LAVINA | 59046 | 2021-08-16 | 2021-08-22 | GOLDEN VALLEY | NEAR LAVINA | GPS RECVR JD STARFIRE | PCGT314A049918 | 3340 | Golden Valley Co SO | 46.265 |
| 13 | 14 | PSM-21-00344 | 1 | KIRKEGAARD FARMS | BROADVIEW | 59015 | 2021-09-05 | 2021-09-17 | YELLOWSTONE | SHOP YARD 2 MI NW WORDEN | UTV POLARIS RANGER 1000 2018 | 4XARTE493J8092132 | 15170 | YES | 45.977 |
| 14 | 15 | PSM-21-00344 | 2 | KIRKEGAARD FARMS | BROADVIEW | 59015 | 2021-09-05 | 2021-09-17 | YELLOWSTONE | SHOP YARD 2 MI NW WORDEN | GENERATOR HONDA EU7000 | EAMT-1629516 | 3790 | YES | 45.977 |
| 15 | 16 | PSM-21-00366 | 1 | RITA JELLISON | HARDIN | 59034 | 2021-10-02 | 2021-10-08 | BIG HORN | SHOP YARD 27 MI NE CROW AGENCY | UTV POLARIS RANGER 1000 2021 | 4XARTE990M8017974 | 15450 | BH 21 022 | 45.8787 |

… (135 more rows and more columns in the original file)

**Table: raw\_claims\_notes** (7 rows)

| fid | source\_row | Field | Note |
|---|---|---|---|
| 1 | 2 | LINE | One line for each item on the claim |
| 2 | 3 | LE\_REPORT | As given by the insured on the phone |
| 3 | 4 | LAT / LON | WGS84, filled by our claims system |
| 4 | 5 | GEO\_LVL | L = pinned on the map by the adjuster at the loss. R = rooftop match, insured address of record. Z = ZIP code point |
| 5 | 6 | PAID | Net of deductible |
| 6 | 7 | RECOV\_DT | Date we were told the item was recovered |
| 7 | 8 | STATUS | WITHDRAWN = insured took the claim back, no theft |

**Table: raw\_tieline\_pairs** (209 rows)

| fid | source\_row | record\_a | source\_a | record\_b | source\_b | score |
|---|---|---|---|---|---|---|
| 1 | 2 | YC21-00108 | RMS | PSM-21-00134 | CLAIM | 0.999 |
| 2 | 3 | YC22-01081 | RMS | PSM-22-00261 | CLAIM | 0.999 |
| 3 | 4 | YC25-01532 | RMS | PSM-25-00485 | CLAIM | 0.998 |
| 4 | 5 | CB24-0052 | RMS | 1-0292 | INSP | 0.998 |
| 5 | 6 | CB23-0232 | RMS | PSM-23-00535 | CLAIM | 0.998 |
| 6 | 7 | YC25-00056 | RMS | PSM-25-00138 | CLAIM | 0.998 |
| 7 | 8 | SC25-0018 | RMS | PSM-25-00201 | CLAIM | 0.998 |
| 8 | 9 | YC22-02135 | RMS | 3-0105 | INSP | 0.998 |
| 9 | 10 | YC22-02084 | RMS | PSM-22-00509 | CLAIM | 0.998 |
| 10 | 11 | SC25-0244 | RMS | PSM-25-00508 | CLAIM | 0.998 |
| 11 | 12 | YC25-02185 | RMS | PSM-25-00594 | CLAIM | 0.998 |
| 12 | 13 | YC22-00088 | RMS | 2-1411 | INSP | 0.998 |
| 13 | 14 | YC25-03256 | RMS | PSM-25-00676 | CLAIM | 0.998 |
| 14 | 15 | YC24-01468 | RMS | PSM-24-00674 | CLAIM | 0.997 |
| 15 | 16 | CB25-0270 | RMS | 2-1520 | INSP | 0.997 |

… (194 more rows in the original file)

**Table: source\_rows** (1,923 rows)

| fid | source\_file | sheet | source\_row | source\_key | what\_became\_of\_it | incident\_no | item\_id | recovery\_id |
|---|---|---|---|---|---|---|---|---|
| 1 | SO\_RMS\_export\_20260202.xlsx | CASES | 2 | SC21-0056 supp 0 | Counted | MB-2021-005 |   |   |
| 2 | SO\_RMS\_export\_20260202.xlsx | CASES | 3 | CB21-0028 supp 0 | Counted | MB-2021-007 |   |   |
| 3 | SO\_RMS\_export\_20260202.xlsx | CASES | 4 | YC21-00108 supp 0 | Counted | MB-2021-006 |   |   |
| 4 | SO\_RMS\_export\_20260202.xlsx | CASES | 5 | YC21-00207 supp 0 | Counted | MB-2021-002 |   |   |
| 5 | SO\_RMS\_export\_20260202.xlsx | CASES | 6 | SC21-0078 supp 0 | Counted | MB-2021-003 |   |   |
| 6 | SO\_RMS\_export\_20260202.xlsx | CASES | 7 | YC21-00234 supp 0 | Counted | MB-2021-008 |   |   |
| 7 | SO\_RMS\_export\_20260202.xlsx | CASES | 8 | YC21-00275 supp 0 | Counted | MB-2021-013 |   |   |
| 8 | SO\_RMS\_export\_20260202.xlsx | CASES | 9 | YC21-00351 supp 0 | Counted | MB-2021-010 |   |   |
| 9 | SO\_RMS\_export\_20260202.xlsx | CASES | 10 | YC21-00374 supp 0 | Counted | MB-2021-011 |   |   |
| 10 | SO\_RMS\_export\_20260202.xlsx | CASES | 11 | YC21-00448 supp 0 | Counted | MB-2021-017 |   |   |
| 11 | SO\_RMS\_export\_20260202.xlsx | CASES | 12 | YC21-00485 supp 0 | Counted | MB-2021-021 |   |   |
| 12 | SO\_RMS\_export\_20260202.xlsx | CASES | 13 | YC21-00560 supp 0 | Counted | MB-2021-020 |   |   |
| 13 | SO\_RMS\_export\_20260202.xlsx | CASES | 14 | YC21-00617 supp 0 | Counted | MB-2021-019 |   |   |
| 14 | SO\_RMS\_export\_20260202.xlsx | CASES | 15 | YC21-00617 supp 1 | Supplement, rolled into the case | MB-2021-019 |   |   |
| 15 | SO\_RMS\_export\_20260202.xlsx | CASES | 16 | YC21-00701 supp 0 | Counted | MB-2021-014 |   |   |

… (1,908 more rows in the original file)

## Missing\_items\_for\_deputies.xlsx

[Open the file](output/Missing_items_for_deputies.xlsx) · Excel workbook, 19 KB

**Sheet: Missing items**

| Numbered items still missing as of January 31, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Law enforcement only. 224 items are missing. The list has 225 rows because one of the two Honda generators from TR-23-004 was recovered and the card does not say which. |   |   |   |   |   |   |   |
| If you find one, run the number, then call the agency whose case number is shown. Yellowstone, Stillwater and Carbon cases start YC, SC and CB. Treasure, Musselshell and Big Horn cards start TR, MU and BH. PSM is a Prairie Shield claim. A number like 1-0281 is an inspector waypoint. |   |   |   |   |   |   |   |
| Kind | VIN, PIN or serial | Description | Stolen on or after | County | Case or report numbers | Note | Incident |
| Car hauler trailer | 4P5CC2021F1086140 | 2015 PJ CCF2 car hauler, 20 ft, white | 2024-12-22 | Yellowstone | YC24-02399 |   | MB-2024-104 |
| Car hauler trailer | 4P5CC2021M1078780 | 2021 PJ CCF2 car hauler, 20 ft, red | 2021-05-02 | Yellowstone | YC21-01072 |   | MB-2021-033 |
| Car hauler trailer | 4P5CC2022G1072040 | 2016 PJ CCF2 car hauler, 20 ft, blue | 2023-08-05 | Yellowstone | YC23-01847, 2-1463 |   | MB-2023-063 |
| Car hauler trailer | 4P5CC2023F1040955 | 2015 PJ CCF2 car hauler, 20 ft, gray | 2023-01-12 | Yellowstone | YC23-00143 |   | MB-2023-005 |
| Car hauler trailer | 4P5CC2025G1063185 | 2016 PJ CCF2 car hauler, 20 ft, black | 2025-12-27 | Yellowstone | YC25-03387 |   | MB-2025-115 |
| Car hauler trailer | 4P5CC2025N1068478 | 2022 PJ CCF2 car hauler, 20 ft, green | 2022-09-07 | Yellowstone | YC22-01623 |   | MB-2022-046 |
| Car hauler trailer | 4P5CC2025R1008495 | 2024 PJ CCF2 car hauler, 20 ft | 2024-12-07 | Treasure | TR-24-016 |   | MB-2024-105 |
| Car hauler trailer | 4P5CC2026G1006901 | 2016 PJ CCF2 car hauler, 20 ft, green | 2022-11-21 | Stillwater | SC22-0216, PSM-22-00391 |   | MB-2022-056 |
| Car hauler trailer | 4P5CC2026H1035185 | 2017 PJ CCF2 car hauler, 20 ft, red | 2021-05-08 | Yellowstone | YC21-01232 |   | MB-2021-029 |
| Car hauler trailer | 4P5CC2027S1050768 | 2025 PJ CCF2 car hauler, 20 ft, red | 2025-05-01 | Carbon | CB25-0199, PSM-25-00445 |   | MB-2025-050 |
| Car hauler trailer | 4P5CC2028G1064346 | 2016 PJ CCF2 car hauler, 20 ft, white | 2023-11-17 | Yellowstone | YC23-02939 |   | MB-2023-088 |
| Car hauler trailer | 4P5CC2028N1065512 | 2022 PJ CCF2 car hauler, 20 ft, black | 2022-09-22 | Stillwater | SC22-0183 |   | MB-2022-049 |
| Dump trailer | 16VCX2020G3081262 | 2016 Big Tex 14LX dump trailer, black | 2022-02-08 | Big Horn | BH-22-008 |   | MB-2022-012 |
| Dump trailer | 16VCX2020K3044592 | 2019 Big Tex 14LX dump trailer, black | 2021-05-02 | Yellowstone | YC21-01072 |   | MB-2021-033 |
| Dump trailer | 16VCX2020L3049664 | 2020 Big Tex 14LX dump trailer, black | 2023-02-02 | Carbon | CB23-0063, PSM-23-00157 |   | MB-2023-008 |
| Dump trailer | 16VCX2020M3088126 | 2021 Big Tex 14LX dump trailer, white | 2023-07-18 | Carbon | CB23-0282, PSM-23-00576 |   | MB-2023-054 |
| Dump trailer | 16VCX2021H3059966 | 2017 Big Tex 14LX dump trailer, white | 2023-02-02 | Carbon | CB23-0063 |   | MB-2023-009 |
| Dump trailer | 16VCX2021K3005137 | 2019 Big Tex 14LX dump trailer, red | 2024-08-11 | Carbon | CB24-0264 | Stolen more than once | MB-2024-064 |
| Dump trailer | 16VCX2021P3035939 | 2023 Big Tex 14LX dump trailer, gray | 2025-12-07 | Big Horn | BH-25-051 |   | MB-2025-112 |
| Dump trailer | 16VCX2022G3064785 | 2016 Big Tex 14LX dump trailer, blue | 2021-07-01 | Carbon | CB21-0098 |   | MB-2021-042 |
| Dump trailer | 16VCX2022G3076676 | 2016 Big Tex 14LX dump trailer, red | 2023-04-18 | Yellowstone | YC23-00906, PSM-23-00321 |   | MB-2023-029 |
| Dump trailer | 16VCX2022N3047756 | 2022 Big Tex 14LX dump trailer | 2025-03-19 | Yellowstone | 2-1515 |   | MB-2025-021 |
| Dump trailer | 16VCX2022R3017808 | 2024 Big Tex 14LX dump trailer, white | 2024-04-07 | Yellowstone | YC24-00594 |   | MB-2024-024 |
| Dump trailer | 16VCX2023G3002036 | 2016 Big Tex 14LX dump trailer, red | 2024-07-13 | Yellowstone | YC24-01196 |   | MB-2024-057 |
| Dump trailer | 16VCX2023G3080705 | 2016 Big Tex 14LX dump trailer, green | 2025-05-27 | Treasure | TR-25-004 |   | MB-2025-044 |
| Dump trailer | 16VCX2023J3078105 | 2018 Big Tex 14LX dump trailer, white | 2026-01-19 | Big Horn | BH-26-010 |   | MB-2026-002 |
| Dump trailer | 16VCX2024S3022773 | 2025 Big Tex 14LX dump trailer, blue | 2025-07-23 | Yellowstone | YC25-02185, PSM-25-00594 |   | MB-2025-066 |
| Dump trailer | 16VCX2025E3017196 | 2014 Big Tex 14LX dump trailer, red | 2021-07-09 | Yellowstone | YC21-01587 |   | MB-2021-041 |
| Dump trailer | 16VCX2025J3054999 | 2018 Big Tex 14LX dump trailer, blue | 2021-11-05 | Stillwater | SC21-0249 |   | MB-2021-061 |
| Dump trailer | 16VCX2025M3015821 | 2021 Big Tex 14LX dump trailer, white | 2022-02-21 | Yellowstone | YC22-00385, PSM-22-00155 |   | MB-2022-007 |
| Dump trailer | 16VCX2026G3045009 | 2016 Big Tex 14LX dump trailer, blue | 2024-10-21 | Musselshell | MU-24-040 |   | MB-2024-079 |
| Dump trailer | 16VCX2026M3096828 | 2021 Big Tex 14LX dump trailer, white | 2022-06-05 | Yellowstone | YC22-00940 |   | MB-2022-028 |
| Dump trailer | 16VCX2027J3035919 | 2018 Big Tex 14LX dump trailer, gray | 2022-09-24 | Carbon | CB22-0250 |   | MB-2022-047 |
| Dump trailer | 16VCX2029G3045165 | 2016 Big Tex 14LX dump trailer, black | 2023-09-29 | Musselshell | MU-23-016 |   | MB-2023-073 |
| Dump trailer | 16VCX2029H3013186 | 2017 Big Tex 14LX dump trailer, black | 2021-09-22 | Stillwater | SC21-0233 |   | MB-2021-048 |
| Dump trailer | 16VCX2029K3051542 | 2019 Big Tex 14LX dump trailer, white | 2024-11-13 | Carbon | CB24-0459 |   | MB-2024-095 |
| Dump trailer | 16VCX2029P3051371 | 2023 Big Tex 14LX dump trailer, gray | 2024-11-13 | Carbon | CB24-0407 |   | MB-2024-099 |
| Dump trailer | 16VCX2029P3067523 | 2023 Big Tex 14LX dump trailer, green | 2023-05-24 | Yellowstone | YC23-01337, BH-23-015, 1-0275 |   | MB-2023-045 |
| Dump trailer | 16VCX202XE3049335 | 2014 Big Tex 14LX dump trailer, blue | 2025-01-11 | Musselshell | MU-25-003 |   | MB-2025-002 |
| Dump trailer | 16VCX202XJ3023988 | 2018 Big Tex 14LX dump trailer, gray | 2023-04-01 | Yellowstone | YC23-00716 |   | MB-2023-036 |
| Dump trailer | 16VCX202XL3082462 | 2020 Big Tex 14LX dump trailer, black | 2025-05-27 | Yellowstone | YC25-01766, BH-25-012 |   | MB-2025-041 |
| Four-wheeler | 1HFTE46K0K4037954 | 2019 Honda Rancher 420, blue | 2022-02-24 | Yellowstone | YC22-00499 |   | MB-2022-014 |
| Four-wheeler | 1HFTE46K0L4058496 | 2020 Honda Rancher 420, white | 2024-03-08 | Yellowstone | YC24-00250 |   | MB-2024-018 |
| Four-wheeler | 1HFTE46K1J4076938 | 2018 Honda Rancher 420, green | 2025-04-12 | Yellowstone | YC25-01071, PSM-25-00355 |   | MB-2025-037 |
| Four-wheeler | 1HFTE46K1M4082954 | 2021 Honda Rancher 420, gray | 2025-04-24 | Yellowstone | YC25-01186, PSM-25-00424 |   | MB-2025-030 |
| Four-wheeler | 1HFTE46K3L4059772 | 2020 Honda Rancher 420, green | 2022-07-18 | Yellowstone | YC22-01308, PSM-22-00281 |   | MB-2022-035 |
| Four-wheeler | 1HFTE46K6K4094367 | 2019 Honda Rancher 420, red | 2025-01-13 | Yellowstone | YC25-00164, 1-0328 |   | MB-2025-006 |
| Four-wheeler | 1HFTE46K6M4087941 | 2021 Honda Rancher 420, gray | 2021-07-02 | Carbon | CB21-0139 |   | MB-2021-040 |
| Four-wheeler | 1HFTE46K7F4045815 | 2015 Honda Rancher 420, green | 2023-10-07 | Carbon | CB23-0345 |   | MB-2023-084 |
| Four-wheeler | 1HFTE46K7R4004914 | 2024 Honda Rancher 420, black | 2025-06-19 | Stillwater | SC25-0332 |   | MB-2025-054 |
| Four-wheeler | 1HFTE46K8F4050733 | 2015 Honda Rancher 420, gray | 2023-12-19 | Yellowstone | YC23-03062 |   | MB-2023-100 |
| Four-wheeler | 1HFTE46K8L4029764 | 2020 Honda Rancher 420, white | 2023-07-06 | Yellowstone | YC23-01659 |   | MB-2023-052 |
| Four-wheeler | 1HFTE46K9F4011911 | 2015 Honda Rancher 420, white | 2025-08-01 | Musselshell | MU-25-020 |   | MB-2025-078 |
| Four-wheeler | 1HFTE46K9R4004901 | 2024 Honda Rancher 420, white | 2025-11-10 | Big Horn | BH-25-044 |   | MB-2025-108 |
| Four-wheeler | 1HFTE46KXF4047719 | 2015 Honda Rancher 420, gray | 2024-09-30 | Stillwater | SC24-0227 |   | MB-2024-073 |
| Four-wheeler | 1HFTE46KXF4095463 | 2015 Honda Rancher 420, green | 2023-04-10 | Treasure | TR-23-001 |   | MB-2023-030 |

… (169 more rows in the original file)

## Note\_to\_Lt\_Ramos.docx

[Open the file](output/Note_to_Lt_Ramos.docx) · Word document, 41 KB

To: Lt. Kimberly Ramos, Commander, Midland Basin Ag Crime Task Force  
From: Priya Marshall, Rimrock Shared Analyst Service  
Date: February 20, 2026

The members' database is ready for the laptops, with one change from what you asked: **the intelligence cards are in a separate restricted file, not on the laptops.** The six counties had **467 thefts** from January 2021 through January 2026, and **224 numbered items are still missing**.

#### What I need you to decide or do

| **What**                                             | **My advice**                                                                                                                                                                                                                                                                                             | **By**         |
|------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| **1. Two cards run out next week**                   | IC-0080 reaches five years on February 24 and IC-0084 on February 27. Have each reviewed with the submitting deputy, and write down who, the date and why it stays. Otherwise take it out that day.                                                                                                       | Feb. 24 and 27 |
| **2. Who may open the intelligence file**            | The federal rule our agreement follows (28 CFR Part 23) lets a card go only to an officer who needs it for a case, with a record each time. A copy on every laptop can't do that. Name in writing who may open the file, and keep it on one locked computer. It has a log for each time a card is shared. | Mar. 2         |
| **3. The 23 cards I held back**                      | I loaded 37 of the 60. Sixteen had passed five years without a proper review, and the rule says those must go. Seven state no crime. I advise removing all 23 from use, including from your original spreadsheet. I have deleted nothing. Details are on page 3.                                          | Mar. 2         |
| **4. Names for Prairie Shield**                      | Please say no. See below.                                                                                                                                                                                                                                                                                 | Your reply     |
| **5. TieLine's automatic plan**                      | Tell Joe Gonzales no. See question 5.                                                                                                                                                                                                                                                                     | Your reply     |
| **6. Thirty-one thefts only in the inspectors' log** | No sheriff's report or claim matches them. Reggie says he usually didn't change the line when an owner called it a mistake. I counted them, so please ask him to go through the list before he retires in March. It is in things_to_fix in the members' database.                                         | Mar. 2         |

##### Abebe's question

Intelligence cards can go only to law enforcement. The one exception is an immediate danger to life or property, and watching for suspects isn't that. Our agreement also bars giving an associate anything that identifies a person. A card is a suspicion, not a finding. You could send him this:

> *“Abebe, I can't share names from our intelligence cards. Federal rules limit them to law enforcement. What I can give you is the associates' file, with the VIN or serial number of every numbered item still missing. If an adjuster runs across one, call the sheriff's office with the incident number and we will take it from there.”*

#### Your five questions

##### 1. Thefts by county and year

| **County**           | **2021** | **2022** | **2023** | **2024** | **2025** | **Jan. 2026** | **Total** |
|----------------------|----------|----------|----------|----------|----------|---------------|-----------|
| Big Horn             | 12       | 8        | 14       | 13       | 18       | 5             | 70        |
| Carbon               | 7        | 12       | 12       | 20       | 16       | 1             | 68        |
| Musselshell          | 7        | 5        | 9        | 16       | 15       | 0             | 52        |
| Stillwater           | 10       | 6        | 15       | 15       | 17       | 0             | 63        |
| Treasure             | 2        | 6        | 8        | 7        | 3        | 0             | 26        |
| Yellowstone          | 30       | 31       | 42       | 39       | 46       | 0             | 188       |
| **All six counties** | **68**   | **68**   | **100**  | **110**  | **115**  | **6**         | **467**   |

Each theft is counted once, however many people reported it, in the county where it happened. Six were written up by two sheriff's offices. Of the 467, 31 come only from the inspectors' log and 6 only from a claim. Four are attempts where nothing was taken.

##### 2. Numbered items still missing

**224 of 309** were still missing on January 31. The biggest groups are stock trailers (57), side-by-sides (38) and dump trailers (29). The printable list for deputies is Missing_items_for_deputies.xlsx. It has 225 lines because one of two Honda generators on card TR-23-004 came back and the card doesn't say which.

##### 3. Thefts within one mile of each camera place

| **Place**                       | **Thefts within a mile** | **Of those, known only to the section** |
|---------------------------------|--------------------------|-----------------------------------------|
| A. Pompeys Pillar pullout       | 7                        | 1                                       |
| B. Huntley Project canal bridge | 8                        | 2                                       |
| C. Hwy 3 south of Broadview     | 7                        | 1                                       |
| D. Rapelje Road                 | 6                        | 1                                       |
| E. US 310 north of Fromberg     | 4                        | 0                                       |
| F. Old Hwy 87 north of Hardin   | 7                        | 1                                       |

B has the most, but A, B, C, D and F are too close for the count alone to choose between them. E is the clear low. “Known only to the section” means the theft could be up to about three-quarters of a mile from where I placed it.

##### 4. Intelligence cards due for review by June 30

Seven: IC-0080 (February 24), IC-0084 (February 27), IC-0088 (April 14), IC-0032 (May 3), IC-0091 (May 27), IC-0029 (June 8) and IC-0094 (June 22). These are besides the 16 already past due.

##### 5. How TieLine did at 0.85, and whether to sign

It would have merged 114 pairs without anyone looking. **104 were right and 10 were wrong.** Six of the wrong ones were the same ranch hit twice, weeks apart. Four were neighbors hit the same night. Those ten thefts would have vanished from the count. It would also have left 124 of our 228 true matches unmerged. Keep using TieLine's list as a lead, and have a person decide each one. The whole five-year list was 209 pairs, so it is a small job each quarter.

#### Other things to fix before March 2

- **Clear 41 recovered items.** They turned up, but the sheriffs' export (30) or the east county cards (11) don't show it. If a stolen entry is still active, an owner could be stopped with his own trailer. Each office should confirm and clear its own.

- **Correct 10 mistyped VINs in sheriffs' records.** Seven of those items are still missing. A stolen entry made from the wrong number won't match when a deputy runs the right one. Both lists are in the members' database under things_to_fix.

- **Lock down the laptops.** The members' file holds owners' names, phone numbers and some driver's license numbers. Every laptop needs a password and an encrypted drive.

- **Ask Treasure County which generator came back** (TR-23-004).

#### The 23 cards I held back

**Past five years (16):** IC-0020, 0026, 0027, 0031, 0036, 0043, 0044, 0045, 0048, 0055, 0059, 0064, 0065, 0069, 0070 and 0076. Three of these (0020, 0027 and 0036) were reviewed, but after the five years had already run out. Four have a log entry that isn't a review, such as “looked at” or a spelling fix. Saving a card again doesn't count.

**No crime stated (7):** IC-0128, 0129, 0140, 0150, 0154, 0157 and 0160. The rule requires reasonable suspicion of a crime. These cards describe relatives, a landlord, a newcomer, or people at church, a protest or a public meeting.

I also left a note off three cards I did load (IC-0151, 0155 and 0163). Each was about politics or religion and had nothing to do with the theft.

#### About the files

**The map** is safe for the newspaper. It shows counts in 12-mile squares, with no owners, ranches, exact spots or camera places. Please keep the camera list private.

**The associates' file** has only what Schedule B allows. That includes brands. A brand can be looked up to find the owner, and the agreement also says nothing may identify one. Tell me if you want brands out before you send it.

**The members' database** has the five questions saved for Elijah. He changes the dates in one table and opens them again. Question 4 runs there on card numbers and dates alone. Everything you sent can be traced to what became of it, and no one's records were changed.

**Locations.** Reggie's yellow GPS unit was on an older map setting until its 2024 repair, which put its points about 700 feet off. I corrected them. About 5 in 100 thefts are known only to a township or a written description.

**What I left out of the count:** eight reports that turned out to be no theft, and four claims from outside the six counties.

## Theft\_map\_2021-2026.pdf

[Open the file](output/Theft_map_2021-2026.pdf) · PDF, 221 KB

```
Thefts in each square
Each square is about 12 miles on a side
None reported
1 to 4
5 to 9
10 to 14
15 or more
Thefts by year
Had something stolen?
Call your county sheriff's office or
your district livestock inspector. Have
the VIN or serial number ready.
2021
2022
2023
2024
2025
2026
(Jan. only)
68
68
100
110
115
6
20 miles
Where ag thefts have happened
467 thefts and attempted thefts reported in six counties, January 2021 through January 2026
From sheriffs' reports, livestock inspectors and insurance claims. Each theft is counted once; unfounded reports are left out. County lines follow township lines and are approximate.
Midland Basin Ag Crime Task Force, February 2026
```
