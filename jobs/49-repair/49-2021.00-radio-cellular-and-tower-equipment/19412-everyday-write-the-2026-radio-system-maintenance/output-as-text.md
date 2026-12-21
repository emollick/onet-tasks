# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KEC\_2026\_PM\_report.docx

[Open the file](output/KEC_2026_PM_report.docx) · Word document, 849 KB

Two-way radio system, Kuyahoora Electric Cooperative, Inc.  
Prepared for Kenneth Huang, Operations Manager. Agreement KEC-2023-04, Exhibit B.  
Site visits April 7 to 15, 2026. Report date April 21, 2026.

#### 1. System condition

All eight radio stations are on the air, but the system is not in as good shape as last year. Dairy Hill needs repair, and the station that ties all the sites together is running below its normal power. We also found two transmitters operating outside federal rules or the Cooperative’s radio license. We corrected both before leaving the site and told Mr. Huang the same day.

[TABLE]

**What the Cooperative has to approve.** To leave time for the work, we ask for approval of items 1 to 4 by the April 28 board meeting. Items 1 and 2 are due 11 days after that meeting, so earlier approval would help.

|     | **Approve**                                                 | **Why**                                                                                                                                                               | **Approve by**     | **Work due by** |
|-----|-------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|-----------------|
| 1   | **New backup batteries, Dairy Hill**                        | They hold 61% of their rated charge; the limit is 80%. In the December ice storm they ran out after about 20 hours without utility power. The agreement calls for 24. | 04/28/2026         | 05/09/2026      |
| 2   | **Tower climb and cable repair, Dairy Hill**                | The cable fault is much worse than last year and can only be reached by climbing. If it gets worse, the east side could lose radio coverage.                          | 04/28/2026         | 05/09/2026      |
| 3   | **Repair or replace the power amplifier, Hasenclever Hill** | If this station fails, the sites can no longer talk to each other.                                                                                                    | 04/28/2026         | 05/14/2026      |
| 4   | **New lightning protector, Newport HQ**                     | Carried over from last year’s report. It protects the backup radio.                                                                                                   | 04/28/2026         | 05/15/2026      |
| 5   | **Budget for new batteries, Newport HQ**                    | Still within limits, but losing charge each year and likely to fall below the limit by the next visit.                                                                | In the next budget | 04/15/2027      |

**Time on the air.** Seven of the eight stations met the 99.5% target for the year to March 31. The Dairy Hill station for the east side did not: it was off the air 48 hours in two outages, a July lightning storm and the December ice storm, for 99.45%.

#### 2. Readings against limits

2025 figures are in parentheses. Bold figures on a tint are outside the limit. Where a station was adjusted or repaired, both the as-found and the as-left readings are shown. TX out and power into the line are from the field sheets. Duplexer loss, VSWR and ERP are calculated from them as Exhibit B sets out, with line loss and antenna gain from the log. R2’s true ERP will be below the 111 W shown, because the calculation uses the line loss measured when the line was sound.

| **Stn**     | **TX out W**      | **Set W** | **Into line W, fwd / refl** | **Duplexer loss dB** | **VSWR**        | **ERP W**    | **Licensed ERP W** |
|-------------|-------------------|-----------|-----------------------------|----------------------|-----------------|--------------|--------------------|
| R1          | 49.0 (49.5)       | 50        | 37.0 / 0.35                 | 1.22 (1.22)          | 1.22 (1.21)     | 117 (118)    | 125                |
| L1          | 19.6 (19.8)       | 20        | 19.6 / 0.10                 | n/a                  | 1.15 (1.15)     | 124 (125)    | 150                |
| R2          | 48.5 (49.0)       | 50        | 36.0 / 2.75                 | 1.29 (1.28)          | **1.76** (1.29) | 111 (113)    | 125                |
| L2          | 19.4 (19.6)       | 20        | 19.4 / 0.20                 | n/a                  | 1.23 (1.22)     | 120 (121)    | 150                |
| R3          | 49.5 (50.0)       | 50        | 36.5 / 0.30                 | 1.32 (1.32)          | 1.20 (1.18)     | 118 (119)    | 125                |
| H1 as found | **33.0** (38.5)   | 40        | 24.8 / 0.20                 | 1.24 (1.23)          | 1.20 (1.20)     | 146 (171)    | 200                |
| H1 as left  | **34.0**          | 40        | 25.5 / 0.20                 | 1.25                 | 1.19            | 150          | 200                |
| L4          | 9.8 (9.9)         | 10        | 9.8 / 0.05                  | n/a                  | 1.15 (1.15)     | 68 (68)      | 100                |
| B4 as found | **46.0** (30.0)   | 30        | 46.0 / 0.70                 | n/a                  | 1.28 (1.26)     | **73** (48)  | 60                 |
| B4 as left  | 30.0              | 30        | 30.0 / 0.45                 | n/a                  | 1.28            | 48           | 60                 |
| **Limit**   | within 10% of set |           |                             | 1.8 max              | 1.5:1 max       | licensed ERP |                    |

| **Stn**     | **Freq error Hz** | **Freq error ppm** | **Peak dev kHz** | **CTCSS dev Hz** | **12 dB SINAD µV** | **Run** |
|-------------|-------------------|--------------------|------------------|------------------|--------------------|---------|
| R1 as found | +38 (+30)         | +0.25 (+0.20)      | 2.38 (2.37)      | 420 (420)        | **0.57** (0.32)    | 2611    |
| R1 as left  | +36               | +0.23              | 2.38             | 420              | 0.33               | 2613    |
| L1          | -120 (-105)       | -0.26 (-0.23)      | 2.31 (2.31)      | 410 (410)        | 0.27 (0.26)        | 2612    |
| R2          | -52 (-41)         | -0.34 (-0.27)      | 2.35 (2.35)      | 430 (430)        | 0.35 (0.34)        | 2615    |
| L2          | +165 (+140)       | +0.36 (+0.31)      | 2.29 (2.29)      | 400 (400)        | 0.28 (0.28)        | 2616    |
| R3 as found | **-438** (-98)    | **-2.85** (-0.64)  | 2.41 (2.41)      | 440 (440)        | 0.34 (0.34)        | 2617    |
| R3 as left  | +12               | +0.08              | 2.40             | 440              | 0.34               | 2618    |
| H1          | -95 (-80)         | -0.21 (-0.18)      | 2.36 (2.36)      | 420 (420)        | 0.35 (0.35)        | 2620    |
| L4          | +210 (+175)       | +0.46 (+0.38)      | 2.33 (2.33)      | 410 (410)        | 0.28 (0.28)        | 2621    |
| B4          | +61 (+52)         | +0.39 (+0.33)      | 2.42 (2.42)      | 450 (450)        | 0.28 (0.27)        | 2623    |
| **Limit**   |                   | 1.0 ppm            | 2.0 to 2.5       | 350 to 500       | 0.40 max           |         |

Run is the number in the service monitor file. H1 and B4 were measured before and after their power was changed (runs 2619 and 2622), with the same results. R2 run 2614 was void, because a 40 dB pad was left in the line, and is not used. The FCC frequency limit is 2.5 ppm for the VHF stations (R1, R2, R3, B4) and 1.5 ppm for the UHF stations.

##### Adjusted or repaired on the visit

[TABLE]

##### Trend since 2023

These are the readings that failed this year or are moving toward a limit. Earlier years are as left. In 2024, B4 was also found off its set power, at 26.0 W, and was set back to 30.0 W.

| **Reading**                          | **Limit**     | **2023** | **2024** | **2025** | **2026 as found** | **2026 as left** |
|--------------------------------------|---------------|----------|----------|----------|-------------------|------------------|
| R2 return loss, dB (worse of TX, RX) | 14 min        | 21.8     | 20.9     | 17.3     | **10.2**          | no repair yet    |
| R2 VSWR                              | 1.5 max       | 1.18     | 1.18     | 1.29     | **1.76**          | **1.76**         |
| Dairy Hill battery capacity, %       | 80 min        | 84       | 83       | 81       | **61**            | no repair yet    |
| Dairy Hill standby, h                | 24 min        | 29.8     | 29.4     | 28.6     | **21.6**          | no repair yet    |
| H1 TX out, W                         | 36.0 min      | 40.0     | 39.5     | 38.5     | **33.0**          | **34.0**         |
| R3 frequency error, Hz               | 154 (1.0 ppm) | -41      | -62      | -98      | **-438**          | +12              |
| R3 frequency error, ppm              | 1.0           | -0.27    | -0.40    | -0.64    | **-2.85**         | +0.08            |
| R1 12 dB SINAD, µV                   | 0.40 max      | 0.31     | 0.32     | 0.32     | **0.57**          | 0.33             |
| B4 TX out, W                         | 27.0 to 33.0  | 30.0     | 30.0     | 30.0     | **46.0**          | 30.0             |
| Newport HQ battery capacity, %       | 80 min        | 94       | 90       | 86       | 82                | no work done     |

(picture: Six small charts of readings from 2023 to 2026 with the agreement limits: R2 return loss, battery capacity at Dairy Hill and Newport HQ, H1 output, R3 frequency error, R1 sensitivity and B4 output)

Red dashes are the agreement limits. Solid points are as found in 2026 and as left in earlier years. Open circles are 2026 as left.

#### 3. Antenna lines

| **Stn** | **Line**         | **Return loss at TX, dB** | **Return loss at RX, dB** | **Worse of the two, 2025** | **Fault**                                   | **Result** | **Traces** |
|---------|------------------|---------------------------|---------------------------|----------------------------|---------------------------------------------|------------|------------|
| R1      | LDF5-50A, 164 ft | 20.2                      | 18.9                      | 19.2                       | None                                        | Pass       | SM001, 002 |
| L1      | LDF4-50A, 104 ft | 22.1                      | 20.8                      | 21.1                       | None                                        | Pass       | SM003, 004 |
| R2      | LDF5-50A, 162 ft | **11.1**                  | **10.2**                  | 17.3                       | **98 ft from arrestor, at the 2014 splice** | **Fail**   | SM005, 006 |
| L2      | LDF4-50A, 112 ft | 19.4                      | 20.6                      | 19.8                       | None                                        | Pass       | SM007, 008 |
| R3      | LDF5-50A, 128 ft | 21.0                      | 19.8                      | 20.2                       | None                                        | Pass       | SM009, 010 |
| H1      | LDF5-50A, 134 ft | 20.6                      | 19.4                      | 19.7                       | None                                        | Pass       | SM011, 012 |
| L4      | LDF4-50A, 82 ft  | 22.5                      | 21.3                      | 21.6                       | None                                        | Pass       | SM013, 014 |
| B4      | LDF4-50A, 78 ft  | 18.3                      | 19.3                      | 18.7                       | None                                        | Pass       | SM015, 016 |

The limit is 14 dB at both frequencies. Figures are read off the sweep at each station’s TX and RX frequency, between the two nearest points.

**R2, Dairy Hill.** The worse of the two return loss readings was 20.9 dB in 2024 and 17.3 dB in 2025. It is now 10.2 dB. The distance-to-fault trace has a peak of -10.7 dB at 98 ft, nearly as high as the antenna itself (-8.6 dB at 162 ft). That is where the log puts the connector pair fitted after the 2014 ice damage. Last year there was only a small rise at that point. Changing the bottom jumper and trying the spare arrestor made no difference, so the fault is not at the bottom. Tape on this line looks lifted about two thirds of the way up, as seen from the ground. With scratchy audio reported in rain on March 17 and April 3, the likely cause is water in the splice. A climb is needed to confirm it.

The 98 ft is measured along the line from the arrestor, not height above ground. The line above the splice, and the antenna, should be swept again after the repair.

On the other seven lines the only rises are at the arrestor connection and at the antenna end.

#### 4. Standby power and grounding

| **Site**         | **Batteries installed** | **Rated Ah** | **Capacity**  | **Average load A** | **Standby h**   | **Required h** | **Ground ohms** | **Result** |
|------------------|-------------------------|--------------|---------------|--------------------|-----------------|----------------|-----------------|------------|
| Starr Hill       | 2022-10                 | 200          | 91% (94%)     | 5.48               | 33.2 (34.2)     | 24             | 4.2 (4.1)       | Pass       |
| Dairy Hill       | 2019-06                 | 200          | **61%** (81%) | 5.64               | **21.6** (28.6) | 24             | 8.2 (8.1)       | **Fail**   |
| Hasenclever Hill | 2020-09                 | 400          | 91% (93%)     | 8.60               | 42.3 (43.1)     | 8              | 3.1 (3.0)       | Pass       |
| Newport HQ       | 2021-05                 | 100          | 82% (86%)     | 4.92               | 16.7 (17.4)     | 8              | 2.2 (2.2)       | Pass       |

2025 figures are in parentheses. Limits are 80% of rated capacity and 10 ohms. Average load is 80% idle and 20% key-down current. Standby is rated Ah times measured capacity, divided by average load.

**Dairy Hill** fails on both capacity and standby time. The batteries were tested twice, with 61% both times, and two cases are bulged. The result fits what happened on December 28 and 29, when the site ran 20 hours 20 minutes on batteries before going off the air. The batteries are still in service, so the site does not have its 24 hours of standby until they are replaced.

**Newport HQ** has lost 4 points a year since 2023 and stands at 82%. At that rate it will be near 78% in April 2027, under the limit.

**Generators.** The one at Hasenclever Hill ran 30 minutes on site load at 121 V and 60.1 Hz. Oil and filter were changed at 412.6 hours. The building generator at Newport HQ is maintained by the Cooperative and ran on its Monday test on April 13.

**Grounding.** All four sites are inside the limit. Two lugs were retightened at Starr Hill. The field sheet has one ground reading there, 4.2 ohms, and does not say whether it was taken before or after.

#### 5. Work done at each site

**Starr Hill, April 7.** Found the N connector on the R1 duplexer RX port jumper finger tight, with the center pin green. Cut the cable back, fitted and torqued a new connector, and retested. Retightened two ground lugs. Cleaned R1 fans and filters. Swept both lines. Tested alarm contacts.

**Dairy Hill, April 9.** Replaced the bottom jumper on the R2 line and left the new one in. Tried the spare arrestor, saw no change, and put the original back. Tested the batteries twice. Cleaned R2 fans and filters. Swept both lines. Tested alarm contacts. Did not climb.

**Hasenclever Hill, April 14.** Warmed R3 up for 30 minutes and repeated the frequency reading, with the same result. Realigned the reference oscillator and told Mr. Huang by phone at 12:25. Aligned H1 PA power; exciter drive and supply voltage are normal. Fitted a new door seal and cleared a mouse nest. Serviced the generator. Cleaned R3 and H1. Swept both lines. Tested alarm contacts.

**Newport HQ, April 15.** Set B4 from high to low power and locked high power out in programming. We were told on site that a line crew switched it to high during the March wind storm. Told Mr. Huang in his office at 10:40. Checked both console positions. Tested the batteries. Cleaned the radios. Swept both lines. Tested alarm contacts. The B4 arrestor was not replaced, as there was none on the truck.

#### 6. Deficiencies and recommendations

P1 is outside FCC rules or the license, or a station off the air. P2 is outside an agreement limit, or a P3 carried over, and is due 30 days from the visit. P3 is inside the limits but likely to need work, and is due by the next annual PM.

##### Open

[TABLE]

##### Found and corrected on the visit

| **Item** | **Site, stn**        | **Finding**                                                                                  | **Priority** | **Corrected reading**                            | **Closed** |
|----------|----------------------|----------------------------------------------------------------------------------------------|--------------|--------------------------------------------------|------------|
| 26-01    | Starr Hill, R1       | 12 dB SINAD at 0.57 µV, limit 0.40. Loose, corroded connector on the duplexer RX port jumper | P2           | 0.33 µV after new connector                      | 04/07/2026 |
| 26-02    | Hasenclever Hill, R3 | Carrier 438 Hz low, -2.85 ppm. FCC limit 2.5 ppm                                             | P1           | +12 Hz, +0.08 ppm after realignment              | 04/14/2026 |
| 26-04    | Newport HQ, B4       | TX out 46.0 W and ERP 73 W. The license allows 35 W and 60 W                                 | P1           | 30.0 W and 48 W ERP after resetting to low power | 04/15/2026 |

**R3 frequency.** The error grew from -41 Hz in 2023 to -98 Hz in 2025, then jumped to -438 Hz this year. Realignment corrected the reading but not the age of the station, which was built in 2003. We recommend checking R3 again when we return to Hasenclever Hill for H1, not waiting for the 2027 PM. The muffled audio reported on some south trucks on March 24 may have come from this; please tell us if it continues.

#### 7. Items from the 2025 report

| **Item** | **Finding**                                                      | **Status**                                                           |
|----------|------------------------------------------------------------------|----------------------------------------------------------------------|
| 25-01    | Starr Hill line hangers loose at 40 ft, ice bridge clamp missing | Closed 08/19/2025. Three hangers and the clamp replaced, call 25-204 |
| 25-02    | Dairy Hill R2 return loss down 3.6 dB in a year                  | Open. Now outside the limit. Raised from P3 to P2, due 05/09/2026    |
| 25-03    | Hasenclever Hill shelter door seal torn                          | Closed 04/14/2026. New seal fitted                                   |
| 25-04    | Newport HQ B4 arrestor corroded                                  | Open. Raised from P3 to P2, due 05/15/2026                           |
| 25-05    | Dairy Hill batteries at 81% of rated                             | Open. Now outside the limit. Raised from P3 to P2, due 05/09/2026    |

#### 8. Service calls and availability

April 1, 2025 to March 31, 2026. There were 13 calls: 7 for stations, 5 for mobiles and portables and 1 for the console. Availability is hours in service divided by 8,760. All time out of service counts, planned or not.

| **Stn** | **Hours out of service** | **Availability** | **Target 99.5%** | **Outages (call no.)**                                                                                                |
|---------|--------------------------|------------------|------------------|-----------------------------------------------------------------------------------------------------------------------|
| R1      | 3.5                      | 99.96%           | Met              | 08/19/2025, planned, line hangers replaced: 3.5 h (25-204)                                                            |
| L1      | 8.5                      | 99.90%           | Met              | 02/09/2026, link radio supply failed: 8.5 h (26-019)                                                                  |
| R2      | 48.0                     | **99.45%**       | **Not met**      | 07/03/2025, breaker tripped in lightning: 16.5 h (25-171). 12/29/2025, ice storm, batteries ran down: 31.5 h (25-280) |
| L2      | 31.5                     | 99.64%           | Met              | 12/29/2025, same ice storm outage: 31.5 h (25-280)                                                                    |
| R3      | 0.0                      | 100.00%          | Met              | None                                                                                                                  |
| H1      | 6.25                     | 99.93%           | Met              | 10/14/2025, station controller locked up: 6.25 h (25-239)                                                             |
| L4      | 0.0                      | 100.00%          | Met              | None                                                                                                                  |
| B4      | 0.0                      | 100.00%          | Met              | None                                                                                                                  |

R2 missed the target, with 48.0 hours out against the 43.8 hours the target allows. In the December storm utility power was lost at 08:00 on the 28th, the batteries ran down at 04:20 on the 29th, and the road was closed until the 30th. New batteries would have shortened that outage but may not have prevented it.

Three calls with no outage were left for the PM visits. R2 scratchy on the east side in rain (26-038, March 17) was reported again on April 3 (26-049, after the period above) and is item 25-02. R3 muffled on some south trucks (26-041, March 24) is covered under item 26-02.

#### 9. Sign-off

|                              | **Name**                          | **Signature** | **Date** |
|------------------------------|-----------------------------------|---------------|----------|
| Prepared by                  | Dylan Owens                       |               |          |
| Approved by                  | Sharon Dunn, Service Manager      |               |          |
| Received for the Cooperative | Kenneth Huang, Operations Manager |               |          |

#### Appendix A. Sweep plots

Swept from the arrestor. Dates: R1 and L1 April 7, R2 and L2 April 9, R3 and H1 April 14, L4 and B4 April 15, 2026.

(picture: Return loss and distance-to-fault plots for R1, L1, R2 and L2. R2 is above the 14 dB limit line and shows a fault peak at 98 ft)

(picture: Return loss and distance-to-fault plots for R3, H1, L4 and B4. All pass)

## KEC\_PM\_log.xlsx

[Open the file](output/KEC_PM_log.xlsx) · Excel workbook, 23 KB

**Sheet: Stations**

| Kuyahoora Electric Cooperative: stations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Line loss is arrestor, jumpers and main line together, measured at commissioning. Line lengths are from the arrestor to the antenna connector. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stn | Site | Function | Radio | Serial | TX MHz | RX MHz | CTCSS Hz | Set power W | Duplexer | Main line | Line length ft | Line loss dB | Antenna | Gain dBd | Antenna height ft |
| R1 | Starr Hill | VHF repeater, north | Motorola SLR 5700 | 484TVK0917 | 153.47 | 158.16 | 107.2 | 50 | Telewave TPRD-1554 | LDF5-50A | 164 | 1 | DB224-E | 6 | 150 |
| L1 | Starr Hill | UHF link to hub | Motorola CM300d | 752TUR4406 | 456.137 | 451.137 | 131.8 | 20 | none | LDF4-50A | 104 | 2 | 6-el yagi, dir. Hasenclever | 10 | 90 |
| R2 | Dairy Hill | VHF repeater, east | Motorola SLR 5700 | 484TVK0922 | 153.545 | 158.19 | 114.8 | 50 | Telewave TPRD-1554 | LDF5-50A | 162 | 1.1 | DB224-E | 6 | 148 |
| L2 | Dairy Hill | UHF link to hub | Motorola CM300d | 752TUR4411 | 456.137 | 451.137 | 131.8 | 20 | none | LDF4-50A | 112 | 2.1 | 6-el yagi, dir. Hasenclever | 10 | 95 |
| R3 | Hasenclever Hill | VHF repeater, south | Motorola MTR2000 | 474CFM2238 | 153.59 | 158.235 | 123 | 50 | Telewave TPRD-1554 | LDF5-50A | 128 | 0.9 | DB224-E | 6 | 110 |
| H1 | Hasenclever Hill | UHF hub repeater | Motorola MTR2000 | 474CFP0651 | 451.137 | 456.137 | 131.8 | 40 | Telewave TPRD-4544 | LDF5-50A | 134 | 1.5 | DB420 | 9.2 | 118 |
| L4 | Newport HQ | UHF console link to hub | Motorola CM300d | 752TUR4419 | 456.137 | 451.137 | 131.8 | 10 | none | LDF4-50A | 82 | 1.6 | 6-el yagi, dir. Hasenclever | 10 | 60 |
| B4 | Newport HQ | VHF backup base on R3 | Motorola CM300d | 752TTS1873 | 158.235 | 153.59 | 123 | 30 | none | LDF4-50A | 78 | 1 | VHF omni, 3 dBd | 3 | 68 |

… (more columns in the original file)

**Sheet: Readings**

| PM readings, one row per station per year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings as left. Where something was adjusted or repaired, the as-found figure goes in Remarks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | Date | Tech | Stn | TX out W | Into line W | Reflected W | Duplexer loss dB | VSWR | ERP W | Freq error Hz | Freq error ppm | Peak dev kHz | CTCSS dev Hz | 12 dB SINAD uV | Return loss dB (worse of TX, RX) |
| 2023 | 2023-04-11 | EC | R1 | 50 | 38 | 0.3 | 1.1919 | 1.195 | 120.167 | 10 | 0.0652 | 2.36 | 420 | 0.31 | 20.1 |
| 2023 | 2023-04-11 | EC | L1 | 20 | 20 | 0.1 | n/a | 1.1522 | 126.192 | -60 | -0.1315 | 2.3 | 410 | 0.26 | 21.6 |
| 2023 | 2023-04-13 | EC | R2 | 50 | 37.5 | 0.25 | 1.2494 | 1.1778 | 115.886 | -18 | -0.1172 | 2.34 | 420 | 0.32 | 21.8 |
| 2023 | 2023-04-13 | EC | L2 | 20 | 20 | 0.2 | n/a | 1.2222 | 123.319 | 90 | 0.1973 | 2.3 | 400 | 0.27 | 20.4 |
| 2023 | 2023-04-18 | EC | R3 | 50 | 37 | 0.25 | 1.3077 | 1.1791 | 119.73 | -41 | -0.2669 | 2.4 | 440 | 0.32 | 20.8 |
| 2023 | 2023-04-18 | EC | H1 | 40 | 30.2 | 0.25 | 1.2205 | 1.2002 | 177.831 | -40 | -0.0887 | 2.35 | 420 | 0.33 | 19.4 |
| 2023 | 2023-04-19 | EC | L4 | 10 | 10 | 0.05 | n/a | 1.1522 | 69.1831 | 110 | 0.2412 | 2.32 | 410 | 0.27 | 22.3 |
| 2023 | 2023-04-19 | EC | B4 | 30 | 30 | 0.35 | n/a | 1.2422 | 47.5468 | 25 | 0.158 | 2.4 | 440 | 0.26 | 19.1 |
| 2024 | 2024-04-09 | EC | R1 | 49.5 | 37.5 | 0.3 | 1.2057 | 1.1965 | 118.585 | 20 | 0.1303 | 2.37 | 420 | 0.32 | 19.6 |
| 2024 | 2024-04-09 | EC | L1 | 19.8 | 19.8 | 0.1 | n/a | 1.153 | 124.93 | -85 | -0.1863 | 2.31 | 410 | 0.26 | 21.3 |
| 2024 | 2024-04-11 | EC | R2 | 49.5 | 37 | 0.25 | 1.264 | 1.1791 | 114.341 | -30 | -0.1954 | 2.35 | 430 | 0.32 | 20.9 |
| 2024 | 2024-04-11 | EC | L2 | 19.8 | 19.8 | 0.2 | n/a | 1.2235 | 122.086 | 120 | 0.2631 | 2.29 | 400 | 0.28 | 20 |
| 2024 | 2024-04-16 | EC | R3 | 50 | 37 | 0.25 | 1.3077 | 1.1791 | 119.73 | -62 | -0.4037 | 2.41 | 440 | 0.33 | 20.4 |
| 2024 | 2024-04-16 | EC | H1 | 39.5 | 29.8 | 0.25 | 1.2238 | 1.2017 | 175.475 | -60 | -0.133 | 2.36 | 420 | 0.34 | 19.1 |
| 2024 | 2024-04-17 | EC | L4 | 10 | 10 | 0.05 | n/a | 1.1522 | 69.1831 | 145 | 0.3179 | 2.33 | 410 | 0.28 | 22 |
| 2024 | 2024-04-17 | EC | B4 | 30 | 30 | 0.4 | n/a | 1.2611 | 47.5468 | 40 | 0.2528 | 2.41 | 450 | 0.27 | 18.9 |
| 2025 | 2025-04-08 | EC | R1 | 49.5 | 37.4 | 0.35 | 1.2173 | 1.2142 | 118.269 | 30 | 0.1955 | 2.37 | 420 | 0.32 | 19.2 |
| 2025 | 2025-04-08 | EC | L1 | 19.8 | 19.8 | 0.1 | n/a | 1.153 | 124.93 | -105 | -0.2302 | 2.31 | 410 | 0.26 | 21.1 |
| 2025 | 2025-04-10 | EC | R2 | 49 | 36.5 | 0.6 | 1.279 | 1.2941 | 112.796 | -41 | -0.267 | 2.35 | 430 | 0.34 | 17.3 |
| 2025 | 2025-04-10 | EC | L2 | 19.6 | 19.6 | 0.2 | n/a | 1.2247 | 120.853 | 140 | 0.3069 | 2.29 | 400 | 0.28 | 19.8 |
| 2025 | 2025-04-15 | EC | R3 | 50 | 36.9 | 0.25 | 1.3194 | 1.1794 | 119.406 | -98 | -0.6381 | 2.41 | 440 | 0.34 | 20.2 |
| 2025 | 2025-04-15 | EC | H1 | 38.5 | 29 | 0.25 | 1.2306 | 1.2047 | 170.765 | -80 | -0.1773 | 2.36 | 420 | 0.35 | 19.7 |
| 2025 | 2025-04-16 | EC | L4 | 9.9 | 9.9 | 0.05 | n/a | 1.153 | 68.4913 | 175 | 0.3837 | 2.33 | 410 | 0.28 | 21.6 |
| 2025 | 2025-04-16 | EC | B4 | 30 | 30 | 0.4 | n/a | 1.2611 | 47.5468 | 52 | 0.3286 | 2.42 | 450 | 0.27 | 18.7 |
| 2026 | 2026-04-07 | DO | R1 | 49 | 37 | 0.35 | 1.2199 | 1.2155 | 117.004 | 36 | 0.2346 | 2.38 | 420 | 0.33 | 18.9 |
| 2026 | 2026-04-07 | DO | L1 | 19.6 | 19.6 | 0.1 | n/a | 1.1538 | 123.668 | -120 | -0.2631 | 2.31 | 410 | 0.27 | 20.8 |
| 2026 | 2026-04-09 | TL | R2 | 48.5 | 36 | 2.75 | 1.2944 | 1.7639 | 111.251 | -52 | -0.3387 | 2.35 | 430 | 0.35 | 10.2 |
| 2026 | 2026-04-09 | TL | L2 | 19.4 | 19.4 | 0.2 | n/a | 1.226 | 119.619 | 165 | 0.3617 | 2.29 | 400 | 0.28 | 19.4 |
| 2026 | 2026-04-14 | DO | R3 | 49.5 | 36.5 | 0.3 | 1.3231 | 1.1994 | 118.112 | 12 | 0.0781 | 2.4 | 440 | 0.34 | 19.8 |
| 2026 | 2026-04-14 | TL | H1 | 34 | 25.5 | 0.2 | 1.2494 | 1.1943 | 150.155 | -95 | -0.2106 | 2.36 | 420 | 0.35 | 19.4 |
| 2026 | 2026-04-15 | TL | L4 | 9.8 | 9.8 | 0.05 | n/a | 1.1538 | 67.7994 | 210 | 0.4604 | 2.33 | 410 | 0.28 | 21.3 |
| 2026 | 2026-04-15 | TL | B4 | 30 | 30 | 0.45 | n/a | 1.2791 | 47.5468 | 61 | 0.3855 | 2.42 | 450 | 0.28 | 18.3 |

… (more columns in the original file)

**Sheet: Power and ground**

| Site power and grounding |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Capacity is from the 30 minute discharge test. Key-down is all transmitters at the site keyed together. |   |   |   |   |   |   |   |   |   |   |   |
| Year | Site | Batteries installed | Rated Ah | Capacity % | Idle A | Key-down A | Average A | Standby h | Float V | Ground ohms | Remarks |
| 2023 | Starr Hill | 2022-10 | 200 | 100 | 2.6 | 17.2 | 5.52 | 36.2319 | 13.62 | 3.9 |   |
| 2023 | Dairy Hill | 2019-06 | 200 | 84 | 2.7 | 17.4 | 5.64 | 29.7872 | 13.6 | 7.9 |   |
| 2023 | Hasenclever Hill | 2020-09 | 400 | 97 | 4.7 | 24.2 | 8.6 | 45.1163 | 13.65 | 2.9 |   |
| 2023 | Newport HQ | 2021-05 | 100 | 94 | 2.8 | 13 | 4.84 | 19.4215 | 13.58 | 2.1 |   |
| 2024 | Starr Hill | 2022-10 | 200 | 97 | 2.6 | 17 | 5.48 | 35.4015 | 13.61 | 4 |   |
| 2024 | Dairy Hill | 2019-06 | 200 | 83 | 2.7 | 17.4 | 5.64 | 29.4326 | 13.6 | 8 |   |
| 2024 | Hasenclever Hill | 2020-09 | 400 | 95 | 4.7 | 24 | 8.56 | 44.3925 | 13.64 | 3 |   |
| 2024 | Newport HQ | 2021-05 | 100 | 90 | 2.9 | 13 | 4.92 | 18.2927 | 13.58 | 2.1 |   |
| 2025 | Starr Hill | 2022-10 | 200 | 94 | 2.6 | 17.1 | 5.5 | 34.1818 | 13.62 | 4.1 |   |
| 2025 | Dairy Hill | 2019-06 | 200 | 81 | 2.7 | 17.5 | 5.66 | 28.6219 | 13.59 | 8.1 |   |
| 2025 | Hasenclever Hill | 2020-09 | 400 | 93 | 4.8 | 24 | 8.64 | 43.0556 | 13.64 | 3 |   |
| 2025 | Newport HQ | 2021-05 | 100 | 86 | 2.9 | 13.1 | 4.94 | 17.4089 | 13.57 | 2.2 |   |
| 2026 | Starr Hill | 2022-10 | 200 | 91 | 2.6 | 17 | 5.48 | 33.2117 | 13.61 | 4.2 |   |
| 2026 | Dairy Hill | 2019-06 | 200 | 61 | 2.7 | 17.4 | 5.64 | 21.6312 | 13.58 | 8.2 | Tested twice, 61% both times. Two cases bulged. Under 80% and under 24 h. Item 25-05 |
| 2026 | Hasenclever Hill | 2020-09 | 400 | 91 | 4.8 | 23.8 | 8.6 | 42.3256 | 13.64 | 3.1 |   |
| 2026 | Newport HQ | 2021-05 | 100 | 82 | 2.9 | 13 | 4.92 | 16.6667 | 13.57 | 2.2 | Down 4 points a year, limit 80%. Item 26-05 |

**Sheet: Service calls**

| Service calls for KEC since 1 April 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Entered by L. Collins from the call sheets. Out-of-service times are filled in only where a station was off the air. |   |   |   |   |   |   |
| Call no. | Reported | Stn or unit | Problem | Found and done | Out of service from | Back in service |
| 25-118 | 2025-04-22 09:15 | Truck 14 | Mobile will not key | Mic cord broken, replaced mic |   |   |
| 25-137 | 2025-05-13 13:40 | Portables | 2 portables, short battery life | Replaced 2 packs |   |   |
| 25-171 | 2025-07-03 17:25 | R2 | R2 dead after lightning | R2 DC breaker tripped. Reset, checked arrestor, ran 30 min | 2025-07-03 17:10 | 2025-07-04 09:40 |
| 25-196 | 2025-08-11 08:05 | Truck 22 | New bucket truck, install mobile | Installed and programmed |   |   |
| 25-204 | 2025-08-19 09:00 | R1 | Planned: replace line hangers at 40 ft (item 25-01) | 3 hangers and ice bridge clamp replaced. Station off for the climb | 2025-08-19 09:00 | 2025-08-19 12:30 |
| 25-239 | 2025-10-14 08:20 | H1 | No linking between sites | Station controller locked up. Cold start, firmware reloaded | 2025-10-14 08:15 | 2025-10-14 14:30 |
| 25-251 | 2025-11-04 10:30 | Truck 9 | Scratchy receive | Antenna base corroded, replaced NMO mount |   |   |
| 25-280 | 2025-12-29 05:10 | R2 and L2 | All of Dairy Hill off the air, ice storm | Utility power out from 08:00 on 12/28 and batteries ran down. Road closed until the 30th. Power back, both stations reset | 2025-12-29 04:20 | 2025-12-30 11:50 |
| 26-012 | 2026-01-20 14:15 | Console | No audio on north position | Desk speaker replaced |   |   |
| 26-019 | 2026-02-09 06:55 | L1 | Starr Hill not linking | Link radio supply failed, replaced | 2026-02-09 06:40 | 2026-02-09 15:10 |
| 26-027 | 2026-02-25 11:00 | Truck 31 | Mobile resets on crank | Added ignition sense relay |   |   |
| 26-038 | 2026-03-17 07:50 | R2 | Scratchy on east side when it rains | Listened from van in the dry, sounded OK. Look at it on the April PM |   |   |
| 26-041 | 2026-03-24 15:30 | R3 | Muffled on some trucks, south | Checked two trucks, both OK. Look at it on the April PM |   |   |
| 26-049 | 2026-04-03 10:20 | R2 | Scratchy on east side again, rain | Held for PM on 4/9 |   |   |

**Sheet: Open items**

| PM items |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One line per item. Status is Open or Closed. |   |   |   |   |   |   |   |   |   |
| Item | Raised | Site | Stn | Description | Priority | Due | Status | Closed | Notes |
| 24-01 | 2024-04-11 | Dairy Hill |   | Shelter exhaust fan seized | P2 | 2024-05-11 | Closed | 2024-05-02 | Fan replaced |
| 24-02 | 2024-04-17 | Newport HQ | L4 | Coax boot split at yagi | P3 | 2025-04-16 | Closed | 2024-09-10 | Re-sealed |
| 24-03 | 2024-04-17 | Newport HQ | B4 | Output found at 26.0 W against 30 W set | P2 | 2024-05-17 | Closed | 2024-04-17 | Set back on site |
| 25-01 | 2025-04-08 | Starr Hill | R1 | Line hangers loose at 40 ft and ice bridge clamp missing | P3 | 2026-04-08 | Closed | 2025-08-19 | Call 25-204 |
| 25-02 | 2025-04-10 | Dairy Hill | R2 | Return loss down 3.6 dB in a year, inside limit. DTF shows a small rise at 98 ft | P2 | 2026-05-09 | Open |   | 2026 PM 04/09/2026: 10.2 dB at RX, under 14 dB limit. Peak at 98 ft splice. Was P3, now P2. Climb and repair |
| 25-03 | 2025-04-15 | Hasenclever Hill |   | Shelter door seal torn, mice getting in | P3 | 2026-04-15 | Closed | 2026-04-14 | New seal fitted at 2026 PM, mouse nest cleared |
| 25-04 | 2025-04-16 | Newport HQ | B4 | Arrestor body corroded, 2009 original. Replace | P2 | 2026-05-15 | Open |   | Still open at 2026 PM 04/15/2026, none on truck. Was P3, now P2 |
| 25-05 | 2025-04-10 | Dairy Hill |   | Batteries at 81%, installed 2019. Plan replacement | P2 | 2026-05-09 | Open |   | 2026 PM 04/09/2026: 61% twice, 21.6 h standby, two cases bulged. Was P3, now P2. Replace |
| 26-01 | 2026-04-07 | Starr Hill | R1 | 12 dB SINAD found at 0.57 uV, limit 0.40. Loose N connector on duplexer RX port jumper | P2 | 2026-05-07 | Closed | 2026-04-07 | New connector on site, 0.33 uV after |
| 26-02 | 2026-04-14 | Hasenclever Hill | R3 | Carrier found 438 Hz low, -2.85 ppm. FCC limit 2.5 ppm | P1 | 2026-04-16 | Closed | 2026-04-14 | Ref osc realigned on site, +12 Hz after. K. Huang told same day. Check again on the 26-03 visit |
| 26-03 | 2026-04-14 | Hasenclever Hill | H1 | Output found at 33.0 W against 40 W set (limit 36.0 W). 34.0 W is all it makes after PA alignment | P2 | 2026-05-14 | Open |   | PA module needs bench work or replacement. No spare at the shop |
| 26-04 | 2026-04-15 | Newport HQ | B4 | Output found at 46.0 W, about 73 W ERP. License max 35 W and 60 W ERP | P1 | 2026-04-17 | Closed | 2026-04-15 | Set to 30.0 W on site, high power locked out. K. Huang told same day |
| 26-05 | 2026-04-15 | Newport HQ |   | Batteries at 82%, installed 2021, down 4 points a year. Plan replacement | P3 | 2027-04-15 | Open |   |   |
