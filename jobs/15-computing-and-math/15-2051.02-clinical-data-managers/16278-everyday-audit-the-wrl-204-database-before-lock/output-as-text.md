# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WRL-204\_QC\_Audit\_Report.docx

[Open the file](output/WRL-204_QC_Audit_Report.docx) · Word document, 43 KB

| **Study**            | TideWrap home compression system in arm lymphedema after breast cancer treatment: 12-week post-market study |
|----------------------|-------------------------------------------------------------------------------------------------------------|
| **Database audited** | Export of 10-AUG-2026 17:05, all 46 enrolled subjects                                                       |
| **Request**          | Ticket CLN-0418, opened 12-AUG-2026                                                                         |
| **Companion record** | WRL-204_QC_Findings_Log.xlsx (findings QC-01 to QC-11, error rates, field-by-field comparison)              |

[TABLE]

#### 1. Scope and sample

Nancy Ray drew eight of the 46 enrolled subjects at random within site on 10-AUG-2026: 01‑004, 01‑009, 01‑017, 02‑003, 02‑011, 02‑014, 03‑002 and 03‑008. All 71 of their CRF pages were audited. They hold 87 records and 1,138 fields. Subject 01-017 withdrew before Week 12 and has no Week 12 page.

#### 2. Method

Every page was read and its values recorded before the database values were looked at. The two were then compared field by field for every ON_CRF field. The source was the CRF as amended by closed DCFs. Entries made as DM-WI-07 directs were accepted, such as site cross-outs, spelled-out abbreviations, a corrected drug name and pounds converted to kilograms. Each disagreement was then checked again on the scan. Every entry in the export was made by MSANDERS or VSULLIVAN, so the auditor entered none of it.

#### 3. Results against the criteria

| **Field class**  | **Fields audited** | **Errors** | **Error rate** | **Criterion** | **Result**  |
|------------------|--------------------|------------|----------------|---------------|-------------|
| **Critical**     | 302                | 5          | 1.66%          | No errors     | **Not met** |
| **Non-critical** | 836                | 6          | 0.72%          | 1.00% or less | **Met**     |
| **All fields**   | 1,138              | 11         | 0.97%          | None set      |             |

| **Form**                           | **Records** | **Critical fields** | **Errors** | **Rate**  | **Non-critical fields** | **Errors** | **Rate**  |
|------------------------------------|-------------|---------------------|------------|-----------|-------------------------|------------|-----------|
| F01 Enrollment and Eligibility     | 8           | 16                  | 1          | 6.25%     | 136                     | 0          | 0.00%     |
| F02 Medical and Lymphedema History | 8           | 8                   | 0          | 0.00%     | 112                     | 1          | 0.89%     |
| F03 Baseline Visit                 | 8           | 80                  | 1          | 1.25%     | 64                      | 0          | 0.00%     |
| F04 Device Dispensing              | 8           | 0                   | 0          | n/a       | 56                      | 1          | 1.79%     |
| F05 Follow-up Visit                | 15          | 150                 | 1          | 0.67%     | 180                     | 2          | 1.11%     |
| F06 Concomitant Medications        | 24          | 0                   | 0          | n/a       | 216                     | 2          | 0.93%     |
| F07 Adverse Events                 | 8           | 40                  | 2          | 5.00%     | 32                      | 0          | 0.00%     |
| F08 End of Study                   | 8           | 8                   | 0          | 0.00%     | 40                      | 0          | 0.00%     |
| **All forms**                      | **87**      | **302**             | **5**      | **1.66%** | **836**                 | **6**      | **0.72%** |

The 1.00% limit applies to all non-critical fields together. On their own, Forms 04 and 05 are above it, on one and two errors.

#### 4. Findings

| **No.** | **Subject** | **Form, visit or line**     | **Field** | **Critical** | **CRF or DCF** | **Database** | **Type of error**      |
|---------|-------------|-----------------------------|-----------|--------------|----------------|--------------|------------------------|
| QC-01   | 01-004      | F06 line 1, letrozole       | CMDOSE    | N            | 2.5            | 25           | Decimal point omitted  |
| QC-02   | 01-009      | F02                         | NODES     | N            | 14             | 4            | Digit omitted          |
| QC-03   | 01-009      | F03 Baseline                | A20       | **Y**        | 28.4           | 24.8         | Digits transposed      |
| QC-04   | 01-017      | F04                         | SERIAL    | N            | TW2-04187      | TW2-04178    | Digits transposed      |
| QC-05   | 02-003      | F07 line 1, skin irritation | AEREL     | **Y**        | 2 (DCF-024)    | 1            | Closed DCF not applied |
| QC-06   | 02-011      | F05 Week 4                  | SESSN     | N            | 51             | blank        | Value not entered      |
| QC-07   | 02-011      | F05 Week 12                 | A10       | **Y**        | 22.5           | 25.2         | Digits transposed      |
| QC-08   | 02-014      | F06 line 2, metformin       | CMFREQ    | N            | BID            | QD           | Wrong code             |
| QC-09   | 03-002      | F01                         | ICDT      | **Y**        | 21-JAN-2026    | 27-JAN-2026  | Wrong digit            |
| QC-10   | 03-002      | F05 Week 4                  | HR        | N            | 76             | 67           | Digits transposed      |
| QC-11   | 03-008      | F07 line 2, cellulitis      | AETERM    | **Y**        | Full record    | No record    | AE not entered         |

**Arm circumferences.** Both errors change the primary endpoint, and both make the device look less effective than the CRFs show. The export should not be used for the endpoint analysis. Changes below are in percentage points, from unrounded values.

| **Subject** | **Excess arm volume affected** | **As entered** | **Corrected** | **Change, baseline to Week 12, as entered** | **Change, baseline to Week 12, corrected** |
|-------------|--------------------------------|----------------|---------------|---------------------------------------------|--------------------------------------------|
| 01-009      | Baseline                       | 8.9%           | 15.8%         | -1.4 points                                 | -8.3 points                                |
| 02-011      | Week 12                        | 12.9%          | 8.3%          | -5.2 points                                 | -9.9 points                                |

**Adverse events.** The CRFs and DCFs for these eight subjects show five events possibly related or related to the device. The database has one of them as not related (QC-05) and is missing another altogether (QC-11). The missing event is a moderate cellulitis of the left forearm, 04-MAY-2026 to 14-MAY-2026, not serious, with device use interrupted. The Quality Manager should confirm it was assessed in the safety and complaint records.

**Consent date.** The correct date and the entered date both fall before the baseline visit of 28-JAN-2026.

#### 5. Pattern and likely cause

The errors are spread across all eight subjects, all three sites and both entry staff. Of the ten errors in entered records, six are on MSANDERS records (723 fields, 0.83%) and four on VSULLIVAN records (406 fields, 0.99%). This points to the process, not to one person.

- **Single entry with no second reader.** Four of the 11 errors are transposed digits, and most of the rest are slips of the same kind. DM-WI-07 has the same person enter the page and look it over, and that check tends to miss one’s own slips.

- **DCF logged as done, but not done.** The log says MSANDERS updated AEREL for DCF-024 on 21-MAY-2026. The record shows no change since entry. All 31 closed DCFs in the study were compared with the export, and this is the only one whose answer is missing.

- **No count of log lines.** Nothing in DM-WI-07 asks for log lines on the page to be counted against records entered. For 03-008, the database holds the Week 12 answer “new adverse event: Yes” and the cephalexin given for cellulitis, but not the event.

#### 6. Follow-up required before lock

| **Step**          | **Work**                                                                                                                                         | **Amount**                                            |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|
| **1. Correct**    | Correct the 11 errors from the findings log. A second person checks each one.                                                                    | 10 fields to correct, 1 AE record to add              |
| **2. Check 100%** | Other 38 subjects, against the CRFs and closed DCFs:                                                                                             |                                                       |
|                   | Consent date, Form 01                                                                                                                            | 38 pages, 38 fields                                   |
|                   | Arm circumferences, Form 03 (38 pages) and Form 05 (73 pages)                                                                                    | 111 pages, 1,110 fields                               |
|                   | Adverse events, Form 07, including logs marked NONE                                                                                              | 38 pages, 180 fields in 36 records                    |
|                   | **Total**                                                                                                                                        | **187 pages, 1,328 fields**                           |
| **3. New sample** | Correct and check what step 2 finds and take a fresh export. Nancy Ray draws eight of the 38 subjects, and every page is audited under the plan. | About 71 pages and 1,140 fields, going by this sample |

Page and record counts come from the export, so any record missing from the database will add to them. The closed DCFs for the 38 subjects (25) have already been compared with the 10-AUG-2026 export and all their answers are there. If the new sample finds a critical error, the plan requires step 2 for that field group and another sample.

**Two decisions are needed to start.** (1) Who does step 2. I recommend someone other than the two people who entered the data. (2) Authority for the corrections. DM-WI-07 allows changes after entry only from a closed DCF, but these are our entry errors and need no site query. I recommend that the Quality Manager accept this signed report and its findings log as the authority.

#### 7. Open DCFs

| **DCF** | **Subject**        | **Field**         | **Sent**    | **Question to site**                                  |
|---------|--------------------|-------------------|-------------|-------------------------------------------------------|
| DCF-029 | 03-008 (in sample) | F05 Week 12 LDEX  | 29-JUN-2026 | L-Dex score is blank. Was it measured?                |
| DCF-030 | 02-013             | F08 PISIGDT       | 07-JUL-2026 | Investigator signature not legible. Re-sign and date. |
| DCF-033 | 03-011             | F06 line 1 CMINDC | 14-JUL-2026 | Indication for tamoxifen not legible.                 |

None is on a critical field and none is counted as an error. Each should be answered, or accepted as unanswerable and documented, before lock. Also outside the sample, subject 02-008 (lost to follow-up) has no reason for non-completion in the database and no DCF asking for it. Please have that Form 08 page looked at during step 2.

#### 8. Conclusion on readiness for lock

The critical criterion was not met, so under section 7 of the plan the database is **not released for lock**. It can be released once the three steps in section 6 are complete and the new sample meets both criteria. A new lock date should be set once step 2 is staffed. The primary endpoint analysis should wait for the locked database.

| **Role**                        | **Name**       | **Signature** | **Date** |
|---------------------------------|----------------|---------------|----------|
| Auditor, Clinical Data Manager  |                |               |          |
| Director of Clinical Operations | Monique Kelley |               |          |
| Quality Manager                 | Wayne Long     |               |          |

## WRL-204\_QC\_Findings\_Log.xlsx

[Open the file](output/WRL-204_QC_Findings_Log.xlsx) · Excel workbook, 64 KB

**Sheet: Findings log**

| WRL-204 Database QC Audit: Findings Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QC Plan DM-QC-204 v1.0  \|  Database export 10-AUG-2026 17:05  \|  Ticket CLN-0418  \|  8 subjects, 71 CRF pages  \|  11 errors: 5 critical, 6 non-critical |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Finding no. | Subject | Form | Visit or line | Field | Critical? | CRF or DCF value | Database value | Type of error | Entered by | Date entered | Scan PDF page | Correction needed | Corrected by / date | Checked by / date |
| QC-01 | 01-004 | F06 | Line 1 | CMDOSE | N | 2.5 | 25 | Decimal point omitted | MSANDERS | 04-MAY-2026 | 7 | Change CMDOSE (letrozole) to 2.5. |   |   |
| QC-02 | 01-009 | F02 | Screening / Baseline | NODES | N | 14 | 4 | Digit omitted | MSANDERS | 24-FEB-2026 | 11 | Change NODES to 14. |   |   |
| QC-03 | 01-009 | F03 | Baseline | A20 | Y | 28.4 | 24.8 | Digits transposed | VSULLIVAN | 24-FEB-2026 | 12 | Change A20 to 28.4. Check that the derived fields update (expected VOLA 2638, EXCPCT 15.8). |   |   |
| QC-04 | 01-017 | F04 | Baseline | SERIAL | N | TW2-04187 | TW2-04178 | Digits transposed | MSANDERS | 20-APR-2026 | 22 | Change SERIAL to TW2-04187. |   |   |
| QC-05 | 02-003 | F07 | Line 1 | AEREL | Y | 2 (DCF-024; CRF shows 1) | 1 | Closed DCF not applied | MSANDERS | 08-MAY-2026 | 34 | Change AEREL to 2 (Possibly related) per DCF-024. Correct the DCF log too: it shows this update as made by MSANDERS on 21-MAY-2026, but the record has never been changed. |   |   |
| QC-06 | 02-011 | F05 | Week 4 | SESSN | N | 51 | (blank) | Value not entered | VSULLIVAN | 27-APR-2026 | 40 | Enter SESSN 51. |   |   |
| QC-07 | 02-011 | F05 | Week 12 | A10 | Y | 22.5 | 25.2 | Digits transposed | VSULLIVAN | 23-JUN-2026 | 41 | Change A10 to 22.5. Check that the derived fields update (expected VOLA 2356, EXCPCT 8.3). |   |   |
| QC-08 | 02-014 | F06 | Line 2 | CMFREQ | N | BID | QD | Wrong code | VSULLIVAN | 13-JUL-2026 | 51 | Change CMFREQ (metformin) to BID. |   |   |
| QC-09 | 03-002 | F01 | Screening / Baseline | ICDT | Y | 21-JAN-2026 | 27-JAN-2026 | Wrong digit | MSANDERS | 04-FEB-2026 | 54 | Change ICDT to 21-JAN-2026. |   |   |
| QC-10 | 03-002 | F05 | Week 4 | HR | N | 76 | 67 | Digits transposed | MSANDERS | 26-FEB-2026 | 58 | Change HR to 76. |   |   |
| QC-11 | 03-008 | F07 | Line 2 | AETERM | Y | CELLULITIS, LEFT FOREARM (whole record) | (no record) | Record not entered | Not entered (line 1 of this page: MSANDERS) |   | 70 | Add AE line 2: AETERM CELLULITIS, LEFT FOREARM; AESTDT 04-MAY-2026; AEENDT 14-MAY-2026; AEONGO N; AESEV 2; AESER N; AEREL 2; AEACN 3; AEOUT 1. |   |   |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One row is one error. A record missing from the database counts as one error against the first field of the form (QC Plan section 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DM-WI-07 allows a value to be changed after entry only from a closed DCF. These are entry errors and the CRFs and closed DCFs already hold the right values, so no site query is needed. The Quality Manager should confirm that the signed audit report, with this log, is the authority for these changes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The last two columns are left for the person who makes each correction and the second person who checks it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Error rates**

| WRL-204 Database QC Audit: Fields Audited, Errors and Error Rates |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fields audited = ON\_CRF fields on the form x records on the CRFs. Errors are counted from the Findings log sheet. Error rate = errors / fields audited. |   |   |   |   |   |   |   |   |   |   |   |   |
| Form | Records on CRFs | Fields per record |   | Critical fields |   |   | Non-critical fields |   |   | All fields |   |   |
|   |   | Critical | Non-critical | Audited | Errors | Error rate | Audited | Errors | Error rate | Audited | Errors | Error rate |
| F01 Enrollment and Eligibility | 8 | 2 | 17 | 16 | 1 | 0.0625 | 136 | 0 | 0 | 152 | 1 | 0.0066 |
| F02 Medical and Lymphedema History | 8 | 1 | 14 | 8 | 0 | 0 | 112 | 1 | 0.0089 | 120 | 1 | 0.0083 |
| F03 Baseline Visit | 8 | 10 | 8 | 80 | 1 | 0.0125 | 64 | 0 | 0 | 144 | 1 | 0.0069 |
| F04 Device Dispensing | 8 | 0 | 7 | 0 | 0 | n/a | 56 | 1 | 0.0179 | 56 | 1 | 0.0179 |
| F05 Follow-up Visit | 15 | 10 | 12 | 150 | 1 | 0.0067 | 180 | 2 | 0.0111 | 330 | 3 | 0.0091 |
| F06 Concomitant Medications | 24 | 0 | 9 | 0 | 0 | n/a | 216 | 2 | 0.0093 | 216 | 2 | 0.0093 |
| F07 Adverse Events | 8 | 5 | 4 | 40 | 2 | 0.05 | 32 | 0 | 0 | 72 | 2 | 0.0278 |
| F08 End of Study | 8 | 1 | 5 | 8 | 0 | 0 | 40 | 0 | 0 | 48 | 0 | 0 |
| All forms | 87 |   |   | 302 | 5 | 0.0166 | 836 | 6 | 0.0072 | 1138 | 11 | 0.0097 |
| Result against the acceptance criteria (QC Plan section 6) |   |   |   |   |   |   |   |   |   |   |   |   |
| Field class | Audited | Errors | Error rate | Criterion |   | Result |   |   |   |   |   |   |
| Critical | 302 | 5 | 0.0166 | No errors |   | NOT MET |   |   |   |   |   |   |
| Non-critical | 836 | 6 | 0.0072 | 1.00% or less |   | MET |   |   |   |   |   |   |
| Critical field groups |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Audited | Errors | Error rate | 100% check required? |   |   |   |   |   |   |   |   |
| Consent date (F01 ICDT) | 8 | 1 | 0.125 | Yes |   |   |   |   |   |   |   |   |
| Eligibility (F01 ELIG) | 8 | 0 | 0 | No |   |   |   |   |   |   |   |   |
| Affected arm (F02 ARM) | 8 | 0 | 0 | No |   |   |   |   |   |   |   |   |
| Arm circumferences (F03, F05 A00 to U40) | 230 | 2 | 0.0087 | Yes |   |   |   |   |   |   |   |   |
| Adverse events (F07 AETERM, AESTDT, AESEV, AESER, AEREL) | 40 | 2 | 0.05 | Yes |   |   |   |   |   |   |   |   |
| Completion status (F08 EOSSTAT) | 8 | 0 | 0 | No |   |   |   |   |   |   |   |   |
| The plan applies the 1.00% limit to all non-critical fields together, not form by form. The 0.97% rate for all fields has no criterion in the plan. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Comparison record**

| WRL-204 Database QC Audit: Field-by-field Comparison Record |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row for each of the 1,138 fields audited. Source value = CRF as amended by closed DCFs, written as DM-WI-07 directs (for example HTN as HYPERTENSION, 171 lb as 77.6 kg). |   |   |   |   |   |   |   |   |   |   |
| Subject | Form | Visit or line | Scan PDF page | Field | Critical? | Source value | Database value | Agrees? | Finding no. | DCF |
| 01-004 | F01 | Screening / Baseline | 1 | ICDT | Y | 22-JAN-2026 | 22-JAN-2026 | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | ICVER | N | 1.0 | 1.0 | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | BRTHYR | N | 1964 | 1964 | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | SEX | N | F | F | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | ETHNIC | N | 2 | 2 | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | RACE | N | 1 | 1 | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | HTCM | N | 168 | 168 | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | WTKG | N | 61 | 61 | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | IN1 | N | Y | Y | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | IN2 | N | Y | Y | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | IN3 | N | Y | Y | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | IN4 | N | Y | Y | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | IN5 | N | Y | Y | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | EX1 | N | N | N | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | EX2 | N | N | N | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | EX3 | N | N | N | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | EX4 | N | N | N | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | EX5 | N | N | N | Y |   |   |
| 01-004 | F01 | Screening / Baseline | 1 | ELIG | Y | Y | Y | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | ARM | Y | R | R | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | DOMHAND | N | R | R | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | SURGDT | N | UN-UNK-2019 | UN-UNK-2019 | Y |   | DCF-003 |
| 01-004 | F02 | Screening / Baseline | 2 | SURGTYP | N | 2 | 2 | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | AXPROC | N | 1 | 1 | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | NODES | N | 1 | 1 | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | RADYN | N | Y | Y | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | CHEMOYN | N | Y | Y | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | LEONSDT | N | UN-MAY-2021 | UN-MAY-2021 | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | ISLSTG | N | 2 | 2 | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | CDTYN | N | Y | Y | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | CELLNUM | N | 2 | 2 | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | HTNYN | N | Y | Y | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | DIABYN | N | N | N | Y |   |   |
| 01-004 | F02 | Screening / Baseline | 2 | THYRYN | N | N | N | Y |   |   |
| 01-004 | F03 | Baseline | 3 | VISDT | N | 27-JAN-2026 | 27-JAN-2026 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | SYSBP | N | 119 | 119 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | DIABP | N | 70 | 70 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | HR | N | 78 | 78 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | A00 | Y | 17 | 17 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | A10 | Y | 22.1 | 22.1 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | A20 | Y | 26.7 | 26.7 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | A30 | Y | 28.9 | 28.9 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | A40 | Y | 33 | 33 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | U00 | Y | 15.4 | 15.4 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | U10 | Y | 20 | 20 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | U20 | Y | 24.2 | 24.2 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | U30 | Y | 26.8 | 26.8 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | U40 | Y | 30.4 | 30.4 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | LDEX | N | 20.3 | 20.3 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | NRSPAIN | N | 4 | 4 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | NRSHEAV | N | 4 | 4 | Y |   |   |
| 01-004 | F03 | Baseline | 3 | NRSTGHT | N | 8 | 8 | Y |   |   |
| 01-004 | F04 | Baseline | 4 | DISPDT | N | 27-JAN-2026 | 27-JAN-2026 | Y |   |   |
| 01-004 | F04 | Baseline | 4 | SERIAL | N | TW2-04104 | TW2-04104 | Y |   |   |
| 01-004 | F04 | Baseline | 4 | GSIZE | N | S | S | Y |   |   |
| 01-004 | F04 | Baseline | 4 | PRESS | N | 30 | 30 | Y |   |   |
| 01-004 | F04 | Baseline | 4 | SESMIN | N | 60 | 60 | Y |   |   |

… (1,081 more rows in the original file)
