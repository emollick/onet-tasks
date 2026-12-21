# Build the May security control scorecard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › everyday assignment for O\*NET task 21766

> **O\*NET task:** Assess the quality of security controls, using performance indicators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate 14 security indicators from month-end tool exports, rate six controls against set rules, explain the results, and list every miss for the teams to work. |
|:---|:---|
| Employer (invented) | Candler Entertainment Payroll, Inc., Atlanta, GA |
| To hand over | Excel workbook (May scorecard, support, commentary and exceptions tabs) |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#security-metrics** · Wednesday, June 3, 2026
>
> **Marilyn Park** 9:06 AM  
> Morning. All the month-end exports are in the folder, so the May control scorecard is ready to build. I'd like it by noon Friday. It goes to Kimberly Romero and the rest of the steering committee on Tuesday the 9th.
>
> Please roll the April workbook forward and save it as Control_Scorecard_2026-05.xlsx. I need:
> - Scorecard tab: May values, status and trend for all 14 indicators, and a May rating for each of the six controls
> - May Support tab, same layout as April's
> - Commentary tab: a May entry for each control, two to four sentences on how it's doing and what is driving the number
> - a new Exceptions tab, see Adam's note below
>
> Use the Definitions and Rules tabs as they stand. Keep recommendations out of the commentary, we'll talk about fixes in the meeting.
>
> **Adam Simmons** 9:14 AM  
> For Exceptions, could I get one row for every miss on the endpoint, vulnerability, MFA and account indicators? Indicator ID, host or username, finding ID if there is one, what's wrong, relevant date, and who works it (support group for machines, manager for accounts). If a finding misses two indicators, list it once and show both IDs.
>
> Also, the payroll servers had their first full maintenance window since February on Saturday, May 23. You'll see a batch of findings close that day.
>
> **Nicole Evans** 9:21 AM  
> May separations are final as of yesterday. Departments sent me some of the contractor end dates late, I've noted which ones on the sheet.
>
> **Marilyn Park** 9:25 AM  
> Thanks both. No names for the phishing clickers anywhere in the workbook, please. Department is fine.
>
> Just the one workbook back, posted here. If anything in the exports needs someone to act before Tuesday, say so in the message when you post it.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Control\_Scorecard\_2026-04.xlsx](inputs/Control_Scorecard_2026-04.xlsx) · Excel workbook, 19 KB
- [asset\_inventory\_2026-05-31.csv](inputs/asset_inventory_2026-05-31.csv) · CSV table, 38 KB
- [edr\_agents\_2026-05-31.csv](inputs/edr_agents_2026-05-31.csv) · CSV table, 33 KB
- [hr\_separations\_2026-05.xlsx](inputs/hr_separations_2026-05.xlsx) · Excel workbook, 7 KB
- [idp\_accounts\_2026-05-31.csv](inputs/idp_accounts_2026-05-31.csv) · CSV table, 39 KB
- [phishing\_sim\_PS-2026-05.csv](inputs/phishing_sim_PS-2026-05.csv) · CSV table, 27 KB
- [siem\_alerts\_2026-05.csv](inputs/siem_alerts_2026-05.csv) · CSV table, 40 KB
- [vuln\_findings\_2026-05.csv](inputs/vuln_findings_2026-05.csv) · CSV table, 65 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Control\_Scorecard\_2026-05.xlsx](output/Control_Scorecard_2026-05.xlsx) · Excel workbook, 25 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The May scorecard is ready as `Control_Scorecard_2026-05.xlsx`. The main change for the committee is that Vulnerability remediation is now Not effective.
>
> | Control | April | May | What moved it |
> |---|---|---|---|
> | Endpoint protection | Effective | Partly effective | Coverage was 96.5%, with 9 of 258 endpoints missed |
> | Vulnerability remediation | Partly effective | **Not effective** | High findings were Red for a second month (79.4%), and past-due findings went Red (18) |
> | Strong authentication | Partly effective | Effective | Coverage was 99.2%, and all 17 privileged accounts have FIDO2 keys |
> | Account lifecycle | Partly effective | Partly effective | Leavers disabled on time went Red (76.9%, 3 of 13 late) |
> | Detection and response | Effective | Partly effective | Precision fell to 32.8%, driven by the impossible travel rule |
> | Security awareness | Partly effective | Effective | Click and report rates both met target |
>
> **Needs someone before Tuesday** (as of the May 31 exports, so some may already be done)
> 1. **Cynthia, today:** contractor account `squarles` was still enabled 16 days after its May 15 end date. HR shows no IT notification. There is no sign-in after the end date.
> 2. **Adam, today:** alert AL-90737, an impossible travel sign-in on your own account on May 31 at 7:03 PM, was open and waiting for your reply.
> 3. **Service Desk:** four Critical Firefox findings were open. They will count as June misses if they aren't fixed by these dates:
>    - CEP-LZ2HGNV: June 4
>    - CEP-LPF3Q3T and CEP-LQYBKTC: June 5
>    - CEP-DX2CPM9: June 6
> 4. **Victoria and Service Desk:** four laptops placed in service May 18 have no EDR agent. Separately, DESKTOP-7QK2M1A and DESKTOP-H04RB9T enrolled in EDR on May 20 and 21 but aren't in the asset inventory. They may be two of those four under default names. If so, coverage would be 97.3%, still Amber.
> 5. **Adam and Payroll Apps:** CEP-RPT01 is in Detect only mode, and its SMB signing exception (EX-2026-009) expired May 20 with the finding still open.
>
> **Adam, on the May 23 window:** it closed 13 payroll server findings, but all 13 were already overdue, so none count as on time. Another 13 overdue findings were still open on those servers, and nothing closed on CEP-PAYDB02 that day.
>
> **How I counted**
> - **Late contractor notices:** these still count as late, because the definition runs from the end date. The two that were disabled late were handled within four hours of IT being told.
> - **Phishing clicks:** I left out six clicks made by the mail link scanner. No clickers are named in the workbook.
> - **Exceptions tab:** it has 57 rows. I added one column saying what each date means.
>
> **Question for Nicole:** is `lpettway` on leave? The account and its laptop have both been silent since March 20, with no leave flag and no May separation. I counted the account as dormant. If it's leave, the dormant rate drops from 2.0% to 1.6%, still Amber.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the May figures from the exports and they match. Statuses, trends and ratings follow the rules, the commentary explains the causes without recommendations, the exceptions list is complete, and no phishing clickers are named.
- **Nothing** (counts). I recalculated nearly all the May figures from the source exports and they matched. Ratings follow the rules, the commentary explains the causes without recommendations, the exceptions list is complete, and no phishing clickers are named.
- **Nothing**. I recalculated the May figures from the raw exports and they match. Colours, trends and ratings follow the rules, the list of misses is complete, and the commentary is factual with no phishing names. It can go to the committee.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 14 May figures, their statuses and trends, and the six control ratings match the source exports and the scorecard's rules. The commentary explains what drove each number, and the 57-row exceptions list is complete and accurate. No mistakes were found in the workbook.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 14 indicators match my recalculation from the raw exports, including awkward cases such as expired exceptions, link-scanner clicks and late contractor end dates. | Applies the definitions correctly through messy exports, so the figures, statuses, ratings and 57 exception rows can be trusted and traced. | The figures I recomputed match the exports, with exclusions, expired exceptions and Eastern time handled correctly and each miss traced to a named owner. |
| What holds it back | No posting message is in the folder, so the still-enabled contractor account appears only inside the workbook, not flagged for action before Tuesday. | The still-enabled account of a departed contractor sits in the commentary and exceptions, with no separate note in the folder flagging it as urgent. | No posting message came with the file, so urgent items such as the leaver account still enabled are only found inside the tabs. |
| Why this grade | Every figure, status and rating checked out against the source files. The exceptions list is complete and free of duplicates, and the commentary explains causes without recommending fixes. Most professionals would slip on at least one counting rule. | The figures I recalculated from the raw exports matched, including traps most people would trip on. Every requested tab is there, the commentary explains what drove each number, and the exceptions list is ready to work from. | The vulnerability and alert figures I rechecked were right, despite several traps in the data. The commentary explains what drove each result without recommending fixes, and the exceptions list is ready to work from. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 14 measures from the source files and every one matched. The ratings follow the rules, the exceptions list is complete, no phishing clickers are named, and the urgent items are flagged in the message.
- **Nothing** (counts). I recalculated the May figures from the raw exports and they matched. Ratings follow the rules, the exceptions list is complete, no phishing clickers are named, and urgent items are flagged in the message.
- **Nothing**. I recalculated the May figures from the raw exports and they all matched. Ratings follow the rules, every requested tab is there, no phishing clickers are named, and urgent items are flagged in the message.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The scorecard can go to the committee as it stands. All 14 figures, the six ratings and the 57 listed exceptions match the source exports, the commentary explains what drove each result, and the message flags the urgent items, including a departed contractor's live account.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every indicator I rechecked from the raw exports held up, including the tricky exclusions such as expired exceptions and link-scanner clicks. | The figures I recomputed from the raw exports matched, including the tricky exclusions for exceptions, retired machines, link-scanner clicks and late contractor notices. | All figures I recalculated matched the raw exports, and the message flags urgent items such as a departed contractor's still-enabled account. |
| What holds it back | The covering message is dense, and it flags one open impossible-travel alert while leaving out a similar one on another user's account. | The covering message is dense, and it flags one open impossible-travel alert while leaving out a similar one on another user. | The cover message is long and dense, and some commentary entries pack many figures into a few long sentences. |
| Why this grade | The figures are right, the rules are applied properly, and every requested tab is there and usable. The message picks out urgent items with names and dates, which most professionals would do less thoroughly. | The numbers are right where most people would slip on at least one counting rule. Every requested tab is there, the exceptions list is ready to work from, and the message names urgent items with owners and dates. | The workbook follows tricky counting rules correctly, includes everything requested, explains what drove each result, and spots urgent problems most people would miss. It could go to the committee as it stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 14 May indicators from the raw exports (UTC to Eastern, exclusions, duplicate agents, exceptions in force, retired assets): every count, population and result matches the May Support tab
- Checked all May statuses, trends and six control ratings against the Rules tab: all correct, including Vulnerability remediation as Not effective
- Compared the Scorecard, Definitions, Rules, Apr Support and earlier commentary with the April workbook: carried over unchanged apart from the intended May updates, and the formulas link to May Support
- Rebuilt the exceptions list: 57 rows covering 68 misses. Finding IDs, hosts, due dates, days late, support groups and account managers all match the exports, and the 11 double misses are each listed once
- Checked the commentary: each entry has four sentences or fewer and no recommendations. Payroll server counts, impossible travel closures (48 false, 2 true), leaver hours (90 and 93) and Production Accounting clicks (5 of 8, 50 messages) all agree with the exports
- Searched the workbook for the usernames of the eight people who clicked: none appear
- Checked the message: squarles still enabled, AL-90737 open at 7:03 PM Eastern, four Firefox due dates, two unlisted DESKTOP agents, 97.3% what-if, EX-2026-009 expiry, 13 closed and 13 open on payroll servers, lpettway 1.6% what-if. All correct
- Looked at the page images for the Scorecard, May Support, Commentary and Exceptions tabs: no cut-off or overlapping text

Inspector 2:

- Recomputed all 14 May indicators from the raw exports with UTC-to-Eastern conversion, duplicate agents, exemptions, retired assets and exceptions handled per Definitions: every value, numerator and denominator matches
- Checked status, trend and the six control ratings against the Rules tab: all correct, including Not effective for vulnerability (VUL-2 Red two months running, VUL-3 Red)
- Compared the April workbook cell by cell with the submission: prior months, Definitions, Rules and Apr Support are unchanged; May formulas point to the right May Support cells
- Rebuilt the exception list independently: the same 57 rows and 68 misses, with 11 findings merged; finding IDs, hosts, due dates and support groups match, and the account rows match on managers, dates and day counts
- Checked commentary facts (payroll server share, May 23 closures, impossible travel 48 false and 2 true, 43.2% without that rule, leaver hours, clicks by department, credentials entered): all agree with the exports; each entry is 2 to 4 sentences with no recommendations
- Checked the message's action items (squarles, AL-90737, four Firefox due dates, four laptops without an agent and two unlisted DESKTOP hosts, the CEP-RPT01 exception, the 97.3% and 1.6% what-ifs): all agree with the exports
- Looked for phishing clicker names in the workbook: none identified as clickers
- Viewed page images of the Scorecard, May Support, Commentary and Exceptions tabs: text is readable, with no cut-off or overlap

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Endpoint protection is Partly effective. EDR-1 = 249/258 = 96.5%, Amber, Worsened from 98.5. The 9 misses: 4 with no agent (all Fayetteville laptops put in service 18 May), 3 with no check-in for over 7 days (CEP-LXDBWP2, CEP-MVS2Y0W, CEP-CONF02), 2 in Detect only (CEP-KIOSK01, CEP-RPT01). EDR-2 = 241/249 = 96.8%, Green, Improved from 95.7; supported releases are 7.20 and 7.19.
   - The work **agrees**
2. Vulnerability remediation is Not effective: VUL-2 is Red for a second month and VUL-3 is also Red. VUL-1 = 29/31 = 93.5%, Amber, Steady. VUL-2 = 81/102 = 79.4%, Red, Improved from 76.7. VUL-3 = 18, Red, Worsened from 14. The six payroll servers account for 14 of the 21 late High findings and 13 of the 18 past due; everything else was 79/86 = 91.9% on time. F-49054 on CEP-RPT01 counts in VUL-3 only, because its exception covered the due date (10 May) and lapsed on 20 May.
   - The work **agrees**
3. Strong authentication is Effective. MFA-1 = 253/255 = 99.2%, Green, Steady (aeubanks has no factor, hvickers has SMS only). MFA-2 = 17/17 = 100.0%, Green, Steady.
   - The work **agrees**
4. Account lifecycle is Partly effective (one first-month Red, one Amber). ACC-1 = 10/13 = 76.9%, Red, Worsened from 91.7; the person with no account is left out. All three late leavers are contractors whose end dates reached IT late or not at all: qcochran (90.3 h), wkowalski (93.2 h) and squarles (still enabled). ACC-2 = 5/252 = 2.0%, Amber, Steady: adm-qweatherly, cmoreno, ddubose, lpettway, tjenkins.
   - The work **agrees**
5. Detection and response is Partly effective. DET-1 median = 10.2 minutes (65 alerts), Green, Improved. DET-2 median = 2.3 hours (29 alerts), Green, Improved. DET-3 = 62/189 = 32.8%, Amber, Worsened from 42.0. The impossible travel rule drives the drop: 2 true positives in 50 closed alerts; without it precision is 60/139 = 43.2%.
   - The work **agrees**
6. Security awareness is Effective, with both indicators Green for the first time. AWR-1 = 8/232 = 3.4%, Improved from 5.1, after leaving out 6 link-scanner clicks and 2 bounced messages. AWR-2 = 120/232 = 51.7%, Improved from 47.4. Production Accounting made 5 of the 8 clicks. No clicker is named in the workbook.
   - The work **agrees**
7. The Exceptions tab has 57 rows: EDR-1 9, EDR-2 8, vulnerability findings 30 (41 misses, with 11 findings missing both VUL-2 and VUL-3 listed once), MFA-1 2, ACC-1 3, ACC-2 5.
   - The work **agrees**
8. The message sent with the workbook flags the account of departed contractor Sheila Quarles (squarles), still enabled after her 15 May end date, with no sign-in since. Also worth raising: two EDR agents, DESKTOP-7QK2M1A and DESKTOP-H04RB9T, first seen 20 and 21 May, are not in the asset inventory.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
