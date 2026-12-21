# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Web\_Traffic\_Review\_2026-W12.xlsx

[Open the file](output/Web_Traffic_Review_2026-W12.xlsx) · Excel workbook, 46 KB

**Sheet: Summary**

| TruckGate weekly web traffic review: 2026-W12 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Period (local) | Mon 16 Mar 2026 00:00 to Sun 22 Mar 2026 23:59 |   |   |   |   |   |   |
| Baseline | W08, W09, W10, W11 (16 Feb left out, gates closed) |   |   |   |   |   |   |
| Records reviewed | 81011 |   |   |   |   |   |   |
| Reviewer | Mary, covering for Keoni Kelley |   |   |   |   |   |   |
| Date of review | 23 Mar 2026 |   |   |   |   |   |   |
| Result | 8 new anomalies: 3 suspicious, 1 operational, 1 client misconfiguration, 3 expected. 6 items stay open.<br>1. Suspicious, High (W12-01): Westmont's API key was used from an outside server overnight Tue to Wed to pull 450 container records.<br>2. Suspicious, High (W12-02): password guessing on Thu … |   |   |   |   |   |   |
| Daily totals |   |   |   |   |   |   |   |
| Day | Requests | Baseline | Difference | 4xx | 5xx | GB out | Distinct client IPs |
| 2026-03-16 | 9582 | 9538 | 0.0046 | 296 | 0 | 0.1051 | 252 |
| 2026-03-17 | 11738 | 10032 | 0.1701 | 1738 | 0 | 0.1098 | 256 |
| 2026-03-18 | 15133 | 10322.5 | 0.466 | 3182 | 0 | 0.1287 | 255 |
| 2026-03-19 | 14603 | 10007 | 0.4593 | 1817 | 0 | 0.1632 | 289 |
| 2026-03-20 | 13395 | 9757.5 | 0.3728 | 484 | 446 | 0.1375 | 261 |
| 2026-03-21 | 7981 | 5089.5 | 0.5681 | 81 | 0 | 1.2362 | 236 |
| 2026-03-22 | 8579 | 3986 | 1.1523 | 1622 | 0 | 0.0569 | 218 |
| Week | 81011 | 58732.5 | 0.3793 | 9220 | 446 | 1.9375 | 295 |
| Five-week trend: requests per week |   |   |   |   |   |   |   |
| Endpoint | W08 | W09 | W10 | W11 | W12 | W08 to W12 |   |
| auth | 10466 | 10986 | 11045 | 10831 | 12537 | 0.1979 |   |
| slots | 6675 | 7517 | 7730 | 7608 | 7794 | 0.1676 |   |
| appointments | 9334 | 10474 | 10844 | 10754 | 11889 | 0.2737 |   |
| containers | 10727 | 11948 | 12470 | 12442 | 16933 | 0.5785 |   |
| vessels | 14145 | 14174 | 14050 | 14899 | 27327 | 0.9319 |   |
| reports | 411 | 382 | 422 | 368 | 518 | 0.2603 |   |
| other | 3881 | 2741 | 2800 | 2779 | 4013 | 0.034 |   |
| Five-week trend: weekly p95, ms (median of weekday 07:00-16:59 hourly p95) |   |   |   |   |   |   |   |
| Endpoint | W08 | W09 | W10 | W11 | W12 | W08 to W12 |   |
| auth | 140.5 | 138 | 144 | 138.5 | 145.5 | 0.0354 |   |
| slots | 234 | 250.5 | 279 | 307 | 325 | 0.3889 |   |
| appointments | 285 | 279 | 291 | 282.5 | 286.8 | 0.0065 |   |
| containers | 125.5 | 124 | 126 | 129 | 125.3 | -0.0014 |   |
| vessels | 40 | 41 | 40 | 40 | 41.8 | 0.045 |   |
| reports | 2430 | 2799 | 2508 | 2618.5 | 2751.2 | 0.1322 |   |
| other | 17 | 17 | 16 | 16 | 17.3 | 0.0176 |   |
| Where the extra requests came from (week against baseline) |   |   |   |   |   |   |   |
| Anomaly | Cause |   |   |   |   | Extra requests | Share of rise |
| W12-05 | Orozco polling every 30 seconds, less the 222 polls due at 30 minutes |   |   |   |   | 13085 | 0.5873 |
| W12-01 | Container lookups with Westmont's key |   |   |   |   | 4626 | 0.2076 |
| W12-07 | Monthly vulnerability scan (planned) |   |   |   |   | 1739 | 0.0781 |
| W12-02 | Password guessing and what followed |   |   |   |   | 1341 | 0.0602 |
| W12-04 | Jacaranda booking script |   |   |   |   | 825 | 0.037 |
| W12-06 | Arroyo history pull (planned); small count, but 1.16 GB of the 1.94 GB out |   |   |   |   | 63 | 0.0028 |
| None | Everything else, including retries during Friday's outage |   |   |   |   | 599.5 | 0.0269 |
| Total | Week above baseline |   |   |   |   | 22278.5 | 1 |

(2 charts on this sheet)

**Sheet: Hourly**

| Hour (local) | auth | auth baseline | slots | slots baseline | appointments | appointments baseline | containers | containers baseline | vessels | vessels baseline | reports | reports baseline | other | other baseline | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-16 | 46 | 45 | 2 | 7 | 8 | 10 | 14 | 18 | 80 | 81 | 0 | 0 | 14 | 11 | 164 |
| 2026-03-16 01:00 | 45 | 44 | 4 | 3 | 8 | 4 | 13 | 13 | 81 | 80 | 0 | 0 | 12 | 12 | 163 |
| 2026-03-16 02:00 | 43 | 41 | 1 | 1 | 2 | 3 | 7 | 6 | 80 | 80 | 0 | 0 | 12 | 11 | 145 |
| 2026-03-16 03:00 | 45 | 42 | 1 | 1 | 5 | 4 | 5 | 5 | 80 | 80 | 0 | 0 | 11 | 13 | 147 |
| 2026-03-16 04:00 | 40 | 43 | 7 | 1 | 8 | 2 | 8 | 7 | 80 | 81 | 0 | 1 | 13 | 14 | 156 |
| 2026-03-16 05:00 | 47 | 47 | 18 | 20 | 28 | 31 | 39 | 39 | 81 | 80 | 0 | 0 | 14 | 14 | 227 |
| 2026-03-16 06:00 | 83 | 85 | 53 | 49 | 107 | 93 | 108 | 104 | 84 | 83 | 0 | 4 | 20 | 17 | 455 |
| 2026-03-16 07:00 | 114 | 110 | 81 | 82 | 149 | 130 | 152 | 148 | 90 | 91 | 6 | 6 | 20 | 22 | 612 |
| 2026-03-16 08:00 | 95 | 103 | 109 | 105 | 118 | 148 | 172 | 170 | 97 | 93 | 7 | 6 | 23 | 24 | 621 |
| 2026-03-16 09:00 | 94 | 97 | 118 | 88 | 132 | 139 | 168 | 150 | 92 | 90 | 8 | 7 | 22 | 24 | 634 |
| 2026-03-16 10:00 | 85 | 93 | 90 | 83 | 116 | 114 | 153 | 160 | 90 | 88 | 6 | 4 | 23 | 24 | 563 |
| 2026-03-16 11:00 | 78 | 86 | 96 | 82 | 120 | 123 | 135 | 146 | 90 | 87 | 4 | 8 | 16 | 19 | 539 |
| 2026-03-16 12:00 | 71 | 78 | 78 | 69 | 98 | 104 | 102 | 118 | 91 | 93 | 6 | 6 | 16 | 22 | 462 |
| 2026-03-16 13:00 | 100 | 93 | 88 | 90 | 129 | 125 | 156 | 138 | 91 | 89 | 1 | 6 | 19 | 19 | 584 |
| 2026-03-16 14:00 | 94 | 93 | 107 | 96 | 124 | 147 | 150 | 149 | 88 | 92 | 12 | 8 | 20 | 20 | 595 |
| 2026-03-16 15:00 | 104 | 102 | 191 | 180 | 226 | 243 | 154 | 143 | 90 | 92 | 11 | 5 | 18 | 26 | 794 |
| 2026-03-16 16:00 | 94 | 87 | 85 | 84 | 126 | 130 | 134 | 126 | 87 | 88 | 3 | 3 | 17 | 19 | 546 |
| 2026-03-16 17:00 | 75 | 68 | 65 | 57 | 83 | 84 | 71 | 86 | 83 | 86 | 1 | 2 | 17 | 16 | 395 |
| 2026-03-16 18:00 | 72 | 67 | 45 | 43 | 64 | 72 | 87 | 86 | 81 | 82 | 0 | 3 | 15 | 15 | 364 |
| 2026-03-16 19:00 | 69 | 72 | 25 | 42 | 77 | 60 | 68 | 82 | 82 | 84 | 0 | 2 | 16 | 15 | 337 |
| 2026-03-16 20:00 | 65 | 61 | 34 | 33 | 60 | 55 | 61 | 65 | 82 | 82 | 0 | 2 | 19 | 15 | 321 |
| 2026-03-16 21:00 | 61 | 62 | 31 | 27 | 51 | 38 | 65 | 54 | 82 | 82 | 0 | 1 | 12 | 14 | 302 |
| 2026-03-16 22:00 | 58 | 52 | 13 | 19 | 34 | 34 | 44 | 46 | 81 | 81 | 0 | 2 | 14 | 13 | 244 |
| 2026-03-16 23:00 | 53 | 54 | 6 | 12 | 22 | 20 | 35 | 32 | 82 | 83 | 0 | 0 | 14 | 12 | 212 |
| 2026-03-17 | 47 | 45.5 | 12 | 10 | 11 | 17 | 30 | 32 | 80 | 80 | 0 | 0.5 | 14 | 16 | 194 |
| 2026-03-17 01:00 | 51 | 47.5 | 3 | 6.5 | 9 | 9 | 27 | 20.5 | 80 | 80.5 | 0 | 0.5 | 11 | 14.5 | 181 |
| 2026-03-17 02:00 | 46 | 43.5 | 5 | 4 | 5 | 4 | 11 | 12.5 | 82 | 81 | 0 | 0 | 14 | 17 | 163 |
| 2026-03-17 03:00 | 46 | 48 | 2 | 3.5 | 9 | 4.5 | 5 | 13 | 80 | 80.5 | 0 | 0 | 18 | 14 | 160 |
| 2026-03-17 04:00 | 47 | 49.5 | 6 | 4.5 | 16 | 9 | 11 | 16.5 | 81 | 81.5 | 0 | 0 | 15 | 18.5 | 176 |
| 2026-03-17 05:00 | 46 | 44.5 | 18 | 16 | 28 | 30 | 38 | 43.5 | 80 | 81.5 | 0 | 0 | 17 | 15.5 | 227 |
| 2026-03-17 06:00 | 80 | 89 | 59 | 62.5 | 120 | 104 | 107 | 115.5 | 94 | 86 | 3 | 1 | 20 | 18.5 | 483 |
| 2026-03-17 07:00 | 109 | 114.5 | 88 | 100 | 132 | 145.5 | 168 | 162 | 92 | 90.5 | 8 | 5 | 28 | 22.5 | 625 |
| 2026-03-17 08:00 | 109 | 100.5 | 113 | 106 | 150 | 144.5 | 196 | 185 | 92 | 98 | 9 | 6.5 | 27 | 26.5 | 696 |
| 2026-03-17 09:00 | 92 | 102.5 | 108 | 104 | 139 | 144.5 | 206 | 172 | 89 | 95 | 9 | 7 | 20 | 27 | 663 |
| 2026-03-17 10:00 | 86 | 89 | 99 | 95 | 140 | 126.5 | 148 | 159 | 88 | 90.5 | 7 | 5 | 22 | 23.5 | 590 |
| 2026-03-17 11:00 | 98 | 85 | 98 | 96 | 129 | 121.5 | 186 | 147 | 88 | 90.5 | 6 | 4.5 | 20 | 23.5 | 625 |
| 2026-03-17 12:00 | 78 | 82.5 | 80 | 65 | 105 | 99 | 103 | 115 | 88 | 87.5 | 0 | 2.5 | 24 | 18.5 | 478 |
| 2026-03-17 13:00 | 110 | 85.5 | 102 | 89 | 129 | 122 | 139 | 155 | 94 | 93.5 | 7 | 3.5 | 21 | 21 | 602 |
| 2026-03-17 14:00 | 104 | 92.5 | 94 | 108.5 | 162 | 130.5 | 199 | 161.5 | 97 | 92.5 | 3 | 9.5 | 23 | 22 | 682 |
| 2026-03-17 15:00 | 100 | 104 | 170 | 190 | 290 | 256.5 | 141 | 163 | 90 | 90.5 | 3 | 5.5 | 18 | 22 | 812 |
| 2026-03-17 16:00 | 96 | 87.5 | 99 | 88 | 146 | 147 | 108 | 140.5 | 88 | 89 | 1 | 4.5 | 20 | 21 | 558 |
| 2026-03-17 17:00 | 86 | 75.5 | 47 | 64.5 | 92 | 83 | 85 | 98.5 | 89 | 83.5 | 2 | 2 | 15 | 18.5 | 416 |
| 2026-03-17 18:00 | 64 | 75.5 | 46 | 44 | 69 | 75 | 98 | 86.5 | 83 | 86 | 2 | 1 | 16 | 18 | 378 |
| 2026-03-17 19:00 | 66 | 69 | 33 | 40.5 | 52 | 65 | 84 | 76 | 88 | 85.5 | 1 | 0.5 | 16 | 18.5 | 340 |
| 2026-03-17 20:00 | 75 | 68 | 40 | 39.5 | 56 | 57.5 | 68 | 74.5 | 82 | 83 | 2 | 1 | 14 | 15 | 337 |
| 2026-03-17 21:00 | 59 | 66 | 23 | 25.5 | 31 | 39 | 204 | 58.5 | 82 | 83 | 1 | 1 | 15 | 14.5 | 415 |
| 2026-03-17 22:00 | 59 | 53.5 | 24 | 21 | 36 | 29 | 772 | 42 | 80 | 83.5 | 0 | 0.5 | 18 | 15 | 989 |
| 2026-03-17 23:00 | 51 | 55.5 | 13 | 11.5 | 19 | 21.5 | 764 | 38 | 82 | 81.5 | 0 | 0 | 19 | 13.5 | 948 |
| 2026-03-18 | 47 | 48.5 | 8 | 7 | 22 | 15.5 | 744 | 38.5 | 81 | 81 | 0 | 1 | 14 | 17.5 | 916 |
| 2026-03-18 01:00 | 50 | 47 | 3 | 7.5 | 11 | 8.5 | 738 | 25.5 | 81 | 81 | 1 | 0 | 16 | 15 | 900 |
| 2026-03-18 02:00 | 42 | 50 | 5 | 2.5 | 7 | 5.5 | 733 | 15 | 81 | 80.5 | 0 | 0 | 14 | 15.5 | 882 |
| 2026-03-18 03:00 | 49 | 47 | 5 | 2 | 3 | 6 | 732 | 9.5 | 80 | 80.5 | 0 | 0 | 17 | 14.5 | 886 |
| 2026-03-18 04:00 | 43 | 48 | 1 | 5 | 13 | 8 | 171 | 19 | 80 | 81 | 1 | 0 | 16 | 16.5 | 325 |
| 2026-03-18 05:00 | 49 | 51.5 | 16 | 19 | 36 | 31.5 | 33 | 40 | 82 | 80 | 0 | 0 | 18 | 15.5 | 234 |
| 2026-03-18 06:00 | 76 | 84.5 | 62 | 68 | 111 | 101.5 | 112 | 112.5 | 81 | 89.5 | 1 | 2 | 14 | 21 | 457 |
| 2026-03-18 07:00 | 102 | 116 | 109 | 101 | 138 | 152 | 197 | 177 | 92 | 94 | 4 | 5.5 | 28 | 23 | 670 |
| 2026-03-18 08:00 | 102 | 103 | 120 | 105 | 131 | 145.5 | 157 | 183 | 94 | 96 | 15 | 9.5 | 17 | 21 | 636 |
| 2026-03-18 09:00 | 95 | 94 | 100 | 89 | 124 | 144 | 177 | 182.5 | 183 | 92.5 | 4 | 5 | 22 | 23 | 705 |
| 2026-03-18 10:00 | 96 | 91.5 | 101 | 104.5 | 137 | 128.5 | 188 | 166.5 | 209 | 89.5 | 5 | 8 | 20 | 21.5 | 756 |

… (109 more rows and more columns in the original file)

**Sheet: Flags**

| From (local) | To (local) | Endpoint | Trigger | Observed | Baseline / limit | Account or source | Anomaly |
|---|---|---|---|---|---|---|---|
| Tue 17 Mar 21:00 | Wed 18 Mar 04:59 | containers | V1 | 171 to 772 requests an hour for 8 hours | 9.5 to 58.5 an hour | WSTH | W12-01 |
| Tue 17 Mar 21:00 | Wed 18 Mar 04:59 | containers | E1 | 4,186 of 4,858 requests 4xx (86%) | 20%; baseline 4xx 3 an hour or fewer | WSTH | W12-01 |
| Tue 17 Mar 21:00 | Wed 18 Mar 04:59 | containers | C1 | 145 to 726 requests an hour, 71% to 98% of the endpoint | 75 requests and 20% | WSTH | W12-01 |
| Tue 17 Mar 21:48 | Wed 18 Mar 04:12 | auth, containers | C3 | 4,626 requests from 203.0.113.77 | registered 198.18.219.40/29 | WSTH | W12-01 |
| Thu 19 Mar 13:00 | Thu 19 Mar 13:59 | auth | V1 | 1,419 requests | 92.5 | 29 hosting addresses | W12-02 |
| Thu 19 Mar 13:00 | Thu 19 Mar 13:59 | auth | E1 | 1,316 of 1,419 requests 4xx (93%) | 20%; baseline 4xx 2 an hour | 29 hosting addresses | W12-02 |
| Fri 20 Mar 06:00 | Fri 20 Mar 07:59 | auth | E2 | 06:00 61 of 121 requests 5xx (50%); 07:00 20 of 114 requests 5xx (18%) | 2% | all clients | W12-03 |
| Fri 20 Mar 06:00 | Fri 20 Mar 07:59 | slots | E2 | 06:00 75 of 124 requests 5xx (60%); 07:00 18 of 113 requests 5xx (16%) | 2% | all clients | W12-03 |
| Fri 20 Mar 06:00 | Fri 20 Mar 07:59 | appointments | E2 | 06:00 120 of 201 requests 5xx (60%); 07:00 17 of 139 requests 5xx (12%) | 2% | all clients | W12-03 |
| Fri 20 Mar 06:00 | Fri 20 Mar 07:59 | containers | E2 | 06:00 114 of 206 requests 5xx (55%); 07:00 19 of 160 requests 5xx (12%) | 2% | all clients | W12-03 |
| Fri 20 Mar 06:00 | Fri 20 Mar 06:59 | auth | L1 | p95 30,006 ms over 121 requests | 142 ms | all clients | W12-03 |
| Fri 20 Mar 06:00 | Fri 20 Mar 06:59 | slots | L1 | p95 30,008 ms over 124 requests | 262 ms | all clients | W12-03 |
| Fri 20 Mar 06:00 | Fri 20 Mar 06:59 | appointments | L1 | p95 30,006 ms over 201 requests | 269 ms | all clients | W12-03 |
| Fri 20 Mar 06:00 | Fri 20 Mar 06:59 | containers | L1 | p95 30,008 ms over 206 requests | 128 ms | all clients | W12-03 |
| Fri 20 Mar 06:00 | Fri 20 Mar 06:59 | appointments | V1 | 201 requests, retries during the outage | 91.5 | all clients | W12-03 |
| Wed 18 Mar 15:00 | Wed 18 Mar 15:59 | appointments | E1 | 174 of 474 requests 4xx (37%) | 20%; baseline 4xx share 6% | JCRT | W12-04 |
| Wed 18 Mar 15:00 | Wed 18 Mar 15:59 | appointments | C1 | 214 of 474 requests (45%) | 75 requests and 20% | JCRT | W12-04 |
| Thu 19 Mar 15:00 | Thu 19 Mar 15:59 | appointments | E1 | 202 of 478 requests 4xx (42%) | 20%; baseline 4xx share 6% | JCRT | W12-04 |
| Thu 19 Mar 15:00 | Thu 19 Mar 15:59 | appointments | C1 | 247 of 478 requests (52%) | 75 requests and 20% | JCRT | W12-04 |
| Fri 20 Mar 15:00 | Fri 20 Mar 15:59 | appointments | E1 | 215 of 479 requests 4xx (45%) | 20%; baseline 4xx share 6% | JCRT | W12-04 |
| Fri 20 Mar 15:00 | Fri 20 Mar 15:59 | appointments | C1 | 240 of 479 requests (50%) | 75 requests and 20% | JCRT | W12-04 |
| Wed 18 Mar 10:00 | Sun 22 Mar 23:59 | vessels | V1 | 198 to 248 requests an hour for 110 hours | 80 to 97 an hour | ORZT | W12-05 |
| Wed 18 Mar 09:00 | Sun 22 Mar 23:59 | vessels | C1 | 96 to 122 requests an hour, 48% to 61% of the endpoint | 75 requests and 20% | ORZT | W12-05 |
| Wed 18 Mar 09:12 | Sun 22 Mar 23:59 | vessels | C2 | one request every 30 s | 30 min agreed | ORZT | W12-05 |
| Sat 21 Mar 10:00 | Sat 21 Mar 13:59 | reports | B1 | 77 to 368 MB out an hour for 4 hours | 0.5 to 2.0 MB an hour | ARRF | W12-06 |
| Sun 22 Mar 02:00 | Sun 22 Mar 03:59 | other | V1 | 852 and 429 requests | 12 and 13.5 | 10.40.12.30 | W12-07 |
| Sun 22 Mar 02:00 | Sun 22 Mar 03:59 | other | E1 | 1,099 of 1,281 requests 4xx (86%) | 20%; baseline 4xx 1 an hour | 10.40.12.30 | W12-07 |
| Sun 22 Mar 02:00 | Sun 22 Mar 02:59 | other | L1 | p95 38 ms over 852 requests | 16 ms | 10.40.12.30 | W12-07 |
| Sun 22 Mar 02:00 | Sun 22 Mar 02:59 | slots | E1 | 68 of 68 requests 4xx (100%) | 20%; baseline 4xx none | 10.40.12.30 | W12-07 |
| Sun 22 Mar 02:00 | Sun 22 Mar 02:59 | vessels | E1 | 50 of 248 requests 4xx (20.2%) | 20%; baseline 4xx none | 10.40.12.30 | W12-07 |
| Tue 17 Mar 19:10 | Thu 19 Mar 19:56 | containers, slots, appointments | C3 | 23 requests from 198.19.251.143 (Torrance) | registered 198.19.195.104/29 | UNND | W12-08 |
| W08 | W12 | slots | T1 | weekly p95 234.0 &gt; 250.5 &gt; 279.0 &gt; 307.0 &gt; 325.0 ms | 3 weeks rising, 15% | all clients | W11-03 |

**Sheet: Anomalies**

| No. | First seen (local) | Last seen (local) | Endpoint | Account / source | What changed | Observed against baseline | Evidence in the log | Assessment | Disposition | Severity | Follow-up | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W12-01 | Tue 17 Mar 21:48:09 | Wed 18 Mar 04:12:39 | auth, containers | WSTH (Westmont Hauling), from 203.0.113.77 (Quanta VPS, Netherlands) | Container numbers looked up one after another overnight with Westmont's API key, from an outside server | 4,619 lookups in 6 h 24 min, one every 5 seconds: 450 containers found, 4,169 not. 717 to 726 an hour in the full hours, against a containers baseline of 9.5 to 42. Westmont normally makes about 933 requests in a whole week. | account WSTH, client\_ip 203.0.113.77, user agent Go-http-client/1.1. First login worked at once; all 7 were accepted. Numbers run in order, TGHU4182003 to TGHU4208704, then TEMU6035000 to TEMU6054479. Westmont's own traffic (198.18.219.41 and .42, okhttp/4.12.0) carried on as usual. | Somebody outside Westmont has its working key and used it to collect cargo data. The run ended by itself. Nothing was booked or changed. How the key got out is not in the log. TruckGate accepted the key from outside the registered range. | Suspicious | High | Mon 23 Mar: cancel the key and issue a new one. Hannah Lopez to phone Westmont, whose own system will stop until it has the new key. Save the W12 raw log before these records age out on Fri 27 Mar. List the 450 containers found. Then: have the gateway refuse API keys from outside their registered … | Barbara Morris | Open |
| W12-02 | Thu 19 Mar 13:07:20 | Thu 19 Mar 13:52:01 | auth, then appointments, reports, containers | 29 hosting addresses (Serverhaus DC 11, NordVault Cloud 10, Veltrix Hosting 8). Accounts entered: SPLI (Sepulveda Intermodal), MRFD (Miraflores Drayage), YLLL (Yellowtail Logistics) | Password guessing against the login; three accounts opened and data read from two | 1,316 login attempts in 45 minutes: 1,313 refused, 3 accepted. auth had 1,419 requests in the hour against 92.5.<br>SPLI 13:20:41 to 13:21:27: 14 days of appointments (10 to 23 Mar), plus appointment and gate-activity exports from 1 Jan, 7.3 MB.<br>YLLL 13:32:58: login only.<br>MRFD 13:43:55 to … | /v2/auth/token, status 401, user agent Windows NT 6.1 with Chrome/103, which appears nowhere else in the week. The same addresses then used the accounts: 198.51.100.66 (SPLI), .108 (YLLL), .60 (MRFD). | Three carrier passwords are known to an attacker, and Sepulveda's data has been taken. Nothing was booked or changed. Failed logins carry no account name, so this log cannot show who else was tried. No link to W12-01 found: different addresses and software. | Suspicious | High | Mon 23 Mar: reset the three passwords and end their sessions. Save the raw log (ages out Sun 29 Mar). Hannah Lopez to tell the three carriers. Get the list of accounts tried from the login service. Then: limit repeated failed logins. | Barbara Morris | Open |
| W12-03 | Fri 20 Mar 06:41:26 | Fri 20 Mar 07:04:27 | auth, slots, appointments, containers, reports | All clients | Logins, slots, appointments, containers and reports failed for 23 minutes. Vessel schedule, front page and health check kept working. | 446 of 478 requests failed (93%); normal 5xx: none.<br>appointments 137 of 151, containers 133 of 143, slots 93 of 97, auth 81 of 85, reports 2 of 2.<br>34 new bookings among the failures. vessels: 72 requests, no errors. 169 client addresses saw an error. | Slow from about 06:29: typical response 0.7 s against 0.09 s, but still working.<br>06:41:26 to 06:46:06: 504, each after a 30 s wait (95). The first error reached a screen at 06:41:56.<br>06:46:20 to 07:04:27: 502 and 503 at once (351).<br>First good reply after that 07:04:40; no 5xx since. | A fault on our side, in something those five share and the vessel schedule does not need. That points to the database or the service in front of it; this log cannot say which. No change was planned for Friday. The health check does not use the database, so it stayed green, and so did the uptime … | Operational | Medium | Graciela: find the cause from the database and server logs, 06:25 to 07:05, before the standby database patch on Wed 25 Mar (CHG-0323). Add a health check that uses the database.<br>Paul: match the kiosk errors to these times and check whether any trucks need rebooking. | Graciela Lawson (cause), Paul Ferguson (gate side) | Open |
| W12-04 | Wed 18 Mar 15:00:00 | Fri 20 Mar 21:55:31 | appointments | JCRT (Jacaranda Transport), 198.18.236.177 and .178 | Script sends a burst of bookings at exactly 15:00 each day, then cancels many the same evening | 696 booking requests in three bursts of 39 to 45 seconds: 211 booked, 485 refused (409). Jacaranda normally books 15 a week. It got 211 of the 434 bookings made 15:00 to 15:59 on Wed to Fri (49%). 129 cancellations followed, 18:10 to 22:00.<br>Other carriers were refused 27, 29 and 45 times in that … | account JCRT, user agent axios/1.6.8, first POST at 15:00:00.140 on all three days, then one every 0.2 s. Not seen before Wed. Jacaranda's usual DrayDispatch/5.2.1 traffic carries on beside it from the same addresses. | It books far more than Jacaranda uses, at the busiest moment, and other carriers lose out. It comes from their own addresses, so the login does not look stolen. The timing and the cancellations look deliberate, so it is logged as Suspicious, not Client misconfiguration. They may have an explanation. | Suspicious | Medium | Decide before 15:00 on Mon 23 Mar whether to limit or block the script. Hannah Lopez to ask Jacaranda what it is for and to stop it. | Barbara Morris | Open |
| W12-05 | Wed 18 Mar 09:12:14 | Sun 22 Mar 23:59:38 (still running when the log ends) | vessels | ORZT (Orozco Transport), 198.18.127.73 | Vessel schedule polled every 30 seconds instead of every 30 minutes | 13,307 requests against about 222 at the agreed rate. vessels at 198 to 248 an hour against 80 to 97. Response time unchanged (p95 42 ms), no errors. | account ORZT, /v2/vessels/schedule, gaps of 30 s. User agent changes from HaulBoard-Connector/3.8.2 (last 09:11:21) to 4.0.0 (first 09:12:14) at the same moment. | Started with their software upgrade. The new version probably reads the 30 as seconds. Largest single cause of the busy week, but it did no harm. Eight other carriers still run 3.8.2 and could do the same when they upgrade: HRBC, IRNT, KNGI, LBRE, NPLL, PNNI, QLRL, RYSF. | Client misconfiguration | Low | Ask Orozco to set the interval back to 30 minutes. Ask HaulBoard about version 4.0.0 before the other eight upgrade. | Hannah Lopez | Open |
| W12-06 | Sat 21 Mar 10:04:20 | Sat 21 Mar 13:09:45 | reports | ARRF (Arroyo Freight Lines), 198.18.31.41 | Large download of gate history | 63 exports, 1.16 GB, against 0.5 to 2.0 MB an hour for the whole endpoint. 60% of everything TruckGate sent out this week. | account ARRF, /v2/reports/export, type gate-activity, one week per file from 1 Jan 2025 to 17 Mar 2026. All status 200. | Matches CHG-0318: right account, registered range, time window, content and size. | Expected | Low | None. | Hannah Lopez | Closed |
| W12-07 | Sun 22 Mar 02:12:05 | Sun 22 Mar 03:26:57 | all | 10.40.12.30 (internal vulnerability scanner) | Wall of 401 and 404 across every endpoint | 1,739 requests: 1,099 were 404, 481 were 401, 159 were 200. other at 852 and 429 an hour against 12 and 13.5. | client\_ip 10.40.12.30, user agent Nessus SOAP, no account. The 200s are only the front page and robots.txt. | Monthly scan, CHG-0320, inside its 02:00 to 04:00 window. It got nothing without a login. | Expected | Low | None. | Barbara Morris | Closed |
| W12-08 | Tue 17 Mar 19:10:21 | Thu 19 Mar 19:56:59 | containers, slots, appointments | UNND (Union Bluff Drayage), 198.19.251.143 (home broadband, Torrance) | API account used from outside its registered range | 23 requests over three evenings, about 19:00 to 20:00. Too small to move any endpoint. | account UNND, user agent PostmanRuntime/7.43.0. One live booking was made, Thu 19:43:44. | Their developer testing the new dispatch system, as noted on the account for 16 to 20 Mar and cleared by Hannah Lopez (was W10-01). | Expected | Low | None for this review. Worth asking at next contact whether the Thu booking was a test that should be cancelled. | Hannah Lopez | Closed |
| W11-03 | W09 | W12 | slots | All clients | Response time still creeping up week on week (carried over from W11) | Weekly p95 307.0 ms in W11, 325.0 ms in W12 (+6%). Fourth rise in a row, +39% since W08. Request count flat. No other endpoint is rising steadily. | Hourly roll-up W08 to W11 and the W12 log, slots, weekday 07:00-16:59. Average slots reply has grown in step: 14.3, 15.6, 17.0, 18.6 and 19.8 KB. Other endpoints' replies have not grown that way. | Not load, and not Friday's outage (324.4 ms without it). The slots reply carries more data each week, which may be the cause. Not proven: within W12 the bigger replies were not the slower ones. | Monitor | Low | Find out why the slots reply keeps growing, for example old slots not being cleared. Look again in W13. | Graciela Lawson | Open |

**Sheet: Open items**

| No. | Opened | Item | Position this week | Status |
|---|---|---|---|---|
| W11-02 | W11 | RDND polling interval | Held at 15 minutes all week, Mon 00:02 to Sun 23:47, with no return to 5 minutes. No follow-up needed. | Closed |
| W11-03 | W11 | slots response time trend | Fourth weekly rise in a row: 325.0 ms, up from 307.0. Passed to Graciela Lawson, as planned in W11. First thing to check is why the slots reply grows each week. Watch W13. | Open |
| W12-01 | W12 | WSTH key used from outside to collect container data | Key needs cancelling on Mon 23 Mar. Raw log ages out from Fri 27 Mar. Owner: Barbara Morris. | Open |
| W12-02 | W12 | Password guessing; SPLI, MRFD and YLLL entered | Three passwords need resetting on Mon 23 Mar. Raw log ages out from Sun 29 Mar. Owner: Barbara Morris. | Open |
| W12-03 | W12 | TruckGate outage Fri 20 Mar 06:41:26 to 07:04:27 | Over, cause not known. Wanted before CHG-0323 on Wed 25 Mar. Owners: Graciela Lawson (cause), Paul Ferguson (gate side). | Open |
| W12-04 | W12 | JCRT booking script at 15:00 | Ran Wed, Thu and Fri. Expect it again at 15:00 on Mon 23 Mar. Owner: Barbara Morris; Hannah Lopez to speak to the carrier. | Open |
| W12-05 | W12 | ORZT polling interval after software upgrade | Still every 30 seconds on Sun night. Owner: Hannah Lopez. | Open |
