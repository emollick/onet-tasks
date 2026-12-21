# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ARV-2603\_Data\_Specification\_v1.2.xlsx

[Open the file](inputs/ARV-2603_Data_Specification_v1.2.xlsx) · Excel workbook, 15 KB

**Sheet: Datasets**

| ARV-2603 Data Specification, version 1.2, 24 August 2026 |   |   |   |
|---|---|---|---|
| Prepared by: Steven Hughes, data management. Matches ClinTrak EDC build 1.2 (protocol v3.0). SAS datasets are delivered in library RAW. |   |   |   |
| Dataset | Content | Structure | Key variables |
| ENR | Enrollment and demographics | One record per dog | SITEID, ANIMALID |
| CBPI | Owner questionnaire | One record per dog per visit | SITEID, ANIMALID, VISIT |
| ORTHO | Orthopedic examination | One record per dog per visit | SITEID, ANIMALID, VISIT |
| VISIT | Visit dates | One record per dog per visit attended | SITEID, ANIMALID, VISIT |
| PE | Physical examination, vital signs, body weight | One record per dog per visit | SITEID, ANIMALID, VISIT |
| LAB | Central laboratory results | One record per dog per visit per analyte | SITEID, ANIMALID, VISIT, LBTEST |
| DISP | Tablet dispensing and return | One record per dog per dispensing period | SITEID, ANIMALID, PERIOD |
| CM | Concomitant treatments and rescue | One record per treatment | SITEID, ANIMALID, CMSEQ |
| AE | Adverse events | One record per event | SITEID, ANIMALID, AESEQ |
| DEV | Protocol deviations | One record per deviation | SITEID, ANIMALID, DVSEQ |
| EOS | End of study | One record per dog | SITEID, ANIMALID |
| POP | Population assignment (completed at masked data review) | One record per dog | SITEID, ANIMALID |
| RAND | Treatment code (released after database lock only) | One record per dog | ANIMALID |

**Sheet: Variables**

| Dataset | Variable | Label | Type | Codelist or note |
|---|---|---|---|---|
| ENR | SITEID | Site number | Char 2 | 01 to 12 |
| ENR | ANIMALID | Animal number | Char 6 | Site, hyphen, order of enrollment |
| ENR | BLOCK | Randomization block within site | Num |   |
| ENR | CONSDT | Consent date | Date |   |
| ENR | RANDDT | Randomization date | Date |   |
| ENR | DAY0DT | Date of first dose (Day 0) | Date | Blank if never dosed |
| ENR | BREED | Breed | Char 40 |   |
| ENR | SEX | Sex and neuter status | Char 2 | SEX |
| ENR | AGEY | Age at Day 0 (years) | Num 5.1 |   |
| ENR | WT0 | Body weight on Day 0 (kg) | Num 5.1 |   |
| ENR | OADUR | Duration of OA signs (months) | Num |   |
| ENR | INDEXJT | Index joint | Char 12 | JOINT |
| ENR | SUPPL | Joint supplement or joint diet continued | Char 1 | NY |
| ENR | ELIGYN | Met all entry criteria | Char 1 | NY |
| ENR | ELIGNO | Criterion not met | Char 40 |   |
| CBPI | SITEID | Site number | Char 2 | 01 to 12 |
| CBPI | ANIMALID | Animal number | Char 6 | Site, hyphen, order of enrollment |
| CBPI | VISIT | Visit | Char 4 | VISIT |
| CBPI | CBDT | Date completed | Date |   |
| CBPI | RESPINIT | Initials of respondent | Char 3 |   |
| CBPI | RESPSAME | Same respondent as Day 0 | Char 1 | NY |
| CBPI | Q1 | Pain at its worst | Num 2 | 0 to 10 |
| CBPI | Q2 | Pain at its least | Num 2 | 0 to 10 |
| CBPI | Q3 | Pain on average | Num 2 | 0 to 10 |
| CBPI | Q4 | Pain at present | Num 2 | 0 to 10 |
| CBPI | Q5 | Interference: general activity | Num 2 | 0 to 10 |
| CBPI | Q6 | Interference: enjoyment of life | Num 2 | 0 to 10 |
| CBPI | Q7 | Interference: rising to stand | Num 2 | 0 to 10 |
| CBPI | Q8 | Interference: walking | Num 2 | 0 to 10 |
| CBPI | Q9 | Interference: running | Num 2 | 0 to 10 |
| CBPI | Q10 | Interference: climbing | Num 2 | 0 to 10 |
| CBPI | Q11 | Overall quality of life | Num 1 | QOL |
| ORTHO | SITEID | Site number | Char 2 | 01 to 12 |
| ORTHO | ANIMALID | Animal number | Char 6 | Site, hyphen, order of enrollment |
| ORTHO | VISIT | Visit | Char 4 | VISIT |
| ORTHO | ORDT | Date of examination | Date |   |
| ORTHO | ORVET | Initials of examiner | Char 3 |   |
| ORTHO | OR1 | Lameness at walk | Num 1 | 1 to 5 |
| ORTHO | OR2 | Lameness at trot | Num 1 | 1 to 5 |
| ORTHO | OR3 | Weight-bearing at stance | Num 1 | 1 to 5 |
| ORTHO | OR4 | Pain on manipulation | Num 1 | 1 to 5 |
| ORTHO | OR5 | Range of motion | Num 1 | 1 to 5 |
| VISIT | SITEID | Site number | Char 2 | 01 to 12 |
| VISIT | ANIMALID | Animal number | Char 6 | Site, hyphen, order of enrollment |
| VISIT | VISIT | Visit | Char 4 | VISIT |
| VISIT | VISDT | Visit date | Date | For D42, date the questionnaire was completed |
| VISIT | VISOCC | Visit took place | Char 1 | NY |
| PE | SITEID | Site number | Char 2 | 01 to 12 |
| PE | ANIMALID | Animal number | Char 6 | Site, hyphen, order of enrollment |
| PE | VISIT | Visit | Char 4 | VISIT |
| PE | PEDT | Date | Date |   |
| PE | WT | Body weight (kg) | Num 5.1 |   |
| PE | TEMP | Rectal temperature (°F) | Num 5.1 |   |
| PE | HR | Heart rate (beats/min) | Num |   |
| PE | RR | Respiratory rate (breaths/min) | Num | Panting entered as 999 |
| PE | PESYS | Body system | Char 20 | 10 systems, one record each |
| PE | PERES | Result | Char 1 | N normal, A abnormal, X not examined |
| PE | PEDESC | Description if abnormal | Char 200 |   |
| LAB | SITEID | Site number | Char 2 | 01 to 12 |

… (70 more rows in the original file)

**Sheet: Codelists**

| Codelist | Code | Decode |
|---|---|---|
| NY | Y | Yes |
| NY | N | No |
| VISIT | SCR | Screening |
| VISIT | D0 | Day 0 |
| VISIT | D14 | Day 14 |
| VISIT | D28 | Day 28 |
| VISIT | D42 | Day 42, at home |
| VISIT | D56 | Day 56 |
| VISIT | ET | Early termination visit |
| VISIT | UNS | Unscheduled visit |
| SEX | M | Male, intact |
| SEX | MC | Male, castrated |
| SEX | F | Female, intact |
| SEX | FS | Female, spayed |
| JOINT | HIP | Hip |
| JOINT | STIFLE | Stifle |
| JOINT | ELBOW | Elbow |
| JOINT | SHOULDER | Shoulder |
| JOINT | CARPUS | Carpus |
| JOINT | TARSUS | Tarsus |
| QOL | 1 | Poor |
| QOL | 2 | Fair |
| QOL | 3 | Good |
| QOL | 4 | Very good |
| QOL | 5 | Excellent |
| DOSEBAND | 1 | 5.0 to 10.0 kg, 1 × 20 mg |
| DOSEBAND | 2 | 10.1 to 25.0 kg, 1 × 50 mg |
| DOSEBAND | 3 | 25.1 to 50.0 kg, 1 × 100 mg |
| DOSEBAND | 4 | 50.1 to 75.0 kg, 1 × 100 mg and 1 × 50 mg |
| LBCAT | HEM | Hematology |
| LBCAT | CHEM | Serum chemistry |
| LBCAT | UA | Urinalysis |
| CMCLASS | NSAID | NSAID or grapiprant |
| CMCLASS | STEROID | Corticosteroid |
| CMCLASS | ANTINGF | Anti-nerve growth factor antibody |
| CMCLASS | OPIOID | Opioid or tramadol |
| CMCLASS | GABA | Gabapentin or amantadine |
| CMCLASS | PSGAG | Polysulfated glycosaminoglycan or hyaluronate |
| CMCLASS | PHYSIO | Laser, acupuncture, hydrotherapy |
| CMCLASS | OTHER | Any other product |
| CMINDC | R | OA pain (rescue) |
| CMINDC | P | Procedure (anesthesia, dental, surgery) |
| CMINDC | A | Adverse event |
| CMINDC | V | Preventive care |
| CMINDC | O | Other |
| AESEV | 1 | Mild |
| AESEV | 2 | Moderate |
| AESEV | 3 | Severe |
| AEREL | 1 | Not related |
| AEREL | 2 | Unlikely |
| AEREL | 3 | Possible |
| AEREL | 4 | Probable |
| AEREL | 5 | Definite |
| AEREL | 6 | Unclassifiable |
| AEACN | 1 | None |
| AEACN | 2 | Dosing interrupted |
| AEACN | 3 | Dosing stopped |
| AEOUT | 1 | Resolved |
| AEOUT | 2 | Ongoing |

… (22 more rows in the original file)

**Sheet: Version log**

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-04-27 | First release, protocol v2.0. |
| 1.1 | 2026-06-15 | LBCOND added to LAB. REDOSE added to DISP. |
| 1.2 | 2026-08-24 | Protocol v3.0: Sites 11 and 12; edit check on Day 28 window changed to ±3 days; DOSEMISS made mandatory when BOTRET = N. |

## ARV-2603\_Masked\_Status\_Listing\_2026-10-02.xlsx

[Open the file](inputs/ARV-2603_Masked_Status_Listing_2026-10-02.xlsx) · Excel workbook, 23 KB

**Sheet: Dogs**

| ARV-2603 Masked status listing, data as of 2 October 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported from ClinTrak EDC on 5 October 2026 by S. Hughes. No treatment information. Reason codes as in protocol Section 10. Visits to come are blank. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Animal no. | Block | Breed | Sex | Age (y) | Weight Day 0 (kg) | Eligible | Day 0 date | Day 14 visit | Study day | Day 28 visit | Study day | Day 42 quest. | Study day | Day 56 visit |
| 01 | 01-001 | 1 | Australian Shepherd | MC | 7.3 | 20.3 | Y | 2026-05-11 | 2026-05-26 | 15 | 2026-06-08 | 28 | 2026-06-22 | 42 | 2026-07-06 |
| 01 | 01-002 | 1 | Rottweiler | MC | 12 | 56.5 | Y | 2026-05-13 | 2026-05-26 | 13 | 2026-06-09 | 27 | 2026-06-24 | 42 | 2026-07-07 |
| 01 | 01-003 | 1 | Pit Bull Terrier | MC | 12.4 | 26.1 | Y | 2026-05-15 | 2026-05-29 | 14 | 2026-06-12 | 28 | 2026-06-27 | 43 | 2026-07-09 |
| 01 | 01-004 | 2 | Mixed breed | FS | 11.6 | 17.7 | Y | 2026-05-19 | 2026-06-01 | 13 | 2026-06-16 | 28 | 2026-06-30 | 42 |   |
| 01 | 01-005 | 2 | Australian Shepherd | MC | 13.7 | 27.8 | Y | 2026-05-22 | 2026-06-04 | 13 | 2026-06-18 | 27 | 2026-07-03 | 42 | 2026-07-17 |
| 01 | 01-006 | 2 | Rottweiler | M | 10.3 | 50.4 | Y | 2026-05-28 | 2026-06-12 | 15 | 2026-06-25 | 28 | 2026-07-10 | 43 | 2026-07-23 |
| 01 | 01-007 | 3 | Australian Shepherd | FS | 10.3 | 28.4 | Y | 2026-07-10 | 2026-07-24 | 14 | 2026-08-11 | 32 | 2026-08-21 | 42 | 2026-09-04 |
| 01 | 01-008 | 3 | German Shepherd Dog | FS | 11.5 | 38.9 | Y | 2026-07-13 | 2026-07-27 | 14 | 2026-08-10 | 28 | 2026-08-25 | 43 | 2026-09-08 |
| 01 | 01-009 | 3 | Pit Bull Terrier | MC | 11.9 | 29.1 | Y | 2026-07-13 | 2026-07-27 | 14 | 2026-08-10 | 28 | 2026-08-25 | 43 | 2026-09-08 |
| 01 | 01-010 | 4 | Labrador Retriever | FS | 7.7 | 39.4 | Y | 2026-07-21 | 2026-08-03 | 13 | 2026-08-19 | 29 | 2026-09-01 | 42 | 2026-09-15 |
| 01 | 01-011 | 4 | Great Dane | MC | 9.8 | 64.2 | Y | 2026-07-27 | 2026-08-10 | 14 | 2026-08-25 | 29 | 2026-09-07 | 42 | 2026-09-22 |
| 01 | 01-012 | 4 | Labrador Retriever | MC | 11.6 | 38.9 | Y | 2026-08-10 | 2026-08-24 | 14 | 2026-09-09 | 30 | 2026-09-20 | 41 |   |
| 01 | 01-013 | 5 | Corgi | F | 11.3 | 11.7 | Y |   |   |   |   |   |   |   |   |
| 01 | 01-014 | 5 | Mixed breed | MC | 7.8 | 9.7 | Y | 2026-08-27 | 2026-09-09 | 13 | 2026-09-24 | 28 |   |   |   |
| 01 | 01-015 | 5 | Mixed breed | F | 7.4 | 20.1 | Y | 2026-08-31 | 2026-09-14 | 14 | 2026-09-28 | 28 |   |   |   |
| 01 | 01-016 | 6 | Great Dane | M | 11.1 | 62.4 | Y | 2026-09-02 | 2026-09-15 | 13 | 2026-09-30 | 28 |   |   |   |
| 01 | 01-017 | 6 | Great Dane | MC | 10.5 | 62.9 | Y | 2026-09-08 | 2026-09-21 | 13 |   |   |   |   |   |
| 01 | 01-018 | 6 | Boxer | FS | 14 | 25.1 | Y | 2026-09-14 | 2026-09-30 | 16 |   |   |   |   |   |
| 01 | 01-019 | 7 | Labrador Retriever | F | 7.1 | 28.4 | Y | 2026-09-18 | 2026-10-02 | 14 |   |   |   |   |   |
| 02 | 02-001 | 1 | Rottweiler | MC | 12.3 | 55.2 | Y | 2026-05-28 | 2026-06-10 | 13 | 2026-06-25 | 28 | 2026-07-09 | 42 | 2026-07-23 |
| 02 | 02-002 | 1 | Shih Tzu | FS | 4.3 | 6.5 | Y | 2026-06-01 | 2026-06-15 | 14 | 2026-06-29 | 28 | 2026-07-13 | 42 | 2026-07-27 |
| 02 | 02-003 | 1 | Golden Retriever | MC | 5.5 | 38.2 | Y | 2026-06-01 | 2026-06-17 | 16 | 2026-06-30 | 29 | 2026-07-13 | 42 | 2026-07-27 |
| 02 | 02-004 | 2 | Dachshund | FS | 6.8 | 10.3 | Y | 2026-06-09 | 2026-06-22 | 13 | 2026-07-07 | 28 | 2026-07-21 | 42 | 2026-08-04 |
| 02 | 02-005 | 2 | German Shepherd Dog | MC | 5.9 | 36.9 | Y | 2026-06-17 | 2026-06-29 | 12 | 2026-07-17 | 30 | 2026-07-31 | 44 | 2026-08-12 |
| 02 | 02-006 | 2 | Border Collie | MC | 5.1 | 21 | Y | 2026-06-17 | 2026-07-01 | 14 | 2026-07-13 | 26 | 2026-07-31 | 44 | 2026-08-13 |
| 02 | 02-007 | 3 | Australian Shepherd | F | 9.9 | 28.5 | Y | 2026-07-20 | 2026-08-04 | 15 | 2026-08-18 | 29 | 2026-08-30 | 41 | 2026-09-14 |
| 02 | 02-008 | 3 | Cocker Spaniel | FS | 10 | 14.3 | Y | 2026-08-03 | 2026-08-17 | 14 | 2026-09-02 | 30 | 2026-09-15 | 43 | 2026-09-28 |
| 02 | 02-009 | 3 | Mixed breed | MC | 6.2 | 8 | Y | 2026-08-10 | 2026-08-24 | 14 | 2026-09-09 | 30 | 2026-09-21 | 42 |   |
| 02 | 02-010 | 4 | Beagle | MC | 7.9 | 12 | Y | 2026-08-10 | 2026-08-24 | 14 |   |   |   |   |   |
| 02 | 02-011 | 4 | Labrador Retriever | FS | 7.9 | 39.6 | Y | 2026-08-13 | 2026-08-27 | 14 | 2026-09-09 | 27 | 2026-09-22 | 40 |   |
| 02 | 02-012 | 4 | Labrador Retriever | MC | 8.1 | 32.6 | Y | 2026-08-24 | 2026-09-08 | 15 | 2026-09-22 | 29 |   |   |   |
| 02 | 02-013 | 5 | Pit Bull Terrier | MC | 9.9 | 32.1 | Y | 2026-08-24 | 2026-09-08 | 15 | 2026-09-21 | 28 |   |   |   |
| 02 | 02-014 | 5 | Australian Shepherd | MC | 9.4 | 18.5 | Y | 2026-09-08 | 2026-09-22 | 14 |   |   |   |   |   |
| 02 | 02-015 | 5 | Cocker Spaniel | FS | 6.2 | 14 | Y | 2026-09-22 |   |   |   |   |   |   |   |
| 02 | 02-016 | 6 | Boxer | MC | 11.2 | 29.3 | Y | 2026-09-28 |   |   |   |   |   |   |   |
| 03 | 03-001 | 1 | Cocker Spaniel | MC | 8.7 | 10.2 | Y | 2026-05-26 | 2026-06-09 | 14 | 2026-06-23 | 28 | 2026-07-06 | 41 | 2026-07-21 |
| 03 | 03-002 | 1 | Rottweiler | FS | 8.6 | 53.6 | Y | 2026-05-28 | 2026-06-11 | 14 | 2026-06-24 | 27 | 2026-07-10 | 43 | 2026-07-23 |
| 03 | 03-003 | 1 | Labrador Retriever | MC | 6.1 | 36 | Y | 2026-06-02 | 2026-06-16 | 14 | 2026-06-30 | 28 | 2026-07-14 | 42 | 2026-07-28 |
| 03 | 03-004 | 2 | Golden Retriever | FS | 7.7 | 38.6 | Y | 2026-06-08 | 2026-06-23 | 15 | 2026-07-06 | 28 | 2026-07-21 | 43 | 2026-08-03 |
| 03 | 03-005 | 2 | Boxer | MC | 8.1 | 25.1 | Y | 2026-06-12 | 2026-06-26 | 14 | 2026-07-10 | 28 | 2026-07-24 | 42 | 2026-08-05 |
| 03 | 03-006 | 2 | Cocker Spaniel | FS | 10.4 | 10.2 | Y | 2026-06-15 | 2026-06-29 | 14 | 2026-07-14 | 29 | 2026-07-27 | 42 | 2026-08-10 |
| 03 | 03-007 | 3 | Golden Retriever | FS | 5.6 | 35.4 | Y | 2026-06-26 | 2026-07-10 | 14 | 2026-07-24 | 28 | 2026-08-05 | 40 | 2026-08-21 |
| 03 | 03-008 | 3 | Great Dane | FS | 7.2 | 66.6 | Y | 2026-07-21 | 2026-08-04 | 14 | 2026-08-18 | 28 | 2026-09-01 | 42 | 2026-09-15 |
| 03 | 03-009 | 3 | Golden Retriever | FS | 11.8 | 38.3 | Y | 2026-07-22 | 2026-08-05 | 14 | 2026-08-18 | 27 | 2026-09-01 | 41 | 2026-09-16 |
| 03 | 03-010 | 4 | Beagle | M | 5.9 | 11.1 | Y | 2026-07-27 | 2026-08-12 | 16 | 2026-08-24 | 28 | 2026-09-06 | 41 | 2026-09-21 |
| 03 | 03-011 | 4 | German Shepherd Dog | FS | 11 | 28.7 | Y | 2026-07-27 | 2026-08-10 | 14 | 2026-08-25 | 29 | 2026-09-08 | 43 | 2026-09-21 |
| 03 | 03-012 | 4 | Boxer | FS | 5.3 | 33 | Y | 2026-07-29 | 2026-08-12 | 14 | 2026-08-25 | 27 | 2026-09-09 | 42 | 2026-09-23 |
| 03 | 03-013 | 5 | Rottweiler | FS | 4 | 54.7 | Y | 2026-08-13 | 2026-08-27 | 14 | 2026-09-09 | 27 | 2026-09-24 | 42 |   |
| 03 | 03-014 | 5 | Beagle | FS | 7.2 | 13.7 | Y | 2026-09-15 | 2026-09-29 | 14 |   |   |   |   |   |
| 03 | 03-015 | 5 | Pit Bull Terrier | FS | 3.8 | 22 | Y | 2026-09-17 | 2026-09-30 | 13 |   |   |   |   |   |
| 03 | 03-016 | 6 | Boxer | FS | 11.1 | 29 | Y | 2026-09-21 |   |   |   |   |   |   |   |
| 03 | 03-017 | 6 | Mixed breed | MC | 9.1 | 8.9 | Y | 2026-09-24 |   |   |   |   |   |   |   |
| 04 | 04-001 | 1 | Dachshund | FS | 6.2 | 7.6 | Y | 2026-05-15 | 2026-05-28 | 13 | 2026-06-11 | 27 | 2026-06-26 | 42 | 2026-07-10 |
| 04 | 04-002 | 1 | Mixed breed | FS | 3.9 | 30.9 | Y | 2026-05-18 | 2026-06-01 | 14 | 2026-06-16 | 29 | 2026-06-29 | 42 | 2026-07-13 |
| 04 | 04-003 | 1 | Pit Bull Terrier | MC | 10.5 | 24.7 | Y | 2026-05-19 | 2026-06-02 | 14 | 2026-06-16 | 28 | 2026-06-30 | 42 | 2026-07-13 |
| 04 | 04-004 | 2 | Bernese Mountain Dog | MC | 12.8 | 50.6 | Y | 2026-05-26 | 2026-06-11 | 16 | 2026-06-24 | 29 | 2026-07-07 | 42 | 2026-07-21 |
| 04 | 04-005 | 2 | Labrador Retriever | MC | 8.1 | 38.4 | Y | 2026-06-10 | 2026-06-25 | 15 | 2026-07-07 | 27 |   |   |   |

… (87 more rows and more columns in the original file)

**Sheet: Deviations**

| ARV-2603 Protocol deviations entered to 2 October 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Masked. Categories as in codelist DVCAT of the data specification. |   |   |   |   |   |
| Site | Animal no. | Date | Study day | Category | Description |
| 01 | 01-007 | 2026-08-11 | 32 | VW | Day 28 visit held on Day 32; clinic short-staffed. |
| 01 | 01-013 | 2026-08-18 |   | OT | Randomized; owner withdrew consent before the first dose. Bottle returned unopened. |
| 02 | 02-004 | 2026-07-07 | 28 | QR | Day 28 questionnaire: Q10 (climbing) left blank; owner has no stairs. |
| 02 | 02-006 | 2026-07-31 | 44 | CM | Dexamethasone, single injection, for insect sting. Indication entered as A. |
| 03 | 03-011 | 2026-08-25 | 29 | QR | Day 28 questionnaire completed by a different member of the household (respondent initials differ from Day 0). |
| 04 | 04-008 | 2026-07-24 | 0 | EL | Day 0 PIS 1.83, below the entry limit of 2. Found at data entry after the dog had been randomized and dosed. |
| 05 | 05-009 | 2026-08-04 | 29 | QR | Day 28 questionnaire: Q2 and Q3 left blank; not noticed until after the visit. |
| 06 | 06-003 | 2026-07-06 | 14 | CM | Carprofen for 4 days prescribed by another clinic after dental extraction. Indication entered as P. |
| 06 | 06-009 | 2026-07-16 | 0 | DI | Bottle labelled 06-010 dispensed in error on Day 0; found and replaced with the correct bottle on Day 4. Dog 06-010 had not yet been enrolled and later received a replacement bottle with its own number. |
| 06 | 06-011 | 2026-09-15 | 36 | VW | Day 28 visit held on Day 36; owner travelling. Tablets ran out on Day 34, so no dose on Day 35. |
| 07 | 07-002 | 2026-07-27 | 14 | VW | Day 14 visit missed; owner ill. Day 14 questionnaire not completed. |
| 08 | 08-009 | 2026-08-19 | 28 | DC | First bottle not returned (discarded by owner). Diary shows 1 dose missed. |
| 09 | 09-002 | 2026-07-06 | 33 | VW | Day 28 visit missed; no reply to three telephone calls. Closed as lost to follow-up. |
| 09 | 09-005 | 2026-09-11 | 60 | VW | Day 56 visit held on Day 60; owner rescheduled. |
| 10 | 10-008 | 2026-08-31 | 28 | DC | 17 tablets returned of 35 dispensed on Day 0; visit on Day 28, so 28 doses expected. Owner forgot doses during house move. |

**Sheet: Sites**

| ARV-2603 Enrollment by site to 2 October 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Target 210 dogs. |   |   |   |   |   |   |   |   |   |
| Site | Practice | Location | First dog | Randomized | Never dosed | On study | Completed | Withdrawn | Day 28 visit held |
| 01 | Anderson Hills Animal Clinic | Cincinnati, OH | 2026-05-11 | 19 | 1 | 7 | 10 | 1 | 15 |
| 02 | Licking Valley Veterinary Hospital | Alexandria, KY | 2026-05-28 | 16 | 0 | 7 | 8 | 1 | 12 |
| 03 | Whitewater Veterinary Center | Harrison, OH | 2026-05-26 | 17 | 0 | 5 | 12 | 0 | 13 |
| 04 | Fort Ancient Animal Hospital | Lebanon, OH | 2026-05-15 | 11 | 0 | 2 | 8 | 1 | 10 |
| 05 | Dry Ridge Pet Clinic | Dry Ridge, KY | 2026-05-19 | 14 | 0 | 4 | 10 | 0 | 13 |
| 06 | Stillwater Veterinary Associates | Troy, OH | 2026-05-19 | 18 | 0 | 8 | 10 | 0 | 14 |
| 07 | Laughery Creek Animal Clinic | Aurora, IN | 2026-06-22 | 4 | 0 | 2 | 2 | 0 | 2 |
| 08 | Rolling Fork Veterinary Hospital | Bardstown, KY | 2026-05-26 | 15 | 0 | 6 | 8 | 1 | 14 |
| 09 | Olentangy Veterinary Group | Delaware, OH | 2026-05-26 | 12 | 0 | 6 | 5 | 1 | 8 |
| 10 | Eagle Creek Companion Animal Hospital | Indianapolis, IN | 2026-05-26 | 13 | 0 | 5 | 7 | 1 | 9 |
| 11 | Hocking Hills Veterinary Service | Logan, OH | 2026-09-09 | 3 | 0 | 3 | 0 | 0 | 0 |
| 12 | Bluegrass Small Animal Practice | Georgetown, KY | 2026-09-14 | 2 | 0 | 2 | 0 | 0 | 0 |
| All |   |   |   | 144 | 1 | 57 | 80 | 6 | 110 |

## ARV-2603\_Protocol\_v3.0.pdf

[Open the file](inputs/ARV-2603_Protocol_v3.0.pdf) · PDF, 169 KB

```
--- page 1 of 9 ---
Ault Ridge Veterinary Trials, LLC   |   Study ARV-2603   |   Protocol v3.0 (incorporating Amendment 2), 14 August 2026
CLINICAL FIELD STUDY PROTOCOL
A Multi-Site, Randomized, Masked, Placebo-Controlled Field Study of the Effectiveness 
and Safety of MAH-214 Chewable Tablets, Administered Orally Once Daily for 56 Days, 
for the Control of Pain Associated With Osteoarthritis in Client-Owned Dogs
Study number
ARV-2603 (sponsor reference MAH-214-F02)
INAD file
I-013562
Version and date
3.0, 14 August 2026 (incorporates Amendments 1 and 2)
Sponsor
Merrow Animal Health, Inc., 11400 Renner Ridge Parkway, Lenexa, KS 66219
Sponsor representative
Sophia Lockhart, DVM, Clinical Development Lead
Sponsor statistician
Julia Howard, PhD
Contract research organization
Ault Ridge Veterinary Trials, LLC, 3660 Wasson Mill Road, Suite 4, Cincinnati, 
OH 45226
Study director
Fatima Begay, DVM, MS
Study biostatistician
Wei Perkins, MS
Data manager
Steven Hughes
Study monitor
Scott Coleman
Quality assurance
Jerry Hussain
Standard
VICH GL9 Good Clinical Practice (CVM Guidance for Industry #85)
Version history
Version
Date
Summary of change
1.0
16 March 2026
First approved protocol.
2.0 (Amendment 1)
20 April 2026
Added the Day 42 questionnaire, completed by the owner at home. 
Clarified that one dog per household may be enrolled. Issued before the 
first dog was enrolled.
3.0 (Amendment 2)
14 August 2026
Increased the number of study sites from 10 to 12. Widened the Day 28 
visit window from ±2 to ±3 days. Added use of the owner dosing diary 
where a tablet bottle is not returned (Section 8.3). No change to 
objectives, variables or sample size.
CONFIDENTIAL – property of Merrow Animal Health, Inc.     Page 1 of 9

--- page 2 of 9 ---
Ault Ridge Veterinary Trials, LLC   |   Study ARV-2603   |   Protocol v3.0 (incorporating Amendment 2), 14 August 2026
Contents
1  Background
2  Objectives
3  Study design
4  Study animals
5  Randomization and masking
6  Investigational products and dosing
7  Schedule of events
8  Study procedures and assessments
9  Concomitant treatment and rescue analgesia
10  Withdrawal of animals
11  Adverse events
12  Statistical considerations
13  Data handling, quality and records
Appendix A  Scoring of the owner questionnaire
Appendix B  Orthopedic examination scale
CONFIDENTIAL – property of Merrow Animal Health, Inc.     Page 2 of 9

--- page 3 of 9 ---
Ault Ridge Veterinary Trials, LLC   |   Study ARV-2603   |   Protocol v3.0 (incorporating Amendment 2), 14 August 2026
1  Background
Osteoarthritis is among the most common causes of chronic pain in dogs. MAH-214 is an orally administered, 
non-NSAID analgesic in development by the sponsor for the control of pain associated with osteoarthritis. In 
a laboratory safety study (MAH-214-S01) once-daily doses up to five times the maximum proposed dose for 
84 days were tolerated, with transient soft stool and vomiting the most frequent findings. In a dose-selection 
study in client-owned dogs (MAH-214-F01, n = 72), 2 mg/kg once daily gave a 28-day owner-assessed success 
rate of 53%, compared with 29% for placebo.
2  Objectives
Primary objective: to demonstrate the effectiveness of MAH-214 chewable tablets, given once daily at a 
minimum dose of 2 mg/kg, compared with placebo, for the control of pain associated with osteoarthritis in 
dogs after 28 days of treatment, as assessed by the owner.
Secondary objectives:

to evaluate whether effectiveness is maintained to Day 56;

to evaluate change over time in pain severity, pain interference and overall quality of life as assessed by 
the owner;

to evaluate change in the orthopedic examination as assessed by the investigator;

to evaluate the safety of MAH-214 under field conditions of use.
3  Study design
This is a multi-site, randomized, masked, placebo-controlled, parallel-group field study in client-owned dogs 
with osteoarthritis. Dogs are enrolled at 12 veterinary practices (Sites 01 to 12; Sites 11 and 12 were added 
under Amendment 2) and assigned in a 2:1 ratio to MAH-214 or placebo. Each dog is treated once daily for 56 
days. The experimental unit is the individual dog; no more than one dog per household may be enrolled.
A total of 210 dogs will be randomized (140 MAH-214, 70 placebo). Enrollment at any one site is limited to 30 
dogs. The first dog was enrolled on 11 May 2026. Enrollment is expected to be complete in December 2026 
and the last Day 56 visit to take place in February 2027.
4  Study animals
4.1  Inclusion criteria

Client-owned dog of any breed and either sex, intact or neutered, at least 12 months of age and weighing 
5.0 to 75.0 kg on Day 0.

Clinical signs of osteoarthritis for at least 4 weeks, confirmed by radiography in at least one joint. The 
worst-affected joint at screening is recorded as the index joint.

On the Day 0 owner questionnaire, before the first dose, a Pain Severity Score (PSS) of at least 2 and a 
Pain Interference Score (PIS) of at least 2 (Appendix A).

In the opinion of the investigator, in good general health apart from osteoarthritis.

Written informed consent of the owner, who agrees to be the person completing all questionnaires.
CONFIDENTIAL – property of Merrow Animal Health, Inc.     Page 3 of 9

--- page 4 of 9 ---
Ault Ridge Veterinary Trials, LLC   |   Study ARV-2603   |   Protocol v3.0 (incorporating Amendment 2), 14 August 2026
4.2  Exclusion criteria

Lameness from neurologic disease, cruciate rupture within 6 months, joint infection, immune-mediated 
arthritis or neoplasia.

Orthopedic surgery within 6 months, or planned during the study.

Pregnant, lactating or intended for breeding.

Use of a withheld medication within the washout period given in Section 9.1.

Clinically significant abnormality on screening hematology, serum chemistry or urinalysis.

Previous enrollment in a study of MAH-214.
5  Randomization and masking
5.1  Randomization
Dogs are assigned to treatment in a 2:1 ratio (MAH-214 : placebo) using a separate randomization schedule 
for each site, in blocks of three in order of enrollment. The schedule was generated in SAS PROC PLAN by a 
statistician who has no other role in the study and is held by the sponsor’s clinical supplies group. The animal 
number gives the site and the order of enrollment (for example, 03-012 is the twelfth dog at Site 03). A 
number once assigned is not used again, even if the dog is never dosed.
5.2  Masking
Owners, investigators, examining veterinarians, the monitor, the data manager and the study biostatistician 
are masked to treatment. Placebo tablets are identical to MAH-214 tablets in size, color and flavor. One 
treatment dispenser at each site, who makes no assessments, dispenses bottles labelled with the animal 
number. Bottles carry a code letter known to the dispenser only. Emergency unmasking of a single dog is 
permitted when needed for its care and is reported to the study director within 24 hours. The study will be 
unmasked only after the database has been locked.
6  Investigational products and dosing
MAH-214 is supplied as 20 mg, 50 mg and 100 mg chewable tablets, with matching placebo for each. The 
dose is given by body weight to provide a minimum of 2 mg/kg once daily, using whole tablets only:
Body weight (kg)
Tablets once daily
Tablets per day
MAH-214 dose range (mg/kg)
5.0 to 10.0
1 × 20 mg
1
2.0 to 4.0
10.1 to 25.0
1 × 50 mg
1
2.0 to 5.0
25.1 to 50.0
1 × 100 mg
1
2.0 to 4.0
50.1 to 75.0
1 × 100 mg and 1 × 50 mg
2
2.0 to 3.0
The Day 0 dose is given at the clinic from the dispensed bottle after all Day 0 assessments have been 
completed. The owner then doses the dog at home once daily at about the same time, with or without food. 
On Day 28 the dog is re-weighed, the dose band is reassigned if needed, the first bottle is returned, a new 
bottle is dispensed and the Day 28 dose is given at the clinic from the new bottle. No dose is given on the day 
of the Day 56 visit. Dogs needing one tablet per day receive 35 tablets at each dispensing; dogs needing two 
tablets per day receive 70 (35 of each strength).
If a dog vomits within one hour of dosing and the tablet is seen in the vomitus, the dose may be repeated 
once. Repeated doses are recorded.
CONFIDENTIAL – property of Merrow Animal Health, Inc.     Page 4 of 9

--- page 5 of 9 ---
Ault Ridge Veterinary Trials, LLC   |   Study ARV-2603   |   Protocol v3.0 (incorporating Amendment 2), 14 August 2026
7  Schedule of events
Event
Screening
Day -14 to 0
Day 0
Day 14
(±2)
Day 28
(±3)
Day 42 (±3)
at home
Day 56
(±3)
Informed consent, history, radiographs
X
Inclusion and exclusion criteria
X
X
Randomization
X
Physical examination, body weight
X
X
X
X
X
Owner questionnaire (PSS, PIS, overall 
quality of life)
X
X
X
X
X
Orthopedic examination
X
X
X
Hematology, serum chemistry, urinalysis
X
X
X
Dispense tablets
X
X
Return and count tablets
X
X
Concomitant treatments, rescue analgesia
X
X
X
X
X
X
Adverse events
X
X
X
X
X
Day 0 is the day of the first dose. A visit day is the visit date minus the Day 0 date. A dog that is withdrawn 
early has the Day 56 procedures carried out at the time of withdrawal wherever possible; these are recorded 
as an early termination visit.
8  Study procedures and assessments
8.1  Owner questionnaire
The owner completes the Canine Brief Pain Inventory (CBPI) at the clinic, before speaking with the 
investigator, on Days 0, 14, 28 and 56, and at home on Day 42. The same person should complete the 
questionnaire on every occasion; the initials of the respondent are recorded each time. The CBPI gives the 
PSS, the PIS and one overall quality of life rating (Appendix A). All items refer to the preceding 7 days.
Treatment success on a given day is defined for each dog as a decrease from Day 0 of at least 1 in PSS and a 
decrease from Day 0 of at least 2 in PIS. A dog that meets only one of the two criteria is not a success.
8.2  Orthopedic examination
On Days 0, 28 and 56 the examining veterinarian scores the index joint and limb on five items, each from 1 
(normal) to 5 (severe) (Appendix B). The five items are added to give the Orthopedic Total Score, range 5 to 
25. The same veterinarian should examine the dog on each occasion.
8.3  Tablet counts and dosing compliance
Returned tablets are counted by the dispenser on Days 28 and 56. Compliance is the number of tablets taken 
(dispensed minus returned) as a percentage of the number that should have been taken between the two 
dispensing dates. Where a bottle is not returned, the number of doses recorded as missed in the owner 
dosing diary is used in place of the count. Dosing compliance of 80% to 120% is acceptable.
CONFIDENTIAL – property of Merrow Animal Health, Inc.     Page 5 of 9

--- page 6 of 9 ---
Ault Ridge Veterinary Trials, LLC   |   Study ARV-2603   |   Protocol v3.0 (incorporating Amendment 2), 14 August 2026
8.4  Clinical pathology
Hematology, serum chemistry and urinalysis are performed at screening and on Days 28 and 56 by one 
central laboratory (Ohio Valley Veterinary Diagnostics, Florence, KY). The laboratory supplies a reference 
interval for each quantitative analyte.
8.5  Physical examination and body weight
A physical examination by body system (normal / abnormal), rectal temperature, heart rate, respiratory rate 
and body weight are recorded at each clinic visit.
9  Concomitant treatment and rescue analgesia
9.1  Withheld medications
Medication
Washout before Day 0
NSAIDs (including aspirin); grapiprant
14 days
Corticosteroids, systemic or intra-articular
30 days (systemic), 60 days (intra-articular)
Anti-nerve growth factor antibody
90 days
Opioids, tramadol, gabapentin, amantadine
7 days
Polysulfated glycosaminoglycan, hyaluronate
60 days
Laser, acupuncture, hydrotherapy
14 days; may not be started during the study
Oral joint supplements and therapeutic joint diets may be continued if given without change for at least 30 
days before Day 0. These medications and therapies must not be given for any reason during the study, 
except as rescue analgesia under Section 9.2.
9.2  Rescue analgesia
A dog whose osteoarthritis pain is, in the opinion of the investigator or owner, not adequately controlled may 
be given rescue analgesia at any time after Day 0. Rescue analgesia is carprofen 4.4 mg/kg/day, gabapentin or 
tramadol, at the choice of the investigator. The first and last dates of rescue are recorded with the indication 
“OA pain (rescue)”. The dog may remain in the study, continue to receive the investigational product and 
complete all remaining visits.
10  Withdrawal of animals
The owner may withdraw a dog at any time. The investigator withdraws a dog when continuation would be 
against its interests. The date and one primary reason are recorded:
Code
Reason
1
Lack of effectiveness / worsening of osteoarthritis
2
Adverse event
3
Death or euthanasia
4
Owner decision, not related to effectiveness or an adverse event
5
Lost to follow-up
6
Protocol deviation
7
Other (specify)
Withdrawn dogs are not replaced.
CONFIDENTIAL – property of Merrow Animal Health, Inc.     Page 6 of 9

--- page 7 of 9 ---
Ault Ridge Veterinary Trials, LLC   |   Study ARV-2603   |   Protocol v3.0 (incorporating Amendment 2), 14 August 2026
11  Adverse events
An adverse event is any unfavorable and unintended observation in a dog after the first dose of 
investigational product, whether or not considered product-related. Events are coded using VeDDRA (version 
18) to system organ class and preferred term. For each event the investigator records the onset and end 
dates, seriousness, severity (mild, moderate, severe), action taken, outcome and relationship to the 
investigational product (not related, unlikely, possible, probable, definite, unclassifiable). Serious adverse 
events are reported to the sponsor within one business day. Adverse events are collected through the Day 56 
or early termination visit, and any event still present is followed until it resolves or is stable.
12  Statistical considerations
12.1  General
This section sets out the principles of the analysis. Full details, including the handling of missing data and the 
order of testing of secondary variables, will be given in a separate Statistical Analysis Plan (SAP), to be 
approved before the database is locked and the study is unmasked. The dog is the experimental unit. 
Statistical tests will be two-sided at the 5% level. There will be no interim analysis.
12.2  Sample size
With 120 dogs on MAH-214 and 60 on placebo evaluable for effectiveness, a two-sided test at the 5% level 
has at least 80% power to detect a difference between a success rate of 52% on MAH-214 and 30% on 
placebo. To allow for about 14% of dogs being not evaluable, 210 dogs (140 and 70) will be randomized.
12.3  Analysis populations
Evaluable Population: all randomized dogs that met all entry criteria affecting effectiveness, had acceptable 
dosing compliance, and completed the Day 28 assessment without a protocol deviation likely to affect the 
evaluation of effectiveness. This is the primary population for effectiveness.
Safety Population: all dogs that received at least one dose of investigational product.
12.4  Primary variable
The primary variable is treatment success on Day 28 (Section 8.1). The proportion of successes will be 
compared between treatment groups using a generalized linear mixed model for a binary response with a 
logit link, with treatment as a fixed effect and site and site-by-treatment as random effects. Effectiveness will 
be demonstrated if the difference is statistically significant at the 5% level in favor of MAH-214.
12.5  Secondary variables

Treatment success on Day 56.

Change from Day 0 in PSS and in PIS on Days 14, 28, 42 and 56.

Change from Day 0 in Orthopedic Total Score on Days 28 and 56.

Overall quality of life on Days 14, 28, 42 and 56.

Time to first use of rescue analgesia.
Continuous variables measured on more than one occasion will be analyzed by repeated measures linear 
mixed models.
CONFIDENTIAL – property of Merrow Animal Health, Inc.     Page 7 of 9

--- page 8 of 9 ---
Ault Ridge Veterinary Trials, LLC   |   Study ARV-2603   |   Protocol v3.0 (incorporating Amendment 2), 14 August 2026
12.6  Safety
Adverse events, clinical pathology, body weight, vital signs and physical examination findings will be 
summarized by treatment group for the Safety Population. No formal hypothesis tests are planned for safety 
variables.
13  Data handling, quality and records
Data are entered by site staff into a validated electronic data capture system (ClinTrak EDC) and checked by 
the data manager. Protocol deviations are entered as they are identified and reviewed by the study director. 
Before the database is locked, and while the study is still masked, the study director, the data manager, the 
study biostatistician and the sponsor will hold a data review meeting. All study records are kept by the 
sponsor for the life of the INAD file. Quality assurance will inspect at least two study sites and the final study 
report.
CONFIDENTIAL – property of Merrow Animal Health, Inc.     Page 8 of 9

--- page 9 of 9 ---
Ault Ridge Veterinary Trials, LLC   |   Study ARV-2603   |   Protocol v3.0 (incorporating Amendment 2), 14 August 2026
Appendix A  Scoring of the owner questionnaire
The questionnaire is the Canine Brief Pain Inventory. The wording of the items is in the questionnaire 
supplied to the sites; this appendix gives the scoring only.
Part
Items
Response
Score
Pain severity
4 items: pain at its worst, at its least, on 
average, and at present (Q1 to Q4)
0 (no pain) to 10 
(extreme pain)
PSS = mean of the 4 
items, range 0 to 10
Pain interference
6 items: general activity, enjoyment of life, 
rising to stand, walking, running, climbing (Q5 
to Q10)
0 (does not interfere) to 
10 (completely 
interferes)
PIS = mean of the 6 
items, range 0 to 10
Overall quality of 
life
1 item (Q11)
Poor, Fair, Good, Very 
good, Excellent
Ordered category, 1 
(Poor) to 5 (Excellent)
Appendix B  Orthopedic examination scale
Item
1
2
3
4
5
Lameness at walk
None
Barely detectable
Obvious, consistent
Marked
Non-weight-
bearing
Lameness at trot
None
Barely detectable
Obvious, consistent
Marked
Non-weight-
bearing or unable
Weight-bearing at stance
Normal
Slightly reduced
Moderately reduced
Toe-touching
None
Pain on manipulation
None
Mild: turns head
Moderate: pulls 
limb away
Severe: vocalizes 
or snaps
Does not allow 
manipulation
Range of motion
Normal
Reduced < 10%
Reduced 10 to 25%
Reduced 26 to 
50%
Reduced > 50%
CONFIDENTIAL – property of Merrow Animal Health, Inc.     Page 9 of 9
```

## ARV-2603\_Statistics\_Call\_Minutes\_2026-09-24.docx

[Open the file](inputs/ARV-2603_Statistics_Call_Minutes_2026-09-24.docx) · Word document, 40 KB

**Minutes of statistics call**

| Study         | ARV-2603 / MAH-214-F02 (MAH-214 chewable tablets, canine osteoarthritis)                                                                                                                    |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Date and time | Thursday, 24 September 2026, 1:00 to 2:20 p.m. ET, by telephone                                                                                                                             |
| Present       | Merrow: Julia Howard (statistics), Sophia Lockhart (clinical development). Ault Ridge: Fatima Begay (study director), Steven Hughes (data management), Wei Perkins (biostatistics, minutes) |
| Purpose       | To settle the points the protocol leaves to the Statistical Analysis Plan (SAP)                                                                                                             |

#### Decisions

| **No.** | **Subject**                               | **Decision**                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|---------|-------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Questionnaire: missing items              | PSS is calculated if at least 3 of its 4 items are answered, and PIS if at least 5 of its 6 items are answered, as the mean of the answered items. With fewer, the score is missing. The same rule applies on Day 0 and at every later visit. The success criteria are applied to unrounded scores.                                                                                                                                                                                  |
| 2       | Rescue analgesia                          | A dog first given rescue on or before the date of its Day 28 visit is a failure on Day 28, whatever its scores. This includes rescue started on the day of the visit itself.                                                                                                                                                                                                                                                                                                         |
| 3       | Withdrawal before Day 28                  | Withdrawal on or before the Day 28 visit for lack of effectiveness or worsening OA (reason code 1) is a failure. A dog withdrawn for any other reason, including an adverse event, with no Day 28 questionnaire has no Day 28 result and is not in the Evaluable Population. Dr. Lockhart asked whether adverse event withdrawals should also count as failures in the primary analysis. Agreed not; they are counted as failures in the analysis at item 8.                         |
| 4       | Order of the rules                        | A dog that is a failure under item 2 or 3 stays in the Evaluable Population as a failure, even if its Day 28 questionnaire is missing, late or completed by another person. Eligibility and dosing compliance up to the date of failure still apply to it.                                                                                                                                                                                                                           |
| 5       | Respondent                                | If the Day 28 questionnaire was not completed by the person who completed the Day 0 questionnaire, the dog is not in the Evaluable Population.                                                                                                                                                                                                                                                                                                                                       |
| 6       | Timing of the Day 28 questionnaire        | The protocol window of ±3 days stays as the scheduling rule, and visits outside it are recorded as deviations. For the Evaluable Population a Day 28 questionnaire completed from Day 23 to Day 33 inclusive is accepted. Outside that range the dog is not in the Evaluable Population. This applies to all dogs, whichever protocol version they were enrolled under.                                                                                                              |
| 7       | Withheld medication for another reason    | Systemic use, on or before the Day 28 visit, of a medication on the protocol Section 9.1 list for a reason other than OA pain (for example after a dental procedure) removes the dog from the Evaluable Population. It is not rescue and not a failure.                                                                                                                                                                                                                              |
| 8       | Second effectiveness population           | An All-Treated Population will be added: all randomized dogs that received at least one dose, analyzed as randomized. The primary analysis will be repeated in it as a sensitivity analysis. Any dog without a usable Day 28 result is a failure. Any Day 28 questionnaire actually obtained is used, whoever completed it and whenever it was completed. The failure rules (items 2 and 3) apply. Multiple imputation and tipping point analyses were discussed and are not wanted. |
| 9       | Small sites                               | Sites with fewer than 6 dogs in the Evaluable Population (two complete blocks) are combined into one class for analysis. If the combined class still has fewer than 6, it is joined with the smallest of the remaining sites. The grouping is fixed at the masked data review meeting from masked data and is then used for every model, in both populations.                                                                                                                        |
| 10      | Baseline adjustment                       | The primary model stays as in protocol Section 12.4, without covariates. One supportive analysis adds Day 0 PIS to the primary model.                                                                                                                                                                                                                                                                                                                                                |
| 11      | Scores after rescue, continuous variables | PSS, PIS and Orthopedic Total Score recorded after the first rescue date are left out of the main analysis of change from Day 0. One supportive analysis uses all scores collected. Continuous variables are analyzed in the Evaluable Population.                                                                                                                                                                                                                                   |
| 12      | Assignment of dogs to populations         | Decided dog by dog at the masked data review meeting, documented and signed before lock. After lock nothing is moved.                                                                                                                                                                                                                                                                                                                                                                |
| 13      | Safety                                    | Descriptive only, as in the protocol. Adverse events are counted by dog. Clinical pathology: descriptive statistics of values and changes, and shift tables (low / normal / high) against the laboratory reference interval.                                                                                                                                                                                                                                                         |
| 14      | Order of testing of secondary variables   | Principle agreed: a fixed sequence after the primary variable, each at the two-sided 5% level, stopping at the first that is not significant. Dr. Lockhart’s team wishes to consider which variables and in what order. OPEN: Dr. Howard.                                                                                                                                                                                                                                            |
| 15      | Overall quality of life                   | Not in the fixed sequence. Method not agreed. OPEN: Dr. Howard.                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 16      | Rules for Day 56                          | Whether items 2 to 7 are carried over to Day 56 as they stand. OPEN: Dr. Howard.                                                                                                                                                                                                                                                                                                                                                                                                     |

#### Actions

| **Action**                                                              | **Who**    | **Due**                                        |
|-------------------------------------------------------------------------|------------|------------------------------------------------|
| Answer open items 14, 15 and 16 by e-mail                               | J. Howard  | 2 October 2026                                 |
| Masked status listing, data as of 2 October, for use in writing the SAP | S. Hughes  | 6 October 2026                                 |
| SAP v1.0 draft to Merrow for review                                     | W. Perkins | 23 October 2026                                |
| Comments on the SAP, then signature by all parties                      | All        | Comments 30 October; signature 6 November 2026 |

## FRM-ST-04\_SAP\_Template\_rev3.docx

[Open the file](inputs/FRM-ST-04_SAP_Template_rev3.docx) · Word document, 40 KB

**STATISTICAL ANALYSIS PLAN**

*\[Text in blue italics is guidance. Replace it and delete it before the document leaves the office. Keep the section numbers; write “Not applicable” with a reason where a section is not needed. Subsections may be added.\]*

| Study number                 | \[ \] |
|------------------------------|-------|
| Study title                  | \[ \] |
| Protocol version and date    | \[ \] |
| Sponsor                      | \[ \] |
| SAP version, status and date | \[ \] |
| Prepared by                  | \[ \] |

##### Approval

| **Role**               | **Name** | **Signature** | **Date** |
|------------------------|----------|---------------|----------|
| Study biostatistician  |          |               |          |
| Study director         |          |               |          |
| Sponsor statistician   |          |               |          |
| Sponsor representative |          |               |          |

##### Revision history

| **Version** | **Date** | **Author** | **Summary of change** |
|-------------|----------|------------|-----------------------|
|             |          |            |                       |

##### Abbreviations

*\[Alphabetical table.\]*

#### 1 Introduction

*\[Purpose of the SAP, the documents it is based on with version and date, and its standing relative to the protocol.\]*

#### 2 Objectives, variables and hypotheses

*\[Objectives from the protocol. Primary and secondary variables. Null and alternative hypotheses for each confirmatory test, and what result counts as demonstrating effectiveness.\]*

#### 3 Study design

##### 3.1 Overview and schedule

*\[Design, sites, treatments, duration, experimental unit, visits with windows.\]*

##### 3.2 Randomization and masking

*\[Include who holds the code.\]*

##### 3.3 Sample size

*\[Restate the protocol justification, with assumptions.\]*

#### 4 Analysis populations

*\[Define each population so that any dog can be assigned without further discussion. State which variables are analyzed in which population, and whether dogs are analyzed as randomized or as treated. Cover the kinds of deviation seen so far in the study.\]*

#### 5 General conventions

##### 5.1 Presentation and significance

*\[Descriptive statistics, decimals, p-values, confidence level.\]*

##### 5.2 Baseline, study day and analysis visits

*\[Include unscheduled and early termination visits, and more than one record in a window.\]*

##### 5.3 Missing data and partial dates

##### 5.4 Sites

*\[Place of site in the analysis. Handling of small sites.\]*

##### 5.5 Multiplicity

#### 6 Study conduct and baseline

*\[Disposition, protocol deviations, demographic and baseline characteristics, exposure and dosing compliance, concomitant treatments. Give the formula for compliance.\]*

#### 7 Effectiveness analyses

*\[For each analysis give: variable, population, how missing data and intercurrent events are handled, the full model (distribution, link, fixed and random effects, covariance structure, estimation method, denominator degrees of freedom), what is estimated and reported, how assumptions are checked, and what is done if the model does not converge. A programmer who has not read the protocol should be able to program it. SAS statements may be given where they make the model clearer.\]*

##### 7.1 Primary analysis

##### 7.2 Sensitivity and supportive analyses of the primary variable

##### 7.3 Secondary variables

##### 7.4 Other analyses

#### 8 Safety analyses

##### 8.1 Adverse events

##### 8.2 Clinical pathology

##### 8.3 Body weight, vital signs and physical examination

#### 9 Interim analysis, masked data review, database lock and unmasking

*\[Order of events from data review to release of the treatment code, and what must be signed before each step.\]*

#### 10 Changes from the protocol

*\[List every difference from, or addition to, the statistical section of the protocol, with the reason and the source. “None” if none. Choices made by the biostatistician where the protocol is silent belong here too.\]*

#### 11 Software, programming and quality control

*\[House standard: SAS 9.4 TS1M8 on Windows. Primary and fixed-sequence analyses are independently double-programmed; all other outputs are checked by a second person against the log, the data and the SAP (SOP-ST-07).\]*

#### 12 References

#### Appendix A Derived variables

*\[Table: derived variable, definition or algorithm, source dataset and variable names from the study data specification.\]*

#### Appendix B List of tables, figures and listings

*\[Number, title, population, SAP section. Shells are prepared separately on FRM-ST-05.\]*

## RE\_ARV-2603\_SAP\_open\_items\_14-16.eml

[Open the file](inputs/RE_ARV-2603_SAP_open_items_14-16.eml) · email, 3 KB

```
From: Julia Howard <jhoward@merrowah.com>
To: Wei Perkins <wperkins@aultridgetrials.com>
Cc: Sophia Lockhart <slockhart@merrowah.com>, Fatima Begay <fbegay@aultridgetrials.com>, Steven Hughes <shughes@aultridgetrials.com>
Date: Thu, 01 Oct 2026 16:42:10 -0500
Subject: RE: ARV-2603 SAP: open items 14, 15 and 16

Wei,

Sophia and I have been through the three items you were waiting on.

Item 14, order of testing. After the primary variable:
  1. Treatment success on Day 56
  2. Change from Day 0 in PIS on Day 28
  3. Change from Day 0 in Orthopedic Total Score on Day 28
Nothing else goes in the sequence. We left PSS out on purpose; it can be reported in the same way as PIS, with nominal p-values. The same goes for PIS and orthopedic score at the other visits.

Item 15, quality of life. Please tabulate the five categories by visit, and analyze the proportion of dogs improved by at least one category from Day 0, on Day 28 and on Day 56, with the same model as the primary variable. Nominal p-values. Dogs already at "Excellent" on Day 0 cannot improve, so leave them out of that analysis and footnote how many there were. Evaluable Population, scores after rescue counted as not improved.

Item 16, Day 56. Yes, items 2 to 7 carry over with Day 56 in place of Day 28: rescue on or before the Day 56 visit is a failure, withdrawal for code 1 at any time before it is a failure, and the accepted range for the questionnaire is Day 51 to Day 61. Compliance for Day 56 is over the whole of Day 0 to Day 56. Please decide the Day 56 evaluable set separately from Day 28, so that a dog can be in one and not the other. A dog whose Day 28 questionnaire was missed or late may still count on Day 56.

Two more things while I am writing.

- Numbering. Our study reports use 14.1 for disposition and baseline tables, 14.2 for effectiveness, 14.3 for safety and 16.2 for the listings by dog. Please number the list of outputs in the SAP that way. Titles, population and the section they support are enough; we do not need shells with the SAP.

- For time to first rescue, Kaplan-Meier curves and a descriptive summary are enough for us. All-Treated Population.

We will turn comments round within a week of getting the draft.

Regards,
Julia

Julia Howard, PhD
Director, Biostatistics
Merrow Animal Health, Inc.
11400 Renner Ridge Parkway, Lenexa, KS 66219


-----Original Message-----
From: Wei Perkins <wperkins@aultridgetrials.com>
Sent: Monday, September 28, 2026 2:15 PM
To: Julia Howard <jhoward@merrowah.com>
Cc: Sophia Lockhart <slockhart@merrowah.com>; Fatima Begay <fbegay@aultridgetrials.com>; Steven Hughes <shughes@aultridgetrials.com>
Subject: ARV-2603 SAP: open items 14, 15 and 16

Dear Julia,

The minutes of the 24 September call are attached, now approved by everyone who was present. Three items are still with you: the order of testing of the secondary variables (14), the method for overall quality of life (15), and whether the Day 28 rules carry over to Day 56 (16). An answer by Friday would let us keep to 23 October for the draft SAP.

Kind regards,
Wei

Wei Perkins, MS
Biostatistician
Ault Ridge Veterinary Trials, LLC
Cincinnati, OH
```
