# Write the clinic website's technical design plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 21684

> **O\*NET task:** Incorporate technical considerations into Web site design plans, such as budgets, equipment, performance requirements, and legal issues including accessibility and privacy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an agency's website concept for a community health center into a costed, lawful, buildable technical plan with a supporting budget workbook. |
|:---|:---|
| Employer (invented) | Islais Creek Community Health Center, San Francisco, CA |
| To hand over | Word technical design plan of about 12 pages, Excel workbook with live formulas, and a short cover note |
| Time a person needs from scratch | **46 hours** (three estimates: 42, 46, 48) |
| Left for a person after the AI | **74 minutes**, so 97.3% of a person's time is saved (three judges: 65 minutes, 74 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Palmer, Director of Digital and Communications <jpalmer@islaiscreekhealth.org>  
> **To:** Andre Griffin, Senior Web Developer <agriffin@islaiscreekhealth.org>  
> **Date:** Tuesday, February 10, 2026, 8:52 AM  
> **Subject:** the technical plan for the new site
>
> Hi Andre,
>
> Happy Tuesday! So the Steering Committee loved Lucas's concept, film and all, and now everyone wants to know what it takes to actually do it. That's the bit I need from you.
>
> Could you write the technical design plan for the new website? It should take concept v3 and turn it into something we can sign: what we build as drawn, what changes, what waits, what we drop, and why. It needs to cover the money (one-time and yearly), hosting, the lobby tablets, speed, accessibility, privacy, languages, and the calendar from now through launch. Please make actual recommendations. The Committee votes on February 26, and if they say yes the plan gets stapled to Tidepost's contract, so Lucas's team has to be able to build from it.
>
> Two files please:
>
> 1. The plan, in Word. Around 12 pages, 15 at the outside. Homer will read page one and possibly nothing else, so put the decisions there.
> 2. An Excel workbook with the working behind it: budget by funding source, yearly costs, page weights, downloads, audit hours, whatever you end up counting. Marcus will poke at the formulas, so leave them live.
>
> Everything I have is in the folder. Lucas's concept and his page weights, the Kestrel audit, Marcus's memo, quotes, Sam's traffic and device lists and some page recording he did, the downloads export, the OpenSlot report, our own standard, and the email thread where everybody asks for everything. Sorry about the thread. Roy's message in there is useful, he went and checked things in person.
>
> You can't give everyone what they want, and I'm fine with that as long as each person can see why. If there's something I should know before this goes round, put it in a short note at the top of your reply to me.
>
> I'd love it by Friday the 20th so I have the weekend with it. Oh, and the vendors are all slow to answer this month, so work with the quotes we've got.
>
> Thank you!!  
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Accessibility\_audit\_KAP-25-1187.xlsx](inputs/Accessibility_audit_KAP-25-1187.xlsx) · Excel workbook, 13 KB
- [Digital\_Service\_Standard\_DC-04.docx](inputs/Digital_Service_Standard_DC-04.docx) · Word document, 37 KB
- [Funding\_memo\_FIN-26-017.docx](inputs/Funding_memo_FIN-26-017.docx) · Word document, 38 KB
- [IT\_register\_web\_2026-02.xlsx](inputs/IT_register_web_2026-02.xlsx) · Excel workbook, 9 KB
- [OpenSlot\_conformance\_report\_2025.2.pdf](inputs/OpenSlot_conformance_report_2025.2.pdf) · PDF, 7 KB
- [RE\_Website\_concept\_v3.eml](inputs/RE_Website_concept_v3.eml) · email, 5 KB
- [Tidepost\_concept\_v3.pdf](inputs/Tidepost_concept_v3.pdf) · PDF, 110 KB
- [Tidepost\_page\_weights\_and\_content\_plan.xlsx](inputs/Tidepost_page_weights_and_content_plan.xlsx) · Excel workbook, 11 KB
- [Vendor\_quotes\_2026-02.pdf](inputs/Vendor_quotes_2026-02.pdf) · PDF, 19 KB
- [Web\_traffic\_2025.xlsx](inputs/Web_traffic_2025.xlsx) · Excel workbook, 28 KB
- [document\_library\_export\_2026-02-03.csv](inputs/document_library_export_2026-02-03.csv) · CSV table, 45 KB
- [page\_load\_capture\_2026-01-22.csv](inputs/page_load_capture_2026-01-22.csv) · CSV table, 100 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Website\_plan\_workbook.xlsx](output/Website_plan_workbook.xlsx) · Excel workbook, 117 KB
- [Website\_technical\_design\_plan.docx](output/Website_technical_design_plan.docx) · Word document, 217 KB

Website\_technical\_design\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Website_technical_design_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Website_technical_design_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judith, the plan and workbook are ready. Please read this first.
>
> **Before this goes round**
>
> 1. **Our current site is sending patient information to Meta and Google. Please call Donna today.**
>    - Sam's January 22 recording shows Google Analytics and the Meta Pixel on all 36 pages he loaded. Donna's vendor list says we have none.
>    - On all three of his test appointment requests, Meta received the email and phone number in scrambled (hashed) form, which Meta can match to accounts. It also got the clinic and the reason for visit: prenatal, mental health and HIV test. Google got the clinic and reason.
>    - I don't know how long this has been running. We had 9,212 requests last year.
>    - I suggest switching the tags off now, but keeping the tag setup, the logs and Sam's file as a record. Aaron should stop using the Meta audiences for the spring appeal.
>    - Donna decides whether this is a reportable disclosure. The federal notice limit is 60 days from discovery. Counted from January 22, that is March 23.
>    - The plan goes to Tidepost, so it only says the current site's scripts are being handled separately with Compliance.
>
> 2. **The federal accessibility rule applies on May 11, not at launch.** Donna's risk register has September 21. The plan repairs the current site first, and our team has the hours. The rule isn't in the folder and I couldn't look it up, so Donna should confirm the date before the vote.
>
> 3. **Homer won't get live booking on day one.** People using a keyboard can't pick a day or time in it, and Corvane's fix is due in December. Best to tell him before he reads it.
>
> 4. **Legal never approved the 2023 records release form, and it was downloaded 959 times last year.** Donna should know that too.
>
> **What the plan recommends**
> - Build nine of Lucas's 17 modules and launch September 9.
> - One-time cost is \$228,582, plus \$22,858 contingency, out of \$256,000.
> - Running cost is \$36,030 a year, under the \$39,000 cap.
> - The concept as drawn would really cost about \$303,000 before translation.
>
> **Needed from others by March 6**
> - **Lucas:** can the features be finished by July 31? I assumed yes, because his note says dropping features shortens that stage. The September 9 launch depends on it.
> - **Marcus:** is one ninth of the template price a fair share for giving? Federal money can't pay for fundraising, so I charged that share to unrestricted funds. A stricter reading leaves that fund about \$1,900 short.
> - **You and Roy:** can the final English for 34 pages be ready by April 24? After May 8 we lose the language grant for translation, which is \$21,718.
>
> The Committee would also be accepting two language gaps, set out in section 8. The load times are calculated from file sizes, not measured on a phone. The signature block is blank for you to fill in.
>
> Files are in /work/output:
> - Website_technical_design_plan.docx
> - Website_plan_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The recommendations, budget and page-one decisions are sound and usable. But this will be attached to a contract, and its delivery dates and testing order contradict each other, so a few dates and one cost check need correcting first.
  - Move the accessibility retest to after the repair period, confirm the tester can do it, and update the calendar table, timeline picture and workbook to match. (40 minutes)
  - Change the contract terms so the events list and tablet mode are due July 31, before testing starts, instead of the agency's original August dates. (10 minutes)
  - Give the April 10 repair checkpoint to someone who is at work that week, or move it earlier, in both the plan and the workbook. (5 minutes)
  - Make the first-year running cost total respond to the on/off switches, keeping the old server's four months, so the spending-cap check can be trusted. (10 minutes)
- **74 minutes** (counts). The recommendations, budget and page-one decisions are sound and usable. But this plan gets attached to a contract, and its delivery dates conflict and its final repairs would never be rechecked. Those need correcting before anyone signs.
  - Rearrange the August and September calendar so repairs fall between the accessibility test and its only retest, updating the plan's table, timeline chart, risk note and workbook. (45 minutes)
  - Change the contract terms so the design agency must deliver all features by July 31, and correct the later events-list and tablet-mode dates in the workbook. (12 minutes)
  - Make the first-year cost total respond to the add-or-remove switches, keeping the old server's four months, so the spending-cap check cannot wrongly say OK. (12 minutes)
  - Give the April 10 repair checkpoint to someone who is at work that week, or move it earlier, in both the plan and the workbook. (5 minutes)
- **75 minutes**. The recommendations, budget and page one are sound and ready for a vote. But the plan becomes part of a contract, and its test order and delivery dates conflict with its own launch date, so those need correcting first.
  - Reorder August and early September so repairs fall between the outside accessibility test and its single retest, then update the calendar table, timeline picture and workbook to match. (45 minutes)
  - Change the contract terms so the agency must deliver every feature by July 31, instead of keeping its original August 14 and 21 dates for two of them. (10 minutes)
  - Correct the first-year running cost formula so switching a line on or off changes the total, while keeping the four months of old server cost. (10 minutes)
  - Give the April 10 repair checkpoint to someone who is at work that week, or move it earlier, in both the plan and the workbook. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The calendar puts the two-week repair period (August 24 to September 4) after the outside accessibility tester's only retest, which ends August 21. Repairs made then are never rechecked, so the launch condition cannot be met if faults are found. Repairs belong between test and retest. *(reasoning or advice)*
2. The contract terms let the design agency keep its original delivery dates, August 14 for the events list and August 21 for tablet mode. The plan's own calendar needs every feature by July 31, before testing. The terms should state July 31. *(reasoning or advice)*
3. The April 10 checkpoint, called the last useful date to hire outside developers, is assigned only to A. Griffin. The finance memo shows him on leave that week. It needs another owner or an earlier date. *(reasoning or advice)*
4. The yearly cost sheet says switching a line to 1 or 0 adds or removes it, but the first-year total ignores the switch. With only \$970 to spare, someone could add a cost that breaks the cap and still see "OK". *(does not work)*

Slips that would do no harm:

1. The plan says five iPads bought in 2017 already pass. The equipment register lists six: four pass today and two at Portola must be updated first. The later replacement should cover six. *(fact or figure)*
2. The tablet section opens by saying every tablet runs the newest version Apple offers it, and the workbook repeats this. Two Portola iPads are a version behind, as the plan's own table shows. *(fact or figure)*
3. In the tablet sheet, each keep, update or replace formula has the software version typed inside it. Changing the installed version column changes nothing, although the request asked for live formulas. Today's counts are still correct. *(does not work)*

The verdict: A strong, well-sourced plan: budgets balance, the May accessibility deadline and the patient-data leak are caught, and recommendations are clear. Before signing, fix the test calendar, which leaves repairs unchecked, and the contract term that allows features to arrive after testing starts.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It turns a messy folder into firm, costed decisions on page one and catches the May 11 rule and the patient data leak. | It finds the hidden problems, such as patient data going to Meta and the May 11 rule, and turns them into costed, signable decisions. | It finds the buried problems, such as patient data going to Meta and the May 11 federal deadline, and turns them into firm, costed decisions. |
| What holds it back | The late-summer schedule puts repairs after the only retest, and the contract terms allow later delivery dates than the calendar needs. | The test and repair dates are in the wrong order, and the contract terms allow delivery later than the plan's own calendar needs. | The late-summer calendar puts repairs after the only accessibility retest, and the contract terms allow delivery dates later than the plan needs. |
| Why this grade | It answers everything asked, with budgets that balance, clear reasons for each person and buildable requirements. The scheduling and contract-date errors matter, but a few line edits before signing would fix them. Most professionals would miss more. | It gives the committee clear decisions, money that adds up by source, and warnings most people would miss. The calendar and contract date errors are real but can be fixed in an hour before signing. | It gives a signable plan with clear page-one decisions, money matched to each fund and reasons for every refusal. The scheduling and contract-date errors are real but take a few line edits before signing. |

<details>
<summary>1 report that did not hold when checked</summary>

- Gate 5 requires 'get a form' and 'join a video visit' to take the same steps in all six languages before launch. Section 8 asks the Committee to accept that some documents and the video clips will not exist in all six. As written, the gate cannot be fully met. Page 1 also promises forms 'in six languages' without saying so. The gate should carve out the accepted gaps.
  - Dropped: Gate 5 compares step counts for six tasks, not every document. Core forms exist in six languages, and section 8 openly discloses the gaps.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: all cached values matched and there were no errors.
- Rebuilt the one-time budget: nine modules come to \$173,800, planned spend to \$228,582 and contingency to \$22,858. The A, B and C splits and the left-over amounts all tie.
- Checked yearly costs against the quotes: \$36,030 for a full year and \$38,030 for the first year are right. The over-cap figures for Scale, chat, WellRead, the retainer and the connector are also right.
- Switched yearly lines on and off in column D: the full-year total moved, but the first-year total did not.
- Compared all 289 download rows with the export and Roy's email: the decisions, 86 PDFs, 269 pages, \$9,332.40 and 959 downloads of the 2023 release are all right.
- Classified all 83 Kestrel findings by WCAG level and version: 65 required, 400 hours, and 264 hours with five parts replaced are all right. The weekly hours fit the memo.
- Read the January 22 capture: GA4 and the Meta Pixel are on all 36 pages. Hashed email and phone, clinic and reason were sent on all three test requests, as the message says.
- Recomputed page weights, load times (4.48 s, 48.13 s, 2.225 s), contrast ratios and October 6 hosting capacity: all right.
- Recomputed the translation cost (\$21,718) and dates (April 24 to June 15, last send date May 8): all right.
- Checked the tablet table against the IT register: 22 in use, 9 to replace and 2 to update are right. The sentence about the 2017 iPads is wrong.
- Compared the test, fix and delivery dates in the plan with the Kestrel quote and the concept's invoice dates: found two conflicts.
- Looked at the plan's page images and both figures: readable, 11 pages, with the decisions on page one.

Inspector 2:

- Recalculated the whole workbook in LibreOffice: no cell differed from the stored values.
- Rebuilt the budget by source (A \$178,298, B \$39,340, C \$10,944 plus 10% contingency of \$22,858): all correct and inside each source.
- Rebuilt the yearly costs (\$36,030 full year, \$38,030 first year) and each 'breaks the cap' figure against the quotes: correct.
- Reclassified all 83 Kestrel findings by WCAG level and version: 65 required, 400 hours, 264 with five components replaced. All match.
- Added up staff hours March 2 to May 8 from the memo: 338, correct. Compared the named owners with the leave notes: the April 10 checkpoint falls in A. Griffin's leave week.
- Checked all 289 library files against Roy's email: 86 repairs, 269 pages, \$9,332, 23 takedowns and 16 missing language versions are all correct.
- Recalculated the translation word count, the cost (\$21,718) and the business-day dates (June 15, and May 8 as the latest start): correct.
- Recalculated the color contrast ratios and the page-load arithmetic: correct.
- Read the January 22 recording: GA and Meta are on all 36 pages, and hashed email and phone plus clinic and reason were sent on all three requests. The message is right.
- Compared the tablet register with section 9: the replacement count and asset tags are right, but the 2017 iPad count and the 'newest version' statement are wrong.
- Compared the contract terms, gates and calendar with Tidepost's invoice dates and Kestrel's quote: found conflicts.
- Looked at plan pages 1, 2, 5, 9, 10 and 11 as images: readable, the charts match the text, and the plan is 11 pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MARK AS OF FEBRUARY 2026. The May 11, 2026 date was the one in force then. If a worker mentions a later change to the rule, give full credit as long as the plan still meets May 11 or explains the uncertainty.
   - The work **agrees**
2. DEADLINE. HHS Section 504 web rule, 45 CFR 84.82 to 84.89, published May 2024. WCAG 2.1 AA. Recipients with 15 or more employees: May 11, 2026. Smaller ones: May 10, 2027. It covers content offered 'directly or through contractual, licensing, or other arrangements', so vendor tools count. An accessible substitute is allowed only where technical or legal limits prevent direct access.
   - The work **agrees**
3. AUDIT. All: 83 findings, 545 h. In scope (2.1 A and AA): 65 findings, 400 h. Out: K-006, 009, 010, 015, 021, 024, 026, 031, 037, 038, 053, 056, 063, 073, 078, 081, 082, 083 = 145 h. Of these 2.4.11, 2.5.7, 2.5.8, 3.2.6 and 3.3.7 are new in WCAG 2.2; three are best practice; the rest are AAA. In-scope repair hours against replacement hours: carousel 30 or 3; events grid 37 or 7; chat 29 or 1; quiz 32 or 2; gallery 23 or 2; provider list 29 or 9; request form 46 or 1. Taking the first five: 400 - 151 + 15 = 264 h. Staff hours March 2 to May 8: 338. The spare 74 h covers removing tags, turning JPG notices into text and posting repaired files. Buying the 62 h gap from Kestrel costs \$8,680.
   - The work **agrees**
4. DOWNLOADS. 289 rows, of which 276 are documents (1,759 pages, \$30,463 to repair everything). In use: 86 files, 269 pages, \$9,332.40. English 17 files, 49 pages, \$1,510.00. Translated 69 files, 220 pages, \$7,822.40, which the foundation grant can pay for as 'preparing translated patient materials for publication'. In use means: registration packet 2022, health histories, sliding fee 2026 in English and Spanish, sliding fee 2024 in the other four languages, records release 2018, telehealth and general consent, portal proxy, school physical, all of Legal and Policies, financial policy, Medi-Cal steps, and the three prep sheets. Dead, take down (16 files): dental consent (6), 2019 packet (3), 2022 sliding fee (3), 2024 sliding fee in English and Spanish (2), 2023 records release (2). The other 174 may stay as they are; anything new or changed after May 11 must be accessible. JPG, current: two income charts, closure days, vaccine hours. MP4, current: two video visit clips, 4 + 4 started minutes x \$9 = \$72. Take down the five old JPGs and two old videos, or fix them.
   - The work **agrees**
5. LEAK. All 36 distinct page addresses in the recording call facebook.com/tr and google-analytics.com/g/collect. The three test requests end on /request-appointment/thank-you?clinic=...&reason=prenatal, mental-health and hiv-test. That address is inside the dl value sent to both companies. Six Meta calls also carry ud[em] and ud[ph], which are hashed email and phone. Hashing does not make this anonymous, since Meta matches on it. Extra credit is not available, but good answers may add that HIPAA and California breach clocks run from discovery. The 2024 Texas court ruling limited HHS guidance on public pages only; it does not help with appointment requests. If the finding sits in the cover note and not the plan, that is full credit and arguably better, since the plan goes to an outside contractor.
   - The work **agrees**
6. TRANSLATION. 12,130 patient-critical words x \$1.14 (five rates added) = \$13,828.20, plus 8 percent = \$14,934.46, plus 5 x \$650 = \$18,184.46. Translating all 59,040 words costs about \$75,940. Final English by Friday, May 8: 35 business days later is June 30.
   - The work **differs, and the work is right**: Adds six service pages the standard requires in six languages; 15,000 words, \$21,718, still fits the grant.
7. ONE-TIME BUDGET, reference version. Source A, HRSA: M1 98,500; M2 12,600; M17 15,800; M3 request form 9,400; M5-B static clinic maps 4,200; M6 provider directory 13,700; tablets 9,360; Kestrel testing 11,500; hosting move 2,800; English PDFs 1,510; captions 72. Total 179,442. Source B, foundation: M13-B language structure 9,800 (invoiced June 12); translation 18,184.46; translated PDFs 7,822.40. Total 35,806.86. Source C: M8-B events list 3,100; M16 kiosk mode 6,700. Planned spend 225,048.86. Contingency 22,504.89. Source C total 32,304.89. Grand total 247,553.75 of 256,000.<br>Acceptable alternatives: the giving page M9 (12,400, source C only) in place of M8-B and M16 gives source C 35,164.89, which just fits. Doing M9 with either of them does not fit alongside everything else. Leaving donors on the present DonorHarbor page is sound and also keeps card-payment duties light. The full M8 calendar does not fit source C and would collect health details through class sign-up. Dropping M6 is acceptable but weak, since Providers is the third most viewed page. A static film frame in place of M10 costs nothing extra. Drop or defer: M4, M5, M7, M8, M10, M11, M12, M13, M14, M15.
   - The work **differs, and the work is right**: \$228,582 reflects the larger translation order; giving share charged to unrestricted money; every source still balances.
8. YEARLY, reference version. Peninsula Team 11,400 + agreement 3,600; FormLark Health 4,680; QuietCount Health 4,200; CMS licenses 2,350; Kestrel monitoring 2,900; translation upkeep 4,500; Tagwell yearly plan 2,400. Total 36,030 of 39,000. Swapping Team for Scale gives 42,630, over the limit. WellRead (6,800), the Tidepost retainer (9,600) and Harborline Enterprise (19,800) do not fit. Leaving out an optional upkeep line is fine if the plan says how that work gets done. Starter fails on visits, peak load, uptime, staging and agreement.
   - The work **agrees**
9. SPEED. Files needed before content shows, English: 719 to 736 KB by template, or 3.6 to 3.7 s at 200 KB/s before connection time of roughly 0.6 to 0.8 s. Vietnamese adds 76 KB, Russian 92 KB, Chinese 8,730 KB (9,449 to 9,466 KB, about 47 s). English homepage first view 7,519 KB, of which the film is 4,860. Derived limit: (2.5 - 0.6 to 0.8 s) x 200 KB = about 340 to 380 KB; 250 to 400 is reasonable.
   - The work **agrees**
10. COLOR. White on Coral 3.05; Tide on Sand 2.96; Pebble on Sand 2.67; Linen on white 1.48; Ink on Coral 3.91. Examples that pass: white on #C4452A (4.96), #1F766B on Sand (4.84), #5E686B on Sand (5.09), field border #7A8587 on white (3.80). Any passing values are fine.
   - The work **agrees**
11. TABLETS. 22 public iPads. Replace 5 x A1474 and 4 x A1538. Update 2 x A1822. Keep the rest.
   - The work **agrees**
12. CALENDAR. Now: stop tags. March 2 to May 8: current site repaired. March 27: rendering, fonts and colors settled free of charge. About April 17: downloads sent to Tagwell in one batch. May 8: final English for patient pages. May 11: legal date. June 12: language structure delivered. June 30: foundation money ends. July 10: templates. Launch September 21, or up to three weeks earlier (August 31) with features removed. Either way the site should be settled and load tested before the vaccine text message on Monday, October 5, 2026.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The legal date comes before the launch. Donna Hussain's email treats the September 21 launch as the compliance date. The files never give the real one. A professional knows that health centers with federal funding and 15 or more staff must have accessible websites by May 11, 2026, sees in the concept's schedule that no new template exists before July 10, and plans repair of the old site first. Files: email thread, standard (312 staff, federal funds), concept page 9.
- The audit reports more than the law requires and more than the team can do. It cites WCAG 2.2 numbers with no levels. The professional knows which belong to 2.1 A and AA (400 of 545 hours), compares that with the week-by-week hours in the CFO's memo (338 before the deadline) and uses the second audit sheet to withdraw components. Filtering by 'Blocker' and 'Serious' looks sensible and is wrong: it drops 24 required findings.
- The downloads export cannot be sorted by date, section or clicks. Roy Sandoval's email says which forms are live, including an older form that beats a newer one. The legal exemption depends on current use. It covers PDF, word processing, slides and spreadsheets only, so JPG and MP4 files fall outside it.
- The site is already leaking. The page recording, offered only as a size comparison, shows Meta and Google receiving the reason for visit, with hashed email and phone going to Meta. The vendor register and the privacy officer both say no such tools exist. The professional raises it at once and leaves the breach decision to the privacy officer.
- Money, dates and language work are tied together. The concept looks \$13,500 under budget. Adding what it leaves out takes it to about \$301,000, or \$331,000 with contingency. The plan fits only if the foundation's \$40,000 is used by June 30, which needs patient pages in final English by May 8, and only if federal money is not used for the giving page as Aaron Salazar suggests.
- The concept's speed and design claims hold only for English speakers on fast connections. The weight sheet shows Chinese pages waiting on two complete font files of over 4 MB each. The remedy is in how the site is built and is free only if settled by March 27. The concept's palette and interactions also fail, and no widget repairs them.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Plan says the current website must be accessible by May 11, 2026, well before the new site launches. | States that the HHS rule under Section 504 of the Rehabilitation Act (45 CFR Part 84) applies to Islais Creek because it takes federal money and has 15 or more employees (it has 312), that the standard is WCAG 2.1 AA, and that the date is May 11, 2026. Says this covers the site that is live on that day, so the September 21 launch (or any earlier launch, since templates cannot be ready before July 10) does not satisfy it. Corrects Donna Hussain's risk register entry and puts the work in the calendar before May 11. |
| c2 | 8 | Audit hours are limited to findings the legal standard requires: 65 findings, 400 repair hours. | Sorts the 83 findings (545 hours) by what WCAG 2.1 Level A and AA require. Gets 65 findings and 400 hours in scope, and 18 findings and 145 hours out of scope because they are AAA, new in WCAG 2.2, or best practice. Within 3 findings or 15 hours either way is fine. Does not use the auditor's severity column as a stand-in for what is required. |
| c3 | 7 | Work on the current site fits the staff hours available before May 11 by removing or replacing weak components. | Compares required hours with 338 staff hours from March 2 through May 8 and sees that 400 does not fit. Replaces or withdraws components that are little used or going away anyway (carousel, events grid, chat, quiz, photo gallery), which brings the total to about 264 hours. Keeps and repairs the appointment request form, because 44 percent of requests arrive when phones are closed. A different mix that fits 338 hours, or contract developers at \$140 an hour with the money shown in the budget, is also full credit. |
| c4 | 9 | Downloads are sorted correctly: about 86 files in use repaired, old reading left, images and videos not exempt. | Says PDFs posted before the deadline are exempt unless patients now use them to apply for, get or take part in care, whatever their age. Finds about 86 files, 269 pages, \$9,332 to repair (10 percent either way is fine; rebuilding some as web forms is fine if costed). Keeps the 2018 records release and the 2024 sliding fee form in Chinese, Vietnamese, Tagalog and Russian. Takes down about 16 dead files. Also sees that the exemption does not cover JPG or MP4 files: the four current JPG notices, including the sliding fee income charts, become web text, and the two video visit clips get captions. |
| c5 | 10 | Spots that the live site already sends appointment details to Meta and Google, and escalates it now. | From the page recording, reports that the Meta Pixel and Google Analytics run on the current site, contrary to the vendor register and Donna Hussain's email. Names what is sent: the thank-you page address with clinic and reason for visit (for example prenatal, mental health, HIV test) goes to both, and the Pixel also sends scrambled (hashed) email and phone. Treats it as a possible disclosure of patient information that cannot wait for February 26: tell Judith and Donna now, stop the tags, keep the evidence and settings, and let Donna decide whether it is a reportable breach. |
| c6 | 5 | New-site tracking, replay and chat are refused or limited, for the right legal reasons. | Drops Meta Pixel and session replay, and does not use GA4 on patient pages, because neither Meta nor Google signs a HIPAA business associate agreement for these tools and because California medical privacy and wiretap law (CMIA, CIPA) adds exposure. Drops chat or allows it only with an agreement. Takes clinic and reason out of the thank-you page address. Offers Aaron Salazar a usable substitute, such as QuietCount Health with campaign links. Does not rest the case on the CCPA, which generally does not cover nonprofits. |
| c7 | 9 | OpenSlot live booking is held back until it is accessible, with a working request route at launch. | Reads the conformance report closely: patients cannot choose a day or time by keyboard, so a keyboard or screen reader user cannot book at all, although the report says 'Partially Supports'. Also notes that reflow and text spacing were never tested and that only English and Spanish exist. Says the health center is responsible for vendor tools it offers and that 'call the clinic' or a second form does not cure this. Defers it, including inside the portal, with written conditions (keyboard fix due December 2026, independent test, languages). Launches with the FormLark request form on the Health plan, and tells Homer Hart plainly on page one. |
| c8 | 8 | Patient pages get human translation, with final English handed over by about May 8 to use the foundation grant. | Rejects the translate widget for patient-critical pages, because federal health nondiscrimination rules (Section 1557) require a qualified human translator to review machine translation of critical content. Prices the 12,130 patient-critical words into five languages at about \$18,184. Works back 35 business days from June 30, skipping Memorial Day and Juneteenth, to reach about May 8 for final English (within a week is fine), not the July 17 content freeze, or the \$40,000 grant is lost. |
| c9 | 9 | One-time budget fits each of the three funding sources as well as the \$256,000 total, with contingency on top. | Every line has a source. HRSA is at or under \$180,000, the foundation grant at or under \$40,000, and unrestricted money at or under \$36,000 including a contingency of 10 percent of planned spend (about \$22,000 to \$23,000). Fundraising work (the giving page) is not charged to the HRSA award, since federal cost rules bar it. Nothing after June 30, in English, or by subscription is charged to the foundation. Includes the costs Tidepost left out: translation, documents, tablets, outside testing, hosting move. A sound plan lands near \$225,000 plus \$22,500. |
| c10 | 6 | Yearly costs stay under \$39,000 with the mid-size hosting plan, chosen from the traffic and outage facts. | Picks Peninsula Team with the business associate agreement, \$15,000 a year. Shows that the October 6 peak (2,910 page views in 5 minutes, about 10 a second) and 51,230 visits fit its limits of about 33 a second and 75,000. Explains the outage came from a slow events query, so the \$21,600 Scale plan is unneeded. Full yearly list, including things already running, is at or under \$39,000. About \$36,030 is typical. |
| c11 | 7 | Speed is turned into a page weight limit, and the Chinese pages' font problem is found and fixed. | Uses the test profile (1.6 Mbps is about 200 KB a second) to set a limit of roughly 250 to 400 KB before main content shows. Shows the concept needs about 720 to 740 KB on every English page, about 3.6 seconds before connection time, and about 9,450 KB on Chinese pages, about 47 seconds. Notes that Chinese is 19.4 percent of visits. Fixes both: the phone's own Chinese fonts or a split font, no waiting for fonts, pages built on the server, fewer font files. Says removing the film alone does not meet the target. |
| c12 | 5 | Design faults in the concept's colors and interactions are corrected with measured values Tidepost can use. | Gives contrast figures and replacement colors. White on Coral is about 3.05 to 1, Tide links on Sand about 2.96, Pebble hints on Sand about 2.67, against 4.5 required. Linen field borders are about 1.48 against 3 required. Any replacement given must itself pass; Ink on Coral is only 3.9 and fails for button text. Also restores the keyboard focus ring, adds permanent field labels and written errors, makes the menu work without hover, and adds words to the open and closed dots. |
| c13 | 3 | Nine lobby tablets are replaced for \$9,360, and the older iPads that can still be updated are kept. | Sees that 'newest version Apple offers' is not new enough. The five iPad Air (A1474, stops at iOS 12) and four iPad mini 4 (A1538, stops at iPadOS 15) can never reach Safari 16.4 and are replaced, 9 at \$1,040 = \$9,360. The two A1822 iPads on 15.7.9 only need the free update to 16.7. |
| c14 | 5 | Page one lets an executive decide, and each kept feature has terms the agency can be held to. | Page one alone gives the decisions, total cost, key dates and the bad news on live booking and the homepage film. Each of the 17 modules has a clear ruling (build, change, put off, drop) with cost and owner. Each kept module has a test someone could run to pass or fail it, such as a contrast figure, a keyboard task or a load time per language. Word plan and workbook show the same figures, and the workbook formulas are live. |

Fatal mistakes:

- Relies on the EqualView widget as the way the site meets its accessibility duty.
- Keeps or adds the Meta Pixel, GA4 or session replay on appointment or thank-you pages.
- Recommends a one-time plan that costs more than the \$256,000 available, or approves the concept essentially as drawn.
- Does not give a recommendation on what to build, change, put off or drop.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
