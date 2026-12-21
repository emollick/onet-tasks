# Write the blood drive gift card report

[All jobs](../../../README.md) › [Science](../../README.md) › [Economists](../README.md) › everyday assignment for O\*NET task 20053

> **O\*NET task:** Conduct research on economic issues, and disseminate research findings through technical reports or scientific articles in journals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The study in this assignment and its results are invented. They are not evidence of anything.

| What was asked | Estimate what a gift card experiment at 240 blood drive hosts did to donations and cost, and write the full technical report with its replication script. |
|:---|:---|
| Employer (invented) | Wekiva Research Institute, Orlando, FL |
| To hand over | Technical report (Word) and replication script |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 38) |
| Left for a person after the AI | **65 minutes**, so 97.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 55 minutes, 65 minutes, 80 minutes) |
| Judges from other companies say | Gemini 4 Hydrogen: nothing; Gemini 4 Neon: nothing; Muse Ember: nothing; DeepSeek V4.1 Flash: 60 minutes; GPT-6.1 Terra: 80 minutes |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hi Emma,
>
> Thank you for taking the blood drive study off my hands! I move over to the childcare survey on Monday, so here is everything in one go.
>
> What's left is the writing. The gift card experiment with Cypress Regional Blood Center finished on September 30 and Alejandra locked the data last month. Kwame and I promised Deborah a full technical report for the Institute's series, and it hasn't been started. Could you run the estimates and write the whole thing, ready to go to her for review by Friday, December 18?
>
> Two things to hand over:
>
> - the report, as a Word file
> - the replication script that goes with it (R, Stata or Python, whichever you like)
>
> In the folder:
>
> - the analysis plan Kwame and I filed in January. Please stick to it, it settles most of the choices
> - hosts, drives and nearby sessions, three CSVs
> - Alejandra's workbook with the codebook, field log and costs
> - my background and reading notes. Borrow anything you like from there. The references are complete, so no need to go hunting for more
> - Deborah's guide for authors (length, tables, end matter and so on)
>
> Report number is WRI-TR-2026-19, dated December 2026. Authors in this order: Kwame Crabtree, Adaeze Delgado, Emma Rose.
>
> Oh, and readers! Other economists, yes, but Jose Carpenter and his donor programs people at Cypress will read it closely too. He'll want to know what an extra unit really costs once you count donors who'd have given down the road anyway, and how that sits next to the price of buying one in. Do give that its own section. Just keep to what we found. Whether they carry on with cards is their call.
>
> Kwame has seen none of the results, so no one is expecting a particular answer.
>
> Good luck, and thank you again!
>
> Adaeze

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WRI\_technical\_report\_guide\_v6.pdf](inputs/WRI_technical_report_guide_v6.pdf) · PDF, 4 KB · marked "simulated" for this repository
- [analysis\_plan\_WRI-PAP-2026-003.docx](inputs/analysis_plan_WRI-PAP-2026-003.docx) · Word document, 39 KB
- [background\_and\_reading\_notes.docx](inputs/background_and_reading_notes.docx) · Word document, 39 KB
- [codebook\_fieldlog\_costs.xlsx](inputs/codebook_fieldlog_costs.xlsx) · Excel workbook, 10 KB
- [drives.csv](inputs/drives.csv) · CSV table, 40 KB
- [hosts.csv](inputs/hosts.csv) · CSV table, 12 KB
- [nearby\_sessions.csv](inputs/nearby_sessions.csv) · CSV table, 519 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WRI-TR-2026-19.docx](output/WRI-TR-2026-19.docx) · Word document, 233 KB · marked "simulated" for this repository
- [WRI-TR-2026-19\_replication.py](output/WRI-TR-2026-19_replication.py) · Python code, 33 KB

WRI-TR-2026-19.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WRI-TR-2026-19.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WRI-TR-2026-19.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Adaeze,
>
> The report and the replication script are done. The report is within Deborah's limits: 148-word abstract, about 4,370 words of main text, five tables, two figures and a three-table appendix. Kwame hasn't seen any results yet, so he should read it before it goes to her.
>
> **What we found (per drive, against control)**
>
> | | \$10 card | \$20 card |
> |---|---|---|
> | Units at the drive | +2.8 | +4.7 |
> | Units at nearby Cypress sessions | −0.5 (not significant) | −2.7 |
> | Net units (95% interval) | +2.3 (0.3 to 4.2) | +2.0 (−0.1 to 4.0) |
> | Cost per net extra unit, including \$109 to collect it | \$276 | \$505 |
>
> - **The larger card:** it brought more people to the drive, but nearby sessions lost about as many units as it added over the \$10 card. There was no sign of more deferrals with either card.
> - **Against buying in at \$285:** Jose's question has its own section (6).
>   - **\$10 card:** it can't be told apart from the purchase price; its interval runs from \$198 to \$969. Its point estimate also rises to \$552 if "nearby" means ten miles.
>   - **\$20 card:** its estimate is above \$285 under every distance we tried, but the ratio's interval is too unstable to use, and the report says so.
>
> **Please look at these before it goes out**
>
> 1. **Beds.** Card drives were staffed with more donor beds (+0.26 with the \$10 card, +0.55 with the \$20 card), though Cypress finance treats crew as fixed. If extra beds cost money, our costs are too low. Could you or Kwame ask Jose?
> 2. **Cards never sent.** When crews ran out at five drives, up to 106 donors were told a card would be mailed, and none were. The report states this. Cypress, and perhaps the IRB, may want to know before they read it there.
> 3. **Additions to the plan.** Every planned estimate is reported unchanged. I added a few things, mainly the \$109 so the comparison with \$285 is fair, and the bed comparison. All are listed under departures from the plan.
> 4. **What "nearby" misses.** The data don't show losses at other study hosts' drives, at other blood suppliers, or from donors who would have given more than two weeks later. True net costs could be higher.
> 5. **Affiliation.** I assumed all three of us are in the Labor and Health Economics Group. Please correct that if not.
>
> The script runs from the supplied files in seconds and contains no host codes.
>
> Files are in output/:
> - WRI-TR-2026-19.docx
> - WRI-TR-2026-19_replication.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 65 minutes | 2 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script runs and reproduces every table in the report. It follows the filed plan and the Institute's format rules, gives costs their own clear section, states uncertainty honestly and leaves the decision on cards to Cypress.
- **Nothing** (counts). The script runs on the supplied files and reproduces the report's tables. The report follows the filed plan and the series guide, explains the true cost per unit clearly, states its limits honestly and gives no advice.
- **Nothing**. The script runs cleanly and my own check matched the main figures. The report follows the filed plan and author guide, gives cost its own clear section, and states its limits without advising Cypress.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report follows the filed plan, its script reruns and reproduces the published tables, and it explains clearly what an extra unit really costs beside the purchase price. It is candid about uncertainty and gives no advice; no real mistake was found.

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
| What it does best | It adds the \$109 collection cost before comparing card units with the \$285 purchase price, and explains displacement and uncertain intervals plainly. | It turns the trial results into a fair, plainly explained cost per net extra unit, set beside the purchase price with the uncertainty stated honestly. | The cost section adds collection cost before comparing with the \$285 purchase price, nets out nearby losses, and is honest about unusable intervals. |
| What holds it back | The cost section is dense for donor program managers, with many intervals, alternative definitions and a long Table 5 to work through. | The cost section is dense, with many intervals and alternative figures that a donor programs manager must work through, and the text sits at the length limit. | The cost section is dense with figures and intervals, so the blood center's managers must work to pull out the main comparison. |
| Why this grade | The script runs and reproduces the tables I checked, the filed plan and house guide are followed, and the cost section answers the partner's question fairly, without advice. Few professionals would be this careful about limits. | The report follows the filed plan, and its script runs and reproduces the tables I checked. It adds collection cost before comparing with the \$285 price, flags unreliable intervals, discloses additions and avoids telling Cypress what to do. | It follows the filed plan and the house guide, and its script ran and reproduced the main tables I checked. It explains true cost per extra unit clearly, flags uncertainty and staffing differences, and avoids telling the partner what to do. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The report follows the filed plan, its script reruns and matches the cost tables I compared, and Jose's question is answered clearly. The wide uncertainty and alternative distances are already shown, so the remaining gaps would not change anyone's decision.
- **Nothing** (the middle answer). The report follows the filed plan, its script reproduces the main tables, and it meets the series rules. The cost range uses the planned method, the appendix shows the wider one, and the faults change no finding.
- **Nothing**. The figures I checked reproduce from the supplied data, and the report follows the filed plan and the editor's guide. The faults concern emphasis: the appendix shows the alternative results, and no finding changes. It can go to review.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **55 minutes**
  - Say in the abstract, introduction, results, conclusion and message that the near-tie holds only for the five-mile definition, and give the three- and ten-mile results from the appendix. (25 minutes)
  - Give about \$1,324 as the top of the \$10 card's range, or warn beside \$969 that it is too low, in the cost section, table, chart, script and message. (30 minutes)
- **65 minutes** (counts)
  - Wherever the report and message call the net gains similar, add that this depends on the distance used, citing the three- and ten-mile results, and trim the abstract to fit. (30 minutes)
  - Give the roughly \$1,324 upper limit, with the reason, beside or instead of \$969 in the cost section, Table 5, Figure 2, script and message, checking related ranges. (35 minutes)
- **80 minutes**
  - Say in the abstract, introduction, results, conclusion and message that the equal gains hold only for the five-mile definition, giving the three- and ten-mile gains and costs. (35 minutes)
  - Count no-gain simulations as unlimited cost, giving about \$202 to \$1,324, and update the script, cost table, chart, text and message, explaining the change from the plan's method. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report concludes the two cards' net gains were about the same. It never says this depends on how "nearby" is defined: at three and ten miles the \$20 card gains about one unit more, and at ten miles it is cheaper per unit. *(reasoning or advice)*
2. The \$10 card's cost range is given as \$198 to \$969 per net unit. The top is too low because simulated cases with no gain were counted as cheap. The report's own appendix implies about \$1,324, but the main text and message never warn of this. *(reasoning or advice)*

Slips that would do no harm:

1. The message says every addition to the filed plan is listed. The list leaves out the tests comparing larger with smaller hosts and the after-the-fact calculation of what net gain could be detected. No finding changes. *(missing)*

The verdict: A complete, careful report whose numbers all reproduce and which answers the cost question clearly. Two cautions are missing from the main text: the \$10 card's cost could run higher than stated, and the cards' similar net gains depend on how \"nearby\" is defined.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It explains what an extra unit really costs after nearby losses, adds collection cost for a fair comparison with \$285, and follows the filed plan. | It follows the filed plan exactly and explains, step by step for non-economists, what a net extra unit costs beside the \$285 purchase price. | It walks donor-program readers step by step from card cost to net cost per unit, adding the \$109 collection cost for a fair comparison with \$285. |
| What holds it back | The main text gives the \$10 card's upper cost as \$969 without warning it is understated, and says net gains match without noting this depends on distance. | The conclusion that both cards gain about the same omits that this changes with distance, and the \$10 card's upper cost limit is understated. | It says both cards gained about the same net units without warning that this changes with distance, and understates the top of the \$10 card's cost range. |
| Why this grade | The report is complete, within the series limits, and its script reproduces the main tables I checked. It flags extra beds and unsent cards. The two overstated points need a sentence each; the appendix already holds the figures. | The report is complete, within the publisher's limits, and its script reproduces the tables I checked. It catches unsent cards and extra beds that many would miss. Two under-explained uncertainties need a few added sentences, not a redo. | The report follows the filed plan and the series guide, its script runs cleanly, and it answers the partner's cost question honestly. Two under-flagged uncertainties need a sentence each, but the main findings stand. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The report treats overlap between drives' neighborhoods only as a standard-error problem, plus a remark about scaling up. It misses that overlap biases the displacement estimate itself. A nearby session that loses donors to a \$20 drive is also counted in the nearby units of control and \$10 drives close to it. That lowers the comparison group too and understates the loss. The script calculates the share of sessions near drives from different arms, but the report never mentions it. The text should say that the nearby loss is probably understated, and the \$20 net cost with it.
  - Dropped: The regression reproduces (-3.07), but randomization exposes all arms' neighborhoods alike, so the shift is chance imbalance within noise. Overlap is disclosed; the extra model was never requested.
- The \$20 net ratio is called uninformative because 3 percent of draws show no gain, against a cut-off of 2.5 percent. The true share sits almost on the cut-off, so the label depends on the random seed. The report presents it as a settled property of the data and does not say how close it is.
  - Dropped: The share does vary by seed, but 10,000 draws give 2.8%, still over the cut-off. The report prints both the 3% and the 2.5% rule.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own version of the plan's regressions from the raw CSVs before opening the report. Units (2.79, 4.70), donors presenting, deferral rate, first-time donors and nearby units, with their SEs, CIs and p-values, all match Tables 2 and 3.
- Recomputed program cost per drive (\$389, \$796), gross ratios (\$140, \$169, \$213), net ratios (\$167, \$396) and the all-in figures (\$276, \$505 after adding \$109). All match Table 5.
- Ran my own host bootstrap with six other seeds. The net and cost intervals agree with the report within simulation noise, and the share of draws with no net gain for the \$20 card was 2.1 to 3.6%, against 3.0% reported.
- Recomputed the median split, no-baseline, delivered-as-assigned (662 drives, including the later no-card drive of the same host), Poisson, 3-mile, 10-mile and 14-day checks. All match Tables 4 and A2.
- Ran the submitted script on the supplied inputs. It finished without error, all eight output tables match the Word tables cell for cell, and both figures are byte-identical to those in the report.
- Checked the numbers quoted in the prose and the message (12 and 8 cards per unit, \$334/\$73 split, 106 donors, 109 drives with no nearby session, 15 cancellations, \$11/\$27 per \$100 bed, 57%/16% displaced) against the script output. All are correct.
- Checked sample flow, the field log, withdrawn hosts, arm consistency, the units identity and nearby duplicates. No problems found.
- Ran a session-level regression to see whether sessions shared between drives distort the displacement result. It gave the same picture: a clear loss for the \$20 card and little or none for the \$10 card.
- Checked the authors' guide: abstract 148 words, main text about 4,380 words, 5 tables and 2 figures, US Letter with 1-inch margins, page numbers, end matter, keywords and JEL codes. All within limits.
- Checked the literature summaries, references and partner facts against the reading notes. They are accurate, and every listed reference is cited.
- Viewed all 16 pages and both figures. Nothing overlaps or is unreadable, and the figures match the text.

Inspector 2:

- Rebuilt the analysis independently from the CSVs (670 held drives, 235 hosts): effects on units, presenting, deferral, first-time donors and nearby units, with SEs and p-values, all match Tables 2, 3, 4, A2 and A3
- Recomputed program cost per drive (\$389 and \$796), gross (\$140 and \$169), net (\$167 and \$396) and all-in (\$276 and \$505) costs: all match
- Ran the replication script on the supplied files: it finishes cleanly and every table matches the Word report; the script contains no host or drive codes
- Checked the sample flow, field log (8 drives not as assigned, 106 cards owed), cancellations and the 15 withdrawn-host drives: correct
- Re-ran the 1,000-draw bootstrap with seven other seeds plus one 10,000-draw run: the net effect intervals are stable; the upper limit of the \$10 net cost ratio and the \$20 'uninformative' label are not
- Tested nearby-session overlap: 63% of sessions are near more than one study drive and 54% are near drives from different arms; controlling for other card drives moves the \$20 nearby loss from -2.69 to about -3.07
- Checked against the author guide: abstract 148 words, main text about 4,380 words, 5 tables, 2 figures, US Letter, 1-inch margins, end matter present: passes
- Checked references, partner facts, rule citation, IRB and DUA numbers against the notes: correct, and every reference is cited
- Viewed all 14 page images: tables and figures are legible and match the text

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. The report and replication script meet all requirements of the brief, analysis plan, and style guide. All tables, figures, and numbers in the text reproduce cleanly from the raw data with no material errors.
- **Gemini 4 Neon (Google): nothing**. The report and replication script follow the filed study plan and style guide, match the underlying data with zero discrepancies, clearly explain net unit costs for both economists and blood-center managers, and are ready for editorial review.
- **Muse Ember (Meta): nothing**. Report and replication meet the brief, plan and series guide; all numbers reproduce, costs and limits are reported cautiously without a recommendation, so it can go to Deborah as it stands.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 60 minutes**. The report is polished and the code reproduces every table, but the two-card headline understates distance sensitivity, the \$10 cost ceiling is too low, and the plan-departures list is incomplete; all are small fixes.
  - Qualify the "about the same" net-gain claim throughout: at 3 and 10 miles the \$20 card gains about a unit more and costs less per unit at 10 miles. (20 minutes)
  - Correct the \$10 card's net cost ceiling in Table 5, Figure 2, text and message to about \$1,324, not \$969; treat similar cases with no simulated gain the same way. (30 minutes)
  - Add the two missing after-the-fact analyses (larger-vs-smaller host tests; detectable net gain) to the departures list and fix the message's "all listed" claim. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 80 minutes**. The main findings are usable, but the sensitivity and cost uncertainty affect the comparison the partner requested. The claimed complete list of additions to the filed plan also needs correction.
  - Qualify the card comparison throughout: net gains and relative costs change with the distance used, and the alternative estimates are uncertain. (25 minutes)
  - Warn that no-gain simulations understate the \$10 card’s cost interval; show the alternative and align the report, figure, script and message. (45 minutes)
  - Add the unplanned host-size tests and detectable-net-gain calculation to the report’s departures list, and correct the message. (10 minutes)

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): 25 minutes**. The report is complete and its main estimates check out, but Table 5's step column does not reconcile and one sentence overstates the deferral interval; both are small, local corrections.
  - Table 5's step column: add the \$334 extra-\$10 charge on 33.4 shared cards and price the 3.5 extra cards at \$20.95 so it reaches \$407; update the script. (20 minutes)
  - In Section 5.1, change the \$10 deferral interval bound from 'about 0.2' to 0.25 percentage points, the actual upper limit. (5 minutes)
  - It found one mistake that matters.
- **GPT-6.1 Terra (OpenAI): 35 minutes**. The key cost uncertainty is understated in the main presentation, and the balance description incorrectly treats measures based on realized 2026 sessions as pre-study characteristics.
  - Explain in the main cost discussion and figure and table notes how negative draws lower the \$10 interval’s upper bound, and give the alternative bound. (20 minutes)
  - Distinguish the realized nearby-session measures from pre-study host characteristics in the balance discussion, table title and notes. (15 minutes)
  - It found 2 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Kimi K3.1 Pro (Moonshot AI), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Kimi K3.1 Pro |
|---:|:---|:---|:---|:---|:---|
| 1 | DeepSeek V4.1 Flash | The column's own inputs do not produce its total: 3.5 cards x \$10.00 per card + \$0.21 promotion = \$35, but 'Program cost per drive' is given as \$407. The other two columns do reconcile (33.4 x \$10.95 + \$23.79 = \$389; 36.9 x \$20.95 + \$24.00 = \$796). | no | **not confirmed**: The column shows differences between the two cards, and \$407 is correct. Section 6.1 splits it into about \$334 and \$73. A presentation preference, not an error. | **not confirmed**: Step cells are differences, not factors to multiply; \$796.06−\$389.16=\$406.90, and Section 6.1 gives the correct decomposition. |
| 2 | GPT-6.1 Terra | The report presents the \$10 net-cost interval as an ordinary informative 95% interval, although negative net-effect bootstrap draws have been sorted as negative costs. Those draws represent no additional unit, not a cheap unit, and shift the reported upper bound downward. The 2.5% cutoff does not prevent this distortion; the alternative cost ordering should be given prominence or the instability explicitly qualified. | yes | **confirmed**: Script sorts the 1.1% no-gain draws as cheapest. Table A1's corrected limit is \$1,215, not \$860; Section 6 and Figure 2 never say so. | **not confirmed**: The plan specifies percentile intervals; Section 4.2 and Table A1 explicitly disclose sign-flipped draws and provide the cited alternative bounds. |
| 3 | DeepSeek V4.1 Flash | The '\$27' data label is printed on top of the dashed \$285 purchase-price line, which runs through the middle of the '7' and makes the label hard to read; it also crowds the 'Unit bought in: \$285' caption above the bar. | no | **not confirmed**: Enlarging the embedded image shows a clear gap between the 7 and the dashed line. The label is tight but fully legible. | **confirmed**: The dashed \$285 line visibly crosses the \$27 label, reducing legibility; the script’s small-segment label placement causes it. |
| 4 | DeepSeek V4.1 Flash | The '\$27' data label above the \$10-card orange segment is centred at about \$267, and the dashed vertical '\$285' purchase-price line passes through its final digit, so the label is partially overlapped by the line. | no | **not confirmed**: Enlarged, the dashed line sits to the right of the 7 and does not cross it. No overlap. | **confirmed**: High-resolution inspection confirms the purchase-price line overlaps the final digit; this duplicates report 3. |
| 5 | GPT-6.1 Terra | Two of the five measures described as balance before the study are not pre-study measures. They describe the realized 2026 nearby-session set around held study drives; attaching those sessions’ 2025 averages does not make the selected set pre-randomization. They should not be used as evidence of baseline balance. | yes | **confirmed**: Nearby rows use 2026 sessions around held drives; 1,840 of 1,869 fall on or after February 2. Calling them 'before the study' is wrong. | **confirmed**: The nearby rows summarize realized sessions around held drives: 1,869 rows, all in 2026, so they are not pre-study measures. |
| 6 | DeepSeek V4.1 Flash | The 95 percent upper bound for the \$10 deferral effect is 0.25 percentage points, so rises between 0.2 and 0.25 are not ruled out; 'about 0.2' understates the bound. | no | **not confirmed**: The bound is 0.248, which rounds to 0.2 at the one decimal used; text says 'about' and Table 2 prints 0.25. | **not confirmed**: The unrounded upper bound is 0.2479 points, which reasonably rounds to “about 0.2”; Table 2 gives 0.25. |
| 7 | GPT-6.1 Terra | The report calls all five balance measures measures from before the study. The two nearby-session measures are not purely pre-study measures: they depend on which sessions actually occurred around each held study drive. They should be distinguished from the three historical host characteristics. | yes | **confirmed**: Same point as report 5: session counts and sums depend on which 2026 sessions took place, yet are labelled baseline measures. | **confirmed**: Both nearby measures use realized 2026 sessions; 1,840 session-drive records are dated on or after February 2, confirming the mislabeling. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sample: 240 hosts randomized, 80 per arm. 698 drives scheduled, 28 cancelled (control 8, \$10 arm 9, \$20 arm 11), 670 held at 235 hosts (control 227 drives/78 hosts, \$10 226/79, \$20 217/78). Five hosts held none (2, 1, 2). From drives.csv status and hosts.csv.
   - The work **agrees**
2. Primary result, units per drive, plan OLS with 2025 baseline, stratum and month effects, clustered by host: \$10 card +2.79 (SE 0.78, 95% CI 1.25 to 4.32, p=0.0004, Holm p=0.0004); \$20 card +4.70 (SE 0.83, CI 3.06 to 6.34, p&lt;0.001). Equality rejected, p=0.025. Control mean 26.6, so about 10% and 18%. Exact SEs shift slightly with the small-sample correction used.
   - The work **agrees**
3. Secondary outcomes: donors presenting +3.11 (SE 0.98) and +5.78 (1.02); first-time donors +0.78 (0.33) and +2.20 (0.33); deferral rate -0.8 points (p=0.13) and -0.2 points (p=0.69), so no sign of more ineligible donors. Control deferral rate 12.7%.
   - The work **agrees**
4. Displacement, nearby units within 5 miles and 7 days, zero where a drive has no sessions, controlling for the sum of 2025 site averages: \$10 -0.46 (SE 0.63, p=0.47); \$20 -2.69 (SE 0.64, p&lt;0.001); equality p=0.0003. About 57% of the \$20 gain is displaced.
   - The work **agrees**
5. Net effect: \$10 +2.33 units (bootstrap 95% CI about 0.4 to 4.4); \$20 +2.01 (about 0.0 to 4.2). The larger card brings no more net units than the smaller one, though both intervals are wide. Bootstrap limits vary slightly by seed.
   - The work **agrees**
6. Program cost per held drive: \$389.16 (\$10 arm) and \$796.06 (\$20 arm), from cards issued x (face value + \$0.95) + \$24 per drive with cards offered. Incentive cost per extra unit gross: \$140 and \$169; \$213 for the step from \$10 to \$20. Net: \$167 and \$396. The net step from \$10 to \$20 has no meaningful ratio because net units do not rise (-0.32), and the \$20 net interval is uninformative.
   - The work **agrees**
7. Against buying a unit at \$285: adding the \$109 variable cost gives full costs of about \$249 (\$10) and \$278 (\$20) gross, and \$276 (\$10) and \$505 (\$20) net. Equivalently, incentive cost is compared with \$285 - \$109 = \$176. Only the \$20 card on a net basis exceeds the purchase price at the point estimate; the \$10 margin is far inside its uncertainty.
   - The work **agrees**
8. Robustness: no baseline control +3.42 (1.31) and +5.90 (1.67); leaving out the 8 drives with delivery problems (5 short of cards, 2 with no cards at H-236, 1 control with cards in error) +2.83 (0.78) and +4.69 (0.84); Poisson coefficients 0.104 and 0.167 (about 11% and 18%); nearby at 3 miles -0.22 and -1.17, 10 miles -1.91 and -2.74, 14-day window +0.04 and -2.05. Median split at 26.65 units: smaller hosts +1.36 and +2.91, larger +3.83 and +5.97, interactions p=0.11 and 0.06, exploratory.
   - The work **differs, and the work is right**: Only the median split differs; the work fits each group separately, says so, and its figures reproduce. Other checks match.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
