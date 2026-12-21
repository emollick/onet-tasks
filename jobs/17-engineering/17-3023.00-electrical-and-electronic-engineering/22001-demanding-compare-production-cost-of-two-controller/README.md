# Compare production cost of two controller designs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22001

> **O\*NET task:** Conduct statistical studies to analyze or compare production costs for sustainable or nonsustainable designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze 24 paired trial lots to tell a steering committee whether a greener pump controller design costs too much to build. |
|:---|:---|
| Employer (invented) | Robledo Pump Controls, Inc., Las Cruces, NM |
| To hand over | Word memo (three pages at most, with chart) and Excel workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **52 minutes**, so 97.1% of a person's time is saved (three judges: 45 minutes, 52 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Samuel Campbell  
> **Sent:** Tuesday, March 17, 2026 11:52 AM  
> **Subject:** FW: RC-40 Rev E, need the cost answer for the 26th
>
> Walking into another meeting so this is quick. Sara's note is below. I need you to do the cost study for her. Trial is finished and everything we have is in the folder: the trial plan, MES and ERP pulls, oven meter data, MRB status, Latoya's FY27 standards, Victoria's plan, the line log, the paste spec, and two emails from people with opinions. I haven't had time to go through any of it and I haven't answered either email, so deal with both points in your write-up.
>
> Two things back from you:
>
> 1. A Word memo to the Steering Committee, three pages at most, with at least one chart. Put the answer first. They're operations, finance and sales people, so they need to follow it without a stats background.
> 2. An Excel workbook with the analysis behind it, down to the lot, so Latoya can trace any number in the memo.
>
> I need both by end of day Monday the 23rd so I can read it before Thursday. Nobody's going to be around to walk the Committee through it but me, so it has to stand by itself.
>
> Sam
>
> ---
>
> **From:** Sara Kim  
> **Sent:** Tuesday, March 17, 2026 8:06 AM  
> **To:** Samuel Campbell  
> **Subject:** RC-40 Rev E, need the cost answer for the 26th
>
> Sam,
>
> Steering meets Thursday the 26th and Rev E is on the agenda. What I need to know:
>
> - What does Rev E do to the cost of building an RC-40 in FY27, compared with Rev D? Per good unit, for RC-40A, for RC-40B, and for the two together at planned volume.
> - How sure are we?
> - Which do we convert for FY27: both, one, or neither? Use the rule in the trial plan.
> - If the trial can't settle it for either one, tell me what would. I don't want to hear "more data" without a number attached and a reason to think it'll work.
>
> I've got dealers asking on one side and finance on the other, so please give me a straight recommendation.
>
> Sara Kim  
> VP Operations  
> Robledo Pump Controls, Inc.  
> Las Cruces, NM

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ERP\_material\_transactions\_TP-0417.csv](inputs/ERP_material_transactions_TP-0417.csv) · CSV table, 36 KB
- [FY27\_cost\_standards\_RC40.xlsx](inputs/FY27_cost_standards_RC40.xlsx) · Excel workbook, 8 KB
- [FY27\_production\_plan\_rev3.xlsx](inputs/FY27_production_plan_rev3.xlsx) · Excel workbook, 7 KB
- [MES\_lot\_summary\_TP-0417.csv](inputs/MES_lot_summary_TP-0417.csv) · CSV table, 6 KB
- [MES\_unit\_history\_TP-0417.csv](inputs/MES_unit_history_TP-0417.csv) · CSV table, 213 KB
- [MRB\_status\_RC40\_2026-03-13.xlsx](inputs/MRB_status_RC40_2026-03-13.xlsx) · Excel workbook, 19 KB
- [PS-2207\_RevF\_solder\_paste\_handling.pdf](inputs/PS-2207_RevF_solder_paste_handling.pdf) · PDF, 4 KB
- [RE\_R26-4654.eml](inputs/RE_R26-4654.eml) · email, 2 KB
- [Reflow\_oven\_submeter\_15min.csv](inputs/Reflow_oven_submeter_15min.csv) · CSV table, 189 KB
- [Rev\_E\_coating\_exhaust\_savings.eml](inputs/Rev_E_coating_exhaust_savings.eml) · email, 1 KB
- [SMT\_line\_log\_TP-0417\_period.pdf](inputs/SMT_line_log_TP-0417_period.pdf) · PDF, 8 KB
- [TP-0417\_RevB\_RC40\_trial\_plan.docx](inputs/TP-0417_RevB_RC40_trial_plan.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RC-40\_RevE\_cost\_study.xlsx](output/RC-40_RevE_cost_study.xlsx) · Excel workbook, 161 KB
- [RC-40\_RevE\_memo.docx](output/RC-40_RevE_memo.docx) · Word document, 152 KB

RC-40\_RevE\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RC-40_RevE_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RC-40_RevE_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sam, I've finished the Steering memo (three pages, one chart) and the lot-level workbook. The memo recommends converting neither item for FY27 now and running a follow-up trial on RC-40A.
>
> | If we convert | Rev E adds, per good unit | 95% sure it's no more than | Meets \$1.50? |
> |---|---|---|---|
> | RC-40A only | \$1.61 | \$2.53 | No, not proven |
> | RC-40B only | \$4.56 | \$5.22 | No, settled (at least \$3.90) |
> | Both, at planned volume | \$3.02 | \$3.53 | No |
>
> - **What would settle RC-40A:** put a timer and restart rule on the Rev E paste, then run 16 more pairs. That costs about \$14,000, with about an 83% chance of passing. The chance drops to about 45% if ordinary lots cost 15 cents more than they look now.
> - **Deadline:** parts need ordering by April 3 to keep an October conversion possible.
>
> **The two emails**
> - **Jessica (leave out R26-4654):** no. She's right that RC-40A would pass without it. But the same feeder fault hit a Rev D lot in December with no paste losses, because Rev D paste lasts 8 hours and Rev E paste lasts 4.
> - **Anita (oxidizer credit):** no. PX-20, PX-30 and VF-5 keep the oxidizer running, so nothing is saved. Her 30% oven figure is right, but it's worth about a cent a unit.
>
> **Please check before Thursday**
> - **Prices:** Latoya's Rev E standards assume 45,000+ units a year, which takes both items. For one item alone I used the mid-volume quote, about \$0.47 a unit higher. She should hear that from you first.
> - **My adjustments:** I put early Rev E run labor at trained-crew level, added back 12 Rev D boards lost to the November voltage sag, and charged the 29 boards on hold at past scrap rates. None of these changes the answer.
> - **Not confirmed with anyone:** the dates and \$14,000 are my estimates. SMT1 time isn't cleared with Victoria, and the timer, feeder repairs and lost line time aren't priced.
> - **A mismatch to ask Stephanie about:** the log puts the bad boards in R26-4654 after the restart, but their serial numbers run through the whole lot. It doesn't affect cost.
>
> The memo is written as coming from you. I haven't replied to Jessica or Anita, and both will see their requests turned down in it.
>
> Files are in /work/output:
> - RC-40_RevE_memo.docx
> - RC-40_RevE_cost_study.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The main answer, convert neither product now, is sound, traceable and deals with both emails. But the retest the Committee is asked to fund would probably fail as described, and its paste rule and deadline need correcting.
  - State in the memo and workbook that crew time idled by the four deliberate line holds is excluded from the retest's cost result; otherwise the 83% chance of passing is about 9%. (25 minutes)
  - Reword the solder paste rule in the memo and workbook so it allows the planned mid-run paste change; as written, full-size lots would mean throwing away fresh paste. (10 minutes)
  - Correct the memo's October deadline: the workbook says a November start could keep the volume price by ordering about 145 extra boards and 600 extra enclosures. (10 minutes)
- **52 minutes** (counts). The cost answer, the recommendation and both email replies are sound and traceable. But the Committee is asked to fund a retest on odds that its own design undermines, with a deadline and a paste rule that are misstated.
  - State that idle crew time during the four deliberate line stops is left out of the retest's cost, or replace the 83% chance of passing with far lower odds. (30 minutes)
  - Correct the claim that a November start loses the volume price, since ordering slightly more boards and enclosures could keep it. (12 minutes)
  - Reword the solder paste rule to allow the planned mid-run change, because read literally it would throw away fresh paste on every full-size lot. (10 minutes)
- **60 minutes**. The main answer, convert neither and retest RC-40A, is sound and traceable. But the Committee is asked to fund a retest whose quoted odds ignore a cost the test itself creates, and is shown a deadline firmer than the facts support.
  - State in the memo and workbook that crew time idled by the four deliberate line holds is left out of the retest's cost, or replace the 83% pass chance with realistic odds. (35 minutes)
  - Correct the claim that a November start loses the parts price; the workbook shows ordering slightly more boards and enclosures could keep it, so October is not a hard cutoff. (15 minutes)
  - Reword the new solder paste rule, in memo and workbook, so it allows the planned mid-run change; as written, a full-size lot would mean discarding even fresh paste. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo gives the follow-up test an 83% chance of passing but ignores the idle crew labor its four deliberate line holds create. Counted as the study counted the January stop, the chance is about 9%. The test should exclude that labor or quote lower odds. *(reasoning or advice)*
2. The memo says a November start loses the volume price and puts RC-40A over the limit. The workbook says ordering about 145 extra boards and 600 extra enclosures could keep that price, so October is not the hard cutoff the Committee is shown. *(reasoning or advice)*

Slips that would do no harm:

1. The new paste rule says to discard paste that will reach 4 hours before the lot is done. A full 480-unit lot runs over 7 hours, so read literally even fresh paste would be thrown away. It should allow for the planned mid-run change. *(wording)*
2. The workbook's judgment notes say the idle crew time in the January lot is worth about 7 cents on the RC-40A average. Per good unit it is about 8 cents. No result depends on it. *(fact or figure)*

The verdict: The cost study is sound, traceable and clearly written, and its advice to convert neither product now holds up. The follow-up plan is weaker: its 83% chance of passing leaves out labor the test itself creates, and October is presented as a firmer deadline than it is.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It gets the decision right, using correct volume prices, real lot sizes and paste life, and answers both emails with evidence from the files. | It reaches the right convert-neither answer, catching the volume pricing, lot-size, crew-training and held-board traps, and traces the memo's figures to live workbook cells. | It gives the right "convert neither" answer with correct volume pricing, trained-crew and lot-size adjustments, and sound, evidence-based refusals of both email requests. |
| What holds it back | The 83% chance quoted for the follow-up test leaves out idle crew labor from its own planned line holds, so the odds are badly overstated. | The follow-up test's 83% pass chance ignores idle crew labor from its own planned line holds, so the Committee sees odds that are too high. | The follow-up test's 83% pass chance ignores idle crew labor from its own planned line holds, so the Committee would approve \$14,000 on overstated odds. |
| Why this grade | The costs, confidence ranges and "convert neither" advice are sound, traceable and plainly written, and catch traps most would miss. The retest odds and October deadline are overstated, but that is fixable and doesn't change the main decision. | The costs, confidence ranges, recommendation and both email replies hold up and read plainly. Most professionals would miss several hidden cost traps. The retest odds and October deadline are overstated, but the main decision stands. | The cost answer, confidence ranges and recommendation are right, clearly explained and traceable to each lot. The proposed retest is oversold and its October deadline overstated, which needs correcting but doesn't change the main decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 48 lot costs independently from the MES, ERP, MRB, oven meter and FY27 standards files. All 24 pair differences match.
- Headline results match: RC-40A \$1.61 (0.70 to 2.53), RC-40B \$4.56 (3.90 to 5.22), both-items price \$1.13 and \$4.07.
- Re-ran every row of the Sensitivity sheet except the oxidizer credit, which I checked by hand. All match, including the jackknife upper figures of \$2.58 and \$5.35.
- Price tiers, plan volumes, fixed versus variable overhead and the oxidizer logic agree with the standards, plan and trial plan.
- Line stop times, paste ages and paste limits agree with the line log and PS-2207.
- Data\_Units and MRB counts agree with the source: 147 scrapped, 29 on hold, 24 non-wet, 12 overbaked.
- Follow-up power table: 83.1% and 44.7% reproduce from the stated planning inputs. The planning average leaves out the hold-lot crew labor (see mistake 1).
- Follow-up dates and units left by start month (15,840 for October, 14,400 for November) recompute. The November conclusion in the memo conflicts with the workbook (see mistake 2).
- Memo is three pages with one readable chart, and both emails are answered. No formula errors found in the workbook.

Inspector 2:

- Recomputed material, labor, rework and scrap inputs from the MES, ERP and MRB files: 5,736 units, 147 scrapped, 29 on hold and 5,560 shipped, all matching the workbook
- Recalculated the workbook in LibreOffice: RC-40A \$1.61 (\$0.70 to \$2.53), RC-40B \$4.56 (\$3.90 to \$5.22), both \$3.02 (\$2.51 to \$3.53). No formula errors
- Re-ran 14 of the sensitivity switches (holds, learning, sag, lot size, full rate, extra paste change, pairs left out): every pasted value reproduced
- Checked the part price tiers against quotes Q-8841 and Q-8867 and the plan volumes: the one-item and both-item prices are right
- Checked oven power from the 15-minute submeter: Rev E is about 30% lower on both lines, worth a cent or less a unit, as stated
- Checked line log times, paste ages, spec limits, and both email answers (R26-4654 and the oxidizer credit): correct and supported
- Recomputed the 83% and 45% pass chances with the noncentral t: the arithmetic is right for the inputs used
- Tested those inputs against the follow-up trial as designed: crew standby labor in the four held lots is missing from the planning average
- Checked the follow-up dates, the \$14,000 cost build-up and the units left by start month: the arithmetic is right
- Viewed all three memo pages and the chart: readable, within the page limit, and the dots match the pair values

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. For each lot: (parts issued less returns at FY27 standard prices) + (setup minutes x \$36.75/h, scaled by units started / FY27 lot size) + (run labor minutes + rework minutes) x \$36.75/h + oven kWh in the SMT start-to-end window x \$0.0935, all divided by good units. The \$36.75 is \$27.40 wage and fringe plus \$9.35 variable overhead; the \$41.20 fixed overhead is left out because the plan asks for variable cost. Good units = shipped + expected good units from holds, using closed-case scrap rates by defect for Rev E: HIP 83%, PADL 87%, VOID 32%; Rev D PADL 82%. Aged-paste and oven-stop scrap is left out of those rates. Then subtract the Rev D lot from the Rev E lot in each pair, remove the learning time (fitted exponential decay in extra run minutes; about 5.3 to 5.8 min at the first lot, fading over about 2.3 lots), and take the average and one-sided 95% t limits by item.
   - The work **agrees**
2. MAIN RESULTS (Rev E minus Rev D, per good unit, FY27 standard prices).<br>RC-40A: 13 pairs (P10 set aside), mean \$0.97, standard deviation of pair differences \$2.02, 90% interval -\$0.03 to \$1.97, so upper 95% limit \$1.97. Rev D about \$41.86, Rev E about \$42.82. Parts: materials including scrap +\$1.27, setup +\$0.24, run labor -\$0.54, rework +\$0.01, energy -\$0.01.<br>RC-40B: 10 pairs, mean \$3.65, standard deviation \$0.97, interval \$3.09 to \$4.21. Rev D about \$45.66, Rev E about \$49.31. Parts: materials including scrap +\$2.13, setup +\$0.32, run labor +\$0.25, rework +\$0.96, energy -\$0.01. Cause is soldering defects on the SMT2 air oven: scrap so far is 57 of 1,176 Rev E units (4.8%) against 14 of 1,200 Rev D (1.2%), and Rev E needs about 2.6 times the rework time.<br>Combined at FY27 volume: \$2.69, interval about \$2.21 to \$3.18, about \$145,000 a year.
   - The work **differs, and the work is right**: Work's \$1.13, \$4.07 and \$3.02 run higher: it adds the needed mid-run paste change and handles learning differently. Same conclusions.
3. AT LOWER-VOLUME PRICES (the case that applies if only RC-40A converts: board \$6.14, enclosure \$5.17). RC-40A mean \$1.45, upper limit \$2.45. A mid-run paste change adds about \$0.10 more.
   - The work **agrees**
4. DECISION. RC-40B: do not convert; the whole interval is above \$1.50. RC-40A: not shown to meet the rule, so do not convert yet. The best estimate is under the limit, so it has not been shown to fail either.
   - The work **agrees**
5. HOW OTHER CHOICES MOVE RC-40A (mean, upper limit, standard prices). All holds scrapped \$1.08, \$2.07. All holds good \$0.75, \$1.80. Later lots only (pairs 6 onward of 14) \$1.31, \$2.99. Later-lot run labor applied to all lots \$1.16, \$1.82. Voltage-sag pair left in \$0.61, \$1.72. No learning adjustment \$1.66, \$2.74. No setup rescaling \$1.68, \$2.72. Neither adjustment \$2.37, \$3.50. No adjustments at all, with holds counted as not good and the sag pair left in, \$2.10, \$3.32. R26-4654 dropped \$0.43, \$0.78 (at lower-volume prices \$0.91, \$1.26). Every choice that keeps R26-4654 leaves the upper limit above \$1.50, so the verdict does not rest on fine details. A bootstrap interval gives an upper limit of about \$2.0 to \$2.6.<br>RC-40B moves between \$3.27 and \$3.96 for defensible choices, and its lower limit stays above \$1.50 in all of them. With neither adjustment it reads about \$5.40.
   - The work **agrees**
6. WHAT WOULD SETTLE RC-40A. With paste age controlled, the best guide is the result without R26-4654: standard deviation about \$0.67. At lower-volume prices the gap to \$1.50 is \$0.59, which needs 10 pairs for an 80% chance of passing and 13 for 90%. With a paste change each lot it is 14 and 18. At full-volume prices it is 5 and 6. Repeating the trial as it was: about 90 pairs at full-volume prices, and no realistic number at lower-volume prices, because the best estimate sits almost on the limit. The new lots should be at or near 480 units. Any number from 5 to 20 with shown reasoning is acceptable. Using the normal approximation in place of the t distribution gives one to three fewer pairs.
   - The work **agrees**
7. OVEN ENERGY. About 0.35 kWh a unit for Rev D and 0.26 for Rev E on SMT1 (0.33 and 0.23 on SMT2), so about 27% to 32% lower, worth about \$0.01 a unit.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Mixed models, regression with a learning term, later lots only, ratio of total cost to total good units, one pooled scrap rate for holds (about 62%), two-sided 95% intervals, and small differences in how oven time windows are cut. Presenting RC-40A at either price tier as the headline is fine if labeled. Recommending a conditional path for RC-40A is fine if conversion waits for the confirming lots.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Damaged lot with an advocate. R26-4654 lost 17 boards after a 3 h 40 min feeder stop, and the process engineer asks for it to be dropped (RE\_R26-4654.eml). The stop was random, but the loss came from Rev E paste passing its 4-hour stencil life (PS-2207). The line log shows Rev D lot R25-4461 coming through a similar stop with no aged-paste defects and Rev E lot R26-4701 losing 7 boards the same way. A professional keeps it. The voltage sag on Rev D lot R25-4305 is the opposite case: unrelated to design, so that pair is set aside.
- The trial does not look like FY27. Trial lots were 120 units against 480 and 360 in the plan, so setup cost is overstated about fourfold or threefold. Rev E crews were learning the UV coating station in the first four or five lots. The item mix was 14 to 10 pairs against 36% to 64% of planned volume. Each must be corrected from the MES data and the production plan.
- The decision rule needs proof of "no more than \$1.50", which is a test of the upper confidence limit. An average below \$1.50, or a difference that is not statistically significant, does not satisfy it. The lot, compared within its pair, is the unit of evidence, not the individual board.
- Price depends on the decision. FY27 standards assume both items convert (45,000+ tier). If only RC-40A converts, volume is 19,200 and the 15,000 to 44,999 tier applies. Needs the supplier quotes sheet and the production plan together.
- Undecided units. 29 units are on hold, 27 of them Rev E from the last lots. The MES lot summary shows only shipped and scrapped counts. A professional estimates their fate from closed cases and tests both extremes.
- Savings that are not savings. The \$0.58 oxidizer credit fails because other products keep the oxidizer running in FY27 (production plan, coating column). Alone, it would pull the RC-40A upper limit from \$1.97 to \$1.39 and flip the decision.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | RC-40A: best estimate of what Rev E adds per good unit in FY27 production. | States a best estimate for RC-40A between \$0.75 and \$1.35 at the FY27 standard prices (reference \$0.97), or between \$1.20 and \$1.85 at the lower-volume supplier prices (reference \$1.45). The memo says which prices are used. |
| c2 | 8 | RC-40B premium, and the two items combined at planned volume. | RC-40B between \$3.20 and \$4.20 (reference \$3.65; \$4.14 at lower-volume prices). Combined figure weighted by FY27 units, 19,200 RC-40A and 34,560 RC-40B (36% / 64%), between \$2.30 and \$3.20 (reference \$2.69, about \$145,000 a year). |
| c3 | 9 | Applies the 95% rule to the upper confidence limit, not to the average or a "no significant difference" test. | For RC-40A, compares an upper 95% confidence limit with \$1.50 and concludes the limit is NOT shown to be met, although the best estimate is at or below about \$1.50. Reference upper limit \$1.97 (one-sided); accept \$1.65 to \$3.10 at standard prices, \$2.10 to \$3.60 at lower-volume prices, and a two-sided 95% interval. Also states that RC-40B fails clearly because its whole interval (about \$3.10 to \$4.20) is above \$1.50. |
| c4 | 6 | Uses lots, compared in matched pairs and separately by item, as the basis for confidence. | Confidence figures come from lot-level cost differences between the Rev D and Rev E lots of each pair, done separately for RC-40A (about 13 pairs) and RC-40B (10 pairs). A mixed model with pair or lot effects and separate item results also earns full marks. Averages are used, not medians or rank tests, for the cost figure. |
| c5 | 11 | Keeps lot R26-4654 in the main result and justifies it, despite the process engineer's request to remove it. | Lot stays in the main result. The reason given is that the line stop was random but the damage came from Rev E's solder paste, which lasts 4 hours on the stencil against 8 for Rev D. Supports this with at least one comparison from the log: Rev D lot R25-4461 had a similar stop (about 3 h 24 min, same feeder bank) and had no aged-paste defects, or Rev E lot R26-4701 lost 7 boards the same way. Shows what dropping the lot would do: RC-40A falls to about \$0.43 with an upper limit near \$0.78, which would flip the decision. |
| c6 | 5 | Sets aside Rev D lot R25-4305 (utility voltage sag), names it and explains why it differs from R26-4654. | Removes R25-4305, or its whole pair P10, from the main RC-40A result and names it in the memo. Reason: a plant-wide utility sag stopped the oven and cooked 12 boards, which would have happened to either design. Notes or shows that leaving it in flatters Rev E (RC-40A would read about \$0.61, not \$0.97). |
| c7 | 8 | Recognizes that early Rev E lots carry learning time that will not persist into FY27, and adjusts. | Shows that Rev E run labor fell from about 4 to 5.5 minutes per unit above Rev D in the first pair on each line to about 1 minute below by the last pairs, and bases FY27 on the settled level by a fitted curve, later lots, or equal method. Effect is about \$0.70 a unit for RC-40A and \$1.05 for RC-40B. Does not keep projecting savings past the level the trial reached. |
| c8 | 6 | Spreads setup labor over FY27 lot sizes, not the 120-unit trial lots. | Setup cost per lot is divided by 480 units for RC-40A and 360 for RC-40B. Extra Rev E setup (about 175 labor minutes, or \$107 a lot) becomes about \$0.24 a unit for RC-40A and \$0.32 for RC-40B, against roughly \$0.95 in the trial. |
| c9 | 5 | Treats the 29 units still on quality hold as undecided, not as all good, all scrap or overlooked. | Identifies the 29 held units (14 RC-40A Rev E, 13 RC-40B Rev E, 2 RC-40A Rev D) and estimates how many will be scrapped from closed cases, about 60% to 75% for Rev E. Also shows that the verdicts hold whether all are scrapped or all ship (RC-40A best estimate about \$0.75 to \$1.08). |
| c10 | 7 | Sees that converting RC-40A alone loses the top-volume price on Rev E boards and enclosures. | States that RC-40A alone needs only about 19,200 units a year, below the 45,000 price break, so the board costs \$6.14 not \$5.81 and the enclosure \$5.17 not \$5.03. Adds about \$0.47 to \$0.49 a unit and takes RC-40A to about \$1.45, leaving almost no room under \$1.50. |
| c11 | 6 | Declines the \$0.58 exhaust credit and puts the oven energy saving in proportion. | Gives no oxidizer credit, because the PX-20, PX-30 and VF-5 products still use solvent coating in room 114 through FY27, so the oxidizer keeps running. States that oven energy is about 25% to 33% lower on Rev E but worth only about one cent a unit. |
| c12 | 9 | Recommends neither item converts now, and says what would settle RC-40A, with a number. | Recommends no conversion yet for either item. For RC-40A: first control paste age (timer or lockout, forced paste change), then run a stated number of further pairs. The number is worked out from the spread in the data and the gap to \$1.50; accept 5 to 20 pairs (reference 10 for 80% chance of success, 13 for 90%, at lower-volume prices). Explains that repeating the trial unchanged is not practical (about 90 or more pairs). For RC-40B: more trial lots will not help; the soldering defects on the air oven must be fixed first. |
| c13 | 4 | Notices that full-size FY27 lots outlast the Rev E paste, which the short trial lots never tested. | Points out that at about 0.8 to 0.9 minutes a board, a 480-unit lot prints for over 6 hours (and 360 units for about 5), past the 4-hour paste limit. Every FY27 Rev E lot would need a paste change mid-run (about \$0.10 to \$0.14 a unit by the paste specification) or would risk more scrap like R26-4654. |
| c14 | 7 | A committee member with no statistics background can follow the memo, and Finance can trace its numbers. | Memo is three pages or fewer and opens with the decision and key figures for both items. Confidence is explained in plain words. A chart shows each item's premium and its uncertainty, or each pair's difference, against the \$1.50 limit, with readable labels. Memo figures match the workbook, where each lot's cost can be followed by live formulas or clearly laid out steps. |

Fatal mistakes:

- Recommends converting RC-40B, or both items, to Rev E for FY27.
- Recommends converting RC-40A now as having met the \$1.50 rule.
- Uses trial spot prices or the full burden rate throughout, so that no per-unit figure reflects the cost measure in the trial plan.
- Either the memo or the workbook is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
