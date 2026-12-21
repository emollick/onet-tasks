# Update the library software known-defects database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14644

> **O\*NET task:** Create or maintain databases of known test defects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a library cooperative's known-defects workbook up to date for a new software release, using test results, vendor notes and help desk tickets. |
|:---|:---|
| Employer (invented) | Thornapple Library Cooperative, Grand Rapids, MI |
| To hand over | Updated Excel known-defects workbook |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maria Maldonado <mmaldonado@thornapplecoop.org>  
> **To:** Dakota Wagner <dwagner@thornapplecoop.org>  
> **Cc:** Duane Torres <dtorres@thornapplecoop.org>  
> **Date:** Monday, June 15, 2026, 9:12 AM  
> **Subject:** Known defects database for Carrel 7.4
>
> Hi Dakota,
>
> I hope you got outside this weekend! Summer reading kicked off here at Alder Creek and I am still finding glitter on the circ desk.
>
> The Circulation Users Group meets Wednesday the 24th to get ready for the July 12 upgrade, and all six libraries will be working from your known defects database. The copy we have stops at 7.3.2. Could you bring it up to date through 7.4.0 and send it to me by Monday the 22nd?
>
> Duane pulled together what you'd need, and I've attached it all:
>
> - Carrel_Known_Defects.xlsx, the database as it stands
> - Carrel_7.4.0_Release_Notes.pdf, from Quillback
> - Carrel_7.4.0_test_results.xlsx, Lauren's testing from June 2 to 12
> - Quillback_case_list_2026-06-12.csv, our cases that are open or have changed since the last update
> - helpdesk_carrel_2026-04-15_to_2026-06-12.csv, every Carrel ticket the libraries have sent in since then
>
> Please send back the same Excel workbook, with all the sheets brought current and the layout left as it is. People have their filters set up the way they like them. At the meeting we'll filter to what is still open and go down the list, so the symptoms and workarounds need to make sense to a desk clerk who has never seen the ticket.
>
> The workbook is all I need. No separate write-up.
>
> Thank you for keeping this going. Ronald told me last month that it has saved him more phone calls than anything else the co-op does, and I believe him.
>
> Warmly,  
> Maria
>
> Maria Maldonado  
> Head of Circulation, Alder Creek District Library  
> Chair, Circulation Users Group

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carrel\_7.4.0\_Release\_Notes.pdf](inputs/Carrel_7.4.0_Release_Notes.pdf) · PDF, 7 KB
- [Carrel\_7.4.0\_test\_results.xlsx](inputs/Carrel_7.4.0_test_results.xlsx) · Excel workbook, 15 KB
- [Carrel\_Known\_Defects.xlsx](inputs/Carrel_Known_Defects.xlsx) · Excel workbook, 40 KB
- [Quillback\_case\_list\_2026-06-12.csv](inputs/Quillback_case_list_2026-06-12.csv) · CSV table, 6 KB
- [helpdesk\_carrel\_2026-04-15\_to\_2026-06-12.csv](inputs/helpdesk_carrel_2026-04-15_to_2026-06-12.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Carrel\_Known\_Defects.xlsx](output/Carrel_Known_Defects.xlsx) · Excel workbook, 47 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Maria,
>
> The known defects database is current through 7.4.0, with every sheet updated and the columns, drop-downs and filter buttons left as they were. The Reports sheet now has all 51 tickets sent in since April 15.
>
> **For the meeting**
> - **Filtering:** 27 records are open. Please also tick "Fixed - Awaiting retest" for the two fixes Lauren couldn't test: offline uploads (KD-022) and EDI invoices (KD-054).
> - **Closed records:** 20 closed this round, 18 of them as fixed. The libraries stay on 7.3.2 until July 12, so desks still need those workarounds.
> - **Came back:**
>   - The missing transit slip (KD-013) returns with 7.4.0.
>   - Auto-renewal emails to patrons who opted out (KD-029) are already happening on 7.3.2.
> - **Only partly fixed:**
>   - Full names still print on transit slips (KD-045).
>   - Bulk edit now stops at 1,000 items, still with no warning (KD-049).
>   - The monthly summary still counts catalog renewals twice (KD-059).
>   - I reworded the first two titles to match, and the old wording is in Notes.
> - **New records:** There are 13, KD-069 to KD-081.
>
> **Worth raising before July 12**
> - **Email footers (KD-079):** The upgrade wipes each library's phone and hours from all 14 email templates. Someone needs to paste them back in; Lauren saved copies.
> - **Quick Checkout (KD-077):** It lets expired cards check out, and it is on by default. Each library should decide whether to hide it.
> - **Holds and closed days (KD-074):** Holds still expire on days a library is closed, and no fix is scheduled. Anyone closing for July 4 should extend holds first.
>
> **Please check**
> - I set the severities on the new records using the Read me definitions. The group may want to adjust them.
> - I dated the update and its History lines June 15, under DW.
>
> **Duane:** Six open records have no open Quillback case: KD-013, 072, 076, 077, 078 and 079. Quillback also has the three partial fixes marked resolved, so they need to hear that those failed our retest.
>
> The file is `output/Carrel_Known_Defects.xlsx`.
>
> Dakota

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every test result, vendor case and library ticket is recorded correctly, in the same layout. Half-fixed and returned problems are still shown as open. Symptoms and workarounds are in plain words a desk clerk can follow.
- **Nothing** (counts). Every test result, vendor update and help desk ticket is in the right place under the file's own rules. The filters and layout still work, and a desk clerk could follow the workarounds before and after the upgrade.
- **Nothing**. Every ticket, test result and vendor case is recorded under the database's own rules. Returned, half-fixed and untested problems are marked correctly, the layout is unchanged, and desk clerks can follow the symptoms and workarounds.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is accurately brought up to release 7.4.0: every status, date, ticket and history line matches the test results, vendor notes and help desk log. The layout is kept, and the symptoms and workarounds read clearly for desk staff. No mistakes were found.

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
| What it does best | It checks vendor claims against the retests, catching partial fixes and returned defects, and tells clerks what applies before and after the upgrade. | It follows the database's own rules on every tricky case: returned defects, partial fixes, untestable fixes, duplicates and unclaimed passes. | It reconciles test results, vendor claims and 51 tickets correctly, reopening returned defects and refusing to close fixes that only partly passed retest. |
| What holds it back | Some longer notes and symptoms fit tightly in their rows, and vendor reference changes are folded into status lines in the History sheet. | A few severity ratings are debatable, such as Medium for expired cards checking out, and some longer notes are cramped in their rows. | Some longer symptoms, workarounds and notes are tightly packed in their rows, and nothing flags the severity calls on new records for review. |
| Why this grade | Every ticket, retest and vendor case I checked is logged correctly under the file's own rules. Tricky cases such as half-fixed, returned, duplicate and untestable defects are handled properly, in plain language, with the layout unchanged. | Every ticket, test result and vendor case is recorded correctly, and the layout and filters are kept. Workarounds tell clerks what to do before and after the upgrade. Most professionals would miss at least one of these subtleties. | Every ticket, retest and vendor case landed in the right place under the database's own rules, including traps most people would slip on. Desk clerks get plain workarounds that say what changes on upgrade night. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The open problems, statuses, workarounds and tickets match the test log and the vendor's list. The leftover slips are one outdated tip on a closed minor record, a one-day date difference and a loose sentence; none affects the meeting.
- **Nothing** (counts). Every open problem is listed correctly, in plain words, with a workable desk fix, and all 51 tickets are filed properly. The known slips sit in a closed record, a reference date and the cover message; none affects the meeting.
- **Nothing**. Every open problem has the right status, a clear description and a usable workaround, and all 51 tickets are logged. The slips sit in a closed record, a reference date and the covering message, and would not mislead the meeting.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The record about patrons being refused holds on titles they already have out (KD-066) still tells staff to use an override. The setting that allows these holds was turned on May 6, so the workaround should read 'n/a'. *(fact or figure)*
2. The message says desks need the workarounds for all 20 closed records until July 12. That is too broad: KD-066 was settled by a setting in May, and the vendor's fixes for KD-057 and KD-061 are in 7.3.2, already live. *(fact or figure)*
3. The Lists sheet still says 7.4.0 went on the test server on June 1, but the test log records that upgrade on June 2. The message says every sheet was updated, yet this one was not changed and the conflict is not mentioned. *(fact or figure)*

The verdict: The database is accurately brought up to 7.4.0: statuses, reopened defects, 13 new records and all 51 tickets are right, in plain wording clerks can use. Only small slips remain: one outdated workaround, one test-server date and an overbroad line in the message.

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
| What it does best | It checks vendor fix claims against the co-op's own retests, reopening two returned defects and marking three partial fixes as failed. | It applies the database's own rules correctly in the tricky cases: returned defects, partial fixes, a merged duplicate, and a pass the vendor never claimed. | It follows the database's own rules on hard cases: returned defects, half-fixed defects, untestable fixes, a duplicate and an unexplained pass. |
| What holds it back | A few leftovers remain: an outdated override workaround on KD-066, and an upgrade date that disagrees with the test log. | One closed record keeps a needless override workaround, and the message overstates which closed records still need workarounds. | One closed record keeps an outdated override workaround, and the message overstates which closed records still need workarounds until July. |
| Why this grade | All 51 tickets are logged, statuses follow the workbook's own rules, and the traps most people would miss are handled. Clerks can follow the plain wording. The remaining slips would not mislead the meeting. | All 51 tickets and every test result are correctly recorded, in words a desk clerk can follow, with the layout intact. Most professionals would miss at least one of the traps handled here. The remaining slips are harmless. | All 51 tickets are logged, 13 new problems are recorded in plain words, and tricky statuses are right. The layout is intact and the message flags real upgrade risks. The remaining slips would not mislead the meeting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Diffed every sheet against the original workbook: only the expected records changed. Columns, widths, drop-downs, freeze panes and print titles are unchanged, and the filter ranges now cover the new rows.
- Reports sheet: all 51 help desk tickets are present once, with correct date, library, contact, KD ID and disposition. The two KD-065 tickets were moved to KD-062 as the Read me requires.
- Reports counts: every cached COUNTIF value in Defects matches a recount of the Reports sheet.
- Statuses: every KD record was checked against Lauren's retest, the release notes and the Quillback case list under the Read me rules. All are correct, including KD-013, 022, 029, 045, 049, 054, 056, 057, 059, 061, 065 and 066.
- New records KD-069 to KD-081: numbered in date-opened order. Vendor refs, source, dates and found/confirmed/fixed releases match the inputs. Known issues in modules the co-op does not use were correctly left out.
- History sheet: 43 new lines cover each status change, the two workaround changes and the 13 new records, with correct from/to values.
- Message figures: 27 open, 20 closed (18 as fixed), 13 new and six open with no open vendor case were all recounted and are right.
- Rendered part of the Defects sheet at high resolution: text is readable and the rows fit.

Inspector 2:

- Rebuilt the expected status, Last confirmed in, Fixed in and Date closed values for KD-001 to KD-068 from the test log, release notes and Quillback case list, using the Read me rules: all match, including KD-013 and KD-029 reopened, KD-045, KD-049 and KD-059 as Fix failed, KD-022 and KD-054 as Awaiting retest, and KD-056 left open.
- Checked the 13 new records (KD-069 to KD-081) against tickets, New findings and the 7.4.0 known issues: the set is complete, numbered in date-opened order, and correctly leaves out Course Reserves and Digital Archive, which the co-op does not use.
- Compared all 51 help desk tickets with the Reports sheet by script: every ticket is present once, dates, libraries and contacts match, and KD IDs and dispositions are right. The two KD-065 tickets were moved to KD-062.
- Recounted every COUNTIF on the Defects sheet from the Reports rows: formulas, ranges and stored values all agree.
- Compared History with the actual changes between the old and new Defects sheets: there is a line for each status change, workaround change and new record.
- Checked the workarounds and symptoms on changed and new records against the tester's and help desk's notes: accurate and readable for a desk clerk.
- Checked the message's counts (27 open, 20 closed with 18 as fixed, 13 new, 51 tickets, six open records without an open case): all correct.
- Checked layout: columns, widths, drop-downs, freeze panes and filters are kept, and the filter ranges extend to the new rows. The rendered Defects page reads without lost text.
- Compared the Lists sheet cell by cell with the original: no changes, and one date there conflicts with the test log.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Defects sheet ends with 81 records: the 68 existing ones plus 13 new, KD-069 to KD-081. Final status counts: Open - New 6, Open - With vendor 18, Open - Fix failed 3, Fixed - Awaiting retest 2, Closed - Fixed 47, Closed - Duplicate 2, Closed - Not a defect 3. So 29 are not closed.
   - The work **agrees**
2. 17 existing records move to Closed - Fixed because the vendor lists a fix and the retest passed: KD-018, 027, 039, 041, 043, 047, 048, 051, 052, 053, 055, 058, 062, 063, 064 (Fixed in 7.4.0) and KD-057, 061 (Fixed in 7.3.2). Date closed is each retest date, June 3-9.
   - The work **agrees**
3. 3 vendor fixes failed retest and become Open - Fix failed with Fixed in blank, Last confirmed 7.4.0 and a rewritten symptom: KD-045 (transit slip still shows full name), KD-049 (limit now 1,000, still silent), KD-059 (daily report right, monthly still doubled). 2 could not be tested and become Fixed - Awaiting retest, Fixed in 7.4.0: KD-022 (offline client) and KD-054 (EDI).
   - The work **agrees**
4. 2 closed records are reopened, not duplicated: KD-013 failed regression on 7.4.0 and has no open vendor case, so Open - New; KD-029 is back since 7.3.2, with case CAR-17501 reopened, so Open - With vendor. Fixed in and Date closed are cleared on both.
   - The work **agrees**
5. Other status changes: KD-065 becomes Closed - Duplicate of KD-062 (vendor merged 5/11/2026), and its 2 earlier tickets are re-pointed so KD-062 shows 4 reports and KD-065 shows 0. KD-066 becomes Closed - Not a defect (5/6/2026, setting HOLD\_OWN\_CHECKOUT). KD-067 gets CAR-18952 and KD-068 gets CAR-18994, both Open - With vendor. KD-056 passed on 6/3 with no claimed fix, so it stays open with a note. The 7 others that still fail (KD-012, 016, 028, 031, 036, 038, 042) stay With vendor, Last confirmed 7.4.0.
   - The work **agrees**
6. New records in Date opened order: KD-069 self-check lends library-use-only items (4/21, CAR-19012); KD-070 linked-card payment misposts (4/29, CAR-19052); KD-071 garbled Spanish notices (5/5, CAR-19095); KD-072 trailing-space duplicate barcode (5/13, Open - New); KD-073 plus-sign email link (5/18, CAR-19137, Closed - Fixed in 7.4.0 on 6/4); KD-074 holds expire on closed days (5/26, CAR-19186); KD-075 Excel export over 50,000 rows (5/28, vendor notes, CAR-19154, never confirmed by the co-op); KD-076 'Invalid date' slip (5/29, Open - New); KD-077 Quick Checkout ignores expired cards (6/2, Open - New); KD-078 age group report omits blank birth dates (6/4, Open - New); KD-079 notice footers replaced (6/5, Open - New); KD-080 empty cancel reason list (6/9, CAR-19145); KD-081 header covers language menu at 200% (6/10, CAR-19150).
   - The work **agrees**
7. Reports sheet gains 51 rows and ends at 205: 8 New defect, 30 Known defect, 13 Not a defect with a reason. Of the 38 defect tickets, 24 belong to existing records (including 2 to reopened KD-029) and 14 to new ones. The Course Reserves and Digital Archive known issues are not added (modules not used), and KD-016 already covers the label drift.
   - The work **agrees**
8. History gains a line for each of the 28 status changes to existing records, each of the 13 new records (plus their later status), and vendor ref or workaround changes. New-record severities are a judgment: 2 - High fits KD-069, 070, 077 and 079; 3 - Medium fits 071-075, 078 and 080; 4 - Low fits 076 and 081. One level either way is defensible where reasoned from the scale.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
