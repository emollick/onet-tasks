# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SWGR-2\_Cover\_Memo.docx

[Open the file](output/SWGR-2_Cover_Memo.docx) · Word document, 40 KB

**Genesee Shore Water Authority**

**Memo: SWGR-2 breakers, Edgemere**

**To:** Roy McCoy, Electrical Maintenance Supervisor

**From:** Beatriz Ward, Lead E&I Technician

**Date:** May 14, 2026

**For forwarding to:** Amber Webb, Operations; Joan Robertson, P.E., Lakeshore (study 24-0317 Rev 1)

Five of the eleven lineup breakers are released. **On Saturday Amber can run P-1, P-5 and MCC-A.** Six are on hold.

**By noon May 22 I expect four pumps and MCC-A on SWGR-2, with MCC-B still on its rental generator.** That depends on three pump breakers getting short bench jobs early next week; we need two of the three. 52-MA and 52-B4 need an answer from Joan first. **Amber: tell the rental company by Wednesday the 20th that you are keeping MCC-B's unit into June.**

#### Where each breaker stands

| **Breaker** | **Feeds**  | **Status**         | **Why, what is left, and who does it**                                                                                                                                   |
|-------------|------------|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 52-MB       | Bus B main | **Released**       | The slow long-time delay was the test set reading high, not the breaker. Corrected, it is in limits. No new trip unit needed.                                            |
| 52-T        | Bus tie    | **Released**       | Inspected, cleaned and tested only. Full strip still due next outage. **Roy** to schedule.                                                                               |
| 52-A1       | P-1        | **Released**       | Nothing left.                                                                                                                                                            |
| 52-A3       | P-5        | **Released**       | Nothing left. New trip actuator fitted and retested.                                                                                                                     |
| 52-A4       | MCC-A      | **Released**       | C phase to ground reads 420 MΩ, lower than the rest but well above the usual 100 MΩ minimum. **E&I** to recheck next outage.                                             |
| 52-A2       | P-3        | **Hold**, bench    | Has an 800 A rating plug; the study calls for 600 A and the cable is good for 620 A. **Omar:** fit the 600 A plug now in stores, repeat trip tests.                      |
| 52-B1       | P-2        | **Hold**, bench    | New contacts were set by eye. Resistance is 69 to 73 µΩ; the other pump breakers are 23 to 29. **Omar:** set contact wipe with the gauge, recheck resistance and timing. |
| 52-B2       | P-4        | **Hold**, bench    | C-phase current sensor was changed after the primary test, so it is unproven. **Omar:** check its polarity and bolt torque, repeat primary tests on C.                   |
| 52-B3       | P-6        | **Hold**, bench    | Instantaneous trips at 5,115 to 5,198 A corrected; low limit is 5,400. **Omar:** retest. If still low it stays out while we find the cause. Not needed for four pumps.   |
| 52-MA       | Bus A main | **Hold**, Joan     | Now has 3200 A sensors, so ground fault is set at 1,280 A. **Joan:** item 1 below. **Omar** then resets the dial and retests ground fault.                               |
| 52-B4       | MCC-B      | **Hold**, Joan     | The spare is a KD-08, not the KD-08H in the study. It cannot carry the available fault through the short-time delay. **Joan:** item 2 below.                             |
| 52-B4 (old) | None       | **Out of service** | Cracked frame and crossbar. Red tag, rack 6. **Roy** to decide on repair: \$11,240, 14 weeks (Kessling, May 1).                                                          |

#### Saturday, May 16

Rack in these five and no others. **Go by serial number:** the held breakers also carry finished bench tags and sit in the same two bays.

| **Breaker** | **Cell** | **Serial**   | **Shop bay** | **Saturday position**              |
|-------------|----------|--------------|--------------|------------------------------------|
| 52-MB       | 5A       | K32-96-40118 | 2            | Closed, feeds both buses from TX-B |
| 52-T        | 3A       | K32-96-40121 | 1            | Closed                             |
| 52-A1       | 1B       | K08-96-21166 | 1            | P-1, run as needed                 |
| 52-A3       | 2A       | K08-96-21170 | 1            | P-5, run as needed                 |
| 52-A4       | 2B       | K8H-96-30552 | 1            | Closed, feeds MCC-A                |

- Load is 1,264 A. 52-MB is set at 2,400 A and TX-B is good for 2,406 A. One main with the tie closed is Case 3 in the study.

- 52-MA stays out. TX-A is live, so treat the line side of cell 1A as energized.

- Isolate the rental generator from MCC-A before 52-A4 closes, and keep it on site. Until 52-MA is back, everything on SWGR-2 depends on one transformer.

#### By noon Friday, May 22

Pumps: P-1 and P-5, plus any two of P-3, P-2 and P-4. Omar is back Monday the 18th. The retests are about half a day on the test set, going by the shot log. I plan to release them by Wednesday the 20th and will tell Amber that day if any fails.

| **Mains in service**                                 | **What SWGR-2 can carry**                                                                                                                                                                           | **Load**                       |
|------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|
| 52-MB only, tie closed                               | Four pumps and MCC-A. **Do not add MCC-B with four pumps running:** that makes 2,508 A, over both the main setting and the transformer limit. With both MCCs on, three pumps is the most (2,031 A). | 2,218 A on TX-B                |
| 52-MA and 52-MB, tie open (needs Joan's OK on 52-MA) | Four pumps, MCC-A, and MCC-B if 52-B4 is also released.                                                                                                                                             | 1,741 A at most on either side |

- **MCC-A's generator:** if 52-MA is not released by Wednesday, I would keep this one into June too. Four pumps and MCC-A would be at 92% of one transformer with no backup. Once 52-MA is in, it can go back.

- **MCC-B's generator:** it can go back once 52-MA is in service and there is a released breaker in the 52-B4 cell. Repairing the old breaker would take until late August if ordered now.

#### What I need from Joan, by noon Tuesday the 19th if possible

1.  **52-MA, sensors and ground fault.** The 3000 A sensors are discontinued; it now has 3200 A with the same 3000 A plug. Phase settings are unchanged. GFPU at 0.40 went from 1,200 to 1,280 A, over the 1,200 A maximum in NEC 230.95 for a service disconnect. I propose 0.35, which is 1,120 A, with GFD left at 0.4 s. The tie is at 900 A, 0.3 s. Please approve the sensors and this dial, or give us another. With a yes by Tuesday we can retest and release it Wednesday.

2.  **52-B4, breaker type.** KD-08 short-time rating is 30 kA; your Case 3 is 46.8 kA, and INST is OFF. The KD-08H was 50 kA. Is there an INST dial you would accept on the KD-08 until we have a KD-08H? Its interrupting rating is 50 kA. I know that gives up selectivity with the MCC-B branch breakers. If yes, we set it and test it before release. If no, it stays out.

The five breakers going in Saturday match your table for type, sensors, plug and dials. Nothing else in the lineup departs from your table once 52-A2 has its 600 A plug back. If 52-B3 retests low, I will come to you before any dial changes.

#### Test set correction

Our primary injection set, HC-1, came off the forks April 30. The cal lab found its high range reading 8.7% high (certificate 26-04417); the low range and timer were good. High-range shots from May 1 to 6 are corrected on the records by dividing by 1.087. Our daily probe checks show the same offset from May 1 on and none before. The correction clears 52-MB and fails 52-B3; no other pass or fail changes. HC-1 is repaired and back.

## SWGR-2\_FM-417\_Overhaul\_Records.docx

[Open the file](output/SWGR-2_FM-417_Overhaul_Records.docx) · Word document, 48 KB

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-01           | **Station**           | Edgemere High Service Station |
|-----------------------|----------------------|-----------------------|-------------------------------|
| **Tag**               | 52-MA                | **Gear / cubicle**    | SWGR-2 / 1A                   |
| **Make / type**       | Kessling KD-32       | **Serial no.**        | K32-96-40117                  |
| **Trip unit, serial** | KT-5, KT5-118204     | **Feeds**             | Bus A main, from TX-A         |
| **Sensor S, A**       | 3,200 (study: 3,000) | **Rating plug In, A** | 3,000                         |

**2. Work**

[TABLE]

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits**        |
|--------------|----------|---------------------|----------------------------|-------------------|
| **LTPU**     | 0.80     | 2,400 A             | 2,500 / 2,440 / 2,490 A    | 2,160 to 2,640 A  |
| **LTD**      | 12       | 48 s at 7,200 A     | 47.1 / 46.6 / 47.9 s       | 40.8 to 55.2 s    |
| **STPU**     | 4        | 9,600 A             | 9,690 / 9,740 / 9,650 A    | 8,640 to 10,560 A |
| **STD**      | 0.4      | 0.4 s, I²t OUT      | 0.422 / 0.413 / 0.415 s    | 0.36 to 0.46 s    |
| **INST**     | OFF      | None                | Not applicable, OFF        | —                 |
| **GFPU**     | 0.40     | 1,280 A             | 1,268 / 1,274 / 1,262 A    | 1,152 to 1,408 A  |
| **GFD**      | 0.4      | 0.4 s, I²t OUT      | 0.414 / 0.417 / 0.418 s    | 0.36 to 0.46 s    |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 10 / 11 / 10 (as found 14 / 12 / 13) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 1,850 (C-A closed)                   | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 38 / 62 / 37 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☐ Released for service ☒ Not released |
|------------|---------------------------------------|

The equipment above was disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. ~~It is released for service in the cubicle named.~~ *It is not released. See section 5.*

| **Lead E&I Technician**    |     | **Date** |     |
|----------------------------|-----|----------|-----|
| **Received by Operations** |     | **Date** |     |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-02       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-MB            | **Gear / cubicle**    | SWGR-2 / 5A                   |
| **Make / type**       | Kessling KD-32   | **Serial no.**        | K32-96-40118                  |
| **Trip unit, serial** | KT-5, KT5-118207 | **Feeds**             | Bus B main, from TX-B         |
| **Sensor S, A**       | 3,000            | **Rating plug In, A** | 3,000                         |

**2. Work**

[TABLE]

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits**                  |
|--------------|----------|---------------------|----------------------------|-----------------------------|
| **LTPU**     | 0.80     | 2,400 A             | 2,440 / 2,450 / 2,480 A    | 2,160 to 2,640 A            |
| **LTD**      | 12       | 48 s at 7,200 A     | 58.6 / 57.9 / 59.4 s       | 48.2 to 65.2 s at 6,624 A\* |
| **STPU**     | 4        | 9,600 A             | 9,586 / 9,641 / 9,531 A\*  | 8,640 to 10,560 A           |
| **STD**      | 0.4      | 0.4 s, I²t OUT      | 0.428 / 0.427 / 0.410 s    | 0.36 to 0.46 s              |
| **INST**     | OFF      | None                | Not applicable, OFF        | —                           |
| **GFPU**     | 0.40     | 1,200 A             | 1,183 / 1,190 / 1,179 A    | 1,080 to 1,320 A            |
| **GFD**      | 0.4      | 0.4 s, I²t OUT      | 0.413 / 0.410 / 0.408 s    | 0.36 to 0.46 s              |

**4. Other tests as left**

| **Test**                              | **Result**                              | **Set used**     |
|---------------------------------------|-----------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 11 / 10 / 10 (as found 13 / 15 / 13)    | DL-2             |
| **Insulation resistance, lowest, MΩ** | 1,850 (A-B closed, C line to load open) | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 33 / 60 / 34 (limits 50 / 80 / 50)      | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☒ Released for service ☐ Not released |
|------------|---------------------------------------|

The equipment above was disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. It is released for service in the cubicle named.

| **Lead E&I Technician**    | Beatriz Ward | **Date** | 5/14/2026 |
|----------------------------|--------------|----------|-----------|
| **Received by Operations** |              | **Date** |           |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-03       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-T             | **Gear / cubicle**    | SWGR-2 / 3A                   |
| **Make / type**       | Kessling KD-32   | **Serial no.**        | K32-96-40121                  |
| **Trip unit, serial** | KT-5, KT5-118209 | **Feeds**             | Bus tie                       |
| **Sensor S, A**       | 3,000            | **Rating plug In, A** | 3,000                         |

**2. Work**

| **Class**                        | ☐ Overhaul ☐ Repair ☒ Inspect / service ☐ Replacement ☐ Removed from service                                                                                                                                                                                                                                                                                      |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Work done**                    | Inspected, cleaned and tested only, 4/23 to 4/28 (O. Ray). NOT overhauled. Arc chutes off and inspected, good. Outside vacuumed and wiped down. KG-2 at points reachable without a strip. Contacts viewed through the chute opening, OK. Contact wipe checked, not set: A .112, B .115, C .111 in (limits .110 to .130). Cell fit good. 41 operations since 2014. |
| **Parts fitted (part no., qty)** | KG-2 grease, part tube                                                                                                                                                                                                                                                                                                                                            |

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits**       |
|--------------|----------|---------------------|----------------------------|------------------|
| **LTPU**     | 0.70     | 2,100 A             | 2,140 / 2,170 / 2,140 A    | 1,890 to 2,310 A |
| **LTD**      | 8        | 32 s at 6,300 A     | 31.4 / 31.0 / 31.8 s       | 27.2 to 36.8 s   |
| **STPU**     | 4        | 8,400 A             | 8,310 / 8,270 / 8,360 A    | 7,560 to 9,240 A |
| **STD**      | 0.3      | 0.3 s, I²t OUT      | 0.310 / 0.312 / 0.310 s    | 0.27 to 0.36 s   |
| **INST**     | OFF      | None                | Not applicable, OFF        | —                |
| **GFPU**     | 0.30     | 900 A               | 878 / 904 / 877 A          | 810 to 990 A     |
| **GFD**      | 0.3      | 0.3 s, I²t OUT      | 0.306 / 0.324 / 0.319 s    | 0.27 to 0.36 s   |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 12 / 11 / 12 (as found 13 / 12 / 14) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 1,850 (B line to load open)          | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 37 / 61 / 38 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☒ Released for service ☐ Not released |
|------------|---------------------------------------|

The equipment above was ~~disassembled, cleaned, inspected, repaired as necessary, reassembled~~ *cleaned outside, inspected without a strip, lubricated where reachable* and tested. The results recorded here are correct. It is released for service in the cubicle named.

| **Lead E&I Technician**    | Beatriz Ward | **Date** | 5/14/2026 |
|----------------------------|--------------|----------|-----------|
| **Received by Operations** |              | **Date** |           |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-04       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-A1            | **Gear / cubicle**    | SWGR-2 / 1B                   |
| **Make / type**       | Kessling KD-08   | **Serial no.**        | K08-96-21166                  |
| **Trip unit, serial** | KT-5, KT5-117730 | **Feeds**             | Pump P-1                      |
| **Sensor S, A**       | 800              | **Rating plug In, A** | 600                           |

**2. Work**

[TABLE]

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits**       |
|--------------|----------|---------------------|----------------------------|------------------|
| **LTPU**     | 1.00     | 600 A               | 610 / 630 / 610 A          | 540 to 660 A     |
| **LTD**      | 8        | 32 s at 1,800 A     | 31.6 / 32.6 / 33.0 s       | 27.2 to 36.8 s   |
| **STPU**     | 6        | 3,600 A             | 3,620 / 3,600 / 3,590 A    | 3,240 to 3,960 A |
| **STD**      | 0.2      | 0.2 s, I²t OUT      | 0.208 / 0.217 / 0.222 s    | 0.17 to 0.25 s   |
| **INST**     | 10       | 6,000 A             | 5,640 / 5,590 / 5,670 A    | 5,400 to 6,600 A |
| **GFPU**     | 0.30     | 240 A               | 246 / 239 / 233 A          | 216 to 264 A     |
| **GFD**      | 0.1      | 0.1 s, I²t OUT      | 0.117 / 0.112 / 0.120 s    | 0.08 to 0.15 s   |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 25 / 27 / 24 (as found 31 / 29 / 33) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 1,850 (C-ground closed)              | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 32 / 59 / 36 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☒ Released for service ☐ Not released |
|------------|---------------------------------------|

The equipment above was disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. It is released for service in the cubicle named.

| **Lead E&I Technician**    | Beatriz Ward | **Date** | 5/14/2026 |
|----------------------------|--------------|----------|-----------|
| **Received by Operations** |              | **Date** |           |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-05       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-A2            | **Gear / cubicle**    | SWGR-2 / 1C                   |
| **Make / type**       | Kessling KD-08   | **Serial no.**        | K08-96-21167                  |
| **Trip unit, serial** | KT-5, KT5-117731 | **Feeds**             | Pump P-3                      |
| **Sensor S, A**       | 800              | **Rating plug In, A** | 800 (study: 600)              |

**2. Work**

[TABLE]

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits**       |
|--------------|----------|---------------------|----------------------------|------------------|
| **LTPU**     | 1.00     | 800 A               | 810 / 830 / 820 A          | 720 to 880 A     |
| **LTD**      | 8        | 32 s at 2,400 A     | 33.2 / 32.6 / 32.5 s       | 27.2 to 36.8 s   |
| **STPU**     | 6        | 4,800 A             | 4,820 / 4,810 / 4,810 A    | 4,320 to 5,280 A |
| **STD**      | 0.2      | 0.2 s, I²t OUT      | 0.225 / 0.218 / 0.214 s    | 0.17 to 0.25 s   |
| **INST**     | 10       | 8,000 A             | 7,746 / 7,829 / 7,783 A\*  | 7,200 to 8,800 A |
| **GFPU**     | 0.30     | 240 A               | 235 / 245 / 244 A          | 216 to 264 A     |
| **GFD**      | 0.1      | 0.1 s, I²t OUT      | 0.113 / 0.124 / 0.115 s    | 0.08 to 0.15 s   |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 24 / 23 / 26 (as found 28 / 30 / 27) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 1,850 (B line to load open)          | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 36 / 61 / 35 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☐ Released for service ☒ Not released |
|------------|---------------------------------------|

The equipment above was disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. ~~It is released for service in the cubicle named.~~ *It is not released. See section 5.*

| **Lead E&I Technician**    |     | **Date** |     |
|----------------------------|-----|----------|-----|
| **Received by Operations** |     | **Date** |     |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-06       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-A3            | **Gear / cubicle**    | SWGR-2 / 2A                   |
| **Make / type**       | Kessling KD-08   | **Serial no.**        | K08-96-21170                  |
| **Trip unit, serial** | KT-5, KT5-117734 | **Feeds**             | Pump P-5                      |
| **Sensor S, A**       | 800              | **Rating plug In, A** | 600                           |

**2. Work**

[TABLE]

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits**       |
|--------------|----------|---------------------|----------------------------|------------------|
| **LTPU**     | 1.00     | 600 A               | 600 / 630 / 610 A          | 540 to 660 A     |
| **LTD**      | 8        | 32 s at 1,800 A     | 32.4 / 32.5 / 30.4 s       | 27.2 to 36.8 s   |
| **STPU**     | 6        | 3,600 A             | 3,700 / 3,710 / 3,590 A    | 3,240 to 3,960 A |
| **STD**      | 0.2      | 0.2 s, I²t OUT      | 0.205 / 0.228 / 0.225 s    | 0.17 to 0.25 s   |
| **INST**     | 10       | 6,000 A             | 5,869 / 5,833 / 5,906 A\*  | 5,400 to 6,600 A |
| **GFPU**     | 0.30     | 240 A               | 241 / 242 / 244 A          | 216 to 264 A     |
| **GFD**      | 0.1      | 0.1 s, I²t OUT      | 0.119 / 0.122 / 0.111 s    | 0.08 to 0.15 s   |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 26 / 28 / 25 (as found 35 / 30 / 29) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 1,850 (B-ground closed)              | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 39 / 67 / 37 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☒ Released for service ☐ Not released |
|------------|---------------------------------------|

The equipment above was disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. It is released for service in the cubicle named.

| **Lead E&I Technician**    | Beatriz Ward | **Date** | 5/14/2026 |
|----------------------------|--------------|----------|-----------|
| **Received by Operations** |              | **Date** |           |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-07       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-A4            | **Gear / cubicle**    | SWGR-2 / 2B                   |
| **Make / type**       | Kessling KD-08H  | **Serial no.**        | K8H-96-30552                  |
| **Trip unit, serial** | KT-5, KT5-117748 | **Feeds**             | MCC-A                         |
| **Sensor S, A**       | 800              | **Rating plug In, A** | 800                           |

**2. Work**

[TABLE]

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits**       |
|--------------|----------|---------------------|----------------------------|------------------|
| **LTPU**     | 0.80     | 640 A               | 650 / 660 / 670 A          | 576 to 704 A     |
| **LTD**      | 8        | 32 s at 1,920 A     | 33.5 / 32.3 / 32.4 s       | 27.2 to 36.8 s   |
| **STPU**     | 5        | 3,200 A             | 3,220 / 3,230 / 3,290 A    | 2,880 to 3,520 A |
| **STD**      | 0.2      | 0.2 s, I²t OUT      | 0.209 / 0.217 / 0.213 s    | 0.17 to 0.25 s   |
| **INST**     | OFF      | None                | Not applicable, OFF        | —                |
| **GFPU**     | 0.40     | 320 A               | 313 / 328 / 324 A          | 288 to 352 A     |
| **GFD**      | 0.2      | 0.2 s, I²t OUT      | 0.217 / 0.217 / 0.207 s    | 0.17 to 0.25 s   |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 24 / 25 / 27 (as found 30 / 29 / 34) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 420 (C-ground closed)                | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 38 / 61 / 40 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☒ Released for service ☐ Not released |
|------------|---------------------------------------|

The equipment above was disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. It is released for service in the cubicle named.

| **Lead E&I Technician**    | Beatriz Ward | **Date** | 5/14/2026 |
|----------------------------|--------------|----------|-----------|
| **Received by Operations** |              | **Date** |           |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-08       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-B1            | **Gear / cubicle**    | SWGR-2 / 4A                   |
| **Make / type**       | Kessling KD-08   | **Serial no.**        | K08-96-21172                  |
| **Trip unit, serial** | KT-5, KT5-117736 | **Feeds**             | Pump P-2                      |
| **Sensor S, A**       | 800              | **Rating plug In, A** | 600                           |

**2. Work**

[TABLE]

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits**       |
|--------------|----------|---------------------|----------------------------|------------------|
| **LTPU**     | 1.00     | 600 A               | 600 / 620 / 620 A          | 540 to 660 A     |
| **LTD**      | 8        | 32 s at 1,800 A     | 33.2 / 31.4 / 32.7 s       | 27.2 to 36.8 s   |
| **STPU**     | 6        | 3,600 A             | 3,610 / 3,710 / 3,630 A    | 3,240 to 3,960 A |
| **STD**      | 0.2      | 0.2 s, I²t OUT      | 0.209 / 0.210 / 0.225 s    | 0.17 to 0.25 s   |
| **INST**     | 10       | 6,000 A             | 5,713 / 5,667 / 5,759 A\*  | 5,400 to 6,600 A |
| **GFPU**     | 0.30     | 240 A               | 241 / 244 / 244 A          | 216 to 264 A     |
| **GFD**      | 0.1      | 0.1 s, I²t OUT      | 0.115 / 0.116 / 0.110 s    | 0.08 to 0.15 s   |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 71 / 69 / 73 (as found 29 / 27 / 31) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 2,100 (B line to load open)          | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 31 / 58 / 41 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☐ Released for service ☒ Not released |
|------------|---------------------------------------|

The equipment above was disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. ~~It is released for service in the cubicle named.~~ *It is not released. See section 5.*

| **Lead E&I Technician**    |     | **Date** |     |
|----------------------------|-----|----------|-----|
| **Received by Operations** |     | **Date** |     |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-09       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-B2            | **Gear / cubicle**    | SWGR-2 / 4B                   |
| **Make / type**       | Kessling KD-08   | **Serial no.**        | K08-96-21173                  |
| **Trip unit, serial** | KT-5, KT5-117737 | **Feeds**             | Pump P-4                      |
| **Sensor S, A**       | 800              | **Rating plug In, A** | 600                           |

**2. Work**

[TABLE]

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C**                    | **Limits**       |
|--------------|----------|---------------------|-----------------------------------------------|------------------|
| **LTPU**     | 1.00     | 600 A               | 610 / 620 A / C: new sensor, not tested       | 540 to 660 A     |
| **LTD**      | 8        | 32 s at 1,800 A     | 30.4 / 32.0 s / C: new sensor, not tested     | 27.2 to 36.8 s   |
| **STPU**     | 6        | 3,600 A             | 3,670 / 3,640 A / C: new sensor, not tested   | 3,240 to 3,960 A |
| **STD**      | 0.2      | 0.2 s, I²t OUT      | 0.228 / 0.224 s / C: new sensor, not tested   | 0.17 to 0.25 s   |
| **INST**     | 10       | 6,000 A             | 5,961 / 5,998 A\* / C: new sensor, not tested | 5,400 to 6,600 A |
| **GFPU**     | 0.30     | 240 A               | 234 / 243 A / C: new sensor, not tested       | 216 to 264 A     |
| **GFD**      | 0.1      | 0.1 s, I²t OUT      | 0.111 / 0.124 s / C: new sensor, not tested   | 0.08 to 0.15 s   |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 26 / 25 / 29 (as found 33 / 30 / 29) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 1,850 (B line to load open)          | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 36 / 65 / 36 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☐ Released for service ☒ Not released |
|------------|---------------------------------------|

The equipment above was disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. ~~It is released for service in the cubicle named.~~ *It is not released. See section 5.*

| **Lead E&I Technician**    |     | **Date** |     |
|----------------------------|-----|----------|-----|
| **Received by Operations** |     | **Date** |     |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-10       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-B3            | **Gear / cubicle**    | SWGR-2 / 5B                   |
| **Make / type**       | Kessling KD-08   | **Serial no.**        | K08-96-21175                  |
| **Trip unit, serial** | KT-5, KT5-117739 | **Feeds**             | Pump P-6                      |
| **Sensor S, A**       | 800              | **Rating plug In, A** | 600                           |

**2. Work**

[TABLE]

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C**          | **Limits**       |
|--------------|----------|---------------------|-------------------------------------|------------------|
| **LTPU**     | 1.00     | 600 A               | 610 / 620 / 620 A                   | 540 to 660 A     |
| **LTD**      | 8        | 32 s at 1,800 A     | 31.6 / 32.5 / 31.8 s                | 27.2 to 36.8 s   |
| **STPU**     | 6        | 3,600 A             | 3,620 / 3,650 / 3,610 A             | 3,240 to 3,960 A |
| **STD**      | 0.2      | 0.2 s, I²t OUT      | 0.222 / 0.214 / 0.211 s             | 0.17 to 0.25 s   |
| **INST**     | 10       | 6,000 A             | 5,161 / 5,115 / 5,198 A\* FAIL, low | 5,400 to 6,600 A |
| **GFPU**     | 0.30     | 240 A               | 242 / 247 / 246 A                   | 216 to 264 A     |
| **GFD**      | 0.1      | 0.1 s, I²t OUT      | 0.110 / 0.114 / 0.116 s             | 0.08 to 0.15 s   |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 27 / 24 / 26 (as found 30 / 36 / 31) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 1,850 (B-ground closed)              | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 32 / 60 / 35 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☐ Released for service ☒ Not released |
|------------|---------------------------------------|

The equipment above was disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. ~~It is released for service in the cubicle named.~~ *It is not released. See section 5.*

| **Lead E&I Technician**    |     | **Date** |     |
|----------------------------|-----|----------|-----|
| **Received by Operations** |     | **Date** |     |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-11       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-B4            | **Gear / cubicle**    | SWGR-2 / 5C                   |
| **Make / type**       | Kessling KD-08   | **Serial no.**        | K08-02-26641                  |
| **Trip unit, serial** | KT-5, KT5-131092 | **Feeds**             | MCC-B                         |
| **Sensor S, A**       | 800              | **Rating plug In, A** | 800                           |

**2. Work**

| **Class**                        | ☐ Overhaul ☐ Repair ☐ Inspect / service ☒ Replacement ☐ Removed from service                                                                                                                                                                                                                                                               |
|----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Work done**                    | Spare from stores, bought 2002, never in service. Replaces KD-08H s/n K8H-96-30553. Prepared 5/4 to 5/8 (O. Ray), not a rebuild. Arc chutes off and inspected, like new. Cover off, mechanism exercised, OK. Cleaned and relubed with KG-2. Contacts show no wear. Contact wipe A .118, B .117, C .120 in. Racks into 5C in all positions. |
| **Parts fitted (part no., qty)** | KD-08 breaker, spare, s/n K08-02-26641, 1; KG-2 grease, part tube                                                                                                                                                                                                                                                                          |

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits**       |
|--------------|----------|---------------------|----------------------------|------------------|
| **LTPU**     | 0.80     | 640 A               | 660 / 650 / 660 A          | 576 to 704 A     |
| **LTD**      | 8        | 32 s at 1,920 A     | 32.8 / 32.9 / 33.0 s       | 27.2 to 36.8 s   |
| **STPU**     | 5        | 3,200 A             | 3,260 / 3,210 / 3,250 A    | 2,880 to 3,520 A |
| **STD**      | 0.2      | 0.2 s, I²t OUT      | 0.213 / 0.229 / 0.222 s    | 0.17 to 0.25 s   |
| **INST**     | OFF      | None                | Not applicable, OFF        | —                |
| **GFPU**     | 0.40     | 320 A               | 315 / 324 / 322 A          | 288 to 352 A     |
| **GFD**      | 0.2      | 0.2 s, I²t OUT      | 0.224 / 0.214 / 0.223 s    | 0.17 to 0.25 s   |

**4. Other tests as left**

| **Test**                              | **Result**                           | **Set used**     |
|---------------------------------------|--------------------------------------|------------------|
| **Contact resistance, µΩ, A / B / C** | 29 / 28 / 31 (as found 34 / 33 / 37) | DL-2             |
| **Insulation resistance, lowest, MΩ** | 1,850 (C-A closed, A-ground closed)  | MG-4, 1,000 V DC |
| **Open / close / trip actuator, ms**  | 37 / 58 / 40 (limits 50 / 80 / 50)   | BT-1             |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☐ Released for service ☒ Not released |
|------------|---------------------------------------|

The equipment above was ~~disassembled,~~ cleaned, inspected, ~~repaired as necessary, reassembled~~ *lubricated* and tested. The results recorded here are correct. ~~It is released for service in the cubicle named.~~ *It is a spare from stores, not rebuilt. It is not released. See section 5.*

| **Lead E&I Technician**    |     | **Date** |     |
|----------------------------|-----|----------|-----|
| **Received by Operations** |     | **Date** |     |

**Genesee Shore Water Authority**

**Equipment Overhaul Record**

FM-417 Rev C. One record per piece of equipment. Use the work order number, with suffix, as the record number.

**1. Equipment**

| **Record no.**        | 26-1187-12       | **Station**           | Edgemere High Service Station |
|-----------------------|------------------|-----------------------|-------------------------------|
| **Tag**               | 52-B4 (old)      | **Gear / cubicle**    | SWGR-2 / 5C (removed)         |
| **Make / type**       | Kessling KD-08H  | **Serial no.**        | K8H-96-30553                  |
| **Trip unit, serial** | KT-5, KT5-117749 | **Feeds**             | MCC-B (removed)               |
| **Sensor S, A**       | 800              | **Rating plug In, A** | 800                           |

**2. Work**

| **Class**                        | ☐ Overhaul ☐ Repair ☐ Inspect / service ☐ Replacement ☒ Removed from service                                                                                                                 |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Work done**                    | As-found tests 4/17, arc chutes off 4/29, mechanism strip started 4/30 (O. Ray). Stopped there when the frame crack was found. Not cleaned, repaired, reassembled or tested. Red tagged 5/4. |
| **Parts fitted (part no., qty)** | None                                                                                                                                                                                         |

**3. Settings as left, and trip tests**

| **Function** | **Dial** | **Setting, A or s** | **Test result, A / B / C** | **Limits** |
|--------------|----------|---------------------|----------------------------|------------|
| **LTPU**     | —        | —                   | Not tested                 | —          |
| **LTD**      | —        | —                   | Not tested                 | —          |
| **STPU**     | —        | —                   | Not tested                 | —          |
| **STD**      | —        | —                   | Not tested                 | —          |
| **INST**     | —        | —                   | Not tested                 | —          |
| **GFPU**     | —        | —                   | Not tested                 | —          |
| **GFD**      | —        | —                   | Not tested                 | —          |

**4. Other tests as left**

| **Test**                              | **Result**                                       | **Set used** |
|---------------------------------------|--------------------------------------------------|--------------|
| **Contact resistance, µΩ, A / B / C** | Not tested as left (as found 4/17: 32 / 30 / 35) | DL-2         |
| **Insulation resistance, lowest, MΩ** | Not tested                                       | —            |
| **Open / close / trip actuator, ms**  | Not tested                                       | —            |

**5. Remarks and limitations**

[TABLE]

**6. Release**

| **Status** | ☐ Released for service ☒ Not released |
|------------|---------------------------------------|

The equipment above was ~~disassembled, cleaned, inspected, repaired as necessary, reassembled and tested. The results recorded here are correct. It is released for service in the cubicle named.~~ *partly disassembled and inspected. It was not cleaned, repaired, reassembled or tested as left. It is removed from service.*

| **Lead E&I Technician**    |     | **Date** |     |
|----------------------------|-----|----------|-----|
| **Received by Operations** |     | **Date** |     |
