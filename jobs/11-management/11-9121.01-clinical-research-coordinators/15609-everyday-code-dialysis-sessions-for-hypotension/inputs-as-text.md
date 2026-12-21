# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CRS-BV104-CM\_Endpoint\_Coding\_Manual\_v2.1.pdf

[Open the file](inputs/CRS-BV104-CM_Endpoint_Coding_Manual_v2.1.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Calloway Renal Systems, Inc.   CRS-BV104-CM v2.1   Confidential
Page 1
Endpoint Coding Manual
Intradialytic hypotension (IDH) by treatment session
Item
Detail
Study
STEADY-HD: relative blood volume guided versus conventional ultrafiltration in adults on
maintenance hemodialysis
Protocol
CRS-BV-104 (two-period, single-arm, device: VolSense UF controller)
Document
CRS-BV104-CM, version 2.1, effective 12 January 2026
Sponsor
Calloway Renal Systems, Inc., Minneapolis, MN
Applies to
Cohort 1 and Cohort 2, all clinics
1. Scope and sources
Each subject has six scheduled sessions in the baseline period (conventional UF, sessions B1 to B6) and six
in the guided period (VolSense controller on, sessions G1 to G6). The coder reads the treatment summary, the
flowsheet and the nursing notes for each scheduled session and completes one row of form CRS-BV104-F07.
The flowsheet is the source for blood pressures. The nursing notes are the source for symptoms, interventions
and reasons. Use the time charted on each.
2. Session status
Code
Meaning
Rule
EV
Evaluable
Delivered time is at least 50% of prescribed time and there are at least 4 valid
intradialytic readings. A session that falls short of this is still EV if it met IDH-N or
IDH-S before it ended.
NE
Run but not evaluable
Treatment started but the EV rule is not met.
MS
Not run
No treatment at the study clinic for that scheduled session.
A make-up treatment run before the next scheduled session counts as the scheduled session. Enter the date it
was run.
For NE rows, enter every measurement that exists and leave IDH-N, IDH-S, severity and time blank. For MS
rows, enter only the status and the rationale.
3. Blood pressure readings
•
Pre-HD SBP. The flowsheet reading with phase PRE. If there are two, use the later one.
•
Intradialytic readings. Flowsheet readings with phase INTRA, including rechecks. PRE and POST
readings are never counted, so a fall or a symptom that appears only after treatment has ended is not
coded.
•
Excluded readings. Exclude an intradialytic reading only when a note says the reading itself was faulty
(cuff position, arm movement, wrong cuff) and a repeat was taken within 5 minutes. All others stand,
however low.
•
Nadir SBP is the lowest valid intradialytic SBP. Max SBP fall is pre-HD SBP minus nadir SBP.

--- page 2 of 4 ---
Calloway Renal Systems, Inc.   CRS-BV104-CM v2.1   Confidential
Page 2
4. IDH definitions
Code each definition 1 (met) or 0 (not met). They are independent: a session may meet either, both or neither.
IDH-N (nadir). Any valid intradialytic SBP below 90 mmHg, or below 100 mmHg when pre-HD SBP is 160
mmHg or higher. Symptoms are not needed.
IDH-S (symptomatic, primary endpoint). All three of the following around the same reading:
a. a valid intradialytic SBP at least 20 mmHg below pre-HD SBP;
b. a qualifying symptom (section 5) charted within 15 minutes before or after that reading; and
c.
a qualifying intervention (section 6) charted within 15 minutes before or after that reading.
Time of first IDH reading is the flowsheet time of the earliest reading that meets either definition.
5. Symptom codes
Code every symptom charted while the subject is on treatment, whether or not the session meets IDH.
Separate codes with a semicolon. Do not code a symptom the subject denies, or one that was present before
treatment started and is charted as unchanged. Signs noted by staff such as pallor or sweating are not coded.
Code
Symptom
Notes
CR
Muscle cramps
Any site. Includes "charley horse".
DZ
Dizziness or lightheadedness
Includes woozy, faint, dimming vision.
NV
Nausea or vomiting
Includes queasiness, gagging, dry heaves.
AB
Abdominal discomfort
YW
Yawning or sighing
Repeated; charted as a finding by staff or reported by the subject.
RA
Restlessness or anxiety
LOC
Loss of consciousness
Any duration, including brief unresponsiveness.
OT
Any other complaint
For example headache, itching, feeling cold. Not a qualifying
symptom for IDH-S.
6. Intervention codes
Code every action staff took in response to falling blood pressure or a symptom, whether or not the session
meets IDH. The following are not interventions and are not coded:
•
UF changes made automatically by the VolSense controller;
•
saline used to flush or clear the circuit, or for rinseback;
•
UF paused or blood flow lowered for a machine, access or comfort reason;
•
scheduled medicines, including pre-dialysis midodrine, and medicines given for OT symptoms;
•
treatment shortened for a personal or technical reason.
Code
Intervention
Notes
UFS
UF stopped or set to minimum
If UF is later resumed at a lower rate, code UFS only.
UFR
UF rate or UF goal lowered by staff
NS
Normal saline bolus
Enter total volume in the saline column.

--- page 3 of 4 ---
Calloway Renal Systems, Inc.   CRS-BV104-CM v2.1   Confidential
Page 3
Code
Intervention
Notes
POS
Repositioned for BP
Trendelenburg, reclined, legs or feet raised.
BFR
Blood flow rate lowered
TMP
Dialysate temperature lowered
O2
Oxygen started
TX
Treatment ended early
Only when ended because of falling BP or a symptom.
7. Severity grade
Grade
Rule
0
Neither definition met.
1
IDH-N met, IDH-S not met, and nothing in grade 3 applies.
2
IDH-S met and nothing in grade 3 applies.
3
Either definition met, and any of: treatment ended more than 15 minutes early because of the event; loss of
consciousness; transfer to an emergency department or hospital.
8. Ultrafiltration rate
UF rate (mL/kg/h) = UF removed (mL) / delivered time (h) / post-HD weight (kg). Report one decimal for every
session that was run, including NE. Set the flag to 1 when the unrounded rate is above 13, otherwise 0.
9. Subject and cohort summary
Use EV sessions only. The IDH-N and IDH-S rates are the number of sessions meeting the definition divided
by the number of EV sessions in that period, as a per cent. Change in IDH-S rate is (guided rate minus
baseline rate) / baseline rate, as a per cent, worked from unrounded rates. Assign the response class by the
first rule that fits:
Class
Meaning
Rule
NC
Not classifiable
Fewer than 4 EV sessions in either period.
NBE
No baseline events
IDH-S rate is zero in both periods.
WOR
Worsened
Guided IDH-S rate is higher than baseline.
RES
Responder
Guided IDH-S rate is at least 50% lower than baseline.
NR
Non-responder
All others.
Leave the change blank for NC and for any subject with a baseline IDH-S rate of zero. The Cohort 2 row pools
sessions across all subjects, NC subjects included (total IDH sessions / total EV sessions), and has no
response class.
10. Rationale
One line, in the coder's own words, citing the reading or note time relied on. It is required when a session is NE
or MS; when IDH-N or IDH-S is 1; when a reading was excluded; when any symptom or intervention was
coded but IDH-S is 0; and when treatment ended early. Otherwise leave it blank.

--- page 4 of 4 ---
Calloway Renal Systems, Inc.   CRS-BV104-CM v2.1   Confidential
Page 4
11. Worked examples
Source
Coding
Pre-HD SBP 138. At 09:30 SBP 112. Note 09:33:
"Nausea. UF off."
Fall of 26 with a symptom and an intervention in the
window. IDH-N 0, IDH-S 1, NV, UFS, grade 2.
Pre-HD SBP 158. At 13:05 SBP 92. Note 13:06: "No
complaints. UF rate down."
Pre-HD SBP is under 160, so the limit is 90. IDH-N 0,
IDH-S 0, UFR, grade 0.
Pre-HD SBP 181. At 08:15 SBP 97. Note 08:17:
"Asymptomatic, observing."
IDH-N 1 (limit is 100), IDH-S 0, no codes, grade 1.
Pre-HD SBP 133. At 10:00 SBP 109, no note. Note 10:50:
"Cramp L foot, NS 100 mL", SBP 124 at 10:49.
Cramp and saline are not within 15 minutes of a qualifying
reading. IDH-S 0, CR, NS, 100 mL, grade 0.
Revision history
Version
Date
Change
1.0
14 Jul 2025
First issue.
2.0
03 Nov 2025
IDH-N limit of 100 mmHg added for pre-HD SBP of 160 or higher. Rationale column
added to F07.
2.1
12 Jan 2026
Automatic controller changes stated as not an intervention (section 6). Cohort row
added (section 9).
```

## CRS-BV104-F07\_Coding\_Sheet\_Cohort2.xlsx

[Open the file](inputs/CRS-BV104-F07_Coding_Sheet_Cohort2.xlsx) · Excel workbook, 18 KB

**Sheet: Session\_Coding**

| STEADY-HD (CRS-BV-104)  Session Coding Sheet, Cohort 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form CRS-BV104-F07 v2.0   Complete per Endpoint Coding Manual v2.1. One row per scheduled session. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coded by: |   |   | Date coded: |   |   |   |   |   |   |   |   |   |   |   |   |
| Session ID | Subject | Period | Date scheduled | Date run | Session status | Pre-HD SBP | Valid intra-HD readings (n) | Excluded readings (n) | Nadir SBP | Max SBP fall | IDH-N | IDH-S | Symptom codes | Intervention codes | Saline given (mL) |
| 201-B1 | STD-201 | Baseline | 2026-01-05 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-B2 | STD-201 | Baseline | 2026-01-07 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-B3 | STD-201 | Baseline | 2026-01-09 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-B4 | STD-201 | Baseline | 2026-01-12 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-B5 | STD-201 | Baseline | 2026-01-14 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-B6 | STD-201 | Baseline | 2026-01-16 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-G1 | STD-201 | Guided | 2026-01-19 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-G2 | STD-201 | Guided | 2026-01-21 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-G3 | STD-201 | Guided | 2026-01-23 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-G4 | STD-201 | Guided | 2026-01-26 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-G5 | STD-201 | Guided | 2026-01-28 |   |   |   |   |   |   |   |   |   |   |   |   |
| 201-G6 | STD-201 | Guided | 2026-01-30 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-B1 | STD-202 | Baseline | 2026-01-05 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-B2 | STD-202 | Baseline | 2026-01-07 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-B3 | STD-202 | Baseline | 2026-01-09 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-B4 | STD-202 | Baseline | 2026-01-12 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-B5 | STD-202 | Baseline | 2026-01-14 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-B6 | STD-202 | Baseline | 2026-01-16 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-G1 | STD-202 | Guided | 2026-01-19 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-G2 | STD-202 | Guided | 2026-01-21 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-G3 | STD-202 | Guided | 2026-01-23 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-G4 | STD-202 | Guided | 2026-01-26 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-G5 | STD-202 | Guided | 2026-01-28 |   |   |   |   |   |   |   |   |   |   |   |   |
| 202-G6 | STD-202 | Guided | 2026-01-30 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-B1 | STD-203 | Baseline | 2026-01-06 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-B2 | STD-203 | Baseline | 2026-01-08 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-B3 | STD-203 | Baseline | 2026-01-10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-B4 | STD-203 | Baseline | 2026-01-13 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-B5 | STD-203 | Baseline | 2026-01-15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-B6 | STD-203 | Baseline | 2026-01-17 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-G1 | STD-203 | Guided | 2026-01-20 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-G2 | STD-203 | Guided | 2026-01-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-G3 | STD-203 | Guided | 2026-01-24 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-G4 | STD-203 | Guided | 2026-01-27 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-G5 | STD-203 | Guided | 2026-01-29 |   |   |   |   |   |   |   |   |   |   |   |   |
| 203-G6 | STD-203 | Guided | 2026-01-31 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-B1 | STD-204 | Baseline | 2026-01-06 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-B2 | STD-204 | Baseline | 2026-01-08 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-B3 | STD-204 | Baseline | 2026-01-10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-B4 | STD-204 | Baseline | 2026-01-13 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-B5 | STD-204 | Baseline | 2026-01-15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-B6 | STD-204 | Baseline | 2026-01-17 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-G1 | STD-204 | Guided | 2026-01-20 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-G2 | STD-204 | Guided | 2026-01-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-G3 | STD-204 | Guided | 2026-01-24 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-G4 | STD-204 | Guided | 2026-01-27 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-G5 | STD-204 | Guided | 2026-01-29 |   |   |   |   |   |   |   |   |   |   |   |   |
| 204-G6 | STD-204 | Guided | 2026-01-31 |   |   |   |   |   |   |   |   |   |   |   |   |
| 205-B1 | STD-205 | Baseline | 2026-01-05 |   |   |   |   |   |   |   |   |   |   |   |   |
| 205-B2 | STD-205 | Baseline | 2026-01-07 |   |   |   |   |   |   |   |   |   |   |   |   |
| 205-B3 | STD-205 | Baseline | 2026-01-09 |   |   |   |   |   |   |   |   |   |   |   |   |
| 205-B4 | STD-205 | Baseline | 2026-01-12 |   |   |   |   |   |   |   |   |   |   |   |   |
| 205-B5 | STD-205 | Baseline | 2026-01-14 |   |   |   |   |   |   |   |   |   |   |   |   |
| 205-B6 | STD-205 | Baseline | 2026-01-16 |   |   |   |   |   |   |   |   |   |   |   |   |
| 205-G1 | STD-205 | Guided | 2026-01-19 |   |   |   |   |   |   |   |   |   |   |   |   |
| 205-G2 | STD-205 | Guided | 2026-01-21 |   |   |   |   |   |   |   |   |   |   |   |   |

… (88 more rows and more columns in the original file)

**Sheet: Subject\_Summary**

| STEADY-HD (CRS-BV-104)  Subject Summary, Cohort 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Manual section 9. Rates are per cent of evaluable sessions, one decimal. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Subject | Baseline evaluable sessions | Baseline IDH-N sessions | Baseline IDH-S sessions | Baseline grade 3 sessions | Baseline IDH-N rate (%) | Baseline IDH-S rate (%) | Guided evaluable sessions | Guided IDH-N sessions | Guided IDH-S sessions | Guided grade 3 sessions | Guided IDH-N rate (%) | Guided IDH-S rate (%) | Change in IDH-S rate (%) | Response class |
| STD-201 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-202 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-203 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-204 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-205 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-206 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-207 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-208 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-209 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-210 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-211 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STD-212 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cohort 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Response class | Subjects (n) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RES |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NR |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WOR |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NBE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Code\_List**

| Field | Code | Meaning |
|---|---|---|
| Session status | EV | Evaluable |
| Session status | NE | Run but not evaluable |
| Session status | MS | Not run |
| Symptom | CR | Muscle cramps |
| Symptom | DZ | Dizziness or lightheadedness |
| Symptom | NV | Nausea or vomiting |
| Symptom | AB | Abdominal discomfort |
| Symptom | YW | Yawning or sighing |
| Symptom | RA | Restlessness or anxiety |
| Symptom | LOC | Loss of consciousness |
| Symptom | OT | Any other complaint |
| Intervention | UFS | UF stopped or set to minimum |
| Intervention | UFR | UF rate or UF goal lowered by staff |
| Intervention | NS | Normal saline bolus |
| Intervention | POS | Repositioned for BP |
| Intervention | BFR | Blood flow rate lowered |
| Intervention | TMP | Dialysate temperature lowered |
| Intervention | O2 | Oxygen started |
| Intervention | TX | Treatment ended early |
| Response class | RES | Responder |
| Response class | NR | Non-responder |
| Response class | WOR | Worsened |
| Response class | NBE | No baseline events |
| Response class | NC | Not classifiable |

## STEADY-HD\_C2\_treatment\_extract\_2026-02-06.xlsx

[Open the file](inputs/STEADY-HD_C2_treatment_extract_2026-02-06.xlsx) · Excel workbook, 126 KB

**Sheet: Subjects**

| Subject listing |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Trihaven Kidney Care \| TKC Clinical Research Services, Columbus OH \| Study STEADY-HD (CRS-BV-104), Cohort 2 \| Extract run 06-Feb-2026 07:42 |   |   |   |   |   |   |   |   |   |
| Subject | Sex | Age | Clinic | Schedule | Chair time | Access | Dry weight (kg) | Prescribed time (min) | BP-active medications |
| STD-201 | M | 68 | Groveport | MWF | 06:10 | L upper arm AVF | 84.5 | 240 | Carvedilol 12.5 mg BID (held AM of HD) |
| STD-202 | F | 59 | Groveport | MWF | 06:25 | R forearm AVF | 61 | 210 | Midodrine 10 mg PO 30 min pre-HD (scheduled) |
| STD-203 | M | 74 | Groveport | TTS | 06:15 | L upper arm AVG | 92 | 240 | Amlodipine 10 mg daily; losartan 50 mg qHS |
| STD-204 | F | 66 | Groveport | TTS | 10:50 | L forearm AVF | 70.5 | 225 | Metoprolol tartrate 25 mg BID |
| STD-205 | M | 51 | Olentangy | MWF | 11:05 | R upper arm AVF | 108 | 240 | Nifedipine ER 60 mg daily; lisinopril 20 mg qHS |
| STD-206 | F | 77 | Olentangy | MWF | 06:20 | R IJ tunneled CVC | 54.5 | 210 | None |
| STD-207 | M | 63 | Olentangy | TTS | 06:30 | L upper arm AVF | 78 | 240 | Amlodipine 5 mg qHS |
| STD-208 | F | 48 | Olentangy | TTS | 11:20 | L forearm AVF | 66.5 | 210 | Labetalol 200 mg BID; amlodipine 10 mg daily |
| STD-209 | M | 70 | Reynoldsburg | MWF | 06:05 | L upper arm AVG | 88 | 240 | Metoprolol succinate 50 mg daily |
| STD-210 | F | 72 | Reynoldsburg | MWF | 11:15 | R upper arm AVF | 73.5 | 225 | Losartan 25 mg qHS |
| STD-211 | M | 57 | Reynoldsburg | TTS | 06:35 | L forearm AVF | 97.5 | 240 | Carvedilol 25 mg BID |
| STD-212 | F | 81 | Reynoldsburg | TTS | 10:45 | L IJ tunneled CVC | 49 | 180 | None |

**Sheet: Sessions**

| Treatment summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trihaven Kidney Care \| TKC Clinical Research Services, Columbus OH \| Study STEADY-HD (CRS-BV-104), Cohort 2 \| Extract run 06-Feb-2026 07:42 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Subject | Session ID | Treatment no. | Period | Date scheduled | Date run | Clinic | Disposition | Start | End | Prescribed time (min) | Delivered time (min) | Pre-HD weight (kg) | Post-HD weight (kg) | UF goal (mL) | UF removed (mL) |
| STD-201 | 201-B1 | 418216 | Baseline | 2026-01-05 | 2026-01-05 | Groveport | Completed | 06:10 | 10:10 | 240 | 240 | 87.9 | 85 | 3800 | 3190 |
| STD-201 | 201-B2 | 418238 | Baseline | 2026-01-07 | 2026-01-07 | Groveport | Completed | 06:05 | 10:05 | 240 | 240 | 87.4 | 84.8 | 3300 | 2870 |
| STD-201 | 201-B3 | 418248 | Baseline | 2026-01-09 | 2026-01-09 | Groveport | Completed | 06:13 | 10:13 | 240 | 240 | 87.3 | 84.3 | 3200 | 3200 |
| STD-201 | 201-B4 | 418268 | Baseline | 2026-01-12 | 2026-01-12 | Groveport | Ended early | 06:21 | 09:36 | 240 | 195 | 88.2 | 85.5 | 4100 | 3110 |
| STD-201 | 201-B5 | 418288 | Baseline | 2026-01-14 | 2026-01-14 | Groveport | Completed | 06:13 | 10:13 | 240 | 240 | 87.6 | 84.7 | 3500 | 3070 |
| STD-201 | 201-B6 | 418295 | Baseline | 2026-01-16 | 2026-01-16 | Groveport | Completed | 06:13 | 10:13 | 240 | 240 | 87.6 | 84.6 | 3500 | 3230 |
| STD-201 | 201-G1 | 418322 | Guided | 2026-01-19 | 2026-01-19 | Groveport | Completed | 06:14 | 10:14 | 240 | 240 | 88.1 | 84.2 | 4000 | 4000 |
| STD-201 | 201-G2 | 418351 | Guided | 2026-01-21 | 2026-01-21 | Groveport | Completed | 06:21 | 10:21 | 240 | 240 | 87.7 | 84.6 | 3600 | 3350 |
| STD-201 | 201-G3 | 418373 | Guided | 2026-01-23 | 2026-01-23 | Groveport | Completed | 06:17 | 10:17 | 240 | 240 | 87.3 | 84.4 | 3200 | 3200 |
| STD-201 | 201-G4 | 418391 | Guided | 2026-01-26 | 2026-01-26 | Groveport | Completed | 06:14 | 10:14 | 240 | 240 | 88.2 | 84.2 | 4100 | 4080 |
| STD-201 | 201-G5 | 418400 | Guided | 2026-01-28 | 2026-01-28 | Groveport | Completed | 06:13 | 10:13 | 240 | 240 | 87.2 | 84.4 | 3100 | 3120 |
| STD-201 | 201-G6 | 418428 | Guided | 2026-01-30 | 2026-01-30 | Groveport | Completed | 06:13 | 10:13 | 240 | 240 | 87.3 | 84.3 | 3200 | 3200 |
| STD-202 | 202-B1 | 418439 | Baseline | 2026-01-05 | 2026-01-05 | Groveport | Completed | 06:20 | 09:50 | 210 | 210 | 63.2 | 61.5 | 2600 | 2110 |
| STD-202 | 202-B2 | 418448 | Baseline | 2026-01-07 | 2026-01-07 | Groveport | Completed | 06:23 | 09:53 | 210 | 210 | 63.1 | 61.3 | 2500 | 2090 |
| STD-202 | 202-B3 | 418468 | Baseline | 2026-01-09 | 2026-01-09 | Groveport | Completed | 06:36 | 10:06 | 210 | 210 | 63.2 | 60.8 | 2600 | 2590 |
| STD-202 | 202-B4 | 418472 | Baseline | 2026-01-12 | 2026-01-12 | Groveport | Completed | 06:36 | 10:06 | 210 | 210 | 63.6 | 61.1 | 3000 | 2580 |
| STD-202 | 202-B5 | 418485 | Baseline | 2026-01-14 | 2026-01-14 | Groveport | Completed | 06:36 | 10:06 | 210 | 210 | 63.2 | 60.9 | 2600 | 2590 |
| STD-202 | 202-B6 | 418495 | Baseline | 2026-01-16 | 2026-01-16 | Groveport | Completed | 06:28 | 09:58 | 210 | 210 | 63 | 60.8 | 2400 | 2420 |
| STD-202 | 202-G1 | 418503 | Guided | 2026-01-19 | 2026-01-19 | Groveport | Completed | 06:25 | 09:55 | 210 | 210 | 63.3 | 60.8 | 2700 | 2700 |
| STD-202 | 202-G2 | 418532 | Guided | 2026-01-21 | 2026-01-21 | Groveport | Completed | 06:25 | 09:55 | 210 | 210 | 62.9 | 61.1 | 2300 | 2120 |
| STD-202 | 202-G3 | 418535 | Guided | 2026-01-23 |   | Groveport | Not run |   |   | 210 |   |   |   |   |   |
| STD-202 | 202-G4 | 418559 | Guided | 2026-01-26 | 2026-01-26 | Groveport | Completed | 06:29 | 09:59 | 210 | 210 | 63.4 | 60.8 | 2800 | 2800 |
| STD-202 | 202-G5 | 418582 | Guided | 2026-01-28 | 2026-01-28 | Groveport | Completed | 06:20 | 09:50 | 210 | 210 | 62.9 | 60.8 | 2300 | 2310 |
| STD-202 | 202-G6 | 418601 | Guided | 2026-01-30 | 2026-01-30 | Groveport | Completed | 06:25 | 09:55 | 210 | 210 | 62.9 | 61 | 2300 | 2120 |
| STD-203 | 203-B1 | 418630 | Baseline | 2026-01-06 | 2026-01-06 | Groveport | Completed | 06:13 | 10:13 | 240 | 240 | 96 | 92.2 | 4400 | 4040 |
| STD-203 | 203-B2 | 418638 | Baseline | 2026-01-08 | 2026-01-08 | Groveport | Completed | 06:18 | 10:18 | 240 | 240 | 95.1 | 92.5 | 3500 | 3010 |
| STD-203 | 203-B3 | 418655 | Baseline | 2026-01-10 | 2026-01-10 | Groveport | Completed | 06:10 | 10:10 | 240 | 240 | 95.3 | 91.8 | 3700 | 3680 |
| STD-203 | 203-B4 | 418683 | Baseline | 2026-01-13 | 2026-01-13 | Groveport | Completed | 06:19 | 10:19 | 240 | 240 | 95.9 | 92.5 | 4300 | 3580 |
| STD-203 | 203-B5 | 418708 | Baseline | 2026-01-15 | 2026-01-15 | Groveport | Completed | 06:22 | 10:22 | 240 | 240 | 95.3 | 91.8 | 3700 | 3680 |
| STD-203 | 203-B6 | 418731 | Baseline | 2026-01-17 | 2026-01-17 | Groveport | Completed | 06:13 | 10:13 | 240 | 240 | 95 | 91.9 | 3400 | 3400 |
| STD-203 | 203-G1 | 418757 | Guided | 2026-01-20 | 2026-01-20 | Groveport | Completed | 06:15 | 10:15 | 240 | 240 | 95.5 | 92.4 | 3900 | 3360 |
| STD-203 | 203-G2 | 418786 | Guided | 2026-01-22 | 2026-01-22 | Groveport | Completed | 06:19 | 10:19 | 240 | 240 | 95.5 | 91.7 | 3900 | 3920 |
| STD-203 | 203-G3 | 418804 | Guided | 2026-01-24 | 2026-01-24 | Groveport | Completed | 06:22 | 10:22 | 240 | 240 | 94.9 | 92 | 3300 | 3010 |
| STD-203 | 203-G4 | 418832 | Guided | 2026-01-27 | 2026-01-27 | Groveport | Completed | 06:18 | 10:18 | 240 | 240 | 96.1 | 91.9 | 4500 | 4480 |
| STD-203 | 203-G5 | 418837 | Guided | 2026-01-29 | 2026-01-29 | Groveport | Completed | 06:15 | 10:15 | 240 | 240 | 95.4 | 92.1 | 3800 | 3550 |
| STD-203 | 203-G6 | 418853 | Guided | 2026-01-31 | 2026-01-31 | Groveport | Completed | 06:18 | 10:18 | 240 | 240 | 95.5 | 91.7 | 3900 | 3920 |
| STD-204 | 204-B1 | 418856 | Baseline | 2026-01-06 | 2026-01-06 | Groveport | Completed | 10:57 | 14:42 | 225 | 225 | 73.5 | 70.3 | 3400 | 3410 |
| STD-204 | 204-B2 | 418860 | Baseline | 2026-01-08 | 2026-01-08 | Groveport | Completed | 10:53 | 14:38 | 225 | 225 | 72.8 | 70.7 | 2700 | 2260 |
| STD-204 | 204-B3 | 418874 | Baseline | 2026-01-10 | 2026-01-10 | Groveport | Completed | 10:57 | 14:42 | 225 | 225 | 73.2 | 70.3 | 3100 | 2970 |
| STD-204 | 204-B4 | 418902 | Baseline | 2026-01-13 | 2026-01-13 | Groveport | Completed | 11:01 | 14:46 | 225 | 225 | 73.3 | 71.7 | 3200 | 2120 |
| STD-204 | 204-B5 | 418912 | Baseline | 2026-01-15 | 2026-01-15 | Groveport | Completed | 10:50 | 14:35 | 225 | 225 | 73.2 | 70.3 | 3100 | 3110 |
| STD-204 | 204-B6 | 418924 | Baseline | 2026-01-17 | 2026-01-17 | Groveport | Completed | 10:53 | 14:38 | 225 | 225 | 72.9 | 70.3 | 2800 | 2810 |
| STD-204 | 204-G1 | 418931 | Guided | 2026-01-20 | 2026-01-20 | Groveport | Completed | 10:53 | 14:38 | 225 | 225 | 73.6 | 70.4 | 3500 | 3490 |
| STD-204 | 204-G2 | 418954 | Guided | 2026-01-22 | 2026-01-22 | Groveport | Completed | 10:50 | 14:35 | 225 | 225 | 72.9 | 70.4 | 2800 | 2810 |
| STD-204 | 204-G3 | 418981 | Guided | 2026-01-24 | 2026-01-24 | Groveport | Completed | 10:45 | 14:30 | 225 | 225 | 73 | 70.2 | 2900 | 2890 |
| STD-204 | 204-G4 | 418988 | Guided | 2026-01-27 | 2026-01-27 | Groveport | Ended early | 11:01 | 14:16 | 225 | 195 | 73.3 | 70.8 | 3200 | 2760 |
| STD-204 | 204-G5 | 419002 | Guided | 2026-01-29 | 2026-01-29 | Groveport | Completed | 10:50 | 14:35 | 225 | 225 | 73 | 70.4 | 2900 | 2890 |
| STD-204 | 204-G6 | 419027 | Guided | 2026-01-31 | 2026-01-31 | Groveport | Completed | 10:54 | 14:39 | 225 | 225 | 73.2 | 70.3 | 3100 | 3110 |
| STD-205 | 205-B1 | 419055 | Baseline | 2026-01-05 | 2026-01-05 | Olentangy | Completed | 11:05 | 15:05 | 240 | 240 | 112.6 | 107.9 | 5000 | 5000 |
| STD-205 | 205-B2 | 419083 | Baseline | 2026-01-07 | 2026-01-07 | Olentangy | Ended early | 11:03 | 11:43 | 240 | 40 | 112.6 | 111.9 | 5000 | 830 |
| STD-205 | 205-B3 | 419110 | Baseline | 2026-01-09 | 2026-01-09 | Olentangy | Completed | 11:16 | 15:16 | 240 | 240 | 112.3 | 108 | 4700 | 4720 |
| STD-205 | 205-B4 | 419125 | Baseline | 2026-01-12 | 2026-01-12 | Olentangy | Completed | 11:05 | 15:05 | 240 | 240 | 112.8 | 107.8 | 5200 | 5200 |
| STD-205 | 205-B5 | 419148 | Baseline | 2026-01-14 | 2026-01-14 | Olentangy | Completed | 11:05 | 15:05 | 240 | 240 | 112.2 | 108.3 | 4600 | 4120 |
| STD-205 | 205-B6 | 419167 | Baseline | 2026-01-16 | 2026-01-16 | Olentangy | Completed | 11:16 | 15:16 | 240 | 240 | 112.1 | 107.8 | 4500 | 4480 |
| STD-205 | 205-G1 | 419174 | Guided | 2026-01-19 | 2026-01-19 | Olentangy | Completed | 11:16 | 15:16 | 240 | 240 | 112.6 | 107.7 | 5000 | 5000 |
| STD-205 | 205-G2 | 419186 | Guided | 2026-01-21 | 2026-01-21 | Olentangy | Completed | 11:08 | 15:08 | 240 | 240 | 112.5 | 108.3 | 4900 | 4270 |
| STD-205 | 205-G3 | 419199 | Guided | 2026-01-23 | 2026-01-23 | Olentangy | Completed | 11:05 | 15:05 | 240 | 240 | 112.4 | 107.9 | 4800 | 4800 |

… (87 more rows in the original file)

**Sheet: Flowsheet**

| Treatment flowsheet: vitals and machine readings |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trihaven Kidney Care \| TKC Clinical Research Services, Columbus OH \| Study STEADY-HD (CRS-BV-104), Cohort 2 \| Extract run 06-Feb-2026 07:42 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Subject | Session ID | Date | Phase | Time | SBP | DBP | HR | BFR (mL/min) | Arterial pressure (mmHg) | Venous pressure (mmHg) | UF rate (mL/h) | Dialysate temp (C) | RBV change (%) |
| STD-201 | 201-B1 | 2026-01-05 | PRE | 06:01 | 144 | 73 | 68 |   |   |   |   |   |   |
| STD-201 | 201-B1 | 2026-01-05 | INTRA | 06:14 | 137 | 73 | 73 | 400 | -165 | 190 | 950 | 36.5 | -0.4 |
| STD-201 | 201-B1 | 2026-01-05 | INTRA | 06:39 | 134 | 66 | 72 | 400 | -180 | 165 | 950 | 36.5 | -1.2 |
| STD-201 | 201-B1 | 2026-01-05 | INTRA | 07:09 | 133 | 71 | 78 | 400 | -200 | 185 | 950 | 36.5 | -2.7 |
| STD-201 | 201-B1 | 2026-01-05 | INTRA | 07:41 | 129 | 71 | 74 | 400 | -195 | 135 | 950 | 36.5 | -4.3 |
| STD-201 | 201-B1 | 2026-01-05 | INTRA | 08:10 | 96 | 50 | 87 | 400 | -180 | 180 | 950 | 36.5 | -4.2 |
| STD-201 | 201-B1 | 2026-01-05 | INTRA | 08:20 | 114 | 63 | 88 | 400 | -205 | 170 | 0 | 36.5 | -5.7 |
| STD-201 | 201-B1 | 2026-01-05 | INTRA | 08:40 | 122 | 67 | 80 | 400 | -205 | 175 | 810 | 36.5 | -6.1 |
| STD-201 | 201-B1 | 2026-01-05 | INTRA | 09:12 | 120 | 63 | 72 | 400 | -180 | 175 | 810 | 36.5 | -8.3 |
| STD-201 | 201-B1 | 2026-01-05 | INTRA | 09:42 | 119 | 61 | 77 | 400 | -155 | 185 | 810 | 36.5 | -9 |
| STD-201 | 201-B1 | 2026-01-05 | POST | 10:21 | 122 | 65 | 79 |   |   |   |   |   |   |
| STD-201 | 201-B2 | 2026-01-07 | PRE | 05:56 | 140 | 68 | 74 |   |   |   |   |   |   |
| STD-201 | 201-B2 | 2026-01-07 | INTRA | 06:09 | 134 | 71 | 70 | 400 | -200 | 165 | 820 | 36.5 | -0.4 |
| STD-201 | 201-B2 | 2026-01-07 | INTRA | 06:36 | 132 | 71 | 72 | 400 | -155 | 175 | 820 | 36.5 | -1.5 |
| STD-201 | 201-B2 | 2026-01-07 | INTRA | 07:05 | 137 | 71 | 67 | 400 | -185 | 160 | 820 | 36.5 | -2.5 |
| STD-201 | 201-B2 | 2026-01-07 | INTRA | 07:36 | 135 | 70 | 72 | 400 | -190 | 130 | 820 | 36.5 | -3.7 |
| STD-201 | 201-B2 | 2026-01-07 | INTRA | 08:04 | 131 | 71 | 69 | 400 | -140 | 160 | 820 | 36.5 | -5.6 |
| STD-201 | 201-B2 | 2026-01-07 | INTRA | 08:35 | 84 | 47 | 81 | 400 | -210 | 155 | 820 | 36.5 | -5 |
| STD-201 | 201-B2 | 2026-01-07 | INTRA | 08:45 | 108 | 60 | 80 | 400 | -215 | 130 | 540 | 36.5 | -6.6 |
| STD-201 | 201-B2 | 2026-01-07 | INTRA | 09:04 | 114 | 57 | 76 | 400 | -195 | 150 | 540 | 36.5 | -8.3 |
| STD-201 | 201-B2 | 2026-01-07 | INTRA | 09:36 | 113 | 64 | 81 | 400 | -165 | 155 | 540 | 36.5 | -7.7 |
| STD-201 | 201-B2 | 2026-01-07 | POST | 10:13 | 115 | 63 | 71 |   |   |   |   |   |   |
| STD-201 | 201-B3 | 2026-01-09 | PRE | 06:04 | 144 | 73 | 74 |   |   |   |   |   |   |
| STD-201 | 201-B3 | 2026-01-09 | INTRA | 06:17 | 140 | 70 | 76 | 400 | -150 | 190 | 800 | 36.5 | -0.4 |
| STD-201 | 201-B3 | 2026-01-09 | INTRA | 06:42 | 144 | 75 | 77 | 400 | -185 | 170 | 800 | 36.5 | -1.4 |
| STD-201 | 201-B3 | 2026-01-09 | INTRA | 07:14 | 138 | 71 | 77 | 400 | -185 | 160 | 800 | 36.5 | -2.5 |
| STD-201 | 201-B3 | 2026-01-09 | INTRA | 07:43 | 134 | 72 | 77 | 400 | -160 | 145 | 800 | 36.5 | -3.1 |
| STD-201 | 201-B3 | 2026-01-09 | INTRA | 08:13 | 138 | 67 | 79 | 400 | -205 | 170 | 800 | 36.5 | -4.8 |
| STD-201 | 201-B3 | 2026-01-09 | INTRA | 08:44 | 135 | 69 | 78 | 400 | -185 | 170 | 800 | 36.5 | -5 |
| STD-201 | 201-B3 | 2026-01-09 | INTRA | 09:15 | 132 | 70 | 72 | 400 | -185 | 135 | 800 | 36.5 | -8.2 |
| STD-201 | 201-B3 | 2026-01-09 | INTRA | 09:43 | 133 | 68 | 79 | 400 | -170 | 160 | 800 | 36.5 | -6.9 |
| STD-201 | 201-B3 | 2026-01-09 | POST | 10:19 | 133 | 72 | 75 |   |   |   |   |   |   |
| STD-201 | 201-B4 | 2026-01-12 | PRE | 06:12 | 146 | 77 | 65 |   |   |   |   |   |   |
| STD-201 | 201-B4 | 2026-01-12 | INTRA | 06:25 | 143 | 74 | 79 | 450 | -205 | 130 | 1020 | 36.5 | -0.3 |
| STD-201 | 201-B4 | 2026-01-12 | INTRA | 06:51 | 144 | 77 | 71 | 450 | -145 | 190 | 1020 | 36.5 | -1.3 |
| STD-201 | 201-B4 | 2026-01-12 | INTRA | 07:20 | 137 | 69 | 71 | 450 | -150 | 165 | 1020 | 36.5 | -2.1 |
| STD-201 | 201-B4 | 2026-01-12 | INTRA | 07:50 | 142 | 69 | 72 | 450 | -215 | 155 | 1020 | 36.5 | -4.1 |
| STD-201 | 201-B4 | 2026-01-12 | INTRA | 08:21 | 138 | 69 | 76 | 450 | -200 | 180 | 1020 | 36.5 | -4.5 |
| STD-201 | 201-B4 | 2026-01-12 | INTRA | 08:51 | 141 | 75 | 76 | 450 | -180 | 145 | 1020 | 36.5 | -6.2 |
| STD-201 | 201-B4 | 2026-01-12 | INTRA | 09:21 | 88 | 51 | 85 | 450 | -140 | 185 | 1020 | 36.5 | -7 |
| STD-201 | 201-B4 | 2026-01-12 | INTRA | 09:31 | 97 | 56 | 85 | 450 | -145 | 155 | 0 | 36.5 | -8.3 |
| STD-201 | 201-B4 | 2026-01-12 | POST | 09:46 | 104 | 59 | 74 |   |   |   |   |   |   |
| STD-201 | 201-B5 | 2026-01-14 | PRE | 06:04 | 141 | 70 | 64 |   |   |   |   |   |   |
| STD-201 | 201-B5 | 2026-01-14 | INTRA | 06:17 | 137 | 69 | 72 | 400 | -145 | 170 | 880 | 36.5 | -0.3 |
| STD-201 | 201-B5 | 2026-01-14 | INTRA | 06:43 | 136 | 68 | 72 | 400 | -165 | 195 | 880 | 36.5 | -1.4 |
| STD-201 | 201-B5 | 2026-01-14 | INTRA | 07:13 | 140 | 68 | 67 | 400 | -140 | 195 | 880 | 36.5 | -2.4 |
| STD-201 | 201-B5 | 2026-01-14 | INTRA | 07:44 | 134 | 67 | 70 | 400 | -185 | 190 | 880 | 36.5 | -3.9 |
| STD-201 | 201-B5 | 2026-01-14 | INTRA | 08:14 | 136 | 68 | 74 | 400 | -175 | 135 | 880 | 36.5 | -4 |
| STD-201 | 201-B5 | 2026-01-14 | INTRA | 08:43 | 87 | 47 | 78 | 400 | -190 | 195 | 880 | 36.5 | -6.9 |
| STD-201 | 201-B5 | 2026-01-14 | INTRA | 08:53 | 104 | 55 | 81 | 400 | -165 | 180 | 570 | 36.5 | -7.1 |
| STD-201 | 201-B5 | 2026-01-14 | INTRA | 09:15 | 113 | 60 | 84 | 400 | -180 | 155 | 570 | 36.5 | -7.1 |
| STD-201 | 201-B5 | 2026-01-14 | INTRA | 09:45 | 112 | 63 | 86 | 400 | -205 | 135 | 570 | 36.5 | -9.7 |
| STD-201 | 201-B5 | 2026-01-14 | POST | 10:23 | 118 | 62 | 75 |   |   |   |   |   |   |
| STD-201 | 201-B6 | 2026-01-16 | PRE | 06:04 | 140 | 71 | 74 |   |   |   |   |   |   |
| STD-201 | 201-B6 | 2026-01-16 | INTRA | 06:17 | 133 | 67 | 73 | 400 | -170 | 165 | 880 | 36.5 | -0.3 |
| STD-201 | 201-B6 | 2026-01-16 | INTRA | 06:44 | 138 | 67 | 67 | 400 | -200 | 190 | 880 | 36.5 | -1.4 |
| STD-201 | 201-B6 | 2026-01-16 | INTRA | 07:14 | 133 | 65 | 69 | 400 | -175 | 180 | 880 | 36.5 | -2.5 |

… (1,319 more rows in the original file)

**Sheet: Nursing Notes**

| Intradialytic nursing notes |   |   |   |   |   |
|---|---|---|---|---|---|
| Trihaven Kidney Care \| TKC Clinical Research Services, Columbus OH \| Study STEADY-HD (CRS-BV-104), Cohort 2 \| Extract run 06-Feb-2026 07:42 |   |   |   |   |   |
| Subject | Session ID | Date | Time | Author | Note |
| STD-201 | 201-B1 | 2026-01-05 | 06:11 | W. Silva, CCHT | Arrived ambulatory. Lungs clear, trace edema BLE. AVF +bruit/+thrill, 15g x2. Tx started without difficulty. |
| STD-201 | 201-B1 | 2026-01-05 | 06:40 | W. Silva, CCHT | BP 134/66. No complaints. |
| STD-201 | 201-B1 | 2026-01-05 | 07:42 | D. Alexander, RN | Watching TV. Access site dry and intact. |
| STD-201 | 201-B1 | 2026-01-05 | 08:12 | D. Alexander, RN | Pt c/o feeling lightheaded. BP 96/50. UF off, NS 200 mL bolus given, feet elevated. |
| STD-201 | 201-B1 | 2026-01-05 | 08:21 | D. Alexander, RN | BP up to 114/63, states feeling better. UF back on. |
| STD-201 | 201-B1 | 2026-01-05 | 10:17 | D. Alexander, RN | Completed tx. Hemostasis in 10 min. Reviewed fluid intake with pt. |
| STD-201 | 201-B2 | 2026-01-07 | 06:06 | W. Silva, CCHT | Weighed, vitals taken. No new complaints. AVF +bruit/+thrill, 15g x2. Tx started. |
| STD-201 | 201-B2 | 2026-01-07 | 08:36 | D. Alexander, RN | Called to chair - cramp L calf, BP 84/47. NS 100 mL. UF goal lowered. |
| STD-201 | 201-B2 | 2026-01-07 | 08:46 | D. Alexander, RN | Cramp resolved. BP 108/60. |
| STD-201 | 201-B2 | 2026-01-07 | 10:17 | D. Alexander, RN | Finished tx. Left with family, stable. |
| STD-201 | 201-B3 | 2026-01-09 | 06:14 | W. Silva, CCHT | Pt to chair, denies falls or ED visits since last tx. 1+ edema. AVF +bruit/+thrill, 15g x2. Started on time. |
| STD-201 | 201-B3 | 2026-01-09 | 09:16 | W. Silva, CCHT | Resting, eyes closed. Lines secure, access visible. |
| STD-201 | 201-B3 | 2026-01-09 | 10:16 | D. Alexander, RN | Tx complete. Blood returned. Hemostasis in 8 min. Left stable. |
| STD-201 | 201-B4 | 2026-01-12 | 06:22 | W. Silva, CCHT | Arrived ambulatory. Lungs clear, no edema BLE. AVF +bruit/+thrill, 15g x2. Tx started without difficulty. |
| STD-201 | 201-B4 | 2026-01-12 | 07:51 | W. Silva, CCHT | Epoetin given per protocol. BP 142/69. |
| STD-201 | 201-B4 | 2026-01-12 | 08:22 | D. Alexander, RN | Resting, eyes closed. Lines secure, access visible. |
| STD-201 | 201-B4 | 2026-01-12 | 09:23 | D. Alexander, RN | Vomited x1, pale and clammy. BP 88/51. UF off, 200 mL NS in. |
| STD-201 | 201-B4 | 2026-01-12 | 09:32 | D. Alexander, RN | Still nauseated, BP 97/56. Does not want to continue. Dr. Sullivan called, OK to end tx now. Blood returned. |
| STD-201 | 201-B4 | 2026-01-12 | 10:01 | D. Alexander, RN | Observed 20 min after tx. BP 104/59, steady on feet. D/C home with family. |
| STD-201 | 201-B5 | 2026-01-14 | 06:14 | W. Silva, CCHT | Weighed, vitals taken. No new complaints. AVF +bruit/+thrill, 15g x2. Tx started. |
| STD-201 | 201-B5 | 2026-01-14 | 07:14 | D. Alexander, RN | Watching TV. Access site dry and intact. |
| STD-201 | 201-B5 | 2026-01-14 | 08:15 | W. Silva, CCHT | BP 136/68. No complaints. |
| STD-201 | 201-B5 | 2026-01-14 | 08:46 | D. Alexander, RN | BP 87/47. Pt awake watching TV, denies dizziness, nausea or cramps. UF rate turned down. |
| STD-201 | 201-B5 | 2026-01-14 | 08:54 | D. Alexander, RN | Recheck 104/55. No complaints. |
| STD-201 | 201-B5 | 2026-01-14 | 10:23 | W. Silva, CCHT | Finished tx. Left with family, stable. |
| STD-201 | 201-B6 | 2026-01-16 | 06:14 | W. Silva, CCHT | Pt to chair, denies falls or ED visits since last tx. 1+ edema. AVF +bruit/+thrill, 15g x2. Started on time. |
| STD-201 | 201-B6 | 2026-01-16 | 06:45 | D. Alexander, RN | Epoetin given per protocol. BP 138/67. |
| STD-201 | 201-B6 | 2026-01-16 | 09:14 | D. Alexander, RN | Yawning over and over, says he 'can't stop'. BP 102/53, was 140 at start. UF rate decreased. |
| STD-201 | 201-B6 | 2026-01-16 | 09:24 | D. Alexander, RN | BP 115/63. Yawning has stopped. |
| STD-201 | 201-B6 | 2026-01-16 | 10:23 | D. Alexander, RN | Finished tx. Left with family, stable. |
| STD-201 | 201-G1 | 2026-01-19 | 06:15 | W. Silva, CCHT | Pre assessment done. AVF +bruit/+thrill, 15g x2. 1+ pedal edema. No SOB. Tx initiated. |
| STD-201 | 201-G1 | 2026-01-19 | 06:20 | D. Alexander, RN | VolSense controller enabled, guided phase day 1. Settings verified with sponsor card. |
| STD-201 | 201-G1 | 2026-01-19 | 07:14 | D. Alexander, RN | VolSense running, RBV within target. BP 136/69. |
| STD-201 | 201-G1 | 2026-01-19 | 09:47 | D. Alexander, RN | Controller active, no alarms. Pt resting. |
| STD-201 | 201-G1 | 2026-01-19 | 10:20 | W. Silva, CCHT | Rinseback done, dressing dry and intact. D/C home stable. |
| STD-201 | 201-G2 | 2026-01-21 | 06:22 | W. Silva, CCHT | Pt to chair, denies falls or ED visits since last tx. No edema. AVF +bruit/+thrill, 15g x2. Started on time. |
| STD-201 | 201-G2 | 2026-01-21 | 08:22 | D. Alexander, RN | VolSense controller cut UF rate on its own, RBV alarm cleared. BP 108/55. Pt asleep, no distress. |
| STD-201 | 201-G2 | 2026-01-21 | 08:52 | D. Alexander, RN | Eating snack from home. BP 111/59. |
| STD-201 | 201-G2 | 2026-01-21 | 09:54 | D. Alexander, RN | Eating snack from home. BP 112/60. |
| STD-201 | 201-G2 | 2026-01-21 | 10:28 | W. Silva, CCHT | Rinseback done, dressing dry and intact. D/C home stable. |
| STD-201 | 201-G3 | 2026-01-23 | 06:18 | W. Silva, CCHT | Pre assessment done. AVF +bruit/+thrill, 15g x2. Trace pedal edema. No SOB. Tx initiated. |
| STD-201 | 201-G3 | 2026-01-23 | 09:20 | D. Alexander, RN | C/o cramping both calves. BP 104/57. NS 100 mL given. |
| STD-201 | 201-G3 | 2026-01-23 | 09:28 | D. Alexander, RN | Cramps gone. 121/63. |
| STD-201 | 201-G3 | 2026-01-23 | 10:27 | W. Silva, CCHT | Tx complete, blood returned. BP stable before leaving. |
| STD-201 | 201-G4 | 2026-01-26 | 06:15 | W. Silva, CCHT | Pt to chair, denies falls or ED visits since last tx. No edema. AVF +bruit/+thrill, 15g x2. Started on time. |
| STD-201 | 201-G4 | 2026-01-26 | 08:17 | D. Alexander, RN | Watching TV. Access site dry and intact. |
| STD-201 | 201-G4 | 2026-01-26 | 10:17 | D. Alexander, RN | Tx complete. Blood returned. Hemostasis in 10 min. Left stable. |
| STD-201 | 201-G5 | 2026-01-28 | 06:14 | W. Silva, CCHT | Arrived ambulatory. Lungs clear, trace edema BLE. AVF +bruit/+thrill, 15g x2. Tx started without difficulty. |
| STD-201 | 201-G5 | 2026-01-28 | 06:44 | D. Alexander, RN | Controller active, no alarms. Pt resting. |
| STD-201 | 201-G5 | 2026-01-28 | 07:13 | W. Silva, CCHT | Awake, talking with neighbor. No c/o. |
| STD-201 | 201-G5 | 2026-01-28 | 09:46 | D. Alexander, RN | Cramp in R foot. BP 131/71. 100 mL NS given and foot stretched, relief in approx 5 min. |
| STD-201 | 201-G5 | 2026-01-28 | 10:22 | W. Silva, CCHT | Tx complete. Blood returned. Hemostasis in 8 min. Left stable. |
| STD-201 | 201-G6 | 2026-01-30 | 06:14 | W. Silva, CCHT | Arrived ambulatory. Lungs clear, no edema BLE. AVF +bruit/+thrill, 15g x2. Tx started without difficulty. |
| STD-201 | 201-G6 | 2026-01-30 | 09:46 | D. Alexander, RN | Controller active, no alarms. Pt resting. |
| STD-201 | 201-G6 | 2026-01-30 | 10:18 | W. Silva, CCHT | Tx done. 10 min hold. Ambulated to lobby. |
| STD-202 | 202-B1 | 2026-01-05 | 06:21 | W. Silva, CCHT | Midodrine 10 mg PO taken 30 min pre-tx as scheduled. Weighed, vitals taken. No new complaints. AVF +bruit/+thrill, 15g x2. Tx started. |
| STD-202 | 202-B1 | 2026-01-05 | 06:50 | W. Silva, CCHT | Watching TV. Access site dry and intact. |

… (512 more rows in the original file)
