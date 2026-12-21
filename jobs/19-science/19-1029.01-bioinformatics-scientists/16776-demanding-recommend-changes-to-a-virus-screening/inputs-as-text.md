# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CAPA-26-004\_unconfirmed\_detections.docx

[Open the file](inputs/CAPA-26-004_unconfirmed_detections.docx) · Word document, 38 KB

| **Opened**     | **Owner**                              | **Status**                                    | **Due**      |
|----------------|----------------------------------------|-----------------------------------------------|--------------|
| March 18, 2026 | Gloria Campbell, Molecular Lab Manager | Root cause proposed; action awaiting approval | May 15, 2026 |

#### 1. Problem

Between July 2025 and March 2026 the pipeline made 457 detections of regulated targets. RT-qPCR on the retained extract did not amplify in 64 of them. Each one holds the whole submission for two to five days and uses reviewer and bench time. Two clients have asked why their results were "pending confirmation" when the block has no history of the virus.

#### 2. Investigation

I took the first 14 cases from September 1 and looked up their wells on the extraction plate map.

| **RT-qPCR set** | **Sample** | **Target** | **HTS reads** | **Extraction plate / well** | **Positive in an adjacent well?** |
|-----------------|------------|------------|---------------|-----------------------------|-----------------------------------|
| 2025-09-09      | S062415    | LChV-2     | 12            | EX0145 / G2                 | Yes (G1)                          |
| 2025-09-09      | S062505    | LChV-2     | 10            | EX0146 / F1                 | No                                |
| 2025-10-07      | S064130    | HSVd       | 21            | EX0163 / B7                 | Yes (C6, C7)                      |
| 2025-10-07      | S064169    | HSVd       | 17            | EX0163 / F11                | Yes (F10, E11)                    |
| 2025-10-14      | S064736    | GRBV       | 24            | EX0170 / D1                 | Yes (E1)                          |
| 2025-10-21      | S064948    | HSVd       | 15            | EX0174 / F10                | Yes (E9)                          |
| 2025-10-21      | S065015    | HSVd       | 10            | EX0173 / B8                 | Yes (C8, B9)                      |
| 2025-10-21      | S065113    | HSVd       | 21            | EX0174 / C6                 | Yes (B5, C5, D6, B7)              |
| 2025-10-21      | S065117    | HSVd       | 19            | EX0174 / G6                 | Yes (G5, H6)                      |
| 2025-10-21      | S065133    | HSVd       | 11            | EX0174 / G8                 | No                                |
| 2025-10-23      | S065511    | GLRaV-3    | 17            | EX0177 / F11                | No                                |
| 2025-10-23      | S065520    | GLRaV-3    | 10            | EX0178 / A1                 | No                                |
| 2025-10-28      | S065167    | LChV-2     | 11            | EX0181 / F4                 | Yes (F5)                          |
| 2025-10-28      | S065175    | LChV-2     | 12            | EX0181 / F5                 | Yes (F4)                          |

In 10 of the 14 the sample sat next to a well that was positive. Reagent blanks run on the bench on March 20 were clean. The NTC had 10 or more reads of a target on only 6 of 135 plates since July. The two technicians were observed and followed the procedure, although the multichannel dispense at step 14 does produce visible droplets when the plate is full.

#### 3. Root cause

Well-to-well carryover during manual extraction.

#### 4. Proposed action

Corrective: replace manual extraction with an automated liquid handler with filtered single-use tips (CR-26-02).

Interim: raise the detection threshold from 10 to 50 reads for all targets (CR-26-06). Every one of the unconfirmed detections had fewer than 50 reads, so this would have removed all of them.

#### 5. Effectiveness check

Fewer than two unconfirmed detections a month for three months after the action is in place.

## HTS\_planning\_2026.xlsx

[Open the file](inputs/HTS_planning_2026.xlsx) · Excel workbook, 11 KB

**Sheet: Change requests**

| Open change requests, HTS screening service |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Register kept by Quality. Costs and lead times are from the quotes or the requester. As of April 10, 2026. |   |   |   |   |   |   |   |   |
| Number | Request | Requested by | Entered | QP-07 class | One-off cost (\$) | Annual cost (\$) | Lead time | Requester's case |
| CR-26-01 | Second compute node for the HTS pipeline (64 cores, 512 GB) | Tuan McDonald, IT Systems | 2026-01-22 | D | 71400 | 4900 | 12 to 14 weeks from order, then 1 week to install | From September 8 to October 5 jobs waited a median of 47 hours to start. Memory on the node is fully allocated with four jobs running. A second node doubles the number of jobs we can run at once. |
| CR-26-02 | Automated liquid handler for extraction | Gloria Campbell, Molecular Lab | 2026-03-27 | C | 138500 | 11800 | 16 weeks from order. Annual cost starts in year 2 | Removes the well-to-well carryover found in CAPA-26-004. Frees about 12 technician hours a week. |
| CR-26-03 | Replace the LIMS | Clyde Russell, Business Systems | 2025-11-18 | E | 58000 | 46000 | 8 to 10 months from contract | Barcoded intake, client portal, automatic reporting, live turnaround dashboard. Vendor says clients typically see a 30% improvement in turnaround. |
| CR-26-04 | Third authorized reviewer (analyst II) | William Holmes, Bioinformatics | 2025-12-09 | - | 3500 | 104000 | About 10 weeks to recruit | Review is two people. When one of us is out the other cannot keep up. Annual cost is salary and benefits; one-off is recruiting. |
| CR-26-05 | Auto-release of Not detected results | Thomas Bell, Bioinformatics | 2026-02-20 | B | 0 | 0 | - | Five in six samples are called Not detected by the pipeline and fewer than 1 in 100 of those are changed at review. Release them straight from the pipeline with no reviewer. In February I tried a one-page batch sheet instead of opening each sample (controls, depth, nad5, list of calls). It took 22 … |
| CR-26-06 | Raise the detection threshold from 10 to 50 reads | Gloria Campbell, Molecular Lab | 2026-03-27 | B | 0 | 0 | - | Interim action from CAPA-26-004. Would have removed all of the unconfirmed detections since July. |
| CR-26-07 | Cloud overflow for the pipeline | Tuan McDonald, IT Systems | 2026-02-03 | D | 4200 | 9600 | 3 weeks | Alternative to CR-26-01. No hardware. Compute is charged on top of the annual fee at \$7.25 a sample sent. |
| CR-26-08 | Web submission form with ID and count checks | Patricia Gordon, Client Services | 2025-10-30 | B | 6500 | 1200 | 5 weeks | 22% of submissions are held for paperwork, with a median wait of 4 business days. It is the complaint I hear most. The LIMS link would need about 64 hours from bioinformatics. |

**Sheet: 2026 price agreement**

| Laboratory consumables, 2026 price agreement |   |   |   |   |   |
|---|---|---|---|---|---|
| Palouse Scientific Supply, agreement PS-2026-118, valid to December 31, 2026. Prices include freight. |   |   |   |   |   |
| Item | Description | Unit | Price (\$) | Pack | Lead time |
| PS-40112 | Total RNA extraction, 96-well | per sample | 6.9 | 4 x 96 | 1 week |
| PS-40420 | Stranded total RNA library kit with plant rRNA depletion, indexes not included | per library | 41 | 96 | 2 weeks |
| PS-40431 | Index PCR and clean-up module (indexes an adapter-ligated library) | per library | 6.2 | 96 | 1 week |
| PS-40510 | Combinatorial dual index plate, 384 combinations, 8 nt (current) | per library | 1.8 | 384 | Stock |
| PS-40522 | Unique dual index plate, set A only, 96 pairs, 10 nt | per library | 2.45 | 96 | 2 weeks |
| PS-40526 | Unique dual index plates, sets A to D, 384 pairs, 10 nt | per library | 3.3 | 384 | 4 weeks first order, then 2 |
| PS-41200 | P3 flow cell and reagents, 200 cycles (2 x 100; 38 spare cycles) | per run | 4180 | 1 | 2 weeks |
| PS-42015 | One-step RT-qPCR, probe, with controls | per sample and target | 58 | - | In house, includes technician time |
| PS-42090 | Filter tips, 200 uL | per rack | 7.15 | 10 racks | Stock |

**Sheet: Staffing and capacity**

| HTS screening service, weekly hours and capacity, 2026 |   |   |   |   |
|---|---|---|---|---|
| From the department plan approved January 2026. Overtime is not budgeted. |   |   |   |   |
| Resource | Paid hours / week | Committed to other duties | Available for review and change work | Notes |
| William Holmes, Lead Analyst | 40 | 14 | 26 | Other duties: client queries, pipeline support, supervision, leave allowance |
| Thomas Bell, Analyst | 40 | 20 | 20 | Other duties: genotyping support, data management, leave allowance |
| Review and change work, total | 80 | 34 | 46 | Review of client samples comes first |
| Tuan McDonald, IT Systems | 40 | 32 | 8 | Server and network support for HTS |
| Extraction and library (2 technicians) | - | - | - | Up to 10 plates a week, 94 client samples a plate |
| Sequencing | - | - | - | Up to 3 runs a week, 3 library plates a run. Starts Monday, Wednesday and Friday |
| RT-qPCR | - | - | - | 2 sets a week, up to 40 sample-targets a set |
| Bioinformatics Scientist, Genotyping | 40 | 40 | 0 | Released for this review until April 28, then back to genotyping |

**Sheet: 2026 forecast**

| HTS client samples, forecast |   |   |
|---|---|---|
| Prepared by Patricia Gordon from signed 2026 orders and client plans, April 3, 2026. High case adds the two accounts still in negotiation. |   |   |
| Week starting | Base | High |
| 2026-08-24 | 500 | 560 |
| 2026-08-31 | 590 | 661 |
| 2026-09-07 | 745 | 834 |
| 2026-09-14 | 800 | 896 |
| 2026-09-21 | 830 | 930 |
| 2026-09-28 | 830 | 930 |
| 2026-10-05 | 780 | 874 |
| 2026-10-12 | 720 | 806 |
| 2026-10-19 | 640 | 717 |
| 2026-10-26 | 480 | 538 |
| Fall total, 10 weeks | 6915 | 7746 |
| Each week, May 4 to August 21 | 295 | 295 |
| Each week, November 2 to December 18 | 250 | 265 |
| Libraries per period, base case, client samples plus controls |   |   |
| August to December 2026 | 10400 |   |
| 2027 | 18100 |   |
| 2028 | 19200 |   |

## QP-07\_change\_control\_and\_validation\_rev3.pdf

[Open the file](inputs/QP-07_change_control_and_validation_rev3.pdf) · PDF, 4 KB

```
QP-07 rev 3 - Selah Bench Plant Diagnostics, Inc. - Controlled copy
Page 1
QP-07: Change control and validation
Revision 3, effective January 12, 2026. Owner: Virginia Dominguez, Quality Manager.
1. Scope
This procedure applies to any change to an accredited method, its decision rules, or the equipment and
information systems the method runs on. A change is requested on form QF-07-1 and entered in the change
register.
2. Change classes
Class
Covers
Evidence needed before go-live
Bioinformatics
planning hours
A
Job, scheduling, memory or
storage settings that do not alter
software, versions, analysis
parameters or references
The 24-sample reference set gives identical calls
before and after. Quality Manager sign-off, 2
business days.
12
B
Pipeline software, reference sets,
thresholds, decision rules, how
results are reviewed
At least 1,000 consecutive client samples handled
both ways in parallel, with every difference
explained. Validation report.
100
C
Wet-laboratory chemistry, kits,
consumables or equipment that
touch the sample or library
At least three independent runs of client samples
prepared side by side, old and new, including
known positives, known negatives and controls.
Validation report.
80
D
New servers or hosting for the
accredited pipeline
Installation and operational qualification, the
reference set, and one full run processed on both.
Validation report.
60
E
New or replacement information
system (LIMS)
Validation plan, data migration check, user
acceptance testing. Validation report.
400 to 900
Planning hours are for William Holmes and Thomas Bell combined and include the parallel review, the analysis
and the report. They are averages from changes closed in 2023 to 2025.
3. Validation reports
The Quality Manager reviews a complete report within 10 business days. One report may cover linked changes
if each has its own acceptance criteria and its own result.
4. Seasonal freeze
No class B, C, D or E change goes live from August 10 to November 13. Validation work may continue during
the freeze if it does not slow client samples. Class A changes are allowed at any time. The Quality Manager may
waive the freeze only to correct a fault that is producing wrong results and cannot be contained in another way.
5. Records
Validation data, reports and sign-offs are filed under the change number for six years.
```

## SOP-BI-014\_HTS\_analysis\_review\_release\_rev6.docx

[Open the file](inputs/SOP-BI-014_HTS_analysis_review_release_rev6.docx) · Word document, 40 KB

| **Revision** | **Effective** | **Prepared by**              | **Approved by**                     |
|--------------|---------------|------------------------------|-------------------------------------|
| 6            | June 16, 2025 | William Holmes, Lead Analyst | Virginia Dominguez, Quality Manager |

#### 1. Purpose and scope

This procedure covers the handling of total-RNA high-throughput sequencing (HTS) data for the nursery and grower screening service, from pooled libraries to the released report. The service is accredited to ISO/IEC 17025:2017. It does not cover marker genotyping.

#### 2. Plate and pool layout

Each extraction plate holds up to 94 client samples plus a positive control in well G12 and a no-template control (NTC) in H12. The positive control is bean tissue carrying Phaseolus vulgaris endornavirus (PvEV). PvEV is listed in the hits file but is not on any client panel.

After library preparation the plate is re-arrayed by RNA concentration, so a sample is usually not in the same well on its library plate (lib_well) as on its extraction plate (ext_well). The two controls keep their wells. Up to three library plates are pooled in one NextSeq 2000 P3 run. Partial pools are run when a plate has waited two business days.

Indexes are assigned by library plate position from the 384-well combinatorial dual index (CDI) grid, 24 i7 by 16 i5, 8 nt each. Position L1, L2 or L3 is the last part of lib_plate. The same three blocks are used on every run.

| **Pool position** | **i7 (columns 1-12)** | **i5 (rows A-H)** |
|-------------------|-----------------------|-------------------|
| L1                | D701-D712             | D501-D508         |
| L2                | D713-D724             | D501-D508         |
| L3                | D701-D712             | D509-D516         |

#### 3. Demultiplexing and pipeline

Demultiplexing allows one mismatch per index. Read pairs whose i7 and i5 form a combination that is not on the sample sheet go to Undetermined. One vpipe job is submitted per library (host subtraction, assembly, mapping and classification against the curated reference set). Review of a run starts when all of its jobs are complete, because the controls have to be assessed first.

#### 4. Result rules

| **Item**                 | **Rule**                                                                                                                                                                |
|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| QC pass                  | At least 2,000,000 total reads and at least 200 reads to the plant nad5 internal control. Either one below the limit is a QC fail, reported as Inconclusive - resample. |
| Detected (pipeline_call) | 10 or more reads to an on-panel target in a sample that passes QC.                                                                                                      |
| 1 to 9 reads, on panel   | Called Not detected by the pipeline. The reviewer inspects the reads and may change the result to Inconclusive - resample.                                              |
| Off-panel hits           | Kept in the hits file, marked on_panel = N, not reported.                                                                                                               |
| NTC                      | Any target at 10 or more reads is noted in the run record and assessed by the reviewer. A plate is not failed on the NTC alone.                                         |
| Positive control         | PvEV at 50,000 reads or more.                                                                                                                                           |

Client panels:

| **Crop** | **Regulated targets**               | **Other targets** |
|----------|-------------------------------------|-------------------|
| Cherry   | LChV-2, XDP (X-disease phytoplasma) | PNRSV             |
| Apple    | \-                                  | ACLSV, ApMV       |
| Hop      | HSVd                                | HLVd, ApMV        |
| Grape    | GLRaV-3, GRBV                       | GRSPaV            |

#### 5. Confirmation

A Detected result for a regulated target is confirmed by RT-qPCR on the retained RNA extract before release. Sets run Tuesday and Thursday. If the target does not amplify, the result is released as Not detected for that target. Other targets are released on the HTS result. Validated RT-qPCR assays are held for every target in the table above.

#### 6. Review and release

Every client result is opened and reviewed individually by an authorized reviewer. The authorized reviewers are William Holmes (WH) and Thomas Bell (TB). A submission is released as one report when all of its samples are final.

A new reviewer is authorized after six months of supervised review and a competency assessment signed by the Quality Manager.

An amended report replaces the original and is sent with a cover letter to the client. Allow 20 minutes of reviewer time for each amended sample result.

#### 7. Retention

RNA extracts are held at -80 C for 210 days from report release. The freezer is cleared every Friday of extracts past that date. Raw reads and pipeline output are kept for five years on laboratory storage.

#### Appendix A. LIMS and pipeline export fields

| **File**             | **Field**                 | **Meaning**                                                                                                                     |
|----------------------|---------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| lims_submissions     | received_at / accepted_at | Samples in the door / complete paperwork in hand and samples accepted for testing. The two are the same when there was no hold. |
|                      | hold_reason               | Why the submission waited for the client. Blank if not held.                                                                    |
|                      | released_at               | Report sent for the whole submission.                                                                                           |
| lims_samples         | sample_id                 | Client samples start with S. PC- and NTC- rows are plate controls.                                                              |
|                      | ext_plate, ext_well       | Extraction position.                                                                                                            |
|                      | lib_plate, lib_well       | Library position. lib_plate = run and pool position.                                                                            |
|                      | review_open, review_close | First opening and closing of the record by the reviewer. The LIMS does not time out an open record.                             |
|                      | pipeline_call, final_call | Result from the pipeline / result on the released report.                                                                       |
| pipeline_hits        | reads                     | Reads assigned to the target. Only targets with at least one read are listed.                                                   |
| rtqpcr_confirmations | result                    | Confirmed or Not amplified. One row per sample and target.                                                                      |
| sequencing_runs      | batch_ready_for_review    | All jobs for the run complete.                                                                                                  |

## Testing\_services\_agreement\_2026\_terms.pdf

[Open the file](inputs/Testing_services_agreement_2026_terms.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Selah Bench Plant Diagnostics, Inc. - Testing Services Agreement 2026, Schedule A
Page 1
Testing Services Agreement 2026
Schedule A: HTS virus and viroid screening. These terms apply to all nursery and grower accounts and are
unchanged from 2025.
1. Fees
HTS screening is $148 per sample, including RT-qPCR confirmation of regulated targets. Volume pricing is set
out in Schedule C where it applies.
2. Submission
The Client completes one submission form for each group of samples, listing a unique ID for every sample, the
crop, the panel and an authorized signature. The Laboratory holds samples without complete paperwork and
tells the Client what is missing within one business day. Samples are accepted when the paperwork is complete.
3. Turnaround
The Laboratory releases results for a submission within 10 business days of acceptance. The day of acceptance
is day 0. Business days are Monday to Friday except Laboratory holidays: New Year's Day, Memorial Day,
Independence Day, Labor Day, Thanksgiving Day and the day after, December 24 and December 25. In 2026
Independence Day is observed on Friday, July 3.
4. Service credits
If a submission is released late, the Laboratory credits the Client with part of the fee for every sample in that
submission:
Released
Credit
1 to 5 business days late
15% of the fee
More than 5 business days late
30% of the fee
5. Results
Results relate only to the samples received. Reports are issued after review by an authorized person. The Client
may ask for confirmation of any target by RT-qPCR at the fee in Schedule C.
6. Use of results
The Client may use reports in support of state certification, nursery sales and import or export documents.
Reports may be reproduced only in full.
7. Client data
Sequence data from Client material are stored and processed on Laboratory systems at the Yakima site. The
Laboratory does not place them with a third party without the written consent of the Client.
8. Materials
Remaining tissue is destroyed after 30 days. RNA extracts are kept for the period in the Laboratory's procedures
and are then destroyed.

--- page 2 of 2 ---
Selah Bench Plant Diagnostics, Inc. - Testing Services Agreement 2026, Schedule A
Page 2
9. Liability
Liability for an incorrect result is limited to repeating the test and refunding the fee for the samples affected,
except where the law does not allow that limit.
```

## lims\_samples.csv

[Open the file](inputs/lims_samples.csv) · CSV table, 1.6 MB

| sample\_id | submission\_id | ext\_plate | ext\_well | lib\_plate | lib\_well | i7 | i5 | total\_reads | nad5\_reads | job\_end | review\_open | review\_close | reviewer | pipeline\_call | final\_call |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S060214 | SUB-0412 | EX0119 | A1 | RN25-037-L1 | H4 | D704 | D508 | 3758354 | 2816 | 2025-07-11 16:05 | 2025-07-14 08:15:00 | 2025-07-14 08:17:32 | WH | Not detected | Not detected |
| S060215 | SUB-0412 | EX0119 | B1 | RN25-037-L1 | H11 | D711 | D508 | 4249003 | 2103 | 2025-07-11 15:47 | 2025-07-14 08:17:38 | 2025-07-14 08:20:56 | WH | Not detected | Not detected |
| S060216 | SUB-0412 | EX0119 | C1 | RN25-037-L1 | G10 | D710 | D507 | 3218653 | 1653 | 2025-07-11 15:54 | 2025-07-14 08:21:01 | 2025-07-14 08:25:18 | WH | Not detected | Not detected |
| S060217 | SUB-0412 | EX0119 | D1 | RN25-037-L1 | E1 | D701 | D505 | 5094185 | 2197 | 2025-07-11 15:47 | 2025-07-14 08:25:23 | 2025-07-14 08:31:03 | WH | Not detected | Not detected |
| S060218 | SUB-0412 | EX0119 | E1 | RN25-037-L1 | C7 | D707 | D503 | 3156957 | 864 | 2025-07-11 17:12 | 2025-07-14 08:31:07 | 2025-07-14 08:35:26 | WH | Not detected | Not detected |
| S060219 | SUB-0412 | EX0119 | F1 | RN25-037-L1 | G1 | D701 | D507 | 3487404 | 895 | 2025-07-11 17:20 | 2025-07-14 08:35:34 | 2025-07-14 08:38:22 | WH | Not detected | Not detected |
| S060220 | SUB-0413 | EX0119 | G1 | RN25-037-L1 | D6 | D706 | D504 | 3900891 | 1407 | 2025-07-11 17:05 | 2025-07-14 08:38:25 | 2025-07-14 08:41:45 | WH | Not detected | Not detected |
| S060221 | SUB-0413 | EX0119 | H1 | RN25-037-L1 | G2 | D702 | D507 | 4003801 | 3255 | 2025-07-11 17:55 | 2025-07-14 08:41:46 | 2025-07-14 08:44:16 | WH | Not detected | Not detected |
| S060222 | SUB-0413 | EX0119 | A2 | RN25-037-L1 | C4 | D704 | D503 | 3481986 | 1162 | 2025-07-11 18:09 | 2025-07-14 08:44:22 | 2025-07-14 08:46:53 | WH | Not detected | Not detected |
| S060223 | SUB-0413 | EX0119 | B2 | RN25-037-L1 | D5 | D705 | D504 | 4410216 | 1486 | 2025-07-11 18:09 | 2025-07-14 08:47:01 | 2025-07-14 08:51:16 | WH | Not detected | Not detected |
| S060224 | SUB-0413 | EX0119 | C2 | RN25-037-L1 | C8 | D708 | D503 | 5011556 | 987 | 2025-07-11 18:09 | 2025-07-14 08:51:24 | 2025-07-14 08:54:27 | WH | Not detected | Not detected |
| S060225 | SUB-0413 | EX0119 | D2 | RN25-037-L1 | E8 | D708 | D505 | 3599494 | 1835 | 2025-07-11 19:26 | 2025-07-14 08:54:32 | 2025-07-14 08:56:46 | WH | Not detected | Not detected |
| S060226 | SUB-0413 | EX0119 | E2 | RN25-037-L1 | D7 | D707 | D504 | 4877551 | 497 | 2025-07-11 19:38 | 2025-07-14 08:56:49 | 2025-07-14 09:00:45 | WH | Not detected | Not detected |
| S060227 | SUB-0413 | EX0119 | F2 | RN25-037-L1 | E2 | D702 | D505 | 3783318 | 1219 | 2025-07-11 19:13 | 2025-07-14 09:00:51 | 2025-07-14 09:05:06 | WH | Not detected | Not detected |
| S060228 | SUB-0413 | EX0119 | G2 | RN25-037-L1 | C12 | D712 | D503 | 4103920 | 1585 | 2025-07-11 19:56 | 2025-07-14 09:05:10 | 2025-07-14 09:07:43 | WH | Not detected | Not detected |
| S060229 | SUB-0413 | EX0119 | H2 | RN25-037-L1 | D11 | D711 | D504 | 2988896 | 668 | 2025-07-11 20:10 | 2025-07-14 09:07:50 | 2025-07-14 09:10:41 | WH | Not detected | Not detected |
| S060230 | SUB-0413 | EX0119 | A3 | RN25-037-L1 | B3 | D703 | D502 | 3706415 | 1005 | 2025-07-11 21:07 | 2025-07-14 09:10:48 | 2025-07-14 09:13:38 | WH | Not detected | Not detected |
| S060231 | SUB-0413 | EX0119 | B3 | RN25-037-L1 | H6 | D706 | D508 | 3611603 | 1973 | 2025-07-11 20:55 | 2025-07-14 09:13:44 | 2025-07-14 09:19:15 | WH | Not detected | Not detected |
| S060232 | SUB-0414 | EX0119 | C3 | RN25-037-L1 | G5 | D705 | D507 | 3874083 | 1462 | 2025-07-11 20:52 | 2025-07-14 09:19:21 | 2025-07-14 09:21:42 | WH | Not detected | Not detected |
| S060233 | SUB-0414 | EX0119 | D3 | RN25-037-L1 | F4 | D704 | D506 | 4263660 | 2987 | 2025-07-11 20:58 | 2025-07-14 09:21:50 | 2025-07-14 09:36:05 | WH | Not detected | Not detected |
| S060234 | SUB-0414 | EX0119 | E3 | RN25-037-L1 | B9 | D709 | D502 | 3538049 | 889 | 2025-07-11 21:43 | 2025-07-14 09:36:11 | 2025-07-14 09:54:02 | WH | Detected: ApMV | Detected: ApMV |
| S060235 | SUB-0414 | EX0119 | F3 | RN25-037-L1 | E12 | D712 | D505 | 3362094 | 952 | 2025-07-11 21:40 | 2025-07-14 09:54:09 | 2025-07-14 09:59:50 | WH | Not detected | Not detected |
| S060236 | SUB-0414 | EX0119 | G3 | RN25-037-L1 | H8 | D708 | D508 | 4117382 | 185 | 2025-07-11 21:38 | 2025-07-14 09:59:54 | 2025-07-14 10:25:32 | WH | QC fail | Inconclusive - resample |
| S060237 | SUB-0414 | EX0119 | H3 | RN25-037-L1 | F8 | D708 | D506 | 3836445 | 1365 | 2025-07-11 22:30 | 2025-07-14 10:25:33 | 2025-07-14 10:32:23 | WH | Not detected | Not detected |
| S060238 | SUB-0414 | EX0119 | A4 | RN25-037-L1 | B6 | D706 | D502 | 3375361 | 1301 | 2025-07-11 22:40 | 2025-07-14 10:32:25 | 2025-07-14 10:42:02 | WH | Not detected | Not detected |
| S060239 | SUB-0414 | EX0119 | B4 | RN25-037-L1 | G11 | D711 | D507 | 3861192 | 1558 | 2025-07-11 22:12 | 2025-07-14 10:42:09 | 2025-07-14 10:44:36 | WH | Not detected | Not detected |
| S060240 | SUB-0414 | EX0119 | C4 | RN25-037-L1 | E6 | D706 | D505 | 2922223 | 1912 | 2025-07-11 23:13 | 2025-07-14 10:44:42 | 2025-07-14 10:47:16 | WH | Not detected | Not detected |
| S060241 | SUB-0414 | EX0119 | D4 | RN25-037-L1 | G4 | D704 | D507 | 3666690 | 2417 | 2025-07-11 23:17 | 2025-07-14 10:47:22 | 2025-07-14 10:52:22 | WH | Not detected | Not detected |
| S060242 | SUB-0414 | EX0119 | E4 | RN25-037-L1 | A4 | D704 | D501 | 2495989 | 1214 | 2025-07-11 22:57 | 2025-07-14 10:52:28 | 2025-07-14 10:55:39 | WH | Not detected | Not detected |
| S060243 | SUB-0414 | EX0119 | F4 | RN25-037-L1 | A3 | D703 | D501 | 4129982 | 1288 | 2025-07-11 23:31 | 2025-07-14 10:55:44 | 2025-07-14 11:00:43 | WH | Not detected | Not detected |
| S060244 | SUB-0414 | EX0119 | G4 | RN25-037-L1 | H7 | D707 | D508 | 2506933 | 1304 | 2025-07-11 23:48 | 2025-07-14 11:00:47 | 2025-07-14 11:04:12 | WH | Not detected | Not detected |
| S060245 | SUB-0414 | EX0119 | H4 | RN25-037-L1 | D12 | D712 | D504 | 3075858 | 1137 | 2025-07-12 00:15 | 2025-07-14 11:04:19 | 2025-07-14 11:06:19 | WH | Not detected | Not detected |
| S060246 | SUB-0415 | EX0119 | A5 | RN25-037-L1 | D10 | D710 | D504 | 3935252 | 1388 | 2025-07-12 00:04 | 2025-07-14 11:06:26 | 2025-07-14 11:15:31 | WH | Detected: LChV-2 | Detected: LChV-2 |
| S060247 | SUB-0415 | EX0119 | B5 | RN25-037-L1 | D1 | D701 | D504 | 3546217 | 1831 | 2025-07-12 00:23 | 2025-07-14 11:15:37 | 2025-07-14 11:37:20 | WH | Detected: LChV-2 | Detected: LChV-2 |
| S060248 | SUB-0415 | EX0119 | C5 | RN25-037-L1 | F12 | D712 | D506 | 4161734 | 858 | 2025-07-12 01:20 | 2025-07-14 11:37:26 | 2025-07-14 11:39:43 | WH | Not detected | Not detected |
| S060249 | SUB-0415 | EX0119 | D5 | RN25-037-L1 | H2 | D702 | D508 | 4595518 | 1248 | 2025-07-12 01:28 | 2025-07-14 11:39:46 | 2025-07-14 11:43:16 | WH | Not detected | Not detected |
| S060250 | SUB-0415 | EX0119 | E5 | RN25-037-L1 | E10 | D710 | D505 | 4885931 | 157 | 2025-07-12 01:05 | 2025-07-14 11:43:20 | 2025-07-14 11:51:44 | WH | QC fail | Inconclusive - resample |
| S060251 | SUB-0415 | EX0119 | F5 | RN25-037-L1 | F6 | D706 | D506 | 3592465 | 1101 | 2025-07-12 02:01 | 2025-07-14 11:51:46 | 2025-07-14 11:55:11 | WH | Not detected | Not detected |
| S060252 | SUB-0415 | EX0119 | G5 | RN25-037-L1 | H9 | D709 | D508 | 3184100 | 2347 | 2025-07-12 02:45 | 2025-07-14 11:55:18 | 2025-07-14 12:07:29 | WH | Detected: LChV-2 | Detected: LChV-2 |
| S060256 | SUB-0417 | EX0119 | H5 | RN25-037-L1 | B11 | D711 | D502 | 3006689 | 996 | 2025-07-12 02:24 | 2025-07-14 12:07:33 | 2025-07-14 12:24:35 | WH | Not detected | Not detected |
| S060257 | SUB-0417 | EX0119 | A6 | RN25-037-L1 | A7 | D707 | D501 | 4232268 | 1084 | 2025-07-12 02:39 | 2025-07-14 12:15:00 | 2025-07-14 12:18:37 | TB | Not detected | Not detected |
| S060258 | SUB-0417 | EX0119 | B6 | RN25-037-L1 | A10 | D710 | D501 | 3364368 | 1456 | 2025-07-12 03:27 | 2025-07-14 12:18:38 | 2025-07-14 12:20:32 | TB | Not detected | Not detected |
| S060259 | SUB-0417 | EX0119 | C6 | RN25-037-L1 | C11 | D711 | D503 | 3265951 | 1516 | 2025-07-12 03:22 | 2025-07-14 12:20:33 | 2025-07-14 12:21:59 | TB | Not detected | Not detected |
| S060260 | SUB-0418 | EX0119 | D6 | RN25-037-L1 | C6 | D706 | D503 | 2401624 | 795 | 2025-07-12 03:53 | 2025-07-14 12:22:04 | 2025-07-14 12:23:44 | TB | Not detected | Not detected |
| S060261 | SUB-0418 | EX0119 | E6 | RN25-037-L1 | B1 | D701 | D502 | 4590409 | 657 | 2025-07-12 04:04 | 2025-07-14 12:23:51 | 2025-07-14 12:35:37 | TB | Not detected | Not detected |
| S060262 | SUB-0418 | EX0119 | F6 | RN25-037-L1 | B12 | D712 | D502 | 3347122 | 1044 | 2025-07-12 04:25 | 2025-07-14 12:24:36 | 2025-07-14 12:29:42 | WH | Not detected | Not detected |
| S060263 | SUB-0418 | EX0119 | G6 | RN25-037-L1 | A12 | D712 | D501 | 1585508 | 590 | 2025-07-12 04:47 | 2025-07-14 12:29:44 | 2025-07-14 12:40:00 | WH | QC fail | Inconclusive - resample |
| S060264 | SUB-0418 | EX0119 | H6 | RN25-037-L1 | F7 | D707 | D506 | 3132355 | 508 | 2025-07-12 04:53 | 2025-07-14 12:35:38 | 2025-07-14 13:02:29 | TB | Detected: ApMV | Detected: ApMV |
| S060265 | SUB-0418 | EX0119 | A7 | RN25-037-L1 | A2 | D702 | D501 | 5311230 | 873 | 2025-07-12 04:58 | 2025-07-14 12:40:08 | 2025-07-14 12:42:17 | WH | Not detected | Not detected |
| S060266 | SUB-0418 | EX0119 | B7 | RN25-037-L1 | H3 | D703 | D508 | 5230504 | 128 | 2025-07-12 05:43 | 2025-07-14 12:42:23 | 2025-07-14 12:51:18 | WH | QC fail | Inconclusive - resample |
| S060267 | SUB-0418 | EX0119 | C7 | RN25-037-L1 | E11 | D711 | D505 | 2787666 | 1148 | 2025-07-12 05:38 | 2025-07-14 12:51:19 | 2025-07-14 12:53:57 | WH | Not detected | Not detected |
| S060268 | SUB-0418 | EX0119 | D7 | RN25-037-L1 | F2 | D702 | D506 | 2937298 | 32 | 2025-07-12 06:31 | 2025-07-14 12:54:03 | 2025-07-14 13:17:06 | WH | QC fail | Inconclusive - resample |
| S060269 | SUB-0418 | EX0119 | E7 | RN25-037-L1 | A11 | D711 | D501 | 2603145 | 957 | 2025-07-12 05:55 | 2025-07-14 13:02:37 | 2025-07-14 13:05:40 | TB | Not detected | Not detected |
| S060270 | SUB-0418 | EX0119 | F7 | RN25-037-L1 | G7 | D707 | D507 | 3869042 | 1363 | 2025-07-12 06:29 | 2025-07-14 13:05:44 | 2025-07-14 13:09:36 | TB | Not detected | Not detected |
| S060271 | SUB-0418 | EX0119 | G7 | RN25-037-L1 | C3 | D703 | D503 | 3270974 | 2655 | 2025-07-12 06:54 | 2025-07-14 13:09:44 | 2025-07-14 13:18:27 | TB | Not detected | Not detected |
| S060272 | SUB-0418 | EX0119 | H7 | RN25-037-L1 | A1 | D701 | D501 | 3190443 | 1293 | 2025-07-12 06:43 | 2025-07-14 13:17:12 | 2025-07-14 13:20:00 | WH | Not detected | Not detected |
| S060273 | SUB-0418 | EX0119 | A8 | RN25-037-L1 | C5 | D705 | D503 | 3521497 | 1125 | 2025-07-12 07:48 | 2025-07-14 13:18:30 | 2025-07-14 13:21:45 | TB | Not detected | Not detected |
| S060274 | SUB-0418 | EX0119 | B8 | RN25-037-L1 | E3 | D703 | D505 | 4631532 | 1668 | 2025-07-12 08:00 | 2025-07-14 13:20:03 | 2025-07-14 13:23:57 | WH | Not detected | Not detected |
| S060275 | SUB-0418 | EX0119 | C8 | RN25-037-L1 | D9 | D709 | D504 | 3399563 | 839 | 2025-07-12 07:40 | 2025-07-14 13:21:49 | 2025-07-14 13:26:57 | TB | Not detected | Not detected |

… (11,289 more rows and more columns in the original file)

## lims\_submissions.csv

[Open the file](inputs/lims_submissions.csv) · CSV table, 95 KB

| submission\_id | client\_id | client\_name | crop | matrix | n\_samples | received\_at | hold\_reason | accepted\_at | released\_at |
|---|---|---|---|---|---|---|---|---|---|
| SUB-0412 | C-1058 | Toppenish Creek Hop Ranch | Hop | Leaf/petiole | 6 | 2025-06-30 11:09 |   | 2025-06-30 11:09 | 2025-07-14 10:10 |
| SUB-0413 | C-1040 | Zillah Vine Nursery | Grape | Leaf/petiole | 12 | 2025-06-30 11:27 |   | 2025-06-30 11:27 | 2025-07-14 10:31 |
| SUB-0414 | C-1022 | Konnowac Hop Farms | Hop | Leaf/petiole | 14 | 2025-06-30 12:18 |   | 2025-06-30 12:18 | 2025-07-14 12:40 |
| SUB-0415 | C-1014 | Crewport Nursery Co. | Cherry | Leaf/petiole | 7 | 2025-06-30 14:10 |   | 2025-06-30 14:10 | 2025-07-16 15:16 |
| SUB-0416 | C-1067 | Cowiche Fruit Growers | Apple | Leaf/petiole | 3 | 2025-06-30 15:04 | Sample count does not match form | 2025-07-07 15:36 | 2025-07-16 13:07 |
| SUB-0417 | C-1031 | Moxee Rhizome Company | Hop | Leaf/petiole | 4 | 2025-07-01 09:58 |   | 2025-07-01 09:58 | 2025-07-14 13:45 |
| SUB-0418 | C-1052 | Wapato Rootstock LLC | Apple | Leaf/petiole | 20 | 2025-07-01 11:03 |   | 2025-07-01 11:03 | 2025-07-14 13:59 |
| SUB-0419 | C-1052 | Wapato Rootstock LLC | Apple | Leaf/petiole | 11 | 2025-07-01 11:32 | Duplicate sample IDs | 2025-07-09 08:10 | 2025-07-22 14:28 |
| SUB-0420 | C-1067 | Cowiche Fruit Growers | Apple | Leaf/petiole | 13 | 2025-07-01 11:42 |   | 2025-07-01 11:42 | 2025-07-14 16:47 |
| SUB-0421 | C-1014 | Crewport Nursery Co. | Cherry | Leaf/petiole | 10 | 2025-07-01 11:54 |   | 2025-07-01 11:54 | 2025-07-15 10:35 |
| SUB-0422 | C-1067 | Cowiche Fruit Growers | Apple | Leaf/petiole | 32 | 2025-07-01 12:06 |   | 2025-07-01 12:06 | 2025-07-15 13:25 |
| SUB-0423 | C-1067 | Cowiche Fruit Growers | Cherry | Leaf/petiole | 18 | 2025-07-01 12:18 |   | 2025-07-01 12:18 | 2025-07-15 13:40 |
| SUB-0424 | C-1075 | Harrah Nursery Stock | Apple | Leaf/petiole | 8 | 2025-07-02 10:52 |   | 2025-07-02 10:52 | 2025-07-15 14:07 |
| SUB-0425 | C-1022 | Konnowac Hop Farms | Hop | Leaf/petiole | 16 | 2025-07-02 12:07 |   | 2025-07-02 12:07 | 2025-07-15 16:51 |
| SUB-0426 | C-1080 | Mabton Hop Growers | Hop | Leaf/petiole | 16 | 2025-07-02 15:27 |   | 2025-07-02 15:27 | 2025-07-16 10:16 |
| SUB-0427 | C-1058 | Toppenish Creek Hop Ranch | Hop | Leaf/petiole | 15 | 2025-07-03 08:41 | Duplicate sample IDs | 2025-07-14 09:07 | 2025-07-23 13:28 |
| SUB-0428 | C-1022 | Konnowac Hop Farms | Hop | Leaf/petiole | 7 | 2025-07-03 09:34 |   | 2025-07-03 09:34 | 2025-07-18 16:03 |
| SUB-0429 | C-1037 | Buena Budwood Cooperative | Cherry | Leaf/petiole | 7 | 2025-07-07 13:13 |   | 2025-07-07 13:13 | 2025-07-18 16:26 |
| SUB-0430 | C-1031 | Moxee Rhizome Company | Hop | Leaf/petiole | 22 | 2025-07-07 14:57 |   | 2025-07-07 14:57 | 2025-07-16 13:09 |
| SUB-0431 | C-1014 | Crewport Nursery Co. | Cherry | Leaf/petiole | 5 | 2025-07-07 15:14 | Sample count does not match form | 2025-07-11 10:32 | 2025-07-23 09:41 |
| SUB-0432 | C-1080 | Mabton Hop Growers | Hop | Leaf/petiole | 18 | 2025-07-08 08:30 |   | 2025-07-08 08:30 | 2025-07-16 13:36 |
| SUB-0433 | C-1022 | Konnowac Hop Farms | Hop | Leaf/petiole | 11 | 2025-07-08 09:07 |   | 2025-07-08 09:07 | 2025-07-21 16:42 |
| SUB-0434 | C-1037 | Buena Budwood Cooperative | Apple | Leaf/petiole | 4 | 2025-07-08 09:56 |   | 2025-07-08 09:56 | 2025-07-21 16:30 |
| SUB-0435 | C-1058 | Toppenish Creek Hop Ranch | Hop | Leaf/petiole | 9 | 2025-07-08 10:36 | Tree/block IDs missing | 2025-07-17 14:55 | 2025-07-31 11:00 |
| SUB-0436 | C-1063 | Outlook Vineyards | Grape | Leaf/petiole | 21 | 2025-07-08 12:49 |   | 2025-07-08 12:49 | 2025-07-23 16:33 |
| SUB-0437 | C-1067 | Cowiche Fruit Growers | Apple | Leaf/petiole | 6 | 2025-07-08 13:46 | Tree/block IDs missing | 2025-07-18 14:18 | 2025-08-01 09:22 |
| SUB-0438 | C-1031 | Moxee Rhizome Company | Hop | Leaf/petiole | 24 | 2025-07-08 13:57 |   | 2025-07-08 13:57 | 2025-07-22 13:37 |
| SUB-0439 | C-1075 | Harrah Nursery Stock | Apple | Leaf/petiole | 28 | 2025-07-08 14:01 | Tree/block IDs missing | 2025-07-16 12:42 | 2025-07-30 13:15 |
| SUB-0440 | C-1040 | Zillah Vine Nursery | Grape | Leaf/petiole | 3 | 2025-07-08 14:39 |   | 2025-07-08 14:39 | 2025-07-22 13:57 |
| SUB-0441 | C-1040 | Zillah Vine Nursery | Grape | Leaf/petiole | 9 | 2025-07-08 14:51 |   | 2025-07-08 14:51 | 2025-07-22 13:15 |
| SUB-0442 | C-1075 | Harrah Nursery Stock | Apple | Leaf/petiole | 7 | 2025-07-09 08:05 |   | 2025-07-09 08:05 | 2025-07-22 13:59 |
| SUB-0443 | C-1071 | Satus Canyon Vineyards | Grape | Leaf/petiole | 9 | 2025-07-09 10:36 |   | 2025-07-09 10:36 | 2025-07-22 14:34 |
| SUB-0444 | C-1040 | Zillah Vine Nursery | Grape | Leaf/petiole | 40 | 2025-07-09 13:23 | Sample count does not match form | 2025-07-11 14:39 | 2025-07-25 15:33 |
| SUB-0445 | C-1052 | Wapato Rootstock LLC | Cherry | Leaf/petiole | 13 | 2025-07-09 15:36 |   | 2025-07-09 15:36 | 2025-07-22 16:27 |
| SUB-0446 | C-1046 | Parker Heights Orchards | Apple | Leaf/petiole | 18 | 2025-07-10 10:24 |   | 2025-07-10 10:24 | 2025-07-22 17:50 |
| SUB-0447 | C-1058 | Toppenish Creek Hop Ranch | Hop | Leaf/petiole | 20 | 2025-07-10 11:02 | Panel not selected | 2025-07-15 15:54 | 2025-08-01 16:14 |
| SUB-0448 | C-1040 | Zillah Vine Nursery | Grape | Leaf/petiole | 7 | 2025-07-14 09:35 |   | 2025-07-14 09:35 | 2025-07-25 15:55 |
| SUB-0449 | C-1052 | Wapato Rootstock LLC | Cherry | Leaf/petiole | 5 | 2025-07-14 09:45 |   | 2025-07-14 09:45 | 2025-07-23 14:40 |
| SUB-0450 | C-1084 | Gleed Orchard Supply | Apple | Leaf/petiole | 14 | 2025-07-14 09:51 |   | 2025-07-14 09:51 | 2025-07-23 15:22 |
| SUB-0451 | C-1040 | Zillah Vine Nursery | Grape | Leaf/petiole | 24 | 2025-07-14 11:37 |   | 2025-07-14 11:37 | 2025-07-28 10:56 |
| SUB-0452 | C-1046 | Parker Heights Orchards | Cherry | Leaf/petiole | 11 | 2025-07-14 12:06 | Sample count does not match form | 2025-07-21 12:30 | 2025-08-01 10:37 |
| SUB-0453 | C-1031 | Moxee Rhizome Company | Hop | Leaf/petiole | 10 | 2025-07-14 15:26 | Sample count does not match form | 2025-07-16 11:51 | 2025-07-29 17:22 |
| SUB-0454 | C-1014 | Crewport Nursery Co. | Cherry | Leaf/petiole | 8 | 2025-07-15 09:05 | Duplicate sample IDs | 2025-07-17 11:15 | 2025-07-31 10:15 |
| SUB-0455 | C-1022 | Konnowac Hop Farms | Hop | Leaf/petiole | 15 | 2025-07-15 12:30 |   | 2025-07-15 12:30 | 2025-07-28 11:59 |
| SUB-0456 | C-1014 | Crewport Nursery Co. | Cherry | Leaf/petiole | 33 | 2025-07-15 14:10 |   | 2025-07-15 14:10 | 2025-07-30 15:20 |
| SUB-0457 | C-1046 | Parker Heights Orchards | Cherry | Leaf/petiole | 33 | 2025-07-16 08:03 | Sample count does not match form | 2025-07-17 15:36 | 2025-08-06 15:38 |
| SUB-0458 | C-1031 | Moxee Rhizome Company | Hop | Leaf/petiole | 24 | 2025-07-16 10:15 |   | 2025-07-16 10:15 | 2025-08-01 16:39 |
| SUB-0459 | C-1031 | Moxee Rhizome Company | Hop | Leaf/petiole | 28 | 2025-07-16 15:47 |   | 2025-07-16 15:47 | 2025-08-01 16:36 |
| SUB-0460 | C-1022 | Konnowac Hop Farms | Hop | Leaf/petiole | 4 | 2025-07-17 08:47 |   | 2025-07-17 08:47 | 2025-08-01 15:31 |
| SUB-0461 | C-1031 | Moxee Rhizome Company | Hop | Leaf/petiole | 14 | 2025-07-17 10:32 |   | 2025-07-17 10:32 | 2025-07-31 09:51 |
| SUB-0462 | C-1014 | Crewport Nursery Co. | Cherry | Leaf/petiole | 9 | 2025-07-17 12:34 | Panel not selected | 2025-07-22 15:27 | 2025-08-01 15:37 |
| SUB-0463 | C-1037 | Buena Budwood Cooperative | Cherry | Leaf/petiole | 20 | 2025-07-17 15:27 | Panel not selected | 2025-07-22 15:20 | 2025-08-06 16:34 |
| SUB-0464 | C-1040 | Zillah Vine Nursery | Grape | Leaf/petiole | 19 | 2025-07-18 10:10 |   | 2025-07-18 10:10 | 2025-08-06 15:01 |
| SUB-0465 | C-1037 | Buena Budwood Cooperative | Cherry | Leaf/petiole | 5 | 2025-07-18 14:13 |   | 2025-07-18 14:13 | 2025-07-31 17:58 |
| SUB-0466 | C-1046 | Parker Heights Orchards | Apple | Leaf/petiole | 19 | 2025-07-21 09:44 |   | 2025-07-21 09:44 | 2025-08-01 10:02 |
| SUB-0467 | C-1037 | Buena Budwood Cooperative | Apple | Leaf/petiole | 8 | 2025-07-21 10:24 | Tree/block IDs missing | 2025-07-29 12:00 | 2025-08-11 09:12 |
| SUB-0468 | C-1067 | Cowiche Fruit Growers | Cherry | Leaf/petiole | 15 | 2025-07-22 08:18 |   | 2025-07-22 08:18 | 2025-08-01 13:12 |
| SUB-0469 | C-1080 | Mabton Hop Growers | Hop | Leaf/petiole | 7 | 2025-07-22 09:09 |   | 2025-07-22 09:09 | 2025-08-01 13:30 |
| SUB-0470 | C-1040 | Zillah Vine Nursery | Grape | Leaf/petiole | 14 | 2025-07-22 12:47 |   | 2025-07-22 12:47 | 2025-08-01 14:21 |

… (772 more rows in the original file)

## pipeline\_hits.csv

[Open the file](inputs/pipeline_hits.csv) · CSV table, 155 KB

| sample\_id | target | reads | on\_panel |
|---|---|---|---|
| S060216 | PvEV | 11 | N |
| S060219 | PvEV | 11 | N |
| S060221 | PvEV | 26 | N |
| S060228 | ApMV | 1 | N |
| S060228 | PvEV | 14 | N |
| S060232 | PvEV | 24 | N |
| S060233 | ApMV | 8 | Y |
| S060234 | ApMV | 10 | Y |
| S060235 | PvEV | 16 | N |
| S060237 | ApMV | 2 | Y |
| S060238 | ApMV | 1 | Y |
| S060239 | PvEV | 14 | N |
| S060241 | PvEV | 17 | N |
| S060243 | PNRSV | 1 | N |
| S060245 | PvEV | 5 | N |
| S060246 | LChV-2 | 1073 | Y |
| S060247 | LChV-2 | 851 | Y |
| S060248 | ApMV | 4 | N |
| S060248 | PvEV | 7 | N |
| S060250 | ApMV | 1 | N |
| S060251 | ApMV | 2 | N |
| S060252 | ApMV | 10 | N |
| S060252 | LChV-2 | 7425 | Y |
| S060256 | ApMV | 1 | Y |
| S060261 | ApMV | 1 | Y |
| S060262 | PvEV | 6 | N |
| S060263 | PvEV | 13 | N |
| S060264 | ApMV | 12 | Y |
| S060268 | ApMV | 9 | Y |
| S060270 | PvEV | 15 | N |
| S060271 | ApMV | 1 | Y |
| S060272 | PNRSV | 1 | N |
| S060275 | ApMV | 4 | Y |
| S060275 | PNRSV | 1 | N |
| S060291 | ACLSV | 16 | Y |
| S060291 | ApMV | 5 | Y |
| S060291 | LChV-2 | 1 | N |
| S060293 | ApMV | 122092 | Y |
| S060294 | ACLSV | 921 | Y |
| S060296 | ApMV | 8454 | Y |
| S060297 | ApMV | 3 | Y |
| S060298 | LChV-2 | 1 | N |
| S060299 | ACLSV | 337 | Y |
| S060302 | ACLSV | 115 | Y |
| S060303 | ApMV | 885 | Y |
| S060304 | ApMV | 5 | N |
| S060304 | LChV-2 | 1 | Y |
| S060304 | PNRSV | 6385 | Y |
| S060305 | PvEV | 23 | N |
| S060306 | ApMV | 1 | N |
| S060307 | PNRSV | 2375 | Y |
| S060308 | ApMV | 6 | N |
| S060308 | LChV-2 | 1 | Y |
| S060308 | PvEV | 16 | N |
| S060310 | PNRSV | 96 | Y |
| S060311 | ApMV | 1 | N |
| S060312 | XDP | 4 | Y |
| S060313 | ApMV | 14 | N |
| S060315 | ApMV | 1 | Y |

… (8,607 more rows in the original file)

## rtqpcr\_confirmations.csv

[Open the file](inputs/rtqpcr_confirmations.csv) · CSV table, 25 KB

| set\_date | result\_at | sample\_id | target | ct | result |
|---|---|---|---|---|---|
| 2025-07-15 | 2025-07-16 14:55 | S060246 | LChV-2 | 28.4 | Confirmed |
| 2025-07-15 | 2025-07-16 14:34 | S060247 | LChV-2 | 28.7 | Confirmed |
| 2025-07-15 | 2025-07-16 14:09 | S060252 | LChV-2 | 27.5 | Confirmed |
| 2025-07-17 | 2025-07-18 14:54 | S060421 | HSVd | 28.1 | Confirmed |
| 2025-07-17 | 2025-07-18 14:48 | S060427 | XDP | 28.6 | Confirmed |
| 2025-07-17 | 2025-07-18 14:43 | S060432 | XDP | 28.1 | Confirmed |
| 2025-07-22 | 2025-07-23 14:26 | S060505 | GLRaV-3 | 23.4 | Confirmed |
| 2025-07-22 | 2025-07-23 14:53 | S060512 | GLRaV-3 | 30.5 | Confirmed |
| 2025-07-24 | 2025-07-25 14:37 | S060618 | GLRaV-3 |   | Not amplified |
| 2025-07-24 | 2025-07-25 14:13 | S060639 | GLRaV-3 |   | Not amplified |
| 2025-07-24 | 2025-07-25 14:47 | S060700 | GLRaV-3 | 27.7 | Confirmed |
| 2025-07-24 | 2025-07-25 14:07 | S060704 | GLRaV-3 |   | Not amplified |
| 2025-07-24 | 2025-07-25 14:27 | S060706 | GLRaV-3 | 23.2 | Confirmed |
| 2025-07-24 | 2025-07-25 14:33 | S060726 | GLRaV-3 |   | Not amplified |
| 2025-07-29 | 2025-07-30 14:49 | S060687 | HSVd |   | Not amplified |
| 2025-07-29 | 2025-07-30 14:06 | S060803 | XDP | 27.2 | Confirmed |
| 2025-07-29 | 2025-07-30 14:15 | S060810 | XDP | 30.3 | Confirmed |
| 2025-07-29 | 2025-07-30 14:11 | S060814 | XDP | 31.6 | Confirmed |
| 2025-07-29 | 2025-07-30 14:32 | S060818 | XDP | 25.1 | Confirmed |
| 2025-07-29 | 2025-07-30 14:43 | S060822 | XDP | 28.8 | Confirmed |
| 2025-07-29 | 2025-07-30 14:59 | S060823 | XDP | 25.9 | Confirmed |
| 2025-07-29 | 2025-07-30 14:01 | S060826 | XDP | 25.3 | Confirmed |
| 2025-07-31 | 2025-08-01 14:05 | S060691 | HSVd |   | Not amplified |
| 2025-07-31 | 2025-08-01 14:57 | S060698 | HSVd |   | Not amplified |
| 2025-07-31 | 2025-08-01 14:45 | S060860 | HSVd |   | Not amplified |
| 2025-07-31 | 2025-08-01 14:28 | S060861 | HSVd | 28.4 | Confirmed |
| 2025-07-31 | 2025-08-01 14:17 | S060862 | HSVd |   | Not amplified |
| 2025-07-31 | 2025-08-01 14:29 | S060863 | HSVd | 32.0 | Confirmed |
| 2025-07-31 | 2025-08-01 14:16 | S060866 | HSVd | 28.3 | Confirmed |
| 2025-07-31 | 2025-08-01 14:33 | S060867 | HSVd | 22.3 | Confirmed |
| 2025-07-31 | 2025-08-01 14:09 | S060869 | HSVd | 30.5 | Confirmed |
| 2025-07-31 | 2025-08-01 14:22 | S060870 | HSVd | 34.1 | Confirmed |
| 2025-07-31 | 2025-08-01 14:49 | S060877 | HSVd | 25.0 | Confirmed |
| 2025-07-31 | 2025-08-01 14:15 | S060878 | HSVd | 30.0 | Confirmed |
| 2025-07-31 | 2025-08-01 14:00 | S060879 | HSVd | 28.3 | Confirmed |
| 2025-07-31 | 2025-08-01 14:28 | S060882 | HSVd | 31.9 | Confirmed |
| 2025-07-31 | 2025-08-01 14:45 | S060883 | HSVd | 32.7 | Confirmed |
| 2025-07-31 | 2025-08-01 14:11 | S060899 | HSVd |   | Not amplified |
| 2025-07-31 | 2025-08-01 14:38 | S060901 | HSVd |   | Not amplified |
| 2025-07-31 | 2025-08-01 14:00 | S060915 | HSVd |   | Not amplified |
| 2025-08-05 | 2025-08-06 14:54 | S060830 | LChV-2 | 24.6 | Confirmed |
| 2025-08-05 | 2025-08-06 14:16 | S060835 | LChV-2 | 30.9 | Confirmed |
| 2025-08-05 | 2025-08-06 14:38 | S060838 | LChV-2 | 27.7 | Confirmed |
| 2025-08-05 | 2025-08-06 14:14 | S060840 | LChV-2 |   | Not amplified |
| 2025-08-05 | 2025-08-06 14:46 | S060843 | LChV-2 | 28.0 | Confirmed |
| 2025-08-05 | 2025-08-06 14:25 | S060844 | LChV-2 | 29.9 | Confirmed |
| 2025-08-05 | 2025-08-06 14:35 | S060846 | LChV-2 | 31.3 | Confirmed |
| 2025-08-05 | 2025-08-06 14:49 | S060849 | LChV-2 |   | Not amplified |
| 2025-08-05 | 2025-08-06 14:02 | S060850 | LChV-2 | 27.3 | Confirmed |
| 2025-08-05 | 2025-08-06 14:13 | S060852 | LChV-2 | 30.7 | Confirmed |
| 2025-08-05 | 2025-08-06 14:27 | S060859 | LChV-2 | 31.0 | Confirmed |
| 2025-08-05 | 2025-08-06 14:55 | S060939 | XDP | 32.3 | Confirmed |
| 2025-08-05 | 2025-08-06 14:22 | S060960 | GLRaV-3 | 23.6 | Confirmed |
| 2025-08-05 | 2025-08-06 14:35 | S060969 | GLRaV-3 | 31.4 | Confirmed |
| 2025-08-05 | 2025-08-06 14:23 | S061086 | GLRaV-3 | 24.9 | Confirmed |
| 2025-08-05 | 2025-08-06 14:57 | S061087 | GLRaV-3 | 30.3 | Confirmed |
| 2025-08-05 | 2025-08-06 14:42 | S061088 | GLRaV-3 | 24.0 | Confirmed |
| 2025-08-05 | 2025-08-06 14:37 | S061090 | GLRaV-3 | 27.7 | Confirmed |
| 2025-08-05 | 2025-08-06 14:42 | S061094 | GLRaV-3 | 32.3 | Confirmed |

… (398 more rows in the original file)

## sacct\_vpipe\_2025-09-08\_2025-10-05.txt

[Open the file](inputs/sacct_vpipe_2025-09-08_2025-10-05.txt) · text, 553 KB

```
JobID|JobName|Partition|Account|State|ExitCode|ReqCPUS|ReqMem|Submit|Start|End|Elapsed|TotalCPU|MaxRSS|NodeList
418208|vpipe_S062927|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T15:12:07|2025-09-12T16:25:11|01:13:04|04:52:52||yak-hpc01
418208.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T15:12:07|2025-09-12T15:12:07|2025-09-12T16:25:11|01:13:04|04:52:52|5529178K|yak-hpc01
418209|vpipe_S062928|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T15:12:15|2025-09-12T16:13:11|01:00:56|03:35:41||yak-hpc01
418209.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T15:12:15|2025-09-12T15:12:15|2025-09-12T16:13:11|01:00:56|03:35:41|10125654K|yak-hpc01
418210|vpipe_S062929|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T15:12:02|2025-09-12T16:09:03|00:57:01|02:45:28||yak-hpc01
418210.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T15:12:02|2025-09-12T15:12:02|2025-09-12T16:09:03|00:57:01|02:45:28|8970224K|yak-hpc01
418211|vpipe_S062930|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T15:12:11|2025-09-12T16:00:26|00:48:15|03:15:41||yak-hpc01
418211.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T15:12:11|2025-09-12T15:12:11|2025-09-12T16:00:26|00:48:15|03:15:41|7166370K|yak-hpc01
418212|vpipe_S062931|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T16:00:40|2025-09-12T16:59:07|00:58:27|03:28:32||yak-hpc01
418212.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T16:00:40|2025-09-12T16:00:40|2025-09-12T16:59:07|00:58:27|03:28:32|8978443K|yak-hpc01
418213|vpipe_S062932|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T16:09:15|2025-09-12T17:38:59|01:29:44|04:57:12||yak-hpc01
418213.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T16:09:15|2025-09-12T16:09:15|2025-09-12T17:38:59|01:29:44|04:57:12|10266551K|yak-hpc01
418214|vpipe_S062933|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T16:13:15|2025-09-12T16:45:51|00:32:36|01:45:13||yak-hpc01
418214.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T16:13:15|2025-09-12T16:13:15|2025-09-12T16:45:51|00:32:36|01:45:13|11968786K|yak-hpc01
418215|vpipe_S062934|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T16:25:22|2025-09-12T17:49:57|01:24:35|05:10:52||yak-hpc01
418215.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T16:25:22|2025-09-12T16:25:22|2025-09-12T17:49:57|01:24:35|05:10:52|11951552K|yak-hpc01
418216|vpipe_S062935|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T16:46:05|2025-09-12T18:02:30|01:16:25|04:12:50||yak-hpc01
418216.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T16:46:05|2025-09-12T16:46:05|2025-09-12T18:02:30|01:16:25|04:12:50|10455939K|yak-hpc01
418217|vpipe_S062936|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T16:59:11|2025-09-12T18:16:12|01:17:01|04:33:24||yak-hpc01
418217.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T16:59:11|2025-09-12T16:59:11|2025-09-12T18:16:12|01:17:01|04:33:24|12244773K|yak-hpc01
418218|vpipe_S062937|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T17:39:00|2025-09-12T18:34:53|00:55:53|03:41:34||yak-hpc01
418218.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T17:39:00|2025-09-12T17:39:00|2025-09-12T18:34:53|00:55:53|03:41:34|6951450K|yak-hpc01
418219|vpipe_S062938|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T17:50:00|2025-09-12T18:19:47|00:29:47|01:54:30||yak-hpc01
418219.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T17:50:00|2025-09-12T17:50:00|2025-09-12T18:19:47|00:29:47|01:54:30|6655553K|yak-hpc01
418220|vpipe_S062939|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T18:02:31|2025-09-12T19:09:55|01:07:24|04:05:00||yak-hpc01
418220.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T18:02:31|2025-09-12T18:02:31|2025-09-12T19:09:55|01:07:24|04:05:00|8328256K|yak-hpc01
418221|vpipe_S062940|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T18:16:15|2025-09-12T19:00:13|00:43:58|02:18:15||yak-hpc01
418221.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T18:16:15|2025-09-12T18:16:15|2025-09-12T19:00:13|00:43:58|02:18:15|13007398K|yak-hpc01
418222|vpipe_S062941|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T18:19:49|2025-09-12T19:06:35|00:46:46|02:44:31||yak-hpc01
418222.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T18:19:49|2025-09-12T18:19:49|2025-09-12T19:06:35|00:46:46|02:44:31|12563905K|yak-hpc01
418223|vpipe_S062942|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T18:35:01|2025-09-12T19:50:47|01:15:46|04:31:36||yak-hpc01
418223.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T18:35:01|2025-09-12T18:35:01|2025-09-12T19:50:47|01:15:46|04:31:36|13920417K|yak-hpc01
418224|vpipe_S062943|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T19:00:18|2025-09-12T19:46:39|00:46:21|03:17:32||yak-hpc01
418224.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T19:00:18|2025-09-12T19:00:18|2025-09-12T19:46:39|00:46:21|03:17:32|12366553K|yak-hpc01
418225|vpipe_S062944|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T19:06:52|2025-09-12T19:52:10|00:45:18|02:39:33||yak-hpc01
418225.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T19:06:52|2025-09-12T19:06:52|2025-09-12T19:52:10|00:45:18|02:39:33|17236763K|yak-hpc01
418226|vpipe_S062945|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T19:09:56|2025-09-12T20:24:43|01:14:47|04:53:45||yak-hpc01
418226.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T19:09:56|2025-09-12T19:09:56|2025-09-12T20:24:43|01:14:47|04:53:45|16022771K|yak-hpc01
418227|vpipe_S062946|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T19:46:52|2025-09-12T20:53:17|01:06:25|03:50:47||yak-hpc01
418227.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T19:46:52|2025-09-12T19:46:52|2025-09-12T20:53:17|01:06:25|03:50:47|6479842K|yak-hpc01
418228|vpipe_S062947|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T19:50:55|2025-09-12T20:20:21|00:29:26|01:40:09||yak-hpc01
418228.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T19:50:55|2025-09-12T19:50:55|2025-09-12T20:20:21|00:29:26|01:40:09|8001610K|yak-hpc01
418229|vpipe_S062948|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T19:52:22|2025-09-12T21:28:53|01:36:31|06:50:47||yak-hpc01
418229.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T19:52:22|2025-09-12T19:52:22|2025-09-12T21:28:53|01:36:31|06:50:47|5077640K|yak-hpc01
418230|vpipe_S062729|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T20:20:24|2025-09-12T21:07:26|00:47:02|02:26:12||yak-hpc01
418230.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T20:20:24|2025-09-12T20:20:24|2025-09-12T21:07:26|00:47:02|02:26:12|7074279K|yak-hpc01
418231|vpipe_S062730|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T20:24:59|2025-09-12T21:32:16|01:07:17|03:38:10||yak-hpc01
418231.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T20:24:59|2025-09-12T20:24:59|2025-09-12T21:32:16|01:07:17|03:38:10|6738851K|yak-hpc01
418232|vpipe_S062731|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T20:53:22|2025-09-12T21:37:29|00:44:07|02:43:03||yak-hpc01
418232.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T20:53:22|2025-09-12T20:53:22|2025-09-12T21:37:29|00:44:07|02:43:03|5152017K|yak-hpc01
418233|vpipe_S062732|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T21:07:27|2025-09-12T22:11:17|01:03:50|04:04:16||yak-hpc01
418233.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T21:07:27|2025-09-12T21:07:27|2025-09-12T22:11:17|01:03:50|04:04:16|6095953K|yak-hpc01
418234|vpipe_S062733|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T21:29:09|2025-09-12T22:21:33|00:52:24|03:08:06||yak-hpc01
418234.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T21:29:09|2025-09-12T21:29:09|2025-09-12T22:21:33|00:52:24|03:08:06|6956538K|yak-hpc01
418235|vpipe_S062734|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T21:32:29|2025-09-12T22:27:08|00:54:39|02:39:22||yak-hpc01
418235.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T21:32:29|2025-09-12T21:32:29|2025-09-12T22:27:08|00:54:39|02:39:22|5908241K|yak-hpc01
418236|vpipe_S062735|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T21:37:31|2025-09-12T22:36:18|00:58:47|03:57:47||yak-hpc01
418236.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T21:37:31|2025-09-12T21:37:31|2025-09-12T22:36:18|00:58:47|03:57:47|7966076K|yak-hpc01
418237|vpipe_S062736|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T22:11:19|2025-09-12T22:52:52|00:41:33|02:25:30||yak-hpc01
418237.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T22:11:19|2025-09-12T22:11:19|2025-09-12T22:52:52|00:41:33|02:25:30|7623737K|yak-hpc01
418238|vpipe_S062737|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T22:21:35|2025-09-12T23:01:00|00:39:25|01:58:21||yak-hpc01
418238.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T22:21:35|2025-09-12T22:21:35|2025-09-12T23:01:00|00:39:25|01:58:21|8916600K|yak-hpc01
418239|vpipe_S062738|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T22:27:13|2025-09-12T23:26:19|00:59:06|03:44:16||yak-hpc01
418239.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T22:27:13|2025-09-12T22:27:13|2025-09-12T23:26:19|00:59:06|03:44:16|13596938K|yak-hpc01
418240|vpipe_S062739|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T22:36:32|2025-09-12T23:49:34|01:13:02|04:51:18||yak-hpc01
418240.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T22:36:32|2025-09-12T22:36:32|2025-09-12T23:49:34|01:13:02|04:51:18|6017899K|yak-hpc01
418241|vpipe_S062740|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T22:53:02|2025-09-12T23:58:13|01:05:11|03:39:37||yak-hpc01
418241.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T22:53:02|2025-09-12T22:53:02|2025-09-12T23:58:13|01:05:11|03:39:37|8554927K|yak-hpc01
418242|vpipe_S062741|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T23:01:16|2025-09-13T00:26:57|01:25:41|05:35:38||yak-hpc01
418242.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T23:01:16|2025-09-12T23:01:16|2025-09-13T00:26:57|01:25:41|05:35:38|4939861K|yak-hpc01
418243|vpipe_S062742|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T23:26:22|2025-09-13T00:42:33|01:16:11|05:11:30||yak-hpc01
418243.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T23:26:22|2025-09-12T23:26:22|2025-09-13T00:42:33|01:16:11|05:11:30|8025261K|yak-hpc01
418244|vpipe_S062743|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T23:49:36|2025-09-13T00:56:37|01:07:01|03:36:39||yak-hpc01
418244.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T23:49:36|2025-09-12T23:49:36|2025-09-13T00:56:37|01:07:01|03:36:39|10558160K|yak-hpc01
418245|vpipe_S062744|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-12T23:58:23|2025-09-13T00:48:38|00:50:15|03:09:41||yak-hpc01
418245.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-12T23:58:23|2025-09-12T23:58:23|2025-09-13T00:48:38|00:50:15|03:09:41|12447140K|yak-hpc01
418246|vpipe_S062949|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T00:27:00|2025-09-13T01:27:06|01:00:06|03:36:49||yak-hpc01
418246.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T00:27:00|2025-09-13T00:27:00|2025-09-13T01:27:06|01:00:06|03:36:49|14758245K|yak-hpc01
418247|vpipe_S062950|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T00:42:38|2025-09-13T02:09:36|01:26:58|05:20:30||yak-hpc01
418247.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T00:42:38|2025-09-13T00:42:38|2025-09-13T02:09:36|01:26:58|05:20:30|12286638K|yak-hpc01
418248|vpipe_S062951|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T00:48:53|2025-09-13T02:15:43|01:26:50|04:47:40||yak-hpc01
418248.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T00:48:53|2025-09-13T00:48:53|2025-09-13T02:15:43|01:26:50|04:47:40|7756726K|yak-hpc01
418249|vpipe_S062952|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T00:56:42|2025-09-13T01:51:16|00:54:34|03:05:12||yak-hpc01
418249.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T00:56:42|2025-09-13T00:56:42|2025-09-13T01:51:16|00:54:34|03:05:12|9825310K|yak-hpc01
418250|vpipe_S062953|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T01:27:18|2025-09-13T02:28:24|01:01:06|03:53:00||yak-hpc01
418250.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T01:27:18|2025-09-13T01:27:18|2025-09-13T02:28:24|01:01:06|03:53:00|14629536K|yak-hpc01
418251|vpipe_S062954|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T01:51:27|2025-09-13T02:51:58|01:00:31|03:05:48||yak-hpc01
418251.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T01:51:27|2025-09-13T01:51:27|2025-09-13T02:51:58|01:00:31|03:05:48|11776920K|yak-hpc01
418252|vpipe_S062955|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T02:09:47|2025-09-13T03:21:22|01:11:35|04:09:30||yak-hpc01
418252.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T02:09:47|2025-09-13T02:09:47|2025-09-13T03:21:22|01:11:35|04:09:30|8689370K|yak-hpc01
418253|vpipe_S062956|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T02:15:45|2025-09-13T03:17:28|01:01:43|04:21:47||yak-hpc01
418253.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T02:15:45|2025-09-13T02:15:45|2025-09-13T03:17:28|01:01:43|04:21:47|9112254K|yak-hpc01
418254|vpipe_S062957|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T02:28:35|2025-09-13T03:31:32|01:02:57|03:12:12||yak-hpc01
418254.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T02:28:35|2025-09-13T02:28:35|2025-09-13T03:31:32|01:02:57|03:12:12|8817508K|yak-hpc01
418255|vpipe_S062958|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T02:52:13|2025-09-13T04:08:27|01:16:14|04:46:14||yak-hpc01
418255.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T02:52:13|2025-09-13T02:52:13|2025-09-13T04:08:27|01:16:14|04:46:14|10225341K|yak-hpc01
418256|vpipe_S062959|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T03:17:47|2025-09-13T04:16:04|00:58:17|03:07:09||yak-hpc01
418256.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T03:17:47|2025-09-13T03:17:47|2025-09-13T04:16:04|00:58:17|03:07:09|8269612K|yak-hpc01
418257|vpipe_S062960|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T03:21:37|2025-09-13T03:53:17|00:31:40|01:52:07||yak-hpc01
418257.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T03:21:37|2025-09-13T03:21:37|2025-09-13T03:53:17|00:31:40|01:52:07|11549108K|yak-hpc01
418258|vpipe_S062961|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T03:31:36|2025-09-13T04:26:34|00:54:58|03:08:06||yak-hpc01
418258.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T03:31:36|2025-09-13T03:31:36|2025-09-13T04:26:34|00:54:58|03:08:06|8035629K|yak-hpc01
418259|vpipe_S062962|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T03:53:25|2025-09-13T04:53:02|00:59:37|03:11:21||yak-hpc01
418259.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T03:53:25|2025-09-13T03:53:25|2025-09-13T04:53:02|00:59:37|03:11:21|5155447K|yak-hpc01
418260|vpipe_S062963|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T04:08:39|2025-09-13T05:12:06|01:03:27|03:30:25||yak-hpc01
418260.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T04:08:39|2025-09-13T04:08:39|2025-09-13T05:12:06|01:03:27|03:30:25|3670016K|yak-hpc01
418261|vpipe_S062964|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T04:16:09|2025-09-13T05:56:51|01:40:42|04:47:06||yak-hpc01
418261.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T04:16:09|2025-09-13T04:16:09|2025-09-13T05:56:51|01:40:42|04:47:06|12020411K|yak-hpc01
418262|vpipe_S062965|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T04:26:52|2025-09-13T05:32:00|01:05:08|03:25:38||yak-hpc01
418262.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T04:26:52|2025-09-13T04:26:52|2025-09-13T05:32:00|01:05:08|03:25:38|8740210K|yak-hpc01
418263|vpipe_S062966|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T04:53:16|2025-09-13T05:58:16|01:05:00|03:37:22||yak-hpc01
418263.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T04:53:16|2025-09-13T04:53:16|2025-09-13T05:58:16|01:05:00|03:37:22|10278933K|yak-hpc01
418264|vpipe_S062967|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T05:12:12|2025-09-13T06:01:01|00:48:49|02:43:58||yak-hpc01
418264.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T05:12:12|2025-09-13T05:12:12|2025-09-13T06:01:01|00:48:49|02:43:58|10243682K|yak-hpc01
418265|vpipe_S062968|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T05:32:07|2025-09-13T06:36:50|01:04:43|03:45:44||yak-hpc01
418265.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T05:32:07|2025-09-13T05:32:07|2025-09-13T06:36:50|01:04:43|03:45:44|11320443K|yak-hpc01
418266|vpipe_S062969|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T05:56:52|2025-09-13T07:14:30|01:17:38|03:34:20||yak-hpc01
418266.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T05:56:52|2025-09-13T05:56:52|2025-09-13T07:14:30|01:17:38|03:34:20|9619511K|yak-hpc01
418267|vpipe_S062970|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T05:58:20|2025-09-13T07:05:32|01:07:12|04:28:53||yak-hpc01
418267.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T05:58:20|2025-09-13T05:58:20|2025-09-13T07:05:32|01:07:12|04:28:53|8764397K|yak-hpc01
418268|vpipe_S062971|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T06:01:13|2025-09-13T07:09:33|01:08:20|03:59:38||yak-hpc01
418268.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T06:01:13|2025-09-13T06:01:13|2025-09-13T07:09:33|01:08:20|03:59:38|13775385K|yak-hpc01
418269|vpipe_S062972|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T06:36:55|2025-09-13T08:57:11|02:20:16|07:15:06||yak-hpc01
418269.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T06:36:55|2025-09-13T06:36:55|2025-09-13T08:57:11|02:20:16|07:15:06|12523782K|yak-hpc01
418270|vpipe_S062973|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T07:05:45|2025-09-13T08:16:20|01:10:35|04:19:56||yak-hpc01
418270.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T07:05:45|2025-09-13T07:05:45|2025-09-13T08:16:20|01:10:35|04:19:56|13416527K|yak-hpc01
418271|vpipe_S062633|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T07:09:37|2025-09-13T08:25:49|01:16:12|04:30:37||yak-hpc01
418271.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T07:09:37|2025-09-13T07:09:37|2025-09-13T08:25:49|01:16:12|04:30:37|18020627K|yak-hpc01
418272|vpipe_S062634|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T07:14:35|2025-09-13T07:56:23|00:41:48|02:56:02||yak-hpc01
418272.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T07:14:35|2025-09-13T07:14:35|2025-09-13T07:56:23|00:41:48|02:56:02|5175639K|yak-hpc01
418273|vpipe_S062635|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T07:56:35|2025-09-13T08:36:17|00:39:42|02:40:43||yak-hpc01
418273.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T07:56:35|2025-09-13T07:56:35|2025-09-13T08:36:17|00:39:42|02:40:43|7942515K|yak-hpc01
418274|vpipe_S062636|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T08:16:35|2025-09-13T08:55:22|00:38:47|02:36:00||yak-hpc01
418274.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T08:16:35|2025-09-13T08:16:35|2025-09-13T08:55:22|00:38:47|02:36:00|7262317K|yak-hpc01
418275|vpipe_S062637|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T08:25:57|2025-09-13T09:25:48|00:59:51|02:55:40||yak-hpc01
418275.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T08:25:57|2025-09-13T08:25:57|2025-09-13T09:25:48|00:59:51|02:55:40|9544722K|yak-hpc01
418276|vpipe_S062638|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T08:36:24|2025-09-13T09:32:15|00:55:51|03:04:34||yak-hpc01
418276.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T08:36:24|2025-09-13T08:36:24|2025-09-13T09:32:15|00:55:51|03:04:34|6305521K|yak-hpc01
418277|vpipe_S062639|hts|bioinf|COMPLETED|0:0|8|60G|2025-09-12T15:12:00|2025-09-13T08:55:24|2025-09-13T09:41:20|00:45:56|02:53:01||yak-hpc01
418277.batch|batch||bioinf|COMPLETED|0:0|8||2025-09-13T08:55:24|2025-09-13T08:55:24|2025-09-13T09:41:20|00:45:56|02:53:01|8164016K|yak-hpc01

… (the rest is in the original file)
```

## sequencing\_runs.csv

[Open the file](inputs/sequencing_runs.csv) · CSV table, 4 KB

| run\_id | lib\_plates | libraries | run\_start | run\_end | jobs\_submitted | batch\_ready\_for\_review |
|---|---|---|---|---|---|---|
| RN25-037 | 3 | 239 | 2025-07-09 16:30 | 2025-07-11 11:46 | 2025-07-11 15:09 | 2025-07-14 05:19 |
| RN25-038 | 3 | 230 | 2025-07-16 16:29 | 2025-07-18 12:18 | 2025-07-18 15:20 | 2025-07-21 14:02 |
| RN25-039 | 2 | 182 | 2025-07-21 16:30 | 2025-07-23 11:57 | 2025-07-23 15:16 | 2025-07-25 17:26 |
| RN25-040 | 3 | 279 | 2025-07-25 16:36 | 2025-07-27 11:38 | 2025-07-27 15:04 | 2025-07-31 00:06 |
| RN25-041 | 3 | 288 | 2025-08-01 16:46 | 2025-08-03 12:38 | 2025-08-03 16:07 | 2025-08-07 02:18 |
| RN25-042 | 2 | 145 | 2025-08-06 16:36 | 2025-08-08 11:39 | 2025-08-08 15:13 | 2025-08-10 06:57 |
| RN25-043 | 2 | 151 | 2025-08-11 16:46 | 2025-08-13 12:18 | 2025-08-13 15:30 | 2025-08-15 10:09 |
| RN25-044 | 2 | 157 | 2025-08-15 16:02 | 2025-08-17 11:05 | 2025-08-17 14:32 | 2025-08-19 11:29 |
| RN25-045 | 3 | 266 | 2025-08-22 16:47 | 2025-08-24 11:57 | 2025-08-24 15:13 | 2025-08-27 21:10 |
| RN25-046 | 3 | 234 | 2025-08-27 16:04 | 2025-08-29 11:33 | 2025-08-29 15:10 | 2025-09-01 04:58 |
| RN25-047 | 3 | 242 | 2025-09-03 16:36 | 2025-09-05 11:48 | 2025-09-05 15:01 | 2025-09-08 08:10 |
| RN25-048 | 3 | 288 | 2025-09-05 16:04 | 2025-09-07 11:46 | 2025-09-07 15:18 | 2025-09-11 11:27 |
| RN25-049 | 3 | 285 | 2025-09-10 16:38 | 2025-09-12 11:43 | 2025-09-12 15:12 | 2025-09-15 19:13 |
| RN25-050 | 3 | 288 | 2025-09-15 16:45 | 2025-09-17 12:37 | 2025-09-17 16:10 | 2025-09-20 21:58 |
| RN25-051 | 3 | 288 | 2025-09-17 16:07 | 2025-09-19 11:41 | 2025-09-19 14:56 | 2025-09-24 06:34 |
| RN25-052 | 3 | 288 | 2025-09-22 16:02 | 2025-09-24 11:54 | 2025-09-24 15:03 | 2025-09-27 22:40 |
| RN25-053 | 3 | 280 | 2025-09-26 16:27 | 2025-09-28 12:12 | 2025-09-28 15:21 | 2025-10-01 20:47 |
| RN25-054 | 3 | 288 | 2025-10-01 16:31 | 2025-10-03 11:46 | 2025-10-03 15:22 | 2025-10-06 22:22 |
| RN25-055 | 3 | 288 | 2025-10-03 16:32 | 2025-10-05 11:40 | 2025-10-05 15:14 | 2025-10-10 07:30 |
| RN25-056 | 2 | 192 | 2025-10-06 16:21 | 2025-10-08 12:10 | 2025-10-08 15:30 | 2025-10-12 15:10 |
| RN25-057 | 3 | 288 | 2025-10-08 16:16 | 2025-10-10 12:18 | 2025-10-10 15:32 | 2025-10-16 02:36 |
| RN25-058 | 3 | 288 | 2025-10-13 16:09 | 2025-10-15 12:13 | 2025-10-15 15:13 | 2025-10-19 13:17 |
| RN25-059 | 3 | 288 | 2025-10-15 16:47 | 2025-10-17 12:34 | 2025-10-17 15:43 | 2025-10-22 19:58 |
| RN25-060 | 3 | 288 | 2025-10-17 16:44 | 2025-10-19 12:02 | 2025-10-19 15:02 | 2025-10-26 05:32 |
| RN25-061 | 3 | 288 | 2025-10-22 16:13 | 2025-10-24 12:09 | 2025-10-24 15:27 | 2025-10-29 13:31 |
| RN25-062 | 3 | 288 | 2025-10-29 16:06 | 2025-10-31 11:14 | 2025-10-31 14:30 | 2025-11-03 23:08 |
| RN25-063 | 3 | 288 | 2025-10-31 16:39 | 2025-11-02 12:44 | 2025-11-02 15:45 | 2025-11-07 10:33 |
| RN25-064 | 2 | 180 | 2025-11-05 16:16 | 2025-11-07 11:50 | 2025-11-07 15:21 | 2025-11-09 15:28 |
| RN25-065 | 2 | 135 | 2025-11-10 16:22 | 2025-11-12 11:55 | 2025-11-12 14:56 | 2025-11-14 04:38 |
| RN25-066 | 3 | 215 | 2025-11-14 16:07 | 2025-11-16 12:04 | 2025-11-16 15:06 | 2025-11-19 04:27 |
| RN25-067 | 3 | 245 | 2025-11-21 16:15 | 2025-11-23 12:02 | 2025-11-23 15:32 | 2025-11-26 10:09 |
| RN25-068 | 2 | 140 | 2025-11-26 16:11 | 2025-11-28 12:13 | 2025-11-28 15:50 | 2025-11-30 10:24 |
| RN25-069 | 2 | 143 | 2025-12-03 16:48 | 2025-12-05 12:32 | 2025-12-05 15:36 | 2025-12-07 13:07 |
| RN25-070 | 2 | 165 | 2025-12-08 16:15 | 2025-12-10 12:04 | 2025-12-10 15:33 | 2025-12-12 14:21 |
| RN25-071 | 2 | 155 | 2025-12-12 16:29 | 2025-12-14 12:07 | 2025-12-14 15:23 | 2025-12-16 16:10 |
| RN25-072 | 2 | 167 | 2025-12-17 16:43 | 2025-12-19 12:22 | 2025-12-19 15:41 | 2025-12-21 17:12 |
| RN25-073 | 2 | 177 | 2025-12-26 16:00 | 2025-12-28 11:28 | 2025-12-28 15:01 | 2025-12-30 17:57 |
| RN25-074 | 2 | 156 | 2025-12-31 16:37 | 2026-01-02 11:37 | 2026-01-02 14:41 | 2026-01-04 11:28 |
| RN26-001 | 2 | 179 | 2026-01-07 16:07 | 2026-01-09 11:25 | 2026-01-09 14:31 | 2026-01-11 19:01 |
| RN26-002 | 1 | 79 | 2026-01-12 16:01 | 2026-01-14 12:01 | 2026-01-14 15:27 | 2026-01-15 13:27 |
| RN26-003 | 3 | 256 | 2026-01-16 16:33 | 2026-01-18 11:33 | 2026-01-18 15:04 | 2026-01-21 16:29 |
| RN26-004 | 2 | 107 | 2026-01-21 16:32 | 2026-01-23 12:30 | 2026-01-23 15:35 | 2026-01-24 23:54 |
| RN26-005 | 3 | 246 | 2026-01-28 16:29 | 2026-01-30 11:37 | 2026-01-30 14:37 | 2026-02-02 16:24 |
| RN26-006 | 3 | 250 | 2026-02-04 16:22 | 2026-02-06 11:39 | 2026-02-06 15:07 | 2026-02-09 12:41 |
| RN26-007 | 2 | 143 | 2026-02-09 16:03 | 2026-02-11 12:08 | 2026-02-11 15:11 | 2026-02-13 08:36 |
| RN26-008 | 2 | 165 | 2026-02-13 16:00 | 2026-02-15 12:05 | 2026-02-15 15:42 | 2026-02-17 14:35 |
| RN26-009 | 2 | 154 | 2026-02-18 16:45 | 2026-02-20 12:32 | 2026-02-20 15:47 | 2026-02-22 14:03 |
| RN26-010 | 2 | 119 | 2026-02-23 16:10 | 2026-02-25 11:49 | 2026-02-25 15:19 | 2026-02-27 04:23 |
| RN26-011 | 3 | 250 | 2026-02-27 16:47 | 2026-03-01 11:57 | 2026-03-01 15:06 | 2026-03-04 18:47 |
| RN26-012 | 2 | 176 | 2026-03-04 16:45 | 2026-03-06 12:49 | 2026-03-06 16:00 | 2026-03-08 14:29 |
| RN26-013 | 3 | 210 | 2026-03-11 16:46 | 2026-03-13 12:14 | 2026-03-13 15:25 | 2026-03-16 02:05 |
| RN26-014 | 2 | 103 | 2026-03-16 16:29 | 2026-03-18 11:52 | 2026-03-18 15:10 | 2026-03-19 18:38 |
| RN26-015 | 1 | 38 | 2026-03-20 16:42 | 2026-03-22 11:58 | 2026-03-22 15:13 | 2026-03-23 01:21 |
| RN26-016 | 2 | 81 | 2026-03-25 16:07 | 2026-03-27 11:47 | 2026-03-27 15:15 | 2026-03-28 14:10 |

## yak-hpc01\_slurm\_and\_vpipe\_script.txt

[Open the file](inputs/yak-hpc01_slurm_and_vpipe_script.txt) · text, 2 KB

```
# Copied from yak-hpc01 for the CR-26-01 file, T. McDonald, 2026-04-02
# ---- /etc/slurm/slurm.conf (extract) ----
ClusterName=yakima
SelectType=select/cons_tres
SelectTypeParameters=CR_Core_Memory
SchedulerType=sched/backfill
DefMemPerCPU=4000
JobRequeue=1
TaskPlugin=task/cgroup,task/affinity
NodeName=yak-hpc01 Sockets=2 CoresPerSocket=32 ThreadsPerCore=1 CPUs=64 RealMemory=250000 TmpDisk=7000000 State=UNKNOWN
PartitionName=hts Nodes=yak-hpc01 Default=YES MaxTime=2-00:00:00 OverSubscribe=NO State=UP
PartitionName=geno Nodes=yak-hpc02 MaxTime=7-00:00:00 State=UP   # genotyping group, separate budget

# ---- /etc/slurm/cgroup.conf ----
ConstrainCores=yes
ConstrainRAMSpace=yes

# ---- /opt/vpipe/4.2/run_vpipe.sbatch ----
#!/bin/bash
#SBATCH --partition=hts
#SBATCH --account=bioinf
#SBATCH --cpus-per-task=8
#SBATCH --mem=60G          # was 24G. Raised 2023-05-11 TB, grape assembly OOM
#SBATCH --time=06:00:00
#SBATCH --output=/data/hts/logs/%x_%j.out
set -euo pipefail
SAMPLE=$1; RUN=$2
SCR=/scratch/$SLURM_JOB_ID; mkdir -p $SCR; trap "rm -rf $SCR" EXIT
module load vpipe/4.2
fastp       -w $SLURM_CPUS_PER_TASK -i /data/hts/$RUN/${SAMPLE}_R1.fastq.gz -I /data/hts/$RUN/${SAMPLE}_R2.fastq.gz -o $SCR/r1.fq.gz -O $SCR/r2.fq.gz
bowtie2     -p $SLURM_CPUS_PER_TASK -x $VPIPE_REF/hosts_2025a -1 $SCR/r1.fq.gz -2 $SCR/r2.fq.gz --un-conc-gz $SCR/nh_%.fq.gz -S /dev/null
spades.py   --rnaviral -t $SLURM_CPUS_PER_TASK -m 56 -1 $SCR/nh_1.fq.gz -2 $SCR/nh_2.fq.gz -o $SCR/asm
blastn      -num_threads $SLURM_CPUS_PER_TASK -db $VPIPE_REF/virus_curated_v11 -query $SCR/asm/scaffolds.fasta -outfmt 6 -out $SCR/blast.tsv
vpipe-count --reads $SCR/nh_1.fq.gz $SCR/nh_2.fq.gz --hits $SCR/blast.tsv --out /data/hts/$RUN/results/$SAMPLE.json
```
