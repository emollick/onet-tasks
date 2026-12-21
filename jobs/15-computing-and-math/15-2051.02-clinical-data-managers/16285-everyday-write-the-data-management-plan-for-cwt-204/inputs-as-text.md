# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CWT-204\_DM\_Kickoff\_Minutes\_2026-12-03.docx

[Open the file](inputs/CWT-204_DM_Kickoff_Minutes_2026-12-03.docx) · Word document, 39 KB

#### CWT-204 (VELA) data management kickoff: minutes

| **Date and place** | Thursday 3 December 2026, 10:00 to 11:30, Conference Room B, Miami, and Teams |
|--------------------|-------------------------------------------------------------------------------|
| **Notes by**       | Sara Mejia. Circulated 4 December, no corrections received by 9 December      |

##### Present

| **Name**             | **Role on CWT-204**                    | **E-mail**                     |
|----------------------|----------------------------------------|--------------------------------|
| Danielle Simmons     | Director, Clinical Data Management     | dsimmons@coralwaytissue.com    |
| Sara Mejia           | Lead Clinical Data Manager (DM Lead)   | smejia@coralwaytissue.com      |
| Christina Arnold     | Clinical Project Manager               | carnold@coralwaytissue.com     |
| Keith Tesfaye        | Biostatistics Lead                     | ktesfaye@coralwaytissue.com    |
| Pedro Montgomery, MD | Medical Monitor                        | pmontgomery@coralwaytissue.com |
| Mason Scott          | Safety Lead                            | mscott@coralwaytissue.com      |
| Oscar Hart           | Clinical Systems, EDC build and access | ohart@coralwaytissue.com       |
| Madison Martin       | Medical Coder                          | mmartin@coralwaytissue.com     |
| Keoni Gray           | Quality Assurance Manager              | kgray@coralwaytissue.com       |

##### 1. Study and timeline

- Christina went through protocol v2.0 and the study timeline. 16 sites, 180 randomized, first subject screened 23 February 2027.

- One interim cut (72 subjects) and one final lock. No other cuts are planned. Safety tables for the DSMB come out of the same interim cut.

##### 2. Systems

- EDC is Formant v7.4. Oscar is building from the inventory. Four site roles: Investigator, Coordinator, Blinded Evaluator, Read-only. The Blinded Evaluator role sees only WIMG and WEVAL.

- Sponsor roles: CRA (view, verify, query), Data Manager (view, query, no data edit), Coder (view coded forms), Medical Monitor (view), Safety (view AE, SAE, DTH, AMP), Administrator (Oscar and one backup in Clinical Systems).

- Oscar hides the GA form and the AE field 'relationship to study graft' from the Medical Monitor and Coder roles (see section 4).

- Access on FRM-IT-011, after training is on file. No shared accounts.

##### 3. Data entry and corrections

**Decision D1.** Sites enter eCRF data within 3 working days of the visit, not 5. Visits are weekly and the core lab, Pedro and the CRAs need each week's data before the next visit. SAEs stay at 24 hours.

**Decision D2.** No self-evident corrections. Data Management edits nothing in the EDC, and every change goes through a query or the site. Some Puerto Rico and Hialeah source notes will be in Spanish. Sites enter English. If a verbatim term arrives in Spanish we query for the English term, and we do not translate it ourselves.

- Paper Diary Backup (PROB): site enters the page within 3 working days and attaches the scan. Data Management checks every PROB page against the scan.

- ePRO data cannot be edited by anyone at the site. A correction needs the vendor's data change form, signed by the investigator.

##### 4. Blinding

**Decision D3.** Blinded until hard lock: Keith and his team, Pedro, Madison, Christina and Danielle. Sara, Oscar and his backup, Mason and the CRAs can see assignment by subject because they work with the graft pages or with cases. Nobody at the company makes a count or table by group before lock.

- Items that show the group: the GA form, the AE field 'relationship to study graft', the IRT allocation file and the graft tracking extract. Sara removes these from every listing that goes to a blinded person. If Pedro needs causality for a case he gets it from the investigator's narrative through Mason, case by case, and it is logged.

- Restricted folder access: Sara and Oscar. The independent statistician is at Tamiami Biostatistics Group (mailbox cwt204-indstat@coralwaytissue.com). For the interim, Randwell sends the allocation file straight to them.

##### 5. Coding

**Decision D4.** Madison codes everything. Start on MedDRA 29.1 and WHODrug Global B3 September 2026, then follow the SOP for version changes. AE, medical history, concomitant procedures and cause of death in MedDRA. Medications in WHODrug. Indication (CMINDC) in MedDRA.

- Pick-list data (prior ulcer treatments, dressings, offloading) is not dictionary coded. Topical antimicrobials are recorded as medications and are coded.

- Pedro reviews coding monthly, from a listing without the items in section 4.

##### 6. External data

**Decision D5.** Sources, frequencies and match keys are as in the External Data Register. Every file is cumulative, so each one replaces the last. The IRT feed is the exception.

- Image tracking matters most, because a missing Week 12 or Week 14 image counts as not closed. Sara will run the image check (WIMG against the core lab file) every week when the file lands, and Christina's CRAs chase gaps within 2 working days while the visit window may still be open.

- The final core lab file can be ready 7 working days after the last image. The others are faster. That fits the SOP's Day +8.

##### 7. Safety

**Decision D6.** SAE reconciliation is monthly, not every 3 months, because of the tissue-related events of special interest. Sara and Mason do it by the 15th of each month (next working day if closed) and sign FRM-DM-021. Last one before each cut and lock as in the SOP.

- SafeLedger is the source for regulatory reporting, the EDC for the analysis. Neither is changed to match the other without source from the site.

##### 8. Review, reports and deviations

**Decision D7.** DM status report every two weeks, on Wednesday, from the first Wednesday after first subject screened. Weekly from the lock-readiness meeting to lock. Goes to the whole team, without data by group.

- Pedro does a medical review of AEs, medical history, medications and labs monthly. Christina's CRAs do source verification under the Monitoring Plan. Keith's team reviews blinded test runs of the analysis datasets at their own pace and sends findings to Sara.

- Christina keeps the deviation log in the CTMS. Sara sends a monthly listing of deviations that can be seen in the data (visit out of window, missed visit or image, eligibility, stratum error). Team classifies them before lock, with the group hidden.

##### 9. Interim and final lock

**Decision D8.** Interim follows SOP Table 3 with no changes.

**Decision D9.** Final lock follows SOP Table 4, except that final datasets go to Biostatistics 1 working day after hard lock, not 2. Keith needs 20 working days for topline and the Board date is 18 January 2029. Oscar confirmed his export runs overnight.

- QC sample sizes as in the SOP. Danielle will assign a data manager from another study as QC reviewer.

- Biostatistics maps to SDTM after delivery. Data Management delivers the raw SAS datasets.

##### Actions

| **No.** | **Action**                                              | **Owner** | **Due**     |
|---------|---------------------------------------------------------|-----------|-------------|
| 1       | Write DMP v1.0 on FRM-DM-003A                           | Sara      | 16 Dec 2026 |
| 2       | eCRF specifications final                               | Oscar     | 18 Dec 2026 |
| 3       | Vendor signatures on DTA-204-03 and DTA-204-04          | Sara      | 8 Jan 2027  |
| 4       | Blinding Plan to v1.0, to match decision D3             | Keith     | 15 Jan 2027 |
| 5       | Name the backup administrator and file training records | Oscar     | 15 Jan 2027 |

## CWT-204\_External\_Data\_Register\_v0.5.xlsx

[Open the file](inputs/CWT-204_External_Data_Register_v0.5.xlsx) · Excel workbook, 11 KB

**Sheet: Sources**

| CWT-204 external data register, v0.5, 9 Dec 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All files arrive by SFTP: /cwt204/incoming/&lt;ID&gt;. Restricted files go to /cwt204/restricted, access by named list only. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Data | Source / owner | Content | Format | Mode | Frequency | File name | Restricted (shows arm) | Test file planned | First production transfer | Lead time for a final file | Mailbox | Agreement |
| EXT-01 | Wound images and planimetry | Planimetrix Imaging Core Lab, Durham, NC | Ulcer area, depth and volume by visit; blinded closure adjudication (two readers plus arbiter) | CSV, UTF-8 | Cumulative | Weekly, Monday | CWT204\_PLX\_WOUND\_YYYYMMDD.csv | No | 2027-01-20 | 2027-03-01 | Reads are released 5 working days after image upload | cwt204-imaging@coralwaytissue.com | DTA-204-01, signed 24 Nov 2026 |
| EXT-02 | Central laboratory results | Gulfline Reference Laboratories, Tampa, FL | HbA1c, creatinine / eGFR, albumin, prealbumin, CRP, CBC; units, ranges, flags | SAS transport (XPT v5) | Cumulative | Monthly, 5th of the month or next working day | CWT204\_GRL\_LAB\_YYYYMMDD.xpt | No | 2027-01-22 | 2027-03-05 | Results final 3 working days after collection | cwt204-lab@coralwaytissue.com | DTA-204-02, signed 2 Dec 2026 |
| EXT-03 | ePRO: daily pain score, Wound-QoL | Diarica ePRO (subject handheld, English and Spanish) | Daily ulcer pain 0-10; Wound-QoL at BL, W4, W8, W12, W24; device time stamps; language | CSV, UTF-8 | Cumulative | Every two weeks, Tuesday | CWT204\_DIA\_EPRO\_YYYYMMDD.csv | No | 2027-01-27 | 2027-03-02 | Devices sync nightly | cwt204-epro@coralwaytissue.com | DTA-204-03, in vendor review |
| EXT-04A | IRT: randomization feed | Randwell IRT | Subject ID, randomization number, date, stratum. No treatment assignment | API to EDC | Transactional | Nightly, and on randomization | n/a (API log retained) | No | 2027-01-28 | 2027-02-12 | Real time | cwt204-irt@coralwaytissue.com | DTA-204-04, in vendor review |
| EXT-04B | IRT: allocation file | Randwell IRT | Subject ID, randomization number, assigned arm | CSV, password protected | Cumulative | Monthly, first working day | CWT204\_RW\_ALLOC\_YYYYMMDD.csv | YES | 2027-01-28 | 2027-04-01 | Same day on request | cwt204-irt@coralwaytissue.com | DTA-204-04, in vendor review |
| EXT-05 | Graft distribution and tracking | TissueTrack (internal HCT/P tracking system), Tissue Operations | Graft serial number, donor lot, size, expiry, ship date, site, subject ID, final disposition (applied, discarded, returned) | CSV extract | Cumulative | Monthly, 10th of the month or next working day | CWT204\_TT\_GRAFT\_YYYYMMDD.csv | YES | 2027-02-03 | 2027-04-12 | Same day on request | cwt204-graft@coralwaytissue.com | Internal agreement ITA-204-01, signed 1 Dec 2026 |
| INT-01 | Serious adverse events | SafeLedger (internal safety database), Safety | SAE case data | Excel listing | All cases to date | See kickoff minutes | CWT204\_SL\_SAE\_YYYYMMDD.xlsx | No | n/a | First month with an SAE | Same day on request | cwt204-safety@coralwaytissue.com | Covered by SMP-CWT-204 |

**Sheet: Reconciliation**

| Reconciliation keys |   |   |   |   |   |
|---|---|---|---|---|---|
| ID | eCRF forms | Match key | Fields compared | Tolerance | Who resolves |
| EXT-01 | WIMG, WEVAL, UNS | Subject ID + visit + image date | Image taken Y/N, image date, device serial number | Dates must match exactly. Area is not compared with WEVAL ruler size. | Site (dates, missing uploads) or core lab (wrong subject or visit label) |
| EXT-02 | LBC, DM | Subject ID + visit + accession number | Collection date and time, sex, year of birth | Date exact, time within 60 minutes | Site (collection details) or laboratory (requisition errors) |
| EXT-03 | PROC, PROB, EOS | Subject ID + visit (Wound-QoL), subject ID + date (pain) | Completed Y/N, completion date, duplicates, entries after EOS | Wound-QoL within the visit window | Site, or vendor by signed data change form |
| EXT-04A | RAND, WIMG, UH, IE | Subject ID | Randomization number and date; stratum against BL ulcer area and ulcer onset date; randomized subjects all eligible at BL | Exact. Stratum differences are listed, not corrected in the IRT | Site, with Biostatistics informed of stratum differences |
| EXT-04B | GA (presence only) | Subject ID + randomization number | Subject in both IRT feeds; graft pages exist only for the graft arm | Exact | Unblinded data manager only |
| EXT-05 | GA | Graft serial number | Subject ID, application date, size, disposition; each shipped graft has one final disposition | Exact | Site or Tissue Operations, unblinded data manager only |
| INT-01 | AE, SAE, DTH, AMP | Subject ID + event term + onset date | Verbatim and preferred term, onset and end dates, seriousness criteria, causality, outcome, death date and cause, action taken | Exact, except terms that differ in wording but not in meaning | Site for source data, Safety for SafeLedger updates |

**Sheet: File layouts**

| File layouts |   |   |   |
|---|---|---|---|
| From the transfer agreements. |   |   |   |
| ID | Field | Type | Description |
| EXT-01 | SUBJID | Char 6 | Subject ID, SS-NNN |
| EXT-01 | VISIT | Char 4 | S1 ... W24, UNS |
| EXT-01 | IMGDT | Date | Image date, YYYY-MM-DD |
| EXT-01 | DEVSN | Char 12 | Camera serial number |
| EXT-01 | AREA | Num 6.2 | Ulcer area, cm2 |
| EXT-01 | DEPTH | Num 4.1 | Maximum depth, mm |
| EXT-01 | VOLUME | Num 6.2 | Volume, cm3 |
| EXT-01 | IMGQUAL | Char 1 | 1 readable, 2 limited, 3 not readable |
| EXT-01 | CLOSADJ | Char 1 | Adjudicated closure, Y / N / U |
| EXT-01 | READDT | Date | Final read date |
| EXT-02 | SUBJID | Char 6 | Subject ID |
| EXT-02 | VISIT | Char 4 | S1, W6, W12, UNS |
| EXT-02 | ACCN | Char 10 | Accession number |
| EXT-02 | LBDTC | Char 16 | Collection date and time, ISO 8601 |
| EXT-02 | LBTESTCD | Char 8 | Test code |
| EXT-02 | LBORRES | Char 20 | Result as reported |
| EXT-02 | LBORRESU | Char 12 | Unit |
| EXT-02 | LBORNRLO | Char 10 | Range low |
| EXT-02 | LBORNRHI | Char 10 | Range high |
| EXT-02 | LBNRIND | Char 8 | Flag |
| EXT-02 | SEX | Char 1 | From requisition |
| EXT-02 | BRTHYR | Num 4 | From requisition |
| EXT-03 | SUBJID | Char 6 | Subject ID |
| EXT-03 | QSCAT | Char 12 | PAIN or WOUNDQOL |
| EXT-03 | QSTESTCD | Char 8 | Item code |
| EXT-03 | QSORRES | Char 4 | Response |
| EXT-03 | QSDTC | Char 19 | Completion time, ISO 8601 |
| EXT-03 | LANG | Char 2 | EN / ES |
| EXT-03 | DEVID | Char 10 | Handset ID |
| EXT-04A | SUBJID | Char 6 | Subject ID |
| EXT-04A | RANDNO | Char 5 | Randomization number |
| EXT-04A | RANDDT | Date | Randomization date |
| EXT-04A | STRAREA | Char 1 | 1 = 5 cm2 or less, 2 = over 5 cm2 |
| EXT-04A | STRDUR | Char 1 | 1 = 6 months or less, 2 = over 6 months |
| EXT-04B | SUBJID | Char 6 | Subject ID |
| EXT-04B | RANDNO | Char 5 | Randomization number |
| EXT-04B | ARM | Char 8 | AMNIVELA / SOC |
| EXT-05 | GRAFTSN | Char 11 | Graft serial number |
| EXT-05 | DONLOT | Char 9 | Donor lot |
| EXT-05 | SIZE | Char 7 | For example 2x3 cm |
| EXT-05 | EXPDT | Date | Expiry |
| EXT-05 | SHIPDT | Date | Ship date |
| EXT-05 | SITEID | Char 2 | Site |
| EXT-05 | SUBJID | Char 6 | Blank until applied |
| EXT-05 | APPLDT | Date | Application date |
| EXT-05 | DISPOS | Char 10 | APPLIED / DISCARDED / RETURNED / IN STOCK |

## CWT-204\_Protocol\_v2.0\_Extract.pdf

[Open the file](inputs/CWT-204_Protocol_v2.0_Extract.pdf) · PDF, 49 KB

```
--- page 1 of 3 ---
Coral Way Tissue Sciences, Inc.  Confidential
CWT-204 v2.0
12 November 2026. Extract for planning documents.
Page 1 of 3
Protocol CWT-204 (VELA)
A Phase 3, Multicenter, Randomized, Evaluator-Blinded, Controlled Study of AmniVela (Dehydrated
Human Amnion/Chorion Membrane) plus Standard of Care versus Standard of Care Alone in Adults with
Chronic Diabetic Foot Ulcers
Protocol version
2.0, 12 November 2026
Sponsor
Coral Way Tissue Sciences, Inc., Miami, Florida
Product
AmniVela, human tissue allograft studied under an IND in support of a Biologics License
Application
Medical Monitor
Pedro Montgomery, MD
This extract
Synopsis and sections 6, 7, 8.4, 9 and 11, for planning documents. The full protocol is in the
eTMF.
Synopsis
Item
Description
Population
Adults with type 1 or type 2 diabetes and a full-thickness foot ulcer (Wagner grade 1 or 2) of 1
to 20 cm2, present for 4 weeks to 12 months, with adequate perfusion
Design
Two parallel groups, 1:1, after a 14-day run-in on standard of care. Subjects whose ulcer area
falls by 30% or more in the run-in are not randomized
Sample size
180 randomized (90 per group). About 260 screened
Sites
16 in the United States, including 2 in Puerto Rico
Graft group
AmniVela applied at Baseline and weekly up to Week 11 or until closure (at most 12
applications), plus standard of care
Control group
Standard of care: debridement, moist dressing, offloading
Duration per subject
About 26 weeks: 2 weeks run-in, 12 weeks treatment, 12 weeks follow-up
Primary endpoint
Complete closure of the target ulcer by Week 12, confirmed two weeks later, by blinded
central adjudication of images
Key secondary endpoints
1. Time to complete closure. 2. Percent change in ulcer area from Baseline to Week 12
(central planimetry)
Other secondary endpoints
Closure by the blinded site evaluator; ulcer recurrence to Week 24; daily ulcer pain (0-10);
Wound-QoL score
Safety
Adverse events, serious adverse events, adverse events of special interest, laboratory tests
6. Schedule of assessments
Visits are counted from the randomization date, which is Day 1. The Week N target date is the randomization
date plus 7 x N days. All subjects follow the full schedule, whether or not the ulcer has closed.

--- page 2 of 3 ---
Coral Way Tissue Sciences, Inc.  Confidential
CWT-204 v2.0
12 November 2026. Extract for planning documents.
Page 2 of 3
Table 6-1. Visit windows
Visit
Target date
Window (days)
S1 Screening
Randomization date - 14 days
-3 / +3
S2 Run-in check
Randomization date - 7 days
-2 / +2
BL Baseline, randomization
Randomization date (Day 1)
none
W1 to W12, weekly
Randomization date + 7 x N days
-2 / +2
W14 Closure confirmation
Randomization date + 98 days
-3 / +3
W16 Follow-up
Randomization date + 112 days
-5 / +5
W24 End of study
Randomization date + 168 days
-7 / +7
Table 6-2. Schedule of assessments
Assessment
S1
S2
BL
W1-3
W4
W5
W6
W7
W8
W9-11
W12
W14
W16
W24
Informed consent
X
Eligibility
X
X
Demographics
X
Medical and ulcer history
X
Physical examination
X
X
X
Vital signs
X
X
X
X
X
X
Limb perfusion (ABI / TBI)
X
Pregnancy test (a)
X
X
Central laboratory tests (b)
X
X
X
Randomization (IRT)
X
Ulcer imaging
X
X
X
X
X
X
X
X
X
X
X
X
X
X
Blinded evaluator assessment
X
X
X
X
X
X
X
X
X
X
X
X
Ulcer infection assessment
X
X
X
X
X
X
X
X
X
X
X
X
X
X
Debridement as needed
X
X
X
X
X
X
X
X
X
X
X
Standard of care
X
X
X
X
X
X
X
X
X
X
X
X
Graft application (c)
X
X
X
X
X
X
X
X
Wound-QoL (ePRO)
X
X
X
X
X
Recurrence check (d)
X
X
Daily pain diary (ePRO)
X
X
X
X
X
X
X
X
X
X
AEs, medications, procedures
X
X
X
X
X
X
X
X
X
X
X
X
X
X
(a) Women of childbearing potential. (b) HbA1c, creatinine with eGFR, albumin, prealbumin, CRP, CBC. (c) Graft group only,
until closure. (d) Subjects with confirmed closure.
7. Randomization and blinding
7.1 Subjects are randomized 1:1 in the interactive response technology system (IRT), stratified by Baseline ulcer
area (5 cm2 or less, over 5 cm2) and ulcer duration (6 months or less, over 6 months).
7.2 The graft is visible, so subjects and treating investigators know the assigned group. Closure is judged at each
site by an evaluator who does not treat the subject or see the treatment record, and centrally by two blinded

--- page 3 of 3 ---
Coral Way Tissue Sciences, Inc.  Confidential
CWT-204 v2.0
12 November 2026. Extract for planning documents.
Page 3 of 3
readers with a third reader for disagreements.
7.3 Sponsor staff who make decisions on medical review, coding or analysis do not have access to treatment
assignment by subject or to summaries by group until the database is locked. Interim results by group are seen
only by the independent statistician and the Data and Safety Monitoring Board (DSMB).
8.4 Adverse events of special interest
• Infection of the target ulcer, including osteomyelitis
• Amputation of any part of the target limb
• Suspected transmission of infection from the graft
• Suspected allergic or immune reaction to the graft
Adverse events are collected from consent to Week 24. Sites report serious adverse events in the EDC within 24
hours of awareness, with a paper form as backup.
9. Statistical considerations relevant to data handling
9.1 The primary analysis includes all randomized subjects in the group assigned. A subject with a missing
closure adjudication at Week 12 or Week 14 is counted as not closed, so missing images have a direct effect on
the primary result.
9.2 Complete closure means full re-epithelialization with no drainage and no need for a dressing, at two study
visits two weeks apart.
9.4 One interim analysis is planned when the 72nd randomized subject has reached the Week 14 visit or
withdrawn. The independent statistician assesses futility and re-estimates the sample size. The DSMB receives
the results. The cut-off date is the planned date of that visit including its window.
9.5 The final analysis follows lock of the database after the last subject completes Week 24. No analysis by
group is made by the Sponsor before then.
11. Data handling and record keeping
11.1 Site staff enter data in a validated electronic data capture system that meets 21 CFR Part 11. Source
records stay at the site. The investigator signs each casebook electronically.
11.2 Data from the central laboratory, imaging core laboratory, electronic diary and IRT are transferred to the
Sponsor under written agreements and reconciled with the EDC.
11.3 The Sponsor prepares a Data Management Plan covering data collection, cleaning, coding, transfer and
database lock. Coding uses MedDRA and WHODrug Global.
11.4 Subjects are identified by subject number only. Names, initials and full dates of birth are not recorded in the
EDC. Image files are checked by the core laboratory so that no face or identifying mark is kept.
11.5 Graft serial numbers are recorded for each application so that every graft can be traced from donor to
recipient, as 21 CFR Part 1271 requires.
11.6 Important protocol deviations are those that may affect the rights, safety or well-being of a subject or the
reliability of the primary endpoint. They are classified before database lock without knowledge of treatment
group.
```

## CWT-204\_Study\_Timeline\_v0.4.xlsx

[Open the file](inputs/CWT-204_Study_Timeline_v0.4.xlsx) · Excel workbook, 12 KB

**Sheet: Milestones**

| CWT-204 (VELA) study timeline, v0.4, 7 Dec 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Blank dates are data management milestones, to be set in the Data Management Plan. |   |   |   |   |   |
| ID | Milestone | Owner | Planned date | Status | Comment |
| M01 | Protocol v2.0 approved | Christina Arnold | 2026-11-12 | Done |   |
| M02 | Data management kickoff | Sara Mejia | 2026-12-03 | Done | Minutes filed in eTMF |
| M03 | eCRF specifications final | Oscar Hart | 2026-12-18 | On track |   |
| M04 | Data Management Plan v1.0 signed | Sara Mejia | 2027-01-15 | On track |   |
| M05 | Data Validation Plan v1.0 signed | Sara Mejia | 2027-01-15 | On track |   |
| M06 | EDC user acceptance testing starts | Oscar Hart | 2027-01-19 | Planned |   |
| M07 | EDC user acceptance testing ends | Oscar Hart | 2027-01-29 | Planned |   |
| M08 | First site initiated | Christina Arnold | 2027-02-09 | Planned | Site 01 |
| M09 | EDC go-live (production release) | Oscar Hart | 2027-02-12 | Planned | IRT feed goes live the same day |
| M10 | First subject screened | Christina Arnold | 2027-02-23 | Planned |   |
| M11 | First subject randomized | Christina Arnold | 2027-03-09 | Planned |   |
| M12 | 72nd subject randomized | Christina Arnold | 2027-09-13 | Projected | From the enrollment plan |
| M13 | Interim data cut-off | Sara Mejia |   | DM to set | 72nd subject's Week 14 visit, see protocol 9.4 |
| M14 | Interim snapshot delivered | Sara Mejia |   | DM to set |   |
| M15 | DSMB interim meeting | Christina Arnold | 2028-02-17 | Booked |   |
| M16 | Last subject screened | Christina Arnold | 2028-04-28 | Projected |   |
| M17 | Last subject randomized | Christina Arnold | 2028-05-12 | Projected | 180th subject |
| M18 | Last subject last visit (LSLV) | Sara Mejia |   | DM to set |   |
| M19 | Soft lock | Sara Mejia |   | DM to set |   |
| M20 | Hard lock | Sara Mejia |   | DM to set |   |
| M21 | Final datasets to Biostatistics | Sara Mejia |   | DM to set |   |
| M22 | Topline results | Keith Tesfaye | 2029-01-18 | Fixed | Board date. Biostatistics needs 20 working days from datasets |

**Sheet: Enrollment plan**

| Enrollment plan, 16 sites |   |   |   |
|---|---|---|---|
| Assumes about 30% screen and run-in failure. |   |   |   |
| Month | Planned screened | Planned randomized | Cumulative randomized |
| Feb 2027 | 4 | 0 | 0 |
| Mar 2027 | 8 | 4 | 4 |
| Apr 2027 | 15 | 8 | 12 |
| May 2027 | 18 | 12 | 24 |
| Jun 2027 | 19 | 13 | 37 |
| Jul 2027 | 19 | 13 | 50 |
| Aug 2027 | 21 | 14 | 64 |
| Sep 2027 | 21 | 15 | 79 |
| Oct 2027 | 20 | 14 | 93 |
| Nov 2027 | 17 | 13 | 106 |
| Dec 2027 | 15 | 10 | 116 |
| Jan 2028 | 19 | 13 | 129 |
| Feb 2028 | 21 | 14 | 143 |
| Mar 2028 | 22 | 15 | 158 |
| Apr 2028 | 19 | 15 | 173 |
| May 2028 | 0 | 7 | 180 |

**Sheet: Sites**

| Participating sites |   |   |   |   |
|---|---|---|---|---|
| Subject ID = site number, hyphen, three-digit sequence (example 05-003). |   |   |   |   |
| Site no. | Site | City | State | Planned activation |
| 01 | Biscayne Foot &amp; Wound Institute | Miami | FL | Feb 2027 |
| 02 | Hialeah Podiatric Research | Hialeah | FL | Feb 2027 |
| 03 | Tampa Gulf Wound Center | Tampa | FL | Mar 2027 |
| 04 | Orange Blossom Clinical Research | Orlando | FL | Mar 2027 |
| 05 | Centro de Heridas del Norte | Bayamón | PR | Mar 2027 |
| 06 | Ponce Clinical Investigations | Ponce | PR | Apr 2027 |
| 07 | Savannah Limb Preservation Group | Savannah | GA | Mar 2027 |
| 08 | Peachtree Wound Research | Atlanta | GA | Apr 2027 |
| 09 | Magnolia Podiatry Associates | Jackson | MS | Apr 2027 |
| 10 | Rio Bravo Foot Specialists | McAllen | TX | Apr 2027 |
| 11 | Alamo Diabetic Limb Clinic | San Antonio | TX | May 2027 |
| 12 | Bayou City Wound Study Center | Houston | TX | May 2027 |
| 13 | Sonoran Foot &amp; Ankle Research | Tucson | AZ | May 2027 |
| 14 | Central Valley Wound Institute | Fresno | CA | Jun 2027 |
| 15 | Piedmont Vascular &amp; Wound | Greensboro | NC | Jun 2027 |
| 16 | Ohio River Podiatric Trials | Louisville | KY | Jun 2027 |

**Sheet: Company holidays**

| Coral Way Tissue Sciences, Inc. holiday calendar, Dec 2026 to Feb 2029 |   |
|---|---|
| Issued by Human Resources. Offices closed on these dates. |   |
| Date | Holiday |
| 2026-12-24 | Christmas Eve |
| 2026-12-25 | Christmas Day |
| 2027-01-01 | New Year's Day |
| 2027-01-18 | Martin Luther King Jr. Day |
| 2027-02-15 | Presidents' Day |
| 2027-05-31 | Memorial Day |
| 2027-06-18 | Juneteenth (observed) |
| 2027-07-05 | Independence Day (observed) |
| 2027-09-06 | Labor Day |
| 2027-11-25 | Thanksgiving Day |
| 2027-11-26 | Day after Thanksgiving |
| 2027-12-24 | Christmas Day (observed) |
| 2027-12-31 | New Year's Day 2028 (observed) |
| 2028-01-17 | Martin Luther King Jr. Day |
| 2028-02-21 | Presidents' Day |
| 2028-05-29 | Memorial Day |
| 2028-06-19 | Juneteenth |
| 2028-07-04 | Independence Day |
| 2028-09-04 | Labor Day |
| 2028-11-23 | Thanksgiving Day |
| 2028-11-24 | Day after Thanksgiving |
| 2028-12-25 | Christmas Day |
| 2029-01-01 | New Year's Day |
| 2029-01-15 | Martin Luther King Jr. Day |
| 2029-02-19 | Presidents' Day |

**Sheet: Study documents**

| Study document list |   |   |   |
|---|---|---|---|
| Document | Version | Status | Owner |
| CWT-204 Protocol | 2.0 | Final, 12 Nov 2026 | Christina Arnold |
| DMP-CWT-204 Data Management Plan | 1.0 | To be written | Sara Mejia |
| DVP-CWT-204 Data Validation Plan (edit checks, manual listings) | 0.3 | Draft | Sara Mejia |
| CCG-CWT-204 eCRF Completion Guidelines | 0.2 | Draft | Sara Mejia |
| MON-CWT-204 Monitoring Plan | 1.0 | Final, 1 Dec 2026 | Christina Arnold |
| SMP-CWT-204 Safety Management Plan | 1.0 | Final, 30 Nov 2026 | Mason Scott |
| SAP-CWT-204 Statistical Analysis Plan | 0.1 | Draft | Keith Tesfaye |
| IMC-CWT-204 Imaging Charter | 1.0 | Final, 24 Nov 2026 | Christina Arnold |
| DSMB-CWT-204 DSMB Charter | 1.0 | Final, 20 Nov 2026 | Christina Arnold |
| BLD-CWT-204 Blinding Plan | 0.2 | Draft | Keith Tesfaye |

## CWT-204\_eCRF\_Inventory\_v0.6.xlsx

[Open the file](inputs/CWT-204_eCRF_Inventory_v0.6.xlsx) · Excel workbook, 11 KB

**Sheet: Forms**

| CWT-204 eCRF inventory, build v0.6, 8 Dec 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Formant EDC v7.4. English screens only. |   |   |   |   |   |   |
| Form | Name | CDASH / SDTM domain | Visits | Completed by | Free-text terms | Notes |
| ICF | Informed Consent | DS | S1 | Coordinator |   | Consent version and language (English / Spanish) recorded. Re-consent adds a row. |
| DM | Demographics | DM | S1 | Coordinator |   |   |
| IE | Eligibility Criteria | IE | S1, BL | Investigator |   | Repeated at BL after the run-in (ulcer area reduction under 30%). |
| MH | Medical and Surgical History | MH | S1 | Coordinator | MHTERM | Log form. |
| UH | Target Ulcer History | FA | S1 | Coordinator |   | Ulcer onset date, location, Wagner grade. Prior ulcer treatments from a pick-list. |
| PE | Physical Examination | PE | S1, W12, W24 | Investigator |   | Clinically significant findings go to MH or AE. |
| VS | Vital Signs | VS | S1, BL, W4, W8, W12, W24 | Coordinator |   |   |
| ABI | Limb Perfusion (ABI / TBI) | CV | S1 | Coordinator |   |   |
| PREG | Pregnancy Test | LB | S1, W12 | Coordinator |   | Women of childbearing potential only. |
| LBC | Central Lab Collection | LB | S1, W6, W12 | Coordinator |   | Collection date, time and accession number. Results come by transfer. |
| RAND | Randomization | DS | BL | IRT feed |   | Randomization number, date and stratum arrive from the IRT. No treatment assignment on this form. |
| WIMG | Wound Image Collection | MI | All visits | Coordinator |   | Image taken Y/N, date, device serial number, reason not done. |
| WEVAL | Blinded Evaluator Wound Assessment | FA | BL, W1-W12, W14, W16, W24 | Blinded evaluator |   | Separate EDC role. Closure Y/N, drainage Y/N, ruler length x width. |
| INF | Target Ulcer Infection Assessment | FA | All visits | Investigator |   | Infection = Yes prompts for an AE row. |
| DEB | Debridement | PR | S1, S2, BL, W1-W12 | Investigator |   | Type, depth, post-debridement size. |
| SOC | Standard of Care | PR | S1, S2, BL, W1-W12, W14 | Coordinator |   | Dressing and offloading device from pick-lists. |
| GA | Graft Application | EX | BL, W1-W11 | Treating investigator |   | AmniVela arm only. Graft serial number, size, application date, reason not applied. |
| PROC | ePRO Completion Check | QS | BL, W4, W8, W12, W24 | Coordinator |   | Wound-QoL done on device Y/N, reason not done. |
| PROB | Paper Diary Backup | QS | As needed | Coordinator |   | Used when the device fails. Signed paper page is scanned and attached. |
| CM | Concomitant Medications | CM | Log, S1 to W24 | Coordinator | CMTRT, CMINDC | Includes topical antimicrobials. |
| PR | Concomitant Procedures | PR | Log, S1 to W24 | Coordinator | PRTRT | Not debridement or graft application. |
| AE | Adverse Events | AE | Log, S1 to W24 | Investigator | AETERM | Includes relationship to study graft, seriousness, outcome, AESI flag. |
| SAE | Serious Adverse Event Detail | AE | As needed | Investigator |   | Opens when AE seriousness = Yes. E-mail alert to Safety on save. |
| AMP | Amputation Event | FA | As needed | Investigator |   | Level, side, date, target limb Y/N. |
| DTH | Death Details | DD | As needed | Investigator | DTHCAUS | Primary cause of death. |
| REC | Ulcer Recurrence | FA | W16, W24 | Investigator |   | Subjects with confirmed closure only. |
| UNS | Unscheduled Visit | SV | As needed | Coordinator |   | Opens WIMG, INF and WEVAL when needed. |
| EOT | End of Treatment | DS | W12 | Investigator |   | Or at early stop of treatment. |
| EOS | End of Study | DS | W24 | Investigator |   | Or at early withdrawal. |
| SIG | Investigator Signature | - | Once per casebook | Investigator |   | Electronic signature before lock. |

**Sheet: Form x visit**

| Forms by visit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form | S1 | S2 | BL | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 |
| ICF | X |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DM | X |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IE | X |   | X |   |   |   |   |   |   |   |   |   |   |   |   |
| MH | X |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| UH | X |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PE | X |   |   |   |   |   |   |   |   |   |   |   |   |   | X |
| VS | X |   | X |   |   |   | X |   |   |   | X |   |   |   | X |
| ABI | X |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PREG | X |   |   |   |   |   |   |   |   |   |   |   |   |   | X |
| LBC | X |   |   |   |   |   |   |   | X |   |   |   |   |   | X |
| RAND |   |   | X |   |   |   |   |   |   |   |   |   |   |   |   |
| WIMG | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X |
| WEVAL |   |   | X | X | X | X | X | X | X | X | X | X | X | X | X |
| INF | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X |
| DEB | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X |
| SOC | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X |
| GA |   |   | X | X | X | X | X | X | X | X | X | X | X | X |   |
| PROC |   |   | X |   |   |   | X |   |   |   | X |   |   |   | X |
| REC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EOT |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |
| EOS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Visit windows**

| Visit folders and windows (days) |   |   |   |
|---|---|---|---|
| Windows from protocol v2.0, section 6. |   |   |   |
| Folder | Visit | Target date | Window |
| S1 | Screening | Randomization date - 14 days | -3 / +3 |
| S2 | Run-in check | Randomization date - 7 days | -2 / +2 |
| BL | Baseline / Randomization | Randomization date (Day 1) | none |
| W1 | Week 1 | Randomization date + 7 days | -2 / +2 |
| W2 | Week 2 | Randomization date + 14 days | -2 / +2 |
| W3 | Week 3 | Randomization date + 21 days | -2 / +2 |
| W4 | Week 4 | Randomization date + 28 days | -2 / +2 |
| W5 | Week 5 | Randomization date + 35 days | -2 / +2 |
| W6 | Week 6 | Randomization date + 42 days | -2 / +2 |
| W7 | Week 7 | Randomization date + 49 days | -2 / +2 |
| W8 | Week 8 | Randomization date + 56 days | -2 / +2 |
| W9 | Week 9 | Randomization date + 63 days | -2 / +2 |
| W10 | Week 10 | Randomization date + 70 days | -2 / +2 |
| W11 | Week 11 | Randomization date + 77 days | -2 / +2 |
| W12 | Week 12 | Randomization date + 84 days | -2 / +2 |
| W14 | Closure confirmation | Randomization date + 98 days | -3 / +3 |
| W16 | Follow-up 1 | Randomization date + 112 days | -5 / +5 |
| W24 | Follow-up 2 / End of study | Randomization date + 168 days | -7 / +7 |

## FRM-DM-003A\_DMP\_Template\_v4.0.docx

[Open the file](inputs/FRM-DM-003A_DMP_Template_v4.0.docx) · Word document, 41 KB

**Data Management Plan**

\[Study number and short title\]

| **Protocol title**            | \[ \]                  |
|-------------------------------|------------------------|
| **Protocol number / version** | \[ \]                  |
| **Document number**           | DMP-\[study number\]   |
| **DMP version**               | \[ \]                  |
| **Effective date**            | Date of last signature |
| **Author**                    | \[ \]                  |

Guidance text in this style is deleted before the plan is issued.

#### Approval

Signatories are listed in SOP-DM-003 section 3.3.

| **Name** | **Role** | **Signature** | **Date** |
|----------|----------|---------------|----------|
|          |          |               |          |
|          |          |               |          |
|          |          |               |          |
|          |          |               |          |
|          |          |               |          |
|          |          |               |          |

#### Revision history

| **Version** | **Date** | **Author** | **Summary of change** |
|-------------|----------|------------|-----------------------|
|             |          |            |                       |
|             |          |            |                       |

#### Contents

Right-click and choose Update Field to build the table of contents.

#### 1. Introduction

##### 1.1 Purpose and scope

State what the plan covers, from build to archive, and who uses it.

##### 1.2 Study summary

Only what data management needs: design, size, visits, endpoints, interim analyses.

| **Item** | **Detail** |
|----------|------------|
|          |            |
|          |            |
|          |            |

##### 1.3 Related documents

| **Document** | **Version** | **Owner** |
|--------------|-------------|-----------|
|              |             |           |
|              |             |           |
|              |             |           |

##### 1.4 Departures from SOP-DM-003

List each value that differs from the SOP default, with the reason. Write 'None' if there are none.

| **SOP reference** | **SOP default** | **This study** | **Reason** |
|-------------------|-----------------|----------------|------------|
|                   |                 |                |            |
|                   |                 |                |            |
|                   |                 |                |            |

#### 2. Roles and responsibilities

##### 2.1 Study team and contacts

Include vendors.

| **Name** | **Role** | **Contact** |
|----------|----------|-------------|
|          |          |             |
|          |          |             |
|          |          |             |

##### 2.2 Responsibility matrix

R responsible, A accountable, C consulted, I informed. One A per activity. Cover the activities in sections 5 to 16.

| **Activity** | **\[role\]** | **\[role\]** | **\[role\]** | **\[role\]** | **\[role\]** | **\[role\]** |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
|              |              |              |              |              |              |              |
|              |              |              |              |              |              |              |
|              |              |              |              |              |              |              |

#### 3. Systems, access and blinding

##### 3.1 Systems

| **System** | **Use** | **Version** | **Owner** |
|------------|---------|-------------|-----------|
|            |         |             |           |
|            |         |             |           |
|            |         |             |           |

##### 3.2 User roles and access

Role rights, how access is granted, reviewed and removed.

##### 3.3 Protection of the blind

Who is blinded, what data show the treatment group, where those data are kept, who may open them, what is done with listings.

#### 4. Data sources and flow

##### 4.1 Data sources

| **Data** | **Source** | **How it reaches the sponsor** | **Owner** |
|----------|------------|--------------------------------|-----------|
|          |            |                                |           |
|          |            |                                |           |
|          |            |                                |           |

##### 4.2 Data flow diagram

One diagram, from site and vendors to the final datasets. Show the restricted path if there is one.

#### 5. Database build, release and change control

Planned build and release dates. How changes after go-live are requested, tested, approved and released.

#### 6. Data capture and entry

Entry timelines, source language, paper backup, rules on self-evident corrections.

#### 7. Data review and query management

##### 7.1 Critical data

Name the forms, fields or files that hold each kind of critical data in SOP-DM-003 section 6.2.

| **Critical data** | **Forms, fields or files** |
|-------------------|----------------------------|
|                   |                            |
|                   |                            |
|                   |                            |

##### 7.2 Data review

Who reviews what, how often and with which tool. Refer to the Data Validation Plan for edit checks.

| **Review** | **Reviewer** | **Frequency** | **Output** |
|------------|--------------|---------------|------------|
|            |              |               |            |
|            |              |               |            |
|            |              |               |            |

##### 7.3 Query process

Who may raise and close queries, response times, escalation.

#### 8. Medical coding

##### 8.1 Coded terms and dictionaries

| **Form and field** | **Dictionary** | **Version at start** |
|--------------------|----------------|----------------------|
|                    |                |                      |
|                    |                |                      |
|                    |                |                      |

##### 8.2 Coding process

Auto-coding, manual coding, unclear terms, review and approval.

##### 8.3 Dictionary version changes

Give the expected versions and dates up to lock.

| **Version change** | **Load by** | **In use for** |
|--------------------|-------------|----------------|
|                    |             |                |
|                    |             |                |
|                    |             |                |

#### 9. External data

##### 9.1 Transfer schedule

| **ID and data** | **Vendor** | **Format** | **Frequency** | **Test file accepted by** | **First transfer** |
|-----------------|------------|------------|---------------|---------------------------|--------------------|
|                 |            |            |               |                           |                    |
|                 |            |            |               |                           |                    |
|                 |            |            |               |                           |                    |

##### 9.2 Receipt and checks

Checks on each file, log, late or failed files.

##### 9.3 Reconciliation

| **ID** | **eCRF forms** | **Match key** | **Fields compared** | **Frequency** |
|--------|----------------|---------------|---------------------|---------------|
|        |                |               |                     |               |
|        |                |               |                     |               |
|        |                |               |                     |               |

#### 10. SAE reconciliation

Frequency, fields, how differences are resolved, sign-off.

#### 11. Protocol deviations

Data management's part in finding, reporting and closing deviations.

#### 12. Status reports and measures

Frequency, recipients, measures with targets and actions.

#### 13. Quality control

Ongoing checks, and the sample and accepted error rates for each cut and lock.

#### 14. Interim data cuts

For each cut: purpose, data included, planned dates by step, who receives it. Keep to the steps in SOP-DM-003 Table 3.

| **Step** | **Activity** | **Owner** | **Working day** | **Planned date** |
|----------|--------------|-----------|-----------------|------------------|
|          |              |           |                 |                  |
|          |              |           |                 |                  |
|          |              |           |                 |                  |

#### 15. Database lock and unlock

##### 15.1 Lock steps and planned dates

Keep to the steps in SOP-DM-003 Table 4. Show how the LSLV date was reached.

| **Step** | **Activity** | **Owner** | **Working day** | **Planned date** |
|----------|--------------|-----------|-----------------|------------------|
|          |              |           |                 |                  |
|          |              |           |                 |                  |
|          |              |           |                 |                  |

##### 15.2 Lock authorization

##### 15.3 Unlock

#### 16. Final delivery and archive

Contents of the delivery, recipient and date, site casebooks, retention.

#### Appendix A. Data management calendar

All planned data management dates in date order, from build to archive.

| **Date** | **Event** | **Owner** |
|----------|-----------|-----------|
|          |           |           |
|          |           |           |
|          |           |           |
|          |           |           |

#### Appendix B. Lock checklist

Study-specific checklist, ready to sign off at lock.

| **No.** | **Item** | **Evidence** | **Done by** | **Date** |
|---------|----------|--------------|-------------|----------|
|         |          |              |             |          |
|         |          |              |             |          |
|         |          |              |             |          |
|         |          |              |             |          |

#### Appendix C. Abbreviations

| **Term** | **Meaning** |
|----------|-------------|
|          |             |
|          |             |
|          |             |

## SOP-DM-003\_v5.0\_Data\_Management\_Plans\_and\_Lock.pdf

[Open the file](inputs/SOP-DM-003_v5.0_Data_Management_Plans_and_Lock.pdf) · PDF, 53 KB

```
--- page 1 of 5 ---
Coral Way Tissue Sciences, Inc.
SOP-DM-003 v5.0
Effective 1 June 2026. Controlled copy in the QMS.
Page 1 of 5
Data Management Plans and Database Lock
SOP number
SOP-DM-003
Version / effective date
5.0 / 1 June 2026
Replaces
Version 4.1, 3 March 2025
Owner
Danielle Simmons, Director, Clinical Data Management
Quality approval
Keoni Gray, Quality Assurance Manager
Next review
June 2028
1. Purpose and scope
This SOP sets out how Coral Way Tissue Sciences prepares, approves and maintains a Data Management Plan
(DMP), and how it cuts and locks a clinical database. It applies to every interventional clinical study the company
sponsors.
2. Responsibilities
Role
Responsibility
DM Lead
Writes the DMP, keeps it current, runs data management to it, leads cut and lock.
DM Director
Approves the DMP and every departure from this SOP. Authorizes lock and unlock.
Clinical Systems
Builds and releases the EDC, controls access, applies snapshot, soft lock and hard lock.
Clinical Project Manager
Supplies the study timeline. Owns the protocol deviation log and site follow-up through the
CRAs.
Biostatistics Lead
Agrees critical data, the content of cuts and the final dataset delivery.
Medical Monitor
Reviews coding and medical data. Approves coding before a cut or lock.
Safety Lead
Owns the safety database. Signs SAE reconciliation.
Medical Coder
Codes terms and maintains the study synonym list.
Quality Assurance
Reviews the DMP for SOP compliance. Does not sign it.
3. Preparing the DMP
3.1 Each study has one DMP, written on template FRM-DM-003A. No section may be removed. A section that
does not apply is kept and marked 'Not applicable' with the reason. The grey-blue guidance text is deleted before
issue.
3.2 The document number is DMP-[study number]. The file is named [study number]_DMP_v[version].docx. The
version sent for signature is 1.0. The effective date is the date of the last signature.
3.3 The DMP is signed by the DM Lead (author), DM Director, Biostatistics Lead, Clinical Project Manager,
Medical Monitor and Safety Lead. It must be effective before the EDC goes live.
3.4 The DMP states what will be done on this study. It refers to the Data Validation Plan for edit checks and to
the eCRF Completion Guidelines for data entry instructions, and does not repeat them.
3.5 The DMP is revised when a protocol amendment, a new data source or a change in an agreed timeline
affects its content, and is reviewed at least once a year. Revisions are numbered 1.1, 1.2 for limited changes and
2.0 for a change of scope, and are signed by the same roles.

--- page 2 of 5 ---
Coral Way Tissue Sciences, Inc.
SOP-DM-003 v5.0
Effective 1 June 2026. Controlled copy in the QMS.
Page 2 of 5
4. Default standards
The values in Table 1 apply unless the DMP sets a different value. Each different value is listed in the DMP
section 'Departures from SOP-DM-003' with the reason.
Table 1. Default standards
Ref
Activity
Default
T1
eCRF entry by site after the visit
5 working days
T2
Site response to a query
5 working days
T3
DM review of a query response
3 working days
T4
Query reminder / escalation
Reminder to site after 5 working days; to the CRA after
10; to the Clinical Project Manager after 15
T5
Coding of a new term
5 working days from entry
T6
Medical Monitor review of coding
Monthly, and before each cut and lock
T7
Check and load of an external file
2 working days from receipt
T8
Notice to vendor of a missing or failed file / corrected file
due
1 working day / 3 working days after notice
T9
SAE reconciliation
Every 3 months, and before each cut and lock
T10
Missing-page and overdue-visit report to sites
Weekly
T11
DM status report
At least monthly
T12
EDC access review
Every 3 months; leavers removed within 1 working day
T13
Early casebook review
All data for the first 5 randomized subjects, within 10
working days of the fifth subject's Week 4 (or nearest)
visit
T14
Final datasets to Biostatistics
2 working days after hard lock
Table 2. Status report thresholds
Measure
Target
Action if missed
Visits entered on time
90% or more
Site listed for CRA follow-up
Expected pages missing
2% or fewer
Site listed for CRA follow-up
Open queries older than 10 working days
5% or fewer of open queries
Escalate to Clinical Project Manager
Terms uncoded after 5 working days
None
DM Lead and Medical Coder agree a
catch-up date
External files received on schedule
95% or more
DM Lead raises with vendor
5. Build, release and change control
5.1 The EDC goes live at least 5 working days before the first subject is screened, after user acceptance testing
is complete and signed, and after the DMP is effective.
5.2 A change after go-live needs a Change Request (FRM-DM-009) with an impact assessment covering
existing data, external files, coding and the analysis. Clinical Systems tests the change in the test environment,
the DM Lead accepts it, and the DM Director approves release. Sites receive a release note before the change
goes live.
5.3 A change that affects subject safety, eligibility or the primary endpoint is released within 5 working days of
approval. Other changes are grouped into a quarterly release.

--- page 3 of 5 ---
Coral Way Tissue Sciences, Inc.
SOP-DM-003 v5.0
Effective 1 June 2026. Controlled copy in the QMS.
Page 3 of 5
6. Data correction
6.1 Data in the EDC is changed only by site staff, in answer to a query or on their own initiative, with a reason for
change. Data Management may correct a value itself only where the DMP lists the correction as self-evident.
6.2 Critical data are: informed consent, eligibility, randomization, treatment exposure, the primary endpoint and
key secondary endpoints, serious adverse events and adverse events of special interest, deaths, and subject
completion status. The DMP lists the forms, fields or files that hold them.
7. Medical coding
7.1 Adverse events, medical history, procedures and causes of death are coded in MedDRA. Medications are
coded in WHODrug Global, B3 format.
7.2 A study starts on the release in force at EDC go-live. It moves to each following March release of both
dictionaries within 60 calendar days of 1 March. September releases are not loaded. The version in use at the
dictionary freeze (Table 4) is the version of record.
7.3 After each version change the Medical Coder runs an impact report, recodes affected terms and sends the
changes to the Medical Monitor.
7.4 Terms are auto-coded on an exact match to the dictionary or the approved synonym list. Others are coded by
hand. A term that is unclear, or that holds two events, is queried to the site.
8. External data
8.1 Each external source has a signed data transfer agreement. A test file is received, checked and accepted at
least 10 working days before the first subject is screened.
8.2 Each file is checked for name, record count, layout, duplicate records, unknown subjects and change from
the previous file. Accepted files are stored read-only with the transfer log.
8.3 Files that show treatment assignment are kept in the restricted area. Only people on the access list in the
DMP may open them.
9. Quality control
9.1 Before a cut or lock the DM Lead arranges a QC of a random sample of subjects by a data manager who did
not clean those data. The sample is the square root of the number of randomized subjects in the cut or lock, plus
one, rounded up to the next whole subject, and never fewer than 10. Subjects are drawn by a documented
random method.
9.2 The reviewer compares the extract with the EDC casebook, audit trail, query log, coding and external files.
Accepted error rates are zero for critical data and 0.5% (50 in 10,000 fields) for other data.
9.3 Any error in critical data is corrected and that field is checked for all subjects. If the rate for other data is
exceeded, a second sample of the same size is drawn and the cause is corrected for all subjects.
10. Interim cuts and database lock
10.1 Steps are timed in company working days. Day 0 is the data cut-off date (Table 3) or the date of the last
subject's last visit, LSLV (Table 4). Saturdays, Sundays and dates on the company holiday calendar are not
counted. A minus sign means before Day 0.
10.2 When a cut-off or LSLV date is planned ahead, it is the target visit date of the last subject concerned plus
the upper visit window. The DMP shows the planned dates, and the DM Lead updates the calendar when the
actual date is known. An update of dates alone does not need a DMP revision.
10.3 A cut is a snapshot. The EDC stays open and sites continue entry.

--- page 4 of 5 ---
Coral Way Tissue Sciences, Inc.
SOP-DM-003 v5.0
Effective 1 June 2026. Controlled copy in the QMS.
Page 4 of 5
Table 3. Interim data cut
Step
Working day
Activity
Owner
C1
-15
Cut-readiness meeting held; list of subjects and visits in the cut
agreed
DM Lead
C2
+5
Data entry complete for all visits up to the cut-off
Sites / CRAs
C3
+8
External transfers covering the cut-off received and loaded
Vendors / DM Lead
C4
+9
Last query on critical data issued
DM Lead
C5
+12
SAE reconciliation and external data reconciliations complete for
the cut
DM Lead / Safety
C6
+13
Queries on critical data closed; all terms in the cut coded and
reviewed
DM Lead / Medical Coder
C7
+15
QC of the interim sample complete
DM Lead
C8
+16
Snapshot taken and labelled
Clinical Systems
C9
+17
Snapshot delivered to the independent statistician
DM Lead
Table 4. Final database lock
Step
Working day
Activity
Owner
L1
-30
Lock-readiness meeting held; lock checklist opened
DM Lead
L2
-20
Dictionary freeze: last upversion confirmed, no version change after
this point
Medical Coder
L3
+5
Data entry complete for all subjects; missing-page report at zero
Sites / CRAs
L4
+8
Final transfer from every external source received and loaded
Vendors / DM Lead
L5
+12
Last query issued
DM Lead
L6
+15
SAE reconciliation and all external data reconciliations complete
and signed
DM Lead / Safety
L7
+17
All queries closed; coding complete and approved by the Medical
Monitor
DM Lead / Medical Coder
L8
+18
Soft lock: site entry rights removed
Clinical Systems
L9
+22
Final database QC complete; QC report signed
DM Lead
L10
+25
Investigator electronic signatures complete for all casebooks
Sites / CRAs
L11
+27
Pre-lock data review meeting; Lock Authorization (FRM-DM-014)
signed
DM Director
L12
+28
Hard lock
Clinical Systems
L13
+30
Final datasets delivered to Biostatistics
DM Lead
10.4 The Lock Authorization (FRM-DM-014) is signed by the DM Lead, DM Director, Biostatistics Lead, Clinical
Project Manager, Medical Monitor and Safety Lead. The treatment allocation is released to Biostatistics only
after hard lock, on a written request to the IRT vendor.
11. Unlock
11.1 A locked database is opened only when an error could change a conclusion on safety or on a primary or key
secondary endpoint. Other errors found after lock are recorded in a note to file and passed to Biostatistics.
11.2 The request (FRM-DM-015) states the error, the affected records, how it was found and whether the
treatment allocation has been released. The DM Director and Biostatistics Lead approve it, and Quality

--- page 5 of 5 ---
Coral Way Tissue Sciences, Inc.
SOP-DM-003 v5.0
Effective 1 June 2026. Controlled copy in the QMS.
Page 5 of 5
Assurance is informed. Only the named records are opened. The database is re-locked after the changes are
checked and authorized on a new FRM-DM-014.
12. Delivery, archive and retention
12.1 The final delivery holds SAS datasets of all eCRF and coded data, the final external files, the annotated
eCRF, the data definitions, the transfer log and the QC report.
12.2 Each site receives its subjects' casebooks, with audit trail, as PDF files within 30 working days of hard lock
and confirms receipt. EDC site access changes to read-only at hard lock and ends after receipt is confirmed.
12.3 Data management records are filed in the eTMF within 30 working days of hard lock. They are kept for 2
years after marketing approval of the product or 10 years after the last graft is used in the study, whichever is
later.
13. Related documents
Number
Title
FRM-DM-003A
Data Management Plan template
FRM-DM-009
Change Request
FRM-DM-014
Lock Authorization
FRM-DM-015
Unlock Request
FRM-DM-021
SAE Reconciliation Record
FRM-IT-011
System Access Request
SOP-DM-005
Database Build and User Acceptance Testing
SOP-PV-002
Serious Adverse Event Handling
```
