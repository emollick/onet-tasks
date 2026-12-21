# Forecast a school bond election outcome

[All jobs](../../../README.md) › [Science](../../README.md) › [Political Scientists](../README.md) › everyday assignment for O\*NET task 5524

> **O\*NET task:** Forecast political, economic, and social trends.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast turnout and the odds of passage for four school district bond propositions midway through early voting, in a two-page client memo with its supporting workbook. |
|:---|:---|
| Employer (invented) | Allen Landing Research, Houston, TX |
| To hand over | Two-page Word client memo and Excel forecast workbook |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **25 minutes**, so 95.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#harmon-prairie** · Monday, October 26, 2026
>
> **Beatriz Griffin** 8:04 AM  
> @Jean Vasquez need you on the Harmon Prairie ISD bond forecast today. Walter Chapman's email is in the folder. He's on with the district's CFO at 10 tomorrow and wants our midpoint call first.
>
> **Beatriz Griffin** 8:05 AM  
> Two things back from you:
> 1. The client memo, Word, two pages max. Same layout as the Peach Creek one I sent him last October. It goes out under my name.
> 2. The forecast workbook behind it, Excel, formulas live so Lucas can trace every number and change an assumption.
>
> **Beatriz Griffin** 8:07 AM  
> Cover his four questions: each prop with a range and odds, odds on each total they could be authorized for, turnout, and how to read the early vote on B at 7 on election night. Give him real numbers. If something's a coin flip, say so.
>
> **Lucas Gray** 8:11 AM  
> Files are up:
> - early vote roster through last night, both counties, matched
> - election history (returns, precincts, daily early vote, who'd voted by day 7)
> - our September poll, with crosstabs and respondent data
> - poll vs. result file, every school bond we've polled
> - sample ballot
>
> Column notes are on the Notes tab of the history file.
>
> **Beatriz Griffin** 8:13 AM  
> Christina at the district will read it too, so no shop talk. Round the numbers in the memo. Decimals stay in the workbook.
>
> **Beatriz Griffin** 8:14 AM  
> I'll read it at 5 and send it tonight.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ALR\_poll\_vs\_result.xlsx](inputs/ALR_poll_vs_result.xlsx) · Excel workbook, 12 KB
- [Chapman\_HPISD\_forecast\_request.eml](inputs/Chapman_HPISD_forecast_request.eml) · email, 2 KB
- [HPISD\_2026\_EV\_roster\_thru\_1025.csv](inputs/HPISD_2026_EV_roster_thru_1025.csv) · CSV table, 800 KB
- [HPISD\_election\_history.xlsx](inputs/HPISD_election_history.xlsx) · Excel workbook, 19 KB
- [HPISD\_poll\_Sept2026.xlsx](inputs/HPISD_poll_Sept2026.xlsx) · Excel workbook, 45 KB
- [HPISD\_sample\_ballot\_2026.pdf](inputs/HPISD_sample_ballot_2026.pdf) · PDF, 5 KB
- [PeachCreek\_forecast\_memo\_2025-10-27.docx](inputs/PeachCreek_forecast_memo_2025-10-27.docx) · Word document, 68 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HPISD\_forecast\_memo\_2026-10-26.docx](output/HPISD_forecast_memo_2026-10-26.docx) · Word document, 93 KB
- [HPISD\_forecast\_workbook\_2026-10-26.xlsx](output/HPISD_forecast_workbook_2026-10-26.xlsx) · Excel workbook, 1.0 MB

HPISD\_forecast\_memo\_2026-10-26.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HPISD_forecast_memo_2026-10-26.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HPISD_forecast_memo_2026-10-26.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Beatriz, the Harmon Prairie memo and the forecast workbook are ready for your 5:00 read. The memo is two pages in the Peach Creek layout.
>
> | Prop | For | 80% range | Chance of passing |
> |---|---|---|---|
> | A Facilities | 55% | 51–60% | 94% |
> | B Technology | 51% | 47–55% | 60% |
> | C Stadium | 39% | 34–43% | Under 1% |
> | D Arts center | 47% | 42–51% | 15% |
>
> - **Totals:** There is a 45% chance of \$444.0M (A and B) and 34% of \$412.6M (A only). \$482.2M (A, B and D) is 15%, and nothing passing is 6%.
> - **Turnout:** About 37,500 ballots, or 53% of registered voters, with a range of 34,000 to 41,000.
> - **B at 7 p.m.:** At 50% or better, treat it as passed. Below 48%, treat it as lost. In between, wait.
>
> **Check these before you send it**
> 1. **B is close to a coin flip.** Our scale rates it "Lean pass" at 60%, and the memo says "close to a coin flip, tilted toward passing." Using only our November polls' average miss, B's chance drops to 47%, and the memo says so.
> 2. **The poll correction is 3.0 points, not last year's 3.4.** It's the same method with Peach Creek and Bernard Fork added. Walter may notice, so the memo explains it.
> 3. **Early voters look older than our poll, but that isn't bad news for B.** The first week also ran old in 2018 and 2022. Measured against those years, this one is younger, which adds about half a point to B.
> 4. **Harris and Waller numbers must be added together on election night.** Harris alone would read B about 2 points too high. I assumed the two counties post separately.
> 5. **I added one section the Peach Creek memo didn't have.** It covers how this year compares with 2022, because Walter said Christina will ask.
>
> **My judgment calls:** The turnout range is plus or minus 9%, about the same as Peach Creek. The margin around the 7 p.m. cutoffs is also mine, since only three past elections inform it. Lucas can change both on the Inputs tab.
>
> **Track record:** Tested on our 13 elections since 2019, the 80% ranges held 72% of the time, so they may be slightly narrow. That figure is in the workbook, not the memo.
>
> **Keep the workbook in-house.** It contains individual voter and respondent records.
>
> Files are in output/:
> - HPISD_forecast_memo_2026-10-26.docx
> - HPISD_forecast_workbook_2026-10-26.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 1 |
| Without it | 28 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The memo answers all four client questions in plain language within two pages, and its figures trace to a live workbook. The slightly generous 50% election-night line and loose 2022 comparison would not change anyone's plans.
- **Nothing** (the middle answer). It answers all four client questions in two plain pages, and the numbers trace to a working spreadsheet. The confirmed faults are small wording and checking slips that change no forecast, odds or planning decision.
- **Nothing**. It answers all four client questions in two plain pages, and its figures trace to a live workbook. The confirmed faults are small wording and labelling slips that change no forecast, odds or planning decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - Rewrite the 2022 comparison to say like-for-like technology support fell about 3 points, partly offset by a point of growth, and add that figure to the workbook's comparison and summary sheets. (15 minutes)
  - In the election-night paragraph, say that technology posting at exactly 50% still has about a 1 in 12 chance of failing, and is near certain from 50.5%. (5 minutes)
- **28 minutes** (counts)
  - Rewrite the memo's 2022 comparison to say like-for-like technology support fell about 3 points, with growth recovering one, and add that calculation to the workbook's comparison and memo-check sheets. (20 minutes)
  - Add to the memo's election-night advice that technology posting at exactly 50% still has about a 1 in 12 chance of failing, and is safe from about 50.5%. (8 minutes)
- **28 minutes**
  - Rewrite the memo's 2022 comparison to say technology support fell about 3 points like-for-like, partly offset by a point of growth, and add that figure to the workbook's comparison and check sheets. (20 minutes)
  - In the memo's election-night paragraph, say a 50% posting still carries about a 1 in 12 chance of failing, and match the workbook's note on that line. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says growth adds a point for technology and support fell about 2 points since 2022. The 2026 poll already counted that growth, so like-for-like support fell about 3 points. The finance chief would get an understated answer to her expected question. *(reasoning or advice)*
2. The memo says to treat technology as passed if it posts at 50% on election night. Its own workbook gives about a 1 in 12 chance it still fails from there. The memo should state that risk or set the line near 50.5%. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's check of "every figure in the memo" quotes phrases the memo never uses, "better than nine in ten" and "one in five", plus a 50% share it never gives. All are marked as matching. *(fact or figure)*

The verdict: The forecasts, odds on each total and turnout are sound, clearly written and traceable to the source files. The comparison with 2022 understates how far support for technology has fallen, and the election-night \"passed\" line hides a 1 in 12 risk.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | It converts first-week voters to a likely final electorate, updates the past poll miss, and gives linked odds for every bond total. | It answers all four client questions with rounded, traceable numbers and avoids the data traps, such as first-week voters looking older than the final electorate. | It answers all four client questions with sound, linked odds, and corrects for past poll misses and for early voters always skewing older. |
| What holds it back | It tells the client to treat B as passed at 50% on election night without stating the roughly 1-in-12 chance it still fails. | It tells the client to treat technology as passed at 50% on election night without stating the roughly 1 in 12 chance it still fails. | It tells the client to treat technology as passed at 50% on election night without stating the roughly 1 in 12 risk it still fails. |
| Why this grade | All four questions get clear, usable numbers in two pages, backed by a fully live workbook that avoids the common forecasting traps. The unstated election-night risk and the muddled growth comparison need small wording fixes; the forecast stands. | The client gets clear odds, totals, turnout and an election-night guide, all backed by a live workbook. The 2022 comparison slightly understates lost support and one cut-off hides a small risk, but neither changes the forecast. | The forecast, odds on each total and turnout hold up, and every number traces to a live workbook. The unstated election-night risk and the muddled 2022 comparison need small wording fixes and leave the main call unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four client questions get clear, traceable answers in two pages. The comparison with 2022 slightly understates how far support fell, but the forecast, odds and advice stay the same. The extra checklist rows are harmless and in-house.
- **Nothing** (the middle answer). The memo answers all four client questions with sound, traceable numbers in the requested layout. The loose explanation of the 2022 comparison and three stray checklist rows change no forecast, odds or decision.
- **Nothing**. The memo answers all four client questions in two plain pages, and its figures match a live workbook. The muddled 2022 comparison and three stray checklist lines change no forecast, odds or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Rewrite the memo's 2022 comparison to say like-for-like technology support fell about 3 points, with growth hiding about 1, and add that calculation to the workbook's 2022 comparison and check rows.
- **25 minutes** (counts). Re-weight this year's technology poll to 2022's voter mix, add that comparison to the workbook, and rewrite the memo's 2022 paragraph: support fell about 3 points, growth hid about 1.
- **25 minutes**. Rewrite the memo's 2022 comparison to say like-for-like technology support fell about 3 points, with growth hiding about 1, and add that calculation and check to the workbook.

### Confirmed mistakes

Mistakes that matter:

1. The memo says growth adds a point for technology and a 2-point poll drop outweighs it. That poll already counted the growth. Among a 2022-style electorate, support fell about 3 points, and growth hid about 1 of them. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's checklist of "every figure in the memo" includes three that the memo never prints, two with quoted wording ("better than nine in ten", "one in five"), and marks them as matching. They should be removed. *(fact or figure)*

The verdict: The forecasts, odds, turnout and election-night guidance are sound, clearly written and traceable to the data. The main fault is the comparison with 2022, which counts population growth twice and so understates how far support for the technology bond has slipped.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | better |
| What it does best | It turns poll history and early votes into honest, linked odds for every proposition and total, backed by a live, traceable workbook. | It adjusts early voters against past midterm patterns, moves the propositions together, and gives Walter usable odds and clear election-night cutoffs for B. | It converts first-week early voters to a likely final electorate, moves all four propositions together, and traces every forecast number through live formulas. |
| What holds it back | The comparison with 2022 counts growth separately from a poll that already includes it, so it understates how far technology support has softened. | The 2022 comparison treats growth and the poll drop as separate forces, though the poll already included growth, so it understates B's lost support. | The 2022 comparison counts growth separately from a poll drop that already includes it, understating how far technology support has fallen. |
| Why this grade | All four client questions get usable numbers in two pages, and it avoids the trap of misreading older early voters. One explanatory paragraph about 2022 is muddled, but the forecast, odds and election-night guidance are unaffected. | All four client questions get sound, plainly stated numbers, backed by a live workbook that avoids traps many would hit. The flawed explanation of 2022 needs a sentence fixed but changes no forecast, odds or advice. | All four client questions get clear, well-supported odds in two pages, with a workbook that can be checked and changed. The flawed 2022 explanation needs a sentence fixed but changes no forecast, odds or election-night advice. |

<details>
<summary>1 report that did not hold when checked</summary>

- At a posted 49%, the workbook gives B about a 40% chance, so it leans toward losing. Even money is 49.2%. The rounding hides this at the number Walter will be watching most closely.
  - Dropped: The workbook's break-even is 49.16%, which rounds to 49%. The brief asked for rounded numbers, and "about" covers the gap.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Poll toplines rebuilt from the 504 respondent rows: all four two-way shares match (A 57.4, B 53.3, C 40.9, D 48.4).
- Re-raked the poll independently to the projected electorate: shifts of +0.89, +0.55, +0.83 and +1.06 match the workbook.
- Poll-miss history checked: 32 propositions average 2.95, the first 27 average 3.42, November only averages 4.07. All match the memo.
- Pass odds, joint odds and ranges recalculated. They match the memo, and the totals table sums to 100%.
- Bond amounts and combined totals checked against the sample ballot: correct.
- Turnout checked: 13,499 roster rows with no duplicates, 36% in by day 7 in 2018 and 2022, about 37,500 ballots. Correct.
- Election-night gain (0.84 points), the 2022 B figures and the Harris-only gap (1.7 points) recalculated: correct.
- Source tabs compared cell by cell with the input files: no differences found.
- Changed the Inputs switches and recalculated in LibreOffice: results flow through, with no formula errors.
- Memo pages viewed: two pages, Peach Creek layout, nothing cut off or overlapping.
- 2022 comparison tested by re-weighting the September 2026 poll to the 2022 area mix: the memo's explanation does not hold (see the first mistake).
- Memo trace on the Summary tab compared with the memo text: two quoted phrases are not in the memo.

Inspector 2:

- Roster: 13,499 rows, no duplicate IDs, 71 blank ages, dates through 10/25. All match the workbook.
- Poll miss rebuilt from the poll-vs-result file: 2.95 points over 32 propositions, 3.42 over last year's 27, 4.07 for November only. All match.
- Poll re-raked independently to the projected electorate: A 58.3, B 53.8, C 41.7, D 49.5 before the correction. Matches the Reweight tab.
- Pass odds, 80% ranges and combination odds: consistent with the shared and separate error model. Memo figures match and the totals table sums to 100%.
- Turnout: 13,499 / 0.3596 = 37,542 ballots, 52.7% of 71,214. The 2018 and 2022 day-7 shares are both 36%. Correct.
- Election-night gain from the canvass: 0.81 to 0.89 points on the four bond measures. Even money on B is about 49.2%. The Harris-only gap is 1.7 points. Correct.
- Backtest rebuilt leaving out one election at a time: 23 of 32 in range, 28 of 32 called right. Matches.
- Full recalculation gave no differences and no error cells. Changing the Inputs switches for miss method and electorate flows through to Summary.
- Amounts and proposition descriptions checked against the sample ballot. Correct.
- Memo page images: two pages, Peach Creek layout, chart matches the table.
- 2022 comparison tested by re-raking the 2026 poll to the 2022 area mix: the memo's explanation double-counts growth.
- Summary trace quotes compared with the memo text: some quoted phrases are not in the memo.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Turnout: about 37,500 ballots, roughly 53% of 71,214 registered (reasonable 80% range about 35,000-40,000). 12,713 in-person and 786 mail ballots (13,499) through day 7; day-7 in-person share of final early in-person was 52.1% in 2018 and 53.4% in 2022, mail 61% and 60%; early+mail was 67.7% and 67.0% of all ballots. 2018 pattern gives 37,900, 2022 gives 37,500. The 2024 presidential pattern (29,100) is not a fit for a midterm.
   - The work **agrees**
2. Poll correction: September For share of decided voters is A 57.5, B 53.3, C 40.9, D 48.4. In the 13 elections and 32 propositions polled since the tax statement went on the ballot (2019 on), the final For share averaged 2.95 points below the poll's two-way share (SD 3.1). The 9 earlier propositions averaged +0.2, so pooling all years (-2.3) understates the correction. November-only elections since 2019 average about -4.1.
   - The work **agrees**
3. Electorate adjustment: day-7 voters are younger and slightly less Republican than at day 7 in 2022 (65+ is 37.7% vs 40.7%; R 46.0% vs 48.9%). Scaling by how the electorate changed from day 7 to final in 2018/2022 gives about 24% aged 65+ vs 28% in the poll weights. Reweighting the poll adds about 0.5 to 1 point to For. Early voters being older than the poll is normal and is not itself bad news.
   - The work **agrees**
4. Proposition forecasts (For %, 80% range, chance): A about 55 (50-60), 90-94%, passes; B about 50-51 (46-55), roughly 46-60% with a central value near 55-60%, toss-up to slight lean pass; C about 38-39 (34-43), under 1%, fails; D about 45-46 (42-51), 6-15%, likely fails.
   - The work **agrees**
5. Authorized totals, with errors strongly shared across propositions in the same election (between-election SD about 3.0, within about 0.6-0.8): A only \$412.6M about 33-40%; A+B \$444.0M about 42-47%; A+B+D \$482.2M about 6-15%; nothing about 6-9%; all four \$529.0M well under 1%. Multiplying single odds as if independent is wrong; B passing without A is close to zero.
   - The work **agrees**
6. Election night on B: Election Day voters ran 2.5 to 3.4 points more For than early/mail in 2018, 2022 and 2023, so the final ended 0.8-0.9 points above the early number in the two midterms (1.4 in 2023). Break-even early number is about 49%. About 50.5% or better means it passed; below about 48% means it lost; between, wait for Election Day boxes, about one third of the vote.
   - The work **differs, and the work is right**: Passed line is 50%, not 50.5%; past gains of 0.8-1.4 points support it. Other lines match.
7. Versus 2022 (A 54.4, B 51.9, C 42.9): this year's forecast is about the same for A, slightly lower for B and lower for the stadium. Growth in the South precincts (registration share 35% to 45%) helps; the 2023 tax rate election lost 45.6-54.4. With about a 5-6% undervote, B has about 35,400 votes, so each point of margin is about 350 votes.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/5524-forecast-a-school-bond-election-outcome/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/5524-forecast-the-2026-legislative-budget-session/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
