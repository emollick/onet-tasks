# Build a counterparty credit exposure workbook

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › everyday assignment for O\*NET task 21610

> **O\*NET task:** Contribute to development of risk management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a formula-driven Excel workbook that measures a public utility's power-trading counterparties against policy credit limits, run for November month end and reusable every month. |
|:---|:---|
| Employer (invented) | Tidemark Energy Risk Advisors, Seattle, WA |
| To hand over | Excel workbook and short reply email |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **14 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, 5 minutes; three more on the confirmed mistakes: 12 minutes, 14 minutes, 14 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Marshall, Treasurer, Public Utility District No. 1 of Wahluke County  
> **To:** Caleb Castro, Tidemark Energy Risk Advisors, Seattle (caleb.castro@tidemarkenergyrisk.com)  
> **Date:** Tuesday, December 8, 2026  
> **Subject:** Credit exposure workbook, November month end
>
> Caleb,
>
> We have been working out counterparty credit by hand every month and I want to stop. Please build us an Excel workbook that does it, run for November 30, 2026.
>
> What I need in it:
>
> 1. The committee page, one landscape page, with the same columns and order as our October report (attached for layout). List the exceptions and required actions underneath.
> 2. A page showing how each counterparty's limit and exposure was built up, so I can trace any number on the committee page back to the deals and open items.
> 3. Limits, exposure, status and tenor worked out the way Appendix C of our risk policy says. Keep the policy figures (caps, percentages, tenors, the 80% line) in one place where I can change them if the Commission does.
> 4. Checks that tell us when a paste has gone wrong, such as a deal with a counterparty code that isn't on the master, or a deal running past the end of the curve.
> 5. A short instructions tab.
>
> From December on, Elijah West will run it. He will change the report date and paste in the same four exports, and everything should update from there. Please leave room for 300 deals, 200 open items, 25 counterparties and 25 credit support records. We are on Microsoft 365 desktop Excel and IT blocks macros, so formulas only.
>
> The four November exports are attached, with Elijah's notes on the fields and the control totals for this pull.
>
> In your reply, give me a few lines on who is over or close to their limit this month and why. I have to notify Vincent Sullivan, our General Manager, of any Reds.
>
> I need it by Tuesday, December 15. The committee meets on Thursday the 17th.
>
> Thank you,  
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Credit\_Report\_2026-10-31.pdf](inputs/Credit_Report_2026-10-31.pdf) · PDF, 36 KB
- [ERM\_Policy\_Appendix\_C\_Counterparty\_Credit.pdf](inputs/ERM_Policy_Appendix_C_Counterparty_Credit.pdf) · PDF, 38 KB
- [ar\_ap\_open\_items\_2026-11-30.csv](inputs/ar_ap_open_items_2026-11-30.csv) · CSV table, 3 KB
- [counterparty\_master\_2026-11-30.xlsx](inputs/counterparty_master_2026-11-30.xlsx) · Excel workbook, 8 KB
- [deal\_book\_2026-11-30.csv](inputs/deal_book_2026-11-30.csv) · CSV table, 8 KB
- [export\_field\_notes.txt](inputs/export_field_notes.txt) · text, 2 KB
- [midc\_forward\_curve\_2026-11-30.xlsx](inputs/midc_forward_curve_2026-11-30.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Wahluke\_Counterparty\_Credit\_2026-11-30.xlsx](output/Wahluke_Counterparty_Credit_2026-11-30.xlsx) · Excel workbook, 341 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Latoya,
>
> The credit exposure workbook is attached, run for November 30, 2026. Two counterparties are Red and three are Yellow. All seven of Elijah's control totals agree, and none of the paste checks found a problem. District exposure is \$15,538,114.
>
> **Red: notify Vincent Sullivan**
>
> C.6 gives you one business day, so please don't wait for the 17th. Both also need a cure plan for that meeting.
>
> - **Sound & Straits Energy: 164.4% used, \$1,643,536 against \$1,000,000.**
>   - **Cause:** The November 12 rating change left it at BBB-/Baa3, which is Tier 4. Its limit fell from \$3,000,000 to \$1,000,000. Exposure rose only about \$192,000 from October.
>   - **Cure:** It would take \$643,536 of collateral to get back to 100%, or just over \$1,054,000 to get below 80%. Collecting the \$64,208 past due (promised for December 4) would still leave it near 158%.
>   - **Tenor exception:** Deal WP26-0016 runs to December 31, 2028, and the latest date now permitted is May 31, 2028. It may run off.
> - **Tule Plain Renewables: \$317,836 of exposure and no credit available.**
>   - **Cause:** Its \$750,000 letter of credit expires December 22. That is 22 days after the report date, so it counts at zero.
>   - **Cure:** A renewal would bring it to about 42%, Green. Please check before the 22nd whether the letter lets you draw if it isn't renewed.
>
> **Yellow: your review before any new deal that adds exposure**
>
> | Counterparty | October | November | Room left | Why it is close |
> |---|---|---|---|---|
> | Cascade Interior | 81.9% | 82.0% | \$269,949 | The \$1,500,000 guaranty caps its limit |
> | Blue Mesa | 98.3% | 81.7% | \$548,119 | \$2,974,519 of mark-to-market in our favor, partly offset by what we owe them |
> | Okanogan Highlands | 95.6% | 80.7% | \$88,633 | No netting, so our payables to them don't reduce exposure |
>
> **Coming up:** Meridian Basin's \$400,000 letter of credit expires January 20. It will count at zero on December 31 unless the renewal is in hand. Meridian would still be Green at today's exposure.
>
> **About the workbook**
> - **Control totals:** Besides changing the date and pasting the exports, Elijah should type in the new control totals each month. If he doesn't, those checks are skipped and flagged.
> - **Tracing:** The Trace tab lists every deal, open item and credit support record behind any one counterparty's numbers.
> - **Warning line:** A red "do not use yet" line appears on the committee page until every failed check is fixed.
> - **White space:** The committee page has a gap above the exceptions because the table holds 25 counterparties. You can hide the blank rows, and the workbook warns you if a hidden row is needed later.
> - **Exceptions list:** It holds 20 lines, and each Red takes two. The workbook warns you if a month needs more.
> - **Prepared by:** I left this blank on the Setup tab for you to fill in.
> - **Testing:** The results match a separate calculation I ran, including a test with 300 deals and 25 counterparties. I tested in LibreOffice, not Excel, so please open it and print the committee page once before the 17th.
>
> Caleb
>
> Files are in /work/output:
> - Wahluke_Counterparty_Credit_2026-11-30.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 14 minutes | 2 | 0 |
| Without it | 18 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The November figures, statuses and committee page are right and traceable. But the explanation the Treasurer needs for the General Manager is missing, and one monthly step would trip up the December run.
  - Write the requested short note on who is over or near their limit and why, including Sound & Straits' November 12 downgrade and Tule Plain's expiring letter of credit. (15 minutes)
  - Correct the monthly steps to select the whole sheet when clearing and copying, because the current instruction leaves last month's prices in place. (3 minutes)
- **18 minutes** (counts). The workbook's November figures, limits and statuses are right and the committee page is ready. But the requested explanation for the General Manager's notice is missing, and one monthly step fails on the price sheet.
  - Write the short note the Treasurer asked for: who is over or near their limit and why, including the November 12 downgrade that cut Sound & Straits' limit. (15 minutes)
  - Correct the monthly steps to say press Ctrl+A twice when clearing and copying, so last month's prices are not left behind. (3 minutes)
- **19 minutes**. The November figures match the policy and the exports, and the committee page is ready. But the explanation the Treasurer needs for the General Manager is missing, and one monthly step would trip up December's run.
  - Write the missing note on who is over or near their limit and why, including that Sound & Straits' November 12 downgrade cut its limit from \$3,000,000 to \$1,000,000. (15 minutes)
  - Correct the monthly steps so Elijah presses Ctrl+A twice when clearing and copying; once picks up only the price sheet's title lines and leaves last month's prices. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The Treasurer asked for a few lines on who is over or near their limit and why. None were supplied, and the workbook never says Sound & Straits went Red because a November 12 downgrade cut its limit from \$3,000,000 to \$1,000,000. *(missing)*
2. The monthly steps say to press Ctrl+A once to clear and copy each sheet. On the price curve a blank row means this selects only the title lines, so last month's prices stay. It should say press Ctrl+A twice. *(does not work)*
3. If a deal runs past the price curve, the workbook says to get a longer curve and claims room for 120 months. Another check rejects anything but exactly 60 months, so the report stays marked DO NOT USE YET. It should accept 60 or more. *(does not work)*

The verdict: The workbook gets every limit, exposure, status and exception right, and each figure can be traced. But the requested note explaining who is over their limit is missing, and the monthly instructions fail when the new price curve is pasted in.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | worse | worse | about the same |
| Judgment | about the same | about the same | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | Every limit, exposure and status is right under the policy, and each can be traced to its deals and open items. | Every counterparty's exposure matches my independent recalculation, policy traps are handled correctly, and 77 checks plus a trace page back the numbers. | Every limit, exposure and status follows the policy correctly, and any figure can be traced to its deals and open items. |
| What holds it back | The requested note on who is over or near limit, and why, is missing, including the downgrade behind the main Red. | The requested note on who is over or near limit is missing, and the downgrade behind Sound & Straits' Red is never explained. | The requested note on who is over or near limit is missing, and nothing explains that a downgrade caused Sound & Straits' Red. |
| Why this grade | The exposures matched an independent recalculation, and the checks and tracing go beyond usual practice. The Treasurer must write her own explanation of the Reds, and two monthly-use instructions need small fixes. | The workbook is correct, traceable and ready for the committee, with stronger checks than usual. The missing explanatory note and a faulty paste instruction are real gaps, but quickly fixed, and the checks would catch the stale curve. | My recalculation matched the exposure figures, and the policy traps were handled correctly. The checks are unusually thorough and would catch a stale price curve. The missing cover note and a faulty clearing step are real but quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. November exposures match my recalculation, and limits and statuses follow the policy. The copy-step slip is obvious on screen, and the workbook's red warning catches an old price curve. Longer curves aren't expected; the export is always 60 months.
- **Nothing** (the middle answer). Every November exposure matched an independent recalculation, and the limits and warnings follow the policy. The copying instruction and curve-length faults trigger a visible warning, so they cannot slip wrong figures through, and Elijah can easily work around them.
- **5 minutes**. I recalculated every counterparty's November exposure and all matched, and the limits and warnings follow the policy. Only the written monthly steps fail, at the price sheet. The workbook would flag it, but Elijah needs steps that work.
  - Correct the monthly clear-and-copy steps so the whole price sheet is selected; as written, last month's prices stay in place and the new ones never get copied. (5 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**
  - Reword steps 3 and 4 on the Instructions tab to select the whole sheet with the corner button before clearing or copying, then try it on the price curve. (5 minutes)
  - Change the curve-length check on the Checks tab to pass at 60 months or more, relabel it "at least 60 months", and test it with a longer curve. (7 minutes)
- **14 minutes** (counts)
  - Reword steps 3 and 4 on the Instructions tab to select the whole sheet using the corner button above row 1, then try it on the price curve in Excel. (6 minutes)
  - On the Checks tab, change the curve-length test and its label from exactly 60 months to 60 or more, then test with a longer and a shorter curve. (8 minutes)
- **14 minutes**
  - Reword steps 3 and 4 on the Instructions tab to say click the corner triangle to select the whole sheet before clearing or copying, then try it on the price curve. (6 minutes)
  - Change the curve-length check on the Checks tab to pass at 60 months or more, reword its label to match, and test it with a longer and a shorter curve. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The monthly steps say to press Ctrl+A once to clear and copy each sheet. The price curve has a blank row under its title, so Excel selects only the title. Old prices stay and new ones are not copied. The steps should say to select the whole sheet. *(does not work)*
2. When a deal runs past the price curve, the workbook says to get a longer curve. Another check then rejects any curve that is not exactly 60 months, so the "do not use yet" warning stays. It should accept 60 months or more. *(does not work)*

The verdict: The November limits, exposures, statuses and exceptions are all correct and traceable, and the covering message explains them clearly. Two faults will hold up later months: the copy-and-paste steps fail for the price curve, and the advice for over-long deals leads to another error.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every limit, exposure and status follows the policy and recomputes correctly, backed by 77 checks and a tab tracing each number to its deals. | Every exposure, limit and status is right, and each traces to its deals, with 77 checks guarding the monthly paste. | Every exposure, limit and status matches an independent recalculation, and 77 checks plus a trace page make the numbers easy to trust. |
| What holds it back | The monthly clear-and-paste steps fail on the price curve tab, so Elijah will hit a stop warning in December and must work out why. | The monthly clear-and-copy step fails on the price curve tab, and the curve check rejects any curve longer than 60 months. | The monthly paste steps fail on the price curve sheet, so Elijah will hit a warning on his first run and have to work out why. |
| Why this grade | November figures are right, including the easily missed downgrade and expiring letter of credit, and the reply is ready to act on. The curve-paste slip is a nuisance, but the workbook's own checks catch it before wrong numbers go out. | I recalculated all 14 exposures and they matched. The workbook updates from policy changes and catches bad pastes. The two faults would confuse the operator in some months, but a visible warning stops wrong figures going out. | All fourteen counterparties are right, including the tricky expired-credit and downgrade cases, and the reply is ready to act on. The curve-paste mistake is a nuisance, but the workbook flags it loudly rather than giving wrong numbers silently. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every counterparty's MTM, receivables, payables and exposure from the raw exports in Python: all 14 exposures and the \$15,538,114 total match to the cent
- Worked out tier, limit, collateral, status and permitted date from Appendix C by hand: all 14 rows match (2 Red, 3 Yellow, 1 tenor exception, WP26-0016)
- Compared the Paste tabs with the input files cell by cell: no differences; all 7 control totals agree
- Checked the figures in the message (164.4%, \$643,536, \$1,054,000, 158%, 42%, room-left amounts, change from October): all correct
- Recalculated in LibreOffice with an unknown counterparty code, text dates and text amounts: each was flagged FIX and the page warning appeared
- Deal past the end of the curve: flagged FIX. Then supplied a 72-month curve, as the check advises: a different FIX appears and the warning stays
- Rolled the report date to December 31, 2026 with a shifted curve: limits, tenor dates, letter of credit treatment and meeting logic all updated
- Filled to 300 deals, 200 open items, 25 counterparties and 25 support records: all 25 exposures match an independent calculation, and the exceptions overflow is flagged
- Changed policy figures (80% line, Tier 4 cap and tenor, letter of credit days): results and statuses followed
- Hid blank rows, then live rows, on the Committee Page: the warning appears only when a live row is hidden
- Rendered the pages: the Committee Page is one landscape page, readable, with the same columns and order as October
- Followed the paste instructions against the layout of the curve file: the Ctrl+A step does not pick up the curve table

Inspector 2:

- Rebuilt all 14 limits, exposures, utilizations, statuses and tenor dates from inputs/ in separate code: every figure matches the committee page, including the 15,538,113.62 district total.
- Compared the five Paste tabs cell by cell with the source exports: no differences. All seven control totals agree.
- Checked tier logic against Appendix C: split ratings (BLMP, HRCT), guarantor substitution (CIPM, NFET, PLW2), unrated cooperative (OKHC), % of TNW limits (SWTH, UMPL, OKHC), and the lapsed CS-019 guaranty being ignored. All correct.
- Checked letter of credit rule: TULE has 22 days left and counts at zero. MRDB has 51 days and counts. An LC with exactly 30 days left counts in a test run.
- Checked netting and no-netting exposure, HRCT cash posted, index deals at zero MTM and the cancelled deal excluded. All correct.
- Checked tenor: SSEI WP26-0016 is the only deal past its permitted date (12/31/2028 against 5/31/2028). OKHC sits exactly on its date and is correctly not flagged.
- Recalculated in LibreOffice with a December 31 report date and a rolled curve: date, meeting date, limits, MTM, letter of credit treatment and exceptions all updated.
- Pasted bad data (unknown codes, a deal past the curve, text dates, bad status): each was flagged FIX and the red warning line appeared.
- Loaded 300 deals and 25 counterparties: the table filled, the total footed, and the exceptions overflow was flagged on the page and on Checks.
- Changed the policy cap, Yellow line and tenor on the Policy tab: results followed.
- Checked formula consistency down the Calc, Build-up, Trace and Committee Page columns: no stray overwrites. No macros.
- Checked sheet protection: input cells are unlocked, and row hiding and filtering are allowed as the instructions say.
- Viewed the committee page: one landscape page, with the same columns and order as October. The white gap above the exceptions is disclosed, with a way to close it.
- Recalculated the figures in the message (cure amounts, 158%, 42%, room left, October comparisons, Meridian look-ahead): all correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. District total exposure at 11/30/2026 is \$15,538,113.62 (about \$15.54M): sum of the 14 counterparty exposures under C.5. Ties to controls of AR \$4,582,024.62 and AP \$2,632,656.83; net MTM of all open fixed-price deals is +\$10,853,319.10.
   - The work **agrees**
2. Sound & Straits (SSEI) is RED: exposure \$1,643,536 = AR 210,222 - AP 274,176 + MTM 1,707,490, against a \$1,000,000 limit, 164.4% used. The 11/12/2026 rating of BBB-/Baa3 puts it in Tier 4 (it was Tier 3 with a \$3,000,000 limit in October).
   - The work **agrees**
3. SSEI is the only tenor exception: Tier 4 allows 18 months, to 5/31/2028, but deal WP26-0016 delivers through 12/31/2028.
   - The work **agrees**
4. Tule Plain (TULE) is RED: Tier 6, \$0 unsecured, and its \$750,000 LC expires 12/22/2026, 22 days after the report date, so it counts at zero. Exposure is \$317,836 (AR 5,116 + MTM 312,720) with no credit available; utilization must not show a divide error. If the LC were renewed, it would be about 42% used.
   - The work **agrees**
5. Three YELLOW: Cascade Interior (CIPM) \$1,230,051 / \$1,500,000 = 82.0% (limit set by guaranty amount); Blue Mesa (BLMP) \$2,451,881 / \$3,000,000 = 81.7% (split rating A-/Baa1, lower tier 3); Okanogan Highlands (OKHC) \$371,367 / \$460,000 = 80.7% (1% of \$46M TNW, no netting).
   - The work **agrees**
6. Nine GREEN: ALBL \$1,031,753 (10.3%), HRCT \$375,568 (6.3%), KVPA \$3,769,582 (37.7%), MRDB \$29,500 (4.5% of \$650,000 collateral), NFET \$818,829 (27.3%), PLW2 \$838,777 (33.6%), RDWC \$694,433 (69.4%), SWTH \$1,178,628 (43.3% of \$2,720,000), UMPL \$786,373 (13.9% of \$5,640,000).
   - The work **agrees**
7. Non-netting counterparties take no offset: OKHC = AR 277,256 + positive-deal MTM 94,111; PLW2 = AR 27,317 + positive-deal MTM 811,460 (payable of 425,030 and losing deals ignored).
   - The work **agrees**
8. Harcourt (HRCT) exposure comes only from \$1,850,000 cash margin posted by the District less \$1,474,432 of negative MTM. Northfork's limit is \$3,000,000 (CS-033 only; CS-019 lapsed 6/30/2026). Cancelled deal carries no volume; index deals (SWTH, UMPL) carry zero MTM.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
