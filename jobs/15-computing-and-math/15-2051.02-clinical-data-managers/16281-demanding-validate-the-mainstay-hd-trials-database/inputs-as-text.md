# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Check\_file\_notes.eml

[Open the file](inputs/Check_file_notes.eml) · email, 1 KB

```
From: Abigail Moreno <amoreno@plattebendkidney.org>
To: Latoya Hollis <lhollis@plattebendkidney.org>
Cc: Bonnie Ray <bray@plattebendkidney.org>
Date: Fri, 06 Feb 2026 16:22:09 -0600
Subject: Check file 0.9 and test copy

Latoya,

The test copy is frozen as of today. It has the 44 paper casebooks plus Bonnie's 12.
Everything due by about 3 February has been keyed, so if it isn't in there the clinic
hasn't sent it.

To run it:

    python run_checks.py --db mainstay_test_2026-02-06.db --sql edit_checks_v0.9.sql --out findings.csv

You get a count per check on screen and the findings in the csv. The database opens
read-only. If you want to try extra cases, work on a copy of the .db and add rows there.

How the file is put together:

- The @setup blocks at the top build three temporary views that a lot of checks share
  (v_rand, v_labn, v_hd). You can add more setup blocks and the job will run them.
- Each check is one SELECT. The @ lines above it tell the job where to send the query and
  what it says.
- :asof is the extract date. On the server it will be that night's date.
- The clinic list, activation dates and holiday runs aren't in the database. Debra keeps
  those in her spreadsheet.

I'm on the billing interface from Monday until the end of the month and won't get back
to this before go-live.

Abigail
```

## Clinics\_and\_activation.xlsx

[Open the file](inputs/Clinics_and_activation.xlsx) · Excel workbook, 7 KB

**Sheet: Clinics**

| No. | Clinic | Address | Phone | Stations | Nocturnal shift |
|---|---|---|---|---|---|
| 01 | Grand Island | 2210 W Faidley Ave, Grand Island, NE 68803 | (308) 555-0110 | 28 | Yes |
| 02 | Hastings | 715 N Kansas Ave, Hastings, NE 68901 | (402) 555-0121 | 16 | No |
| 03 | Kearney | 3106 W 24th St, Kearney, NE 68845 | (308) 555-0132 | 20 | Yes |
| 04 | Broken Bow | 440 S E St, Broken Bow, NE 68822 | (308) 555-0143 | 8 | No |
| 05 | North Platte | 1001 S Cottonwood St, North Platte, NE 69101 | (308) 555-0154 | 18 | Yes |
| 06 | Ogallala | 212 E A St, Ogallala, NE 69153 | (308) 555-0165 | 8 | No |
| 07 | Sidney | 936 10th Ave, Sidney, NE 69162 | (308) 555-0176 | 8 | No |
| 08 | Panhandle | 3802 Ave B, Scottsbluff, NE 69361 | (308) 555-0187 | 14 | No |

**Sheet: Version 2.0**

| No. | Clinic | Staff trained | Version 2.0 active from | Remarks |
|---|---|---|---|---|
| 01 | Grand Island | 2025-12-04 | 2025-12-08 |   |
| 02 | Hastings | 2025-12-05 | 2025-12-10 |   |
| 03 | Kearney | 2025-12-11 | 2025-12-15 | Nocturnal staff trained separately 12 Dec |
| 04 | Broken Bow |   |   | Training set for 19 Feb. Stays on 1.0 until then |
| 05 | North Platte | 2025-12-30 | 2026-01-05 | Moved twice, flu on the unit |
| 06 | Ogallala | 2025-12-15 | 2025-12-17 |   |
| 07 | Sidney | 2026-01-08 | 2026-01-12 | Weather |
| 08 | Panhandle | 2025-12-09 | 2025-12-11 |   |

**Sheet: Holiday runs**

| Week (Sunday to Saturday) | MWF patients run | TTS patients run |
|---|---|---|
| 23 to 29 November 2025 | Sunday, Tuesday, Friday | Monday, Wednesday, Saturday |
| 21 to 27 December 2025 | Sunday, Tuesday, Friday | Monday, Wednesday, Saturday |
| 28 December 2025 to 3 January 2026 | Sunday, Tuesday, Friday | Monday, Wednesday, Saturday |

## DM\_meeting\_2026-01-30.docx

[Open the file](inputs/DM_meeting_2026-01-30.docx) · Word document, 37 KB

#### MAINSTAY-HD data management meeting

Friday 30 January 2026, 1:00 to 1:50 pm, research office and by phone

Present: Martha Begay (Director of Clinical Research, chair), Latoya Hollis (data manager), Abigail Moreno (programmer), Debra Fowler (lead research coordinator), Grace Bryant (clinic operations), Jack Castillo (research pharmacist), Soo-ah Jimenez (in-house data desk), Bonnie Ray (data coordinator). Dr. Anthony Pierce (medical monitor) sent regrets.

##### 1. Enrollment

44 participants randomized at eight clinics as of today. Kearney and Grand Island are ahead of plan, Broken Bow is behind. Debra will visit Broken Bow when they train on version 2.0.

##### 2. Go-live

The REDCap project opens to all clinics on Monday 2 March 2026. The paper casebooks for the 44 participants have been keyed into the test copy and will move across as they are, so every check will run on them the first night.

Martha wants a written recommendation before she signs the release form. Latoya to arrange.

##### 3. Number of checks

Grace has been round the clinic managers. Coordinators also work the floor, and the managers will take no more than 46 active checks going to coordinators. We have 49. This was agreed and is the limit from the first day.

Soo-ah can cover up to five checks on the in-house desk. She has three now.

No limit was set for the dosing nurses, the medical monitor or the unblinded desk, but Jack asked us to be sensible.

Martha: whatever comes out, the critical items in section 9.2 of the protocol stay covered. A check that is dropped stays in the file marked RETIRED with the reason written down somewhere.

##### 4. Nightly job

Abigail: the job script is frozen until after go-live, because IT has it on the server change list. Anything the checks need has to be in the check file. New checks take the next free number in their series, and a new series is fine if none fits.

##### 5. Testing

Bonnie has built 12 scripted casebooks, numbered 901 to 912, and starts testing on Tuesday.

##### 6. Other business

Great Plains Reference Laboratory changes its courier pick-up at Sidney to 3:30 pm from 9 February.

Paper casebook storage: Debra has the second cabinet key.

Next meeting Friday 27 February.

Notes by B. Ray

## Data\_dictionary.xlsx

[Open the file](inputs/Data_dictionary.xlsx) · Excel workbook, 10 KB

**Sheet: Tables**

| Table | Contents | Rows in test copy |
|---|---|---|
| site | One row per clinic | 8 |
| subj | One row per consented participant | 56 |
| elig | Investigator eligibility form, one row per participant | 55 |
| rand | Export from the randomization system | 59 |
| visit | One row per visit | 155 |
| hd | Dialysis session at each visit, copied from the run sheet | 137 |
| lab | Loaded weekly from Great Plains Reference Laboratory; screening results keyed by the clinic | 885 |
| dose | Study dose record, completed by the dosing nurse | 260 |
| esa | One row per study week | 420 |
| ae | One row per adverse event | 35 |
| cm | Medications taken at consent or started later | 173 |
| tx | One row per transfusion episode | 3 |
| eos | End of study, one row per participant who has left or finished | 7 |
| meta | Extract details | 3 |

**Sheet: Fields**

| Table | Field | Label | Type | Codes | Notes |
|---|---|---|---|---|---|
| site | siteid | Clinic number | text |   |   |
| site | sitename | Clinic name | text |   |   |
| site | city | City | text |   |   |
| site | opendt | Date clinic opened to enrollment | date |   |   |
| subj | subjid | Participant ID | text |   | Clinic number, hyphen, sequence. 9xx are scripted test casebooks |
| subj | siteid | Clinic | text |   |   |
| subj | sex | Sex | text | M, F |   |
| subj | brthdt | Date of birth | date |   |   |
| subj | icdt | Consent date | date |   |   |
| subj | ictm | Consent time | time |   | Written by the participant or witness on the form, clinic clock |
| subj | icver | Consent form version signed | text | 1.0, 2.0 |   |
| subj | sched | Dialysis schedule | text | MWF, TTS |   |
| subj | shift | Chair shift | text | 1, 2, 3, N | N = in-center nocturnal |
| subj | hdstdt | First hemodialysis | date |   |   |
| elig | subjid | Participant ID | text |   |   |
| elig | allmet | All criteria met | text | Y, N |   |
| elig | confdt | Date confirmed | date |   |   |
| rand | randno | Randomization number | integer |   | Used once. Released numbers stay in the export with no participant |
| rand | subjid | Participant ID | text |   |   |
| rand | rand\_dtm | Randomization date and time | datetime |   | Server stamp, research office, Grand Island |
| visit | subjid | Participant ID | text |   |   |
| visit | visit | Visit | text | W0, W4 ... W24, UNS |   |
| visit | visdt | Visit date | date |   |   |
| visit | done | Visit took place | text | Y, N |   |
| visit | ndreas | Reason not done | text |   |   |
| hd | subjid | Participant ID | text |   |   |
| hd | visit | Visit | text |   |   |
| hd | hddt | Session date | date |   | Date the run started |
| hd | sttm | Start time | time |   | Clinic clock, 24 h |
| hd | entm | End time | time |   | Clinic clock, 24 h |
| hd | prewt | Pre-dialysis weight | number |   | kg |
| hd | postwt | Post-dialysis weight | number |   | kg |
| hd | edw | Estimated dry weight | number |   | kg |
| hd | uf\_ml | Fluid removed | integer |   | mL |
| hd | bunpre | Pre-dialysis BUN | integer |   | mg/dL |
| hd | bunpost | Post-dialysis BUN | integer |   | mg/dL |
| hd | ktv | Kt/V as reported | number |   |   |
| hd | ktvmeth | Kt/V method | code | 1 = from pre and post BUN, single pool; 2 = machine online clearance |   |
| hd | txsince | Red cells transfused since the last visit | text | Y, N |   |
| lab | subjid | Participant ID | text |   |   |
| lab | visit | Visit | text | SCR, W4 ... W24, UNS |   |
| lab | lbdt | Draw date | date |   |   |
| lab | rptdt | Date reported | date |   |   |
| lab | testcd | Test | code | HGB, FERR, IRON, TIBC, TSAT, ALB |   |
| lab | orres | Result as reported | text |   | The lab reports ferritin up to 1,650 and gives anything higher as &gt;1650 |
| lab | unit | Unit | text | g/dL, ng/mL, ug/dL, % |   |
| dose | subjid | Participant ID | text |   |   |
| dose | doseno | Dose number | integer | 1 to 12 |   |
| dose | dosdt | Date of scheduled or given dose | date |   |   |
| dose | dostm | Time given | time |   | Clinic clock |
| dose | given | Given | text | Y, N |   |
| dose | reasnd | Reason not given | text |   |   |
| dose | kitno | Kit number | text |   |   |
| dose | vol\_ml | Volume given | number |   | mL |
| dose | dosby | Dosing nurse initials | text |   |   |
| esa | subjid | Participant ID | text |   |   |
| esa | weekno | Study week | integer | 1 to 24 | Week 1 starts on the day of randomization |
| esa | wkstdt | Week start | date |   |   |
| esa | noneyn | No ESA this week | text | Y, N |   |

… (32 more rows in the original file)

## Edit\_check\_spec\_v0.9.xlsx

[Open the file](inputs/Edit_check_spec_v0.9.xlsx) · Excel workbook, 13 KB

**Sheet: Checks**

| Check | Form | Fields | Finding when | Protocol section | Priority | Goes to | Query text | Added | Status |
|---|---|---|---|---|---|---|---|---|---|
| SC-01 | Demographics | brthdt, icdt | Participant is under 18 at consent | 4.1 | High | CRC | Age at consent works out under 18 (born {brthdt}, consent {icdt}). Please check both dates against source. | 2025-10-06 | Active |
| SC-02 | Consent | icdt, ictm | Consent date or time is blank | 4.3 | High | CRC | Consent date or time is blank (date {icdt}, time {ictm}). Please complete from the signed form. | 2025-10-06 | Active |
| SC-03 | Consent | icver, icdt | Consent form version signed is not the version in use. v2.0 from 24 Nov 2025, v1.0 before | 4.3 | High | CRC | Consent form version {icver} was signed {icdt}. Please check which version the participant signed. | 2025-10-06 | Active |
| SC-04 | Lab - screening | lbdt, icdt | Screening labs are dated before consent | 4.2 | High | CRC | Screening labs are dated {lbdt} and consent is dated {icdt}. Please check both dates. | 2025-10-06 | Active |
| SC-05 | Randomization | rand\_dtm, icdt, ictm | Randomization is earlier than consent | 4.3 | High | CRC | Randomization is stamped {rand\_dtm} and consent is {icdt} {ictm}. Please check the consent date and time. | 2025-10-06 | Active |
| SC-06 | Lab - screening | FERR | Screening ferritin is above the entry limit | 4.1 | High | CRC | Screening ferritin is {orres} ng/mL, above the entry limit. Please check the result and eligibility. | 2025-10-06 | Active |
| SC-07 | Lab - screening | TSAT | Screening TSAT is 30% or higher | 4.1 | High | CRC | Screening TSAT is {orres}%, which does not meet the entry criterion. Please check the result and eligibility. | 2025-10-06 | Active |
| SC-08 | Lab - screening | HGB | Screening hemoglobin is outside 9.0 to 12.0 g/dL | 4.1 | High | CRC | Screening hemoglobin is {orres} g/dL, outside the entry range. Please check the result and eligibility. | 2025-10-06 | Active |
| SC-09 | Demographics | hdstdt, icdt | On hemodialysis less than 90 days at consent | 4.1 | High | CRC | First hemodialysis {hdstdt} is less than 90 days before consent {icdt}. Please check both dates. | 2025-10-06 | Active |
| RN-01 | Eligibility | allmet, confdt | Randomized without confirmed eligibility | 4.3 | High | CRC | Participant was randomized {rand\_dtm} but eligibility is recorded as {allmet}. Please review the eligibility form. | 2025-10-06 | Active |
| RN-02 | Randomization | subjid, randno | Participant has more than one randomization number | 4.3 | High | DM | Participant has {n} randomization numbers. Check with the randomization system. | 2025-10-06 | Active |
| RN-03 | Study dose | subjid | Study dose recorded for a participant who was never randomized | 6.1 | High | UBN | Dose {doseno} dated {dosdt} is recorded for a participant ID with no randomization. Please check the ID. | 2025-10-06 | Active |
| RN-04 | Study dose | dosdt, dostm, rand\_dtm | First study dose is earlier than randomization | 6.1 | High | UBN | Dose 1 is recorded {dosdt} {dostm} and randomization is stamped {rand\_dtm}. Please check the dose date and time. | 2025-10-06 | Active |
| VS-01 | Visit | visdt | Study visit is more than 7 days from its target date | 5.1 | Medium | CRC | Visit {visit} on {visdt} is {off} days from the target date. Please check the visit date. | 2025-10-14 | Active |
| VS-02 | Visit | done, ndreas | Visit marked not done and no reason given | 5.1 | Medium | CRC | Visit {visit} is marked not done. Please give the reason. | 2025-10-14 | Active |
| VS-03 | Visit | visdt, sched | Visit was not held at the mid-week dialysis session | 5.2 | Medium | CRC | Visit {visit} on {visdt} is not the mid-week session for a {sched} schedule. Please check the visit date. | 2025-10-14 | Active |
| VS-04 | Visit | visdt | Visit date is in the future | 5.1 | Medium | CRC | Visit {visit} is dated {visdt}, which is after the date of entry. Please check the visit date. | 2025-10-14 | Active |
| VS-05 | Visit | visdt | Study visit is dated on a Sunday | 5.2 | Low | CRC | Visit {visit} is dated {visdt}, a Sunday. Please check the visit date. | 2025-10-14 | Active |
| VS-06 | Visit | visdt | Study visits are out of date order | 5.1 | Medium | CRC | Visit {visit} on {visdt} is not later than visit {pv} on {pd}. Please check both dates. | 2025-10-14 | Active |
| HD-01 | Dialysis session | sttm, entm | Session end time is not after start time | 5.3 | Medium | CRC | Session start {sttm} and end {entm} on {hddt} do not run in order. Please check both times. | 2025-10-29 | Active |
| HD-02 | Dialysis session | sttm, entm, shift | Session length is outside the usual range for the shift | 5.3 | Medium | CRC | Session on {hddt} ran {dur\_min} minutes ({sttm} to {entm}). Please confirm the start and end times. | 2025-10-29 | Active |
| HD-03 | Dialysis session | prewt, postwt | Post-dialysis weight is higher than pre-dialysis weight | 5.3 | Medium | CRC | Post-dialysis weight {postwt} kg is higher than pre-dialysis weight {prewt} kg. Please check both weights. | 2025-10-29 | Active |
| HD-04 | Dialysis session | prewt, postwt, uf\_ml | Fluid removed and weight change disagree by more than 1.5 kg | 5.3 | Medium | CRC | Fluid removed {uf\_ml} mL does not fit the weight change {prewt} to {postwt} kg. Please check all three values. | 2025-10-29 | Active |
| HD-05 | Dialysis session | prewt, postwt | Pre- or post-dialysis weight is blank | 5.3 | Medium | CRC | Pre- or post-dialysis weight is blank (pre {prewt}, post {postwt}). Please complete from the run sheet. | 2025-10-29 | Active |
| HD-06 | Dialysis session | prewt | Pre-dialysis weight changed 10% or more since the previous visit | 5.3 | Medium | CRC | Pre-dialysis weight {prewt} kg differs from {pw} kg at the previous visit. Please check the weight. | 2025-10-29 | Active |
| HD-07 | Dialysis session | bunpre, bunpost | Post-dialysis BUN is not lower than pre-dialysis BUN | 5.3 | Medium | CRC | Post-dialysis BUN {bunpost} is not lower than pre-dialysis BUN {bunpre}. Please check both results. | 2025-10-29 | Active |
| HD-08 | Dialysis session | bunpre, bunpost | Urea reduction ratio is outside 50 to 90% | 5.3 | Medium | CRC | BUN {bunpre} before and {bunpost} after gives a urea reduction of {urr}%. Please check both results. | 2025-10-29 | Active |
| HD-09 | Dialysis session | ktv, bunpre, bunpost, uf\_ml, postwt, sttm, entm | Recorded single-pool Kt/V differs by more than 0.10 from the value recalculated with the second-generation Daugirdas formula | 5.3 | High | CRC | Recorded Kt/V {ktv} does not agree with the BUNs, weight, fluid removed and session time on the form. Please check these values. | 2025-10-29 | Active |
| HD-10 | Dialysis session | ktv | Kt/V is outside 0.80 to 3.00 | 5.3 | Medium | CRC | Recorded Kt/V is {ktv}. Please check the value. | 2025-10-29 | Active |
| HD-11 | Dialysis session | uf\_ml, postwt, sttm, entm | Fluid removal rate is above 13 mL/kg/h | 5.3 | Medium | MM | Fluid removal rate on {hddt} works out at {ufr} mL/kg/h. For medical review. | 2025-10-29 | Active |
| LB-01 | Lab | HGB | Hemoglobin is outside 4.0 to 18.0 g/dL | 5.4 | Medium | CRC | Hemoglobin of {orres} g/dL on {lbdt} is outside the plausible range. Please check the result and unit. | 2025-11-05 | Active |
| LB-02 | Lab | HGB | Hemoglobin above 25, probably recorded in g/L | 5.4 | Low | CRC | Hemoglobin of {orres} on {lbdt} may be in g/L. Please check the unit. | 2025-11-05 | Active |
| LB-03 | Lab | FERR | Ferritin is outside 5 to 3,000 ng/mL | 5.4 | Medium | CRC | Ferritin of {orres} ng/mL on {lbdt} is outside the plausible range. Please check the result. | 2025-11-05 | Active |
| LB-04 | Lab | TSAT, IRON, TIBC | Reported TSAT differs by more than 2 points from iron divided by TIBC | 5.4 | Medium | CRC | TSAT of {tsat}% on {lbdt} does not agree with iron {iron} and TIBC {tibc}. Please check the three results. | 2025-11-05 | Active |
| LB-05 | Lab | HGB | Hemoglobin is above 13.0 g/dL | 6.5 | High | MM | Hemoglobin of {orres} g/dL on {lbdt} is above 13.0. For medical review of ESA dosing. | 2025-11-05 | Active |
| LB-06 | Lab | lbdt, visdt | Lab draw date is not the visit date | 5.4 | Medium | CRC | Labs for visit {visit} are dated {lbdt} and the visit is dated {visdt}. Please check both dates. | 2025-11-05 | Active |
| LB-07 | Lab | testcd | Lab panel at a completed visit is missing one or more of the six tests | 5.4 | Medium | CRC | The lab panel for visit {visit} has {n} of 6 tests. Please check whether all six were drawn. | 2025-11-05 | Active |
| LB-08 | Lab | testcd, lbdt | Same test loaded twice for the same draw date | 5.4 | Low | DM | {testcd} on {lbdt} is loaded {n} times. Check the lab load. | 2025-11-05 | Active |
| LB-09 | Lab | FERR | Ferritin is above 1,000 ng/mL | 6.5 | High | MM | Ferritin of {orres} ng/mL on {lbdt} is above 1,000. For safety review. | 2026-01-22 | Active |
| DS-01 | Study dose | given, dosdt, FERR, TSAT | Study dose was given when the hold rule was met | 6.3 | High | CRC | Dose {doseno} was given {dosdt} with ferritin {ferr} and TSAT {tsat}%. Please confirm the dose should not have been held. | 2025-11-12 | Active |
| DS-02 | Study dose | given, reasnd | Dose marked not given and no reason recorded | 6.2 | Medium | UBN | Dose {doseno} on {dosdt} is marked not given. Please give the reason. | 2025-11-12 | Active |
| DS-03 | Study dose | dosdt | Consecutive doses are less than 11 or more than 17 days apart | 6.2 | Medium | UBN | Dose {doseno} on {dosdt} is {gap} days after the previous dose on {pd}. Please check both dates. | 2025-11-12 | Active |
| DS-04 | Study dose | vol\_ml | Volume given is not 5.0 mL | 6.1 | Medium | UBN | Volume given for dose {doseno} is {vol\_ml} mL. Please check the volume. | 2025-11-12 | Active |
| DS-05 | Study dose | kitno | Same kit number recorded for more than one dose | 6.1 | High | UDM | Kit {kitno} is recorded for more than one dose, including dose {doseno}. Check against the pharmacy log. | 2025-11-12 | Active |
| DS-06 | Study dose | dosdt, eosdt | Study dose is dated after the end-of-study date | 7.1 | High | UBN | Dose {doseno} is dated {dosdt}, after end of study on {eosdt}. Please check the dose date. | 2025-11-12 | Active |
| DS-07 | Study dose | dosdt, sched | Study dose is dated on a day the participant does not dialyze | 6.2 | Medium | UBN | Dose {doseno} is dated {dosdt}, not a dialysis day for a {sched} schedule. Please check the dose date. | 2025-11-12 | Active |
| ES-01 | ESA weekly | dose, noneyn | ESA dose is blank and the week is not marked as no ESA | 5.5 | High | CRC | ESA dose for week {weekno} is blank. Please enter the dose or mark the week as no ESA given. | 2025-11-12 | Active |
| ES-02 | ESA weekly | dose, prod | Weekly epoetin alfa dose is outside 500 to 60,000 | 5.5 | High | CRC | Epoetin alfa dose for week {weekno} is {dose}. Please check the dose. | 2025-11-12 | Active |
| ES-03 | ESA weekly | weekno | More than one ESA record for the same week | 5.5 | Medium | DM | Week {weekno} has {n} ESA records. Check for a duplicate entry. | 2025-11-12 | Active |
| AE-01 | Adverse event | stdt, endt | Adverse event end date is before start date | 7.2 | Medium | CRC | {term}: end date {endt} is before start date {stdt}. Please check both dates. | 2025-11-19 | Active |
| AE-02 | Adverse event | ongo, endt | Adverse event is marked ongoing but has an end date | 7.2 | Medium | CRC | {term}: marked ongoing with an end date of {endt}. Please check. | 2025-11-19 | Active |
| AE-03 | Adverse event | ser | Serious (yes/no) is blank | 7.2 | High | CRC | {term}: the serious question is blank. Please complete. | 2025-11-19 | Active |
| AE-04 | Adverse event | hosp, ser | Event led to hospital admission but is not marked serious | 7.3 | High | CRC | {term}: participant was hospitalized. Please change serious to Yes and send an SAE report. | 2025-11-19 | Active |
| AE-05 | Adverse event | awaredtm, rptdtm | Serious adverse event was not reported within 24 hours of the clinic becoming aware | 7.3 | High | CRC | {term}: clinic aware {awaredtm}, report received {rptdtm}. Please check the times and explain any delay. | 2025-11-19 | Active |
| AE-06 | Adverse event | outc, dthdt | Event outcome is fatal but there is no death date on the end-of-study form | 7.3 | High | CRC | {term}: outcome is fatal and no date of death is recorded at end of study. Please check both forms. | 2025-11-19 | Active |
| AE-07 | Adverse event | rel | Relationship to study treatment is blank | 7.2 | Medium | CRC | {term}: relationship to study treatment is blank. Please complete. | 2025-11-19 | Active |
| AE-08 | Adverse event | stdt, icdt | Adverse event started before consent | 7.2 | Medium | CRC | {term}: start date {stdt} is before consent on {icdt}. Please check the start date or move to medical history. | 2025-11-19 | Active |
| CM-01 | Medications | cmtrt, stdt | Prohibited iron product taken after randomization | 6.4 | High | CRC | {cmtrt} started {stdt}, after randomization. Please check the medication and dates. | 2025-12-02 | Active |
| CM-02 | Medications | stdt, endt | Medication end date is before start date | 6.4 | Low | CRC | {cmtrt}: end date {endt} is before start date {stdt}. Please check both dates. | 2025-12-02 | Active |

… (4 more rows in the original file)

**Sheet: Routes**

| Code | Who receives the query | Active checks |
|---|---|---|
| CRC | Clinic research coordinator at the participant's clinic | 49 |
| UBN | Dosing nurse at the participant's clinic | 7 |
| MM | Medical monitor | 3 |
| DM | In-house data desk | 3 |
| UDM | Unblinded data desk (research pharmacist) | 1 |

**Sheet: History**

| Version | Date | By | Change |
|---|---|---|---|
| 0.5 | 2025-10-14 | L. Hollis | Screening, randomization and visit checks |
| 0.6 | 2025-11-05 | L. Hollis | Dialysis and lab checks |
| 0.7 | 2025-12-02 | L. Hollis | Doses, ESA, adverse events, medications, end of study |
| 0.8 | 2025-12-19 | L. Hollis | Limits moved to protocol 2.0 (SC-03, SC-06, DS-01) |
| 0.9 | 2026-01-28 | A. Moreno | LB-09 added at the request of the medical monitor. Query text tidied |

## Protocol\_PBKC-2025-02\_v2.0.pdf

[Open the file](inputs/Protocol_PBKC-2025-02_v2.0.pdf) · PDF, 15 KB

```
--- page 1 of 6 ---
PBKC-2025-02 MAINSTAY-HD   Protocol version 2.0   24 November 2025
Page 1
Platte Bend Kidney Care   Confidential
Maintenance iron sucrose to reduce ESA use in
adults on in-center hemodialysis
MAINSTAY-HD: a randomized, double-blind, placebo-controlled trial
Item
Detail
Protocol number
PBKC-2025-02
Version
2.0, dated 24 November 2025 (replaces 1.0, dated 12 August 2025)
Sponsor
Platte Bend Kidney Care, 2210 West Faidley Avenue, Grand Island, NE 68803
Planned enrollment
120 participants at 8 clinics
Treatment period
24 weeks from randomization
IRB
Central Plains Community IRB, approval of version 2.0 on 24 November 2025, reference
CP-25-0417-A1
Version 2.0 takes effect at each clinic on that clinic's activation date, once staff have been trained. Until then
the clinic works under version 1.0. Appendix A lists what changed.

--- page 2 of 6 ---
PBKC-2025-02 MAINSTAY-HD   Protocol version 2.0   24 November 2025
Page 2
Platte Bend Kidney Care   Confidential
1. Background
People on hemodialysis lose iron through blood left in the circuit, sampling and access bleeding. Many of
our patients receive iron only once their indices have fallen. Giving a small fixed dose on a regular schedule
may lower the amount of erythropoiesis-stimulating agent (ESA) needed to keep hemoglobin steady. ESAs
carry cardiovascular risk, so a lower dose is worth having if iron stores stay within safe limits.
2. Objectives and endpoints
Endpoint
Primary
Mean weekly ESA dose over study weeks 21 to 24, in epoetin-equivalent units, using the conversion
factors in the statistical analysis plan
Secondary
Red cell transfusions (number of units and number of participants transfused)
Secondary
Proportion of visits with hemoglobin between 10.0 and 11.5 g/dL
Safety
Serious adverse events, deaths, infections leading to admission
3. Design
Participants are randomized 1:1 to iron sucrose 100 mg or saline placebo, given during dialysis every 14
days for 24 weeks. Randomization is stratified by ESA product (short-acting or long-acting). The
randomization system is run from the research office in Grand Island.
4. Participants
4.1 Entry criteria
•
Age 18 or older on the day of consent
•
In-center hemodialysis three times a week for at least 90 days before consent
•
Receiving an ESA
•
Screening hemoglobin 9.0 to 12.0 g/dL
•
Screening ferritin no higher than 400 ng/mL
•
Screening TSAT below 30%
•
No known hypersensitivity to iron sucrose and no active infection needing IV antibiotics
4.2 Screening labs
The clinic's routine monthly labs may be used for screening if they were drawn no more than 30 days before
the date of consent. Otherwise a screening draw is done after consent. Screening iron indices are reported to
the clinic in the ordinary way, because nobody has been assigned to treatment yet.
4.3 Consent, eligibility and randomization
Consent is signed before any step done only for the study and always before randomization. The participant
signs the consent version in use at the clinic on that day. The investigator then completes the eligibility form,
and no one is randomized until it is complete and every criterion is met. Eligibility is judged against the
protocol version in use at the clinic on the day of consent. Participants already enrolled when version 2.0 is
activated are not re-screened.

--- page 3 of 6 ---
PBKC-2025-02 MAINSTAY-HD   Protocol version 2.0   24 November 2025
Page 3
Platte Bend Kidney Care   Confidential
5. Visits and measurements
5.1 Schedule
Week 0 is the day of randomization. Visits follow at weeks 4, 8, 12, 16, 20 and 24, each within 7 days either
side of the target date counted from randomization. Every scheduled visit has a visit record, including visits
that did not take place, until the participant reaches end of study.
5.2 Mid-week sessions
Pre-dialysis chemistry and weight are affected by the long weekend gap, so study visits are held at the
mid-week session: Wednesday for a Monday-Wednesday-Friday (MWF) schedule and Thursday for a
Tuesday-Thursday-Saturday (TTS) schedule. In holiday weeks the mid-week session is the middle run of the
clinics' holiday schedule.
5.3 Dialysis session
At each visit the coordinator copies start and end times, weights, fluid removed, and pre- and post-dialysis
BUN from the run sheet. Day sessions last between 2 and 6 hours. In-center nocturnal sessions, offered at
Grand Island, Kearney and North Platte, start in the evening and last between 6 and 10 hours. The session
date is the date the run started.
Kt/V is recorded as the clinic reports it: either single-pool Kt/V calculated from the BUNs, or the value from
the machine's online clearance monitor. The method is recorded with the value.
5.4 Labs
Hemoglobin, ferritin, iron, TIBC, TSAT and albumin are drawn before dialysis at every visit from week 4.
Samples go to Great Plains Reference Laboratory, Omaha. Iron indices are normally reported two working
days after the draw. Extra draws may be ordered by the research pharmacist and are labelled UNS.
5.5 ESA dose
The total ESA given in each study week is entered once a week, with product and unit. Week 1 starts on the
day of randomization. If no ESA was given the week is marked as none. Clinics have seven days after a
study week ends to enter it.
6. Study treatment
6.1 Product
Iron sucrose 100 mg in 5 mL, or 5 mL of 0.9% saline, is given into the venous line over 5 minutes. The
product is dark brown, so it is prepared and given by a dosing nurse in an opaque syringe with the line
covered. Each dose comes from its own numbered kit. The first dose is given after randomization and may
be given at the same session.
6.2 Schedule
Doses are given every 14 days, counted from the previous dose, with 3 days' leeway either side, on one of
the participant's dialysis days. The dosing nurse completes a dose record for every scheduled dose, given or
not, with a reason when it was not given.

--- page 4 of 6 ---
PBKC-2025-02 MAINSTAY-HD   Protocol version 2.0   24 November 2025
Page 4
Platte Bend Kidney Care   Confidential
6.3 Hold rule
Before each dose the dosing nurse looks up the most recent ferritin and TSAT. A result counts once it has
been reported, so the results used are the latest ones reported on a day before the dose. The dose is held if
ferritin is above 700 ng/mL or TSAT is 40% or higher. Dosing resumes when a later result is back within the
limits. The limits are those of the protocol version in use at the clinic on the day of the dose, for every
participant, whichever version they consented under.
6.4 Prohibited medicines
From randomization until end of study no iron may be given outside the study, whether intravenous, oral or
in dialysate. This includes ferric citrate, which is absorbed. Sucroferric oxyhydroxide is allowed because
very little iron is absorbed from it. A prohibited product started before randomization must be stopped by the
day before randomization.
6.5 Safety limits
•
Hemoglobin above 13.0 g/dL: the medical monitor reviews ESA dosing
•
Ferritin above 1,000 ng/mL: the research pharmacist reviews the participant the same week
•
Fluid removal above 13 mL/kg/h, on post-dialysis weight: the medical monitor reviews the dialysis
prescription
7. Safety and end of study
7.1 End of study
End of study is the week 24 visit, or the date of death, transplant, transfer to another provider, change to
home dialysis or withdrawal of consent. No study dose is given after that date.
7.2 Adverse events
Adverse events are recorded from consent to end of study with start and end dates, severity, seriousness,
outcome and relationship to study treatment. When the exact day or month is not known, UN is entered in its
place.
7.3 Serious adverse events
An event is serious if it is fatal or life-threatening, leads to or prolongs a hospital stay, causes lasting
disability, or is judged medically important. The clinic reports every serious event to the safety mailbox
within 24 hours of becoming aware of it. Every death during the study is reported as a serious adverse event
with a fatal outcome.
8. Blinding
Iron treatment changes ferritin, iron, TIBC and TSAT, so anyone who sees those results after randomization
can work out which treatment a participant is on. The following are masked from randomization until
database lock: ferritin, iron, TIBC and TSAT results, and whether or why a study dose was held.
Role
Status
Participants, investigators, clinic research coordinators, lead research
coordinator
Blinded
Medical monitor
Blinded
Director of Clinical Research
Blinded

--- page 5 of 6 ---
PBKC-2025-02 MAINSTAY-HD   Protocol version 2.0   24 November 2025
Page 5
Platte Bend Kidney Care   Confidential
Role
Status
In-house data desk, statistician
Blinded
Dosing nurses
Unblinded for their own clinic
Research pharmacist (also runs the unblinded data desk)
Unblinded, all clinics
Data manager, check programmer and tester
Work with the full data file and are
treated as unblinded
Unblinded staff do not pass masked information about any participant to blinded staff in any form.
Questions about masked data go to the dosing nurse at the clinic or to the research pharmacist. Hemoglobin
and ESA dose are not masked, because the clinics need them for routine care.
9. Data management
9.1 Systems
Clinics enter data in REDCap. An extract is made each night and programmed checks are run against it.
Findings are opened as queries the next morning and sent to the role that can answer them.
9.2 Critical data
The trial's conclusions and participants' safety rest on the items below. Each has at least one active
programmed check from the day the database opens, and the check must be able to find a missing record as
well as a wrong one wherever the table says "every".
No.
Critical item
1
Consent on the right version, and before randomization
2
Entry criteria met, and eligibility confirmed, for every randomized participant
3
Randomization before the first study dose
4
An ESA record for every study week, with a product, dose and unit that fit each other
5
A dose record for every scheduled dose, and doses held when the hold rule is met
6
Every serious adverse event reported within 24 hours; every death matched by a fatal serious adverse event
7
A transfusion record for every red cell transfusion noted at a visit
8
A visit record for every scheduled visit
9
No iron from outside the study after randomization
10
Masked data kept from blinded staff
10. Statistics
With 120 participants the trial has 85% power to detect a 25% difference in mean weekly ESA dose,
assuming a coefficient of variation of 45% on the log scale and 12% dropout. The primary analysis is by
intention to treat, using a mixed model with treatment, stratum and clinic. Missing ESA weeks are not
imputed in the primary analysis.
11. Ethics and records
The trial follows ICH E6(R3) and 21 CFR Parts 50 and 56. Paper casebooks used before the database opens
are kept with the source records for the same period as the electronic data.

--- page 6 of 6 ---
PBKC-2025-02 MAINSTAY-HD   Protocol version 2.0   24 November 2025
Page 6
Platte Bend Kidney Care   Confidential
Appendix A. Changes from version 1.0 to version 2.0
Section
Version 1.0
Version 2.0
4.1 Screening ferritin
No higher than 500 ng/mL
No higher than 400 ng/mL
5.4 Extra draws
Not described
May be ordered by the research pharmacist,
labelled UNS
6.3 Hold rule
Ferritin above 800 ng/mL or TSAT above
45%
Ferritin above 700 ng/mL or TSAT 40% or
higher
7.3 Serious events
Report by fax
Report to the safety mailbox
Consent form
Version 1.0
Version 2.0, new iron overload wording
Reason for the change: the safety board asked for tighter iron limits after its review on 6 November 2025.
No participant had been harmed.
Appendix B. Schedule of records
Record
Screen
W0
W4
W8
W12
W16
W20
W24
Consent, eligibility
X
Labs (six tests)
X
X
X
X
X
X
X
Dialysis session
X
X
X
X
X
X
X
Adverse events, medications
X
X
X
X
X
X
X
X
ESA dose
Weekly
Study dose
Every 14
days
End of study
X
```

## UAT\_log\_BRay.xlsx

[Open the file](inputs/UAT_log_BRay.xlsx) · Excel workbook, 9 KB

**Sheet: Test log**

| Check | Test casebook | What I set up | What came out | Result | Date | By | Note |
|---|---|---|---|---|---|---|---|
| SC-01 | 01-901 | Born 2010 | 01-901 listed | Pass | 2026-02-03 | BR |   |
| SC-02 |   |   |   | Not run |   |   |   |
| SC-03 | 04-911 | v1.0 form signed 8 Dec | 04-911 listed | Pass | 2026-02-03 | BR |   |
| SC-04 |   |   |   | Not run |   |   |   |
| SC-05 | 01-901 | Randomized the day before consent | 01-901 listed | Pass | 2026-02-03 | BR |   |
| SC-06 | 01-902 | Ferritin 620 | 01-902 listed | Pass | 2026-02-03 | BR |   |
| SC-07 | 01-902 | TSAT 34 | 01-902 listed | Pass | 2026-02-03 | BR |   |
| SC-08 | 01-902 | Hgb 13.4 | 01-902 listed | Pass | 2026-02-03 | BR |   |
| SC-09 | 01-902 | HD since 3 Dec 2025 | 01-902 listed | Pass | 2026-02-03 | BR |   |
| RN-01 | 01-902 | Eligibility = N, randomized anyway | 01-902 listed | Pass | 2026-02-03 | BR |   |
| RN-02 | 01-912 | Two randomization numbers | 01-912 listed | Pass | 2026-02-03 | BR |   |
| RN-03 | 03-907 | Dose 1, never randomized | Nothing came out | Open | 2026-02-03 | BR | Check the casebook loaded. Ask Abigail |
| RN-04 |   |   |   | Not run |   |   |   |
| VS-01 | 02-903 | W4 on 14 Dec | 02-903 listed | Pass | 2026-02-04 | BR |   |
| VS-02 | 02-903 | W12 not done, no reason | 02-903 listed | Pass | 2026-02-04 | BR |   |
| VS-03 | 02-903 | W4 and W8 on a Sunday and a Friday | 02-903 listed | Pass | 2026-02-04 | BR |   |
| VS-04 | 02-903 | W16 dated 4 March | 02-903 listed | Pass | 2026-02-04 | BR |   |
| VS-05 | 02-903 | W4 on a Sunday | 02-903 listed | Pass | 2026-02-04 | BR |   |
| VS-06 | 02-903 | W8 before W4 | 02-903 listed | Pass | 2026-02-04 | BR |   |
| HD-01 | 03-904 | W4 end 06:50, start 07:05 | 03-904 listed | Pass | 2026-02-04 | BR |   |
| HD-02 | 03-904 | W8 75 minutes | 03-904 listed | Pass | 2026-02-04 | BR |   |
| HD-03 |   |   |   | Not run |   |   |   |
| HD-04 |   |   |   | Not run |   |   |   |
| HD-05 | 03-904 | W8 no post weight | 03-904 listed | Pass | 2026-02-04 | BR |   |
| HD-06 |   |   |   | Not run |   |   |   |
| HD-07 | 03-904 | W4 BUNs swapped | 03-904 listed | Pass | 2026-02-04 | BR |   |
| HD-08 | 03-904 | W4 BUNs swapped | 03-904 listed | Pass | 2026-02-04 | BR |   |
| HD-09 | 03-904 | W0 Kt/V typed as 3.40 | 03-904 listed | Pass | 2026-02-04 | BR |   |
| HD-10 | 03-904 | W0 Kt/V typed as 3.40 | 03-904 listed | Pass | 2026-02-04 | BR |   |
| HD-11 |   |   |   | Not run |   |   |   |
| LB-01 | 07-910 | Hgb 118 | 07-910 listed | Pass | 2026-02-05 | BR |   |
| LB-02 | 07-910 | Hgb 118 | 07-910 listed | Pass | 2026-02-05 | BR |   |
| LB-03 | 07-910 | Ferritin 5200 | 07-910 listed | Pass | 2026-02-05 | BR |   |
| LB-04 | 07-910 | TSAT 35, iron 60, TIBC 220 | 07-910 listed | Pass | 2026-02-05 | BR |   |
| LB-05 | 07-910 | Hgb 13.6 | 07-910 listed | Pass | 2026-02-05 | BR |   |
| LB-06 |   |   |   | Not run |   |   |   |
| LB-07 |   |   |   | Not run |   |   |   |
| LB-08 |   |   |   | Not run |   |   |   |
| LB-09 | 07-910 | Ferritin 5200 | 07-910 listed | Pass | 2026-02-05 | BR |   |
| DS-01 | 02-906 | Ferritin 950 reported 5 Jan, dose 2 given 12 Jan | 02-906 listed | Pass | 2026-02-05 | BR |   |
| DS-02 | 02-906 | Dose 3 not given, no reason | 02-906 listed | Pass | 2026-02-05 | BR |   |
| DS-03 |   |   |   | Not run |   |   |   |
| DS-04 | 02-906 | Dose 4 2.5 mL | 02-906 listed | Pass | 2026-02-05 | BR |   |
| DS-05 | 02-906 | Kit K39001 twice | 02-906 listed | Pass | 2026-02-05 | BR |   |
| DS-06 | 02-906 | Dose 4 after end of study | 02-906 listed | Pass | 2026-02-05 | BR |   |
| DS-07 |   |   |   | Not run |   |   |   |
| ES-01 |   |   |   | Not run |   |   |   |
| ES-02 |   |   |   | Not run |   |   |   |
| ES-03 |   |   |   | Not run |   |   |   |
| AE-01 | 08-905 | Event 1 ends before it starts | 08-905 listed | Pass | 2026-02-05 | BR |   |
| AE-02 |   |   |   | Not run |   |   |   |
| AE-03 | 08-905 | Event 2 serious blank | 08-905 listed | Pass | 2026-02-05 | BR |   |
| AE-04 | 08-905 | Event 3 hospital, not serious | 08-905 listed | Pass | 2026-02-05 | BR |   |
| AE-05 | 08-905 | Event 4 reported three days later | 08-905 listed | Pass | 2026-02-05 | BR |   |
| AE-06 |   |   |   | Not run |   |   |   |
| AE-07 |   |   |   | Not run |   |   |   |
| AE-08 |   |   |   | Not run |   |   |   |
| CM-01 | 06-909 | Iron sucrose after randomization | 06-909 listed | Pass | 2026-02-05 | BR |   |
| CM-02 |   |   |   | Not run |   |   |   |

… (4 more rows in the original file)

**Sheet: Casebooks**

| ID | Scripted for |
|---|---|
| 01-901 | Age, consent order |
| 01-902 | Entry criteria, eligibility |
| 02-903 | Visits |
| 03-904 | Dialysis session |
| 08-905 | Adverse events |
| 02-906 | Study doses |
| 03-907 | Dose without randomization |
| 05-908 | ESA |
| 06-909 | Medications |
| 07-910 | Labs |
| 04-911 | End of study |
| 01-912 | Two randomizations, completed early |

## edit\_checks\_v0.9.sql

[Open the file](inputs/edit_checks_v0.9.sql) · SQL code, 23 KB

```
-- MAINSTAY-HD (PBKC-2025-02)  programmed checks, version 0.9
-- A. Moreno, last change 2026-01-28
-- Run by run_checks.py every night at 02:00 against the REDCap extract (SQLite).
-- The job reads the @ lines, so keep them exactly as laid out.

-- @setup v_rand - participants with a randomization number
DROP VIEW IF EXISTS v_rand;
CREATE TEMP VIEW v_rand AS
SELECT subjid, randno, rand_dtm, date(rand_dtm) AS randdt
FROM rand
WHERE subjid IS NOT NULL;

-- @setup v_labn - lab results with the result as a number (used by SC, LB and DS checks)
DROP VIEW IF EXISTS v_labn;
CREATE TEMP VIEW v_labn AS
SELECT subjid, visit, lbdt, rptdt, testcd, orres, unit, CAST(orres AS REAL) AS val
FROM lab;

-- @setup v_hd - dialysis sessions with length in minutes (used by HD checks)
DROP VIEW IF EXISTS v_hd;
CREATE TEMP VIEW v_hd AS
SELECT h.*, s.shift,
       CAST(ROUND((julianday(h.hddt || ' ' || h.entm) - julianday(h.hddt || ' ' || h.sttm)) * 1440) AS INTEGER) AS dur_min
FROM hd h
JOIN subj s ON s.subjid = h.subjid;


-- ======================================================================
-- SCREENING AND CONSENT
-- ======================================================================
-- @check  SC-01
-- @form   Demographics
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Age at consent works out under 18 (born {brthdt}, consent {icdt}). Please check both dates against source.
SELECT subjid, brthdt, icdt
FROM subj
WHERE CAST(strftime('%Y',icdt) AS INTEGER) - CAST(strftime('%Y',brthdt) AS INTEGER) < 18;

-- @check  SC-02
-- @form   Consent
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Consent date or time is blank (date {icdt}, time {ictm}). Please complete from the signed form.
SELECT subjid, icdt, ictm
FROM subj
WHERE icdt IS NULL OR ictm IS NULL;

-- @check  SC-03
-- @form   Consent
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Consent form version {icver} was signed {icdt}. Please check which version the participant signed.
SELECT subjid, icver, icdt
FROM subj
WHERE icver <> CASE WHEN icdt >= '2025-11-24' THEN '2.0' ELSE '1.0' END;

-- @check  SC-04
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening labs are dated {lbdt} and consent is dated {icdt}. Please check both dates.
SELECT DISTINCT s.subjid, l.lbdt, s.icdt
FROM subj s
JOIN lab l ON l.subjid = s.subjid AND l.visit = 'SCR'
WHERE l.lbdt < s.icdt;

-- @check  SC-05
-- @form   Randomization
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Randomization is stamped {rand_dtm} and consent is {icdt} {ictm}. Please check the consent date and time.
SELECT s.subjid, r.rand_dtm, s.icdt, s.ictm
FROM subj s
JOIN v_rand r ON r.subjid = s.subjid
WHERE datetime(r.rand_dtm) < datetime(s.icdt || ' ' || s.ictm);

-- @check  SC-06
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening ferritin is {orres} ng/mL, above the entry limit. Please check the result and eligibility.
SELECT subjid, lbdt, orres
FROM v_labn
WHERE visit = 'SCR' AND testcd = 'FERR' AND val > 400;

-- @check  SC-07
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening TSAT is {orres}%, which does not meet the entry criterion. Please check the result and eligibility.
SELECT subjid, lbdt, orres
FROM v_labn
WHERE visit = 'SCR' AND testcd = 'TSAT' AND val >= 30;

-- @check  SC-08
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening hemoglobin is {orres} g/dL, outside the entry range. Please check the result and eligibility.
SELECT subjid, lbdt, orres
FROM v_labn
WHERE visit = 'SCR' AND testcd = 'HGB' AND (val < 9.0 OR val > 12.0);

-- @check  SC-09
-- @form   Demographics
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    First hemodialysis {hdstdt} is less than 90 days before consent {icdt}. Please check both dates.
SELECT subjid, hdstdt, icdt
FROM subj
WHERE julianday(icdt) - julianday(hdstdt) < 90;


-- ======================================================================
-- RANDOMIZATION
-- ======================================================================
-- @check  RN-01
-- @form   Eligibility
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Participant was randomized {rand_dtm} but eligibility is recorded as {allmet}. Please review the eligibility form.
SELECT r.subjid, r.rand_dtm, e.allmet
FROM v_rand r
LEFT JOIN elig e ON e.subjid = r.subjid
WHERE e.allmet <> 'Y';

-- @check  RN-02
-- @form   Randomization
-- @route  DM
-- @status ACTIVE
-- @key    subjid
-- @msg    Participant has {n} randomization numbers. Check with the randomization system.
SELECT subjid, COUNT(*) AS n
FROM v_rand
GROUP BY subjid
HAVING COUNT(*) > 1;

-- @check  RN-03
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} dated {dosdt} is recorded for a participant ID with no randomization. Please check the ID.
SELECT d.subjid, d.doseno, d.dosdt
FROM dose d
WHERE d.subjid NOT IN (SELECT subjid FROM rand);

-- @check  RN-04
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose 1 is recorded {dosdt} {dostm} and randomization is stamped {rand_dtm}. Please check the dose date and time.
SELECT d.subjid, d.doseno, d.dosdt, d.dostm, r.rand_dtm
FROM dose d
JOIN v_rand r ON r.subjid = d.subjid
WHERE d.doseno = 1 AND d.given = 'Y'
  AND datetime(d.dosdt || ' ' || d.dostm) < datetime(r.rand_dtm);


-- ======================================================================
-- VISITS
-- ======================================================================
-- @check  VS-01
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is {off} days from the target date. Please check the visit date.
SELECT v.subjid, v.visit, v.visdt,
       CAST(julianday(v.visdt) - julianday(r.randdt) - 7*CAST(SUBSTR(v.visit,2) AS INTEGER) AS INTEGER) AS off
FROM visit v
JOIN v_rand r ON r.subjid = v.subjid
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y'
  AND ABS(julianday(v.visdt) - julianday(r.randdt) - 7*CAST(SUBSTR(v.visit,2) AS INTEGER)) > 7;

-- @check  VS-02
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} is marked not done. Please give the reason.
SELECT subjid, visit
FROM visit
WHERE done = 'N' AND (ndreas IS NULL OR TRIM(ndreas) = '');

-- @check  VS-03
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is not the mid-week session for a {sched} schedule. Please check the visit date.
SELECT v.subjid, v.visit, v.visdt, s.sched
FROM visit v
JOIN subj s ON s.subjid = v.subjid
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y'
  AND strftime('%w', v.visdt) <> CASE s.sched WHEN 'MWF' THEN '3' ELSE '4' END;

-- @check  VS-04
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} is dated {visdt}, which is after the date of entry. Please check the visit date.
SELECT subjid, visit, visdt
FROM visit
WHERE visdt > :asof;

-- @check  VS-05
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} is dated {visdt}, a Sunday. Please check the visit date.
SELECT subjid, visit, visdt
FROM visit
WHERE visit GLOB 'W[0-9]*' AND done = 'Y' AND strftime('%w', visdt) = '0';

-- @check  VS-06
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is not later than visit {pv} on {pd}. Please check both dates.
SELECT v.subjid, v.visit, v.visdt, p.visit AS pv, p.visdt AS pd
FROM visit v
JOIN visit p ON p.subjid = v.subjid AND p.done = 'Y' AND p.visit GLOB 'W[0-9]*'
 AND CAST(SUBSTR(p.visit,2) AS INTEGER) < CAST(SUBSTR(v.visit,2) AS INTEGER)
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y' AND v.visdt <= p.visdt;


-- ======================================================================
-- DIALYSIS SESSIONS
-- ======================================================================
-- @check  HD-01
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Session start {sttm} and end {entm} on {hddt} do not run in order. Please check both times.
SELECT subjid, visit, hddt, sttm, entm
FROM hd
WHERE entm <= sttm;

-- @check  HD-02
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Session on {hddt} ran {dur_min} minutes ({sttm} to {entm}). Please confirm the start and end times.
SELECT subjid, visit, hddt, sttm, entm, dur_min
FROM v_hd
WHERE dur_min < 120 OR dur_min > 360;

-- @check  HD-03
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Post-dialysis weight {postwt} kg is higher than pre-dialysis weight {prewt} kg. Please check both weights.
SELECT subjid, visit, prewt, postwt
FROM hd
WHERE postwt > prewt;

-- @check  HD-04
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Fluid removed {uf_ml} mL does not fit the weight change {prewt} to {postwt} kg. Please check all three values.
SELECT subjid, visit, uf_ml, prewt, postwt
FROM hd
WHERE ABS((prewt - postwt) - uf_ml / 1000.0) > 1.5;

-- @check  HD-05
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Pre- or post-dialysis weight is blank (pre {prewt}, post {postwt}). Please complete from the run sheet.
SELECT subjid, visit, prewt, postwt
FROM hd
WHERE prewt IS NULL OR postwt IS NULL;

-- @check  HD-06
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Pre-dialysis weight {prewt} kg differs from {pw} kg at the previous visit. Please check the weight.
SELECT subjid, visit, prewt, pw
FROM (SELECT subjid, visit, prewt, LAG(prewt) OVER (PARTITION BY subjid ORDER BY hddt) AS pw FROM hd)
WHERE ABS(prewt - pw) / pw >= 0.10;

-- @check  HD-07
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Post-dialysis BUN {bunpost} is not lower than pre-dialysis BUN {bunpre}. Please check both results.
SELECT subjid, visit, bunpre, bunpost
FROM hd
WHERE bunpost >= bunpre;

-- @check  HD-08
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    BUN {bunpre} before and {bunpost} after gives a urea reduction of {urr}%. Please check both results.
SELECT subjid, visit, bunpre, bunpost, ROUND(100.0 * (bunpre - bunpost) / bunpre) AS urr
FROM hd
WHERE 100.0 * (bunpre - bunpost) / bunpre NOT BETWEEN 50 AND 90;

-- @check  HD-09
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Recorded Kt/V {ktv} does not agree with the BUNs, weight, fluid removed and session time on the form. Please check these values.
SELECT subjid, visit, ktv
FROM v_hd
WHERE ABS(ktv - ( -ln(bunpost/bunpre - 0.008*dur_min)
                  + (4 - 3.5*bunpost/bunpre) * uf_ml/postwt )) > 0.10;

-- @check  HD-10
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Recorded Kt/V is {ktv}. Please check the value.
SELECT subjid, visit, ktv
FROM hd
WHERE ktv NOT BETWEEN 0.80 AND 3.00;

-- @check  HD-11
-- @form   Dialysis session
-- @route  MM
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Fluid removal rate on {hddt} works out at {ufr} mL/kg/h. For medical review.
SELECT subjid, visit, hddt, ROUND(uf_ml / (dur_min/60.0) / postwt, 1) AS ufr
FROM v_hd
WHERE uf_ml / (dur_min/60.0) / postwt > 13;


-- ======================================================================
-- LABS
-- ======================================================================
-- @check  LB-01
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} g/dL on {lbdt} is outside the plausible range. Please check the result and unit.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val NOT BETWEEN 4.0 AND 18.0;

-- @check  LB-02
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} on {lbdt} may be in g/L. Please check the unit.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val > 25;

-- @check  LB-03
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Ferritin of {orres} ng/mL on {lbdt} is outside the plausible range. Please check the result.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'FERR' AND val NOT BETWEEN 5 AND 3000;

-- @check  LB-04
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    TSAT of {tsat}% on {lbdt} does not agree with iron {iron} and TIBC {tibc}. Please check the three results.
SELECT t.subjid, t.visit, t.lbdt, t.orres AS tsat, i.orres AS iron, b.orres AS tibc
FROM v_labn t
JOIN v_labn i ON i.subjid = t.subjid AND i.lbdt = t.lbdt AND i.testcd = 'IRON'
JOIN v_labn b ON b.subjid = t.subjid AND b.lbdt = t.lbdt AND b.testcd = 'TIBC'
WHERE t.testcd = 'TSAT' AND ABS(t.val - 100.0 * i.val / b.val) > 2;

-- @check  LB-05
-- @form   Lab
-- @route  MM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} g/dL on {lbdt} is above 13.0. For medical review of ESA dosing.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val > 13.0;

-- @check  LB-06
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Labs for visit {visit} are dated {lbdt} and the visit is dated {visdt}. Please check both dates.
SELECT DISTINCT l.subjid, l.visit, l.lbdt, v.visdt
FROM lab l
JOIN visit v ON v.subjid = l.subjid AND v.visit = l.visit
WHERE l.lbdt <> v.visdt;

-- @check  LB-07
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    The lab panel for visit {visit} has {n} of 6 tests. Please check whether all six were drawn.
SELECT v.subjid, v.visit, COUNT(DISTINCT l.testcd) AS n
FROM visit v
LEFT JOIN lab l ON l.subjid = v.subjid AND l.visit = v.visit
WHERE v.done = 'Y' AND v.visit <> 'W0' AND v.visdt <= :asof
GROUP BY v.subjid, v.visit
HAVING COUNT(DISTINCT l.testcd) < 6;

-- @check  LB-08
-- @form   Lab
-- @route  DM
-- @status ACTIVE
-- @key    subjid, lbdt, testcd
-- @msg    {testcd} on {lbdt} is loaded {n} times. Check the lab load.
SELECT subjid, lbdt, testcd, COUNT(*) AS n
FROM lab
GROUP BY subjid, lbdt, testcd
HAVING COUNT(*) > 1;

-- @check  LB-09
-- @form   Lab
-- @route  MM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Ferritin of {orres} ng/mL on {lbdt} is above 1,000. For safety review.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'FERR' AND val > 1000;


-- ======================================================================
-- STUDY DOSES
-- ======================================================================
-- @check  DS-01
-- @form   Study dose
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} was given {dosdt} with ferritin {ferr} and TSAT {tsat}%. Please confirm the dose should not have been held.
SELECT d.subjid, d.doseno, d.dosdt, f.orres AS ferr, t.orres AS tsat
FROM dose d
JOIN v_labn f ON f.subjid = d.subjid AND f.testcd = 'FERR'
 AND f.lbdt = (SELECT MAX(x.lbdt) FROM lab x
               WHERE x.subjid = d.subjid AND x.testcd = 'FERR' AND x.lbdt <= d.dosdt)
JOIN v_labn t ON t.subjid = f.subjid AND t.testcd = 'TSAT' AND t.lbdt = f.lbdt
WHERE d.given = 'Y' AND (f.val > 700 OR t.val > 40);

-- @check  DS-02
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} on {dosdt} is marked not given. Please give the reason.
SELECT subjid, doseno, dosdt
FROM dose
WHERE given = 'N' AND (reasnd IS NULL OR TRIM(reasnd) = '');

-- @check  DS-03
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} on {dosdt} is {gap} days after the previous dose on {pd}. Please check both dates.
SELECT subjid, doseno, dosdt, pd, gap
FROM (SELECT subjid, doseno, dosdt, pd, CAST(julianday(dosdt) - julianday(pd) AS INTEGER) AS gap
      FROM (SELECT subjid, doseno, dosdt, LAG(dosdt) OVER (PARTITION BY subjid ORDER BY doseno) AS pd FROM dose))
WHERE gap < 11 OR gap > 17;

-- @check  DS-04
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Volume given for dose {doseno} is {vol_ml} mL. Please check the volume.
SELECT subjid, doseno, vol_ml
FROM dose
WHERE given = 'Y' AND (vol_ml IS NULL OR vol_ml <> 5.0);

-- @check  DS-05
-- @form   Study dose
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Kit {kitno} is recorded for more than one dose, including dose {doseno}. Check against the pharmacy log.
SELECT subjid, doseno, kitno
FROM dose
WHERE kitno IN (SELECT kitno FROM dose WHERE kitno IS NOT NULL GROUP BY kitno HAVING COUNT(*) > 1);

-- @check  DS-06
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} is dated {dosdt}, after end of study on {eosdt}. Please check the dose date.
SELECT d.subjid, d.doseno, d.dosdt, e.eosdt
FROM dose d
JOIN eos e ON e.subjid = d.subjid
WHERE d.dosdt > e.eosdt;

-- @check  DS-07
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} is dated {dosdt}, not a dialysis day for a {sched} schedule. Please check the dose date.
SELECT d.subjid, d.doseno, d.dosdt, s.sched
FROM dose d
JOIN subj s ON s.subjid = d.subjid
WHERE INSTR(CASE s.sched WHEN 'MWF' THEN '135' ELSE '246' END, strftime('%w', d.dosdt)) = 0;


-- ======================================================================
-- ESA
-- ======================================================================
-- @check  ES-01
-- @form   ESA weekly
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    ESA dose for week {weekno} is blank. Please enter the dose or mark the week as no ESA given.
SELECT subjid, weekno
FROM esa
WHERE COALESCE(noneyn,'N') <> 'Y' AND dose IS NULL;

-- @check  ES-02
-- @form   ESA weekly
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    Epoetin alfa dose for week {weekno} is {dose}. Please check the dose.
SELECT subjid, weekno, dose
FROM esa
WHERE prod = 'EPO' AND dose NOT BETWEEN 500 AND 60000;

-- @check  ES-03
-- @form   ESA weekly
-- @route  DM
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    Week {weekno} has {n} ESA records. Check for a duplicate entry.
SELECT subjid, weekno, COUNT(*) AS n
FROM esa
GROUP BY subjid, weekno
HAVING COUNT(*) > 1;


-- ======================================================================
-- ADVERSE EVENTS
-- ======================================================================
-- @check  AE-01
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: end date {endt} is before start date {stdt}. Please check both dates.
SELECT subjid, aeno, term, stdt, endt
FROM ae
WHERE endt < stdt;

-- @check  AE-02
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: marked ongoing with an end date of {endt}. Please check.
SELECT subjid, aeno, term, endt
FROM ae
WHERE ongo = 'Y' AND endt IS NOT NULL;

-- @check  AE-03
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: the serious question is blank. Please complete.
SELECT subjid, aeno, term
FROM ae
WHERE ser IS NULL;

-- @check  AE-04
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: participant was hospitalized. Please change serious to Yes and send an SAE report.
SELECT subjid, aeno, term
FROM ae
WHERE hosp = 'Y' AND COALESCE(ser,'N') <> 'Y';

-- @check  AE-05
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno

… (the rest is in the original file)
```

## mainstay\_test\_2026-02-06.db

[Open the file](inputs/mainstay_test_2026-02-06.db) · SQLite database, 168 KB

**Table: meta** (3 rows)

| key | value |
|---|---|
| study | PBKC-2025-02 |
| extract | test copy |
| asof | 2026-02-06 |

**Table: site** (8 rows)

| siteid | sitename | city | opendt |
|---|---|---|---|
| 01 | Grand Island | Grand Island | 2025-09-22 |
| 02 | Hastings | Hastings | 2025-09-24 |
| 03 | Kearney | Kearney | 2025-09-29 |
| 04 | Broken Bow | Broken Bow | 2025-10-14 |
| 05 | North Platte | North Platte | 2025-09-30 |
| 06 | Ogallala | Ogallala | 2025-10-06 |
| 07 | Sidney | Sidney | 2025-10-06 |
| 08 | Panhandle | Scottsbluff | 2025-10-08 |

**Table: subj** (56 rows)

| subjid | siteid | sex | brthdt | icdt | ictm | icver | sched | shift | hdstdt |
|---|---|---|---|---|---|---|---|---|---|
| 01-001 | 01 | M | 1987-07-18 | 2025-10-03 | 20:51 | 1.0 | MWF | N | 2020-02-01 |
| 01-002 | 01 | M | 1955-11-08 | 2025-10-13 | 06:39 | 1.0 | MWF | 1 | 2020-03-03 |
| 01-003 | 01 | M | 1973-01-14 | 2025-10-16 | 11:11 | 1.0 | TTS | 2 | 2023-03-17 |
| 01-004 | 01 | F | 1950-06-12 | 2025-10-29 | 04:51 | 1.0 | MWF | 1 | 2024-10-05 |
| 01-005 | 01 | F | 1943-04-08 | 2025-11-04 | 16:33 | 1.0 | TTS | 3 | 2024-06-13 |
| 01-006 | 01 | F | 1951-01-13 | 2025-11-10 | 20:41 | 1.0 | MWF | N | 2018-12-15 |
| 01-007 | 01 | M | 1951-10-04 | 2025-12-02 | 06:20 | 1.0 | TTS | 1 | 2021-05-14 |
| 01-008 | 01 | F | 1943-03-20 | 2025-12-12 | 11:46 | 2.0 | MWF | 2 | 2024-11-08 |
| 01-009 | 01 | F | 1976-01-28 | 2025-12-16 | 11:06 | 1.0 | TTS | 2 | 2023-11-09 |
| 01-010 | 01 | M | 1979-07-02 | 2026-01-09 | 17:01 | 2.0 | MWF | 3 | 2018-12-11 |
| 01-901 | 01 | F | 2010-05-04 | 2026-01-15 | 09:00 | 2.0 | MWF | 1 | 2024-03-01 |
| 01-902 | 01 | F | 1960-02-02 | 2026-01-12 | 08:00 | 2.0 | MWF | 1 | 2025-12-03 |
| 01-912 | 01 | F | 1949-03-03 | 2025-12-15 | 08:00 | 2.0 | MWF | 1 | 2022-06-05 |
| 02-001 | 02 | F | 1988-05-02 | 2025-10-07 | 06:52 | 1.0 | TTS | 1 | 2019-03-24 |
| 02-002 | 02 | F | 1980-11-18 | 2025-11-03 | 11:11 | 1.0 | MWF | 2 | 2024-04-12 |

… (41 more rows in the original file)

**Table: elig** (55 rows)

| subjid | allmet | confdt |
|---|---|---|
| 01-001 | Y | 2025-10-07 |
| 01-002 | Y | 2025-10-14 |
| 01-003 | Y | 2025-10-22 |
| 01-004 | Y | 2025-10-29 |
| 01-005 | Y | 2025-11-05 |
| 01-006 | Y | 2025-11-11 |
| 01-007 | Y | 2025-12-03 |
| 01-008 | Y | 2025-12-16 |
| 01-009 | Y | 2025-12-17 |
| 01-010 | Y | 2026-01-13 |
| 02-001 | Y | 2025-10-08 |
| 02-002 | Y | 2025-11-04 |
| 02-003 | Y | 2025-11-12 |
| 02-004 | Y | 2025-12-02 |
| 02-005 | Y | 2025-12-17 |

… (40 more rows in the original file)

**Table: rand** (59 rows)

| randno | subjid | rand\_dtm |
|---|---|---|
| 1001 | 01-001 | 2025-10-08 20:40:28 |
| 1002 | 05-001 | 2025-10-09 06:13:26 |
| 1003 | 02-001 | 2025-10-09 06:25:42 |
| 1004 | 01-002 | 2025-10-15 06:19:11 |
| 1005 | 02-903 | 2025-10-15 07:00:00 |
| 1006 | 07-001 | 2025-10-15 07:22:48 |
| 1007 | 03-001 | 2025-10-15 20:34:40 |
| 1008 | 08-001 | 2025-10-22 07:30:18 |
| 1009 | 06-001 | 2025-10-23 07:04:31 |
| 1010 | 01-003 | 2025-10-23 10:39:35 |
| 1011 | 01-004 | 2025-10-29 06:06:42 |
| 1012 | 05-002 | 2025-10-29 20:30:29 |
| 1013 | 08-002 | 2025-10-30 12:27:18 |
| 1014 | 03-002 | 2025-10-30 16:20:15 |
| 1015 | 06-002 | 2025-11-05 07:55:02 |

… (44 more rows in the original file)

**Table: visit** (155 rows)

| subjid | visit | visdt | done | ndreas |
|---|---|---|---|---|
| 01-001 | W0 | 2025-10-08 | Y |   |
| 01-001 | W4 | 2025-11-05 | Y |   |
| 01-001 | W8 | 2025-12-03 | Y |   |
| 01-001 | W12 | 2025-12-30 | Y |   |
| 01-001 | W16 | 2026-01-28 | Y |   |
| 01-002 | W0 | 2025-10-15 | Y |   |
| 01-002 | W4 | 2025-11-12 | Y |   |
| 01-002 | W8 | 2025-12-10 | Y |   |
| 01-002 | W12 | 2026-01-07 | Y |   |
| 01-002 | W16 | 2026-02-04 | Y |   |
| 01-003 | W0 | 2025-10-23 | Y |   |
| 01-003 | W4 | 2025-11-21 | Y |   |
| 01-003 | W8 | 2025-12-18 | Y |   |
| 01-004 | W0 | 2025-10-29 | Y |   |
| 01-004 | W4 | 2025-11-26 | Y |   |

… (140 more rows in the original file)

**Table: hd** (137 rows)

| subjid | visit | hddt | sttm | entm | prewt | postwt | edw | uf\_ml | bunpre | bunpost | ktv | ktvmeth | txsince |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-001 | W0 | 2025-10-08 | 20:29 | 03:51 | 75.4 | 73.1 | 73.1 | 2300 | 71 | 13 | 2.21 | 1 | N |
| 01-001 | W4 | 2025-11-05 | 20:25 | 04:35 | 76.8 | 73.5 | 73.1 | 3400 | 59 | 10 | 2.39 | 1 | N |
| 01-001 | W8 | 2025-12-03 | 20:17 | 03:42 | 74.9 | 73.2 | 73.1 | 1700 | 59 | 12 | 2.04 | 1 | N |
| 01-001 | W12 | 2025-12-30 | 20:17 | 04:03 | 75.1 | 72.8 | 73.1 | 2000 | 44 | 9 | 2.06 | 1 | N |
| 01-001 | W16 | 2026-01-28 | 20:39 | 04:18 | 76.4 | 73.3 | 73.1 | 3000 | 48 | 10 | 2.03 | 1 | N |
| 01-002 | W0 | 2025-10-15 | 06:13 | 10:13 | 82 | 78.7 | 78.8 | 3000 | 76 | 22 | 1.44 | 1 | N |
| 01-002 | W4 | 2025-11-12 | 06:24 | 10:09 | 80.8 | 78.6 | 78.2 | 2200 | 51 | 14 | 1.48 | 1 | N |
| 01-002 | W8 | 2025-12-10 | 06:01 | 09:21 | 81.7 | 78.4 | 78.2 | 3000 | 66 | 21 | 1.32 | 1 | N |
| 01-002 | W12 | 2026-01-07 | 06:09 | 10:07 | 82 | 78.6 | 78.2 | 3300 | 63 | 16 | 1.61 | 1 | N |
| 01-002 | W16 | 2026-02-04 | 06:21 | 10:08 | 80.3 | 77.8 | 77.8 | 2300 | 69 | 19 | 1.49 | 1 | N |
| 01-003 | W0 | 2025-10-23 | 10:31 | 14:06 | 73.4 | 70.4 | 70.4 | 3000 | 60 | 18 | 1.44 | 1 | N |
| 01-003 | W4 | 2025-11-21 | 10:33 | 14:00 | 73 | 69.8 | 69.8 | 2900 | 54 | 16 | 1.46 | 1 | N |
| 01-003 | W8 | 2025-12-18 | 10:31 | 14:31 | 72.9 | 70.2 | 69.8 | 2500 | 82 | 21 | 1.58 | 1 | N |
| 01-004 | W0 | 2025-10-29 | 05:56 | 09:32 | 101.3 | 99.2 | 99.5 | 2200 | 70 | 20 | 1.41 | 1 | N |
| 01-004 | W4 | 2025-11-26 | 05:53 | 09:15 | 101.8 | 99.2 | 99.5 | 2500 | 74 | 22 | 1.37 | 1 | N |

… (122 more rows in the original file)

**Table: lab** (885 rows)

| subjid | visit | lbdt | rptdt | testcd | orres | unit |
|---|---|---|---|---|---|---|
| 01-001 | SCR | 2025-09-26 | 2025-09-29 | HGB | 10.7 | g/dL |
| 01-001 | SCR | 2025-09-26 | 2025-09-29 | FERR | 212 | ng/mL |
| 01-001 | SCR | 2025-09-26 | 2025-09-29 | IRON | 49 | ug/dL |
| 01-001 | SCR | 2025-09-26 | 2025-09-29 | TIBC | 274 | ug/dL |
| 01-001 | SCR | 2025-09-26 | 2025-09-29 | TSAT | 18 | % |
| 01-001 | SCR | 2025-09-26 | 2025-09-29 | ALB | 3.8 | g/dL |
| 01-001 | W4 | 2025-11-05 | 2025-11-07 | HGB | 10.4 | g/dL |
| 01-001 | W4 | 2025-11-05 | 2025-11-07 | FERR | 295 | ng/mL |
| 01-001 | W4 | 2025-11-05 | 2025-11-07 | IRON | 37 | ug/dL |
| 01-001 | W4 | 2025-11-05 | 2025-11-07 | TIBC | 197 | ug/dL |
| 01-001 | W4 | 2025-11-05 | 2025-11-07 | TSAT | 19 | % |
| 01-001 | W4 | 2025-11-05 | 2025-11-07 | ALB | 3.4 | g/dL |
| 01-001 | W8 | 2025-12-03 | 2025-12-05 | HGB | 10.5 | g/dL |
| 01-001 | W8 | 2025-12-03 | 2025-12-05 | FERR | 343 | ng/mL |
| 01-001 | W8 | 2025-12-03 | 2025-12-05 | IRON | 49 | ug/dL |

… (870 more rows in the original file)

**Table: dose** (260 rows)

| subjid | doseno | dosdt | dostm | given | reasnd | kitno | vol\_ml | dosby |
|---|---|---|---|---|---|---|---|---|
| 01-001 | 1 | 2025-10-08 | 21:40 | Y |   | K40113 | 5 | JR |
| 01-001 | 2 | 2025-10-22 | 21:58 | Y |   | K40114 | 5 | TL |
| 01-001 | 3 | 2025-11-05 | 21:04 | Y |   | K40117 | 5 | TL |
| 01-001 | 4 | 2025-11-19 | 21:40 | Y |   | K40120 | 5 | JR |
| 01-001 | 5 | 2025-12-03 | 21:49 | Y |   | K40121 | 5 | TL |
| 01-001 | 6 | 2025-12-17 | 21:49 | Y |   | K40124 | 5 | JR |
| 01-001 | 7 | 2025-12-30 | 22:04 | Y |   | K40125 | 5 | JR |
| 01-001 | 8 | 2026-01-14 | 21:37 | Y |   | K40128 | 5 | MS |
| 01-001 | 9 | 2026-01-28 | 22:03 | Y |   | K40130 | 5 | TL |
| 01-002 | 1 | 2025-10-15 | 07:04 | Y |   | K40131 | 5 | MS |
| 01-002 | 2 | 2025-10-29 | 06:54 | Y |   | K40132 | 5 | MS |
| 01-002 | 3 | 2025-11-12 | 07:26 | Y |   | K40133 | 5 | JR |
| 01-002 | 4 | 2025-11-25 | 07:38 | Y |   | K40136 | 5 | JR |
| 01-002 | 5 | 2025-12-10 | 06:51 | Y |   | K40137 | 5 | TL |
| 01-002 | 6 | 2025-12-23 | 07:10 | Y |   | K40138 | 5 | JR |

… (245 more rows in the original file)

**Table: esa** (420 rows)

| subjid | weekno | wkstdt | noneyn | prod | dose | unit |
|---|---|---|---|---|---|---|
| 01-001 | 1 | 2025-10-08 | N | EPO | 15000 | U |
| 01-001 | 2 | 2025-10-15 | N | EPO | 18000 | U |
| 01-001 | 3 | 2025-10-22 | N | EPO | 18000 | U |
| 01-001 | 4 | 2025-10-29 | N | EPO | 18000 | U |
| 01-001 | 5 | 2025-11-05 | N | EPO | 21000 | U |
| 01-001 | 6 | 2025-11-12 | N | EPO | 21000 | U |
| 01-001 | 7 | 2025-11-19 | N | EPO | 21000 | U |
| 01-001 | 8 | 2025-11-26 | N | EPO | 21000 | U |
| 01-001 | 9 | 2025-12-03 | N | EPO | 21000 | U |
| 01-001 | 10 | 2025-12-10 | N | EPO | 21000 | U |
| 01-001 | 11 | 2025-12-17 | N | EPO | 21000 | U |
| 01-001 | 12 | 2025-12-24 | N | EPO | 21000 | U |
| 01-001 | 13 | 2025-12-31 | N | EPO | 18000 | U |
| 01-001 | 14 | 2026-01-07 | N | EPO | 21000 | U |
| 01-001 | 15 | 2026-01-14 | N | EPO | 21000 | U |

… (405 more rows in the original file)

**Table: ae** (35 rows)

| subjid | aeno | term | stdt | endt | ongo | sev | ser | hosp | outc | rel | awaredtm | rptdtm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-001 | 1 | Muscle cramps during dialysis | 2025-11-05 | 2025-11-05 | N | MILD | N | N | RECOVERED | N |   |   |
| 01-001 | 2 | Upper respiratory infection | 2025-12-UN | 2025-12-19 | N | MILD | N | N | RECOVERED | N |   |   |
| 01-002 | 1 | Cellulitis left leg | 2025-11-29 | 2025-12-09 | N | SEVERE | Y | Y | RECOVERED | N | 2025-12-01 09:40 | 2025-12-04 11:15 |
| 01-003 | 1 | Hypotension during dialysis | 2025-11-25 | 2025-11-25 | N | MODERATE | N | N | RECOVERED | N |   |   |
| 01-003 | 2 | Cardiac arrest | 2026-01-09 | 2026-01-09 | N | SEVERE | Y | Y | FATAL | N | 2026-01-09 15:05 | 2026-01-09 17:48 |
| 01-003 | 3 | Peripheral edema | 2025-12-11 |   | Y | MILD | N | N | NOT RECOVERED | N |   |   |
| 01-004 | 1 | Headache | 2025-12-14 | 2025-12-04 | N | MILD | N | N | RECOVERED | N |   |   |
| 01-006 | 1 | GI bleed | 2025-12-27 | 2026-01-02 | N | SEVERE | Y | Y | RECOVERED | N | 2025-12-29 20:10 | 2025-12-30 09:02 |
| 01-008 | 1 | Nausea | 2026-01-05 | 2026-01-06 | N | MILD | N | N | RECOVERED | Y |   |   |
| 02-001 | 1 | Access site infection | 2025-11-18 | 2025-12-01 | N | MODERATE | N | N | RECOVERED | N |   |   |
| 02-002 | 1 | Dizziness | 2025-11-UN | 2025-11-28 | N | MILD | N | N | RECOVERED | Y |   |   |
| 02-003 | 1 | Pneumonia | 2026-01-07 |   | Y | SEVERE | Y | Y | NOT RECOVERED | N | 2026-01-08 10:20 | 2026-01-08 14:31 |
| 02-004 | 1 | Pruritus | 2025-12-20 |   | Y | MILD | N | N | NOT RECOVERED | N |   |   |
| 02-005 | 1 | Clotted fistula, admitted for declot | 2026-01-11 | 2026-01-14 | N | SEVERE | Y | Y | RECOVERED | N | 2026-01-12 08:15 | 2026-01-13 16:40 |
| 03-001 | 1 | Fall at home | 2025-12-02 | 2025-12-02 | N | MILD | N | N | RECOVERED | N |   |   |

… (20 more rows in the original file)

**Table: cm** (173 rows)

| subjid | cmno | cmtrt | stdt | endt | indic |
|---|---|---|---|---|---|
| 01-001 | 1 | Calcium acetate 667 mg | 2023-11-03 |   | Phosphate control |
| 01-001 | 2 | Gabapentin 100 mg | 2020-04-12 |   | Neuropathy |
| 01-001 | 3 | Aspirin 81 mg | 2019-07-26 |   | CAD |
| 01-001 | 4 | Amlodipine 10 mg | 2023-07-11 |   | Hypertension |
| 01-001 | 5 | Spironolactone 25 mg | 2025-11-20 |   | Heart failure |
| 01-002 | 1 | Cinacalcet 30 mg | 2024-12-19 |   | Secondary hyperparathyroidism |
| 01-002 | 2 | Amlodipine 10 mg | 2022-12-23 |   | Hypertension |
| 01-002 | 3 | Metoprolol tartrate 25 mg | 2023-10-09 |   | Hypertension |
| 01-002 | 4 | Renal multivitamin | 2023-06-23 |   | Supplement |
| 01-002 | 5 | Calcium acetate 667 mg | 2021-08-17 |   | Phosphate control |
| 01-003 | 1 | Aspirin 81 mg | 2020-02-19 |   | CAD |
| 01-003 | 2 | Calcium acetate 667 mg | 2024-09-15 |   | Phosphate control |
| 01-003 | 3 | Cinacalcet 30 mg | 2024-07-23 |   | Secondary hyperparathyroidism |
| 01-003 | 4 | Metoprolol tartrate 25 mg | 2024-05-26 |   | Hypertension |
| 01-004 | 1 | Cinacalcet 30 mg | 2022-01-06 |   | Secondary hyperparathyroidism |

… (158 more rows in the original file)

**Table: tx** (3 rows)

| subjid | txdt | units | reason |
|---|---|---|---|
| 08-001 | 2025-12-16 | 2 | Sepsis, Hgb drop |
| 02-003 | 2026-01-08 | 1 | Hgb 7.4 |
| 05-001 | 2025-11-17 | 1 | Pulmonary edema admission |

**Table: eos** (7 rows)

| subjid | eosdt | reason | dthdt |
|---|---|---|---|
| 01-003 | 2026-01-09 | DEATH | 2026-01-09 |
| 02-003 | 2026-01-14 | DEATH | 2026-01-14 |
| 03-002 | 2025-12-30 | WITHDREW CONSENT |   |
| 05-003 | 2026-01-20 | KIDNEY TRANSPLANT |   |
| 02-906 | 2026-01-30 | OTHER |   |
| 04-911 | 2026-01-05 | DEATH |   |
| 01-912 | 2026-01-20 | COMPLETED |   |

## run\_checks.py

[Open the file](inputs/run_checks.py) · Python code, 3 KB

```
#!/usr/bin/env python3
"""MAINSTAY-HD nightly check job.

    python run_checks.py --db mainstay_test_2026-02-06.db --sql edit_checks_v0.9.sql --out findings.csv

Opens the study file read-only, runs the -- @setup blocks, then every check with
status ACTIVE, and writes one line per finding. :asof in a check is the extract
date (from the meta table) unless --asof YYYY-MM-DD is given.

Header tags read for each check:
    -- @check   ID
    -- @form    form the query is opened on
    -- @route   CRC | DM | MM | UBN | UDM
    -- @status  ACTIVE | RETIRED
    -- @key     column(s) that identify the record, comma separated
    -- @msg     query text; {column} is replaced by the value from the row
Every check returns subjid plus whatever the key and message need.
A. Moreno 11/2025
"""
import argparse, csv, math, re, sqlite3, sys
from collections import Counter

def ln(x):
    return math.log(x) if x is not None and x > 0 else None     # same as SQLite's built-in

def load(path):
    setup, checks, cur, buf = [], [], None, []
    def flush():
        body = "\n".join(buf).strip()
        if cur is not None and body:
            cur["sql"] = body
            (setup if "setup" in cur else checks).append(cur)
    for line in open(path, encoding="utf-8"):
        m = re.match(r"--\s*@(\w+)\s*(.*)", line.strip())
        if m and m.group(1) in ("check", "setup"):
            flush(); buf = []; cur = {m.group(1): m.group(2).strip()}
        elif m and cur is not None:
            cur[m.group(1)] = m.group(2).strip()
        else:
            buf.append(line.rstrip("\n"))
    flush()
    return setup, checks

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True); ap.add_argument("--sql", required=True)
    ap.add_argument("--out", default="findings.csv"); ap.add_argument("--asof")
    a = ap.parse_args()
    con = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    con.create_function("ln", 1, ln)
    asof = a.asof or con.execute("SELECT value FROM meta WHERE key='asof'").fetchone()[0]
    setup, checks = load(a.sql)
    for s in setup:
        con.executescript(s["sql"])
    rows, n, active, bad = [], Counter(), Counter(), 0
    for c in checks:
        if c.get("status") != "ACTIVE":
            continue
        active[c["route"]] += 1
        try:
            res = con.execute(c["sql"].rstrip().rstrip(";"), {"asof": asof} if ":asof" in c["sql"] else {}).fetchall()
        except sqlite3.Error as e:
            bad += 1; print(f"{c['check']}: ERROR {e}", file=sys.stderr); continue
        for r in res:
            d = dict(r)
            msg = re.sub(r"\{(\w+)\}", lambda m: str(d.get(m.group(1), "?")) if d.get(m.group(1)) is not None else "blank", c["msg"])
            key = " | ".join(str(d.get(k.strip())) for k in c["key"].split(","))
            rows.append([c["check"], c["form"], c["route"], d["subjid"], key, msg])
            n[c["check"]] += 1
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["check", "form", "route", "subjid", "key", "message"]); w.writerows(rows)
    print(f"as of {asof}   active checks: {sum(active.values())}   " + "  ".join(f"{k} {v}" for k, v in sorted(active.items())))
    for c in checks:
        if c.get("status") == "ACTIVE":
            print(f"  {c['check']:<7}{c['route']:<5}{n[c['check']]:>5}")
    print(f"findings: {len(rows)}   checks in error: {bad}")

if __name__ == "__main__":
    main()
```
