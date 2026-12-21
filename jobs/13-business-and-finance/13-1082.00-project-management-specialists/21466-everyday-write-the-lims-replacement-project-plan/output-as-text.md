# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PRJ-26-014\_Project\_Plan\_v1.0.docx

[Open the file](output/PRJ-26-014_Project_Plan_v1.0.docx) · Word document, 336 KB

| **Project name**     | LIMS Replacement                                           |
|----------------------|------------------------------------------------------------|
| **Project no.**      | PRJ-26-014                                                 |
| **Version and date** | 1.0, Nov 24, 2026                                          |
| **Prepared by**      | Ethan Anderson, Project Manager, Project Management Office |
| **Sponsor**          | Barbara Holmes, VP Operations                              |
| **Approval meeting** | Steering committee, Dec 3, 2026                            |

#### 1. Plan summary

This project replaces LabVault, our current system, with SampleTrace, a laboratory information management system (LIMS) that Corvane hosts for us. It connects 16 instruments, brings over five years of results, trains all 74 users and shuts LabVault down. Work starts Dec 7, 2026. **Go-live is Monday, Apr 19, 2027**, and the project closes May 26, 2027. External cost is \$238,365, or \$262,202 with contingency, against \$267,000 authorized. Ethan Anderson runs it with five department leads, four bench analysts (the super-users) and Corvane.

| **Question**                                                     | **Answer**                                                                                                                                                                                                                                                                           |
|------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **How many working days are in hand before the April go/no-go?** | **3 working days.** The last preparation finishes Apr 8, 2027; the meeting is Apr 14, 2027. One part of the work has none to spare: configuration must finish by Feb 19, 2027, the last working day before Judith Fontenot's leave. One day late there uses up all 3. See section 5. |
| **What happens if we miss the April weekend?**                   | Go-live moves four weeks to May 17, 2027, one week before beach season. Corvane's signed statement of work (SOW) lists no extra fee for the move. LabVault would be off Jun 21, 2027, seven working days before its support ends. No later weekend has been found. See section 5.    |
| **Does the money fit?**                                          | **Yes, in both sources, after 10% contingency.** Capital has \$2,835 left of \$162,000. Operating has \$1,963 left of \$105,000. See section 7.                                                                                                                                      |

**The committee is asked to approve** this plan as version 1.0, a special go/no-go meeting on Wednesday, Apr 14, 2027, and May 14 to 16, 2027 as the fallback weekend.

#### 2. Objectives

The WBS numbers (such as 7.2) are task numbers. The full task list is in the workbook, on the Schedule sheet.

| **No.** | **Objective**                       | **Baseline**                  | **Target**                                     | **Measure by**                      | **Served by**                                  |
|---------|-------------------------------------|-------------------------------|------------------------------------------------|-------------------------------------|------------------------------------------------|
| O1      | Put all client work on the new LIMS | 0% of work orders             | 100% of new work orders logged in the new LIMS | Go-live, Apr 19, 2027               | D1, D2, D8; cutover and go-live (7.1, 7.2)     |
| O2      | Cut manual result entry             | 81% of monthly results        | 10% or less                                    | May 14, 2027, end of hypercare      | D4; interfaces (4.1 to 4.3)                    |
| O3      | Shorten drinking water turnaround   | Median 6.8 business days      | 5.0 business days                              | Aug 31, 2027                        | D3, D4; report templates (3.4), interfaces     |
| O4      | Reduce revised reports              | 2.6% of reports issued        | 1.0% or less                                   | Aug 31, 2027                        | D2, D3; QC rules (3.2), report templates (3.4) |
| O5      | Clean DWELR submissions to DEP      | 14 rejected records a quarter | 2 or fewer a quarter                           | Quarter ending Sep 30, 2027         | D3, D6; DWELR file (3.4), DEP test file (6.3)  |
| O6      | Retire LabVault                     | In production                 | Data archived read-only, server off            | Jun 30, 2027 (planned May 21, 2027) | D5; archive and shutdown (7.4)                 |

DWELR is the monthly drinking water file we send to DEP. Hypercare is the 20 working days of extra support after go-live.

O1 allows go-live no later than Apr 19, 2027, so the plan meets it on the last day. O2 is within reach: on September 2026 volumes, the stations that stay on manual entry produce 6,940 of 86,070 results a month, or 8.1%. O3, O4 and O5 are measured after the project closes, so someone must own them from May 26, 2027 (open item 10).

#### 3. Scope and deliverables

**In scope**

- Setup of sample login, chain of custody, bottle orders, test catalog (214 active codes), QC rules, report templates and the DWELR file

- Interfaces to 16 instruments in Erie and Meadville

- Clients, projects and five years of results moved from LabVault

- Validation, revised SOPs and QA manual, and training for all 74 users

- Eight gateway PCs, seven label printers and 18 barcode scanners

- A read-only archive of LabVault data, and shutdown of its server

**Out of scope**

- Client web portal (to be considered for 2028)

- Accounting system link; invoicing stays on the monthly export

- Interfaces to pH, turbidity, balance, BOD and Colilert stations, which use manual entry screens

- Replacing any instrument; courier routing

D1 to D8 are Corvane's deliverables and their acceptors under the signed SOW. P1 to P3 are ours.

| **Deliverable**                                                                | **Accepted by**   | **Acceptance basis**                                                                |
|--------------------------------------------------------------------------------|-------------------|-------------------------------------------------------------------------------------|
| D1 DEV, TEST and PROD tenants, US-hosted                                       | Noah Robertson    | All three reachable by Dec 15, 2026; nightly backup with 35-day retention confirmed |
| D2 Test catalog, QC rules, login, chain of custody and bottle orders           | Agnieszka Foster  | Configuration freeze signed Feb 19, 2027                                            |
| D3 Report templates: certificate of analysis, Level 2 data package, DWELR file | Judith Fontenot   | Templates pass acceptance testing; DEP accepts the DWELR test file                  |
| D4 16 instrument interfaces, in two waves                                      | Danielle Martinez | Hand check against raw data complete Mar 2, 2027                                    |
| D5 Import templates, two trial loads, one production load                      | Agnieszka Foster  | Record counts reconciled and 200-sample spot check passed, each load                |
| D6 Validation scripts and testing support                                      | Judith Fontenot   | Acceptance testing signed off Mar 23, 2027                                          |
| D7 Super-user class, six end-user sessions, quick reference cards              | Danielle Martinez | Sessions complete Apr 5, 2027; 71 of 74 users or more trained                       |
| D8 Cutover support and 20 working days of priority support                     | Ethan Anderson    | Support delivered through May 14, 2027                                              |
| P1 Gateway PCs, printers and scanners installed                                | Noah Robertson    | Installed and tested at both sites by Jan 27, 2027                                  |
| P2 14 revised SOPs and three QA manual sections                                | Judith Fontenot   | Signed by Apr 6, 2027                                                               |
| P3 LabVault archive and server shutdown                                        | Judith Fontenot   | Archive readable, retention period applied, server off May 21, 2027                 |

#### 4. Technical approach

SampleTrace runs at Corvane and opens in Edge or Chrome, so nothing is installed on users' workstations. Results leave the instrument PCs as files, pass through a gateway PC, and reach SampleTrace over an encrypted link.

(picture: Diagram: 16 instrument PCs send files to 8 gateway PCs, which send to SampleTrace over a site-to-site VPN. LabVault data is loaded with the Corvane import tool. 74 users sign in with a browser through Entra ID.)

**Environments.** Corvane hosts three separate copies (tenants) of SampleTrace release 9.4. Changes are built in DEV, proven in TEST and then moved to PROD as a package. Nobody edits PROD by hand.

**Interfaces.** An interface reads an instrument's export file (CSV, TXT or XML) and puts the results in SampleTrace, so nobody types them. Corvane writes the file definitions; Noah connects the instruments; the section super-user checks results by hand against raw data before anyone relies on them.

| **Gateway** | **Wave and dates**             | **Section and site**     | **Instruments**                                                          |
|-------------|--------------------------------|--------------------------|--------------------------------------------------------------------------|
| GW-01       | Wave 1, Jan 28 to Feb 10, 2027 | Metals, Erie             | ICP-MS 7850 (PBA-001), ICP-MS 7800 (PBA-002), ICP-OES iCAP PRO (PBA-003) |
| GW-02       | Wave 1, Jan 28 to Feb 10, 2027 | Metals, Erie             | Mercury M-7600 (PBA-004)                                                 |
| GW-03       | Wave 1, Jan 28 to Feb 10, 2027 | Wet chemistry, Erie      | IC Integrion (PBA-005), IC ICS-1100 (PBA-006), AQ400 (PBA-007)           |
| GW-04       | Wave 1, Jan 28 to Feb 10, 2027 | Wet chemistry, Erie      | TOC-L (PBA-008), Metrohm autotitrator (PBA-009)                          |
| GW-05       | Wave 2, Feb 11 to Feb 24, 2027 | Organics, Erie           | GC-MS VOC-1 (PBA-010), GC-MS VOC-2 (PBA-011)                             |
| GW-06       | Wave 2, Feb 11 to Feb 24, 2027 | Organics, Erie           | GC-MS SVOC-1 (PBA-012), GC-MS SVOC-2 (PBA-013)                           |
| GW-07       | Wave 2, Feb 11 to Feb 24, 2027 | Organics, Erie           | GC-ECD 8890 (PBA-014), LC-MS/MS PFAS (PBA-015)                           |
| GW-08       | Wave 2, Feb 11 to Feb 24, 2027 | Wet chemistry, Meadville | IC Aquion (PBA-016)                                                      |

**Gateways.** Each is a Windows 11 Pro PC with 16 GB of memory and two network ports, one on the instrument subnet. One gateway can serve four instruments, so all eight have room. Labels print by ZPL to thermal transfer printers.

**Moving the data.** Agnieszka extracts clients, projects and five years of results from the LabVault SQL Server database as CSV files. They load through Corvane's import tool. There are two trial loads before the real one. Each load is checked by record count and by a 200-sample spot check. Corvane does not connect to LabVault.

**Security.** Users sign in through Microsoft Entra ID (SAML 2.0) with multi-factor authentication, and see only what their role needs. The one local account is an emergency administrator held by Noah. Instrument PCs do not touch the internet. Traffic runs over an IPsec VPN and is encrypted in transit (TLS 1.2 or later) and at rest (AES-256). Every result change is logged with user, time and reason. The Dionex ICS-1100 runs on a Windows 7 PC that Dionex will not upgrade, so it stays isolated behind GW-03.

**Availability.** Corvane commits to 99.5% a month for PROD. Its maintenance window is the first Sunday of each month, 2 to 6 am, which misses both cutover weekends.

#### 5. Schedule

| **Phase**                     | **Starts**   | **Finishes** | **Lead**         |
|-------------------------------|--------------|--------------|------------------|
| 1\. Initiation and management | Dec 7, 2026  | May 26, 2027 | Ethan Anderson   |
| 2\. Environment and hardware  | Dec 9, 2026  | Jan 27, 2027 | Noah Robertson   |
| 3\. Configuration             | Dec 21, 2026 | Feb 19, 2027 | Agnieszka Foster |
| 4\. Instrument interfaces     | Jan 28, 2027 | Mar 2, 2027  | Noah Robertson   |
| 5\. Data migration            | Jan 28, 2027 | Feb 26, 2027 | Agnieszka Foster |
| 6\. Validation and training   | Feb 2, 2027  | Apr 14, 2027 | Judith Fontenot  |
| 7\. Cutover and close         | Apr 16, 2027 | May 26, 2027 | Ethan Anderson   |

Milestones. M1 to M4 are the points at which Corvane invoices.

| **Milestone**                                             | **Date**           | **WBS** | **Owner**         |
|-----------------------------------------------------------|--------------------|---------|-------------------|
| Work starts                                               | Dec 7, 2026        | 1.1     | Ethan Anderson    |
| Kickoff complete (M1, \$30,000)                           | Dec 8, 2026        | 1.1     | Ethan Anderson    |
| Requirements signed                                       | Dec 18, 2026       | 1.3     | Judith Fontenot   |
| Gateway PCs, printers and scanners received               | Jan 20, 2027       | 2.3     | Noah Robertson    |
| Configuration freeze (M2, \$45,000)                       | Feb 19, 2027       | 3.5     | Ethan Anderson    |
| Trial migration 2 signed off                              | Feb 26, 2027       | 5.3     | Agnieszka Foster  |
| Interfaces verified                                       | Mar 2, 2027        | 4.3     | Danielle Martinez |
| Acceptance testing starts                                 | Mar 3, 2027        | 6.3     | Judith Fontenot   |
| Acceptance testing signed off after retest (M3, \$45,000) | Mar 23, 2027       | 6.4     | Judith Fontenot   |
| Parallel run ends                                         | Apr 7, 2027        | 6.7     | Danielle Martinez |
| Readiness package complete                                | Apr 8, 2027        | 6.8     | Ethan Anderson    |
| Go/no-go meeting                                          | Apr 14, 2027       | 6.9     | Barbara Holmes    |
| Cutover weekend                                           | Apr 16 to 18, 2027 | 7.1     | Noah Robertson    |
| Go-live                                                   | Apr 19, 2027       | 7.2     | Barbara Holmes    |
| Priority support and hypercare end (M4, \$30,000)         | May 14, 2027       | 7.3     | Agnieszka Foster  |
| LabVault archived, server off                             | May 21, 2027       | 7.4     | Noah Robertson    |
| Project closed                                            | May 26, 2027       | 7.5     | Ethan Anderson    |

(picture: Gantt chart of all tasks from Dec 7, 2026 to May 26, 2027 with the driving path in red, float in light blue and the week of Judith Fontenot's leave shaded.)

##### Working days in hand: 3

The readiness package is finished on Thursday, Apr 8, 2027. The go/no-go meeting is Wednesday, Apr 14, 2027. The days between are Apr 9, 12 and 13, 2027.

**What sets the date.** The driving path is the chain of tasks with the least room. It is kickoff, requirements, hardware delivery (Jan 20, 2027), hardware installation, the two interface waves, interface checks, acceptance testing, fixes, parallel run and readiness package. A day lost anywhere on that chain is a day lost from the 3. All 3 are usable: with hardware 3 days late, the remaining tasks still reach Apr 13, 2027 inside every cap and outside Judith's leave, provided SOP revision starts one day later, on Mar 17.

**What float means.** Float is how many working days a task can slip before April is missed. Float is shared: if one task uses it, the tasks after it have less.

**The tightest point: Feb 19, 2027.** Judith is on leave Feb 22 to 26, 2027 and has no deputy. The test catalog (3.1), QC rules (3.2) and report templates (3.4) run one after another and end on Feb 19, 2027. On paper each has 6 days of float. In practice they have none, because Judith's part of 3.4 cannot run during her leave. If 3.4 is one day late, the freeze moves to Mar 1, 2027 at the earliest and all 3 days are gone. If it is two days late, April is missed. The workbook shows float both ways; work to the lower number.

##### What was moved, and why

Two tasks were moved from their earliest dates to keep everyone under the weekly cap and to respect Judith's leave. Both moves are inside float. Neither changes the driving path or the go/no-go date, and no r3 duration or hour was changed.

| **Task**                        | **Earliest start** | **Planned dates**                     | **Why it moved**                                                                                                                                                                                                                                      | **Float left**  |
|---------------------------------|--------------------|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| 5.1 Extract and map legacy data | Jan 19, 2027       | Jan 28 to Feb 10, 2027 (moved 7 days) | At the earliest dates Agnieszka would work 30.8 hours in the week of Jan 18 and 34.4 in the week of Jan 25, against a cap of 28. Her highest week is now 27.2.                                                                                        | 5 days (was 12) |
| 6.5 Revise SOPs and QA manual   | Feb 22, 2027       | Mar 16 to Apr 6, 2027 (moved 16 days) | The earliest start falls in Judith's leave. Starting right after it would put her at 14 hours in the week of Mar 8, against a cap of 12, because acceptance testing also needs her. Mar 16 is the first date that fits. Her highest week is now 11.6. | 4 days (was 20) |

Moving 5.1 carries two tasks with it: trial migration 1 (5.2) starts Feb 11, 2027 instead of Feb 2, 2027, and trial migration 2 (5.3) starts Feb 23, 2027 instead of Feb 22, 2027. Each still has 5 days of float.

##### If we miss the April weekend

Only two weekends work: Apr 16 to 18 and May 14 to 16, 2027. The others run into the DWELR deadline on the 10th, month-end invoicing or Corvane's release calendar. We miss April if acceptance testing starts later than Mar 8, 2027, or if the committee says no on Apr 14, 2027.

| **Event**                                                    | **April (plan)**   | **May (fallback)** |
|--------------------------------------------------------------|--------------------|--------------------|
| Go/no-go meeting                                             | Apr 14, 2027       | May 12, 2027       |
| Cutover weekend                                              | Apr 16 to 18, 2027 | May 14 to 16, 2027 |
| Go-live                                                      | Apr 19, 2027       | May 17, 2027       |
| Hypercare ends                                               | May 14, 2027       | Jun 14, 2027       |
| LabVault archived, server off                                | May 21, 2027       | Jun 21, 2027       |
| Working days left before LabVault support ends, Jun 30, 2027 | 27                 | 7                  |
| Project closed                                               | May 26, 2027       | Jun 24, 2027       |

- **The laboratory.** Beach season starts the week of May 24, 2027 and roughly doubles microbiology volume. Go-live would be one week before it, so most of hypercare would fall in the busiest weeks. The charter asks for a stable system before then.

- **Objectives.** O1 (go-live by Apr 19, 2027) would be missed. O6 (LabVault retired by Jun 30, 2027) would still be met, with 7 working days to spare instead of 27.

- **Cost.** The SOW lists no fee for the move. \$48,650 of subscription and travel moves from April to May, and \$34,200 of other cost from May to June. Both sources still fit. Project management adds 25 hours (\$1,563) of internal labor. A repeat of the parallel run would add \$7,120 of overtime, which is more than the operating headroom and would need contingency.

- **Corvane.** The move is 28 calendar days. Past 30 days, Corvane may put its staff on other work (SOW section 7).

- **Clients.** They need a new 30-day notice by Apr 16, 2027, two days after the April go/no-go meeting.

- **After May.** No third weekend has been identified. Missing both means running client work on LabVault with no vendor support from Jul 1, 2027, unless the committee finds another date.

#### 6. Staffing and responsibilities

Caps are the most hours each manager can release in a calendar week. They are ceilings, not targets. Nobody exceeds a cap in any week.

| **Name**          | **Role on project**                                  | **Weekly cap (h)** | **Peak week (h)**     | **Total hours** |
|-------------------|------------------------------------------------------|--------------------|-----------------------|-----------------|
| Ethan Anderson    | Project manager                                      | 20                 | 18.3 (week of Dec 7)  | 236             |
| Noah Robertson    | Technical lead: infrastructure, security, interfaces | 12                 | 8.8 (week of Jan 25)  | 89              |
| Agnieszka Foster  | Configuration and data migration lead                | 28                 | 27.2 (week of Jan 25) | 412             |
| Danielle Martinez | Lab operations lead                                  | 8                  | 8.0 (week of Mar 29)  | 78              |
| Judith Fontenot   | Validation and QA lead                               | 12                 | 11.6 (week of Mar 15) | 112             |
| Hannah Whitfield  | Login, reports and client communication lead         | 8                  | 6.0 (week of Jan 18)  | 67              |
| Super-users (4)   | Testing, training support, parallel run              | 32                 | 30.5 (week of Mar 29) | 301             |
| **Total**         |                                                      |                    |                       | **1,295**       |

The 32-hour cap for super-users is for the four together: one each from metals, organics, wet chemistry and microbiology. Peak weeks leave out the 66 hours of the cutover weekend, which r3 places outside the caps and which people take back as comp time. Totals include them. Danielle is exactly at her cap in the week of Mar 29, 2027, and Agnieszka is within an hour of hers in the week of Jan 25.

**Corvane** supplies an implementation lead, an integration engineer, a migration analyst and a trainer. They work remotely except for three trips: requirements workshops (Dec 9 to 18, 2026), start of acceptance testing (Mar 3, 2027) and cutover (Apr 16 to 18, 2027).

##### Who does what

R = does the work. A = answers for the result; one per row, and may also do work. C = is asked first. I = is told.

| **Phase**                     | **Barbara** | **Ethan** | **Noah** | **Agnieszka** | **Danielle** | **Judith** | **Hannah** | **Super-users** | **Corvane** |
|-------------------------------|-------------|-----------|----------|---------------|--------------|------------|------------|-----------------|-------------|
| 1\. Initiation and management | I           | **A**     | C        | R             | R            | R          | R          | R               | R           |
| 2\. Environment and hardware  | I           | R         | **A**    | R             | I            | I          | I          | I               | R           |
| 3\. Configuration             | I           | C         | C        | **A**         | R            | R          | R          | R               | R           |
| 4\. Instrument interfaces     | I           | I         | **A**    | R             | R            | C          | I          | R               | R           |
| 5\. Data migration            | I           | I         | R        | **A**         | C            | C          | R          | I               | R           |
| 6\. Validation and training   | I           | R         | C        | R             | R            | **A**      | R          | R               | R           |
| Go/no-go decision (6.9)       | **A**       | R         | C        | C             | C            | C          | C          | I               | C           |
| 7\. Cutover and close         | C           | **A**     | R        | R             | R            | R          | R          | R               | R           |

Agnieszka leads super-user and end-user training inside phase 6. The committee as a whole makes the go/no-go decision; Barbara chairs it.

##### What each lab section does, and when

| **Section**             | **What to expect**                                                                                                                                                                     | **Dates**                                                                                     |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| **All sections**        | Super-user gives a five-minute update at the Monday bench meeting. Every user attends one of six training sessions (five in Erie, one in Meadville).                                   | Mondays from Dec 7, 2026. Training Mar 24 to Apr 5, 2027.                                     |
| **All sections**        | Parallel run: enter results in LabVault and in SampleTrace. Overtime is available for this task only, 160 hours in total.                                                              | Mar 24 to Apr 7, 2027                                                                         |
| **All sections**        | LabVault login closes at noon on Friday. Later samples are received on paper chain of custody and logged into SampleTrace on Monday. From Monday, new work goes into SampleTrace only. | Apr 16 and Apr 19, 2027                                                                       |
| **Metals**              | Four instruments are connected (wave 1).                                                                                                                                               | Jan 28 to Feb 10, 2027                                                                        |
| **Wet chemistry, Erie** | Five instruments are connected (wave 1). The pH, turbidity, balance and BOD stations use manual entry screens.                                                                         | Jan 28 to Feb 10, 2027                                                                        |
| **Organics**            | Six instruments are connected (wave 2).                                                                                                                                                | Feb 11 to Feb 24, 2027                                                                        |
| **Microbiology**        | Colilert stations in both labs use manual entry screens. Samples that arrive over cutover weekend go on test as they arrive.                                                           | Apr 16 to 18, 2027                                                                            |
| **Meadville**           | One gateway, printers and network drops are installed after Erie. The ion chromatograph is connected in wave 2.                                                                        | Installed by Jan 27, 2027. Wave 2 Feb 11 to Feb 24, 2027.                                     |
| **Super-users**         | Own training first, then hand checks of interface results, then acceptance testing.                                                                                                    | Training Feb 22 to Feb 24, 2027. Checks Feb 25 to Mar 2, 2027. Testing Mar 3 to Mar 16, 2027. |

#### 7. Budget and funding

##### Does the money fit? Yes, in both sources

| **Category**                                   | **Capital**   | **Operating** | **Total**     |
|------------------------------------------------|---------------|---------------|---------------|
| Corvane fixed fee                              | \$120,000     | \$30,000      | \$150,000     |
| Gateway PCs, printers, scanners, network drops | \$24,695      | \$0           | \$24,695      |
| SampleTrace subscription, year 1               | \$0           | \$46,800      | \$46,800      |
| Corvane travel, three trips                    | \$0           | \$5,550       | \$5,550       |
| Bench overtime, parallel run                   | \$0           | \$7,120       | \$7,120       |
| LabVault archive license                       | \$0           | \$4,200       | \$4,200       |
| **External cost**                              | **\$144,695** | **\$93,670**  | **\$238,365** |
| Contingency, 10%                               | \$14,470      | \$9,367       | \$23,837      |
| **Total with contingency**                     | **\$159,165** | **\$103,037** | **\$262,202** |
| Authorized                                     | \$162,000     | \$105,000     | \$267,000     |
| **Headroom**                                   | **\$2,835**   | **\$1,963**   | **\$4,798**   |

Headroom is what is left after the cost lines and the full contingency are counted. It is small in both sources, so a change can fit the total and still not fit its own source. No operating cost has been moved to capital.

##### By month and funding source

Costs are shown in the month Corvane or the supplier invoices, or the month the cost is incurred, not when we pay.

| **Source** | **Dec 2026** | **Jan 2027** | **Feb 2027** | **Mar 2027** | **Apr 2027** | **May 2027** | **Total**     |
|------------|--------------|--------------|--------------|--------------|--------------|--------------|---------------|
| Capital    | \$24,000     | \$24,695     | \$36,000     | \$36,000     | \$0          | \$24,000     | \$144,695     |
| Operating  | \$7,850      | \$0          | \$9,000      | \$14,410     | \$52,210     | \$10,200     | \$93,670      |
| **Total**  | **\$31,850** | **\$24,695** | **\$45,000** | **\$50,410** | **\$52,210** | **\$34,200** | **\$238,365** |

**Corvane's fixed fee** is \$150,000, billed at the four milestones in section 5. Each invoice is split 80% capital and 20% operating, the same split as the fee lines in the SOW. December holds M1 and the first trip. January is the hardware, invoiced on delivery. April holds the first year of the subscription, \$46,800, billed at go-live and charged in full to the project.

**December release.** \$25,000 of capital and \$10,000 of operating money is released for spending through Dec 31, 2026. The plan spends \$24,000 and \$7,850. The rest of both sources is released Jan 4, 2027.

**The hardware order needs a decision by Dec 18, 2026.** The \$24,695 order goes out Dec 21, 2026, before the rest of the capital is released, and only \$1,000 of released capital is left. It is invoiced in January, so December spending stays inside the release, but the order itself commits the money. Yasmin Pena is asked to confirm the order may go out (open item 2). If it waits for Jan 4, 2027, delivery slips seven working days and April is missed. The last order date that keeps April is Dec 28, 2026.

**Contingency** is 10% of external cost, worked separately for each source and rounded to the whole dollar. It has no month because it is not planned spending. Barbara Holmes holds it, and the project manager asks for it in writing.

**Memo: internal labor** is 1,295 hours, or \$67,618 at loaded rates. Departments carry it. It is not in the figures above and does not draw on the authorization.

#### 8. Testing, quality and acceptance

**Acceptance testing (6.3), Mar 3 to Mar 16, 2027.** Also called UAT. The four super-users run scripts that Judith has approved, in TEST, on the frozen configuration. Each problem gets a severity: 1 = we cannot report; 2 = a workaround is needed; 3 = cosmetic. Corvane fixes, super-users retest, and Judith signs off by Mar 23, 2027.

**DEP test file.** Judith sends DEP a DWELR test file in the first week of testing, no later than Mar 9, 2027, so that there is time to correct and resend it.

**Parallel run (6.7), Mar 24 to Apr 7, 2027.** The bench enters results in both systems for 10 working days and the two are compared.

**Procedures (6.5).** Our accreditation requires validated software and current SOPs before we report client data. Judith signs the SOPs only after testing is signed off on Mar 23, 2027.

The committee uses these six criteria at the go/no-go meeting on Apr 14, 2027. All six must be met.

| **Go/no-go criterion**                           | **Evidence**                                                    | **In hand by** | **Owner**         |
|--------------------------------------------------|-----------------------------------------------------------------|----------------|-------------------|
| No open severity 1 or 2 defects                  | Defect list at sign-off and on the day of the readiness package | Apr 8, 2027    | Judith Fontenot   |
| Parallel run agrees on at least 99.5% of results | Comparison report                                               | Apr 7, 2027    | Danielle Martinez |
| DWELR test file accepted by DEP                  | DEP acceptance notice                                           | Apr 7, 2027    | Judith Fontenot   |
| Revised SOPs and QA manual signed                | 14 SOPs and three QA manual sections, signed                    | Apr 6, 2027    | Judith Fontenot   |
| At least 95% of users trained                    | Attendance record: 71 of 74 users or more                       | Apr 5, 2027    | Agnieszka Foster  |
| Migration reconciliation signed                  | Record counts and 200-sample spot check from trial migration 2  | Feb 26, 2027   | Agnieszka Foster  |

#### 9. Cutover and transition

| **When**                          | **What happens**                                                                                                                      | **Who**                                           |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
| By Mar 19, 2027                   | Notice to clients, at least 30 days ahead of go-live. Testing is not yet signed off, so it says the date will be confirmed on Apr 14. | Hannah Whitfield                                  |
| Fri, Apr 9, 2027                  | March DWELR file sent to DEP from LabVault. The 10th is a Saturday.                                                                   | Judith Fontenot                                   |
| Wed, Apr 14, 2027                 | Go/no-go meeting. If yes, staff and Corvane are told the same day.                                                                    | Barbara Holmes                                    |
| Fri, Apr 16, 2027, noon           | LabVault login closes. Later samples are received on paper chain of custody. Microbiology samples go on test as they arrive.          | Danielle Martinez                                 |
| Fri, Apr 16 to Sat, Apr 17, 2027  | Final LabVault extract, then production load into PROD                                                                                | Agnieszka Foster                                  |
| Sat, Apr 17 to Sun, Apr 18, 2027  | Record counts reconciled and 200-sample spot check. Interfaces, labels, sign-in and reports checked.                                  | Agnieszka Foster, Noah Robertson, Judith Fontenot |
| Sun, Apr 18, 2027, before 4:00 pm | Results go to Barbara, who decides to continue or back out                                                                            | Barbara Holmes                                    |
| Mon, Apr 19, 2027                 | Go-live. Weekend samples are logged first, then new work.                                                                             | Hannah Whitfield                                  |

**Backing out.** Until 4:00 pm on Sunday we can go back. LabVault still holds everything entered through Friday noon. We would reopen its login, log the weekend's paper samples there on Monday and use the May weekend. After that, problems are fixed in SampleTrace during hypercare; there is no planned way back.

**Support after go-live.** Hypercare runs Apr 19 to May 14, 2027. Staff go first to their section super-user, then to Agnieszka, then to Corvane, whose priority support covers the same 20 working days. The April DWELR file, due May 10, 2027, is the first from the new system and falls inside this period.

**Handover.** From May 17, 2027 Agnieszka runs SampleTrace as LIMS Administrator and Noah looks after gateways, sign-in and the VPN. Noah archives LabVault read-only and switches off the server by May 21, 2027. Lessons learned and closeout run May 24 to May 26, 2027.

#### 10. Risks

Ranked by what most threatens the April date, the DEP deadline or the money.

| **Rank** | **Risk**                                                                       | **Likelihood** | **Impact** | **Response**                                                                                                                                     | **Trigger**                                                              | **Owner**         |
|----------|--------------------------------------------------------------------------------|----------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|-------------------|
| 1        | Gateway PCs or printers arrive late. Wave 1 cannot start without them.         | Medium         | High       | Order Dec 21, 2026. Ask the supplier for a ship date in writing and for gateways GW-01 to GW-04 first. Invoice date no earlier than Jan 4, 2027. | No ship date by Jan 8, 2027, or order approval not given by Dec 18, 2026 | Noah Robertson    |
| 2        | Configuration runs into Judith's leave and the freeze slips past Feb 19, 2027. | Medium         | High       | Judith reviews each template as it is finished, DWELR file first. Progress checked every Tuesday.                                                | Test catalog not finished Jan 18, or QC rules not finished Feb 1, 2027   | Agnieszka Foster  |

… (the rest is in the original file)

## PRJ-26-014\_Project\_Plan\_Workbook\_v1.0.xlsx

[Open the file](output/PRJ-26-014_Project_Plan_Workbook_v1.0.xlsx) · Excel workbook, 108 KB

**Sheet: Summary**

| PRJ-26-014 LIMS Replacement: plan workbook, version 1.0 |   |   |
|---|---|---|
| Supports the project plan of Nov 24, 2026. Every figure on this sheet is read from the sheets behind it. |   |   |
| Three questions |   |   |
| Working days in hand before the April go/no-go | 3 | Readiness package finishes Apr 8, 2027. The go/no-go meeting is Apr 14, 2027. Days in hand are the working days between the two. |
| Days to spare on configuration before Judith's leave | 0 | 3.1, 3.2 and 3.4 must finish by Feb 19. One day late moves the freeze to Mar 1 at the earliest and uses all the days in hand. |
| Go-live if the April weekend is missed | 2027-05-17 | See the sheet "If April is missed". |
| Capital headroom, after 10% contingency | 2835 | Against \$162,000 authorized under CR-26-031. |
| Operating headroom, after 10% contingency | 1963 | Against \$105,000 authorized on the LIMS project line. |
| Key dates |   |   |
| Kickoff complete (Corvane M1) | 2026-12-08 | WBS 1.1 |
| Requirements signed | 2026-12-18 | WBS 1.3 |
| Hardware received | 2027-01-20 | WBS 2.3 |
| Configuration freeze (Corvane M2) | 2027-02-19 | WBS 3.5 |
| UAT signed off (Corvane M3) | 2027-03-23 | WBS 6.4 |
| Readiness package complete | 2027-04-08 | WBS 6.8 |
| Go/no-go meeting | 2027-04-14 | WBS 6.9 |
| Go-live | 2027-04-19 | WBS 7.2 |
| Hypercare ends (Corvane M4) | 2027-05-14 | WBS 7.3 |
| LabVault archived, server off | 2027-05-21 | WBS 7.4 |
| Project closed | 2027-05-26 | WBS 7.5 |
| Money |   |   |
| External cost, capital | 144695 |   |
| External cost, operating | 93670 |   |
| External cost, total | 238365 |   |
| Total with contingency | 262202 |   |
| Authorized | 267000 |   |
| Headroom, both sources | 4798 |   |
| Memo: internal labor at loaded rates | 67618 | Departments carry it. Not counted against the authorization. |
| Checks |   |   |
| Nobody is over the weekly cap in any week | OK |   |
| No task that needs Judith runs during her leave | OK |   |
| Planned hours equal r3 hours, every person | OK |   |
| Monthly capital spending adds up to the capital cost lines | OK |   |
| Monthly operating spending adds up to the operating cost lines | OK |   |
| December spending is inside the release, both sources | OK |   |
| Both sources have headroom after contingency | OK |   |
| Readiness package is finished before the go/no-go meeting | OK |   |
| Sheets |   |   |
| Schedule | Start, finish, predecessors, float and what was moved |   |
| Gantt | The schedule as a chart |   |
| Weekly hours | Hours per person per week against caps |   |
| Budget | By month and funding source; by category; internal labor memo |   |
| If April is missed | Dates, margins and monthly budget for the May 14 to 16 weekend |   |
| Hours detail | Workings: person, task, week |   |
| Team and calendar | Inputs: caps, rates, leave, holidays, fixed dates |   |
| r3 hours | Inputs: agreed hours |   |
| Cost lines | Inputs: controller's cost lines and SOW milestones |   |

**Sheet: Schedule**

| Task schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working days are Monday to Friday less company holidays. Float = working days a task can slip before the Apr 14, 2027 go/no-go meeting is missed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Float with leave applied = the same measure, with no work that needs Judith Fontenot allowed in the week of Feb 22 to 26, 2027. Where the two differ, work to the lower number. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blue = input. Dates are formulas: change a duration or an entered delay and everything after it moves. The links are in the date formulas, so editing the Predecessors text alone changes nothing. Columns P to V are workings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WBS | Task | Owner | Duration (working days) | Predecessors | Earliest start | Planned start | Planned finish | Latest finish | Float (days) | Float with Judith's leave applied (days) | On the driving path | Days moved from earliest start | What was moved, and notes | Earliest finish | Delay entered (days) |
| Initiation and management |   |   |   |   |   | 2026-12-07 | 2027-05-26 |   |   |   |   |   |   |   |   |
| 1.1 | Kickoff with Corvane; confirm roles, calendar, shared site | Ethan Anderson | 2 | - | 2026-12-07 | 2026-12-07 | 2026-12-08 | 2026-12-11 | 3 | 0 | Yes | 0 |   | 2026-12-08 | 0 |
| 1.2 | Requirements confirmation workshops (4 lab sections, QA, client services) | Ethan Anderson | 8 | 1.1 | 2026-12-09 | 2026-12-09 | 2026-12-18 | 2026-12-23 | 3 | 0 | Yes | 0 |   | 2026-12-18 | 0 |
| 1.3 | Requirements baseline signed | Judith Fontenot | 0 | 1.2 | 2026-12-18 | 2026-12-18 | 2026-12-18 | 2026-12-23 | 3 | 0 | Yes | 0 |   | 2026-12-18 |   |
| 1.4 | Project management and status reporting | Ethan Anderson | LOE | - | 2026-12-07 | 2026-12-07 | 2027-05-26 |   | - | - | - | 0 | Runs from start of 1.1 to finish of 7.5. No float of its own. | 2027-05-26 |   |
| Environment and hardware |   |   |   |   |   | 2026-12-09 | 2027-01-27 |   |   |   |   |   |   |   |   |
| 2.1 | Provision DEV, TEST and PROD tenants | Corvane | 5 | 1.1 | 2026-12-09 | 2026-12-09 | 2026-12-15 | 2026-12-30 | 9 | 3 |   | 0 | Corvane does the work. Noah checks access. | 2026-12-15 | 0 |
| 2.2 | Single sign-on, security roles, site VPN to gateway subnet | Noah Robertson | 6 | 2.1 | 2026-12-16 | 2026-12-16 | 2026-12-23 | 2027-01-25 | 20 | 20 |   | 0 |   | 2026-12-23 | 0 |
| 2.3 | Order and receive gateway PCs, label printers, scanners | Noah Robertson | 20 | 1.3 | 2026-12-21 | 2026-12-21 | 2027-01-20 | 2027-01-25 | 3 | 3 | Yes | 0 | Supplier lead time. Order goes out Dec 21, 2026, the working day after 1.3. | 2027-01-20 | 0 |
| 2.4 | Install and test hardware, Erie and Meadville | Noah Robertson | 5 | 2.2, 2.3 | 2027-01-21 | 2027-01-21 | 2027-01-27 | 2027-02-01 | 3 | 3 | Yes | 0 | Erie first, then Meadville. | 2027-01-27 | 0 |
| Configuration |   |   |   |   |   | 2026-12-21 | 2027-02-19 |   |   |   |   |   |   |   |   |
| 3.1 | Clean up and configure test catalog (214 active test codes) | Agnieszka Foster | 18 | 1.3, 2.1 | 2026-12-21 | 2026-12-21 | 2027-01-18 | 2027-01-26 | 6 | 0 |   | 0 | 214 active test codes. 61 retired codes are not carried over. | 2027-01-18 | 0 |
| 3.2 | Configure QC rules, control limits and data qualifiers | Judith Fontenot | 10 | 3.1 | 2027-01-19 | 2027-01-19 | 2027-02-01 | 2027-02-09 | 6 | 0 |   | 0 |   | 2027-02-01 | 0 |
| 3.3 | Configure login, chain of custody and bottle orders | Hannah Whitfield | 8 | 3.1 | 2027-01-19 | 2027-01-19 | 2027-01-28 | 2027-03-01 | 22 | 22 |   | 0 |   | 2027-01-28 | 0 |
| 3.4 | Build report templates and DWELR upload file | Agnieszka Foster | 14 | 3.2 | 2027-02-02 | 2027-02-02 | 2027-02-19 | 2027-03-01 | 6 | 0 |   | 0 | Must finish by Feb 19, the last working day before Judith's leave. Certificate of analysis, Level 2 data package, DWELR file. | 2027-02-19 | 0 |
| 3.5 | Configuration freeze | Ethan Anderson | 0 | 3.3, 3.4 | 2027-02-19 | 2027-02-19 | 2027-02-19 | 2027-03-01 | 6 | 6 |   | 0 | Nothing changes in configuration after this without a change request. | 2027-02-19 |   |
| Instrument interfaces |   |   |   |   |   | 2027-01-28 | 2027-03-02 |   |   |   |   |   |   |   |   |
| 4.1 | Wave 1 interfaces (9 instruments) | Noah Robertson | 10 | 2.4, 3.1 | 2027-01-28 | 2027-01-28 | 2027-02-10 | 2027-02-15 | 3 | 3 | Yes | 0 | 9 instruments, gateways GW-01 to GW-04. | 2027-02-10 | 0 |
| 4.2 | Wave 2 interfaces (7 instruments) | Noah Robertson | 10 | 4.1 | 2027-02-11 | 2027-02-11 | 2027-02-24 | 2027-03-01 | 3 | 3 | Yes | 0 | 7 instruments, gateways GW-05 to GW-08. | 2027-02-24 | 0 |
| 4.3 | Interface verification, hand check against raw data | Danielle Martinez | 4 | 4.2 | 2027-02-25 | 2027-02-25 | 2027-03-02 | 2027-03-05 | 3 | 3 | Yes | 0 |   | 2027-03-02 | 0 |
| Data migration |   |   |   |   |   | 2027-01-28 | 2027-02-26 |   |   |   |   |   |   |   |   |
| 5.1 | Extract and map legacy data (clients, projects, 5 years of results) | Agnieszka Foster | 10 | 3.1 | 2027-01-19 | 2027-01-28 | 2027-02-10 | 2027-02-17 | 5 | 5 |   | 7 | Moved 7 days inside its float. At the earliest date Agnieszka would have worked 30.8 h in the week of Jan 18 and 34.4 h in the week of Jan 25 against a cap of 28. She now peaks at 27.2 h. | 2027-02-01 | 7 |
| 5.2 | Trial migration 1 and reconciliation | Agnieszka Foster | 8 | 5.1 | 2027-02-02 | 2027-02-11 | 2027-02-22 | 2027-03-01 | 5 | 5 |   | 7 | Follows 5.1. | 2027-02-11 | 0 |
| 5.3 | Trial migration 2 and sign-off | Agnieszka Foster | 4 | 5.2, 3.5 | 2027-02-22 | 2027-02-23 | 2027-02-26 | 2027-03-05 | 5 | 5 |   | 1 | Follows 5.2. Loads into the frozen configuration. | 2027-02-25 | 0 |
| Validation and training |   |   |   |   |   | 2027-02-02 | 2027-04-14 |   |   |   |   |   |   |   |   |
| 6.1 | Write validation protocol and UAT scripts | Judith Fontenot | 8 | 3.2 | 2027-02-02 | 2027-02-02 | 2027-02-11 | 2027-03-05 | 16 | 6 |   | 0 | Starts from Corvane's standard scripts. | 2027-02-11 | 0 |
| 6.2 | Super-user training | Agnieszka Foster | 3 | 3.5 | 2027-02-22 | 2027-02-22 | 2027-02-24 | 2027-03-05 | 7 | 7 |   | 0 |   | 2027-02-24 | 0 |
| 6.3 | User acceptance and validation testing | Judith Fontenot | 10 | 3.5, 4.3, 5.3, 6.1, 6.2 | 2027-03-03 | 2027-03-03 | 2027-03-16 | 2027-03-19 | 3 | 3 | Yes | 0 | Includes the DWELR test file to DEP. | 2027-03-16 | 0 |
| 6.4 | Fix, retest and UAT sign-off | Judith Fontenot | 5 | 6.3 | 2027-03-17 | 2027-03-17 | 2027-03-23 | 2027-03-29 | 3 | 3 | Yes | 0 |   | 2027-03-23 | 0 |
| 6.5 | Revise SOPs and QA manual | Judith Fontenot | 15 | 3.5 | 2027-02-22 | 2027-03-16 | 2027-04-06 | 2027-04-12 | 4 | 4 |   | 16 | Moved 16 days inside its float. Judith is on leave Feb 22 to 26; after that, 6.5 and 6.3 together would put her at 14 h in the week of Mar 8 against a cap of 12. Mar 16 is the first date that fits. 14 SOPs and 3 QA manual sections. | 2027-03-12 | 16 |
| 6.6 | End-user training (6 sessions, 74 users) | Agnieszka Foster | 8 | 6.4, 6.2 | 2027-03-24 | 2027-03-24 | 2027-04-05 | 2027-04-12 | 5 | 5 |   | 0 | 5 sessions in Erie, 1 in Meadville. | 2027-04-05 | 0 |
| 6.7 | Parallel run, both systems | Danielle Martinez | 10 | 6.4 | 2027-03-24 | 2027-03-24 | 2027-04-07 | 2027-04-12 | 3 | 3 | Yes | 0 | Overtime is budgeted for this task only. | 2027-04-07 | 0 |
| 6.8 | Assemble readiness package | Ethan Anderson | 1 | 6.5, 6.6, 6.7 | 2027-04-08 | 2027-04-08 | 2027-04-08 | 2027-04-13 | 3 | 3 | Yes | 0 | Finish of this task to the go/no-go meeting is the time in hand. | 2027-04-08 | 0 |
| 6.9 | Go/no-go meeting | Barbara Holmes | 0 | 6.8 | 2027-04-14 | 2027-04-14 | 2027-04-14 | 2027-04-14 | 0 | 0 | Fixed date | 0 | Fixed: Wednesday before the cutover weekend. | 2027-04-14 |   |
| Cutover and close |   |   |   |   |   | 2027-04-16 | 2027-05-26 |   |   |   |   |   |   |   |   |
| 7.1 | Cutover weekend (Fri to Sun) | Noah Robertson | 1 | 6.9 | 2027-04-16 | 2027-04-16 | 2027-04-16 | 2027-04-16 | 0 | 0 | Fixed date | 0 | Fixed: Fri Apr 16 to Sun Apr 18, 2027. Counts as 1 working day (Friday). | 2027-04-16 |   |
| 7.2 | Go-live | Barbara Holmes | 0 | 7.1 | 2027-04-19 | 2027-04-19 | 2027-04-19 | 2027-04-19 | 0 | 0 | Fixed date | 0 | Fixed: Monday after the cutover weekend. | 2027-04-19 |   |
| 7.3 | Hypercare | Agnieszka Foster | 20 | 7.2 | 2027-04-19 | 2027-04-19 | 2027-05-14 | 2027-05-14 | 0 | 0 | After go-live | 0 | Starts on go-live day. Float after go-live is measured to the planned close. | 2027-05-14 |   |
| 7.4 | Archive legacy data read-only; retire legacy server | Noah Robertson | 5 | 7.3 | 2027-05-17 | 2027-05-17 | 2027-05-21 | 2027-05-21 | 0 | 0 | After go-live | 0 | LabVault vendor support ends Jun 30, 2027. | 2027-05-21 | 0 |
| 7.5 | Lessons learned and closeout | Ethan Anderson | 3 | 7.4 | 2027-05-24 | 2027-05-24 | 2027-05-26 | 2027-05-26 | 0 | 0 | After go-live | 0 |   | 2027-05-26 | 0 |

… (more columns in the original file)

**Sheet: Gantt**

| Gantt chart |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One column per weekday. Bars are drawn from the dates on the Schedule sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Driving path |   |   |   |   |   |   |   |
|   |   |   |   |   | 46363 | 46364 | 46365 | 46366 | 46367 | 46370 | 46371 | 46372 | 46373 | 46374 | 46377 |
|   |   |   |   |   | 2026-12-01 |   |   |   |   |   |   |   |   |   |   |
| WBS | Task | Owner | Start | Finish | 2026-12-07 |   |   |   |   | 2026-12-14 |   |   |   |   | 2026-12-21 |
| Initiation and management |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.1 | Kickoff with Corvane; confirm roles, calendar, shared site | Ethan Anderson | 2026-12-07 | 2026-12-08 |   |   |   |   |   |   |   |   |   |   |   |
| 1.2 | Requirements confirmation workshops (4 lab sections, QA, client services) | Ethan Anderson | 2026-12-09 | 2026-12-18 |   |   |   |   |   |   |   |   |   |   |   |
| 1.3 | Requirements baseline signed | Judith Fontenot | 2026-12-18 | 2026-12-18 |   |   |   |   |   |   |   |   |   | ◆ |   |
| 1.4 | Project management and status reporting | Ethan Anderson | 2026-12-07 | 2027-05-26 |   |   |   |   |   |   |   |   |   |   |   |
| Environment and hardware |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.1 | Provision DEV, TEST and PROD tenants | Corvane | 2026-12-09 | 2026-12-15 |   |   |   |   |   |   |   |   |   |   |   |
| 2.2 | Single sign-on, security roles, site VPN to gateway subnet | Noah Robertson | 2026-12-16 | 2026-12-23 |   |   |   |   |   |   |   |   |   |   |   |
| 2.3 | Order and receive gateway PCs, label printers, scanners | Noah Robertson | 2026-12-21 | 2027-01-20 |   |   |   |   |   |   |   |   |   |   |   |
| 2.4 | Install and test hardware, Erie and Meadville | Noah Robertson | 2027-01-21 | 2027-01-27 |   |   |   |   |   |   |   |   |   |   |   |
| Configuration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.1 | Clean up and configure test catalog (214 active test codes) | Agnieszka Foster | 2026-12-21 | 2027-01-18 |   |   |   |   |   |   |   |   |   |   |   |
| 3.2 | Configure QC rules, control limits and data qualifiers | Judith Fontenot | 2027-01-19 | 2027-02-01 |   |   |   |   |   |   |   |   |   |   |   |
| 3.3 | Configure login, chain of custody and bottle orders | Hannah Whitfield | 2027-01-19 | 2027-01-28 |   |   |   |   |   |   |   |   |   |   |   |
| 3.4 | Build report templates and DWELR upload file | Agnieszka Foster | 2027-02-02 | 2027-02-19 |   |   |   |   |   |   |   |   |   |   |   |
| 3.5 | Configuration freeze | Ethan Anderson | 2027-02-19 | 2027-02-19 |   |   |   |   |   |   |   |   |   |   |   |
| Instrument interfaces |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.1 | Wave 1 interfaces (9 instruments) | Noah Robertson | 2027-01-28 | 2027-02-10 |   |   |   |   |   |   |   |   |   |   |   |
| 4.2 | Wave 2 interfaces (7 instruments) | Noah Robertson | 2027-02-11 | 2027-02-24 |   |   |   |   |   |   |   |   |   |   |   |
| 4.3 | Interface verification, hand check against raw data | Danielle Martinez | 2027-02-25 | 2027-03-02 |   |   |   |   |   |   |   |   |   |   |   |
| Data migration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.1 | Extract and map legacy data (clients, projects, 5 years of results) | Agnieszka Foster | 2027-01-28 | 2027-02-10 |   |   |   |   |   |   |   |   |   |   |   |
| 5.2 | Trial migration 1 and reconciliation | Agnieszka Foster | 2027-02-11 | 2027-02-22 |   |   |   |   |   |   |   |   |   |   |   |
| 5.3 | Trial migration 2 and sign-off | Agnieszka Foster | 2027-02-23 | 2027-02-26 |   |   |   |   |   |   |   |   |   |   |   |
| Validation and training |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6.1 | Write validation protocol and UAT scripts | Judith Fontenot | 2027-02-02 | 2027-02-11 |   |   |   |   |   |   |   |   |   |   |   |
| 6.2 | Super-user training | Agnieszka Foster | 2027-02-22 | 2027-02-24 |   |   |   |   |   |   |   |   |   |   |   |
| 6.3 | User acceptance and validation testing | Judith Fontenot | 2027-03-03 | 2027-03-16 |   |   |   |   |   |   |   |   |   |   |   |
| 6.4 | Fix, retest and UAT sign-off | Judith Fontenot | 2027-03-17 | 2027-03-23 |   |   |   |   |   |   |   |   |   |   |   |
| 6.5 | Revise SOPs and QA manual | Judith Fontenot | 2027-03-16 | 2027-04-06 |   |   |   |   |   |   |   |   |   |   |   |
| 6.6 | End-user training (6 sessions, 74 users) | Agnieszka Foster | 2027-03-24 | 2027-04-05 |   |   |   |   |   |   |   |   |   |   |   |
| 6.7 | Parallel run, both systems | Danielle Martinez | 2027-03-24 | 2027-04-07 |   |   |   |   |   |   |   |   |   |   |   |
| 6.8 | Assemble readiness package | Ethan Anderson | 2027-04-08 | 2027-04-08 |   |   |   |   |   |   |   |   |   |   |   |
| 6.9 | Go/no-go meeting | Barbara Holmes | 2027-04-14 | 2027-04-14 |   |   |   |   |   |   |   |   |   |   |   |
| Cutover and close |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7.1 | Cutover weekend (Fri to Sun) | Noah Robertson | 2027-04-16 | 2027-04-16 |   |   |   |   |   |   |   |   |   |   |   |
| 7.2 | Go-live | Barbara Holmes | 2027-04-19 | 2027-04-19 |   |   |   |   |   |   |   |   |   |   |   |
| 7.3 | Hypercare | Agnieszka Foster | 2027-04-19 | 2027-05-14 |   |   |   |   |   |   |   |   |   |   |   |
| 7.4 | Archive legacy data read-only; retire legacy server | Noah Robertson | 2027-05-17 | 2027-05-21 |   |   |   |   |   |   |   |   |   |   |   |
| 7.5 | Lessons learned and closeout | Ethan Anderson | 2027-05-24 | 2027-05-26 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Weekly hours**

| Hours per person per week against weekly caps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weeks start on the Monday shown. r3 hours, spread evenly over each task. Cutover weekend hours (7.1) sit outside the caps and are taken back as comp time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Planned hours |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | Weekly cap (h) | Peak week (h) | Peak week starts | Hours inside caps | Room in peak week (h) | 2026-12-07 | 2026-12-14 | 2026-12-21 | 2026-12-28 | 2027-01-04 | 2027-01-11 | 2027-01-18 | 2027-01-25 | 2027-02-01 | 2027-02-08 |
| Ethan Anderson | 20 | 18.3025 | 2026-12-07 | 224 | 1.7 | 18.3025 | 16.3025 | 4.0815 | 5.442 | 6.8025 | 6.8025 | 6.6025 | 6.3025 | 8.3025 | 8.3025 |
| Noah Robertson | 12 | 8.8 | 2027-01-25 | 73 | 3.2 | 3.8 | 6.2 | 5.6 | 0.8 | 1 | 1 | 4.6 | 8.8 | 7 | 6.2 |
| Agnieszka Foster | 28 | 27.2 | 2027-01-25 | 392 | 0.8 | 11.5 | 14.5 | 12.6667 | 14.2222 | 17.7778 | 17.7778 | 21.1556 | 27.2 | 27 | 26.2 |
| Danielle Martinez | 8 | 8 | 2027-03-29 | 72 | 0 | 5 | 5 | 2 | 2.6667 | 3.3333 | 3.3333 | 0.6667 | 0 | 1.5 | 1.5 |
| Judith Fontenot | 12 | 11.6 | 2027-03-15 | 106 | 0.4 | 5 | 5 | 0 | 0 | 0 | 0 | 5.6 | 7 | 10.2571 | 9.5714 |
| Hannah Whitfield | 8 | 6 | 2027-01-18 | 61 | 2 | 4.25 | 3.75 | 0 | 0 | 0 | 0 | 6 | 6 | 1.7143 | 3.1429 |
| Super-users (4) | 32 | 30.5 | 2027-03-29 | 301 | 1.5 | 9 | 15 | 6 | 8 | 10 | 10 | 5.2 | 7.6 | 9.8 | 8.2 |
| Yellow = 90% of cap or more. Red = over cap (none). Holiday weeks keep the full cap, as r3 states. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours left under the cap |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | Weekly cap (h) |   |   |   |   | 2026-12-07 | 2026-12-14 | 2026-12-21 | 2026-12-28 | 2027-01-04 | 2027-01-11 | 2027-01-18 | 2027-01-25 | 2027-02-01 | 2027-02-08 |
| Ethan Anderson | 20 |   |   |   |   | 1.7 | 3.7 | 15.9 | 14.6 | 13.2 | 13.2 | 13.4 | 13.7 | 11.7 | 11.7 |
| Noah Robertson | 12 |   |   |   |   | 8.2 | 5.8 | 6.4 | 11.2 | 11 | 11 | 7.4 | 3.2 | 5 | 5.8 |
| Agnieszka Foster | 28 |   |   |   |   | 16.5 | 13.5 | 15.3 | 13.8 | 10.2 | 10.2 | 6.8 | 0.8 | 1 | 1.8 |
| Danielle Martinez | 8 |   |   |   |   | 3 | 3 | 6 | 5.3 | 4.7 | 4.7 | 7.3 | 8 | 6.5 | 6.5 |
| Judith Fontenot | 12 |   |   |   |   | 7 | 7 | 12 | 12 | 12 | 12 | 6.4 | 5 | 1.7 | 2.4 |
| Hannah Whitfield | 8 |   |   |   |   | 3.8 | 4.3 | 8 | 8 | 8 | 8 | 2 | 2 | 6.3 | 4.9 |
| Super-users (4) | 32 |   |   |   |   | 23 | 17 | 26 | 24 | 22 | 22 | 26.8 | 24.4 | 22.2 | 23.8 |
| Hours by person |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | Inside caps (h) | Cutover weekend, outside caps (h) | Total hours | r3 total (h) | Agrees with r3 |   |   |   |   |   |   |   |   |   |   |
| Ethan Anderson | 224 | 12 | 236 | 236 | Yes |   |   |   |   |   |   |   |   |   |   |
| Noah Robertson | 73 | 16 | 89 | 89 | Yes |   |   |   |   |   |   |   |   |   |   |
| Agnieszka Foster | 392 | 20 | 412 | 412 | Yes |   |   |   |   |   |   |   |   |   |   |
| Danielle Martinez | 72 | 6 | 78 | 78 | Yes |   |   |   |   |   |   |   |   |   |   |
| Judith Fontenot | 106 | 6 | 112 | 112 | Yes |   |   |   |   |   |   |   |   |   |   |
| Hannah Whitfield | 61 | 6 | 67 | 67 | Yes |   |   |   |   |   |   |   |   |   |   |
| Super-users (4) | 301 | 0 | 301 | 301 | Yes |   |   |   |   |   |   |   |   |   |   |
| Total | 1229 | 66 | 1295 | 1295 | Yes |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Budget**

| Budget by month and funding source |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| In the month the invoice is issued or the cost is incurred, not when it is paid. Contingency has no month. Internal labor is a memo below the line. |   |   |   |   |   |   |   |   |   |   |
| Ref | Line | Invoice or cost date | Amount | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | Sum of months |
| CAPITAL: CR-26-031 |   |   |   |   |   |   |   |   |   |   |
| M1 | Corvane milestone M1, capital share | 2026-12-08 | 24000 | 24000 | 0 | 0 | 0 | 0 | 0 | 24000 |
| M2 | Corvane milestone M2, capital share | 2027-02-19 | 36000 | 0 | 0 | 36000 | 0 | 0 | 0 | 36000 |
| M3 | Corvane milestone M3, capital share | 2027-03-23 | 36000 | 0 | 0 | 0 | 36000 | 0 | 0 | 36000 |
| M4 | Corvane milestone M4, capital share | 2027-05-14 | 24000 | 0 | 0 | 0 | 0 | 0 | 24000 | 24000 |
| C-09 | Gateway PCs, small form factor | 2027-01-20 | 7520 | 0 | 7520 | 0 | 0 | 0 | 0 | 7520 |
| C-10 | Label printers, thermal transfer | 2027-01-20 | 8995 | 0 | 8995 | 0 | 0 | 0 | 0 | 8995 |
| C-11 | Barcode scanners, 2D | 2027-01-20 | 5580 | 0 | 5580 | 0 | 0 | 0 | 0 | 5580 |
| C-12 | Labels and ribbons, starting stock | 2027-01-20 | 860 | 0 | 860 | 0 | 0 | 0 | 0 | 860 |
| C-13 | Network drops, Meadville | 2027-01-20 | 1100 | 0 | 1100 | 0 | 0 | 0 | 0 | 1100 |
| C-14 | Freight and setup | 2027-01-20 | 640 | 0 | 640 | 0 | 0 | 0 | 0 | 640 |
|   | Capital external cost |   | 144695 | 24000 | 24695 | 36000 | 36000 | 0 | 24000 | 144695 |
|   | Contingency, 10%, no month (whole dollars) |   | 14470 |   |   |   |   |   |   |   |
|   | Capital total with contingency |   | 159165 |   |   |   |   |   |   |   |
|   | Authorized |   | 162000 |   |   |   |   |   |   |   |
|   | Capital headroom |   | 2835 |   |   |   |   |   |   |   |
| OPERATING: LIMS project line |   |   |   |   |   |   |   |   |   |   |
| M1 | Corvane milestone M1, operating share | 2026-12-08 | 6000 | 6000 | 0 | 0 | 0 | 0 | 0 | 6000 |
| M2 | Corvane milestone M2, operating share | 2027-02-19 | 9000 | 0 | 0 | 9000 | 0 | 0 | 0 | 9000 |
| M3 | Corvane milestone M3, operating share | 2027-03-23 | 9000 | 0 | 0 | 0 | 9000 | 0 | 0 | 9000 |
| M4 | Corvane milestone M4, operating share | 2027-05-14 | 6000 | 0 | 0 | 0 | 0 | 0 | 6000 | 6000 |
| C-07 | SampleTrace subscription, year 1, 75 named users | 2027-04-19 | 46800 | 0 | 0 | 0 | 0 | 46800 | 0 | 46800 |
| C-08 | Corvane trip 1: requirements workshops | 2026-12-18 | 1850 | 1850 | 0 | 0 | 0 | 0 | 0 | 1850 |
| C-08 | Corvane trip 2: start of acceptance testing | 2027-03-03 | 1850 | 0 | 0 | 0 | 1850 | 0 | 0 | 1850 |
| C-08 | Corvane trip 3: cutover | 2027-04-16 | 1850 | 0 | 0 | 0 | 0 | 1850 | 0 | 1850 |
| C-15 | Bench overtime during parallel run, hours | Mar 24 to Apr 7, 2027 | 7120 | 0 | 0 | 0 | 3560 | 3560 | 0 | 7120 |
| C-16 | LabVault read-only archive license, one time | 2027-05-21 | 4200 | 0 | 0 | 0 | 0 | 0 | 4200 | 4200 |
|   | Operating external cost |   | 93670 | 7850 | 0 | 9000 | 14410 | 52210 | 10200 | 93670 |
|   | Contingency, 10%, no month (whole dollars) |   | 9367 |   |   |   |   |   |   |   |
|   | Operating total with contingency |   | 103037 |   |   |   |   |   |   |   |
|   | Authorized |   | 105000 |   |   |   |   |   |   |   |
|   | Operating headroom |   | 1963 |   |   |   |   |   |   |   |
| BOTH SOURCES |   |   |   |   |   |   |   |   |   |   |
|   | Total external cost |   | 238365 | 31850 | 24695 | 45000 | 50410 | 52210 | 34200 | 238365 |
|   | Contingency |   | 23837 |   |   |   |   |   |   |   |
|   | Total with contingency |   | 262202 |   |   |   |   |   |   |   |
|   | Authorized |   | 267000 |   |   |   |   |   |   |   |
|   | Headroom |   | 4798 |   |   |   |   |   |   |   |
| Spending against the release |   |   |   |   |   |   |   |   |   |   |
|   | Source | Released to Dec 31, 2026 | Planned Dec 2026 | Left in December |   |   |   |   |   |   |
|   | Capital | 25000 | 24000 | 1000 |   |   |   |   |   |   |
|   | Operating | 10000 | 7850 | 2150 |   |   |   |   |   |   |
|   | The balance of both sources is released Jan 4, 2027. The hardware order goes out Dec 21, 2026 and is invoiced in January. |   |   |   |   |   |   |   |   |   |
| Cost by category |   |   |   |   |   |   |   |   |   |   |
|   | Category | Capital | Operating | Total |   |   |   |   |   |   |
|   | Corvane fixed fee | 120000 | 30000 | 150000 |   |   |   |   |   |   |
|   | Gateway PCs, printers, scanners, network drops | 24695 | 0 | 24695 |   |   |   |   |   |   |
|   | SampleTrace subscription, year 1 | 0 | 46800 | 46800 |   |   |   |   |   |   |
|   | Corvane travel, three trips | 0 | 5550 | 5550 |   |   |   |   |   |   |
|   | Bench overtime, parallel run | 0 | 7120 | 7120 |   |   |   |   |   |   |
|   | LabVault archive license | 0 | 4200 | 4200 |   |   |   |   |   |   |
|   | External cost | 144695 | 93670 | 238365 |   |   |   |   |   |   |
|   | Contingency, 10% | 14470 | 9367 | 23837 |   |   |   |   |   |   |
|   | Total with contingency | 159165 | 103037 | 262202 |   |   |   |   |   |   |
|   | Authorized | 162000 | 105000 | 267000 |   |   |   |   |   |   |
|   | Headroom | 2835 | 1963 | 4798 |   |   |   |   |   |   |
| Memo: internal labor at loaded rates (departments carry it; not in the totals above) |   |   |   |   |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: If April is missed**

| If the April weekend is missed: May 14 to 16, 2027 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Same r3 durations. Only work after the go/no-go meeting moves. Compare the two columns. |   |   |   |   |   |   |   |   |   |   |   |
| Dates |   |   |   |   |   |   |   |   |   |   |   |
| WBS | Event | Plan: April | Fallback: May | Moves by (calendar days) |   |   |   |   |   |   |   |
| 6.9 | Go/no-go meeting (Wednesday) | 2027-04-14 | 2027-05-12 | 28 |   |   |   |   |   |   |   |
| 7.1 | Cutover weekend, Friday | 2027-04-16 | 2027-05-14 | 28 |   |   |   |   |   |   |   |
| 7.2 | Go-live (Monday) | 2027-04-19 | 2027-05-17 | 28 |   |   |   |   |   |   |   |
| 7.3 | Hypercare and Corvane priority support end | 2027-05-14 | 2027-06-14 | 31 |   |   |   |   |   |   |   |
| 7.4 | LabVault archived, server off | 2027-05-21 | 2027-06-21 | 31 |   |   |   |   |   |   |   |
| 7.5 | Project closed | 2027-05-26 | 2027-06-24 | 29 |   |   |   |   |   |   |   |
| What it does to the margins |   |   |   |   |   |   |   |   |   |   |   |
|   | Measure | Plan: April | Fallback: May |   |   |   |   |   |   |   |   |
|   | Working days between LabVault off and end of vendor support, Jun 30, 2027 | 27 | 7 |   |   |   |   |   |   |   |   |
|   | Calendar days between go-live and the start of beach season, May 24, 2027 | 35 | 7 |   |   |   |   |   |   |   |   |
|   | Calendar days go-live moves. Over 30 at our request, Corvane may reschedule its staff (SOW section 7) | 0 | 28 |   |   |   |   |   |   |   |   |
|   | Last working day to send the client notice (30 days ahead of go-live) | 2027-03-19 | 2027-04-16 |   |   |   |   |   |   |   |   |
|   | Project manager hours (1.4 runs longer at the same weekly rate) | 150 | 175.21 |   |   |   |   |   |   |   |   |
|   | Added internal labor, memo only | 0 | 1563 |   |   |   |   |   |   |   |   |
| Budget by month if go-live moves to May |   |   |   |   |   |   |   |   |   |   |   |
| The SOW lists no fee for the move. Totals and headroom stay the same; the subscription, trip 3, milestone M4 and the archive license fall later. |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Line | Invoice or cost date | Amount | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | Sum of months |
| CAPITAL: CR-26-031 |   |   |   |   |   |   |   |   |   |   |   |
| M1 | Corvane milestone M1, capital share | 2026-12-08 | 24000 | 24000 | 0 | 0 | 0 | 0 | 0 | 0 | 24000 |
| M2 | Corvane milestone M2, capital share | 2027-02-19 | 36000 | 0 | 0 | 36000 | 0 | 0 | 0 | 0 | 36000 |
| M3 | Corvane milestone M3, capital share | 2027-03-23 | 36000 | 0 | 0 | 0 | 36000 | 0 | 0 | 0 | 36000 |
| M4 | Corvane milestone M4, capital share | 2027-06-14 | 24000 | 0 | 0 | 0 | 0 | 0 | 0 | 24000 | 24000 |
| C-09 | Gateway PCs, small form factor | 2027-01-20 | 7520 | 0 | 7520 | 0 | 0 | 0 | 0 | 0 | 7520 |
| C-10 | Label printers, thermal transfer | 2027-01-20 | 8995 | 0 | 8995 | 0 | 0 | 0 | 0 | 0 | 8995 |
| C-11 | Barcode scanners, 2D | 2027-01-20 | 5580 | 0 | 5580 | 0 | 0 | 0 | 0 | 0 | 5580 |
| C-12 | Labels and ribbons, starting stock | 2027-01-20 | 860 | 0 | 860 | 0 | 0 | 0 | 0 | 0 | 860 |
| C-13 | Network drops, Meadville | 2027-01-20 | 1100 | 0 | 1100 | 0 | 0 | 0 | 0 | 0 | 1100 |
| C-14 | Freight and setup | 2027-01-20 | 640 | 0 | 640 | 0 | 0 | 0 | 0 | 0 | 640 |
|   | Capital external cost |   | 144695 | 24000 | 24695 | 36000 | 36000 | 0 | 0 | 24000 | 144695 |
|   | Contingency, 10%, no month (whole dollars) |   | 14470 |   |   |   |   |   |   |   |   |
|   | Capital total with contingency |   | 159165 |   |   |   |   |   |   |   |   |
|   | Authorized |   | 162000 |   |   |   |   |   |   |   |   |
|   | Capital headroom |   | 2835 |   |   |   |   |   |   |   |   |
| OPERATING: LIMS project line |   |   |   |   |   |   |   |   |   |   |   |
| M1 | Corvane milestone M1, operating share | 2026-12-08 | 6000 | 6000 | 0 | 0 | 0 | 0 | 0 | 0 | 6000 |
| M2 | Corvane milestone M2, operating share | 2027-02-19 | 9000 | 0 | 0 | 9000 | 0 | 0 | 0 | 0 | 9000 |
| M3 | Corvane milestone M3, operating share | 2027-03-23 | 9000 | 0 | 0 | 0 | 9000 | 0 | 0 | 0 | 9000 |
| M4 | Corvane milestone M4, operating share | 2027-06-14 | 6000 | 0 | 0 | 0 | 0 | 0 | 0 | 6000 | 6000 |
| C-07 | SampleTrace subscription, year 1, 75 named users | 2027-05-17 | 46800 | 0 | 0 | 0 | 0 | 0 | 46800 | 0 | 46800 |
| C-08 | Corvane trip 1: requirements workshops | 2026-12-18 | 1850 | 1850 | 0 | 0 | 0 | 0 | 0 | 0 | 1850 |
| C-08 | Corvane trip 2: start of acceptance testing | 2027-03-03 | 1850 | 0 | 0 | 0 | 1850 | 0 | 0 | 0 | 1850 |
| C-08 | Corvane trip 3: cutover | 2027-05-14 | 1850 | 0 | 0 | 0 | 0 | 0 | 1850 | 0 | 1850 |
| C-15 | Bench overtime during parallel run, hours | Mar 24 to Apr 7, 2027 | 7120 | 0 | 0 | 0 | 3560 | 3560 | 0 | 0 | 7120 |
| C-16 | LabVault read-only archive license, one time | 2027-06-21 | 4200 | 0 | 0 | 0 | 0 | 0 | 0 | 4200 | 4200 |
|   | Operating external cost |   | 93670 | 7850 | 0 | 9000 | 14410 | 3560 | 48650 | 10200 | 93670 |
|   | Contingency, 10%, no month (whole dollars) |   | 9367 |   |   |   |   |   |   |   |   |
|   | Operating total with contingency |   | 103037 |   |   |   |   |   |   |   |   |
|   | Authorized |   | 105000 |   |   |   |   |   |   |   |   |
|   | Operating headroom |   | 1963 |   |   |   |   |   |   |   |   |
| BOTH SOURCES |   |   |   |   |   |   |   |   |   |   |   |
|   | Total external cost |   | 238365 | 31850 | 24695 | 45000 | 50410 | 3560 | 48650 | 34200 | 238365 |
|   | Contingency |   | 23837 |   |   |   |   |   |   |   |   |
|   | Total with contingency |   | 262202 |   |   |   |   |   |   |   |   |
|   | Authorized |   | 267000 |   |   |   |   |   |   |   |   |
|   | Headroom |   | 4798 |   |   |   |   |   |   |   |   |

**Sheet: Hours detail**

| Hours detail: each person, each task, each week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours in a week = r3 hours / working days in the task x working days of the task in that week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | WBS | Task | r3 hours | Planned start | Planned finish | Working days | Counts against cap | 2026-12-07 | 2026-12-14 | 2026-12-21 | 2026-12-28 | 2027-01-04 | 2027-01-11 | 2027-01-18 | 2027-01-25 |
| Ethan Anderson | 1.1 | Kickoff with Corvane; confirm roles, calendar, shared site | 6 | 2026-12-07 | 2026-12-08 | 2 | Yes | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ethan Anderson | 1.2 | Requirements confirmation workshops (4 lab sections, QA, client services) | 16 | 2026-12-09 | 2026-12-18 | 8 | Yes | 6 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ethan Anderson | 1.4 | Project management and status reporting | 150 | 2026-12-07 | 2027-05-26 | 119 | Yes | 6.3025 | 6.3025 | 3.7815 | 5.042 | 6.3025 | 6.3025 | 6.3025 | 6.3025 |
| Ethan Anderson | 2.3 | Order and receive gateway PCs, label printers, scanners | 2 | 2026-12-21 | 2027-01-20 | 20 | Yes | 0 | 0 | 0.3 | 0.4 | 0.5 | 0.5 | 0.3 | 0 |
| Ethan Anderson | 6.1 | Write validation protocol and UAT scripts | 4 | 2027-02-02 | 2027-02-11 | 8 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ethan Anderson | 6.3 | User acceptance and validation testing | 10 | 2027-03-03 | 2027-03-16 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ethan Anderson | 6.4 | Fix, retest and UAT sign-off | 4 | 2027-03-17 | 2027-03-23 | 5 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ethan Anderson | 6.8 | Assemble readiness package | 6 | 2027-04-08 | 2027-04-08 | 1 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ethan Anderson | 7.1 | Cutover weekend (Fri to Sun) | 12 | 2027-04-16 | 2027-04-16 | 1 | No | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ethan Anderson | 7.3 | Hypercare | 16 | 2027-04-19 | 2027-05-14 | 20 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ethan Anderson | 7.5 | Lessons learned and closeout | 10 | 2027-05-24 | 2027-05-26 | 3 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Noah Robertson | 1.1 | Kickoff with Corvane; confirm roles, calendar, shared site | 2 | 2026-12-07 | 2026-12-08 | 2 | Yes | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Noah Robertson | 2.1 | Provision DEV, TEST and PROD tenants | 3 | 2026-12-09 | 2026-12-15 | 5 | Yes | 1.8 | 1.2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Noah Robertson | 2.2 | Single sign-on, security roles, site VPN to gateway subnet | 10 | 2026-12-16 | 2026-12-23 | 6 | Yes | 0 | 5 | 5 | 0 | 0 | 0 | 0 | 0 |
| Noah Robertson | 2.3 | Order and receive gateway PCs, label printers, scanners | 4 | 2026-12-21 | 2027-01-20 | 20 | Yes | 0 | 0 | 0.6 | 0.8 | 1 | 1 | 0.6 | 0 |
| Noah Robertson | 2.4 | Install and test hardware, Erie and Meadville | 10 | 2027-01-21 | 2027-01-27 | 5 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 6 |
| Noah Robertson | 4.1 | Wave 1 interfaces (9 instruments) | 10 | 2027-01-28 | 2027-02-10 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| Noah Robertson | 4.2 | Wave 2 interfaces (7 instruments) | 10 | 2027-02-11 | 2027-02-24 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Noah Robertson | 5.1 | Extract and map legacy data (clients, projects, 5 years of results) | 4 | 2027-01-28 | 2027-02-10 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.8 |
| Noah Robertson | 7.1 | Cutover weekend (Fri to Sun) | 16 | 2027-04-16 | 2027-04-16 | 1 | No | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Noah Robertson | 7.3 | Hypercare | 12 | 2027-04-19 | 2027-05-14 | 20 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Noah Robertson | 7.4 | Archive legacy data read-only; retire legacy server | 8 | 2027-05-17 | 2027-05-21 | 5 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 1.1 | Kickoff with Corvane; confirm roles, calendar, shared site | 4 | 2026-12-07 | 2026-12-08 | 2 | Yes | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 1.2 | Requirements confirmation workshops (4 lab sections, QA, client services) | 20 | 2026-12-09 | 2026-12-18 | 8 | Yes | 7.5 | 12.5 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 2.2 | Single sign-on, security roles, site VPN to gateway subnet | 4 | 2026-12-16 | 2026-12-23 | 6 | Yes | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 2.4 | Install and test hardware, Erie and Meadville | 4 | 2027-01-21 | 2027-01-27 | 5 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 1.6 | 2.4 |
| Agnieszka Foster | 3.1 | Clean up and configure test catalog (214 active test codes) | 64 | 2026-12-21 | 2027-01-18 | 18 | Yes | 0 | 0 | 10.6667 | 14.2222 | 17.7778 | 17.7778 | 3.5556 | 0 |
| Agnieszka Foster | 3.2 | Configure QC rules, control limits and data qualifiers | 20 | 2027-01-19 | 2027-02-01 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 10 |
| Agnieszka Foster | 3.3 | Configure login, chain of custody and bottle orders | 16 | 2027-01-19 | 2027-01-28 | 8 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 8 |
| Agnieszka Foster | 3.4 | Build report templates and DWELR upload file | 28 | 2027-02-02 | 2027-02-19 | 14 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 4.1 | Wave 1 interfaces (9 instruments) | 10 | 2027-01-28 | 2027-02-10 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| Agnieszka Foster | 4.2 | Wave 2 interfaces (7 instruments) | 10 | 2027-02-11 | 2027-02-24 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 4.3 | Interface verification, hand check against raw data | 4 | 2027-02-25 | 2027-03-02 | 4 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 5.1 | Extract and map legacy data (clients, projects, 5 years of results) | 24 | 2027-01-28 | 2027-02-10 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.8 |
| Agnieszka Foster | 5.2 | Trial migration 1 and reconciliation | 16 | 2027-02-11 | 2027-02-22 | 8 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 5.3 | Trial migration 2 and sign-off | 10 | 2027-02-23 | 2027-02-26 | 4 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 6.2 | Super-user training | 6 | 2027-02-22 | 2027-02-24 | 3 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 6.3 | User acceptance and validation testing | 24 | 2027-03-03 | 2027-03-16 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 6.4 | Fix, retest and UAT sign-off | 14 | 2027-03-17 | 2027-03-23 | 5 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 6.6 | End-user training (6 sessions, 74 users) | 16 | 2027-03-24 | 2027-04-05 | 8 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 6.7 | Parallel run, both systems | 24 | 2027-03-24 | 2027-04-07 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 7.1 | Cutover weekend (Fri to Sun) | 20 | 2027-04-16 | 2027-04-16 | 1 | No | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 7.3 | Hypercare | 64 | 2027-04-19 | 2027-05-14 | 20 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 7.4 | Archive legacy data read-only; retire legacy server | 8 | 2027-05-17 | 2027-05-21 | 5 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Agnieszka Foster | 7.5 | Lessons learned and closeout | 2 | 2027-05-24 | 2027-05-26 | 3 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 1.1 | Kickoff with Corvane; confirm roles, calendar, shared site | 2 | 2026-12-07 | 2026-12-08 | 2 | Yes | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 1.2 | Requirements confirmation workshops (4 lab sections, QA, client services) | 8 | 2026-12-09 | 2026-12-18 | 8 | Yes | 3 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 3.1 | Clean up and configure test catalog (214 active test codes) | 12 | 2026-12-21 | 2027-01-18 | 18 | Yes | 0 | 0 | 2 | 2.6667 | 3.3333 | 3.3333 | 0.6667 | 0 |
| Danielle Martinez | 4.3 | Interface verification, hand check against raw data | 6 | 2027-02-25 | 2027-03-02 | 4 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 6.1 | Write validation protocol and UAT scripts | 3 | 2027-02-02 | 2027-02-11 | 8 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 6.3 | User acceptance and validation testing | 8 | 2027-03-03 | 2027-03-16 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 6.5 | Revise SOPs and QA manual | 9 | 2027-03-16 | 2027-04-06 | 15 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 6.7 | Parallel run, both systems | 10 | 2027-03-24 | 2027-04-07 | 10 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 7.1 | Cutover weekend (Fri to Sun) | 6 | 2027-04-16 | 2027-04-16 | 1 | No | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 7.3 | Hypercare | 12 | 2027-04-19 | 2027-05-14 | 20 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Danielle Martinez | 7.5 | Lessons learned and closeout | 2 | 2027-05-24 | 2027-05-26 | 3 | Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Judith Fontenot | 1.1 | Kickoff with Corvane; confirm roles, calendar, shared site | 2 | 2026-12-07 | 2026-12-08 | 2 | Yes | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (37 more rows and more columns in the original file)

**Sheet: Team and calendar**

| Inputs: team, caps, rates, leave and calendar |   |   |   |   |   |
|---|---|---|---|---|---|
| From Task Estimates r3. Blue = input. |   |   |   |   |   |
| Name | Position | Role on project | Weekly cap (h) | Loaded rate (\$/h) | Leave |
| Ethan Anderson | Project Manager | Project manager | 20 | 62 |   |
| Noah Robertson | IT Manager | Technical lead: infrastructure, security, interfaces | 12 | 68 |   |
| Agnieszka Foster | LIMS Administrator | Configuration and data migration lead | 28 | 49 |   |
| Danielle Martinez | Laboratory Operations Manager | Lab operations lead | 8 | 64 |   |
| Judith Fontenot | QA Officer | Validation and QA lead | 12 | 61 | Feb 22 to 26, 2027 |
| Hannah Whitfield | Client Services Manager | Login, reports and client communication lead | 8 | 52 |   |
| Super-users (4 bench analysts) | Metals, organics, wet chemistry, microbiology | Testing, training support, parallel run | 32 | 38 |   |
| Company holiday | Date |   | Fixed dates | Date |   |
| Christmas Eve | 2026-12-24 |   | Work starts | 2026-12-07 |   |
| Christmas Day | 2026-12-25 |   | Go/no-go meeting (Wednesday) | 2027-04-14 |   |
| New Year's Day | 2027-01-01 |   | Judith Fontenot leave, first day | 2027-02-22 |   |
| Good Friday | 2027-03-26 |   | Judith Fontenot leave, last day | 2027-02-26 |   |
| Memorial Day | 2027-05-31 |   | Fallback go/no-go meeting | 2027-05-12 |   |
| Independence Day (observed) | 2027-07-05 |   | LabVault vendor support ends | 2027-06-30 |   |

**Sheet: r3 hours**

| Inputs: internal effort by task, hours |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From Task Estimates r3, unchanged. |   |   |   |   |   |   |   |   |   |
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

**Sheet: Cost lines**

| Inputs: cost lines |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the controller's cost inputs of Nov 18, 2026. Delivered prices, tax included. |   |   |   |   |   |   |   |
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
|   | Capital total |   |   |   | 144695 |   |   |
|   | Operating total |   |   |   | 93670 |   |   |
|   | Total external cost |   |   |   | 238365 |   |   |
|   | Corvane fixed fee, capital lines |   |   |   | 120000 |   |   |
|   | Corvane fixed fee, operating lines |   |   |   | 30000 |   |   |
|   | Capital share of the fixed fee |   |   |   | 0.8 |   |   |
|   | Operating share of the fixed fee |   |   |   | 0.2 |   |   |
| Ref | Corvane milestone invoice | Reached when | Share |   | Amount (\$) |   |   |
| M1 | Milestone M1 | Project kickoff is complete (1.1) | 0.2 |   | 30000 |   |   |
| M2 | Milestone M2 | Configuration freeze is signed (3.5) | 0.3 |   | 45000 |   |   |
| M3 | Milestone M3 | Acceptance testing is signed off after retest (6.4) | 0.3 |   | 45000 |   |   |
| M4 | Milestone M4 | Priority support period ends (7.3) | 0.2 |   | 30000 |   |   |
