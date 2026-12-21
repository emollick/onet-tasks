# Review bone matrix process yield and variation

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › everyday assignment for O\*NET task 21859

> **O\*NET task:** Review existing manufacturing processes to identify opportunities for yield improvement or reduced process variation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review six months of production records for a bone graft powder line, find the causes of lost yield and variation, and recommend ranked improvements. |
|:---|:---|
| Employer (invented) | Beargrass Tissue Services, Louisville, KY |
| To hand over | Word process review with charts and supporting Excel workbook |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **15 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Regina Freeman, Director of Process Engineering <rfreeman@beargrasstissue.org>  
> **To:** Benjamin Kim, Process Engineer <bkim@beargrasstissue.org>  
> **Date:** Monday, June 8, 2026, 8:20 AM  
> **Subject:** Cortical DBM process review for the June 25 committee meeting
>
> Dear Mr. Kim,
>
> Please prepare the semiannual process review for cortical DBM particulate, covering lots milled from December 2025 through May 2026. The Process Review Committee will use it on June 25 to decide which improvements to put in place this year. I would like to have it by the end of the day on Thursday, June 18.
>
> The review should tell the committee:
>
> - how each step and the line as a whole performed against the MP-214 standards and the previous six months;
> - where we are losing product that we could keep, and what is causing the loss or the variation, with the evidence;
> - which changes you recommend, in order of priority, with the expected annual gain in cc and in dollars for each;
> - the change class each one falls under in MP-214, and how we will confirm that it worked.
>
> Please also close actions 25-31 and 25-32 from the December minutes.
>
> I need two files:
>
> 1. The review, as a Word document of three to five pages, including charts. Members will read it before the meeting.
> 2. The Excel workbook behind it, with your calculations, so that Ms. Tanaka and Ms. Phillips can check the figures.
>
> The attachments are MP-214 Rev F, the lot history from Mr. Rios, the 5 cc check weights, the mill maintenance log, Ms. Phillips's cost figures, and the December minutes.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Regina Freeman  
> Director of Process Engineering  
> Beargrass Tissue Services, Louisville, KY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DBM\_cost\_figures\_FY26.eml](inputs/DBM_cost_figures_FY26.eml) · email, 1 KB
- [DBM\_lot\_history\_Dec2025-May2026.xlsx](inputs/DBM_lot_history_Dec2025-May2026.xlsx) · Excel workbook, 31 KB
- [MP-214\_RevF.pdf](inputs/MP-214_RevF.pdf) · PDF, 73 KB
- [PRC\_minutes\_2025-12-11.docx](inputs/PRC_minutes_2025-12-11.docx) · Word document, 37 KB
- [fill\_checkweights\_5cc.csv](inputs/fill_checkweights_5cc.csv) · CSV table, 6 KB
- [mill\_maintenance\_log.csv](inputs/mill_maintenance_log.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DBM\_Process\_Review\_Calculations\_June2026.xlsx](output/DBM_Process_Review_Calculations_June2026.xlsx) · Excel workbook, 228 KB
- [DBM\_Process\_Review\_June2026.docx](output/DBM_Process_Review_June2026.docx) · Word document, 266 KB

DBM\_Process\_Review\_June2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DBM_Process_Review_June2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DBM_Process_Review_June2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Freeman,
>
> The cortical DBM process review (a four-page Word document) and its Excel workbook are ready.
>
> The line yielded 0.584 cc per gram, against a standard of 0.64 and 0.608 in the previous six months. I recommend three changes, all with equipment we already have. Together they should bring the line to about 0.647 cc/g.
>
> | Priority | Change | Gain per year | Net per year | Class |
> |---|---|---|---|---|
> | 1 | Change mill knives at set-up once they have run 10 hours | 5,000 cc | \$155,000 | A |
> | 2 | Measure acid by bone weight (20 mL/g), not a fixed 10.0 L | 1,460 cc | \$67,800 | B |
> | 3 | Set FS-2 by the average of five trial jars, not one | 1,570 cc | \$52,500 | A |
> | | **Total** | **8,030 cc** | **\$275,400** | |
>
> Each gain is counted on top of the ones above it, so nothing is counted twice.
>
> **Actions for closure**
> - **25-31:** M-2 should not be replaced. At equal knife hours it yields the same as M-1, but its knives were left in about twice as long.
> - **25-32:** The cause is the weight of bone in a fixed 10.0 L of acid, not titer.
>
> **Before June 25**
> 1. **M-2 knives:** they had run 26.4 hours by May 21, and the log shows no change since April 2. Please have them changed before the next lot, if that has not been done.
> 2. **Class of change 2:** Ms. Tanaka should confirm Class B. The acid-to-bone ratio is inside the validated range, but every validation run used 10.0 L. If she reads it as Class C, the gain comes later.
> 3. **Two released lots for Quality to check:**
>    - **DBM-26-027:** it was filled light, and about one jar in seven may be under the 1.600 g minimum.
>    - **DBM-26-046:** it was demineralized at 19.8 °C, below the 20 °C limit.
>
> **Assumptions**
> - Change 2 assumes calcium depends on acid per gram of bone. The three validation lots will test that.
> - Until change 2 is in place, the knife limit will raise re-demineralizations from about 10 to 15 per six months. That cost is included.
> - I allowed 10 extra minutes per lot for the FS-2 set-up.
> - Engineering and Quality time for the change requests is not deducted, because I had no figure for it.
> - The start dates and owners in Table 3 are my proposals.
>
> Sincerely,  
> Benjamin Kim
>
> Files are in /work/output:
> - DBM_Process_Review_June2026.docx
> - DBM_Process_Review_Calculations_June2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 2 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question asked, with sound evidence, priorities, costs and checks. The tight first filling check and two loose sentences would not change what the committee approves, and a later December test also judges the filling fix.
- **Nothing** (the middle answer). It answers every question asked, and the causes, gains and priorities are backed by the workbook. The filling check is strict, but a near miss would only prompt a review; the other slips change no decision.
- **Nothing**. The review answers every request, its figures trace to the workbook, and the three recommendations stand. The slips are small wording points and one strict early check that people will review anyway; none changes the committee's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. In Table 3, widen the first-three-lots average for FS-2 to about 1.65–1.71 g, checked against the good station's lot records, leaving the dial-setting target unchanged.
- **15 minutes** (counts). In Table 3, widen the first-three-lots limits for FS-2 to what the good station reliably achieves, about 1.65-1.71 g per lot, after checking against its recorded check weights.
- **20 minutes**. Using FS-1's check weights, widen the first-check range in Table 3 to about 1.65–1.71 g per lot, keeping the tighter range only for dial-setting, and note the basis.

**Confirmed mistakes**

Mistakes that matter:

1. The pass test for the new FS-2 filling set-up is too tight. Each of the first three lots must average 1.665-1.695 g, yet the good automatic station meets that for three lots running only about half the time. A successful fix could be judged a failure. *(reasoning or advice)*

Slips that would do no harm:

1. The review blames worn knives for too little bone in all four lots lost to research. That holds for three. DBM-26-082 started small (436.5 g) and the workbook shows it still failing with sharp knives, as section 4 implies. *(reasoning or advice)*
2. The review says the technician made less than one point of difference to milling yield. The workbook compared two technicians only with a third; compared with each other they differ by 1.03 points, more than chance suggests. The knife finding is unaffected. *(fact or figure)*

The verdict: A sound, well-evidenced review: the yields, causes, gains and change classes hold up, and both open actions are answered correctly. Its main flaw is a pass test for the filling fix so tight that a successful change could be judged a failure.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces each loss to a proven cause and prices three affordable fixes in order, without double counting, in a live workbook others can check. | It traces each loss to a fixable cause with lot-level evidence, then prices the three fixes in sequence so no gain is counted twice. | It traces the losses to worn knives, fixed acid volume and FS-2 set-up, then prices each fix without double counting. |
| What holds it back | The first-three-lots pass test for the new filling set-up is too tight, so a fix that works could be judged a failure. | The first-three-lots pass test for the FS-2 filling change is too tight, so a fix that works could be judged a failure. | The three-lot acceptance test for the FS-2 filling change is so tight that a successful fix could easily be judged a failure. |
| Why this grade | The committee can decide from page one. Causes, gains, change classes and both open actions are answered with sound evidence. One acceptance limit needs loosening, a quick correction that leaves the recommendations and dollar figures unchanged. | The committee gets clear causes, priced and ranked changes, change classes and both December actions closed in four pages, backed by a live workbook. One acceptance test needs loosening, but no recommendation or dollar figure depends on it. | It answers every question, closes both actions with evidence, and gives the committee priced, ranked decisions backed by a checkable workbook. One acceptance limit needs loosening, but the causes, priorities and savings stand. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question asked, with evidence, priced recommendations and a checkable workbook. The known slips don't alter the three decisions. The filling test is somewhat strict, but those early results get reviewed by people anyway.
- **Nothing** (the middle answer). The figures agree with the source records, both open actions are answered, and the three recommendations are sound. The filling check is too strict and two sentences overstate slightly, but neither changes what the committee would approve.
- **Nothing**. It answers every question asked, and the causes, ranking and dollar gains hold up. The slips are small wording points and a tight trial check, which can be settled when the change request is written. None alters the committee's decisions.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. In Table 3, replace the first-three-lots test with a limit worked out from normal jar-to-jar scatter, either a wider per-lot range or a three-lot average, keeping the dial-setting window.
- **15 minutes** (counts). Work out the normal scatter of a five-jar average, then in Table 3 widen the per-lot pass range or apply it to the three-lot average, leaving the dial-setting range unchanged.
- **15 minutes**. In Table 3, apply the 1.665-1.695 g range to the three-lot average, or widen the single-lot range using the recorded jar-to-jar scatter; leave the dial-setting window unchanged.

### Confirmed mistakes

Mistakes that matter:

1. The test for the filling-station fix requires each lot's five-jar average to fall within 1.665-1.695 g, the same window used to set the dial. Normal sampling scatter means a correctly set station would often fail. The window should be wider or use a three-lot average. *(reasoning or advice)*

Slips that would do no harm:

1. The review blames worn knives for too little bone in all four lots lost to research. One, DBM-26-082, came from a small donor and would still have failed with sharp knives by the workbook's own model. Only three are explained, as section 4 says. *(reasoning or advice)*
2. The review says the choice of technician made less than one point of difference to milling yield. That holds only against technician AJ; the gap between MS and SC is about 1.03 points. It is still tiny beside the effect of worn knives. *(fact or figure)*

The verdict: A sound, well-evidenced review: it finds the true causes of lost product, closes both open actions correctly, and its gains hold up when recalculated. The main fault is a pass test for the filling-station fix so tight that a working fix would often fail.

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
| What it does best | It traces losses to worn knives, fixed acid volume and one-jar set-up, then values each fix without double counting in a live, checkable workbook. | It traces losses to knife hours, fixed acid volume and FS-2 set-up, then values each fix without double counting in a live, checkable workbook. | It traces the losses to worn knives, fixed acid volume and filling-station set-up, and values each fix without double counting, using a live, checkable workbook. |
| What holds it back | The pass test for the filling-station fix is too tight, so a correctly set station would often appear to fail. | The three-lot check for the filling fix is too tight, so a correctly set station would often appear to fail. | The first check for the filling-station fix is too tight, so a correctly set station would often appear to fail. |
| Why this grade | It answers every request in four clear pages, finds the real causes, closes both open actions and flags two suspect lots. One acceptance window needs widening, but the decisions and dollar figures still stand. | It finds the real causes, closes both open actions, prices overlapping fixes honestly and flags two questionable released lots. One acceptance window is too narrow, but that is easily corrected and changes no recommendation. | It answers everything asked in four clear pages, finds the real causes, closes both actions and flags two risky lots. One acceptance window needs widening, but that is a one-line correction and changes no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all Table 2 period totals and yields from the lot history and compared them with the December minutes: all agree
- Rebuilt the shortfall split (3,550 cc) and the monthly milling yields: agree
- Recomputed knife hours from the hourmeter and maintenance log (M-1 changes at 13-18 h, M-2 at 29 and 33 h, 26.4 h on May 21): agree
- Checked M-1 against M-2 by knife-hour band, and the regression: no real mill difference, so the action 25-31 answer holds
- Checked calcium against bone charge and titer (R2 0.86 and 0.00; high lots above 570 g, low lots below 360 g): the action 25-32 answer holds
- Checked FS-1 and FS-2 check-weight means, SDs, 43 of 45 above set point, and 32 of 45 on days FS-1 was not used: agree
- Recalculated the workbook in LibreOffice with knife limits of 8, 9, 10, 11 and 12 h and acid ratios of 18 and 22 mL/g: it responds correctly and the 8-12 h claim holds
- Checked the gains, costs, Table 4 and the calendar-2026 figure against Ms. Phillips's rates: agree within rounding
- Checked the change classes, validated ranges and vessel volumes against MP-214: consistent
- Applied the proposed FS-2 acceptance limits to the actual FS-1 lots and to a simulation: a correctly working station often fails them
- Looked at all four report pages and the charts: readable and consistent with the data

Inspector 2:

- Compared all four Data\_ sheets with the source files (98 mill, 97 demineralization, 93 fill, 93 check-weight lots): no differences.
- Recalculated the Table 2 period totals with the withdrawn lot out and the non-transplant lots in: all match.
- Rebuilt knife hours from the maintenance log and refitted the yield curve: knee near 10 h, 81.2% on sharp knives, about -1 point per hour, and M-1 and M-2 equal at the same hours. All confirmed.
- Refitted calcium against bone charge and titer: R-squared 0.86 and 0.00, power-law exponent 2.34. The counts of high and low lots are confirmed.
- Simulated the 10 h knife limit independently: 16 changes, 15 re-demineralizations, 1 lot still non-transplant, about 4,900 cc and \$151,500 a year, against 5,000 cc and \$155,000 reported. The small difference comes from rounding and the hourmeter run-check allowance.
- Recalculated the workbook in LibreOffice: same results and no error cells. Changing the knife limit to 8 h and 12 h and the acid ratio to 18 mL/g carried through correctly, and the claim that 8 to 12 h gives a similar net result holds.
- Checked the costs against Ms. Phillips's email, and the sums in Tables 1 and 4: correct.
- Checked the change classes, acid volumes and vessel limits against MP-214: consistent.
- Checked the FS-1 and FS-2 means, SDs, 43 of 45 lots, 32 of 45 days, reject rates, DBM-26-027 and DBM-26-046: correct.
- Tested the FS-2 acceptance check in Table 3 against actual FS-1 lots: FS-1 itself often fails it.
- Re-ran the milling regression and compared technicians directly: the MS to SC gap is just over one point.
- Viewed all four pages of the Word review: charts are readable and match the data, and the length is within three to five pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Period yields (97 lots, WD lot DBM-26-028 excluded, NT lots kept in charge): mill charge 62,999.5 g; milling 77.2% (std 80.0, prior 78.6); first-pass calcium 85.6%, 83 of 97, 10 high and 4 low (std 95, prior 88.3); demineralization recovery 28.0% (std 28.0); fill 2.85 cc/g (std 2.90, prior 2.86); jar acceptance 98.2% (std 98.5); accepted 36,760.5 cc; overall 0.584 cc/g (std 0.64, prior 0.61). The large weight drop at demineralization is mineral removal, not a recoverable loss.
   - The work **agrees**
2. Largest recoverable loss is fines below 125 um: 18.2% of charge overall. Joining lot hourmeter readings to knife changes in the maintenance log shows fines flat near 14-15% up to about 10-12 h on a knife set, then rising about 1 point per hour to 32-38% beyond 25 h (correlation about 0.90). MP-214 has no hour limit for knives.
   - The work **agrees**
3. Action 25-31: do not replace M-2. Its simple average fines are 21.4% against 15.4% for M-1, but its knives ran up to about 33 h against about 18 h. At 10 h or less both mills give about 14%. PM runout and vibration are within limits.
   - The work **agrees**
4. A knife limit of about 12 h would save about 2,340 g of fines, or 1,840 cc per six months: about 3,700 cc and \$125,000 a year, less roughly 14 extra changes at \$552.50 (about \$8,000), net about \$117,000. Limits of 10-15 h give about 3,200-3,900 cc gross a year. Class A change.
   - The work **differs, and the work is right**: Milling-only gain matches (about 3,890 cc); the work also counts three research lots saved, giving 5,000 cc and \$155,000.
5. Action 25-32: titer is not the cause (correlation with first calcium about 0; all titers inside 0.57-0.63 N). The cause is the fixed 10.0 L of acid on bone charges of 276-672 g, so acid to bone runs about 15-36 mL/g (correlation with calcium about -0.89). All 10 high lots had charges above 570 g; all 4 low lots were below 360 g. First calcium mean 2.63%, SD 1.03, overall Ppk about 0.44.
   - The work **agrees**
6. Scale acid to bone weight at about 20-21 mL/g (roughly 5-15 L, within vessel working volume and the 14.3-40 mL/g range studied), which centers calcium near 2.4-2.6% with nearly all lots in range. Recovers about 980 cc from 4 NT lots (DBM-26-048, -050, -074, -082) and about 290 cc of re-demineralization loss per six months: about 2,550 cc and \$87,000 a year plus about \$12,400 for 20 avoided re-demineralizations, about \$99,000. Class B, because the validated volume is fixed at 10.0 L.
   - The work **agrees**
7. FS-2 overfills: 5 cc mean 1.754 g, SD 0.053, against FS-1 1.680 g, SD 0.021, and set point 1.680 g. Within-lot SD is similar (0.022 and 0.019); the excess is lot-to-lot (0.048 against 0.007), pointing to the manual dial set-up. Set-up must be tightened before the mean is lowered, or jars fall below 1.600 g. Matching FS-1 gives about 740 cc per six months, about 1,460-1,480 cc and \$50,000 a year. Class A.
   - The work **agrees**
8. Priority by value is knives, acid scaling, FS-2 set-up, together about 7,600-7,700 cc a year and overall yield near 0.64 cc/g. The first two interact: less fines means larger bone charges, so with acid still fixed at 10 L more lots would exceed 4.0% calcium (charges above about 606 g rise from 11 to about 14); acid scaling should accompany the knife limit.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
