# Write requirements for the cotton offer sheet

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 15982

> **O\*NET task:** Prepare requirements documentation for use by software developers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the software requirements document and acceptance test workbook for replacing a cotton cooperative's hand-built daily price sheet with an automated system. |
|:---|:---|
| Employer (invented) | Yellow House Cotton Marketing Cooperative, Lubbock, TX |
| To hand over | Word requirements specification and Excel acceptance test workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 30) |
| Left for a person after the AI | **50 minutes**, so 97.2% of a person's time is saved (three judges: 43 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bryan Hunt <bhunt@yhcotton.coop>  
> **To:** Luz Yang <lyang@yhcotton.coop>  
> **Date:** Thursday, July 16, 2026, 2:12 PM  
> **Subject:** FW: Price Floor offer sheet - need requirements before we can start
>
> Luz,
>
> This one's yours. Write the requirements document for the offer sheet build, in Word, on IT's template. With it, an Excel workbook of acceptance tests: the full July 16 sheet, all five regions, worked under the new rules, plus the boundary and failure cases.
>
> Paul's workbook is how we do it now. Tuesday's session notes are how we want it. Where they differ, the notes win. Two items are parked at the end of the notes; carry them as open.
>
> I need both by noon Wednesday, July 22. Peter, Anthony and I sign off, then his team builds.
>
> Bryan
>
> ---------- Forwarded message ----------  
> **From:** Peter Bradley <pbradley@yhcotton.coop>  
> **To:** Bryan Hunt  
> **Cc:** Abigail Morrison  
> **Date:** Thursday, July 16, 2026, 11:24 AM
>
> Bryan,
>
> The sprint starts July 27. Neither of my developers has worked with options, and they shouldn't have to dig formulas out of a spreadsheet. Before then I need a document that tells us:
>
> - what to read from each file and table, in what units, and what to do when it's missing or wrong
> - the calculation, step by step, with the rounding
> - what gets written to PFC_OFFER, and who can do what
> - tests with inputs and expected numbers we can automate
>
> We'll build from that document and nothing else.
>
> Attached:
>
> - PFC_Offer_Sheet_v3.2.xlsx (Paul's, as of this morning)
> - Session_notes_2026-07-14.docx
> - IT-T07_SRS_template.docx
> - Vendor_file_layout_rev4.1.pdf
> - CTSETL_20260715_F.csv and TSOFR_20260715.csv (last night's settlements and the matching rates)
> - GCS_tables_20260716.xlsx
> - Price_Floor_Contract_terms_2026.pdf
>
> Peter

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CTSETL\_20260715\_F.csv](inputs/CTSETL_20260715_F.csv) · CSV table, 28 KB
- [GCS\_tables\_20260716.xlsx](inputs/GCS_tables_20260716.xlsx) · Excel workbook, 20 KB
- [IT-T07\_SRS\_template.docx](inputs/IT-T07_SRS_template.docx) · Word document, 39 KB
- [PFC\_Offer\_Sheet\_v3.2.xlsx](inputs/PFC_Offer_Sheet_v3.2.xlsx) · Excel workbook, 19 KB
- [Price\_Floor\_Contract\_terms\_2026.pdf](inputs/Price_Floor_Contract_terms_2026.pdf) · PDF, 3 KB
- [Session\_notes\_2026-07-14.docx](inputs/Session_notes_2026-07-14.docx) · Word document, 40 KB
- [TSOFR\_20260715.csv](inputs/TSOFR_20260715.csv) · CSV table, 1 KB
- [Vendor\_file\_layout\_rev4.1.pdf](inputs/Vendor_file_layout_rev4.1.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SRS-2026-11\_Acceptance\_Tests.xlsx](output/SRS-2026-11_Acceptance_Tests.xlsx) · Excel workbook, 139 KB
- [SRS-2026-11\_Price\_Floor\_Offer\_Sheet.docx](output/SRS-2026-11_Price_Floor_Offer_Sheet.docx) · Word document, 67 KB

SRS-2026-11\_Price\_Floor\_Offer\_Sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SRS-2026-11_Price_Floor_Offer_Sheet.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SRS-2026-11_Price_Floor_Offer_Sheet.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Bryan,
>
> The requirements document and the test workbook are ready for you, Peter and Anthony to review. The document is SRS-2026-11, on IT's template, 21 pages. The workbook has 98 system tests and 66 single-step cases, and every requirement has at least one. I calculated the July 16 prices two independent ways and they agree. The tests themselves can't be run until there is a build.
>
> **July 16 under the new rules**
> - All 60 prices are open, Kansas included.
> - Of the 48 prices Paul's workbook also has, 44 are the same. The four May 75.00 floors come out 0.05 lower.
> - Matching July 16 does not prove the build is right. Nine likely mistakes, including rounding the floor to the nearest 0.05, leave every July 16 floor unchanged. The boundary tests catch all nine, so please don't accept a build on the July 16 sheet alone.
>
> **Questions for you**
>
> The first three are due July 24, before the sprint. The fourth is due August 7, with P2.
> 1. If a good settlement file arrives after 7:30, may Paul start a run by hand? I wrote no, as the notes say.
> 2. Does the 10:00 cut-off also stop a correction to a sheet already published? I wrote no; a correction can be approved until 1:15.
> 3. "Draft within 2 minutes of good files arriving" conflicts with trying every 15 minutes. May we measure from the start of the try? I assumed so.
> 4. Only you can release a HOLD. If you are out on a limit day there is no sheet, even with a backup approver. Should someone else have that right? I wrote you only.
>
> **Questions for others**
> - **Peter:** the Grower Contract System (GCS) has no place for expiry dates, day-only changes, the action log or role members. I proposed new tables in section 8.7, and he needs to agree to them by July 24.
> - **Anthony:** may one person change a basis for the day, rerun, and approve the result alone? The notes allow it, so I did too, with a log entry and a warning on the draft.
> - **Paul:** his workbook has no Kansas column, so the parallel run can't check Kansas unless he adds one by August 21.
> - **Julia:** should the email list be told when a sheet is suspended? The notes mention only the portal. I also need her assistants' names and the Network IDs.
>
> P1 and P2 are carried as open, with the owners and dates from the notes. Section 12 also lists 14 smaller assumptions, each with a named owner; they stand unless someone objects by sign-off. Signatures and dates are blank.
>
> Files are in output/:
> - SRS-2026-11_Price_Floor_Offer_Sheet.docx
> - SRS-2026-11_Acceptance_Tests.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 4 | 3 |
| Without it | 25 minutes | 2 | 5 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The pricing rules, expected prices and tests are right and complete enough to build from. One record-keeping gap would make audit replays disagree with what was published, and the auditor signs off on this.
  - Require the system to also keep the bale totals it rereads at publication, so an audit replay shows the same open or full status growers saw, and add a test. (20 minutes)
- **25 minutes** (counts). The pricing rules, expected prices and failure cases are sound and complete enough to build from. Two short requirements are missing, and developers working only from this document would leave out something audit and testing need.
  - Require the system to also keep the bale totals it rereads at publication, so an audit replay shows the same full or open months growers saw. (15 minutes)
  - Add a requirement for a test setting that outputs each intermediate calculation value, because one acceptance test depends on it and the developers build only from this document. (10 minutes)
- **35 minutes**. The prices, rules and expected results are right and clear enough to build from. A few small gaps need closing first, mainly that an audit replay could show a different status from the one published.
  - Require the bale totals read at publication to be saved too, and have audit replays use them, so a replay shows the same open or full status growers saw. (20 minutes)
  - Add a stated requirement for a switchable output of the step-by-step calculation values, because one acceptance test depends on it and the developers build only from this document. (10 minutes)
  - Say in the two rerun tests that the result should carry version 2, so automated checks do not fail a correct system. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Records are kept only as they stood when the draft was run, but bale totals are read again at publication. If a month fills in between, an audit replay shows it open, not full. The publication-time totals must be kept too. *(missing)*
2. Test AT-102 tells the tester to switch on a step-by-step output of intermediate values. The requirements never ask for one, so a system built from the document alone could not run this test. It should be a stated requirement. *(missing)*

Slips that would do no harm:

1. Tests AT-508 and AT-506 rerun the sheet but expect rows marked version 1. The document's own rule makes a rerun version 2, so an exact automated comparison would fail a correct system on that field. *(fact or figure)*
2. The warning for a filled-in volatility always names two strikes. When only one side has a value, the nearest strike alone is used, and no wording is given for that case, though test AT-113 triggers it twice. *(missing)*
3. The test workbook says its formula matches every standard vendor call price to within 0.01. Using the document's own day count, 34 of 144 miss, by up to 0.021. The expected offer prices are still right. *(fact or figure)*
4. The list of likely build errors says using trading days for time to expiry makes 60 floors and 60 premiums wrong. With market holidays left out, as the document defines trading days, it is 25 and 40. *(fact or figure)*
5. A comma is missing in the background section, so a June 16 typing error and Paul's July 1 absence run together as if they were one event. *(wording)*

The verdict: The pricing rules and all 60 July 16 floors are right, and the document is clear enough for developers new to options. Two gaps need fixing before sign-off: audit replays can show the wrong status, and one test needs an output nobody specified.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It gives developers new to options every formula, unit, rounding rule and failure action, backed by 16 full runs of exact expected numbers. | Developers new to options get every rule, unit and rounding step, a full worked example, and 16 complete sets of expected rows to automate against. | Developers new to options can build from it: every input, step, rounding and failure is spelled out, with 960 expected rows to test against. |
| What holds it back | Bale totals re-read at publication are not required to be kept, so an audit replay could show a full month as open. | Bale totals read at publication are not required to be kept, so an audit replay could show a month open that was published as full. | Bale totals re-read at publication are not required to be kept, so an audit replay could show a full month as open. |
| Why this grade | Developers could build from this alone, and the July 16 prices are right. It catches traps and conflicts most would miss. The audit-record gap and one unsupported test each need only a line or two to fix. | All 60 expected prices are right, the template is fully followed, and conflicts in the notes are raised with owners and dates. The two real gaps each need about one added sentence, so most professionals would deliver less. | All 60 July 16 prices are right, the template is complete, and it finds real gaps in the session notes. The audit-record gap and one unsupported test are short fixes before sign-off; most professionals would leave more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **43 minutes**. All 60 July 16 prices recalculated correctly and the rules follow the session notes. But developers build from this document alone, and a few rules conflict or leave gaps affecting audit replay, late corrections and testing.
  - Require the software to also keep the contract totals read at publication, so audit can reproduce the published sheet, and extend the replay test to cover it. (20 minutes)
  - Settle what happens when a corrected sheet is rejected after 10:00 am, and make the rerun cut-off agree with the 1:15 pm correction deadline throughout. (10 minutes)
  - Add a requirement that the test system can show its intermediate calculation values, because one test depends on it and developers build only from this document. (8 minutes)
  - Make the document and the tests agree on whether the 'file missing or failed' message is logged on the ninth try. (5 minutes)
- **50 minutes** (counts). The prices are right and the document is thorough enough to build from. But developers will follow it literally, and a few rules would break audit replay, block some late corrections, or make correct software fail its tests.
  - Require the system to also save contract totals and statuses at publication, so audit can reproduce the published sheet, and add a replay test for a month that fills beforehand. (25 minutes)
  - Say clearly that a rejected correction can be rerun until 1:15 pm, not only until 10:00 am, and add a test for it. (10 minutes)
  - Add a requirement that the software can show its intermediate calculation values, because one test depends on it and developers build only from this document. (10 minutes)
  - Make the document and tests agree on whether the "file missing or failed" message is logged on the ninth and last try. (5 minutes)
- **50 minutes**. The prices, rules and tests are sound and thorough. But developers will build from this document alone, and a few gaps would give them the wrong audit replay, a blocked correction and tests that cannot pass. All are quick to fix.
  - Require the software to keep the contract totals and statuses used at publication, so audit can reproduce the published sheet, and add a replay test for a month that fills up. (25 minutes)
  - Say that a rejected correction to a published sheet can be rerun until 1:15 pm, not 10:00 am, and add a test for it. (10 minutes)
  - Add a requirement that the software can show its intermediate calculation values, because one acceptance test depends on seeing them. (10 minutes)
  - Make the document and tests agree on whether the "file missing or failed" message is logged on the ninth and last try. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Audit must be able to reproduce any past sheet, but the document keeps contract data only as it stood at the first run. If a month fills up before publication, a replay shows it open, not full. The replay test would not catch this. *(reasoning or advice)*
2. The document says a rerun after a rejection is allowed only until 10:00 am, yet elsewhere lets corrections run until 1:15 pm. If a corrected sheet is rejected after 10:00, growers could have no prices for the rest of the day. *(reasoning or advice)*
3. One test needs the software to show its intermediate calculation values ("step output"), but the requirements never ask developers to build that. They were told to build from this document alone, so the test could not be run. *(missing)*
4. The document logs the "file missing or failed" message on tries 1 to 8 only, while the tests expect it on every one of nine tries, with an exact match. A build that follows the document would fail those tests. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says its formula matches the vendor's option prices to within 0.01. That holds, almost exactly, only when days are counted from July 15. Counted from July 16, as the document specifies, 34 of 144 miss. The note should say so. *(fact or figure)*
2. The glossary says a serial option expires in a month without its own futures, such as November. That option actually expires in October, which has futures. It should say the option is named for a month without futures. *(fact or figure)*
3. In the background section a comma is missing between two causes of late sheets, so the June 16 typing error and Paul's July 1 absence run together. *(wording)*

The verdict: The pricing rules and all 60 July 16 prices are right, and the boundary cases check out. A few gaps need fixing before the build: replaying past sheets, late corrections, and two places where the tests and the requirements do not match.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Gives developers new to options an exact step-by-step calculation, a worked example, and boundary tests that catch mistakes the July 16 sheet would hide. | All 60 July 16 prices are right, and the boundary tests catch build mistakes that the July 16 sheet alone would miss. | All July 16 prices are right, and boundary tests catch nine likely build mistakes that the July 16 sheet alone would hide. |
| What holds it back | A few rules conflict or fall short: replay ignores bales re-read at publication, reruns after a rejection stop at 10:00, and first-failure logging differs from the tests. | A few edge rules are incomplete or inconsistent: audit replay after a month fills, reruns after 10:00, and the ninth-try log message. | Replay for audit misses bale counts re-read at publication, and a few rules on retries, corrections and test output contradict or are missing. |
| Why this grade | The prices are right, every rule from the meeting is covered, and the tests are unusually thorough. The confirmed gaps are real but few, and short edits before sign-off would fix them. Most professionals would leave more holes. | Developers new to options could build from this. I recalculated the July 16 prices and they match. The confirmed faults sit in rare cases and take a few line edits at sign-off; most professionals would leave more gaps. | Developers new to options could build from this. The prices I recalculated matched, the traps in the data were caught, and open questions have owners. The few contradictions are real but take short edits before the sprint. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-priced the July 16 sheet from the raw CTSETL, TSOFR and GCS files in my own code: all 12 premiums and 60 floors match the SRS and the workbook.
- Rebuilt the input data for all 16 runs (R01 to R16) and compared strike, futures, vol, rate, premium, fee, basis, floor and status on all 960 Expected\_Rows: no differences. Trailer counts 315 and 233 are right.
- Re-ran 18 of the 20 wrong builds, leaving out the serial-option and trading-day cases: the July 16 cell counts match, and the nine listed mistakes do leave every July 16 floor unchanged.
- Compared with workbook v3.2: 44 of 48 floors are equal and the four May 75.00 floors are 0.05 lower, as stated.
- Recalculated the rate, discount factor and call value unit cases (AT-231 to 238, AT-242 to 244) and the worked example in 7.2: all correct.
- Checked coverage: 98 system tests, 66 unit cases and 74 requirements. The Coverage sheet and SRS section 11 agree with the IDs on the tests.
- Checked the committed bales (30,760, 17,310 and 7,020), the basis row choice, holiday and settlement dates, and rate file look-back dates: all correct.
- Checked each session-note rule, both parked items and all 13 template sections: all are carried into the SRS. It renders at 21 pages, as the message says.
- Tested the Read\_me claim that the formula matches vendor call settlements to within 0.01: it fails for 34 of 144 calls when days are counted as the SRS says.
- Read the status table, cut-off times and correction rules against each other: found one conflict, on rerunning after a rejected correction.

Inspector 2:

- Independent Python rebuild of the new rules from the raw inputs: all 60 July 16 cells and all 960 Expected\_Rows (R01 to R16) match on strike, futures, vol, rate, premium, fee, basis, floor, status, call value and raw floor
- Committed bales recounted: Z6 30,760, H7 17,310, K7 7,020, as stated
- Trailer counts for the altered files recounted (450, 315, 233): correct
- Rate, discount factor and call value unit cases (AT-231 to 238, AT-242 to 244) and the section 7.2 worked example recomputed: correct
- Six of the listed wrong builds rerun through all 16 runs: July 16 floor effects and run counts match Wrong\_Builds
- v3.2 comparison checked: 44 of 48 floors the same, the four May 75.00 floors 0.05 lower
- Test counts (98 and 66) and the coverage tables in the Word file and workbook checked against the test rows: consistent
- Workbook recalculated in LibreOffice: no value changed and no errors
- Read\_me vendor settlement claim tested on all 121 standard calls that have a vol: fails with the SRS day count
- Session notes compared with the FR, CR and NF rules, roles, timetable, alerts and parked items: followed, and gaps are flagged as open questions or assumptions
- Word file rendered: 21 pages, all 13 template sections present, no layout faults seen

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. July 16 strikes and rounded premiums (c/lb), from Black-76 on July 15 final settlements, vendor call vol plus 1.50, simple SOFR discounting, premium rounded up to 0.01: Z6 69 at 3.07, 71 at 2.31, 73 at 1.72, 75 at 1.27; H7 70 at 4.12, 72 at 3.35, 74 at 2.70, 76 at 2.17; K7 71 at 4.60, 73 at 3.84, 75 at 3.19, 77 at 2.65.
   - The work **agrees**
2. July 16 floors, low to high strike, rounded down to 0.05. South Plains: Z6 59.65/60.40/61.00/61.45, H7 59.05/59.80/60.45/61.00, K7 58.90/59.65/60.30/60.85. Rolling Plains: Z6 59.40/60.15/60.75/61.20, H7 58.80/59.55/60.20/60.75, K7 58.60/59.35/60.00/60.55. Panhandle: Z6 59.15/59.90/60.50/60.95, H7 58.55/59.30/59.95/60.50, K7 58.40/59.15/59.80/60.35. Oklahoma: Z6 58.90/59.65/60.25/60.70, H7 58.30/59.05/59.70/60.25, K7 58.10/58.85/59.50/60.05. Kansas: Z6 58.40/59.15/59.75/60.20, H7 57.80/58.55/59.20/59.75, K7 57.60/58.35/59.00/59.55. All 60 cells are OPEN.
   - The work **agrees**
3. Interpolated Term SOFR and discount factors, interpolating on the DAYS column (94, 186, 367) and using 1/(1 + rate x days/360): Z6 120 days, 3.56957%, 0.988241; H7 211 days, 3.50932%, 0.979846; K7 274 days, 3.4703%, 0.974267.
   - The work **agrees**
4. Blank vendor vols are interpolated in strike: K7 73 = 19.20% (72 at 19.08, 74 at 19.32); K7 77 = 19.65% (76 at 19.52, 79 at 19.91, because 78 is also blank). Serial options U6, X6 and F7 are excluded.
   - The work **agrees**
5. Capacity on July 16, cap less SIGNED plus PENDING 2026-crop bales in PFC\_CONTRACT: Z6 45,000 - 30,760 = 14,240; H7 25,000 - 17,310 = 7,690; K7 10,000 - 7,020 = 2,980. No month is FULL.
   - The work **agrees**
6. Stop rule: exactly 21 days to expiry is still offered, 20 is CLOSED. Last sheet dates are October 23, 2026 for December, January 22, 2027 for March, and March 25, 2027 for May (the 21-day date, March 26, is a market holiday).
   - The work **agrees**
7. Against Paul's workbook on the four common regions, only the May 75.00 strike changes: 0.05 lower in each region (South Plains 60.30 against 60.35). The simple SOFR discount factor moves the premium from 3.18 to 3.19 and the floor now rounds down instead of to nearest. K7 73 and 77 premiums drop (3.85 to 3.84, 2.67 to 2.65) with no change in floor.
   - The work **agrees**
8. Cell status is checked CLOSED, then FULL, then NQ. A floor equal to 55.00 is OPEN, below it is NQ. 100 bales left is OPEN, 99 is FULL. The two parked items (gins without email, Julia Kelley, July 31; backup approver, Bryan Hunt, August 7) are carried as open items.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
