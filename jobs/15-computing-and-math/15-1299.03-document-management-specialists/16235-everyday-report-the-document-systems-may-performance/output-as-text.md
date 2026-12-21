# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Vault\_Performance\_May\_2026\_Workbook.xlsx

[Open the file](output/Vault_Performance_May_2026_Workbook.xlsx) · Excel workbook, 2.7 MB

**Sheet: Read me**

| Vault performance, May 2026: the numbers behind the report |   |
|---|---|
| What this is | Every figure in the May 2026 report is worked out here from the raw exports, with live formulas. Start at Summary, then follow the column "Where it is worked out". |
| All times | Eastern. Business Hours are 7:00 a.m. to 6:00 p.m., Monday to Friday, except Authority holidays. May 25 was a holiday. |
| Sheet | What it answers |
| Summary | Did each service level meet its target in May? |
| Trend | How does May compare with January to April? |
| Availability | Which failed checks counted as downtime and which did not? |
| Search timing | When were searches slow, and at which sites? |
| Shaft 3 | How much of the wait at Shaft 3 was on the Vault servers, and how much on the line to the trailer? |
| Late items | Which packages and tickets were late, and why? |
| Credit | What credit is due, and what is likely for June? (Authority and LHG only) |
| Storage | When does storage run out, when to order, what will it cost? (Authority budget) |
| Inputs | Limits, targets and holidays from Exhibit D. |
| Data sheets | The May exports, one row per check, request, package or ticket, with the calculated columns on the right. |
| Follow one Shaft 3 search | 1. In Data activity, filter Site to Shaft 3 Site and Action to SEARCH. 2. Server time is how long the Vault took. Network time is how long the answer took to reach the trailer. 3. Compare 11:00 to 1:30 with the rest of the day: server time rises. 4. Change Action to OPEN and compare May 11 with May … |
| How each level was measured |   |
| SL-1 Availability | Minutes in May, less planned maintenance with at least 5 days of notice. Each failed check outside those periods is 5 minutes of downtime. A single failed check with good checks on both sides is not counted. |
| SL-2 Search | Server time, Named Users, Business Hours. Met if 3.0 seconds or less. Time-outs count as missed. |
| SL-3 File open | Server time, Named Users, Business Hours, files up to 50 MB. Met if 5.0 seconds or less. Time-outs count as missed. |
| SL-4 Package release | Business minutes from receipt to release. Received outside Business Hours: the clock starts at the next opening. Returned packages are not measured; the resubmittal is. |
| SL-5 Help desk | Business minutes from ticket opened to first response, all priorities. |
| Judgment calls |   |
| Maintenance window, May 23 | The work ended 22 minutes early. The full planned 180 minutes is excluded, which matches how January to April were reported. Counting only the time used would not change the rounded result. |
| Packages waiting on a sender | PKG-03110 and PKG-03242 waited on missing pages or captions but were not returned, so they are measured and count as late. |
| Left out of the Data sheets | User IDs, names, document numbers, ticket subjects and notes. The results do not need them. Export line numbers are kept so any row can be traced. |

**Sheet: Summary**

| May 2026 results |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each figure is calculated from the Data sheets. Change a data row and it changes here. |   |   |   |   |   |   |   |   |
| Level | Measure | Target | Met | Measured | May result | Met target? | Late or missed | Where it is worked out |
| SL-1 | Availability, all hours | 0.995 | 44065 | 44220 | 0.9965 | Yes | 155 | Availability |
| SL-2 | Search: first page of results within 3.0 seconds | 0.9 | 5280 | 6357 | 0.831 | MISSED | 1077 | Data activity, columns L to N |
| SL-3 | File open: ready to send within 5.0 seconds, files up to 50 MB | 0.95 | 5416 | 5574 | 0.972 | Yes | 158 | Data activity, columns L to N |
| SL-4 | Package release within 4 Business Hours | 0.95 | 366 | 380 | 0.963 | Yes | 14 | Data packages, columns F to H |
| SL-5 | Help desk first response within 2 Business Hours | 0.9 | 55 | 59 | 0.932 | Yes | 4 | Data help desk, columns G and H |
| SL-1 is in minutes. SL-2 and SL-3 are requests, SL-4 packages, SL-5 tickets. Results are rounded as Exhibit D 3.5 says, then compared with the target. |   |   |   |   |   |   |   |   |
| What was left out of the count, and why |   |   |   |   |   |   |   |   |
| Level | Left out |   | Count |   |   |   |   |   |
| SL-2 | Searches by our test account, any hour |   | 367 |   |   |   |   |   |
| SL-2 | Searches by Named Users outside Business Hours |   | 295 |   |   |   |   |   |
| SL-3 | File opens outside Business Hours |   | 282 |   |   |   |   |   |
| SL-3 | Files over 50 MB, in Business Hours |   | 310 |   |   |   |   |   |
| SL-4 | Packages returned to the sender for correction |   | 19 |   |   |   |   |   |

**Sheet: Trend**

| Results since January |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| January to April: as issued, from vault\_trend\_and\_storage.xlsx. May: from the Summary sheet. |   |   |   |   |   |   |   |   |
| Level | Measure | Target | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Change, Apr to May (points) |
| SL-1 | Availability, all hours | 0.995 | 0.9991 | 0.9987 | 0.9972 | 0.9989 | 0.9965 | -0.24 |
| SL-2 | Search: first page of results within 3.0 seconds | 0.9 | 0.949 | 0.946 | 0.942 | 0.94 | 0.831 | -10.9 |
| SL-3 | File open: ready to send within 5.0 seconds, files up to 50 MB | 0.95 | 0.979 | 0.976 | 0.974 | 0.972 | 0.972 | 0 |
| SL-4 | Package release within 4 Business Hours | 0.95 | 0.976 | 0.981 | 0.97 | 0.973 | 0.963 | -1 |
| SL-5 | Help desk first response within 2 Business Hours | 0.9 | 0.957 | 0.942 | 0.961 | 0.939 | 0.932 | -0.7 |
| Level | Met or measured |   | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 |   |
| SL-1 | Met |   | 44180 | 39850 | 44095 | 42735 | 44065 |   |
| SL-1 | Measured |   | 44220 | 39900 | 44220 | 42780 | 44220 |   |
| SL-2 | Met |   | 5603 | 5561 | 6120 | 6034 | 5280 |   |
| SL-2 | Measured |   | 5904 | 5879 | 6497 | 6419 | 6357 |   |
| SL-3 | Met |   | 5188 | 5102 | 5689 | 5643 | 5416 |   |
| SL-3 | Measured |   | 5299 | 5227 | 5841 | 5806 | 5574 |   |
| SL-4 | Met |   | 322 | 309 | 356 | 362 | 366 |   |
| SL-4 | Measured |   | 330 | 315 | 367 | 372 | 380 |   |
| SL-5 | Met |   | 44 | 49 | 49 | 46 | 55 |   |
| SL-5 | Measured |   | 46 | 52 | 51 | 49 | 59 |   |

**Sheet: Availability**

| SL-1 Availability |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Exhibit D-3, 3.1. The outside monitor is the record. |   |   |   |   |   |   |   |   |   |   |
| Work in May that could affect availability (from change\_incident\_log\_2026.xlsx) |   |   |   |   |   |   |   |   |   |   |
| Ref | What | Notice sent | Planned start | Planned end | Actual start | Actual end | Days of notice | Planned time excluded? | Planned minutes excluded | Comment |
| CHG-0604 | Monthly patches; index server upgrade | 2026-05-01 | 2026-05-09 20:00 | 2026-05-10 | 2026-05-09 20:00 | 2026-05-10 00:33 | 8 | Yes | 240 | Ran 33 minutes past its planned end. The overrun counts as downtime. |
| CHG-0606 | Second index run added, weekdays 11:00 | 2026-05-01 | 2026-05-09 20:00 | 2026-05-10 | 2026-05-09 22:15 | 2026-05-09 22:40 | 8 | Yes | 0 | Same planned window as CHG-0604, so it is taken out once only. |
| CHG-0609 | Database temporary disk enlarged | 2026-05-15 | 2026-05-15 18:30 | 2026-05-15 19:30 | 2026-05-15 18:30 | 2026-05-15 18:55 | 0 | No | 0 | Done live. No failed checks. |
| CHG-0611 | Security patch, web servers | 2026-05-20 | 2026-05-20 18:30 | 2026-05-20 19:30 | 2026-05-20 18:30 | 2026-05-20 19:14 | 0 | No | 0 | Same-day notice, so all of it counts as downtime. |
| CHG-0612 | Database maintenance | 2026-05-15 | 2026-05-23 20:00 | 2026-05-23 23:00 | 2026-05-23 20:00 | 2026-05-23 22:38 | 8 | Yes | 180 | Finished early. The full planned period is still excluded, as in earlier months. |
| INC-0219 | Vault unavailable, temporary disk full |   |   |   | 2026-05-14 14:08 | 2026-05-14 15:24 |   | No | 0 | Unplanned outage. |
| Calculation |   |   |   |   |   |   |   |   |   |   |
| Minutes in May | 44640 |   |   |   |   |   |   |   |   |   |
| Less planned maintenance with enough notice | 420 |   |   |   |   |   |   |   |   |   |
| Scheduled Minutes | 44220 |   |   |   |   |   |   |   |   |   |
| Failed checks in May | 115 |   |   |   |   |   |   |   |   |   |
| inside planned maintenance (not counted) | 80 |   |   |   |   |   |   |   |   |   |
| single failed checks (not counted) | 4 |   |   |   |   |   |   |   |   |   |
| counted | 31 |   |   |   |   |   |   |   |   |   |
| Downtime minutes | 155 |   |   |   |   |   |   |   |   |   |
| Minutes available | 44065 |   |   |   |   |   |   |   |   |   |
| Availability | 0.9965 |   |   |   |   |   |   |   |   |   |
| Target | 0.995 |   |   |   |   |   |   |   |   |   |
| Downtime the target allows (minutes) | 221 |   |   |   |   |   |   |   |   |   |
| Where the downtime came from |   |   |   |   |   |   |   |   |   |   |
| Event | Minutes | From | To |   |   |   |   |   |   |   |
| Maintenance ran past its planned end (CHG-0604) | 35 | 2026-05-10 | 2026-05-10 01:00 |   |   |   |   |   |   |   |
| Outage (INC-0219) | 75 | 2026-05-14 14:00 | 2026-05-14 16:00 |   |   |   |   |   |   |   |
| Security patch on same-day notice (CHG-0611) | 45 | 2026-05-20 18:00 | 2026-05-20 20:00 |   |   |   |   |   |   |   |
| Total | 155 |   |   |   |   |   |   |   |   |   |

**Sheet: Search timing**

| SL-2 Search: when the slow searches happened |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Named Users, Business Hours, server time only. The second index run (CHG-0606) started on weekdays at 11:00 from Monday, May 11 and takes about 2.5 hours. |   |   |   |   |   |   |   |   |   |
| Before: last day | 2026-05-08 | After: first day | 2026-05-11 |   |   |   |   |   |   |
| Index run from (min) | 660 | to (min) | 810 | 660 = 11:00 a.m., 810 = 1:30 p.m. |   |   |   |   |   |
| By half hour |   |   |   |   |   |   |   |   |   |
| Half hour from | Minutes after midnight | Before: searches | Before: within 3 s | Before: % | Before: median (ms) | After: searches | After: within 3 s | After: % | After: median (ms) |
| 07:00 | 420 | 57 | 57 | 1 | 1097 | 124 | 120 | 0.9677 | 1304 |
| 07:30 | 450 | 51 | 49 | 0.9608 | 1273 | 144 | 136 | 0.9444 | 1378 |
| 08:00 | 480 | 80 | 74 | 0.925 | 1242.5 | 176 | 166 | 0.9432 | 1233 |
| 08:30 | 510 | 91 | 86 | 0.9451 | 1346 | 206 | 191 | 0.9272 | 1403 |
| 09:00 | 540 | 114 | 105 | 0.9211 | 1293 | 228 | 213 | 0.9342 | 1257.5 |
| 09:30 | 570 | 113 | 102 | 0.9027 | 1264 | 226 | 219 | 0.969 | 1302 |
| 10:00 | 600 | 106 | 101 | 0.9528 | 1184 | 257 | 245 | 0.9533 | 1329 |
| 10:30 | 630 | 107 | 103 | 0.9626 | 1286 | 279 | 262 | 0.9391 | 1341 |
| 11:00 | 660 | 112 | 106 | 0.9464 | 1247 | 233 | 75 | 0.3219 | 3812 |
| 11:30 | 690 | 96 | 92 | 0.9583 | 1224 | 249 | 69 | 0.2771 | 3952 |
| 12:00 | 720 | 81 | 78 | 0.963 | 1393 | 194 | 77 | 0.3969 | 3438 |
| 12:30 | 750 | 65 | 57 | 0.8769 | 1575 | 163 | 46 | 0.2822 | 3677 |
| 13:00 | 780 | 104 | 102 | 0.9808 | 1226 | 252 | 87 | 0.3452 | 3509 |
| 13:30 | 810 | 86 | 77 | 0.8953 | 1281 | 194 | 155 | 0.799 | 1558 |
| 14:00 | 840 | 125 | 120 | 0.96 | 1183 | 236 | 218 | 0.9237 | 1324 |
| 14:30 | 870 | 122 | 116 | 0.9508 | 1251.5 | 252 | 233 | 0.9246 | 1246 |
| 15:00 | 900 | 100 | 93 | 0.93 | 1197 | 212 | 197 | 0.9292 | 1347 |
| 15:30 | 930 | 122 | 118 | 0.9672 | 1264 | 235 | 222 | 0.9447 | 1282 |
| 16:00 | 960 | 67 | 65 | 0.9701 | 1209 | 202 | 190 | 0.9406 | 1373 |
| 16:30 | 990 | 76 | 73 | 0.9605 | 1306 | 172 | 160 | 0.9302 | 1316.5 |
| 17:00 | 1020 | 26 | 22 | 0.8462 | 1630.5 | 100 | 90 | 0.9 | 1100 |
| 17:30 | 1050 | 38 | 35 | 0.9211 | 1319 | 84 | 78 | 0.9286 | 1182 |
| Shaded rows are the index run. It tails off by about 1:40 p.m., which is why 1:30 is also a little low. |   |   |   |   |   |   |   |   |   |
| By day |   |   |   |   |   |   |   |   |   |
| Day | Searches | Within 3 s | % | Searches 11:00 to 1:30 | Within 3 s, 11:00 to 1:30 | % 11:00 to 1:30 | % rest of day |   |   |
| 2026-05-01 | 293 | 278 | 0.9488 | 72 | 70 | 0.9722 | 0.9412 |   |   |
| 2026-05-04 | 340 | 321 | 0.9441 | 75 | 71 | 0.9467 | 0.9434 |   |   |
| 2026-05-05 | 356 | 336 | 0.9438 | 82 | 76 | 0.9268 | 0.9489 |   |   |
| 2026-05-06 | 328 | 306 | 0.9329 | 85 | 80 | 0.9412 | 0.93 |   |   |
| 2026-05-07 | 337 | 320 | 0.9496 | 78 | 75 | 0.9615 | 0.9459 |   |   |
| 2026-05-08 | 285 | 270 | 0.9474 | 66 | 63 | 0.9545 | 0.9452 |   |   |
| 2026-05-11 | 328 | 252 | 0.7683 | 84 | 29 | 0.3452 | 0.9139 |   |   |
| 2026-05-12 | 351 | 264 | 0.7521 | 96 | 24 | 0.25 | 0.9412 |   |   |
| 2026-05-13 | 335 | 249 | 0.7433 | 87 | 23 | 0.2644 | 0.9113 |   |   |
| 2026-05-14 | 285 | 205 | 0.7193 | 71 | 21 | 0.2958 | 0.8598 |   |   |
| 2026-05-15 | 283 | 216 | 0.7633 | 66 | 14 | 0.2121 | 0.9309 |   |   |
| 2026-05-18 | 350 | 279 | 0.7971 | 79 | 33 | 0.4177 | 0.9077 |   |   |
| 2026-05-19 | 294 | 235 | 0.7993 | 75 | 29 | 0.3867 | 0.9406 |   |   |
| 2026-05-20 | 337 | 269 | 0.7982 | 79 | 28 | 0.3544 | 0.9341 |   |   |
| 2026-05-21 | 344 | 265 | 0.7703 | 88 | 26 | 0.2955 | 0.9336 |   |   |
| 2026-05-22 | 231 | 203 | 0.8788 | 50 | 27 | 0.54 | 0.9724 |   |   |
| 2026-05-26 | 307 | 246 | 0.8013 | 73 | 22 | 0.3014 | 0.9573 |   |   |
| 2026-05-27 | 322 | 261 | 0.8106 | 85 | 30 | 0.3529 | 0.9747 |   |   |
| 2026-05-28 | 349 | 269 | 0.7708 | 89 | 25 | 0.2809 | 0.9385 |   |   |
| 2026-05-29 | 302 | 236 | 0.7815 | 69 | 23 | 0.3333 | 0.9142 |   |   |
| What the index run did to the May result |   |   |   |   |   |   |   |   |   |
| Group | Searches | Within 3 s | % | Missed |   |   |   |   |   |
| May 1 to 8, all day | 1939 | 1831 | 0.9443 | 108 |   |   |   |   |   |
| May 11 to 29, all day | 4418 | 3449 | 0.7807 | 969 |   |   |   |   |   |
| May 11 to 29, 11:00 to 1:30 | 1091 | 354 | 0.3245 | 737 |   |   |   |   |   |
| May, all other times | 5266 | 4926 | 0.9354 | 340 |   |   |   |   |   |
| May, total | 6357 | 5280 | 0.8306 | 1077 |   |   |   |   |   |
| Every site slowed at the same hours: median server time for a search, 11:00 to 1:30 (ms) |   |   |   |   |   |   |   |   |   |
| Site | May 1 to 8 | May 11 to 29 | Searches, May 11 to 29 | % within 3 s, May 11 to 29 |   |   |   |   |   |

… (8 more rows in the original file)

(1 chart on this sheet)

**Sheet: Shaft 3**

| Shaft 3: server time and network time |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Named Users, Business Hours. Server time = request reaching the Vault servers until the answer is ready. Network time = total time less server time: the trip to the user's browser. |   |   |   |   |   |   |   |   |   |   |
| Before: last day | 2026-05-08 | After: first day | 2026-05-12 | Monday, May 11 is left out of this comparison: the index run had started, the cable was not yet damaged. |   |   |   |   |   |   |
| What a Shaft 3 user waited (medians, seconds) |   |   |   |   |   |   |   |   |   |   |
|   | Server, before | Server, after | Server, added | Network, before | Network, after | Network, added | Total, before | Total, after | Requests, before | Requests, after |
| Search, 11:00 a.m. to 1:30 p.m. | 1.4265 | 4.012 | 2.5855 | 0.2025 | 1.069 | 0.8665 | 1.639 | 5.205 | 66 | 141 |
| Search, rest of the day | 1.249 | 1.312 | 0.063 | 0.2155 | 1.072 | 0.8565 | 1.458 | 2.464 | 216 | 469 |
| Open a drawing (up to 50 MB) | 1.6155 | 1.701 | 0.0855 | 1.8715 | 17.327 | 15.4555 | 3.541 | 19.673 | 86 | 185 |
| For comparison, Shaft 1 (same contractor, different site): |   |   |   |   |   |   |   |   |   |   |
| Shaft 1: search, 11:00 a.m. to 1:30 p.m. | 1.482 | 3.8495 | 2.3675 | 0.206 | 0.2125 | 0.0065 | 1.7 | 4.1235 | 56 | 98 |
| Shaft 1: search, rest of the day | 1.303 | 1.287 | -0.016 | 0.22 | 0.214 | -0.006 | 1.532 | 1.494 | 171 | 383 |
| Shaft 1: open a drawing (up to 50 MB) | 1.682 | 1.405 | -0.277 | 2.1775 | 1.711 | -0.4665 | 4.2605 | 3.59 | 84 | 132 |
| Each figure is its own median, so server plus network is close to the total but not exact. |   |   |   |   |   |   |   |   |   |   |
| Download speed by day (median Mb/s, file opens up to 50 MB). Speed = size in MB x 8 / network seconds. |   |   |   |   |   |   |   |   |   |   |
| Day | Shaft 3 | Shaft 1 | Outfall Site | Shaft 3 files opened |   |   |   |   |   |   |
| 2026-05-01 | 32.5787 | 31.9864 | 30.0814 | 42 |   |   |   |   |   |   |
| 2026-05-04 | 34.8463 | 29.9805 | 25.415 | 41 |   |   |   |   |   |   |
| 2026-05-05 | 33.6047 | 31.7415 | 27.2822 | 39 |   |   |   |   |   |   |
| 2026-05-06 | 32.1655 | 31.2064 | 27.7628 | 45 |   |   |   |   |   |   |
| 2026-05-07 | 34.6581 | 29.7604 | 33.005 | 50 |   |   |   |   |   |   |
| 2026-05-08 | 33.8709 | 31.3589 | 27.1859 | 40 |   |   |   |   |   |   |
| 2026-05-11 | 33.9894 | 33.3214 | 25.4916 | 42 |   |   |   |   |   |   |
| 2026-05-12 | 3.4563 | 30.3941 | 26.9436 | 41 |   |   |   |   |   |   |
| 2026-05-13 | 3.3086 | 27.9827 | 24.0892 | 39 |   |   |   |   |   |   |
| 2026-05-14 | 3.1179 | 31.3806 | 30.4517 | 46 |   |   |   |   |   |   |
| 2026-05-15 | 3.1657 | 30.2003 | 25.1547 | 36 |   |   |   |   |   |   |
| 2026-05-18 | 3.2172 | 32.5981 | 25.8268 | 40 |   |   |   |   |   |   |
| 2026-05-19 | 3.4334 | 27.6436 | 27.0277 | 41 |   |   |   |   |   |   |
| 2026-05-20 | 3.3705 | 31.1562 | 26.987 | 35 |   |   |   |   |   |   |
| 2026-05-21 | 3.7644 | 29.5171 | 26.2091 | 47 |   |   |   |   |   |   |
| 2026-05-22 | 2.994 | 30.9825 | 29.4375 | 41 |   |   |   |   |   |   |
| 2026-05-26 | 3.2961 | 30.2391 | 28.8701 | 49 |   |   |   |   |   |   |
| 2026-05-27 | 3.4024 | 35.1172 | 25.502 | 37 |   |   |   |   |   |   |
| 2026-05-28 | 3.2118 | 28.2672 | 26.172 | 31 |   |   |   |   |   |   |
| 2026-05-29 | 3.0706 | 35.027 | 27.4933 | 57 |   |   |   |   |   |   |
| Median, May 1 to 8 | 33.8591 | 31.0945 | 28.046 |   |   |   |   |   |   |   |
| Median, May 12 to 29 | 3.2601 | 30.5587 | 26.7455 |   |   |   |   |   |   |   |
| Seconds to download a 40 MB drawing: before / after | 9.4509 | 98.1569 |   |   |   |   |   |   |   |   |
| The morning the line changed: Shaft 3 file opens, May 12 |   |   |   |   |   |   |   |   |   |   |
| Time | Size (MB) | Server (s) | Network (s) | Speed (Mb/s) | Line in Data activity |   |   |   |   |   |
| 2026-05-12 07:42 | 9.46 | 1.093 | 1.924 | 39.3347 | 4730 |   |   |   |   |   |
| 2026-05-12 08:51 | 3.5 | 1.905 | 0.715 | 39.1608 | 4782 |   |   |   |   |   |
| 2026-05-12 09:29 | 23.01 | 2.635 | 3.51 | 52.4444 | 4823 |   |   |   |   |   |
| 2026-05-12 09:32 | 0.65 | 1.634 | 0.243 | 21.3992 | 4828 |   |   |   |   |   |
| 2026-05-12 09:34 | 32.77 | 1.494 | 6.557 | 39.9817 | 4831 |   |   |   |   |   |
| 2026-05-12 09:39 | 3.69 | 1.388 | 0.974 | 30.308 | 4838 |   |   |   |   |   |
| 2026-05-12 10:12 | 0.79 | 1.326 | 1.96 | 3.2245 | 4889 |   |   |   |   |   |
| 2026-05-12 10:12 | 3.24 | 1.655 | 6.223 | 4.1652 | 4890 |   |   |   |   |   |
| 2026-05-12 10:27 | 1.44 | 0.946 | 2.433 | 4.7349 | 4904 |   |   |   |   |   |
| 2026-05-12 10:56 | 5.91 | 1.938 | 12.488 | 3.786 | 4939 |   |   |   |   |   |
| 2026-05-12 10:57 | 1.78 | 1.728 | 6.295 | 2.2621 | 4940 |   |   |   |   |   |
| 2026-05-12 10:57 | 1.11 | 0.761 | 2.873 | 3.0908 | 4941 |   |   |   |   |   |
| Searches by half hour, May 11 to 29: median time on LHG servers (seconds) |   |   |   |   |   |   |   |   |   |   |
| Half hour from | Shaft 3 | All other sites | Minutes after midnight | Shaft 3 searches |   |   |   |   |   |   |
| 07:00 | 1.1255 | 1.321 | 420 | 16 |   |   |   |   |   |   |
| 07:30 | 1.3705 | 1.378 | 450 | 16 |   |   |   |   |   |   |
| 08:00 | 1.243 | 1.223 | 480 | 33 |   |   |   |   |   |   |
| 08:30 | 1.4545 | 1.392 | 510 | 36 |   |   |   |   |   |   |
| 09:00 | 1.231 | 1.271 | 540 | 37 |   |   |   |   |   |   |
| 09:30 | 1.285 | 1.302 | 570 | 33 |   |   |   |   |   |   |

… (16 more rows in the original file)

(1 chart on this sheet)

**Sheet: Late items**

| Packages and tickets that missed their time |   |   |   |   |
|---|---|---|---|---|
| Late = more than 240 business minutes for a package, 120 for a ticket. Reasons are from the queue and help desk notes. |   |   |   |   |
| Package | Received | Released | Business minutes | Reason |
| PKG-02914 | 2026-05-05 09:05 | 2026-05-05 14:20 | 315 | Scans not searchable, sent through text recognition again |
| PKG-02925 | 2026-05-05 16:00 | 2026-05-06 11:31 | 391 | Large set, sheets indexed by hand |
| PKG-03043 | 2026-05-14 12:50 | 2026-05-15 07:31 | 341 | In the queue when the Vault went down May 14, 2:08 to 3:24 p.m. |
| PKG-03044 | 2026-05-14 13:04 | 2026-05-14 17:49 | 285 | In the queue when the Vault went down May 14, 2:08 to 3:24 p.m. |
| PKG-03045 | 2026-05-14 13:05 | 2026-05-14 17:25 | 260 | In the queue when the Vault went down May 14, 2:08 to 3:24 p.m. |
| PKG-03046 | 2026-05-14 13:22 | 2026-05-15 08:54 | 392 | In the queue when the Vault went down May 14, 2:08 to 3:24 p.m. |
| PKG-03047 | 2026-05-14 13:41 | 2026-05-15 08:02 | 321 | In the queue when the Vault went down May 14, 2:08 to 3:24 p.m. |
| PKG-03048 | 2026-05-14 13:42 | 2026-05-14 17:58 | 256 | In the queue when the Vault went down May 14, 2:08 to 3:24 p.m. |
| PKG-03049 | 2026-05-14 13:58 | 2026-05-15 07:44 | 286 | In the queue when the Vault went down May 14, 2:08 to 3:24 p.m. |
| PKG-03050 | 2026-05-14 14:06 | 2026-05-15 07:27 | 261 | In the queue when the Vault went down May 14, 2:08 to 3:24 p.m. |
| PKG-03110 | 2026-05-19 12:29 | 2026-05-20 09:45 | 496 | Two pages missing, waited on sender |
| PKG-03142 | 2026-05-21 10:35 | 2026-05-21 17:41 | 426 | No reason recorded |
| PKG-03172 | 2026-05-22 16:58 | 2026-05-26 10:33 | 275 | Queue heavy after holiday weekend |
| PKG-03242 | 2026-05-29 13:15 | 2026-06-01 10:09 | 474 | Photo captions missing, waited on sender |
| Ticket | Opened | First response | Business minutes | Reason |
| HD-8463 | 2026-05-14 14:31 | 2026-05-14 16:49 | 138 | Opened during the May 14 outage, answered after restart |
| HD-8466 | 2026-05-14 14:40 | 2026-05-14 16:51 | 131 | Opened during the May 14 outage, answered after restart |
| HD-8489 | 2026-05-19 16:45 | 2026-05-20 08:10 | 145 | No reason recorded |
| HD-8524 | 2026-05-28 15:35 | 2026-05-28 17:40 | 125 | No reason recorded |

**Sheet: Credit**

| Service credit for May, and outlook for June |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Exhibit D-4. Authority and LHG only: nothing else in the workbook depends on this sheet, so it can be deleted before sharing. |   |   |   |   |   |   |   |
| Monthly hosting fee | 38400 | LHG, June 8, 2026. Unchanged since Amendment No. 2 |   |   |   |   |   |
| Credit, first month missed | 0.03 | D-4, 4.1 |   |   |   |   |   |
| Credit, second and later month in a row | 0.05 | D-4, 4.1 |   |   |   |   |   |
| Cap, all levels together | 0.15 | D-4, 4.2 |   |   |   |   |   |
| Level | April result | May result | Target | Missed in April? | Missed in May? | Credit rate | Credit |
| SL-1 | 0.9989 | 0.9965 | 0.995 | No | No | 0 | 0 |
| SL-2 | 0.94 | 0.831 | 0.9 | No | Yes | 0.03 | 1152 |
| SL-3 | 0.972 | 0.972 | 0.95 | No | No | 0 | 0 |
| SL-4 | 0.973 | 0.963 | 0.95 | No | No | 0 | 0 |
| SL-5 | 0.939 | 0.932 | 0.9 | No | No | 0 | 0 |
| Credit due for May |   |   |   |   |   |   | 1152 |
| Hosting fee on the next invoice after the credit |   |   |   |   |   |   | 37248 |
| June search estimate |   |   |   |   |   |   |   |
| This is an estimate. It assumes June days behave like May days and that searches per day are even. |   |   |   |   |   |   |   |
| Business days with the 11:00 run still on (June 1 to 12) | 10 |   |   |   |   |   |   |
| Business days after the move (June 15 to 30) | 11 |   |   |   |   |   |   |
| Searches within 3 s on days with the run (May 11 to 29) | 0.7807 |   |   |   |   |   |   |
| Searches within 3 s on days without it (May 1 to 8) | 0.9443 |   |   |   |   |   |   |
| June estimate | 0.8664 |   |   |   |   |   |   |
| Best possible June, if every search after June 12 meets 3 s | 0.8956 |   |   |   |   |   |   |
| Target | 0.9 |   |   |   |   |   |   |
| Credit if June also misses (second month in a row) | 1920 |   |   |   |   |   |   |

**Sheet: Storage**

| Storage: use, forecast, orders and FY27 cost |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Exhibit D-5. 1 TB = 1,000 GB. Authority budget figures: nothing else in the workbook depends on this sheet, so it can be deleted before sharing. |   |   |   |   |   |   |   |   |
| Month-end use (GB), from vault\_trend\_and\_storage.xlsx |   |   |   |   |   |   |   |   |
| Month end | Drawings and models | Documents and scans | Site photos and video | Other | Total | Growth in month | Growth, photos and video | Photos share of growth |
| 2025-10-31 | 3310 | 2745 | 1860 | 205 | 8120 |   |   |   |
| 2025-11-30 | 3372 | 2793 | 2022 | 208 | 8395 | 275 | 162 | 0.5891 |
| 2025-12-31 | 3415 | 2829 | 2155 | 211 | 8610 | 215 | 133 | 0.6186 |
| 2026-01-31 | 3489 | 2884 | 2372 | 215 | 8960 | 350 | 217 | 0.62 |
| 2026-02-28 | 3566 | 2947 | 2638 | 219 | 9370 | 410 | 266 | 0.6488 |
| 2026-03-31 | 3658 | 3021 | 3002 | 224 | 9905 | 535 | 364 | 0.6804 |
| 2026-04-30 | 3749 | 3098 | 3404 | 229 | 10480 | 575 | 402 | 0.6991 |
| 2026-05-31 | 3846 | 3174 | 3831 | 234 | 11085 | 605 | 427 | 0.7058 |
| Terms and assumptions |   |   |   |   |   |   |   |   |
| Storage included (GB) | 14000 | D-5, 5.1 |   |   |   |   |   |   |
| Block size (GB) | 2000 | D-5, 5.2 |   |   |   |   |   |   |
| Price per block per month | 450 | D-5, 5.2 |   |   |   |   |   |   |
| Written notice when use reaches | 0.85 | D-5, 5.1 |   |   |   |   |   |   |
| Days to put a block in service, at most | 60 | D-5, 5.2 |   |   |   |   |   |   |
| Blocks in each order | 2 | Recommendation |   |   |   |   |   |   |
| First order placed | 2026-07-01 | Recommendation: first day of FY27 |   |   |   |   |   |   |
| Last month of FY27 | 2027-06-30 |   |   |   |   |   |   |   |
| Use at May 31, share of storage in place | 0.7918 |   |   |   |   |   |   |   |
| Forecast use at month end (GB) |   |   |   |   |   |   |   |   |
| Month end | Low: growth stays at the May rate | Middle: growth rises each month by the April-to-May step | High: growth rises each month by the average step since February |   |   |   |   |   |
| Growth step added each month (GB) | 0 | 30 | 65 |   |   |   |   |   |
| 2026-06-30 | 11690 | 11720 | 11755 |   |   |   |   |   |
| 2026-07-31 | 12295 | 12385 | 12490 |   |   |   |   |   |
| 2026-08-31 | 12900 | 13080 | 13290 |   |   |   |   |   |
| 2026-09-30 | 13505 | 13805 | 14155 |   |   |   |   |   |
| 2026-10-31 | 14110 | 14560 | 15085 |   |   |   |   |   |
| 2026-11-30 | 14715 | 15345 | 16080 |   |   |   |   |   |
| 2026-12-31 | 15320 | 16160 | 17140 |   |   |   |   |   |
| 2027-01-31 | 15925 | 17005 | 18265 |   |   |   |   |   |
| 2027-02-28 | 16530 | 17880 | 19455 |   |   |   |   |   |
| 2027-03-31 | 17135 | 18785 | 20710 |   |   |   |   |   |
| 2027-04-30 | 17740 | 19720 | 22030 |   |   |   |   |   |
| 2027-05-31 | 18345 | 20685 | 23415 |   |   |   |   |   |
| 2027-06-30 | 18950 | 21680 | 24865 |   |   |   |   |   |
| 2027-07-31 | 19555 | 22705 | 26380 |   |   |   |   |   |
| 2027-08-31 | 20160 | 23760 | 27960 |   |   |   |   |   |
| When the 14 TB runs out |   |   |   |   |   |   |   |   |
|   | Low | Middle | High |   |   |   |   |   |
| Use reaches 85% (11,900 GB): LHG gives written notice | 2026-07-10 | 2026-07-08 | 2026-07-06 |   |   |   |   |   |
| Full (14,000 GB): new uploads refused | 2026-10-25 | 2026-10-08 | 2026-09-24 |   |   |   |   |   |
| Latest order date (60 days before full) | 2026-08-26 | 2026-08-09 | 2026-07-26 |   |   |   |   |   |
| Ordering rule: two blocks on July 1, then two more each time use reaches 85% of the storage then in place |   |   |   |   |   |   |   |   |
| Order | Storage in place before it (GB) | Low: order date | Middle: order date | High: order date | Low: storage full without it | Middle: storage full without it | High: storage full without it |   |
| Order 1 | 14000 | 2026-07-01 | 2026-07-01 | 2026-07-01 | 2026-10-25 | 2026-10-08 | 2026-09-24 |   |
| Order 2 | 18000 | 2026-12-29 | 2026-11-28 | 2026-11-06 | 2027-05-13 | 2027-03-04 | 2027-01-23 |   |
| Order 3 | 22000 | 2027-06-17 | 2027-03-28 | 2027-02-10 | After Aug 2027 | 2027-07-09 | 2027-04-29 |   |
| Order 4 | 26000 | After Aug 2027 | 2027-07-12 | 2027-05-01 | After Aug 2027 | After Aug 2027 | 2027-07-23 |   |
| FY27 cost (July 2026 to June 2027). Billing starts with the month a block goes into service. |   |   |   |   |   |   |   |   |
| Block-months billed |   | Low | Middle | High |   |   |   |   |
| Order 1, in service 60 days after each order |   | 22 | 22 | 22 |   |   |   |   |
| Order 2, in service 60 days after each order |   | 10 | 12 | 12 |   |   |   |   |
| Order 3, in service 60 days after each order |   | 0 | 4 | 6 |   |   |   |   |
| Order 4, in service 60 days after each order |   | 0 | 0 | 2 |   |   |   |   |
| Cost, in service 60 days after each order |   | 14400 | 17100 | 18900 |   |   |   |   |
| Order 1, in service the same month as each order |   | 24 | 24 | 24 |   |   |   |   |
| Order 2, in service the same month as each order |   | 14 | 16 | 16 |   |   |   |   |

… (6 more rows in the original file)

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs from Exhibit D |   |   |
|---|---|---|
| Yellow cells are typed in. Everything else in this workbook is calculated or copied from an export. |   |   |
| Item | Value | Source |
| Business day opens (hour) | 7 | D-1, 1.1 |
| Business day closes (hour) | 18 | D-1, 1.1 |
| Search limit (ms) | 3000 | D-2, SL-2 |
| File open limit (ms) | 5000 | D-2, SL-3 |
| Largest file measured (MB) | 50 | D-2, SL-3 |
| Package release limit (business minutes) | 240 | D-2, SL-4: 4 Business Hours |
| First response limit (business minutes) | 120 | D-2, SL-5: 2 Business Hours |
| Minutes of downtime per failed check | 5 | D-3, 3.1 |
| Notice needed for planned maintenance (calendar days) | 5 | D-3, 3.1 |
| Month starts | 2026-05-01 | Service Month |
| Next month starts | 2026-06-01 | Service Month |
| Authority holidays 2026 | Date | Source |
| Holiday | 2026-01-01 | D-1, 1.1 |
| Holiday | 2026-01-19 | D-1, 1.1 |
| Holiday | 2026-02-16 | D-1, 1.1 |
| Holiday | 2026-05-25 | D-1, 1.1 |
| Holiday | 2026-06-19 | D-1, 1.1 |
| Holiday | 2026-07-03 | D-1, 1.1 |
| Holiday | 2026-09-07 | D-1, 1.1 |
| Holiday | 2026-11-26 | D-1, 1.1 |
| Holiday | 2026-11-27 | D-1, 1.1 |
| Holiday | 2026-12-25 | D-1, 1.1 |
| Service level | Target | Measure |
| SL-1 | 0.995 | Availability, all hours |
| SL-2 | 0.9 | Search: first page of results within 3.0 seconds |
| SL-3 | 0.95 | File open: ready to send within 5.0 seconds, files up to 50 MB |
| SL-4 | 0.95 | Package release within 4 Business Hours |
| SL-5 | 0.9 | Help desk first response within 2 Business Hours |

**Sheet: Data monitor**

| Outside monitor, every check in May |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: monitor\_checks\_2026-05.csv. Columns A to C are the export. D to G are calculated. |   |   |   |   |   |   |
| Check time | Status | HTTP code | Failed? | Inside planned maintenance? | Single failed check? | Downtime minutes counted |
| 2026-05-01 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:05 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:10 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:15 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:20 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:25 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:30 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:35 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:40 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:45 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:50 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 00:55 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:00 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:05 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:10 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:15 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:20 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:25 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:30 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:35 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:40 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:45 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:50 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 01:55 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:00 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:05 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:10 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:15 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:20 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:25 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:30 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:35 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:40 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:45 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:50 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 02:55 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:00 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:05 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:10 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:15 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:20 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:25 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:30 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:35 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:40 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:45 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:50 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 03:55 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 04:00 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 04:05 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 04:10 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 04:15 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 04:20 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 04:25 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 04:30 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 04:35 | UP | 200 | 0 | 0 | 0 | 0 |
| 2026-05-01 04:40 | UP | 200 | 0 | 0 | 0 | 0 |

… (8,871 more rows in the original file)

**Sheet: Data activity**

| Vault activity log, every search and file open in May |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: vault\_activity\_2026-05.csv. A is the line in the export. B to K are the export (user IDs and document numbers left out). L to R are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Export line | Time | Org | Site | Account | Action | Document type | Size (MB) | Server time (ms) | Total time (ms) | Result | Business Hours? | Counts toward | Met? | Network time (ms) | Day |
| 2 | 2026-05-01 00:02 | LHG | Server | Test account | SEARCH |   |   | 587 | 590 | OK | 0 |   |   | 3 | 2026-05-01 |
| 3 | 2026-05-01 02:02 | LHG | Server | Test account | SEARCH |   |   | 485 | 488 | OK | 0 |   |   | 3 | 2026-05-01 |
| 4 | 2026-05-01 04:02 | LHG | Server | Test account | SEARCH |   |   | 863 | 866 | OK | 0 |   |   | 3 | 2026-05-01 |
| 5 | 2026-05-01 06:02 | LHG | Server | Test account | SEARCH |   |   | 570 | 573 | OK | 0 |   |   | 3 | 2026-05-01 |
| 6 | 2026-05-01 06:22 | PWC | Designer Office | Named User | SEARCH |   |   | 508 | 751 | OK | 0 |   |   | 243 | 2026-05-01 |
| 7 | 2026-05-01 06:23 | LHG | LHG Program Office | Named User | SEARCH |   |   | 1002 | 1221 | OK | 0 |   |   | 219 | 2026-05-01 |
| 8 | 2026-05-01 06:28 | PWC | Designer Office | Named User | OPEN | DWG | 5.7 | 785 | 1631 | OK | 0 |   |   | 846 | 2026-05-01 |
| 9 | 2026-05-01 07:04 | PWC | Designer Office | Named User | OPEN | DWG | 15.52 | 1071 | 3761 | OK | 1 | SL-3 | 1 | 2690 | 2026-05-01 |
| 10 | 2026-05-01 07:06 | LDWRA | LDWRA HQ | Named User | OPEN | RFI | 0.7 | 1471 | 1725 | OK | 1 | SL-3 | 1 | 254 | 2026-05-01 |
| 11 | 2026-05-01 07:07 | PWC | Designer Office | Named User | SEARCH |   |   | 1117 | 1321 | OK | 1 | SL-2 | 1 | 204 | 2026-05-01 |
| 12 | 2026-05-01 07:07 | LHG | Remote/VPN | Named User | OPEN | DWG | 10.83 | 3165 | 6494 | OK | 1 | SL-3 | 1 | 3329 | 2026-05-01 |
| 13 | 2026-05-01 07:09 | TTC | Shaft 3 Site | Named User | SEARCH |   |   | 1418 | 1567 | OK | 1 | SL-2 | 1 | 149 | 2026-05-01 |
| 14 | 2026-05-01 07:09 | LHG | LHG Program Office | Named User | OPEN | SUB | 9.19 | 1483 | 2506 | OK | 1 | SL-3 | 1 | 1023 | 2026-05-01 |
| 15 | 2026-05-01 07:14 | BMC | Outfall Site | Named User | OPEN | SUB | 6.66 | 3226 | 5505 | OK | 1 | SL-3 | 1 | 2279 | 2026-05-01 |
| 16 | 2026-05-01 07:14 | PWC | Designer Office | Named User | OPEN | DPR | 1.11 | 885 | 1082 | OK | 1 | SL-3 | 1 | 197 | 2026-05-01 |
| 17 | 2026-05-01 07:21 | LHG | LHG Program Office | Named User | OPEN | DWG | 11.25 | 1786 | 3457 | OK | 1 | SL-3 | 1 | 1671 | 2026-05-01 |
| 18 | 2026-05-01 07:21 | PWC | Designer Office | Named User | SEARCH |   |   | 720 | 978 | OK | 1 | SL-2 | 1 | 258 | 2026-05-01 |
| 19 | 2026-05-01 07:23 | LDWRA | LDWRA HQ | Named User | SEARCH |   |   | 700 | 938 | OK | 1 | SL-2 | 1 | 238 | 2026-05-01 |
| 20 | 2026-05-01 07:24 | LHG | LHG Program Office | Named User | OPEN | DWG | 4.95 | 1474 | 2049 | OK | 1 | SL-3 | 1 | 575 | 2026-05-01 |
| 21 | 2026-05-01 07:27 | TTC | Shaft 3 Site | Named User | SEARCH |   |   | 1380 | 1566 | OK | 1 | SL-2 | 1 | 186 | 2026-05-01 |
| 22 | 2026-05-01 07:27 | PWC | Designer Office | Named User | SEARCH |   |   | 739 | 1020 | OK | 1 | SL-2 | 1 | 281 | 2026-05-01 |
| 23 | 2026-05-01 07:33 | TTC | Shaft 3 Site | Named User | OPEN | MOD | 162.76 | 10420 | 30399 | OK | 1 | Over 50 MB |   | 19979 | 2026-05-01 |
| 24 | 2026-05-01 07:35 | BMC | Outfall Site | Named User | SEARCH |   |   | 2183 | 2509 | OK | 1 | SL-2 | 1 | 326 | 2026-05-01 |
| 25 | 2026-05-01 07:43 | TTC | Shaft 3 Site | Named User | OPEN | DWG | 14.36 | 5656 | 8272 | OK | 1 | SL-3 | 0 | 2616 | 2026-05-01 |
| 26 | 2026-05-01 07:47 | LHG | LHG Program Office | Named User | OPEN | CAL | 3.96 | 1629 | 2384 | OK | 1 | SL-3 | 1 | 755 | 2026-05-01 |
| 27 | 2026-05-01 07:48 | PWC | Designer Office | Named User | OPEN | DWG | 16.37 | 1657 | 4949 | OK | 1 | SL-3 | 1 | 3292 | 2026-05-01 |
| 28 | 2026-05-01 07:50 | LDWRA | LDWRA HQ | Named User | SEARCH |   |   | 704 | 881 | OK | 1 | SL-2 | 1 | 177 | 2026-05-01 |
| 29 | 2026-05-01 07:57 | LHG | LHG Program Office | Named User | SEARCH |   |   | 866 | 1111 | OK | 1 | SL-2 | 1 | 245 | 2026-05-01 |
| 30 | 2026-05-01 07:57 | PWC | Designer Office | Named User | OPEN | DWG | 7.22 | 678 | 1763 | OK | 1 | SL-3 | 1 | 1085 | 2026-05-01 |
| 31 | 2026-05-01 08:00 | LHG | LHG Program Office | Named User | SEARCH |   |   | 2934 | 3177 | OK | 1 | SL-2 | 1 | 243 | 2026-05-01 |
| 32 | 2026-05-01 08:02 | LHG | Server | Test account | SEARCH |   |   | 504 | 507 | OK | 1 |   |   | 3 | 2026-05-01 |
| 33 | 2026-05-01 08:04 | TTC | Shaft 3 Site | Named User | SEARCH |   |   | 916 | 1107 | OK | 1 | SL-2 | 1 | 191 | 2026-05-01 |
| 34 | 2026-05-01 08:08 | BMC | Outfall Site | Named User | SEARCH |   |   | 1154 | 1354 | OK | 1 | SL-2 | 1 | 200 | 2026-05-01 |
| 35 | 2026-05-01 08:12 | LHG | LHG Program Office | Named User | SEARCH |   |   | 751 | 919 | OK | 1 | SL-2 | 1 | 168 | 2026-05-01 |
| 36 | 2026-05-01 08:14 | TTC | Shaft 3 Site | Named User | OPEN | SPC | 2.75 | 381 | 1195 | OK | 1 | SL-3 | 1 | 814 | 2026-05-01 |
| 37 | 2026-05-01 08:16 | LDWRA | LDWRA HQ | Named User | OPEN | RFI | 1.22 | 2528 | 2769 | OK | 1 | SL-3 | 1 | 241 | 2026-05-01 |
| 38 | 2026-05-01 08:17 | LHG | LHG Program Office | Named User | OPEN | RFI | 5.43 | 1882 | 2512 | OK | 1 | SL-3 | 1 | 630 | 2026-05-01 |
| 39 | 2026-05-01 08:18 | PWC | Designer Office | Named User | OPEN | SUB | 5.71 | 3373 | 4115 | OK | 1 | SL-3 | 1 | 742 | 2026-05-01 |
| 40 | 2026-05-01 08:18 | LHG | LHG Program Office | Named User | SEARCH |   |   | 854 | 1061 | OK | 1 | SL-2 | 1 | 207 | 2026-05-01 |
| 41 | 2026-05-01 08:19 | TTC | Shaft 3 Site | Named User | OPEN | DWG | 20.82 | 3058 | 5617 | OK | 1 | SL-3 | 1 | 2559 | 2026-05-01 |
| 42 | 2026-05-01 08:22 | PWC | Remote/VPN | Named User | SEARCH |   |   | 541 | 763 | OK | 1 | SL-2 | 1 | 222 | 2026-05-01 |
| 43 | 2026-05-01 08:23 | LHG | LHG Program Office | Named User | OPEN | CAL | 1.42 | 982 | 1313 | OK | 1 | SL-3 | 1 | 331 | 2026-05-01 |
| 44 | 2026-05-01 08:26 | TTC | Shaft 3 Site | Named User | OPEN | DWG | 5.89 | 2570 | 4190 | OK | 1 | SL-3 | 1 | 1620 | 2026-05-01 |
| 45 | 2026-05-01 08:26 | LDWRA | LDWRA HQ | Named User | OPEN | CAL | 2.49 | 863 | 1464 | OK | 1 | SL-3 | 1 | 601 | 2026-05-01 |
| 46 | 2026-05-01 08:28 | PWC | Designer Office | Named User | OPEN | DWG | 45 | 3000 | 6898 | OK | 1 | SL-3 | 1 | 3898 | 2026-05-01 |
| 47 | 2026-05-01 08:28 | PWC | Designer Office | Named User | OPEN | DPR | 1.02 | 1431 | 1786 | OK | 1 | SL-3 | 1 | 355 | 2026-05-01 |
| 48 | 2026-05-01 08:29 | LDWRA | Remote/VPN | Named User | SEARCH |   |   | 720 | 1030 | OK | 1 | SL-2 | 1 | 310 | 2026-05-01 |
| 49 | 2026-05-01 08:29 | LDWRA | LDWRA HQ | Named User | OPEN | SUB | 32.03 | 3520 | 6474 | OK | 1 | SL-3 | 1 | 2954 | 2026-05-01 |
| 50 | 2026-05-01 08:32 | LDWRA | LDWRA HQ | Named User | SEARCH |   |   | 616 | 807 | OK | 1 | SL-2 | 1 | 191 | 2026-05-01 |
| 51 | 2026-05-01 08:32 | TTC | Shaft 3 Site | Named User | OPEN | DPR | 2.54 | 3367 | 3997 | OK | 1 | SL-3 | 1 | 630 | 2026-05-01 |
| 52 | 2026-05-01 08:33 | BMC | Outfall Site | Named User | SEARCH |   |   | 424 | 563 | OK | 1 | SL-2 | 1 | 139 | 2026-05-01 |
| 53 | 2026-05-01 08:33 | TTC | Shaft 3 Site | Named User | OPEN | SPC | 1.58 | 1194 | 1658 | OK | 1 | SL-3 | 1 | 464 | 2026-05-01 |
| 54 | 2026-05-01 08:33 | LHG | LHG Program Office | Named User | OPEN | SUB | 3.78 | 1545 | 2059 | OK | 1 | SL-3 | 1 | 514 | 2026-05-01 |
| 55 | 2026-05-01 08:34 | LHG | LHG Program Office | Named User | SEARCH |   |   | 360 | 584 | OK | 1 | SL-2 | 1 | 224 | 2026-05-01 |
| 56 | 2026-05-01 08:34 | TTC | Shaft 3 Site | Named User | OPEN | DWG | 2.21 | 726 | 1668 | OK | 1 | SL-3 | 1 | 942 | 2026-05-01 |
| 57 | 2026-05-01 08:35 | BMC | Outfall Site | Named User | SEARCH |   |   | 593 | 841 | OK | 1 | SL-2 | 1 | 248 | 2026-05-01 |
| 58 | 2026-05-01 08:36 | TTC | Shaft 1 Site | Named User | SEARCH |   |   | 554 | 709 | OK | 1 | SL-2 | 1 | 155 | 2026-05-01 |

… (13,128 more rows and more columns in the original file)

… (2 more sheets in the original file: Data packages, Data help desk)

## Vault\_Performance\_Report\_May\_2026.pdf

[Open the file](output/Vault_Performance_Report_May_2026.pdf) · PDF, 428 KB

```
--- page 1 of 4 ---
Vault Performance Report, May 2026
Page 1 of 4
Vault Performance Report, May 2026
Frankford Creek Tunnel Program. For the Lower Delaware Water Reclamation Authority program steering group, June 11, 2026. Issued by Lindley
Harrowgate Group (LHG), Document Management Services.
The Vault met four of its five service levels in May. It missed the one for search speed, and
the cause was a change LHG made. The fix is scheduled for this Saturday, June 13.
The Vault is the program's document management system. LHG runs it for the Authority under Agreement No. 2024-117-PS,
and Exhibit D of that agreement sets the service levels below. The Authority is owed a credit of $1,152 for the miss.
Service level
Target
April
May
Result
Availability (SL-1). The system is up, all hours
99.5%
99.89%
99.65%
Met
Search (SL-2). First page of search results within 3 seconds
90.0%
94.0%
83.1%
Missed
File open (SL-3). File ready to send within 5 seconds (up to 50 MB)
95.0%
97.2%
97.2%
Met
Package release (SL-4). Package released within 4 business hours
95.0%
97.3%
96.3%
Met
Help desk (SL-5). Help desk first response within 2 business hours
90.0%
93.9%
93.2%
Met
Do we have a problem?
Yes, three. One has a fix scheduled, one needs the tunnel contractor, and one needs a budget entry by June 30.
1. Searches are slow from 11:00 a.m. to about 1:30 p.m. every weekday, for every office. This started May 11, when LHG
added a midday indexing run. It moves to 6:15 p.m. from Monday, June 15. We expect June to miss too, at about 87% against
90%, because the slow middays lasted into June. A second miss in a row carries a larger credit, $1,920. (Page 2)
2. Shaft 3 has that problem and a second one of its own. The cable to the Shaft 3 trailer was damaged May 12, and drawings
there now take about 20 seconds to open instead of 4. The line belongs to the tunnel contractor, Tacony Tunnel Constructors
(TTC). At last word, May 28, its carrier had given no repair date. (Page 3)
3. Without an order, storage will be full between September 24 and October 25. When it is full, the Vault refuses new
uploads. More storage takes up to 60 days to arrive. (Page 4)
What has to happen
Action
Who
When
Take the $1,152 May credit off the next hosting invoice
Authority, Accounts Payable
Next monthly invoice
Put $21,600 for added storage in the FY27 budget
Authority, Program Controls
By June 30
Order two storage blocks (4 TB) in writing
Authority, Program Controls
July 1; no later than July 24
Move the midday indexing run to 6:15 p.m.
LHG
June 13; first evening run June 15
Give a written repair date for the Shaft 3 cable
TTC, from its carrier
By June 17 (date proposed by LHG)
Trend since January (dashed line = target; availability has its own scale)

--- page 2 of 4 ---
Vault Performance Report, May 2026
Page 2 of 4
Results since January, and why search missed
Service level
Target
Jan
Feb
Mar
Apr
May
Availability (SL-1)
99.5%
99.91%
99.87%
99.72%
99.89%
99.65%
Search (SL-2)
90.0%
94.9%
94.6%
94.2%
94.0%
83.1%
File open (SL-3)
95.0%
97.9%
97.6%
97.4%
97.2%
97.2%
Package release (SL-4)
95.0%
97.6%
98.1%
97.0%
97.3%
96.3%
Help desk (SL-5)
90.0%
95.7%
94.2%
96.1%
93.9%
93.2%
Before May, every level was met in every month this year. Search had already slipped a little each month, from 94.9% in
January to 94.0% in April. Outside the midday hours, May was 93.5%. That is still above target, but the cushion is shrinking
and we will keep reporting it.
Why search missed
Cause. The index is what lets people search the text inside documents. It was rebuilt only at night, at 1:00 a.m. On May 11
LHG added a second run at 11:00 a.m. so that packages released in the morning could be searched that afternoon. The run
takes about 2.5 hours, and while it is on, a typical search takes 3.7 seconds instead of 1.3. Only 32.4% of searches in those
hours met the 3-second limit. At all other times 93.5% did, so without the midday run May would have met its target.
Fix. The run moves to 6:15 p.m., after business hours. LHG makes the change Saturday, June 13, and the first evening run is
Monday, June 15. The price of the fix is that the text of packages released in the morning will be searchable that evening, at
about 8:45 p.m., instead of that afternoon.
What we got wrong. Users at five sites reported slow midday searches from the first day. Our help desk closed the early
tickets as "no fault found" or put them down to the May 14 outage. The change was not scheduled until June 5.
Other events in May
Event
Effect
Status
May 14 outage, 2:08 to 3:24 p.m. A temporary
disk on the database server filled up.
75 minutes of downtime. Eight of the month's
14 late packages were waiting in the queue
when it began, and two of the four late help
desk replies were to users reporting it.
Disk enlarged from 200 to 500
GB on May 15, with an alert at
70% full. The incident log does
not say what filled it.
May 9 maintenance ran past midnight
35 minutes of downtime
Complete
May 20 security patch, done on same-day
notice
45 minutes of downtime
Complete
Downtime came to 155 minutes. The target allows 221.

--- page 3 of 4 ---
Vault Performance Report, May 2026
Page 3 of 4
Shaft 3: why the Vault has been slow since May 11
It is both. Slow searches are on LHG's side. Slow drawings come from the damaged cable to
the Shaft 3 trailer, which is on the contractor's side. They began one day apart.
The Vault log splits every request into two parts: time on LHG's servers, and time on the network between the servers and the
user. If the servers are slow, every site slows down. If the line to one trailer is slow, only that trailer does. May shows one of
each.
What a Shaft 3 user waited, in seconds
May 1 to 8
May 12 to 29
Added by LHG
servers
Added by trailer
line
Search, 11:00 a.m. to 1:30 p.m.
1.6
5.2
+2.6
+0.9
Search, rest of the day
1.5
2.5
+0.1
+0.9
Open a drawing (up to 50 MB)
3.5
19.7
+0.1
+15.5
Middle (median) user, business hours. Each figure is its own median, so the parts do not add up exactly.
Searches: LHG. On May 11 LHG started an indexing run at 11:00 a.m. on weekdays. It slows searches until about 1:30 p.m. at
every site, not only Shaft 3. Shaft 3 was told on May 13 that its own connection was to blame for both problems. For searches,
that was wrong.
Drawings: the trailer line. At about 9:40 a.m. on May 12, download speed at Shaft 3 fell from about 34 megabits per second
to about 3, and it stayed there through May 29. Time on LHG's servers hardly changed. Shaft 1, with the same contractor and
the same Vault, stayed at about 31. TTC's own IT staff told LHG's help desk on May 18 that the cable was damaged May 12
and the trailer was on cellular backup. At that speed a 40 MB drawing takes about 98 seconds to arrive instead of 9. The line
also adds nearly a second to every search, all day.
Who fixes what, and when
Problem
Who
What and when
Fixed when
Slow searches, 11:00
to 1:30
LHG
Move the run to 6:15 p.m. on Saturday, June
13. First evening run Monday, June 15.
Middays stay slow through Friday, June 12.
90% of midday searches are within 3
seconds again. LHG checks June 15 to 18
and reports June 22.
Slow drawings
TTC and its carrier
Repair the cable. No date as of May 28. LHG
asks TTC for a written date by June 17.
Contractors maintain their own trailer
connections (Exhibit D-6).
A speed test at the trailer reads about
30 megabits per second. May tests read
3.4 and 3.9.
Large models until
the cable is repaired
LHG help desk, on
request
Copy the file to a USB drive for pickup, as
done May 22.
Not needed once the cable is back.
After June 15, expect midday searches at Shaft 3 to take about 2.5 seconds in all. Drawings will stay slow until the cable is
repaired.

--- page 4 of 4 ---
Vault Performance Report, May 2026
Page 4 of 4
Storage: when it runs out and what to budget
Order two blocks on July 1, and no later than July 24. Carry $21,600 for FY27.
The hosting fee includes 14 TB. At May 31 the Vault held 11.1 TB, or 79%. It took in 605 GB in May, against 350 GB in January,
and 71% of May's growth was site photos and video.
If growth…
85% full: LHG
gives written
notice
Storage is full
Latest order date,
60 days before
FY27 cost
Low: stays at 605 GB a month
July 10
October 25
August 26
$14,400 to $18,000
Middle: rises by 30 GB each month, as from
April to May
July 8
October 8
August 9
$17,100 to $21,600
High: rises by 65 GB each month, the average
since February
July 6
September 24
July 26
$18,900 to $24,300
Cost range: the low end has each block in service 60 days after it is ordered. The high end has it in service, and billed, the month it is ordered.
When to order. LHG has up to 60 days to put a block in service. In the high case the last safe date is Sunday, July 26, so Friday,
July 24 is the deadline. An order on July 1 falls in FY27 and has the storage in place by August 30, before the Vault is full in any
of the three cases.
How much to order. Blocks are 2 TB at $450 a month each. Two blocks on July 1 bring the total to 18 TB, which lasts until
between late January and mid-May 2027. After that, order two more each time LHG gives the 85% notice. In the middle case
those orders fall in late November and late March.
How much to carry: $21,600. That is the most the middle case can cost, and it equals four blocks for twelve months. It also
covers the high case at 60-day delivery ($18,900). It falls short only if growth is high and every block goes in early ($24,300).
You pay only for blocks in service, so if growth levels off the money is not spent. This is on top of the monthly hosting fee.
What could lower it. Photos and video are the lever. Deciding what site video has to be kept in the Vault, and for how long,
would slow growth more than anything else. We have assumed no savings, and nothing should be deleted outside the
Authority's records retention rules.
How the figures were made
Service levels follow Exhibit D-3. Search and file open are timed at the server, for named users in business hours, so a user's own connection does
not count for or against them. Availability leaves out 420 minutes of maintenance planned with at least five days of notice, and four single failed
checks. January to April are as first reported. The credit is 3% of the $38,400 monthly fee, the rate for a first miss. The June estimate assumes ten
business days like May 11 to 29 and eleven like May 1 to 8. Even if every search from June 15 on were on time, June would reach only 89.6%. We
have not yet seen June data. The workbook has a live formula behind each result.
```
