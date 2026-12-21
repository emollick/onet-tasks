# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-05-11\_morris\_what\_we\_need.eml

[Open the file](inputs/2026-05-11_morris_what_we_need.eml) · email, 2 KB

```
From: Anna Morris <amorris@tolliverwater.org>
To: Stephanie McDonald <smcdonald@burntforkwater.com>
Cc: Joshua Hunter <jhunter@tolliverwater.org>
Date: Mon, 11 May 2026 16:48:12 -0400
Subject: Lead model: what we need before June 2

Stephanie,

Thanks for sending Minh's write-up. Before I put our name on it I need to know how it will do on houses nobody has looked at yet. One of our council members taught statistics and she will ask.

We will use it for three things.

1. The council packet for June 2. I need one number for how many lead lines are left among the lines we have not field verified, and an honest range around it. A lead line is any line with lead on the utility side or the customer side. Galvanized is being counted separately with Amanda, so leave it out.

2. The summer digs. Darnell's crew has 400 two-point potholes starting June 15, all on lines we have not been to. I want the 400 that will turn up the most lead, and I want to tell council roughly how many to expect.

3. Letters. For lines we have not been to but are confident about, we will write to the owner and say the line is not lead. I told council that no more than 1 in 50 of those letters would be wrong. Within that I would like to send as many as we can, because every house we can't clear stays on the filter program.

The 1,803 homes that had been field verified with no lead by the end of December got their letters in January, so those are done.

Joshua can't pull anything new this week. He is at the GIS conference, so please work from the April 17 extract.

Anna

Anna Morris
Director, City of Tolliver Water Department
Tolliver, Georgia
```

## data\_dictionary.xlsx

[Open the file](inputs/data_dictionary.xlsx) · Excel workbook, 9 KB

**Sheet: service\_lines**

| field | type | meaning |
|---|---|---|
| line\_id | text | City service line number. One row per line. |
| address | text | Service address |
| neighborhood | text | Planning neighborhood |
| block\_id | text | Run of services off one stretch of main, usually tapped within a few years of each other |
| main\_id | text | Water main the line is tapped from |
| main\_year | year | Year the present main was laid. Where a main has been renewed this is the renewal year. |
| main\_material | text | Material of the present main |
| x\_ft, y\_ft | feet | State plane position of the meter box |
| year\_built | year | Year the present house was built, from the county tax digest. 0 = not on the digest. |
| tap\_year | year | Year of the tap ledger entry. 0 = no ledger entry found. |
| service\_size\_in | inches | Nominal size |
| setter\_year | year | Year the meter setter was changed in the AMR meter project, 2009 to 2013 (spec W-114: new setter with 24 in. of new copper each side). 0 = original setter. |
| owner\_occ | Y/N | Homestead exemption on file |
| market\_value | dollars | County fair market value, 2025 digest |
| record\_material | text | Pipe material on the City record for the line. Loaded from tap cards, kept up by City GIS. |
| verified | Y/N | Y = at least one row in field\_verifications as of 17 April 2026 |

**Sheet: field\_verifications**

| field | type | meaning |
|---|---|---|
| work\_order | text | City work order |
| line\_id | text | Matches service\_lines. A line can have more than one visit. |
| verified\_on | date | Date of the field visit |
| program | text | Why the crew was there. See the programs sheet. |
| method | text | Pit visual or Pothole - 2 point. See the field procedures. |
| utility\_side | text | Material seen, main to meter |
| customer\_side | text | Material seen, meter to house |
| crew | text | MS = City meter shop, OUC = Oliver Utility Contracting |
| notes | text | As keyed by the crew |

**Sheet: programs**

| program | years | how addresses were chosen |
|---|---|---|
| Main break | 2022-2026 | Whatever services come off a main that broke and was dug up |
| Targeted 2023 | 2023 | Picked by the City from the five pre-1950 neighborhoods: lead tap cards, missing tap cards, and homes whose 2022 tap samples ran high |
| Meter shop | 2022-2025 | Meter work, by reading route |
| Complaint | 2022-2026 | Customer called about the water or a sample came back high |
| Random 2025 | 2025 | The 2025 random draw. See random\_draw\_2025.xlsx. |
| QA re-dig | 2022-2026 | Second visits under section 5 of the field procedures |

**Sheet: gis\_edit\_log**

| field | type | meaning |
|---|---|---|
| edit\_id | number | Runs in time order |
| edited\_at | datetime | When the change was saved |
| user | text | jhunter, hhill = City GIS; batch = file load |
| line\_id | text | Matches service\_lines |
| field | text | Field in service\_lines that was changed |
| old\_value, new\_value | text | Before and after |
| reason | text | Free text, optional |
| The log covers every change to service\_lines since January 2022. |   |   |

## field\_verification\_procedures.pdf

[Open the file](inputs/field_verification_procedures.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Contract 22-W-07  Exhibit C  rev 4
Page 1
Field verification procedures: service line material
Oliver Utility Contracting for the City of Tolliver Water Department
Contract 22-W-07, Exhibit C, revision 4, 9 January 2025
Prepared by Darnell Oliver, field superintendent
1. Scope
These procedures cover crews recording the material of water service lines for the City, including
City meter shop staff. Record the utility side (main to meter) and the customer side (meter to
house) separately. Use one of: Lead, Copper, Galvanized, Plastic.
2. Pit visual
Open the meter box. Pump and clean it out until the pipe is clear on both sides of the setter.
Identify the pipe by scratch and magnet where it enters and leaves the box. That is normally 10 to
14 inches of pipe on each side.
Do not dig outside the box. The box is in the right of way, so no owner signature is needed. A
two-person crew does 14 to 18 in a day.
3. Two-point pothole
Vacuum excavate one hole on the utility side and one on the customer side, each at least 4 feet
from the edge of the box. Expose the pipe, identify it by scratch and magnet, photograph it, backfill
and restore.
The customer-side hole is on private property. Except for QA work (section 5) and emergencies,
get form W-31 signed by the owner first. A tenant cannot sign. A crew does 5 to 7 in a day.
Pit visual
Two-point pothole
Where
Inside the meter box
4 ft or more from the box, both sides
Owner signature
No
Yes, form W-31
Crew output
14 to 18 a day
5 to 7 a day
Unit price, 2026
$62
$485
4. Random sample, 2025
Work the drawn list. Do a two-point pothole where the owner signs. If the owner does not sign after
three contacts, do a pit visual. If the box cannot be found or opened, note the reason and move
on.
5. Quality control
Every fifth pit visual, counted in date and work order sequence across all programs, is followed by
a two-point pothole on the same line, whatever the pit visual showed. These are keyed as QA
re-dig. The City serves a 10-day entry notice for them, so form W-31 is not needed.

--- page 2 of 2 ---
Contract 22-W-07  Exhibit C  rev 4
Page 2
6. Keying results
Key results to the City work order the same day. Do not change an earlier visit. If a second visit
finds something different, key it as a new work order.
Photographs go to the job folder under the work order number.
7. Safety and restoration
Call 811 at least three working days before any excavation. Plate or backfill every hole before
leaving. Where lead is found, leave the pipe undisturbed, flush for 15 minutes at the hose bib with
the owner present and leave the City pitcher filter and leaflet.
```

## field\_verifications.csv

[Open the file](inputs/field_verifications.csv) · CSV table, 223 KB

| work\_order | line\_id | verified\_on | program | method | utility\_side | customer\_side | crew | notes |
|---|---|---|---|---|---|---|---|---|
| WO22-0313 | SL-18344 | 2022-06-28 | Main break | Pothole - 2 point | Copper | Copper | OUC-C |   |
| WO22-0315 | SL-15284 | 2022-07-05 | Meter shop | Pit visual | Copper | Copper | MS-2 | rain, pit pumped |
| WO22-0317 | SL-12692 | 2022-07-07 | Meter shop | Pit visual | Copper | Copper | MS-3 |   |
| WO22-0319 | SL-12616 | 2022-07-08 | Meter shop | Pit visual | Copper | Copper | MS-1 | box reset |
| WO22-0321 | SL-13141 | 2022-07-11 | Meter shop | Pit visual | Lead | Lead | MS-1 | traffic control on street |
| WO22-0323 | SL-19248 | 2022-07-11 | Meter shop | Pit visual | Lead | Lead | MS-3 |   |
| WO22-0325 | SL-12109 | 2022-07-12 | Meter shop | Pit visual | Copper | Copper | MS-2 |   |
| WO22-0326 | SL-14511 | 2022-07-12 | Meter shop | Pit visual | Copper | Copper | MS-1 |   |
| WO22-0329 | SL-10419 | 2022-07-13 | Meter shop | Pit visual | Copper | Copper | MS-3 | rain, pit pumped |
| WO22-0330 | SL-17569 | 2022-07-13 | Meter shop | Pit visual | Copper | Copper | MS-2 | rain, pit pumped |
| WO22-0331 | SL-10673 | 2022-07-14 | Meter shop | Pit visual | Copper | Copper | MS-1 |   |
| WO22-0334 | SL-15854 | 2022-07-14 | Meter shop | Pit visual | Copper | Copper | MS-3 |   |
| WO22-0335 | SL-13834 | 2022-07-15 | Meter shop | Pit visual | Copper | Lead | MS-3 | roots |
| WO22-0336 | SL-13528 | 2022-07-15 | Meter shop | Pit visual | Copper | Copper | MS-2 |   |
| WO22-0338 | SL-17669 | 2022-07-15 | Meter shop | Pit visual | Copper | Copper | MS-2 |   |
| WO22-0339 | SL-14606 | 2022-07-18 | Meter shop | Pit visual | Copper | Galvanized | MS-2 |   |
| WO22-0342 | SL-16637 | 2022-07-21 | Main break | Pothole - 2 point | Copper | Copper | OUC-B | traffic control on street |
| WO22-0345 | SL-11783 | 2022-07-22 | Meter shop | Pit visual | Copper | Copper | MS-2 |   |
| WO22-0347 | SL-12192 | 2022-07-22 | Meter shop | Pit visual | Copper | Copper | MS-2 |   |
| WO22-0349 | SL-17976 | 2022-07-25 | Meter shop | Pit visual | Copper | Copper | MS-1 | old galv. stub abandoned |
| WO22-0350 | SL-12557 | 2022-07-25 | Meter shop | Pit visual | Copper | Copper | MS-2 |   |
| WO22-0353 | SL-10233 | 2022-07-26 | Main break | Pothole - 2 point | Copper | Copper | OUC-C | box reset |
| WO22-0356 | SL-17816 | 2022-07-26 | Meter shop | Pit visual | Copper | Copper | MS-3 |   |
| WO22-0358 | SL-17357 | 2022-07-26 | Meter shop | Pit visual | Copper | Copper | MS-3 |   |
| WO22-0359 | SL-16029 | 2022-07-27 | Meter shop | Pit visual | Copper | Copper | MS-1 |   |
| WO22-0362 | SL-16674 | 2022-07-27 | Meter shop | Pit visual | Copper | Copper | MS-3 |   |
| WO22-0363 | SL-18648 | 2022-07-27 | Meter shop | Pit visual | Copper | Copper | MS-3 |   |
| WO22-0366 | SL-16124 | 2022-07-28 | Main break | Pothole - 2 point | Copper | Galvanized | OUC-C |   |
| WO22-0369 | SL-16133 | 2022-07-28 | Meter shop | Pit visual | Copper | Lead | MS-1 | roots |
| WO22-0371 | SL-14994 | 2022-07-29 | Main break | Pothole - 2 point | Copper | Copper | OUC-A |   |
| WO22-0372 | SL-13544 | 2022-07-29 | Meter shop | Pit visual | Copper | Copper | MS-3 |   |
| WO22-0373 | SL-18537 | 2022-07-29 | Meter shop | Pit visual | Lead | Lead | MS-3 | traffic control on street |
| WO22-0374 | SL-19248 | 2022-07-29 | QA re-dig | Pothole - 2 point | Lead | Lead | OUC-C | QA |
| WO22-0377 | SL-17817 | 2022-08-01 | Meter shop | Pit visual | Lead | Lead | MS-1 |   |
| WO22-0378 | SL-15058 | 2022-08-01 | Meter shop | Pit visual | Copper | Copper | MS-3 | near driveway apron |
| WO22-0380 | SL-16537 | 2022-08-02 | Meter shop | Pit visual | Copper | Copper | MS-1 |   |
| WO22-0381 | SL-15708 | 2022-08-03 | Main break | Pothole - 2 point | Copper | Copper | OUC-B |   |
| WO22-0384 | SL-13178 | 2022-08-03 | Main break | Pothole - 2 point | Copper | Lead | OUC-B | old galv. stub abandoned |
| WO22-0386 | SL-10575 | 2022-08-03 | Meter shop | Pit visual | Copper | Copper | MS-2 |   |
| WO22-0387 | SL-17038 | 2022-08-03 | Meter shop | Pit visual | Copper | Copper | MS-1 |   |
| WO22-0389 | SL-19199 | 2022-08-03 | Meter shop | Pit visual | Lead | Lead | MS-1 |   |
| WO22-0392 | SL-14018 | 2022-08-04 | Meter shop | Pit visual | Copper | Copper | MS-2 | near driveway apron |
| WO22-0394 | SL-18117 | 2022-08-05 | Main break | Pothole - 2 point | Lead | Lead | OUC-C | box reset |
| WO22-0395 | SL-11969 | 2022-08-05 | Meter shop | Pit visual | Copper | Copper | MS-2 | box reset |
| WO22-0397 | SL-14964 | 2022-08-05 | Meter shop | Pit visual | Plastic | Plastic | MS-1 |   |
| WO22-0398 | SL-15091 | 2022-08-05 | Meter shop | Pit visual | Copper | Copper | MS-1 | box reset |
| WO22-0400 | SL-15425 | 2022-08-10 | Main break | Pothole - 2 point | Copper | Copper | OUC-A |   |
| WO22-0401 | SL-16173 | 2022-08-10 | Meter shop | Pit visual | Copper | Copper | MS-3 |   |
| WO22-0404 | SL-10682 | 2022-08-10 | Meter shop | Pit visual | Copper | Galvanized | MS-1 | rain, pit pumped |
| WO22-0405 | SL-14621 | 2022-08-10 | Meter shop | Pit visual | Copper | Copper | MS-1 |   |
| WO22-0407 | SL-15696 | 2022-08-10 | Meter shop | Pit visual | Copper | Copper | MS-1 |   |
| WO22-0408 | SL-13985 | 2022-08-11 | Meter shop | Pit visual | Copper | Lead | MS-3 |   |
| WO22-0410 | SL-17087 | 2022-08-11 | Meter shop | Pit visual | Copper | Copper | MS-2 |   |
| WO22-0412 | SL-18319 | 2022-08-11 | Meter shop | Pit visual | Copper | Copper | MS-1 |   |
| WO22-0414 | SL-13494 | 2022-08-11 | Meter shop | Pit visual | Copper | Copper | MS-3 | near driveway apron |
| WO22-0417 | SL-19246 | 2022-08-12 | Main break | Pothole - 2 point | Copper | Copper | OUC-B | old galv. stub abandoned |
| WO22-0420 | SL-11239 | 2022-08-12 | Meter shop | Pit visual | Copper | Copper | MS-1 | box reset |
| WO22-0423 | SL-18199 | 2022-08-15 | Meter shop | Pit visual | Copper | Copper | MS-1 | near driveway apron |
| WO22-0425 | SL-13155 | 2022-08-15 | Meter shop | Pit visual | Copper | Copper | MS-3 |   |

… (2,726 more rows in the original file)

## gis\_edit\_log.csv

[Open the file](inputs/gis_edit_log.csv) · CSV table, 423 KB

| edit\_id | edited\_at | user | line\_id | field | old\_value | new\_value | reason |
|---|---|---|---|---|---|---|---|
| 40210 | 2022-01-10 09:34 | batch | SL-14233 | owner\_occ | N | Y | homestead file |
| 40211 | 2022-01-11 10:33 | hhill | SL-18775 | service\_size\_in | 0.75 | 1 | meter shop |
| 40212 | 2022-01-11 14:06 | batch | SL-10311 | owner\_occ | N | Y | homestead file |
| 40213 | 2022-01-13 15:10 | hhill | SL-19093 | service\_size\_in | 0.625 | 1 | meter shop |
| 40214 | 2022-01-16 10:13 | hhill | SL-11402 | service\_size\_in | 1 | 0.75 | meter shop |
| 40215 | 2022-01-16 12:46 | hhill | SL-15057 | address | 735 Bobbin Pl | 733 Bobbin Pl | 911 address fix |
| 40216 | 2022-01-17 12:11 | hhill | SL-12633 | address | 711 Surrey | 711 Surrey Ct | 911 address fix |
| 40217 | 2022-01-17 16:12 | hhill | SL-16733 | service\_size\_in | 1 | 0.75 | meter shop |
| 40218 | 2022-01-18 10:48 | batch | SL-15002 | owner\_occ | Y | N | homestead file |
| 40219 | 2022-01-18 16:08 | batch | SL-13240 | owner\_occ | Y | N | homestead file |
| 40220 | 2022-01-19 14:49 | batch | SL-16639 | owner\_occ | N | Y | homestead file |
| 40221 | 2022-01-20 12:31 | hhill | SL-13044 | address | 737 Paddock | 737 Paddock St | 911 address fix |
| 40222 | 2022-01-20 14:20 | batch | SL-18906 | market\_value | 176300 | 216900 | tax digest |
| 40223 | 2022-01-22 14:00 | hhill | SL-10820 | service\_size\_in | 1 | 0.625 | meter shop |
| 40224 | 2022-01-22 15:17 | batch | SL-14357 | market\_value | 363500 | 445300 | tax digest |
| 40225 | 2022-01-24 08:50 | batch | SL-13815 | market\_value | 473900 | 603900 | tax digest |
| 40226 | 2022-01-24 11:34 | batch | SL-18631 | market\_value | 178900 | 209500 | tax digest |
| 40227 | 2022-01-24 12:27 | batch | SL-11257 | owner\_occ | N | Y | homestead file |
| 40228 | 2022-01-25 10:33 | batch | SL-13150 | market\_value | 147600 | 182700 | tax digest |
| 40229 | 2022-01-26 09:58 | batch | SL-10463 | owner\_occ | Y | N | homestead file |
| 40230 | 2022-01-27 13:38 | batch | SL-18840 | owner\_occ | Y | N | homestead file |
| 40231 | 2022-01-27 15:32 | hhill | SL-18569 | address | 625 Livestock | 625 Livestock Ave | 911 address fix |
| 40232 | 2022-01-28 10:35 | hhill | SL-16101 | address | 411 Juniper Ct | 409 Juniper Ct | 911 address fix |
| 40233 | 2022-01-28 14:41 | hhill | SL-10326 | service\_size\_in | 1 | 0.75 | meter shop |
| 40234 | 2022-01-29 12:19 | hhill | SL-12942 | address | 832 Tift Pl | 830 Tift Pl | 911 address fix |
| 40235 | 2022-01-30 12:04 | hhill | SL-18594 | service\_size\_in | 0.625 | 0.75 | meter shop |
| 40236 | 2022-01-30 13:07 | batch | SL-18712 | market\_value | 249000 | 290300 | tax digest |
| 40237 | 2022-02-01 08:08 | hhill | SL-12001 | service\_size\_in | 0.625 | 0.75 | meter shop |
| 40238 | 2022-02-01 08:44 | batch | SL-15004 | market\_value | 145000 | 186300 | tax digest |
| 40239 | 2022-02-01 11:15 | hhill | SL-19062 | address | 187 Stafford | 187 Stafford Ave | 911 address fix |
| 40240 | 2022-02-01 12:33 | batch | SL-11109 | owner\_occ | N | Y | homestead file |
| 40241 | 2022-02-01 15:22 | batch | SL-11989 | owner\_occ | N | Y | homestead file |
| 40242 | 2022-02-02 09:45 | batch | SL-15529 | market\_value | 270200 | 301800 | tax digest |
| 40243 | 2022-02-02 10:36 | batch | SL-16625 | owner\_occ | N | Y | homestead file |
| 40244 | 2022-02-02 11:29 | batch | SL-13819 | market\_value | 66500 | 79000 | tax digest |
| 40245 | 2022-02-02 14:12 | batch | SL-11297 | owner\_occ | N | Y | homestead file |
| 40246 | 2022-02-03 09:55 | batch | SL-11986 | owner\_occ | N | Y | homestead file |
| 40247 | 2022-02-03 13:26 | hhill | SL-18254 | service\_size\_in | 1 | 0.75 | meter shop |
| 40248 | 2022-02-04 13:50 | batch | SL-18652 | owner\_occ | N | Y | homestead file |
| 40249 | 2022-02-05 08:07 | hhill | SL-15600 | address | 142 Paddock | 142 Paddock St | 911 address fix |
| 40250 | 2022-02-05 13:49 | batch | SL-16151 | market\_value | 110500 | 130000 | tax digest |
| 40251 | 2022-02-07 15:11 | hhill | SL-15576 | service\_size\_in | 1 | 0.75 | meter shop |
| 40252 | 2022-02-08 12:26 | batch | SL-15924 | market\_value | 104600 | 108900 | tax digest |
| 40253 | 2022-02-09 13:25 | hhill | SL-14664 | service\_size\_in | 1 | 0.75 | meter shop |
| 40254 | 2022-02-11 11:31 | batch | SL-16007 | owner\_occ | N | Y | homestead file |
| 40255 | 2022-02-11 12:25 | batch | SL-18503 | owner\_occ | N | Y | homestead file |
| 40256 | 2022-02-13 10:42 | batch | SL-11572 | market\_value | 67500 | 91000 | tax digest |
| 40257 | 2022-02-13 11:47 | batch | SL-17353 | owner\_occ | N | Y | homestead file |
| 40258 | 2022-02-13 16:09 | batch | SL-13226 | market\_value | 121400 | 166000 | tax digest |
| 40259 | 2022-02-14 12:19 | batch | SL-12583 | owner\_occ | N | Y | homestead file |
| 40260 | 2022-02-14 16:04 | batch | SL-15422 | owner\_occ | N | Y | homestead file |
| 40261 | 2022-02-15 16:34 | batch | SL-11538 | owner\_occ | N | Y | homestead file |
| 40262 | 2022-02-16 14:31 | hhill | SL-18921 | service\_size\_in | 0.625 | 0.75 | meter shop |
| 40263 | 2022-02-17 08:08 | hhill | SL-11356 | service\_size\_in | 0.625 | 0.75 | meter shop |
| 40264 | 2022-02-18 08:31 | batch | SL-10702 | market\_value | 117700 | 151000 | tax digest |
| 40265 | 2022-02-18 11:50 | batch | SL-15272 | market\_value | 160900 | 208700 | tax digest |
| 40266 | 2022-02-19 13:30 | batch | SL-18992 | owner\_occ | Y | N | homestead file |
| 40267 | 2022-02-20 09:29 | batch | SL-16685 | owner\_occ | Y | N | homestead file |
| 40268 | 2022-02-22 11:05 | batch | SL-10285 | market\_value | 112100 | 125500 | tax digest |

… (5,483 more rows in the original file)

## lead\_model\_v1.py

[Open the file](inputs/lead_model_v1.py) · Python code, 3 KB

```
"""
Tolliver service line model, v1
M. Vargas, Burnt Fork Water Group

Trains on field-verified lines, scores every line not yet verified.
Run from the folder that holds the CSVs:  python lead_model_v1.py
"""
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             roc_auc_score)
from sklearn.model_selection import StratifiedKFold, cross_val_predict

SEED = 7
CUTOFF = 0.5
BAN_YEAR = 1987          # first full year after the federal lead pipe ban

lines = pd.read_csv("service_lines_2026-04-17.csv")
ver = pd.read_csv("field_verifications.csv", parse_dates=["verified_on"])

# --- label: lead on either side, latest visit wins -------------------------
ver = ver.sort_values(["verified_on", "work_order"]).drop_duplicates("line_id", keep="last")
ver["lead"] = ((ver.utility_side == "Lead") | (ver.customer_side == "Lead")).astype(int)
lines = lines.merge(ver[["line_id", "lead"]], on="line_id", how="left")

# --- features --------------------------------------------------------------
X = pd.get_dummies(lines[["neighborhood", "main_material"]], dtype=float)
X["record_lead"] = (lines.record_material == "Lead").astype(int)
X["setter_changed"] = (lines.setter_year > 0).astype(int)
X["owner_occ"] = (lines.owner_occ == "Y").astype(int)
for c in ["year_built", "main_year", "service_size_in", "market_value", "x_ft", "y_ft"]:
    X[c] = lines[c]

known = lines.lead.notna()
y = lines.loc[known, "lead"].astype(int)


def model():
    return RandomForestClassifier(n_estimators=300, min_samples_leaf=3,
                                  max_features=8, random_state=SEED)


# --- 5-fold cross-validation -----------------------------------------------
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
p_cv = cross_val_predict(model(), X[known], y, cv=cv, method="predict_proba")[:, 1]
hat = (p_cv >= CUTOFF).astype(int)
print("lines used:", len(y), " lead:", y.sum())
print("AUC       %.3f" % roc_auc_score(y, p_cv))
print("accuracy  %.3f" % accuracy_score(y, hat))
print("precision %.3f" % precision_score(y, hat))
print("recall    %.3f" % recall_score(y, hat))
print("non-lead calls correct %.3f" % (1 - y[hat == 0].mean()))
top = pd.Series(p_cv, y.index).nlargest(400).index
print("lead in top 400 (cv)", y[top].sum())

# --- fit on everything, score the rest -------------------------------------
m = model().fit(X[known], y)
imp = pd.Series(m.feature_importances_, X.columns).sort_values(ascending=False)
print(imp.head(8).round(3).to_string())

todo = lines[~known].copy()
todo["p_lead"] = m.predict_proba(X[~known])[:, 1]
todo.loc[todo.year_built >= BAN_YEAR, "p_lead"] = 0.0
todo["call"] = (todo.p_lead >= CUTOFF).map({True: "lead", False: "non-lead"})
print(todo.call.value_counts().to_string())

out = todo[["line_id", "address", "neighborhood", "p_lead", "call"]]
out = out.sort_values("p_lead", ascending=False)
out["p_lead"] = out.p_lead.round(4)
out.to_csv("lead_model_v1_scores.csv", index=False)
```

## lead\_model\_v1\_scores.csv

[Open the file](inputs/lead_model_v1_scores.csv) · CSV table, 338 KB

| line\_id | address | neighborhood | p\_lead | call |
|---|---|---|---|---|
| SL-12150 | 779 Cypress Ave | College Hill | 0.9914 | lead |
| SL-12412 | 1042 Egret Ave | Westside | 0.991 | lead |
| SL-11568 | 325 Candler St | Fairground | 0.99 | lead |
| SL-10413 | 1007 Egret Ave | Westside | 0.989 | lead |
| SL-10218 | 726 Cypress Ave | College Hill | 0.9879 | lead |
| SL-16796 | 1037 Chapel Pl | Mill Village | 0.9878 | lead |
| SL-15292 | 942 Larkspur Pl | Fairground | 0.9873 | lead |
| SL-10039 | 739 Larkspur Pl | Fairground | 0.9872 | lead |
| SL-12428 | 314 Candler St | Fairground | 0.9871 | lead |
| SL-14631 | 392 Willow Ave | Fairground | 0.9868 | lead |
| SL-10146 | 682 Wesleyan Ave | Mill Village | 0.986 | lead |
| SL-18151 | 659 Birch St | College Hill | 0.9859 | lead |
| SL-10600 | 330 Shuttle Ave | College Hill | 0.9859 | lead |
| SL-18536 | 624 Kestrel St | Mill Village | 0.9849 | lead |
| SL-18179 | 671 Clover Ave | Mill Village | 0.9848 | lead |
| SL-17686 | 690 Kestrel St | Mill Village | 0.9846 | lead |
| SL-19057 | 923 Bobbin Pl | College Hill | 0.9837 | lead |
| SL-14788 | 710 Larkspur Pl | Fairground | 0.9836 | lead |
| SL-17814 | 538 Timothy Ave | Westside | 0.9827 | lead |
| SL-19252 | 769 Bobbin Pl | College Hill | 0.9827 | lead |
| SL-12011 | 746 Paddock St | Westside | 0.9826 | lead |
| SL-10827 | 828 Livestock Ave | Westside | 0.9824 | lead |
| SL-10742 | 344 Shuttle Ave | College Hill | 0.9823 | lead |
| SL-10007 | 227 Verbena Ave | Depot District | 0.9815 | lead |
| SL-11842 | 780 Paddock St | Westside | 0.9813 | lead |
| SL-10076 | 1000 Stephens Pl | Westside | 0.981 | lead |
| SL-15333 | 767 Timothy Ave | Westside | 0.9808 | lead |
| SL-18322 | 310 Candler St | Fairground | 0.9805 | lead |
| SL-15306 | 1028 Warp St | Mill Village | 0.9801 | lead |
| SL-10825 | 515 Fescue Pl | College Hill | 0.98 | lead |
| SL-12360 | 731 Laurel Pl | Westside | 0.9798 | lead |
| SL-15558 | 597 Stephens Pl | Westside | 0.9791 | lead |
| SL-10755 | 509 Timothy Ave | Westside | 0.9789 | lead |
| SL-13180 | 561 Stephens Pl | Westside | 0.9788 | lead |
| SL-14210 | 974 Wisteria Ave | Westside | 0.9787 | lead |
| SL-10409 | 615 Chapel Pl | Mill Village | 0.9786 | lead |
| SL-17698 | 945 Wisteria Ave | Westside | 0.9784 | lead |
| SL-13096 | 1033 Pickens Ave | Westside | 0.9782 | lead |
| SL-18858 | 1076 Pickens Ave | Westside | 0.9782 | lead |
| SL-13870 | 956 Screven Ave | Mill Village | 0.9775 | lead |
| SL-12536 | 570 Weaver Ave | Westside | 0.9771 | lead |
| SL-16745 | 382 Cardinal Ave | Mill Village | 0.977 | lead |
| SL-17453 | 631 Pickens Ave | Westside | 0.9769 | lead |
| SL-17161 | 469 Towhee St | Westside | 0.9769 | lead |
| SL-16436 | 527 Screven Ave | Mill Village | 0.9769 | lead |
| SL-13554 | 764 Boxcar Ave | Mill Village | 0.9767 | lead |
| SL-16862 | 920 Wisteria Ave | Westside | 0.9767 | lead |
| SL-18290 | 828 Pickens Ave | Westside | 0.9766 | lead |
| SL-14373 | 1034 Egret Ave | Westside | 0.9766 | lead |
| SL-10623 | 715 Laurel Pl | Westside | 0.9757 | lead |
| SL-13604 | 555 Mariner Pl | College Hill | 0.9756 | lead |
| SL-19027 | 561 Banks Ave | Depot District | 0.9755 | lead |
| SL-16551 | 715 Crisp St | Mill Village | 0.9754 | lead |
| SL-10927 | 957 Wisteria Ave | Westside | 0.975 | lead |
| SL-12154 | 1053 Egret Ave | Westside | 0.9749 | lead |
| SL-18753 | 718 Laurel Pl | Westside | 0.9747 | lead |
| SL-11290 | 934 Hemlock Ave | Depot District | 0.9746 | lead |
| SL-15244 | 1125 Cobblestone St | College Hill | 0.9742 | lead |
| SL-12839 | 577 Carousel Ave | Depot District | 0.9742 | lead |

… (6,779 more rows in the original file)

## lead\_model\_v1\_summary.docx

[Open the file](inputs/lead_model_v1_summary.docx) · Word document, 37 KB

#### Tolliver lead service line model, v1

Burnt Fork Water Group for the City of Tolliver Water Department  
Minh Vargas, 21 April 2026  
Job 25-118

##### Result

Of the 6,838 service lines nobody has checked, the model calls 440 lead and 6,398 non-lead. In cross-validation it is right on 97.1% of lines.

##### Data

City extract of 17 April 2026: 9,260 service lines, 2,422 of them field verified since June 2022. 606 of the verified lines have lead on the utility side, the customer side or both. Where a line was visited more than once I used the latest visit.

##### Method

Random forest, 300 trees, on 11 fields from the service line table: neighborhood, main material and year, year built, service size, market value, position, owner occupancy, whether the meter setter was changed, and whether the City record for the line says lead. Houses built in 1987 or later score zero because lead pipe was banned in 1986. A line is called lead at a score of 0.5 or more.

##### Performance, 5-fold cross-validation

| Measure                                 | Value |
|-----------------------------------------|-------|
| Lines used                              | 2,422 |
| AUC                                     | 0.975 |
| Accuracy                                | 97.1% |
| Precision on lead calls                 | 95.7% |
| Recall on lead lines                    | 92.4% |
| Non-lead calls that were correct        | 97.5% |
| Lead lines among the 400 highest scores | 384   |

##### What drives the score

The City record is by far the strongest field (importance 0.76), followed by year built (0.06), main year (0.05) and market value (0.04).

##### Suggested use

1.  Report 440 as the number of lead lines left to find.

2.  Dig the 400 highest scores first. On the cross-validation results about 384 should be lead.

3.  Send non-lead letters to the 6,398 lines called non-lead.

Scores for every unverified line are in lead_model_v1_scores.csv. The script is lead_model_v1.py (pandas, scikit-learn).

## random\_draw\_2025.xlsx

[Open the file](inputs/random_draw_2025.xlsx) · Excel workbook, 26 KB

**Sheet: Draw**

| draw\_no | line\_id | address | neighborhood | disposition | date\_done | done\_instead | crew\_note |
|---|---|---|---|---|---|---|---|
| 1 | SL-14367 | 375 Candler St | Fairground | Pit only | 2025-08-28 |   | owner out of state, pit only |
| 2 | SL-18237 | 607 Tolliver Way | Sunset Park | Pit only | 2025-11-03 |   | refused dig, did pit |
| 3 | SL-14306 | 158 Toombs Ave | Mill Village | Potholed | 2025-08-01 |   |   |
| 4 | SL-17832 | 1032 Egret Ave | Westside | Pit only | 2025-10-02 |   | refused dig, did pit |
| 5 | SL-18021 | 527 Laurel Pl | Westside | Potholed | 2025-09-24 |   |   |
| 6 | SL-14693 | 113 Magnolia Dr | Rolling Acres | Potholed | 2025-11-05 |   |   |
| 7 | SL-12789 | 1044 Osprey Rd | Brookhollow | Potholed | 2025-09-23 |   |   |
| 8 | SL-11910 | 1012 Azalea Dr | Stonebridge | Potholed | 2025-11-12 |   |   |
| 9 | SL-12788 | 360 Poplar St | Fairground | Pit only | 2025-08-15 |   | tenant could not sign |
| 10 | SL-15720 | 639 Furnace Dr | The Preserve | Pit only | 2025-11-06 |   | owner out of state, pit only |
| 11 | SL-18975 | 845 Calloway Ln | Sunset Park | Potholed | 2025-08-22 |   |   |
| 12 | SL-12516 | 745 Carriage Pl | Brookhollow | Potholed | 2025-10-09 |   |   |
| 13 | SL-15844 | 790 Mangum Ct | Sunset Park | Substituted | 2025-08-26 | SL-18958 | neighbor was home and signed |
| 14 | SL-18835 | 546 Orchard Way | Oak Grove | Potholed | 2025-11-19 |   |   |
| 15 | SL-11847 | 327 Stafford Ave | College Hill | Potholed | 2025-10-17 |   |   |
| 16 | SL-16304 | 357 Exposition Dr | Lakemont | Potholed | 2025-10-20 |   |   |
| 17 | SL-18730 | 949 Aspen Rd | Pine Ridge | Pit only | 2025-08-26 |   | owner out of state, pit only |
| 18 | SL-10807 | 348 Cardinal Ave | Mill Village | Pit only | 2025-10-09 |   | no consent form returned |
| 19 | SL-12931 | 647 Camellia Dr | Stonebridge | Potholed | 2025-10-02 |   |   |
| 20 | SL-11973 | 646 Towhee St | Westside | Potholed | 2025-10-13 |   |   |
| 21 | SL-18967 | 258 Ivy Pl | Rolling Acres | Potholed | 2025-09-26 |   |   |
| 22 | SL-17237 | 468 Chapel Pl | Mill Village | Potholed | 2025-11-18 |   |   |
| 23 | SL-10799 | 1015 Hickory Ct | Brookhollow | Potholed | 2025-10-27 |   |   |
| 24 | SL-12019 | 940 Timothy Ave | Westside | Potholed | 2025-09-12 |   |   |
| 25 | SL-18914 | 369 Walnut Pl | Lakemont | Potholed | 2025-09-09 |   |   |
| 26 | SL-16226 | 608 Bluebird Ct | Rolling Acres | Potholed | 2025-11-19 |   |   |
| 27 | SL-12352 | 518 Willow Ave | Fairground | Potholed | 2025-11-18 |   |   |
| 28 | SL-15851 | 1001 Baldwin Way | Brookhollow | Potholed | 2025-07-31 |   |   |
| 29 | SL-14264 | 242 Camellia Dr | Stonebridge | Potholed | 2025-10-31 |   |   |
| 30 | SL-11683 | 135 Alder Pl | Heritage Pointe | Potholed | 2025-11-11 |   |   |
| 31 | SL-15688 | 441 Colquitt Rd | Pine Ridge | Pit only | 2025-08-06 |   | refused dig, did pit |
| 32 | SL-18128 | 759 Catalpa Way | Brookhollow | Potholed | 2025-09-26 |   |   |
| 33 | SL-11645 | 741 Screven Ave | Mill Village | Pit only | 2025-10-17 |   | owner out of state, pit only |
| 34 | SL-14272 | 742 Cedar Pl | Pine Ridge | Potholed | 2025-07-28 |   |   |
| 35 | SL-18408 | 684 Ivy Pl | Rolling Acres | Potholed | 2025-08-15 |   |   |
| 36 | SL-14059 | 414 Clover Ave | Mill Village | Pit only | 2025-09-15 |   | refused dig, did pit |
| 37 | SL-16570 | 538 Laurel Pl | Westside | No result |   |   | vehicle over box 3 visits |
| 38 | SL-13978 | 375 Meadow Dr | Heritage Pointe | Potholed | 2025-11-13 |   |   |
| 39 | SL-11791 | 771 Spruce Pl | College Hill | Pit only | 2025-09-17 |   | owner out of state, pit only |
| 40 | SL-12038 | 758 Meadow Dr | Heritage Pointe | Potholed | 2025-10-13 |   |   |
| 41 | SL-10691 | 137 Tupelo Ln | The Preserve | Potholed | 2025-11-05 |   |   |
| 42 | SL-18283 | 938 Saddle Ter | Oak Grove | No result |   |   | pit full of mud, could not clear |
| 43 | SL-11303 | 638 Troup Ter | Oak Grove | Pit only | 2025-10-14 |   | no consent form returned |
| 44 | SL-16535 | 673 Camellia Dr | Stonebridge | Pit only | 2025-09-26 |   | refused dig, did pit |
| 45 | SL-10248 | 474 Derby Ct | Oak Grove | Pit only | 2025-10-27 |   | refused dig, did pit |
| 46 | SL-12816 | 952 Bridle Dr | Heritage Pointe | Pit only | 2025-10-28 |   | refused dig, did pit |
| 47 | SL-19099 | 439 Hickory Ct | Brookhollow | Pit only | 2025-10-20 |   | no consent form returned |
| 48 | SL-10461 | 409 Harvest St | Mill Village | Pit only | 2025-11-03 |   | tenant could not sign |
| 49 | SL-14759 | 555 Laurel Pl | Westside | No result |   |   | pit full of mud, could not clear |
| 50 | SL-12773 | 312 Cobb Rd | Rolling Acres | Potholed | 2025-10-10 |   |   |
| 51 | SL-11204 | 660 Brookstone Way | Stonebridge | Potholed | 2025-10-30 |   |   |
| 52 | SL-19070 | 241 Ginhouse Way | Stonebridge | Potholed | 2025-11-03 |   |   |
| 53 | SL-14256 | 994 Keystone Cir | Heritage Pointe | Pit only | 2025-09-30 |   | refused dig, did pit |
| 54 | SL-13885 | 530 Heron Ct | Pine Ridge | Pit only | 2025-09-30 |   | tenant could not sign |
| 55 | SL-12830 | 666 Derby Ct | Oak Grove | Pit only | 2025-09-30 |   | tenant could not sign |
| 56 | SL-15686 | 249 Mimosa Cir | Rolling Acres | Pit only | 2025-10-02 |   | left door hanger x2, pit only |
| 57 | SL-18067 | 810 Ivy Pl | Rolling Acres | Potholed | 2025-07-28 |   |   |
| 58 | SL-18259 | 133 Forsyth Ave | Mill Village | Potholed | 2025-07-29 |   |   |
| 59 | SL-14705 | 1147 Surrey Ct | Pine Ridge | Potholed | 2025-07-31 |   |   |

… (361 more rows in the original file)

**Sheet: How drawn**

- Random verification sample, 2025
- Drawn 14 July 2025 by J. Hunter, City GIS. Frame: the 7,270 service lines with no field verification on that date.
- Simple random sample of 420, no strata (Excel RAND, sorted, first 420).
- Crews worked the list 28 July to 21 November 2025.
- done\_instead: line the crew did when they could not do the one drawn.
- Field results are in field\_verifications.csv under program "Random 2025".

## service\_lines\_2026-04-17.csv

[Open the file](inputs/service_lines_2026-04-17.csv) · CSV table, 1.0 MB

| line\_id | address | neighborhood | block\_id | main\_id | main\_year | main\_material | x\_ft | y\_ft | year\_built | tap\_year | service\_size\_in | setter\_year | owner\_occ | market\_value | record\_material |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SL-10001 | 1138 Larkspur Pl | Fairground | B171 | WM-2197 | 1940 | Cast iron | 2234643 | 1316348 | 2023 | 0 | 0.75 | 0 | N | 233700 | Copper |
| SL-10002 | 349 Sandpiper Ter | Heritage Pointe | B399 | WM-3793 | 2006 | PVC | 2222338 | 1324156 | 2014 | 0 | 0.75 | 0 | Y | 337400 | Unknown |
| SL-10003 | 258 Ginhouse Way | Stonebridge | B372 | WM-3604 | 1997 | PVC | 2241630 | 1320524 | 2005 | 0 | 0.75 | 0 | Y | 393600 | Copper |
| SL-10004 | 548 Carousel Ave | Depot District | B013 | WM-1091 | 1911 | Cast iron | 2232462 | 1318435 | 0 | 0 | 0.75 | 2012 | N | 84200 | Lead |
| SL-10005 | 719 Commerce Ave | Fairground | B165 | WM-2155 | 1933 | Cast iron | 2234588 | 1314864 | 1936 | 0 | 0.75 | 2012 | N | 102500 | Lead |
| SL-10006 | 1053 Calloway Ln | Sunset Park | B232 | WM-2624 | 1952 | Cast iron | 2230073 | 1323523 | 1957 | 1955 | 0.75 | 2012 | Y | 154200 | Unknown |
| SL-10007 | 227 Verbena Ave | Depot District | B003 | WM-1021 | 1922 | Cast iron | 2233338 | 1318967 | 1926 | 0 | 0.625 | 0 | N | 101100 | Lead |
| SL-10008 | 278 Verbena Ave | Depot District | B003 | WM-1021 | 1922 | Cast iron | 2233850 | 1318932 | 1929 | 0 | 0.75 | 2011 | Y | 136000 | Lead |
| SL-10009 | 431 Flagstone Rd | The Preserve | B422 | WM-3954 | 2005 | PVC | 2240159 | 1313339 | 2009 | 2009 | 0.75 | 0 | N | 317100 | Copper |
| SL-10010 | 500 Market Ct | Oak Grove | B179 | WM-2253 | 1990 | Ductile iron | 2237451 | 1318405 | 1962 | 1960 | 0.75 | 2010 | Y | 126600 | Copper |
| SL-10011 | 566 Lumpkin Ter | Brookhollow | B302 | WM-3114 | 1980 | Ductile iron | 2226758 | 1313352 | 1980 | 0 | 0.75 | 2013 | Y | 300400 | Unknown |
| SL-10012 | 563 Catalpa Way | Brookhollow | B321 | WM-3247 | 1977 | Ductile iron | 2227643 | 1313264 | 1980 | 0 | 1.0 | 2010 | Y | 184400 | Copper |
| SL-10013 | 266 Mimosa Cir | Rolling Acres | B242 | WM-2694 | 1962 | Asbestos cement | 2235559 | 1322667 | 1967 | 1965 | 0.625 | 0 | Y | 178300 | Unknown |
| SL-10014 | 665 Colquitt Rd | Pine Ridge | B348 | WM-3436 | 1981 | Ductile iron | 2235538 | 1312258 | 1988 | 1989 | 0.75 | 2012 | Y | 203200 | Unknown |
| SL-10015 | 422 Flagstone Rd | The Preserve | B422 | WM-3954 | 2005 | PVC | 2240063 | 1313316 | 2009 | 2007 | 0.75 | 2012 | Y | 297000 | Plastic |
| SL-10016 | 942 Meadow Dr | Heritage Pointe | B419 | WM-3933 | 2001 | PVC | 2223670 | 1325041 | 2006 | 0 | 1.0 | 0 | Y | 351200 | Copper |
| SL-10017 | 1112 Surrey Ct | Pine Ridge | B360 | WM-3520 | 1983 | Ductile iron | 2235671 | 1312062 | 1989 | 1987 | 0.75 | 2013 | Y | 357800 | Copper |
| SL-10018 | 1069 Chapel Pl | Mill Village | B064 | WM-1448 | 1916 | Cast iron | 2228278 | 1317097 | 1919 | 1918 | 0.75 | 0 | N | 95000 | Copper |
| SL-10019 | 488 Noble Pl | Sunset Park | B212 | WM-2484 | 1954 | Cast iron | 2229468 | 1325136 | 1961 | 1962 | 0.75 | 0 | N | 170300 | Copper |
| SL-10020 | 441 Tift Pl | Westside | B120 | WM-1840 | 1927 | Cast iron | 2228747 | 1320079 | 1932 | 0 | 1.0 | 0 | N | 86500 | Copper |
| SL-10021 | 427 Azalea Dr | Stonebridge | B368 | WM-3576 | 1992 | Ductile iron | 2240629 | 1321675 | 2005 | 2003 | 0.75 | 0 | Y | 260700 | Plastic |
| SL-10022 | 244 Verbena Ave | Depot District | B003 | WM-1021 | 1922 | Cast iron | 2233498 | 1318910 | 1921 | 0 | 0.625 | 2010 | Y | 93000 | Unknown |
| SL-10023 | 342 Orchard Way | Oak Grove | B188 | WM-2316 | 1955 | Cast iron | 2235084 | 1315472 | 1964 | 1963 | 0.75 | 2011 | Y | 143400 | Unknown |
| SL-10024 | 657 Doffer Dr | Rolling Acres | B257 | WM-2799 | 1963 | Asbestos cement | 2236800 | 1324330 | 1967 | 1965 | 0.75 | 2009 | Y | 245600 | Copper |
| SL-10025 | 217 Anchor Cir | The Preserve | B423 | WM-3961 | 2006 | PVC | 2241926 | 1313448 | 2014 | 2013 | 0.75 | 0 | Y | 324100 | Plastic |
| SL-10026 | 627 Haralson Ave | Fairground | B158 | WM-2106 | 2006 | PVC | 2234196 | 1314409 | 2012 | 1943 | 0.625 | 2011 | N | 215700 | Copper |
| SL-10027 | 371 Cobb Rd | Rolling Acres | B245 | WM-2715 | 1960 | Asbestos cement | 2237339 | 1320732 | 1969 | 0 | 1.0 | 2012 | Y | 236900 | Copper |
| SL-10028 | 746 Jasmine Way | Oak Grove | B201 | WM-2407 | 1950 | Cast iron | 2237116 | 1317557 | 1956 | 1954 | 0.75 | 2011 | Y | 148800 | Copper |
| SL-10029 | 664 Anchor Cir | The Preserve | B433 | WM-4031 | 2014 | PVC | 2243511 | 1313176 | 2023 | 2022 | 0.75 | 0 | Y | 276800 | Plastic |
| SL-10030 | 880 Midway Ct | Lakemont | B295 | WM-3065 | 1968 | Asbestos cement | 2224280 | 1317985 | 1972 | 0 | 0.75 | 2011 | Y | 191600 | Plastic |
| SL-10031 | 839 Hickory Ct | Brookhollow | B323 | WM-3261 | 1978 | Ductile iron | 2225830 | 1312568 | 1979 | 0 | 1.0 | 2011 | Y | 209700 | Copper |
| SL-10032 | 677 Furnace Dr | The Preserve | B430 | WM-4010 | 2012 | PVC | 2243299 | 1313784 | 2018 | 2017 | 1.0 | 0 | Y | 361800 | Copper |
| SL-10033 | 477 Arbor Pl | Rolling Acres | B246 | WM-2722 | 1957 | Cast iron | 2237973 | 1324434 | 1966 | 1965 | 1.0 | 2010 | Y | 306300 | Copper |
| SL-10034 | 435 Bermuda Ln | Lakemont | B272 | WM-2904 | 1976 | Ductile iron | 2225478 | 1316170 | 1982 | 1983 | 0.75 | 2013 | N | 185300 | Copper |
| SL-10035 | 322 Exposition Dr | Lakemont | B275 | WM-2925 | 1968 | Cast iron | 2222740 | 1316655 | 1978 | 0 | 0.75 | 2011 | Y | 185000 | Copper |
| SL-10036 | 770 Mangum Ct | Sunset Park | B235 | WM-2645 | 1953 | Cast iron | 2229599 | 1323804 | 1957 | 1956 | 0.75 | 2009 | N | 221100 | Copper |
| SL-10037 | 690 Haralson Ave | Fairground | B158 | WM-2106 | 2006 | PVC | 2234740 | 1314430 | 2018 | 0 | 0.75 | 2011 | Y | 324300 | Galvanized |
| SL-10038 | 926 Pryor Rd | Lakemont | B292 | WM-3044 | 1975 | Ductile iron | 2224137 | 1318465 | 0 | 1982 | 0.625 | 2013 | Y | 228600 | Copper |
| SL-10039 | 739 Larkspur Pl | Fairground | B153 | WM-2071 | 1931 | Cast iron | 2231659 | 1314640 | 1939 | 0 | 0.75 | 0 | N | 102800 | Lead |
| SL-10040 | 761 Cedar Pl | Pine Ridge | B365 | WM-3555 | 1984 | Ductile iron | 2235808 | 1312320 | 1987 | 1986 | 0.75 | 0 | Y | 165000 | Plastic |
| SL-10041 | 335 Forsyth Ave | Mill Village | B038 | WM-1266 | 1990 | Ductile iron | 2229394 | 1317272 | 1919 | 0 | 0.75 | 0 | Y | 116800 | Unknown |
| SL-10042 | 1037 Egret Ave | Westside | B139 | WM-1973 | 1929 | Cast iron | 2228507 | 1320506 | 1934 | 0 | 1.0 | 0 | Y | 158000 | Galvanized |
| SL-10043 | 682 Birch St | College Hill | B089 | WM-1623 | 2002 | PVC | 2233812 | 1318889 | 1929 | 0 | 0.75 | 0 | Y | 179000 | Galvanized |
| SL-10044 | 1044 Azalea Dr | Stonebridge | B389 | WM-3723 | 1989 | Ductile iron | 2241750 | 1319023 | 1995 | 1993 | 0.75 | 2009 | Y | 385600 | Plastic |
| SL-10045 | 410 Dogwood Ln | Sunset Park | B213 | WM-2491 | 1955 | Asbestos cement | 2230489 | 1321997 | 1957 | 0 | 0.75 | 2010 | Y | 189000 | Plastic |
| SL-10046 | 339 Sorghum St | Fairground | B154 | WM-2078 | 1939 | Cast iron | 2231855 | 1314124 | 2006 | 0 | 0.75 | 2011 | Y | 316500 | Copper |
| SL-10047 | 438 Haralson Ave | Fairground | B149 | WM-2043 | 1992 | Ductile iron | 2232916 | 1314487 | 1947 | 1946 | 0.75 | 2013 | N | 68400 | Copper |
| SL-10048 | 463 Birch St | College Hill | B079 | WM-1553 | 1926 | Cast iron | 2233994 | 1320698 | 1934 | 1935 | 0.75 | 2013 | Y | 113200 | Unknown |
| SL-10049 | 638 Harvest St | Mill Village | B044 | WM-1308 | 1914 | Cast iron | 2230416 | 1315968 | 1926 | 1924 | 0.75 | 2009 | N | 103800 | Lead |
| SL-10050 | 361 Candler St | Fairground | B157 | WM-2099 | 1991 | Ductile iron | 2232712 | 1315208 | 1932 | 1933 | 0.75 | 0 | N | 96400 | Copper |
| SL-10051 | 440 Tolliver Way | Sunset Park | B214 | WM-2498 | 1953 | Cast iron | 2231122 | 1323819 | 0 | 1951 | 0.75 | 2010 | N | 186100 | Copper |
| SL-10052 | 250 Barrow Ct | Rolling Acres | B240 | WM-2680 | 1963 | Cast iron | 2235943 | 1323081 | 1973 | 1972 | 0.75 | 0 | Y | 251100 | Copper |
| SL-10053 | 348 Paddock St | Westside | B115 | WM-1805 | 1921 | Cast iron | 2229814 | 1318999 | 2023 | 1926 | 0.75 | 2010 | N | 407500 | Lead |
| SL-10054 | 799 Mangum Ct | Sunset Park | B235 | WM-2645 | 1953 | Cast iron | 2229855 | 1323787 | 1954 | 1955 | 0.75 | 2010 | Y | 136400 | Copper |
| SL-10055 | 137 Magnolia Dr | Rolling Acres | B243 | WM-2701 | 1966 | Cast iron | 2238889 | 1321198 | 1972 | 0 | 0.75 | 0 | Y | 247800 | Plastic |
| SL-10056 | 758 Surrey Ct | Pine Ridge | B342 | WM-3394 | 1984 | Ductile iron | 2237091 | 1312558 | 1993 | 1991 | 1.5 | 2010 | Y | 203200 | Unknown |
| SL-10057 | 135 Candler St | Fairground | B148 | WM-2036 | 1936 | Cast iron | 2233716 | 1316133 | 1939 | 1939 | 0.625 | 0 | Y | 78400 | Copper |
| SL-10058 | 923 Lumpkin Ter | Brookhollow | B320 | WM-3240 | 1973 | Ductile iron | 2226610 | 1311568 | 1975 | 1974 | 0.75 | 2009 | Y | 240400 | Copper |
| SL-10059 | 531 Toombs Ave | Mill Village | B059 | WM-1413 | 1913 | Cast iron | 2228020 | 1316680 | 1916 | 0 | 0.75 | 2010 | Y | 131200 | Unknown |

… (9,201 more rows and more columns in the original file)
