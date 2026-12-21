# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VMR-Net\_System\_Report\_2026-03.docx

[Open the file](inputs/VMR-Net_System_Report_2026-03.docx) · Word document, 140 KB

**March 2026**

To: Bernice Meyer, Bobby Hart  
Cc: Adaeze Fields, Pedro Soto  
From: Jonathan Khoury, network systems  
Date: April 6, 2026

#### 1. Month at a glance

The system met all its targets in March. Traffic was up on February, mostly because March had 22 working days against 20. The one thing to watch is Signal Hill, where 4.0% of busy hour calls had to wait for a channel. The limit is 5%, and Cabrillo is adding radios there in April.

| **Measure**                               | **Target**      | **February** | **March** |
|-------------------------------------------|-----------------|--------------|-----------|
| Calls                                     |                 | 400,912      | 440,837   |
| Airtime, hours                            |                 | 1,024.6      | 1,127.2   |
| Site channel-hours                        |                 | 1,519.3      | 1,659.8   |
| Worst busy hour queueing (Signal Hill)    | 5% or less      | 2.9%         | 4.0%      |
| Site availability, five-site average      | 99.9% each site | 99.982%      | 99.994%   |
| Sites below 99.9%                         | 0               | 0            | 0         |
| Wide-area availability, five-site average | 99.8% each site | 99.954%      | 99.975%   |
| Sites below 99.8%                         | 0               | 0            | 0         |

#### 2. System activity

Users made 440,837 calls totaling 1,127.2 hours of airtime, an average of 9.2 seconds a call. Many calls go out over more than one site, so the site figures below add up to more than the system figures.

| **Site**      | **Call requests** | **Channel-hours** | **Share of channel-hours** | **Peak slots in use** |
|---------------|-------------------|-------------------|----------------------------|-----------------------|
| Mt. Lukens    | 228,942           | 586.0             | 35.3%                      | 7 of 7                |
| Verdugo Peak  | 121,352           | 310.7             | 18.7%                      | 5 of 5                |
| Oat Mountain  | 73,818            | 188.4             | 11.4%                      | 5 of 5                |
| Signal Hill   | 156,511           | 399.0             | 24.0%                      | 5 of 5                |
| Santiago Peak | 68,554            | 175.6             | 10.6%                      | 5 of 5                |
| **Total**     | **649,177**       | **1,659.8**       | **100.0%**                 |                       |

(picture)

*Figure 1. Calls per day.*

#### 3. Busy hour and grade of service

All sites were inside the 5% queueing limit. Signal Hill rose from 2.9% to 4.0% on 1.76 Erlangs, with all three port customers busier than in February. Waits were short when they happened.

| **Site**      | **Voice slots** | **Busy hour** | **Erlangs** | **Slot use** | **Queued** | **Avg wait, queued calls** | **Longest wait, month** | **Timed out, month** |
|---------------|-----------------|---------------|-------------|--------------|------------|----------------------------|-------------------------|----------------------|
| Mt. Lukens    | 7               | 10:00         | 2.12        | 30%          | 0.6%       | 1.6 s                      | 6.3 s                   | 0                    |
| Verdugo Peak  | 5               | 14:00         | 1.09        | 22%          | 0.7%       | 2.2 s                      | 7.0 s                   | 0                    |
| Oat Mountain  | 5               | 14:00         | 0.94        | 19%          | 0.4%       | 1.8 s                      | 6.7 s                   | 0                    |
| Signal Hill   | 5               | 10:00         | 1.76        | 35%          | 4.0%       | 2.2 s                      | 14.8 s                  | 0                    |
| Santiago Peak | 5               | 10:00         | 0.87        | 17%          | 0.3%       | 1.6 s                      | 5.5 s                   | 0                    |

(picture)

*Figure 2. Average traffic by hour, weekdays.*

#### 4. Availability

Every site met both targets. Planned work is left out of the percentages.

| **Site**      | **Planned, min** | **Site down, min** | **Site trunking, min** | **Site availability** | **Wide-area availability** |
|---------------|------------------|--------------------|------------------------|-----------------------|----------------------------|
| Mt. Lukens    | 0.0              | 12.6               | 0.0                    | 99.972%               | 99.972%                    |
| Verdugo Peak  | 44.5             | 0.0                | 0.0                    | 100.000%              | 100.000%                   |
| Oat Mountain  | 0.0              | 0.0                | 0.0                    | 100.000%              | 100.000%                   |
| Signal Hill   | 0.0              | 0.0                | 0.0                    | 100.000%              | 100.000%                   |
| Santiago Peak | 0.0              | 0.0                | 42.7                   | 100.000%              | 99.904%                    |

| **Date**      | **Site**      | **Length** | **What happened**                                                                                                                            |
|---------------|---------------|------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Mar 12, 15:20 | Mt. Lukens    | 12.6 min   | Controller failed over to standby and the site was off air. Vendor traced it to firmware 4.2.1. Lukens was moved to 4.2.3 while it was down. |
| Mar 17, 04:20 | Santiago Peak | 25.9 min   | Signal Hill to Santiago hop faded before dawn. Site trunking.                                                                                |
| Mar 22, 01:10 | Verdugo Peak  | 44.5 min   | Planned duplexer change, notice sent March 11. Not counted.                                                                                  |
| Mar 29, 05:02 | Santiago Peak | 16.8 min   | Same hop, same cause.                                                                                                                        |

#### 5. Backhaul

All hops are within 3 dB of their commissioned level. The unavailable time on H5 is the two early morning fades in section 4.

| **Hop**                        | **Commissioned RSL, dBm** | **March median RSL, dBm** | **Difference, dB** | **ES** | **SES** | **UAS** | **Availability** |
|--------------------------------|---------------------------|---------------------------|--------------------|--------|---------|---------|------------------|
| H1 Office - Verdugo Peak       | -36.6                     | -37.1                     | -0.5               | 18     | 2       | 0       | 100.000%         |
| H2 Verdugo Peak - Mt. Lukens   | -40.5                     | -40.9                     | -0.4               | 15     | 1       | 0       | 100.000%         |
| H3 Verdugo Peak - Oat Mountain | -35.2                     | -35.5                     | -0.3               | 52     | 7       | 0       | 100.000%         |
| H4 Verdugo Peak - Signal Hill  | -37.8                     | -38.2                     | -0.4               | 124    | 12      | 0       | 100.000%         |
| H5 Signal Hill - Santiago Peak | -35.7                     | -36.2                     | -0.5               | 882    | 163     | 2,509   | 99.906%          |

#### 6. Customer use

Westlake Security ran at 70 minutes a radio, over the 60 minute fair use figure, as it did in February. Nobody else was over.

| **Customer**                    | **Radios** | **Calls**   | **Airtime, h** | **Share**  | **Min per radio** | **February airtime, h** |
|---------------------------------|------------|-------------|----------------|------------|-------------------|-------------------------|
| Los Feliz Tow & Recovery        | 96         | 26,936      | 69.0           | 6.1%       | 43.1              | 62.5                    |
| Crescenta Mutual Water Co.      | 38         | 5,953       | 15.3           | 1.4%       | 24.1              | 13.9                    |
| San Gabriel Valley Ready Mix    | 174        | 44,963      | 114.9          | 10.2%      | 39.6              | 105.2                   |
| Westlake Security Patrol        | 122        | 55,850      | 143.2          | 12.7%      | 70.4              | 128.8                   |
| Chatsworth School Bus Lines     | 212        | 33,217      | 84.8           | 7.5%       | 24.0              | 78.4                    |
| Pacific Rim Waste Haulers       | 188        | 42,504      | 109.0          | 9.7%       | 34.8              | 101.4                   |
| Arroyo Medical Transport        | 134        | 40,095      | 102.3          | 9.1%       | 45.8              | 91.9                    |
| Cabrillo Harbor Drayage         | 148        | 47,626      | 121.5          | 10.8%      | 49.3              | 110.5                   |
| Terminal Island Crane & Rigging | 84         | 29,299      | 74.7           | 6.6%       | 53.3              | 67.1                    |
| Long Beach Yard Services        | 116        | 40,538      | 103.4          | 9.2%       | 53.5              | 93.4                    |
| Anaheim Hills Landscape         | 142        | 24,705      | 63.3           | 5.6%       | 26.8              | 57.2                    |
| Canyon Crest Golf & Grounds     | 52         | 10,473      | 26.8           | 2.4%       | 30.9              | 24.5                    |
| Glassell Park Courier           | 88         | 22,485      | 57.5           | 5.1%       | 39.2              | 52.1                    |
| Topanga Event Productions       | 64         | 13,838      | 35.5           | 3.1%       | 33.3              | 32.0                    |
| VMR shop / test                 | 16         | 2,355       | 6.1            | 0.5%       | 22.9              | 5.7                     |
| **Total**                       | **1,674**  | **440,837** | **1,127.2**    | **100.0%** | **40.4**          | **1,024.6**             |

#### 7. Six-month trend

| **Month** | **Working days** | **Calls** | **Airtime, h** | **Signal Hill busy hour Erlangs** | **Signal Hill queued** | **Lowest site availability** | **Lowest wide-area availability** |
|-----------|------------------|-----------|----------------|-----------------------------------|------------------------|------------------------------|-----------------------------------|
| Oct 2025  | 23               | 434,180   | 1,108.9        | 1.48                              | 1.8%                   | 99.991%                      | 99.962%                           |
| Nov 2025  | 18               | 366,725   | 938.4          | 1.46                              | 1.7%                   | 99.958%                      | 99.958%                           |
| Dec 2025  | 22               | 398,046   | 1,018.2        | 1.44                              | 1.6%                   | 100.000%                     | 99.937%                           |
| Jan 2026  | 21               | 405,377   | 1,036.5        | 1.57                              | 2.3%                   | 99.979%                      | 99.979%                           |
| Feb 2026  | 20               | 400,912   | 1,024.6        | 1.66                              | 2.9%                   | 99.935%                      | 99.912%                           |
| Mar 2026  | 22               | 440,837   | 1,127.2        | 1.76                              | 4.0%                   | 99.972%                      | 99.904%                           |

#### 8. Items for attention

1.  Signal Hill queueing is at 4.0% against 5%. Cabrillo adds 64 radios from April 6, nearly all on Signal Hill. If April goes over, the licensed fourth repeater is the fix. Adaeze, for the April review.

2.  Santiago Peak hop (H5) fades before dawn when the marine layer is in. Usual for spring. If it takes Santiago below the 99.8% wide-area target we should look at space diversity on that path. Network systems, watching.

3.  Controller firmware 4.2.3 to go on the other four sites, with customer notice. Pedro, starting with Santiago in April.

4.  Westlake Security over fair use for a second month. Bobby, to raise at renewal.

#### 9. How the figures are worked

- Working days are Monday to Friday. Company holidays are taken out. There are none between New Year's Day and Memorial Day.

- Busy hour is the clock hour with the highest average airtime at that site over the working days of the month. Erlangs is that average airtime in seconds divided by 3,600. Slot use is Erlangs divided by voice slots.

- Queued is queued requests divided by all call requests, summed over the busy hour on every working day. The limit is 5% at every site. Average wait is over queued calls only, in the same hours. Longest wait and timed out calls are for the whole month, all hours.

- What-if figures for adding slots use Erlang C at the measured busy hour traffic.

- Site down means no control channel (NMS alarm SITE DOWN). Site trunking means the site is working but cut off from the core, so calls stay local (NMS alarm SITE TRUNKING). A single repeater out of service is not site down.

- Site availability counts site down time. Wide-area availability counts site down and site trunking time. Both are percentages of the minutes in the month. Planned work with at least five working days of notice is taken out of the down time and out of the minutes. March had 44,580 minutes because of the clock change on the 8th.

- Hop availability is 100% less unavailable seconds (UAS) over the seconds in the month. Median RSL is the median of the daily medians. A hop more than 3 dB below its commissioned level is reported as a fault.

- Customer airtime counts each call once. Minutes per radio uses contracted radios at month end. Fair use is 60 minutes a radio a month. VMR shop and test traffic is in the totals.

## VMR-Net\_data\_book\_r14.xlsx

[Open the file](inputs/VMR-Net_data_book_r14.xlsx) · Excel workbook, 14 KB

**Sheet: Sites**

| VMR-Net system data book, rev 14, April 30, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| DMR Tier III trunked, UHF, two timeslots per repeater. One slot per site is the control channel, the rest carry voice. Core and NOC at the office. |   |   |   |   |   |   |   |   |   |   |
| Site ID | Site | Lat | Long | Ground elev ft | FCC call sign | Licensed pairs | Repeaters built | Voice slots | Backup power | Notes |
| LUK | Mt. Lukens | 34.269 | -118.239 | 5066 | WRTK418 | 4 | 4 | 7 | Generator + 8 h battery |   |
| VER | Verdugo Peak | 34.2145 | -118.287 | 3126 | WRTK419 | 4 | 3 | 5 | Generator + 8 h battery | Microwave hub. RPT 4 pair licensed, not built. |
| OAT | Oat Mountain | 34.3257 | -118.601 | 3747 | WRTK423 | 3 | 3 | 5 | Generator + 4 h battery |   |
| SIG | Signal Hill | 33.7995 | -118.165 | 365 | WRTK431 | 4 | 3 | 5 | 8 h battery | RPT 4 pair licensed and coordinated, not built. Rack and combiner port available. |
| STG | Santiago Peak | 33.7105 | -117.534 | 5689 | WRTM207 | 3 | 3 | 5 | Generator + 8 h battery |   |

**Sheet: Channels**

| Site ID | Repeater | Tx MHz | Rx MHz | Color code | Slot 1 | Slot 2 | Status |
|---|---|---|---|---|---|---|---|
| LUK | RPT1 | 461.038 | 466.038 | 1 | Control | Voice | In service |
| LUK | RPT2 | 461.212 | 466.212 | 1 | Voice | Voice | In service |
| LUK | RPT3 | 462.087 | 467.087 | 1 | Voice | Voice | In service |
| LUK | RPT4 | 463.462 | 468.462 | 1 | Voice | Voice | In service |
| VER | RPT1 | 461.363 | 466.363 | 2 | Control | Voice | In service |
| VER | RPT2 | 462.163 | 467.163 | 2 | Voice | Voice | In service |
| VER | RPT3 | 463.538 | 468.538 | 2 | Voice | Voice | In service |
| VER | RPT4 | 464.087 | 469.087 | 2 | - | - | Licensed, not built |
| OAT | RPT1 | 461.512 | 466.512 | 3 | Control | Voice | In service |
| OAT | RPT2 | 462.337 | 467.337 | 3 | Voice | Voice | In service |
| OAT | RPT3 | 463.712 | 468.712 | 3 | Voice | Voice | In service |
| SIG | RPT1 | 461.137 | 466.137 | 4 | Control | Voice | In service |
| SIG | RPT2 | 462.262 | 467.262 | 4 | Voice | Voice | In service |
| SIG | RPT3 | 463.312 | 468.312 | 4 | Voice | Voice | In service |
| SIG | RPT4 | 464.337 | 469.337 | 4 | - | - | Licensed, not built |
| STG | RPT1 | 461.438 | 466.438 | 5 | Control | Voice | In service |
| STG | RPT2 | 462.413 | 467.413 | 5 | Voice | Voice | In service |
| STG | RPT3 | 463.887 | 468.887 | 5 | Voice | Voice | In service |

**Sheet: Backhaul**

| Hop | From | To | Path mi | Freq GHz | Commissioned RSL dBm | Rx threshold dBm (1E-6) | Fade margin dB | Commissioned | Notes |
|---|---|---|---|---|---|---|---|---|---|
| H1 | Office | Verdugo Peak | 6.8 | 10.955 | -36.6 | -71.5 | 34.9 | 2021 |   |
| H2 | Verdugo Peak | Mt. Lukens | 4.7 | 11.245 | -40.5 | -71.5 | 31 | 2021 |   |
| H3 | Verdugo Peak | Oat Mountain | 19.5 | 6.735 | -35.2 | -73 | 37.8 | 2019 |   |
| H4 | Verdugo Peak | Signal Hill | 29.5 | 6.775 | -37.8 | -73 | 35.2 | 2019 | Carries SIG and STG |
| H5 | Signal Hill | Santiago Peak | 36.8 | 6.815 | -35.7 | -73 | 37.3 | 2020 | STG reached through SIG. Long path over the basin, no diversity. |

**Sheet: Customers**

| Account | Customer | Contracted radios, Apr 30, 2026 | Notes |
|---|---|---|---|
| C-1004 | Los Feliz Tow &amp; Recovery | 96 | 24-hour. |
| C-1009 | Crescenta Mutual Water Co. | 38 |   |
| C-1012 | San Gabriel Valley Ready Mix | 174 |   |
| C-1017 | Westlake Security Patrol | 122 | 24-hour. |
| C-1021 | Chatsworth School Bus Lines | 212 | Spring break Mar 30 to Apr 3, buses not running. |
| C-1023 | Pacific Rim Waste Haulers | 188 |   |
| C-1026 | Arroyo Medical Transport | 134 |   |
| C-1030 | Cabrillo Harbor Drayage | 212 | 148 radios through Apr 5, 2026. 64 added Apr 6, 2026 (inland division). |
| C-1031 | Terminal Island Crane &amp; Rigging | 84 |   |
| C-1034 | Long Beach Yard Services | 116 |   |
| C-1037 | Anaheim Hills Landscape | 142 |   |
| C-1038 | Canyon Crest Golf &amp; Grounds | 52 |   |
| C-1040 | Glassell Park Courier | 88 |   |
| C-1042 | Topanga Event Productions | 64 | Event work, mostly weekends. |
| VMR | VMR shop / test | 16 | Our own use. Counted in system totals, not billed. |

**Sheet: Talkgroups**

| TGID | Alias | Account | Customer | Status |
|---|---|---|---|---|
| 1101 | LFT DISP | C-1004 | Los Feliz Tow &amp; Recovery | Active |
| 1102 | LFT HVY | C-1004 | Los Feliz Tow &amp; Recovery | Active |
| 1103 | LFT IMPOUND | C-1004 | Los Feliz Tow &amp; Recovery | Active |
| 1106 | (retired) | C-1004 | Los Feliz Tow &amp; Recovery | Retired 2024 |
| 1201 | CMW OPS | C-1009 | Crescenta Mutual Water Co. | Active |
| 1202 | CMW PUMP | C-1009 | Crescenta Mutual Water Co. | Active |
| 1301 | SGV DISP 1 | C-1012 | San Gabriel Valley Ready Mix | Active |
| 1302 | SGV DISP 2 | C-1012 | San Gabriel Valley Ready Mix | Active |
| 1303 | SGV PLANT | C-1012 | San Gabriel Valley Ready Mix | Active |
| 1304 | SGV QC | C-1012 | San Gabriel Valley Ready Mix | Active |
| 1401 | WSP DISP | C-1017 | Westlake Security Patrol | Active |
| 1402 | WSP DTLA | C-1017 | Westlake Security Patrol | Active |
| 1403 | WSP SUPV | C-1017 | Westlake Security Patrol | Active |
| 1404 | WSP EVENT | C-1017 | Westlake Security Patrol | Active |
| 1501 | CSB NORTH | C-1021 | Chatsworth School Bus Lines | Active |
| 1502 | CSB SOUTH | C-1021 | Chatsworth School Bus Lines | Active |
| 1503 | CSB SHOP | C-1021 | Chatsworth School Bus Lines | Active |
| 1504 | CSB EMERG | C-1021 | Chatsworth School Bus Lines | Active |
| 1601 | PRW EAST | C-1023 | Pacific Rim Waste Haulers | Active |
| 1602 | PRW WEST | C-1023 | Pacific Rim Waste Haulers | Active |
| 1603 | PRW ROLLOFF | C-1023 | Pacific Rim Waste Haulers | Active |
| 1604 | PRW MRF | C-1023 | Pacific Rim Waste Haulers | Active |
| 1701 | AMT DISP A | C-1026 | Arroyo Medical Transport | Active |
| 1702 | AMT DISP B | C-1026 | Arroyo Medical Transport | Active |
| 1703 | AMT WHEELCH | C-1026 | Arroyo Medical Transport | Active |
| 1801 | GPC DISP | C-1040 | Glassell Park Courier | Active |
| 1802 | GPC RUSH | C-1040 | Glassell Park Courier | Active |
| 1901 | TEP OPS | C-1042 | Topanga Event Productions | Active |
| 1902 | TEP STAGE | C-1042 | Topanga Event Productions | Active |
| 1903 | TEP PARKING | C-1042 | Topanga Event Productions | Active |
| 3101 | CHD PIER A | C-1030 | Cabrillo Harbor Drayage | Active |
| 3102 | CHD PIER B | C-1030 | Cabrillo Harbor Drayage | Active |
| 3103 | CHD YARD | C-1030 | Cabrillo Harbor Drayage | Active |
| 3104 | CHD ICTF | C-1030 | Cabrillo Harbor Drayage | Active |
| 3105 | CHD SUPV | C-1030 | Cabrillo Harbor Drayage | Active |
| 3106 | CHD OLD YARD | C-1030 | Cabrillo Harbor Drayage | Retired 2025 |
| 3107 | CHD INLAND 1 | C-1030 | Cabrillo Harbor Drayage | Opened Apr 6, 2026 |
| 3108 | CHD INLAND 2 | C-1030 | Cabrillo Harbor Drayage | Opened Apr 6, 2026 |
| 3201 | TIC LIFT 1 | C-1031 | Terminal Island Crane &amp; Rigging | Active |
| 3202 | TIC LIFT 2 | C-1031 | Terminal Island Crane &amp; Rigging | Active |
| 3203 | TIC YARD | C-1031 | Terminal Island Crane &amp; Rigging | Active |
| 3301 | LBY HOSTLER | C-1034 | Long Beach Yard Services | Active |
| 3302 | LBY GATE | C-1034 | Long Beach Yard Services | Active |
| 3303 | LBY SHOP | C-1034 | Long Beach Yard Services | Active |
| 4101 | AHL CREWS N | C-1037 | Anaheim Hills Landscape | Active |
| 4102 | AHL CREWS S | C-1037 | Anaheim Hills Landscape | Active |
| 4103 | AHL IRRIG | C-1037 | Anaheim Hills Landscape | Active |
| 4201 | CCG GROUNDS | C-1038 | Canyon Crest Golf &amp; Grounds | Active |
| 4202 | CCG STARTER | C-1038 | Canyon Crest Golf &amp; Grounds | Active |
| 9001 | VMR SHOP | VMR | VMR shop / test | Active |
| 9002 | VMR FIELD | VMR | VMR shop / test | Active |
| 9099 | VMR TEST | VMR | VMR shop / test | Active |

**Sheet: NMS export fields**

| Export | Field | Meaning |
|---|---|---|
| site\_traffic\_hourly | DATE, HOUR | Local time. HOUR 10 is 10:00 to 10:59. |
| site\_traffic\_hourly | CALL\_REQ | Voice call requests at the site, including queued and timed out |
| site\_traffic\_hourly | GRANTED | Requests given a voice slot |
| site\_traffic\_hourly | QUEUED | Requests that had to wait because all voice slots were busy |
| site\_traffic\_hourly | TIMEOUT | Queued requests dropped after 15 s without a slot. Also counted in QUEUED. |
| site\_traffic\_hourly | QUEUE\_SEC | Total waiting time of all queued requests, seconds |
| site\_traffic\_hourly | MAX\_WAIT\_S | Longest single wait in the hour, seconds |
| site\_traffic\_hourly | AIRTIME\_S | Voice slot seconds used, booked to the hour the call was requested |
| site\_traffic\_hourly | PEAK\_CH | Most voice slots busy at once |
| talkgroup\_daily | CALLS, AIRTIME\_S | Each call counted once, however many sites carried it. No row means no calls that day. |
| mw\_performance | RSL | Received signal level. Max, median and min for the day. |
| mw\_performance | ES, SES, UAS | Errored, severely errored and unavailable seconds (G.826). ES and SES exclude unavailable time. |
| nms\_alarms | CLEARED | Blank means still active when the export was run (May 1, 2026, 07:00) |

## field\_service\_log\_2026-04.xlsx

[Open the file](inputs/field_service_log_2026-04.xlsx) · Excel workbook, 8 KB

**Sheet: April 2026**

| Log no. | Date | Site / customer | Type | Notice sent | Start | End | By | Service affected | Notes |
|---|---|---|---|---|---|---|---|---|---|
| SL-3318 | 2026-04-01 | SIG | PM |   | 09:40 | 11:15 | Pedro Soto | N | Quarterly PM. Tx power, VSWR and filters OK all 3 rptrs. Shelter door latch sticking, greased. |
| SL-3319 | 2026-04-02 | C-1030 Cabrillo | Install |   | 08:00 | 16:30 | Alan Smith | N | Programmed 64 new handhelds/mobiles for Cabrillo inland division. TG 3107, 3108 built, not live till Mon. |
| SL-3320 | 2026-04-06 | C-1030 Cabrillo | Install |   | 06:30 | 10:00 | Alan Smith | N | 64 radios live, TG 3107 CHD INLAND 1 and 3108 CHD INLAND 2 opened 06:45. All affiliating on SIG, some on STG. Acct now 212 radios. |
| SL-3321 | 2026-04-07 | LUK | PM |   | 10:20 | 12:40 | Pedro Soto | N | Quarterly PM. All 4 rptrs OK. Cleared brush at gate. |
| SL-3322 | 2026-04-09 | OAT | Fault |   | 13:05 | 22:15 | Alan Smith | Y | SCE feed lost 13:05 in the wind, whole ridge out. Generator cranked but did not start (start battery dead). Site ran on batteries until 17:42 then dropped. On site 19:20 with portable genset (road blocked by a downed limb, cut through), site back on air 19:53. SCE back 22:10. |
| SL-3323 | 2026-04-10 | OAT | Fault |   |   |   | Mary Coleman | N | NMS shows RSL low on VER-OAT hop since yesterday afternoon, about 7 dB down, traffic OK. Probably dish moved in the wind. Passed to Pedro, needs tower climber, no date yet. |
| SL-3324 | 2026-04-11 | STG | Fault |   | 04:52 | 05:12 | Mary Coleman | Y | SIG-STG hop faded out before dawn, STG in site trunking. Came back by itself. Heavy marine layer. |
| SL-3325 | 2026-04-12 | STG | Fault |   | 05:31 | 05:59 | Mary Coleman | Y | Same again as yesterday. |
| SL-3326 | 2026-04-14 | SIG | Fault |   | 08:51 |   | Pedro Soto | Y | RPT 3 dropped out, PA failed. Both its slots out, site down to 3 voice slots. LB Yard and Cabrillo both called about waiting for a channel. Spare PA is at the shop, going tomorrow. |
| SL-3327 | 2026-04-15 | SIG | Fault |   | 12:45 | 14:25 | Pedro Soto | Y | Swapped RPT 3 PA with shop spare, back in service 14:22, 45 W out, VSWR 1.2. Failed PA to go back to vendor on RMA, no shop spare until it returns. |
| SL-3328 | 2026-04-16 | C-1026 Arroyo Med | Repair |   | 13:00 | 14:10 | Alan Smith | N | 2 mobiles, broken mic and bad antenna lead. Replaced both. |
| SL-3329 | 2026-04-17 | OAT | Repair |   | 09:30 | 12:20 | Alan Smith | N | New generator start battery fitted, charger float set 27.2 V. 45 min load test passed. Closes the generator part of SL-3322. Dish looks a few degrees off from the ground. |
| SL-3330 | 2026-04-19 | STG | Planned | 2026-04-08 | 01:00 | 03:00 | Pedro Soto | Y | Controller firmware 4.2.1 to 4.2.3 plus repeater firmware. Off air 01:14 to 01:52. Window 01:00-03:00, customers emailed Apr 8. |
| SL-3331 | 2026-04-21 | STG | Fault |   | 03:40 | 04:15 | Mary Coleman | Y | SIG-STG hop faded, site trunking 35 min. Marine layer again. |
| SL-3332 | 2026-04-22 | VER | PM |   | 10:00 | 12:00 | Pedro Soto | N | Quarterly PM. OK. RPT 2 fan noisy, replaced. |
| SL-3333 | 2026-04-23 | C-1017 Westlake | Install |   | 14:00 | 15:00 | Alan Smith | N | Swapped 3 worn handhelds like for like. No change in count. |
| SL-3334 | 2026-04-26 | SIG | Fault |   | 06:12 | 06:30 | Mary Coleman | Y | VER-SIG modem card locked up, SIG and STG both in site trunking. Reset the card from NMS. Vendor case 88213 open. |
| SL-3335 | 2026-04-27 | VER | Fault |   | 03:17 | 03:24 | Mary Coleman | Y | Controller failed over to standby, site off air 6 min. Same bug LUK had in March (fw 4.2.1). VER goes to 4.2.3 on Sun May 17, notice to go out. OAT and SIG still to be dated. |
| SL-3336 | 2026-04-28 | STG | Fault |   | 05:06 | 05:24 | Mary Coleman | Y | SIG-STG hop fade, site trunking. |
| SL-3337 | 2026-04-29 | STG | PM |   | 10:45 | 13:30 | Pedro Soto | N | Quarterly PM. 3 rptrs OK. Checked dish and feed on the SIG hop, tight, no water. |

## mw\_performance\_2026-04.xlsx

[Open the file](inputs/mw_performance_2026-04.xlsx) · Excel workbook, 14 KB

**Sheet: H1 OFC-VER**

| Hop H1  Office - Verdugo Peak |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Daily performance, 15-min bins rolled up, worse end of hop. April 2026. |   |   |   |   |   |   |
| Date | RSL max dBm | RSL median dBm | RSL min dBm | ES | SES | UAS |
| 2026-04-01 | -36.7 | -37.3 | -38.8 | 2 | 0 | 0 |
| 2026-04-02 | -37.2 | -37.3 | -38.7 | 1 | 0 | 0 |
| 2026-04-03 | -36.8 | -37.1 | -41.5 | 1 | 0 | 0 |
| 2026-04-04 | -36.6 | -37.1 | -38.7 | 1 | 1 | 0 |
| 2026-04-05 | -36.5 | -36.8 | -38.4 | 0 | 0 | 0 |
| 2026-04-06 | -36.5 | -37 | -38.1 | 2 | 0 | 0 |
| 2026-04-07 | -36.5 | -36.7 | -38 | 0 | 0 | 0 |
| 2026-04-08 | -36.9 | -37.4 | -41.2 | 1 | 0 | 0 |
| 2026-04-09 | -36.4 | -37 | -40.6 | 0 | 0 | 0 |
| 2026-04-10 | -36.5 | -36.9 | -38.4 | 0 | 0 | 0 |
| 2026-04-11 | -36.7 | -37 | -38.5 | 1 | 0 | 0 |
| 2026-04-12 | -36.5 | -37.1 | -38.2 | 1 | 0 | 0 |
| 2026-04-13 | -35.9 | -36.8 | -38.8 | 0 | 0 | 0 |
| 2026-04-14 | -36.7 | -37.1 | -41.8 | 0 | 0 | 0 |
| 2026-04-15 | -36.1 | -36.9 | -38 | 0 | 0 | 0 |
| 2026-04-16 | -36.8 | -36.9 | -38.9 | 1 | 0 | 0 |
| 2026-04-17 | -36.7 | -37.2 | -39.8 | 0 | 0 | 0 |
| 2026-04-18 | -36 | -36.9 | -38.3 | 1 | 0 | 0 |
| 2026-04-19 | -36.5 | -37.1 | -38.4 | 1 | 0 | 0 |
| 2026-04-20 | -37.1 | -37.3 | -38.5 | 1 | 0 | 0 |
| 2026-04-21 | -36.5 | -37 | -39 | 0 | 0 | 0 |
| 2026-04-22 | -36.5 | -36.9 | -39 | 0 | 0 | 0 |
| 2026-04-23 | -36.6 | -36.7 | -38.5 | 0 | 0 | 0 |
| 2026-04-24 | -35.8 | -36.7 | -38.2 | 2 | 1 | 0 |
| 2026-04-25 | -36.1 | -36.8 | -38.1 | 0 | 0 | 0 |
| 2026-04-26 | -36.4 | -36.7 | -39.3 | 0 | 0 | 0 |
| 2026-04-27 | -36.7 | -36.7 | -39.2 | 0 | 0 | 0 |
| 2026-04-28 | -36.3 | -36.9 | -38.5 | 1 | 0 | 0 |
| 2026-04-29 | -37.2 | -37.6 | -38.8 | 0 | 0 | 0 |
| 2026-04-30 | -36.1 | -36.7 | -41.9 | 1 | 0 | 0 |

**Sheet: H2 VER-LUK**

| Hop H2  Verdugo Peak - Mt. Lukens |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Daily performance, 15-min bins rolled up, worse end of hop. April 2026. |   |   |   |   |   |   |
| Date | RSL max dBm | RSL median dBm | RSL min dBm | ES | SES | UAS |
| 2026-04-01 | -40.4 | -41.1 | -42.2 | 1 | 0 | 0 |
| 2026-04-02 | -40.4 | -40.6 | -42.8 | 0 | 0 | 0 |
| 2026-04-03 | -40.3 | -40.8 | -42.1 | 1 | 0 | 0 |
| 2026-04-04 | -40.5 | -40.7 | -41.9 | 2 | 0 | 0 |
| 2026-04-05 | -40.2 | -41 | -42.3 | 0 | 0 | 0 |
| 2026-04-06 | -40.6 | -41.2 | -43.4 | 0 | 0 | 0 |
| 2026-04-07 | -40.7 | -41.2 | -42.4 | 0 | 0 | 0 |
| 2026-04-08 | -40.2 | -41 | -42.1 | 0 | 0 | 0 |
| 2026-04-09 | -39.8 | -40.6 | -42.4 | 0 | 0 | 0 |
| 2026-04-10 | -39.6 | -40 | -42 | 0 | 0 | 0 |
| 2026-04-11 | -40.7 | -41.1 | -42.1 | 0 | 0 | 0 |
| 2026-04-12 | -40.3 | -40.9 | -42.5 | 0 | 0 | 0 |
| 2026-04-13 | -40.9 | -41.1 | -42.3 | 0 | 0 | 0 |
| 2026-04-14 | -41 | -41.5 | -44.4 | 0 | 0 | 0 |
| 2026-04-15 | -39.8 | -40.4 | -41.6 | 0 | 0 | 0 |
| 2026-04-16 | -40.8 | -41 | -42.2 | 1 | 0 | 0 |
| 2026-04-17 | -40.7 | -40.9 | -42.5 | 0 | 0 | 0 |
| 2026-04-18 | -40.7 | -40.9 | -41.9 | 2 | 0 | 0 |
| 2026-04-19 | -40.4 | -40.7 | -42.7 | 0 | 0 | 0 |
| 2026-04-20 | -40.4 | -41.1 | -42.9 | 1 | 0 | 0 |
| 2026-04-21 | -41 | -41 | -42.5 | 0 | 0 | 0 |
| 2026-04-22 | -40.3 | -41 | -42.4 | 0 | 0 | 0 |
| 2026-04-23 | -40.8 | -41.2 | -42.4 | 1 | 0 | 0 |
| 2026-04-24 | -40.4 | -41 | -42.6 | 0 | 0 | 0 |
| 2026-04-25 | -40.3 | -40.6 | -41.6 | 1 | 0 | 0 |
| 2026-04-26 | -39.9 | -40.6 | -41.9 | 0 | 0 | 0 |
| 2026-04-27 | -40.1 | -40.8 | -42.1 | 1 | 0 | 0 |
| 2026-04-28 | -40.7 | -41.4 | -42.8 | 0 | 0 | 0 |
| 2026-04-29 | -40.6 | -41 | -44.1 | 1 | 0 | 0 |
| 2026-04-30 | -39.7 | -40.6 | -41.7 | 0 | 0 | 0 |

**Sheet: H3 VER-OAT**

| Hop H3  Verdugo Peak - Oat Mountain |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Daily performance, 15-min bins rolled up, worse end of hop. April 2026. |   |   |   |   |   |   |
| Date | RSL max dBm | RSL median dBm | RSL min dBm | ES | SES | UAS |
| 2026-04-01 | -35 | -35.6 | -37.2 | 3 | 0 | 0 |
| 2026-04-02 | -35.6 | -35.8 | -39.1 | 0 | 0 | 0 |
| 2026-04-03 | -35.4 | -35.6 | -37.8 | 2 | 0 | 0 |
| 2026-04-04 | -34.9 | -35.7 | -37 | 1 | 0 | 0 |
| 2026-04-05 | -35.2 | -35.6 | -38.2 | 0 | 0 | 0 |
| 2026-04-06 | -34.8 | -35.6 | -37.3 | 3 | 0 | 0 |
| 2026-04-07 | -35.6 | -35.7 | -40.6 | 3 | 2 | 0 |
| 2026-04-08 | -35.2 | -35.4 | -36.6 | 1 | 0 | 0 |
| 2026-04-09 | -35.2 | -35.8 | -99.9 | 44 | 20 | 7862 |
| 2026-04-10 | -41.4 | -42.6 | -43.6 | 15 | 3 | 0 |
| 2026-04-11 | -41.6 | -42.7 | -43.9 | 12 | 4 | 0 |
| 2026-04-12 | -42.1 | -42.5 | -46.2 | 8 | 0 | 0 |
| 2026-04-13 | -42.2 | -43 | -49.5 | 13 | 5 | 0 |
| 2026-04-14 | -42.2 | -43.1 | -44.7 | 5 | 2 | 0 |
| 2026-04-15 | -42.2 | -43 | -44.4 | 8 | 1 | 0 |
| 2026-04-16 | -41.9 | -42.7 | -44.3 | 5 | 1 | 0 |
| 2026-04-17 | -42.4 | -42.9 | -45 | 9 | 4 | 0 |
| 2026-04-18 | -42.3 | -42.9 | -43.9 | 10 | 3 | 0 |
| 2026-04-19 | -42.2 | -42.4 | -43.4 | 6 | 1 | 0 |
| 2026-04-20 | -41.7 | -42.4 | -45.1 | 10 | 4 | 0 |
| 2026-04-21 | -42 | -42.8 | -48 | 5 | 1 | 0 |
| 2026-04-22 | -42 | -42.5 | -46.3 | 10 | 2 | 0 |
| 2026-04-23 | -42.2 | -42.5 | -47.2 | 10 | 2 | 0 |
| 2026-04-24 | -42.5 | -43.2 | -46.7 | 5 | 1 | 0 |
| 2026-04-25 | -42.6 | -42.9 | -44.3 | 8 | 0 | 0 |
| 2026-04-26 | -41.5 | -42.5 | -43.8 | 10 | 3 | 0 |
| 2026-04-27 | -41.9 | -42.5 | -50.2 | 10 | 1 | 0 |
| 2026-04-28 | -42.4 | -42.9 | -44 | 9 | 1 | 0 |
| 2026-04-29 | -42.1 | -42.9 | -44.5 | 7 | 1 | 0 |
| 2026-04-30 | -42.8 | -43.3 | -50.5 | 3 | 2 | 0 |

**Sheet: H4 VER-SIG**

| Hop H4  Verdugo Peak - Signal Hill |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Daily performance, 15-min bins rolled up, worse end of hop. April 2026. |   |   |   |   |   |   |
| Date | RSL max dBm | RSL median dBm | RSL min dBm | ES | SES | UAS |
| 2026-04-01 | -37.9 | -37.9 | -39.5 | 5 | 0 | 0 |
| 2026-04-02 | -38.3 | -38.3 | -41.1 | 8 | 2 | 0 |
| 2026-04-03 | -37.7 | -38.1 | -41.2 | 6 | 0 | 0 |
| 2026-04-04 | -38.2 | -38.3 | -41.2 | 4 | 0 | 0 |
| 2026-04-05 | -37.4 | -38.3 | -40.1 | 4 | 1 | 0 |
| 2026-04-06 | -37.1 | -37.8 | -41 | 4 | 0 | 0 |
| 2026-04-07 | -38.3 | -38.5 | -42.6 | 1 | 0 | 0 |
| 2026-04-08 | -38.1 | -38.1 | -44.8 | 2 | 0 | 0 |
| 2026-04-09 | -37.7 | -38.6 | -47.3 | 2 | 0 | 0 |
| 2026-04-10 | -37.9 | -38.4 | -40.3 | 6 | 1 | 0 |
| 2026-04-11 | -38 | -38.2 | -40.9 | 6 | 1 | 0 |
| 2026-04-12 | -38.1 | -38.6 | -46 | 3 | 1 | 0 |
| 2026-04-13 | -37.9 | -38.2 | -43.4 | 3 | 0 | 0 |
| 2026-04-14 | -37 | -37.9 | -40.4 | 3 | 0 | 0 |
| 2026-04-15 | -37.9 | -38 | -39.5 | 4 | 1 | 0 |
| 2026-04-16 | -36.9 | -38.2 | -43 | 4 | 0 | 0 |
| 2026-04-17 | -37.5 | -38.1 | -40.2 | 5 | 0 | 0 |
| 2026-04-18 | -37.6 | -38.2 | -46.4 | 3 | 0 | 0 |
| 2026-04-19 | -38.6 | -38.8 | -42.3 | 3 | 0 | 0 |
| 2026-04-20 | -38 | -38.3 | -42.8 | 5 | 1 | 0 |
| 2026-04-21 | -37.8 | -38.4 | -40.4 | 3 | 0 | 0 |
| 2026-04-22 | -37.8 | -38.2 | -43.1 | 2 | 1 | 0 |
| 2026-04-23 | -38 | -38 | -40.6 | 8 | 1 | 0 |
| 2026-04-24 | -37.8 | -38.3 | -44.1 | 4 | 1 | 0 |
| 2026-04-25 | -37.5 | -38.2 | -42.4 | 6 | 0 | 0 |
| 2026-04-26 | -37.1 | -37.6 | -40.2 | 3 | 0 | 1064 |
| 2026-04-27 | -37.3 | -37.9 | -44.5 | 3 | 0 | 0 |
| 2026-04-28 | -37.2 | -37.9 | -41.5 | 4 | 0 | 0 |
| 2026-04-29 | -37.8 | -38.5 | -41.2 | 7 | 1 | 0 |
| 2026-04-30 | -37.7 | -38.1 | -40.7 | 1 | 0 | 0 |

**Sheet: H5 SIG-STG**

| Hop H5  Signal Hill - Santiago Peak |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Daily performance, 15-min bins rolled up, worse end of hop. April 2026. |   |   |   |   |   |   |
| Date | RSL max dBm | RSL median dBm | RSL min dBm | ES | SES | UAS |
| 2026-04-01 | -35.9 | -36.1 | -37.2 | 14 | 0 | 0 |
| 2026-04-02 | -35.7 | -36 | -44.8 | 18 | 2 | 0 |
| 2026-04-03 | -35.6 | -36.2 | -43.9 | 9 | 2 | 0 |
| 2026-04-04 | -35.4 | -36.2 | -43.3 | 15 | 2 | 0 |
| 2026-04-05 | -35.7 | -36 | -40.3 | 11 | 0 | 0 |
| 2026-04-06 | -35.6 | -36 | -38.1 | 12 | 1 | 0 |
| 2026-04-07 | -35.3 | -35.9 | -39.6 | 8 | 2 | 0 |
| 2026-04-08 | -35.2 | -36.3 | -40.7 | 13 | 1 | 0 |
| 2026-04-09 | -36.1 | -36.5 | -39.2 | 13 | 0 | 0 |
| 2026-04-10 | -34.7 | -35.8 | -39.3 | 14 | 1 | 0 |
| 2026-04-11 | -36 | -36.5 | -79.8 | 254 | 61 | 1138 |
| 2026-04-12 | -35.7 | -36.5 | -77.4 | 191 | 50 | 1639 |
| 2026-04-13 | -35.2 | -35.8 | -39 | 15 | 0 | 0 |
| 2026-04-14 | -35.7 | -35.9 | -38.1 | 17 | 2 | 0 |
| 2026-04-15 | -34.9 | -35.6 | -40.8 | 15 | 2 | 0 |
| 2026-04-16 | -35.3 | -36.3 | -38.1 | 17 | 1 | 0 |
| 2026-04-17 | -35.3 | -35.9 | -50.9 | 19 | 4 | 0 |
| 2026-04-18 | -35.3 | -35.9 | -44.9 | 7 | 1 | 0 |
| 2026-04-19 | -35.6 | -36.3 | -60.2 | 11 | 0 | 0 |
| 2026-04-20 | -35.8 | -36 | -41.2 | 20 | 1 | 0 |
| 2026-04-21 | -35.8 | -36 | -77.2 | 164 | 41 | 2048 |
| 2026-04-22 | -35.4 | -36 | -37.5 | 14 | 1 | 0 |
| 2026-04-23 | -35.9 | -36.1 | -66.3 | 7 | 3 | 0 |
| 2026-04-24 | -34.7 | -35.6 | -44.9 | 13 | 3 | 0 |
| 2026-04-25 | -35.4 | -36.1 | -44.6 | 9 | 3 | 0 |
| 2026-04-26 | -34.9 | -36 | -38.3 | 14 | 0 | 0 |
| 2026-04-27 | -35.8 | -36.1 | -41.5 | 17 | 2 | 0 |
| 2026-04-28 | -35.6 | -36.1 | -81.2 | 281 | 38 | 1036 |
| 2026-04-29 | -35.7 | -36.4 | -42.7 | 11 | 0 | 0 |
| 2026-04-30 | -35.5 | -35.9 | -44.9 | 14 | 4 | 0 |

## nms\_alarms\_2026-04.csv

[Open the file](inputs/nms_alarms_2026-04.csv) · CSV table, 11 KB

| ALARM\_ID | RAISED | CLEARED | SITE\_ID | DEVICE | SEVERITY | ALARM | ACK\_BY |
|---|---|---|---|---|---|---|---|
| 58213 | 2026-04-01 09:00:02 | 2026-04-01 09:20:06 | OAT | GEN | INFO | GENERATOR RUNNING - EXERCISE | auto |
| 58214 | 2026-04-01 09:38:57 | 2026-04-01 11:16:15 | SIG | SHELTER | INFO | DOOR OPEN | mcoleman |
| 58215 | 2026-04-02 10:00:07 | 2026-04-02 10:20:34 | STG | GEN | INFO | GENERATOR RUNNING - EXERCISE | auto |
| 58217 | 2026-04-02 11:42:29 | 2026-04-02 11:44:26 | SIG | PWR | MINOR | AC MAINS FAIL | mcoleman |
| 58218 | 2026-04-02 19:18:10 | 2026-04-02 19:25:55 | OAT | CTRL | INFO | NTP SYNC LOST | mcoleman |
| 58221 | 2026-04-03 07:30:36 | 2026-04-03 07:38:32 | STG | MW-H5 | MINOR | RSL LOW | mcoleman |
| 58222 | 2026-04-03 07:47:28 | 2026-04-03 07:54:50 | STG | MW-H5 | MINOR | RSL LOW | mcoleman |
| 58223 | 2026-04-03 07:55:00 | 2026-04-03 07:57:12 | SIG | MW-H4 | MINOR | RSL LOW | mcoleman |
| 58225 | 2026-04-03 19:11:08 | 2026-04-03 19:11:35 | LUK | RPT4 | MINOR | VSWR HIGH | mcoleman |
| 58226 | 2026-04-04 00:42:25 | 2026-04-04 00:42:59 | LUK | RPT4 | MINOR | VSWR HIGH | mcoleman |
| 58228 | 2026-04-04 02:53:32 | 2026-04-04 03:09:03 | LUK | CTRL | INFO | NTP SYNC LOST | mcoleman |
| 58230 | 2026-04-04 04:16:29 | 2026-04-04 04:16:53 | STG | RPT1 | MINOR | RX INTERFERENCE - SLOT INHIBIT | mcoleman |
| 58231 | 2026-04-06 21:40:19 | 2026-04-06 21:41:54 | STG | NMS | INFO | SNMP POLL TIMEOUT | mcoleman |
| 58233 | 2026-04-07 02:25:53 | 2026-04-07 02:30:08 | STG | MW-H5 | MINOR | RSL LOW | mcoleman |
| 58234 | 2026-04-07 09:00:23 | 2026-04-07 09:21:02 | LUK | GEN | INFO | GENERATOR RUNNING - EXERCISE | auto |
| 58235 | 2026-04-07 09:00:35 | 2026-04-07 09:21:07 | VER | GEN | INFO | GENERATOR RUNNING - EXERCISE | auto |
| 58237 | 2026-04-07 09:46:50 | 2026-04-07 09:47:33 | OAT | NMS | INFO | SNMP POLL TIMEOUT | mcoleman |
| 58238 | 2026-04-07 10:17:21 | 2026-04-07 12:39:44 | LUK | SHELTER | INFO | DOOR OPEN | mcoleman |
| 58241 | 2026-04-08 00:06:33 | 2026-04-08 00:13:57 | VER | CTRL | INFO | NTP SYNC LOST | mcoleman |
| 58244 | 2026-04-08 09:00:13 | 2026-04-08 09:20:48 | OAT | GEN | INFO | GENERATOR RUNNING - EXERCISE | auto |
| 58247 | 2026-04-08 10:59:12 | 2026-04-08 11:22:53 | SIG | CTRL | INFO | NTP SYNC LOST | mcoleman |
| 58249 | 2026-04-09 06:18:03 | 2026-04-09 06:21:12 | SIG | MW-H4 | MINOR | RSL LOW | mcoleman |
| 58250 | 2026-04-09 10:00:47 | 2026-04-09 10:21:08 | STG | GEN | INFO | GENERATOR RUNNING - EXERCISE | auto |
| 58253 | 2026-04-09 13:05:12 | 2026-04-09 22:10:37 | OAT | PWR | MAJOR | AC MAINS FAIL | mcoleman |
| 58254 | 2026-04-09 13:05:58 | 2026-04-17 09:52:20 | OAT | GEN | MAJOR | GENERATOR FAIL TO START | mcoleman |
| 58257 | 2026-04-09 13:48:22 | 2026-04-09 17:42:18 | OAT | MW-H3 | MINOR | RSL LOW | mcoleman |
| 58259 | 2026-04-09 16:31:40 | 2026-04-09 19:54:10 | OAT | PWR | MAJOR | BATTERY LOW | mcoleman |
| 58262 | 2026-04-09 17:42:18 | 2026-04-09 19:53:40 | OAT | CTRL | CRITICAL | SITE DOWN - NO CONTROL CHANNEL | mcoleman |
| 58264 | 2026-04-09 17:42:20 | 2026-04-09 19:53:26 | OAT | MW-H3 | MAJOR | LINK DOWN | mcoleman |
| 58265 | 2026-04-09 19:21:19 | 2026-04-09 22:18:06 | OAT | SHELTER | INFO | DOOR OPEN | mcoleman |
| 58267 | 2026-04-09 19:54:51 |   | OAT | MW-H3 | MINOR | RSL LOW | mcoleman |
| 58270 | 2026-04-09 23:49:20 | 2026-04-09 23:50:40 | VER | NMS | INFO | SNMP POLL TIMEOUT | mcoleman |
| 58272 | 2026-04-10 01:49:09 | 2026-04-10 01:50:07 | STG | PWR | MINOR | AC MAINS FAIL | mcoleman |
| 58275 | 2026-04-10 03:45:33 | 2026-04-10 03:50:52 | VER | CTRL | INFO | NTP SYNC LOST | mcoleman |
| 58278 | 2026-04-10 11:32:30 | 2026-04-10 11:34:44 | STG | PWR | MINOR | AC MAINS FAIL | mcoleman |
| 58279 | 2026-04-10 13:41:04 | 2026-04-10 13:41:24 | STG | RPT1 | MINOR | RX INTERFERENCE - SLOT INHIBIT | mcoleman |
| 58282 | 2026-04-11 04:48:09 | 2026-04-11 05:21:11 | STG | MW-H5 | MINOR | RSL LOW | mcoleman |
| 58283 | 2026-04-11 04:52:10 | 2026-04-11 05:11:36 | STG | CTRL | MAJOR | SITE TRUNKING - CORE LINK LOST | mcoleman |
| 58285 | 2026-04-11 04:52:13 | 2026-04-11 05:11:14 | STG | MW-H5 | MAJOR | LINK DOWN | mcoleman |
| 58286 | 2026-04-11 13:33:48 | 2026-04-11 13:44:18 | OAT | CTRL | INFO | NTP SYNC LOST | mcoleman |
| 58288 | 2026-04-12 05:20:18 | 2026-04-12 06:06:06 | STG | MW-H5 | MINOR | RSL LOW | mcoleman |
| 58290 | 2026-04-12 05:31:02 | 2026-04-12 05:58:47 | STG | CTRL | MAJOR | SITE TRUNKING - CORE LINK LOST | mcoleman |
| 58293 | 2026-04-12 05:31:05 | 2026-04-12 05:58:25 | STG | MW-H5 | MAJOR | LINK DOWN | mcoleman |
| 58296 | 2026-04-12 14:33:48 | 2026-04-12 14:35:33 | STG | NMS | INFO | SNMP POLL TIMEOUT | mcoleman |
| 58298 | 2026-04-12 15:16:39 | 2026-04-12 16:14:15 | OAT | SHELTER | MINOR | HIGH TEMP | mcoleman |
| 58299 | 2026-04-13 02:00:29 | 2026-04-13 02:02:19 | VER | NMS | INFO | SNMP POLL TIMEOUT | mcoleman |
| 58300 | 2026-04-13 07:13:55 | 2026-04-13 07:14:53 | LUK | PWR | MINOR | AC MAINS FAIL | mcoleman |
| 58303 | 2026-04-14 08:51:30 | 2026-04-15 14:21:02 | SIG | RPT3 | MAJOR | PA FAIL - NO FORWARD POWER | mcoleman |
| 58304 | 2026-04-14 08:51:33 | 2026-04-15 14:22:10 | SIG | RPT3 | MAJOR | REPEATER OUT OF SERVICE | mcoleman |
| 58307 | 2026-04-14 09:00:10 | 2026-04-14 09:20:16 | LUK | GEN | INFO | GENERATOR RUNNING - EXERCISE | auto |
| 58310 | 2026-04-14 09:00:22 | 2026-04-14 09:20:54 | VER | GEN | INFO | GENERATOR RUNNING - EXERCISE | auto |
| 58313 | 2026-04-14 20:07:38 | 2026-04-14 20:25:44 | STG | CTRL | INFO | NTP SYNC LOST | mcoleman |
| 58314 | 2026-04-15 06:28:41 | 2026-04-15 06:30:09 | LUK | NMS | INFO | SNMP POLL TIMEOUT | mcoleman |
| 58315 | 2026-04-15 12:44:11 | 2026-04-15 14:27:16 | SIG | SHELTER | INFO | DOOR OPEN | mcoleman |
| 58316 | 2026-04-16 00:55:50 | 2026-04-16 00:57:29 | OAT | NMS | INFO | SNMP POLL TIMEOUT | mcoleman |
| 58318 | 2026-04-16 03:31:39 | 2026-04-16 03:37:39 | STG | MW-H5 | MINOR | RSL LOW | mcoleman |
| 58320 | 2026-04-16 10:00:34 | 2026-04-16 10:20:40 | STG | GEN | INFO | GENERATOR RUNNING - EXERCISE | auto |
| 58321 | 2026-04-16 16:30:05 | 2026-04-16 18:38:44 | OAT | SHELTER | MINOR | HIGH TEMP | mcoleman |
| 58324 | 2026-04-16 19:21:49 | 2026-04-16 19:23:37 | SIG | CTRL | INFO | NTP SYNC LOST | mcoleman |

… (68 more rows in the original file)

## site\_traffic\_hourly\_2026-04.csv

[Open the file](inputs/site_traffic_hourly_2026-04.csv) · CSV table, 199 KB

| DATE | HOUR | SITE\_ID | SITE\_NAME | CALL\_REQ | GRANTED | QUEUED | TIMEOUT | QUEUE\_SEC | MAX\_WAIT\_S | AIRTIME\_S | PEAK\_CH |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-01 | 0 | LUK | Mt. Lukens | 96 | 96 | 0 | 0 | 0.0 | 0.0 | 842 | 3 |
| 2026-04-01 | 0 | VER | Verdugo Peak | 43 | 43 | 0 | 0 | 0.0 | 0.0 | 396 | 2 |
| 2026-04-01 | 0 | OAT | Oat Mountain | 8 | 8 | 0 | 0 | 0.0 | 0.0 | 50 | 1 |
| 2026-04-01 | 0 | SIG | Signal Hill | 12 | 12 | 0 | 0 | 0.0 | 0.0 | 98 | 1 |
| 2026-04-01 | 0 | STG | Santiago Peak | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0 | 0 |
| 2026-04-01 | 1 | LUK | Mt. Lukens | 87 | 87 | 0 | 0 | 0.0 | 0.0 | 842 | 2 |
| 2026-04-01 | 1 | VER | Verdugo Peak | 40 | 40 | 0 | 0 | 0.0 | 0.0 | 349 | 2 |
| 2026-04-01 | 1 | OAT | Oat Mountain | 5 | 5 | 0 | 0 | 0.0 | 0.0 | 38 | 1 |
| 2026-04-01 | 1 | SIG | Signal Hill | 8 | 8 | 0 | 0 | 0.0 | 0.0 | 86 | 2 |
| 2026-04-01 | 1 | STG | Santiago Peak | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0 | 0 |
| 2026-04-01 | 2 | LUK | Mt. Lukens | 90 | 90 | 0 | 0 | 0.0 | 0.0 | 791 | 2 |
| 2026-04-01 | 2 | VER | Verdugo Peak | 36 | 36 | 0 | 0 | 0.0 | 0.0 | 306 | 2 |
| 2026-04-01 | 2 | OAT | Oat Mountain | 5 | 5 | 0 | 0 | 0.0 | 0.0 | 57 | 1 |
| 2026-04-01 | 2 | SIG | Signal Hill | 8 | 8 | 0 | 0 | 0.0 | 0.0 | 56 | 1 |
| 2026-04-01 | 2 | STG | Santiago Peak | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0 | 0 |
| 2026-04-01 | 3 | LUK | Mt. Lukens | 70 | 70 | 0 | 0 | 0.0 | 0.0 | 688 | 3 |
| 2026-04-01 | 3 | VER | Verdugo Peak | 31 | 31 | 0 | 0 | 0.0 | 0.0 | 333 | 3 |
| 2026-04-01 | 3 | OAT | Oat Mountain | 7 | 7 | 0 | 0 | 0.0 | 0.0 | 95 | 1 |
| 2026-04-01 | 3 | SIG | Signal Hill | 6 | 6 | 0 | 0 | 0.0 | 0.0 | 71 | 1 |
| 2026-04-01 | 3 | STG | Santiago Peak | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0 | 0 |
| 2026-04-01 | 4 | LUK | Mt. Lukens | 67 | 67 | 0 | 0 | 0.0 | 0.0 | 647 | 2 |
| 2026-04-01 | 4 | VER | Verdugo Peak | 32 | 32 | 0 | 0 | 0.0 | 0.0 | 284 | 2 |
| 2026-04-01 | 4 | OAT | Oat Mountain | 3 | 3 | 0 | 0 | 0.0 | 0.0 | 31 | 1 |
| 2026-04-01 | 4 | SIG | Signal Hill | 25 | 25 | 0 | 0 | 0.0 | 0.0 | 228 | 1 |
| 2026-04-01 | 4 | STG | Santiago Peak | 1 | 1 | 0 | 0 | 0.0 | 0.0 | 13 | 1 |
| 2026-04-01 | 5 | LUK | Mt. Lukens | 119 | 119 | 0 | 0 | 0.0 | 0.0 | 982 | 3 |
| 2026-04-01 | 5 | VER | Verdugo Peak | 58 | 58 | 0 | 0 | 0.0 | 0.0 | 517 | 2 |
| 2026-04-01 | 5 | OAT | Oat Mountain | 14 | 14 | 0 | 0 | 0.0 | 0.0 | 104 | 1 |
| 2026-04-01 | 5 | SIG | Signal Hill | 77 | 77 | 0 | 0 | 0.0 | 0.0 | 657 | 2 |
| 2026-04-01 | 5 | STG | Santiago Peak | 25 | 25 | 0 | 0 | 0.0 | 0.0 | 224 | 2 |
| 2026-04-01 | 6 | LUK | Mt. Lukens | 283 | 283 | 0 | 0 | 0.0 | 0.0 | 2546 | 5 |
| 2026-04-01 | 6 | VER | Verdugo Peak | 104 | 104 | 0 | 0 | 0.0 | 0.0 | 871 | 2 |
| 2026-04-01 | 6 | OAT | Oat Mountain | 47 | 47 | 0 | 0 | 0.0 | 0.0 | 426 | 2 |
| 2026-04-01 | 6 | SIG | Signal Hill | 210 | 210 | 0 | 0 | 0.0 | 0.0 | 2003 | 4 |
| 2026-04-01 | 6 | STG | Santiago Peak | 86 | 86 | 0 | 0 | 0.0 | 0.0 | 747 | 3 |
| 2026-04-01 | 7 | LUK | Mt. Lukens | 492 | 492 | 3 | 0 | 4.4 | 2.0 | 4632 | 7 |
| 2026-04-01 | 7 | VER | Verdugo Peak | 206 | 206 | 0 | 0 | 0.0 | 0.0 | 1952 | 5 |
| 2026-04-01 | 7 | OAT | Oat Mountain | 68 | 68 | 0 | 0 | 0.0 | 0.0 | 720 | 3 |
| 2026-04-01 | 7 | SIG | Signal Hill | 448 | 448 | 3 | 0 | 6.2 | 3.7 | 4251 | 5 |
| 2026-04-01 | 7 | STG | Santiago Peak | 184 | 184 | 0 | 0 | 0.0 | 0.0 | 1637 | 5 |
| 2026-04-01 | 8 | LUK | Mt. Lukens | 671 | 671 | 0 | 0 | 0.0 | 0.0 | 5995 | 7 |
| 2026-04-01 | 8 | VER | Verdugo Peak | 296 | 296 | 0 | 0 | 0.0 | 0.0 | 2600 | 4 |
| 2026-04-01 | 8 | OAT | Oat Mountain | 102 | 102 | 0 | 0 | 0.0 | 0.0 | 916 | 3 |
| 2026-04-01 | 8 | SIG | Signal Hill | 532 | 532 | 10 | 0 | 24.8 | 5.4 | 4933 | 5 |
| 2026-04-01 | 8 | STG | Santiago Peak | 264 | 264 | 0 | 0 | 0.0 | 0.0 | 2218 | 4 |
| 2026-04-01 | 9 | LUK | Mt. Lukens | 780 | 780 | 5 | 0 | 8.5 | 4.4 | 7216 | 7 |
| 2026-04-01 | 9 | VER | Verdugo Peak | 356 | 356 | 1 | 0 | 1.8 | 1.8 | 3262 | 5 |
| 2026-04-01 | 9 | OAT | Oat Mountain | 130 | 130 | 0 | 0 | 0.0 | 0.0 | 1223 | 3 |
| 2026-04-01 | 9 | SIG | Signal Hill | 635 | 635 | 7 | 0 | 5.2 | 1.5 | 5735 | 5 |
| 2026-04-01 | 9 | STG | Santiago Peak | 310 | 310 | 1 | 0 | 0.4 | 0.4 | 2726 | 5 |
| 2026-04-01 | 10 | LUK | Mt. Lukens | 875 | 875 | 4 | 0 | 5.4 | 3.6 | 8283 | 7 |
| 2026-04-01 | 10 | VER | Verdugo Peak | 381 | 381 | 1 | 0 | 0.5 | 0.5 | 3504 | 5 |
| 2026-04-01 | 10 | OAT | Oat Mountain | 147 | 147 | 0 | 0 | 0.0 | 0.0 | 1460 | 4 |
| 2026-04-01 | 10 | SIG | Signal Hill | 725 | 725 | 25 | 0 | 54.2 | 5.4 | 6833 | 5 |
| 2026-04-01 | 10 | STG | Santiago Peak | 348 | 348 | 1 | 0 | 0.0 | 0.0 | 3323 | 5 |
| 2026-04-01 | 11 | LUK | Mt. Lukens | 826 | 826 | 6 | 0 | 9.4 | 3.2 | 7640 | 7 |
| 2026-04-01 | 11 | VER | Verdugo Peak | 332 | 332 | 0 | 0 | 0.0 | 0.0 | 3087 | 5 |
| 2026-04-01 | 11 | OAT | Oat Mountain | 131 | 131 | 0 | 0 | 0.0 | 0.0 | 1286 | 3 |
| 2026-04-01 | 11 | SIG | Signal Hill | 643 | 643 | 37 | 0 | 73.9 | 6.4 | 6233 | 5 |

… (3,541 more rows in the original file)

## talkgroup\_daily\_2026-04.csv

[Open the file](inputs/talkgroup_daily_2026-04.csv) · CSV table, 49 KB

| DATE | TGID | ALIAS | CALLS | AIRTIME\_S |
|---|---|---|---|---|
| 2026-04-01 | 1101 | LFT DISP | 599 | 5608 |
| 2026-04-01 | 1102 | LFT HVY | 231 | 2162 |
| 2026-04-01 | 1103 | LFT IMPOUND | 115 | 992 |
| 2026-04-01 | 1201 | CMW OPS | 200 | 1909 |
| 2026-04-01 | 1202 | CMW PUMP | 60 | 569 |
| 2026-04-01 | 1301 | SGV DISP 1 | 862 | 8054 |
| 2026-04-01 | 1302 | SGV DISP 2 | 712 | 6525 |
| 2026-04-01 | 1303 | SGV PLANT | 335 | 3329 |
| 2026-04-01 | 1304 | SGV QC | 106 | 888 |
| 2026-04-01 | 1401 | WSP DISP | 1037 | 9672 |
| 2026-04-01 | 1402 | WSP DTLA | 617 | 5541 |
| 2026-04-01 | 1403 | WSP SUPV | 184 | 1647 |
| 2026-04-01 | 1404 | WSP EVENT | 113 | 1019 |
| 2026-04-01 | 1501 | CSB NORTH | 29 | 274 |
| 2026-04-01 | 1502 | CSB SOUTH | 17 | 124 |
| 2026-04-01 | 1503 | CSB SHOP | 7 | 73 |
| 2026-04-01 | 1601 | PRW EAST | 662 | 6328 |
| 2026-04-01 | 1602 | PRW WEST | 649 | 5946 |
| 2026-04-01 | 1603 | PRW ROLLOFF | 326 | 3035 |
| 2026-04-01 | 1604 | PRW MRF | 248 | 2268 |
| 2026-04-01 | 1701 | AMT DISP A | 838 | 7562 |
| 2026-04-01 | 1702 | AMT DISP B | 647 | 6072 |
| 2026-04-01 | 1703 | AMT WHEELCH | 332 | 2965 |
| 2026-04-01 | 1801 | GPC DISP | 662 | 5861 |
| 2026-04-01 | 1802 | GPC RUSH | 262 | 2543 |
| 2026-04-01 | 1901 | TEP OPS | 115 | 1183 |
| 2026-04-01 | 1902 | TEP STAGE | 72 | 628 |
| 2026-04-01 | 1903 | TEP PARKING | 52 | 456 |
| 2026-04-01 | 3101 | CHD PIER A | 775 | 7303 |
| 2026-04-01 | 3102 | CHD PIER B | 559 | 5181 |
| 2026-04-01 | 3103 | CHD YARD | 388 | 3473 |
| 2026-04-01 | 3104 | CHD ICTF | 303 | 2824 |
| 2026-04-01 | 3105 | CHD SUPV | 97 | 910 |
| 2026-04-01 | 3201 | TIC LIFT 1 | 566 | 5156 |
| 2026-04-01 | 3202 | TIC LIFT 2 | 389 | 3574 |
| 2026-04-01 | 3203 | TIC YARD | 288 | 2479 |
| 2026-04-01 | 3301 | LBY HOSTLER | 987 | 9035 |
| 2026-04-01 | 3302 | LBY GATE | 442 | 4158 |
| 2026-04-01 | 3303 | LBY SHOP | 205 | 1811 |
| 2026-04-01 | 4101 | AHL CREWS N | 456 | 4046 |
| 2026-04-01 | 4102 | AHL CREWS S | 452 | 3926 |
| 2026-04-01 | 4103 | AHL IRRIG | 168 | 1563 |
| 2026-04-01 | 4201 | CCG GROUNDS | 195 | 1759 |
| 2026-04-01 | 4202 | CCG STARTER | 128 | 1015 |
| 2026-04-01 | 9001 | VMR SHOP | 37 | 410 |
| 2026-04-01 | 9002 | VMR FIELD | 42 | 354 |
| 2026-04-01 | 9099 | VMR TEST | 5 | 49 |
| 2026-04-02 | 1101 | LFT DISP | 603 | 5397 |
| 2026-04-02 | 1102 | LFT HVY | 256 | 2367 |
| 2026-04-02 | 1103 | LFT IMPOUND | 114 | 1017 |
| 2026-04-02 | 1201 | CMW OPS | 231 | 2192 |
| 2026-04-02 | 1202 | CMW PUMP | 42 | 339 |
| 2026-04-02 | 1301 | SGV DISP 1 | 858 | 7922 |
| 2026-04-02 | 1302 | SGV DISP 2 | 681 | 6274 |
| 2026-04-02 | 1303 | SGV PLANT | 336 | 3003 |
| 2026-04-02 | 1304 | SGV QC | 109 | 1049 |
| 2026-04-02 | 1401 | WSP DISP | 1020 | 9575 |
| 2026-04-02 | 1402 | WSP DTLA | 676 | 5963 |
| 2026-04-02 | 1403 | WSP SUPV | 230 | 2118 |

… (1,360 more rows in the original file)
