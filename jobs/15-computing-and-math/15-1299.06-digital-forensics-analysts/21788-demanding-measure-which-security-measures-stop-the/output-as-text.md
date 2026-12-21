# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Larchmont\_memo\_to\_Karen\_Choi.docx

[Open the file](output/Larchmont_memo_to_Karen_Choi.docx) · Word document, 40 KB

**Memo**

**To:** Karen Choi, CFO, Larchmont Provision Company  
**From:** DFIR Desk, Lynnhaven Business Security  
**Cc:** Adaeze Hall, Director of IT Infrastructure  
**Date:** May 20, 2026  
**Subject:** Summer security plan, for your decision on Friday, May 22

##### What we ask you to approve

**Please approve five projects for \$117,349 of the \$185,000.** They cut your yearly exposure, on Granby's figures, from **\$3,641,000 to \$207,000**. All five can finish before the September freeze. Please keep the rest for the fall, as explained below.

**One thing cannot wait for Friday.** A phone the February intruders registered is still approved to sign in as one of your Suffolk staff, account LPC02947. Our own clean-up in February missed it. We cannot tell from the files whether they have used it. Its logs need to be saved and the account locked today. The intruders also still hold passwords copied in February. The fixes need no purchase; the workbook lists them under "Fix now".

##### What worked in February

None of your sixteen measures stopped the intruders. Keoni prevented a second wave by pulling the cables. Three measures raised a warning, six were in the way and missed it, three were not switched on where it mattered, and four were never tested. Three points differ from what you have been told:

- **The warnings were there, and nobody read them.** Two of your staff reported the false message almost seven hours before a colleague opened it. Our own monitoring service then held three alerts unopened from Saturday evening until Sunday morning.

- **The sign-in fix made since does not work against this trick.** In April we got past it on the first try.

- **The cloud backup that saved you was never attacked.** As it is set today, an intruder with administrator rights could delete it. That is why the exposure below uses Granby's higher loss figures.

##### If they came back tonight

Six of Granby's seven scenarios would run to the end. A real alert raised at night or on a weekend now takes up to about 39 hours to contain in four cases out of five. The slowest scenario takes about six hours.

| **Granby scenario**   | **Tonight**        | **Exposure per year** | **After the plan**        | **Exposure per year** | **What stops it** |
|-----------------------|--------------------|-----------------------|---------------------------|-----------------------|-------------------|
| A. February again     | Not stopped        | \$1,264,000           | Stopped at encryption     | \$0                   | Projects 2 and 4  |
| B. Payment run        | Not stopped        | \$256,000             | Stopped at sign-in        | \$0                   | Project 3         |
| C. Contractor login   | Not stopped        | \$290,000             | Stopped at sign-in        | \$0                   | Project 5         |
| D. VPN flaw           | Not stopped        | \$760,000             | Stopped at encryption     | \$0                   | Projects 2 and 4  |
| E. Help desk call     | Not stopped        | \$864,000             | Stopped at the phone call | \$0                   | Project 1         |
| F. Records theft      | Not stopped        | \$207,000             | **Not stopped**           | \$207,000             | Fall work         |
| G. Old mail protocols | Stopped at sign-in | \$0                   | Stopped at sign-in        | \$0                   | Already in place  |
| **Total**             | **6 of 7 open**    | **\$3,641,000**       | **1 of 7 open**           | **\$207,000**         |                   |

##### The summer plan, in order

|     | **Project**                                     | **Size, and what we changed**                                                                                                                                                       | **Done by** | **Cost**      | **Keoni**    | **Kayla** |
|-----|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|---------------|--------------|-----------|
| 1   | Help desk identity checks (P15)                 | The desk calls back and asks the manager before any reset. We added Harborline, which answers nights and weekends.                                                                  | Jul 24      | \$11,000      | 0 h          | 40 h      |
| 2   | Virtual hosts off the directory (P10)           | As proposed. The machines that run your warehouse servers get their own locked sign-in. This closes February's route.                                                               | Aug 7       | \$14,500      | 64 h         | 8 h       |
| 3   | Security keys (P02)                             | Physical keys that a false page cannot use, for 72 people: everyone who can change vendor bank details or release payments, and all administrators. The proposal missed 26 of them. | Aug 14      | \$8,064       | 0 h          | 36 h      |
| 4   | Security sensor set to block, all servers (P06) | 96 servers, where the proposal had 71. The rest have no working sensor or run the warehouse system.                                                                                 | Sep 11      | \$50,185      | 140.75 h     | 0 h       |
| 5   | Contractor access gateway (P16)                 | As proposed. Contractors need a second proof of identity, and the old sign-in page is switched off.                                                                                 | Sep 25      | \$33,600      | 40 h         | 16 h      |
|     | **Total**                                       | **Of \$185,000, 264 h and 176 h available**                                                                                                                                         |             | **\$117,349** | **244.75 h** | **100 h** |

**The risk is Keoni's time.** He has 19 spare hours all summer, and the warehouse system can be done only on the nights of July 19 and August 16. If either night fails, scenarios A and D stay open at renewal. We would then swap project 5 for backup hardening (P11, \$18,200), which limits the loss. That leaves \$1,673,000 open instead of \$2,231,000.

##### What we advise against this summer

**Our own 24x7 service (\$96,000).** You should know we sell it. It would probably have caught February, and it is the only way to close F by September. But adding it to this plan goes \$28,349 over your limit and 11 hours over Keoni's. Putting it in place of something else leaves more open. The 24 minutes we quoted includes false alarms; on Granby's measure it is 71.

**The rest.** Six proposals close none of the seven, because each leaves another way in: staff passkeys (P01), the managed device rule (P03), segmentation (P09), the mail filter (P13), training (P14) and the password vault (P17). Risk-based sign-in (P04) needs a license you do not own. Replacing the VPN (P12, \$118,000) would close one scenario, and only together with project 5. A stolen sign-in would still open it.

##### What stays open, and how to close it

**Scenario F, theft of driver and HR records, stays open at \$207,000 a year.** Finishing two jobs closes it: unique server passwords (P07, no cost) and the service account clean-up (P08, \$4,200). They need 140 hours from Keoni, about six working weeks at this summer's pace, and 40 from Kayla. They will not fit before September 30, so F will count against you at this renewal. We suggest both this fall, with backup hardening (P11, \$18,200, 36 hours). The year's total would be **\$139,749**, within what the board approved.

##### What we need from you

- **Today:** back Adaeze in having LPC02947 locked and its logs saved.

- **By Friday, May 22:** approve \$117,349, and agree to hold \$22,400 for the fall work.

- **Before July 1:** decide which of the nine people who can both change bank details and release payments should keep both rights.

Based on your files and settings as of May 8; we ran no new tests. The working is in the attached workbook.

## Larchmont\_security\_review\_workbook.xlsx

[Open the file](output/Larchmont_security_review_workbook.xlsx) · Excel workbook, 88 KB

**Sheet: Read me**

| Larchmont Provision Company: what worked, where you stand, what to do this summer |   |   |
|---|---|---|
| Working behind the memo to Karen Choi. Settings as read on May 8, 2026. Times are Eastern. Scoring rules: Granby Mutual, April 27, 2026. |   |   |
| The answers |   |   |
| Question | Number | What it means |
| 1. Measures that stopped a step in February | 0 | None of sixteen. 3 saw something, 6 missed it, 3 were not in force, 4 were not in the path. |
| 2. Scenarios open tonight | 6 open | Only G, old mail protocols, is closed. |
| Exposure tonight, per year | 3641000 | Likelihood times loss, all open scenarios. |
| 3. Cost of the plan | 117349 | P15, P10, P02, P06, P16, in that finishing order. Of \$185,000 approved. |
| Keoni's hours | 244.75 | Of 264 available. 19.25 spare. |
| Kayla's hours | 100 | Of 176 available. 76 spare. |
| Exposure afterward, per year | 207000 | F, records theft, is the only one left open. |
| To close F after September | 4200 | P07 and P08, with 140 hours from Keoni and 40 from Kayla. |
| Before anything else: the February actor's phone is still approved to sign in as LPC02947. See Fix now, item 1. |   |   |
| Where to look |   |   |
| Sheet |   | What is in it |
| 1 February |   | Sixteen measures, one word each, with the evidence |
| 2 Tonight |   | Seven scenarios, step by step, as set on May 8 |
| 2a Exposure |   | Dollars per year, tonight and after |
| 2b Response time |   | 105 real alerts behind the 80th percentile |
| 3 Proposals |   | A verdict on all seventeen |
| 3a Size and cost |   | How each project's cost and hours build up |
| 3b Weekly plan |   | Week by week for Keoni and Kayla, with fallback |
| 3c Packages |   | The plan against alternatives; try your own |
| 3d After the plan |   | The same seven scenarios once the work is done |
| Fix now |   | Nine things to do before July, starting today |
| List servers |   | 110 servers: what each needs, cost, hours, week |
| List keys |   | 72 people who get keys |
| List service accounts |   | 28 accounts and the order to reset them |
| Assumptions |   | What we assumed and could not check |
| Checks |   |   |
| Check | Result | How |
| Server list matches size sheet, cost | OK | 96 servers added up one by one |
| Server list matches size sheet, hours | OK |   |
| Plan fits money and hours | OK |   |
| Packages sheet agrees with exposure sheet | OK | Two separate routes to the same figure |
| No week over its hours | OK |   |

**Sheet: Fix now**

| Fix this week. Do not wait for May 22 or July 1 |   |   |   |   |
|---|---|---|---|---|
| These are leftovers from February and settings that cost nothing to buy. They are not in the score and not in the summer hours. Keoni and Kayla should say what each one will take. |   |   |   |   |
| # | What to do | Why | Evidence | Who |
| 1 | LPC02947: save the logs first, then remove the "iPhone 13" Authenticator, end all sessions and reset the password. Check the other two methods with him in person. Review his VPN, mail and file activity since February 13. | The actor's phone is still approved to sign in as this person. It was added on Friday February 13 at 23:26, from the address the actor used for the VPN the next day. The account has VPN access and its password has not changed since November. He can walk in tonight without a new lure. Our February … | File 05: registered 2026-02-14T04:26:38Z from 198.51.100.214. Report sections 5 and 6. File 04: password last set 2025-11-03. Microsoft keeps sign-in logs for 30 days, so evidence is lost daily. We cannot tell from these files whether he has used it. | Kayla, with our DFIR desk |
| 2 | Reset the krbtgt account a second time. | He took its key (version 7) in February. Windows accepts the current and the previous key. One reset made version 8, so version 7 still lets him forge a ticket as anyone. | Report s.3, Sat 22:27, and s.7. Settings rows 43, 44: version 8, one reset on February 17. | Keoni |
| 3 | Reset SVC-BKUP and SVC-WMSINT, then SVC-SCANMGR and SVC-VPNLDAP. Take SVC-VPNLDAP out of SG-ServerAdmins. Plan the remaining service accounts, then staff. | He has every password hash from February 14. The first two are Domain Admins with passwords from 2019 and 2017. 27 of 28 service accounts and 1,100 of 1,640 staff have not changed theirs since. | File 04, password\_last\_set\_et. Service account list. Test the WMS and backup jobs after each reset. | Keoni |
| 4 | Change the shared local administrator password on the 41 servers outside LAPS. | He read it on February 14 at 18:55. The script was deleted, but the change log shows no new password. | Report s.3; V27 to V30; change EMG-26-0011. | Keoni |
| 5 | Tell Harborline not to reset any ADM account or issue access passes. Route those to Keoni or Kayla. | Until P15 is live, one convincing phone call gives a stranger administrator rights. | File 12; settings row 9. | Kayla |
| 6 | Turn on the CrestPoint policy-change alert. Give the console role to a cloud-only group of the ADM accounts instead of SG-ServerAdmins. | Anyone who controls your directory can add himself to that group, open the console and switch Prevent off. P06 depends on this being shut. | V52; settings rows 32, 34. | Keoni |
| 7 | Stop the backup key from lifting the lock on the cloud copy (deny s3:BypassGovernanceRetention and policy changes). Ask the backup maker first. | As set, the key on SUF-BK01 can delete the copy that saved you. This is a stopgap. We have not counted it, because it is untested. | Settings rows 59, 61, 62. | Keoni |
| 8 | Name someone to read the phishing queue every working hour, and pull reported messages from all mailboxes. | In February the first report came almost seven hours before the click. | Report s.3; HD-88213. | Kayla |
| 9 | Split the two ERP roles held by the same nine people. | One stolen session would be enough for scenario B. | Keys list, column G. | Karen, with Kayla |

**Sheet: 1 February**

| Question 1. What each measure did in February |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One word each, using Granby rule 2. "Report" is the incident reconstruction LPC-2026-014. Nothing scored "Stopped": no measure ended any step. The cables Keoni pulled at 06:52 on Sunday did. |   |   |   |   |   |   |   |
| ID | Measure | Your own view | Our word | What it did in February | How we know | As set on May 8, 2026 | Where the word could be argued |
| M01 | Mail filtering | Failed. Lure got through. | Missed | The message came from the real mailbox of a supplier that had itself been broken into. The filter judged it clean and delivered it to all 11 people. | Report s.3, Fri 09:12, mail trace: "verdict: clean". | On. Same weakness: a lure from a real partner mailbox reached 6 of 6 test inboxes (V77); one from a look-alike domain reached 4 of 6 (V76). |   |
| M02 | MFA by Authenticator push | Failed. Fixed since with number matching. | Missed | She approved a genuine prompt. The false page passed it to Microsoft and kept the signed-in session. The VPN then let that session in without asking again. | Report s.3, Fri 16:38 and 16:52, Sat 18:20; s.4 "Sign-in". | On, with number matching. This does not fix February: the April test captured a session at the first try with number matching on (V01). Text codes failed the same way (V02). |   |
| M03 | Old mail protocols blocked | Worked | Not in the path | Nothing. The actor never tried an old protocol. | Report s.4 "Sign-in": no attempts seen from any address in section 5. | On and working. All five April tests were blocked (V07 to V11). It closes scenario G. |   |
| M04 | Managed device needed to sign in | Not sure why this did not help | Not in force | It was only reporting. It noted that the actor's computer failed the check, then let him in. | Report s.3, Fri 16:52: CA004 result "Report-only: failure", access granted. | Still report-only (file 03, CA004: enabledForReportingButNotEnforced). It also leaves out phones and the 849 enabled accounts in the handheld group. |   |
| M05 | CrestPoint sensor on PCs and laptops | Worked. It alerted. | Saw | Raised a High alert five minutes after passwords were read on NFK-WS-0412. The policy was Detect, so it did not block. | Report s.3, Sat 19:34 and 19:39. | Better. All 1,013 PCs are in Prevent since March 2. Password theft was blocked on all five PCs tested (V12 to V16). |   |
| M06 | CrestPoint sensor on servers | Worked. It alerted. | Saw | Raised a Medium alert at 20:19 and a Critical at 22:31 when the password database was copied. The policy was Detect, so both steps finished. It does not run on virtual hosts, where the encryption happened, and raised nothing there. | Report s.3, Sat 20:19 and 22:31; s.4 "Virtual hosts". | Little changed. Of 110 active Windows servers: 14 in Prevent, 79 in Detect, 11 with no sensor, 6 with a sensor that went silent between November and February 3. The console shows none of those 17. |   |
| M07 | Rule against reading passwords from memory | Not sure | Not in force | It was set to audit (value 2). It wrote a log entry while the passwords were read. No alert came from it. | Report s.3, Sat 19:34, event 1122; change CHG-25-0530. | Blocks on PCs since March 3. Still audit only on servers. |   |
| M08 | Unique local administrator passwords (LAPS) | Partly worked | Not in force | It was a 240-PC pilot in Chesapeake and Richmond. NFK-WS-0412 was not in it and still had the shared password. | Report s.3, Sat 19:21; change CHG-25-0713. | All PCs done. 41 active servers still share one password, and the actor read that password on February 14. The change log shows no reset of it. |   |
| M09 | Lynnhaven managed detection and response | Slow | Missed | Three alerts reached our queue on Saturday at 19:39, 20:19 and 22:31. Nobody opened them until Sunday 08:47, after you had called us. Encryption began at 00:32. This is our own service and it failed you that night. | Report s.3, Sun 08:40 and 08:47; alerts MDR-44954, 44963, 44967 in file 07. | Core service, unchanged. Out of hours, 80% of real High and Critical alerts are contained within about 39 hours. Only 1 of 60 was contained inside two hours. | The sensor did raise alerts, so "Saw" is arguable. We credit those to M05 and M06. The service itself told nobody. |
| M10 | Network zones and firewall rules | Worked. Branches were untouched. | Missed | Rule 41 allowed the actor from the staff VPN to 14 servers. The zones were in his way and let him by. | Report s.3, Sat 18:31. Section 4: no traffic to any branch was logged, allowed or denied. He never tried the branches, so they prove nothing. | Rule 41 is unchanged. Test V62 walked through it. |   |
| M11 | Patching, including the VPN firewall | Worked. We were up to date. | Not in the path | Nothing. The VPN was current, and he signed in rather than using a flaw. | Report s.3, Sat 18:20. | Firmware 7.4.11, installed April 14. Patching cannot help with scenario D, where no patch exists yet. |   |
| M12 | Local backup repository | Failed. Restore points were deleted. | Missed | He deleted the Suffolk restore points 44 minutes before encryption. Nothing was raised. | Report s.3, Sat 23:48, backup log. | Rebuilt the same way: Windows volume, joined to the domain. Test V60 deleted a restore point as domain admin. |   |
| M13 | Immutable cloud backup copy | Worked. This is what saved us. | Not in the path | Your recovery came from it, but it was never tested. The actor did not go near it. | Report s.4 "Backup": no request of any kind from the actor. | It can be deleted. The lock is in GOVERNANCE mode, and the key stored on SUF-BK01 allows every action (s3:\*), including lifting the lock. We did not test this (V61 not run). We read it from the settings. | You could fairly say it saved the recovery. The scoring asks whether it withstood the actor, and it was not asked to. |
| M14 | Staff training and Report button | Failed. She clicked. | Saw | Two people used the Report button at 09:41 and 10:05. The ticket was opened the next Monday at 08:22. The first report came almost seven hours before she opened the link. | Report s.3, Fri 09:41, 10:05, 16:38; Mon 08:22. Ticket HD-88213. | Staff did their part. The change log shows no change in who watches the phishing queue. |   |
| M15 | DNS filtering | Failed. Bad site was not blocked. | Not in the path | Nothing. She used her own phone on mobile data, which the filter does not cover. | Report s.3, Fri 16:38. Section 4: no connection from an office or warehouse network to the false page. | Works on your networks (V78). Phones are not covered (V79). | "Not in force" if you count her phone as the machine concerned. Either way it says nothing about the filter. |
| M16 | Separate administrator accounts | Worked. No ADM account was phished. | Missed | ADM-07 had been used on an ordinary PC that week. Its password hash was read from that PC's memory and used to open vCenter at 23:05. | Report s.3, Sat 19:34 and 23:05. | 19 accounts, passwords reset February 17. The register shows no rule keeping them off ordinary PCs. |   |
| Count |   |   |   |   |   |   |   |
|   | Stopped |   | 0 |   |   |   |   |
|   | Saw |   | 3 |   |   |   |   |
|   | Missed |   | 6 |   |   |   |   |
|   | Not in force |   | 3 |   |   |   |   |
|   | Not in the path |   | 4 |   |   |   |   |
|   | Total |   | 16 |   |   |   |   |

**Sheet: 2 Tonight**

| Question 2. If the same people came back tonight |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step of each scenario against the settings of May 8. A scenario is closed if one step is stopped on every account, machine and route, or caught in time (rules 3 to 5). |   |   |   |   |   |   |   |   |   |   |   |
| Alert delay is the slowest of the relevant April tests. Only High and Critical alerts count. The 24x7 columns show what our own round-the-clock service would change by itself. |   |   |   |   |   |   |   |   |   |   |   |
| Tonight A, F: 24x7 would catch A at the password database step, but this actor already took that database in February and may not need to repeat the step (see Fix now, items 2 and 3). |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | T+ (min) | What the actor does | How it is set on May 8 | Stopped on every route? | Alert after (min) | Alert at T+ | Contained at T+ (Core) | Caught before loss? | Contained at T+ (if 24x7) | Caught if 24x7? | Evidence |
| A | before | Captures a signed-in session | Push with number matching, text codes and app codes are all open. None resist a false page. For this actor the step is already done: his phone is still registered on LPC02947. | No | - | - | - | No | - | No | V01, V02; file 05, LPC02947 |
| A | 0 | Signs in to the staff VPN | The VPN accepts the Microsoft 365 session. CA004 only reports. | No | - | - | - | No | - | No | V05; file 03, CA004 |
| A | 74 | Gains administrator rights on servers | All three ways are open: 41 servers share one password, 23 service accounts give crackable tickets, and 96 servers do not block password reading. The last way would alert; the first raises nothing, so no alert is credited. | No | - | - | - | No | - | No | V17 to V20, V24, V27 to V30; server and service account lists |
| A | 247 | Copies the domain password database | All domain controllers are in Detect. It alerts but completes. | No | 4 | 251 | 2581.8 | No | 322.1 | Yes | V38 to V40 |
| A | 285 | Opens virtual host management | Any ESX Admins or Domain Admins member can sign in from the VPN. Nothing is recorded by a tool we watch. | No | - | - | - | No | - | No | V53, V54, V56; rules 41, 44 |
| A | 372 | LOSS. Encrypts warehouse servers | Open from the virtual hosts, and open by Group Policy on every Windows server not in Prevent. The cloud copy can be deleted with the key on SUF-BK01. | No | 3 | 375 | 2705.8 | No | 446.1 | No | V35 to V37, V55, V60; settings rows 58 to 62 |
| B | before | Captures two signed-in sessions | As for A. 37 people can change vendor bank details, 25 can release ACH payments, 9 can do both. | No | - | - | - | No | - | No | V01, V02; file 04 |
| B | 0 | Opens the ERP, changes 9 vendors' bank details | The ERP accepts the session. The 12-hour session rule (CA010) does not help within 40 minutes. | No | - | - | - | No | - | No | V04; file 03, CA010 |
| B | 35 | Opens the ERP, releases the batch | Same. | No | - | - | - | No | - | No | V04 |
| B | 40 | LOSS. ACH file goes to the bank | No control after the release. | No | - | - | - | No | - | No | File 11 |
| C | 0 | Signs in to the contractor portal | Six local accounts, password only, reachable from anywhere. | No | - | - | - | No | - | No | V63; settings rows 23 to 25 |
| C | 12 | Opens the refrigeration controllers | Rule 47 allows it. Panels use a shared operator code. | No | - | - | - | No | - | No | V63; rule 47; settings row 69 |
| C | 30 | Turns off alarms, raises set points | Nothing we monitor covers the panels. | No | - | - | - | No | - | No | Files 06, 08 |
| C | 260 | LOSS. Product above safe temperature |   | No | - | - | - | No | - | No | File 11 |
| D | 0 | Takes over the firewall | Both portals face the internet at the same address. No patch exists on the day. | No | - | - | - | No | - | No | Settings rows 24, 25 |
| D | 11 | Reads the bind account, moves to servers | SVC-VPNLDAP is a server administrator (SG-ServerAdmins). Rule 52 lets the firewall reach every server. | No | - | - | - | No | - | No | File 04, SVC-VPNLDAP; rule 52 |
| D | 24 | Gains administrator rights, reads memory | He already has the rights from the bind account. Memory reading alerts but completes on servers in Detect. | No | 5 | 29 | 2359.8 | No | 100.1 | No | V17 to V20 |
| D | 41 | Copies the domain password database | As for A. | No | 4 | 45 | 2375.8 | No | 116.1 | No | V38 to V40 |
| D | 55 | Opens virtual host management | As for A. | No | - | - | - | No | - | No | V53, V56 |
| D | 69 | LOSS. Encrypts warehouse servers | As for A. The cloud copy can be deleted. | No | 3 | 72 | 2402.8 | No | 143.1 | No | V35 to V37, V55 |
| E | 0 | Calls the help desk as an administrator | It is Saturday evening, so Harborline Answering picks up. They hold the Service Desk role, can reset passwords and issue access passes, and have no identity check. | No | - | - | - | No | - | No | File 12, Kayla May 8; settings row 9 |
| E | 25 | Signs in to VPN and cloud consoles | The new method is genuine, so every sign-in rule passes. | No | - | - | - | No | - | No | File 03, CA002, CA009 |
| E | 50 | Moves servers to a weaker sensor policy | The sensor console trusts the same sign-in. It writes an audit entry, with no alert. | No | - | - | - | No | - | No | V52; settings rows 32, 34 |
| E | 70 | Uses the administrator's own rights | Valid rights on servers and virtual hosts. | No | - | - | - | No | - | No | V53, V56 |
| E | 95 | LOSS. Encrypts warehouse servers | As for A, with Prevent switched off first. The cloud copy can be deleted. | No | 3 | 98 | 2428.8 | No | 169.1 | No | V35 to V37, V55 |
| F | before | Captures a signed-in session | As for A. | No | - | - | - | No | - | No | V01, V02 |
| F | 0 | Signs in to the staff VPN | As for A. | No | - | - | - | No | - | No | V05 |
| F | 95 | Gains administrator rights, signs in to the records server | All three ways are open, as for A. | No | - | - | - | No | - | No | As for A |
| F | 110 | Starts a cloud-sync tool on that server | The records are on SUF-FS01, which has no sensor. The April tests ran on NFK-FS02 and RIC-LBL02, so their 11-minute alert does not apply here. | No | - | - | - | No | - | No | File 06, SUF-FS01; V57 to V59 |
| F | 300 | LOSS. 240 GB has left |   | No | - | - | - | No | - | No | File 11 |
| G | 0 | Guesses weak passwords | Possible. A correct guess is not stopped here. | No | - | - | - | No | - | No | V07 to V11 |
| G | 180 | Signs in by an old protocol | CA001 refuses IMAP, POP and basic ActiveSync for every account with a mailbox. The only two accounts left out are the emergency accounts, which have no licence and so no mailbox. | Yes | - | - | - | No | - | No | V07 to V11; file 03, CA001; file 04, EMERG-01, EMERG-02 |
| G | 240 | LOSS. Mailboxes copied | Not reached. | Yes | - | - | - | No | - | No |   |

**Sheet: 2a Exposure**

| What it costs per year, tonight and after the plan |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yearly exposure = likelihood x loss (rule 7). Yellow cells are Granby's agreed figures. Status is read from the step sheets: closed if any step shows Yes. |   |   |   |   |   |   |   |   |   |   |   |
| The higher loss applies where the actor could also destroy the cloud copy. In A, D and E he holds rights that reach SUF-BK01, where the key that can lift the lock is stored. |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | Yearly likelihood | Loss, copy survives | Loss, no copy survives | Could the copy be destroyed? | Tonight | Loss that applies | Exposure tonight | After the plan | Exposure after | Reduction | Where it is stopped, or why it is not |
| A February again | 0.16 | 4600000 | 7900000 | Yes | Open | 7900000 | 1264000 | Closed | 0 | 1264000 | Tonight: nowhere. After: at encryption, on both the virtual hosts (P10) and Windows (P06). |
| B Payment run | 0.32 | 800000 | 800000 | No copy involved | Open | 800000 | 256000 | Closed | 0 | 256000 | Tonight: nowhere. After: at the false sign-in page (P02, resized). |
| C Contractor login | 0.1 | 2900000 | 2900000 | No copy involved | Open | 2900000 | 290000 | Closed | 0 | 290000 | Tonight: nowhere. After: at the contractor sign-in (P16). |
| D VPN flaw | 0.1 | 4400000 | 7600000 | Yes | Open | 7600000 | 760000 | Closed | 0 | 760000 | Tonight: nowhere. After: at encryption, as for A. |
| E Help desk call | 0.12 | 4100000 | 7200000 | Yes | Open | 7200000 | 864000 | Closed | 0 | 864000 | Tonight: nowhere. After: at the phone call (P15, both desks). |
| F Records theft | 0.18 | 1150000 | 1150000 | No copy involved | Open | 1150000 | 207000 | Open | 207000 | 0 | Tonight: nowhere. After: still nowhere. P07 and P08 would stop it, after P06. |
| G Old mail protocols | 0.35 | 300000 | 300000 | No copy involved | Closed | 300000 | 0 | Closed | 0 | 0 | Closed already at the old-protocol sign-in (CA001). |
| Total |   |   |   |   | 6 open |   | 3641000 | 1 open | 207000 | 3434000 |   |
| If the cloud copy could not be destroyed |   |   |   |   |   |   |   |   |   |   |   |
| Exposure tonight with the lower loss for A, D and E |   |   |   |   |   |   | 2421000 |   |   | 1220000 | What the weak lock on the cloud copy adds to your exposure tonight (column K). P11 would remove it; after the plan it no longer affects the score. |

**Sheet: 2b Response time**

| How fast alerts are contained out of hours |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Granby rule 5: 80th percentile, created to contained, real High and Critical alerts, out of hours, February 1 to April 30, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Source: file 07. Times there are UTC; converted to Eastern (clocks changed March 8). "Real" means disposition True positive. Our own authorised tests are left out. |   |   |   |   |   |   |   |   |   |   |   |   |
| Alert | Created (ET) | Contained (ET) | Severity | Rule | Machine | Site | Service | Reference | Minutes | Result | Core | 24x7 trial |
| MDR-47035 | 2026-04-02 05:25 | 2026-04-02 06:04 | High | Mass file copy to cloud storage | NFK-WS-0506 | Norfolk HQ | 24x7 trial |   | 38.4 | Alerts counted | 60 | 45 |
| MDR-47056 | 2026-04-03 00:08 | 2026-04-03 00:38 | High | LSASS access by unusual process | SUF-WS-0195 | Suffolk DC | 24x7 trial |   | 30.3 | 80th percentile, minutes | 2330.8 | 71.1 |
| MDR-47073 | 2026-04-03 07:35 | 2026-04-03 08:18 | High | Suspicious remote service | NFK-WS-0488 | Norfolk HQ | 24x7 trial |   | 43.8 | 80th percentile, hours | 38.8467 | 1.185 |
| MDR-47144 | 2026-04-04 19:52 | 2026-04-04 20:16 | High | Mass file copy to cloud storage | NFK-WS-0390 | Norfolk HQ | 24x7 trial |   | 23.1 | Average, minutes | 1193.07 | 57.6356 |
| MDR-47185 | 2026-04-05 04:04 | 2026-04-05 05:01 | High | Mass file copy to cloud storage | NFK-EDI02 | Norfolk HQ | 24x7 trial |   | 57.1 | Contained within 2 hours | 1 | 43 |
| MDR-47214 | 2026-04-05 13:16 | 2026-04-05 14:17 | Critical | Known tool: credential theft | SUF-WS-0259 | Suffolk DC | 24x7 trial |   | 60.3 |   |   |   |
| MDR-47221 | 2026-04-05 16:43 | 2026-04-05 17:25 | High | Suspicious remote service | NFK-WS-0422 | Norfolk HQ | 24x7 trial |   | 41.5 | Why the proposal says 24 minutes |   |   |
| MDR-47226 | 2026-04-05 22:29 | 2026-04-05 23:28 | High | Suspicious remote service | SUF-LT-0106 | Suffolk DC | 24x7 trial |   | 58.8 | All 312 trial alerts | Alerts | Average min |
| MDR-47308 | 2026-04-07 01:44 | 2026-04-07 02:55 | High | Disabled security tool attempt | NFK-LT-0547 | Norfolk HQ | 24x7 trial |   | 71.3 | Closed by machine, nobody involved | 123 | 1.43 |
| MDR-47404 | 2026-04-07 21:56 | 2026-04-07 23:14 | High | Malicious download executed | NFK-LT-0540 | Norfolk HQ | 24x7 trial |   | 78.6 | Duplicate, false or benign | 64 | 33.35 |
| MDR-47508 | 2026-04-09 04:39 | 2026-04-09 06:03 | High | Reverse shell pattern | SUF-VOC01 | Suffolk DC | 24x7 trial |   | 84.2 | Our own tests, expected by the analysts | 35 | 9.23 |
| MDR-47510 | 2026-04-09 05:17 | 2026-04-09 06:28 | High | Malicious download executed | NFK-LT-0396 | Norfolk HQ | 24x7 trial |   | 71.1 | Real, any severity, any hour | 90 | 53.67 |
| MDR-47626 | 2026-04-11 03:52 | 2026-04-11 04:44 | Critical | Ransomware behaviour | NFK-WS-0500 | Norfolk HQ | 24x7 trial |   | 52.2 | All, as quoted in P05 | 312 | 23.9219 |
| MDR-47676 | 2026-04-12 02:09 | 2026-04-12 02:51 | High | Mass file copy to cloud storage | SUF-LT-0164 | Suffolk DC | 24x7 trial |   | 42.3 |   |   |   |
| MDR-47688 | 2026-04-12 04:47 | 2026-04-12 05:09 | Critical | Known tool: credential theft | SUF-LT-0204 | Suffolk DC | 24x7 trial |   | 21.7 | Closing false alarms in a minute says nothing about stopping an intruder. On the measure Granby uses, 24x7 takes about 71 minutes, not 24. The trial covered Norfolk and Suffolk only. 24x7 is our own product, so please weigh our figures with that in mind. |   |   |
| MDR-47735 | 2026-04-12 14:31 | 2026-04-12 15:11 | High | Reverse shell pattern | SUF-WS-0210 | Suffolk DC | 24x7 trial |   | 40.1 |   |   |   |
| MDR-47769 | 2026-04-13 04:13 | 2026-04-13 05:04 | High | Mass file copy to cloud storage | SUF-LT-0114 | Suffolk DC | 24x7 trial |   | 51 |   |   |   |
| MDR-47772 | 2026-04-13 04:42 | 2026-04-13 06:13 | High | Disabled security tool attempt | NFK-LT-0472 | Norfolk HQ | 24x7 trial |   | 91.5 |   |   |   |
| MDR-47796 | 2026-04-13 18:32 | 2026-04-13 19:34 | High | Malicious download executed | NFK-WS-0570 | Norfolk HQ | 24x7 trial |   | 61.9 |   |   |   |
| MDR-47827 | 2026-04-14 07:35 | 2026-04-14 08:12 | Critical | Ransomware behaviour | SUF-LT-0123 | Suffolk DC | 24x7 trial |   | 37.2 |   |   |   |
| MDR-47946 | 2026-04-15 19:03 | 2026-04-15 19:48 | High | LSASS access by unusual process | NFK-FAX01 | Norfolk HQ | 24x7 trial |   | 45.2 |   |   |   |
| MDR-48114 | 2026-04-16 19:09 | 2026-04-16 19:35 | High | Reverse shell pattern | SUF-LT-0292 | Suffolk DC | 24x7 trial |   | 25.9 |   |   |   |
| MDR-48136 | 2026-04-16 23:42 | 2026-04-17 00:53 | High | Malicious download executed | NFK-LT-0525 | Norfolk HQ | 24x7 trial |   | 70.8 |   |   |   |
| MDR-48153 | 2026-04-17 07:43 | 2026-04-17 08:19 | High | Reverse shell pattern | NFK-SQL03 | Norfolk HQ | 24x7 trial |   | 35.9 |   |   |   |
| MDR-48298 | 2026-04-18 12:07 | 2026-04-18 12:40 | High | Malicious download executed | NFK-LNX02 | Norfolk HQ | 24x7 trial |   | 33 |   |   |   |
| MDR-48360 | 2026-04-19 10:38 | 2026-04-19 12:56 | High | Reverse shell pattern | SUF-WS-0135 | Suffolk DC | 24x7 trial |   | 137.9 |   |   |   |
| MDR-48463 | 2026-04-20 20:44 | 2026-04-20 21:18 | Critical | Ransomware behaviour | SUF-LT-0133 | Suffolk DC | 24x7 trial |   | 34.7 |   |   |   |
| MDR-48536 | 2026-04-21 19:16 | 2026-04-21 20:04 | Critical | Ransomware behaviour | NFK-LT-0405 | Norfolk HQ | 24x7 trial |   | 48.1 |   |   |   |
| MDR-48562 | 2026-04-21 23:22 | 2026-04-22 00:29 | High | Suspicious remote service | SUF-LT-0216 | Suffolk DC | 24x7 trial |   | 67.4 |   |   |   |
| MDR-48596 | 2026-04-22 06:34 | 2026-04-22 07:03 | High | Suspicious remote service | SUF-LT-0284 | Suffolk DC | 24x7 trial |   | 28.8 |   |   |   |
| MDR-48610 | 2026-04-22 07:26 | 2026-04-22 08:21 | High | Malicious download executed | NFK-LT-0490 | Norfolk HQ | 24x7 trial |   | 55.4 |   |   |   |
| MDR-48719 | 2026-04-23 20:03 | 2026-04-23 21:06 | High | LSASS access by unusual process | SUF-LT-0304 | Suffolk DC | 24x7 trial |   | 63.6 |   |   |   |
| MDR-48779 | 2026-04-24 22:08 | 2026-04-24 23:17 | High | Reverse shell pattern | NFK-WS-0515 | Norfolk HQ | 24x7 trial |   | 69.3 |   |   |   |
| MDR-48784 | 2026-04-24 22:51 | 2026-04-24 23:23 | High | Reverse shell pattern | NFK-WS-0497 | Norfolk HQ | 24x7 trial |   | 31.6 |   |   |   |
| MDR-48835 | 2026-04-26 00:12 | 2026-04-26 00:30 | High | Mass file copy to cloud storage | NFK-WS-0566 | Norfolk HQ | 24x7 trial |   | 18.4 |   |   |   |
| MDR-48849 | 2026-04-26 03:56 | 2026-04-26 04:43 | High | Suspicious remote service | NFK-WS-0553 | Norfolk HQ | 24x7 trial |   | 46.7 |   |   |   |
| MDR-48865 | 2026-04-26 08:17 | 2026-04-26 10:15 | High | Suspicious remote service | NFK-LT-0473 | Norfolk HQ | 24x7 trial |   | 118.3 |   |   |   |
| MDR-48876 | 2026-04-26 09:23 | 2026-04-26 11:07 | High | LSASS access by unusual process | SUF-WS-0102 | Suffolk DC | 24x7 trial |   | 103.7 |   |   |   |
| MDR-48896 | 2026-04-26 13:29 | 2026-04-26 14:39 | High | LSASS access by unusual process | NFK-WS-0429 | Norfolk HQ | 24x7 trial |   | 70.2 |   |   |   |
| MDR-48930 | 2026-04-26 23:57 | 2026-04-27 00:24 | High | Mass file copy to cloud storage | SUF-WS-0254 | Suffolk DC | 24x7 trial |   | 27.2 |   |   |   |
| MDR-49009 | 2026-04-27 18:16 | 2026-04-27 19:05 | High | Malicious download executed | NFK-WS-0448 | Norfolk HQ | 24x7 trial |   | 49.6 |   |   |   |
| MDR-49011 | 2026-04-27 23:07 | 2026-04-28 00:19 | Critical | Directory replication from non-DC | SUF-WS-0299 | Suffolk DC | 24x7 trial |   | 71.9 |   |   |   |
| MDR-49032 | 2026-04-28 00:59 | 2026-04-28 03:43 | High | LSASS access by unusual process | SUF-LT-0149 | Suffolk DC | 24x7 trial |   | 164.5 |   |   |   |
| MDR-49047 | 2026-04-28 05:33 | 2026-04-28 06:26 | High | LSASS access by unusual process | SUF-WS-0200 | Suffolk DC | 24x7 trial |   | 53.9 |   |   |   |
| MDR-49048 | 2026-04-28 05:56 | 2026-04-28 07:01 | High | LSASS access by unusual process | NFK-WS-0505 | Norfolk HQ | 24x7 trial |   | 65.2 |   |   |   |
| MDR-44453 | 2026-02-02 23:06 | 2026-02-03 10:14 | High | Malicious download executed | CHS-WS-0185 | Chesapeake DC | Core |   | 667.9 |   |   |   |
| MDR-44454 | 2026-02-03 04:45 | 2026-02-03 10:27 | Critical | Ransomware behaviour | SUF-WS-0263 | Suffolk DC | Core |   | 341.33 |   |   |   |
| MDR-44517 | 2026-02-04 21:09 | 2026-02-05 10:01 | High | Malicious download executed | RIC-WS-0125 | Richmond | Core |   | 772.48 |   |   |   |
| MDR-44602 | 2026-02-07 17:41 | 2026-02-09 10:58 | High | Suspicious remote service | RIC-LT-0156 | Richmond | Core |   | 2477.17 |   |   |   |
| MDR-44609 | 2026-02-08 01:51 | 2026-02-09 10:24 | Critical | Ransomware behaviour | NFK-LNX05 | Norfolk HQ | Core |   | 1953.13 |   |   |   |
| MDR-44613 | 2026-02-08 01:51 | 2026-02-09 08:46 | High | LSASS access by unusual process | NFK-SQL01 | Norfolk HQ | Core |   | 1854.75 |   |   |   |
| MDR-44799 | 2026-02-11 03:20 | 2026-02-11 09:27 | High | Suspicious remote service | SUF-PRT01 | Suffolk DC | Core |   | 367.25 |   |   |   |
| MDR-44853 | 2026-02-12 01:28 | 2026-02-12 09:59 | High | Mass file copy to cloud storage | SUF-LT-0303 | Suffolk DC | Core |   | 511.4 |   |   |   |
| MDR-44932 | 2026-02-13 07:15 | 2026-02-13 10:54 | High | Mass file copy to cloud storage | SUF-WS-0170 | Suffolk DC | Core |   | 218.92 |   |   |   |
| MDR-44933 | 2026-02-13 07:53 | 2026-02-13 10:22 | High | LSASS access by unusual process | SUF-WS-0306 | Suffolk DC | Core |   | 149.35 |   |   |   |
| MDR-44954 | 2026-02-14 19:39 | 2026-02-15 09:32 | High | LSASS access by unusual process | NFK-WS-0412 | Norfolk HQ | Core | LPC-2026-014 | 833 |   |   |   |

… (49 more rows in the original file)

**Sheet: 3 Proposals**

| Question 3. All seventeen proposals |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| As written = owner's cost and hours. Verdict is for work finished by September 30, 2026 (rule 8). |   |   |   |   |   |   |   |   |   |
| ID | Proposal | Owner | Cost as written | Keoni h | Kayla h | Verdict | Scenarios it closes | Why | What the owner expected, and what we found |
| P01 | Passkeys for all staff | Kayla | 96400 | 20 | 150 | No | None | Push and text codes stay open to everyone for the handhelds' sake. A false page simply asks for those instead. | "Ends phishing for good." Not while the old methods stay on. Leaves Kayla 26 hours for everything else. |
| P02 | Security keys for finance and admins | Kayla | 10080 | 0 | 45 | Yes, resized | B | As written it misses 26 people outside Finance who can change bank details or release payments, and it leaves push on as a back door. Resize to the 53 people with those two ERP roles plus the 19 ADM accounts, and turn off push, text and app codes for them. | "Protects the people with the most access." 44 of the 71 Finance staff on the list hold neither role. Kayla says she can live without push for this group. |
| P03 | Switch on managed device rule | Kayla | 41000 | 40 | 140 | No | None | As written it skips any device that says it is a phone, and 849 enabled accounts in the handheld group (71 of them with VPN). It would also lock out home workers: 388 of 570 computers on the VPN in April were personal. | "Stolen sign-ins stop working." They would not. Kayla has no machines to hand out. |
| P04 | Risk-based sign-in rules | Kayla | 0 | 0 | 24 | No | None | Needs a Microsoft licence you do not have (Entra ID P2). Your tenant shows none. Even with it, a risk score does not stop every stolen session. | "No cost, already in our licence." It is not; you have E3. No price has been quoted. |
| P05 | 24x7 managed response | Lynnhaven | 96000 | 30 | 6 | Not this summer | A, and F once SUF-FS01 has a sensor | Our own service. It is the only thing that closes F by September, and it would probably have caught February. But it does nothing for B, C, D or E, and with the plan it goes \$28,349 over the money and 10.75 hours over Keoni's time. Swapping it in leaves more open (see Packages). | "24 minutes on average." That includes 123 alerts closed by machine and 35 of our own tests. On Granby's measure it is 71 minutes. |
| P06 | Sensor to Prevent on servers | Keoni | 26980 | 71 | 0 | Yes, larger | A and D, together with P10 | As written it covers 71 servers and misses 25: 11 with no sensor, 6 with a dead sensor the console hides, and 8 WMS servers. One open server is enough to leave the Group Policy route open. Do all 96. | "All servers protected." The September WMS outage was real, but WMS 9.4 has supported Prevent since March 22, and the maker will sit in on July 19 and August 16. |
| P07 | Finish LAPS on servers | Keoni | 0 | 50 | 0 | Next, after September | F, with P06 and P08 | Worth doing and free, but by itself it shuts one of three ways to server rights. There are no hours for it this summer. | 41 servers remain. |
| P08 | Service account clean-up | Keoni | 4200 | 90 | 40 | Next, after September | F, with P06 and P07 | Same: one of three ways. Needs 90 hours Keoni does not have before the freeze. | "Nothing left to crack." True for tickets. SVC-BKUP and SVC-WMSINT are still Domain Admins; reset them now (see Fix now). |
| P09 | Network segmentation | Keoni | 72000 | 180 | 0 | No | None | It leaves open the paths these scenarios use: staff VPN to servers (rule 41), firewall to servers (rule 52) and contractors to refrigeration (rule 47). It takes two thirds of Keoni's summer. | "Attackers cannot move around." In February he came in by rule 41, which stays. |
| P10 | Virtual hosts off the directory | Keoni | 14500 | 64 | 8 | Yes | A and D, together with P06 (full size) | Closes the route actually used in February. Without P06 he would use Group Policy instead; that encryptor was ready to run on February 15. | "February cannot happen again." Only true with P06 at full size. |
| P11 | Backup hardening | Keoni | 18200 | 36 | 0 | Next, after September | None (cuts the loss in A, D and E) | The best value of anything left over. The plan closes A, D and E, so it adds nothing to the score, and it does not fit Keoni's hours. It is the fallback if P06 slips (see Weekly plan). | "Nice to have. The cloud copy already worked." It was never attacked, and it can be deleted. |
| P12 | Replace staff VPN with zero-trust access | Keoni | 118000 | 120 | 60 | No | D, but only with P16 | It uses today's Microsoft 365 sign-in, so a stolen session opens it too, with the same file shares and remote desktop people need behind it. The contractor portal stays up unless P16 is done as well. | "VPN risk gone." See Packages for the closest rival plan. It would leave A and F open. |
| P13 | Add-on mail filter | Kayla | 61000 | 0 | 20 | No | None | February's message came from a real supplier's mailbox. One message getting by is enough. | "99.4% of phishing caught" is the maker's own figure. |
| P14 | New training platform | Kayla | 37500 | 0 | 12 | No | None | One click is enough, and at 4% some will. Your staff already reported the February message within half an hour. Nobody read the report. | "Click rate from 14% to under 4%." |
| P15 | Help desk identity checks | Kayla | 3800 | 0 | 30 | Yes, larger | E | As written it covers the Norfolk desk, weekdays 06:00 to 18:00. Granby's call comes on a Saturday evening and reaches Harborline. Add Harborline as a second desk. | "Stops people talking their way in." Only on the desk that has it. |
| P16 | Contractor access gateway | Keoni | 33600 | 40 | 16 | Yes | C | The only proposal that closes the contractor route. The portal must be switched off at cutover. | All six contractors have confirmed it works for them. |
| P17 | Privileged access vault | Keoni | 131000 | 130 | 60 | No | None | Takes admin passwords off servers, one of three ways in. The shared password and crackable tickets stay. 71% of the budget and half of Keoni's summer. | "No admin passwords left on servers." P06 blocks reading them for less. |
|   | All seventeen, as written |   | 764260 | 871 | 611 |   |   | For scale: you have \$185,000, 264 Keoni hours and 176 Kayla hours. |   |

**Sheet: 3a Size and cost**

| The five projects, at the size we recommend |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Unit rates are the owners' own (file 09). Yellow cells are inputs. Server and key counts come from the list sheets. |   |   |   |   |   |   |   |   |
| Project | Line | Count | \$ each | Keoni h each | Kayla h each | Cost | Keoni h | Kayla h |
| P15 | Norfolk desk, as quoted | 1 | 3800 | 0 | 30 | 3800 | 0 | 30 |
| P15 | Harborline Answering, nights and weekends | 1 | 7200 | 0 | 10 | 7200 | 0 | 10 |
| P06 | Move to Prevent: live servers in Detect, not WMS (the 71 as proposed) | 71 | 380 | 1 | 0 | 26980 | 71 | 0 |
| P06 | Install or reinstall sensor: servers with none, or a dead one | 17 | 265 | 0.75 | 0 | 4505 | 12.75 | 0 |
| P06 | Move those same servers to Prevent, after 14 days in Detect | 17 | 380 | 1 | 0 | 6460 | 17 | 0 |
| P06 | Move the eight WMS servers to Prevent | 8 | 380 | 1 | 0 | 3040 | 8 | 0 |
| P06 | WMS testing with the maker, on top | 8 | 1150 | 4 | 0 | 9200 | 32 | 0 |
| P10 | Fixed price, vCenter and 14 hosts | 1 | 14500 | 64 | 8 | 14500 | 64 | 8 |
| P02 | People who can change vendor bank details or release ACH | 53 | 112 | 0 | 0.5 | 5936 | 0 | 26.5 |
| P02 | ADM accounts | 19 | 112 | 0 | 0.5 | 2128 | 0 | 9.5 |
| P16 | Fixed price, six logins | 1 | 33600 | 40 | 16 | 33600 | 40 | 16 |
| Total |   |   |   |   |   | 117349 | 244.75 | 100 |
| Limit | Board approval; hours free July 6 to September 27 (file 09) |   |   |   |   | 185000 | 264 | 176 |
| Left over |   |   |   |   |   | 67651 | 19.25 | 76 |
| By project |   |   |   |   |   |   |   |   |
| Project | Name |   | As written \$ | Keoni as written | Kayla as written | Cost | Keoni h | Kayla h |
| P15 | Help desk identity checks, both desks |   | 3800 | 0 | 30 | 11000 | 0 | 40 |
| P10 | Virtual hosts off the directory |   | 14500 | 64 | 8 | 14500 | 64 | 8 |
| P02 | Security keys, 72 people, push and codes off |   | 10080 | 0 | 45 | 8064 | 0 | 36 |
| P06 | Sensor to Prevent, all 96 servers not yet in it |   | 26980 | 71 | 0 | 50185 | 140.75 | 0 |
| P16 | Contractor access gateway |   | 33600 | 40 | 16 | 33600 | 40 | 16 |
| Next, after September: what closes F |   |   |   |   |   |   |   |   |
| Project | Name |   |   |   |   | Cost | Keoni h | Kayla h |
| P07 | Unique passwords on the last 41 servers |   |   |   |   | 0 | 50 | 0 |
| P08 | Service account clean-up, 23 accounts |   |   |   |   | 4200 | 90 | 40 |
|   | To close F |   |   |   |   | 4200 | 140 | 40 |
| P11 | Backup hardening, recommended alongside |   |   |   |   | 18200 | 36 | 0 |
|   | Whole year: summer plan plus these three |   |   |   |   | 139749 | 420.75 | 140 |
|   | Why P02 is 72 people. The smallest size that closes B is the 25 who can release payments: \$2,800 and 12.5 h. We add the other 28 who can change bank details, because a changed account can still be paid in the next honest run, and the 19 ADM accounts, because they control the sensor console. The … |   |   |   |   |   |   |   |

**Sheet: 3b Weekly plan**

| Who does what, week by week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Available hours are from file 09. Each project row must add up to the size sheet (check column). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weeks of June 29, August 31 and September 28 allow no changes and are left out. Order the keys on July 1: they take three weeks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Keoni Wallace | 2026-07-06 | 2026-07-13 | 2026-07-20 | 2026-07-27 | 2026-08-03 | 2026-08-10 | 2026-08-17 | 2026-08-24 | 2026-09-07 | 2026-09-14 | 2026-09-21 | Total | Planned size | Check |
| P06 install 17 sensors | 12.75 |   |   |   |   |   |   |   |   |   |   | 12.75 | 12.75 | OK |
| P06 moves to Prevent (88 servers) | 11 |   |   |   | 14 | 10 | 22 | 20 | 11 |   |   | 88 | 88 | OK |
| P06 WMS servers, 4 a night |   | 20 |   |   |   | 20 |   |   |   |   |   | 40 | 40 | OK |
| P10 virtual hosts |   | 10 | 22 | 22 | 10 |   |   |   |   |   |   | 64 | 64 | OK |
| P16 contractor gateway |   |   |   |   |   |   |   |   | 11 | 24 | 5 | 40 | 40 | OK |
| Used | 23.75 | 30 | 22 | 22 | 24 | 30 | 22 | 20 | 22 | 24 | 5 | 244.75 |   |   |
| Available | 24 | 30 | 22 | 22 | 24 | 30 | 22 | 20 | 22 | 24 | 24 | 264 |   |   |
| Spare | 0.25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 19.25 |   | OK |
| Kayla Robertson | 2026-07-06 | 2026-07-13 | 2026-07-20 | 2026-07-27 | 2026-08-03 | 2026-08-10 | 2026-08-17 | 2026-08-24 | 2026-09-07 | 2026-09-14 | 2026-09-21 | Total | Planned size | Check |
| P15 both desks | 16 | 16 | 8 |   |   |   |   |   |   |   |   | 40 | 40 | OK |
| P10 accounts and keys |   |   | 8 |   |   |   |   |   |   |   |   | 8 | 8 | OK |
| P02 keys handed out, then push off |   |   |   | 12 | 18 | 6 |   |   |   |   |   | 36 | 36 | OK |
| P16 contractor sign-ups |   |   |   |   |   |   |   |   | 4 | 8 | 4 | 16 | 16 | OK |
| Used | 16 | 16 | 16 | 12 | 18 | 6 | 0 | 0 | 4 | 8 | 4 | 100 |   |   |
| Available | 16 | 16 | 16 | 12 | 18 | 16 | 16 | 18 | 16 | 16 | 16 | 176 |   |   |
| Spare | 0 | 0 | 0 | 0 | 0 | 10 | 16 | 18 | 12 | 8 | 12 | 76 |   | OK |
| What each finish date closes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Finished | Date |   | Closes |   | Left open per year |   |   |   |   |   |   |   |   |   |
| Today | 2026-05-08 |   | G (already) |   | 3641000 |   |   |   |   |   |   |   |   |   |
| P15 help desk checks, both desks | 2026-07-24 |   | E |   | 2777000 |   |   |   |   |   |   |   |   |   |
| P02 keys in use, push and codes off | 2026-08-14 |   | B |   | 2521000 |   |   |   |   |   |   |   |   |   |
| P06 all servers (P10 done August 7) | 2026-09-11 |   | A and D |   | 497000 |   |   |   |   |   |   |   |   |   |
| P16 contractor portal switched off | 2026-09-25 |   | C |   | 207000 |   |   |   |   |   |   |   |   |   |
| Order, and what gives if something slips |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P15 first: it closes \$864,000 a year and needs none of Keoni's time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P06 and P10 next: together they close \$2,024,000, more per Keoni hour than P16 (\$290,000). P16 goes last, so if the summer overruns it is the one that slips. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New sensors go in during the week of July 6. They run 14 days in Detect, so none moves to Prevent before August 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WMS: Norfolk's four on July 19, Suffolk's four on August 16. We put Norfolk first so a fault shows up there before Suffolk. The maker should confirm the order. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Keoni has 19.25 hours spare, all in the last week. That is 7% of his summer. Kayla has 76. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Checkpoints: July 20 and August 17, the mornings after the WMS nights. If either night fails, A and D cannot close by September 30. Then do P11 (\$18,200, 36 h) in place of P16 (\$33,600, 40 h). That leaves \$1,673,000 open instead of \$2,231,000. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 3c Packages**

| The plan against the alternatives |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Put 1 in a column to include that item. Cost, hours and what stays open work themselves out. Use the last rows to try your own. Pick one size of P02, P06 and P15. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| We also ran every combination of these items, 983,040 of them, through the same rules. 19,045 fit the money and both people's hours. None leaves less than \$207,000 open. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Package | P01 | P02 as written | P02 25 people | P02 72 people | P03 | P04 | P05 | P06 as written | SUF-FS01 sensor only | P06 all 96 | P07 | P08 | P09 | P10 | P11 |
| Cost | 96400 | 10080 | 2800 | 8064 | 41000 | 0 | 96000 | 26980 | 265 | 50185 | 0 | 4200 | 72000 | 14500 | 18200 |
| Keoni hours | 20 | 0 | 0 | 0 | 40 | 0 | 30 | 71 | 0.75 | 140.75 | 50 | 90 | 180 | 64 | 36 |
| Kayla hours | 150 | 45 | 12.5 | 36 | 140 | 24 | 6 | 0 | 0 | 0 | 0 | 40 | 0 | 8 | 0 |
| Recommended plan |   |   |   | 1 |   |   |   |   |   | 1 |   |   |   | 1 |   |
| Smallest that does the same |   |   | 1 |   |   |   |   |   |   | 1 |   |   |   | 1 |   |
| Plan plus 24x7 |   |   |   | 1 |   |   | 1 |   |   | 1 |   |   |   | 1 |   |
| 24x7 in place of the contractor gateway |   |   |   | 1 |   |   | 1 |   |   | 1 |   |   |   | 1 |   |
| 24x7 in place of P06 and P10 |   |   |   | 1 |   |   | 1 |   | 1 |   |   |   |   |   | 1 |
| VPN replacement with the gateway |   |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Owners' versions of our five |   | 1 |   |   |   |   |   | 1 |   |   |   |   |   | 1 |   |
| Passkeys for all staff, plus backup hardening | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   | 1 |
| Segmentation and the mail filter |   |   |   |   |   |   |   |   |   |   |   |   | 1 |   |   |
| Fallback if a WMS night fails |   |   |   | 1 |   |   |   | 1 |   |   |   |   |   | 1 | 1 |
| After September: plan + P07 + P08 |   |   |   | 1 |   |   |   |   |   | 1 | 1 | 1 |   | 1 |   |
| After September: the same + P11 |   |   |   | 1 |   |   |   |   |   | 1 | 1 | 1 |   | 1 | 1 |
| Try your own |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Try your own |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rules used here |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A closes with P06 at full size and P10 together; or P06, P07 and P08 together; or P05, if the passwords stolen in February are reset first. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B closes when everyone who can release payments (or everyone who can change bank details) has to use a key, with push and codes off. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C closes with P16. E closes with P15 on both desks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D closes with P06 at full size and P10 together; or P12 and P16 together, which takes both portals off the internet. P05 is too slow: T+24 + 5 + 71 = T+100, and the loss is at T+69. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F closes with P06, P07 and P08 together; or P05 and a sensor on SUF-FS01: T+110 + 11 + 71 = T+192, and the loss is at T+300. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P11 closes nothing but brings the loss in A, D and E down to the "copy survives" figure. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 3d After the plan**

| Where each scenario stops once the five projects are finished |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Same test as the Tonight sheet, with P02, P06, P10, P15 and P16 done at the recommended size and the Fix now list cleared. |   |   |   |   |   |   |   |   |   |   |   |
| "Partly" means one route is shut and he would use another. It earns no credit (rules 3 and 4). |   |   |   |   |   |   |   |   |   |   |   |
| For A and D the stop comes in the loss row: he tries to encrypt and cannot, by either route. If Ms. Drummond reads rule 3 as needing a stop in an earlier row, please raise it with her now. |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | T+ (min) | What the actor does | How it would be set on September 30 | Stopped on every route? | Alert after (min) | Alert at T+ | Contained at T+ (Core) | Caught before loss? | Contained at T+ (if 24x7) | Caught if 24x7? | Evidence |
| A | before | Captures a signed-in session | Still possible for most staff. Keys cover 72 people. | No | - | - | - | No | - | No | V01 |
| A | 0 | Signs in to the staff VPN | Still possible. | No | - | - | - | No | - | No | V05 |
| A | 74 | Gains administrator rights on servers | Password reading is blocked on all servers (P06). The shared password and the crackable tickets remain until P07 and P08. | Partly | - | - | - | No | - | No | V21 to V23; P07, P08 later |
| A | 247 | Copies the domain password database | We assume it still completes: no test was run on a domain controller in Prevent. | No | 4 | 251 | 2581.8 | No | 322.1 | Yes | V38 to V40 |
| A | 285 | Opens virtual host management | Stopped. Own accounts, hardware keys, separate network (P10). He would turn to Group Policy instead. | Partly | - | - | - | No | - | No | P10 scope |
| A | 372 | LOSS. Encrypts warehouse servers | Both ways stopped: the hosts by P10, Group Policy and network encryption by Prevent on every server (P06, full size). | Yes | - | - | - | No | - | No | V41 to V46; P10 scope |
| B | before | Captures two signed-in sessions | Stopped for the 53 people who can change bank details or release payments, once push and codes are turned off for them (P02, resized). A hardware key will not answer a false page. | Yes | - | - | - | No | - | No | P02, resized; keys list |
| B | 0 | Opens the ERP, changes 9 vendors' bank details | No session to use. | Yes | - | - | - | No | - | No |   |
| B | 35 | Opens the ERP, releases the batch | No session to use. | Yes | - | - | - | No | - | No |   |
| B | 40 | LOSS. ACH file goes to the bank | Not reached. | Yes | - | - | - | No | - | No |   |
| C | 0 | Signs in to the contractor portal | Stopped. The portal is switched off, and the new gateway asks for its own MFA every session (P16). | Yes | - | - | - | No | - | No | P16 scope |
| C | 12 | Opens the refrigeration controllers | Not reached. | Yes | - | - | - | No | - | No |   |
| C | 30 | Turns off alarms, raises set points | Not reached. | Yes | - | - | - | No | - | No |   |
| C | 260 | LOSS. Product above safe temperature | Not reached. | Yes | - | - | - | No | - | No |   |
| D | 0 | Takes over the firewall | Still possible. The staff portal stays open to the internet. | No | - | - | - | No | - | No |   |
| D | 11 | Reads the bind account, moves to servers | Still possible. Taking SVC-VPNLDAP out of SG-ServerAdmins makes it harder. | No | - | - | - | No | - | No | Fix now, item 3 |
| D | 24 | Gains administrator rights, reads memory | Memory reading is blocked (P06). Other ways remain. | Partly | 2 | 26 | 2356.8 | No | 97.1 | No | V21 to V23 |
| D | 41 | Copies the domain password database | We assume it still completes. | No | 4 | 45 | 2375.8 | No | 116.1 | No | V38 to V40 |
| D | 55 | Opens virtual host management | Stopped by P10 even if he changes the firewall rules, because the hosts no longer accept directory accounts. He would turn to Group Policy. | Partly | - | - | - | No | - | No | P10 scope |
| D | 69 | LOSS. Encrypts warehouse servers | Both ways stopped, as for A. | Yes | - | - | - | No | - | No | V41 to V46; P10 scope |
| E | 0 | Calls the help desk as an administrator | Stopped. Both desks, Norfolk and Harborline, call back on the HR number and get the manager's yes first (P15, extended). | Yes | - | - | - | No | - | No | P15, extended |
| E | 25 | Signs in to VPN and cloud consoles | Not reached. | Yes | - | - | - | No | - | No |   |
| E | 50 | Moves servers to a weaker sensor policy | Not reached. | Yes | - | - | - | No | - | No |   |
| E | 70 | Uses the administrator's own rights | Not reached. | Yes | - | - | - | No | - | No |   |
| E | 95 | LOSS. Encrypts warehouse servers | Not reached. | Yes | - | - | - | No | - | No |   |
| F | before | Captures a signed-in session | Still possible. Keys for all 589 VPN accounts would take 294.5 of Kayla's hours; she has 176. | No | - | - | - | No | - | No | File 04 |
| F | 0 | Signs in to the staff VPN | Still possible. | No | - | - | - | No | - | No | V05 |
| F | 95 | Gains administrator rights, signs in to the records server | Password reading is blocked. The shared password and the crackable tickets remain until P07 and P08. | Partly | - | - | - | No | - | No | P07, P08 later |
| F | 110 | Starts a cloud-sync tool on that server | SUF-FS01 now has a sensor, so it alerts. Sync tools are permitted software, so Prevent reports and does not cut the copy. Core is far too slow; 24x7 would be in time. | No | 11 | 121 | 2451.8 | No | 192.1 | Yes | V57 to V59 |
| F | 300 | LOSS. 240 GB has left |   | No | - | - | - | No | - | No |   |
| G | 0 | Guesses weak passwords | As tonight. | No | - | - | - | No | - | No |   |
| G | 180 | Signs in by an old protocol | As tonight. | Yes | - | - | - | No | - | No | V07 to V11 |
| G | 240 | LOSS. Mailboxes copied | Not reached. | Yes | - | - | - | No | - | No |   |

**Sheet: List servers**

| Every active Windows server: 110 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From file 06. "Dead sensor" = installed but not seen for more than 30 days, which the console hides. Cost and hours use the unit rates on the size sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Six retired servers that are powered off and nine Linux servers already in Prevent are left out. Weeks are our suggestion; the order inside a week is Keoni's. |   |   |   |   |   |   |   |   |   |   |   |
| Server | Site | Role | Sensor | Policy | Last seen (ET) | Finding | LAPS | Install week | Prevent week | P06 cost | P06 hours |
| CHS-APP05 | Chesapeake DC | Application - QA lab | Not installed |   |   | No sensor | Yes | 2026-07-06 | 2026-08-24 | 645 | 1.75 |
| CHS-LBL01 | Chesapeake DC | Label printing | Not installed |   |   | No sensor | No | 2026-07-06 | 2026-08-24 | 645 | 1.75 |
| CHS-UTL01 | Chesapeake DC | Site utility | Not installed |   |   | No sensor | No | 2026-07-06 | 2026-08-24 | 645 | 1.75 |
| NNW-UTL01 | Newport News | Site utility | Not installed |   |   | No sensor | Yes | 2026-07-06 | 2026-08-24 | 645 | 1.75 |
| NFK-APP06 | Norfolk HQ | Application - QA lab | Not installed |   |   | No sensor | Yes | 2026-07-06 | 2026-08-17 | 645 | 1.75 |
| NFK-FUEL01 | Norfolk HQ | Fuel island | Not installed |   |   | No sensor | Yes | 2026-07-06 | 2026-08-17 | 645 | 1.75 |
| NFK-RDS03 | Norfolk HQ | Remote desktop | Not installed |   |   | No sensor | Yes | 2026-07-06 | 2026-08-17 | 645 | 1.75 |
| NFK-RTE01 | Norfolk HQ | Route optimisation | Not installed |   |   | No sensor | No | 2026-07-06 | 2026-08-17 | 645 | 1.75 |
| SUF-APP13 | Suffolk DC | Application - catalog | Not installed |   |   | No sensor | Yes | 2026-07-06 | 2026-08-10 | 645 | 1.75 |
| SUF-FS01 | Suffolk DC | File server - driver qualification and HR records | Not installed |   |   | No sensor | Yes | 2026-07-06 | 2026-08-03 | 645 | 1.75 |
| ILM-UTL01 | Wilmington | Site utility | Not installed |   |   | No sensor | Yes | 2026-07-06 | 2026-09-07 | 645 | 1.75 |
| NFK-APP10 | Norfolk HQ | Application - test | Installed | SRV-Detect | 2025-12-21 02:25 | Dead sensor | No | 2026-07-06 | 2026-08-17 | 645 | 1.75 |
| NFK-APP23 | Norfolk HQ | Application - test | Installed | SRV-Detect | 2026-01-23 06:09 | Dead sensor | Yes | 2026-07-06 | 2026-08-17 | 645 | 1.75 |
| NFK-IIS01 | Norfolk HQ | Intranet | Installed | SRV-Detect | 2025-11-28 07:19 | Dead sensor | Yes | 2026-07-06 | 2026-08-17 | 645 | 1.75 |
| NFK-TLM01 | Norfolk HQ | Truck temperature logging | Installed | SRV-Detect | 2026-02-03 22:03 | Dead sensor | No | 2026-07-06 | 2026-08-17 | 645 | 1.75 |
| RAL-FS01 | Raleigh | File server - site | Installed | SRV-Detect | 2026-01-31 06:19 | Dead sensor | Yes | 2026-07-06 | 2026-08-24 | 645 | 1.75 |
| RAL-PRT02 | Raleigh | Print | Installed | SRV-Detect | 2025-12-03 02:58 | Dead sensor | Yes | 2026-07-06 | 2026-08-24 | 645 | 1.75 |
| NFK-WMS01 | Norfolk HQ | Warehouse management (WMS) application | Installed | SRV-Detect | 2026-05-08 03:01 | WMS, Detect | No |   | 2026-07-13 | 1530 | 5 |
| NFK-WMS02 | Norfolk HQ | Warehouse management (WMS) application | Installed | SRV-Detect | 2026-05-08 00:13 | WMS, Detect | No |   | 2026-07-13 | 1530 | 5 |
| NFK-WMS03 | Norfolk HQ | Warehouse management (WMS) application | Installed | SRV-Detect | 2026-05-08 04:52 | WMS, Detect | Yes |   | 2026-07-13 | 1530 | 5 |
| NFK-WMS04 | Norfolk HQ | Warehouse management (WMS) application | Installed | SRV-Detect | 2026-05-08 10:35 | WMS, Detect | No |   | 2026-07-13 | 1530 | 5 |
| SUF-WMS01 | Suffolk DC | Warehouse management (WMS) application | Installed | SRV-Detect | 2026-05-08 05:16 | WMS, Detect | Yes |   | 2026-08-10 | 1530 | 5 |
| SUF-WMS02 | Suffolk DC | Warehouse management (WMS) application | Installed | SRV-Detect | 2026-05-08 09:42 | WMS, Detect | Yes |   | 2026-08-10 | 1530 | 5 |
| SUF-WMS03 | Suffolk DC | Warehouse management (WMS) application | Installed | SRV-Detect | 2026-05-08 10:38 | WMS, Detect | Yes |   | 2026-08-10 | 1530 | 5 |
| SUF-WMS04 | Suffolk DC | Warehouse management (WMS) application | Installed | SRV-Detect | 2026-05-08 09:19 | WMS, Detect | No |   | 2026-08-10 | 1530 | 5 |
| CHS-APP09 | Chesapeake DC | Application - catalog | Installed | SRV-Detect | 2026-05-08 10:17 | Live, Detect | Yes |   | 2026-07-06 | 380 | 1 |
| CHS-APP16 | Chesapeake DC | Application - catalog | Installed | SRV-Detect | 2026-05-08 06:34 | Live, Detect | Yes |   | 2026-07-06 | 380 | 1 |
| CHS-APP20 | Chesapeake DC | Application - catalog | Installed | SRV-Detect | 2026-05-08 09:05 | Live, Detect | Yes |   | 2026-07-06 | 380 | 1 |
| CHS-APP21 | Chesapeake DC | Application - test | Installed | SRV-Detect | 2026-05-08 03:10 | Live, Detect | Yes |   | 2026-07-06 | 380 | 1 |
| CHS-FS01 | Chesapeake DC | File server - site | Installed | SRV-Detect | 2026-05-08 01:52 | Live, Detect | Yes |   | 2026-08-24 | 380 | 1 |
| CHS-LBL02 | Chesapeake DC | Label printing | Installed | SRV-Detect | 2026-05-08 08:33 | Live, Detect | Yes |   | 2026-08-24 | 380 | 1 |
| CHS-PRT02 | Chesapeake DC | Print | Installed | SRV-Detect | 2026-05-08 03:04 | Live, Detect | Yes |   | 2026-08-24 | 380 | 1 |
| CHS-SQL01 | Chesapeake DC | SQL - route planning | Installed | SRV-Detect | 2026-05-08 08:55 | Live, Detect | No |   | 2026-08-24 | 380 | 1 |
| CHS-VOC01 | Chesapeake DC | Voice picking | Installed | SRV-Detect | 2026-05-08 09:56 | Live, Detect | Yes |   | 2026-08-24 | 380 | 1 |
| CHS-YRD01 | Chesapeake DC | Yard management | Installed | SRV-Detect | 2026-05-08 09:24 | Live, Detect | No |   | 2026-08-24 | 380 | 1 |
| FXB-PRT02 | Fredericksburg | Print | Installed | SRV-Detect | 2026-05-08 05:11 | Live, Detect | Yes |   | 2026-08-24 | 380 | 1 |
| GSO-FS01 | Greensboro | File server - site | Installed | SRV-Detect | 2026-05-08 03:08 | Live, Detect | Yes |   | 2026-08-24 | 380 | 1 |
| GSO-LBL02 | Greensboro | Label printing | Installed | SRV-Detect | 2026-05-08 06:13 | Live, Detect | Yes |   | 2026-08-24 | 380 | 1 |
| GSO-PRT02 | Greensboro | Print | Installed | SRV-Detect | 2026-05-08 09:56 | Live, Detect | No |   | 2026-08-24 | 380 | 1 |
| NNW-LBL02 | Newport News | Label printing | Installed | SRV-Detect | 2026-05-07 21:27 | Live, Detect | Yes |   | 2026-08-24 | 380 | 1 |
| NNW-PRT02 | Newport News | Print | Installed | SRV-Detect | 2026-05-08 09:57 | Live, Detect | No |   | 2026-08-24 | 380 | 1 |
| NFK-ADS01 | Norfolk HQ | Directory sync | Installed | SRV-Detect | 2026-05-08 04:23 | Live, Detect | No |   | 2026-08-03 | 380 | 1 |
| NFK-APP02 | Norfolk HQ | Application - QA lab | Installed | SRV-Detect | 2026-05-07 16:43 | Live, Detect | Yes |   | 2026-07-06 | 380 | 1 |
| NFK-APP03 | Norfolk HQ | Application - QA lab | Installed | SRV-Detect | 2026-05-08 03:57 | Live, Detect | No |   | 2026-07-06 | 380 | 1 |
| NFK-APP07 | Norfolk HQ | Application - internal | Installed | SRV-Detect | 2026-05-08 08:58 | Live, Detect | Yes |   | 2026-07-06 | 380 | 1 |
| NFK-APP15 | Norfolk HQ | Application - internal | Installed | SRV-Detect | 2026-05-08 09:29 | Live, Detect | Yes |   | 2026-07-06 | 380 | 1 |
| NFK-APP22 | Norfolk HQ | Application - QA lab | Installed | SRV-Detect | 2026-05-08 07:43 | Live, Detect | Yes |   | 2026-07-06 | 380 | 1 |
| NFK-APP24 | Norfolk HQ | Application - QA lab | Installed | SRV-Detect | 2026-05-08 08:22 | Live, Detect | Yes |   | 2026-07-06 | 380 | 1 |
| NFK-BK01 | Norfolk HQ | Backup proxy | Installed | SRV-Detect | 2026-05-08 08:35 | Live, Detect | No |   | 2026-08-03 | 380 | 1 |
| NFK-CA01 | Norfolk HQ | Certificate authority | Installed | SRV-Detect | 2026-05-08 08:34 | Live, Detect | No |   | 2026-08-03 | 380 | 1 |
| NFK-DC01 | Norfolk HQ | Domain controller | Installed | SRV-Detect | 2026-05-08 04:37 | Live, Detect | Domain controller |   | 2026-08-03 | 380 | 1 |
| NFK-DC02 | Norfolk HQ | Domain controller | Installed | SRV-Detect | 2026-05-08 06:12 | Live, Detect | Domain controller |   | 2026-08-03 | 380 | 1 |
| NFK-EDI02 | Norfolk HQ | EDI gateway | Installed | SRV-Detect | 2026-05-08 09:24 | Live, Detect | Yes |   | 2026-08-17 | 380 | 1 |
| NFK-FAX01 | Norfolk HQ | Fax gateway | Installed | SRV-Detect | 2026-05-08 09:51 | Live, Detect | Yes |   | 2026-08-17 | 380 | 1 |
| NFK-FS01 | Norfolk HQ | File server - departments | Installed | SRV-Detect | 2026-05-08 08:38 | Live, Detect | Yes |   | 2026-08-03 | 380 | 1 |
| NFK-FS02 | Norfolk HQ | File server - software and deploy share | Installed | SRV-Detect | 2026-05-08 05:56 | Live, Detect | Yes |   | 2026-08-03 | 380 | 1 |

… (55 more rows in the original file)

… (3 more sheets in the original file: List keys, List service accounts, Assumptions)
