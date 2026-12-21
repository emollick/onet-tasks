# Write the winter forecasting research scan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21835

> **O\*NET task:** Read scientific articles, conference papers, or other sources of research to identify emerging analytic trends and technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The studies in this assignment and their results are invented. They are not evidence of anything.

| What was asked | Read five new research papers on demand forecasting and write the team's quarterly scan of what is emerging, then update the reading log and technology radar. |
|:---|:---|
| Employer (invented) | Walworth Run Supply Co., Cleveland, OH |
| To hand over | Word research scan and updated Excel reading log |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **10 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andre Lane <andre.lane@walworthrun.com>  
> **To:** Kai Kaplan <kai.kaplan@walworthrun.com>  
> **Date:** Tuesday, February 10, 2026, 9:12 AM  
> **Subject:** Winter research scan, you're up
>
> Hey Kai,
>
> Your turn on the quarterly research scan. Abebe did the fall one and it's in the folder, along with the reading log and five papers people have passed along since then.
>
> Two of the five are on the pretrained forecasting models. Larkmoor pitched Folake last month and left her the fine-tuning paper, so she'd like to know if there's anything in it for us. Judith sent the one about the AI assistant for planner overrides. The other two are ones I grabbed, the conformal one and the one about using item descriptions for new parts.
>
> What I need:
>
> 1. The Winter 2026 scan as a Word doc, same layout as Abebe's. Four pages or so is plenty.
> 2. The reading log (Excel) with the five papers added and the Radar tab brought up to date.
>
> Folake and Judith will read the first page and probably stop there, so make sure it works on its own and goes easy on the jargon. The rest is for us, and I'd like the notes solid enough that nobody has to reopen the PDFs to remember what a paper actually showed.
>
> For Q2 we have room for one proper trial plus one small thing on the side. Tell me which you'd pick, if any, and roughly what we'd test. If the honest answer on something is "not yet," that's fine, just say what we'd be waiting for.
>
> The "What we run today" table at the back of the fall scan is still right, so carry it over as is.
>
> Friday the 13th works for me. I'm taking it into Q2 planning the following Tuesday.
>
> Thanks man,  
> Andre

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fairbrass\_2025\_finetuning\_intermittent\_preprint.pdf](inputs/Fairbrass_2025_finetuning_intermittent_preprint.pdf) · PDF, 180 KB · marked "simulated" for this repository
- [Pettifer\_2025\_LLM\_override\_field\_trial.pdf](inputs/Pettifer_2025_LLM_override_field_trial.pdf) · PDF, 147 KB · marked "simulated" for this repository
- [Quintanar\_2026\_conformal\_reorder\_points.pdf](inputs/Quintanar_2026_conformal_reorder_points.pdf) · PDF, 158 KB · marked "simulated" for this repository
- [Reading log.xlsx](inputs/Reading%20log.xlsx) · Excel workbook, 12 KB
- [Renneke\_2025\_pretrained\_forecasters\_spare\_parts.pdf](inputs/Renneke_2025_pretrained_forecasters_spare_parts.pdf) · PDF, 150 KB · marked "simulated" for this repository
- [Research scan Fall 2025.docx](inputs/Research%20scan%20Fall%202025.docx) · Word document, 41 KB
- [Vrijling\_2025\_text\_embeddings\_cold\_start.pdf](inputs/Vrijling_2025_text_embeddings_cold_start.pdf) · PDF, 135 KB · marked "simulated" for this repository

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Reading log.xlsx](output/Reading%20log.xlsx) · Excel workbook, 14 KB
- [Research scan Winter 2026.docx](output/Research%20scan%20Winter%202026.docx) · Word document, 45 KB

Research scan Winter 2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Research scan Winter 2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Research scan Winter 2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Andre,
>
> The Winter 2026 scan and the updated reading log are done. The scan follows Abebe's layout with one added section, "Proposed for Q2". It runs to five pages, and "What we run today" at the back is carried over unchanged.
>
> **My Q2 picks**
> - **Main trial: correcting reorder points by demand class (your conformal paper).** It meets both conditions we set in the fall: service shown by class, and the effect on stock. Service went from about 90% to about 95% at two wholesalers, one with nearly our demand mix. We'd replay our last 52 weeks, then run it beside the live system without changing orders.
> - **Side job: a size rule for small overrides.** In Judith's paper, dropping every change under 15% did about as well as the AI assistant. We can test our own cut-off on the override log.
>
> **Not yet**
> - **Larkmoor:** Their own staff wrote the paper. It covers one customer, drops 86% of that customer's items and tests nothing at the 95% level. The independent paper found similar models 9–13% worse than our kind of method on slow movers. The scan lists what Folake could ask them for.
> - **AI assistant for overrides:** We'd wait for enough planner notes that name a specific event, plus IT review.
> - **Item descriptions for new parts:** Filling in the "supersedes" field comes first.
>
> **Please check before Tuesday**
> - **The \$1.5M of extra stock is my estimate.** It applies the paper's percentages to our \$31.0M, with a range of \$1.3M to \$1.9M. Ours could run higher because we have more long-lead imports. The trial itself buys nothing.
> - **The go/stop limits are my proposals.** We'd go ahead if every class reaches at least 94% and stock rises no more than about 6%. Purchasing should agree to them.
>
> **In the log**
> - I put February 12 as the date read for all five papers; correct it if you want the actual dates.
> - Judith's paper covers two radar topics: the size rule is at Try and the assistant is at Watch. The paper's own row says Try, which refers to the rule.
> - Every topic's "Last reviewed" date is now February 13, as the Key tab asks.
>
> Files are in output/:
> - Research scan Winter 2026.docx
> - Reading log.xlsx
>
> Kai

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | 18 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendations are sound and figures checked against three of the papers hold up. Some page-one wording is loose, but the trial costs no stock, spending is decided later, and the detailed notes state the main limits.
- **Nothing** (the middle answer). The recommendations are sound and the figures I checked match the papers. Page 1 skips a few caveats that the notes mostly give, but the proposed trial buys no stock, so nobody would decide differently.
- **Nothing**. The figures I checked match the papers, and the recommendations are sound and cautious. The loose wording on page 1 is explained in the notes and would not change the Q2 decision, the Larkmoor answer or any spending.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **16 minutes**
  - Reword the page 1 trial paragraph to say the result came from replaying past demand with simulated stock, and that the cost of slow stock becoming obsolete was not counted. (6 minutes)
  - Add to the page 1 Larkmoor paragraph that the independent test used other companies' models as released, not tuned on customer data, so it does not test Larkmoor's actual pitch. (5 minutes)
  - Rewrite the summary table's P-027 result: other item details cut error from 0.94 to 0.86, descriptions cut it further to 0.78, and only the descriptions' gain disappears within a year. (5 minutes)
- **18 minutes** (counts)
  - Reword the page 1 trial paragraph to say the result came from replaying past data with simulated stock, and that the cost of slow stock becoming obsolete was left out. (7 minutes)
  - Add to page 1's Larkmoor paragraph that the independent test used other companies' models without tuning them on customer data, so it does not test Larkmoor's main claim. (5 minutes)
  - Rewrite the summary table result: error falls from 0.94 to 0.86 with category, price and similar details, then 0.78 with descriptions; only the descriptions' extra gain fades within a year. (6 minutes)
- **20 minutes**
  - Reword the page 1 trial bullet to say the result came from replaying past demand with simulated stock, and that the cost of extra slow stock going obsolete was not counted. (8 minutes)
  - Add to the page 1 Larkmoor bullet that the independent test used models as released, not tuned on customers' own data, so it does not test Larkmoor's main claim. (5 minutes)
  - Rewrite the table entry to show error falling from 0.94 to 0.86 with item details and 0.78 with descriptions added, only the last step fading; match the reading log wording. (7 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Page 1 presents the safety stock result as something that happened at two wholesalers. It was a replay of past data with simulated stock, and the cost of extra slow stock going obsolete was left out. Page 1 readers are not told either point. *(missing)*
2. Page 1 uses an independent test of 'similar models' against Larkmoor without saying those models were untuned. Larkmoor's pitch is about tuning on the customer's own data, which that test did not cover, so Folake could misquote it. *(missing)*
3. The summary table credits item descriptions with cutting new-item error from 0.94 to 0.78 and says the gain is gone within a year. Half came from other item details such as category and price, and only the descriptions' share fades. *(fact or figure)*

Slips that would do no harm:

1. Two lines say the 15% rule 'matched' or was 'as good as' the AI assistant. The trial only failed to find a difference, and its authors say it was too small to rule out a modest advantage for the assistant. *(wording)*

The verdict: A sound, usable scan: the figures match the papers, the Q2 picks are well argued and the reading log is properly updated. Its weak spot is page 1, which leaves out key limits on the safety stock result and the Larkmoor comparison.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It turns the papers into a specific Q2 trial, with costs worked out on the company's own stock and clear go and stop rules. | It turns five papers into one clear trial and one side job, with local dollar figures, pass/fail rules and honest "not yet" answers. | It turns five papers into one clear trial and one side job, with class-by-class costs on the company's own stock and stated go/stop rules. |
| What holds it back | Page 1 leaves out that the safety stock result was simulated and that the independent test of models like Larkmoor's used untuned ones. | Page 1 omits that the safety stock result was simulated and that the independent test used untuned models, which matters to readers who stop there. | Page 1 leaves out that the safety stock result was simulated on past data and that the independent test used untuned models. |
| Why this grade | Both files are complete and usable, the trial and side-job choices are sound, and the notes dig past headline claims. Page 1 drops some caveats, but the later notes state them and the decisions still hold. | Everything asked for is there and usable in planning. The picks are sound, the notes are detailed and the log is properly updated. Page 1 drops two caveats, but the notes carry them and the trial risks no money. | Everything asked for is there. It sees through the vendor's headline claim and gives a trial plan ready for planning. The missing page 1 caveats matter, but the notes supply them and the trial buys no stock. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The figures I checked match the papers, page one stands alone, and the Q2 picks are clear and testable. Two slightly loose phrasings are covered properly in the detailed notes and would not change any decision.
- **Nothing** (the middle answer). The figures I checked match the papers, the recommendations are sound and specific, and the log is up to date. Two slightly loose phrasings are stated properly in the detailed notes and would not change any decision.
- **Nothing**. Figures I checked match the papers, the recommendations are clear and sensible, and the log is up to date. Two loose phrasings on the summary page are worded correctly in the detailed notes and change no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On page 1 and in the message, say the independently tested models were not tuned on company data, which is Larkmoor's offer, so that test doesn't settle it; keep "not yet".
- **10 minutes** (counts). In the page 1 Larkmoor paragraph and the message, say the independently tested models were not tuned on company data, which is what Larkmoor sells, so its version remains untested.
- **10 minutes**. On page 1 and in the message, say the independently tested models were used as released, not tuned on a company's own data as Larkmoor offers, so tuned performance remains unproven.

### Confirmed mistakes

Mistakes that matter:

1. Page 1 and the message tell Folake that an independent test found "similar models" worse on slow-selling parts. They omit that those models were not tuned on company data, which is exactly what Larkmoor is selling. The "not yet" still holds. *(missing)*

Slips that would do no harm:

1. The scan says the simple 15% rule "matched" the AI assistant and is "as good" overall. The trial only failed to show a difference (4.1% against 4.7%) and could not rule out a modest edge for the assistant. The detailed note words this correctly. *(wording)*

The verdict: An accurate, well-judged scan and log: the figures match the papers, the Q2 picks are sound and the stock cost is worked out. Its first page should say that the independent test used against Larkmoor covered only untuned models.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It turns five papers into two well-chosen Q2 tests with clear go/stop limits, cost estimates and honest "not yet" answers tied to the company's own numbers. | It turns five papers into a clear Q2 choice, with the stock cost worked out on the company's own figures and firm go/stop limits. | It turns five papers into a clear Q2 plan, with stock cost by demand class, go/stop limits and the hard cases reported separately. |
| What holds it back | The first page does not tell Folake that the independent test used untuned models, while tuning on company data is exactly what Larkmoor sells. | Page one cites an independent test against Larkmoor without saying those models were untuned, when tuning is exactly what Larkmoor sells. | Page 1 tells Folake similar models did worse on slow sellers without saying they were untuned, when tuning is exactly what Larkmoor sells. |
| Why this grade | The figures I checked match the papers, the vendor's weak evidence is exposed, and the trial plan is ready for planning. One missing caveat on page one matters but does not change the advice. | The figures I checked match the papers, the picks are sound, and the trial plan covers the hard cases. The omitted Larkmoor caveat matters to Folake but doesn't change the advice, and the detailed notes state it. | Every request is met, the paper figures I checked are right, and the trial plan is ready for the planning meeting. One missing caveat about the vendor's rivals should be added, but the advice stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all five papers and checked every figure quoted in the scan, the log and the message (accuracy, coverage, service, stock change, forecast gain, WAPE, sample sizes, intervals): all match.
- Recalculated the extra-stock table from the class shares of \$31.0M and the paper's rates for the method run in each class: total \$1.47M, about 88% of it in slow movers, range \$1.30M to \$1.89M. Matches the stated \$1.5M, 'almost 90%' and 1.3–1.9.
- Recalculated the derived figures: 89% service on slow movers, 86% of items dropped, a third of items under the 1.32 cut-off, 46 minutes of computing, 435 Toledo item-locations, about 170 specific notes a month over about five months, about 700 replacements a year, about 20,000 logged overrides, and over 80% slow movers in P-025 (81.0%). All hold.
- Compared the 'What we run today' table with the fall scan cell by cell: identical.
- Compared the reading log with the original: existing paper rows are untouched, five rows are added in ID order, and drop-downs, filters and freeze panes are kept and extended.
- Checked the Radar tab: existing topics carried over correctly, three new topics added, two at Try (within the limit), each trial named, and review dates follow the Key tab.
- Checked evidence grades against the Key definitions: defensible for all five papers.
- Looked at the page images: 'In short' fits on page one and nothing overlaps or is cut off in the scan. Five pages against 'four or so', which the message discloses.
- Checked the message against the files: its claims about the contents, the placeholder read dates and the estimates are accurate.

Inspector 2:

- Read brief, five PDFs, fall scan and old log first; compared every figure in the five paper notes and the at-a-glance table with the papers' tables: all match
- Recomputed the stock estimate by class (0.08 + 0.10 + 0.53 + 0.76 = \$1.47M; range 4.2–6.1% of \$31.0M = \$1.3M–1.9M; 88% in slow movers): matches
- Recomputed derived figures: 86% of items dropped, 89% service on slow movers, 435 Toledo item-locations, 46 minutes run time, 5 months to 819 notes, long-lead share twice the paper's, over 80% slow movers in P-025: all hold
- Compared 'What we run today' with the fall scan by text diff: identical
- Compared the log cell by cell with the original: P-001 to P-022 and the Key tab unchanged, P-023 to P-027 added in order, Radar topics re-sorted with no content lost, Since and Last reviewed dates follow the Key
- Checked statuses and evidence grades against the Key definitions and the limit of two Try topics: consistent between scan, log and message
- Looked at all five scan pages and the Papers and Radar sheet images: first page holds the whole summary; no overlaps or unreadable parts in the scan
- Checked claims in message.md against the files: five pages, one added section, date and status notes are true

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Conformal calibration moves from Watch to Try and is the natural main Q2 trial. Quintanar meets both conditions on the Radar tab: by-class calibration lifts service from 89.8% to 94.8% (GBQ base) and 90.5% to 94.9% (TSB-B), lumpy 86.9 to 94.4 and 87.6 to 94.5, for +5.3% / +4.2% stock, using the same two kinds of base forecast the company runs. Evidence: Strong (two wholesalers, independent).
   - The work **agrees**
2. Rough stock effect here, applying the paper's by-class changes to the company's stock mix (GBQ for smooth and erratic, TSB-B for intermittent and lumpy): .28x0.9 + .15x2.2 + .35x4.9 + .22x11.1 = about +4.7%, or about \$1.5M on \$31.0M. Caveats: long lead times (over 12 weeks) reach only 91.2% and are 14% of item-locations here; obsolescence is not priced; calibrate by class over the whole company, since erratic by location averages about 358 items (41,800 x 6% / 7), under the suggested 500.
   - The work **agrees**
3. Zero-shot pretrained models stay at Watch. Renneke is the independent test the radar asked for and the answer is mostly no: they win on MASE in every class (0.73 v 0.84 for LightGBM) but so does a zero forecast on slow movers; on 95% quantile loss they are only 2 to 5% better than LightGBM on smooth and erratic items (15% of item-locations, 58% of sales) and 9 to 13% worse than TSB with bootstrap on intermittent and lumpy items (85%). Evidence: Strong.
   - The work **agrees**
4. Larkmoor fine-tuning paper is Thin evidence and no case to buy (Watch or Park). The 17% headline is against Croston (0.718 to 0.596); against an untuned boosting model in Appendix A the gain is 3.4% (0.617 to 0.596). One customer, one 13-week holdout, 3,120 of 22,700 items kept (30+ non-zero weeks), no quantile results, vendor authors, not peer reviewed, needs a GPU and a commercial license. Gain over zero-shot falls to 2.1% for ADI over 2.
   - The work **agrees**
5. Text embeddings for new items are a new radar topic, Fair evidence (one company, point error only). WAPE in weeks 1-13 falls from 0.94 (category average, as used here) to 0.78, 9% better than attributes alone (0.86), and the benefit is gone within the year. Half the gain needs abbreviation clean-up. For supersessions, predecessor history is better (0.61 v 0.73), so filling the half-empty 'supersedes' field comes first. Watch, or a Try as the small side item, are both defensible.
   - The work **agrees**
6. Language model assistant for overrides: new topic, separate from the parked 'Language models as forecasters'; Watch, Fair evidence (one firm, 14 weeks). It added 4.7% against 4.1% for a rule dropping changes under 15%, a difference of 0.6 points (-1.3 to 2.5), not distinguishable from zero. It leads only where the note names a specific event (19% of overrides, 11.8% v 7.0%). A good small Q2 job is to back-test a size rule on the company's own override log since March 2024; the threshold must be set from own data. Hosted use would need masking and IT review.
   - The work **agrees**
7. Trends across papers: (a) judging by demand class and at the stocking quantile or service level changes the ranking given by average error; (b) pretrained parts help most where own history is short and fade as it builds (21% at 13 weeks to 2.8% at 156+ in Renneke; gone within a year in Vrijling), which makes Toledo and new items the places to look; (c) cheap, simple baselines take most of the gain once included (LightGBM, size rule, TSB).
   - The work **agrees**
8. Log gains P-023 to P-027 with topic, type, evidence and status filled in by the Key tab. Radar has updated statuses, paper IDs and 'what would move it', new rows for the new topics, 'Last reviewed' set to the winter scan date for all topics, and no more than two topics at Try.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
