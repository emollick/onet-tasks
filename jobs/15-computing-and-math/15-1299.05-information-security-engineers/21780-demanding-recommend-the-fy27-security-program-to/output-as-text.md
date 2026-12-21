# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_Note\_to\_Rebecca.docx

[Open the file](output/Cover_Note_to_Rebecca.docx) · Word document, 38 KB

**To:** Rebecca Vargas **From:** Senior Information Security Engineer **Date:** April 27, 2026

**Before you sign the ExComm paper** (private to you; please do not forward)

The plan fits both of Thomas's limits and everyone's hours: \$551,540 once, \$189,000 a year. Two things cannot wait for Thursday.

##### 1. Today: three passwords

The November intruder used **svc_deploy** to reach 11 servers. As of the April 10 export it still has its July 2022 password and full domain rights. One of the two **v-copier** passwords was guessed in December; both date from 2022, with no second sign-in step. Please have Guadalupe change the first (software deployment runs on it, so it needs care) and disable the other two. No approval or purchase is needed.

##### 2. Before the paper goes out: Katherine, then Thomas

Thomas signed last September's insurance application, and our records do not support three of the answers. The first two were already wrong the day he signed:

- **Second sign-in step for all vendors: "Yes."** 23 of 34 vendor accounts were exempt, and the NorthStar modem has none.

- **Protective software on all servers: "Yes."** 56 of 197 have none. All 56 were built before he signed.

- **Critical restores tested: "Yes."** He was promising the October test, which then covered 3 of 46 servers and not sign-in.

A fourth, administrator sign-in "In progress," looks weak: none of the 19 has it today. Halyard says it relied on these answers, so a claim before October could be disputed. Corrections are due May 29. This is a legal question for Katherine and outside counsel. The paper says only that corrections are needed, and the workbook leaves this out. Thomas should hear it from you, not read it Wednesday night.

##### 3. People to call before Thursday

- **Guadalupe:** the paper says her October test does not show how fast we could recover. It passed what it tested.

- **Cheyenne:** she said cut extended support (S-12) first. I kept it. Support ends on July 14 and January 12, before her March cutover, and insurer condition 4 fails without it. Her servers get a call before anyone isolates them, but only a 15-minute wait. I also need her IBM i test moved from November to October.

- **Peter:** the modem, and two nights by hand. **Zachary:** S-05 gets us to 189 of 197 servers, not 100%.

- **Thomas and Katherine** each had a request turned down (email filter, training). **Arthur** will ask about Seekonk Ridge: they resell their first, second and fourth picks and did no technical testing.

##### 4. Where the plan could break

- **Halyard's exceptions.** Full terms depend on them, and they want "other protection in place." Fall River's separation is not finished until February. Ask the broker now.

- **The price of the recovery equipment.** If ExComm balks at \$232,000, the fallback is the cloud copy plus four servers. It fits both limits and meets condition 3 by October 1, but leaves us down 4.9 days at best.

- **Hours.** Guadalupe has none spare from May through August. Darnell needs all 70 of his January and February hours for Fall River; April 5 to May 14 is the fallback.

- **Vendor answers needed before July 1.** Keelson: is 2.6 TB an hour real, do the new WMS servers fit, and is 160 TB enough for our 144 TB plus history? SentryLine: who watches the firewall and VPN alerts NightWatch reads now? NorthStar: will they accept the new gateway in writing?

##### 5. What I assumed

The "after" likelihoods, the 15-minute rule and the hours for work I added are my judgment (likelihoods are yellow in the workbook). Microsoft's support end dates and the one-year support term are from general knowledge, not your folder; please have Guadalupe confirm them. I assumed the help desk, including the overnight desk, is ours to instruct. The ten-day figure excludes ransom and responder fees, and assumes the backups survive. I left server and account names out of the workbook because Finance will pass it around.

## FY27\_Security\_Paper\_ExComm.docx

[Open the file](output/FY27_Security_Paper_ExComm.docx) · Word document, 106 KB

**To:** Executive Committee (Arthur Long, Thomas Hunter, Katherine Bishop)

**From:** Rebecca Vargas, Director of Information Security

**Date:** April 27, 2026 **For decision:** April 30, 2026 **Confidential**

Spend FY27 on one goal: **no attack should keep both warehouses shut for more than about two days.** If ransomware (criminals locking our computers for money) hit us today, I expect we would stop shipping for nearly ten days and lose about \$6.3 million. With this plan fully in place, from January, it is about a day and a half and \$460,000. The same work is most of what our insurer wants before October.

It costs **\$551,540 once and \$189,000 a year**. Both are inside Thomas's limits, with \$8,460 and \$11,000 to spare. It uses only the staff hours we have. The six decisions I need are on the last page. One has a hard date: a contract notice that must arrive by June 3.

|                                           | **Today**                        | **With the plan**      |
|-------------------------------------------|----------------------------------|------------------------|
| Days both warehouses stop after an attack | 9.7                              | 1.5                    |
| Loss from one attack                      | \$6.3 million                    | \$460,000              |
| Our share after insurance                 | \$4.6 million (restricted terms) | \$250,000 (full terms) |
| Expected loss a year, all security events | \$1,147,000                      | \$179,000              |

#### Why getting back up comes first

Our loss workshop in February ranked ransomware fourth, at \$50,000 a year. It used the 31 hours from last October's restore test. The test did what it set out to do, but it restored 3 of the 46 servers shipping depends on, and company sign-in was working throughout. A real attack would not be so kind:

- **We would wait three days to start.** The insurer's investigators keep the affected servers for 72 hours. We own no spares.

- **Then two days to rebuild sign-in.** Nothing else starts without it, and nobody here has done it.

- **Then four and a half days to restore the 46 servers**, at the speed measured in October.

(picture)

After five straight days without delivery, members may buy elsewhere without penalty (supply agreement, section 9.2). Corrected for all this, ransomware is our largest risk, at \$783,000 a year. And that assumes the backups survive. One account runs both backup copies and can delete them. In November an intruder reached the backup server at night, and nearly 12 hours passed before anyone acted. Our outside responder said we were hours from being locked out.

#### What we do, in what order, and what it costs

| **When**                                    | **What**                                                                                                                                                                                               | **Once**      | **Yearly**    |
|---------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|---------------|
| This week to May 18                         | **Close the cheap doors.** Change passwords exposed in past incidents. Accounts Payable phones a number on file before any supplier bank change. The help desk proves who is calling before any reset. | \$0           | \$0           |
| May and June                                | **Clean up logins.** Take 22 automated accounts out of the administrator groups. Put 23 vendor accounts behind a second sign-in step. Put protective software on the last 48 servers that can take it. | \$0           | \$0           |
| By May 8                                    | **End NightWatch**, which emails a mailbox nobody reads at night.                                                                                                                                      | \$0           | -\$54,000     |
| July 1                                      | **Paid support for aging Microsoft software**, 5 databases and 52 servers. Support for the databases ends July 14.                                                                                     | \$57,900      | \$0           |
| July 1 to Aug. 12                           | **People watching day and night** who can cut off an infected machine (SentryLine).                                                                                                                    | \$28,000      | \$186,000     |
| July 1 to Sept. 2                           | **Physical security keys** for all 19 administrator logins.                                                                                                                                            | \$41,500      | \$6,000       |
| July 1 to Oct. 14                           | **A backup copy nobody can delete, and four clean servers to restore onto**, proved by a full test.                                                                                                    | \$232,000     | \$29,000      |
| Oct. 15 to Jan. 7                           | **Sign-in recovery** written down and rehearsed. Two days becomes ten hours.                                                                                                                           | \$24,000      | \$8,000       |
| Plan from June; cut over Jan. 19 and Feb. 2 | **Fall River refrigeration on its own network**, with one guarded way in for NorthStar, the controls contractor.                                                                                       | \$118,000     | \$14,000      |
| May 2027                                    | **Second full restore test**, because the new warehouse system replaces the servers we tested.                                                                                                         | \$0           | \$0           |
|                                             | Contingency, 10%                                                                                                                                                                                       | \$50,140      |               |
|                                             | **Total**                                                                                                                                                                                              | **\$551,540** | **\$189,000** |

**The hours fit, narrowly.** Guadalupe Russell's team has 14 spare hours from May through September. If something slips, the recovery equipment moves later into the fall and the login work does not. Fall River cannot be finished before the November freeze: the Network team's work to that point would need 310 hours, and it has 290.

#### What the company gets

| **Expected loss a year**                | **Today**       | **After**     | **What changes it**                 |
|-----------------------------------------|-----------------|---------------|-------------------------------------|
| Ransomware stops both warehouses        | \$783,400       | \$32,200      | Back in 1.5 days, and fewer ways in |
| Supplier payment sent to a criminal     | \$123,000       | \$12,300      | The phone call                      |
| Employee or member data stolen          | \$115,000       | \$80,500      | Better logins, night watch          |
| Refrigeration controls lost, Fall River | \$96,000        | \$24,000      | Separate network                    |
| Member portal down; lost devices        | \$30,000        | \$30,000      | Not addressed                       |
| **Total**                               | **\$1,147,400** | **\$179,000** |                                     |

With the one-time cost spread over five years, that is about \$3.20 of loss avoided for each dollar spent. The "after" chances are our estimates, mostly the low end of the workshop's range; I did not use vendor claims. If ransomware stays just as likely as today, faster recovery alone still cuts that line to about \$58,000 a year.

#### Where this leaves us with the insurer in October

**Katherine, the straight answer:** with this plan I expect full terms on October 1, with one condition finished two weeks later, as the insurer allows. That depends on Halyard granting written exceptions, which I cannot promise. Without the plan, we get restricted terms: today we meet only the fourth condition, and we lose that on July 14.

| **Halyard's condition**                                          | **On October 1**                   | **What it rests on**                                                                                                        |
|------------------------------------------------------------------|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| 1\. Second sign-in step for all remote access and administrators | **Met**                            | Security keys in by September 2, and NorthStar's modem switched off until its new way in is ready. This one cannot be late. |
| 2\. Protective software on every machine, watched day and night  | **Met, if exceptions are granted** | Eight machines cannot take it: six refrigeration computers, where NorthStar would end its support, and two IBM systems.     |
| 3\. Undeletable backup, fully test-restored                      | **Carried to October 14**          | A signed plan by September 1. The outer limit is December 30. Halyard must also accept the IBM system's own tapes and test. |
| 4\. No unsupported software                                      | **Met**                            | The July 1 support purchase, and three old servers shut down by June 30 as planned.                                         |

Full terms cost \$418,000 a year, against \$486,000 restricted. On full terms we pay the first \$250,000 of a ransomware loss. On restricted terms we pay the first \$1 million and half of the rest, and the insurer stops at \$2 million. If Halyard refuses the exceptions, we get restricted terms whatever we buy, so we should ask by May 29, well before the August 14 deadline. Also by May 29, the answers we gave last September must be confirmed or corrected. Our April records do not support all of them, so Katherine should lead that with counsel.

#### What I am turning down

**Seekonk Ridge's order.** They were right that we are slow to notice attacks and that administrators need a second sign-in step. Both are in this plan. But they advised spending nothing more on recovery, relying on that three-server test. Their first three items would cost \$282,000 a year against a \$200,000 limit, need two analysts we cannot hire, and meet none of the insurer's conditions by October 1. They also resell the products they ranked first, second and fourth.

| **Turned down**                                                                                         | **Why**                                                                                                                                                                                                                                                   | **What that leaves open**                                                   |
|---------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| Central log platform (\$273,000 first year)                                                             | 420 staff hours plus two analysts                                                                                                                                                                                                                         | Harder to trace an intrusion afterward; logs last 7 to 90 days              |
| Full administrator login suite (\$264,000)                                                              | Not ready until mid-November; security keys meet the same condition                                                                                                                                                                                       | No recording of what administrators do                                      |
| Server-by-server network walls (\$248,000); device check on the network (\$165,000)                     | 420 and 340 Network hours; neither fits beside Fall River                                                                                                                                                                                                 | An intruder already inside can still move between office and server systems |
| Cheaper cloud backup (\$18,000, then \$38,000 a year)                                                   | Would meet condition 3 by October 1, but we would still be down 7.8 days and lose \$4.6 million. Adding four clean servers would save \$163,000 up front but leave us down 4.9 days, losing \$2.2 million, and only if our one internet line ran flat out | No protected copy outside Providence                                        |
| Extra email filter (\$12,000, then \$71,000 a year)                                                     | Thomas asked. Both losses (\$246,050) came from suppliers' real mailboxes and our filter passed them as clean. The phone call stops these                                                                                                                 | A payment made without the call                                             |
| Training upgrade; data-leak blocking; second staff sign-in product; software on refrigeration computers | In order: over the yearly limit; 300 staff hours; we already have one; NorthStar would end support                                                                                                                                                        | Data theft stays at about \$80,500 a year                                   |

#### The risk we still carry

- **Until October 14, an attack still means about ten days down.** The recovery equipment takes that long to arrive, set up and prove. The May and June login work lowers the odds meanwhile.

- **From then until January, about three days and \$1.2 million**, because rebuilding sign-in will not have been rehearsed yet.

- **After that, one attack still costs about \$460,000**, or \$730,000 if the new equipment restores at half its advertised speed.

- **The undeletable copy sits in Providence**, beside the originals. After a fire we would depend on the ordinary copy in Cranston.

- **Fall River has no remote NorthStar help from September 21 to February**; their engineer is 40 minutes away. Alarms are not affected. Injury or an ammonia release is not priced in any figure here.

- **Firewall and remote-access alerts may go unread at night.** NightWatch reads them now; the SentryLine quote does not mention them. I will settle this before we sign.

- **Two old databases outlast this plan.** Move them by July 2027 or pay for support again. The remaining old servers are due for replacement by the end of 2027.

#### What I need you to decide on April 30

|     | **Decision**                                                                                                                                                                                                | **Owner**                  | **Date**                          |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|-----------------------------------|
| 1   | **Approve \$551,540 once and \$189,000 a year.** Nothing is ordered before July 1.                                                                                                                          | All three                  | April 30                          |
| 2   | **If 1 is approved, end NightWatch.** If notice is late, it renews and we are \$43,000 over the yearly limit.                                                                                               | Rebecca                    | Sent May 8; must arrive by June 3 |
| 3   | **No supplier bank change is paid until Accounts Payable has phoned a number already on file.** No exceptions for rush or rank.                                                                             | Thomas                     | In force May 11                   |
| 4   | **Let SentryLine cut off machines at night.** Office and warehouse PCs and lesser servers: at once. Shipping and sign-in servers: call us first, act if nobody answers in 15 minutes. Refrigeration: never. | Arthur                     | Before signing July 1             |
| 5   | **Switch off NorthStar's modem** from May 15 except during a live call, and completely from September 21 to February. Accept two nights of running refrigeration by hand, January 19 and February 2.        | Arthur, with Peter Bennett | May 15                            |
| 6   | **Lead the insurer work:** corrections and exception requests, then the signed plan. Name the officer who signs the September application.                                                                  | Katherine                  | May 29; September 1               |

## FY27\_Security\_Workbook.xlsx

[Open the file](output/FY27_Security_Workbook.xlsx) · Excel workbook, 93 KB

**Sheet: Start here**

| FY27 security plan: the numbers behind the paper |   |   |
|---|---|---|
| Moshassuck Grocers Cooperative. Confidential. For the Executive Committee meeting of April 30, 2026. |   |   |
| The answer |   | Worked out on tab |
| One-time request, with 10% contingency | 551540 | Budget |
| left under the \$560,000 limit | 8460 | Budget |
| Yearly request, full year, net of NightWatch | 189000 | Budget |
| left under the \$200,000 limit | 11000 | Budget |
| Both warehouses stopped, today (days) | 9.7231 | Outage |
| Both warehouses stopped, with the plan (days) | 1.4847 | Outage |
| Cost of one ransomware event, today | 6,267,399.03 | Outage |
| Cost of one ransomware event, with the plan | 460266 | Outage |
| Expected loss a year, today | 1,147,449.88 | Losses |
| Expected loss a year, with the plan | 179021 | Losses |
| Loss avoided for each dollar spent | 3.2356 | Losses |
| We pay after insurance, one event: no plan, restricted terms | 4,554,702.86 | Losses |
| We pay after insurance, one event: plan, full terms | 250000 | Losses |
| Systems hours to spare, May to September | 14 | Hours |
| Checks that fail | 0 | Checks. Should be 0 |
| How to follow it |   |   |
| 1. Inputs |   | Every starting number, with its source. Our own estimates are shaded yellow. Start here to test one |
| 2. Candidates and Quotes |   | All 17 proposals as sent in, plus 7 we added. Yes or no, and why |
| 3. Budget |   | The request against the two limits in the March 27 memo |
| 4. Options |   | Eight other ways to spend the money, tested the same way, including the Seekonk Ridge order |
| 5. Schedule and Hours |   | Start, finish and spare days for each step; hours by team and month |
| 6. Outage and Losses |   | How long we stop, what it costs, what insurance pays, and what happens if we are wrong |
| 7. Insurer |   | The four conditions, one by one |
| 8. Checks |   | Twenty tests that the tabs agree with each other |
| 9. Servers, Accounts, Incidents |   | The records the counts come from |
| Colors |   |   |
| Blue number = typed in |   | Black number = formula |
| Yellow row on Inputs = our estimate, not a source figure |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Every number the other tabs use. Blue = typed in. Change a blue cell and everything else follows. |   |   |   |   |
| Item | Value | Unit | Kind | Where it came from |
| Money rules |   |   |   |   |
| One-time limit, contingency included | 560000 | \$ | Given | CFO funding memo, March 27, 2026 |
| Yearly limit, net new, full year | 200000 | \$ | Given | CFO funding memo |
| Contingency on all one-time spending | 0.1 | share | Given | CFO funding memo |
| FY27 starts. First day anything can be ordered | 2026-07-01 | date | Given | CFO funding memo |
| FY27 ends | 2027-06-30 | date | Given | CFO funding memo |
| NightWatch contract, yearly | 54000 | \$ | Given | Candidate workbook, Contracts in force |
| NightWatch renews on | 2026-09-01 | date | Given | Contracts in force |
| Days of written notice needed | 90 | days | Given | Contracts in force |
| Rented servers for the directory rehearsal, if no recovery servers are bought | 45000 | \$ | Given | Candidate list, S-09 |
| Years to spread one-time cost over, for comparison only | 5 | years | Our estimate | Usual working life of the equipment. Not used in any budget test |
| Recovery from ransomware |   |   |   |   |
| Insurer keeps affected servers for copying | 72 | hours | Given | Broker letter April 14, 2026, section 3. Applies unless we restore onto separate clean equipment |
| Call team, agree restore point, open jobs | 3 | hours | Given | Restore test report, October 2025 |
| Sign-in rebuilt with no runbook | 48 | hours | Given | G. Russell email, April 21: "two full days" |
| Sign-in rebuilt with runbook and rehearsals | 10 | hours | Given | G. Russell email, April 21 |
| Data to restore: Tier 0 and Tier 1 virtual servers | 44287 | GB | Counted | Server list, April 13, 2026 (Servers tab) |
| How many servers that is | 46 | servers | Counted | Servers tab. The October test restored 3 |
| Data restored in the October 2025 test | 9204 | GB | Given | Restore test report |
| Hours that restore took | 22.4 | hours | Given | Restore test report |
| Restore speed today | 411 | GB/hour | Counted | 9,204 GB / 22.4 hours. Report gives 411. Limited by the storage unit |
| Restore speed from a cloud copy, best case | 450 | GB/hour | Counted | 1 Gbps internet circuit (drawing NET-001 rev 14) = 125 MB a second, with nothing else using it |
| Restore speed from the locked appliance | 2600 | GB/hour | Given | Candidate list, S-08B: "up to 2.6 TB an hour". Vendor figure, not yet proved here |
| Start services, check, test orders | 5.6 | hours | Given | Restore test report. Measured on 3 servers, so probably low for all of them, before and after |
| Cost of a day with neither warehouse shipping |   |   |   |   |
| Days 1 and 2, each | 310000 | \$ | Given | Loss workshop, Downtime cost: lost margin and extra labor |
| Days 3 to 5, each | 560000 | \$ | Given | Loss workshop: \$340,000 margin and labor + \$220,000 spoiled product |
| Day 6 and after, each | 840000 | \$ | Given | Loss workshop: \$360,000 + \$90,000 + \$390,000 members who leave |
| of which members who leave for good | 390000 | \$ | Given | Loss workshop. Supply agreement section 9.2. Not insured |
| How often, and what it costs (workshop, February 24, 2026) |   |   |   |   |
| Ransomware stops both warehouses, times a year | 0.125 | a year | Given | Loss workshop best guess (once in 8 years). Workshop range 0.07 to 0.25 |
| low end of the workshop range | 0.07 | a year | Given | Loss workshop |
| high end of the workshop range | 0.25 | a year | Given | Loss workshop |
| Supplier payment sent to a criminal, times a year | 1 | a year | Given | Loss workshop. Two paid in 24 months |
| cost each time | 123025 | \$ | Given | Incident log SEC-2024-0126 and SEC-2025-0015 |
| Employee or member data stolen, times a year | 0.1 | a year | Given | Loss workshop. Low 0.04 |
| cost each time | 1150000 | \$ | Given | Loss workshop |
| Refrigeration controls lost at Fall River, times a year | 0.04 | a year | Given | Loss workshop. Low 0.01 |
| cost each time | 2400000 | \$ | Given | Loss workshop. Injury and ammonia release not priced |
| Member portal down, times a year | 0.5 | a year | Given | Loss workshop |
| cost each time | 36000 | \$ | Given | Loss workshop |
| Laptop or phone lost, times a year | 3 | a year | Given | Loss workshop. The log shows more, but cheaper: 21 in 24 months, \$12,010 in all. Left as is, too small to matter |
| cost each time | 4000 | \$ | Given | Loss workshop |
| How often, once the plan is in place |   |   |   |   |
| Ransomware stops both warehouses | 0.07 | a year | Our estimate | Low end of the workshop range. 8 of the 13 serious intrusion attempts in two years came through two doors this plan closes. Vendor claims of 80% to 99% were not used |
| Supplier payment sent to a criminal | 0.1 | a year | Our estimate | Assumes one in ten gets past the phone call-back |
| Employee or member data stolen | 0.07 | a year | Our estimate | Half way between the workshop best guess and low. Nothing in the plan is aimed only at this |
| Refrigeration controls lost | 0.01 | a year | Our estimate | Low end of the workshop range, once the network is separated |
| Cyber policy from October 1, 2026 (broker letter, April 14, 2026) |   |   |   |   |
| Policy starts | 2026-10-01 | date | Given | Broker letter |
| Days allowed to close one carried condition | 90 | days | Given | Broker letter, section 2. Condition 1 cannot be carried |
| Full terms: most paid for one ransomware event | 5000000 | \$ | Given | Broker letter, section 1 |
| Full terms: we pay first | 250000 | \$ | Given | Broker letter |
| Full terms: our share above that | 0 | share | Given | Broker letter |
| Full terms: yearly premium | 418000 | \$ | Given | Broker letter |
| Restricted terms: most paid for one ransomware event | 2000000 | \$ | Given | Broker letter |
| Restricted terms: we pay first | 1000000 | \$ | Given | Broker letter |

… (2 more rows in the original file)

**Sheet: Candidates**

| Candidates and decisions |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| S-01 to S-17 are the list as sent in. N-1 to N-7 were added. "In plan" drives the Budget and Hours tabs. |   |   |   |   |   |   |   |   |   |   |
| ID | Proposal | Sent in by | In plan (1 = yes) | One-time \$ | Yearly \$ | Systems hours | Network hours | Security hours | All hours | Decision and why |
| S-01 | Full privileged access suite (Halcyon) | Seekonk Ridge | 0 | 168000 | 96000 | 380 | 20 | 160 | 560 | No. 380 Systems hours, 20 weeks from order (mid-November), and S-02 closes the same insurer condition by September 2. Session recording is what we give up. |
| S-02 | Admin MFA: hardware keys and two jump servers | Guadalupe Russell | 1 | 41500 | 6000 | 150 | 40 | 90 | 280 | Yes. Condition 1, the one that cannot be carried. The vendor part needs no purchase, so it starts in May. |
| S-03 | Privileged account cleanup | Zachary Richards | 1 | 0 | 0 | 110 | 0 | 60 | 170 | Yes, first. Takes 22 service accounts out of admin groups. S-02 depends on it. |
| S-04 | Staff MFA product (Twinlock), all 1,780 accounts | Seekonk Ridge | 0 | 22000 | 94000 | 90 | 0 | 60 | 150 | No. Employees already have sign-in prompts through the Microsoft licenses we pay for. |
| S-05 | Finish EDR on servers | Zachary Richards | 1 | 0 | 0 | 96 | 0 | 30 | 126 | Yes. 48 servers at 2 hours each. Gets to 189 of 197, not 100%: 6 refrigeration computers and 2 IBM i systems cannot take it and need a written exception. |
| S-06 | 24x7 managed detection and response (SentryLine MDR) | Zachary Richards | 1 | 28000 | 186000 | 20 | 10 | 70 | 100 | Yes. Condition 2 needs people who can act at night. NightWatch only emails a mailbox nobody reads after 5:30. |
| S-07 | SIEM platform (LogHarbor) | Seekonk Ridge | 0 | 145000 | 128000 | 60 | 60 | 420 | 540 | No. 420 Security hours, two analysts we cannot hire, \$128,000 a year, and it meets none of the four insurer conditions. |
| S-08A | Immutable backup copy, cloud (Keelson Cloud Vault) | Guadalupe Russell | 0 | 18000 | 38000 | 60 | 10 | 10 | 80 | No. Meets the insurer condition, but restores barely faster than today and leaves us waiting 72 hours for our own servers. See Options and Outage. |
| S-08B | Immutable backup appliance with recovery servers (Keelson Bastion) | Guadalupe Russell | 1 | 232000 | 29000 | 120 | 30 | 20 | 170 | Yes. The locked copy plus four clean servers. The biggest single cut in loss. |
| S-09 | Directory recovery runbook and rehearsal | Guadalupe Russell | 1 | 24000 | 8000 | 130 | 0 | 40 | 170 | Yes. Nothing else starts until sign-in is back. Rehearsed on the S-08B servers, so no \$45,000 rental. |
| S-10 | Fall River refrigeration network separation | Darnell Coleman | 1 | 118000 | 14000 | 0 | 230 | 80 | 310 | Yes, with one change: the modem goes off now, because the new gateway cannot be in before the policy starts. |
| S-11 | EDR on Fall River refrigeration computers | Zachary Richards | 0 | 6000 | 9000 | 16 | 0 | 20 | 36 | No. NorthStar ends its support if anything is installed on those six computers. Ask the insurer for an exception. |
| S-12 | Extended security updates, one term | Cheyenne Mitchell | 1 | 57900 | 0 | 10 | 0 | 5 | 15 | Yes, against the sender's advice. SQL Server 2016 support ends July 14, 2026 and Windows Server 2016 on January 12, 2027, both before the WMS cutover retires the first of them. Condition 4 fails without it. |
| S-13 | Network access control (Portwarden) | Seekonk Ridge | 0 | 134000 | 31000 | 40 | 340 | 90 | 470 | No. 340 Network hours and 22 switches to replace, not in the price. Cannot be done alongside S-10. |
| S-14 | Advanced email filter (Mailwarden) | Thomas Hunter | 0 | 12000 | 71000 | 20 | 0 | 40 | 60 | No. Both paid losses came from suppliers' real mailboxes, and the current filter scored them clean. The 6 lookalike-domain attempts were all caught. Replaced by N-1. |
| S-15 | Data loss prevention | Seekonk Ridge | 0 | 48000 | 62000 | 40 | 0 | 300 | 340 | No. 300 Security hours. No confirmed data theft in the two-year log. Look again in FY28. |
| S-16 | Server microsegmentation | Seekonk Ridge | 0 | 190000 | 58000 | 160 | 420 | 200 | 780 | No. 420 Network hours, 40 weeks. D. Coleman: out of the question this year. FY28 candidate. |
| S-17 | Training platform upgrade | Katherine Bishop | 0 | 5000 | 22000 | 0 | 0 | 30 | 30 | No. \$22,000 a year does not fit in what is left. Yearly training already runs, and staff report phishing well. |
| N-1 | Phone call-back before any supplier bank change | Added | 1 | 0 | 0 | 0 | 0 | 5 | 5 | Added. Accounts Payable calls a number already on file. The one takeover attempt that failed was stopped by exactly this. Finance hours not counted here. |
| N-2 | Help desk identity check before any password or phone reset | Added | 1 | 0 | 0 | 0 | 0 | 20 | 20 | Added. 4 of the 13 serious intrusion attempts, November's included, were a phone call to the help desk. Nobody had proposed a fix. |
| N-3 | NorthStar modem switched off at its key | Added | 1 | 0 | 0 | 0 | 0 | 0 | 0 | Added. Always on, one shared login. Off until the S-10 gateway is live. Plant Engineering does it. |
| N-4 | End NightWatch, written notice | Added | 1 | 0 | 0 | 0 | 0 | 0 | 0 | Added. Frees \$54,000 a year only if notice arrives by June 3, 2026. |
| N-5 | Insurer corrections, exceptions and signed plan | Added | 1 | 0 | 0 | 0 | 0 | 30 | 30 | Added. Evidence and drafting for Katherine Bishop. Hours are our estimate. |
| N-6 | Second full restore test after the WMS cutover | Added | 1 | 0 | 0 | 50 | 0 | 10 | 60 | Added. The warehouse servers change in March, so the October test stops proving anything. Hours are our estimate, based on the S-08B test. |
| N-7 | IBM i yearly restore test moved up to October | Added | 1 | 0 | 0 | 0 | 0 | 0 | 0 | Added. It was November last year, which falls in the freeze. Distribution Systems hours, not counted here. |
|   | In plan, total |   |   | 501400 | 243000 | 686 | 310 | 460 | 1456 |   |

**Sheet: Quotes**

| Quotes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied from the candidate workbook, Quotes tab. Line totals are live. |   |   |   |   |   |   |
| ID | Line | Qty | Unit \$ | Line \$ | Quote ref | Note |
| S-01 | Halcyon platform license setup | 1 | 110000 | 110000 | HV-26-0418 |   |
| S-01 | Implementation services | 1 | 58000 | 58000 | HV-26-0418 |   |
| S-02 | Hardware security keys, two per admin plus spares | 60 | 55 | 3300 | KT-11872 | FIDO2 and smart card in one key |
| S-02 | Jump servers, hardened build | 2 | 9600 | 19200 | KT-11872 |   |
| S-02 | Setup services | 1 | 19000 | 19000 | KT-11872 | Yearly \$6,000 is support on the two servers |
| S-06 | Onboarding | 1 | 28000 | 28000 | SL-MDR-3306 | Yearly price covers 250 servers and 1,300 workstations. Needs the SentryLine agent on the machine. Isolation is off until we sign their authority form, which lists machines they may not touch |
| S-07 | LogHarbor platform setup | 1 | 62000 | 62000 | SRA-2026-014 |   |
| S-07 | Implementation services | 1 | 83000 | 83000 | SRA-2026-014 | Yearly price is the platform only |
| S-08A | Vault setup and first full copy | 1 | 18000 | 18000 | KB-70551 | Restores come back over our internet circuit at line speed. Restores to equipment on our premises. Running machines in the cloud is a separate product, not quoted |
| S-08B | Bastion appliance, 160 TB usable | 1 | 148000 | 148000 | KB-70552 | Delivered 10 weeks from order. Setup and first full copy 3 weeks (70 Systems hours, 30 Network hours). Full test restore of Tier 0 and Tier 1 from the locked copy 2 weeks (50 Systems hours) |
| S-08B | Recovery servers | 4 | 16500 | 66000 | KB-70552 | Sized for all Tier 0 and Tier 1 virtual machines at once |
| S-08B | Install services | 1 | 18000 | 18000 | KB-70552 | Yearly \$29,000 is support |
| S-09 | Recovery workshop and runbook services | 1 | 24000 | 24000 | GR-0226 | Yearly \$8,000 is the directory backup tool |
| S-10 | Firewall pair, Fall River engine room and shift office | 2 | 21500 | 43000 | DC-5120 | Delivered 8 weeks from order |
| S-10 | Industrial switches | 6 | 4200 | 25200 | DC-5120 |   |
| S-10 | Remote access gateway for NorthStar | 1 | 16800 | 16800 | DC-5120 |   |
| S-10 | Integrator | 1 | 33000 | 33000 | DC-5120 | Design and bench build 160 Network hours, nothing touched at the plant. Cutover and checks 70 Network hours, in two night shifts of 6 hours at least a week apart, refrigeration run by hand |
| S-12 | Extended security updates, SQL Server 2016 Standard, one term | 5 | 8304 | 41520 | RS-44190 | Price good to 7/31/2026 |
| S-12 | Extended security updates, Windows Server 2016, one term | 52 | 315 | 16380 | RS-44190 | Price good to 7/31/2026 |
| S-04 | Twinlock rollout services | 1 | 22000 | 22000 | TW-9023 |   |
| S-11 | EDR for operator stations, setup | 1 | 6000 | 6000 | SL-OT-118 |   |
| S-13 | Portwarden appliances | 2 | 38000 | 76000 | SRA-2026-016 |   |
| S-13 | Implementation services | 1 | 58000 | 58000 | SRA-2026-016 |   |
| S-14 | Mailwarden setup | 1 | 12000 | 12000 | MW-3381 |   |
| S-15 | DLP setup and rules | 1 | 48000 | 48000 | SRA-2026-017 |   |
| S-16 | Microsegmentation license setup | 1 | 74000 | 74000 | SRA-2026-015 |   |
| S-16 | Implementation services | 1 | 116000 | 116000 | SRA-2026-015 |   |
| S-17 | Training platform setup | 1 | 5000 | 5000 | TP-201 |   |

**Sheet: Budget**

| Budget against the March 27 rules |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Both tests must pass on their own. Money does not move between them. |   |   |   |   |   |   |
| ID | Item | One-time \$ | Yearly \$, full year (FY28) | Running from | Yearly \$ falling in FY27 (information) | Note |
| S-02 | Admin MFA: hardware keys and two jump servers | 41500 | 6000 | 2026-09-02 | 4964.38 | Support on two entry servers |
| S-06 | 24x7 managed detection and response (SentryLine MDR) | 28000 | 186000 | 2026-08-12 | 164597 | Watches 250 servers and 1,300 workstations. We have 197 and 1,212 |
| S-08B | Immutable backup appliance with recovery servers (Keelson Bastion) | 232000 | 29000 | 2026-09-09 | 23438.4 | Support |
| S-09 | Directory recovery runbook and rehearsal | 24000 | 8000 | 2027-01-07 | 3835.62 | Directory backup tool |
| S-10 | Fall River refrigeration network separation | 118000 | 14000 | 2027-02-12 | 5331.51 | Gateway and firewall support |
| S-12 | Extended security updates, one term | 57900 | 0 | 2026-07-01 | 0 | One term, bought once, not renewed |
|   | Everything else in the plan (S-03, S-05, N-1 to N-7) | 0 | 0 |   | 0 | Staff time only |
|   | NightWatch ends August 31, 2026 |   | -54000 | 2026-09-01 | -44827.4 | Counts only if notice is in by June 3 and the contract ends in FY27 |
|   | Subtotal | 501400 | 189000 |   | 157340 |   |
|   | Contingency, 10% of all one-time | 50140 |   |   |   |   |
|   | Request | 551540 | 189000 |   | 157340 |   |
|   | Limit | 560000 | 200000 |   |   |   |
|   | Left under the limit | 8460 | 11000 |   |   |   |
|   | Inside the rule? | Yes | Yes |   |   |   |
| If the NightWatch notice is late |   |   |   |   |   |   |
|   | Yearly request with NightWatch still running |   | 243000 |   |   | Over the yearly limit by \$43,000 |
| Not in the request |   |   |   |   |   |   |
|   | Cyber premium, full terms, against today's \$397,000 |   | 21000 |   |   | Risk budget, not security |
|   | Second term for the 2 SQL Server 2016 databases WMS does not retire |   | 16608 |   |   | FY28 question. The term bought in July 2026 is assumed to run one year, so it ends before the policy does on October 1, 2027. Avoided if both are moved by July 2027. Priced at this year's rate; expect more |

**Sheet: Options**

| Other ways to spend the money |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 1 = included. Totals are live. Each column is tested against the same two limits. |   |   |   |   |   |   |   |   |   |
|   | Recommended | Seekonk Ridge first year (ranks 1 to 3) | Cheaper backup (S-08A) and rented rehearsal servers | Cheaper backup + 4 clean servers | Recommended + email filter | Recommended without extended support | Both backup options | Recommended + training upgrade | Recommended + refrigeration EDR |
| S-01  Full privileged access suite (Halcyon) | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S-02  Admin MFA: hardware keys and two jump servers | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S-03  Privileged account cleanup | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S-04  Staff MFA product (Twinlock), all 1,780 accounts | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S-05  Finish EDR on servers | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S-06  24x7 managed detection and response (SentryLine MDR) | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S-07  SIEM platform (LogHarbor) | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S-08A  Immutable backup copy, cloud (Keelson Cloud Vault) | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| S-08B  Immutable backup appliance with recovery servers (Keelson Bastion) | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| S-09  Directory recovery runbook and rehearsal | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S-10  Fall River refrigeration network separation | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S-11  EDR on Fall River refrigeration computers | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| S-12  Extended security updates, one term | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| S-13  Network access control (Portwarden) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S-14  Advanced email filter (Mailwarden) | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| S-15  Data loss prevention | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S-16  Server microsegmentation | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S-17  Training platform upgrade | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| N-1  Phone call-back before any supplier bank change | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| N-2  Help desk identity check before any password or phone reset | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| N-3  NorthStar modem switched off at its key | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| N-4  End NightWatch, written notice | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| N-5  Insurer corrections, exceptions and signed plan | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| N-6  Second full restore test after the WMS cutover | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| N-7  IBM i yearly restore test moved up to October | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Extra: rented rehearsal servers \$ | 0 | 0 | 45000 | 0 | 0 | 0 | 0 | 0 | 0 |
| Extra: four recovery servers alone \$ | 0 | 0 | 0 | 66000 | 0 | 0 | 0 | 0 | 0 |
| One-time, with contingency | 551540 | 553300 | 365640 | 388740 | 564740 | 487850 | 571340 | 557040 | 558140 |
| Yearly, net of NightWatch if it ends | 189000 | 282000 | 198000 | 198000 | 260000 | 189000 | 227000 | 211000 | 198000 |
| Inside both limits? | Yes | NO | Yes | Yes | NO | Yes | NO | NO | Yes |
| Systems hours | 686 | 710 | 626 | 626 | 706 | 676 | 746 | 686 | 702 |
| Network hours | 310 | 500 | 290 | 290 | 310 | 310 | 320 | 310 | 310 |
| Security hours | 460 | 840 | 450 | 450 | 500 | 455 | 470 | 490 | 480 |
| Days both warehouses stop | 1.4847 | 9.7231 | 7.7506 | 4.8756 | 1.4847 | 1.4847 | 1.4847 | 1.4847 | 1.4847 |
| Cost of one ransomware event | 460266 | 6,267,399.03 | 4,610,544.44 | 2,230,362.96 | 460266 | 460266 | 460266 | 460266 | 460266 |
| Full insurance terms on October 1? | Yes, one carried to October 14, if exceptions are granted | No. Meets none of the four by October 1 | Yes, none carried, if exceptions are granted | Yes, none carried, if exceptions are granted | Same as recommended | No. Condition 4 fails | Same as recommended | Same as recommended | Same as recommended |
| Why, or why not | Chosen | Over the yearly limit. Needs two analysts. Recovery unchanged | After five days members can leave. Costs \$4.2 million more per event | Just under five days, and only if our one internet circuit runs at full speed for four days. Costs \$1.8 million more per event | Over both limits. Would not have stopped either loss | Saves \$57,900 and loses full terms | Over both limits | Over the yearly limit | Fits the money, but NorthStar ends support for the refrigeration system |

**Sheet: Schedule**

| Schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dates are formulas: start + weeks quoted. Months run May 2026 to June 2027. Orange = a holiday freeze or WMS hold falls in that month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | What | Who leads | Start | Weeks | Finish | Must finish by | Spare days | Waits for / rule | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 |
| S-03 | Service accounts out of admin groups; passwords used in past incidents changed first | Systems | 2026-05-04 | 7 | 2026-06-22 | 2026-07-01 | 9 | No purchase. Must finish before admin hardware keys go live | 1 | 1 |   |   |   |   |   |
| N-1 | Call-back rule in force in Accounts Payable | Finance | 2026-05-04 | 1 | 2026-05-11 | 2026-05-29 | 18 | No purchase | 1 |   |   |   |   |   |   |
| N-2 | Help desk identity check in force | Security | 2026-05-04 | 2 | 2026-05-18 | 2026-05-29 | 11 | No purchase | 1 |   |   |   |   |   |   |
| N-4 | NightWatch written notice sent | Security | 2026-05-01 | 1 | 2026-05-08 | 2026-06-03 | 26 | Contract rolls over for 12 months if missed | 1 |   |   |   |   |   |   |
| N-3 | NorthStar modem off by default; on only for a live NorthStar call | Plant Engineering | 2026-05-15 | 0 | 2026-05-15 | 2026-05-29 | 14 | Own key switch. Compressor alarms use the phone dialer, not this | 1 |   |   |   |   |   |   |
| N-5 | Corrections and exception requests to the broker | Risk | 2026-05-01 | 3 | 2026-05-22 | 2026-05-29 | 7 | Corrections due May 29. Exceptions due August 14, but sent early so the answer comes before we order | 1 |   |   |   |   |   |   |
| S-02 | 23 vendor accounts: sign-in prompt on, unused ones closed | Network, Security | 2026-05-11 | 6 | 2026-06-22 | 2026-10-01 | 101 | No purchase. Uses Microsoft licenses we have | 1 | 1 |   |   |   |   |   |
| S-05 | Protective software on the last 48 servers | Systems, Security | 2026-05-04 | 8 | 2026-06-29 | 2026-10-01 | 94 | Small groups, WMS servers not on a Monday, none July 1 to 6 | 1 | 1 |   |   |   |   |   |
| S-12 | Paid extended support for 5 databases and 52 servers | Systems | 2026-07-01 | 0 | 2026-07-01 | 2026-07-14 | 13 | SQL Server 2016 support ends July 14. Quote good to July 31 |   |   | 1 |   |   |   |   |
| S-02 | Hardware keys and two guarded entry servers for all 19 administrators | Systems | 2026-07-01 | 9 | 2026-09-02 | 2026-10-01 | 29 | Order July 1. Condition 1 cannot be carried |   |   | 1 | 1 | 1 |   |   |
| S-06 | Round-the-clock watch live | Security | 2026-07-01 | 6 | 2026-08-12 | 2026-08-31 | 19 | Sign July 1 with the authority form. Live before NightWatch ends |   |   | 1 | 1 |   |   |   |
| S-08B | Recovery equipment delivered | Systems | 2026-07-01 | 10 | 2026-09-09 |   |   | Order July 1 |   |   | 1 | 1 | 1 |   |   |
| S-08B | Recovery equipment set up, first full locked copy | Systems, Network | 2026-09-09 | 3 | 2026-09-30 | 2026-10-31 | 31 | Live equipment, so before the freeze |   |   |   |   | 1 |   |   |
| N-3 | Modem fully off and key held by Plant Engineering until the gateway is live | Plant Engineering | 2026-09-21 | 0 | 2026-09-21 | 2026-09-24 | 3 | Before the application is signed (September 24 to 30) |   |   |   |   | 1 |   |   |
| S-08B | Full test restore of all sign-in and shipping servers from the locked copy | Systems | 2026-09-30 | 2 | 2026-10-14 | 2026-12-30 | 77 | Closes condition 3. On isolated servers, so it may run into the freeze if it has to |   |   |   |   | 1 | 1 |   |
| N-7 | IBM i yearly restore test moved up | Distribution Systems | 2026-10-12 | 2 | 2026-10-26 | 2026-12-30 | 65 | Own tape library. Took 14 hours last year |   |   |   |   |   | 1 |   |
| S-09 | Directory recovery runbook written and rehearsed | Systems | 2026-10-15 | 12 | 2027-01-07 | 2027-01-31 | 24 | Isolated servers only, allowed in the freeze |   |   |   |   |   | 1 | 1 |
| S-10 | Fall River separation: design and bench build | Network | 2026-06-01 | 29 | 2026-12-21 | 2027-01-04 | 14 | Nothing touched at the plant. Get NorthStar's written agreement to the design before ordering. Equipment arrives 8 weeks after July 1 |   | 1 | 1 | 1 | 1 | 1 | 1 |
| S-10 | Fall River separation: cutover, night one (January 19) and night two (February 2), then checks | Network, Plant Engineering | 2027-01-19 | 0 | 2027-02-12 | 2027-02-21 | 9 | Not May 15 to September 30, not in a freeze, nights at least a week apart. Fallback April 5 to May 14 |   |   |   |   |   |   |   |
| N-6 | Second full restore test with the new WMS | Systems | 2027-05-03 | 4 | 2027-05-31 | 2027-06-30 | 30 | After cutover March 6 and 7 |   |   |   |   |   |   |   |
| Dates the outside world sets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Date that matters | Who it binds | Date |   |   |   |   |   |   |   |   |   |   |   |   |
|   | NightWatch notice must be in their hands | Security | 2026-06-03 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Insurer: confirm or correct the answers on file | Risk | 2026-05-29 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | SQL Server 2016 support ends (Microsoft published date) | Systems | 2026-07-14 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Insurer: last day for exception requests | Risk | 2026-08-14 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Insurer: signed plan for the carried condition | Risk | 2026-09-01 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Insurer: application signed by an officer, September 24 to 30 | Risk | 2026-09-24 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Policy starts | Risk | 2026-10-01 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Last paid support for the 3 Windows 2012 R2 servers ends (Microsoft published date). They are due to be shut down by June 30 | Systems | 2026-10-13 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Holiday freeze, to January 3, 2027 | All | 2026-11-01 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Carried condition must be closed | Risk | 2026-12-30 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Windows Server 2016 support ends (Microsoft published date) | Systems | 2027-01-12 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | WMS hold, to April 2, 2027 | All | 2027-02-22 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | WMS cutover weekend | All | 2027-03-06 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Hours**

| Staff hours by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = hours planned. "Free" comes from the FY27 hours calendar. No contractors, no moves between teams. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Systems &amp; Identity (Guadalupe Russell) | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| S-03 | Privileged account cleanup | 55 | 55 |   |   |   |   |   |   |   |   |   |   |   |   |
| S-05 | Finish EDR on servers | 45 | 51 |   |   |   |   |   |   |   |   |   |   |   |   |
| S-02 | Admin MFA: hardware keys and two jump servers |   | 4 | 60 | 70 | 16 |   |   |   |   |   |   |   |   |   |
| S-12 | Extended security updates, one term |   |   | 10 |   |   |   |   |   |   |   |   |   |   |   |
| S-06 | 24x7 managed detection and response (SentryLine MDR) |   |   | 10 | 10 |   |   |   |   |   |   |   |   |   |   |
| S-08B | Immutable backup appliance with recovery servers (Keelson Bastion) |   |   |   |   | 70 | 50 |   |   |   |   |   |   |   |   |
| S-09 | Directory recovery runbook and rehearsal |   |   |   |   |   | 20 | 55 | 45 | 10 |   |   |   |   |   |
| N-6 | Second full restore test after the WMS cutover |   |   |   |   |   |   |   |   |   |   |   |   | 50 |   |
|   | Planned | 100 | 110 | 80 | 80 | 86 | 70 | 55 | 45 | 10 | 0 | 0 | 0 | 50 | 0 |
|   | Free | 100 | 110 | 80 | 80 | 100 | 80 | 70 | 60 | 40 | 30 | 20 | 60 | 90 | 100 |
|   | Left over | 0 | 0 | 0 | 0 | 14 | 10 | 15 | 15 | 30 | 30 | 20 | 60 | 40 | 100 |
|   | Left over, running total | 0 | 0 | 0 | 0 | 14 | 24 | 39 | 54 | 84 | 114 | 134 | 194 | 234 | 334 |
|   | Network (Darnell Coleman) | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| S-02 | Admin MFA: hardware keys and two jump servers | 20 |   | 10 | 10 |   |   |   |   |   |   |   |   |   |   |
| S-06 | 24x7 managed detection and response (SentryLine MDR) |   |   | 5 | 5 |   |   |   |   |   |   |   |   |   |   |
| S-08B | Immutable backup appliance with recovery servers (Keelson Bastion) |   |   |   |   | 30 |   |   |   |   |   |   |   |   |   |
| S-10 | Fall River refrigeration network separation |   | 20 | 10 |   |   | 30 | 50 | 50 | 40 | 30 |   |   |   |   |
|   | Planned | 20 | 20 | 25 | 15 | 30 | 30 | 50 | 50 | 40 | 30 | 0 | 0 | 0 | 0 |
|   | Free | 60 | 60 | 50 | 40 | 40 | 40 | 60 | 60 | 40 | 30 | 10 | 50 | 60 | 60 |
|   | Left over | 40 | 40 | 25 | 25 | 10 | 10 | 10 | 10 | 0 | 0 | 10 | 50 | 60 | 60 |
|   | Left over, running total | 40 | 80 | 105 | 130 | 140 | 150 | 160 | 170 | 170 | 170 | 180 | 230 | 290 | 350 |
|   | Security Engineering | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| S-03 | Privileged account cleanup | 30 | 30 |   |   |   |   |   |   |   |   |   |   |   |   |
| S-05 | Finish EDR on servers | 15 | 15 |   |   |   |   |   |   |   |   |   |   |   |   |
| S-02 | Admin MFA: hardware keys and two jump servers | 10 | 10 | 30 | 30 | 10 |   |   |   |   |   |   |   |   |   |
| S-12 | Extended security updates, one term |   |   | 5 |   |   |   |   |   |   |   |   |   |   |   |
| S-06 | 24x7 managed detection and response (SentryLine MDR) |   |   | 30 | 40 |   |   |   |   |   |   |   |   |   |   |
| S-08B | Immutable backup appliance with recovery servers (Keelson Bastion) |   |   |   |   | 10 | 10 |   |   |   |   |   |   |   |   |
| S-09 | Directory recovery runbook and rehearsal |   |   |   |   |   | 10 | 15 | 10 | 5 |   |   |   |   |   |
| S-10 | Fall River refrigeration network separation |   |   | 10 |   | 10 | 10 | 10 | 10 | 20 | 10 |   |   |   |   |
| N-1 | Phone call-back before any supplier bank change | 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N-2 | Help desk identity check before any password or phone reset | 10 | 10 |   |   |   |   |   |   |   |   |   |   |   |   |
| N-5 | Insurer corrections, exceptions and signed plan | 10 |   |   | 10 | 10 |   |   |   |   |   |   |   |   |   |
| N-6 | Second full restore test after the WMS cutover |   |   |   |   |   |   |   |   |   |   |   |   | 10 |   |
|   | Planned | 80 | 65 | 75 | 80 | 40 | 30 | 25 | 20 | 25 | 10 | 0 | 0 | 10 | 0 |
|   | Free | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 70 | 80 | 80 | 80 | 80 | 80 | 80 |
|   | Left over | 0 | 15 | 5 | 0 | 40 | 50 | 55 | 50 | 55 | 70 | 80 | 80 | 70 | 80 |
|   | Left over, running total | 0 | 15 | 20 | 20 | 60 | 110 | 165 | 215 | 270 | 340 | 420 | 500 | 570 | 650 |
| What the hours tell us |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Systems hours spare, May to September | 14 | Thin. If work slips, the recovery equipment moves back into October and November. The sign-in work does not move. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Network hours free, May to October | 290 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Network hours needed to finish Fall River before November 1, with everything else | 310 | More than the line above, so Fall River cannot be finished before the holiday freeze |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Network hours free in January and February | 70 | Fall River cutover needs 70. No slack, which is why April 5 to May 14 is held as a fallback |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Outage**

| How long both warehouses stop, and what it costs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One ransomware event that encrypts our servers. Hours run from the moment shipping stops. |   |   |   |   |   |   |
| Step | Today | Cloud locked copy only (S-08A + S-09) | Cloud copy + 4 clean servers | Plan (S-08B + S-09) | Plan, restoring at half the quoted speed | How we got it |
| Wait for the insurer's copy of our servers | 72 | 72 | 0 | 0 | 0 | Today we own no spare servers, so nothing can start. Clean servers remove the wait |
| Call team, agree restore point | 0 | 0 | 3 | 3 | 3 | Done during the 72-hour wait where there is one |
| Rebuild sign-in (directory) | 48 | 10 | 10 | 10 | 10 | Nothing else starts until this is done |
| Restore sign-in and shipping servers | 107.754 | 98.4156 | 98.4156 | 17.0335 | 34.0669 | Data volume / restore speed |
| Start services, check, test orders | 5.6 | 5.6 | 5.6 | 5.6 | 5.6 | From the October test |
| Total hours | 233.354 | 186.016 | 117.016 | 35.6335 | 52.6669 | IBM i restores from its own tapes in 14 hours, alongside |
| Days | 9.7231 | 7.7506 | 4.8756 | 1.4847 | 2.1945 |   |
| Cost, days 1 and 2 | 620000 | 620000 | 620000 | 460266 | 620000 |   |
| Cost, days 3 to 5 | 1680000 | 1680000 | 1,610,362.96 | 0 | 108895 |   |
| Cost, day 6 and after | 3,967,399.03 | 2,310,544.44 | 0 | 0 | 0 | After five straight days members may leave without penalty |
| Cost of one event | 6,267,399.03 | 4,610,544.44 | 2,230,362.96 | 460266 | 728895 |   |
| of which members who leave (not insured) | 1,842,006.69 | 1,072,752.78 | 0 | 0 | 0 |   |
| of which insurable | 4,425,392.34 | 3,537,791.67 | 2,230,362.96 | 460266 | 728895 | Lost income, extra expense, spoiled stock |
| What the workshop used, and why it changed |   |   |   |   |   |   |
| Workshop: hours | 31 |   |   |   |   | The October test. Three servers, with sign-in working and no insurer wait |
| Workshop: cost of one event | 400417 |   |   |   |   | All at the day 1 rate |
| Servers the test restored | 3 |   |   |   |   | WMS database, application, interface engine |
| Servers shipping needs | 46 |   |   |   |   | "What shipping needs" tab in the loss workbook, matched to Tier 0 and Tier 1 |
| Share of the data the test covered | 0.2078 |   |   |   |   |   |
| Not in these numbers, so "today" is the good case: it assumes the backups survive. One account runs both copies and has full administrator rights. If an intruder deletes them, there is nothing to restore. |   |   |   |   |   |   |
| Also not priced: ransom, outside responders, rebuilding the backup server itself, injury or ammonia release. |   |   |   |   |   |   |
| "Cloud copy + 4 clean servers" is not a quoted product. It is S-08A with the four recovery servers at their S-08B price. The cloud speed assumes nothing else is using our only internet circuit. |   |   |   |   |   |   |

**Sheet: Losses**

| What we lose today and after the plan, in dollars a year |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Times a year x cost each time = expected cost a year. "After" means everything is running (from February 2027). |   |   |   |   |   |   |   |   |
| Loss event | Workshop: times a year | Workshop: cost each | Workshop: cost a year |   |   |   |   |   |
| Ransomware stops both warehouses | 0.125 | 400417 | 50052.1 |   |   |   |   |   |
| Supplier payment sent to a criminal | 1 | 123025 | 123025 |   |   |   |   |   |
| Employee or member data stolen | 0.1 | 1150000 | 115000 |   |   |   |   |   |
| Refrigeration controls lost at Fall River | 0.04 | 2400000 | 96000 |   |   |   |   |   |
| Member portal down | 0.5 | 36000 | 18000 |   |   |   |   |   |
| Laptop or phone lost | 3 | 4000 | 12000 |   |   |   |   |   |
| Total as the workshop had it |   |   | 414077 |   |   |   |   |   |
| Corrected, before and after |   |   |   |   |   |   |   |   |
| Loss event | Today: times a year | Today: cost each | Today: cost a year | After: times a year | After: cost each | After: cost a year | Reduction a year | What changes it |
| Ransomware stops both warehouses | 0.125 | 6,267,399.03 | 783425 | 0.07 | 460266 | 32218.6 | 751206 | Faster recovery does most of it; fewer ways in does the rest |
| Supplier payment sent to a criminal | 1 | 123025 | 123025 | 0.1 | 123025 | 12302.5 | 110722 | Phone call-back (N-1) |
| Employee or member data stolen | 0.1 | 1150000 | 115000 | 0.07 | 1150000 | 80500 | 34500 | Admin keys, round-the-clock watch, help desk check |
| Refrigeration controls lost at Fall River | 0.04 | 2400000 | 96000 | 0.01 | 2400000 | 24000 | 72000 | Separate network, modem gone (S-10) |
| Member portal down | 0.5 | 36000 | 18000 | 0.5 | 36000 | 18000 | 0 | Nothing in the plan |
| Laptop or phone lost | 3 | 4000 | 12000 | 3 | 4000 | 12000 | 0 | Nothing in the plan |
| Total |   |   | 1,147,449.88 |   |   | 179021 | 968429 |   |
| Against what it costs |   |   |   |   |   |   |   |   |
| One-time request spread over its working life |   |   | 110308 | Five years, for comparison only |   |   |   |   |
| Yearly request |   |   | 189000 |   |   |   |   |   |
| Cost a year |   |   | 299308 |   |   |   |   |   |
| Loss avoided a year |   |   | 968429 | Before insurance |   |   |   |   |
| Loss avoided for each dollar spent |   |   | 3.2356 |   |   |   |   |   |
| One ransomware event: who pays |   |   |   |   |   |   |   |   |
|   | Today's recovery, restricted terms | Today's recovery, full terms | Plan, full terms | Plan, restricted terms |   |   |   |   |
| Loss from the event | 6,267,399.03 | 6,267,399.03 | 460266 | 460266 |   |   |   |   |
| Insurable part | 4,425,392.34 | 4,425,392.34 | 460266 | 460266 |   |   |   |   |
| Insurer pays | 1,712,696.17 | 4,175,392.34 | 210266 | 0 |   |   |   |   |
| We pay | 4,554,702.86 | 2,092,006.69 | 250000 | 460266 |   |   |   |   |
| The 12-hour waiting period sits inside the amount we pay first, so it is not taken off twice. Premium difference between the two forms: |   |   |   | 68000 |   |   |   |   |
| If we are wrong |   |   |   |   |   |   |   |   |
| What if... | Cost a year |   | Cost of one event | What it shows |   |   |   |   |
| Ransomware is as likely after the plan as before | 57533.2 |   | 460266 | Faster recovery alone removes most of the loss |   |   |   |   |
| October 14 to January 7: new equipment in, sign-in recovery not yet rehearsed | 85268 |   | 1,218,114.10 | About three days |   |   |   |   |
| The appliance restores at half the quoted speed | 51022.6 |   | 728895 | Still far inside five days |   |   |   |   |
| Today, at the workshop's low chance | 438718 |   | 6,267,399.03 | Still the largest loss on the list |   |   |   |   |
| Today, at the workshop's high chance | 1,566,849.76 |   | 6,267,399.03 |   |   |   |   |   |
| Today, if the insurer imposed no 72-hour wait | 481550 |   | 3,852,399.03 | Still past five days |   |   |   |   |
| Today, if backups are lost and it takes three weeks (illustration) | 1967500 |   | 15740000 | Nobody has estimated a rebuild with no backups. This shows the scale only |   |   |   |   |
| Break-even: yearly chance of ransomware today at which the plan still pays for itself on this loss alone | 0.0529 |   |   | Once in about 19 years. The workshop said once in 8 |   |   |   |   |

**Sheet: Insurer**

| The four conditions for full terms |   |   |   |   |   |
|---|---|---|---|---|---|
| Broker letter, April 14, 2026, section 2. Counts are live from the Servers and Accounts tabs. |   |   |   |   |   |
| Condition | Where we are, April 2026 | Count | What closes it | Met on | What could still go wrong |
| 1. Second sign-in step for all remote access and every administrator | Vendor accounts let off the sign-in prompt | 23 | S-02, vendor part | 2026-06-22 | CANNOT BE CARRIED |
|   | Administrator accounts with no second step | 19 | S-02, hardware keys | 2026-09-02 | Confirm that IBM i administrator logins also go through the entry servers. They are not in the April account export |
|   | Service accounts in admin groups that can never use a second step | 22 | S-03 | 2026-06-22 | One has no known owner |
|   | NorthStar modem, always on, one shared login | 1 | N-3, switched off at the key | 2026-09-21 | Must stay off until the S-10 gateway is live in February 2027 |
| 2. Protective software everywhere, watched day and night | Servers without it | 56 | S-05 and S-06 | 2026-08-12 | Watchers must be allowed to act: needs the signed authority form |
|   | of which S-05 can fix | 48 | S-05 | 2026-06-29 |   |
|   | refrigeration computers | 6 | Written exception. Date shown is the last day to ask; we ask by May 29 | 2026-08-14 | NorthStar ends support if touched. Halyard asks for "other protection in place": modem off now, separation in February |
|   | IBM i systems | 2 | Written exception. Date shown is the last day to ask; we ask by May 29 | 2026-08-14 | The software is not made for IBM i |
| 3. Locked backup copy, separate logins, full test restore from it | Locked copies today | 0 | S-08B. THE ONE WE CARRY, with a plan signed by September 1 | 2026-10-14 | Limit is December 30, 2026. IBM i is on its own tapes, outside S-08B: ask Halyard to accept the tapes and their own test, or grant an exception |
| 4. No unsupported software at any time in the policy year | SQL Server 2016 databases | 5 | S-12 | 2026-07-01 | 2 of the 5 are not retired by WMS. Move them by July 2027 or buy another term |
|   | Windows Server 2016 servers | 52 | S-12 | 2026-07-01 | 14 retire with WMS in March 2027, after support ends in January |
|   | Windows Server 2012 R2 servers | 3 | Shut down under CHG-20418 | 2026-06-30 | If this slips past October 13, 2026, condition 4 fails |
| Only one condition may be carried, and not condition 1. The carry is used on condition 3. |   |   |   |   |   |
| Using it there costs us nothing on condition 2: the refrigeration computers can never take the software, so 90 more days would not help. Either Halyard grants the exceptions or we get restricted terms, whichever backup we buy. That is why the exception requests go in by May 29, not August 14. |   |   |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |
|---|---|---|---|
| All should say OK. They recalculate with everything else. |   |   |   |
| Check | This workbook | Should be | Result |
| One-time request is inside \$560,000 | 551540 | 560000 | OK |
| Yearly request is inside \$200,000 | 189000 | 200000 | OK |
| NightWatch notice goes out by the deadline | 2026-05-08 | 2026-06-03 | OK |
| Systems: worst month is not over | 0 | 0 | OK |
| Network: worst month is not over | 0 | 0 | OK |
| Security: worst month is not over | 0 | 0 | OK |
| Hours planned match the candidate list | 0 | 0 | OK |
| Account cleanup finishes before hardware keys start | 2026-06-22 | 2026-07-01 | OK |
| Condition 1 closed before the policy starts | 2026-09-21 | 2026-10-01 | OK |
| Round-the-clock watch live before NightWatch ends | 2026-08-12 | 2026-08-31 | OK |
| Carried condition closed inside 90 days | 2026-10-14 | 2026-12-30 | OK |
| No step finishes after its "must finish by" date | 0 | 0 | OK |
| Fall River cutover is after the holiday freeze | 2027-01-04 | 2027-01-19 | OK |
| Fall River cutover is done before the WMS hold | 2027-02-12 | 2027-02-21 | OK |
| Servers S-05 can fix x 2 hours = the 96 hours quoted | 96 | 96 | OK |
| Service accounts x 5 hours = the 110 hours quoted | 110 | 110 | OK |
| Extended support: Windows 2016 count matches the quote | 52 | 52 | OK |
| Extended support: SQL 2016 count matches the quote | 5 | 5 | OK |
| Options tab agrees with Budget, one-time | 551540 | 551540 | OK |
| Options tab agrees with Budget, yearly | 189000 | 189000 | OK |

… (3 more sheets in the original file: Servers, Accounts, Incidents)
