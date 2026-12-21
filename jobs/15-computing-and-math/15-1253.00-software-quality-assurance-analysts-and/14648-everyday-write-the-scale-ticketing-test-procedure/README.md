# Write the scale ticketing test procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14648

> **O\*NET task:** Document test procedures to ensure replicability and compliance with standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a tester's working notes into a formal, repeatable test procedure for a landfill authority's weighing and ticketing software, following its documentation standard and form. |
|:---|:---|
| Employer (invented) | Sandhill Weigh Systems, Inc., Denver, CO |
| To hand over | Test procedure (Word document on the client's form) |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nadia Lawson, Operations Systems Manager, Platte Bluffs Solid Waste Authority <nlawson@plattebluffs-swa.org>  
> **To:** Janet Hernandez, QA Analyst, Sandhill Weigh Systems <jhernandez@sandhillweigh.com>  
> **Cc:** Willie Taylor, QA Manager, Sandhill Weigh Systems <wtaylor@sandhillweigh.com>  
> **Date:** Friday, December 11, 2026  
> **Subject:** TareLine 8.4 weighing and ticketing: test procedure needed by December 17
>
> Janet,
>
> We run our own acceptance test of TareLine 8.4 on January 12. Yolanda Oliver, our scalehouse lead, will be at the keyboard. She has not used 8.4. Bernice Wright from Internal Audit will witness. Nobody from Sandhill will be in the room.
>
> What we have so far is Jerry Estrada's working notes. I watched his November 19 run and the software did fine. But Yolanda and I tried to repeat it from the notes last week and got stuck at the third truck. Bernice can't accept them as a test record either.
>
> Please write up Jerry's session 3 checks as a formal test procedure, covering all of Exhibit B Section 4. It has to meet our documentation standard, ITS-14, and go on our form, ITS-14A. I need one Word file (.docx), ready for Yolanda to run from start to finish.
>
> - The document number is TP-TL-003, title "TareLine 8.4 Weighing and Ticketing".
> - Keep Jerry's trucks, weights and order, so we can compare our run with his.
> - We will use the same test server, workstation and baseline file he used.
> - For the approval block: you prepared it, Willie reviews for Sandhill, I approve, and Bernice reviews for Internal Audit.
> - We will fill in the results and signatures.
>
> Attached:
>
> - ITS-14 standard (PDF) and ITS-14A form (Word)
> - Exhibit B Section 4, the requirements
> - Jerry's notes and his session 3 ticket export
> - Test data workbook for the baseline
> - TareLine 8.4 Quick Reference
>
> I need it by end of day Thursday, December 17, so Bernice can read it before the holidays.
>
> Thank you,  
> Nadia Lawson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Estrada\_test\_notes\_8.4.txt](inputs/Estrada_test_notes_8.4.txt) · text, 4 KB
- [Exhibit\_B\_Sec4\_Weighing\_and\_Ticketing.pdf](inputs/Exhibit_B_Sec4_Weighing_and_Ticketing.pdf) · PDF, 6 KB
- [ITS-14A\_Test\_Procedure\_Form.docx](inputs/ITS-14A_Test_Procedure_Form.docx) · Word document, 40 KB
- [ITS-14\_Test\_Documentation\_Standard.pdf](inputs/ITS-14_Test_Documentation_Standard.pdf) · PDF, 6 KB
- [TareLine\_8.4\_Quick\_Reference.pdf](inputs/TareLine_8.4_Quick_Reference.pdf) · PDF, 516 KB
- [TareLine\_test\_data\_BASE\_1118.xlsx](inputs/TareLine_test_data_BASE_1118.xlsx) · Excel workbook, 13 KB
- [ticket\_export\_session3.csv](inputs/ticket_export_session3.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TP-TL-003\_TareLine\_8.4\_Weighing\_and\_Ticketing.docx](output/TP-TL-003_TareLine_8.4_Weighing_and_Ticketing.docx) · Word document, 209 KB

TP-TL-003\_TareLine\_8.4\_Weighing\_and\_Ticketing.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TP-TL-003_TareLine_8.4_Weighing_and_Ticketing.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TP-TL-003_TareLine_8.4_Weighing_and_Ticketing.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Nadia,
>
> The test procedure, TP-TL-003, is ready for review as Rev 0.1, DRAFT FOR REVIEW. It is on form ITS-14A and runs 40 pages, with 11 test cases and 183 steps. It covers all 22 requirements in Exhibit B Section 4. Results, signatures and the execution record are blank for your team.
>
> **Comparing with Jerry's run.** TC-01 to TC-10 are his ten session 3 checks, with the same trucks, weights and order. I worked out the expected amounts from Exhibit B and the baseline data. They match his export on all 12 tickets and on the \$2,498.79 daily total.
>
> **Why you probably got stuck at the third truck.** That truck, RH-117, is on the last valid day of its stored tare (day 180) only if the system date is 11/17/2026. If TareLine is closed, its clock goes back to the Windows date and RH-117 reads EXPIRED. The procedure sets the date in setup, checks it before RH-117, and says what to do if it is wrong.
>
> **One test added.** Jerry's run did not check the 2027 minimum charge (WT-301) or an environmental fee of exactly half a cent (WT-304). TC-11 covers both with one extra ticket, 700013, at the end. I have no earlier run to compare it with.
>
> **Before January 12**
> 1. **Do a dry run.** I wrote this from the documents and have not run it in TareLine. Please have Jerry or Willie go through it once on build 118, then restore the baseline. Four places need attention because the sources don't settle what the screen does:
>    - **TC-01 step 4:** what the status box reads before the 3 seconds are up.
>    - **TC-06 steps 16–18:** I added a Cancel and reopen so the reason code starts empty.
>    - **TC-07 steps 7–9:** I added the same Cancel and reopen here, and assumed the truck entry stays on the screen.
>    - **TC-08 step 7:** whether "Only tickets dated today can be voided." appears at once or after the Void Ticket window. The step is written to work either way.
> 2. **Check Yolanda's access.** She needs the CS-07 credential sheet, Windows sign-in to PBTEST01 and SCALE-T1, and write access to the evidence folder. The files I had don't cover Windows sign-ins.
> 3. **Allow enough time.** Jerry's run took 1 hour 50 minutes. Yours also saves 39 evidence files, and it should be done in one sitting.
>
> The file is `output/TP-TL-003_TareLine_8.4_Weighing_and_Ticketing.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every contract requirement is tested with exact steps and expected values that match the rates and Jerry's run. It follows the required form, and a first-time user could run it from start to finish.
- **Nothing** (counts). It covers all 22 requirements on the Authority's own form, keeps Jerry's trucks, weights and order, and spells out every click and expected amount. The figures agree with the supplied data, so Yolanda can run it alone.
- **Nothing**. It covers all 22 requirements on the required form, keeps Jerry's trucks, weights and order, and spells out every step. The amounts match the test data and his run, so Yolanda can run it alone.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A newcomer could run this test procedure from start to finish. It keeps the original trucks, weights and order, covers all 22 requirements, and its charges, dates and totals check out. One clearly labelled extra test fills a real gap; no mistakes were found.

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
| What it does best | Every step gives the exact action, exact screen text and worked values, so a first-time tester can run it alone and an auditor can follow it. | Every step gives exact entries and exact expected values, so a first-time user can run all 22 requirements and an auditor can follow the record. | Every step gives the exact action and exact expected value, so a first-time user can run all 22 requirements without help. |
| What holds it back | At 40 pages and 183 steps it is long, and the void-refusal step leaves open which window appears first. | At about 40 pages and 183 steps it is long to run, and a few steps hedge where the notes left screen behavior unclear. | At 40 pages and 183 steps it is long to run, with repeated starting conditions and a few loosely worded trace notes. |
| Why this grade | It turns rough notes into a complete, runnable procedure on the required form, keeps the original trucks and order, covers all 22 requirements with correct figures, and adds one clearly labelled test for a real gap. | It turns rough notes into a complete, correct script on the required form. It keeps the original trucks and order, shows all the arithmetic, and adds one test for gaps the earlier run missed. | It turns rough notes into a complete script on the required form, keeps Jerry's trucks and order, and shows correct working. It also finds and fills a gap his run missed. Most professionals would leave more holes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It covers every contract requirement on the right form, the amounts match the earlier run, and each step is spelled out for a first-time user. The one misworded warning still tells the tester to stop correctly.
- **Nothing** (counts). Every requirement is tested, the amounts match the rates and the earlier run, and each step is written out for a first-time user. The loosely worded date warning still tells her correctly to stop.
- **Nothing**. It covers all 22 requirements on the required form, with full steps and correct amounts that match Jerry's run. It fixes the third-truck problem. The one loosely worded date warning still tells the tester to stop.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The date check before the third truck says any other date makes both trucks give the wrong result. On a later date only RH-117's stored empty weight wrongly reads expired; RH-118 should read expired anyway. The instruction to stop is still right. *(fact or figure)*

The verdict: A complete test procedure that a first-time user can follow. It covers all 22 requirements, its expected amounts are correct and match the earlier run, and it fixes the third-truck problem. The only fault is one harmless overstatement in a date-check note.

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
| What it does best | Every step gives exact entries and exact expected values, so a first-time user can run it and an auditor can follow it. | Every step gives exact entries and exact expected values, so a first-time user can run all 22 requirements and an auditor can follow the record. | Every step gives exact entries and exact expected values, worked from the contract and test data, so a first-time user can run it unaided. |
| What holds it back | A few screen behaviours are assumed and flagged only in the message, so it needs a dry run before January 12. | A few screen behaviours are assumed rather than confirmed, so it needs a dry run before January 12, as the message itself says. | It was never run in the software, so a few screen behaviours are assumptions that need a dry run before January 12. |
| Why this grade | It covers all 22 requirements on the required form, keeps Jerry's trucks and order, fixes the third-truck problem, and adds a test his run missed. The amounts agree with his export, and the only slip is harmless. | It follows the required form, keeps Jerry's trucks and order, explains and fixes the third-truck problem, and gets the amounts right. It also adds a test for two gaps his run missed. The one slip is harmless. | It covers all 22 requirements on the required form, fixes the third-truck problem, adds a test for two gaps in the earlier run, and openly lists what still needs checking. The one slip found is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated net lb, net tons, material charge, environmental fee and total for all 13 tickets from the Exhibit B rules and the baseline workbook: all correct, including the half-cent cases (420.035, 496.265, 155.325, 0.575).
- Compared tickets 700001 to 700012 with ticket\_export\_session3.csv: trucks, weights, order, charges and totals match.
- Re-added the Daily Ticket Summary by material: MSW 1,352.46, C&D 918.81, GRN 47.19, CLN 180.33, All 10 tickets / 72.56 t / 2,498.79. All correct.
- Recounted every tare age (64, 112, 180, 181, 82, 130, 56, 106, 42 days): all correct.
- Counted the test cases, steps and evidence files: 11 cases, 183 steps, 25 PNG + 14 PDF = 39. These match the document and the message.
- Checked the traceability table both ways against each test case's 'Requirements verified' row and the steps cited: all 22 requirements are covered and the step references are right.
- Checked trucks, accounts, rates, minimums, reason codes, server, build, baseline and user IDs against the workbook: no differences.
- Checked quoted messages, button names and window text against the Quick Reference screens, Exhibit B and the session notes: they match.
- Checked against ITS-14: section order, rev/status/date/page count on every page, dependencies, full dates, evidence naming, no printed PINs, and blank result and signature spaces. All met.
- Rendered the document: 40 pages, figures legible, no overlapping or cut-off content seen.

Inspector 2:

- Recalculated net tons, material charge, minimum, environmental fee and total for all 13 tickets from Exhibit B and the rate table: every one matches, with half cents rounded up correctly. Tickets 700001 to 700012 also match the session 3 export.
- Recalculated the TC-09 Daily Ticket Summary by material and in total (10 tickets, 72.56 tons, \$2,498.79, 1 void): all rows match.
- Recalculated the tare ages (180, 181, 64, 82, 56, 106, 42, 112 and 130 days): all correct.
- Checked trucks, accounts, tares, rates, minimums, reason codes, servers, build, paths and user IDs against the workbook: no differences found.
- Compared screen, field and button names and quoted messages with the Quick Reference and Jerry's notes: they match. Names are in bold as ITS-14 6.3 requires.
- Followed the run step by step (user switches, clock, simulator weight, Online reset, ticket numbers, starting conditions): it can be run in order, and Jerry's trucks, weights and order are kept.
- Counted steps (183), test cases (11), requirements (22) and evidence files (25 PNG + 14 PDF = 39): all agree with the document and the message.
- Compared the traceability table with each test case's requirement row and the cited steps: all 22 requirements are covered, the steps are right, and both sides of the limits are tested.
- Checked against ITS-14 and form ITS-14A: section order, header and footer, Rev 0.1 DRAFT FOR REVIEW, approval block, failure and restart rules, evidence naming and blank result spaces are present. No passwords or PINs are printed.
- Rendered the Word file: 40 pages as stated, tables and figures readable, header rows repeat, nothing overlaps or is cut off.
- Checked the claims in the message (the third-truck explanation, the gaps in Jerry's run, the disclosed assumptions, the 1 hour 50 minute run time): all are supported by the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Document is TP-TL-003, Revision 0.1, DRAFT FOR REVIEW (ITS-14 3.2), on form ITS-14A with all nine sections; number, revision, status, date and page x of y on every page; approval names Hernandez, Taylor, Lawson, Wright; results, signatures and execution record blank.
   - The work **agrees**
2. Starting state: TareLine 8.4.0 build 118 on PBTEST01/SCALE-T1, PBSWA\_BASE\_1118.bak restored (last ticket 700000), IndSim profile PBSWA\_SCALE1, Test Clock 11/17/2026 08:00 set by PBT-SUP1 and set again after any TareLine restart. Session 1 and 2 values (build 112, base 1112, \$36.00 rate, RH-109) are not used. No PINs or passwords; credential sheet CS-07 is cited.
   - The work **agrees**
3. Ten test cases in session 3 order, tickets 700001-700012. Totals: 700001 RH-101 MSW 10.91 t \$432.59; 700002 TF-08 C&D 6.37 t \$287.61; 700003 RH-117 MSW 12.89 t \$511.09; 700004 RH-118 MSW 12.14 t \$481.35; 700005 GS-305 GRN 0.38 t \$15.44; 700006 GS-305 GRN 0.68 t \$15.78; 700007 GS-305 GRN 0.69 t \$15.97; 700008 OE-142 CLN 16.35 t \$180.33; 700009 BR-12 C&D 3.07 t \$138.61; 700010 CT-212 MSW 9.08 t \$360.02; 700011 RH-101 C&D 10.91 t \$492.59; 700012 RH-101 MSW 10.91 t \$451.68.
   - The work **differs, and the work is right**: All twelve tickets match; it adds an eleventh case, ticket 700013, for the 2027 minimum charge in WT-301.
4. Rounding: RH-101 MSW 10.91 x 38.50 = 420.035, charged 420.04; RH-117 12.89 x 38.50 = 496.265, charged 496.27; OE-142 16.35 x 9.50 = 155.325, charged 155.33 (half cent up, WT-302).
   - The work **agrees**
5. Boundaries: on 11/17/2026 RH-117 tare (05/21/2026) is 180 days old and valid, RH-118 (05/20/2026) is 181 days old and expired. GRN minimum \$15.00: 0.38 t = 8.36 and 0.68 t = 14.96 take the minimum; 0.69 t = 15.18 does not. Manual weight 44,010 refused, 44,020 accepted.
   - The work **agrees**
6. Daily Ticket Summary for 11/17/2026: MSW 3 tickets, 34.11 t, material \$1,313.24, env \$39.22, uncovered \$0.00, total \$1,352.46; C&D 3 tickets, 20.35 t, material \$895.40, env \$23.41, uncovered \$0.00, total \$918.81; GRN 3 tickets, 1.75 t, material \$45.18, env \$2.01, uncovered \$0.00, total \$47.19; CLN 1 tickets, 16.35 t, material \$155.33, env \$0.00, uncovered \$25.00, total \$180.33; All 10 tickets, 72.56 t, material \$2,409.15, env \$64.64, uncovered \$25.00, total \$2,498.79; voided 1 (700001 left out of totals).
   - The work **agrees**
7. Traceability covers all 22 requirements WT-101 to WT-604: TC-01 101,102,103,201,302,304,306; TC-02 202; TC-03 203 (with 201, 202); TC-04 303 (with 304); TC-05 304 exemption, 305, 306; TC-06 401, 402, 603 cancelled entry; TC-07 501, 502, 503; TC-08 403, 601, 602, 603 no reuse; TC-09 604; TC-10 301 (with TC-01).
   - The work **agrees**
8. Dependencies: ticket numbers depend on running in order from the restore; TC-08 needs 700001, 700009 and 700010 from TC-01, TC-06 and TC-07; TC-09 needs TC-01 to TC-08; TC-10 sets the clock to 01/04/2027 (RH-101 tare 112 days old, MSW rate 40.25: 439.1275 rounds to 439.13, total 451.68). Baseline restored at the end.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
