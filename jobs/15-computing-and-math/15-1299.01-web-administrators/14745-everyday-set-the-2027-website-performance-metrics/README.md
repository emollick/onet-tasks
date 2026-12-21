# Set the 2027 website performance metrics

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14745

> **O\*NET task:** Develop Web site performance metrics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose and define up to ten website metrics for a mold-parts supplier, set baselines, quarterly targets and color limits, and build a self-coloring monthly scorecard. |
|:---|:---|
| Employer (invented) | Walnut Creek Mold Supply, Erie, PA |
| To hand over | Excel workbook with scorecard, metric definitions, baselines and 2027 targets |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **25 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#website** · Tuesday, December 8, 2026
>
> **Denise Armstrong** 8:42 AM  
> Andre, I need the 2027 website metrics set before I see Lisa on the 17th. The hits and page views report goes away after December. It has never told anyone whether the site works.
>
> **Denise Armstrong** 8:45 AM  
> One Excel workbook please:
> - a one-page scorecard Lisa can read, Sep through Nov filled in, with room for Dec 2026 through Dec 2027
> - definitions: what each metric counts, what's left out, which export it comes from, the math, whose it is
> - baseline for each one, a target for each quarter of 2027, and where it goes yellow and red
>
> Baseline is Sep through Nov. Color this fall's months and December against the Q1 targets.
>
> **Denise Armstrong** 8:46 AM  
> Ten metrics max. The questions we agreed on are in Rachel's Nov 19 notes. Where nobody gave a number, you propose one and say why in a line.
>
> **Malia Bryant** 8:51 AM  
> Split phone from desktop on the quote form. Phone is where we lose them.
>
> **Gerald Kim** 8:58 AM  
> Exports are in the folder, all Sep 1 to Nov 30. We can pull every one of them again on the 1st of each month, so whatever you pick has to come out of these. No money for new tools.
>
> **Denise Armstrong** 9:03 AM  
> And nobody should be coloring cells by hand. You type the month's numbers in one place and the scorecard does the rest. Post it here by Monday.
>
> **Attached**
> - Website 2027 notes 2026-11-19.docx
> - Web Report Oct 2026.xlsx (the old one)
> - uptime_incidents_Sep-Nov2026.csv
> - rum_beacons_Sep-Nov2026.csv
> - cdn_status_daily_Sep-Nov2026.csv
> - ga4_events_Sep-Nov2026.csv
> - erp_web_rfqs_orders_Sep-Nov2026.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Web Report Oct 2026.xlsx](inputs/Web%20Report%20Oct%202026.xlsx) · Excel workbook, 6 KB
- [Website 2027 notes 2026-11-19.docx](inputs/Website%202027%20notes%202026-11-19.docx) · Word document, 38 KB
- [cdn\_status\_daily\_Sep-Nov2026.csv](inputs/cdn_status_daily_Sep-Nov2026.csv) · CSV table, 4 KB
- [erp\_web\_rfqs\_orders\_Sep-Nov2026.xlsx](inputs/erp_web_rfqs_orders_Sep-Nov2026.xlsx) · Excel workbook, 62 KB
- [ga4\_events\_Sep-Nov2026.csv](inputs/ga4_events_Sep-Nov2026.csv) · CSV table, 68 KB
- [rum\_beacons\_Sep-Nov2026.csv](inputs/rum_beacons_Sep-Nov2026.csv) · CSV table, 493 KB
- [uptime\_incidents\_Sep-Nov2026.csv](inputs/uptime_incidents_Sep-Nov2026.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Website scorecard 2027.xlsx](output/Website%20scorecard%202027.xlsx) · Excel workbook, 82 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise, the 2027 website scorecard workbook is ready. It has ten metrics covering the seven questions. September through November are filled in, and there is room through December 2027.
>
> Against the Q1 targets, **November is 2 green, 5 yellow and 3 red.** The reds are:
> - **Uptime around the clock:** 99.78%, against the host contract's 99.9%.
> - **Product pages on phones:** 4.27 seconds, against Google's 2.5.
> - **Searches that find nothing:** 18.4%, against a Q1 target of 15%.
>
> Malia is right about phones: this fall 20% of quote requests started on a phone were finished, against 50% on desktop.
>
> **Each month:** Andre types the numbers on the Monthly numbers tab and pastes in that month's outage lines. The scorecard fills and colors itself. The Monthly steps tab has the formula to run in each export. I checked the formulas against the fall files in LibreOffice, not Excel, so open it once in Excel before the 17th.
>
> **Before you see Lisa**
> 1. **Are you comfortable with the numbers I proposed?** They are the targets for business-hours uptime, server errors and checkout, the steps toward Helen's, Malia's and Lisa's goals, and every red line except Google's. The reasons are on the Targets tab, and changing a number there recolors the scorecard.
> 2. **Who fixes the checkout and quote form crashes?** They caused 150 of this fall's 252 minutes down in business hours. The April form may help with the quote side. Nothing on the calendar touches checkout until August, and that work is new features. Without a fix, the uptime targets are unlikely to be met.
> 3. **Is the line to Lisa right?** I wrote the sentence under the scorecard title: "Not well enough yet…" It's on the Monthly numbers tab if you want to change it.
>
> **How I counted**
> - **Server errors leave out Sundays.** That export is by day, so the maintenance window can't be removed on its own. With Sundays in, the fall baseline is 11.5 errors per 10,000 requests instead of 10.0.
> - **Search will probably be yellow in April and May.** Helen's 10% is for the end of June, so June is the month to judge.
> - **November's 110 good quote requests could drop slightly.** Eleven were still open when the export was run, and reps may void some.
>
> The workbook is at `output/Website scorecard 2027.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 2 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The fall figures match the exports, and the one-page scorecard colors itself against sensible targets. The monthly steps already say to check "Ready" before reading the scorecard, and the wording slip about red changes no decision.
- **Nothing** (the middle answer). Every fall figure matches the exports, and targets, definitions and automatic coloring are all there. The false-green risk arises only if outage lines are skipped; the sheet flags that and the monthly steps say to check.
- **Nothing**. The fall figures match the exports, the targets follow the meeting notes, and a trial December colored itself correctly. Missing outage lines trigger a visible warning the monthly steps say to check. The wording slip matters only on exact ties.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Make each month's uptime figures and the headline's latest-month test stay blank until that month's check says "Ready", then test with missing and jumbled outage lines.
- **20 minutes** (counts). Change the scorecard's monthly formulas so a month's figures, colors and headline stay blank until its check says "Ready", then test with missing and out-of-order outage lines.
- **25 minutes**. Change the scorecard's uptime and latest-month formulas, for every month, to stay blank until that month's check says "Ready", then test with missing and out-of-order outage lines.

**Confirmed mistakes**

Mistakes that matter:

1. The scorecard ignores the workbook's own "Ready?" check. If the outage count is typed but the outage lines are missing or out of order, uptime can show a false green, even 100%, and the headline moves to that month. It should wait for "Ready". *(does not work)*

Slips that would do no harm:

1. The target notes say red means the new phone form is "no better than the old form" and the August checkout work "didn't help". A result exactly equal to this fall's level shows yellow; only a worse one shows red. *(wording)*

The verdict: A strong, usable workbook: the fall figures match the exports, the targets are explained, and the colors set themselves. Its one real weakness is that the scorecard can show false green uptime when the outage log is incomplete, with the warning only on another tab.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | A correct one-page scorecard that answers Lisa's seven questions, backed by reasoned targets and exact monthly formulas for each export. | Outage, speed, form and quote figures follow the meeting's rules correctly, and ready-to-paste formulas let the team repeat them every month. | Every fall figure I recomputed from the exports matches, including overlapping outages counted once and the Sunday maintenance window removed. |
| What holds it back | The scorecard does not wait for its own "Ready" check, so a month with missing outage lines can briefly show false green uptime. | The scorecard ignores its own "Ready" check, so typing an outage count without pasting the outage lines can show falsely green uptime. | The scorecard ignores its own "Ready?" check, so a month with missing or misordered outage lines can show false green uptime. |
| Why this grade | The fall figures I recomputed match the exports, including the tricky overlapping outages and maintenance windows. Everything requested is there and usable. The one real flaw appears only if a monthly step is skipped, and the input tab flags it. | It delivers everything asked, with correct fall numbers, reasoned targets, automatic coloring and a plain answer for Lisa. The false-green risk is real, but it needs a skipped step that the workbook itself flags. | The numbers are right, all seven agreed questions are answered on one page, and targets are reasoned and tied to planned work. The unguarded uptime result is a real gap, but the entry tab flags it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The fall figures match the exports, and the page for Lisa is clear and colors itself. The remaining faults are loose wording and a forgotten-paste gap that the workbook's own Ready check already flags.
- **Nothing** (the middle answer). The fall figures match the source files, and targets, definitions and automatic coloring are all there. The faults are small: the monthly steps already include a readiness check that catches missing outage details, and the wording slips change no result.
- **Nothing**. The scorecard answers all seven questions, the fall figures hold up, and targets come with reasons. The faults are small wording slips and a missed-paste case that the workbook's own readiness row already flags.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**
  - Change the scorecard's uptime and latest-month formulas to stay blank until that month's readiness check says Ready, copy across all months, update the step 21 wording, and test with missing outage details. (20 minutes)
  - Reword the Monthly steps introduction and column heading to say copy the text inside the cell, not the cell itself, then try it once in an export. (5 minutes)
- **25 minutes** (counts)
  - Make the scorecard's uptime results and its latest-month selection wait until that month's readiness check says Ready, across all 16 months, then test with missing outage lines. (20 minutes)
  - Reword the Monthly steps instructions and column heading to say copy the text inside the cell, not the cell itself, then try it on one export. (5 minutes)
- **25 minutes**
  - Make the scorecard's uptime results and month selection depend on the "Ready?" check for all 16 months, update the step describing this, then test with outage details missing. (20 minutes)
  - Reword the Monthly steps instructions and column heading to say copy the text inside the cell, not the cell itself, then try it in one export. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If someone types the month's outage count but forgets to paste the outage details, the scorecard shows 100% uptime in green and publishes the month. The workbook's own readiness check spots the gap, but the scorecard ignores it. It should hold the month back. *(does not work)*
2. The monthly steps say to paste each formula into the export, but the formulas are stored as plain text. Copying the cell pastes the words, not a result. The steps should say to copy the text inside the cell or re-enter it after pasting. *(does not work)*

Slips that would do no harm:

1. The message says November's 110 good quote requests could drop if staff later void some still open. The Definitions tab says a request voided after the 1st still counts, so 110 would stand. One rule should appear in both places. *(reasoning or advice)*
2. The Targets tab says red in spring means the phone quote form is "no better" than the old one. A result equal to the old 20% would show yellow, so red means worse. The year-end checkout note has the same slip. *(wording)*

The verdict: A clear one-page scorecard whose fall figures match the source files, with sound definitions and reasoned targets. Before December is loaded, fix the monthly routine: a forgotten paste shows perfect uptime in green, and the supplied formulas paste as plain text.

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
| What it does best | A clean one-page scorecard answers the seven agreed questions with correct fall figures, reasoned targets and colors that update themselves. | The fall figures match the raw exports, with overlapping outages, maintenance windows, test orders and spam all handled as the team agreed. | It counts the messy exports correctly, including overlapping outages and the Sunday maintenance window, and gives a reason for every target. |
| What holds it back | If someone enters the outage count but forgets to paste the outage lines, the scorecard publishes a false green 100% uptime. | The scorecard can publish a false green 100% uptime if outage details are not pasted, even though its own readiness check flags the gap. | If the outage details are not pasted in, the scorecard publishes a green 100% uptime even though its own readiness check sees the gap. |
| Why this grade | Everything requested is there, and the fall numbers I recomputed from the exports matched. Outage overlaps and maintenance are handled carefully. The missing safeguard and awkward formula-pasting instruction are quick fixes that don't affect the meeting with Lisa. | Everything requested is there, my recalculated fall numbers matched, and targets come with sensible reasons. The missing safeguard and awkward formula-copying step need fixing, but most professionals would leave bigger counting errors or gaps. | The fall uptime and phone speed figures I recalculated matched, everything requested is there, and the scorecard colors itself. The missing safeguard and awkward formula-copying step need quick fixes, but Denise could take this to Lisa now. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 17 monthly inputs for Sep, Oct and Nov from the five exports (uptime, RUM, CDN, GA4, ERP): every one matches the Monthly numbers tab.
- Rebuilt downtime with overlaps merged and Sunday 2 to 5 am removed: 128/163/92 minutes around the clock and 56/125/71 in business hours. All match.
- Recomputed baselines and fall colors against the Q1 targets: November is 2 green, 5 yellow, 3 red, as stated.
- Checked the supporting claims: 150 of 252 minutes from checkout and quote form crashes, 64 from search, 71 of 383 with the whole site down, 11.5 vs 10.0 errors, phone checkout 39% vs desktop 71%, CLS 0.086, 404s at 97 per 10,000. All hold.
- Ran every Monthly steps formula on the fall exports: all give the 'Sep to Nov together' figure (the two AGGREGATE formulas give 4338 and 272).
- Filled December 2026 through December 2027 with test data and recalculated: months, quarter targets, colors and headline all move correctly.
- Tested outages crossing midnight, a weekend, the Sunday window and 7 am, plus overlapping outages: minutes are counted correctly.
- Typed a December outage count of 4 without pasting the log lines: the scorecard still published December with uptime at 100% green.
- Checked the request: ten metrics, seven questions, phone/desktop split, owners, exports, quarterly targets, red lines and reasons are all present, and the scorecard prints on one readable page.

Inspector 2:

- Recalculated uptime minute by minute from the incident file, merging overlapping monitors and removing Sunday 2 to 5 am. Minutes down were 128/163/92 around the clock and 56/125/71 in business hours. All match.
- Recalculated phone product-page LCP and INP 75th percentiles (4444.5/4320/4270.25 ms and 280/272/262 ms; fall 4338 and 272). All match.
- Recalculated Monday-to-Saturday server errors per 10,000 (11.0/10.6/8.2, baseline 10.0; 11.5 with Sundays in). All match.
- Recalculated GA4 search, quote form and checkout rates by device from the raw events. All match. November checkout is 145/224 = 64.7%. It is green only because results are rounded to 65% before coloring, which the Definitions tab discloses.
- Recounted good web quote requests from the ERP file, less tests, spam and duplicates (102/134/110, average 115; 11 still open in November). All match.
- Checked the targets and owners against the Nov 19 notes (99.9% contract, Google lines, 10% by June, 60%/40%, 140 a month). All are carried correctly.
- Checked figures in the message and the Targets reasons (150 of 252 minutes, 64 of 252, 23 of 799, 39%/71%, about 150 quotes). They hold.
- Filled Dec 2026 to Mar 2027 with about 90 made-up overlapping, overnight and Sunday outages in LibreOffice. The log's minutes matched a brute-force count in every month, and the scorecard advanced and colored correctly.
- Filled December with an outage count but no pasted outage lines. The scorecard showed 100% uptime, green.
- Checked the conditional formatting ranges, sheet protection, print setup and page images. The scorecard fits one page with no overlaps or cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Availability around the clock, any of four pages down = down, overlaps counted once, Sunday 2-5 am window excluded: down 128 min in Sep (99.70%), 163 in Oct (99.63%), 92 in Nov (99.78%); baseline 383 min, 99.70%. Nov 15 counts the 21 min past 5 am. Every month misses the host's 99.9%.
   - The work **agrees**
2. Availability Mon-Fri 7 am-8 pm ET: down 56, 125 and 71 min, of 17,160 min each in Sep and Oct and 16,380 in Nov = 99.67%, 99.27%, 99.57%; baseline 99.50% (252 of 50,700 min). The Oct 19 search outage counts only 20 min (19:40-20:00). Weekday holidays are left in the denominator.
   - The work **agrees**
3. Phone product-page speed, 75th percentile of raw beacons with device mobile and page\_type product: LCP 4.44, 4.32, 4.27 s, baseline 4.34 s against Google's 2.5 s; INP 280, 272, 262 ms, baseline 272 ms against 200 ms; CLS baseline about 0.086, already inside 0.1. The baseline is a pooled p75, not an average of beacons. Targets should step down after the February photo work and the May CAD viewer change.
   - The work **agrees**
4. Server error rate = status\_5xx / requests in the CDN file: 0.115% in each of Sep, Oct and Nov; baseline 0.115%. The target is the worker's proposal and should be below this.
   - The work **differs, and the work is right**: It leaves out Sundays to honor the maintenance rule, giving 11.0, 10.6, 8.2; it discloses 11.5 with Sundays in.
5. Searches with no result = search\_zero\_results / view\_search\_results by event count: 19.8%, 18.6%, 18.4%; baseline 19.0% (4,470 of 23,582). On sessions it is 27.7%, usable if defined that way. Target 10% or under by the end of Q2 2027, held in Q3 and Q4.
   - The work **agrees**
6. Quote form completion = rfq\_submit / rfq\_start in GA4 sessions: desktop 49.3%, 53.3%, 46.9%, baseline 49.9% (255 of 511); phone 23.0%, 19.2%, 17.6%, baseline 20.0% (53 of 265). Q4 targets are 60% desktop and 40% phone, with the step coming after the April form change. On event counts the baselines are 47.1% and 19.0%.
   - The work **agrees**
7. Checkout completion = purchase / begin\_checkout in GA4 sessions: 63.1%, 67.2%, 64.7%; baseline 65.1% (460 of 707), or 59.8% on event counts. Numerator and denominator both come from GA4, not ERP orders over GA4 starts. The target is proposed, with gain expected after the August checkout work.
   - The work **agrees**
8. Good web quote requests from the ERP, leaving out TEST, Void-spam and Void-dup: 102 in Sep, 134 in Oct, 110 in Nov; 346 total, baseline 115.3 a month. GA4's 314 is not the count of record. Q4 2027 target is 140 a month.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
