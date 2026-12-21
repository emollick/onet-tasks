# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IRC-207\_charter\_v3.1\_extract.docx

[Open the file](inputs/IRC-207_charter_v3.1_extract.docx) · Word document, 40 KB

#### Imaging Review Charter IRC-207, version 3.1

Study LKM-118-207: a randomized, double-blind, placebo-controlled Phase 2 study of LKM-118 in early Parkinson’s disease. Sponsor: Larkmoor Therapeutics. Effective 4 August 2025. This extract carries sections 2 to 9. Sections 1 (contacts), 10 (data transfer) and 11 (archiving) are left out.

##### 2. Who reads what

2.1 Two primary readers work alone from the reading packet and the pipeline output. They do not see medication, MRI reports, acquisition logs or clinical data.

2.2 The adjudicator is a neurologist. The adjudicator has the primary reads, the image volumes, the concomitant medication extract, the site MRI reports, the acquisition log and the phantom records. The adjudicator’s call is final and replaces both primary reads and the pipeline flag.

2.3 Everyone at the core lab, and the sponsor’s medical monitor, is blind to treatment arm. Nobody at the core lab sees motor scores.

##### 3. Acquisition

3.1 Ioflupane I-123, 167 to 185 MBq nominal (plus or minus 10%), after thyroid blockade. Scan start 3 to 6 hours after injection. At least 30 minutes of acquisition.

3.2 A 57Co button source is taped over the right temple for every scan and stays on for the whole acquisition.

3.3 A scan that departs from 3.1 is logged as a protocol deviation. The adjudicator decides whether it can still answer the question asked of it.

##### 4. Visual grade and quantification

4.1 Visual grade.

| **Grade** | **Appearance**                                                                             |
|-----------|--------------------------------------------------------------------------------------------|
| 0         | Normal. Both striata comma shaped, caudate and putamen clear of background.                |
| 1         | Reduced uptake in one putamen. The other side normal or close to it.                       |
| 2         | Reduced uptake in both putamina, with activity mainly confined to the caudates.            |
| 3         | Caudates and putamina both severely reduced, or almost no striatal uptake over background. |
| NE        | Cannot be graded.                                                                          |

4.2 Specific binding ratio. SBR = (mean counts in VOI / mean counts in reference VOI) minus 1. The pipeline places VOI atlas v2 by translation to the brain centroid. Putamen is the anterior and posterior putamen VOIs taken together. The reference is both occipital VOIs taken together. The adjudicator may re-place a VOI or use a different reference, and records what was done.

4.3 Harmonization. hSBR = SBR x CF, where CF = 0.62 / slope. Slope is the least-squares slope through the origin of measured SBR on known SBR over the five fills of the striatal phantom. Known SBR = (striatal chamber concentration / background concentration) minus 1. A phantom run holds for the camera, collimator and reconstruction it was made with. Physics keeps the records.

4.4 Age-related normal values, hSBR, harmonized scale. From 148 healthy volunteers aged 31 to 86. Z = (observed minus predicted) / SD.

| **Region**        | **Predicted hSBR at age A (years)** | **SD** |
|-------------------|-------------------------------------|--------|
| Caudate           | 3.90 - 0.017 x A                    | 0.38   |
| Putamen           | 3.06 - 0.015 x A                    | 0.28   |
| Posterior putamen | 2.80 - 0.014 x A                    | 0.29   |

4.5 The pipeline flag is LOW when either putamen has Z of -2.0 or below, and WNL otherwise.

##### 5. Screening question

5.1 Does the scan show a dopamine transporter deficit of the kind seen in nigrostriatal degeneration? A subject qualifies when both of the following hold:

\(a\) the pattern of loss on the images is that of nigrostriatal degeneration, and

\(b\) the lowest final Z for putamen or posterior putamen, on either side, is -2.0 or below.

5.2 Calls are Qualifies, Does not qualify, or Not evaluable. A scan is Not evaluable when it cannot answer 5.1 and no re-analysis of the existing data would let it.

##### 6. Month 12 question

6.1 For each subject with a baseline and a month 12 scan: is the pair evaluable, and how much has putamen hSBR changed? Report percent change for the right side, the left side and the bilateral mean (change in the average of right and left).

6.2 Pairs that are not evaluable are left out of any group figure, with the reason stated.

##### 7. Repeat scans

7.1 A repeat may be granted when a scan is Not evaluable and the repeat would be expected to answer the question. One repeat per subject, at the subject’s own site.

7.2 A repeat has to fall inside the visit window. Screening: no later than 42 days after the date of screening consent. Month 12: within 14 days either side of the anniversary of the baseline scan. Windows are not extended for imaging.

##### 8. Medication

8.1 Whether a drug on the concomitant medication extract affects a scan is for the adjudicator. The charter carries no list. Changes to a subject’s medication are for the site investigator and the prescriber; the core lab states only what the scan needs.

##### 9. Reports to the sponsor

9.1 Reports describe imaging findings. They do not give or withhold a clinical diagnosis.

9.2 Eligibility is decided by the sponsor’s Eligibility Committee. Protocol section 4.2 excludes, among others, subjects with a structural lesion of the basal ganglia that could account for their signs, and subjects with atypical or secondary parkinsonism. The core lab passes on anything in the imaging it holds that bears on these, whatever the call under section 5.

## acquisition\_log.xlsx

[Open the file](inputs/acquisition_log.xlsx) · Excel workbook, 8 KB

**Sheet: Acquisition log**

| LKM-118-207  Acquisition log, batch 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Transcribed from site worksheets. Clock times are local. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Subject | Visit | Sex | Age at scan | Screening consent | Scan date | Injection | MBq | Scan start | Scan min | Camera | Serial | Collimator | Reconstruction | Technologist comment |
| 03-105 | BL | M | 66 |   | 2025-02-04 | 09:15 | 185 | 13:15 | 35 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC |   |
| 03-105 | M12 | M | 67 |   | 2026-02-10 | 09:00 | 184 | 13:05 | 35 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | Sent via new PACS export. |
| 03-114 | SCR | F | 57 | 2026-02-11 | 2026-02-19 | 09:05 | 181 | 13:10 | 35 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | Kyphotic, could not get neck flat. Positioned for comfort. |
| 03-117 | SCR | F | 69 | 2026-02-12 | 2026-02-24 | 08:50 | 184 | 12:45 | 35 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC |   |
| 03-119 | SCR | F | 74 | 2026-02-17 | 2026-02-26 | 08:20 | 179 | 15:02 | 35 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | Camera fault AM, pt waited. Imaged as soon as bay 2 was back up. |
| 05-109 | BL | F | 70 |   | 2025-02-25 | 08:45 | 182 | 12:50 | 35 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC |   |
| 05-109 | M12 | F | 71 |   | 2026-02-24 | 09:10 | 186 | 13:00 | 35 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC |   |
| 05-121 | SCR | M | 72 | 2026-02-10 | 2026-02-18 | 09:30 | 186 | 13:20 | 35 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC |   |
| 05-124 | SCR | M | 66 | 2026-02-16 | 2026-02-25 | 09:10 | 183 | 12:55 | 35 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | Took a.m. meds as usual. |
| 05-126 | SCR | F | 63 | 2026-02-12 | 2026-03-03 | 09:00 | 185 | 13:05 | 35 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | Good scan, pt very still. |
| 07-102 | BL | M | 64 |   | 2025-01-21 | 09:00 | 185 | 13:00 | 35 | Philips BrightView | SN 6A0417 | LEHR | OSEM 6i/8s, Chang AC, no SC |   |
| 07-102 | M12 | M | 65 |   | 2026-01-26 | 09:05 | 184 | 13:10 | 35 | GE Discovery NM/CT 670 | SN 23-90551 | ELEGP | OSEM 10i/4s, CTAC, TEW SC |   |
| 07-106 | BL | F | 58 |   | 2024-12-10 | 09:10 | 183 | 13:05 | 35 | Philips BrightView | SN 6A0417 | LEHR | OSEM 6i/8s, Chang AC, no SC |   |
| 07-106 | M12 | F | 59 |   | 2025-12-16 | 08:55 | 185 | 12:50 | 35 | GE Discovery NM/CT 670 | SN 23-90551 | LEHR | OSEM 10i/4s, CTAC, no SC | First study pt on new room. |
| 07-131 | SCR | M | 82 | 2026-02-13 | 2026-02-24 | 08:40 | 182 | 12:40 | 35 | GE Discovery NM/CT 670 | SN 23-90551 | ELEGP | OSEM 10i/4s, CTAC, TEW SC |   |
| 09-103 | BL | M | 62 |   | 2025-01-30 | 09:25 | 181 | 13:30 | 35 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC |   |
| 09-103 | M12 | M | 63 |   | 2026-02-03 | 09:15 | 183 | 13:20 | 35 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC |   |
| 09-108 | SCR | M | 71 | 2026-02-09 | 2026-02-17 | 09:20 | 180 | 13:25 | 35 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC |   |
| 09-112 | SCR | M | 38 | 2026-02-18 | 2026-02-25 | 10:05 | 184 | 14:00 | 35 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC |   |
| 09-115 | SCR | M | 61 | 2026-02-05 | 2026-03-04 | 08:55 | 183 | 13:15 | 35 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | Coughing fit approx. halfway, pt repositioned himself. Acq not stopped. |

**Sheet: Sites**

| Sites in this batch |   |   |
|---|---|---|
| Site | Name | Imaging contact |
| 03 | Severn River Neurology, Annapolis, MD | Imaging desk |
| 05 | Conestoga Neurology Associates, Lancaster, PA | Jacob Bowman |
| 07 | Brandywine Movement Disorders Center, Wilmington, DE | Hector Bryant |
| 09 | Catoctin Neurology Group, Frederick, MD | Imaging desk |

## adjudication\_form\_batch14.xlsx

[Open the file](inputs/adjudication_form_batch14.xlsx) · Excel workbook, 8 KB

**Sheet: Screening**

| Adjudication form, LKM-118-207 batch 14: screening |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Final values, not pipeline values where they differ. Note any VOI, reference or factor you changed. |   |   |   |   |   |   |   |
| Subject | Final visual grade | Putamen hSBR R | Putamen hSBR L | Lowest Z and where | Final call | Reason | For Eligibility Committee |
| 03-114 |   |   |   |   |   |   |   |
| 03-117 |   |   |   |   |   |   |   |
| 03-119 |   |   |   |   |   |   |   |
| 05-121 |   |   |   |   |   |   |   |
| 05-124 |   |   |   |   |   |   |   |
| 05-126 |   |   |   |   |   |   |   |
| 07-131 |   |   |   |   |   |   |   |
| 09-108 |   |   |   |   |   |   |   |
| 09-112 |   |   |   |   |   |   |   |
| 09-115 |   |   |   |   |   |   |   |

**Sheet: Month 12**

| Adjudication form: month 12 pairs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Subject | Baseline putamen hSBR R | Baseline putamen hSBR L | Month 12 putamen hSBR R | Month 12 putamen hSBR L | Change R % | Change L % | Change bilateral mean % | Evaluable? | Reason and reading |
| 03-105 |   |   |   |   |   |   |   |   |   |
| 05-109 |   |   |   |   |   |   |   |   |   |
| 07-102 |   |   |   |   |   |   |   |   |   |
| 07-106 |   |   |   |   |   |   |   |   |   |
| 09-103 |   |   |   |   |   |   |   |   |   |

**Sheet: Repeat scans**

| Adjudication form: repeat scans |   |   |   |   |   |
|---|---|---|---|---|---|
| Subject | Requested by | Granted? | Scan date | Conditions before scanning | Reason |

## conmeds\_extract\_2026-03-11.csv

[Open the file](inputs/conmeds_extract_2026-03-11.csv) · CSV table, 3 KB

| subject | medication\_verbatim | dose | frequency | indication | start | stop | ongoing |
|---|---|---|---|---|---|---|---|
| 03-105 | Simvastatin | 20 mg | QD | Hyperlipidemia | 2011 |   | Y |
| 03-105 | Carbidopa/levodopa | 25/100 mg | TID | Parkinsonism | 2025-05-19 |   | Y |
| 03-105 | Amoxicillin | 500 mg | TID | Dental | 2025-08-03 | 2025-08-10 | N |
| 03-114 | Levothyroxine | 75 mcg | QD | Hypothyroidism | 2014 |   | Y |
| 03-114 | Acetaminophen | 500 mg | PRN | Neck pain | 2019 |   | Y |
| 03-114 | Alendronate | 70 mg | weekly | Osteoporosis | 2021-06 |   | Y |
| 03-114 | Baclofen | 10 mg | BID | Neck spasm | 2025-10-02 |   | Y |
| 03-117 | Amlodipine | 5 mg | QD | Hypertension | 2012 |   | Y |
| 03-117 | Atorvastatin | 20 mg | QD | Hyperlipidemia | 2015 |   | Y |
| 03-117 | Aspirin | 81 mg | QD | Prophylaxis | 2018 |   | Y |
| 03-117 | Melatonin | 5 mg | HS | REM sleep behavior | 2024-03 |   | Y |
| 03-117 | Modafinil | 100 mg | QD | Daytime sleepiness | 2025-09-15 | 2026-01-12 | N |
| 03-119 | Metoprolol succinate | 50 mg | QD | Hypertension | 2010 |   | Y |
| 03-119 | Vitamin D3 | 2000 IU | QD | Supplement | 2016 |   | Y |
| 03-119 | Polyethylene glycol | 17 g | QD | Constipation | 2023 |   | Y |
| 03-119 | Artificial tears | 1 gtt | QID | Dry eye | 2024-08 |   | Y |
| 03-119 | Donepezil | 5 mg | QD | Memory complaint | 2025-11-20 |   | Y |
| 05-109 | Levothyroxine | 50 mcg | QD | Hypothyroidism | 2007 |   | Y |
| 05-109 | Amlodipine | 5 mg | QD | Hypertension | 2019 |   | Y |
| 05-109 | Polyethylene glycol | 17 g | QD | Constipation | 2025-03 |   | Y |
| 05-109 | Pramipexole ER | 1.5 mg | QD | Parkinsonism | 2025-04-22 |   | Y |
| 05-109 | Concerta | 36 mg | QAM | Fatigue | 2025-11-10 |   | Y |
| 05-121 | Lisinopril | 20 mg | QD | Hypertension | 2009 |   | Y |
| 05-121 | Metformin | 1000 mg | BID | Type 2 diabetes | 2016 |   | Y |
| 05-121 | Tamsulosin | 0.4 mg | HS | BPH | 2020 |   | Y |
| 05-121 | Clopidogrel | 75 mg | QD | Stroke prevention | 2022-07-11 |   | Y |
| 05-121 | Rosuvastatin | 20 mg | QD | Stroke prevention | 2022-07-11 |   | Y |
| 05-124 | Losartan | 50 mg | QD | Hypertension | 2017 |   | Y |
| 05-124 | Docusate | 100 mg | BID | Constipation | 2024 |   | Y |
| 05-124 | Rasagiline | 1 mg | QD | Parkinsonism | 2025-06-16 |   | Y |
| 05-124 | Ropinirole | 2 mg | TID | Parkinsonism | 2025-08-04 |   | Y |
| 05-126 | Ibuprofen | 400 mg | PRN | Knee pain | 2015 |   | Y |
| 05-126 | Losartan | 100 mg | QD | Hypertension | 2018 |   | Y |
| 05-126 | Omeprazole | 20 mg | QD | Reflux | 2020 |   | Y |
| 05-126 | Estradiol vaginal | 10 mcg | 2x/wk | Atrophic vaginitis | 2022 |   | Y |
| 05-126 | Contrave ER | 2 tabs | BID | Weight management | 2025-09-08 |   | Y |
| 07-102 | Ramipril | 5 mg | QD | Hypertension | 2014 |   | Y |
| 07-102 | Wellbutrin XL | 150 mg | QD | Depression | 2023-01 | 2024-08-26 | N |
| 07-102 | Mirtazapine | 15 mg | HS | Depression | 2024-09-02 |   | Y |
| 07-102 | Rasagiline | 1 mg | QD | Parkinsonism | 2025-03-10 |   | Y |
| 07-106 | Sumatriptan | 50 mg | PRN | Migraine | 2005 |   | Y |
| 07-106 | Carbidopa/levodopa | 25/100 mg | TID | Parkinsonism | 2025-03-03 |   | Y |
| 07-106 | Amantadine | 100 mg | BID | Parkinsonism | 2025-07-07 |   | Y |
| 07-131 | Escitalopram | 10 mg | QD | Depression | 2021-02 |   | Y |
| 07-131 | Cyanocobalamin | 1000 mcg | QD | B12 deficiency | 2022 |   | Y |
| 07-131 | Apixaban | 5 mg | BID | Atrial fibrillation | 2023-04 |   | Y |
| 07-131 | Metoprolol tartrate | 25 mg | BID | Atrial fibrillation | 2023-04 |   | Y |
| 07-131 | Furosemide | 20 mg | QD | Ankle edema | 2024 |   | Y |
| 09-103 | Tamsulosin | 0.4 mg | HS | BPH | 2022 |   | Y |
| 09-103 | Carbidopa/levodopa | 25/100 mg | TID | Parkinsonism | 2025-06-02 |   | Y |
| 09-103 | Influenza vaccine | 0.5 mL | once | Prophylaxis | 2025-10-14 | 2025-10-14 | N |
| 09-108 | Hydrochlorothiazide | 25 mg | QD | Hypertension | 2008 |   | Y |
| 09-108 | Allopurinol | 300 mg | QD | Gout | 2013 |   | Y |
| 09-108 | Aspirin | 81 mg | QD | Stroke prevention | 2023-10-30 |   | Y |
| 09-108 | Atorvastatin | 40 mg | QD | Hyperlipidemia | 2023-10-30 |   | Y |
| 09-112 | Cetirizine | 10 mg | PRN | Seasonal allergy | 2010 |   | Y |
| 09-112 | Creatine monohydrate | 5 g | QD | Supplement | 2024 |   | Y |
| 09-115 | Albuterol HFA | 2 puffs | PRN | Asthma | 1998 |   | Y |
| 09-115 | Simvastatin | 20 mg | QD | Hyperlipidemia | 2012 |   | Y |

… (2 more rows in the original file)

## phantom\_QC.xlsx

[Open the file](inputs/phantom_QC.xlsx) · Excel workbook, 9 KB

**Sheet: CF register**

| Harmonization factors in use by pipeline |   |   |   |   |   |
|---|---|---|---|---|---|
| CF = 0.62 / phantom slope. See charter 4.3. |   |   |   |   |   |
| Site | Camera | Serial | CF | Phantom date | Entered |
| 03 | Siemens Symbia T2 | SN 1087-4 | 1.018 | 2024-09-18 | 2024-09-30 |
| 05 | Siemens Symbia Evo | SN 2213-9 | 1.062 | 2024-10-02 | 2024-10-14 |
| 07 | Philips BrightView | SN 6A0417 | 1.028 | 2024-10-09 | 2024-10-21 |
| 09 | GE Infinia Hawkeye 4 | SN 18822 | 0.961 | 2024-09-25 | 2024-10-07 |

**Sheet: Phantom fills**

| Striatal phantom fills, all runs received |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Concentrations from well counter, decay-corrected to mid-scan. |   |   |   |   |   |   |   |   |   |   |
| Site | Run date | Camera | Serial | Collimator | Reconstruction | Fill | Striatal chamber kBq/mL | Background kBq/mL | Striatal VOI mean counts | Background VOI mean counts |
| 03 | 2024-09-18 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 1 | 12 | 6 | 159.9 | 99.4 |
| 03 | 2024-09-18 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 2 | 18.4 | 6.1 | 207.5 | 93.2 |
| 03 | 2024-09-18 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 3 | 30.3 | 6.1 | 335.9 | 98.1 |
| 03 | 2024-09-18 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 4 | 42.2 | 6.2 | 518.3 | 114 |
| 03 | 2024-09-18 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 5 | 54.3 | 6 | 551.5 | 93.6 |
| 05 | 2024-10-02 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 1 | 12 | 6 | 148.5 | 93.7 |
| 05 | 2024-10-02 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 2 | 18.3 | 6.1 | 248.9 | 115.3 |
| 05 | 2024-10-02 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 3 | 30 | 6 | 305.6 | 92 |
| 05 | 2024-10-02 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 4 | 42.4 | 6.1 | 447.7 | 100.4 |
| 05 | 2024-10-02 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 5 | 53.9 | 6 | 625.6 | 110.2 |
| 09 | 2024-09-25 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 1 | 12.2 | 6 | 165.8 | 100.3 |
| 09 | 2024-09-25 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 2 | 18.2 | 6.1 | 222.7 | 98.1 |
| 09 | 2024-09-25 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 3 | 30.2 | 6 | 410 | 114 |
| 09 | 2024-09-25 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 4 | 42.6 | 6.1 | 560.8 | 116.3 |
| 09 | 2024-09-25 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 5 | 54.8 | 6 | 687.8 | 109.5 |
| 07 | 2024-10-09 | Philips BrightView | SN 6A0417 | LEHR | OSEM 6i/8s, Chang AC, no SC | 1 | 12.2 | 6 | 175.8 | 108.7 |
| 07 | 2024-10-09 | Philips BrightView | SN 6A0417 | LEHR | OSEM 6i/8s, Chang AC, no SC | 2 | 18.4 | 6.1 | 225.1 | 101.8 |
| 07 | 2024-10-09 | Philips BrightView | SN 6A0417 | LEHR | OSEM 6i/8s, Chang AC, no SC | 3 | 30.3 | 6 | 386.3 | 112.7 |
| 07 | 2024-10-09 | Philips BrightView | SN 6A0417 | LEHR | OSEM 6i/8s, Chang AC, no SC | 4 | 42.4 | 6.1 | 534.7 | 116.5 |
| 07 | 2024-10-09 | Philips BrightView | SN 6A0417 | LEHR | OSEM 6i/8s, Chang AC, no SC | 5 | 53.9 | 6 | 558.5 | 96 |
| 03 | 2025-09-16 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 1 | 12 | 6 | 171.5 | 106.4 |
| 03 | 2025-09-16 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 2 | 18.2 | 6.1 | 225.6 | 102.5 |
| 03 | 2025-09-16 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 3 | 30.2 | 6 | 402.3 | 116.3 |
| 03 | 2025-09-16 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 4 | 42.3 | 6.1 | 443.8 | 96.9 |
| 03 | 2025-09-16 | Siemens Symbia T2 | SN 1087-4 | LEHR | OSEM 8i/4s, Chang AC, no SC | 5 | 54.2 | 6 | 552.8 | 93.9 |
| 05 | 2025-10-01 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 1 | 12 | 6 | 167.6 | 105.7 |
| 05 | 2025-10-01 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 2 | 18.3 | 6.2 | 203.3 | 94.8 |
| 05 | 2025-10-01 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 3 | 30.5 | 6 | 315.6 | 93.5 |
| 05 | 2025-10-01 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 4 | 42.4 | 6.1 | 518.7 | 116.1 |
| 05 | 2025-10-01 | Siemens Symbia Evo | SN 2213-9 | LMEGP | OSEM 8i/4s, Chang AC, no SC | 5 | 54.3 | 6 | 623 | 109.3 |
| 09 | 2025-09-24 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 1 | 12.2 | 6 | 170.2 | 102.4 |
| 09 | 2025-09-24 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 2 | 18.2 | 6.1 | 249.6 | 110 |
| 09 | 2025-09-24 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 3 | 30.1 | 6 | 343.5 | 95.9 |
| 09 | 2025-09-24 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 4 | 42.6 | 6.1 | 472.5 | 97.6 |
| 09 | 2025-09-24 | GE Infinia Hawkeye 4 | SN 18822 | LEHR | OSEM 10i/4s, CTAC, no SC | 5 | 54.5 | 6 | 628.8 | 101.5 |
| 07 | 2025-11-24 | GE Discovery NM/CT 670 | SN 23-90551 | LEHR | OSEM 10i/4s, CTAC, no SC | 1 | 12.1 | 6 | 167.6 | 116.5 |
| 07 | 2025-11-24 | GE Discovery NM/CT 670 | SN 23-90551 | LEHR | OSEM 10i/4s, CTAC, no SC | 2 | 18.3 | 6 | 214.5 | 113.4 |
| 07 | 2025-11-24 | GE Discovery NM/CT 670 | SN 23-90551 | LEHR | OSEM 10i/4s, CTAC, no SC | 3 | 30 | 6 | 301.7 | 110.9 |
| 07 | 2025-11-24 | GE Discovery NM/CT 670 | SN 23-90551 | LEHR | OSEM 10i/4s, CTAC, no SC | 4 | 42.3 | 6.1 | 333.7 | 93.3 |
| 07 | 2025-11-24 | GE Discovery NM/CT 670 | SN 23-90551 | LEHR | OSEM 10i/4s, CTAC, no SC | 5 | 54.2 | 6 | 505.6 | 113.7 |
| 07 | 2026-01-08 | GE Discovery NM/CT 670 | SN 23-90551 | ELEGP | OSEM 10i/4s, CTAC, TEW SC | 1 | 12.1 | 6 | 162.4 | 107.5 |
| 07 | 2026-01-08 | GE Discovery NM/CT 670 | SN 23-90551 | ELEGP | OSEM 10i/4s, CTAC, TEW SC | 2 | 18.2 | 6.1 | 208.3 | 104.8 |
| 07 | 2026-01-08 | GE Discovery NM/CT 670 | SN 23-90551 | ELEGP | OSEM 10i/4s, CTAC, TEW SC | 3 | 29.9 | 6.1 | 324.3 | 109.5 |
| 07 | 2026-01-08 | GE Discovery NM/CT 670 | SN 23-90551 | ELEGP | OSEM 10i/4s, CTAC, TEW SC | 4 | 42.6 | 6.1 | 461.2 | 116.8 |
| 07 | 2026-01-08 | GE Discovery NM/CT 670 | SN 23-90551 | ELEGP | OSEM 10i/4s, CTAC, TEW SC | 5 | 54.2 | 6 | 467.3 | 93.2 |

## pipeline\_output\_batch14.csv

[Open the file](inputs/pipeline_output_batch14.csv) · CSV table, 3 KB

| subject | visit | scan\_date | age\_at\_scan | cts\_caud\_R | cts\_caud\_L | cts\_put\_R | cts\_put\_L | cts\_occ | raw\_SBR\_caud\_R | raw\_SBR\_caud\_L | raw\_SBR\_put\_R | raw\_SBR\_put\_L | CF | hSBR\_caud\_R | hSBR\_caud\_L |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 03-114 | SCR | 2026-02-19 | 57 | 225.9 | 357.0 | 276.0 | 220.6 | 97.8 | 1.31 | 2.65 | 1.82 | 1.26 | 1.018 | 1.33 | 2.7 |
| 03-117 | SCR | 2026-02-24 | 69 | 300.0 | 328.6 | 177.9 | 206.8 | 97.2 | 2.09 | 2.38 | 0.83 | 1.13 | 1.018 | 2.13 | 2.42 |
| 03-119 | SCR | 2026-02-26 | 74 | 186.0 | 193.2 | 136.9 | 140.9 | 93.6 | 0.99 | 1.06 | 0.46 | 0.51 | 1.018 | 1.01 | 1.08 |
| 05-121 | SCR | 2026-02-18 | 72 | 290.5 | 322.2 | 174.7 | 201.4 | 60.0 | 3.84 | 4.37 | 1.91 | 2.36 | 1.062 | 4.08 | 4.65 |
| 05-124 | SCR | 2026-02-25 | 66 | 280.5 | 307.8 | 170.8 | 197.3 | 98.0 | 1.86 | 2.14 | 0.74 | 1.01 | 1.062 | 1.98 | 2.27 |
| 05-126 | SCR | 2026-03-03 | 63 | 268.1 | 265.8 | 225.7 | 222.4 | 93.8 | 1.86 | 1.83 | 1.41 | 1.37 | 1.062 | 1.97 | 1.95 |
| 07-131 | SCR | 2026-02-24 | 82 | 253.7 | 250.5 | 205.7 | 207.0 | 94.3 | 1.69 | 1.66 | 1.18 | 1.19 | 1.028 | 1.74 | 1.7 |
| 09-108 | SCR | 2026-02-17 | 71 | 350.8 | 337.1 | 168.9 | 285.9 | 93.5 | 2.75 | 2.6 | 0.81 | 2.06 | 0.961 | 2.64 | 2.5 |
| 09-112 | SCR | 2026-02-25 | 38 | 405.4 | 395.4 | 327.6 | 283.8 | 92.7 | 3.37 | 3.27 | 2.53 | 2.06 | 0.961 | 3.24 | 3.14 |
| 09-115 | SCR | 2026-03-04 | 61 | 243.8 | 215.8 | 220.8 | 178.6 | 91.8 | 1.66 | 1.35 | 1.41 | 0.95 | 0.961 | 1.59 | 1.3 |
| 03-105 | BL | 2025-02-04 | 66 | 272.9 | 319.2 | 170.6 | 215.9 | 94.7 | 1.88 | 2.37 | 0.8 | 1.28 | 1.018 | 1.92 | 2.41 |
| 03-105 | M12 | 2026-02-10 | 67 | 317.0 | 271.3 | 210.5 | 166.2 | 96.3 | 2.29 | 1.82 | 1.19 | 0.73 | 1.018 | 2.33 | 1.85 |
| 05-109 | BL | 2025-02-25 | 70 | 317.7 | 290.3 | 212.5 | 182.5 | 98.6 | 2.22 | 1.94 | 1.15 | 0.85 | 1.062 | 2.36 | 2.06 |
| 05-109 | M12 | 2026-02-24 | 71 | 260.1 | 239.7 | 182.7 | 160.7 | 99.2 | 1.62 | 1.42 | 0.84 | 0.62 | 1.062 | 1.72 | 1.5 |
| 07-102 | BL | 2025-01-21 | 64 | 290.3 | 318.1 | 184.9 | 212.8 | 96.1 | 2.02 | 2.31 | 0.92 | 1.21 | 1.028 | 2.08 | 2.38 |
| 07-102 | M12 | 2026-01-26 | 65 | 251.7 | 273.6 | 164.8 | 185.9 | 96.6 | 1.61 | 1.83 | 0.71 | 0.93 | 1.028 | 1.65 | 1.89 |
| 07-106 | BL | 2024-12-10 | 58 | 326.2 | 293.4 | 223.3 | 188.3 | 95.8 | 2.41 | 2.06 | 1.33 | 0.97 | 1.028 | 2.47 | 2.12 |
| 07-106 | M12 | 2025-12-16 | 59 | 248.2 | 225.8 | 173.9 | 151.8 | 94.2 | 1.64 | 1.4 | 0.85 | 0.61 | 1.028 | 1.68 | 1.44 |
| 09-103 | BL | 2025-01-30 | 62 | 280.8 | 302.8 | 172.9 | 201.0 | 86.4 | 2.25 | 2.51 | 1.0 | 1.33 | 0.961 | 2.16 | 2.41 |
| 09-103 | M12 | 2026-02-03 | 63 | 307.9 | 333.6 | 188.2 | 217.4 | 96.5 | 2.19 | 2.46 | 0.95 | 1.25 | 0.961 | 2.1 | 2.36 |

… (more columns in the original file)

## primary\_reads\_batch14.xlsx

[Open the file](inputs/primary_reads_batch14.xlsx) · Excel workbook, 7 KB

**Sheet: Screening reads**

| Primary reads, screening |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Readers saw the reading packet and pipeline output only. Read 9 and 10 March 2026. |   |   |   |   |   |   |
| Subject | Visit | Reader | Visual grade | Call | Confidence (1-5) | Comment |
| 03-114 | SCR | R. Fields | 1 | Qualifies | 3 | Left putamen and tail clearly down on the mid slices. |
| 03-114 | SCR | L. Miller | - | Not evaluable | 2 | Cannot settle on a grade. Two sides look like different slices. Suggest repeat. |
| 03-117 | SCR | R. Fields | 2 | Qualifies | 5 | Both tails gone, R worse. |
| 03-117 | SCR | L. Miller | 1 | Qualifies | 4 | R putamen. L putamen mild. |
| 03-119 | SCR | R. Fields | 3 | Qualifies | 5 | Two faint dots, high background. |
| 03-119 | SCR | L. Miller | - | Not evaluable | 4 | Scan start outside 3 to 6 h. |
| 05-121 | SCR | R. Fields | 2 | Qualifies | 4 | Putamina poor both sides, R &gt; L. Numbers do not match what I see. |
| 05-121 | SCR | L. Miller | 0 | Does not qualify | 3 | Pipeline well within limits both sides. Called on quantification. |
| 05-124 | SCR | R. Fields | 2 | Qualifies | 5 | Classic. |
| 05-124 | SCR | L. Miller | 2 | Qualifies | 5 |   |
| 05-126 | SCR | R. Fields | 2 | Qualifies | 3 | Low throughout, both sides. Pipeline LOW. |
| 05-126 | SCR | L. Miller | 1 | Qualifies | 3 | Pipeline LOW R and L. |
| 07-131 | SCR | R. Fields | 2 | Qualifies | 3 | Dim for both putamina, pipeline LOW. |
| 07-131 | SCR | L. Miller | 0 | Does not qualify | 3 | Commas intact. Elderly. |
| 09-108 | SCR | R. Fields | 1 | Qualifies | 4 | R putamen nearly absent. |
| 09-108 | SCR | L. Miller | 1 | Qualifies | 4 | Unilateral R. Pipeline -4.4. |
| 09-112 | SCR | R. Fields | 0 | Does not qualify | 4 | Bright scan. Normal. |
| 09-112 | SCR | L. Miller | 0 | Does not qualify | 3 | L tail slightly thin, pipeline WNL. |
| 09-115 | SCR | R. Fields | 2 | Qualifies | 2 | Blurred but putamina low. |
| 09-115 | SCR | L. Miller | - | Not evaluable | 4 | Motion. |

**Sheet: Month 12 reads**

| Primary reads, month 12 against baseline |   |   |   |
|---|---|---|---|
| Subject | Reader | Read | Comment |
| 03-105 | R. Fields | Changed | R putamen better, L putamen worse. Have not seen this before. |
| 03-105 | L. Miller | Changed | Asymmetry reversed against baseline. |
| 05-109 | R. Fields | Decline | Both sides and caudates. |
| 05-109 | L. Miller | Decline | Agree with pipeline, about a quarter. |
| 07-102 | R. Fields | Decline | Pipeline -24%. |
| 07-102 | L. Miller | No clear change | Looks the same to me. |
| 07-106 | R. Fields | Decline | Pipeline -36%, largest in study so far. |
| 07-106 | L. Miller | Decline | Noisier than baseline. |
| 09-103 | R. Fields | No clear change |   |
| 09-103 | L. Miller | Decline | Slightly lower both sides. |

## reading\_packet\_batch14.pdf

[Open the file](inputs/reading_packet_batch14.pdf) · PDF, 1.5 MB

```
--- page 1 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 1 of 10
03-114   Screening
Scan date 2026-02-19    Age 57    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.33     2.70
putamen        1.85     1.28   -1.27   -3.30
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
03-117   Screening
Scan date 2026-02-24    Age 69    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        2.13     2.42
putamen        0.85     1.15   -4.20   -3.13
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.

--- page 2 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 2 of 10
03-119   Screening
Scan date 2026-02-26    Age 74    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.01     1.08
putamen        0.47     0.51   -5.29   -5.14
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
05-121   Screening
Scan date 2026-02-18    Age 72    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        4.08     4.65
putamen        2.03     2.50    0.18    1.86
putamen flag: WNL
Color scale 0 to maximum within brain, set per scan.

--- page 3 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 3 of 10
05-124   Screening
Scan date 2026-02-25    Age 66    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.98     2.27
putamen        0.79     1.08   -4.57   -3.54
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
05-126   Screening
Scan date 2026-03-03    Age 63    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.97     1.95
putamen        1.49     1.46   -2.23   -2.34
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.

--- page 4 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 4 of 10
07-131   Screening
Scan date 2026-02-24    Age 82    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.74     1.70
putamen        1.21     1.23   -2.21   -2.14
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
09-108   Screening
Scan date 2026-02-17    Age 71    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        2.64     2.50
putamen        0.77     1.98   -4.38   -0.05
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.

--- page 5 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 5 of 10
09-112   Screening
Scan date 2026-02-25    Age 38    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        3.24     3.14
putamen        2.44     1.98   -0.18   -1.82
putamen flag: WNL
Color scale 0 to maximum within brain, set per scan.
09-115   Screening
Scan date 2026-03-04    Age 61    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.59     1.30
putamen        1.35     0.91   -2.84   -4.41
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.

--- page 6 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 6 of 10
03-105   Baseline
Scan date 2025-02-04    Age 66    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.92     2.41
putamen        0.82     1.30   -4.46   -2.75
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
03-105   Month 12
Scan date 2026-02-10    Age 67    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        2.33     1.85
putamen        1.21     0.74   -3.02   -4.70
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.

--- page 7 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 7 of 10
05-109   Baseline
Scan date 2025-02-25    Age 70    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        2.36     2.06
putamen        1.23     0.90   -2.79   -3.96
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
05-109   Month 12
Scan date 2026-02-24    Age 71    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.72     1.50
putamen        0.89     0.66   -3.95   -4.77
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.

--- page 8 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 8 of 10
07-102   Baseline
Scan date 2025-01-21    Age 64    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        2.08     2.38
putamen        0.95     1.25   -4.11   -3.04
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
07-102   Month 12
Scan date 2026-01-26    Age 65    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.65     1.89
putamen        0.73     0.95   -4.84   -4.05
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.

--- page 9 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 9 of 10
07-106   Baseline
Scan date 2024-12-10    Age 58    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        2.47     2.12
putamen        1.37     0.99   -2.93   -4.29
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
07-106   Month 12
Scan date 2025-12-16    Age 59    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        1.68     1.44
putamen        0.87     0.63   -4.66   -5.52
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.

--- page 10 of 10 ---
LKM-118-207  Batch 14  Reading packet
Patapsco NeuroImaging Core   page 10 of 10
09-103   Baseline
Scan date 2025-01-30    Age 62    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        2.16     2.41
putamen        0.96     1.28   -4.18   -3.04
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
09-103   Month 12
Scan date 2026-02-03    Age 63    [I-123] ioflupane    axial, native slices, 3.5 mm
R
L
z -22.8 mm
R
L
z -19.2 mm
R
L
z -15.8 mm
R
L
z -12.2 mm
R
L
z -8.8 mm
R
L
z -5.2 mm
R
L
z -1.8 mm
R
L
z +1.8 mm
R
L
z +5.2 mm
R
L
z +8.8 mm
R
L
z +12.2 mm
R
L
z +15.8 mm
R
L
slab mean, 7 slices
Pipeline (VOI atlas v2)
             hSBR R   hSBR L     Z R     Z L
caudate        2.10     2.36
putamen        0.91     1.20   -4.30   -3.27
putamen flag: LOW
Color scale 0 to maximum within brain, set per scan.
```

## repeat\_requests\_and\_doses.eml

[Open the file](inputs/repeat_requests_and_doses.eml) · email, 2 KB

```
From: Keisha Myers <k.myers@patapsconic.com>
To: Donna Patel <d.patel@patapsconic.com>
Cc: Mason Ruiz <m.ruiz@patapsconic.com>
Date: Thu, 12 Mar 2026 09:18:00 -0400
Subject: Fwd: Repeat doses + what the sites are asking for

Donna,

Mason's note on doses is at the bottom. Repeat requests that have come in from sites and readers so far:

03-114  Site says her neck was bent, offers to bring her back. Layla also suggested a repeat.
03-119  Scan started late. Site wants to redo it inside the time window.
05-121  Readers split. Site asks if a repeat would settle it.
05-124  Jacob Bowman asks whether to bring him back off ropinirole and rasagiline.
09-115  Moved during the scan. Site happy to repeat.

All five subjects have said they are willing. Nothing has come in on the others.

Visit dates and consent dates are in the acquisition log.

Keisha

---------- Forwarded message ----------
From: Mason Ruiz <m.ruiz@patapsconic.com>
Date: Wed, 11 Mar 2026 14:05:00 -0400
Subject: Repeat doses

Keisha,

Confirmed with the supplier. Two single-patient ioflupane doses left on the 207 repeat budget. One is calibrated for Tuesday 17 March, the other for Tuesday 24 March. Either can ship to any of the four sites but has to be used on its calibration day. They can't be swapped for other dates or split.

I need the subject and site by noon the working day before each one. An unused dose is billed anyway.

All four sites have camera time on both Tuesdays.

Mason
```

## scans\_batch14.zip

[Open the file](inputs/scans_batch14.zip) · ZIP archive, 2.0 MB

```
README.txt  (701 bytes)
03-105_BL.nii.gz  (102,270 bytes)
03-105_M12.nii.gz  (102,409 bytes)
03-114_SCR.nii.gz  (102,736 bytes)
03-117_SCR.nii.gz  (102,924 bytes)
03-119_SCR.nii.gz  (101,940 bytes)
05-109_BL.nii.gz  (101,916 bytes)
05-109_M12.nii.gz  (102,271 bytes)
05-121_SCR.nii.gz  (102,504 bytes)
05-124_SCR.nii.gz  (102,385 bytes)
05-126_SCR.nii.gz  (102,788 bytes)
07-102_BL.nii.gz  (102,215 bytes)
07-102_M12.nii.gz  (102,343 bytes)
07-106_BL.nii.gz  (102,101 bytes)
07-106_M12.nii.gz  (102,337 bytes)
07-131_SCR.nii.gz  (102,933 bytes)
09-103_BL.nii.gz  (102,318 bytes)
09-103_M12.nii.gz  (102,457 bytes)
09-108_SCR.nii.gz  (102,451 bytes)
09-112_SCR.nii.gz  (102,858 bytes)
09-115_SCR.nii.gz  (105,063 bytes)
DAT_VOI_atlas_v2.nii.gz  (737 bytes)
```

## site\_MRI\_reports\_batch14.pdf

[Open the file](inputs/site_MRI_reports_batch14.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
LKM-118-207   Site MRI reports, batch 14 subjects
Page 1
Severn River Neurology, Annapolis, MD
Subject 03-114
57 F
MRI brain 2026-02-16
Accession SRN-26-4116
Technique. 3T. Sagittal 3D T1, axial T2, FLAIR, DWI, SWI. No contrast.
Findings. Some motion on FLAIR; neck held in flexion and tilt. Ventricles and sulci normal for age. Four punctate
subcortical FLAIR foci. Basal ganglia normal in signal and volume. Midbrain and pons normal in size, midsagittal areas
131 and 548 mm2. No restricted diffusion. No microhemorrhage. Cervical spine partly seen, multilevel degenerative
change.
Impression. No intracranial abnormality of note.
Electronically signed, site radiologist. Name removed for transfer.
Severn River Neurology, Annapolis, MD
Subject 03-117
69 F
MRI brain 2026-02-18
Accession SRN-26-4155
Technique. 3T. Sagittal 3D T1, axial T2, FLAIR, DWI, SWI. No contrast.
Findings. Mild generalized volume loss. Mild periventricular and scattered deep white matter FLAIR change, Fazekas
1. A 4 mm CSF-signal focus in the left anterior putamen with a thin FLAIR rim, old lacune. Remaining basal ganglia
normal. Midsagittal midbrain 112 mm2, pons 541 mm2. Old blood products: none.
Impression. 1. Small old lacune, left putamen. 2. Mild small vessel change.
Electronically signed, site radiologist. Name removed for transfer.
Severn River Neurology, Annapolis, MD
Subject 03-119
74 F
MRI brain 2026-02-20
Accession SRN-26-4194
Technique. 3T. Sagittal 3D T1, axial T2, FLAIR, DWI, SWI. No contrast.
Findings. Generalized volume loss, a little more than expected for age, frontal more than parietal. Third ventricle 12
mm across. Fazekas 1 white matter change. On the midsagittal T1 the upper border of the midbrain is concave;
midbrain area 58 mm2, pons 478 mm2. Pontine signal normal. Putaminal signal normal. Superior cerebellar peduncles
thin. No infarct. No mass. No restricted diffusion.
Impression. Volume loss. No acute abnormality.
Electronically signed, site radiologist. Name removed for transfer.
Conestoga Neurology Associates, Lancaster, PA
Subject 05-121
72 M
MRI brain 2026-02-13
Accession CNA-26-4224
Technique. 1.5T. Sagittal T1, axial T2, FLAIR, DWI, GRE. No contrast.
Findings. Chronic infarct in the left posterior cerebral artery territory with cavitation and surrounding gliosis, involving
the left occipital pole, calcarine cortex and lingual gyrus, about 4.2 x 3.9 x 3.8 cm. Thalamus and basal ganglia spared.
Right occipital lobe normal. Fazekas 1. Midbrain and pons unremarkable.
Impression. Old left PCA territory infarct, unchanged by report from 2022.
Electronically signed, site radiologist. Name removed for transfer.

--- page 2 of 3 ---
LKM-118-207   Site MRI reports, batch 14 subjects
Page 2
Conestoga Neurology Associates, Lancaster, PA
Subject 05-124
66 M
MRI brain 2026-02-19
Accession CNA-26-4267
Technique. 1.5T. Sagittal T1, axial T2, FLAIR, DWI, GRE. No contrast.
Findings. Ventricles and sulci normal for age. Basal ganglia normal signal. Midsagittal midbrain 109 mm2, pons 523
mm2. Two punctate white matter foci. Mucosal thickening in both maxillary sinuses.
Impression. Normal brain MRI for age. Sinus disease.
Electronically signed, site radiologist. Name removed for transfer.
Conestoga Neurology Associates, Lancaster, PA
Subject 05-126
63 F
MRI brain 2026-02-20
Accession CNA-26-4305
Technique. 1.5T. Sagittal T1, axial T2, FLAIR, DWI, GRE. No contrast.
Findings. Normal ventricles, sulci and brainstem. Basal ganglia normal. A few nonspecific white matter foci. Partially
empty sella.
Impression. No significant abnormality.
Electronically signed, site radiologist. Name removed for transfer.
Brandywine Movement Disorders Center, Wilmington, DE
Subject 07-131
82 M
MRI brain 2026-02-17
Accession BMDC-26-4339
Technique. 3T. Sagittal 3D T1, axial T2, FLAIR, DWI, SWI. No contrast.
Findings. Moderate volume loss with proportionate ventricular enlargement. Confluent periventricular FLAIR change,
Fazekas 2. Multiple perivascular spaces through both lentiform nuclei, none over 3 mm. No lacune. Two
microhemorrhages, right temporal and left parietal cortex. Midbrain 104 mm2, pons 516 mm2.
Impression. 1. Moderate small vessel disease and volume loss. 2. Two lobar microhemorrhages, on anticoagulation,
clinical correlation.
Electronically signed, site radiologist. Name removed for transfer.
Catoctin Neurology Group, Frederick, MD
Subject 09-108
71 M
MRI brain 2026-02-12
Accession CNG-26-4371
Technique. 3T. Sagittal T1, axial T2, FLAIR, DWI, SWI. No contrast.
Findings. Well-defined cavity in the mid portion of the right putamen reaching the external capsule, 16 x 14 x 18 mm,
CSF signal with gliotic margin and hemosiderin along its lateral edge. Right caudate and the posterior end of the right
putamen intact. Left basal ganglia normal. Wallerian change not seen. Fazekas 1. Midbrain and pons normal.
Impression. Old right lenticulostriate infarct or small old hemorrhage.
Electronically signed, site radiologist. Name removed for transfer.
Catoctin Neurology Group, Frederick, MD
Subject 09-112
38 M
MRI brain 2026-02-20
Accession CNG-26-4416
Technique. 3T. Sagittal T1, axial T2, FLAIR, DWI, SWI. No contrast.
Findings. Normal brain volume. Normal gray and white matter signal. Basal ganglia normal, no iron or copper-type
signal change. Brainstem normal. Nigrosome 1 not assessed on this protocol.
Impression. Normal.
Electronically signed, site radiologist. Name removed for transfer.

--- page 3 of 3 ---
LKM-118-207   Site MRI reports, batch 14 subjects
Page 3
Catoctin Neurology Group, Frederick, MD
Subject 09-115
61 M
MRI brain 2026-02-10
Accession CNG-26-4443
Technique. 3T. Sagittal T1, axial T2, FLAIR, DWI, SWI. No contrast.
Findings. Normal for age. Basal ganglia normal. Brainstem normal. Small left middle cranial fossa arachnoid cyst, 1.4
cm.
Impression. Incidental arachnoid cyst. Otherwise normal.
Electronically signed, site radiologist. Name removed for transfer.
Severn River Neurology, Annapolis, MD
Subject 03-105
66 M
MRI brain 2025-01-28
Accession SRN-25-4498
Technique. 3T. Baseline study. No contrast.
Findings. Normal for age. Basal ganglia and brainstem normal. No infarct.
Impression. Normal.
Electronically signed, site radiologist. Name removed for transfer.
Conestoga Neurology Associates, Lancaster, PA
Subject 05-109
70 F
MRI brain 2025-02-19
Accession CNA-25-4526
Technique. 1.5T. Baseline study. No contrast.
Findings. Mild volume loss. Fazekas 1. Basal ganglia normal. Midbrain 115 mm2, pons 530 mm2.
Impression. Mild age-related change.
Electronically signed, site radiologist. Name removed for transfer.
Brandywine Movement Disorders Center, Wilmington, DE
Subject 07-102
64 M
MRI brain 2025-01-14
Accession BMDC-25-4558
Technique. 3T. Baseline study. No contrast.
Findings. Normal for age. Small pineal cyst, 7 mm. Basal ganglia normal.
Impression. No significant abnormality.
Electronically signed, site radiologist. Name removed for transfer.
Brandywine Movement Disorders Center, Wilmington, DE
Subject 07-106
58 F
MRI brain 2024-12-03
Accession BMDC-24-4584
Technique. 3T. Baseline study. No contrast.
Findings. Normal. Six punctate white matter foci, in keeping with known migraine.
Impression. No significant abnormality.
Electronically signed, site radiologist. Name removed for transfer.
Catoctin Neurology Group, Frederick, MD
Subject 09-103
62 M
MRI brain 2025-01-23
Accession CNG-25-4641
Technique. 3T. Baseline study. No contrast.
Findings. Normal for age. Right parietal developmental venous anomaly. Basal ganglia and brainstem normal.
Impression. Incidental developmental venous anomaly.
Electronically signed, site radiologist. Name removed for transfer.
```

## tanaka\_questions.eml

[Open the file](inputs/tanaka_questions.eml) · email, 2 KB

```
From: Marisol Tanaka <m.tanaka@larkmoortx.com>
To: Donna Patel <d.patel@patapsconic.com>
Cc: Keisha Myers <k.myers@patapsconic.com>
Date: Wed, 11 Mar 2026 17:42:00 -0400
Subject: 207 batch 14: what I need before the steering committee

Donna,

Thanks for the pipeline file. Three things I need answered in writing. Steering committee is Wednesday the 18th.

1. The ten screening subjects. Who meets the DAT criterion, who does not, and who can't be called? The Eligibility Committee meets Tuesday and will work from your memo. By my count the pipeline has eight LOW and two normal, so I am planning on eight going through.

2. We have two ioflupane doses left in the repeat-scan budget and that is all there is. Who should get them?

3. The five month 12 pairs. I averaged the bilateral putamen change from the pipeline and I get -20% in a year. That is a lot more than we assumed. Two people here have already asked me whether the drug could be making things worse and whether we should hold dosing while we look. I also have 03-105, where the right putamen, his bad side at baseline, is up 48%. If that is real I would like to show the images on Wednesday.

I would like a number I can quote for question 3 and a plain sentence on what it does and does not mean. Please write it so that the non-imaging people on the committee can follow it.

Marisol

Marisol Tanaka, MD
Medical Monitor, Larkmoor Therapeutics
```
