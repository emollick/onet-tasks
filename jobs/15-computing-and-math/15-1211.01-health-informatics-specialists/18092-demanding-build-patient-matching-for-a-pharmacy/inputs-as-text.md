# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-01-06\_estrada\_standard\_match\_pilot.eml

[Open the file](inputs/2026-01-06_estrada_standard_match_pilot.eml) · email, 1 KB

```
From: Carlos Estrada <cestrada@northgaterxconversion.com>
To: Keisha Martinez <keisha.martinez@owyheefreshmarkets.com>
Cc: Oscar Pena <oscar.pena@owyheefreshmarkets.com>
Date: Tue, 06 Jan 2026 15:22:41 -0700
Subject: Camas conversion: Standard Match pilot result

Keisha,

As promised, the result of the Standard Match pilot on the December test extract.

We ran the rule in section 6 of the load spec and drew 200 of the resulting links at random. Two of our analysts put the RxCentral and ScriptLine profiles side by side and checked last name, first initial, date of birth and ZIP or phone. All 200 agreed. That is 100 percent accuracy, which is in line with what we have seen at other chains.

On that basis we recommend going ahead with the Standard Match Rule as it stands. It needs no pharmacist review and nothing is loaded on HOLD, so every Camas patient can fill on opening day.

If you would rather supply your own instructions, we can take a file in the NCS-LOAD-4.2 layout. We need it by noon on Friday, January 23, so that we can stage it ahead of the reviewers starting on the 26th.

Regards,
Carlos

Carlos Estrada
Conversion Lead, Northgate Rx Conversion Services
```

## 2026-01-09\_wells\_reviewer\_time.eml

[Open the file](inputs/2026-01-09_wells_reviewer_time.eml) · email, 1 KB

```
From: Danielle Wells <danielle.wells@owyheefreshmarkets.com>
To: Keisha Martinez <keisha.martinez@owyheefreshmarkets.com>
Cc: Thuy Green <thuy.green@owyheefreshmarkets.com>
Date: Fri, 09 Jan 2026 11:07:18 -0700
Subject: Re: Reviewer time for the Camas load

Keisha,

I have confirmed coverage for the review period. Thuy and I can each give 20 hours between Monday, January 26 and Friday, February 6. That is 40 hours in total. The district has declined overtime and there is nobody else with RxCentral release rights, so please plan on 40 and no more.

We will work down the list in the order it is given to us. Each entry should tell us who the patient is, which profile or profiles we are comparing, what is in doubt and what would settle it. We will have RxCentral and ScriptLine open, so we do not need the full record copied in.

Whatever is still locked when the doors open on Sunday, February 8 stays locked until one of us can get to it, and both of us are on the bench that week. Thuy asks me to add that the Camas stores will have no access to ScriptLine after Saturday night.

Danielle

Danielle Wells, PharmD
Clinical Pharmacy Manager, Owyhee Fresh Markets
```

## NCS-LOAD-4.2\_patient\_load\_spec.pdf

[Open the file](inputs/NCS-LOAD-4.2_patient_load_spec.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
Northgate Rx Conversion Services  |  NCS-LOAD-4.2  |  Owyhee Markets / Camas Drug (project 25-0418)
Page 1
RxCentral Patient Load: File Specification
Document NCS-LOAD-4.2, issued 12/08/2025. Source system: ScriptLine 9 (Camas Drug Company, 11 stores).
Target system: RxCentral (Owyhee Fresh Markets). Prepared by Carlos Estrada, Conversion Lead.
1. What the load does
The patient load brings every ScriptLine patient profile into RxCentral. It reads one instruction row per ScriptLine
profile from camas_patient_load.csv. Allergies, coverage, notes and active prescriptions follow the profile. They are
taken from the ScriptLine extracts by PAT_NO and do not appear in the load file.
Rows are processed one at a time in the order they appear in the file. Each row is committed before the next is read.
2. Load file layout
Comma-delimited, UTF-8, header row required, columns in this order.
#
Column
Required
Content
1
PAT_NO
All rows
ScriptLine profile number. Every profile in the extract appears exactly once.
2
ACTION
All rows
LINK, NEW or HOLD. See section 3.
3
ENT_ID
See section 3
RxCentral profile number.
4
MASTER_PAT_NO
See section 3
PAT_NO of a ScriptLine profile already loaded as NEW.
5
DEMOG_SRC
LINK
E = leave the address and phone now on the target profile. S = overwrite them with
the ScriptLine address and phone. They move as a block.
6
ALLERGY_ACT
LINK
E, S or U. See section 4.
7
DOB_LOAD
NEW, HOLD
Birth date to write to the new profile, YYYY-MM-DD. This date goes out on every
claim. 1900-01-01 is accepted as 'unknown'.
8
DOB_VERIFY
NEW, HOLD
Y or N. Y prompts the technician to confirm the birth date with the patient at the next
pickup.
9
REASON
All rows
Up to 60 characters. Kept in the load audit table.
3. Actions
ACTION
Effect
Columns
LINK
The ScriptLine prescriptions, fill history, coverage and notes are
posted to an existing profile. No new profile is made. The birth date,
name and sex on the target profile are kept.
Give ENT_ID, or give MASTER_PAT_NO to
attach to a profile created by an earlier NEW
row. Never both. More than one PAT_NO may
link to the same profile.
NEW
A new RxCentral profile is created from the ScriptLine profile.
ENT_ID and MASTER_PAT_NO blank.
HOLD
A new profile is created but locked. None of its prescriptions can be
filled, transferred or billed until a reviewer releases it. The reviewer
can release it as NEW, link it, or separate it into two profiles.
ENT_ID may carry the candidate profile.
MASTER_PAT_NO blank.
There is no unlink function. After a LINK row is committed the prescriptions carry the RxCentral profile number only,
and the PAT_NO is not kept on them. Two NEW profiles for one patient can be merged later in RxCentral at any time.
ScriptLine NOTES are appended to the RxCentral COMMENT field for every action.
4. Allergy actions
Code
Effect on the target profile
E
ScriptLine allergy rows are discarded. The target's rows are unchanged.
S
The target's allergy rows are deleted, then the ScriptLine rows are written. If ScriptLine has none, the target is left with none.
U
ScriptLine rows are added to the target's. Repeats of the same code are dropped. Nothing is removed.

--- page 2 of 3 ---
Northgate Rx Conversion Services  |  NCS-LOAD-4.2  |  Owyhee Markets / Camas Drug (project 25-0418)
Page 2
ScriptLine code NKDA is written as NKA. RxCentral treats NKA as a positive statement: while an NKA row is on a
profile, allergy screening returns no alerts for that profile, whatever else is listed. NEW and HOLD rows write the
ScriptLine allergy rows as they stand.
5. File rejection
The whole file is rejected if: a PAT_NO is missing, repeated or unknown; an ENT_ID is unknown; a
MASTER_PAT_NO does not refer to a NEW row earlier in the file; a required column is blank; or a code is not in this
document.
6. Standard match rule
Unless the client supplies its own instructions, Northgate builds the load file with the Standard Match Rule. A
ScriptLine profile is set to LINK when an RxCentral profile has the same last name, the same date of birth and the
same first initial, and either the same five-digit ZIP or the same phone number. If more than one RxCentral profile
qualifies, the lowest ENT_ID is used. Everything else is set to NEW. The rule does not use HOLD. DEMOG_SRC is
set to whichever side was updated more recently, and ALLERGY_ACT is set to U.
Appendix A. Extract layouts
Extracts were pulled at close of business on 01/09/2026. The RxCentral files cover patients of the 15 Owyhee
pharmacies in the Camas trade area. Active prescriptions are those with refills remaining and a fill in the last 60 days.
The final extracts will be pulled on 02/05/2026 with the same names and layouts.
rxcentral_patients.csv
Column
Content
ENT_ID
Enterprise profile number
LAST_NAME, FIRST_NAME, MIDDLE, SUFFIX
As entered
DOB
YYYY-MM-DD
SEX
M, F, U
ADDR1, ADDR2, CITY, STATE, ZIP, PHONE
Contact details used for calls, texts, mail and delivery
HOME_STORE
Owyhee store number
STATUS
A = active
CREATED_DT, DEMOG_UPDATED
Profile created; contact details last changed
COMMENT
Free text
scriptline_patients.csv
Column
Content
PAT_NO
Store and sequence number
PT_NAME
LAST SUFFIX, FIRST MIDDLE
BIRTH_DT
MM/DD/YYYY. ScriptLine writes 01/01/1900 when the field was left empty.
SEX
M, F, U
ADDRESS, CITY_ST_ZIP, PHONE
Contact details
STORE
C01 Boise State St, C02 Boise Overland, C03 Meridian, C04 Nampa, C05
Caldwell, C06 Mountain Home, C07 Jerome, C08 Twin Falls, C09 Emmett,
C10 Payette, C11 Ontario OR. (C07 ran on a different pharmacy system until
it was brought onto ScriptLine in 2014.)
ADD_DT, LAST_UPD
Profile added; contact details last changed
NOTES
Free text
rxcentral_coverage.csv, scriptline_coverage.csv

--- page 3 of 3 ---
Northgate Rx Conversion Services  |  NCS-LOAD-4.2  |  Owyhee Markets / Camas Drug (project 25-0418)
Page 3
Column
Content
PLAN_CD / PLAN
SAGEBR Sagebrush Health, GEMCAR GemCare, MTNWES Mountain West
Benefit (commercial); PDPA, PDPB Medicare Part D; IDMCD Idaho Medicaid;
ORMCD Oregon Medicaid
MEMBER_ID / CARDHOLDER_ID
Cardholder number as stored
PERSON_CD / PERS_CD
Person code as stored
PRIORITY
1 = primary. Only primary coverage is extracted.
rxcentral_allergies.csv, scriptline_allergies.csv: one row per allergy. NKA / NKDA = no known (drug) allergies. A
profile with no row has nothing recorded.
rxcentral_active_rx.csv, scriptline_active_rx.csv
Column
Content
RX_NO, DRUG, QTY, DAYS, REFILLS, LAST_FILL,
PRESCRIBER
Prescription details
ORIGIN / ORIG
1 written, 2 telephone, 3 electronic, 4 fax, 5 pharmacy transfer
ERX_PT_NAME, ERX_PT_DOB
Patient name and birth date as received from the prescriber on an electronic
prescription. Blank for other origins.
```

## PHS-204\_enterprise\_patient\_identity.docx

[Open the file](inputs/PHS-204_enterprise_patient_identity.docx) · Word document, 37 KB

#### PHS-204 Enterprise Patient Identity

| Owner       | Keisha Martinez, Director, Pharmacy Informatics                        |
|-------------|------------------------------------------------------------------------|
| Approved by | Pharmacy Patient Safety Committee, 03/04/2025                          |
| Effective   | 04/01/2025                                                             |
| Next review | 04/2027                                                                |
| Applies to  | All Owyhee Fresh Markets pharmacies, clinics and the central fill site |

##### 1. Purpose

Each patient of Owyhee Fresh Markets should have one RxCentral profile, and each profile should hold one patient. This policy sets the standard for creating, linking and correcting patient profiles, including profiles brought in through acquisitions.

##### 2. Terms

Duplicate: two or more profiles for one patient. Screening for interactions and allergies sees only part of the record.

Wrong link: prescriptions or health information for one patient placed on another patient's profile.

Mixed profile: one profile that already holds prescriptions for two patients.

##### 3. Accuracy standard

3.1 Wrong links: no more than 1 in 10,000 links made.

3.2 Duplicates: no more than 2 in 100 patients who exist in both systems may remain unlinked 60 days after a conversion.

3.3 Any matching method used in a conversion must be approved by the Pharmacy Patient Safety Committee before it is run. The Committee is to be told how the method was tested and what the testing does and does not show.

##### 4. Evidence

4.1 A link must rest on evidence that the two profiles belong to the same patient and to nobody else. Where the evidence does not settle the question, the profiles are not linked without review by a pharmacist.

4.2 Reviewers may contact the patient, the prescriber or the plan. Automated methods may use only what is in the two systems.

##### 5. Demographics

5.1 When profiles are linked, the most recently updated address and phone number are kept, subject to the procedures in section 8.

##### 6. Effort standards

For planning purposes, reviewer time is counted as follows.

| Work                                                                      | Time        | Unit                                  |
|---------------------------------------------------------------------------|-------------|---------------------------------------|
| Duplicate review: decide whether a profile belongs to an existing patient | 40 minutes  | per incoming profile                  |
| Separation of a mixed profile, including calls to prescribers             | 120 minutes | per mixed profile                     |
| Merge of two existing RxCentral profiles                                  | 30 minutes  | per pair; store staff, after go-live  |
| Birth date confirmation at pickup                                         | none        | done by the technician at the counter |

##### 7. Records

The reason for each link is kept for seven years.

##### 8. Related procedures

PR-07 Notice of Privacy Practices. PR-12 Confidential Communications. PR-15 Breach Assessment. CL-031 Drug Utilization Review Alerts. IT-118 Pharmacy Interface Change Control.

## rxcentral\_active\_rx.csv

[Open the file](inputs/rxcentral_active_rx.csv) · CSV table, 522 KB

| RX\_NO | ENT\_ID | DRUG | QTY | DAYS\_SUPPLY | REFILLS\_LEFT | LAST\_FILL | PRESCRIBER | ORIGIN | ERX\_PT\_NAME | ERX\_PT\_DOB |
|---|---|---|---|---|---|---|---|---|---|---|
| 6100026 | E18114657 | LISINOPRIL 20 MG TAB | 30 | 30 | 4 | 2025-12-18 | BILBAO, CATHERINE NP | 3 | JACKSON, DIANA D | 1959-08-17 |
| 6100034 | E15908307 | ESCITALOPRAM 10 MG TAB | 30 | 30 | 5 | 2025-12-15 | BECKSTEAD, PATRICK NP | 4 |   |   |
| 6100060 | E18495489 | METHYLPHENIDATE ER 18 MG TAB | 30 | 30 | 2 | 2025-12-02 | CALDWELL, ELI NP | 3 | MILLER, MARK C | 2014-03-24 |
| 6100062 | E18495489 | FLUOXETINE 10 MG CAP | 30 | 30 | 1 | 2025-12-19 | SPENCER, THOMAS DO | 3 | MILLER, MARK C | 2014-03-24 |
| 6100093 | E17440035 | ALBUTEROL HFA 90 MCG INH | 8.5 | 25 | 7 | 2026-01-06 | ROBINSON, KELLY PA | 3 | MILLER, HOLLY | 2002-08-01 |
| 6100108 | E16612755 | LEVETIRACETAM 500 MG TAB | 60 | 30 | 1 | 2025-12-19 | STRINGHAM, JACQUELINE NP | 3 | HARRIS, CHRISTINE | 1987-06-19 |
| 6100124 | E19660890 | TRAZODONE 50 MG TAB | 30 | 30 | 9 | 2025-12-14 | WILLIAMS, MARK DO | 3 | PEREZ, HECTOR | 1976-01-13 |
| 6100131 | E19660890 | WARFARIN SODIUM 5 MG TAB | 30 | 30 | 3 | 2025-12-04 | PARKER, JUDITH DO | 5 |   |   |
| 6100160 | E19660890 | INSULIN GLARGINE 100 U/ML PEN | 15 | 30 | 1 | 2025-12-15 | RICKS, LORI NP | 3 | PEREZ, HECTOR | 1976-01-13 |
| 6100176 | E11356834 | ALBUTEROL HFA 90 MCG INH | 8.5 | 25 | 7 | 2026-01-01 | STRINGHAM, RUSSELL DO | 3 | PEREZ, VERONICA | 2014-07-21 |
| 6100193 | E11356834 | CETIRIZINE 5 MG/5 ML SOLN | 150 | 30 | 3 | 2025-12-30 | STRINGHAM, RUSSELL DO | 3 | PEREZ, VERONICA | 2014-07-21 |
| 6100229 | E16625346 | ESCITALOPRAM 10 MG TAB | 30 | 30 | 5 | 2025-12-09 | COLEMAN, NANCY MD | 4 |   |   |
| 6100247 | E11650106 | APIXABAN 5 MG TAB | 60 | 30 | 3 | 2025-12-15 | RICKS, LORI NP | 3 | COOPER, SHELBY | 1985-03-10 |
| 6100284 | E11650106 | AMLODIPINE 5 MG TAB | 30 | 30 | 2 | 2025-12-09 | RICKS, LORI NP | 3 | COOPER, SHELBY | 1985-03-10 |
| 6100296 | E11650106 | WARFARIN SODIUM 5 MG TAB | 30 | 30 | 4 | 2025-12-26 | RICKS, LORI NP | 3 | COOPER, SHELBY | 1985-03-10 |
| 6100323 | E18606971 | LISINOPRIL 20 MG TAB | 30 | 30 | 9 | 2025-12-21 | CROCKETT, MICHAEL NP | 4 |   |   |
| 6100325 | E18606971 | LOSARTAN 50 MG TAB | 90 | 90 | 2 | 2025-11-22 | CROCKETT, MICHAEL NP | 3 | ESQUIVEL, GLORIA T | 1955-05-16 |
| 6100334 | E12368990 | BUPROPION XL 150 MG TAB | 30 | 30 | 4 | 2026-01-04 | EASTMAN, EMMA DO | 3 | ESQUIVEL, LORENA | 1982-02-14 |
| 6100344 | E12368990 | SERTRALINE 50 MG TAB | 30 | 30 | 1 | 2026-01-05 | EASTMAN, EMMA DO | 3 | ESQUIVEL, LORENA F | 1982-02-14 |
| 6100362 | E18690699 | AMLODIPINE 5 MG TAB | 30 | 30 | 8 | 2025-12-30 | MARTIN, LORI PA | 3 | TAYLOR, DENISE | 1943-01-11 |
| 6100390 | E11558975 | SERTRALINE 50 MG TAB | 30 | 30 | 3 | 2025-12-12 | SANDERS, CHRISTOPHER NP | 3 | RUIZ, MARIA | 1983-06-11 |
| 6100410 | E11558975 | LOSARTAN 50 MG TAB | 90 | 90 | 4 | 2025-12-31 | SANDERS, CHRISTOPHER NP | 3 | RUIZ, MARIA B | 1983-06-11 |
| 6100438 | E15660307 | OMEPRAZOLE 20 MG CAP | 30 | 30 | 8 | 2025-12-17 | SANDERS, MARK NP | 3 | RUIZ, ALEJANDRO L | 1987-09-09 |
| 6100461 | E11031883 | INSULIN LISPRO 100 U/ML PEN | 15 | 28 | 8 | 2026-01-02 | SANDERS, CHRISTOPHER NP | 2 |   |   |
| 6100468 | E14507802 | SERTRALINE 50 MG TAB | 30 | 30 | 1 | 2026-01-01 | ERICKSON, DYLAN MD | 3 | ROBINSON, PAUL | 1982-03-22 |
| 6100481 | E14507802 | OMEPRAZOLE 20 MG CAP | 30 | 30 | 9 | 2025-12-30 | WEST, CURTIS DO | 3 | ROBINSON, PAUL L | 1982-03-22 |
| 6100488 | E14507802 | FLUTICASONE 50 MCG NASAL SPRAY | 16 | 30 | 1 | 2025-12-04 | TRUMBLE, BRANDON DO | 3 | ROBINSON, PAUL L | 1982-03-22 |
| 6100507 | E14586137 | FLUTICASONE 50 MCG NASAL SPRAY | 16 | 30 | 8 | 2025-12-23 | WEATHERBY, LISA MD | 2 |   |   |
| 6100523 | E14586137 | LOSARTAN 50 MG TAB | 90 | 90 | 9 | 2025-12-31 | WEATHERBY, LISA MD | 4 |   |   |
| 6100542 | E13543247 | BUPROPION XL 150 MG TAB | 30 | 30 | 6 | 2025-12-26 | NIELSON, ANDREW DO | 3 | LEWIS, JANET | 1965-09-10 |
| 6100579 | E13543247 | HYDROCHLOROTHIAZIDE 25 MG TAB | 90 | 90 | 7 | 2026-01-07 | NIELSON, ANDREW DO | 2 |   |   |
| 6100584 | E13543247 | METFORMIN 1000 MG TAB | 60 | 30 | 4 | 2025-12-12 | NIELSON, ANDREW DO | 3 | LEWIS, JANET | 1965-09-10 |
| 6100612 | E11086708 | INSULIN GLARGINE 100 U/ML PEN | 15 | 30 | 8 | 2025-12-24 | RAWLINGS, JONATHAN NP | 3 | LEWIS, NORMAN A | 1989-11-22 |
| 6100629 | E10550061 | ESCITALOPRAM 10 MG TAB | 30 | 30 | 3 | 2025-12-19 | MARTIN, TREVOR MD | 3 | LEWIS, JUDITH | 1987-05-17 |
| 6100638 | E12943304 | APIXABAN 5 MG TAB | 60 | 30 | 7 | 2026-01-04 | WILLIAMS, DORIS DO | 3 | HOWARD, CHERYL K | 1947-01-18 |
| 6100675 | E10382197 | ALBUTEROL HFA 90 MCG INH | 8.5 | 25 | 1 | 2025-12-20 | HUGHES, DORIS DO | 2 |   |   |
| 6100678 | E11742062 | LEVETIRACETAM 500 MG TAB | 60 | 30 | 9 | 2025-12-09 | YOUNG, GREGORY NP | 3 | SWENSON, JOHN J | 1984-07-13 |
| 6100702 | E11742062 | APIXABAN 5 MG TAB | 60 | 30 | 9 | 2025-12-12 | RAWLINGS, JONATHAN NP | 3 | SWENSON, JOHN J | 1984-07-13 |
| 6100704 | E11742062 | METOPROLOL SUCC ER 50 MG TAB | 30 | 30 | 9 | 2025-12-07 | YOUNG, GREGORY NP | 2 |   |   |
| 6100723 | E14595198 | LAMOTRIGINE 100 MG TAB | 60 | 30 | 4 | 2025-12-13 | HALL, DOUGLAS MD | 3 | RUIZ, ARTURO | 1953-04-25 |
| 6100727 | E14595198 | BUPROPION XL 150 MG TAB | 30 | 30 | 7 | 2025-12-10 | COLEMAN, NANCY MD | 3 | RUIZ, ARTURO N | 1953-04-25 |
| 6100739 | E14595198 | ATORVASTATIN 40 MG TAB | 30 | 30 | 2 | 2025-12-07 | HALL, DOUGLAS MD | 4 |   |   |
| 6100742 | E10835598 | TRAZODONE 50 MG TAB | 30 | 30 | 1 | 2025-12-29 | WEATHERBY, LISA MD | 3 | RUIZ, CAMILA H | 1980-08-23 |
| 6100765 | E10835598 | LOSARTAN 50 MG TAB | 90 | 90 | 4 | 2025-12-05 | WEATHERBY, LISA MD | 1 |   |   |
| 6100774 | E16353599 | TRAZODONE 50 MG TAB | 30 | 30 | 4 | 2025-12-05 | JOHNSON, EMMA NP | 3 | RUIZ, LUIS | 1986-01-28 |
| 6100811 | E17112508 | HYDROCHLOROTHIAZIDE 25 MG TAB | 90 | 90 | 8 | 2025-12-08 | REED, ZACHARY NP | 3 | RAMIREZ, VERONICA G | 1945-05-26 |
| 6100826 | E13743816 | MONTELUKAST 10 MG TAB | 30 | 30 | 5 | 2025-12-02 | JORDAN, ROBERT MD | 3 | MARTIN, JENNA R | 1991-08-10 |
| 6100832 | E18950803 | CETIRIZINE 5 MG/5 ML SOLN | 150 | 30 | 4 | 2025-12-19 | MCALLISTER, GEORGE DO | 2 |   |   |
| 6100834 | E18950803 | FERROUS SULFATE 15 MG/ML DROPS | 50 | 30 | 1 | 2025-12-07 | MORRIS, ABIGAIL MD | 4 |   |   |
| 6100848 | E15996970 | HYDROCHLOROTHIAZIDE 25 MG TAB | 90 | 90 | 2 | 2025-12-21 | ALLEN, RONALD MD | 5 |   |   |
| 6100856 | E19731601 | ATORVASTATIN 40 MG TAB | 30 | 30 | 4 | 2025-12-02 | BALDERSTON, LISA MD | 3 | SMITH, KENNETH J | 1986-06-16 |
| 6100869 | E10105038 | ALBUTEROL HFA 90 MCG INH | 8.5 | 25 | 9 | 2025-12-09 | MARTIN, TREVOR MD | 3 | SMITH, ANTHONY | 2017-10-14 |
| 6100875 | E10105038 | CLONIDINE 0.1 MG TAB | 30 | 30 | 5 | 2026-01-05 | MARTIN, TREVOR MD | 3 | SMITH, ANTHONY | 2017-10-14 |
| 6100909 | E14495444 | OMEPRAZOLE 20 MG CAP | 30 | 30 | 7 | 2026-01-06 | BILBAO, JACQUELINE MD | 3 | CAMPBELL, STEVEN B | 1954-09-23 |
| 6100943 | E10759000 | METFORMIN 1000 MG TAB | 60 | 30 | 9 | 2025-12-28 | INGRAM, PAUL NP | 3 | CAMPBELL, DYLAN C | 1977-02-17 |
| 6100945 | E10759000 | ESCITALOPRAM 10 MG TAB | 30 | 30 | 8 | 2025-12-29 | INGRAM, PAUL NP | 3 | CAMPBELL, DYLAN C | 1977-02-17 |
| 6100960 | E16673213 | ALBUTEROL HFA 90 MCG INH | 8.5 | 25 | 4 | 2025-12-31 | YBARRA, WILLIAM NP | 3 | CAMPBELL, GREGORY B | 1974-01-13 |
| 6100975 | E11683324 | LOSARTAN 50 MG TAB | 90 | 90 | 9 | 2025-12-16 | GOICOECHEA, DIANE DO | 5 |   |   |
| 6101010 | E13501619 | LAMOTRIGINE 100 MG TAB | 60 | 30 | 5 | 2025-12-06 | RAWLINGS, JONATHAN NP | 2 |   |   |

… (5,043 more rows in the original file)

## rxcentral\_allergies.csv

[Open the file](inputs/rxcentral_allergies.csv) · CSV table, 150 KB

| ENT\_ID | ALLERGEN\_CD | ALLERGEN | REACTION |
|---|---|---|---|
| E10005895 | SULF | SULFONAMIDES | RASH |
| E10011001 | NKA | NO KNOWN ALLERGIES |   |
| E10013548 | NKA | NO KNOWN ALLERGIES |   |
| E10016293 | NKA | NO KNOWN ALLERGIES |   |
| E10020438 | NKA | NO KNOWN ALLERGIES |   |
| E10023201 | PCN | PENICILLINS | RASH |
| E10023539 | CEPH | CEPHALOSPORINS | UNKNOWN |
| E10023539 | SULF | SULFONAMIDES | UNKNOWN |
| E10025844 | NKA | NO KNOWN ALLERGIES |   |
| E10028084 | NKA | NO KNOWN ALLERGIES |   |
| E10030055 | NKA | NO KNOWN ALLERGIES |   |
| E10030343 | NKA | NO KNOWN ALLERGIES |   |
| E10033557 | NKA | NO KNOWN ALLERGIES |   |
| E10034120 | NKA | NO KNOWN ALLERGIES |   |
| E10037642 | NKA | NO KNOWN ALLERGIES |   |
| E10043613 | COD | CODEINE | HIVES |
| E10048351 | NKA | NO KNOWN ALLERGIES |   |
| E10048700 | NKA | NO KNOWN ALLERGIES |   |
| E10051792 | NKA | NO KNOWN ALLERGIES |   |
| E10052128 | NKA | NO KNOWN ALLERGIES |   |
| E10060144 | NKA | NO KNOWN ALLERGIES |   |
| E10062879 | NKA | NO KNOWN ALLERGIES |   |
| E10063735 | NKA | NO KNOWN ALLERGIES |   |
| E10067160 | NKA | NO KNOWN ALLERGIES |   |
| E10068997 | NKA | NO KNOWN ALLERGIES |   |
| E10073184 | NKA | NO KNOWN ALLERGIES |   |
| E10075916 | NKA | NO KNOWN ALLERGIES |   |
| E10079260 | NKA | NO KNOWN ALLERGIES |   |
| E10079460 | NKA | NO KNOWN ALLERGIES |   |
| E10082679 | MACR | MACROLIDES | ANAPHYLAXIS |
| E10083054 | QUIN | FLUOROQUINOLONES | SWELLING |
| E10084692 | NKA | NO KNOWN ALLERGIES |   |
| E10087414 | NKA | NO KNOWN ALLERGIES |   |
| E10088234 | PCN | PENICILLINS | HIVES |
| E10088544 | MACR | MACROLIDES | ANAPHYLAXIS |
| E10089085 | NKA | NO KNOWN ALLERGIES |   |
| E10094926 | NKA | NO KNOWN ALLERGIES |   |
| E10096299 | NKA | NO KNOWN ALLERGIES |   |
| E10099450 | NKA | NO KNOWN ALLERGIES |   |
| E10105397 | NKA | NO KNOWN ALLERGIES |   |
| E10105856 | NKA | NO KNOWN ALLERGIES |   |
| E10113640 | NKA | NO KNOWN ALLERGIES |   |
| E10113745 | NKA | NO KNOWN ALLERGIES |   |
| E10124857 | COD | CODEINE | HIVES |
| E10128121 | NKA | NO KNOWN ALLERGIES |   |
| E10128441 | NKA | NO KNOWN ALLERGIES |   |
| E10130443 | NKA | NO KNOWN ALLERGIES |   |
| E10132758 | NKA | NO KNOWN ALLERGIES |   |
| E10134254 | IODC | IODINATED CONTRAST | UNKNOWN |
| E10138299 | NKA | NO KNOWN ALLERGIES |   |
| E10142632 | NKA | NO KNOWN ALLERGIES |   |
| E10148859 | MORP | MORPHINE | UNKNOWN |
| E10148859 | PCN | PENICILLINS | UNKNOWN |
| E10149626 | IODC | IODINATED CONTRAST | ITCHING |
| E10149626 | NSAID | NSAIDS | SWELLING |
| E10149626 | PCN | PENICILLINS | HIVES |
| E10152010 | NKA | NO KNOWN ALLERGIES |   |
| E10156225 | CEPH | CEPHALOSPORINS | ANAPHYLAXIS |
| E10156225 | COD | CODEINE | RASH |

… (4,336 more rows in the original file)

## rxcentral\_coverage.csv

[Open the file](inputs/rxcentral_coverage.csv) · CSV table, 146 KB

| ENT\_ID | PLAN\_CD | MEMBER\_ID | PERSON\_CD | PRIORITY |
|---|---|---|---|---|
| E10001527 | PDPA | 7A65A13HA63 | 01 | 1 |
| E10004210 | GEMCAR | GCX842979823 | 01 | 1 |
| E10007430 | SAGEBR | SBH361902631 | 02 | 1 |
| E10013548 | MTNWES | MWB580461016 | 01 | 1 |
| E10020438 | IDMCD | 0099809888 | 01 | 1 |
| E10023201 | PDPA | 7B17JG4FE21 | 01 | 1 |
| E10023539 | MTNWES | MWB874288800 | 01 | 1 |
| E10024635 | GEMCAR | GCX354101083 | 01 | 1 |
| E10025844 | GEMCAR | GCX391125924 | 02 | 1 |
| E10033767 | MTNWES | MWB281740044 | 02 | 1 |
| E10034120 | SAGEBR | SBH855521107 | 01 | 1 |
| E10036273 | MTNWES | MWB365548102 | 01 | 1 |
| E10037642 | IDMCD | 0097814370 | 01 | 1 |
| E10043613 | SAGEBR | SBH778411869 | 02 | 1 |
| E10048351 | IDMCD | 0096402900 | 01 | 1 |
| E10048700 | SAGEBR | SBH153034248 | 01 | 1 |
| E10049077 | IDMCD | 0058260171 | 01 | 1 |
| E10051792 | IDMCD | 0029455602 | 01 | 1 |
| E10052128 | IDMCD | 0045327919 | 01 | 1 |
| E10060144 | PDPB | 8K62KG4AE36 | 01 | 1 |
| E10061762 | GEMCAR | GCX803218767 | 03 | 1 |
| E10062879 | MTNWES | MWB871174497 | 02 | 1 |
| E10063234 | PDPA | 3H33F18AK77 | 01 | 1 |
| E10063735 | IDMCD | 0073011115 | 01 | 1 |
| E10067160 | IDMCD | 0082557554 | 01 | 1 |
| E10068997 | GEMCAR | GCX328690434 | 04 | 1 |
| E10071144 | GEMCAR | GCX262682649 | 01 | 1 |
| E10073184 | IDMCD | 0068182056 | 01 | 1 |
| E10079260 | GEMCAR | GCX558812567 | 01 | 1 |
| E10079460 | GEMCAR | GCX136948192 | 02 | 1 |
| E10082679 | GEMCAR | GCX371034009 | 02 | 1 |
| E10083054 | GEMCAR | GCX534895435 | 01 | 1 |
| E10084692 | IDMCD | 0020322838 | 01 | 1 |
| E10085559 | MTNWES | MWB256077682 | 02 | 1 |
| E10088234 | SAGEBR | SBH119749833 | 02 | 1 |
| E10088544 | GEMCAR | GCX583407423 | 03 | 1 |
| E10089085 | IDMCD | 0055020600 | 01 | 1 |
| E10089499 | GEMCAR | GCX539857470 | 01 | 1 |
| E10090481 | GEMCAR | GCX344138933 | 01 | 1 |
| E10094926 | IDMCD | 0057615799 | 01 | 1 |
| E10096299 | MTNWES | MWB313570369 | 02 | 1 |
| E10099450 | MTNWES | MWB259385845 | 03 | 1 |
| E10105038 | IDMCD | 0060659042 | 01 | 1 |
| E10105397 | MTNWES | MWB372776129 | 03 | 1 |
| E10105856 | SAGEBR | SBH812015879 | 02 | 1 |
| E10112742 | SAGEBR | SBH134248039 | 04 | 1 |
| E10113640 | IDMCD | 0039474722 | 01 | 1 |
| E10113745 | IDMCD | 0081481277 | 01 | 1 |
| E10115230 | GEMCAR | GCX300093049 | 02 | 1 |
| E10128121 | PDPB | 7D14HJ9CF14 | 01 | 1 |
| E10128441 | PDPA | 6BC5C39DA17 | 01 | 1 |
| E10130443 | GEMCAR | GCX141847676 | 03 | 1 |
| E10130477 | IDMCD | 0037415286 | 01 | 1 |
| E10132165 | IDMCD | 0024043438 | 01 | 1 |
| E10132758 | IDMCD | 0066217770 | 01 | 1 |
| E10134254 | MTNWES | MWB520527641 | 04 | 1 |
| E10138299 | GEMCAR | GCX487231061 | 01 | 1 |
| E10142632 | MTNWES | MWB774022267 | 02 | 1 |
| E10145387 | SAGEBR | SBH212638930 | 02 | 1 |

… (4,248 more rows in the original file)

## rxcentral\_patients.csv

[Open the file](inputs/rxcentral_patients.csv) · CSV table, 663 KB

| ENT\_ID | LAST\_NAME | FIRST\_NAME | MIDDLE | SUFFIX | DOB | SEX | ADDR1 | ADDR2 | CITY | STATE | ZIP | PHONE | HOME\_STORE | STATUS | CREATED\_DT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10001527 | TAYLOR | RACHEL | A |   | 1947-10-23 | F | 12709 CANYON CT |   | JEROME | ID | 83338 | (208) 555-4544 | 0173 | A | 2011-01-22 |
| E10004210 | MENDIOLA | MARGARET | W |   | 2001-08-23 | F | 8368 E HAYS ST |   | PAYETTE | ID | 83661 | (986) 555-8415 | 0166 | A | 2025-10-18 |
| E10005895 | THACKER | JOSEPH | R |   | 1983-05-28 | M | 3711 S EASTLAND ST | UNIT F | TWIN FALLS | ID | 83301 | (986) 555-9149 | 0136 | A | 2014-11-10 |
| E10007430 | CLEMENTS | JONATHAN |   |   | 1987-11-07 | M | 1129 E GROVE DR | APT 21 | JEROME | ID | 83338 | (986) 555-5661 | 0173 | A | 2009-06-24 |
| E10011001 | BROWN | KATHLEEN | A |   | 1981-10-10 | F | 12619 S WILLOW CT | UNIT B | NAMPA | ID | 83651 | (208) 555-9870 | 0162 | A | 2016-01-24 |
| E10013548 | NELSON | CATHERINE | F |   | 2003-01-27 | F | 11439 S TEN MILE AVE |   | JEROME | ID | 83338 | (208) 555-7986 | 0173 | A | 2005-09-08 |
| E10016293 | LOCKWOOD | JOHN |   |   | 1946-09-15 | M | 3088 N CENTENNIAL AVE |   | MERIDIAN | ID | 83642 | (208) 555-2843 | 0131 | A | 2022-08-15 |
| E10020438 | TORRES | JORGE | D |   | 1964-03-14 | M | 10576 W ROOSEVELT ST | APT 23 | TWIN FALLS | ID | 83301 | (208) 555-2928 | 0136 | A | 2008-02-03 |
| E10023201 | JOHNSON | CHARLES | M |   | 1961-07-13 | M | 3413 E ELIZABETH WAY |   | MERIDIAN | ID | 83646 | (986) 555-4382 | 0155 | A | 2013-10-04 |
| E10023539 | WILLIAMS | JACOB | P |   | 1976-01-23 | M | 6437 LATAH DR |   | EMMETT | ID | 83617 | (986) 555-3239 | 0158 | A | 2018-03-08 |
| E10024635 | PETERSON | SOPHIA | K |   | 1976-02-03 | F | 3525 ELIZABETH CT |   | BOISE | ID | 83706 | (208) 555-6144 | 0140 | A | 2021-02-23 |
| E10025844 | TANNER | MARK | C |   | 1987-03-21 | M | 12095 E GARY WAY |   | NAMPA | ID | 83651 | (208) 555-4423 | 0118 | A | 2016-03-12 |
| E10028084 | JONES | GARRETT |   |   | 1974-01-17 | M | 6297 ADDISON WAY |   | PAYETTE | ID | 83661 | (986) 555-4876 | 0166 | A | 2020-01-22 |
| E10030055 | JONES | MARGARET |   |   | 1998-06-10 | F | 4707 W HAYS RD | APT 31 | NAMPA | ID | 83686 | (986) 555-1481 | 0162 | A | 2015-02-24 |
| E10030343 | MILLER | SPENCER | F |   | 2022-07-05 | M | 10839 E BLACK CAT WAY |   | TWIN FALLS | ID | 83301 | (208) 555-8783 | 0136 | A | 2024-03-07 |
| E10033557 | BROOKS | JESSE | H |   | 1985-01-19 | M | 9154 E GEKELER WAY | UNIT E | TWIN FALLS | ID | 83301 | (208) 555-8554 | 0136 | A | 2012-12-18 |
| E10033767 | BARAJAS | ROBERTO | G |   | 1975-10-03 | M | 2179 S GEKELER WAY |   | NAMPA | ID | 83686 | (208) 555-7179 | 0118 | A | 2015-09-08 |
| E10034120 | CAMPBELL | LEONARD | N |   | 1972-01-25 | M | 2549 COLLISTER LN | UNIT B | NAMPA | ID | 83651 | (986) 555-0448 | 0118 | A | 2014-11-05 |
| E10036273 | BINGHAM | HUNTER | R |   | 2000-03-19 | M | 4459 N PARKCENTER CT | APT 15 | NAMPA | ID | 83651 | (208) 555-8451 | 0162 | A | 2022-08-03 |
| E10036695 | SCOTT | KATHLEEN | L |   | 1951-07-11 | F | 10493 E LAKE HAZEL WAY |   | PAYETTE | ID | 83661 | (986) 555-7154 | 0166 | A | 2018-03-01 |
| E10037642 | JOHNSON | TIMOTHY | A |   | 1980-06-10 | M | 4656 BROADWAY RD | APT 30 | JEROME | ID | 83338 | (986) 555-8715 | 0173 | A | 2018-10-02 |
| E10043613 | BROWN | KIMBERLY | L |   | 1970-04-15 | F | 3625 W ELM RD |   | BOISE | ID | 83709 | (208) 555-1229 | 0112 | A | 2008-08-25 |
| E10048351 | MILLER | JACK | H |   | 2016-10-23 | M | 689 N FALLS RD |   | MERIDIAN | ID | 83646 | (208) 555-8008 | 0155 | A | 2022-01-08 |
| E10048700 | WOODS | DONNA | W |   | 1969-10-11 | F | 4614 N CENTENNIAL CT |   | PAYETTE | ID | 83661 | (208) 555-8989 | 0166 | A | 2019-12-03 |
| E10049077 | LANGFORD | LAUREN | K |   | 2000-08-03 | F | 8923 BERGESON DR |   | MERIDIAN | ID | 83646 | (208) 555-5228 | 0155 | A | 2015-01-04 |
| E10051792 | WHITING | ELIZABETH | G |   | 1973-08-13 | F | 5017 E PARKCENTER CT |   | BOISE | ID | 83705 | (986) 555-5706 | 0112 | A | 2021-11-06 |
| E10052128 | SPAULDING | EVELYN |   |   | 1972-07-29 | F | 12446 S MEADOW RD |   | BOISE | ID | 83705 | (208) 555-5000 | 0140 | A | 2025-04-02 |
| E10060144 | DAVIS | CLINTON |   |   | 1956-12-25 | M | 4676 LAKE HAZEL CT |   | CALDWELL | ID | 83607 | (208) 555-0956 | 0121 | A | 2012-03-31 |
| E10061762 | BROWN | KELLY | W |   | 2004-02-17 | F | 12644 N WASHINGTON LN |   | BOISE | ID | 83705 | (208) 555-2566 | 0112 | A | 2008-06-14 |
| E10062879 | WILSON | SHARON | K |   | 1986-12-19 | F | 7911 W LONE STAR AVE |   | JEROME | ID | 83338 | (208) 555-0890 | 0173 | A | 2016-05-14 |
| E10063234 | HERNANDEZ | LUIS | M |   | 1951-04-21 | M | 4489 GARY WAY | UNIT E | NAMPA | ID | 83651 | (986) 555-0857 | 0118 | A | 2016-07-05 |
| E10063735 | HILL | MARTHA |   |   | 1971-10-03 | F | 7689 E KARCHER WAY |   | JEROME | ID | 83338 | (986) 555-9220 | 0173 | A | 2023-05-26 |
| E10067160 | COOPER | OLIVER | W |   | 2010-08-13 | M | 6689 N COLLISTER CT | APT 18 | CALDWELL | ID | 83605 | (208) 555-3472 | 0121 | A | 2011-12-06 |
| E10068997 | FARNSWORTH | ALEXANDER | W |   | 2007-12-18 | M | 1979 S LATAH AVE |   | BOISE | ID | 83706 | (208) 555-5688 | 0127 | A | 2011-08-28 |
| E10071144 | COX | CARL | E |   | 1976-02-21 | M | 5754 S KARCHER AVE |   | JEROME | ID | 83338 | (208) 555-5710 | 0173 | A | 2010-03-31 |
| E10073184 | EVANS | BRYCE | G |   | 2003-06-28 | M | 6527 BOISE RD |   | CALDWELL | ID | 83605 | (208) 555-6711 | 0121 | A | 2016-04-14 |
| E10075916 | RAMIREZ | JOSE |   |   | 1957-04-18 | M | 11525 N PIERCE PARK AVE |   | MOUNTAIN HOME | ID | 83647 | (208) 555-2063 | 0149 | A | 2020-08-30 |
| E10079260 | THACKER | TARA | K |   | 1975-10-04 | F | 8618 USTICK ST | UNIT F | JEROME | ID | 83338 | (208) 555-4597 | 0173 | A | 2009-03-22 |
| E10079460 | BROWN | BROOKE | H |   | 1994-08-14 | F | 7786 E COLLISTER LN |   | BOISE | ID | 83709 | (986) 555-4465 | 0127 | A | 2009-06-24 |
| E10082679 | ADAMS | KYLE | A |   | 1986-10-21 | M | 4300 N HILL RD |   | BOISE | ID | 83705 | (986) 555-0293 | 0140 | A | 2012-03-24 |
| E10083054 | CLARK | JENNA |   |   | 1972-12-17 | F | 11250 S HARRISON LN |   | PAYETTE | ID | 83661 | (986) 555-4600 | 0166 | A | 2023-05-19 |
| E10084692 | GARRISON | JONATHAN | G |   | 1970-11-21 | M | 1063 S GROVE LN | APT 16 | BOISE | ID | 83705 | (986) 555-6662 | 0112 | A | 2016-07-31 |
| E10085559 | GARCIA | SILVIA |   |   | 1966-05-23 | F | 717 VICTORY ST |   | MERIDIAN | ID | 83646 | (208) 555-7522 | 0131 | A | 2016-10-13 |
| E10087414 | MILLER | SHARON | D |   | 1989-09-13 | F | 11739 N CANYON RD |   | BOISE | ID | 83709 | (986) 555-2701 | 0112 | A | 2008-06-25 |
| E10088234 | MCALLISTER | ASHLEY |   |   | 1998-12-24 | F | 12156 FRANKLIN RD | APT 7 | PAYETTE | ID | 83661 | (208) 555-4969 | 0166 | A | 2018-05-09 |
| E10088544 | ANDERSON | JESSE | C |   | 1999-03-29 | M | 6064 E BROADWAY WAY |   | TWIN FALLS | ID | 83301 | (986) 555-3962 | 0170 | A | 2019-04-16 |
| E10089085 | COLLINS | DYLAN | A |   | 2020-06-19 | M | 3562 EMERALD LN |   | JEROME | ID | 83338 | (208) 555-9333 | 0173 | A | 2025-08-02 |
| E10089499 | JOHNSON | RICHARD | D |   | 1971-11-23 | M | 8663 ASH ST | UNIT E | NAMPA | ID | 83651 | (208) 555-1069 | 0118 | A | 2022-07-05 |
| E10090481 | SMITH | DALLIN |   |   | 1967-10-13 | M | 2331 LOCUST GROVE RD |   | CALDWELL | ID | 83605 | (208) 555-4667 | 0121 | A | 2022-11-12 |
| E10094926 | JOHNSON | ALEXANDER | E |   | 1969-03-26 | M | 11164 W APPLE LN | UNIT F | JEROME | ID | 83338 | (208) 555-0814 | 0173 | A | 2009-09-02 |
| E10096299 | GARRISON | JACOB |   |   | 1968-08-24 | M | 11948 N PARKCENTER ST |   | CALDWELL | ID | 83607 | (208) 555-8749 | 0121 | A | 2008-05-18 |
| E10098833 | KENDRICK | CATHERINE | N |   | 1996-08-31 | F | 4424 LINCOLN AVE |   | CALDWELL | ID | 83605 | (208) 555-6643 | 0121 | A | 2004-05-27 |
| E10099450 | COLEMAN | HAILEY |   |   | 2001-04-17 | F | 12075 FAIRVIEW ST |   | ONTARIO | OR | 97914 | (208) 555-9741 | 0180 | A | 2008-10-03 |
| E10101115 | COOPER | WHITNEY |   |   | 1992-05-02 | F | 2782 S RESSEGUIE DR | APT 3 | CALDWELL | ID | 83605 | (986) 555-7546 | 0121 | A | 2014-11-24 |
| E10105038 | SMITH | ANTHONY |   |   | 2017-10-14 | M | 7530 HARRISON LN | APT 24 | TWIN FALLS | ID | 83301 | (208) 555-7308 | 0136 | A | 2025-09-11 |
| E10105397 | COLLINS | CHARLES |   |   | 1997-03-22 | M | 11572 CANYON AVE |   | JEROME | ID | 83338 | (986) 555-6675 | 0173 | A | 2012-09-28 |
| E10105856 | RICHARDSON | JENNA | N |   | 1966-08-22 | F | 10552 N BANNOCK DR |   | MERIDIAN | ID | 83642 | (986) 555-1828 | 0155 | A | 2009-04-07 |
| E10112742 | KELLOGG | PRESTON | N |   | 2020-11-17 | M | 11744 S BERGESON RD |   | ONTARIO | OR | 97914 | (208) 555-8602 | 0180 | A | 2021-03-03 |
| E10113640 | ABDI | MARYAM |   |   | 1960-01-01 | F | 8146 LAKE HAZEL LN | APT 26 | TWIN FALLS | ID | 83301 | (986) 555-6855 | 0136 | A | 2017-09-15 |

… (5,312 more rows and more columns in the original file)

## scriptline\_active\_rx.csv

[Open the file](inputs/scriptline_active_rx.csv) · CSV table, 329 KB

| RX\_NO | PAT\_NO | DRUG | QTY | DAYS | REFILLS | LAST\_FILL | PRESCRIBER | ORIG | ERX\_PT\_NAME | ERX\_PT\_DOB |
|---|---|---|---|---|---|---|---|---|---|---|
| 400031 | C04-00716 | BUPROPION XL 150 MG TAB | 30 | 30 | 5 | 12/06/2025 | COLEMAN, NANCY MD | 2 |   |   |
| 400040 | C07-02517 | MONTELUKAST 10 MG TAB | 30 | 30 | 6 | 12/13/2025 | STRINGHAM, JACQUELINE NP | 3 | MILLER, CHRISTINA | 02/27/1993 |
| 400077 | C02-00899 | LISINOPRIL 20 MG TAB | 30 | 30 | 5 | 12/08/2025 | FENTON, GAVIN DO | 5 |   |   |
| 400109 | C10-00408 | OMEPRAZOLE 20 MG CAP | 30 | 30 | 7 | 12/02/2025 | SPENCER, ERIC MD | 3 | PEREZ, VALERIA B | 01/25/1974 |
| 400144 | C10-00408 | CETIRIZINE 10 MG TAB | 30 | 30 | 5 | 12/27/2025 | MONTAGUE, MARTHA MD | 5 |   |   |
| 400180 | C10-00446 | FLUOXETINE 10 MG CAP | 30 | 30 | 7 | 01/08/2026 | HALL, DOUGLAS MD | 3 | PEREZ, VERONICA | 07/21/2014 |
| 400184 | C10-00446 | ALBUTEROL HFA 90 MCG INH | 8.5 | 25 | 2 | 01/02/2026 | HALL, DOUGLAS MD | 3 | PEREZ, VERONICA | 07/21/2014 |
| 400194 | C08-01773 | LAMOTRIGINE 100 MG TAB | 60 | 30 | 9 | 12/11/2025 | BILBAO, CATHERINE NP | 3 | COOPER, SHELBY G | 03/10/1985 |
| 400216 | C08-00258 | ESCITALOPRAM 10 MG TAB | 30 | 30 | 5 | 12/16/2025 | JOHNSON, DONALD MD | 3 | ESQUIVEL, ARTURO J | 01/29/1960 |
| 400248 | C08-00258 | LEVOTHYROXINE 75 MCG TAB | 90 | 90 | 9 | 12/11/2025 | JOHNSON, DONALD MD | 2 |   |   |
| 400281 | C08-00556 | CETIRIZINE 10 MG TAB | 30 | 30 | 1 | 12/07/2025 | SANDERS, CHRISTOPHER NP | 5 |   |   |
| 400288 | C08-00556 | ALBUTEROL HFA 90 MCG INH | 8.5 | 25 | 6 | 12/10/2025 | QUIGLEY, VERNON DO | 3 | ESQUIVEL, GLORIA T | 05/16/1955 |
| 400297 | C08-00556 | WARFARIN SODIUM 5 MG TAB | 30 | 30 | 7 | 12/19/2025 | LUNDGREN, HUNTER NP | 1 |   |   |
| 400318 | C07-02218 | BUPROPION XL 150 MG TAB | 30 | 30 | 1 | 01/03/2026 | WEST, CURTIS DO | 1 |   |   |
| 400353 | C07-02218 | WARFARIN SODIUM 5 MG TAB | 30 | 30 | 3 | 01/07/2026 | WEST, CURTIS DO | 3 | RUIZ, MARIA B | 06/11/1983 |
| 400381 | C07-01197 | ATORVASTATIN 40 MG TAB | 30 | 30 | 2 | 12/28/2025 | MADSEN, MATTHEW NP | 5 |   |   |
| 400394 | C07-01197 | GABAPENTIN 300 MG CAP | 90 | 30 | 4 | 12/08/2025 | MADSEN, MATTHEW NP | 4 |   |   |
| 400396 | C02-00974 | MONTELUKAST 10 MG TAB | 30 | 30 | 2 | 12/16/2025 | NIELSON, ANDREW DO | 3 | ROBINSON, HAZEL | 12/02/1982 |
| 400419 | C02-00974 | INSULIN LISPRO 100 U/ML PEN | 15 | 28 | 7 | 12/24/2025 | NIELSON, ANDREW DO | 3 | ROBINSON, HAZEL | 12/02/1982 |
| 400450 | C02-00974 | TRAZODONE 50 MG TAB | 30 | 30 | 9 | 12/08/2025 | NIELSON, ANDREW DO | 3 | ROBINSON, HAZEL | 12/02/1982 |
| 400478 | C01-01467 | MONTELUKAST 10 MG TAB | 30 | 30 | 5 | 12/06/2025 | BENNETT, NICOLE DO | 3 | ROBINSON, PAUL L | 03/22/1982 |
| 400479 | C03-00830 | WARFARIN SODIUM 5 MG TAB | 30 | 30 | 2 | 12/04/2025 | FAIRCHILD, MICHELLE MD | 3 | LEWIS, VIRGINIA H | 02/24/1975 |
| 400481 | C01-01059 | LEVOTHYROXINE 75 MCG TAB | 90 | 90 | 9 | 12/06/2025 | ERICKSON, DYLAN MD | 3 | LEWIS, CAROL P | 08/08/1962 |
| 400486 | C01-01059 | ALBUTEROL HFA 90 MCG INH | 8.5 | 25 | 6 | 12/23/2025 | RAWLINGS, JOYCE PA | 3 | LEWIS, CAROL | 08/08/1962 |
| 400518 | C07-03026 | FLUTICASONE 50 MCG NASAL SPRAY | 16 | 30 | 7 | 12/12/2025 | MARTIN, JOSEPH NP | 1 |   |   |
| 400555 | C07-03026 | MONTELUKAST 5 MG CHEW TAB | 30 | 30 | 1 | 12/14/2025 | HILL, JENNA PA | 3 | MILLER, MACKENZIE | 06/10/2014 |
| 400578 | C08-01253 | APIXABAN 5 MG TAB | 60 | 30 | 7 | 12/16/2025 | FENTON, GAVIN DO | 5 |   |   |
| 400586 | C08-01253 | ESCITALOPRAM 10 MG TAB | 30 | 30 | 1 | 12/09/2025 | FENTON, GAVIN DO | 3 | SMITH, EMILY F | 06/29/1983 |
| 400601 | C07-01075 | HYDROCHLOROTHIAZIDE 25 MG TAB | 90 | 90 | 7 | 12/18/2025 | MARTIN, LORI PA | 3 | HILL, LAUREN B | 09/10/1985 |
| 400623 | C07-01075 | LEVOTHYROXINE 75 MCG TAB | 90 | 90 | 4 | 12/09/2025 | MARTIN, LORI PA | 2 |   |   |
| 400651 | C07-01178 | MONTELUKAST 10 MG TAB | 30 | 30 | 2 | 12/14/2025 | YBARRA, WILLIAM NP | 3 | HILL, JONATHAN H | 06/12/1986 |
| 400670 | C10-00354 | BUPROPION XL 150 MG TAB | 30 | 30 | 5 | 12/04/2025 | MURPHY, JULIE NP | 3 | JENKINS, STEVEN | 12/07/1965 |
| 400690 | C10-00354 | CETIRIZINE 10 MG TAB | 30 | 30 | 4 | 12/04/2025 | MARTIN, TREVOR MD | 3 | JENKINS, STEVEN | 12/07/1965 |
| 400701 | C10-00354 | AMLODIPINE 5 MG TAB | 30 | 30 | 7 | 12/23/2025 | MARTIN, TREVOR MD | 3 | JENKINS, STEVEN C | 12/07/1965 |
| 400719 | C02-00567 | INSULIN LISPRO 100 U/ML PEN | 15 | 28 | 7 | 12/12/2025 | YOUNG, TAMMY DO | 3 | BAKER, KATHERINE A | 04/01/1968 |
| 400752 | C02-00567 | INSULIN GLARGINE 100 U/ML PEN | 15 | 30 | 1 | 01/07/2026 | YOUNG, TAMMY DO | 1 |   |   |
| 400777 | C02-00567 | WARFARIN SODIUM 5 MG TAB | 30 | 30 | 1 | 01/08/2026 | YOUNG, TAMMY DO | 4 |   |   |
| 400803 | C02-00453 | TRAZODONE 50 MG TAB | 30 | 30 | 3 | 12/09/2025 | SANDERS, CHRISTOPHER NP | 3 | THOMPSON, BARBARA | 06/04/1961 |
| 400805 | C02-01827 | ESCITALOPRAM 10 MG TAB | 30 | 30 | 3 | 01/03/2026 | EASTMAN, EMMA DO | 3 | THOMPSON, NICHOLAS L | 08/20/1959 |
| 400813 | C01-01212 | GABAPENTIN 300 MG CAP | 90 | 30 | 2 | 01/05/2026 | MARTIN, TREVOR MD | 3 | THOMPSON, BRIAN P | 01/12/1987 |
| 400821 | C02-00634 | HYDROCHLOROTHIAZIDE 25 MG TAB | 90 | 90 | 1 | 11/26/2025 | BALDERSTON, LISA MD | 3 | THOMPSON, LANDON | 07/18/1995 |
| 400828 | C01-01667 | LISINOPRIL 20 MG TAB | 30 | 30 | 9 | 12/06/2025 | HUGHES, DORIS DO | 2 |   |   |
| 400845 | C01-01667 | METOPROLOL SUCC ER 50 MG TAB | 30 | 30 | 7 | 01/04/2026 | CALDWELL, ELI NP | 3 | THOMPSON, LAURA F | 10/17/1992 |
| 400853 | C01-01667 | INSULIN GLARGINE 100 U/ML PEN | 15 | 30 | 7 | 12/15/2025 | CLARK, JACQUELINE MD | 3 | THOMPSON, LAURA F | 10/17/1992 |
| 400877 | C02-00557 | INSULIN LISPRO 100 U/ML PEN | 15 | 28 | 4 | 12/18/2025 | MARTIN, ANDREA DO | 3 | TAYLOR, RICHARD L | 06/30/2006 |
| 400890 | C02-00557 | LEVOTHYROXINE 75 MCG TAB | 90 | 90 | 4 | 11/25/2025 | MARTIN, ANDREA DO | 3 | TAYLOR, RICHARD L | 06/30/2006 |
| 400897 | C02-00909 | CLONIDINE 0.1 MG TAB | 30 | 30 | 1 | 12/25/2025 | TRUMBLE, BRANDON DO | 2 |   |   |
| 400912 | C07-01530 | CETIRIZINE 10 MG TAB | 30 | 30 | 1 | 12/25/2025 | WILLIAMS, DORIS DO | 5 |   |   |
| 400918 | C04-00733 | BUPROPION XL 150 MG TAB | 30 | 30 | 7 | 12/12/2025 | MARTIN, TREVOR MD | 3 | ESQUIVEL, ALICIA | 04/08/1978 |
| 400955 | C04-00733 | METFORMIN 1000 MG TAB | 60 | 30 | 9 | 01/03/2026 | MARTIN, TREVOR MD | 3 | ESQUIVEL, ALICIA K | 04/08/1978 |
| 400981 | C05-00045 | GABAPENTIN 300 MG CAP | 90 | 30 | 1 | 12/18/2025 | HATCH, JULIE MD | 4 |   |   |
| 401011 | C05-00045 | METFORMIN 1000 MG TAB | 60 | 30 | 3 | 12/18/2025 | FOSTER, DANIELLE PA | 1 |   |   |
| 401030 | C05-00045 | ESCITALOPRAM 10 MG TAB | 30 | 30 | 6 | 12/15/2025 | HATCH, JULIE MD | 3 | LEAVITT, PAIGE S | 11/23/1999 |
| 401045 | C03-01847 | LEVETIRACETAM 500 MG TAB | 60 | 30 | 1 | 12/26/2025 | WILLIAMS, MARK DO | 2 |   |   |
| 401052 | C03-01847 | ALBUTEROL HFA 90 MCG INH | 8.5 | 25 | 7 | 12/16/2025 | WILLIAMS, MARK DO | 5 |   |   |
| 401063 | C02-00873 | LEVOTHYROXINE 75 MCG TAB | 90 | 90 | 6 | 12/18/2025 | QUIGLEY, VERNON DO | 3 | MILLER, DORIS | 06/04/1941 |
| 401088 | C11-00374 | LISINOPRIL 20 MG TAB | 30 | 30 | 6 | 12/27/2025 | BARNES, KYLE NP | 4 |   |   |
| 401099 | C04-01050 | LOSARTAN 50 MG TAB | 90 | 90 | 9 | 12/10/2025 | MADSEN, AARON DO | 3 | DAVIS, MASON | 08/28/1976 |
| 401135 | C04-01329 | LEVOTHYROXINE 75 MCG TAB | 90 | 90 | 4 | 12/14/2025 | MURPHY, TIFFANY MD | 3 | DAVIS, WHITNEY | 07/30/1981 |

… (3,181 more rows in the original file)

## scriptline\_allergies.csv

[Open the file](inputs/scriptline_allergies.csv) · CSV table, 74 KB

| PAT\_NO | ALG\_CD | ALG\_DESC | REACTION |
|---|---|---|---|
| C01-00008 | IODC | IODINATED CONTRAST | ITCHING |
| C01-00008 | PCN | PENICILLINS | ITCHING |
| C01-00010 | IODC | IODINATED CONTRAST | SWELLING |
| C01-00010 | SULF | SULFONAMIDES | RASH |
| C01-00020 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00031 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00032 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00041 | PCN | PENICILLINS | SWELLING |
| C01-00051 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00068 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00094 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00100 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00137 | ASA | ASPIRIN | ANAPHYLAXIS |
| C01-00137 | SULF | SULFONAMIDES | HIVES |
| C01-00179 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00180 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00194 | PCN | PENICILLINS | ANAPHYLAXIS |
| C01-00207 | CEPH | CEPHALOSPORINS | SWELLING |
| C01-00207 | QUIN | FLUOROQUINOLONES | SWELLING |
| C01-00220 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00230 | SULF | SULFONAMIDES | ANAPHYLAXIS |
| C01-00237 | PCN | PENICILLINS | NAUSEA |
| C01-00237 | SULF | SULFONAMIDES | ANAPHYLAXIS |
| C01-00250 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00260 | CEPH | CEPHALOSPORINS | RASH |
| C01-00260 | PCN | PENICILLINS | RASH |
| C01-00260 | SULF | SULFONAMIDES | HIVES |
| C01-00270 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00284 | QUIN | FLUOROQUINOLONES | SWELLING |
| C01-00289 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00303 | PCN | PENICILLINS | RASH |
| C01-00316 | CEPH | CEPHALOSPORINS | NAUSEA |
| C01-00333 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00340 | SULF | SULFONAMIDES | ANAPHYLAXIS |
| C01-00353 | ASA | ASPIRIN | ANAPHYLAXIS |
| C01-00354 | CEPH | CEPHALOSPORINS | SWELLING |
| C01-00361 | MORP | MORPHINE | SWELLING |
| C01-00361 | QUIN | FLUOROQUINOLONES | NAUSEA |
| C01-00361 | TETR | TETRACYCLINES | UNKNOWN |
| C01-00374 | CEPH | CEPHALOSPORINS | ANAPHYLAXIS |
| C01-00374 | QUIN | FLUOROQUINOLONES | UNKNOWN |
| C01-00380 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00391 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00403 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00407 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00413 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00429 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00435 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00449 | IODC | IODINATED CONTRAST | HIVES |
| C01-00449 | MACR | MACROLIDES | ANAPHYLAXIS |
| C01-00452 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00456 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00468 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00478 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00489 | SULF | SULFONAMIDES | RASH |
| C01-00500 | PCN | PENICILLINS | RASH |
| C01-00514 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00517 | NKDA | NO KNOWN DRUG ALLERGY |   |
| C01-00531 | NKDA | NO KNOWN DRUG ALLERGY |   |

… (1,943 more rows in the original file)

## scriptline\_coverage.csv

[Open the file](inputs/scriptline_coverage.csv) · CSV table, 56 KB

| PAT\_NO | PLAN | CARDHOLDER\_ID | PERS\_CD |
|---|---|---|---|
| C01-00008 | PDPA | 7G13HJ6DG67 | 00 |
| C01-00010 | IDMCD | 59224264 | 00 |
| C01-00020 | GEMCAR | GCX734508531 | 04 |
| C01-00032 | PDPA | 4G81CE2AD67 | 00 |
| C01-00041 | GEMCAR | GCX566221066 | 00 |
| C01-00058 | SAGEBR | SBH459953444 | 01 |
| C01-00082 | PDPB | 1E22GF0FC17 | 00 |
| C01-00114 | PDPA | 8C71D18AG05 | 00 |
| C01-00127 | PDPB | 7EG8AF8AD03 | 00 |
| C01-00137 | GEMCAR | GCX218094993 | 00 |
| C01-00156 | MTNWES | MWB204619623 | 00 |
| C01-00179 | PDPA | 6E13DE5CD23 | 00 |
| C01-00180 | PDPA | 4D67HG7CA16 | 00 |
| C01-00206 | SAGEBR | SBH751545953 | 00 |
| C01-00207 | PDPB | 4BD2E30AC11 | 00 |
| C01-00212 | SAGEBR | SBH206382813 | 01 |
| C01-00220 | SAGEBR | SBH380625273 | 01 |
| C01-00221 | MTNWES | MWB406589596 | 01 |
| C01-00230 | SAGEBR | SBH662219435 | 01 |
| C01-00250 | GEMCAR | GCX340078368 | 01 |
| C01-00261 | IDMCD | 92206579 | 00 |
| C01-00270 | GEMCAR | GCX134423876 | 03 |
| C01-00289 | MTNWES | MWB264315475 | 00 |
| C01-00303 | SAGEBR | SBH218594457 | 00 |
| C01-00330 | IDMCD | 22041050 | 00 |
| C01-00333 | IDMCD | 51468689 | 00 |
| C01-00340 | IDMCD | 57646372 | 00 |
| C01-00349 | GEMCAR | GCX328690434 | 01 |
| C01-00353 | PDPB | 5G60GJ0GE89 | 00 |
| C01-00354 | MTNWES | MWB258456840 | 00 |
| C01-00358 | SAGEBR | SBH493919396 | 00 |
| C01-00361 | IDMCD | 12112309 | 00 |
| C01-00380 | GEMCAR | GCX801806490 | 01 |
| C01-00403 | IDMCD | 82210767 | 00 |
| C01-00413 | SAGEBR | SBH774263747 | 02 |
| C01-00427 | IDMCD | 20796519 | 00 |
| C01-00429 | MTNWES | MWB420784088 | 02 |
| C01-00449 | GEMCAR | GCX850931575 | 00 |
| C01-00456 | IDMCD | 62567088 | 00 |
| C01-00468 | SAGEBR | SBH749660234 | 00 |
| C01-00478 | SAGEBR | SBH210101500 | 00 |
| C01-00489 | IDMCD | 59349392 | 00 |
| C01-00500 | PDPA | 4E11G19JG63 | 00 |
| C01-00514 | GEMCAR | GCX686497931 | 01 |
| C01-00531 | IDMCD | 78653318 | 00 |
| C01-00541 | SAGEBR | SBH670872728 | 00 |
| C01-00547 | MTNWES | MWB871473405 | 02 |
| C01-00561 | PDPB | 6B37CG4JH82 | 00 |
| C01-00566 | IDMCD | 29607914 | 00 |
| C01-00577 | IDMCD | 29919048 | 00 |
| C01-00591 | SAGEBR | SBH742755947 | 00 |
| C01-00602 | MTNWES | MWB871473405 | 00 |
| C01-00614 | GEMCAR | GCX491615349 | 02 |
| C01-00615 | GEMCAR | GCX182553071 | 01 |
| C01-00623 | GEMCAR | GCX574891662 | 01 |
| C01-00625 | PDPB | 7BK1AE1JA53 | 00 |
| C01-00635 | SAGEBR | SBH407747173 | 00 |
| C01-00639 | SAGEBR | SBH255574118 | 00 |
| C01-00648 | PDPA | 8AD9KF0JF93 | 00 |

… (1,701 more rows in the original file)

## scriptline\_patients.csv

[Open the file](inputs/scriptline_patients.csv) · CSV table, 284 KB

| PAT\_NO | PT\_NAME | BIRTH\_DT | SEX | ADDRESS | CITY\_ST\_ZIP | PHONE | STORE | ADD\_DT | LAST\_UPD | NOTES |
|---|---|---|---|---|---|---|---|---|---|---|
| C01-00008 | NELSON, KATHLEEN N | 11/12/1958 | F | 5994 NORTH FAIRVIEW RD | BOISE ID 83704 | 2085554953 | C01 | 01/25/2003 | 04/06/2021 |   |
| C01-00010 | SUBEDI, KRISHNA | 01/01/1951 | M | 12290 E COTTONWOOD CT APT 52 | BOISE ID 83706 | 9865557222 | C01 | 02/26/2003 | 07/22/2023 |   |
| C01-00020 | MILLER, OLIVIA | 09/28/1997 | F | 647 W SUNNYRIDGE ST | BOISE ID 83709 | 2085557261 | C01 | 04/08/2003 | 06/05/2010 |   |
| C01-00031 | CISNEROS, BEATRIZ B | 09/29/1966 | F | 8024 NORTH FRANKLIN ST | BOISE ID 83704 | 2085551214 | C01 | 04/14/2003 | 06/23/2011 |   |
| C01-00032 | ADASM, MARK | 06/02/1950 | M | 4728 N BROADWAY DR | BOISE ID 83706 | 2085550798 | C01 | 06/01/2003 | 06/08/2015 |   |
| C01-00041 | BARAJAS, OSCAR | 02/15/1967 | M | 6542 RESSEGUIE RD | BOISE ID 83705 | 2085550420 | C01 | 08/26/2003 | 01/28/2014 |   |
| C01-00051 | MARTINEZ, ENRIQUE H | 06/01/1974 | M | 3888 PARKCENTER CT | BOISE ID 83706 | 2085558969 | C01 | 10/06/2003 | 03/06/2010 |   |
| C01-00058 | BILBAO, GRACE F | 02/13/1984 | F | 9619 FILER WAY | BOISE ID 83704 | 2085553965 | C01 | 11/23/2003 | 05/22/2011 |   |
| C01-00068 | MENDOZA, OSCAR | 01/22/1967 | M | 3267 HEYBURN CT | BOISE ID 83709 | 2085559636 | C01 | 12/21/2003 | 11/21/2011 |   |
| C01-00082 | JOHNSON, LAURA P | 07/19/1949 | F | 7429 SOUTH ASPEN LN APT 39 | BOISE ID 83704 | 2085553205 | C01 | 03/28/2004 | 10/18/2008 |   |
| C01-00094 | NUR, MOHAMED | 01/01/1988 | M | 4235 BROADWAY DR #29 | BOISE ID 83709 | 2085557393 | C01 | 04/15/2004 | 10/31/2013 |   |
| C01-00100 | HALL, MARTHA C | 08/31/1961 | F | 8062 RIVER ST #22 | BOISE ID 83706 | 2085556407 | C01 | 05/26/2004 | 08/16/2012 |   |
| C01-00114 | WILLIAMS, RUTH | 03/03/1947 | F | 2071 N PINE DR | BOISE ID 83709 |   | C01 | 06/23/2004 | 03/31/2017 | SPANISH LABELS |
| C01-00127 | JONSON, MARTHA | 05/18/1947 | F | 10287 W MEADOW ST | BOISE ID 83704 | 2085550380 | C01 | 07/19/2004 | 05/28/2023 |   |
| C01-00137 | JEENKINS, VIOLET C | 06/13/1967 | F | 9172 NORTH MAIN DR | BOISE ID 83704 | 9865552551 | C01 | 07/31/2004 | 08/31/2009 |   |
| C01-00143 | LUNDGREN, JOHN | 02/22/1990 | M | 4594 N BOISE LN | BOISE ID 83705 | 2085551880 | C01 | 08/17/2004 | 11/29/2024 |   |
| C01-00156 | KING, JESSE K | 03/21/1963 | M | 8977 E PIERCE PARK RD | BOISE ID 83706 | 9865551098 | C01 | 08/24/2004 | 07/26/2012 | LARGE PRINT |
| C01-00170 | MARTINEZ, ROSA | 04/15/1979 | F | 2841 W LATAH CT | BOISE ID 83706 | 9865559281 | C01 | 10/20/2004 | 03/18/2007 |   |
| C01-00177 | HUNTSMAN, NORA D | 06/02/1981 | F | 943 FIVE MILE ST #9 | BOISE ID 83706 | 2085554954 | C01 | 11/08/2004 | 01/28/2015 | NSF CHECK 2017 |
| C01-00179 | WILSON, HENRY R | 10/23/1957 | M | 6985 LONE STAR COURT APT 40 | BOISE ID 83705 | 9865556179 | C01 | 11/19/2004 | 12/18/2004 |   |
| C01-00180 | PHILLIPS, REBECCA K | 06/20/1946 | F | 12549 BERGESON CT UNIT A | BOISE ID 83705 | 9865552173 | C01 | 11/24/2004 | 06/04/2007 |   |
| C01-00194 | ALLEN, BRIAN | 04/12/1973 | M | 12041 W COTTONWOOD ROAD #B | BOISE ID 83706 | 2085555716 | C01 | 01/02/2005 | 04/08/2015 | DELIVERY |
| C01-00206 | WRIGHT, GERALD | 02/01/1969 | M | 11343 S ROOSEVELT AVENUE | BOISE ID 83705 | 2085551830 | C01 | 01/06/2005 | 05/26/2013 |   |
| C01-00207 | LINDQUIST, JOAN | 09/04/1954 | F | 6338 SOUTH ADDISON RD | BOISE ID 83705 | 2085557818 | C01 | 03/02/2005 | 07/17/2011 |   |
| C01-00212 | COOPER, BRYCE N | 03/14/1973 | M | 3032 S ADDISON ST #32 | BOISE ID 83704 | 2085554673 | C01 | 03/04/2005 | 02/13/2024 |   |
| C01-00220 | HALL, EDWARD T | 01/13/1973 | M | 3992 E ORCHARD WAY | BOISE ID 83706 | 2085555577 | C01 | 03/18/2005 | 08/13/2008 |   |
| C01-00221 | BAILEY, PATRICIA W | 02/08/1997 | F | 5643 FALLS WAY #C | BOISE ID 83705 | 2085559540 | C01 | 04/18/2005 | 06/12/2009 |   |
| C01-00230 | SMITH, STEVEN | 04/09/1993 | M | 12146 N BANNOCK ROAD | BOISE ID 83706 | 2085551688 | C01 | 05/06/2005 | 05/30/2018 |   |
| C01-00237 | ASCHRAFT, RUSSELL | 01/12/1972 | M | 10362 MAIN LANE | BOISE ID 83709 | 9865559628 | C01 | 06/12/2005 | 08/16/2010 |   |
| C01-00250 | ADAMS, WILLIAM E | 12/18/1967 | M | 7584 NORTH GARY CT UNIT A | BOISE ID 83705 | 2085551100 | C01 | 07/06/2005 | 01/03/2026 |   |
| C01-00260 | LUNDGREN, LAUREN | 04/18/1983 | F | 4594 N BOISE LN | BOISE ID 83705 | 2085551880 | C01 | 08/22/2005 | 03/23/2018 |   |
| C01-00261 | YUNG, ANGELA | 08/05/1972 | F | 619 N FILER LN | BOISE ID 83704 | 2085554456 | C01 | 09/03/2005 | 05/12/2018 | DELIVERY |
| C01-00270 | WILSON, ERIC N | 06/05/2000 | M | 9856 LATAH DR | BOISE ID 83705 | 2085551370 | C01 | 10/12/2005 | 09/22/2021 |   |
| C01-00284 | MARTINEZ, HECTOR | 11/25/2002 | M | 11056 SAGE AVE | BOISE ID 83704 | 2085551474 | C01 | 11/14/2005 | 01/03/2026 |   |
| C01-00289 | HENDRICKS, JULIE K | 01/23/1963 | F | 12638 S VICTORY ST | BOISE ID 83709 | 9865551874 | C01 | 12/12/2005 | 09/27/2009 |   |
| C01-00302 | HARRIS, JUSTIN | 12/28/1982 | M | 11717 E GARY AVE APT 29 | BOISE ID 83709 | 2085550695 | C01 | 01/07/2006 | 06/15/2013 |   |
| C01-00303 | HATCH, WHITNEY | 06/18/1971 | F | 7634 N FEDERAL DR UNIT D | BOISE ID 83704 | 9865558361 | C01 | 06/20/2006 | 07/02/2024 |   |
| C01-00312 | EVANS, DONALD | 12/30/1989 | M | 10002 W EASTLAND LN #12 | BOISE ID 83709 | 2085550629 | C01 | 07/04/2006 | 08/22/2024 |   |
| C01-00316 | WOOD, MACKENZIE | 07/02/1986 | F | 590 E FORT LN | BOISE ID 83706 | 2085556478 | C01 | 09/21/2006 | 10/31/2010 |   |
| C01-00330 | HAKIZIMANA, ESPERANCE | 01/01/1995 | F | 4170 W BOISE STREET APT 2 | BOISE ID 83709 | 2085554004 | C01 | 10/12/2006 | 07/30/2025 |   |
| C01-00333 | HERNANDEZ, RICARDO H | 12/29/1986 | M | 12335 SOUTH PIERCE PARK AVENUE | BOISE ID 83709 | 2085558487 | C01 | 11/06/2006 | 06/12/2024 |   |
| C01-00340 | ALI, HUSSEIN | 01/01/1986 | M | 12030 EAST FILER LN APT 52 | BOISE ID 83706 | 9865554047 | C01 | 11/24/2006 | 02/26/2016 | LEFT VM 11/3 |
| C01-00349 | FARNSWORTH, SEAN | 05/21/1983 | M | 1979 S LATAH AVE | BOISE ID 83706 | 2085555688 | C01 | 11/27/2006 | 05/12/2019 |   |
| C01-00353 | JONES, RUSSELL D | 11/12/1953 | M | 12275 N FIVE MILE DR | BOISE ID 83705 | 2085559165 | C01 | 01/01/2007 | 05/18/2014 |   |
| C01-00354 | ROMERO, VERONICA | 11/01/1985 | F | 3628 W COTTONWOOD RD #A | BOISE ID 83704 | 9865553302 | C01 | 03/03/2007 | 12/18/2018 |   |
| C01-00358 | WILSON, DEBORAH | 06/17/1963 | F | 3394 SOUTH FILER LN | BOISE ID 83704 | 2085554676 | C01 | 03/15/2007 | 03/13/2015 | WIFE PICKS UP |
| C01-00361 | COLE, DYLAN | 03/16/2002 | M | 2667 GARFIELD ST | BOISE ID 83706 | 9865556668 | C01 | 03/19/2007 | 01/05/2017 | ASKS FOR GENERIC |
| C01-00374 | MILLER, RYAN M | 10/04/1988 | M | 11739 N CANYON RD | BOISE ID 83709 | 9865552701 | C01 | 04/13/2007 | 10/27/2011 |   |
| C01-00380 | HUNTSMAN, AMANDA | 01/01/1900 | F | 5873 MEADOW CT | BOISE ID 83706 | 9865556916 | C01 | 06/15/2007 | 05/03/2013 |   |
| C01-00391 | DAVIS, PATRICIA A | 07/24/1956 | F | 2526 BOGART CT | BOISE ID 83704 | 2085551504 | C01 | 07/12/2007 | 01/09/2020 |   |
| C01-00403 | SALIM, MUSTAFA | 01/01/1966 | M | 4185 W CEDAR STREET #2 | BOISE ID 83709 | 2085551004 | C01 | 07/17/2007 | 07/14/2019 |   |
| C01-00407 | PICKETT, TIFFANY | 05/22/1969 | F | 8379 N LINDEN WAY | BOISE ID 83706 | 2085555151 | C01 | 07/19/2007 | 08/15/2021 |   |
| C01-00413 | MCBRIDE, NORA F | 12/28/2003 | F | 195 BROADWAY ST | BOISE ID 83709 | 9865552584 | C01 | 08/08/2007 | 07/26/2025 |   |
| C01-00427 | COLE, JENNA A | 10/15/1970 | F | 8524 WASHINGTON ROAD UNIT E | BOISE ID 83706 | 9865559991 | C01 | 09/07/2007 | 06/02/2018 |   |
| C01-00429 | ADAMS, JENNIFER B | 08/16/2002 | F | 10575 OVERLAND ST #E | BOISE ID 83704 | 2085551501 | C01 | 09/20/2007 | 12/28/2024 |   |
| C01-00435 | BROWN, SARAH G | 11/11/1994 | F | 4305 GEKELER CT | BOISE ID 83709 | 2085557476 | C01 | 12/05/2007 | 04/12/2010 |   |
| C01-00449 | DAVIS, AMBER | 08/31/1972 | F | 7879 S FILER CT | BOISE ID 83705 |   | C01 | 12/12/2007 | 01/31/2011 |   |
| C01-00452 | HARRIS, MICHAEL P | 12/31/1992 | M | 11717 E GARY AVE APT 29 | BOISE ID 83709 | 2085550695 | C01 | 12/14/2007 | 01/27/2020 |   |
| C01-00456 | THOMAS, DALLIN S | 04/02/1974 | M | 7818 W BERGESON AVE #19 | BOISE ID 83709 | 2085550538 | C01 | 01/22/2008 | 10/31/2021 |   |

… (2,369 more rows in the original file)
