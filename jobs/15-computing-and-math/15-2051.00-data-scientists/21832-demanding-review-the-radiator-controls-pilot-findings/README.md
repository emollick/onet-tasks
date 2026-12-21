# Review the radiator controls pilot findings

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21832

> **O\*NET task:** Identify relationships and trends or any factors that could affect the results of research.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a draft study claiming large, growing gas savings from radiator controls, and identify what distorted the result and what the data actually support. |
|:---|:---|
| Employer (invented) | Corlears Building Research, a 22-person building-energy research firm, New York, NY |
| To hand over | Word review memorandum of up to five pages and an Excel workbook |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **65 minutes**, so 96.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 60 minutes, 65 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lorraine Ross, Director of Programs, Knickerbocker Retrofit Fund  
> **To:** Nicole Harper, Corlears Building Research <nharper@corlearsresearch.com>  
> **Date:** Monday, September 14, 2026  
> **Subject:** Independent review of the RC-24 radiator controls findings
>
> Dear Ms. Harper,
>
> Thank you for agreeing to review the findings of our radiator controls pilot. The draft, prepared by our analyst Vikram Carter, reports that the controls reduced heating gas by 20.7 percent and that the reduction grew from the first winter to the second. Our Board meets on October 6 to decide whether to publish the result under the Fund's name and adopt it as a planning figure. The Board has asked for an outside opinion first.
>
> Please identify the relationships, trends and other factors in the enclosed record that could have affected the reported result. For each one we should like to know which way it moves the figure, by roughly how much, and the evidence for it. If you examine a factor and find it unimportant, please say so briefly, as the members will ask. Please then tell us what the record will support as to the effect of the controls themselves, and whether that effect is growing.
>
> Our technical adviser, Joyce Alvarez, has proposed that the result be adjusted for average indoor temperature before it is published. Please advise whether this should be done.
>
> We should be grateful to receive, by Friday, September 25:
>
> 1. A review memorandum in Word, addressed to the Board and of no more than five pages. Most members are not statisticians. Please include a short statement of the finding, in words you would be content to see us publish.
> 2. An Excel workbook with the list of factors and the calculations behind your figures, arranged so that Mr. Carter can follow them.
>
> I enclose the draft, the award memorandum, the gas bills, weather record, building roster, works log, season conditions and oil dealer's ledger, with Mr. Carter's notes on the data. This is everything the Fund holds on the pilot, and no further information will be available before the Board meets.
>
> Yours sincerely,
>
> Lorraine Ross  
> Director of Programs  
> Knickerbocker Retrofit Fund

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RC-24\_award\_memo\_2024-06-14.pdf](inputs/RC-24_award_memo_2024-06-14.pdf) · PDF, 6 KB
- [RC-24\_findings\_draft4.docx](inputs/RC-24_findings_draft4.docx) · Word document, 63 KB
- [building\_roster.xlsx](inputs/building_roster.xlsx) · Excel workbook, 13 KB
- [data\_notes.txt](inputs/data_notes.txt) · text, 2 KB
- [gas\_bills\_oct2022\_aug2026.csv](inputs/gas_bills_oct2022_aug2026.csv) · CSV table, 236 KB
- [oil\_dealer\_ledger.csv](inputs/oil_dealer_ledger.csv) · CSV table, 6 KB
- [season\_conditions.csv](inputs/season_conditions.csv) · CSV table, 11 KB
- [weather\_daily.csv](inputs/weather_daily.csv) · CSV table, 37 KB
- [works\_log.xlsx](inputs/works_log.xlsx) · Excel workbook, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RC-24\_review\_memorandum.docx](output/RC-24_review_memorandum.docx) · Word document, 148 KB
- [RC-24\_review\_workbook.xlsx](output/RC-24_review_workbook.xlsx) · Excel workbook, 2.9 MB

RC-24\_review\_memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RC-24_review_memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RC-24_review_memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Ross,
>
> I enclose the review memorandum (four pages) and the workbook.
>
> **Our advice**
> - **The 20.7 percent should not be published.** The record supports a reduction in heating fuel of about 7 percent from the controls (95 percent confidence interval, 4 to 10).
> - **The effect is not growing.** It was about 8 percent in the first winter after installation. It fell to about 3 percent in the one group with a second winter, by which time most of its valves had been set open by hand.
> - **The result should not be adjusted for indoor temperature.** Cooler rooms are how the controls save fuel, so the adjustment would erase the effect. We suggest reporting temperature and heat complaints beside the saving.
>
> **Why the figure falls**
>
> Mr. Carter's arithmetic is sound, and we reproduced his figures exactly. Four things explain the difference:
>
> | Factor | Approximate effect on the figure |
> |---|---|
> | Oil burned in 13 dual-fuel buildings was not counted | 5 points |
> | Savings were measured from the same winter used to choose the buildings | 5 points |
> | Steam traps were replaced at the same time | 3 points |
> | Seven buildings where the controls were turned off were left out | Under half a point |
>
> On the draft's method, the second group of buildings shows a 9 percent "saving" in the winter before it had any controls. With our corrections that becomes about zero.
>
> **Points to know before October 6**
> - **Baseline:** We measured from winter 2022-23, though the draft says the grant agreement fixes 2023-24. If the grantor requires the 2023-24 comparison, report it as a compliance figure. Averaging the two winters would give about 9 percent; the memorandum explains why we did not.
> - **Oil:** We assumed the usual heat content of No. 2 oil, 1.385 therms per gallon. Other reasonable values change the result by about 0.3 point at most.
> - **Open question:** The record does not say why the valves were opened. We suggest checking the second group's valve counts this November, before the Fund commits to more controls.
>
> The publishable statement is on page 1 of the memorandum. In the workbook, Mr. Carter should start with the sheets "Read me" and "R01 Draft", which repeats his own calculation. "Draft text" lists the passages to change. A few cross-checks were run outside the workbook and are marked as such. I have dated the memorandum September 25.
>
> Files are in output/:
> - RC-24_review_memorandum.docx
> - RC-24_review_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It finds the real reasons 20.7 percent is too high, gives a supported figure of about 7 and a publishable statement, and answers every question asked. The overstated supporting remarks and incomplete edit list would not change the Board's decision.
- **Nothing** (the middle answer). It answers every question, finds the real causes, backs its 7 percent figure with traceable calculations and gives a careful publishable statement. The faults are small overstatements and omissions that would not change what the Board decides.
- **Nothing**. It finds the real causes of the inflated figure, gives a sound corrected one with a range, answers every question plainly and shows its calculations. The confirmed faults are small caveats that would not change the Board's decision.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**
  - Split lot 2's 9 percent into its causes, then say in the memo, cover message and workbook notes that only about 5 points are baseline, the rest steam traps and uncounted oil. (25 minutes)
  - Rerun the averaged-baseline check for its range, then tell the Board lot 2's false saving is 2.6 percent (-0.3 to 5.5), possibly zero, and soften the rejection and workbook note. (15 minutes)
  - Recalculate the second-winter range, replace "no sign" with 8.7 percent (about -3 to 19) and "the record cannot tell", and soften the matching claims in the memo and workbook. (20 minutes)
- **65 minutes** (counts)
  - State beside the 9 percent that new steam traps in 13 of the 21 buildings and uncounted oil explain part of it, leaving about 5 points for the baseline; match the workbook notes and cover message. (25 minutes)
  - Tell the Board that lot 2's false saving under the averaged baseline is 2.6 percent, possibly zero, and present 7 rather than 9 percent as a judgement; align the workbook note. (20 minutes)
  - Replace "no sign that this has weakened" with the second-winter estimate, 8.7 percent (about -3 to 19), say the record cannot settle it, and soften the next sentence and workbook note. (20 minutes)
- **65 minutes**
  - Split lot 2's 9 percent in the memo into trap repairs, uncounted oil and about 5 points of baseline, and match the cover message and workbook notes. (25 minutes)
  - Give the 2.6 percent with its range, say it could be zero, and rest the case for rejecting the averaged baseline on how buildings were chosen, in memo, message and workbook. (20 minutes)
  - Re-run the second-winter estimate for its range, then replace "no sign" with a statement that the record cannot settle it, and correct the matching workbook notes. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo calls lot 2's 9 percent "saving" before it had controls the clearest proof of the baseline problem. It does not say there that 13 of those 21 buildings had just had steam traps replaced and some burned uncounted oil. Only about 5 points are baseline. *(reasoning or advice)*
2. The memo rejects the averaged baseline, which gives 9 percent, because it shows a false early saving for lot 2. That saving is 2.6 percent with a range of -0.3 to 5.5, so it could be zero. The Board is not told. *(reasoning or advice)*
3. The memo says it sees "no sign" that controls left on automatic have weakened. The only second-winter estimate, 8.7 percent, ranges from about -3 to 19, so the record cannot show this either way. The memo leaves that caveat out. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's list of draft passages to change is incomplete. It omits the headline results table and chart, the sentence crediting the contractor's installation and training, and the appendix item saying winter 2022-23 is not used. *(missing)*
2. The workbook's guide says everything except one sheet and one column updates from the raw records. In fact the evidence text, several factor sizes and some notes are typed in, so they will not change if Mr. Carter alters a setting. *(fact or figure)*
3. The memo says the workbook gives a range for each correction. For the 5-point baseline correction it shows only a single figure. Trying every order gives 4.5 to 7.3 points. *(missing)*

The verdict: The review is sound and clearly written: it correctly cuts the 20.7 percent claim to about 7, shows the effect fading, and rejects the temperature adjustment. Its weak spot is overstating three pieces of supporting evidence without telling the Board how uncertain or mixed they are.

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
| What it does best | It finds every major flaw behind the 20.7 percent, sizes each one, and gives the Board a defensible 7 percent with a publishable statement. | It finds every major distortion in the 20.7 percent, sizes each one, and rebuilds the figure to about 7 percent in a traceable workbook. | It reproduces the draft's 20.7 percent exactly, then shows step by step, with evidence, why the record supports only about 7 percent. |
| What holds it back | It overstates some supporting evidence, citing lot 2's 9 percent early "saving" as baseline proof without saying trap repairs and oil caused part of it. | It overstates some supporting evidence, notably lot 2's 9 percent early "saving" and the claim that controls left on have not weakened. | It presents lot 2's 9 percent pre-controls "saving" as proof of the baseline problem without saying steam traps and oil caused part of it. |
| Why this grade | It reproduces the draft exactly, then finds the uncounted oil, biased baseline, trap repairs and fading use that many reviewers would partly miss. Advice is clear and usable; the missing caveats do not change the conclusions. | The Board gets a clear, correct answer on all three questions, a statement it can publish and calculations Mr. Carter can rerun. Most professionals would miss a factor or two; the missing caveats do not change the advice. | It finds every major distortion, sizes each, rightly rejects the temperature adjustment and gives a careful publishable statement in four plain pages. A few caveats are missing, but none changes the advice. Most professionals would miss or blur something bigger. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the draft's method from the raw bills: 20.69%, 19.03% and 21.63%, with 248 building-winters. The submission's reproduction is right.
- Re-ran every Bridge step in separate Python code: 15.48, 15.06, 12.28, 6.59, 7.24. All match.
- Re-ran the lot-by-winter results (7.57, 0.50, 3.33, 8.27), the first-winter pool (7.7), the full-automatic figure (9.1) and the trap effect (5.6). All match.
- Checked that lot 1's drop from first to second winter is larger than chance: 0.045 ln, p&lt;0.01. Supported.
- Temperature adjustment: 7.2 becomes -1.4, the draft becomes 9.6, with 2.7 F cooling and about 4% per degree. All match.
- Oil: all 85 tickets match the 13 dual-fuel buildings. Oil shares are 7% and 32%, and the two comparison buildings' gas use fell 28%. Correct.
- Recalculated the workbook in LibreOffice with 12 switch or setting changes (owner grouping, baseline, degree-day base, months, oil conversion, exclusions). Results agree with Checks, and there are no formula errors.
- Ran all 120 correction orders. The ranges in Bridge column H are right.
- Leave-one-owner-out (6.6 to 7.8), occupancy, estimated bills (6.8), type-by-winter trends and small repairs all match. Every building had a boiler clean every year.
- Portal shares, heat complaints, occupancy, trap counts (27 funded, 7 comparison) and the seven manual buildings all match the inputs.
- Broke down the lot 2 'before controls' 9% by cause: part of it is oil and steam traps, not the baseline winter.
- Memo is four pages (limit five), is addressed to the Board, and includes a publishable statement and temperature advice. Nothing requested is missing.

Inspector 2:

- Rebuilt the draft's method from the raw bills and weather: 20.7% (16.5 to 24.6), 19.0 and 21.6 by winter, 248 building-winters. The submission's claim of exact reproduction holds.
- Re-ran every bridge step independently: 15.5, 15.1, 12.3, 6.6, 7.2. All match, as does the 4.1 to 10.3 interval grouped by owner.
- Re-ran by lot and winter: 7.6, 3.3 and 8.3, with lot 2 before controls at 0.5. All match, and so does the lot 1 decline interval.
- Matched the oil ledger to the roster: all tickets match 13 dual-fuel buildings (11 funded, 2 comparison). Oil shares are 5%, 0%, 7% and 32%. Correct.
- Checked the works log: 27 funded and 7 comparison trap jobs in Aug to Oct 2024, trap counts equal valve counts, 7 manual reversions, and every building cleaned yearly. Correct.
- Checked portal shares, indoor temperatures, complaints and occupancy against the memo. Correct.
- Recalculated the workbook in LibreOffice with its switches and settings changed (10 variants). The variants tested on the Checks sheet reproduce and there are no formula errors.
- Re-ran all 120 step orders. Bridge column H is correct for single steps, but no range is given for the combined baseline step.
- Re-ran the temperature adjustment: 7.2 becomes -1.4 and the draft becomes 9.6. Correct.
- Split lot 2's 9% pre-controls 'saving' into its parts: only about 5 to 6 points come from the baseline winter.
- Looked at all memo pages and the workbook page images: four pages, charts legible and consistent with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the files in assignment/inputs using the draft's own appendix method: outcome is the log of winter (November-March) heating gas per degree day, with building and winter fixed effects. Percentages are 1 minus the exponential of the coefficient.
   - The work **agrees**
2. DRAFT REPRODUCED: 248 building-winters, 89 buildings. 20.7% overall (16.5 to 24.6), 19.0% in 2024-25, 21.6% in 2025-26. The arithmetic of the draft is right; its design is the problem.
   - The work **agrees**
3. EACH FACTOR CHANGED ALONE, starting from 20.7%:<br>- Oil added back at 1.387 therms per gallon: 15.5% (by winter 17.7% then 14.2%, so the rise disappears). Dropping the 13 buildings instead: 15.3% (17.5% then 14.1%). Oil deliveries were 23,149 gallons in 2022-23, none in 2023-24, 34,711 in 2024-25 and 178,780 in 2025-26.<br>- Baseline moved to 2022-23: 14.3%. Using both earlier winters: 17.4%.<br>- Trap term added: 16.0% with lot 2's 2024-25 winter included, 18.3% on the draft's own sample.<br>- Seven omitted buildings restored: 19.4%.<br>- Indoor temperature added (wrong): 9.6%, range -4 to 22.<br>- Draft's error recalculated by owner: 20.7%, range 14.8 to 26.2.
   - The work **agrees**
4. IN SEQUENCE: 20.7% draft; 15.5% after oil; 9.8% after moving the baseline; 8.0% after separating traps (and using lot 2's 2024-25 winter); 7.2% after restoring the seven buildings. Other orders give different steps and the same end point.
   - The work **agrees**
5. BEST ESTIMATE, owner-level 95% ranges (winters 2022-23, 2024-25 and 2025-26, all 96 buildings, oil added back, trap term included):<br>- Controls, first winter: 7.7% (4.7 to 10.7). Lot 1 in 2024-25 7.4%; lot 2 in 2025-26 8.0%.<br>- Controls, second winter (lot 1 only): 3.3% (-0.5 to 7.0).<br>- The decline is about 4.7 points with a standard error of 1.4, so it is statistically clear.<br>- Trap replacement: 5.9% (4.4 to 7.4).<br>- Average over the 73 observed building-winters with controls: 6.2% (3.1 to 9.1). The pooled single coefficient is 7.2%.<br>With building-level errors the second winter would wrongly look significant (0.9 to 5.6).
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES: leaving out the 13 dual-fuel buildings gives 8.7% and 3.7%. Leaving out all 34 trap buildings gives 7.9% and 3.4%. Leaving out the seven turned-off buildings gives 8.5% and 3.6%, acceptable if labelled as savings where the controls stayed on. Keeping 2023-24 as baseline with a control for award score gives about 10% and 8% with wide ranges. Reporting controls plus traps as a package (about 9% then 5%) is acceptable as an additional figure only. Year of delivery may be assigned September-August or October-September; results do not change. Simple difference-in-means methods that deal with the same factors should be accepted if within the stated ranges.
   - The work **agrees**
7. SELECTION EVIDENCE: funded buildings' heating intensity rose 6.5% relative to comparison buildings from 2022-23 to 2023-24 (standard error 2.3), before any work. Scores ran from 9.17 to 13.92 and the cut fell at 12.21.
   - The work **agrees**
8. TEMPERATURE: controls lowered mean indoor temperature by 2.3 F in the first winter and 1.1 F in the second. At about 3% per degree that is about 7% and 3%, matching the corrected gas result. A 20% saving would need about 7 F. Adding temperature to the corrected analysis gives -1.7% and -1.1%, that is, no effect.
   - The work **agrees**
9. PORTAL: excluding the seven turned-off buildings, valves in automatic averaged 94% falling to 89% over lot 1's first winter, and 43% falling to 24% over its second. Lot 2's first winter was 93% to 87%.
   - The work **agrees**
10. RULED OUT: occupancy differences are under half a point and including occupancy changes nothing. Estimated reads are about 3 to 5% of winter bills in both groups, and dropping affected winters gives 8.2% and 3.4%. Weather is handled by degree days and the comparison group, and lot 2's 8.0% in the cold winter shows the cold did not cause the fade.
   - The work **differs, and the work is right**: Same conclusions, but dropping estimated-bill winters reruns to 6.8% overall (7.2 then 3.0), not 8.2 and 3.4.
11. LIMITS A GOOD REVIEW MAY ADD (not required): owners were not chosen at random; only lot 1 has a second winter; separating traps from controls assumes traps save about the same in both lots; only one winter before selection is available.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Oil counted as savings. building\_roster.xlsx shows 13 buildings on interruptible gas with dual-fuel burners, and oil\_dealer\_ledger.csv (listed by address, not building ID) shows large deliveries in 2025-26. Interruptible customers must switch to oil when the utility calls for it in cold spells. A professional converts the gallons to heat and adds it back. April deliveries refill tanks for oil burned earlier that winter.
- Baseline is the selection winter. The award memo ranks applications on 2023-24 intensity, and the draft uses 2023-24 as baseline. High scores are partly chance, so funded buildings fall back on their own. The common half-fix, adding 2022-23 alongside 2023-24, leaves about half of the bias. The sound fix is to drop 2023-24.
- Trap replacement bundled with the controls. The draft mentions only 'preparatory work'. The works log shows trap work in 34 buildings, 7 of them comparison buildings. Lot 2 had traps a full winter before controls, which allows the two to be separated.
- The trend is reversed. Oil use in the cold second winter hides a real decline as valves were set open by hand. It appears only after the oil is added back and lot 1 is followed by itself across both winters.
- The proposed indoor temperature adjustment looks cautious but removes the effect under study, since cooler rooms are how the controls save gas. The same data are useful as an independent check on size.
- Funding was by owner and failed buildings were dropped. Ranges must be computed across 32 owners, which widens them by half or more, and the seven buildings where controls were turned off belong in the result.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that oil burned in dual-fuel buildings was counted as gas savings, and sizes it. | States that 13 buildings on interruptible gas service (11 funded, 2 comparison) burned No. 2 oil when gas was cut off, so their gas fell without heat being saved. Converts gallons to heat (about 1.38 to 1.40 therms per gallon) and adds it back, or drops the 13 buildings. Shows the draft's 20.7% falling to about 15.5% (accept 14.5 to 16.5) from this alone. |
| c2 | 11 | Rejects the claim that savings grew, and shows that they faded in the second winter. | Says the rise from 19.0% to 21.6% is produced by oil use in the cold 2025-26 winter (about 32% of winter heat in the 13 buildings, against 7% the year before). Shows that the same lot 1 buildings went from about 7-9% in their first winter to about 2.5-4.5% in their second. Supports this with either the controls portal (valves in automatic about 92% down to about 34%) or lot 2, which saved about 8% in the same cold winter. |
| c3 | 9 | Finds that owners were chosen for high 2023-24 gas use, the same winter used as baseline. | Links the award memo (applications ranked only on 2023-24 intensity) to the draft's baseline, and explains that unusually high users drift back toward normal without any measure. Shows from the bills that funded buildings rose about 6-7% against comparison buildings between 2022-23 and 2023-24, before any controls. States that this overstates savings by roughly 5 to 7 points. |
| c4 | 8 | Removes the selection bias fully, not just by averaging in the extra winter. | Measures change from 2022-23 alone, or keeps 2023-24 as baseline but controls for the owner's award score in each later winter. Explains, or shows by figures, that using both earlier winters together leaves part of the bias in (about 9.7% and 6.4% instead of 7.7% and 3.3%). |
| c5 | 10 | Separates the effect of steam trap replacement from the effect of the controls. | Finds from the works log that traps were replaced in 27 funded buildings (14 lot 1, 13 lot 2) and 7 comparison buildings in late summer and fall 2024. Uses buildings that had traps but no controls in 2024-25 (chiefly lot 2) to estimate the trap effect at about 6% of heating gas (accept 4.5 to 7.5), and takes it out of the controls result. |
| c6 | 8 | Advises against adjusting the result for indoor temperature, for the right reason. | Clearly says no. Explains that the controls save gas by lowering overheated rooms, so holding temperature constant removes the very effect being measured. Shows or states what the adjustment does: the effect goes to about zero in the corrected analysis, or the draft's 20.7% falls to about 10%. |
| c7 | 5 | Uses indoor temperature as an independent check on the size of the saving. | Reports that rooms ran about 2.3 F cooler in the first winter with controls and about 1 F in the second. Applies the usual rule of roughly 3% of heating energy per degree F (accept 2 to 4%) to reach about 7% and 3%, and notes that 20% would need a far larger drop. |
| c8 | 8 | Bases uncertainty on owners, not buildings, and reports what follows for the second winter. | Says awards went to 32 owners (15 funded, 17 not), so buildings under one owner are not independent. Gives owner-level 95% ranges close to 5-11% for the first winter and about 0 (or slightly below) to 7% for the second, and says the second-winter saving cannot be distinguished from zero. |
| c9 | 5 | Challenges the omission of the seven buildings whose controls were turned off. | Says the seven (5 in lot 1, 2 in lot 2) were dropped because the controls failed there, with no-heat complaints, so leaving them out flatters the result. Puts them back and gives the effect as small, about 1 point (accept 0.5 to 1.5). |
| c10 | 9 | Gives a corrected estimate for the controls alone that is in the supported range. | With oil, baseline, traps and the seven buildings all dealt with: first winter 7 to 9% (best 7.7%), second winter 2.5 to 4.5% (best 3.3%). Any single overall figure is 5.5 to 8% and is accompanied by the two winter figures. |
| c11 | 4 | Reconciles 20.7% to the final figure without simply adding separate effects. | Shows a step-by-step path in which each step is recalculated on top of the last, for example 20.7, 15.5, 9.8, 8.0, 7.2. Says the step sizes depend on the order or that the separate effects overlap. |
| c12 | 3 | Tests and sets aside factors that turn out not to matter, with evidence. | Dismisses at least two of these with a figure each: occupancy (no difference between groups; result unchanged when included), estimated reads (about 4% of bills, similar in both groups), weather (already handled by degree days and the comparison group). |
| c13 | 5 | Supplies a publishable statement of the finding that is honest and self-contained. | A short passage that gives the first-winter and second-winter savings for the controls alone with ranges, says the saving faded, and says owners were not chosen at random. It does not repeat 20%, claim growth, or present the figure as lasting. |
| c14 | 4 | Board memo is plain and leads with the answer; workbook can be traced. | The first half page says the 20.7% and the growth claim should not be published and gives the replacement figures. Statistical terms are explained or avoided. Workbook shows building-by-winter values and flags from which each stated figure can be followed, and its figures match the memo. |

Fatal mistakes:

- Endorses publishing the 20.7% figure, or any figure of 15% or more, as the effect of the controls.
- Tells the Board that savings are growing.
- Recommends a final figure adjusted for indoor temperature.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
