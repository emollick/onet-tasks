# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DB-PM-118-F1\_RevA\_Halden\_ES-300\_Maintenance\_Record.docx

[Open the file](output/DB-PM-118-F1_RevA_Halden_ES-300_Maintenance_Record.docx) · Word document, 43 KB

| **Customer:** Shelby Oaks Surgery Partners                                             |                 | **Center:**                                                   | **Room:**       |
|----------------------------------------------------------------------------------------|-----------------|---------------------------------------------------------------|-----------------|
| **Asset tag:**                                                                         | **Serial no.:** | **Work order no.:**                                           | **Visit date:** |
| **7.2.5 Software version shown:** \_\_\_\_\_\_\_\_\_\_ **7.2.6** ☐ 2.x ☐ 3.0 and later |                 | **Reason:** ☐ Annual ☐ Repair ☐ Cover removed ☐ Drop or spill |                 |

**As found** is the first valid reading at this visit. **As left** is the reading after a failed item was put right at this visit (procedure section 9.3). Leave As left blank when nothing was changed. Write readings as numbers; “OK” is not a reading. Mark checks P (pass) or F (fail). Write N/A on the line for the other software version.

| **7.1.1 Test equipment used**     |                     |               |               |                     |
|-----------------------------------|---------------------|---------------|---------------|---------------------|
| **Type**                          | **Make**            | **Model**     | **Asset no.** | **Calibration due** |
| Electrosurgical analyzer          | Kestrel Instruments | RFA-5000      |               |                     |
| Electrical safety analyzer        | Kestrel Instruments | SafeCheck 620 |               |                     |
| Resistance box                    | Dunmore             | RB-7          |               |                     |
| Sound level meter                 | Ardley              | SL-30         |               |                     |
| Digital multimeter (battery only) | Norbury             | DM-87         |               |                     |

| **Before service: settings, software and battery** |                                |                             |                                 |
|----------------------------------------------------|--------------------------------|-----------------------------|---------------------------------|
| **7.2.2 Volume position:**                         | **7.2.7 Bipolar (mode, W):**   | **Cut (mode, W):**          | **Coag (mode, W):**             |
| **7.2.7 Customer presets (name, mode, W):**        |                                |                             |                                 |
|                                                    |                                |                             |                                 |
|                                                    |                                |                             |                                 |
| **7.2.8 Error code:**                              | **7.2.10 Battery label date:** | **7.2.11 Label + 5 years:** | **Battery due now?** ☐ Yes ☐ No |

| **Checks (P or F)** |                                                  |              |             |     |          |                                                      |              |             |
|---------------------|--------------------------------------------------|--------------|-------------|-----|----------|------------------------------------------------------|--------------|-------------|
| **Step**            | **Check**                                        | **As found** | **As left** |     | **Step** | **Check**                                            | **As found** | **As left** |
| 7.1.6               | Not involved in an injury (note a drop or spill) |              |             |     | 7.4.8    | Test plugs hold firmly in all four sockets           |              |             |
| 7.3.6               | Battery 320-2032 fitted (N/A if not due)         |              |             |     | 7.4.9    | Footswitches, cables and sockets sound               |              |             |
| 7.3.7               | New battery label fitted (N/A if not due)        |              |             |     | 7.4.11   | New intake filter 410-0312 fitted                    |              |             |
| 7.3.8               | Cover screws at 1.2 N·m (N/A if not due)         |              |             |     | 7.4.12   | Cleaned and dried 5 minutes                          |              |             |
| 7.3.10              | Clock set, presets entered (N/A if not due)      |              |             |     | 7.5.2    | Self-test: segments, 2 tones, version, red, no error |              |             |
| 7.4.2               | Enclosure, feet, handle, windows, labels sound   |              |             |     | 7.5.4, 5 | Mode keys light, displays follow                     |              |             |
| 7.4.3               | Serial number and WARNING label readable         |              |             |     | 7.5.6    | PadGuard green with TC-311 joined                    |              |             |
| 7.4.4               | Mains cord sound, plug hospital grade            |              |             |     | 7.5.9    | ACTIVE 1 hand switch, cut and coag                   |              |             |
| 7.4.5               | Both fuses T8 A, 250 V                           |              |             |     | 7.5.12   | ACTIVE 2 footswitch, cut and coag                    |              |             |
| 7.4.7               | Output and return sockets sound                  |              |             |     | 7.5.15   | Bipolar footswitch                                   |              |             |

| **Internal voltage, blocked output, tones and PadGuard** |                                                    |                                       |                  |              |             |
|----------------------------------------------------------|----------------------------------------------------|---------------------------------------|------------------|--------------|-------------|
| **Step**                                                 | **Measurement**                                    | **Setting and load**                  | **Limits**       | **As found** | **As left** |
| 7.3.3                                                    | TP1 to TP2, cover off (N/A if battery not due)     | Mains off 5 minutes                   | **max 29 V DC**  |              |             |
| 7.5.10                                                   | Cut and coag buttons together                      | 10 W, 300 Ω                           | **max 0 W**      |              |             |
| 7.6.5                                                    | Activation tone, 1 m                               | Minimum volume, Pure Cut 10 W, 300 Ω  | **min 40 dBA**   |              |             |
| 7.6.6                                                    | Alarm tone, 1 m                                    | Minimum volume, return cord unplugged | **min 65 dBA**   |              |             |
| 7.6.9                                                    | Alarm tone, 1 m (same as line above)               | Maximum volume, return cord unplugged | **min 65 dBA**   |              |             |
| 7.7.5                                                    | PadGuard absolute high, **software 2.x**           | Start 120 Ω                           | **130 to 140 Ω** |              |             |
| 7.7.5                                                    | PadGuard absolute high, **software 3.0 and later** | Start 110 Ω                           | **115 to 125 Ω** |              |             |
| 7.7.6                                                    | Output blocked during alarm                        | Pure Cut 50 W, 300 Ω                  | **max 0 W**      |              |             |
| 7.7.9                                                    | PadGuard absolute low                              | Start 10 Ω                            | **4 to 6 Ω**     |              |             |
| 7.7.12                                                   | PadGuard rise, **software 2.x**                    | 60 Ω baseline                         | **80 to 88 Ω**   |              |             |
| 7.7.12                                                   | PadGuard rise, **software 3.0 and later**          | 60 Ω baseline                         | **74 to 82 Ω**   |              |             |
| 7.7.15                                                   | PadGuard single-foil                               | Start 5 Ω                             | **17 to 23 Ω**   |              |             |

| **Asset tag:** | **Serial no.:** | **Work order no.:** | **Visit date:** |
|----------------|-----------------|---------------------|-----------------|

| **Output power** |                  |             |          |                    |              |             |     | **Load regulation**                               |                                  |                 |              |             |
|------------------|------------------|-------------|----------|--------------------|--------------|-------------|-----|---------------------------------------------------|----------------------------------|-----------------|--------------|-------------|
| **Step**         | **Mode**         | **Setting** | **Load** | **Limits**         | **As found** | **As left** |     | **Step**                                          | **Setting and condition**        | **Limits**      | **As found** | **As left** |
| 7.8.4 a          | Pure Cut         | 10 W        | 300 Ω    | **5 to 15 W**      |              |             |     | 7.9.3 a                                           | Pure Cut 100 W, 100 Ω            | **80 to 120 W** |              |             |
| 7.8.4 b          | Pure Cut         | 50 W        | 300 Ω    | **42.5 to 57.5 W** |              |             |     | 7.9.3 b                                           | Pure Cut 100 W, 500 Ω            | **80 to 120 W** |              |             |
| 7.8.4 c          | Pure Cut         | 100 W       | 300 Ω    | **85 to 115 W**    |              |             |     | 7.9.3 c                                           | Pure Cut 100 W, 1000 Ω           | **80 to 120 W** |              |             |
| 7.8.4 d          | Pure Cut         | 200 W       | 300 Ω    | **170 to 230 W**   |              |             |     | 7.9.3 d                                           | Pure Cut 100 W, 2000 Ω           | **80 to 120 W** |              |             |
| 7.8.4 e          | Pure Cut         | 300 W       | 300 Ω    | **255 to 345 W**   |              |             |     | **High-frequency leakage, 200 Ω to ground**       |                                  |                 |              |             |
| 7.8.4 f          | Blend            | 50 W        | 300 Ω    | **42.5 to 57.5 W** |              |             |     | **Step**                                          | **Setting and condition**        | **Limits**      | **As found** | **As left** |
| 7.8.4 g          | Blend            | 100 W       | 300 Ω    | **85 to 115 W**    |              |             |     | 7.10.6                                            | Return, Pure Cut 300 W           | **max 150 mA**  |              |             |
| 7.8.4 h          | Blend            | 200 W       | 300 Ω    | **170 to 230 W**   |              |             |     | 7.10.7                                            | Return, Spray 120 W (3.0+: 80 W) | **max 150 mA**  |              |             |
| 7.8.4 i          | Contact Coag     | 10 W        | 500 Ω    | **5 to 15 W**      |              |             |     | 7.10.9                                            | Active, Pure Cut 300 W           | **max 150 mA**  |              |             |
| 7.8.4 j          | Contact Coag     | 30 W        | 500 Ω    | **25 to 35 W**     |              |             |     | 7.10.10                                           | Active, Spray 120 W (3.0+: 80 W) | **max 150 mA**  |              |             |
| 7.8.4 k          | Contact Coag     | 60 W        | 500 Ω    | **51 to 69 W**     |              |             |     | 7.10.12                                           | Bipolar pole 1, 70 W             | **max 59 mA**   |              |             |
| 7.8.4 l          | Contact Coag     | 120 W       | 500 Ω    | **102 to 138 W**   |              |             |     | 7.10.14                                           | Bipolar pole 2, 70 W             | **max 59 mA**   |              |             |
| 7.8.4 m          | Fulgurate        | 30 W        | 500 Ω    | **25 to 35 W**     |              |             |     | **Ground resistance and enclosure touch current** |                                  |                 |              |             |
| 7.8.4 n          | Fulgurate        | 60 W        | 500 Ω    | **51 to 69 W**     |              |             |     | **Step**                                          | **Setting and condition**        | **Limits**      | **As found** | **As left** |
| 7.8.4 o          | Fulgurate        | 120 W       | 500 Ω    | **102 to 138 W**   |              |             |     | 7.11.4                                            | Ground pin to ground stud        | **max 0.2 Ω**   |              |             |
| 7.8.4 p          | Spray            | 30 W        | 500 Ω    | **25 to 35 W**     |              |             |     | 7.11.6 a                                          | Ground intact, normal            | **max 100 µA**  |              |             |
| 7.8.4 q          | Spray            | 60 W        | 500 Ω    | **51 to 69 W**     |              |             |     | 7.11.6 b                                          | Ground intact, reversed          | **max 100 µA**  |              |             |
| 7.8.4 r          | Spray **(2.x)**  | 120 W       | 500 Ω    | **102 to 138 W**   |              |             |     | 7.11.6 c                                          | Ground open, normal              | **max 300 µA**  |              |             |
| 7.8.4 s          | Spray **(3.0+)** | 80 W        | 500 Ω    | **68 to 92 W**     |              |             |     | 7.11.6 d                                          | Ground open, reversed            | **max 300 µA**  |              |             |
| 7.8.6 t          | Bipolar Standard | 5 W         | 100 Ω    | **2 to 8 W**       |              |             |     | **Parts fitted (tick)**                           |                                  |                 |              |             |
| 7.8.6 u          | Bipolar Standard | 10 W        | 100 Ω    | **7 to 13 W**      |              |             |     | 7.4.11 ☐ Filter 410-0312 7.3.6 ☐ Battery 320-2032 |                                  |                 |              |             |
| 7.8.6 v          | Bipolar Standard | 30 W        | 100 Ω    | **25.5 to 34.5 W** |              |             |     | 9.3 ☐ Fuses 215-0080 ☐ Mains cord ☐ Footswitch    |                                  |                 |              |             |
| 7.8.6 w          | Bipolar Standard | 70 W        | 100 Ω    | **59.5 to 80.5 W** |              |             |     | Other:                                            |                                  |                 |              |             |

| **Patient leakage. Generator on, not activated. One applied part at a time** |                                  |               |              |             |              |             |              |             |                     |             |
|------------------------------------------------------------------------------|----------------------------------|---------------|--------------|-------------|--------------|-------------|--------------|-------------|---------------------|-------------|
| **Step**                                                                     | **Condition**                    | **Limits**    | **ACTIVE 1** |             | **ACTIVE 2** |             | **RETURN**   |             | **BIPOLAR, joined** |             |
|                                                                              |                                  |               | **As found** | **As left** | **As found** | **As left** | **As found** | **As left** | **As found**        | **As left** |
| 7.11.8 a                                                                     | Ground intact, normal polarity   | **max 10 µA** |              |             |              |             |              |             |                     |             |
| 7.11.8 b                                                                     | Ground intact, reversed polarity | **max 10 µA** |              |             |              |             |              |             |                     |             |
| 7.11.8 c                                                                     | Ground open, normal polarity     | **max 50 µA** |              |             |              |             |              |             |                     |             |
| 7.11.8 d                                                                     | Ground open, reversed polarity   | **max 50 µA** |              |             |              |             |              |             |                     |             |
| 7.11.10 a                                                                    | Mains on applied part, normal    | **max 50 µA** |              |             |              |             |              |             |                     |             |
| 7.11.10 b                                                                    | Mains on applied part, reversed  | **max 50 µA** |              |             |              |             |              |             |                     |             |

| **Remarks (rejected readings and setup errors, defects, steps not tested):** |
|------------------------------------------------------------------------------|
|                                                                              |
|                                                                              |

| **Result**                                                  |     |                                                                          |           |
|-------------------------------------------------------------|-----|--------------------------------------------------------------------------|-----------|
| **7.12.1, 2** ☐ No error code ☐ Presets and volume restored |     | **7.12.4 Service label fitted. Next due (mm/yyyy):**                     |           |
| **7.12.5 Result as found:** ☐ **PASS** ☐ **FAIL**           |     | **9.3 Result as left, if repaired at this visit:** ☐ **PASS** ☐ **FAIL** |           |
| **Technician (print):**                                     |     | **Signature:**                                                           | **Date:** |

[TABLE]

## DB-PM-118\_RevA\_Halden\_ES-300\_Preventive\_Maintenance.docx

[Open the file](output/DB-PM-118_RevA_Halden_ES-300_Preventive_Maintenance.docx) · Word document, 298 KB

**DB-PM-118 Preventive Maintenance: Halden ES-300 Electrosurgical Generator**

| **Document no.**                     | DB-PM-118                                                                                    |
|--------------------------------------|----------------------------------------------------------------------------------------------|
| **Title**                            | Preventive Maintenance: Halden ES-300 Electrosurgical Generator                              |
| **Revision / status**                | A / DRAFT                                                                                    |
| **Effective date**                   |                                                                                              |
| **Customer**                         | Shelby Oaks Surgery Partners                                                                 |
| **Prepared by**                      | Otis Whitfield                                                                               |
| **Approved: Manager, Field Service** | Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| **Approved: Document Control**       | Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| **Approved: Customer**               | Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

#### 1 Purpose

This procedure is the annual preventive maintenance of the Halden ES-300 electrosurgical generator. It shows, with recorded readings, that each generator is within its limits and safe to return to use.

#### 2 Scope and interval

2.1 **Units.** Halden ES-300 generators with software 2.0 or later: the fourteen units of Shelby Oaks Surgery Partners in Table 1. For these units it replaces the generic procedure DB-PM-041.

2.2 **Interval.** Every 12 months.

2.3 **Outside the interval.** Do the whole procedure after any repair, after the cover has been removed for any reason, and after a drop or a fluid spill.

2.4 **Memory battery.** Replace it 5 years from the month on its label. Replace it early, at this service, if it will reach 5 years by the month the next service is due.

2.5 **Software.** Some limits depend on the software version. The serial number and the build date do not show the version. Use only the version the generator shows at power-on (step 7.2.5).

2.6 **Time.** Allow about 2 hours for each generator, and more if the battery is due.

Table 1. Generators covered. Software and battery labels as read the week of November 30, 2026

| **Asset tag** | **Center, room**      | **Serial no.** | **Software** | **Service due** | **Battery label** | **Battery 5 years** | **Battery at 2027 service** |
|---------------|-----------------------|----------------|--------------|-----------------|-------------------|---------------------|-----------------------------|
| SO-1041       | Germantown, OR 1      | ES3-2104-0217  | 2.4          | Jan 12, 2027    | 04/2021           | 04/2026             | **Replace**                 |
| SO-1042       | Germantown, OR 2      | ES3-2104-0219  | 2.4          | Jan 12, 2027    | 04/2021           | 04/2026             | **Replace**                 |
| SO-1043       | Germantown, OR 3      | ES3-2403-1186  | 3.1          | Jan 13, 2027    | 03/2024           | 03/2029             | Not due                     |
| SO-1057       | Germantown, Procedure | ES3-2209-0644  | 2.4          | Jan 13, 2027    | 09/2022           | 09/2027             | **Replace**                 |
| SO-2016       | Bartlett, OR 1        | ES3-2203-0498  | 2.4          | Jan 20, 2027    | 03/2022           | 03/2027             | **Replace**                 |
| SO-2017       | Bartlett, OR 2        | ES3-2203-0501  | 3.1          | Jan 20, 2027    | 08/2024           | 08/2029             | Not due                     |
| SO-2030       | Bartlett, OR 3        | ES3-2405-1240  | 3.1          | Jan 21, 2027    | 05/2024           | 05/2029             | Not due                     |
| SO-3008       | Collierville, OR 1    | ES3-2207-0590  | 2.4          | Feb 3, 2027     | 07/2022           | 07/2027             | **Replace**                 |
| SO-3009       | Collierville, OR 2    | ES3-2207-0593  | 2.4          | Feb 3, 2027     | 07/2022           | 07/2027             | **Replace**                 |
| SO-3015       | Collierville, OR 3    | ES3-2402-1103  | 3.0          | Feb 4, 2027     | 02/2024           | 02/2029             | Not due                     |
| SO-4002       | Cordova, OR 1         | ES3-2410-1377  | 3.1          | Feb 17, 2027    | 10/2024           | 10/2029             | Not due                     |
| SO-4003       | Cordova, OR 2         | ES3-2410-1379  | 3.1          | Feb 17, 2027    | 10/2024           | 10/2029             | Not due                     |
| SO-5021       | Southaven, MS, OR 1   | ES3-2501-1462  | 3.1          | Mar 10, 2027    | 01/2025           | 01/2030             | Not due                     |
| SO-5022       | Southaven, MS, OR 2   | ES3-2501-1463  | 3.1          | Mar 10, 2027    | 01/2025           | 01/2030             | Not due                     |

#### 3 Responsibilities

| **Job title**                        | **Does what**                                                                                                                                                                                              |
|--------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Biomedical Equipment Technician**  | Does this procedure, completes form DB-PM-118-F1, and labels or tags the generator. Is trained in electrosurgical testing and has no implanted pacemaker or defibrillator.                                 |
| **Manager, Field Service**           | Books the visit with the center’s nurse manager at least 10 business days ahead. Sends a technician with a complete kit in calibration. Arranges repairs and loaners. Makes sure records are sent on time. |
| **Nurse Manager (each center)**      | Agrees when a generator can leave its room. Signs the release of a generator that failed.                                                                                                                  |
| **Director of Quality, Shelby Oaks** | Receives failure notices and completed records. Releases a generator involved in an injury.                                                                                                                |
| **Operating room staff**             | Inspect cords, accessories and indicators each day of use. That daily check is not part of this procedure.                                                                                                 |

#### 4 References

These are the sources of this procedure. The technician does not need them to do the work.

| **Document** | **Title**                                                                               | **Revision and date**      |
|--------------|-----------------------------------------------------------------------------------------|----------------------------|
| 900-0300-SM  | Halden ES-300 Service Manual, Sections 2 and 5                                          | Revision F, August 2022    |
| SB-ES300-14  | Halden Service Bulletin: software 3.0 test limits; intake filter. Amends 900-0300-SM    | March 18, 2024             |
| EQ-07        | Shelby Oaks: Service Visits and Equipment Out of Service                                | Revised November 9, 2026   |
| DB-QA-001    | Delta Bluff: Writing Maintenance Procedures                                             | Revision D, June 2, 2025   |
| DB-PM-041    | Delta Bluff: Electrosurgical Units (generic). Replaced by this procedure for the ES-300 | Revision C, April 15, 2019 |

#### 5 Safety

| **WARNING** | **Burn and shock.** Never touch the active lead, analyzer terminals or loads while the generator is activated. Do not hold a test lead in your hand. Activate only when everyone at the bench is clear. |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

| **WARNING** | **Implanted pacemakers and defibrillators.** RF energy can disturb them. A person with an implant must not do the output tests or stand near them. |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------|

| **WARNING** | **Fire.** Do not activate near flammable anesthetics, oxygen-enriched air, or alcohol-based cleaner that has not fully dried. |
|-------------|-------------------------------------------------------------------------------------------------------------------------------|

| **WARNING** | **High voltage inside.** It remains after power is removed. Do not work with the cover off until steps 7.3.1 to 7.3.3 are done. |
|-------------|---------------------------------------------------------------------------------------------------------------------------------|

| **CAUTION** | **Generator damage.** Do not activate for more than 10 seconds in any 40 seconds at maximum setting. Do not activate into an open circuit except in section 7.10. |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 6 Test equipment and materials

Table 2. Approved test equipment

| **Equipment**                  | **Approved make and model**       | **Minimum requirement it meets**                                                                                                                       |
|--------------------------------|-----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Electrosurgical analyzer**   | Kestrel Instruments RFA-5000      | True RMS, 10 kHz to 10 MHz. Non-inductive loads of 100, 200, 300, 500, 1000 and 2000 Ω. 400 W. ±5 % of reading. RF current to 500 mA with a 200 Ω load |
| **Electrical safety analyzer** | Kestrel Instruments SafeCheck 620 | Ground resistance to 0.01 Ω. Leakage to 1 µA. Ground open, reversed polarity, mains on applied part                                                    |
| **Resistance box**             | Dunmore RB-7                      | 1 Ω to 200 Ω in 1 Ω steps, ±1 %                                                                                                                        |
| **Sound level meter**          | Ardley SL-30                      | A-weighted, 35 to 90 dBA                                                                                                                               |
| **Digital multimeter**         | Norbury DM-87                     | CAT II 600 V (battery replacement only)                                                                                                                |

Do not use the Norbury ESA-450 analyzer: it has no load above 500 Ω and stops at 300 W and 5 MHz. Do not use the Dunmore RB-4 resistance box: its steps are 10 Ω.

Table 3. Accessories, parts and supplies

| **Group**                | **Items**                                                                                                                                                           |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Halden test cords**    | TC-310 dual-foil return; TC-311 single-foil return; TC-320 three-pin monopolar with button box; TC-330 bipolar                                                      |
| **Footswitches**         | The generator’s own. If it has none, Halden FS-2 (monopolar) and FS-1 (bipolar)                                                                                     |
| **Tools**                | Non-conductive bench mat; test lead for the ground stud; torque driver with T15 bit, set to 1.2 N·m; grounded wrist strap; tape measure; timer                      |
| **Parts, every service** | Intake filter P/N 410-0312, quantity 1                                                                                                                              |
| **Parts, if needed**     | Memory battery P/N 320-2032 and battery date label; mains fuses T8 A, 250 V, 5 × 20 mm, P/N 215-0080, quantity 2; Halden ES-300 mains cord with hospital-grade plug |
| **Supplies**             | 70 % isopropyl alcohol or quaternary ammonium cleaner; cloths; service labels; red DO NOT USE tags; form DB-PM-118-F1                                               |

#### 7 Procedure

Do the steps in order. Write each reading on form DB-PM-118-F1 as you take it, as a number. Each line of the form carries the step number. If a reading is outside its limits or a check fails, go to section 9.1 at once. Do not adjust the generator.

Figure 1. Front panel. The rear panel has the mains inlet and fuses, two footswitch sockets, volume control, ground stud, intake filter, service label and the service window that shows the battery label

(picture: Front panel layout of the ES-300: power windows, mode keys, PadGuard indicator, PAD RESET and output sockets)

##### 7.1 Prepare

7.1.1 Check that every item of test equipment is in calibration. Write its asset number and calibration due date on the form.

7.1.2 Sign in at the front desk and wear a badge.

7.1.3 Put on the scrub attire the center provides.

7.1.4 Wipe down the cart and test equipment before they enter the semi-restricted area.

7.1.5 Agree with the nurse manager which generator to take. Take one at a time unless the nurse manager agrees to more. Every room scheduled that day must keep a working generator.

| **WARNING** | If the generator has been involved in an injury to a patient or staff member, do not test, clean, adjust or switch it on or off. Go to section 9.4. |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|

7.1.6 Ask the nurse manager whether the generator has been involved in an injury, dropped, or exposed to a fluid spill since its last service. Record the answer. After an injury, stop and go to section 9.4.

7.1.7 Remove the generator, its mains cord and its footswitches when no case is in progress or set up in that room.

7.1.8 Take them to the center’s equipment workroom. Do all tests there. The operating rooms are on isolated power, and leakage readings taken on it are not valid.

7.1.9 Set the generator on the non-conductive mat, away from metal.

7.1.10 Fill in the identification lines at the top of the form.

##### 7.2 Record the settings, software and battery date

7.2.1 Look over the enclosure, mains cord and plug. If you see damage or fluid, do not apply power. Go to section 9.2.

7.2.2 Record the position of the rear volume control.

7.2.3 Disconnect all cords and footswitches from the outputs and sockets.

7.2.4 Connect the mains cord to a grounded receptacle.

7.2.5 Switch on. Read the software version in the CUT window during power-on. Record it.

7.2.6 Tick the software column on the form: 2.x, or 3.0 and later. Use only that column of Table 4 from here on. If the version is below 2.0 or cannot be read, stop and call the Manager, Field Service.

Table 4. Values that depend on the software version

| **Test**                                     | **Step**        | **Software 2.x** | **Software 3.0 and later** |
|----------------------------------------------|-----------------|------------------|----------------------------|
| PadGuard, absolute high: starting resistance | 7.7.3           | 120 Ω            | 110 Ω                      |
| PadGuard, absolute high: alarm               | 7.7.5           | 130 to 140 Ω     | 115 to 125 Ω               |
| PadGuard, rise from 60 Ω: alarm              | 7.7.12          | 80 to 88 Ω       | 74 to 82 Ω                 |
| Spray output: settings                       | 7.8.4           | 30, 60, 120 W    | 30, 60, 80 W               |
| Spray high-frequency leakage: setting        | 7.10.7, 7.10.10 | 120 W            | 80 W                       |

7.2.7 Record every customer preset: its mode and its power in watts. Record the settings on display.

7.2.8 Record any error code and act on Table 5. Do the same at every later power-on.

Table 5. Error codes

| **Code**     | **Meaning**                          | **Action**                                                                                                                               |
|--------------|--------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| E-04         | Stuck key or hand switch at power-on | Unplug accessories and restart. If it returns, go to section 9.2                                                                         |
| E-07         | Footswitch closed at power-on        | Unplug the footswitch and restart. If the code clears, the footswitch is defective: go to section 9.2, then replace it under section 9.3 |
| E-12         | Clock not set or memory battery low  | Replace the battery (section 7.3), whatever its date. With a new battery fitted, set the clock                                           |
| E-18         | Over-temperature                     | Check the fan and filter. Allow 20 minutes to cool. If it returns, go to section 9.2                                                     |
| E-31 to E-39 | Output monitor fault                 | Remove from use. Go to section 9.2                                                                                                       |
| E-40 to E-46 | PadGuard circuit fault               | Remove from use. Go to section 9.2                                                                                                       |

7.2.9 Switch off and disconnect the mains cord.

7.2.10 Read the month and year on the battery label through the rear service window. Record them.

7.2.11 Add 5 years to the label date. If the result is no later than the month the next service is due (12 months from now), do section 7.3 now. If it is later, go to section 7.4.

##### 7.3 Replace the memory battery (only if due)

| **NOTE** | Do this before any test. After the cover has been off, sections 7.4 to 7.11 must all be done. |
|----------|-----------------------------------------------------------------------------------------------|

| **CAUTION** | Presets are lost when the battery is removed. Do not go on until they are written on the form. |
|-------------|------------------------------------------------------------------------------------------------|

| **WARNING** | High voltage remains inside after power is removed. Do not touch anything inside until step 7.3.3 is done. |
|-------------|------------------------------------------------------------------------------------------------------------|

7.3.1 Check that the mains cord is disconnected. Wait 5 minutes.

7.3.2 Remove the six T15 cover screws and lift off the cover.

7.3.3 Measure the DC voltage between TP1 and TP2 on the power supply board: **maximum 29 V DC**. If it is higher, wait 5 more minutes and measure again. If it is still higher, refit the cover and go to section 9.2.

7.3.4 Put on the grounded wrist strap.

7.3.5 Lift the old battery out of holder BT1 on the display board.

7.3.6 Fit a new battery, P/N 320-2032, positive side up.

7.3.7 Write this month and year on a new battery label. Fix it in the rear service window in place of the old one.

7.3.8 Refit the cover. Tighten the six screws to 1.2 N·m (10.6 in-lb).

7.3.9 Connect the mains cord and switch on.

7.3.10 Set the clock. Error E-12 clears when the clock is set.

7.3.11 Enter the presets again from the form.

7.3.12 Switch off.

##### 7.4 Inspect and clean

| **NOTE** | If the mains cord, a fuse or a footswitch is defective, the generator was found unsafe. Do section 9.2 first. You may then replace the part under section 9.3. |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|

7.4.1 Disconnect the mains cord.

7.4.2 Inspect the enclosure, feet, handle, display windows and labels. There must be no cracks, fluid entry or missing parts.

7.4.3 Read the serial number and the WARNING label. Both must be readable.

7.4.4 Inspect the mains cord and plug. The insulation must be uncut, the strain relief tight, and no pin bent or burned. The plug must be hospital grade.

7.4.5 Remove both mains fuses. Each must be T8 A, 250 V.

7.4.6 Refit the fuses.

7.4.7 Inspect the BIPOLAR, ACTIVE 1, ACTIVE 2 and RETURN ELECTRODE sockets. There must be no cracks, carbon tracking, corrosion or loose contacts.

7.4.8 Insert and withdraw the matching test plug in each socket: TC-330 in BIPOLAR, TC-320 in ACTIVE 1 and ACTIVE 2, TC-310 and TC-311 in RETURN ELECTRODE. Each must hold firmly.

7.4.9 Inspect both footswitch sockets, the footswitches and their cables for damage.

7.4.10 Remove the rear intake filter and discard it. Do not wash and refit it: washed filters shed fibers into the fan.

7.4.11 Fit a new intake filter, P/N 410-0312.

| **WARNING** | Wet alcohol-based cleaner can ignite. Do not apply power until the generator is completely dry. |
|-------------|-------------------------------------------------------------------------------------------------|

7.4.12 Wipe the enclosure with a cloth dampened with 70 % isopropyl alcohol or quaternary ammonium cleaner. Do not spray.

7.4.13 Wait at least 5 minutes, until the enclosure is dry.

##### 7.5 Check the self-test and controls

7.5.1 Check that no return cord is connected.

7.5.2 Connect the mains cord and switch on. Check that:  
**a.** every indicator and display segment lights for about 2 seconds;  
**b.** two tones sound;  
**c.** the software version in the CUT window matches step 7.2.5;  
**d.** the PadGuard indicator turns red and no error code remains.

7.5.3 Wait 5 minutes for the generator to warm up.

7.5.4 Press each mode key in turn: STANDARD, MACRO, PURE, BLEND, CONTACT, FULG, SPRAY. Each indicator must light.

7.5.5 Raise and lower the BIPOLAR, CUT and COAG settings. Each display must follow without skipping.

7.5.6 Join the two clips of TC-311 and connect it to RETURN ELECTRODE. PadGuard must turn green.

7.5.7 Connect the generator to the analyzer as in Figure 2, with TC-320 in ACTIVE 1.

Figure 2. Output connection

(picture: ES-300 ACTIVE 1 to analyzer ACTIVE through TC-320; ES-300 RETURN to analyzer RETURN through TC-311 with both clips joined)

7.5.8 Set the analyzer to 300 Ω. Select Pure Cut 10 W and Contact Coag 10 W.

| **WARNING** | The next steps activate the generator. No one with an implanted pacemaker or defibrillator may be near. Never touch the active lead, terminals or loads. Lay the button box on the mat and hold no test lead. |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

7.5.9 Press the cut button, then the coag button, on the TC-320 button box. Each must activate its own mode with the correct lamp and tone, and stop at once on release.

7.5.10 Press the cut and coag buttons together (10 W, 300 Ω). There must be no output: **maximum 0 W** on the analyzer.

7.5.11 Move TC-320 to ACTIVE 2.

7.5.12 Connect the monopolar footswitch. Press the cut pedal, then the coag pedal. Judge each as in step 7.5.9.

7.5.13 Remove TC-320 and TC-311. Connect TC-330 from BIPOLAR to the analyzer ACTIVE and RETURN terminals.

7.5.14 Set the analyzer to 100 Ω. Select Bipolar Standard 10 W.

7.5.15 Connect the bipolar footswitch and press it. Judge it as in step 7.5.9.

##### 7.6 Measure the tones

7.6.1 Remove TC-330. Connect the generator as in Figure 2, TC-320 in ACTIVE 1. Set the analyzer to 300 Ω and select Pure Cut 10 W.

7.6.2 Place the sound level meter, set to A-weighting, 1 m from the front panel.

7.6.3 Turn the rear volume control to minimum.

7.6.4 Read the background level without activating. If it is 40 dBA or more, quiet the room before you go on. Otherwise the reading proves nothing.

7.6.5 Press the cut button. Record the activation tone: **minimum 40 dBA**. Release.

7.6.6 Unplug TC-311 from RETURN ELECTRODE to cause a PadGuard alarm. Record the alarm tone: **minimum 65 dBA**.

7.6.7 Plug TC-311 in again and press PAD RESET. PadGuard must turn green.

7.6.8 Turn the rear volume control to maximum.

7.6.9 Unplug TC-311 again. Record the alarm tone: **minimum 65 dBA**. It must not have changed with the volume.

7.6.10 Turn the volume control back to the position recorded in step 7.2.2.

##### 7.7 Test the PadGuard alarm points

| **NOTE** | PadGuard takes up to 3 seconds to respond. Change the resistance **1 Ω at a time and wait 3 seconds at each step**. If you go faster you will overshoot and fail a good generator. The alarm point is the resistance at which the indicator turns red. |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

7.7.1 Disconnect TC-311 from the generator and the analyzer. Leave TC-320 in ACTIVE 1 on the analyzer, 300 Ω. Select Pure Cut 50 W.

7.7.2 Connect the resistance box to RETURN ELECTRODE through TC-310, as in Figure 3.

Figure 3. PadGuard connection

(picture: ES-300 RETURN socket to resistance box through TC-310, one wire per foil)

7.7.3 **Absolute high.** Set the box to **120 Ω (software 2.x)** or **110 Ω (software 3.0 and later)**.

7.7.4 Press PAD RESET. The indicator must turn green.

7.7.5 Increase the resistance until the alarm occurs. Record it: **130 to 140 Ω (software 2.x)** or **115 to 125 Ω (software 3.0 and later)**.

7.7.6 With the alarm still present, press the cut button (Pure Cut 50 W, 300 Ω). There must be no output: **maximum 0 W**.

7.7.7 **Absolute low.** Set the box to 10 Ω.

7.7.8 Press PAD RESET. The indicator must turn green.

7.7.9 Decrease the resistance until the alarm occurs. Record it: **4 to 6 Ω**.

7.7.10 **Rise above baseline.** Set the box to 60 Ω.

7.7.11 Press PAD RESET. The indicator must turn green. Wait 5 seconds for the baseline to be stored.

7.7.12 Increase the resistance until the alarm occurs. Record it: **80 to 88 Ω (software 2.x)** or **74 to 82 Ω (software 3.0 and later)**.

7.7.13 **Single-foil.** Replace TC-310 with TC-311, one clip on each terminal of the box. Set the box to 5 Ω.

7.7.14 Press PAD RESET. The indicator must turn green.

7.7.15 Increase the resistance until the alarm occurs. Record it: **17 to 23 Ω**.

7.7.16 Disconnect the resistance box.

##### 7.8 Measure the output power

| **WARNING** | Burn and shock hazard up to 300 W. Never touch the active lead, terminals or loads while the generator is activated. |
|-------------|----------------------------------------------------------------------------------------------------------------------|

| **CAUTION** | Take the rest shown in Table 6 after each reading. At maximum setting the generator needs 30 seconds. After 200 W and 300 W the analyzer load needs 60 seconds, or the next readings climb. |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

7.8.1 Connect the generator as in Figure 2: TC-320 in ACTIVE 1, both TC-311 clips on the analyzer RETURN terminal. Keep the leads 30 cm (12 in) apart, off metal and not coiled.

7.8.2 Check that PadGuard is green. If not, press PAD RESET.

7.8.3 Set the analyzer to RMS power and to the load in Table 6. The load is **300 Ω for cut and 500 Ω for coag**.

7.8.4 Measure points a to s in order. Activate for 3 to 5 seconds, until the reading is steady. Record the power. Do point r only on software 2.x and point s only on software 3.0 and later.

7.8.5 For points t to w, remove TC-320 and TC-311. Connect TC-330 from BIPOLAR to the analyzer ACTIVE and RETURN terminals.

7.8.6 Set the analyzer to 100 Ω. Measure points t to w with the bipolar footswitch, 3 to 5 seconds each. Record the power.

Table 6. Output power limits

| **Point** | **Mode**                            | **Setting (W)** | **Load (Ω)** | **Lowest (W)** | **Highest (W)** | **Rest after** |
|-----------|-------------------------------------|-----------------|--------------|----------------|-----------------|----------------|
| a         | Pure Cut                            | 10              | 300          | 5              | 15              | None           |
| b         | Pure Cut                            | 50              | 300          | 42.5           | 57.5            | None           |
| c         | Pure Cut                            | 100             | 300          | 85             | 115             | None           |
| d         | Pure Cut                            | 200             | 300          | 170            | 230             | 60 s           |
| e         | Pure Cut                            | 300             | 300          | 255            | 345             | 60 s           |
| f         | Blend                               | 50              | 300          | 42.5           | 57.5            | None           |
| g         | Blend                               | 100             | 300          | 85             | 115             | None           |
| h         | Blend                               | 200             | 300          | 170            | 230             | 60 s           |
| i         | Contact Coag                        | 10              | 500          | 5              | 15              | None           |
| j         | Contact Coag                        | 30              | 500          | 25             | 35              | None           |
| k         | Contact Coag                        | 60              | 500          | 51             | 69              | None           |
| l         | Contact Coag                        | 120             | 500          | 102            | 138             | 30 s           |
| m         | Fulgurate                           | 30              | 500          | 25             | 35              | None           |
| n         | Fulgurate                           | 60              | 500          | 51             | 69              | None           |
| o         | Fulgurate                           | 120             | 500          | 102            | 138             | 30 s           |
| p         | Spray                               | 30              | 500          | 25             | 35              | None           |
| q         | Spray                               | 60              | 500          | 51             | 69              | None           |
| r         | Spray (software 2.x only)           | 120             | 500          | 102            | 138             | 30 s           |
| s         | Spray (software 3.0 and later only) | 80              | 500          | 68             | 92              | 30 s           |
| t         | Bipolar Standard                    | 5               | 100          | 2              | 8               | None           |
| u         | Bipolar Standard                    | 10              | 100          | 7              | 13              | None           |
| v         | Bipolar Standard                    | 30              | 100          | 25.5           | 34.5            | None           |
| w         | Bipolar Standard                    | 70              | 100          | 59.5           | 80.5            | 30 s           |

Bipolar Macro uses the same output stage as Bipolar Standard and is not measured separately.

##### 7.9 Measure the load regulation

This test shows that power holds as tissue resistance changes. A fault here does not show at the rated load, so measure all four points.

7.9.1 Remove TC-330. Connect the generator as in Figure 2. Check that PadGuard is green.

7.9.2 Select Pure Cut 100 W.

7.9.3 Set the analyzer to each load in Table 7 in turn. Activate for 3 to 5 seconds. Record the power.

Table 7. Load regulation limits

| **Point** | **Setting**    | **Load (Ω)** | **Lowest (W)** | **Highest (W)** |
|-----------|----------------|--------------|----------------|-----------------|
| a         | Pure Cut 100 W | 100          | 80             | 120             |
| b         | Pure Cut 100 W | 500          | 80             | 120             |
| c         | Pure Cut 100 W | 1000         | 80             | 120             |
| d         | Pure Cut 100 W | 2000         | 80             | 120             |

##### 7.10 Measure the high-frequency leakage

7.10.1 Check that the generator and leads are on the non-conductive mat. Keep the leads apart, uncoiled and off metal. Coiled or crossed leads give high readings on a good generator.

7.10.2 Set the analyzer to RF current, mA RMS, with the 200 Ω load.

7.10.3 Connect the analyzer RETURN terminal (ground side) to the generator’s rear ground stud.

7.10.4 Join the two clips of TC-311 and leave TC-311 in RETURN ELECTRODE. PadGuard must be green.

Figure 4. High-frequency leakage connections. The ground symbol is the rear ground stud

(picture: Three connections: return lead through 200 ohm to ground, active lead through 200 ohm to ground, one bipolar pole through 200 ohm to ground)

| **WARNING** | An open lead is live at maximum output in these steps. Keep everyone clear. Activate for less than 10 seconds, then rest 30 seconds each time. |
|-------------|------------------------------------------------------------------------------------------------------------------------------------------------|

7.10.5 **Return lead (Figure 4A).** Connect the joined TC-311 clips to the analyzer ACTIVE terminal. Leave the TC-320 active lead open, clear of everything.

7.10.6 Select Pure Cut 300 W. Activate. Record the current: **maximum 150 mA**.

7.10.7 Select Spray at maximum: **120 W (software 2.x)** or **80 W (software 3.0 and later)**. Activate. Record the current: **maximum 150 mA**.

7.10.8 **Active lead (Figure 4B).** Connect the TC-320 active lead to the analyzer ACTIVE terminal. Leave the joined TC-311 clips unconnected, clear of everything.

7.10.9 Select Pure Cut 300 W. Activate. Record the current: **maximum 150 mA**.

7.10.10 Select Spray at maximum: **120 W (software 2.x)** or **80 W (software 3.0 and later)**. Activate. Record the current: **maximum 150 mA**.

7.10.11 **Bipolar (Figure 4C).** Remove TC-320 and TC-311. Connect pole 1 of TC-330 to the analyzer ACTIVE terminal. Leave pole 2 open.

7.10.12 Select Bipolar Standard 70 W. Activate with the bipolar footswitch. Record the current: **maximum 59 mA**.

7.10.13 Connect pole 2 to the analyzer ACTIVE terminal. Leave pole 1 open.

7.10.14 Activate at 70 W again. Record the current: **maximum 59 mA**.

##### 7.11 Measure the ground resistance and low-frequency leakage

| **NOTE** | Plug the safety analyzer into a grounded receptacle in the equipment workroom, never into an operating room receptacle. If the generator restarts when the analyzer changes condition, wait for its self-test to end before you read. |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

7.11.1 Switch off. Disconnect the footswitches, the output leads, the ground-stud lead and any equipotential cable.

7.11.2 Plug the generator’s mains cord into the safety analyzer.

7.11.3 Connect the analyzer’s ground lead to the rear ground stud.

7.11.4 Measure the resistance from the plug ground pin to the ground stud while you flex the cord at both ends. Record the highest reading: **maximum 0.2 Ω**.

7.11.5 Connect the analyzer’s enclosure lead to bare metal on the enclosure, such as a cover screw. Switch on. Do not activate the generator in this section.

7.11.6 Measure the enclosure touch current under conditions a to d of Table 8. Record each reading.

Table 8. Low-frequency leakage limits. Generator on, not activated

[TABLE]

7.11.7 Connect ACTIVE 1 to an analyzer lead post with TC-320. Connect only the applied part you are testing.

7.11.8 Measure the patient leakage under conditions a to d of Table 8. Record each reading.

7.11.9 Repeat for ACTIVE 2 (TC-320), RETURN ELECTRODE (TC-311, clips joined) and BIPOLAR (TC-330, both poles joined).

| **WARNING** | In the next step mains voltage is on the applied part. Do not touch the generator or the leads. |
|-------------|-------------------------------------------------------------------------------------------------|

7.11.10 Apply the mains-on-applied-part test to each of the same four applied parts in turn, under conditions a and b of Table 8. Record the highest current under each condition.

7.11.11 Switch off. Disconnect the safety analyzer.

##### 7.12 Return to service

7.12.1 Connect the generator’s own footswitches. Connect the mains cord to a grounded receptacle and switch on. No error code may remain.

7.12.2 Compare the presets and the volume with the form. Correct any that differ.

7.12.3 Check that the form has a number on every line for this software version and that every reading is inside its printed limits. Take any missing reading now. If a reading is outside, go to section 9.1.

7.12.4 Remove the old service label. Fit a new one with the date serviced, the month and year next due (12 months from now) and your initials.

7.12.5 Mark the result on the form. Print your name, sign and date it.

7.12.6 Return the generator, its mains cord and its footswitches when no case is in progress or set up in that room. Connect any equipotential cable you removed.

7.12.7 Tell the nurse manager that the generator is back before you take the next one.

#### 8 Acceptance limits

Table 9 holds every measured limit in section 7. A reading on the limit passes. A dash means there is no limit on that side. Limits that fell between display steps are rounded to the tighter side.

Table 9. All measured limits

| **Step**     | **Test**                                       | **Setting and load**                       | **Lowest acceptable** | **Highest acceptable** |
|--------------|------------------------------------------------|--------------------------------------------|-----------------------|------------------------|
| 7.3.3        | Internal voltage, TP1 to TP2                   | Mains off 5 minutes                        | –                     | 29 V DC maximum        |
| 7.5.10       | Output with both hand-switch buttons pressed   | 10 W, 300 Ω                                | –                     | 0 W maximum            |
| 7.6.5        | Activation tone at 1 m, minimum volume         | Pure Cut 10 W, 300 Ω                       | 40 dBA minimum        | –                      |

… (the rest is in the original file)
