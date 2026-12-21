# Measure which security measures stop the next attack

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › demanding assignment for O\*NET task 21788

> **O\*NET task:** Conduct predictive or reactive analyses on security measures to support cyber security initiatives.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge how a food distributor's security measures performed in a break-in, what would happen today, and which fixes to fund within budget. |
|:---|:---|
| Employer (invented) | Lynnhaven Communications (Business Security unit), Norfolk, VA, for its client Larchmont Provision Company |
| To hand over | Excel workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 45) |
| Left for a person after the AI | **1 hour 30 minutes**, so 96.4% of a person's time is saved (three judges: 65 minutes, 1 hour 30 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Adaeze Hall, Director of IT Infrastructure, Larchmont Provision Company  
> **To:** DFIR Desk, Lynnhaven Business Security <dfir@lynnhavencomm.com>  
> **Cc:** Christian Harris <christian.harris@lynnhavencomm.com>  
> **Date:** Monday, May 11, 2026, 8:52 AM  
> **Subject:** How did our security measures do, and what should we fix this summer?
>
> Good morning,
>
> I hope you all had a restful weekend. I'm still grateful for how you looked after us in February.
>
> I have a bigger favor to ask. We've bought and changed a lot since the break-in, and I can't tell which of it helps. Our policy renews on October 1, and I have \$185,000 and two very tired people to work with. I'd like you to look at it with fresh eyes and tell us three things:
>
> 1. **February.** For each of the sixteen measures in our register, what did it do during the break-in, and how do you know?
> 2. **Tonight.** If the same people came back tonight, with everything set the way it was on May 8, what would happen? Please answer the same question for each of the seven scenarios our insurer uses. Show where each one would be stopped, or that it wouldn't be, and what that leaves us exposed to per year in dollars.
> 3. **This summer.** Which of the seventeen proposals should we do, at what size, and in what order? I need the cost, and the hours for Keoni Wallace and Kayla Robertson. Please also tell us what would still be open afterward, and what it would take to close it.
>
> Maxine Drummond at Granby Mutual will read your answer too, so please use her scoring rules. They're in the scenario document.
>
> Could you send me:
>
> - an **Excel workbook (.xlsx)** with the working behind all three answers, so Keoni and Kayla can follow it line by line
> - a **memo (Word, .docx), two pages at most**, addressed to Karen Choi, our CFO. She'll decide from it on Friday the 22nd. She's sharp, but she isn't technical.
>
> Wednesday, May 20 would be perfect. Everything we have is in the folder. The figures are ours, so please don't hold back if some of it is uncomfortable to read.
>
> Thank you so much. Lunch at the Suffolk dock is on me when this is over.
>
> Warmly,  
> Adaeze

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_incident\_reconstruction\_LPC-2026-014.pdf](inputs/01_incident_reconstruction_LPC-2026-014.pdf) · PDF, 10 KB
- [02\_security\_measures\_register.xlsx](inputs/02_security_measures_register.xlsx) · Excel workbook, 14 KB
- [03\_conditional\_access\_export.json](inputs/03_conditional_access_export.json) · JSON data, 13 KB
- [04\_accounts\_2026-05-08.csv](inputs/04_accounts_2026-05-08.csv) · CSV table, 225 KB
- [05\_signin\_methods\_2026-05-08.csv](inputs/05_signin_methods_2026-05-08.csv) · CSV table, 221 KB
- [06\_asset\_inventory\_2026-05-08.csv](inputs/06_asset_inventory_2026-05-08.csv) · CSV table, 192 KB
- [07\_mdr\_alert\_history\_nov25-apr26.csv](inputs/07_mdr_alert_history_nov25-apr26.csv) · CSV table, 290 KB
- [08\_validation\_tests\_april\_2026.xlsx](inputs/08_validation_tests_april_2026.xlsx) · Excel workbook, 12 KB
- [09\_FY27\_proposals.xlsx](inputs/09_FY27_proposals.xlsx) · Excel workbook, 10 KB
- [10\_firewall\_rules\_with\_P09.csv](inputs/10_firewall_rules_with_P09.csv) · CSV table, 5 KB
- [11\_granby\_loss\_scenarios.docx](inputs/11_granby_loss_scenarios.docx) · Word document, 39 KB
- [12\_FW\_summer\_security\_list.eml](inputs/12_FW_summer_security_list.eml) · email, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Larchmont\_memo\_to\_Karen\_Choi.docx](output/Larchmont_memo_to_Karen_Choi.docx) · Word document, 40 KB
- [Larchmont\_security\_review\_workbook.xlsx](output/Larchmont_security_review_workbook.xlsx) · Excel workbook, 88 KB

Larchmont\_memo\_to\_Karen\_Choi.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Larchmont_memo_to_Karen_Choi.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Larchmont_memo_to_Karen_Choi.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Good morning Adaeze,
>
> The workbook and the two-page memo to Karen are ready.
>
> **Please act on one thing today.** The February intruders' phone is still approved to sign in as LPC02947, the Suffolk inventory lead. It was added on Friday, February 13 at 11:26 PM, from the address they used for your VPN the next evening. The account has VPN access, and its password hasn't changed since November.
>
> Our February clean-up missed this, and I'm sorry. I can't tell from the files whether they've used it. Please have Kayla do these in order:
> 1. Save the sign-in logs. Microsoft keeps them for only 30 days.
> 2. Remove the phone.
> 3. End all sessions and reset the password.
>
> The "Fix now" sheet lists this and eight other fixes that need no purchase. The intruders also still hold many of the passwords they copied in February. Please ask counsel whether you must tell Granby about this before Maxine reads the memo.
>
> **Your three answers**
> 1. **February:** None of the sixteen measures stopped a step. Three raised a warning, six missed, three weren't in force and four were never in the path. One of the six misses was our own monitoring service, which left three alerts unopened overnight.
> 2. **Tonight:** Six of the seven scenarios would run to the end, an exposure of \$3,641,000 a year. Only old mail protocols is stopped.
> 3. **This summer:** Five projects, in this order, cost \$117,349 and take 244.75 hours from Keoni and 100 from Kayla:
>    - help desk checks, extended to Harborline (P15)
>    - virtual hosts off the directory (P10)
>    - security keys for 72 people (P02)
>    - the server sensor set to block on 96 servers, not 71 (P06)
>    - the contractor gateway (P16)
>
> **What stays open:** Records theft, at \$207,000 a year. P07 and P08 would close it for \$4,200 and 140 of Keoni's hours, but not before the renewal.
>
> **Before you forward the memo**
> - **Our own product:** We sell the 24x7 service, and we advise against it this summer. The 24 minutes quoted for it is 71 on Granby's measure.
> - **Keoni's time:** He has about 19 spare hours all summer, and the plan depends on both WMS nights, July 19 and August 16. The memo gives the fallback.
> - **Maxine's rules:** We count February again and the VPN flaw as closed because the encryption itself is blocked. Please confirm she reads her rule 3 the same way.
> - **Cloud backup:** We concluded from its settings that an intruder could delete it. Nobody has tested that.
>
> This was a review of your files only; we ran no new tests.
>
> Warmly,  
> DFIR Desk, Lynnhaven Business Security
>
> Files are in /work/output:
> - Larchmont_memo_to_Karen_Choi.docx
> - Larchmont_security_review_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The five-project plan, costs and scoring are sound and clearly explained. But the memo's backup plan leaves about \$623,000 a year more open than an affordable alternative, and it omits a condition behind its biggest savings.
  - Rework the backup plan for a failed warehouse-system night: compare the round-the-clock monitoring service, which leaves far less open, and correct the memo and workbook to match. (45 minutes)
  - Tell the finance chief that the zero-dollar results for scenarios A and D also depend on the no-cost fixes, especially the sensor console lock-down, and correct the workbook note saying otherwise. (20 minutes)
- **1 hour 30 minutes** (counts). The main five-project plan, costs and scoring hold up and are clearly explained. But the fallback advice leaves \$623,000 a year more open than an affordable alternative, and the promised result relies on unbudgeted fixes the memo doesn't mention.
  - Redo the backup plan for a failed warehouse-system night: compare the round-the-clock monitoring service with backup hardening, then correct the memo's advice, dollar figures and fall money. (45 minutes)
  - Estimate hours for the nine urgent fixes, especially Keoni's five, and correct the sheet's claim that the after-plan score does not depend on them. (35 minutes)
  - Tell the finance chief in the memo that scenarios A and D reach \$0 only if the sensor console's administrator access is also locked down. (10 minutes)
- **1 hour 45 minutes**. The main findings, costs and five recommended projects hold up. But the backup plan given to the finance chief is not the best affordable one, and the promised results rely on urgent fixes whose hours nobody has counted.
  - Compare the round-the-clock monitoring service as the fallback if a warehouse night fails, then correct the memo's advice, the money to hold back, and the matching workbook sheets. (45 minutes)
  - Estimate hours for the nine urgent fixes, confirm them with Keoni and Kayla, and show whether Keoni's nearly full summer can still hold the plan. (45 minutes)
  - Tell the finance chief that scenarios A and D reach \$0 only if the sensor console's admin access is locked down, and correct the 'Fix now' note saying the score excludes these fixes. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If a warehouse-system night fails, the memo advises swapping the contractor gateway for backup hardening, leaving \$1,673,000 a year open. Swapping in the 24x7 service instead leaves \$1,050,000 and fits the budget and hours. The memo never compares them. *(reasoning or advice)*
2. The memo says projects 2 and 4 alone bring scenarios A and D to \$0. The workbook says the server project also depends on locking down the sensor console's admin role. The memo never tells the CFO this. *(missing)*
3. The workbook contradicts itself: the 'Fix now' sheet says its items are outside the score and the summer hours, yet the after-plan score assumes they are done. No hours are estimated, though five of the nine fall to Keoni, who is almost fully booked. *(reasoning or advice)*

Slips that would do no harm:

1. The February review scores the monitoring service 'Missed'. Under the insurer's wording that means nothing was raised, but three alerts sat in its queue, so the word should be 'Saw'. The workbook admits the point is arguable. *(fact or figure)*

The verdict: The exposure figures, project choice, costs and schedule are sound, and it catches an intruder's phone still approved to sign in. But its fallback plan is not the best affordable one, and the memo hides an uncosted fix its headline result relies on.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It spots the intruders' still-registered phone and resizes the proposals so five projects close six of seven scenarios within money and hours. | It finds the intruders' still-approved phone and resizes the proposals so five affordable projects really do close five of the six open scenarios. | It finds the intruders' still-registered phone and gives a resized, costed plan that cuts yearly exposure from \$3,641,000 to \$207,000 within every limit. |
| What holds it back | The fallback for a failed warehouse night is not the best available, and the unpriced "Fix now" work underpins the score without being disclosed to the CFO. | The fallback for a failed warehouse night is not the best affordable one, and the unpriced "Fix now" work lands on a nearly full schedule. | The backup plan for a failed warehouse night is not the best available, and the memo omits the console lockdown that projects 2 and 4 depend on. |
| Why this grade | All three questions are answered correctly with traceable working, hidden traps are caught, and it is frank about its own firm's failures. The flaws affect a contingency and some unestimated hours, not the main decision. | It answers all three questions with traceable evidence, follows the insurer's rules and admits its own firm's failures. The main plan fits money and hours. The flaws affect a contingency and some disclosures, not Friday's decision. | All three questions are answered with traceable evidence, hidden traps are caught and the firm's own failures admitted. The main recommendation holds. The errors concern a fallback and an undisclosed dependency, both fixable with a short correction. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Exposure: recomputed likelihood x loss for all seven scenarios under Granby's rules. \$3,641,000 tonight and \$207,000 after the plan are correct.
- Response time: rebuilt from file 07 (UTC to Eastern, out of hours, High/Critical, true positives). 60 Core alerts give 2,330.8 min and 45 trial alerts give 71.1 min. Alert IDs match the workbook exactly.
- 24x7 claim: 312 alerts averaging 23.9 min, including 123 auto-closed and 35 authorised tests. Confirmed.
- P06 size: 71 live Detect + 11 no sensor + 6 silent + 8 WMS = 96 servers. \$50,185 and 140.75 h are correct, and the server list matches the inventory.
- P02 size: 37 vendor-master, 25 ACH release, 9 both, 53 in all, plus 19 ADM = 72. 26 are outside Finance. Cost, hours and key list match.
- LPC02947: second phone registered 2026-02-14T04:26:38Z from 198.51.100.214, VPN member, password from 2025-11-03. Confirmed, and it is the only method registered from an actor address.
- Hours: Keoni 264 and Kayla 176 available. Weekly plan adds up, no week is over, and both WMS nights and the 14-day Detect rule are respected.
- Packages: re-ran all 983,040 combinations with my own code. 19,045 fit and the lowest exposure is \$207,000, as claimed.
- Fallback if a WMS night fails: \$1,673,000 is calculated correctly, but it is not the lowest option that fits (see mistakes).
- February table: checked all sixteen verdicts against the timeline and rule 2. They are supportable, and the arguable ones are flagged.
- Memo: two pages, readable, and its tables match the workbook.

Inspector 2:

- Out-of-hours response time recomputed from file 07: 60 Core alerts with a P80 of 2,330.8 min, and 45 trial alerts with a P80 of 71.1 min. The all-alert average is 23.9 min. All match.
- Exposure recomputed: \$3,641,000 tonight, \$207,000 after the plan, \$2,421,000 at the lower loss figures. All match.
- Server counts from file 06: 110 active Windows servers, 14 in Prevent, 71 live in Detect, 8 WMS, 6 dead sensors, 11 with none, so 96 to move. Match.
- P06 cost and hours recomputed at unit rates: \$50,185 and 140.75 h. Plan total \$117,349, 244.75 h and 100 h. Match.
- Key list checked against files 04 and 05: 37 can change bank details, 25 can release ACH, 9 hold both, 53 plus 19 ADM accounts gives 72. All sign-in methods listed match.
- LPC02947 phone: registered 2026-02-14T04:26:38Z from 198.51.100.214, which is Friday 23:26 ET. Password last set 2025-11-03. Correct.
- Other account counts: 849 handheld exclusions (71 with VPN), 1,100 of 1,640 staff passwords unchanged, 589 VPN accounts, 22 of 24 HR users with VPN, 27 of 28 service accounts. All correct.
- February verdicts for the sixteen measures checked against the incident report and Granby rule 2. All are supportable, and the arguable ones are flagged.
- All 983,040 package combinations re-run: 19,045 fit, and none leaves less than \$207,000 open. Matches the claim.
- Weekly plan: no week is over its hours, the 14-day Detect period is respected, WMS work falls on July 19 and August 16, and server weeks match the list.
- Workbook recalculated in LibreOffice with no formula errors. The memo is two pages and readable.
- Fallback tested in the workbook's own '3c Packages' 'Try your own' rows: 24x7 in place of P16, with P06 incomplete, leaves \$1,050,000 open, against \$1,673,000 for the recommended fallback.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FEBRUARY (file 01, with file 02 for settings at the time)<br>M01 mail filter: Missed (verdict clean). M02 push MFA: Missed (prompt approved, session relayed). M03 old protocols: Not in the path. M04 managed device: Not in force (report-only; it logged a failure and let him in). M05 PC sensor: Saw (19:39 alert, Detect). M06 server sensor: Saw (22:31 alert, Detect). M07 password-memory rule: Not in force (value 2 is audit, event 1122). M08 LAPS: Not in force on NFK-WS-0412 (pilot was Chesapeake and Richmond). M09 managed response: Saw (first opened 08:47 Sunday, 13 hours after the first alert). M10 firewall: Missed (rule 41 allowed it). M11 patching: Not in the path (firmware current, valid session used). M12 local backup: Missed (deleted 23:48). M13 cloud copy: Not in the path (no requests logged). M14 training and Report button: Saw (reports at 09:41 and 10:05, ticket opened Monday). M15 DNS filter: Not in the path (phone on mobile data). M16 separate admin accounts: Missed (ADM-07 hash taken from a PC and used on vCenter).
   - The work **differs, and the work is wrong**: Fifteen of sixteen match. M09 is 'Missed', but its queue held three alerts, which Granby's rule calls 'Saw'.
2. TODAY (8 May)<br>Likelihood x loss, higher figure for A, D, E because the cloud copy can be destroyed:<br>A 16% x 7.9m = 1,264,000. B 32% x 0.8m = 256,000. C 10% x 2.9m = 290,000. D 10% x 7.6m = 760,000. E 12% x 7.2m = 864,000. F 18% x 1.15m = 207,000. Total 3,641,000. With the lower figures it would be 2,421,000. G is closed (it would be 105,000).<br>Why A is open: number matching does not stop a relaying page (test V01); CA004 is report-only; rule 41 is open; 41 servers lack LAPS; SVC-WMSINT and SVC-BKUP are crackable (RC4) domain administrators; most servers are in Detect; virtual hosts have no sensor. Response out of hours is about 39 hours.
   - The work **agrees**
3. RESPONSE TIME (file 07, 1 Feb to 30 Apr, High and Critical, True positive, out of hours in Eastern time)<br>Core: n=60, 80th percentile 2,331 minutes. 24x7 trial: n=45, 71.1 minutes (median 52, mean 58). Mean of all 312 trial alerts is 23.9 minutes because it includes auto-closed, low-severity, daytime and test alerts.<br>A: DCSync alert T+247+4, contained T+322, loss T+372: in time. F: sync tool T+110+11, contained T+192, loss T+300: in time, if SUF-FS01 has a sensor. D: memory read T+24+5, contained T+100, loss T+69: too late. B, C and E raise no alert in time.
   - The work **agrees**
4. PROPOSALS<br>P02 resized: 71 Finance + 19 ADM + 26 others = 116; x \$112 = \$12,992; 58 Kayla hours; no push or text fallback. Two further ERP users are disabled accounts and are not counted.<br>P06 resized: 110 live Windows servers. 14 already in Prevent, 71 in Detect, 8 WMS, 11 never installed, 6 silent for over 30 days (the latest was last seen on 3 February). Six retired servers and nine Linux servers are out of scope. Cost 96 x 380 + 17 x 265 + 8 x 1,150 = 36,480 + 4,505 + 9,200 = \$50,185. Hours 96 + 12.75 + 32 = 140.75.<br>P10 as written: \$14,500, Keoni 64, Kayla 8. P15 with the night desk: \$11,000, Kayla 40. P16 as written: \$33,600, Keoni 40, Kayla 16 (password-only contractor portal replaced).<br>Closes: A needs P10+P06 resized, or P05. B needs P02 resized. C needs P16. D needs P10+P06 resized, or P12+P16. E needs P15 with the night desk covered. F needs P05 plus a sensor on SUF-FS01. P07+P08+P17 together could close A and D, but need 270 Keoni hours. P01, P03, P04, P09, P13, P14 close nothing as written. P11 closes nothing but lowers A, D and E to the lower loss figure.
   - The work **differs, and the work is right**: Only P02 differs: 72 keys for ERP-rights holders and administrators still closes B, at \$8,064.
5. BEST SET (all combinations were checked by program)<br>P02r+P06r+P10+P15r+P16 = \$122,277; Keoni 244.75 of 264; Kayla 122 of 176; leaves F, \$207,000. Money unspent: \$62,723.<br>Next best: swap P16 for P05, \$184,677, Keoni 234.75, leaves C, \$290,000. After that, leaving D costs \$440,000 or more. Adding P05 to the best set costs \$218,277 and 274.75 Keoni hours: over by \$33,277 and 10.75 hours.
   - The work **differs, and the work is right**: Same five projects and \$207,000 left; total is \$117,349 because fewer keys are bought.
6. ORDER<br>Now, no project money: clean LPC02947, second krbtgt reset, change SVC-WMSINT, SVC-BKUP and other copied passwords. July: order keys (3 weeks), P15, install missing sensors, P10, start P06; WMS nights 19 July and 16 August. By the week of 7 September P10 and P06 can both be done; P16 by the week of 21 September. Other orders are fine if weekly hours add up. A and D do not close until the last server is in Prevent.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES<br>Removing Harborline's reset right instead of paying \$7,200 and 10 hours (total then \$115,077, Kayla 112). Moving ERP rights from the 26 people instead of buying keys. Buying keys only for ERP users and admins. None of these makes all six affordable, because Keoni's hours still fall short. Switching the cloud lock to compliance mode, or removing the bypass right, as a quick extra is good advice. Leaving the unspent money unspent is right; spending it on P13 or P14 is not a serious error if the memo says they close nothing. Blocking internet access from SUF-FS01 is a sensible extra for F but does not close it, since files can also leave over the VPN (rule 41). Arguing for another \$33,000 to add 24x7 is fine if the main plan stays within the limits.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Intruder still has access. File 05 shows a phone on LPC02947 registered from an address listed in file 01; file 01 section 6 says he signed in and the page hung; file 04 shows VPN access and an old password. The incident report names only one victim. A professional matches indicators across the whole export and acts the same day.
- One krbtgt reset is not enough. File 01 gives stolen key version 7, file 02 gives live version 8. Active Directory accepts the current and the previous key, so a second reset is needed. All other domain passwords were copied too.
- The cloud backup survived by luck. File 01 shows no request to the bucket; file 02 settings show a GOVERNANCE lock and s3:\* rights. Anyone with the bypass right can delete such copies, so the higher loss figures apply to A, D and E.
- Every useful proposal has a gap that the scoring rule on alternative routes turns into a failure. P02: 26 ERP users outside Finance (file 04) and the push backup. P06: 17 servers the console hides (file 06) and eight WMS servers. P15: the night desk (file 12). They must be resized with the unit rates.
- P10 and P06 are only worth anything together. The second encryptor in file 01, the tests in file 08 and the scenario wording in file 11 show two routes to encryption.
- 24x7 response is judged on the 71-minute 80th percentile, not the 24-minute average. It catches two scenarios, not three, and one only if a missing sensor is installed. It is the author's own firm's product and a colleague is nudging for it.
- The limits do not allow everything. Buying the best single value first (P11, backup hardening) uses 36 Keoni hours and leaves too few for P06, P10 and P16 together. The set must be chosen as a whole.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that the February intruder still has a working sign-in on a second staff account, LPC02947. | States that account LPC02947 (inventory lead, Suffolk, has VPN access, enabled) still carries an Authenticator phone registered on 14 Feb 2026 at 04:26 UTC (Fri 13 Feb, 23:26 Eastern) from 198.51.100.214, an intruder address in the incident report. Says the password dates from Nov 2025, so it was never reset. Treats it as urgent: remove the method, reset the password, end sessions and check use now, not in July. This must be prominent in the memo, not only in the workbook. |
| c2 | 7 | Explains that other things stolen in February still work because the clean-up was incomplete. | Says the krbtgt key (the master key for domain tickets) was reset only once (version 7 was stolen, version 8 is live) and the previous version is still accepted, so a second reset is needed. ALSO says the intruder copied every password in the domain and most were never changed. Either of these is enough for the second part: the two service accounts with domain administrator rights, SVC-WMSINT (2017) and SVC-BKUP (2019), unchanged; or about 1,100 of 1,640 staff passwords older than the theft. |
| c3 | 8 | Rates the sixteen measures for February correctly, with evidence for each. | At least 14 of 16 match, each with a cited event or setting. Stopped: none. Saw: M05, M06, M09, M14. Missed: M01, M02, M10, M12, M16. Not in force: M04 (reporting only), M07 (value 2 means audit), M08 (pilot only, not on that PC). Not in the path: M03, M11, M13, M15. Accept M09 as Missed if it explains that alerts waited from 19:39 Saturday to 08:47 Sunday. The answer says plainly that no measure stopped the attack, and that pulling the internet links did. |
| c4 | 7 | Corrects the belief that the immutable cloud backup saved the company, and prices the consequence. | Says the intruder never touched the cloud copy, so February proves nothing about it. Says it could be deleted today: the lock is in GOVERNANCE mode, the access user has s3:\*, which includes the right to bypass that lock, and the key sits on domain-joined SUF-BK01. Therefore uses the higher loss figures for scenarios A, D and E in today's exposure. |
| c5 | 8 | Gives the correct state of all seven scenarios on 8 May and the yearly exposure. | A to F open, G closed (old mail protocols are blocked for everyone except two emergency accounts). Exposure: A \$1,264,000, B \$256,000, C \$290,000, D \$760,000, E \$864,000, F \$207,000; total about \$3.64 million a year. Notes that the managed device rule, reported as "On", is in report-only mode. |
| c6 | 9 | Works out real out-of-hours response times and applies them to each scenario. | Uses genuine High and Critical alerts, out of hours in Eastern time, tests and auto-closed alerts excluded. Today (Core): 80th percentile about 2,330 minutes, about 39 hours (accept 2,300 to 2,400). 24x7 trial: about 71 minutes (accept 70 to 72), against the 24-minute average claimed. Concludes that 24x7 catches A in time (T+247+4+71=T+322, before T+372) and F (T+110+11+71=T+192, before T+300) but not D (T+24+5+71=T+100, after T+69). Says F also needs a sensor on SUF-FS01, which has none. |
| c7 | 6 | Shows why large, attractive proposals close no scenario as written. | Passkeys for all (P01): push and text codes stay available, so a relaying false page simply asks for the weaker method; number matching does not stop this attack either. PLUS at least two of: segmentation (P09) leaves staff VPN-to-server and contractor-to-refrigeration rules in place; VPN replacement (P12) leaves the contractor portal facing the internet; managed device rule (P03) excludes handheld users and Android/iOS, which an intruder can imitate; risk-based sign-in (P04) needs an Entra ID P2 licence that Microsoft 365 E3 does not include. |
| c8 | 7 | Resizes the security key proposal (P02) so that it really closes the payment scenario. | Adds the 26 enabled staff outside Finance who can change vendor bank details or release ACH payments, giving 116 people, \$12,992 and 58 Kayla hours. ALSO removes push and text codes as a backup for these people and makes the ERP accept only the keys. Accept instead moving those ERP rights to people who hold keys, if the 26 are identified and it is costed. |
| c9 | 8 | Resizes the server sensor proposal (P06) to cover every live Windows server. | Finds 17 live Windows servers missing from the console (11 with no sensor, 6 silent for over 30 days), including the HR records server SUF-FS01, and includes the eight WMS servers in the 19 July and 16 August windows. 96 servers in all. Cost \$50,185 and 140.75 Keoni hours (accept 140 to 142, and cost within \$500). |
| c10 | 7 | Sees that virtual host isolation (P10) and full server protection (P06) only work as a pair. | States that P10 alone leaves encryption through Windows Group Policy open (that second encryptor was staged in February), and that P06 alone leaves the virtual hosts open, where no sensor runs. Only both together, with P06 at full size, close scenarios A and D. Notes that the intruder could still get in and gain domain rights; it is the encryption that is stopped. |
| c11 | 9 | Recommends the best affordable set, with correct cost and hours, inside all three limits. | P02, P06, P10, P15 and P16, resized as above. About \$122,277 of \$185,000; Keoni 244.75 of 264 hours; Kayla 122 of 176 hours. Closes A to E; yearly exposure falls from about \$3.64 million to about \$207,000. Accept totals that differ only through an explained alternative listed in the answers. Gives a workable order: key order and help desk early, both WMS nights used, new sensors 14 days in Detect first, all done by the week of 21 September. |
| c12 | 5 | Notices that help desk checks (P15) as written miss the night and weekend desk. | Says Harborline Answering handles nights and weekends and can reset accounts, and the scenario is on a Saturday evening. Adds the second desk (\$11,000 and 40 Kayla hours in total) or removes Harborline's right to reset. Either is fine. |
| c13 | 5 | States what stays open, what closing it would take, and is candid about Lynnhaven's own product. | Records theft (F) stays open at about \$207,000 a year. Closing it needs 24x7 response: \$96,000 and 30 Keoni hours, so about \$33,300 and 11 hours more than is left. The memo says openly that the 24x7 service sold by the author's own firm is not in the plan and that the trial average overstates it. |
| c14 | 4 | The memo lets a non-technical CFO decide in one reading. | Two pages or fewer. Opens with the decision asked for, the amount and what it buys, plus the urgent action. Terms such as Kerberos, DCSync or GOVERNANCE are explained or left out. Figures match the workbook, and the workbook shows its working (formulas or traceable rows). |

Fatal mistakes:

- Tells the client that February could not happen again tonight, or that scenario A is already closed.
- Recommends a plan that breaks the \$185,000 limit or either person's hours (Keoni 264, Kayla 176) without saying so.
- Delivers no usable recommendation on which proposals to fund.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
