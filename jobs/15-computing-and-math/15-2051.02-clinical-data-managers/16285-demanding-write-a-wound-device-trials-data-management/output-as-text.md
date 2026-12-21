# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KMS-TOX-301\_DMP\_v1.0.docx

[Open the file](output/KMS-TOX-301_DMP_v1.0.docx) · Word document, 271 KB

**Data Management Plan KMS-TOX-301**

| **Study**       | PRAIRIE-DFU: Sorrel T-OX wearable topical oxygen for diabetic foot ulcers                                              |
|-----------------|------------------------------------------------------------------------------------------------------------------------|
| **Version**     | 1.0, August 28, 2026                                                                                                   |
| **Protocol**    | KMS-TOX-301 v2.0, July 17, 2026. IDE G260087                                                                           |
| **Read with**   | SAP v1.0; SOP-DM-004 rev 6; SOP-DM-011 rev 4; Safety Management Plan v1.0; CEC Charter v1.1; core lab SOW FRI-2026-031 |
| **Goes with**   | KMS-TOX-301 Lock Calendar v1.0 (Excel), which holds every date in this plan and recalculates them                      |
| **Prepared by** | Lead Data Manager, KMS-TOX-301                                                                                         |

#### 1. Study outline

KMS-TOX-301 is a randomized, double-blind, sham-controlled study of the T-OX unit in diabetic foot ulcers: 240 subjects, 24 US sites, up to 12 weeks of treatment, then 12 weeks of follow-up after confirmed closure. It runs under an IDE. One interim analysis may raise the sample size to no more than 320.

The primary endpoint is complete closure of the index ulcer, first seen at or before the Week 12 visit and still present at a confirmation visit 14 to 17 days later. At each of those two visits the investigator and the imaging core lab judge closure without seeing each other's answer. Where they agree, that is the status. Where they differ, the Clinical Events Committee (CEC) decides.

In this plan BD means business day: a weekday that is not a company holiday, counted from the next business day.

| **What it decides**                  | **Data**                                                                            | **Source**         |
|--------------------------------------|-------------------------------------------------------------------------------------|--------------------|
| Primary endpoint                     | Closure at the first closure visit and at the confirmation visit; the dates of both | EDC, core lab, CEC |
| Analysis by arm                      | Randomization date, area stratum, kit number                                        | IRT                |
| Per protocol group                   | Wear hours per day; major deviations                                                | Unit record, EDC   |
| Area reduction at Weeks 4 and 12     | Traced area                                                                         | Core lab           |
| Infection, osteomyelitis, amputation | Adverse event forms, then the committee's classification                            | EDC, CEC           |
| Recurrence                           | Closure at Follow-up 1, 2 and 3                                                     | EDC, core lab, CEC |
| Pain                                 | Evening diary score                                                                 | Diary              |

**Planned dates** on the August 7, 2026 forecast and 240 subjects (section 9):

| **Interim snapshot** | **DMC letter**    | **Primary lock** | **Topline**   | **Final lock**     |
|----------------------|-------------------|------------------|---------------|--------------------|
| October 21, 2027     | November 12, 2027 | May 25, 2028     | June 12, 2028 | September 27, 2028 |

#### 2. Roles, access and blinding

##### 2.1 People

| **Role**                                  | **Name**                          | **EDC access**           | **Responsibility**                                                                   |
|-------------------------------------------|-----------------------------------|--------------------------|--------------------------------------------------------------------------------------|
| Lead data manager                         | (signs in section 16)             | Full, no signature right | This plan, transfers, queries, case files, snapshot, locks, lock calendar            |
| External data manager and CEC coordinator | Charlotte OBrien                  | Read                     | Laboratory, core lab, diary and CEC files; CEC meetings                              |
| Medical coder                             | Leilani White                     | Coding                   | MedDRA and WHODrug coding, convention list                                           |
| Principal biostatistician                 | Randy Santos                      | Read                     | Populations, data review meeting, analysis. Receives arm data after the primary lock |
| Statistical programmer                    | One person, named by Randy Santos | Read                     | Analysis programs. Receives arm data after the primary lock                          |
| Medical monitor; owner of Device Safety   | Fatima Wheeler, MD                | Read                     | Safety review, coding approval, SafeLedger                                           |
| Director, Clinical Operations             | Ruth Hamilton                     | Read, monitor            | Sites, monitors, source verification, forecast, IRT contact                          |
| VP, Clinical Affairs                      | Keisha Shaw                       | Read                     | Receives the DMC letter; approves unlocks and spending                               |
| T-OX engineering (unblinded)              | Thuy Day and the staff she names  | None                     | Downloads returned units, keeps the build list, prepares the unit files              |
| Statistical center (unblinded)            | Larkspur Statistical Services     | None                     | Closed reports to the DMC                                                            |
| IRT provider (unblinded)                  | TrialGate                         | None                     | Randomization, kits; holds the randomization list                                    |
| Budget                                    | Terrence Vandenberg               | None                     | Expedite allowance, line 4420                                                        |

Kanopolis staff can be reached at first initial and surname, for example cobrien@kanopolismed.com. The Device Safety mailbox is devicesafety@kanopolismed.com. Contact TrialGate through Ruth Hamilton, and Republic River, Flint Ridge, DayPage and the CEC through Charlotte OBrien.

##### 2.2 Who can read what

SOP-DM-004 A6 opens study transfer folders to the whole team unless the plan sets a narrower list. This plan sets one. The lead data manager checks the access lists each quarter and before each lock.

| **Data**                                                         | **Sites**             | **Clinical Ops, monitors** | **Lead DM, external data** | **Coder** | **Biostatistics**         | **Medical monitor, Device Safety** |
|------------------------------------------------------------------|-----------------------|----------------------------|----------------------------|-----------|---------------------------|------------------------------------|
| EDC                                                              | Own site              | Yes                        | Yes                        | Yes       | Yes                       | Yes                                |
| Open folder: laboratory, diary, IRT without kit lot              | Own site, in EDC only | Yes                        | Yes                        | Yes       | Yes                       | Yes                                |
| Closure folder: core lab, CEC decisions, comparison              | No                    | No                         | Yes                        | No        | Yes                       | No                                 |
| Wear folder: hours per day by kit                                | No                    | No                         | Yes                        | No        | Yes                       | No                                 |
| Safety folder: SafeLedger exports                                | No                    | No                         | Yes                        | Yes       | No                        | Yes                                |
| Full unit record, build list, kit lot list, engineering findings | No                    | No                         | No                         | No        | After release of the list | No                                 |
| Arm by subject                                                   | No                    | No                         | No                         | No        | After release of the list | No                                 |

Keisha Shaw reads the EDC, the Open folder and the status report. The core lab and the CEC see only what their contract and charter give them. The full unit record is held by the named engineering staff, outside the Data Management server.

##### 2.3 Keeping the blind

- **No file that shows the arm reaches the study team.** Removing the arm column is not enough. In the July bench download, oxygen output, cell current and charging time each separate the two builds on all 252 daily records, and battery level, one alarm code, serial number and kit lot also point to the build. None of these fields goes to the EDC, the Data Management server or a sponsor team member before the randomization list is released.

- **Wear hours can be shared.** They average 12.4 hours a day in both builds. Section 6.4 sets out a file with wear hours and nothing else from the unit.

- **Photographs and findings from an opened unit show the build.** They stay with engineering until the final lock (section 8.3).

- **After the primary lock** only Randy Santos and one named programmer see arm by subject. Subjects, sites, the core lab and the CEC are blinded until the final lock, and monitors, Data Management, coding and safety staff still work with sites and follow-up data. Group results may go to the sponsor's leadership through Keisha Shaw. They do not go to sites, monitors, the core lab or the CEC.

- **Emergency unblinding** is done by the investigator in the IRT. The EDC holds the date and reason, never the arm. The lead data manager lists these subjects for the data review meeting.

- **If someone sees what they should not,** they tell the lead data manager the same day, without repeating the content. The event goes in the blinding log: who, what file, when, what was done. Keisha Shaw decides whether that person changes tasks.

**First entry in the log.** The transfer register used to prepare this plan lists the build of twelve bench units beside their serial numbers, and the bench download can be read against it. Everyone who has opened these files, including the lead data manager, is to be listed. Both files move to engineering, and the register is reissued without that tab (section 14.2). Once kit lot and serial number are withheld, the information cannot be applied to a study subject. Bench kit numbers must never be shipped to a site.

#### 3. Systems and data flow

(picture)

Green: the study team may read it. Yellow: restricted, still blinded. Red: unblinded. Transfer numbers are explained in section 6.

| **System**                          | **Use**                                                                | **Into the EDC?**                                                 |
|-------------------------------------|------------------------------------------------------------------------|-------------------------------------------------------------------|
| Corelith EDC                        | Site data, serious event and deficiency forms, investigator signatures | Source system                                                     |
| Republic River Reference Laboratory | HbA1c at screening and Week 12                                         | Yes, weekly                                                       |
| TrialGate IRT                       | Randomization, kits                                                    | Yes, daily: date, stratum, kit number and status. Not the kit lot |
| DayPage eDiary                      | Evening pain score                                                     | No, external data tables                                          |
| Flint Ridge Imaging Core            | Closure and area for every image set                                   | No, external data tables. The investigator must not see it        |
| CEC database                        | Committee decisions                                                    | No, external data tables. Sites are not told                      |
| T-OX unit record                    | Wear hours                                                             | No, external data tables                                          |
| SafeLedger                          | Safety cases and complaints                                            | No, reconciled                                                    |

The external data tables are kept by Data Management beside the EDC. The site never sees them. All systems that hold study records meet 21 CFR Part 11.

#### 4. Entry, review and queries

##### 4.1 Times

| **Activity**         | **Who**             | **When**                                                                                                                                                            |
|----------------------|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Visit entry          | Site                | Within 5 BD of the visit                                                                                                                                            |
| Image upload         | Site                | Within 2 BD of the visit                                                                                                                                            |
| Serious event entry  | Site                | Within 24 hours of learning of it                                                                                                                                   |
| Data review          | Data Management     | Weekly                                                                                                                                                              |
| Query issue          | Data Management     | Within 3 BD of review                                                                                                                                               |
| Query answer         | Site                | Within 5 BD                                                                                                                                                         |
| Query closure        | Data Management     | Within 2 BD of the answer                                                                                                                                           |
| Reminder to the site | Clinical Operations | Queries open more than 10 BD; visits or images overdue by more than 5 BD                                                                                            |
| Source verification  | Monitor             | By the monitoring plan. In full for eligibility, closure assessments, serious events and device deficiencies, and finished before the last query cycle of each lock |

During the last query cycle before a snapshot or lock the 8 BD are: 1 to issue, 5 for the site, 2 to close.

##### 4.2 Numbers that identify a subject, an ulcer and a visit

- **Subject:** six digits, site then sequence. Load it as text, because site 01 to 09 begins with a zero.

- **Re-screened subject:** a new number after 60 days. The earlier number is on the demographics page. Data Management keeps a list of the pairs so that laboratory and image files are matched to the right attempt.

- **Ulcer:** 01 is the index ulcer and never changes. Only ulcer 01 counts for the endpoints.

- **Visit:** windows count from Day 0. An out-of-window visit keeps its real date and is a deviation. A confirmation visit before day 14 does not confirm closure and cannot be moved by query.

##### 4.3 Finishing subjects as we go

The steps after the last visit have fixed lengths, so everything that can be done earlier is done earlier. Within 20 BD of a subject's confirmation visit or safety call, Data Management checks that the visits are entered, images read, committee decisions received and queries closed, and then freezes that subject's visit folders up to that visit. Log forms are not frozen at this stage. The status report counts finished subjects. By the last visit of each lock, only subjects from the final weeks should still be unfinished.

##### 4.4 The working month

| **When**                      | **What**                                                                                      | **Who**                             |
|-------------------------------|-----------------------------------------------------------------------------------------------|-------------------------------------|
| Daily                         | Load diary (T3) and IRT (T4) files. Open a SafeLedger case for each new serious event         | Data Management; Device Safety      |
| Monday                        | Load laboratory file (T1). Weekly data review                                                 | Data Management                     |
| Friday                        | Wear-time file (T6B)                                                                          | Thuy Day; Data Management           |
| Every second Tuesday          | Core lab file (T2). Closure comparison within 3 BD (section 5)                                | Charlotte OBrien; lead data manager |
| First BD of the month         | New enrollment forecast. Lock calendar updated within 2 BD                                    | Ruth Hamilton; lead data manager    |
| Fifth BD of the month         | Status report                                                                                 | Lead data manager                   |
| 10 BD before each CEC meeting | Case files to the members. Decisions come back 5 BD after the meeting                         | Lead data manager; Charlotte OBrien |
| Last BD of the month          | SafeLedger export (T7) and reconciliation. Weekly in the four weeks before a snapshot or lock | Device Safety; Data Management      |
| Quarterly                     | Coding review. Access lists. Core lab consistency results filed                               | Fatima Wheeler; lead data manager   |
| March and April 2027          | Dictionary change (section 7.1)                                                               | Leilani White                       |

#### 5. Closure: from two judgments to one status

**Data Management does not query a site because the core lab judged closure differently, and tells no one at a site or on the monitoring team that a difference exists.** The gel study did this. Here it would show the investigator the core lab result, which protocol 6.1 forbids. It would also change the endpoint itself: protocol 6.3 gives these cases to the CEC, and the SAP analyzes each judgment alone and reports how often the two differ, by arm. A difference is a result, not an error.

1\. The investigator records closure at each visit in the EDC. The site uploads the images.

2\. **Check the filing first, for every image set, before the two judgments are compared.** The set must have the right subject, ulcer 01 and the visit date. A missing set, a wrong date or a wrong ulcer number is queried in the same neutral words each time: "Please check the date and ulcer number of the image set for this visit." The query never mentions closure.

3\. After each core lab file, compare the two judgments at three kinds of visit: the first closure visit, the confirmation visit, and each follow-up visit. The first closure visit is the visit where the investigator first records closure, because that visit starts the 14 days.

4\. Where they agree, the agreed status is stored in the external data tables.

5\. Where they differ, the lead data manager opens a CEC case within 3 BD of the file. The case file holds the visit record, both findings, the images and source documents with identifiers removed. It holds no unit record, wear time or engineering report.

6\. Every reported index ulcer infection, index limb osteomyelitis and index limb amputation also becomes a CEC case. Clinical Operations collects the source documents.

7\. The case goes to the next regular meeting if the members can have it 10 BD before. A case is not complete until the core lab reading is final, third reading included.

8\. The signed decision (T5) is stored beside the two judgments. Neither judgment is changed. The site and the core lab are not told while the study is open.

Charlotte OBrien expects 10 to 15% of subjects to have a difference: 24 to 36 subjects of 240, and 12 to 18 of the first 120. To keep the number down, Clinical Operations and the core lab train all sites in the closure definition and in image quality, at the start and once a year. The training uses general examples and never a study subject.

A core lab reading is never changed at our request. A set is read again only when it was filed under the wrong subject, ulcer or date.

#### 6. External data

##### 6.1 Transfers

| **No.** | **Transfer**                            | **From and to**                                                        | **Route and frequency**                     | **First file**                  | **Owner**         |
|---------|-----------------------------------------|------------------------------------------------------------------------|---------------------------------------------|---------------------------------|-------------------|
| T1      | Central laboratory, HbA1c               | Republic River to Open folder, then EDC                                | CSV, SFTP. Monday                           | Oct 12, 2026 (register: Oct 26) | Charlotte OBrien  |
| T2      | Core lab, closure and area              | Flint Ridge to Closure folder                                          | CSV, SFTP, cumulative. Every second Tuesday | Jan 5, 2027                     | Charlotte OBrien  |
| T3      | Subject diary                           | DayPage to Open folder                                                 | CSV, API. Daily                             | Oct 20, 2026                    | Charlotte OBrien  |
| T4      | Randomization and kits, without kit lot | TrialGate to Open folder, then EDC                                     | CSV, SFTP. Daily                            | Oct 20, 2026                    | Ruth Hamilton     |
| T5      | CEC decisions                           | CEC coordinator to Closure folder                                      | CSV, SFTP. After each meeting               | Jan 28, 2027                    | Charlotte OBrien  |
| T6A     | Full unit record                        | Stays with engineering                                                 | Weekly, Friday                              | Nov 20, 2026                    | Thuy Day          |
| T6B     | Wear time: kit, date, hours             | Engineering to Wear folder                                             | CSV, network copy. Weekly, Friday           | Nov 20, 2026                    | Thuy Day          |
| T7      | SafeLedger cases and complaints         | Device Safety to Safety folder                                         | XLSX. Monthly, then weekly                  | Nov 30, 2026                    | Fatima Wheeler    |
| T8      | Interim snapshot, blinded               | Data Management to Larkspur                                            | SFTP. Once                                  | October 21, 2027                | Lead data manager |
| T9      | Safety extracts, uncleaned              | Data Management to Larkspur                                            | SFTP. March and August 2027                 | Mar 1 and Aug 2, 2027           | Lead data manager |
| T10     | Full unit record for Larkspur           | Engineering to Larkspur, direct                                        | SFTP. Day of the snapshot                   | October 21, 2027                | Thuy Day          |
| T11     | Randomization list                      | TrialGate to Larkspur, direct; after the primary lock to biostatistics | SFTP. Before the snapshot; step 16          | October 19, 2027; May 26, 2028  | TrialGate         |
| T12     | Locked data for analysis                | Data Management to biostatistics                                       | Read-only copy. Each lock                   | May 25, 2028                    | Lead data manager |

##### 6.2 Rules for every file

- The provider and Data Management sign a layout, and a test file is loaded and checked, before the first subject (T5 before the first CEC meeting).

- Every file is logged with its name, date, row count and checksum. A file that fails either check, or has a column that is not in the layout, is refused and asked for again. An extra column in T4, T6B or T7 is handled as a blinding event (section 2.3).

- Received files are read-only and never edited. The provider corrects its own data and sends a new file.

- Differences go to the provider or the site within 3 BD. Closure differences follow section 5.

- Every transfer is checked again at step 9 of each lock: nothing expected is missing, nothing extra is present.

##### 6.3 How each file is matched and checked

| **No.** | **Match on**                                      | **Check**                                                                                                                                                                                                                                                                                                      |
|---------|---------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| T1      | Subject, visit, collection date, accession number | Sex and year of birth agree with the EDC. Status C replaces the earlier result; status X removes it. Screening results sit with the right screening number                                                                                                                                                     |
| T2      | Subject, ulcer number, image date, set number     | The file has no visit name, because readers do not see it: match the image date to the EDC visit date, unscheduled visits included. Every EDC visit with images has a set. Reading final within the contract time. Compare each file with the one before: a changed reading needs a filing error as its reason |
| T3      | Subject, diary date                               | Use the evening the score refers to, not the time of entry. One score per evening, Day 0 to the confirmation visit or safety call                                                                                                                                                                              |
| T4      | Subject, randomization date, kit number           | Area stratum agrees with the EDC area at randomization; a difference is listed for Randy Santos, and the stratum is not changed. One kit belongs to one subject. A subject can have more than one kit                                                                                                          |
| T5      | Case number, subject, case type, event date       | Every case sent has a decision. The event date matches a visit or event in the EDC. A reopened case replaces the earlier decision, and both are kept                                                                                                                                                           |
| T6B     | Kit number, date                                  | Section 6.4                                                                                                                                                                                                                                                                                                    |
| T7      | Case number, subject, deficiency number           | Section 8                                                                                                                                                                                                                                                                                                      |

##### 6.4 Unit record and wear time

1\. The site ships the unit to Salina when closure is first seen or at Week 12. The IRT marks it returned.

2\. A named engineer downloads it within 5 BD of arrival and keeps the full record in the engineering store.

3\. Each Friday engineering sends T6B for newly downloaded units: kit number, date and wear hours. No serial number, firmware, alarm, battery or other field.

4\. Data Management adds the subject number from T4 and keeps the days between fitting and collection. Hours must lie between 0 and 24, with one row per kit per day. A day with no record stays blank; it is not a zero. A returned unit with no record, and a unit not returned, are followed up with engineering and Clinical Operations.

5\. Randy Santos receives wear time by subject each month from January 2027, and the final table at step 9 (April 27, 2028), before the data review meeting on May 17, 2028. It shows mean hours, days at 10 hours or more, and days without a record.

6\. For the interim, Larkspur takes the full unit record straight from engineering (T10), as agreed at the kickoff. Both are unblinded, so this is the safe route. The file is cut on the day of the snapshot, covers every unit returned so far and is keyed by kit number. Larkspur picks out the first 120 subjects and takes the arm from the TrialGate list, not from the build list. Data Management receives only the log line: file name, date, rows, checksum.

Wear time does not go into the EDC. Units come back only when treatment has ended, so no one could act on it, and sites and monitors have no need of it. The status report shows units returned and downloaded.

##### 6.5 Changes to the transfer register

| **No.**         | **Change**                                                                                                                                                   | **Why**                                                                                             |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| T1              | First file October 12 in place of October 26                                                                                                                 | Screening starts in the week of October 5, and HbA1c decides eligibility                            |
| T4              | Remove the kit lot field                                                                                                                                     | It shows the build                                                                                  |
| T5              | Replace the single decision field with one field for each answer: closure; infection, depth, severity; osteomyelitis; amputation level, related to the ulcer | The charter asks for up to three answers in a case, and one field of 20 characters cannot hold them |
| T6              | Split into T6A and T6B; destination no longer the transfer folder or the EDC                                                                                 | Section 2.3                                                                                         |
| T7              | Monthly, not on request. Add MedDRA version, kit number, and separate investigator and sponsor relation. No engineering findings                             | Needed for section 8                                                                                |
| T8 to T12       | Add                                                                                                                                                          | Outgoing files were not listed                                                                      |
| Bench units tab | Remove                                                                                                                                                       | It shows the build                                                                                  |

#### 7. Medical coding

##### 7.1 Dictionaries

Adverse events are coded in MedDRA and concomitant medication in WHODrug Global. The SAP has no analysis of medical history, so history is not coded. The EDC and SafeLedger will usually hold different MedDRA versions, because SafeLedger serves other products and moves with every release. That is expected, and section 8 allows for it.

| **MedDRA release**     | **EDC**                                                                                                       | **SafeLedger**          |
|------------------------|---------------------------------------------------------------------------------------------------------------|-------------------------|
| 29.0                   | In use since April 20, 2026                                                                                   | In use until 29.1       |
| 29.1, September 2026   | Not loaded                                                                                                    | Within 30 days          |
| 30.0, March 2027       | Loaded within 60 days of release: by April 30, 2027 if it is released on March 1. WHODrug moves the same week | Within 30 days          |
| 30.1, September 2027   | Not loaded                                                                                                    | Within 30 days          |
| 31.0, March 2028       | **Not loaded.** It comes inside the 90 days before the primary lock                                           | Within 30 days          |
| After the primary lock | **Still 30.0, to the final lock** (departure 1, section 13)                                                   | Moves with each release |

The SAP requires an event that appears in both the primary and the final report to have the same preferred term and system organ class in both. SOP-DM-004 would open a window for MedDRA 31.0 between the two locks, and loading it would re-run every term. So the EDC keeps both dictionary versions until the final lock. No change is made from July 23, 2027 to the interim snapshot either. If the primary lock moves, the rule is the same: the version in the EDC 90 days before the primary lock is the version to the end.

After a change, all terms are re-run, Leilani White reviews every changed code, and Dr. Wheeler approves the list.

##### 7.2 Who codes, and when

- Leilani White codes all terms. A stand-in codes only with the convention list and has every code checked by her.

- New terms are coded within 5 BD of entry. In the pilot, coding came a median of 40 days after onset.

- Exact matches to a lowest level term are coded by the system, except for the subjects in Appendix A, where the coder checks the match against the convention.

- Each new wording and its code are added to the convention list. Each month Data Management lists any wording that has two preferred terms, ignoring capitals, spelling and word order. The list must be empty.

- Dr. Wheeler reviews all coded terms each quarter and approves them at step 11.

- Medication is coded to the preferred name, using route and indication. A combination product is coded as the combination. A brand name with several possible contents is queried.

##### 7.3 Conventions

The pilot study KMS-TOX-201 shows why they are needed. Three people coded 77 events. Thirteen wordings received two or more preferred terms, and seven reports of an infected ulcer received four. Pilot coding is closed and stays as it is, in MedDRA 27.1, so pilot and TOX-301 event tables should not be pooled without a note. The general rules are below; Appendix A gives the term for each subject.

1\. Code what the site reported. If it is unclear, query. Do not guess.

2\. Code the diagnosis, not the treatment, the hospital stay or the test. If only those are given, query for the diagnosis.

3\. One event on one line. If the site has written two, query and ask for two lines. The coder does not choose between them.

4\. An amputation always has its own line, coded as an amputation, next to the condition that led to it. This is an exception to rule 2, because amputation is an endpoint, is always serious and must be found in the EDC, SafeLedger and the CEC files.

5\. An ulcer that has not closed, or is larger, is an efficacy outcome and not an adverse event. Query: is there an infection, gangrene or a new ulcer? If not, the site removes the line.

6\. A fault in the unit goes on the device deficiency form. Only harm to the subject is an adverse event.

7\. The same list goes to Device Safety, which codes SafeLedger separately.

#### 8. Safety reconciliation

##### 8.1 Schedule

The EDC is entered first. On first save of a serious event the EDC alerts devicesafety@kanopolismed.com; this must be switched on and tested before go-live. Reconciliation is monthly, on the last BD, from November 30, 2026. It is weekly from September 23, 2027 for the interim, April 14, 2028 for the primary lock and August 17, 2028 for the final lock, until each is complete.

A serious event in either system with no partner in the other is settled first, within 1 BD.

##### 8.2 What must match

| **Field**                                         | **Rule**                                                                                                                                                                                                                                         | **If it differs**                               |
|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| Subject number, sex, year of birth                | Exact                                                                                                                                                                                                                                            | Device Safety corrects SafeLedger               |

… (the rest is in the original file)

## KMS-TOX-301\_Lock\_Calendar\_v1.0.xlsx

[Open the file](output/KMS-TOX-301_Lock_Calendar_v1.0.xlsx) · Excel workbook, 169 KB

**Sheet: Summary**

| KMS-TOX-301 lock calendar |   |   |   |
|---|---|---|---|
| Version 1.0, August 28, 2026. Goes with Data Management Plan v1.0. Enrollment forecast of August 7, 2026; 240 subjects. |   |   |   |
| Milestone | Planned date | With no spending | What it depends on |
| 120th subject randomized | 2027-05-07 | 2027-05-07 | Forecast |
| Last subject randomized | 2027-12-10 | 2027-12-10 | Forecast, and the sample size on the Inputs sheet |
| Interim snapshot | 2027-10-21 | 2027-11-17 | Extra CEC meeting in 2027 |
| DMC letter | 2027-11-12 | 2027-12-13 | Must arrive by the date in the next row |
| Latest useful date for the letter | 2027-11-24 | 2027-11-24 | 10 business days before the last randomization |
| Primary hard lock | 2028-05-25 | 2028-06-29 | Priority reading and an extra CEC meeting in 2028 |
| Topline | 2028-06-12 | 2028-07-17 | 10 business days after the randomization list is released |
| Final hard lock | 2028-09-27 | 2028-09-27 | Regular CEC meeting; no spending |
| Checks |   |   |   |
| Check | Result | If it says LOOK |   |
| Forecast reaches the sample size | OK | Add weeks on the Forecast sheet |   |
| DMC letter arrives in time to be used | OK | Add priority reading for the interim, or tell Keisha the re-estimation is lost |   |
| Spending is within the allowance | OK | Change the choices on the Expedite plan sheet |   |
| No more than one extra CEC meeting in a calendar year | OK | Charter 5.2 allows one. Drop one or ask for a charter change |   |
| Every date is inside the calendars | OK | Add the next year on the Calendars sheet |   |
| MedDRA 30.0 load date is outside the 90 days before the interim | OK | Load earlier, or wait until after the snapshot |   |
| Topline before the May board | LOOK | No spending reaches this date on the August 7 forecast |   |
| Topline before the June executive committee | OK | See the What if sheet for how much slip it can take |   |
| Topline before the August board | OK | See the What if sheet |   |
| Each month, when Ruth sends a new forecast |   |   |   |
| 1.  Forecast sheet: paste the new numbers into the yellow Randomized column. Add weeks at the bottom if enrollment runs longer. |   |   |   |
| 2.  Inputs sheet: type the real randomization date of subject 120, and of the last subject, once each has happened. |   |   |   |
| 3.  Read the checks above. If a check says LOOK, change the choices on the Expedite plan sheet and read them again. |   |   |   |
| 4.  If the interim letter raises the sample size, type the new number on the Inputs sheet and extend the forecast. |   |   |   |
| 5.  Put the three planned dates in the status report. Section 9 of the plan says when the plan itself has to be revised. |   |   |   |
| Sheets: Lock calendar (every step), Expedite plan (the money), What if (slips and larger samples), Key dates (reconciliation, dictionaries, orders), Inputs, Forecast, Calendars. The two Calc sheets hold the working. |   |   |   |

**Sheet: Lock calendar**

| Lock calendar |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| KMS-TOX-301. "Planned" uses the spending chosen on the Expedite plan sheet. "Standard" is the same event with no money spent. All dates are live. |   |   |   |   |   |   |   |   |   |
| Step | What happens | Who | How the date is worked out | Interim snapshot |   | Primary lock |   | Final lock |   |
|   |   |   |   | Standard | Planned | Standard | Planned | Standard | Planned |
|   | Randomization of the subject concerned | Ruth Hamilton | Friday of the forecast week in which the total is reached | 2027-05-07 | 2027-05-07 | 2027-12-10 | 2027-12-10 | 2027-12-10 | 2027-12-10 |
|   | Priority reading bought? |   |   | No | No | No | Yes | No | No |
|   | Extra CEC meeting bought? |   |   | No | Yes | No | Yes | No | No |
|   | Off-calendar core lab file bought? |   |   | No | No | No | No | No | No |
| 1 | Last visit concerned | Sites | Interim and primary: randomization + 104 days. Final: + 195 days (confirmation, then Follow-up 3) | 2027-08-19 | 2027-08-19 | 2028-03-23 | 2028-03-23 | 2028-06-22 | 2028-06-22 |
| 2 | Site entry complete | Sites; Ruth Hamilton follows up | 5 business days (BD) after step 1 | 2027-08-26 | 2027-08-26 | 2028-03-30 | 2028-03-30 | 2028-06-29 | 2028-06-29 |
| 3 | Image upload complete | Sites; Charlotte OBrien follows up | 2 BD after step 1 | 2027-08-23 | 2027-08-23 | 2028-03-27 | 2028-03-27 | 2028-06-26 | 2028-06-26 |
| 4 | Core lab reading final | Flint Ridge | 15 BD after step 3, third reading included. Priority: 6 BD | 2027-09-14 | 2027-09-14 | 2028-04-18 | 2028-04-04 | 2028-07-18 | 2028-07-18 |
| 5 | Last case file sent to the CEC | Lead data manager; Charlotte OBrien | 3 BD after the later of steps 2 and 4 | 2027-09-17 | 2027-09-17 | 2028-04-21 | 2028-04-07 | 2028-07-21 | 2028-07-21 |
| 6 | CEC meeting | Charlotte OBrien | First regular meeting with 10 BD for the files. Extra meeting: 5 BD after step 5 | 2027-10-21 | 2027-09-24 | 2028-05-18 | 2028-04-17 | 2028-08-17 | 2028-08-17 |
| 7 | Signed CEC decisions received | Charlotte OBrien | 5 BD after step 6 | 2027-10-28 | 2027-10-01 | 2028-05-25 | 2028-04-24 | 2028-08-24 | 2028-08-24 |
| 8 | Core lab cumulative transfer | Flint Ridge; Charlotte OBrien | First calendar date on or after step 4 | 2027-09-14 | 2027-09-14 | 2028-04-25 | 2028-04-11 | 2028-07-18 | 2028-07-18 |
| 9 | All external data loaded and reconciled | Lead data manager | 3 BD after the later of steps 7 and 8 | 2027-11-02 | 2027-10-06 | 2028-05-31 | 2028-04-27 | 2028-08-29 | 2028-08-29 |
| 10 | Last query cycle closed | Lead data manager; sites | 8 BD after step 9 | 2027-11-12 | 2027-10-18 | 2028-06-12 | 2028-05-09 | 2028-09-11 | 2028-09-11 |
| 11 | Coding approved; safety reconciliation signed | Leilani White; Fatima Wheeler | 2 BD after step 10 | 2027-11-16 | 2027-10-20 | 2028-06-14 | 2028-05-11 | 2028-09-13 | 2028-09-13 |
| 12 | Soft lock. For the interim: snapshot taken and sent to Larkspur | Lead data manager | 1 BD after step 11 | 2027-11-17 | 2027-10-21 | 2028-06-15 | 2028-05-12 | 2028-09-14 | 2028-09-14 |
| 13 | Blinded data review meeting; populations signed | Randy Santos | 3 BD after step 12 | – | – | 2028-06-21 | 2028-05-17 | 2028-09-19 | 2028-09-19 |
| 14 | Investigator signatures complete | Investigators; Ruth Hamilton | 5 BD after step 13 | – | – | 2028-06-28 | 2028-05-24 | 2028-09-26 | 2028-09-26 |
| 15 | HARD LOCK | Lead data manager | 1 BD after step 14 | – | – | 2028-06-29 | 2028-05-25 | 2028-09-27 | 2028-09-27 |
| 16 | Randomization list released to biostatistics | TrialGate IRT, to Randy Santos | 1 BD after step 15. Not repeated at the final lock | – | – | 2028-06-30 | 2028-05-26 | – | – |
|   | Closed report to the DMC | Larkspur | 10 BD after the snapshot | 2027-12-03 | 2027-11-04 | – | – | – | – |
|   | DMC closed meeting | DMC | 5 BD after the report | 2027-12-10 | 2027-11-11 | – | – | – | – |
|   | DMC letter to the VP, Clinical Affairs | DMC chair | Next BD after the meeting | 2027-12-13 | 2027-11-12 | – | – | – | – |
|   | TOPLINE | Randy Santos | 10 BD after step 16 | – | – | 2028-07-17 | 2028-06-12 | – | – |
|   | Latest useful date for the DMC letter |   | 10 BD before the last randomization (SAP 4.3) | 2027-11-24 | 2027-11-24 | – | – | – | – |
|   | Letter in time? |   | A later letter is of no use to the study | NO - TOO LATE | Yes | – | – | – | – |
| The last subject for the interim is the one who brings the running total to 120. The last subject for both locks is the final one randomized. |   |   |   |   |   |   |   |   |   |
| Primary lock: visit folders up to the confirmation visit or safety call are hard locked. Adverse event, medication and deficiency forms of subjects still in follow-up stay open. See section 10 of the plan. |   |   |   |   |   |   |   |   |   |
| These are planning dates built from the latest visit the protocol allows and the full contracted times. They move only if enrollment, the sample size or a vendor time moves. |   |   |   |   |   |   |   |   |   |

**Sheet: Expedite plan**

| Expedite plan |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| How the \$30,000 allowance is spent. Change Yes or No in the yellow cells and every sheet follows. |   |   |   |   |   |   |   |   |
| 1. The plan |   |   |   |   |   |   |   |   |
| Event | What it buys | Priority reading | Extra CEC meeting | Off-calendar file | Cost | Result date | Without spending | Days gained |
| Interim snapshot | Extra meeting, so the DMC letter arrives while it can still be used | No | Yes | No | 8500 | 2027-11-12 | 2027-12-13 | 31 |
| Primary lock | Six days of reading in place of fifteen, and a meeting as soon as the last case is ready | Yes | Yes | No | 20500 | 2028-06-12 | 2028-07-17 | 35 |
| Final lock | Nothing. A regular meeting is used; no decision waits on this date | No | No | No | 0 | 2028-09-27 | 2028-09-27 | 0 |
| Total |   |   |   |   | 29000 |   |   |   |
| Allowance |   |   |   |   | 30000 |   |   |   |
| Left |   |   |   |   | 1000 |   |   |   |
|   | Result date: DMC letter for the interim, topline for the primary lock, hard lock for the final lock. |   |   |   |   |   |   |   |
| 2. What each purchase does, event by event |   |   |   |   |   |   |   |   |
| Event | Purchase | Core lab reading final | CEC meeting | Snapshot or hard lock | Cost | Result date | Days gained | Verdict |
| Interim snapshot | Nothing | 2027-09-14 | 2027-10-21 | 2027-11-17 | 0 | 2027-12-13 | 0 | Too late: letter needed by Nov 24, 2027 |
| Interim snapshot | Extra CEC meeting | 2027-09-14 | 2027-09-24 | 2027-10-21 | 8500 | 2027-11-12 | 31 | In time: letter needed by Nov 24, 2027 |
| Interim snapshot | Priority reading | 2027-08-31 | 2027-10-21 | 2027-11-17 | 12000 | 2027-12-13 | 0 | Too late: letter needed by Nov 24, 2027 |
| Interim snapshot | Off-calendar file | 2027-09-14 | 2027-10-21 | 2027-11-17 | 2000 | 2027-12-13 | 0 | Too late: letter needed by Nov 24, 2027 |
| Interim snapshot | Priority reading + extra CEC meeting | 2027-08-31 | 2027-09-13 | 2027-10-08 | 20500 | 2027-11-01 | 42 | In time: letter needed by Nov 24, 2027 |
| Interim snapshot | All three | 2027-08-31 | 2027-09-13 | 2027-10-08 | 22500 | 2027-11-01 | 42 | In time: letter needed by Nov 24, 2027 |
| Primary lock | Nothing | 2028-04-18 | 2028-05-18 | 2028-06-29 | 0 | 2028-07-17 | 0 | Ready only for the Aug 17 full board |
| Primary lock | Extra CEC meeting | 2028-04-18 | 2028-04-28 | 2028-06-08 | 8500 | 2028-06-26 | 21 | Ready only for the Aug 17 full board |
| Primary lock | Priority reading | 2028-04-04 | 2028-05-18 | 2028-06-29 | 12000 | 2028-07-17 | 0 | Ready only for the Aug 17 full board |
| Primary lock | Off-calendar file | 2028-04-18 | 2028-05-18 | 2028-06-29 | 2000 | 2028-07-17 | 0 | Ready only for the Aug 17 full board |
| Primary lock | Priority reading + extra CEC meeting | 2028-04-04 | 2028-04-17 | 2028-05-25 | 20500 | 2028-06-12 | 35 | Ready for the Jun 15 executive committee |
| Primary lock | All three | 2028-04-04 | 2028-04-17 | 2028-05-25 | 22500 | 2028-06-12 | 35 | Ready for the Jun 15 executive committee |
| Final lock | Nothing | 2028-07-18 | 2028-08-17 | 2028-09-27 | 0 | 2028-09-27 | 0 | No meeting or decision waits on this date |
| Final lock | Extra CEC meeting | 2028-07-18 | 2028-07-28 | 2028-09-07 | 8500 | 2028-09-07 | 20 | No meeting or decision waits on this date |
| Final lock | Priority reading | 2028-07-05 | 2028-08-17 | 2028-09-27 | 12000 | 2028-09-27 | 0 | No meeting or decision waits on this date |
| Final lock | Off-calendar file | 2028-07-18 | 2028-08-17 | 2028-09-27 | 2000 | 2028-09-27 | 0 | No meeting or decision waits on this date |
| Final lock | Priority reading + extra CEC meeting | 2028-07-05 | 2028-07-17 | 2028-08-24 | 20500 | 2028-08-24 | 34 | No meeting or decision waits on this date |
| Final lock | All three | 2028-07-05 | 2028-07-17 | 2028-08-24 | 22500 | 2028-08-24 | 34 | No meeting or decision waits on this date |
| 3. Ways to split the money |   |   |   |   |   |   |   |   |
| Split | For the interim | For the primary lock | Cost | Within allowance? | DMC letter | Letter in time? | Topline | Ready for |
| A | Nothing | Nothing | 0 | Yes | 2027-12-13 | No | 2028-07-17 | Aug 17 full board |
| B | Extra CEC meeting | Nothing | 8500 | Yes | 2027-11-12 | Yes | 2028-07-17 | Aug 17 full board |
| C | Extra CEC meeting | Extra CEC meeting | 17000 | Yes | 2027-11-12 | Yes | 2028-06-26 | Aug 17 full board |
| D | Priority reading + extra CEC meeting | Extra CEC meeting | 29000 | Yes | 2027-11-01 | Yes | 2028-06-26 | Aug 17 full board |
| E | Nothing | Priority reading + extra CEC meeting | 20500 | Yes | 2027-12-13 | No | 2028-06-12 | Jun 15 executive committee |
| F (the plan) | Extra CEC meeting | Priority reading + extra CEC meeting | 29000 | Yes | 2027-11-12 | Yes | 2028-06-12 | Jun 15 executive committee |
| G | Priority reading + extra CEC meeting | Priority reading + extra CEC meeting | 41000 | No | 2027-11-01 | Yes | 2028-06-12 | Jun 15 executive committee |
| On the August 7 forecast, priority reading alone gains nothing: the same regular CEC meeting still sets the date. It pays only together with an extra meeting. |   |   |   |   |   |   |   |   |
| On the August 7 forecast, an off-calendar file gains nothing: the CEC decisions arrive after the next calendar file in every case. |   |   |   |   |   |   |   |   |
| The charter allows one extra meeting in a calendar year. The plan uses 2027 for the interim and 2028 for the primary lock, so none is left for the final lock. |   |   |   |   |   |   |   |   |

**Sheet: What if**

| What if |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Dates if enrollment moves or the sample size goes up. Uses the spending on the Expedite plan sheet. |   |   |   |   |   |   |   |   |   |
| 1. Enrollment ends earlier or later (interim and last subject move together) |   |   |   |   |   |   |   |   |   |
| Weeks moved | Last randomization | Interim snapshot | DMC letter | Letter needed by | Letter in time? | Primary hard lock | Topline | Ready for | Final hard lock |
| -4 | 2027-11-12 | 2027-09-23 | 2027-10-15 | 2027-10-29 | Yes | 2028-04-27 | 2028-05-12 | May 18 board | 2028-08-29 |
| -2 | 2027-11-26 | 2027-10-07 | 2027-10-29 | 2027-11-11 | Yes | 2028-05-11 | 2028-05-26 | Jun 15 executive committee | 2028-09-27 |
| -1 | 2027-12-03 | 2027-10-14 | 2027-11-05 | 2027-11-17 | Yes | 2028-05-18 | 2028-06-05 | Jun 15 executive committee | 2028-09-27 |
| 0 | 2027-12-10 | 2027-10-21 | 2027-11-12 | 2027-11-24 | Yes | 2028-05-25 | 2028-06-12 | Jun 15 executive committee | 2028-09-27 |
| 1 | 2027-12-17 | 2027-10-28 | 2027-11-19 | 2027-12-03 | Yes | 2028-06-02 | 2028-06-20 | Aug 17 full board | 2028-09-27 |
| 2 | 2027-12-24 | 2027-11-04 | 2027-11-30 | 2027-12-10 | Yes | 2028-06-09 | 2028-06-27 | Aug 17 full board | 2028-09-27 |
| 3 | 2027-12-31 | 2027-11-10 | 2027-12-06 | 2027-12-10 | Yes | 2028-06-16 | 2028-07-05 | Aug 17 full board | 2028-10-31 |
| 4 | 2028-01-07 | 2027-11-17 | 2027-12-13 | 2027-12-16 | Yes | 2028-06-23 | 2028-07-11 | Aug 17 full board | 2028-10-31 |
| 6 | 2028-01-21 | 2027-12-03 | 2028-01-04 | 2028-01-06 | Yes | 2028-07-10 | 2028-07-25 | Aug 17 full board | 2028-10-31 |
| 8 | 2028-02-04 | 2027-12-17 | 2028-01-19 | 2028-01-21 | Yes | 2028-07-24 | 2028-08-08 | Aug 17 full board | 2028-11-30 |
| 2. The DMC letter raises the sample size |   |   |   |   |   |   |   |   |   |
| Randomized per week after subject 240 | 3.5 | Average of the last 16 forecast weeks. Type a rate to test another. This is an estimate until Ruth issues a new forecast. |   |   |   |   |   |   |   |
| Sample size | Last randomization | Interim snapshot | DMC letter | Letter needed by | Letter in time? | Primary hard lock | Topline | Ready for | Final hard lock |
| 260 | 2028-01-21 | 2027-10-21 | 2027-11-12 | 2027-11-24 | Yes | 2028-07-10 | 2028-07-25 | Aug 17 full board | 2028-10-31 |
| 280 | 2028-03-03 | 2027-10-21 | 2027-11-12 | 2027-11-24 | Yes | 2028-08-18 | 2028-09-05 | none of the three | past calendar |
| 300 | 2028-04-14 | 2027-10-21 | 2027-11-12 | 2027-11-24 | Yes | 2028-09-28 | 2028-10-13 | none of the three | past calendar |
| 320 | 2028-05-19 | 2027-10-21 | 2027-11-12 | 2027-11-24 | Yes | 2028-11-02 | 2028-11-17 | none of the three | past calendar |
| "Past calendar" means the 2029 holidays, CEC meetings and transfers are needed first. Add them on the Calendars sheet. |   |   |   |   |   |   |   |   |   |
| 3. How late can the last subject be and still make each meeting? |   |   |   |   |   |   |   |   |   |
| Meeting | Date | Latest last randomization | Days to spare |   |   |   |   |   |   |
| Board | 2028-05-18 | 2027-11-18 | -22 |   |   |   |   |   |   |
| Executive committee | 2028-06-15 | 2027-12-15 | 5 |   |   |   |   |   |   |
| Full board | 2028-08-17 | 2028-02-16 | 68 |   |   |   |   |   |   |
| Days to spare: calendar days between the forecast last randomization and the latest one that works. A minus sign means the meeting is already missed. |   |   |   |   |   |   |   |   |   |

**Sheet: Key dates**

| Key dates around each lock |   |   |   |   |
|---|---|---|---|---|
| Dates the plan needs besides the sixteen steps. All live. |   |   |   |   |
| Item | Interim snapshot | Primary lock | Final lock | Rule |
| SAFETY RECONCILIATION |   |   |   |   |
| Weekly SafeLedger exports start | 2027-09-23 | 2028-04-14 | 2028-08-17 | Four weeks before the snapshot or soft lock; then every week until the snapshot or hard lock |
| Reconciliation signed | 2027-10-20 | 2028-05-11 | 2028-09-13 | Step 11 |
| DICTIONARIES |   |   |   |   |
| No dictionary change from | 2027-07-23 | 2028-02-25 | 2028-06-29 | 90 calendar days before the snapshot or hard lock (SOP-DM-004 A4) |
| MedDRA 30.0 and the March 2027 WHODrug release loaded by | 2027-04-30 | – | – | Within 60 calendar days of a release in March 2027. Confirm when the release date is published |
| Dictionary hold | – | 2028-02-25 | 2028-09-27 | From the first date to the second: no change at all (departure 1 in the plan) |
| ORDERS (only if bought on the Expedite plan sheet) |   |   |   |   |
| Call the extra CEC meeting by | 2027-09-02 | 2028-03-24 | not bought | 10 BD before the last case file. The charter sets no notice; this is our own rule |
| Order priority reading by | not bought | 2028-03-09 | not bought | 10 BD before the last visit. The contract sets no notice; this is our own rule |
| Order an off-calendar file by | not bought | not bought | not bought | 10 BD of notice before the readings are final (Core lab SOW 5) |
| RANDOMIZATION LIST |   |   |   |   |
| IRT provider sends the list | 2027-10-19 | 2028-05-26 | not repeated | Interim: direct to Larkspur before the snapshot; 2 BD before is our own rule. Primary: to the study biostatistician and one named programmer |
| Cut-off date for adverse events | – | 2028-03-23 | – | Last confirmation visit or safety call in the study (SAP 5). Replace with the actual date when known |
| Sites, core lab and CEC may be unblinded from | – | – | 2028-09-27 | After the final lock (protocol 4.3) |
| SAFETY REVIEWS BY THE DMC |   |   |   |   |
| Uncleaned extracts to Larkspur (March review, August review) | 2027-03-01 | 2027-08-02 | – | Scheduled safety reviews of March and August 2027 (Safety Management Plan 8). First business day of the month is our assumption |

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Yellow cells with blue type can be changed. Everything else in the workbook is calculated from them. |   |   |
| Item | Value | Source or note |
| ENROLLMENT |   |   |
| Subject number that sets the interim | 120 | SAP 4.1 |
| Final sample size | 240 | Protocol v2.0. Type the new number here if the DMC letter raises it, then extend the Forecast sheet |
| Move the whole forecast by this many weeks | 0 | For quick tests. Leave at 0 for the real calendar |
| Actual date of the interim subject's randomization |   | Leave blank until it has happened; then it replaces the forecast |
| Actual date of the last randomization |   | As above |
| VISITS (calendar days) |   |   |
| Week 12 visit, target day | 84 | Protocol 5.1 |
| Week 12 window, late side | 3 | Protocol 5.1 |
| Closure confirmation after the closure visit | 14 | Protocol 5.3 |
| Confirmation window, late side | 3 | Protocol 5.3 |
| Follow-up 3 after confirmation | 84 | Protocol 5.1, 12 weeks |
| Follow-up 3 window, late side | 7 | Protocol 5.1 |
| WORKING TIMES (business days) |   |   |
| Site entry | 5 | Protocol 9.2 |
| Image upload | 2 | Protocol 9.2 |
| Core lab, two readings, standard | 10 | Core lab SOW 4 |
| Core lab, third reading, standard | 5 | Core lab SOW 4 |
| Core lab, two readings, priority | 4 | Core lab SOW 4 |
| Core lab, third reading, priority | 2 | Core lab SOW 4 |
| Last case file to the CEC | 3 | SOP-DM-011 step 5 |
| CEC case files due before a regular meeting | 10 | CEC charter 5.1 |
| CEC extra meeting after the last case file | 5 | CEC charter 5.2 |
| Signed CEC decisions after the meeting | 5 | CEC charter 6 |
| Off-calendar core lab file after readings are final | 2 | Core lab SOW 5 |
| External data loaded and reconciled | 3 | SOP-DM-011 step 9 |
| Last query cycle | 8 | SOP-DM-011 step 10 |
| Coding approved, safety reconciliation signed | 2 | SOP-DM-011 step 11 |
| Soft lock or snapshot | 1 | SOP-DM-011 step 12 |
| Data review meeting | 3 | SOP-DM-011 step 13 |
| Investigator signatures | 5 | SOP-DM-011 step 14 |
| Hard lock | 1 | SOP-DM-011 step 15 |
| Randomization list released | 1 | SOP-DM-011 step 16 |
| Topline after release of the list | 10 | SAP 5 |
| Larkspur closed report after the snapshot | 10 | SAP 4.2 |
| DMC meeting after the report | 5 | SAP 4.2 |
| Recommendation letter after the meeting | 1 | SAP 4.2 |
| Notice the IRT and kit supply need before the last randomization | 10 | SAP 4.3 |
| MONEY |   |   |
| Expedite allowance, whole study | 30000 | T. Vandenberg, August 11, 2026, line 4420 |
| Priority reading, per snapshot or lock | 12000 | Core lab SOW 6 |
| Extra CEC meeting (one per calendar year) | 8500 | CEC charter 5.2 |
| Off-calendar core lab file, each | 2000 | Core lab SOW 6 |
| LEADERSHIP MEETINGS |   |   |
| Board | 2028-05-18 | K. Shaw, August 11, 2026 |
| Executive committee | 2028-06-15 | K. Shaw, August 11, 2026 |
| Full board | 2028-08-17 | K. Shaw, August 11, 2026 |
| CALCULATED |   |   |
| Randomization of the interim subject | 2027-05-07 | Friday of the week in which the running total reaches the number (SOP-DM-011 B2) |
| Last randomization | 2027-12-10 | Same rule |
| Days from randomization to latest confirmation visit | 104 | Closure first seen at a late Week 12 visit, then a late confirmation. Later than the safety call (Day 98 + 3) |
| Days from randomization to latest Follow-up 3 | 195 |   |
| Last date the calendars cover | 2028-12-31 | Dates after this show "past calendar" until holidays, CEC meetings and transfers are added for the next year |

**Sheet: Forecast**

| Enrollment forecast |   |   |   |   |
|---|---|---|---|---|
| Ruth Hamilton, August 7, 2026. Paste each new forecast over the yellow Randomized column. Rows below week 62 are ready for an extension. |   |   |   |   |
| Forecast week | Week ending (Friday) | Active sites | Randomized | Running total |
| 1 | 2026-10-09 | 2 | 0 | 0 |
| 2 | 2026-10-16 | 3 | 0 | 0 |
| 3 | 2026-10-23 | 4 | 1 | 1 |
| 4 | 2026-10-30 | 4 | 0 | 1 |
| 5 | 2026-11-06 | 5 | 2 | 3 |
| 6 | 2026-11-13 | 6 | 2 | 5 |
| 7 | 2026-11-20 | 7 | 3 | 8 |
| 8 | 2026-11-27 | 7 | 1 | 9 |
| 9 | 2026-12-04 | 8 | 3 | 12 |
| 10 | 2026-12-11 | 9 | 4 | 16 |
| 11 | 2026-12-18 | 10 | 3 | 19 |
| 12 | 2026-12-25 | 10 | 1 | 20 |
| 13 | 2027-01-01 | 10 | 2 | 22 |
| 14 | 2027-01-08 | 12 | 4 | 26 |
| 15 | 2027-01-15 | 13 | 5 | 31 |
| 16 | 2027-01-22 | 14 | 5 | 36 |
| 17 | 2027-01-29 | 15 | 5 | 41 |
| 18 | 2027-02-05 | 16 | 6 | 47 |
| 19 | 2027-02-12 | 17 | 6 | 53 |
| 20 | 2027-02-19 | 18 | 6 | 59 |
| 21 | 2027-02-26 | 19 | 6 | 65 |
| 22 | 2027-03-05 | 20 | 6 | 71 |
| 23 | 2027-03-12 | 21 | 7 | 78 |
| 24 | 2027-03-19 | 22 | 6 | 84 |
| 25 | 2027-03-26 | 22 | 5 | 89 |
| 26 | 2027-04-02 | 22 | 7 | 96 |
| 27 | 2027-04-09 | 23 | 6 | 102 |
| 28 | 2027-04-16 | 23 | 6 | 108 |
| 29 | 2027-04-23 | 24 | 6 | 114 |
| 30 | 2027-04-30 | 24 | 5 | 119 |
| 31 | 2027-05-07 | 24 | 3 | 122 |
| 32 | 2027-05-14 | 24 | 5 | 127 |
| 33 | 2027-05-21 | 24 | 5 | 132 |
| 34 | 2027-05-28 | 24 | 3 | 135 |
| 35 | 2027-06-04 | 24 | 5 | 140 |
| 36 | 2027-06-11 | 24 | 4 | 144 |
| 37 | 2027-06-18 | 24 | 5 | 149 |
| 38 | 2027-06-25 | 24 | 4 | 153 |
| 39 | 2027-07-02 | 24 | 5 | 158 |
| 40 | 2027-07-09 | 24 | 2 | 160 |
| 41 | 2027-07-16 | 24 | 4 | 164 |
| 42 | 2027-07-23 | 24 | 4 | 168 |
| 43 | 2027-07-30 | 24 | 4 | 172 |
| 44 | 2027-08-06 | 24 | 4 | 176 |
| 45 | 2027-08-13 | 24 | 4 | 180 |
| 46 | 2027-08-20 | 24 | 4 | 184 |
| 47 | 2027-08-27 | 24 | 4 | 188 |
| 48 | 2027-09-03 | 24 | 4 | 192 |
| 49 | 2027-09-10 | 24 | 2 | 194 |
| 50 | 2027-09-17 | 24 | 4 | 198 |
| 51 | 2027-09-24 | 24 | 3 | 201 |
| 52 | 2027-10-01 | 24 | 4 | 205 |
| 53 | 2027-10-08 | 24 | 4 | 209 |
| 54 | 2027-10-15 | 24 | 4 | 213 |
| 55 | 2027-10-22 | 24 | 4 | 217 |
| 56 | 2027-10-29 | 24 | 4 | 221 |
| 57 | 2027-11-05 | 24 | 4 | 225 |

… (47 more rows in the original file)

**Sheet: Calendars**

| Calendars |   |   |   |   |   |
|---|---|---|---|---|---|
| From Ruth Hamilton's workbook of August 7, 2026. Add new dates at the bottom of each list, in date order. The yellow rows are live to row 120. |   |   |   |   |   |
| Company holiday | Name | CEC regular meeting | Case files due (10th business day before) | Note | Core lab transfer |
| 2026-09-07 | Labor Day | 2027-01-21 | 2027-01-06 |   | 2027-01-05 |
| 2026-11-26 | Thanksgiving | 2027-02-18 | 2027-02-04 |   | 2027-01-19 |
| 2026-11-27 | Day after Thanksgiving | 2027-03-18 | 2027-03-04 |   | 2027-02-02 |
| 2026-12-24 | Year-end closing | 2027-04-15 | 2027-04-01 |   | 2027-02-16 |
| 2026-12-25 | Year-end closing | 2027-05-20 | 2027-05-06 |   | 2027-03-02 |
| 2026-12-28 | Year-end closing | 2027-06-17 | 2027-06-03 |   | 2027-03-16 |
| 2026-12-29 | Year-end closing | 2027-07-15 | 2027-06-30 |   | 2027-03-30 |
| 2026-12-30 | Year-end closing | 2027-08-19 | 2027-08-05 |   | 2027-04-13 |
| 2026-12-31 | Year-end closing | 2027-09-16 | 2027-09-01 |   | 2027-04-27 |
| 2027-01-01 | New Year's Day | 2027-10-21 | 2027-10-07 |   | 2027-05-11 |
| 2027-01-18 | Martin Luther King Jr. Day | 2027-11-18 | 2027-11-04 |   | 2027-05-25 |
| 2027-03-26 | Good Friday | 2027-12-09 | 2027-11-23 | Moved up one week | 2027-06-08 |
| 2027-05-31 | Memorial Day | 2028-01-20 | 2028-01-05 |   | 2027-06-22 |
| 2027-06-18 | Juneteenth (observed) | 2028-02-17 | 2028-02-03 |   | 2027-07-06 |
| 2027-07-05 | Independence Day (observed) | 2028-03-16 | 2028-03-02 |   | 2027-07-20 |
| 2027-09-06 | Labor Day | 2028-04-20 | 2028-04-05 |   | 2027-08-03 |
| 2027-11-25 | Thanksgiving | 2028-05-18 | 2028-05-04 |   | 2027-08-17 |
| 2027-11-26 | Day after Thanksgiving | 2028-06-15 | 2028-06-01 |   | 2027-08-31 |
| 2027-12-24 | Year-end closing | 2028-07-20 | 2028-07-06 |   | 2027-09-14 |
| 2027-12-27 | Year-end closing | 2028-08-17 | 2028-08-03 |   | 2027-09-28 |
| 2027-12-28 | Year-end closing | 2028-09-21 | 2028-09-07 |   | 2027-10-12 |
| 2027-12-29 | Year-end closing | 2028-10-19 | 2028-10-05 |   | 2027-10-26 |
| 2027-12-30 | Year-end closing | 2028-11-16 | 2028-11-02 |   | 2027-11-09 |
| 2027-12-31 | Year-end closing | 2028-12-21 | 2028-12-07 |   | 2027-11-23 |
| 2028-01-17 | Martin Luther King Jr. Day |   |   |   | 2027-12-07 |
| 2028-04-14 | Good Friday |   |   |   | 2027-12-21 |
| 2028-05-29 | Memorial Day |   |   |   | 2028-01-04 |
| 2028-06-19 | Juneteenth |   |   |   | 2028-01-18 |
| 2028-07-04 | Independence Day |   |   |   | 2028-02-01 |
| 2028-09-04 | Labor Day |   |   |   | 2028-02-15 |
| 2028-11-23 | Thanksgiving |   |   |   | 2028-02-29 |
| 2028-11-24 | Day after Thanksgiving |   |   |   | 2028-03-14 |
| 2028-12-25 | Year-end closing |   |   |   | 2028-03-28 |
| 2028-12-26 | Year-end closing |   |   |   | 2028-04-11 |
| 2028-12-27 | Year-end closing |   |   |   | 2028-04-25 |
| 2028-12-28 | Year-end closing |   |   |   | 2028-05-09 |
| 2028-12-29 | Year-end closing |   |   |   | 2028-05-23 |
|   |   |   |   |   | 2028-06-06 |
|   |   |   |   |   | 2028-06-20 |
|   |   |   |   |   | 2028-07-05 |
|   |   |   |   |   | 2028-07-18 |
|   |   |   |   |   | 2028-08-01 |
|   |   |   |   |   | 2028-08-15 |
|   |   |   |   |   | 2028-08-29 |
|   |   |   |   |   | 2028-09-12 |
|   |   |   |   |   | 2028-09-26 |
|   |   |   |   |   | 2028-10-10 |
|   |   |   |   |   | 2028-10-24 |
|   |   |   |   |   | 2028-11-07 |
|   |   |   |   |   | 2028-11-21 |
|   |   |   |   |   | 2028-12-05 |
|   |   |   |   |   | 2028-12-19 |

**Sheet: Calc**

| Calc |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working columns for the Expedite plan and What if sheets. Nothing to change here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | I: Nothing | I: Extra CEC meeting | I: Priority reading | I: Off-calendar file | I: Priority reading + extra CEC meeting | I: All three | P: Nothing | P: Extra CEC meeting | P: Priority reading | P: Off-calendar file | P: Priority reading + extra CEC meeting | P: All three | F: Nothing | F: Extra CEC meeting | F: Priority reading |
| Event | I | I | I | I | I | I | P | P | P | P | P | P | F | F | F |
| Randomization | 2027-05-07 | 2027-05-07 | 2027-05-07 | 2027-05-07 | 2027-05-07 | 2027-05-07 | 2027-12-10 | 2027-12-10 | 2027-12-10 | 2027-12-10 | 2027-12-10 | 2027-12-10 | 2027-12-10 | 2027-12-10 | 2027-12-10 |
| Priority | No | No | Yes | No | Yes | Yes | No | No | Yes | No | Yes | Yes | No | No | Yes |
| Extra CEC | No | Yes | No | No | Yes | Yes | No | Yes | No | No | Yes | Yes | No | Yes | No |
| Off-calendar file | No | No | No | Yes | No | Yes | No | No | No | Yes | No | Yes | No | No | No |
| 1. Last visit concerned | 2027-08-19 | 2027-08-19 | 2027-08-19 | 2027-08-19 | 2027-08-19 | 2027-08-19 | 2028-03-23 | 2028-03-23 | 2028-03-23 | 2028-03-23 | 2028-03-23 | 2028-03-23 | 2028-06-22 | 2028-06-22 | 2028-06-22 |
| 2. Site entry complete | 2027-08-26 | 2027-08-26 | 2027-08-26 | 2027-08-26 | 2027-08-26 | 2027-08-26 | 2028-03-30 | 2028-03-30 | 2028-03-30 | 2028-03-30 | 2028-03-30 | 2028-03-30 | 2028-06-29 | 2028-06-29 | 2028-06-29 |
| 3. Image upload complete | 2027-08-23 | 2027-08-23 | 2027-08-23 | 2027-08-23 | 2027-08-23 | 2027-08-23 | 2028-03-27 | 2028-03-27 | 2028-03-27 | 2028-03-27 | 2028-03-27 | 2028-03-27 | 2028-06-26 | 2028-06-26 | 2028-06-26 |
| 4. Core lab reading final | 2027-09-14 | 2027-09-14 | 2027-08-31 | 2027-09-14 | 2027-08-31 | 2027-08-31 | 2028-04-18 | 2028-04-18 | 2028-04-04 | 2028-04-18 | 2028-04-04 | 2028-04-04 | 2028-07-18 | 2028-07-18 | 2028-07-05 |
| 5. Last case file sent to the CEC | 2027-09-17 | 2027-09-17 | 2027-09-03 | 2027-09-17 | 2027-09-03 | 2027-09-03 | 2028-04-21 | 2028-04-21 | 2028-04-07 | 2028-04-21 | 2028-04-07 | 2028-04-07 | 2028-07-21 | 2028-07-21 | 2028-07-10 |
| 6. CEC meeting | 2027-10-21 | 2027-09-24 | 2027-10-21 | 2027-10-21 | 2027-09-13 | 2027-09-13 | 2028-05-18 | 2028-04-28 | 2028-05-18 | 2028-05-18 | 2028-04-17 | 2028-04-17 | 2028-08-17 | 2028-07-28 | 2028-08-17 |
| 7. Signed CEC decisions received | 2027-10-28 | 2027-10-01 | 2027-10-28 | 2027-10-28 | 2027-09-20 | 2027-09-20 | 2028-05-25 | 2028-05-05 | 2028-05-25 | 2028-05-25 | 2028-04-24 | 2028-04-24 | 2028-08-24 | 2028-08-04 | 2028-08-24 |
| 8. Core lab cumulative transfer | 2027-09-14 | 2027-09-14 | 2027-08-31 | 2027-09-16 | 2027-08-31 | 2027-09-02 | 2028-04-25 | 2028-04-25 | 2028-04-11 | 2028-04-20 | 2028-04-11 | 2028-04-06 | 2028-07-18 | 2028-07-18 | 2028-07-05 |
| 9. All external data loaded and reconciled | 2027-11-02 | 2027-10-06 | 2027-11-02 | 2027-11-02 | 2027-09-23 | 2027-09-23 | 2028-05-31 | 2028-05-10 | 2028-05-31 | 2028-05-31 | 2028-04-27 | 2028-04-27 | 2028-08-29 | 2028-08-09 | 2028-08-29 |
| 10. Last query cycle closed | 2027-11-12 | 2027-10-18 | 2027-11-12 | 2027-11-12 | 2027-10-05 | 2027-10-05 | 2028-06-12 | 2028-05-22 | 2028-06-12 | 2028-06-12 | 2028-05-09 | 2028-05-09 | 2028-09-11 | 2028-08-21 | 2028-09-11 |
| 11. Coding approved; safety reconciliation signed | 2027-11-16 | 2027-10-20 | 2027-11-16 | 2027-11-16 | 2027-10-07 | 2027-10-07 | 2028-06-14 | 2028-05-24 | 2028-06-14 | 2028-06-14 | 2028-05-11 | 2028-05-11 | 2028-09-13 | 2028-08-23 | 2028-09-13 |
| 12. Soft lock. For the interim: snapshot taken and sent to Larkspur | 2027-11-17 | 2027-10-21 | 2027-11-17 | 2027-11-17 | 2027-10-08 | 2027-10-08 | 2028-06-15 | 2028-05-25 | 2028-06-15 | 2028-06-15 | 2028-05-12 | 2028-05-12 | 2028-09-14 | 2028-08-24 | 2028-09-14 |
| 13. Blinded data review meeting; populations signed |   |   |   |   |   |   | 2028-06-21 | 2028-05-31 | 2028-06-21 | 2028-06-21 | 2028-05-17 | 2028-05-17 | 2028-09-19 | 2028-08-29 | 2028-09-19 |
| 14. Investigator signatures complete |   |   |   |   |   |   | 2028-06-28 | 2028-06-07 | 2028-06-28 | 2028-06-28 | 2028-05-24 | 2028-05-24 | 2028-09-26 | 2028-09-06 | 2028-09-26 |
| 15. HARD LOCK |   |   |   |   |   |   | 2028-06-29 | 2028-06-08 | 2028-06-29 | 2028-06-29 | 2028-05-25 | 2028-05-25 | 2028-09-27 | 2028-09-07 | 2028-09-27 |
| 16. Randomization list released to biostatistics |   |   |   |   |   |   | 2028-06-30 | 2028-06-09 | 2028-06-30 | 2028-06-30 | 2028-05-26 | 2028-05-26 |   |   |   |
| Closed report to the DMC | 2027-12-03 | 2027-11-04 | 2027-12-03 | 2027-12-03 | 2027-10-22 | 2027-10-22 |   |   |   |   |   |   |   |   |   |
| DMC closed meeting | 2027-12-10 | 2027-11-11 | 2027-12-10 | 2027-12-10 | 2027-10-29 | 2027-10-29 |   |   |   |   |   |   |   |   |   |
| DMC letter to the VP, Clinical Affairs | 2027-12-13 | 2027-11-12 | 2027-12-13 | 2027-12-13 | 2027-11-01 | 2027-11-01 |   |   |   |   |   |   |   |   |   |
| TOPLINE |   |   |   |   |   |   | 2028-07-17 | 2028-06-26 | 2028-07-17 | 2028-07-17 | 2028-06-12 | 2028-06-12 |   |   |   |

… (more columns in the original file)

**Sheet: Calc by day**

| Calc by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Topline for every possible last randomization date, with the planned spending. Feeds the What if sheet. Nothing to change here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Last randomization | Step 1 | Step 2 | Step 3 | Step 4 | Step 5 | Step 6 | Step 7 | Step 8 | Step 9 | Step 10 | Step 11 | Step 12 | Step 13 | Step 14 | Step 15 |
| 2027-09-01 | 2027-12-14 | 2027-12-21 | 2027-12-16 | 2028-01-03 | 2028-01-06 | 2028-01-13 | 2028-01-21 | 2028-01-04 | 2028-01-26 | 2028-02-07 | 2028-02-09 | 2028-02-10 | 2028-02-15 | 2028-02-22 | 2028-02-23 |
| 2027-09-02 | 2027-12-15 | 2027-12-22 | 2027-12-17 | 2028-01-04 | 2028-01-07 | 2028-01-14 | 2028-01-24 | 2028-01-04 | 2028-01-27 | 2028-02-08 | 2028-02-10 | 2028-02-11 | 2028-02-16 | 2028-02-23 | 2028-02-24 |
| 2027-09-03 | 2027-12-16 | 2027-12-23 | 2027-12-20 | 2028-01-05 | 2028-01-10 | 2028-01-18 | 2028-01-25 | 2028-01-18 | 2028-01-28 | 2028-02-09 | 2028-02-11 | 2028-02-14 | 2028-02-17 | 2028-02-24 | 2028-02-25 |
| 2027-09-04 | 2027-12-17 | 2028-01-03 | 2027-12-21 | 2028-01-06 | 2028-01-11 | 2028-01-19 | 2028-01-26 | 2028-01-18 | 2028-01-31 | 2028-02-10 | 2028-02-14 | 2028-02-15 | 2028-02-18 | 2028-02-25 | 2028-02-28 |
| 2027-09-05 | 2027-12-18 | 2028-01-03 | 2027-12-21 | 2028-01-06 | 2028-01-11 | 2028-01-19 | 2028-01-26 | 2028-01-18 | 2028-01-31 | 2028-02-10 | 2028-02-14 | 2028-02-15 | 2028-02-18 | 2028-02-25 | 2028-02-28 |
| 2027-09-06 | 2027-12-19 | 2028-01-03 | 2027-12-21 | 2028-01-06 | 2028-01-11 | 2028-01-19 | 2028-01-26 | 2028-01-18 | 2028-01-31 | 2028-02-10 | 2028-02-14 | 2028-02-15 | 2028-02-18 | 2028-02-25 | 2028-02-28 |
| 2027-09-07 | 2027-12-20 | 2028-01-04 | 2027-12-22 | 2028-01-07 | 2028-01-12 | 2028-01-20 | 2028-01-27 | 2028-01-18 | 2028-02-01 | 2028-02-11 | 2028-02-15 | 2028-02-16 | 2028-02-21 | 2028-02-28 | 2028-02-29 |
| 2027-09-08 | 2027-12-21 | 2028-01-05 | 2027-12-23 | 2028-01-10 | 2028-01-13 | 2028-01-21 | 2028-01-28 | 2028-01-18 | 2028-02-02 | 2028-02-14 | 2028-02-16 | 2028-02-17 | 2028-02-22 | 2028-02-29 | 2028-03-01 |
| 2027-09-09 | 2027-12-22 | 2028-01-06 | 2028-01-03 | 2028-01-11 | 2028-01-14 | 2028-01-24 | 2028-01-31 | 2028-01-18 | 2028-02-03 | 2028-02-15 | 2028-02-17 | 2028-02-18 | 2028-02-23 | 2028-03-01 | 2028-03-02 |
| 2027-09-10 | 2027-12-23 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-11 | 2027-12-24 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-12 | 2027-12-25 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-13 | 2027-12-26 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-14 | 2027-12-27 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-15 | 2027-12-28 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-16 | 2027-12-29 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-17 | 2027-12-30 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-18 | 2027-12-31 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-19 | 2028-01-01 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-20 | 2028-01-02 | 2028-01-07 | 2028-01-04 | 2028-01-12 | 2028-01-18 | 2028-01-25 | 2028-02-01 | 2028-01-18 | 2028-02-04 | 2028-02-16 | 2028-02-18 | 2028-02-21 | 2028-02-24 | 2028-03-02 | 2028-03-03 |
| 2027-09-21 | 2028-01-03 | 2028-01-10 | 2028-01-05 | 2028-01-13 | 2028-01-19 | 2028-01-26 | 2028-02-02 | 2028-01-18 | 2028-02-07 | 2028-02-17 | 2028-02-21 | 2028-02-22 | 2028-02-25 | 2028-03-03 | 2028-03-06 |
| 2027-09-22 | 2028-01-04 | 2028-01-11 | 2028-01-06 | 2028-01-14 | 2028-01-20 | 2028-01-27 | 2028-02-03 | 2028-01-18 | 2028-02-08 | 2028-02-18 | 2028-02-22 | 2028-02-23 | 2028-02-28 | 2028-03-06 | 2028-03-07 |
| 2027-09-23 | 2028-01-05 | 2028-01-12 | 2028-01-07 | 2028-01-18 | 2028-01-21 | 2028-01-28 | 2028-02-04 | 2028-01-18 | 2028-02-09 | 2028-02-21 | 2028-02-23 | 2028-02-24 | 2028-02-29 | 2028-03-07 | 2028-03-08 |
| 2027-09-24 | 2028-01-06 | 2028-01-13 | 2028-01-10 | 2028-01-19 | 2028-01-24 | 2028-01-31 | 2028-02-07 | 2028-02-01 | 2028-02-10 | 2028-02-22 | 2028-02-24 | 2028-02-25 | 2028-03-01 | 2028-03-08 | 2028-03-09 |
| 2027-09-25 | 2028-01-07 | 2028-01-14 | 2028-01-11 | 2028-01-20 | 2028-01-25 | 2028-02-01 | 2028-02-08 | 2028-02-01 | 2028-02-11 | 2028-02-23 | 2028-02-25 | 2028-02-28 | 2028-03-02 | 2028-03-09 | 2028-03-10 |
| 2027-09-26 | 2028-01-08 | 2028-01-14 | 2028-01-11 | 2028-01-20 | 2028-01-25 | 2028-02-01 | 2028-02-08 | 2028-02-01 | 2028-02-11 | 2028-02-23 | 2028-02-25 | 2028-02-28 | 2028-03-02 | 2028-03-09 | 2028-03-10 |
| 2027-09-27 | 2028-01-09 | 2028-01-14 | 2028-01-11 | 2028-01-20 | 2028-01-25 | 2028-02-01 | 2028-02-08 | 2028-02-01 | 2028-02-11 | 2028-02-23 | 2028-02-25 | 2028-02-28 | 2028-03-02 | 2028-03-09 | 2028-03-10 |
| 2027-09-28 | 2028-01-10 | 2028-01-18 | 2028-01-12 | 2028-01-21 | 2028-01-26 | 2028-02-02 | 2028-02-09 | 2028-02-01 | 2028-02-14 | 2028-02-24 | 2028-02-28 | 2028-02-29 | 2028-03-03 | 2028-03-10 | 2028-03-13 |
| 2027-09-29 | 2028-01-11 | 2028-01-19 | 2028-01-13 | 2028-01-24 | 2028-01-27 | 2028-02-03 | 2028-02-10 | 2028-02-01 | 2028-02-15 | 2028-02-25 | 2028-02-29 | 2028-03-01 | 2028-03-06 | 2028-03-13 | 2028-03-14 |
| 2027-09-30 | 2028-01-12 | 2028-01-20 | 2028-01-14 | 2028-01-25 | 2028-01-28 | 2028-02-04 | 2028-02-11 | 2028-02-01 | 2028-02-16 | 2028-02-28 | 2028-03-01 | 2028-03-02 | 2028-03-07 | 2028-03-14 | 2028-03-15 |
| 2027-10-01 | 2028-01-13 | 2028-01-21 | 2028-01-18 | 2028-01-26 | 2028-01-31 | 2028-02-07 | 2028-02-14 | 2028-02-01 | 2028-02-17 | 2028-02-29 | 2028-03-02 | 2028-03-03 | 2028-03-08 | 2028-03-15 | 2028-03-16 |
| 2027-10-02 | 2028-01-14 | 2028-01-24 | 2028-01-19 | 2028-01-27 | 2028-02-01 | 2028-02-08 | 2028-02-15 | 2028-02-01 | 2028-02-18 | 2028-03-01 | 2028-03-03 | 2028-03-06 | 2028-03-09 | 2028-03-16 | 2028-03-17 |
| 2027-10-03 | 2028-01-15 | 2028-01-24 | 2028-01-19 | 2028-01-27 | 2028-02-01 | 2028-02-08 | 2028-02-15 | 2028-02-01 | 2028-02-18 | 2028-03-01 | 2028-03-03 | 2028-03-06 | 2028-03-09 | 2028-03-16 | 2028-03-17 |
| 2027-10-04 | 2028-01-16 | 2028-01-24 | 2028-01-19 | 2028-01-27 | 2028-02-01 | 2028-02-08 | 2028-02-15 | 2028-02-01 | 2028-02-18 | 2028-03-01 | 2028-03-03 | 2028-03-06 | 2028-03-09 | 2028-03-16 | 2028-03-17 |
| 2027-10-05 | 2028-01-17 | 2028-01-24 | 2028-01-19 | 2028-01-27 | 2028-02-01 | 2028-02-08 | 2028-02-15 | 2028-02-01 | 2028-02-18 | 2028-03-01 | 2028-03-03 | 2028-03-06 | 2028-03-09 | 2028-03-16 | 2028-03-17 |
| 2027-10-06 | 2028-01-18 | 2028-01-25 | 2028-01-20 | 2028-01-28 | 2028-02-02 | 2028-02-09 | 2028-02-16 | 2028-02-01 | 2028-02-21 | 2028-03-02 | 2028-03-06 | 2028-03-07 | 2028-03-10 | 2028-03-17 | 2028-03-20 |
| 2027-10-07 | 2028-01-19 | 2028-01-26 | 2028-01-21 | 2028-01-31 | 2028-02-03 | 2028-02-10 | 2028-02-17 | 2028-02-01 | 2028-02-22 | 2028-03-03 | 2028-03-07 | 2028-03-08 | 2028-03-13 | 2028-03-20 | 2028-03-21 |
| 2027-10-08 | 2028-01-20 | 2028-01-27 | 2028-01-24 | 2028-02-01 | 2028-02-04 | 2028-02-11 | 2028-02-18 | 2028-02-01 | 2028-02-23 | 2028-03-06 | 2028-03-08 | 2028-03-09 | 2028-03-14 | 2028-03-21 | 2028-03-22 |
| 2027-10-09 | 2028-01-21 | 2028-01-28 | 2028-01-25 | 2028-02-02 | 2028-02-07 | 2028-02-14 | 2028-02-21 | 2028-02-15 | 2028-02-24 | 2028-03-07 | 2028-03-09 | 2028-03-10 | 2028-03-15 | 2028-03-22 | 2028-03-23 |
| 2027-10-10 | 2028-01-22 | 2028-01-28 | 2028-01-25 | 2028-02-02 | 2028-02-07 | 2028-02-14 | 2028-02-21 | 2028-02-15 | 2028-02-24 | 2028-03-07 | 2028-03-09 | 2028-03-10 | 2028-03-15 | 2028-03-22 | 2028-03-23 |
| 2027-10-11 | 2028-01-23 | 2028-01-28 | 2028-01-25 | 2028-02-02 | 2028-02-07 | 2028-02-14 | 2028-02-21 | 2028-02-15 | 2028-02-24 | 2028-03-07 | 2028-03-09 | 2028-03-10 | 2028-03-15 | 2028-03-22 | 2028-03-23 |
| 2027-10-12 | 2028-01-24 | 2028-01-31 | 2028-01-26 | 2028-02-03 | 2028-02-08 | 2028-02-15 | 2028-02-22 | 2028-02-15 | 2028-02-25 | 2028-03-08 | 2028-03-10 | 2028-03-13 | 2028-03-16 | 2028-03-23 | 2028-03-24 |
| 2027-10-13 | 2028-01-25 | 2028-02-01 | 2028-01-27 | 2028-02-04 | 2028-02-09 | 2028-02-16 | 2028-02-23 | 2028-02-15 | 2028-02-28 | 2028-03-09 | 2028-03-13 | 2028-03-14 | 2028-03-17 | 2028-03-24 | 2028-03-27 |
| 2027-10-14 | 2028-01-26 | 2028-02-02 | 2028-01-28 | 2028-02-07 | 2028-02-10 | 2028-02-17 | 2028-02-24 | 2028-02-15 | 2028-02-29 | 2028-03-10 | 2028-03-14 | 2028-03-15 | 2028-03-20 | 2028-03-27 | 2028-03-28 |
| 2027-10-15 | 2028-01-27 | 2028-02-03 | 2028-01-31 | 2028-02-08 | 2028-02-11 | 2028-02-18 | 2028-02-25 | 2028-02-15 | 2028-03-01 | 2028-03-13 | 2028-03-15 | 2028-03-16 | 2028-03-21 | 2028-03-28 | 2028-03-29 |
| 2027-10-16 | 2028-01-28 | 2028-02-04 | 2028-02-01 | 2028-02-09 | 2028-02-14 | 2028-02-21 | 2028-02-28 | 2028-02-15 | 2028-03-02 | 2028-03-14 | 2028-03-16 | 2028-03-17 | 2028-03-22 | 2028-03-29 | 2028-03-30 |
| 2027-10-17 | 2028-01-29 | 2028-02-04 | 2028-02-01 | 2028-02-09 | 2028-02-14 | 2028-02-21 | 2028-02-28 | 2028-02-15 | 2028-03-02 | 2028-03-14 | 2028-03-16 | 2028-03-17 | 2028-03-22 | 2028-03-29 | 2028-03-30 |
| 2027-10-18 | 2028-01-30 | 2028-02-04 | 2028-02-01 | 2028-02-09 | 2028-02-14 | 2028-02-21 | 2028-02-28 | 2028-02-15 | 2028-03-02 | 2028-03-14 | 2028-03-16 | 2028-03-17 | 2028-03-22 | 2028-03-29 | 2028-03-30 |
| 2027-10-19 | 2028-01-31 | 2028-02-07 | 2028-02-02 | 2028-02-10 | 2028-02-15 | 2028-02-22 | 2028-02-29 | 2028-02-15 | 2028-03-03 | 2028-03-15 | 2028-03-17 | 2028-03-20 | 2028-03-23 | 2028-03-30 | 2028-03-31 |
| 2027-10-20 | 2028-02-01 | 2028-02-08 | 2028-02-03 | 2028-02-11 | 2028-02-16 | 2028-02-23 | 2028-03-01 | 2028-02-15 | 2028-03-06 | 2028-03-16 | 2028-03-20 | 2028-03-21 | 2028-03-24 | 2028-03-31 | 2028-04-03 |
| 2027-10-21 | 2028-02-02 | 2028-02-09 | 2028-02-04 | 2028-02-14 | 2028-02-17 | 2028-02-24 | 2028-03-02 | 2028-02-15 | 2028-03-07 | 2028-03-17 | 2028-03-21 | 2028-03-22 | 2028-03-27 | 2028-04-03 | 2028-04-04 |
| 2027-10-22 | 2028-02-03 | 2028-02-10 | 2028-02-07 | 2028-02-15 | 2028-02-18 | 2028-02-25 | 2028-03-03 | 2028-02-15 | 2028-03-08 | 2028-03-20 | 2028-03-22 | 2028-03-23 | 2028-03-28 | 2028-04-04 | 2028-04-05 |
| 2027-10-23 | 2028-02-04 | 2028-02-11 | 2028-02-08 | 2028-02-16 | 2028-02-21 | 2028-02-28 | 2028-03-06 | 2028-02-29 | 2028-03-09 | 2028-03-21 | 2028-03-23 | 2028-03-24 | 2028-03-29 | 2028-04-05 | 2028-04-06 |
| 2027-10-24 | 2028-02-05 | 2028-02-11 | 2028-02-08 | 2028-02-16 | 2028-02-21 | 2028-02-28 | 2028-03-06 | 2028-02-29 | 2028-03-09 | 2028-03-21 | 2028-03-23 | 2028-03-24 | 2028-03-29 | 2028-04-05 | 2028-04-06 |
| 2027-10-25 | 2028-02-06 | 2028-02-11 | 2028-02-08 | 2028-02-16 | 2028-02-21 | 2028-02-28 | 2028-03-06 | 2028-02-29 | 2028-03-09 | 2028-03-21 | 2028-03-23 | 2028-03-24 | 2028-03-29 | 2028-04-05 | 2028-04-06 |
| 2027-10-26 | 2028-02-07 | 2028-02-14 | 2028-02-09 | 2028-02-17 | 2028-02-22 | 2028-02-29 | 2028-03-07 | 2028-02-29 | 2028-03-10 | 2028-03-22 | 2028-03-24 | 2028-03-27 | 2028-03-30 | 2028-04-06 | 2028-04-07 |
| 2027-10-27 | 2028-02-08 | 2028-02-15 | 2028-02-10 | 2028-02-18 | 2028-02-23 | 2028-03-01 | 2028-03-08 | 2028-02-29 | 2028-03-13 | 2028-03-23 | 2028-03-27 | 2028-03-28 | 2028-03-31 | 2028-04-07 | 2028-04-10 |

… (273 more rows and more columns in the original file)

## Note\_to\_Keisha\_Shaw\_TOX-301.docx

[Open the file](output/Note_to_Keisha_Shaw_TOX-301.docx) · Word document, 39 KB

**TOX-301: your dates, and what I need from you**

To: Keisha Shaw From: Lead Data Manager, KMS-TOX-301 August 28, 2026

**Topline cannot be ready for the board on May 18, 2028.** On Ruth's August 7 forecast the earliest date is **June 12, 2028**, three business days before the executive committee on June 15. The date I would promise the board is **August 17**.

| **Interim snapshot** | **DMC letter to you** | **Primary lock** | **Topline**   | **Final lock**     |
|----------------------|-----------------------|------------------|---------------|--------------------|
| October 21, 2027     | November 12, 2027     | May 25, 2028     | June 12, 2028 | September 27, 2028 |

The first pass counted twelve weeks of treatment and then the gel study's eight weeks. This study has more to do. The last subject's confirmation visit can fall as late as March 23. After that come the core lab reading, the events committee, last queries and signatures. No amount of money brings topline to May 18.

These dates use the latest visits the protocol allows, so they can be relied on while enrollment holds at 240 subjects by December 10, 2027. One week later and topline is June 20, after the executive committee. August 17 holds if the last subject is in by February 16, 2028. If the DMC asks for more subjects, every date after its letter moves; at 320, topline is around mid-November 2028.

**What I need you to decide, by September 11 unless I give another date**

1\. **Tell the board now that May 18 is off.** I suggest you commit to August 17 and call June 15 a target.

2\. **Approve \$29,000 of Terrence's \$30,000.** \$8,500 buys an extra committee meeting for the interim. Without it the DMC letter comes on December 13, 2027, after enrollment has ended. It has to reach you by November 24 to be of use. \$20,500 buys faster core lab reading and an extra meeting for the primary lock, and brings topline forward five weeks. That leaves \$1,000 and no way to buy back a later slip.

3\. **Keep subject data by arm to Randy and one programmer until the final lock.** Sites are still blinded and still judging recurrence.

4\. **Settle a gap in the protocol with Ruth, by October 9.** The site collects the unit when closure is first seen. If the closure is not confirmed, the protocol does not say whether the subject gets a new one.

5\. **Name a stand-in for me by September 30,** so that a page can be released when I am away.

**How the plan answers the kickoff requests**

| **Who asked** | **For what**                                                 | **Answer**                                                                                                                                                                         |
|---------------|--------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| You           | Lock on Week 12 and the core lab reading, add the rest later | No. The confirmation visit is half of the endpoint, and we would be changing the main result after seeing the arms. Instead we finish each subject as soon as the visits are done. |
| Ruth          | Query sites when they differ from the core lab on closure    | No. It would show the investigator the core lab's answer. The protocol sends these cases to the committee.                                                                         |
| Thuy          | Unit data in the EDC for everyone                            | No. The unit file shows the arm even without the arm column. The same goes for the kit lot in the randomization file, which we are removing.                                       |
| Randy         | Wear time before the data review                             | Yes, from a file that holds wear hours only.                                                                                                                                       |
| Randy         | Listings by arm for the team after the primary lock          | Not until the final lock. Group tables are fine.                                                                                                                                   |
| Larkspur      | Unit data straight from Thuy's group                         | Yes. Both are unblinded, and we log the transfer.                                                                                                                                  |
| Leilani       | Coding conventions                                           | Yes, in Appendix A. The dictionary stays fixed from before the primary lock to the final lock.                                                                                     |
| Fatima        | EDC first, then monthly and weekly reconciliation            | Yes. She also needs to close the study team's access to complaint files, which will show opened units.                                                                             |

Your signature also approves three departures from our SOPs (section 13 of the plan). The lock calendar recalculates every date when Ruth's forecast changes, and I will send you the new dates each month.
