# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Link\_Review\_2026-11.xlsx

[Open the file](output/Link_Review_2026-11.xlsx) · Excel workbook, 643 KB

**Sheet: Summary**

| Link review: November 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| For the ops meeting, Monday 2026-12-07, 09:00. Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |
| 12 links reviewed. 6 OK, 3 Watch, 3 Act. One link needs a climb. Two licensed links need more capacity and are past their start date. |   |   |   |   |   |   |   |   |   |
|   | Link | Status | 95th (Mbps) | Delivered capacity (Mbps) | Used | Verdict | Cause and evidence | Do now | Change: month the limit is reached, and start-by date |
| 1 | VDC-SDH | Act | 481.1 | 575 | 0.8367 | Adjust now:<br>ON THE MAST | Dish knocked out of line, most likely by the 64 mph gust of Nov 14, 04:22. In that hour both ends fell about 15 dB and have not come back; speed went from 880 to 575. Both fell alike and no other link on either mast moved, so it is not weather or a radio. | Ravi, Tue Dec 15: climb, re-aim to -42 dBm at both ends. Start at VDC, then SDH if needed. Desk: EVE-1 on at VDC for this link until then. | None. Once re-aimed it is at 55%, and the limit is beyond 12 months. |
| 2 | KGL-LPZ | Act | 123.5 | 144 | 0.8576 | Adjust now:<br>from the desk | Interference at LPZ from the camera contractor's new 5 GHz dishes, 2 m below ours since Nov 6. Every evening from 17:00, SNR at LPZ drops from 31 to 21 dB with level unchanged. Speed 240 to 144, loss 1.5%, 7 tickets. | Ravi, by Wed Dec 9: scan at LPZ after 17:00, move off 5785 MHz to the cleanest 40 MHz channel, check the same evening. No climb. If no channel is clean, the landlord has to get the contractor to move theirs. | None. On a clean channel it is at 51%, and the limit is beyond 12 months. |
| 3 | VDC-TJV | Act | 713.6 | 880 | 0.8109 | Adjust now (desk)<br>and change: start now | Outgrown, not broken: radio is on design and at full speed. Up 23 Mbps a month, about 60% of it La Crescenta, which comes through this link (66 subscribers in March, 131 now). | Ravi: EVE-1 on at VDC for this link, and leave it on until the new capacity is in. It buys time only. | Reached Nov 2026. Start-by was Jun 1, 2026. Started Dec 7, it is in by May 7, 2027, with the line at 97% of capacity. |
| 4 | TJV-LCR | Watch | 287.1 | 440 | 0.6525 | Change:<br>start now | La Crescenta sign-ups, up 15 Mbps a month. Radio is clean. | No adjustment. Give Raul this one together with VDC-TJV. | Apr 2027. Start-by was Nov 1, 2026. Started Dec 7, it is in by May 7, 2027, with the line at 86%. |
| 5 | TRANSIT-A | Watch | 2078.1 | 2250 | 0.9236 | Change:<br>notice this month | Growth, 50 Mbps a month, about half of it through VDC-TJV. Figures are against the 2,250 commit. Billed 95th is 2,082.7. | No adjustment. Decide the new commit and who sends the notice. | Mar 2027. Written notice to Basin Lightwave by Dec 31, 2026, effective Mar 1. |
| 6 | VDC-KGL | Watch | 456.3 | 720 | 0.6338 | Change:<br>start Feb 1 | Growth at Kagel Canyon, 16 Mbps a month since July; Lopez Canyon is only 1 of it. Radio is clean. | Nothing now. | Jul 2027. Start by Feb 1, 2027. |
| 7 | HQF-VDC | OK | 1903.1 | 4800 | 0.3965 | Fine | Rain on Nov 21 cut it to 1,150 for two hours. |   | Beyond 12 months. |
| 8 | BUR-LTN | OK | 215.8 | 720 | 0.2997 | Fine | Planned outage Nov 10 to 12 left out. |   | Beyond 12 months. |
| 9 | SDH-LVT | OK | 190 | 440 | 0.4318 | Fine | Evening slowness at LVT comes from VDC-SDH. |   | Beyond 12 months. |
| 10 | TJV-BTJ | OK | 95.1 | 200 | 0.4755 | Fine |   |   | Beyond 12 months. |
| 11 | TRANSIT-B | OK | 356.3 | 1000 | 0.3563 | Fine | Busier direction is up. |   | Beyond 12 months. |
| 12 | LTN-VDC | OK | 0.9 | 360 | 0.0025 | Fine | Standby. Carried LTN Nov 10 to 12 at up to 232 Mbps. |   | Beyond 12 months. |
| Hands on a mast, Tue Dec 15 |   |   |   |   |   |   | From the desk, this week | To agree on Monday |   |
| VDC-SDH only. If the level does not come back at VDC, the other dish is at SDH, so keep the day clear for both masts. |   |   |   |   |   |   | 1. KGL-LPZ: new channel.  2. VDC-TJV: EVE-1 on, stays on.<br>3. VDC-SDH: EVE-1 on, off again after the re-aim. | 1. Raul starts VDC-TJV and TJV-LCR now, as one job.<br>2. Who sends the Basin Lightwave notice, and for how much. |   |
| Order: status, then number of measures at Act and Watch; links marked for change by start-by date. Limits are NOC-02: 80% of delivered capacity, 100% of commit. Figures trace back through the Links sheet. |   |   |   |   |   |   |   |   |   |

**Sheet: Links**

| Link | Busier direction | 95th (Mbps) | Delivered capacity or commit (Mbps) | Utilization | Busy-hour loss added (%) | Busy-hour RTT added (ms) | RSL below design (dB) | Status | Comment |
|---|---|---|---|---|---|---|---|---|---|
| TRANSIT-A | down | 2078.1 | 2250 | 0.9236 |   |   |   | Watch | Against commit. Billed 95th 2,082.7, failover included. Change: commit is reached in March 2027; written notice by 2026-12-31. |
| TRANSIT-B | up | 356.3 | 1000 | 0.3563 |   |   |   | OK | Fine. Up is the busier direction because of the overnight dailies. |
| HQF-VDC | down | 1903.1 | 4800 | 0.3965 | 0.008 | 0 | 0.1686 | OK | Fine. Rain on 11-21 cut it to 1,150 Mbps from 14:00 to 16:00; traffic was held near 1,090 with 1 to 2% loss. At 52% of capacity by November 2027. |
| VDC-KGL | down | 456.3 | 720 | 0.6338 | 0.012 | 0 | 0.1 | Watch | Change: reaches 80% in July 2027; start by 2027-02-01. Kagel Canyon growth, radio is clean. Trend is since LVT moved off. |
| KGL-LPZ | down | 123.5 | 144 | 0.8576 | 1.4843 | 8.7 | 0.2629 | Act | Adjust now, from the desk: interference at the LPZ end every evening since 11-06. Move the channel. 51% of capacity once it is clear. |
| VDC-TJV | down | 713.6 | 880 | 0.8109 | 0.1037 | 5.3 | 0.4714 | Act | Adjust now and change: outgrown, radio is healthy. EVE-1 on now. Start date was 2026-06-01, so start the change now. |
| TJV-BTJ | down | 95.1 | 200 | 0.4755 | 0.0437 | 0 | 0.5171 | OK | Fine. |
| TJV-LCR | down | 287.1 | 440 | 0.6525 | 0.0523 | 0.1 | -0.16 | Watch | Change: reaches 80% in April 2027; start date was 2026-11-01, so start now. La Crescenta sign-ups. Radio is clean. |
| VDC-SDH | down | 481.1 | 575 | 0.8367 | 0.8051 | 5.4 | 14.1514 | Act | Adjust now, on the mast: dish out of line since the wind of 11-14 04:22. Re-aim on 12-15. 55% of capacity once it is back. |
| SDH-LVT | down | 190 | 440 | 0.4318 | -0.0751 | 0 | 0.0429 | OK | Fine. Its evening slowness comes from VDC-SDH in front of it. Negative loss is probe noise. |
| BUR-LTN | down | 215.8 | 720 | 0.2997 | 0.012 | 0 | 0.4171 | OK | Fine. Planned outage 11-10 to 11-12 left out. |
| LTN-VDC | down | 0.9 | 360 | 0.0025 |   |   | 0.2371 | OK | Standby. Carried LTN 11-10 to 11-12, peak 232 Mbps of 360, left out of the 95th. |

**Sheet: Charts**

- Links that are not OK
- Monthly 95th in Mbps, the straight line through it to November 2027, and the limit. The July steps on VDC-SDH and VDC-KGL are LVT moving from one to the other.
- What went wrong on the two links that need an adjustment to get their capacity back

**Sheet: Outlook**

| Looking ahead: when each link reaches its limit and when work must start |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight line through the monthly 95ths on the History sheet. Start by = the 1st of the month the line reaches the limit, less the lead time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link | Line fitted from | Months used | Mbps per month | November on the line | Limit is a share of | That figure (Mbps) | Limit share | Limit (Mbps) | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 |
| TRANSIT-A | 2025-12-01 | 12 | 49.9094 | 2070.68 | commit | 2250 | 1 | 2250 | 2070.68 | 2120.59 | 2170.5 | 2220.41 | 2270.31 | 2320.22 | 2370.13 |
| TRANSIT-B | 2025-12-01 | 12 | 1.2409 | 356.817 | nominal (fiber) | 1000 | 0.8 | 800 | 356.817 | 358.058 | 359.298 | 360.539 | 361.78 | 363.021 | 364.262 |
| HQF-VDC | 2025-12-01 | 12 | 48.8304 | 1909.84 | delivered | 4800 | 0.8 | 3840 | 1909.84 | 1958.67 | 2007.5 | 2056.33 | 2105.16 | 2153.99 | 2202.82 |
| VDC-KGL | 2026-07-01 | 5 | 15.91 | 457.78 | delivered | 720 | 0.8 | 576 | 457.78 | 473.69 | 489.6 | 505.51 | 521.42 | 537.33 | 553.24 |
| KGL-LPZ | 2025-12-01 | 12 | 1.4364 | 124.2 | nominal, fix due | 240 | 0.8 | 192 | 124.2 | 125.636 | 127.073 | 128.509 | 129.946 | 131.382 | 132.818 |
| VDC-TJV | 2025-12-01 | 12 | 23.4916 | 714.704 | delivered | 880 | 0.8 | 704 | 714.704 | 738.196 | 761.687 | 785.179 | 808.67 | 832.162 | 855.654 |
| TJV-BTJ | 2025-12-01 | 12 | 0.4958 | 95.0603 | delivered | 200 | 0.8 | 160 | 95.0603 | 95.5561 | 96.0519 | 96.5477 | 97.0435 | 97.5393 | 98.0351 |
| TJV-LCR | 2025-12-01 | 12 | 14.9755 | 287.999 | delivered | 440 | 0.8 | 352 | 287.999 | 302.974 | 317.95 | 332.925 | 347.901 | 362.876 | 377.852 |
| VDC-SDH | 2026-07-01 | 5 | 5.15 | 483.5 | nominal, fix due | 880 | 0.8 | 704 | 483.5 | 488.65 | 493.8 | 498.95 | 504.1 | 509.25 | 514.4 |
| SDH-LVT | 2026-07-01 | 5 | 2.01 | 190.78 | delivered | 440 | 0.8 | 352 | 190.78 | 192.79 | 194.8 | 196.81 | 198.82 | 200.83 | 202.84 |
| BUR-LTN | 2025-12-01 | 12 | 3.079 | 216.385 | delivered | 720 | 0.8 | 576 | 216.385 | 219.464 | 222.543 | 225.622 | 228.701 | 231.78 | 234.859 |
| LTN-VDC | 2025-12-01 | 12 | 0.0003 | 0.8769 | delivered | 360 | 0.8 | 288 | 0.8769 | 0.8773 | 0.8776 | 0.878 | 0.8783 | 0.8787 | 0.879 |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VDC-KGL, VDC-SDH and SDH-LVT are fitted from July 2026 only, because LVT moved from KGL to SDH on 2026-06-30. Five points make a looser fit than twelve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VDC-SDH and KGL-LPZ use nominal capacity because the shortfall is being fixed in December. If a fix fails, use delivered capacity: both are over the limit today. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VDC-TJV: the line crosses 704 Mbps (80%) in November 2026 and 880 Mbps (100%) in July 2027. NOC-02 gives a start date of 2026-06-01, so it is six months late. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TJV-LCR feeds through VDC-TJV, so more capacity at LCR needs more capacity on VDC-TJV as well. Both take the 5-month licensed lead time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LTN-VDC is a standby, so its trend says nothing. Its job is to carry BUR-LTN, whose November 95th is 60% of its 360 Mbps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TRANSIT-A if the commit is not raised |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Over commit (Mbps) | Burst cost (\$) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-03-01 | 20.3147 | 17.2675 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-04-01 | 70.2241 | 59.6905 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-05-01 | 120.134 | 102.114 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-06-01 | 170.043 | 144.537 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-07-01 | 219.952 | 186.96 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-08-01 | 269.862 | 229.383 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-09-01 | 319.771 | 271.806 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-10-01 | 369.681 | 314.229 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-11-01 | 419.59 | 356.652 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Estimate on the straight line. The inventory gives the burst price but not the price of a higher commit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: History**

| Monthly 95th percentile, busier direction, Mbps |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Month number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| Link | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 |
| TRANSIT-A | 1472.8 | 1538.4 | 1552.4 | 1642.1 | 1667.1 | 1708.2 | 1767.7 | 1813.4 | 1869.9 | 1923.3 | 1974.8 | 2018.7 | 2078.1 |
| TRANSIT-B | 346.4 | 339 | 342.9 | 349 | 349.4 | 346.4 | 351 | 351.4 | 356.2 | 351.3 | 354.3 | 352.7 | 356.3 |
| HQF-VDC | 1301.9 | 1380.6 | 1422 | 1463.7 | 1500.2 | 1573.3 | 1605.7 | 1668.3 | 1750.9 | 1759.4 | 1821.2 | 1846.9 | 1903.1 |
| VDC-KGL | 439.1 | 451.6 | 471.5 | 490 | 508.5 | 525.8 | 537.6 | 557.6 | 394.3 | 409.8 | 424.5 | 444.9 | 456.3 |
| KGL-LPZ | 106.1 | 109.2 | 110.2 | 110.2 | 112.6 | 114 | 114.6 | 117.1 | 119.2 | 119.8 | 122.1 | 123.1 | 123.5 |
| VDC-TJV | 426.7 | 458.6 | 480 | 499.8 | 523.8 | 549.5 | 579.9 | 596.4 | 622.3 | 639.3 | 672.7 | 690.1 | 713.6 |
| TJV-BTJ | 89.6 | 89.4 | 90.1 | 91.1 | 90.7 | 91.1 | 93 | 92.1 | 93.7 | 93.3 | 93.9 | 94.5 | 95.1 |
| TJV-LCR | 108.9 | 123.2 | 138 | 154.1 | 168.1 | 182.7 | 198 | 214.1 | 227.2 | 242.1 | 257.9 | 275.1 | 287.1 |
| VDC-SDH | 244.3 | 248.7 | 251.7 | 258 | 258.4 | 265.7 | 270.9 | 269.1 | 462.3 | 468.2 | 472.3 | 482.1 | 481.1 |
| SDH-LVT |   |   |   |   |   |   |   |   | 183.1 | 183.7 | 187 | 190 | 190 |
| BUR-LTN | 179.6 | 181.8 | 186.2 | 186.6 | 195.1 | 193.2 | 199.2 | 200.5 | 204.9 | 205.9 | 209.8 | 214.4 | 215.8 |
| LTN-VDC | 0.8 | 0.9 | 0.9 | 0.8 | 0.9 | 0.9 | 0.9 | 0.8 | 0.9 | 0.8 | 0.9 | 0.9 | 0.9 |
| LVT moved from KGL to SDH on 2026-06-30. Before July its traffic is in VDC-KGL; from July it is in VDC-SDH. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SDH-LVT has no figures before July 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TRANSIT-B is the up direction in every month. All other links are down. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same method all 13 months (NOC-02). November 2025 to October 2026 copied unchanged from the October review; November 2026 is from the 95th sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From December, EVE-1 will hold down the evening figures on VDC-TJV, and on TJV-LCR behind it. A flatter line there will not mean demand has stopped growing. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Status check**

| Status of each measure, and the worst of them |   |   |   |   |   |
|---|---|---|---|---|---|
| Limits from NOC-02 section 3, on the Limits sheet. Blank = not measured on that link. |   |   |   |   |   |
| Link | Utilization | Loss added | RTT added | RSL below design | Link status |
| TRANSIT-A | Watch |   |   |   | Watch |
| TRANSIT-B | OK |   |   |   | OK |
| HQF-VDC | OK | OK | OK | OK | OK |
| VDC-KGL | Watch | OK | OK | OK | Watch |
| KGL-LPZ | Act | Act | OK | OK | Act |
| VDC-TJV | Act | OK | OK | OK | Act |
| TJV-BTJ | OK | OK | OK | OK | OK |
| TJV-LCR | Watch | OK | OK | OK | Watch |
| VDC-SDH | Act | Watch | OK | Act | Act |
| SDH-LVT | OK | OK | OK | OK | OK |
| BUR-LTN | OK | OK | OK | OK | OK |
| LTN-VDC | OK |   |   | OK | OK |

**Sheet: 95th**

| 95th percentile: how each figure was reached |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counts come from traffic\_5min\_2026-11.csv. The 95th is the sample at rank "dropped + 1" in the Top samples sheet, highest first. |   |   |   |   |   |   |   |   |   |
| Link | Direction | Samples in the month | Blank | In a logged outage or failover | Above line rate | Samples used | Dropped (top 5%) | 95th (Mbps) | Highest sample used |
| TRANSIT-A | down | 8640 | 42 | 680 | 0 | 7918 | 395 | 2078.1 | 2359.3 |
| TRANSIT-A | up | 8640 | 42 | 680 | 0 | 7918 | 395 | 206.7 | 236.5 |
| TRANSIT-B | down | 8640 | 42 | 680 | 0 | 7918 | 395 | 258.6 | 296.5 |
| TRANSIT-B | up | 8640 | 42 | 680 | 0 | 7918 | 395 | 356.3 | 384.6 |
| HQF-VDC | down | 8640 | 42 | 682 | 0 | 7916 | 395 | 1903.1 | 2182.6 |
| HQF-VDC | up | 8640 | 42 | 682 | 0 | 7916 | 395 | 189.6 | 218.5 |
| VDC-KGL | down | 8640 | 42 | 2 | 1 | 8595 | 429 | 456.3 | 523.5 |
| VDC-KGL | up | 8640 | 42 | 2 | 1 | 8595 | 429 | 45.5 | 56.3 |
| KGL-LPZ | down | 8640 | 42 | 0 | 0 | 8598 | 429 | 123.5 | 144.2 |
| KGL-LPZ | up | 8640 | 42 | 0 | 0 | 8598 | 429 | 12.9 | 16.2 |
| VDC-TJV | down | 8640 | 42 | 2 | 1 | 8595 | 429 | 713.6 | 829.5 |
| VDC-TJV | up | 8640 | 42 | 2 | 1 | 8595 | 429 | 71.6 | 83.9 |
| TJV-BTJ | down | 8640 | 42 | 0 | 0 | 8598 | 429 | 95.1 | 114 |
| TJV-BTJ | up | 8640 | 42 | 0 | 0 | 8598 | 429 | 10.2 | 13.1 |
| TJV-LCR | down | 8640 | 42 | 0 | 0 | 8598 | 429 | 287.1 | 347.5 |
| TJV-LCR | up | 8640 | 42 | 0 | 0 | 8598 | 429 | 28.9 | 35.8 |
| VDC-SDH | down | 8640 | 42 | 2 | 1 | 8595 | 429 | 481.1 | 552.9 |
| VDC-SDH | up | 8640 | 42 | 2 | 1 | 8595 | 429 | 48 | 60.5 |
| SDH-LVT | down | 8640 | 42 | 0 | 0 | 8598 | 429 | 190 | 229.3 |
| SDH-LVT | up | 8640 | 42 | 0 | 0 | 8598 | 429 | 19.3 | 24.6 |
| BUR-LTN | down | 8640 | 42 | 680 | 0 | 7918 | 395 | 215.8 | 252.8 |
| BUR-LTN | up | 8640 | 42 | 680 | 0 | 7918 | 395 | 22 | 30.1 |
| LTN-VDC | down | 8640 | 42 | 680 | 0 | 7918 | 395 | 0.9 | 0.9 |
| LTN-VDC | up | 8640 | 42 | 680 | 0 | 7918 | 395 | 0.9 | 0.9 |
| Every sample, failover included. This is what Basin Lightwave bills. |   |   |   |   |   |   |   |   |   |
| TRANSIT-A | down, billed | 8640 | 42 | 0 | 0 | 8598 | 429 | 2082.7 | 2359.3 |
| Periods taken out, from noc\_log\_2026-11.csv |   |   |   |   |   |   |   |   |   |
| From |   | To (not included) |   | Samples | Links and log entry |   |   |   |   |
| 2026-11-03 05:10 |   | 2026-11-03 05:20 |   | 2 | Log 11-03 05:10: VDC router firmware upgrade. Links: HQF-VDC, VDC-KGL, VDC-TJV, VDC-SDH |   |   |   |   |
| 2026-11-10 07:40 |   | 2026-11-12 16:20 |   | 680 | Log 11-10 07:40, closed 11-12 16:20: BUR roof power work, LTN rerouted. Links: BUR-LTN, LTN-VDC, HQF-VDC, TRANSIT-A, TRANSIT-B |   |   |   |   |
| Blank: 42 samples, 11-18 02:10 to 05:35, server patching (log 11-18 02:10). |   |   |   |   |   |   |   |   |   |
| Above line rate: the 05:20 poll on 11-03 after the counters reset, on VDC-KGL, VDC-TJV and VDC-SDH (45,000 to 59,000 Mbps). |   |   |   |   |   |   |   |   |   |
| The links behind VDC that the log does not name (KGL-LPZ, TJV-BTJ, TJV-LCR, SDH-LVT, TRANSIT-A on 11-03) keep their two near-zero samples, as NOC-02 says. It changes no 95th. |   |   |   |   |   |   |   |   |   |
| The rain fade on HQF-VDC on 11-21 stays in: weather is not an outage. |   |   |   |   |   |   |   |   |   |
| To repeat a figure from the csv: delete the rows above for that link, then =LARGE(column, dropped + 1). |   |   |   |   |   |   |   |   |   |

**Sheet: Radio and probes**

| Delivered capacity, receive level, loss and delay |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Busy hours 18:00 to 22:59 over the last seven days, 11-24 to 11-30. Formulas read the Radio hourly and Probe hourly sheets. |   |   |   |   |   |   |   |   |   |   |
| Link | Delivered capacity down (median, Mbps) | Delivered capacity up (median, Mbps) | Average RSL, A end (dBm) | Average RSL, B end (dBm) | Worse end (dBm) | Design RSL (dBm) | Below design (dB) |   |   |   |
| HQF-VDC | 4800 | 4800 | -38.1686 | -37.96 | -38.1686 | -38 | 0.1686 |   |   |   |
| VDC-KGL | 720 | 720 | -44.1 | -43.9286 | -44.1 | -44 | 0.1 |   |   |   |
| KGL-LPZ | 144 | 80 | -55.2629 | -55.1257 | -55.2629 | -55 | 0.2629 |   |   |   |
| VDC-TJV | 880 | 880 | -41.4714 | -41.2057 | -41.4714 | -41 | 0.4714 |   |   |   |
| TJV-BTJ | 200 | 66 | -57.5171 | -57.3886 | -57.5171 | -57 | 0.5171 |   |   |   |
| TJV-LCR | 440 | 440 | -43.84 | -43.6114 | -43.84 | -44 | -0.16 |   |   |   |
| VDC-SDH | 575 | 575 | -56.1514 | -55.9457 | -56.1514 | -42 | 14.1514 |   |   |   |
| SDH-LVT | 440 | 440 | -43.0429 | -42.8543 | -43.0429 | -43 | 0.0429 |   |   |   |
| BUR-LTN | 720 | 720 | -43.4171 | -43.1657 | -43.4171 | -43 | 0.4171 |   |   |   |
| LTN-VDC | 360 | 360 | -42.2371 | -42.0314 | -42.2371 | -42 | 0.2371 |   |   |   |
| Loss and delay each link adds: the path to its far end, less the path to the hop before it |   |   |   |   |   |   |   |   |   |   |
| Link | Probed site | Hop before | Loss to site, busy (%) | Loss to hop before, busy (%) | Loss added (%) | RTT to site, busy (ms) | RTT to site, quiet (ms) | RTT to hop before, busy (ms) | RTT to hop before, quiet (ms) | RTT added (ms) |
| HQF-VDC | VDC | first hop | 0.008 | 0 | 0.008 | 0.7086 | 0.7 | 0 | 0 | 0.0086 |
| VDC-KGL | KGL | VDC | 0.02 | 0.008 | 0.012 | 1.3086 | 1.2893 | 0.7086 | 0.7 | 0.0107 |
| KGL-LPZ | LPZ | KGL | 1.5043 | 0.02 | 1.4843 | 14.38 | 5.625 | 1.3086 | 1.2893 | 8.7357 |
| VDC-TJV | TJV | VDC | 0.1117 | 0.008 | 0.1037 | 6.6514 | 1.3107 | 0.7086 | 0.7 | 5.3321 |
| TJV-BTJ | BTJ | TJV | 0.1554 | 0.1117 | 0.0437 | 10.7543 | 5.3821 | 6.6514 | 1.3107 | 0.0314 |
| TJV-LCR | LCR | TJV | 0.164 | 0.1117 | 0.0523 | 7.3657 | 1.8786 | 6.6514 | 1.3107 | 0.1464 |
| VDC-SDH | SDH | VDC | 0.8131 | 0.008 | 0.8051 | 6.6829 | 1.2857 | 0.7086 | 0.7 | 5.3886 |
| SDH-LVT | LVT | SDH | 0.738 | 0.8131 | -0.0751 | 7.18 | 1.7929 | 6.6829 | 1.2857 | -0.01 |
| BUR-LTN | LTN | first hop | 0.012 | 0 | 0.012 | 0.6086 | 0.5964 | 0 | 0 | 0.0121 |
| LTN is probed from BUR, everything else from HQF. No probe covers the two transits or LTN-VDC. |   |   |   |   |   |   |   |   |   |   |
| A small negative loss (SDH-LVT) is sampling noise between two probes. Read it as zero. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Evidence**

| Evidence for the links in trouble |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every figure is a formula on the Radio hourly, Probe hourly or History sheet unless it is blue. |   |   |   |   |   |   |   |   |   |
| 1. VDC-SDH: level fell at both ends in the 04:00 hour of 11-14 and stayed down |   |   |   |   |   | Nothing else moved: RSL at each link's worse end, before and after |   |   |   |
| Day | Average RSL, VDC end (dBm) | Average RSL, SDH end (dBm) | Average SNR, SDH end (dB) | Average capacity (Mbps) |   | Link | 11-01 to 11-13 (dBm) | 11-15 to 11-30 (dBm) | Change (dB) |
| 2026-11-01 | -42.1083 | -41.9 | 43 | 880 |   | HQF-VDC | -38.5772 | -38.7378 | -0.1605 |
| 2026-11-02 | -42.0292 | -41.825 | 43 | 880 |   | VDC-KGL | -44.4599 | -44.4435 | 0.0164 |
| 2026-11-03 | -41.9958 | -41.8542 | 42.9875 | 880 |   | KGL-LPZ | -55.7064 | -55.7044 | 0.002 |
| 2026-11-04 | -42.0042 | -41.7667 | 42.9917 | 880 |   | VDC-TJV | -41.9231 | -41.9289 | -0.0058 |
| 2026-11-05 | -42.05 | -41.8167 | 42.9958 | 880 |   | TJV-BTJ | -58.0494 | -58.0253 | 0.0241 |
| 2026-11-06 | -42.0542 | -41.9333 | 43 | 880 |   | TJV-LCR | -44.2279 | -44.2651 | -0.0372 |
| 2026-11-07 | -42.0833 | -41.8875 | 42.9958 | 880 |   | VDC-SDH | -42.0311 | -56.631 | -14.5999 |
| 2026-11-08 | -41.9792 | -41.65 | 43 | 880 |   | SDH-LVT | -43.492 | -43.4846 | 0.0074 |
| 2026-11-09 | -41.9833 | -41.775 | 43 | 880 |   | BUR-LTN | -43.8625 | -43.9023 | -0.0398 |
| 2026-11-10 | -42.0875 | -41.8167 | 42.9833 | 880 |   | LTN-VDC | -42.6747 | -42.6661 | 0.0085 |
| 2026-11-11 | -41.9125 | -41.6208 | 42.9917 | 880 |   |   |   |   |   |
| 2026-11-12 | -42.075 | -41.8875 | 42.9875 | 880 |   | Hour by hour, 11-14 |   |   |   |
| 2026-11-13 | -42.0417 | -41.8125 | 43 | 880 |   | Hour | RSL, VDC end | RSL, SDH end | Capacity (Mbps) |
| 2026-11-14 | -54.5167 | -54.325 | 31.4 | 628.542 |   | 1 | -41.8 | -41.7 | 880 |
| 2026-11-15 | -56.6583 | -56.3667 | 29.6792 | 577.917 |   | 2 | -42.1 | -41.4 | 880 |
| 2026-11-16 | -56.6375 | -56.3792 | 29.5458 | 583.75 |   | 3 | -41.8 | -41.9 | 880 |
| 2026-11-17 | -56.65 | -56.4333 | 29.5667 | 583.75 |   | 4 | -58 | -57.4 | 575 |
| 2026-11-18 | -56.6833 | -56.6167 | 29.3375 | 577.917 |   | 5 | -57.3 | -57.4 | 575 |
| 2026-11-19 | -56.5542 | -56.4 | 29.6417 | 586.667 |   | 6 | -59 | -59.2 | 575 |
| 2026-11-20 | -56.6042 | -56.3042 | 29.7875 | 583.75 |   | 7 | -57 | -56.8 | 575 |
| 2026-11-21 | -56.9 | -56.6708 | 29.2333 | 575 |   |   |   |   |   |
| 2026-11-22 | -56.6167 | -56.45 | 29.5833 | 586.667 |   | Rain or wind passing through would recover. This was still down on 11-30. |   |   |   |
| 2026-11-23 | -56.7292 | -56.6125 | 29.4 | 577.917 |   | A failing transmitter would lower one end only. Both fell alike. |   |   |   |
| 2026-11-24 | -56.5833 | -56.4333 | 29.7 | 580.833 |   | Interference would lower SNR and leave RSL alone. RSL fell. |   |   |   |
| 2026-11-25 | -56.5417 | -56.375 | 29.625 | 583.75 |   | RSL cannot say which of the two dishes moved. The gust was |   |   |   |
| 2026-11-26 | -56.7083 | -56.4375 | 29.4792 | 586.667 |   | recorded at VDC, so start there. |   |   |   |
| 2026-11-27 | -56.6167 | -56.3958 | 29.5667 | 577.917 |   | 256QAM needs -59 dBm. At about -57 there is 2 to 3 dB left |   |   |   |
| 2026-11-28 | -56.5333 | -56.3292 | 29.7333 | 583.75 |   | before capacity drops again to 500 Mbps. |   |   |   |
| 2026-11-29 | -56.5125 | -56.3625 | 29.5583 | 577.917 |   |   |   |   |   |
| 2026-11-30 | -56.5667 | -56.425 | 29.4208 | 583.75 |   |   |   |   |   |
| 2. KGL-LPZ: noise at the LPZ end every evening from 11-06, level unchanged |   |   |   |   |   |   |   |   |   |
| Day | SNR at LPZ, 17:00 to 23:59 (dB) | SNR at LPZ, 00:00 to 16:59 (dB) | SNR at KGL, 17:00 to 23:59 (dB) | RSL at LPZ, 17:00 to 23:59 (dBm) | Capacity, 17:00 to 23:59 (Mbps) |   |   |   |   |
| 2026-11-01 | 32.9571 | 32.6941 | 32.9429 | -54.9714 | 240 |   | Log 11-06 14:30: a camera contractor hung two 5 GHz dishes about |   |   |
| 2026-11-02 | 33.1857 | 33.2765 | 32.9286 | -54.9714 | 240 |   | 2 m below ours at LPZ, powered up that afternoon. First bad hour: 17:00. |   |   |
| 2026-11-03 | 32.8429 | 33.1529 | 33.2143 | -55.3286 | 240 |   | Only the LPZ receiver hears it. KGL is clean, so is the upstream. |   |   |
| 2026-11-04 | 32.8 | 32.8824 | 32.9286 | -55.1857 | 240 |   | RSL is steady, so the dish and the path are fine. |   |   |
| 2026-11-05 | 32.7571 | 33.3706 | 32.9714 | -55.0143 | 240 |   | The channel the contractor uses is not in any file. A scan at LPZ |   |   |
| 2026-11-06 | 20.2143 | 32.7 | 33.1429 | -55.1429 | 138.857 |   | after 17:00 will confirm it and show what is free. |   |   |
| 2026-11-07 | 21.1714 | 31.3471 | 32.5857 | -55.1714 | 144 |   | Log: 7 tickets, all evenings. A customer radio was swapped on 11-13 |   |   |
| 2026-11-08 | 19.8143 | 31.4294 | 32.9571 | -55.3 | 133.714 |   | and made no difference. |   |   |
| 2026-11-09 | 20.3429 | 31.6412 | 32.8 | -55.2286 | 144 |   |   |   |   |
| 2026-11-10 | 20.6286 | 31.4294 | 33.0714 | -55.2857 | 138.857 |   |   |   |   |
| 2026-11-11 | 20.8143 | 31.6529 | 33.3143 | -55.0286 | 149.143 |   |   |   |   |
| 2026-11-12 | 20.5571 | 31.1235 | 32.7286 | -55.0571 | 144 |   |   |   |   |
| 2026-11-13 | 20.7571 | 31.7235 | 32.9714 | -55.3 | 144 |   |   |   |   |
| 2026-11-14 | 20.7857 | 31.6412 | 33.2143 | -54.9 | 149.143 |   |   |   |   |
| 2026-11-15 | 20.3 | 31.4059 | 32.9 | -55.0857 | 138.857 |   |   |   |   |
| 2026-11-16 | 20.6143 | 31.4647 | 32.6857 | -54.9571 | 149.143 |   |   |   |   |
| 2026-11-17 | 19.6714 | 31.3941 | 32.8714 | -55 | 133.714 |   |   |   |   |
| 2026-11-18 | 20.9 | 31.0941 | 33.1429 | -55.1571 | 149.143 |   |   |   |   |
| 2026-11-19 | 20.4857 | 31.1059 | 32.9 | -55.3571 | 133.714 |   |   |   |   |
| 2026-11-20 | 21.2857 | 31.4059 | 33.0857 | -55.3286 | 149.143 |   |   |   |   |
| 2026-11-21 | 21.2286 | 31.7412 | 32.9 | -54.8 | 154.286 |   |   |   |   |
| 2026-11-22 | 21.2571 | 31.6647 | 33.2857 | -55.1714 | 149.143 |   |   |   |   |
| 2026-11-23 | 19.5571 | 31.6706 | 33 | -54.8143 | 138.857 |   |   |   |   |
| 2026-11-24 | 20.4714 | 31.4941 | 32.7714 | -55.2429 | 138.857 |   |   |   |   |

… (28 more rows in the original file)

**Sheet: Limits**

| Limits, lead times and link facts used by the formulas |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed in from NOC-02 rev 4, link\_inventory.xlsx or the calendar. Everything else in the workbook reads from here. |   |   |   |   |   |
| Measure | Watch from | Act from |   |   |   |
| 95th against delivered capacity | 0.6 | 0.8 |   |   |   |
| TRANSIT-A 95th against commit | 0.9 | 1 |   |   |   |
| Busy-hour loss added (%) | 0.5 | 1 |   |   |   |
| Busy-hour RTT added (ms) | 10 | 20 |   |   |   |
| RSL below design (dB); Watch and Act are "over" | 3 | 6 |   |   |   |
| Kind of link | Lead, months | Lead, days |   |   |   |
| Licensed 11 GHz | 5 | 0 |   |   |   |
| E-band | 0 | 70 |   |   |   |
| Unlicensed 5 GHz | 0 | 28 |   |   |   |
| TRANSIT-A commit | 0 | 60 |   |   |   |
| Last seven days: first day | 2026-11-24 |   |   |   |   |
| Last seven days: last day | 2026-11-30 |   |   |   |   |
| Busy hours: first hour | 18 |   |   |   |   |
| Busy hours: last hour (to :59) | 22 |   |   |   |   |
| Quiet hours: first hour | 2 |   |   |   |   |
| Quiet hours: last hour (to :59) | 5 |   |   |   |   |
| Share of samples dropped for the 95th | 0.05 |   |   |   |   |
| Date work can start (the ops meeting) | 2026-12-07 |   |   |   |   |
| Burst price, \$ per Mbps over commit | 0.85 |   |   |   |   |
| Link | Nominal down (Mbps) | Nominal up (Mbps) | Commit (Mbps) | Design RSL (dBm) | Kind of link |
| TRANSIT-A | 10000 | 10000 | 2250 |   | TRANSIT-A commit |
| TRANSIT-B | 1000 | 1000 |   |   | No lead time in NOC-02 |
| HQF-VDC | 4800 | 4800 |   | -38 | E-band |
| VDC-KGL | 720 | 720 |   | -44 | Licensed 11 GHz |
| KGL-LPZ | 240 | 80 |   | -55 | Unlicensed 5 GHz |
| VDC-TJV | 880 | 880 |   | -41 | Licensed 11 GHz |
| TJV-BTJ | 200 | 66 |   | -57 | Unlicensed 5 GHz |
| TJV-LCR | 440 | 440 |   | -44 | Licensed 11 GHz |
| VDC-SDH | 880 | 880 |   | -42 | Licensed 11 GHz |
| SDH-LVT | 440 | 440 |   | -43 | Licensed 11 GHz |
| BUR-LTN | 720 | 720 |   | -43 | Licensed 11 GHz |
| LTN-VDC | 360 | 360 |   | -42 | Licensed 11 GHz |

**Sheet: Top samples**

| Highest samples used, sorted, Mbps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blanks, logged outages and samples above line rate already taken out. Yellow = the 95th. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rank | TRANSIT-A down | TRANSIT-A up | TRANSIT-B down | TRANSIT-B up | HQF-VDC down | HQF-VDC up | VDC-KGL down | VDC-KGL up | KGL-LPZ down | KGL-LPZ up | VDC-TJV down | VDC-TJV up | TJV-BTJ down | TJV-BTJ up | TJV-LCR down |
| 1 | 2359.3 | 236.5 | 296.5 | 384.6 | 2182.6 | 218.5 | 523.5 | 56.3 | 144.2 | 16.2 | 829.5 | 83.9 | 114 | 13.1 | 347.5 |
| 2 | 2350.8 | 232.8 | 291.8 | 383.1 | 2172.1 | 215 | 520.4 | 55.7 | 141 | 16.1 | 828.5 | 83.1 | 113.8 | 12.9 | 337.2 |
| 3 | 2340.2 | 232.1 | 290.8 | 382.5 | 2148.3 | 214.1 | 517.5 | 55.5 | 140.6 | 16.1 | 817.1 | 82.9 | 111.2 | 12.9 | 330 |
| 4 | 2326.1 | 231.2 | 290.2 | 381.7 | 2143.6 | 213.5 | 513.3 | 55.3 | 140.5 | 16 | 815.5 | 82.9 | 111 | 12.7 | 329.8 |
| 5 | 2324.6 | 231.1 | 289.6 | 381.2 | 2136.9 | 212.7 | 509.8 | 55.1 | 140.4 | 16 | 804.8 | 82.6 | 110 | 12.4 | 328.9 |
| 6 | 2324.5 | 230.7 | 289.6 | 381 | 2131.1 | 212.7 | 507.7 | 54.9 | 140.3 | 15.9 | 802.9 | 81.7 | 110 | 12.4 | 328.3 |
| 7 | 2319 | 230.6 | 289.5 | 380.5 | 2124.3 | 212.6 | 507.6 | 54.5 | 138.8 | 15.7 | 802.6 | 81.5 | 109.6 | 12.3 | 327.6 |
| 8 | 2309.4 | 230.1 | 288.8 | 379.1 | 2114 | 212.4 | 507.5 | 53.9 | 138.5 | 15.6 | 800.7 | 81.3 | 109.5 | 12.3 | 327.1 |
| 9 | 2292.6 | 229.6 | 288.6 | 378.1 | 2102.7 | 212 | 507.3 | 53.8 | 138.1 | 15.6 | 800.1 | 80.9 | 109.3 | 12.3 | 326.2 |
| 10 | 2290.3 | 229.1 | 288.2 | 377.7 | 2100.8 | 211.9 | 507 | 53.8 | 138.1 | 15.5 | 798.9 | 80.9 | 109.3 | 12.3 | 325.3 |
| 11 | 2289 | 229 | 288 | 376.1 | 2099.7 | 211 | 506.9 | 53.7 | 137.7 | 15.5 | 798.7 | 80.8 | 109.2 | 12.2 | 324.9 |
| 12 | 2285.1 | 228.6 | 287.9 | 375.8 | 2098.6 | 211 | 505.3 | 53.6 | 137.2 | 15.4 | 797.1 | 80.8 | 108.2 | 12.2 | 323.9 |
| 13 | 2277 | 228.6 | 287.1 | 375.6 | 2082.4 | 210.2 | 504.4 | 53.6 | 137.1 | 15.4 | 795.9 | 80.8 | 108.2 | 12.1 | 323.7 |
| 14 | 2269.1 | 228.1 | 286.9 | 375.4 | 2079.7 | 209.7 | 504.4 | 53.4 | 137.1 | 15.3 | 792.3 | 80.8 | 107.9 | 12.1 | 323.5 |
| 15 | 2264.2 | 228 | 286.9 | 375.2 | 2079 | 209.5 | 503.9 | 53.4 | 137 | 15.3 | 791 | 80.5 | 107.9 | 12.1 | 323.4 |
| 16 | 2260.1 | 227.3 | 285.6 | 374.8 | 2078.5 | 209.3 | 503.5 | 53.4 | 137 | 15.3 | 789.8 | 80.5 | 107.8 | 12.1 | 323.3 |
| 17 | 2260 | 227 | 285.5 | 374.7 | 2072.5 | 208.8 | 503.2 | 53.3 | 136.7 | 15.2 | 788.4 | 80.4 | 107.5 | 12 | 323.2 |
| 18 | 2257.3 | 226.7 | 283.6 | 374.5 | 2071.9 | 208.8 | 502.4 | 53 | 136.4 | 15.2 | 787.7 | 80.3 | 107.2 | 12 | 323.1 |
| 19 | 2254.4 | 226.5 | 283.4 | 374.3 | 2068.3 | 206.7 | 501.9 | 52.8 | 136.3 | 15.2 | 787.5 | 80.3 | 107.1 | 12 | 322.8 |
| 20 | 2248.5 | 226.5 | 283.1 | 374.1 | 2064.1 | 206.7 | 501.7 | 52.6 | 136.3 | 15.2 | 787.3 | 80.3 | 107.1 | 11.9 | 322.7 |
| 21 | 2247.6 | 226.2 | 282.9 | 373.9 | 2063.3 | 206.6 | 501.4 | 52.4 | 136.2 | 15.2 | 785.8 | 80.3 | 107 | 11.9 | 322.2 |
| 22 | 2247.3 | 226 | 282.8 | 373.7 | 2062.4 | 206.4 | 501.2 | 52.3 | 136.2 | 15.2 | 783.1 | 80.2 | 106.8 | 11.9 | 322.1 |
| 23 | 2246.6 | 225.3 | 282.7 | 373.7 | 2061.2 | 206.2 | 501.1 | 52.2 | 136.2 | 15.1 | 782.9 | 80.1 | 106.8 | 11.9 | 321.9 |
| 24 | 2243.9 | 224.7 | 282.5 | 373.2 | 2060.5 | 206.2 | 500.9 | 52 | 136.2 | 15.1 | 782.8 | 80 | 106.7 | 11.8 | 321.1 |
| 25 | 2243.8 | 224.4 | 282.3 | 373.1 | 2060.4 | 206 | 500.1 | 52 | 136.2 | 15.1 | 782.7 | 80 | 106.6 | 11.8 | 320.5 |
| 26 | 2242.9 | 223.9 | 282.2 | 373 | 2058.7 | 205.2 | 499.8 | 51.8 | 136.1 | 15.1 | 782.5 | 79.9 | 106.5 | 11.8 | 320.5 |
| 27 | 2240.3 | 223.8 | 282.2 | 372.6 | 2055.9 | 205.2 | 499.3 | 51.8 | 136.1 | 15.1 | 782.4 | 79.8 | 106.4 | 11.8 | 320.3 |
| 28 | 2238.6 | 223.7 | 281.9 | 372.4 | 2052 | 204.9 | 498.7 | 51.7 | 136 | 14.9 | 782.3 | 79.6 | 106.2 | 11.8 | 319.5 |
| 29 | 2235.4 | 223.7 | 281.8 | 372.4 | 2049.8 | 204.7 | 498.4 | 51.7 | 136 | 14.9 | 781.1 | 79.6 | 106.2 | 11.8 | 319.5 |
| 30 | 2233.1 | 223.4 | 281.7 | 372.1 | 2048.8 | 204.5 | 498.2 | 51.6 | 136 | 14.9 | 781.1 | 79.2 | 106.2 | 11.7 | 319.3 |
| 31 | 2233.1 | 223.3 | 281.4 | 372.1 | 2047.3 | 204.5 | 497.6 | 51.6 | 135.9 | 14.9 | 780.3 | 79.1 | 105.9 | 11.7 | 319.2 |
| 32 | 2233 | 223.2 | 281.3 | 371.9 | 2046.7 | 204.5 | 497.5 | 51.5 | 135.9 | 14.9 | 777.9 | 79.1 | 105.8 | 11.7 | 318.7 |
| 33 | 2232.3 | 223.2 | 281.3 | 371.8 | 2046.5 | 204.3 | 497.1 | 51.4 | 135.9 | 14.8 | 777.9 | 79.1 | 105.8 | 11.7 | 318.7 |
| 34 | 2231.7 | 223.2 | 281.3 | 371.8 | 2046.5 | 204.3 | 496.9 | 51.4 | 135.9 | 14.8 | 776.4 | 79 | 105.5 | 11.7 | 318.4 |
| 35 | 2231.2 | 222.9 | 280.9 | 371.6 | 2045.4 | 204.2 | 496.8 | 51.2 | 135.8 | 14.8 | 776.2 | 79 | 105.4 | 11.7 | 318.4 |
| 36 | 2230.7 | 222.4 | 280.4 | 371.6 | 2042.4 | 204.1 | 496.5 | 51.2 | 135.8 | 14.8 | 776.2 | 79 | 105.4 | 11.7 | 318.4 |
| 37 | 2227.5 | 222 | 279.7 | 371.4 | 2041.6 | 204 | 496.2 | 51.2 | 135.8 | 14.8 | 775.9 | 78.9 | 105.3 | 11.7 | 318.1 |
| 38 | 2225.5 | 222 | 279.5 | 371.1 | 2040.7 | 203.9 | 496 | 51.1 | 135.7 | 14.8 | 775.8 | 78.9 | 105.2 | 11.7 | 318 |
| 39 | 2223.2 | 221.6 | 279.4 | 370.9 | 2037.9 | 203.9 | 495.9 | 51.1 | 135.6 | 14.7 | 775.5 | 78.8 | 105.2 | 11.7 | 317.7 |
| 40 | 2222.7 | 221.6 | 279.2 | 370.9 | 2037 | 203.7 | 495.8 | 51.1 | 135.6 | 14.7 | 775.1 | 78.8 | 105.1 | 11.6 | 317.4 |
| 41 | 2222.1 | 221.3 | 279.1 | 370.9 | 2036.6 | 203.5 | 495.8 | 50.9 | 135.5 | 14.7 | 774.9 | 78.7 | 105 | 11.6 | 317.3 |
| 42 | 2220.6 | 221.3 | 279 | 370.7 | 2035.7 | 203.2 | 495.6 | 50.9 | 135.3 | 14.6 | 774.6 | 78.7 | 105 | 11.6 | 317.2 |
| 43 | 2219.1 | 221.3 | 279 | 370.6 | 2035.5 | 203 | 495.6 | 50.7 | 135.1 | 14.6 | 774.3 | 78.6 | 104.8 | 11.6 | 316.6 |
| 44 | 2219 | 221.1 | 278.9 | 370.6 | 2034.3 | 202.9 | 494.9 | 50.7 | 135 | 14.5 | 774.3 | 78.6 | 104.6 | 11.6 | 316.3 |
| 45 | 2219 | 221.1 | 278.7 | 370.5 | 2032.4 | 202.4 | 494.8 | 50.6 | 135 | 14.5 | 773.9 | 78.6 | 104.5 | 11.6 | 316 |
| 46 | 2218 | 220.8 | 278.6 | 370.4 | 2031.7 | 202.4 | 494.6 | 50.6 | 135 | 14.5 | 772.8 | 78.5 | 104.5 | 11.6 | 315.6 |
| 47 | 2216.8 | 220.7 | 278.6 | 370.4 | 2030.7 | 202.2 | 494 | 50.6 | 134.8 | 14.5 | 772.7 | 78.5 | 104.4 | 11.6 | 315.5 |
| 48 | 2216.3 | 220.5 | 278.5 | 370.3 | 2030.6 | 202.2 | 493.6 | 50.5 | 134.8 | 14.5 | 772.4 | 78.4 | 104.4 | 11.6 | 315.2 |
| 49 | 2215.9 | 220.4 | 278.5 | 370.3 | 2029.8 | 202.1 | 493.2 | 50.5 | 134.7 | 14.5 | 772.2 | 78.3 | 104.2 | 11.6 | 314.9 |
| 50 | 2215.3 | 220.4 | 278.4 | 370 | 2029.1 | 202.1 | 493.2 | 50.4 | 134.7 | 14.5 | 771.8 | 78.3 | 104.2 | 11.6 | 314.6 |
| 51 | 2215.2 | 220.4 | 278.3 | 370 | 2028.9 | 202 | 493.1 | 50.3 | 134.7 | 14.5 | 771.4 | 78.3 | 104.1 | 11.5 | 314.5 |
| 52 | 2214.2 | 220.3 | 277.9 | 369.9 | 2028.7 | 201.9 | 493.1 | 50.3 | 134.5 | 14.5 | 770.4 | 78.2 | 104 | 11.5 | 314.4 |
| 53 | 2213.7 | 220.3 | 277.9 | 369.9 | 2028.5 | 201.9 | 493.1 | 50.2 | 134.4 | 14.4 | 770.1 | 78.2 | 104 | 11.5 | 314.4 |
| 54 | 2213.5 | 220.3 | 277.8 | 369.9 | 2027.7 | 201.9 | 493 | 50.1 | 134.4 | 14.4 | 769 | 78.2 | 104 | 11.5 | 314.1 |
| 55 | 2210.8 | 220.3 | 277.8 | 369.4 | 2027.3 | 201.9 | 492.9 | 50.1 | 134.3 | 14.4 | 769 | 78.2 | 103.9 | 11.5 | 313.7 |
| 56 | 2210.7 | 220.3 | 277.7 | 369.3 | 2026.8 | 201.7 | 492.4 | 50.1 | 134.1 | 14.4 | 768.8 | 78.2 | 103.9 | 11.5 | 313.7 |
| 57 | 2209.7 | 220.2 | 277.4 | 369 | 2026.6 | 201.5 | 492.3 | 50 | 134 | 14.4 | 767.8 | 78.1 | 103.9 | 11.5 | 313.6 |

… (383 more rows and more columns in the original file)

**Sheet: Chart data**

| Numbers behind the trend charts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Links to History and Outlook. Mbps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | VDC-SDH 95th | VDC-SDH straight line | VDC-SDH limit: 80% | VDC-SDH 80% of what it delivered in November | KGL-LPZ 95th | KGL-LPZ straight line | KGL-LPZ limit: 80% | KGL-LPZ 80% of what it delivered in November | VDC-TJV 95th | VDC-TJV straight line | VDC-TJV limit: 80% | TJV-LCR 95th | TJV-LCR straight line | TJV-LCR limit: 80% | TRANSIT-A 95th |
| 2025-11-01 | 244.3 |   | 704 | 460 | 106.1 |   | 192 | 115.2 | 426.7 |   | 704 | 108.9 |   | 352 | 1472.8 |
| 2025-12-01 | 248.7 |   | 704 | 460 | 109.2 | 108.4 | 192 | 115.2 | 458.6 | 456.296 | 704 | 123.2 | 123.268 | 352 | 1538.4 |
| 2026-01-01 | 251.7 |   | 704 | 460 | 110.2 | 109.836 | 192 | 115.2 | 480 | 479.788 | 704 | 138 | 138.244 | 352 | 1552.4 |
| 2026-02-01 | 258 |   | 704 | 460 | 110.2 | 111.273 | 192 | 115.2 | 499.8 | 503.279 | 704 | 154.1 | 153.219 | 352 | 1642.1 |
| 2026-03-01 | 258.4 |   | 704 | 460 | 112.6 | 112.709 | 192 | 115.2 | 523.8 | 526.771 | 704 | 168.1 | 168.195 | 352 | 1667.1 |
| 2026-04-01 | 265.7 |   | 704 | 460 | 114 | 114.145 | 192 | 115.2 | 549.5 | 550.263 | 704 | 182.7 | 183.17 | 352 | 1708.2 |
| 2026-05-01 | 270.9 |   | 704 | 460 | 114.6 | 115.582 | 192 | 115.2 | 579.9 | 573.754 | 704 | 198 | 198.146 | 352 | 1767.7 |
| 2026-06-01 | 269.1 |   | 704 | 460 | 117.1 | 117.018 | 192 | 115.2 | 596.4 | 597.246 | 704 | 214.1 | 213.121 | 352 | 1813.4 |
| 2026-07-01 | 462.3 | 462.9 | 704 | 460 | 119.2 | 118.454 | 192 | 115.2 | 622.3 | 620.737 | 704 | 227.2 | 228.097 | 352 | 1869.9 |
| 2026-08-01 | 468.2 | 468.05 | 704 | 460 | 119.8 | 119.891 | 192 | 115.2 | 639.3 | 644.229 | 704 | 242.1 | 243.072 | 352 | 1923.3 |
| 2026-09-01 | 472.3 | 473.2 | 704 | 460 | 122.1 | 121.327 | 192 | 115.2 | 672.7 | 667.721 | 704 | 257.9 | 258.048 | 352 | 1974.8 |
| 2026-10-01 | 482.1 | 478.35 | 704 | 460 | 123.1 | 122.764 | 192 | 115.2 | 690.1 | 691.212 | 704 | 275.1 | 273.023 | 352 | 2018.7 |
| 2026-11-01 | 481.1 | 483.5 | 704 | 460 | 123.5 | 124.2 | 192 | 115.2 | 713.6 | 714.704 | 704 | 287.1 | 287.999 | 352 | 2078.1 |
| 2026-12-01 |   | 488.65 | 704 | 460 |   | 125.636 | 192 | 115.2 |   | 738.196 | 704 |   | 302.974 | 352 |   |
| 2027-01-01 |   | 493.8 | 704 | 460 |   | 127.073 | 192 | 115.2 |   | 761.687 | 704 |   | 317.95 | 352 |   |
| 2027-02-01 |   | 498.95 | 704 | 460 |   | 128.509 | 192 | 115.2 |   | 785.179 | 704 |   | 332.925 | 352 |   |
| 2027-03-01 |   | 504.1 | 704 | 460 |   | 129.946 | 192 | 115.2 |   | 808.67 | 704 |   | 347.901 | 352 |   |
| 2027-04-01 |   | 509.25 | 704 | 460 |   | 131.382 | 192 | 115.2 |   | 832.162 | 704 |   | 362.876 | 352 |   |
| 2027-05-01 |   | 514.4 | 704 | 460 |   | 132.818 | 192 | 115.2 |   | 855.654 | 704 |   | 377.852 | 352 |   |
| 2027-06-01 |   | 519.55 | 704 | 460 |   | 134.255 | 192 | 115.2 |   | 879.145 | 704 |   | 392.827 | 352 |   |
| 2027-07-01 |   | 524.7 | 704 | 460 |   | 135.691 | 192 | 115.2 |   | 902.637 | 704 |   | 407.803 | 352 |   |
| 2027-08-01 |   | 529.85 | 704 | 460 |   | 137.127 | 192 | 115.2 |   | 926.128 | 704 |   | 422.778 | 352 |   |
| 2027-09-01 |   | 535 | 704 | 460 |   | 138.564 | 192 | 115.2 |   | 949.62 | 704 |   | 437.754 | 352 |   |
| 2027-10-01 |   | 540.15 | 704 | 460 |   | 140 | 192 | 115.2 |   | 973.111 | 704 |   | 452.729 | 352 |   |
| 2027-11-01 |   | 545.3 | 704 | 460 |   | 141.436 | 192 | 115.2 |   | 996.603 | 704 |   | 467.705 | 352 |   |

… (more columns in the original file)

… (2 more sheets in the original file: Radio hourly, Probe hourly)
