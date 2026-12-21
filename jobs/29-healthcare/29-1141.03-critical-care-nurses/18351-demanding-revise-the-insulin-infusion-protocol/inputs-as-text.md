# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_CC-PR-014\_Rev4\_Insulin\_Infusion.docx

[Open the file](inputs/01_CC-PR-014_Rev4_Insulin_Infusion.docx) · Word document, 39 KB

#### Insulin Infusion, Adult (Nurse-Managed Protocol)

| Number    | CC-PR-014                | Revision      | 4                                              |
|-----------|--------------------------|---------------|------------------------------------------------|
| Effective | 03/18/2019               | Last reviewed | 03/2022 (no change)                            |
| Owner     | Nursing Practice Council | Applies to    | High Observation Unit (HOU), RN staff          |
| Replaces  | Rev. 3 (06/2013)         | Approved      | NPC 02/12/2019, P&T 02/21/2019, MEC 03/05/2019 |

##### 1. Purpose

To provide a standard method for nurses to start, adjust and stop intravenous regular insulin for hyperglycemia in adult HOU patients.

##### 2. Starting the infusion

- Provider orders "Insulin infusion per protocol".

- Start when two consecutive glucose results are above 180 mg/dL.

- Pharmacy supplies regular insulin 100 units in 100 mL 0.9% sodium chloride (1 unit/mL).

- Starting rate in units/h = glucose ÷ 100, rounded to the nearest 0.5. Example: glucose 260, start at 2.5 units/h.

- A second RN verifies the pump at start and at each rate change.

##### 3. Target

110 to 150 mg/dL.

##### 4. Adjusting the rate

| **Glucose (mg/dL)** | **Action**                                                     |
|---------------------|----------------------------------------------------------------|
| Below 70            | Stop infusion. Go to section 6.                                |
| 70 to 109           | Decrease by 1 unit/h                                           |
| 110 to 150          | No change                                                      |
| 151 to 200          | Increase by 1 unit/h                                           |
| 201 to 250          | Increase by 2 units/h                                          |
| 251 to 300          | Increase by 3 units/h                                          |
| Above 300           | Give 5 units regular insulin IV push and increase by 3 units/h |

If a decrease brings the rate to zero, leave the infusion off and continue checks. Maximum rate 20 units/h. Call the provider if the maximum is reached.

##### 5. Glucose checks

- Use the unit glucose meter.

- Check every hour until 2 consecutive results are in target, then every 2 hours.

- After 2 further consecutive results in target, check every 4 hours.

- If any result is outside target, return to hourly checks.

##### 6. Glucose below 70

1.  Stop the infusion. Give dextrose 50% 25 mL (12.5 g) IV push.

2.  Recheck every 15 minutes. Repeat dextrose while glucose is below 70.

3.  Once glucose is 100 or above, recheck in 30 minutes.

4.  When glucose is 110 or above, resume the infusion at the previous rate and check hourly.

5.  Complete an event report for glucose below 70.

##### 7. Nutrition

If enteral or parenteral nutrition is discontinued, notify the provider for further insulin orders.

##### 8. Changing to subcutaneous insulin

When subcutaneous insulin is ordered, give the first dose and discontinue the infusion.

##### 9. Documentation

Chart each glucose result, rate change and second RN verification on the insulin infusion flowsheet.

##### 10. References

- Van den Berghe G, et al. Intensive insulin therapy in critically ill patients. N Engl J Med. 2001;345:1359-1367.

- American Diabetes Association. Standards of medical care in diabetes. 2012.

## 02\_HOU\_insulin\_infusion\_extract\_Nov25-Apr26.xlsx

[Open the file](inputs/02_HOU_insulin_infusion_extract_Nov25-Apr26.xlsx) · Excel workbook, 140 KB

**Sheet: About**

| Report | HOU insulin infusion review - all infusions started 11/01/2025 to 04/30/2026 |
|---|---|
| Pulled by | Clinical Quality, ticket CQ-2026-0417, run 05/06/2026 08:12 |
| Source | EHR flowsheet (glucose meter interface, infusion rate, feeding, dialysis), laboratory system, pharmacy administration record |
| Infusions | 46 (one row per infusion on Infusions tab). Patient identifiers removed. |
| TAB | CONTENT |
| Infusions | One row per infusion. "Peak glucose 24 h after stop" is from meter results; blank where the patient left the unit or care goals changed. |
| Glucose\_Rate\_Log | Every bedside meter result and every charted rate change, in time order. Glucose in mg/dL, rates in units/h. |
| Feeding\_Dialysis | Charted interruptions of enteral feeding, dialysis treatments, and D10W started in place of feeding (rate in mL/h). |
| Lab | Chemistry panels and same-draw hematocrit. Collected = time of draw; Resulted = time visible in the EHR. Laboratory glucose is reported in mg/dL, reference method. |
| FIELD | NOTES |
| Check due | Time the EHR worklist set for the next glucose, from the interval in force under Rev. 4 (hourly, every 2 h, every 4 h, or 15/30 min during treatment of a low). A check more than 15 minutes past due is counted late. |
| Site | CAP = fingerstick; ART = arterial line; PICC = drawn from PICC. |
| Action | As charted. "Rate change, no BG" = rate changed between checks. |
| 2nd RN | Independent double check charted for the rate change (Y/N). Not required when infusion is turned off. |
| RN | Coded. One code per nurse. |
| Times | All systems are synchronized to the hospital network clock. 24-hour time. |

**Sheet: Infusions**

| Infusion | Age | Sex | Weight kg | Problem | Diabetes history | Renal | Vasopressor | Steroid | Nutrition | Feeding rate mL/h | Bed | Infusion start | Infusion stop | Reason stopped | First SC basal insulin given |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| II-001 | 44 | F | 106.3 | AKI-D, sepsis; trach/vent | None (stress/steroid) | HD |   | Methylpred 40 mg daily | RenaVive 1.8 | 45 | HOU-6 | 2025-11-02 15:00 | 2025-11-05 08:04 | Transition to SC insulin | 2025-11-05 08:56 |
| II-002 | 81 | M | 100.6 | Resp failure, post-COVID fibrosis; trach/vent | T2DM | Normal |   |   | Novasure 1.5 | 55 | HOU-12 | 2025-11-05 09:00 | 2025-11-07 10:40 | Order discontinued, BG at goal, no basal ordered |   |
| II-003 | 54 | F | 114.5 | ESRD on HD, endocarditis | T2DM | HD |   |   | RenaVive 1.8 | 40 | HOU-5 | 2025-11-09 20:00 | 2025-11-12 21:20 | Order discontinued, BG at goal, no basal ordered |   |
| II-004 | 43 | F | 116.4 | Post-CABG sternal wound, resp failure | None (stress/steroid) | Normal |   |   | DiaBalance 1.5 | 60 | HOU-9 | 2025-11-12 11:00 | 2025-11-14 09:58 | Transition to SC insulin | 2025-11-14 10:11 |
| II-005 | 52 | M | 68.8 | Status epilepticus, anoxic injury; trach/vent | T2DM | Normal |   |   | Novasure 1.5 | 50 | HOU-7 | 2025-11-16 17:00 | 2025-11-20 02:25 | Transferred to acute care |   |
| II-006 | 57 | M | 90 | COPD exac, prolonged wean; trach/vent | T2DM | CKD 3 |   |   | Novasure Peptide 1.5 | 55 | HOU-11 | 2025-11-20 08:00 | 2025-11-22 14:48 | Transition to SC insulin | 2025-11-22 15:52 |
| II-007 | 61 | F | 104.6 | Guillain-Barre; trach/vent | T2DM | CKD 3 |   |   | Novasure 1.5 | 60 | HOU-9 | 2025-11-24 14:00 | 2025-11-26 23:29 | Transition to SC insulin | 2025-11-26 20:36 |
| II-008 | 55 | F | 68.6 | ESRD on HD, resp failure; trach/vent | T2DM | HD |   | Methylpred 40 mg daily | RenaVive 1.8 | 50 | HOU-3 | 2025-11-29 18:00 | 2025-12-02 11:25 | Order discontinued, BG at goal, no basal ordered |   |
| II-009 | 46 | M | 89.1 | Pancreatic ca s/p total pancreatectomy, sepsis | Type 3c (total pancreatectomy) | Normal |   |   | DiaBalance 1.5 | 50 | HOU-8 | 2025-12-03 10:00 | 2025-12-05 10:40 | Transition to SC insulin | 2025-12-05 10:25 |
| II-010 | 54 | F | 97 | Septic shock resolved, abd wound; trach | T2DM | Normal |   |   | Novasure 1.5 | 55 | HOU-10 | 2025-12-07 22:00 | 2025-12-10 12:07 | Transferred to acute care |   |
| II-011 | 57 | M | 102.2 | Resp failure, post-COVID fibrosis; trach/vent | T2DM | Normal | Norepinephrine 4 mcg/min, entire infusion | Hydrocortisone 50 mg q6h | Novasure 1.5 | 50 | HOU-4 | 2025-12-10 13:00 | 2025-12-13 11:34 | Transition to SC insulin | 2025-12-13 11:46 |
| II-012 | 64 | F | 89.6 | ESRD on HD, endocarditis | T2DM | HD |   | Hydrocortisone 50 mg q6h | RenaVive 1.8 | 45 | HOU-9 | 2025-12-14 16:00 | 2025-12-17 03:57 | Transition to SC insulin | 2025-12-17 03:44 |
| II-013 | 83 | M | 78.2 | Septic shock resolved, abd wound; trach | T2DM | Normal |   | Methylpred 40 mg daily | Novasure Peptide 1.5 | 50 | HOU-2 | 2025-12-18 09:00 | 2025-12-20 12:47 | Transition to SC insulin | 2025-12-20 08:54 |
| II-014 | 51 | M | 58.9 | ESRD on HD, calciphylaxis wounds | None (stress/steroid) | HD |   | Methylpred 40 mg daily | RenaVive 1.8 | 40 | HOU-6 | 2025-12-22 19:00 | 2025-12-25 21:38 | Transition to SC insulin | 2025-12-25 21:47 |
| II-015 | 40 | M | 66.5 | CVA, aspiration pna; trach | T2DM | Normal |   | Hydrocortisone 50 mg q6h | Novasure 1.5 | 65 | HOU-5 | 2025-12-28 12:00 | 2025-12-30 18:39 | Transferred to acute care |   |
| II-016 | 49 | F | 96.6 | Guillain-Barre; trach/vent | T2DM | CKD 3 |   |   | DiaBalance 1.5 | 55 | HOU-4 | 2026-01-01 17:00 | 2026-01-03 15:48 | Transition to SC insulin | 2026-01-03 15:39 |
| II-017 | 72 | F | 82.4 | Status epilepticus, anoxic injury; trach/vent | T2DM | CKD 3 |   | Hydrocortisone 50 mg q6h | Novasure 1.5 | 55 | HOU-7 | 2026-01-04 10:00 | 2026-01-07 04:54 | Order discontinued, BG at goal, no basal ordered |   |
| II-018 | 51 | M | 93.6 | Resp failure, post-COVID fibrosis; trach/vent | None (stress/steroid) | Normal |   | Methylpred 40 mg daily | Novasure Peptide 1.5 | 50 | HOU-9 | 2026-01-08 20:00 | 2026-01-11 07:09 | Transition to SC insulin | 2026-01-11 09:59 |
| II-019 | 62 | M | 58.5 | ESRD on HD, resp failure; trach/vent | T2DM | HD |   | Hydrocortisone 50 mg q6h | RenaVive 1.8 | 45 | HOU-11 | 2026-01-13 15:00 | 2026-01-16 01:41 | Transition to SC insulin | 2026-01-15 23:34 |
| II-020 | 78 | F | 73.1 | Necrotizing fasciitis s/p debridement | T2DM | CKD 3 |   |   | Novasure 1.5 | 60 | HOU-8 | 2026-01-20 11:00 | 2026-01-22 12:25 | Transition to SC insulin | 2026-01-22 08:45 |
| II-021 | 62 | M | 67.5 | ESRD on HD, resp failure; trach/vent | None (stress/steroid) | HD |   |   | RenaVive 1.8 | 44 | HOU-6 | 2026-01-23 18:00 | 2026-01-26 08:42 | Transition to SC insulin | 2026-01-26 08:26 |
| II-022 | 83 | F | 92.6 | CVA, aspiration pna; trach | T2DM | Normal |   | Methylpred 40 mg daily | DiaBalance 1.5 | 55 | HOU-1 | 2026-01-27 09:00 | 2026-01-29 05:30 | Transition to SC insulin | 2026-01-29 05:43 |
| II-023 | 41 | F | 67.1 | AKI-D, sepsis; trach/vent | None (stress/steroid) | HD |   |   | RenaVive 1.8 | 42 | HOU-6 | 2026-02-01 14:00 | 2026-02-04 07:48 | Transition to SC insulin | 2026-02-04 08:05 |
| II-024 | 38 | M | 61.7 | Resp failure, post-COVID fibrosis; trach/vent | T2DM | Normal |   | Hydrocortisone 50 mg q6h | Novasure 1.5 | 55 | HOU-6 | 2026-02-04 10:00 | 2026-02-06 15:57 | Order discontinued, BG at goal, no basal ordered |   |
| II-025 | 47 | M | 66.4 | Post-CABG sternal wound, resp failure | None (stress/steroid) | Normal |   |   | Novasure Peptide 1.5 | 60 | HOU-3 | 2026-02-07 19:00 | 2026-02-10 06:46 | Comfort care |   |
| II-026 | 69 | M | 65.1 | Resp failure, pna; trach/vent | T1DM | CKD 3 |   |   | DiaBalance 1.5 | 50 | HOU-10 | 2026-02-10 12:00 | 2026-02-13 10:47 | Transition to SC insulin | 2026-02-13 13:29 |
| II-027 | 80 | M | 81.1 | AKI-D, sepsis; trach/vent | T2DM | HD |   | Methylpred 40 mg daily | RenaVive 1.8 | 45 | HOU-1 | 2026-02-14 16:00 | 2026-02-17 03:23 | Transition to SC insulin | 2026-02-17 03:12 |
| II-028 | 53 | F | 105 | Resp failure, post-COVID fibrosis; trach/vent | T2DM | Normal |   |   | Novasure 1.5 | 50 | HOU-4 | 2026-02-17 09:00 | 2026-02-20 12:07 | Transition to SC insulin | 2026-02-20 09:56 |
| II-029 | 42 | F | 71.1 | Necrotizing fasciitis s/p debridement | None (stress/steroid) | Normal |   |   | Novasure 1.5 | 55 | HOU-7 | 2026-02-20 20:00 | 2026-02-23 10:23 | Transition to SC insulin | 2026-02-23 09:48 |
| II-030 | 53 | M | 103.6 | Status epilepticus, anoxic injury; trach/vent | T2DM | Normal |   |   | Novasure Peptide 1.5 | 50 | HOU-2 | 2026-02-24 13:00 | 2026-02-27 09:56 | Transition to SC insulin | 2026-02-27 07:06 |
| II-031 | 51 | M | 63.5 | ESRD on HD, resp failure; trach/vent | T2DM | HD |   |   | RenaVive 1.8 | 40 | HOU-7 | 2026-02-28 17:00 | 2026-03-03 10:32 | Transition to SC insulin | 2026-03-03 11:35 |
| II-032 | 77 | F | 114.5 | Necrotizing fasciitis s/p debridement | T2DM | CKD 3 |   | Hydrocortisone 50 mg q6h | DiaBalance 1.5 | 60 | HOU-10 | 2026-03-03 11:00 | 2026-03-05 11:54 | Transferred to acute care |   |
| II-033 | 53 | M | 62 | Enterocutaneous fistula, on PN | T2DM | CKD 3 |   | Methylpred 40 mg daily | PN (dextrose 204 g/day) |   | HOU-9 | 2026-03-09 15:00 | 2026-03-11 21:50 | Transition to SC insulin | 2026-03-11 23:23 |
| II-034 | 53 | M | 93.8 | Necrotizing fasciitis s/p debridement | T2DM | CKD 3 |   |   | Novasure 1.5 | 60 | HOU-6 | 2026-03-12 09:00 | 2026-03-14 20:44 | Transition to SC insulin | 2026-03-14 21:13 |
| II-035 | 38 | F | 82.1 | ESRD on HD, osteomyelitis | T2DM | HD |   |   | RenaVive 1.8 | 45 | HOU-3 | 2026-03-15 18:00 | 2026-03-18 09:32 | Transition to SC insulin | 2026-03-18 06:36 |
| II-036 | 53 | M | 78.8 | Guillain-Barre; trach/vent | T2DM | Normal |   | Methylpred 40 mg daily | Novasure Peptide 1.5 | 55 | HOU-3 | 2026-03-18 10:00 | 2026-03-20 08:43 | Transition to SC insulin | 2026-03-20 08:49 |
| II-037 | 49 | M | 82.1 | COPD exac, prolonged wean; trach/vent | T2DM | Normal | Norepinephrine 8 mcg/min, entire infusion | Methylpred 40 mg daily | Novasure 1.5 | 55 | HOU-10 | 2026-03-21 14:00 | 2026-03-24 09:16 | Comfort care |   |
| II-038 | 53 | M | 59.2 | ESRD on HD, calciphylaxis wounds | T2DM | HD |   |   | RenaVive 1.8 | 42 | HOU-11 | 2026-03-24 19:00 | 2026-03-27 16:24 | Transition to SC insulin | 2026-03-27 17:06 |
| II-039 | 46 | F | 86.5 | Septic shock resolved, abd wound; trach | T2DM | Normal |   | Methylpred 40 mg daily | Novasure 1.5 | 50 | HOU-2 | 2026-03-28 12:00 | 2026-03-30 17:23 | Transition to SC insulin | 2026-03-30 14:52 |
| II-040 | 47 | F | 73.6 | Guillain-Barre; trach/vent | T2DM | Normal |   | Hydrocortisone 50 mg q6h | DiaBalance 1.5 | 65 | HOU-10 | 2026-04-01 16:00 | 2026-04-04 06:17 | Transition to SC insulin | 2026-04-04 08:44 |
| II-041 | 59 | M | 67.4 | COPD exac, prolonged wean; trach/vent | T2DM | Normal |   | Hydrocortisone 50 mg q6h | Novasure 1.5 | 55 | HOU-11 | 2026-04-04 09:00 | 2026-04-06 12:20 | Transition to SC insulin | 2026-04-06 12:30 |
| II-042 | 73 | M | 83.3 | ESRD on HD, septic shock | T2DM | HD | Norepinephrine 8 mcg/min, entire infusion | Hydrocortisone 50 mg q6h | RenaVive 1.8 | 45 | HOU-7 | 2026-04-08 18:00 | 2026-04-11 18:31 | Transition to SC insulin | 2026-04-11 16:22 |
| II-043 | 50 | M | 90.2 | CVA, aspiration pna; trach | T2DM | Normal |   |   | Novasure Peptide 1.5 | 55 | HOU-8 | 2026-04-12 13:00 | 2026-04-15 00:28 | Transition to SC insulin | 2026-04-15 00:40 |
| II-044 | 71 | M | 63.2 | ESRD on HD, endocarditis | None (stress/steroid) | HD |   | Methylpred 40 mg daily | RenaVive 1.8 | 40 | HOU-7 | 2026-04-15 20:00 | 2026-04-18 12:49 | Order discontinued, BG at goal, no basal ordered |   |
| II-045 | 78 | F | 96.5 | CVA, aspiration pna; trach | T2DM | Normal |   |   | Novasure 1.5 | 60 | HOU-10 | 2026-04-19 10:00 | 2026-04-21 20:33 | Transition to SC insulin | 2026-04-21 17:42 |
| II-046 | 75 | F | 82.4 | COPD exac, prolonged wean; trach/vent | None (stress/steroid) | Normal |   | Methylpred 40 mg daily | Novasure Peptide 1.5 | 50 | HOU-5 | 2026-04-24 15:00 | 2026-04-27 18:14 | Transition to SC insulin | 2026-04-27 18:27 |

… (more columns in the original file)

**Sheet: Glucose\_Rate\_Log**

| Entry | Infusion | Time | Check due | Glucose | Site | Rate before | Rate after | Action | 2nd RN | RN | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 40117 | II-001 | 2025-11-02 15:01 |   | 284 | CAP | 0 | 3 | Start infusion | Y | RN-11 |   |
| 40118 | II-001 | 2025-11-02 16:06 | 2025-11-02 16:01 | 319 | CAP | 3 | 6 | 5 units IVP + increase | Y | RN-11 |   |
| 40119 | II-001 | 2025-11-02 17:34 | 2025-11-02 17:06 | 247 | CAP | 6 | 8 | Increase | Y | RN-11 |   |
| 40120 | II-001 | 2025-11-02 18:36 | 2025-11-02 18:34 | 212 | CAP | 8 | 10 | Increase | Y | RN-08 |   |
| 40121 | II-001 | 2025-11-02 19:48 | 2025-11-02 19:36 | 151 | CAP | 10 | 11 | Increase | Y | RN-19 |   |
| 40122 | II-001 | 2025-11-02 20:59 | 2025-11-02 20:48 | 104 | CAP | 11 | 10 | Decrease | Y | RN-19 |   |
| 40123 | II-001 | 2025-11-02 22:00 | 2025-11-02 21:59 | 75 | CAP | 10 | 9 | Decrease | Y | RN-19 |   |
| 40124 | II-001 | 2025-11-02 22:53 | 2025-11-02 23:00 | 70 | CAP | 9 | 8 | Decrease | Y | RN-12 |   |
| 40125 | II-001 | 2025-11-02 23:58 | 2025-11-02 23:53 | 73 | CAP | 8 | 7 | Decrease | Y | RN-19 |   |
| 40126 | II-001 | 2025-11-03 01:13 | 2025-11-03 00:58 | 78 | CAP | 7 | 6 | Decrease | Y | RN-19 |   |
| 40127 | II-001 | 2025-11-03 02:52 | 2025-11-03 02:13 | 94 | CAP | 6 | 5 | Decrease | Y | RN-19 |   |
| 40129 | II-001 | 2025-11-03 03:45 | 2025-11-03 03:52 | 98 | CAP | 5 | 4 | Decrease | Y | RN-19 |   |
| 40130 | II-001 | 2025-11-03 05:18 | 2025-11-03 04:45 | 125 | CAP | 4 | 4 | No change |   | RN-19 |   |
| 40131 | II-001 | 2025-11-03 06:17 | 2025-11-03 06:18 | 139 | CAP | 4 | 4 | No change |   | RN-19 |   |
| 40132 | II-001 | 2025-11-03 09:12 | 2025-11-03 08:17 | 196 | CAP | 4 | 5 | Increase | Y | RN-21 |   |
| 40134 | II-001 | 2025-11-03 10:37 | 2025-11-03 10:12 | 195 | CAP | 5 | 6 | Increase | Y | RN-21 |   |
| 40135 | II-001 | 2025-11-03 11:34 | 2025-11-03 11:37 | 190 | CAP | 6 | 7 | Increase | Y | RN-21 |   |
| 40137 | II-001 | 2025-11-03 13:22 | 2025-11-03 12:34 | 159 | CAP | 7 | 8 | Increase | Y | RN-21 |   |
| 40138 | II-001 | 2025-11-03 14:52 | 2025-11-03 14:22 | 138 | CAP | 8 | 8 | No change |   | RN-21 |   |
| 40139 | II-001 | 2025-11-03 16:02 | 2025-11-03 15:52 | 106 | CAP | 8 | 7 | Decrease | Y | RN-21 |   |
| 40141 | II-001 | 2025-11-03 17:08 | 2025-11-03 17:02 | 99 | CAP | 7 | 6 | Decrease | Y | RN-05 |   |
| 40142 | II-001 | 2025-11-03 18:10 | 2025-11-03 18:08 | 101 | CAP | 6 | 5 | Decrease | Y | RN-21 |   |
| 40143 | II-001 | 2025-11-03 19:14 | 2025-11-03 19:10 | 106 | CAP | 5 | 4 | Decrease | Y | RN-03 |   |
| 40144 | II-001 | 2025-11-03 21:08 | 2025-11-03 20:14 | 138 | CAP | 4 | 4 | No change |   | RN-23 |   |
| 40146 | II-001 | 2025-11-03 22:11 | 2025-11-03 22:08 | 160 | CAP | 4 | 5 | Increase | Y | RN-03 |   |
| 40148 | II-001 | 2025-11-03 23:23 | 2025-11-03 23:11 | 168 | CAP | 5 | 6 | Increase | Y | RN-03 |   |
| 40150 | II-001 | 2025-11-04 00:15 | 2025-11-04 00:23 | 173 | CAP | 6 | 7 | Increase | Y | RN-03 |   |
| 40151 | II-001 | 2025-11-04 01:17 | 2025-11-04 01:15 | 158 | CAP | 7 | 8 | Increase | Y | RN-03 |   |
| 40152 | II-001 | 2025-11-04 02:20 | 2025-11-04 02:17 | 132 | CAP | 8 | 8 | No change |   | RN-03 |   |
| 40154 | II-001 | 2025-11-04 03:29 | 2025-11-04 03:20 | 116 | CAP | 8 | 8 | No change |   | RN-03 |   |
| 40156 | II-001 | 2025-11-04 05:36 | 2025-11-04 05:29 | 94 | CAP | 8 | 7 | Decrease | Y | RN-03 |   |
| 40158 | II-001 | 2025-11-04 06:45 | 2025-11-04 06:36 | 88 | CAP | 7 | 6 | Decrease | Y | RN-03 |   |
| 40159 | II-001 | 2025-11-04 07:51 | 2025-11-04 07:45 | 93 | CAP | 6 | 5 | Decrease | Y | RN-05 |   |
| 40160 | II-001 | 2025-11-04 08:52 | 2025-11-04 08:51 | 103 | CAP | 5 | 4 | Decrease | Y | RN-05 |   |
| 40161 | II-001 | 2025-11-04 10:24 | 2025-11-04 09:52 | 126 | CAP | 4 | 4 | No change |   | RN-21 |   |
| 40163 | II-001 | 2025-11-04 11:26 | 2025-11-04 11:24 | 145 | CAP | 4 | 4 | No change |   | RN-05 |   |
| 40164 | II-001 | 2025-11-04 13:53 | 2025-11-04 13:26 | 179 | CAP | 4 | 5 | Increase | Y | RN-05 |   |
| 40165 | II-001 | 2025-11-04 14:57 | 2025-11-04 14:53 | 186 | CAP | 5 | 6 | Increase | Y | RN-05 |   |
| 40166 | II-001 | 2025-11-04 15:52 | 2025-11-04 15:57 | 181 | CAP | 6 | 7 | Increase | Y | RN-05 |   |
| 40167 | II-001 | 2025-11-04 16:59 | 2025-11-04 16:52 | 167 | CAP | 7 | 8 | Increase | Y | RN-05 |   |
| 40168 | II-001 | 2025-11-04 18:07 | 2025-11-04 17:59 | 147 | CAP | 8 | 8 | No change |   | RN-05 |   |
| 40170 | II-001 | 2025-11-04 19:28 | 2025-11-04 19:07 | 115 | CAP | 8 | 8 | No change |   | RN-15 |   |
| 40172 | II-001 | 2025-11-04 21:32 | 2025-11-04 21:28 | 51 | CAP | 8 | 0 | Infusion off, D50W 25 mL |   | RN-15 |   |
| 40173 | II-001 | 2025-11-04 21:59 | 2025-11-04 21:47 | 74 | CAP | 0 | 0 | Infusion off, recheck |   | RN-15 |   |
| 40174 | II-001 | 2025-11-04 22:33 | 2025-11-04 22:29 | 74 | CAP | 0 | 0 | Infusion off, recheck |   | RN-15 |   |
| 40175 | II-001 | 2025-11-04 23:08 | 2025-11-04 23:03 | 82 | CAP | 0 | 0 | Infusion off, recheck |   | RN-15 |   |
| 40176 | II-001 | 2025-11-04 23:41 | 2025-11-04 23:38 | 95 | CAP | 0 | 0 | Infusion off, recheck |   | RN-15 |   |
| 40177 | II-001 | 2025-11-05 00:19 | 2025-11-05 00:11 | 128 | CAP | 0 | 8 | Resume | Y | RN-15 |   |
| 40178 | II-001 | 2025-11-05 01:27 | 2025-11-05 01:19 | 142 | CAP | 8 | 8 | No change |   | RN-15 |   |
| 40180 | II-001 | 2025-11-05 03:58 | 2025-11-05 03:27 | 105 | CAP | 8 | 7 | Decrease | Y | RN-15 |   |
| 40181 | II-001 | 2025-11-05 05:10 | 2025-11-05 04:58 | 97 | CAP | 7 | 6 | Decrease | Y | RN-15 |   |
| 40183 | II-001 | 2025-11-05 06:24 | 2025-11-05 06:10 | 95 | CAP | 6 | 5 | Decrease | Y | RN-15 |   |
| 40184 | II-001 | 2025-11-05 07:33 | 2025-11-05 07:24 | 107 | CAP | 5 | 4 | Decrease | Y | RN-11 |   |
| 40185 | II-002 | 2025-11-05 09:04 |   | 230 | CAP | 0 | 2.5 | Start infusion | Y | RN-21 |   |
| 40187 | II-002 | 2025-11-05 10:08 | 2025-11-05 10:04 | 302 | CAP | 2.5 | 5.5 | 5 units IVP + increase | Y | RN-21 |   |
| 40188 | II-002 | 2025-11-05 11:12 | 2025-11-05 11:08 | 262 | CAP | 5.5 | 8.5 | Increase | Y | RN-21 |   |
| 40189 | II-002 | 2025-11-05 12:19 | 2025-11-05 12:12 | 231 | CAP | 8.5 | 10.5 | Increase | Y | RN-21 |   |
| 40190 | II-002 | 2025-11-05 13:28 | 2025-11-05 13:19 | 175 | CAP | 10.5 | 11.5 | Increase | Y | RN-21 |   |
| 40191 | II-002 | 2025-11-05 14:41 | 2025-11-05 14:28 | 119 | CAP | 11.5 | 11.5 | No change |   | RN-21 |   |

… (1,946 more rows in the original file)

**Sheet: Feeding\_Dialysis**

| Infusion | Event | Start | End | Reason / detail | Charted by | D10W mL/h |
|---|---|---|---|---|---|---|
| II-001 | FEED HELD | 2025-11-03 14:03 | 2025-11-03 14:31 | Med flush / tube unclog | ICU RN |   |
| II-001 | FEED HELD | 2025-11-04 19:14 | 2025-11-04 23:22 | HD - held by dialysis RN | Dialysis RN |   |
| II-001 | HEMODIALYSIS | 2025-11-04 19:28 | 2025-11-04 23:04 | Scheduled HD, dialysate dextrose 100 mg/dL | Dialysis RN |   |
| II-002 | FEED HELD | 2025-11-05 23:07 | 2025-11-05 23:29 | Turn / linen change | ICU RN |   |
| II-002 | FEED HELD | 2025-11-07 00:14 | 2025-11-07 00:35 | Turn / linen change | ICU RN |   |
| II-003 | FEED HELD | 2025-11-10 19:44 | 2025-11-10 23:44 | HD - held by dialysis RN | Dialysis RN |   |
| II-003 | HEMODIALYSIS | 2025-11-10 19:51 | 2025-11-10 23:26 | Scheduled HD, dialysate dextrose 100 mg/dL | Dialysis RN |   |
| II-003 | FEED HELD | 2025-11-11 01:11 | 2025-11-11 01:39 | Turn / linen change | ICU RN |   |
| II-003 | HEMODIALYSIS | 2025-11-12 19:18 | 2025-11-12 23:06 | Scheduled HD, dialysate dextrose 100 mg/dL; TF left running | Dialysis RN |   |
| II-004 | FEED HELD | 2025-11-13 08:39 | 2025-11-13 08:49 | Med flush / tube unclog | ICU RN |   |
| II-004 | FEED HELD | 2025-11-13 13:31 | 2025-11-13 15:26 | Trach collar trial | RT |   |
| II-005 | FEED HELD | 2025-11-17 09:18 | 2025-11-17 11:08 | Phenytoin susp 1 h before/1 h after | ICU RN |   |
| II-005 | FEED HELD | 2025-11-17 21:23 | 2025-11-17 23:22 | Phenytoin susp 1 h before/1 h after | ICU RN |   |
| II-005 | FEED HELD | 2025-11-18 09:02 | 2025-11-18 11:00 | Phenytoin susp 1 h before/1 h after | ICU RN |   |
| II-005 | FEED HELD | 2025-11-18 20:40 | 2025-11-18 22:50 | Phenytoin susp 1 h before/1 h after | ICU RN |   |
| II-005 | FEED HELD | 2025-11-19 09:00 | 2025-11-19 10:59 | Phenytoin susp 1 h before/1 h after | ICU RN |   |
| II-006 | FEED HELD | 2025-11-21 03:09 | 2025-11-21 03:17 | Turn / linen change | ICU RN |   |
| II-007 | FEED HELD | 2025-11-24 18:27 | 2025-11-24 18:53 | Med flush / tube unclog | ICU RN |   |
| II-007 | FEED HELD | 2025-11-25 09:50 | 2025-11-25 11:11 | Transport off unit | ICU RN |   |
| II-008 | FEED HELD | 2025-11-29 22:47 | 2025-11-29 23:13 | Turn / linen change | ICU RN |   |
| II-008 | FEED HELD | 2025-11-30 14:05 | 2025-11-30 14:32 | Turn / linen change | ICU RN |   |
| II-008 | FEED HELD | 2025-12-01 19:27 | 2025-12-02 00:52 | HD - held by dialysis RN | Dialysis RN |   |
| II-008 | HEMODIALYSIS | 2025-12-01 19:41 | 2025-12-02 00:39 | Scheduled HD, dialysate dextrose 100 mg/dL | Dialysis RN |   |
| II-009 | FEED HELD | 2025-12-04 10:25 | 2025-12-04 10:44 | Med flush / tube unclog | ICU RN |   |
| II-010 | FEED HELD | 2025-12-09 00:24 | 2025-12-09 08:35 | NPO for procedure | ICU RN |   |
| II-010 | D10W INFUSION | 2025-12-09 00:30 | 2025-12-09 08:35 | D10W at feeding rate per telephone order | ICU RN | 55 |
| II-011 | FEED HELD | 2025-12-13 07:56 | 2025-12-13 08:20 | Med flush / tube unclog | ICU RN |   |
| II-012 | FEED HELD | 2025-12-15 13:35 | 2025-12-15 17:35 | HD - held by dialysis RN | Dialysis RN |   |
| II-012 | D10W INFUSION | 2025-12-15 13:40 | 2025-12-15 17:35 | D10W at feeding rate per telephone order | ICU RN | 45 |
| II-012 | HEMODIALYSIS | 2025-12-15 13:48 | 2025-12-15 17:24 | Scheduled HD, dialysate dextrose 100 mg/dL | Dialysis RN |   |
| II-013 | FEED HELD | 2025-12-20 01:20 | 2025-12-20 01:29 | Oral care, suctioning | ICU RN |   |
| II-014 | FEED HELD | 2025-12-23 19:08 | 2025-12-23 23:10 | HD - held by dialysis RN | Dialysis RN |   |
| II-014 | HEMODIALYSIS | 2025-12-23 19:16 | 2025-12-23 22:53 | Scheduled HD, dialysate dextrose 100 mg/dL | Dialysis RN |   |
| II-014 | FEED HELD | 2025-12-24 15:34 | 2025-12-24 15:46 | Bath, HOB flat | ICU RN |   |
| II-014 | FEED HELD | 2025-12-25 01:11 | 2025-12-25 01:24 | Turn / linen change | ICU RN |   |
| II-014 | FEED HELD | 2025-12-25 05:45 | 2025-12-25 06:11 | Bath, HOB flat | ICU RN |   |
| II-014 | HEMODIALYSIS | 2025-12-25 19:24 | 2025-12-25 23:06 | Scheduled HD, dialysate dextrose 100 mg/dL; TF left running | Dialysis RN |   |
| II-015 | FEED HELD | 2025-12-29 14:18 | 2025-12-29 16:56 | Tube dislodged - replacement/KUB | ICU RN |   |
| II-015 | D10W INFUSION | 2025-12-29 14:21 | 2025-12-29 16:56 | D10W at feeding rate per telephone order | ICU RN | 65 |
| II-015 | FEED HELD | 2025-12-29 23:36 | 2025-12-29 23:56 | Bath, HOB flat | ICU RN |   |
| II-015 | FEED HELD | 2025-12-30 07:14 | 2025-12-30 07:28 | Oral care, suctioning | ICU RN |   |
| II-016 | FEED HELD | 2026-01-02 20:43 | 2026-01-02 21:07 | Med flush / tube unclog | ICU RN |   |
| II-017 | FEED HELD | 2026-01-04 21:11 | 2026-01-04 21:39 | Turn / linen change | ICU RN |   |
| II-017 | FEED HELD | 2026-01-05 08:38 | 2026-01-05 10:29 | Phenytoin susp 1 h before/1 h after | ICU RN |   |
| II-017 | FEED HELD | 2026-01-05 21:07 | 2026-01-05 23:03 | Phenytoin susp 1 h before/1 h after | ICU RN |   |
| II-017 | FEED HELD | 2026-01-06 09:22 | 2026-01-06 11:33 | Phenytoin susp 1 h before/1 h after | ICU RN |   |
| II-017 | FEED HELD | 2026-01-06 17:20 | 2026-01-06 17:34 | Bath, HOB flat | ICU RN |   |
| II-017 | FEED HELD | 2026-01-06 20:30 | 2026-01-06 22:21 | Phenytoin susp 1 h before/1 h after | ICU RN |   |
| II-018 | FEED HELD | 2026-01-09 23:39 | 2026-01-10 07:19 | NPO for procedure | ICU RN |   |
| II-019 | FEED HELD | 2026-01-14 19:00 | 2026-01-14 23:10 | HD - held by dialysis RN | Dialysis RN |   |
| II-019 | HEMODIALYSIS | 2026-01-14 19:08 | 2026-01-14 23:01 | Scheduled HD, dialysate dextrose 100 mg/dL | Dialysis RN |   |
| II-019 | FEED HELD | 2026-01-15 09:35 | 2026-01-15 10:01 | Med flush / tube unclog | ICU RN |   |
| II-020 | FEED HELD | 2026-01-21 13:40 | 2026-01-21 15:51 | Trach collar trial | ICU RN |   |
| II-021 | FEED HELD | 2026-01-24 21:08 | 2026-01-24 21:23 | Med flush / tube unclog | ICU RN |   |
| II-021 | FEED HELD | 2026-01-25 10:32 | 2026-01-25 10:53 | Bath, HOB flat | ICU RN |   |
| II-021 | FEED HELD | 2026-01-25 19:14 | 2026-01-25 23:19 | HD - held by dialysis RN | Dialysis RN |   |
| II-021 | HEMODIALYSIS | 2026-01-25 19:20 | 2026-01-25 23:00 | Scheduled HD, dialysate dextrose 100 mg/dL | Dialysis RN |   |
| II-022 | FEED HELD | 2026-01-27 21:05 | 2026-01-27 21:17 | Med flush / tube unclog | ICU RN |   |
| II-023 | FEED HELD | 2026-02-02 06:27 | 2026-02-02 06:52 | Med flush / tube unclog | ICU RN |   |

… (67 more rows in the original file)

**Sheet: Lab**

| Infusion | Collected | Resulted | Glucose | K | HCO3 | Anion gap | Hct % |
|---|---|---|---|---|---|---|---|
| II-001 | 2025-11-03 05:16 | 2025-11-03 06:08 | 127 | 4.6 | 24 | 12 | 27.8 |
| II-001 | 2025-11-04 05:34 | 2025-11-04 06:56 | 90 | 4.7 | 22 | 13 | 28.9 |
| II-001 | 2025-11-05 05:08 | 2025-11-05 05:46 | 98 | 4.6 | 24 | 11 | 28.2 |
| II-002 | 2025-11-06 04:03 | 2025-11-06 04:52 | 112 | 4.1 | 22 | 9 | 31.5 |
| II-002 | 2025-11-06 14:11 | 2025-11-06 14:56 | 151 | 4.4 | 24 | 10 | 32.5 |
| II-002 | 2025-11-07 03:30 | 2025-11-07 04:36 | 133 | 4 | 24 | 8 | 31.6 |
| II-003 | 2025-11-10 06:54 | 2025-11-10 08:03 | 79 | 4.9 | 24 | 14 | 34.6 |
| II-003 | 2025-11-11 04:50 | 2025-11-11 05:39 | 106 | 5.1 | 19 | 11 | 34.9 |
| II-003 | 2025-11-12 03:23 | 2025-11-12 04:01 | 133 | 5 | 21 | 13 | 34.3 |
| II-004 | 2025-11-13 04:30 | 2025-11-13 05:15 | 171 | 3.7 | 23 | 12 | 31.2 |
| II-004 | 2025-11-14 04:57 | 2025-11-14 05:55 | 87 | 4 | 25 | 12 | 30.8 |
| II-005 | 2025-11-17 05:18 | 2025-11-17 06:33 | 110 | 4 | 24 | 9 | 31.9 |
| II-005 | 2025-11-18 05:54 | 2025-11-18 07:10 | 160 | 3.7 | 26 | 8 | 30.6 |
| II-005 | 2025-11-19 05:08 | 2025-11-19 06:12 | 90 | 3.7 | 24 | 10 | 30.8 |
| II-006 | 2025-11-21 04:39 | 2025-11-21 05:26 | 165 | 3.8 | 27 | 12 | 31.2 |
| II-006 | 2025-11-22 04:34 | 2025-11-22 05:47 | 162 | 4.3 | 22 | 12 | 31.5 |
| II-007 | 2025-11-25 05:33 | 2025-11-25 06:16 | 130 | 3.1 | 25 | 12 | 28.1 |
| II-007 | 2025-11-26 04:37 | 2025-11-26 05:30 | 130 | 3.1 | 25 | 11 | 28.3 |
| II-007 | 2025-11-26 15:52 | 2025-11-26 16:57 | 121 | 3.1 | 25 | 11 | 28.2 |
| II-008 | 2025-11-30 05:13 | 2025-11-30 06:18 | 94 | 4 | 20 | 15 | 30.7 |
| II-008 | 2025-12-01 04:54 | 2025-12-01 06:13 | 119 | 4 | 21 | 13 | 31.1 |
| II-008 | 2025-12-02 05:10 | 2025-12-02 06:09 | 134 | 4.5 | 20 | 11 | 30.5 |
| II-009 | 2025-12-04 04:55 | 2025-12-04 06:10 | 164 | 3.3 | 23 | 10 | 35.1 |
| II-009 | 2025-12-05 04:25 | 2025-12-05 05:40 | 142 | 3.5 | 26 | 9 | 35.7 |
| II-010 | 2025-12-08 04:23 | 2025-12-08 05:28 | 127 | 3.2 | 22 | 9 | 31.9 |
| II-010 | 2025-12-09 05:09 | 2025-12-09 06:04 | 184 | 3.6 | 23 | 11 | 32.2 |
| II-010 | 2025-12-10 03:24 | 2025-12-10 04:18 | 144 | 3.3 | 27 | 11 | 31.4 |
| II-011 | 2025-12-10 23:32 | 2025-12-11 00:40 | 59 | 3.5 | 26 | 8 | 29 |
| II-011 | 2025-12-11 04:50 | 2025-12-11 05:34 | 98 | 3.7 | 25 | 8 | 29.2 |
| II-011 | 2025-12-11 16:33 | 2025-12-11 17:19 | 119 | 3.5 | 25 | 12 | 29.8 |
| II-011 | 2025-12-12 05:16 | 2025-12-12 06:11 | 117 | 3.5 | 26 | 10 | 29.5 |
| II-011 | 2025-12-12 17:33 | 2025-12-12 18:20 | 115 | 3.6 | 23 | 9 | 30 |
| II-011 | 2025-12-13 06:15 | 2025-12-13 07:04 | 115 | 3.4 | 25 | 12 | 29.4 |
| II-012 | 2025-12-15 04:31 | 2025-12-15 05:43 | 121 | 5.1 | 21 | 15 | 27.4 |
| II-012 | 2025-12-16 05:09 | 2025-12-16 06:24 | 111 | 4.9 | 19 | 12 | 27 |
| II-013 | 2025-12-19 04:49 | 2025-12-19 05:54 | 143 | 4.4 | 23 | 8 | 31.3 |
| II-013 | 2025-12-19 14:26 | 2025-12-19 15:17 | 82 | 4 | 22 | 10 | 31.7 |
| II-013 | 2025-12-20 05:01 | 2025-12-20 06:26 | 97 | 4.1 | 26 | 9 | 32 |
| II-014 | 2025-12-23 06:18 | 2025-12-23 07:30 | 78 | 5.1 | 21 | 14 | 27.6 |
| II-014 | 2025-12-23 15:21 | 2025-12-23 15:59 | 141 | 5 | 23 | 13 | 26.6 |
| II-014 | 2025-12-24 04:44 | 2025-12-24 05:43 | 104 | 5.3 | 24 | 14 | 26.4 |
| II-014 | 2025-12-25 05:19 | 2025-12-25 06:33 | 111 | 5.4 | 19 | 14 | 27.2 |
| II-014 | 2025-12-25 16:17 | 2025-12-25 17:37 | 114 | 5.2 | 24 | 9 | 27.5 |
| II-015 | 2025-12-29 04:59 | 2025-12-29 05:44 | 154 | 4 | 25 | 9 | 28.4 |
| II-015 | 2025-12-29 17:00 | 2025-12-29 17:45 | 95 | 4.3 | 25 | 9 | 29 |
| II-015 | 2025-12-30 04:37 | 2025-12-30 05:45 | 118 | 3.9 | 23 | 12 | 28.5 |
| II-016 | 2026-01-02 05:18 | 2026-01-02 06:16 | 90 | 4.1 | 24 | 12 | 31.9 |
| II-016 | 2026-01-03 05:18 | 2026-01-03 06:05 | 145 | 4.1 | 22 | 11 | 33.2 |
| II-017 | 2026-01-05 05:22 | 2026-01-05 06:41 | 140 | 3.5 | 25 | 12 | 27.7 |
| II-017 | 2026-01-06 06:23 | 2026-01-06 07:13 | 140 | 3.7 | 23 | 10 | 28.3 |
| II-018 | 2026-01-09 04:46 | 2026-01-09 05:55 | 80 | 3.2 | 25 | 10 | 28.3 |
| II-018 | 2026-01-09 14:08 | 2026-01-09 14:49 | 154 | 3.3 | 24 | 11 | 29.2 |
| II-018 | 2026-01-10 05:01 | 2026-01-10 06:19 | 116 | 3.3 | 24 | 10 | 28.6 |
| II-018 | 2026-01-11 04:03 | 2026-01-11 05:07 | 124 | 2.9 | 27 | 10 | 29.4 |
| II-019 | 2026-01-14 05:09 | 2026-01-14 06:31 | 108 | 5.5 | 23 | 11 | 29.1 |
| II-019 | 2026-01-14 15:04 | 2026-01-14 15:43 | 148 | 4.9 | 24 | 11 | 28.5 |
| II-019 | 2026-01-15 04:39 | 2026-01-15 05:44 | 199 | 5.3 | 20 | 11 | 29.4 |
| II-019 | 2026-01-15 14:54 | 2026-01-15 15:46 | 123 | 5.2 | 24 | 8 | 29.6 |
| II-020 | 2026-01-21 04:15 | 2026-01-21 04:58 | 124 | 3.9 | 25 | 12 | 30.9 |

… (84 more rows in the original file)

## 03\_Safety\_event\_reports.pdf

[Open the file](inputs/03_Safety_event_reports.pdf) · PDF, 10 KB

```
--- page 1 of 5 ---
Confidential patient safety work product
Page 1
Safety event reports: hypoglycemia on insulin infusion
Catawba Crest Specialty Hospital, High Observation Unit. Reports filed 11/01/2025 to 04/30/2026. Printed
05/07/2026 by K. Spencer for the Nursing Practice Council. Confidential peer review and patient safety work
product.
Report
Event date and time
Glucose
Assigned category
SE-25-1187
11/04/2025 2132
51
Monitoring / delay
SE-25-1243
11/18/2025 2316
51
Monitoring / delay
SE-25-1356
12/18/2025 1733
66
Monitoring / delay
SE-26-0031
01/10/2026 0323
48
Monitoring / delay
SE-26-0142
02/08/2026 0027
65
Patient condition
SE-26-0238
03/11/2026 0240
67
Patient condition
SE-26-0255
03/17/2026 2044
51
Monitoring / delay
SE-26-0301
04/01/2026 2357
62
Medication / wrong rate
Total reports: 8. Severity: 8 of 8 temporary harm or no harm. Categories are assigned by the unit manager after
review.

--- page 2 of 5 ---
Confidential patient safety work product
Page 2
Report SE-25-1187
Event type
Hypoglycemia, insulin infusion
Infusion reference
II-001
Date and time of event
11/04/2025 2132
Location
HOU
Reported by
RN-15
Glucose
51 mg/dL
Previous glucose
115 mg/dL at 1928
Insulin rate at time of event
8 units/h
What happened (reporter)
Patient found diaphoretic and slow to respond. Glucose 51. Infusion stopped, D50
given. Patient was on dialysis at the time. Took until after midnight to get above 100. No
seizure. On-call provider notified 2150, called back 2218.
Manager review (T. Mensah)
Two hours between glucose checks on a patient receiving IV insulin. Delay in
monitoring.
Category
Monitoring / delay
Action taken
RN counseled on frequency of monitoring.
Reviewed
11/07/2025
Report SE-25-1243
Event type
Hypoglycemia, insulin infusion
Infusion reference
II-005
Date and time of event
11/18/2025 2316
Location
HOU
Reported by
RN-03
Glucose
51 mg/dL
Previous glucose
113 mg/dL at 2107
Insulin rate at time of event
8 units/h
What happened (reporter)
Glucose 51 on scheduled check. Treated per protocol. Patient has anoxic injury so no
change in exam could be seen. Tube feeding had been off for the 2200 phenytoin and
was restarted at 2250.
Manager review (T. Mensah)
More than two hours since last check. Delay in monitoring.
Category
Monitoring / delay
Action taken
RN counseled. Added to January education list.
Reviewed
11/22/2025

--- page 3 of 5 ---
Confidential patient safety work product
Page 3
Report SE-25-1356
Event type
Hypoglycemia, insulin infusion
Infusion reference
II-013
Date and time of event
12/18/2025 1733
Location
HOU
Reported by
RN-08
Glucose
66 mg/dL
Previous glucose
167 mg/dL at 1415
Insulin rate at time of event
9 units/h
What happened (reporter)
Glucose 66. I was in the rapid response in bed 4 from about 1500 and then transported.
Check was due around 1515 and I did not hand it off. Rate had just gone up at 1415.
Manager review (T. Mensah)
Hourly check missed for two hours while RN was at a rapid response.
Category
Monitoring / delay
Action taken
Charge nurse to reassign due checks during a rapid response.
Reviewed
12/23/2025
Report SE-26-0031
Event type
Hypoglycemia, insulin infusion
Infusion reference
II-018
Date and time of event
01/10/2026 0323
Location
HOU
Reported by
RN-19
Glucose
48 mg/dL
Previous glucose
116 mg/dL at 2312
Insulin rate at time of event
9 units/h
What happened (reporter)
Glucose 48, repeat 68 after first D50, second D50 given. NPO since midnight for PEG
revision. Went low again at 0738 (68) after drip was restarted. Case delayed 2 hours.
Manager review (T. Mensah)
Four hours between checks overnight. Delay in monitoring.
Category
Monitoring / delay
Action taken
RN counseled. Recommend hourly checks for all patients.
Reviewed
01/16/2026

--- page 4 of 5 ---
Confidential patient safety work product
Page 4
Report SE-26-0142
Event type
Hypoglycemia, insulin infusion
Infusion reference
II-025
Date and time of event
02/08/2026 0027
Location
HOU
Reported by
RN-03
Glucose
65 mg/dL
Previous glucose
122 mg/dL at 2317
Insulin rate at time of event
11.5 units/h
What happened (reporter)
Glucose 65. D50 given. Restarted at 0150. Low again at 0507 (63). Checks were on
time. Patient new on drip since 1900.
Manager review (T. Mensah)
Brittle patient. Protocol followed.
Category
Patient condition
Action taken
None.
Reviewed
02/11/2026
Report SE-26-0238
Event type
Hypoglycemia, insulin infusion
Infusion reference
II-033
Date and time of event
03/11/2026 0240
Location
HOU
Reported by
RN-12
Glucose
67 mg/dL
Previous glucose
416 mg/dL at 0128
Insulin rate at time of event
9.5 units/h
What happened (reporter)
Glucose 416 at 0128 after being 134 two hours before. Gave 5 units IV push and went
up by 3 per protocol. Next glucose 67. Patient is on PN through the PICC. Pharmacy
called to ask about PN contents, no error found.
Manager review (T. Mensah)
Exaggerated response to insulin. Protocol followed.
Category
Patient condition
Action taken
None. PN bag checked by Pharmacy, contents correct.
Reviewed
03/15/2026

--- page 5 of 5 ---
Confidential patient safety work product
Page 5
Report SE-26-0255
Event type
Hypoglycemia, insulin infusion
Infusion reference
II-035
Date and time of event
03/17/2026 2044
Location
HOU
Reported by
RN-23
Glucose
51 mg/dL
Previous glucose
121 mg/dL at 1832
Insulin rate at time of event
7 units/h
What happened (reporter)
Glucose 51 while on dialysis. Pale and sweaty, improved after D50. Feeding was off. I
was not told when it was stopped.
Manager review (T. Mensah)
Two hours between checks. Delay in monitoring. Communication with dialysis also
noted.
Category
Monitoring / delay
Action taken
RN counseled. Discussed with dialysis manager.
Reviewed
03/22/2026
Report SE-26-0301
Event type
Hypoglycemia, insulin infusion
Infusion reference
II-040
Date and time of event
04/01/2026 2357
Location
HOU
Reported by
RN-06
Glucose
62 mg/dL
Previous glucose
74 mg/dL at 2245
Insulin rate at time of event
12 units/h
What happened (reporter)
Glucose 62. Looking back, at 2245 the glucose was 74 and the rate was changed from
10 to 12. It should have gone down to 9. Second RN had verified.
Manager review (T. Mensah)
Rate changed in wrong direction. Second RN verification did not catch it.
Category
Medication / wrong rate
Action taken
Both RNs reviewed the event with manager.
Reviewed
04/07/2026
```

## 04\_Reviewer\_comments.docx

[Open the file](inputs/04_Reviewer_comments.docx) · Word document, 39 KB

#### CC-PR-014 Insulin Infusion: comments received for the 2026 revision

Copied from email and the comment form without editing. Kelly Spencer, 05/11/2026.

[TABLE]

## 05\_NSG-PR-031\_Enteral\_Feeding.pdf

[Open the file](inputs/05_NSG-PR-031_Enteral_Feeding.pdf) · PDF, 4 KB

```
NSG-PR-031 Rev. 7  |  Printed copies are uncontrolled
Page 1
Continuous Enteral Feeding, Adult
Number
NSG-PR-031
Revision / effective
7 / 08/04/2025
Owner
Clinical Nutrition (B. McCoy) with Nursing
Next review
08/2027
1. Starting and advancing
Confirm tube position by radiograph before first use. Start at 20 mL/h and advance by 10 mL/h every 4 hours to the
goal rate ordered. Keep the head of bed at 30 degrees or higher.
2. Interruptions
The nurse may hold feeding for the reasons below without an order.
Reason
When to hold
When to resume
Turning, bathing, linen change with head of
bed flat
At start
As soon as head of bed is raised
Phenytoin suspension by tube
1 hour before dose
1 hour after dose
Procedure with sedation or airway
manipulation
Midnight before, or 8 hours before
scheduled time
On return, when provider confirms
Trach collar trial, first two hours of each new
trial step
At start
After 2 hours if tolerated
Transport off unit
15 minutes before
On return
Hemodialysis
Per dialysis contractor procedure
Per dialysis contractor procedure
Vomiting, or gastric residual above 500 mL
At once
Provider decides
Tube displaced or clogged
At once
After position is confirmed
Resume at the rate in use before the hold. Do not increase the rate to make up lost volume unless the dietitian has
ordered volume-based feeding.
3. Notify the provider
Notify the provider if feeding is held for more than 4 hours for any reason other than a planned procedure.
4. Flushes and medications
Flush with 30 mL water every 4 hours and before and after each medication. Give each medication separately. Do
not add medication to the formula.
5. Documentation
Chart the start and end of each hold and the reason. Dialysis nurses chart holds during treatment in the dialysis
record, which crosses to the EHR when the treatment is closed.
6. Formula reference, HOU formulary
Formula
kcal/mL
Carbohydrate g/L
Protein g/L
Typical use
Novasure 1.5
1.5
198
63
Standard
Novasure Peptide 1.5
1.5
186
68
Malabsorption
DiaBalance 1.5
1.5
131
75
Lower carbohydrate
RenaVive 1.8
1.8
162
81
Dialysis, fluid restriction
```

## 06\_ADM-PL-002\_Clinical\_Protocols.pdf

[Open the file](inputs/06_ADM-PL-002_Clinical_Protocols.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
ADM-PL-002 Rev. 9  |  Printed copies are uncontrolled
Page 1
Development, Review and Approval of Clinical Protocols
Number
ADM-PL-002
Revision / effective
9 / 01/06/2025
Owner
Clinical Quality (K. Spencer)
1. Scope
This policy applies to every document that allows a nurse to start, adjust or stop a treatment without a new order
for each step.
2. What a protocol must do
•
Meet the accreditation, CMS and North Carolina requirements in force for nurse-managed and titrated
medications.
•
Work on every shift with the staff and equipment the unit has.
•
State who it applies to and who is excluded.
•
Say plainly when the nurse must call the provider, and what the nurse does in the meantime.
•
Rest on current published evidence. Cite the source beside the step it supports. Where the evidence is weak or
the hospital is relying on its own data, say so.
3. Format
•
Microsoft Word. No more than six pages, including attachments. Minimum type size 10 point; 9 point is
permitted in tables.
•
Header block with number, revision, owner, effective date and approvals. Leave the effective date blank until
the Medical Executive Committee has approved.
•
A protocol that includes a rate table or algorithm must carry it as a one-page bedside card that can be used
without the rest of the document.
•
Follow the hospital list of abbreviations not to be used.
4. Review of a protocol in use
The reviewer compares the protocol with what happened to patients, not only with whether it was followed. The
review states the number and rate of adverse events, the cause of each, and whether the protocol, its use, or
something outside it was responsible.
For glucose management the following definitions apply:
Term
Definition
Hypoglycemia
Any glucose below 70 mg/dL, by meter or laboratory, during the infusion
Severe hypoglycemia
Any glucose below 54 mg/dL
Event
Begins with the first result below 70 and ends with the first result of 100 or above. Further
results below 70 before that point belong to the same event. A result below 70 after that point is
a new event.
Event rate
Events per 1,000 infusion hours (start to stop of infusion)
5. Comments
Every comment received in the comment period is answered in writing as accepted, accepted with changes, or
declined, with the reason.

--- page 2 of 2 ---
ADM-PL-002 Rev. 9  |  Printed copies are uncontrolled
Page 2
6. Related documents
A protocol may not conflict with another hospital document. Where a change requires a change elsewhere, the
reviewer lists the document, the wording affected and its owner.
7. Approval
Type of protocol
Approval, in order
Nursing practice only, no medication or medical
order
Nursing Practice Council
Includes any medication, fluid or medical order
Nursing Practice Council, then Pharmacy and Therapeutics
Committee, then Medical Executive Committee
Affects a contracted service
As above, with written notice to the contractor at least 30 days before
it takes effect
Each approved protocol is reviewed again at 6 months if it was changed because of patient harm, and otherwise
every 2 years.
```

## 07\_Pharmacy\_memo\_RX-26-031.docx

[Open the file](inputs/07_Pharmacy_memo_RX-26-031.docx) · Word document, 38 KB

#### Memorandum RX-26-031

| To      | Kelly Spencer, Nursing Practice Council                  |
|---------|----------------------------------------------------------|
| From    | Soo-ah Wheeler, PharmD, Director of Pharmacy             |
| Date    | April 29, 2026                                           |
| Subject | Insulin infusion: pump library entry and dextrose supply |

This is the information you asked for ahead of the CC-PR-014 revision.

##### Smart pump library, profile HOU-ADULT, version 11.2

| **Field**              | **Setting**                                     |
|------------------------|-------------------------------------------------|
| Drug entry             | Insulin regular 100 units / 100 mL 0.9% NaCl    |
| Dose unit              | units/h                                         |
| Rate increment         | 0.1 units/h                                     |
| Soft maximum           | 10 units/h (pump alerts, nurse may override)    |
| Hard maximum           | 15 units/h (pump will not accept a higher rate) |
| Bolus from pump        | Disabled                                        |
| Bag expiry once spiked | 24 hours                                        |

The library is locked. The next release is September 14, 2026, and the change list for it closed on April 17. Anything the Council approves in June has to run on the settings above until then.

##### Dextrose

- Dextrose 50% 50 mL syringes are on manufacturer allocation through at least August. HOU receives 10 per week.

- Dextrose 10% in water is in good supply: 250 mL, 500 mL and 1,000 mL bags, stocked in the HOU cabinet. It may be given through a peripheral line.

- Dextrose 10% is not on override. Nurses need an order, or a protocol approved by P&T and the MEC, to remove it.

##### Phenytoin

We have two to three patients a month in HOU on phenytoin suspension by tube. Hold times come from NSG-PR-031. Pharmacy can review individual patients for IV fosphenytoin or levetiracetam on request of the provider.

## 08\_LAB-POC-012\_Glucose\_testing.pdf

[Open the file](inputs/08_LAB-POC-012_Glucose_testing.pdf) · PDF, 3 KB

```
LAB-POC-012 v5
Page 1
Point-of-care glucose: HOU reference sheet
Laboratory Services, document LAB-POC-012, version 5, 02/02/2026. Prepared by Linda Reed, MT(ASCP),
Point-of-Care Testing Coordinator.
1. Glucose meter (GlucoLine Pro, 6 meters in HOU)
Item
Manufacturer specification
Specimen
Capillary, venous or arterial whole blood
Measuring range
20 to 600 mg/dL
Hematocrit range
25% to 60%. Results outside this range are not valid. Low hematocrit gives falsely high
glucose.
Limitation
Do not use capillary specimens from patients with reduced peripheral blood flow, for example
shock, vasopressor therapy or severe edema.
Result time
About 10 seconds
Expected agreement
Within 12 mg/dL of laboratory when laboratory glucose is below 75, and within 12% at 75 or
above, for 95% of results
2. Blood gas analyzer (Respiratory Therapy, HOU workroom)
Item
Detail
Specimen
Arterial or central venous whole blood, heparinized syringe, 1 mL
Glucose
Reported with every gas. Verified against the main laboratory 10/2025, mean difference 1
mg/dL
Hematocrit range
12% to 70%
Availability
24 hours. RT or any RN with analyzer sign-on (19 HOU nurses)
Result time
About 3 minutes from sample
3. Main laboratory glucose
Item
Detail
Method
Hexokinase, plasma
Turnaround
Reported in the EHR. Median collection-to-result time is available from the laboratory system
on request.
Critical values called to the
unit
Below 50 or above 450 mg/dL. Other results are posted to the EHR without a call.
4. Meter maintenance
Two levels of control every 24 hours. Meters lock out if control is missed. Dock after each use so that results cross
to the flowsheet. Call extension 4418 for a replacement meter.
```

## 09\_Mensah\_email\_nurse\_time.eml

[Open the file](inputs/09_Mensah_email_nurse_time.eml) · email, 2 KB

```
From: Tyrone Mensah <tmensah@catawbacrest-hospital.org>
To: Kelly Spencer <kspencer@catawbacrest-hospital.org>
Cc: Frances Flores <fflores@catawbacrest-hospital.org>
Date: Wed, 06 May 2026 16:47:00 -0400
Subject: Insulin infusion revision: nurse time

Kelly,

You asked what the unit can absorb if the insulin infusion protocol changes.

HOU has 12 beds. We staff four RNs on days (1 to 3) and three on nights (1 to 4). There is no plan to add positions this fiscal year.

We timed insulin infusion work over two weeks in March (61 observations, all shifts):

  Glucose check, including walking to the meter and charting    4 minutes
  Rate change at the pump, including charting                   2 minutes
  Independent double check, including finding the second RN     5 minutes (both nurses' time)
  Hanging D10W when feeding is held                             6 minutes

These are separate. A check that leads to a verified rate change is 4 + 2 + 5.

The most I can staff for is an average of 75 minutes per infusion per 12-hour shift. I would ask that whatever goes to the Council stay within that figure and that the arithmetic be shown. If it goes over on paper it will go over at 0300, and the checks will be what slips.

I have no objection to hourly checks where they are needed. I do not think we can do hourly checks for everyone and keep everything else we do now.

Tyrone

Tyrone Mensah, BSN, RN
Nurse Manager, High Observation Unit
Catawba Crest Specialty Hospital
```

## 10\_NPC\_minutes\_2026-02-10.docx

[Open the file](inputs/10_NPC_minutes_2026-02-10.docx) · Word document, 38 KB

#### Nursing Practice Council: minutes of February 10, 2026

Conference Room B, 1400 to 1510. Present: Kelly Spencer (chair), Frances Flores, Tyrone Mensah, Gary Vargas, Bernice McCoy, Soo-ah Wheeler. By telephone: Stephen Hawkins. Excused: Linda Reed.

[TABLE]

Next meeting March 10, 2026. Recorded by K. Spencer.
