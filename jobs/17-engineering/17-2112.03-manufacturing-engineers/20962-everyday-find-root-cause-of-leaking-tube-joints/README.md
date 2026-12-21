# Find root cause of leaking tube joints

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Manufacturing Engineers](../README.md) › everyday assignment for O\*NET task 20962

> **O\*NET task:** Determine root causes of failures or recommend changes in designs, tolerances, or processing methods, using statistical procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from shop and test records why rolled cooler tube joints leaked, then complete the customer's corrective action form with cause, limits and disposition. |
|:---|:---|
| Employer (invented) | Osage Bend Cooler Works, Tulsa, OK |
| To hand over | Completed corrective action form (Word) and analysis workbook (Excel) |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **50 minutes**, so 95.4% of a person's time is saved (three judges: 50 minutes, 50 minutes, 70 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Michelle Henderson, Supplier Quality, Cimarron Ridge Compression  
> **To:** keisha.rogers@osagebendcooler.com  
> **Cc:** beverly.lee@osagebendcooler.com, otis.ray@osagebendcooler.com  
> **Date:** Monday, November 16, 2026  
> **Subject:** CR-SCAR-26-031, leaking tube joints, response due Friday
>
> Keisha,
>
> 44 rolled joints leaked on 10 of the 26 sections you shipped us on PO 41877. All 26 passed your hydro. I need the SCAR closed out properly, not "operator retrained."
>
> Attached:
>
> - our SCAR form (section 1 is filled in)
> - our run test and leak log
> - your gauge records, expander tool log, WI-14, header drawing and tube certs, as Beverly sent them to me last week, so we're all on the same set
>
> Send back by Friday:
>
> 1. The SCAR form, completed, in Word.
> 2. One Excel workbook with the analysis behind it, laid out so Adam Rahman in our engineering group can follow it and check the numbers.
>
> What I need to see:
>
> - The root cause, proven with the data. Also why your gauging passed these headers.
> - My yard blames your evening shift. Adam suspects the tube heats, or oversize holes. Rule each one in or out with numbers. Same for anything else you think we'd ask about.
> - The fix, with actual limits. If you're changing a setting, an interval, a tolerance or an acceptance check, give me the number and show how you got it. Tell me what joint quality to expect afterward.
> - What to do with all 26 sections, header by header. They're all in my yard, and I want to know about the 16 that passed as well as the 10 that didn't. Packages don't ship until I have that list.
>
> The next release is 12 more sections of the same model, and you start rolling December 1. The fix has to be in place by then, and I'll use those 12 to verify it.
>
> Put Beverly down as the supplier sign-off. She'll sign once she's read it.
>
> Michelle Henderson  
> Supplier Quality, Cimarron Ridge Compression  
> Catoosa, OK

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-SCAR-26-031\_form.docx](inputs/CR-SCAR-26-031_form.docx) · Word document, 38 KB
- [CRC\_run\_test\_leak\_log\_PO41877.xlsx](inputs/CRC_run_test_leak_log_PO41877.xlsx) · Excel workbook, 9 KB
- [OBC\_drawing\_4R28-H1.pdf](inputs/OBC_drawing_4R28-H1.pdf) · PDF, 12 KB
- [OBC\_expander\_tool\_log\_2H2026.xlsx](inputs/OBC_expander_tool_log_2H2026.xlsx) · Excel workbook, 10 KB
- [OBC\_gauge\_records\_SO-6120.xlsx](inputs/OBC_gauge_records_SO-6120.xlsx) · Excel workbook, 30 KB
- [Tube\_certs\_SO-6120.pdf](inputs/Tube_certs_SO-6120.pdf) · PDF, 7 KB
- [WI-14\_RevD\_tube\_rolling.pdf](inputs/WI-14_RevD_tube_rolling.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CR-SCAR-26-031\_analysis.xlsx](output/CR-SCAR-26-031_analysis.xlsx) · Excel workbook, 730 KB
- [CR-SCAR-26-031\_response.docx](output/CR-SCAR-26-031_response.docx) · Word document, 151 KB

CR-SCAR-26-031\_response.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CR-SCAR-26-031_response.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CR-SCAR-26-031_response.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Michelle,
>
> The completed SCAR form and the analysis workbook for Adam are ready. Beverly is named as the supplier sign-off; the date is blank until she has read it.
>
> **Your 26 sections**
> - **Release six:** 4471 to 4476 (packages CRC-2207, 2208 and 2209).
> - **Hold twenty:** 4477 to 4496. Of their 40 headers, 28 need every joint re-rolled.
> - **Ten of the held sections passed your run test.** Their joints are light and have not leaked yet. The header-by-header list is in section 3 of the form.
>
> **Root cause:** Our expander rolls were worn, and our work instruction sets no limit on their use. A new roll set gives about 7.2% wall reduction, then loses about 0.95 points per 1,000 joints. Your drawing limit is 5 to 8%. Nothing leaked until a set had made 1,882 joints. Fitting a new set brought wall reduction straight back, with the same motor and dial setting.
>
> **Why gauging passed them:** We accepted on finished tube ID, and that range lets through about 1.7 to 10.9%. Of 312 gauged joints, 46 were below 5%, and all 46 were marked acceptable.
>
> **Evening shift, tube heats and oversize holes are all ruled out.** Evening leaked more because it had more of the worn sets. At the same wear it leaked slightly less than day.
>
> **The fix**
> - Change rolls at 800 joints.
> - Accept on calculated wall reduction: each gauged joint 5.0 to 8.0%, and each header averaging at least 6.0%.
> - Roll trial joints at every roll set change.
> - We expect about 99% of joints in range and no leaks.
>
> **Verification:** Zero leaks on the next 12 sections would not prove the fix, because new rolls would probably pass that many joints anyway. We propose closing on 312 gauged joints plus zero leaks.
>
> **Still open**
> 1. **Re-rolling is unproven.** We have no re-roll data, so two headers go first as a trial. If either fails, we stop and bring you a re-tube plan.
> 2. **Roll sets.** We need four new sets for the December 1 start and four for the re-roll. I have not confirmed stock or delivery.
> 3. **Owners and dates** in section 7 are proposed. Beverly and Otis still need to confirm them.
> 4. **Why worn rolls give lighter joints** is our best explanation, not yet measured. The link to roll use is proven.
>
> **Questions for Adam**
> 1. Can 4484-A, joint 3-20, be used as is? It reads 8.03%, which is within gauge resolution of the limit.
> 2. How should joints from 8.0 to 8.6% be handled? We expect about 21 in the next release, and will hold any we find until he answers. We need this before December 1.
>
> Files are in output/:
> - CR-SCAR-26-031_response.docx
> - CR-SCAR-26-031_analysis.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 4 | 2 |
| Without it | 45 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The cause, the ruled-out suspects, the new limits and the section-by-section list are sound and well proven. But the repair check would pass joints nobody re-rolled, and the review of other orders leaves some out without saying so.
  - Rewrite the check for the 106 other joints in each re-rolled header: measure the bore before and after re-rolling, and set a minimum change and an upper limit. (25 minutes)
  - Add the six other customer orders rolled on tools already in use when the log began to the review list, stating that their wear is unknown. (10 minutes)
- **45 minutes** (counts). The cause, the new limits and the section-by-section list are sound and well proven. But the check meant to catch joints missed during repair would pass most untouched ones, and six possibly affected orders go unmentioned.
  - Replace the acceptance check for the 106 unmeasured joints in each re-rolled header: measure each bore before and after, require growth, and set an upper limit against over-rolling. (35 minutes)
  - Add to the review of other customers' orders the six rolled on older tools whose earlier wear is unknown, and say why. (10 minutes)
- **50 minutes**. The cause, the header-by-header list and the new limits are sound and well proven. But the check on repaired joints would pass many that were never touched, and six possibly affected orders are left out of the review.
  - Replace the acceptance check for the 106 ungauged joints in each re-rolled header: measure the bore before and after re-rolling, and set a minimum growth and an upper limit. (40 minutes)
  - Add the six earlier orders, rolled on tool sets of unknown wear, to the list of other customers' orders to be reviewed. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The form accepts 106 of 112 joints in each re-rolled header if the bore grew 0.023 in., saying this finds missed joints. Three-quarters of gauged joints there already pass untouched, and over-rolling is not limited. Compare bore before and after re-rolling. *(reasoning or advice)*
2. The review of other customers' orders names only seven. It omits six orders rolled on tool sets already in use before the log begins, whose true wear is unknown. Those orders should be reviewed too, or named as unknown. *(missing)*
3. The workbook says changing a yellow limit updates every sheet. Changing the roll-life limit leaves the predicted joint quality stuck at the 800-joint figures, so an engineer testing another limit reads wrong results. The figures as delivered are correct. *(does not work)*

The verdict: The work proves worn rolling tools caused the leaks, rules out the other suspects with sound numbers, and gives a clear header-by-header list and firm limits. Its main flaw is a re-roll acceptance check that would pass most joints even if they were skipped.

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
| What it does best | It proves roll-set wear caused the leaks, shows why gauging missed it, and gives a reasoned release or re-roll decision for all 52 headers. | It proves roll-set wear caused the leaks using the shop's own records, then turns that into numeric limits and a header-by-header disposition. | It proves roll-set wear caused the leaks, rules out shift, heats and holes with numbers, and gives a clear release-or-hold call for every header. |
| What holds it back | The acceptance check for 106 of 112 re-rolled joints per header would pass many joints nobody touched, and it sets no upper limit on over-rolling. | The re-roll acceptance check for 106 of 112 joints per header would pass many untouched joints, so it cannot confirm the rework was done. | The re-roll check on 106 of 112 joints per header would not catch missed joints, because most already pass it untouched. |
| Why this grade | It answers every question with checkable numbers, flags ten sections that passed testing but are still suspect, and sets usable limits. The weak re-roll check and six unlisted orders need fixing, but most professionals would deliver less. | It answers every question with checked numbers, holds ten sections that passed but are weak, and admits a leak-free trial proves little. The weak re-roll check and six unlisted orders need fixing, but most professionals would deliver less. | It answers every question with checkable numbers, sets justified limits and warns that zero leaks alone won't prove the fix. The weak re-roll check and incomplete list of other orders need correcting, but are easily fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The cause, the header-by-header list and the new limits are well proven and usable. But the repair check for 28 headers would pass joints that were skipped or over-squeezed, so repaired units could be wrongly accepted.
  - Rewrite the re-roll acceptance check for the 106 ungauged joints per header: measure each before and after rolling, prove none was skipped, and add an upper size limit. (50 minutes)
- **50 minutes** (counts). The cause, the limits and the section-by-section list are sound and well proven. But the acceptance check for repaired headers would pass joints that were skipped or over-squeezed, and the customer would rely on it.
  - Rewrite the re-roll check for the 106 ungauged joints per header, so it proves each was re-rolled and sets an upper limit against over-squeezing, in form and workbook. (40 minutes)
  - Add the older orders rolled on tool sets with unknown earlier use to the list of other orders to review, or state that gap. (10 minutes)
- **70 minutes**. The cause, the new limits and the header-by-header list are well proven and usable. But the repair check for 28 headers would pass joints nobody re-rolled or that were squeezed too far, so it needs correcting before sending.
  - Rewrite the repair check for the 106 unmeasured joints per header: measure each before and after re-rolling, so skipped joints show up, and set an upper limit against over-squeezing. (50 minutes)
  - Correct the claim that all 21 expected over-limit joints will be held; only about two would be measured, so Cimarron Ridge's engineer must decide about the unseen ones. (10 minutes)
  - Add the orders rolled on the three older tool sets with unknown earlier use to the review list, or state that gap on the form. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For 106 of 112 joints in each re-rolled header, the form accepts 0.023 in. of tube growth and says this finds missed joints. About 75% of gauged joints on those headers already pass before re-rolling, so skipped joints would be accepted. *(reasoning or advice)*
2. The re-roll check on those 106 joints has a minimum but no maximum. Joints squeezed past the drawing's 8% limit would be accepted, a real risk because many already sound joints are being rolled again. *(missing)*
3. The workbook says changing a yellow limit updates every sheet. Changing the 800-joint roll life leaves the expected-quality results on Verify and Summary at the 800 answer, so a reviewer testing another limit gets wrong figures without warning. *(does not work)*
4. The form expects 21 joints above 8% in the next release and says each one is held. Only 312 of 2,688 joints are gauged, so about 2 would be found and the rest would ship unnoticed. *(reasoning or advice)*

Slips that would do no harm:

1. The form lists seven other orders to review as if complete. Three older roll sets had unknown use before the log began, as the workbook admits, so orders rolled on them should be added or the gap stated. *(missing)*
2. The form says the new gauging rule would have held 23 headers. Its own 5 to 8% rule gives 24, because 4484-A has a joint at 8.03%; the workbook's pass/fail column tests only the low side. *(fact or figure)*

The verdict: The root cause, the causes ruled out, the new limits and the header-by-header list are sound and well proven. The check for re-rolled joints is not: it would pass joints nobody re-rolled and has no upper limit, so fix it before rework starts.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It proves roll wear caused the leaks, using the supplier's own records, and turns that into firm limits and a header-by-header release list. | It proves roll wear caused the light joints, using all 312 gauge records, and turns that into a clear release-or-hold call for every header. | It proves roll wear caused the leaks, tests every rival cause with numbers, and gives a justified decision for all 52 headers. |
| What holds it back | The acceptance check for most re-rolled joints would pass skipped joints and sets no upper limit, so over-rolled joints could get through. | The re-roll check on 106 of 112 joints per header cannot reliably show a joint was re-rolled, and has no upper limit. | The check for 106 of 112 re-rolled joints per header would miss skipped joints and has no upper limit against over-rolling. |
| Why this grade | Root cause, inspection failure, ruled-out suspects, limits and the 26-section list are all proven and usable. The re-roll check needs tightening, but trial headers, gauged joints and leak tests limit the harm. Most professionals would deliver less. | Cause, missed inspection, rival explanations, limits and the 26-section list are all backed by checkable numbers. The re-roll acceptance check needs tightening, but most experienced engineers would leave larger gaps than that. | The cause, the inspection failure, the new limits and the release list are sound and usable now. The re-roll check needs tightening, but trial headers come first, and most professionals would deliver less proof and less candour. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt roll-set joint counts from the tool log and wall reduction for all 312 gauged joints: intercept 7.18%, slope -0.949 per 1,000, R squared 0.745, sd 0.45, 46 joints below 5%, 1 above 8%. All match.
- Placed all 44 leaks on the roll-set count: first leak at 1,882; 4,522 joints before it with none, 1,302 joints from there on with 44. Matches.
- Recomputed all 52 header rows (count range, average, lowest, estimated light joints, leaks, disposition): 6 sections release, 20 hold, 28 headers re-roll, 886 estimated light joints. All match.
- Checked the shift, heat, hole size and motor comparisons and the new-set recovery tests by independent regression and counts: conclusions and quoted figures hold.
- Checked the 800-joint limit, 6.0% average, trial-joint band, roll-set quantities, sample size of 312 and the expected-quality figures: they follow from the fit.
- Checked drawing, WI-14, tube cert and tool-log quotations, the seven other orders past 800 joints, and packages and serial numbers: correct.
- Applied the 0.023 in. ID-growth re-roll check to the existing, un-re-rolled gauge readings on the 28 headers: 126 of 168 already pass, so it fails its stated purpose.
- Changed the set limit cell to 1,600 and recalculated the workbook: expected quality on Verify and Summary did not move.
- Viewed all six pages of the response form: readable, no overlaps, chart matches the data.

Inspector 2:

- Rebuilt wall reduction for all 312 gauged joints and the joint count per roll set from the tool log: intercept 7.178%, slope -0.949 points per 1,000, sd 0.4495, R squared 0.745 (0.929 on headers). All match.
- Compared the Gauge and Tool log sheets cell by cell with the input files: no differences. No error cells in the workbook.
- Recomputed first leak at count 1,882, the 46 joints below 5%, the one joint above 8% (4484-A 3-20, 8.03%) and the four gauged leakers. All match.
- Re-derived all 52 header dispositions (28 re-roll, 24 leave as is; 6 sections released, 20 held), averages, minimums and counts. All match.
- Checked shift, heat, motor, hole and header A/B effects with single-factor models and compared them with the workbook's multi-factor models. The conclusions hold.
- Checked the 800 joint limit, 6.0% average, trial range, 99.2% in range, 21 joints above 8%, 312 sample size and 0.15% leak bound. The arithmetic is right.
- Checked the ACC range equivalent (1.7 to 10.9%) and the tighter ID range claim (16 pass, 40 fail). Correct.
- Applied the proposed 0.023 in. re-roll screen to the existing, not yet re-rolled, gauge readings in the 28 headers: 126 of 168 joints already pass, including 17 of the 46 light ones.
- Traced every non-PO job in the tool log against the 'seven other orders' list: the seven are right for EX-07 to EX-09, but jobs on sets with unknown starting counts are left out.
- Viewed all SCAR form pages except the sign-off page, and sample workbook pages: legible, form sections 2 to 8 filled in, Beverly Lee named as sign-off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Wall reduction from the gauge records = (ID after - ID before - (hole - tube OD)) / (tube OD - ID before). Over 312 joints: mean 5.96%, range 3.66% to 8.03%. 46 joints are under the 5% drawing minimum and one is just over 8%.
   - The work **agrees**
2. Root cause of occurrence: wall reduction falls as joints build up on one set of rolls and mandrel, because WI-14 sets no roll life and asks for no repeat trial joint at a constant dial. Totalling the tool log by expander set, other jobs included, and joining it to the gauge records gives wall reduction = 7.18 - 0.95 per 1,000 joints, R-squared 0.75, residual SD 0.45 points, slope t about -30 (about -25 clustered by header). It recovers to about 7.1 to 7.4% at each roll change on the same motor and dial (EX-09 on 9/18, EX-10 on 10/13).
   - The work **agrees**
3. Leaks follow the count: 38 of 44 leaks are on the 5 headers that finished above 2,500 joints, 4 on the 6 headers finishing at 2,001 to 2,500, 2 on the 10 headers finishing at 1,501 to 2,000, and none on the 31 headers finishing at or below 1,500. EX-08 ran to 3,144 joints and carries 42 leaks; EX-09 carries 2.
   - The work **agrees**
4. Root cause of escape: WI-14 accepts on finished ID 0.798 to 0.818 in., not on wall reduction. At the mean hole (1.0124) and mean wall (0.1091) that range equals about 1.7% to 10.9% wall reduction, so all 312 joints were marked ACC, including the 46 below 5%. The ambient shop hydro did not show the weak joints either.
   - The work **agrees**
5. Other causes ruled out once joint count is in the model: evening shift looks worse raw (27 leaks on 15 headers against 17 on 37) but adjusted p is about 0.87; tube heat adjusted p about 0.95; hole diameter p about 0.83, with every hole at 1.010 to 1.015 inside the 1.010 to 1.016 drawing limits; operator about 0.35; motor about 0.26; expander set about 0.73. Torque dial was constant. Exact p-values depend on the model used. No hole tolerance change is supported.
   - The work **agrees**
6. Roll change interval must come from a lower bound for individual joints, not from the mean line, which only crosses 5% near 2,300 joints. The one-sided 95% prediction bound reaches 5.0% at about 1,510 joints and the 99% bound at about 1,190. About 1,100 to 1,200 joints (10 headers = 1,120) keeps joints under 5% to about 1% at end of life; up to 1,500 is defensible if about 5% at end of life is stated. Acceptance changes to calculated wall reduction of 5 to 8%, with a running joint total in the tool log.
   - The work **differs, and the work is right**: Chose 800 joints by keeping the average 3 sd above 5%; more cautious, derivation shown, same acceptance rule.
7. Disposition at a 1,120 to 1,200 joint limit: 27 headers on 20 sections to re-roll or fully gauge: 4477-A; 4478-A,B; 4479-A,B; 4480-A,B; 4481-A,B; 4482-A,B; 4483-A,B; 4484-B; 4485-A; 4486-A; 4487-B; 4488-B; 4489-B; 4490-B; 4491-A,B; 4492-B; 4493-B; 4494-B; 4495-A; 4496-B. Sections 4471 to 4476 can be released. At a 1,510 limit it is 21 headers on 17 sections. As a minimum it must include the 17 headers with a gauged joint under 5% plus 4483-B, which leaked; that already catches 4479, 4480, 4484, 4486, 4492 and 4494, which passed the run test.
   - The work **differs, and the work is right**: Same 27 headers plus 4477-B, which averages 5.95%, under its 6.0% rule. Same six sections released.
8. Expected result at a 1,120 to 1,200 limit: mean about 7.2% on new rolls falling to about 6.0 to 6.1%, about 0.7 to 1.0% of joints under 5% at end of life, and about 3% over 8% on brand-new rolls. The 155 gauged joints rolled at or below 1,200 joints had none under 5% (mean 6.60%).
   - The work **differs, and the work is right**: Figures follow its 800 limit: about 6.4% average and 0.08% below 5% at end of life.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
