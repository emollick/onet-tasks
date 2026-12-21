# Prepare rules of engagement for a penetration test

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21763

> **O\*NET task:** Test the security of systems by attempting to gain access to networks, Web-based applications, or computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Complete the rules of engagement, target list and day-by-day schedule for an authorized December penetration test of a food company's headquarters and two plants. |
|:---|:---|
| Employer (invented) | St. Francis Valley Foods, Inc., Jonesboro, AR |
| To hand over | Completed rules of engagement (Word) and target list and test schedule workbook (Excel) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Austin Delgado, Senior Penetration Tester  
> **From:** Theresa Hussain, Manager, Security Testing  
> **Date:** Monday, November 9, 2026  
> **Subject:** Rules of engagement and test schedule for the Q4 penetration test (STR-2026-041)
>
> Austin,
>
> You are leading the Q4 internal and external test, November 30 through December 18. Before anyone touches a system we need signed rules of engagement, a target list and a schedule. Please prepare all three. I take them to Janet Lawson and the system owners for signature on Thursday, November 19, so I need them by end of day Monday, November 16.
>
> Please hand over:
>
> 1. **Rules of engagement (.docx).** Fill in our form IS-114 completely, so it is ready to sign. Leave only the signatures and signing dates blank.
> 2. **Target list and schedule (.xlsx).** This is one workbook with Attachments A and B, as the form describes. Attachment A lists every asset and web application in the test, with the type of test and any restriction. Include the sheet of assets left out, with the reason for each. Attachment B shows who tests what on each day, with planned hours against hours available.
>
> What is in and out is in Bobby Mendoza's test request. Work from the November 6 CMDB export and Astrid Rivera's application register. Use our planning rates for the hours. The testers are you, Ngozi Simpson and Ingrid Munoz, and your available hours are in the availability file. Put your own name on the form as preparer and call it version 1.0.
>
> The schedule has to respect the operations calendar and the conditions Tallgrass set for the grower portal. Everything in the test has to fit by Thursday, December 17, because Friday the 18th is for clean-up. I have checked the totals and there is room.
>
> Lisa Cooper and Astrid will read this closely and neither is a security person, so keep the wording plain.
>
> Theresa
>
> **Files**
> - STR-2026-041_test_request.docx
> - IS-114_rules_of_engagement_template.docx
> - cmdb_export_2026-11-06.csv
> - web_application_register.xlsx
> - outside_host_permissions.pdf
> - operations_calendar_Q4_2026.xlsx
> - tester_availability_and_rates.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IS-114\_rules\_of\_engagement\_template.docx](inputs/IS-114_rules_of_engagement_template.docx) · Word document, 39 KB
- [STR-2026-041\_test\_request.docx](inputs/STR-2026-041_test_request.docx) · Word document, 40 KB
- [cmdb\_export\_2026-11-06.csv](inputs/cmdb_export_2026-11-06.csv) · CSV table, 22 KB
- [operations\_calendar\_Q4\_2026.xlsx](inputs/operations_calendar_Q4_2026.xlsx) · Excel workbook, 6 KB
- [outside\_host\_permissions.pdf](inputs/outside_host_permissions.pdf) · PDF, 7 KB
- [tester\_availability\_and\_rates.xlsx](inputs/tester_availability_and_rates.xlsx) · Excel workbook, 8 KB
- [web\_application\_register.xlsx](inputs/web_application_register.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [STR-2026-041\_Attachments\_A\_and\_B\_v1.0.xlsx](output/STR-2026-041_Attachments_A_and_B_v1.0.xlsx) · Excel workbook, 47 KB
- [STR-2026-041\_IS-114\_Rules\_of\_Engagement\_v1.0.docx](output/STR-2026-041_IS-114_Rules_of_Engagement_v1.0.docx) · Word document, 45 KB

STR-2026-041\_IS-114\_Rules\_of\_Engagement\_v1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="STR-2026-041_IS-114_Rules_of_Engagement_v1.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="STR-2026-041_IS-114_Rules_of_Engagement_v1.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> The rules of engagement and the target list and schedule workbook are ready for Thursday's signatures. Every item on form IS-114 is filled in, with only the signatures and signing dates left blank. I dated both files November 16.
>
> **What is in the test**
> - **Assets:** 91 of the 148 in the CMDB export are in. The other 57 are listed with reasons.
> - **Web applications:** 6 of the 10 in the register are in. HR Self-Service, Carrier Dock Scheduling, Intranet and Recipe Viewer are out.
>
> **Does it fit?** Yes. The work takes 175.25 hours against 213 available, and the last planned test is Wednesday, December 16. I checked the schedule against the operations calendar, the Tallgrass conditions and each tester's hours, and found no conflicts.
>
> The spare time is tighter than the totals suggest:
> - **Usable hours:** Of the 37.75 hours left over, 8.25 fall on plant days and can't be used for other work. That leaves 29.5.
> - **Timing:** All 29.5 hours fall on December 15–17, after the Paragould, grower portal and order system windows have closed. Sheet B2 shows what would move if any of that work runs over.
>
> **Please confirm before you circulate it**
> 1. **Are you the person who restarts testing after a stop?** The form asks for a name and the request doesn't give one. I put you, once the owner of the affected system agrees.
> 2. **Does Bobby agree that the mail gateway gets an external test?** His request limits appliances to discovery from inside, but also says every public address is tested from the internet. I included both.
> 3. **Are you comfortable with how Tallgrass platform weaknesses are handled?** Tallgrass doesn't want them shared until they are fixed. I wrote that, outside the test team, only you and Astrid are told, and they stay out of the report until then.
>
> **Rules I added to the form**
> - Testers work from single addresses and never scan whole ranges, because the plant controls firewalls sit among the office addresses.
> - Testers may change only records that belong to the test accounts.
> - Testing also stops if anything at a plant is disturbed or an employee account is locked out.
>
> **Still to happen**
> - **By November 23:** Astrid's team creates 30 application accounts and 2 domain accounts.
> - **December 4:** Austin emails Tallgrass its 24-hour notice. December 7 is a Monday, so it has to go on the Friday.
> - **Meridian:** Its two servers stay out until it sends a signed letter and everyone signs an amendment. Adding them would take about 16 of the 29.5 spare hours.
>
> Files are in output/:
> - STR-2026-041_IS-114_Rules_of_Engagement_v1.0.docx
> - STR-2026-041_Attachments_A_and_B_v1.0.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The form is complete, the target list matches the equipment records, and the schedule respects every closed period and fits the hours. Naming Astrid for business servers follows the request's own overlapping ownership; both contacts are listed and sign.
- **Nothing** (the middle answer). The form is complete, every system is sorted correctly, and the schedule respects all closures and hours. The differing server owner names follow the request's own overlap; both people sign and both numbers are listed.
- **Nothing**. The form is complete, all 148 assets are correctly sorted, and the schedule respects every closure and adds up. The two owner names reflect who runs the server versus the application; both sign, and either can act.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. In the target list's Owner column, change Astrid Rivera to Bobby Mendoza for the 27 on-site headquarters servers (rows 17 to 43), then check the names match the form's contact table.
- **10 minutes** (counts). In the target list's owner column, change Astrid Rivera to Bobby Mendoza for the 27 headquarters servers, and check it against the contact table in the rules document.
- **10 minutes**. In the target list's owner column, change Astrid Rivera to Bobby Mendoza for the 27 company-run headquarters servers, leave her two grower portal servers alone, and check against the form's contacts.

**Confirmed mistakes**

Mistakes that matter:

1. The target list names Astrid Rivera as owner of 27 headquarters servers. The request and the form make Bobby Mendoza the owner and contact for servers, so testers told to phone "the system owner" get two different names. *(fact or figure)*

The verdict: The form is complete, the right systems are in and out, and the schedule fits every blackout date and the hours available. One fault needs fixing before signature: the target list and the form disagree on who owns 27 headquarters servers.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every one of the 148 inventory records is correctly sorted in or out, and the day-by-day schedule respects every blackout, permission window and tester limit. | Every asset is accounted for, and the day-by-day schedule obeys every blackout, plant visit and Tallgrass condition, with hours that reconcile exactly. | All 148 assets are sorted correctly, and every required test hour fits a day-by-day schedule that respects each blackout, plant window and Tallgrass condition. |
| What holds it back | The target list names Astrid Rivera as owner of 27 headquarters servers while the form names Bobby Mendoza for servers, so testers could call the wrong person. | The target list names Astrid Rivera as owner of 27 headquarters servers, while the form tells testers to call Bobby Mendoza about servers. | The target list names Astrid Rivera as owner of 27 headquarters servers, while the form tells testers to call Bobby Mendoza about headquarters servers. |
| Why this grade | The form is complete and ready to sign, the target list matches the source records exactly, and the schedule fits with fallback plans. The mixed server ownership needs a quick fix but endangers nothing. | The form is complete and plainly worded, the scope is right, and the schedule fits every restriction with fallback plans. The conflicting server owner needs a quick fix before signing but does not undermine the plan. | The form is complete and ready to sign, the target list matches the records, and the schedule works with a fallback plan. The unclear server owner is a quick fix and puts no system at risk. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form is complete and plainly worded. Every system is correctly listed as in or out, the hours add up, and the schedule respects every closure and the outside host's conditions. It can go for signature.
- **Nothing** (counts). The form is complete, the target list matches the company's records, and the schedule respects every closed period and each tester's hours. The few judgment calls are sensible and openly flagged, so it can go out for signature.
- **Nothing**. Every form item is filled in, the system lists match the company's records, and the schedule respects every closed period, the outside host's conditions and each tester's hours. The few judgment calls are sensible and clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The form, target list and schedule are complete and agree with the source files: the right systems are in and out, every hour is accounted for, and no test breaks a blackout or hosting condition. Nothing was found wrong; open questions are flagged before signature.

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
| What it does best | Every asset, application and hour traces to the source files, and the schedule respects every blackout, plant window and hosting condition without a conflict. | Every asset, blackout date, vendor condition and tester hour reconciles, and the schedule shows what moves if any work runs over. | Target list, exclusions and day-by-day schedule match the source files exactly and respect every blackout, plant window and hosting condition. |
| What holds it back | A few rules Austin added, such as who restarts testing and who hears of Tallgrass weaknesses, still need confirming before signature. | A few judgment calls, such as who restarts testing and the mail gateway's external test, are already in the form and still need confirming. | A few choices, such as who restarts testing and the external mail gateway test, still need confirming before signature, and wide sheets print small. |
| Why this grade | The form is complete and ready to sign, the target list matches the inventory, and the schedule fits every restriction. It also plans for overruns and flags open decisions, which most professionals would not do this thoroughly. | The form is complete and ready to sign, the target list matches the inventory, and the schedule breaks no closure or vendor rule. It also explains the real spare time, which most people would miss. | The form is complete and plainly worded, all 148 assets are sorted correctly, and the hours add up. The schedule breaks no restriction and includes overrun plans. Most professionals would slip somewhere in this much cross-checking. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scope: applied the request's five exclusion rules in order to all 148 CMDB rows by script. Got 91 in and 57 out (30/7/13/3/4), the same assets and same reason codes as sheets A1 and A2.
- A1 and A2 details: compared tags, hostnames, addresses, site, class, system, environment and host with the CMDB export. No differences.
- Web applications: applied the 12-month and major-release rule and the host permissions. Same 6 in and 4 out; addresses, roles and dates match the register.
- Hours: recalculated at the planning rates. 68.25 internal + 26 external + 81 web = 175.25, against 213 available; 37.75 left, 8.25 of it on plant days, 29.5 usable, all on December 15-17. Matches.
- Schedule: every in-scope asset has exactly one internal block, and one external block if it has a public address. Target counts and hours per line are right.
- Schedule against the operations calendar, Tallgrass window, plant on-site rule, tester skills, leave, training and half days: no conflicts.
- Overrun table on B2: each fallback date is open for that system and the named tester has room.
- Workbook formulas and stored values: totals tie across Contents, A1, A3, B1, B2 and B3; the B3 differences are all zero.
- Rules of engagement against form IS-114: all standard wording kept, no brackets left, instruction paragraph removed, only signatures and dates blank.
- Names, titles, phone numbers, laptops, internal and plant addresses, permission references and Tallgrass terms: all match the inputs.
- Message claims: 30 application accounts (15 roles x 2), about 16 hours for Meridian, December 4 notice and December 16 last planned test all check out; the judgment calls are flagged for confirmation.
- Page images of both files: no unreadable or overlapping content that would hold up a reader.

Inspector 2:

- Rebuilt scope from the CMDB using the five exclusion rules in order: 91 in, 57 out (30/7/13/3/4). Every asset matches sheets A1 and A2 on tag, address, site, class and rule.
- Applied the 12-month and major-release rule to the application register: APP-01, 02, 03, 04, 05 and 09 are in; 06, 07, 08 and 10 are out. The submission matches.
- Recalculated hours at the planning rates: 68.25 internal + 26 external + 81 web = 175.25. Matches A1, A3, B1 and B3.
- Checked every asset in scope is scheduled once per test type and that target counts times rates equal the hours on each host-test line. No gaps or duplicates.
- Checked each schedule line against the operations calendar (month-end, payroll, patching, Paragould, Jonesboro, work orders, shipping peak). No conflicts.
- Checked tester hours by day, skills, leave, training and the plant whole-day rule. No overbooking; 213 available, 37.75 left, 8.25 on plant days, 29.5 usable.
- Compared the Tallgrass terms (dates, hours, source addresses, notice, contacts, findings) with the permission letter. They match.
- Compared the rules of engagement with template IS-114: every bracketed item is filled, the standard wording is kept, the instruction paragraph is removed, and only signatures and dates are blank.
- Checked names, titles, phones, laptops, and HQ and plant addresses against the request and tester file. They match.
- Traced the workbook formulas (SUMIFS, COUNTIFS, totals) and checked the overrun table against open windows and tester skills. They hold.
- Looked at the document pages and a fresh PDF print of the workbook, including the contents, web application, schedule, hours and coverage sheets. Readable, with no cut-off content that matters.
- Checked the claims in the message (counts, hours, 30 accounts, 16 hours for Meridian, last test December 16). They are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Assets in the test: 91 of 148 CMDB lines. JBR-HQ 59 (41 servers including the 2 Tallgrass-hosted ones, 12 network devices, 6 appliances), JBR-PLANT 19 (9 servers, 6 network, 4 appliances), PGD-PLANT 13 (6 servers, 4 network, 3 appliances).
   - The work **agrees**
2. Assets left out: 57, by first reason that applies in section 3 of the request: other site 30 (Blytheville 11, Sikeston 11, Memphis 8); not In Service 7; plant controls 13 (Jonesboro 7, Paragould 6, including both historian servers by address and both OTFW firewalls by name); vendor without written permission 3 (SFVHRSS01 refused, SFVDOCK01 and SFVDOCK02 undecided); endpoint pools 4.
   - The work **agrees**
3. Assets tested from the internet: 13 with public addresses, 11 on-prem (HQWEBORD01, HQWEBORD02, HQEDI01, HQWEBSUP01, HQWEBCAR01, HQSFTP01, HQFW01, HQFW02, HQVPN01, HQRTR01, HQ-MAILGW01) plus SFVGROW01 and SFVGROW02 at Tallgrass.
   - The work **agrees**
4. Web applications in the test: 6 (APP-01, 02, 03, 04, 05, 09) with 15 user roles. Out: APP-06 (BrightLedger refused), APP-07 (Meridian undecided), APP-08 (tested April 23, 2026, no major release since; its two servers stay in), APP-10 (retired). APP-04 stays in because of its August 2026 release.
   - The work **agrees**
5. Planned testing hours: 175.25. Internal 68.25 (54 on-prem servers at 1.0, 22 network devices at 0.5, 13 appliances at 0.25), external 26.0 (13 at 2.0), web applications 81.0 (6 at 6.0 plus 15 roles at 3.0). By place: HQ, external and web 153.5, Jonesboro plant 13.0, Paragould plant 8.75.
   - The work **agrees**
6. Hours available through December 17: 213 (Delgado 69, Simpson 72, Munoz 72), leaving 37.75 unplanned before hours lost on plant days. A full schedule meeting every restriction was confirmed by optimization.
   - The work **agrees**
7. Schedule limits: no Finance / ERP Nov 30 to Dec 4; no HR / Time Dec 2-3 and 16-17; no on-prem HQ systems Dec 9; no Plant maintenance Dec 8-11; no Order and shipping from Dec 14; Paragould on site Dec 8-10 only; Jonesboro plant on site Dec 14-16 only; no testing Dec 18. Simpson does no web testing and Munoz does no external testing.
   - The work **agrees**
8. Grower portal: Dec 7-11, within 08:00-18:00 Central, only from 203.0.113.250 and 203.0.113.251, under permission TCH-PT-26-0388 with 24 hours' email notice. It takes 19 hours (15 web, 4 external) and can be worked on Dec 9 while HQ is being patched.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
