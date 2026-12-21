# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Missed\_flights\_model\_CY2025.xlsx

[Open the file](output/Missed_flights_model_CY2025.xlsx) · Excel workbook, 5.5 MB

**Sheet: Start here**

| Highland Rim LifeFlight: how four things turn requests into flights, 2025 |   |   |   |   |
|---|---|---|---|---|
| Working model behind the note to Stephen Mejia. Rotor-wing only, nine bases, calendar 2025. |   |   |   |   |
| The answer |   |   |   |   |
| Cause | Declines coded to it | Completed flights it cost, on its own | Share of the whole | One point is worth |
| Committed | 287 | 273.89 | 284.372 | 30.6663 |
| Aircraft | 329 | 127.464 | 201.497 | 11.1471 |
| Crew | 171 | 124.037 | 123.937 | 20.2942 |
| Weather | 288 | 444.343 | 548.271 | 17.5601 |
| All four together | 1075 | 1158.08 | 1158.08 |   |
| The middle column does not add up, and is not meant to. The share column does. |   |   |   |   |
| Where things are |   |   |   |   |
| Try it | Change a component for one base or all nine and watch completed flights and missed patients. |   |   |   |
| Path | Request to completed flight, step by step, by base. The four components three ways. |   |   |   |
| Costs | Each cause on its own, in all 15 combinations, and split so it adds up. By base. |   |   |   |
| One point | What a percentage point is worth, by base and for the system. |   |   |   |
| How firm | Ranges, the check against a full replay, and what the numbers cannot say. |   |   |   |
| Assumptions | The few values the logs cannot give directly. Yellow cells can be changed. |   |   |   |
| Base facts | Minutes and shares from each log, by base. |   |   |   |
| Unheard calls | Interhospital calls that stop coming when the portal shows RED. |   |   |   |
| Engine | Every run, one column each. Nothing to change here. |   |   |   |
| Engine points | The one-point runs. |   |   |   |
| Checks | Ties to the scorecard and the raw files. |   |   |   |
| Requests | All 4,301 requests with each base's state at that minute, by formula. |   |   |   |
| Aircraft log | Source rows, with formulas. |   |   |   |
| Crew log | Source rows, with formulas. |   |   |   |
| Weather log | Source rows, with formulas. |   |   |   |
| Run card | First and second due by county. |   |   |   |
| Tracing a number back |   |   |   |   |
| Costs reads a result row at the foot of Engine. Engine counts groups of calls that met the same picture, from the state columns (U and AA) of Requests. Those columns read the four logs at the minute of the call. Letters in a state: C committed; S, U, E, B aircraft out (scheduled, unscheduled, … |   |   |   |   |
| All 60 checks pass |   |   |   |   |
| Colors: yellow cells with blue type are for you to change. Blue type elsewhere is typed from the scorecard. Brown type was worked out outside the workbook. All else is formula or source data. |   |   |   |   |

**Sheet: Try it**

| Try it: change a component and watch completed flights move |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Change only the yellow cells. Points are better-is-positive for all four: +5 on Aircraft means aircraft ready 5 more points of the year; +2 on Committed means 2 points less of the year tied up. |   |   |   |   |   |   |   |   |   |
| Completed flights, 2025 |   | With your changes |   | Change |   | Missed patients, 2025 |   | With your changes |   |
| 2821 |   | 2821 |   | 0 |   | 979 |   | 979 |   |
| Missed patients are counted from calls we received (CC-204). If weather clears, some calls we never got in 2025 arrive too. Of those, accepted: |   |   |   |   |   |   |   | 0 |   |
| 1. All nine bases at once |   |   |   |   |   |   |   |   |   |
|   |   | Committed | Aircraft | Crew | Weather |   |   |   |   |
| Better by this many points |   | 0 | 0 | 0 | 0 | Use minus for worse. These add to anything typed for a single base below. |   |   |   |
| Never in the way? (Yes / No) |   | No | No | No | No | Yes = that check always passed in 2025 and everything else stayed as it was. |   |   |   |
| Take out Cookeville hangar accident? |   | No |   |   |   | RIM-4 had no aircraft from 3 June to 18 July. |   |   |   |
| 2. One base at a time |   |   |   |   |   |   |   |   |   |
|   |   | Better by this many points |   |   |   | Never in the way? (Yes / No) |   |   |   |
| Base | Location | Committed | Aircraft | Crew | Weather | Committed | Aircraft | Crew | Weather |
| RIM-1 | Smyrna | 0 | 0 | 0 | 0 | No | No | No | No |
| RIM-2 | Clarksville | 0 | 0 | 0 | 0 | No | No | No | No |
| RIM-3 | Columbia | 0 | 0 | 0 | 0 | No | No | No | No |
| RIM-4 | Cookeville | 0 | 0 | 0 | 0 | No | No | No | No |
| RIM-5 | Tullahoma | 0 | 0 | 0 | 0 | No | No | No | No |
| RIM-6 | Jackson | 0 | 0 | 0 | 0 | No | No | No | No |
| RIM-7 | Dickson | 0 | 0 | 0 | 0 | No | No | No | No |
| RIM-8 | Crossville | 0 | 0 | 0 | 0 | No | No | No | No |
| RIM-9 | Bowling Green | 0 | 0 | 0 | 0 | No | No | No | No |
| 3. What moved |   |   |   |   |   |   |   |   |   |
|   |   | By the patient's first-due base |   |   | Missed patients |   | Completed, by base that flew |   |   |
| Base | Location | Completed 2025 | With changes | Change | 2025 | With changes | 2025 | With changes | Change |
| RIM-1 | Smyrna | 429 | 429 | 0 | 92 | 92 | 426 | 426 | 0 |
| RIM-2 | Clarksville | 255 | 255 | 0 | 66 | 66 | 251 | 251 | 0 |
| RIM-3 | Columbia | 305 | 305 | 0 | 101 | 101 | 316 | 316 | 0 |
| RIM-4 | Cookeville | 276 | 276 | 0 | 168 | 168 | 293 | 293 | 0 |
| RIM-5 | Tullahoma | 375 | 375 | 0 | 103 | 103 | 352 | 352 | 0 |
| RIM-6 | Jackson | 296 | 296 | 0 | 180 | 180 | 284 | 284 | 0 |
| RIM-7 | Dickson | 304 | 304 | 0 | 71 | 71 | 330 | 330 | 0 |
| RIM-8 | Crossville | 272 | 272 | 0 | 108 | 108 | 268 | 268 | 0 |
| RIM-9 | Bowling Green | 309 | 309 | 0 | 90 | 90 | 301 | 301 | 0 |
| System |   | 2821 | 2821 | 0 | 979 | 979 | 2821 | 2821 | 0 |
| 4. The four components, share of the year: 2025 and with your changes |   |   |   |   |   |   |   |   |   |
|   |   | Not committed |   | Aircraft ready |   | Crew complete |   | Flyable (not RED) |   |
| Base | Location | 2025 | Now | 2025 | Now | 2025 | Now | 2025 | Now |
| RIM-1 | Smyrna | 0.8668 | 0.8668 | 0.9113 | 0.9113 | 0.9527 | 0.9527 | 0.8792 | 0.8792 |
| RIM-2 | Clarksville | 0.9228 | 0.9228 | 0.8993 | 0.8993 | 0.9678 | 0.9678 | 0.8691 | 0.8691 |
| RIM-3 | Columbia | 0.9037 | 0.9037 | 0.8993 | 0.8993 | 0.9434 | 0.9434 | 0.8798 | 0.8798 |
| RIM-4 | Cookeville | 0.911 | 0.911 | 0.8002 | 0.8002 | 0.9503 | 0.9503 | 0.8285 | 0.8285 |
| RIM-5 | Tullahoma | 0.8951 | 0.8951 | 0.8904 | 0.8904 | 0.9473 | 0.9473 | 0.8671 | 0.8671 |
| RIM-6 | Jackson | 0.9149 | 0.9149 | 0.9075 | 0.9075 | 0.8639 | 0.8639 | 0.8808 | 0.8808 |
| RIM-7 | Dickson | 0.903 | 0.903 | 0.8989 | 0.8989 | 0.9622 | 0.9622 | 0.8702 | 0.8702 |
| RIM-8 | Crossville | 0.9184 | 0.9184 | 0.8729 | 0.8729 | 0.9264 | 0.9264 | 0.7645 | 0.7645 |
| RIM-9 | Bowling Green | 0.9084 | 0.9084 | 0.9142 | 0.9142 | 0.9558 | 0.9558 | 0.8672 | 0.8672 |
| Read results to the nearest 10 flights or so. Against a minute-by-minute replay of the year they were within about 15 flights in every combination. See How firm. |   |   |   |   |   |   |   |   |   |

**Sheet: Path**

| The path from request to completed flight, 2025 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each patient belongs to the county's first-due base. Every percentage below is a share of the line it starts from, so they multiply through from top to bottom. |   |   |   |   |   |   |   |   |   |   |
|   | RIM-1 | RIM-2 | RIM-3 | RIM-4 | RIM-5 | RIM-6 | RIM-7 | RIM-8 | RIM-9 | System |
|   | Smyrna | Clarksville | Columbia | Cookeville | Tullahoma | Jackson | Dickson | Crossville | Bowling Green |   |
| Requests received | 581 | 367 | 471 | 512 | 534 | 535 | 418 | 429 | 454 | 4301 |
| less repeat calls about the same patient | -6 | -7 | -9 | -15 | -12 | -21 | -8 | -13 | -7 | -98 |
| less cancelled by the sender before we assigned anyone | -22 | -20 | -20 | -19 | -19 | -21 | -15 | -11 | -20 | -167 |
| Patients needing a helicopter | 553 | 340 | 442 | 478 | 503 | 493 | 395 | 405 | 427 | 4036 |
| Check 1  First-due base not committed |   |   |   |   |   |   |   |   |   |   |
| stopped here | 80 | 28 | 46 | 48 | 76 | 58 | 43 | 39 | 48 | 466 |
| share that got past | 0.8553 | 0.9176 | 0.8959 | 0.8996 | 0.8489 | 0.8824 | 0.8911 | 0.9037 | 0.8876 | 0.8845 |
| Check 2  Aircraft in service |   |   |   |   |   |   |   |   |   |   |
| stopped here | 30 | 22 | 38 | 105 | 45 | 43 | 36 | 34 | 26 | 379 |
| share that got past | 0.9366 | 0.9295 | 0.904 | 0.7558 | 0.8946 | 0.9011 | 0.8977 | 0.9071 | 0.9314 | 0.8938 |
| Check 3  Crew complete |   |   |   |   |   |   |   |   |   |   |
| stopped here | 28 | 6 | 26 | 26 | 20 | 74 | 11 | 24 | 13 | 228 |
| share that got past | 0.9368 | 0.9793 | 0.9274 | 0.92 | 0.9476 | 0.8112 | 0.9652 | 0.9277 | 0.9632 | 0.9285 |
| Check 4  Weather (not RED, and pilot says go) |   |   |   |   |   |   |   |   |   |   |
| stopped here | 36 | 49 | 45 | 40 | 31 | 32 | 29 | 54 | 39 | 355 |
| share that got past | 0.9133 | 0.8275 | 0.8645 | 0.8662 | 0.9144 | 0.8994 | 0.9049 | 0.8247 | 0.8853 | 0.8802 |
| Flown by the first-due base | 379 | 235 | 287 | 259 | 331 | 286 | 276 | 254 | 301 | 2608 |
| as a share of patients | 0.6854 | 0.6912 | 0.6493 | 0.5418 | 0.6581 | 0.5801 | 0.6987 | 0.6272 | 0.7049 | 0.6462 |
| Second chance |   |   |   |   |   |   |   |   |   |   |
| turned down by first due | 174 | 105 | 155 | 219 | 172 | 207 | 119 | 151 | 126 | 1428 |
| of those, share with a second-due base on the run card | 1 | 0.6571 | 0.6258 | 0.4521 | 0.6686 | 0.1546 | 0.6723 | 0.6821 | 0.3889 | 0.5728 |
| of those, share the second-due base could take | 0.4483 | 0.4928 | 0.5464 | 0.4646 | 0.5565 | 0.5625 | 0.5375 | 0.3786 | 0.6735 | 0.4988 |
| Flown by the second-due base | 78 | 34 | 53 | 46 | 64 | 18 | 43 | 39 | 33 | 408 |
| Flown after the sender called back | 4 | 5 | 1 | 5 | 5 | 9 | 5 | 4 | 3 | 41 |
| Patients accepted | 461 | 274 | 341 | 310 | 400 | 313 | 324 | 297 | 337 | 3057 |
| MISSED PATIENTS (CC-204) | 92 | 66 | 101 | 168 | 103 | 180 | 71 | 108 | 90 | 979 |
| as a share of patients | 0.1664 | 0.1941 | 0.2285 | 0.3515 | 0.2048 | 0.3651 | 0.1797 | 0.2667 | 0.2108 | 0.2426 |
| After acceptance |   |   |   |   |   |   |   |   |   |   |
| patient died or too unstable | 14 | 10 | 11 | 15 | 11 | 9 | 12 | 8 | 16 | 106 |
| sender cancelled | 8 | 6 | 13 | 7 | 8 | 5 | 3 | 9 | 8 | 67 |
| turned back for weather | 10 | 3 | 12 | 12 | 6 | 3 | 5 | 8 | 4 | 63 |
| share of accepted that completed | 0.9306 | 0.9307 | 0.8944 | 0.8903 | 0.9375 | 0.9457 | 0.9383 | 0.9158 | 0.9169 | 0.9228 |
| COMPLETED FLIGHTS | 429 | 255 | 305 | 276 | 375 | 296 | 304 | 272 | 309 | 2821 |
| as a share of patients | 0.7758 | 0.75 | 0.69 | 0.5774 | 0.7455 | 0.6004 | 0.7696 | 0.6716 | 0.7237 | 0.699 |
| The same four components, three ways |   |   |   |   |   |   |   |   |   |   |
| Scorecard = January 26 scorecard, typed in. Whole year = our reading of the same logs, with nothing left out. Both are shares of the clock; the checks above are shares of calls. |   |   |   |   |   |   |   |   |   |   |
|   | RIM-1 | RIM-2 | RIM-3 | RIM-4 | RIM-5 | RIM-6 | RIM-7 | RIM-8 | RIM-9 | System |
| Committed |   |   |   |   |   |   |   |   |   |   |
| scorecard | 0.133 | 0.077 | 0.096 | 0.089 | 0.105 | 0.085 | 0.097 | 0.082 | 0.092 | 0.095 |
| whole year | 0.1332 | 0.0772 | 0.0963 | 0.089 | 0.1049 | 0.0851 | 0.097 | 0.0816 | 0.0916 | 0.0951 |
| Aircraft ready |   |   |   |   |   |   |   |   |   |   |
| scorecard (scheduled inspections left out) | 0.991 | 0.98 | 0.978 | 0.863 | 0.978 | 0.988 | 0.99 | 0.982 | 0.991 | 0.971 |
| whole year, everything counted | 0.9113 | 0.8993 | 0.8993 | 0.8002 | 0.8904 | 0.9075 | 0.8989 | 0.8729 | 0.9142 | 0.8882 |
| in hours that were not RED | 0.9664 | 0.959 | 0.9563 | 0.8473 | 0.9576 | 0.9616 | 0.9625 | 0.9509 | 0.9682 | 0.9478 |
| Crew complete |   |   |   |   |   |   |   |   |   |   |
| scorecard (pilot named at shift start) | 0.978 | 0.984 | 0.959 | 0.981 | 0.977 | 0.879 | 0.984 | 0.951 | 0.973 | 0.963 |
| whole year, all three positions and duty limits | 0.9527 | 0.9678 | 0.9434 | 0.9503 | 0.9473 | 0.8639 | 0.9622 | 0.9264 | 0.9558 | 0.9411 |
| Weather flyable (not RED) |   |   |   |   |   |   |   |   |   |   |
| scorecard | 0.879 | 0.869 | 0.88 | 0.829 | 0.867 | 0.881 | 0.87 | 0.764 | 0.867 | 0.856 |
| whole year | 0.8792 | 0.8691 | 0.8798 | 0.8285 | 0.8671 | 0.8808 | 0.8702 | 0.7645 | 0.8672 | 0.8563 |

**Sheet: Costs**

| What each of the four costs in completed flights a year |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Completed flights we would have added in 2025 had the check always passed. Live: these follow the Assumptions sheet, not the Try it settings. |   |   |   |   |   |   |   |   |   |
| On its own, and as a split of the whole |   |   |   |   |   |   |   |   |   |
| Cause | Declines coded to it | On its own: completed flights lost | of which: calls we declined | of which: flights that turned back | of which: calls never made | Missed patients avoided (CC-204) | If the other three were already fixed | Share of the whole | Share, % |
| Committed | 287 | 273.89 | 273.89 | 0 | 0 | 296.803 | 295.343 | 284.372 | 0.2456 |
| Aircraft | 329 | 127.464 | 127.464 | 0 | 0 | 138.127 | 275.104 | 201.497 | 0.174 |
| Crew | 171 | 124.037 | 124.037 | 0 | 0 | 134.413 | 122.006 | 123.937 | 0.107 |
| Weather | 288 | 444.343 | 288.373 | 59.3597 | 96.6093 | 295.938 | 651.843 | 548.271 | 0.4734 |
| Sum of the four | 1075 | 969.732 | 813.763 | 59.3597 | 96.6093 | 865.282 | 1344.3 | 1158.08 | 1 |
| All four fixed together |   | 1158.08 |   |   |   | 979 |   | 1158.08 |   |
| The "on its own" figures do not add to the whole, because a call can be blocked by two things at once and fixing one leaves the other. The share column credits each cause with its average contribution over every order the four could be fixed in. That is the only split here that adds up. |   |   |   |   |   |   |   |   |   |
| Every combination |   |   |   |   |   |   |   |   |   |
| Fixed together | Completed flights gained | Sum of those on their own | Together, more or less | Missed patients left |   |   |   |   |   |
| Committed | 273.89 | 273.89 | 0 | 682.197 |   |   |   |   |   |
| Aircraft | 127.464 | 127.464 | 0 | 840.873 |   |   |   |   |   |
| Crew | 124.037 | 124.037 | 0 | 844.587 |   |   |   |   |   |
| Weather | 444.343 | 444.343 | 0 | 683.062 |   |   |   |   |   |
| Committed + Aircraft | 393.936 | 401.353 | -7.4171 | 552.108 |   |   |   |   |   |
| Committed + Crew | 389.446 | 397.926 | -8.48 | 556.973 |   |   |   |   |   |
| Committed + Weather | 753.47 | 718.232 | 35.2374 | 359 |   |   |   |   |   |
| Aircraft + Crew | 248.649 | 251.5 | -2.8515 | 709.55 |   |   |   |   |   |
| Aircraft + Weather | 730.347 | 571.806 | 158.541 | 446.678 |   |   |   |   |   |
| Crew + Weather | 582.527 | 568.379 | 14.1475 | 541.264 |   |   |   |   |   |
| Committed + Aircraft + Crew | 506.234 | 525.39 | -19.1561 | 430.416 |   |   |   |   |   |
| Committed + Aircraft + Weather | 1036.07 | 845.696 | 190.375 | 125 |   |   |   |   |   |
| Committed + Crew + Weather | 882.973 | 842.269 | 40.7037 | 227 |   |   |   |   |   |
| Aircraft + Crew + Weather | 862.733 | 695.843 | 166.891 | 309.91 |   |   |   |   |   |
| Committed + Aircraft + Crew + Weather | 1158.08 | 969.732 | 188.344 | 0 |   |   |   |   |   |
| The split by base (patient's first-due base) |   |   |   |   |   |   |   |   |   |
| Rows and columns both add up. A patient's loss sits with the first-due base even where the second-due base was the one that could not go. |   |   |   |   |   |   |   |   |   |
| Base | Location | Committed | Aircraft | Crew | Weather | All four | Share of system | Running share, largest first |   |
| RIM-1 | Smyrna | 28.5382 | 13.9606 | 9.1118 | 66.2435 | 117.854 | 0.1018 | 0.7659 |   |
| RIM-2 | Clarksville | 15.6617 | 12.0211 | 1.6659 | 50.1915 | 79.5402 | 0.0687 | 1 |   |
| RIM-3 | Columbia | 29.8211 | 19.0041 | 9.5404 | 63.2324 | 121.598 | 0.105 | 0.6641 |   |
| RIM-4 | Cookeville | 40.1441 | 55.471 | 14.8472 | 82.0296 | 192.492 | 0.1662 | 0.1662 |   |
| RIM-5 | Tullahoma | 37.96 | 21.9489 | 8.1003 | 54.9526 | 122.962 | 0.1062 | 0.5591 |   |
| RIM-6 | Jackson | 53.6311 | 24.6803 | 53.8429 | 58.2962 | 190.451 | 0.1645 | 0.3307 |   |
| RIM-7 | Dickson | 17.5152 | 20.6034 | 5.0299 | 43.3805 | 86.5289 | 0.0747 | 0.9313 |   |
| RIM-8 | Crossville | 28.0887 | 20.3602 | 12.1337 | 81.0271 | 141.61 | 0.1223 | 0.453 |   |
| RIM-9 | Bowling Green | 33.0118 | 13.447 | 9.6644 | 48.9178 | 105.041 | 0.0907 | 0.8566 |   |
| System |   | 284.372 | 201.497 | 123.937 | 548.271 | 1158.08 | 1 |   |   |
| Inside two of the numbers |   |   |   |   |   |   |   |   |   |
| Run | Completed flights |   |   |   |   |   |   |   |   |
| Aircraft: only the Cookeville hangar accident had not happened | 41.2686 |   |   |   |   |   |   |   |   |
| Aircraft: only scheduled inspections never kept an aircraft out | 51.4248 |   |   |   |   |   |   |   |   |
| Aircraft: only the other breakdowns had not happened | 38.2494 |   |   |   |   |   |   |   |   |
| Crew: Jackson and Crossville gaps at their late-2025 pace all year | -12.662 |   |   |   |   |   |   |   |   |
| On its own, by base: what that cause alone costs patients of each base |   |   |   |   |   |   |   |   |   |
| Base | Location | Committed | Aircraft | Crew | Weather | All four together |   |   |   |
| RIM-1 | Smyrna | 34.0874 | 9.6993 | 15.0253 | 61.2212 | 117.854 |   |   |   |
| RIM-2 | Clarksville | 14.8873 | 5.0877 | 2.181 | 42.9332 | 79.5402 |   |   |   |
| RIM-3 | Columbia | 26.7975 | 12.1066 | 9.9951 | 52.5463 | 121.598 |   |   |   |
| RIM-4 | Cookeville | 38.1013 | 43.9358 | 13.6854 | 65.4149 | 192.492 |   |   |   |
| RIM-5 | Tullahoma | 40.0132 | 15.2732 | 10.5659 | 46.065 | 122.962 |   |   |   |
| RIM-6 | Jackson | 43.8359 | 10.7078 | 44.5456 | 36.3324 | 190.451 |   |   |   |
| RIM-7 | Dickson | 19.2443 | 8.9616 | 6.0249 | 31.378 | 86.5289 |   |   |   |
| RIM-8 | Crossville | 27.204 | 15.4064 | 12.1437 | 69.9654 | 141.61 |   |   |   |
| RIM-9 | Bowling Green | 29.7189 | 6.2851 | 9.8697 | 38.4863 | 105.041 |   |   |   |
| System |   | 273.89 | 127.464 | 124.037 | 444.343 | 1158.08 |   |   |   |

(1 chart on this sheet)

**Sheet: One point**

| What one percentage point is worth, completed flights a year |   |   |   |   |   |
|---|---|---|---|---|---|
| One point = one hundredth of the year: 88 hours at one base, 788 hours if all nine move together. |   |   |   |   |   |
| One point better at... | Location | Less committed | Aircraft ready | Crew complete | Flyable weather |
| RIM-1 | Smyrna | 2.8933 | 0.7298 | 3.147 | 2.2574 |
| RIM-2 | Clarksville | 2.5468 | 0.4318 | 0.4653 | 1.5642 |
| RIM-3 | Columbia | 3.1555 | 1.4979 | 2.5279 | 2.6182 |
| RIM-4 | Cookeville | 4.6176 | 3.0159 | 3.4749 | 2.6026 |
| RIM-5 | Tullahoma | 4.2113 | 1.5783 | 1.4648 | 1.7177 |
| RIM-6 | Jackson | 4.5637 | 1.31 | 3.6703 | 1.0664 |
| RIM-7 | Dickson | 2.9143 | 0.8692 | 2.1922 | 2.1484 |
| RIM-8 | Crossville | 3.7445 | 0.8018 | 1.9034 | 2.1921 |
| RIM-9 | Bowling Green | 3.3934 | 1.2016 | 2.1338 | 1.5074 |
| All nine bases together |   | 30.6663 | 11.1471 | 20.2942 | 17.5601 |
| One point worse, all nine |   | -16.8392 | -17.1859 | -16.2487 | -17.8003 |
| Points available before it hits 100% |   | 9.5102 | 11.1765 | 5.8917 | 14.3741 |
| Why an aircraft point is worth about half a crew point: most aircraft-out hours fall under RED weather, because leads pull inspections into it. Give back an average aircraft-out hour and, three times in five, nobody could have flown anyway. |   |   |   |   |   |
| A point lost is different from a point gained. It comes off hours when everything else was working, so losing a point on any of the four costs about 16 to 18 flights. |   |   |   |   |   |
| Points are worth about the same from the first to the last, so five points is close to five times one point. They cannot be added across components without care; use Try it for mixtures. |   |   |   |   |   |
| The weather point counts RED hours only. It includes calls that would start arriving once the portal was not RED. |   |   |   |   |   |

**Sheet: How firm**

| How hard can you lean on these numbers? |   |   |   |   |
|---|---|---|---|---|
| Brown figures on this sheet were worked out outside the workbook and typed in. Black figures are live. |   |   |   |   |
| Completed flights lost, on its own | This workbook | Low | High | How firm |
| Committed | 273.89 | 235 | 310 | Firm. Comes from button presses. |
| Aircraft | 127.464 | 90 | 170 | About 41 of it is one accident. Without that, about 86. |
| Crew | 124.037 | 105 | 145 | Firm for 2025. Higher in a year with both vacancies open throughout. |
| Weather | 444.343 | 365 | 530 | The part from calls we received is firm. The part from calls never made is inferred. |
| Aircraft + Crew | 248.649 | 205 | 295 |   |
| Aircraft + Weather | 730.347 | 595 | 875 |   |
| Committed + Aircraft + Crew + Weather | 1158.08 | 1030 | 1295 |   |
| Low and high: 2025 rebuilt 5,000 times by drawing its 52 weeks at random. Nine in ten rebuilt years fall inside. This shows how much the luck of one year moves the number. It does not cover a change in how we operate. Order of the four: weather costs more than committed in over 99% of rebuilt … |   |   |   |   |
| Check against a full replay |   |   |   |   |
| A separate program ran the 2025 calls through CC-204 minute by minute, 40 times per line, keeping track of which base was busy. The workbook uses a shortcut (groups of calls with the same picture) so it can respond instantly. With half of each outage handed back instead of all of it, the replay … |   |   |   |   |
| Fixed | This workbook | Replay | Difference |   |
| Committed | 273.89 | 276 | -2 |   |
| Aircraft | 127.464 | 123 | 4 |   |
| Crew | 124.037 | 132 | -8 |   |
| Weather | 444.343 | 432 | 12 |   |
| Committed + Aircraft | 393.936 | 397 | -3 |   |
| Committed + Crew | 389.446 | 391 | -2 |   |
| Committed + Weather | 753.47 | 752 | 1 |   |
| Aircraft + Crew | 248.649 | 252 | -3 |   |
| Aircraft + Weather | 730.347 | 735 | -5 |   |
| Crew + Weather | 582.527 | 582 | 1 |   |
| Committed + Aircraft + Crew | 506.234 | 511 | -5 |   |
| Committed + Aircraft + Weather | 1036.07 | 1036 | 0 |   |
| Committed + Crew + Weather | 882.973 | 881 | 2 |   |
| Aircraft + Crew + Weather | 862.733 | 878 | -15 |   |
| Committed + Aircraft + Crew + Weather | 1158.08 | 1158 | 0 |   |
| What changes the weather number (and the whole) |   |   |   |   |
| If... | Completed flights |   |   |   |
| Only calls we received are counted (no unheard calls) | 347.733 |   |   |   |
| Only calls we received, and turn-backs are left out | 288.373 |   |   |   |
| Unheard calls at the low end of the range (165) | 428 |   |   |   |
| Unheard calls at the high end of the range (225) | 458 |   |   |   |
| All four together, only calls we received | 981.791 |   |   |   |
| A side run: inspections and weather |   |   |   |   |
| In 2025, 75% of scheduled-inspection hours fell under RED weather, against 14% of all hours. If the same inspections had been placed without regard to weather (each moved up to 15 days either way at random, 40 trials), the replay completes about 85 fewer flights. That is what the leads' practice of … |   |   |   |   |
| What these numbers cannot tell you |   |   |   |   |
| They are ceilings. No purchase makes a check pass every time, so no purchase brings back the full figure. |   |   |   |   |
| One year is not a trend. Nothing in the folder shows whether 2025 was an ordinary weather year; Bernice says so from experience. |   |   |   |   |
| They count flights, not outcomes. The logs do not say what happened to missed patients, or whether another service flew them. |   |   |   |   |
| They do not say what anything costs to fix. |   |   |   |   |

**Sheet: Assumptions**

| Assumptions behind the counterfactuals |   |   |   |
|---|---|---|---|
| "From the 2025 logs" is calculated. "Used" starts equal to it; type over a yellow cell to test a different value and the whole workbook follows. |   |   |   |
| What | From the 2025 logs | Used | Where it comes from, and why it matters |
| Pilot says "go" when base status is GREEN | 0.9688 | 0.9688 | Every 2025 request where a base passed the first three checks and a pilot was asked. Used only where 2025 does not show the answer, because an earlier check had already stopped the base. |
| Pilot says "go" when base status is YELLOW | 0.571 | 0.571 | Same source. |
| Pilot says "go" in an average flyable hour | 0.9233 | 0.9233 | GREEN and YELLOW weighted by the hours each was in force. Used when a RED hour is turned flyable. |
| Accepted flights that end in a completed flight | 0.9228 | 0.9228 | Patients we win back are assumed to complete at the 2025 rate: some will die, be too unstable or be cancelled, and some flights will turn back. |
| The same, if no flight ever turned back for weather | 0.9422 | 0.9422 | Used only in runs where weather never stood in the way. |
| Count flights that turned back for weather as a weather loss? (1 yes, 0 no) | 1 | 1 | 63 accepted flights in 2025 ended ABORT-WX. The decline report never sees them. |
| Share of "unheard" interhospital calls to count (100% = all, 0% = none) | 1 | 1 | Interhospital calls arrive at less than half their normal rate while the first-due base shows RED on the requester portal. See Unheard calls. Set to 0% to count only calls we actually received. |
| How much busier a base is when calls come than on the clock | 1.4813 | 1.4813 | Flights won back also tie up aircraft, so they block some later calls. Calls bunch in the same hours flights do, so each committed hour blocks about one and a half times its share of the clock. |
| Work order of the Cookeville hangar accident | WO-50710 | WO-50710 | Tug struck the tail rotor of N415RL, 3 June to 18 July 2025. RIM-4 had no aircraft for 1,087 hours. Kept apart because it was a one-time event. |
| Judgments made |   |   |   |
| "On its own" means: that one check always passes, the other three logs stay exactly as they were in 2025, and the calls keep arriving when they did. It is a ceiling, not a forecast of what any fix would deliver. |   |   |   |
| Missed patients follow CC-204 section 2: linked requests are one patient, and the patient is not missed if any linked request was accepted. Two patients were declined and then cancelled when they called back; they were declined and never accepted, so they count as missed. |   |   |   |
| "Completed flight" follows CC-204: accepted and delivered. Lost flights are put against the patient's first-due base (the county's home base), even when the second-due base could have gone. |   |   |   |
| Weather includes three things: RED status, the pilot's no-go when asked, and flights that turned back. Setting flyable hours to 100% removes only the RED. Choosing "Yes, never in the way" removes all three. Nothing here questions any no-go. |   |   |   |
| A point of a component is one point of the clock: 87.6 hours a year at one base, 788 across nine. Hours given back are assumed to be average hours of their kind, so many of the aircraft hours given back fall under RED weather and win nothing. A point lost comes off hours when everything was … |   |   |   |
| Aircraft out-of-service hours include scheduled inspections. The scorecard leaves them out; the Communications Center does not. |   |   |   |
| Scene calls also ran about 12% light under RED, but that could be chance, so no unheard scene calls are counted. |   |   |   |
| Removing weather keeps the 2025 inspection calendar. In practice inspections are pulled into bad weather, so they would move too. The workbook does not guess where. |   |   |   |

**Sheet: Base facts**

| Base facts, straight from the logs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 525,600 minutes of 2025 at each base. System shares are the simple average of nine bases, as on the scorecard. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Base | Location | Committed, minutes | Committed, share of year | Aircraft out, minutes | Aircraft out, share | Crew short, minutes | Crew short, share | RED, minutes | RED, share | YELLOW, minutes | GREEN, minutes | Flights accepted | Flights completed | Average flight, minutes | Extra share of calls blocked per added flight |
| RIM-1 | Smyrna | 69988 | 0.1332 | 46639 | 0.0887 | 24864 | 0.0473 | 63488 | 0.1208 | 44071 | 418041 | 465 | 426 | 150.512 | 0.0004 |
| RIM-2 | Clarksville | 40563 | 0.0772 | 52941 | 0.1007 | 16938 | 0.0322 | 68819 | 0.1309 | 52486 | 404295 | 271 | 251 | 149.679 | 0.0004 |
| RIM-3 | Columbia | 50609 | 0.0963 | 52924 | 0.1007 | 29731 | 0.0566 | 63175 | 0.1202 | 43911 | 418514 | 347 | 316 | 145.847 | 0.0004 |
| RIM-4 | Cookeville | 46778 | 0.089 | 105000 | 0.1998 | 26131 | 0.0497 | 90136 | 0.1715 | 60271 | 375193 | 327 | 293 | 143.052 | 0.0004 |
| RIM-5 | Tullahoma | 55154 | 0.1049 | 57581 | 0.1096 | 27705 | 0.0527 | 69869 | 0.1329 | 48308 | 407423 | 378 | 352 | 145.91 | 0.0004 |
| RIM-6 | Jackson | 44743 | 0.0851 | 48629 | 0.0925 | 71526 | 0.1361 | 62644 | 0.1192 | 49379 | 413577 | 301 | 284 | 148.648 | 0.0004 |
| RIM-7 | Dickson | 50961 | 0.097 | 53112 | 0.1011 | 19888 | 0.0378 | 68212 | 0.1298 | 51087 | 406301 | 349 | 330 | 146.02 | 0.0004 |
| RIM-8 | Crossville | 42909 | 0.0816 | 66779 | 0.1271 | 38694 | 0.0736 | 123791 | 0.2355 | 68824 | 332985 | 292 | 268 | 146.949 | 0.0004 |
| RIM-9 | Bowling Green | 48166 | 0.0916 | 45086 | 0.0858 | 23224 | 0.0442 | 69820 | 0.1328 | 45510 | 410270 | 327 | 301 | 147.297 | 0.0004 |
| System |   | 449871 | 0.0951 | 528691 | 0.1118 | 278701 | 0.0589 | 679954 | 0.1437 | 463847 | 3586599 | 3057 | 2821 | 147.161 |   |
| Column S is worked out minute by minute from the aircraft and weather logs outside the workbook. Column U: Jackson since 6 March, Crossville since 1 August. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flights that turned back for weather, by the base that flew (down) and the patient's first-due base (across) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flown by |   | RIM-1 | RIM-2 | RIM-3 | RIM-4 | RIM-5 | RIM-6 | RIM-7 | RIM-8 | RIM-9 |   |   |   |   |   |
| RIM-1 |   | 10 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| RIM-2 |   | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| RIM-3 |   | 0 | 0 | 11 | 0 | 0 | 0 | 1 | 0 | 0 |   |   |   |   |   |
| RIM-4 |   | 0 | 0 | 0 | 9 | 1 | 0 | 0 | 1 | 0 |   |   |   |   |   |
| RIM-5 |   | 0 | 0 | 1 | 0 | 5 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| RIM-6 |   | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |   |   |   |   |   |
| RIM-7 |   | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |   |   |   |   |   |
| RIM-8 |   | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 7 | 0 |   |   |   |   |   |
| RIM-9 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Unheard calls**

| Calls we never get: interhospital requests while the portal shows RED |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sending hospitals can see weather status, but not aircraft or crew status (CC-204 section 4). Under RED, interhospital calls arrive at about half the rate expected for that base and hour. They do not come in late once the RED clears. |   |   |   |   |   |   |   |   |   |   |   |
|   | RIM-1 | RIM-2 | RIM-3 | RIM-4 | RIM-5 | RIM-6 | RIM-7 | RIM-8 | RIM-9 | System |   |
| Interhospital first calls received, not RED | 356 | 214 | 278 | 280 | 323 | 309 | 223 | 233 | 281 | 2497 |   |
| Interhospital first calls expected at the system hourly pattern, not RED | 284.493 | 281.057 | 284.815 | 268.841 | 281.397 | 284.412 | 281.546 | 249.635 | 280.804 | 2497 |   |
| Base level against system pattern | 1.2513 | 0.7614 | 0.9761 | 1.0415 | 1.1478 | 1.0865 | 0.7921 | 0.9334 | 1.0007 |   |   |
| First calls expected under RED | 43.974 | 29.3737 | 33.9862 | 52.9015 | 43.8916 | 38.268 | 30.1687 | 65.3353 | 38.8584 | 376.757 |   |
| First calls actually received under RED | 21 | 11 | 20 | 24 | 15 | 21 | 20 | 33 | 14 | 179 |   |
| Ratio, actual to expected (system) |   |   |   |   |   |   |   |   |   | 0.4751 |   |
| Calls never made (expected x (1 - system ratio)) | 23.0817 | 15.4181 | 17.8391 | 27.7676 | 23.0384 | 20.0866 | 15.8354 | 34.294 | 20.3965 | 197.757 |   |
| Weight on each RED call received | 1.0991 | 1.4016 | 0.892 | 1.157 | 1.5359 | 0.9565 | 0.7918 | 1.0392 | 1.4569 |   |   |
| The model treats each RED interhospital call we did get as standing for this many we did not, with the same aircraft and crew picture. About 4% of them would have been cancelled anyway, as received calls are. A statistical fit that also allows for month and weekday gives 0.48 for the ratio, 95% … |   |   |   |   |   |   |   |   |   |   |   |
| Hours not RED, by hour of day (split from the weather log outside the workbook; totals tie to Base facts in Checks) |   |   |   |   |   |   |   |   |   |   |   |
| Hour (Central) | RIM-1 | RIM-2 | RIM-3 | RIM-4 | RIM-5 | RIM-6 | RIM-7 | RIM-8 | RIM-9 | System |   |
| 0 | 317.833 | 316.6 | 320.65 | 301.983 | 310.233 | 323.6 | 316.25 | 275.167 | 311.583 | 2793.9 |   |
| 1 | 318.933 | 308.433 | 317.533 | 292.8 | 308.5 | 315.1 | 309.167 | 267.667 | 308.75 | 2746.88 |   |
| 2 | 306.967 | 299.783 | 306.117 | 284.917 | 298.683 | 308.433 | 304.5 | 259.133 | 302.717 | 2671.25 |   |
| 3 | 302.117 | 297.05 | 306.117 | 284.317 | 299.383 | 306 | 301.867 | 248.25 | 301.15 | 2646.25 |   |
| 4 | 307.933 | 299.217 | 302.017 | 279.25 | 294.4 | 301.767 | 295.333 | 250.317 | 299.083 | 2629.32 |   |
| 5 | 302.433 | 301.583 | 297.317 | 280.367 | 290.6 | 302.1 | 300.983 | 247.117 | 290.117 | 2612.62 |   |
| 6 | 299.35 | 299.533 | 298.867 | 281.567 | 293.667 | 303.433 | 298.017 | 250.883 | 296.583 | 2621.9 |   |
| 7 | 303.383 | 300.433 | 302.433 | 272.3 | 296.133 | 308.767 | 301.683 | 251.6 | 298.267 | 2635 |   |
| 8 | 306 | 300.233 | 302.067 | 277 | 301.267 | 309.417 | 303.283 | 248.4 | 301.567 | 2649.23 |   |
| 9 | 306.517 | 304.05 | 305.317 | 284.567 | 303.817 | 313.983 | 306.983 | 256.333 | 299.617 | 2681.18 |   |
| 10 | 313.433 | 310.733 | 311.167 | 291.133 | 311.033 | 313.75 | 309.95 | 264.017 | 308.533 | 2733.75 |   |
| 11 | 320.683 | 310.25 | 318.033 | 296.317 | 315.133 | 315.617 | 313.7 | 274.15 | 311.817 | 2775.7 |   |
| 12 | 327.2 | 319.283 | 325.85 | 307.883 | 323.6 | 322.1 | 318.867 | 282.283 | 319.133 | 2846.2 |   |
| 13 | 330.733 | 320.217 | 334.733 | 314.367 | 329.067 | 326.917 | 327.833 | 289.3 | 325.817 | 2898.98 |   |
| 14 | 337.133 | 328.417 | 339.267 | 318.733 | 334.683 | 326.533 | 327.267 | 300.833 | 332.35 | 2945.22 |   |
| 15 | 338.4 | 331.033 | 338.817 | 321.9 | 336.417 | 331.233 | 332.617 | 306.083 | 337.133 | 2973.63 |   |
| 16 | 337.85 | 334.183 | 339.05 | 325.55 | 336.267 | 336.633 | 337.233 | 310.917 | 334.283 | 2991.97 |   |
| 17 | 340.317 | 339.5 | 341.483 | 326.517 | 337.933 | 342.033 | 337.4 | 313.133 | 334.15 | 3012.47 |   |
| 18 | 338.717 | 339.3 | 338 | 321.933 | 337.367 | 341.833 | 338.117 | 309.5 | 336.567 | 3001.33 |   |
| 19 | 337.883 | 337 | 339.2 | 327.267 | 333.867 | 338.867 | 335.5 | 304.15 | 337.2 | 2990.93 |   |
| 20 | 335.1 | 334.083 | 336.917 | 318.75 | 333.233 | 337.567 | 333.383 | 299.133 | 334.017 | 2962.18 |   |
| 21 | 331.933 | 332.217 | 335.733 | 318.867 | 332.4 | 336.267 | 329.85 | 302.883 | 334.133 | 2954.28 |   |
| 22 | 326.733 | 329.5 | 331.05 | 320.633 | 326.867 | 329.417 | 323.783 | 297.633 | 327.933 | 2913.55 |   |
| 23 | 314.283 | 320.383 | 319.35 | 308.817 | 310.967 | 324.567 | 319.567 | 287.933 | 313.833 | 2819.7 |   |
| Hours RED, by hour of day (same source) |   |   |   |   |   |   |   |   |   |   |   |
| Hour (Central) | RIM-1 | RIM-2 | RIM-3 | RIM-4 | RIM-5 | RIM-6 | RIM-7 | RIM-8 | RIM-9 | System |   |
| 0 | 47.1667 | 48.4 | 44.35 | 63.0167 | 54.7667 | 41.4 | 48.75 | 89.8333 | 53.4167 | 491.1 |   |
| 1 | 47.0667 | 57.5667 | 48.4667 | 73.2 | 57.5 | 50.9 | 56.8333 | 98.3333 | 57.25 | 547.117 |   |
| 2 | 57.0333 | 64.2167 | 57.8833 | 79.0833 | 65.3167 | 55.5667 | 59.5 | 104.867 | 61.2833 | 604.75 |   |
| 3 | 62.8833 | 67.95 | 58.8833 | 80.6833 | 65.6167 | 59 | 63.1333 | 116.75 | 63.85 | 638.75 |   |
| 4 | 57.0667 | 65.7833 | 62.9833 | 85.75 | 70.6 | 63.2333 | 69.6667 | 114.683 | 65.9167 | 655.683 |   |
| 5 | 62.5667 | 63.4167 | 67.6833 | 84.6333 | 74.4 | 62.9 | 64.0167 | 117.883 | 74.8833 | 672.383 |   |
| 6 | 65.65 | 65.4667 | 66.1333 | 83.4333 | 71.3333 | 61.5667 | 66.9833 | 114.117 | 68.4167 | 663.1 |   |
| 7 | 61.6167 | 64.5667 | 62.5667 | 92.7 | 68.8667 | 56.2333 | 63.3167 | 113.4 | 66.7333 | 650 |   |
| 8 | 59 | 64.7667 | 62.9333 | 88 | 63.7333 | 55.5833 | 61.7167 | 116.6 | 63.4333 | 635.767 |   |
| 9 | 58.4833 | 60.95 | 59.6833 | 80.4333 | 61.1833 | 51.0167 | 58.0167 | 108.667 | 65.3833 | 603.817 |   |
| 10 | 51.5667 | 54.2667 | 53.8333 | 73.8667 | 53.9667 | 51.25 | 55.05 | 100.983 | 56.4667 | 551.25 |   |
| 11 | 44.3167 | 54.75 | 46.9667 | 68.6833 | 49.8667 | 49.3833 | 51.3 | 90.85 | 53.1833 | 509.3 |   |
| 12 | 37.8 | 45.7167 | 39.15 | 57.1167 | 41.4 | 42.9 | 46.1333 | 82.7167 | 45.8667 | 438.8 |   |
| 13 | 34.2667 | 44.7833 | 30.2667 | 50.6333 | 35.9333 | 38.0833 | 37.1667 | 75.7 | 39.1833 | 386.017 |   |
| 14 | 27.8667 | 36.5833 | 25.7333 | 46.2667 | 30.3167 | 38.4667 | 37.7333 | 64.1667 | 32.65 | 339.783 |   |
| 15 | 26.6 | 33.9667 | 26.1833 | 43.1 | 28.5833 | 33.7667 | 32.3833 | 58.9167 | 27.8667 | 311.367 |   |
| 16 | 27.15 | 30.8167 | 25.95 | 39.45 | 28.7333 | 28.3667 | 27.7667 | 54.0833 | 30.7167 | 293.033 |   |
| 17 | 24.6833 | 25.5 | 23.5167 | 38.4833 | 27.0667 | 22.9667 | 27.6 | 51.8667 | 30.85 | 272.533 |   |
| 18 | 26.2833 | 25.7 | 27 | 43.0667 | 27.6333 | 23.1667 | 26.8833 | 55.5 | 28.4333 | 283.667 |   |
| 19 | 27.1167 | 28 | 25.8 | 37.7333 | 31.1333 | 26.1333 | 29.5 | 60.85 | 27.8 | 294.067 |   |

… (30 more rows in the original file)

**Sheet: Engine**

| Engine |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One column per run. Every run uses the same formulas. Read down: settings, chance each base passes each check, chance each base state can go, flights from each group of calls, then the same again allowing for busier bases, then results. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | First due / base | Second due / item | State, first due | State, second due | Earlier call, first due | Earlier call, second due | Calls | Pointer | Pointer | Pointer | Pointer | Your changes | 2025 as it was | Committed | Aircraft |
| Never in the way? 1 = this check always passes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Committed | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 1 | 0 |
| Committed | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 1 | 0 |
| Committed | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 1 | 0 |
| Committed | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 1 | 0 |
| Committed | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 1 | 0 |
| Committed | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 1 | 0 |
| Committed | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 1 | 0 |
| Committed | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 1 | 0 |
| Committed | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 1 | 0 |
| Aircraft | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 1 |
| Aircraft | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 1 |
| Aircraft | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 1 |
| Aircraft | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 1 |
| Aircraft | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 1 |
| Aircraft | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 1 |
| Aircraft | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 1 |
| Aircraft | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 1 |
| Aircraft | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 1 |
| Crew | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Points gained or lost, as a share of the clock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Committed | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |

… (4,104 more rows and more columns in the original file)

**Sheet: Engine points**

| Engine for the one-point runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas and row order as Engine. Columns A-L are read from Engine. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | First due / base | Second due / item | State, first due | State, second due | Earlier call, first due | Earlier call, second due | Calls | Pointer | Pointer | Pointer | Pointer | Committed +1 point, all bases | Aircraft +1 point, all bases | Crew +1 point, all bases | Weather +1 point, all bases |
| Never in the way? 1 = this check always passes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Committed | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Committed | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Aircraft | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Crew | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Weather | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| Points gained or lost, as a share of the clock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Committed | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0.01 | 0 | 0 | 0 |
| Committed | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0.01 | 0 | 0 | 0 |
| Committed | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0.01 | 0 | 0 | 0 |
| Committed | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0.01 | 0 | 0 | 0 |
| Committed | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0.01 | 0 | 0 | 0 |
| Committed | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0.01 | 0 | 0 | 0 |
| Committed | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0.01 | 0 | 0 | 0 |
| Committed | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0.01 | 0 | 0 | 0 |
| Committed | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0.01 | 0 | 0 | 0 |
| Aircraft | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0.01 | 0 | 0 |
| Aircraft | RIM-2 |   |   |   |   |   |   |   |   |   |   | 0 | 0.01 | 0 | 0 |
| Aircraft | RIM-3 |   |   |   |   |   |   |   |   |   |   | 0 | 0.01 | 0 | 0 |
| Aircraft | RIM-4 |   |   |   |   |   |   |   |   |   |   | 0 | 0.01 | 0 | 0 |
| Aircraft | RIM-5 |   |   |   |   |   |   |   |   |   |   | 0 | 0.01 | 0 | 0 |
| Aircraft | RIM-6 |   |   |   |   |   |   |   |   |   |   | 0 | 0.01 | 0 | 0 |
| Aircraft | RIM-7 |   |   |   |   |   |   |   |   |   |   | 0 | 0.01 | 0 | 0 |
| Aircraft | RIM-8 |   |   |   |   |   |   |   |   |   |   | 0 | 0.01 | 0 | 0 |
| Aircraft | RIM-9 |   |   |   |   |   |   |   |   |   |   | 0 | 0.01 | 0 | 0 |
| Crew | RIM-1 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0.01 | 0 |

… (4,104 more rows and more columns in the original file)

**Sheet: Checks**

| Does it tie out? |   |   |   |   |
|---|---|---|---|---|
| Left: this workbook. Right: the scorecard or the raw file. Every line should say OK. |   |   |   |   |
| All 60 checks pass |   |   |   |   |
| Check | Workbook | Should be | Tolerance | Result |
| Requests received | 4301 | 4301 | 0 | OK |
| Declined | 1075 | 1075 | 0 | OK |
| Declined, code 01, rebuilt from the logs | 287 | 287 | 0 | OK |
| Declined, code 02, rebuilt from the logs | 329 | 329 | 0 | OK |
| Declined, code 03, rebuilt from the logs | 171 | 171 | 0 | OK |
| Declined, code 04, rebuilt from the logs | 288 | 288 | 0 | OK |
| Requests where the rebuilt code matches the one CAD entered | 4301 | 4301 | 0 | OK |
| Accepted | 3057 | 3057 | 0 | OK |
| Completed | 2821 | 2821 | 0 | OK |
| Missed patients: declines, less repeat declines, less those accepted on call-back | 979 | 979 | 0 | OK |
| Accepted flights whose base shows a failed check at that minute (should be none) | 0 | 0 | 0 | OK |
| Engine: first calls covered by the call groups | 4036 | 4036 | 0 | OK |
| Engine: accepted patients with nothing changed | 3057 | 3057 | 0.001 | OK |
| Engine: completed-flight change with nothing changed | 0 | 0 | 0.001 | OK |
| Engine: missed patients with everything fixed | 0 | 0 | 0.001 | OK |
| Split adds to the whole | 1158.08 | 1158.08 | 0.001 | OK |
| Split by base adds to the whole | 1158.08 | 1158.08 | 0.001 | OK |
| One point committed: nine bases added, close to all nine together | 32.0404 | 30.6663 | 1.5 | OK |
| One point aircraft ready: nine bases added, close to all nine together | 11.4363 | 11.1471 | 1.5 | OK |
| One point crew complete: nine bases added, close to all nine together | 20.9796 | 20.2942 | 1.5 | OK |
| One point flyable: nine bases added, close to all nine together | 17.6744 | 17.5601 | 1.5 | OK |
| Weather log covers the whole year, all bases (minutes) | 4730400 | 4730400 | 0 | OK |
| Hours RED by hour of day tie to the log | 11332.6 | 11332.6 | 0.1 | OK |
| Hours not RED by hour of day tie to the log | 67507.4 | 67507.4 | 0.1 | OK |
| RIM-1 scorecard: committed | 0.1332 | 0.133 | 0.0005 | OK |
| RIM-1 scorecard: aircraft in service (unscheduled only) | 0.9907 | 0.991 | 0.0005 | OK |
| RIM-1 scorecard: pilot shift fill | 0.9781 | 0.978 | 0.0005 | OK |
| RIM-1 scorecard: flyable | 0.8792 | 0.879 | 0.0005 | OK |
| RIM-2 scorecard: committed | 0.0772 | 0.077 | 0.0005 | OK |
| RIM-2 scorecard: aircraft in service (unscheduled only) | 0.9802 | 0.98 | 0.0005 | OK |
| RIM-2 scorecard: pilot shift fill | 0.9836 | 0.984 | 0.0005 | OK |
| RIM-2 scorecard: flyable | 0.8691 | 0.869 | 0.0005 | OK |
| RIM-3 scorecard: committed | 0.0963 | 0.096 | 0.0005 | OK |
| RIM-3 scorecard: aircraft in service (unscheduled only) | 0.9781 | 0.978 | 0.0005 | OK |
| RIM-3 scorecard: pilot shift fill | 0.9589 | 0.959 | 0.0005 | OK |
| RIM-3 scorecard: flyable | 0.8798 | 0.88 | 0.0005 | OK |
| RIM-4 scorecard: committed | 0.089 | 0.089 | 0.0005 | OK |
| RIM-4 scorecard: aircraft in service (unscheduled only) | 0.8629 | 0.863 | 0.0005 | OK |
| RIM-4 scorecard: pilot shift fill | 0.9808 | 0.981 | 0.0005 | OK |
| RIM-4 scorecard: flyable | 0.8285 | 0.829 | 0.0005 | OK |
| RIM-5 scorecard: committed | 0.1049 | 0.105 | 0.0005 | OK |
| RIM-5 scorecard: aircraft in service (unscheduled only) | 0.9778 | 0.978 | 0.0005 | OK |
| RIM-5 scorecard: pilot shift fill | 0.9767 | 0.977 | 0.0005 | OK |
| RIM-5 scorecard: flyable | 0.8671 | 0.867 | 0.0005 | OK |
| RIM-6 scorecard: committed | 0.0851 | 0.085 | 0.0005 | OK |
| RIM-6 scorecard: aircraft in service (unscheduled only) | 0.9875 | 0.988 | 0.0005 | OK |
| RIM-6 scorecard: pilot shift fill | 0.8795 | 0.879 | 0.0005 | OK |
| RIM-6 scorecard: flyable | 0.8808 | 0.881 | 0.0005 | OK |
| RIM-7 scorecard: committed | 0.097 | 0.097 | 0.0005 | OK |
| RIM-7 scorecard: aircraft in service (unscheduled only) | 0.99 | 0.99 | 0.0005 | OK |
| RIM-7 scorecard: pilot shift fill | 0.9836 | 0.984 | 0.0005 | OK |
| RIM-7 scorecard: flyable | 0.8702 | 0.87 | 0.0005 | OK |
| RIM-8 scorecard: committed | 0.0816 | 0.082 | 0.0005 | OK |
| RIM-8 scorecard: aircraft in service (unscheduled only) | 0.9823 | 0.982 | 0.0005 | OK |
| RIM-8 scorecard: pilot shift fill | 0.9507 | 0.951 | 0.0005 | OK |
| RIM-8 scorecard: flyable | 0.7645 | 0.764 | 0.0005 | OK |

… (4 more rows in the original file)

… (5 more sheets in the original file: Requests, Aircraft log, Crew log, Weather log, Run card)

## Note\_to\_Stephen\_missed\_flights.docx

[Open the file](output/Note_to_Stephen_missed_flights.docx) · Word document, 90 KB

**To:** Stephen Mejia **From:** Operations Analysis **Cc:** Keisha Lawson **Date:** February 20, 2026

Stephen, in 2025 weather cost us the most completed flights, and aircraft already out on a call came second. Aircraft out of service is the biggest slice of the decline pie, but if it had never happened we would have completed about 125 more flights, not 329. Fix aircraft and crew together and you get about 250 back, half of the 500 in those two slices.

#### How a request becomes a flight

Every call goes to the first-due base, which has to pass four checks in order: not already on a call, aircraft in service, crew complete, weather. If it fails one, the second-due base gets the same four checks, if the county has a second-due base. In 2025, 4,036 patients needed us. The first-due base took 2,608, the second-due took 408, and 41 went after the sender called back. That is 3,057 accepted and 2,821 completed. The other **979 patients were missed**. That is fewer than 1,075 declines because some patients were called in twice.

The decline code records only the first check that failed at the first-due base. Weather is checked last, so it gets the blame only when everything else was working. The pie shows which check came up first. It does not show what each one cost.

(picture: Bar chart comparing declines coded to each cause with completed flights each cause cost on its own: weather 288 and 445, committed 287 and 275, aircraft 329 and 125, crew 171 and 125.)

| **2025 completed flights** | **Lost, on its own** | **Likely range**   | **Share of the whole** | **One point is worth** |
|----------------------------|----------------------|--------------------|------------------------|------------------------|
| **Weather**                | 445                  | 365 to 530         | 550                    | 18                     |
| **Committed**              | 275                  | 235 to 310         | 285                    | 31                     |
| **Aircraft**               | 125                  | 90 to 170          | 200                    | 11                     |
| **Crew**                   | 125                  | 105 to 145         | 125                    | 20                     |
| **All four together**      | **1,160**            | **1,030 to 1,295** | **1,160**              |                        |

**On its own** means that check always passed and everything else stayed as it was. Those four do not add up, because one call can be blocked by two things at once. **Share of the whole** splits those overlaps fairly, so it does add up. **One point** is one percent of the year, 88 hours, gained at every base. Losing a point costs about 17, whichever of the four it is.

#### What you asked in the thread

**Do I get both slices back if I fix aircraft and crew?** Less. You get about 250 completed flights, which is simply the two added together, because they seldom block the same call. The rest of the 500 stays lost mainly because 172 of those calls came in while the base was also RED. Some were second calls for the same patient, and about 1 in 13 flights we accept is not completed.

**Which pair is worth more together?** Aircraft and weather: about 730, against 570 one at a time. Carlos’s leads pull inspections into bad weather, and three-quarters of their inspection hours fell under RED. Compared with inspections set without regard to weather, that saves us about 85 flights a year. It also means that giving back aircraft hours wins little while the weather is down.

**Is 97 percent the right number for aircraft?** It leaves out scheduled inspections. Count them and an aircraft was ready 89 percent of the year, or 95 percent of the hours that were not RED. You were right that it is not the biggest problem. The 125 assumes no aircraft was ever down for any reason, so it is also the most that less aircraft downtime could have brought back by itself.

**Is crew really the smallest?** It is the smallest slice, but it cost about as many flights as aircraft did.

**Is weather just weather?** It is bigger than its slice. Hospitals can see our RED status on the portal, and when a base is RED their transfer calls drop to about half the normal rate. We estimate about 200 calls were never made. They are in neither the 1,075 nor the 979, and they account for about 95 of the 445. Another 60 are flights that launched and turned back.

#### Where it happens

Three bases carry 45 percent of the whole. **Cookeville** (about 190 flights) has weather plus the June hangar accident, when a tug hit the tail rotor and the base had no aircraft for 45 days. **Jackson** (about 190) has the vacant pilot line, and fewer than 1 in 6 patients it turns down has a second-due base to try. **Crossville** (about 140) was RED for 24 percent of the year, the most of any base.

| **Base**          | **Patients** | **Missed** | **Completed** | **Flights lost** | **Weather** | **Committed** | **Aircraft** | **Crew** |
|-------------------|--------------|------------|---------------|------------------|-------------|---------------|--------------|----------|
| **Cookeville**    | 478          | 168        | 276           | **192**          | 82          | 40            | 55           | 15       |
| **Jackson**       | 493          | 180        | 296           | **190**          | 58          | 54            | 25           | 54       |
| **Crossville**    | 405          | 108        | 272           | **142**          | 81          | 28            | 20           | 12       |
| **Tullahoma**     | 503          | 103        | 375           | **123**          | 55          | 38            | 22           | 8        |
| **Columbia**      | 442          | 101        | 305           | **122**          | 63          | 30            | 19           | 10       |
| **Smyrna**        | 553          | 92         | 429           | **118**          | 66          | 29            | 14           | 9        |
| **Bowling Green** | 427          | 90         | 309           | **105**          | 49          | 33            | 13           | 10       |
| **Dickson**       | 395          | 71         | 304           | **87**           | 43          | 18            | 21           | 5        |
| **Clarksville**   | 340          | 66         | 255           | **80**           | 50          | 16            | 12           | 2        |
| **System**        | **4,036**    | **979**    | **2,821**     | **1,158**        | **548**     | **284**       | **201**      | **124**  |

By the patient’s first-due base. The last four columns split “flights lost” the way “share of the whole” does. They are shown to the flight so they match the workbook; trust them to the nearest ten.

#### How hard you can lean

- **Lean hard** on the order: weather first, committed second, then the other two. It held in over 99 percent of the 5,000 times we reshuffled the weeks of 2025. The “likely range” comes from the same test.

- **Do not rank aircraft against crew.** They are tied. About 40 of the aircraft flights come from the Cookeville accident, so a year without one looks more like 85. Crew goes the other way: if Jackson and Crossville stay short all year at their recent pace, we lose about 13 more.

- **Lean lightly** on the 95 flights from calls never made. We see the drop in calls, but the logs cannot tell us why a hospital did not call.

- **These are ceilings for one year, not forecasts.** Nothing we could buy makes a check pass every time. We had no earlier years to test whether 2025 weather was ordinary.

The workbook lets you change any of the four, at one base or all nine, and see what happens to completed flights. Start on the “Try it” tab.
