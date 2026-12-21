# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DRG\_log\_template.xlsx

[Open the file](inputs/DRG_log_template.xlsx) · Excel workbook, 9 KB

**Sheet: DRG Log**

| Unaweep Specialty Hospital - Monthly DRG Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Month: \_\_\_\_\_\_\_\_\_\_\_\_     Grouper version: \_\_\_\_\_\_\_\_     Completed by: \_\_\_\_\_\_\_\_\_\_\_\_     Date: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ACCT | MRN | PAYER | ADMIT | DISCH | LOS | DISP | PDX | MDC | DRG | DRG TITLE | TYPE | SEVERITY LEVEL | DRIVING CODE(S) | SOLE DRIVER (Y/N/NA) | DRG IF LOST |

… (more columns in the original file)

**Sheet: Month Summary**

- Monthly DRG Log - Summary
- Discharges grouped
- Status FINAL
- Status HOLD
- Case mix index, assigned DRGs (all discharges)
- Case mix index, working DRGs (all discharges)
- DRGs changed from working
- Sole-driver cases
- Short-stay outlier cases

## HIM-214\_DRG\_assignment\_procedure.docx

[Open the file](inputs/HIM-214_DRG_assignment_procedure.docx) · Word document, 38 KB

#### HIM-214 DRG Assignment and Monthly DRG Log

| **Department**                | **Owner**                           | **Effective** | **Last review** |
|-------------------------------|-------------------------------------|---------------|-----------------|
| Health Information Management | Jeanette Brooks, RHIA, HIM Director | 10/01/2019    | 10/06/2025      |

##### 1. Scope

Every inpatient discharge is assigned an MS-LTC-DRG after final coding, whatever the payer. The grouper version follows the discharge date. The DRG is assigned from the codes on the abstract. Anyone who disagrees with a code sends it back to the coder and does not change it in the log.

##### 2. Working DRG

Case Management sets a working DRG and working principal diagnosis within two days of admission from the referral packet. Both stay on the abstract (WRK_DRG, WRK_PDX) for comparison and are not updated after that.

##### 3. Completing the log

One row per discharge, in discharge date order, then account number. Columns that need explaining:

| **Column**        | **Entry**                                                                                                                                                                    |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LOS               | Discharge date minus admission date.                                                                                                                                         |
| MDC               | Two digits. Use 00 for pre-MDC DRGs (003, 004).                                                                                                                              |
| DRG               | Three digits with leading zeros.                                                                                                                                             |
| SEVERITY LEVEL    | MCC, CC or NONE, as the DRG was assigned. NA if the DRG has no severity split. For 949 enter the highest level present.                                                      |
| DRIVING CODE(S)   | Every secondary diagnosis that counts at the level assigned, after exclusions. Where a procedure set the DRG group, list that procedure too.                                 |
| SOLE DRIVER       | Y if only one diagnosis code holds the severity level, so losing it would change the DRG. N if there are two or more. NA if there is no severity split or the level is NONE. |
| DRG IF LOST       | For sole-driver Y only: the DRG the case would fall to without that one code.                                                                                                |
| SSO               | Short-stay outlier. Y if LOS is equal to or less than 5/6 of the geometric mean LOS for the DRG assigned. Flag all payers. PFS decides where it applies.                     |
| REASON FOR CHANGE | Only if the DRG differs from working. One line naming the code or fact that moved it.                                                                                        |
| RW CHANGE         | Relative weight of the DRG assigned minus relative weight of the working DRG.                                                                                                |
| STATUS            | FINAL, or HOLD if the abstract status is QUERY.                                                                                                                              |

##### 4. Open queries

Group the case on the codes as they stand, mark it HOLD, and leave it out of the import file. In NOTES give the query number and the DRG it would move to if the provider documents the condition the indicators point to. HOLD cases count in the month summary at the DRG they carry now.

##### 5. Sole-driver cases

Sole-driver cases go to second-level review of the record before or shortly after billing. Review is done from the log, so the driving code has to be there.

##### 6. Billing import file

FINAL cases only. Comma-delimited text, header row as shown, no quotes, same order as the log. Name it DRGUPL_yyyymm.csv for the discharge month.

| **Field** | **Format**                               | **Example** |
|-----------|------------------------------------------|-------------|
| ACCT      | 7 digits                                 | 2599999     |
| DISCH_DT  | yyyymmdd                                 | 20251114    |
| GRPR_VER  | 4 characters. V43 is 43.0, V43.1 is 43.1 | 43.0        |
| MDC       | 2 digits, leading zero kept              | 04          |
| DRG       | 3 digits, leading zero kept              | 056         |
| PDX       | No decimal point                         | J9621       |
| LTC_RW    | 4 decimals                               | 0.9672      |
| SSO       | Y or N                                   | N           |

## MSDRG\_V43\_table\_export.xlsx

[Open the file](inputs/MSDRG_V43_table_export.xlsx) · Excel workbook, 26 KB

**Sheet: README**

| MS-DRG V43 grouper tables - reference export |   |
|---|---|
| Unaweep Specialty Hospital, HIM. Exported 04/07/2026 by R. Fox, IT, for HIM. |   |
| Version | V43, for discharges 10/01/2025 - 03/31/2026. V43.1 (04/01/2026 and after) is not in this file. |
| Scope | Subset of the full tables: the codes on the March abstracts plus others we see often. A secondary diagnosis not listed on CC\_MCC is a non-CC. |
|   | Logic for O.R. procedures unrelated to the principal diagnosis (981-989) was not exported. No March abstract goes there. |
| DRG\_MASTER | DRG titles, LTC relative weights and geometric mean LOS as loaded in our billing DRG master for FY 2026 |
| PDX\_ASSIGN | Principal diagnosis to MDC and medical DRG group |
| HIERARCHY | Order of DRG groups within each MDC, highest first, with the group logic |
| PROCEDURES | O.R. status, and the DRG groups each procedure can reach by MDC |
| CC\_MCC | Severity level, with the exclusion list that applies to each code |
| CC\_EXCL | Principal diagnosis ranges for each exclusion list. List numbers are local, not CMS collection numbers. |
| Settings | HAC logic OFF (LTCH, exempt). POA does not change the DRG. |
|   | MCCs marked ALIVE ONLY are treated as non-CC when the patient expired (disposition 20). |

**Sheet: DRG\_MASTER**

| DRG | MDC | TYPE | TITLE | DRG\_GROUP | SEVERITY\_SPLIT | LTC\_RW | GMLOS | FIVE\_SIXTHS\_GMLOS |
|---|---|---|---|---|---|---|---|---|
| 003 | PRE | SURG | ECMO or tracheostomy with MV &gt;96 hours or principal diagnosis except face, mouth and neck with major O.R. procedures | 003-004 | No split | 3.6418 | 46.3 | 38.6 |
| 004 | PRE | SURG | Tracheostomy with MV &gt;96 hours or principal diagnosis except face, mouth and neck without major O.R. procedures | 003-004 | No split | 2.7836 | 39.7 | 33.1 |
| 056 | 01 | MED | Degenerative nervous system disorders with MCC | 056-057 | MCC / none | 0.8214 | 22.6 | 18.8 |
| 057 | 01 | MED | Degenerative nervous system disorders without MCC | 056-057 | MCC / none | 0.6391 | 20.9 | 17.4 |
| 094 | 01 | MED | Bacterial and tuberculous infections of nervous system with MCC | 094-096 | MCC / CC / none | 1.0427 | 25.8 | 21.5 |
| 095 | 01 | MED | Bacterial and tuberculous infections of nervous system with CC | 094-096 | MCC / CC / none | 0.8836 | 23.6 | 19.7 |
| 096 | 01 | MED | Bacterial and tuberculous infections of nervous system without CC/MCC | 094-096 | MCC / CC / none | 0.8836 | 23.6 | 19.7 |
| 177 | 04 | MED | Respiratory infections and inflammations with MCC | 177-179 | MCC / CC / none | 0.8893 | 20.7 | 17.3 |
| 178 | 04 | MED | Respiratory infections and inflammations with CC | 177-179 | MCC / CC / none | 0.7345 | 18.9 | 15.8 |
| 179 | 04 | MED | Respiratory infections and inflammations without CC/MCC | 177-179 | MCC / CC / none | 0.7345 | 18.9 | 15.8 |
| 189 | 04 | MED | Pulmonary edema and respiratory failure | 189 | No split | 0.9672 | 21.4 | 17.8 |
| 190 | 04 | MED | Chronic obstructive pulmonary disease with MCC | 190-192 | MCC / CC / none | 0.7418 | 17.8 | 14.8 |
| 191 | 04 | MED | Chronic obstructive pulmonary disease with CC | 190-192 | MCC / CC / none | 0.6307 | 15.9 | 13.3 |
| 192 | 04 | MED | Chronic obstructive pulmonary disease without CC/MCC | 190-192 | MCC / CC / none | 0.5264 | 14.8 | 12.3 |
| 193 | 04 | MED | Simple pneumonia and pleurisy with MCC | 193-195 | MCC / CC / none | 0.7986 | 19.2 | 16 |
| 194 | 04 | MED | Simple pneumonia and pleurisy with CC | 193-195 | MCC / CC / none | 0.6538 | 17.1 | 14.3 |
| 195 | 04 | MED | Simple pneumonia and pleurisy without CC/MCC | 193-195 | MCC / CC / none | 0.5264 | 14.8 | 12.3 |
| 207 | 04 | MED | Respiratory system diagnosis with ventilator support &gt;96 hours | 207 | No split | 1.8954 | 28.3 | 23.6 |
| 208 | 04 | MED | Respiratory system diagnosis with ventilator support &lt;=96 hours | 208 | No split | 1.1627 | 20.8 | 17.3 |
| 288 | 05 | MED | Acute and subacute endocarditis with MCC | 288-290 | MCC / CC / none | 1.0139 | 26.4 | 22 |
| 289 | 05 | MED | Acute and subacute endocarditis with CC | 288-290 | MCC / CC / none | 0.8836 | 23.6 | 19.7 |
| 290 | 05 | MED | Acute and subacute endocarditis without CC/MCC | 288-290 | MCC / CC / none | 0.8836 | 23.6 | 19.7 |
| 291 | 05 | MED | Heart failure and shock with MCC | 291-293 | MCC / CC / none | 0.7751 | 19.6 | 16.3 |
| 292 | 05 | MED | Heart failure and shock with CC | 291-293 | MCC / CC / none | 0.6604 | 18.3 | 15.3 |
| 293 | 05 | MED | Heart failure and shock without CC/MCC | 291-293 | MCC / CC / none | 0.5264 | 14.8 | 12.3 |
| 314 | 05 | MED | Other circulatory system diagnoses with MCC | 314-316 | MCC / CC / none | 0.9768 | 23.1 | 19.3 |
| 315 | 05 | MED | Other circulatory system diagnoses with CC | 314-316 | MCC / CC / none | 0.7902 | 21.2 | 17.7 |
| 316 | 05 | MED | Other circulatory system diagnoses without CC/MCC | 314-316 | MCC / CC / none | 0.6917 | 19.7 | 16.4 |
| 371 | 06 | MED | Major gastrointestinal disorders and peritoneal infections with MCC | 371-373 | MCC / CC / none | 0.8745 | 21.9 | 18.3 |
| 372 | 06 | MED | Major gastrointestinal disorders and peritoneal infections with CC | 371-373 | MCC / CC / none | 0.7233 | 20.1 | 16.8 |
| 373 | 06 | MED | Major gastrointestinal disorders and peritoneal infections without CC/MCC | 371-373 | MCC / CC / none | 0.6917 | 19.7 | 16.4 |
| 463 | 08 | SURG | Wound debridement and skin graft except hand for musculoskeletal and connective tissue disorders with MCC | 463-465 | MCC / CC / none | 1.3472 | 33.4 | 27.8 |
| 464 | 08 | SURG | Wound debridement and skin graft except hand for musculoskeletal and connective tissue disorders with CC | 463-465 | MCC / CC / none | 1.1968 | 30.6 | 25.5 |
| 465 | 08 | SURG | Wound debridement and skin graft except hand for musculoskeletal and connective tissue disorders without CC/MCC | 463-465 | MCC / CC / none | 1.1813 | 27.2 | 22.7 |
| 539 | 08 | MED | Osteomyelitis with MCC | 539-541 | MCC / CC / none | 0.9547 | 27.5 | 22.9 |
| 540 | 08 | MED | Osteomyelitis with CC | 539-541 | MCC / CC / none | 0.8129 | 25.9 | 21.6 |
| 541 | 08 | MED | Osteomyelitis without CC/MCC | 539-541 | MCC / CC / none | 0.7566 | 24.1 | 20.1 |
| 559 | 08 | MED | Aftercare, musculoskeletal system and connective tissue with MCC | 559-561 | MCC / CC / none | 0.8032 | 23.7 | 19.8 |
| 560 | 08 | MED | Aftercare, musculoskeletal system and connective tissue with CC | 559-561 | MCC / CC / none | 0.6785 | 21.8 | 18.2 |
| 561 | 08 | MED | Aftercare, musculoskeletal system and connective tissue without CC/MCC | 559-561 | MCC / CC / none | 0.5931 | 18.6 | 15.5 |
| 570 | 09 | SURG | Skin debridement with MCC | 570-572 | MCC / CC / none | 1.1894 | 29.2 | 24.3 |
| 571 | 09 | SURG | Skin debridement with CC | 570-572 | MCC / CC / none | 0.9826 | 27.4 | 22.8 |
| 572 | 09 | SURG | Skin debridement without CC/MCC | 570-572 | MCC / CC / none | 0.8836 | 23.6 | 19.7 |
| 573 | 09 | SURG | Skin graft for skin ulcer or cellulitis with MCC | 573-575 | MCC / CC / none | 1.4108 | 35.6 | 29.7 |
| 574 | 09 | SURG | Skin graft for skin ulcer or cellulitis with CC | 573-575 | MCC / CC / none | 1.1813 | 32.1 | 26.8 |
| 575 | 09 | SURG | Skin graft for skin ulcer or cellulitis without CC/MCC | 573-575 | MCC / CC / none | 1.1813 | 27.2 | 22.7 |
| 592 | 09 | MED | Skin ulcers with MCC | 592-594 | MCC / CC / none | 0.8671 | 24.4 | 20.3 |
| 593 | 09 | MED | Skin ulcers with CC | 592-594 | MCC / CC / none | 0.7042 | 23.3 | 19.4 |
| 594 | 09 | MED | Skin ulcers without CC/MCC | 592-594 | MCC / CC / none | 0.6917 | 19.7 | 16.4 |
| 602 | 09 | MED | Cellulitis with MCC | 602-603 | MCC / none | 0.7154 | 20.2 | 16.8 |
| 603 | 09 | MED | Cellulitis without MCC | 602-603 | MCC / none | 0.5687 | 17.4 | 14.5 |
| 622 | 10 | SURG | Skin grafts and wound debridement for endocrine, nutritional and metabolic disorders with MCC | 622-624 | MCC / CC / none | 1.2246 | 30.9 | 25.8 |
| 623 | 10 | SURG | Skin grafts and wound debridement for endocrine, nutritional and metabolic disorders with CC | 622-624 | MCC / CC / none | 1.0315 | 28.7 | 23.9 |
| 624 | 10 | SURG | Skin grafts and wound debridement for endocrine, nutritional and metabolic disorders without CC/MCC | 622-624 | MCC / CC / none | 0.8836 | 23.6 | 19.7 |
| 637 | 10 | MED | Diabetes with MCC | 637-639 | MCC / CC / none | 0.9016 | 24.6 | 20.5 |
| 638 | 10 | MED | Diabetes with CC | 637-639 | MCC / CC / none | 0.7419 | 22.7 | 18.9 |
| 639 | 10 | MED | Diabetes without CC/MCC | 637-639 | MCC / CC / none | 0.6917 | 19.7 | 16.4 |
| 682 | 11 | MED | Renal failure with MCC | 682-684 | MCC / CC / none | 0.8962 | 21.6 | 18 |
| 683 | 11 | MED | Renal failure with CC | 682-684 | MCC / CC / none | 0.7278 | 19.4 | 16.2 |

… (20 more rows in the original file)

**Sheet: PDX\_ASSIGN**

| ICD10\_CM | DESCRIPTION | MDC | MEDICAL\_DRG\_GROUP |
|---|---|---|---|
| A41.01 | Sepsis due to methicillin susceptible Staph aureus | 18 | 871-872 |
| A41.02 | Sepsis due to methicillin resistant Staph aureus | 18 | 871-872 |
| A41.51 | Sepsis due to Escherichia coli | 18 | 871-872 |
| A41.52 | Sepsis due to Pseudomonas | 18 | 871-872 |
| A41.9 | Sepsis, unspecified organism | 18 | 871-872 |
| E11.621 | Type 2 diabetes mellitus with foot ulcer | 10 | 637-639 |
| E11.65 | Type 2 diabetes mellitus with hyperglycemia | 10 | 637-639 |
| E11.69 | Type 2 diabetes mellitus with other specified complication | 10 | 637-639 |
| E11.9 | Type 2 diabetes mellitus without complications | 10 | 637-639 |
| G06.1 | Intraspinal abscess and granuloma | 01 | 094-096 |
| G12.21 | Amyotrophic lateral sclerosis | 01 | 056-057 |
| I11.0 | Hypertensive heart disease with heart failure | 05 | 291-293 |
| I13.0 | Hyp hrt &amp; chr kdny dis w hrt fail and stg 1-4/unsp chr kdny | 05 | 291-293 |
| I33.0 | Acute and subacute infective endocarditis | 05 | 288-290 |
| I50.21 | Acute systolic (congestive) heart failure | 05 | 291-293 |
| I50.22 | Chronic systolic (congestive) heart failure | 05 | 291-293 |
| I50.23 | Acute on chronic systolic (congestive) heart failure | 05 | 291-293 |
| I50.31 | Acute diastolic (congestive) heart failure | 05 | 291-293 |
| I50.32 | Chronic diastolic (congestive) heart failure | 05 | 291-293 |
| I50.33 | Acute on chronic diastolic (congestive) heart failure | 05 | 291-293 |
| J15.0 | Pneumonia due to Klebsiella pneumoniae | 04 | 177-179 |
| J15.1 | Pneumonia due to Pseudomonas | 04 | 177-179 |
| J15.212 | Pneumonia due to methicillin resistant Staph aureus | 04 | 177-179 |
| J18.9 | Pneumonia, unspecified organism | 04 | 193-195 |
| J44.0 | COPD with (acute) lower respiratory infection | 04 | 190-192 |
| J44.1 | COPD with (acute) exacerbation | 04 | 190-192 |
| J44.9 | COPD, unspecified | 04 | 190-192 |
| J69.0 | Pneumonitis due to inhalation of food and vomit | 04 | 177-179 |
| J80 | Acute respiratory distress syndrome | 04 | 189 |
| J85.1 | Abscess of lung with pneumonia | 04 | 177-179 |
| J86.9 | Pyothorax without fistula | 04 | 177-179 |
| J95.821 | Acute postprocedural respiratory failure | 04 | 189 |
| J96.01 | Acute respiratory failure with hypoxia | 04 | 189 |
| J96.02 | Acute respiratory failure with hypercapnia | 04 | 189 |
| J96.11 | Chronic respiratory failure with hypoxia | 04 | 189 |
| J96.12 | Chronic respiratory failure with hypercapnia | 04 | 189 |
| J96.21 | Acute and chronic respiratory failure with hypoxia | 04 | 189 |
| J96.22 | Acute and chronic respiratory failure with hypercapnia | 04 | 189 |
| K65.0 | Generalized (acute) peritonitis | 06 | 371-373 |
| K65.1 | Peritoneal abscess | 06 | 371-373 |
| L03.115 | Cellulitis of right lower limb | 09 | 602-603 |
| L03.116 | Cellulitis of left lower limb | 09 | 602-603 |
| L89.153 | Pressure ulcer of sacral region, stage 3 | 09 | 592-594 |
| L89.154 | Pressure ulcer of sacral region, stage 4 | 09 | 592-594 |
| L89.213 | Pressure ulcer of right hip, stage 3 | 09 | 592-594 |
| L89.214 | Pressure ulcer of right hip, stage 4 | 09 | 592-594 |
| L89.314 | Pressure ulcer of right buttock, stage 4 | 09 | 592-594 |
| L89.324 | Pressure ulcer of left buttock, stage 4 | 09 | 592-594 |
| L89.623 | Pressure ulcer of left heel, stage 3 | 09 | 592-594 |
| L97.513 | Non-prs chr ulcer oth prt right foot w necrosis of muscle | 09 | 592-594 |
| M46.26 | Osteomyelitis of vertebra, lumbar region | 08 | 539-541 |
| M46.28 | Osteomyelitis of vertebra, sacral and sacrococcygeal region | 08 | 539-541 |
| M86.171 | Other acute osteomyelitis, right ankle and foot | 08 | 539-541 |
| M86.172 | Other acute osteomyelitis, left ankle and foot | 08 | 539-541 |
| N17.0 | Acute kidney failure with tubular necrosis | 11 | 682-684 |
| N17.9 | Acute kidney failure, unspecified | 11 | 682-684 |
| S72.141D | Displ intertroch fx r femur, subs for clos fx w routn heal | 08 | 559-561 |
| S72.142D | Displ intertroch fx l femur, subs for clos fx w routn heal | 08 | 559-561 |
| T81.31XA | Disruption of external operation (surgical) wound, NEC, initial | 21 | 919-921 |

… (8 more rows in the original file)

**Sheet: HIERARCHY**

| MDC | ORDER | DRG\_GROUP | TYPE | GROUP\_NAME | LOGIC |
|---|---|---|---|---|---|
| PRE | 1 | 003-004 | SURG | Tracheostomy / ECMO | 003: ECMO; or tracheostomy with MV &gt;96 hours or with any PDX except face, mouth and neck; plus a major O.R. procedure. 004: the same tracheostomy logic, no major O.R. procedure. Checked before any MDC. |
| 01 | 1 | 056-057 | MED | Degenerative nervous system disorders | By PDX |
| 01 | 2 | 094-096 | MED | Bacterial and tuberculous infections of nervous system | By PDX |
| 04 | 1 | 207 | MED | Respiratory system diagnosis with ventilator support &gt;96 hours | Any MDC 04 PDX with 5A1955Z |
| 04 | 2 | 208 | MED | Respiratory system diagnosis with ventilator support &lt;=96 hours | Any MDC 04 PDX with 5A1935Z or 5A1945Z |
| 04 | 3 | 177-179 | MED | Respiratory infections and inflammations | By PDX |
| 04 | 4 | 189 | MED | Pulmonary edema and respiratory failure | By PDX |
| 04 | 5 | 190-192 | MED | Chronic obstructive pulmonary disease | By PDX |
| 04 | 6 | 193-195 | MED | Simple pneumonia and pleurisy | By PDX |
| 05 | 1 | 288-290 | MED | Acute and subacute endocarditis | By PDX |
| 05 | 2 | 291-293 | MED | Heart failure and shock | By PDX |
| 05 | 3 | 314-316 | MED | Other circulatory system diagnoses | By PDX |
| 06 | 1 | 371-373 | MED | Major gastrointestinal disorders and peritoneal infections | By PDX |
| 08 | 1 | 463-465 | SURG | Wound debridement and skin graft except hand for musculoskeletal and connective tissue disorders | Any MDC 08 PDX with a listed debridement or skin graft |
| 08 | 2 | 539-541 | MED | Osteomyelitis | By PDX |
| 08 | 3 | 559-561 | MED | Aftercare, musculoskeletal system and connective tissue | By PDX |
| 09 | 1 | 573-575 | SURG | Skin graft for skin ulcer or cellulitis | PDX of skin ulcer or cellulitis with a listed skin graft |
| 09 | 2 | 570-572 | SURG | Skin debridement | Any MDC 09 PDX with a listed debridement |
| 09 | 3 | 592-594 | MED | Skin ulcers | By PDX |
| 09 | 4 | 602-603 | MED | Cellulitis | By PDX |
| 10 | 1 | 622-624 | SURG | Skin grafts and wound debridement for endocrine, nutritional and metabolic disorders | Any MDC 10 PDX with a listed debridement or skin graft |
| 10 | 2 | 637-639 | MED | Diabetes | By PDX |
| 11 | 1 | 682-684 | MED | Renal failure | By PDX |
| 18 | 1 | 853-855 | SURG | Infectious and parasitic diseases with O.R. procedures | Any MDC 18 PDX other than T81.4-, with any O.R. procedure |
| 18 | 2 | 856-858 | SURG | Postoperative or post-traumatic infections with O.R. procedures | PDX T81.4- with any O.R. procedure |
| 18 | 3 | 862-863 | MED | Postoperative and post-traumatic infections | By PDX |
| 18 | 4 | 870 | MED | Septicemia or severe sepsis with MV &gt;96 hours | PDX of septicemia (A40.-, A41.-) with 5A1955Z |
| 18 | 5 | 871-872 | MED | Septicemia or severe sepsis without MV &gt;96 hours | By PDX |
| 21 | 1 | 901-903 | SURG | Wound debridements for injuries | Any MDC 21 PDX with a listed debridement |
| 21 | 2 | 919-921 | MED | Complications of treatment | By PDX |
| 23 | 1 | 949-950 | MED | Aftercare | By PDX |

**Sheet: PROCEDURES**

| ICD10\_PCS | DESCRIPTION | STATUS | MDC | DRG\_GROUP |
|---|---|---|---|---|
| 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | Non-O.R. | none | none |
| 0B110F4 | Bypass trachea to cutaneous with tracheostomy device, open approach | O.R. | PRE | 003-004 |
| 0B113F4 | Bypass trachea to cutaneous with tracheostomy device, percutaneous approach | Non-O.R., affects DRG | PRE | 003-004 |
| 0B21XFZ | Change tracheostomy device in trachea, external approach | Non-O.R. | none | none |
| 0DH63UZ | Insertion of feeding device into stomach, percutaneous approach | Non-O.R. | none | none |
| 0HR6X74 | Replacement of back skin with autologous tissue substitute, partial thickness, external approach | O.R. | 08 | 463-465 |
| 0HR6X74 | Replacement of back skin with autologous tissue substitute, partial thickness, external approach | O.R. | 09 | 573-575 |
| 0HR6X74 | Replacement of back skin with autologous tissue substitute, partial thickness, external approach | O.R. | 10 | 622-624 |
| 0HR6X74 | Replacement of back skin with autologous tissue substitute, partial thickness, external approach | O.R. | 18 | 853-855 |
| 0HR6X74 | Replacement of back skin with autologous tissue substitute, partial thickness, external approach | O.R. | 18 | 856-858 |
| 0HR8X74 | Replacement of buttock skin with autologous tissue substitute, partial thickness, external approach | O.R. | 08 | 463-465 |
| 0HR8X74 | Replacement of buttock skin with autologous tissue substitute, partial thickness, external approach | O.R. | 09 | 573-575 |
| 0HR8X74 | Replacement of buttock skin with autologous tissue substitute, partial thickness, external approach | O.R. | 10 | 622-624 |
| 0HR8X74 | Replacement of buttock skin with autologous tissue substitute, partial thickness, external approach | O.R. | 18 | 853-855 |
| 0HR8X74 | Replacement of buttock skin with autologous tissue substitute, partial thickness, external approach | O.R. | 18 | 856-858 |
| 0JB70ZZ | Excision of back subcutaneous tissue and fascia, open approach | O.R. | 08 | 463-465 |
| 0JB70ZZ | Excision of back subcutaneous tissue and fascia, open approach | O.R. | 09 | 570-572 |
| 0JB70ZZ | Excision of back subcutaneous tissue and fascia, open approach | O.R. | 10 | 622-624 |
| 0JB70ZZ | Excision of back subcutaneous tissue and fascia, open approach | O.R. | 18 | 853-855 |
| 0JB70ZZ | Excision of back subcutaneous tissue and fascia, open approach | O.R. | 18 | 856-858 |
| 0JB70ZZ | Excision of back subcutaneous tissue and fascia, open approach | O.R. | 21 | 901-903 |
| 0JB80ZZ | Excision of abdomen subcutaneous tissue and fascia, open approach | O.R. | 08 | 463-465 |
| 0JB80ZZ | Excision of abdomen subcutaneous tissue and fascia, open approach | O.R. | 09 | 570-572 |
| 0JB80ZZ | Excision of abdomen subcutaneous tissue and fascia, open approach | O.R. | 10 | 622-624 |
| 0JB80ZZ | Excision of abdomen subcutaneous tissue and fascia, open approach | O.R. | 18 | 853-855 |
| 0JB80ZZ | Excision of abdomen subcutaneous tissue and fascia, open approach | O.R. | 18 | 856-858 |
| 0JB80ZZ | Excision of abdomen subcutaneous tissue and fascia, open approach | O.R. | 21 | 901-903 |
| 0JB90ZZ | Excision of buttock subcutaneous tissue and fascia, open approach | O.R. | 08 | 463-465 |
| 0JB90ZZ | Excision of buttock subcutaneous tissue and fascia, open approach | O.R. | 09 | 570-572 |
| 0JB90ZZ | Excision of buttock subcutaneous tissue and fascia, open approach | O.R. | 10 | 622-624 |
| 0JB90ZZ | Excision of buttock subcutaneous tissue and fascia, open approach | O.R. | 18 | 853-855 |
| 0JB90ZZ | Excision of buttock subcutaneous tissue and fascia, open approach | O.R. | 18 | 856-858 |
| 0JB90ZZ | Excision of buttock subcutaneous tissue and fascia, open approach | O.R. | 21 | 901-903 |
| 0JBL0ZZ | Excision of right upper leg subcutaneous tissue and fascia, open approach | O.R. | 08 | 463-465 |
| 0JBL0ZZ | Excision of right upper leg subcutaneous tissue and fascia, open approach | O.R. | 09 | 570-572 |
| 0JBL0ZZ | Excision of right upper leg subcutaneous tissue and fascia, open approach | O.R. | 10 | 622-624 |
| 0JBL0ZZ | Excision of right upper leg subcutaneous tissue and fascia, open approach | O.R. | 18 | 853-855 |
| 0JBL0ZZ | Excision of right upper leg subcutaneous tissue and fascia, open approach | O.R. | 18 | 856-858 |
| 0JBL0ZZ | Excision of right upper leg subcutaneous tissue and fascia, open approach | O.R. | 21 | 901-903 |
| 0JBM0ZZ | Excision of left upper leg subcutaneous tissue and fascia, open approach | O.R. | 08 | 463-465 |
| 0JBM0ZZ | Excision of left upper leg subcutaneous tissue and fascia, open approach | O.R. | 09 | 570-572 |
| 0JBM0ZZ | Excision of left upper leg subcutaneous tissue and fascia, open approach | O.R. | 10 | 622-624 |
| 0JBM0ZZ | Excision of left upper leg subcutaneous tissue and fascia, open approach | O.R. | 18 | 853-855 |
| 0JBM0ZZ | Excision of left upper leg subcutaneous tissue and fascia, open approach | O.R. | 18 | 856-858 |
| 0JBM0ZZ | Excision of left upper leg subcutaneous tissue and fascia, open approach | O.R. | 21 | 901-903 |
| 0JBN0ZZ | Excision of right lower leg subcutaneous tissue and fascia, open approach | O.R. | 08 | 463-465 |
| 0JBN0ZZ | Excision of right lower leg subcutaneous tissue and fascia, open approach | O.R. | 09 | 570-572 |
| 0JBN0ZZ | Excision of right lower leg subcutaneous tissue and fascia, open approach | O.R. | 10 | 622-624 |
| 0JBN0ZZ | Excision of right lower leg subcutaneous tissue and fascia, open approach | O.R. | 18 | 853-855 |
| 0JBN0ZZ | Excision of right lower leg subcutaneous tissue and fascia, open approach | O.R. | 18 | 856-858 |
| 0JBN0ZZ | Excision of right lower leg subcutaneous tissue and fascia, open approach | O.R. | 21 | 901-903 |
| 0JBP0ZZ | Excision of left lower leg subcutaneous tissue and fascia, open approach | O.R. | 08 | 463-465 |
| 0JBP0ZZ | Excision of left lower leg subcutaneous tissue and fascia, open approach | O.R. | 09 | 570-572 |
| 0JBP0ZZ | Excision of left lower leg subcutaneous tissue and fascia, open approach | O.R. | 10 | 622-624 |
| 0JBP0ZZ | Excision of left lower leg subcutaneous tissue and fascia, open approach | O.R. | 18 | 853-855 |
| 0JBP0ZZ | Excision of left lower leg subcutaneous tissue and fascia, open approach | O.R. | 18 | 856-858 |
| 0JBP0ZZ | Excision of left lower leg subcutaneous tissue and fascia, open approach | O.R. | 21 | 901-903 |
| 0JBQ0ZZ | Excision of right foot subcutaneous tissue and fascia, open approach | O.R. | 08 | 463-465 |
| 0JBQ0ZZ | Excision of right foot subcutaneous tissue and fascia, open approach | O.R. | 09 | 570-572 |

… (18 more rows in the original file)

**Sheet: CC\_MCC**

| ICD10\_CM | DESCRIPTION | LEVEL | EXCL\_LIST | NOTE |
|---|---|---|---|---|
| A41.01 | Sepsis due to methicillin susceptible Staph aureus | MCC | X04 |   |
| A41.02 | Sepsis due to methicillin resistant Staph aureus | MCC | X04 |   |
| A41.51 | Sepsis due to Escherichia coli | MCC | X04 |   |
| A41.52 | Sepsis due to Pseudomonas | MCC | X04 |   |
| A41.9 | Sepsis, unspecified organism | MCC | X04 |   |
| D62 | Acute posthemorrhagic anemia | CC | X13 |   |
| E43 | Unspecified severe protein-calorie malnutrition | MCC | X07 |   |
| E44.0 | Moderate protein-calorie malnutrition | CC | X07 |   |
| E46 | Unspecified protein-calorie malnutrition | CC | X07 |   |
| E66.2 | Morbid (severe) obesity with alveolar hypoventilation | CC | none |   |
| E87.0 | Hyperosmolality and hypernatremia | CC | X14 |   |
| E87.1 | Hypo-osmolality and hyponatremia | CC | X14 |   |
| F05 | Delirium due to known physiological condition | CC | none |   |
| G06.1 | Intraspinal abscess and granuloma | MCC | X20 |   |
| G12.21 | Amyotrophic lateral sclerosis | CC | none |   |
| G62.81 | Critical illness polyneuropathy | CC | X23 |   |
| G72.81 | Critical illness myopathy | CC | X23 |   |
| G82.20 | Paraplegia, unspecified | CC | X15 |   |
| G93.41 | Metabolic encephalopathy | MCC | X27 |   |
| I11.0 | Hypertensive heart disease with heart failure | CC | X08 |   |
| I12.0 | Hyp chr kidney disease w stage 5 chr kidney disease or ESRD | CC | X10 |   |
| I13.0 | Hyp hrt &amp; chr kdny dis w hrt fail and stg 1-4/unsp chr kdny | CC | X08 |   |
| I26.99 | Other pulmonary embolism without acute cor pulmonale | MCC | X19 |   |
| I33.0 | Acute and subacute infective endocarditis | MCC | X21 |   |
| I46.9 | Cardiac arrest, cause unspecified | MCC | X12 | ALIVE ONLY |
| I48.21 | Permanent atrial fibrillation | CC | X12 |   |
| I50.21 | Acute systolic (congestive) heart failure | MCC | X08 |   |
| I50.22 | Chronic systolic (congestive) heart failure | CC | X08 |   |
| I50.23 | Acute on chronic systolic (congestive) heart failure | MCC | X08 |   |
| I50.31 | Acute diastolic (congestive) heart failure | MCC | X08 |   |
| I50.32 | Chronic diastolic (congestive) heart failure | CC | X08 |   |
| I50.33 | Acute on chronic diastolic (congestive) heart failure | MCC | X08 |   |
| I82.411 | Acute embolism and thrombosis of right femoral vein | CC | X26 |   |
| J15.0 | Pneumonia due to Klebsiella pneumoniae | MCC | X02 |   |
| J15.1 | Pneumonia due to Pseudomonas | MCC | X02 |   |
| J15.212 | Pneumonia due to methicillin resistant Staph aureus | MCC | X02 |   |
| J18.9 | Pneumonia, unspecified organism | MCC | X02 |   |
| J44.0 | COPD with (acute) lower respiratory infection | CC | X03 |   |
| J44.1 | COPD with (acute) exacerbation | CC | X03 |   |
| J69.0 | Pneumonitis due to inhalation of food and vomit | MCC | X02 |   |
| J80 | Acute respiratory distress syndrome | MCC | X01 |   |
| J85.1 | Abscess of lung with pneumonia | MCC | X17 |   |
| J86.9 | Pyothorax without fistula | MCC | X17 |   |
| J95.821 | Acute postprocedural respiratory failure | MCC | X01 |   |
| J96.01 | Acute respiratory failure with hypoxia | MCC | X01 |   |
| J96.02 | Acute respiratory failure with hypercapnia | MCC | X01 |   |
| J96.11 | Chronic respiratory failure with hypoxia | CC | X01 |   |
| J96.12 | Chronic respiratory failure with hypercapnia | CC | X01 |   |
| J96.21 | Acute and chronic respiratory failure with hypoxia | MCC | X01 |   |
| J96.22 | Acute and chronic respiratory failure with hypercapnia | MCC | X01 |   |
| K56.7 | Ileus, unspecified | CC | none |   |
| K65.0 | Generalized (acute) peritonitis | MCC | X18 |   |
| K65.1 | Peritoneal abscess | MCC | X18 |   |
| L89.153 | Pressure ulcer of sacral region, stage 3 | MCC | X06 |   |
| L89.154 | Pressure ulcer of sacral region, stage 4 | MCC | X06 |   |
| L89.213 | Pressure ulcer of right hip, stage 3 | MCC | X06 |   |
| L89.214 | Pressure ulcer of right hip, stage 4 | MCC | X06 |   |
| L89.314 | Pressure ulcer of right buttock, stage 4 | MCC | X06 |   |
| L89.324 | Pressure ulcer of left buttock, stage 4 | MCC | X06 |   |

… (25 more rows in the original file)

**Sheet: CC\_EXCL**

| EXCL\_LIST | PDX\_FROM | PDX\_TO |
|---|---|---|
| X01 | J80 | J80 |
| X01 | J81.0 | J81.0 |
| X01 | J95.821 | J95.822 |
| X01 | J96.00 | J96.92 |
| X02 | J12.0 | J18.9 |
| X02 | J69.0 | J69.8 |
| X02 | J85.1 | J85.1 |
| X02 | J95.851 | J95.851 |
| X02 | U07.1 | U07.1 |
| X03 | J40 | J44.9 |
| X03 | J47.0 | J47.9 |
| X04 | A40.0 | A41.9 |
| X04 | T81.44XA | T81.44XA |
| X05 | R57.0 | R57.9 |
| X05 | R65.10 | R65.21 |
| X06 | L89.000 | L89.96 |
| X07 | E40 | E46 |
| X07 | E64.0 | E64.0 |
| X08 | I11.0 | I11.0 |
| X08 | I13.0 | I13.0 |
| X08 | I13.2 | I13.2 |
| X08 | I50.1 | I50.9 |
| X09 | N17.0 | N17.9 |
| X09 | N19 | N19 |
| X09 | N99.0 | N99.0 |
| X10 | N17.0 | N19 |
| X10 | I12.0 | I12.9 |
| X10 | I13.0 | I13.2 |
| X11 | M46.20 | M46.28 |
| X11 | M86.00 | M86.9 |
| X12 | I46.2 | I46.9 |
| X12 | I47.0 | I49.9 |
| X13 | D62 | D62 |
| X14 | E87.0 | E87.1 |
| X15 | G82.20 | G82.54 |
| X15 | G81.00 | G81.94 |
| X16 | L97.101 | L97.929 |
| X16 | L98.411 | L98.499 |
| X17 | J85.0 | J86.9 |
| X18 | K65.0 | K65.9 |
| X18 | K67 | K67 |
| X19 | I26.01 | I26.99 |
| X20 | G06.0 | G07 |
| X21 | I33.0 | I33.9 |
| X21 | I38 | I39 |
| X22 | N30.00 | N30.91 |
| X22 | N39.0 | N39.0 |
| X23 | G62.81 | G62.81 |
| X23 | G72.81 | G72.81 |
| X24 | T82.7XXA | T82.7XXA |
| X25 | T81.40XA | T81.49XA |
| X26 | I82.401 | I82.4Z9 |
| X27 | G93.40 | G93.49 |
| X27 | G92.8 | G92.9 |

## March2026\_discharge\_abstracts.xlsx

[Open the file](inputs/March2026_discharge_abstracts.xlsx) · Excel workbook, 20 KB

**Sheet: Encounters**

| Unaweep Specialty Hospital (LTCH) - Discharge abstract export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Discharge dates 03/01/2026 - 03/31/2026   All payers   Run 04/07/2026 16:42   Report HIM-ABS-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ACCT | MRN | ADMIT\_DT | DISCH\_DT | DISP | AGE | SEX | PAYER | ATTENDING | PDX | WRK\_DRG | WRK\_PDX | CODER | CODED\_DT | ABS\_STATUS | NOTE |
| 2600317 | 106526 | 2026-01-30 | 2026-03-02 | 03 | 71 | F | Medicare A | D. Grant MD | J96.21 | 207 | J96.21 | CA | 2026-03-06 | FINAL |   |
| 2600331 | 122748 | 2026-02-13 | 2026-03-02 | 06 | 66 | M | Medicare A | G. Riley MD | A41.9 | 872 | A41.9 | MM | 2026-03-05 | FINAL |   |
| 2600314 | 113432 | 2026-01-26 | 2026-03-03 | 03 | 58 | M | Health First Colorado | G. Riley MD | M46.28 | 539 | M46.28 | CA | 2026-03-09 | FINAL |   |
| 2600324 | 134312 | 2026-02-08 | 2026-03-04 | 03 | 79 | F | Medicare A | D. Grant MD | J69.0 | 177 | J69.0 | CA | 2026-03-11 | FINAL |   |
| 2600312 | 110310 | 2026-01-23 | 2026-03-05 | 62 | 69 | F | Medicare A | G. Riley MD | A41.51 | 871 | A41.51 | CA | 2026-03-09 | FINAL |   |
| 2600350 | 128240 | 2026-02-21 | 2026-03-05 | 01 | 63 | M | Medicare Advantage | D. Grant MD | J96.22 | 207 | J96.22 | MM | 2026-03-10 | FINAL | RT vent log 71 hrs, liberated day 3, not resumed |
| 2600323 | 133700 | 2026-02-06 | 2026-03-06 | 03 | 74 | M | Medicare A | G. Riley MD | I33.0 | 288 | I33.0 | MM | 2026-03-13 | FINAL |   |
| 2600363 | 136654 | 2026-02-27 | 2026-03-08 | 06 | 81 | F | Medicare A | D. Grant MD | J44.1 | 191 | J44.1 | MM | 2026-03-16 | FINAL |   |
| 2600320 | 105255 | 2026-01-30 | 2026-03-09 | 01 | 47 | M | Health First Colorado | G. Riley MD | L89.314 | 592 | L89.314 | CA | 2026-03-16 | FINAL |   |
| 2600326 | 137690 | 2026-02-11 | 2026-03-10 | 06 | 68 | F | Medicare Advantage | D. Grant MD | T81.42XA | 862 | T81.42XA | CA | 2026-03-17 | FINAL |   |
| 2600341 | 132337 | 2026-02-16 | 2026-03-10 | 03 | 77 | M | Medicare A | D. Grant MD | I13.0 | 291 | I13.0 | MM | 2026-03-13 | FINAL |   |
| 2600315 | 128403 | 2026-01-26 | 2026-03-11 | 03 | 62 | M | Medicare A | D. Grant MD | J96.21 | 207 | J96.21 | CA | 2026-03-16 | FINAL | Trach done here by Dr. Riley, OR 1. Came to us orally intubated. |
| 2600334 | 132447 | 2026-02-14 | 2026-03-12 | 06 | 55 | F | Commercial | G. Riley MD | K65.1 | 371 | K65.1 | CA | 2026-03-16 | FINAL |   |
| 2600346 | 139847 | 2026-02-19 | 2026-03-12 | 50 | 83 | F | Medicare A | G. Riley MD | J15.1 | 177 | J15.1 | MM | 2026-03-16 | FINAL |   |
| 2600325 | 129816 | 2026-02-08 | 2026-03-13 | 06 | 60 | M | Medicare Advantage | G. Riley MD | E11.621 | 638 | E11.621 | MM | 2026-03-16 | FINAL |   |
| 2600356 | 115546 | 2026-02-23 | 2026-03-14 | 20 | 72 | M | Medicare A | D. Grant MD | J15.1 | 177 | J15.1 | CA | 2026-03-18 | FINAL | Expired 03/14 0410 |
| 2600337 | 107782 | 2026-02-14 | 2026-03-16 | 03 | 64 | F | Medicare A | G. Riley MD | A41.02 | 870 | A41.02 | CA | 2026-03-19 | FINAL |   |
| 2600343 | 112162 | 2026-02-16 | 2026-03-17 | 65 | 67 | M | Medicare A | D. Grant MD | G12.21 | 207 | J96.21 | CA | 2026-03-20 | FINAL | PDX resequenced on final review per Dr. Grant addendum |
| 2600349 | 111032 | 2026-02-20 | 2026-03-17 | 62 | 70 | F | Medicare A | D. Grant MD | N17.9 | 682 | N17.9 | MM | 2026-03-23 | QUERY | Query Q-26-0188 open (Grant, sent 03/30): severity of malnutrition. Indicators for severe. No answer as of 04/07. |
| 2600327 | 128632 | 2026-02-12 | 2026-03-18 | 03 | 75 | M | Medicare A | G. Riley MD | L89.154 | 592 | L89.154 | MM | 2026-03-25 | FINAL |   |
| 2600359 | 114057 | 2026-02-24 | 2026-03-19 | 06 | 59 | M | VA Community Care | G. Riley MD | T82.7XXA | 314 | T82.7XXA | MM | 2026-03-25 | FINAL |   |
| 2600367 | 110274 | 2026-02-28 | 2026-03-20 | 06 | 65 | F | Commercial | G. Riley MD | T81.49XA | 863 | T81.49XA | CA | 2026-03-25 | FINAL |   |
| 2600375 | 114526 | 2026-03-05 | 2026-03-21 | 03 | 88 | F | Medicare A | D. Grant MD | S72.141D | 560 | S72.141D | MM | 2026-03-27 | FINAL |   |
| 2600360 | 137582 | 2026-02-25 | 2026-03-23 | 03 | 73 | M | Medicare Advantage | D. Grant MD | J96.21 | 189 | J96.21 | CA | 2026-03-30 | FINAL | BiPAP only, no invasive vent this stay |
| 2600345 | 136504 | 2026-02-17 | 2026-03-24 | 03 | 57 | F | Health First Colorado | G. Riley MD | M46.28 | 539 | M46.28 | CA | 2026-03-30 | FINAL |   |
| 2600379 | 112434 | 2026-03-07 | 2026-03-25 | 01 | 52 | M | Commercial | G. Riley MD | G06.1 | 095 | G06.1 | MM | 2026-03-30 | FINAL |   |
| 2600370 | 129352 | 2026-03-02 | 2026-03-26 | 03 | 76 | F | Medicare A | D. Grant MD | J18.9 | 193 | J18.9 | MM | 2026-03-30 | QUERY | Query Q-26-0193 open (Grant, sent 04/02): organism of pneumonia. 03/05 sputum heavy Pseudomonas, on cefepime x 14d. |
| 2600384 | 137205 | 2026-03-11 | 2026-03-26 | 06 | 61 | M | Medicare Advantage | G. Riley MD | L03.115 | 603 | L03.115 | CA | 2026-03-30 | FINAL |   |
| 2600358 | 121821 | 2026-02-23 | 2026-03-27 | 03 | 70 | F | Medicare A | D. Grant MD | J69.0 | 177 | J69.0 | CA | 2026-03-31 | FINAL |   |
| 2600383 | 115917 | 2026-03-07 | 2026-03-28 | 06 | 69 | F | Medicare A | G. Riley MD | Z48.815 | 949 | Z48.815 | MM | 2026-04-03 | FINAL |   |
| 2600374 | 108163 | 2026-03-02 | 2026-03-30 | 06 | 66 | F | Medicare Advantage | G. Riley MD | T81.31XA | 920 | T81.31XA | MM | 2026-04-06 | FINAL |   |
| 2600387 | 128702 | 2026-03-11 | 2026-03-30 | 03 | 78 | M | Medicare A | D. Grant MD | A41.9 | 871 | A41.9 | CA | 2026-04-03 | FINAL |   |
| 2600353 | 107206 | 2026-02-22 | 2026-03-31 | 03 | 63 | M | Medicare A | G. Riley MD | L89.154 | 592 | L89.154 | CA | 2026-04-07 | FINAL |   |

**Sheet: Diagnoses**

| Unaweep Specialty Hospital (LTCH) - Discharge abstract export |   |   |   |   |
|---|---|---|---|---|
| Discharge dates 03/01/2026 - 03/31/2026   All payers   Run 04/07/2026 16:42   Report HIM-ABS-02 |   |   |   |   |
| ACCT | SEQ | ICD10\_CM | DESCRIPTION | POA |
| 2600317 | 1 | J96.21 | Acute and chronic respiratory failure with hypoxia | Y |
| 2600317 | 2 | J15.1 | Pneumonia due to Pseudomonas | Y |
| 2600317 | 3 | J44.0 | COPD with (acute) lower respiratory infection | Y |
| 2600317 | 4 | E43 | Unspecified severe protein-calorie malnutrition | Y |
| 2600317 | 5 | Z99.11 | Dependence on respirator \[ventilator\] status |   |
| 2600317 | 6 | Z93.0 | Tracheostomy status |   |
| 2600317 | 7 | I10 | Essential (primary) hypertension | Y |
| 2600317 | 8 | Z87.891 | Personal history of nicotine dependence |   |
| 2600331 | 1 | A41.9 | Sepsis, unspecified organism | Y |
| 2600331 | 2 | N39.0 | Urinary tract infection, site not specified | Y |
| 2600331 | 3 | N17.9 | Acute kidney failure, unspecified | Y |
| 2600331 | 4 | B96.20 | Unsp Escherichia coli as the cause of diseases classd elswhr | Y |
| 2600331 | 5 | E11.22 | Type 2 diabetes mellitus with diabetic chronic kidney disease | Y |
| 2600331 | 6 | N18.30 | Chronic kidney disease, stage 3 unspecified | Y |
| 2600331 | 7 | I12.9 | Hypertensive chronic kidney disease w stg 1-4/unsp chr kdny | Y |
| 2600331 | 8 | Z79.4 | Long term (current) use of insulin |   |
| 2600314 | 1 | M46.28 | Osteomyelitis of vertebra, sacral and sacrococcygeal region | Y |
| 2600314 | 2 | L89.154 | Pressure ulcer of sacral region, stage 4 | Y |
| 2600314 | 3 | G82.20 | Paraplegia, unspecified | Y |
| 2600314 | 4 | D62 | Acute posthemorrhagic anemia | N |
| 2600314 | 5 | B95.62 | Methicillin resis staph infct causing diseases classd elswhr | Y |
| 2600314 | 6 | Z74.01 | Bed confinement status |   |
| 2600324 | 1 | J69.0 | Pneumonitis due to inhalation of food and vomit | Y |
| 2600324 | 2 | J15.1 | Pneumonia due to Pseudomonas | N |
| 2600324 | 3 | E44.0 | Moderate protein-calorie malnutrition | Y |
| 2600324 | 4 | I69.391 | Dysphagia following cerebral infarction |   |
| 2600324 | 5 | R13.12 | Dysphagia, oropharyngeal phase | Y |
| 2600324 | 6 | F03.90 | Unsp dementia, unsp severity, without behavioral disturbance | Y |
| 2600324 | 7 | Z93.1 | Gastrostomy status |   |
| 2600312 | 1 | A41.51 | Sepsis due to Escherichia coli | Y |
| 2600312 | 2 | R65.21 | Severe sepsis with septic shock | Y |
| 2600312 | 3 | J96.01 | Acute respiratory failure with hypoxia | Y |
| 2600312 | 4 | N17.0 | Acute kidney failure with tubular necrosis | Y |
| 2600312 | 5 | G72.81 | Critical illness myopathy | Y |
| 2600312 | 6 | D62 | Acute posthemorrhagic anemia | N |
| 2600312 | 7 | Z99.11 | Dependence on respirator \[ventilator\] status |   |
| 2600350 | 1 | J96.22 | Acute and chronic respiratory failure with hypercapnia | Y |
| 2600350 | 2 | E66.2 | Morbid (severe) obesity with alveolar hypoventilation | Y |
| 2600350 | 3 | Z68.43 | Body mass index \[BMI\] 50.0-59.9, adult |   |
| 2600350 | 4 | I50.32 | Chronic diastolic (congestive) heart failure | Y |
| 2600350 | 5 | G47.33 | Obstructive sleep apnea (adult) (pediatric) | Y |
| 2600350 | 6 | E11.9 | Type 2 diabetes mellitus without complications | Y |
| 2600323 | 1 | I33.0 | Acute and subacute infective endocarditis | Y |
| 2600323 | 2 | N17.0 | Acute kidney failure with tubular necrosis | Y |
| 2600323 | 3 | I50.22 | Chronic systolic (congestive) heart failure | Y |
| 2600323 | 4 | B95.61 | Methicillin susceptible Staph infct causing dis classd elswhr | Y |
| 2600323 | 5 | Z95.2 | Presence of prosthetic heart valve |   |
| 2600323 | 6 | Z79.01 | Long term (current) use of anticoagulants |   |
| 2600363 | 1 | J44.1 | COPD with (acute) exacerbation | Y |
| 2600363 | 2 | J96.11 | Chronic respiratory failure with hypoxia | Y |
| 2600363 | 3 | Z99.81 | Dependence on supplemental oxygen |   |
| 2600363 | 4 | I10 | Essential (primary) hypertension | Y |
| 2600363 | 5 | K21.9 | Gastro-esophageal reflux disease without esophagitis | Y |
| 2600320 | 1 | L89.314 | Pressure ulcer of right buttock, stage 4 | Y |
| 2600320 | 2 | E43 | Unspecified severe protein-calorie malnutrition | Y |
| 2600320 | 3 | G82.20 | Paraplegia, unspecified | Y |
| 2600320 | 4 | D62 | Acute posthemorrhagic anemia | N |

… (147 more rows in the original file)

**Sheet: Procedures**

| Unaweep Specialty Hospital (LTCH) - Discharge abstract export |   |   |   |   |
|---|---|---|---|---|
| Discharge dates 03/01/2026 - 03/31/2026   All payers   Run 04/07/2026 16:42   Report HIM-ABS-02 |   |   |   |   |
| ACCT | SEQ | ICD10\_PCS | DESCRIPTION | PROC\_DT |
| 2600317 | 1 | 5A1955Z | Respiratory ventilation, greater than 96 consecutive hours | 2026-01-30 |
| 2600317 | 2 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-02-02 |
| 2600331 | 1 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-02-14 |
| 2600314 | 1 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-01-27 |
| 2600314 | 2 | 30233N1 | Transfusion of nonautologous red blood cells into peripheral vein, percutaneous approach | 2026-02-04 |
| 2600324 | 1 | 0DH63UZ | Insertion of feeding device into stomach, percutaneous approach | 2026-02-14 |
| 2600312 | 1 | 5A1955Z | Respiratory ventilation, greater than 96 consecutive hours | 2026-01-23 |
| 2600312 | 2 | 5A1D70Z | Performance of urinary filtration, intermittent, &lt;6 hrs per day | 2026-01-25 |
| 2600350 | 1 | 5A1945Z | Respiratory ventilation, 24-96 consecutive hours | 2026-02-21 |
| 2600323 | 1 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-02-07 |
| 2600320 | 1 | 0JB90ZZ | Excision of buttock subcutaneous tissue and fascia, open approach | 2026-02-03 |
| 2600320 | 2 | 0HR8X74 | Replacement of buttock skin with autologous tissue substitute, partial thickness, external approach | 2026-02-14 |
| 2600320 | 3 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-01-31 |
| 2600326 | 1 | 0JB80ZZ | Excision of abdomen subcutaneous tissue and fascia, open approach | 2026-02-14 |
| 2600326 | 2 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-02-12 |
| 2600315 | 1 | 5A1955Z | Respiratory ventilation, greater than 96 consecutive hours | 2026-01-26 |
| 2600315 | 2 | 0B110F4 | Bypass trachea to cutaneous with tracheostomy device, open approach | 2026-02-03 |
| 2600315 | 3 | 0DH63UZ | Insertion of feeding device into stomach, percutaneous approach | 2026-02-03 |
| 2600334 | 1 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-02-14 |
| 2600325 | 1 | 0JBQ0ZZ | Excision of right foot subcutaneous tissue and fascia, open approach | 2026-02-13 |
| 2600325 | 2 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-02-10 |
| 2600337 | 1 | 5A1955Z | Respiratory ventilation, greater than 96 consecutive hours | 2026-02-14 |
| 2600337 | 2 | 0JB70ZZ | Excision of back subcutaneous tissue and fascia, open approach | 2026-02-20 |
| 2600337 | 3 | 30233N1 | Transfusion of nonautologous red blood cells into peripheral vein, percutaneous approach | 2026-02-22 |
| 2600343 | 1 | 5A1955Z | Respiratory ventilation, greater than 96 consecutive hours | 2026-02-16 |
| 2600359 | 1 | 5A1D70Z | Performance of urinary filtration, intermittent, &lt;6 hrs per day | 2026-02-25 |
| 2600359 | 2 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-02-28 |
| 2600367 | 1 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-02-28 |
| 2600360 | 1 | 5A09558 | Assist with respiratory ventilation, &gt;96 consec hrs, intermittent positive airway pressure | 2026-02-25 |
| 2600345 | 1 | 0JB70ZZ | Excision of back subcutaneous tissue and fascia, open approach | 2026-02-22 |
| 2600345 | 2 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-02-18 |
| 2600379 | 1 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-03-08 |
| 2600358 | 1 | 5A1955Z | Respiratory ventilation, greater than 96 consecutive hours | 2026-02-23 |
| 2600358 | 2 | 0B21XFZ | Change tracheostomy device in trachea, external approach | 2026-03-07 |
| 2600387 | 1 | 02HV33Z | Insertion of infusion device into superior vena cava, percutaneous approach | 2026-03-12 |
| 2600353 | 1 | 0JB70ZZ | Excision of back subcutaneous tissue and fascia, open approach | 2026-03-01 |
| 2600353 | 2 | 30233N1 | Transfusion of nonautologous red blood cells into peripheral vein, percutaneous approach | 2026-03-03 |
