# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BIA\_Report\_Claims\_Admin\_2026.docx

[Open the file](output/BIA_Report_Claims_Admin_2026.docx) · Word document, 150 KB

**GARNET RANGE BENEFIT ADMINISTRATORS, INC.**

**Business Impact Analysis 2026: Claims Administration**

Report to the Continuity Steering Committee for its meeting of July 23, 2026. Enterprise Risk Management, July 17, 2026. Prepared under ERM-STD-014 rev. 4.

#### 1. Decisions requested

The division runs eleven processes. We ask the Committee to approve a recovery time for each (Table 1). Five are shorter than in 2024, four are longer and two are unchanged.

We cannot meet all of them today. If the Missoula headquarters (HQ) were lost in a peak period, three processes would be down longer than the company can tolerate because their systems return too late: precertification, appeals and stop-loss filing. Three more would overrun for want of laptops, headsets or mail equipment: claims adjudication, the contact center and the mailroom.

The Committee is asked to:

1.  **Approve the recovery times in Table 1** as the basis for recovery plans, restore order and contracts.

2.  **Approve \$64,000 a year for a warm database standby at Billings.** Precertification cannot be back in 8 hours without it.

3.  **Direct IT to adopt a restore order based on these times** and to prove it in the full test on November 14, 2026.

4.  **Direct the owners named in sections 5 to 7 to close the remaining gaps**, and to bring prices for equipment, system copies and contract changes to the Committee by August 31. No prices are on file for these.

#### 2. Recovery times for approval

**Maximum tolerable downtime (MTD)** is the first point at which the impact is unacceptable: one severe effect, or two major effects together, on money, clients, member health or legal duty. **Recovery time objective (RTO)** is the time by which the process must be running again with its recovery crew. It is set so that the backlog is also cleared before the MTD. All times run from the start of the disruption and assume the busiest period of the year.

Table 1. Recovery times put forward for approval

| **Process**                                        | **Owner**        | **MTD**      | **What makes it unacceptable**                             | **RTO 2024** | **Owner asked** | **Proposed RTO** | **Backlog cleared** |
|----------------------------------------------------|------------------|--------------|------------------------------------------------------------|--------------|-----------------|------------------|---------------------|
| Urgent and inpatient precertification (CM-01)      | Raul Munoz       | 24 h         | Serious harm to a patient is possible                      | 24 h         | 4 h             | **8 h**          | 19 h                |
| Member and provider contact center (MS-01)         | Alexis McCoy     | 72 h         | A client may terminate; members put off care               | 4 h          | 4 h             | **24 h**         | 57 h                |
| Eligibility file load and maintenance (EL-01)      | Nathan Hicks     | 5 days       | Members refused medicines at the pharmacy                  | 48 h         | 24 h            | **24 h\***       | 46 h                |
| ID card and welcome kit issue (EL-02)              | Nathan Hicks     | 30 days      | Breach notice; members without cards put off care          | 5 days       | 72 h            | **10 days**      | 26.4 days           |
| Electronic claims intake (DI-01)                   | Ravi Schultz     | 10 days      | Files sent back to providers; legal deadlines missed       | 24 h         | 24 h            | **72 h\***       | 96 h                |
| Mailroom and paper claims intake (DI-02)           | Ravi Schultz     | 10 days      | Breach notice; legal deadlines missed                      | 72 h         | 72 h            | **72 h**         | 7.2 days            |
| Claims adjudication (CL-01)                        | Christina Wagner | 10 days      | \$414,100 loss; breach notice                              | 72 h         | 24 h            | **48 h**         | 8.0 days            |
| Appeals and grievances (CL-02)                     | Christina Wagner | 72 h         | 72-hour legal limit on urgent appeals; needed care put off | 72 h         | 72 h            | **24 h**         | 64 h                |
| Claim funding and payment runs (CF-01)             | Tammy Campbell   | 5 days       | Breach notice; prompt-pay deadlines missed                 | 48 h         | 24 h            | **48 h**         | 94 h                |
| Stop-loss notices and reimbursement filing (CF-02) | Tammy Campbell   | 10 days      | \$1.18 million loss; breach notice                         | 10 days      | 10 days         | **72 h**         | 7.7 days            |
| Overpayment recovery and subrogation (CF-03)       | Tammy Campbell   | Over 30 days | Limit not reached in 30 days                               | 10 days      | 10 days         | **30 days**      | n/a                 |

\* Brought forward because another process depends on it. Eligibility could wait 48 hours on its own, but precertification can run only 24 hours on old eligibility data. Electronic intake could wait 5 days, but claims examiners have about three days of work in hand.

**Compared with 2024.** Five times are shorter. Precertification (24 hours to 8), appeals (72 to 24), claims adjudication (72 to 48) and stop-loss filing (10 days to 72 hours) must now restart early enough to clear their backlog before the limit. Eligibility (48 to 24) follows from precertification. Four are longer, because the impact allows it: the contact center, electronic intake, ID cards and overpayment recovery. IT’s restore order still follows the 2024 times.

#### 3. Where the times differ from what owners asked

Nine of the eleven differ. The same test was applied to every process. Two requests were too long to be safe. Seven were shorter than the impact requires.

**Shorter than asked**

- **Appeals, 72 hours to 24 (Christina Wagner).** 72 hours is the legal limit for deciding an urgent appeal, so a 72-hour restart leaves no time for the work. Urgent cases cannot be picked out until each one is opened. The whole queue must be cleared, and from 24 hours that takes until hour 64. The limit runs from receipt, so cases already waiting must be opened first.

- **Stop-loss filing, 10 days to 72 hours (Tammy Campbell).** Two weeks is workable for most of the year. In June and December many requests reach the carrier’s filing limit in the same days, and the company has made plans whole for late ones. The loss would be \$310,000 at 5 days and \$1.18 million at 10. The owner agrees that 10 days is too long. Even at 72 hours the backlog clears only on day 8, so requests nearest their limit must be filed first.

**Longer than asked**

- **Precertification, 4 hours to 8 (Raul Munoz).** The impact becomes unacceptable at 24 hours. A restart at 8 clears the backlog by hour 19. This is still three times faster than the 2024 figure.

- **Contact center, 4 hours to 24 (Alexis McCoy).** The contracts, not the first impression, decide the client effect: credits at 8 hours, a breach notice at 24 and a right to terminate at 72. A restart at 24 hours clears the backlog by hour 57.

- **Claims adjudication, 24 hours to 48 (Christina Wagner).** Her concern is the backlog, and the calculation includes it: each lost day takes nearly three to recover. From 48 hours it clears on day 8, inside the 10-day MTD. From 72 hours it would not.

- **Claim funding, 24 hours to 48 (Tammy Campbell).** The first contract credits fall at 48 hours and the breach notice at 5 days. The backlog clears by hour 94.

- **ID cards, 72 hours to 10 days (Nathan Hicks).** Members can download a temporary card that pharmacies accept, and no contract term applies before day 10.

- **Electronic intake, 24 hours to 72 (Ravi Schultz).** Examiners have about three days of claims in hand.

- **Overpayment recovery, 10 days to 30 (Tammy Campbell).** No limit is reached in 30 days. Until then its 21 staff can be lent to other teams.

**What approval accepts.** An RTO is the latest acceptable time, not a target. Some contract terms fall at or before it: \$32,000 in credits for precertification, \$67,000 for the contact center with a breach notice from the Northern Rockies Carpenters trust at 24 hours, and \$54,000 for claim funding. The telephone platform itself returns in 2 hours, so agents with laptops should open the lines and take messages on the first day.

#### 4. Impact that supports these times

Table 2. Loss so far if every process stays down, in dollars

| **Process**                                | **24 hours** | **72 hours** | **5 days**    | **10 days**   | **30 days**   |
|--------------------------------------------|--------------|--------------|---------------|---------------|---------------|
| Stop-loss notices and reimbursement filing | 0            | 0            | 310,000       | 1,180,000     | 2,630,000     |
| Claims adjudication                        | 0            | 99,200       | 167,600       | 414,100       | 1,288,100     |
| Claim funding and payment runs             | 0            | 60,000       | 156,600       | 298,100       | 864,100       |
| Member and provider contact center         | 67,000       | 140,000      | 168,000       | 238,000       | 518,000       |
| Urgent and inpatient precertification      | 60,333       | 79,333       | 98,333        | 145,833       | 335,833       |
| Other six processes                        | 7,500        | 43,300       | 119,700       | 267,200       | 635,200       |
| **Division total**                         | **134,833**  | **421,833**  | **1,020,233** | **2,543,233** | **6,271,233** |

The totals take all peaks together, so they are an upper figure. They leave out fees from clients who leave. Five Valleys Educators may terminate once precertification has been down 48 hours or the telephones 72 hours. By day 10 both Five Valleys and Northern Rockies may terminate if claim payments have stopped; together they pay \$6.2 million a year. By day 30 four clients could, with fees of \$9.7 million a year.

Money does not set the shortest times. Precertification, appeals and eligibility are driven by harm to members and by law. Within 24 hours without precertification, hospital patients may be waiting for care we have not approved. Within 5 days without eligibility updates, new members may be refused insulin or inhalers.

#### 5. Present capability and what we recommend

Figure 1. Proposed recovery against recovery today after the loss of HQ (hours and days, log scale)

(picture)

An orange bar that passes the red line is an unacceptable outage. “Today” counts equipment held and assumes output falls in step with any shortage. Claim funding shows electronic payments only. Overpayment recovery has no limit and is not shown.

**The database standby decides precertification.** Its system, AuthTrack, needs the SQL database cluster first. The standby at Billings is built from scratch and takes 18 hours. Copying AuthTrack to Billings without changing the standby would bring it back at about 20 hours, still too late: the backlog would clear at about hour 46, against a limit of 24. With a warm standby IT estimates 6 hours. That figure is not proven. If time to declare a disaster or to restore sign-on must be added, it becomes 8 to 11 hours. The November test must show 8 hours or less. Until then nurses should use the paper form with one shared log in Microsoft 365, which returns in 4 hours.

Table 3. Gaps in systems and vendors

| **System or vendor**                     | **Needed**        | **Today**                  | **Recommendation**                                                                                                                                 | **Owner and date (proposed)**  |
|------------------------------------------|-------------------|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|
| **SQL database cluster**                 | 8 h               | 18 h                       | Replace the cold standby with a warm one, \$64,000 a year.                                                                                         | C. Thomas, Nov 14              |
| **AuthTrack (precertification)**         | 8 h; 1 h of data  | 26 h; 24 h of data         | Copy to Billings, with log copies every 30 minutes. License allows it. Not priced.                                                                 | C. Thomas, Nov 14              |
| **AppealsLog (appeals)**                 | 24 h; 4 h of data | 70 h; 24 h of data         | Move up the restore order and add to the hourly log copies. About 21 h, even with the cold standby.                                                | C. Thomas, Sep 30              |
| **DocuVault (images)**                   | 24 h; 8 h of data | 52 h; 24 h of data         | Copy open case files and the last 90 days to Billings every 4 hours. The rest can follow by 72 h. Not priced.                                      | C. Thomas, Nov 14              |
| **ClaimPoint (claims)**                  | 24 h              | 28 h                       | Finish the half-written restart script. About 23 h.                                                                                                | C. Thomas, Nov 14              |
| **FundTrak (payments)**                  | 1 h of data       | 4 h of data                | Change the log copy setting to 15 minutes. No cost.                                                                                                | C. Thomas, Jul 31              |
| **StopLoss Manager**                     | 72 h              | 168 h, **not proven**      | Move up the restore order and test. About 24 h. Untested since its 2025 server move.                                                               | C. Thomas, Sep 30; test Nov 14 |
| **CheckWorks (checks, 22% of payments)** | 72 h              | 96 h, **not proven**       | Keep a check printer, check stock and a tested copy of the system at Billings. A loan printer takes about 3 days and is not contracted.            | T. Campbell, Nov 14            |
| **Cascade Physician Review**             | 24 h              | 48 h                       | Amend the contract or sign a second reviewer. One in-house medical director is the only cover.                                                     | R. Munoz, Dec 31               |
| **Helena Card & Mail**                   | 10 days           | 15 days                    | Amend the contract or sign a second card printer. If Helena took its full 15 days, the backlog would clear only about day 40, past the 30-day MTD. | N. Hicks, Dec 15               |
| **Northgate Independent Review**         | 72 h              | Not stated, **not proven** | Add a recovery clause or name a second organization.                                                                                               | C. Wagner, Sep 30              |
| **Columbia Stop Loss portal**            | 5 days            | Not stated, **not proven** | Get written confirmation that e-mail filings count when the portal is down.                                                                        | T. Campbell, Sep 30            |
| **Meridian clearinghouse**               | 72 h              | 48 h by contract           | Meets the need on paper. In February 2024 we cut the link ourselves and it was down 149 h. Agree tests for reconnecting and a backup route.        | R. Schultz, Dec 31             |

“Hours of data” is the most recent data that would be lost. Figures after the recommended change are IT estimates. “Not proven” means the figure is an estimate or is missing from the contract. Every other system and vendor meets its need. ClaimPoint makes the contact center and eligibility four hours late, but on its own does not take them past their MTD. The contract for relief examiners (Ponderosa, 72 hours) does so with no margin.

#### 6. People, places and equipment

Table 4. Resources needed as recovery proceeds (running totals; shaded where more than is held)

| **Resource**             | **8 h** | **24 h** | **48 h** | **72 h** | **10 days** | **30 days** | **Held**            |
|--------------------------|---------|----------|----------|----------|-------------|-------------|---------------------|
| People in recovery crews | 44      | 200      | 356      | 396      | 404         | 412         | –                   |
| Working from home        | 44      | 198      | 348      | 362      | 367         | 375         | 620 remote sessions |
| On-site work places      | 0       | 2        | 8        | 34       | 37          | 37          | 26 at Billings      |
| Laptops to be issued     | 6       | 56       | 102      | 105      | 105         | 110         | 60 at Billings      |
| Headsets to be issued    | 6       | 46       | 46       | 46       | 46          | 46          | 30 at Billings      |
| Mail scanners            | 0       | 0        | 0        | 4        | 4           | 4           | 1 at Billings       |
| Locking mail cages       | 0       | 0        | 0        | 3        | 3           | 3           | 1 at Billings       |
| Check printer            | 0       | 0        | 1        | 1        | 1           | 1           | 0                   |
| Check folding machine    | 0       | 0        | 1        | 1        | 1           | 1           | 0                   |
| Bank tokens to be issued | 0       | 0        | 2        | 2        | 2           | 2           | 0                   |
| Card label printers      | 0       | 0        | 0        | 0        | 2           | 2           | 1 at Billings       |

No process is due at 4 hours, and the figures at 5 days are the same as at 72 hours. Billings also holds the one mail opener needed. One more label printer can be ordered in time (5 days). Normal staff of the division at 30 days: 543.

- **Laptops and headsets: buy 45 and 16 (Caleb Thomas, September 30).** More headsets take 3 days. Without them the contact center clears its backlog after hour 72, its limit. More laptops take 10 days. Until they arrive only 98 of 140 examiners could work. On our estimate they would finish 21,700 claims a day against 22,950 arriving, so the backlog would grow. About 131 examiners are needed to recover inside the MTD.

- **Mailroom: run it at Billings in two shifts, and hold one more scanner and two more mail cages there (Ravi Schultz, November 14).** Billings has 26 places against 34 needed at 72 hours and 37 at 10 days. Two shifts cut the need to 22 and 25. They also halve the scanners in use from four to two; Billings has one, an older model. A new scanner takes 15 days to arrive. Two shifts have not been discussed with the owner, who should confirm they are workable. A trial should show that the older scanner can keep up. Travel and lodging for HQ staff must be planned.

- **Payments: move the two bank tokens held in the HQ vault to a second location (Tammy Campbell, July 31).** Four are needed. Two are kept at home, and the bank takes two business days to issue more. Agree hand folding of checks with a print shop, because a new folding machine takes 20 days.

#### 7. Main exposures

These are single points of failure. Likelihood follows the disruption log: High means a similar event in the last 24 months, Medium in the last five years, Low not in the log.

Table 5. Main exposures

| **Exposure**                                               | **Latest events in the log**                                                       | **Likelihood** | **Response**                                                |
|------------------------------------------------------------|------------------------------------------------------------------------------------|----------------|-------------------------------------------------------------|
| One HQ site for the data room, mailroom and check printing | Closed for smoke, August 2025; power loss, July 2024; burst pipe in mailroom, 2023 | High           | Sections 5 and 6                                            |
| One SQL cluster                                            | Down 14 h after a patch, January 2026                                              | High           | Warm standby                                                |
| Cascade, with one in-house medical director behind it      | Down 13 h, April 2026                                                              | High           | Contract change                                             |
| One check printer; all blank checks in the HQ vault        | Printer down 52 h, March 2025                                                      | High           | Second printer and stock at Billings                        |
| Two analysts hold the carrier portal log-ins               | Sudden leave, April 2025; two filings late                                         | High           | Give a third person a log-in (Tammy Campbell, August 31)    |
| First Garnet Bank holds the claim accounts                 | File service down 7 h, October 2024                                                | High           | Contract meets the need; keep portal access ready           |
| Meridian is the only route for electronic claims           | Link down 149 h, February 2024                                                     | Medium         | Backup route                                                |
| One platform carries every telephone line                  | Down 5 h, September 2022                                                           | Medium         | Tested at 2 h in March 2026; give hospitals a direct number |
| 27 of 68 signed stop-loss policies exist on paper only     | Burst pipe wet paper at HQ, February 2023                                          | Medium         | Scan them (Tammy Campbell, August 31)                       |
| Export of the 212 client file maps is on one HQ computer   | None                                                                               | Low            | Copy to Microsoft 365 (Nathan Hicks, August 31)             |
| Helena is the only card printer                            | None                                                                               | Low            | Contract change or second printer                           |

#### 8. Basis and next steps

The analysis assumes that HQ cannot be used for 30 days and that staff are safe and available. Two sets of owner scores were changed by agreement at interview: member health for eligibility, which shortens its MTD from 10 days to 5, and legal impact for the mailroom, which changes neither its MTD nor its RTO. Client scores follow the signed contracts. Owners and dates in this report are proposals, to be confirmed at the meeting. The accompanying workbook shows every score, formula and source.

If the Committee approves, the new restore order will be issued by September 30 and tested on November 14. We propose to report the test results and remaining gaps before the January peak.

## BIA\_Workbook\_Claims\_Admin\_2026.xlsx

[Open the file](output/BIA_Workbook_Claims_Admin_2026.xlsx) · Excel workbook, 138 KB

**Sheet: Read me**

| Claims Administration: business impact analysis 2026 |   |
|---|---|
| Garnet Range Benefit Administrators, Inc.  \|  ERM-STD-014 rev. 4  \|  July 17, 2026  \|  For approval by the Continuity Steering Committee, July 23, 2026 |   |
| Purpose | Business impact analysis of the eleven Claims Administration processes under ERM-STD-014 rev. 4. Start at sheet 1. Every figure there can be followed by its formula to a working sheet and from there to a source sheet. |
| Working sheets | 1 Summary; 2 Scores (owner and used, with reasons); 3 Loss; 4 MTD and RTO; 5 Process links; 6 System needs; 7 System gaps; 8 Vendors; 9 Readiness today; 10 Resources; 11 Equipment; 12 Exposures; 13 Actions; 14 Checks. |
| Source sheets (gray tabs) | The returns, the commitments register, the loss factors, the IT figures and the log are copied unchanged, at the same cell addresses as the originals. One column is added, marked in brown: the score for each register term. "Src Interviews" is keyed from the interview notes. |
| Colors | Blue figures are inputs. Black figures are formulas. Red marks a gap, amber a result not proven or a change, green a need that is met. |
| Terms | MTD: maximum tolerable downtime. RTO: recovery time objective, the time by which the process must be running with its recovery crew. WRT: work recovery time, after the RTO, to restart and clear the backlog. RPO: recovery point objective, the most data in hours that may be lost. HQ: Missoula … |
| Assumptions from the standard | HQ and its data room cannot be used for 30 days. Staff are safe and available. The disruption starts in the peak period. All days count alike. Peaks are taken together when losses are totaled. |
| Assumption 1 | A register term or a loss that applies "at" a point counts at that point. A 24-hour term counts in the 24-hour column. |
| Assumption 2 | Score changes in the interview notes are used because the owners have read and agreed their sections. Only two sets of scores were changed by agreement: member health for EL-01 and legal for DI-02. |
| Assumption 3 | "Vendor commitment" in the IT file (RecoverIQ, Microsoft 365) is read as a contract promise and counts as proven. Both meet the need with wide margin. The clauses should be confirmed. |
| Assumption 4 | C. Thomas's estimates for the fixes are counted from the start of the disruption, as his recovery table is. Sheet 7 section B also shows the result if they are not. None is treated as proven. |
| Assumption 5 | Likelihood is counted back from July 17, 2026 (sheet Std). The July 24, 2024 windstorm falls just inside 24 months. No rating depends on it. |
| Assumption 6 | The effect of missing laptops on adjudication assumes output falls in step with examiners equipped. The return does not give a figure for a smaller crew. |
| Assumption 7 | Action owners and dates are proposals and have not been agreed with the people named. A cost is shown only where one is on file. |
| Open points for owners | The returns do not say how many of the normal staff beyond the recovery crew could work from home, whether the two bank tokens at home belong to one releaser and one approver, or whether the mailroom crew could work two shifts. |

**Sheet: 1 Summary**

| 1. Process summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every figure on this sheet is drawn from the working sheets. Hours run from the start of the disruption. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Process | Name | Owner | MTD (h) | MTD | What decides the MTD | RTO on its own (h) | Final RTO (h) | Final RTO | Backlog cleared (h) | Brought forward by | 2024 RTO (h) | Change since 2024 | Owner asked for (h) | Against owner request | Loss at MTD (\$) |
| CM-01 | Urgent and inpatient precertification | Raul Munoz | 24 | 24 h | Client 3; Member health 4; Legal 3 | 8 | 8 | 8 h | 18.92 | - | 24 | Shorter | 4 | Longer | 60333.3 |
| MS-01 | Member and provider contact center | Alexis McCoy | 72 | 72 h | Client 4; Member health 3 | 24 | 24 | 24 h | 57.2 | - | 4 | Longer | 4 | Longer | 140000 |
| EL-01 | Eligibility file load and maintenance | Nathan Hicks | 120 | 5 d | Client 3; Member health 4 | 48 | 24 | 24 h | 45.8605 | CM-01 | 48 | Shorter | 24 | Same | 75400 |
| EL-02 | ID card and welcome kit issue | Nathan Hicks | 720 | 30 d | Client 3; Member health 3 | 240 | 240 | 10 d | 634 | - | 120 | Longer | 72 | Longer | 41500 |
| DI-01 | Electronic claims intake (837) | Ravi Schultz | 240 | 10 d | Client 3; Legal 3 | 120 | 72 | 72 h | 95.7785 | CL-01 | 24 | Longer | 24 | Longer | 51800 |
| DI-02 | Mailroom and paper claims intake | Ravi Schultz | 240 | 10 d | Client 3; Legal 3 | 72 | 72 | 72 h | 173.429 | - | 72 | Same | 72 | Same | 32800 |
| CL-01 | Claims adjudication | Christina Wagner | 240 | 10 d | Financial 3; Client 3 | 48 | 48 | 48 h | 190.845 | - | 72 | Shorter | 24 | Longer | 414100 |
| CL-02 | Appeals and grievances | Christina Wagner | 72 | 72 h | Member health 3; Legal 3 | 24 | 24 | 24 h | 64.069 | - | 72 | Shorter | 72 | Shorter | 0 |
| CF-01 | Claim funding and payment runs | Tammy Campbell | 120 | 5 d | Client 3; Legal 3 | 48 | 48 | 48 h | 94.1538 | - | 48 | Same | 24 | Longer | 156600 |
| CF-02 | Stop-loss notices and reimbursement filing | Tammy Campbell | 240 | 10 d | Financial 4; Client 3 | 72 | 72 | 72 h | 184 | - | 240 | Shorter | 240 | Shorter | 1180000 |
| CF-03 | Overpayment recovery and subrogation | Tammy Campbell | over 720 | Over 30 days | Limit not reached by 30 days | 720 | 720 | 30 d | n/a | - | 240 | Longer | 240 | Longer | n/a |
| Loss across the division, all peaks together (\$) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Point | 4 h | 8 h | 24 h | 48 h | 72 h | 5 d | 10 d | 30 d |   |   |   |   |   |   |
|   | Total loss so far | 18000 | 67000 | 134833 | 247333 | 421833 | 1,020,233.33 | 2,543,233.33 | 6,271,233.33 |   |   |   |   |   |   |
| Count of results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Processes with a shorter RTO than in 2024 | 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Processes with a longer RTO than in 2024 | 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Processes whose RTO is unchanged | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Processes whose RTO differs from the owner request | 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Systems with a time gap | 7 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Systems with a recovery point gap | 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Processes that would overrun their MTD today after the loss of HQ: systems only | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | The same, counting equipment held | 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 2 Scores**

| 2. Impact scores: owner score and score used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard section 4. Financial is calculated on sheet 3. Client follows the commitments register. Shaded cells in the right-hand block differ from the owner score. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Owner score |   |   |   |   |   |   |   | Score used |   |   |   |   |
| Process | Name | Category | 4 | 8 | 24 | 48 | 72 | 120 | 240 | 720 | 4 | 8 | 24 | 48 | 72 |
| CM-01 | Urgent and inpatient precertification | Financial | – | – | – | – | – | – | – | – | 1 | 1 | 2 | 2 | 2 |
| CM-01 | Urgent and inpatient precertification | Client and contract | 2 | 2 | 3 | 4 | 4 | 4 | 4 | 4 | 2 | 2 | 3 | 4 | 4 |
| CM-01 | Urgent and inpatient precertification | Member health | 1 | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 1 | 3 | 4 | 4 | 4 |
| CM-01 | Urgent and inpatient precertification | Legal and regulatory | 1 | 1 | 3 | 3 | 4 | 4 | 4 | 4 | 1 | 1 | 3 | 3 | 4 |
| MS-01 | Member and provider contact center | Financial | – | – | – | – | – | – | – | – | 0 | 1 | 2 | 2 | 2 |
| MS-01 | Member and provider contact center | Client and contract | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 1 | 2 | 3 | 3 | 4 |
| MS-01 | Member and provider contact center | Member health | 0 | 1 | 2 | 2 | 3 | 3 | 3 | 3 | 0 | 1 | 2 | 2 | 3 |
| MS-01 | Member and provider contact center | Legal and regulatory | 0 | 0 | 1 | 2 | 2 | 2 | 3 | 3 | 0 | 0 | 1 | 2 | 2 |
| EL-01 | Eligibility file load and maintenance | Financial | – | – | – | – | – | – | – | – | 0 | 0 | 0 | 1 | 1 |
| EL-01 | Eligibility file load and maintenance | Client and contract | 0 | 0 | 1 | 2 | 2 | 3 | 3 | 4 | 0 | 0 | 1 | 2 | 2 |
| EL-01 | Eligibility file load and maintenance | Member health | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 3 | 0 | 0 | 1 | 2 | 3 |
| EL-01 | Eligibility file load and maintenance | Legal and regulatory | 0 | 0 | 0 | 1 | 1 | 2 | 3 | 3 | 0 | 0 | 0 | 1 | 1 |
| EL-02 | ID card and welcome kit issue | Financial | – | – | – | – | – | – | – | – | 0 | 0 | 0 | 0 | 0 |
| EL-02 | ID card and welcome kit issue | Client and contract | 0 | 0 | 1 | 1 | 2 | 3 | 3 | 3 | 0 | 0 | 1 | 1 | 1 |
| EL-02 | ID card and welcome kit issue | Member health | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 3 | 0 | 0 | 0 | 0 | 1 |
| EL-02 | ID card and welcome kit issue | Legal and regulatory | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| DI-01 | Electronic claims intake (837) | Financial | – | – | – | – | – | – | – | – | 0 | 0 | 0 | 0 | 0 |
| DI-01 | Electronic claims intake (837) | Client and contract | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 4 | 0 | 0 | 1 | 1 | 2 |
| DI-01 | Electronic claims intake (837) | Member health | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 3 | 0 | 0 | 0 | 0 | 1 |
| DI-01 | Electronic claims intake (837) | Legal and regulatory | 0 | 0 | 0 | 1 | 1 | 2 | 3 | 3 | 0 | 0 | 0 | 1 | 1 |
| DI-02 | Mailroom and paper claims intake | Financial | – | – | – | – | – | – | – | – | 0 | 0 | 1 | 1 | 1 |
| DI-02 | Mailroom and paper claims intake | Client and contract | 0 | 0 | 0 | 1 | 1 | 2 | 3 | 3 | 0 | 0 | 0 | 1 | 1 |
| DI-02 | Mailroom and paper claims intake | Member health | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 1 |
| DI-02 | Mailroom and paper claims intake | Legal and regulatory | 0 | 0 | 1 | 2 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 1 | 2 |
| CL-01 | Claims adjudication | Financial | – | – | – | – | – | – | – | – | 0 | 0 | 0 | 0 | 2 |
| CL-01 | Claims adjudication | Client and contract | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 4 | 0 | 0 | 1 | 1 | 2 |
| CL-01 | Claims adjudication | Member health | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 0 | 0 | 0 | 1 | 1 |
| CL-01 | Claims adjudication | Legal and regulatory | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 0 | 0 | 0 | 1 | 1 |
| CL-02 | Appeals and grievances | Financial | – | – | – | – | – | – | – | – | 0 | 0 | 0 | 0 | 0 |
| CL-02 | Appeals and grievances | Client and contract | 0 | 0 | 1 | 1 | 1 | 2 | 3 | 3 | 0 | 0 | 1 | 1 | 1 |
| CL-02 | Appeals and grievances | Member health | 0 | 0 | 2 | 2 | 3 | 3 | 3 | 4 | 0 | 0 | 2 | 2 | 3 |
| CL-02 | Appeals and grievances | Legal and regulatory | 0 | 1 | 2 | 2 | 3 | 4 | 4 | 4 | 0 | 1 | 2 | 2 | 3 |
| CF-01 | Claim funding and payment runs | Financial | – | – | – | – | – | – | – | – | 0 | 0 | 0 | 2 | 2 |
| CF-01 | Claim funding and payment runs | Client and contract | 1 | 2 | 4 | 4 | 4 | 4 | 4 | 4 | 1 | 1 | 1 | 2 | 2 |
| CF-01 | Claim funding and payment runs | Member health | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 1 |
| CF-01 | Claim funding and payment runs | Legal and regulatory | 0 | 0 | 1 | 1 | 2 | 3 | 3 | 4 | 0 | 0 | 1 | 1 | 2 |
| CF-02 | Stop-loss notices and reimbursement filing | Financial | – | – | – | – | – | – | – | – | 0 | 0 | 0 | 0 | 0 |
| CF-02 | Stop-loss notices and reimbursement filing | Client and contract | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 3 | 0 | 0 | 0 | 0 | 1 |
| CF-02 | Stop-loss notices and reimbursement filing | Member health | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CF-02 | Stop-loss notices and reimbursement filing | Legal and regulatory | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| CF-03 | Overpayment recovery and subrogation | Financial | – | – | – | – | – | – | – | – | 0 | 0 | 0 | 0 | 0 |
| CF-03 | Overpayment recovery and subrogation | Client and contract | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| CF-03 | Overpayment recovery and subrogation | Member health | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CF-03 | Overpayment recovery and subrogation | Legal and regulatory | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

**Sheet: 3 Loss**

| 3. Financial loss over time |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard section 4. Cumulative loss in dollars at each point. Peaks are taken together, so the total is an upper figure. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Total loss by process: B + C |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Process | Name |   |   |   |   | 4 | 8 | 24 | 48 | 72 | 120 | 240 | 720 |
| CM-01 | Urgent and inpatient precertification |   |   |   |   | 18000 | 32000 | 60333.3 | 69833.3 | 79333.3 | 98333.3 | 145833 | 335833 |
| MS-01 | Member and provider contact center |   |   |   |   | 0 | 35000 | 67000 | 81000 | 140000 | 168000 | 238000 | 518000 |
| EL-01 | Eligibility file load and maintenance |   |   |   |   | 0 | 0 | 0 | 29000 | 35800 | 75400 | 109400 | 245400 |
| EL-02 | ID card and welcome kit issue |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 41500 | 41500 |
| DI-01 | Electronic claims intake (837) |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 4800 | 51800 | 99800 |
| DI-02 | Mailroom and paper claims intake |   |   |   |   | 0 | 0 | 7500 | 7500 | 7500 | 23300 | 32800 | 70800 |
| CL-01 | Claims adjudication |   |   |   |   | 0 | 0 | 0 | 0 | 99200 | 167600 | 414100 | 1288100 |
| CL-02 | Appeals and grievances |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 16200 | 31700 | 93700 |
| CF-01 | Claim funding and payment runs |   |   |   |   | 0 | 0 | 0 | 60000 | 60000 | 156600 | 298100 | 864100 |
| CF-02 | Stop-loss notices and reimbursement filing |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 310000 | 1180000 | 2630000 |
| CF-03 | Overpayment recovery and subrogation |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 84000 |
| All | Division total (upper figure) |   |   |   |   | 18000 | 67000 | 134833 | 247333 | 421833 | 1,020,233.33 | 2,543,233.33 | 6,271,233.33 |
| B. Client credits: sum of every credit in the register whose hours have been reached |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Process | Name | Source: Src Commitments, columns F and H |   |   |   | 4 | 8 | 24 | 48 | 72 | 120 | 240 | 720 |
| CM-01 | Urgent and inpatient precertification |   |   |   |   | 18000 | 32000 | 54000 | 54000 | 54000 | 54000 | 54000 | 54000 |
| MS-01 | Member and provider contact center |   |   |   |   | 0 | 35000 | 67000 | 67000 | 112000 | 112000 | 112000 | 112000 |
| EL-01 | Eligibility file load and maintenance |   |   |   |   | 0 | 0 | 0 | 29000 | 29000 | 55000 | 55000 | 55000 |
| EL-02 | ID card and welcome kit issue |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 19500 | 19500 |
| DI-01 | Electronic claims intake (837) |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DI-02 | Mailroom and paper claims intake |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 12000 | 12000 | 12000 |
| CL-01 | Claims adjudication |   |   |   |   | 0 | 0 | 0 | 0 | 87000 | 131000 | 159000 | 159000 |
| CL-02 | Appeals and grievances |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 10000 | 10000 | 10000 |
| CF-01 | Claim funding and payment runs |   |   |   |   | 0 | 0 | 0 | 54000 | 54000 | 94000 | 94000 | 94000 |
| CF-02 | Stop-loss notices and reimbursement filing |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CF-03 | Overpayment recovery and subrogation |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C. Loss factors: one-time amount at the start hour, plus the daily amount for each day after it |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Process | Name | Loss | Starts at (h) | Per day | One-time | 4 | 8 | 24 | 48 | 72 | 120 | 240 | 720 |
| CM-01 | Urgent and inpatient precertification | Contract nurse triage for overflow requests | 8 | 9500 | 0 | 0 | 0 | 6333.33 | 15833.3 | 25333.3 | 44333.3 | 91833.3 | 281833 |
| MS-01 | Member and provider contact center | Overflow answering service | 24 | 14000 | 0 | 0 | 0 | 0 | 14000 | 28000 | 56000 | 126000 | 406000 |
| EL-01 | Eligibility file load and maintenance | Manual eligibility overrides charged by the pharmacy benefit manager | 48 | 6800 | 0 | 0 | 0 | 0 | 0 | 6800 | 20400 | 54400 | 190400 |
| EL-02 | ID card and welcome kit issue | Expedited postage on late cards | 240 | 0 | 22000 | 0 | 0 | 0 | 0 | 0 | 0 | 22000 | 22000 |
| DI-01 | Electronic claims intake (837) | Clearinghouse storage charge for undelivered files | 72 | 2400 | 0 | 0 | 0 | 0 | 0 | 0 | 4800 | 16800 | 64800 |
| DI-01 | Electronic claims intake (837) | Clearinghouse retransmission of returned files | 240 | 0 | 35000 | 0 | 0 | 0 | 0 | 0 | 0 | 35000 | 35000 |
| DI-02 | Mailroom and paper claims intake | Mail redirect and secure storage | 24 | 0 | 7500 | 0 | 0 | 7500 | 7500 | 7500 | 7500 | 7500 | 7500 |
| DI-02 | Mailroom and paper claims intake | Bank lockbox used for refund checks | 72 | 1900 | 0 | 0 | 0 | 0 | 0 | 0 | 3800 | 13300 | 51300 |
| CL-01 | Claims adjudication | Overtime and contract examiners | 48 | 12200 | 0 | 0 | 0 | 0 | 0 | 12200 | 36600 | 97600 | 341600 |
| CL-01 | Claims adjudication | Provider prompt-pay discounts GRBA has guaranteed to clients | 120 | 31500 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 157500 | 787500 |
| CL-02 | Appeals and grievances | Outside counsel and expedited clinical review | 72 | 3100 | 0 | 0 | 0 | 0 | 0 | 0 | 6200 | 21700 | 83700 |
| CF-01 | Claim funding and payment runs | Bank stop, reissue and re-presentment fees | 48 | 0 | 6000 | 0 | 0 | 0 | 6000 | 6000 | 6000 | 6000 | 6000 |
| CF-01 | Claim funding and payment runs | Network discount reversals GRBA bears on late payment | 72 | 21000 | 0 | 0 | 0 | 0 | 0 | 0 | 42000 | 147000 | 567000 |
| CF-01 | Claim funding and payment runs | Late-payment interest | 72 | 7300 | 0 | 0 | 0 | 0 | 0 | 0 | 14600 | 51100 | 197100 |
| CF-02 | Stop-loss notices and reimbursement filing | Reimbursement requests that pass the carrier filing limit, first group | 120 | 0 | 310000 | 0 | 0 | 0 | 0 | 0 | 310000 | 310000 | 310000 |
| CF-02 | Stop-loss notices and reimbursement filing | Reimbursement requests that pass the carrier filing limit, second group | 240 | 0 | 870000 | 0 | 0 | 0 | 0 | 0 | 0 | 870000 | 870000 |
| CF-02 | Stop-loss notices and reimbursement filing | Reimbursement requests that pass the carrier filing limit, third group | 720 | 0 | 1450000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1450000 |
| CF-03 | Overpayment recovery and subrogation | Recoveries lost to lien and refund deadlines | 240 | 4200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 84000 |
| Fees that would be lost if a client ended its contract are not in these figures. They are dealt with in the client score (standard; Claims Finance note of June 12, 2026). |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 4 MTD and RTO**

| 4. MTD and RTO working |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard sections 5 and 6. Hours from the start of the disruption. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. MTD: first point where one category reaches 4, or two or more reach 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Process | Name | 4 | 8 | 24 | 48 | 72 | 120 | 240 | 720 | MTD (h) | MTD | What decides it |
| CM-01 | Urgent and inpatient precertification | - | - | Yes | Yes | Yes | Yes | Yes | Yes | 24 | 24 h | Client 3; Member health 4; Legal 3 |
| MS-01 | Member and provider contact center | - | - | - | - | Yes | Yes | Yes | Yes | 72 | 72 h | Client 4; Member health 3 |
| EL-01 | Eligibility file load and maintenance | - | - | - | - | - | Yes | Yes | Yes | 120 | 5 d | Client 3; Member health 4 |
| EL-02 | ID card and welcome kit issue | - | - | - | - | - | - | - | Yes | 720 | 30 d | Client 3; Member health 3 |
| DI-01 | Electronic claims intake (837) | - | - | - | - | - | - | Yes | Yes | 240 | 10 d | Client 3; Legal 3 |
| DI-02 | Mailroom and paper claims intake | - | - | - | - | - | - | Yes | Yes | 240 | 10 d | Client 3; Legal 3 |
| CL-01 | Claims adjudication | - | - | - | - | - | - | Yes | Yes | 240 | 10 d | Financial 3; Client 3 |
| CL-02 | Appeals and grievances | - | - | - | - | Yes | Yes | Yes | Yes | 72 | 72 h | Member health 3; Legal 3 |
| CF-01 | Claim funding and payment runs | - | - | - | - | - | Yes | Yes | Yes | 120 | 5 d | Client 3; Legal 3 |
| CF-02 | Stop-loss notices and reimbursement filing | - | - | - | - | - | - | Yes | Yes | 240 | 10 d | Financial 4; Client 3 |
| CF-03 | Overpayment recovery and subrogation | - | - | - | - | - | - | - | - | over 720 | Over 30 days | Limit not reached by 30 days |
| B. RTO: longest standard value for which RTO + WRT is no more than the MTD |   |   |   |   |   |   |   |   |   |   |   |   |
| WRT = restart time + (RTO x peak volume x share that comes back) / (crew throughput - peak volume). Cells show RTO + WRT in hours at each candidate RTO. Green cells are within the MTD. |   |   |   |   |   |   |   |   |   |   |   |   |
| Process | Name | 4 | 8 | 24 | 48 | 72 | 120 | 240 | 720 | RTO on its own (h) | MTD (h) | Margin at RTO (h) |
| CM-01 | Urgent and inpatient precertification | 9.96 | 18.92 | 54.76 | 108.52 | 162.28 | 269.8 | 538.6 | 1613.8 | 8 | 24 | 5.08 |
| MS-01 | Member and provider contact center | 11.2 | 20.4 | 57.2 | 112.4 | 167.6 | 278 | 554 | 1658 | 24 | 72 | 14.8 |
| EL-01 | Eligibility file load and maintenance | 10.9767 | 17.9535 | 45.8605 | 87.7209 | 129.581 | 213.302 | 422.605 | 1259.81 | 48 | 120 | 32.2791 |
| EL-02 | ID card and welcome kit issue | 14.5 | 25 | 67 | 130 | 193 | 319 | 634 | 1894 | 240 | 720 | 86 |
| DI-01 | Electronic claims intake (837) | 8.1544 | 13.3087 | 33.9262 | 64.8523 | 95.7785 | 157.631 | 312.262 | 930.785 | 120 | 240 | 82.3691 |
| DI-02 | Mailroom and paper claims intake | 11.5238 | 21.0476 | 59.1429 | 116.286 | 173.429 | 287.714 | 573.429 | 1716.29 | 72 | 240 | 66.5714 |
| CL-01 | Claims adjudication | 21.4037 | 36.8075 | 98.4224 | 190.845 | 283.267 | 468.112 | 930.224 | 2778.67 | 48 | 240 | 49.1553 |
| CL-02 | Appeals and grievances | 12.3448 | 22.6897 | 64.069 | 126.138 | 188.207 | 312.345 | 622.69 | 1864.07 | 24 | 72 | 7.931 |
| CF-01 | Claim funding and payment runs | 15.1795 | 22.359 | 51.0769 | 94.1538 | 137.231 | 223.385 | 438.769 | 1300.31 | 48 | 120 | 25.8462 |
| CF-02 | Stop-loss notices and reimbursement filing | 14 | 24 | 64 | 124 | 184 | 304 | 604 | 1804 | 72 | 240 | 56 |
| CF-03 | Overpayment recovery and subrogation | 18 | 32 | 88 | 172 | 256 | 424 | 844 | 2524 | 720 | over 720 | n/a |
| C. Working at the final RTO (after links between processes, sheet 5) |   |   |   |   |   |   |   |   |   |   |   |   |
| Process | Name | Peak per day | Share that comes back | Crew throughput per day | Restart (h) | Final RTO (h) | WRT (h) | Backlog cleared at (h) | MTD (h) | Within MTD? |   |   |
| CM-01 | Urgent and inpatient precertification | 310 | 1 | 560 | 1 | 8 | 10.92 | 18.92 | 24 | Yes |   |   |
| MS-01 | Member and provider contact center | 3900 | 0.4 | 5100 | 2 | 24 | 33.2 | 57.2 | 72 | Yes |   |   |
| EL-01 | Eligibility file load and maintenance | 64 | 1 | 150 | 4 | 24 | 21.8605 | 45.8605 | 120 | Yes |   |   |
| EL-02 | ID card and welcome kit issue | 2600 | 1 | 4200 | 4 | 240 | 394 | 634 | 720 | Yes |   |   |
| DI-01 | Electronic claims intake (837) | 21500 | 1 | 96000 | 3 | 72 | 23.7785 | 95.7785 | 240 | Yes |   |   |
| DI-02 | Mailroom and paper claims intake | 1450 | 1 | 2500 | 2 | 72 | 101.429 | 173.429 | 240 | Yes |   |   |
| CL-01 | Claims adjudication | 22950 | 1 | 31000 | 6 | 48 | 142.845 | 190.845 | 240 | Yes |   |   |
| CL-02 | Appeals and grievances | 46 | 1 | 75 | 2 | 24 | 40.069 | 64.069 | 72 | Yes |   |   |
| CF-01 | Claim funding and payment runs | 6200 | 1 | 14000 | 8 | 48 | 46.1538 | 94.1538 | 120 | Yes |   |   |
| CF-02 | Stop-loss notices and reimbursement filing | 18 | 1 | 30 | 4 | 72 | 112 | 184 | 240 | Yes |   |   |
| CF-03 | Overpayment recovery and subrogation | 30 | 1 | 42 | 4 | 720 | 1804 | 2524 | over 720 | No limit set |   |   |
| CF-03: the MTD is over 30 days, so the RTO is 30 days by section 6 of the standard. Its backlog would take about 75 days more to clear with a crew of 8; normal staff would shorten this. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 5 Process links**

| 5. Links between processes |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Standard section 7. A supplier must be back by the later of the RTO of the process it supplies and the time that process can run without it. |   |   |   |   |   |   |   |   |   |
| A. Links |   |   |   |   |   |   |   |   |   |
| Process supplied | Supplier | Supplying process | Hours without | RTO of process supplied (own) | Supplier needed at: pass 1 | RTO of process supplied after pass 1 | Supplier needed at: pass 2 | Key | How it manages |
| CM-01 | EL-01 | Eligibility file load and maintenance | 24 | 8 | 24 | 8 | 24 | EL-01\|24 | Uses the last eligibility snapshot. After a day too many new and ended members are wrong. |
| MS-01 | EL-01 | Eligibility file load and maintenance | 48 | 24 | 48 | 24 | 48 | EL-01\|48 | Agents warn callers that coverage shown may be out of date |
| MS-01 | CL-01 | Claims adjudication | 120 | 24 | 120 | 24 | 120 | CL-01\|120 | Agents can give status as of the last good day |
| EL-02 | EL-01 | Eligibility file load and maintenance | 240 | 240 | 240 | 240 | 240 | EL-01\|240 | Cards need a loaded member record |
| CL-01 | EL-01 | Eligibility file load and maintenance | 48 | 48 | 48 | 48 | 48 | EL-01\|48 | Last snapshot; claims for new members are pended |
| CL-01 | DI-01 | Electronic claims intake (837) | 72 | 48 | 72 | 48 | 72 | DI-01\|72 | Works the claims already in inventory, about three days |
| CL-01 | DI-02 | Mailroom and paper claims intake | 120 | 48 | 120 | 48 | 120 | DI-02\|120 | Paper is about 6% of claims |
| CL-01 | CM-01 | Urgent and inpatient precertification | 72 | 48 | 72 | 48 | 72 | CM-01\|72 | Claims that need an authorization are pended |
| CL-02 | DI-02 | Mailroom and paper claims intake | 72 | 24 | 72 | 24 | 72 | DI-02\|72 | Members can fax or call in the meantime |
| CL-02 | CL-01 | Claims adjudication | 120 | 24 | 120 | 24 | 120 | CL-01\|120 | Claim history as of last good day |
| CF-01 | CL-01 | Claims adjudication | 120 | 48 | 120 | 48 | 120 | CL-01\|120 | Pays claims already approved |
| CF-01 | EL-01 | Eligibility file load and maintenance | 72 | 48 | 72 | 48 | 72 | EL-01\|72 | Client funding splits use member counts |
| CF-02 | CL-01 | Claims adjudication | 120 | 72 | 120 | 72 | 120 | CL-01\|120 | Paid claim reports as of last good day |
| CF-02 | CF-01 | Claim funding and payment runs | 240 | 72 | 240 | 72 | 240 | CF-01\|240 | Proof of payment goes with the request |
| CF-03 | CL-01 | Claims adjudication | 720 | 720 | 720 | 720 | 720 | CL-01\|720 | - |
| CF-03 | CF-01 | Claim funding and payment runs | 240 | 720 | 720 | 720 | 720 | CF-01\|720 | Refund posting |
| B. Final RTO |   |   |   |   |   |   |   |   |   |
| The test is run twice, because bringing one supplier forward can bring its own suppliers forward. Pass 2 changes nothing further (sheet 14). |   |   |   |   |   |   |   |   |   |
| Process |   | RTO on its own (h) | Earliest need, pass 1 | RTO after pass 1 | Earliest need, pass 2 |   | Final RTO (h) | Brought forward? | Process that caused the change |
| CM-01 |   | 8 | 72 | 8 | 72 |   | 8 | No | - |
| MS-01 |   | 24 | none | 24 | none |   | 24 | No | - |
| EL-01 |   | 48 | 24 | 24 | 24 |   | 24 | Yes | CM-01 needs it at 24 h |
| EL-02 |   | 240 | none | 240 | none |   | 240 | No | - |
| DI-01 |   | 120 | 72 | 72 | 72 |   | 72 | Yes | CL-01 needs it at 72 h |
| DI-02 |   | 72 | 72 | 72 | 72 |   | 72 | No | - |
| CL-01 |   | 48 | 120 | 48 | 120 |   | 48 | No | - |
| CL-02 |   | 24 | none | 24 | none |   | 24 | No | - |
| CF-01 |   | 48 | 240 | 48 | 240 |   | 48 | No | - |
| CF-02 |   | 72 | none | 72 | none |   | 72 | No | - |
| CF-03 |   | 720 | none | 720 | none |   | 720 | No | - |

**Sheet: 6 System needs**

| 6. When each process needs each system |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard section 8. Needed at = later of the final RTO of the process and the hours it can work without the system. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Process | System ID | System | Hours without | Data loss accepted (h) | Final RTO (h) | Needed at (h) | Recovery time today (h) | Late by (h) | Holds up restart until (h) | Workaround on file | Key | Key (data) | Key (restart) |
| CM-01 | APP-02 | AuthTrack | 4 | 1 | 8 | 8 | 26 | 18 | 26 | Paper request form UM-7, keyed later | APP-02\|8 | APP-02\|1 | CM-01\|26 |
| CM-01 | APP-01 | ClaimPoint | 24 | 24 | 8 | 24 | 28 | 4 | 28 | Benefit summaries printed each night | APP-01\|24 | APP-01\|24 | CM-01\|28 |
| CM-01 | APP-03 | Contact center platform | 0 | n/a | 8 | 8 | 2 | 0 | 2 | None. The urgent line runs on this platform. | APP-03\|8 | APP-03\|n/a | CM-01\|2 |
| CM-01 | APP-14 | Microsoft 365 | 24 | 24 | 8 | 24 | 4 | 0 | 0 | Fax | APP-14\|24 | APP-14\|24 | CM-01\|0 |
| CM-01 | INF-03 | Remote access (VPN) | 0 | n/a | 8 | 8 | 3 | 0 | 3 | None. All nurses work from home. | INF-03\|8 | INF-03\|n/a | CM-01\|3 |
| MS-01 | APP-03 | Contact center platform | 0 | 24 | 24 | 24 | 2 | 0 | 2 | None | APP-03\|24 | APP-03\|24 | MS-01\|2 |
| MS-01 | APP-01 | ClaimPoint | 24 | 24 | 24 | 24 | 28 | 4 | 28 | Take messages and call back | APP-01\|24 | APP-01\|24 | MS-01\|28 |
| MS-01 | APP-02 | AuthTrack | 48 | 24 | 24 | 48 | 26 | 0 | 0 | Transfer to Care Management | APP-02\|48 | APP-02\|24 | MS-01\|0 |
| MS-01 | APP-04 | MemberLink | 72 | 24 | 24 | 72 | 40 | 0 | 0 | Phone | APP-04\|72 | APP-04\|24 | MS-01\|0 |
| MS-01 | APP-07 | DocuVault | 72 | 24 | 24 | 72 | 52 | 0 | 0 | Ask caller to resend | APP-07\|72 | APP-07\|24 | MS-01\|0 |
| MS-01 | INF-03 | Remote access (VPN) | 0 | n/a | 24 | 24 | 3 | 0 | 3 | None | INF-03\|24 | INF-03\|n/a | MS-01\|3 |
| EL-01 | APP-05 | EligiFlow | 0 | 24 | 24 | 24 | 22 | 0 | 22 | None | APP-05\|24 | APP-05\|24 | EL-01\|22 |
| EL-01 | APP-01 | ClaimPoint | 0 | 24 | 24 | 24 | 28 | 4 | 28 | None | APP-01\|24 | APP-01\|24 | EL-01\|28 |
| EL-01 | INF-04 | File transfer server | 0 | n/a | 24 | 24 | 9 | 0 | 9 | None | INF-04\|24 | INF-04\|n/a | EL-01\|9 |
| EL-01 | INF-03 | Remote access (VPN) | 0 | n/a | 24 | 24 | 3 | 0 | 3 | None | INF-03\|24 | INF-03\|n/a | EL-01\|3 |
| EL-02 | APP-13 | CardStream | 0 | 24 | 240 | 240 | 110 | 0 | 110 | None | APP-13\|240 | APP-13\|24 | EL-02\|110 |
| EL-02 | APP-01 | ClaimPoint | 120 | 24 | 240 | 240 | 28 | 0 | 0 | Last extract | APP-01\|240 | APP-01\|24 | EL-02\|0 |
| EL-02 | APP-04 | MemberLink | 240 | 24 | 240 | 240 | 40 | 0 | 0 | Temporary card by fax | APP-04\|240 | APP-04\|24 | EL-02\|0 |
| DI-01 | APP-06 | EDI Gateway | 0 | 24 | 72 | 72 | 30 | 0 | 30 | None. Clearinghouse can resend for 7 days. | APP-06\|72 | APP-06\|24 | DI-01\|30 |
| DI-01 | INF-04 | File transfer server | 0 | n/a | 72 | 72 | 9 | 0 | 9 | None | INF-04\|72 | INF-04\|n/a | DI-01\|9 |
| EL-02 | INF-03 | Remote access (VPN) | 24 | n/a | 240 | 240 | 3 | 0 | 0 | Come in to HQ or Billings | INF-03\|240 | INF-03\|n/a | EL-02\|0 |
| DI-01 | INF-03 | Remote access (VPN) | 0 | n/a | 72 | 72 | 3 | 0 | 3 | None | INF-03\|72 | INF-03\|n/a | DI-01\|3 |
| DI-01 | APP-01 | ClaimPoint | 72 | 24 | 72 | 72 | 28 | 0 | 0 | Files wait in the gateway | APP-01\|72 | APP-01\|24 | DI-01\|0 |
| DI-02 | APP-07 | DocuVault | 24 | 24 | 72 | 72 | 52 | 0 | 52 | Open, sort and hold | APP-07\|72 | APP-07\|24 | DI-02\|52 |
| DI-02 | APP-01 | ClaimPoint | 120 | 24 | 72 | 120 | 28 | 0 | 0 | Key later | APP-01\|120 | APP-01\|24 | DI-02\|0 |
| CL-01 | APP-01 | ClaimPoint | 0 | 2 | 48 | 48 | 28 | 0 | 28 | None | APP-01\|48 | APP-01\|2 | CL-01\|28 |
| CL-01 | APP-07 | DocuVault | 72 | 24 | 48 | 72 | 52 | 0 | 0 | Work electronic claims first | APP-07\|72 | APP-07\|24 | CL-01\|0 |
| CL-01 | APP-02 | AuthTrack | 72 | 24 | 48 | 72 | 26 | 0 | 0 | Pend | APP-02\|72 | APP-02\|24 | CL-01\|0 |
| CL-01 | INF-03 | Remote access (VPN) | 0 | n/a | 48 | 48 | 3 | 0 | 3 | None | INF-03\|48 | INF-03\|n/a | CL-01\|3 |
| CL-02 | APP-10 | AppealsLog | 8 | 4 | 24 | 24 | 70 | 46 | 70 | Paper log | APP-10\|24 | APP-10\|4 | CL-02\|70 |
| CL-02 | APP-07 | DocuVault | 8 | 8 | 24 | 24 | 52 | 28 | 52 | None beyond files already open. Case files are images only. | APP-07\|24 | APP-07\|8 | CL-02\|52 |
| CL-02 | APP-01 | ClaimPoint | 24 | 24 | 24 | 24 | 28 | 4 | 28 | Printed claim history | APP-01\|24 | APP-01\|24 | CL-02\|28 |
| CL-02 | APP-02 | AuthTrack | 24 | 24 | 24 | 24 | 26 | 2 | 26 | Call Care Management | APP-02\|24 | APP-02\|24 | CL-02\|26 |
| CL-02 | APP-14 | Microsoft 365 | 24 | 24 | 24 | 24 | 4 | 0 | 0 | Fax | APP-14\|24 | APP-14\|24 | CL-02\|0 |
| CL-02 | INF-03 | Remote access (VPN) | 0 | n/a | 24 | 24 | 3 | 0 | 3 | None | INF-03\|24 | INF-03\|n/a | CL-02\|3 |
| CF-01 | APP-08 | FundTrak | 0 | 1 | 48 | 48 | 43 | 0 | 43 | None. Dual approval is in the system. | APP-08\|48 | APP-08\|1 | CF-01\|43 |
| CF-01 | APP-01 | ClaimPoint | 0 | 4 | 48 | 48 | 28 | 0 | 28 | None | APP-01\|48 | APP-01\|4 | CF-01\|28 |
| CF-01 | APP-09 | CheckWorks | 72 | 24 | 48 | 72 | 96 | 24 | 0 | Electronic payments go without it. Checks are 22% of payments. | APP-09\|72 | APP-09\|24 | CF-01\|0 |
| CF-01 | INF-04 | File transfer server | 24 | n/a | 48 | 48 | 9 | 0 | 0 | Bank portal upload, small files only | INF-04\|48 | INF-04\|n/a | CF-01\|0 |
| CF-01 | INF-03 | Remote access (VPN) | 0 | n/a | 48 | 48 | 3 | 0 | 3 | None | INF-03\|48 | INF-03\|n/a | CF-01\|3 |
| CF-02 | APP-11 | StopLoss Manager | 24 | 24 | 72 | 72 | 168 | 96 | 168 | Carrier forms by hand | APP-11\|72 | APP-11\|24 | CF-02\|168 |
| CF-02 | INF-03 | Remote access (VPN) | 0 | n/a | 72 | 72 | 3 | 0 | 3 | None | INF-03\|72 | INF-03\|n/a | CF-02\|3 |
| CF-02 | APP-01 | ClaimPoint | 72 | 24 | 72 | 72 | 28 | 0 | 0 | Last paid claim report | APP-01\|72 | APP-01\|24 | CF-02\|0 |
| CF-02 | APP-07 | DocuVault | 72 | 24 | 72 | 72 | 52 | 0 | 0 | Ask provider for records | APP-07\|72 | APP-07\|24 | CF-02\|0 |
| CF-03 | APP-12 | RecoverIQ | 240 | 72 | 720 | 720 | 72 | 0 | 0 | Spreadsheet | APP-12\|720 | APP-12\|72 | CF-03\|0 |
| CF-03 | INF-03 | Remote access (VPN) | 24 | n/a | 720 | 720 | 3 | 0 | 0 | Come in to HQ or Billings | INF-03\|720 | INF-03\|n/a | CF-03\|0 |
| CF-03 | APP-01 | ClaimPoint | 240 | 24 | 720 | 720 | 28 | 0 | 0 | Last extract | APP-01\|720 | APP-01\|24 | CF-03\|0 |
| "Holds up restart until" is used on sheet 9. It is the recovery time today where that is later than the process can work without the system. CheckWorks is left out because electronic payments (78% of payments) go without it; checks are dealt with separately. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 7 System gaps**

| 7. Systems: required against present capability |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard section 8. Required time is the shortest across all users and across all systems that rely on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Required recovery time and recovery point against IT figures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| System ID | System | Direct need (h) | Pass 1 | Pass 2 | Pass 3 | Required time (h) | Set by | Today (h) | Basis | Time gap (h) | Time result | Required RPO (h) | Set by | RPO today (h) | RPO result |
| APP-01 | ClaimPoint | 24 | 24 | 24 | 24 | 24 | CM-01 +3 more | 28 | Test | 4 | Gap | 2 | CL-01 | 0.25 | Meets |
| APP-02 | AuthTrack | 8 | 8 | 8 | 8 | 8 | CM-01 | 26 | Test | 18 | Gap | 1 | CM-01 | 24 | Gap |
| APP-03 | Contact center platform | 8 | 8 | 8 | 8 | 8 | CM-01 | 2 | Test | 0 | Meets | 24 | MS-01 | 1 | Meets |
| APP-04 | MemberLink | 72 | 72 | 72 | 72 | 72 | MS-01 | 40 | Test | 0 | Meets | 24 | MS-01 +1 more | 12 | Meets |
| APP-05 | EligiFlow | 24 | 24 | 24 | 24 | 24 | EL-01 | 22 | Test | 0 | Meets | 24 | EL-01 | 24 | Meets |
| APP-06 | EDI Gateway | 72 | 72 | 72 | 72 | 72 | DI-01 | 30 | Test | 0 | Meets | 24 | DI-01 | 12 | Meets |
| APP-07 | DocuVault | 24 | 24 | 24 | 24 | 24 | CL-02 | 52 | Test | 28 | Gap | 8 | CL-02 | 24 | Gap |
| APP-08 | FundTrak | 48 | 48 | 48 | 48 | 48 | CF-01 | 43 | Test | 0 | Meets | 1 | CF-01 | 4 | Gap |
| APP-09 | CheckWorks | 72 | 72 | 72 | 72 | 72 | CF-01 | 96 | Estimate | 24 | Gap, and not proven | 24 | CF-01 | 24 | Not proven |
| APP-10 | AppealsLog | 24 | 24 | 24 | 24 | 24 | CL-02 | 70 | Test | 46 | Gap | 4 | CL-02 | 24 | Gap |
| APP-11 | StopLoss Manager | 72 | 72 | 72 | 72 | 72 | CF-02 | 168 | Estimate | 96 | Gap, and not proven | 24 | CF-02 | 24 | Not proven |
| APP-12 | RecoverIQ | 720 | 720 | 720 | 720 | 720 | CF-03 | 72 | Vendor commitment | 0 | Meets | 72 | CF-03 | 24 | Meets |
| APP-13 | CardStream | 240 | 240 | 240 | 240 | 240 | EL-02 | 110 | Test | 0 | Meets | 24 | EL-02 | 24 | Meets |
| APP-14 | Microsoft 365 | 24 | 24 | 24 | 24 | 24 | CM-01 +1 more | 4 | Vendor commitment | 0 | Meets | 24 | CM-01 +1 more | 1 | Meets |
| INF-01 | Identity services | 9999 | 8 | 8 | 8 | 8 | APP-02 | 5 | Test | 0 | Meets | n/a | - | 0.25 | n/a |
| INF-02 | SQL cluster | 9999 | 8 | 8 | 8 | 8 | APP-02 | 18 | Test | 10 | Gap | n/a | - | n/a | n/a |
| INF-03 | Remote access (VPN) | 8 | 8 | 8 | 8 | 8 | CM-01 | 3 | Test | 0 | Meets | n/a | - | n/a | n/a |
| INF-04 | File transfer server | 24 | 24 | 24 | 24 | 24 | EL-01 | 9 | Test | 0 | Meets | n/a | - | n/a | n/a |
| B. What the recommended fixes would deliver (estimates by C. Thomas, June 25, 2026; none counts as proven until tested) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Input |   | Hours | Source |   |   |   |   |   | System | Required (h) | Today (h) | Other fixes, SQL still cold (h) | With warm standby at 4 h (h) | If 2 h to declare come on top (h) | If it starts only after identity (h) |
| Warm SQL standby, hours to up |   | 4 | Interview June 25: "about 4 hours" |   |   |   |   |   | SQL cluster | 8 | 18 | 18 | 4 | 6 | 9 |
| AuthTrack after SQL, once copied to Billings |   | 2 | Interview June 25 |   |   |   |   |   | AuthTrack | 8 | 26 | 20 | 6 | 8 | 11 |
| Interface restart today |   | 9 | Src IT systems J5 |   |   |   |   |   | ClaimPoint | 24 | 28 | 23 | 9 | 11 | 14 |
| Interface restart with script |   | 4 | Interview June 25 |   |   |   |   |   | AppealsLog | 24 | 70 | 21 | 7 | 9 | 12 |
| AppealsLog after SQL |   | 3 | Interview June 25 |   |   |   |   |   | StopLoss Manager | 72 | 168 | 24 | 10 | 12 | 15 |
| StopLoss Manager after SQL |   | 6 | Interview June 25 |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours to declare (if not included in the 4) |   | 2 | Src IT systems A2 |   |   |   |   |   |   |   |   |   |   |   |   |
| SQL cold standby today |   | 18 | Src IT systems G20 |   |   |   |   |   |   |   |   |   |   |   |   |
| Identity services today |   | 5 | Src IT systems G19 |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Which system relies on which (from Src IT systems, column E) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| System | Name | Relies on | Need: pass 1 | Pass 2 | Pass 3 | Key | Found in source? |   |   |   |   |   |   |   |   |
| APP-01 | ClaimPoint | INF-01 | 24 | 24 | 24 | INF-01\|24 | Yes |   |   |   |   |   |   |   |   |
| APP-01 | ClaimPoint | INF-02 | 24 | 24 | 24 | INF-02\|24 | Yes |   |   |   |   |   |   |   |   |
| APP-02 | AuthTrack | INF-01 | 8 | 8 | 8 | INF-01\|8 | Yes |   |   |   |   |   |   |   |   |
| APP-02 | AuthTrack | INF-02 | 8 | 8 | 8 | INF-02\|8 | Yes |   |   |   |   |   |   |   |   |
| APP-04 | MemberLink | APP-01 | 72 | 72 | 72 | APP-01\|72 | Yes |   |   |   |   |   |   |   |   |
| APP-05 | EligiFlow | INF-01 | 24 | 24 | 24 | INF-01\|24 | Yes |   |   |   |   |   |   |   |   |
| APP-05 | EligiFlow | INF-02 | 24 | 24 | 24 | INF-02\|24 | Yes |   |   |   |   |   |   |   |   |
| APP-05 | EligiFlow | INF-04 | 24 | 24 | 24 | INF-04\|24 | Yes |   |   |   |   |   |   |   |   |
| APP-06 | EDI Gateway | INF-01 | 72 | 72 | 72 | INF-01\|72 | Yes |   |   |   |   |   |   |   |   |
| APP-06 | EDI Gateway | INF-02 | 72 | 72 | 72 | INF-02\|72 | Yes |   |   |   |   |   |   |   |   |
| APP-06 | EDI Gateway | INF-04 | 72 | 72 | 72 | INF-04\|72 | Yes |   |   |   |   |   |   |   |   |
| APP-07 | DocuVault | INF-01 | 24 | 24 | 24 | INF-01\|24 | Yes |   |   |   |   |   |   |   |   |
| APP-07 | DocuVault | INF-02 | 24 | 24 | 24 | INF-02\|24 | Yes |   |   |   |   |   |   |   |   |
| APP-08 | FundTrak | INF-01 | 48 | 48 | 48 | INF-01\|48 | Yes |   |   |   |   |   |   |   |   |
| APP-08 | FundTrak | INF-02 | 48 | 48 | 48 | INF-02\|48 | Yes |   |   |   |   |   |   |   |   |
| APP-08 | FundTrak | INF-04 | 48 | 48 | 48 | INF-04\|48 | Yes |   |   |   |   |   |   |   |   |
| APP-09 | CheckWorks | INF-01 | 72 | 72 | 72 | INF-01\|72 | Yes |   |   |   |   |   |   |   |   |
| APP-09 | CheckWorks | APP-08 | 72 | 72 | 72 | APP-08\|72 | Yes |   |   |   |   |   |   |   |   |
| APP-10 | AppealsLog | INF-01 | 24 | 24 | 24 | INF-01\|24 | Yes |   |   |   |   |   |   |   |   |
| APP-10 | AppealsLog | INF-02 | 24 | 24 | 24 | INF-02\|24 | Yes |   |   |   |   |   |   |   |   |
| APP-11 | StopLoss Manager | INF-01 | 72 | 72 | 72 | INF-01\|72 | Yes |   |   |   |   |   |   |   |   |
| APP-11 | StopLoss Manager | INF-02 | 72 | 72 | 72 | INF-02\|72 | Yes |   |   |   |   |   |   |   |   |
| APP-12 | RecoverIQ | INF-01 | 720 | 720 | 720 | INF-01\|720 | Yes |   |   |   |   |   |   |   |   |
| APP-13 | CardStream | INF-01 | 240 | 240 | 240 | INF-01\|240 | Yes |   |   |   |   |   |   |   |   |
| APP-13 | CardStream | INF-02 | 240 | 240 | 240 | INF-02\|240 | Yes |   |   |   |   |   |   |   |   |

… (5 more rows and more columns in the original file)

**Sheet: 8 Vendors**

| 8. Vendors: required against contracted recovery |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Standard section 8. A time promised in a contract counts as proven. A time not stated does not. |   |   |   |   |   |   |   |   |   |   |
| Process | Vendor | Service | Hours without | Final RTO (h) | Needed at (h) | Contract time (h) | Contract reference | Gap (h) | Result | Comment and recommendation |
| CM-01 | Cascade Physician Review LLC | Physician reviewers for denials | 24 | 8 | 24 | 48 | VC-2291 s. 11 | 24 | Gap | Amend VC-2291 to 24 h, or sign a second reviewer. In-house cover is one person. Reviewers are needed for denials only, so approvals continue. |
| MS-01 | LinguaBridge Interpreting | Interpreters by phone | 24 | 24 | 24 | 8 | VC-2174 s. 9 | 0 | Meets | None needed. |
| EL-01 | Summit Rx Solutions | Pharmacy benefit manager; takes the daily eligibility feed | 24 | 24 | 24 | 12 | VC-1986 s. 14 | 0 | Meets | None needed. |
| EL-02 | Helena Card &amp; Mail | Prints and mails cards | 48 | 240 | 240 | 360 | VC-2240 s. 7 | 120 | Gap | Amend VC-2240 to 10 days, or sign a second card printer. As contracted, cards would restart on day 15 and the backlog would run past the MTD. |
| DI-01 | Meridian Claims Exchange | Clearinghouse | 0 | 72 | 72 | 48 | VC-1902 s. 12 | 0 | Meets | Contract meets the need, but in February 2024 the link was down for 149 h because GRBA itself cut it. The contract does not cover that. Agree reconnection tests with Meridian and a backup route. |
| DI-02 | Rimrock Courier Service | Post office pickup, HQ and Billings | 24 | 72 | 72 | 24 | VC-2305 s. 4 | 0 | Meets | None needed. |
| CL-01 | Ponderosa Claims Staffing | Contract examiners | 72 | 48 | 72 | 72 | VC-2266 s. 3 | 0 | Meets | Meets the need with no margin. Keep the term when VC-2266 is renewed. |
| CL-02 | Northgate Independent Review | External review referrals | 72 | 24 | 72 | not stated | VC-2118, no recovery clause | ? | Not proven | No recovery clause. Add 72 h to VC-2118, or name a second review organization. Counted as not proven. |
| CF-01 | First Garnet Bank | Claim accounts, electronic payment files | 24 | 48 | 48 | 24 | VC-1871 s. 16 | 0 | Meets | None needed. |
| CF-02 | Columbia Stop Loss Underwriters | Carrier filing portal (42 of 68 plans) | 120 | 72 | 120 | not stated | Policy terms; filings also taken by e-mail | ? | Not proven | No time stated. Obtain written confirmation that e-mail filing is accepted and dated on receipt when the portal is down. Counted as not proven. |
| The contact center platform is a vendor cloud service and is dealt with as a system (APP-03, sheet 7). |   |   |   |   |   |   |   |   |   |   |

**Sheet: 9 Readiness today**

| 9. What present capability would deliver |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| When each process could restart with what is in place today, and whether its backlog would be cleared inside the MTD. |   |   |   |   |   |   |   |   |   |   |   |
| A. After the loss of HQ: systems only, with a full and equipped crew |   |   |   |   |   |   |   |   |   |   |   |
| Process | Name | Final RTO (h) | MTD (h) | Last system to come back (h) | System | Restart today (h) | RTO met today? | Backlog cleared today (h) | Inside MTD, systems only? | Inside MTD, with equipment held (B)? | Remarks |
| CM-01 | Urgent and inpatient precertification | 8 | 24 | 28 | ClaimPoint | 28 | No | 63.72 | No | No | AuthTrack is back at 26 h and ClaimPoint at 28 h. Either is past the MTD. |
| MS-01 | Member and provider contact center | 24 | 72 | 28 | ClaimPoint | 28 | No | 66.4 | Yes | No | Phones are up in 2 h; agents could take messages. Four hours late on ClaimPoint. Short of headsets. |
| EL-01 | Eligibility file load and maintenance | 24 | 120 | 28 | ClaimPoint | 28 | No | 52.8372 | Yes | Yes | Four hours late on ClaimPoint, but well inside the MTD. |
| EL-02 | ID card and welcome kit issue | 240 | 720 | 110 | CardStream | 110 | Yes | 292.75 | Yes | Yes | Systems are in time. |
| DI-01 | Electronic claims intake (837) | 72 | 240 | 30 | EDI Gateway | 30 | Yes | 41.6577 | Yes | Yes | Systems are in time. |
| DI-02 | Mailroom and paper claims intake | 72 | 240 | 52 | DocuVault | 52 | Yes | 125.809 | Yes | No | Systems are in time. Billings holds one scanner of the four needed. |
| CL-01 | Claims adjudication | 48 | 240 | 28 | ClaimPoint | 28 | Yes | 113.826 | Yes | No | Systems are in time. 44 examiners have no laptop and the stock does not cover them. |
| CL-02 | Appeals and grievances | 24 | 72 | 70 | AppealsLog | 70 | No | 183.035 | No | No | AppealsLog is last in the restore order under the 2024 tiers. |
| CF-01 | Claim funding and payment runs | 48 | 120 | 43 | FundTrak | 43 | Yes | 85.1795 | Yes | Yes | Electronic payments only. Checks (22% of payments) wait for CheckWorks, 96 h by estimate against 72 h needed. |
| CF-02 | Stop-loss notices and reimbursement filing | 72 | 240 | 168 | StopLoss Manager | 168 | No | 424 | No | No | 168 h is an estimate. By 10 days the loss passes \$1 million. |
| CF-03 | Overpayment recovery and subrogation | 720 | over 720 | 0 | None late | 0 | Yes | 4 | No limit set | No limit set | No concern. |
|   | Processes that would overrun their MTD today |   |   |   |   |   |   |   | 3 | 6 |   |
| B. The same, limited by equipment held today (analyst estimate: output falls in step with equipment held) |   |   |   |   |   |   |   |   |   |   |   |
| These three are the processes whose crew is short of equipment at the time of restart, so that backlog cannot be cleared in time. Stock goes first to the process with the earliest RTO. |   |   |   |   |   |   |   |   |   |   |   |
| Process | Name | Item | Needed | Available | More arrives at (h) | Output a day | Arriving a day at peak | Backlog cleared (h) | MTD (h) | Inside MTD? | How available is counted |
| MS-01 | Member and provider contact center | Headsets | 118 | 102 | 72 | 4408.47 | 3900 | 115.904 | 72 | No | 78 at home, plus stock of 30 less 6 for precertification. More take 3 days. |
| DI-02 | Mailroom and paper claims intake | Scanners | 4 | 1 | 360 | 625 | 1450 | never | 240 | No | One at Billings. More take 15 days. |
| CL-01 | Claims adjudication | Laptops | 140 | 98 | 240 | 21700 | 22950 | never | 240 | No | See sheet 10, section C. More take 10 days. |
| C. If a vendor is the cause: contracts that are longer than the need |   |   |   |   |   |   |   |   |   |   |   |
| Process | Vendor | Final RTO (h) | MTD (h) | Contract time (h) | Effect |   |   | Backlog cleared (h) | Inside MTD? |   | Remarks |
| EL-02 | Helena Card &amp; Mail | 240 | 720 | 360 | All card printing stops |   |   | 949 | No |   | Helena Card &amp; Mail has 15 days by contract. |
| CM-01 | Cascade Physician Review LLC | 8 | 24 | 48 | Denials stop; approvals go on |   |   | n/a | In part |   | Cascade has 48 h against a need of 24 h. One in-house medical director can cover for a time. |

**Sheet: 10 Resources**

| 10. Resources as recovery proceeds |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard section 9. Running totals. A process enters the total at its final RTO with its recovery crew. |   |   |   |   |   |   |   |   |   |   |   |
| A. Inputs by process |   |   |   |   |   |   |   |   |   |   |   |
| Process | Final RTO (h) | Normal staff | Recovery crew | Remote | On site | Laptop at home | Extra laptops needed |   |   |   |   |
| CM-01 | 8 | 62 | 44 | 44 | 0 | 38 | 6 |   |   |   |   |
| MS-01 | 24 | 148 | 118 | 118 | 0 | 78 | 40 |   |   |   |   |
| EL-01 | 24 | 31 | 22 | 22 | 0 | 17 | 5 |   |   |   |   |
| EL-02 | 240 | 14 | 8 | 5 | 3 | 5 | 0 |   |   |   |   |
| DI-01 | 72 | 9 | 6 | 5 | 1 | 5 | 0 |   |   |   |   |
| DI-02 | 72 | 27 | 24 | 0 | 24 | 0 | 0 |   |   |   |   |
| CL-01 | 48 | 176 | 140 | 140 | 0 | 96 | 44 |   |   |   |   |
| CL-02 | 24 | 19 | 16 | 14 | 2 | 9 | 5 |   |   |   |   |
| CF-01 | 48 | 24 | 16 | 10 | 6 | 8 | 2 |   |   |   |   |
| CF-02 | 72 | 12 | 10 | 9 | 1 | 6 | 3 |   |   |   |   |
| CF-03 | 720 | 21 | 8 | 8 | 0 | 3 | 5 |   |   |   |   |
| Total |   | 543 | 412 | 375 | 37 | 265 | 110 |   |   |   |   |
| B. Running totals |   |   |   |   |   |   |   |   |   |   |   |
| Resource | 4 | 8 | 24 | 48 | 72 | 120 | 240 | 720 | Held or licensed | Largest shortfall | Comment |
| People in recovery crews | 0 | 44 | 200 | 356 | 396 | 396 | 404 | 412 | - | - |   |
| Remote workers (VPN sessions) | 0 | 44 | 198 | 348 | 362 | 362 | 367 | 375 | 620 | 0 | Within the licensed 620 throughout. |
| On-site work places | 0 | 0 | 2 | 8 | 34 | 34 | 37 | 37 | 26 | 11 | Billings second floor, 26 places. Short from 72 h. |
| Laptops needed by remote crew | 0 | 44 | 198 | 348 | 362 | 362 | 367 | 375 | - | - |   |
| of which at home with staff | 0 | 38 | 142 | 246 | 257 | 257 | 262 | 265 | - | - |   |
| extra laptops needed | 0 | 6 | 56 | 102 | 105 | 105 | 105 | 110 | 60 | 50 | Billings stock of 60. Orders over 25 take 10 calendar days, so the shortfall lasts until about day 10. |
| Shortfall: on-site work places | 0 | 0 | 0 | 0 | 8 | 8 | 11 | 11 |   |   |   |
| Shortfall: laptops | 0 | 0 | 0 | 42 | 45 | 45 | 45 | 50 |   |   |   |
| Normal staff (from 30 days) | - | - | - | - | - | - | - | 543 | - | - | Shown at 30 days as the standard requires. The returns do not say how the other staff would split between home and on-site. |
| C. What the laptop shortfall does to claims adjudication (analyst estimate: output falls in step with examiners equipped) |   |   |   |   |   |   |   |   |   |   |   |
| Laptops in stock | 60 | Billings count, June 18, 2026 |   |   |   |   |   |   |   |   |   |
| Taken by processes due back by 24 h | 56 | CM-01, MS-01, EL-01, CL-02 |   |   |   |   |   |   |   |   |   |
| Taken by claim funding (48 h) | 2 | Served ahead of examiners because it is a small need |   |   |   |   |   |   |   |   |   |
| Left for claims adjudication | 2 |   |   |   |   |   |   |   |   |   |   |
| Examiners equipped, of 140 | 98 | 96 with a laptop at home plus those left |   |   |   |   |   |   |   |   |   |
| Output a day at that number | 21700 | Full crew: 31,000 a day |   |   |   |   |   |   |   |   |   |
| Claims arriving a day at peak | 22950 |   |   |   |   |   |   |   |   |   |   |
| Change in backlog a day | 1250 | Above zero means the backlog keeps growing |   |   |   |   |   |   |   |   |   |
| Least output that still meets the MTD at a 48 h RTO | 28872.6 | From the WRT formula, solved for throughput |   |   |   |   |   |   |   |   |   |
| Examiners needed for that output | 131 |   |   |   |   |   |   |   |   |   |   |
| D. Mailroom at Billings in two shifts (proposal) |   |   |   |   |   |   |   |   |   |   |   |
| On-site places needed at 72 h | 34 |   |   |   |   |   |   |   |   |   |   |
| On-site places needed at 10 days | 37 |   |   |   |   |   |   |   |   |   |   |
| Mailroom places saved by working two shifts | 12 | Half the crew of 24 on each shift |   |   |   |   |   |   |   |   |   |
| Places needed at 72 h with two shifts | 22 |   |   |   |   |   |   |   |   |   |   |
| Places needed at 10 days with two shifts | 25 | Within the 26 at Billings, with one to spare |   |   |   |   |   |   |   |   |   |
| Scanners needed on each shift | 2 | Four machines on one shift do the same work as two on two shifts |   |   |   |   |   |   |   |   |   |

**Sheet: 11 Equipment**

| 11. Special equipment and headsets |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard section 9. "Extra needed" is crew need less what is already held away from HQ and assigned to the process. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Need by process |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Process | Final RTO (h) | Needed | Held away | Extra needed |   |   |   |   |   |   |   |
| Softphone headset | CM-01 | 8 | 44 | 38 | 6 |   |   |   |   |   |   |   |
| Softphone headset | MS-01 | 24 | 118 | 78 | 40 |   |   |   |   |   |   |   |
| Card carrier label printer | EL-02 | 240 | 2 | 0 | 2 |   |   |   |   |   |   |   |
| Production scanner | DI-02 | 72 | 4 | 0 | 4 |   |   |   |   |   |   |   |
| Mail opener | DI-02 | 72 | 1 | 0 | 1 |   |   |   |   |   |   |   |
| Locking mail cage | DI-02 | 72 | 3 | 0 | 3 |   |   |   |   |   |   |   |
| MICR check printer | CF-01 | 48 | 1 | 0 | 1 |   |   |   |   |   |   |   |
| Folder-inserter | CF-01 | 48 | 1 | 0 | 1 |   |   |   |   |   |   |   |
| Bank approval token | CF-01 | 48 | 4 | 2 | 2 |   |   |   |   |   |   |   |
| B. Running total of extra need, against Billings stock |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Billings stock | 4 | 8 | 24 | 48 | 72 | 120 | 240 | 720 | Shortfall | Time to get more | Comment and recommendation |
| Softphone headset | 30 | 0 | 6 | 46 | 46 | 46 | 46 | 46 | 46 | 16 | 3 calendar days | Short from 24 h until about day 3. Buy 16. |
| Card carrier label printer | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 1 | 5 calendar days | One more can be ordered in time: it is not needed until day 10. |
| Production scanner | 1 | 0 | 0 | 0 | 0 | 4 | 4 | 4 | 4 | 3 | 15 calendar days | Short from 72 h to day 15. Two shifts need two scanners, so hold at least one more. |
| Mail opener | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 15 calendar days | Covered by the one at Billings. |
| Locking mail cage | 1 | 0 | 0 | 0 | 0 | 3 | 3 | 3 | 3 | 2 | 5 calendar days | Short from 72 h until day 5. Hold two more. |
| MICR check printer | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | About 3 days, not contracted | Checks can wait until 72 h, but a loan unit asked for on day one arrives no sooner than that and is not under contract. Hold one at Billings. |
| Folder-inserter | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 20 calendar days | An outside print shop can fold by hand. Agree this in advance. |
| Bank approval token | 0 | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 2 business days | Two are kept at home. Move the other two out of the HQ vault. |
| Laptops are on sheet 10. Shaded cells show the points at which need is above Billings stock before any order arrives. |   |   |   |   |   |   |   |   |   |   |   |   |

… (20 more sheets in the original file: 12 Exposures, 13 Actions, 14 Checks, Std, Src Interviews, Src Processes, Src Scores, Src Volumes, Src Links, Src Systems used, Src Staff, Src Equipment, Src Vendors, Src Vital records, Src Commitments, Src Loss factors, Src Clients, Src IT systems, Src IT stock, Src Log)
