# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Acceptance\_log\_export\_2026-04-17.csv

[Open the file](inputs/Acceptance_log_export_2026-04-17.csv) · CSV table, 3 KB

| Log No | Decision Date | Item ID | Item | Rev | Decision | Approver | Comments |
|---|---|---|---|---|---|---|---|
| ACC-001 | 9/12/2025 | GOV-01 | Project charter approved |   | Signed off | Denise Bennett |   |
| ACC-002 | 10/14/2025 | GOV-02 | Aldine agreement and SOW executed |   | Signed off | Denise Bennett | Countersigned copy received 10/14 |
| ACC-003 | 10/31/2025 | D-01 | Project management plan | A | Accepted | Sanjay Bowman |   |
| ACC-004 | 11/14/2025 | D-03 | Interface inventory and architecture | A | Accepted | Logan Hansen |   |
| ACC-005 | 12/10/2025 | D-02 | Solution design document | A | Returned | Glenda Johnson | Cross-dock flow for same-day southbound loads missing; reason codes incomplete |
| ACC-006 | 12/17/2025 | D-02 | Solution design document | B | Accepted | Glenda Johnson |   |
| ACC-007 | 12/19/2025 | GOV-03 | Gate 1: solution design approved |   | Signed off | Denise Bennett |   |
| ACC-008 | 1/16/2026 | C-02 | Data mapping workbook | 1 | Accepted | Logan Hansen |   |
| ACC-009 | 1/23/2026 | D-04 | Interface specification: ERP orders and ASN | A | Accepted | Logan Hansen |   |
| ACC-010 | 1/30/2026 | C-01 | Test strategy | 1 | Accepted | Sanjay Bowman |   |
| ACC-011 | 2/3/2026 | D-05 | Interface specification: carrier EDI | A | Returned | Logan Hansen | 945 short-ship quantities not mapped |
| ACC-012 | 2/11/2026 | D-05 | Interface specification: carrier EDI | B | Accepted | Logan Hansen |   |
| ACC-013 | 2/18/2026 | C-03 | Change impact assessment | 1 | Accepted | Glenda Johnson |   |
| ACC-014 | 2/20/2026 | D-12 | Data migration load templates | A | Accepted | Samantha Cruz |   |
| ACC-015 | 3/20/2026 | D-07 | Configuration workbook: inbound and putaway | A | Accepted with comments | Glenda Johnson | Dock door labels to follow site numbering; fix in next export |
| ACC-016 | 3/24/2026 | D-13 | SIT script pack | A | Accepted | Rebecca Li |   |
| ACC-017 | 3/26/2026 | D-11 | Role and security matrix | A | Accepted | Edward Novak |   |
| ACC-018 | 4/1/2026 | GOV-04 | Gate 2: build ready for SIT |   | Signed off | Denise Bennett | Passed with conditions: D-08 to D-10 still open; customs scripts held to SIT cycle 2 |
| ACC-019 | 4/2/2026 | D-06 | Interface specification: customs entry (entry summary, pedimento) | A | Returned | Logan Hansen | Pedimento key table absent; no reject handling |
| ACC-020 | 4/2/2026 | D-08 | Configuration workbook: outbound and wave planning | A | Returned | Glenda Johnson | Carrier cutoff times wrong for night wave; LTL consolidation rule missing |
| ACC-021 | 4/13/2026 | C-06 | Go-live communications plan | 1 | Accepted | Glenda Johnson |   |
| ACC-022 | 4/14/2026 | D-06 | Interface specification: customs entry (entry summary, pedimento) | B | Returned | Logan Hansen | Pedimento key table still missing IN and V1; reject codes have no retry rule. See marked-up copy |
| ACC-023 | 4/15/2026 | D-08 | Configuration workbook: outbound and wave planning | B | Accepted | Glenda Johnson |   |
| ACC-024 | 4/16/2026 | C-08 | Disaster recovery test plan | 1 | Accepted | Sanjay Bowman |   |
| ACC-025 | 4/17/2026 | D-10 | Configuration workbook: labels and documents | A | Returned | Scott Rios | SSCC barcode will not scan from 4x6 stock; bonded label has no entry number field |

## Aldine\_SOW1\_Exhibit\_B.pdf

[Open the file](inputs/Aldine_SOW1_Exhibit_B.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
CLG-IT-2025-118  SOW 1  Exhibit B
Page 1
STATEMENT OF WORK No. 1
EXHIBIT B: DELIVERABLES, ACCEPTANCE AND PAYMENT
Between Chamizal Logistics Group, El Paso, Texas ("Client") and Aldine Supply Chain Software, Inc., Irving, Texas
("Aldine"), under Master Agreement CLG-IT-2025-118 dated October 10, 2025. Capitalized terms have the meanings
given in the Master Agreement.
B.1 Deliverables
Ref
Deliverable
Submission due
Principal acceptance criteria
B-01
Project management plan
10/24/2025
Covers scope, schedule, roles, change
procedure
B-02
Solution design document
12/8/2025
Covers every process in Appendix A
B-03
Interface inventory and architecture
11/7/2025
Lists all inbound and outbound interfaces
B-04
Interface specification: ERP orders and ASN
1/16/2026
Field-level mapping, error handling
B-05
Interface specification: carrier EDI
1/30/2026
Field-level mapping for 204, 856, 945
B-06
Interface specification: customs entry (entry summary,
pedimento)
3/30/2026
Field-level mapping, pedimento key table,
reject handling
B-07
Configuration workbook: inbound and putaway
3/13/2026
Matches approved design; exported from test
tenant
B-08
Configuration workbook: outbound and wave planning
3/26/2026
Matches approved design; exported from test
tenant
B-09
Configuration workbook: bonded and FTZ inventory
4/2/2026
Lot and entry traceability shown end to end
B-10
Configuration workbook: labels and documents
4/10/2026
Scannable samples of each label and form
B-11
Role and security matrix
3/20/2026
Every role mapped to a job title
B-12
Data migration load templates
2/13/2026
Loads without error on sample file
B-13
SIT script pack
3/17/2026
One script per design process
B-14
SIT cycle 1 summary report
4/10/2026
Results by script; open defects by severity
B-15
SIT cycle 2 summary report
5/11/2026
No Severity 1 open; 5 or fewer Severity 2
B-16
Performance test report
5/13/2026
Peak hour volume at 2 seconds or less
B-17
UAT script pack
4/24/2026
Scripts traceable to design processes
B-18
Key-user training pack
4/17/2026
English and Spanish
B-19
End-user training materials, English and Spanish
5/22/2026
English and Spanish, by job title
B-20
Cutover runbook, Pellicano
6/9/2026
Timed task list with rollback point
B-21
Operations and support guide
6/23/2026
Covers monitoring, restart, escalation
B-22
Cutover runbook, Santa Teresa
8/3/2026
Timed task list with rollback point
B-23
Hypercare report, Pellicano
7/31/2026
Incident counts, open items, sign-off page
B-24
Hypercare report, Santa Teresa
9/4/2026
Incident counts, open items, sign-off page
B-25
Closeout and final acceptance package
9/18/2026
All prior deliverables in final form
B.2 Acceptance
B.2.1 A deliverable is received on the date of the Aldine transmittal. "Business day" means a working day on the project
calendar. Periods are counted from the first business day after receipt or notice.
B.2.2 Client will accept the deliverable or return it with written comments within five (5) business days of receipt.
B.2.3 Aldine will correct and resubmit a returned deliverable within five (5) business days of the return.
B.2.4 Client will decide on a resubmitted deliverable within three (3) business days of receipt.

--- page 2 of 2 ---
CLG-IT-2025-118  SOW 1  Exhibit B
Page 2
B.2.5 A deliverable on which Client has given no written decision within ten (10) business days of receipt is deemed
accepted.
B.2.6 If the same deliverable is returned a second time, either party may refer it to the Client IT PMO Director and the
Aldine Vice President of Services, who will agree on a correction plan within three (3) business days of the referral.
B.2.7 Acceptance with comments is acceptance. Aldine will address the comments in the next scheduled release of the
deliverable.
B.3 Payment milestones
Fixed fee: $1,480,000. Aldine may invoice each amount on or after the date on which every part of its trigger has been met.
No.
Trigger
Share
Amount
1
Agreement executed by both parties
15%
$222,000
2
Acceptance of B-01, B-02, B-03, B-04 and B-05
20%
$296,000
3
Acceptance of B-07, B-08, B-09, B-10 and B-11
20%
$296,000
4
Gate 3 (SIT exit) signed by Client
15%
$222,000
5
Pellicano go-live
15%
$222,000
6
Acceptance of B-25
15%
$222,000
B.3.1 Deemed acceptance under B.2.5 satisfies a payment trigger.
B.3.2 Invoices are payable net 45 days from receipt of a correct invoice.
```

## Aldine\_transmittal\_log\_2026-04-17.csv

[Open the file](inputs/Aldine_transmittal_log_2026-04-17.csv) · CSV table, 2 KB

| Transmittal | SOW Ref | Document | Rev | Status | Date | To | Remarks |
|---|---|---|---|---|---|---|---|
| ALD-CLG-001 | B-01 | Project management plan | A | Sent | 24-Oct-2025 | Sanjay Bowman |   |
| ALD-CLG-002 | B-03 | Interface inventory and architecture | A | Sent | 07-Nov-2025 | Logan Hansen |   |
| ALD-CLG-003 | B-02 | Solution design document | A | Sent | 05-Dec-2025 | Glenda Johnson |   |
| ALD-CLG-004 | B-02 | Solution design document | B | Sent | 15-Dec-2025 | Glenda Johnson | Adds southbound cross-dock flow, reason codes |
| ALD-CLG-005 | B-04 | Interface specification: ERP orders and ASN | A | Sent | 16-Jan-2026 | Logan Hansen |   |
| ALD-CLG-006 | B-05 | Interface specification: carrier EDI | A | Sent | 28-Jan-2026 | Logan Hansen |   |
| ALD-CLG-007 | B-05 | Interface specification: carrier EDI | B | Sent | 09-Feb-2026 | Logan Hansen | 945 short-ship mapping added |
| ALD-CLG-008 | B-12 | Data migration load templates | A | Sent | 13-Feb-2026 | Samantha Cruz |   |
| ALD-CLG-009 | B-07 | Configuration workbook: inbound and putaway | A | Sent | 13-Mar-2026 | Glenda Johnson |   |
| ALD-CLG-010 | B-13 | SIT script pack | A | Sent | 17-Mar-2026 | Rebecca Li |   |
| ALD-CLG-011 | B-11 | Role and security matrix | A | Sent | 20-Mar-2026 | Edward Novak |   |
| ALD-CLG-012 | B-08 | Configuration workbook: outbound and wave planning | A | Sent | 26-Mar-2026 | Glenda Johnson |   |
| ALD-CLG-013 | B-06 | Interface specification: customs entry (entry summary, pedimento) | A | Sent | 27-Mar-2026 | Logan Hansen |   |
| ALD-CLG-014 | B-09 | Configuration workbook: bonded and FTZ inventory | A | Sent | 08-Apr-2026 | Glenda Johnson |   |
| ALD-CLG-015 | B-06 | Interface specification: customs entry (entry summary, pedimento) | B | Sent | 09-Apr-2026 | Logan Hansen | Adds pedimento key table and reject handling |
| ALD-CLG-016 | B-08 | Configuration workbook: outbound and wave planning | B | Sent | 10-Apr-2026 | Glenda Johnson | Night wave cutoffs corrected, LTL rule added |
| ALD-CLG-017 | B-10 | Configuration workbook: labels and documents | A | Sent | 13-Apr-2026 | Scott Rios |   |
| ALD-CLG-018 | B-18 | Key-user training pack | A | Sent | 15-Apr-2026 | Scott Rios | English set; Spanish slides in same file |
| ALD-CLG-019 | B-14 | SIT cycle 1 summary report | A | Sent | 17-Apr-2026 | Rebecca Li | 412 of 412 scripts run; defect list in appendix B |
|   | B-06 | Interface specification: customs entry (entry summary, pedimento) | C | Planned | 21-Apr-2026 | Logan Hansen | Resubmission, comments of 4/14 |
|   | B-17 | UAT script pack | A | Planned | 29-Apr-2026 | Glenda Johnson | Moved from 24-Apr, author on SIT defect fixes |
|   | B-19 | End-user training materials, English and Spanish | A | Planned | 22-May-2026 | Scott Rios |   |
|   | B-10 | Configuration workbook: labels and documents | B | Planned |   | Scott Rios | Comments received 4/17 pm, date to be confirmed |

## PMO-STD-07\_Milestone\_and\_Deliverable\_Tracking.docx

[Open the file](inputs/PMO-STD-07_Milestone_and_Deliverable_Tracking.docx) · Word document, 39 KB

Applies to every project over \$250,000 or with an outside vendor. One tracker per project, issued weekly with a Friday status date (Thursday if Friday is a holiday).

#### 1. Weekly issue

- Save the last issue under the new status date. Copy Current forecast into Last forecast before changing anything.

- Enter what happened up to and including the status date. Anything later waits for the next issue.

- Baseline dates are never edited in the weekly issue. They change only through an approved change request.

- Refresh the Look-ahead tab and add to the Date change log. Earlier log entries stay as they are.

#### 2. What counts as complete

- Tier 1 milestones (gates, go-lives, closeout): signed off in the acceptance log.

- Deliverables: a decision of Accepted or Accepted with comments in the acceptance log. Submitted is not complete.

- Tier 2 milestones: the owner confirms in writing that the whole of it is done and gives the date. A milestone that closes on a deliverable closes on the day that deliverable is accepted.

- For a complete item, Actual and Current forecast both show the actual date. Put the log number or the post date under Evidence.

#### 3. Forecast dates

All offsets are working days on the project calendar (Calendar tab), counted from the day after the predecessor. "D-06+3" means three working days after D-06 is accepted; "+0" means the same day.

- Open milestone: the owner's latest date, or the latest date its predecessors allow, whichever is later. If the owner gave no new date, last week's forecast stands in for the owner's date.

- A forecast moves earlier only when the owner says so, or when a deliverable arrives early and its review clock starts.

- Go-live milestones land on a go-live Monday from the approved cutover windows: the first one on or after the date the predecessors allow.

- Driven by: name the predecessor that sets the date. If no predecessor does, enter "Owner date".

- No open item may carry a forecast on or before the status date.

#### 4. Deliverable clock

Aldine's terms are in SOW Exhibit B. Internal deliverables use the same periods, without deemed acceptance.

| **Where it stands**            | **Current forecast acceptance**                                                                                                                                                                          |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Not submitted                  | Producer's submission date plus 5. Where the submission is tied to a milestone, use the later of the producer's date and the tied date. With no new producer's date, last week's submission date stands. |
| Under review, first submission | Submitted date plus 5, or the date the approver has given if that is later                                                                                                                               |
| Returned                       | Producer's resubmission date plus 3. If the producer has not given a date, assume 5 after the return.                                                                                                    |
| Under review, resubmission     | Resubmitted date plus 3, or the date the approver has given if that is later                                                                                                                             |

#### 5. Status and RAG

Milestone status is Complete, Late (baseline date is on or before the status date and it is not complete) or Open. Deliverable status is Not submitted, Under review, Returned or Accepted. RAG comes from the variance between Current forecast and Baseline.

| **RAG** | **Rule**                                    |
|---------|---------------------------------------------|
| C       | Complete                                    |
| G       | Up to 2 working days late, on time or early |
| A       | 3 to 10 working days late                   |
| R       | 11 or more working days late                |

#### 6. Look-ahead

Late items first: every milestone or deliverable whose baseline date is on or before the status date and that is not complete. Then everything forecast in the next 15 working days. Sort each part by date. A deliverable gets one line for its submission or resubmission and one for its decision. Use the Note column for what the team needs to know or do.

#### 7. Date change log

One line for each of these, with the cause:

- a Tier 1 milestone whose forecast moved at all;

- any other item that moved 3 working days or more, in either direction, because of something that happened to that item (returned, sent late, finished early, new date from the owner, producer or approver).

Items that moved only because a predecessor moved do not get a line. Driven by covers them.

#### 8. Telling the PMO director

Any Tier 1 milestone that turned Red or moved more than 5 working days since the last issue is named in the message that goes with the tracker, with the item driving it.

## WMS\_Core\_Team\_channel\_Apr13-17.txt

[Open the file](inputs/WMS_Core_Team_channel_Apr13-17.txt) · text, 3 KB

```
WMS Core Team  |  channel export  |  4/13/2026 - 4/17/2026
Times are Mountain

[Mon 4/13 9:42 AM] Glenda Johnson
Comms plan is approved, it's in the log. Scott, go ahead and book the dock meetings.

[Tue 4/14 2:15 PM] Logan Hansen
Customs spec rev B went back to Aldine today. Pedimento key table still doesn't have IN or V1, and there's no retry rule on the reject codes. My team can't finish the customs interface without both.

[Tue 4/14 3:02 PM] Brittany Graham (Guest)
Got the markup. Rev C will be with you on Tuesday 4/21.

[Wed 4/15 4:50 PM] Edward Novak
Pellicano wireless is done. Last of the 64 APs went up last night and the heat map came back clean today, so call it complete 4/15.

[Thu 4/16 10:20 AM] Scott Rios
Weekly update, training and readiness:
- Key-user training pack came in yesterday, two days early. I'm reading it now.
- Key-user classes: I got the Pellicano training room a day sooner than planned, so the last session is Friday 5/8 instead of Monday 5/11.
- Key-user names: 19 of 22. Pellicano is full at 14, Santa Teresa has 5 of 8.

[Thu 4/16 4:31 PM] Samantha Cruz
Data migration:
- Mock load 2 finished today. 98.7% of records loaded on the first pass, rejects are all known location codes. Complete as of 4/16.
- Pellicano cleanse is at 29,400 of 48,200 records and we've been averaging about 1,050 a working day. I'm getting two temps next week, which should put us at about 1,150. That makes it 5/13, not 5/8.
- Santa Teresa cleanse hasn't started, nothing new there.

[Fri 4/17 9:05 AM] Edward Novak
Infrastructure:
- Handhelds: 214 of the 220 came in yesterday. The other 6 ship separately, supplier has them arriving 4/29. We stage and enroll them as one batch once we have all of them.
- Santa Teresa fiber: the carrier sent a firm install date of 7/22. They need a county right-of-way permit first. I have no way to pull that in.
- DR test plan was approved yesterday. Failover test stays on 5/22.
- Support model and RACI went to Glenda yesterday, 4/16.

[Fri 4/17 11:18 AM] Rebecca Li
Testing:
- SIT cycle 1 execution wrapped up yesterday, 412 of 412 scripts run, 396 passed.
- Aldine's summary report landed this morning. I'll use the full five days on it because I want to walk the open defects one by one. Cycle 1 closes when I accept it.
- Cycle 2 length hasn't changed. It can't start the customs scripts, so it's waiting on Logan's deployment.

[Fri 4/17 1:40 PM] Glenda Johnson
Bonded/FTZ workbook: I haven't finished it. I was at the Santa Teresa audit all week. You'll have my decision Tuesday 4/21.

[Fri 4/17 2:26 PM] Logan Hansen
Integration: no change to my durations. Three days to finish and unit test customs once the spec is accepted, then three to deploy. Monitoring stays at 5/29.

[Fri 4/17 3:12 PM] Scott Rios
Labels workbook is going back to Aldine. SSCC barcode won't scan off our 4x6 stock and the bonded label has nowhere to put the entry number. Comments are in the log.

[Fri 4/17 3:35 PM] Brittany Graham (Guest)
Thanks Scott, I'll get you a date once the team has looked at it. Also a heads up that outbound is accepted now, so our finance group plans to send the payment milestone 3 invoice on Monday 4/20.

[Fri 4/17 4:22 PM] Glenda Johnson
Santa Teresa gave me the last three key users. That's all 22, the list is in Scott's folder.

[Fri 4/17 4:30 PM] Scott Rios
Got it, thanks. Nominations are complete as of today.
```

## WMS\_Tracker\_2026-04-10.xlsx

[Open the file](inputs/WMS_Tracker_2026-04-10.xlsx) · Excel workbook, 33 KB

**Sheet: Milestones**

| Milestones |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PRJ-2511  WMS Replacement, Release 1 (Pellicano and Santa Teresa) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As of | 2026-04-10 |   |   |   |   | R | 0 | A | 19 | G | 22 | C | 16 |   |   |
| ID | Milestone | Site | Owner | Tier | Predecessors (+ working days) | Baseline | Last forecast | Current forecast | Actual | Variance to baseline (WD) | Move since last issue (WD) | Status | RAG | Driven by | Evidence |
| GOV-01 | Project charter approved | ALL | Sanjay Bowman | 1 |   | 2025-09-12 | 2025-09-12 | 2025-09-12 | 2025-09-12 | 0 | 0 | Complete | C |   | ACC-001 |
| GOV-02 | Aldine agreement and SOW executed | ALL | Sanjay Bowman | 1 |   | 2025-10-10 | 2025-10-14 | 2025-10-14 | 2025-10-14 | 2 | 0 | Complete | C |   | ACC-002 |
| GOV-03 | Gate 1: solution design approved | ALL | Sanjay Bowman | 1 | D-02+2 | 2025-12-17 | 2025-12-19 | 2025-12-19 | 2025-12-19 | 2 | 0 | Complete | C |   | ACC-007 |
| GOV-04 | Gate 2: build ready for SIT | ALL | Sanjay Bowman | 1 | TST-02+1; D-13+3 | 2026-03-27 | 2026-04-01 | 2026-04-01 | 2026-04-01 | 3 | 0 | Complete | C |   | ACC-018 |
| GOV-05 | Gate 3: SIT exit, ready for UAT | ALL | Sanjay Bowman | 1 | D-15+1; D-16+1 | 2026-05-21 | 2026-05-27 | 2026-05-27 |   | 3 | 0 | Open | A | D-16 |   |
| GOV-06 | Gate 4: UAT exit | PEL | Sanjay Bowman | 1 | TST-08+3 | 2026-06-24 | 2026-06-29 | 2026-06-29 |   | 3 | 0 | Open | A | TST-08 |   |
| GOV-07 | Go/no-go decision, Pellicano | PEL | Sanjay Bowman | 1 | TST-09+3; TRN-05+1; C-04+1; D-21+1 | 2026-07-08 | 2026-07-13 | 2026-07-13 |   | 3 | 0 | Open | A | C-04 |   |
| GOV-08 | Pellicano go-live (first live shift) | PEL | Glenda Johnson | 1 | GOV-07+3; next window | 2026-07-20 | 2026-07-20 | 2026-07-20 |   | 0 | 0 | Open | G | GOV-07; cutover window |   |
| GOV-09 | Gate 5: Pellicano hypercare exit | PEL | Sanjay Bowman | 1 | GOV-08+15; D-23+1 | 2026-08-10 | 2026-08-10 | 2026-08-10 |   | 0 | 0 | Open | G | GOV-08, D-23 |   |
| GOV-10 | Go/no-go decision, Santa Teresa | STN | Sanjay Bowman | 1 | GOV-09+2; TRN-06+1; INF-07+5; C-09+1; D-22+1 | 2026-08-12 | 2026-08-12 | 2026-08-12 |   | 0 | 0 | Open | G | GOV-09 |   |
| GOV-11 | Santa Teresa go-live (first live shift) | STN | Glenda Johnson | 1 | GOV-10+3; next window | 2026-08-24 | 2026-08-24 | 2026-08-24 |   | 0 | 0 | Open | G | GOV-10; cutover window |   |
| GOV-12 | Santa Teresa hypercare exit | STN | Sanjay Bowman | 1 | GOV-11+15; D-24+1 | 2026-09-15 | 2026-09-15 | 2026-09-15 |   | 0 | 0 | Open | G | GOV-11, D-24 |   |
| GOV-13 | WHS-400 switched to read-only and hosting released | ALL | Edward Novak | 1 | GOV-12+5 | 2026-09-22 | 2026-09-22 | 2026-09-22 |   | 0 | 0 | Open | G | GOV-12 |   |
| GOV-14 | Project closeout approved | ALL | Sanjay Bowman | 1 | GOV-13+5; D-25+2 | 2026-09-29 | 2026-09-29 | 2026-09-29 |   | 0 | 0 | Open | G | GOV-13, D-25 |   |
| INT-01 | Interface inventory signed off | ALL | Logan Hansen | 2 | D-03+0 | 2025-11-14 | 2025-11-14 | 2025-11-14 | 2025-11-14 | 0 | 0 | Complete | C |   | ACC-004 |
| INT-02 | ERP order and ASN interfaces built | ALL | Logan Hansen | 2 | D-04+20 | 2026-02-27 | 2026-03-04 | 2026-03-04 | 2026-03-04 | 3 | 0 | Complete | C |   | Owner post 3/4 |
| INT-03 | Carrier EDI interfaces built (204, 856, 945) | ALL | Logan Hansen | 2 | D-05+15 | 2026-03-13 | 2026-03-20 | 2026-03-20 | 2026-03-20 | 5 | 0 | Complete | C |   | Owner post 3/20 |
| INT-04 | Customs entry interface built and unit tested | ALL | Logan Hansen | 2 | D-06+3 | 2026-04-10 | 2026-04-17 | 2026-04-17 |   | 5 | 0 | Late | A | D-06 |   |
| INT-05 | All interfaces deployed to SIT environment | ALL | Logan Hansen | 2 | INT-02+3; INT-03+3; INT-04+3 | 2026-04-15 | 2026-04-22 | 2026-04-22 |   | 5 | 0 | Open | A | INT-04 |   |
| INT-06 | Interface monitoring and alerting live | ALL | Logan Hansen | 2 | INT-05+15 | 2026-05-29 | 2026-05-29 | 2026-05-29 |   | 0 | 0 | Open | G | Owner date |   |
| INT-07 | Santa Teresa yard-gate feed connected | STN | Logan Hansen | 2 | INF-07+3 | 2026-07-10 | 2026-07-10 | 2026-07-15 |   | 3 | 3 | Open | A | INF-07 |   |
| DAT-01 | Data mapping approved | ALL | Samantha Cruz | 2 | C-02+0 | 2026-01-16 | 2026-01-16 | 2026-01-16 | 2026-01-16 | 0 | 0 | Complete | C |   | ACC-008 |
| DAT-02 | Mock load 1 complete | PEL | Samantha Cruz | 2 | DAT-01+20; D-12+10 | 2026-03-20 | 2026-03-25 | 2026-03-25 | 2026-03-25 | 3 | 0 | Complete | C |   | Owner post 3/25 |
| DAT-03 | Mock load 2 complete | PEL | Samantha Cruz | 2 | DAT-02+10 | 2026-04-17 | 2026-04-17 | 2026-04-17 |   | 0 | 0 | Open | G | Owner date |   |
| DAT-04 | Item and location cleanse complete, Pellicano | PEL | Samantha Cruz | 2 |   | 2026-05-08 | 2026-05-08 | 2026-05-08 |   | 0 | 0 | Open | G | Owner date |   |
| DAT-05 | Mock load 3 complete (full-volume UAT data) | PEL | Samantha Cruz | 2 | DAT-03+10; DAT-04+3 | 2026-05-13 | 2026-05-13 | 2026-05-13 |   | 0 | 0 | Open | G | DAT-04 |   |
| DAT-06 | Cutover load rehearsal complete | PEL | Samantha Cruz | 2 | GOV-06+3 | 2026-06-29 | 2026-07-02 | 2026-07-02 |   | 3 | 0 | Open | A | GOV-06 |   |
| DAT-07 | Item and location cleanse complete, Santa Teresa | STN | Samantha Cruz | 2 |   | 2026-07-17 | 2026-07-17 | 2026-07-17 |   | 0 | 0 | Open | G | Owner date |   |
| INF-01 | Production and test tenants provisioned | ALL | Edward Novak | 2 | GOV-02+20 | 2025-11-21 | 2025-11-19 | 2025-11-19 | 2025-11-19 | -2 | 0 | Complete | C |   | Owner post 11/19 |
| INF-02 | Single sign-on live in test | ALL | Edward Novak | 2 | INF-01+20 | 2026-03-06 | 2026-03-06 | 2026-03-06 | 2026-03-06 | 0 | 0 | Complete | C |   | Owner post 3/6 |
| INF-03 | Wireless access point upgrade complete, Pellicano (64 APs) | PEL | Edward Novak | 2 |   | 2026-04-24 | 2026-04-24 | 2026-04-30 |   | 4 | 4 | Open | A | Owner date |   |
| INF-04 | RF handhelds received, full order (220 units) | ALL | Edward Novak | 2 |   | 2026-04-17 | 2026-04-17 | 2026-04-22 |   | 3 | 3 | Open | A | Owner date |   |
| INF-05 | Handhelds staged and enrolled in device management | ALL | Edward Novak | 2 | INF-04+5 | 2026-04-24 | 2026-04-24 | 2026-04-29 |   | 3 | 3 | Open | A | INF-04 |   |
| INF-06 | Label printers installed, Pellicano | PEL | Edward Novak | 2 | D-10+8 | 2026-05-15 | 2026-05-15 | 2026-05-15 |   | 0 | 0 | Open | G | Owner date |   |
| INF-07 | Network and fiber circuit ready, Santa Teresa | STN | Edward Novak | 2 |   | 2026-06-26 | 2026-06-26 | 2026-07-10 |   | 9 | 9 | Open | A | Owner date |   |
| INF-08 | Disaster recovery failover test passed | ALL | Edward Novak | 2 | C-08+15 | 2026-05-22 | 2026-05-22 | 2026-05-22 |   | 0 | 0 | Open | G | Owner date |   |
| TST-01 | Test strategy approved | ALL | Rebecca Li | 2 | C-01+0 | 2026-01-30 | 2026-01-30 | 2026-01-30 | 2026-01-30 | 0 | 0 | Complete | C |   | ACC-010 |
| TST-02 | SIT environment ready | ALL | Rebecca Li | 2 | INF-01+60 | 2026-03-25 | 2026-03-30 | 2026-03-30 | 2026-03-30 | 3 | 0 | Complete | C |   | Owner post 3/30 |
| TST-03 | SIT cycle 1 closed | ALL | Rebecca Li | 2 | D-14+0 | 2026-04-17 | 2026-04-17 | 2026-04-21 |   | 2 | 2 | Open | G | D-14 |   |
| TST-04 | SIT cycle 2 execution complete | ALL | Rebecca Li | 2 | TST-03+13; INT-05+13 | 2026-05-07 | 2026-05-12 | 2026-05-12 |   | 3 | 0 | Open | A | INT-05 |   |
| TST-05 | Performance test passed | ALL | Rebecca Li | 2 | TST-04+3 | 2026-05-12 | 2026-05-15 | 2026-05-15 |   | 3 | 0 | Open | A | TST-04 |   |
| TST-06 | UAT start | PEL | Rebecca Li | 2 | GOV-05+1; DAT-05+2; INF-05+1; TRN-03+1; D-17+1 | 2026-05-22 | 2026-05-28 | 2026-05-28 |   | 3 | 0 | Open | A | GOV-05 |   |
| TST-07 | UAT cycle 1 complete | PEL | Rebecca Li | 2 | TST-06+9 | 2026-06-05 | 2026-06-10 | 2026-06-10 |   | 3 | 0 | Open | A | TST-06 |   |
| TST-08 | UAT cycle 2 complete | PEL | Rebecca Li | 2 | TST-07+9 | 2026-06-18 | 2026-06-24 | 2026-06-24 |   | 3 | 0 | Open | A | TST-07 |   |
| TST-09 | Cutover dress rehearsal passed | PEL | Rebecca Li | 2 | GOV-06+5; D-20+3; DAT-06+1 | 2026-07-01 | 2026-07-07 | 2026-07-07 |   | 3 | 0 | Open | A | GOV-06 |   |
| TRN-01 | Change impact assessment approved | ALL | Scott Rios | 2 | C-03+0 | 2026-02-13 | 2026-02-18 | 2026-02-18 | 2026-02-18 | 3 | 0 | Complete | C |   | ACC-013 |
| TRN-02 | Key-user nominations confirmed (22 names) | ALL | Scott Rios | 2 |   | 2026-04-17 | 2026-04-17 | 2026-04-17 |   | 0 | 0 | Open | G | Owner date |   |
| TRN-03 | Key-user training complete | ALL | Scott Rios | 2 | D-18+10; TRN-02+10 | 2026-05-11 | 2026-05-11 | 2026-05-11 |   | 0 | 0 | Open | G | D-18 |   |
| TRN-04 | Training materials published, English and Spanish | ALL | Scott Rios | 2 | D-19+5 | 2026-06-08 | 2026-06-08 | 2026-06-08 |   | 0 | 0 | Open | G | D-19 |   |
| TRN-05 | End-user training complete, Pellicano | PEL | Scott Rios | 2 | TRN-04+10; GOV-06+7 | 2026-07-06 | 2026-07-09 | 2026-07-09 |   | 3 | 0 | Open | A | GOV-06 |   |
| TRN-06 | End-user training complete, Santa Teresa | STN | Scott Rios | 2 | GOV-08+12 | 2026-08-05 | 2026-08-05 | 2026-08-05 |   | 0 | 0 | Open | G | GOV-08 |   |
| COM-01 | Payment milestone 1: agreement executed | ALL | Sanjay Bowman | 2 | GOV-02+0 | 2025-10-10 | 2025-10-14 | 2025-10-14 | 2025-10-14 | 2 | 0 | Complete | C |   | ACC-002 |
| COM-02 | Payment milestone 2: design accepted | ALL | Sanjay Bowman | 2 | D-01+0; D-02+0; D-03+0; D-04+0; D-05+0 | 2026-02-06 | 2026-02-11 | 2026-02-11 | 2026-02-11 | 3 | 0 | Complete | C |   | ACC-012 |
| COM-03 | Payment milestone 3: configuration accepted | ALL | Sanjay Bowman | 2 | D-07+0; D-08+0; D-09+0; D-10+0; D-11+0 | 2026-04-17 | 2026-04-17 | 2026-04-20 |   | 1 | 1 | Open | G | D-10 |   |
| COM-04 | Payment milestone 4: SIT exit | ALL | Sanjay Bowman | 2 | GOV-05+0 | 2026-05-21 | 2026-05-27 | 2026-05-27 |   | 3 | 0 | Open | A | GOV-05 |   |
| COM-05 | Payment milestone 5: Pellicano go-live | PEL | Sanjay Bowman | 2 | GOV-08+0 | 2026-07-20 | 2026-07-20 | 2026-07-20 |   | 0 | 0 | Open | G | GOV-08 |   |

… (1 more rows and more columns in the original file)

**Sheet: Deliverables**

| Deliverables |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PRJ-2511  WMS Replacement, Release 1 (Pellicano and Santa Teresa) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As of | 2026-04-10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Deliverable | SOW ref | Producer | Approver | Submission tied to | Baseline submit | Baseline acceptance | Rev | Submitted, or forecast submit | A / F | Decision due | Deemed accepted on (SOW B.2.5) | Status | Last forecast acceptance | Current forecast acceptance |
| D-01 | Project management plan | B-01 | Aldine | Sanjay Bowman |   | 2025-10-24 | 2025-10-31 | A | 2025-10-24 | A |   |   | Accepted | 2025-10-31 | 2025-10-31 |
| D-02 | Solution design document | B-02 | Aldine | Glenda Johnson |   | 2025-12-08 | 2025-12-15 | B | 2025-12-15 | A |   |   | Accepted | 2025-12-17 | 2025-12-17 |
| D-03 | Interface inventory and architecture | B-03 | Aldine | Logan Hansen |   | 2025-11-07 | 2025-11-14 | A | 2025-11-07 | A |   |   | Accepted | 2025-11-14 | 2025-11-14 |
| D-04 | Interface specification: ERP orders and ASN | B-04 | Aldine | Logan Hansen |   | 2026-01-16 | 2026-01-23 | A | 2026-01-16 | A |   |   | Accepted | 2026-01-23 | 2026-01-23 |
| D-05 | Interface specification: carrier EDI | B-05 | Aldine | Logan Hansen |   | 2026-01-30 | 2026-02-06 | B | 2026-02-09 | A |   |   | Accepted | 2026-02-11 | 2026-02-11 |
| D-06 | Interface specification: customs entry (entry summary, pedimento) | B-06 | Aldine | Logan Hansen |   | 2026-03-30 | 2026-04-07 | B | 2026-04-09 | A | 2026-04-14 | 2026-04-23 | Under review | 2026-04-14 | 2026-04-14 |
| D-07 | Configuration workbook: inbound and putaway | B-07 | Aldine | Glenda Johnson |   | 2026-03-13 | 2026-03-20 | A | 2026-03-13 | A |   |   | Accepted | 2026-03-20 | 2026-03-20 |
| D-08 | Configuration workbook: outbound and wave planning | B-08 | Aldine | Glenda Johnson |   | 2026-03-26 | 2026-04-02 | B | 2026-04-10 | A | 2026-04-15 | 2026-04-24 | Under review | 2026-04-15 | 2026-04-15 |
| D-09 | Configuration workbook: bonded and FTZ inventory | B-09 | Aldine | Glenda Johnson |   | 2026-04-02 | 2026-04-10 | A | 2026-04-08 | A | 2026-04-15 | 2026-04-22 | Under review | 2026-04-15 | 2026-04-15 |
| D-10 | Configuration workbook: labels and documents | B-10 | Aldine | Scott Rios |   | 2026-04-10 | 2026-04-17 |   | 2026-04-13 | F | 2026-04-20 |   | Not submitted | 2026-04-17 | 2026-04-20 |
| D-11 | Role and security matrix | B-11 | Aldine | Edward Novak |   | 2026-03-20 | 2026-03-27 | A | 2026-03-20 | A |   |   | Accepted | 2026-03-26 | 2026-03-26 |
| D-12 | Data migration load templates | B-12 | Aldine | Samantha Cruz |   | 2026-02-13 | 2026-02-20 | A | 2026-02-13 | A |   |   | Accepted | 2026-02-20 | 2026-02-20 |
| D-13 | SIT script pack | B-13 | Aldine | Rebecca Li |   | 2026-03-17 | 2026-03-24 | A | 2026-03-17 | A |   |   | Accepted | 2026-03-24 | 2026-03-24 |
| D-14 | SIT cycle 1 summary report | B-14 | Aldine | Rebecca Li |   | 2026-04-10 | 2026-04-17 |   | 2026-04-14 | F | 2026-04-21 |   | Not submitted | 2026-04-17 | 2026-04-21 |
| D-15 | SIT cycle 2 summary report | B-15 | Aldine | Rebecca Li | TST-04+2 | 2026-05-11 | 2026-05-18 |   | 2026-05-14 | F | 2026-05-21 |   | Not submitted | 2026-05-21 | 2026-05-21 |
| D-16 | Performance test report | B-16 | Aldine | Rebecca Li | TST-05+1 | 2026-05-13 | 2026-05-20 |   | 2026-05-18 | F | 2026-05-26 |   | Not submitted | 2026-05-26 | 2026-05-26 |
| D-17 | UAT script pack | B-17 | Aldine | Glenda Johnson |   | 2026-04-24 | 2026-05-04 |   | 2026-04-24 | F | 2026-05-04 |   | Not submitted | 2026-05-04 | 2026-05-04 |
| D-18 | Key-user training pack | B-18 | Aldine | Scott Rios |   | 2026-04-17 | 2026-04-24 |   | 2026-04-17 | F | 2026-04-24 |   | Not submitted | 2026-04-24 | 2026-04-24 |
| D-19 | End-user training materials, English and Spanish | B-19 | Aldine | Scott Rios |   | 2026-05-22 | 2026-06-01 |   | 2026-05-22 | F | 2026-06-01 |   | Not submitted | 2026-06-01 | 2026-06-01 |
| D-20 | Cutover runbook, Pellicano | B-20 | Aldine | Sanjay Bowman | TST-07+2 | 2026-06-09 | 2026-06-16 |   | 2026-06-12 | F | 2026-06-22 |   | Not submitted | 2026-06-22 | 2026-06-22 |
| D-21 | Operations and support guide | B-21 | Aldine | Edward Novak | TST-08+2 | 2026-06-23 | 2026-06-30 |   | 2026-06-26 | F | 2026-07-06 |   | Not submitted | 2026-07-06 | 2026-07-06 |
| D-22 | Cutover runbook, Santa Teresa | B-22 | Aldine | Sanjay Bowman | GOV-08+10 | 2026-08-03 | 2026-08-10 |   | 2026-08-03 | F | 2026-08-10 |   | Not submitted | 2026-08-10 | 2026-08-10 |
| D-23 | Hypercare report, Pellicano | B-23 | Aldine | Glenda Johnson | GOV-08+9 | 2026-07-31 | 2026-08-07 |   | 2026-07-31 | F | 2026-08-07 |   | Not submitted | 2026-08-07 | 2026-08-07 |
| D-24 | Hypercare report, Santa Teresa | B-24 | Aldine | Glenda Johnson | GOV-11+9 | 2026-09-04 | 2026-09-14 |   | 2026-09-04 | F | 2026-09-14 |   | Not submitted | 2026-09-14 | 2026-09-14 |
| D-25 | Closeout and final acceptance package | B-25 | Aldine | Denise Bennett | GOV-12+3 | 2026-09-18 | 2026-09-25 |   | 2026-09-18 | F | 2026-09-25 |   | Not submitted | 2026-09-25 | 2026-09-25 |
| C-01 | Test strategy | n/a | Rebecca Li | Sanjay Bowman |   | 2026-01-23 | 2026-01-30 | 1 | 2026-01-23 | A |   |   | Accepted | 2026-01-30 | 2026-01-30 |
| C-02 | Data mapping workbook | n/a | Samantha Cruz | Logan Hansen |   | 2026-01-09 | 2026-01-16 | 1 | 2026-01-09 | A |   |   | Accepted | 2026-01-16 | 2026-01-16 |
| C-03 | Change impact assessment | n/a | Scott Rios | Glenda Johnson |   | 2026-02-06 | 2026-02-13 | 1 | 2026-02-11 | A |   |   | Accepted | 2026-02-18 | 2026-02-18 |
| C-04 | Site readiness checklist, Pellicano | n/a | Scott Rios | Glenda Johnson | GOV-06+3 | 2026-06-29 | 2026-07-07 |   | 2026-07-02 | F | 2026-07-10 |   | Not submitted | 2026-07-10 | 2026-07-10 |
| C-05 | Pellicano cleanse sign-off sheet | n/a | Samantha Cruz | Glenda Johnson | DAT-04+1 | 2026-05-11 | 2026-05-18 |   | 2026-05-11 | F | 2026-05-18 |   | Not submitted | 2026-05-18 | 2026-05-18 |
| C-06 | Go-live communications plan | n/a | Scott Rios | Glenda Johnson |   | 2026-04-02 | 2026-04-10 | 1 | 2026-04-07 | A | 2026-04-14 |   | Under review | 2026-04-10 | 2026-04-14 |
| C-07 | Support model and RACI | n/a | Edward Novak | Glenda Johnson |   | 2026-04-17 | 2026-04-24 |   | 2026-04-17 | F | 2026-04-24 |   | Not submitted | 2026-04-24 | 2026-04-24 |
| C-08 | Disaster recovery test plan | n/a | Edward Novak | Sanjay Bowman |   | 2026-04-09 | 2026-04-16 | 1 | 2026-04-09 | A | 2026-04-16 |   | Under review | 2026-04-16 | 2026-04-16 |
| C-09 | Site readiness checklist, Santa Teresa | n/a | Scott Rios | Glenda Johnson | GOV-08+10 | 2026-08-03 | 2026-08-10 |   | 2026-08-03 | F | 2026-08-10 |   | Not submitted | 2026-08-10 | 2026-08-10 |

… (more columns in the original file)

**Sheet: Look-ahead**

| Look-ahead: late items, then everything due through 5/4/2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| PRJ-2511  WMS Replacement, Release 1 (Pellicano and Santa Teresa) |   |   |   |   |   |   |   |   |
| As of | 2026-04-10 |   |   |   |   |   |   |   |
| Section | Date due | ID | Item | What is due | Who | Baseline | Variance (WD) | Note |
| Late | 2026-04-14 | C-06 | Go-live communications plan | Decision | Glenda Johnson | 2026-04-10 | 2 | Decision outstanding |
| Late | 2026-04-14 | D-06 | Interface specification: customs entry (entry summary, pedimento) | Decision | Logan Hansen | 2026-04-07 | 5 | Holds INT-04 and SIT cycle 2 |
| Late | 2026-04-15 | D-08 | Configuration workbook: outbound and wave planning | Decision | Glenda Johnson | 2026-04-02 | 8 | Rev B, re-review |
| Late | 2026-04-15 | D-09 | Configuration workbook: bonded and FTZ inventory | Decision | Glenda Johnson | 2026-04-10 | 3 | First review |
| Late | 2026-04-17 | INT-04 | Customs entry interface built and unit tested | Milestone complete | Logan Hansen | 2026-04-10 | 5 | 3 WD after D-06 is accepted |
| Due | 2026-04-13 | D-10 | Configuration workbook: labels and documents | Submission | Aldine | 2026-04-17 | 1 |   |
| Due | 2026-04-14 | D-14 | SIT cycle 1 summary report | Submission | Aldine | 2026-04-17 | 2 |   |
| Due | 2026-04-16 | C-08 | Disaster recovery test plan | Decision | Sanjay Bowman | 2026-04-16 | 0 |   |
| Due | 2026-04-17 | C-07 | Support model and RACI | Submission | Edward Novak | 2026-04-24 | 0 |   |
| Due | 2026-04-17 | D-18 | Key-user training pack | Submission | Aldine | 2026-04-24 | 0 |   |
| Due | 2026-04-17 | DAT-03 | Mock load 2 complete | Milestone complete | Samantha Cruz | 2026-04-17 | 0 | On track |
| Due | 2026-04-17 | TRN-02 | Key-user nominations confirmed (22 names) | Milestone complete | Scott Rios | 2026-04-17 | 0 | Names from both sites |
| Due | 2026-04-20 | COM-03 | Payment milestone 3: configuration accepted | Milestone complete | Sanjay Bowman | 2026-04-17 | 1 | D-08, D-09 and D-10 still open |
| Due | 2026-04-20 | D-10 | Configuration workbook: labels and documents | Decision | Scott Rios | 2026-04-17 | 1 |   |
| Due | 2026-04-21 | D-14 | SIT cycle 1 summary report | Decision | Rebecca Li | 2026-04-17 | 2 |   |
| Due | 2026-04-21 | TST-03 | SIT cycle 1 closed | Milestone complete | Rebecca Li | 2026-04-17 | 2 | On acceptance of D-14 |
| Due | 2026-04-22 | INF-04 | RF handhelds received, full order (220 units) | Milestone complete | Edward Novak | 2026-04-17 | 3 | Supplier date |
| Due | 2026-04-22 | INT-05 | All interfaces deployed to SIT environment | Milestone complete | Logan Hansen | 2026-04-15 | 5 |   |
| Due | 2026-04-24 | C-07 | Support model and RACI | Decision | Glenda Johnson | 2026-04-24 | 0 |   |
| Due | 2026-04-24 | D-17 | UAT script pack | Submission | Aldine | 2026-05-04 | 0 |   |
| Due | 2026-04-24 | D-18 | Key-user training pack | Decision | Scott Rios | 2026-04-24 | 0 |   |
| Due | 2026-04-29 | INF-05 | Handhelds staged and enrolled in device management | Milestone complete | Edward Novak | 2026-04-24 | 3 |   |
| Due | 2026-04-30 | INF-03 | Wireless access point upgrade complete, Pellicano (64 APs) | Milestone complete | Edward Novak | 2026-04-24 | 4 |   |
| Due | 2026-05-04 | D-17 | UAT script pack | Decision | Glenda Johnson | 2026-05-04 | 0 |   |

**Sheet: Date change log**

| Date change log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| PRJ-2511  WMS Replacement, Release 1 (Pellicano and Santa Teresa) |   |   |   |   |   |   |   |   |
| As of | 2026-04-10 |   |   |   |   |   |   |   |
| No. | Issue date | ID | Item | Forecast before | Forecast after | Move (WD) | Cause | Entered by |
| 1 | 2025-10-17 | GOV-02 | Aldine agreement and SOW executed | 2025-10-10 | 2025-10-14 | 2 | Countersignature late from Aldine legal | Sanjay Bowman |
| 2 | 2025-12-12 | GOV-03 | Gate 1: solution design approved | 2025-12-17 | 2025-12-19 | 2 | D-02 rev A returned 12/10, southbound cross-dock flow missing | Sanjay Bowman |
| 3 | 2026-02-06 | D-05 | Interface specification: carrier EDI | 2026-02-06 | 2026-02-11 | 3 | Rev A returned 2/3, 945 short-ship quantities not mapped | Sanjay Bowman |
| 4 | 2026-02-13 | C-03 | Change impact assessment | 2026-02-13 | 2026-02-18 | 3 | Santa Teresa interviews rescheduled, submitted 2/11 | Sanjay Bowman |
| 5 | 2026-02-27 | INT-02 | ERP order and ASN interfaces built | 2026-02-27 | 2026-03-04 | 3 | ASN retest after ERP patch | Sanjay Bowman |
| 6 | 2026-03-13 | INT-03 | Carrier EDI interfaces built (204, 856, 945) | 2026-03-13 | 2026-03-20 | 5 | 204 retest for one carrier | Sanjay Bowman |
| 7 | 2026-03-20 | DAT-02 | Mock load 1 complete | 2026-03-20 | 2026-03-25 | 3 | Load stopped on duplicate location codes, rerun | Sanjay Bowman |
| 8 | 2026-03-27 | TST-02 | SIT environment ready | 2026-03-25 | 2026-03-30 | 3 | Test tenant refresh queued behind another customer | Sanjay Bowman |
| 9 | 2026-03-27 | GOV-04 | Gate 2: build ready for SIT | 2026-03-27 | 2026-04-01 | 3 | TST-02 environment ready 3/30 | Sanjay Bowman |
| 10 | 2026-04-02 | D-06 | Interface specification: customs entry (entry summary, pedimento) | 2026-04-07 | 2026-04-14 | 5 | Rev A returned 4/2, pedimento key table absent. Rev B due 4/9 | Sanjay Bowman |
| 11 | 2026-04-02 | D-08 | Configuration workbook: outbound and wave planning | 2026-04-02 | 2026-04-15 | 8 | Rev A returned 4/2. Rev B due 4/10 | Sanjay Bowman |
| 12 | 2026-04-02 | D-09 | Configuration workbook: bonded and FTZ inventory | 2026-04-10 | 2026-04-15 | 3 | Aldine submission moved from 4/2 to 4/8 | Sanjay Bowman |
| 13 | 2026-04-02 | GOV-05 | Gate 3: SIT exit, ready for UAT | 2026-05-21 | 2026-05-27 | 3 | D-06 rev B: customs interface later into SIT cycle 2 | Sanjay Bowman |
| 14 | 2026-04-02 | GOV-06 | Gate 4: UAT exit | 2026-06-24 | 2026-06-29 | 3 | Same cause as GOV-05 | Sanjay Bowman |
| 15 | 2026-04-02 | GOV-07 | Go/no-go decision, Pellicano | 2026-07-08 | 2026-07-13 | 3 | Same cause as GOV-05. Go-live holds on float | Sanjay Bowman |
| 16 | 2026-04-10 | INF-03 | Wireless access point upgrade complete, Pellicano (64 APs) | 2026-04-24 | 2026-04-30 | 4 | Access point delivery late, night installs only | Sanjay Bowman |
| 17 | 2026-04-10 | INF-04 | RF handhelds received, full order (220 units) | 2026-04-17 | 2026-04-22 | 3 | Supplier delivery date moved to 4/22 | Sanjay Bowman |
| 18 | 2026-04-10 | INF-07 | Network and fiber circuit ready, Santa Teresa | 2026-06-26 | 2026-07-10 | 9 | Fiber carrier survey ran late | Sanjay Bowman |

**Sheet: Calendar**

| Project calendar, cutover windows, owners |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Non-working days (weekdays only) |   | Approved cutover windows |   |   | Owners |   |   |
| Date | Day | Weekend | Go-live Monday | Remarks | Name | Role | Contact |
| 2025-11-27 | Thanksgiving | 7/18 - 7/19 | 2026-07-20 |   | Denise Bennett | Director, IT PMO | dbennett@chamizallogistics.com |
| 2025-11-28 | Day after Thanksgiving | 8/8 - 8/9 | 2026-08-10 | Late July closed: peak inbound for two retail accounts | Sanjay Bowman | IT project manager, WMS | sbowman@chamizallogistics.com |
| 2025-12-25 | Christmas Day | 8/22 - 8/23 | 2026-08-24 |   | Logan Hansen | Integration lead | lhansen@chamizallogistics.com |
| 2025-12-26 | Day after Christmas | 9/12 - 9/13 | 2026-09-14 | Labor Day week and month end closed | Samantha Cruz | Data migration lead | scruz@chamizallogistics.com |
| 2026-01-01 | New Year's Day | 10/10 - 10/11 | 2026-10-12 | Quarter end closed | Edward Novak | Infrastructure and support lead | enovak@chamizallogistics.com |
| 2026-04-03 | Good Friday | Windows approved by | Glenda Johnson | 2/24/2026. No other weekends this year before peak. | Rebecca Li | Test manager | rli@chamizallogistics.com |
| 2026-05-01 | Labor Day, Mexico (Juárez integration team off) |   |   |   | Scott Rios | Training and site readiness lead | srios@chamizallogistics.com |
| 2026-05-25 | Memorial Day |   |   |   | Glenda Johnson | Director, Warehouse Operations (business owner) | gjohnson@chamizallogistics.com |
| 2026-06-19 | Juneteenth |   |   |   | Brittany Graham | Engagement manager, Aldine Supply Chain Software | Guest in WMS Core Team channel |
| 2026-07-03 | Independence Day, observed |   |   |   |   |   |   |
| 2026-09-07 | Labor Day |   |   |   |   |   |   |
| 2026-11-26 | Thanksgiving |   |   |   |   |   |   |
| 2026-11-27 | Day after Thanksgiving |   |   |   |   |   |   |
