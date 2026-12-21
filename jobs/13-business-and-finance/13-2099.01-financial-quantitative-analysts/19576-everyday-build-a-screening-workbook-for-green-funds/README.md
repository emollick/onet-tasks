# Build a screening workbook for green funds

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 19576

> **O\*NET task:** Develop tools to assess green technologies or green financial products, such as green hedge funds or social responsibility investment funds.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a reusable Excel workbook that tests six funds' green claims against an endowment pool's written guidelines, using their holdings, climate data and returns. |
|:---|:---|
| Employer (invented) | Old Trace Pooled Endowment Fund, Jackson, MS |
| To hand over | Excel workbook with live formulas, a one-page scorecard, fund detail and a how-to tab |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **35 minutes**, so 97.3% of a person's time is saved (three judges: nothing, 35 minutes, 35 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** William Harris <wharris@oldtracefund.org>  
> **To:** Madison Mitchell <mmitchell@oldtracefund.org>  
> **Cc:** Caleb Walsh <cwalsh@oldtracefund.org>  
> **Date:** Tuesday, October 13, 2026, 9:12 AM  
> **Subject:** Green fund workbook
>
> Morning Madison,
>
> The committee's thinking about moving some of the pool into a green sleeve, and Rosa wants to know which of these "green" funds really are. I'd like a workbook that answers that now and that we can keep using every quarter.
>
> Caleb pulled 9/30 holdings for the five candidates, plus Covenant Values (we already own it) and the Stonefield 200 ETF, our benchmark. Each tab is the way the fund company posts it, so they don't line up. You've also got fund facts and returns, the Cairnstone climate file with its field guide, and the guidelines the committee adopted in June. The tests and the measuring rules are all in the guidelines, so go by those.
>
> What I'm after is one Excel file (.xlsx) with:
>
> - A front page that prints on one sheet. All six funds side by side with the benchmark: every measure, pass or fail on each test, whether the fund qualifies and by which route. Put a few plain lines under it on what stands out, since Rosa will hand this page around.
> - The detail for each fund: excluded names, names with no climate data, and the ten biggest contributors to carbon intensity.
> - The working behind it in live formulas, so I can click on a number and follow it back.
>
> I want to change the limits in one place and watch the front page update, because somebody will ask "what if it was 2%?" And in January Caleb will be pasting in 12/31 holdings, probably with another fund or two, so leave room for that and give him a short how-to tab. No macros please, Paul's laptop blocks them.
>
> Committee meets Thursday the 29th. If I could have it by the 22nd I'd have time to poke at it first.
>
> Thanks!  
> William
>
> Attached: fund_holdings_2026-09-30.xlsx, fund_facts_and_returns.xlsx, cairnstone_issuer_climate_2026Q3.csv, cairnstone_field_guide.pdf, green_sleeve_guidelines_2026-06-18.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [cairnstone\_field\_guide.pdf](inputs/cairnstone_field_guide.pdf) · PDF, 5 KB
- [cairnstone\_issuer\_climate\_2026Q3.csv](inputs/cairnstone_issuer_climate_2026Q3.csv) · CSV table, 33 KB
- [fund\_facts\_and\_returns.xlsx](inputs/fund_facts_and_returns.xlsx) · Excel workbook, 11 KB
- [fund\_holdings\_2026-09-30.xlsx](inputs/fund_holdings_2026-09-30.xlsx) · Excel workbook, 66 KB
- [green\_sleeve\_guidelines\_2026-06-18.docx](inputs/green_sleeve_guidelines_2026-06-18.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Green\_Fund\_Workbook.xlsx](output/Green_Fund_Workbook.xlsx) · Excel workbook, 2.1 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> William, the green fund workbook is ready. On 9/30 holdings, two of the six funds qualify:
>
> | Fund | Qualifies | Why |
> |---|---|---|
> | Larkspur | **Yes**, solutions route | 59% green revenue |
> | Tillery | **Yes**, low-carbon route | Carbon intensity 66% below the benchmark |
> | Covenant Values (owned) | No | Passes the green test, but 1.89% is in excluded companies (limit 1.00%) |
> | Quillen | No | Climate data covers only 72% (80% needed), and it costs 1.05% (limit 0.90%) |
> | Fernhill | No | Intensity only 14% below the benchmark, and 6% green revenue |
> | Harrow Street | No | 3.24% in oil and gas companies, and intensity 9% above the benchmark |
>
> **Worth knowing before the 29th**
> - **If the exclusion limit was 2%:** Covenant would qualify. Nothing else changes.
> - **Larkspur's cost depends on a fee waiver.** It is promised only through at least January 31, 2027. Without it the cost is 0.94%, over the limit.
> - **Larkspur isn't low-carbon.** Its intensity is 2.6 times the benchmark's, because it owns utilities, a waste hauler and a cement maker. Tillery is the reverse: low-carbon, but only 7% green revenue.
> - **Some holdings can't be checked for exclusions.** 6.6% of Larkspur and 25% of Quillen are in companies missing from the Cairnstone file. They are listed on the Fund Detail tab.
>
> **My calls**
> - Cairnstone shows Purewell Water at 116.1% green revenue, which can't be right. I counted it as 100%. No result depends on it, but please have Caleb ask them.
> - A fund with under 24 months of returns shows as failing the tracking test.
>
> **Using it**
> - Limits are the yellow cells on Settings. Change one and the front page updates and labels itself a what-if.
> - On the front page, the first comment updates itself. The numbers in the other comments update too, but their wording needs rewriting each quarter. The page says so when they are out of date.
> - There is room for three more funds. Caleb's steps are on the How-To tab, and the Checks tab flags bad pastes.
>
> I checked the front page against a separate calculation, and tried a mock January update with an added fund. I did that in LibreOffice, not Excel, so please open it once in Excel and check the print preview before it goes to Rosa. There are no macros.
>
> The file is `output/Green_Fund_Workbook.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 4 | 3 |
| Without it | 85 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every fund's results from the source files and they match. Changing a limit to 2% updates the front page correctly and labels it a what-if. The known faults affect no current fund or decision.
- **Nothing** (the middle answer). I recalculated every front-page measure from the source files and all matched. Changing a limit and adding a fund both worked. The known faults affect only unusually large funds, unusual names, or comments already flagged for rereading.
- **Nothing**. I recalculated every fund's measures from the source files and they agree. Changing a limit and adding a trial fund both worked. The known faults affect no current result, and the page flags outdated comments.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **80 minutes**
  - Add several hundred working rows to all ten fund tabs, with row numbers that count on and totals, lists and checks that include them; correct the Checks advice and test. (40 minutes)
  - Rewrite the five fixed front page comments so their pass, fail, over and under wording follows the current limits, then try different limits and confirm each sentence stays true. (40 minutes)
- **85 minutes** (counts)
  - Add several hundred working rows to all ten fund tabs, with continuing row numbers, extend every total, lookup and check to cover them, correct the Checks instruction, and test with an oversized fund. (45 minutes)
  - Rewrite the five partly fixed front page comments so words like "qualify", "fails twice" and "over the limit" follow the live results, then test them by changing each limit. (40 minutes)
- **1 hour 30 minutes**
  - Extend all ten fund tabs well past 600 holdings with self-counting row numbers, widen every total, lookup and check range to match, correct the Checks instruction, and test with a long list. (50 minutes)
  - Rewrite the five fixed front page comments so their pass, fail and over-the-limit wording follows the live test results, then try several different limits to confirm they stay true. (40 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. For a fund with more than 600 holdings, the Checks tab says to copy the last row down. That only repeats holding 600, totals still omit the rest, and the warning never clears. The row numbers and total ranges need extending. *(does not work)*
2. Some front page comments have fixed wording, so changing a limit can make them false. With a 0.95% cost limit, the page says Larkspur's 0.94% is "over the 0.95% limit". A heading does warn that the comments need another look. *(does not work)*

Slips that would do no harm:

1. The word list that screens out futures looks for "emini" anywhere in a name, so a company called "Gemini" would be silently dropped from a fund's figures. It should match only the whole word. No current holding is affected. *(does not work)*

The verdict: The workbook correctly finds that two of six funds qualify, and its figures hold up when recalculated, including a sensible fix for a bad data point. Its weak spots are in reuse: comments that can turn false when limits change, and repair advice that fails for very large funds.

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
| What it does best | Every fund measure matches an independent recalculation, and changing a limit in one place correctly updates the verdicts and flags the page as a what-if. | Every fund measure and verdict matched an independent recalculation, and the live workbook takes changed limits and an added fund correctly. | Every fund's figures and pass/fail results are right and traceable, with data traps such as damaged CUSIPs and an impossible green revenue figure handled. |
| What holds it back | Some front page comments keep fixed wording when limits change, and the advice for funds with more than 600 holdings does not work. | Some front page comments keep fixed wording, so a changed cost limit can leave a false sentence on the page Rosa hands around. | Some front page comments have fixed wording that turns false when a limit is changed, and the advice for funds over 600 holdings does not work. |
| Why this grade | The answers are right, the front page fits one sheet, and numbers trace back through live formulas. It caught a bad figure in the climate file. The known faults affect only unusual future cases. | All results recalculated correctly, including traps in the data. The one-page summary is clear, limits change in one place, and spare fund slots work. The faults affect only unusually large funds or what-if comments, which carry a warning. | My recalculation supports the results. The one-page answer is clear, limits change in one place, and checks and instructions support quarterly reuse. The faults affect only what-if comments, which carry a warning, and unusually large funds. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The September results are right, and the front page answers which funds qualify and why. Limits update live and the how-to is clear. The remaining faults are small wording slips or unlikely future pasting problems that change no decision now.
- **35 minutes** (counts). I recalculated the main fund measures and they match, so today's answers hold. But a dropped holding goes unflagged in later quarters, one front page label misleads, and the headline is cut off at the 2% limit.
  - Make the Checks tab flag any sizeable holding left out because its security ID is missing or garbled, for every fund, so January's results cannot be wrong unnoticed. (25 minutes)
  - Reword the front page key for clean energy beta, so an index fund like Fernhill, with a score near zero, is not read as trading green. (5 minutes)
  - Give the front page headline room for three or more qualifying funds, so it is not cut off at the 2% limit, and check it still prints on one page. (5 minutes)
- **35 minutes**. The September results are right and the limits work. But the headline is cut off in the very what-if William named, one key misleads, and a January paste with a missing ID could give wrong figures without warning.
  - Add a warning on the Checks tab when a sizeable holding is left out because its security ID is missing or invalid, for every fund and the benchmark. (25 minutes)
  - Make the front page headline row taller so all qualifying funds show, including the third that appears at the 2% limit William asked about. (5 minutes)
  - Reword the front page key for clean energy beta, so Fernhill's tiny 0.02 is not read as proof that it trades like a green fund. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. A stock pasted without a valid security ID (CUSIP) is silently dropped, and the Checks tab still says OK. Losing Larkspur's largest holding moved its carbon intensity from 165% to 122% above the benchmark with no warning. Any sizeable unrecognised line should be flagged. *(does not work)*
2. The front page key says a clean energy beta above 0 'trades green' and a t-statistic of about 2 is 'real'. By that key Fernhill, at 0.02 and 2.9, looks green. It is really an index fund; only Larkspur and Quillen have meaningful betas. *(reasoning or advice)*
3. The front page headline naming the qualifying funds has room for only one line. At the 2% limit William asked about, a third fund qualifies and the end of the sentence is cut off. With more funds, names disappear. *(layout or craft)*
4. For a fund with more than 600 holdings, the Checks tab says to copy the last row down. That only repeats the same holding, and the totals ignore the new rows, so the extra holdings are never counted. *(does not work)*

Slips that would do no harm:

1. The comment on Larkspur's fee waiver always says its 0.94% cost is 'over' the limit. If the limit is raised to 1.10%, the page prints '0.94%, over the 1.10% limit'. A heading does warn that the comments need review. *(wording)*
2. Fund names at the top of the Fund Detail pages are slightly shaved along the bottom, because the rows are too short for the type size. They can still be read. *(layout or craft)*
3. When a fund passes the green test both ways, the front page headline reads '(both route)'. It should say 'both routes'. *(wording)*

The verdict: The fund results are correct and traceable: Larkspur and Tillery qualify, the other four do not. The weak spots are in reuse: damaged pastes can slip through unflagged, the headline gets cut off in the 2% case, and one front page key misleads.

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
| What it does best | Every fund measure matches my own recalculation, and each traces by live formula from a one-page verdict back to the pasted holdings. | Every front-page figure matches an independent recalculation, all driven by live, traceable formulas from raw pasted holdings through to pass or fail. | Every holdings-based figure on the front page is right and traces through live formulas to the pasted data, with limits changed in one place. |
| What holds it back | A sizeable holding pasted without a valid security ID drops out while Checks still says OK, so a January figure could be wrong unnoticed. | A stock pasted without a valid security ID drops out silently while Checks says OK, which could mislead a future quarter's results. | A holding pasted without a valid CUSIP drops out while Checks still says OK, so a future quarter's figures could be quietly wrong. |
| Why this grade | The answers are right, the committee page is clear, limits change in one place, and quarterly updating is planned for. The gaps affect unusual future pastes and a cut-off headline, not today's decision. | All six verdicts and measures are right. Limits change in one place, and spare slots, checks and instructions support quarterly reuse. The flaws affect unusual future pastes and some front-page wording, not today's answer. | The answers for this committee are correct, easy to trace and ready to reuse. The faults mostly affect unusual future data or crowded headlines. Most professionals would make more errors, or build something harder to update. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed coverage, exclusions, intensity, footprint, green revenue and missing-from-file weight from the raw holdings and Cairnstone CSV for all 7 funds: all match the front page
- Recomputed tracking error, clean energy beta and t-statistic (60 months; 30 for Quillen): all match
- Checked every excluded name, no-data name and top-ten list for each fund: all match
- Checked expense ratios, dates, limits and exclusion rules against the fund facts and guidelines: correct
- Traced formulas from Front Page to fund tab to Climate and paste tabs: live and consistent, no macros
- Recalculated in LibreOffice with the exclusion limit at 2%: only Covenant flips to YES, as the message says, but the first comment is cut off
- Loosened several limits so five funds qualify: grid updates correctly, but three fund names are cut off or lost from the first comment
- Mock 12/31 roll with three more months of returns and a seventh fund in Spare 7: figures flow through correctly
- Blanked the CUSIP of Larkspur's largest holding in the paste tab: figures change and the Checks tab raises nothing
- Viewed the printed pages: Front Page fits one sheet, and Fund Detail is readable with one page per fund

Inspector 2:

- Recomputed coverage, carbon intensity, footprint, green revenue, exclusions, tracking error, clean energy beta and t-statistic for all funds and the benchmark in Python from inputs/: every Front Page figure and pass/fail matches.
- Compared the paste tabs cell by cell with the input files: no differences in holdings, facts, returns or climate data.
- Checked the excluded, no-data and top-ten lists on Fund Detail for the six funds against my own ranking: all match, with share classes combined correctly.
- Set the exclusion limit to 2% and recalculated in LibreOffice: Covenant flips to YES and nothing else changes, as the message says, but the first comment line is cut off when printed.
- Set the cost limit to 0.95% and recalculated: the tests update, but the Larkspur waiver comment becomes false.
- Ran a mock 12/31 update with an extra fund in Spare 7: the return window moved, the new fund was measured, and a short history showed as a fail.
- Loaded a fund with more than 600 lines and followed the fix on the Checks tab: the fix does not work.
- Rendered the front page and Fund Detail pages: the front page fits one sheet; Fund Detail titles are clipped.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Two of six funds qualify: TLCLX (Tillery) by the low-carbon route only and LKCSX (Larkspur) by the solutions route only. HSEQX, FFFIX, QGEOX and CVEQX do not. Follows from applying Tests A-E to the figures below.
   - The work **agrees**
2. Carbon intensity (Scope 1 + location-based Scope 2 over revenue, covered equity rescaled to 100%), tonnes per \$1M revenue and difference from benchmark: STUS 104.4; LKCSX 276.1 (+165%); TLCLX 35.5 (-66%); HSEQX 113.8 (+9%); FFFIX 89.3 (-14%); QGEOX 150.5 (+44%); CVEQX 55.6 (-47%). Using published rounded weights moves these by about 0.1 at most.
   - The work **agrees**
3. Data coverage of equity weight: STUS 98.4%, LKCSX 92.3%, TLCLX 96.4%, HSEQX 99.0%, FFFIX 98.3%, QGEOX 71.8% (fails the 80% minimum), CVEQX 100%. Joined on the first six CUSIP characters; blank emissions and missing companies both count as not covered.
   - The work **agrees**
4. Excluded weight: LKCSX 0.66% (Keating Pump & Flow); TLCLX 0; HSEQX 3.24% (Pacific Meridian Oil 1.55, Gulf Trunk Pipelines 0.98, Wellhead Services 0.71), fails; FFFIX 0.16% (Great Basin Power, 36.2% coal generation); QGEOX 0 among names in the file; CVEQX 1.89% (Tri-Rivers Midstream 0.88, Bayou Refining 0.52, Keating 0.49), fails. STUS 5.48%.
   - The work **agrees**
5. Weighted green revenue, missing companies counted as zero: STUS 5.9%, LKCSX 59.8%, TLCLX 7.1%, HSEQX 7.3%, FFFIX 6.0%, QGEOX 34.5%, CVEQX 5.6%. Carbon footprint, tonnes per \$1M invested: STUS 29.2, LKCSX 62.5, TLCLX 8.3, HSEQX 25.0, FFFIX 24.0, QGEOX 31.7, CVEQX 14.3.
   - The work **differs, and the work is right**: Larkspur 59.4% and Quillen 34.1%, because Purewell's impossible 116.1% is capped at 100% and disclosed. The rest match.
6. Annualized tracking error (sample standard deviation x sqrt 12; 60 months, 30 for QGEOX): LKCSX 7.7%, TLCLX 3.0%, HSEQX 3.8%, FFFIX 1.0%, QGEOX 8.5%, CVEQX 3.4%; all pass the 10% limit. Net expense ratio: only QGEOX fails, 1.05% against 0.90%.
   - The work **agrees**
7. Clean energy beta (t-statistic) from the two-factor regression: LKCSX 0.33 (12.1), QGEOX 0.26 (4.5), HSEQX 0.04 (1.4), FFFIX 0.02 (2.9), CVEQX 0.02 (0.7), TLCLX 0.01 (0.3). Only Larkspur and Quillen trade much like green funds.
   - The work **agrees**
8. Raising the exclusion limit from 1% to 2% makes CVEQX (1.89% excluded, intensity 47% below benchmark) qualify by the low-carbon route; no other fund's overall result changes. Reasons for failing at current limits: HSEQX exclusions and green test; FFFIX green test only; QGEOX coverage and cost; CVEQX exclusions only.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [19576-everyday](../../../../grader-tests/19576-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
