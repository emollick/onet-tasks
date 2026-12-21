# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BranchLine\_Capacity\_and\_Cost.xlsx

[Open the file](output/BranchLine_Capacity_and_Cost.xlsx) · Excel workbook, 89 KB

**Sheet: Read me**

| BranchLine server platform: capacity and cost calculations |   |
|---|---|
| Supports the report to the Capital Committee, meeting of September 10, 2026. All costs are US dollars before sales tax, not discounted. |   |
| How to use it | Change the blue figures on a cream background. Everything in black is a formula and recalculates. Most assumptions are on Inputs; the number of servers and licenses in each option is at the top of Options cost. |
| If you change growth | Look at Summary. It shows the load, the servers needed and whether the recommended order still passes. The order quantities do not change by themselves; the Summary tells you if they are short. |
| Summary | The main results and the pass or fail checks for the recommended order. |
| Inputs | Every assumption, with the document it came from. |
| Demand | The busiest quarter-hour last winter and its growth to the winter of 2030-31. |
| Order fault | Why orders stopped on January 26 and 27, and the effect of new servers with and without the software repair. |
| Test data | Ms. Hughes's July test results, copied unchanged. |
| Web sizing | How many web servers each option needs with one out of service. |
| Database sizing | Processor use, memory and price response for the database server. |
| Options cost | Five-year and first-year cost of each option, as quoted and as corrected. |
| Order | The lines to be ordered on September 14, with quantities and prices, and the approval amount. |
| Old platform cover | Paid cover for the present servers until they are retired. Shown apart, as Ms. Williams asked. |
| Sensitivity | What happens to the recommended order if an assumption is wrong. |
| Standard 07 check | Each requirement against each option, and the publisher support dates. |
| Quarter-hour data | Last winter's measurements added up by quarter-hour from the three production files. |
| Method, in brief | 1. Demand is counted in sign-ins, not web requests. On the bad mornings customers kept refreshing and resubmitting, so the request count is inflated. A refresh does not create a new sign-in.<br>2. Web and database load are converted to the request mix Ms. Hughes tested, using her processor time for … |

**Sheet: Summary**

| Summary of results |   |   |   |   |
|---|---|---|---|---|
| All figures on this sheet are formulas. |   |   |   |   |
| Demand | Last winter | 2030-31 | Change | Note |
| Sign-ins in the busiest quarter-hour | 1950 | 3063.17 | 0.5709 | January 27, 7:15 to 7:30 |
| Orders in that quarter-hour | 975 | 1531.59 | 0.5709 | Half an order for each sign-in |
| Web load (requests per second, tested mix) | 224.25 | 390.339 | 0.7406 | Job-site app included |
| Database load (sign-ins per minute, tested mix) | 130 | 239.608 | 0.8431 | Job-site app included |
| Data read in the morning rush (GB) | 163.3 | 244.756 | 0.4988 | Growth and Ohio |
| Recommended order in 2030-31, one server out | Result | Limit | Passes? | Note |
| Web servers in the order (limit = needed) | 3 | 3 | Yes | Includes one spare |
| Web processor use (%) | 37.509 | 65 | Yes | Two servers carrying the whole load |
| Database processor use (%) | 39.6284 | 65 | Yes |   |
| Price response, pricing tables compressed (ms) | 448.428 | 500 | Yes | To be proved in the parallel run |
| Price response, not compressed (ms) | 509.366 | 500 | No | Just over the target in the last winter, which is why compression is part of the plan |
| Order time after the repair (ms) | 1476 | 2500 | Yes | Estimate from the January and February trace |
| Orders in a quarter-hour with the software as it is | Most possible | Wanted Jan 27 | Enough? | Note |
| Present servers | 722.892 | 975 | No | Measured on January 27: 719 to 725 |
| Scajaquada servers | 806.452 | 975 | No | No equipment choice would have prevented the outage |
| Ridgeway servers | 829.493 | 975 | No |   |
| Harbor North | 671.742 | 975 | No | Worse than today: the ERP is farther away |
| Cost | Five years | First year, old platform included | First-year order within \$250,000? | Note |
| Scajaquada as quoted | 240348 | 263204 | Yes | No: 128 GB limit, hand failover, unlicensed standby |
| Scajaquada corrected | 314108 | 231796 | Yes | Yes, after the order repair; little margin on web servers |
| Ridgeway as quoted | 372932 | 407288 | No, Board | No: two web servers are one short |
| Ridgeway revised (RECOMMENDED) | 233266 | 184858 | Yes | Yes, with the conditions in the report |
| Harbor North as quoted | 248780 | 112312 | Yes | No: too small, 128 GB limit, hand failover |
| Harbor North corrected | 641660 | 190888 | Yes | Not proved: database server untested |
| Harbor North, lowest case | 430460 | 148648 | Yes | No: 128 GB limit until SQL 2025 is offered |
| Scajaquada web + Ridgeway database | 231116 | 182708 | Yes | Yes, with little margin on web servers |
| Ridgeway revised, SQL Enterprise | 434490 | 296642 | No, Board | Yes |
| Old platform cover to March 31, 2027 (apart from the five-year figures) | 18950 |   |   |   |
| Amount the Committee is asked to approve, not more than | 200000 |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Blue on cream = change here. Source is the file or message the figure came from. |   |   |   |
| Input | Value | Unit | Source or reason |
| Demand |   |   |   |
| Busiest quarter-hour last winter, sign-ins | 1950 | sign-ins | Quarter-hour data: January 27, 7:15 to 7:30. The sign-in file covers January 12 to February 6; Ms. Lane says January 26 and 27 were the coldest mornings in eleven years, so this is taken as the three-winter peak in Standard 07, 1.1 |
| Growth in visits, each year | 0.07 | per year | Ms. Lane, August 11, item 1 |
| Ohio branches, from April 2027 | 0.12 | of visits | Ms. Lane, item 2; on top of item 1 |
| Job-site app: extra price and availability calls per visit | 0.3 | of price calls | Ms. Lane, item 3; supplier pilot figure. Affects no other request type |
| Growth years from winter 2025-26 to winter 2030-31 | 5 | years | Standard 07, 1.2 |
| Requests for each sign-in and processor time (Ms. Hughes) |   |   |   |
| Browse: requests per sign-in | 34 | requests | Test results, Read me: mix recorded February 3, 2026 |
| Browse: web processor time | 140 | ms per request | Test results, CPU per request (WEB-TEST) |
| Browse: database processor time | 32 | ms per request | Test results, CPU per request (DB02) |
| Price and availability: requests per sign-in | 62 | requests | Test results, Read me: mix recorded February 3, 2026 |
| Price and availability: web processor time | 55 | ms per request | Test results, CPU per request (WEB-TEST) |
| Price and availability: database processor time | 42 | ms per request | Test results, CPU per request (DB02) |
| Order submit: requests per sign-in | 0.5 | requests | Test results, Read me: mix recorded February 3, 2026 |
| Order submit: web processor time | 350 | ms per request | Test results, CPU per request (WEB-TEST) |
| Order submit: database processor time | 650 | ms per request | Test results, CPU per request (DB02) |
| Account: requests per sign-in | 7 | requests | Test results, Read me: mix recorded February 3, 2026 |
| Account: web processor time | 160 | ms per request | Test results, CPU per request (WEB-TEST) |
| Account: database processor time | 70 | ms per request | Test results, CPU per request (DB02) |
| Targets (Standard 07, section 2) |   |   |   |
| Processor limit, each server, with one out of service | 65 | percent | Standard 07, section 2 |
| Price and availability response, 95 percent within | 500 | ms | Standard 07, section 2 |
| Order submission, 95 percent within | 2500 | ms | Standard 07, section 2 |
| Order submission |   |   |   |
| Credit check on the ERP, average | 1015 | ms | Order trace, January 27 and February 3 (1,014.6 and 1,015.0) |
| Order insert on DB01, average | 160 | ms | Order trace |
| Commit on DB01, average | 70 | ms | Order trace |
| Work time per order without waiting, 95th percentile | 1636 | ms | Order trace: credit check + insert + commit, both mornings |
| Exchanges with the ERP in each credit check | 14 | per order | Order trace and order timing test |
| Round trip to the ERP from our server room | 0.4 | ms | Server inventory, note under the list |
| Round trip to the ERP from Columbus | 18.6 | ms | Harbor North proposal, measured July 16, 2026 |
| Order insert, Scajaquada database server | 88 | ms | Test results, Order submit timing |
| Commit, Scajaquada database server | 13 | ms | Same |
| Order insert, Ridgeway database server | 61 | ms | Same |
| Commit, Ridgeway database server | 9 | ms | Same |
| Database memory |   |   |   |
| Data the morning rush reads, February 3, 2026 | 163.3 | GB | Mr. Garza's notes, section 3 |
| Growth of that data, each year | 0.06 | per year | Mr. Garza's notes, section 3 |
| Added by the Ohio branches | 0.12 | of data | Mr. Garza: "no more than 12 percent". His estimate, not a measurement |
| Memory SQL Server 2022 Standard can use for data | 128 | GB | Ridgeway quote; confirmed by Ms. Hughes's memory runs |
| Memory SQL Server 2025 Standard can use for data | 256 | GB | Microsoft's published edition limits. Not stated in the folder; Allegheny to confirm in writing before the order |
| Share of that data in the pricing tables | 0.7073 | of data | Mr. Garza's notes: ContractPrice, its index, and BranchStock |
| Space saved by compressing the pricing tables | 0.1 | of those tables | Cautious planning figure; to be measured on the new servers. Compression is included in Standard edition. Set to 0 to see the result without it |
| Scajaquada Systems, SQ-20618 (valid to September 30, 2026) |   |   |   |
| Web server R1-4510, 12 cores | 9950 | each | Item 1 |
| Database server R2-4514, 32 cores | 38600 | each | Item 2 |
| Delivery, installation and build | 5800 | lot | Item 5 |
| Hardware support years 4 and 5, web server | 1180 | each | Options |
| Hardware support years 4 and 5, database server | 2900 | each | Options |
| Ridgeway Compute, RC-5527 revision 2 (valid to October 9, 2026) |   |   |   |
| Web server RC-1124, 16 cores, 5-year support | 13480 | each | Item 1 |
| Database server RC-1174F, 16 cores, 5-year support | 34900 | each | Item 2 |
| Installation, four servers including two web servers | 6500 | lot | Item 5 |
| Installation, each web server beyond two | 900 | each | Changes to this proposal |
| Harbor North Hosting, HN-3391 (valid to October 15, 2026) |   |   |   |
| Web server, 8 vCPU, 32 GB | 240 | per month | Rate card |
| Database server, 16 vCPU, 256 GB | 870 | per month | Rate card |

… (23 more rows in the original file)

**Sheet: Demand**

| Demand: from last winter to the winter of 2030-31 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The design quarter-hour in Standard 07, section 1. |   |   |   |   |   |   |
| 1. Work caused by one sign-in, in processor time (ms) |   |   |   |   |   |   |
|   | Today | With the job-site app | Change |   |   |   |
| Web requests | 103.5 | 122.1 | 0.1797 |   |   |   |
| Web server processor time | 9465 | 10488 | 0.1081 |   |   |   |
| Database processor time | 4507 | 5288.2 | 0.1733 |   |   |   |
| The app adds requests faster than it adds work, because price calls are lighter than pages. Sizing on the request count alone would overstate the web load. |   |   |   |   |   |   |
| 2. The busiest quarter-hour, year by year |   |   |   |   |   |   |
| Winter | 2025-26 | 2026-27 | 2027-28 | 2028-29 | 2029-30 | 2030-31 |
| Growth years | 0 | 1 | 2 | 3 | 4 | 5 |
| Ohio and job-site app in place (1 = yes) | 0 | 0 | 1 | 1 | 1 | 1 |
| Sign-ins in the busiest quarter-hour | 1950 | 2086.5 | 2500.46 | 2675.49 | 2862.78 | 3063.17 |
| Sign-ins per minute | 130 | 139.1 | 166.697 | 178.366 | 190.852 | 204.212 |
| Orders in the quarter-hour | 975 | 1043.25 | 1250.23 | 1337.75 | 1431.39 | 1531.59 |
| Web requests per second, actual mix | 224.25 | 239.947 | 339.229 | 362.975 | 388.384 | 415.57 |
| Web load, requests per second in the tested mix | 224.25 | 239.947 | 318.632 | 340.937 | 364.802 | 390.339 |
| Database load, sign-ins per minute in the tested mix | 130 | 139.1 | 195.591 | 209.283 | 223.932 | 239.608 |
| Data read in the morning rush (GB) | 163.3 | 173.098 | 205.502 | 217.832 | 230.902 | 244.756 |
| The same, with the pricing tables compressed (GB) | 151.75 | 160.855 | 190.967 | 202.425 | 214.571 | 227.445 |
| Design values (last winter of the planned life) |   |   |   |   |   |   |
| Sign-ins in the design quarter-hour | 3063.17 |   |   |   |   |   |
| Growth over last winter | 0.5709 |   |   |   |   |   |
| Orders in the design quarter-hour | 1531.59 |   |   |   |   |   |
| Web load, requests per second in the tested mix | 390.339 |   |   |   |   |   |
| Database load, sign-ins per minute in the tested mix | 239.608 |   |   |   |   |   |
| Data read in the morning rush (GB) | 244.756 |   |   |   |   |   |
| 3. Why sign-ins and not web requests |   |   |   |   |   |   |
| Requests recorded in the same quarter-hour, January 27, 7:15 | 273557 |   |   |   |   |   |
| Requests those sign-ins would normally make | 201825 |   |   |   |   |   |
| Inflation from refreshing and resubmitting | 0.3554 |   |   |   |   |   |
| Requests per sign-in, 18 ordinary mornings (check on the test mix) | 102.622 |   |   |   |   |   |
| Orders per sign-in, 18 ordinary mornings (check on the test mix) | 0.4942 |   |   |   |   |   |

**Sheet: Order fault**

| Why orders stopped, and what cures it |   |   |   |   |   |
|---|---|---|---|---|---|
| One order at a time: the order-number row stays locked while the ERP checks credit. |   |   |   |   |   |
| 1. The most orders BranchLine can take in a quarter-hour, with the software as it is |   |   |   |   |   |
|   | Present servers | Scajaquada | Ridgeway | Harbor North | Present servers, repaired |
| Credit check (ms) | 1015 | 1015 | 1015 | 1269.8 | 0 |
| Insert and commit (ms) | 230 | 101 | 70 | 70 | 230 |
| Time the lock is held for each order (ms) | 1245 | 1116 | 1085 | 1339.8 | 230 |
| Most orders in fifteen minutes | 722.892 | 806.452 | 829.493 | 671.742 | 3913.04 |
| Sign-ins that many orders would serve | 1445.78 | 1612.9 | 1658.99 | 1343.48 | 7826.09 |
| Carries January 27 (last winter's peak)? | No | No | No | No | Yes |
| Carries winter 2026-27? | No | No | No | No | Yes |
| Carries winter 2030-31? | No | No | No | No | Yes |
| Harbor North's insert and commit were not tested; the Ridgeway times are used, which favors Harbor North. "Repaired" keeps the old numbering row but locks it only for the insert and commit; with a number sequence there is no lock at all. |   |   |   |   |   |
| 2. Proof from January 27: completed orders stuck at the calculated ceiling |   |   |   |   |   |
| January 27, quarter-hour starting | Sign-ins | Orders normally placed | Orders completed | Calculated ceiling | Web processor, average % |
| 5:30 | 246 | 123 | 125 | 722.892 | 4.43 |
| 5:45 | 521 | 260.5 | 210 | 722.892 | 8.44 |
| 6:00 | 837 | 418.5 | 387 | 722.892 | 13.73 |
| 6:15 | 1296 | 648 | 569 | 722.892 | 21.79 |
| 6:30 | 1608 | 804 | 708 | 722.892 | 26.77 |
| 6:45 | 1899 | 949.5 | 723 | 722.892 | 25.87 |
| 7:00 | 1853 | 926.5 | 722 | 722.892 | 25.69 |
| 7:15 | 1950 | 975 | 719 | 722.892 | 27.09 |
| 7:30 | 1713 | 856.5 | 725 | 722.892 | 24.51 |
| 7:45 | 1540 | 770 | 718 | 722.892 | 21.67 |
| 8:00 | 1333 | 666.5 | 689 | 722.892 | 24.79 |
| 8:15 | 1254 | 627 | 670 | 722.892 | 23.14 |
| 8:30 | 1044 | 522 | 530 | 722.892 | 21.06 |
| 8:45 | 1005 | 502.5 | 492 | 722.892 | 18.94 |
| 9:00 | 885 | 442.5 | 455 | 722.892 | 16.85 |
| 9:15 | 889 | 444.5 | 402 | 722.892 | 16.08 |
| 3. Where the time went, January 27, 6:00 to 8:00 (from Mr. Garza's snapshots) |   |   |   |   |   |
| SQL Server wait | Seconds at 6:00 | Seconds at 8:00 | Added | Waits added | Seconds per wait |
| Lock on the order-number row (LCK\_M\_U) | 180340 | 340183 | 159843 | 6617 | 24.1564 |
| Disk reads (PAGEIOLATCH\_SH) | 1038660 | 1048517 | 9857 | 1408200 | 0.007 |
| ERP credit check (OLEDB) | 337020 | 342370 | 5350 | 5271 | 1.015 |
| Transaction log (WRITELOG) | 99450 | 100471 | 1021 | 318900 | 0.0032 |
| Over the whole winter disk reads are the largest wait. In the two hours of the outage, waiting for the order-number lock was sixteen times larger. Each commit took about 70 ms; the credit check inside the lock took about 1,015 ms. Slow disks did not cause the locking. |   |   |   |   |   |
| 4. Order trace by quarter-hour |   |   |   |   |   |
| Quarter-hour starting | Order attempts | Completed | Gave up after 30 s | Average lock wait (ms) | 95% within (ms) |
| 2026-01-27 06:15 | 579 | 567 | 0 | 3445 | 12215 |
| 2026-01-27 06:30 | 714 | 697 | 0 | 11247 | 22772 |
| 2026-01-27 06:45 | 997 | 713 | 269 | 27765 | 31108 |
| 2026-01-27 07:00 | 1084 | 706 | 360 | 29097 | 31240 |
| 2026-01-27 07:15 | 1287 | 694 | 569 | 29494 | 31216 |
| 2026-01-27 07:30 | 990 | 706 | 264 | 28571 | 31129 |
| 2026-01-27 07:45 | 875 | 691 | 169 | 27477 | 31137 |
| 2026-01-27 08:00 | 684 | 670 | 0 | 7815 | 20667 |
| 2026-02-03 06:15 | 341 | 334 | 0 | 505 | 3533 |
| 2026-02-03 06:30 | 399 | 389 | 0 | 683 | 3731 |
| 2026-02-03 06:45 | 523 | 511 | 0 | 1524 | 5746 |
| 2026-02-03 07:00 | 499 | 491 | 0 | 1387 | 5749 |
| 2026-02-03 07:15 | 514 | 501 | 0 | 1454 | 6300 |
| 2026-02-03 07:30 | 474 | 466 | 0 | 1424 | 6239 |
| 2026-02-03 07:45 | 421 | 410 | 0 | 742 | 3994 |
| 2026-02-03 08:00 | 385 | 378 | 0 | 714 | 4122 |
| January 27, total | 7210 | 5444 | 1631 |   |   |
| 5. Order time after the repair (no lock across the credit check) |   |   |   |   |   |
|   | Present servers | Scajaquada | Ridgeway | Harbor North | Target |
| 95 percent of orders within (ms), estimate | 1636 | 1507 | 1476 | 1730.8 | 2500 |

… (7 more rows in the original file)

(1 chart on this sheet)

**Sheet: Test data**

| Ms. Hughes's test results used in the sizing |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied unchanged from Loaner\_server\_test\_results\_2026-07.xlsx. |   |   |   |   |   |   |   |   |   |   |
| Web server | Requests/s | CPU % | 95% page (ms) | Database server | Sign-ins/min | CPU % | Memory runs, B-DB, 130 sign-ins/min | Memory (GB) | 95% price and availability (ms) | Share of rush data that fits |
| WEB-TEST (same as ours, 8 cores) | 15 | 9.6 | 390 | DB02 (same as ours, 12 cores) | 40 | 14.6 | 2022 Standard | 120 | 770 | 0.7348 |
| WEB-TEST (same as ours, 8 cores) | 30 | 19.3 | 392 | DB02 (same as ours, 12 cores) | 80 | 29.6 | 2022 Enterprise (evaluation) | 160 | 560 | 0.9798 |
| WEB-TEST (same as ours, 8 cores) | 45 | 29.8 | 398 | DB02 (same as ours, 12 cores) | 120 | 46.9 | 2022 Enterprise (evaluation) | 192 | 410 | 1.1758 |
| WEB-TEST (same as ours, 8 cores) | 60 | 40.9 | 417 | DB02 (same as ours, 12 cores) | 150 | 62 | 2022 Enterprise (evaluation) | 224 | 305 | 1.3717 |
| WEB-TEST (same as ours, 8 cores) | 70 | 50.1 | 443 | DB02 (same as ours, 12 cores) | 170 | 74.4 | 2022 Enterprise (evaluation) | 320 | 298 | 1.9596 |
| WEB-TEST (same as ours, 8 cores) | 80 | 59.5 | 494 | A-DB (Scajaquada, 32 cores) | 40 | 4.8 |   |   |   |   |
| WEB-TEST (same as ours, 8 cores) | 90 | 70.9 | 608 | A-DB (Scajaquada, 32 cores) | 80 | 8.8 | The last column divides memory by the 163.3 GB read on February 3. |   |   |   |
| WEB-TEST (same as ours, 8 cores) | 100 | 84 | 949 | A-DB (Scajaquada, 32 cores) | 120 | 13.1 |   |   |   |   |
| WEB-TEST (same as ours, 8 cores) | 106 | 95.3 | 1779 | A-DB (Scajaquada, 32 cores) | 160 | 17.4 |   |   |   |   |
| A-WEB (Scajaquada, 12 cores) | 40 | 10.6 | 235 | A-DB (Scajaquada, 32 cores) | 200 | 22.1 |   |   |   |   |
| A-WEB (Scajaquada, 12 cores) | 80 | 21.7 | 236 | A-DB (Scajaquada, 32 cores) | 240 | 26.9 |   |   |   |   |
| A-WEB (Scajaquada, 12 cores) | 120 | 33.6 | 242 | B-DB (Ridgeway, 16 cores) | 40 | 6.7 |   |   |   |   |
| A-WEB (Scajaquada, 12 cores) | 160 | 46.7 | 260 | B-DB (Ridgeway, 16 cores) | 80 | 12.4 |   |   |   |   |
| A-WEB (Scajaquada, 12 cores) | 190 | 58.9 | 294 | B-DB (Ridgeway, 16 cores) | 120 | 18.5 |   |   |   |   |
| B-WEB (Ridgeway, 16 cores) | 50 | 9.3 | 212 | B-DB (Ridgeway, 16 cores) | 160 | 25.3 |   |   |   |   |
| B-WEB (Ridgeway, 16 cores) | 100 | 18.1 | 212 | B-DB (Ridgeway, 16 cores) | 200 | 32.4 |   |   |   |   |
| B-WEB (Ridgeway, 16 cores) | 150 | 28.2 | 216 | B-DB (Ridgeway, 16 cores) | 240 | 39.7 |   |   |   |   |
| B-WEB (Ridgeway, 16 cores) | 200 | 38.7 | 224 |   |   |   |   |   |   |   |
| B-WEB (Ridgeway, 16 cores) | 240 | 48.4 | 238 |   |   |   |   |   |   |   |
| B-WEB (Ridgeway, 16 cores) | 275 | 57.7 | 263 |   |   |   |   |   |   |   |
| C-WEB (Harbor North, 8 vCPU) | 10 | 9.5 | 305 |   |   |   |   |   |   |   |
| C-WEB (Harbor North, 8 vCPU) | 20 | 19 | 306 |   |   |   |   |   |   |   |
| C-WEB (Harbor North, 8 vCPU) | 30 | 29.3 | 311 |   |   |   |   |   |   |   |
| C-WEB (Harbor North, 8 vCPU) | 40 | 40.2 | 325 |   |   |   |   |   |   |   |
| C-WEB (Harbor North, 8 vCPU) | 50 | 53.5 | 359 |   |   |   |   |   |   |   |
| C-WEB (Harbor North, 8 vCPU) | 60 | 68.3 | 461 |   |   |   |   |   |   |   |
| C-WEB (Harbor North, 8 vCPU) | 70 | 88.4 | 1024 |   |   |   |   |   |   |   |

**Sheet: Web sizing**

| Web servers needed with one out of service |   |   |   |   |
|---|---|---|---|---|
| Standard 07, 1.3 and section 2: 65 percent or less on each server still running. |   |   |   |   |
|   | Present (WEB-TEST) | Scajaquada | Ridgeway | Harbor North 8 vCPU |
| Highest load tested (requests per second) | 106 | 190 | 275 | 70 |
| Processor use at that load (%) | 95.3 | 58.9 | 57.7 | 88.4 |
| Our test server's load at the same processor use | 106 | 79.3617 | 78.0851 | 102.336 |
| Scale against our test server | 1 | 2.3941 | 3.5218 | 0.684 |
| Load at the processor limit (requests per second) | 84.8246 | 203.079 | 298.735 | 57.7703 |
| Design load, winter 2030-31 | 390.339 | 390.339 | 390.339 | 390.339 |
| Servers needed to carry it | 5 | 2 | 2 | 7 |
| Servers needed with one spare | 6 | 3 | 3 | 8 |
| Load on each remaining server | 78.0677 | 195.169 | 195.169 | 55.7626 |
| Processor use on each remaining server (%) | 57.6836 | 61.2338 | 37.6855 | 62.0287 |
| 95 percent of pages within (ms) | 484.145 | 299.858 | 223.227 | 417.779 |
| Ridgeway's claim that one server can carry the whole site |   |   |   |   |
| Design load on one server (requests per second) | 390.339 |   |   |   |
| Its limit at 65 percent, from the tested curve | 298.735 |   |   |   |
| Its limit if use rose in a straight line from 200 requests at 38.7% | 335.917 |   |   |   |
| One server enough? | No | It fails even on the straight-line reading, so two servers do not meet the rule of one spare. |   |   |
| Check on the method: scaled curve against measured points |   |   |   |   |
| Server and load | Measured % | Scaled curve % | Difference |   |
| Scajaquada, 120 requests/s | 33.6 | 33.5912 | -0.0088 |   |
| Scajaquada, 160 requests/s | 46.7 | 47.1844 | 0.4844 |   |
| Ridgeway, 150 requests/s | 28.2 | 28.1143 | -0.0857 |   |
| Ridgeway, 200 requests/s | 38.7 | 38.524 | -0.176 |   |
| Ridgeway, 240 requests/s | 48.4 | 48.3952 | -0.0048 |   |
| Check against production |   |   |   |   |
|   | Requests/s per server | Measured % | Curve % |   |
| February 3, 7:00, four servers | 31.3267 | 20.2 | 20.2287 |   |
| January 27, 7:15, requests completed, four servers | 40.9197 | 27.09 | 26.9438 |   |
| In the worst quarter-hour of the outage the web servers were using about a quarter of their processors. They were waiting, not overloaded. |   |   |   |   |
| This winter on the present servers, once the order fault is repaired (2026-27 peak) |   |   |   |   |
| Load (requests per second in the tested mix) | 239.947 |   |   |   |
| Processor use, four servers (%) | 40.8903 |   |   |   |
| Processor use, one out of service (%) | 59.4836 |   |   |   |
| 95 percent of pages within, one out (ms, web tier test) | 493.911 |   |   |   |
| 95 percent of price look-ups within this winter, extended from last winter's ordinary and cold mornings (ms) | 1128.59 | Straight line through the quarter-hours with 600 to 1,330 sign-ins, outages left out. Over the 500 ms target; orders still go through. |   |   |

**Sheet: Database sizing**

| Database server: processor, memory and response |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The second database server is the same model, so these figures also hold after a failover. |   |   |   |   |   |   |
| 1. Processor |   |   |   |   |   |   |
|   | Present (DB02) | Scajaquada | Ridgeway |   |   |   |
| Highest load tested (sign-ins per minute) | 170 | 240 | 240 |   |   |   |
| Processor use at that load (%) | 74.4 | 26.9 | 39.7 |   |   |   |
| Design load, winter 2030-31, tested mix | 239.608 | 239.608 | 239.608 |   |   |   |
| Processor use at the design load (%) | over 100 | 26.8529 | 39.6284 |   |   |   |
| Load at the processor limit, scaled on DB02 | 154.839 | 510.457 | 359.558 |   |   |   |
| Passes? | No | Yes | Yes |   |   |   |
| Present server this winter (2026-27 peak), processor use (%) | 56.5137 |   |   |   |   |   |
| The replay ran without encryption and without copying each order to the second server. Both add some load; there are about 25 points of processor in hand. |   |   |   |   |   |   |
| 2. Memory and price response (one database server in service) |   |   |   |   |   |   |
| Winter | 2025-26 | 2026-27 | 2027-28 | 2028-29 | 2029-30 | 2030-31 |
| Data read in the morning rush (GB) | 163.3 | 173.098 | 205.502 | 217.832 | 230.902 | 244.756 |
| SQL Server 2022 Standard: share that fits | 0.7838 | 0.7395 | 0.6229 | 0.5876 | 0.5543 | 0.523 |
| SQL Server 2022 Standard: 95 percent within (ms) | 728 | 766.038 | 866.002 | 896.228 | 924.744 | 951.645 |
| SQL Server 2025 Standard: share that fits | 1.5677 | 1.4789 | 1.2457 | 1.1752 | 1.1087 | 1.0459 |
| SQL Server 2025 Standard: 95 percent within (ms) | 302.667 | 303.723 | 372.503 | 410.408 | 461.328 | 509.366 |
| SQL Server 2025 Standard, pricing tables compressed: share that fits | 1.687 | 1.5915 | 1.3405 | 1.2647 | 1.1931 | 1.1255 |
| SQL Server 2025 Standard, pricing tables compressed: 95 percent within (ms) | 301.246 | 302.383 | 321.698 | 362.357 | 400.714 | 448.428 |
| Red = over the 500 ms target. These are readings from Ms. Hughes's runs at 130 sign-ins per minute, matched on the share of the data that fits in memory. The design load is higher, and the runs above 128 GB used an Enterprise evaluation copy, so the result must be proved on SQL Server 2025 Standard … |   |   |   |   |   |   |
| Data that must be trimmed to meet the target in 2030-31 without other change (GB) | 2.8302 |   |   |   |   |   |
| Result for 2030-31, compressed (ms) | 448.428 |   |   |   |   |   |
| Result for 2030-31, not compressed (ms) | 509.366 |   |   |   |   |   |
| Helper: memory runs in order of response (ms) | 298 | 1.9596 |   |   |   |   |
|   | 305 | 1.3717 |   |   |   |   |
|   | 410 | 1.1758 |   |   |   |   |
|   | 560 | 0.9798 |   |   |   |   |
|   | 770 | 0.7348 |   |   |   |   |
| 3. Harbor North database server (nobody lent one; estimate only) |   |   |   |   |   |   |
| Load the present server carries at 65 percent, per processor thread (24 threads) | 6.4516 |   |   |   |   |   |
| vCPUs needed at that speed | 37.1392 |   |   |   |   |   |
| vCPUs quoted / largest on the rate card | 16 | 32 |   |   |   |   |
| A vCPU is one thread, not one core. The 16 quoted are 8 cores, against 12 cores (24 threads) in DB01 today. The corrected option below is priced with 32, the largest offered, which still might not pass. |   |   |   |   |   |   |
| 4. Standard edition: cheapest compliant way to license two 16-core servers for five years |   |   |   |   |   |   |
|   | Packs | License | Assurance, 5 years | Total | First payment |   |
| SQL Server 2025 Standard, live server only, with Software Assurance (recommended) | 8 | 31560 | 39440 | 71000 | 39448 |   |
| SQL Server 2025 Standard, both servers, no Software Assurance | 16 | 63120 | 0 | 63120 | 63120 |   |
| SQL Server 2025 Enterprise, live server only, with Software Assurance | 8 | 120984 | 151240 | 272224 | 151232 |   |
| Licensing both servers without Software Assurance costs less, but extended security updates for SQL Server 2016 are sold only to customers with active Software Assurance (price sheet, note 3). SQL Server 2016 left support on July 14, 2026 and must run until March 2027. |   |   |   |   |   |   |

**Sheet: Options cost**

| Five-year cost of each option |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ms. Williams's rules: before sales tax, not discounted, five years. Quantities in blue can be changed. |   |   |   |   |   |   |   |   |   |
| Quantities | Scajaquada as quoted | Scajaquada corrected | Ridgeway as quoted | Ridgeway revised (RECOMMENDED) | Harbor North as quoted | Harbor North corrected | Harbor North, lowest case | Scajaquada web + Ridgeway database | Ridgeway revised, SQL Enterprise |
| Scajaquada web servers | 4 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| Scajaquada database servers | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Scajaquada installation | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Ridgeway web servers | 0 | 0 | 2 | 3 | 0 | 0 | 0 | 0 | 3 |
| Ridgeway database servers | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 2 | 2 |
| SQL Server Standard, 2-core packs | 16 | 16 | 0 | 8 | 0 | 0 | 0 | 8 | 0 |
| SQL Server Enterprise, 2-core packs | 0 | 0 | 16 | 0 | 0 | 0 | 0 | 0 | 8 |
| SQL packs with Software Assurance | 0 | 16 | 0 | 8 | 0 | 0 | 0 | 8 | 8 |
| Windows Server 2025 licenses | 8 | 8 | 4 | 6 | 0 | 0 | 0 | 6 | 6 |
| Windows licenses with Software Assurance | 0 | 8 | 0 | 6 | 0 | 0 | 0 | 6 | 6 |
| Hosted web servers, 8 vCPU | 0 | 0 | 0 | 0 | 4 | 8 | 8 | 0 | 0 |
| Hosted database servers, 16 vCPU | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| Hosted database servers, 32 vCPU | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 0 |
| Hosted SQL Standard, vCPUs | 0 | 0 | 0 | 0 | 16 | 0 | 32 | 0 | 0 |
| Hosted SQL Enterprise, vCPUs | 0 | 0 | 0 | 0 | 0 | 32 | 0 | 0 | 0 |
| Hosted availability group | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| Hosted service (setup, firewall, circuit) | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| Servers in our own room | 6 | 5 | 4 | 5 | 0 | 0 | 0 | 5 | 5 |
| Five-year cost | Scajaquada as quoted | Scajaquada corrected | Ridgeway as quoted | Ridgeway revised (RECOMMENDED) | Harbor North as quoted | Harbor North corrected | Harbor North, lowest case | Scajaquada web + Ridgeway database | Ridgeway revised, SQL Enterprise |
| Servers | 117000 | 107050 | 96760 | 110240 | 0 | 0 | 0 | 99650 | 110240 |
| Hardware support, years 4 and 5 | 10520 | 9340 | 0 | 0 | 0 | 0 | 0 | 3540 | 0 |
| Installation | 5800 | 5800 | 6500 | 7400 | 0 | 0 | 0 | 12300 | 7400 |
| SQL Server licenses | 63120 | 63120 | 241968 | 31560 | 0 | 0 | 0 | 31560 | 120984 |
| Windows Server licenses | 9408 | 9408 | 4704 | 7056 | 0 | 0 | 0 | 7056 | 7056 |
| Software Assurance, five payments | 0 | 90640 | 0 | 48260 | 0 | 0 | 0 | 48260 | 160060 |
| Hosting fees, 60 months | 0 | 0 | 0 | 0 | 242280 | 635160 | 423960 | 0 | 0 |
| Hosting setup | 0 | 0 | 0 | 0 | 6500 | 6500 | 6500 | 0 | 0 |
| Power, space and upkeep | 34500 | 28750 | 23000 | 28750 | 0 | 0 | 0 | 28750 | 28750 |
| Five-year total | 240348 | 314108 | 372932 | 233266 | 248780 | 641660 | 430460 | 231116 | 434490 |
| Difference from the recommendation | 7082 | 80842 | 139666 | 0 | 15514 | 408394 | 197194 | -2150 | 201224 |
| Payable in the first year (power excluded) | 205848 | 212846 | 349932 | 165908 | 54956 | 133532 | 91292 | 163758 | 277692 |
| First-year order within \$250,000? | Yes | Yes | No, Board | Yes | Yes | Yes | Yes | Yes | No, Board |
| Old platform cover until March 31, 2027 (shown apart) | 18950 | 18950 | 18950 | 18950 | 18950 | 18950 | 18950 | 18950 | 18950 |
| Licenses needed only to qualify for that cover | 38406 | 0 | 38406 | 0 | 38406 | 38406 | 38406 | 0 | 0 |
| First year including old platform cover | 263204 | 231796 | 407288 | 184858 | 112312 | 190888 | 148648 | 182708 | 296642 |
| Does it meet Standard 07? | No: 128 GB limit, hand failover, unlicensed standby | Yes, after the order repair; little margin on web servers | No: two web servers are one short | Yes, with the conditions in the report | No: too small, 128 GB limit, hand failover | Not proved: database server untested | No: 128 GB limit until SQL 2025 is offered | Yes, with little margin on web servers | Yes |
| 1. Scajaquada as quoted leaves out support for years 4 and 5; it is added here so that all options are on five years. |   |   |   |   |   |   |   |   |   |
| 2. Corrected Scajaquada: three web servers (its own web servers would run close to the 65 percent limit with one out), SQL Server 2025, and Software Assurance on all 32 cores of the live server. |   |   |   |   |   |   |   |   |   |
| 3. Software lines in the revised Ridgeway option are dropped from its quotation and bought from Allegheny, because Ridgeway quoted no Software Assurance. |   |   |   |   |   |   |   |   |   |
| 4. Six Windows licenses: five for the new servers and one for WEB-TEST. All six carry Software Assurance because six old servers need extended updates from January 13, 2027. |   |   |   |   |   |   |   |   |   |
| 5. Corrected Harbor North: eight web servers, the largest database server, Enterprise edition (its Standard edition is 2022, limited to 128 GB) and automatic failover. The lowest case assumes Standard edition were enough throughout. |   |   |   |   |   |   |   |   |   |
| 6. Scajaquada web + Ridgeway database: both installation charges are counted in full because neither vendor priced a part installation. If our own staff installed the web servers, the saving would grow by \$5,800. |   |   |   |   |   |   |   |   |   |
| 7. "As quoted" options have no Software Assurance, so the last block adds the smallest license purchase that would let us buy cover for the old servers. |   |   |   |   |   |   |   |   |   |
| Check: vendor totals reproduced from inputs |   |   |   |   |   |   |   |   |   |
| Quotation | Vendor total | From inputs | Difference |   |   |   |   |   |   |
| Scajaquada SQ-20618 | 195328 | 195328 | 0 |   |   |   |   |   |   |
| Ridgeway RC-5527-2 | 349932 | 349932 | 0 |   |   |   |   |   |   |
| Harbor North HN-3391, 60 months | 248780 | 248780 | 0 |   |   |   |   |   |   |

**Sheet: Order**

| The order to be placed on Monday, September 14, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Quantities come from the recommended option on Options cost. Before sales tax. |   |   |   |   |   |
| Order 1. Ridgeway Compute, quotation RC-5527 as a revision 3 (hardware and installation only; valid to October 9, 2026) |   |   |   |   |   |
| Line | Description | Qty | Unit | Price | Amount |
| 1 | RC-1124 web server: 1 x AMD EPYC 9124 (16 cores), 128 GB, 2 x 960 GB NVMe mirrored, 2 x 25 GbE, dual power, 5-year next-business-day support | 3 | server | 13480 | 40440 |
| 2 | RC-1174F database server: 1 x AMD EPYC 9174F (16 cores), 384 GB, 6 x 3.2 TB NVMe, 2 x 25 GbE, dual power, 5-year next-business-day support | 2 | server | 34900 | 69800 |
| 3 | Installation, cabling and operating system build, four servers | 1 | lot | 6500 | 6500 |
| 4 | Installation, third web server | 1 | server | 900 | 900 |
|   | Order 1 total |   |   |   | 117640 |
| Order 2. Allegheny Software Licensing, price sheet ASL-26-08114 (held to October 30, 2026) |   |   |   |   |   |
| Line | Description | Qty | Unit | Price | Amount |
| 1 | SQL Server 2025 Standard, core license | 8 | 2-core pack | 3945 | 31560 |
| 2 | Software Assurance on line 1, first of five yearly payments | 8 | 2-core pack | 986 | 7888 |
| 3 | Windows Server 2025 Standard (five new servers and WEB-TEST) | 6 | 16-core license | 1176 | 7056 |
| 4 | Software Assurance on line 3, first of five yearly payments | 6 | 16-core license | 294 | 1764 |
|   | Order 2 total |   |   |   | 48268 |
| Extended security updates, joined through Allegheny with Order 2 (month to month; stop at March 31, 2027) |   |   |   |   |   |
| Line | Description | Qty | Unit | Price | Amount |
| 5 | SQL Server 2016 Standard, live server DB01, 12 cores: packs x months (July 2026 to March 2027) | 54 | pack-month | 247 | 13338 |
| 6 | Windows Server 2016, six production servers: servers x months (January to March 2027) | 18 | server-month | 34 | 612 |
|   | Extended updates total |   |   |   | 13950 |
| Amount the Committee is asked to approve |   |   |   |   |   |
|   | Order 1, Ridgeway |   |   |   | 117640 |
|   | Order 2, Allegheny |   |   |   | 48268 |
|   | Extended security updates for the old servers |   |   |   | 13950 |
|   | Allowance: hardware support for the old servers, January to March 2027 (no quotation held) |   |   |   | 5000 |
|   | Reserve: extended updates for the standby DB02, only if Allegheny requires them |   |   |   | 13338 |
|   | Total |   |   |   | 198196 |
|   | Ceiling requested |   |   |   | 200000 |
|   | Check: total is within the ceiling, and the ceiling within the Committee's limit |   |   |   | Yes |
|   | Later yearly payments: Software Assurance, each September, 2027 to 2030 |   |   |   | 9652 |
|   | Four later payments together |   |   |   | 38608 |
|   | Check: agrees with first-year cost on Options cost |   |   |   | Yes |

**Sheet: Old platform cover**

| Paid cover for the present servers until they are retired |   |   |   |   |   |
|---|---|---|---|---|---|
| Shown apart from the five-year comparison, as Ms. Williams asked. |   |   |   |   |   |
|   | Quantity | Months | Price a month | Amount | Reason |
| Last month of use | 2027-03-31 |   |   |   |   |
| SQL Server 2016 updates, live server DB01 (2-core packs) | 6 | 9 | 247 | 13338 | 12 cores. Backdated to July 15, 2026; July is counted as a full month. |
| Reserve only: the same for the standby DB02 | 6 | 9 | 247 | 13338 | Expected to be nil: a standby under Software Assurance should not need its own. Allegheny to confirm. Not in the total. |
| Windows Server 2016 updates, WEB01-04, DB01, DB02 | 6 | 3 | 34 | 612 | Support ends January 12, 2027. WEB-TEST is switched off by then and rebuilt later. |
| Allowance: hardware support, January to March 2027 |   |   |   | 5000 | No quotation held. |
| Total, DB02 reserve not included |   |   |   | 18950 |   |
| Check: new SQL packs with Software Assurance cover DB01 | Yes |   |   |   |   |
| Check: new Windows licenses with Software Assurance cover the six old servers | Yes |   |   |   |   |
| Each month of delay beyond March 2027 adds |   |   |   | 1686 |   |
| Until the move, the new licenses are assigned to the old servers. The new servers are built and tested on Microsoft evaluation and Developer copies, then given their licenses on March 20. Allegheny is to confirm this use in writing. |   |   |   |   |   |

**Sheet: Sensitivity**

| If an assumption is wrong: the recommended order in the winter of 2030-31 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row changes one or two things. Blue figures can be changed. One server of each kind is out of service. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Visit growth | Ohio | App price calls | Peak change | Data growth | Data saved | Sign-ins | Web CPU % | Database CPU % | Data (GB) | Price response (ms) | Result |
| Base case | 0.07 | 0.12 | 0.3 | 0 | 0.06 | 0.1 | 3063.17 | 37.509 | 39.6269 | 227.445 | 448.428 | Passes |
| No table compression | 0.07 | 0.12 | 0.3 | 0 | 0.06 | 0 | 3063.17 | 37.509 | 39.6269 | 244.756 | 509.366 | Price response |
| Visits grow 10 percent a year | 0.1 | 0.12 | 0.3 | 0 | 0.06 | 0.1 | 3517.35 | 44.2436 | 46.2438 | 227.445 | 448.428 | Passes |
| A morning 20 percent busier than January 27 | 0.07 | 0.12 | 0.3 | 0.2 | 0.06 | 0.1 | 3675.81 | 46.8809 | 48.8229 | 227.445 | 448.428 | Passes |
| Ohio adds 20 percent, not 12 | 0.07 | 0.2 | 0.3 | 0 | 0.06 | 0.1 | 3281.97 | 40.4382 | 42.8146 | 243.691 | 505.866 | Price response |
| App adds 60 percent, not 30 | 0.07 | 0.12 | 0.6 | 0 | 0.06 | 0.1 | 3063.17 | 41.6571 | 46.2194 | 227.445 | 448.428 | Passes |
| Rush data grows 8 percent a year | 0.07 | 0.12 | 0.3 | 0 | 0.08 | 0.1 | 3063.17 | 37.509 | 39.6269 | 249.727 | 525.303 | Price response |
| Rush data grows 8 percent, compression saves 30 percent | 0.07 | 0.12 | 0.3 | 0 | 0.08 | 0.3 | 3063.17 | 37.509 | 39.6269 | 211.713 | 392.084 | Passes |
| Growth 10 percent and morning 20 percent busier | 0.1 | 0.12 | 0.3 | 0.2 | 0.06 | 0.1 | 4220.82 | 56.0795 | 58.0636 | 227.445 | 448.428 | Passes |
| The processors have about 50 percent in hand. Memory is the tight point: if the rush data grows faster than Mr. Garza expects, price look-ups slow before anything else does. Compression is the first answer. |   |   |   |   |   |   |   |   |   |   |   |   |
| Price response does not change here with visits, because Ms. Hughes ran the memory tests at one load only. That is the main thing to prove in the parallel run. |   |   |   |   |   |   |   |   |   |   |   |   |

… (2 more sheets in the original file: Standard 07 check, Quarter-hour data)

## BranchLine\_Capital\_Committee\_Report.docx

[Open the file](output/BranchLine_Capital_Committee_Report.docx) · Word document, 155 KB

**To** Capital Committee; Mr. Gerald Perry, Chair

**From** Carolyn Sorensen, Director of Digital Commerce

**For** Meeting of Thursday, September 10, 2026

**Costs** US dollars, before sales tax, not discounted

#### 1. Recommendation

**Buy five servers from Ridgeway Compute, in a changed version of its proposal, and the Microsoft licenses from Allegheny Software Licensing.** I ask the Committee to approve up to **\$200,000**, payable in the first year. The five-year cost is **\$233,266**, plus \$18,950 to keep the present servers covered until they are retired.

Two other facts matter as much as the purchase:

- **New servers alone would not have prevented January 26 and 27.** A fault in BranchLine's order software stopped the orders. It would have stopped them on every platform we were offered. We plan to repair it on the present servers by September 25. The repair needs no purchase.

- **The new servers cannot be in service before this heating season.** No vendor can deliver in time for the required three-week trial before our October 19 freeze. They go into service on March 20-21, 2027. Until then, the repair is what protects us.

#### 2. What stopped the orders

Each order takes the next order number and locks it. BranchLine then asks the ERP to check the customer's credit, which takes about one second. Every other order waits until that order is finished. BranchLine can therefore take one order about every 1.25 seconds, or 723 in a quarter-hour. On January 27 customers wanted to place up to 975.

(picture: Line chart for January 27. Orders customers would normally place rise to 975 in a quarter-hour, while completed orders level off at about 723, the most the software can take.)

**Figure 1.** Completed orders stuck at the software's limit while demand rose above it. Normal demand is half an order for each customer sign-in.

The servers were not short of power. In the worst quarter-hour the web servers used 27 percent of their processors and the database server 36 percent. Between 6:15 and 8:15 that morning, 1,631 order attempts gave up after waiting 30 seconds. As customers tried again, waiting orders tied up the web servers and the pages failed too.

The incident log blames cold-weather traffic, and Mr. Garza suspected slow disks. His own records settle the point: from 6:00 to 8:00, time spent waiting for this lock grew sixteen times as much as time spent waiting for disks.

| **Most orders in a quarter-hour**              | **Software as it is** | **Enough for January 27 (975)?** |
|------------------------------------------------|-----------------------|----------------------------------|
| Present servers                                | 723                   | No                               |
| Scajaquada servers                             | 806                   | No                               |
| Ridgeway servers                               | 829                   | No                               |
| Harbor North hosting (the ERP is farther away) | 672                   | No                               |
| **Present servers with the repair**            | **About 3,900**       | **Yes, and for 2030-31 (1,532)** |

The repair checks credit first and takes the order number last, so no order waits on another's credit check. It must be tested with a credit check that takes a full second. The July server tests used one that answered at once, so they could not show this fault.

#### 3. What the new platform must carry

IT Standard 07 sizes a platform for the busiest quarter-hour of the last three winters, grown to the last winter of its five-year life, with any one server out of service. I used January 27, 7:15 to 7:30, and Ms. Lane's forecast: 7 percent a year, 12 percent for Ohio, and 30 percent more price look-ups from the job-site app.

| **Busiest quarter-hour**                       | **Last winter** | **2030-31** | **Increase** |
|------------------------------------------------|-----------------|-------------|--------------|
| Customer sign-ins                              | 1,950           | 3,063       | 57%          |
| Orders                                         | 975             | 1,532       | 57%          |
| Web server load (requests a second, as tested) | 224             | 390         | 74%          |
| Database load (sign-ins a minute, as tested)   | 130             | 240         | 84%          |
| Data read during the morning rush              | 163 GB          | 245 GB      | 50%          |

I counted sign-ins, not web requests. On January 27 refreshing and resubmitting raised the request count by about a third; they do not create new sign-ins.

#### 4. What we should buy

The order is three web servers and two database servers from Ridgeway, with Microsoft SQL Server 2025 **Standard** edition. It changes Ridgeway's proposal in three ways:

- **Three web servers, not two.** Ridgeway says one server can carry the whole site. At our 65 percent processor limit, one carries about 299 requests a second, and we need 390. With two servers, losing one would leave us short.

- **Standard edition, not Enterprise.** Ridgeway chose Enterprise because the 2022 Standard edition can use only 128 GB of memory. The 2025 Standard edition can use 256 GB, and the morning rush will need 245 GB by 2030-31. Standard also includes the encryption and the automatic failover we need. This cuts SQL Server from \$241,968 to \$71,000 over five years.

- **Automatic failover to the second database server.** Every order is written to both servers before it is confirmed. If one fails, the other takes over without staff. Today a failover is done by hand; the last rehearsal took 47 minutes.

| **Standard 07 requirement, one server out, winter 2030-31** | **Target**       | **Expected**                                              |
|-------------------------------------------------------------|------------------|-----------------------------------------------------------|
| Web server processor use                                    | 65% or less      | 38%                                                       |
| Database server processor use                               | 65% or less      | 40%                                                       |
| 95 percent of price and availability look-ups               | Within 500 ms    | 448 ms with the pricing tables compressed; 509 ms without |
| 95 percent of orders, after the repair                      | Within 2,500 ms  | About 1,500 ms                                            |
| Committed orders lost; time to recover                      | None; 10 minutes | None; automatic, to be proved in rehearsal                |

Processors have about half their limit in hand. **Memory is the tight point.** Price look-ups meet the target through 2029-30 without further work and miss it narrowly in the last winter. Compressing the pricing tables, which Standard edition includes, should close the gap; we estimate that a 10 percent saving is more than enough. We will measure the saving before customers are moved.

#### 5. Cost, and why not the others

These totals follow Ms. Williams's rules: equipment, installation, licenses, five years of support and maintenance, hosting, and \$1,150 per server per year for servers in our own room. "Corrected" means changed to try to meet Standard 07.

| **Option**                                        | **Order payable in first year** | **Five-year cost** | **Meets Standard 07?**                   |
|---------------------------------------------------|---------------------------------|--------------------|------------------------------------------|
| **Ridgeway, revised (recommended)**               | **\$165,908**                   | **\$233,266**      | **Yes, subject to section 8**            |
| Ridgeway, as quoted                               | \$349,932                       | \$372,932          | No: one web server short                 |
| Scajaquada, as quoted\*                           | \$205,848                       | \$240,348          | No: memory, failover and standby license |
| Scajaquada, corrected                             | \$212,846                       | \$314,108          | Yes                                      |
| Harbor North, as quoted                           | \$54,956                        | \$248,780          | No: too small; memory; failover by hand  |
| Harbor North, corrected                           | \$133,532                       | \$641,660          | Not proved                               |
| Scajaquada web servers, Ridgeway database servers | \$163,758                       | \$231,116          | Yes, with little margin                  |

\*Support for years 4 and 5 added; Scajaquada quoted three years.

**Scajaquada.** Its database server has 32 cores, twice what we need, and SQL Server is licensed by the core. Its quotation relies on 512 GB of memory, but the edition quoted can use only 128 GB. It leaves the standby unlicensed and the failover manual. Corrected, it costs \$80,842 more than my recommendation.

**Ridgeway as quoted.** Its SQL Server licenses alone cost \$241,968. At \$349,932 it would go to the Board on December 9, two months after the quotation expires. It also falls short with one web server out.

**Harbor North.** A hosted "vCPU" is half a processor core. The 16 quoted for the database are 8 cores; our present server has 12. We would need eight web servers, not four, and at least the largest database server on its list, which nobody has tested. Its 2022 Standard edition has the same 128 GB limit, so Enterprise is needed, and the total reaches \$641,660. Even if Standard edition were enough, the cost would be \$430,460.

**Mixed order.** Scajaquada web servers would save \$2,150, or about \$8,000 if our own staff installed them. They would run at 61 percent with one out, against a limit of 65, and we would have two hardware vendors. I do not think the saving is worth it.

#### 6. When the work will happen

If orders go out on September 14, Scajaquada's servers arrive October 19, Ridgeway's November 9, and Harbor North is ready November 23. All fall inside the freeze of October 19 to March 14, when no server carrying BranchLine may be replaced. New servers may be installed and tested during the freeze.

**This winter.** With the repair, the present servers should be able to take the orders of another January 27, even with one web server out: about 59 percent processor use on the web servers and 57 percent on the database server. Price look-ups will be slow at the peak, at about one second against a half-second target. Ms. Hughes should confirm this by test before October 16.

| **Date**                  | **Step**                                                                          | **Lead**                           |
|---------------------------|-----------------------------------------------------------------------------------|------------------------------------|
| September 14              | Both orders placed; paid security updates for the old servers begin               | Purchasing                         |
| By September 25           | Order repair in service on the present servers                                    | Digital Commerce; Ms. Hughes tests |
| By October 9              | BranchLine moved to .NET 10. October 16 is the last working day before the freeze | Digital Commerce                   |
| November 9-20             | Servers arrive and are installed                                                  | Ridgeway; Mr. Alvarez              |
| November 23 - February 19 | Databases built; encryption, failover, compression and full-load tests            | Mr. Garza; Ms. Hughes              |
| February 22 - March 19    | Old and new run side by side (three weeks required, four planned)                 | All                                |
| **March 20-21**           | **Customers moved to the new servers.** Reserve weekend: March 27-28              | Mr. Alvarez's weekend crew         |
| March 31                  | Old servers retired; their paid cover stops                                       | Mr. Alvarez                        |
| April 2027                | Ohio branches join                                                                | Ms. Lane                           |

#### 7. Security and licenses

The February auditors will ask about every product past its support date. SQL Server 2016 is already past its date and Ms. Okafor has received no exception request, so a signed exception is needed now. The plan for each product is:

| **Product**         | **Support ends**       | **Until March 2027**                                                  | **After**                      |
|---------------------|------------------------|-----------------------------------------------------------------------|--------------------------------|
| SQL Server 2016     | July 14, 2026 (passed) | Paid updates, backdated to July 15; signed exception until they start | SQL Server 2025                |
| ASP.NET Core 8      | November 10, 2026      | Move to .NET 10 by October 9                                          | .NET 10; next move due in 2028 |
| Server hardware     | December 31, 2026      | Three months of support; price needed                                 | Five years of support          |
| Windows Server 2016 | January 12, 2027       | Paid updates from January 13                                          | Windows Server 2025            |

Paid updates are sold only to customers with Software Assurance, Microsoft's yearly maintenance. It must be bought with the license and also covers the standby database server. Our present standby has had no license cover since our last Software Assurance ended on September 30, 2019. This order corrects that. The sixth Windows license is for the test server; six are also needed to cover the six old servers. Our records do not show support dates for the IBM database driver or the security and backup agents. Their owners should give these to Ms. Okafor before the audit.

#### 8. What must still be confirmed

- **Before the order, in writing from Allegheny:** that SQL Server 2025 Standard can use 256 GB of memory and 32 cores; that eight packs with Software Assurance cover the standby; that the old standby needs no paid updates of its own; and that the new servers may be built on Microsoft's evaluation and developer copies until March 20. The 256 GB limit comes from Microsoft's published terms, not from our quotations. The design depends on it.

- **Before the order, from Ridgeway:** a revision 3 with three web servers and no software, at the prices already quoted.

- **By December, from Mr. Alvarez:** a price for hardware support on the old servers from January to March. We have none. I have allowed \$5,000, which is an estimate.

- **Before customers are moved:** price look-ups within 500 ms at the full 2030-31 load, on the edition we are buying. Ms. Hughes tested the larger memory on an Enterprise trial copy and at a lower load. If the target were missed, the fallback is Enterprise edition, at about \$201,000 more over five years if bought from the start.

#### 9. The order for September 14

**Order 1. Ridgeway Compute**, quotation RC-5527 (revision 3 to be issued). Valid to October 9, 2026. Net 45 days from delivery.

| **Item**                                                                                | **Qty** | **Unit** | **Price** | **Amount**    |
|-----------------------------------------------------------------------------------------|---------|----------|-----------|---------------|
| RC-1124 web server: EPYC 9124, 16 cores, 128 GB, 2 x 960 GB NVMe, 5-year support        | 3       | Server   | \$13,480  | \$40,440      |
| RC-1174F database server: EPYC 9174F, 16 cores, 384 GB, 6 x 3.2 TB NVMe, 5-year support | 2       | Server   | \$34,900  | \$69,800      |
| Installation, cabling and system build, four servers                                    | 1       | Lot      | \$6,500   | \$6,500       |
| Installation, third web server                                                          | 1       | Server   | \$900     | \$900         |
| **Order 1 total**                                                                       |         |          |           | **\$117,640** |

**Order 2. Allegheny Software Licensing**, price sheet ASL-26-08114. Held to October 30, 2026.

| **Item**                                                                            | **Qty** | **Unit**        | **Price** | **Amount**   |
|-------------------------------------------------------------------------------------|---------|-----------------|-----------|--------------|
| SQL Server 2025 Standard, core license                                              | 8       | 2-core pack     | \$3,945   | \$31,560     |
| Software Assurance for SQL Server, first yearly payment                             | 8       | 2-core pack     | \$986     | \$7,888      |
| Windows Server 2025 Standard                                                        | 6       | 16-core license | \$1,176   | \$7,056      |
| Software Assurance for Windows Server, first yearly payment                         | 6       | 16-core license | \$294     | \$1,764      |
| **Order 2 total**                                                                   |         |                 |           | **\$48,268** |
| Paid updates, SQL Server 2016 Standard: 6 packs x 9 months, July 2026 to March 2027 | 54      | Pack-month      | \$247     | \$13,338     |
| Paid updates, Windows Server 2016: 6 servers x 3 months, January to March 2027      | 18      | Server-month    | \$34      | \$612        |
| **Paid updates total, billed monthly**                                              |         |                 |           | **\$13,950** |

#### 10. What the Committee is asked to approve

1.  **Spending of up to \$200,000, payable in the first year**, made up as follows:

| **Part**                                                                   | **Amount**    |
|----------------------------------------------------------------------------|---------------|
| Order 1, Ridgeway                                                          | \$117,640     |
| Order 2, Allegheny                                                         | \$48,268      |
| Paid security updates for the old servers, to March 31, 2027               | \$13,950      |
| Allowance for hardware support on the old servers (no quotation yet)       | \$5,000       |
| Reserve: paid updates for the old standby, only if Allegheny requires them | \$13,338      |
| **Total, within the \$200,000 requested**                                  | **\$198,196** |

2.  **Software Assurance of \$9,652 a year** in each September from 2027 to 2030, \$38,608 in all. It is included in the five-year cost.

3.  **Service on March 20-21, 2027**, not before this heating season, with the order repair and the move to .NET 10 completed before October 19.

The full calculations are in the workbook that accompanies this report.
