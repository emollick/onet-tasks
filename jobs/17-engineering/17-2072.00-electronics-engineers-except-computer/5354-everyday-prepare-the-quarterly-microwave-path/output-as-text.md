# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PRC-QPR-2026-Q1\_Path\_Performance\_Report.docx

[Open the file](output/PRC-QPR-2026-Q1_Path_Performance_Report.docx) · Word document, 385 KB

**First quarter 2026 (1 January to 31 March 2026)**

For: Member Communications Committee, meeting of 16 April 2026  
Prepared by: \[name\], Network Engineering, 10 April 2026  
Approved by: Edward Hollis, Engineering Manager, \[date\]  
Basis: PRC-ENG-014 Rev 3, Path Data Sheet PRC-ENG-003 Rev F, and completion report PRC-FS-022 for P07

#### 1. Summary

**Two paths, P10 and P07, missed the rolling four-quarter availability objective. One receiver, on P02, missed the error objective. Four paths are on the watch list.**

**P10 McDonough to Griffin: missed, 99.9804% against 99.990%.** The modem card at Griffin failed on 22 March and cut Griffin off for 5,838 s (97 minutes). It was already on our open list, due for replacement by 28 February. The spare had been in our shop since 9 February.

**P07 Buford to Norcross: missed, 99.9880% against 99.995%.** Our antenna change on 12 February ran 38 minutes past its approved window. That 2,280 s counts against us, and alone it is more than the 1,577 s allowed for the year. The new dishes raised the fade margin from 26.90 dB to 31.65 dB at the weaker end.

**P02 Austell to Dallas: missed the error objective.** The severely errored second ratio (SESR) at Austell was 2.7E‑05 against 2.0E‑05. The transmitter at Dallas is losing power. It was 4.9 dB down on 31 March and still falling, and needs a crew now. P02 met availability at 99.9963%.

**P04 Cartersville to Canton: on watch.** It met both objectives, but both directions lost about 4 dB on 26 January, the day of a 61 mph gust at Canton, and fade margin is now just under our 30 dB minimum. A dish or line fault is likely. The data cannot show which end.

The P10 and P07 misses will remain in the rolling figure through the Q4 2026 report, even with no more outages. Canton was also cut off for 701 s on 24 February, when site power failed and took down P04 and P05 together.

#### 2. Availability

Table 1. Availability by path

| **Path** | **Route**   | **Gross UAS (s)** | **Excluded (s)** | **Net UAS (s)** | **Q1 avail. (%)** | **Rolling net UAS (s)** | **Rolling avail. (%)** | **Obj. (%)** | **Allowed UAS (s)** | **Result** |
|----------|-------------|-------------------|------------------|-----------------|-------------------|-------------------------|------------------------|--------------|---------------------|------------|
| P01      | ATL-AUS     | 182               | 118              | 64              | 99.9992           | 863                     | 99.9973                | 99.995       | 1,577               | Met        |
| P02      | AUS-DAL     | 336               | 124              | 212             | 99.9973           | 1,168                   | 99.9963                | 99.995       | 1,577               | Met        |
| P03      | DAL-CAR     | 0                 | 0                | 0               | 100.0000          | 0                       | 100.0000               | 99.995       | 1,577               | Met        |
| P04      | CAR-CAN     | 702               | 0                | 702             | 99.9910           | 820                     | 99.9974                | 99.995       | 1,577               | Met        |
| P05      | CAN-CUM     | 701               | 0                | 701             | 99.9910           | 765                     | 99.9976                | 99.995       | 1,577               | Met        |
| P06      | CUM-BUF     | 0                 | 0                | 0               | 100.0000          | 41                      | 99.9999                | 99.995       | 1,577               | Met        |
| **P07**  | **BUF-NOR** | **41,981**        | **39,565**       | **2,416**       | **99.9689**       | **3,799**               | **99.9880**            | **99.995**   | **1,577**           | **MISSED** |
| P08      | NOR-ATL     | 222               | 112              | 110             | 99.9986           | 1,000                   | 99.9968                | 99.995       | 1,577               | Met        |
| P09      | ATL-MCD     | 207               | 0                | 207             | 99.9973           | 822                     | 99.9974                | 99.990       | 3,154               | Met        |
| **P10**  | **MCD-GRF** | **5,838**         | **0**            | **5,838**       | **99.9249**       | **6,180**               | **99.9804**            | **99.990**   | **3,154**           | **MISSED** |

UAS is unavailable seconds. The objective applies to the rolling four quarters, 1 April 2025 to 31 March 2026. The single quarter is for information. The quarter has 7,776,000 s and the rolling year 31,536,000 s.

Excluded time is the radio firmware work of 21 January (MOP-26-002), all inside its window, and the P07 antenna work of 11 and 12 February (MOP-26-005) up to the close of each window. 17 February is flagged invalid on all paths because of the NMS server migration. The alarm receiver stayed up and no path dropped, so the day counts as available.

**P07 overrun.** The second night's window closed at 11:00:00 UTC on 12 February. Traffic was restored at 11:38:00, 2,280 s late. The pipe mount at Norcross was out of round, the new dish would not seat, and the crew had to re-drill a bracket on the tower. The overrun caused the missed objective: all other P07 net UAS in the rolling year comes to 1,519 s, against 1,577 s allowed.

Table 2. Net UAS by quarter (s)

| **Path** | **Q2 2025** | **Q3 2025** | **Q4 2025** | **Q1 2026** | **Total** |
|----------|-------------|-------------|-------------|-------------|-----------|
| P01      | 351         | 448         | 0           | 64          | 863       |
| P02      | 402         | 516         | 38          | 212         | 1,168     |
| P03      | 0           | 0           | 0           | 0           | 0         |
| P04      | 0           | 118         | 0           | 702         | 820       |
| P05      | 0           | 64          | 0           | 701         | 765       |
| P06      | 41          | 0           | 0           | 0           | 41        |
| P07      | 588         | 731         | 64          | 2,416       | 3,799     |
| P08      | 377         | 489         | 24          | 110         | 1,000     |
| P09      | 96          | 312         | 207         | 207         | 822       |
| P10      | 0           | 0           | 342         | 5,838       | 6,180     |

Q1 2026 alone puts P07 (2,416 s) and P10 (5,838 s) over their yearly allowances of 1,577 s and 3,154 s. It stays in the rolling total until the Q1 2027 report, so that is the first report in which either path can meet the objective again.

Table 3. Q1 net UAS by cause (s)

| **Path** | **Equipment** | **Power** | **Rain fade** | **Multipath fade** | **Maint. overrun** | **Unresolved** | **Net** |
|----------|---------------|-----------|---------------|--------------------|--------------------|----------------|---------|
| P01      | 0             | 0         | 64            | 0                  | 0                  | 0              | 64      |
| P02      | 0             | 0         | 212           | 0                  | 0                  | 0              | 212     |
| P03      | 0             | 0         | 0             | 0                  | 0                  | 0              | 0       |
| P04      | 0             | 702       | 0             | 0                  | 0                  | 0              | 702     |
| P05      | 0             | 701       | 0             | 0                  | 0                  | 0              | 701     |
| P06      | 0             | 0         | 0             | 0                  | 0                  | 0              | 0       |
| P07      | 0             | 0         | 136           | 0                  | 2,280              | 0              | 2,416   |
| P08      | 0             | 0         | 110           | 0                  | 0                  | 0              | 110     |
| P09      | 0             | 0         | 0             | 207                | 0                  | 0              | 207     |
| P10      | 5,838         | 0         | 0             | 0                  | 0                  | 0              | 5,838   |

**Basis for rain fade.** The NOC logs all fades under one code. On 15 March a squall line took down P02, P01, P08 and P07 in turn between 03:12 and 04:21 UTC. All four are 11 GHz paths, both directions faded on each, and no 6 GHz path lost service. P07 lost 48 s on 10 January and P08 lost 37 s on 4 March without a ticket. The NOC logged heavy rain on both days, and both directions faded. On 15 March P02 was down 212 s at Austell but 171 s at Dallas, which fits the weak Dallas transmitter (section 6). All 212 s is kept as rain fade.

**Basis for multipath fade.** P09 is a 6 GHz path of 25.78 miles, where rain has little effect. Its 166 s on 29 March came in clear, calm weather with patchy fog and no rain on radar. Its 41 s on 19 March had no ticket. No rain was logged, no 11 GHz path took severe errors, and only the McDonough receiver lost service.

**Ring coincidence.** P04 and P05 were down together on 24 February from 14:22:10 to 14:33:51 UTC, 701 s. Canton was cut off. One rectifier module tripped with the other already failed, and the battery disconnect had been left open. No other ring paths were down together.

**Spur sites.** Griffin was cut off for 5,838 s on 22 March. McDonough and Griffin were both cut off for 166 s on 29 March.

(picture: Figure 1. Q1 net UAS by path and cause)

Figure 1. Q1 net UAS by path and cause

#### 3. Error performance

Table 4. Errored seconds by receiver

| **Path** | **Receiver** | **ES**  | **SES** | **SESR**    | **Objective** | **Result** |
|----------|--------------|---------|---------|-------------|---------------|------------|
| P01      | ATL          | 77      | 34      | 4.4E-06     | 2.0E-05       | Met        |
| P01      | AUS          | 79      | 31      | 4.0E-06     | 2.0E-05       | Met        |
| **P02**  | **AUS**      | **517** | **206** | **2.7E-05** | **2.0E-05**   | **MISSED** |
| P02      | DAL          | 127     | 57      | 7.4E-06     | 2.0E-05       | Met        |
| P03      | DAL          | 41      | 0       | 0.0E+00     | 2.0E-05       | Met        |
| P03      | CAR          | 30      | 0       | 0.0E+00     | 2.0E-05       | Met        |
| P04      | CAR          | 39      | 3       | 3.9E-07     | 2.0E-05       | Met        |
| P04      | CAN          | 27      | 3       | 3.9E-07     | 2.0E-05       | Met        |
| P05      | CAN          | 36      | 3       | 3.9E-07     | 2.0E-05       | Met        |
| P05      | CUM          | 43      | 7       | 9.1E-07     | 2.0E-05       | Met        |
| P06      | CUM          | 31      | 0       | 0.0E+00     | 2.0E-05       | Met        |
| P06      | BUF          | 32      | 0       | 0.0E+00     | 2.0E-05       | Met        |
| P07      | BUF          | 126     | 68      | 8.9E-06     | 2.0E-05       | Met        |
| P07      | NOR          | 134     | 59      | 7.7E-06     | 2.0E-05       | Met        |
| P08      | NOR          | 110     | 47      | 6.1E-06     | 2.0E-05       | Met        |
| P08      | ATL          | 99      | 48      | 6.2E-06     | 2.0E-05       | Met        |
| P09      | ATL          | 132     | 73      | 9.5E-06     | 2.0E-05       | Met        |
| P09      | MCD          | 171     | 96      | 1.2E-05     | 2.0E-05       | Met        |
| P10      | MCD          | 55      | 20      | 2.6E-06     | 2.0E-05       | Met        |
| P10      | GRF          | 41      | 6       | 7.8E-07     | 2.0E-05       | Met        |

ES is errored seconds, SES severely errored seconds, and SESR the share of available time that was severely errored, over the 89 days with valid data.

P02 missed at Austell. Of its 206 SES, 90 came on five days (11, 20, 25, 28 and 30 March) when the Dallas receiver had none. On those days Austell dropped to about −72 dBm while Dallas never fell below −43.8 dBm. Rain fades both directions, so this points to the Dallas transmitter. Without those days Austell would have been at 1.5E‑05 and met the objective.

#### 4. Receive level and fade margin

Table 5. Receive level by receiver

| **Path** | **Receiver** | **Design RSL (dBm)** | **Q1 median (dBm)** | **Last 14 days (dBm)** | **Deviation (dB)** | **Threshold (dBm)** | **Fade margin (dB)** |
|----------|--------------|----------------------|---------------------|------------------------|--------------------|---------------------|----------------------|
| P01      | ATL          | −37.9                | −38.00              | −37.80                 | +0.10              | −70.5               | 32.70                |
| P01      | AUS          | −37.9                | −38.40              | −38.15                 | −0.25              | −70.5               | 32.35                |
| **P02**  | **AUS**      | **−34.7**            | **−35.60**          | **−39.15**             | **−4.45**          | **−70.5**           | **31.35**            |
| P02      | DAL          | −34.7                | −34.80              | −34.90                 | −0.20              | −70.5               | 35.60                |
| P03      | DAL          | −34.5                | −34.60              | −34.90                 | −0.40              | −72.0               | 37.10                |
| P03      | CAR          | −34.5                | −34.60              | −34.90                 | −0.40              | −72.0               | 37.10                |
| **P04**  | **CAR**      | **−37.9**            | **−42.00**          | **−42.20**             | **−4.30**          | **−72.0**           | **29.80**            |
| **P04**  | **CAN**      | **−37.9**            | **−42.10**          | **−42.40**             | **−4.50**          | **−72.0**           | **29.60**            |
| P05      | CAN          | −35.9                | −36.80              | −37.10                 | −1.20              | −72.0               | 34.90                |
| P05      | CUM          | −35.9                | −36.40              | −36.60                 | −0.70              | −72.0               | 35.40                |
| P06      | CUM          | −32.3                | −32.60              | −32.30                 | +0.00              | −72.0               | 39.70                |
| P06      | BUF          | −32.3                | −32.50              | −32.35                 | −0.05              | −72.0               | 39.65                |
| P07\*    | BUF          | −37.9                | −38.70              | −38.85                 | −0.95              | −70.5               | 31.65                |
| P07\*    | NOR          | −37.9                | −38.50              | −38.55                 | −0.65              | −70.5               | 31.95                |
| P08      | NOR          | −35.9                | −36.00              | −35.95                 | −0.05              | −70.5               | 34.55                |
| P08      | ATL          | −35.9                | −36.30              | −36.30                 | −0.40              | −70.5               | 34.20                |
| P09      | ATL          | −36.7                | −36.80              | −36.60                 | +0.10              | −72.0               | 35.40                |
| P09      | MCD          | −36.7                | −37.20              | −37.10                 | −0.40              | −72.0               | 34.90                |
| P10      | MCD          | −36.9                | −37.40              | −37.60                 | −0.70              | −72.0               | 34.40                |
| P10      | GRF          | −36.9                | −37.40              | −37.65                 | −0.75              | −72.0               | 34.35                |

\* P07 is shown after the antenna change, against its new design RSL. Table 5a has both periods.

Three receivers are more than 3 dB below design: P02 at Austell (−4.45 dB), and P04 at Cartersville (−4.30 dB) and Canton (−4.50 dB). P04 is also below the 30 dB minimum margin at both ends, at 29.80 dB and 29.60 dB. All other receivers are within 1.2 dB of design.

(picture: Figure 2. RSL deviation from design, last 14 days of Q1)

Figure 2. RSL deviation from design, last 14 days of Q1

Table 5a. P07 before and after the antenna change

| **Receiver** | **Period**       | **Design RSL (dBm)** | **Median (dBm)** | **Deviation (dB)** | **Threshold (dBm)** | **Fade margin (dB)** |
|--------------|------------------|----------------------|------------------|--------------------|---------------------|----------------------|
| BUF          | 1 Jan to 10 Feb  | −42.8                | −43.60           | −0.80              | −70.5               | 26.90                |
| BUF          | 13 Feb to 31 Mar | −37.9                | −38.70           | −0.80              | −70.5               | 31.80                |
| NOR          | 1 Jan to 10 Feb  | −42.8                | −43.30           | −0.50              | −70.5               | 27.20                |
| NOR          | 13 Feb to 31 Mar | −37.9                | −38.50           | −0.60              | −70.5               | 32.00                |

The 4 ft dishes at both ends were replaced with 6 ft dishes and transmit power was cut from 25.0 to 23.0 dBm. The days of the work are left out. The new design RSL, from the as-left values by the data sheet method, is **−37.9 dBm**:

23.0 + 43.7 + 43.7 − 142.46 − 2.5 − 2.8 − 0.53 = −37.89 dBm

(transmit power, two antenna gains, free space loss, two line losses, atmospheric absorption). The old figure was −42.8 dBm. Measured levels rose by 4.90 dB at Buford and 4.80 dB at Norcross, against 4.9 dB by design. Design fade margin is now 32.6 dB.

#### 5. Outage register

Table 6. Outages of 60 s or more

| **Ticket**  | **Date (UTC)** | **Path** | **UAS (s)** | **Cause**                                                        | **Action**                                                                             |
|-------------|----------------|----------|-------------|------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| NOC-26-0019 | 21 Jan         | P01      | 118         | Planned, excluded                                                | Firmware 7.4.2, MOP-26-002                                                             |
| NOC-26-0020 | 21 Jan         | P02      | 124         | Planned, excluded                                                | Firmware 7.4.2, MOP-26-002                                                             |
| NOC-26-0021 | 21 Jan         | P08      | 112         | Planned, excluded                                                | Firmware 7.4.2, MOP-26-002                                                             |
| NOC-26-0041 | 11 Feb         | P07      | 18,811      | Planned, excluded                                                | Antenna change at BUF, MOP-26-005, night 1                                             |
| NOC-26-0042 | 12 Feb         | P07      | 23,034      | Planned, 20,754 s excluded. Maintenance overrun, 2,280 s counted | Antenna change at NOR and firmware 7.4.2, MOP-26-005, night 2. See item 10.            |
| NOC-26-0055 | 24 Feb         | P04      | 702         | Power                                                            | Both CAN rectifier modules replaced, battery disconnect closed and tagged. See item 8. |
| NOC-26-0055 | 24 Feb         | P05      | 701         | Power                                                            | Both CAN rectifier modules replaced, battery disconnect closed and tagged. See item 8. |
| NOC-26-0071 | 15 Mar         | P02      | 212         | Rain fade                                                        | None on site. DAL transmitter fault, see watch list.                                   |
| NOC-26-0072 | 15 Mar         | P01      | 64          | Rain fade                                                        | None. Weather.                                                                         |
| NOC-26-0073 | 15 Mar         | P08      | 73          | Rain fade                                                        | None. Weather.                                                                         |
| NOC-26-0074 | 15 Mar         | P07      | 88          | Rain fade                                                        | None. New dishes already in service.                                                   |
| NOC-26-0080 | 22 Mar         | P10      | 5,838       | Equipment                                                        | Modem card at GRF replaced from spare. See items 2 and 9.                              |
| NOC-26-0087 | 29 Mar         | P09      | 166         | Multipath fade                                                   | None. Within expectation for the path.                                                 |

Shorter UAS without a ticket: P07 48 s on 10 January, rain fade. P08 37 s on 4 March, rain fade. P09 41 s on 19 March, multipath fade.

#### 6. Watch list

Table 7. Paths on watch

[TABLE]

(picture: Figure 3a. P02 daily average RSL and transmit power, Q1 2026)

Figure 3a. P02 daily average RSL and transmit power, Q1 2026

(picture: Figure 3b. P04 daily average RSL and transmit power, Q1 2026)

Figure 3b. P04 daily average RSL and transmit power, Q1 2026

(picture: Figure 3c. P07 daily average RSL before and after the antenna change, Q1 2026)

Figure 3c. P07 daily average RSL before and after the antenna change, Q1 2026

#### 7. Open items

Table 8. Items from the Q4 2025 report

| **No.** | **Item**                                                                 | **Owner** | **Target**  | **Status**                                                                                                                                                                        |
|---------|--------------------------------------------------------------------------|-----------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | P07 antenna change to 6 ft, both ends                                    | R. Wilson | 28 Feb 2026 | **Closed 12 February.** Done on 11 and 12 February, the second night 2,280 s past its window.                                                                                     |
| 2       | P10 GRF modem card, intermittent loss of frame. Replace.                 | J. Walker | 28 Feb 2026 | **Closed 22 March, 22 days late.** The spare arrived on 9 February but was not fitted until the old card failed and took the path down for 5,838 s.                               |
| 3       | DAL waveguide dehydrator not holding pressure. Replace.                  | J. Walker | 31 Jan 2026 | **Closed 14 January.** Replaced. Lines to P02 and P03 were holding 5 psi at the 24 h check.                                                                                       |
| 4       | CAN rectifier module 2 failed, site running on module 1. Replace.        | R. Wilson | 31 Mar 2026 | **Closed 25 February.** Both modules replaced and a 30 min battery discharge test was good. The work came one day after module 1 tripped and left Canton dark for 701 s.          |
| 5       | MCD battery string B at 71% of rated capacity in December test. Replace. | R. Wilson | 30 Jun 2026 | **Open.** String B was still on site at reduced capacity on 11 March. The 45 min generator test that day was good. No order or delivery date is on record. R. Wilson to give one. |

Table 9. New items

| **No.** | **Item**                                                                                                    | **Owner**            | **Target**  | **Status**                                      |
|---------|-------------------------------------------------------------------------------------------------------------|----------------------|-------------|-------------------------------------------------|
| 6       | P02: find and replace the failing transmitter unit at DAL.                                                  | R. Wilson            | 17 Apr 2026 | Not started. NOC warning of 24 March.           |
| 7       | P04: check dish and line at both ends, re-aim, restore level.                                               | R. Wilson, J. Walker | 30 Apr 2026 | Not started. NOC warning of 26 January.         |
| 8       | Check that the battery disconnect is closed and tagged at every site.                                       | J. Walker            | 15 May 2026 | New. From the CAN outage.                       |
| 9       | Confirm a spare P10 modem card is back in stock. Order one if not.                                          | J. Walker            | 30 Apr 2026 | New. The only known spare was used on 22 March. |
| 10      | Dish-change MOPs: measure the pipe mount on the pre-visit, and set a turn-back time that clears the window. | R. Wilson            | 29 May 2026 | New. From the P07 overrun.                      |
| 11      | Issue Path Data Sheet PRC-ENG-003 Rev G with the P07 as-left values and design RSL.                         | E. Hollis            | 30 Apr 2026 | New design RSL is −37.9 dBm.                    |

## PRC-QPR-2026-Q1\_Workbook.xlsx

[Open the file](output/PRC-QPR-2026-Q1_Workbook.xlsx) · Excel workbook, 259 KB

**Sheet: Contents**

| PRC-QPR-2026-Q1 workbook: Quarterly Path Performance Report, 1 January to 31 March 2026 |   |   |
|---|---|---|
| Piedmont Relay Cooperative, Inc. Prepared to PRC-ENG-014 Rev 3. Formulas are live from NMS\_Data and Tickets. Blue = typed input, black = calculated. |   |   |
| Report item | Sheet | Cells |
| Summary and all numbers in text | Trace | A5:F116 |
| Table 1. Availability by path | T1\_Availability | A4:K14 |
| Table 2. Net UAS by quarter | T2\_ByQuarter | A4:F14 |
| Table 3. Net UAS by cause; Figure 1 | T3\_Cause | A4:H14 |
| Ring coincidence | Ring | A4 |
| Table 4. Errored seconds by receiver | T4\_Errors | A4:G24 |
| Table 5. Receive level by receiver; Figure 2 | T5\_RSL | A4:H24 |
| Table 5a. P07 before and after | T5\_RSL | A28:H32 |
| P07 new design RSL, for Rev G | P07\_Design | C15 |
| Table 6. Outage register | T6\_Outages | A4:G17, A20:G22 |
| Table 7. Watch list | T7\_Watch | A4:J14 |
| Table 7. P02, P04 and P10 fault location | Diagnosis | A5 |
| Figure 3. P02, P04, P07 daily RSL and Tx power | Daily\_RSL, Daily\_Tx | D:E, H:I, N:O |
| Tables 8 and 9. Open items | T8\_OpenItems | A4:H15 |
| Exclusion, overrun and cause for each event | Events | A4:P20 |
| Path UAS by day | Daily\_UAS | A4:K96 |
| Objectives and limits | Inputs | A4:D20 |
| Path Data Sheet Rev F | Paths | A4:Y14 |
| NMS export | NMS\_Data | A4:O1804 |
| NOC ticket log | Tickets | A4:M28 |
| Facts from text notes and the Q4 report | Other\_Facts | A4:C15 |
| Daily minimum RSL; SES by day | Daily\_RSLmin, Daily\_SES |   |
| Check | Result |   |
| NMS rows loaded (90 days x 20 receivers) | OK |   |
| Events reconcile to NMS gross UAS | OK |   |
| Every day with UAS has an event | OK |   |
| Ticket and NMS durations agree within 2 s | OK |   |
| Planned work began inside its window | OK |   |
| Cause table equals net UAS on every path | OK |   |
| Outage register equals net UAS | OK |   |
| P07 old design recalculates to Rev F | OK |   |

**Sheet: Trace**

| Trace: every number quoted in the report text |   |   |   |   |   |
|---|---|---|---|---|---|
| Tables 1 to 9 trace to the T-sheets (see Contents). This sheet covers the summary, the text and the wording inside Tables 6 to 8. "As printed" is live. |   |   |   |   |   |
| No. | Where in the report | What | As printed | Value | Source cell |
| 1 | 1 Summary | Paths that missed rolling availability | 2 | 2 | T7\_Watch!J17 |
| 2 | 1 Summary | Receivers that missed SESR | 1 | 1 | T7\_Watch!J18 |
| 3 | 1 Summary | Paths on watch | 4 | 4 | T7\_Watch!J16 |
| 4 | 1 Summary; 6 | P10 rolling availability (%) | 99.9804 | 99.9804 | T1\_Availability!H14 |
| 5 | 1 Summary; 6 | Objective, spur (%) | 99.990 | 99.99 | Inputs!B12 |
| 6 | 1 Summary; 6; 7 | Date of P10 outage | 22 March | 2026-03-22 17:04 | Tickets!F25 |
| 7 | 1 Summary; 2; 7 | P10 outage (s) | 5,838 | 5838 | Events!N19 |
| 8 | 1 Summary | P10 outage (min) | 97 | 97.3 | Diagnosis!B55 |
| 9 | 1 Summary; 7 | Spare card received | 9 February | 2026-02-09 | Other\_Facts!B11 |
| 10 | 1 Summary | Q4 open item 2 target | 28 February | 2026-02-28 | Other\_Facts!B10 |
| 11 | 1 Summary; 6 | P07 rolling availability (%) | 99.9880 | 99.988 | T1\_Availability!H11 |
| 12 | 1 Summary; 6 | Objective, ring (%) | 99.995 | 99.995 | Inputs!B11 |
| 13 | 1 Summary; 2; 6 | Date of P07 overrun | 12 February | 2026-02-12 11:38 | Tickets!G15 |
| 14 | 1 Summary | P07 overrun (min) | 38 | 38 | Events!E29 |
| 15 | 1 Summary; 2; 6; 7 | P07 overrun (s) | 2,280 | 2280 | Events!L10 |
| 16 | 1 Summary; 2 | Allowed UAS, ring (s) | 1,577 | 1576.8 | Inputs!B13 |
| 17 | 1 Summary | P07 fade margin before, weaker end (dB) | 26.90 | 26.9 | T5\_RSL!H29 |
| 18 | 1 Summary; 6 | P07 fade margin after, BUF, last 14 days (dB) | 31.65 | 31.65 | T5\_RSL!H17 |
| 19 | 1 Summary; 3; 6 | P02 SESR at AUS | 2.7E-05 | 0 | T4\_Errors!E7 |
| 20 | 1 Summary | SESR objective | 2.0E-05 | 0 | Inputs!B15 |
| 21 | 1 Summary; 6 | DAL transmit power lost by 31 March (dB) | 4.9 | 4.9 | Diagnosis!B8 |
| 22 | 1 Summary | P02 rolling availability (%) | 99.9963 | 99.9963 | T1\_Availability!H6 |
| 23 | 1 Summary; 6 | P04 step, CAR (dB) | 4 | 4.2 | -Diagnosis!B33 |
| 24 | 1 Summary; 6 | Gust at CAN (mph) | 61 | 61 | Other\_Facts!B5 |
| 25 | 1 Summary; 6 | Date of P04 step | 26 January | 2026-01-26 11:48 | Tickets!B11 |
| 26 | 1 Summary; 2; 4; 6 | Minimum fade margin (dB) | 30 | 30 | Inputs!B17 |
| 27 | 1 Summary; 2; 7 | Canton cut off (s) | 701 | 701 | Ring!C18 |
| 28 | 1 Summary; 2; 7 | Date Canton was cut off | 24 February | 2026-02-24 14:22 | Tickets!F17 |
| 29 | 2 Availability | Seconds in quarter | 7,776,000 | 7776000 | Inputs!B8 |
| 30 | 2 Availability | Seconds in rolling period | 31,536,000 | 31536000 | Inputs!B10 |
| 31 | 2 Availability | Firmware work date | 21 January | 2026-01-21 05:22 | Tickets!F8 |
| 32 | 2 Availability | P07 night 1 | 11 | 2026-02-11 05:08 | Tickets!F14 |
| 33 | 2 Availability | P07 window end | 11:00:00 | 2026-02-12 11:00 | Tickets!J15 |
| 34 | 2 Availability | P07 traffic restored | 11:38:00 | 2026-02-12 11:38 | Tickets!G15 |
| 35 | 2 Availability | Invalid-data day | 17 February | 2026-02-17 | Inputs!B20 |
| 36 | 2 Availability | P07 rolling UAS without the overrun (s) | 1,519 | 1519 | T2\_ByQuarter!F16 |
| 37 | 2 Availability | P07 Q1 net UAS (s) | 2,416 | 2416 | T1\_Availability!E11 |
| 38 | 2 Availability | P10 Q1 net UAS (s) | 5,838 | 5838 | T1\_Availability!E14 |
| 39 | 2 Availability | Allowed UAS, spur (s) | 3,154 | 3153.6 | Inputs!B14 |
| 40 | 2 Availability | First of the 15 March outages (UTC) | 03:12 | 2026-03-15 03:12 | Tickets!F21 |
| 41 | 2 Availability | Last of the 15 March outages cleared (UTC) | 04:21 | 2026-03-15 04:21 | Tickets!G24 |
| 42 | 2 Availability; 5 | Squall line date | 15 March | 2026-03-15 03:12 | Tickets!F21 |
| 43 | 2 Availability; 5 | P07 UAS without ticket (s) | 48 | 48 | Events!N5 |
| 44 | 2 Availability; 5 | Date | 10 January | 2026-01-10 | Events!B5 |
| 45 | 2 Availability; 5 | P08 UAS without ticket (s) | 37 | 37 | Events!N13 |
| 46 | 2 Availability; 5 | Date | 4 March | 2026-03-04 | Events!B13 |
| 47 | 2 Availability; 5 | P09 UAS without ticket (s) | 41 | 41 | Events!N18 |
| 48 | 2 Availability; 5 | Date | 19 March | 2026-03-19 | Events!B18 |
| 49 | 2 Availability | P09 length (mi) | 25.78 | 25.78 | Paths!F13 |
| 50 | 2 Availability | P09 outage date | 29 March | 2026-03-29 10:12 | Tickets!F27 |
| 51 | 2 Availability | P09 outage (s) | 166 | 166 | Events!N20 |
| 52 | 2 Availability | P02 15 March UAS at AUS (s) | 212 | 212 | Diagnosis!B26 |
| 53 | 2 Availability | P02 15 March UAS at DAL (s) | 171 | 171 | Diagnosis!B27 |
| 54 | 2 Availability | P04 and P05 down (UTC) | 14:22:10 | 2026-02-24 14:22 | Tickets!F17 |
| 55 | 2 Availability | P04 and P05 restored (UTC) | 14:33:51 | 2026-02-24 14:33 | Tickets!G17 |
| 56 | 3 Error performance | Days with valid data | 89 | 89 | T4\_Errors!H7 |
| 57 | 3 Error performance | P02 SES at AUS | 206 | 206 | T4\_Errors!D7 |

… (55 more rows in the original file)

**Sheet: T1\_Availability**

| Table 1. Availability by path |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Path | Route | Gross UAS (s) | Excluded (s) | Net UAS (s) | Q1 avail. (%) | Rolling net UAS (s) | Rolling avail. (%) | Obj. (%) | Allowed UAS (s) | Result | Over (+) or under (-) allowance (s) |
| P01 | ATL-AUS | 182 | 118 | 64 | 99.9992 | 863 | 99.9973 | 99.995 | 1576.8 | Met | -713.8 |
| P02 | AUS-DAL | 336 | 124 | 212 | 99.9973 | 1168 | 99.9963 | 99.995 | 1576.8 | Met | -408.8 |
| P03 | DAL-CAR | 0 | 0 | 0 | 100 | 0 | 100 | 99.995 | 1576.8 | Met | -1576.8 |
| P04 | CAR-CAN | 702 | 0 | 702 | 99.991 | 820 | 99.9974 | 99.995 | 1576.8 | Met | -756.8 |
| P05 | CAN-CUM | 701 | 0 | 701 | 99.991 | 765 | 99.9976 | 99.995 | 1576.8 | Met | -811.8 |
| P06 | CUM-BUF | 0 | 0 | 0 | 100 | 41 | 99.9999 | 99.995 | 1576.8 | Met | -1535.8 |
| P07 | BUF-NOR | 41981 | 39565 | 2416 | 99.9689 | 3799 | 99.988 | 99.995 | 1576.8 | MISSED | 2222.2 |
| P08 | NOR-ATL | 222 | 112 | 110 | 99.9986 | 1000 | 99.9968 | 99.995 | 1576.8 | Met | -576.8 |
| P09 | ATL-MCD | 207 | 0 | 207 | 99.9973 | 822 | 99.9974 | 99.99 | 3153.6 | Met | -2331.6 |
| P10 | MCD-GRF | 5838 | 0 | 5838 | 99.9249 | 6180 | 99.9804 | 99.99 | 3153.6 | MISSED | 3026.4 |

**Sheet: T2\_ByQuarter**

| Table 2. Net UAS by quarter (s) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 2025 quarters typed from PRC-QPR-2025-Q4 Table 2. Q1 2025 has dropped out of the rolling period and is not used. Right-hand block looks ahead with no further outages. |   |   |   |   |   |   |   |   |   |
| Path | Q2 2025 | Q3 2025 | Q4 2025 | Q1 2026 | Total | If no more UAS: Q2 2026 report | Q3 2026 report | Q4 2026 report | Q1 2027 report |
| P01 | 351 | 448 | 0 | 64 | 863 | 512 | 64 | 64 | 0 |
| P02 | 402 | 516 | 38 | 212 | 1168 | 766 | 250 | 212 | 0 |
| P03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P04 | 0 | 118 | 0 | 702 | 820 | 820 | 702 | 702 | 0 |
| P05 | 0 | 64 | 0 | 701 | 765 | 765 | 701 | 701 | 0 |
| P06 | 41 | 0 | 0 | 0 | 41 | 0 | 0 | 0 | 0 |
| P07 | 588 | 731 | 64 | 2416 | 3799 | 3211 | 2480 | 2416 | 0 |
| P08 | 377 | 489 | 24 | 110 | 1000 | 623 | 134 | 110 | 0 |
| P09 | 96 | 312 | 207 | 207 | 822 | 726 | 414 | 207 | 0 |
| P10 | 0 | 0 | 342 | 5838 | 6180 | 6180 | 6180 | 5838 | 0 |
| P07 rolling UAS without the 12 Feb overrun (s) |   |   |   |   | 1519 |   |   |   |   |
| P10 rolling UAS without the 22 Mar outage (s) |   |   |   |   | 342 |   |   |   |   |

**Sheet: T3\_Cause**

| Table 3. Q1 net UAS by cause (s). Data for Figure 1 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Path | Equipment | Power | Rain fade | Multipath fade | Maint. overrun | Unresolved | Net | Check |
| P01 | 0 | 0 | 64 | 0 | 0 | 0 | 64 | OK |
| P02 | 0 | 0 | 212 | 0 | 0 | 0 | 212 | OK |
| P03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | OK |
| P04 | 0 | 702 | 0 | 0 | 0 | 0 | 702 | OK |
| P05 | 0 | 701 | 0 | 0 | 0 | 0 | 701 | OK |
| P06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | OK |
| P07 | 0 | 0 | 136 | 0 | 2280 | 0 | 2416 | OK |
| P08 | 0 | 0 | 110 | 0 | 0 | 0 | 110 | OK |
| P09 | 0 | 0 | 0 | 207 | 0 | 0 | 207 | OK |
| P10 | 5838 | 0 | 0 | 0 | 0 | 0 | 5838 | OK |
| Total | 5838 | 1403 | 522 | 207 | 2280 | 0 | 10250 |   |

**Sheet: Ring**

| Ring coincidence (PRC-ENG-014 3.7) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each pair of ticketed ring outages is compared. Overlap = earlier restore less later start, if positive. Ring UAS without a ticket (P07 10 Jan, P08 4 Mar) was on days with no other ring UAS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Path | Down (UTC) | Restored (UTC) | P01 21 Jan | P02 21 Jan | P08 21 Jan | P07 11 Feb | P07 12 Feb | P04 24 Feb | P05 24 Feb | P02 15 Mar | P01 15 Mar | P08 15 Mar | P07 15 Mar |
| NOC-26-0019 | P01 | 2026-01-21 05:22 | 2026-01-21 05:24 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NOC-26-0020 | P02 | 2026-01-21 06:11 | 2026-01-21 06:13 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NOC-26-0021 | P08 | 2026-01-21 07:03 | 2026-01-21 07:04 |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NOC-26-0041 | P07 | 2026-02-11 05:08 | 2026-02-11 10:21 |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NOC-26-0042 | P07 | 2026-02-12 05:14 | 2026-02-12 11:38 |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 |
| NOC-26-0055 | P04 | 2026-02-24 14:22 | 2026-02-24 14:33 |   |   |   |   |   |   | 701 | 0 | 0 | 0 | 0 |
| NOC-26-0055 | P05 | 2026-02-24 14:22 | 2026-02-24 14:33 |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |
| NOC-26-0071 | P02 | 2026-03-15 03:12 | 2026-03-15 03:15 |   |   |   |   |   |   |   |   | 0 | 0 | 0 |
| NOC-26-0072 | P01 | 2026-03-15 03:31 | 2026-03-15 03:32 |   |   |   |   |   |   |   |   |   | 0 | 0 |
| NOC-26-0073 | P08 | 2026-03-15 04:02 | 2026-03-15 04:03 |   |   |   |   |   |   |   |   |   |   | 0 |
| NOC-26-0074 | P07 | 2026-03-15 04:20 | 2026-03-15 04:21 |   |   |   |   |   |   |   |   |   |   |   |
| Overlapping pairs |   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Overlap (s) |   | 701 |   |   |   |   |   |   |   |   |   |   |   |   |
| Sites cut off |   | CAN: both its ring paths, P04 and P05, were down |   |   |   |   |   |   |   |   |   |   |   |   |
| Spur sites cut off (not a ring coincidence) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GRF, 22 Mar (s) |   | 5838 |   |   |   |   |   |   |   |   |   |   |   |   |
| MCD and GRF, 29 Mar (s) |   | 166 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: T4\_Errors**

| Table 4. Errored seconds by receiver |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SESR = SES / available seconds, over days with valid data (4.1). Available seconds = valid days x 86,400 less that receiver's own UAS. |   |   |   |   |   |   |   |   |   |
| Path | Receiver | ES | SES | SESR | Objective | Result | Valid days | Receiver UAS (s) | Available (s) |
| P01 | ATL | 77 | 34 | 0 | 0 | Met | 89 | 182 | 7689418 |
| P01 | AUS | 79 | 31 | 0 | 0 | Met | 89 | 177 | 7689423 |
| P02 | AUS | 517 | 206 | 0 | 0 | MISSED | 89 | 336 | 7689264 |
| P02 | DAL | 127 | 57 | 0 | 0 | Met | 89 | 295 | 7689305 |
| P03 | DAL | 41 | 0 | 0 | 0 | Met | 89 | 0 | 7689600 |
| P03 | CAR | 30 | 0 | 0 | 0 | Met | 89 | 0 | 7689600 |
| P04 | CAR | 39 | 3 | 0 | 0 | Met | 89 | 702 | 7688898 |
| P04 | CAN | 27 | 3 | 0 | 0 | Met | 89 | 701 | 7688899 |
| P05 | CAN | 36 | 3 | 0 | 0 | Met | 89 | 701 | 7688899 |
| P05 | CUM | 43 | 7 | 0 | 0 | Met | 89 | 701 | 7688899 |
| P06 | CUM | 31 | 0 | 0 | 0 | Met | 89 | 0 | 7689600 |
| P06 | BUF | 32 | 0 | 0 | 0 | Met | 89 | 0 | 7689600 |
| P07 | BUF | 126 | 68 | 0 | 0 | Met | 89 | 41981 | 7647619 |
| P07 | NOR | 134 | 59 | 0 | 0 | Met | 89 | 41966 | 7647634 |
| P08 | NOR | 110 | 47 | 0 | 0 | Met | 89 | 220 | 7689380 |
| P08 | ATL | 99 | 48 | 0 | 0 | Met | 89 | 214 | 7689386 |
| P09 | ATL | 132 | 73 | 0 | 0 | Met | 89 | 149 | 7689451 |
| P09 | MCD | 171 | 96 | 0 | 0 | Met | 89 | 207 | 7689393 |
| P10 | MCD | 55 | 20 | 0 | 0 | Met | 89 | 5838 | 7683762 |
| P10 | GRF | 41 | 6 | 0 | 0 | Met | 89 | 5836 | 7683764 |

**Sheet: T5\_RSL**

| Table 5. Receive level by receiver. Data for Figure 2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Medians of the daily averages, flagged days left out. Deviation and fade margin use the last 14 days (5.2). P07 is the period after the antenna change, against the new design. |   |   |   |   |   |   |   |   |   |
| Path | Receiver | Design RSL (dBm) | Q1 median (dBm) | Last 14 days (dBm) | Deviation (dB) | Threshold (dBm) | Fade margin (dB) | (a) deviation | (b) margin |
| P01 | ATL | -37.9 | -38 | -37.8 | 0.1 | -70.5 | 32.7 | - | - |
| P01 | AUS | -37.9 | -38.4 | -38.15 | -0.25 | -70.5 | 32.35 | - | - |
| P02 | AUS | -34.7 | -35.6 | -39.15 | -4.45 | -70.5 | 31.35 | Watch | - |
| P02 | DAL | -34.7 | -34.8 | -34.9 | -0.2 | -70.5 | 35.6 | - | - |
| P03 | DAL | -34.5 | -34.6 | -34.9 | -0.4 | -72 | 37.1 | - | - |
| P03 | CAR | -34.5 | -34.6 | -34.9 | -0.4 | -72 | 37.1 | - | - |
| P04 | CAR | -37.9 | -42 | -42.2 | -4.3 | -72 | 29.8 | Watch | Watch |
| P04 | CAN | -37.9 | -42.1 | -42.4 | -4.5 | -72 | 29.6 | Watch | Watch |
| P05 | CAN | -35.9 | -36.8 | -37.1 | -1.2 | -72 | 34.9 | - | - |
| P05 | CUM | -35.9 | -36.4 | -36.6 | -0.7 | -72 | 35.4 | - | - |
| P06 | CUM | -32.3 | -32.6 | -32.3 | 0 | -72 | 39.7 | - | - |
| P06 | BUF | -32.3 | -32.5 | -32.35 | -0.05 | -72 | 39.65 | - | - |
| P07 | BUF | -37.9 | -38.7 | -38.85 | -0.95 | -70.5 | 31.65 | - | - |
| P07 | NOR | -37.9 | -38.5 | -38.55 | -0.65 | -70.5 | 31.95 | - | - |
| P08 | NOR | -35.9 | -36 | -35.95 | -0.05 | -70.5 | 34.55 | - | - |
| P08 | ATL | -35.9 | -36.3 | -36.3 | -0.4 | -70.5 | 34.2 | - | - |
| P09 | ATL | -36.7 | -36.8 | -36.6 | 0.1 | -72 | 35.4 | - | - |
| P09 | MCD | -36.7 | -37.2 | -37.1 | -0.4 | -72 | 34.9 | - | - |
| P10 | MCD | -36.9 | -37.4 | -37.6 | -0.7 | -72 | 34.4 | - | - |
| P10 | GRF | -36.9 | -37.4 | -37.65 | -0.75 | -72 | 34.35 | - | - |
| Table 5a. P07 before and after the antenna change (5.3) |   |   |   |   |   |   |   |   |   |
| Receiver | Period | Days used | Design RSL (dBm) | Median (dBm) | Deviation (dB) | Threshold (dBm) | Fade margin (dB) |   |   |
| BUF | 1 Jan to 10 Feb | 41 | -42.8 | -43.6 | -0.8 | -70.5 | 26.9 |   |   |
| BUF | 13 Feb to 31 Mar | 46 | -37.9 | -38.7 | -0.8 | -70.5 | 31.8 |   |   |
| NOR | 1 Jan to 10 Feb | 41 | -42.8 | -43.3 | -0.5 | -70.5 | 27.2 |   |   |
| NOR | 13 Feb to 31 Mar | 46 | -37.9 | -38.5 | -0.6 | -70.5 | 32 |   |   |
| Measured gain BUF (dB) |   |   |   | 4.9 |   |   |   |   |   |
| Measured gain NOR (dB) |   |   |   | 4.8 |   |   |   |   |   |
| Design gain (dB) |   |   |   | 4.9 |   |   |   |   |   |

**Sheet: P07\_Design**

| P07 design RSL before and after the antenna change |   |   |   |
|---|---|---|---|
| Data sheet note 1: Tx power + gain A + gain B - free space loss - line loss A - line loss B - atmospheric absorption. A = BUF, B = NOR. |   |   |   |
| Item | Before (Rev F) | After (as left) | Source of the after value |
| Tx power, each end (dBm) | 25 | 23 | PRC-FS-022, 16 Feb 2026 |
| Gain BUF (dBi) | 40.4 | 43.7 | PRC-FS-022, 6 ft dish |
| Gain NOR (dBi) | 40.4 | 43.7 | PRC-FS-022, 6 ft dish |
| Line loss BUF (dB) | 2.7 | 2.5 | PRC-FS-022, swept |
| Line loss NOR (dB) | 2.9 | 2.8 | PRC-FS-022, swept |
| Atmospheric absorption (dB) | 0.53 | 0.53 | Unchanged, Rev F |
| Mean frequency (GHz) | 11.14 | 11.14 | Unchanged, Rev F |
| Length (mi) | 17.67 | 17.67 | Unchanged, Rev F |
| Free space loss (dB) | 142.462 | 142.462 | Data sheet note 2 |
| Design RSL, unrounded (dBm) | -42.7924 | -37.8924 |   |
| Design RSL (dBm) | -42.8 | -37.9 | For Rev G |
| Rx threshold (dBm) | -70.5 | -70.5 | Unchanged, Rev F |
| Design flat fade margin (dB) | 27.7 | 32.6 | For Rev G |
| Antenna size, each end (ft) | 4 | 6 | PRC-FS-022 |
| RSL at end of work, BUF (dBm) | -43.5 | -38.9 | PRC-FS-022, as found / as left |
| RSL at end of work, NOR (dBm) | -43.4 | -38.6 | PRC-FS-022, as found / as left |
| Check: before value equals Rev F | OK |   |   |

**Sheet: T6\_Outages**

| Table 6. Outages of 60 s or more |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ticket | Date (UTC) | Path | UAS (s) | Excluded (s) | Net (s) | Cause of net UAS |
| NOC-26-0019 | 2026-01-21 | P01 | 118 | 118 | 0 | Planned, excluded |
| NOC-26-0020 | 2026-01-21 | P02 | 124 | 124 | 0 | Planned, excluded |
| NOC-26-0021 | 2026-01-21 | P08 | 112 | 112 | 0 | Planned, excluded |
| NOC-26-0041 | 2026-02-11 | P07 | 18811 | 18811 | 0 | Planned, excluded |
| NOC-26-0042 | 2026-02-12 | P07 | 23034 | 20754 | 2280 | Maint. overrun |
| NOC-26-0055 | 2026-02-24 | P04 | 702 | 0 | 702 | Power |
| NOC-26-0055 | 2026-02-24 | P05 | 701 | 0 | 701 | Power |
| NOC-26-0071 | 2026-03-15 | P02 | 212 | 0 | 212 | Rain fade |
| NOC-26-0072 | 2026-03-15 | P01 | 64 | 0 | 64 | Rain fade |
| NOC-26-0073 | 2026-03-15 | P08 | 73 | 0 | 73 | Rain fade |
| NOC-26-0074 | 2026-03-15 | P07 | 88 | 0 | 88 | Rain fade |
| NOC-26-0080 | 2026-03-22 | P10 | 5838 | 0 | 5838 | Equipment |
| NOC-26-0087 | 2026-03-29 | P09 | 166 | 0 | 166 | Multipath fade |
| Shorter UAS, no ticket |   |   |   |   |   |   |
| none | 2026-01-10 | P07 | 48 | 0 | 48 | Rain fade |
| none | 2026-03-04 | P08 | 37 | 0 | 37 | Rain fade |
| none | 2026-03-19 | P09 | 41 | 0 | 41 | Multipath fade |
| Check: net total |   |   |   |   | OK |   |

**Sheet: T7\_Watch**

| Table 7. Watch list tests (PRC-ENG-014 6), all paths |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Path | Worst deviation (dB) | (a) worse than -3.0 | Lowest margin (dB) | (b) below 30.0 | Rolling avail. (%) | (c) missed | Highest SESR | (d) missed | On watch |
| P01 | -0.25 | - | 32.35 | - | 99.9973 | - | 0 | - | - |
| P02 | -4.45 | Yes | 31.35 | - | 99.9963 | - | 0 | Yes | WATCH |
| P03 | -0.4 | - | 37.1 | - | 100 | - | 0 | - | - |
| P04 | -4.5 | Yes | 29.6 | Yes | 99.9974 | - | 0 | - | WATCH |
| P05 | -1.2 | - | 34.9 | - | 99.9976 | - | 0 | - | - |
| P06 | -0.05 | - | 39.65 | - | 99.9999 | - | 0 | - | - |
| P07 | -0.95 | - | 31.65 | - | 99.988 | Yes | 0 | - | WATCH |
| P08 | -0.4 | - | 34.2 | - | 99.9968 | - | 0 | - | - |
| P09 | -0.4 | - | 34.9 | - | 99.9974 | - | 0 | - | - |
| P10 | -0.75 | - | 34.35 | - | 99.9804 | Yes | 0 | - | WATCH |
| Paths on watch |   |   |   |   |   |   |   |   | 4 |
| Paths that missed availability |   |   |   |   |   |   |   |   | 2 |
| Receivers that missed SESR |   |   |   |   |   |   |   |   | 1 |
| Receivers more than 3 dB below design |   |   |   |   |   |   |   |   | 3 |

**Sheet: Diagnosis**

| P02, P04 and P10: where the data put the fault |   |   |   |
|---|---|---|---|
| P02: transmitter at DAL is losing power | Value | Unit | How |
| DAL transmit power, median 1 Jan to 8 Feb | 25.1 | dBm | Steady period |
| DAL transmit power, 31 Mar | 20.2 | dBm |   |
| DAL transmit power lost by 31 Mar | 4.9 | dB |   |
| RSL received at AUS, median 1 Jan to 8 Feb | -34.8 | dBm |   |
| RSL received at AUS, 31 Mar | -39.7 | dBm |   |
| RSL lost at AUS by 31 Mar | 4.9 | dB | Same loss as the DAL transmitter |
| Correlation, DAL Tx power against AUS RSL, whole quarter | 0.9909 |   |   |
| RSL at DAL (other direction), median 1 Jan to 8 Feb | -34.8 | dBm |   |
| RSL at DAL, last 14 days | -34.9 | dBm | Unchanged, so dishes, lines and the AUS transmitter are good |
| P03 transmitter at DAL, lowest daily value in the quarter | 28 | dBm | Steady, so not DAL site power |
| Rate of DAL Tx power loss since 9 Feb | 0.0931 | dB/day | Straight-line fit |
| Slope of AUS RSL since 9 Feb | -0.0962 | dB/day |   |
| AUS RSL at which fade margin is 30 dB | -40.5 | dBm |   |
| Projected date AUS daily average reaches 30 dB margin | 2026-04-08 |   | Projection. Assumes the straight-line trend goes on. |
| SES at AUS on 11, 20, 25, 28 and 30 March | 90 | s |   |
| SES at DAL on the same five days | 0 | s |   |
| Highest of the five daily minimum RSLs at AUS | -71.9 | dBm |   |
| Lowest of the five daily minimum RSLs at AUS | -72.7 | dBm |   |
| Lowest RSL at DAL on the same five days | -43.8 | dBm | Rain fades both directions. These dips were one way. |
| SESR at AUS without those five days' SES | 0 |   |   |
| 15 March UAS at AUS | 212 | s |   |
| 15 March UAS at DAL | 171 | s |   |
| Difference | 41 | s |   |
| P04: step loss on 26 January, both directions | Value | Unit | How |
| RSL at CAR, median 1 to 25 Jan | -38 | dBm |   |
| RSL at CAR, median 27 Jan to 31 Mar | -42.2 | dBm |   |
| Step at CAR | -4.2 | dB |   |
| RSL at CAR, median 27 Jan to 9 Feb | -42.4 | dBm | First 14 days after the step |
| Change at CAR, first 14 days to last 14 days | 0.2 | dB | Has not moved again |
| Lowest daily Tx power at CAR | 27.9 | dBm | Both transmitters steady |
| Highest daily Tx power at CAR | 28.1 | dBm |   |
| Median Tx power at CAR | 28 | dBm |   |
| RSL at CAN, median 1 to 25 Jan | -38.3 | dBm |   |
| RSL at CAN, median 27 Jan to 31 Mar | -42.3 | dBm |   |
| Step at CAN | -4 | dB |   |
| RSL at CAN, median 27 Jan to 9 Feb | -42.5 | dBm | First 14 days after the step |
| Change at CAN, first 14 days to last 14 days | 0.1 | dB | Has not moved again |
| Lowest daily Tx power at CAN | 27.9 | dBm | Both transmitters steady |
| Highest daily Tx power at CAN | 28.1 | dBm |   |
| Median Tx power at CAN | 28 | dBm |   |
| P03 RSL at CAR: median after 26 Jan less median before | -0.1 | dB | Other path on the same tower did not step |
| P05 RSL at CAN: median after 26 Jan less median before | -0.2 | dB | Other path on the same tower did not step |
| Conclusion: equal loss both ways with steady transmitters is a passive fault common to both directions. Nothing in the NMS data separates the CAR end from the CAN end. |   |   |   |
| P10: since the new modem card | Value | Unit | How |
| SES at MCD, 23 to 31 March | 0 | s |   |
| SES at GRF, 23 to 31 March | 0 | s |   |
| P10 UAS, 23 to 31 March | 0 | s |   |
| 22 March outage in minutes | 97.3 | min |   |

… (12 more sheets in the original file: T8\_OpenItems, Events, Inputs, Paths, Tickets, Other\_Facts, Daily\_UAS, Daily\_RSL, Daily\_Tx, Daily\_RSLmin, Daily\_SES, NMS\_Data)
