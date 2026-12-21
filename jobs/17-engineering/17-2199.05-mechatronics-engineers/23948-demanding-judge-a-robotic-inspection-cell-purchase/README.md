# Judge a robotic inspection cell purchase

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 23948

> **O\*NET task:** Determine the feasibility, costs, or performance benefits of new mechatronic equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether a die caster should buy a quoted robotic inspection cell, what it would truly cost and return, and what the vendor must change first. |
|:---|:---|
| Employer (invented) | Kekionga Applied Manufacturing Center, Fort Wayne, IN |
| To hand over | Word memo of up to three pages, Excel workbook with working formulas, and a one-page Word document for the vendor |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 38) |
| Left for a person after the AI | **45 minutes**, so 97.9% of a person's time is saved (three judges: 45 minutes, 45 minutes, 55 minutes) |
| Mistakes that matter | **7**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keisha Pena, Operations Manager, Eel River Die Casting & Machining  
> **To:** Selam Bell, Kekionga Applied Manufacturing Center, Fort Wayne  
> **Date:** Monday, November 16, 2026  
> **Subject:** Can you look at this robot inspection cell for us?
>
> Hi Selam,
>
> Opal said you're the one to ask about this, and that you're quick! Hope that's true, because we're a bit up against it.
>
> We're looking at a robotic inspection cell from Lakeshore Vision Robotics for final inspection on the EH valve housings. They ran our parts in October, and Robert Bryant has sent a revised quote that runs out December 4. He says it pays for itself in about nine months. Everyone here is excited, me included, but it's more than we've ever spent on one machine, and nobody on our side has bought anything like it. Sara ran one of these years ago at another place and hated it, but that was a different brand.
>
> I'd like your honest answer. Will it do the job at our volumes, what will it really cost us all in, and what do we get back? If some version of it makes sense and this one doesn't, tell me which version. I go to our leadership group on Monday the 30th and they'll want a yes or no from me.
>
> Could you send me:
>
> - a memo in Word, three pages at most, that I can hand straight to leadership. Most of them aren't engineers.
> - the Excel workbook behind it, with working formulas. Luz in finance will poke at it and change things.
> - a one-page Word document I can forward to Robert, listing what we'd need changed in the quote and how the cell has to prove itself before we accept it and pay the last of it
>
> I've put everything I have in the folder: quote, trial report and their data, Sara's inspection tally, the crew and time study, the latest letter from Tannersfield, Dakota's layout, and an email thread about site costs and how Luz wants the payback done. Tannersfield is our only customer for these parts, so we can't have this go sideways with them.
>
> I'm in and out this week with the auditors, so just go with your best judgment and tell me what you assumed.
>
> Thanks so much!  
> Keisha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_inspection\_cell\_site\_costs\_and\_finance.eml](inputs/FW_inspection_cell_site_costs_and_finance.eml) · email, 3 KB
- [Inspection\_crew\_and\_time\_study.xlsx](inputs/Inspection_crew_and_time_study.xlsx) · Excel workbook, 7 KB
- [Inspection\_tally\_Nov25-Oct26.xlsx](inputs/Inspection_tally_Nov25-Oct26.xlsx) · Excel workbook, 60 KB
- [M-114\_Bay4\_layout.dxf](inputs/M-114_Bay4_layout.dxf) · CAD drawing (DXF), 22 KB
- [M-114\_Bay4\_layout.pdf](inputs/M-114_Bay4_layout.pdf) · PDF, 15 KB
- [Q-26-1187\_RevB\_VeriCell\_200.pdf](inputs/Q-26-1187_RevB_VeriCell_200.pdf) · PDF, 7 KB
- [TR-1042\_bore\_data.xlsx](inputs/TR-1042_bore_data.xlsx) · Excel workbook, 7 KB
- [TR-1042\_pass\_log.csv](inputs/TR-1042_pass_log.csv) · CSV table, 156 KB
- [TR-1042\_trial\_report.pdf](inputs/TR-1042_trial_report.pdf) · PDF, 36 KB
- [Tannersfield\_letter\_SQ-26-0419.pdf](inputs/Tannersfield_letter_SQ-26-0419.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Changes\_for\_Lakeshore\_Q-26-1187.docx](output/Changes_for_Lakeshore_Q-26-1187.docx) · Word document, 38 KB
- [EH\_inspection\_cell\_model.xlsx](output/EH_inspection_cell_model.xlsx) · Excel workbook, 371 KB
- [Leadership\_memo\_inspection\_cell.docx](output/Leadership_memo_inspection_cell.docx) · Word document, 87 KB

Changes\_for\_Lakeshore\_Q-26-1187.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Changes_for_Lakeshore_Q-26-1187.docx, page 1" width="300"></a>

Leadership\_memo\_inspection\_cell.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Leadership_memo_inspection_cell.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Keisha,
>
> My answer is no to the quote as Robert wrote it, and yes to a changed version of the same cell. I've attached the leadership memo (three pages), the workbook for Luz, and the one-page list for Robert.
>
> | | Quote says | As quoted, checked | Changed version |
> |---|---|---|---|
> | All-in cost | \$362,100 | \$378,000 | \$350,400 |
> | Positions freed | 8 | 2 | 4 |
> | Net saving a year | \$490,880 | \$88,000 | \$200,300 |
> | Payback | 9 months | 52 months | 21 months |
>
> The 21 months start when people come off the roster, around July 1. From a December 4 order it's about 28, still inside Luz's 30.
>
> **Why not as quoted**
> - **Speed:** with no guarding the robot has to run slowly. It would do about 1,119 pieces a shift, and you need 1,787.
> - **Sealing faces:** in the trial it let through about 1 in 7 sealing-face defects. At your volumes that is roughly 390 per million, against Tannersfield's limit of 50.
> - **Savings:** two of the ten people Robert counts are the agency temps, who are due to leave in January anyway.
>
> **The version to buy**
> - Add the guarding, drop the laser bore gauge, and set the cell to reject more strictly.
> - Buy Dakota's \$9,600 air knife. Without it, water spots cause so many false holds that you'd free only two positions.
>
> **What to watch**
> - **The payback needs two people freed on each shift.** If only one comes free, it stretches to about 49 months.
> - **The trial was small.** It had only 56 parts with sealing-face defects, so Robert's page asks for a test on 450 new ones before the cell ships.
>
> **What I assumed**
> - The trial results, the rental air knife results and 92% uptime all hold on your floor.
> - Tannersfield reviews the cell and the air knife together.
> - My own estimate is three weeks for the acceptance run and approval paperwork.
> - Nobody has priced the safety assessment, the approval paperwork or a temporary home for two benches. I carried these at \$0; there is about \$150,000 of room before you pass 30 months.
>
> **Before the 30th**
> 1. Send Robert his page this week if you're comfortable with it. It asks for a revised quote by December 3 and a price hold to December 18. It says it isn't an order and doesn't mention your savings or payback.
> 2. Have Sara ask Tannersfield how they want the cell and the air knife submitted, and whether the air knife can run before they approve it.
>
> If Robert won't agree to the guarding, dropping the bore gauge and the new tests, let the quote lapse.
>
> Selam
>
> Files are in output/:
> - Leadership_memo_inspection_cell.docx
> - EH_inspection_cell_model.xlsx
> - Changes_for_Lakeshore_Q-26-1187.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The advice, main figures and supplier demands are sound. But leadership would approve money on overstated quality and cost headroom, and the supplier's acceptance test has a loophole. A few sentences fix these.
  - Tell leadership, in the memo and covering message, that the 17-per-million figure is unproven and the small trial cannot rule out exceeding the customer's limit of 50. (15 minutes)
  - On the supplier page, require fresh, unseen test pieces whenever the reject setting or programs change, so the machine cannot be tuned to pass. (10 minutes)
  - Say that the \$350,400 approval excludes the safety assessment, customer approval package and temporary benches, or add an allowance for them. (10 minutes)
  - Correct the claim of \$150,000 spare room in the memo and message: counted from the order date, only about \$36,000 is left. (10 minutes)
- **45 minutes** (counts). The recommendation, costs and workbook are sound and clearly presented. But leadership would approve money with an overstated cushion and too much confidence about quality, and the supplier could tune the machine to its own test.
  - Say plainly in the memo and message that 17 bad sealing faces per million is a small-trial estimate, and the customer's limit of 50 could still be missed. (15 minutes)
  - Correct the claim of \$150,000 spare: it is about \$36,000 counted from the order. State that the \$350,400 approval excludes the unpriced safety, approval and bench costs, or add an allowance. (20 minutes)
  - Add to the supplier page that any change of setting or programs after a failed test means retesting on fresh pieces, not the same ones. (10 minutes)
- **55 minutes**. The advice, costs and workbook are sound and answer the question. But leadership would approve an incomplete spending limit with too rosy a view of quality risk, and the supplier's acceptance test has a loophole. All are short wording fixes.
  - On the supplier page, require fresh, unseen test pieces after any change to the reject setting or programs, so the cell cannot be tuned to pass the test. (15 minutes)
  - In the memo and covering message, say plainly that the trial is too small to show the cell will meet the customer's limit of 50 bad sealing faces per million. (15 minutes)
  - In the memo's approval request, add an allowance for the safety assessment, customer approval package and bench move, or state that \$350,400 excludes them. (15 minutes)
  - Beside the \$150,000 of spare room in the memo and message, add that only about \$36,000 remains if payback is counted from the order date. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells leadership the changed cell 'does the job' with about 17 bad sealing faces per million. The workbook's own check says it could be 74, over the customer's limit of 50. Neither memo nor message says the limit might be missed. *(reasoning or advice)*
2. The memo and message say about \$150,000 of extra cost fits within the 30-month payback limit. That holds only if counting starts in July 2027. Counted from the order, which both also quote, the room is about \$36,000. *(fact or figure)*
3. Leadership is asked to approve up to \$350,400, called 'All in'. The safety assessment, customer approval package and temporary home for two benches are needed but carried at \$0. The ceiling should include an allowance or say it excludes them. *(reasoning or advice)*
4. The supplier page lets Lakeshore adjust the reject setting until the cell passes, and never requires fresh pieces for a restart. The setting could be tuned to the test parts, which weakens the proof. It should demand new pieces after any change. *(reasoning or advice)*
5. Dakota is told to redraw the guarded cell '4 ft further west'. Only its west edge moves 4 ft; moving the whole fenced cell that far puts it through the wall. The memo should give 1 ft from the wall and 3 ft from the aisle. *(wording)*
6. In the workbook, the note 'Still inside 30' beside the payback from order date is typed text. If finance adds \$50,000 of cost, payback becomes 30.9 months and the note still says it passes. *(does not work)*
7. The workbook's worst-case figure of 74 per million treats 168 trial runs as separate parts, but they were 56 parts run three times each. Counted by part, the upper limit is above 200 per million, so the trial proves even less. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says about 390 bad sealing faces per million would reach the customer as quoted. That covers only pieces the cell inspects. With the overflow checked at the benches, the figure is about 280, still far over 50. *(fact or figure)*
2. The workbook starts the software fee when installation ends, but the quote starts it at site acceptance about three weeks later. That is two months of fees, not three, so the total cost is \$750 too high. *(fact or figure)*

The verdict: The central advice is sound: refuse the quote as written and buy a guarded, stricter version without the laser gauge. But leadership is not told the quality limit might still be missed, and the budget and spare-cost figures look safer than they are.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It works from the raw trial data to a clear no on the quote and a specific, costed version worth buying. | It finds the one workable version: guarded, no bore gauge, stricter setting plus the air knife, and proves it with live formulas from the raw trial data. | It finds the one version of the cell that works, by tying guarding, the bore gauge, reject setting and air knife to staffing and payback. |
| What holds it back | It tells leadership about 17 bad sealing faces per million without saying the small trial cannot rule out exceeding the customer's limit of 50. | It tells leadership the changed cell "does the job" at 17 per million without saying its own check allows a miss of the customer's limit. | It states 17 bad sealing faces per million too confidently, without telling leadership that the small trial cannot show the 50 limit will be met. |
| Why this grade | It catches the slow robot speed, weak defect detection, failed bore gauge and inflated savings, which many professionals would partly miss. Some risk and cost-room claims are too confident, but the advice and safeguards hold up. | It gives a clear, well-supported no to the quote and yes to a better version, catching traps many engineers would miss. Quality confidence and spare budget are overstated, but tough acceptance tests protect the buyer. | It gives a clear, correct no to the quote and a workable alternative, with live calculations and a tough acceptance test. Some risks and spare budget are overstated, but the advice still holds and most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- A cell that performs exactly as the trial did at the recommended setting would fail these acceptance tests about half the time. Tests 1 to 3 must be passed in Holland and again in Bay 4. Neither the memo nor the workbook says so; the workbook checks only that the test is strict enough.
  - Dropped: Arithmetic holds (72%, 52%), but strictness is a defensible buyer's choice. Zero-miss or one-miss plans of equal proof fail good cells more often.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: every cell matched its stored value and there were no errors
- Recounted the 1,800 normal-speed and 30 slow passes. Misses (24 of 168 at 0.50, 1 of 168 at 0.35), hold rates, cycle times and slow-speed times all match
- Rebuilt volume, mix, shifts, runs per shift, rejects, spotting (28.1% and 4.5%), returns (104 PPM) and chargebacks (\$33,600 and \$26,980) from the raw files: all match
- Checked the bore study ANOVA layout and result (8.4% part held still, 39.1% re-picked) and the AIAG limits: sound
- Checked capacity (1,119, 1,545 and 2,060 a shift), staffing hours, positions, costs, 21-month payback and \$424,400 NPV: arithmetic is right
- Re-ran all 496 shifts: 43 overrun the cell and 19 run past two people's 15 hours, as the workbook says
- Checked the scanner distance (1,752 mm) and the guarded footprint against the layout: the workbook position fits, but the memo's wording of the move does not
- Checked the timeline for December 4 and December 18 orders: July 1 and August 1 are both right
- Changed inputs (allowance \$50,000, later order date, no air knife, lower uptime): figures update, but one typed comment goes false
- Worked out the odds of the proposed acceptance tests from the trial's own rates
- Looked at every page image of the two Word files: memo is three pages, Lakeshore page is one, nothing is cut off or overlapping

Inspector 2:

- Recounted the trial log: 24 of 168 sealing-face passes missed at 0.50 and 1 of 168 at 0.35. Hold rates are 2.0% clean and 45% spotted at 0.35. All match.
- Recounted the tally, wash check and returns: 886,146 pieces, 496 shifts, 1,787 per shift, spotting 28.1% falling to 4.5% with the rental, 104 PPM today, \$33,600 chargebacks. All match.
- Recalculated cell capacity: 1,119, 1,545 and 2,060 per shift. All match.
- Recalculated crew hours: 13.15 h per shift, so two people. Matches.
- Ran the GR&R by ANOVA on Study 1 (8.4%) and Study 2 (39.1% pooled). Both match.
- Recalculated cost, labor rate, net saving, payback and NPV for options A and F. The arithmetic matches.
- Checked the scanner distance: 1,752 mm, or 5 ft 9 in, against 36 in and 42 in available. Correct.
- Checked the proposed cell position against the DXF coordinates. The coordinates fit, but the memo's wording of the move does not match them.
- Checked the 450-piece, 3-miss test: it proves a miss rate of 1.72% or less against the 1.89% allowed. About 50 working days to collect the pieces is right.
- Rebuilt the timeline for December 4 and December 18 orders: July 1 and August 1. Both match.
- Compared the data tabs with the source files: no values changed.
- Recalculated the workbook in LibreOffice with changed inputs: no errors, and the results update.
- Checked the page limits: memo is three pages, the Lakeshore document is one page. Nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VOLUME. 886,146 pieces in 248 days = 3,573 a day, 1,787 a shift. Mix: EH-2210 53.3%, EH-2240 32.2%, EH-2275 14.5%. Busiest month May, 3,856 a day. 2027 is flat.
   - The work **agrees**
2. INCOMING DEFECTS (pieces rejected at the bench plus pieces returned). PS 1,789 PPM, CS 855, MM 348, BR 4,118, DT 2,527; total about 0.96%. Leaving returns out gives PS plus CS of about 2,540 instead of 2,644, which is acceptable. Present sealing-face escapes: 92 returned pieces = 104 PPM.
   - The work **agrees**
3. THRESHOLD. From the 1,800 mode N passes. "Today" means 28% spotted; "dry" means 4.5% spotted, the air knife result. Crew is per shift with the air gauge kept.<br>0.50: sealing-face escapes 389 PPM; false rejects 4.2% today, 1.0% dry; crew 1.76 / 1.56.<br>0.40: 130 PPM; 9.1% / 2.4%; crew 2.07 / 1.64.<br>0.37: 17 PPM; 11.9% / 3.0%; crew 2.24 / 1.68.<br>0.35: 17 PPM; 14.0% / 3.9%; crew 2.37 / 1.74.<br>0.30: 0 PPM; 25.4% / 11.6%; crew 3.09 / 2.22.<br>At 0.38 the estimate rises to about 66 PPM, so 0.37 is the highest setting that works. False rejects at 0.35 are 2.0% of clean and 45% of spotted good parts; at 0.50, 0.4% and 14%. Only a threshold of about 0.35 to 0.37 with dry parts meets the limit and needs two people. Other visual defects pass their 300 PPM limit at every setting (123 PPM at 0.50, 0 to 50 below that).
   - The work **agrees**
4. EVIDENCE LIMITS. The 1,800 passes are 600 parts run three times. Only 56 different sealing-face defects were tried, and one was missed on one of three passes at 0.35. The 95% upper limit on the miss rate is about 8%, or over 200 PPM, so the trial is promising and not proof. The spotted figures rest on 40 parts and the air knife on two weeks. Sound answers say so and ask for proof before acceptance.
   - The work **differs, and the work is wrong**: Its 74 PPM upper limit treats 168 repeat passes as independent; by part it exceeds 200. It does require new proof.
5. BORE MODULE. Study 1: standard deviation 0.00056 mm, 6 x s / 0.040 = 8.4%. Study 2 by analysis of variance: repeatability 0.00224, day to day 0.00135, combined 0.00261 mm, or 39% of tolerance. The range method gives 40%. Repeatability alone gives 34%, and the older 5.15 multiplier also gives 34%. All exceed 30%. As a percentage of total study variation it is 24%, which looks marginal only because the ten parts were spread across the tolerance; tolerance is the right basis for a pass/fail sorting gauge. AG-07 is at 9.6%.
   - The work **agrees**
6. CAPACITY. Guarded speed, production mix: visual 10.98 s, 10.9 h a day, 11.8 h in May. With laser 14.64 s, 14.5 h (15.7 h in May). Collaborative speed: visual 16.5 s, 16.4 h; with laser 20.2 s, 20.1 h. Available: 15 h less 0.5 h challenge checks, less about 0.85 h changeovers (2.1 families a shift x 12 min), x 92% = 12.6 h. A flat 85% gives 12.75 h. Visual only runs at about 87% of available time, 94% in May.
   - The work **agrees**
7. GUARDING. Stopping distance for the scanners: 1,600 mm/s x 0.42 s = 672 mm, plus 1,200 - 0.4 x 300 = 1,080 mm, total 1,752 mm or 5.7 ft (ISO 13855). The aisle is 3 ft from the cell and the bench 3 ft 6 in, with the packer standing between. The field would be occupied nearly all the time, so the robot would stay at collaborative speed. The guarded footprint of 12 ft x 13 ft 6 in fits the bay if the cell moves about 2 ft west or PG-1 moves east. Centered where drawn, it leaves only about 18 in for the packer.
   - The work **agrees**
8. CREW. Today: 3.0 + 38.5 visual + 9.3 gauge + 8.0 pack = 58.9 s a piece, 29.2 h a shift, 3.9 people, which matches the four on the roster. After, at 0.35 with the air knife: 20.3 s a piece = 10.1 h, plus 88 rejects x 95 s = 2.3 h, plus 40 min attendance = 13.1 h, or 1.74 people, so two. Without the air knife: 267 rejects, 17.8 h, 2.37 people, so three. Average regular rate including shift differential \$21.09 x 1.31 x 2,080 = \$57,459. Four positions = \$229,837; two = \$114,918. Positions move to open jobs in machining.
   - The work **agrees**
9. COST OF THE RECOMMENDED VERSION. 248,500 + 31,500 + 22,400 + 4,900 + 17,600 + site work (6,800 + 2,350 + 2,600 + 1,900 = 13,650) + 9,600 = \$348,150. With 10% contingency \$382,965. The quote as written with site work is \$375,750, or \$393,350 with guarding.
   - The work **differs, and the work is right**: \$350,400 adds \$2,250 of software paid before savings start, a real cost, though \$750 too high.
10. RETURN. Yearly running cost \$12,600 in year 1 and \$29,500 from year 2. Net saving \$217,237, then \$200,337. Payback 1.65 years from start of savings, 1.8 to 1.9 with contingency. Add about 0.5 to 0.6 years from order. Five-year value at 10%: +\$427,000 with a full first year, +\$392,000 with contingency, about +\$328,000 with half of year 1 lost to start-up. Without the air knife: cost \$338,550, net \$104,918 then \$88,018, payback 3.65 years (4.2 with contingency), value about +\$10,000. That misses the 30-month rule. Chargebacks were \$33,600 for the year, \$26,980 of it sealing-face, and are shown only as a possible extra.
   - The work **agrees**
11. ACCEPTANCE TEST. Allowed miss rate = 50 / 2,644 = 1.9%. Zero misses in n different defective parts at 95% confidence: ln(0.05) / ln(1 - 0.019) = about 157; one miss allowed, about 250; 90% confidence, about 120. The plant rejects about 9 sealing-face pieces a day, so the parts can be collected in roughly four weeks. Repeat passes of one part do not count as new parts.
   - The work **differs, and the work is right**: Uses 450 pieces with 3 misses allowed; this proves 1.7% against the same 1.9% limit.
12. ACCEPTABLE ALTERNATIVES. (1) Retraining the network to ignore spots, at \$1,900 a day, instead of or with the air knife, if treated as unproven and made a condition. (2) "No for now": decline before December 4 and ask for a revised quote for the same version, with a short proving run first. This is equal to a conditional yes if the version and figures are given. (3) Counting misses by part instead of by pass, if stated. At 0.35 to 0.37 this gives about 50 PPM, right at the limit. (4) An availability figure other than 92%, if between 80% and 92%. (5) Moving the threshold within 0.35 to 0.37 does not change the crew or payback.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The trial parts do not look like production. The trial report and pass log have few water-spotted good parts (9%) and lump all defect types together. The tally shows 28% spotting and the real defect rates. A professional re-weights both, and finds about 390 PPM sealing-face escapes and 4.2% false rejects at the quoted setting.
- Lowering the threshold fixes escapes but causes a flood of false rejects. Each one needs a 95-second 10x check, because the Tannersfield letter bars release by a second look. That takes a third person per shift and breaks the payback. The August air knife rental, seen only in the Wash check tab and an aside in the email thread, shows how to remove the cause for \$9,600.
- The quoted bore GR&R is from reads of a part that stayed in the gripper. The unreported Study 2 gives about 39% of tolerance. A professional knows that over 30% is unacceptable under the AIAG MSA manual, and drops the module. This also shortens the cycle, and it costs no position: even with a capable laser, the recommended cell would need 1.13 people per shift, which still means two.
- The trial ran at guarded speed, but the base quote is for an open cell at collaborative speed. The 30 mode C passes at the end of the log show the slower cycle. The layout puts the fork aisle and the packer too close for area scanners to help. Guarding is needed.
- The quoted capacity uses the trial part mix, leaves out the laser time and takes no allowance for lost time. With the laser, the cell cannot make the daily volume.
- Two of the ten people on the roster are temps whose work ends in January regardless. Finance counts only whole positions and no overtime. The true saving is four, not eight.
- Changing the inspection method on a special characteristic needs PPAP approval. The letter says only that the manual applies. Savings begin in June 2027 or later, and the present inspection continues until then.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Sealing-face escapes at the quoted 0.50 threshold are restated in PPM and compared with the 50 PPM limit. | Works out that at threshold 0.50 about 390 PPM of sealing-face defects (porosity PS plus cold shut CS) would reach the customer; accept 300 to 470. States that this is far over the 50 PPM limit and about four times worse than the present inspectors (about 104 PPM, 92 returned pieces in 886,146). Must come from misses by defect type (PS 20 of 108 passes, CS 4 of 60) times real incoming rates (PS about 1,790 PPM, CS about 855 PPM), not from the overall 94.2%. |
| c2 | 7 | The false reject rate is restated for the real share of water-spotted parts. | Re-weights clean and spotted good parts to production. About 28% of production is spotted (Wash check tab) against 9% of good trial parts (40 of 432). Gets about 4.2% at 0.50 and about 12% to 14% at a threshold of 0.35 to 0.37, against the claimed 1.7%. Accept within 1 percentage point of the figure for the threshold used. |
| c3 | 7 | A specific working threshold is chosen by weighing escapes against false rejects. | Chooses a threshold between 0.35 and 0.37 and shows both sides: 0.40 still fails (about 130 PPM), while 0.30 finds every trial defect but about 25% of good parts are rejected today, or about 12% with an air knife, which needs an extra person. At 0.35 the trial estimate is about 17 PPM (up to about 50 if counted by part). |
| c4 | 11 | The air knife on the washer is recognized as what makes the cell pay. | Finds in the Wash check tab that spotting fell from about 28% to about 4% or 5% during the rental, August 10 to 21. Shows that at the chosen threshold this cuts false rejects from about 12-14% to about 3-4%, so two people per shift can cope, not three. Includes the \$9,600 unit in the recommended version and shows the payback with and without it (about 3.5 to 4.3 years without). |
| c5 | 10 | The laser bore module is shown not capable and the air gauge is kept. | Analyzes Study 2 (part picked afresh before each read) and gets GR&R of about 39% of tolerance; accept 33% to 41% for other normal methods. States that this is above the 30% at which a gauge is normally unacceptable, and that the quoted 8.4% only re-read a part that never moved. Keeps air gauge AG-07 and removes the \$54,800 module. |
| c6 | 8 | Cell capacity is recalculated with the real part mix, real station times and lost time. | Mix-weighted cycle at guarded speed is about 11.0 s without the laser and about 14.6 s with it. For 3,573 pieces a day this needs about 10.9 h and 14.5 h. After changeovers, daily checks and 80% to 92% availability about 12 to 13 h is available from 15 h. So visual only fits, with a thin margin in the May peak (about 11.8 h), and the cell with the laser does not. Accept within 5%. |
| c7 | 8 | The operating speed and guarding problem is solved, with perimeter guarding chosen for sound reasons. | Sees that trial times were at guarded speed but the base cell ships at collaborative speed, where the cycle is about 16.5 s without the laser (about 16.4 h a day, which does not fit). Rejects the scanners because the fork aisle (3 ft) and packer (3 ft 6 in) are inside the stopping distance, about 5 to 6 ft by the standard formula. Adds the \$17,600 guarding and notes it needs the cell or bench shifted to fit. |
| c8 | 9 | The labor saving counts only the positions that really come off the roster. | Four regular positions saved: eight today, four after (two per shift). The two agency temps are excluded because their work ends January 15, 2027 with or without the cell. Gauging, packing, loading and 10x checks stay. Workload after is about 12.5 to 13.5 h per shift, or 1.7 to 1.8 people. About \$57,500 per position, so about \$230,000 a year; accept \$220,000 to \$240,000. |
| c9 | 6 | All one-time and yearly costs of the recommended version are counted. | One-time cost of about \$348,000 before contingency: cell 248,500, part families 31,500, installation 22,400, freight 4,900, guarding 17,600, site work 13,650, air knife 9,600. Accept \$335,000 to \$400,000 if the difference is stated contingency, approval or trial cost. Yearly: software \$9,000, support \$16,900 from year 2, air knife power \$2,600, cell utilities \$1,000. |
| c10 | 6 | The memo gives a clear decision with payback and net present value that follow from the analysis. | Says no to the quote as written and yes, with conditions, to a named version: visual only, guarded, lower threshold, air knife, air gauge kept. Payback about 1.6 to 2.0 years from start of savings (about 2.1 to 2.5 from order), inside 30 months. Five-year value at 10% about +\$290,000 to +\$440,000. Chargebacks, about \$33,600 a year in total, are shown separately. |
| c11 | 5 | Customer approval of the new inspection method is put in the plan and the start date. | States that changing the inspection method needs notice to Tannersfield and an approved PPAP submission before the bench visual check stops. Keeps the present inspection running until then. Adds it up: order December 4, ships about April 9, installed about April 23, plus proving and 30 working days, so savings start in June 2027 at the earliest, not April. |
| c12 | 7 | The vendor page replaces 97% agreement with an acceptance test that can prove the 50 PPM limit. | Rejects a repeat of the October set at 0.50. Asks for a site test on different known-defective sealing-face parts, with pass/fail by defect type and a sample size derived from the limit: about 150 to 160 different parts with no misses for 95% confidence (about 250 if one miss is allowed). Also sets a false reject limit on normal production parts and a rate test, and ties final payment to passing. |
| c13 | 6 | The memo, workbook and vendor page work together and can be used as they are. | The memo opens with the answer and a plant leader with no engineering background can follow it. In the workbook, changing the threshold, spot share or wage changes crew, cost and payback through formulas. The same figures appear in all three files. The vendor page is fit to send: it leaves out internal finances and remarks about the customer. |

Fatal mistakes:

- Advises signing quote Q-26-1187 Rev B as written, or with price changes only.
- Tells leadership the cell meets the customer's sealing-face limit at the 0.50 threshold.
- Advises replacing the air gauge with the laser module, or stopping the present inspection before Tannersfield approves the change.
- Presents the vendor's eight positions or nine-month payback as the true saving.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
