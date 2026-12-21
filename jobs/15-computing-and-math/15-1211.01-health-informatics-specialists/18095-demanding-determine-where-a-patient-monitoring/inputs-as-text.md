# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Tessera\_Technical\_Reference\_HB-TR-0412\_RevF.pdf

[Open the file](inputs/01_Tessera_Technical_Reference_HB-TR-0412_RevF.pdf) · PDF, 16 KB

```
--- page 1 of 6 ---
HB-TR-0412 Rev F   Halden Biosensing, Inc.
Page 1
Tessera Continuous Monitoring Platform
Technical and Configuration Reference
Document HB-TR-0412, Revision F
Platform release 4.2
Issued 14 November 2025
Halden Biosensing, Inc.
Customer Engineering
This reference is for hospital nursing informatics, clinical engineering and IT staff. It describes how the platform
measures, stores, scores and sends information, and what can be configured. Instructions for bedside use are in
HB-IFU-0107.

--- page 2 of 6 ---
HB-TR-0412 Rev F   Halden Biosensing, Inc.
Page 2
1. Components
Component
Description
Tessera Patch
Single-patient adhesive chest sensor, left upper chest, worn up to 5 days. Two-electrode ECG front
end, accelerometer, skin thermistor. Internal memory holds 8 hours.
Tessera Finger Sensor
Rechargeable reflectance pulse oximeter on a finger clip, paired to the patch. Battery 22 hours,
charge 40 minutes. Optional.
Gateway
Wall or ceiling unit, Bluetooth to patch, hospital Wi-Fi or Ethernet to cloud. About 30 ft line of sight.
Tessera Cloud
Processing, Index, notifications, storage, replay, exports.
Tessera Mobile and Tablet
Notifications on the hospital's own phones (iOS, Android). Unit view on tablet.
2. Intended use and regulatory status
The Tessera Patch and Finger Sensor are intended for the collection and intermittent or continuous display of
heart rate, respiratory rate, skin temperature, posture, activity and functional oxygen saturation in adults 18 years
and older in healthcare facilities, for use by healthcare professionals as an adjunct to routine vital-sign
measurement. They are Class II devices and have been cleared by FDA under section 510(k) for these
parameters. Clearance letters are available from your account manager.
The platform is not intended for arrhythmia detection, apnea monitoring or use in critical care, and is not a
substitute for direct observation of the patient. It does not measure blood pressure.
The Tessera Index, Workload View and Replay are software features of the platform. They are outside the 510(k)
clearances. Halden provides the Index as clinical decision support software and has not made a premarket
submission for it.
Precautions
•
Remove the patch before MRI, defibrillation pad placement over the site, or diathermy.
•
Heart rate has not been evaluated in patients with implanted pacemakers or defibrillators; pacing artifacts may
be counted as beats.
•
Do not apply over broken, irradiated or infected skin.
•
Skin temperature is not a measure of core temperature. Use it to follow change within one patient.
3. Measured parameters
Parameter
Method
Range
Stated accuracy
Conditions of the stated
accuracy
Heart rate
ECG R-wave interval,
5-minute median
30 to 200 /min
±3 /min or 3%
Rest and walking at up to 2.5
mph
Respiratory rate
ECG-derived and chest
movement, 5-minute
median
6 to 40 /min
±2 /min (mean
absolute error 1.3)
Lying or reclined, motion level 0
or 1
Oxygen
saturation
(SpO2)
Reflectance, red and
infrared, 5-minute median
70 to 100%
ARMS 2.1%
Finger Sensor on, motion level 0
or 1. See HB-CE-0220, Study D
Skin temperature
Thermistor
25 to 42 °C
±0.2 °C (sensor)
After 30 minutes of wear
Posture
Accelerometer, trunk
angle
Supine, left, right,
prone, upright
97% of classified
epochs
Trunk position only
Activity
Accelerometer
Motion level 0 to
3, steps
Not stated
None

--- page 3 of 6 ---
HB-TR-0412 Rev F   Halden Biosensing, Inc.
Page 3
4. Epochs, motion and missing values
The patch samples continuously and the cloud reduces the signals to one record per patient for each 5-minute
epoch. The epoch is the smallest unit of time that the platform stores for heart rate, respiratory rate, SpO2 and
temperature. Beat-to-beat intervals are used on the patch to derive heart rate and are then discarded.
Motion level is 0 (still), 1 (small movements), 2 (continuous movement) or 3 (vigorous). Respiratory rate is not
reported when motion is 2 or 3 and the field is blank. SpO2 is blank when the Finger Sensor is off, charging or
unpaired. Heart rate is reported at all motion levels.
5. Posture and Bed Exit Watch
The patch classifies trunk posture in consecutive 30-second windows. A change of posture is confirmed when two
windows in a row agree on the new posture. Confirmed changes travel with the next scheduled upload from the
patch. The patch uploads once every 60 seconds to preserve battery life.
When Bed Exit Watch is on for a patient, a confirmed change from any lying posture to upright sends a notification
to the assigned phone. Cloud processing and phone delivery add 3 to 20 seconds. The upload interval is fixed.
The posture timeline shows time in each position and a running clock since the last change. A reminder can be set
from 1 to 4 hours. Reminders appear on the tablet and can be sent to a phone. The timeline can be filtered by unit
and printed by shift.
6. Notification engine
6.1 Profiles
Three profiles are available. The profile is set by unit. Site-defined limits may be set for any parameter within the
ranges in Appendix A. Skin temperature does not generate notifications.
Parameter
Standard
Reduced
Site-defined
Heart rate, /min
Below 50 or above 110
Below 45 or above 130
Appendix A
Respiratory rate, /min
Below 10 or above 22
Below 8 or above 28
Appendix A
SpO2, %
Below 92
Below 88
Appendix A
6.2 Opening and closing
•
Each parameter is evaluated on its own, once per epoch. Only epochs received live are evaluated. Epochs that
arrive later from patch memory are stored and displayed but are never evaluated for notifications.
•
A notification opens when the parameter has been outside its limits for the set number of consecutive evaluated
epochs. A blank or late epoch resets the count to zero.
•
Persistence is 1, 2, 3 or 6 epochs (5, 10, 15 or 30 minutes). It applies to all parameters on the unit.
•
While a notification is open, no further notification is sent for that parameter. It closes after three evaluated
epochs in a row inside the limits. Blank and late epochs are ignored for closing.
•
Acknowledgment stops the reminder tone. It does not close the notification.
6.3 Schedule and routing
Notifications can be switched on or off by unit and hour of day. Data collection continues when notifications are off.
Each patient routes to one phone, with a second phone if there is no acknowledgment in 5 minutes. Individual
patient limits are planned for release 5.0 and are not available in 4.2.

--- page 4 of 6 ---
HB-TR-0412 Rev F   Halden Biosensing, Inc.
Page 4
7. Tessera Index
The Index is a number from 0 to 100 that summarizes the risk of clinical deterioration in the following 12 hours. It is
recalculated every epoch. 0 to 39 displays green, 40 to 59 amber on the tablet detail page (green on the unit view),
and 60 or above red. A notification is sent at 60.
Table 7-1. Index inputs
Input
Source
If the input is missing
Heart rate
Patch
Last value carried forward
Respiratory rate
Patch
Last value carried forward for up to 4 hours, then
17
SpO2
Finger Sensor
After 30 minutes without a value, 97
Skin temperature change from own 24-hour
mean
Patch
Zero change
Age
ADT
62
White cell count, creatinine, BUN, platelets,
lactate
EHR laboratory interface
Result older than 48 hours or not received:
median of the development cohort
The Index is always displayed. Values that were filled in are not marked on the tablet, on the phone or in exports.
Component weights are proprietary.
8. Workload View
Workload View ranks patients by a score from 0 to 10 and suggests a balanced assignment for the next shift. The
score combines the average Index, the number of notifications in the last 24 hours and the number of steps. It is
displayed to charge nurses and can be exported by shift.
9. Replay and Learning Library
Replay plays back a patient's trends and notifications at up to 60 times speed for the last 30 days. The patient
banner (name, date of birth, record number) is always visible. Users need the Clinical or Educator role, and every
replay is logged. Replay cannot be exported or recorded from within the platform.
The Learning Library has 14 narrated cases for staff teaching. All are adult medical and surgical inpatients from
acute-care hospitals. The cases are synthetic.
10. Connectivity
The patch needs a gateway within range and the gateway needs a working network. When either is lost, the patch
keeps up to 8 hours of data in memory and sends it when the connection returns. Such epochs carry link code B
(backfilled) in exports; epochs received on time carry link code L (live).
11. Export, API and retention
Route
Content
Included in
Trend export (CSV)
15-minute medians, up to 30 days back, by unit
All subscriptions
Epoch export (CSV)
5-minute epochs with link, posture, motion and Index, up to 30
days back
On request during trials;
Enterprise subscription
REST API
Same content as epoch export, hourly
Enterprise subscription
Patient-level data are kept for 30 days after discharge from the platform and then deleted. Customers who need a
longer record should export within that time. Exports do not carry the software or algorithm version.

--- page 5 of 6 ---
HB-TR-0412 Rev F   Halden Biosensing, Inc.
Page 5
12. EHR interfaces
Interface
Direction
Message
Use
Vital signs
Platform to EHR
HL7 v2 ORU^R01
Values to flowsheet at a set interval, for
nurse validation
ADT
EHR to platform
HL7 v2 ADT A01, A02, A03, A08
Patient banner, location, age
Laboratory
EHR to platform
HL7 v2 ORU^R01
Index inputs
Each interface is ordered and built separately. The platform runs without any of them.
13. Hosting and security
Item
Detail
Attestations
SOC 2 Type II (2025), HITRUST r2 (valid to August 2027)
Encryption
TLS 1.2 or higher in transit, AES-256 at rest, customer-specific keys
Access
SAML single sign-on, role based, 12-month audit log
Primary region
Virginia, United States
Continuity
Recovery point 15 minutes, recovery time 4 hours. Customer data sets, including patient identifiers,
are replicated continuously to the paired region in Dublin, Ireland, and kept there 35 days. A United
States paired region (Iowa) can be selected on form HB-ORD-11 before the tenant is created. It
cannot be changed afterwards.
Support access
Screen share with customer consent, from Raleigh and Minneapolis
Business associate
agreement
HB-LEG-003, standard terms
14. Software maintenance
Halden updates the cloud software, patch firmware and algorithms remotely, usually every 8 to 12 weeks. Updates
apply to all customers in the same window. Customers are told of the release by e-mail at least 5 days ahead. A
customer cannot stay on an earlier release.
Appendix A. Site-defined limits
Parameter
Lower limit
Upper limit
Step
Heart rate
35 to 60
90 to 160
1 /min
Respiratory rate
5 to 12
18 to 40
1 /min
SpO2
80 to 95
Not used
1%
Index
Not used
40 to 90
5

--- page 6 of 6 ---
HB-TR-0412 Rev F   Halden Biosensing, Inc.
Page 6
Appendix B. Export field list
Field
Meaning
participant
Patient or trial identifier
epoch_start
Start of the 5-minute epoch, local time
link
L live, B backfilled
hr, rr, spo2
5-minute medians. Blank if not reported
skin_temp_c
Skin temperature, °C
posture
S supine, L left, R right, P prone, U upright
motion
0 to 3
tessera_index
Index at the end of the epoch
Appendix C. Release notes
Release
Date
Changes
4.2
November 2025
Unit and hour schedule for notifications. New color set. Minor algorithm improvements.
4.1
August 2025
Workload View. Posture reminder to phone.
4.0
May 2025
Persistence setting. Index recalibrated with 2023 and 2024 data.
3.6
February 2025
Respiratory rate averaging changed from 3 to 5 minutes.
```

## 02\_Tessera\_Clinical\_Evidence\_Dossier\_HB-CE-0220.pdf

[Open the file](inputs/02_Tessera_Clinical_Evidence_Dossier_HB-CE-0220.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
HB-CE-0220 Rev C   Halden Biosensing, Inc.
Page 1
Tessera Clinical Evidence Dossier
Document HB-CE-0220, Revision C. Halden Biosensing, Inc., Clinical Affairs. October 2025
This dossier brings together the studies that support the Tessera platform. Full reports are held on file.
Highlights
•
38% fewer unplanned ICU transfers after introduction of Tessera (Study B)
•
78% sensitivity and 91% specificity for deterioration at an Index of 60 (Study A)
•
6.4 hours median warning before the event (Study A)
•
22 minutes saved per nurse per shift (Study E)
•
94% of bed exits detected (Study F)
Study A. Validation of the Tessera Index
Design. Retrospective validation, 11 acute-care hospitals in six states, adult medical and surgical units, January
2023 to June 2024. Signals came from bedside monitors and Tessera patches. Laboratory values and age came
from the EHR. Most patients had a complete blood count and metabolic panel each day.
Outcome. Unplanned transfer to ICU, or death on the unit, at any time in the encounter. An encounter counted as
flagged if the Index reached 60 at least once before the outcome, or at least once before discharge when there
was no outcome.
Population. 14,208 encounters, median age 63. Median length of stay 4.2 days (interquartile range 2.6 to 6.9).
Table A-1. Encounters by highest Index and outcome
Outcome occurred
No outcome
Total
Index reached 60
432
1,229
1,661
Index stayed below 60
122
12,425
12,547
Total
554
13,654
14,208
AUROC 0.86 (95% CI 0.84 to 0.88). Sensitivity 78.0%, specificity 91.0%.
Table A-2. Secondary analyses
Analysis
Encounters
AUROC
Sensitivity at 60
Specificity at 60
Primary
14,208
0.86
78%
91%
Age 65 and over
6,611
0.83
77%
87%
On a beta-blocker
4,870
0.81
69%
92%
Laboratory inputs withheld
14,208
0.73
52%
90%
Excluded before analysis: comfort care, 612; obstetric, 1,044; left ventricular assist device, 37; spinal cord injury with neurological deficit,
88; tracheostomy, 203; length of stay over 30 days, 171; oxygen saturation missing for more than half of the stay, 2,113.
Study B. ICU transfers before and after introduction
Two medical-surgical units (58 beds) in one 410-bed community hospital. Unplanned ICU transfers fell from 14.2 to
8.8 per 1,000 patient days between the 6 months before and the 6 months after go-live. In the same quarter as
go-live the hospital started proactive rounding by a critical care outreach nurse on all shifts. Routine vital signs
were every 4 hours in both periods. There was no comparison unit.

--- page 2 of 2 ---
HB-CE-0220 Rev C   Halden Biosensing, Inc.
Page 2
Period
Patient days
Unplanned ICU transfers
Per 1,000 patient days
Before
9,014
128
14.2
After
9,205
81
8.8
Study C. Heart and respiratory rate accuracy
40 healthy adult volunteers aged 21 to 54. Reference: capnography for respiratory rate, 12-lead ECG for heart
rate. Protocol: 30 minutes supine, 15 minutes reclined at 45 degrees. Respiratory rate mean absolute error 1.3
/min; heart rate 0.9 /min. Walking was tested for heart rate only.
Study D. Oxygen saturation accuracy
Controlled desaturation, 12 healthy adult volunteers, 70 to 100% arterial saturation, 274 paired samples.
Reference: co-oximetry of arterial blood. ARMS 2.1%. Skin phototype by Fitzpatrick scale: types I to IV, 10
subjects; types V and VI, 2 subjects. Results by phototype were not analyzed because of the sample size.
Study E. Nursing time
Time and motion study on one 30-bed surgical unit where registered nurses took vital signs every 4 hours. With
Tessera the unit moved to one manual set per shift. Average time spent on vital signs and charting fell from 41 to
19 minutes per registered nurse per 12-hour shift. Time spent on sensor upkeep was not recorded.
Study F. Bed exit detection
18 volunteers in a simulation laboratory made 216 scripted bed exits. 203 (94%) were classified as a bed exit by
the platform. The study measured whether each exit was classified. Volunteers remained standing at the bedside
for 3 minutes after each exit.
Ongoing work
A multi-hospital randomized evaluation is being planned. No studies have been conducted in inpatient
rehabilitation, long-term acute care or skilled nursing settings.
```

## 03\_Halden\_Proposal\_HBQ-26-0388.pdf

[Open the file](inputs/03_Halden_Proposal_HBQ-26-0388.pdf) · PDF, 3 KB

```
HBQ-26-0388
Page 1
Halden Biosensing, Inc.
2200 Glenwood Commons Drive, Suite 410, Raleigh, NC
9 March 2026
Leticia OBrien, DNP, RN
Chief Nursing Officer
Ballast Point Rehabilitation Hospital
Tampa, FL
Proposal HBQ-26-0388: Tessera Continuous Monitoring Platform
Dear Dr. OBrien,
Thank you for the welcome your teams gave us during the on-site trial. We are pleased to propose Tessera for all
68 beds at Ballast Point.
Hospitals using Tessera have seen 38% fewer unplanned transfers. With 88 transfers and rapid response calls at
your hospital last year, a similar result would mean about 33 fewer events a year. The Tessera Index gives your
nurses and physicians one number for every patient, and our customers save 22 minutes per nurse per shift.
What is included
•
Patches, Finger Sensors, gateways and tablets for the licensed beds
•
Index, Bed Exit Watch, posture timeline, Workload View, Replay and Learning Library
•
Vital-sign interface to your EHR. ADT and laboratory interfaces are optional, quoted separately
•
Two weeks of on-site support at go-live
Subscription options
Option
Beds
Term
Annual fee
A. Whole hospital
68
36 months
$214,200
B. By unit
Minimum 16 licensed beds, whole
units
12 months
$3,650 per bed
C. Enterprise add-on (API, epoch export)
Any
With A or B
$18,500
Modules are not priced separately and can be switched off by unit. The proposal is valid to 30 April 2026. Hosting
is on our standard configuration unless an order form states otherwise.
I would be glad to answer questions from the Council.
Sincerely,
James Silva
Senior Account Manager
j.silva@haldenbiosensing.com
```

## 04\_Trial\_Workbook.xlsx

[Open the file](inputs/04_Trial_Workbook.xlsx) · Excel workbook, 64 KB

**Sheet: Read\_Me**

- Tessera on-site trial, 26 January to 6 March 2026
- Compiled by Crystal Alvarado, Director of Nursing Practice and Quality. Last updated 10 March 2026.
- 24 participants on four units, one kit each, continuous wear for 6 to 8 days. Participants consented under the hospital's product-trial form. IDs are trial numbers, not MRNs.
- The platform ran on the vendor's Standard profile with 5-minute persistence, Index notification at 60, and bed exit watch on 2 West only (2100 to 0700). Notifications went to the assigned RN's phone.
- ADT was keyed by hand for the trial. No other EHR data was sent to the platform.
- Sheets
- Participants: one row per participant. Skin tone is the Monk Skin Tone scale, recorded by the enrolling RN. Section GG is the sum of the 18 self-care and mobility items at enrolment (18 to 108, higher is more independent). Direct care minutes are the daily average from our nursing acuity tool. Workload score is the platform's average for the stay.
- Paired\_Vitals: every routine set charted during wear, next to the platform value for the same 5-minute epoch. Blank means the platform had no value.
- RT\_Resp\_Counts: respiratory rates counted by respiratory therapy over a full 60 seconds, 74 counts, next to the platform value.
- Therapy\_Sessions: scheduled sessions as delivered.
- Turn\_Record\_3E: overnight turn sheet, position and initials.
- Vitals\_Timing: timed observations of CNAs taking routine sets, and time spent keeping the sensors going.
- Nursing\_Notes: free-text trial diary, transcribed.
- Agreement target set in January: platform within 3 breaths/min of the charted rate in 85% of pairs. Result: 70%. Target not met for respiratory rate.
- Agreement target for heart rate (within 5/min in 85%) and SpO2 (within 3 points in 85%): met.
- Data files: 05\_Trial\_Epoch\_Export.csv (5-minute epochs) and 06\_Trial\_Notification\_Log.csv. In the notification log, epoch\_start is the epoch that opened the notification.

**Sheet: Participants**

| Participant | Unit | Age | Sex | Skin tone (MST) | Impairment | Wear start | Wear end | Beta-blocker | Section GG sum | Direct care min/day | Workload score | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T-01 | 2E | 71 | F | 3 | Stroke, R MCA | 2026-01-26 14:00 | 2026-02-02 12:00 | Y | 52 | 230 | 4.4 | Completed |
| T-02 | 3W | 78 | M | 2 | Medically complex, post sepsis | 2026-01-26 15:30 | 2026-02-03 12:10 | Y | 61 | 222 | 7 | Completed |
| T-03 | 3E | 34 | M | 8 | SCI, T4 AIS A | 2026-01-27 13:00 | 2026-02-03 08:10 | N | 44 | 253 | 3.4 | Completed |
| T-04 | 3W | 69 | F | 4 | Cardiac, post CABG | 2026-01-27 16:00 | 2026-02-04 13:50 | Y | 74 | 161 | 4.7 | Completed |
| T-05 | 2W | 41 | M | 5 | TBI, craniectomy | 2026-01-28 14:30 | 2026-02-04 10:35 | N | 39 | 279 | 3.5 | Completed |
| T-06 | 2E | 66 | M | 8 | Stroke, L MCA | 2026-01-30 12:30 | 2026-02-06 08:05 | N | 47 | 248 | 4.6 | Completed |
| T-07 | 3W | 81 | M | 3 | Debility, post pneumonia | 2026-02-06 14:00 | 2026-02-13 05:55 | N | 58 | 220 | 4.2 | Transferred out 02/13 |
| T-08 | 3W | 73 | F | 9 | Amputation, L BKA | 2026-02-02 15:00 | 2026-02-10 11:30 | Y | 66 | 207 | 4.4 | Completed |
| T-09 | 3E | 57 | M | 3 | SCI, C6 AIS C | 2026-02-03 13:30 | 2026-02-10 09:25 | N | 29 | 314 | 3.6 | Completed |
| T-10 | 2E | 83 | F | 2 | Stroke, brainstem | 2026-02-04 12:00 | 2026-02-10 08:35 | Y | 33 | 301 | 4.8 | Completed |
| T-11 | 3W | 64 | M | 2 | Pulmonary, COPD exac. | 2026-02-04 16:30 | 2026-02-12 12:30 | N | 78 | 121 | 4.8 | Completed |
| T-12 | 2W | 29 | M | 4 | TBI, diffuse axonal | 2026-02-09 13:00 | 2026-02-16 10:15 | N | 41 | 270 | 3.9 | Completed |
| T-13 | 2E | 59 | F | 9 | Stroke, L basal ganglia | 2026-02-10 14:30 | 2026-02-17 12:45 | Y | 70 | 150 | 4.2 | Completed |
| T-14 | 3E | 46 | F | 2 | SCI, T10 AIS A | 2026-02-10 15:30 | 2026-02-17 13:40 | N | 63 | 212 | 3.1 | Completed |
| T-15 | 3W | 76 | F | 3 | Hip fracture, AFib hx | 2026-02-16 14:00 | 2026-02-21 06:40 | Y | 55 | 201 | 4.9 | Transferred out 02/21 |
| T-16 | 3W | 70 | M | 8 | Medically complex, ESRD | 2026-02-17 13:00 | 2026-02-25 08:10 | Y | 49 | 213 | 4.4 | Completed |
| T-17 | 2W | 52 | F | 2 | Anoxic brain injury | 2026-02-17 15:00 | 2026-02-24 10:45 | N | 24 | 295 | 3.1 | Completed |
| T-18 | 2E | 75 | M | 4 | Stroke, R MCA | 2026-02-18 14:00 | 2026-02-25 11:35 | Y | 58 | 224 | 1.9 | Completed |
| T-19 | 3E | 38 | M | 4 | SCI, T3 AIS A | 2026-02-16 13:00 | 2026-02-23 10:05 | N | 42 | 270 | 4.2 | Completed |
| T-20 | 3W | 67 | F | 3 | Debility, post abd surgery | 2026-02-23 14:30 | 2026-03-03 12:15 | N | 82 | 152 | 4.3 | Completed |
| T-21 | 3E | 22 | M | 9 | SCI, C7 AIS B | 2026-02-24 13:30 | 2026-03-03 09:30 | N | 31 | 278 | 2.4 | Completed |
| T-22 | 2E | 62 | F | 3 | Stroke, cerebellar | 2026-02-25 13:00 | 2026-03-04 09:25 | N | 64 | 186 | 5.2 | Completed |
| T-23 | 3W | 85 | F | 2 | Cardiac, CHF | 2026-02-25 15:30 | 2026-03-05 12:00 | Y | 46 | 237 | 2.6 | Completed |
| T-24 | 3E | 61 | M | 3 | SCI, C5 AIS D | 2026-02-26 13:00 | 2026-03-05 09:55 | N | 37 | 252 | 4 | Completed |

**Sheet: Paired\_Vitals**

| Participant | Unit | Charted time | HR charted | RR charted | SpO2 charted | Temp oral F | SBP | DBP | Charted by | HR platform | RR platform | SpO2 platform | Skin temp C platform |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T-01 | 2E | 2026-01-26 21:30 | 75 | 18 | 95 | 97.6 | 143 | 81 | TO | 73 | 19 | 96 | 33.4 |
| T-01 | 2E | 2026-01-27 06:15 | 74 | 18 | 97 | 97.9 | 142 | 82 | KB | 72 | 21 | 96 | 33.6 |
| T-01 | 2E | 2026-01-27 13:47 | 79 | 20 | 100 | 97.6 | 134 | 78 | KB | 79 | 17 |   | 33.6 |
| T-01 | 2E | 2026-01-27 22:12 | 74 | 18 | 95 | 97.9 | 151 | 79 | ML | 74 | 17 | 95 | 33.9 |
| T-01 | 2E | 2026-01-28 06:03 | 70 | 18 | 98 | 98.4 | 130 | 73 | KB | 71 | 17 | 97 | 33.7 |
| T-01 | 2E | 2026-01-28 13:59 | 75 | 14 | 98 | 98 | 129 | 74 | ML | 78 | 22 |   | 33.5 |
| T-01 | 2E | 2026-01-28 22:12 | 67 | 14 | 99 | 98.7 | 132 | 83 | KB | 67 | 15 | 98 | 34.1 |
| T-01 | 2E | 2026-01-29 05:46 | 74 | 18 | 97 | 99 | 132 | 79 | KB | 70 | 15 | 97 | 34.3 |
| T-01 | 2E | 2026-01-29 14:19 | 76 | 18 | 97 | 98.4 | 129 | 78 | ML | 79 | 16 | 97 | 34.1 |
| T-01 | 2E | 2026-01-29 21:31 | 70 | 20 | 99 | 97.7 | 134 | 74 | ML | 75 | 17 |   | 33.8 |
| T-01 | 2E | 2026-01-30 05:54 | 70 | 18 | 95 | 98 | 125 | 77 | ML | 71 | 13 | 96 | 34 |
| T-01 | 2E | 2026-01-30 14:25 | 69 | 20 | 97 | 98.1 | 155 | 90 | TO | 72 | 24 |   | 33.6 |
| T-01 | 2E | 2026-01-30 21:37 | 77 | 16 | 96 | 98.1 | 164 | 89 | KB | 78 | 14 | 96 | 33.5 |
| T-01 | 2E | 2026-01-31 06:01 | 77 | 15 | 97 | 98 | 132 | 86 | TO | 76 | 20 | 97 | 34.1 |
| T-01 | 2E | 2026-01-31 14:13 | 77 | 16 | 97 | 98.3 | 150 | 82 | ML | 81 | 25 |   | 33.7 |
| T-01 | 2E | 2026-01-31 22:07 | 69 | 15 | 97 | 98.4 | 155 | 89 | ML | 67 | 16 | 95 | 34.1 |
| T-01 | 2E | 2026-02-01 06:24 | 72 | 20 | 94 | 97.9 | 158 | 83 | TO | 73 | 15 | 96 | 33.1 |
| T-01 | 2E | 2026-02-01 14:23 | 72 | 18 | 95 | 96.9 | 150 | 79 | ML | 73 |   |   | 33.2 |
| T-01 | 2E | 2026-02-01 21:37 | 72 | 18 | 96 | 97.9 | 147 | 76 | ML | 73 | 15 |   | 33.4 |
| T-01 | 2E | 2026-02-02 06:12 | 75 | 16 | 97 | 97.6 | 139 | 81 | ML | 73 | 16 | 97 | 33.9 |
| T-02 | 3W | 2026-01-26 21:54 | 94 | 18 | 95 | 98.1 | 127 | 68 | RH | 94 | 18 |   | 33.9 |
| T-02 | 3W | 2026-01-27 06:05 | 90 | 16 | 95 | 97.8 | 129 | 73 | RH | 93 | 21 | 94 | 33.3 |
| T-02 | 3W | 2026-01-27 13:45 | 96 | 18 | 97 | 98.3 | 120 | 75 | EG | 99 |   |   | 33.8 |
| T-02 | 3W | 2026-01-27 21:43 | 82 | 14 | 95 | 98.1 | 139 | 76 | DM | 86 | 21 | 95 | 33.8 |
| T-02 | 3W | 2026-01-28 06:05 | 89 | 16 | 93 | 97.4 | 129 | 70 | RH | 92 |   | 95 | 33.3 |
| T-02 | 3W | 2026-01-28 14:01 | 83 | 18 | 97 | 98.3 | 120 | 68 | EG | 86 | 23 |   | 33.8 |
| T-02 | 3W | 2026-01-28 22:18 | 95 | 18 | 94 | 99 | 125 | 70 | EG | 92 | 16 | 95 | 34.6 |
| T-02 | 3W | 2026-01-29 06:11 | 93 | 16 | 95 | 98 | 121 | 60 | DM | 92 | 20 | 95 | 34 |
| T-02 | 3W | 2026-01-29 14:08 | 92 | 18 | 94 | 98.8 | 139 | 87 | EG | 90 | 24 | 95 | 34 |
| T-02 | 3W | 2026-01-29 21:43 | 84 | 20 | 96 | 98 | 126 | 65 | LV | 84 | 21 | 96 | 33.3 |
| T-02 | 3W | 2026-01-30 05:40 | 91 | 18 | 95 | 97.9 | 130 | 71 | DM | 91 | 16 | 95 | 34.6 |
| T-02 | 3W | 2026-01-30 14:21 | 81 | 16 | 94 | 98.1 | 128 | 67 | EG | 84 | 22 |   | 33.8 |
| T-02 | 3W | 2026-01-30 21:57 | 79 | 20 | 96 | 97.7 | 136 | 78 | DM | 81 | 19 |   | 33.9 |
| T-02 | 3W | 2026-01-31 06:16 | 83 | 20 | 95 | 98.6 | 149 | 79 | RH | 87 | 20 | 96 | 34.2 |
| T-02 | 3W | 2026-01-31 13:52 | 96 | 16 | 96 | 97.9 | 133 | 82 | LV | 93 | 18 | 95 | 34.4 |
| T-02 | 3W | 2026-01-31 21:50 | 85 | 18 | 96 | 98.1 | 112 | 67 | EG | 87 | 18 |   | 34 |
| T-02 | 3W | 2026-02-01 05:45 | 92 | 18 | 94 | 98 | 123 | 62 | RH | 91 | 16 | 94 | 33.7 |
| T-02 | 3W | 2026-02-01 14:18 | 88 | 20 | 96 | 98.5 | 123 | 73 | DM | 88 | 20 |   | 33.6 |
| T-02 | 3W | 2026-02-01 21:40 | 85 | 20 | 99 | 98.1 | 133 | 68 | EG | 84 |   |   | 33.6 |
| T-02 | 3W | 2026-02-02 06:09 | 91 | 18 | 98 | 97.8 | 136 | 75 | EG | 94 | 20 | 96 | 33.3 |
| T-02 | 3W | 2026-02-02 14:02 | 87 | 16 | 97 | 97.8 | 135 | 78 | DM | 86 | 23 | 96 | 33.5 |
| T-02 | 3W | 2026-02-02 21:36 | 89 | 14 | 96 | 97.8 | 122 | 72 | EG | 89 | 19 |   | 33.1 |
| T-02 | 3W | 2026-02-03 06:16 | 87 | 20 | 95 | 97.9 | 139 | 82 | EG | 84 | 21 | 96 | 33.4 |
| T-03 | 3E | 2026-01-27 13:51 | 67 | 15 | 100 | 98.3 | 106 | 71 | AP | 67 | 16 | 98 | 33.7 |
| T-03 | 3E | 2026-01-27 22:12 | 54 | 20 | 98 | 98.2 | 99 | 51 | AP | 57 | 16 |   | 34.1 |
| T-03 | 3E | 2026-01-28 05:42 | 60 | 20 | 100 | 97.9 | 129 | 77 | AP | 62 | 15 | 97 | 34.6 |
| T-03 | 3E | 2026-01-28 13:59 | 63 | 19 | 98 | 97.9 | 107 | 61 | AP | 64 | 20 | 98 | 33.9 |
| T-03 | 3E | 2026-01-28 22:16 | 47 | 20 | 99 | 97.9 | 88 | 44 | CF | 47 | 14 |   | 34.6 |
| T-03 | 3E | 2026-01-29 06:21 | 67 | 14 | 97 | 97.5 | 83 | 54 | AP | 67 | 15 | 98 | 33.3 |
| T-03 | 3E | 2026-01-29 14:12 | 67 | 17 | 96 | 98.5 | 98 | 49 | CF | 65 | 22 |   | 33.3 |
| T-03 | 3E | 2026-01-29 21:43 | 64 | 18 | 97 | 97.8 | 104 | 53 | AP | 67 | 17 |   | 33.1 |
| T-03 | 3E | 2026-01-30 05:43 | 56 | 18 | 96 | 98.2 | 86 | 46 | CF | 57 | 15 |   | 34.2 |
| T-03 | 3E | 2026-01-30 14:34 | 60 | 18 | 100 | 97.9 | 87 | 40 | WN | 58 | 18 |   | 33.6 |
| T-03 | 3E | 2026-01-30 21:44 | 70 | 20 | 99 | 98.1 | 109 | 63 | WN | 66 | 21 |   | 33.2 |
| T-03 | 3E | 2026-01-31 06:15 | 64 | 20 | 98 | 98 | 116 | 69 | AP | 62 | 16 | 97 | 33.2 |
| T-03 | 3E | 2026-01-31 14:23 | 66 | 20 | 98 | 98.1 | 118 | 76 | AP | 67 | 20 |   | 33.7 |
| T-03 | 3E | 2026-01-31 21:46 | 57 | 18 | 96 | 98.2 | 98 | 44 | AP | 57 | 16 |   | 34 |
| T-03 | 3E | 2026-02-01 06:23 | 68 | 20 | 95 | 98.4 | 115 | 66 | AP | 66 | 16 |   | 33.7 |
| T-03 | 3E | 2026-02-01 14:14 | 69 | 16 | 98 | 97.9 | 111 | 60 | CF | 63 | 18 | 98 | 33.3 |

… (437 more rows in the original file)

**Sheet: RT\_Resp\_Counts**

| Participant | Time | RT count (60 s) | Position / activity | RR platform | Counted by |
|---|---|---|---|---|---|
| T-01 | 2026-01-27 16:23 | 18 | In bed, resting | 18 | M. Ortiz, RRT |
| T-01 | 2026-01-28 15:01 | 17 | In bed, resting | 17 | G. Tran, RRT |
| T-01 | 2026-01-28 16:40 | 17 | In bed, resting | 18 | G. Tran, RRT |
| T-03 | 2026-01-28 20:55 | 15 | In bed, resting | 16 | M. Ortiz, RRT |
| T-03 | 2026-01-29 18:13 | 16 | In bed, resting | 16 | G. Tran, RRT |
| T-02 | 2026-01-29 20:33 | 19 | In bed, resting | 19 | G. Tran, RRT |
| T-01 | 2026-01-30 09:43 | 14 | W/C, propelling or talking | 13 | G. Tran, RRT |
| T-06 | 2026-01-30 14:33 | 18 | Chair, after transfer | 27 | G. Tran, RRT |
| T-06 | 2026-01-30 16:01 | 17 | In bed, resting | 17 | G. Tran, RRT |
| T-01 | 2026-01-30 16:10 | 17 | W/C, propelling or talking | 24 | G. Tran, RRT |
| T-06 | 2026-01-30 20:22 | 17 | In bed, resting | 16 | G. Tran, RRT |
| T-05 | 2026-01-31 14:45 | 19 | EOB, dressing | 23 | M. Ortiz, RRT |
| T-02 | 2026-02-01 10:36 | 19 | In bed, resting | 18 | M. Ortiz, RRT |
| T-04 | 2026-02-01 12:47 | 16 | In bed, resting | 16 | G. Tran, RRT |
| T-02 | 2026-02-01 14:43 | 18 | EOB, dressing | 17 | M. Ortiz, RRT |
| T-02 | 2026-02-01 18:36 | 17 | In bed, resting | 19 | G. Tran, RRT |
| T-02 | 2026-02-01 18:52 | 21 | In bed, resting | 21 | G. Tran, RRT |
| T-06 | 2026-02-02 18:10 | 17 | EOB, dressing | 16 | M. Ortiz, RRT |
| T-02 | 2026-02-03 07:25 | 17 | In bed, resting | 18 | G. Tran, RRT |
| T-02 | 2026-02-03 08:43 | 19 | Chair, after transfer | 27 | G. Tran, RRT |
| T-05 | 2026-02-03 19:25 | 19 | In bed, resting | 17 | M. Ortiz, RRT |
| T-06 | 2026-02-04 12:03 | 16 | In bed, resting | 16 | M. Ortiz, RRT |
| T-09 | 2026-02-04 17:18 | 14 | Chair, after transfer | 12 | G. Tran, RRT |
| T-10 | 2026-02-04 18:46 | 16 | In bed, resting | 14 | G. Tran, RRT |
| T-06 | 2026-02-04 20:37 | 16 | In bed, resting | 16 | G. Tran, RRT |
| T-10 | 2026-02-06 07:37 | 17 | In bed, resting | 17 | G. Tran, RRT |
| T-09 | 2026-02-07 19:08 | 14 | W/C, propelling or talking | 16 | M. Ortiz, RRT |
| T-07 | 2026-02-08 15:10 | 17 | In bed, resting | 18 | G. Tran, RRT |
| T-09 | 2026-02-08 15:33 | 13 | In bed, resting | 13 | M. Ortiz, RRT |
| T-09 | 2026-02-08 15:36 | 15 | In bed, resting | 15 | M. Ortiz, RRT |
| T-07 | 2026-02-09 11:47 | 16 | In bed, resting | 16 | M. Ortiz, RRT |
| T-10 | 2026-02-09 12:16 | 20 | In bed, resting | 18 | G. Tran, RRT |
| T-10 | 2026-02-09 12:32 | 17 | In bed, resting | 18 | G. Tran, RRT |
| T-07 | 2026-02-09 18:00 | 17 | In bed, resting | 17 | G. Tran, RRT |
| T-07 | 2026-02-09 18:08 | 16 | In bed, resting | 18 | G. Tran, RRT |
| T-10 | 2026-02-09 18:53 | 15 | In bed, resting | 16 | G. Tran, RRT |
| T-07 | 2026-02-09 18:55 | 17 | In bed, resting | 17 | M. Ortiz, RRT |
| T-07 | 2026-02-10 15:30 | 18 | EOB, dressing | 24 | G. Tran, RRT |
| T-14 | 2026-02-12 16:10 | 14 | In bed, resting | 15 | G. Tran, RRT |
| T-14 | 2026-02-12 18:48 | 19 | W/C, propelling or talking | 19 | G. Tran, RRT |
| T-14 | 2026-02-14 07:40 | 15 | In bed, resting | 16 | G. Tran, RRT |
| T-14 | 2026-02-15 10:33 | 15 | In bed, resting | 14 | G. Tran, RRT |
| T-13 | 2026-02-15 16:55 | 15 | In bed, resting | 17 | G. Tran, RRT |
| T-14 | 2026-02-16 10:20 | 17 | EOB, dressing | 24 | M. Ortiz, RRT |
| T-19 | 2026-02-16 17:22 | 16 | W/C, propelling or talking | 17 | G. Tran, RRT |
| T-17 | 2026-02-17 16:52 | 15 | In bed, resting | 17 | M. Ortiz, RRT |
| T-15 | 2026-02-17 19:53 | 20 | EOB, dressing | 20 | G. Tran, RRT |
| T-15 | 2026-02-18 07:51 | 15 | In bed, resting | 15 | G. Tran, RRT |
| T-17 | 2026-02-18 12:58 | 28 | W/C, propelling or talking | 24 | G. Tran, RRT |
| T-16 | 2026-02-18 13:55 | 18 | Chair, after transfer | 22 | G. Tran, RRT |
| T-15 | 2026-02-19 19:43 | 19 | In bed, resting | 18 | G. Tran, RRT |
| T-18 | 2026-02-19 20:17 | 17 | In bed, resting | 18 | G. Tran, RRT |
| T-17 | 2026-02-20 07:42 | 20 | In bed, resting | 21 | G. Tran, RRT |
| T-16 | 2026-02-20 11:48 | 15 | In bed, resting | 17 | M. Ortiz, RRT |
| T-17 | 2026-02-21 12:48 | 18 | In bed, resting | 16 | G. Tran, RRT |
| T-18 | 2026-02-21 18:30 | 17 | In bed, resting | 17 | G. Tran, RRT |
| T-18 | 2026-02-23 17:11 | 16 | In bed, resting | 17 | M. Ortiz, RRT |
| T-20 | 2026-02-24 14:37 | 16 | EOB, dressing | 20 | M. Ortiz, RRT |
| T-21 | 2026-02-25 11:27 | 16 | W/C, propelling or talking | 17 | G. Tran, RRT |

… (15 more rows in the original file)

**Sheet: Therapy\_Sessions**

| Participant | Start | End | Discipline | Location |
|---|---|---|---|---|
| T-01 | 2026-01-27 08:40 | 2026-01-27 09:30 | OT | Courtyard track |
| T-01 | 2026-01-27 10:30 | 2026-01-27 11:35 | SLP | Unit dayroom |
| T-01 | 2026-01-27 12:45 | 2026-01-27 13:40 | PT | Unit dayroom |
| T-01 | 2026-01-28 08:55 | 2026-01-28 09:45 | PT | 1F gym |
| T-01 | 2026-01-28 10:35 | 2026-01-28 11:30 | PT | Unit dayroom |
| T-01 | 2026-01-28 12:35 | 2026-01-28 13:30 | SLP | Unit dayroom |
| T-01 | 2026-01-29 08:35 | 2026-01-29 09:25 | SLP | Unit dayroom |
| T-01 | 2026-01-29 10:40 | 2026-01-29 11:35 | PT | 1F ADL suite |
| T-01 | 2026-01-29 12:35 | 2026-01-29 13:40 | PT | Unit dayroom |
| T-01 | 2026-01-30 08:45 | 2026-01-30 09:35 | OT | Courtyard track |
| T-01 | 2026-01-30 10:35 | 2026-01-30 11:40 | PT | Unit dayroom |
| T-01 | 2026-01-30 12:55 | 2026-01-30 14:00 | PT | 1F ADL suite |
| T-01 | 2026-01-31 08:55 | 2026-01-31 09:50 | PT | Unit dayroom |
| T-01 | 2026-01-31 10:30 | 2026-01-31 11:35 | PT | 1F ADL suite |
| T-01 | 2026-01-31 12:45 | 2026-01-31 13:45 | OT | Unit dayroom |
| T-01 | 2026-02-02 08:45 | 2026-02-02 09:35 | OT | 1F gym |
| T-01 | 2026-02-02 10:25 | 2026-02-02 11:20 | PT | 1F gym |
| T-02 | 2026-01-27 08:45 | 2026-01-27 09:35 | PT | 1F gym |
| T-02 | 2026-01-27 10:30 | 2026-01-27 11:25 | OT | 1F gym |
| T-02 | 2026-01-27 12:55 | 2026-01-27 13:55 | OT | 1F gym |
| T-02 | 2026-01-28 08:40 | 2026-01-28 09:40 | PT | 1F gym |
| T-02 | 2026-01-28 10:35 | 2026-01-28 11:35 | PT | Courtyard track |
| T-02 | 2026-01-28 12:45 | 2026-01-28 13:40 | PT | 1F gym |
| T-02 | 2026-01-29 08:55 | 2026-01-29 09:45 | OT | 1F gym |
| T-02 | 2026-01-29 10:35 | 2026-01-29 11:35 | PT | 1F gym |
| T-02 | 2026-01-29 12:55 | 2026-01-29 13:50 | OT | Unit dayroom |
| T-02 | 2026-01-30 08:55 | 2026-01-30 09:45 | OT | Courtyard track |
| T-02 | 2026-01-30 10:35 | 2026-01-30 11:30 | PT | 1F gym |
| T-02 | 2026-01-30 12:50 | 2026-01-30 13:55 | OT | 1F gym |
| T-02 | 2026-01-31 08:55 | 2026-01-31 09:50 | OT | 1F ADL suite |
| T-02 | 2026-01-31 10:35 | 2026-01-31 11:35 | OT | 1F gym |
| T-02 | 2026-01-31 12:40 | 2026-01-31 13:40 | OT | Courtyard track |
| T-02 | 2026-02-02 08:40 | 2026-02-02 09:30 | OT | Unit dayroom |
| T-02 | 2026-02-02 10:40 | 2026-02-02 11:35 | PT | 1F ADL suite |
| T-02 | 2026-02-02 12:40 | 2026-02-02 13:45 | OT | Unit dayroom |
| T-02 | 2026-02-03 08:50 | 2026-02-03 09:40 | OT | Courtyard track |
| T-02 | 2026-02-03 10:20 | 2026-02-03 11:25 | OT | Courtyard track |
| T-03 | 2026-01-28 08:55 | 2026-01-28 09:45 | OT | 1F gym |
| T-03 | 2026-01-28 10:35 | 2026-01-28 11:35 | OT | 1F ADL suite |
| T-03 | 2026-01-28 12:55 | 2026-01-28 13:55 | OT | Unit dayroom |
| T-03 | 2026-01-29 08:50 | 2026-01-29 09:50 | PT | 1F ADL suite |
| T-03 | 2026-01-29 10:30 | 2026-01-29 11:25 | PT | Unit dayroom |
| T-03 | 2026-01-29 12:55 | 2026-01-29 14:00 | PT | Unit dayroom |
| T-03 | 2026-01-30 08:40 | 2026-01-30 09:40 | OT | Unit dayroom |
| T-03 | 2026-01-30 10:30 | 2026-01-30 11:35 | PT | Courtyard track |
| T-03 | 2026-01-30 12:50 | 2026-01-30 13:45 | OT | Unit dayroom |
| T-03 | 2026-01-31 08:45 | 2026-01-31 09:40 | OT | Courtyard track |
| T-03 | 2026-01-31 10:30 | 2026-01-31 11:35 | PT | 1F gym |
| T-03 | 2026-01-31 12:35 | 2026-01-31 13:35 | OT | Courtyard track |
| T-03 | 2026-02-02 08:55 | 2026-02-02 09:50 | PT | 1F gym |
| T-03 | 2026-02-02 10:30 | 2026-02-02 11:30 | OT | Courtyard track |
| T-03 | 2026-02-02 12:50 | 2026-02-02 13:50 | PT | 1F gym |
| T-04 | 2026-01-28 08:50 | 2026-01-28 09:50 | OT | Unit dayroom |
| T-04 | 2026-01-28 10:40 | 2026-01-28 11:40 | PT | 1F gym |
| T-04 | 2026-01-28 12:50 | 2026-01-28 13:55 | OT | 1F gym |
| T-04 | 2026-01-29 08:55 | 2026-01-29 09:55 | OT | 1F gym |
| T-04 | 2026-01-29 10:35 | 2026-01-29 11:40 | OT | Courtyard track |
| T-04 | 2026-01-29 12:55 | 2026-01-29 13:55 | OT | Courtyard track |
| T-04 | 2026-01-30 08:40 | 2026-01-30 09:35 | OT | Courtyard track |

… (343 more rows in the original file)

**Sheet: Turn\_Record\_3E**

| 3 East overnight turn sheet, position / initials |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Participant | Night of | 2200 | 0000 | 0200 | 0400 | 0600 |
| T-03 | 2026-01-27 | R / CF | L / CF | S / WN | R / WN | L / CF |
| T-03 | 2026-01-28 | L / AP | S / CF | R / AP | L / WN | S / CF |
| T-03 | 2026-01-29 | L / CF | R / AP | S / AP | L / AP | R / AP |
| T-03 | 2026-01-30 | S / CF | L / AP | R / WN | S / WN | L / WN |
| T-03 | 2026-01-31 | S / CF | L / CF | R / CF | S / WN | L / CF |
| T-03 | 2026-02-01 | L / WN | R / CF |   | L / CF | R / AP |
| T-03 | 2026-02-02 | S / WN |   | L / WN | S / CF | R / AP |
| T-09 | 2026-02-03 | L / WN | S / WN | R / AP | L / WN | S / AP |
| T-09 | 2026-02-04 | R / CF | S / CF | L / CF | R / CF | S / WN |
| T-09 | 2026-02-05 | R / AP | L / WN | S / WN | R / AP | L / CF |
| T-09 | 2026-02-06 | R / WN | L / WN | S / CF | R / AP | L / AP |
| T-09 | 2026-02-07 | L / WN | S / WN | R / WN | L / CF | S / WN |
| T-09 | 2026-02-08 | S / AP | R / AP | L / AP |   | R / WN |
| T-09 | 2026-02-09 | S / CF | L / AP | R / WN | S / WN | L / CF |
| T-14 | 2026-02-10 | S / WN | R / AP | L / WN | S / WN | R / CF |
| T-14 | 2026-02-11 | S / WN | L / CF | R / AP | S / AP |   |
| T-14 | 2026-02-12 | S / AP | L / CF | R / WN | S / WN | L / AP |
| T-14 | 2026-02-13 | R / AP | L / AP | S / WN | R / WN | L / AP |
| T-14 | 2026-02-14 | L / WN | R / WN | S / CF | L / CF | R / AP |
| T-14 | 2026-02-15 | S / WN |   | L / WN | S / WN | R / AP |
| T-14 | 2026-02-16 | R / CF | L / CF | S / AP | R / CF | L / AP |
| T-14 | 2026-02-17 |   | L / CF | R / AP | S / CF |   |
| T-19 | 2026-02-16 | R / AP | S / WN | L / WN | R / WN | S / CF |
| T-19 | 2026-02-17 | L / CF | S / AP | R / CF | L / CF | S / AP |
| T-19 | 2026-02-18 | S / WN | L / CF | R / AP | S / WN | L / CF |
| T-19 | 2026-02-19 | L / AP | S / AP | R / WN | L / AP |   |
| T-19 | 2026-02-20 |   | R / AP | L / AP | S / AP | R / WN |
| T-19 | 2026-02-21 | L / WN | R / CF | S / WN | L / CF | R / WN |
| T-19 | 2026-02-22 | S / WN | R / CF | L / CF | S / CF | R / AP |
| T-21 | 2026-02-24 | R / WN | L / CF | S / CF | R / WN | L / CF |
| T-21 | 2026-02-25 | L / WN | S / WN | R / WN | L / WN | S / CF |
| T-21 | 2026-02-26 | L / WN | S / AP | R / AP | L / AP | S / AP |
| T-21 | 2026-02-27 | L / AP | R / CF | S / AP | L / CF | R / CF |
| T-21 | 2026-02-28 | R / AP | L / WN | S / AP | R / CF | L / CF |
| T-21 | 2026-03-01 | S / AP | L / WN | R / AP | S / WN | L / AP |
| T-21 | 2026-03-02 | L / CF | S / WN | R / CF | L / CF | S / CF |
| T-24 | 2026-02-26 | S / AP | L / AP | R / CF | S / AP | L / CF |
| T-24 | 2026-02-27 | S / WN | R / WN | L / WN | S / AP | R / WN |
| T-24 | 2026-02-28 | R / AP | S / WN | L / AP | R / AP | S / WN |
| T-24 | 2026-03-01 | L / AP | S / WN | R / AP | L / AP | S / CF |
| T-24 | 2026-03-02 | L / AP | R / WN | L / CF | R / CF | R / AP |
| T-24 | 2026-03-03 | S / WN | L / CF | R / CF | S / CF | L / AP |
| T-24 | 2026-03-04 | S / WN | R / WN | L / WN | S / WN | R / AP |

**Sheet: Vitals\_Timing**

| Routine vital-sign set, CNA, seconds per step (26 observations, 9 to 13 February) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Obs | Unit | Set | Greet, hand hygiene, position | BP cuff | Oral temp | HR and SpO2 (clip) | Respiratory rate | Chart | Total |
| 1 | 3E | 0600 | 67 | 76 | 27 | 27 | 9 | 54 | 260 |
| 2 | 3W | 0600 | 74 | 69 | 35 | 15 | 7 | 53 | 253 |
| 3 | 2E | 2200 | 70 | 68 | 31 | 17 | 9 | 40 | 235 |
| 4 | 2E | 1400 | 58 | 62 | 31 | 15 | 5 | 35 | 206 |
| 5 | 2W | 1400 | 42 | 73 | 26 | 21 | 12 | 47 | 221 |
| 6 | 3W | 1400 | 54 | 56 | 33 | 24 | 6 | 41 | 214 |
| 7 | 2E | 1400 | 62 | 72 | 27 | 17 | 15 | 53 | 246 |
| 8 | 2E | 0600 | 58 | 64 | 27 | 16 | 7 | 63 | 235 |
| 9 | 3E | 0600 | 58 | 66 | 43 | 23 | 10 | 45 | 245 |
| 10 | 3E | 1400 | 74 | 68 | 35 | 16 | 8 | 29 | 230 |
| 11 | 3E | 2200 | 46 | 70 | 36 | 27 | 9 | 44 | 232 |
| 12 | 3W | 1400 | 59 | 68 | 36 | 18 | 10 | 33 | 224 |
| 13 | 3W | 1400 | 46 | 71 | 32 | 17 | 9 | 44 | 219 |
| 14 | 2W | 0600 | 76 | 93 | 29 | 22 | 7 | 53 | 280 |
| 15 | 2W | 2200 | 41 | 67 | 29 | 19 | 7 | 51 | 214 |
| 16 | 2E | 1400 | 56 | 92 | 22 | 21 | 4 | 51 | 246 |
| 17 | 3E | 0600 | 43 | 67 | 27 | 20 | 5 | 60 | 222 |
| 18 | 2E | 1400 | 77 | 76 | 24 | 22 | 8 | 58 | 265 |
| 19 | 2W | 2200 | 47 | 86 | 37 | 21 | 5 | 59 | 255 |
| 20 | 3E | 2200 | 72 | 65 | 29 | 18 | 9 | 55 | 248 |
| 21 | 2W | 1400 | 51 | 75 | 32 | 14 | 8 | 42 | 222 |
| 22 | 2W | 2200 | 68 | 99 | 30 | 21 | 9 | 53 | 280 |
| 23 | 3W | 1400 | 53 | 91 | 37 | 17 | 5 | 60 | 263 |
| 24 | 2W | 1400 | 70 | 66 | 33 | 26 | 10 | 37 | 242 |
| 25 | 2E | 1400 | 67 | 70 | 33 | 24 | 8 | 46 | 248 |
| 26 | 2W | 0600 | 58 | 65 | 27 | 20 | 7 | 41 | 218 |
| Sensor upkeep, average seconds per patient per day (trial staff log) |   |   |   |   |   |   |   |   |   |
| Finger sensor charge and swap |   |   |   |   |   |   | 128 |   |   |
| Skin check at patch site |   |   |   |   |   |   | 62 |   |   |
| Find, re-seat or re-pair sensor |   |   |   |   |   |   | 104 |   |   |
| Patch change (every 5 days, spread per day) |   |   |   |   |   |   | 74 |   |   |

**Sheet: Nursing\_Notes**

| Participant | Unit | Date/time | Note |
|---|---|---|---|
| T-02 | 3W | 2026-01-27 01:55 | Phone buzzing for resp 23, then settles. Pt asleep on his side, looks fine. |
| T-01 | 2E | 2026-01-27 14:20 | Pt likes patch. Finger sensor off for OT, put back on by CNA after. |
| T-04 | 3W | 2026-01-29 10:10 | Sternal precautions, patch moved 2 cm L of incision per instructions. |
| T-03 | 3E | 2026-01-29 21:30 | Patch site clean. Below-level skin intact. Wife asks whether patch checks blood pressure, told no. |
| T-02 | 3W | 2026-01-29 22:15 | Finger sensor charged 40 min during HS care. |
| T-05 | 2W | 2026-01-30 23:40 | Picked patch off twice. Sitter redirects. New patch placed. |
| T-05 | 2W | 2026-01-31 04:50 | Third bed exit notice since 0245. In bed or on the edge of it each time I get there. |
| T-06 | 2E | 2026-02-01 09:00 | Finger sensor on affected hand keeps curling off. Moved to L hand, then can't do self-feeding with it. |
| T-06 | 2E | 2026-02-03 14:05 | Vitals at rest in room after lunch. No issues. |
| T-08 | 3W | 2026-02-04 06:10 | Pt states slept well, no one woke her. Phone buzzed for SpO2 89 just before 5, back to 94 on arrival. |
| T-11 | 3W | 2026-02-06 04:15 | RR 23 notice. Pt is always 22 to 23 per his pulmonologist. Comfortable. |
| T-08 | 3W | 2026-02-06 13:30 | Gym session: PT says no readings on tablet until back on unit. |
| T-10 | 2E | 2026-02-06 22:50 | Family asks to keep finger sensor off at night, disturbs sleep. Explained, left on tonight. |
| T-09 | 3E | 2026-02-07 05:00 | HR low again, twice tonight. Asked charge RN if the limit can be changed for him. |
| T-09 | 3E | 2026-02-07 10:40 | Dr. Gonzalez: rate at baseline for level of injury, no treatment. |
| T-09 | 3E | 2026-02-09 03:40 | HR low notice, second tonight, 48 to 49. This is him. C6. MD aware, baseline 50s. |
| T-11 | 3W | 2026-02-09 11:40 | Coming back from gym, HR 120s on arrival, 98 within 10 min. |
| T-12 | 2W | 2026-02-11 22:30 | Restless, sitter until 0000 then camera cart not available. Bed low, mat down, bed exit watch on. |
| T-12 | 2W | 2026-02-12 01:50 | Heard thud approx 0141 from station. Found on mat L side of bed, no head strike, neuro checks at baseline. Phone notice came while I was already in the room with him. |
| T-12 | 2W | 2026-02-12 08:15 | Post-fall huddle done. Bed alarm (pressure pad) reconnected, it had been unplugged when the watch was set up. |
| T-07 | 3W | 2026-02-12 22:10 | Settled, no complaints. 2200 set done. RR 18. |
| T-07 | 3W | 2026-02-13 01:50 | Notice for RR. Pt asleep on rounds, color fine, did not wake. Had RR 18 at 2200. |
| T-07 | 3W | 2026-02-13 05:35 | CNA in for a.m. weight. Pt hot, breathing fast, slow to answer. RR 30 counted, HR 126, SpO2 86 RA on cart, T 101.9. RRT called 0540. Finger sensor found in bed linens. |
| T-07 | 3W | 2026-02-13 06:30 | To acute via EMS. Report given. Index on tablet was in the 40s, green. |
| T-14 | 3E | 2026-02-13 09:30 | Repositions self. Posture screen useful, she likes seeing it. |
| T-13 | 2E | 2026-02-14 22:00 | Darker nail polish removed before finger sensor per instructions. |
| T-13 | 2E | 2026-02-15 08:55 | Tablet: number in red after washing and dressing, back to green in 5 min. |
| T-19 | 3E | 2026-02-17 20:15 | Bowel program done. Supine then L side. |
| T-17 | 2W | 2026-02-18 20:40 | Posturing at times, patch edges lifting. Tegaderm over. |
| T-19 | 3E | 2026-02-19 03:05 | Called by pt, pounding headache, face red and sweaty, chills on arms. BP 198/106 (usual 100s/60s), HR 54. Sat up, loosened binder, found Foley tubing under leg, kinked. 600 mL out when freed. |
| T-19 | 3E | 2026-02-19 03:25 | BP 148/84, headache easing. |
| T-19 | 3E | 2026-02-19 03:50 | BP 112/66. Comfortable. Pt asks why the patch didn't pick it up. No notice on phone, tablet green all through. |
| T-19 | 3E | 2026-02-19 08:00 | Dr. Gonzalez informed on rounds. Wallet card given. |
| T-16 | 3W | 2026-02-19 15:30 | Back from HD. Patch stayed on. |
| T-17 | 2W | 2026-02-20 02:15 | Phone going most of the night for this pt, resp and bed exit. MD has PRN parameters for storming. |
| T-18 | 2E | 2026-02-20 14:30 | OT wants finger sensor off during hand therapy. Agreed. |
| T-15 | 3W | 2026-02-20 21:50 | In good spirits. 2200 set done, HR in the 70s, regular. |
| T-15 | 3W | 2026-02-21 01:27 | HR notice 138. Hx AFib. Looked in from door, asleep. Ack. |
| T-15 | 3W | 2026-02-21 05:58 | A.m. set: HR 144 irreg, BP 94/58, dizzy on sitting. Says woke around 0130 with pounding in chest and "didn't want to bother anyone". RRT 0604. Index 40-something, green. |
| T-15 | 3W | 2026-02-21 06:45 | To acute cardiology. |
| T-16 | 3W | 2026-02-21 21:35 | Notice SpO2 89, pt on R side, up to 93 when turned. |
| T-20 | 3W | 2026-02-25 09:45 | Itching at patch site, no rash. Moved. |
| T-21 | 3E | 2026-02-25 23:30 | HR 49 notice, was 46 earlier. Asleep. Baseline. |
| T-21 | 3E | 2026-02-27 05:10 | HR low notice again. Phone muted for this pt by charge RN after discussing, checking him on turns instead. |
| T-22 | 2E | 2026-02-27 10:05 | Dizzy with vestibular therapy, vitals ok on cart. |
| T-20 | 3W | 2026-02-27 22:20 | Pt says she likes that nobody wakes her up. |
| T-23 | 3W | 2026-02-27 23:15 | Finger sensor bothers her wedding finger, moved to index. |
| T-24 | 3E | 2026-02-28 02:10 | HR low notice. C5. Baseline per chart. |
| T-23 | 3W | 2026-03-01 03:25 | RR notice, 24. HOB up 30. Weight same. |
| T-24 | 3E | 2026-03-03 05:10 | 0400 turn is charted to R, posture screen shows L since just after 0200. Turned now. |

## 05\_Trial\_Epoch\_Export.csv

[Open the file](inputs/05_Trial_Epoch_Export.csv) · CSV table, 2.1 MB

| participant | epoch\_start | link | hr | rr | spo2 | skin\_temp\_c | posture | motion | tessera\_index |
|---|---|---|---|---|---|---|---|---|---|
| T-01 | 2026-01-26 14:00 | L | 75 | 17 |   | 33.5 | U | 0 | 8 |
| T-01 | 2026-01-26 14:05 | L | 76 | 14 |   | 33.5 | U | 0 | 8 |
| T-01 | 2026-01-26 14:10 | L | 73 | 20 |   | 33.5 | U | 0 | 8 |
| T-01 | 2026-01-26 14:15 | L | 74 | 16 |   | 33.5 | U | 1 | 7 |
| T-01 | 2026-01-26 14:20 | L | 77 | 21 |   | 33.5 | U | 1 | 11 |
| T-01 | 2026-01-26 14:25 | L | 75 |   |   | 33.4 | U | 0 | 11 |
| T-01 | 2026-01-26 14:30 | L | 76 |   |   | 33.4 | U | 2 | 11 |
| T-01 | 2026-01-26 14:35 | L | 76 | 12 |   | 33.4 | U | 1 | 6 |
| T-01 | 2026-01-26 14:40 | L | 72 | 20 |   | 33.5 | U | 0 | 11 |
| T-01 | 2026-01-26 14:45 | L | 75 | 21 |   | 33.6 | U | 1 | 12 |
| T-01 | 2026-01-26 14:50 | L | 73 | 20 |   | 33.6 | U | 1 | 12 |
| T-01 | 2026-01-26 14:55 | L | 73 |   |   | 33.7 | U | 0 | 10 |
| T-01 | 2026-01-26 15:00 | L | 75 | 17 |   | 33.6 | U | 0 | 8 |
| T-01 | 2026-01-26 15:05 | L | 78 | 21 |   | 33.7 | U | 0 | 13 |
| T-01 | 2026-01-26 15:10 | L | 76 | 19 |   | 33.7 | U | 1 | 12 |
| T-01 | 2026-01-26 15:15 | L | 78 | 11 |   | 33.8 | U | 0 | 10 |
| T-01 | 2026-01-26 15:20 | L | 74 | 13 |   | 33.8 | U | 0 | 11 |
| T-01 | 2026-01-26 15:25 | L | 76 | 20 |   | 33.8 | U | 1 | 15 |
| T-01 | 2026-01-26 15:30 | L | 73 |   |   | 33.8 | U | 3 | 21 |
| T-01 | 2026-01-26 15:35 | L | 72 | 14 |   | 33.9 | U | 1 | 12 |
| T-01 | 2026-01-26 15:40 | L | 78 | 17 |   | 33.9 | U | 0 | 9 |
| T-01 | 2026-01-26 15:45 | L | 77 | 17 |   | 34.0 | U | 1 | 7 |
| T-01 | 2026-01-26 15:50 | L | 75 | 13 |   | 34.0 | S | 1 | 8 |
| T-01 | 2026-01-26 15:55 | L | 78 | 14 |   | 34.0 | S | 0 | 7 |
| T-01 | 2026-01-26 16:00 | L | 73 | 14 |   | 33.9 | S | 0 | 6 |
| T-01 | 2026-01-26 16:05 | L | 74 |   |   | 33.9 | S | 2 | 9 |
| T-01 | 2026-01-26 16:10 | L | 73 |   |   | 33.9 | S | 3 | 15 |
| T-01 | 2026-01-26 16:15 | L | 69 | 26 |   | 33.9 | U | 1 | 21 |
| T-01 | 2026-01-26 16:20 | L | 74 | 16 |   | 33.8 | U | 0 | 9 |
| T-01 | 2026-01-26 16:25 | L | 69 | 14 |   | 33.9 | U | 0 | 10 |
| T-01 | 2026-01-26 16:30 | L | 70 | 19 |   | 33.9 | U | 1 | 12 |
| T-01 | 2026-01-26 16:35 | L | 72 | 16 |   | 33.8 | U | 1 | 12 |
| T-01 | 2026-01-26 16:40 | L | 70 | 19 |   | 33.8 | U | 0 | 11 |
| T-01 | 2026-01-26 16:45 | L | 67 |   |   | 33.8 | U | 2 | 8 |
| T-01 | 2026-01-26 16:50 | L | 69 |   |   | 33.8 | U | 2 | 9 |
| T-01 | 2026-01-26 16:55 | L | 67 | 19 |   | 33.8 | U | 1 | 9 |
| T-01 | 2026-01-26 17:00 | L | 69 | 17 |   | 33.7 | U | 0 | 9 |
| T-01 | 2026-01-26 17:05 | L | 70 |   |   | 33.7 | U | 2 | 8 |
| T-01 | 2026-01-26 17:10 | L | 69 | 13 |   | 33.7 | U | 1 | 7 |
| T-01 | 2026-01-26 17:15 | L | 70 |   |   | 33.7 | U | 2 | 8 |
| T-01 | 2026-01-26 17:20 | L | 68 | 19 |   | 33.8 | U | 0 | 11 |
| T-01 | 2026-01-26 17:25 | L | 69 | 15 |   | 33.8 | U | 1 | 9 |
| T-01 | 2026-01-26 17:30 | L | 72 | 24 |   | 33.8 | U | 1 | 17 |
| T-01 | 2026-01-26 17:35 | L | 71 | 22 |   | 33.8 | U | 1 | 11 |
| T-01 | 2026-01-26 17:40 | L | 70 | 16 |   | 33.7 | U | 0 | 5 |
| T-01 | 2026-01-26 17:45 | L | 71 | 17 |   | 33.7 | U | 0 | 7 |
| T-01 | 2026-01-26 17:50 | L | 68 | 16 |   | 33.7 | U | 1 | 6 |
| T-01 | 2026-01-26 17:55 | L | 69 | 21 |   | 33.6 | U | 0 | 11 |
| T-01 | 2026-01-26 18:00 | L | 68 |   |   | 33.6 | U | 3 | 18 |
| T-01 | 2026-01-26 18:05 | L | 70 | 17 |   | 33.6 | L | 0 | 7 |
| T-01 | 2026-01-26 18:10 | L | 70 | 17 |   | 33.6 | L | 0 | 7 |
| T-01 | 2026-01-26 18:15 | L | 70 | 17 |   | 33.5 | L | 0 | 8 |
| T-01 | 2026-01-26 18:20 | L | 69 |   |   | 33.4 | L | 0 | 8 |
| T-01 | 2026-01-26 18:25 | L | 70 | 17 |   | 33.5 | L | 1 | 9 |
| T-01 | 2026-01-26 18:30 | L | 72 |   |   | 33.5 | L | 3 | 15 |
| T-01 | 2026-01-26 18:35 | L | 71 |   |   | 33.5 | L | 3 | 14 |
| T-01 | 2026-01-26 18:40 | L | 73 | 18 |   | 33.6 | L | 0 | 10 |
| T-01 | 2026-01-26 18:45 | L | 72 | 18 |   | 33.5 | L | 0 | 11 |
| T-01 | 2026-01-26 18:50 | L | 71 | 18 |   | 33.5 | L | 0 | 10 |

… (48,418 more rows in the original file)

## 06\_Trial\_Notification\_Log.csv

[Open the file](inputs/06_Trial_Notification_Log.csv) · CSV table, 156 KB

| notification\_id | participant | type | value | epoch\_start | event\_time | delivered\_time | ack\_time | disposition |
|---|---|---|---|---|---|---|---|---|
| N100231 | T-02 | RR high | 26 | 2026-01-26 16:00:00 | 2026-01-26 16:05:00 | 2026-01-26 16:06:01 | 2026-01-26 16:16:59 | Up with therapy |
| N100234 | T-01 | RR high | 26 | 2026-01-26 16:15:00 | 2026-01-26 16:20:00 | 2026-01-26 16:21:12 | 2026-01-26 16:23:49 | In BR |
| N100237 | T-02 | RR high | 28 | 2026-01-26 16:30:00 | 2026-01-26 16:35:00 | 2026-01-26 16:35:59 | 2026-01-26 16:44:30 | Finger sensor loose |
| N100240 | T-02 | RR high | 23 | 2026-01-26 17:25:00 | 2026-01-26 17:30:00 | 2026-01-26 17:30:23 | 2026-01-26 17:32:50 | Up with therapy |
| N100243 | T-01 | RR high | 24 | 2026-01-26 17:30:00 | 2026-01-26 17:35:00 | 2026-01-26 17:35:29 | 2026-01-26 17:44:15 | Up with therapy |
| N100246 | T-02 | RR high | 23 | 2026-01-26 17:55:00 | 2026-01-26 18:00:00 | 2026-01-26 18:01:11 | 2026-01-26 18:04:18 | In BR |
| N100249 | T-02 | RR high | 23 | 2026-01-26 18:30:00 | 2026-01-26 18:35:00 | 2026-01-26 18:35:58 | 2026-01-26 19:13:09 | No action, value settled |
| N100252 | T-01 | HR high | 114 | 2026-01-26 21:45:00 | 2026-01-26 21:50:00 | 2026-01-26 21:50:12 | 2026-01-26 21:51:35 | Pt seen, no change |
| N100255 | T-02 | RR high | 27 | 2026-01-26 23:20:00 | 2026-01-26 23:25:00 | 2026-01-26 23:25:23 | 2026-01-26 23:26:19 | Pt repositioned |
| N100258 | T-02 | RR high | 23 | 2026-01-27 01:45:00 | 2026-01-27 01:50:00 | 2026-01-27 01:50:24 | 2026-01-27 01:50:56 | Pt repositioned |
| N100261 | T-01 | SpO2 low | 91 | 2026-01-27 02:00:00 | 2026-01-27 02:05:00 | 2026-01-27 02:05:41 | 2026-01-27 02:07:59 | Pt seen, no change |
| N100264 | T-01 | RR high | 26 | 2026-01-27 07:00:00 | 2026-01-27 07:05:00 | 2026-01-27 07:06:09 | 2026-01-27 07:07:16 | No action, value settled |
| N100267 | T-02 | RR high | 26 | 2026-01-27 07:30:00 | 2026-01-27 07:35:00 | 2026-01-27 07:35:24 | 2026-01-27 07:36:00 | In BR |
| N100270 | T-02 | RR high | 23 | 2026-01-27 08:30:00 | 2026-01-27 08:35:00 | 2026-01-27 08:35:30 | 2026-01-27 08:37:04 | Finger sensor loose |
| N100273 | T-01 | RR high | 28 | 2026-01-27 10:00:00 | 2026-01-27 10:05:00 | 2026-01-27 10:05:56 | 2026-01-27 10:23:10 | Up with therapy |
| N100276 | T-01 | RR high | 25 | 2026-01-27 10:30:00 | 2026-01-27 10:35:00 | 2026-01-27 10:36:13 | 2026-01-27 10:43:36 | Up with therapy |
| N100279 | T-02 | RR high | 23 | 2026-01-27 11:50:00 | 2026-01-27 11:55:00 | 2026-01-27 11:55:56 | 2026-01-27 11:59:51 | Up with therapy |
| N100282 | T-01 | RR high | 23 | 2026-01-27 12:20:00 | 2026-01-27 12:25:00 | 2026-01-27 12:25:53 | 2026-01-27 12:26:45 | Finger sensor loose |
| N100285 | T-01 | RR high | 24 | 2026-01-27 13:05:00 | 2026-01-27 13:10:00 | 2026-01-27 13:10:21 | 2026-01-27 13:11:57 | Up with therapy |
| N100288 | T-02 | RR high | 23 | 2026-01-27 14:00:00 | 2026-01-27 14:05:00 | 2026-01-27 14:05:36 | 2026-01-27 14:06:50 | Up with therapy |
| N100291 | T-01 | RR high | 24 | 2026-01-27 14:05:00 | 2026-01-27 14:10:00 | 2026-01-27 14:10:10 | 2026-01-27 14:16:26 | Finger sensor loose |
| N100294 | T-02 | RR high | 25 | 2026-01-27 14:45:00 | 2026-01-27 14:50:00 | 2026-01-27 14:50:09 | 2026-01-27 14:53:50 | Up with therapy |
| N100297 | T-03 | RR high | 23 | 2026-01-27 15:45:00 | 2026-01-27 15:50:00 | 2026-01-27 15:51:04 | 2026-01-27 15:54:11 | Up with therapy |
| N100300 | T-02 | RR high | 23 | 2026-01-27 15:55:00 | 2026-01-27 16:00:00 | 2026-01-27 16:00:40 | 2026-01-27 16:09:53 | Up with therapy |
| N100303 | T-04 | RR high | 24 | 2026-01-27 16:40:00 | 2026-01-27 16:45:00 | 2026-01-27 16:45:40 | 2026-01-27 16:48:44 | No action, value settled |
| N100306 | T-03 | RR high | 24 | 2026-01-27 17:05:00 | 2026-01-27 17:10:00 | 2026-01-27 17:10:16 | 2026-01-27 17:35:56 | Pt seen, no change |
| N100309 | T-04 | RR high | 24 | 2026-01-27 17:05:00 | 2026-01-27 17:10:00 | 2026-01-27 17:11:10 | 2026-01-27 17:20:31 | Up with therapy |
| N100312 | T-01 | RR high | 24 | 2026-01-27 17:30:00 | 2026-01-27 17:35:00 | 2026-01-27 17:35:38 | 2026-01-27 17:36:32 | No action, value settled |
| N100315 | T-04 | RR high | 23 | 2026-01-27 17:40:00 | 2026-01-27 17:45:00 | 2026-01-27 17:45:45 | 2026-01-27 17:49:28 | Up with therapy |
| N100318 | T-02 | RR high | 23 | 2026-01-27 18:20:00 | 2026-01-27 18:25:00 | 2026-01-27 18:26:09 | 2026-01-27 18:28:11 | Up with therapy |
| N100321 | T-02 | SpO2 low | 91 | 2026-01-27 20:35:00 | 2026-01-27 20:40:00 | 2026-01-27 20:40:58 | 2026-01-27 20:41:54 | Pt repositioned |
| N100324 | T-04 | RR high | 33 | 2026-01-28 01:40:00 | 2026-01-28 01:45:00 | 2026-01-28 01:45:45 | 2026-01-28 01:48:21 | Pt repositioned |
| N100327 | T-01 | RR high | 23 | 2026-01-28 02:35:00 | 2026-01-28 02:40:00 | 2026-01-28 02:40:30 | 2026-01-28 02:41:01 | Pt repositioned |
| N100330 | T-03 | RR high | 23 | 2026-01-28 03:55:00 | 2026-01-28 04:00:00 | 2026-01-28 04:00:35 | 2026-01-28 04:02:02 | Pt seen, no change |
| N100333 | T-02 | RR high | 25 | 2026-01-28 07:20:00 | 2026-01-28 07:25:00 | 2026-01-28 07:25:45 | 2026-01-28 07:29:51 | No action, value settled |
| N100336 | T-03 | RR high | 23 | 2026-01-28 07:40:00 | 2026-01-28 07:45:00 | 2026-01-28 07:45:23 | 2026-01-28 07:47:31 | Up with therapy |
| N100339 | T-04 | RR high | 24 | 2026-01-28 07:55:00 | 2026-01-28 08:00:00 | 2026-01-28 08:01:11 | 2026-01-28 08:05:45 | Up with therapy |
| N100342 | T-02 | RR high | 28 | 2026-01-28 08:05:00 | 2026-01-28 08:10:00 | 2026-01-28 08:10:16 | 2026-01-28 08:11:17 | Finger sensor loose |
| N100345 | T-03 | RR high | 26 | 2026-01-28 08:40:00 | 2026-01-28 08:45:00 | 2026-01-28 08:46:06 | 2026-01-28 08:55:44 | Finger sensor loose |
| N100348 | T-01 | RR high | 26 | 2026-01-28 10:15:00 | 2026-01-28 10:20:00 | 2026-01-28 10:20:44 | 2026-01-28 10:23:37 | In BR |
| N100351 | T-01 | RR high | 23 | 2026-01-28 10:50:00 | 2026-01-28 10:55:00 | 2026-01-28 10:55:30 | 2026-01-28 10:57:48 | Up with therapy |
| N100354 | T-03 | RR high | 23 | 2026-01-28 11:35:00 | 2026-01-28 11:40:00 | 2026-01-28 11:40:14 | 2026-01-28 11:43:16 | Up with therapy |
| N100357 | T-02 | RR high | 27 | 2026-01-28 12:05:00 | 2026-01-28 12:10:00 | 2026-01-28 12:10:32 | 2026-01-28 12:12:46 | Pt seen, no change |
| N100360 | T-04 | RR high | 26 | 2026-01-28 12:20:00 | 2026-01-28 12:25:00 | 2026-01-28 12:25:23 | 2026-01-28 12:26:29 | Finger sensor loose |
| N100363 | T-02 | RR high | 23 | 2026-01-28 13:50:00 | 2026-01-28 13:55:00 | 2026-01-28 13:55:42 | 2026-01-28 13:58:40 | Finger sensor loose |
| N100366 | T-01 | RR high | 24 | 2026-01-28 14:10:00 | 2026-01-28 14:15:00 | 2026-01-28 14:15:38 | 2026-01-28 14:27:03 | Up with therapy |
| N100369 | T-03 | RR high | 24 | 2026-01-28 14:20:00 | 2026-01-28 14:25:00 | 2026-01-28 14:25:27 | 2026-01-28 14:28:04 | Finger sensor loose |
| N100372 | T-02 | RR high | 23 | 2026-01-28 14:40:00 | 2026-01-28 14:45:00 | 2026-01-28 14:45:18 | 2026-01-28 14:45:54 | Up with therapy |
| N100375 | T-02 | RR high | 23 | 2026-01-28 15:05:00 | 2026-01-28 15:10:00 | 2026-01-28 15:10:53 | 2026-01-28 15:13:20 | Pt seen, no change |
| N100378 | T-03 | RR high | 25 | 2026-01-28 15:35:00 | 2026-01-28 15:40:00 | 2026-01-28 15:40:44 | 2026-01-28 15:50:57 | Up with therapy |
| N100381 | T-02 | RR high | 25 | 2026-01-28 15:35:00 | 2026-01-28 15:40:00 | 2026-01-28 15:41:10 | 2026-01-28 15:45:02 | Up with therapy |
| N100384 | T-05 | RR high | 23 | 2026-01-28 15:40:00 | 2026-01-28 15:45:00 | 2026-01-28 15:45:51 | 2026-01-28 15:47:02 | In BR |
| N100387 | T-05 | RR high | 24 | 2026-01-28 16:15:00 | 2026-01-28 16:20:00 | 2026-01-28 16:20:21 | 2026-01-28 16:32:25 | Up with therapy |
| N100390 | T-01 | RR high | 23 | 2026-01-28 16:55:00 | 2026-01-28 17:00:00 | 2026-01-28 17:00:56 | 2026-01-28 17:02:58 | Up with therapy |
| N100393 | T-05 | RR high | 27 | 2026-01-28 17:00:00 | 2026-01-28 17:05:00 | 2026-01-28 17:05:44 | 2026-01-28 17:12:39 | Finger sensor loose |
| N100396 | T-04 | RR high | 25 | 2026-01-28 17:15:00 | 2026-01-28 17:20:00 | 2026-01-28 17:21:10 | 2026-01-28 17:22:42 | In BR |
| N100399 | T-02 | RR high | 26 | 2026-01-28 17:35:00 | 2026-01-28 17:40:00 | 2026-01-28 17:40:10 | 2026-01-28 17:43:06 | Finger sensor loose |
| N100402 | T-05 | RR high | 24 | 2026-01-28 17:40:00 | 2026-01-28 17:45:00 | 2026-01-28 17:45:17 | 2026-01-28 17:46:45 | Up with therapy |
| N100405 | T-02 | RR high | 25 | 2026-01-28 18:20:00 | 2026-01-28 18:25:00 | 2026-01-28 18:25:59 | 2026-01-28 18:33:33 | Up with therapy |

… (1,239 more rows in the original file)

## 07\_Transfers\_and\_RRT\_CY2025.xlsx

[Open the file](inputs/07_Transfers_and_RRT_CY2025.xlsx) · Excel workbook, 25 KB

**Sheet: Events\_CY2025**

| Rapid response calls and unplanned acute-care transfers, 1 January to 31 December 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: event reports and chart review. The three sets shown are the last routine sets charted before the call. Reason codes are assigned by Health Information Management from the transfer form. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event no. | Call date/time | Unit | IRF admit date | IRF day | Event type | Destination | Reason code | Set 3rd last time | Set 3rd last HR | Set 3rd last RR | Set 3rd last SpO2 | Set 3rd last Temp F | Set 3rd last SBP | Set 2nd last time | Set 2nd last HR |
| RR25-001 | 2025-01-03 12:40 | 3W | 2025-01-01 | 3 | Transfer | Acute cardiology | Change in condition | 2025-01-02 13:43 | 82 | 16 | 93 | 98.2 | 131 | 2025-01-02 21:52 | 85 |
| RR25-002 | 2025-01-07 18:30 | 3W | 2024-12-28 | 11 | RRT then transfer | Acute cardiology | Cardiac | 2025-01-06 22:07 | 83 | 20 | 94 | 97.7 | 132 | 2025-01-07 05:57 | 87 |
| RR25-003 | 2025-01-08 12:10 | 3E | 2025-01-05 | 4 | RRT then transfer | Acute ICU | Respiratory | 2025-01-07 13:47 | 61 | 18 | 96 | 97.7 | 116 | 2025-01-07 21:51 | 65 |
| RR25-004 | 2025-01-09 15:40 | 3E | 2025-01-06 | 4 | RRT then transfer | Acute ICU | Respiratory | 2025-01-08 22:00 | 63 | 20 | 97 | 97.9 | 104 | 2025-01-09 06:13 | 60 |
| RR25-005 | 2025-01-11 18:35 | 2E | 2024-12-26 | 17 | Transfer | Acute ED | Surgical/ortho | 2025-01-10 21:56 | 80 | 18 | 98 | 98 | 150 | 2025-01-11 06:00 | 84 |
| RR25-006 | 2025-01-13 14:20 | 3W | 2025-01-05 | 9 | Transfer | Acute med | Other | 2025-01-12 14:07 | 70 | 18 | 95 | 98.1 | 113 | 2025-01-12 22:11 | 76 |
| RR25-007 | 2025-01-20 09:50 | 3W | 2025-01-18 | 3 | RRT then transfer | Acute ICU | Change in condition | 2025-01-19 13:56 | 91 | 18 | 95 | 97.8 | 129 | 2025-01-19 22:09 | 122 |
| RR25-008 | 2025-01-25 08:40 | 2W | 2025-01-18 | 8 | Transfer | Acute neuro | Infection/sepsis | 2025-01-24 14:00 | 88 | 18 | 98 | 98.5 | 128 | 2025-01-24 22:06 | 86 |
| RR25-009 | 2025-01-29 15:10 | 3W | 2025-01-24 | 6 | Transfer | Acute cardiology | Cardiac | 2025-01-28 14:12 | 78 | 16 | 95 | 97.8 | 126 | 2025-01-28 22:05 | 75 |
| RR25-010 | 2025-01-30 12:25 | 2E | 2025-01-26 | 5 | RRT then transfer | Acute ED | Respiratory | 2025-01-29 14:01 | 78 | 18 | 97 | 98 | 138 | 2025-01-29 21:58 | 70 |
| RR25-011 | 2025-01-31 05:05 | 3E | 2025-01-21 | 11 | RRT then transfer | Acute ED | Neuro | 2025-01-30 05:55 | 59 | 18 | 95 | 97.8 | 95 | 2025-01-30 13:51 | 58 |
| RR25-012 | 2025-02-04 13:50 | 2E | 2025-02-02 | 3 | RRT then transfer | Acute ED | Cardiac | 2025-02-03 13:43 | 68 | 20 | 98 | 98.1 | 142 | 2025-02-03 21:43 | 76 |
| RR25-013 | 2025-02-06 10:30 | 3W | 2025-02-02 | 5 | RRT then transfer | Acute ICU | Change in condition | 2025-02-05 14:10 | 75 | 18 | 94 | 98.4 | 133 | 2025-02-05 21:50 | 69 |
| RR25-014 | 2025-02-08 10:50 | 3E | 2025-02-04 | 5 | Transfer | Acute med | Lab/imaging | 2025-02-07 14:11 | 72 | 18 | 97 | 98.5 | 101 | 2025-02-07 22:02 | 71 |
| RR25-015 | 2025-02-10 13:25 | 3E | 2025-02-06 | 5 | Transfer | Acute spine | Surgical/ortho | 2025-02-09 13:52 | 63 | 16 | 97 | 97.9 | 99 | 2025-02-09 21:50 | 63 |
| RR25-016 | 2025-02-10 15:55 | 2W | 2025-01-26 | 16 | Transfer | Behavioral health | Other | 2025-02-09 21:56 | 93 | 20 | 97 | 98.3 | 125 | 2025-02-10 05:52 | 84 |
| RR25-017 | 2025-02-11 05:20 | 3W | 2025-02-05 | 7 | RRT then transfer | Acute ICU | Respiratory | 2025-02-10 06:12 | 91 | 18 | 93 | 98.4 | 133 | 2025-02-10 14:12 | 86 |
| RR25-018 | 2025-02-15 14:35 | 3E | 2025-02-09 | 7 | Transfer | Acute vascular | Lab/imaging | 2025-02-14 13:56 | 65 | 16 | 97 | 98.3 | 117 | 2025-02-14 21:44 | 67 |
| RR25-019 | 2025-02-19 03:20 | 2E | 2025-02-14 | 6 | RRT then transfer | Acute ED | Fall | 2025-02-18 05:47 | 68 | 18 | 97 | 98.3 | 137 | 2025-02-18 14:07 | 70 |
| RR25-020 | 2025-02-22 19:40 | 3W | 2025-02-20 | 3 | RRT then transfer | Acute ICU | Cardiac | 2025-02-21 21:47 | 77 | 18 | 96 | 97.6 | 137 | 2025-02-22 05:57 | 72 |
| RR25-021 | 2025-03-09 11:45 | 3W | 2025-03-03 | 7 | Transfer | Acute surgery | Lab/imaging | 2025-03-08 13:57 | 85 | 18 | 95 | 98 | 139 | 2025-03-08 22:01 | 91 |
| RR25-022 | 2025-03-15 11:30 | 2E | 2025-03-07 | 9 | Transfer | Acute neuro | Change in condition | 2025-03-14 13:44 | 90 | 20 | 98 | 97.8 | 136 | 2025-03-14 22:08 | 90 |
| RR25-023 | 2025-03-17 10:05 | 3W | 2025-03-11 | 7 | Transfer | Acute surgery | Change in condition | 2025-03-16 13:57 | 95 | 20 | 94 | 98.3 | 135 | 2025-03-16 22:05 | 91 |
| RR25-024 | 2025-03-19 00:40 | 2W | 2025-03-11 | 9 | RRT then transfer | Acute ICU | Infection/sepsis | 2025-03-18 06:15 | 90 | 18 | 95 | 97.9 | 141 | 2025-03-18 14:15 | 85 |
| RR25-025 | 2025-03-24 11:20 | 2E | 2025-03-22 | 3 | RRT then transfer | Acute cardiology | Change in condition | 2025-03-23 13:51 | 70 | 18 | 95 | 98.5 | 128 | 2025-03-23 21:48 | 74 |
| RR25-026 | 2025-03-29 13:15 | 2E | 2025-03-19 | 11 | Transfer | Acute med | Change in condition | 2025-03-28 13:53 | 80 | 18 | 98 | 98.2 | 149 | 2025-03-28 21:46 | 76 |
| RR25-027 | 2025-03-31 09:35 | 2E | 2025-03-11 | 21 | RRT then transfer | Acute stroke unit | Neuro | 2025-03-30 13:49 | 86 | 16 | 96 | 98.1 | 136 | 2025-03-30 22:01 | 96 |
| RR25-028 | 2025-04-08 21:50 | 3E | 2025-03-25 | 15 | RRT then transfer | Acute ED | Change in condition | 2025-04-07 21:44 | 75 | 20 | 95 | 98.6 | 95 | 2025-04-08 05:53 | 70 |
| RR25-029 | 2025-04-17 10:40 | 2E | 2025-04-09 | 9 | RRT then transfer | Acute ICU | Infection/sepsis | 2025-04-16 14:12 | 85 | 18 | 96 | 97.7 | 139 | 2025-04-16 21:43 | 87 |
| RR25-030 | 2025-04-18 05:58 | 3W | 2025-04-13 | 6 | RRT then transfer | Acute ICU | Change in condition | 2025-04-17 06:12 | 75 | 20 | 93 | 98.5 | 110 | 2025-04-17 14:08 | 74 |
| RR25-031 | 2025-04-19 08:20 | 3W | 2025-04-08 | 12 | RRT then transfer | Acute ED | Cardiac | 2025-04-18 13:57 | 85 | 20 | 93 | 98.3 | 137 | 2025-04-18 21:57 | 85 |
| RR25-032 | 2025-04-21 07:25 | 2W | 2025-04-20 | 2 | RRT then transfer | Acute ED | Change in condition | 2025-04-20 13:55 | 76 | 20 | 98 | 98 | 127 | 2025-04-20 22:05 | 76 |
| RR25-033 | 2025-04-24 11:15 | 3E | 2025-04-22 | 3 | RRT then transfer | Acute ICU | Respiratory | 2025-04-23 14:01 | 64 | 20 | 97 | 97.5 | 100 | 2025-04-23 21:54 | 56 |
| RR25-034 | 2025-04-26 13:40 | 2W | 2025-04-21 | 6 | Transfer | Acute neuro | Neuro | 2025-04-25 14:10 | 75 | 18 | 95 | 97.9 | 124 | 2025-04-25 21:58 | 73 |
| RR25-035 | 2025-04-30 06:10 | 3W | 2025-04-28 | 3 | RRT then transfer | Acute med | Change in condition | 2025-04-29 05:50 | 70 | 18 | 93 | 97.9 | 130 | 2025-04-29 14:08 | 76 |
| RR25-036 | 2025-05-07 01:30 | 2E | 2025-04-27 | 11 | RRT then transfer | Acute ICU | Respiratory | 2025-05-06 06:03 | 81 | 16 | 95 | 98.7 | 141 | 2025-05-06 14:05 | 77 |
| RR25-037 | 2025-05-15 12:20 | 3W | 2025-05-14 | 2 | Transfer | Acute med | Lab/imaging | 2025-05-14 13:48 | 96 | 16 | 95 | 98 | 120 | 2025-05-14 22:07 | 88 |
| RR25-038 | 2025-05-19 03:10 | 3W | 2025-05-11 | 9 | RRT then transfer | Acute ICU | Infection/sepsis | 2025-05-18 06:05 | 70 | 18 | 93 | 97.9 | 130 | 2025-05-18 13:58 | 80 |
| RR25-039 | 2025-05-22 16:55 | 3W | 2025-05-16 | 7 | Transfer | Acute vascular | Surgical/ortho | 2025-05-21 21:53 | 77 | 18 | 93 | 98.1 | 135 | 2025-05-22 06:03 | 86 |
| RR25-040 | 2025-06-03 11:20 | 3W | 2025-05-24 | 11 | Transfer | Acute ortho | Infection/sepsis | 2025-06-02 13:48 | 79 | 20 | 93 | 98 | 126 | 2025-06-02 21:54 | 71 |
| RR25-041 | 2025-06-15 00:55 | 3W | 2025-06-12 | 4 | RRT then transfer | Acute ICU | Respiratory | 2025-06-14 05:54 | 69 | 18 | 95 | 98.5 | 126 | 2025-06-14 13:46 | 77 |
| RR25-042 | 2025-06-17 12:05 | 2W | 2025-06-13 | 5 | Transfer | Acute med | Lab/imaging | 2025-06-16 13:45 | 84 | 18 | 96 | 97.9 | 147 | 2025-06-16 21:48 | 87 |
| RR25-043 | 2025-06-19 20:10 | 3W | 2025-06-10 | 10 | Transfer | Acute ED | Fall | 2025-06-18 21:53 | 77 | 16 | 95 | 98.3 | 133 | 2025-06-19 06:03 | 78 |
| RR25-044 | 2025-06-23 11:05 | 2E | 2025-06-20 | 4 | Transfer | Acute med | Lab/imaging | 2025-06-22 14:07 | 76 | 16 | 98 | 98.5 | 146 | 2025-06-22 21:55 | 73 |
| RR25-045 | 2025-06-25 10:20 | 2W | 2025-06-18 | 8 | Transfer | Acute neuro | Neuro | 2025-06-24 14:00 | 94 | 16 | 97 | 97.8 | 131 | 2025-06-24 22:14 | 86 |
| RR25-046 | 2025-06-27 18:05 | 2W | 2025-06-21 | 7 | RRT then transfer | Acute ED | Change in condition | 2025-06-26 22:09 | 84 | 16 | 97 | 98.3 | 128 | 2025-06-27 06:11 | 85 |
| RR25-047 | 2025-06-30 01:58 | 2W | 2025-06-24 | 7 | RRT then transfer | Acute ED | Fall | 2025-06-29 06:04 | 93 | 18 | 95 | 98.3 | 120 | 2025-06-29 14:08 | 93 |
| RR25-048 | 2025-07-06 06:05 | 3W | 2025-07-03 | 4 | RRT then transfer | Acute ICU | Respiratory | 2025-07-05 05:45 | 88 | 18 | 95 | 98.6 | 133 | 2025-07-05 13:42 | 82 |
| RR25-049 | 2025-07-27 05:35 | 2E | 2025-07-25 | 3 | RRT then transfer | Acute ICU | Respiratory | 2025-07-26 06:14 | 79 | 20 | 97 | 98.3 | 127 | 2025-07-26 13:58 | 78 |
| RR25-050 | 2025-07-27 13:05 | 3W | 2025-07-20 | 8 | Transfer | Acute med | Lab/imaging | 2025-07-26 13:49 | 92 | 18 | 96 | 98.1 | 138 | 2025-07-26 22:02 | 92 |
| RR25-051 | 2025-08-04 09:25 | 3E | 2025-07-31 | 5 | RRT | Stayed in house | Cardiac | 2025-08-03 13:57 | 59 | 20 | 98 | 98.2 | 108 | 2025-08-03 21:47 | 59 |
| RR25-052 | 2025-08-05 07:50 | 2E | 2025-07-25 | 12 | Transfer | Acute ED | Neuro | 2025-08-04 13:53 | 85 | 20 | 98 | 98.7 | 124 | 2025-08-04 21:43 | 78 |
| RR25-053 | 2025-08-12 16:50 | 3W | 2025-08-06 | 7 | RRT then transfer | Acute med | Infection/sepsis | 2025-08-11 22:08 | 74 | 18 | 93 | 98.4 | 126 | 2025-08-12 05:54 | 109 |
| RR25-054 | 2025-08-17 16:30 | 2W | 2025-08-11 | 7 | Transfer | Acute ED | Fall | 2025-08-16 21:58 | 85 | 18 | 98 | 98.1 | 123 | 2025-08-17 06:05 | 80 |
| RR25-055 | 2025-08-23 05:48 | 3W | 2025-08-21 | 3 | RRT then transfer | Acute ICU | Change in condition | 2025-08-22 05:55 | 80 | 20 | 93 | 98.6 | 138 | 2025-08-22 13:58 | 83 |
| RR25-056 | 2025-08-25 09:15 | 2W | 2025-08-20 | 6 | RRT then transfer | Acute ICU | Respiratory | 2025-08-24 14:15 | 82 | 20 | 95 | 98.3 | 126 | 2025-08-24 21:59 | 81 |
| RR25-057 | 2025-08-28 09:40 | 3W | 2025-08-19 | 10 | Transfer | Acute ortho | Surgical/ortho | 2025-08-27 13:53 | 83 | 18 | 95 | 98.9 | 120 | 2025-08-27 21:55 | 86 |

… (31 more rows and more columns in the original file)

## 08\_Unit\_Profile\_CY2025.xlsx

[Open the file](inputs/08_Unit_Profile_CY2025.xlsx) · Excel workbook, 10 KB

**Sheet: Census**

| Admissions and patient days by unit, CY2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| Month | Unit | Service | Licensed beds | Admissions | Patient days |
| 2025-01-01 | 2 East | Stroke | 22 | 40 | 622 |
| 2025-01-01 | 2 West | Brain injury | 12 | 21 | 316 |
| 2025-01-01 | 3 East | Spinal cord injury | 14 | 18 | 399 |
| 2025-01-01 | 3 West | Medically complex | 20 | 54 | 548 |
| 2025-02-01 | 2 East | Stroke | 22 | 39 | 563 |
| 2025-02-01 | 2 West | Brain injury | 12 | 21 | 284 |
| 2025-02-01 | 3 East | Spinal cord injury | 14 | 15 | 342 |
| 2025-02-01 | 3 West | Medically complex | 20 | 41 | 472 |
| 2025-03-01 | 2 East | Stroke | 22 | 40 | 617 |
| 2025-03-01 | 2 West | Brain injury | 12 | 19 | 320 |
| 2025-03-01 | 3 East | Spinal cord injury | 14 | 15 | 373 |
| 2025-03-01 | 3 West | Medically complex | 20 | 53 | 567 |
| 2025-04-01 | 2 East | Stroke | 22 | 35 | 537 |
| 2025-04-01 | 2 West | Brain injury | 12 | 19 | 320 |
| 2025-04-01 | 3 East | Spinal cord injury | 14 | 14 | 373 |
| 2025-04-01 | 3 West | Medically complex | 20 | 44 | 525 |
| 2025-05-01 | 2 East | Stroke | 22 | 43 | 652 |
| 2025-05-01 | 2 West | Brain injury | 12 | 22 | 338 |
| 2025-05-01 | 3 East | Spinal cord injury | 14 | 16 | 389 |
| 2025-05-01 | 3 West | Medically complex | 20 | 47 | 555 |
| 2025-06-01 | 2 East | Stroke | 22 | 45 | 556 |
| 2025-06-01 | 2 West | Brain injury | 12 | 22 | 285 |
| 2025-06-01 | 3 East | Spinal cord injury | 14 | 15 | 328 |
| 2025-06-01 | 3 West | Medically complex | 20 | 45 | 512 |
| 2025-07-01 | 2 East | Stroke | 22 | 42 | 578 |
| 2025-07-01 | 2 West | Brain injury | 12 | 23 | 294 |
| 2025-07-01 | 3 East | Spinal cord injury | 14 | 17 | 358 |
| 2025-07-01 | 3 West | Medically complex | 20 | 46 | 512 |
| 2025-08-01 | 2 East | Stroke | 22 | 43 | 636 |
| 2025-08-01 | 2 West | Brain injury | 12 | 22 | 310 |
| 2025-08-01 | 3 East | Spinal cord injury | 14 | 16 | 358 |
| 2025-08-01 | 3 West | Medically complex | 20 | 46 | 570 |
| 2025-09-01 | 2 East | Stroke | 22 | 38 | 621 |
| 2025-09-01 | 2 West | Brain injury | 12 | 21 | 306 |
| 2025-09-01 | 3 East | Spinal cord injury | 14 | 16 | 337 |
| 2025-09-01 | 3 West | Medically complex | 20 | 44 | 495 |
| 2025-10-01 | 2 East | Stroke | 22 | 39 | 571 |
| 2025-10-01 | 2 West | Brain injury | 12 | 23 | 302 |
| 2025-10-01 | 3 East | Spinal cord injury | 14 | 14 | 374 |
| 2025-10-01 | 3 West | Medically complex | 20 | 58 | 560 |
| 2025-11-01 | 2 East | Stroke | 22 | 40 | 580 |
| 2025-11-01 | 2 West | Brain injury | 12 | 21 | 336 |
| 2025-11-01 | 3 East | Spinal cord injury | 14 | 17 | 397 |
| 2025-11-01 | 3 West | Medically complex | 20 | 42 | 553 |
| 2025-12-01 | 2 East | Stroke | 22 | 45 | 621 |
| 2025-12-01 | 2 West | Brain injury | 12 | 30 | 329 |
| 2025-12-01 | 3 East | Spinal cord injury | 14 | 23 | 388 |
| 2025-12-01 | 3 West | Medically complex | 20 | 62 | 555 |

**Sheet: Staffing**

| Core staffing plan, direct care, effective 1 October 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| Unit | Shift | RN | LPN | CNA | Notes |
| 2 East | Day 0700-1900 | 4 | 1 | 3 |   |
| 2 East | Night 1900-0700 | 3 | 0 | 2 |   |
| 2 West | Day 0700-1900 | 2 | 1 | 2 | Plus sitters as ordered |
| 2 West | Night 1900-0700 | 2 | 0 | 1 | Plus sitters as ordered |
| 3 East | Day 0700-1900 | 3 | 0 | 3 |   |
| 3 East | Night 1900-0700 | 2 | 0 | 2 | Turn team 2200-0600 is the CNA pair |
| 3 West | Day 0700-1900 | 3 | 2 | 2 |   |
| 3 West | Night 1900-0700 | 2 | 1 | 2 | LPN gives scheduled meds; RNs hold phones and all assessments |
| House | Night 1900-0700 | 1 | 0 | 0 | Nursing supervisor (R. Mendez or relief). RT in house 24 h, 1 on nights. Physician on call from home 1900-0700. |

**Sheet: Patient\_Mix**

| Patient characteristics, CY2025 discharges, percent of unit unless stated |   |   |   |   |   |
|---|---|---|---|---|---|
| Characteristic | 2 East | 2 West | 3 East | 3 West | Hospital |
| Mean age, years | 70 | 46 | 45 | 74 | 64 |
| Black or African American | 29 | 24 | 31 | 25 | 27 |
| Hispanic or Latino, any race | 24 | 26 | 25 | 21 | 23 |
| Implanted pacemaker or ICD | 7 | 1 | 2 | 11 | 7 |
| LVAD | 0 | 0 | 0 | 1 | 0 |
| Beta-blocker on admission | 52 | 18 | 11 | 61 | 44 |
| COPD or home oxygen | 12 | 4 | 9 | 31 | 17 |
| Hemodialysis | 3 | 0 | 1 | 9 | 5 |
| Tracheostomy | 3 | 19 | 14 | 4 | 7 |
| Injury level T6 or above |   |   | 64 |   | 8 |
| Moved to own bed position without help | 41 | 52 | 22 | 58 | 47 |
| Current pressure injury on admission, any stage | 9 | 11 | 28 | 16 | 14 |

**Sheet: Daily\_Rhythm**

| Usual weekday, all units |   |
|---|---|
| Time | Activity |
| 0530-0630 | Morning vital-sign set, weights |
| 0700 | Nursing shift change |
| 0830-1130 | Therapy block 1 and 2 (gym, ADL suite, courtyard track, dayrooms) |
| 1200-1300 | Lunch |
| 1230-1400 | Therapy block 3 |
| 1400 | Afternoon vital-sign set |
| 1900 | Nursing shift change |
| 2130-2200 | Evening vital-sign set, settle |
| 2200-0600 | Quiet Nights |

## 09\_NUR-214\_Vital\_Signs\_and\_Escalation.docx

[Open the file](inputs/09_NUR-214_Vital_Signs_and_Escalation.docx) · Word document, 38 KB

#### Ballast Point Rehabilitation Hospital

#### NUR-214 Vital Signs and Escalation of Care

| Owner       | Director of Nursing Practice and Quality                            |
|-------------|---------------------------------------------------------------------|
| Applies to  | All inpatient units: 2 East, 2 West, 3 East, 3 West                 |
| Effective   | 1 July 2023. Reviewed 2 June 2025. Next review June 2027            |
| Approved by | L. OBrien, Chief Nursing Officer; D. Gonzalez, MD, Medical Director |

##### 1. Purpose

To set the frequency of routine vital signs, the way they are taken and recorded, and the findings that require a call for help.

##### 2. Frequency

- Routine set at 0600, 1400 and 2200: heart rate, respiratory rate, blood pressure, oral temperature, SpO2 and pain.

- First 24 hours after admission: every 4 hours while awake.

- Quiet Nights: between 2200 and 0600 patients are not woken for routine vital signs. Additional sets are taken when ordered by the physician or when the nurse judges that they are needed.

- Orthostatic blood pressure before first therapy of the day for patients on the orthostatic list.

##### 3. Method

- Respiratory rate is counted for a full 60 seconds with the patient at rest.

- Blood pressure is taken with the correct cuff size, arm supported at heart level.

- Temperature is oral unless contraindicated. Axillary and skin readings are not used for decisions about fever.

- CNAs take and chart routine sets. The RN reviews each set within 1 hour of charting.

##### 4. Escalation

Any ONE of the following, at any time, requires the RN to assess the patient and call rapid response or the on-call physician within 15 minutes:

| Finding                 | Call if                                                                        |
|-------------------------|--------------------------------------------------------------------------------|
| Heart rate              | Below 50 or above 120 per minute                                               |
| Respiratory rate        | Below 10 or above 24 per minute                                                |
| SpO2                    | Below 90%                                                                      |
| Oral temperature        | 101.0 °F or higher                                                             |
| Systolic blood pressure | Below 90 or above 180 mmHg                                                     |
| Other                   | New change in mental status, new neurological deficit, staff or family concern |

The physician may write different limits for a patient. These are entered as an order and shown on the Kardex. Medication or oxygen given for the finding does not replace the call.

##### 5. Standing laboratory orders

CBC and basic metabolic panel on admission, then Monday and Thursday at 0500. Other laboratory tests, including lactate, by individual order.

##### 6. Positioning and turning

Patients who cannot change position without help are turned at least every 2 hours in bed unless the plan of care states otherwise. Position and initials are recorded on the turn sheet. Pelvis, sacrum and heels are checked at each turn.

##### 7. Roles

Assessment, interpretation of abnormal findings and the decision to escalate are RN responsibilities. LPNs and CNAs report findings to the RN at once.

##### 8. Related policies

NUR-118 Falls Prevention; NUR-205 Rapid Response; NUR-231 Autonomic Dysreflexia; NUR-240 Pressure Injury Prevention; IM-017 Use of Patient Information for Teaching and Research

## 10\_RE\_Tessera\_IT\_review.eml

[Open the file](inputs/10_RE_Tessera_IT_review.eml) · email, 3 KB

```
From: Jennifer Pena <jpena@ballastpointrehab.org>
To: Crystal Alvarado <calvarado@ballastpointrehab.org>
Cc: Kelly Patel <kpatel@ballastpointrehab.org>
Date: Tue, 10 Mar 2026 15:22:41 -0400
Subject: RE: Tessera - IT review for the Council packet

Crystal,

Here is the IT position on Tessera for the packet. Sorry for the length.

1. Interfaces
Vital signs out of Tessera into the flowsheet: yes. Our EHR vendor has done this one before and can have it in test within about 6 weeks of an order.
ADT from the EHR to Tessera: yes, same window. We already have a feed we can point at them.
Lab results from the EHR to Tessera: not in this phase. It is a new outbound result feed and the EHR vendor will not give us a build slot before January 2027. The platform works without it, so I have left it out of the scope and the cost sheet.

2. Wireless
I walked the building with the survey tool on 20 February.

  Area                          Signal        Gateways in trial
  2 East patient rooms          good          yes
  2 West rooms 201-212          fair, drops   yes
  3 East patient rooms          good          yes
  3 West patient rooms          good          yes
  2nd and 3rd floor dayrooms    good          yes
  1st floor gym and ADL suite   none usable   no
  Courtyard walking track       none          no

2 West needs two more access points. These are in the FY27 plan (after 1 October). There is no plan for the first floor; the gym ceiling is a project of its own.

3. Phones
Nights on 3 West carry two RN phones. The LPN and CNAs do not have phones that can take the app.

4. Security review
The questionnaire came back complete. SOC 2 Type II and HITRUST are current, encryption is fine, SSO works with ours. Legal has read the BAA and has no changes. I have closed my review with no open items. Their answers refer to section 13 of the technical reference for hosting, which I have not attached because you already have it.

5. Downtime
If our network goes down the patches keep recording for 8 hours but nobody is notified of anything. Units would need a downtime procedure.

Jennifer

Jennifer Pena
Manager, IT Infrastructure and Integration
Ballast Point Rehabilitation Hospital
jpena@ballastpointrehab.org


-----Original Message-----
From: Crystal Alvarado
Sent: Thursday, March 5, 2026 9:08 AM
To: Jennifer Pena
Subject: Tessera - IT review for the Council packet

Jennifer,

Please let me have your review by the 10th. The Council will want to know which interfaces are realistic this year, where the signal is poor, and whether there is anything outstanding on security.

Thank you,
Crystal
```

## 11\_Requests\_Received\_11Mar2026.docx

[Open the file](inputs/11_Requests_Received_11Mar2026.docx) · Word document, 37 KB

#### Tessera platform: requests received before the March meeting

Collected by Crystal Alvarado, 11 March 2026. Copied as sent, lightly edited for length.

##### Request 1. Diana Gonzalez, MD, Medical Director

I should like the Index running on all four units, with a call to the on-call physician whenever it goes to 60. From home at 0300 a single number is worth more to me than a page of readings.

Please include the spinal cord unit. Those patients often cannot feel or tell us that something is wrong, so they have the most to gain from being watched continuously.

##### Request 2. Reggie Mendez, RN, Nursing Supervisor, Nights

2 West would like Bed Exit Watch to replace the pressure-pad bed alarms at night. The pads are old, they are unplugged half the time and everyone hates the noise.

My staff on 3 West told me the phones were busy during the trial. Please do not give us something that rings all night. I have one nurse per nine patients up there.

##### Request 3. Mei Harper, MSN, RN, Clinical Education

I would like to use Replay in orientation for our new graduates, and in clinical conference with the BSN students who are placed here from Hillsborough Bay College of Nursing. Real patients on our own units teach better than canned cases. I have been told by two people that HIPAA does not allow this with real patients, and I would like a clear answer.

I would also like to show two or three of the trial replays at the regional rehabilitation nursing meeting in October.

The vendor says its Learning Library could replace the vital-signs and deterioration module in our orientation. Could it?

##### Request 4. Kelly Patel, MHA, RN, Director of Nursing Operations

Our acuity tool takes the charge nurses about 25 minutes a shift. Workload View would do this automatically, and I would like to move staffing decisions to it from the new fiscal year in October.

If the 22 minutes per shift is right, I would also like to take it into account when we set CNA hours.

##### Request 5. Ama Robinson, PhD, RN, Nurse Scientist

I am preparing a study of 60 patients over 9 months: "Cardiorespiratory response to therapy intensity and next-day fatigue in inpatient rehabilitation." The main measures are respiratory rate and heart rate during therapy sessions, and overnight heart rate variability (RMSSD). A secondary question is whether the number of position changes at night is related to new pressure injury.

The platform would save us buying research-grade sensors. I need to know whether it can supply these measures for the length of the study before I write the protocol for the IRB.
