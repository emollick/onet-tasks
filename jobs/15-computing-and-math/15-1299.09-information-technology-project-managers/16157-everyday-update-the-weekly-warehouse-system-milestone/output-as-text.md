# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WMS\_Message\_2026-04-17.docx

[Open the file](output/WMS_Message_2026-04-17.docx) · Word document, 37 KB

**WMS replacement: go-live dates as of Friday, April 17**

**Both go-lives have slipped three weeks and are now Red.** Pellicano moves from July 20 to August 10. Santa Teresa moves from August 24 to September 14.

**What is driving them.** Aldine’s customs interface spec (D-06) was returned a second time on April 14. System testing can’t finish without it, so Gate 3 (SIT exit) moves from May 27 to June 8 and Pellicano can’t be ready before July 28. That misses the July 20 window, and the next approved one is August 10. Santa Teresa waits for Pellicano’s hypercare to end. The same spec turns every other open gate Red: UAT exit July 10, Pellicano go/no-go July 23 and hypercare exit August 31, Santa Teresa go/no-go September 2 and hypercare exit October 5, WHS-400 release October 12, closeout October 19.

**How firm they are.** Rev C is due Tuesday and we forecast acceptance April 24. If nothing else slips, the dates hold as long as it is accepted by May 8; one more return would use nearly all of that. After May 8, Pellicano goes to August 24 and Santa Teresa to October 12, the last window before peak.

**What they run into.** WHS-400 hosting ends September 30, and we now need it until October 12 (November 9 if Santa Teresa falls back to October). The extension has to be requested by July 31, before either site is live.

**Payment milestone 3 (\$296,000): we don’t owe it yet.** It needs all five configuration deliverables accepted, and two are still open. Glenda has the bonded/FTZ workbook, and the labels workbook went back to Aldine on Friday. The earliest we expect is April 29, assuming Aldine resubmits labels by April 24. Any invoice that arrives before both are accepted should go back.

**For Glenda:** her bonded/FTZ decision is due Tuesday. With no written decision, the SOW treats it as accepted on Wednesday, April 22, and that counts toward the payment.

**For you:** after two returns, SOW B.2.6 lets you refer D-06 to Aldine’s VP of Services and agree a correction plan within three business days. I recommend doing it now.

## WMS\_Tracker\_2026-04-17.xlsx

[Open the file](output/WMS_Tracker_2026-04-17.xlsx) · Excel workbook, 35 KB

**Sheet: Milestones**

| Milestones |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PRJ-2511  WMS Replacement, Release 1 (Pellicano and Santa Teresa) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As of | 2026-04-17 |   |   |   |   | R | 26 | A | 6 | G | 6 | C | 19 |   |   |
| ID | Milestone | Site | Owner | Tier | Predecessors (+ working days) | Baseline | Last forecast | Current forecast | Actual | Variance to baseline (WD) | Move since last issue (WD) | Status | RAG | Driven by | Evidence |
| GOV-01 | Project charter approved | ALL | Sanjay Bowman | 1 |   | 2025-09-12 | 2025-09-12 | 2025-09-12 | 2025-09-12 | 0 | 0 | Complete | C |   | ACC-001 |
| GOV-02 | Aldine agreement and SOW executed | ALL | Sanjay Bowman | 1 |   | 2025-10-10 | 2025-10-14 | 2025-10-14 | 2025-10-14 | 2 | 0 | Complete | C |   | ACC-002 |
| GOV-03 | Gate 1: solution design approved | ALL | Sanjay Bowman | 1 | D-02+2 | 2025-12-17 | 2025-12-19 | 2025-12-19 | 2025-12-19 | 2 | 0 | Complete | C |   | ACC-007 |
| GOV-04 | Gate 2: build ready for SIT | ALL | Sanjay Bowman | 1 | TST-02+1; D-13+3 | 2026-03-27 | 2026-04-01 | 2026-04-01 | 2026-04-01 | 3 | 0 | Complete | C |   | ACC-018 |
| GOV-05 | Gate 3: SIT exit, ready for UAT | ALL | Sanjay Bowman | 1 | D-15+1; D-16+1 | 2026-05-21 | 2026-05-27 | 2026-06-08 |   | 11 | 8 | Open | R | D-16 |   |
| GOV-06 | Gate 4: UAT exit | PEL | Sanjay Bowman | 1 | TST-08+3 | 2026-06-24 | 2026-06-29 | 2026-07-10 |   | 11 | 8 | Open | R | TST-08 |   |
| GOV-07 | Go/no-go decision, Pellicano | PEL | Sanjay Bowman | 1 | TST-09+3; TRN-05+1; C-04+1; D-21+1 | 2026-07-08 | 2026-07-13 | 2026-07-23 |   | 11 | 8 | Open | R | C-04 |   |
| GOV-08 | Pellicano go-live (first live shift) | PEL | Glenda Johnson | 1 | GOV-07+3; next window | 2026-07-20 | 2026-07-20 | 2026-08-10 |   | 15 | 15 | Open | R | GOV-07; cutover window |   |
| GOV-09 | Gate 5: Pellicano hypercare exit | PEL | Sanjay Bowman | 1 | GOV-08+15; D-23+1 | 2026-08-10 | 2026-08-10 | 2026-08-31 |   | 15 | 15 | Open | R | GOV-08, D-23 |   |
| GOV-10 | Go/no-go decision, Santa Teresa | STN | Sanjay Bowman | 1 | GOV-09+2; TRN-06+1; INF-07+5; C-09+1; D-22+1 | 2026-08-12 | 2026-08-12 | 2026-09-02 |   | 15 | 15 | Open | R | GOV-09 |   |
| GOV-11 | Santa Teresa go-live (first live shift) | STN | Glenda Johnson | 1 | GOV-10+3; next window | 2026-08-24 | 2026-08-24 | 2026-09-14 |   | 14 | 14 | Open | R | GOV-10; cutover window |   |
| GOV-12 | Santa Teresa hypercare exit | STN | Sanjay Bowman | 1 | GOV-11+15; D-24+1 | 2026-09-15 | 2026-09-15 | 2026-10-05 |   | 14 | 14 | Open | R | GOV-11, D-24 |   |
| GOV-13 | WHS-400 switched to read-only and hosting released | ALL | Edward Novak | 1 | GOV-12+5 | 2026-09-22 | 2026-09-22 | 2026-10-12 |   | 14 | 14 | Open | R | GOV-12 |   |
| GOV-14 | Project closeout approved | ALL | Sanjay Bowman | 1 | GOV-13+5; D-25+2 | 2026-09-29 | 2026-09-29 | 2026-10-19 |   | 14 | 14 | Open | R | GOV-13, D-25 |   |
| INT-01 | Interface inventory signed off | ALL | Logan Hansen | 2 | D-03+0 | 2025-11-14 | 2025-11-14 | 2025-11-14 | 2025-11-14 | 0 | 0 | Complete | C |   | ACC-004 |
| INT-02 | ERP order and ASN interfaces built | ALL | Logan Hansen | 2 | D-04+20 | 2026-02-27 | 2026-03-04 | 2026-03-04 | 2026-03-04 | 3 | 0 | Complete | C |   | Owner post 3/4 |
| INT-03 | Carrier EDI interfaces built (204, 856, 945) | ALL | Logan Hansen | 2 | D-05+15 | 2026-03-13 | 2026-03-20 | 2026-03-20 | 2026-03-20 | 5 | 0 | Complete | C |   | Owner post 3/20 |
| INT-04 | Customs entry interface built and unit tested | ALL | Logan Hansen | 2 | D-06+3 | 2026-04-10 | 2026-04-17 | 2026-04-29 |   | 13 | 8 | Late | R | D-06 |   |
| INT-05 | All interfaces deployed to SIT environment | ALL | Logan Hansen | 2 | INT-02+3; INT-03+3; INT-04+3 | 2026-04-15 | 2026-04-22 | 2026-05-05 |   | 13 | 8 | Late | R | INT-04 |   |
| INT-06 | Interface monitoring and alerting live | ALL | Logan Hansen | 2 | INT-05+15 | 2026-05-29 | 2026-05-29 | 2026-05-29 |   | 0 | 0 | Open | G | Owner date |   |
| INT-07 | Santa Teresa yard-gate feed connected | STN | Logan Hansen | 2 | INF-07+3 | 2026-07-10 | 2026-07-15 | 2026-07-27 |   | 11 | 8 | Open | R | INF-07 |   |
| DAT-01 | Data mapping approved | ALL | Samantha Cruz | 2 | C-02+0 | 2026-01-16 | 2026-01-16 | 2026-01-16 | 2026-01-16 | 0 | 0 | Complete | C |   | ACC-008 |
| DAT-02 | Mock load 1 complete | PEL | Samantha Cruz | 2 | DAT-01+20; D-12+10 | 2026-03-20 | 2026-03-25 | 2026-03-25 | 2026-03-25 | 3 | 0 | Complete | C |   | Owner post 3/25 |
| DAT-03 | Mock load 2 complete | PEL | Samantha Cruz | 2 | DAT-02+10 | 2026-04-17 | 2026-04-17 | 2026-04-16 | 2026-04-16 | -1 | -1 | Complete | C |   | Owner post 4/16 |
| DAT-04 | Item and location cleanse complete, Pellicano | PEL | Samantha Cruz | 2 |   | 2026-05-08 | 2026-05-08 | 2026-05-13 |   | 3 | 3 | Open | A | Owner date |   |
| DAT-05 | Mock load 3 complete (full-volume UAT data) | PEL | Samantha Cruz | 2 | DAT-03+10; DAT-04+3 | 2026-05-13 | 2026-05-13 | 2026-05-18 |   | 3 | 3 | Open | A | DAT-04 |   |
| DAT-06 | Cutover load rehearsal complete | PEL | Samantha Cruz | 2 | GOV-06+3 | 2026-06-29 | 2026-07-02 | 2026-07-15 |   | 11 | 8 | Open | R | GOV-06 |   |
| DAT-07 | Item and location cleanse complete, Santa Teresa | STN | Samantha Cruz | 2 |   | 2026-07-17 | 2026-07-17 | 2026-07-17 |   | 0 | 0 | Open | G | Owner date |   |
| INF-01 | Production and test tenants provisioned | ALL | Edward Novak | 2 | GOV-02+20 | 2025-11-21 | 2025-11-19 | 2025-11-19 | 2025-11-19 | -2 | 0 | Complete | C |   | Owner post 11/19 |
| INF-02 | Single sign-on live in test | ALL | Edward Novak | 2 | INF-01+20 | 2026-03-06 | 2026-03-06 | 2026-03-06 | 2026-03-06 | 0 | 0 | Complete | C |   | Owner post 3/6 |
| INF-03 | Wireless access point upgrade complete, Pellicano (64 APs) | PEL | Edward Novak | 2 |   | 2026-04-24 | 2026-04-30 | 2026-04-15 | 2026-04-15 | -7 | -11 | Complete | C |   | Owner post 4/15 |
| INF-04 | RF handhelds received, full order (220 units) | ALL | Edward Novak | 2 |   | 2026-04-17 | 2026-04-22 | 2026-04-29 |   | 8 | 5 | Late | A | Owner date |   |
| INF-05 | Handhelds staged and enrolled in device management | ALL | Edward Novak | 2 | INF-04+5 | 2026-04-24 | 2026-04-29 | 2026-05-07 |   | 8 | 5 | Open | A | INF-04 |   |
| INF-06 | Label printers installed, Pellicano | PEL | Edward Novak | 2 | D-10+8 | 2026-05-15 | 2026-05-15 | 2026-05-15 |   | 0 | 0 | Open | G | Owner date |   |
| INF-07 | Network and fiber circuit ready, Santa Teresa | STN | Edward Novak | 2 |   | 2026-06-26 | 2026-07-10 | 2026-07-22 |   | 17 | 8 | Open | R | Owner date |   |
| INF-08 | Disaster recovery failover test passed | ALL | Edward Novak | 2 | C-08+15 | 2026-05-22 | 2026-05-22 | 2026-05-22 |   | 0 | 0 | Open | G | Owner date |   |
| TST-01 | Test strategy approved | ALL | Rebecca Li | 2 | C-01+0 | 2026-01-30 | 2026-01-30 | 2026-01-30 | 2026-01-30 | 0 | 0 | Complete | C |   | ACC-010 |
| TST-02 | SIT environment ready | ALL | Rebecca Li | 2 | INF-01+60 | 2026-03-25 | 2026-03-30 | 2026-03-30 | 2026-03-30 | 3 | 0 | Complete | C |   | Owner post 3/30 |
| TST-03 | SIT cycle 1 closed | ALL | Rebecca Li | 2 | D-14+0 | 2026-04-17 | 2026-04-21 | 2026-04-24 |   | 5 | 3 | Late | A | D-14 |   |
| TST-04 | SIT cycle 2 execution complete | ALL | Rebecca Li | 2 | TST-03+13; INT-05+13 | 2026-05-07 | 2026-05-12 | 2026-05-22 |   | 11 | 8 | Open | R | INT-05 |   |
| TST-05 | Performance test passed | ALL | Rebecca Li | 2 | TST-04+3 | 2026-05-12 | 2026-05-15 | 2026-05-28 |   | 11 | 8 | Open | R | TST-04 |   |
| TST-06 | UAT start | PEL | Rebecca Li | 2 | GOV-05+1; DAT-05+2; INF-05+1; TRN-03+1; D-17+1 | 2026-05-22 | 2026-05-28 | 2026-06-09 |   | 11 | 8 | Open | R | GOV-05 |   |
| TST-07 | UAT cycle 1 complete | PEL | Rebecca Li | 2 | TST-06+9 | 2026-06-05 | 2026-06-10 | 2026-06-23 |   | 11 | 8 | Open | R | TST-06 |   |
| TST-08 | UAT cycle 2 complete | PEL | Rebecca Li | 2 | TST-07+9 | 2026-06-18 | 2026-06-24 | 2026-07-07 |   | 11 | 8 | Open | R | TST-07 |   |
| TST-09 | Cutover dress rehearsal passed | PEL | Rebecca Li | 2 | GOV-06+5; D-20+3; DAT-06+1 | 2026-07-01 | 2026-07-07 | 2026-07-17 |   | 11 | 8 | Open | R | GOV-06 |   |
| TRN-01 | Change impact assessment approved | ALL | Scott Rios | 2 | C-03+0 | 2026-02-13 | 2026-02-18 | 2026-02-18 | 2026-02-18 | 3 | 0 | Complete | C |   | ACC-013 |
| TRN-02 | Key-user nominations confirmed (22 names) | ALL | Scott Rios | 2 |   | 2026-04-17 | 2026-04-17 | 2026-04-17 | 2026-04-17 | 0 | 0 | Complete | C |   | Owner post 4/17 |
| TRN-03 | Key-user training complete | ALL | Scott Rios | 2 | D-18+10; TRN-02+10 | 2026-05-11 | 2026-05-11 | 2026-05-08 |   | -1 | -1 | Open | G | Owner date |   |
| TRN-04 | Training materials published, English and Spanish | ALL | Scott Rios | 2 | D-19+5 | 2026-06-08 | 2026-06-08 | 2026-06-08 |   | 0 | 0 | Open | G | D-19 |   |
| TRN-05 | End-user training complete, Pellicano | PEL | Scott Rios | 2 | TRN-04+10; GOV-06+7 | 2026-07-06 | 2026-07-09 | 2026-07-21 |   | 11 | 8 | Open | R | GOV-06 |   |
| TRN-06 | End-user training complete, Santa Teresa | STN | Scott Rios | 2 | GOV-08+12 | 2026-08-05 | 2026-08-05 | 2026-08-26 |   | 15 | 15 | Open | R | GOV-08 |   |
| COM-01 | Payment milestone 1: agreement executed | ALL | Sanjay Bowman | 2 | GOV-02+0 | 2025-10-10 | 2025-10-14 | 2025-10-14 | 2025-10-14 | 2 | 0 | Complete | C |   | ACC-002 |
| COM-02 | Payment milestone 2: design accepted | ALL | Sanjay Bowman | 2 | D-01+0; D-02+0; D-03+0; D-04+0; D-05+0 | 2026-02-06 | 2026-02-11 | 2026-02-11 | 2026-02-11 | 3 | 0 | Complete | C |   | ACC-012 |
| COM-03 | Payment milestone 3: configuration accepted | ALL | Sanjay Bowman | 2 | D-07+0; D-08+0; D-09+0; D-10+0; D-11+0 | 2026-04-17 | 2026-04-20 | 2026-04-29 |   | 8 | 7 | Late | A | D-10 |   |
| COM-04 | Payment milestone 4: SIT exit | ALL | Sanjay Bowman | 2 | GOV-05+0 | 2026-05-21 | 2026-05-27 | 2026-06-08 |   | 11 | 8 | Open | R | GOV-05 |   |
| COM-05 | Payment milestone 5: Pellicano go-live | PEL | Sanjay Bowman | 2 | GOV-08+0 | 2026-07-20 | 2026-07-20 | 2026-08-10 |   | 15 | 15 | Open | R | GOV-08 |   |

… (1 more rows and more columns in the original file)

**Sheet: Deliverables**

| Deliverables |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PRJ-2511  WMS Replacement, Release 1 (Pellicano and Santa Teresa) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As of | 2026-04-17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Deliverable | SOW ref | Producer | Approver | Submission tied to | Baseline submit | Baseline acceptance | Rev | Submitted, or forecast submit | A / F | Decision due | Deemed accepted on (SOW B.2.5) | Status | Last forecast acceptance | Current forecast acceptance |
| D-01 | Project management plan | B-01 | Aldine | Sanjay Bowman |   | 2025-10-24 | 2025-10-31 | A | 2025-10-24 | A |   |   | Accepted | 2025-10-31 | 2025-10-31 |
| D-02 | Solution design document | B-02 | Aldine | Glenda Johnson |   | 2025-12-08 | 2025-12-15 | B | 2025-12-15 | A |   |   | Accepted | 2025-12-17 | 2025-12-17 |
| D-03 | Interface inventory and architecture | B-03 | Aldine | Logan Hansen |   | 2025-11-07 | 2025-11-14 | A | 2025-11-07 | A |   |   | Accepted | 2025-11-14 | 2025-11-14 |
| D-04 | Interface specification: ERP orders and ASN | B-04 | Aldine | Logan Hansen |   | 2026-01-16 | 2026-01-23 | A | 2026-01-16 | A |   |   | Accepted | 2026-01-23 | 2026-01-23 |
| D-05 | Interface specification: carrier EDI | B-05 | Aldine | Logan Hansen |   | 2026-01-30 | 2026-02-06 | B | 2026-02-09 | A |   |   | Accepted | 2026-02-11 | 2026-02-11 |
| D-06 | Interface specification: customs entry (entry summary, pedimento) | B-06 | Aldine | Logan Hansen |   | 2026-03-30 | 2026-04-07 | B | 2026-04-21 | F | 2026-04-24 |   | Returned | 2026-04-14 | 2026-04-24 |
| D-07 | Configuration workbook: inbound and putaway | B-07 | Aldine | Glenda Johnson |   | 2026-03-13 | 2026-03-20 | A | 2026-03-13 | A |   |   | Accepted | 2026-03-20 | 2026-03-20 |
| D-08 | Configuration workbook: outbound and wave planning | B-08 | Aldine | Glenda Johnson |   | 2026-03-26 | 2026-04-02 | B | 2026-04-10 | A |   |   | Accepted | 2026-04-15 | 2026-04-15 |
| D-09 | Configuration workbook: bonded and FTZ inventory | B-09 | Aldine | Glenda Johnson |   | 2026-04-02 | 2026-04-10 | A | 2026-04-08 | A | 2026-04-15 | 2026-04-22 | Under review | 2026-04-15 | 2026-04-21 |
| D-10 | Configuration workbook: labels and documents | B-10 | Aldine | Scott Rios |   | 2026-04-10 | 2026-04-17 | A | 2026-04-24 | F | 2026-04-29 |   | Returned | 2026-04-20 | 2026-04-29 |
| D-11 | Role and security matrix | B-11 | Aldine | Edward Novak |   | 2026-03-20 | 2026-03-27 | A | 2026-03-20 | A |   |   | Accepted | 2026-03-26 | 2026-03-26 |
| D-12 | Data migration load templates | B-12 | Aldine | Samantha Cruz |   | 2026-02-13 | 2026-02-20 | A | 2026-02-13 | A |   |   | Accepted | 2026-02-20 | 2026-02-20 |
| D-13 | SIT script pack | B-13 | Aldine | Rebecca Li |   | 2026-03-17 | 2026-03-24 | A | 2026-03-17 | A |   |   | Accepted | 2026-03-24 | 2026-03-24 |
| D-14 | SIT cycle 1 summary report | B-14 | Aldine | Rebecca Li |   | 2026-04-10 | 2026-04-17 | A | 2026-04-17 | A | 2026-04-24 | 2026-05-04 | Under review | 2026-04-21 | 2026-04-24 |
| D-15 | SIT cycle 2 summary report | B-15 | Aldine | Rebecca Li | TST-04+2 | 2026-05-11 | 2026-05-18 |   | 2026-05-27 | F | 2026-06-03 |   | Not submitted | 2026-05-21 | 2026-06-03 |
| D-16 | Performance test report | B-16 | Aldine | Rebecca Li | TST-05+1 | 2026-05-13 | 2026-05-20 |   | 2026-05-29 | F | 2026-06-05 |   | Not submitted | 2026-05-26 | 2026-06-05 |
| D-17 | UAT script pack | B-17 | Aldine | Glenda Johnson |   | 2026-04-24 | 2026-05-04 |   | 2026-04-29 | F | 2026-05-07 |   | Not submitted | 2026-05-04 | 2026-05-07 |
| D-18 | Key-user training pack | B-18 | Aldine | Scott Rios |   | 2026-04-17 | 2026-04-24 | A | 2026-04-15 | A | 2026-04-22 | 2026-04-29 | Under review | 2026-04-24 | 2026-04-22 |
| D-19 | End-user training materials, English and Spanish | B-19 | Aldine | Scott Rios |   | 2026-05-22 | 2026-06-01 |   | 2026-05-22 | F | 2026-06-01 |   | Not submitted | 2026-06-01 | 2026-06-01 |
| D-20 | Cutover runbook, Pellicano | B-20 | Aldine | Sanjay Bowman | TST-07+2 | 2026-06-09 | 2026-06-16 |   | 2026-06-25 | F | 2026-07-02 |   | Not submitted | 2026-06-22 | 2026-07-02 |
| D-21 | Operations and support guide | B-21 | Aldine | Edward Novak | TST-08+2 | 2026-06-23 | 2026-06-30 |   | 2026-07-09 | F | 2026-07-16 |   | Not submitted | 2026-07-06 | 2026-07-16 |
| D-22 | Cutover runbook, Santa Teresa | B-22 | Aldine | Sanjay Bowman | GOV-08+10 | 2026-08-03 | 2026-08-10 |   | 2026-08-24 | F | 2026-08-31 |   | Not submitted | 2026-08-10 | 2026-08-31 |
| D-23 | Hypercare report, Pellicano | B-23 | Aldine | Glenda Johnson | GOV-08+9 | 2026-07-31 | 2026-08-07 |   | 2026-08-21 | F | 2026-08-28 |   | Not submitted | 2026-08-07 | 2026-08-28 |
| D-24 | Hypercare report, Santa Teresa | B-24 | Aldine | Glenda Johnson | GOV-11+9 | 2026-09-04 | 2026-09-14 |   | 2026-09-25 | F | 2026-10-02 |   | Not submitted | 2026-09-14 | 2026-10-02 |
| D-25 | Closeout and final acceptance package | B-25 | Aldine | Denise Bennett | GOV-12+3 | 2026-09-18 | 2026-09-25 |   | 2026-10-08 | F | 2026-10-15 |   | Not submitted | 2026-09-25 | 2026-10-15 |
| C-01 | Test strategy | n/a | Rebecca Li | Sanjay Bowman |   | 2026-01-23 | 2026-01-30 | 1 | 2026-01-23 | A |   |   | Accepted | 2026-01-30 | 2026-01-30 |
| C-02 | Data mapping workbook | n/a | Samantha Cruz | Logan Hansen |   | 2026-01-09 | 2026-01-16 | 1 | 2026-01-09 | A |   |   | Accepted | 2026-01-16 | 2026-01-16 |
| C-03 | Change impact assessment | n/a | Scott Rios | Glenda Johnson |   | 2026-02-06 | 2026-02-13 | 1 | 2026-02-11 | A |   |   | Accepted | 2026-02-18 | 2026-02-18 |
| C-04 | Site readiness checklist, Pellicano | n/a | Scott Rios | Glenda Johnson | GOV-06+3 | 2026-06-29 | 2026-07-07 |   | 2026-07-15 | F | 2026-07-22 |   | Not submitted | 2026-07-10 | 2026-07-22 |
| C-05 | Pellicano cleanse sign-off sheet | n/a | Samantha Cruz | Glenda Johnson | DAT-04+1 | 2026-05-11 | 2026-05-18 |   | 2026-05-14 | F | 2026-05-21 |   | Not submitted | 2026-05-18 | 2026-05-21 |
| C-06 | Go-live communications plan | n/a | Scott Rios | Glenda Johnson |   | 2026-04-02 | 2026-04-10 | 1 | 2026-04-07 | A |   |   | Accepted | 2026-04-14 | 2026-04-13 |
| C-07 | Support model and RACI | n/a | Edward Novak | Glenda Johnson |   | 2026-04-17 | 2026-04-24 | 1 | 2026-04-16 | A | 2026-04-23 |   | Under review | 2026-04-24 | 2026-04-23 |
| C-08 | Disaster recovery test plan | n/a | Edward Novak | Sanjay Bowman |   | 2026-04-09 | 2026-04-16 | 1 | 2026-04-09 | A |   |   | Accepted | 2026-04-16 | 2026-04-16 |
| C-09 | Site readiness checklist, Santa Teresa | n/a | Scott Rios | Glenda Johnson | GOV-08+10 | 2026-08-03 | 2026-08-10 |   | 2026-08-24 | F | 2026-08-31 |   | Not submitted | 2026-08-10 | 2026-08-31 |

… (more columns in the original file)

**Sheet: Look-ahead**

| Look-ahead: late items, then everything due through 5/11/2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| PRJ-2511  WMS Replacement, Release 1 (Pellicano and Santa Teresa) |   |   |   |   |   |   |   |   |
| As of | 2026-04-17 |   |   |   |   |   |   |   |
| Section | Date due | ID | Item | What is due | Who | Baseline | Variance (WD) | Note |
| Late | 2026-04-21 | D-06 | Interface specification: customs entry (entry summary, pedimento) | Resubmission | Aldine | 2026-04-07 | 13 | Rev C. Pedimento table with IN and V1, and a retry rule on reject codes |
| Late | 2026-04-21 | D-09 | Configuration workbook: bonded and FTZ inventory | Decision | Glenda Johnson | 2026-04-10 | 7 | Deemed accepted 4/22 if no written decision (SOW B.2.5) |
| Late | 2026-04-24 | D-06 | Interface specification: customs entry (entry summary, pedimento) | Decision | Logan Hansen | 2026-04-07 | 13 | Drives both go-lives. Holds INT-04 and SIT cycle 2 |
| Late | 2026-04-24 | D-10 | Configuration workbook: labels and documents | Resubmission | Aldine | 2026-04-17 | 8 | Assumed date, Aldine to confirm. SSCC barcode and bonded entry number field |
| Late | 2026-04-24 | D-14 | SIT cycle 1 summary report | Decision | Rebecca Li | 2026-04-17 | 5 | Walk through open defects; closes SIT cycle 1 |
| Late | 2026-04-24 | TST-03 | SIT cycle 1 closed | Milestone complete | Rebecca Li | 2026-04-17 | 5 | On acceptance of D-14 |
| Late | 2026-04-29 | COM-03 | Payment milestone 3: configuration accepted | Milestone complete | Sanjay Bowman | 2026-04-17 | 8 | Hold any invoice until D-09 and D-10 are accepted |
| Late | 2026-04-29 | D-10 | Configuration workbook: labels and documents | Decision | Scott Rios | 2026-04-17 | 8 | Last of the five for payment milestone 3 |
| Late | 2026-04-29 | INF-04 | RF handhelds received, full order (220 units) | Milestone complete | Edward Novak | 2026-04-17 | 8 | Last 6 of 220 |
| Late | 2026-04-29 | INT-04 | Customs entry interface built and unit tested | Milestone complete | Logan Hansen | 2026-04-10 | 13 | 3 WD after D-06 is accepted |
| Late | 2026-05-05 | INT-05 | All interfaces deployed to SIT environment | Milestone complete | Logan Hansen | 2026-04-15 | 13 | 3 WD after INT-04. Customs scripts cannot start before this |
| Due | 2026-04-22 | D-18 | Key-user training pack | Decision | Scott Rios | 2026-04-24 | -2 | Received 4/15, two days early |
| Due | 2026-04-23 | C-07 | Support model and RACI | Decision | Glenda Johnson | 2026-04-24 | -1 | Submitted 4/16 |
| Due | 2026-04-29 | D-17 | UAT script pack | Submission | Aldine | 2026-05-04 | 3 | Moved from 4/24 |
| Due | 2026-05-07 | D-17 | UAT script pack | Decision | Glenda Johnson | 2026-05-04 | 3 | 5 WD review, 5/1 not counted |
| Due | 2026-05-07 | INF-05 | Handhelds staged and enrolled in device management | Milestone complete | Edward Novak | 2026-04-24 | 8 | 5 WD after the last 6 arrive |
| Due | 2026-05-08 | TRN-03 | Key-user training complete | Milestone complete | Scott Rios | 2026-05-11 | -1 | Last session, Pellicano training room |

**Sheet: Date change log**

| Date change log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| PRJ-2511  WMS Replacement, Release 1 (Pellicano and Santa Teresa) |   |   |   |   |   |   |   |   |
| As of | 2026-04-17 |   |   |   |   |   |   |   |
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
| 19 | 2026-04-17 | D-06 | Interface specification: customs entry (entry summary, pedimento) | 2026-04-14 | 2026-04-24 | 8 | Rev B returned 4/14: pedimento key table missing IN and V1, no retry rule on reject codes. Rev C due 4/21 |   |
| 20 | 2026-04-17 | D-09 | Configuration workbook: bonded and FTZ inventory | 2026-04-15 | 2026-04-21 | 4 | Glenda at the Santa Teresa audit, decision now set for 4/21 |   |
| 21 | 2026-04-17 | D-10 | Configuration workbook: labels and documents | 2026-04-20 | 2026-04-29 | 7 | Rev A returned 4/17: SSCC barcode will not scan, no bonded entry number field. Resubmission assumed 4/24 |   |
| 22 | 2026-04-17 | D-14 | SIT cycle 1 summary report | 2026-04-21 | 2026-04-24 | 3 | Aldine sent the report 4/17, planned 4/14 |   |
| 23 | 2026-04-17 | D-17 | UAT script pack | 2026-05-04 | 2026-05-07 | 3 | Aldine moved submission from 4/24 to 4/29, author on SIT defect fixes |   |
| 24 | 2026-04-17 | DAT-04 | Item and location cleanse complete, Pellicano | 2026-05-08 | 2026-05-13 | 3 | Owner reforecast on actual rate: 29,400 of 48,200 records done |   |
| 25 | 2026-04-17 | INF-03 | Wireless access point upgrade complete, Pellicano (64 APs) | 2026-04-30 | 2026-04-15 | -11 | Finished early. Last of 64 APs up 4/14, heat map clean 4/15 |   |
| 26 | 2026-04-17 | INF-04 | RF handhelds received, full order (220 units) | 2026-04-22 | 2026-04-29 | 5 | 214 of 220 received 4/16. Other 6 ship separately, due 4/29 |   |
| 27 | 2026-04-17 | INF-07 | Network and fiber circuit ready, Santa Teresa | 2026-07-10 | 2026-07-22 | 8 | Carrier gave a firm install date of 7/22; county right-of-way permit needed first |   |
| 28 | 2026-04-17 | GOV-05 | Gate 3: SIT exit, ready for UAT | 2026-05-27 | 2026-06-08 | 8 | D-06 rev B returned 4/14: customs interface reaches SIT 5/5, cycle 2 ends 5/22 |   |
| 29 | 2026-04-17 | GOV-06 | Gate 4: UAT exit | 2026-06-29 | 2026-07-10 | 8 | Same cause as GOV-05 |   |
| 30 | 2026-04-17 | GOV-07 | Go/no-go decision, Pellicano | 2026-07-13 | 2026-07-23 | 8 | Same cause as GOV-05 |   |
| 31 | 2026-04-17 | GOV-08 | Pellicano go-live (first live shift) | 2026-07-20 | 2026-08-10 | 15 | Same cause as GOV-05. Predecessors allow 7/28, so the 7/20 window is missed. Next window 8/10 |   |
| 32 | 2026-04-17 | GOV-09 | Gate 5: Pellicano hypercare exit | 2026-08-10 | 2026-08-31 | 15 | Pellicano go-live moved to 8/10 |   |
| 33 | 2026-04-17 | GOV-10 | Go/no-go decision, Santa Teresa | 2026-08-12 | 2026-09-02 | 15 | Pellicano hypercare exit moved to 8/31 |   |
| 34 | 2026-04-17 | GOV-11 | Santa Teresa go-live (first live shift) | 2026-08-24 | 2026-09-14 | 14 | Same cause as GOV-10. Predecessors allow 9/8. Next window 9/14 |   |
| 35 | 2026-04-17 | GOV-12 | Santa Teresa hypercare exit | 2026-09-15 | 2026-10-05 | 14 | Santa Teresa go-live moved to 9/14 |   |
| 36 | 2026-04-17 | GOV-13 | WHS-400 switched to read-only and hosting released | 2026-09-22 | 2026-10-12 | 14 | Same cause as GOV-12. Now after hosting term ends 9/30 |   |
| 37 | 2026-04-17 | GOV-14 | Project closeout approved | 2026-09-29 | 2026-10-19 | 14 | Same cause as GOV-12 |   |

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
