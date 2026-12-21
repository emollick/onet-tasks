# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DockLine\_4.2.0\_Load\_Results\_2026-12-08.xlsx

[Open the file](output/DockLine_4.2.0_Load_Results_2026-12-08.xlsx) · Excel workbook, 52 KB

**Sheet: Summary**

| Can DockLine carry Hellgate and Palouse together? |   |   |   |   |   |
|---|---|---|---|---|---|
| DockLine 4.2.0 load run of December 8, 2026, against performance requirements HMF-IS-0417 version 3.0. For Steven Schmidt and Jennifer Padilla, December 17, 2026. |   |   |   |   |   |
| Not yet. Every limit holds at 450 users, but not at 600, the combined peak. |   |   |   |   |   |
| Hellgate alone peaked at 440 users in October, and Palouse adds 160. At 600 users, manifest builds are too slow and too many POD uploads fail. At 750 users, the 25% headroom load, response times and failures both miss. In all, 12 of the 16 requirements are met and 4 are missed. |   |   |   |   |   |
| Result at each load |   |   |   |   |   |
| Users | What the load stands for | Completed per hour | Failed, % | Limits over, of 21\* | All hold? |
| 300 | Lighter than today's peak | 14958 | 0.0802 | 0 | Yes |
| 450 | Close to Hellgate alone (440 at October peak) | 22530 | 0.1064 | 0 | Yes |
| 600 | Combined peak, Hellgate and Palouse | 29832 | 0.2608 | 2 | No |
| 750 | Headroom, 125% of combined peak | 36624 | 2.1795 | 18 | No |
| 900 | Beyond any requirement | 41268 | 8.3178 | 21 | No |
| \* The response time, failure and server limits set for 600 users, counted separately for each transaction type and server. |   |   |   |   |   |
| What was missed |   |   |   |   |   |
| ID | Requirement | At users | Limit | Measured | Over by |
| PR-08 | Trailer manifest build, 95th percentile, ms | 600 | 8000 | 9111 | 0.1389 |
| PR-11 | POD image upload, failed, % | 600 | 1 | 1.9337 | 0.9337 |
| PR-15 | Trailer manifest build, 95th percentile, ms | 750 | 10000 | 15153 | 0.5153 |
| PR-15 | Rate quote, 95th percentile, ms | 750 | 3125 | 3408 | 0.0906 |
| PR-16 | Failed, all transactions together, % | 750 | 1 | 2.1795 | 1.1795 |
| For the server sizes |   |   |   |   |   |
| At 600 users the servers are inside their limits. CPU averages 58% and 56% on the application servers (limit 70%) and 57% on the database (limit 65%). Connections reach 146 (limit 160). So the two misses at 600 do not point to servers that are too small. |   |   |   |   |   |
| At 750 users the database connection pool runs out. It reached 199 of 200, and 122 of the 136 failures were 503 errors, which the application log puts down to waiting for a connection. CPU is high too: 72% on DLAPP01 and 73% on DLDB01. Larger servers alone may not fix this. The run did not test … |   |   |   |   |   |
| For the order of the terminals |   |   |   |   |   |
| The run cannot say how many terminals fit before 600. Nothing between 450 and 600 users was tested, and we have Palouse volume only as one total, not by terminal. Choosing an order needs the peak-hour users at each terminal. |   |   |   |   |   |
| Manifest build and POD upload are the two to watch. They are the only limits broken at 600, so terminals heavy in either matter most. |   |   |   |   |   |
| Since September |   |   |   |   |   |
| The new build is mixed. At 600 users rate quote is 24% faster and now meets its tighter limit. Manifest build is 25% slower: September would have met the 8,000 ms limit. POD upload failures rose from 1 of 365 to 7 of 362. The rest is about the same. |   |   |   |   |   |
| Suggested before February 6 |   |   |   |   |   |
| Find out why manifest build slowed in 4.2 and why POD uploads time out, and look at the connection pool. Then run again at 600 and 750, with steps at 500 and 550 to show how many terminals fit. This was one run, and the two misses at 600 rest on small counts (10 slow builds where 6 are allowed, 7 … |   |   |   |   |   |
| Other sheets: Requirements, How far each holds, Every step, Charts, Dec vs Sept, Notes. |   |   |   |   |   |

**Sheet: Requirements**

| Each requirement in version 3.0: limit, measured, met or not |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| HMF-IS-0417 version 3.0 against DockLine 4.2.0, December 8, 2026. Margin is the distance from the limit as a share of the limit; a minus means missed. |   |   |   |   |   |   |   |   |   |
| ID | Requirement | At users | Limit is | Limit | Measured | Unit | Margin | Met? | Detail |
| PR-01 | Inbound dock scan, 95th percentile | 600 | no more than | 800 | 484 | ms | 0.395 | Yes |   |
| PR-02 | Load-to-trailer scan, 95th percentile | 600 | no more than | 1000 | 613 | ms | 0.387 | Yes |   |
| PR-03 | Shipment tracking lookup, 95th percentile | 600 | no more than | 1500 | 941 | ms | 0.3727 | Yes |   |
| PR-04 | Pickup request entry, 95th percentile | 600 | no more than | 2000 | 1284 | ms | 0.358 | Yes |   |
| PR-05 | Rate quote, 95th percentile | 600 | no more than | 2500 | 2015 | ms | 0.194 | Yes |   |
| PR-06 | Proof-of-delivery image upload, 95th percentile | 600 | no more than | 4000 | 2832 | ms | 0.292 | Yes |   |
| PR-07 | Linehaul dispatch close, 95th percentile | 600 | no more than | 5000 | 3376 | ms | 0.3248 | Yes |   |
| PR-08 | Trailer manifest build, 95th percentile | 600 | no more than | 8000 | 9111 | ms | -0.1389 | No | 10 of 123 builds took longer than 8,000 ms; the limit allows 6. |
| PR-09 | Completed successfully, all types together | 600 | at least | 28800 | 29832 | per hour | 0.0358 | Yes |   |
| PR-10 | Failed, all types together | 600 | no more than | 0.5 | 0.2608 | % | 0.4784 | Yes | 13 of 4,985 failed. |
| PR-11 | Failed, each type on its own (highest shown) | 600 | no more than | 1 | 1.9337 | % | -0.9337 | No | POD upload: 7 of 362 failed, each timing out after 30 seconds; the limit allows 3. The other seven types meet it. |
| PR-12 | Average CPU, each application server (higher shown) | 600 | no more than | 70 | 58.3 | % | 0.1671 | Yes | DLAPP01 58.3%, DLAPP02 56.3%. |
| PR-13 | Average CPU, database server DLDB01 | 600 | no more than | 65 | 57.2 | % | 0.12 | Yes |   |
| PR-14 | Database connections in use, highest | 600 | no more than | 160 | 146 | connections | 0.0875 | Yes | The pool allows 200. |
| PR-15 | 95th percentile, each transaction (highest shown) | 750 | no more than | 1.25 | 1.8941 | times 600 limit | -0.5153 | No | Manifest build and rate quote are over; the other six meet it. See the table below. |
| PR-16 | Failed, all types together | 750 | no more than | 1 | 2.1795 | % | -1.1795 | No | 136 of 6,240 failed; 122 were 503s. |
|   | Requirements met |   |   |   |   |   |   | 12 of 16 |   |
| PR-11 and PR-15, transaction by transaction |   |   |   |   |   |   |   |   |   |
|   | Transaction | Failed % at 600 | PR-11 limit, % | p95 at 750, ms | PR-15 limit, ms | PR-11 met? | Times 600 limit | PR-15 met? |   |
|   | Inbound dock scan | 0.1603 | 1 | 896 | 1000 | Yes | 1.12 | Yes |   |
|   | Load-to-trailer scan | 0.1386 | 1 | 1094 | 1250 | Yes | 1.094 | Yes |   |
|   | Shipment tracking lookup | 0.1357 | 1 | 1581 | 1875 | Yes | 1.054 | Yes |   |
|   | Pickup request entry | 0 | 1 | 1915 | 2500 | Yes | 0.9575 | Yes |   |
|   | Rate quote | 0 | 1 | 3408 | 3125 | Yes | 1.3632 | No |   |
|   | Proof-of-delivery image upload | 1.9337 | 1 | 3882 | 5000 | No | 0.9705 | Yes |   |
|   | Linehaul dispatch close | 0 | 1 | 5815 | 6250 | Yes | 1.163 | Yes |   |
|   | Trailer manifest build | 0 | 1 | 15153 | 10000 | Yes | 1.8941 | No |   |

**Sheet: How far each holds**

| How far up the load each limit holds |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Measured value at each step against the version 3.0 limit. Shaded red = over the limit. |   |   |   |   |   |   |   |   |   |   |
| ID | Limit on | Limit | Unit | 300 | 450 | 600 | 750 | 900 | Holds up to, users | First step over, users |
| Limits set for the combined peak (sections 3 and 4) |   |   |   |   |   |   |   |   |   |   |
| PR-01 | Inbound dock scan, 95th percentile | 800 | ms | 310 | 362 | 484 | 896 | 1932 | 600 | 750 |
| PR-02 | Load-to-trailer scan, 95th percentile | 1000 | ms | 383 | 448 | 613 | 1094 | 2325 | 600 | 750 |
| PR-03 | Shipment tracking lookup, 95th percentile | 1500 | ms | 613 | 705 | 941 | 1581 | 3140 | 600 | 750 |
| PR-04 | Pickup request entry, 95th percentile | 2000 | ms | 939 | 997 | 1284 | 1915 | 3571 | 750 | 900 |
| PR-05 | Rate quote, 95th percentile | 2500 | ms | 1266 | 1473 | 2015 | 3408 | 6850 | 600 | 750 |
| PR-06 | Proof-of-delivery image upload, 95th percentile | 4000 | ms | 2081 | 2298 | 2832 | 3882 | 6686 | 750 | 900 |
| PR-07 | Linehaul dispatch close, 95th percentile | 5000 | ms | 2224 | 2508 | 3376 | 5815 | 11520 | 600 | 750 |
| PR-08 | Trailer manifest build, 95th percentile | 8000 | ms | 5249 | 6338 | 9111 | 15153 | 25588 | 450 | 600 |
| PR-10 | Failed, all types together | 0.5 | % | 0.0802 | 0.1064 | 0.2608 | 2.1795 | 8.3178 | 600 | 750 |
| PR-11 | Failed, inbound dock scan | 1 | % | 0.1073 | 0.1419 | 0.1603 | 1.6095 | 7.285 | 600 | 750 |
| PR-11 | Failed, load-to-trailer scan | 1 | % | 0 | 0 | 0.1386 | 1.6986 | 7.4771 | 600 | 750 |
| PR-11 | Failed, shipment tracking lookup | 1 | % | 0 | 0.1815 | 0.1357 | 2.1229 | 8.3485 | 600 | 750 |
| PR-11 | Failed, pickup request entry | 1 | % | 0 | 0 | 0 | 2.0619 | 8.1897 | 600 | 750 |
| PR-11 | Failed, rate quote | 1 | % | 0 | 0 | 0 | 3.4884 | 9.9359 | 600 | 750 |
| PR-11 | Failed, proof-of-delivery image upload | 1 | % | 0.5464 | 0.3597 | 1.9337 | 5.3333 | 12.9562 | 450 | 600 |
| PR-11 | Failed, linehaul dispatch close | 1 | % | 0 | 0 | 0 | 2.9412 | 11.2903 | 600 | 750 |
| PR-11 | Failed, trailer manifest build | 1 | % | 0 | 0 | 0 | 5.1613 | 15.2632 | 600 | 750 |
| PR-12 | Average CPU, DLAPP01 | 70 | % | 30 | 43.6 | 58.3 | 72.1 | 82.9 | 600 | 750 |
| PR-12 | Average CPU, DLAPP02 | 70 | % | 28.9 | 42.2 | 56.3 | 69 | 80.8 | 750 | 900 |
| PR-13 | Average CPU, DLDB01 | 65 | % | 29.1 | 43.2 | 57.2 | 72.7 | 81.8 | 600 | 750 |
| PR-14 | Database connections, highest | 160 | connections | 71 | 104 | 146 | 199 | 200 | 600 | 750 |
|   | Limits over, of 21 |   |   | 0 | 0 | 2 | 18 | 21 |   |   |
|   | All of them hold at once up to |   |   |   |   |   |   |   | 450 |   |
| Headroom limits (section 5), which the document applies at 750 users only |   |   |   |   |   |   |   |   |   |   |
| PR-15 | Inbound dock scan, 95th percentile | 1000 | ms | 310 | 362 | 484 | 896 | 1932 | 750 | 900 |
| PR-15 | Load-to-trailer scan, 95th percentile | 1250 | ms | 383 | 448 | 613 | 1094 | 2325 | 750 | 900 |
| PR-15 | Shipment tracking lookup, 95th percentile | 1875 | ms | 613 | 705 | 941 | 1581 | 3140 | 750 | 900 |
| PR-15 | Pickup request entry, 95th percentile | 2500 | ms | 939 | 997 | 1284 | 1915 | 3571 | 750 | 900 |
| PR-15 | Rate quote, 95th percentile | 3125 | ms | 1266 | 1473 | 2015 | 3408 | 6850 | 600 | 750 |
| PR-15 | Proof-of-delivery image upload, 95th percentile | 5000 | ms | 2081 | 2298 | 2832 | 3882 | 6686 | 750 | 900 |
| PR-15 | Linehaul dispatch close, 95th percentile | 6250 | ms | 2224 | 2508 | 3376 | 5815 | 11520 | 750 | 900 |
| PR-15 | Trailer manifest build, 95th percentile | 10000 | ms | 5249 | 6338 | 9111 | 15153 | 25588 | 600 | 750 |
| PR-16 | Failed, all types together | 1 | % | 0.0802 | 0.1064 | 0.2608 | 2.1795 | 8.3178 | 600 | 750 |
| PR-09 (at least 28,800 completed per hour) is left out: it is a volume to reach, not a limit load can break. Volume passes it at 600 users (29,832). |   |   |   |   |   |   |   |   |   |   |
| Nothing between steps was tested. "Holds up to 450" means it held at 450 and was over at 600; the exact point in between is not known. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Every step**

| Figures at every step, 300 to 900 users |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| DockLine 4.2.0, December 8, 2026. Ten minutes measured at each step. Shaded red = over the limit in the last column. |   |   |   |   |   |   |
| Users | 300 | 450 | 600 | 750 | 900 | Version 3.0 limit (at 600) |
| All transactions together |   |   |   |   |   |   |
| Transactions started | 2495 | 3759 | 4985 | 6240 | 7502 |   |
| Failed | 2 | 4 | 13 | 136 | 624 |   |
| Failed, % | 0.0802 | 0.1064 | 0.2608 | 2.1795 | 8.3178 | 0.5 |
| Completed per hour | 14958 | 22530 | 29832 | 36624 | 41268 | at least 28,800 |
| Servers |   |   |   |   |   |   |
| DLAPP01 average CPU, % | 30 | 43.6 | 58.3 | 72.1 | 82.9 | 70 |
| DLAPP02 average CPU, % | 28.9 | 42.2 | 56.3 | 69 | 80.8 | 70 |
| DLDB01 average CPU, % | 29.1 | 43.2 | 57.2 | 72.7 | 81.8 | 65 |
| Database connections, highest | 71 | 104 | 146 | 199 | 200 | 160 |
| Database connections, average | 63.7 | 98.4 | 140.2 | 192.9 | 199.2 |   |
| DLAPP01 highest CPU reading, % | 35 | 49.6 | 64.8 | 75.8 | 86.8 |   |
| DLAPP02 highest CPU reading, % | 36.3 | 47.7 | 59.2 | 73.7 | 86.2 |   |
| DLDB01 highest CPU reading, % | 34 | 48.1 | 64.6 | 77 | 87.4 |   |
| 95th percentile response time, ms | Successful transactions only |   |   |   |   |   |
| Inbound dock scan | 310 | 362 | 484 | 896 | 1932 | 800 |
| Load-to-trailer scan | 383 | 448 | 613 | 1094 | 2325 | 1000 |
| Shipment tracking lookup | 613 | 705 | 941 | 1581 | 3140 | 1500 |
| Pickup request entry | 939 | 997 | 1284 | 1915 | 3571 | 2000 |
| Rate quote | 1266 | 1473 | 2015 | 3408 | 6850 | 2500 |
| Proof-of-delivery image upload | 2081 | 2298 | 2832 | 3882 | 6686 | 4000 |
| Linehaul dispatch close | 2224 | 2508 | 3376 | 5815 | 11520 | 5000 |
| Trailer manifest build | 5249 | 6338 | 9111 | 15153 | 25588 | 8000 |
| Failed, % of each type |   |   |   |   |   |   |
| Inbound dock scan | 0.1073 | 0.1419 | 0.1603 | 1.6095 | 7.285 | 1 |
| Load-to-trailer scan | 0 | 0 | 0.1386 | 1.6986 | 7.4771 | 1 |
| Shipment tracking lookup | 0 | 0.1815 | 0.1357 | 2.1229 | 8.3485 | 1 |
| Pickup request entry | 0 | 0 | 0 | 2.0619 | 8.1897 | 1 |
| Rate quote | 0 | 0 | 0 | 3.4884 | 9.9359 | 1 |
| Proof-of-delivery image upload | 0.5464 | 0.3597 | 1.9337 | 5.3333 | 12.9562 | 1 |
| Linehaul dispatch close | 0 | 0 | 0 | 2.9412 | 11.2903 | 1 |
| Trailer manifest build | 0 | 0 | 0 | 5.1613 | 15.2632 | 1 |
| Failed, count |   |   |   |   |   |   |
| Inbound dock scan | 1 | 2 | 3 | 38 | 205 |   |
| Load-to-trailer scan | 0 | 0 | 2 | 31 | 163 |   |
| Shipment tracking lookup | 0 | 1 | 1 | 19 | 92 |   |
| Pickup request entry | 0 | 0 | 0 | 4 | 19 |   |
| Rate quote | 0 | 0 | 0 | 9 | 31 |   |
| Proof-of-delivery image upload | 1 | 1 | 7 | 24 | 71 |   |
| Linehaul dispatch close | 0 | 0 | 0 | 3 | 14 |   |
| Trailer manifest build | 0 | 0 | 0 | 8 | 29 |   |
| What the failures were, count | Counted from the raw .jtl file; response codes are not kept in the database |   |   |   |   |   |
| 503, about 5 seconds each | 0 | 0 | 0 | 122 | 587 |   |
| 504 after 30 seconds, all POD upload | 1 | 1 | 7 | 14 | 37 |   |
| 500, server error | 1 | 3 | 6 | 0 | 0 |   |
| Transactions started |   |   |   |   |   |   |
| Inbound dock scan | 932 | 1409 | 1871 | 2361 | 2814 |   |
| Load-to-trailer scan | 728 | 1091 | 1443 | 1825 | 2180 |   |
| Shipment tracking lookup | 367 | 551 | 737 | 895 | 1102 |   |
| Pickup request entry | 77 | 122 | 158 | 194 | 232 |   |
| Rate quote | 104 | 155 | 207 | 258 | 312 |   |
| Proof-of-delivery image upload | 183 | 278 | 362 | 450 | 548 |   |
| Linehaul dispatch close | 42 | 62 | 84 | 102 | 124 |   |
| Trailer manifest build | 62 | 91 | 123 | 155 | 190 |   |
| Completed per hour | Last column: section 2 of version 3.0, at 600 users |   |   |   |   | Combined peak hour |
| Inbound dock scan | 5586 | 8442 | 11208 | 13938 | 15654 | 10800 |
| Load-to-trailer scan | 4368 | 6546 | 8646 | 10764 | 12102 | 8400 |

… (51 more rows in the original file)

**Sheet: Charts**

| Where things bend |   |   |   |   |   |
|---|---|---|---|---|---|
| DockLine 4.2.0, December 8, 2026. The figures plotted are in the tables at the bottom of this sheet. |   |   |   |   |   |
| Figures plotted |   |   |   |   |   |
| 95th percentile as % of limit | 300 | 450 | 600 | 750 | 900 |
| Inbound dock scan | 0.3875 | 0.4525 | 0.605 | 1.12 | 2.415 |
| Load-to-trailer scan | 0.383 | 0.448 | 0.613 | 1.094 | 2.325 |
| Shipment tracking lookup | 0.4087 | 0.47 | 0.6273 | 1.054 | 2.0933 |
| Pickup request entry | 0.4695 | 0.4985 | 0.642 | 0.9575 | 1.7855 |
| Rate quote | 0.5064 | 0.5892 | 0.806 | 1.3632 | 2.74 |
| Proof-of-delivery image upload | 0.5202 | 0.5745 | 0.708 | 0.9705 | 1.6715 |
| Linehaul dispatch close | 0.4448 | 0.5016 | 0.6752 | 1.163 | 2.304 |
| Trailer manifest build | 0.6561 | 0.7923 | 1.1389 | 1.8941 | 3.1985 |
| Limit | 1 | 1 | 1 | 1 | 1 |
| Failed, % | 300 | 450 | 600 | 750 | 900 |
| All transactions together | 0.0802 | 0.1064 | 0.2608 | 2.1795 | 8.3178 |
| POD image upload | 0.5464 | 0.3597 | 1.9337 | 5.3333 | 12.9562 |
| Limit, all together (PR-10) | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| Limit, each type (PR-11) | 1 | 1 | 1 | 1 | 1 |
| Database connections | 300 | 450 | 600 | 750 | 900 |
| Highest in use | 71 | 104 | 146 | 199 | 200 |
| Limit (PR-14) | 160 | 160 | 160 | 160 | 160 |
| Pool size | 200 | 200 | 200 | 200 | 200 |

(3 charts on this sheet)

**Sheet: Dec vs Sept**

| December (4.2.0) against September (4.1.0) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| At 300, 450 and 600 users, the loads both runs covered. Matched on users, not step number. |   |   |   |   |   |   |   |   |   |   |
| •  Rate quote is faster: 95th percentile down 18% to 24%. At 600 users it went from 2,646 ms, which would miss the new 2,500 ms limit, to 2,015 ms. |   |   |   |   |   |   |   |   |   |   |
| •  Manifest build is slower: 95th percentile up 10% to 25%. At 600 users it went from 7,269 ms, inside the 8,000 ms limit, to 9,111 ms, over it. |   |   |   |   |   |   |   |   |   |   |
| •  POD upload failed more at 600 users: 7 of 362 in December, 1 of 365 in September. Its response times did not change. |   |   |   |   |   |   |   |   |   |   |
| •  Every other 95th percentile is within about 5% of September, and the servers are within 5 connections and 3 points of CPU. |   |   |   |   |   |   |   |   |   |   |
| 95th percentile response time, ms |   |   |   |   |   |   |   |   |   |   |
|   | 300 users |   |   | 450 users |   |   | 600 users |   |   |   |
| Transaction | Sept | Dec | Change | Sept | Dec | Change | Sept | Dec | Change | v3.0 limit |
| Inbound dock scan | 314 | 310 | -0.01 | 365 | 362 | -0.01 | 495 | 484 | -0.02 | 800 |
| Load-to-trailer scan | 385 | 383 | -0.01 | 452 | 448 | -0.01 | 625 | 613 | -0.02 | 1000 |
| Shipment tracking lookup | 620 | 613 | -0.01 | 713 | 705 | -0.01 | 953 | 941 | -0.01 | 1500 |
| Pickup request entry | 922 | 939 | 0.02 | 1052 | 997 | -0.05 | 1298 | 1284 | -0.01 | 2000 |
| Rate quote | 1552 | 1266 | -0.18 | 1950 | 1473 | -0.24 | 2646 | 2015 | -0.24 | 2500 |
| Proof-of-delivery image upload | 2075 | 2081 | 0 | 2315 | 2298 | -0.01 | 2845 | 2832 | -0 | 4000 |
| Linehaul dispatch close | 2170 | 2224 | 0.02 | 2565 | 2508 | -0.02 | 3315 | 3376 | 0.02 | 5000 |
| Trailer manifest build | 4562 | 5249 | 0.15 | 5773 | 6338 | 0.1 | 7269 | 9111 | 0.25 | 8000 |
| Shaded where the change is 10% or more: red slower, green faster. |   |   |   |   |   |   |   |   |   |   |
| Average response time, ms |   |   |   |   |   |   |   |   |   |   |
|   | 300 users |   |   | 450 users |   |   | 600 users |   |   |   |
| Transaction | Sept | Dec | Change | Sept | Dec | Change | Sept | Dec | Change |   |
| Inbound dock scan | 166 | 163 | -0.02 | 193 | 191 | -0.01 | 261 | 255 | -0.02 |   |
| Load-to-trailer scan | 204 | 202 | -0.01 | 239 | 237 | -0.01 | 329 | 324 | -0.02 |   |
| Shipment tracking lookup | 313 | 309 | -0.01 | 354 | 350 | -0.01 | 473 | 467 | -0.01 |   |
| Pickup request entry | 499 | 496 | -0.01 | 557 | 552 | -0.01 | 706 | 690 | -0.02 |   |
| Rate quote | 789 | 640 | -0.19 | 948 | 734 | -0.23 | 1312 | 1013 | -0.23 |   |
| Proof-of-delivery image upload | 1179 | 1187 | 0.01 | 1290 | 1283 | -0.01 | 1604 | 1591 | -0.01 |   |
| Linehaul dispatch close | 1273 | 1244 | -0.02 | 1454 | 1413 | -0.03 | 1869 | 1849 | -0.01 |   |
| Trailer manifest build | 2438 | 2608 | 0.07 | 2784 | 3141 | 0.13 | 3672 | 4596 | 0.25 |   |
| Failed, % |   |   |   |   |   |   |   |   |   |   |
|   | 300 users |   |   | 450 users |   |   | 600 users |   |   |   |
| Transaction | Sept | Dec | Points | Sept | Dec | Points | Sept | Dec | Points | v3.0 limit |
| Inbound dock scan | 0.1065 | 0.1073 | 0 | 0.0711 | 0.1419 | 0.07 | 0.1599 | 0.1603 | 0 | 1 |
| Load-to-trailer scan | 0 | 0 | 0 | 0.0915 | 0 | -0.09 | 0.1374 | 0.1386 | 0 | 1 |
| Shipment tracking lookup | 0 | 0 | 0 | 0.1828 | 0.1815 | 0 | 0.137 | 0.1357 | 0 | 1 |
| Pickup request entry | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Rate quote | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Proof-of-delivery image upload | 0 | 0.5464 | 0.55 | 0.3676 | 0.3597 | -0.01 | 0.274 | 1.9337 | 1.66 | 1 |
| Linehaul dispatch close | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Trailer manifest build | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| All transactions together | 0.0399 | 0.0802 | 0.04 | 0.1067 | 0.1064 | 0 | 0.1401 | 0.2608 | 0.12 | 0.5 |
| Failed, count |   |   |   |   |   |   |   |   |   |   |
|   | 300 users |   |   | 450 users |   |   | 600 users |   |   |   |
| Transaction | Sept | Dec | More or fewer | Sept | Dec | More or fewer | Sept | Dec | More or fewer |   |
| Inbound dock scan | 1 | 1 | 0 | 1 | 2 | 1 | 3 | 3 | 0 |   |
| Load-to-trailer scan | 0 | 0 | 0 | 1 | 0 | -1 | 2 | 2 | 0 |   |
| Shipment tracking lookup | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |   |
| Pickup request entry | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Rate quote | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Proof-of-delivery image upload | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 7 | 6 |   |
| Linehaul dispatch close | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Trailer manifest build | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| All transactions together | 1 | 2 | 1 | 4 | 4 | 0 | 7 | 13 | 6 |   |
| Volume and servers |   |   |   |   |   |   |   |   |   |   |
|   | 300 users |   |   | 450 users |   |   | 600 users |   |   |   |
| Measure | Sept | Dec | Change | Sept | Dec | Change | Sept | Dec | Change | v3.0 limit |
| Completed per hour | 15024 | 14958 | -66 | 22470 | 22530 | 60 | 29946 | 29832 | -114 | min. 28,800 |
| DLAPP01 average CPU, % | 30.9 | 30 | -0.9 | 44.8 | 43.6 | -1.2 | 59.2 | 58.3 | -0.9 | 70 |
| DLAPP02 average CPU, % | 30.1 | 28.9 | -1.2 | 43.3 | 42.2 | -1.1 | 57.9 | 56.3 | -1.6 | 70 |
| DLDB01 average CPU, % | 28 | 29.1 | 1.1 | 41.4 | 43.2 | 1.8 | 54.7 | 57.2 | 2.5 | 65 |

… (2 more rows in the original file)

**Sheet: Notes**

| How the figures were worked out |   |
|---|---|
| The run | DockLine 4.2.0 in PERF, which has the same server sizes as production. Run by Tuan Green on Tuesday, December 8, 2026, 13:00 to 14:02 Mountain time. Each user does one transaction about every 72 seconds. |
| What is counted | Transactions that started inside the hold period of each step. Ramp-up is out. Sign-in and token refresh calls are out. Response times use successful transactions only; failed ones count in the failed %. |
| Percentiles | Nearest rank: the times are sorted and the value at position 95% of the count, rounded up, is taken. |
| Two minutes left out at 450 | 13:18 to 13:20. One load generator (LG2) lost its network connection because of a lab switch port, not DockLine. The step was held two minutes longer, so it still has ten measured minutes. 738 transactions started in those two minutes, 210 of which failed for this reason. |
| Met or not met | Compared before rounding. Failed % is calculated here from the counts. CPU averages are kept to one decimal in the database; none is close enough to a limit for that to change a result. |
| Limits at other loads | Version 3.0 sets its section 3 and 4 limits at 600 users. "How far each holds" applies the same limits at every step, as requested. The looser headroom limits are shown separately because they apply only at 750. |
| Grouped limits | PR-11 and PR-15 cover each transaction on its own, and PR-12 each application server. One over is a miss. The Requirements sheet shows the worst one and lists the rest below. |
| Small counts | Some types are few in ten minutes. At 600 users there were 123 manifest builds and 362 POD uploads, so one or two slow or failed ones move the figure. Both are misses as measured; a repeat run would show how steady they are. |
| Manifest build at 600 | The 95th percentile of 123 builds is the 117th, so 6 can take longer than the limit. 10 did. |
| POD upload timeouts | The run log mentions a few at 13:34. In the results file they are spread through the 600-user hold, from 13:29 to 13:36, and there was one each at 300 and 450. They began before the 503s did (13:38). |
| 503 errors | The application log, as quoted in the run log, says "Timeout waiting for connection from pool". The pool allows 200 connections. |
| September | Run R-2026-09, build 4.1.0, September 15, 2026, as already stored in perf\_results.db. It was not recalculated from its raw file. |
| Sources | perf\_results.db (runs R-2026-09 and R-2026-12, requirements 3.0); dockline\_load\_2026-12-08.jtl; perfmon\_2026-12-08.csv; run\_log\_2026-12-08.txt; HMF-IS-0417 version 3.0, approved November 19, 2026. |

**Sheet: Data results**

| Step results copied from perf\_results.db (step\_result with run\_step.virtual\_users) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| September (R-2026-09) and December (R-2026-12) only. The other sheets calculate from these rows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| run\_id | virtual\_users | step\_no | txn\_code | samples | errors | error\_pct | avg\_ms | p50\_ms | p90\_ms | p95\_ms | p99\_ms | max\_ms | per\_hour |
| R-2026-12 | 300 | 1 | SCAN\_IN | 932 | 1 | 0.11 | 163 | 148 | 263 | 310 | 421 | 653 | 5586 |
| R-2026-12 | 300 | 1 | LOAD\_TRL | 728 | 0 | 0 | 202 | 182 | 324 | 383 | 517 | 826 | 4368 |
| R-2026-12 | 300 | 1 | TRACK | 367 | 0 | 0 | 309 | 272 | 515 | 613 | 902 | 1679 | 2202 |
| R-2026-12 | 300 | 1 | PICKUP | 77 | 0 | 0 | 496 | 452 | 787 | 939 | 1360 | 1360 | 462 |
| R-2026-12 | 300 | 1 | RATE | 104 | 0 | 0 | 640 | 560 | 1059 | 1266 | 1646 | 2125 | 624 |
| R-2026-12 | 300 | 1 | POD | 183 | 1 | 0.55 | 1187 | 1089 | 1824 | 2081 | 2963 | 3783 | 1092 |
| R-2026-12 | 300 | 1 | DISPATCH | 42 | 0 | 0 | 1244 | 1140 | 1951 | 2224 | 2743 | 2743 | 252 |
| R-2026-12 | 300 | 1 | MANIFEST | 62 | 0 | 0 | 2608 | 2282 | 4230 | 5249 | 8420 | 8420 | 372 |
| R-2026-12 | 450 | 2 | SCAN\_IN | 1409 | 2 | 0.14 | 191 | 173 | 308 | 362 | 490 | 750 | 8442 |
| R-2026-12 | 450 | 2 | LOAD\_TRL | 1091 | 0 | 0 | 237 | 214 | 380 | 448 | 612 | 1139 | 6546 |
| R-2026-12 | 450 | 2 | TRACK | 551 | 1 | 0.18 | 350 | 309 | 585 | 705 | 994 | 1402 | 3300 |
| R-2026-12 | 450 | 2 | PICKUP | 122 | 0 | 0 | 552 | 505 | 860 | 997 | 1324 | 1516 | 732 |
| R-2026-12 | 450 | 2 | RATE | 155 | 0 | 0 | 734 | 647 | 1222 | 1473 | 2139 | 2639 | 930 |
| R-2026-12 | 450 | 2 | POD | 278 | 1 | 0.36 | 1283 | 1185 | 1993 | 2298 | 3002 | 3508 | 1662 |
| R-2026-12 | 450 | 2 | DISPATCH | 62 | 0 | 0 | 1413 | 1291 | 2162 | 2508 | 3280 | 3280 | 372 |
| R-2026-12 | 450 | 2 | MANIFEST | 91 | 0 | 0 | 3141 | 2760 | 5241 | 6338 | 9726 | 9726 | 546 |
| R-2026-12 | 600 | 3 | SCAN\_IN | 1871 | 3 | 0.16 | 255 | 231 | 412 | 484 | 659 | 1067 | 11208 |
| R-2026-12 | 600 | 3 | LOAD\_TRL | 1443 | 2 | 0.14 | 324 | 293 | 521 | 613 | 838 | 1307 | 8646 |
| R-2026-12 | 600 | 3 | TRACK | 737 | 1 | 0.14 | 467 | 412 | 784 | 941 | 1316 | 2016 | 4416 |
| R-2026-12 | 600 | 3 | PICKUP | 158 | 0 | 0 | 690 | 630 | 1093 | 1284 | 1703 | 1977 | 948 |
| R-2026-12 | 600 | 3 | RATE | 207 | 0 | 0 | 1013 | 885 | 1680 | 2015 | 2758 | 5684 | 1242 |
| R-2026-12 | 600 | 3 | POD | 362 | 7 | 1.93 | 1591 | 1473 | 2450 | 2832 | 3694 | 4525 | 2130 |
| R-2026-12 | 600 | 3 | DISPATCH | 84 | 0 | 0 | 1849 | 1690 | 2932 | 3376 | 4663 | 4663 | 504 |
| R-2026-12 | 600 | 3 | MANIFEST | 123 | 0 | 0 | 4596 | 4030 | 7628 | 9111 | 12565 | 21411 | 738 |
| R-2026-12 | 750 | 4 | SCAN\_IN | 2361 | 38 | 1.61 | 473 | 427 | 762 | 896 | 1211 | 2271 | 13938 |
| R-2026-12 | 750 | 4 | LOAD\_TRL | 1825 | 31 | 1.7 | 578 | 523 | 929 | 1094 | 1491 | 2704 | 10764 |
| R-2026-12 | 750 | 4 | TRACK | 895 | 19 | 2.12 | 784 | 693 | 1316 | 1581 | 2241 | 3600 | 5256 |
| R-2026-12 | 750 | 4 | PICKUP | 194 | 4 | 2.06 | 1043 | 956 | 1634 | 1915 | 2739 | 2983 | 1140 |
| R-2026-12 | 750 | 4 | RATE | 258 | 9 | 3.49 | 1700 | 1496 | 2862 | 3408 | 4741 | 7048 | 1494 |
| R-2026-12 | 750 | 4 | POD | 450 | 24 | 5.33 | 2208 | 2046 | 3392 | 3882 | 5047 | 6382 | 2556 |
| R-2026-12 | 750 | 4 | DISPATCH | 102 | 3 | 2.94 | 3087 | 2865 | 4937 | 5815 | 7641 | 7641 | 594 |
| R-2026-12 | 750 | 4 | MANIFEST | 155 | 8 | 5.16 | 7768 | 6757 | 12896 | 15153 | 23742 | 40474 | 882 |
| R-2026-12 | 900 | 5 | SCAN\_IN | 2814 | 205 | 7.29 | 1015 | 916 | 1642 | 1932 | 2605 | 4279 | 15654 |
| R-2026-12 | 900 | 5 | LOAD\_TRL | 2180 | 163 | 7.48 | 1218 | 1097 | 1973 | 2325 | 3139 | 5515 | 12102 |
| R-2026-12 | 900 | 5 | TRACK | 1102 | 92 | 8.35 | 1563 | 1374 | 2619 | 3140 | 4374 | 7067 | 6060 |
| R-2026-12 | 900 | 5 | PICKUP | 232 | 19 | 8.19 | 1993 | 1832 | 3073 | 3571 | 4765 | 6670 | 1278 |
| R-2026-12 | 900 | 5 | RATE | 312 | 31 | 9.94 | 3449 | 3033 | 5684 | 6850 | 10065 | 12879 | 1686 |
| R-2026-12 | 900 | 5 | POD | 548 | 71 | 12.96 | 3805 | 3537 | 5792 | 6686 | 8889 | 11762 | 2862 |
| R-2026-12 | 900 | 5 | DISPATCH | 124 | 14 | 11.29 | 6097 | 5606 | 9404 | 11520 | 13901 | 15363 | 660 |
| R-2026-12 | 900 | 5 | MANIFEST | 190 | 29 | 15.26 | 13339 | 11830 | 22177 | 25588 | 35729 | 52525 | 966 |
| R-2026-09 | 150 | 1 | SCAN\_IN | 469 | 0 | 0 | 157 | 142 | 254 | 298 | 403 | 588 | 2814 |
| R-2026-09 | 150 | 1 | LOAD\_TRL | 363 | 0 | 0 | 193 | 174 | 310 | 365 | 500 | 730 | 2178 |
| R-2026-09 | 150 | 1 | TRACK | 183 | 0 | 0 | 300 | 264 | 505 | 603 | 878 | 1140 | 1098 |
| R-2026-09 | 150 | 1 | PICKUP | 37 | 0 | 0 | 477 | 440 | 768 | 906 | 1030 | 1030 | 222 |
| R-2026-09 | 150 | 1 | RATE | 52 | 0 | 0 | 718 | 626 | 1202 | 1545 | 1892 | 1892 | 312 |
| R-2026-09 | 150 | 1 | POD | 90 | 0 | 0 | 1140 | 1052 | 1734 | 2025 | 2830 | 2830 | 540 |
| R-2026-09 | 150 | 1 | DISPATCH | 21 | 0 | 0 | 1234 | 1125 | 1838 | 1994 | 2863 | 2863 | 126 |
| R-2026-09 | 150 | 1 | MANIFEST | 32 | 0 | 0 | 2253 | 1929 | 3628 | 4558 | 7092 | 7092 | 192 |
| R-2026-09 | 300 | 2 | SCAN\_IN | 939 | 1 | 0.11 | 166 | 150 | 266 | 314 | 422 | 627 | 5628 |
| R-2026-09 | 300 | 2 | LOAD\_TRL | 732 | 0 | 0 | 204 | 184 | 327 | 385 | 524 | 790 | 4392 |
| R-2026-09 | 300 | 2 | TRACK | 364 | 0 | 0 | 313 | 275 | 521 | 620 | 875 | 1753 | 2184 |
| R-2026-09 | 300 | 2 | PICKUP | 79 | 0 | 0 | 499 | 456 | 784 | 922 | 1379 | 1379 | 474 |
| R-2026-09 | 300 | 2 | RATE | 105 | 0 | 0 | 789 | 695 | 1327 | 1552 | 2190 | 2292 | 630 |
| R-2026-09 | 300 | 2 | POD | 182 | 0 | 0 | 1179 | 1087 | 1819 | 2075 | 2835 | 3199 | 1092 |
| R-2026-09 | 300 | 2 | DISPATCH | 42 | 0 | 0 | 1273 | 1143 | 2000 | 2170 | 3537 | 3537 | 252 |
| R-2026-09 | 300 | 2 | MANIFEST | 62 | 0 | 0 | 2438 | 2048 | 3836 | 4562 | 13272 | 13272 | 372 |
| R-2026-09 | 450 | 3 | SCAN\_IN | 1406 | 1 | 0.07 | 193 | 175 | 311 | 365 | 495 | 748 | 8430 |

… (15 more rows in the original file)

**Sheet: Data servers**

| Server readings copied from perf\_results.db (step\_resource with run\_step.virtual\_users) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Average and highest over the hold, from 15-second samples. |   |   |   |   |   |   |
| run\_id | virtual\_users | step\_no | host | metric | avg\_value | max\_value |
| R-2026-12 | 300 | 1 | DLAPP01 | cpu\_pct | 30 | 35 |
| R-2026-12 | 300 | 1 | DLAPP02 | cpu\_pct | 28.9 | 36.3 |
| R-2026-12 | 300 | 1 | DLDB01 | cpu\_pct | 29.1 | 34 |
| R-2026-12 | 300 | 1 | DLDB01 | connections | 63.7 | 71 |
| R-2026-12 | 450 | 2 | DLAPP01 | cpu\_pct | 43.6 | 49.6 |
| R-2026-12 | 450 | 2 | DLAPP02 | cpu\_pct | 42.2 | 47.7 |
| R-2026-12 | 450 | 2 | DLDB01 | cpu\_pct | 43.2 | 48.1 |
| R-2026-12 | 450 | 2 | DLDB01 | connections | 98.4 | 104 |
| R-2026-12 | 600 | 3 | DLAPP01 | cpu\_pct | 58.3 | 64.8 |
| R-2026-12 | 600 | 3 | DLAPP02 | cpu\_pct | 56.3 | 59.2 |
| R-2026-12 | 600 | 3 | DLDB01 | cpu\_pct | 57.2 | 64.6 |
| R-2026-12 | 600 | 3 | DLDB01 | connections | 140.2 | 146 |
| R-2026-12 | 750 | 4 | DLAPP01 | cpu\_pct | 72.1 | 75.8 |
| R-2026-12 | 750 | 4 | DLAPP02 | cpu\_pct | 69 | 73.7 |
| R-2026-12 | 750 | 4 | DLDB01 | cpu\_pct | 72.7 | 77 |
| R-2026-12 | 750 | 4 | DLDB01 | connections | 192.9 | 199 |
| R-2026-12 | 900 | 5 | DLAPP01 | cpu\_pct | 82.9 | 86.8 |
| R-2026-12 | 900 | 5 | DLAPP02 | cpu\_pct | 80.8 | 86.2 |
| R-2026-12 | 900 | 5 | DLDB01 | cpu\_pct | 81.8 | 87.4 |
| R-2026-12 | 900 | 5 | DLDB01 | connections | 199.2 | 200 |
| R-2026-09 | 150 | 1 | DLAPP01 | cpu\_pct | 15.8 | 21.5 |
| R-2026-09 | 150 | 1 | DLAPP02 | cpu\_pct | 15.7 | 21.4 |
| R-2026-09 | 150 | 1 | DLDB01 | cpu\_pct | 15.4 | 21.8 |
| R-2026-09 | 150 | 1 | DLDB01 | connections | 33.6 | 41 |
| R-2026-09 | 300 | 2 | DLAPP01 | cpu\_pct | 30.9 | 37 |
| R-2026-09 | 300 | 2 | DLAPP02 | cpu\_pct | 30.1 | 35.9 |
| R-2026-09 | 300 | 2 | DLDB01 | cpu\_pct | 28 | 34.8 |
| R-2026-09 | 300 | 2 | DLDB01 | connections | 62.7 | 69 |
| R-2026-09 | 450 | 3 | DLAPP01 | cpu\_pct | 44.8 | 52.1 |
| R-2026-09 | 450 | 3 | DLAPP02 | cpu\_pct | 43.3 | 49 |
| R-2026-09 | 450 | 3 | DLDB01 | cpu\_pct | 41.4 | 48.5 |
| R-2026-09 | 450 | 3 | DLDB01 | connections | 96.5 | 104 |
| R-2026-09 | 600 | 4 | DLAPP01 | cpu\_pct | 59.2 | 65 |
| R-2026-09 | 600 | 4 | DLAPP02 | cpu\_pct | 57.9 | 65 |
| R-2026-09 | 600 | 4 | DLDB01 | cpu\_pct | 54.7 | 61.7 |
| R-2026-09 | 600 | 4 | DLDB01 | connections | 135.8 | 142 |

## perf\_results.db

[Open the file](output/perf_results.db) · SQLite database, 64 KB

**Table: run** (4 rows)

| run\_id | run\_date | app\_version | environment | run\_by | raw\_file | notes |
|---|---|---|---|---|---|---|
| R-2026-03 | 2026-03-10 | 3.8.2 | PERF | Tuan Green | \\\\hmf-qa\\perf\\2026-03\\dockline\_load\_2026-03-10.jtl | POD upload not in the script yet; added for June. |
| R-2026-06 | 2026-06-09 | 4.0.1 | PERF | Tuan Green | \\\\hmf-qa\\perf\\2026-06\\dockline\_load\_2026-06-09.jtl | First run with POD upload. Step 3 has an excluded minute. |
| R-2026-09 | 2026-09-15 | 4.1.0 | PERF | Tuan Green | \\\\hmf-qa\\perf\\2026-09\\dockline\_load\_2026-09-15.jtl |   |
| R-2026-12 | 2026-12-08 | 4.2.0 | PERF | Tuan Green | \\\\hmf-qa\\perf\\2026-12\\dockline\_load\_2026-12-08.jtl | Steps are 300/450/600/750/900: combined peak is now 600 users, so 750 and 900 added and 150 dropped. Step 2 has two excluded minutes. |

**Table: run\_step** (17 rows)

| run\_id | step\_no | virtual\_users | hold\_start | hold\_end | hold\_minutes | note |
|---|---|---|---|---|---|---|
| R-2026-03 | 1 | 150 | 2026-03-10 13:02:00 | 2026-03-10 13:12:00 | 10 |   |
| R-2026-03 | 2 | 300 | 2026-03-10 13:14:00 | 2026-03-10 13:24:00 | 10 |   |
| R-2026-03 | 3 | 450 | 2026-03-10 13:26:00 | 2026-03-10 13:36:00 | 10 |   |
| R-2026-03 | 4 | 600 | 2026-03-10 13:38:00 | 2026-03-10 13:48:00 | 10 |   |
| R-2026-06 | 1 | 150 | 2026-06-09 13:02:00 | 2026-06-09 13:12:00 | 10 |   |
| R-2026-06 | 2 | 300 | 2026-06-09 13:14:00 | 2026-06-09 13:24:00 | 10 |   |
| R-2026-06 | 3 | 450 | 2026-06-09 13:26:00 | 2026-06-09 13:37:00 | 10 | Excluded 13:31:00-13:32:00, PERF database backup job started by mistake. Hold extended 1 min. |
| R-2026-06 | 4 | 600 | 2026-06-09 13:39:00 | 2026-06-09 13:49:00 | 10 |   |
| R-2026-09 | 1 | 150 | 2026-09-15 13:02:00 | 2026-09-15 13:12:00 | 10 |   |
| R-2026-09 | 2 | 300 | 2026-09-15 13:14:00 | 2026-09-15 13:24:00 | 10 |   |
| R-2026-09 | 3 | 450 | 2026-09-15 13:26:00 | 2026-09-15 13:36:00 | 10 |   |
| R-2026-09 | 4 | 600 | 2026-09-15 13:38:00 | 2026-09-15 13:48:00 | 10 |   |
| R-2026-12 | 1 | 300 | 2026-12-08 13:02:00 | 2026-12-08 13:12:00 | 10 |   |
| R-2026-12 | 2 | 450 | 2026-12-08 13:14:00 | 2026-12-08 13:26:00 | 10 | Excluded 13:18:00-13:20:00, load generator LG2 off the network (lab switch port, not DockLine). Hold extended 2 min. |
| R-2026-12 | 3 | 600 | 2026-12-08 13:28:00 | 2026-12-08 13:38:00 | 10 |   |

… (2 more rows in the original file)

**Table: txn** (8 rows)

| txn\_code | txn\_name | jmeter\_label |
|---|---|---|
| SCAN\_IN | Inbound dock scan | 01\_Scan\_Inbound |
| LOAD\_TRL | Load-to-trailer scan | 02\_Load\_Trailer |
| TRACK | Shipment tracking lookup | 03\_Track\_PRO |
| PICKUP | Pickup request entry | 04\_Pickup\_Request |
| RATE | Rate quote | 05\_Rate\_Quote |
| POD | Proof-of-delivery image upload | 06\_POD\_Upload |
| DISPATCH | Linehaul dispatch close | 07\_Dispatch\_Close |
| MANIFEST | Trailer manifest build | 08\_Manifest\_Build |

**Table: step\_result** (132 rows)

| run\_id | step\_no | txn\_code | samples | errors | error\_pct | avg\_ms | p50\_ms | p90\_ms | p95\_ms | p99\_ms | max\_ms | per\_hour |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-2026-03 | 1 | SCAN\_IN | 507 | 0 | 0 | 177 | 160 | 284 | 333 | 452 | 593 | 3042 |
| R-2026-03 | 1 | LOAD\_TRL | 393 | 0 | 0 | 212 | 191 | 340 | 400 | 555 | 1020 | 2358 |
| R-2026-03 | 1 | TRACK | 198 | 0 | 0 | 318 | 281 | 540 | 639 | 953 | 1134 | 1188 |
| R-2026-03 | 1 | PICKUP | 43 | 0 | 0 | 514 | 464 | 771 | 914 | 1405 | 1405 | 258 |
| R-2026-03 | 1 | RATE | 57 | 0 | 0 | 748 | 660 | 1282 | 1625 | 1956 | 1956 | 342 |
| R-2026-03 | 1 | DISPATCH | 22 | 0 | 0 | 1374 | 1175 | 1932 | 2271 | 4445 | 4445 | 132 |
| R-2026-03 | 1 | MANIFEST | 34 | 0 | 0 | 2285 | 2013 | 3835 | 4716 | 5912 | 5912 | 204 |
| R-2026-03 | 2 | SCAN\_IN | 1011 | 1 | 0.1 | 190 | 172 | 305 | 360 | 487 | 693 | 6060 |
| R-2026-03 | 2 | LOAD\_TRL | 785 | 0 | 0 | 226 | 204 | 363 | 427 | 582 | 799 | 4710 |
| R-2026-03 | 2 | TRACK | 395 | 0 | 0 | 334 | 294 | 559 | 673 | 972 | 1248 | 2370 |
| R-2026-03 | 2 | PICKUP | 83 | 0 | 0 | 525 | 484 | 833 | 948 | 1282 | 1282 | 498 |
| R-2026-03 | 2 | RATE | 112 | 0 | 0 | 839 | 735 | 1401 | 1676 | 2327 | 2522 | 672 |
| R-2026-03 | 2 | DISPATCH | 44 | 0 | 0 | 1359 | 1230 | 2095 | 2479 | 3202 | 3202 | 264 |
| R-2026-03 | 2 | MANIFEST | 69 | 0 | 0 | 2422 | 2158 | 4103 | 4754 | 7475 | 7475 | 414 |
| R-2026-03 | 3 | SCAN\_IN | 1519 | 1 | 0.07 | 222 | 201 | 358 | 421 | 568 | 891 | 9108 |

… (117 more rows in the original file)

**Table: step\_resource** (68 rows)

| run\_id | step\_no | host | metric | avg\_value | max\_value |
|---|---|---|---|---|---|
| R-2026-03 | 1 | DLAPP01 | cpu\_pct | 18.2 | 24.9 |
| R-2026-03 | 1 | DLAPP02 | cpu\_pct | 17.2 | 22.4 |
| R-2026-03 | 1 | DLDB01 | cpu\_pct | 17.7 | 22.8 |
| R-2026-03 | 1 | DLDB01 | connections | 35.2 | 41 |
| R-2026-03 | 2 | DLAPP01 | cpu\_pct | 32.2 | 37.8 |
| R-2026-03 | 2 | DLAPP02 | cpu\_pct | 32 | 38 |
| R-2026-03 | 2 | DLDB01 | cpu\_pct | 30.2 | 36.8 |
| R-2026-03 | 2 | DLDB01 | connections | 64.5 | 70 |
| R-2026-03 | 3 | DLAPP01 | cpu\_pct | 46.3 | 51.4 |
| R-2026-03 | 3 | DLAPP02 | cpu\_pct | 44.4 | 50.1 |
| R-2026-03 | 3 | DLDB01 | cpu\_pct | 43 | 50.1 |
| R-2026-03 | 3 | DLDB01 | connections | 97.4 | 105 |
| R-2026-03 | 4 | DLAPP01 | cpu\_pct | 61.2 | 68.4 |
| R-2026-03 | 4 | DLAPP02 | cpu\_pct | 59.5 | 66.2 |
| R-2026-03 | 4 | DLDB01 | cpu\_pct | 56 | 62.9 |

… (53 more rows in the original file)

**Table: requirement** (30 rows)

| doc\_version | req\_id | category | applies\_to | measure | at\_users | operator | limit\_value | unit |
|---|---|---|---|---|---|---|---|---|
| 2.1 | PR-01 | response time | SCAN\_IN | p95\_ms | 450 | &lt;= | 800 | ms |
| 2.1 | PR-02 | response time | LOAD\_TRL | p95\_ms | 450 | &lt;= | 1000 | ms |
| 2.1 | PR-03 | response time | TRACK | p95\_ms | 450 | &lt;= | 1500 | ms |
| 2.1 | PR-04 | response time | PICKUP | p95\_ms | 450 | &lt;= | 2000 | ms |
| 2.1 | PR-05 | response time | RATE | p95\_ms | 450 | &lt;= | 3000 | ms |
| 2.1 | PR-06 | response time | POD | p95\_ms | 450 | &lt;= | 4000 | ms |
| 2.1 | PR-07 | response time | DISPATCH | p95\_ms | 450 | &lt;= | 5000 | ms |
| 2.1 | PR-08 | response time | MANIFEST | p95\_ms | 450 | &lt;= | 10000 | ms |
| 2.1 | PR-09 | volume | all transactions | per\_hour | 450 | &gt;= | 21600 | per hour |
| 2.1 | PR-10 | errors | all transactions | error\_pct | 450 | &lt;= | 0.5 | % |
| 2.1 | PR-11 | errors | each transaction | error\_pct | 450 | &lt;= | 1 | % |
| 2.1 | PR-12 | server | DLAPP01, DLAPP02 | cpu\_pct avg | 450 | &lt;= | 70 | % |
| 2.1 | PR-13 | server | DLDB01 | cpu\_pct avg | 450 | &lt;= | 65 | % |
| 2.1 | PR-14 | server | DLDB01 | connections max | 450 | &lt;= | 160 | connections |
| 3.0 | PR-01 | response time | SCAN\_IN | p95\_ms | 600 | &lt;= | 800 | ms |

… (15 more rows in the original file)
