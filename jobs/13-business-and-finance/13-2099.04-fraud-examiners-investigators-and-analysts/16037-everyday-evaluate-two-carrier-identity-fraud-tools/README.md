# Evaluate two carrier identity fraud tools

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Fraud Examiners, Investigators and Analysts](../README.md) › everyday assignment for O\*NET task 16037

> **O\*NET task:** Research or evaluate new technologies for use in fraud detection systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare two vendors' fraud-scoring tools on a freight broker's past loads and recommend which to buy, at what cut-off, with costs and rollout. |
|:---|:---|
| Employer (invented) | Willoughby Freight Partners (freight brokerage), Norfolk, VA |
| To hand over | Word evaluation report and supporting Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 20) |
| Left for a person after the AI | **45 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 42 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#carrier-risk** · Friday, September 18, 2026
>
> **Sara Nguyen** 2:14 PM  
> hey Lucas, happy Friday. the carrier identity tool thing is yours if you're up for it. both vendors' back-test results are in, quotes too, and Malia's put everything in the folder
>
> **Sara Nguyen** 2:15 PM  
> what I need is the evaluation write-up for Lawrence, Latoya and Terry. we meet Thursday the 24th and they'll decide off it. which one do we buy, if either, and what cut-off do we run it at? Word doc, 4 pages or so, plus the Excel workbook with the numbers behind it so Terry can poke at it
>
> **Malia Medina** 2:19 PM  
> test plan has how we agreed to count things and the pass marks. loads file has the outcomes and a field notes tab. Doug's email about the Pellam scores is in there too
>
> **Latoya Goldberg** 2:26 PM  
> my one ask: show me who gets held that shouldn't. small and new carriers are a lot of our capacity and I don't want to run them off
>
> **Sara Nguyen** 2:28 PM  
> yep. also say what each one catches and what it misses by type of fraud. Lawrence will go straight to the money so year one and three-year cost, and what we'd get back
>
> **Sara Nguyen** 2:29 PM  
> if you think it's a yes, put in how you'd roll it out. if it's a no say so, I'm not married to either of them
>
> **Sara Nguyen** 2:30 PM  
> Weds noon is fine so I can read it before it goes out. thx!!
>
> 📎 backtest_plan_v2.docx, backtest_loads_H1_2026.xlsx, dockmark_results.csv, pellam_results.csv, Pellam_results_email_2026-08-06.eml, requirements_and_vendor_answers.xlsx, dockmark_quote_Q-20418.pdf, pellam_quote_PC-2026-0873.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Pellam\_results\_email\_2026-08-06.eml](inputs/Pellam_results_email_2026-08-06.eml) · email, 2 KB
- [backtest\_loads\_H1\_2026.xlsx](inputs/backtest_loads_H1_2026.xlsx) · Excel workbook, 163 KB
- [backtest\_plan\_v2.docx](inputs/backtest_plan_v2.docx) · Word document, 38 KB
- [dockmark\_quote\_Q-20418.pdf](inputs/dockmark_quote_Q-20418.pdf) · PDF, 3 KB
- [dockmark\_results.csv](inputs/dockmark_results.csv) · CSV table, 153 KB
- [pellam\_quote\_PC-2026-0873.pdf](inputs/pellam_quote_PC-2026-0873.pdf) · PDF, 3 KB
- [pellam\_results.csv](inputs/pellam_results.csv) · CSV table, 102 KB
- [requirements\_and\_vendor\_answers.xlsx](inputs/requirements_and_vendor_answers.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [carrier\_tool\_backtest\_workbook.xlsx](output/carrier_tool_backtest_workbook.xlsx) · Excel workbook, 461 KB
- [carrier\_tool\_evaluation.docx](output/carrier_tool_evaluation.docx) · Word document, 156 KB

carrier\_tool\_evaluation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="carrier_tool_evaluation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="carrier_tool_evaluation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sara, the write-up (4 pages) and the workbook are ready. My recommendation is to buy Dockmark and hold loads at 71 and up. I would not buy Pellam.
>
> | | Dockmark at 71 | Pellam at 700 |
> |---|---|---|
> | New catches, of the 42 frauds the checklist missed (need 21) | 25 | 14 |
> | New holds a business day (limit 12) | 10.7 | 11.2 |
> | Meets every Must | Yes | No, carrier disputes take 7 business days and we require 2 |
> | Cost, year one / three years | \$56,697 / \$158,952 | \$46,008 / \$135,933 |
> | Net, year one / three years | \$213,208 / \$650,763 | \$18,422 / \$57,355 |
>
> With the gradual start I propose, Dockmark's year one is closer to \$200,000.
>
> **Read these before it goes out:**
> - **Dockmark's own cut-off misses our mark.** At 75 it makes 19 new catches. Only 70 through 73 pass.
> - **Pellam's file looks better than it should.** As sent, it shows 28 catches at 700. Half of those go away once you take off customer reports filed after we tendered, as the test plan says to.
> - **Ask Dockmark one question before signing.** Five of its 25 catches cite a bank change. On one of those loads, our own notes say the change came the day after tender. If all five had to come out, it would have 20 catches, one short of the mark, though it would still pay for itself. Asking Dockmark this week could settle it before Thursday.
> - **Latoya won't love the new-carrier number.** Nearly a third of good loads from carriers under a year old would be held, up from 9% today. However, 92% of all the wrong holds are on carriers who have already run for us. A higher cut-off for those repeat carriers looks promising, but Dockmark hasn't said it can do that.
> - **Dockmark is weak on double brokering.** It misses 11 of the 19 the checklist let through.
>
> **My assumptions:**
> - The rollout dates and owners are my proposals, and nobody has agreed to them yet.
> - The dates assume Dockmark can set up the BrokerDeck connector in three weeks, because its quote gives no lead time.
> - Costs leave out tax, Terry's IT time and any extra checks when bank details change.
>
> Terry can change the yellow cells on the Inputs tab and the results update. The prose on the tabs and the Word doc won't change with them.
>
> Files are in output/:
> - carrier_tool_evaluation.docx
> - carrier_tool_backtest_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 3 |
| Without it | 12 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question asked, and its numbers follow the agreed test rules and match the workbook. The known faults are small wording points; none changes which tool to buy, the cut-off, the cost or the rollout.
- **Nothing** (the middle answer). It answers which tool to buy, at what cut-off, the cost, who gets wrongly held and how to roll it out. The figures hold up. The confirmed slips are side remarks that would not change Thursday's decision.
- **Nothing**. The recommendation, cut-off, costs and catch counts hold up against the source files, and every question asked is answered. The remaining slips are in wording or side examples and would not change the decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Rewrite the memo's paragraph and heading on carrier C47732 to say Pellam would have held three of its seven earlier loads without the complaint, so the complaint only adds to the problem.
- **12 minutes** (counts). Rewrite the memo's paragraph on carrier C47732 to say Pellam would also have held three of its seven loads before the complaint, and soften the "one complaint" claim and matching workbook heading.
- **15 minutes**. Rewrite the Pellam paragraph on carrier C47732 to say three of its seven earlier loads would be held without any complaint, and soften the one-complaint claim and heading.

**Confirmed mistakes**

Mistakes that matter:

1. The memo uses one small carrier to show that a single complaint gets good loads held by Pellam. It omits that Pellam would have held three of that carrier's seven earlier loads with no complaint counted, so the complaint is not the only cause. *(reasoning or advice)*

Slips that would do no harm:

1. The memo names slow dispute handling as Pellam's only failed must-have. Pellam also lacks the required login and location checks. The workbook marks this "Partly" met but leaves it out of the failure count. Pellam is rejected either way. *(missing)*
2. The memo closes by calling the existing checklist the main defense against double brokering. The test data does not support that: the checklist held 8 of 27 such frauds, while Dockmark flags 13 at the recommended setting. *(reasoning or advice)*
3. The memo and workbook say 43 customer reports were filed after the loads were tendered. In fact 43 loads were affected, by 33 separate reports. The corrected scores and results are still right. *(fact or figure)*

The verdict: The advice to buy Dockmark and hold loads scoring 71 or higher is sound, and the catches, holds and costs all check out. The main flaw is a one-sided example about Pellam and small carriers; the other slips do not change the decision.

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
| What it does best | It strips out customer reports Pellam could not have had in time, then names one tool and one cut-off backed by a live workbook. | It strips out Pellam's after-the-fact reports, finds the cut-off that meets every agreed mark, and backs it with a live, testable workbook. | It strips late-filed reports from Pellam's scores, tests every cut-off, and gives a clear buy decision backed by a live workbook. |
| What holds it back | The single-carrier example blames one complaint for Pellam's holds and omits that Pellam would have held some of that carrier's earlier loads anyway. | The single-carrier example against Pellam leaves out that some of that carrier's earlier loads would have been held with no complaint. | The single-carrier example against Pellam leaves out that three earlier loads would have been held without any complaint, so it overstates the point. |
| Why this grade | It answers every question asked in four pages, with correct core numbers, a clear decision, honest risks and a dated rollout. The confirmed mistakes sit in side points and do not change which tool to buy or the cut-off. | It gives a clear, correct buy decision, cut-off, costs and rollout in four pages, and spots a timing doubt in the winner's own data. The errors sit in side remarks and change no decision. | It answers every question asked, in four pages, with the right purchase, cut-off and costs. It also spots a doubtful bank-change flag most would miss. The confirmed errors are side points that leave the decision unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recounted the main catch, hold and loss figures from the source files and they match. It gives a clear purchase, cut-off and rollout, and openly flags the bank-change doubt. The remaining slips would not change Thursday's decision.
- **Nothing** (the middle answer). I recounted catches, holds and returns from the source files, and they match. The recommendation is clear, and its main doubt, bank-change timing, must be settled before signing. The remaining slips would not change Thursday's decision.
- **Nothing**. The catch counts, hold counts and prices I re-ran match the source files, and every question asked is answered. The main doubt, bank-change timing, is flagged as a condition before signing. The remaining slips would not change the decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **42 minutes**
  - State that 73 drops to 20 catches and fails without the disputed load, and make 72 (still 22) the fallback in the report, rollout plan, workbook and cover message. (30 minutes)
  - Say Pellam would have held three of this carrier's seven earlier loads without the complaint, soften the claim about the complaint's effect, and add the same note in the workbook. (12 minutes)
- **45 minutes** (counts)
  - Say that 73 drops to 20 catches without the doubtful load, then make 72 the fallback (22 without it) or keep 73 with that warning, across report, rollout, workbook and message. (30 minutes)
  - State that Pellam would already have held three of the carrier's seven earlier loads, against three of four afterwards, and soften the one-complaint claim in the report and workbook note. (15 minutes)
- **50 minutes**
  - State that 73 drops to 20 catches and fails without load WF26-106002, then make 72 (22 without it) the fallback or caveat 73, in report text, table, rollout, workbook and message. (35 minutes)
  - Add that Pellam would have held three of C47732's seven earlier loads with no complaint counted, and soften the one-complaint claim in the report and workbook note, or choose a cleaner example. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan falls back to a cut-off of 73 if the desk is overloaded, calling it a pass with exactly 21 catches. One of those relies on a bank change our notes date after tender. Without it, 73 fails with 20, and the report never says so. *(reasoning or advice)*
2. Carrier C47732 is used to show that one complaint gets a good small carrier held by Pellam. The report omits that Pellam would have held three of its seven earlier loads with no complaint counted, so the example overstates the complaint's effect. *(reasoning or advice)*

Slips that would do no harm:

1. The report offers Dockmark's re-check after a bank change as a reason to buy, but never says each re-check is billed and left out of the \$56,697. Only the message and workbook say so. The likely cost is small, around \$3,100 a year. *(missing)*
2. The closing line calls the checklist the main defense against double brokering. On the test loads the checklist held 8 of 27 such frauds, while Dockmark at 71 flags 13, including 8 the checklist missed. *(reasoning or advice)*
3. The report and workbook say 43 customer reports were filed after tender. The 43 is the number of load scores affected; there are only 33 separate reports, because one can touch several loads. The catch and hold results do not change. *(fact or figure)*

The verdict: The recommendation to buy Dockmark and hold at 71 is sound, and the catch, hold and cost figures check out against the files. Its fallback cut-off is shakier than it admits, and its example of a carrier hurt by one complaint is misleading.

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
| What it does best | It strips out Pellam's after-the-fact customer reports, tests every cut-off against the agreed marks, and gives a clear, conditional buy decision. | It strips out customer reports filed after tender, showing Pellam's 28 catches are really 14, then gives a clear buy decision at a tested cut-off. | It strips out Pellam's after-the-fact customer reports, tests every cut-off, and gives a clear, well-supported decision to buy Dockmark and hold at 71. |
| What holds it back | The fallback cut-off of 73 is called a pass without saying it drops to 20 catches if the doubtful bank-change case is removed. | It offers 73 as a safe fallback without saying that one doubtful bank-change catch would drop it below the pass mark. | It offers 73 as a safe fallback without saying that one doubtful bank-change catch would drop it below the pass mark. |
| Why this grade | It answers which tool, what cut-off, who gets wrongly held, costs and rollout in four clear pages backed by a live workbook. The slips affect a fallback setting and one example, not the decision. | It answers every question asked in four readable pages, backed by a live workbook. It catches the trap in one vendor's data and discloses the main risk. The errors found affect a fallback and an example, not the decision. | The recommendation is right, the core figures hold up, and every question asked is answered in four readable pages with a live workbook. The flaws touch a fallback setting and one example, not the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the join of loads, Dockmark (last response) and Pellam (late-dated report points removed) from inputs: the 13 key columns I compared on the Loads tab match for all 1,909 loads.
- Recomputed new catches, new holds a day, wrong holds, new-carrier rate and year-one net for Dockmark 65 to 81 and Pellam 600 to 755. Every row in Tables 1 and 2 matches, and only Dockmark 70 to 73 passes marks 2, 3 and 5.
- Recomputed Pellam as sent: 28 new catches at 700, falling to 14 after the date correction. 655 is the highest cut-off that gives 21. All as stated.
- Rebuilt both quotes with tiers, add-ons and annual rises: \$56,697 / \$158,952 and \$46,008 / \$135,933 match.
- Recounted Table 3 by fraud type, including net loss missed and both tools together (33 catches, 21.2 holds a day): matches.
- Recounted Table 4 by authority age and fleet size, the 92% repeat-carrier share and the 71/75 split: matches.
- Checked mark 4: Dockmark 99.6% scored and 97.9% within 5 seconds, Pellam 96.6% and 100%: matches.
- Checked the bank-change condition: five of the 25 catches carry D-REMIT, and striking them leaves 20 catches and about \$171,000. The WF26-106002 note is quoted correctly.
- Checked the What if cases, break-even, sampling range, ramp-up figure and open-load case: all agree with the report.
- Compared the Requirements tab with the vendor answers: the Musts are read correctly, and Pellam fails R13.
- Changed the cut-offs and response limit on Inputs and recalculated: Summary, Fraud types, What if and the other linked tabs updated without errors.
- Viewed all four report pages and the Cut-offs page: nothing is cut off or overlapping, and Figure 1 matches the data.
- Traced carrier C47732's 11 loads: the four loads after the report are as stated, but three earlier loads score over 700 without the report.
- Counted distinct late-dated Pellam reports: 33 reports across 43 loads.

Inspector 2:

- Rebuilt the back-test from the raw files (last response kept, clean loads x12, open loads out, late Pellam points off): new catches, holds per day, wrong holds and net for every cut-off in Table 2 match
- Vendor costs from both quotes: \$56,697 / \$158,952 and \$46,008 / \$135,933 match, including renewal rises and paid add-ons
- Fraud-type table (counts and net loss, both tools) matches; both tools together = 33 catches at 21.2 holds a day, matches
- False-alarm table by authority age and fleet size matches; 92% repeat-carrier share, 9 vs 112 holds per fraud and the 71/75 split all match
- Mark 4: 99.6% / 96.6% scored and 97.9% / 100% within 5 seconds match
- Sensitivity figures (\$171k, \$46k, 33% break-even, -\$12k, 8.9 to 12.5 holds, \$200k ramp) all reproduce
- Open loads: 27 of 49 for Dockmark and 15 of 49 for Pellam, so the statement holds
- Workbook: scores and losses on the Loads tab match the inputs; changed cut-offs to 73 / 650 and recalculated, Summary updated correctly with no errors
- Requirements tab checked against the vendor answers: readings are reasonable, and R13 is Pellam's clear Must failure
- Struck WF26-106002 alone from each passing cut-off: 70 = 24, 71 = 24, 72 = 22, 73 = 20 (fails)
- Checked all 11 C47732 loads with report points removed: 3 of the 7 loads before the report still score 700 or more
- Looked at all page images of the Word doc and at workbook pages 1 to 12: readable, no overlaps, figure agrees with the tables

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: buy Dockmark Verify and run it at a cut-off of about 70 to 72, not its suggested 75. Only cut-offs 70 to 73 meet the catch, hold and payback marks together. At 75 it makes 19 new catches of 42 (45%), under the half required; at 69 it makes 12.2 new holds a day, over 12.
   - The work **agrees**
2. Dockmark at 70: catches 40 of 64 frauds, 25 of the 42 the checklist missed (60%), with 11.35 new holds per business day and a 6.8% false alarm rate. At 71: 39 of 64, 25 of 42, 10.7 holds a day, 6.4%. Clean loads are weighted by 12.
   - The work **agrees**
3. Pellam after removing customer-report points dated after the tender date (43 loads, 21 of them fraud): at its suggested 650 it makes 21 new catches of 42 (down from 34 on raw scores) with 16.5 new holds a day, over the limit. At 700 it makes 14 new catches with 11.2 holds a day. No Pellam cut-off meets both marks.
   - The work **agrees**
4. Pellam also misses a Must: R13, disputes reviewed within 2 business days, is answered with 7 business days. Its Private Data option is needed to meet R16. Dockmark meets all Musts with the single sign-on add-on priced in.
   - The work **agrees**
5. Cost at 44,210 checks a year: Dockmark year one \$56,697 and three years about \$158,952 (4% rises); Pellam with Private Data year one \$46,008 and three years about \$135,933 (3% rises).
   - The work **agrees**
6. Year one return after desk time, re-cover cost and price: Dockmark at 70 avoids about \$335,115 of loss and nets about \$209,000 (about \$213,000 at 71). Pellam nets about \$51,500 at 650 and \$18,400 at 700.
   - The work **agrees**
7. New catches by type, Dockmark at 70 against Pellam at 650: fictitious pickup 7 and 4 of 9, double brokering 8 and 12 of 19, payment redirect 6 and 2 of 7, fuel advance 4 and 2 of 5, hostage load 0 and 1 of 2. Dockmark is weaker on double brokering.
   - The work **differs, and the work is right**: Dockmark counts match; Pellam is shown by type at 700, not 650, and those counts recalculate correctly.
8. False alarms, Dockmark at 70: 27.3% for authority under 365 days against 4.8% for older; 9.8% for 1 to 5 trucks against 3.8% for 6 or more. Both tools pass the score-rate and speed mark: no score 0.4% Dockmark and 3.4% to 3.6% Pellam; 95th percentile response about 3.6 to 3.8 seconds and 1.2 seconds.
   - The work **differs, and the work is right**: Shown at 71, not 70, mainly as added holds; figures recalculate correctly. Service marks match.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
