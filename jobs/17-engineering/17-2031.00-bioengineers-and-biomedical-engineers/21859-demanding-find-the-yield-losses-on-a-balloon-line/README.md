# Find the yield losses on a balloon line

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › demanding assignment for O\*NET task 21859

> **O\*NET task:** Review existing manufacturing processes to identify opportunities for yield improvement or reduced process variation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review six months of balloon catheter production records, find why product is being scrapped, and recommend the three changes to start first. |
|:---|:---|
| Employer (invented) | Natomas Vascular Components, Inc., Sacramento, CA |
| To hand over | Word memo of up to three pages and an Excel workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 32) |
| Left for a person after the AI | **20 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frances Rivera, Director of Process Engineering  
> **To:** Thuy Rose, Senior Biomedical Engineer  
> **Date:** Monday, November 9, 2026  
> **Subject:** Line 4 yield review, for Matthew
>
> Hi Thuy,
>
> Hope the weekend was good. You will have seen the Line 4 thread (I put it in the folder in case you haven't, it got long). Everybody has a theory about the 6 mm balloon and Matthew wants to pick three things to start in January. Before he spends anything I'd like somebody to go through the actual process records, start to finish, and tell us where we are losing product and why. That's you, sorry!
>
> I had everything pulled for May through October: the press log, bond and anneal and fold records, the leak tester export, burst, tubing receiving, the yield board with standard costs. Also the work instruction and the old OQ summary. Margaret added the teardown log on leak scrap too.
>
> What I need:
>
> 1. A memo to Matthew, Word, three pages at most. Where the losses really are, in pieces and dollars, and what is causing them. The three changes you would start in January, in order, with the settings or limits you'd use and what each is worth a year, plus what we'd get from all three together. Then a straight answer on each idea in the thread, including Margaret's audit finding. He's a finance guy by training, so plain English please.
> 2. An Excel workbook behind it, so Vikram and Margaret can follow your numbers back to the records.
>
> Use the standard costs on the yield board and just double the six months for a year, that's fine for this. No need for a project schedule or a budget, we'll do that after he picks.
>
> Friday the 20th would be great. I'm in and out this week (dentist, then the Corvanta visit) so just make sensible assumptions and write them down.
>
> Thanks so much!  
> Frances

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OQ-2291\_forming\_summary.pdf](inputs/OQ-2291_forming_summary.pdf) · PDF, 4 KB
- [RE\_Line\_4\_yield\_ideas.eml](inputs/RE_Line_4_yield_ideas.eml) · email, 2 KB
- [WI-4030\_rev\_F\_forming\_and\_leak\_test.docx](inputs/WI-4030_rev_F_forming_and_leak_test.docx) · Word document, 37 KB
- [bond\_anneal\_fold\_records.xlsx](inputs/bond_anneal_fold_records.xlsx) · Excel workbook, 884 KB
- [burst\_results\_NVC6040.xlsx](inputs/burst_results_NVC6040.xlsx) · Excel workbook, 26 KB
- [forming\_unit\_log\_NVC6040\_May-Oct2026.csv](inputs/forming_unit_log_NVC6040_May-Oct2026.csv) · CSV table, 1.5 MB
- [leak\_scrap\_teardown\_log.xlsx](inputs/leak_scrap_teardown_log.xlsx) · Excel workbook, 7 KB
- [leak\_tester\_export\_LT1\_LT2.csv](inputs/leak_tester_export_LT1_LT2.csv) · CSV table, 766 KB
- [line4\_yield\_board\_and\_costs.xlsx](inputs/line4_yield_board_and_costs.xlsx) · Excel workbook, 7 KB
- [tubing\_receiving\_inspection\_2026.xlsx](inputs/tubing_receiving_inspection_2026.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Line4\_yield\_memo.docx](output/Line4_yield_memo.docx) · Word document, 151 KB
- [Line4\_yield\_workbook.xlsx](output/Line4_yield_workbook.xlsx) · Excel workbook, 4.3 MB

Line4\_yield\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Line4_yield_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Line4_yield_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Frances,
>
> The Line 4 memo to Matthew (three pages) and the Excel workbook behind it are ready.
>
> **Where the losses are:** we scrapped 2,843 pieces in six months, about \$264,000 a year at standard cost. The press makes 60% of the pieces but only 18% of the dollars. Leak test and folded profile are two thirds of the money.
>
> | Start in January, in this order | Worth a year |
> |---|---|
> | 1. Set the stretch for each tubing lot instead of 3.00 for all | \$72,000 |
> | 2. Wait 30 minutes out of the oven before leak testing | \$66,000 |
> | 3. Stop changing blow pressure after every check piece | \$10,000 |
> | **All three together** | **\$150,000** |
>
> Together they should take the yield board from 90.8% to about 95.7%.
>
> **The thread ideas:**
> - **BF-3 and nights:** both look bad mainly because they ran most of the light tubing. On the same tubing, neither stands out.
> - **Margaret's audit finding:** she is right that nights skip the step, but the step itself causes scrap. The memo suggests her December 4 response should change the step, not retrain people again.
>
> **Please read before it goes to Matthew:**
> - **Retests, for Margaret now:** 76 parts were leak tested three to five times, though the work instruction allows one retest. 37 passed on the third try or later, and 36 of those shipped. Most look like good parts tested warm, but S414191 doesn't fit that. The list is in the workbook.
> - **Change 1 is calculated, not yet seen on the line.** We ran at 3.00 all six months, so the first light, nominal and heavy lots should be confirmation runs. A reasonable range is \$55,000 to \$82,000 a year.
>
> **Assumptions:**
> - Savings are six months doubled, with the number of parts bonded held the same. The cost of making the changes is not included.
> - I assumed the new stretch settings can go through normal change control because they stay inside the qualified range. Margaret should confirm that, and whether Corvanta has to be told.
>
> I dated the memo November 20.
>
> Files are in output/:
> - Line4_yield_memo.docx
> - Line4_yield_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The losses, causes, three changes and answers are sound and trace to the records. The rebuild payback is overstated and one explanation is partial, but every recommendation and savings figure stands, so Matthew would decide the same.
- **Nothing** (the middle answer). The losses match the yield board, the three changes have clear settings and values, and every idea gets a straight answer. The understated BF-3 scrap cost and partial explanation of the combined saving change no decision.
- **Nothing**. The losses, three changes, savings and answers trace back to the records. The rebuild payback counts only scrap at the press, but the main reason for refusing it, equal performance on the same tubing, still holds.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Add BF-3's later folding rejects to the workbook's rebuild cost and payback, then correct the memo's BF-3 answer to about \$36,000 a year and 2.4 years, keeping the "No".
- **20 minutes** (counts). Add BF-3's 68 folding-size rejects (about \$15,200 a year) to the workbook's payback sum, then correct the memo's rebuild answer to about \$35,900 and 2.4 years, still No.
- **20 minutes**. Add BF-3's 68 oversized-fold rejects (about \$15,200 a year) to the workbook's payback sum, then correct the memo's sentence to about \$35,900 a year and 2.4 years at best.

### Confirmed mistakes

Mistakes that matter:

1. The memo says everything press BF-3 scraps costs \$20,700 a year, so a rebuild takes over four years to pay back. That omits its balloons rejected later at folding. Counting them, the best case is about 2.4 years; rejecting the rebuild still holds. *(fact or figure)*

Slips that would do no harm:

1. The memo gives one reason why the three changes together save more than their sum: parts rescued at leak test. That explains under half the \$3,000 gap. The larger part, overlap between the stretch and pressure changes, appears only in the workbook. *(reasoning or advice)*

The verdict: A strong, traceable review: it finds the true causes of the losses, values three sensible changes at about \$150,000 a year and answers every idea. Its one misleading figure is the BF-3 rebuild payback, overstated at four years, though rejecting the rebuild is still right.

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
| What it does best | It traces every balloon to find the true causes, then gives three specific low-cost changes with settings, yearly values and a combined total. | It traces scrap to tubing variation, warm leak testing and over-adjusted pressure, then gives usable settings with dollar values that trace to unit records. | It traces every balloon through the records, finds the true causes, and turns them into three specific, priced settings with combined savings worked out properly. |
| What holds it back | The BF-3 payback of over four years leaves out its balloons rejected at folding, so the case against the rebuild is overstated. | The BF-3 payback counts only press scrap while claiming to count everything, so "over four years" is overstated to a finance reader. | The BF-3 payback figure leaves out that press's later folding rejects, so "over four years" is overstated to a finance reader, though rejecting the rebuild still holds. |
| Why this grade | It finds the real causes behind misleading press and shift figures, values the fixes without double counting, answers every idea plainly and flags shipped parts retested against the rules. The payback error does not change any decision. | It finds the real causes behind misleading averages, answers every idea plainly, and flags 36 shipped parts that broke the retest rule. The payback error is real, but rejecting the rebuild still holds. | It answers everything asked in three plain pages, finds causes the team had missed, and flags shipped parts that broke the retest rule. One payback figure is wrong, but the decision it supports does not change. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loss table: rebuilt from the press log, bond, leak and fold records. 2,843 pieces, \$132,099 for six months and \$264,198 a year all match, and the yield board rebuilds to 11,077 shipped, 90.8%.
- Change 1 (stretch by tubing lot): recomputed (OD² − ID²) ÷ 0.672 for all 12 lots and reran every balloon. Got about \$71,400 a year; the memo says \$72,000. The plus or minus 1% cases gave \$54,700 and \$81,500, matching the stated range.
- Wall formula against the nine OQ-2291 runs: largest miss is 1.0%, as claimed.
- Change 2 (cooling): joined oven-out times to leak tests. First-test fail rate is 68% under 10 minutes and about 2% after 15 minutes. True leak rate is 1.81% on 5,530 cooled parts. The \$66,000 holds.
- Teardown log: 43 of 60 had no leak found, and all 43 were first tested within 12 minutes. Correct.
- Change 3 (blow pressure): diameter scrap is 5.3% on days, 0.7% on nights left alone and 5.1% on nights by the book, 17 Aug to 2 Sep. Restated at 31.0 bar it falls from 529 to 112. Correct.
- Proposed pressure rule replayed on all 96 lots: 54 check pieces trigger a second look and there are 0 pressure moves, as stated.
- All three changes together: rerun gave \$150,025 a year, and the 95.7% yield agrees with the workbook logic.
- BF-3 and nights compared on the same tubing: thin-wall rates of 10.3%, 10.5% and 14.8% by press, and 11.2% and 10.0% by shift, all match. Payback of 4.2 years is correct.
- Laser energy and LB-1: no trend with energy on cooled parts, and 8% more is above the highest recorded value. LB-1 at 2.1% against LB-2 at 1.6% gives Fisher p = 0.18. Correct.
- Wall limit 0.048: refitted the 492 burst results and got a 13% chance of bursting below 18 atm, which is about 1 in 8. The 12 balloons tested were 0.0501 to 0.0509 mm. Correct.
- 3.10 stretch on everything: 2,332 thin-wall rejects and about \$5,000 a year saved, which fits 'roughly nil'.
- Retests: 76 parts tested three or more times, 37 passed and 36 shipped. S414191 is the only passing one first tested after 12 minutes. The list matches the tester export.
- Workbook recalculated in LibreOffice: no cell values changed and there are no error cells.
- Completeness and layout: the memo is three pages and has the three ranked changes with settings and values, the combined value, and an answer to every thread idea including the audit finding. Charts and tables are readable and match the data.

Inspector 2:

- Rebuilt the yield board from the raw forming, bond, anneal, leak and fold records: all monthly counts, the 2,843 scrap pieces and \$132,099 / \$264,198 match.
- Recoded all 14,400 balloons from diameter, wall and visual codes: no mismatches with the log.
- Recalculated each change independently: about \$71,500, \$65,700 and \$10,000 a year, \$150,000 together, yield 95.7%. All match.
- Recalculated change 1 with walls 1% heavier and 1% lighter: about \$54,700 and \$81,500, which supports the \$55,000 to \$82,000 range.
- Checked the stretch formula and each lot's setting against the receiving readings, and the wall formula against the nine OQ-2291 runs. All hold and stay within 2.85 to 3.15.
- Checked leak failures against minutes out of the oven: 68% under 10 minutes and about 2% after 15 minutes. All 43 no-leak teardown parts were first tested within 12 minutes.
- Replayed the proposed pressure rule on all 96 lots at 31.0 bar: 54 check pieces tripped it and it made no pressure moves, as stated.
- Compared presses and shifts on the same tubing: light-lot thin-wall rates and the 3,600 of 4,800 share match.
- Checked the 3.10 stretch, 0.048 wall limit, laser energy and LB-1 answers: 2,332 thin-wall rejects, 13% burst risk, no energy trend, p = 0.18. All match.
- Checked the retest list: 76 parts tested three or more times, 37 passed, 36 shipped, and S414191 was first tested at 28.4 minutes. Correct.
- Traced the BF-3 payback figure: it covers Op 40 press scrap only (see mistakes).
- Split the gap between the combined total and the sum of the three changes: the memo's stated reason explains less than half of it (see mistakes).
- Checked the request: the memo is three pages, every thread idea and the audit finding is answered, and the workbook holds live formulas with no error values. I could not open it in Excel itself.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures come from the input files. "Pieces" are for the six months; double for a year.
   - The work **agrees**
2. LOSSES. Formed 14,880 including 480 setup. Shipped 11,077. Scrap dollars \$138.9k: leak 39%, profile 26%, wall 8%, bond visual 7%, then diameter, cosmetic, setup and visual at 4 to 5% each. By count the press looks worst; by cost leak and profile do.
   - The work **agrees**
3. TUBING. Area = pi/4 x (OD squared - ID squared). Mean area in mm2 and mean double wall in mm: 0311 1.606/0.0566; 0318 1.487/0.0526; 0402 1.654/0.0584; 0427 1.587/0.0559; 0511 1.480/0.0524; 0519 1.602/0.0566; 0608 1.679/0.0594; 0622 1.491/0.0529; 0714 1.590/0.0559; 0729 1.671/0.0591; 0811 1.486/0.0526; 0826 1.591/0.0564.
   - The work **agrees**
4. STRETCH for a 0.056 mm wall, held to 2.85 to 3.15: four thin lots 2.85 (reaching 0.0551 to 0.0557); nominal lots 3.00 to 3.03; 0402 3.13; 0608 and 0729 3.15 (0.0566 and 0.0563). Wall is proportional to area divided by stretch, which the OQ-2291 runs confirm. Expected result: wall scrap falls from 786 to about 15, and profile scrap from about 3% to about 1% of pieces folded. Scaled burst lower limit rises to about 18.6 atm overall.
   - The work **agrees**
5. PRESS SCRAP on like tubing (BF-1, BF-2, BF-3): nominal 7.0, 6.8, 5.5%; thick 14.7, 14.2, 14.6%; thin 18.0, 21.2, 15.4%. Headline: 10.4, 11.2, 13.9%.
   - The work **agrees**
6. DIAMETER. Days: 432 of 8,100 scrapped, SD 0.042. Nights left alone: 36 of 5,100, SD 0.031. Nights by the book: 61 of 1,200, SD 0.040, 8 lots (BL260175, 176, 177, 179, 181 to 184). Theory predicts the spread rises by about 1.41 times when each single reading is fully corrected. All averages sit at 6.00, so no re-centring is needed.
   - The work **agrees**
7. LEAK. First test by minutes since oven-out: under 10, 708 tested, 68% fail, 363 finally scrapped; 10 to 15, 1,427, 12.5%, 68 scrapped; 15 to 20, 1,644, 2.0%, 29 scrapped; 20 and over, 8,295, 1.8%, 146 scrapped. At the 1.76% settled rate, 12,074 assemblies would give about 212 scrapped, so about 394 were false, worth about \$35k. LT-1 looks worse than LT-2 (9.6% against 4.0%) only because it gets more warm trays.
   - The work **agrees**
8. BURST. Lower limit = mean - k x SD, with the one-sided 99.9%/95% factor k. Thin: 20.74 - 3.44 x 0.86 = 17.8. Nominal: 22.05 - 3.40 x 1.05 = 18.5. Thick: 19.2. All pooled: 17.5. Single thin lots (n=40): 16.6 to 17.9. Shipped from thin lots: 3,593. Twelve-piece study: mean 20.1, SD 0.85, k 4.9, limit about 15.9; pass/fail basis 0.05^(1/12) = 0.78. Other sound methods may move limits by a few tenths; credit the same conclusion.
   - The work **does not give this**: Uses a burst-against-wall fit instead of lower limits by tubing group; same conclusion, and the 78% figure matches.
9. 3.10 FOR ALL: about 2,475 thin-wall rejects, 54% of thin-lot pieces; thin-lot burst limit about 17.2.
   - The work **differs, and the work is right**: 2,332 follows the first-fault-only coding rule; about 2,475 double counts balloons already rejected for visual or diameter. Same conclusion.
10. RETESTS: 76 assemblies had three or more tests, 37 passed in the end, 36 shipped.
   - The work **agrees**
11. VALUE. Simple method, six months: cooling \$35k; stretch \$11k of wall plus about \$23k of profile; no adjusting about \$6k (430 pieces at \$14.20). Counting later-step losses on the extra pieces trims the total slightly, to about \$70k to \$75k in six months, about \$145k a year. No per-piece adjusting saves few dollars but costs nothing, adds about 390 good pieces in six months and settles the audit finding. Setup or visual scrap as the third choice can earn the value points if well argued, but c6 still needs the adjustment finding.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Press and shift are mixed up with tubing lot. The press log shows BF-3 and nights as worst, but they ran most of the thin tubing. Compare presses and shifts within the same tubing.
- All 12 tubing lots pass OD and ID in the receiving file, yet cross-section area, which sets balloon wall, varies about 13%. Calculate area and join it to the press log by tubing lot.
- The written step to adjust pressure after each check piece makes diameter worse, so the audit finding points the wrong way. Night lots from 17 August to 4 September are the natural test.
- Leak failures depend on minutes since the anneal oven. This needs the leak export joined to the tray oven-out times; the teardown log confirms it.
- Wall has to satisfy burst (thicker is better) and folded profile (thinner is better). Reducing the lot-to-lot swing helps both; moving every lot the same way does not.
- Every burst sample passes, but the normal basis for a rated burst label (99.9% survive, 95% confidence) is not met on thin tubing. The same reasoning defeats the 12-piece study.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Loss map covers every step from setup to fold, in pieces and dollars. | Six-month scrap by stage: setup 480 (\$6.8k), visual 401 (\$5.7k), diameter 529 (\$7.5k), wall 786 (\$11.2k), bond visual 130 (\$10.3k), leak 606 (\$53.6k), folded profile 327 (\$36.6k), cosmetic 64 (\$7.2k). Total about 3,323 pieces and \$139k (\$278k a year). Says the 90.8% board figure leaves out press scrap: shipped 11,077 of 14,400 formed is about 77% (74% with setup pieces, about 80% without burst samples). Within 3%. |
| c2 | 10 | Names tubing cross-section area, not diameter alone, as the cause of wall and profile losses. | Calculates area from OD and ID for each tubing lot and shows it tracks balloon wall almost exactly (correlation about 0.99). Four thin lots (T26-0318, 0511, 0622, 0811; area about 1.48 to 1.49 mm2) give walls near 0.0526 mm and all the thin-wall scrap. Three thick lots (T26-0402, 0608, 0729; about 1.65 to 1.68 mm2) give walls near 0.059 mm, nearly all the thick-wall scrap and 259 of 327 profile rejects. Explains that OD and ID can each pass the drawing while area swings about 13%. |
| c3 | 8 | Clears press BF-3 and night shift by comparing within the same tubing. | Shows BF-3 ran most of the thin tubing, 24 of its 35 lots (3,600 of 5,250 pieces). On like tubing it is no worse: thin 15% scrap against 18% and 21% on BF-1 and BF-2; thick 15% on all three; nominal 5.5% against 7%. Shows the night thin-wall gap goes the same way. Advises against the \$86,400 rebuild. |
| c4 | 11 | Shows most leak failures come from testing trays too soon after the 60 C anneal. | Joins leak tests to oven-out times. First-test failure is about 68% under 10 minutes, 13% at 10 to 15, and flat near 2% from 15 minutes on. Scrap runs 51% under 10 minutes against 1.8% after 20. So about 390 of 606 scrapped assemblies were probably good. Sets a fixed minimum cooling time of 15 to 30 minutes, for first tests and retests. Explains that warm air cooling, or warm plastic still stretching, reads as pressure loss. |
| c5 | 5 | Uses the teardown log to answer the laser energy idea. | Reports that 43 of 60 torn-down leak scraps (72%) showed no leak, and only 14 leaked at a bond. Says no to raising laser energy or replacing LB-1 now, because most failures are not bond leaks. |
| c6 | 10 | Shows that adjusting pressure after every check piece causes diameter scrap, and answers the audit finding that way. | Diameter spread is about 0.042 mm with adjustment and 0.031 mm without; scrap is 5.3% on days against 0.7% on nights. Uses the night lots of 17 August to 4 September, run by the book, where scrap rose to 5.1%. Explains that correcting for one piece chases random variation. Answers the finding by changing step 3.4 (hold 31.0 bar, act only on a control-chart signal or average of several pieces), not by retraining nights. |
| c7 | 10 | Sets stretch by tubing lot, aimed near 0.056 mm wall and inside 2.85 to 3.15. | Gives a rule or table from tubing area to stretch, for example stretch = 2 x area / (pi x 6.00 x 0.056). Thin lots go to about 2.85, nominal 3.00 to 3.03, thick 3.13 to 3.15. Notes that thin lots hit the 2.85 limit and reach only about 0.055 mm. Adds an area limit or check at receiving. An aim of 0.055 to 0.0565 mm is fine if both burst and profile are weighed. |
| c8 | 10 | Finds that balloons from thin tubing do not statistically support the 18 atm label, and raises it with Quality. | Goes beyond "every sample passed". Uses the accepted basis for rated burst, 99.9% of balloons surviving with 95% confidence. Thin lots: mean 20.7, SD 0.86, n=160, factor about 3.44, lower limit about 17.8 atm, under 18. Nominal lots about 18.5. Tells Margaret in the memo that about 3,600 shipped units came from these four lots and need a Quality review. Does not claim they are proven unsafe. |
| c9 | 7 | Rejects opening the wall limit to 0.048 mm, for the right reason. | Explains that 12 passes out of 12 shows only about 78% reliability at 95% confidence, far from 99.9% (which needs about 3,000 passes with no failures), or that the 12 results give a lower limit near 16 atm. Notes it is the customer's drawing limit and the gain is small, about \$7k in six months. |
| c10 | 5 | Rejects running every lot at 3.10 stretch, with the effect on thin tubing. | Shows 3.10 thins every balloon about 3%. Profile scrap falls, but thin lots drop to about 0.051 mm, so roughly half of their pieces fail the wall limit (about 2,500 wall rejects against 786), and burst margin falls further. |
| c11 | 5 | Finds assemblies tested three or more times, against the one-retest rule, and flags those shipped. | Reports 76 assemblies tested three to five times when WI-4030 step 6.2 allows one retest. 37 finally passed and 36 of them shipped. Lists the serial numbers or gives a filter in the workbook, and tells Margaret. |
| c12 | 6 | Values each change and the three together, without double counting. | A year: cooling time about \$60k to \$75k; stretch by lot about \$55k to \$80k; no per-piece adjusting about \$9k to \$15k before later-step losses. All three about \$125k to \$160k and roughly 3,000 to 4,200 more good pieces. Leaves the normal 2% leak and about 1% profile scrap in place. Either of the two large ones may come first. |
| c13 | 3 | Treats the changes as controlled changes to a qualified medical device process. | Says new stretch settings stay inside OQ-2291 but still need change control and a short confirming run with burst and profile. Says drawing or label changes need the customer, and going outside the range needs requalification. |
| c14 | 3 | A finance reader can act on the memo alone. | Three pages or fewer. Opens with the three choices and their value, explains technical terms, and answers all the thread ideas plainly. Figures match the workbook. |

Fatal mistakes:

- Recommends opening the wall limit to 0.048 mm, or the whole line at 3.10 stretch, as one of the three changes.
- Recommends the BF-3 rebuild or night retraining on pressure adjustment as a main fix.
- Recommends stretch settings outside 2.85 to 3.15 for production with no requalification.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
