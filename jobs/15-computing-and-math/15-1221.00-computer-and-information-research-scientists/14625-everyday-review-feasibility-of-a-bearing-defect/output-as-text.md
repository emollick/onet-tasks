# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-04\_Gate1\_Review\_Calculations.xlsx

[Open the file](output/26-04_Gate1_Review_Calculations.xlsx) · Excel workbook, 858 KB

**Sheet: Summary**

| Project 26-04, Gate 1 review: calculations |   |   |   |   |
|---|---|---|---|---|
| Every value on this sheet is linked to the sheet named in column D. Cost is not covered. |   |   |   |   |
| R1 Detection |   |   |   |   |
| Figure | Value | Requirement | Sheet | Finding |
| Physical bearings behind the 1,946 recordings | 236 |   | R1 detection | 1 |
| Confirmed by teardown | 128 |   | R1 detection | 1 |
| Hold-out recordings whose bearing is also in training, random split | 0.9857 |   | R1 detection | 1 |
| Lower limit for the prototype result, 375 of 389 | 0.9443 | 95% | R1 detection | 1 |
| Bearings needed with no misses | 59 |   | R1 detection | 1 |
| Best lower limit from 20% of confirmed bearings | 0.8912 | 95% | R1 detection | 1 |
| Chance of passing with 128 bearings if true detection is 98% | 0.5271 |   | R1 detection | 1 |
| Chance of passing with 128 bearings if true detection is 99% | 0.8625 |   | R1 detection | 1 |
| Confirmed bearings expected in the pilot, at most | 11.209 | 59 | R1 detection | 7 |
| R2 False alarms |   |   |   |   |
| Figure | Value | Requirement | Sheet | Finding |
| Per 50 trains at the 99.9% target | 40.5035 | 1 | R2 false alarms | 2 |
| Per 50 trains at the prototype rate | 36.4531 | 1 | R2 false alarms | 2 |
| Share of normal bearings that must pass | 1 |   | R2 false alarms | 2 |
| Normal recordings needed to prove it | 121336 |   | R2 false alarms | 2 |
| False alarms in the pilot at the prototype rate | 2549.5 |   | R2 false alarms | 2 |
| Detection per pass at the stricter threshold (illustration) | 0.8057 | 95% | R2 false alarms | 2 |
| R7 Schedule |   |   |   |   |
| Figure | Value | Requirement | Sheet | Finding |
| Report date, module lead time corrected | 2027-08-27 | 26 Feb 2027 | Schedule | 3 |
| Report date, Emma Yang's availability corrected | 2027-08-27 | 26 Feb 2027 | Schedule | 3 |
| Report date, both corrected | 2027-08-27 | 26 Feb 2027 | Schedule | 3 |
| Report date, workable revision | 2027-02-26 | 26 Feb 2027 | Schedule | 3 |
| Last order date for the modules | 2026-04-17 |   | Schedule | 3 |
| R3, R4 Processing |   |   |   |   |
| Figure | Value | Requirement | Sheet | Finding |
| Alarm time, 800 axles, 55 °C, as proposed (s) | 154.325 | 90 | Processing | 4 |
| Trains within 90 s as proposed, 55 °C | 0.6138 | 99% | Processing | 4 |
| Trains within 90 s as proposed, 25 °C | 0.9554 | 99% | Processing | 4 |
| Alarm time, 800 axles at 50 mph, 55 °C, streamed (s) | 15.5737 | 90 | Processing | 4 |
| R6 Power at SN-107 |   |   |   |   |
| Figure | Value | Requirement | Sheet | Finding |
| Average added load as proposed (W) | 9.2748 |   | Power SN-107 | 5 |
| Autonomy as proposed (days) | 3.5353 | 4 | Power SN-107 | 5 |
| December balance as proposed (Wh per day) | -124.995 | 0 or more | Power SN-107 | 5 |
| Average added load, suspended between trains (W) | 1.662 |   | Power SN-107 | 5 |
| Autonomy, suspended, busiest 4 days (days) | 4.1827 | 4 | Power SN-107 | 5 |
| Left for the rest of the kit (W) | 1.8635 |   | Power SN-107 | 5 |
| R5 Communications |   |   |   |   |
| Figure | Value | Requirement | Sheet | Finding |
| Raw audio at SN-107, highest month (GB) | 250.185 | 50 | Communications | 6 |
| Raw audio at SN-082, highest month (GB) | 253.609 | 100 | Communications | 6 |
| All clips plus present use at SN-107 (GB) | 45.3787 | 50 | Communications | 6 |
| 20% of clips plus present use at SN-107 (GB) | 13.8757 | 50 | Communications | 6 |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = typed from a source document. Change a value here and every sheet recalculates. |   |   |   |
| Input | Value | Unit | Source |
| Requirements |   |   |   |
| Alarm time limit | 90 | s | Proposal Section 2, R3 |
| Share of trains that must meet it | 0.99 |   | R3 |
| Longest train | 800 | axles | R4 |
| Highest speed | 50 | mph | R4 |
| Lowest speed | 5 | mph | R4 |
| Detection to be demonstrated | 0.95 |   | R1 |
| Confidence, one-sided | 0.95 |   | R1 |
| Trains per permitted false alarm | 50 | trains | R2 |
| Battery autonomy with no sun | 4 | days | R6 |
| Processing chain |   |   |   |
| Windows per bearing | 12 |   | Proposal 3.1 |
| Network arithmetic per window | 12.1 | GMAC | Proposal 3.2 |
| Module rating, INT8 | 40 | TOPS | Proposal 3.3 |
| Design temperature in the enclosure | 55 | °C | Pilot\_Site\_Data\_Sheets, all three sites |
| Laboratory temperature | 25 | °C | TR-26-017 |
| Front end per bearing at 55 °C | 18.1 | ms | TR-26-017, Front end sheet, mean |
| Front end per bearing at 25 °C | 17.9 | ms | TR-26-017, Front end sheet, mean |
| Build and send alarm message | 4 | s | TR-26-017, Summary (field average, 2025) |
| Resume from suspend to first inference | 3 | s | TR-26-017, Power states |
| Shortest train length per axle, trains over 200 axles | 12.9939 | ft/axle | Calculated from the train log (heavy unit and manifest trains) |
| Audio |   |   |   |
| Sample rate | 96000 | Hz | Site data sheets |
| Bytes per sample (24 bit) | 3 | bytes | Site data sheets |
| Microphone channels | 16 |   | Site data sheets (2 sides, 8 per side) |
| Audio rate, one channel | 0.288 | MB/s | Calculated |
| Travel covered by one bearing clip | 6 | m | Proposal 3.1 |
| Links |   |   |   |
| Monthly data limit, SN-082 | 100 | GB | Site data sheet SN-082 |
| Monthly data limit, SN-107 | 50 | GB | Site data sheet SN-107 |
| Data used by the WD-400 today, each site | 6 | GB/month | Site data sheets |
| Speed after the limit is reached | 128 | kbps | Site data sheets SN-082 and SN-107 |
| Sustained upload, SN-107 | 2.1 | Mbps | Site data sheet SN-107 |
| Upload, SN-058 (fiber, no limit) | 50 | Mbps | Site data sheet SN-058 |
| SSD space free for audio (256 less 60) | 196 | GB | Site data sheets |
| Power at SN-107 |   |   |   |
| Solar array | 800 | W | Site data sheet SN-107 |
| System efficiency, panel to load | 0.68 |   | Site data sheet SN-107 |
| Battery, rated | 5120 | Wh | Site data sheet SN-107 |
| Usable depth of discharge | 0.8 |   | Site data sheet SN-107 |
| WD-400 load as installed | 39 | W | Site data sheet SN-107 |
| Module running network, INT8, batch 32 | 23.4 | W | TR-26-017, Power states |
| Module running front end only | 12.6 | W | TR-26-017, Power states |
| Module idle, network loaded | 9.1 | W | TR-26-017, Power states |
| Module suspended to RAM | 1.1 | W | TR-26-017, Power states |
| On-time allowance per train beyond the passing time | 11 | s | Reviewer assumption: 3 s resume plus 8 s to finish, sleep and settle |
| Prototype test and hold-out plan |   |   |   |
| Defect recordings in the prototype test | 389 |   | Proposal Table 1 |
| of which alarmed | 375 |   | Proposal Table 1 |
| Normal recordings in the prototype test | 40000 |   | Proposal Table 1 |
| of which alarmed | 36 |   | Proposal Table 1 |
| Target: normal bearings correctly passed | 0.999 |   | Proposal Section 4 |
| Shadow pilot length | 12 | weeks | Proposal Section 7 |
| Date of the label inventory | 2026-02-28 |   | Label inventory |
| First recording in the inventory | 2023-07-08 |   | Label inventory |
| First WD-400 recording in the inventory | 2024-06-16 |   | Label inventory |

**Sheet: Processing**

| Time from last axle to alarm (R3, R4) |   |   |   |   |
|---|---|---|---|---|
| As proposed: everything starts after the last axle. Streamed: each bearing is processed as soon as its axle has left the array. |   |   |   |   |
| Time per bearing, from the bench record |   |   |   |   |
|   | Value | Unit |   | Note |
| Network throughput, INT8, batch 32, 55 °C | 158.2 | windows/s |   | Mean of T47 and T48, after a 45 min soak |
| Network throughput, INT8, batch 32, 25 °C | 238.35 | windows/s |   | Mean of T15 and T16 |
| Throughput assumed in the proposal | 1652.89 | windows/s |   | 40 TOPS / 24.2 billion operations, i.e. 0.6 ms per window |
| Proposal assumption divided by measured rate at 55 °C | 10.4481 | times |   |   |
| Time per bearing at 55 °C, front end + network | 0.094 | s |   | The two stages run one after the other, as measured |
| Time per bearing at 25 °C | 0.0682 | s |   |   |
| Time per axle at 55 °C (two bearings) | 0.1879 | s |   |   |
| Time per axle at 25 °C | 0.1365 | s |   |   |
| Time budget as proposed, seconds after the last axle |   |   |   |   |
|   | 800 axles, 55 °C | 800 axles, 25 °C | 412 axles, 55 °C | Note |
| Axles | 800 | 800 | 412 | 412 = the typical train in proposal 3.3 |
| Front end | 28.96 | 28.64 | 14.9144 |   |
| Network | 121.365 | 80.5538 | 62.5032 |   |
| Alarm message | 4 | 4 | 4 |   |
| Total | 154.325 | 113.194 | 81.4176 | Limit is 90 s |
| Against the train log |   |   |   |   |
|   | Value | Unit |   | Note |
| Trains in the log, calibration cart excluded | 3830 | trains |   |   |
| Longest train that meets 90 s as proposed, 55 °C | 457 | axles |   |   |
| Longest train that meets 90 s as proposed, 25 °C | 630 | axles |   |   |
| Share of trains within 90 s as proposed, 55 °C | 0.6138 |   |   | R3 needs 99% |
| Share of trains within 90 s as proposed, 25 °C | 0.9554 |   |   | Fails even in a cool enclosure |
| Share of trains within 90 s, streamed, 55 °C | 1 |   |   |   |
| Longest alarm time in the log, streamed, 55 °C | 9.8865 | s |   |   |
| Streamed design, hardest case allowed by R4 |   |   |   |   |
|   | Value | Unit |   | Note |
| Passing time, 800 axles at 50 mph | 141.752 | s |   | Uses the closest axle spacing in the log; axles assumed evenly spaced |
| Processing time, 55 °C | 150.325 | s |   | Slightly longer than the passing time, so a small queue builds up |
| Alarm time after the last axle | 15.5737 | s |   | Starts 3 s late because the module wakes when the train arrives |
| Processing can slow by this much before 90 s is missed | 0.4951 |   |   | Margin for a hot box or for recording load; not tested above 55 °C |
| Passing time, 800 axles at 5 mph | 23.6253 | min |   |   |
| Raw audio for that train | 6.5319 | GB |   | Fits on the SSD |
| Alternatives to streaming |   |   |   |   |
|   | Value | Unit |   | Note |
| Both stages in parallel, still starting after the last axle: 800 axles, 55 °C | 125.365 | s |   | Still too slow, so parallel running alone is not a fix |
| Throughput needed to keep the proposed sequence | 336.606 | windows/s |   | More than twice the measured rate: a smaller network or a faster module |

**Sheet: R1 detection**

| What the label inventory can demonstrate (R1) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One-sided 95% limits use the exact binomial (Clopper-Pearson) method. |   |   |   |   |   |   |
| Recordings and bearings |   |   |   |   |   |   |
|   | Value | Note |   |   |   |   |
| Physical bearings in the inventory | 236 | One bearing is recorded on several passes |   |   |   |   |
| Recordings in the inventory | 1946 | Agrees with the proposal |   |   |   |   |
| Hold-out size, 20% of recordings | 389 | Agrees with the proposal |   |   |   |   |
| Recordings per bearing, mean | 8.2458 |   |   |   |   |   |
| Bearings opened at a shop | 142 |   |   |   |   |   |
| of which condemnable defect confirmed | 128 | The only bearings that count for R1 |   |   |   |   |
| of which no condemnable defect found | 14 | Labelled as defects in the inventory |   |   |   |   |
| Bearings labelled by ear only, never opened | 94 |   |   |   |   |   |
| of which recorded in the last 180 days of the inventory | 14 | Few can still be traced and opened |   |   |   |   |
| Share of opened bearings with no condemnable defect | 0.0986 |   |   |   |   |   |
| Opened bearings where teardown found the labelled class | 121 |   |   |   |   |   |
| Share of recordings from bearings never opened | 0.4152 | Would be in the hold-out without teardown proof |   |   |   |   |
| Confirmed bearings recorded on WD-400 stations | 42 | The pilot station model |   |   |   |   |
| Confirmed bearings with a single recording | 8 |   |   |   |   |   |
| Highest detection possible if two alarms were required | 0.9375 | Below 95%, so "two alarms before acting" is not a fix for R2 |   |   |   |   |
| Recordings sharing bearing, station and date with an earlier one | 117 | May be separate passes on one day; the audit should confirm |   |   |   |   |
| Random split by recording (as proposed) |   |   |   |   |   |   |
|   | Value | Note |   |   |   |   |
| Hold-out recordings whose bearing is also in the training set, expected | 0.9857 | Exact expectation over all random splits; per-bearing terms in Bearings column L |   |   |   |   |
| Different bearings in a hold-out of 389 recordings, expected | 165.119 | So the 389 results are not independent |   |   |   |   |
| Half-width of the proposal's interval at 95% detection | 0.0217 | Arithmetic agrees with the proposal (2.2 points) |   |   |   |   |
| One-sided 95% lower limit for 375 of 389, even if independent | 0.9443 | Below 95%: the prototype result would not demonstrate R1 even on the proposal's own count |   |   |   |   |
| Bearings needed to demonstrate 95% at 95% confidence |   |   |   |   |   |   |
| Misses allowed | Bearings needed | Check: P(this few misses \| 95%) | Chance to pass if true rate is 97% | 98% | 99% |   |
| 0 | 59 | 0.0485 | 0.1658 | 0.3036 | 0.5527 | smallest number that works |
| 1 | 93 | 0.05 | 0.2281 | 0.4427 | 0.7616 | smallest number that works |
| 2 | 124 | 0.0495 | 0.2777 | 0.5477 | 0.8716 | smallest number that works |
| 3 | 153 | 0.0494 | 0.3234 | 0.6337 | 0.9315 | smallest number that works |
| 4 | 181 | 0.0492 | 0.3651 | 0.7034 | 0.9637 | smallest number that works |
| 2 misses allowed, all confirmed bearings tested | 128 | 0.0426 | 0.2581 | 0.5271 | 0.8625 |   |
| 0 misses allowed, sealed set of 59 |   |   |   | 0.3036 |   |   |
| Best possible lower limit (no misses at all) |   |   |   |   |   |   |
| Group | Confirmed bearings | Lower limit | Share of bearings |   |   | Note |
| 20% of the confirmed bearings | 26 | 0.8912 | 0.2031 |   |   | A 20% hold-out of bearings cannot demonstrate R1 |
| WD-400 stations only | 42 | 0.9312 | 0.3281 |   |   | WD-300 bearings must be pooled to reach 59 |
| Cup | 67 | 0.9563 | 0.5234 |   |   |   |
| Cone | 38 | 0.9242 | 0.2969 |   |   |   |
| Roller | 23 | 0.8779 | 0.1797 |   |   | By class, R1 asks for reporting only |
| All confirmed bearings | 128 | 0.9769 | 1 |   |   |   |
| Rate of new evidence |   |   |   |   |   |   |
|   | Value | Note |   |   |   |   |
| Months covered, all stations | 31.7346 |   |   |   |   |   |
| Confirmed bearings per month, all six stations | 4.0335 |   |   |   |   |   |
| Months covered, three SNRR stations | 20.4336 |   |   |   |   |   |
| Confirmed bearings per month, three SNRR stations | 2.0554 |   |   |   |   |   |
| Labelled bearings per month, three SNRR stations, opened or not | 4.0619 | Upper figure if every suspect is opened |   |   |   |   |
| Recordings per confirmed bearing, median | 6 | 64th and 65th largest of 128 |   |   |   |   |
| Confirmed bearings expected in a 12-week pilot, low | 5.672 |   |   |   |   |   |
| high | 11.209 | Far below 59: the pilot cannot demonstrate R1 alone |   |   |   |   |
| Share of past teardowns done within 28 days of the last recording | 0.3944 | Task 4.2 allows 28 days (22 Jan to 19 Feb 2027) |   |   |   |   |
| Median days from last recording to teardown | 34 |   |   |   |   |   |

**Sheet: R2 false alarms**

| False alarm rate (R2) |   |   |
|---|---|---|
| Bearings per train come from the Q4 2025 train log. |   |   |
|   | Value | Note |
| Axles per train, mean | 405.035 | Train log; the proposal uses 412 |
| Bearings per train, mean | 810.07 |   |
| Bearings in 50 trains | 40503.5 |   |
| Share of normal bearings that must pass correctly | 1 | What R2 needs |
| False alarms per 50 trains at the 99.9% target | 40.5035 | R2 allows 1 |
| False alarms per 50 trains at the prototype rate | 36.4531 | 36 alarms in 40,000 normal recordings |
| Prototype rate divided by permitted rate | 36.4531 | times |
| Trains represented by 40,000 normal recordings | 49.3785 | Too few to measure a rate of 1 in 40,000 |
| Normal recordings needed, zero alarms, 95% confidence | 121336 |   |
| Bearing passes per station per day | 11241.2 | Train log, 92 days, 3 stations |
| Days for one station to record that many | 10.7939 | Practical at SN-058, which has fiber and no data limit |
| What a stricter threshold would cost (illustration only) |   |   |
|   | Value | Note |
| Separation implied by Table 1 | 4.9206 | Assumes normal, equal-variance scores and takes Table 1 at face value |
| Detection per pass at the R2 threshold | 0.8057 | Down from 96.4%. A threshold change alone is not enough on a single pass |
| Detection per bearing if any pass counts, confirmed bearings | 0.9819 | Uses each bearing's number of recordings and assumes passes are independent, so this is the optimistic end |
| Teardowns in the shadow pilot |   |   |
|   | Value | Note |
| Trains in the pilot, three stations | 3496.96 |   |
| False alarms at the prototype rate | 2549.5 | SNRR has agreed to open every bearing that alarms; a bearing left in service may alarm again |
| False alarms at the R2 limit | 69.9391 | Still a real load on the wheel shop |

**Sheet: Communications**

| Upload volume (R5) |   |   |   |   |
|---|---|---|---|---|
| Volumes are summed train by train in the Train log sheet. 1 GB = 10^9 bytes. |   |   |   |   |
| Monthly volume, GB |   |   |   |   |
|   | SN-058 | SN-082 | SN-107 | Note |
| Raw audio, 16 channels, Oct 2025 | 245.109 | 246.493 | 245.182 |   |
| Raw audio, 16 channels, Nov 2025 | 239.626 | 236.756 | 237.796 |   |
| Raw audio, 16 channels, Dec 2025 | 246.012 | 253.609 | 250.185 |   |
| One clip per bearing, Oct 2025 | 38.4541 | 38.5189 | 38.2427 |   |
| One clip per bearing, Nov 2025 | 37.7043 | 37.2893 | 37.5266 |   |
| One clip per bearing, Dec 2025 | 38.7289 | 39.984 | 39.3787 |   |
| Raw audio, highest month | 246.012 | 253.609 | 250.185 |   |
| Clips, highest month | 38.7289 | 39.984 | 39.3787 |   |
| Monthly limit | none | 100 | 50 |   |
| Clips plus present use | 44.7289 | 45.984 | 45.3787 | Fits, but SN-107 is left with little room for a busier month |
| 20% of clips plus present use | 13.7458 | 13.9968 | 13.8757 | Example: all suspects plus a random sample of normals |
| Days until raw upload reaches the limit |   | 11.2677 | 5.3464 |   |
| Raw audio produced per day, GB | 8.0925 | 8.3424 | 8.2298 |   |
| Most that can be sent per day after the limit, GB |   | 1.3824 | 1.3824 | The backlog never clears, so the 7 days in R5 are missed |
| Days of raw audio the SSD can hold | 24.22 | 23.4944 | 23.8159 | Raw audio can stay at the station for about three weeks |
| The proposal's figure |   |   |   |   |
|   | Value |   |   | Note |
| Proposal: one channel, 150 s, 420 trains | 18.144 |   |   | GB per month. 0.288 MB/s is the rate of one channel |
| Same calculation with 16 channels | 290.304 |   |   | GB per month |
| Mean passing time in the log | 2.0783 |   |   | minutes. The proposal uses 2.5 |
| Mean size of one clip | 0.1115 |   |   | MB |

**Sheet: Power SN-107**

| Solar balance and battery autonomy at SN-107 Gouverneur (R6) |   |   |   |   |   |
|---|---|---|---|---|---|
| Panels, efficiency, battery and sun hours from the site data sheet; module power from TR-26-017. |   |   |   |   |   |
| Average load |   |   |   |   |   |
|   | As installed | As proposed, always on | Suspended between trains | Same, busiest 4 days |   |
| Module on-time per day, s |   | 1055.97 | 1881.99 | 2354.69 |   |
| Module power when working, W |   | 23.4 | 26.9 | 26.9 | Streamed: network and front end assumed to add |
| Module power between trains, W |   | 9.1 | 1.1 | 1.1 |   |
| Module average, W | 0 | 9.2748 | 1.662 | 1.8031 |   |
| Station total, W | 39 | 48.2748 | 40.662 | 40.8031 |   |
| Energy per day, Wh | 936 | 1158.59 | 975.888 | 979.275 |   |
| Battery autonomy with no sun, days | 4.3761 | 3.5353 | 4.1972 | 4.1827 | R6 needs 4 |
| Monthly energy balance, average weather, Wh per day |   |   |   |   |   |
| Month | Sun hours per day | Harvest | Balance as installed | Balance as proposed | Balance suspended |
| Jan | 2.6 | 1414.4 | 478.4 | 255.805 | 438.512 |
| Feb | 3.5 | 1904 | 968 | 745.405 | 928.112 |
| Mar | 4.3 | 2339.2 | 1403.2 | 1180.61 | 1363.31 |
| Apr | 4.5 | 2448 | 1512 | 1289.41 | 1472.11 |
| May | 4.9 | 2665.6 | 1729.6 | 1507.01 | 1689.71 |
| Jun | 5.1 | 2774.4 | 1838.4 | 1615.81 | 1798.51 |
| Jul | 5.3 | 2883.2 | 1947.2 | 1724.61 | 1907.31 |
| Aug | 5 | 2720 | 1784 | 1561.41 | 1744.11 |
| Sep | 4.5 | 2448 | 1512 | 1289.41 | 1472.11 |
| Oct | 3.3 | 1795.2 | 859.2 | 636.606 | 819.312 |
| Nov | 2.1 | 1142.4 | 206.4 | -16.1945 | 166.512 |
| Dec | 1.9 | 1033.6 | 97.6 | -124.995 | 57.7124 |
| Limits |   |   |   |   |   |
|   | Value | Note |   |   |   |
| Added load that still leaves 4 days of autonomy, W | 3.6667 | Autonomy is the tighter limit |   |   |   |
| Added load the array can carry in December, W | 4.0667 |   |   |   |   |
| Left for the rest of the kit (converter loss, box, modem), W | 1.8635 | None of this has been measured |   |   |   |
| Array needed in December if the module stays on, W | 896.745 | More than the 800 W fitted; more panels need a second mast |   |   |   |
| Shortfall accumulated over November and December, Wh | 4360.67 |   |   |   |   |
| Usable battery, Wh | 4096 | Smaller than the shortfall: the battery runs flat by the end of December in average weather |   |   |   |
| Autonomy as proposed with one more 100 Ah battery, days | 4.4191 | Restores autonomy but not the December energy balance |   |   |   |

**Sheet: Schedule**

| Schedule with corrected inputs (R7) |   |   |   |   |   |
|---|---|---|---|---|---|
| Same convention as the project workbook: working weeks, Monday start, Friday finish, no holidays. |   |   |   |   |   |
| A. As planned (Rev 2) |   |   |   |   |   |
| ID | Task | Weeks | Start | Finish | Basis |
| 1.1 | Label audit and dataset freeze | 6 | 2026-04-06 | 2026-05-15 |   |
| 1.2 | Port front end to E40 | 8 | 2026-04-06 | 2026-05-29 |   |
| 2.1 | Classifier training and evaluation | 10 | 2026-05-18 | 2026-07-24 | Assumes Emma Yang full time |
| 2.2 | INT8 conversion and on-device optimisation | 6 | 2026-07-27 | 2026-09-04 |   |
| 3.1 | Order and receive modules | 8 | 2026-06-01 | 2026-07-24 | 8 weeks assumed |
| 3.2 | Kit assembly and burn-in | 5 | 2026-09-07 | 2026-10-09 |   |
| 3.3 | Trackside installation | 3 | 2026-10-12 | 2026-10-30 | Must finish by 13 Nov 2026, or wait for 12 Apr 2027 |
| 4.1 | Shadow pilot | 12 | 2026-11-02 | 2027-01-22 |   |
| 4.2 | Teardown confirmation | 4 | 2027-01-25 | 2027-02-19 |   |
| 4.3 | Report to SNRR | 1 | 2027-02-22 | 2027-02-26 | R7: 26 Feb 2027 |
| B. Only the module lead time corrected |   |   |   |   |   |
| ID | Task | Weeks | Start | Finish | Basis |
| 1.1 | Label audit and dataset freeze | 6 | 2026-04-06 | 2026-05-15 |   |
| 1.2 | Port front end to E40 | 8 | 2026-04-06 | 2026-05-29 |   |
| 2.1 | Classifier training and evaluation | 10 | 2026-05-18 | 2026-07-24 |   |
| 2.2 | INT8 conversion and on-device optimisation | 6 | 2026-07-27 | 2026-09-04 |   |
| 3.1 | Order and receive modules | 20 | 2026-06-01 | 2026-10-16 | Larkfield quote LE-20418: 20 weeks |
| 3.2 | Kit assembly and burn-in | 5 | 2026-10-19 | 2026-11-20 |   |
| 3.3 | Trackside installation | 3 | 2027-04-12 | 2027-04-30 | Must finish by 13 Nov 2026, or wait for 12 Apr 2027 |
| 4.1 | Shadow pilot | 12 | 2027-05-03 | 2027-07-23 |   |
| 4.2 | Teardown confirmation | 4 | 2027-07-26 | 2027-08-20 |   |
| 4.3 | Report to SNRR | 1 | 2027-08-23 | 2027-08-27 | R7: 26 Feb 2027 |
| C. Only Emma Yang's availability corrected |   |   |   |   |   |
| ID | Task | Weeks | Start | Finish | Basis |
| 1.1 | Label audit and dataset freeze | 6 | 2026-04-06 | 2026-05-15 |   |
| 1.2 | Port front end to E40 | 8 | 2026-04-06 | 2026-05-29 |   |
| 2.1 | Classifier training and evaluation |   | 2026-05-18 | 2026-09-18 | 10 person-weeks at 40% to 31 Jul and 80% after; week by week on the Staffing sheet |
| 2.2 | INT8 conversion and on-device optimisation | 6 | 2026-09-21 | 2026-10-30 |   |
| 3.1 | Order and receive modules | 8 | 2026-06-01 | 2026-07-24 |   |
| 3.2 | Kit assembly and burn-in | 5 | 2026-11-02 | 2026-12-04 |   |
| 3.3 | Trackside installation | 3 | 2027-04-12 | 2027-04-30 | Must finish by 13 Nov 2026, or wait for 12 Apr 2027 |
| 4.1 | Shadow pilot | 12 | 2027-05-03 | 2027-07-23 |   |
| 4.2 | Teardown confirmation | 4 | 2027-07-26 | 2027-08-20 |   |
| 4.3 | Report to SNRR | 1 | 2027-08-23 | 2027-08-27 | R7: 26 Feb 2027 |
| D. Both corrected |   |   |   |   |   |
| ID | Task | Weeks | Start | Finish | Basis |
| 1.1 | Label audit and dataset freeze | 6 | 2026-04-06 | 2026-05-15 |   |
| 1.2 | Port front end to E40 | 8 | 2026-04-06 | 2026-05-29 |   |
| 2.1 | Classifier training and evaluation |   | 2026-05-18 | 2026-09-18 | As case C |
| 2.2 | INT8 conversion and on-device optimisation | 6 | 2026-09-21 | 2026-10-30 |   |
| 3.1 | Order and receive modules | 20 | 2026-06-01 | 2026-10-16 | 20 weeks |
| 3.2 | Kit assembly and burn-in | 5 | 2026-11-02 | 2026-12-04 |   |
| 3.3 | Trackside installation | 3 | 2027-04-12 | 2027-04-30 | Must finish by 13 Nov 2026, or wait for 12 Apr 2027 |
| 4.1 | Shadow pilot | 12 | 2027-05-03 | 2027-07-23 |   |
| 4.2 | Teardown confirmation | 4 | 2027-07-26 | 2027-08-20 |   |
| 4.3 | Report to SNRR | 1 | 2027-08-23 | 2027-08-27 | R7: 26 Feb 2027 |
| E. Workable revision proposed by this review |   |   |   |   |   |
| ID | Task | Weeks | Start | Finish | Basis |
| 3.1 | Order and receive 4 modules | 20 | 2026-03-30 | 2026-08-14 | Order placed by Fri 27 Mar 2026 |
| 1.1 | Label audit and dataset freeze | 6 | 2026-04-06 | 2026-05-15 | As planned |
| 1.1a | Retest of prototype, split by bearing | 3 | 2026-04-06 | 2026-04-24 | New. Result goes into Rev 3 |
| G | Rev 3 to committee, decision | 1 | 2026-04-27 | 2026-05-01 | Decision by 1 May 2026 |
| 1.2 | Port front end, streamed, with suspend | 8 | 2026-05-04 | 2026-06-26 | Hunter has no 26-04 work after 29 May in Rev 2, so a later start costs nothing |
| 2.1 | Classifier training and evaluation |   | 2026-04-27 | 2026-09-18 | Preparation from 27 Apr; same 10 person-weeks, see Staffing |
| 2.2a | Streaming and INT8 build using the prototype | 7 | 2026-06-29 | 2026-08-14 | Part of 2.2 brought forward |
| 3.2 | Kit assembly and burn-in | 5 | 2026-08-17 | 2026-09-18 | No longer waits for the trained classifier |

… (11 more rows in the original file)

**Sheet: Staffing**

| Weekly load against availability |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Load = sum of effort shares of the tasks running that week. Availability is from the resource plan of 2 Mar 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week by week. Red = load above availability |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Available |   |   |   |   | Load, Rev 2 plan |   |   |   |   | Load, revision E |   |   |   |   |
| Week of | T. Diaz | E. Yang | A. Hunter | K. Li | R. Wright | T. Diaz | E. Yang | A. Hunter | K. Li | R. Wright | T. Diaz | E. Yang | A. Hunter | K. Li | R. Wright |
| 2026-04-06 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0.75 | 0.5 | 0 | 0.15 | 0.4 | 0 | 0.5 | 0 |
| 2026-04-13 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0.75 | 0.5 | 0 | 0.15 | 0.4 | 0 | 0.5 | 0 |
| 2026-04-20 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0.75 | 0.5 | 0 | 0.15 | 0.4 | 0 | 0.5 | 0 |
| 2026-04-27 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0.75 | 0.5 | 0 | 0.1 | 0.4 | 0 | 0.5 | 0 |
| 2026-05-04 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0.75 | 0.5 | 0 | 0.2 | 0.4 | 0.75 | 0.5 | 0 |
| 2026-05-11 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0.75 | 0.5 | 0 | 0.2 | 0.4 | 0.75 | 0.5 | 0 |
| 2026-05-18 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.15 | 1 | 0.75 | 0.1 | 0 | 0.2 | 0.4 | 0.75 | 0.1 | 0 |
| 2026-05-25 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.15 | 1 | 0.75 | 0.1 | 0 | 0.2 | 0.4 | 0.75 | 0.1 | 0 |
| 2026-06-01 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.1 | 1 | 0 | 0.1 | 0 | 0.2 | 0.4 | 0.75 | 0.1 | 0 |
| 2026-06-08 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.1 | 1 | 0 | 0.1 | 0 | 0.2 | 0.4 | 0.75 | 0.1 | 0 |
| 2026-06-15 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.1 | 1 | 0 | 0.1 | 0 | 0.2 | 0.4 | 0.75 | 0.1 | 0 |
| 2026-06-22 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.1 | 1 | 0 | 0.1 | 0 | 0.2 | 0.4 | 0.75 | 0.1 | 0 |
| 2026-06-29 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.1 | 1 | 0 | 0.1 | 0 | 0.15 | 0.4 | 0.5 | 0.1 | 0 |
| 2026-07-06 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.1 | 1 | 0 | 0.1 | 0 | 0.15 | 0.4 | 0.5 | 0.1 | 0 |
| 2026-07-13 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.1 | 1 | 0 | 0.1 | 0 | 0.15 | 0.4 | 0.5 | 0.1 | 0 |
| 2026-07-20 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.1 | 1 | 0 | 0.1 | 0 | 0.15 | 0.4 | 0.5 | 0.1 | 0 |
| 2026-07-27 | 0.6 | 0.4 | 0.75 | 0.5 | 0.2 | 0.05 | 0.5 | 0.75 | 0 | 0 | 0.15 | 0.4 | 0.5 | 0.1 | 0 |
| 2026-08-03 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.05 | 0.5 | 0.75 | 0 | 0 | 0.15 | 0.8 | 0.5 | 0.1 | 0 |
| 2026-08-10 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.05 | 0.5 | 0.75 | 0 | 0 | 0.15 | 0.8 | 0.5 | 0.1 | 0 |
| 2026-08-17 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.05 | 0.5 | 0.75 | 0 | 0 | 0.15 | 0.8 | 0.75 | 0.1 | 0.1 |
| 2026-08-24 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.05 | 0.5 | 0.75 | 0 | 0 | 0.15 | 0.8 | 0.75 | 0.1 | 0.1 |
| 2026-08-31 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.05 | 0.5 | 0.75 | 0 | 0 | 0.15 | 0.8 | 0.75 | 0.1 | 0.1 |
| 2026-09-07 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.1 | 0.1 | 0.75 | 0 | 0.1 | 0.15 | 0.8 | 0.75 | 0.1 | 0.1 |
| 2026-09-14 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.1 | 0.1 | 0.75 | 0 | 0.1 | 0.15 | 0.8 | 0.75 | 0.1 | 0.1 |
| 2026-09-21 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.1 | 0.1 | 0.75 | 0 | 0.1 | 0.05 | 0.5 | 0.5 | 0 | 0 |
| 2026-09-28 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.1 | 0.1 | 0.75 | 0 | 0.1 | 0.05 | 0.5 | 0.5 | 0 | 0 |
| 2026-10-05 | 0.6 | 0.8 | 0.75 | 0.5 | 1 | 0.1 | 0.1 | 0.75 | 0 | 0.1 | 0.25 | 0.5 | 0.75 | 0 | 1 |
| 2026-10-12 | 0.6 | 0.8 | 0.75 | 0.5 | 1 | 0.2 | 0 | 0.25 | 0 | 1 | 0.25 | 0.5 | 0.75 | 0 | 1 |
| 2026-10-19 | 0.6 | 0.8 | 0.75 | 0.5 | 1 | 0.2 | 0 | 0.25 | 0 | 1 | 0.25 | 0.5 | 0.75 | 0 | 1 |
| 2026-10-26 | 0.6 | 0.8 | 0.75 | 0.5 | 1 | 0.2 | 0 | 0.25 | 0 | 1 | 0.05 | 0.5 | 0.5 | 0 | 0 |
| 2026-11-02 | 0.6 | 0.8 | 0.75 | 0.5 | 1 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2026-11-09 | 0.6 | 0.8 | 0.75 | 0.5 | 1 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2026-11-16 | 0.6 | 0.8 | 0.75 | 0.5 | 1 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2026-11-23 | 0.6 | 0.8 | 0.75 | 0.5 | 1 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2026-11-30 | 0.6 | 0.8 | 0.75 | 0.5 | 1 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2026-12-07 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2026-12-14 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2026-12-21 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2026-12-28 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2027-01-04 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2027-01-11 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2027-01-18 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 | 0.25 | 0.25 | 0.2 | 0.4 | 0.05 |
| 2027-01-25 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0 | 0.5 | 0 | 0.05 | 0.05 | 0 | 0.2 | 0 |
| 2027-02-01 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0 | 0.5 | 0 | 0.05 | 0.05 | 0 | 0.2 | 0 |
| 2027-02-08 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0 | 0.5 | 0 | 0.05 | 0.05 | 0 | 0.2 | 0 |
| 2027-02-15 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.15 | 0.1 | 0 | 0.5 | 0 | 0.05 | 0.05 | 0 | 0.2 | 0 |
| 2027-02-22 | 0.6 | 0.8 | 0.75 | 0.5 | 0.2 | 0.6 | 0.2 | 0.1 | 0.2 | 0 | 0.6 | 0.2 | 0.1 | 0.2 | 0 |
| Weeks with overload |   |   |   |   |   | 0 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total, revision E |   |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| When task 2.1 finishes at the availability planned for Emma Yang |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weeks at 40%: 18 May to 31 July |   |   |   | 11 |   |   |   |   |   |   |   |   |   |   |   |
| Person-weeks done by 31 July |   |   |   | 4.4 |   |   |   |   |   |   |   |   |   |   |   |
| Finish of task 2.1 |   |   |   | 2026-09-18 |   |   |   |   |   |   |   |   |   |   |   |
| Person-weeks in 2.1, revision E (needs 10) |   |   |   | 10.4 |   |   |   |   |   |   |   |   |   |   |   |
| Effort shares used for the Rev 2 load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (35 more rows in the original file)

**Sheet: Claims checked**

| Proposal claims recalculated |   |   |   |   |
|---|---|---|---|---|
| Also found sound without a calculation: INT8 and FP16 outputs agree on 99.8% of 10,000 windows; peak memory is 3.1 of 8 GB; SN-058 and SN-082 have ample utility power. |   |   |   |   |
| Claim in the proposal | Proposal | Recalculated | Result | Comment |
| Typical train has 412 axles (3.3) | 412 | 405.035 | Sound | Log mean; median is 424 |
| About 420 trains a month at each station (5) | 420 | 425.556 | Sound | Calibration cart runs excluded |
| 1,946 defect recordings (4) | 1946 | 1946 | Sound | But from 236 bearings |
| 0.5 to 20 kHz band is available from WD-300 recordings (3.2), kHz | 20 | 24 | Sound | WD-300 samples at 48 kHz, so its upper limit is 24 kHz |
| 6 m clip is a little over two wheel turns (3.1) | 2 | 2.0886 | Sound | 36 in wheel, reviewer assumption |
| E40 draws about 23 W running (6) | 23 | 23.4 | Sound |   |
| One window takes 0.6 ms (3.3) | 0.6 | 6.3211 | Not sound | Rated peak, not sustained speed |
| Classifier needs about 6 s per typical train (3.3) | 6 | 62.5032 | Not sound | Network only at 55 °C; the front end adds 15 s and the message 4 s |
| Plus or minus 2.2 points on 389 recordings (4) | 0.022 | 0.0217 | Arithmetic only | Recordings of one bearing are not independent |
| 99.9% correctly passed is enough for R2 (4) | 0.999 | 1 | Not sound |   |
| About 18 GB a month per station (5) | 18 | 250.185 | Not sound | One channel counted, 16 recorded |
| Added load below 1 W (6) | 1 | 9.2748 | Not sound | Module idles at 9.1 W with the network loaded |
| Modules arrive in 8 weeks (schedule) | 8 | 20 | Not sound | Larkfield quote LE-20418, 3 Mar 2026 |

**Sheet: Bearings**

| One row per physical bearing |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts and fields are looked up from the Recordings sheet. |   |   |   |   |   |   |   |   |   |   |   |
| bearing\_id | First row | Recordings | Station model | Label class | Label source | Teardown result | Confirmed defect (1/0) | Last recorded | Teardown date | Days last recording to teardown | P(in hold-out, none in training) |
| B0001 | 1 | 1 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-07-08 | 2023-08-14 | 37 | 1 |
| B0002 | 2 | 1 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-07-23 | 2023-09-08 | 47 | 1 |
| B0003 | 3 | 6 | WD-300 | CONE | LISTENER | not opened | 0 | 2023-08-13 |   |   | 0.0003 |
| B0004 | 4 | 7 | WD-300 | ROLLER | LISTENER | not opened | 0 | 2023-08-08 |   |   | 0.0001 |
| B0005 | 5 | 20 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-10-12 | 2023-12-01 | 50 | 0 |
| B0006 | 17 | 29 | WD-300 | CONE | TEARDOWN | NDF | 0 | 2023-11-23 | 2023-12-12 | 19 | 0 |
| B0007 | 24 | 12 | WD-300 | CONE | LISTENER | not opened | 0 | 2023-09-07 |   |   | 0 |
| B0008 | 32 | 3 | WD-300 | CONE | TEARDOWN | CONE | 1 | 2023-08-23 | 2023-10-11 | 49 | 0.0397 |
| B0009 | 41 | 7 | WD-300 | CONE | LISTENER | not opened | 0 | 2023-09-25 |   |   | 0.0001 |
| B0010 | 44 | 2 | WD-300 | ROLLER | TEARDOWN | ROLLER | 1 | 2023-08-30 | 2023-09-22 | 23 | 0.1995 |
| B0011 | 52 | 7 | WD-300 | ROLLER | TEARDOWN | ROLLER | 1 | 2023-10-11 | 2023-11-19 | 39 | 0.0001 |
| B0012 | 53 | 3 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-09-16 | 2023-10-19 | 33 | 0.0397 |
| B0013 | 62 | 26 | WD-300 | CUP | LISTENER | not opened | 0 | 2024-01-04 |   |   | 0 |
| B0014 | 64 | 7 | WD-300 | CONE | TEARDOWN | CONE | 1 | 2023-09-30 | 2023-10-12 | 12 | 0.0001 |
| B0015 | 81 | 11 | WD-300 | ROLLER | LISTENER | not opened | 0 | 2023-11-11 |   |   | 0 |
| B0016 | 86 | 14 | WD-300 | CUP | LISTENER | not opened | 0 | 2023-11-03 |   |   | 0 |
| B0017 | 104 | 2 | WD-300 | CONE | TEARDOWN | CONE | 1 | 2023-10-07 | 2023-10-20 | 13 | 0.1995 |
| B0018 | 105 | 11 | WD-300 | CONE | LISTENER | not opened | 0 | 2023-11-23 |   |   | 0 |
| B0019 | 113 | 4 | WD-300 | CUP | TEARDOWN | NDF | 0 | 2023-10-10 | 2023-11-24 | 45 | 0.0079 |
| B0020 | 118 | 3 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-10-14 | 2023-11-07 | 24 | 0.0397 |
| B0021 | 120 | 28 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2024-01-01 | 2024-02-16 | 46 | 0 |
| B0022 | 130 | 15 | WD-300 | CONE | TEARDOWN | CUP | 1 | 2023-12-26 | 2024-01-25 | 30 | 0 |
| B0023 | 134 | 7 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-10-28 | 2023-11-24 | 27 | 0.0001 |
| B0024 | 148 | 14 | WD-300 | CONE | TEARDOWN | CONE | 1 | 2023-11-27 | 2023-12-23 | 26 | 0 |
| B0025 | 152 | 6 | WD-300 | ROLLER | TEARDOWN | ROLLER | 1 | 2023-11-12 | 2024-01-03 | 52 | 0.0003 |
| B0026 | 157 | 1 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-10-22 | 2023-12-15 | 54 | 1 |
| B0027 | 170 | 7 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-11-11 | 2023-12-17 | 36 | 0.0001 |
| B0028 | 186 | 3 | WD-300 | CONE | TEARDOWN | CONE | 1 | 2023-11-04 | 2023-11-24 | 20 | 0.0397 |
| B0029 | 189 | 3 | WD-300 | ROLLER | TEARDOWN | CUP | 1 | 2023-11-06 | 2023-12-27 | 51 | 0.0397 |
| B0030 | 202 | 10 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-12-13 | 2024-01-27 | 45 | 0 |
| B0031 | 204 | 8 | WD-300 | ROLLER | TEARDOWN | NDF | 0 | 2023-11-27 | 2024-01-19 | 53 | 0 |
| B0032 | 212 | 12 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-12-19 | 2024-01-02 | 14 | 0 |
| B0033 | 220 | 8 | WD-300 | CUP | LISTENER | not opened | 0 | 2023-12-04 |   |   | 0 |
| B0034 | 246 | 3 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-11-24 | 2023-12-23 | 29 | 0.0397 |
| B0035 | 255 | 2 | WD-300 | CONE | TEARDOWN | NDF | 0 | 2023-11-24 | 2024-01-05 | 42 | 0.1995 |
| B0036 | 264 | 18 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2024-01-30 | 2024-02-12 | 13 | 0 |
| B0037 | 272 | 6 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-12-08 | 2024-01-27 | 50 | 0.0003 |
| B0038 | 282 | 7 | WD-300 | CONE | TEARDOWN | CONE | 1 | 2023-12-22 | 2024-01-10 | 19 | 0.0001 |
| B0039 | 285 | 2 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-12-08 | 2024-01-11 | 34 | 0.1995 |
| B0040 | 296 | 7 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2023-12-22 | 2024-02-11 | 51 | 0.0001 |
| B0041 | 302 | 5 | WD-300 | CUP | LISTENER | not opened | 0 | 2023-12-28 |   |   | 0.0016 |
| B0042 | 303 | 2 | WD-300 | ROLLER | TEARDOWN | ROLLER | 1 | 2023-12-10 | 2023-12-22 | 12 | 0.1995 |
| B0043 | 314 | 6 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2024-01-02 | 2024-02-22 | 51 | 0.0003 |
| B0044 | 320 | 11 | WD-300 | CONE | LISTENER | not opened | 0 | 2024-01-22 |   |   | 0 |
| B0045 | 330 | 6 | WD-300 | CONE | TEARDOWN | CONE | 1 | 2024-01-04 | 2024-02-24 | 51 | 0.0003 |
| B0046 | 343 | 13 | WD-300 | ROLLER | LISTENER | not opened | 0 | 2024-02-15 |   |   | 0 |
| B0047 | 348 | 9 | WD-300 | CUP | LISTENER | not opened | 0 | 2024-01-23 |   |   | 0 |
| B0048 | 364 | 6 | WD-300 | ROLLER | TEARDOWN | ROLLER | 1 | 2024-01-17 | 2024-03-07 | 50 | 0.0003 |
| B0049 | 375 | 3 | WD-300 | ROLLER | LISTENER | not opened | 0 | 2024-01-18 |   |   | 0.0397 |
| B0050 | 377 | 2 | WD-300 | ROLLER | LISTENER | not opened | 0 | 2024-01-18 |   |   | 0.1995 |
| B0051 | 383 | 2 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2024-01-18 | 2024-03-06 | 48 | 0.1995 |
| B0052 | 401 | 5 | WD-300 | ROLLER | TEARDOWN | ROLLER | 1 | 2024-02-01 | 2024-03-05 | 33 | 0.0016 |
| B0053 | 406 | 1 | WD-300 | ROLLER | LISTENER | not opened | 0 | 2024-01-25 |   |   | 1 |
| B0054 | 414 | 8 | WD-300 | CONE | TEARDOWN | CONE | 1 | 2024-02-28 | 2024-03-20 | 21 | 0 |
| B0055 | 417 | 15 | WD-300 | CUP | LISTENER | not opened | 0 | 2024-04-07 |   |   | 0 |
| B0056 | 423 | 13 | WD-300 | CUP | TEARDOWN | NDF | 0 | 2024-04-10 | 2024-04-29 | 19 | 0 |
| B0057 | 429 | 2 | WD-300 | CUP | TEARDOWN | CUP | 1 | 2024-03-04 | 2024-04-20 | 47 | 0.1995 |

… (179 more rows in the original file)

**Sheet: SN-107 daily**

| Module on-time per day at SN-107 |   |   |   |   |   |
|---|---|---|---|---|---|
| Used for the streamed and suspended design. On-time = passing time plus the allowance per train on the Inputs sheet. |   |   |   |   |   |
| Date | Trains | Axles | Passing time s | On-time s | Mean of 4 days s |
| 2025-10-01 | 14 | 5496 | 1808.58 | 1962.58 |   |
| 2025-10-02 | 13 | 4844 | 1445.94 | 1588.94 |   |
| 2025-10-03 | 14 | 5296 | 1522.78 | 1676.78 |   |
| 2025-10-04 | 15 | 5874 | 1903.23 | 2068.23 | 1824.13 |
| 2025-10-05 | 11 | 4958 | 1384.89 | 1505.89 | 1709.96 |
| 2025-10-06 | 13 | 5138 | 1567.73 | 1710.73 | 1740.41 |
| 2025-10-07 | 16 | 6446 | 1899.57 | 2075.57 | 1840.1 |
| 2025-10-08 | 14 | 5034 | 1519.49 | 1673.49 | 1741.42 |
| 2025-10-09 | 15 | 6112 | 2945.47 | 3110.47 | 2142.56 |
| 2025-10-10 | 12 | 4792 | 1470.78 | 1602.78 | 2115.58 |
| 2025-10-11 | 14 | 5004 | 1562.8 | 1716.8 | 2025.88 |
| 2025-10-12 | 13 | 6134 | 1862.07 | 2005.07 | 2108.78 |
| 2025-10-13 | 14 | 6266 | 1886.16 | 2040.16 | 1841.2 |
| 2025-10-14 | 15 | 6180 | 1849.63 | 2014.63 | 1944.16 |
| 2025-10-15 | 13 | 5446 | 1700.79 | 1843.79 | 1975.91 |
| 2025-10-16 | 16 | 6934 | 2046.62 | 2222.62 | 2030.3 |
| 2025-10-17 | 13 | 5562 | 1533.53 | 1676.53 | 1939.39 |
| 2025-10-18 | 16 | 6056 | 1757.22 | 1933.22 | 1919.04 |
| 2025-10-19 | 10 | 4162 | 1139.86 | 1249.86 | 1770.56 |
| 2025-10-20 | 17 | 6870 | 2042.81 | 2229.81 | 1772.36 |
| 2025-10-21 | 13 | 5634 | 1682.72 | 1825.72 | 1809.65 |
| 2025-10-22 | 14 | 5884 | 1698.18 | 1852.18 | 1789.39 |
| 2025-10-23 | 14 | 5346 | 1669.28 | 1823.28 | 1932.75 |
| 2025-10-24 | 13 | 5008 | 1485.96 | 1628.96 | 1782.54 |
| 2025-10-25 | 13 | 5120 | 1602.81 | 1745.81 | 1762.56 |
| 2025-10-26 | 13 | 5928 | 1687.37 | 1830.37 | 1757.1 |
| 2025-10-27 | 14 | 5280 | 1779.59 | 1933.59 | 1784.68 |
| 2025-10-28 | 14 | 5202 | 1553.14 | 1707.14 | 1804.23 |
| 2025-10-29 | 15 | 5352 | 1677.08 | 1842.08 | 1828.29 |
| 2025-10-30 | 17 | 6376 | 1833.47 | 2020.47 | 1875.82 |
| 2025-10-31 | 14 | 5240 | 1688.41 | 1842.41 | 1853.03 |
| 2025-11-01 | 12 | 4288 | 1454.81 | 1586.81 | 1822.94 |
| 2025-11-02 | 18 | 7844 | 2535.21 | 2733.21 | 2045.73 |
| 2025-11-03 | 15 | 6402 | 1823.74 | 1988.74 | 2037.79 |
| 2025-11-04 | 13 | 5064 | 1637.03 | 1780.03 | 2022.2 |
| 2025-11-05 | 12 | 4962 | 1578.14 | 1710.14 | 2053.03 |
| 2025-11-06 | 14 | 5882 | 1805.98 | 1959.98 | 1859.72 |
| 2025-11-07 | 14 | 5142 | 1527.43 | 1681.43 | 1782.9 |
| 2025-11-08 | 15 | 6634 | 2092.47 | 2257.47 | 1902.25 |
| 2025-11-09 | 14 | 6498 | 1790.97 | 1944.97 | 1960.96 |
| 2025-11-10 | 15 | 6464 | 1790.15 | 1955.15 | 1959.76 |
| 2025-11-11 | 12 | 4764 | 1375.25 | 1507.25 | 1916.21 |
| 2025-11-12 | 15 | 5686 | 1594.32 | 1759.32 | 1791.67 |
| 2025-11-13 | 16 | 6690 | 1912.04 | 2088.04 | 1827.44 |
| 2025-11-14 | 16 | 6108 | 1786.71 | 1962.71 | 1829.33 |
| 2025-11-15 | 11 | 4158 | 1260.78 | 1381.78 | 1797.96 |
| 2025-11-16 | 15 | 6862 | 2292.22 | 2457.22 | 1972.44 |
| 2025-11-17 | 14 | 4698 | 1413.48 | 1567.48 | 1842.3 |
| 2025-11-18 | 14 | 5254 | 1519.13 | 1673.13 | 1769.9 |
| 2025-11-19 | 13 | 5244 | 1578.66 | 1721.66 | 1854.87 |
| 2025-11-20 | 15 | 5462 | 1726.39 | 1891.39 | 1713.42 |
| 2025-11-21 | 14 | 6014 | 1868.03 | 2022.03 | 1827.06 |
| 2025-11-22 | 13 | 4592 | 1478.67 | 1621.67 | 1814.19 |
| 2025-11-23 | 12 | 5254 | 1594.91 | 1726.91 | 1815.5 |
| 2025-11-24 | 15 | 6036 | 1739.87 | 1904.87 | 1818.87 |
| 2025-11-25 | 17 | 6780 | 2131.68 | 2318.68 | 1893.03 |
| 2025-11-26 | 11 | 4638 | 1401.69 | 1522.69 | 1868.29 |

… (35 more rows in the original file)

… (3 more sheets in the original file: Bench data, Train log, Recordings)

## 26-04\_RD-11\_Gate1\_Feasibility\_Review.docx

[Open the file](output/26-04_RD-11_Gate1_Feasibility_Review.docx) · Word document, 131 KB

#### 1. Project

| **Project no. and title**      | 26-04, On-site acoustic classification of bearing defects for the WD-400 wayside station                                                                                                                                                                                                                                  |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Proposal revision and date** | Rev 2, 27 February 2026                                                                                                                                                                                                                                                                                                   |
| **Proposer**                   | Tariq Diaz, Principal Engineer                                                                                                                                                                                                                                                                                            |
| **Reviewer**                   | Kelly Tran, Senior Research Scientist. No part in preparing the proposal.                                                                                                                                                                                                                                                 |
| **Review date**                | 20 March 2026                                                                                                                                                                                                                                                                                                             |
| **Documents reviewed**         | Proposal Rev 2; Schedule and Staffing workbook (Rev 2, with the resource plan of 2 March 2026); E40 bench results TR-26-017; Bearing Label Inventory, 28 February 2026; SNRR Train Log, Q4 2025; Pilot Site Data Sheets, issue 4. Calculations: 26-04_Gate1_Review_Calculations.xlsx. The cost estimate was not reviewed. |

#### 2. Recommendation

| **Recommendation**      | **Use when**                                                                                                                                       |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Proceed                 | The project can meet its requirements as planned.                                                                                                  |
| Proceed with conditions | The project can meet its requirements once the listed conditions are met. The conditions can be closed by the project team without another review. |
| **Revise and resubmit** | **The aim looks achievable, but the plan needs changes that the committee should see before it commits the team.**                                 |
| Do not proceed          | The project cannot meet its requirements, and no workable change has been found.                                                                   |

**Revise and resubmit.** The aim looks achievable, but Rev 2 cannot meet R1, R2, R3, R5, R6 or R7 as written.

**Evidence (R1, R2).** The 96.4% detection result comes almost entirely from bearings also used in training, so it does not show performance on new bearings. The false alarm target would allow about 40 false alarms per 50 trains; R2 allows one.

**Schedule (R7).** The processor modules take 20 weeks to arrive, not 8, and Emma Yang is available 40% until August, not 100%. Either error alone moves the report to August 2027.

**Stations (R3, R5, R6).** Alarm time, upload and winter power also fail as designed. All three can be fixed on the chosen hardware.

Whether the classifier can meet R1 and R2 is still unknown. A three-week retest on existing recordings would give the first real answer.

I ask the committee to:

> 1. Release the order for four modules by 27 March. After 17 April, R7 cannot be met.
>
> 2. Release the label audit and the retest, starting 6 April.
>
> 3. Hold all other work until it has seen Rev 3 with the retest result, and decide by 1 May.

#### 3. Ratings

| **Area**              | **Requirement** | **Rating** | **Reason in one sentence**                                                                                                                                                                         |
|-----------------------|-----------------|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Processing on site    | R3, R4          | **Amber**  | In a hot enclosure only 61% of trains would get an alarm within 90 seconds (R3 needs 99%), but starting the processing while the train is still passing brings every case within about 16 seconds. |
| Data and evaluation   | R1, R2          | **Amber**  | The planned test cannot demonstrate R1 and its false alarm target is 40 times too loose; a valid test can be built from existing data, but whether the classifier would pass it is not known.      |
| Communications        | R5              | **Amber**  | Raw audio is about 250 GB a month per station, not 18 GB, against LTE limits of 100 and 50 GB; sending one short clip per bearing fits.                                                            |
| Power and site        | R6              | **Amber**  | At Gouverneur the battery would last 3.5 days instead of 4 and the panels would fall short in November and December; putting the module to sleep between trains gives 4.2 days.                    |
| Schedule and staffing | R7              | **Amber**  | The report would slip to 27 August 2027; ordering modules now and installing before the classifier is finished recovers 26 February 2027, with no spare time.                                      |

Amber: not feasible as proposed, but a workable change has been identified. Data and evaluation is the least certain of the five, because its change has still to be shown to work.

#### 4. Findings

[TABLE]

[TABLE]

[TABLE]

[TABLE]

**Figure 1. Time to the alarm by train length, as proposed and with the change**

(picture: Line chart. As proposed, alarm time passes 90 seconds at 457 axles at 55 degrees and at 630 axles at 25 degrees. With processing during the passage, all logged trains finish within 10 seconds.)

[TABLE]

[TABLE]

| **Finding no. and title**  | **7. The pilot will not measure missed defects or alarm delivery (R1, R3)**                                                                                                                                                                                                                     |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What the proposal says** | Every pilot alarm is confirmed or refuted at teardown. Alarms are logged but not sent (Section 4).                                                                                                                                                                                              |
| **What the review found**  | Only bearings that alarm are opened, so a missed defect is never seen. At past rates the three stations would also meet only 6 to 11 confirmed defects in 12 weeks, far below the 59 needed. With no message sent, the 90 seconds is never tested as far as the dispatcher.                     |
| **Effect on the project**  | The pilot can test R2, but it cannot demonstrate R1 or R3.                                                                                                                                                                                                                                      |
| **Change needed**          | Keep the present analyst screening running at the three stations, and open bearings that it flags or that SNRR removes for any other reason. Send time-stamped test messages to a separate address at the dispatcher's office. **Practical:** little extra work, but it needs SNRR's agreement. |

| **Finding no. and title**  | **8. Main claims checked and found sound**                                                                                                                                                                                                                                                                                                               |
|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What the proposal says** | Train size and traffic, conversion to INT8 (the low-precision arithmetic the module runs fastest), memory, running power, use of older recordings, and utility power (Sections 3, 5, 6 and 8).                                                                                                                                                           |
| **What the review found**  | A typical train has about 412 axles (log average 405), with about 420 trains a month per station (log 426). INT8 outputs agree with full-precision outputs on 99.8% of 10,000 windows. Memory is ample (3.1 of 8 GB), and the running power of 23 W is right. WD-300 recordings do cover the 0.5 to 20 kHz band. Adams and Evans Mills have ample power. |
| **Effect on the project**  | These parts of the plan can stand.                                                                                                                                                                                                                                                                                                                       |
| **Change needed**          | None.                                                                                                                                                                                                                                                                                                                                                    |

#### 5. Changes or conditions

| **No.** | **Change or condition**                                                                                                                                                                                             | **Owner**          | **Needed by** | **Closes finding** |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|---------------|--------------------|
| 1       | Order four industrial-temperature E40 modules.                                                                                                                                                                      | T. Diaz            | 27 March      | 3                  |
| 2       | Retest the prototype with bearings kept apart. Set the threshold for no more than 1 alarm in the 40,000 normal recordings. Report detection by bearing and by class.                                                | E. Yang            | 24 April      | 1, 2               |
| 3       | Agree in writing with SNRR: the five-group method with WD-300 and WD-400 bearings together, detection counted on any pass, wheel-shop capacity during the pilot, and a fallback date for R7.                        | M. Chavez          | 24 April      | 1, 2, 3, 7         |
| 4       | Rewrite Section 4 with the new test, the 99.9975% target and at least 121,000 normal recordings.                                                                                                                    | T. Diaz            | 27 April      | 1, 2               |
| 5       | Re-plan the schedule on the confirmed staffing, with trackside work separate from the classifier and teardowns during the pilot.                                                                                    | T. Diaz, J. Cooper | 27 April      | 3                  |
| 6       | Replace raw upload with bearing clips, and sample at SN-107.                                                                                                                                                        | T. Diaz            | 27 April      | 6                  |
| 7       | Add analyst screening, teardown of other suspects and test messages to the pilot plan.                                                                                                                              | K. Li              | 27 April      | 7                  |
| 8       | Ask all three railroads to open every bearing flagged from now on.                                                                                                                                                  | K. Li              | From 6 April  | 1                  |
| 9       | Process bearings while the train passes. Show 90 seconds for an 800-axle train at 50 mph, with recording running, at 55 °C or the new box's highest temperature if higher. Test a cold start at winter temperature. | A. Hunter          | 14 August     | 4                  |
| 10      | Add sleep between trains. Measure the whole kit at 3.7 W average or less.                                                                                                                                           | A. Hunter          | 18 September  | 5                  |

#### 6. Assumptions and remaining uncertainty

**Assumed**

> • The Q4 2025 train log stands for the whole year. It has no summer traffic, and its longest train has 768 axles.
>
> • The battery at SN-107 has its rated capacity. The margin over 4 days is under 5%, so age or cold could remove it.
>
> • The 40,000 normal recordings are available for the retest, and Emma Yang can use her full 40% on the project from 6 April.

**Still unknown**

> • How well the classifier performs on bearings it has not heard. If the retest finds fewer than about 90% of the confirmed bearings, I would advise the committee not to commit the team to R7. The 90% is my judgment.
>
> • What today's screening misses. The inventory holds only bearings that were flagged, so any result from it is likely to be somewhat favorable.
>
> • Whether repeated passes give independent chances of detection. Finding 2 depends on this, and the existing recordings can show it.
>
> • How the module behaves above 55 °C or below 25 °C. The enclosure at SN-107 has already reached 55 °C, and the log shows 3 °F in December.
>
> • Performance by train speed. The inventory does not record speed, so R4's range of 5 to 50 mph cannot be checked from it.
>
> • The effect of holidays, which neither the project's schedule nor my revision allows for.

#### 7. Reviewer

| **Name** | Kelly Tran, Senior Research Scientist |
|----------|---------------------------------------|
| **Date** | 20 March 2026                         |
