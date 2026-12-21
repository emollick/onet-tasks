# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DRG\_tables\_v43\_BRM.xlsx

[Open the file](inputs/DRG_tables_v43_BRM.xlsx) · Excel workbook, 22 KB

**Sheet: Read\_me**

- MS-DRG v43 extract, pulled by hand for WRMC batch 2026-Q1-07 (all discharges 10/01/2025 to 01/31/2026)
- Pulled 04/13/2026. L. Grant
- DRG\_weights: Plan weights, GMLOS and transfer flag from Schedule C-1. These are ours, not CMS Table 5.
- CC\_MCC: designation for codes that were on a claim or in a Ridgeline proposal, plus a few neighbors.
- PDX\_routing: where a principal diagnosis lands. "F/M/N" = on the face, mouth and neck list used by the Pre-MDC tracheostomy DRGs.
- Px\_routing: procedures in this batch and neighbors, and the DRGs they can drive.
- CC\_exclusions: Appendix C condensed to code families. The collection is longer than this, I only keyed what could come up here.
- A code that is missing from a tab was not pulled. Missing does not mean non-CC or non-O.R.
- Grouper option set for WRMC: v43, HAC logic ON, hospital not HAC-exempt.

**Sheet: DRG\_weights**

| MS-DRG | MDC | Type | Title | Plan weight | Plan GMLOS | Transfer DRG |
|---|---|---|---|---|---|---|
| 003 | PRE | SURG | ECMO or Tracheostomy with MV &gt;96 Hours or Principal Diagnosis Except Face, Mouth and Neck with Major O.R. Procedures | 19.412 | 23.6 | Y |
| 004 | PRE | SURG | Tracheostomy with MV &gt;96 Hours or Principal Diagnosis Except Face, Mouth and Neck without Major O.R. Procedures | 12.35 | 19.8 | Y |
| 011 | PRE | SURG | Tracheostomy for Face, Mouth and Neck Diagnoses or Laryngectomy with MCC | 5.02 | 9.7 | N |
| 012 | PRE | SURG | Tracheostomy for Face, Mouth and Neck Diagnoses or Laryngectomy with CC | 3.746 | 7.4 | N |
| 013 | PRE | SURG | Tracheostomy for Face, Mouth and Neck Diagnoses or Laryngectomy without CC/MCC | 2.611 | 5.3 | N |
| 054 | 01 | MED | Nervous System Neoplasms with MCC | 1.357 | 3.8 | Y |
| 055 | 01 | MED | Nervous System Neoplasms without MCC | 1.018 | 3 | Y |
| 061 | 01 | MED | Ischemic Stroke, Precerebral Occlusion or Cerebral Infarction with Thrombolytic Agent with MCC | 2.884 | 5 | N |
| 062 | 01 | MED | Ischemic Stroke, Precerebral Occlusion or Cerebral Infarction with Thrombolytic Agent with CC | 1.997 | 3.2 | N |
| 063 | 01 | MED | Ischemic Stroke, Precerebral Occlusion or Cerebral Infarction with Thrombolytic Agent without CC/MCC | 1.618 | 2.3 | N |
| 064 | 01 | MED | Intracranial Hemorrhage or Cerebral Infarction with MCC | 2.004 | 4.6 | Y |
| 065 | 01 | MED | Intracranial Hemorrhage or Cerebral Infarction with CC or tPA in 24 Hours | 1.006 | 2.9 | Y |
| 066 | 01 | MED | Intracranial Hemorrhage or Cerebral Infarction without CC/MCC | 0.712 | 1.9 | Y |
| 067 | 01 | MED | Nonspecific CVA and Precerebral Occlusion without Infarction with MCC | 1.489 | 3.5 | N |
| 068 | 01 | MED | Nonspecific CVA and Precerebral Occlusion without Infarction without MCC | 0.889 | 2.1 | N |
| 069 | 01 | MED | Transient Ischemia without Thrombolytic | 0.813 | 2 | N |
| 070 | 01 | MED | Nonspecific Cerebrovascular Disorders with MCC | 1.673 | 4.7 | Y |
| 071 | 01 | MED | Nonspecific Cerebrovascular Disorders with CC | 0.998 | 3.4 | Y |
| 072 | 01 | MED | Nonspecific Cerebrovascular Disorders without CC/MCC | 0.782 | 2.2 | Y |
| 091 | 01 | MED | Other Disorders of Nervous System with MCC | 1.671 | 4.2 | Y |
| 092 | 01 | MED | Other Disorders of Nervous System with CC | 0.973 | 3.1 | Y |
| 093 | 01 | MED | Other Disorders of Nervous System without CC/MCC | 0.756 | 2.2 | Y |
| 100 | 01 | MED | Seizures with MCC | 1.897 | 4.2 | Y |
| 101 | 01 | MED | Seizures without MCC | 0.886 | 2.6 | Y |
| 152 | 03 | MED | Otitis Media and URI with MCC | 1.096 | 3.1 | N |
| 153 | 03 | MED | Otitis Media and URI without MCC | 0.733 | 2.2 | N |
| 154 | 03 | MED | Other Ear, Nose, Mouth and Throat Diagnoses with MCC | 1.535 | 3.9 | N |
| 155 | 03 | MED | Other Ear, Nose, Mouth and Throat Diagnoses with CC | 0.899 | 2.9 | N |
| 156 | 03 | MED | Other Ear, Nose, Mouth and Throat Diagnoses without CC/MCC | 0.672 | 2 | N |
| 157 | 03 | MED | Dental and Oral Diseases with MCC | 1.618 | 4.4 | N |
| 158 | 03 | MED | Dental and Oral Diseases with CC | 0.911 | 2.8 | N |
| 159 | 03 | MED | Dental and Oral Diseases without CC/MCC | 0.689 | 2 | N |
| 175 | 04 | MED | Pulmonary Embolism with MCC or Acute Cor Pulmonale | 1.471 | 3.7 | Y |
| 176 | 04 | MED | Pulmonary Embolism without MCC | 0.852 | 2.5 | Y |
| 177 | 04 | MED | Respiratory Infections and Inflammations with MCC | 1.724 | 5.1 | Y |
| 178 | 04 | MED | Respiratory Infections and Inflammations with CC | 1.106 | 3.9 | Y |
| 179 | 04 | MED | Respiratory Infections and Inflammations without CC/MCC | 0.815 | 2.9 | Y |
| 180 | 04 | MED | Respiratory Neoplasms with MCC | 1.661 | 4.6 | Y |
| 181 | 04 | MED | Respiratory Neoplasms with CC | 1.132 | 3.2 | Y |
| 182 | 04 | MED | Respiratory Neoplasms without CC/MCC | 0.804 | 2.1 | Y |
| 189 | 04 | MED | Pulmonary Edema and Respiratory Failure | 1.193 | 3.6 | Y |
| 190 | 04 | MED | Chronic Obstructive Pulmonary Disease with MCC | 1.098 | 3.5 | Y |
| 191 | 04 | MED | Chronic Obstructive Pulmonary Disease with CC | 0.847 | 2.9 | Y |
| 192 | 04 | MED | Chronic Obstructive Pulmonary Disease without CC/MCC | 0.674 | 2.3 | Y |
| 193 | 04 | MED | Simple Pneumonia and Pleurisy with MCC | 1.308 | 4.1 | Y |
| 194 | 04 | MED | Simple Pneumonia and Pleurisy with CC | 0.846 | 3.1 | Y |
| 195 | 04 | MED | Simple Pneumonia and Pleurisy without CC/MCC | 0.662 | 2.4 | Y |
| 204 | 04 | MED | Respiratory Signs and Symptoms | 0.789 | 2 | N |
| 205 | 04 | MED | Other Respiratory System Diagnoses with MCC | 1.618 | 3.9 | Y |
| 206 | 04 | MED | Other Respiratory System Diagnoses without MCC | 0.875 | 2.3 | Y |
| 207 | 04 | MED | Respiratory System Diagnosis with Ventilator Support &gt;96 Hours | 5.843 | 12 | Y |
| 208 | 04 | MED | Respiratory System Diagnosis with Ventilator Support &lt;=96 Hours | 2.482 | 4.9 | N |
| 280 | 05 | MED | Acute Myocardial Infarction, Discharged Alive with MCC | 1.599 | 4 | Y |
| 281 | 05 | MED | Acute Myocardial Infarction, Discharged Alive with CC | 0.921 | 2.3 | Y |
| 282 | 05 | MED | Acute Myocardial Infarction, Discharged Alive without CC/MCC | 0.743 | 1.7 | Y |
| 291 | 05 | MED | Heart Failure and Shock with MCC | 1.312 | 4.3 | Y |
| 292 | 05 | MED | Heart Failure and Shock with CC | 0.931 | 3.3 | Y |
| 293 | 05 | MED | Heart Failure and Shock without CC/MCC | 0.644 | 2.3 | Y |
| 299 | 05 | MED | Peripheral Vascular Disorders with MCC | 1.522 | 4.1 | Y |

… (96 more rows in the original file)

**Sheet: CC\_MCC**

| ICD-10-CM | Description | Designation |
|---|---|---|
| A40.0 | Sepsis due to streptococcus, group A | MCC |
| A40.3 | Sepsis due to Streptococcus pneumoniae | MCC |
| A41.01 | Sepsis due to Methicillin susceptible Staphylococcus aureus | MCC |
| A41.51 | Sepsis due to Escherichia coli \[E. coli\] | MCC |
| A41.9 | Sepsis, unspecified organism | MCC |
| C34.11 | Malignant neoplasm of upper lobe, right bronchus or lung | CC |
| C79.31 | Secondary malignant neoplasm of brain | CC |
| D62 | Acute posthemorrhagic anemia | CC |
| D72.829 | Elevated white blood cell count, unspecified | non-CC |
| E11.65 | Type 2 diabetes mellitus with hyperglycemia | non-CC |
| E11.9 | Type 2 diabetes mellitus without complications | non-CC |
| E43 | Unspecified severe protein-calorie malnutrition | MCC |
| E44.0 | Moderate protein-calorie malnutrition | CC |
| E46 | Unspecified protein-calorie malnutrition | CC |
| E66.9 | Obesity, unspecified | non-CC |
| E78.5 | Hyperlipidemia, unspecified | non-CC |
| E86.0 | Dehydration | non-CC |
| E87.1 | Hypo-osmolality and hyponatremia | CC |
| E87.6 | Hypokalemia | non-CC |
| F10.20 | Alcohol dependence, uncomplicated | non-CC |
| F17.210 | Nicotine dependence, cigarettes, uncomplicated | non-CC |
| F32.A | Depression, unspecified | non-CC |
| G47.33 | Obstructive sleep apnea (adult) (pediatric) | non-CC |
| G89.4 | Chronic pain syndrome | non-CC |
| G92.8 | Other toxic encephalopathy | MCC |
| G93.41 | Metabolic encephalopathy | MCC |
| G93.5 | Compression of brain | MCC |
| G93.6 | Cerebral edema | MCC |
| I10 | Essential (primary) hypertension | non-CC |
| I21.4 | Non-ST elevation (NSTEMI) myocardial infarction | MCC |
| I21.A1 | Myocardial infarction type 2 | MCC |
| I25.10 | Atherosclerotic heart disease of native coronary artery without angina pectoris | non-CC |
| I26.99 | Other pulmonary embolism without acute cor pulmonale | MCC |
| I48.0 | Paroxysmal atrial fibrillation | non-CC |
| I50.21 | Acute systolic (congestive) heart failure | MCC |
| I50.22 | Chronic systolic (congestive) heart failure | CC |
| I50.23 | Acute on chronic systolic (congestive) heart failure | MCC |
| I50.33 | Acute on chronic diastolic (congestive) heart failure | MCC |
| I5A | Non-ischemic myocardial injury (non-traumatic) | CC |
| J13 | Pneumonia due to Streptococcus pneumoniae | MCC |
| J15.69 | Pneumonia due to other Gram-negative bacteria | MCC |
| J18.9 | Pneumonia, unspecified organism | MCC |
| J43.9 | Emphysema, unspecified | non-CC |
| J44.1 | Chronic obstructive pulmonary disease with (acute) exacerbation | CC |
| J69.0 | Pneumonitis due to inhalation of food and vomit | MCC |
| J95.821 | Acute postprocedural respiratory failure | MCC |
| J96.01 | Acute respiratory failure with hypoxia | MCC |
| J96.02 | Acute respiratory failure with hypercapnia | MCC |
| J96.21 | Acute and chronic respiratory failure with hypoxia | MCC |
| J98.11 | Atelectasis | CC |
| K02.9 | Dental caries, unspecified | non-CC |
| K56.7 | Ileus, unspecified | CC |
| K91.89 | Other postprocedural complications and disorders of digestive system | non-CC |
| L03.116 | Cellulitis of left lower limb | CC |
| L89.152 | Pressure ulcer of sacral region, stage 2 | non-CC |
| L89.153 | Pressure ulcer of sacral region, stage 3 | MCC |
| L89.154 | Pressure ulcer of sacral region, stage 4 | MCC |
| M62.82 | Rhabdomyolysis | CC |
| N17.0 | Acute kidney failure with tubular necrosis | MCC |

… (10 more rows in the original file)

**Sheet: PDX\_routing**

| PDX | Description | MDC | MS-DRGs (before any O.R. procedure) | F/M/N |
|---|---|---|---|---|
| A40.0 – A41.9 | Septicemia codes | 18 | 870–872 | N |
| C18.0 – C18.9 | Malignant neoplasm of colon | 06 | 374–376 | N |
| C34.00 – C34.92 | Malignant neoplasm of bronchus and lung | 04 | 180–182 | N |
| C71.0 – C71.9 | Malignant neoplasm of brain | 01 | 054–055 | N |
| C79.31 | Secondary malignant neoplasm of brain | 01 | 054–055 | N |
| E11.65, E11.9 | Type 2 diabetes with hyperglycemia / without complications | 10 | 637–639 | N |
| G40.-, R56.9 | Epilepsy, unspecified convulsions | 01 | 100–101 | N |
| G45.9 | Transient cerebral ischemic attack | 01 | 069 | N |
| G93.41 | Metabolic encephalopathy | 01 | 070–072 | N |
| I11.0, I13.0 | Hypertensive heart (and CKD) disease with heart failure | 05 | 291–293 | N |
| I20.0, I20.9 | Unstable angina, angina unspecified | 05 | 311 | N |
| I21.4, I21.A1 | NSTEMI, type 2 MI | 05 | 280–282 (alive) | N |
| I26.99 | Other pulmonary embolism | 04 | 175–176 | N |
| I48.0 – I48.92 | Atrial fibrillation and flutter | 05 | 308–310 | N |
| I50.- | Heart failure | 05 | 291–293 | N |
| I63.- | Cerebral infarction | 01 | 061–066 | N |
| J13 | Pneumonia due to S. pneumoniae | 04 | 193–195 | N |
| J15.0, J15.1, J15.2-, J15.69 | Klebsiella, Pseudomonas, staph, other gram-negative pneumonia | 04 | 177–179 | N |
| J18.9 | Pneumonia, unspecified organism | 04 | 193–195 | N |
| J39.0 | Retropharyngeal and parapharyngeal abscess | 03 | 154–156 | Y |
| J44.0, J44.1 | COPD with lower respiratory infection / exacerbation | 04 | 190–192 | N |
| J69.0 | Aspiration pneumonitis | 04 | 177–179 | N |
| J96.0-, J96.2- | Acute respiratory failure | 04 | 189, 207–208 | N |
| K04.7 | Periapical abscess without sinus | 03 | 157–159 | Y |
| K12.2 | Cellulitis and abscess of mouth | 03 | 157–159 | Y |
| K56.50 – K56.52 | Intestinal adhesions with obstruction | 06 | 388–390 | N |
| K56.60-, K56.69-, K56.7 | Other obstruction, ileus | 06 | 388–390 | N |
| K57.32 | Diverticulitis of large intestine without perforation | 06 | 391–392 | N |
| K80.00 | Calculus of gallbladder with acute cholecystitis | 07 | 444–446 | N |
| K81.0 | Acute cholecystitis | 07 | 444–446 | N |
| K85.- | Acute pancreatitis | 07 | 438–440 | N |
| L02.11, L03.221 | Abscess / cellulitis of neck | 09 | 602–603 | Y |
| L03.11- | Cellulitis of limb | 09 | 602–603 | N |
| L89.15- | Pressure ulcer of sacral region | 09 | 592–594 | N |
| M17.11 | Primary osteoarthritis, right knee | 08 | surgical only pulled | N |
| N10, N39.0 | Pyelonephritis, UTI | 11 | 689–690 | N |
| N17.0, N17.9 | Acute kidney failure | 11 | 682–684 | N |
| O34.211 | Maternal care for low transverse scar | 14 | by delivery type | N |
| S72.1- | Pertrochanteric fracture | 08 | 535–536 | N |
| T40.2X1A, T40.2X2A | Poisoning by other opioids | 21 | 917–918 | N |
| T42.4X1A, T42.4X2A | Poisoning by benzodiazepines | 21 | 917–918 | N |
| T50.901A | Poisoning by unspecified drugs | 21 | 917–918 | N |
| T80.211A | Bloodstream infection due to central venous catheter | 05 | 314–316 | N |
| T81.41XA – T81.49XA | Infection following a procedure | 18 | 862–863 | N |
| T83.510A – T83.518A | Infection due to cystostomy, urethral, nephrostomy, other urinary catheter | 11 | 698–700 | N |

**Sheet: Px\_routing**

| ICD-10-PCS | Description | Status | MS-DRGs it can drive |
|---|---|---|---|
| 0B110F4, 0B113F4 | Tracheostomy, open / percutaneous | O.R. | 003–004, 011–013 |
| 0W9600Z | Drainage of neck, open | not pulled | not pulled |
| 5A1935Z | Ventilation &lt;24 consecutive hours | Non-O.R., affects DRG | 208 |
| 5A1945Z | Ventilation 24–96 consecutive hours | Non-O.R., affects DRG | 208 |
| 5A1955Z | Ventilation &gt;96 consecutive hours | Non-O.R., affects DRG | 003–004, 207, 870 |
| 3E03317 | Other thrombolytic, peripheral vein | Non-O.R., affects DRG | 061–063 |
| 0DTN0ZZ, 0DTN4ZZ | Resection of sigmoid colon | O.R. | 329–331 |
| 0FT40ZZ | Resection of gallbladder, open | O.R. | 411–416 |
| 0FT44ZZ | Resection of gallbladder, percutaneous endoscopic | O.R. | 411–413, 417–419 |
| 0SRC0J9, 0SRD0J9 | Replacement of knee joint, cemented | O.R. | 469–470 |
| 0SR9-, 0SRB- | Replacement of hip joint | O.R. | 469–470, 521–522 |
| 0QS636Z, 0QS606Z | Reposition right upper femur with intramedullary device | O.R. | 480–482 |
| 10D00Z0, 10D00Z1, 10D00Z2 | Cesarean delivery | O.R. | 783–788 |
| 0U570ZZ, 0UL70CZ, 0UL70ZZ, 0UL74CZ, 0UL74ZZ | Destruction / occlusion of bilateral fallopian tubes | O.R. | 783–785, 796–798 |
| 10E0XZZ | Vaginal delivery | Non-O.R. | 768, 796–798, 805–807 |
| 0BH17EZ | Insertion of endotracheal airway | Non-O.R. | none |
| 02HV33Z | Central line, SVC | Non-O.R. | none |
| 0D9670Z | Nasogastric decompression | Non-O.R. | none |
| D0001ZZ | Beam radiation of brain | Non-O.R. | none in MDC 01 or 04 |

**Sheet: CC\_exclusions**

| Secondary code | Does not count as CC/MCC when PDX is |
|---|---|
| A40.-, A41.- | A40.-, A41.- |
| D62 | D62 |
| E43, E44.0, E46 | E40 – E46, E64.0 |
| G93.5, G93.6 | G93.5, G93.6 |
| I21.4, I21.A1 | I21.-, I22.- |
| I26.- | I26.- |
| I50.2-, I50.3-, I50.4- | I11.0, I13.0, I13.2, I50.- |
| J13, J15.-, J18.9 | J12.- – J18.- |
| J95.821, J96.0-, J96.2- | J95.82-, J96.- |
| K56.7 | K56.- |
| L03.11- | L03.- |
| L89.- | L89.- |
| N17.- | N17.-, N19 |
| N39.0 | N10, N30.-, N39.0 |
| R65.2- | R65.2- |

## Exhibit\_C\_DRG\_payment\_and\_validation.docx

[Open the file](inputs/Exhibit_C_DRG_payment_and_validation.docx) · Word document, 38 KB

**HOSPITAL PARTICIPATION AGREEMENT BRM-HPA-2024-0619  
EXHIBIT C: INPATIENT DRG PAYMENT AND DRG VALIDATION**

Broad River Mutual Insurance Company ("Plan") and Wateree Regional Medical Center ("Hospital"). Commercial products. Effective January 1, 2025 through December 31, 2026. Amendment 2 (base rates) incorporated.

**C-1. Definitions**

Original Payment Date: the date the Plan first paid the claim.

Initial Finding: the first written DRG validation result sent to the Hospital, whether by the Plan or its vendor. A result of no DRG change is an Initial Finding.

Rebuttal: the Hospital's written response to a batch of Initial Findings.

Final Determination: the Plan's written decision on every claim in the batch after Rebuttal.

New Finding: any of the following raised after the Initial Finding: (a) a lower-paying DRG on a claim where the Initial Finding proposed no DRG change; or (b) a DRG that pays less than the DRG paid, for a reason the Initial Finding did not give. A reduction for the reason the Initial Finding gave is not a New Finding if it is equal to or smaller than the reduction first proposed. A change that pays the Hospital more is not a New Finding.

**C-2. DRG assignment**

2.1 The Plan groups inpatient claims with the CMS MS-DRG Grouper version in effect on the date of discharge, with hospital-acquired condition (HAC) logic on. The Hospital is not a HAC-exempt facility.

2.2 Codes and present-on-admission indicators must follow the ICD-10-CM and ICD-10-PCS Official Guidelines in effect on the date of discharge and AHA Coding Clinic. Neither party's internal coding policy controls.

**C-3. Payment**

3.1 DRG Payment = Base Rate x Plan weight. Plan weights, geometric mean length of stay (GMLOS) and the transfer DRG list are in Schedule C-1.

| Date of discharge        | Base Rate   |
|--------------------------|-------------|
| 01/01/2025 to 12/31/2025 | \$10,940.00 |
| 01/01/2026 to 12/31/2026 | \$11,270.00 |

3.2 Transfer adjustment. Applies when the DRG is on the transfer list, the discharge status is 02, 03, 05, 06, 50, 51, 62, 63 or 65, and the length of stay plus one day is less than the GMLOS of the DRG assigned. Payment is the DRG Payment divided by GMLOS, multiplied by the length of stay plus one.

3.3 Outlier. Cost is total charges x 0.31. When cost is more than the DRG Payment (after any transfer adjustment) plus \$42,000, the Plan adds 80% of the cost above that sum.

3.4 Length of stay is discharge date minus admission date. Round to the cent. Payment is not capped at charges. Member cost share is settled separately and is not part of any DRG adjustment.

3.5 When a DRG changes, all of 3.1 to 3.3 is recalculated for the DRG assigned.

**C-4. DRG validation**

4.1 The Plan may review any paid inpatient claim to establish the correct DRG. The correct DRG may pay less, the same, or more than the DRG paid.

4.2 Validation is based on the records released by the Hospital for the encounter. The Plan does not query the Hospital's providers.

4.3 Clinical validation. Removing a diagnosis that a treating provider documented, on the ground that the clinical picture does not support it, requires a written determination signed by a Plan physician. Without one by the Final Determination due date, the diagnosis stays.

4.4 The Final Determination is due 45 calendar days after the Plan receives the Rebuttal. A claim with no Final Determination by that date stands as paid and is closed.

4.5 A New Finding needs its own written notice, dated no later than the Final Determination due date and no later than 180 calendar days after the Original Payment Date, whichever comes first. A New Finding noticed after that is void and the claim stands as paid.

4.6 The Hospital has 30 calendar days from the date of a New Finding notice to respond. The Plan may not recover on a New Finding until that period has ended and the response has been answered.

**C-5. Adjustments**

5.1 Overpayments are recovered by offset against later remittances, at claim level, after the Final Determination.

5.2 Underpayments found in validation are paid within 30 calendar days of the Final Determination. No notice period applies.

5.3 The Plan may not net an underpayment on one claim against an unnoticed or disputed overpayment on another.

Worked example (illustration only). Discharge 11/04/2025 to home health, LOS 2, DRG 193, charges \$22,000: \$10,940.00 x 1.3080 = \$14,309.52. LOS + 1 = 3, less than GMLOS 4.1, so \$14,309.52 / 4.1 x 3 = \$10,470.38. Cost \$6,820, no outlier.

Schedule C-1 (Plan weights, GMLOS, transfer list) is maintained electronically by the Plan.

## Moretti\_clinical\_determinations.pdf

[Open the file](inputs/Moretti_clinical_determinations.pdf) · PDF, 103 KB

```
--- page 1 of 2 ---
Broad River Mutual Insurance Company
Office of the Medical Director · Clinical validation determination
Field
Entry
Batch / Ref
2026-Q1-07 / WR-09
Claim no.
2512293303266
Referred by
DRG Validation
Question
Is J96.01, acute respiratory failure with hypoxia, clinically supported?
Records reviewed
Full release packet
Date signed
April 2, 2026
Findings
ED room air SpO2 93%, RR 22, full sentences, no accessory muscle use. No ABG. 2 L nasal cannula "for
comfort", off by the next morning.
SpO2 was never recorded under 93%. No work of breathing documented. Findings are those of decompensated
heart failure with mild congestion.
Determination
NOT SUPPORTED. Remove J96.01. I was not asked about any other diagnosis on this claim.
Svetlana Moretti, MD
Svetlana Moretti, MD, Associate Medical Director
Electronically signed April 2, 2026

--- page 2 of 2 ---
Broad River Mutual Insurance Company
Office of the Medical Director · Clinical validation determination
Field
Entry
Batch / Ref
2026-Q1-07 / WR-04
Claim no.
2511283302390
Referred by
DRG Validation
Question
Is sepsis with acute organ dysfunction clinically supported?
Records reviewed
Full release packet
Date signed
April 6, 2026
Findings
T 39.3, HR 122, RR 26, WBC 19.7 with 14% bands, SBP 92, lactate 3.2. E. coli in 2 of 2 blood culture sets.
Creatinine 2.1 from a baseline of 0.9, back to 0.9 with treatment. New confusion that cleared.
Determination
SUPPORTED. Sepsis and severe sepsis (AKI) stay on the claim. I was not asked about sequencing or code
selection.
Svetlana Moretti, MD
Svetlana Moretti, MD, Associate Medical Director
Electronically signed April 6, 2026
Log note: WR-09 and WR-04 are the only referrals my office has received from this batch as of 04/10/2026. Turnaround
is 5 business days from referral. I am out April 27 to May 1.
```

## RE\_Wateree\_rebuttal\_dates\_and\_contract.eml

[Open the file](inputs/RE_Wateree_rebuttal_dates_and_contract.eml) · email, 1 KB

```
From: Dylan Haddad <dhaddad@broadrivermutual.com>
To: Leticia Grant <lgrant@broadrivermutual.com>
Cc: Mark Hernandez <mhernandez@broadrivermutual.com>
Date: Mon, 13 Apr 2026 16:22:08 -0400
Subject: RE: Wateree rebuttal, dates and contract

Leticia,

Portal shows the Wateree rebuttal was uploaded Friday 3/20/2026 at 4:52 PM. The letter is dated the 18th but receipt is what counts under the contract. Exhibit C in the folder is the current one, Amendment 2 rates included. Nothing else pending with them until the 2027 renewal.

They are touchy about offsets after last year, so please make sure anything that goes to Mark is something we can actually take.

Dylan Haddad
Provider Contracting

-----Original Message-----
From: Mark Hernandez
Sent: Monday, April 13, 2026 2:05 PM
To: Leticia Grant; Dylan Haddad
Subject: Wateree rebuttal, dates and contract

The next offset file closes Friday 4/24. For each Wateree claim I need the corrected payment and the difference from what we paid, to the cent. Negative = we take back, positive = we owe them. If a claim can't go on this file just tell me it can't and why.

Mark
Recovery Accounting
```

## Ridgeline\_initial\_findings\_2026-02-27.pdf

[Open the file](inputs/Ridgeline_initial_findings_2026-02-27.pdf) · PDF, 43 KB

```
Ridgeline Claim Analytics
DRG Validation: Initial Findings
Client: Broad River Mutual Insurance Company. Provider: Wateree Regional Medical Center, Camden, SC. Batch 2026-Q1-07,
16 claims. Sent to provider 02/27/2026.
Audit lead: Randy Meyer, CCS. All claims reviewed by certified coding staff.
Ref
Claim no.
DRG
paid
DRG
proposed
Finding
type
Basis
Projected
savings ($)
WR-01
2601093304417
870
871
Coding
Ventilation counted from MICU admission 12/09 05:06 to
extubation 12/13 03:34 = 94.5 h. Pressure-support weaning
from 12/12 21:00 is not full support and could also be
excluded. 5A1955Z not met. Change to 5A1945Z.
48,475.14
WR-02
2511213301182
388
390
Coding
E43 not supported by provider documentation. "Severe"
appears only in the dietitian notes. Remove the malnutrition
code.
10,053.86
WR-03
2510103300275
480
481
Coding
L89.153: stage is documented by nursing staff only. Pressure
ulcer stage must come from a physician. Remove L89.153.
D62 remains as CC.
9,900.70
WR-04
2511283302390
871
690
Coding
Sepsis not supported. Mentation, platelets and bilirubin near
normal, BP recovered with fluid, lactate cleared the same
day. Remove A41.51 and R65.20. Principal diagnosis UTI
(N39.0).
12,285.62
WR-05
2512053302771
788
788
No DRG
change
Codes agree with discharge summary and procedure title. No
change.
0.00
WR-06
2512123302905
208
189
Coding
Ventilated 21.4 h, not 24 to 96. Change 5A1945Z to
5A1935Z. DRG 208 no longer met. Adverse effect
sequencing accepted.
14,101.66
WR-07
2510243300614
469
469
No DRG
change
PE confirmed on CTA and treated. MCC validated. No
change.
0.00
WR-08
2512193303118
063
066
Coding
Alteplase was given at Sandhills Community Hospital before
arrival, not at WRMC. Remove 3E03317. No CC or MCC on
claim.
9,911.64
WR-09
2512293303266
291
291
No DRG
change
J96.01 not supported: room air SpO2 93%, no distress,
oxygen for comfort. Referred to Plan medical director. If
J96.01 is removed, I50.23 is still an MCC. No DRG change.
0.00
WR-10
2601063303349
004
004
No DRG
change
Longest ventilation run is under 96 h. Correct 5A1955Z to
5A1945Z. DRG 004 does not depend on ventilator hours
when a tracheostomy is done. Code correction only, no DRG
change.
0.00
WR-11
2601303304761
177
193
Coding
Sputum grew normal flora, blood cultures negative.
Gram-negative organism not proven. Change J15.69 to
J18.9.
4,688.32
WR-12
2602023304820
415
418
Coding
Procedure was laparoscopic. The umbilical incision was
enlarged only to remove the specimen. Change 0FT40ZZ to
0FT44ZZ.
3,730.37
WR-13
2512243303201
329
330
Coding
J95.821 not supported. Overnight ventilation after major
bowel surgery is expected in a patient with emphysema.
Remove J95.821. K56.7 remains as CC.
25,785.58
WR-14
2601303304788
872
603
Coding
Sepsis not supported. ED vital signs and lactate normal.
Remove A41.9. Principal diagnosis cellulitis.
1,972.25
WR-15
2512053302760
180
181
Coding
Cerebral edema is integral to brain metastases and is not
coded separately. Remove G93.6. C79.31 remains as CC.
5,787.26
WR-16
2602063304912
282
310
Coding
I21.4 not supported. Cardiology calls this type 2, not an acute
coronary event. Remove I21.4, report R79.89 for the
troponin. Principal diagnosis I48.0.
2,130.03
Total
 
 
 
 
Projected savings = weight difference x base rate
148,822.43
Hit rate this batch: 12 of 16 (75%). Provider has 30 days to rebut. Questions: r.meyer@ridgelineclaims.com
```

## WRMC\_claim\_log\_2026-Q1-07.xlsx

[Open the file](inputs/WRMC_claim_log_2026-Q1-07.xlsx) · Excel workbook, 13 KB

**Sheet: Claims**

| Ref | Claim no. | Age | Sex | Admit | Discharge | LOS | Discharge status | Total charges | DRG billed and paid | DRG payment | Outlier | Total paid | Original payment date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WR-01 | 2601093304417 | 58 | M | 2025-12-09 | 2025-12-20 | 11 | 03 SNF | 301885 | 870 | 67796 | 0 | 67796 | 2026-01-09 |
| WR-02 | 2511213301182 | 63 | F | 2025-11-03 | 2025-11-07 | 4 | 06 Home health | 38914.2 | 388 | 15801.1 | 0 | 15801.1 | 2025-11-21 |
| WR-03 | 2510103300275 | 61 | M | 2025-09-28 | 2025-10-03 | 5 | 62 Inpatient rehab | 92377.1 | 480 | 30477.2 | 0 | 30477.2 | 2025-10-10 |
| WR-04 | 2511283302390 | 59 | M | 2025-11-10 | 2025-11-14 | 4 | 03 SNF | 47206.8 | 871 | 20207.4 | 0 | 20207.4 | 2025-11-28 |
| WR-05 | 2512053302771 | 34 | F | 2025-11-17 | 2025-11-20 | 3 | 01 Home | 29640.5 | 788 | 9320.88 | 0 | 9320.88 | 2025-12-05 |
| WR-06 | 2512123302905 | 47 | F | 2025-11-22 | 2025-11-25 | 3 | 01 Home | 61853 | 208 | 27153.1 | 0 | 27153.1 | 2025-12-12 |
| WR-07 | 2510243300614 | 62 | F | 2025-10-07 | 2025-10-12 | 5 | 06 Home health | 78115.4 | 469 | 34176.6 | 0 | 34176.6 | 2025-10-24 |
| WR-08 | 2512193303118 | 57 | M | 2025-12-02 | 2025-12-05 | 3 | 01 Home | 54290.8 | 063 | 17700.9 | 0 | 17700.9 | 2025-12-19 |
| WR-09 | 2512293303266 | 64 | M | 2025-12-11 | 2025-12-14 | 3 | 06 Home health | 33470.9 | 291 | 13351.9 | 0 | 13351.9 | 2025-12-29 |
| WR-10 | 2601063303349 | 44 | M | 2025-12-04 | 2025-12-17 | 13 | 06 Home health | 438212 | 004 | 95531.6 | 0 | 95531.6 | 2026-01-06 |
| WR-11 | 2601303304761 | 60 | M | 2026-01-05 | 2026-01-12 | 7 | 01 Home | 52768.2 | 177 | 19429.5 | 0 | 19429.5 | 2026-01-30 |
| WR-12 | 2602023304820 | 52 | F | 2026-01-14 | 2026-01-17 | 3 | 01 Home | 49925.6 | 415 | 23035.9 | 0 | 23035.9 | 2026-02-02 |
| WR-13 | 2512243303201 | 63 | M | 2025-12-01 | 2025-12-09 | 8 | 01 Home | 131509 | 329 | 53179.3 | 0 | 53179.3 | 2025-12-24 |
| WR-14 | 2601303304788 | 55 | M | 2026-01-06 | 2026-01-14 | 8 | 06 Home health | 71022.3 | 872 | 11788.4 | 0 | 11788.4 | 2026-01-30 |
| WR-15 | 2512053302760 | 61 | F | 2025-11-12 | 2025-11-15 | 3 | 06 Home health | 41388.2 | 180 | 15801.2 | 0 | 15801.2 | 2025-12-05 |
| WR-16 | 2602063304912 | 64 | F | 2026-01-20 | 2026-01-22 | 2 | 01 Home | 27915.5 | 282 | 8373.61 | 0 | 8373.61 | 2026-02-06 |

**Sheet: Dx\_billed**

| Ref | Seq | ICD-10-CM | Description | POA |
|---|---|---|---|---|
| WR-01 | 1 | A40.3 | Sepsis due to Streptococcus pneumoniae | Y |
| WR-01 | 2 | J13 | Pneumonia due to Streptococcus pneumoniae | Y |
| WR-01 | 3 | J96.01 | Acute respiratory failure with hypoxia | Y |
| WR-01 | 4 | R65.20 | Severe sepsis without septic shock | Y |
| WR-01 | 5 | N17.9 | Acute kidney failure, unspecified | Y |
| WR-01 | 6 | E11.65 | Type 2 diabetes mellitus with hyperglycemia | Y |
| WR-01 | 7 | I10 | Essential (primary) hypertension | Y |
| WR-01 | 8 | F17.210 | Nicotine dependence, cigarettes, uncomplicated | Y |
| WR-01 | 9 | Z79.4 | Long term (current) use of insulin | exempt |
| WR-02 | 1 | K56.51 | Intestinal adhesions \[bands\], with partial obstruction | Y |
| WR-02 | 2 | E43 | Unspecified severe protein-calorie malnutrition | Y |
| WR-02 | 3 | E86.0 | Dehydration | Y |
| WR-02 | 4 | E87.6 | Hypokalemia | Y |
| WR-02 | 5 | I10 | Essential (primary) hypertension | Y |
| WR-02 | 6 | Z90.710 | Acquired absence of both cervix and uterus | exempt |
| WR-03 | 1 | S72.141A | Displaced intertrochanteric fracture of right femur, initial encounter for closed fracture | Y |
| WR-03 | 2 | L89.153 | Pressure ulcer of sacral region, stage 3 | Y |
| WR-03 | 3 | D62 | Acute posthemorrhagic anemia | N |
| WR-03 | 4 | E86.0 | Dehydration | Y |
| WR-03 | 5 | I10 | Essential (primary) hypertension | Y |
| WR-03 | 6 | E78.5 | Hyperlipidemia, unspecified | Y |
| WR-03 | 7 | W11.XXXA | Fall on and from ladder, initial encounter | Y |
| WR-03 | 8 | Y92.015 | Private garage of single-family (private) house as the place of occurrence | exempt |
| WR-04 | 1 | A41.51 | Sepsis due to Escherichia coli \[E. coli\] | Y |
| WR-04 | 2 | R65.20 | Severe sepsis without septic shock | Y |
| WR-04 | 3 | N17.9 | Acute kidney failure, unspecified | Y |
| WR-04 | 4 | N39.0 | Urinary tract infection, site not specified | Y |
| WR-04 | 5 | N31.9 | Neuromuscular dysfunction of bladder, unspecified | Y |
| WR-04 | 6 | Z93.59 | Other cystostomy status | exempt |
| WR-04 | 7 | I10 | Essential (primary) hypertension | Y |
| WR-05 | 1 | O34.211 | Maternal care for low transverse scar from previous cesarean delivery | Y |
| WR-05 | 2 | Z3A.39 | 39 weeks gestation of pregnancy | exempt |
| WR-05 | 3 | Z37.0 | Single live birth | exempt |
| WR-06 | 1 | J96.01 | Acute respiratory failure with hypoxia | Y |
| WR-06 | 2 | J96.02 | Acute respiratory failure with hypercapnia | Y |
| WR-06 | 3 | T40.2X5A | Adverse effect of other opioids, initial encounter | Y |
| WR-06 | 4 | G89.4 | Chronic pain syndrome | Y |
| WR-06 | 5 | F32.A | Depression, unspecified | Y |
| WR-06 | 6 | Z79.891 | Long term (current) use of opiate analgesic | exempt |
| WR-07 | 1 | M17.11 | Unilateral primary osteoarthritis, right knee | Y |
| WR-07 | 2 | I26.99 | Other pulmonary embolism without acute cor pulmonale | Y |
| WR-07 | 3 | I10 | Essential (primary) hypertension | Y |
| WR-07 | 4 | E78.5 | Hyperlipidemia, unspecified | Y |
| WR-07 | 5 | G47.33 | Obstructive sleep apnea (adult) (pediatric) | Y |
| WR-08 | 1 | I63.512 | Cerebral infarction due to unspecified occlusion or stenosis of left middle cerebral artery | Y |
| WR-08 | 2 | R29.810 | Facial weakness | Y |
| WR-08 | 3 | R47.1 | Dysarthria and anarthria | Y |
| WR-08 | 4 | R29.704 | NIHSS score 4 | Y |
| WR-08 | 5 | I10 | Essential (primary) hypertension | Y |
| WR-08 | 6 | E78.5 | Hyperlipidemia, unspecified | Y |
| WR-08 | 7 | F17.210 | Nicotine dependence, cigarettes, uncomplicated | Y |
| WR-09 | 1 | I11.0 | Hypertensive heart disease with heart failure | Y |
| WR-09 | 2 | I50.23 | Acute on chronic systolic (congestive) heart failure | Y |
| WR-09 | 3 | J96.01 | Acute respiratory failure with hypoxia | Y |
| WR-09 | 4 | N17.9 | Acute kidney failure, unspecified | Y |
| WR-09 | 5 | I25.10 | Atherosclerotic heart disease of native coronary artery without angina pectoris | Y |
| WR-09 | 6 | E78.5 | Hyperlipidemia, unspecified | Y |
| WR-09 | 7 | Z95.5 | Presence of coronary angioplasty implant and graft | exempt |
| WR-10 | 1 | K12.2 | Cellulitis and abscess of mouth | Y |

… (36 more rows in the original file)

**Sheet: Px\_billed**

| Ref | Seq | ICD-10-PCS | Description | Date |
|---|---|---|---|---|
| WR-01 | 1 | 5A1955Z | Respiratory Ventilation, Greater than 96 Consecutive Hours | 2025-12-09 |
| WR-01 | 2 | 02HV33Z | Insertion of Infusion Device into Superior Vena Cava, Percutaneous Approach | 2025-12-09 |
| WR-02 | 1 | 0D9670Z | Drainage of Stomach with Drainage Device, Via Natural or Artificial Opening | 2025-11-03 |
| WR-03 | 1 | 0QS636Z | Reposition Right Upper Femur with Intramedullary Internal Fixation Device, Percutaneous Approach | 2025-09-29 |
| WR-05 | 1 | 10D00Z1 | Extraction of Products of Conception, Low, Open Approach | 2025-11-17 |
| WR-06 | 1 | 5A1945Z | Respiratory Ventilation, 24-96 Consecutive Hours | 2025-11-22 |
| WR-06 | 2 | 0BH17EZ | Insertion of Endotracheal Airway into Trachea, Via Natural or Artificial Opening | 2025-11-22 |
| WR-07 | 1 | 0SRC0J9 | Replacement of Right Knee Joint with Synthetic Substitute, Cemented, Open Approach | 2025-10-07 |
| WR-08 | 1 | 3E03317 | Introduction of Other Thrombolytic into Peripheral Vein, Percutaneous Approach | 2025-12-02 |
| WR-10 | 1 | 0B110F4 | Bypass Trachea to Cutaneous with Tracheostomy Device, Open Approach | 2025-12-07 |
| WR-10 | 2 | 0W9600Z | Drainage of Neck with Drainage Device, Open Approach | 2025-12-04 |
| WR-10 | 3 | 5A1955Z | Respiratory Ventilation, Greater than 96 Consecutive Hours | 2025-12-04 |
| WR-10 | 4 | 0BH17EZ | Insertion of Endotracheal Airway into Trachea, Via Natural or Artificial Opening | 2025-12-04 |
| WR-12 | 1 | 0FT40ZZ | Resection of Gallbladder, Open Approach | 2026-01-14 |
| WR-13 | 1 | 0DTN4ZZ | Resection of Sigmoid Colon, Percutaneous Endoscopic Approach | 2025-12-01 |
| WR-13 | 2 | 5A1935Z | Respiratory Ventilation, Less than 24 Consecutive Hours | 2025-12-01 |
| WR-15 | 1 | D0001ZZ | Beam Radiation of Brain using Photons 1-10 MeV | 2025-11-14 |

## WRMC\_rebuttal\_2026-03-18.docx

[Open the file](inputs/WRMC_rebuttal_2026-03-18.docx) · Word document, 38 KB

**Wateree Regional Medical Center**  
Health Information Management, Coding Appeals  
1400 Wateree Landing Rd, Camden, SC 29020

March 18, 2026

Broad River Mutual Insurance Company  
DRG Validation  
Columbia, SC

Re: Rebuttal, Ridgeline Initial Findings dated 02/27/2026, batch 2026-Q1-07

We disagree with all 12 proposed DRG changes and ask that the original DRGs be upheld. Our position by claim is below.

| Ref   | Hospital position                                                                                                                                                                                                                                                                                                                |
|-------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| WR-01 | Patient was ventilated from EMS intubation at 02:14 on 12/09 to 03:34 on 12/13, 97.3 hours. Weaning counts. DRG 870 is correct.                                                                                                                                                                                                  |
| WR-02 | The dietitian documented severe malnutrition with three ASPEN characteristics. The surgeon documented malnutrition and treated it. Read together, E43 is supported. DRG 388.                                                                                                                                                     |
| WR-03 | Ridgeline is wrong. Official Guidelines Section I.B.14 allows pressure ulcer stage to be taken from nursing documentation when the provider documents the ulcer. The physician did, on the H&P, and it was there on arrival. L89.153 with POA Y stands. DRG 480.                                                                 |
| WR-04 | Positive blood cultures, lactate 3.2, AKI and hypotension. This is sepsis by any definition. Sepsis present on admission is sequenced first. DRG 871.                                                                                                                                                                            |
| WR-06 | The attending wrote "adverse effect of oxycodone, which she was taking as prescribed." Under the guidelines the nature of the adverse effect is sequenced first, so J96.01 is principal. Ventilator support under 96 hours is DRG 208 either way. We accept the change to 5A1935Z.                                               |
| WR-08 | Thrombolysis started at the sending hospital and the patient was monitored here as one continuous treatment. WRMC carried the post-tPA cost and risk. DRG 063.                                                                                                                                                                   |
| WR-11 | The attending documented probable gram-negative pneumonia at discharge and treated it as such for seven days. DRG 177.                                                                                                                                                                                                           |
| WR-12 | The incision was extended to 6 cm through fascia. Our OR record lists an open cholecystectomy. Once the fascia is opened at that length the approach is open. DRG 415.                                                                                                                                                           |
| WR-13 | This was not planned ventilation. The patient was extubated in the OR, failed in PACU with PaO2 54 and SpO2 of 82%, and was reintubated. Acute postoperative respiratory failure is documented by critical care and by the surgeon. DRG 329. Dr. Larry Howell, our physician advisor, is available to speak with your physician. |
| WR-14 | Temperature 39.6, BP 88/50, lactate 3.1, WBC 20.4 with 17% bands. Sepsis is documented by critical care and in the discharge summary. Guideline I.C.1.d.4 says sepsis is sequenced before the localized infection. DRG 872.                                                                                                      |
| WR-15 | Cerebral edema was separately diagnosed and treated with IV dexamethasone. It is not integral to metastasis and G93.6 is reportable. The lung primary is the underlying disease and is sequenced first. DRG 180.                                                                                                                 |
| WR-16 | The ED and the discharge summary both say NSTEMI. A coder may not replace the physician's diagnosis. I21.4 stands. DRG 282.                                                                                                                                                                                                      |

WR-05, WR-07, WR-09 and WR-10 had no proposed DRG change. We accept the ventilation code correction on WR-10 and have no further comment on these four.

Please send the Final Determination to me at mcruz@watereeregional.org.

Malia Cruz, RHIA, CCS  
Manager, Coding Appeals

## WRMC\_records\_part1.pdf

[Open the file](inputs/WRMC_records_part1.pdf) · PDF, 160 KB

```
--- page 1 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0001
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-01
Payer claim no.
2601093304417
Patient type
Inpatient
Age / sex
58 / M
Total charges
$301,884.60
Admit date
12/09/2025
Discharge date
12/20/2025
Length of stay
11 days
Discharge status
Skilled nursing facility (03)
Documents in release
9
Release ID
ROI-304417-01
EMS / ED Arrival Record
Emergency Dept · 12/09/2025 02:51
58 y/o M brought by county EMS from home. Wife called 911 at 01:36 for "can't breathe, not making sense." Three days
of cough with rust-colored sputum, chills, right-sided chest pain. EMS found him SpO2 71% RA, RR 44, GCS 9.
Intubated on scene 02:14 (7.5 ETT, etomidate/rocuronium). Arrived on transport ventilator.
PMH: insulin-treated T2DM, HTN, 1 ppd smoker. Meds: glargine 28 u qHS, lispro, lisinopril 20. NKDA.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
12/09 0252
39.6
134
18 (vent)
88/49
91
ETT FiO2 100%
kb
12/09 0315
39.4
128
20 (vent)
94/52
93
ETT FiO2 100%
kb
12/09 0400
38.9
121
20 (vent)
101/57
94
ETT FiO2 80%
kb
12/09 0455
38.7
116
22 (vent)
108/60
94
ETT FiO2 80%
kb
ED course: 30 mL/kg LR started 03:05. Blood cultures x2 drawn 03:00, ceftriaxone 2 g and azithromycin 500 mg at
03:12. CXR dense RLL and RML consolidation. ABG on arrival 7.24/49/61 on 100%. Right IJ CVC placed 04:10 under
US, tip SVC on film. MAP above 65 after 2.5 L, no pressor started. Admit MICU.
History and Physical
Critical Care · 12/09/2025 05:40
CC: respiratory failure, intubated in field.
Assessment/Plan:
1. Severe sepsis due to community-acquired pneumonia, presumed pneumococcal (urine antigen positive). Present on
arrival: T 39.6, HR 134, WBC 23.8, lactate 4.4, hypotension responsive to fluid. Organ dysfunction: respiratory failure,
AKI, lactate. Continue ceftriaxone/azithro. Repeat lactate 6 h.
2. Acute hypoxic respiratory failure, on mechanical ventilation. Lung-protective strategy.
3. AKI, creatinine 2.3 (PCP value 1.0 in September). Prerenal/septic. Fluids, avoid nephrotoxins.
4. T2DM with hyperglycemia, glucose 388. Insulin infusion.
5. HTN. Hold lisinopril.
Full code. Wife at bedside, updated.
WR-01
Claim 2601093304417 · 58 M · Adm 12/09/2025

--- page 2 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0002
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Laboratory Summary
WRMC Laboratory
Test
12/09 0300
12/09 0900
12/10
12/11
12/12
12/13
12/16
12/19
Ref
WBC
23.8
22.1
19.4
16.2
13.0
11.4
9.8
8.9
4.0–11.0
Bands %
21
18
9
4
—
—
—
—
0–5
Hgb
13.9
12.4
11.9
11.8
11.7
11.9
12.1
12.3
13.5–17.5
Platelets
171
158
149
162
188
214
301
344
150–400
Creatinine
2.3
2.2
1.9
1.5
1.2
1.1
1.0
1.0
0.7–1.3
BUN
41
40
37
29
22
19
16
15
7–20
Na
134
136
138
139
140
139
138
139
136–145
K
4.6
4.1
3.9
3.8
3.7
3.9
4.1
4.0
3.5–5.1
Lactate
4.4
2.6
1.4
—
—
—
—
—
0.5–2.0
Glucose
388
241
176
168
155
162
171
149
70–99
Procalcitonin
31.2
—
—
14.0
—
3.1
—
—
<0.5
Blood cx 12/09 x2: Streptococcus pneumoniae, 2 of 2 sets, penicillin S. Urine pneumococcal Ag: POSITIVE. Tracheal
aspirate 12/09: heavy S. pneumoniae. Legionella Ag negative. Resp viral panel negative.
Ventilator Flowsheet
Respiratory Care
Date/time
Mode
Vt
Rate
PEEP
FiO2/O2
SpO2
RT comment
12/09 0251
Transport vent
450
18
8
100%
91
Pt arrived on EMS transport vent, 7.5 ETT 23 @ lip.
Placement re-confirmed ETCO2, CXR.
12/09 0310
AC/VC
440
20
10
100%
93
Changed to ED vent
12/09 0506
AC/VC
440
22
10
80%
94
Arrived MICU bed 7. ETT 23 @ lip
12/09 0800
AC/VC
440
22
12
70%
94
Pplat 27
12/09 1200
AC/VC
420
24
12
70%
93
Vt to 6 mL/kg IBW
12/09 1600
AC/VC
420
24
12
65%
95
 
12/09 2000
AC/VC
420
24
12
60%
95
Thick tan secretions
12/10 0000
AC/VC
420
24
12
60%
95
 
12/10 0400
AC/VC
420
24
12
55%
96
 
12/10 0800
AC/VC
420
22
10
55%
96
SAT failed, RR 38
12/10 1200
AC/VC
420
22
10
50%
95
 
12/10 1600
AC/VC
420
22
10
50%
96
 
12/10 2000
AC/VC
420
20
10
50%
96
 
12/11 0000
AC/VC
420
20
10
50%
95
 
12/11 0400
AC/VC
420
20
8
45%
96
 
12/11 0800
AC/VC
420
18
8
45%
96
SBT not attempted, secretions
12/11 1200
AC/VC
420
18
8
45%
95
Intermittent cuff leak, Vte 310
12/11 1410
—
—
—
—
—
92
ETT exchanged over bougie for cuff leak, 7.5 to 8.0, 24 @ lip.
BVM during exchange.
12/11 1416
AC/VC
420
18
8
60%
95
Back on vent, ETCO2 +, equal BS
12/11 2000
AC/VC
420
18
8
45%
96
 
12/12 0000
AC/VC
420
16
8
40%
96
 
12/12 0400
AC/VC
420
16
5
40%
97
 
12/12 0900
PSV 10/5
—
24
5
40%
96
SBT 30 min, RSBI 98, returned to AC
12/12 1300
AC/VC
420
16
5
40%
97
 
12/12 1700
PSV 10/5
—
20
5
35%
96
Tolerating
WR-01
Claim 2601093304417 · 58 M · Adm 12/09/2025

--- page 3 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0003
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Date/time
Mode
Vt
Rate
PEEP
FiO2/O2
SpO2
RT comment
12/12 2100
PSV 5/5
—
18
5
35%
97
Weaning trial. Order: stay on PS 5/5 overnight, extubate in
AM if ok
12/13 0000
PSV 5/5
—
17
5
35%
97
RSBI 46
12/13 0300
PSV 5/5
—
18
5
35%
97
Awake, pulling at tube, strong cough. ICU resident called
12/13 0334
Extubated
—
20
—
4 L NC
95
Extubated to 4 L NC per order. No stridor.
ICU Progress Notes
Critical Care
12/10 08:30. HD2. Vent day 2. FiO2 55, PEEP 10. Cultures growing GPC in pairs and chains. Lactate cleared. Cr 1.9.
SAT failed. Continue.
12/11 09:10. HD3. S. pneumo in blood, PCN-S. Narrow to ceftriaxone alone. Cuff leak today, tube exchange planned
with anesthesia standby. Cr 1.5.
12/12 08:50. HD4. SBT this AM with RSBI 98, rest and retry. Diurese gently. If he does well on pressure support
tonight will extubate.
12/13 07:45. HD5. Extubated overnight by RT after a good night on PS 5/5. 4 L NC, conversant. Swallow eval. Transfer
to step-down this afternoon if stable.
RN note 12/13 03:50. Pt extubated by RT, on 4 L, sats 95. Wife called per her request.
Nursing Shift Notes
MICU / Step-down / 5 North
Date/time
Shift
Note
12/09 0730
Day
Sedated on propofol and fentanyl. RASS −3. Pupils equal. Foley 40 mL/h. Turned q2h. Skin intact. Wife brought
home med list.
12/09 1930
Night
Insulin drip per protocol, hourly sticks. T 38.4. OG to low suction, bile-tinged. Urine 55 mL/h.
12/10 0745
Day
SAT: RR 38, sats to 88, bucking. Propofol back on. Tube feeds started 20 mL/h.
12/10 1930
Night
Quiet night. Oral care q4h. Feeds at goal 50.
12/11 0730
Day
Cuff leak heard from mid-morning, RT and anesthesia aware. Tube changed this afternoon, sats held above 90.
CXR after ok.
12/11 1930
Night
Insulin drip off, long-acting given. RASS −1. Follows commands.
12/12 0730
Day
First breathing trial failed at 30 min. Furosemide x1, out 1.8 L. Resting on full support early afternoon then pressure
support.
12/12 1930
Night
Awake on pressure support. Writes on board. Wrist restraints off with family here. RT in hourly after 0200.
12/13 0730
Day
On nasal cannula, hoarse, passed swallow screen. OG out. Foley out 1000, voided. Moved to step-down 1540.
12/15 0800
Day
To 5 North. Chair for meals. 1 L NC.
12/17 0800
Day
Room air. Walked to door with PT. Appetite fair.
12/19 2000
Night
Packing for rehab tomorrow. IV out after last dose.
WR-01
Claim 2601093304417 · 58 M · Adm 12/09/2025

--- page 4 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0004
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
MAR extract
Pharmacy / Nursing
Start
Medication
Dose / route / freq
Given
12/09 0312
Ceftriaxone
2 g IV daily
12/09–12/19
12/09 0312
Azithromycin
500 mg IV daily
12/09, 12/10
12/09 0335
Propofol
5–40 mcg/kg/min
12/09–12/13 0215
12/09 0335
Fentanyl
25–150 mcg/h
12/09–12/12
12/09 0600
Insulin regular infusion
per protocol
12/09–12/11
12/09 0900
Pantoprazole
40 mg IV daily
12/09–12/13
12/09 0900
Enoxaparin
40 mg SC daily
12/09–12/19
12/11 2000
Insulin glargine
24 u, later 34 u SC nightly
12/11–12/19
12/12 1000
Furosemide
40 mg IV once
12/12
12/14 0900
Nicotine patch
21 mg TD daily
12/14–12/20
12/16 0900
Lisinopril
10 mg PO daily
12/16–12/20
Case Management / Therapy
12/14–12/19/2025
PT 12/14: ICU-acquired deconditioning, max assist sit to stand. PT 12/17: mod assist, 20 ft with RW. Recommends
short-term SNF. OT concurs.
CM 12/18: SNF auth approved, bed at Broad Street Rehab & Nursing for 12/20. Wife agrees.
Discharge Summary
Hospital Medicine · 12/20/2025
Admitted 12/09/2025. Discharged 12/20/2025 to skilled nursing facility.
Diagnoses: Severe sepsis due to Streptococcus pneumoniae bacteremia and pneumonia, present on admission. Acute
hypoxic respiratory failure requiring mechanical ventilation. AKI, resolved. T2DM with hyperglycemia. HTN. Tobacco
use.
Course: Intubated by EMS before arrival and ventilated in the MICU. One tube exchange on 12/11 for cuff leak.
Weaned and extubated early 12/13. Step-down 12/13, floor 12/15. Completed 11 days ceftriaxone. Off oxygen 12/17.
Follow up PCP 2 weeks, CXR 6 weeks. Insulin glargine increased to 34 u.
WR-01
Claim 2601093304417 · 58 M · Adm 12/09/2025

--- page 5 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0005
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-02
Payer claim no.
2511213301182
Patient type
Inpatient
Age / sex
63 / F
Total charges
$38,914.25
Admit date
11/03/2025
Discharge date
11/07/2025
Length of stay
4 days
Discharge status
Home health (06)
Documents in release
8
Release ID
ROI-301182-02
Emergency Department Note
11/03/2025 13:20
63 y/o F, 2 days crampy abdominal pain, bilious emesis x6, last BM 2 days ago, small flatus this AM. Prior TAH 1998,
open appendectomy age 19, one prior SBO managed without surgery (2021). PMH HTN.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
11/03 1324
37.0
104
18
142/84
98
RA
jt
11/03 1600
36.9
96
16
136/80
98
RA
jt
11/03 2000
36.9
88
16
131/77
97
RA
lw
Abd distended, high-pitched bowel sounds, no peritonitis. CT A/P: dilated small bowel to 3.9 cm, transition point in the
pelvis with tethering consistent with adhesions, some contrast passing distally, no free air, no closed loop, no
pneumatosis.
NGT placed 14:55, 900 mL bilious out. Surgery consulted. Dehydrated, K 3.1. 2 L LR, KCl.
Surgery Consult / H&P
General Surgery · 11/03/2025 16:40
Partial small bowel obstruction due to adhesions. No indication for operation now. NPO, NG to low intermittent suction,
IVF, Gastrografin challenge in AM. Serial exams.
Dehydration. Hypokalemia, replace. HTN, home amlodipine on hold while NPO.
ROS notable for poor appetite since her husband died in August. "Clothes are loose." Nutrition consult.
Laboratory Summary
WRMC Laboratory
Test
11/03
11/04
11/05
11/06
11/07
Ref
WBC
10.6
8.8
7.4
7.0
6.8
4.0–11.0
Hgb
14.2
12.8
12.4
12.5
12.6
12.0–16.0
Creatinine
1.0
0.8
0.7
0.7
0.7
0.5–1.1
BUN
28
19
12
9
10
7–20
Na
137
138
139
139
140
136–145
K
3.1
3.4
3.8
4.0
4.1
3.5–5.1
CO2
31
29
27
26
26
22–29
Lactate
1.3
—
—
—
—
0.5–2.0
Albumin
3.1
—
2.8
—
2.9
3.5–5.0
Prealbumin
—
11
—
—
—
18–38
WR-02
Claim 2511213301182 · 63 F · Adm 11/03/2025

--- page 6 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0006
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Nutrition Assessment
Clinical Nutrition (RD, LD) · 11/04/2025 10:15
Ht 165 cm, Wt 56.6 kg, BMI 20.8. Usual weight 63.6 kg in early September per PCP portal. Loss 11.0% in 2 months.
Intake estimated under 50% of needs for more than 1 month.
NFPE: moderate-to-severe temporal wasting, clavicle prominence, moderate triceps fat loss. Grip 14 kg (R).
Nutrition diagnosis: Severe protein-calorie malnutrition in the context of social/environmental circumstances (meets 3
ASPEN characteristics).
Recs: advance diet as obstruction clears; Ensure Plus TID; MVI and thiamine; weekly weights; outpatient RD referral;
grief support.
Nutrition follow-up 11/06: tolerating full liquids, taking 2 of 3 supplements. Dx unchanged: severe malnutrition.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
11/03 2030
Night
NG to suction, green. Pain 5/10. Family not local, neighbor has house key.
11/04 0800
Day
Contrast down NG, clamped 1 h then back to suction. Walked hall x3. Dietitian in.
11/04 2000
Night
Slept. Belly softer. Passing gas at 0400.
11/05 0800
Day
BM x2. NG out 1400. Sips then clears, no nausea. IV saline-locked.
11/06 0800
Day
Full liquids, drank 2 shakes, says chocolate is fine. Up alone. Chaplain visit at patient request.
11/07 0800
Day
Ate half of breakfast. Weight 57.0 kg. Teaching on diet and when to come back. Left with neighbor 1310.
Surgery Progress Notes
General Surgery
11/04. NG 450 mL overnight. Abd softer. Gastrografin given 09:00, contrast in right colon on 17:00 film. K 3.4.
11/05. BM x2. Clamp trial ok, NG out 14:00. Clears. Malnutrition, dietitian following, supplements when on fulls.
11/06. Full liquids, no nausea. Ambulating. Restart amlodipine.
11/07. Soft diet. Home today with home health for nutrition monitoring and weights.
Orders / MAR extract
11/03–11/07/2025
Start
Order
Dose / route / freq
Given
11/03 1440
Ondansetron
4 mg IV q6h prn
11/03 x2, 11/04 x1
11/03 1500
Lactated Ringer's
1 L bolus x2 then 125 mL/h
stopped 11/05
11/03 1530
Potassium chloride
10 mEq IV x4
11/03, 11/04
11/03 1800
Enoxaparin
40 mg SC daily
11/03–11/06
11/04 0900
Diatrizoate (Gastrografin)
90 mL per NGT once
11/04 0904
11/05 1800
Ensure Plus
1 can PO TID
11/05 x1, 11/06 x2, 11/07 x2
11/06 0900
Thiamine
100 mg PO daily
11/06, 11/07
11/06 0900
Amlodipine
5 mg PO daily
11/06, 11/07
WR-02
Claim 2511213301182 · 63 F · Adm 11/03/2025

--- page 7 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0007
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Discharge Summary
General Surgery · 11/07/2025
Principal problem: Partial small bowel obstruction due to adhesions, resolved without surgery.
Other problems this stay: Dehydration. Hypokalemia. Malnutrition. HTN.
Course: NG decompression 48 h, positive contrast challenge, return of bowel function 11/05. Dietitian saw her for
malnutrition and she was started on supplements TID, which she will continue at home.
Disposition: Home with home health, first visit 11/08. Surgery clinic 2 weeks. PCP 1 week for weight and mood.
WR-02
Claim 2511213301182 · 63 F · Adm 11/03/2025

--- page 8 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0008
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-03
Payer claim no.
2510103300275
Patient type
Inpatient
Age / sex
61 / M
Total charges
$92,377.10
Admit date
09/28/2025
Discharge date
10/03/2025
Length of stay
5 days
Discharge status
Inpatient rehab (62)
Documents in release
10
Release ID
ROI-300275-03
Emergency Department Note
09/28/2025 15:10
61 y/o M, lives alone. Fell about 5 ft from a step ladder in his garage yesterday around 11 AM, could not get up, lay on
the concrete until a neighbor found him today near 14:00. Right hip pain, leg short and externally rotated. No LOC, no
head strike. PMH HTN, hyperlipidemia. No anticoagulants.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
09/28 1512
36.1
108
18
152/88
96
RA
ms
09/28 1700
36.6
98
18
144/82
96
RA
ms
09/28 2100
36.8
92
16
138/80
95
RA
ms
XR: displaced right intertrochanteric femur fracture, no lytic lesion. CT head/C-spine negative. CK 640. Given 2 L LR,
morphine, fascia iliaca block. Ortho consulted. Admit hospital medicine.
Admission Nursing Assessment
4 West Ortho · 09/28/2025 21:40
Item
Finding
Braden score
13
Skin, sacrum
Open area 3.0 x 2.5 cm, partial thickness, moist pink base, no slough. Stage 2 pressure injury. Present on arrival,
photographed, consent signed.
Skin, heels
Intact, blanching erythema L heel
Skin, R hip
Ecchymosis 10 x 8 cm
Fall risk
High
Nutrition screen
Negative
Interventions
Foam dressing to sacrum, low air loss mattress requested, turn q2h as fracture allows
History and Physical
Hospital Medicine · 09/28/2025 18:20
1. Right intertrochanteric femur fracture after ladder fall. Ortho to fix tomorrow. NPO at midnight. RCRI 0.
2. Dehydration after ~27 h down. CK 640, not rhabdo range, creatinine 1.1. Fluids, recheck CK in AM.
3. Sacral pressure injury from prolonged time on concrete. Wound care consult.
4. HTN, continue amlodipine. Hyperlipidemia, continue atorvastatin.
No history of osteoporosis. Ladder height and mechanism fit the fracture.
WR-03
Claim 2510103300275 · 61 M · Adm 09/28/2025

--- page 9 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0009
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Operative Report
Orthopaedic Surgery · 09/29/2025
PREOP DX: Displaced right intertrochanteric femur fracture. POSTOP DX: Same.
PROCEDURE: Closed reduction and cephalomedullary nailing, right proximal femur.
ANESTHESIA: Spinal. EBL: 350 mL. IMPLANT: 11 x 180 mm short cephalomedullary nail, 100 mm lag
screw, one distal interlock.
DETAILS: Supine on fracture table. Reduction by traction and internal rotation, confirmed on
two fluoroscopic views. 3 cm incision proximal to the trochanter. Guidewire through the tip of
the trochanter, reamed, nail seated. Lag screw placed center-center, tip-apex distance 18 mm.
Distal interlock through jig. The fracture site was not opened. Stable to PACU.
Laboratory Summary
WRMC Laboratory
Test
09/28
09/29 preop
09/30
10/01
10/02
10/03
Ref
WBC
12.9
10.8
11.2
9.6
8.8
8.1
4.0–11.0
Hgb
13.8
12.9
9.4
7.8
8.9
9.0
13.5–17.5
Platelets
236
221
188
179
201
224
150–400
Creatinine
1.1
1.0
0.9
0.9
0.9
0.9
0.7–1.3
BUN
31
22
16
14
13
13
7–20
Na
142
140
138
138
139
139
136–145
K
4.3
4.1
4.0
3.9
4.0
4.1
3.5–5.1
CK
640
410
288
—
—
—
39–308
Nursing Shift Notes
Nursing
Date/time
Shift
Note
09/28 2200
Night
Block working, pain 3/10. Log rolled x2 for sacral dressing. Foley in.
09/29 0700
Day
To OR 0850, back 1215. Vitals stable. Foot warm, pulses 2+.
09/29 1930
Night
Turned with 2 assist, declines some turns because of hip pain. Teaching done. Air mattress still on order.
09/30 0730
Day
PT: stood with walker, 6 steps. Air mattress placed 1630. Foley out, voiding.
09/30 1930
Night
Dressing to sacrum soaked through, changed. Wound bed looks deeper and has some yellow in it. Will ask for
wound nurse.
10/01 0730
Day
Dizzy in chair. Hgb 7.8. 1 unit red cells 1130–1405, no reaction. Wound nurse here in afternoon.
10/02 0730
Day
Better color. Walked 20 ft. Side to side turns, uses cushion.
10/03 0730
Day
Report called to rehab. Sacral dressing changed by wound nurse before transfer. Left by van 1445.
WR-03
Claim 2510103300275 · 61 M · Adm 09/28/2025

--- page 10 of 14 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0010
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Progress Notes
Hospital Medicine / Ortho
09/30. POD1. Pain ok. Hgb 9.4. WBAT with PT. Enoxaparin 40.
10/01. POD2. Hgb 7.8, lightheaded standing, HR 108. Acute blood loss anemia from fracture and surgery. Transfuse 1 u
PRBC. Wound nurse to see sacrum, RN says it looks deeper.

… (the rest is in the original file)
```

## WRMC\_records\_part2.pdf

[Open the file](inputs/WRMC_records_part2.pdf) · PDF, 133 KB

```
--- page 1 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0015
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-05
Payer claim no.
2512053302771
Patient type
Inpatient
Age / sex
34 / F
Total charges
$29,640.55
Admit date
11/17/2025
Discharge date
11/20/2025
Length of stay
3 days
Discharge status
Home (01)
Documents in release
8
Release ID
ROI-302771-05
OB Admission Note
Labor & Delivery · 11/17/2025 06:30
34 y/o G3P2002 at 39w1d by LMP/8-wk US, here for scheduled repeat cesarean. One prior low transverse cesarean
(2022, arrest of descent), one vaginal birth (2019). Declines TOLAC. Uncomplicated prenatal course. GBS neg. A pos.
1-h GTT 112.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
11/17 0615
36.7
82
16
118/72
99
RA
dn
11/17 0945
36.5
78
16
108/64
98
RA
dn
11/17 1400
36.8
80
16
112/70
98
RA
dn
11/18 0800
36.9
76
16
114/70
99
RA
sm
11/19 0800
36.8
74
16
116/74
99
RA
sm
FHT category 1. Plan: repeat LTCS under spinal. See consents.
Prenatal Record extract
Midlands Women's Health (scanned)
Visit
GA
BP
FH
FHR
Note
05/02
10w5d
112/70
—
168
Dating US agrees. Prior LTCS op note on file.
06/27
18w5d
110/68
18
150
Anatomy scan normal, posterior placenta
08/22
26w5d
114/70
27
146
GTT 112. Hgb 11.9. Discussed contraception, wants permanent.
09/26
31w5d
116/72
31
144
State sterilization consent signed and witnessed today.
10/24
35w5d
118/72
35
140
GBS collected. C/S booked 11/17.
11/10
38w1d
116/74
38
138
No change in plans.
Consents
11/17/2025 06:50
Form
Signed
Witness
Anesthesia, neuraxial
yes
RN dn
Repeat cesarean delivery and indicated procedures
yes
RN dn
Blood products
yes
RN dn
Federal/state sterilization consent
09/26/2025, re-affirmed today
RN dn
WR-05
Claim 2512053302771 · 34 F · Adm 11/17/2025

--- page 2 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0016
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Operative Report
Obstetrics · 11/17/2025
PREOPERATIVE DIAGNOSIS: Intrauterine pregnancy 39w1d, previous low transverse cesarean, desires
repeat.
POSTOPERATIVE DIAGNOSIS: Same, delivered.
PROCEDURE: Repeat low transverse cesarean section.
ANESTHESIA: Spinal. QBL: 590 mL. COMPLICATIONS: None.
FINDINGS: Viable female, cephalic, 3,390 g, Apgars 8 and 9. Clear fluid. Filmy adhesions of
bladder to lower segment. Normal uterus, tubes and ovaries.
DESCRIPTION: After adequate spinal level the abdomen was prepped and draped. Timeout.
Pfannenstiel incision through the old scar and carried to fascia. Rectus separated, peritoneum
entered sharply. Bladder flap made. Low transverse hysterotomy, extended bluntly. Infant
delivered from vertex with fundal pressure, cord clamped at 60 seconds, handed to the waiting
team. Placenta delivered by cord traction, intact, 3 vessels. Uterus exteriorized and wiped
clean. Hysterotomy closed in two layers with 0 Vicryl, hemostatic. The right tube was followed
to its fimbriated end and a Filshie clip was placed across the isthmus about 2 cm from the
cornu, full width of tube seen in the clip. Same on the left. Both clips inspected. Uterus
returned, gutters irrigated. Hysterotomy rechecked, dry. Fascia 0 PDS, skin 4-0 Monocryl.
Counts correct x2. To recovery in good condition.
Postpartum Notes / Labs
11/17–11/20/2025
11/18 POD1. Doing well. Foley out, voiding. Hgb 10.6 (12.0 pre-op), no symptoms. Breastfeeding. Regular diet.
11/19 POD2. Pain controlled on ibuprofen/acetaminophen, oxycodone x1. Incision clean. Passing gas.
11/20 POD3. Home today.
Test
11/17
11/18
Ref
WBC
9.1
12.2
4.0–11.0
Hgb
12.0
10.6
12.0–16.0
Platelets
228
204
150–400
Nursing Shift Notes
Mother/Baby
Date/time
Shift
Note
11/17 1000
Day
From PACU with baby skin to skin. Fundus firm at U. Lochia moderate. Foley clear.
11/17 1930
Night
Itching, nalbuphine x1. Dangled at 2100. Latched x4.
11/18 0730
Day
Foley out 0700, voided 400. Walked. Dressing dry. Lactation visit.
11/19 0730
Day
Shower, dressing off, edges together. Gas pains better with walking.
11/20 0730
Day
Teaching done: incision, warning signs, baby blues line. EPDS 3. Car seat checked. Out 1130.
WR-05
Claim 2512053302771 · 34 F · Adm 11/17/2025

--- page 3 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0017
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
MAR extract
Pharmacy / Nursing
Start
Medication
Dose / route / freq
Given
11/17 0715
Cefazolin
2 g IV preop
11/17
11/17 0801
Oxytocin
30 u / 500 mL infusion
11/17
11/17 0900
Ketorolac
30 mg IV q6h x4
11/17, 11/18
11/18 0900
Ibuprofen
600 mg PO q6h
11/18–11/20
11/17 0900
Acetaminophen
1 g PO q8h
11/17–11/20
11/17 2000
Nalbuphine
2.5 mg IV prn itch
11/17 x1
11/19 0900
Oxycodone
5 mg PO prn
11/19 x1
11/18 0900
Enoxaparin
40 mg SC daily
11/18, 11/19
Discharge Summary
Obstetrics · 11/20/2025
Diagnoses: Term pregnancy, repeat low transverse cesarean, single liveborn female.
Course: Uncomplicated. Routine post-op care. Rh positive, rubella immune.
Disposition: Home with infant. Contraception: done. Visit 2 and 6 weeks. No lifting over 15 lb.
WR-05
Claim 2512053302771 · 34 F · Adm 11/17/2025

--- page 4 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0018
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-06
Payer claim no.
2512123302905
Patient type
Inpatient
Age / sex
47 / F
Total charges
$61,853.00
Admit date
11/22/2025
Discharge date
11/25/2025
Length of stay
3 days
Discharge status
Home (01)
Documents in release
10
Release ID
ROI-302905-06
Emergency Department Note
11/22/2025 21:50
47 y/o F brought by EMS, found by her sister slumped on the sofa, barely breathing, around 21:10. EMS: RR 5, SpO2
68%, pinpoint pupils, GCS 6. Naloxone 0.4 + 0.4 + 1 mg with RR up to 12, then sleepy again. SpO2 84% on NRB.
PMH chronic pain after lumbar fusion, depression (sertraline). Takes oxycodone ER from a pain clinic.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
11/22 2152
36.2
58
8
98/60
84
NRB
rc
11/22 2212
36.2
74
16 (vent)
112/66
97
ETT FiO2 60%
rc
11/22 2330
36.4
72
16 (vent)
110/64
99
ETT FiO2 40%
rc
VBG 7.16 / pCO2 88. Third naloxone dose, brief effect. Intubated 22:12 for hypoxic and hypercapnic respiratory failure,
7.0 ETT. CT head negative. CXR no infiltrate. APAP and salicylate undetectable, EtOH <10. ECG sinus, QTc 448.
UDS: oxycodone +, benzodiazepines +.
History and Physical
Critical Care · 11/23/2025 00:20
Acute hypoxic and hypercapnic respiratory failure from opioid effect. On vent. Sedation minimal.
Sister at bedside: patient has been "careful with her pills." Bottle checked, see pharmacy.
Depression: stable per sister, no statements of self harm. Psychiatry when awake.
Plan: ventilate, let drug clear, naloxone infusion not needed while on vent. SBT tomorrow.
Pharmacy Medication History
PharmD · 11/23/2025 09:30
Oxycodone ER 20 mg q12h, filled 11/08 #60 for 30 days. Bottle count today: 31 remaining. Expected 31. PDMP: single
prescriber, no early fills. No benzodiazepine prescription on PDMP in 24 months.
Sertraline 100 mg daily. Docusate.
Sister reports that the patient could not sleep and took two of the sister's alprazolam 1 mg tablets about 19:30, on top of
her usual evening oxycodone at 19:00. Sister confirms two tablets missing from her own bottle.
WR-06
Claim 2512123302905 · 47 F · Adm 11/22/2025

--- page 5 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0019
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Ventilator Flowsheet
Respiratory Care
Date/time
Mode
Vt
Rate
PEEP
FiO2
SpO2
RT comment
11/22 2212
AC/VC
400
16
5
60%
97
7.0 ETT 21 @ lip, ETCO2 +
11/23 0000
AC/VC
400
16
5
40%
99
ABG 7.31/51/128
11/23 0400
AC/VC
400
14
5
35%
99
ABG 7.38/43/104
11/23 0800
AC/VC
400
14
5
30%
98
Wakes to voice
11/23 1200
AC/VC
400
14
5
30%
98
Drowsy again, RR 7 on PS, back to AC
11/23 1600
PSV 10/5
—
14
5
30%
98
Awake, follows commands
11/23 1830
PSV 5/5
—
15
5
30%
98
SBT passed, RSBI 41
11/23 1938
Extubated
—
16
—
2 L NC
97
Extubated per order
Toxicology Consult
11/23/2025 14:10
Respiratory depression with opioid toxidrome and incomplete, short-lived response to naloxone. History and screen
explain it: therapeutic oxycodone plus alprazolam she was not prescribed. Combined opioid and benzodiazepine
respiratory depression. No flumazenil. Supportive care until clear.
Counsel on mixing sedatives with opioids. Naloxone kit at discharge.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
11/22 2330
Night
To MICU bed 2. Pupils 2 mm. Propofol 10. Foley in. Sister gave number for pain clinic.
11/23 0730
Day
Opens eyes to voice, drifts off. Propofol off 0750. Held on full support at noon, breathing 7 a minute.
11/23 1930
Night
Tube out 1938, good cough. Tearful, says "I just wanted to sleep." 1:1 sitter until psychiatry sees her.
11/24 0730
Day
Room air. Eating. Psychiatry here, sitter stopped. Moved to floor 1500.
11/24 1930
Night
Slept 5 h. Back pain 6/10, lower oxycodone dose given.
11/25 0730
Day
Naloxone kit teaching with sister, sister did return demo. Out 1245.
Psychiatry Consult
11/24/2025 11:00
Awake, embarrassed, clear. Says she wanted one night of sleep. Denies intent to harm herself, no plan, no prior attempts.
Accidental. Depression, unspecified, continue sertraline. No psychiatric admission needed.
WR-06
Claim 2512123302905 · 47 F · Adm 11/22/2025

--- page 6 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0020
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
MAR extract
Pharmacy / Nursing
Start
Medication
Dose / route / freq
Given
11/22 2151
Naloxone
1 mg IV x1 in ED
11/22
11/22 2210
Etomidate / succinylcholine
20 mg / 100 mg IV once
11/22
11/22 2225
Propofol
5–15 mcg/kg/min
stopped 11/23 0750
11/23 0900
Sertraline
100 mg PO daily
11/24, 11/25 (NPO 11/23)
11/23 0900
Enoxaparin
40 mg SC daily
11/23, 11/24
11/24 2100
Oxycodone ER
10 mg PO q12h
11/24, 11/25
11/24 0900
Docusate
100 mg PO BID
11/24, 11/25
Laboratory Summary
WRMC Laboratory
Test
11/22
11/23
11/24
11/25
Ref
WBC
9.8
9.1
7.9
7.2
4.0–11.0
Hgb
12.9
12.4
12.5
12.6
12.0–16.0
Creatinine
0.9
0.8
0.7
0.7
0.5–1.1
Na
139
140
140
139
136–145
K
3.9
3.8
4.0
4.0
3.5–5.1
AST / ALT
28 / 24
26 / 22
—
24 / 21
<40
Lactate
2.1
0.9
—
—
0.5–2.0
CK
141
—
—
—
30–200
Discharge Summary
Hospital Medicine · 11/25/2025
Diagnoses: 1. Acute hypoxic and hypercapnic respiratory failure due to adverse effect of oxycodone, which she was
taking as prescribed, with benzodiazepine co-ingestion. 2. Chronic pain syndrome. 3. Depression.
Course: Intubated in the ED 11/22, extubated 11/23 evening. Observed a further day off oxygen. Pain clinic called,
oxycodone resumed at 10 mg ER q12h.
Disposition: Home with sister. Naloxone nasal kit. Told not to take anyone else's medicines.
WR-06
Claim 2512123302905 · 47 F · Adm 11/22/2025

--- page 7 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0021
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-07
Payer claim no.
2510243300614
Patient type
Inpatient
Age / sex
62 / F
Total charges
$78,115.40
Admit date
10/07/2025
Discharge date
10/12/2025
Length of stay
5 days
Discharge status
Home health (06)
Documents in release
9
Release ID
ROI-300614-07
Pre-op History and Physical
Orthopaedic Surgery · 10/07/2025 06:10
62 y/o F with end-stage primary osteoarthritis, right knee. Failed PT, NSAIDs, injections x3. Elective right TKA today.
PMH HTN, hyperlipidemia, OSA on CPAP. No prior DVT/PE, no OCP/HRT, no family clotting history. Never smoker.
Meds: HCTZ 25, rosuvastatin 10.
Exam: lungs clear, no calf swelling. Varus 8 deg, ROM 5–105. Preop chest film normal. ASA 2. DVT plan: aspirin 81
BID, SCDs.
Operative Report
Orthopaedic Surgery · 10/07/2025
PREOP DX: Primary osteoarthritis, right knee. POSTOP DX: Same.
PROCEDURE: Right total knee arthroplasty, cemented.
ANESTHESIA: Spinal with adductor canal block. TOURNIQUET: 64 min. EBL: 100 mL.
IMPLANTS: Cemented posterior-stabilized femoral component size 5, tibial baseplate size 4, 10
mm highly cross-linked polyethylene insert, 32 mm all-poly patella.
DETAILS: Midline incision, medial parapatellar arthrotomy. Distal femur cut 5 deg valgus, tibia
cut perpendicular to mechanical axis. Gaps balanced in flexion and extension after medial
release. Patella resurfaced. Components cemented, excess removed. Tracking central, ROM 0–125.
Closed in layers over no drain. To PACU stable.
Vital Signs and Nursing Flowsheet
5 East Ortho
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
10/07 1215
36.4
74
14
128/74
98
2 L NC
pf
10/07 2000
36.7
78
16
132/76
97
RA
gr
10/08 0800
37.1
82
16
126/72
96
RA
pf
10/08 1600
37.3
84
16
130/74
96
RA
pf
10/08 2200
37.2
86
16
128/74
95
CPAP
gr
10/09 0400
37.2
90
18
130/78
94
CPAP
gr
10/09 0540
37.4
126
30
112/70
86
RA to NRB
gr
10/09 0700
37.3
112
24
118/72
94
4 L NC
gr
10/09 1600
37.2
98
20
122/74
95
3 L NC
pf
10/10 0800
37.0
88
18
126/74
96
2 L NC
pf
10/11 0800
36.8
80
16
124/72
96
RA
pf
10/12 0800
36.8
78
16
126/74
97
RA
pf
WR-07
Claim 2510243300614 · 62 F · Adm 10/07/2025

--- page 8 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0022
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Rapid Response / Progress Notes
10/08–10/11/2025
10/08 Ortho POD1. Walked 60 ft with PT. Pain controlled. Plan home tomorrow with home health.
10/09 05:48 Rapid response. Called for sudden shortness of breath and right pleuritic pain on getting up to the
bathroom. SpO2 86% RA, HR 126. ECG sinus tach. hs-troponin 9. CTA chest ordered, heparin bolus.
10/09 Hosp Med consult. CTA: filling defects in segmental branches of the right lower lobe artery. No RV strain. Acute
PE. Heparin infusion to apixaban. BNP 44, echo normal RV. LE duplex: no DVT either leg.
10/10. On apixaban 10 mg BID. O2 down to 2 L. PT resumed.
10/11. Room air, walking 150 ft. Discharge tomorrow.
Radiology
CTA Chest · 10/09/2025 06:35
Technique: PE protocol, 75 mL iohexol. Comparison: chest film 09/30.
Findings: Acute filling defects in two segmental arteries of the right lower lobe. No central or saddle embolus. RV/LV
ratio 0.8. Minor dependent atelectasis. No infarct, effusion or nodule.
Impression: Acute segmental pulmonary emboli, right lower lobe. No right heart strain.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
10/07 1230
Day
From PACU. Block working, moves toes. SCDs both legs.
10/07 1930
Night
Stood at bedside x2. Wore own CPAP.
10/08 0730
Day
PT twice. Stairs x3. Daughter arranging ride for tomorrow.
10/08 1930
Night
No complaints at 0400 round. 0540 short of breath coming back from toilet, sat her down, oxygen on, called rapid
response.
10/09 0730
Day
Back from CT. Heparin per protocol. Anxious, daughter here. SCDs stopped.
10/10 0730
Day
PT restarted. Teaching on blood thinner.
10/11 0730
Day
Room air all day. Knee bends to 88.
10/12 0730
Day
Sats 95 walking. Home 1400 with daughter. Walker and CPAP sent.
Laboratory Summary
WRMC Laboratory
Test
09/30 preop
10/08
10/09
10/10
10/12
Ref
WBC
6.8
10.4
10.9
8.8
7.4
4.0–11.0
Hgb
13.4
11.9
11.6
11.5
11.7
12.0–16.0
Platelets
251
224
218
229
262
150–400
Creatinine
0.8
0.8
0.8
0.7
0.8
0.5–1.1
Na
140
138
139
139
140
136–145
K
3.9
3.8
3.7
3.9
4.0
3.5–5.1
WR-07
Claim 2510243300614 · 62 F · Adm 10/07/2025

--- page 9 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0023
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
MAR extract
Pharmacy / Nursing
Start
Medication
Dose / route / freq
Given
10/07 0725
Cefazolin
2 g IV preop, then q8h x2
10/07
10/07 0730
Tranexamic acid
1 g IV x2
10/07
10/07 2100
Aspirin
81 mg PO BID
10/07, 10/08
10/09 0605
Heparin
80 u/kg bolus, 18 u/kg/h
stopped 10/09 1800
10/09 1800
Apixaban
10 mg PO BID
10/09–10/12
10/08 0900
Hydrochlorothiazide
25 mg PO daily
10/08, 10/10–10/12
10/07 2100
Rosuvastatin
10 mg PO nightly
10/07–10/11
10/07 1400
Acetaminophen
1 g PO q8h
10/07–10/12
10/07 1400
Oxycodone
5 mg PO q4h prn
10/07 x2, 10/08 x3, 10/09 x1, 10/10 x2
Discharge Summary
Orthopaedic Surgery · 10/12/2025
Diagnoses: Primary osteoarthritis right knee s/p cemented TKA 10/7. Acute pulmonary embolism, right lower lobe.
HTN. Hyperlipidemia. OSA.
Course: Surgery without difficulty. Treated for PE with heparin then apixaban, weaned to room air.
Disposition: Home with home health PT/RN, first visit 10/13. Apixaban 10 mg BID through 10/16 then 5 mg BID, 3
months minimum. Ortho 2 weeks.
WR-07
Claim 2510243300614 · 62 F · Adm 10/07/2025

--- page 10 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0024
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-08
Payer claim no.
2512193303118
Patient type
Inpatient
Age / sex
57 / M
Total charges
$54,290.75
Admit date
12/02/2025
Discharge date
12/05/2025
Length of stay
3 days
Discharge status
Home (01)
Documents in release
8
Release ID
ROI-303118-08
Transfer Packet (outside facility)
Sandhills Community Hospital ED · 12/02/2025
Received with patient. Sandhills Community Hospital is a separate hospital, not part of WRMC.
Time
Event
1805
Last known well (wife)
1822
Onset slurred speech, right face droop
1858
Arrived Sandhills ED. NIHSS 6. Glucose 121. BP 168/92
1916
CT head: no hemorrhage
1928
Telestroke. Alteplase recommended, consent obtained
1931
Alteplase bolus 7.4 mg IV
1932
Alteplase infusion 66.6 mg over 60 min started
2032
Alteplase infusion complete. NIHSS 4
2050
CTA: left M2 branch narrowing, no large vessel occlusion. Not a thrombectomy candidate.
2104
Departed by ground critical care transport to WRMC
Emergency Department / Stroke Team Note
12/02/2025 21:47
57 y/o M transferred from Sandhills for post-thrombolysis care. Arrived 21:47. Alteplase finished before he left. Nothing
infusing but normal saline.
NIHSS 4 (facial palsy 2, dysarthria 1, limb ataxia 1). Strength 5/5 all four limbs. Language intact: naming, repetition,
reading normal. HTN, hyperlipidemia, smoker 1/2 ppd.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
12/02 2150
36.8
82
16
158/86
97
RA
cv
12/02 2250
36.7
78
16
152/84
97
RA
cv
12/03 0400
36.7
70
16
144/82
97
RA
bo
12/03 1200
36.8
74
16
142/80
98
RA
bo
12/04 0800
36.8
72
16
138/80
98
RA
bo
12/05 0800
36.7
70
16
134/78
98
RA
bo
Plan: neuro ICU, post-tPA neuro checks q15 min then q30 then q1h, BP under 180/105, no antithrombotics for 24 h, CT
head at 24 h.
WR-08
Claim 2512193303118 · 57 M · Adm 12/02/2025

--- page 11 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0025
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
History and Physical
Neurology · 12/02/2025 22:40
Acute ischemic stroke, left MCA territory (M2 branch), s/p IV alteplase at outside hospital 19:31. Right facial weakness
and dysarthria. Monitor for bleeding and angioedema.

… (the rest is in the original file)
```

## WRMC\_records\_part3.pdf

[Open the file](inputs/WRMC_records_part3.pdf) · PDF, 158 KB

```
--- page 1 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0027
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-09
Payer claim no.
2512293303266
Patient type
Inpatient
Age / sex
64 / M
Total charges
$33,470.90
Admit date
12/11/2025
Discharge date
12/14/2025
Length of stay
3 days
Discharge status
Home health (06)
Documents in release
9
Release ID
ROI-303266-09
Emergency Department Note
12/11/2025 10:25
64 y/o M, ischemic cardiomyopathy EF 30%, HTN, CAD with LAD stent 2019. One week of leg swelling, 9 lb weight
gain, sleeping in recliner. Ran out of torsemide 10 days ago.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
12/11 1027
36.7
94
22
158/94
93
RA
nl
12/11 1045
36.7
92
20
154/90
97
2 L NC
nl
12/11 1400
36.6
86
18
142/84
97
2 L NC
nl
12/11 2000
36.7
82
18
134/80
96
1 L NC
ek
12/12 0800
36.6
78
16
128/76
96
RA
ek
12/13 0800
36.6
74
16
122/72
97
RA
ek
12/14 0800
36.7
72
16
118/70
97
RA
ek
Speaks in full sentences, no accessory muscle use. JVP 13, bibasilar crackles, 2+ edema to knees. CXR vascular
congestion, small effusions. BNP 2,140 (baseline near 400). hs-troponin 31, 33. No ABG sent. 2 L NC placed for
comfort. Furosemide 80 mg IV at 11:05, out 1.1 L by 14:00.
Impression: CHF exacerbation, hypoxic respiratory failure.
History and Physical
Hospital Medicine · 12/11/2025 14:30
1. Acute on chronic systolic heart failure, EF 30%, off diuretic. Furosemide 80 IV BID, daily weights, strict I/O.
2. Acute hypoxic respiratory failure due to #1. O2 to keep sats above 92.
3. AKI, creatinine 1.9 from 1.2 last month, cardiorenal. Follow with diuresis.
4. Hypertension. Continue carvedilol, hold sacubitril/valsartan until creatinine better.
5. CAD, stent 2019, aspirin and statin. No ACS.
Laboratory Summary
WRMC Laboratory
Test
11/06 clinic
12/11
12/12
12/13
12/14
Ref
WBC
7.1
7.9
7.4
7.0
6.9
4.0–11.0
Hgb
13.6
13.1
13.3
13.5
13.6
13.5–17.5
Creatinine
1.2
1.9
1.6
1.3
1.2
0.7–1.3
BUN
20
39
34
27
23
7–20
eGFR
67
39
48
61
67
>60
Na
139
136
137
139
139
136–145
K
4.4
4.6
4.0
3.9
4.1
3.5–5.1
BNP
402
2,140
—
—
690
<100
WR-09
Claim 2512293303266 · 64 M · Adm 12/11/2025

--- page 2 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0028
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Test
11/06 clinic
12/11
12/12
12/13
12/14
Ref
hs-Troponin
—
31 / 33
—
—
—
<20
Progress Notes
Hospital Medicine
12/12. Net −3.1 L. Off oxygen this AM. Cr 1.6. Acute on chronic systolic HF improving. Acute resp failure resolved.
12/13. Net −5.4 L. Weight down 4.8 kg. Cr 1.3. AKI resolving. Change to oral torsemide 40.
12/14. Euvolemic. Cr 1.2. Restart sacubitril/valsartan low dose. Home with home health for HF monitoring.
Echocardiogram
12/12/2025
LVEF 28–32%. Anterior and apical akinesis, unchanged from 2024. LA moderately enlarged. Mild-moderate functional
MR. RVSP 46 mmHg. No thrombus with contrast.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
12/11 1500
Day
To 3 South. Walked bed to bathroom, no distress. Urinal at bedside. On 2 L, sats 97–98, turned to 1 L at supper.
12/11 1930
Night
Sleeping at 30 degrees. Sats 96 on 1 L.
12/12 0730
Day
Oxygen off 0745, 96 on room air and 94 walking. Edema to mid-shin.
12/13 0730
Day
IV diuretic this morning, pill this evening. Teaching on salt, daily weight, refills. Pharmacy to mail torsemide.
12/14 0730
Day
Weight 93.1. Scale given. Home 1330 with wife.
MAR extract
Pharmacy / Nursing
Start
Medication
Dose / route / freq
Given
12/11 1105
Furosemide
80 mg IV BID
12/11 x2, 12/12 x2, 12/13 x1
12/13 1800
Torsemide
40 mg PO daily
12/13, 12/14
12/11 2100
Carvedilol
12.5 mg PO BID
12/11–12/14
12/11 1700
Aspirin
81 mg PO daily
12/11–12/14
12/11 2100
Atorvastatin
80 mg PO nightly
12/11–12/13
12/14 0900
Sacubitril/valsartan
24/26 mg PO BID
12/14
12/12 0900
Potassium chloride
20 mEq PO daily
12/12, 12/13
12/11 2100
Enoxaparin
40 mg SC daily
12/11–12/13
WR-09
Claim 2512293303266 · 64 M · Adm 12/11/2025

--- page 3 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0029
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Intake / Output and Weights
12/11–12/14/2025
Date
Weight (kg)
Intake (mL)
Output (mL)
Net (mL)
IV/PO diuretic
12/11
98.4
620
2,150
−1,530
furosemide 80 mg IV
x2
12/12
96.2
1,180
2,750
−1,570
furosemide 80 mg IV
x2
12/13
93.6
1,240
3,540
−2,300
furosemide 80 mg IV
x1, torsemide 40 mg
PO
12/14
93.1
480
900
−420
torsemide 40 mg PO
Discharge Summary
Hospital Medicine · 12/14/2025
Diagnoses: Acute on chronic systolic heart failure. Hypertension. Acute hypoxic respiratory failure. AKI, resolved.
CAD with prior stent. Hyperlipidemia.
Course: Diuresed 5.8 L. Oxygen for less than a day. Creatinine back to baseline with decongestion.
Disposition: Home with home health, first visit 12/15. Torsemide 40 daily. HF clinic 7 days.
WR-09
Claim 2512293303266 · 64 M · Adm 12/11/2025

--- page 4 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0030
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-10
Payer claim no.
2601063303349
Patient type
Inpatient
Age / sex
44 / M
Total charges
$438,212.35
Admit date
12/04/2025
Discharge date
12/17/2025
Length of stay
13 days
Discharge status
Home health (06)
Documents in release
10
Release ID
ROI-303349-10
Emergency Department Note
12/04/2025 20:35
44 y/o M with 4 days of left lower molar pain, 1 day of neck swelling, drooling, muffled voice. Cannot lie flat. T2DM,
poorly controlled. Smoker.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
12/04 2038
39.0
118
24
148/86
96
RA
hs
12/04 2110
38.9
122
26
150/88
95
RA
hs
12/04 2145
38.6
110
16 (vent)
126/72
99
ETT FiO2 50%
hs
12/04 2300
38.4
104
16 (vent)
118/70
99
ETT FiO2 40%
hs
Trismus 1.5 cm. Floor of mouth raised and woody, tongue pushed up. Bilateral submandibular induration, no crepitus.
No stridor at rest. ENT, oral surgery and anesthesia at bedside.
21:42 awake fiberoptic nasal intubation by anesthesia for threatened airway, 7.0 tube. Placed on vent. CT neck with
contrast: multiloculated abscess in both submandibular and sublingual spaces, tooth #18 periapical lucency, airway
narrowed to 4 mm above tube, mediastinum clear.
Ampicillin-sulbactam 3 g, dexamethasone 10 mg. To OR.
History and Physical
ENT / Head and Neck Surgery · 12/04/2025 22:30
Ludwig's angina with bilateral submandibular/sublingual abscess, odontogenic, tooth #18 caries. Airway secured before
he lost it. Emergency incision and drainage now, oral surgery to extract when swelling allows.
T2DM with hyperglycemia, glucose 342, A1c 11.2. Insulin infusion. Tobacco.
Does not look septic beyond fever and tachycardia: lactate 1.2, BP normal, mentation normal.
WR-10
Claim 2601063303349 · 44 M · Adm 12/04/2025

--- page 5 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0031
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Operative Report 1
ENT · 12/04/2025 23:35
PROCEDURE: Incision and drainage of deep neck abscess, bilateral submandibular and sublingual
spaces, with drains.
ANESTHESIA: General via existing nasal tube. EBL: 60 mL.
DETAILS: 5 cm transverse incision two fingerbreadths below the mandible each side. Through
platysma, submandibular capsule opened, mylohyoid split, about 35 mL of foul pus. Loculations
broken bluntly. Cultures sent. Copious irrigation. Two 1/2-inch Penrose drains each side
brought out through the wounds. Nasal tube left in place. To MICU on ventilator.
Ventilator Flowsheet
Respiratory Care
Date/time
Mode
Vt
Rate
PEEP
FiO2/O2
SpO2
RT comment
12/04 2142
AC/VC
480
16
5
50%
99
7.0 nasal ETT 27 @ naris, ETCO2 +. Vent on.
12/05 0125
AC/VC
480
16
5
40%
99
Back from OR on vent
12/05 0400
AC/VC
480
14
5
40%
99
 
12/05 0800
AC/VC
480
14
5
35%
98
Tongue still very swollen, no cuff leak
12/05 1200
AC/VC
480
14
5
35%
98
 
12/05 1600
AC/VC
480
14
5
30%
98
 
12/05 2000
AC/VC
480
14
5
30%
98
 
12/06 0000
AC/VC
480
14
5
30%
97
 
12/06 0400
AC/VC
480
14
5
30%
97
Increased secretions, tan
12/06 0800
AC/VC
480
16
8
50%
93
New RLL opacity per team
12/06 1200
AC/VC
480
16
8
45%
95
 
12/06 1600
AC/VC
480
16
8
45%
95
No cuff leak
12/06 2000
AC/VC
480
16
8
40%
95
 
12/07 0000
AC/VC
480
16
8
40%
96
 
12/07 0400
PSV 12/8
—
18
8
40%
96
 
12/07 0800
PSV 10/5
—
18
5
40%
96
Small cuff leak present
12/07 1200
PSV 10/5
—
18
5
35%
96
 
12/07 1600
PSV 10/5
—
20
5
35%
96
Agitated, mitts on
12/07 1805
Off vent
—
24
—
40% face
tent
94
PT SELF-EXTUBATED. ENT called. Soft stridor, talking.
12/07 2000
—
—
24
—
HFNC 40 L
40%
95
Racemic epi x1
12/07 2200
—
—
28
—
HFNC 50 L
50%
93
Stridor louder, 2nd racemic epi
12/07 2250
—
—
32
—
HFNC 50 L
70%
91
To OR with ENT and anesthesia, breathing on his own
12/07 2331
AC/VC
480
16
8
50%
97
8.0 cuffed trach placed awake in OR. Vent on.
12/08 0400
AC/VC
480
14
5
40%
97
 
12/08 0800
AC/VC
480
14
5
40%
97
 
12/08 1600
PSV 12/5
—
16
5
35%
97
 
12/09 0000
AC/VC
480
12
5
35%
97
Rested overnight
12/09 0800
PSV 10/5
—
16
5
30%
97
 
12/09 1600
PSV 8/5
—
16
5
30%
97
 
12/10 0000
PSV 8/5
—
15
5
30%
98
 
12/10 0815
Trach collar
—
18
—
35% ATC
97
Off vent to trach collar. Tolerated.
12/10 2000
Trach collar
—
18
—
30% ATC
97
Overnight on collar
WR-10
Claim 2601063303349 · 44 M · Adm 12/04/2025

--- page 6 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0032
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Date/time
Mode
Vt
Rate
PEEP
FiO2/O2
SpO2
RT comment
12/11 0800
Trach collar
—
16
—
28% ATC
98
Vent removed from room
Operative Report 2
ENT · 12/07/2025 23:05
PREOP DX: Upper airway obstruction after self-extubation, Ludwig's angina. PROCEDURE: Awake
open tracheostomy.
ANESTHESIA: Local with light sedation. EBL: 15 mL.
DETAILS: Semi-upright. 1% lidocaine with epinephrine. Vertical midline skin incision, straps
parted, isthmus divided with cautery. Window made at tracheal rings 2–3, Bjork flap. 8.0 cuffed
tracheostomy tube placed under direct vision, ETCO2 confirmed. Secured with sutures and ties.
Placed on ventilator at 23:31. Drains advanced 2 cm.
Progress Notes
Critical Care / ENT
12/05. Intubated for airway protection. Floor of mouth still tense. Gram stain GPC, GNR. Continue amp-sulbactam.
12/06. Overnight vomited around the OG tube, now FiO2 50%, new RLL infiltrate, T 38.9. Aspiration pneumonia.
Broaden to pip-tazo. Not present yesterday, film clear 12/04 and 12/05.
12/07 18:30. Pulled his own tube at 18:05. Swelling much less. Try high flow, heliox if needed, trach set at bedside.
12/08. Progressive stridor last night, awake trach by ENT. Comfortable. FiO2 40%.
12/10. Trach collar since this morning. Pneumonia improving.
12/12. Tooth #18 and #19 extracted at bedside by oral surgery. Drains out. Floor.
12/15. Downsized to 6.0 cuffless. Speaking valve. Teaching with wife.
12/17. Home with trach supplies, home health RN.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
12/05 0200
Night
Back from OR. Drains x4, foul pink output. RASS −2. Nose tube taped, no pressure mark.
12/05 0730
Day
Insulin drip. Neck dressings changed q4h. Family updated by ENT.
12/06 0500
Night
Vomited, brown, mouth suctioned. Coarse on right after. Team told.
12/06 0730
Day
X-ray, new antibiotics. T 38.9.
12/07 0730
Day
More awake, writes. Keeps reaching for tube, mitts on.
12/07 1930
Night
Pulled tube at 1805 before shift change. Noisy breathing by 2200, upright, went to OR 2255. Back 2350 with trach
on vent, calmer.
12/08 0730
Day
Trach sutures in. Writes on tablet. Tube feeds restarted.
12/10 0730
Day
Off vent to collar this morning, comfortable. Chair 2 h.
12/12 0730
Day
Teeth out at bedside. To 5 West in afternoon.
12/14 0730
Day
Wife suctioned trach with help x2.
12/16 0730
Day
Wife independent with suction and inner cannula. Equipment at home.
12/17 0730
Day
Out 1310. Suction machine, spare trach tubes, humidifier.
WR-10
Claim 2601063303349 · 44 M · Adm 12/04/2025

--- page 7 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0033
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
MAR extract
Pharmacy / Nursing
Start
Medication
Dose / route / freq
Given
12/04 2115
Ampicillin-sulbactam
3 g IV q6h
12/04–12/06
12/04 2115
Dexamethasone
10 mg IV, then 4 mg q8h
12/04–12/06
12/04 2150
Propofol
10–40 mcg/kg/min
12/04–12/07, 12/07–12/08
12/04 2230
Insulin regular infusion
per protocol
12/04–12/06
12/06 0900
Piperacillin-tazobactam
4.5 g IV q8h
12/06–12/13
12/07 1915
Racemic epinephrine
0.5 mL neb
12/07 x2
12/06 2100
Insulin glargine
22 u, later 30 u SC nightly
12/06–12/16
12/13 1800
Amoxicillin-clavulanate
875 mg PO BID
12/13–12/17
12/05 0900
Enoxaparin
40 mg SC daily
12/05–12/16
12/05 0900
Chlorhexidine
15 mL oral BID
12/05–12/16
Laboratory Summary
WRMC Laboratory
Test
12/04
12/05
12/06
12/07
12/09
12/12
12/16
Ref
WBC
18.9
17.2
19.6
16.0
12.1
9.9
8.1
4.0–11.0
Hgb
14.0
13.1
12.8
12.6
12.4
12.5
12.9
13.5–17.5
Creatinine
1.0
0.9
0.9
0.8
0.8
0.8
0.9
0.7–1.3
Na
136
138
139
140
140
139
139
136–145
K
4.1
4.0
3.9
3.9
4.0
4.1
4.2
3.5–5.1
Glucose
342
212
188
176
164
158
149
70–99
Lactate
1.2
1.0
—
—
—
—
—
0.5–2.0
Abscess cx 12/04: Streptococcus anginosus group, Prevotella. Blood cx 12/04 x2: no growth. Tracheal aspirate 12/06:
mixed oral flora.
Discharge Summary
ENT · 12/17/2025
Principal diagnosis: Ludwig's angina with bilateral submandibular and sublingual abscess, odontogenic.
Other: Aspiration pneumonia (hospital day 3). T2DM with hyperglycemia. Dental caries. Tobacco use.
Procedures: I&D neck 12/04. Tracheostomy 12/07. Mechanical ventilation 12/04–12/10. Extractions 12/12.
Disposition: Home with home health. ENT 1 week for decannulation plan. Amox-clav 10 days.
WR-10
Claim 2601063303349 · 44 M · Adm 12/04/2025

--- page 8 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0034
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-11
Payer claim no.
2601303304761
Patient type
Inpatient
Age / sex
60 / M
Total charges
$52,768.15
Admit date
01/05/2026
Discharge date
01/12/2026
Length of stay
7 days
Discharge status
Home (01)
Documents in release
8
Release ID
ROI-304761-11
Emergency Department Note
01/05/2026 17:40
60 y/o M, 4 days productive cough, thick green sputum, fever, worse dyspnea today. Daily drinker, about a pint of
vodka. T2DM on metformin. Admitted here 11/18–11/24 for a GI bleed and had IV ceftriaxone then.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
01/05 1742
39.1
116
32
128/74
83
RA
aw
01/05 1800
39.0
112
30
126/72
92
HFNC 40 L 60% aw
01/05 2200
38.4
104
26
122/70
94
HFNC 40 L 50% aw
01/06 0800
38.1
98
24
120/70
94
HFNC 35 L 45% yr
01/07 0800
37.6
90
22
124/74
95
HFNC 30 L 35% yr
01/08 0800
37.2
84
20
126/74
95
4 L NC
yr
01/09 0800
37.0
80
18
128/76
95
2 L NC
yr
01/11 0800
36.8
76
16
130/78
96
RA
yr
ABG on RA 7.46/32/47. Using accessory muscles. CXR: dense RUL consolidation, bulging fissure. CT: RUL
consolidation with early low-density area, no effusion. Cefepime 2 g IV q8h + vancomycin. Azithromycin x1. HFNC.
History and Physical
Hospital Medicine · 01/05/2026 20:15
1. Acute hypoxic respiratory failure, PaO2 47 on room air, on high flow.
2. Pneumonia, RUL, severe. Risk for resistant and gram-negative organisms: hospitalized with IV antibiotics in the last
90 days, alcohol. Suspect Klebsiella or other gram-negative given the look of the film. Cefepime/vanc. MRSA nares.
3. Alcohol dependence, last drink this morning. CIWA. No withdrawal now.
4. T2DM. Hold metformin, sliding scale.
5. Hypokalemia 3.2, replace.
Microbiology / Laboratory
WRMC Laboratory
Test
01/05
01/06
01/07
01/08
01/10
01/12
Ref
WBC
17.9
16.8
13.2
10.8
8.9
8.0
4.0–11.0
Hgb
12.1
11.6
11.5
11.7
11.8
12.0
13.5–17.5
Platelets
148
141
150
172
233
268
150–400
Creatinine
0.9
0.8
0.8
0.7
0.8
0.8
0.7–1.3
Na
136
137
138
138
139
139
136–145
K
3.2
3.6
3.9
4.0
4.0
4.1
3.5–5.1
Lactate
1.8
1.1
—
—
—
—
0.5–2.0
Procalcitonin
9.4
—
5.1
—
0.9
—
<0.5
WR-11
Claim 2601303304761 · 60 M · Adm 01/05/2026

--- page 9 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0035
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Blood cx 01/05 x2 (drawn 18:20, after first cefepime dose): no growth 5 days. Sputum 01/06 02:00: gram stain moderate
PMN, few GNR. Culture: normal respiratory flora. MRSA nares PCR negative. Legionella and pneumococcal urine Ag
negative. Viral panel negative.
Pulmonary Consult
01/07/2026 11:20
Severe RUL pneumonia in a man who drinks, recently in hospital. Improving on cefepime. MRSA swab negative, stop
vancomycin.
Sputum grew only normal flora, but it was collected 8 h into cefepime, so that does not exclude a gram-negative. Gram
stain had few GNR. I cannot prove it. Would not narrow. Finish 7 days of anti-pseudomonal beta-lactam.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
01/05 2130
Night
To step-down on high flow. Thick green sputum. CIWA 5. Sputum cup sent 0200.
01/06 0730
Day
Prone on own for 3 h. Eating little. CIWA 4.
01/07 0730
Day
Less winded. Vanc stopped. Flow down twice.
01/08 0730
Day
Nasal cannula since early morning. CIWA 1, checks stopped.
01/10 0730
Day
Off oxygen sitting. Walked hall.
01/11 0730
Day
Counselor here 1 h. Last IV dose 2200.
01/12 0730
Day
Discharge papers reviewed. Brother picked him up 1150.
Progress Notes
Hospital Medicine
01/06. HFNC 45%. Febrile. CIWA 4. Continue cefepime/vanc.
01/07. Better. Vanc stopped per pulm. Pneumonia, organism not yet identified.
01/08. To 4 L. Off high flow at 06:30.
01/10. Room air at rest, 91% walking. Day 6 cefepime.
01/11. Last dose cefepime tonight. Addiction counselor saw him, interested in naltrexone.
01/12. Home.
MAR extract
01/05–01/12/2026
Start
Medication
Dose / route / freq
Given
01/05 1755
Cefepime
2 g IV q8h
01/05 1755 to 01/11 2200
01/05 1815
Vancomycin
1,500 mg load, then 1 g q12h
stopped 01/07 1130
01/05 1830
Azithromycin
500 mg IV once
01/05
01/05 2100
Thiamine
200 mg IV daily x3, then PO
01/05–01/12
01/05 2100
Folic acid
1 mg PO daily
01/05–01/12
01/05 2115
Potassium chloride
40 mEq PO x2
01/05, 01/06
01/05 2200
Enoxaparin
40 mg SC daily
01/05–01/11
01/06 0800
Insulin lispro
sliding scale
2–4 u most meals
WR-11
Claim 2601303304761 · 60 M · Adm 01/05/2026

--- page 10 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0036
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Discharge Summary
Hospital Medicine · 01/12/2026
Diagnoses at discharge: 1. Probable gram-negative pneumonia, right upper lobe, cultures negative after antibiotics,
treated with 7 days of cefepime. 2. Acute hypoxic respiratory failure, resolved. 3. Alcohol dependence. 4. T2DM. 5.
Hypokalemia.
Course: High-flow oxygen for 2.5 days, then weaned. Pulmonary advised completing gram-negative coverage.
Disposition: Home. CXR 6 weeks. Naltrexone started.
WR-11
Claim 2601303304761 · 60 M · Adm 01/05/2026

--- page 11 of 13 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0037

… (the rest is in the original file)
```

## WRMC\_records\_part4.pdf

[Open the file](inputs/WRMC_records_part4.pdf) · PDF, 131 KB

```
--- page 1 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0040
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-13
Payer claim no.
2512243303201
Patient type
Inpatient
Age / sex
63 / M
Total charges
$131,508.90
Admit date
12/01/2025
Discharge date
12/09/2025
Length of stay
8 days
Discharge status
Home (01)
Documents in release
9
Release ID
ROI-303201-13
Pre-op History and Physical
Colorectal Surgery · 12/01/2025 06:20
63 y/o M, sigmoid adenocarcinoma found on colonoscopy for bleeding. Staging CT: no distant disease. CEA 3.8. For
laparoscopic sigmoid resection.
PMH emphysema on CT, 40 pack-years and still smoking half a pack. No home oxygen. FEV1 61% predicted. HTN.
SpO2 94% RA at clinic.
ASA 3. Plan extubation in OR.
Operative Report
Colorectal Surgery · 12/01/2025
PREOP DX: Adenocarcinoma of sigmoid colon. POSTOP DX: Same.
PROCEDURE: Laparoscopic resection of sigmoid colon with stapled colorectal anastomosis.
ANESTHESIA: General, TAP blocks. EBL: 120 mL. IV FLUID: 2,900 mL.
DETAILS: Pneumoperitoneum, four ports. No peritoneal or liver disease. Medial to lateral
mobilization, left ureter seen and kept safe. IMA taken high with stapler. Splenic flexure
mobilized. Upper rectum divided with stapler. Whole sigmoid removed through a 5 cm Pfannenstiel
with wound protector. 29 mm EEA, two intact donuts, air leak test negative. Closed. Extubated
in OR at 14:52 with SpO2 95% on 6 L mask.
PACU Record
12/01/2025
Time
SpO2
O2
RR
Event
1500
94
6 L mask
20
Arrived, sleepy, TOF 4/4 with sustamadex given
1520
90
10 L mask
28
Wheezing both sides, albuterol-ipratropium neb
1535
84
NRB 15 L
36
Accessory muscles, anesthesia called
1540
86
BiPAP 12/6 80%
36
ABG 7.27 / 56 / 54
1556
82
BiPAP 12/6 100%
38
Tiring. Decision to reintubate
1602
97
ETT, vent 60%
16
Reintubated by anesthesia, grade 1 view. CXR: bibasilar atelectasis, mild edema
1640
97
Vent 50%
16
To SICU
WR-13
Claim 2512243303201 · 63 M · Adm 12/01/2025

--- page 2 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0041
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
SICU Note
Critical Care · 12/01/2025 17:30
Asked to take over ventilator care after reintubation in PACU.
Acute postoperative hypoxic and hypercapnic respiratory failure 1 h after extubation: SpO2 82–84% on NRB/BiPAP,
PaO2 54. Emphysema, atelectasis, about 3 L fluid in OR. Furosemide 20 mg, nebs, PEEP 8, recruit. Hope to extubate in
the morning.
12/02 10:50. P/F 290 on 35%. SBT passed. Extubated 10:40 to 3 L NC. Out of SICU tomorrow if steady.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
12/01 1650
Day
To SICU on vent. Propofol. Wheeze both bases. Four port sites and low incision dry.
12/01 1930
Night
Fluid off 1.4 L after furosemide. FiO2 down to 35% by 0500.
12/02 0730
Day
Breathing trial 0955, tube out 1040. Hoarse. Chair in afternoon.
12/03 0730
Day
To 4 East. Walked x2. Clears.
12/04 0730
Day
Belly tight, threw up 600. NG placed 1430.
12/05 0730
Day
NG green. CT. Walks with pole.
12/07 0730
Day
Passed gas and stool. NG out. Room air.
12/09 0730
Day
Ate breakfast. Staples dry. Home 1115.
MAR extract
Pharmacy / Nursing
Start
Medication
Dose / route / freq
Given
12/01 0730
Ertapenem
1 g IV preop
12/01
12/01 1520
Albuterol-ipratropium
neb q4h, then prn
12/01–12/05
12/01 1605
Propofol
10–30 mcg/kg/min
12/01–12/02
12/01 1700
Furosemide
20 mg IV once
12/01
12/02 0900
Enoxaparin
40 mg SC daily
12/02–12/09
12/02 0900
Nicotine patch
14 mg TD daily
12/02–12/09
12/04 1500
D5 1/2NS + 20 KCl
100 mL/h
12/04–12/07
12/03 0900
Amlodipine
5 mg PO daily
12/03, 12/08, 12/09
12/02 1200
Acetaminophen
1 g IV/PO q8h
12/02–12/09
Progress Notes
Colorectal Surgery
12/02. POD1. Extubated this morning. Abd soft. Sips.
12/03. POD2. On 2 L. Floor. Clears.
12/04. POD3. Distended, vomited 600 mL. KUB dilated small and large bowel. Postoperative ileus. NGT, NPO, IVF.
12/05. POD4. NG 1,100 mL/24 h. No fever, WBC 9. CT: ileus, no leak.
12/07. POD6. Flatus, BM. NG out. Clears. Room air.
12/08. POD7. Regular diet. Path: pT2 N0 (0/19), margins clear.
12/09. POD8. Home.
WR-13
Claim 2512243303201 · 63 M · Adm 12/01/2025

--- page 3 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0042
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Laboratory Summary
WRMC Laboratory
Test
11/24 preop
12/01 1640
12/02
12/04
12/05
12/08
Ref
WBC
7.6
12.2
11.8
9.9
9.0
7.8
4.0–11.0
Hgb
13.9
12.8
12.4
12.3
12.2
12.6
13.5–17.5
Creatinine
0.9
1.0
0.9
1.0
1.0
0.9
0.7–1.3
Na
140
139
138
138
139
139
136–145
K
4.2
4.0
3.8
3.7
4.0
4.1
3.5–5.1
ABG pH/CO2/O2
—
7.36/44/131
7.41/40/102
—
—
—
—
hs-Troponin
—
11
12
—
—
—
<20
Discharge Summary
Colorectal Surgery · 12/09/2025
Diagnoses: Sigmoid colon adenocarcinoma, pT2N0, s/p laparoscopic sigmoid resection 12/1. Acute postoperative
respiratory failure, reintubated in PACU, on ventilator overnight. Postoperative ileus. Emphysema. HTN. Tobacco use.
Disposition: Home. Clinic 2 weeks. No adjuvant therapy expected. Pulmonary referral.
WR-13
Claim 2512243303201 · 63 M · Adm 12/01/2025

--- page 4 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0043
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-14
Payer claim no.
2601303304788
Patient type
Inpatient
Age / sex
55 / M
Total charges
$71,022.30
Admit date
01/06/2026
Discharge date
01/14/2026
Length of stay
8 days
Discharge status
Home health (06)
Documents in release
9
Release ID
ROI-304788-14
Emergency Department Note
01/06/2026 14:10
55 y/o M with red, painful left lower leg for 4 days, spreading despite 3 days of cephalexin from urgent care. Athlete's
foot for months. T2DM on metformin, HTN.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
01/06 1412
37.4
86
16
138/82
98
RA
eg
01/06 1900
37.2
82
16
134/80
98
RA
eg
01/07 0800
37.1
80
16
130/78
98
RA
fj
01/07 2000
37.5
88
18
128/76
97
RA
fj
01/08 0200
39.4
124
26
96/54
93
RA
fj
01/08 0330
39.6
128
28
88/50
92
2 L NC
fj
01/08 0600
38.8
114
24
102/58
95
2 L NC
ik
01/08 1600
38.0
98
20
112/64
96
1 L NC
ik
01/09 0800
37.4
86
18
120/70
97
RA
ik
01/11 0800
36.9
76
16
128/76
98
RA
fj
01/14 0800
36.8
74
16
130/78
98
RA
fj
Left leg warm, red, tender from ankle to below knee. No bullae, crepitus or pain out of proportion. Macerated toe webs.
Duplex: no DVT. XR no gas. WBC 11.6, lactate 1.1. Failed oral therapy, admit for IV cefazolin.
History and Physical
Hospital Medicine · 01/06/2026 17:50
1. Cellulitis of left lower leg, failed outpatient oral antibiotic. Cefazolin 2 g q8h, elevate, mark borders. Afebrile, HR 86,
lactate normal. No sepsis at this time.
2. Tinea pedis, likely the portal. Topical terbinafine.
3. T2DM, A1c 7.1. 4. HTN, continue lisinopril.
Rapid Response / Transfer Note
Critical Care · 01/08/2026 03:40
Called for fever 39.6, HR 128, BP 88/50, rigors. Was comfortable and afebrile all day yesterday. Leg redness past the
marked line by 3 cm.
New sepsis, onset overnight, source left leg cellulitis. Lactate 3.1, WBC 20.4. BP up with 2.5 L LR, no pressor. Cultures
x2, change to vancomycin + ceftriaxone + clindamycin. Surgery at bedside, no necrotizing infection on CT. To
step-down.
WR-14
Claim 2601303304788 · 55 M · Adm 01/06/2026

--- page 5 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0044
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Laboratory Summary
WRMC Laboratory
Test
01/06
01/07
01/08 0310
01/08 0900
01/09
01/11
01/14
Ref
WBC
11.6
10.9
20.4
18.8
13.6
8.9
7.6
4.0–11.0
Bands %
2
—
17
—
6
—
—
0–5
Hgb
14.2
13.9
13.6
12.9
12.8
13.0
13.3
13.5–17.5
Platelets
244
238
201
189
196
238
290
150–400
Creatinine
0.9
0.9
1.1
1.0
0.9
0.9
0.9
0.7–1.3
Na
138
139
136
138
139
139
140
136–145
Lactate
1.1
—
3.1
1.4
—
—
—
0.5–2.0
Glucose
161
148
212
184
150
139
132
70–99
CRP (mg/L)
88
—
241
—
196
74
22
<5
Blood cx 01/08 x2: no growth 5 days. No cultures drawn 01/06.
Progress Notes
Hospital Medicine
01/07. HD2. Leg about the same. Afebrile. Continue cefazolin. Home tomorrow on orals if borders recede.
01/08 09:30. HD3. Events noted. Sepsis due to LLE cellulitis. BP 108/62 after fluid, lactate 1.4. Continue broad
antibiotics.
01/09. HD4. Afebrile. Redness receding. Stop clindamycin tomorrow.
01/11. HD6. Culture negative. Ceftriaxone alone. Floor.
01/13. HD8. Much better. Home health for leg wraps arranged.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
01/06 1830
Night
Borders marked in pen. Leg on 2 pillows. Pain 4/10.
01/07 0730
Day
Redness at the line. Eating, walking to bathroom. Wants to go home.
01/07 1930
Night
Fine at 2200. 0200 shaking chills, T 39.4, BP low. Called team, then rapid response.
01/08 0730
Day
In step-down. 2.5 L in overnight. BP holding. Leg redder above the line. Blood sugar 212.
01/09 0730
Day
Cooler, less red. Up in chair.
01/11 0730
Day
To 5 North. Redness back inside line. Skin peeling.
01/13 0730
Day
Wrap teaching. Toe webs dry.
01/14 0730
Day
Home 1100. Home health called for tomorrow.
WR-14
Claim 2601303304788 · 55 M · Adm 01/06/2026

--- page 6 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0045
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
MAR extract
Pharmacy / Nursing
Start
Medication
Dose / route / freq
Given
01/06 1630
Cefazolin
2 g IV q8h
01/06–01/08
01/08 0320
Lactated Ringer's
2.5 L bolus
01/08
01/08 0335
Vancomycin
2 g load, then 1.25 g q12h
01/08–01/11
01/08 0340
Ceftriaxone
2 g IV daily
01/08–01/13
01/08 0350
Clindamycin
900 mg IV q8h
01/08–01/10
01/14 0900
Cefadroxil
1 g PO BID
01/14
01/06 2100
Terbinafine 1% cream
topical BID
01/06–01/14
01/06 2100
Enoxaparin
40 mg SC daily
01/06–01/13
01/07 0800
Insulin lispro
sliding scale
0–4 u meals
01/07 0900
Lisinopril
20 mg PO daily
01/07, 01/10–01/14
CT Left Lower Extremity
01/08/2026 04:55
Diffuse subcutaneous edema and skin thickening, ankle to proximal calf. No gas, no fascial fluid, no abscess.
Impression: cellulitis without CT evidence of necrotizing infection.
Discharge Summary
Hospital Medicine · 01/14/2026
Diagnoses: 1. Sepsis due to left lower extremity cellulitis. 2. Cellulitis, left leg, failed outpatient antibiotics. 3. Tinea
pedis. 4. T2DM. 5. HTN.
Course: Admitted for IV antibiotics. Stay complicated by fever, hypotension and lactate 3.1 treated with fluids and
broader antibiotics in step-down. Good recovery.
Disposition: Home with home health. Cefadroxil through 1/20. Terbinafine cream 4 weeks.
WR-14
Claim 2601303304788 · 55 M · Adm 01/06/2026

--- page 7 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0046
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-15
Payer claim no.
2512053302760
Patient type
Inpatient
Age / sex
61 / F
Total charges
$41,388.20
Admit date
11/12/2025
Discharge date
11/15/2025
Length of stay
3 days
Discharge status
Home health (06)
Documents in release
11
Release ID
ROI-302760-15
Emergency Department Note
11/12/2025 11:30
61 y/o F with right upper lobe lung adenocarcinoma diagnosed 10/21 (EBUS biopsy), not yet on treatment, 10 days of
worsening morning headache, nausea, unsteady walking. Former smoker. HTN.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
11/12 1134
36.8
84
16
148/86
96
RA
om
11/12 2000
36.7
78
16
138/80
96
RA
om
11/13 0800
36.7
76
16
134/78
97
RA
om
11/14 0800
36.8
74
16
136/80
97
RA
xe
11/15 0800
36.7
72
16
132/76
97
RA
xe
Neuro: alert, oriented x4, CN intact, strength 5/5, wide-based gait, no drift. CT head: at least two mass lesions with
surrounding edema. Dexamethasone 10 mg IV. Neurosurgery and oncology called.
MRI Brain with/without contrast
11/12/2025 16:40
Four enhancing lesions: right cerebellar 2.1 cm, left frontal 1.7 cm, right parietal 1.2 cm, left occipital 0.8 cm. Moderate
vasogenic edema, greatest around the cerebellar and left frontal lesions. Fourth ventricle patent. No midline shift, no
herniation, no hydrocephalus, no hemorrhage.
Impression: Multiple brain metastases with vasogenic edema.
History and Physical
Hospital Medicine · 11/12/2025 17:30
1. Brain metastases, new, from lung primary. Admit for steroids and urgent radiation oncology input.
2. Cerebral edema, symptomatic. Dexamethasone 4 mg IV q6h, PPI, neuro checks q4h, head of bed up.
3. Lung adenocarcinoma RUL. No respiratory symptoms, no treatment for it this stay. Oncology to plan systemic
therapy as outpatient, molecular panel pending.
4. HTN, continue losartan.
WR-15
Claim 2512053302760 · 61 F · Adm 11/12/2025

--- page 8 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0047
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Neurosurgery Consult
11/12/2025 18:45
Four lesions, good functional status, no mass effect needing decompression. No surgery. Agree with steroids. Radiation.
Radiation Oncology Consult / Treatment Note
11/13–11/14/2025
11/13. Reviewed MRI. Multiple intracranial metastases including 2.1 cm posterior fossa lesion. Whole brain with
hippocampal avoidance, 30 Gy in 10 fractions, memantine. CT simulation and mask done today.
11/14. Fraction 1 of 10, 3 Gy, whole brain, 6 MV photons. Tolerated. Continue as outpatient from 11/17.
Oncology Note
11/13/2025
Stage IV lung adenocarcinoma by brain lesions. NGS pending, about 10 days. Nothing systemic now. See in clinic
11/24.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
11/12 1830
Night
Headache 7/10, 4/10 after steroid. Bed alarm, walks wide. Neuro checks unchanged.
11/13 0730
Day
Headache 2/10. To simulation 1300, mask made. Sugar 168.
11/13 1930
Night
Hard to sleep on steroid. Neuro checks unchanged.
11/14 0730
Day
First treatment 1015, no nausea. Walked with cane.
11/15 0730
Day
Pill steroids with taper sheet. Knows to call for worse headache or vomiting. Home 1240.
MAR extract
Pharmacy / Nursing
Start
Medication
Dose / route / freq
Given
11/12 1215
Dexamethasone
10 mg IV once
11/12
11/12 1800
Dexamethasone
4 mg IV q6h, then 4 mg PO BID
11/12–11/15
11/12 1800
Pantoprazole
40 mg PO daily
11/12–11/15
11/14 0900
Memantine
5 mg PO daily
11/14, 11/15
11/12 2100
Losartan
50 mg PO daily
11/12–11/15
11/12 1400
Ondansetron
4 mg IV q6h prn
11/12 x2
11/12 2100
Acetaminophen
650 mg PO q6h prn
11/12 x2, 11/13 x1
11/13 0900
Enoxaparin
40 mg SC daily
11/13, 11/14
WR-15
Claim 2512053302760 · 61 F · Adm 11/12/2025

--- page 9 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0048
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Progress Notes
Hospital Medicine
11/13. Headache much better on dexamethasone. Nausea gone. Glucose 168. Cerebral edema responding.
11/14. Gait steadier with PT, cane. First radiation today.
11/15. Home with home health PT. Dexamethasone 4 mg BID, taper by rad onc.
Laboratory Summary
WRMC Laboratory
Test
11/12
11/13
11/15
Ref
WBC
8.2
11.9
12.8
4.0–11.0
Hgb
12.8
12.6
12.7
12.0–16.0
Platelets
288
291
304
150–400
Creatinine
0.8
0.7
0.8
0.5–1.1
Na
138
138
139
136–145
K
3.9
4.0
4.2
3.5–5.1
Glucose
104
168
156
70–99
Discharge Summary
Hospital Medicine · 11/15/2025
Diagnoses: Metastatic lung adenocarcinoma, RUL primary, with multiple brain metastases and cerebral edema. HTN.
Course: Admitted with headache and gait trouble from brain metastases. Treated with dexamethasone and started whole
brain radiation. No therapy directed at the lung.
Disposition: Home with home health. Radiation 11/17 to 11/28. Oncology 11/24.
WR-15
Claim 2512053302760 · 61 F · Adm 11/12/2025

--- page 10 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0049
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Encounter face sheet: WR-16
Payer claim no.
2602063304912
Patient type
Inpatient
Age / sex
64 / F
Total charges
$27,915.45
Admit date
01/20/2026
Discharge date
01/22/2026
Length of stay
2 days
Discharge status
Home (01)
Documents in release
8
Release ID
ROI-304912-16
Emergency Department Note
01/20/2026 08:15
64 y/o F, palpitations and lightheadedness since 05:00, some chest tightness with it. Known paroxysmal AF, stopped
apixaban and metoprolol on her own in December. HTN, hyperlipidemia.
Date/time
T (°C)
HR
RR
BP
SpO2
O2 device
Initials
01/20 0818
36.8
158 irreg
20
108/68
96
RA
ub
01/20 0900
36.8
142 irreg
20
112/70
97
RA
ub
01/20 1200
36.7
104 irreg
18
118/72
97
RA
ub
01/20 1600
36.7
74
16
124/74
98
RA
ub
01/21 0800
36.6
68
16
128/76
98
RA
ql
01/22 0800
36.6
66
16
126/74
98
RA
ql
ECG: AF with RVR 158, 1 mm lateral ST depression. hs-troponin 14, then 88. Diltiazem 20 mg IV then infusion 10
mg/h. Aspirin 324, heparin drip. K 3.3.
ED dx: AF with RVR. NSTEMI.
History and Physical
Hospital Medicine · 01/20/2026 11:10
1. AF with rapid ventricular response, paroxysmal, off her medications. Diltiazem infusion, restart metoprolol.
2. Elevated troponin, NSTEMI. Heparin for now. Cardiology to advise.
3. HTN. 4. Hyperlipidemia. 5. Hypokalemia, replace, Mg 1.9.
Cardiology Consult
01/20/2026 14:30
AF with RVR 158 for several hours, chest tightness during it, gone now that rate is 90s. Troponin 14, 88, 212. Lateral ST
depression resolved with rate control. Coronary CT 2024: mild nonobstructive plaque.
Impression: Type 2 myocardial infarction, supply-demand mismatch from AF with rapid rates. This is not plaque
rupture. Stop heparin drip, no cath. Start apixaban. Metoprolol. Echo.
01/21. Converted to sinus at 15:40 yesterday. Troponin peaked 212, now 140. Echo EF 60, no wall motion abnormality,
LA mildly large. Ready for home tomorrow after one more day of telemetry on metoprolol.
WR-16
Claim 2602063304912 · 64 F · Adm 01/20/2026

--- page 11 of 12 ---
WATEREE REGIONAL MEDICAL CENTER
1400 Wateree Landing Rd, Camden, SC 29020 · Health Information Management
WRMC-0050
Released to Broad River Mutual for DRG validation. Provider names and member identifiers masked by release portal.
Nursing Shift Notes
Nursing
Date/time
Shift
Note
01/20 1015
Day
To telemetry. Rate 120s–130s. Tightness 2/10, gone by 1200.
01/20 1545
Day
Monitor shows sinus at 1540. Drip off 1710. Heparin already stopped.
01/20 1930
Night
Sinus 60s–70s. Slept.
01/21 0730
Day
Echo done. Says she stopped pills because of cost. Pharmacy found copay card.
01/22 0730
Day
Sinus all night. Teaching on blood thinner. Out 1050.
Laboratory Summary
WRMC Laboratory
Test
01/20 0825
01/20 1030
01/20 1400
01/21 0500
01/22
Ref
hs-Troponin (ng/L)
14
88
212
140
—
<14
WBC
7.8
—
—
7.1
6.9
4.0–11.0
Hgb
13.4
—
—
13.0
13.1
12.0–16.0
Creatinine
0.8
—
—
0.8
0.8
0.5–1.1
Na
139
—
—
140
140
136–145
K
3.3
—
3.8
4.1
4.2
3.5–5.1
Mg
1.9
—
—
2.0
—
1.6–2.6
TSH
1.8
—
—
—
—
0.4–4.5
Progress Notes
Hospital Medicine
01/21. Sinus 68, off diltiazem. Agree with cardiology. No chest pain since rate control. Continue apixaban, metoprolol.
01/22. No AF overnight. Home.
MAR extract
01/20–01/22/2026
Start
Medication
Dose / route / freq
Given
01/20 0830
Diltiazem
20 mg IV, then 10 mg/h
stopped 01/20 1710
01/20 0905
Aspirin
324 mg PO once
01/20
01/20 0940
Heparin
4,000 u bolus, 12 u/kg/h
stopped 01/20 1445
01/20 1000
Potassium chloride
40 mEq PO x2
01/20

… (the rest is in the original file)
```

## grouper\_run\_as\_billed.txt

[Open the file](inputs/grouper_run_as_billed.txt) · text, 3 KB

```
BROAD RIVER MUTUAL - CLAIMS PRICING                              RUN 02/27/2026 06:14  PAGE 1
MS-DRG GROUPER V43   OPT: HAC=Y  HOSP EXEMPT=N    BATCH 2026-Q1-07   PROV 0420617 WATEREE REGIONAL MC
INPUT: CODES AND POA AS SUBMITTED ON CLAIM

REF    CLAIM NO.       PDX       DSCH    LOS MDC  DRG  WEIGHT   DRIVER              RC  TITLE
WR-01  2601093304417   A40.3     03       11 18   870  6.3520   5A1955Z             00  SEPTICEMIA OR SEVERE SEPSIS WITH MV >96 HOURS
WR-02  2511213301182   K56.51    06        4 06   388  1.5310   E43 (MCC)           00  GASTROINTESTINAL OBSTRUCTION WITH MCC
WR-03  2510103300275   S72.141A  62        5 08   480  3.0180   L89.153 (MCC)       00  HIP AND FEMUR PROCEDURES EXCEPT MAJOR JOINT WITH MCC
WR-04  2511283302390   A41.51    03        4 18   871  1.9210   R65.20 (MCC)        00  SEPTICEMIA OR SEVERE SEPSIS WITHOUT MV >96 HOURS WITH MCC
WR-05  2512053302771   O34.211   01        3 14   788  0.8520   -                   00  CESAREAN SECTION WITHOUT STERILIZATION WITHOUT CC/MCC
WR-06  2512123302905   J96.01    01        3 04   208  2.4820   5A1945Z             00  RESPIRATORY SYSTEM DIAGNOSIS WITH VENTILATOR SUPPORT <=96 HO
WR-07  2510243300614   M17.11    06        5 08   469  3.1240   I26.99 (MCC)        00  MAJOR HIP AND KNEE JOINT REPLACEMENT OR REATTACHMENT OF LOWE
WR-08  2512193303118   I63.512   01        3 01   063  1.6180   3E03317             00  ISCHEMIC STROKE, PRECEREBRAL OCCLUSION OR CEREBRAL INFARCTIO
WR-09  2512293303266   I11.0     06        3 05   291  1.3120   J96.01 (MCC)        00  HEART FAILURE AND SHOCK WITH MCC
WR-10  2601063303349   K12.2     06       13 PRE  004  12.3500  0B110F4             00  TRACHEOSTOMY WITH MV >96 HOURS OR PRINCIPAL DIAGNOSIS EXCEPT
WR-11  2601303304761   J15.69    01        7 04   177  1.7240   J96.01 (MCC)        00  RESPIRATORY INFECTIONS AND INFLAMMATIONS WITH MCC
WR-12  2602023304820   K80.00    01        3 07   415  2.0440   N17.9 (CC)          00  CHOLECYSTECTOMY EXCEPT BY LAPAROSCOPE WITHOUT C.D.E. WITH CC
WR-13  2512243303201   C18.7     01        8 06   329  4.8610   J95.821 (MCC)       00  MAJOR SMALL AND LARGE BOWEL PROCEDURES WITH MCC
WR-14  2601303304788   A41.9     06        8 18   872  1.0460   no MCC on claim     00  SEPTICEMIA OR SEVERE SEPSIS WITHOUT MV >96 HOURS WITHOUT MCC
WR-15  2512053302760   C34.11    06        3 04   180  1.6610   G93.6 (MCC)         00  RESPIRATORY NEOPLASMS WITH MCC
WR-16  2602063304912   I21.4     01        2 05   282  0.7430   -                   00  ACUTE MYOCARDIAL INFARCTION, DISCHARGED ALIVE WITHOUT CC/MCC

CLAIMS 16   GROUPED 16   UNGROUPABLE 0   TOTAL PRICED 463,124.51
RC 00 = GROUPED. GROUPER DOES NOT READ THE MEDICAL RECORD.
END OF REPORT
```
