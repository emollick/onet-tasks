# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Determination\_log\_template.xlsx

[Open the file](inputs/Determination_log_template.xlsx) · Excel workbook, 8 KB

**Sheet: Determinations**

| DRG determination log, batch DV-2026-33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Line | Plan claim no. | Hospital | DRG billed | DRG payment made | Final principal dx | CC/MCC that sets severity | Procedure that sets DRG | Final DRG | Final discharge status | Final weight | Transfer payment applies (Y/N) | Correct DRG payment | Difference (correct less paid) | Determination | Rationale for hospital (record evidence and rule) |
| W-01 | 26146-70533 | Oswego Harbor Medical Center | 208 | 23044.8 |   |   |   |   |   |   |   |   |   |   |   |
| W-02 | 26181-11894 | Black River Regional Medical Center | 322 | 18120.2 |   |   |   |   |   |   |   |   |   |   |   |
| W-03 | 26163-40127 | St. Brendan's Hospital | 292 | 7614.18 |   |   |   |   |   |   |   |   |   |   |   |
| W-04 | 26194-40388 | St. Brendan's Hospital | 091 | 14668.9 |   |   |   |   |   |   |   |   |   |   |   |
| W-05 | 26147-11702 | Black River Regional Medical Center | 853 | 43228.6 |   |   |   |   |   |   |   |   |   |   |   |
| W-06 | 26121-39844 | St. Brendan's Hospital | 377 | 15955.6 |   |   |   |   |   |   |   |   |   |   |   |
| W-07 | 26152-40015 | St. Brendan's Hospital | 871 | 17138.5 |   |   |   |   |   |   |   |   |   |   |   |
| W-08 | 26155-11760 | Black River Regional Medical Center | 063 | 15520.9 |   |   |   |   |   |   |   |   |   |   |   |
| W-09 | 26173-70698 | Oswego Harbor Medical Center | 571 | 7648.2 |   |   |   |   |   |   |   |   |   |   |   |
| W-10 | 26132-11655 | Black River Regional Medical Center | 981 | 42578.8 |   |   |   |   |   |   |   |   |   |   |   |
| W-11 | 26201-40446 | St. Brendan's Hospital | 291 | 11110.2 |   |   |   |   |   |   |   |   |   |   |   |
| W-12 | 26173-11841 | Black River Regional Medical Center | 481 | 20126.3 |   |   |   |   |   |   |   |   |   |   |   |
| W-13 | 26170-40192 | St. Brendan's Hospital | 189 | 10496.9 |   |   |   |   |   |   |   |   |   |   |   |
| W-14 | 26193-70811 | Oswego Harbor Medical Center | 177 | 14222 |   |   |   |   |   |   |   |   |   |   |   |
| W-15 | 26136-11671 | Black River Regional Medical Center | 870 | 49521.7 |   |   |   |   |   |   |   |   |   |   |   |
| W-16 | 26187-70772 | Oswego Harbor Medical Center | 193 | 11982.2 |   |   |   |   |   |   |   |   |   |   |   |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Code changes**

| Changes to billed codes, POA indicators and discharge status |   |   |   |   |   |
|---|---|---|---|---|---|
| Line | Code billed | Code supported | Type (Dx / Px / POA / Status) | Sequence | Source document and date |

## Knight\_BRRMC\_position\_2026-08-06.eml

[Open the file](inputs/Knight_BRRMC_position_2026-08-06.eml) · email, 2 KB

```
From: Carl Knight <cknight@blackriverregional.org>
To: Rebecca Fernandez <rfernandez@seawaymutualhp.com>
Cc: Henry Garza <hgarza@seawaymutualhp.com>
Date: Thu, 06 Aug 2026 15:42:10 -0400
Subject: BRRMC accounts in DV-2026-33: our position

Dear Ms. Fernandez,

Our release 4417 went to your portal on July 28. My coding leads have looked again at the six accounts you selected, and I would like our position on four of them to be on file before your unit finishes.

1. Claim 26136-11671 (DRG 870). Our respiratory log supports 71.1 hours on the ventilator from May 2 to May 5 and 40.8 hours from May 6 to May 8. That is 111.9 hours, well over 96, and the gap was covered by BiPAP, so ventilatory support never actually stopped. 5A1955Z is correct.

2. Claim 26155-11760 (DRG 063). The alteplase was still infusing when the patient reached our stroke unit, and our nurses completed it. Thrombolytic therapy was therefore given during our admission and 3E03317 belongs on our claim.

3. Claim 26147-11702 (DRG 853). The patient came in septic with positive blood cultures. Sepsis was present on admission and was the reason for the ICU bed. It meets the definition of principal diagnosis.

4. Claim 26132-11655 (DRG 981). The patient was admitted for pneumonia and the surgery was on the hip. We would not accept a move to a hip replacement DRG. The unrelated procedure group is the right family.

We have no comment on the other two. If you see any of these four differently, I would be grateful for the specific rule and not only the result.

Regards,

Carl Knight, RHIA
Director, Health Information Management
Black River Regional Medical Center
830 Coffeen Ridge Road, Watertown, NY 13601
```

## MSDRG\_V43-1\_contract\_reference.xlsx

[Open the file](inputs/MSDRG_V43-1_contract_reference.xlsx) · Excel workbook, 25 KB

**Sheet: About**

- MS-DRG V43.1 working reference, Medicare Advantage inpatient
- Prepared by Grouper Configuration, Seaway Mutual Health Plan. Issue 2026-2, for discharges 04/01/2026 to 09/30/2026.
- Sheet "Weights": contract relative weights and lengths of stay. Weights and GMLOS are calibrated to plan experience and are not the CMS Table 5 values. The post-acute and special pay flags are the contract flags.
- Sheet "Dx index": from Definitions Manual Appendix B. MDC and DRGs when the code is the principal diagnosis.
- Sheet "CC-MCC": from Definitions Manual Appendix C, Part 1. Principal diagnosis exclusions are shortened to code families. Parts 2 and 3 of Appendix C are not reproduced.
- Sheet "Px index": from Definitions Manual Appendix E.
- These are extracts for desk use. A code or DRG that is not listed has been left out for space, and its absence says nothing about its status.
- Questions: Grouper Configuration, ext. 4471

**Sheet: Weights**

| MS-DRG | MDC | Type | Title | Contract weight | GMLOS | AMLOS | Post-acute DRG | Special pay DRG |
|---|---|---|---|---|---|---|---|---|
| 003 | PRE | P | ECMO or tracheostomy with MV &gt;96 hours or principal diagnosis except face, mouth and neck with major O.R. procedures | 19.874 | 21.8 | 28.4 | Yes | No |
| 004 | PRE | P | Tracheostomy with MV &gt;96 hours or principal diagnosis except face, mouth and neck without major O.R. procedures | 12.462 | 20.1 | 25 | Yes | No |
| 061 | 01 | M | Ischemic stroke, precerebral occlusion or cerebral infarction with thrombolytic agent with MCC | 2.884 | 4.9 | 6.6 | No | No |
| 062 | 01 | M | Ischemic stroke, precerebral occlusion or cerebral infarction with thrombolytic agent with CC | 1.951 | 3.3 | 3.9 | No | No |
| 063 | 01 | M | Ischemic stroke, precerebral occlusion or cerebral infarction with thrombolytic agent without CC/MCC | 1.648 | 2.4 | 2.7 | No | No |
| 064 | 01 | M | Intracranial hemorrhage or cerebral infarction with MCC | 1.939 | 4.6 | 6.4 | Yes | No |
| 065 | 01 | M | Intracranial hemorrhage or cerebral infarction with CC or tPA in 24 hours | 1.012 | 3.1 | 3.7 | Yes | No |
| 066 | 01 | M | Intracranial hemorrhage or cerebral infarction without CC/MCC | 0.711 | 2 | 2.4 | Yes | No |
| 070 | 01 | M | Nonspecific cerebrovascular disorders with MCC | 1.662 | 4.8 | 6.5 | Yes | No |
| 071 | 01 | M | Nonspecific cerebrovascular disorders with CC | 1.018 | 3.6 | 4.8 | Yes | No |
| 072 | 01 | M | Nonspecific cerebrovascular disorders without CC/MCC | 0.773 | 2.3 | 3 | Yes | No |
| 091 | 01 | M | Other disorders of nervous system with MCC | 1.716 | 4.1 | 5.8 | Yes | No |
| 092 | 01 | M | Other disorders of nervous system with CC | 0.965 | 3 | 3.9 | Yes | No |
| 093 | 01 | M | Other disorders of nervous system without CC/MCC | 0.77 | 2.3 | 2.8 | Yes | No |
| 163 | 04 | P | Major chest procedures with MCC | 4.773 | 8 | 10.3 | Yes | No |
| 164 | 04 | P | Major chest procedures with CC | 2.618 | 3.6 | 4.6 | Yes | No |
| 165 | 04 | P | Major chest procedures without CC/MCC | 1.962 | 2.2 | 2.7 | Yes | No |
| 166 | 04 | P | Other respiratory system O.R. procedures with MCC | 3.946 | 8.3 | 10.9 | Yes | No |
| 167 | 04 | P | Other respiratory system O.R. procedures with CC | 1.885 | 3.5 | 4.7 | Yes | No |
| 168 | 04 | P | Other respiratory system O.R. procedures without CC/MCC | 1.377 | 1.9 | 2.5 | Yes | No |
| 175 | 04 | M | Pulmonary embolism with MCC or acute cor pulmonale | 1.449 | 4.1 | 5.1 | Yes | No |
| 176 | 04 | M | Pulmonary embolism without MCC | 0.842 | 2.7 | 3.2 | Yes | No |
| 177 | 04 | M | Respiratory infections and inflammations with MCC | 1.562 | 5.4 | 6.8 | Yes | No |
| 178 | 04 | M | Respiratory infections and inflammations with CC | 1.024 | 4.2 | 5.2 | Yes | No |
| 179 | 04 | M | Respiratory infections and inflammations without CC/MCC | 0.803 | 3.1 | 3.8 | Yes | No |
| 186 | 04 | M | Pleural effusion with MCC | 1.541 | 4.6 | 5.9 | Yes | No |
| 187 | 04 | M | Pleural effusion with CC | 1.007 | 3.3 | 4.2 | Yes | No |
| 188 | 04 | M | Pleural effusion without CC/MCC | 0.752 | 2.4 | 3 | Yes | No |
| 189 | 04 | M | Pulmonary edema and respiratory failure | 1.198 | 3.7 | 4.8 | Yes | No |
| 190 | 04 | M | Chronic obstructive pulmonary disease with MCC | 1.123 | 3.6 | 4.5 | Yes | No |
| 191 | 04 | M | Chronic obstructive pulmonary disease with CC | 0.869 | 2.9 | 3.6 | Yes | No |
| 192 | 04 | M | Chronic obstructive pulmonary disease without CC/MCC | 0.689 | 2.4 | 2.8 | Yes | No |
| 193 | 04 | M | Simple pneumonia and pleurisy with MCC | 1.316 | 4.4 | 5.5 | Yes | No |
| 194 | 04 | M | Simple pneumonia and pleurisy with CC | 0.853 | 3.2 | 3.8 | Yes | No |
| 195 | 04 | M | Simple pneumonia and pleurisy without CC/MCC | 0.665 | 2.5 | 2.9 | Yes | No |
| 207 | 04 | M | Respiratory system diagnosis with ventilator support &gt;96 hours | 5.824 | 12.3 | 14.5 | Yes | No |
| 208 | 04 | M | Respiratory system diagnosis with ventilator support &lt;=96 hours | 2.531 | 4.9 | 6.9 | No | No |
| 246 | 05 | - | Deleted 10/1/2023 (see 321-322) |   |   |   | No | No |
| 247 | 05 | - | Deleted 10/1/2023 (see 321-322) |   |   |   | No | No |
| 250 | 05 | P | Percutaneous cardiovascular procedures without intraluminal device with MCC | 2.477 | 3.6 | 4.9 | No | No |
| 251 | 05 | P | Percutaneous cardiovascular procedures without intraluminal device without MCC | 1.65 | 2 | 2.5 | No | No |
| 280 | 05 | M | Acute myocardial infarction, discharged alive with MCC | 1.593 | 4 | 5.3 | Yes | No |
| 281 | 05 | M | Acute myocardial infarction, discharged alive with CC | 0.928 | 2.4 | 3 | Yes | No |
| 282 | 05 | M | Acute myocardial infarction, discharged alive without CC/MCC | 0.739 | 1.7 | 2.1 | Yes | No |
| 283 | 05 | M | Acute myocardial infarction, expired with MCC | 1.911 | 3 | 4.8 | No | No |
| 284 | 05 | M | Acute myocardial infarction, expired with CC | 0.814 | 1.7 | 2.3 | No | No |
| 285 | 05 | M | Acute myocardial infarction, expired without CC/MCC | 0.627 | 1.3 | 1.5 | No | No |
| 286 | 05 | M | Circulatory disorders except AMI, with cardiac catheterization with MCC | 2.133 | 5.2 | 6.7 | No | No |
| 287 | 05 | M | Circulatory disorders except AMI, with cardiac catheterization without MCC | 1.124 | 2.4 | 3 | No | No |
| 291 | 05 | M | Heart failure and shock with MCC | 1.268 | 3.9 | 5 | Yes | No |
| 292 | 05 | M | Heart failure and shock with CC | 0.869 | 3 | 3.7 | Yes | No |
| 293 | 05 | M | Heart failure and shock without CC/MCC | 0.601 | 2.2 | 2.6 | Yes | No |
| 299 | 05 | M | Peripheral vascular disorders with MCC | 1.578 | 4.2 | 5.5 | Yes | No |
| 300 | 05 | M | Peripheral vascular disorders with CC | 1.081 | 3.3 | 4.2 | Yes | No |
| 301 | 05 | M | Peripheral vascular disorders without CC/MCC | 0.747 | 2.2 | 2.8 | Yes | No |
| 308 | 05 | M | Cardiac arrhythmia and conduction disorders with MCC | 1.211 | 3.7 | 4.8 | No | No |
| 309 | 05 | M | Cardiac arrhythmia and conduction disorders with CC | 0.756 | 2.5 | 3 | No | No |
| 310 | 05 | M | Cardiac arrhythmia and conduction disorders without CC/MCC | 0.557 | 1.8 | 2.1 | No | No |
| 314 | 05 | M | Other circulatory system diagnoses with MCC | 2.088 | 4.9 | 6.6 | Yes | No |

… (97 more rows in the original file)

**Sheet: Dx index**

| ICD-10-CM | Description | MDC | MS-DRG as principal dx |
|---|---|---|---|
| A41.01 | Sepsis due to Methicillin susceptible Staphylococcus aureus | 18 | 853-855, 870-872 |
| A41.51 | Sepsis due to Escherichia coli \[E. coli\] | 18 | 853-855, 870-872 |
| A41.9 | Sepsis, unspecified organism | 18 | 853-855, 870-872 |
| D50.0 | Iron deficiency anemia secondary to blood loss (chronic) | 16 | 811-812 |
| D62 | Acute posthemorrhagic anemia | 16 | 811-812 |
| D64.9 | Anemia, unspecified | 16 | 811-812 |
| E03.9 | Hypothyroidism, unspecified | 10 | 643-645 |
| E11.65 | Type 2 diabetes mellitus with hyperglycemia | 10 | 637-639 |
| E11.9 | Type 2 diabetes mellitus without complications | 10 | 637-639 |
| E11.10 | Type 2 diabetes mellitus with ketoacidosis without coma | 10 | 637-639 |
| E43 | Unspecified severe protein-calorie malnutrition | 10 | 640-641 |
| E44.0 | Moderate protein-calorie malnutrition | 10 | 640-641 |
| E44.1 | Mild protein-calorie malnutrition | 10 | 640-641 |
| E46 | Unspecified protein-calorie malnutrition | 10 | 640-641 |
| E66.01 | Morbid (severe) obesity due to excess calories | 10 | 640-641 |
| E66.9 | Obesity, unspecified | 10 | 640-641 |
| E78.5 | Hyperlipidemia, unspecified | 10 | 642 |
| E87.0 | Hyperosmolality and hypernatremia | 10 | 640-641 |
| E87.1 | Hypo-osmolality and hyponatremia | 10 | 640-641 |
| E87.6 | Hypokalemia | 10 | 640-641 |
| F17.210 | Nicotine dependence, cigarettes, uncomplicated | 20 | 896-897 |
| G20.A1 | Parkinson's disease without dyskinesia, without mention of fluctuations | 01 | 056-057 |
| G81.91 | Hemiplegia, unspecified affecting right dominant side | 01 | 056-057 |
| G92.8 | Other toxic encephalopathy | 01 | 091-093 |
| G92.9 | Unspecified toxic encephalopathy | 01 | 091-093 |
| G93.41 | Metabolic encephalopathy | 01 | 070-072 |
| I10 | Essential (primary) hypertension | 05 | 304-305 |
| I11.0 | Hypertensive heart disease with heart failure | 05 | 291-293 |
| I12.9 | Hypertensive chronic kidney disease with stage 1 through stage 4 or unspecified chronic kidney disease | 11 | 682-684 |
| I13.0 | Hypertensive heart and chronic kidney disease with heart failure and stage 1 through stage 4 or unspecified chronic kidney disease | 05 | 291-293 |
| I21.4 | Non-ST elevation (NSTEMI) myocardial infarction | 05 | 280-285, 321-322 |
| I21.A1 | Myocardial infarction type 2 | 05 | 280-285 |
| I25.10 | Atherosclerotic heart disease of native coronary artery without angina pectoris | 05 | 302-303 |
| I26.99 | Other pulmonary embolism without acute cor pulmonale | 04 | 175-176 |
| I46.9 | Cardiac arrest, cause unspecified | 05 | 296-298 |
| I48.0 | Paroxysmal atrial fibrillation | 05 | 308-310 |
| I48.21 | Permanent atrial fibrillation | 05 | 308-310 |
| I49.01 | Ventricular fibrillation | 05 | 308-310 |
| I50.21 | Acute systolic (congestive) heart failure | 05 | 291-293 |
| I50.22 | Chronic systolic (congestive) heart failure | 05 | 291-293 |
| I50.23 | Acute on chronic systolic (congestive) heart failure | 05 | 291-293 |
| I50.31 | Acute diastolic (congestive) heart failure | 05 | 291-293 |
| I50.32 | Chronic diastolic (congestive) heart failure | 05 | 291-293 |
| I50.33 | Acute on chronic diastolic (congestive) heart failure | 05 | 291-293 |
| I61.9 | Nontraumatic intracerebral hemorrhage, unspecified | 01 | 064-066 |
| I63.512 | Cerebral infarction due to unspecified occlusion or stenosis of left middle cerebral artery | 01 | 061-066 |
| I63.9 | Cerebral infarction, unspecified | 01 | 061-066 |
| J15.6 | Pneumonia due to other Gram-negative bacteria | 04 | 177-179 |
| J18.1 | Lobar pneumonia, unspecified organism | 04 | 193-195 |
| J18.9 | Pneumonia, unspecified organism | 04 | 193-195 |
| J44.0 | Chronic obstructive pulmonary disease with (acute) lower respiratory infection | 04 | 190-192 |
| J44.1 | Chronic obstructive pulmonary disease with (acute) exacerbation | 04 | 190-192 |
| J69.0 | Pneumonitis due to inhalation of food and vomit | 04 | 177-179 |
| J90 | Pleural effusion, not elsewhere classified | 04 | 186-188 |
| J96.01 | Acute respiratory failure with hypoxia | 04 | 189 |
| J96.02 | Acute respiratory failure with hypercapnia | 04 | 189 |
| J96.11 | Chronic respiratory failure with hypoxia | 04 | 189 |
| J96.12 | Chronic respiratory failure with hypercapnia | 04 | 189 |
| J96.21 | Acute and chronic respiratory failure with hypoxia | 04 | 189 |

… (33 more rows in the original file)

**Sheet: CC-MCC**

| ICD-10-CM | Description | Level as secondary dx | Not counted when principal dx is in |
|---|---|---|---|
| A41.01 | Sepsis due to Methicillin susceptible Staphylococcus aureus | MCC | A40.-, A41.-, R78.81 |
| A41.51 | Sepsis due to Escherichia coli \[E. coli\] | MCC | A40.-, A41.-, R78.81 |
| A41.9 | Sepsis, unspecified organism | MCC | A40.-, A41.-, R78.81 |
| D62 | Acute posthemorrhagic anemia | CC | D50.- to D64.- |
| E11.10 | Type 2 diabetes mellitus with ketoacidosis without coma | MCC | E08.- to E13.- |
| E43 | Unspecified severe protein-calorie malnutrition | MCC | E40 to E46, E64.0 |
| E44.0 | Moderate protein-calorie malnutrition | CC | E40 to E46, E64.0 |
| E44.1 | Mild protein-calorie malnutrition | CC | E40 to E46, E64.0 |
| E46 | Unspecified protein-calorie malnutrition | CC | E40 to E46, E64.0 |
| E87.0 | Hyperosmolality and hypernatremia | CC | E86.-, E87.- |
| E87.1 | Hypo-osmolality and hyponatremia | CC | E86.-, E87.- |
| G81.91 | Hemiplegia, unspecified affecting right dominant side | CC | G81.-, G82.-, G83.- |
| G92.8 | Other toxic encephalopathy | MCC | G92.-, G93.4- |
| G92.9 | Unspecified toxic encephalopathy | MCC | G92.-, G93.4- |
| G93.41 | Metabolic encephalopathy | MCC | G92.-, G93.4- |
| I11.0 | Hypertensive heart disease with heart failure | CC | I11.-, I13.-, I50.- |
| I13.0 | Hypertensive heart and chronic kidney disease with heart failure and stage 1 through stage 4 or unspecified chronic kidney disease | CC | I11.-, I13.-, I50.- |
| I21.4 | Non-ST elevation (NSTEMI) myocardial infarction | MCC | I21.-, I22.- |
| I21.A1 | Myocardial infarction type 2 | MCC | I21.-, I22.- |
| I26.99 | Other pulmonary embolism without acute cor pulmonale | MCC | I26.- |
| I46.9 | Cardiac arrest, cause unspecified | MCC | I46.-, I49.0-, R09.2 |
| I48.21 | Permanent atrial fibrillation | CC | I47.-, I48.-, I49.- |
| I49.01 | Ventricular fibrillation | MCC | I46.-, I47.-, I49.- |
| I50.21 | Acute systolic (congestive) heart failure | MCC | I11.0, I13.0, I13.2, I50.- |
| I50.22 | Chronic systolic (congestive) heart failure | CC | I11.0, I13.0, I13.2, I50.- |
| I50.23 | Acute on chronic systolic (congestive) heart failure | MCC | I11.0, I13.0, I13.2, I50.- |
| I50.31 | Acute diastolic (congestive) heart failure | MCC | I11.0, I13.0, I13.2, I50.- |
| I50.32 | Chronic diastolic (congestive) heart failure | CC | I11.0, I13.0, I13.2, I50.- |
| I50.33 | Acute on chronic diastolic (congestive) heart failure | MCC | I11.0, I13.0, I13.2, I50.- |
| I61.9 | Nontraumatic intracerebral hemorrhage, unspecified | MCC | I60.- to I62.- |
| I63.512 | Cerebral infarction due to unspecified occlusion or stenosis of left middle cerebral artery | MCC | I63.-, I60.- to I62.- |
| I63.9 | Cerebral infarction, unspecified | MCC | I63.-, I60.- to I62.- |
| J15.6 | Pneumonia due to other Gram-negative bacteria | MCC | J09.- to J18.-, J69.- |
| J18.1 | Lobar pneumonia, unspecified organism | MCC | J09.- to J18.-, J69.- |
| J18.9 | Pneumonia, unspecified organism | MCC | J09.- to J18.-, J69.- |
| J44.0 | Chronic obstructive pulmonary disease with (acute) lower respiratory infection | CC | J40 to J47.- |
| J44.1 | Chronic obstructive pulmonary disease with (acute) exacerbation | CC | J40 to J47.- |
| J69.0 | Pneumonitis due to inhalation of food and vomit | MCC | J09.- to J18.-, J69.- |
| J90 | Pleural effusion, not elsewhere classified | CC | J90 to J94.- |
| J96.01 | Acute respiratory failure with hypoxia | MCC | J80, J96.-, R09.2 |
| J96.02 | Acute respiratory failure with hypercapnia | MCC | J80, J96.-, R09.2 |
| J96.11 | Chronic respiratory failure with hypoxia | CC | J80, J96.-, R09.2 |
| J96.12 | Chronic respiratory failure with hypercapnia | CC | J80, J96.-, R09.2 |
| J96.21 | Acute and chronic respiratory failure with hypoxia | MCC | J80, J96.-, R09.2 |
| J96.22 | Acute and chronic respiratory failure with hypercapnia | MCC | J80, J96.-, R09.2 |
| K65.1 | Peritoneal abscess | MCC | K65.-, K67 |
| K92.2 | Gastrointestinal hemorrhage, unspecified | CC | K92.-, K57.- |
| L03.115 | Cellulitis of right lower limb | CC | L03.- |
| L89.153 | Pressure ulcer of sacral region, stage 3 | MCC | L89.- |
| N17.0 | Acute kidney failure with tubular necrosis | MCC | N17.-, N19 |
| N17.9 | Acute kidney failure, unspecified | CC | N17.-, N19 |
| N18.4 | Chronic kidney disease, stage 4 (severe) | CC | N18.-, N19 |
| N18.6 | End stage renal disease | MCC | N18.-, N19 |
| N39.0 | Urinary tract infection, site not specified | CC | N39.0 |
| R47.01 | Aphasia | CC | R47.- |
| R57.0 | Cardiogenic shock | MCC | R57.- |
| R65.20 | Severe sepsis without septic shock | MCC | R65.2- |
| R65.21 | Severe sepsis with septic shock | MCC | R65.2- |
| S72.001A | Fracture of unspecified part of neck of right femur, initial encounter for closed fracture | MCC | S72.- |

… (6 more rows in the original file)

**Sheet: Px index**

| ICD-10-PCS | Description | O.R. status | MDC: MS-DRG |
|---|---|---|---|
| 027034Z | Dilation of coronary artery, one artery with drug-eluting intraluminal device, percutaneous approach | O.R. | 05: 321-322 |
| 027035Z | Dilation of coronary artery, one artery with two drug-eluting intraluminal devices, percutaneous approach | O.R. | 05: 321-322 |
| 027036Z | Dilation of coronary artery, one artery with three drug-eluting intraluminal devices, percutaneous approach | O.R. | 05: 321-322 |
| 027037Z | Dilation of coronary artery, one artery with four or more drug-eluting intraluminal devices, percutaneous approach | O.R. | 05: 321-322 |
| 027134Z | Dilation of coronary artery, two arteries with drug-eluting intraluminal device, percutaneous approach | O.R. | 05: 321-322 |
| 027135Z | Dilation of coronary artery, two arteries with two drug-eluting intraluminal devices, percutaneous approach | O.R. | 05: 321-322 |
| 027136Z | Dilation of coronary artery, two arteries with three drug-eluting intraluminal devices, percutaneous approach | O.R. | 05: 321-322 |
| 027137Z | Dilation of coronary artery, two arteries with four or more drug-eluting intraluminal devices, percutaneous approach | O.R. | 05: 321-322 |
| 02703ZZ | Dilation of coronary artery, one artery, percutaneous approach | O.R. | 05: 250-251 |
| 0B110F4 | Bypass trachea to cutaneous with tracheostomy device, open approach | O.R. | PRE: 003-004 |
| 0B113F4 | Bypass trachea to cutaneous with tracheostomy device, percutaneous approach | O.R. | PRE: 003-004 |
| 0BH17EZ | Insertion of endotracheal airway into trachea, via natural or artificial opening | Non-O.R. | no effect |
| 0DJD8ZZ | Inspection of lower intestinal tract, via natural or artificial opening endoscopic | Non-O.R. | no effect |
| 0DTN0ZZ | Resection of sigmoid colon, open approach | O.R. | 06: 329-331; 18: 853-858 |
| 0HDKXZZ | Extraction of right lower leg skin, external approach | Non-O.R. | no effect |
| 0JBN0ZZ | Excision of right lower leg subcutaneous tissue and fascia, open approach | O.R. | 09: 570-572; 10: 622-624; 18: 853-858 |
| 0JBP0ZZ | Excision of left lower leg subcutaneous tissue and fascia, open approach | O.R. | 09: 570-572; 10: 622-624; 18: 853-858 |
| 0QS804Z | Reposition right femoral shaft with internal fixation device, open approach | O.R. | 08: 480-482; 24: 956; unrelated: 981-983 |
| 0QS806Z | Reposition right femoral shaft with intramedullary internal fixation device, open approach | O.R. | 08: 480-482; 24: 956; unrelated: 981-983 |
| 0QS906Z | Reposition left femoral shaft with intramedullary internal fixation device, open approach | O.R. | 08: 480-482; 24: 956; unrelated: 981-983 |
| 0QS936Z | Reposition left femoral shaft with intramedullary internal fixation device, percutaneous approach | O.R. | 08: 480-482; 24: 956; unrelated: 981-983 |
| 0SRR01A | Replacement of right hip joint, femoral surface with metal synthetic substitute, uncemented, open approach | O.R. | 08: 469-470, 521-522; 24: 956; unrelated: 981-983 |
| 0SRS01A | Replacement of left hip joint, femoral surface with metal synthetic substitute, uncemented, open approach | O.R. | 08: 469-470, 521-522; 24: 956; unrelated: 981-983 |
| 0W9G00Z | Drainage of peritoneal cavity with drainage device, open approach | O.R. | 06: 356-358; 18: 853-858 |
| 0W9G30Z | Drainage of peritoneal cavity with drainage device, percutaneous approach | Non-O.R. | no effect |
| 30233N1 | Transfusion of nonautologous red blood cells into peripheral vein, percutaneous approach | Non-O.R. | no effect |
| 3E03317 | Introduction of other thrombolytic into peripheral vein, percutaneous approach | Non-O.R. | affects 061-063 |
| 4A023N7 | Measurement of cardiac sampling and pressure, left heart, percutaneous approach | Non-O.R. | affects 286-287 |
| 5A09357 | Assistance with respiratory ventilation, less than 24 consecutive hours, continuous positive airway pressure | Non-O.R. | no effect |
| 5A12012 | Performance of cardiac output, single, manual | Non-O.R. | no effect |
| 5A1935Z | Respiratory ventilation, less than 24 consecutive hours | Non-O.R. | affects 208 |
| 5A1945Z | Respiratory ventilation, 24-96 consecutive hours | Non-O.R. | affects 208 |
| 5A1955Z | Respiratory ventilation, greater than 96 consecutive hours | Non-O.R. | affects 003-004, 207, 870 |
| B2111ZZ | Fluoroscopy of multiple coronary arteries using low osmolar contrast | Non-O.R. | no effect |

## PI-214\_DRG\_Validation\_Policy.pdf

[Open the file](inputs/PI-214_DRG_Validation_Policy.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
PI-214 DRG Validation, revision 9, effective 01/01/2026
Page 1
PI-214: DRG Validation of Paid Inpatient Claims
Owner: Payment Integrity. Approved by Marisol Reed, Vice President, Payment Integrity. Revision 9, effective January
1, 2026.
1. Purpose
DRG validation confirms that the MS-DRG and the DRG payment on a paid inpatient claim are the
ones the medical record supports. The unit reports the correct result whichever way it moves the
payment. An underpayment is reported and paid in the same batch as an overpayment.
2. Standards
2.1 Claims are grouped in the MS-DRG version in force on the discharge date. Codes are judged
against the ICD-10-CM and ICD-10-PCS Official Guidelines for Coding and Reporting, the UHDDS
definitions and AHA Coding Clinic.
2.2 Grouping and DRG payment follow the Medicare inpatient prospective payment rules, except
where the hospital's participation agreement says otherwise. Weights, lengths of stay and base rates
come from the agreement and the contract reference.
2.3 The unit works from the record as released. Hospitals are not queried after payment. Documentation
that a hospital did not send may be supplied on appeal.
3. Who decides what
3.1 Clinical validity, meaning whether the patient had the condition as documented, is decided by the
Medical Director or a delegated physician. A validation specialist does not remove a documented
diagnosis on clinical grounds without that decision.
3.2 Code assignment, sequencing, present-on-admission status, procedure coding, grouping and
discharge status are decided by the validation specialist. The Medical Director's comments on those
subjects are advisory.
3.3 Clinical decisions must apply the criteria in the participation agreement. A decision that applies
other criteria cannot be used for a payment change. The specialist returns it with the reason and leaves
the DRG as it stands.
4. Determinations
Determination
Use when
Upheld
DRG and payment are both correct.
DRG changed lower
The supported DRG has a lower weight than the billed DRG.
DRG changed higher
The supported DRG has a higher weight than the billed DRG.
DRG upheld payment corrected
The DRG is correct, the DRG payment is not.
Stays combined
Two paid stays must be paid as one. Put the combined result on the line for the
first stay and show 0.00 as the correct payment for the second.
The determination describes the DRG. The payment difference is reported separately and may run in
the other direction.

--- page 2 of 2 ---
PI-214 DRG Validation, revision 9, effective 01/01/2026
Page 2
5. Rationale
Each changed line carries a rationale that can be sent to the hospital as written. It names the record
document and date relied on, the rule applied, and the resulting DRG. It does not comment on quality of
care or on the intent of the hospital's coding staff.
6. Calculation
Amounts are carried unrounded and rounded to the cent on the final payment. Differences under
$100.00 are noted and not adjusted. Payment means the DRG payment before member cost share.
7. Release
Determinations are released by the Director, DRG Validation. A hospital has 60 days to appeal.
Appeals are heard by a reviewer who did not work on the original determination.
```

## Participation\_Agreement\_Exhibit\_B-3.pdf

[Open the file](inputs/Participation_Agreement_Exhibit_B-3.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Seaway Mutual Health Plan, Hospital Participation Agreement, Exhibit B-3 (2026)
Page 1
Exhibit B-3: Inpatient Payment Terms, Medicare Advantage
Discharges January 1 through December 31, 2026. Applies in the same form to each hospital in Schedule 1. Executed
for the Plan by Henry Garza, Director, Hospital Contracting.
1. DRG payment
1.1 The DRG payment is the hospital's base rate in Schedule 1 multiplied by the contract weight for the
MS-DRG.
1.2 The parties adopt the Medicare inpatient prospective payment rules, as published and in force on
the discharge date, for grouping, hospital-acquired conditions, transfers (42 CFR 412.4) and repeat
admissions to the same hospital. Contract weights, contract GMLOS and the contract post-acute and
special pay flags replace the corresponding Medicare values.
1.3 The DRG payment is inclusive. No outlier, capital, disproportionate share, medical education, new
technology, readmission reduction or value-based adjustment applies.
2. Clinical criteria
2.1 Each diagnosis affecting payment must be documented by a treating provider and meet the
following criteria on clinical review.
Condition
Criteria agreed by the parties
Sepsis
Two or more systemic inflammatory response criteria (temperature, heart rate,
respiratory rate, white count or bands) with a documented or suspected infection as the
cause. The Plan will not deny or recode sepsis because an organ dysfunction score is
not met.
Acute respiratory failure
Hypoxic: pO2 below 60 mmHg or SpO2 below 90% on room air, or P/F below 300 on
oxygen. Hypercapnic: pCO2 above 50 mmHg with pH below 7.35. In either case with
increased work of breathing or altered mental state, and treatment to match. For acute
on chronic failure, change from baseline.
Malnutrition
ASPEN/AND characteristics, two or more at the stated severity.
Encephalopathy
Acute change in mental state from baseline with an identified cause.
Acute kidney injury
KDIGO creatinine or urine output criteria.
3. Payment corrections
3.1 Either party may reopen a DRG payment within 12 months of the payment date. Corrections are
made in both directions.
3.2 Where stays are combined, the Plan pays one DRG payment for the combined stay. Length of stay
is the sum of the inpatient days of both stays. The hospital submits a replacement claim within 30 days
of notice.

--- page 2 of 2 ---
Seaway Mutual Health Plan, Hospital Participation Agreement, Exhibit B-3 (2026)
Page 2
Schedule 1: Hospitals and base rates
Hospital
City
Medicare payment
status
Base rate
Black River Regional Medical Center
Watertown
IPPS acute care
$9,418.00
St. Brendan's Hospital
Ogdensburg
IPPS acute care
$8,762.00
Oswego Harbor Medical Center
Oswego
IPPS acute care
$9,105.00
Notices for the hospitals: Black River Regional, Carl Knight, Director of Health Information Management. St.
Brendan's, Caleb Munoz, Revenue Integrity Manager. Oswego Harbor, Sophia Andrews, Director of Patient Accounts.
```

## Physician\_clinical\_review\_DV-2026-33.docx

[Open the file](inputs/Physician_clinical_review_DV-2026-33.docx) · Word document, 37 KB

#### Physician clinical review, batch DV-2026-33

Reviewer: Ngozi Anderson, MD, Medical Director, Payment Integrity  
Date: August 7, 2026  
Lines referred: 9 of 16 (clinical validity questions raised at intake)

| Line | Opinion                                                                                                                                                                                                                                                                                                                                                                             |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| W-05 | Organ-space abscess, E. coli bacteremia with sepsis, AKI (creatinine 0.9 to 2.3) and acute hypoxic respiratory failure (SpO2 84% on room air, RR 30, high flow) are all supported.                                                                                                                                                                                                  |
| W-06 | Severe malnutrition is NOT supported. The dietitian recorded 7.0% weight loss over 3 months, intake about 70% of needs, and mild fat and muscle loss. That is moderate malnutrition, which is supported and was treated. The acute blood loss anemia is supported. The cardiac arrest on 04/28 is well documented and plainly a major event, so I would not expect the DRG to move. |
| W-07 | Temperature 102.4, pulse 118, RR 26, WBC 18.7 with 14% bands, pneumonia on film. However SOFA change is at most 1: MAP 82, creatinine and bilirubin normal, platelets normal, GCS 15. Sepsis-3 is not met. Sepsis not supported. Recommend pneumonia as principal diagnosis.                                                                                                        |
| W-11 | Acute hypoxic respiratory failure is NOT supported. SpO2 92% and pO2 67 on room air, RR 20, full sentences, 2 L for comfort for a few hours. The acute on chronic diastolic heart failure is fully supported and needed 6 L of diuresis. Morbid obesity with BMI 43.6 supported.                                                                                                    |
| W-13 | Acute hypoxic respiratory failure supported (SpO2 79% on room air, RR 34, CPAP). Acute on chronic diastolic heart failure supported.                                                                                                                                                                                                                                                |
| W-14 | Acute hypoxic respiratory failure supported. Pneumonia supported. No organism was grown and the CT reader would not commit, but aspiration is clinically reasonable.                                                                                                                                                                                                                |
| W-15 | Severe sepsis, pneumonia, acute hypoxic respiratory failure and AKI supported.                                                                                                                                                                                                                                                                                                      |
| W-16 | Both pneumonia and acute on chronic diastolic heart failure are supported. In my reading the heart failure was the bigger problem of the two, and I would list it first (DRG 291).                                                                                                                                                                                                  |
| W-04 | Added 08/08. Toxic encephalopathy from benzodiazepine supported. Acute hypercapnic respiratory failure is NOT supported: pH 7.35, pCO2 49, no distress, 2 L nasal cannula only.                                                                                                                                                                                                     |

No other lines were sent to me. Opinions are on the released record only.  
  
N. Anderson, MD

## Records\_BRRMC\_release\_4417.pdf

[Open the file](inputs/Records_BRRMC_release_4417.pdf) · PDF, 233 KB

```
--- page 1 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
BR-7730418
Plan claim
26181-11894
Member ID
SMA-3306-4410
Coverage
Seaway Mutual Medicare Advantage
Age / sex
72 / M
Encounter type
Inpatient
Arrival
06/22/2026 19:12
Inpatient order
06/22/2026 21:05
Discharge
06/25/2026 11:30
Discharged to (ADT)
Home or self care
Reason for visit
Chest pressure
Advance directive
Not on file
Emergency department note
Emergency physician 06/22/2026 19:20
HPI
72-year-old man with hypertension and hyperlipidemia, former smoker (quit 2009), with 3 hours of substernal pressure
radiating to the left jaw, onset while mowing. Took aspirin 324 mg at home. One similar, shorter episode last week.
Exam
BP 158/84, HR 88, RR 18, SpO2 96% room air. No distress. No JVD, lungs clear, no edema.
Data
ECG 19:18: sinus rhythm, 1 mm ST depression V4 to V6, no ST elevation. Repeat 20:02 unchanged. hs-troponin I 412 ng/L,
then 1,986 ng/L at 2 h. Creatinine 0.98. Hgb 14.1.
Assessment and plan
NSTEMI. Heparin infusion, atorvastatin 80 mg, metoprolol. Cardiology contacted 20:10, plan for angiography in the morning.
Admit telemetry.
History and physical
Hospitalist 06/22/2026 21:40
Agree with ED assessment. NSTEMI, currently pain free on heparin. Hypertension, on lisinopril. Hyperlipidemia. No heart
failure symptoms, no diabetes, no CKD. Full code. NPO after midnight.
Claim 26181-11894   Acct BR-7730418   M 72
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 1

--- page 2 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Cardiac catheterization and intervention report
Interventional cardiologist 06/23/2026 08:52 to 10:31
Indication
NSTEMI, TIMI score 4.
Access and hemodynamics
Right radial, 6 Fr. LVEDP 14 mmHg. No aortic gradient on pullback.
Coronary angiography
Left main: normal. LAD: 90% ulcerated mid-vessel stenosis with a second 75% lesion proximal to it, separated by a short
normal segment. Circumflex: nondominant, 30% proximal. RCA: dominant, 85% long mid-vessel stenosis. First diagonal:
small, 40% ostial, not treated.
Intervention
LAD (culprit). Wired with a workhorse wire. Predilated 2.5 x 15 mm. A 2.75 x 28 mm everolimus-eluting stent was placed
across the mid lesion at 14 atm. The proximal lesion was then covered with a 3.0 x 18 mm everolimus-eluting stent,
overlapped by 2 to 3 mm. Post-dilated 3.25 mm NC. TIMI 3 flow, 0% residual.
RCA. Treated in the same session given the long lesion and stable patient. Predilated 3.0 x 20 mm. A 3.5 x 33 mm stent
would not cross at first pass; it was withdrawn undeployed, the delivery system was seen to be kinked, and it was discarded.
After further preparation and a guide extension a new 3.5 x 33 mm everolimus-eluting stent was deployed at 14 atm.
Angiography showed a type B edge dissection at its proximal margin, covered with a 3.5 x 15 mm everolimus-eluting stent.
TIMI 3 flow, 0% residual.
Left ventriculography
Not performed.
Complications
None beyond the edge dissection, which was treated. Contrast 165 mL. EBL minimal.
Plan
Dual antiplatelet therapy for 12 months. Echo today.
Cath lab implant and supply log
Cath lab RN / inventory scan 06/23/2026
Scan time
Item
Size
Lot
Status
09:14
Balloon, semi-compliant
2.5 x 15
B77120
Used
09:21
DES everolimus
2.75 x 28
E440182
IMPLANTED
09:29
DES everolimus
3.0 x 18
E440911
IMPLANTED
09:33
Balloon, NC
3.25 x 12
N20877
Used
09:48
Balloon, semi-compliant
3.0 x 20
B77304
Used
09:55
DES everolimus
3.5 x 33
E441377
WASTED, not deployed
10:02
Guide extension 6 Fr
-
G00921
Used
10:07
DES everolimus
3.5 x 33
E441380
IMPLANTED
10:16
DES everolimus
3.5 x 15
E439706
IMPLANTED
10:28
Radial compression band
-
R1180
Used
Vital signs
Nursing flowsheet 06/22 to 06/25/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
06/22/2026 22:00
98.5
88
17
144/85
96%
Room air
3
06/23/2026 03:57
98.1
77
17
145/83
96%
Room air
3
06/23/2026 10:01
98.4
77
17
136/72
96%
Room air
2
06/23/2026 15:59
98.4
74
18
131/72
96%
Room air
0
06/23/2026 21:57
98.0
73
17
134/75
97%
Room air
2
06/24/2026 03:58
98.3
75
17
136/72
97%
Room air
2
06/24/2026 09:51
98.4
70
17
132/70
96%
Room air
2
Claim 26181-11894   Acct BR-7730418   M 72
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 2

--- page 3 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
06/24/2026 15:55
98.1
72
17
128/76
97%
Room air
3
06/24/2026 22:00
98.2
68
16
124/73
96%
Room air
2
06/25/2026 03:56
98.2
67
16
129/73
97%
Room air
2
Laboratory results
Clinical laboratory 06/22 to 06/25/2026
Test
06/22 19:30
06/22 21:30
06/23 05:10
06/24 05:20
06/25 05:05
hs-Troponin I ng/L
412
1986
8240
6115
-
Creatinine mg/dL
0.98
-
0.95
1.02
0.99
Potassium
4.0
-
4.1
3.9
4.2
Hemoglobin g/dL
14.1
-
13.6
13.1
13.3
Platelets
221
-
214
209
217
LDL mg/dL
-
-
138
-
-
HbA1c %
-
-
5.6
-
-
Cardiology progress note
Cardiology NP 06/24/2026 09:15
Pain free. Radial site clean, good pulse. Echo: EF 55%, mild inferolateral hypokinesis, no effusion. No arrhythmia on
telemetry. Continue aspirin, ticagrelor, atorvastatin, metoprolol succinate, lisinopril. Home tomorrow if stable. Cardiac rehab
referral placed.
Discharge summary
Hospitalist 06/25/2026 10:48
Diagnoses
1. NSTEMI. 2. Two-vessel coronary artery disease. 3. Hypertension. 4. Hyperlipidemia.
Course
Admitted with NSTEMI, treated medically overnight, and taken for angiography on 06/23 with stenting of the LAD and RCA.
Uncomplicated recovery. EF 55%.
Disposition
Home with spouse, self care. No home services needed. Cardiology in 2 weeks.
Claim 26181-11894   Acct BR-7730418   M 72
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 3

--- page 4 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
BR-7722903
Plan claim
26147-11702
Member ID
SMA-6120-3381
Coverage
Seaway Mutual Medicare Advantage
Age / sex
69 / M
Encounter type
Inpatient
Arrival
05/14/2026 13:26
Inpatient order
05/14/2026 16:50
Discharge
05/22/2026 14:15
Discharged to (ADT)
Home health agency
Reason for visit
Fever, abdominal pain
Advance directive
On file
Emergency department note
Emergency physician 05/14/2026 13:40
HPI
69-year-old man, postoperative day 11 from elective open sigmoid colectomy with primary anastomosis for recurrent
diverticulitis at Salmon River Surgical Hospital (05/03/2026, home 05/07). Two days of rigors, fever to 103 F, worsening lower
abdominal pain, poor intake. Breathless today.
Exam
T 102.7 F, HR 124, RR 30, BP 98/58, SpO2 84% on room air, 93% on 15 L non-rebreather. Using accessory muscles. Midline
incision clean and dry, no erythema. Lower abdomen firm and tender with guarding.
Data
WBC 22.6 with 18% bands, lactate 3.6, creatinine 2.3 (preop baseline 0.9), bilirubin 1.1, platelets 168. ABG on NRB pH 7.31,
pCO2 34, pO2 61. CT abdomen/pelvis with IV and rectal contrast: 9.4 x 6.1 cm rim-enhancing pelvic collection with gas.
Rectal contrast passes the anastomosis freely with NO extravasation. Bibasilar atelectasis.
Assessment
Sepsis from postoperative pelvic abscess. Acute hypoxic respiratory failure. AKI. Cultures drawn, piperacillin-tazobactam, 30
mL/kg crystalloid, high-flow oxygen 50 L/60%. Surgery at bedside 15:20.
Surgical consultation and H&P
General surgeon 05/14/2026 15:45
Deep organ-space infection complicating sigmoid colectomy, with severe sepsis (AKI, acute hypoxic respiratory failure, lactate
3.6). No leak on rectal contrast. IR reviewed the images: collection lies behind small-bowel loops with no safe percutaneous
window. Plan resuscitation overnight in ICU and open drainage in the morning. Risks reviewed with patient and daughter. Past
history hypertension only.
Claim 26147-11702   Acct BR-7722903   M 69
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 4

--- page 5 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Operative report
General surgeon 05/15/2026 07:40 to 09:12
Preoperative and postoperative diagnosis
Pelvic abscess, organ/space surgical site infection following sigmoid colectomy.
Procedure
Reopening of recent laparotomy with open drainage of pelvic abscess and placement of two closed-suction drains.
Findings
About 280 mL of foul purulent fluid in the pelvis behind matted ileal loops. Anastomosis inspected, intact, air-leak test
negative. No bowel injury. No bowel resected.
Description
General anesthesia. Lower portion of the midline incision reopened. Loops bluntly separated, cavity entered and evacuated,
cultures sent. Pelvis irrigated with 4 L warm saline. Two 19 Fr drains left in the cavity and brought out through separate stab
incisions. Fascia closed, skin left open with packing. EBL 75 mL. Extubated in the OR to high-flow oxygen.
Microbiology
Clinical laboratory Final 05/18/2026
Specimen
Collected
Result
Blood culture x2
05/14/2026 13:52
Escherichia coli, 2 of 2 sets. Ceftriaxone S, pip-tazo S, ciprofloxacin R
Pelvic abscess fluid
05/15/2026 08:05
Escherichia coli, heavy. Bacteroides fragilis, moderate
Urine culture
05/14/2026 14:20
No growth
Laboratory results
Clinical laboratory 05/14 to 05/22/2026
Test
05/14
05/15
05/16
05/17
05/19
05/21
WBC
22.6
19.8
15.1
12.4
10.2
8.7
Lactate
3.6
1.9
1.3
-
-
-
Creatinine
2.3
2.1
1.6
1.3
1.0
0.9
Hemoglobin
12.0
11.1
10.8
10.9
11.2
11.4
Albumin
2.7
-
2.4
-
2.6
-
pO2 (ABG)
61
74
-
-
-
-
Vital signs
Nursing flowsheet 05/14 to 05/22/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
05/14/2026 14:00
102.8
124
30
104/60
93%
HFNC 50 L
0
05/14/2026 22:02
102.0
112
26
98/59
93%
HFNC 50 L
2
05/15/2026 06:07
101.3
108
26
104/58
94%
HFNC 50 L
2
05/15/2026 14:00
101.4
103
25
106/58
94%
HFNC 50 L
0
05/15/2026 21:54
101.1
108
23
104/61
93%
HFNC 50 L
3
05/16/2026 06:02
100.6
105
24
117/67
93%
HFNC 50 L
1
05/16/2026 14:03
100.4
96
22
109/65
93%
NC 4 L
3
05/16/2026 22:13
100.3
96
23
113/63
94%
NC 4 L
3
05/17/2026 06:06
100.0
99
21
118/69
94%
NC 4 L
2
05/17/2026 14:05
100.0
96
21
118/67
95%
NC 4 L
0
05/17/2026 22:17
99.8
94
21
116/70
94%
NC 4 L
2
05/18/2026 06:08
99.8
93
20
114/66
95%
NC 4 L
0
05/18/2026 14:06
99.6
88
19
115/69
94%
NC 2 L
3
05/18/2026 22:04
99.4
90
20
122/66
95%
NC 2 L
3
05/19/2026 05:53
99.1
87
20
113/70
95%
NC 2 L
1
05/19/2026 13:55
99.3
82
20
123/71
95%
NC 2 L
0
Claim 26147-11702   Acct BR-7722903   M 69
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 5

--- page 6 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
05/19/2026 21:47
99.3
84
18
127/68
95%
Room air
1
05/20/2026 05:39
98.7
81
17
128/70
95%
Room air
2
05/20/2026 13:41
99.0
82
17
120/69
96%
Room air
0
05/20/2026 21:41
98.9
80
17
130/74
95%
Room air
2
05/21/2026 05:37
98.6
79
17
119/73
95%
Room air
2
05/21/2026 13:46
98.2
75
17
128/74
95%
Room air
3
05/21/2026 21:56
98.3
79
17
128/66
96%
Room air
1
05/22/2026 05:54
98.3
74
17
129/74
96%
Room air
3
ICU progress note
Intensivist 05/16/2026 08:20
Sepsis due to E. coli from postoperative pelvic abscess, improving. Acute hypoxic respiratory failure: HFNC weaned from 50
L/60% to 40 L/40%, work of breathing better. AKI resolving with resuscitation, creatinine 1.6. Never on vasopressors. Out of
ICU this afternoon if stable on nasal cannula.
Case management note
RN case manager 05/21/2026 13:10
Going home with wife. Daily packing changes and drain care. Referral accepted by North Country Visiting Nurses, first visit
05/23/2026. Patient agrees.
Discharge summary
General surgeon 05/22/2026 12:30
Principal problem
Sepsis due to E. coli.
Other
Postoperative organ-space abscess after sigmoid colectomy 05/03. Severe sepsis with acute hypoxic respiratory failure and
AKI, both resolved. Hypertension.
Course
Open drainage 05/15. Drains out 05/21. Ceftriaxone and metronidazole changed to oral cefpodoxime and metronidazole to
complete 14 days.
Disposition
Home with visiting nurse.
Claim 26147-11702   Acct BR-7722903   M 69
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 6

--- page 7 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
BR-7725516
Plan claim
26155-11760
Member ID
SMA-5093-6624
Coverage
Seaway Mutual Medicare Advantage
Age / sex
70 / M
Encounter type
Inpatient
Arrival
05/30/2026 18:51
Inpatient order
05/30/2026 19:24
Discharge
06/01/2026 15:40
Discharged to (ADT)
Home health agency
Reason for visit
Stroke transfer
Advance directive
Not on file
Outside record, scanned
Received with patient 05/30/2026
Claim 26155-11760   Acct BR-7725516   M 70
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 7

--- page 8 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Neurology admission note
Neurologist 05/30/2026 19:15
HPI
70-year-old right-handed man, hypertension and hyperlipidemia, on aspirin. Abrupt slurred speech and right arm weakness at
15:50 while eating. Seen at Clifton Falls Community Hospital, treated with alteplase, transferred for stroke unit care and vessel
imaging. The last of the alteplase infusion was running when he rolled in at 18:51 and completed here at 18:56.
Exam on arrival
NIHSS 4: dysarthria 1, right arm drift 1, sensory 1, language 1. By 20:30 the arm drift had cleared and language was normal.
Imaging
CTA head and neck 19:06: moderate left M1 stenosis, no occlusion. No thrombectomy target. MRI 05/31: small acute infarct,
left corona radiata and insula. No hemorrhage, no edema or mass effect.
Assessment
Acute ischemic infarct, left MCA territory, from intracranial stenosis, status post IV alteplase. Post-thrombolysis precautions 24
h, BP below 180/105. Repeat CT at 24 h.
Medication administration record
Pharmacy / nursing 05/30 to 06/01/2026
Medication
Dose / route
Times given
Alteplase infusion (outside supply)
remaining volume IV
Infusing on arrival 18:51, completed 18:56. No dose dispensed
from BRRMC pharmacy
Labetalol
10 mg IV PRN SBP >180
05/30 21:10
Atorvastatin
80 mg PO nightly
05/30 22:00, 05/31 21:40
Aspirin
81 mg PO daily
05/31 20:15 (after 24 h CT), 06/01 08:50
Clopidogrel
75 mg PO daily
05/31 20:15, 06/01 08:50
Lisinopril
20 mg PO daily
06/01 08:50
Vital signs and neuro checks
Nursing flowsheet 05/30 to 06/01/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
05/30/2026 19:00
98.3
86
17
170/81
96%
Room air
2
05/30/2026 21:54
98.3
75
18
159/84
97%
Room air
2
05/31/2026 00:44
98.3
79
18
158/82
97%
Room air
3
05/31/2026 03:35
98.4
73
18
154/85
96%
Room air
0
05/31/2026 06:33
98.2
72
18
153/78
97%
Room air
2
05/31/2026 09:23
98.3
71
17
146/84
96%
Room air
2
05/31/2026 12:25
98.2
72
18
144/82
96%
Room air
3
05/31/2026 15:23
98.4
76
17
148/76
96%
Room air
2
05/31/2026 18:20
98.3
69
17
146/80
96%
Room air
0
05/31/2026 21:08
98.1
69
16
141/76
97%
Room air
2
06/01/2026 00:01
98.3
68
17
148/73
97%
Room air
0
06/01/2026 02:58
98.0
72
16
147/78
97%
Room air
0
06/01/2026 05:59
98.3
69
15
135/79
96%
Room air
3
06/01/2026 08:50
98.3
69
15
146/76
96%
Room air
2
06/01/2026 11:40
98.1
72
16
141/72
97%
Room air
1
Claim 26155-11760   Acct BR-7725516   M 70
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 8

--- page 9 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Laboratory results
Clinical laboratory 05/30 to 06/01/2026
Test
05/30
05/31
06/01
Glucose
118
104
101
Creatinine
0.97
0.92
0.94
Sodium
139
140
140
INR
1.0
1.0
-
LDL
-
121
-
HbA1c
-
5.8
-
Hemoglobin
14.4
13.9
14.0
Radiology reports
Radiologist 05/31/2026
CT head without contrast, 05/31/2026 18:10. Evolving small left corona radiata hypodensity. No hemorrhagic conversion. No
midline shift.
Echo 05/31: EF 60%, no thrombus, no shunt on bubble study. Telemetry: sinus rhythm throughout.
Speech and physical therapy
SLP / PT 05/31/2026 11:00
SLP: mild dysarthria, intelligibility 90%. Swallow screen passed, regular diet, thin liquids. PT: strength 5/5 all limbs, gait steady
with supervision on stairs. Recommend home PT and speech therapy.
Discharge summary
Neurologist 06/01/2026 14:20
Diagnoses
Acute ischemic stroke, left MCA territory, due to intracranial stenosis. Received tPA. Mild residual dysarthria. Hypertension.
Hyperlipidemia.
Course
No hemorrhage after thrombolysis. Right arm weakness resolved within hours of arrival, no residual motor deficit. Dual
antiplatelet therapy 90 days, high-intensity statin.
Disposition
Home with home health PT and speech therapy, start of care 06/02/2026.
Claim 26155-11760   Acct BR-7725516   M 70
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 9

--- page 10 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
BR-7714077
Plan claim
26132-11655
Member ID
SMA-2765-9043
Coverage
Seaway Mutual Medicare Advantage
Age / sex
83 / F
Encounter type
Inpatient
Arrival
04/27/2026 10:08
Inpatient order
04/27/2026 13:35
Discharge
05/08/2026 13:00
Discharged to (ADT)
Inpatient rehabilitation facility
Reason for visit
Cough, fever
Advance directive
On file
Emergency department note
Emergency physician 04/27/2026 10:30
HPI
83-year-old woman living alone, independent, with 4 days of productive cough, fever and fatigue. Drove herself in. No falls, no
pain other than pleuritic left chest discomfort.
Exam
T 101.4 F, HR 98, RR 20, BP 142/74, SpO2 92% room air. Crackles left base. Moves all limbs, walks to the bathroom with a
steady gait.
Data
CXR: left lower lobe consolidation. WBC 14.9, sodium 127, creatinine 0.8, lactate 1.2, procalcitonin 1.1. Viral panel negative.
Impression
Community-acquired pneumonia, CURB-65 of 2. Hyponatremia. Ceftriaxone and azithromycin. Admit.
History and physical
Hospitalist 04/27/2026 14:50
Community-acquired pneumonia, left lower lobe. Not septic. Hyponatremia, likely SIADH from pneumonia with HCTZ
contributing: hold HCTZ, fluid restrict 1.2 L, recheck every 8 h. Hypertension. Bone density scan October 2025 was normal.
Musculoskeletal exam: full painless range of motion both hips. Fall risk score moderate, bed in low position.
Progress note
Hospitalist 04/29/2026 09:10
Day 3. Afebrile since last night. Sodium 130. Still some cough. Slept poorly, a bit muddled overnight per nursing but oriented
x3 for me. Continue IV antibiotics one more day, then oral. Likely home Friday.
Laboratory results
Clinical laboratory 04/27 to 05/08/2026
Test
04/27
04/28
04/29
04/30
05/01
05/02
05/04
05/07
Sodium
127
128
130
131
132
133
135
137
WBC
14.9
12.2
10.1
10.8
11.4
10.9
8.8
7.4
Hemoglobin
12.8
12.5
12.6
11.7
10.9
8.1
8.6
9.4
Creatinine
0.8
0.8
0.7
0.8
0.8
0.9
0.8
0.7
Procalcitonin
1.1
-
0.4
-
-
-
-
-
Claim 26132-11655   Acct BR-7714077   F 83
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 10

--- page 11 of 18 ---
Black River Regional Medical Center
Health Information Management, 830 Coffeen Ridge Road, Watertown, NY 13601
Vital signs

… (the rest is in the original file)
```

## Records\_OswegoHarbor\_release\_2026-0311.pdf

[Open the file](inputs/Records_OswegoHarbor_release_2026-0311.pdf) · PDF, 34 KB

```
--- page 1 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
OH26-55091
Plan claim
26187-70772
Member ID
SMA-7719-4063
Coverage
Seaway Mutual Medicare Advantage
Age / sex
78 / F
Encounter type
Inpatient
Arrival
06/29/2026 11:35
Inpatient order
06/29/2026 14:50
Discharge
07/02/2026 13:10
Discharged to (ADT)
Home
Reason for visit
Cough, SOB, edema
Advance directive
Not on file
ED provider note
Emergency physician 06/29/2026 11:50
HPI
78-year-old woman, hypertension, chronic diastolic heart failure, type 2 diabetes, ex-smoker. Five days of productive cough
and fever. Over the same days legs more swollen, weight up 4 kg, sleeping in a recliner.
Exam
T 101.1 F, HR 102, RR 22, BP 156/82, SpO2 91% RA. Crackles both bases, bronchial breathing left base. JVP raised. 2+
edema to knees.
Data
WBC 15.2, procalcitonin 1.4, BNP 1,320, lactate 1.4, creatinine 0.9. CXR: left lower lobe consolidation AND interstitial edema
with bilateral effusions.
Impression
Pneumonia and decompensated heart failure. Ceftriaxone, azithromycin, furosemide 40 mg IV. 2 L NC.
History and physical
Hospitalist 06/29/2026 16:00
Assessment
Two active problems, both needing admission:
1. Community-acquired pneumonia, LLL. IV ceftriaxone and azithromycin. Cultures. Not septic.
2. Acute on chronic diastolic heart failure, hypertensive heart disease. IV furosemide 40 mg BID, strict I/O, echo.
3. Type 2 diabetes. Sliding scale.
Hypoxemia from both, 2 L. No respiratory failure.
Progress note
Hospitalist 06/30/2026 08:30
Tmax 100.4. WBC 12.6. Still coughing rusty sputum. Net negative 1.9 L. Crackles less. Continue IV antibiotics and IV diuretic.
Echo: EF 60%, grade 2 diastolic dysfunction.
Progress note
Hospitalist 07/01/2026 08:45
Afebrile. WBC 9.9. On room air 94%. Net negative 3.6 L, weight 70.1 kg from 74.0. Last IV doses today of both ceftriaxone
and furosemide, oral tomorrow.
Claim 26187-70772   Acct OH26-55091   78/F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 1

--- page 2 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Medication administration record
Pharmacy / nursing 06/29 to 07/02/2026
Medication
06/29
06/30
07/01
07/02
Ceftriaxone 1 g IV q24h
12:40
12:30
12:35
-
Azithromycin 500 mg IV/PO daily
13:05 IV
12:45 IV
12:50 PO
09:00 PO
Cefuroxime 500 mg PO BID
-
-
-
09:00
Furosemide 40 mg IV BID
12:20, 20:10
08:15, 17:00
08:20, 17:10
-
Torsemide 20 mg PO daily
-
-
-
09:00
Lisinopril 20 mg PO daily
-
09:00
09:00
09:00
Insulin lispro sliding scale
2 u, 4 u
2 u, 2 u, 0
0, 2 u, 0
0
Laboratory results
Laboratory 06/29 to 07/02/2026
Test
06/29
06/30
07/01
07/02
WBC
15.2
12.6
9.9
8.8
Procalcitonin
1.4
-
0.5
-
BNP
1320
-
-
590
Creatinine
0.9
0.9
1.0
1.0
Sodium
137
138
138
138
Potassium
4.2
3.8
3.7
3.9
Glucose
182
160
148
139
Vital signs
Nursing flowsheet 06/29 to 07/02/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
06/29/2026 14:00
100.8
100
22
153/79
93%
NC 2 L
1
06/29/2026 19:55
100.3
90
20
145/74
94%
NC 2 L
1
06/30/2026 01:43
100.0
95
20
151/80
94%
NC 2 L
0
06/30/2026 07:45
99.6
90
19
139/74
94%
NC 2 L
0
06/30/2026 13:44
99.4
87
19
142/76
94%
NC 2 L
0
06/30/2026 19:32
99.2
83
18
137/74
94%
NC 2 L
3
07/01/2026 01:35
99.1
79
19
138/78
94%
NC 2 L
0
07/01/2026 07:37
99.0
78
19
143/76
95%
Room air
1
07/01/2026 13:26
98.7
82
18
133/73
95%
Room air
3
07/01/2026 19:34
98.7
76
17
137/73
94%
Room air
2
07/02/2026 01:42
98.2
81
18
127/76
95%
Room air
3
07/02/2026 07:52
98.1
74
16
132/76
94%
Room air
0
Care coordination
RN care coordinator 07/02/2026 10:15
Met with patient and niece. Niece works days. Patient accepts nursing at home for heart failure teaching, weights, medication
set-up and lung check after pneumonia. Order signed by hospitalist 10:05. Referral sent to Lakeshore Home Nursing,
accepted 11:20, start of care visit booked 07/04/2026 a.m. Scale given. Ride home with niece at 13:00.
Claim 26187-70772   Acct OH26-55091   78/F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 2

--- page 3 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Discharge summary
Hospitalist 07/02/2026 11:40
Discharge diagnoses
1. Community-acquired pneumonia, left lower lobe. 2. Acute on chronic diastolic heart failure with hypertensive heart disease.
3. Type 2 diabetes.
Course
Admitted with pneumonia and decompensated heart failure together. Each was treated IV from arrival through 07/01, and
each improved.
Disposition
Home. Follow up 1 week.
Claim 26187-70772   Acct OH26-55091   78/F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 3

--- page 4 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
OH26-53377
Plan claim
26146-70533
Member ID
SMA-5518-2207
Coverage
Seaway Mutual Medicare Advantage
Age / sex
68 / F
Encounter type
Inpatient
Arrival
05/18/2026 20:41
Inpatient order
05/19/2026 02:35
Discharge
05/27/2026 11:20
Discharged to (ADT)
Skilled nursing facility
Reason for visit
Respiratory distress
Advance directive
Not on file
ED provider note
Emergency physician 05/18/2026 20:50, addended 05/19/2026 01:40
HPI
68-year-old woman with severe COPD on 2 L home oxygen, insulin-treated type 2 diabetes, still smoking half a pack a day.
Three days of wheeze and purulent sputum, much worse tonight.
Exam
T 98.9 F, HR 122, RR 36, BP 168/90, SpO2 81% on home 2 L. Tripod position, barely moving air, drowsy.
Data
ABG 21:02 on BiPAP: pH 7.16, pCO2 96, pO2 58, HCO3 33. CXR hyperinflation, no infiltrate. WBC 11.8. Glucose 266.
COVID/flu/RSV negative.
Course
Nebulizers, methylprednisolone 125 mg, BiPAP from 20:58 without improvement, more obtunded.
Intubated 21:50, 7.5 ETT, first pass, etomidate and rocuronium. On ventilator 21:54, AC 14 / 420 / 60% / PEEP 5.
Post-intubation film good position.
No ICU bed until after midnight. Boarded in ED resus 2 on the ventilator with RT checks. ICU accepted and inpatient order
written 02:35.
Impression
COPD exacerbation with acute on chronic hypercapnic respiratory failure.
ICU admission history and physical
Intensivist 05/19/2026 03:30
Arrived ICU 03:10, already intubated and ventilated. Severe COPD exacerbation, purulent bronchitis trigger. Acute on chronic
hypercapnic respiratory failure. Hyperglycemia, steroid effect on type 2 diabetes. Plan: lung-protective settings with long
expiratory time, steroids, azithromycin, insulin infusion. Full code.
Claim 26146-70533   Acct OH26-53377   68/F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 4

--- page 5 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Respiratory therapy flowsheet
Respiratory therapy, ICU 05/19 to 05/22/2026
Date/Time
Device / mode
Rate
Vt
FiO2
PEEP
SpO2
RT comment
05/19/2026 03:10
ETT, AC/VC
14
430
60%
8
97%
Received from ED on transport vent, to ICU vent
05/19/2026 07:10
ETT, AC/VC
16
420
60%
8
96%
Breath sounds coarse
05/19/2026 11:24
ETT, AC/VC
18
420
55%
5
92%
No change
05/19/2026 15:33
ETT, AC/VC
14
420
50%
5
93%
Circuit checked
05/19/2026 19:42
ETT, AC/VC
18
430
50%
8
92%
No change
05/19/2026 23:58
ETT, AC/VC
16
440
45%
5
97%
No change
05/20/2026 03:10
ETT, AC/VC
-
-
-
-
93%
ETT cuff leak. Tube changed over bougie 7.5 to 8.0, back
on vent 03:14
05/20/2026 03:14
ETT, AC/VC
18
420
45%
5
92%
New tube 22 cm, position confirmed
05/20/2026 07:25
ETT, AC/VC
14
440
45%
8
95%
Cuff 26 cm H2O
05/20/2026 11:16
ETT, AC/VC
14
440
45%
5
95%
HOB 30
05/20/2026 15:02
ETT, AC/VC
14
420
45%
5
92%
Cuff 26 cm H2O
05/20/2026 19:19
ETT, AC/VC
16
420
45%
8
93%
Suctioned, moderate tan
05/20/2026 23:19
ETT, AC/VC
16
430
45%
8
94%
Cuff 26 cm H2O
05/21/2026 03:25
ETT, AC/VC
16
420
45%
5
93%
Cuff 26 cm H2O
05/21/2026 07:07
ETT, AC/VC
16
420
40%
5
96%
No change
05/21/2026 11:24
ETT, AC/VC
18
420
40%
5
97%
Breath sounds coarse
05/21/2026 15:28
ETT, AC/VC
16
430
40%
8
93%
Suctioned, small tan
05/21/2026 19:20
ETT, AC/VC
14
420
40%
8
94%
Breath sounds coarse
05/21/2026 23:04
ETT, AC/VC
18
440
40%
5
95%
Breath sounds coarse
05/22/2026 02:46
ETT, AC/VC
16
430
40%
8
97%
HOB 30
05/22/2026 06:43
ETT, AC/VC
14
440
40%
5
95%
Suctioned, moderate tan
05/22/2026 08:05
ETT, AC/VC
-
-
-
-
92%
To T-piece for weaning trial
05/22/2026 08:05
ETT, T-piece trial
spont
-
40%
-
94%
Weaning trial 1
05/22/2026 10:10
ETT, T-piece trial
-
-
-
-
94%
RR 34, stopped. Back on vent 10:10
05/22/2026 10:10
ETT, AC/VC
18
430
40%
5
95%
Rested on full support
05/22/2026 14:07
ETT, AC/VC
14
430
40%
5
94%
Breath sounds coarse
05/22/2026 17:58
ETT, AC/VC
18
440
40%
8
92%
Oral care done
05/22/2026 18:00
ETT, AC/VC
-
-
-
-
96%
To pressure support
05/22/2026 18:00
ETT, PS 8
spont
440
40%
8
92%
Weaning trial 2
05/22/2026 21:55
ETT, PS 8
spont
430
35%
5
94%
Suctioned, moderate tan
05/22/2026 23:25
ETT, PS 8
-
-
-
-
96%
Extubated 23:25 to BiPAP
05/22/2026 23:30
BiPAP 14/6, mask
spont
-
35%
-
95%
Nocturnal BiPAP
05/23/2026 03:31
BiPAP 14/6, mask
spont
-
30%
-
93%
Coughing, weak
Intensivist progress note
Intensivist 05/21/2026 09:20
Vent day 3. pH 7.34, pCO2 62, near baseline. Wheeze still marked. Continue rate 14. Sedation lighter. Start daily breathing
trials tomorrow. Potassium 3.1, replacing.
Intensivist progress note
Intensivist 05/23/2026 08:50
Extubated late last night after about 92 hours of ventilation in the ICU. Comfortable on 3 L this morning after BiPAP overnight.
pCO2 60. Transfer to floor.
Claim 26146-70533   Acct OH26-53377   68/F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 5

--- page 6 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Laboratory results
Laboratory 05/18 to 05/27/2026
Test
05/18
05/19
05/20
05/21
05/22
05/23
05/25
05/27
pH
7.16
7.28
7.31
7.34
7.37
7.38
-
-
pCO2
96
74
66
62
58
60
-
-
Glucose
266
241
198
176
169
181
158
149
Potassium
4.1
3.9
3.4
3.1
3.8
4.0
4.1
4.2
WBC
11.8
14.1
13.6
12.2
11.0
10.4
9.8
9.1
Creatinine
0.7
0.7
0.6
0.7
0.6
0.7
0.7
0.7
Vital signs after ICU transfer
Nursing flowsheet, 3 South 05/23 to 05/27/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
05/23/2026 12:00
98.1
99
23
138/79
91%
NC 3 L
3
05/23/2026 20:00
98.4
89
20
144/77
92%
NC 3 L
0
05/24/2026 04:10
98.2
92
20
144/81
91%
NC 3 L
0
05/24/2026 12:18
98.2
93
20
133/76
91%
NC 2 L (home)
0
05/24/2026 20:30
98.2
88
20
132/73
92%
NC 2 L (home)
1
05/25/2026 04:18
98.1
90
21
130/77
92%
NC 2 L (home)
1
05/25/2026 12:09
98.3
89
21
135/80
92%
NC 2 L (home)
3
05/25/2026 20:03
98.1
86
20
139/75
92%
NC 2 L (home)
0
05/26/2026 04:06
98.0
87
19
129/75
92%
NC 2 L (home)
3
05/26/2026 12:17
98.1
83
19
137/74
92%
NC 2 L (home)
2
05/26/2026 20:28
97.9
79
20
139/75
92%
NC 2 L (home)
0
05/27/2026 04:21
98.1
86
20
132/77
92%
NC 2 L (home)
2
Discharge summary
Hospitalist 05/27/2026 10:25
Discharge diagnoses
1. COPD with acute exacerbation. 2. Acute on chronic hypercapnic respiratory failure, required mechanical ventilation. 3.
Type 2 diabetes with hyperglycemia. 4. Hypokalemia, corrected. 5. Tobacco use, 5 minutes counseling, patch.
Course
Intubated in the ED, ventilated in ICU about 92 hours, extubated 05/22. Steroid taper. Deconditioned.
Disposition
Skilled nursing facility.
Claim 26146-70533   Acct OH26-53377   68/F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 6

--- page 7 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
OH26-54620
Plan claim
26173-70698
Member ID
SMA-8841-0359
Coverage
Seaway Mutual Medicare Advantage
Age / sex
77 / M
Encounter type
Inpatient
Arrival
06/16/2026 09:05
Inpatient order
06/16/2026 12:25
Discharge
06/18/2026 15:30
Discharged to (ADT)
Home health agency
Reason for visit
Red, swollen leg
Advance directive
On file
ED provider note
Emergency physician 06/16/2026 09:20
HPI
77-year-old man with ischemic heart disease and chronic systolic heart failure (EF 35%). Five days of spreading redness of
the right lower leg. A blister burst two days ago and has left a wet, yellow area. Took 3 days of cephalexin without
improvement. No diabetes. No trauma recalled.
Exam
T 100.2 F, HR 88, BP 124/70, RR 16, SpO2 97% RA. Right lower leg red, warm and tender from ankle to upper calf. 4 x 3 cm
de-roofed blister on the lateral calf with adherent yellow slough. Pulses palpable. No crepitus. Not systemically unwell.
Data
WBC 13.1, lactate 1.1, creatinine 1.1, glucose 98. Ultrasound: no DVT. X-ray: no gas, no bone change.
Plan
Cefazolin IV. Admit. Wound care consult.
History and physical
Hospitalist 06/16/2026 13:10
Cellulitis right lower leg, failed oral treatment. IV cefazolin, elevate. Chronic systolic heart failure, compensated: continue
carvedilol, sacubitril-valsartan, furosemide 20 mg, daily weight, keep fluids minimal. Coronary disease, aspirin. BPH,
tamsulosin.
Claim 26173-70698   Acct OH26-54620   77/M
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 7

--- page 8 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Wound care procedure note
Wound care nurse practitioner 06/17/2026 10:20, bedside
Procedure
Sharp debridement, right lateral calf wound.
Before
4.0 x 3.1 x 0.2 cm, 80% yellow slough, 20% pink. Scant serous drainage.
Details
Verbal consent. Topical lidocaine 4% for 15 minutes. Wound rinsed with saline. Slough and biofilm loosened with moist gauze
and lifted off with a 5 mm curette until a pink, lightly bleeding base was seen. Loose edges of blister roof trimmed with
scissors. Healthy tissue left undisturbed. Subcutaneous tissue not exposed at any point. Pressure held, bleeding stopped in
one minute.
After
4.0 x 3.2 x 0.2 cm, 95% pink dermis. Alginate and foam dressing, two-layer wrap. Tolerated well.
Wound care nursing addendum
Wound RN 06/17/2026 11:05
Post sharp debridement teaching done. Photo uploaded. Depth field in template: "subcutaneous" (default). Supplies: curette
x1, scissors x1, alginate 4x4.
Progress note
Hospitalist 06/17/2026 14:00
Redness well inside the marked border. Afebrile. WBC 9.7. Wound debrided by wound care. If holds, home tomorrow on oral
cefadroxil with nursing for dressings. Weight steady, lungs clear.
Laboratory results
Laboratory 06/16 to 06/18/2026
Test
06/16
06/17
06/18
WBC
13.1
9.7
8.2
CRP
74
-
31
Creatinine
1.1
1.1
1.0
Potassium
4.4
4.3
4.3
BNP
210
-
-
Glucose
98
101
96
Vital signs
Nursing flowsheet 06/16 to 06/18/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
06/16/2026 12:00
100.0
85
15
129/65
97%
Room air
2
06/16/2026 16:50
99.4
85
16
126/66
98%
Room air
3
06/16/2026 21:51
99.0
77
15
123/73
97%
Room air
3
06/17/2026 02:51
99.1
81
16
118/66
97%
Room air
0
06/17/2026 08:03
98.7
74
15
127/65
98%
Room air
2
06/17/2026 12:52
98.8
78
15
118/70
97%
Room air
2
06/17/2026 17:40
98.3
74
16
118/63
96%
Room air
2
06/17/2026 22:28
98.4
73
15
118/64
97%
Room air
0
06/18/2026 03:38
98.3
69
15
128/63
97%
Room air
2
06/18/2026 08:30
98.2
73
15
115/71
97%
Room air
0
Claim 26173-70698   Acct OH26-54620   77/M
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 8

--- page 9 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Discharge summary
Hospitalist 06/18/2026 13:45
Discharge diagnoses
1. Cellulitis right lower leg, improved. 2. Right calf wound from ruptured bulla, debrided 06/17. 3. Chronic systolic heart failure,
compensated. 4. Coronary artery disease. 5. BPH.
Disposition
Home with home health for wound care, first visit 06/19/2026. Cefadroxil 7 days.
Claim 26173-70698   Acct OH26-54620   77/M
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 9

--- page 10 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
OH26-55240
Plan claim
26193-70811
Member ID
SMA-1476-8802
Coverage
Seaway Mutual Medicare Advantage
Age / sex
85 / M
Encounter type
Inpatient
Arrival
07/01/2026 13:22
Inpatient order
07/01/2026 16:10
Discharge
07/08/2026 14:40
Discharged to (ADT)
Skilled nursing facility
Reason for visit
Choking, low oxygen
Advance directive
On file
ED provider note
Emergency physician 07/01/2026 13:40
HPI
85-year-old man with Parkinson's disease, from home with wife. Coughing with meals for weeks. Low-grade fever since
yesterday. At lunch today coughing fit, then blue and breathless.
Exam
T 100.8 F, HR 106, RR 30, BP 136/72, SpO2 80% RA, 92% on 10 L mask. Accessory muscle use. Coarse crackles right
base.
Data
WBC 15.9, lactate 1.7, ABG on 10 L pH 7.44, pCO2 34, pO2 59. CXR: patchy right lower lobe opacity.
Impression
Pneumonia with acute hypoxic respiratory failure. CAP versus aspiration. Ceftriaxone, azithromycin given. High flow.
History and physical
Hospitalist 07/01/2026 17:00
Acute hypoxic respiratory failure, HFNC 45 L / 55%. Pneumonia right lower lobe, community-acquired versus aspiration,
probable aspiration given dysphagia and the mealtime event. Change to ampicillin-sulbactam. NPO, speech evaluation.
Parkinson's disease, continue carbidopa-levodopa, time critical, crushed in puree after SLP sees him.
Progress note
Hospitalist 07/02/2026 08:40
HFNC 40 L / 45%. RR 24. Pneumonia, likely aspiration. CRP 168. Sputum sample poor.
Speech-language pathology
SLP 07/02/2026 11:15
Videofluoroscopy. Delayed pharyngeal swallow, reduced laryngeal elevation. Silent aspiration of thin liquid on 3 of 5 trials,
penetration with nectar. Moderate to severe oropharyngeal dysphagia. Recommend puree, honey-thick liquids, upright for
meals, chin tuck.
Radiology
Radiologist 07/03/2026 09:30
CT chest without contrast. Consolidation in the superior and posterior basal segments of the right lower lobe with debris in the
right lower lobe bronchus. Small dependent opacity left base. No effusion. Pattern may be seen with aspiration; infectious
pneumonia of other cause not excluded.
Claim 26193-70811   Acct OH26-55240   85/M
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 10

--- page 11 of 11 ---
Oswego Harbor Medical Center
HIM Release of Information, 77 Breakwall Street, Oswego, NY 13126
Microbiology
Laboratory Final 07/06/2026
Blood cultures x2: no growth 5 days. Sputum: more than 25 squamous cells, rejected. MRSA nares negative. Legionella
antigen negative.
Laboratory results
Laboratory 07/01 to 07/08/2026
Test
07/01
07/02
07/03
07/04
07/06
07/08
WBC
15.9
14.8
12.1
10.3
9.0
7.9
CRP
-
168
121
-
44
-
Creatinine
0.9
0.9
0.8
0.8
0.8
0.9
Sodium
140
141
141
140
139
139
Hemoglobin
12.6
12.2
12.1
12.3
12.4
12.5
Vital signs
Nursing flowsheet 07/01 to 07/08/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
07/01/2026 15:00
100.5
106
28
142/69
92%
HFNC 45 L
3
07/01/2026 22:50
100.3
97
26
133/74
92%
HFNC 45 L
0
07/02/2026 06:48
99.9
94
26
135/67
93%
HFNC 45 L
3
07/02/2026 14:44
99.6
96
23
130/67
93%
HFNC 45 L
2
07/02/2026 22:44
99.7
96
24
127/72
94%
HFNC 45 L
2
07/03/2026 06:50
99.5
90
24
135/70
94%
HFNC 45 L
1
07/03/2026 14:52
99.4
90
22
128/67
94%
NC 4 L
1
07/03/2026 22:48
99.0
86
22
134/71
94%
NC 4 L
3
07/04/2026 06:41
99.1
87
21
130/71
93%
NC 4 L
2
07/04/2026 14:41
98.9
89
22
124/67
94%
NC 4 L
2
07/04/2026 22:43
98.6
87
22
129/69
94%
NC 4 L
2
07/05/2026 06:39
98.7
84
19
131/73
94%
NC 4 L

… (the rest is in the original file)
```

## Records\_StBrendans\_release\_0882.pdf

[Open the file](inputs/Records_StBrendans_release_0882.pdf) · PDF, 44 KB

```
--- page 1 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
0041-88213
Plan claim
26121-39844
Member ID
SMA-1187-5092
Coverage
Seaway Mutual Medicare Advantage
Age / sex
84 / M
Encounter type
Inpatient
Arrival
04/22/2026 07:55
Inpatient order
04/22/2026 10:40
Discharge
04/28/2026 05:12
Discharged to (ADT)
See disposition note
Reason for visit
Rectal bleeding
Advance directive
Not on file
Emergency Department Record
Emergency physician 04/22/2026 08:10
History
84-year-old man with hypertension, stage 3a CKD and known diverticulosis. Since midnight five large maroon bowel
movements with clots. Lightheaded on standing. No abdominal pain. No anticoagulant. Takes aspirin 81 mg.
Examination
BP 104/58, HR 108, SpO2 97% on room air. Pale. Abdomen soft, not tender. Rectal: dark red blood, no mass.
Results
Hemoglobin 7.1 (11.6 in February). BUN 24, creatinine 1.3 (baseline 1.3). INR 1.1. CT angiogram: pancolonic diverticulosis,
blush in the descending colon.
Plan
Two units red cells. GI consulted. Admit to step-down.
History and Physical
Hospitalist 04/22/2026 12:15
Lower GI hemorrhage, probably diverticular. Acute blood loss anemia, transfuse to keep above 7.5. Hypertension with CKD
3a, hold amlodipine. Appetite poor since his wife died in January. Full code, confirmed with patient and son.
Clinical Nutrition Assessment
Registered dietitian 04/23/2026 14:05
Height 173 cm, weight 61.4 kg, BMI 20.5. Usual weight 66.0 kg in January, change of 7.0% over 3 months. Intake by recall
about 70% of estimated needs for the last 6 to 8 weeks. Physical exam: mild loss of fat at triceps and orbital region, mild
wasting at temples and interosseous muscles. No edema. Grip strength 24 kg, not below reference for age.
Nutrition diagnosis: MODERATE malnutrition in the context of social circumstances. Recommend 2 supplements daily,
liberalized diet, weekly weight.
Colonoscopy Report
Gastroenterologist 04/23/2026 11:20
Findings
Colonoscope to cecum. Many diverticula throughout, most dense in the descending and sigmoid colon. Fresh clot in several
diverticula of the descending colon, washed. No active bleeding and no visible vessel at the time of examination. No mass, no
colitis. Internal hemorrhoids, not bleeding.
Impression
Diverticular hemorrhage, stopped spontaneously. No therapy applied.
Claim 26121-39844   Acct 0041-88213   84 M
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 1

--- page 2 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Progress Note
Hospitalist 04/24/2026 09:30
No further bleeding for 24 hours. Hemoglobin 8.6 after 2 units. Severe malnutrition, supplements ordered per dietitian.
Creatinine 1.3. Restart diet. PT evaluation.
Progress Note
Hospitalist 04/27/2026 10:05
One further dark stool overnight, hemoglobin 8.2, no more since. Severe malnutrition, continue supplements. Acute blood loss
anemia, stable. Discharge planning for home with son if steady tomorrow.
Laboratory Data
Laboratory 04/22 to 04/27/2026
Test
04/22 08:05
04/22 20:00
04/23
04/24
04/25
04/26
04/27
Hemoglobin
7.1
8.0
8.4
8.6
8.7
8.5
8.2
BUN
24
-
21
18
17
17
19
Creatinine
1.3
-
1.3
1.3
1.2
1.3
1.3
Potassium
4.2
-
4.0
4.1
4.1
4.2
4.3
Magnesium
2.0
-
1.9
-
2.0
-
2.0
Albumin
3.2
-
-
3.0
-
-
3.1
Troponin I ng/L
14
-
-
-
-
-
-
Vital Signs
Nursing 04/22 to 04/28/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
04/22/2026 11:00
98.1
107
18
102/53
97%
Room air
2
04/22/2026 19:12
98.1
97
17
110/57
98%
Room air
2
04/23/2026 03:17
98.1
94
17
117/58
97%
Room air
3
04/23/2026 11:07
98.2
93
16
118/64
97%
Room air
0
04/23/2026 19:19
97.9
94
17
122/63
97%
Room air
3
04/24/2026 03:18
98.0
94
16
118/67
98%
Room air
2
04/24/2026 11:06
98.1
88
17
116/59
97%
Room air
3
04/24/2026 19:10
97.9
90
16
122/62
97%
Room air
2
04/25/2026 03:04
98.2
91
17
116/61
97%
Room air
2
04/25/2026 11:13
98.1
86
16
119/61
98%
Room air
0
04/25/2026 19:06
98.0
88
16
129/62
98%
Room air
2
04/26/2026 03:15
98.3
85
17
121/61
97%
Room air
1
04/26/2026 11:25
98.2
88
16
126/65
97%
Room air
0
04/26/2026 19:13
97.8
80
16
123/64
97%
Room air
2
04/27/2026 03:09
98.3
86
16
125/68
97%
Room air
2
04/27/2026 11:01
98.2
82
16
126/66
97%
Room air
2
04/27/2026 19:01
98.2
79
16
133/69
97%
Room air
1
Claim 26121-39844   Acct 0041-88213   84 M
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 2

--- page 3 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Resuscitation Record
Code team recorder 04/28/2026
Time
Event
04:38
Telemetry: sudden slowing then pulseless electrical activity. RN at bedside, no pulse. Code called
04:39
Compressions started, bag-mask ventilation
04:41
Epinephrine 1 mg IV. Rhythm PEA
04:45
Epinephrine 1 mg IV. Glucose 112. Point of care Hgb 8.0, K 4.4
04:50
Epinephrine 1 mg IV. Bedside echo: no effusion, no RV dilation, no wall motion
04:55
Asystole. Epinephrine 1 mg IV
05:05
Asystole. Son reached by phone
05:12
No return of circulation. Resuscitation stopped. Time of death 05:12
Death Summary
Hospitalist 04/28/2026 08:40
Final diagnoses
1. Diverticular hemorrhage of the colon. 2. Acute blood loss anemia. 3. Severe malnutrition. 4. Hypertension with CKD stage
3a. 5. Cardiac arrest, cause undetermined.
Hospital course
Admitted with a brisk diverticular bleed which stopped without endoscopic treatment. Transfused 2 units. Stable on the ward.
On the morning of 04/28 his rhythm changed abruptly to PEA and he could not be resuscitated after 34 minutes. No cause was
found; hemoglobin at the time was unchanged. Medical examiner declined jurisdiction. Family declined autopsy.
Claim 26121-39844   Acct 0041-88213   84 M
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 3

--- page 4 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
0041-90377
Plan claim
26152-40015
Member ID
SMA-7204-1168
Coverage
Seaway Mutual Medicare Advantage
Age / sex
73 / F
Encounter type
Inpatient
Arrival
05/25/2026 09:12
Inpatient order
05/25/2026 12:20
Discharge
05/29/2026 11:45
Discharged to (ADT)
Home, self care
Reason for visit
Fever, cough
Advance directive
On file
Emergency Department Record
Emergency physician 05/25/2026 09:30
History
73-year-old woman with hypertension and type 2 diabetes. Two days of shaking chills, productive cough and right-sided chest
pain. Husband says she is "not herself" but she answers questions correctly.
Examination
T 102.4 F, HR 118, RR 26, BP 118/64 (MAP 82), SpO2 93% on room air. Bronchial breath sounds right base.
Results
WBC 18.7 with 14% bands. Lactate 2.4, repeat 1.3 after fluids. Creatinine 0.9 (baseline 0.8). Bilirubin 0.7. Platelets 188.
Sodium 128. CXR right lower lobe consolidation. ABG not done. GCS 15.
Plan
Sepsis alert called 09:25. Cultures, ceftriaxone and azithromycin at 09:58, lactated Ringer's 30 mL/kg.
History and Physical
Hospitalist 05/25/2026 13:00
Assessment
1. Sepsis due to right lower lobe pneumonia, present on admission: temperature 102.4, pulse 118, respirations 26, white count
18.7 with 14% bands, lactate 2.4. No organ failure at this point.
2. Community-acquired pneumonia.
3. Hyponatremia 128, monitor every 8 hours, fluids then restrict.
4. Type 2 diabetes, hold metformin, sliding scale.
5. Hypertension, hold lisinopril tonight.
Sepsis bundle completed. Telemetry bed.
Progress Note
Hospitalist 05/26/2026 08:50
Sepsis, improving. Tmax 101.3 overnight, pulse 102. White count 16.2. Lactate cleared. Cultures no growth so far. Still needing
IV antibiotics. Sodium 131.
Claim 26152-40015   Acct 0041-90377   73 F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 4

--- page 5 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Progress Note
Hospitalist 05/27/2026 09:05
Sepsis due to pneumonia, responding. Afebrile 12 hours. Pulse 88. White count 12.0. Sodium 134. Continue IV ceftriaxone one
more day.
Laboratory Data
Laboratory 05/25 to 05/29/2026
Test
05/25 09:20
05/25 12:40
05/26
05/27
05/28
05/29
WBC
18.7
-
16.2
12.0
9.8
8.4
Bands %
14
-
9
2
-
-
Lactate
2.4
1.3
-
-
-
-
Creatinine
0.9
-
0.8
0.8
0.8
0.8
Bilirubin
0.7
-
0.6
-
-
-
Platelets
188
-
180
201
224
246
Sodium
128
129
131
134
136
137
Glucose
214
-
188
161
149
142
Vital Signs
Nursing 05/25 to 05/29/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
05/25/2026 10:00
102.1
113
25
112/64
93%
Room air
0
05/25/2026 16:04
101.2
103
23
117/66
93%
Room air
2
05/25/2026 21:55
101.1
104
22
116/67
93%
Room air
0
05/26/2026 03:44
100.6
96
21
124/67
94%
Room air
3
05/26/2026 09:37
100.1
97
20
118/69
94%
Room air
2
05/26/2026 15:31
100.1
94
21
124/72
94%
Room air
0
05/26/2026 21:24
99.9
90
20
126/72
95%
Room air
1
05/27/2026 03:31
99.9
86
19
130/65
95%
Room air
0
05/27/2026 09:40
99.2
88
19
131/67
95%
Room air
2
05/27/2026 15:46
99.4
82
18
124/71
95%
Room air
3
05/27/2026 21:56
98.9
84
18
128/72
96%
Room air
1
05/28/2026 03:44
99.1
81
18
129/67
95%
Room air
3
05/28/2026 09:39
98.7
84
17
125/69
95%
Room air
0
05/28/2026 15:40
98.7
77
17
128/74
96%
Room air
0
05/28/2026 21:30
98.2
75
16
130/72
95%
Room air
0
05/29/2026 03:22
98.2
75
16
137/73
96%
Room air
2
05/29/2026 09:30
98.2
71
17
135/75
96%
Room air
2
Microbiology and Imaging
Laboratory / Radiology Final 05/30/2026
Blood cultures x2 05/25: no growth at 5 days. Sputum: normal respiratory flora. Pneumococcal antigen negative.
Chest film 05/25: right lower lobe consolidation, no effusion.
Claim 26152-40015   Acct 0041-90377   73 F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 5

--- page 6 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Discharge Summary
Hospitalist 05/29/2026 10:30
Final diagnoses
1. Sepsis due to community-acquired pneumonia, organism not identified. 2. Hyponatremia, resolved. 3. Type 2 diabetes. 4.
Hypertension.
Course
Met sepsis criteria on arrival with fever, tachycardia, tachypnea and bandemia with a confirmed source. Treated with fluids and
IV antibiotics, changed to oral amoxicillin-clavulanate on day 4.
Disposition
Home with husband. No services.
Claim 26152-40015   Acct 0041-90377   73 F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 6

--- page 7 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
0041-91560
Plan claim
26163-40127
Member ID
SMA-4471-0926
Coverage
Seaway Mutual Medicare Advantage
Age / sex
81 / F
Encounter type
Inpatient
Arrival
06/05/2026 10:20
Inpatient order
06/05/2026 13:05
Discharge
06/09/2026 11:40
Discharged to (ADT)
Home, self care
Reason for visit
Leg swelling, breathless
Advance directive
On file
History and Physical
Hospitalist 06/05/2026 14:10
Present illness
81-year-old woman, hypertensive heart disease with diastolic failure (EF 60%) and permanent atrial fibrillation on apixaban.
Ten days of rising weight, leg swelling and two-pillow orthopnea.
Examination
BP 162/84, HR 92 irregular, RR 20, SpO2 94% on room air. JVP 12 cm. Crackles at both bases. Pitting edema to the knees.
Results
BNP 1,140. CXR vascular congestion and small effusions. Creatinine 0.9. TSH 2.8. Troponin 18 and 17.
Assessment
Acute on chronic diastolic heart failure in hypertensive heart disease. IV furosemide 40 mg twice daily, daily weights.
Permanent atrial fibrillation, rate controlled on metoprolol. Hypothyroidism, continue levothyroxine.
Progress Note
Hospitalist 06/07/2026 09:00
Net negative 3.1 L. Weight 78.0 to 74.6 kg. Room air 95%. Edema to ankles. Continue IV furosemide today.
Laboratory Data
Laboratory 06/05 to 06/09/2026
Test
06/05
06/06
06/07
06/08
06/09
BNP
1140
-
-
610
-
Creatinine
0.9
0.9
1.0
1.0
1.0
Potassium
4.1
3.8
3.7
3.8
3.9
Sodium
138
138
139
138
138
Hemoglobin
12.2
-
12.4
-
12.3
Weight kg
78.0
76.3
74.6
73.5
73.1
Vital Signs
Nursing 06/05 to 06/09/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
06/05/2026 14:00
98.0
92
20
161/85
93%
Room air
0
06/05/2026 22:03
98.0
86
20
152/84
94%
Room air
3
06/06/2026 05:55
97.9
83
20
148/74
95%
Room air
0
06/06/2026 14:07
98.3
81
19
152/75
95%
Room air
2
06/06/2026 22:17
98.2
82
19
146/81
94%
Room air
1
06/07/2026 06:08
97.8
82
18
145/79
95%
Room air
2
06/07/2026 14:12
98.2
81
18
140/72
94%
Room air
0
06/07/2026 22:08
98.3
81
17
145/79
95%
Room air
2
06/08/2026 05:59
98.1
77
18
139/72
94%
Room air
3
Claim 26163-40127   Acct 0041-91560   81 F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 7

--- page 8 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
06/08/2026 14:02
97.8
80
17
132/71
95%
Room air
0
06/08/2026 21:51
98.1
79
17
137/73
96%
Room air
1
06/09/2026 05:55
97.9
73
16
129/72
96%
Room air
2
Discharge Summary
Hospitalist 06/09/2026 10:55
Final diagnoses
1. Acute on chronic diastolic heart failure, hypertensive heart disease. 2. Permanent atrial fibrillation. 3. Hypothyroidism.
Course
Diuresed 4.9 kg. Changed to oral torsemide 20 mg daily, new prescription sent to pharmacy.
Disposition
Home, lives with sister. Weigh daily. Cardiology in 10 days.
Claim 26163-40127   Acct 0041-91560   81 F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 8

--- page 9 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
0041-93102
Plan claim
26194-40388
Member ID
SMA-2092-7735
Coverage
Seaway Mutual Medicare Advantage
Age / sex
76 / F
Encounter type
Inpatient
Arrival
07/06/2026 06:40
Inpatient order
07/06/2026 09:15
Discharge
07/09/2026 14:20
Discharged to (ADT)
Skilled nursing facility
Reason for visit
Found hard to wake
Advance directive
Not on file
Emergency Department Record
Emergency physician 07/06/2026 06:55
History
76-year-old woman found by her daughter at 05:50 slumped in a chair, hard to wake. Yesterday was the anniversary of her
husband's death and she had not slept for two nights. No fall. No fever. No alcohol.
Examination
T 97.6 F, HR 64, BP 108/60, RR 12, SpO2 91% on room air, 96% on 2 L. Opens eyes to loud voice, mumbles, falls asleep.
Pupils 3 mm, reactive. No focal weakness.
Results
Glucose 104. VBG pH 7.35, pCO2 49. CT head no acute change. Urine drug immunoassay: benzodiazepine positive, opiates
and fentanyl negative. Acetaminophen and salicylate undetectable. Ethanol 0. Ammonia 21. Sodium 139. TSH 3.1. UA clean.
Plan
Supportive care. Flumazenil not given, takes benzodiazepine regularly. Poison center called 07:40, agrees with observation.
Admit.
History and Physical
Hospitalist 07/06/2026 10:10
Present illness
Found unresponsive at home this morning after taking benzodiazepine. Takes lorazepam for long-standing anxiety.
Hypertension, hypothyroidism.
Assessment
1. Acute toxic encephalopathy due to benzodiazepine. Hold lorazepam, neuro checks every 2 hours, aspiration precautions.
2. Acute hypercapnic respiratory failure, mild. Nasal cannula, capnography, repeat gas at noon.
3. Anxiety, chronic. 4. Hypertension. 5. Hypothyroidism.
Nursing Admission Assessment
RN, 2 North 07/06/2026 11:30
Drowsy, rousable to voice, not a reliable historian. Skin intact. Fall precautions. Home medicines brought in by daughter in a
bag, sent to pharmacy for identification. Belongings list completed.
Claim 26194-40388   Acct 0041-93102   76 F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 9

--- page 10 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Pharmacy Medication History
Clinical pharmacist 07/06/2026 15:45
Sources
Daughter by phone, bottles in bag, outpatient pharmacy fill history.
Home medicines
Lorazepam 0.5 mg, one tablet at bedtime, prescribed by primary care, 30 filled 06/18, 13 left, count agrees with use as directed.
Lisinopril 10 mg daily. Levothyroxine 75 mcg daily.
Also in bag
Clonazepam 2 mg tablets, labeled to the patient's late husband, filled March 2025. Daughter reports her mother told her on the
evening of 07/05 that the "little ones weren't touching it" and she had taken "a couple of his" to get some sleep. Label count
short by 3 since the daughter last sorted the cabinet in May. Not prescribed to the patient. Reported to hospitalist 15:50.
Daughter asked to take the bottle to a disposal site.
Progress Note
Hospitalist 07/07/2026 09:20
Awake, oriented to person and place, slow. Says she took her husband's clonazepam because she could not sleep, did not mean
to harm herself. Psychiatry social worker has seen her, no suicidal intent, accidental overuse. Toxic encephalopathy clearing.
CO2 45 on repeat gas. Off oxygen since 22:00.
Laboratory Data
Laboratory 07/06 to 07/09/2026
Test
07/06 07:00
07/06 12:05
07/07
07/08
07/09
VBG pH
7.35
7.37
7.39
-
-
VBG pCO2 mmHg
49
47
45
-
-
Bicarbonate
26
26
26
25
26
Sodium
139
-
140
139
140
Creatinine
0.8
-
0.8
0.7
0.8
WBC
6.8
-
6.4
-
6.6
Vital Signs
Nursing 07/06 to 07/09/2026
Date/Time
Temp F
HR
RR
BP
SpO2
O2 delivery
Pain
07/06/2026 08:00
97.6
61
13
105/55
95%
NC 2 L
1
07/06/2026 14:12
97.6
67
13
119/66
95%
NC 2 L
0
07/06/2026 20:20
98.0
70
13
116/65
96%
NC 2 L
1
07/07/2026 02:10
98.1
67
14
117/62
95%
Room air
2
07/07/2026 08:07
97.7
68
15
120/69
95%
Room air
2
07/07/2026 14:14
97.8
70
14
121/70
95%
Room air
2
07/07/2026 20:22
98.2
71
15
128/64
96%
Room air
0
07/08/2026 02:23
98.2
72
15
122/68
96%
Room air
3
07/08/2026 08:28
97.9
70
16
131/67
96%
Room air
0
07/08/2026 14:19
97.9
70
15
123/71
96%
Room air
1
07/08/2026 20:30
98.1
71
15
128/67
96%
Room air
2
07/09/2026 02:39
98.2
72
15
131/67
96%
Room air
0
07/09/2026 08:37
98.1
73
16
131/74
97%
Room air
2
Claim 26194-40388   Acct 0041-93102   76 F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 10

--- page 11 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Physical Therapy
PT 07/08/2026 10:40
Unsteady, needs contact guard for 80 feet with walker. Lives alone with stairs. Recommend short stay in skilled nursing.
Discharge Summary
Hospitalist 07/09/2026 12:50
Final diagnoses
1. Toxic encephalopathy due to benzodiazepine, resolved. 2. Acute hypercapnic respiratory failure, resolved. 3. Anxiety. 4.
Hypertension. 5. Hypothyroidism.
Course
Somnolent on arrival after benzodiazepine use at home. Cleared with time over 36 hours. Lorazepam tapered off. Sertraline
started.
Disposition
Skilled nursing facility, short stay.
Claim 26194-40388   Acct 0041-93102   76 F
Released to Seaway Mutual Health Plan for payment review. Patient and clinician names masked.
Page 11

--- page 12 of 15 ---
St. Brendan's Hospital
Health Records Department, 214 Franklin Landing, Ogdensburg, NY 13669
Registration and encounter summary
Patient Access / ADT Printed 07/28/2026
Field
Value
Field
Value
Account
0041-93655
Plan claim
26201-40446
Member ID
SMA-9930-2571
Coverage
Seaway Mutual Medicare Advantage
Age / sex
66 / M
Encounter type
Inpatient
Arrival
07/13/2026 15:10
Inpatient order
07/13/2026 17:30
Discharge
07/16/2026 12:05
Discharged to (ADT)
Home, self care
Reason for visit
Swelling, short of breath
Advance directive
Not on file
Emergency Department Record

… (the rest is in the original file)
```

## Worklist\_DV-2026-33.xlsx

[Open the file](inputs/Worklist_DV-2026-33.xlsx) · Excel workbook, 15 KB

**Sheet: Claims**

| DRG validation worklist, batch DV-2026-33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Medicare Advantage inpatient claims, post-payment. Extracted 08/10/2026 from ClaimCore. Grouper check: billed codes regrouped in MS-DRG V43.1, return code 00, billed DRG confirmed on every line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Plan claim no. | Hospital | Member ID | Age | Sex | Admit date | Discharge date | LOS days | Discharge status | Principal dx billed | DRG billed | DRG title | Contract weight | Total charges | DRG payment made |
| W-01 | 26146-70533 | Oswego Harbor Medical Center | SMA-5518-2207 | 68 | F | 2026-05-19 | 2026-05-27 | 8 | 03 | J44.1 | 208 | Respiratory system diagnosis with ventilator support &lt;=96 hours | 2.531 | 148921 | 23044.8 |
| W-02 | 26181-11894 | Black River Regional Medical Center | SMA-3306-4410 | 72 | M | 2026-06-22 | 2026-06-25 | 3 | 01 | I21.4 | 322 | Percutaneous cardiovascular procedures with intraluminal device without MCC | 1.924 | 96411.2 | 18120.2 |
| W-03 | 26163-40127 | St. Brendan's Hospital | SMA-4471-0926 | 81 | F | 2026-06-05 | 2026-06-09 | 4 | 01 | I11.0 | 292 | Heart failure and shock with CC | 0.869 | 21877.4 | 7614.18 |
| W-04 | 26194-40388 | St. Brendan's Hospital | SMA-2092-7735 | 76 | F | 2026-07-06 | 2026-07-09 | 3 | 03 | G92.8 | 091 | Other disorders of nervous system with MCC | 1.716 | 27340.2 | 14668.9 |
| W-05 | 26147-11702 | Black River Regional Medical Center | SMA-6120-3381 | 69 | M | 2026-05-14 | 2026-05-22 | 8 | 06 | A41.51 | 853 | Infectious and parasitic diseases with O.R. procedures with MCC | 4.896 | 171205 | 43228.6 |
| W-06 | 26121-39844 | St. Brendan's Hospital | SMA-1187-5092 | 84 | M | 2026-04-22 | 2026-04-28 | 6 | 20 | K57.31 | 377 | GI hemorrhage with MCC | 1.821 | 44015.9 | 15955.6 |
| W-07 | 26152-40015 | St. Brendan's Hospital | SMA-7204-1168 | 73 | F | 2026-05-25 | 2026-05-29 | 4 | 01 | A41.9 | 871 | Septicemia or severe sepsis without MV &gt;96 hours with MCC | 1.956 | 31602.8 | 17138.5 |
| W-08 | 26155-11760 | Black River Regional Medical Center | SMA-5093-6624 | 70 | M | 2026-05-30 | 2026-06-01 | 2 | 06 | I63.512 | 063 | Ischemic stroke, precerebral occlusion or cerebral infarction with thrombolytic agent without CC/MCC | 1.648 | 52788.3 | 15520.9 |
| W-09 | 26173-70698 | Oswego Harbor Medical Center | SMA-8841-0359 | 77 | M | 2026-06-16 | 2026-06-18 | 2 | 06 | L03.115 | 571 | Skin debridement with CC | 1.624 | 24190.7 | 7648.2 |
| W-10 | 26132-11655 | Black River Regional Medical Center | SMA-2765-9043 | 83 | F | 2026-04-27 | 2026-05-08 | 11 | 62 | J18.9 | 981 | Extensive O.R. procedures unrelated to principal diagnosis with MCC | 4.521 | 118755 | 42578.8 |
| W-11 | 26201-40446 | St. Brendan's Hospital | SMA-9930-2571 | 66 | M | 2026-07-13 | 2026-07-16 | 3 | 01 | I11.0 | 291 | Heart failure and shock with MCC | 1.268 | 19466.1 | 11110.2 |
| W-12 | 26173-11841 | Black River Regional Medical Center | SMA-3852-7716 | 71 | F | 2026-06-13 | 2026-06-17 | 4 | 62 | S72.322A | 481 | Hip and femur procedures except major joint with CC | 2.137 | 88932.4 | 20126.3 |
| W-13 | 26170-40192 | St. Brendan's Hospital | SMA-4471-0926 | 81 | F | 2026-06-09 | 2026-06-15 | 6 | 03 | J96.01 | 189 | Pulmonary edema and respiratory failure | 1.198 | 38250.9 | 10496.9 |
| W-14 | 26193-70811 | Oswego Harbor Medical Center | SMA-1476-8802 | 85 | M | 2026-07-01 | 2026-07-08 | 7 | 03 | J69.0 | 177 | Respiratory infections and inflammations with MCC | 1.562 | 45870.2 | 14222 |
| W-15 | 26136-11671 | Black River Regional Medical Center | SMA-6647-1930 | 67 | M | 2026-05-02 | 2026-05-11 | 9 | 03 | A41.9 | 870 | Septicemia or severe sepsis with MV &gt;96 hours | 6.415 | 203118 | 49521.7 |
| W-16 | 26187-70772 | Oswego Harbor Medical Center | SMA-7719-4063 | 78 | F | 2026-06-29 | 2026-07-02 | 3 | 01 | J18.9 | 193 | Simple pneumonia and pleurisy with MCC | 1.316 | 26733.8 | 11982.2 |

… (more columns in the original file)

**Sheet: Diagnoses billed**

| Line | Plan claim no. | Seq | ICD-10-CM | Description | POA |
|---|---|---|---|---|---|
| W-01 | 26146-70533 | 1 | J44.1 | Chronic obstructive pulmonary disease with (acute) exacerbation | Y |
| W-01 | 26146-70533 | 2 | J96.22 | Acute and chronic respiratory failure with hypercapnia | Y |
| W-01 | 26146-70533 | 3 | E11.65 | Type 2 diabetes mellitus with hyperglycemia | Y |
| W-01 | 26146-70533 | 4 | E87.6 | Hypokalemia | N |
| W-01 | 26146-70533 | 5 | F17.210 | Nicotine dependence, cigarettes, uncomplicated | Y |
| W-01 | 26146-70533 | 6 | Z79.4 | Long term (current) use of insulin | exempt |
| W-01 | 26146-70533 | 7 | Z99.81 | Dependence on supplemental oxygen | exempt |
| W-02 | 26181-11894 | 1 | I21.4 | Non-ST elevation (NSTEMI) myocardial infarction | Y |
| W-02 | 26181-11894 | 2 | I25.10 | Atherosclerotic heart disease of native coronary artery without angina pectoris | Y |
| W-02 | 26181-11894 | 3 | I10 | Essential (primary) hypertension | Y |
| W-02 | 26181-11894 | 4 | E78.5 | Hyperlipidemia, unspecified | Y |
| W-02 | 26181-11894 | 5 | Z87.891 | Personal history of nicotine dependence | exempt |
| W-02 | 26181-11894 | 6 | Z79.82 | Long term (current) use of aspirin | exempt |
| W-03 | 26163-40127 | 1 | I11.0 | Hypertensive heart disease with heart failure | Y |
| W-03 | 26163-40127 | 2 | I50.33 | Acute on chronic diastolic (congestive) heart failure | Y |
| W-03 | 26163-40127 | 3 | I48.21 | Permanent atrial fibrillation | Y |
| W-03 | 26163-40127 | 4 | E03.9 | Hypothyroidism, unspecified | Y |
| W-03 | 26163-40127 | 5 | Z79.01 | Long term (current) use of anticoagulants | exempt |
| W-04 | 26194-40388 | 1 | G92.8 | Other toxic encephalopathy | Y |
| W-04 | 26194-40388 | 2 | J96.02 | Acute respiratory failure with hypercapnia | Y |
| W-04 | 26194-40388 | 3 | T42.4X5A | Adverse effect of benzodiazepines, initial encounter | Y |
| W-04 | 26194-40388 | 4 | F41.9 | Anxiety disorder, unspecified | Y |
| W-04 | 26194-40388 | 5 | I10 | Essential (primary) hypertension | Y |
| W-04 | 26194-40388 | 6 | E03.9 | Hypothyroidism, unspecified | Y |
| W-05 | 26147-11702 | 1 | A41.51 | Sepsis due to Escherichia coli \[E. coli\] | Y |
| W-05 | 26147-11702 | 2 | T81.44XA | Sepsis following a procedure, initial encounter | Y |
| W-05 | 26147-11702 | 3 | T81.43XA | Infection following a procedure, organ and space surgical site, initial encounter | Y |
| W-05 | 26147-11702 | 4 | K65.1 | Peritoneal abscess | Y |
| W-05 | 26147-11702 | 5 | R65.20 | Severe sepsis without septic shock | Y |
| W-05 | 26147-11702 | 6 | J96.01 | Acute respiratory failure with hypoxia | Y |
| W-05 | 26147-11702 | 7 | N17.9 | Acute kidney failure, unspecified | Y |
| W-05 | 26147-11702 | 8 | I10 | Essential (primary) hypertension | Y |
| W-05 | 26147-11702 | 9 | Z90.49 | Acquired absence of other specified parts of digestive tract | exempt |
| W-06 | 26121-39844 | 1 | K57.31 | Diverticulosis of large intestine without perforation or abscess with bleeding | Y |
| W-06 | 26121-39844 | 2 | E43 | Unspecified severe protein-calorie malnutrition | Y |
| W-06 | 26121-39844 | 3 | D62 | Acute posthemorrhagic anemia | Y |
| W-06 | 26121-39844 | 4 | I46.9 | Cardiac arrest, cause unspecified | N |
| W-06 | 26121-39844 | 5 | I12.9 | Hypertensive chronic kidney disease with stage 1 through stage 4 chronic kidney disease, or unspecified chronic kidney disease | Y |
| W-06 | 26121-39844 | 6 | N18.31 | Chronic kidney disease, stage 3a | Y |
| W-07 | 26152-40015 | 1 | A41.9 | Sepsis, unspecified organism | Y |
| W-07 | 26152-40015 | 2 | J18.9 | Pneumonia, unspecified organism | Y |
| W-07 | 26152-40015 | 3 | E87.1 | Hypo-osmolality and hyponatremia | Y |
| W-07 | 26152-40015 | 4 | I10 | Essential (primary) hypertension | Y |
| W-07 | 26152-40015 | 5 | E11.9 | Type 2 diabetes mellitus without complications | Y |
| W-08 | 26155-11760 | 1 | I63.512 | Cerebral infarction due to unspecified occlusion or stenosis of left middle cerebral artery | Y |
| W-08 | 26155-11760 | 2 | R47.1 | Dysarthria and anarthria | Y |
| W-08 | 26155-11760 | 3 | R29.704 | NIHSS score 4 | Y |
| W-08 | 26155-11760 | 4 | I10 | Essential (primary) hypertension | Y |
| W-08 | 26155-11760 | 5 | E78.5 | Hyperlipidemia, unspecified | Y |
| W-08 | 26155-11760 | 6 | Z79.82 | Long term (current) use of aspirin | exempt |
| W-09 | 26173-70698 | 1 | L03.115 | Cellulitis of right lower limb | Y |
| W-09 | 26173-70698 | 2 | I50.22 | Chronic systolic (congestive) heart failure | Y |
| W-09 | 26173-70698 | 3 | I25.10 | Atherosclerotic heart disease of native coronary artery without angina pectoris | Y |
| W-09 | 26173-70698 | 4 | N40.0 | Benign prostatic hyperplasia without lower urinary tract symptoms | Y |
| W-10 | 26132-11655 | 1 | J18.9 | Pneumonia, unspecified organism | Y |
| W-10 | 26132-11655 | 2 | S72.011A | Unspecified intracapsular fracture of right femur, initial encounter for closed fracture | Y |
| W-10 | 26132-11655 | 3 | E87.1 | Hypo-osmolality and hyponatremia | Y |
| W-10 | 26132-11655 | 4 | D62 | Acute posthemorrhagic anemia | N |
| W-10 | 26132-11655 | 5 | I10 | Essential (primary) hypertension | Y |

… (38 more rows in the original file)

**Sheet: Procedures billed**

| Line | Plan claim no. | Seq | ICD-10-PCS | Description | Date |
|---|---|---|---|---|---|
| W-01 | 26146-70533 | 1 | 5A1945Z | Respiratory ventilation, 24-96 consecutive hours | 2026-05-19 |
| W-01 | 26146-70533 | 2 | 0BH17EZ | Insertion of endotracheal airway into trachea, via natural or artificial opening | 2026-05-18 |
| W-02 | 26181-11894 | 1 | 027134Z | Dilation of coronary artery, two arteries with drug-eluting intraluminal device, percutaneous approach | 2026-06-23 |
| W-02 | 26181-11894 | 2 | 4A023N7 | Measurement of cardiac sampling and pressure, left heart, percutaneous approach | 2026-06-23 |
| W-02 | 26181-11894 | 3 | B2111ZZ | Fluoroscopy of multiple coronary arteries using low osmolar contrast | 2026-06-23 |
| W-05 | 26147-11702 | 1 | 0W9G00Z | Drainage of peritoneal cavity with drainage device, open approach | 2026-05-15 |
| W-06 | 26121-39844 | 1 | 0DJD8ZZ | Inspection of lower intestinal tract, via natural or artificial opening endoscopic | 2026-04-23 |
| W-06 | 26121-39844 | 2 | 30233N1 | Transfusion of nonautologous red blood cells into peripheral vein, percutaneous approach | 2026-04-22 |
| W-06 | 26121-39844 | 3 | 5A12012 | Performance of cardiac output, single, manual | 2026-04-28 |
| W-08 | 26155-11760 | 1 | 3E03317 | Introduction of other thrombolytic into peripheral vein, percutaneous approach | 2026-05-30 |
| W-09 | 26173-70698 | 1 | 0JBN0ZZ | Excision of right lower leg subcutaneous tissue and fascia, open approach | 2026-06-17 |
| W-10 | 26132-11655 | 1 | 0SRR01A | Replacement of right hip joint, femoral surface with metal synthetic substitute, uncemented, open approach | 2026-05-01 |
| W-12 | 26173-11841 | 1 | 0QS936Z | Reposition left femoral shaft with intramedullary internal fixation device, percutaneous approach | 2026-06-13 |
| W-13 | 26170-40192 | 1 | 5A09357 | Assistance with respiratory ventilation, &lt;24 consecutive hours, continuous positive airway pressure | 2026-06-09 |
| W-15 | 26136-11671 | 1 | 5A1955Z | Respiratory ventilation, greater than 96 consecutive hours | 2026-05-02 |
| W-15 | 26136-11671 | 2 | 0BH17EZ | Insertion of endotracheal airway into trachea, via natural or artificial opening | 2026-05-06 |
