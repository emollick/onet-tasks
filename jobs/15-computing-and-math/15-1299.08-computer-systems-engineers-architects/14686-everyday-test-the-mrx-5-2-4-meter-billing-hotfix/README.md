# Test the MRX 5.2.4 meter-billing hotfix

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14686

> **O\*NET task:** Research, test, or verify proper functioning of software patches and fixes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a vendor's hotfix to a water district's meter-read-to-billing program against its specification, record the results, and say whether it should be installed. |
|:---|:---|
| Employer (invented) | Wickenden Systems Group, Providence, RI (systems integrator; client Moshassuck Valley Water District) |
| To hand over | Completed CC-07 patch test record (Excel) and zip of test files and scripts |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **43 minutes**, so 94.9% of a person's time is saved (three judges: 38 minutes, 43 minutes, 48 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Malia James, Moshassuck Valley Water District <mjames@moshassuckwater.org>  
> **To:** Henry Henderson, Wickenden Systems Group <hhenderson@wickendensystems.com>  
> **Date:** Tuesday, May 12, 2026, 4:47 PM  
> **Subject:** MRX hotfix, can you put it through its paces?
>
> Hi Henry,
>
> Good news, Tidemark finally sent the MRX hotfix (5.2.4)! Five fixes, all in the release notes. Could you test it for us before it goes near the server? I want to know that each fix really works and that nothing else got knocked loose along the way.
>
> I've attached both versions, the one we run now and the new one. They're just Python, so you can run them on your own machine. You also have our mrx.ini, the meter master and reads for April (a real month, already billed on 5.2.3), and Rosa's interface spec, which is what the program is supposed to do. April won't have an example of everything, so please make up test cases where you need them. We'd be on this version until next spring at least, so I care about more than one month.
>
> Oh, and 0305500-01 is the nursing home that came out NEG, if you want a familiar one. 0304934-01 is one of the meter exchanges I had to work out by hand.
>
> What I need back:
>
> - our CC-07 form filled in (.xlsx, blank attached). Add rows wherever you need them.
> - a .zip of your test files and any scripts, so I can send it on to Teresa at Tidemark if something needs fixing and she can rerun it
>
> Crystal signs the CC-07 and she really only reads the Summary page, so the yes or no and the why should be there in plain words. If it's a no, put what we should do for the May run on there too. May closes Sunday the 31st and we run it first thing June 1.
>
> The change window is Wednesday the 20th, so Monday the 18th would be perfect. Sorry, I know it's budget season for everybody!
>
> Thanks so much,  
> Malia
>
> Malia James  
> Billing and Meter Operations Supervisor

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CC-07\_patch\_test\_record.xlsx](inputs/CC-07_patch_test_record.xlsx) · Excel workbook, 11 KB
- [MRX\_5.2.4\_release\_notes.pdf](inputs/MRX_5.2.4_release_notes.pdf) · PDF, 4 KB
- [MVWD-IF-03\_interface\_spec\_revF.docx](inputs/MVWD-IF-03_interface_spec_revF.docx) · Word document, 40 KB
- [meter\_master\_202604.csv](inputs/meter_master_202604.csv) · CSV table, 43 KB
- [mrx.ini](inputs/mrx.ini) · INI file, 1 KB
- [mrx\_5.2.3.py](inputs/mrx_5.2.3.py) · Python code, 8 KB
- [mrx\_5.2.4.py](inputs/mrx_5.2.4.py) · Python code, 8 KB
- [reads\_202604.csv](inputs/reads_202604.csv) · CSV table, 78 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CC-07\_MRX\_5.2.4.xlsx](output/CC-07_MRX_5.2.4.xlsx) · Excel workbook, 31 KB
- [MRX\_5.2.4\_test\_files.zip](output/MRX_5.2.4_test_files.zip) · ZIP archive, 377 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Malia,
>
> The answer is no: please don't install 5.2.4 on the 20th. Two of the five fixes work completely. The other three only partly work, and two of those break things that are right today. The CC-07 is filled in, with the reason and the May steps on the Summary page for Crystal.
>
> | Fix | Result |
> |---|---|
> | Rollover | Works. The nursing home, 0305500-01, comes out at 477.25 CCF instead of NEG. |
> | Meter exchange | Works. 0304934-01 comes out at 29.84 CCF. |
> | Gallon rounding | Partly. The lines are right, but the total at the bottom no longer matches them, and the spec says Harbor CIS rejects the whole file when that happens. April is off by 0.04. It also failed in 10 of 12 months I made up. |
> | Duplicate rows | Partly. The double lines are gone, but a technician's read is ignored when there is also an automatic row (even a failed one) that day. In April that puts 7 accounts on the wrong read; 0303041-01 would be 148.38 CCF instead of 46.25. |
> | Evening reads | Partly. Route 10 (34 accounts) goes a day early again from November to February, because the winter clock change isn't handled. |
>
> **May run:** stay on 5.2.3 for June 1. The steps are on the Summary page:
> - Take any May 31 re-reads before 8 pm.
> - Clear out rows the head-end sent twice.
> - Work out by hand the NEG rollovers and any exchange where the multiplier or unit changed.
>
> `check_month.py` in the zip can list the lines that need fixing. On April it found 19.
>
> **Please check in April:** 5.2.3 gets mixed-unit exchanges wrong without flagging them. If you haven't already corrected these three, they went out low:
>
> | Account | 5.2.3 gave (CCF) | Should be (CCF) |
> |---|---|---|
> | 0304076-03 | 15.53 | 21.77 |
> | 0305340-01 | 17.98 | 31.66 |
> | 0306889-01 | 20.88 | 24.12 |
>
> **For Teresa:** the Issues page gives her the three corrections needed. I made just those three on a scratch copy and all 115 tests passed (5.2.4 as sent fails 33). She can rerun everything with one command. The zip includes your real April accounts and reads, with the street addresses blanked. Please make sure you're happy for Tidemark to have that. The other months are invented, so never load them into Harbor CIS.
>
> **Limits and blanks:** I tested on a separate computer, not your server, and loaded nothing into Harbor CIS. On the CC-07, the tester's name, the test dates and Crystal's approval still need filling in.
>
> Files are in output/:
> - CC-07_MRX_5.2.4.xlsx
> - MRX_5.2.4_test_files.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 43 minutes | 2 | 1 |
| Without it | 13 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. The \"do not install\" answer is right, well proven and clearly explained, and the tests rerun as claimed. Only the form's blank tester details and one incomplete hand-calculation instruction for May need attention.
  - Correct the Summary's instructions for May lines marked NEG: convert meter units to billing units, and check each register separately on two-register meters such as the nursing home's. (10 minutes)
  - Fill in the tester's name and the dates of testing on the form, replacing the placeholder notes, before Crystal signs it. (3 minutes)
- **13 minutes** (counts). The "do not install" answer is right, clearly explained and backed by tests that rerun correctly. Only the sign-off boxes and one billing instruction for May need finishing; the other faults change nothing anyone would do.
  - Correct the Summary's hand check for May lines marked NEG: say how to convert meter units to billing units, and to check both registers on two-register meters. (10 minutes)
  - Fill in the tester's name and the dates tested on the Summary page, replacing the two placeholder notes, before Crystal signs. (3 minutes)
- **15 minutes**. The \"do not install\" answer is right, well proven and clearly explained, and the tests rerun as described. But one May billing instruction would mislead staff on some meters, and the form lacks the tester's name and dates.
  - Correct the Summary's hand method for May lines marked NEG: convert meter units to billing units, and work out each register separately on two-register meters like the nursing home's. (12 minutes)
  - Fill in the tester's name and the dates tested on the form, replacing the two "tester to add" notes, before Crystal signs. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The Summary's hand method for May lines marked NEG stops at raw meter units, with no multiplier or conversion to billing units. It also fails for two-register meters: the nursing home would look like a misread instead of 477.25 CCF. *(reasoning or advice)*
2. The supplied checking script misses accounts billed on the wrong read because a technician re-read the meter after 8 pm. It counts them as harmless evening reads. In its made-up May, one account is billed 18.33 instead of 9.90 and is not listed. *(does not work)*

Slips that would do no harm:

1. The "Tested by" name and "Dates tested" boxes on the form still hold "tester to add" notes. They need filling in before the approver signs. *(missing)*
2. The Summary says "All 5 April rollovers come out right". Seven meters passed zero in April; five is only the number the current version got wrong. All seven are right in the new version, so the Pass stands. *(fact or figure)*

The verdict: The testing is thorough and rightly says not to install, proving all three faults with repeatable tests. The weak spot is the May fallback: the hand method for NEG lines is incomplete, and the checking script misses some wrongly billed accounts.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds all three real faults in the hotfix, including the winter clock error April cannot show, and proves each with tests Tidemark can rerun. | It finds all three hidden faults in the hotfix, proves each with numbered, rerunnable tests, and gives a clear, correct "Do not install". | It finds all three real faults in the new version, proves each with rerunnable tests, and gives the approver a clear "Do not install". |
| What holds it back | The May hand method for NEG lines stops at raw meter units and fails for two-register meters such as the nursing home. | The May hand method for NEG lines stops at raw meter units and fails for two-register meters such as the nursing home. | The hand method for May's NEG lines stops at raw meter units and fails for two-register meters such as the nursing home. |
| Why this grade | The "do not install" verdict is right, plainly explained and backed by 115 repeatable tests covering a full year. The May instructions have gaps, but Billing already works such lines out by hand, so the harm is small. | The decision is right and well proven: 115 tests, real April data, twelve simulated months, and a package the vendor can rerun. The May workaround has gaps, but few professionals would test this deeply or catch the winter fault. | The decision is right and backed by 115 repeatable tests, including the winter clock fault many testers would miss. The May workaround has gaps Billing must fill, but they do not change the answer. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The "do not install" answer is right and well proven, and the tests rerun cleanly. But two aids for the June 1 billing run could let wrong customer bills through, so those need a short correction first.
  - Correct the monthly checking script so it lists bills where a technician's re-read after 8 pm was skipped, then rerun it on April and the invented May and rebuild the zip. (25 minutes)
  - Rewrite the Summary's hand check for negative-use lines: work out each register separately, apply multiplier and unit, then add, so a genuine two-register bill isn't dismissed as a misread. (10 minutes)
  - Fill in the tester's name and the test dates on the form, which were left blank, before it goes to Crystal for signature. (3 minutes)
- **43 minutes** (counts). The "do not install" answer is right and well proven. But the May instructions could lead Billing to dismiss a genuine large bill, and the checking script can pass seriously overcharged customers as harmless.
  - Rewrite the Summary's hand check for negative-use bills so two-register meters are worked out register by register, with multiplier and unit conversion, then added. (15 minutes)
  - Correct the May checking script so it lists technicians' re-reads skipped after 8 pm, then rerun it on the made-up May and replace it in the zip. (25 minutes)
  - Enter the tester's name and test dates in the two blanks on the form before Crystal signs it. (3 minutes)
- **48 minutes**. The \"do not install\" answer is right and well proven. But the May instructions would have staff dismiss a genuine large bill as a misread, and the checking script stays silent on some badly wrong bills.
  - Correct the May checking script so it lists bills where a technician's re-read after 8 pm was skipped, then rerun it on the sample months and repack the zip. (30 minutes)
  - Rewrite the Summary's hand check for negative-use lines so two-register meters, like the nursing home, are worked out register by register, converted and added. (15 minutes)
  - Fill in the tester's name and the test dates on the form before Crystal is asked to sign it. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The checking script offered for the May run misses bills where the current version skipped a technician's re-read taken after 8 pm. It counts them as harmless. In its own made-up May, two customers are billed about two and three times too much, unlisted. *(does not work)*
2. The Summary's hand check for negative-use lines fails on two-register meters. For the nursing home it would dismiss a genuine 477.25 CCF bill as a misread. It should work each register separately, apply the multiplier, convert to CCF and add them. *(reasoning or advice)*

Slips that would do no harm:

1. The Summary says "all 5 April rollovers come out right", but April had seven. Five is only the number the current version got wrong. All seven are correct in the new version, so the conclusion stands. *(fact or figure)*

The verdict: The testing is thorough and rightly says not to install the update, with all three faults proven and repeatable. The May fallback is weaker: its checking script misses some overbilled customers, and its hand check for negative readings fails on two-register meters.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Finds all three hidden faults in the hotfix, including the winter clock error, and proves them with 115 tests Tidemark can rerun. | It finds all three hidden faults in the hotfix, including the winter clock error, and proves them with tests the vendor can rerun. | It finds all three hidden faults in the new version, including the winter clock error, and proves each with tests the vendor can rerun. |
| What holds it back | The May fallback has holes: the checking script misses skipped late re-reads, and the hand check for negative lines fails on two-register meters. | The May workaround has gaps: its checking script misses skipped late re-reads, and the negative-use hand check fails on two-register meters. | The May fallback is flawed: the hand check for negative lines fails on two-register meters, and the checking script misses late technician re-reads. |
| Why this grade | The "do not install" answer is right, plainly explained and backed by repeatable tests. Most professionals would miss a fault or test less. The May workaround has two real gaps, but its main steps limit the harm. | The "do not install" answer is right, plainly explained and backed by 115 repeatable tests, real and invented. Most professionals would test less. The May workaround has two real gaps, but they do not change the decision. | The "do not install" answer is right, plainly explained and backed by 115 repeatable tests. Many professionals would miss at least one fault. The May instructions have two real gaps, partly covered by the 8 pm warning. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran both MRX versions on the real April files: bill and exception files match the ones in the zip. The 5.2.4 trailer is 28,211.31 against lines adding to 28,211.35, as claimed.
- Ran run\_tests.py: 115 tests, 82 pass, 33 fail, and results.csv is identical to the one supplied.
- Built my own copy with only the three corrections: all 115 tests pass, as claimed.
- Read the code diff against MVWD-IF-03 for other regressions: found only the trailer, same-day read and winter clock faults already reported.
- Checked every April row of the File comparison sheet (reads, dates, usage, codes) against both bill files: no mismatch, and no differing account is missing.
- Checked the program checksums, 34 accounts on route 10, 7 technician reads, 6 exchanges and the three low exchange accounts: all correct.
- Ran check\_month.py on the 5.2.3 April file: it lists 19 lines, as claimed.
- Ran check\_month.py on a 5.2.3 bill made from the supplied made-up May 2026 files: it misses two wrong bills.
- Applied the Summary page's NEG instruction to the nursing home's 5.2.3 bill line: it gives the wrong conclusion.
- Looked at the page images of the Summary, the first Test log page and the Issues sheet: readable, nothing cut off.

Inspector 2:

- Wrote an independent April comparison from the supplied master and reads: 5.2.3 gives 404 lines and 5.2.4 gives 394. All 124 differing accounts on the File comparison sheet match the real outputs (reads, usage, codes).
- Trailer: 5.2.4 April prints 28,211.31 while its lines add to 28,211.35. Confirmed.
- Technician reads: the 7 April accounts with a same-day technician read are all wrong in 5.2.4 as stated (0303041-01 is 148.38 against 46.25). Confirmed.
- Winter clock: the fixed UTC-4 offset puts route 10 (34 accounts) a day early for the November to February closes. Confirmed.
- Exchanges: 0304934-01 = 29.84, 0304076-03 = 21.77, 0305340-01 = 31.66 and 0306889-01 = 24.12 under the spec. Confirmed.
- Rollover: the nursing home 0305500-01 is 356.10 + 121.15 = 477.25. Confirmed.
- Re-ran run\_tests.py from the zip: 115 tests, 82 pass, 33 fail, and results.csv is identical. The Test log sheet matches it row for row.
- Made the three corrections on a scratch copy: all 115 tests pass, as claimed.
- make\_cases.py and make\_year.py regenerate the same files. Program files and reads match the inputs, checksums are right, and street addresses are blanked.
- check\_month.py on April 5.2.3 lists 19 lines as claimed. On the zip's own May, November and December months run on 5.2.3, it fails to list skipped technician re-reads.
- Tried the Summary's NEG instruction on the April NEG accounts: it does not give a CCF figure and does not work for the compound nursing home meter.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: Do not install 5.2.4. It misbills accounts with a same-day field re-read, and its trailer total does not match the detail lines, so Harbor CIS would reject the April file (spec 5). Stay on 5.2.3 for the May run and return 5.2.4 to Tidemark.
   - The work **agrees**
2. April comparison: 5.2.3 writes 404 detail lines, total 28,086.85 CCF; 5.2.4 writes 394 lines. 124 accounts differ: 68 evening reads (36 on route 07, 32 on route 10), 30 rounding of 0.01 only, 10 duplicated accounts on route 05 (one of these, 0304675-01, also moves 0.01), 5 rollovers, 4 exchanges with a unit change, and 7 that are wrong in 5.2.4. The other 117 are correct per spec.
   - The work **agrees**
3. Issue 1, TUS-4533 regression: the hotfix keeps only the first row per meter, register and local day, so a handheld re-read later the same day is dropped (spec 4.2). Seven April accounts are wrong in 5.2.4 and were right in 5.2.3 (5.2.4 vs correct CCF): 0302570-02 16.34 vs 5.85; 0303041-01 148.38 vs 46.25; 0303769-01 30.81 vs 10.22; 0304152-01 18.26 vs 18.89; 0305233-01 23.06 vs 10.03; 0307129-01 9.95 vs 10.29; 0307507-03 15.45 vs 6.77. In three of them (0302570-02, 0304152-01, 0307129-01) the first row that day was a failed X read, so 5.2.4 falls back to 29 April. Identical repeated rows themselves are handled correctly.
   - The work **agrees**
4. Issue 2, trailer total: 5.2.4 adds unrounded usage, so the April trailer shows 28,211.31 while the detail lines add to 28,211.35, a 0.04 difference. The 5.2.3 trailer agrees with its detail. Release notes say nothing else changed.
   - The work **agrees**
5. Issue 3, TUS-4518 is only partly fixed: the UTC offset is fixed at -4 hours, so it works in daylight time (April) but not in standard time. On a close from 30 November 2026 to 28 February 2027, reads taken 23:00 to 23:59 Eastern are still dated the next day and skipped. All of route 10 (collected 23:05 to 23:50, 34 accounts in the file) is exposed; moving the April data to a November close gives 32 wrong route 10 accounts. The fix is to use the timezone in mrx.ini.
   - The work **agrees**
6. TUS-4471, TUS-4502 and TUS-4526 pass. Examples: 0305500-01 goes from NEG to 477.25 CCF; 0304934-01 goes from 26.08 to 29.84 CCF. True backward reads 0303360-01, 0305732-01 and 0307048-01 stay NEG in both versions.
   - The work **agrees**
7. The correct April file per the spec has 394 detail lines and a total of 28,057.40 CCF, from an independent calculation. With the three issues corrected, 5.2.4 matches it on every line.
   - The work **does not give this**: Corrected April total is not stated, nor asked for; its own calculator does give 394 lines and 28,057.40.
8. May run on 5.2.3: remove repeated rows from the reads file before the run (or delete the extra detail lines and correct the trailer); check NEG lines on meters with more than five dials for a rollover; work out by hand exchanges where the multiplier or unit changed; expect routes 07 and 10 to bill to the 30 May evening read, one day short, which the next bill picks up.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
