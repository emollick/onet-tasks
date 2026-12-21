# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_SEND\_FIRST\_Containment\_Note\_CONFIDENTIAL.docx

[Open the file](output/1_SEND_FIRST_Containment_Note_CONFIDENTIAL.docx) · Word document, 40 KB

CCMRA Cyber Loss Control \| 28 August 2026 \| Claim CY26-0418, case CF-2026-0231

**To:** Gloria Hussain, Tyrone Kelley **Copy:** claims adjuster, Deputy Chief Reyes, Dmitri Welch, breach counsel, Sophia Moreno

[TABLE]

|     | **What is still open**                                                                                                                                                                                                        | **What to do**                                                                                                                                                                    | **By**                     |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| C1  | **HIST-01 at the water plant.** The intruder installed remote-control software (ScreenConnect) on 21 June. The recovery log kept it as the integrator’s. Calumet’s letter says they keep no standing connection to any plant. | Tyrone: unplug the **Village-side** network cable. Leave the plant-side cable and the power alone. Do not uninstall anything: it is evidence. The plant runs without this server. | Today                      |
| C2  | **A Microsoft 365 app called “PDF Sync Pro”**, approved from the FIN-07 account on 28 May. It can read that person’s mail and files. Changing the password does not remove it.                                                | Tyrone: export its activity, then delete it and sign FIN-07 out everywhere.                                                                                                       | Today                      |
| C3  | **A certificate that signs in as the domain Administrator** until June 2027, whatever the password. The server that issued it (CA01) was also opened by the intruder, so it cannot be trusted.                                | Tyrone: withdraw the template MG-Contractor-VPN today. MCT: build a new certificate server from 1 September.                                                                      | Today, then 11 and 25 Sept |
| C4  | **Three service passwords never changed.** One, svc-rms, is a full administrator with a 2017 password, and the intruder copied it.                                                                                            | Tyrone: give the RMS vendor notice today. Change it on the morning of Thursday 3 September. Police records are down about half an hour.                                           | 3 and 8 Sept               |
| C5  | **Nine firewall VPN accounts** kept their old token codes. At least four belong to people who no longer need them.                                                                                                            | Tyrone: delete vpn-gis, vpn-permit, vpn-calumet and vpn-trustee1 today. New tokens for the ones that stay.                                                                        | Today, then 4 Sept         |
| C6  | **The domain’s master key (krbtgt)** was reset once. It takes two resets to shut out a copied key.                                                                                                                            | Tyrone: reset it on 9 September, and once more after C3 is finished.                                                                                                              | 9 and 25 Sept              |
| C7  | **The VMware hosts** were joined back to the domain just as they were when the intruder used them to encrypt everything.                                                                                                      | Tyrone: take them off the domain. Village Hall servers are down on two evenings.                                                                                                  | 9 and 10 Sept              |

##### What we need from each of you

- **Tyrone:** export the firewall logs from the Hall and the water plant **before** you change anything. They go back only about 16 days. This week’s jobs are about six hours on top of your project time. The steps are in section 2 of the plan that comes with this note.

- **Claims adjuster:** please approve MCT’s labor for the new certificate server, 36 hours, \$6,660, and two server licenses, \$2,300. Calumet still has to price the rebuild of HIST-01, which cannot happen before October. Please agree it in writing before the file closes on 30 September.

- **Sophia:** please check the exports, HIST-01 and the domain controllers for any use since 29 June, and copy HIST-01 before it is rebuilt.

- **Counsel:** C1 and C2 may mean access went on after June. Please consider whether that affects notification.

- **Gloria:** please do two things. Order the backup unit on Monday 31 August (Fox River FR-60418, HR-36 only, \$19,800, within your authority) so it is in before early voting. And **do not sign the reinsurer’s statement yet**.

**If any check shows use since June, stop, leave things as they are and call CCMRA.** Every password would then need changing again, and the dates in the plan would move.

## 2\_Board\_Report\_Part\_1\_PUBLIC.docx

[Open the file](output/2_Board_Report_Part_1_PUBLIC.docx) · Word document, 44 KB

Recommendations to the Board of Trustees, Village of Marlow Grove \| 31 August 2026 \| Part 1 of 2

[TABLE]

#### Your two questions

##### “We were told every account had multi-factor and every computer had protection. Why did this happen?”

Because that answer counted the tools. It did not test them, and “every” was too strong: some systems cannot run these tools at all. Three things went wrong.

- **The second sign-in step was beaten, not missing.** An employee was led to a convincing false page and gave it both the password and the second proof. The remote access account the intruder used also passed both steps.

- **The protection software raised the alarm and nobody was there to hear it.** It sent five warnings in the ten days before the attack. All came between 9 at night and 2 in the morning, by e-mail, to a mailbox nobody was reading.

- **The backups could be erased by an administrator.** By then the intruder had made themselves one. What saved the Village was a monthly copy in a locked safe, which had been made for the auditors.

We cannot prove how the intruder first got in. Two routes fit the evidence, one through an e-mail account and one through network equipment. This plan closes both.

##### “Why should we believe the next plan?”

Please don’t take it on trust. Each promise has a test, a date and a checker who did not do the work.

| **What you will be shown**                                                                                      | **By**      | **Checked by**       |
|-----------------------------------------------------------------------------------------------------------------|-------------|----------------------|
| A Village server brought back from the new backup, and an administrator trying and failing to erase that backup | 16 October  | CCMRA                |
| The water plant barrier, tested by its installer                                                                | 21 October  | Water Superintendent |
| A list of people without a security key, with no names on it                                                    | 30 October  | Village Manager      |
| The incident plan, practiced for half a day by the people who would use it                                      | 18 November | CCMRA                |
| A test alarm set off at night without warning, and what the watching service did about it                       | 20 November | CCMRA                |

We suggest the Village Manager gives the Board one page a month on these until they are done. We will check progress ourselves on 14 December and 15 March.

#### What to do, in this order

**Table 1. The nine recommendations**

| **What**                               | **In plain words**                                                                                                              | **What it would have done in June**                                                                                                         | **Who and by when**                                |
|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| **R1 Locked backups**                  | A backup unit nobody can erase until a set time has passed. Not administrators, not the supplier.                               | The intruder erased every nightly backup. The Village fell back on a copy from 31 May and lost most files saved after it.                   | Village IT, Fox River. Tested by 16 October        |
| **R2 Watching, day and night**         | Analysts at Lakebridge watch the protection software at all hours and can cut off an infected computer.                         | The first warning came nine days before the attack and a week before the files were taken. Acting on it would probably have prevented both. | Lakebridge, Village IT. All in place by 30 October |
| **R3 Water plant barrier**             | Lets plant records out to the office and lets nothing back in.                                                                  | Keeps trouble in the offices away from plant controls. The link to June is in Part 2.                                                       | Calumet Controls. By 21 October                    |
| **R4 Security keys**                   | A small key on a key ring, used to sign in. It will not work on a false page. Nobody needs to use a personal phone.             | The false page on 28 May would have got nothing it could use.                                                                               | MCT, Village IT. By 30 October                     |
| **R5 New remote access**               | Staff and outside companies reach only the systems they need, through Microsoft 365. The present remote access is switched off. | The intruder came and went through remote access for more than three weeks.                                                                 | MCT, Village IT. By 9 October                      |
| **R6 Separate administrator sign-ins** | IT uses special accounts, on special computers, only for administrator work.                                                    | One administrator account opened almost everything. This makes it much harder to get and to use.                                            | MCT, Village IT. By 6 November                     |
| **R7 A year of records**               | Network and e-mail records kept for 12 months.                                                                                  | Records were too short to show how it began. It would not have stopped the attack, but it shortens the next investigation.                  | Village IT. By 30 October                          |
| **R8 Replace older servers and PCs**   | Moves them to versions their makers still support.                                                                              | Not a cause in June. The reinsurer requires it, and unsupported systems are an easy way in.                                                 | MCT, Village IT. By 20 November                    |
| **R9 A written plan, practiced**       | Who decides, who to call, how to work on paper.                                                                                 | We have not seen a written plan. One would have shortened the first hours.                                                                  | Village Manager, with CCMRA. By 18 November        |

#### What it costs and who pays

**Table 2. Orders for approval**

|                                                                      | **Supplier**            | **One time**  | **Per year**     |
|----------------------------------------------------------------------|-------------------------|---------------|------------------|
| R1 Backup unit (Manager’s authority, from contingency)               | Fox River               | \$19,800      | none for 3 years |
| R1 Extra storage for it                                              | Fox River               | \$9,400       | none for 3 years |
| R2 Set-up, then watching for 197 computers, one-year term            | Lakebridge              | \$4,800       | \$32,860         |
| R3 Water plant barrier                                               | Calumet Controls        | \$24,600      | none             |
| R4 250 security keys (\$6,875) and labor to hand them out (\$11,285) | Fox River, MCT          | \$18,160      | none             |
| R5 Set-up labor, then service for 34 people                          | MCT, Fox River          | \$4,070       | \$3,264          |
| R6 Labor (\$5,180) and one PC (\$1,050)                              | MCT, Fox River          | \$6,230       | none             |
| R7 Storage for records                                               | Microsoft via Fox River | none          | \$1,440          |
| R8 Five licenses (\$5,750), labor (\$9,250), one PC (\$1,050)        | Fox River, MCT          | \$16,050      | none             |
| R9 Plan and exercise                                                 | CCMRA                   | free          | free             |
| **Total**                                                            |                         | **\$103,110** | **\$37,564**     |

| **Where the money comes from**      | **Used** | **Limit** | **Left** |
|-------------------------------------|----------|-----------|----------|
| CCMRA grant, one-time costs only    | \$83,310 | \$85,000  | \$1,690  |
| Village contingency, one-time costs | \$19,800 | \$40,000  | \$20,200 |
| Yearly budget                       | \$37,564 | \$45,000  | \$7,436  |

- **The Village pays first and is repaid.** It could be waiting for about \$51,000 at the end of October.

- **We have advised the Manager to order the backup unit now,** within her own authority. It takes five weeks to arrive and must be working before Village Hall closes to IT work for early voting on 19 October. Ordering before the Board’s vote means the grant cannot pay for it. Waiting would save the Village only about \$1,700. The extra storage in Table 2 goes with it, so the Board should see the two together: \$29,200.

- **Some recovery work is still being finished.** It is an insurance claim cost and is not in these figures.

#### What should wait, and what that risks

##### CivicWatch

MCT put in long hours getting the Village running again, and they are part of this plan. Their log service would suit a village that already has round-the-clock watching. June showed that Marlow Grove needs the watching first.

CivicWatch is read from 8 to 5 on working days. All five warnings in June came at night. After hours it sends a text and an e-mail to a Village contact, and the Village has to act. It costs \$18,500 and then \$31,200 a year for three years, about the same as round-the-clock watching. The yearly budget cannot carry both, and it would not meet the reinsurer’s condition for watching at all hours. R7 keeps the same kind of records for \$1,440 a year, though nobody reviews them daily.

##### Everything else we set aside

| **What**                                 | **Cost**                      | **Why not now**                                                                                 | **Risk that stays**                                                                               | **When**                                     |
|------------------------------------------|-------------------------------|-------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|----------------------------------------------|
| Dividing up the Village network          | \$31,340                      | Over what is left of the grant and contingency by \$9,450. IT has no hours for it before voting | An intruder who got past everything else could reach more systems before being stopped            | Summer 2027. Save unspent contingency for it |
| New server platform licenses             | \$14,400 a year, plus \$5,550 | Would put yearly costs \$6,964 over the ceiling                                                 | The present version has limits. Part 2 gives the safeguards. It will be declared to the reinsurer | Decide in the May 2027 budget                |
| Staff awareness course                   | \$4,176 a year                | Keys do more against false sign-in pages. The grant cannot pay for training                     | Staff may still be fooled into sending money or information                                       | First call on new money, May 2027            |
| Second backup copy off site              | About \$2,600 a year          | R1 and the monthly copy in the safe come first                                                  | A disaster that destroyed all the copies at once                                                  | May 2027                                     |
| Outside security test                    | \$22,000                      | Test the work once it is finished                                                               | Mistakes we have not spotted                                                                      | After the network is divided                 |
| Extra administrator tools (two products) | \$32,992 a year, plus \$6,000 | More than two IT staff need. R6 covers the main risk                                            | Administrator access is not time-limited automatically                                            | No date. Not needed at this size             |

We also turned down a cheaper watching service. It would save about \$14,000 a year, but some of its staff are abroad and it has no agreement for police systems. The police could not use it.

#### What staff and residents will notice

Nobody is expecting more disruption, so please pass this on.

- **September:** two evenings with Village Hall systems down, half an hour without police records one morning, and squad cars in for a short visit a few at a time.

- **By 9 October:** remote workers sign in a new way.

- **12 to 30 October:** everyone collects a key in person, with ID. Village Hall goes first, then police, fire, public works and water.

- **19 October to 3 November:** nothing is touched on the Village Hall network or servers. Work moves to the police station, fire stations and water plant.

- **4 to 20 November:** a few evenings when permits, printing, maps or shared files are off. No work in the week of 9 November, when police records change over.

#### Suggested motion

[TABLE]

**Why there is a Part 2.** This report goes on the Village website. Part 2 holds the technical plan, the insurance terms and the safeguards for what is left for later. Publishing those would help the next intruder. Trustees can ask the Village Manager to see it.

## 3\_Implementation\_Plan\_Part\_2\_CONFIDENTIAL.docx

[Open the file](output/3_Implementation_Plan_Part_2_CONFIDENTIAL.docx) · Word document, 48 KB

Village of Marlow Grove \| CCMRA Cyber Loss Control \| 31 August 2026 \| Part 2 of 2  
For the Village Manager, IT Manager, Deputy Chief, Water Superintendent, claims adjuster and counsel. Costs, hours and dates are in the workbook.

#### 1. Where things stand

The Village is running again, but the network is not clean yet. MCT’s proposal and the closing entry in the recovery log say it is. Sophia’s report shows several things from June that the recovery did not undo, mostly because that work was done before her report came in on 8 July. Section 2 closes them. It is claim work and starts now.

Section 3 sets up the nine recommendations the Board will vote on. Nothing the grant pays for can be ordered before **Tuesday 15 September**.

#### 2. Close-out work (claim cost, no Board vote)

**Order matters.** Copy evidence first. Remove the ways in (C1 to C5) before the last krbtgt reset (C6), or an intruder could simply take the new keys.

[TABLE]

#### 3. The nine recommendations: how to set them up

Prices, orders and due dates are in Part 1. What each would have changed in June is there too.

##### R1 Locked backups

Village 28 hours. Fox River two days on site, 7 and 8 October.

- **Order the HR-36 on Monday 31 August and the HX-36 shelf on 15 September.** The unit takes five weeks. Ordered after the Board it would arrive on 20 October, with the Hall closed.

- **Don’t join it to the domain.** MCT’s option D is the same unit at the same price, but domain-joined. A stolen administrator account could then reach it, and the reinsurer’s condition 3 would fail. Buy direct and use its own accounts with tokens.

- **Lock for 35 days, not the 14 quoted.** The intruder was inside for at least 24 days, so 14 days of backups would all have been made after they arrived. At 35 days it holds 47.7 TB today and about 60 TB after three years’ growth. One unit holds 36 TB; with the shelf it is 72 TB. Run 21 days (31.7 TB) until the shelf is in.

- **Put it at the police station.** Thirteen of the 18 servers are at the Hall, so this keeps the copy in another building, and you can work on it during voting. Ask the Deputy Chief, and have Fox River confirm rack space and power, before it is delivered. If it can’t go there, put it at the Hall and bring off-site storage forward (\$2,563 a year, which still fits).

- Keep BK01 for quick restores and keep Janice’s monthly USB. Take svc-backup out of Domain Admins.

**Done when:** by 16 October, part of FS01 and one police server have been restored to an isolated network, and a domain administrator has tried to delete the backup and failed. By 30 October the lock is 35 days.

##### R2 Lakebridge, watching at all hours

Village 24 hours. Sign 15 September, live about three weeks later.

- **197 machines:** 145 PCs and laptops, 31 cars, 20 servers, one new PC. Install the missing agent on VH-WS-036, VH-LT-011 and FD-LT-006.

- **Act first** on everything outside the police. **Call first** for the 31 cars, RMS01, EVID01, CADINT01, PDFS01, DC03 and the dispatch and desk PCs the Deputy Chief names. They ring the police desk, then IT.

- **Police machines wait for the Deputy Chief.** He needs the signed CJIS addendum and fingerprint checks first. Start both on 15 September.

- **Agree one rule for voting.** The Clerk should know that Lakebridge may cut off an infected Hall machine between 19 October and 3 November.

- Until this is live, Tyrone’s phone is the only cover at night. Blocking on servers (C8) helps in the meantime. That gap is why this is signed the day after the Board.

**Done when:** Lakebridge’s list matches the asset list, and a test alarm at night gets a call or an isolation without Tyrone doing anything.

##### R3 Water plant barrier

Village 18 hours. Calumet, 19 to 21 October, with C9.

- Order 15 September; parts take three weeks. Nothing changes on the plant side before flushing ends on 9 October. Until then the cable stays out.

- Data goes one way, from plant control to HIST-01. In June the intruder used HIST-01 to probe the plant network.

- The operator stations get no agent, as Calumet asks.

- **If money runs short, save here.** Leaving the cable out costs nothing and loses only the office view of trends.

**Done when:** Calumet shows that a machine on the Village side can’t reach plant control, and HIST-01 is back with an agent.

##### R4 Security keys

Village 8.7 hours, MCT 61 hours.

- One key each for 174 people, second keys for IT and outside administrators, the rest as spares.

- Hall and trustees 12 to 16 October, police at shift change 19 to 23 October, fire, public works and water 26 to 30 October.

- Set up each group’s rule in report-only mode first. Make the key the only accepted method the day after its desk. Lost key: come in with ID, get a spare.

- MCT suggests number matching instead. FIN-07 was using number matching on 28 May, and the false page got past it.

- The 2023 side letters are respected: nobody needs a personal phone, and the unions had no objection to a key.

**Done when:** Microsoft 365 shows nobody without a key, and a password with a phone code is refused.

##### R5 Remote access

Village 8 hours, MCT 22 hours.

- Connectors on one Hall server and one police server. 29 staff and five guests: three MCT engineers, the RMS vendor, the auditors.

- Each outside company reaches only its own system. The RMS vendor must be working on it well before the cutover.

- Switch the VPN portal off on 9 October and close it at the firewall. Keep the site links and the squad car tunnel.

**Done when:** the portal doesn’t answer from outside, and the nine local accounts are gone.

##### R6 Separate administrator accounts

Village 10 hours, MCT 28 hours.

- Named administrator accounts for two IT staff and three MCT engineers. MCT’s are switched on only for a job.

- Two PCs used for nothing else: one new, and IT-LT-002. They open with a key. Servers accept administrator logons only from them.

- Turn on Windows LAPS so every machine has its own local password.

**Done when:** an administrator logon from an ordinary PC is refused, and everyday accounts have no administrator rights.

##### R7 Records for 12 months

Village 8 hours.

- Send firewall and Microsoft 365 logs to storage. The firewall first: it keeps only 16 days now. Alert if nothing arrives for a day.

**Done when:** you can open a firewall entry more than 16 days old.

##### R8 Older servers and PCs

Village 20 hours, MCT 50 hours.

- EVID01 by 23 October. APP02 and PRINT01 4 to 6 November. GIS01 and FS01 16 to 20 November. Back up each one first and keep the old copy for two weeks.

- Don’t buy a license for RMS01. The new records server replaces it.

- Five fire station PCs run Windows 10 Pro, which is out of support, and have no agent. Four new PCs are already in the storeroom (SPARE-01 to 04), so buy one.

**Done when:** the asset list shows no Server 2016 and no Windows 10 Pro in service.

##### R9 Incident plan

Village IT 20 hours, plus the Manager’s and department heads’ time.

- Four or five pages: who decides, who to call, how to work on paper, and a contact list kept off the network. CCMRA runs the half-day exercise on 18 November.

**Done when:** the plan is signed, the exercise is recorded and fixes have names and dates.

#### 4. Week by week

| **Week of** | **Village h** | **MCT h** | **What happens**                                                                                      | **Watch for**                           |
|-------------|---------------|-----------|-------------------------------------------------------------------------------------------------------|-----------------------------------------|
| 24 Aug      | 6             | 0         | C1 cable, C2 app, C3 template, C5 deletions. RMS vendor notice                                        | Extra to the 22 hours                   |
| 31 Aug      | 22            | 20        | C2 rest, C5 tokens. Thu 3: svc-rms, DC03. New certificate server starts. **Order backup unit Mon 31** | Records down half an hour Thursday      |
| 7 Sept      | 21            | 16        | Tue 8: svc-mdtvpn. Wed and Thu evening: Hall hosts. krbtgt. Fri 11: CA01 out of NTAuth                | Labor Day. Final report due noon 9 Sept |
| 14 Sept     | 21            | 10        | 18 cars. Police host. Lakebridge starts. R6 starts                                                    | **Board 14 Sept. Orders 15 Sept**       |
| 21 Sept     | 21.5          | 18        | 13 cars. CA01 off. Second krbtgt. R2, R6                                                              | Claim file closes 30 Sept               |
| 28 Sept     | 22            | 22        | R5 built. R2, R6, R7                                                                                  | Quotes lapse 30 Sept                    |
| 5 Oct       | 17            | 0         | Backup unit in 7 and 8 Oct, first full at the weekend. Lakebridge live. Portal off 9 Oct              | Flushing ends 9 Oct                     |
| 12 Oct      | 20.7          | 23.9      | Restore test. Hall keys. EVID01 starts. Fire PCs                                                      | **Last Hall work Fri 16 Oct**           |
| 19 Oct      | 20.9          | 25.3      | Water barrier, HIST-01. Police keys. EVID01 done. Shelf arrives                                       | Hall closed                             |
| 26 Oct      | 21.1          | 21.7      | Other keys. 35-day lock on. Plan drafted. Police live with Lakebridge                                 | Hall closed to 3 Nov                    |
| 2 Nov       | 15            | 20        | From Wed 4: APP02, PRINT01. Last admin and fire PC work                                               | Hall open 4 Nov                         |
| 9 Nov       | 0             | 0         | Nothing. RMS cutover                                                                                  |                                         |
| 16 Nov      | 20            | 20        | svc-rms and RMS01 retired. GIS01, FS01. Exercise Wed 18. Night test alarm. Evidence                   | FS01 moves overnight                    |
| 23 Nov      | 6             | 0         | Evidence checked and signed                                                                           | Thanksgiving. 11 hours                  |

That is 228 of the 253 hours you have from 31 August, and no week is over. **There is little slack before 19 October.** If a week slips, push R7 first, then the fire station PCs, then R6. Don’t push C1 to C8, R1 or R2. MCT’s hours are used wherever they can do the work, 197 in all, because yours are scarcer than the grant.

**Who needs telling, and when**

| **Who**              | **What**                                                                                              | **When**                                                        |
|----------------------|-------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| Village Manager      | Hall servers down on the evenings of 9 and 10 September, and for each server move in November         | One week before                                                 |
| Deputy Chief         | Cars: the list for each shift. svc-rms, DC03, EVID01: the time                                        | The day before for cars. Three business days for the RMS vendor |
| Clerk                | Last Hall work 16 October. Nightly backups carry on during voting. Lakebridge may act in an emergency | By 1 October                                                    |
| Water Superintendent | Cable out on 28 August. Trends only at the operator stations until 21 October                         | Same day                                                        |

#### 5. What we left out, and why

[TABLE]

#### 6. The reinsurer: what to send by 30 November

If the conditions are met, the ransomware limit stays at \$1,000,000 and the deductible at \$25,000. If not, they become \$100,000 and \$100,000. Keep these figures out of public papers.

| **Condition**        | **Evidence to collect**                                                                                                                                                                      | **Where you will be**                                          |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| 1 Sign-in            | Report from Microsoft 365 of keys by person. Portal off. List of administrator accounts, MCT included                                                                                        | Met, with exception C below                                    |
| 2 Endpoint           | Lakebridge’s machine list checked against the asset list. Record of the night test                                                                                                           | Met, with exception A. Say that police machines are call-first |
| 3 Backups            | Lock setting, proof it is not in the domain, restore record of October                                                                                                                       | Met                                                            |
| 4 Supported software | Asset list with versions. Server 2016 gone by 20 November (support ends 12 January 2027), Windows 10 Pro gone, SQL 2016 gone with RMS01. Put Windows 11 24H2 PCs on 25H2 before October 2027 | Met, with exception B                                          |
| 5 Incident plan      | The plan and the 18 November exercise record                                                                                                                                                 | Met                                                            |

**Draft for Schedule C**

| **Exception**                                                          | **Reason**                                                                                         | **Protection in its place**                          | **Ends**                                |
|------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|------------------------------------------------------|-----------------------------------------|
| A. Three water plant operator stations have no agent                   | Calumet can’t support them with one. Windows is supported to January 2032 and updated each quarter | Barrier (R3), no internet, no Village connection     | 31 December 2027, reviewed with Calumet |
| B. VMware 7 on three hosts and vCenter                                 | Out of support. Upgrade is beyond this year’s budget                                               | C7, locked backups, watching on every server         | 31 July 2027, if the Board funds it     |
| C. Emergency accounts (VMware root, firewall console, domain recovery) | These can’t use a key                                                                              | Sealed passwords, usable only from administrator PCs | 31 December 2027                        |

If police clearance or a server move runs late, add it to Schedule C with an end date. Don’t leave it out.

**Ask about B now.** Please have Tammy Wright put it to Halvorsen before Fox River’s price lapses on 30 September. If they refuse it, the Board must choose between finding \$6,964 a year over the ceiling, plus 30 MCT hours (\$5,550), and the smaller cover.

**Gloria: when can you sign?** Not when the endpoint work is finished. Sign between 27 and 30 November, after we have checked each line with Tyrone, and with Schedule C attached. Please don’t repeat “yes, 100%”. As of 10 August, eight PCs and the three operator stations had no agent. Cover can be withdrawn if the statement is wrong. An honest exception is usually accepted. Have counsel look at it, and at January’s application, first.

#### 7. Answers and assumptions

**Tyrone: do the 2016 servers matter?** Yes. Microsoft stops fixing them on 12 January 2027, twelve days into the new cover. Hence R8.

**Deputy Chief:** no car leaves without LEADS, no more than six at a time, and you approve each outside company first. MCT also needs a current CJIS addendum. We saw fingerprints from 2023 but no addendum.

**The grant (LC-14).** Parts 1 and 2 together give what section 6 asks for. Yearly charges, training, staff time and claim costs are kept out. Invoices must be dated by 31 December.

**What we assumed.** Tell us if any is wrong.

- Lakebridge’s onboarding fee counts as a professional service, so the grant can pay it. The two licenses for C3 are a claim cost. Contingency covers either if not.

- The backup unit and its shelf can be two purchases, so the first is within the Manager’s \$20,000. If the Village attorney disagrees, order both on 15 September. They arrive on 20 October, go in at the police station, and Hall backups move over from 4 November.

- Tyrone can find six emergency hours in the week of 24 August.

- Guest users need no extra Microsoft license for R5. Fox River should confirm.

- Hours for C1, C8, C9, R9 and the evidence are our estimates. The rest come from Tyrone and MCT.

- Support end dates are the makers’ published ones as we know them. Check them before they go to Halvorsen.

## 4\_Costs\_Hours\_Dates\_CONFIDENTIAL.xlsx

[Open the file](output/4_Costs_Hours_Dates_CONFIDENTIAL.xlsx) · Excel workbook, 42 KB

**Sheet: Summary**

| Marlow Grove: cyber defenses, costs, hours and dates |   |   |   |   |   |
|---|---|---|---|---|---|
| Workbook behind the CCMRA recommendations of 31 August 2026. Everything on this page is calculated from the other tabs. |   |   |   |   |   |
| Does the money fit? | Plan | Limit | Left | Fits? | What it means |
| Grant, one-time | 83310 | 85000 | 1690 | Yes | Orders from 15 September. Invoices dated by 31 December |
| Contingency, one-time | 19800 | 40000 | 20200 | Yes | Keep the rest for anything that runs over, and for segmentation next year |
| Yearly costs | 37563.6 | 45000 | 7436.4 | Yes | Full yearly price, every year from this one |
| Claim: outside labor on the new certificate server | 6660 | 15000 | 8340 | Yes | No Board vote. File closes 30 September |
| Claim: all priced items | 8960 |   |   |   | Rebuild of HIST-01 is not priced yet |
| All one-time improvements, grant and contingency | 103110 |   |   |   |   |
| Do the hours fit? | Planned | There are | Spare | Fits? |   |
| Village IT, weeks of 31 August to 23 November | 228.2 | 253 | 24.8 | Yes | "Fits" means no single week is over |
| Village IT, emergency hours in the week of 24 August | 6 | 6 | 0 | Yes | Asked for, not offered. Tyrone to agree |
| MCT | 196.9 | 390 | 193.1 | Yes |   |
| Dates that do not fit | 0 | 0 |   | Yes | From the Dates tab |
| Grant lines that break a grant rule | 0 | 0 |   | Yes | From the Money tab |
| Recommendation | Grant | Contingency | Yearly | Village hours | Done by |
| R1  Locked backups | 9400 | 19800 | 0 | 28 | Tested 16 October; full lock period by 30 October |
| R2  24-hour watching | 4800 | 0 | 32859.6 | 24 | Live 6 to 9 October; police and cars by 30 October |
| R3  Water plant barrier | 24600 | 0 | 0 | 18 | 21 October |
| R4  Security keys for everyone | 18160 | 0 | 0 | 8.7 | 30 October |
| R5  New remote access, old portal off | 4070 | 0 | 3264 | 8 | 9 October |
| R6  Separate administrator accounts and PCs | 6230 | 0 | 0 | 10 | 6 November |
| R7  Logs kept for 12 months | 0 | 0 | 1440 | 8 | 30 October |
| R8  Older servers and PCs replaced | 16050 | 0 | 0 | 20 | 20 November |
| R9  Incident plan and exercise | 0 | 0 | 0 | 20 | 18 November |
| Total | 83310 | 19800 | 37563.6 | 144.7 | Close-out work (C1 to C9) and evidence (E1, E2) are extra hours |
| How to use it |   |   |   |   |   |
| Blue figures are inputs. Black figures are formulas. |   |   |   |   |   |
| Janice: Money, Cash by month and What if. Tyrone: Village hours, MCT hours and Dates. |   |   |   |   |   |
| Keep this workbook out of the public Board packet. It names systems and dates. |   |   |   |   |   |
| Hours marked "CCMRA estimate" are ours. All others are from the Labor tab of the quotes workbook. |   |   |   |   |   |

**Sheet: Money**

| Money: every line, who pays and when |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Switch "In plan?" or "Paid from" and the Summary follows. Lines marked No are left for later or not recommended; their prices are kept here so they can be tested. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | What | Supplier | In plan? | Quantity | Unit price | One-time | Yearly | Paid from | Who approves | Order on | Invoice by about | Grant check | Note |
| C3 | New certificate server: MCT labor | MCT | Yes | 36 | 185 | 6660 |   | Claim | Adjuster | 2026-08-31 | 2026-09-30 | - | Finishes containing the incident, so a claim cost |
| C3 | Two Windows Server licenses for it | Fox River | Yes | 2 | 1150 | 2300 |   | Claim | Adjuster | 2026-08-31 | 2026-09-30 | - | Not labor: ask the adjuster to confirm. Contingency if refused |
| C9 | Rebuild HIST-01 | Calumet | Yes | 1 | 0 | 0 |   | Claim | Adjuster | 2026-09-15 | 2026-10-31 | - | NO PRICE YET. Calumet to quote; adjuster to agree it in writing before 30 September |
| R1 | Backup unit HR-36, 36 TB | Fox River | Yes | 1 | 19800 | 19800 |   | Contingency | Manager | 2026-08-31 | 2026-10-05 | - | Ordered before the Board so it is in before voting starts. That makes it ineligible for the grant |
| R1 | Backup shelf HX-36, 36 TB more | Fox River | Yes | 1 | 9400 | 9400 |   | Grant | Board | 2026-09-15 | 2026-10-20 | OK | Needed for a 35-day lock. See Backup size |
| R2 | Lakebridge onboarding | Lakebridge | Yes | 1 | 4800 | 4800 |   | Grant | Board | 2026-09-15 | 2026-09-30 | OK | One-time professional service |
| R2 | Lakebridge watching, per year | Lakebridge | Yes | 197 | 166.8 |   | 32859.6 | Yearly budget | Board | 2026-09-15 | 2026-09-30 | - | Billed a year in advance |
| R3 | Water plant barrier | Calumet | Yes | 1 | 24600 | 24600 |   | Grant | Board | 2026-09-15 | 2026-10-31 | OK |   |
| R4 | Security keys | Fox River | Yes | 250 | 27.5 | 6875 |   | Grant | Board | 2026-09-15 | 2026-09-30 | OK | 174 people plus spares and second keys. Price is for 250 or more |
| R4 | Security key desk: MCT labor | MCT | Yes | 61 | 185 | 11285 |   | Grant | Board | 2026-09-15 | 2026-10-31 | OK |   |
| R5 | Remote access set-up: MCT labor | MCT | Yes | 22 | 185 | 4070 |   | Grant | Board | 2026-09-15 | 2026-10-31 | OK |   |
| R5 | Remote access service, per year | Fox River | Yes | 34 | 96 |   | 3264 | Yearly budget | Board | 2026-09-15 | 2026-09-30 | - |   |
| R6 | Separate administrator accounts: MCT labor | MCT | Yes | 28 | 185 | 5180 |   | Grant | Board | 2026-09-15 | 2026-09-30 | OK |   |
| R6 | One administrator PC | Fox River | Yes | 1 | 1050 | 1050 |   | Grant | Board | 2026-09-15 | 2026-09-30 | OK | The second is IT-LT-002, already owned |
| R7 | Log storage, 12 months, per year | Microsoft / Fox River | Yes | 1 | 1440 |   | 1440 | Yearly budget | Board | 2026-09-15 | 2026-09-30 | - |   |
| R8 | Windows Server 2025 licenses | Fox River | Yes | 5 | 1150 | 5750 |   | Grant | Board | 2026-09-15 | 2026-09-30 | OK | FS01, APP02, PRINT01, GIS01, EVID01. RMS01 is replaced from the police budget |
| R8 | Move EVID01: MCT labor | MCT | Yes | 10 | 185 | 1850 |   | Grant | Board | 2026-09-15 | 2026-10-31 | OK |   |
| R8 | Move four Village Hall servers: MCT labor | MCT | Yes | 40 | 185 | 7400 |   | Grant | Board | 2026-09-15 | 2026-11-30 | OK |   |
| R8 | Replacement PC for the fire stations | Fox River | Yes | 1 | 1050 | 1050 |   | Grant | Board | 2026-09-15 | 2026-09-30 | OK | Five needed. Four new ones are already in the storeroom |
| R9 | Incident plan and exercise | CCMRA | Yes | 1 | 0 | 0 |   | Grant | Board | 2026-09-15 | 2026-11-30 | OK | Free to members |
|   | Left for later (L) and not recommended (N) |   |   |   |   |   |   |   |   |   |   |   |   |
| L1 | VMware vSphere 8, per year | Fox River | No | 96 | 150 |   | 14400 | Yearly budget | Board | 2027-05-03 | 2027-05-31 | - | Decide with the May 2027 budget. Declared to the reinsurer meanwhile |
| L1 | VMware upgrade: MCT labor, 3 hosts | MCT | No | 30 | 185 | 5550 |   | Contingency | Board | 2027-05-03 | 2027-07-31 | - | 10 hours a host |
| L2 | Village network segmentation: equipment | MCT | No | 1 | 19500 | 19500 |   | Contingency | Board | 2027-05-03 | 2027-07-31 | - | Quote lapses 30 September 2026. Ask again |
| L2 | Village network segmentation: MCT labor | MCT | No | 64 | 185 | 11840 |   | Contingency | Board | 2027-05-03 | 2027-07-31 | - | Plus 20 Village hours |
| L3 | Off-site locked copy (FoxVault), per year | Fox River | No | 23.7276 | 108 |   | 2562.58 | Yearly budget | Board | 2027-05-03 | 2027-05-31 | - | Priced for a 14-day lock |
| L4 | Staff awareness course, per year | Harbor Learning | No | 174 | 24 |   | 4176 | Yearly budget | Board | 2027-05-03 | 2027-05-31 | - | Training: the grant cannot pay |
| L5 | Outside penetration test | Harbor Point | No | 1 | 22000 | 22000 |   | Contingency | Board | 2027-09-01 | 2027-10-31 | - | After segmentation |
| N1 | CivicWatch set-up | MCT | No | 1 | 18500 | 18500 |   | Grant | Board | 2026-09-15 | 2026-10-31 | - | Not recommended |
| N1 | CivicWatch, per year | MCT | No | 12 | 2600 |   | 31200 | Yearly budget | Board | 2026-09-15 | 2026-10-31 | - | Not recommended |
| N2 | Entra ID P2, per year | Fox River | No | 174 | 108 |   | 18792 | Yearly budget | Board | 2026-09-15 | 2026-10-31 | - | Not needed at this size |
| N3 | Privileged access vault set-up | Fox River | No | 1 | 6000 | 6000 |   | Grant | Board | 2026-09-15 | 2026-10-31 | - | Not needed at this size |
| N3 | Privileged access vault, per year | Fox River | No | 1 | 14200 |   | 14200 | Yearly budget | Board | 2026-09-15 | 2026-10-31 | - | Not needed at this size |
|   | Total in the plan |   |   |   |   | 112070 | 37563.6 |   |   |   |   |   |   |

**Sheet: Cash by month**

| Cash by month |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The Village pays first and is repaid on invoice. This shows how much the Village is out of pocket at each month end. |   |   |   |   |   |   |   |   |
| Invoices in the month | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Total |
| Months between paying and being repaid | 1 | Assumed. LC-14 does not say. 0, 1 or 2 |   |   |   |   |   |   |
| Claim costs (sent to the adjuster) | 0 | 8960 | 0 | 0 | 0 | 0 | 0 | 8960 |
| Grant items | 0 | 24705 | 51205 | 7400 | 0 | 0 | 0 | 83310 |
| Contingency items | 0 | 0 | 19800 | 0 | 0 | 0 | 0 | 19800 |
| Yearly contracts | 0 | 37563.6 | 0 | 0 | 0 | 0 | 0 | 37563.6 |
| All invoices | 0 | 71228.6 | 71005 | 7400 | 0 | 0 | 0 | 149634 |
| Repaid by CCMRA (grant and claim) | 0 | 0 | 33665 | 51205 | 7400 | 0 | 0 | 92270 |
| Village is waiting for, at month end | 0 | 33665 | 51205 | 7400 | 0 | 0 | 0 | 51205 |
|   |   |   |   |   |   |   |   | Highest |

**Sheet: Village hours**

| Tyrone's weeks: Village IT hours |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two people together. Move the blue hours between weeks and watch the bottom rows. The week of 24 August is an emergency ask, outside the 22 hours a week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Job | Where the hours come from | Units | Hours each | Budget | 2026-08-24 | 2026-08-31 | 2026-09-07 | 2026-09-14 | 2026-09-21 | 2026-09-28 | 2026-10-05 | 2026-10-12 | 2026-10-19 | 2026-10-26 |
|   | Week of (Monday) |   |   |   |   | Emergency |   | Labor Day 7 Sep | Board 14 Sep |   |   |   |   | Hall closed | Hall closed |
| C1 | Cut HIST-01 off the Village network, export firewall logs | CCMRA estimate | 1 | 2 | 2 | 2 |   |   |   |   |   |   |   |   |   |
| C2 | Microsoft 365: remove the app, sessions, sign-in rules | Labor tab | 1 | 10 | 10 | 3 | 7 |   |   |   |   |   |   |   |   |
| C3 | New certificate server, Village share | Labor tab, MCT does it | 1 | 8 | 8 |   | 3 | 3 | 2 |   |   |   |   |   |   |
| C3 | Squad car certificates, 31 cars | Labor tab | 31 | 0.5 | 15.5 |   |   |   | 9 | 6.5 |   |   |   |   |   |
| C4 | Change svc-rms, svc-mdtvpn, svc-hist with vendors | Labor tab | 3 | 3 | 9 |   | 3 | 6 |   |   |   |   |   |   |   |
| C5 | Firewall local accounts and new tokens | Labor tab | 1 | 6 | 6 | 1 | 5 |   |   |   |   |   |   |   |   |
| C6 | Reset krbtgt, twice | Labor tab | 2 | 2 | 4 |   |   | 2 |   | 2 |   |   |   |   |   |
| C7 | VMware hosts off the domain and locked down | Labor tab | 3 | 5 | 15 |   |   | 10 | 5 |   |   |   |   |   |   |
| C8 | Patch DC03; servers set to block | CCMRA estimate | 1 | 4 | 4 |   | 4 |   |   |   |   |   |   |   |   |
| C9 | Rebuild HIST-01 with Calumet, Village share | CCMRA estimate | 1 | 2 | 2 |   |   |   |   |   |   |   |   | 2 |   |
| R1 | Locked backup: set up, first full, test restore, longer lock | Labor tab | 1 | 28 | 28 |   |   |   |   |   |   | 12 | 14 |   | 2 |
| R2 | 24-hour watching: onboarding, last agents | Labor tab | 1 | 24 | 24 |   |   |   | 5 | 9 | 8 | 2 |   |   |   |
| R3 | Water plant barrier | Labor tab | 1 | 18 | 18 |   |   |   |   |   |   |   |   | 14 | 4 |
| R4 | Security keys, ID check at the desk | Labor tab, MCT does it | 174 | 0.05 | 8.7 |   |   |   |   |   |   |   | 2.7 | 2.9 | 3.1 |
| R5 | Replace remote access, retire the VPN portal | Labor tab, MCT does it | 1 | 8 | 8 |   |   |   |   |   | 5 | 3 |   |   |   |
| R6 | Separate administrator accounts and PCs | Labor tab, MCT does it | 1 | 10 | 10 |   |   |   |   | 4 | 3 |   |   |   |   |
| R7 | Firewall and Microsoft 365 logs to storage | Labor tab | 1 | 8 | 8 |   |   |   |   |   | 6 |   |   |   | 2 |
| R8 | Move five servers off Windows Server 2016 | Labor tab, MCT does it | 5 | 2 | 10 |   |   |   |   |   |   |   |   | 2 |   |
| R8 | Replace five Windows 10 PCs at the fire stations | Labor tab | 5 | 2 | 10 |   |   |   |   |   |   |   | 4 |   | 2 |
| R9 | Write the incident plan (IT share) | CCMRA estimate | 1 | 12 | 12 |   |   |   |   |   |   |   |   |   | 8 |
| R9 | Half-day exercise, two people | CCMRA estimate | 2 | 4 | 8 |   |   |   |   |   |   |   |   |   |   |
| E1 | Retire RMS01, remove svc-rms after the cutover | CCMRA estimate | 1 | 2 | 2 |   |   |   |   |   |   |   |   |   |   |
| E2 | Reinsurer evidence and Schedule C | CCMRA estimate | 1 | 12 | 12 |   |   |   |   |   |   |   |   |   |   |
|   | Hours planned |   |   |   | 234.2 | 6 | 22 | 21 | 21 | 21.5 | 22 | 17 | 20.7 | 20.9 | 21.1 |
|   | Hours there are |   |   |   |   | 6 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 |
|   | Spare |   |   |   |   | 0 | 0 | 1 | 1 | 0.5 | 0 | 5 | 1.3 | 1.1 | 0.9 |
|   | Fits? |   |   |   |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |

… (more columns in the original file)

**Sheet: MCT hours**

| MCT hours by week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MCT can give up to 30 hours a week. These budgets feed the Money tab at the hourly rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Job | Where the hours come from | Units | Hours each | Budget | 2026-08-24 | 2026-08-31 | 2026-09-07 | 2026-09-14 | 2026-09-21 | 2026-09-28 | 2026-10-05 | 2026-10-12 | 2026-10-19 | 2026-10-26 |
|   | Week of (Monday) |   |   |   |   | Emergency |   | Labor Day 7 Sep | Board 14 Sep |   |   |   |   | Hall closed | Hall closed |
| C3 | New certificate server, old one retired | Labor tab | 1 | 36 | 36 |   | 20 | 16 |   |   |   |   |   |   |   |
| R6 | Separate administrator accounts and PCs | Labor tab | 1 | 28 | 28 |   |   |   | 10 | 18 |   |   |   |   |   |
| R5 | Remote access, VPN portal retired | Labor tab | 1 | 22 | 22 |   |   |   |   |   | 22 |   |   |   |   |
| R4 | Security key desk: 54 Hall, 58 police, 62 others | Labor tab | 174 | 0.35 | 60.9 |   |   |   |   |   |   |   | 18.9 | 20.3 | 21.7 |
| R8 | Move EVID01 (police station) | Labor tab | 1 | 10 | 10 |   |   |   |   |   |   |   | 5 | 5 |   |
| R8 | Move APP02, PRINT01, GIS01, FS01 (Village Hall) | Labor tab | 4 | 10 | 40 |   |   |   |   |   |   |   |   |   |   |
|   | Hours planned |   |   |   | 196.9 | 0 | 20 | 16 | 10 | 18 | 22 | 0 | 23.9 | 25.3 | 21.7 |
|   | Hours there are |   |   |   |   | 0 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 |
|   | Spare |   |   |   |   | 0 | 10 | 14 | 20 | 12 | 8 | 30 | 6.1 | 4.7 | 8.3 |
|   | Fits? |   |   |   |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |

… (more columns in the original file)

**Sheet: Dates**

| Dates: orders, arrivals and deadlines |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Change an order date or a lead time and see what still fits. |   |   |   |   |   |   |   |   |   |   |
| Ref | Step | Order or start | Lead days | Ready | Work starts | Work done | Must be done by | Why that date | Days to spare | Fits? |
| C1 | HIST-01 off the Village network | 2026-08-28 | 0 | 2026-08-28 | 2026-08-28 | 2026-08-28 | 2026-08-28 | Possible open door | 0 | OK |
| C2 | Unknown Microsoft 365 app removed | 2026-08-28 | 0 | 2026-08-28 | 2026-08-28 | 2026-08-28 | 2026-08-28 | Possible open door | 0 | OK |
| C4 | svc-rms changed, vendor on the line | 2026-08-28 | 6 | 2026-09-03 | 2026-09-03 | 2026-09-03 | 2026-09-09 | Before the packet is final | 6 | OK |
| C7 | Hall VMware hosts off the domain | 2026-09-08 | 0 | 2026-09-08 | 2026-09-09 | 2026-09-10 | 2026-09-30 | Claim file closes | 20 | OK |
| C3 | New certificate server live, old one no longer trusted for logon | 2026-09-01 | 0 | 2026-09-01 | 2026-09-01 | 2026-09-11 | 2026-09-14 | Before the cars start | 3 | OK |
| C3 | All 31 cars on new certificates | 2026-09-14 | 0 | 2026-09-14 | 2026-09-14 | 2026-09-25 | 2026-09-30 | Claim file closes | 5 | OK |
| C6 | Second krbtgt reset of this round | 2026-09-25 | 0 | 2026-09-25 | 2026-09-25 | 2026-09-25 | 2026-09-30 | Claim file closes | 5 | OK |
| R1 | Backup unit: ordered by the Manager | 2026-08-31 | 35 | 2026-10-05 | 2026-10-07 | 2026-10-16 | 2026-10-16 | Hall closed for voting from 19 October | 0 | OK |
| R1 | Backup shelf, 35-day lock | 2026-09-15 | 35 | 2026-10-20 | 2026-10-21 | 2026-10-30 | 2026-11-27 | Last counted IT day. At the police station | 28 | OK |
| R2 | Lakebridge watching Hall, fire, water, yard | 2026-09-15 | 21 | 2026-10-06 | 2026-10-06 | 2026-10-09 | 2026-11-27 | Last counted IT day | 49 | OK |
| R2 | Lakebridge watching police and cars, after clearance | 2026-09-15 | 21 | 2026-10-06 | 2026-10-12 | 2026-10-30 | 2026-11-06 | Before the RMS cutover | 7 | OK |
| R5 | New remote access live, VPN portal off | 2026-09-15 | 0 | 2026-09-15 | 2026-09-28 | 2026-10-09 | 2026-10-16 | Hall closed from 19 October | 7 | OK |
| R4 | Keys: Village Hall | 2026-09-15 | 0 | 2026-09-15 | 2026-10-12 | 2026-10-16 | 2026-10-16 | Hall closed from 19 October | 0 | OK |
| R4 | Keys: police, then fire, public works, water | 2026-09-15 | 0 | 2026-09-15 | 2026-10-19 | 2026-10-30 | 2026-11-06 | Before the RMS cutover | 7 | OK |
| R3 | Water plant barrier and HIST-01 rebuild | 2026-09-15 | 21 | 2026-10-06 | 2026-10-19 | 2026-10-21 | 2026-11-27 | Not before 12 October | 37 | OK |
| R6 | Administrator PCs in use (accounts are split by 25 September) | 2026-09-15 | 14 | 2026-09-29 | 2026-09-29 | 2026-11-06 | 2026-11-27 | Last counted IT day | 21 | OK |
| R7 | Logs to storage | 2026-09-15 | 0 | 2026-09-15 | 2026-09-28 | 2026-10-30 | 2026-11-27 | Last counted IT day | 28 | OK |
| R8 | EVID01 moved to Server 2025 | 2026-09-15 | 0 | 2026-09-15 | 2026-10-14 | 2026-10-23 | 2026-11-06 | Before the RMS cutover | 14 | OK |
| R8 | APP02 and PRINT01 moved | 2026-09-15 | 0 | 2026-09-15 | 2026-11-04 | 2026-11-06 | 2026-11-27 | Hall open again 4 November | 21 | OK |
| R8 | GIS01 and FS01 moved | 2026-09-15 | 0 | 2026-09-15 | 2026-11-16 | 2026-11-20 | 2026-11-27 | Server 2016 support ends 12 January 2027 | 7 | OK |
| R8 | Windows 10 PCs at the fire stations replaced | 2026-09-15 | 14 | 2026-09-29 | 2026-10-12 | 2026-11-06 | 2026-11-27 | Last counted IT day | 21 | OK |
| R9 | Incident plan written and practiced | 2026-09-15 | 0 | 2026-09-15 | 2026-10-26 | 2026-11-18 | 2026-11-27 | Last counted IT day | 9 | OK |
| E2 | Evidence to Halvorsen | 2026-11-16 | 0 | 2026-11-16 | 2026-11-16 | 2026-11-27 | 2026-11-30 | Reinsurer deadline | 3 | OK |
|   | Follow-up by CCMRA |   |   |   |   |   |   |   |   |   |
|   | 90 days after acceptance (a Sunday, so we will call Monday 14 December) | 2026-12-13 |   |   |   |   |   |   |   |   |
|   | 180 days after acceptance (a Saturday, so we will call Monday 15 March) | 2027-03-13 |   |   |   |   |   |   |   |   |

**Sheet: What if**

| What if: the choices we looked at |   |   |   |   |   |
|---|---|---|---|---|---|
| Each figure is live. Prices come from Inputs. |   |   |   |   |   |
| 1. Who should watch the computers? | Lakebridge | Sentrel | CivicWatch |   |   |
| First-year one-time cost | 4800 | 0 | 18500 |   |   |
| Cost per year | 32859.6 | 18793.8 | 31200 |   |   |
| Hours a week somebody is watching | 168 | 168 | 45 |   |   |
| Can act on a machine without waiting for the Village | Yes | Yes | No |   |   |
| Different rules for police machines | Yes | No | Not applicable |   |   |
| Can work on police systems | Yes, once cleared | No: staff abroad, no CJIS addendum | MCT staff fingerprinted; addendum to be checked |   |   |
| Meets the reinsurer's condition 2 | Yes | Not for police | No |   |   |
| How many of the five June warnings came in its working hours | 5 | 5 | 0 |   |   |
| 2. The yearly ceiling | Per year | Against ceiling |   |   |   |
| This plan | 37563.6 | 7436.4 |   |   |   |
| This plan plus VMware vSphere 8 | 51963.6 | -6963.6 |   |   |   |
| This plan plus CivicWatch | 68763.6 | -23763.6 |   |   |   |
| This plan plus awareness course and off-site copy | 44302.2 | 697.819 |   |   |   |
| Everything anybody proposed (Lakebridge, not Sentrel) | 122894 | -77894.2 |   |   |   |
| 3. One-time money | One-time | Grant pays | Village pays | Left in contingency | Note |
| This plan: backup unit ordered now by the Manager | 103110 | 83310 | 19800 | 20200 | In and tested before voting |
| Same plan, but the unit waits for the Board | 103110 | 85000 | 18110 | 21890 | Arrives 20 October, after the Hall has closed |
| Cost to the Village of ordering early |   |   | 1690 |   |   |
| This plan plus segmentation this fall | 134450 | 85000 | 49450 | -9450 | Over, and 20 more Village hours than the weeks before voting can take |
| Everything anybody proposed | 186500 | 85000 | 101500 | -61500 | Leaves out claim costs |
| 4. What the reinsurer's conditions are worth | Conditions met | Not met | Difference |   |   |
| Ransomware limit | 1000000 | 100000 | 900000 |   |   |
| Village deductible | 25000 | 100000 | 75000 |   |   |

**Sheet: Backup size**

| How much the locked backup has to hold |   |   |   |   |   |
|---|---|---|---|---|---|
| Built from Fox River's sizing rules. At 14 days it gives their own figure, 23.7 TB, which is the check that the model is right. |   |   |   |   |   |
|   | Their quote | Unit alone, longest that fits | 30 days | Recommended | Your test |
| Lock period, days | 14 | 21 | 30 | 35 | 28 |
| Source data, TB | 13.52 | 13.52 | 13.52 | 13.52 | 13.52 |
| Compression | 2 | 2 | 2 | 2 | 2 |
| Change each night | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| Growth per year | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| Years of growth to allow | 3 | 3 | 3 | 3 | 3 |
| One weekly full, TB | 6.76 | 6.76 | 6.76 | 6.76 | 6.76 |
| One nightly increment, TB | 0.2028 | 0.2028 | 0.2028 | 0.2028 | 0.2028 |
| First day the oldest week can be cleared | 20 | 27 | 36 | 41 | 34 |
| Last day counted before clearing | 19 | 26 | 35 | 40 | 33 |
| Fulls held at the peak | 3 | 4 | 6 | 6 | 5 |
| Increments held at the peak | 17 | 23 | 30 | 35 | 29 |
| Most held at once, TB, today | 23.7276 | 31.7044 | 46.644 | 47.658 | 39.6812 |
| Most held at once, TB, after growth | 29.8899 | 39.9384 | 58.758 | 60.0354 | 49.9869 |
| Space with the unit alone, TB | 36 | 36 | 36 | 36 | 36 |
| Space with unit and shelf, TB | 72 | 72 | 72 | 72 | 72 |
| Fits the unit alone, today? | Yes | Yes | No | No | No |
| Fits unit and shelf, after growth? | Yes | Yes | Yes | Yes | Yes |
| Longer than the 24 days the intruder was inside? | No | No | Yes | Yes | Yes |
| Reaches back past the 28 May mailbox break-in (30 days)? | No | No | No | Yes | No |
| Backups sit in weekly groups: one full and six increments. A group can only be cleared when its last increment is past the lock, so a longer lock holds whole extra weeks. |   |   |   |   |   |
| 30 and 35 days both need six fulls. The extra five days cost about 1 TB, so 35 is the better buy. |   |   |   |   |   |
| How long to bring it all back |   |   |   |   |   |
| Restore time, hours | Line speed, Mbps | Data, TB | Hours at full speed | Target, hours | Meets it? |
| Everything from the on-site unit, site link | 1000 | 6.76 | 15.0222 | 72 | Yes |
| Everything from off-site storage, over the internet | 150 | 6.76 | 100.148 | 72 | No |
| Police servers only, from off-site storage | 150 | 0.945 | 14 | 24 | Yes |
| Targets are from the 2024 continuity plan. Real speeds will be lower. Off-site storage alone cannot meet them. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Change the blue figures and the rest of the workbook follows. |   |   |
| Input | Value | Where it comes from |
| Limits and dates |   |   |
| Grant maximum | 85000 | Form LC-14, section 2 |
| Contingency for one-time costs | 40000 | G. Hussain, 13 August |
| Yearly ceiling, all in | 45000 | G. Hussain, 13 August. Applies from this fiscal year (May to April) |
| Manager can sign up to, per purchase | 20000 | G. Hussain, 13 August. Yearly contracts always go to the Board |
| Adjuster can approve outside labor up to | 15000 | Form LC-14, section 5. Approved in a day |
| Claim file closes | 2026-09-30 | Form LC-14, section 5 |
| Board meeting | 2026-09-14 | Grant orders must be placed after the Board accepts the report |
| Last invoice date for the grant | 2026-12-31 | Form LC-14, section 3 |
| Reinsurer evidence due | 2026-11-30 | Halvorsen Re, 3 August |
| Labor |   |   |
| MCT rate per hour | 185 | MCT proposal and Labor tab |
| MCT most hours per week | 30 | Labor tab note |
| Village IT hours per week, two people together | 22 | T. Kelley, 12 August |
| Counts |   |   |
| PCs and laptops in service | 145 | Asset list. 103 workstations and 42 laptops. Leaves out 7 retired, 4 spare, 3 operator stations |
| Squad car computers | 31 | Asset list |
| Windows servers | 20 | Asset list. 18 virtual and 2 physical. The vCenter appliance does not take the agent |
| Extra administrator PC | 1 | New under R6 |
| Machines to be watched | 197 | Calculated. The 3 plant operator stations cannot take the agent |
| People with accounts | 174 | Asset list, People tab |
| Staff who use remote access | 29 | Asset list, VPN accounts tab |
| Outside people who need remote access | 5 | Assumed: 3 MCT engineers, RMS vendor, auditors |
| VMware cores | 96 | Fox River FR-60431 |
| Prices |   |   |
| Lakebridge, per machine per month | 13.9 | LB-26-3317, good to 9 October |
| Lakebridge minimum machines | 150 | LB-26-3317 |
| Lakebridge onboarding | 4800 | LB-26-3317 |
| Sentrel, per machine per month | 7.95 | Proposal 88124 |
| CivicWatch setup | 18500 | MCT-P-1187 |
| CivicWatch, per month | 2600 | MCT-P-1187, 36-month term |
| Backup unit HR-36 | 19800 | FR-60418, good to 16 October. Three years of support included |
| Backup shelf HX-36 | 9400 | FR-60418 |
| Off-site storage, per TB per month | 9 | FR-60419 |
| Remote access, per person per month | 8 | FR-60422 |
| Water plant barrier | 24600 | Calumet C-2291 rev B, good to 31 October |
| vSphere 8, per core per year | 150 | FR-60431. Three-year term |
| Segmentation equipment | 19500 | MCT-P-1187, option C |
| Security key | 27.5 | Fox River, at 250 or more |
| Windows Server 2025 license | 1150 | Fox River |
| Replacement PC | 1050 | Fox River |
| Log storage per year | 1440 | Microsoft through Fox River |
| Awareness course, per person per year | 24 | Harbor Learning. MCT option B is the same figure |
| Entra ID P2, per person per month | 9 | Fox River |
| Privileged access vault per year | 14200 | Fox River |
| Privileged access vault setup | 6000 | Fox River |
| Outside penetration test | 22000 | Harbor Point |
