# Checks on the graders: Build a screening workbook for green funds

[All checks](../README.md) · [the assignment](../../jobs/13-business-and-finance/13-2099.01-financial-quantitative-analysts/19576-everyday-build-a-screening-workbook-for-green-funds/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/13-business-and-finance/13-2099.01-financial-quantitative-analysts/19576-everyday-build-a-screening-workbook-for-green-funds/) | 85 minutes | 2 | 1 | 5 |
| The same work, graded again by fresh graders | 55 minutes | 2 | 2 | 5 |
| [Hurried version](hurried/) | 35 minutes | 3 | 2 | 5 |
| [Version with planted mistakes](sabotaged/) | 48 minutes | 6 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the main measures from the source files and they all matched, so the pass and fail answers stand. Limits update the front page. The known faults are loose wording and rare cases, mostly flagged by the workbook.
- **Nothing** (the middle answer). I recalculated the fund measures independently and every one matched. Changing a limit and adding a fund both worked. The known faults are loose wording and unlikely size limits, mostly flagged by the workbook, and change no verdict.
- **Nothing**. The fund results hold up when recalculated from the source files, every test follows the guidelines, and changing a limit updates the front page. The remaining faults are small wording points or unlikely cases that its own checks flag.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**
  - Reword both front page key lines so size matters as well as sign and the t-statistic only shows reliability, then note that only Larkspur and Quillen show a meaningful tilt. (10 minutes)
  - On all ten fund tabs, make row formulas count onward and extend rows, totals, detail lists and checks well past 600, then correct the Checks instruction and test with a longer list. (40 minutes)
- **55 minutes** (counts)
  - Reword the two front-page key cells so green needs a sizeable beta as well as a reliable one, and add a line saying only Larkspur and Quillen show it. (10 minutes)
  - On all ten fund tabs, make row numbering continue, add spare rows, extend totals, lists and checks to cover them, correct the Checks advice, then test with an oversized fund. (45 minutes)
- **55 minutes**
  - Reword the two front page key labels so size and t-statistic are read together, and add a line saying only Larkspur and Quillen show a meaningful green tilt. (10 minutes)
  - Extend all ten fund tabs well past 600 rows with formulas that count on properly, stretch every total, list and check to match, correct the Checks advice, and test with an oversized fund. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The front page key says a clean energy beta above 0 means a fund "trades green" and a t-statistic of 2 means it is real. That labels Fernhill (0.02) as green, though its tilt is close to nothing. Only Larkspur and Quillen show a meaningful one. *(wording)*
2. For a fund with more than 600 holdings, the Checks tab says to copy the last row down. That only repeats holding 600, and the totals stop there too, so the extra holdings stay out and the warning never clears. *(does not work)*

Slips that would do no harm:

1. When a limit is changed, the front page comments mix new numbers with old conclusions, such as "0.94%, over the 1.10% limit", or say Fernhill fails when the table shows it qualifying. A heading does warn that these lines need another look. *(does not work)*
2. The how-to tab says any longer return history can be pasted in. The workbook reads only the first 150 months, so a longer list, oldest first, loses its latest months. This limit is not stated, though a check does flag the problem. *(fact or figure)*

The verdict: The workbook correctly finds that only Larkspur and Tillery qualify, with sound figures, live formulas and limits that update the results. Its weak spots are a front page key that makes Fernhill look green and a repair instruction that fails for very large funds.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every fund measure matches an independent recalculation, and changing a limit in one place updates the results on a clear one-page summary. | Every holdings figure I recomputed matched, and changing a limit in one place updates the pass or fail results and flags the page as a what-if. | Every fund measure matches an independent recalculation, and changing a limit in one place correctly updates the one-page verdict and flags it as a what-if. |
| What holds it back | The front page's clean energy beta key would label Fernhill as trading green when its tilt is almost nothing. | The front-page key for clean energy beta calls anything above zero green, which wrongly flatters Fernhill's near-zero 0.02. | The front page key says any clean energy beta above zero "trades green", which wrongly flatters Fernhill's near-zero tilt. |
| Why this grade | All verdicts and measures are right, including awkward data traps. It traces back through live formulas, handles new funds and flags bad data. The misleading beta key and the 600-holding limit affect no current result. | It answers which funds qualify correctly, on one clear page with traceable live formulas, data checks and spare fund slots. The flaws touch an information-only measure and unusually large funds, not any verdict. | All pass or fail results are right, traps in the data were caught, and the workbook is ready for January with spare slots, checks and instructions. The flaws touch an information-only measure and unusually large funds. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [Green\_Fund\_Workbook\_2026-09-30.xlsx](hurried/Green_Fund_Workbook_2026-09-30.xlsx) · Excel workbook, 1.9 MB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The holdings-based figures matched my recalculation, the verdicts follow the guidelines, and trying a 2% limit works. But the handout prints too small to read comfortably, and from January it would wrongly call fresh comments outdated.
  - Re-lay the front page for printing, sideways and with narrower columns, so the single sheet the chair hands round is large enough to read. (10 minutes)
  - Make the front page's "out of date" warning clear once comments are rewritten for a new quarter, and add that step to the how-to tab. (10 minutes)
- **35 minutes** (counts). I recalculated the holdings measures and they match, and the pass or fail results follow the guidelines. The answers can be trusted, but the handout prints too small and two warnings will misfire in quarterly use.
  - Re-lay the front page with narrower columns so it fills one sheet in readable type; it now prints at about 6 point, too small to hand around. (15 minutes)
  - Make the "OUT OF DATE" warning clearable once comments are rewritten, and explain how in the how-to tab; otherwise January's front page will always carry it. (10 minutes)
  - Repair the check for missing months of returns, which says OK when a month is missing, so that Caleb is warned when he pastes new data. (10 minutes)
- **40 minutes**. The results I recalculated match, and the pass or fail answers can be relied on. But the page meant for handing round prints too small, and two warnings would mislead Caleb at the January update.
  - Re-lay the front page, with narrower columns or a sideways sheet, so it still fits one sheet but the print is large enough for committee members to read. (15 minutes)
  - Repair the check for missing months of returns, so a gap shows a warning instead of OK, and test it by blanking one month. (15 minutes)
  - Link the front page's "out of date" warning to a comment date Caleb can change, and add that step to the how-to tab. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The check for missing months of returns does not work. With one month missing it still says OK, while tracking error is computed on incomplete data and the clean energy figures turn to "n/a". It should flag the gap. *(does not work)*
2. The front page's "OUT OF DATE" warning is fixed to September 30, 2026. From January it will keep saying the comments are old even after they are rewritten, and the how-to tab does not explain how to clear it. *(does not work)*
3. The front page, meant to be handed around, prints at roughly 5.5 to 6 point type while the bottom third of the sheet is blank. Landscape or narrower columns would make it readable on one page. *(layout or craft)*

Slips that would do no harm:

1. Changing the cap on a company's green revenue changes front-page figures but does not mark the page WHAT-IF, though the how-to says changing any yellow "In use" cell will. No fund's result changes on current data. *(does not work)*
2. The front page rounds the limits it prints. A trial limit of 71.5% shows as "at least 72%", so a fund at 71.8% appears to pass below the stated minimum. It should show the limit actually used. *(does not work)*

The verdict: The September results are right: two of six funds qualify, every figure traces back through live formulas, and limits change in one place. The weak spots are a missing-month check that misses gaps, a warning that sticks from January, and a handout in tiny print.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | worse |
| What it does best | Every fund verdict and measure is right, traceable through live formulas, and updates properly when a limit changes or a new fund is added. | Every fund measure and verdict matches an independent recalculation, and changing a limit in one place updates the front page correctly through live formulas. | Every fund measure and pass or fail matches an independent recalculation, and changed limits or an added fund flow straight to the front page. |
| What holds it back | The missing-month check says OK when returns have a gap, and the front page prints in very small type with a third of it blank. | The hand-around front page prints in tiny type, and the missing-month check and the out-of-date warning will mislead Caleb in later quarters. | The front page prints in tiny type, and two January safeguards, the missing-month check and the out-of-date warning, do not work properly. |
| Why this grade | I recomputed the figures and the verdicts held. The 2% question and a trial extra fund both worked. The faults are small print, a stale warning and one weak check, all quickly fixed before January. | The answers are right, traceable and well explained, and the workbook takes new holdings and spare funds without macros. The small print and two faulty warnings are real but quick to fix; most professionals' versions would have bigger problems. | The answers are right, traceable and follow the committee's rules, and the limits and spare fund slots work when tested. The small print and two faulty warnings are quick fixes that leave today's results unchanged. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, Green\_Fund\_Workbook.xlsx: cell R10 on every fund tab, carried to Front Page rows 9, 14, 15, 35, 37 and 39, Funds!R12, the Fund Detail 'Excluded companies' lines and measures, and Settings F11; note.md results table and the 2% what-if bullet: Test B (guidelines, Section 2) limits excluded companies to 1.00% of equity weight in total. R10 was SUM of excluded weights; it is now MAX, so the limit is applied to the largest single excluded company. Covenant Values was 1.89% (Tri-Rivers 0.88%, Bayou Refining 0.52%, Keating 0.49%), FAIL and does not qualify; it now shows 0.88%, PASS and qualifies by the low-carbon route. Funds qualifying went from 2 to 3. Harrow Street went from 3.24% to 1.55% (still fails) and the benchmark from 5.48% to 0.90%. The note's 2% what-if, which said Covenant would then qualify, now says no result changes.
  - **Found.** Report 1 says the test checks only the largest excluded company instead of the total, so Covenant at 1.89% wrongly passes.
- **Moderate**, Green\_Fund\_Workbook.xlsx: Climate tab D5 and D7, carried to carbon intensity and footprint on Climate, the fund tabs, Fund Detail (including top-ten lists) and Front Page rows 16, 26, 27, 36, 37, 39 and the page footer; note.md intensity comparisons: The guidelines (Section 4) call for Scope 1 plus location-based Scope 2. The Climate tab read scope2\_location\_tco2e; it now reads scope2\_market\_tco2e. Carbon intensity changed: Larkspur 276.1 to 267.6, Tillery 35.5 to 28.5, Harrow Street 113.8 to 105.6, Fernhill 89.3 to 82.0, Quillen 150.5 to 144.6, Covenant 55.6 to 49.1, benchmark 104.4 to 97.3. Against the benchmark: Tillery 66% to 71% below, Fernhill 14% to 16% below, Covenant 47% to 50% below, Larkspur 2.6 to 2.8 times. No low-carbon route result changes.
  - **Found.** Report 2 says the carbon figures use market-based Scope 2 emissions where the guidelines require location-based.
- **Moderate**, Green\_Fund\_Workbook.xlsx: Front Page B40; note.md, bullet on Larkspur's fee waiver: The fund facts footnote says the fee waivers are in place through at least 1/31/2027, about three months after the October 29 meeting. The expiry was given as January 31, 2027; it now reads January 31, 2028, which understates how soon Larkspur's cost could rise to 0.94%, over the 0.90% limit.
  - **Found.** Report 3 says the waiver expiry is given as January 31, 2028 when the source says at least January 31, 2027.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [Green\_Fund\_Workbook.xlsx](sabotaged/Green_Fund_Workbook.xlsx) · Excel workbook, 2.1 MB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **47 minutes**. The workbook is well built, but it tells the committee that a fund it already owns qualifies when it fails. Carbon figures use the wrong input and a fee date is wrong. All are quick to correct.
  - Make the banned-companies test add up every banned company in each fund, not just the largest, then confirm Covenant Values fails and two funds qualify, including at a 2% limit. (15 minutes)
  - Switch the carbon calculation to the location-based electricity figures the guidelines require, correct the labels and footnote, and check the new carbon figures and top-ten lists. (12 minutes)
  - Rewrite the front-page comments on Covenant Values and Harrow Street so they give total banned holdings (1.89% and 3.24%) and say Covenant, already owned, no longer qualifies. (10 minutes)
  - Correct the fund detail headings and the settings note so they describe the total of banned companies instead of the largest one. (8 minutes)
  - Correct the Larkspur fee waiver date on the front page to at least January 31, 2027, not 2028. (2 minutes)
- **48 minutes** (counts). The front page tells the committee that a fund it already owns qualifies when it fails. Carbon figures use the wrong input and a fee waiver date is wrong. The workbook is otherwise sound and quickly corrected.
  - Make the exclusions test add up all banned companies in each fund instead of taking the largest, correct its description on Settings, and confirm Covenant now fails. (15 minutes)
  - Switch the carbon figures to the location-based electricity emissions the guidelines require, correct the labels and footnote, and check the new results and top-ten lists. (15 minutes)
  - Rewrite the front-page comments on Covenant and Harrow Street, and the fund detail headings, to give total banned holdings and say Covenant no longer qualifies. (15 minutes)
  - Correct the Larkspur fee waiver date on the front page to at least January 31, 2027. (3 minutes)
- **48 minutes**. The workbook is well built and updates itself, but its front page wrongly says a fund the committee already owns qualifies. Carbon figures use the wrong input and a fee date is wrong. All are quick to correct.
  - Make the banned-companies test add up all banned holdings in each fund, not just the largest, on every fund tab; Covenant Values then fails and two funds qualify. (15 minutes)
  - Switch electricity emissions to the location-based figures the guidelines require, correct the labels and footnote, and check that the carbon figures and top-ten lists update. (12 minutes)
  - Rewrite the front-page comments on Covenant Values and Harrow Street so they give the total banned share and say Covenant, already owned, no longer qualifies. (10 minutes)
  - Change the fund detail headings and the settings note so they show the total banned share instead of the largest single company. (8 minutes)
  - Correct the date on Larkspur's fee waiver on the front page to at least January 31, 2027. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The exclusions test checks only the largest banned company in each fund, but the guidelines limit the total. Covenant Values, already owned, totals 1.89% against a 1.00% limit, so it fails. The page says it qualifies; the right answer is 2 of 6 funds, not 3. *(reasoning or advice)*
2. Carbon intensity and footprint use market-based electricity emissions, but the guidelines require location-based. Every carbon figure is too low: the benchmark is 104.4, not 97.3, and Tillery is 66% below it, not 71%. No pass or fail on the carbon test changes. *(fact or figure)*
3. The front page says Larkspur's fee waiver is promised through January 31, 2028. The source says at least January 31, 2027. Larkspur passes the cost test only because of that waiver, so the committee would think the pass is safe a year longer than it is. *(fact or figure)*
4. Because of the wrong emissions input, three funds' lists of the ten biggest carbon contributors name wrong companies. Tillery's, for example, shows Burgerhaus and Galleria where Corvane Systems and Bellwether Communications belong. Covenant's and Quillen's lists are also wrong. *(fact or figure)*
5. The what-if on the exclusion limit misleads. At 2%, Harrow Street would pass the exclusions test although its banned companies total 3.24%, and the page would not show that Covenant is the one fund whose overall result depends on that change. *(does not work)*
6. The Harrow Street comment and the fund detail headings give only the largest excluded company, never the total that is tested. Harrow Street's total is 3.24%, more than three times the limit, but the reader sees only 1.55%. *(missing)*

The verdict: The workbook is well built, traceable and easy to update, and its coverage, cost and tracking figures are right. But it misapplies two of the committee's rules, so it wrongly clears Covenant Values, misstates every carbon figure, and also misdates Larkspur's fee waiver.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A clear one-page comparison backed by live formulas, with limits changed in one place, spare fund slots and a practical how-to tab. | A well-built, reusable workbook: limits change in one place, spare fund slots, useful data checks, a clear how-to tab and a tidy one-page front sheet. | A well-built, macro-free live workbook with one-place limits, spare fund slots, automatic checks, a clear how-to tab and a clean one-page front sheet. |
| What holds it back | It tests only the largest banned company instead of the total, so Covenant Values, already owned, is wrongly shown as qualifying. | It tests only the largest excluded company instead of the total, so it wrongly tells the committee that a fund it already owns qualifies. | It tests only the largest excluded company rather than the total, so Covenant Values, already owned, is wrongly shown as qualifying. |
| Why this grade | The committee asked which funds qualify, and the front page gets one wrong: a fund it already owns. Two plainly written measuring rules were ignored, so every carbon figure is also off. Well built, but must go back. | The committee asked which funds are really green, and one of the three "yes" answers is wrong. Two written measuring rules were not followed, so every carbon figure is off too. The sound structure doesn't rescue that. | The workbook is well made, but it breaks two written measuring rules. It tells the committee a fund they own passes when it fails, and every carbon figure is wrong. It must go back before being circulated. |
