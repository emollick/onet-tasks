# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GMMR\_capacity\_workbook.xlsx

[Open the file](output/GMMR_capacity_workbook.xlsx) · Excel workbook, 414 KB

**Sheet: Answers**

| Answers: where the spare goes and whether the schools fit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Service level = calls granted within 2.0 s in the busy hour, 6:34 to 7:34 AM, ten business days, worst customer talkgroup at any site it pays for. Target 95%. |   |   |   |   |   |   |   |
| Case | What changes | Worst customer talkgroup | Customer talkgroups below 95% | Calls denied in ten business days | Worst single model run | Busies | Voice at Hensley |
| Without the schools |   |   |   |   |   |   |   |
| A | Now (log as recorded) | 0.6552 | 9 | 72 | 0.6552 | Misses | Broken |
| B | Now, spare at Shinall as carrier 5 | 0.6552 | 9 | 72 | 0.6552 | Misses | Broken |
| C | After the fix (sites trimmed, spare in as Hensley carrier 3) | 1 | 0 | 0 | 1 | Meets 95% | Clear |
| D | Interim: sites trimmed, Hensley carrier 3 switched off | 0.9928 | 0 | 1 | 0.9928 | Meets 95% | Clear |
| With the schools on Oct 5 |   |   |   |   |   |   |   |
| E | Schools added, nothing fixed | 0.4224 | 13 | 707.55 | 0.2759 | Misses | Broken |
| F | Schools added, spare at Shinall, nothing else fixed | 0.4224 | 13 | 707.55 | 0.2759 | Misses | Broken |
| G | After the fix, schools added (recommended sites) | 0.9942 | 0 | 1.3 | 0.9655 | Meets 95% | Clear |
| I | As G, but Hensley carrier 3 not replaced (switched off) | 0.8438 | 8 | 73.3 | 0.5938 | Misses | Clear |
| Other cases tested |   |   |   |   |   |   |   |
| H | As G, but all four school groups left on Hensley and Sheridan | 0.9242 | 6 | 38 | 0.8276 | Misses | Clear |
| J | As G, but the four foremen left on Sheridan and Hensley | 0.7612 | 10 | 65.625 | 0.6207 | Misses | Clear |
| K | As G, but North A needs Sheridan as well as Hensley | 0.9736 | 0 | 8.975 | 0.931 | Meets 95% | Clear |
| L | As G, with 1.5 times the school traffic | 0.9862 | 0 | 2.8 | 0.931 | Meets 95% | Clear |
| M | As G, with 2 times the school traffic | 0.9787 | 0 | 5.175 | 0.931 | Meets 95% | Clear |
| N | Spare at Sheridan as carrier 3, sites not trimmed, no schools (NOT LICENSED) | 1 | 0 | 0 | 1 | Not licensed | Broken |
| O | As N, with schools on Hensley and Sheridan (NOT LICENSED) | 0.9233 | 2 | 15.775 | 0.7931 | Not licensed | Broken |
| Spare: not Shinall. All seven Shinall traffic slots were never busy at once in 15 days, so a fifth carrier there changes nothing (A and B are identical). It replaces Hensley carrier 3. |   |   |   |   |   |   |   |
| Schools: yes with case G. It takes both the site change and the Hensley repeater. Without the repeater it is case I. If the school groups are left open on both sites it is case H. |   |   |   |   |   |   |   |
| Worst single model run is one set of ten days out of 40. Talkgroups with few busy-hour calls move most: Coop line ops (7701) makes three or four calls a day in that hour, so one slow call in ten days costs it about 3 points. |   |   |   |   |   |   |   |
| Cases N and O put the spare on 464.3375 at Sheridan. The license copy shows no construction notice and the one-year build deadline passed Jun 11, 2026. They are here for comparison only. |   |   |   |   |   |   |   |

**Sheet: Load by site**

| Load and service level by site, busy hour 6:34 to 7:34 AM |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Average of ten business days, Aug 31 to Sep 14 (Labor Day left out). |   |   |   |   |   |   |   |   |   |   |
| 1. NOW, no schools |   |   |   |   |   |   |   |   |   |   |
| Site | Installed slots | Traffic slots | Slots in use, average | Traffic slots in use | Calls asking for site, per day | Granted within 2.0 s | Calls denied, per day | Worst customer talkgroup at this site | Its service level | Meets 95%? |
| Shinall | 8 | 7 | 1.68 | 0.24 | 396.5 | 0.9311 | 3.6 | 7701 SPEC Line Ops | 0.697 | No |
| Hensley | 6 | 5 | 0.8 | 0.16 | 177.2 | 0.9041 | 1.7 | 7701 SPEC Line Ops | 0.697 | No |
| Lonoke | 4 | 3 | 0.4 | 0.1333 | 88.9 | 0.9449 | 0.4 | 7701 SPEC Line Ops | 0.6875 | No |
| Conway | 4 | 3 | 0.32 | 0.1067 | 82.5 | 0.9891 | 0.1 | 7701 SPEC Line Ops | 0.7273 | No |
| Sheridan | 4 | 3 | 1.56 | 0.52 | 356.7 | 0.8977 | 4.6 | 7701 SPEC Line Ops | 0.6552 | No |
| 2. AFTER the fix, no schools |   |   |   |   |   |   |   |   |   |   |
| Site | Installed slots | Traffic slots | Slots in use, average | Traffic slots in use | Calls asking for site, per day | Granted within 2.0 s | Calls denied, per day | Worst customer talkgroup at this site | Its service level | Meets 95%? |
| Shinall | 8 | 7 | 1.69 | 0.2414 | 396.5 | 1 | 0 | none below 100% | 1 | Yes |
| Hensley | 6 | 5 | 0.8 | 0.16 | 175.9 | 1 | 0 | none below 100% | 1 | Yes |
| Lonoke | 4 | 3 | 0.4 | 0.1333 | 88.9 | 1 | 0 | none below 100% | 1 | Yes |
| Conway | 4 | 3 | 0.32 | 0.1067 | 82.5 | 1 | 0 | none below 100% | 1 | Yes |
| Sheridan | 4 | 3 | 0.32 | 0.1067 | 70.1 | 1 | 0 | none below 100% | 1 | Yes |
| 3. NOW, schools added and nothing fixed |   |   |   |   |   |   |   |   |   |   |
| Site | Installed slots | Traffic slots | Slots in use, average | Traffic slots in use | Calls asking for site, per day | Granted within 2.0 s | Calls denied, per day | Worst customer talkgroup at this site | Its service level | Meets 95%? |
| Shinall | 8 | 7 | 1.58 | 0.2257 | 396.373 | 0.7128 | 25.97 | 7701 SPEC Line Ops | 0.5212 | No |
| Hensley | 6 | 5 | 1.61 | 0.322 | 349.863 | 0.6071 | 30.205 | 7701 SPEC Line Ops | 0.53 | No |
| Lonoke | 4 | 3 | 0.39 | 0.13 | 88.855 | 0.8352 | 3.195 | 7701 SPEC Line Ops | 0.5247 | No |
| Conway | 4 | 3 | 0.32 | 0.1067 | 82.5075 | 0.9812 | 0.35 | 7701 SPEC Line Ops | 0.5303 | No |
| Sheridan | 4 | 3 | 2.3 | 0.7667 | 529.347 | 0.5996 | 47.6075 | 7701 SPEC Line Ops | 0.4224 | No |
| 4. AFTER the fix, with schools |   |   |   |   |   |   |   |   |   |   |
| Site | Installed slots | Traffic slots | Slots in use, average | Traffic slots in use | Calls asking for site, per day | Granted within 2.0 s | Calls denied, per day | Worst customer talkgroup at this site | Its service level | Meets 95%? |
| Shinall | 8 | 7 | 1.69 | 0.2414 | 396.413 | 0.9998 | 0.0025 | 7701 SPEC Line Ops | 0.9977 | Yes |
| Hensley | 6 | 5 | 1.56 | 0.312 | 314.118 | 0.9984 | 0.02 | 2102 RBRM South Plant | 0.9942 | Yes |
| Lonoke | 4 | 3 | 0.4 | 0.1333 | 88.855 | 0.9997 | 0 | 7701 SPEC Line Ops | 0.9977 | Yes |
| Conway | 4 | 3 | 0.32 | 0.1067 | 82.4875 | 1 | 0 | 7701 SPEC Line Ops | 0.9992 | Yes |
| Sheridan | 4 | 3 | 0.61 | 0.2033 | 128.868 | 0.9955 | 0.03 | 2102 RBRM South Plant | 0.9942 | Yes |
| Interim: sites trimmed, Hensley carrier 3 off until the spare is in |   |   |   |   |   |   |   |   |   |   |
| Site | Installed slots | Traffic slots | Slots in use, average | Traffic slots in use | Calls asking for site, per day | Granted within 2.0 s | Calls denied, per day | Worst customer talkgroup at this site | Its service level | Meets 95%? |
| Shinall | 8 | 7 | 1.69 | 0.2414 | 396.5 | 0.9997 | 0 | 2101 RBRM Dispatch | 0.999 | Yes |
| Hensley | 4 | 3 | 0.8 | 0.2667 | 175.9 | 0.9977 | 0 | 2102 RBRM South Plant | 0.9928 | Yes |
| Lonoke | 4 | 3 | 0.4 | 0.1333 | 88.9 | 1 | 0 | none below 100% | 1 | Yes |
| Conway | 4 | 3 | 0.32 | 0.1067 | 82.5 | 1 | 0 | none below 100% | 1 | Yes |
| Sheridan | 4 | 3 | 0.32 | 0.1067 | 70.1 | 0.9957 | 0 | 2102 RBRM South Plant | 0.9928 | Yes |
| Why TrunkView looks quiet |   |   |   |   |   |   |   |   |   |   |
| Site | TrunkView peak | This log, same method | Busy-hour slots in use | Queued, by where call started | Queued, with Sheridan full at that moment |   |   |   |   |   |
| Shinall | 0.11 | 0.112 | 0.24 | 519 |   |   |   |   |   |   |
| Hensley | 0.09 | 0.089 | 0.16 | 71 |   |   |   |   |   |   |
| Lonoke | 0.07 | 0.067 | 0.1333 | 10 |   |   |   |   |   |   |
| Conway | 0.07 | 0.067 | 0.1067 | 3 |   |   |   |   |   |   |
| Sheridan | 0.2 | 0.201 | 0.52 | 83 |   |   |   |   |   |   |
| All |   |   |   | 686 | 675 |   |   |   |   |   |
| TrunkView counts talk time only, over every installed slot. It leaves out the 4 second hold after each call and includes the control slot, which carries no voice. It also charges each queued call to the site where it started. A call needs a slot at every site at once, so a call started at Shinall … |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Service by talkgroup**

| Service level by talkgroup at every paid site |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Percent of calls granted within 2.0 s in the busy hour. Red is below 95%. |   |   |   |   |   |   |   |   |   |   |   |
| TG | Talkgroup | Customer | Paid site | Now: calls | Now | After: calls | After | Now + schools | After + schools | After + schools, worst run | After + schools |
| 2101 | RBRM Dispatch | Rocky Branch Ready-Mix | Shinall | 953 | 0.9402 | 953 | 1 | 0.6422 | 0.9995 | 0.9958 | Meets |
| 2101 | RBRM Dispatch | Rocky Branch Ready-Mix | Hensley | 953 | 0.9402 | 953 | 1 | 0.6422 | 0.9995 | 0.9958 | Meets |
| 2102 | RBRM South Plant | Rocky Branch Ready-Mix | Hensley | 279 | 0.8638 | 279 | 1 | 0.577 | 0.9942 | 0.9785 | Meets |
| 2102 | RBRM South Plant | Rocky Branch Ready-Mix | Sheridan | 279 | 0.8638 | 279 | 1 | 0.577 | 0.9942 | 0.9785 | Meets |
| 3301 | FBD Routes | Fourche Bayou Disposal | Shinall | 757 | 0.9036 | 757 | 1 | 0.6248 | 1 | 1 | Meets |
| 4401 | TCMT Dispatch | Twin Creeks Medical Transport | Hensley | 212 | 0.8538 | 212 | 1 | 0.5493 | 0.996 | 0.9858 | Meets |
| 4401 | TCMT Dispatch | Twin Creeks Medical Transport | Sheridan | 212 | 0.8538 | 212 | 1 | 0.5493 | 0.996 | 0.9858 | Meets |
| 5501 | MBT Haul | Moro Bend Timber | Sheridan | 181 | 0.8729 | 181 | 1 | 0.5495 | 0.9948 | 0.989 | Meets |
| 5601 | XCR Dispatch | Crossroads Courier | Shinall | 329 | 1 | 329 | 1 | 1 | 1 | 1 | Meets |
| 5601 | XCR Dispatch | Crossroads Courier | Lonoke | 328 | 1 | 328 | 1 | 1 | 1 | 1 | Meets |
| 5601 | XCR Dispatch | Crossroads Courier | Conway | 329 | 1 | 329 | 1 | 1 | 1 | 1 | Meets |
| 5701 | BBCR Ops | Big Bend Crane &amp; Rigging | Shinall | 298 | 0.8691 | 298 | 1 | 0.5598 | 0.9994 | 0.9966 | Meets |
| 5701 | BBCR Ops | Big Bend Crane &amp; Rigging | Hensley | 274 | 0.8796 | 274 | 1 | 0.5616 | 0.9994 | 0.9964 | Meets |
| 5801 | CRC Cabs | Cadron Ridge Cab | Shinall | 370 | 1 | 370 | 1 | 1 | 1 | 1 | Meets |
| 5801 | CRC Cabs | Cadron Ridge Cab | Conway | 463 | 1 | 463 | 1 | 1 | 1 | 1 | Meets |
| 5811 | RMS Shuttle | River Market Shuttle | Shinall | 272 | 1 | 272 | 1 | 1 | 1 | 1 | Meets |
| 5821 | CWP Patrol | Capitol Watch Patrol | Shinall | 53 | 1 | 53 | 1 | 1 | 1 | 1 | Meets |
| 5831 | BTW Tow | Baseline Towing | Shinall | 406 | 0.8867 | 406 | 1 | 0.5848 | 1 | 1 | Meets |
| 5841 | AMS Service | Arch Street Mechanical | Shinall | 466 | 0.8991 | 466 | 1 | 0.5743 | 1 | 1 | Meets |
| 5901 | LPG Elevator | Lonoke Prairie Grain | Lonoke | 231 | 1 | 231 | 1 | 1 | 1 | 1 | Meets |
| 6101 | HCSD North A | Hurricane Creek School District | Hensley | - | - | - | - | 0.6127 | 0.9994 | 0.9966 | Meets |
| 6102 | HCSD North B | Hurricane Creek School District | Hensley | - | - | - | - | 0.6297 | 0.9997 | 0.9968 | Meets |
| 6103 | HCSD South | Hurricane Creek School District | Sheridan | - | - | - | - | 0.5793 | 0.9968 | 0.9882 | Meets |
| 6104 | HCSD Special routes and shop | Hurricane Creek School District | Hensley | - | - | - | - | 0.5557 | 0.9948 | 0.9836 | Meets |
| 6104 | HCSD Special routes and shop | Hurricane Creek School District | Sheridan | - | - | - | - | 0.5557 | 0.9948 | 0.9836 | Meets |
| 7701 | SPEC Line Ops | Saline Prairie Electric Coop | Shinall | 33 | 0.697 | 33 | 1 | 0.5212 | 0.9977 | 0.9697 | Meets |
| 7701 | SPEC Line Ops | Saline Prairie Electric Coop | Hensley | 33 | 0.697 | 33 | 1 | 0.53 | 0.9977 | 0.9697 | Meets |
| 7701 | SPEC Line Ops | Saline Prairie Electric Coop | Lonoke | 32 | 0.6875 | 32 | 1 | 0.5247 | 0.9977 | 0.9688 | Meets |
| 7701 | SPEC Line Ops | Saline Prairie Electric Coop | Conway | 33 | 0.7273 | 33 | 1 | 0.5303 | 0.9992 | 0.9697 | Meets |
| 7701 | SPEC Line Ops | Saline Prairie Electric Coop | Sheridan | 29 | 0.6552 | 29 | 1 | 0.4224 | 0.9974 | 0.9655 | Meets |
| 1001 | GMMR Shop | Granite Mountain Mobile Radio (internal) | Shinall | 28 | 1 | 28 | 1 | 1 | 1 | 1 | Meets |
| 1001 | GMMR Shop | Granite Mountain Mobile Radio (internal) | Hensley | 8 | 1 | 8 | 1 | 1 | 1 | 1 | Meets |
| 1001 | GMMR Shop | Granite Mountain Mobile Radio (internal) | Lonoke | no calls | no calls | no calls | no calls | no calls | no calls | no calls | no calls |
| 1001 | GMMR Shop | Granite Mountain Mobile Radio (internal) | Conway | no calls | no calls | no calls | no calls | no calls | no calls | no calls | no calls |
| 1001 | GMMR Shop | Granite Mountain Mobile Radio (internal) | Sheridan | no calls | no calls | no calls | no calls | no calls | no calls | no calls | no calls |
| Calls are the ten-day total in the busy hour. The controller starts a call only when every site in it has a free slot, so a talkgroup gets much the same wait at each of its sites. "Now + schools" for the four school groups assumes both Hensley and Sheridan, because that is what the controller would … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Key-in sites**

| Sites allowed for every talkgroup: key these in |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| For Gregory. Set valid\_sites exactly as shown in column E. Everything else on the talkgroup stays as it is. |   |   |   |   |   |   |   |   |   |   |   |
| TG | Alias | Customer | Sites now | SET valid\_sites TO | 1 Shinall | 2 Hensley | 3 Lonoke | 4 Conway | 5 Sheridan | Change | Why |
| 1001 | GMMR Shop | Granite Mountain Mobile Radio | 1, 2, 3, 4, 5 | \[1, 2, 3, 4, 5\] | Y | Y | Y | Y | Y | No change | Our own group, all five sites. |
| 2101 | RBRM Dispatch | Rocky Branch Ready-Mix | 1, 2, 3, 4, 5 | \[1, 2\] | Y | Y |   |   |   | Remove 3, 4, 5 | Pays for Shinall and Hensley. Mixer 31 (10231) sits on a charger at the Sheridan shop with a dead engine and pulls every Rocky Branch call into Sheridan. |
| 2102 | RBRM South Plant | Rocky Branch Ready-Mix | 1, 2, 3, 4, 5 | \[2, 5\] |   | Y |   |   | Y | Remove 1, 3, 4 | Pays for Hensley and Sheridan. |
| 3301 | FBD Routes | Fourche Bayou Disposal | 1, 2, 3, 4, 5 | \[1\] | Y |   |   |   |   | Remove 2, 3, 4, 5 | Pays for Shinall. Take-home truck 18 (12118) pulls calls into Sheridan before 7:40 AM. |
| 4401 | TCMT Dispatch | Twin Creeks Medical Transport | 1, 2, 3, 4, 5 | \[2, 5\] |   | Y |   |   | Y | Remove 1, 3, 4 | Pays for Hensley and Sheridan. Shuts the copied 14407 out of Conway. |
| 5501 | MBT Haul | Moro Bend Timber | 1, 2, 3, 4, 5 | \[5\] |   |   |   |   | Y | Remove 1, 2, 3, 4 | Pays for Sheridan only. |
| 5601 | XCR Dispatch | Crossroads Courier | 1, 2, 3, 4, 5 | \[1, 3, 4\] | Y |   | Y | Y |   | Remove 2, 5 | Pays for Shinall, Lonoke and Conway. |
| 5701 | BBCR Ops | Big Bend Crane &amp; Rigging | 1, 2, 3, 4, 5 | \[1, 2, 3\] | Y | Y | Y |   |   | Remove 4, 5 | Pays for Shinall and Hensley. Lonoke left open for crane trucks 11 and 12 (16111, 16112) on the grain-bin job through December. They made 156 calls from there. Remove Lonoke when the job ends. Take-home crane truck 5 (16105) loses Sheridan. |
| 5801 | CRC Cabs | Cadron Ridge Cab | 1, 2, 3, 4, 5 | \[1, 4\] | Y |   |   | Y |   | Remove 2, 3, 5 | Pays for Shinall and Conway. |
| 5811 | RMS Shuttle | River Market Shuttle | 1, 2, 3, 4, 5 | \[1\] | Y |   |   |   |   | Remove 2, 3, 4, 5 | Pays for Shinall. |
| 5821 | CWP Patrol | Capitol Watch Patrol | 1, 2, 3, 4, 5 | \[1\] | Y |   |   |   |   | Remove 2, 3, 4, 5 | Pays for Shinall. |
| 5831 | BTW Tow | Baseline Towing | 1, 2, 3, 4, 5 | \[1\] | Y |   |   |   |   | Remove 2, 3, 4, 5 | Pays for Shinall. Take-home wrecker 6 (17606) pulls calls into Sheridan. |
| 5841 | AMS Service | Arch Street Mechanical | 1, 2, 3, 4, 5 | \[1\] | Y |   |   |   |   | Remove 2, 3, 4, 5 | Pays for Shinall. Take-home service van 9 (18109) pulls calls into Sheridan. |
| 5901 | LPG Elevator | Lonoke Prairie Grain | 1, 2, 3, 4, 5 | \[3\] |   |   | Y |   |   | Remove 1, 2, 4, 5 | Pays for Lonoke. |
| 6101 | HCSD North A | Hurricane Creek School District | not built yet | \[2\] |   | Y |   |   |   | Create | NEW. East End, Hensley, Woodson. Yard is 12.2 mi from Hensley, inside its 20 mi radius. Must not include Sheridan. |
| 6102 | HCSD North B | Hurricane Creek School District | not built yet | \[2\] |   | Y |   |   |   | Create | NEW. Hensley, Wrightsville, Hwy 365. Same as North A. |
| 6103 | HCSD South | Hurricane Creek School District | not built yet | \[5\] |   |   |   |   | Y | Create | NEW. Sheridan, Prattsville, Leola. Yard is 6.5 mi from Sheridan. |
| 6104 | HCSD Special routes and shop | Hurricane Creek School District | not built yet | \[2, 5\] |   | Y |   |   | Y | Create | NEW. Whole district, so it needs both. |
| 7701 | SPEC Line Ops | Saline Prairie Electric Coop | 1, 2, 3, 4, 5 | \[1, 2, 3, 4, 5\] | Y | Y | Y | Y | Y | No change | Pays for all five sites. No change. |
| Other settings, in this order |   |   |   |   |   |   |   |   |   |   |   |
| Step | Setting | Where | Now | Change to |   |   |   |   |   | When | Why |
| 1 | Save a copy of the running config | Controller | - | - |   |   |   |   |   | Thu night, first | So the change can be backed out. |
| 2 | valid\_sites, 13 existing talkgroups | Table above | 1 to 5 | Column E |   |   |   |   |   | Thu night | Traffic is light after 6 PM. Must be in before 5 AM Friday, so Friday's busy hour proves it. |
| 3 | Hensley carrier 3 state | Site 2, carrier 3 | IN\_SERVICE | Out of service |   |   |   |   |   | Thu, after step 2 | Stops calls landing on the deaf receiver. With the sites trimmed, Hensley carries today's load on three traffic slots (case D). |
| 4 | Hensley carrier 3 state | Site 2, carrier 3 | Out of service | IN\_SERVICE |   |   |   |   |   | Fri | Only after Scott confirms the new receiver reads about -119 to -121 dBm. |
| 5 | rx\_noise\_high\_dbm | Alarms | null | -110 |   |   |   |   |   | Fri | No noise alarm was set, so nothing warned us for two weeks. |
| 6 | Talkgroups 6101 to 6104 | New | - | Table above |   |   |   |   |   | By Sep 25 | call\_start, hang\_time\_s SYSTEM and priority 5, same as the others. |
| 7 | Radio programming, North A and North B | School radios | - | Hensley only |   |   |   |   |   | Before install | The yard is closer to Sheridan. A North radio that settles on Sheridan will hear nothing, because its talkgroup is not allowed there. |
| 8 | radio\_serial\_check | System | OFF | ON |   |   |   |   |   | When serials are loaded | Stops the next copied ID. Do not turn it on until every radio's serial is loaded and support for our models is confirmed, or good radios may be locked out. |
| Leave group\_call\_start, group\_hang\_time\_s and queue\_timeout\_s alone. The fix does not need them changed. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Radio IDs**

| Radio IDs seen at two sites within 60 seconds, and the ID not on the list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One is a copied radio: 14407. The rest are trucks on the edge between two sites, plus our own loaner. |   |   |   |   |   |   |   |   |
| Radio ID | Customer | Unit | Site changes within 60 s | Shortest gap, s | Sites | Coverage overlaps? | Best signal on the weaker side, dBm | Verdict |
| 14407 | Twin Creeks Medical Transport | Van 7 | 29 | 25 | Conway, Hensley, Sheridan | No: Conway-Hensley 42.7 mi, Conway-Sheridan 54.1 mi | -75 | COPIED. Strong signal at Conway and at Hensley or Sheridan seconds apart. No single radio can do that. |
| 19006 | Saline Prairie Electric Coop | Line truck 6 | 81 | 12 | Conway, Hensley, Lonoke, Sheridan, Shinall | Yes | -103 | Real radio on the edge between sites. Leave it alone. |
| 15611 | Crossroads Courier | Courier van 11 | 43 | 12 | Conway, Lonoke, Shinall | Yes | -102 | Real radio on the edge between sites. Leave it alone. |
| 15604 | Crossroads Courier | Courier van 4 | 40 | 12 | Conway, Lonoke, Shinall | Yes | -105 | Real radio on the edge between sites. Leave it alone. |
| 15615 | Crossroads Courier | Courier van 15 | 40 | 12 | Conway, Lonoke, Shinall | Yes | -106 | Real radio on the edge between sites. Leave it alone. |
| 10402 | Rocky Branch Ready-Mix | Mixer S-2 | 38 | 12 | Hensley, Sheridan | Yes | -103 | Real radio on the edge between sites. Leave it alone. |
| 10233 | Rocky Branch Ready-Mix | Mixer 33 | 37 | 13 | Hensley, Shinall | Yes | -105 | Real radio on the edge between sites. Leave it alone. |
| 10225 | Rocky Branch Ready-Mix | Mixer 25 | 35 | 13 | Hensley, Shinall | Yes | -105 | Real radio on the edge between sites. Leave it alone. |
| 10408 | Rocky Branch Ready-Mix | Mixer S-8 | 34 | 12 | Hensley, Sheridan | Yes | -104 | Real radio on the edge between sites. Leave it alone. |
| 16104 | Big Bend Crane &amp; Rigging | Crane truck 4 | 32 | 15 | Hensley, Shinall | Yes | -103 | Real radio on the edge between sites. Leave it alone. |
| 10209 | Rocky Branch Ready-Mix | Mixer 9 | 31 | 15 | Hensley, Shinall | Yes | -105 | Real radio on the edge between sites. Leave it alone. |
| 16709 | Cadron Ridge Cab | Cab 9 | 28 | 16 | Conway, Shinall | Yes | -103 | Real radio on the edge between sites. Leave it alone. |
| 14410 | Twin Creeks Medical Transport | Van 10 | 23 | 13 | Hensley, Sheridan | Yes | -105 | Real radio on the edge between sites. Leave it alone. |
| 14403 | Twin Creeks Medical Transport | Van 3 | 22 | 20 | Hensley, Sheridan | Yes | -105 | Real radio on the edge between sites. Leave it alone. |
| 10214 | Rocky Branch Ready-Mix | Mixer 14 | 18 | 12 | Hensley, Shinall | Yes | -104 | Real radio on the edge between sites. Leave it alone. |
| 10227 | Rocky Branch Ready-Mix | Mixer 27 | 1 | 50 | Hensley, Shinall | Yes | -113 | Real radio on the edge between sites. Leave it alone. |
| 10232 | Rocky Branch Ready-Mix | Mixer 32 | 1 | 33 | Hensley, Shinall | Yes | -107 | Real radio on the edge between sites. Leave it alone. |
| 10238 | Rocky Branch Ready-Mix | Mixer 38 | 1 | 51 | Hensley, Shinall | Yes | -107 | Real radio on the edge between sites. Leave it alone. |
| 14405 | Twin Creeks Medical Transport | Van 5 | 1 | 48 | Hensley, Sheridan | Yes | -106 | Real radio on the edge between sites. Leave it alone. |
| 15606 | Crossroads Courier | Courier van 6 | 1 | 53 | Conway, Shinall | Yes | -107 | Real radio on the edge between sites. Leave it alone. |
| 16113 | Big Bend Crane &amp; Rigging | Crane truck 13 | 1 | 3 | Hensley, Shinall | Yes | -108 | Real radio on the edge between sites. Leave it alone. |
| 16708 | Cadron Ridge Cab | Cab 8 | 1 | 7 | Conway, Shinall | Yes | -107 | Real radio on the edge between sites. Leave it alone. |
| 19011 | Saline Prairie Electric Coop | Line truck 11 | 1 | 8 | Conway, Shinall | Yes | -104 | Real radio on the edge between sites. Leave it alone. |
| Total |   |   | 539 |   |   |   |   | 23 IDs, 1 of them copied |
| The ID that is not on our list |   |   |   |   |   |   |   |   |
| 18852 | Rocky Branch Ready-Mix | Mixer 22 loaner | - | - | Shinall, Hensley | Yes | - | OURS. Loaner issued Aug 27, ticket T-2611, while 10222 is on the bench. 10222 never appears in the log. Do not kill it. Add it to the unit list. |
| Copied ID 14407 (Twin Creeks Van 7): what the log shows |   |   |   |   |   |   |   |   |
| First seen at Conway Sep 2, 10:29 AM, and every day since through Sep 14. Every evening, on the air by 7:45 PM and off between 8:40 and 11:35 PM, weekends included. Most weekdays also 10 to 11:30 AM, some 2:20 to 4 PM. |   |   |   |   |   |   |   |   |
| Signal at Conway never moves outside -74 to -77 dBm, so it is sitting still, close to the Conway site. Van 7's signal moves around as a van's does. |   |   |   |   |   |   |   |   |
| It keyed up 55 times, 0.4 to 1.1 s each, no voice. That is the evening clicking in ticket T-2622. |   |   |   |   |   |   |   |   |
| The controller keeps one location per ID. 66 Twin Creeks dispatcher calls went out while it had Van 7 at Conway, 54 of them before 5 PM. That is why Van 7 misses calls (T-2619, T-2623). |   |   |   |   |   |   |   |   |
| Killing 14407 also kills Van 7. Give Van 7 a new ID first. 14413 is the next free number in the Twin Creeks block. Send the kill when the copy is on the air, after 7:45 PM, and watch that 14407 does not come back at Conway. |   |   |   |   |   |   |   |   |
| Nothing here says who has it. It can also listen, because the channel is not encrypted. |   |   |   |   |   |   |   |   |
| Real radios holding calls at sites their customer does not pay for |   |   |   |   |   |   |   |   |
| Radio ID | Customer | Unit | Site | Days seen | Hours there |   |   | What happens after the site change |
| 10231 | Rocky Branch Ready-Mix | Mixer 31 | Sheridan | 15 | All day, every day |   |   | Engine out since July, parked on charger. No effect on Rocky Branch. Ask Hector to switch it off. |
| 12118 | Fourche Bayou Disposal | Route truck 18 (foreman) | Sheridan | 10 | 5:20-7:40 AM, 4:20-5:30 PM |   |   | Foreman has no dispatch from home until he reaches Shinall coverage. |
| 16105 | Big Bend Crane &amp; Rigging | Crane truck 5 (foreman) | Sheridan | 10 | 5:20-7:40 AM, 4:20-5:30 PM |   |   | Same, until he reaches Hensley or Shinall. |
| 17606 | Baseline Towing | Wrecker 6 (foreman) | Sheridan | 10 | 5:20-7:40 AM, 4:20-5:30 PM |   |   | Same, until he reaches Shinall. |
| 18109 | Arch Street Mechanical | Service van 9 (foreman) | Sheridan | 10 | 5:20-7:40 AM, 4:20-5:30 PM |   |   | Same, until he reaches Shinall. |
| 16111 | Big Bend Crane &amp; Rigging | Crane truck 11 | Lonoke | 9 | Working day |   |   | Left open through December. Not paid for: your call whether to bill it. |
| 16112 | Big Bend Crane &amp; Rigging | Crane truck 12 | Lonoke | 10 | Working day |   |   | As 16111. |

**Sheet: Hensley carrier 3**

| Hensley carrier 3 receiver noise |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The receiver went deaf between the 5:00 PM and 6:00 PM readings on Sep 3, when lightning took the utility feed at 5:38 PM. |   |   |   |   |   |   |   |
| Day | Carrier 1, dBm | Carrier 2, dBm | Carrier 3, dBm | Carrier 3 worse than carrier 2, dB | Calls started at Hensley since 6 PM Sep 3 | On carrier 3 | On carriers 1 and 2 |
| 2026-08-31 | -120.8 | -119.7 | -121.1 | -1.4 | Calls | 828 | 1345 |
| 2026-09-01 | -120.6 | -119.6 | -121.1 | -1.5 | Key-ups per call | 3.85 | 2.49 |
| 2026-09-02 | -120.7 | -119.5 | -121 | -1.5 | Seconds of talk per call | 3.47 | 10.68 |
| 2026-09-03 | -120.6 | -119.5 | -115.7 | 3.8 | Share of calls | 0.381 | 0.619 |
| 2026-09-04 | -120.5 | -119.6 | -99.6 | 20 |   |   |   |
| 2026-09-05 | -120.7 | -119.4 | -99.1 | 20.3 | On carrier 3, drivers key up more often and say less each time: they are repeating themselves. |   |   |
| 2026-09-06 | -120.6 | -119.6 | -99 | 20.6 |   |   |   |
| 2026-09-07 | -120.7 | -119.5 | -99.3 | 20.2 | Transmit power and VSWR on carrier 3 did not change, so drivers hear dispatch fine and dispatch cannot hear them. That matches T-2617. |   |   |
| 2026-09-08 | -120.4 | -119.5 | -99.2 | 20.3 |   |   |   |
| 2026-09-09 | -120.7 | -119.5 | -99.5 | 20 |   |   |   |
| 2026-09-10 | -120.6 | -119.6 | -99.6 | 20 | Carriers 1 and 2 stayed at normal noise, so the antenna and shared feed look sound. The log cannot tell a bad receiver from a bad port or jumper. Scott should put a 50 ohm load on the carrier 3 receiver input before the swap. If noise stays near -99 the repeater is bad. If it drops to about -120, … |   |   |
| 2026-09-11 | -120.6 | -119.6 | -99.8 | 19.8 |   |   |   |
| 2026-09-12 | -120.7 | -119.5 | -99.6 | 19.9 |   |   |   |
| 2026-09-13 | -120.6 | -119.6 | -99.6 | 20 |   |   |   |
| 2026-09-14 | -120.7 | -119.6 | -99.5 | 20.1 |   |   |   |

(1 chart on this sheet)

**Sheet: School load**

| Hurricane Creek load, from their recorder log |   |   |   |   |   |
|---|---|---|---|---|---|
| Aug 31 to Sep 4, five school days, 9,271 transmissions. Traffic scaled from today's working radios to 60 vehicles, channel by channel. |   |   |   |   |   |
|   | 6101 North A | 6102 North B | 6103 South | 6104 Special, shop | All |
| Their channel | CH1 | CH2 | CH3 | CH4 |   |
| Sites we give it | Hensley | Hensley | Sheridan | Hensley, Sheridan |   |
| Vehicles with a radio in the log | 14 | 12 | 10 | 8 | 44 |
| Vehicles on Oct 5 | 18 | 16 | 15 | 11 | 60 |
| Scale factor | 1.2857 | 1.3333 | 1.5 | 1.375 | 1.3636 |
| Transmissions in the week | 3296 | 3241 | 1617 | 1117 | 9271 |
| Transmissions per busy hour, as logged | 146.4 | 159.2 | 74.4 | 41.8 | 421.8 |
| Calls per busy hour, as logged (gaps of 4 s or less joined) | 62.8 | 61.4 | 27.6 | 19.6 | 171.4 |
| Average slots in use, as logged, with 4 s hold | 0.2607 | 0.2807 | 0.1258 | 0.0759 | 0.7431 |
| Calls per busy hour at 60 vehicles | 80.7429 | 81.8667 | 41.4 | 26.95 | 230.959 |
| Average slots in use at 60 vehicles | 0.3352 | 0.3743 | 0.1886 | 0.1043 | 1.0025 |
| Added at Hensley | 0.3352 | 0.3743 |   | 0.1043 | 0.8138 |
| Added at Sheridan |   |   | 0.1886 | 0.1043 | 0.293 |
| Busy hour is ours, 6:34 to 7:34 AM. Their morning run falls in the same hour. Their clock is already local; ours is UTC. |   |   |   |   |   |
| The model totals on Load by site are slightly lower than straight scaling because extra talk on a busy channel joins a call already up. |   |   |   |   |   |
| Scaling assumes the 16 vehicles now on cell phones talk as much as the 44 with radios. Cases L and M on Answers test 1.5 and 2 times that. |   |   |   |   |   |
| Where each group runs is from Exhibit 1. That Wrightsville and East End are inside Hensley's 20 mi and Prattsville and Leola inside Sheridan's 20 mi is judged from the map, not a drive test. |   |   |   |   |   |

**Sheet: Tickets**

| Trouble tickets matched to the cause |   |   |   |   |   |
|---|---|---|---|---|---|
| What the call log shows at the time of each ticket. |   |   |   |   |   |
| Ticket | Logged | Customer | Unit | Cause | What the log shows |
| T-2611 | 2026-08-27 14:20 | Rocky Branch Ready-Mix | Mixer 22 | Not a fault | Loaner 18852 is the ID that is not on the list. Add it. |
| T-2612 | 2026-08-31 07:20 | Fourche Bayou Disposal | several | Sheridan full | Fourche Bayou queued 11 times that morning, 1 denied. |
| T-2613 | 2026-09-01 06:20 | Rocky Branch Ready-Mix | Dispatch console | Sheridan full | Denied at 6:18:23 AM after 12 s. Sheridan full. |
| T-2614 | 2026-09-02 07:10 | Arch Street Mechanical | Dispatch | Sheridan full | 8 calls queued that morning, 3 denied. |
| T-2615 | 2026-09-02 15:45 | River Market Shuttle | Shuttle 4 | Battery | Closed. Not related. |
| T-2616 | 2026-09-03 17:50 | (internal) | Hensley | Start of Hensley fault | Carrier 3 noise jumped from -121 to -101 dBm between the 5 PM and 6 PM readings. |
| T-2617 | 2026-09-04 05:30 | Rocky Branch Ready-Mix | Mixer 6 | Hensley carrier 3 | Two calls at 5:25 AM on carrier 3, then a third on carrier 1. The hand mic was not the problem. |
| T-2618 | 2026-09-04 07:20 | Rocky Branch Ready-Mix | Mixer S-4 | Hensley carrier 3 | Two calls at 7:15 AM on carrier 3, repeated on carrier 1. |
| T-2619 | 2026-09-04 15:30 | Twin Creeks Medical Transport | Van 7 | Copied ID 14407 | The controller flipped Van 7 to Conway 6 times from 10:17 to 10:41 AM and 11 times from 2:38 to 3:29 PM. Van 7's own equipment tests good. |
| T-2620 | 2026-09-08 06:30 | Fourche Bayou Disposal | Route 6 | Sheridan full | Two denials in a row for truck 6, 6:23:51 and 6:24:07 AM. The log shows two, not three. |
| T-2621 | 2026-09-08 11:40 | Rocky Branch Ready-Mix | Mixer 19 | Hensley carrier 3 | Two calls at 8:07 AM on carrier 3, repeated on carrier 1. |
| T-2622 | 2026-09-08 20:15 | Twin Creeks Medical Transport | Night desk | Copied ID 14407 | Key-ups under 1.2 s from 14407 at Conway every evening from Sep 2 on. |
| T-2623 | 2026-09-09 10:40 | Twin Creeks Medical Transport | Van 7 | Copied ID 14407 | 14407 jumped between Conway and Van 7's site repeatedly from 10:02 AM. |
| T-2624 | 2026-09-09 13:50 | Saline Prairie Electric Coop | Line truck 14 | Hensley carrier 3 | Call from Hensley at 1:40 PM landed on carrier 3. No noise alarm is set, so none showed. |
| T-2625 | 2026-09-10 06:40 | Twin Creeks Medical Transport | Dispatch | Sheridan full | Waits of 11.0 s at 6:17 AM and a denial at 6:35 AM. |
| T-2626 | 2026-09-10 07:05 | Big Bend Crane &amp; Rigging | Crane truck 8 | Hensley carrier 3 | Two calls at 7:00 AM on carrier 3, then repeated on carrier 1. |
| T-2627 | 2026-09-11 13:15 | Crossroads Courier | Van 11 | No coverage | Closed. Not related. |
| T-2628 | 2026-09-14 06:55 | Rocky Branch Ready-Mix | Dispatch | Sheridan full | Denied at 6:23 AM (dispatch) and 6:53 AM (Mixer 6). Not a Shinall problem. |

**Sheet: Counts**

| Model counts behind the percentages |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Busy-hour calls by case, talkgroup and paid site. Cases A and C are counted live from the Busy hour log tab; the school cases are totals of 40 model runs. |   |   |   |   |   |   |   |   |   |
| Case | TG | Site no. | Site | Calls | Granted within 2.0 s | Denied | Percent | Worst single run | Counts as missed |
| A | 2101 | 1 | Shinall | 953 | 896 | 5 | 0.9402 | 0.9391 | 1 |
| A | 2101 | 2 | Hensley | 953 | 896 | 5 | 0.9402 | 0.9391 | 0 |
| A | 2102 | 2 | Hensley | 279 | 241 | 5 | 0.8638 | 0.8638 | 1 |
| A | 2102 | 5 | Sheridan | 279 | 241 | 5 | 0.8638 | 0.8638 | 0 |
| A | 3301 | 1 | Shinall | 757 | 684 | 13 | 0.9036 | 0.9036 | 1 |
| A | 4401 | 2 | Hensley | 212 | 181 | 4 | 0.8538 | 0.8538 | 1 |
| A | 4401 | 5 | Sheridan | 212 | 181 | 4 | 0.8538 | 0.8538 | 0 |
| A | 5501 | 5 | Sheridan | 181 | 158 | 2 | 0.8729 | 0.8729 | 1 |
| A | 5601 | 1 | Shinall | 329 | 329 | 0 | 1 | 1 | 0 |
| A | 5601 | 3 | Lonoke | 328 | 328 | 0 | 1 | 1 | 0 |
| A | 5601 | 4 | Conway | 329 | 329 | 0 | 1 | 1 | 0 |
| A | 5701 | 1 | Shinall | 298 | 259 | 3 | 0.8691 | 0.8691 | 1 |
| A | 5701 | 2 | Hensley | 274 | 241 | 3 | 0.8796 | 0.8796 | 0 |
| A | 5801 | 1 | Shinall | 370 | 370 | 0 | 1 | 1 | 0 |
| A | 5801 | 4 | Conway | 463 | 463 | 0 | 1 | 1 | 0 |
| A | 5811 | 1 | Shinall | 272 | 272 | 0 | 1 | 1 | 0 |
| A | 5821 | 1 | Shinall | 53 | 53 | 0 | 1 | 1 | 0 |
| A | 5831 | 1 | Shinall | 406 | 360 | 5 | 0.8867 | 0.8867 | 1 |
| A | 5841 | 1 | Shinall | 466 | 419 | 9 | 0.8991 | 0.8991 | 1 |
| A | 5901 | 3 | Lonoke | 231 | 231 | 0 | 1 | 1 | 0 |
| A | 7701 | 1 | Shinall | 33 | 23 | 1 | 0.697 | 0.697 | 1 |
| A | 7701 | 2 | Hensley | 33 | 23 | 1 | 0.697 | 0.697 | 0 |
| A | 7701 | 3 | Lonoke | 32 | 22 | 1 | 0.6875 | 0.6875 | 0 |
| A | 7701 | 4 | Conway | 33 | 24 | 1 | 0.7273 | 0.7273 | 0 |
| A | 7701 | 5 | Sheridan | 29 | 19 | 1 | 0.6552 | 0.6552 | 0 |
| A | 1001 | 1 | Shinall | 28 | 28 | 0 | 1 | 1 | 0 |
| A | 1001 | 2 | Hensley | 8 | 8 | 0 | 1 | 1 | 0 |
| B | 2101 | 1 | Shinall | 953 | 895 | 5 | 0.9391 | 0.9391 | 1 |
| B | 2101 | 2 | Hensley | 953 | 895 | 5 | 0.9391 | 0.9391 | 0 |
| B | 2102 | 2 | Hensley | 279 | 241 | 4 | 0.8638 | 0.8638 | 1 |
| B | 2102 | 5 | Sheridan | 279 | 241 | 4 | 0.8638 | 0.8638 | 0 |
| B | 3301 | 1 | Shinall | 757 | 684 | 13 | 0.9036 | 0.9036 | 1 |
| B | 4401 | 2 | Hensley | 212 | 181 | 4 | 0.8538 | 0.8538 | 1 |
| B | 4401 | 5 | Sheridan | 212 | 181 | 4 | 0.8538 | 0.8538 | 0 |
| B | 5501 | 5 | Sheridan | 181 | 158 | 2 | 0.8729 | 0.8729 | 1 |
| B | 5601 | 1 | Shinall | 329 | 329 | 0 | 1 | 1 | 0 |
| B | 5601 | 3 | Lonoke | 328 | 328 | 0 | 1 | 1 | 0 |
| B | 5601 | 4 | Conway | 329 | 329 | 0 | 1 | 1 | 0 |
| B | 5701 | 1 | Shinall | 298 | 259 | 3 | 0.8691 | 0.8691 | 1 |
| B | 5701 | 2 | Hensley | 274 | 241 | 3 | 0.8796 | 0.8796 | 0 |
| B | 5801 | 1 | Shinall | 370 | 370 | 0 | 1 | 1 | 0 |
| B | 5801 | 4 | Conway | 463 | 463 | 0 | 1 | 1 | 0 |
| B | 5811 | 1 | Shinall | 272 | 272 | 0 | 1 | 1 | 0 |
| B | 5821 | 1 | Shinall | 53 | 53 | 0 | 1 | 1 | 0 |
| B | 5831 | 1 | Shinall | 406 | 360 | 5 | 0.8867 | 0.8867 | 1 |
| B | 5841 | 1 | Shinall | 466 | 419 | 9 | 0.8991 | 0.8991 | 1 |
| B | 5901 | 3 | Lonoke | 231 | 231 | 0 | 1 | 1 | 0 |
| B | 7701 | 1 | Shinall | 33 | 23 | 1 | 0.697 | 0.697 | 1 |
| B | 7701 | 2 | Hensley | 33 | 23 | 1 | 0.697 | 0.697 | 0 |
| B | 7701 | 3 | Lonoke | 32 | 22 | 1 | 0.6875 | 0.6875 | 0 |
| B | 7701 | 4 | Conway | 33 | 24 | 1 | 0.7273 | 0.7273 | 0 |
| B | 7701 | 5 | Sheridan | 29 | 19 | 1 | 0.6552 | 0.6552 | 0 |
| B | 1001 | 1 | Shinall | 28 | 28 | 0 | 1 | 1 | 0 |
| B | 1001 | 2 | Hensley | 8 | 8 | 0 | 1 | 1 | 0 |
| C | 2101 | 1 | Shinall | 953 | 953 | 0 | 1 | 1 | 0 |
| C | 2101 | 2 | Hensley | 953 | 953 | 0 | 1 | 1 | 0 |
| C | 2102 | 2 | Hensley | 279 | 279 | 0 | 1 | 1 | 0 |

… (411 more rows in the original file)

**Sheet: Busy hour log**

| Busy hour calls, 6:34 to 7:34 AM, ten business days |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight from the call log, plus the replayed wait with the sites trimmed. 1 = that site was asked for a slot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Call | Local time | TG | From ID | From site | Wait now, s | Result | Shinall now | Hensley now | Lonoke now | Conway now | Sheridan now | Wait after, s | Shinall after | Hensley after | Lonoke after |
| 418793 | 2026-08-31 06:34 | 3301 | 9031 | 0 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418794 | 2026-08-31 06:34 | 5501 | 9051 | 0 | 0 | G | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 418795 | 2026-08-31 06:34 | 5841 | 18105 | 1 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418796 | 2026-08-31 06:34 | 2101 | 10229 | 1 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418797 | 2026-08-31 06:34 | 5601 | 9056 | 0 | 0 | G | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |
| 418798 | 2026-08-31 06:34 | 1001 | 9001 | 0 | 0 | G | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 418799 | 2026-08-31 06:35 | 3301 | 12121 | 1 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418800 | 2026-08-31 06:35 | 5701 | 16112 | 3 | 0 | G | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 |
| 418801 | 2026-08-31 06:35 | 5501 | 15110 | 5 | 0 | G | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 418802 | 2026-08-31 06:35 | 5841 | 18108 | 1 | 0.4 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418803 | 2026-08-31 06:35 | 2101 | 10216 | 1 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418804 | 2026-08-31 06:35 | 5841 | 18105 | 1 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418805 | 2026-08-31 06:35 | 5601 | 15616 | 1 | 0 | G | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |
| 418806 | 2026-08-31 06:35 | 4401 | 14401 | 2 | 0 | G | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 418807 | 2026-08-31 06:35 | 5501 | 9051 | 0 | 0 | G | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 418808 | 2026-08-31 06:35 | 2101 | 9021 | 0 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418809 | 2026-08-31 06:36 | 2101 | 10234 | 1 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418810 | 2026-08-31 06:36 | 5701 | 9061 | 0 | 0 | G | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 |
| 418811 | 2026-08-31 06:36 | 2102 | 10405 | 5 | 0 | G | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 418812 | 2026-08-31 06:36 | 5801 | 9067 | 0 | 0 | G | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 418813 | 2026-08-31 06:36 | 2101 | 10205 | 2 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418814 | 2026-08-31 06:36 | 5601 | 15607 | 1 | 0 | G | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |
| 418815 | 2026-08-31 06:36 | 5831 | 17607 | 1 | 1.7 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418816 | 2026-08-31 06:37 | 2101 | 10235 | 1 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418817 | 2026-08-31 06:37 | 4401 | 9041 | 0 | 0 | G | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 418818 | 2026-08-31 06:37 | 2101 | 9021 | 0 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418819 | 2026-08-31 06:37 | 5601 | 9056 | 0 | 0 | G | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |
| 418820 | 2026-08-31 06:37 | 5831 | 17609 | 1 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418821 | 2026-08-31 06:37 | 5901 | 9084 | 0 | 0 | G | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 418822 | 2026-08-31 06:37 | 2101 | 10215 | 2 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418823 | 2026-08-31 06:37 | 3301 | 9031 | 0 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418824 | 2026-08-31 06:37 | 5811 | 9071 | 0 | 0 | G | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 418825 | 2026-08-31 06:38 | 5821 | 9073 | 0 | 0 | G | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 418826 | 2026-08-31 06:38 | 5701 | 9061 | 0 | 0 | G | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 |
| 418827 | 2026-08-31 06:38 | 2101 | 10229 | 1 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418828 | 2026-08-31 06:38 | 5801 | 9067 | 0 | 0 | G | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 418829 | 2026-08-31 06:38 | 5901 | 18406 | 3 | 0 | G | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 418830 | 2026-08-31 06:38 | 2102 | 10403 | 5 | 0 | G | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 418831 | 2026-08-31 06:38 | 5801 | 9067 | 0 | 0 | G | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 418832 | 2026-08-31 06:38 | 4401 | 9041 | 0 | 0 | G | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 418833 | 2026-08-31 06:38 | 2101 | 9021 | 0 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418834 | 2026-08-31 06:38 | 3301 | 9031 | 0 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418835 | 2026-08-31 06:39 | 5841 | 18105 | 1 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418836 | 2026-08-31 06:39 | 3301 | 12103 | 1 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418837 | 2026-08-31 06:39 | 2101 | 9021 | 0 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418838 | 2026-08-31 06:39 | 2102 | 9022 | 0 | 0 | G | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 418839 | 2026-08-31 06:39 | 5501 | 9051 | 0 | 0 | G | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 418840 | 2026-08-31 06:39 | 2101 | 9021 | 0 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418841 | 2026-08-31 06:39 | 5811 | 17106 | 1 | 0 | G | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 418842 | 2026-08-31 06:40 | 5801 | 16702 | 4 | 0 | G | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 418843 | 2026-08-31 06:40 | 5831 | 9076 | 0 | 0 | G | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 418844 | 2026-08-31 06:40 | 2101 | 10227 | 1 | 0 | G | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 418845 | 2026-08-31 06:40 | 5701 | 16104 | 2 | 0 | G | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 |
| 418846 | 2026-08-31 06:40 | 5501 | 15107 | 5 | 0.2 | G | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 418847 | 2026-08-31 06:40 | 5821 | 17306 | 1 | 0 | G | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 418848 | 2026-08-31 06:40 | 5801 | 16702 | 4 | 0 | G | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 418849 | 2026-08-31 06:40 | 5901 | 18401 | 3 | 0 | G | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |

… (4,919 more rows and more columns in the original file)

**Sheet: Method**

| How the numbers were made, and what was assumed |   |
|---|---|
| Period | Aug 31 to Sep 14, 2026. Ten business days; Labor Day Sep 7 and weekends left out. All logs moved from UTC to local (UTC-5). The school log was already local. |
| Busy hour | Schedule B: the same 60 minutes each business day with the most traffic. Scanned minute by minute. It is 6:34 to 7:34 AM, and stays within five minutes of that with the schools added. |
| Service level | Schedule B: at least 95% of requests on each customer talkgroup granted within 2.0 s at every paid site. Denied calls count as missed. |
| Slots | Each carrier has two slots. One slot per site is control and carries no voice, so Hensley has 5 traffic slots and Sheridan 3. A slot is held for the length of the call plus the 4 s hang time. |
| Queue model | First come, first served. A call starts only when every site in it has a free slot. Replaying all 53,730 logged calls through this model gives the same wait on every call: 686 queued and 72 denied, same as the log. |
| After the fix | Same calls with the new site list. Calls from the copied radio at Conway removed. Calls that were denied are given the average length for that talkgroup, and the retries are kept, so the load is a little on the high side. |
| Schools | Their transmissions were joined into calls wherever the gap was 4 s or less. Extra calls were added channel by channel to reach 60 vehicles. 40 runs, each a different mix of school days and timing, laid over our ten real days. |
| School radios at two sites | 6104 is charged to both Hensley and Sheridan for every call. That is the heaviest case. |
| Radio coverage | Site book radius and straight-line distance. No drive test. Voice quality is judged from receiver noise and talk pattern, not recordings. |
| License | Read from the reference copy printed Sep 2, 2026. It is not the official authorization. One-year construction and one-year discontinuance limits are 47 CFR 90.155 and 90.157. |
| Not in the folder | Repeater and radio serial numbers for 220 units, how the school dispatcher positions will be wired to the core, who supplies and programs the 60 radios, and prices. |
| Colors | Blue figures are inputs or model results. Black figures are formulas. Cases A and C can be traced to single calls on Busy hour log. |

## GMMR\_memo\_2026-09-17.docx

[Open the file](output/GMMR_memo_2026-09-17.docx) · Word document, 40 KB

**Memo**

**To:** David Maldonado **Copy:** Gregory Tesfaye, Scott Hollis, Dana Wong **Date:** September 17, 2026

**Subject:** Morning busies, the spare repeater, Hurricane Creek schools, radio IDs

##### Answers

- **Spare: not Shinall.** It would not fix one busy. Put it in at Hensley in place of carrier 3, which has been deaf since the September 3 lightning.

- **Busies: a controller setting, no hardware.** Limit each talkgroup to the sites its customer pays for. Gregory can key it in tonight if you say go.

- **Schools: yes,** all 60 vehicles on October 5 with what we own. Sign Friday afternoon, after the four items below are done.

- **IDs: one is a copy,** 14407, Twin Creeks Van 7. Do not kill it until Van 7 has a new ID. The ID that is not on our list, 18852, is our own loaner.

##### What is wrong

**The busies are at Sheridan, not Shinall.** TrunkView counts a busy where the call started. But a call waits until every site in it has a free slot, and every talkgroup is open on all five sites. Five radios sitting near Sheridan pull five customers' calls in there: Rocky Branch Mixer 31, parked on its charger since July, and four take-home trucks (Fourche Bayou, Big Bend, Baseline, Arch Street). Every call on Rocky Branch's dispatch talkgroup asked for a Sheridan slot. Sheridan has three. It was full for 675 of the 686 queued calls. Shinall was never full.

**The garbage audio is Hensley carrier 3.** Its receiver noise jumped about 21 dB between the 5 and 6 PM readings on September 3 and stayed there. Drivers hear dispatch; dispatch can't hear them. Since then 828 calls, 38% of those started at Hensley, landed on it. No noise alarm was set, so nothing warned us.

| **Busy hour, 6:34 to 7:34 AM**                     | **Worst customer talkgroup (target 95%)** | **Customer talkgroups under 95%** | **Calls denied in ten business days** |
|----------------------------------------------------|-------------------------------------------|-----------------------------------|---------------------------------------|
| Now                                                | 65.5%                                     | 9 of 14                           | 72                                    |
| Spare at Shinall                                   | 65.5%                                     | 9 of 14                           | 72                                    |
| **Sites limited, spare at Hensley**                | **100%**                                  | **0 of 14**                       | **0**                                 |
| Schools added, nothing fixed                       | 42.2%                                     | 13 of 18                          | 708                                   |
| **Schools added, sites limited, spare at Hensley** | **99.4%**                                 | **0 of 18**                       | **1**                                 |

**Not Sheridan's empty third channel either.** A repeater there would clear today's busies, but Hensley would stay deaf. And our license copy shows no construction notice for 464.3375. The one-year deadline passed June 11, so treat it as not ours to use.

##### Schools: what has to be true

Before you sign on Friday:

1.  The site change is in, and Friday's 6:30 to 7:30 AM shows the waiting gone: one denied call at most, against four or five a day now.

2.  Hensley carrier 3 reads normal noise, about −120 dBm. Without that repeater the worst talkgroup drops to 84%.

3.  A truck at the bus yard, locked to Hensley, talks clearly both ways. The two North groups have to run on Hensley alone. With all four groups on both sites we miss, at 92%. The yard is 12 miles from Hensley, inside its 20-mile radius, but nobody has tested it. **If it fails, don't sign yet.**

4.  The sites are written into the letter, which names none: North A and North B, Hensley. South, Sheridan. Special routes and shop, both.

Before October 5: North radios programmed for Hensley only, 60 radios installed, and four dispatcher positions wired from the yard to our core. I found nothing in the folder on that link or on who supplies the radios. Ask Larry to keep his old repeaters on until his lease ends October 9, as a fallback.

##### Radio IDs

Gregory is right that IDs show up at two sites inside a minute: 23 of them. Twenty-two are trucks on the edge between neighboring sites with a weak signal on one side or both. Leave them alone. **14407 is different.** It shows strong signal at Conway and, as little as 25 seconds later, at Hensley or Sheridan, more than 40 miles away. The copy has been near the Conway site every evening from September 2 to the end of the log, clicking the mic. Our system sends Van 7's calls to wherever the ID was last seen, so Van 7 misses pickups. The copy can also hear Twin Creeks' dispatch, and Ama should be told. The log does not show who has it.

##### Who does what, and when

| **When**    | **Who**        | **What**                                                                                                                                                                                                                                                                                       |
|-------------|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Thu, today  | Dana           | Set up a stock loaner as **14413**, put it in Van 7, have Ama confirm it works. **Then kill 14407**, after 7:45 PM when the copy is on the air. Nothing else gets killed. Add 18852 to the list.                                                                                               |
| Thu, today  | Dana           | Tell Fourche Bayou, Big Bend, Baseline and Arch Street that their take-home foreman near Sheridan will have no dispatch until he drives into range of a site they pay for.                                                                                                                     |
| Thu night   | Gregory        | Save the config. Key in the sites from the workbook tab. Then switch Hensley carrier 3 off until Scott is done. Hensley can carry the load without it.                                                                                                                                         |
| Fri 7 AM    | Scott          | **Drive to Hensley, not Shinall.** Put a 50 ohm load on carrier 3's receiver input first. If noise stays near −99, swap in the spare. If it drops to about −120, the trouble is ahead of the repeater (cable, filter or interference): fix that and keep the spare. Then do the bus yard test. |
| Fri 7:45 AM | Gregory        | Report the busy hour to you. After Scott's swap, turn carrier 3 on and set a noise alarm at −110 dBm.                                                                                                                                                                                          |
| Fri         | David          | Call Hector: the busies were ours and the fix is in. Sign Larry's letter once all four items are done.                                                                                                                                                                                         |
| By Sep 25   | Gregory, Scott | Build the four school talkgroups. Repair the deaf repeater; until then we have no spare. Find out if our radios support the serial number check, which would stop the next copy.                                                                                                               |
| Fri Oct 2   | Gregory        | Ten-business-day service report, September 21 to October 2. It should show every customer at 95% or better before the buses start.                                                                                                                                                             |

##### Your call, and what I assumed

Big Bend has two trucks on a job at Lonoke, which they don't pay for. I left Lonoke open for them through December. Tell Gregory if you want it billed or shut.

Shinall's fifth channel has been off the air since June 9. We lose the license on it if it stays off a full year, so put a repeater there before June 9, 2027 if you want to keep it.

The model repeats the wait on all 53,730 logged calls exactly. I assumed the 16 school vehicles now on cell phones will talk as much as the rest; at twice the school traffic we still pass, at 97.9%. Coverage is from the site book, not a drive test.
