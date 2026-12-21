# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_SOW\_CLS-4471\_signed.pdf

[Open the file](inputs/Corvane_SOW_CLS-4471_signed.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Corvane Laboratory Systems, LLC   |   SOW CLS-4471   |   Confidential
Page 1
Statement of Work CLS-4471
SampleTrace LIMS implementation for Presque Bay Analytical, Inc., Erie, Pennsylvania
Effective Nov 13, 2026, under Master Subscription Agreement MSA-2026-118
1. Services
Corvane will configure, integrate and bring into production its hosted SampleTrace LIMS for the Customer's
Erie and Meadville laboratories. The work is done by a Corvane implementation lead, integration engineer,
migration analyst and trainer, remotely except for the three on-site trips in section 5.
2. Deliverables
Ref
Deliverable
Accepted by
D1
DEV, TEST and PROD tenants, US-hosted, with nightly backup and 35-day
retention
IT Manager
D2
Configured test catalog, QC rules, login, chain of custody and bottle order
workflows
LIMS Administrator
D3
Report templates: certificate of analysis, Level 2 data package, DWELR
upload file
QA Officer
D4
Sixteen instrument interfaces with parser definitions, in two waves
Laboratory Operations
Manager
D5
Data import templates, two trial loads and one production load
LIMS Administrator
D6
Standard validation scripts and support during acceptance testing
QA Officer
D7
Super-user class and six end-user sessions, with quick reference cards
Laboratory Operations
Manager
D8
Cutover support and 20 working days of priority support after go-live
Project Manager
3. Technical environment
G
SampleTrace release 9.4, browser client (Edge or Chrome, current versions). No software is installed on
user workstations.
G
Single sign-on by SAML 2.0 with the Customer's identity provider. Role-based permissions; full audit trail
of result changes with user, time and reason.
G
SampleTrace Gateway service on Customer-supplied PCs: Windows 11 Pro, 16 GB memory, two
network ports. One gateway can serve up to four instruments.
G
Gateway to tenant traffic runs over an IPsec site-to-site VPN. Data is encrypted in transit (TLS 1.2 or
later) and at rest (AES-256).
G
Supported instrument export formats: CSV, TXT, XML. Label printing by ZPL to thermal transfer printers.
G
Availability commitment for PROD is 99.5% a month. Scheduled maintenance is the first Sunday of each
month, 2 to 6 am Eastern.
4. Customer responsibilities
G
Supply an approved project plan to Corvane by Dec 4, 2026. Corvane will staff to the dates in that plan.
G
Purchase and install gateway PCs, printers and scanners.

--- page 2 of 2 ---
Corvane Laboratory Systems, LLC   |   SOW CLS-4471   |   Confidential
Page 2
G
Supply LabVault extracts in Corvane's import format. Corvane does not connect to LabVault.
G
Provide an empowered decision maker for configuration questions, with answers within two working days.
G
Write and execute the acceptance tests. Validation for accreditation purposes is the Customer's
responsibility.
5. Fees
Line
Fixed fee item
Amount
1
Project management and configuration
$52,000
2
Report templates and DWELR file
$14,000
3
Instrument interfaces, 16 at $2,750
$44,000
4
Validation and testing support
$10,000
5
Data migration
$18,000
6
Training and go-live support
$12,000
Total fixed fee
$150,000
Subscription. $624 per named user per year, 75 named users, $46,800 a year. The first year is invoiced at
go-live. No charge is made for use of the tenants before go-live.
Travel. $1,850 flat per on-site trip, three trips: requirements workshops, start of acceptance testing, and
cutover. Invoiced in the month of the trip.
6. Milestone invoices
The fixed fee is invoiced when each milestone is reached. Terms are net 30 days.
Milestone
Reached when
Share
Amount
M1
Project kickoff is complete
20%
$30,000
M2
Configuration freeze is signed
30%
$45,000
M3
Acceptance testing is signed off after retest
30%
$45,000
M4
Priority support period ends
20%
$30,000
7. Changes
Work outside sections 2 and 3 needs a signed change order. Additional interfaces are $2,750 each. If go-live
moves by more than 30 calendar days at the Customer's request, Corvane may reschedule its staff to the
next open date on its calendar.
8. Signatures
For Presque Bay Analytical, Inc.
For Corvane Laboratory Systems, LLC
Barbara Holmes, VP Operations
Signed electronically Nov 13, 2026
Authorized signatory, Contracts
Signed electronically Nov 13, 2026
```

## Instrument\_List\_2026-11-16.csv

[Open the file](inputs/Instrument_List_2026-11-16.csv) · CSV table, 2 KB

| Asset | Section | Instrument | Methods | Site | Instrument PC OS | Export format | Current result entry | Results per month (Sep 2026) | Interface wave | Gateway |
|---|---|---|---|---|---|---|---|---|---|---|
| PBA-001 | Metals | ICP-MS, Agilent 7850 | EPA 200.8, 6020B | Erie | Windows 10 | CSV | LabVault import | 9400 | 1 | GW-01 |
| PBA-002 | Metals | ICP-MS, Agilent 7800 | EPA 200.8, 6020B | Erie | Windows 10 | CSV | LabVault import | 7100 | 1 | GW-01 |
| PBA-003 | Metals | ICP-OES, Thermo iCAP PRO | EPA 200.7, 6010D | Erie | Windows 10 | CSV | Manual | 6200 | 1 | GW-01 |
| PBA-004 | Metals | Mercury analyzer, Teledyne Leeman M-7600 | EPA 245.1, 7470A | Erie | Windows 10 | CSV | Manual | 1350 | 1 | GW-02 |
| PBA-005 | Wet chemistry | Ion chromatograph, Dionex Integrion | EPA 300.0 | Erie | Windows 10 | XML | Manual | 4900 | 1 | GW-03 |
| PBA-006 | Wet chemistry | Ion chromatograph, Dionex ICS-1100 | EPA 300.0 | Erie | Windows 7 | TXT | Manual | 1700 | 1 | GW-03 |
| PBA-007 | Wet chemistry | Discrete analyzer, SEAL AQ400 | EPA 350.1, 353.2, 365.1 | Erie | Windows 10 | CSV | Manual | 5300 | 1 | GW-03 |
| PBA-008 | Wet chemistry | TOC analyzer, Shimadzu TOC-L | SM 5310B | Erie | Windows 10 | TXT | Manual | 980 | 1 | GW-04 |
| PBA-009 | Wet chemistry | Autotitrator, Metrohm | SM 2320B | Erie | Windows 10 | CSV | Manual | 1150 | 1 | GW-04 |
| PBA-010 | Organics | GC-MS, Agilent 8890/5977B (VOC-1) | EPA 524.2 | Erie | Windows 10 | CSV | Manual | 11800 | 2 | GW-05 |
| PBA-011 | Organics | GC-MS, Agilent 8890/5977B (VOC-2) | EPA 8260D | Erie | Windows 10 | CSV | Manual | 10900 | 2 | GW-05 |
| PBA-012 | Organics | GC-MS, Agilent 7890B/5977A (SVOC-1) | EPA 8270E | Erie | Windows 10 | CSV | Manual | 8600 | 2 | GW-06 |
| PBA-013 | Organics | GC-MS, Agilent 7890B/5977A (SVOC-2) | EPA 525.2 | Erie | Windows 10 | CSV | Manual | 2900 | 2 | GW-06 |
| PBA-014 | Organics | GC-ECD, Agilent 8890 | EPA 8081B, 8082A, 552.3 | Erie | Windows 10 | CSV | Manual | 3200 | 2 | GW-07 |
| PBA-015 | Organics | LC-MS/MS, SCIEX 5500+ (PFAS) | EPA 533, 537.1 | Erie | Windows 10 | TXT | Manual | 2400 | 2 | GW-07 |
| PBA-016 | Wet chemistry | Ion chromatograph, Dionex Aquion | EPA 300.0 | Meadville | Windows 10 | XML | Manual | 1250 | 2 | GW-08 |
| PBA-017 | Wet chemistry | pH meter station | SM 4500-H+ B | Erie |   |   | Manual | 1450 | Manual entry screen |   |
| PBA-018 | Wet chemistry | Turbidimeter, Hach TL2310 | EPA 180.1 | Erie |   |   | Manual | 620 | Manual entry screen |   |
| PBA-019 | Wet chemistry | Balance station, solids | SM 2540C, 2540D | Erie |   |   | Manual | 1500 | Manual entry screen |   |
| PBA-020 | Wet chemistry | BOD station, DO probe | SM 5210B | Erie |   |   | Manual | 540 | Manual entry screen |   |
| PBA-021 | Microbiology | Colilert / Quanti-Tray station | SM 9223B | Erie |   |   | Manual | 2050 | Manual entry screen |   |
| PBA-022 | Microbiology | Colilert / Quanti-Tray station | SM 9223B | Meadville |   |   | Manual | 780 | Manual entry screen |   |

## PMO-T-03\_Project\_Plan\_Template.docx

[Open the file](inputs/PMO-T-03_Project_Plan_Template.docx) · Word document, 39 KB

| **Project name**     |     |
|----------------------|-----|
| **Project no.**      |     |
| **Version and date** |     |
| **Prepared by**      |     |
| **Sponsor**          |     |
| **Approval meeting** |     |

*\[Delete all bracketed guidance before issue. Write dates as Apr 19, 2027. Draft versions are numbered 0.x; the version submitted for approval is 1.0.\]*

#### 1. Plan summary

*\[Half a page at most. What will be delivered, by when, for how much, by whom, and what the committee is asked to approve.\]*

#### 2. Objectives

*\[Objectives from the charter with baseline, target and date. Say which deliverable or work package serves each one.\]*

| **No.** | **Objective** | **Baseline** | **Target** | **Measure by** | **Served by** |
|---------|---------------|--------------|------------|----------------|---------------|
|         |               |              |            |                |               |
|         |               |              |            |                |               |

#### 3. Scope and deliverables

*\[In scope, out of scope, and the main deliverables with who accepts each.\]*

| **Deliverable** | **Accepted by** | **Acceptance basis** |
|-----------------|-----------------|----------------------|
|                 |                 |                      |
|                 |                 |                      |

#### 4. Technical approach

*\[The technologies to be used, how they fit together, environments, interfaces, data migration and security. Enough for the steering committee to follow and for technical staff to work from.\]*

#### 5. Schedule

*\[Phases and milestones with dates, the driving path, remaining float, and any work moved from its earliest date. The full task schedule goes in the workbook.\]*

| **Milestone** | **Date** | **WBS** | **Owner** |
|---------------|----------|---------|-----------|
|               |          |         |           |
|               |          |         |           |

#### 6. Staffing and responsibilities

*\[Who is on the project, their role, weekly cap, peak week and total hours. Responsibility matrix by phase: R, A, C, I, with one A in each row.\]*

| **Name** | **Role on project** | **Weekly cap (h)** | **Peak week (h)** | **Total hours** |
|----------|---------------------|--------------------|-------------------|-----------------|
|          |                     |                    |                   |                 |
|          |                     |                    |                   |                 |

#### 7. Budget and funding

*\[Cost by category and funding source, timing, contingency, headroom against the authorization. Internal labor shown separately.\]*

| **Category** | **Capital** | **Operating** | **Total** |
|--------------|-------------|---------------|-----------|
|              |             |               |           |
|              |             |               |           |

#### 8. Testing, quality and acceptance

*\[How the product will be tested and accepted. Include go/no-go criteria where there is a cutover.\]*

#### 9. Cutover and transition

*\[Cutover sequence, back-out, support after go-live, handover to operations.\]*

#### 10. Risks

*\[The risks that matter, ranked, each with a response, a trigger and one named owner.\]*

| **Rank** | **Risk** | **Likelihood** | **Impact** | **Response** | **Trigger** | **Owner** |
|----------|----------|----------------|------------|--------------|-------------|-----------|
|          |          |                |            |              |             |           |
|          |          |                |            |              |             |           |

#### 11. Communication and governance

*\[Meetings, reports, decision rights.\]*

| **What** | **Audience** | **When** | **Owner** |
|----------|--------------|----------|-----------|
|          |              |          |           |
|          |              |          |           |

#### 12. Change control

*\[Tolerances and how changes are requested, decided and recorded.\]*

#### 13. Assumptions and open items

*\[Assumptions the plan rests on. Open items with owner and date.\]*

| **Open item** | **Owner** | **Due** |
|---------------|-----------|---------|
|               |           |         |
|               |           |         |

#### 14. Approval

| **Name** | **Role** | **Signature** | **Date** |
|----------|----------|---------------|----------|
|          |          |               |          |
|          |          |               |          |

## PRJ-26-014\_Cost\_Inputs.xlsx

[Open the file](inputs/PRJ-26-014_Cost_Inputs.xlsx) · Excel workbook, 8 KB

**Sheet: Cost lines**

| PRJ-26-014 LIMS Replacement: cost inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Y. Pena, Nov 18, 2026. Delivered prices, tax included. Contingency and internal labor are not on this sheet. |   |   |   |   |   |   |   |
| Line | Item | Source | Qty | Unit cost (\$) | Amount (\$) | Funding | When invoiced or incurred |
| C-01 | Corvane fixed fee: project management and configuration | Corvane SOW CLS-4471, line 1 | 1 | 52000 | 52000 | Capital | SOW milestones |
| C-02 | Corvane fixed fee: report templates and DWELR file | SOW line 2 | 1 | 14000 | 14000 | Capital | SOW milestones |
| C-03 | Corvane fixed fee: instrument interfaces | SOW line 3 | 16 | 2750 | 44000 | Capital | SOW milestones |
| C-04 | Corvane fixed fee: validation and testing support | SOW line 4 | 1 | 10000 | 10000 | Capital | SOW milestones |
| C-05 | Corvane fixed fee: data migration | SOW line 5 | 1 | 18000 | 18000 | Operating | SOW milestones |
| C-06 | Corvane fixed fee: training and go-live support | SOW line 6 | 1 | 12000 | 12000 | Operating | SOW milestones |
| C-07 | SampleTrace subscription, year 1, 75 named users | SOW section 5 | 75 | 624 | 46800 | Operating | Go-live |
| C-08 | Corvane travel, flat rate per trip | SOW section 5 | 3 | 1850 | 5550 | Operating | Trip 1 with 1.2 (Dec), trip 2 at start of 6.3, trip 3 with 7.1 |
| C-09 | Gateway PCs, small form factor | Quote Q-88213, Nov 12, 2026 | 8 | 940 | 7520 | Capital | On delivery (finish of 2.3) |
| C-10 | Label printers, thermal transfer | Quote Q-88213 | 7 | 1285 | 8995 | Capital | On delivery |
| C-11 | Barcode scanners, 2D | Quote Q-88213 | 18 | 310 | 5580 | Capital | On delivery |
| C-12 | Labels and ribbons, starting stock | Quote Q-88213 | 1 | 860 | 860 | Capital | On delivery |
| C-13 | Network drops, Meadville | Quote Q-88213 | 4 | 275 | 1100 | Capital | On delivery |
| C-14 | Freight and setup | Quote Q-88213 | 1 | 640 | 640 | Capital | On delivery |
| C-15 | Bench overtime during parallel run, hours | D. Martinez, 160 h at overtime premium rate | 160 | 44.5 | 7120 | Operating | As worked, evenly over the 10 days of 6.7 |
| C-16 | LabVault read-only archive license, one time | LabVault letter, Oct 30, 2026 | 1 | 4200 | 4200 | Operating | At finish of 7.4 |

## PRJ-26-014\_Planning\_Session\_Notes\_2026-11-17.docx

[Open the file](inputs/PRJ-26-014_Planning_Session_Notes_2026-11-17.docx) · Word document, 40 KB

PRJ-26-014 LIMS Replacement. Tuesday, Nov 17, 2026, 8:30 to 12:15, Erie training room. Notes by Agnieszka Foster.

Present: Ethan Anderson, Noah Robertson, Agnieszka Foster, Danielle Martinez, Judith Fontenot, Hannah Whitfield, Alexis Henderson (first hour). Corvane joined by phone for items 1 and 3.

#### 1. Estimates

- Task list, durations, predecessors and hours went through line by line. Result is Task Estimates r3. Everyone agreed to the numbers for their own people.

- Durations are working days. Hours are spread evenly over the task. Once a task starts it runs through; we do not split tasks.

- Weekly caps in r3 are what each manager can release. Danielle: "These are ceilings, not targets."

- Judith is on leave Feb 22 to 26. No deputy for QA, so nothing that needs her can run that week.

- Super-users are four bench analysts, one each from metals, organics, wet chemistry and microbiology. Danielle will name them by Dec 4. The 32 hours is for the four together.

#### 2. Cutover

- Judith and Hannah worked through the calendar. Two weekends are usable: Apr 16 to 18 and May 14 to 16. Other weekends run into the DWELR deadline on the 10th, month-end invoicing, or the Corvane release calendar.

- Plan on April. May is the fallback.

- Go/no-go meeting is the Wednesday before the cutover weekend. The committee will meet specially for it.

- LabVault login closes Friday noon. Samples arriving after that are received on paper chain of custody and logged into the new system on Monday. Micro samples go on test as they arrive.

- If we have to back out, LabVault is still there with Friday's data. The decision to back out is Barbara's and has to be made by Sunday 4 pm.

- Hannah sends clients a notice at least 30 days ahead of go-live.

#### 3. Technology

- SampleTrace is hosted by Corvane. Three tenants: DEV, TEST, PROD. Configuration moves DEV to TEST to PROD by package, never by hand in PROD.

- Sign-in through our Microsoft Entra ID with multi-factor. No local accounts except one break-glass admin held by Noah.

- Instrument PCs do not touch the internet. They write to a gateway PC on the instrument subnet, and the gateway sends to SampleTrace over a site-to-site VPN. Eight gateways cover the 16 instruments; see the instrument list for which goes where.

- The ICS-1100 runs on a Windows 7 PC that Dionex will not upgrade. It stays isolated behind GW-03.

- Migration is by CSV extract from the LabVault SQL Server database, loaded with Corvane's import tool. Two trial loads. Reconcile record counts and a 200-sample spot check.

#### 4. Testing and go/no-go criteria

- UAT is run by the super-users against scripts Judith approves. Severity 1 = cannot report; 2 = workaround needed; 3 = cosmetic.

- Agreed go/no-go criteria: no open severity 1 or 2 defects; parallel run agrees on at least 99.5% of results; a DWELR test file accepted by DEP; revised SOPs and QA manual signed; at least 95% of users trained; migration reconciliation signed.

#### 5. Risks raised

| **Raised by** | **Risk**                                               | **Discussion**                                                                                                |
|---------------|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Noah          | Gateway PCs or printers arrive late                    | Supplier quotes three to four weeks. Wave 1 cannot start without them. Order the day requirements are signed. |
| Agnieszka     | She is on most of the configuration and migration work | Nobody else knows the LabVault tables. Noah can cover simple extracts only.                                   |
| Judith        | Validation gets squeezed if testing runs late          | She will not sign SOPs against a system that is still changing.                                               |
| Danielle      | Parallel run means double entry for the bench          | Overtime is in the budget. She wants it for the parallel run only.                                            |
| Hannah        | Report layouts change and clients object               | Show the new certificate of analysis to the ten largest clients in February.                                  |
| Judith        | DEP rejects the new DWELR file                         | Send a test file during UAT, not after.                                                                       |
| Noah          | Old result data is dirty                               | Duplicate client IDs known. Two trial loads should find the rest.                                             |
| Ethan         | Missing the April weekend                              | Next one is May 14 to 16, a week before beach season.                                                         |

#### 6. Communication

- Project team: Tuesdays 10:00, 30 minutes, with Corvane.

- Ethan and Barbara: Thursdays, 15 minutes.

- Written status to the steering committee the Monday before each monthly meeting.

- Lab staff: five minutes at the Monday bench meeting in each section, given by the super-user.

#### 7. Still open

| **Item**                                                                            | **Who**           | **By**       |
|-------------------------------------------------------------------------------------|-------------------|--------------|
| Name the four super-users                                                           | Danielle Martinez | Dec 4, 2026  |
| Corvane to name its implementation lead, integration engineer and migration analyst | Corvane           | Kickoff      |
| Retention period for the LabVault archive                                           | Judith Fontenot   | Jan 29, 2027 |
| List of ten largest clients for the report preview                                  | Hannah Whitfield  | Jan 15, 2027 |

## PRJ-26-014\_Project\_Charter.docx

[Open the file](inputs/PRJ-26-014_Project_Charter.docx) · Word document, 40 KB

| **Project**            | LIMS Replacement                                                                          |
|------------------------|-------------------------------------------------------------------------------------------|
| **Project no.**        | PRJ-26-014                                                                                |
| **Sponsor**            | Barbara Holmes, VP Operations                                                             |
| **Project manager**    | Ethan Anderson, Project Management Office                                                 |
| **Steering committee** | Barbara Holmes (chair), Alexis Henderson, Yasmin Pena, Danielle Martinez, Judith Fontenot |
| **Status**             | Approved by the steering committee Oct 22, 2026                                           |

#### 1. Why we are doing this

Presque Bay Analytical runs its Erie laboratory and Meadville satellite on LabVault 6.2, installed in 2011 on a Windows Server 2012 R2 machine that no longer receives security updates. The vendor ends all LabVault support on June 30, 2027. Four in five results are still keyed or pasted in by hand, reports are assembled in Excel, and the monthly drinking water file to DEP is built by one person. Turnaround and revised reports are the two things clients complain about most.

The project replaces LabVault with a hosted laboratory information management system (LIMS), connects the instruments that produce most of our data, and retires the old server.

#### 2. Objectives and measures

| **No.** | **Objective**                       | **Baseline (Sep 2026)**       | **Target**                                     | **Measure by**                      |
|---------|-------------------------------------|-------------------------------|------------------------------------------------|-------------------------------------|
| O1      | Put all client work on the new LIMS | 0% of work orders             | 100% of new work orders logged in the new LIMS | Go-live, no later than Apr 19, 2027 |
| O2      | Cut manual result entry             | 81% of monthly results        | 10% or less                                    | End of hypercare                    |
| O3      | Shorten drinking water turnaround   | Median 6.8 business days      | 5.0 business days                              | Aug 31, 2027                        |
| O4      | Reduce revised reports              | 2.6% of reports issued        | 1.0% or less                                   | Aug 31, 2027                        |
| O5      | Clean DWELR submissions to DEP      | 14 rejected records a quarter | 2 or fewer a quarter                           | Quarter ending Sep 30, 2027         |
| O6      | Retire LabVault                     | In production                 | Data archived read-only, server off            | Jun 30, 2027                        |

#### 3. Scope

##### In scope

- Configuration of sample login, chain of custody, bottle orders, test catalog, QC rules, report templates and the DWELR upload file

- Interfaces to 16 instruments in Erie and Meadville

- Migration of clients, projects and five years of results from LabVault

- Validation, SOP and QA manual revisions, training of all 74 users

- Gateway PCs, label printers and scanners

- Read-only archive of LabVault data and shutdown of the server

##### Out of scope

- Client web portal (to be considered for 2028)

- Accounting system integration; invoicing stays on the current monthly export

- Interfaces to pH, turbidity, balance, BOD and Colilert stations, which stay on manual entry screens

- Replacement of any analytical instrument

- Courier routing

#### 4. Funding and tolerances

| **Source**                   | **Authorized** |
|------------------------------|----------------|
| Capital request CR-26-031    | \$162,000      |
| Operating, LIMS project line | \$105,000      |
| Total authorization          | \$267,000      |

- The authorization covers external costs plus a contingency of 10% of external costs. The sponsor holds the contingency; the project manager asks for it in writing.

- Internal labor is tracked and reported at loaded rates. Home departments fund it and it does not draw on the authorization.

- The project manager may approve changes that move no milestone by more than 5 working days and cost no more than \$5,000 in total. Anything larger, and any change to the go-live date, goes to the steering committee.

#### 5. Constraints

- Results for regulated drinking water samples are due to DEP through DWELR by the 10th of the following month. No month may be missed.

- Beach and bathing water season starts the week of May 24, 2027 and roughly doubles microbiology volume through Labor Day. The system must be stable before then.

- Our accreditation requires validated software and current SOPs before client data is reported from the new system.

- The laboratory keeps receiving and analyzing samples throughout. Holding times do not move for the project.

#### 6. Governance

The steering committee meets on the first Thursday of each month. It approves the project plan, the go/no-go decision, and changes outside the project manager's tolerance. The project plan is due to the committee for its Dec 3, 2026 meeting. Work starts Dec 7, 2026.

#### 7. Approval

| **Name**         | **Role**                            | **Signed**   |
|------------------|-------------------------------------|--------------|
| Barbara Holmes   | Sponsor                             | Oct 22, 2026 |
| Alexis Henderson | Director, Project Management Office | Oct 22, 2026 |
| Yasmin Pena      | Controller                          | Oct 22, 2026 |

## PRJ-26-014\_Task\_Estimates\_r3.xlsx

[Open the file](inputs/PRJ-26-014_Task_Estimates_r3.xlsx) · Excel workbook, 16 KB

**Sheet: Tasks**

| PRJ-26-014 LIMS Replacement: task estimates r3 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Agreed at the planning session Nov 17, 2026. Duration 0 = milestone. LOE = level of effort. |   |   |   |   |   |   |
| WBS | Task | Phase | Duration (working days) | Predecessors (finish to start) | Owner | Note |
| 1.1 | Kickoff with Corvane; confirm roles, calendar, shared site | Initiation and management | 2 |   | E. Anderson |   |
| 1.2 | Requirements confirmation workshops (4 lab sections, QA, client services) | Initiation and management | 8 | 1.1 | E. Anderson |   |
| 1.3 | Requirements baseline signed | Initiation and management | 0 | 1.2 | J. Fontenot |   |
| 1.4 | Project management and status reporting | Initiation and management | LOE |   | E. Anderson | Runs from start of 1.1 to finish of 7.5, hours spread evenly |
| 2.1 | Provision DEV, TEST and PROD tenants | Environment and hardware | 5 | 1.1 | Corvane | Corvane does the work; Noah checks access |
| 2.2 | Single sign-on, security roles, site VPN to gateway subnet | Environment and hardware | 6 | 2.1 | N. Robertson |   |
| 2.3 | Order and receive gateway PCs, label printers, scanners | Environment and hardware | 20 | 1.3 | N. Robertson | Lead time. Order goes out the day after 1.3 |
| 2.4 | Install and test hardware, Erie and Meadville | Environment and hardware | 5 | 2.2, 2.3 | N. Robertson | Erie first, then Meadville |
| 3.1 | Clean up and configure test catalog (214 active test codes) | Configuration | 18 | 1.3, 2.1 | A. Foster | Retired codes are not carried over (there are 61) |
| 3.2 | Configure QC rules, control limits and data qualifiers | Configuration | 10 | 3.1 | J. Fontenot |   |
| 3.3 | Configure login, chain of custody and bottle orders | Configuration | 8 | 3.1 | H. Whitfield |   |
| 3.4 | Build report templates and DWELR upload file | Configuration | 14 | 3.2 | A. Foster | Certificate of analysis, Level 2 data package, DWELR file |
| 3.5 | Configuration freeze | Configuration | 0 | 3.3, 3.4 | E. Anderson | Nothing changes in configuration after this without a change request |
| 4.1 | Wave 1 interfaces (9 instruments) | Instrument interfaces | 10 | 2.4, 3.1 | N. Robertson | See instrument list |
| 4.2 | Wave 2 interfaces (7 instruments) | Instrument interfaces | 10 | 4.1 | N. Robertson | See instrument list |
| 4.3 | Interface verification, hand check against raw data | Instrument interfaces | 4 | 4.2 | D. Martinez |   |
| 5.1 | Extract and map legacy data (clients, projects, 5 years of results) | Data migration | 10 | 3.1 | A. Foster |   |
| 5.2 | Trial migration 1 and reconciliation | Data migration | 8 | 5.1 | A. Foster |   |
| 5.3 | Trial migration 2 and sign-off | Data migration | 4 | 5.2, 3.5 | A. Foster | Loads into frozen configuration |
| 6.1 | Write validation protocol and UAT scripts | Validation and training | 8 | 3.2 | J. Fontenot | Corvane supplies standard scripts to start from |
| 6.2 | Super-user training | Validation and training | 3 | 3.5 | A. Foster |   |
| 6.3 | User acceptance and validation testing | Validation and training | 10 | 3.5, 4.3, 5.3, 6.1, 6.2 | J. Fontenot | Includes DWELR test file to DEP |
| 6.4 | Fix, retest and UAT sign-off | Validation and training | 5 | 6.3 | J. Fontenot |   |
| 6.5 | Revise SOPs and QA manual | Validation and training | 15 | 3.5 | J. Fontenot | 14 SOPs and 3 QA manual sections |
| 6.6 | End-user training (6 sessions, 74 users) | Validation and training | 8 | 6.4, 6.2 | A. Foster | 5 sessions Erie, 1 Meadville |
| 6.7 | Parallel run, both systems | Validation and training | 10 | 6.4 | D. Martinez | Overtime is budgeted for this task only |
| 6.8 | Assemble readiness package | Validation and training | 1 | 6.5, 6.6, 6.7 | E. Anderson |   |
| 6.9 | Go/no-go meeting | Validation and training | 0 | 6.8 | B. Holmes | Wednesday before the cutover weekend |
| 7.1 | Cutover weekend (Fri to Sun) | Cutover and close | 1 | 6.9 | N. Robertson | Fri to Sun, see session notes for the two weekends. Counts as 1 working day (Fri) |
| 7.2 | Go-live | Cutover and close | 0 | 7.1 | B. Holmes | Monday after cutover weekend |
| 7.3 | Hypercare | Cutover and close | 20 | 7.2 | A. Foster | Starts on go-live day |
| 7.4 | Archive legacy data read-only; retire legacy server | Cutover and close | 5 | 7.3 | N. Robertson |   |
| 7.5 | Lessons learned and closeout | Cutover and close | 3 | 7.4 | E. Anderson |   |

**Sheet: Hours**

| Internal effort by task, hours |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Corvane effort is in the fixed fee and is not tracked here. |   |   |   |   |   |   |   |   |   |
| WBS | Task | Anderson | Robertson | Foster | Martinez | Fontenot | Whitfield | Super-users (4) | Task total |
| 1.1 | Kickoff with Corvane; confirm roles, calendar, shared site | 6 | 2 | 4 | 2 | 2 | 2 |   | 18 |
| 1.2 | Requirements confirmation workshops (4 lab sections, QA, client services) | 16 |   | 20 | 8 | 8 | 6 | 24 | 82 |
| 1.3 | Requirements baseline signed |   |   |   |   |   |   |   | 0 |
| 1.4 | Project management and status reporting | 150 |   |   |   |   |   |   | 150 |
| 2.1 | Provision DEV, TEST and PROD tenants |   | 3 |   |   |   |   |   | 3 |
| 2.2 | Single sign-on, security roles, site VPN to gateway subnet |   | 10 | 4 |   |   |   |   | 14 |
| 2.3 | Order and receive gateway PCs, label printers, scanners | 2 | 4 |   |   |   |   |   | 6 |
| 2.4 | Install and test hardware, Erie and Meadville |   | 10 | 4 |   |   |   |   | 14 |
| 3.1 | Clean up and configure test catalog (214 active test codes) |   |   | 64 | 12 |   |   | 36 | 112 |
| 3.2 | Configure QC rules, control limits and data qualifiers |   |   | 20 |   | 14 |   | 8 | 42 |
| 3.3 | Configure login, chain of custody and bottle orders |   |   | 16 |   |   | 12 |   | 28 |
| 3.4 | Build report templates and DWELR upload file |   |   | 28 |   | 10 | 6 |   | 44 |
| 3.5 | Configuration freeze |   |   |   |   |   |   |   | 0 |
| 4.1 | Wave 1 interfaces (9 instruments) |   | 10 | 10 |   |   |   | 18 | 38 |
| 4.2 | Wave 2 interfaces (7 instruments) |   | 10 | 10 |   |   |   | 14 | 34 |
| 4.3 | Interface verification, hand check against raw data |   |   | 4 | 6 |   |   | 16 | 26 |
| 5.1 | Extract and map legacy data (clients, projects, 5 years of results) |   | 4 | 24 |   |   |   |   | 28 |
| 5.2 | Trial migration 1 and reconciliation |   |   | 16 |   |   | 4 |   | 20 |
| 5.3 | Trial migration 2 and sign-off |   |   | 10 |   |   | 3 |   | 13 |
| 6.1 | Write validation protocol and UAT scripts | 4 |   |   | 3 | 12 |   |   | 19 |
| 6.2 | Super-user training |   |   | 6 |   |   |   | 16 | 22 |
| 6.3 | User acceptance and validation testing | 10 |   | 24 | 8 | 16 | 6 | 56 | 120 |
| 6.4 | Fix, retest and UAT sign-off | 4 |   | 14 |   | 6 |   | 12 | 36 |
| 6.5 | Revise SOPs and QA manual |   |   |   | 9 | 18 |   | 9 | 36 |
| 6.6 | End-user training (6 sessions, 74 users) |   |   | 16 |   |   | 4 | 12 | 32 |
| 6.7 | Parallel run, both systems |   |   | 24 | 10 | 8 | 4 | 40 | 86 |
| 6.8 | Assemble readiness package | 6 |   |   |   | 2 |   |   | 8 |
| 6.9 | Go/no-go meeting |   |   |   |   |   |   |   | 0 |
| 7.1 | Cutover weekend (Fri to Sun) | 12 | 16 | 20 | 6 | 6 | 6 |   | 66 |
| 7.2 | Go-live |   |   |   |   |   |   |   | 0 |
| 7.3 | Hypercare | 16 | 12 | 64 | 12 | 8 | 12 | 40 | 164 |
| 7.4 | Archive legacy data read-only; retire legacy server |   | 8 | 8 |   |   |   |   | 16 |
| 7.5 | Lessons learned and closeout | 10 |   | 2 | 2 | 2 | 2 |   | 18 |
|   | Total | 236 | 89 | 412 | 78 | 112 | 67 | 301 | 1295 |

**Sheet: Team**

| Project team, weekly caps and loaded rates |   |   |   |   |   |
|---|---|---|---|---|---|
| Caps are per calendar week and are not reduced for holiday weeks. Cutover weekend (7.1) hours are outside the caps and are taken back as comp time. |   |   |   |   |   |
| Name | Position | Role on project | Weekly cap (h) | Loaded rate (\$/h) | Leave |
| Ethan Anderson | Project Manager | Project manager | 20 | 62 |   |
| Noah Robertson | IT Manager | Technical lead: infrastructure, security, interfaces | 12 | 68 |   |
| Agnieszka Foster | LIMS Administrator | Configuration and data migration lead | 28 | 49 |   |
| Danielle Martinez | Laboratory Operations Manager | Lab operations lead | 8 | 64 |   |
| Judith Fontenot | QA Officer | Validation and QA lead | 12 | 61 | Feb 22 to 26, 2027 |
| Hannah Whitfield | Client Services Manager | Login, reports and client communication lead | 8 | 52 |   |
| Super-users (4 bench analysts) | Metals, organics, wet chemistry, microbiology | Testing, training support, parallel run | 32 | 38 |   |

**Sheet: Calendar**

| Working calendar |   |   |
|---|---|---|
| Monday to Friday, less the company holidays below. |   |   |
| Date | Day | Holiday |
| 2026-12-24 | Thursday | Christmas Eve |
| 2026-12-25 | Friday | Christmas Day |
| 2027-01-01 | Friday | New Year's Day |
| 2027-03-26 | Friday | Good Friday |
| 2027-05-31 | Monday | Memorial Day |
| 2027-07-05 | Monday | Independence Day (observed) |

## Pena\_Funding\_Release\_2026-11-18.eml

[Open the file](inputs/Pena_Funding_Release_2026-11-18.eml) · email, 2 KB

```
From: Yasmin Pena <yasmin.pena@presquebayanalytical.com>
To: Ethan Anderson <ethan.anderson@presquebayanalytical.com>
Cc: Alexis Henderson <alexis.henderson@presquebayanalytical.com>, Barbara Holmes <barbara.holmes@presquebayanalytical.com>
Date: Wed, 18 Nov 2026 11:02:17 -0500
Subject: PRJ-26-014 funding release and how to show it

Ethan,

Funding for the LIMS project, for your plan. Cost lines are in the workbook I sent with this (PRJ-26-014_Cost_Inputs.xlsx).

Authorized
  Capital, CR-26-031:            $162,000
  Operating, LIMS project line:  $105,000

Released
  For spending through Dec 31, 2026:  $25,000 capital, $10,000 operating
  Balance of both:                    Jan 4, 2027

How I need it shown

1. By month, by funding source, in the month the invoice is issued or the cost is incurred. Not when we pay.

2. Corvane bills the fixed fee by milestone, not by line. Split every milestone invoice between capital and operating in the same proportion as the fee lines in the SOW.

3. The subscription is billed once for the first year, at go-live. Charge the full year to the project. I will handle the prepaid side.

4. Data migration, training, travel, overtime and the subscription are operating. Please do not move any of them to capital to make a number fit.

5. Contingency is 10% of external cost, worked separately for capital and operating. Show it as its own line with no month against it. It counts against the authorization.

6. Internal labor at loaded rates goes below the line as a memo total. Departments carry it.

Show headroom for each source, not only the total.

Yasmin Pena
Controller
Presque Bay Analytical, Inc.
2210 West 23rd Street, Erie, PA 16506
```
