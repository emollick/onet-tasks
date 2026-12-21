# Judge ten proposed tests for a taste study

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 21100

> **O\*NET task:** Determine whether statistical methods are appropriate, based on user needs or research questions of interest.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The AI had been told that there is no internet, but at the time nothing blocked it. It downloaded the statistics program R and a package for it.

| What was asked | Decide whether each of ten proposed statistical methods fits its study question, then complete the analysis schedule and rewrite the protocol's analysis section. |
|:---|:---|
| Employer (invented) | Islais Creek Sensory Research, San Francisco, CA |
| To hand over | Completed analysis schedule (Excel) and replacement protocol Section 7 (Word) |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **20 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 10 minutes |
| Mistakes that matter | **1** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lauren Delgado, Director of Claims and Regulatory Affairs, Two Rock Oat Company  
> **To:** Ngozi Harper, Statistician, Islais Creek Sensory Research <ngozi.harper@islaiscreeksensory.com>  
> **Cc:** Terrence Hill <terrence.hill@islaiscreeksensory.com>; Sergio Flores  
> **Date:** Tuesday, June 9, 2026, 8:12 AM  
> **Subject:** TRO-26-03: are these the right tests? Needed by Friday noon
>
> Ngozi,
>
> The barista oat milk protocol locks on June 16. Sergio has proposed a statistical method for each of our ten study questions. Before we lock, I need your determination on whether each method can answer the question we are asking.
>
> Please send me two files:
>
> 1. **The Analysis Schedule (.xlsx), columns K to N completed for all ten questions.** The determination is "Appropriate", "Appropriate with change" or "Not appropriate". Nothing in between. Give the reason in a sentence or two. Then give the method to be used and the decision rule, with the actual cutoff wherever it can be fixed before we field. Leave Sergio's columns as they are and mark it Rev C.
>
> 2. **A replacement Section 7 for the protocol (.docx), ready to paste in.** Your data group will run the analysis from it, so it must be complete for every question. Dennis Hunt, our outside counsel, will also read it, so please keep it readable.
>
> The questions, claim wording, products and sample sizes are final. If a method cannot answer its question at the contracted sample size, say so on that line. The April pilot data is attached so you can check your choices against real numbers. I don't need the pilot written up.
>
> If Sergio's method is right, say so and leave it alone. I don't want changes for the sake of preference. Where it's wrong, I want to know before a competitor's lawyer tells me.
>
> Attached: protocol Rev B, Analysis Schedule Rev B, ballots v3, pilot data.
>
> Lauren Delgado

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ICS-2614P\_pilot\_data\_April2026.xlsx](inputs/ICS-2614P_pilot_data_April2026.xlsx) · Excel workbook, 20 KB
- [ICS-2614\_Ballots\_v3.pdf](inputs/ICS-2614_Ballots_v3.pdf) · PDF, 7 KB
- [TRO-26-03\_Analysis\_Schedule\_RevB.xlsx](inputs/TRO-26-03_Analysis_Schedule_RevB.xlsx) · Excel workbook, 9 KB
- [TRO-26-03\_Protocol\_RevB.docx](inputs/TRO-26-03_Protocol_RevB.docx) · Word document, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TRO-26-03\_Analysis\_Schedule\_RevC.xlsx](output/TRO-26-03_Analysis_Schedule_RevC.xlsx) · Excel workbook, 12 KB
- [TRO-26-03\_Section\_7\_Replacement.docx](output/TRO-26-03_Section_7_Replacement.docx) · Word document, 46 KB

TRO-26-03\_Section\_7\_Replacement.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TRO-26-03_Section_7_Replacement.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TRO-26-03_Section_7_Replacement.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lauren,
>
> The Analysis Schedule Rev C and the replacement Section 7 are finished. Four of Sergio's methods are right and stay as they are: Q3, Q4, Q9 and Q10. The other six are not appropriate. None fell in the middle category, because each of the six could give a wrong answer if run as written.
>
> **Claims and the ship decision**
> - **Claim 1 (Q1): wrong test.** It treats one group of 240 as two separate groups. With no real preference, it would still name a winner 10% to 18% of the time, not 5%. The replacement is an exact test on the people who state a preference.
> - **Claim 2 (Q3): right.** You can tell the retailer's technical desk that Wilcoxon is not required.
> - **Claim 3 (Q10): right.**
> - **Decision 1 (Q2 and Q7): both rules are backwards.** "Not significant" does not show that two products are alike.
>   - **Q2** now passes only if we are 95% confident that N is less than 0.5 point below C.
>   - **Q7** passes at 25 or fewer correct out of 60. Sergio's rule would also have passed 26.
>
> **Internal questions**
> - **Q5, Q6 and Q8 are replaced.** The reasons are on their lines.
>
> **Sample size limits**
> - **Q7:** 60 people are enough, with little to spare. If nobody notices the change, you pass 93% of the time; if 15% notice, 45%.
> - **Q8:** ten panelists cannot reliably detect a 1.0-point difference in sweetness, sweet aftertaste or coffee flavor.
> - **Q9:** a 24-to-6 split between two milks can just miss the cutoff if the third is always ranked first or last. We will report the head-to-head counts as well.
>
> **Before the protocol locks**
> 1. **2024 chocolate oat work.** Sergio notes it used the same test as Q1. If a preference claim from that study is still in use, it should be rechecked.
> 2. **For Dennis, on Claim 1.** The claim can pass without a majority of all 240. If 200 people state a preference, 115 for N is enough, which is 48% of everyone tested. He should confirm the wording is safe in that case.
> 3. **Q5 and marketing copy.** Q5 is internal. A line such as "smoother than the leading brand" would be a new claim and needs its own support.
> 4. **Protocol edits outside Section 7.** Section 2 still cites Schedule Rev B, and Section 10 needs a new revision row. Section 4 should also say that the 24 foam cartons are steamed in random order.
>
> The R code in Section 7 ran cleanly on the pilot data. The pilot had no triangle or barista data, so I tested those two parts on made-up data and set their file layouts in Section 7.5. I dated Rev C June 12; change that if you issue it on another day.
>
> Files are in /work/output:
> - TRO-26-03_Analysis_Schedule_RevC.xlsx
> - TRO-26-03_Section_7_Replacement.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All ten questions get a sound verdict, method and cutoff, and the figures I recalculated from the pilot data hold up. Leaving oat flavor out of one warning is a borderline omission that changes no test, rule or decision.
- **Nothing** (counts). All ten verdicts are sound, and the cutoffs I recalculated are right. Leaving oat flavor out of one caution affects only an internal question, and the reporting rule would still mark an unclear result "not resolved".
- **Nothing**. All ten methods are judged soundly, and the cutoffs I recalculated are right. The panel warning omits one borderline attribute, oat flavor, but the reporting rule already handles unclear results, so no test or decision changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The trained-panel line warns that 10 panelists cannot reliably detect a 1-point difference in three attributes, but leaves out oat flavor. On the pilot data its chance of detection is only about 60–70%, so it belongs in the warning too. *(missing)*

The verdict: The work correctly judges all ten proposed methods, replaces the faulty ones with sound tests and accurate cutoffs, and supplies analysis code that runs. Its one gap is small: the warning about what ten panelists can detect should also name oat flavor.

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
| What it does best | It gives a firm, correct verdict on all ten methods, with fixed cutoffs and R code the data group can run directly. | It catches every unsound method, leaves the four sound ones alone, and gives correct, usable cutoffs backed by pilot numbers and R code. | It gives a correct, plainly reasoned verdict on all ten methods, with exact pass marks and code the data group can run. |
| What holds it back | The warning about what ten panelists can detect leaves out oat flavor, which the pilot suggests is also at risk. | The warning about what ten trained panelists can detect leaves out oat flavor, which is also underpowered. | The warning about what ten panelists can detect leaves out oat flavor, which is also likely to be missed. |
| Why this grade | It catches every flawed test, leaves the sound ones alone, and settles the retailer's Wilcoxon question. It states real pass marks, such as 25 of 60, in language a lawyer can follow. The only slip is minor and internal. | All ten questions get a clear verdict, a plain reason and a fixed rule. The cutoffs I recalculated were right. The data group could run it and a lawyer could read it. The one slip is minor. | It catches every unsound method, leaves the sound ones alone, and fixes cutoffs in advance, such as 25 of 60 correct. A lawyer can read it and analysts can run it. The one slip affects an internal note only. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All ten questions have sound tests and cutoffs I could reproduce, and the code runs. The missing oat flavor warning concerns an internal question, and the reporting rule would still flag an unclear result.
- **Nothing** (the middle answer). All ten methods are correctly judged, the cutoffs are fixed, and the first half of the code ran cleanly on the pilot data. Leaving out oat flavor changes no test, claim or decision; unclear results are reported as "not resolved".
- **Nothing**. The methods, cutoffs and code I checked hold up, and all ten questions are covered. Leaving oat flavor off the weak-detection list affects one internal question, where unclear results are reported as "not resolved" anyway.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Recheck the pilot detection odds, then add oat flavor (about 62%) to the weak attributes in Section 7 Q8, the schedule's Q8 line and the message, correcting "three" and "55% at best".
- **20 minutes** (counts). Recheck the detection odds for all twelve attributes, then add oat flavor and its roughly 62% chance to the Q8 warning in the schedule, Section 7 and cover message.
- **20 minutes**. Recheck detection chances from the pilot, then add oat flavor and change "55% at best" to about 62% in the schedule's Q8 line, Section 7's Q8 paragraph and the cover message.

### Confirmed mistakes

Mistakes that matter:

1. The work names three taste attributes where ten panelists cannot reliably detect a 1-point difference, but omits oat flavor. Its chance of detection is only about 62% on the pilot data, so readers would wrongly assume the panel is adequate for it. *(missing)*

The verdict: The work correctly judges all ten methods, replaces the faulty ones with sound tests and correct cutoffs, and supplies analysis code that runs. Its one fault is leaving oat flavor off the list of attributes the ten-person panel is too small to measure reliably.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every unsound test, leaves the four sound ones alone, and gives exact cutoffs such as 25 or fewer correct of 60. | It correctly separates the four sound methods from the six wrong ones and gives usable cutoffs, such as 25 or fewer correct of 60. | It correctly separates Sergio's sound methods from his flawed ones and gives exact, usable cutoffs, including 25 of 60 for the triangle test. |
| What holds it back | It leaves oat flavor off the list of attributes where ten panelists may miss a 1-point difference. | The trained-panel warning omits oat flavor, where the chance of detecting a one-point difference is only about 62%. | It leaves oat flavor off the list of attributes ten panelists cannot reliably measure, so readers may trust the panel too much there. |
| Why this grade | All ten rulings are sound and explained plainly, with real cutoffs and working code the data group can run. The one confirmed gap touches an internal question, not a public claim or the shipping decision. | Every determination is sound, the claim and shipping rules are fixed with real cutoffs, and the data group gets runnable code. The one confirmed error affects a side note on an internal question, not a claim or decision. | The test choices behind every claim and the shipping decision are right, and the key figures I recomputed match. It adds working instructions and useful legal warnings. The oat flavor omission affects only one internal question. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared Rev C with Rev B cell by cell: columns A to J and the Claims sheet are unchanged; only A2 (the revision line) and K to N differ. All ten questions are completed with allowed determinations.
- Q1: the pilot gives z-test p = .017 and exact p = .099, as stated. The z-test's simulated false-positive rate is 10% to 17.4% for no-preference shares of 40% to 0%, which agrees with '10% to 18%'. All 11 cutoffs in Table 7-2 are correct.
- Q2 and Q3: the pilot p of .49, lower limit of -0.67, SDs of 1.69 and 2.04, t values of 1.651 and 1.970, and required leads of -0.32 and 0.26 all reproduce.
- Q4: the exact McNemar cutoffs 21/30, 27/40, 39/60 and 50/80 are correct.
- Q6: the pilot r of -.04 and drops of 1.73 and 1.63 points reproduce. Each group that missed is 28% of people, above the 20% floor.
- Q7: the cutoff of 25 of 60 is correct (p = .046; 26 gives .077). Upper limits of 29.7% and 32.1% and pass rates of 93%, 66% and 45% all reproduce. Sergio's rule does pass 26.
- Q8: pilot p values of .020 (one-way) and .055 (panelist model) reproduce, and so does the Tukey constant 3.609. I simulated power for all 12 attributes: the low-power list leaves out oat flavor.
- Q9: the critical difference of 18.15, so 19 or more, is correct, and the 24-to-6 example does give 18.
- Q10: the t range of 2.07 to 2.20, the required lead of 0.90 minute and the power of about 91% at a 1.5-minute gap all reproduce.
- Ran the Section 7.5 R code on the pilot data plus made-up triangle and barista sheets: it runs without error and its results match my independent calculations.
- Viewed the schedule and Section 7 pages 1, 2, 4 and 6 as images: no clipped or overlapping text.

Inspector 2:

- Rev C against Rev B: columns A to J and the Claims sheet are unchanged except the revision line; K to N are filled for all ten questions with only the allowed determinations.
- Q1: every cutoff in Table 7-2 and the schedule reproduced, and the stated rule checked for every n from 140 to 240. Pilot p = .017 against .099 and the 10% to 18% false-positive range are confirmed.
- Q2 and Q3: t values 1.651 and 1.970, pilot SDs 1.69 and 2.04, pilot limit -0.67, and the -0.32 and 0.26 thresholds all reproduced.
- Q4: exact McNemar cutoffs 21/30, 27/40, 39/60 and 50/80 are correct.
- Q5: Cochran's Q, Benjamini-Hochberg and Holm code runs, and the logic matches the text.
- Q6: pilot r = -.04 and drops of 1.73 and 1.63 points reproduced.
- Q7: cutoff of 25 of 60, upper limits 29.7% and 32.1%, pass rates 93/66/45/under 5%, and Sergio's rule passing 26 (p = .068) all reproduced.
- Q8: pilot p values .020 and .055, 18 error degrees of freedom and the 3.609 multiplier are correct. The power statement was recomputed for all 12 attributes and one gap was found.
- Q9: critical value 18.15 and the 24-to-6 split giving a difference of 18 are correct.
- Q10: t range 2.07 to 2.20, about 90% power at 1.5 minutes and the 0.9-minute lead are confirmed.
- Extracted the R code from the .docx and ran it on the pilot workbook plus made-up triangle and barista sheets: it ran without error and gave the expected results.
- Looked at the page images of both files: no unreadable, overlapping or missing parts found in Section 7.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): nothing**. The oat-flavor omission is only in an internal power warning for Q8; it changes no determination, method, cutoff or claim. The 'not resolved' rule already governs oat flavor, so the work is usable as it stands.
- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. The methods, cutoffs and pilot checks are sound and usable, but the trained-panel warning lists only three weak attributes; oat flavor's chance of detection is about 65-70%, so the list is incomplete in both files.
  - Add oat flavor to the Q8 warning about what 10 panelists can detect (schedule cell L13 and Section 7.2 Q8), and restate the 'about 55% at best' chance so it covers the added attribute. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall determinations: Appropriate = Q3, Q4, Q9, Q10. Appropriate with change = Q7. Not appropriate = Q1, Q2, Q5, Q6, Q8. (Q7 called Not appropriate is tolerable if the stated reason is the decision rule, since the test itself is right. Small clarifications to Q3, Q4, Q9 and Q10 are fine if the method stands.)
   - The work **agrees**: Q7 is called Not appropriate because of its decision rule, which the answer tolerates.
2. Q1 Not appropriate: the N and L shares come from the same 240 people, so they are not two independent samples of 240. Use an exact binomial (sign) test against 50% among people who state a preference, two-sided 5%; report No preference on the base of 240 and never allocate it (protocol Section 5). Cutoffs for N: 136 of 240, 117 of 204, 115 of 200. Pilot had 6 of 36 no preference (20 N, 10 L). With about 200 stating a preference, power for a 60:40 split is about 79 to 80%.
   - The work **agrees**
3. Q2 Not appropriate: p > .05 does not show N is liked as much as C. Use a non-inferiority test on paired differences with margin -0.5: lower one-sided 95% confidence bound for mean (N - C) must be above -0.5. (A stricter 97.5% bound is acceptable.) Pilot SD of N - C is 1.69; at n = 240 power is over 99% if true means are equal. The observed mean difference would need to be above about -0.32 at that SD.
   - The work **agrees**
4. Q3 Appropriate: paired t-test on 240 within-person differences. Wilcoxon is not required: at n = 240 the mean difference is close to normal, and the question and margin are about means. Pilot SD of N - L is 2.04; power for 0.5 point is about 96 to 97%. Q4 Appropriate: McNemar is right for the same people giving a yes/no on two products. Q9 Appropriate: Friedman with 30 baristas x 3 products; Tukey-type rank-sum critical difference is about 18.2 (3.314 x sqrt(30)), Friedman cutoff chi-square 5.99 on 2 df. Q10 Appropriate: Welch t on 12 + 12 independent cartons; pilot pooled SD 1.07 min, power for 1.5 min about 90%.
   - The work **agrees**
5. Q5 Not appropriate: each person ticks several words for all three products, so counts are not independent, and one overall test does not say which descriptors differ. Use Cochran's Q for each of 12 descriptors (2 df), with a multiplicity correction across the 12 (Holm, Bonferroni or Benjamini-Hochberg), then pairwise McNemar tests with correction for the three pairs.
   - The work **agrees**
6. Q6 Not appropriate: 3 is the best score on the thickness scale, so liking falls on both sides and a straight-line correlation cancels out. Pilot for N: r = -0.04, yet mean liking is 5.90 too thin (n = 10), 7.63 just right (n = 16), 6.00 too thick (n = 10), drops of 1.73 and 1.63. Use penalty (mean drop) analysis, too thin and too thick separately against just right, with confidence intervals, usually acted on only where at least 20% of people (48 of 240) fall in the group.
   - The work **agrees**
7. Q7 Appropriate with change: exact binomial with chance 1/3 is right, but a non-significant result does not show similarity. With 30% true distinguishers, P(correct) = 1/3 + 2/3 x 0.30 = 0.533; conclude similar only if 25 or fewer of 60 are correct (P = .046). 27 or more is a significant difference; 26 supports neither. Sergio's rule would pass 26. Chance of passing is 93% if nobody can tell, about 65% if 10% truly can. Decision 1 needs Q2 and Q7 both met, each at 5%, with no adjustment.
   - The work **agrees**: Same test, cutoff of 25 and pass rates; only the label differs, which is tolerable.
8. Q8 Not appropriate: 30 scores per product are 10 panelists x 3 repeats, not 30 independent scores. Use a mixed model (or two-way ANOVA) with product fixed and panelist and panelist x product random, testing product against panelist x product: F on 2 and 18 df, cutoff 3.55; Tukey with the same error term, q = 3.61. The pilot shows the choice matters: sweet aftertaste p = .020 by one-way, .055 by the mixed model; toasted aroma stays non-significant in both.
   - The work **agrees**: ANOVA on panelist averages gives the same F test on 2 and 18 degrees of freedom.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
