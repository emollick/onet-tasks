# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## allowed\_amounts\_2026.xlsx

[Open the file](inputs/allowed_amounts_2026.xlsx) · Excel workbook, 6 KB

**Sheet: Allowed 2026**

| Allowed amounts by payer, sleep services, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Global (technical and professional). Effective 01/01/2026. Billing, updated 02/20/2026 |   |   |   |   |   |   |   |
| Code | CPT | Service | Medicare Part B | Medicaid managed care | Prairie Mutual | TrueNorth Health | Self-pay |
| H1 | 95800 | Home test, wrist PAT device | 142 | 98 | 228 | 215 | 240 |
| H2 | 95806 (Medicare G0399) | Home test, type 3 kit | 104 | 84 | 246 | 232 | 225 |
| L1 | 95810 | Diagnostic PSG, attended | 612 | 455 | 1480 | 1365 | 1250 |
| L2 | 95811 | Split-night PSG, attended | 641 | 478 | 1590 | 1470 | 1350 |
| L3 | 95811 | PAP titration, attended, full night | 641 | 478 | 1590 | 1470 | 1350 |
| L4 | 95810 + 95805 | PSG + next-day MSLT | 1010 | 756 | 2385 | 2205 | 2040 |
| A1 | 95803 | Actigraphy, 14 days | 128 | 92 | 190 | 176 | 165 |
| B1 | 82728, 83540, 83550 | Ferritin, iron, TIBC (drawn here) | 27 | 24 | 41 | 38 | 35 |
| C1 | 90834 | CBT-I visit, 45 min (per visit) | 104 | 78 | 138 | 130 | 120 |
| V1 | 99204 | New patient sleep visit | 163 | 112 | 265 | 248 | 210 |
| L2 is billed at the L1 amount if the night does not switch to PAP. |   |   |   |   |   |   |   |
| C1 is per visit; the course is 6 visits. |   |   |   |   |   |   |   |
| TrueNorth Health amounts apply to both its PPO and its HDHP. |   |   |   |   |   |   |   |
| Transcutaneous CO2 is included in attended studies. |   |   |   |   |   |   |   |
| Self-pay is the prompt-pay rate, due at booking. |   |   |   |   |   |   |   |
| Patient share = deductible still owed, then coinsurance on the rest of the allowed amount, unless the benefit check shows a flat copay or secondary coverage. |   |   |   |   |   |   |   |

## benefit\_check\_2026-03-13.csv

[Open the file](inputs/benefit_check_2026-03-13.csv) · CSV table, 2 KB

| referral\_no | initials | plan | deductible | deductible\_remaining | coinsurance\_pct | office\_visit\_copay | secondary | prior\_auth\_home\_test | prior\_auth\_attended\_study | checked\_by | checked\_on | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SR-26-0211 | D.K. | TrueNorth Health HDHP | 3400 | 3150 | 20 | none, deductible applies | none | N | Y, state why a home test is unsuitable | C. Flores | 2026-03-13 | HSA on file |
| SR-26-0212 | E.W. | Medicare Part B | 283 | 0 | 20 | 20% | none | N | N | C. Flores | 2026-03-13 | No supplement. Verified twice. |
| SR-26-0213 | L.M. | Prairie Mutual PPO | 1000 | 600 | 20 | \$30, no deductible | none | N | Y, state why a home test is unsuitable | C. Flores | 2026-03-13 | 90834 is paid at the visit copay, video or in person |
| SR-26-0214 | R.B. | Prairie Mutual PPO | 1000 | 150 | 20 | \$30, no deductible | none | N | Y, state why a home test is unsuitable | C. Flores | 2026-03-13 | Retiree group |
| SR-26-0215 | J.T. | Medicaid managed care | 0 | 0 | 0 | \$0 | none | N | Y, state why a home test is unsuitable | C. Flores | 2026-03-13 | Rides covered, 3 business days' notice |
| SR-26-0216 | P.A. | Prairie Mutual PPO | 1000 | 1000 | 20 | \$30, no deductible | none | N | Y, state why a home test is unsuitable | C. Flores | 2026-03-13 |   |
| SR-26-0217 | M.S. | TrueNorth Health PPO | 750 | 0 | 15 | \$40, no deductible | none | N | Y, state why a home test is unsuitable | C. Flores | 2026-03-13 | Deductible met 02/2026 |
| SR-26-0218 | C.N. | TrueNorth Health HDHP | 3400 | 2900 | 20 | none, deductible applies | none | N | Y, state why a home test is unsuitable | C. Flores | 2026-03-13 |   |
| SR-26-0219 | T.H. | Self-pay |   |   |   |   | none | N | N | C. Flores | 2026-03-13 | Health plan excludes DOT-required testing. Pays at booking. |
| SR-26-0220 | A.V. | Prairie Mutual PPO (dependent) | 1000 | 250 | 20 | \$30, no deductible | none | N | Y, state why a home test is unsuitable | C. Flores | 2026-03-13 | Covered to age 26 |
| SR-26-0221 | G.F. | Medicare Part B | 283 | 0 | 20 | 20% | Medigap Plan G | N | N | C. Flores | 2026-03-13 | Plan G pays the 20%. Patient share \$0. |
| SR-26-0222 | B.L. | Medicare Part B | 283 | 0 | 20 | 20% | Illinois Medicaid (QMB) | N | N | C. Flores | 2026-03-13 | QMB, patient share \$0 |

## booking\_sheet.xlsx

[Open the file](inputs/booking_sheet.xlsx) · Excel workbook, 6 KB

**Sheet: Booking**

| Sleep booking sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Queue of: |   |   | Completed by: |   |   |   |   |   |   |   |   |
| Referral no. | Initials | Plan | Book (menu code) | Second item (menu code) | Priority | Setup and add-ons | Nights or times that work | To finish before the study | Prior auth needed (Y/N) | Reason for attended study (for prior auth) | Patient's estimated cost |

## recommendation\_note\_SL-11.docx

[Open the file](inputs/recommendation_note_SL-11.docx) · Word document, 37 KB

#### Bluffline Pulmonary & Sleep Associates, S.C.

2200 W. Orchard Bluff Road, Peoria, IL 61614 Ph 309-555-0190 Fax 309-555-0191

##### Sleep test recommendation

| **Referral no.**                |     | **Date**      |     |
|---------------------------------|-----|---------------|-----|
| **Patient (initials, age/sex)** |     | **Chart no.** |     |
| **To (referring clinician)**    |     | **Requested** |     |

| **Recommendation**               |                                      |
|----------------------------------|--------------------------------------|
| **Priority**                     |                                      |
| **Why this fits the patient**    |                                      |
| **Other options considered**     |                                      |
| **Safety**                       |                                      |
| **Patient's cost**               | This option: \$ Next best option: \$ |
| **Before the study**             |                                      |
| **What the result will lead to** |                                      |
| **For the referring office**     |                                      |

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Form SL-11, rev. 01/2026. One page per referral.

## referral\_packet\_2026-03-16.pdf

[Open the file](inputs/referral_packet_2026-03-16.pdf) · PDF, 67 KB

```
--- page 1 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 01
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep referral queue, received 03/09 to 03/13/2026
Referral
Pt
Age/sex
Chart
Received
Referred by
Study requested
Page
SR-26-0211
D.K.
44 M
60418
03/09/2026
Jin Morgan
In-lab overnight sleep study
(PSG)
2
SR-26-0212
E.W.
68 F
31977
03/09/2026
Christine Diaz
Home sleep apnea test
4
SR-26-0213
L.M.
36 F
60425
03/10/2026
Samantha James
In-lab overnight sleep study
(PSG)
6
SR-26-0214
R.B.
59 M
48802
03/10/2026
Ravi Sanders
Home sleep apnea test, mailed
wrist device
8
SR-26-0215
J.T.
58 M
27350
03/10/2026
Ravi Sanders
Home sleep apnea test
10
SR-26-0216
P.A.
57 M
22146
03/11/2026
Samantha James
Replacement CPAP machine
and supplies
12
SR-26-0217
M.S.
61 F
58963
03/11/2026
Ravi Sanders
Repeat home sleep apnea test
15
SR-26-0218
C.N.
41 F
60431
03/11/2026
Samantha James
In-lab overnight sleep study
(PSG)
18
SR-26-0219
T.H.
49 M
60433
03/12/2026
Amy Burke
Sleep apnea testing, type per
sleep practice
20
SR-26-0220
A.V.
22 F
60434
03/12/2026
Jin Morgan
Home sleep apnea test
22
SR-26-0221
G.F.
85 F
14408
03/12/2026
Ravi Sanders
Evaluate for sleep apnea, study
of your choice
24
SR-26-0222
B.L.
47 F
39214
03/13/2026
Jin Morgan
Raise CPAP pressure, or new
home sleep test
26
Each referral: the form from the referring office, then our intake questionnaire and phone call. Prior study or device reports
follow the questionnaire where we have them (0216, 0217, 0222).
12 referrals. Assembled by Cheyenne Flores, Scheduling, 03/13/2026.

--- page 2 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 02
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Mason County Primary Care
Havana, IL 62644   Ph 309-555-0142
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0211
Received
03/09/2026
Patient
D.K.
Chart no.
60418
DOB / sex
08/14/1981 M (44 y)
Referred by
Jin Morgan, DO
Requested
In-lab overnight sleep study (PSG)
Reason
Loud snoring, witnessed apneas, daytime
sleepiness. Suspect OSA.
Problem list
- Essential HTN (2022)
- Prediabetes
- Obesity, class 2
- No known heart, lung or neurologic disease
Medications
- lisinopril 20 mg daily
- hydrochlorothiazide 25 mg daily
Allergies: NKDA
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
70 in
254 lb
36.4
17.5 in
142/88
78
97% RA
Pertinent results
02/24/2026: Na 139, K 4.1, HCO3 25, Cr 0.9; A1c 5.8%; TSH 1.9; Hgb 15.1. ECG 2024: NSR.
Visit note (excerpt)
44 y/o M, wife moved to the other bedroom d/t snoring. She has seen him stop breathing "most nights" for at least 2 yrs. Wakes
unrefreshed, 2 coffees before noon. No a.m. headache, no nocturnal dyspnea, no chest pain. Mallampati III, lungs clear, RRR, no
edema. Assume he needs the full overnight study at your lab. Please eval and treat.
Electronically signed: Jin Morgan, DO

--- page 3 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 03
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0211   D.K.   Chart 60418
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
2
Watching TV
2
Sitting inactive in a public place
1
Passenger in a car for an hour
2
Lying down to rest in the afternoon
3
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
3
In a car, stopped in traffic
1
Total
14 / 24
STOP-BANG
Item
Answer
Snore loudly
Yes
Tired or sleepy in the daytime
Yes
Observed to stop breathing
Yes
High blood pressure, or treated for it
Yes
BMI over 35
Yes
Age over 50
No
Neck 17 in or more (M), 16 in or more (F)
Yes
Male
Yes
Total yes
7 / 8
Sleep schedule
Machinist, second shift (2:30-11 pm) Mon-Fri. In bed 1 am, up 8:30 am. Sleeps about 7 h. Same hours on weekends.
Already tried
None.
Intake call
Lives outside Havana, 44 mi from our office. Drives 35 min each way to work; has felt drowsy on the way home, no crash.
Would lose a shift for a lab night and another for a pickup visit. Comfortable with a smartphone. Asked twice what this is
going to cost. Would use CPAP if told he needs it.

--- page 4 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 04
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Central Illinois Heart Consultants
Peoria, IL 61614   Ph 309-555-0118
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0212
Received
03/09/2026
Patient
E.W.
Chart no.
31977
DOB / sex
05/02/1957 F (68 y)
Referred by
Christine Diaz, MD
Requested
Home sleep apnea test
Reason
HFrEF with nocturnal breathing pattern
reported by husband. R/O sleep apnea.
Problem list
- HFrEF, nonischemic, NYHA III
- Permanent atrial fibrillation
- HTN
- CKD 3a
Medications
- sacubitril-valsartan 49/51 mg BID
- metoprolol succinate 100 mg daily
- spironolactone 25 mg daily
- dapagliflozin 10 mg daily
- furosemide 40 mg daily
- apixaban 5 mg BID
Allergies: Sulfa antibiotics (rash)
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
64 in
171 lb
29.3
14.5 in
108/64
72
95% RA
Pertinent results
02/27/2026: Na 137, K 4.6, HCO3 26, Cr 1.2; NT-proBNP 2,140; Hgb 12.8. Echo 01/22/2026: LVEF 30%, LA severely
dilated, est. PASP 38.
Visit note (excerpt)
68 y/o F, on max tolerated GDMT, euvolemic today. Husband describes breathing that "builds up, fades out, then stops"
and restarts, several times an hour, worse on her back. Some snoring. 2-pillow orthopnea, unchanged. Two HF
admissions in the past 12 mo. Thought a home test would be easiest on her.
Electronically signed: Christine Diaz, MD

--- page 5 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 05
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0212   E.W.   Chart 31977
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
1
Watching TV
1
Sitting inactive in a public place
1
Passenger in a car for an hour
1
Lying down to rest in the afternoon
2
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
1
In a car, stopped in traffic
0
Total
7 / 24
STOP-BANG
Item
Answer
Snore loudly
Yes
Tired or sleepy in the daytime
Yes
Observed to stop breathing
Yes
High blood pressure, or treated for it
Yes
BMI over 35
No
Age over 50
Yes
Neck 17 in or more (M), 16 in or more (F)
No
Male
No
Total yes
5 / 8
Sleep schedule
Retired. In bed 10 pm, up 6:30 am. Up to urinate 2-3 times. Naps most afternoons, 45 min.
Already tried
None.
Intake call
Lives in Chillicothe. Does not drive after dark; husband will drive and would like to stay. Says she will do "whatever the
heart doctor needs." Would rather do this once than come back. Uses a regular bed with 2 pillows.

--- page 6 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 06
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Kickapoo Creek Family Medicine
Peoria, IL 61615   Ph 309-555-0167
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0213
Received
03/10/2026
Patient
L.M.
Chart no.
60425
DOB / sex
11/20/1989 F (36 y)
Referred by
Samantha James, APRN, FNP-C
Requested
In-lab overnight sleep study (PSG)
Reason
Insomnia x 14 months, patient requesting
sleep study.
Problem list
- Chronic insomnia
- Mild generalized anxiety
Medications
- zolpidem 5 mg HS PRN (about 3 nights/wk)
- norethindrone 0.35 mg daily
Allergies: NKDA
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
66 in
142 lb
22.9
12.5 in
112/70
66
99% RA
Pertinent results
01/30/2026: CMP normal, HCO3 24; TSH 2.2; Hgb 13.4; ferritin 88.
Visit note (excerpt)
36 y/o F. Takes 2-3 h to fall asleep, at least 5 nights/wk, since a job change in Jan 2025. Watches the clock. Tired but
cannot nap. PHQ-9 5, GAD-7 6, no SI. Bed partner: no snoring, no pauses, no kicking. No leg discomfort, no parasomnia.
Exam normal, Mallampati I. Zolpidem helps some; she does not want to stay on it. Pt would like a full study "to find out
what is wrong."
Electronically signed: Samantha James, APRN, FNP-C

--- page 7 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 07
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0213   L.M.   Chart 60425
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
0
Watching TV
0
Sitting inactive in a public place
0
Passenger in a car for an hour
1
Lying down to rest in the afternoon
2
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
0
In a car, stopped in traffic
0
Total
3 / 24
STOP-BANG
Item
Answer
Snore loudly
No
Tired or sleepy in the daytime
Yes
Observed to stop breathing
No
High blood pressure, or treated for it
No
BMI over 35
No
Age over 50
No
Neck 17 in or more (M), 16 in or more (F)
No
Male
No
Total yes
1 / 8
Sleep schedule
In bed 9:30 pm, asleep about 12:15 am, up 6:15 am. Stays in bed until 8:30 am on weekends. Phone in bed.
Already tried
Melatonin 5 mg (no help). Sleep hygiene handout from PCP. No formal CBT-I; says nobody has offered it.
Intake call
Works from home (HR). Her sister had a sleep study last year and it "found something." Willing to consider other options if
someone explains why. Prefers video visits, lunch hour or after 4 pm.

--- page 8 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 08
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Riverfront Internal Medicine
Peoria, IL 61602   Ph 309-555-0173
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0214
Received
03/10/2026
Patient
R.B.
Chart no.
48802
DOB / sex
03/30/1966 M (59 y)
Referred by
Ravi Sanders, MD
Requested
Home sleep apnea test, mailed wrist device
Reason
Snoring, witnessed apneas, nocturia. Probable
OSA.
Problem list
- HTN
- BPH with LUTS
- Hyperlipidemia
- GERD
Medications
- losartan 100 mg daily
- doxazosin 4 mg HS
- rosuvastatin 10 mg daily
- famotidine 20 mg PRN
Allergies: Penicillin (hives)
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
71 in
232 lb
32.4
16.5 in
138/84
70
96% RA
Pertinent results
12/11/2025: HCO3 26, Cr 1.0, K 4.4; A1c 5.5%; Hgb 14.6; PSA 1.4. ECG 12/2025: NSR, no ST changes.
Visit note (excerpt)
59 y/o M. Wife reports loud snoring and pauses for years, worse since gaining 20 lb. Nods off in front of the TV. No cardiac,
pulmonary or neuro hx. No opioids. Nasal passages patent. LUTS well controlled on the doxazosin, which he has taken since 2021
after failing tamsulosin (dizzy). A friend did the one that comes in the mail and he would like the same.
Electronically signed: Ravi Sanders, MD

--- page 9 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 09
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0214   R.B.   Chart 48802
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
2
Watching TV
2
Sitting inactive in a public place
0
Passenger in a car for an hour
1
Lying down to rest in the afternoon
3
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
2
In a car, stopped in traffic
0
Total
10 / 24
STOP-BANG
Item
Answer
Snore loudly
Yes
Tired or sleepy in the daytime
Yes
Observed to stop breathing
Yes
High blood pressure, or treated for it
Yes
BMI over 35
No
Age over 50
Yes
Neck 17 in or more (M), 16 in or more (F)
No
Male
Yes
Total yes
6 / 8
Sleep schedule
Retired teacher. In bed 10:30 pm, up 6:30 am. Up to urinate once or twice.
Already tried
Nasal strips.
Intake call
Lives in Pekin, 15 min away, days free. Wife can help with equipment. Good hands, good eyesight. Prefers his own bed.
Open to a mask or a mouthpiece.

--- page 10 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 10
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Riverfront Internal Medicine
Peoria, IL 61602   Ph 309-555-0173
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0215
Received
03/10/2026
Patient
J.T.
Chart no.
27350
DOB / sex
07/09/1967 M (58 y)
Referred by
Ravi Sanders, MD
Requested
Home sleep apnea test
Reason
Severe snoring and sleepiness, morning
headaches. OSA eval.
Problem list
- Obesity, class 3
- COPD, FEV1 54% pred (2025)
- HTN
- Type 2 DM
- Chronic leg edema
- Former smoker, 35 pk-yr
Medications
- tiotropium-olodaterol 2 puffs daily
- albuterol HFA PRN
- furosemide 40 mg daily
- lisinopril 40 mg daily
- metformin 1,000 mg BID
Allergies: NKDA
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
68 in
342 lb
52.0
19 in
148/86
92
89% RA, awake, seated
Pertinent results
03/03/2026: Na 140, K 4.3, HCO3 32, Cr 1.0; Hgb 16.9; A1c 7.4%. Echo 08/2025: LVEF 55%, RV mildly dilated, est. PASP 48. No
ABG on file.
Visit note (excerpt)
58 y/o M. Falls asleep in the waiting room. Dull headache on waking most days, clears by 10 am. Daughter reports snoring, gasping
and long pauses. No fever, sputum at baseline, no recent exacerbation (last 06/2025). No opioids or sedatives. 2+ edema to mid-shin.
Not on home O2. He dislikes hospitals, so asking for the home test first.
Electronically signed: Ravi Sanders, MD

--- page 11 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 11
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0215   J.T.   Chart 27350
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
3
Watching TV
2
Sitting inactive in a public place
2
Passenger in a car for an hour
2
Lying down to rest in the afternoon
3
Sitting and talking to someone
1
Sitting quietly after lunch, no alcohol
2
In a car, stopped in traffic
1
Total
16 / 24
STOP-BANG
Item
Answer
Snore loudly
Yes
Tired or sleepy in the daytime
Yes
Observed to stop breathing
Yes
High blood pressure, or treated for it
Yes
BMI over 35
Yes
Age over 50
Yes
Neck 17 in or more (M), 16 in or more (F)
Yes
Male
Yes
Total yes
8 / 8
Sleep schedule
On disability application. In recliner 11 pm to 7 am, wakes often. Dozes 2-3 h in the day.
Already tried
None. Never on CPAP or oxygen.
Intake call
Sleeps in a recliner, cannot lie flat. Anxious about "being wired up in a hospital"; calmer when told the lab is our own
building and that his sister could stay with him. Does not drive now. Plan covers rides with 3 business days' notice. Says
he would wear a mask if it stopped the headaches.

--- page 12 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 12
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Kickapoo Creek Family Medicine
Peoria, IL 61615   Ph 309-555-0167
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0216
Received
03/11/2026
Patient
P.A.
Chart no.
22146
DOB / sex
10/11/1968 M (57 y)
Referred by
Samantha James, APRN, FNP-C
Requested
Replacement CPAP machine and
supplies
Reason
Known OSA, off CPAP, machine from
2019.
Problem list
- OSA, severe (dx 2019)
- HTN, controlled
- Obesity, improving on tirzepatide
- Hyperlipidemia
Medications
- tirzepatide 12.5 mg SC weekly
- amlodipine 5 mg daily
- atorvastatin 20 mg daily
Allergies: NKDA
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
70 in
228 lb
32.7
16 in
122/76
68
97% RA
Pertinent results
02/18/2026: HCO3 25, Cr 0.9; A1c 5.4%; Hgb 14.9. ECG 2025: NSR.
Visit note (excerpt)
57 y/o M. Weight 296 lb at time of 2019 study, 228 lb today, stable x 4 mo. Stopped CPAP in Nov 2025: pressure felt too
strong, swallowing air, mask leaking. Feels fine without it. Lisinopril stopped in Jan, BP good on amlodipine alone. Asks if
he still has apnea. Please advise on new machine.
Electronically signed: Samantha James, APRN, FNP-C

--- page 13 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 13
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0216   P.A.   Chart 22146
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
1
Watching TV
1
Sitting inactive in a public place
0
Passenger in a car for an hour
1
Lying down to rest in the afternoon
2
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
0
In a car, stopped in traffic
0
Total
5 / 24
STOP-BANG
Item
Answer
Snore loudly
Yes
Tired or sleepy in the daytime
No
Observed to stop breathing
No
High blood pressure, or treated for it
Yes
BMI over 35
No
Age over 50
Yes
Neck 17 in or more (M), 16 in or more (F)
No
Male
Yes
Total yes
4 / 8
Sleep schedule
Office manager, days. In bed 10:30 pm, up 6 am.
Already tried
CPAP 13 cm H2O, 2019 to Nov 2025, good use until the last year.
Intake call
Lives in Bartonville, 10 min away. Wife hears light snoring when he is on his back, no pauses. Will go back on treatment if
it is still needed, "but not at that pressure." Can pick up equipment any day after 4 pm.

--- page 14 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 14
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Polysomnogram report (attended, split-night)
SR-26-0216   P.A.   Chart 22146    Date: 04/16/2019
Weight / BMI at study
296 lb / 42.5
Diagnostic sleep time
2 h 24 min
AHI, diagnostic portion
34.2 per h
Supine AHI / non-supine AHI
61.0 / 21.5 per h
Central apnea index
0.4 per h
Lowest SpO2
78%
Time below 88%
11 min
Titration
CPAP 13 cm H2O, residual AHI 2.6, supine REM seen
Impression
Severe obstructive sleep apnea, worse supine. CPAP 13 cm H2O with heated humidity. Repeat assessment with a weight
change of 10% or more.

--- page 15 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 15
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Riverfront Internal Medicine
Peoria, IL 61602   Ph 309-555-0173
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0217
Received
03/11/2026
Patient
M.S.
Chart no.
58963
DOB / sex
06/25/1964 F (61 y)
Referred by
Ravi Sanders, MD
Requested
Repeat home sleep apnea test
Reason
First home test "normal", still symptomatic.
Problem list
- HTN, above goal on 3 drugs
- Type 2 DM
- Obesity, class 1
Medications
- chlorthalidone 25 mg daily
- amlodipine 10 mg daily
- valsartan 320 mg daily
- metformin 1,000 mg BID
- empagliflozin 10 mg daily
Allergies: ACE inhibitor (cough)
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
65 in
201 lb
33.4
16 in
152/90
76
96% RA
Pertinent results
02/20/2026: Na 138, K 3.9, HCO3 25, Cr 0.8; A1c 6.9%; Hgb 13.7. Aldosterone/renin ratio normal 11/2025.
Visit note (excerpt)
61 y/o F. Home test at your office on 02/04 read as low, but she is no better: snores nightly, husband's aide has watched her stop
breathing, wakes choking about once a week. Home BPs 145-155/85-90 with good adherence. No heart failure, lung disease, stroke or
opioids. Can we repeat the home test?
Electronically signed: Ravi Sanders, MD

--- page 16 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 16
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0217   M.S.   Chart 58963
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
2
Watching TV
2
Sitting inactive in a public place
1
Passenger in a car for an hour
1
Lying down to rest in the afternoon
3
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
2
In a car, stopped in traffic
1
Total
12 / 24
STOP-BANG
Item
Answer
Snore loudly
Yes
Tired or sleepy in the daytime
Yes
Observed to stop breathing
Yes
High blood pressure, or treated for it
Yes
BMI over 35
No
Age over 50
Yes
Neck 17 in or more (M), 16 in or more (F)
Yes
Male
No
Total yes
6 / 8
Sleep schedule
Retired in 2024 to care for her husband. In bed 10 pm, up 6 am, up once or twice with him.
Already tried
Home test 02/04/2026 (report attached).
Intake call
Husband has dementia and cannot be alone at night, which is why she wants another home test. Daughter can stay over
on a Friday or Saturday night. Says the nose tubing "came off and I didn't notice." Only wants to do this one more time.
Lives in Peoria Heights, drives.

--- page 17 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 17
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Home sleep apnea test report (type 3 kit)
SR-26-0217   M.S.   Chart 58963    Date: 02/04/2026
Recording time
6 h 12 min
Time with usable flow signal
2 h 20 min (cannula off from 12:41 am)
Time with usable oximetry
6 h 05 min
Respiratory event index (usable flow time)
4.1 per h
Oxygen desaturation index, 3%
19.0 per h
Lowest SpO2
81%
Time below 88%
14 min
Position, usable flow time
Left side 94%
Impression
REI 4.1 per h over the usable flow time. Flow signal lost for most of the night. Reviewed and released 02/09/2026.

--- page 18 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 18
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Kickapoo Creek Family Medicine
Peoria, IL 61615   Ph 309-555-0167
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0218
Received
03/11/2026
Patient
C.N.
Chart no.
60431
DOB / sex
12/03/1984 F (41 y)
Referred by
Samantha James, APRN, FNP-C
Requested
In-lab overnight sleep study (PSG)
Reason
Restless legs, please do PSG to look for
periodic limb movements.
Problem list
- Leg discomfort at night
- Depression, in remission
- Heavy menstrual bleeding
Medications
- escitalopram 10 mg daily
- diphenhydramine 50 mg HS (OTC, nightly)
- ibuprofen PRN
Allergies: NKDA
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
63 in
152 lb
26.9
13 in
116/72
74
99% RA
Pertinent results
02/25/2026: Hgb 11.6, MCV 78, plt 340; HCO3 24, Cr 0.7; A1c 5.2%; TSH 2.6. Ferritin not done.
Visit note (excerpt)
41 y/o F. Crawling, "fizzy" feeling in both calves with an urge to move, starts about 8 pm when she sits down, better as
soon as she walks, gone by morning. 5-6 nights/wk for 8 mo. Delays sleep by an hour. Partner notes some kicking, no
snoring or pauses. Pulses and monofilament normal, no edema. Mother has RLS. Periods heavy, 7 days.
Electronically signed: Samantha James, APRN, FNP-C

--- page 19 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 19
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0218   C.N.   Chart 60431
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
1
Watching TV
1
Sitting inactive in a public place
0
Passenger in a car for an hour
1
Lying down to rest in the afternoon
3
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
1
In a car, stopped in traffic
0
Total
7 / 24
STOP-BANG
Item
Answer
Snore loudly
No
Tired or sleepy in the daytime
Yes
Observed to stop breathing
No
High blood pressure, or treated for it
No
BMI over 35
No
Age over 50
No
Neck 17 in or more (M), 16 in or more (F)
No
Male
No
Total yes
1 / 8
Sleep schedule
Dental assistant, days. In bed 10 pm, asleep about 11:15 pm, up 6 am.
Already tried
Stretching, magnesium. Diphenhydramine since the fall; legs are "if anything worse."
Intake call
Has not met her deductible and is worried about the bill. Two kids at home, a night away is hard but possible. Wants the
legs to stop; not set on a study. Lives in Dunlap.

--- page 20 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 20
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Tazewell Occupational Health
East Peoria, IL 61611   Ph 309-555-0129
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0219
Received
03/12/2026
Patient
T.H.
Chart no.
60433
DOB / sex
04/22/1976 M (49 y)
Referred by
Amy Burke, PA-C
Requested
Sleep apnea testing, type per sleep
practice
Reason
Commercial driver (CDL-A). OSA
screening required by medical examiner.
Problem list
- HTN, controlled
- Obesity, class 3
Medications
- lisinopril 40 mg daily
- amlodipine 5 mg daily
Allergies: NKDA
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
72 in
305 lb
41.4
18 in
134/84
80
96% RA
Pertinent results
01/15/2026: HCO3 25, Cr 1.0; A1c 5.7%; Hgb 15.4; UA neg. ECG 01/15/2026: NSR.
Visit note (excerpt)
49 y/o M, DOT exam 01/15/2026. BMI over 40, neck 18 in, HTN. Denies sleepiness. No crashes or near misses. No
cardiac, pulmonary or neuro hx. Mallampati IV. Issued 90-day certificate, expires 04/15/2026, pending sleep testing. Need
a result that can be tied to the driver. If positive we need evidence of effective treatment before recertifying.
Electronically signed: Amy Burke, PA-C

--- page 21 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 21
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0219   T.H.   Chart 60433
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
0
Watching TV
0
Sitting inactive in a public place
0
Passenger in a car for an hour
1
Lying down to rest in the afternoon
1
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
0
In a car, stopped in traffic
0
Total
2 / 24
STOP-BANG
Item
Answer
Snore loudly
Yes
Tired or sleepy in the daytime
No
Observed to stop breathing
No
High blood pressure, or treated for it
Yes
BMI over 35
Yes
Age over 50
No
Neck 17 in or more (M), 16 in or more (F)
Yes
Male
Yes
Total yes
5 / 8
Sleep schedule
Regional routes, home Fri evening to Mon morning. Sleeps 10 pm to 5 am, in own bed Fri-Sun.
Already tried
None.
Intake call
Lives in Morton, sleeps alone. Off the road means no pay. Available weekends only until April. Paying for this himself.
Prefers home. Says he will use CPAP if it keeps his card.

--- page 22 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 22
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Mason County Primary Care
Havana, IL 62644   Ph 309-555-0142
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0220
Received
03/12/2026
Patient
A.V.
Chart no.
60434
DOB / sex
09/17/2003 F (22 y)
Referred by
Jin Morgan, DO
Requested
Home sleep apnea test
Reason
Excessive daytime sleepiness, ?sleep apnea.
Problem list
- Hypersomnia, unexplained
- Depression and anxiety, stable 2 yrs
Medications
- sertraline 100 mg daily
- levonorgestrel IUD
Allergies: NKDA
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
64 in
148 lb
25.4
13 in
110/68
70
99% RA
Pertinent results
02/26/2026: CBC normal, Hgb 13.1; ferritin 61; HCO3 24; TSH 1.7; hCG neg.
Visit note (excerpt)
22 y/o F student. Sleepy every day since age 19 despite 8 h in bed. Falls asleep in class; short naps refresh her. Knees buckle and jaw
goes slack for a few seconds when she laughs hard, about twice a month, stays aware. Sleep paralysis weekly, vivid dreams at sleep
onset. Roommate: no snoring. Normal neuro exam. Mood good on sertraline; PHQ-9 4. One prior depressive episode with passive SI
at 19, before treatment.
Electronically signed: Jin Morgan, DO

--- page 23 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 23
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0220   A.V.   Chart 60434
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
3
Watching TV
3
Sitting inactive in a public place
2
Passenger in a car for an hour
3
Lying down to rest in the afternoon
3
Sitting and talking to someone
1
Sitting quietly after lunch, no alcohol
3
In a car, stopped in traffic
1
Total
19 / 24
STOP-BANG
Item
Answer
Snore loudly
No
Tired or sleepy in the daytime
Yes
Observed to stop breathing
No
High blood pressure, or treated for it
No
BMI over 35
No
Age over 50
No
Neck 17 in or more (M), 16 in or more (F)
No
Male
No
Total yes
1 / 8
Sleep schedule
In bed 11 pm, up 7:30 am. Naps 20-30 min once or twice a day. No shift work.
Already tried
Caffeine, 3 energy drinks a day.
Intake call
Nodded off at a red light in January; still driving to campus. THC gummy 2-3 nights a week. Spring break is over, finals
end 05/08; can give up one full night and the next day on most weekdays. On her father's plan. Lives in Peoria during
term.

--- page 24 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 24
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Riverfront Internal Medicine
Peoria, IL 61602   Ph 309-555-0173
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0221
Received
03/12/2026
Patient
G.F.
Chart no.
14408
DOB / sex
02/08/1941 F (85 y)
Referred by
Ravi Sanders, MD
Requested
Evaluate for sleep apnea, study of your choice
Reason
Assisted living staff report loud snoring with
pauses.
Problem list
- Alzheimer disease, moderate (MoCA 12/30, 11/2025)
- HTN
- Osteoarthritis
- Edentulous, full dentures
- Falls x 2 in past year
Medications
- amlodipine 5 mg daily
- donepezil 10 mg HS
- temazepam 15 mg HS
- acetaminophen 650 mg TID
Allergies: Codeine (nausea)
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
61 in
138 lb
26.1
14 in
128/70
68
95% RA
Pertinent results
01/12/2026: HCO3 26, Cr 0.8; Hgb 12.6; TSH 3.1. Echo 2024: LVEF 60%. ECG 2025: NSR.
Visit note (excerpt)
85 y/o F, assisted living x 2 yrs. Night aide hears snoring and 10-15 s pauses when she is on her back, much less on her side. Daytime
function at baseline; naps after lunch. No nocturnal agitation, no HF, no stroke. Temazepam since a hospital stay in Dec. DNR,
comfort and function are the stated goals. Staff asked for the referral.
Electronically signed: Ravi Sanders, MD

--- page 25 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 25
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0221   G.F.   Chart 14408
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
1
Watching TV
1
Sitting inactive in a public place
0
Passenger in a car for an hour
1
Lying down to rest in the afternoon
2
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
1
In a car, stopped in traffic
0
Total
6 / 24
STOP-BANG
Item
Answer
Snore loudly
Yes
Tired or sleepy in the daytime
No
Observed to stop breathing
Yes
High blood pressure, or treated for it
Yes
BMI over 35
No
Age over 50
Yes
Neck 17 in or more (M), 16 in or more (F)
No
Male
No
Total yes
4 / 8
Sleep schedule
Staff: in bed 8:30 pm, up 6:30 am, sleeps through most nights.
Already tried
None.
Intake call
Spoke with daughter (health care POA). In hospital in December her mother pulled off the oxygen tubing and a monitor
every night. Daughter does not want a mask or a mouthpiece tried and would not agree to a night away from the facility:
"If it won't change what we do, I'd rather not put her through it." Wants to know what staff can do about it.

--- page 26 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 26
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Mason County Primary Care
Havana, IL 62644   Ph 309-555-0142
REFERRAL: SLEEP SERVICES
Bluffline ref.
SR-26-0222
Received
03/13/2026
Patient
B.L.
Chart no.
39214
DOB / sex
12/29/1978 F (47 y)
Referred by
Jin Morgan, DO
Requested
Raise CPAP pressure, or new home sleep test
Reason
OSA on CPAP, tired again, machine shows
high AHI.
Problem list
- OSA, moderate (home test 2021, AHI 24)
- Opioid use disorder, on methadone since 10/2024
- Chronic low back pain
- Anxiety
Medications
- methadone 70 mg daily (clinic-dosed)
- clonazepam 0.5 mg HS
- gabapentin 300 mg TID
- naloxone nasal spray, has at home
Allergies: NKDA
Vitals
Ht
Wt
BMI
Neck
BP
HR
SpO2
65 in
189 lb
31.4
15.5 in
124/78
64
94% RA
Pertinent results
02/23/2026: HCO3 29, Cr 0.8; Hgb 12.9; TSH 2.0. ECG 02/2026: NSR, QTc 448. Echo 2025: LVEF 60%.
Visit note (excerpt)
47 y/o F. Did well on CPAP 2021-2024. Over the past year wakes unrefreshed, foggy, boyfriend says she "just stops breathing,
quietly" with the mask on. Wears it every night. Methadone dose last raised Sept 2025; stable recovery, does not want it changed.
Lungs clear, no smoking, no edema.
Electronically signed: Jin Morgan, DO

--- page 27 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 27
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
Sleep intake questionnaire    SR-26-0222   B.L.   Chart 39214
Epworth Sleepiness Scale (0 never, 3 high chance of dozing)
Situation
Score
Sitting and reading
2
Watching TV
2
Sitting inactive in a public place
1
Passenger in a car for an hour
2
Lying down to rest in the afternoon
3
Sitting and talking to someone
0
Sitting quietly after lunch, no alcohol
2
In a car, stopped in traffic
1
Total
13 / 24
STOP-BANG
Item
Answer
Snore loudly
No
Tired or sleepy in the daytime
Yes
Observed to stop breathing
Yes
High blood pressure, or treated for it
No
BMI over 35
No
Age over 50
No
Neck 17 in or more (M), 16 in or more (F)
No
Male
No
Total yes
2 / 8
Sleep schedule
In bed 10:30 pm, up 6 am. Methadone clinic 7 am Mon-Sat, one take-home for Sunday.
Already tried
Auto-CPAP 8-16 cm H2O, full use. New mask in January, no leak.
Intake call
Lives in Havana; boyfriend can drive. Has done a lab study elsewhere for back surgery and did not mind it. Must be able
to leave by 6:15 am on clinic days. Likes her machine, will wear whatever works.

--- page 28 of 28 ---
BLUFFLINE PULM & SLEEP  INTAKE  309-555-0190   REFERRAL QUEUE 03/16/2026
P. 28
Triage copy. Name and address withheld; identify by referral number, initials and chart number.
Bluffline Pulmonary & Sleep Associates, S.C.
CPAP device download
SR-26-0222   B.L.   Chart 39214    Date: 02/11/2026 to 03/12/2026 (30 nights)
Device / mode
Auto-CPAP, 8 to 16 cm H2O
Nights used
30 of 30
Nights 4 h or more
29 of 30 (97%)
Average use, nights used
6 h 41 min
Pressure, median / 95th percentile
9.2 / 11.8 cm H2O
Leak, 95th percentile
8 L/min (limit 24)
Residual AHI
18.6 per h
Obstructive apnea index
2.1
Clear-airway (central) apnea index
14.2
Hypopnea index
2.3
Periodic breathing
6% of night
Comment
For comparison, download 03/2024: residual AHI 2.8, clear-airway index 0.9.
```

## sleep\_study\_menu\_SL-04.docx

[Open the file](inputs/sleep_study_menu_SL-04.docx) · Word document, 38 KB

#### Sleep study menu and device sheet

Bluffline Pulmonary & Sleep Associates, S.C. SL-04, rev. 01/2026. Openings updated 03/13/2026.  
Kept by Yuki Hansen, RPSGT, Sleep Lab Manager

##### What we book

| **Code** | **Study or service**                                                               | **CPT**                | **Where**                                               | **First routine opening** |
|----------|------------------------------------------------------------------------------------|------------------------|---------------------------------------------------------|---------------------------|
| H1       | Home test, wrist PAT device, 1 night, disposable                                   | 95800                  | Mailed to home, app on patient's phone                  | Ships in 2 business days  |
| H2       | Home test, type 3 kit, 1 night                                                     | 95806 (Medicare G0399) | Picked up at office, 20 min teaching, returned next day | 03/24/2026                |
| L1       | Diagnostic PSG, attended, full night                                               | 95810                  | Sleep lab, 2nd floor                                    | 04/21/2026                |
| L2       | Split-night PSG, attended                                                          | 95811                  | Sleep lab                                               | 04/21/2026                |
| L3       | PAP titration, attended, full night (CPAP, bilevel, bilevel with backup rate, ASV) | 95811                  | Sleep lab                                               | 04/21/2026                |
| L4       | Diagnostic PSG with next-day MSLT                                                  | 95810 + 95805          | Sleep lab, out about 5 pm next day                      | 05/12/2026                |
| A1       | Actigraphy, 14 days, with sleep diary                                              | 95803                  | Picked up at office                                     | 03/19/2026                |
| B1       | Ferritin, iron and TIBC, drawn here                                                | 82728, 83540, 83550    | Office lab, 7 to 11 am                                  | Any weekday               |
| C1       | CBT-I, 6-visit course, 45 min each                                                 | 90834 per visit        | Video or office, psychologist                           | 03/30/2026                |
| V1       | New patient sleep visit                                                            | 99204                  | Office or video                                         | 04/09/2026                |
| N0       | No study or service here                                                           |                        |                                                         |                           |

##### Home devices

|                       | **H1 wrist PAT**                                                                                                      | **H2 type 3 kit**                                                          |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| Records               | Peripheral arterial tone, oximetry, pulse, actigraphy                                                                 | Nasal pressure, chest and abdominal effort, oximetry, pulse, body position |
| Not for               | Alpha-blocker use; sustained non-sinus rhythm or paced rhythm; short-acting nitrate within 3 h                        | Anyone who cannot place belts and cannula and has no helper                |
| Central events        | Not used here to rule in or rule out central apnea                                                                    | Effort belts show central apneas; no CO2, no EEG                           |
| Setup                 | One wrist unit and finger probe. Needs a smartphone                                                                   | Two belts, cannula, finger probe                                           |
| Driver identification | Locked wristband with serial number, removed by our staff or cut and returned. Accepted by DOT examiners we work with | None                                                                       |
| 2025 results          | 412 tests, 4% without a usable night                                                                                  | 638 tests, 11% without a usable night, mostly cannula off                  |
| Results back          | 5 business days after the night                                                                                       | 5 business days after return                                               |

A home night counts only with 4 h or more of usable flow (or PAT) and oximetry.

##### Sleep lab

- Attended nights run Tuesday through Saturday, 4 beds. MSLT follows Tuesday, Wednesday or Thursday nights. Arrive 8 pm, lights on 6 am; earlier on request.

- L2 switches to PAP when at least 2 h of recording shows AHI 20 or more and at least 3 h remain. If it does not switch, the night is completed and billed as L1.

- Transcutaneous CO2 can be added to any attended study. No separate charge. Write it on the booking sheet.

- Oxygen is available by protocol. The technologist calls the on-call physician for SpO2 at or below 80% for 5 min.

- ASV is not started on a study night when LVEF is 45% or below.

- Beds adjust to 60 degrees, limit 500 lb. Each room has a recliner; one family member or aide may stay.

- Urine drug screen is collected the morning of an MSLT. The ordering clinician sets medication and diary preparation.

- 2025: 1,106 attended nights, 2% unsatisfactory. No-show or late cancel 14% (home tests 3%).

##### Priority

| **Level** | **Meaning**                                                                                                                                                                                                                                     |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Expedited | Attended: one of two held beds a week, within 10 business days. Home: ships or is handed out next business day. Used for suspected hypoventilation or low awake SpO2, unstable breathing on current treatment, or a fixed work or surgery date. |
| Routine   | First routine opening above.                                                                                                                                                                                                                    |

##### Arterial blood gas

Not drawn here. Order at the hospital outpatient lab; same-week slots, result to us same day.
