# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Gray\_J\_RO-117\_Transfer\_of\_Care\_Treatment\_Record.docx

[Open the file](output/Gray_J_RO-117_Transfer_of_Care_Treatment_Record.docx) · Word document, 118 KB

#### Transfer of Care Treatment Record

*For patients who leave before the prescribed course is complete. Doses in cGy, lengths in cm, angles IEC 61217. Add or delete rows as needed. Write N/A where a line does not apply.*

##### 1. Patient and transfer

| **Patient name**       | Judy Gray (58 y, F)                           | **MRN**                   | TMC-0418872                                      |
|------------------------|-----------------------------------------------|---------------------------|--------------------------------------------------|
| **Date of birth**      | 09/03/1967                                    | **Allergies**             | Sulfa (hives). Acrylic tape adhesive (blisters). |
| **Treating physician** | Yolanda Cook, MD                              | **Accepting physician**   | Dr. Minh Weber                                   |
| **Accepting facility** | Chena Ridge Radiation Oncology, Fairbanks, AK | **Release signed (date)** | 06/08/2026                                       |
| **Date prepared**      | 06/15/2026                                    | **Expected restart**      | Wednesday 06/17/2026 (planned), at fx 17         |

##### 2. Diagnosis

| **Diagnosis, ICD-10, stage**   | Carcinoma of upper-outer quadrant, left female breast. C50.412. cT2 cN1 M0; ypT1c ypN1a (2 of 13 nodes) after neoadjuvant chemo. ER+ / PR+ / HER2-. |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Surgery / systemic therapy** | Left modified radical mastectomy 03/24/2026, no reconstruction. ddAC-T x 8 cycles, completed 02/26/2026.                                            |
| **Prior radiation / devices**  | Prior radiation: none. Implanted devices: none (port removed 03/24/2026).                                                                           |

##### 3. Prescription and status at transfer

| **Site**                         | **Technique / energy**                                                | **Prescribed dose / fx**      | **Delivered dose / fx** | **Remaining dose / fx**                           |
|----------------------------------|-----------------------------------------------------------------------|-------------------------------|-------------------------|---------------------------------------------------|
| **L Chest Wall**                 | Tangents, 3D field-in-field, DIBH. 6 MV.                              | 5000 cGy / 25 fx (200 per fx) | **3200 cGy / 16 fx**    | **1800 cGy / 9 fx**                               |
| **L SCV / axillary apex**        | AO + PA, mono-isocentric with tangents, DIBH. 6 MV (AO) / 10 MV (PA). | 5000 cGy / 25 fx (200 per fx) | **3200 cGy / 16 fx**    | **1800 cGy / 9 fx**                               |
| **L CW scar boost** (sequential) | En face electron, 9 MeV. Not simulated or planned.                    | 1000 cGy / 5 fx (200 per fx)  | **0 cGy / 0 fx**        | **1000 cGy / 5 fx**, pending Dr. Weber’s decision |

[TABLE]

##### 4. Course summary

| **First treatment**                         | 05/18/2026 (05/15 was verification only, no beam) | **Last treatment**                    | 06/12/2026                                              |
|---------------------------------------------|---------------------------------------------------|---------------------------------------|---------------------------------------------------------|
| **Elapsed days (count first and last day)** | 26 days                                           | **Treatment sessions / completed fx** | 17 sessions / 16 completed fx (fx 11 took two sessions) |

| **Weekdays without a full fraction (date)** | **Reason**                                                                               | **Action taken**                                                                                          |
|---------------------------------------------|------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| 05/25/2026 (Mon)                            | Memorial Day.                                                                            | No treatment. Resumed 05/26 with fx 6.                                                                    |
| 05/27/2026 (Wed)                            | TB2 down, chiller leak. TB1 has no SGRT for breath hold.                                 | Dr. Cook skipped the day rather than treat free-breathing. Day added at the end. Resumed 05/28 with fx 7. |
| 06/03/2026 (Wed)                            | **Partial fx 11.** MLC leaf motor fault during LAT TAN. Chest wall 133 cGy, SCV 200 cGy. | Stopped and taken down. Motor replaced, MLC QA passed that evening. See Section 9.                        |
| 06/04/2026 (Thu)                            | **Fx 11 completion only.** Chest wall 67 cGy, SCV 0 cGy.                                 | Rest of fx 11 given in the morning. No new fx that day, per Dr. Cook. Fx 12 given 06/05.                  |
| 06/10/2026 (Wed)                            | Patient ill, vomiting (GI bug at home).                                                  | No treatment, Dr. Cook aware. Resumed 06/11 with fx 15.                                                   |

##### 5. Field settings (every plan used, mark the current plan)

| **Plan / fx**          | **Field**       | **Energy** | **Gantry** | **Coll** | **Couch** | **X1 / X2** | **Y1 / Y2** | **SSD** | **MU / fx** |
|------------------------|-----------------|------------|------------|----------|-----------|-------------|-------------|---------|-------------|
| v1 retired, fx 1-8     | 1 SCV AO        | 6X         | 345        | 0        | 0         | 4.0 / 12.5  | 0.0 / 9.0   | 96.0    | 168         |
| v1 retired, fx 1-8     | 2 SCV PA        | 10X        | 165        | 0        | 0         | 11.0 / 3.0  | 0.0 / 8.5   | 87.4    | 52          |
| v1 retired, fx 1-8     | 3 MED TAN       | 6X         | 308        | 0        | 0         | 2.0 / 9.0   | 16.5 / 0.0  | 92.6    | 118         |
| v1 retired, fx 1-8     | 3a MED FIF      | 6X         | 308        | 0        | 0         | 2.0 / 9.0   | 16.5 / 0.0  | 92.6    | 14          |
| v1 retired, fx 1-8     | 4 LAT TAN       | 6X         | 130        | 0        | 0         | 9.0 / 2.0   | 16.5 / 0.0  | 91.7    | 114         |
| v1 retired, fx 1-8     | 4a LAT FIF      | 6X         | 130        | 0        | 0         | 9.0 / 2.0   | 16.5 / 0.0  | 91.7    | 12          |
| **v2 CURRENT** fx 9-25 | **11 SCV AO**   | 6X         | 345        | 0        | 0         | 4.0 / 12.5  | 0.0 / 9.0   | 96.1    | 170         |
| **v2 CURRENT** fx 9-25 | **12 SCV PA**   | 10X        | 165        | 0        | 0         | 11.0 / 3.0  | 0.0 / 8.5   | 87.9    | 50          |
| **v2 CURRENT** fx 9-25 | **13 MED TAN**  | 6X         | 306        | 0        | 0         | 2.0 / 8.0   | 16.5 / 0.0  | 93.1    | 121         |
| **v2 CURRENT** fx 9-25 | **13a MED FIF** | 6X         | 306        | 0        | 0         | 2.0 / 8.0   | 16.5 / 0.0  | 93.1    | 11          |
| **v2 CURRENT** fx 9-25 | **14 LAT TAN**  | 6X         | 128        | 0        | 0         | 8.0 / 2.0   | 16.5 / 0.0  | 92.2    | 117         |
| **v2 CURRENT** fx 9-25 | **14a LAT FIF** | 6X         | 128        | 0        | 0         | 8.0 / 2.0   | 16.5 / 0.0  | 92.2    | 15          |

Full plan names LCW_SCV_v1 and LCW_SCV_v2. Total 478 MU/fx on v1, 484 MU/fx on v2. Machine TB2, 600 MU/min, 120-leaf MLC, static MLC on all fields, no wedges. FIF segments share the parent tangent’s jaws and breath hold. Isocenter at the SCV / tangent match line. MU are the same with and without bolus; **bolus is now off.**

##### 6. Current setup

[TABLE]

**Setup diagram, from Setup Sheet Rev 1 (06/01/2026).** Anterior view, not to scale.

(picture: Anterior setup diagram: tattoos T1 to T4, SCV and tangent fields, scar, and v2 isocenter 7.6 cm left, 4.5 cm superior, 5.0 cm anterior of laser origin)

##### 7. Treatment log (one row per session, partial sessions on their own row)

| **Date**   | **Session** | **Fx** | **Plan**   | **Site 1 session** | **Site 1 total** | **Site 2 session** | **Site 2 total** | **MU given** | **Bolus Y/N** | **Imaging** | **RTT** | **Comments**                                                                                           |
|------------|-------------|--------|------------|--------------------|------------------|--------------------|------------------|--------------|---------------|-------------|---------|--------------------------------------------------------------------------------------------------------|
| 05/18/2026 | 1           | 1      | LCW_SCV_v1 | 200                | 200              | 200                | 200              | 478          | Y             | CBCT, MV    | SO/TC   | First treatment. Dr. Cook at console, images approved before beam.                                     |
| 05/19/2026 | 2           | 2      | LCW_SCV_v1 | 200                | 400              | 200                | 400              | 478          | N             | CBCT        | SO/TC   | L shoulder tight, break to stretch after CBCT.                                                         |
| 05/20/2026 | 3           | 3      | LCW_SCV_v1 | 200                | 600              | 200                | 600              | 478          | Y             | CBCT        | TC/RR   |                                                                                                        |
| 05/21/2026 | 4           | 4      | LCW_SCV_v1 | 200                | 800              | 200                | 800              | 478          | N             | kV pair     | SO/RR   | Acetaminophen before, arm position easier.                                                             |
| 05/22/2026 | 5           | 5      | LCW_SCV_v1 | 200                | 1000             | 200                | 1000             | 478          | Y             | kV pair     | SO/TC   |                                                                                                        |
| 05/26/2026 | 6           | 6      | LCW_SCV_v1 | 200                | 1200             | 200                | 1200             | 478          | N             | CBCT, MV    | SO/TC   | Seroma drained that AM (180 mL). SSD 0.9 long: MED TAN 93.5, LAT TAN 92.6. Dr. Cook OK’d with shift.   |
| 05/28/2026 | 7           | 7      | LCW_SCV_v1 | 200                | 1400             | 200                | 1400             | 478          | **Y**         | CBCT        | TC/RR   | **Bolus WAS on.** Export shows NONE: code would not verify, manual override. See Sec. 9. Re-sim after. |
| 05/29/2026 | 8           | 8      | LCW_SCV_v1 | 200                | 1600             | 200                | 1600             | 478          | N             | kV pair     | SO/RR   | Last fx on v1.                                                                                         |
| 06/01/2026 | 9           | 9      | LCW_SCV_v2 | 200                | 1800             | 200                | 1800             | 484          | Y             | CBCT, MV    | SO/TC   | **First fx on v2, new iso shift.** SSDs within 0.2. Surface reference re-captured.                     |
| 06/02/2026 | 10          | 10     | LCW_SCV_v2 | 200                | 2000             | 200                | 2000             | 484          | N             | CBCT        | SO/TC   |                                                                                                        |
| 06/03/2026 | 11          | 11     | LCW_SCV_v2 | 133                | 2133             | 200                | 2200             | 395          | **Y**         | CBCT        | TC/RR   | **PARTIAL fx 11.** LAT TAN stopped at 43 of 117 MU, LAT FIF not given. MLC fault.                      |
| 06/04/2026 | 12          | 11     | LCW_SCV_v2 | 67                 | 2200             | 0                  | 2200             | 89           | **Y**         | kV pair     | SO/RR   | **COMPLETES fx 11.** LAT TAN 74 MU + LAT FIF 15 MU only. No SCV, no new fx.                            |
| 06/05/2026 | 13          | 12     | LCW_SCV_v2 | 200                | 2400             | 200                | 2400             | 484          | N             | kV pair     | SO/TC   |                                                                                                        |
| 06/08/2026 | 14          | 13     | LCW_SCV_v2 | 200                | 2600             | 200                | 2600             | 484          | N             | kV pair     | SO/TC   | Bolus due but held, then discontinued. L hand up 1 cm.                                                 |
| 06/09/2026 | 15          | 14     | LCW_SCV_v2 | 200                | 2800             | 200                | 2800             | 484          | N             | CBCT, MV    | SO/RR   | Dressing off for tx, RN reapplied. Arm position fine on CBCT.                                          |
| 06/11/2026 | 16          | 15     | LCW_SCV_v2 | 200                | 3000             | 200                | 3000             | 484          | N             | kV pair     | TC/RR   | No vomiting since AM. Weak, helped on/off table.                                                       |
| 06/12/2026 | 17          | 16     | LCW_SCV_v2 | 200                | 3200             | 200                | 3200             | 484          | N             | kV pair     | SO/TC   | Last treatment at TMC.                                                                                 |

**Site 1 = L Chest Wall Site 2 = L SCV / axillary apex**

Doses in cGy. MV = MV ports. SGRT used every session. RTT: SO = Sandra Ortega, RT(T); TC = Thuy Choi, RT(T); RR = Rachel Rivera, RT(T). Shaded rows are the two sessions that make up fx 11. Every other session gave all 6 fields in full.

##### 8. Reactions and care (CTCAE v5.0 grades)

[TABLE]

##### 9. Treatment interruptions or variances during a session

[TABLE]

##### 10. For the accepting team

[TABLE]

##### 11. Signatures

|                                       | **Name and credentials** | **Signature** | **Date** |
|---------------------------------------|--------------------------|---------------|----------|
| **Prepared by (radiation therapist)** | Sandra Ortega, RT(T)     |               |          |
| **Physician review**                  | Yolanda Cook, MD         |               |          |
