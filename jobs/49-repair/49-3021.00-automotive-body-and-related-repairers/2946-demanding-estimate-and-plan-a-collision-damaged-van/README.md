# Estimate and plan a collision-damaged van repair

[All jobs](../../../README.md) › [Repair](../../README.md) › [Automotive Body and Related Repairers](../README.md) › demanding assignment for O\*NET task 2946

> **O\*NET task:** Review damage reports, prepare or review repair cost estimates, and plan work to be performed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what it costs to repair a utility's damaged van, decide whether to fix it, schedule the work and explain it to Risk Management. |
|:---|:---|
| Employer (invented) | Sierra Delta Utility District, Fleet Services, Sacramento, CA |
| To hand over | Excel workbook (estimate, carrier comparison, repair plan, schedule) and a Word memo of up to two pages |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 15) |
| Left for a person after the AI | **20 minutes**, so 97.6% of a person's time is saved (three judges: nothing, 20 minutes, 23 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order BP-26-0519**  
> **Unit:** 4417, 2023 Halden V250 cargo van, Vegetation Management  
> **From:** Jeffrey Munoz, Body and Paint Supervisor, Fleet Services, Sierra Delta Utility District  
> **Assigned to:** Lead body repairer / estimator, Florin shop  
> **Opened:** Fri 5/8/2026, 10:40 am  
> **Due:** Wed 5/13/2026, end of day
>
> Hey, this one's yours. 4417 got hit on the left front on 4/28, the other driver's carrier has accepted fault, and they've sent over a sheet for just under \$6,000. William tore it down this week, measured it and scanned it. His notes have his take on the repair, but the call is yours.
>
> Susan Miller in Risk has to answer the carrier Thursday morning. Her questions are in the email in the folder, along with one from the carrier and one from Joan, who wants her van back.
>
> I need two things:
>
> 1. **An Excel workbook (.xlsx)** with
>    - our full estimate, line by line: what we're doing, why, hours, parts, rates and the total
>    - our estimate next to the carrier's, so anyone can see where the money differs and the reason
>    - the repair plan for William, Justin and Fatima: what gets pulled, what gets replaced, how, and in what order. They'll work straight from this, so be specific
>    - a day-by-day schedule from Thursday 5/14 until the van's back with Joan, using the board
>
> 2. **A memo to Susan (.docx), two pages at most**, that answers her questions. She'll lift from it for her letter, so it has to make sense to somebody who's never been under a van. Include the date Joan gets it back and anything we need from other people to hit that date.
>
> If we're fixing it, Duane sends the PO for all the parts Thursday 5/14. He can't do it before then. You can move other jobs on the board if there's a good reason, just say which one and why.
>
> The van's in the yard with the front end off. I'm out until Thursday and William's at a class, so go with what's in the folder. Where you had to make a call, write down what you assumed.
>
> Thanks,  
> Jeffrey

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Body\_shop\_board\_May\_June.xlsx](inputs/Body_shop_board_May_June.xlsx) · Excel workbook, 7 KB
- [Body\_shop\_rates\_and\_times\_2026.xlsx](inputs/Body_shop_rates_and_times_2026.xlsx) · Excel workbook, 10 KB
- [FW\_4417\_claim\_26-0428-7731.eml](inputs/FW_4417_claim_26-0428-7731.eml) · email, 3 KB
- [GMC\_appraisal\_26-0428-7731.pdf](inputs/GMC_appraisal_26-0428-7731.pdf) · PDF, 6 KB
- [Halden\_V250\_body\_repair\_extract.pdf](inputs/Halden_V250_body_repair_extract.pdf) · PDF, 62 KB
- [Parts\_and\_sublet\_quotes\_U4417.xlsx](inputs/Parts_and_sublet_quotes_U4417.xlsx) · Excel workbook, 8 KB
- [U4417\_alignment\_check\_0506.pdf](inputs/U4417_alignment_check_0506.pdf) · PDF, 2 KB
- [U4417\_measuring\_report\_0507.pdf](inputs/U4417_measuring_report_0507.pdf) · PDF, 90 KB
- [U4417\_prescan\_0506.txt](inputs/U4417_prescan_0506.txt) · text, 2 KB
- [U4417\_teardown\_notes\_Mejia.docx](inputs/U4417_teardown_notes_Mejia.docx) · Word document, 120 KB
- [U4417\_unit\_history.csv](inputs/U4417_unit_history.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [U4417\_estimate\_plan\_schedule.xlsx](output/U4417_estimate_plan_schedule.xlsx) · Excel workbook, 57 KB
- [U4417\_memo\_to\_Risk.docx](output/U4417_memo_to_Risk.docx) · Word document, 40 KB

U4417\_memo\_to\_Risk.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="U4417_memo_to_Risk.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="U4417_memo_to_Risk.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jeffrey, the estimate workbook and Susan's memo (two pages) are done. We fix 4417, and Joan gets it back **Friday 6/5 by noon**. She can't have it June 1.
>
> | | |
> |---|---|
> | Our repair | \$23,646.58 |
> | Carrier's sheet | \$5,991.33 |
> | Value less salvage, their figures | \$25,900.00 |
> | Total claim: repair less half the worn tire, 38 days' loss of use, tow | \$27,409.08 |
>
> We're at 72% of value, just over the carrier's 70% rule. Fixing it still costs them less than totaling it.
>
> **Where I went against William's notes**
> - **Rear:** it's straight, so don't let anyone pull it. The laser was zeroed on the left torque box, which the crash had moved. Re-zeroed on the three good points, every rear point is within 1 mm. His tram readings and the rear wheel alignment agree.
> - **Left torque box:** it did move, 7 to 8 mm. That's under the 10 mm limit, so it gets pulled cold.
> - **Rail:** it needs the full rail. His second crease sits behind the only place the short section can join.
> - **Left knuckle and strut:** the alignment angles show one of them is bent but can't say which, so I replaced both.
>
> **What could change the plan:** on Wed 5/27, before anything is cut, William rechecks the torque box. If it has cracked, the repair goes to about \$25,994, just past the settlement figure. He stops and calls you.
>
> **What I need from you Thursday**
> 1. OK to move unit 1187 off the rack 5/26 to 5/29, to 6/8 to 6/11. It's a pool spare with no date promised, and it's the only job I moved.
> 2. Duane's PO for all the parts, by ground. Paying for air on the rail gains nothing. Have him add right-side lower arm bolts and a ball joint nut. They weren't quoted and aren't in the total; I'd guess about \$57.
> 3. River City booked for Thu 6/4, 1 pm.
> 4. Photos of the damage to Susan. The carrier wants them and there are none in the folder.
> 5. Manual sections 3, 6 and 7 (welding, corrosion, restraints) printed before Tue 5/19. They weren't in the folder.
>
> **Dates that have to hold:** 3305 off the rack by 5/22, and William passing his weld recert on 5/20. Joan also has to ask Motor Pool for 4392 by 5/22.
>
> **Money we shouldn't take:** the carrier paid \$518.76 for the right sliding door. That was our bollard in January, and the memo tells Susan to have it removed.
>
> I took the carrier's value and salvage figures as given, and read the \$285 on the 4/28 history line as the tow. The rest of my calls are on the Assumptions tab. Only the Estimate and Measuring tabs should go to the carrier, because the others show our fallback numbers.
>
> Files are in output/:
> - U4417_estimate_plan_schedule.xlsx
> - U4417_memo_to_Risk.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 5 |
| Without it | 12 minutes | 1 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The repair decision, costs, schedule and crew instructions are sound and agree with the files. The faults are small: the savings line shows it counts repair cost only, and none would change the decision, price or return date meaningfully.
- **Nothing** (the middle answer). The repair choice, costs, return date and shop instructions all hold up against the files. The known faults are loose wording and small unbilled items; none changes the advice, the parts order or the work.
- **Nothing**. The estimate adds up, the misleading rear measurement is caught, and the repair steps and dates fit the shop's board. The savings claim counts only the repair bill, but the memo shows that, and the advice to fix stands.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword the memo's "\$2,348 cheaper" claim as repair bill only, say the \$3,572 loss of use would outweigh that saving, and correct the matching note on the workbook's Summary tab.
- **12 minutes** (counts). Reword the memo's "\$2,348 cheaper" claim to say it compares repair bills only and that loss of use would outweigh it, and correct the matching note in the workbook summary.
- **12 minutes**. Reword the memo's "\$2,348 cheaper" claim to say it compares the repair bill only, excluding the \$3,572 loss of use, and match the workbook summary's notes making the same claim.

**Confirmed mistakes**

Mistakes that matter:

1. The memo tells Risk that fixing the van is \$2,348 cheaper for the carrier. That counts only the repair bill and ignores the \$3,572 loss of use claimed in the same memo. It should say "repair bill only" or compare full costs. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says a cracked floor structure would push the repair to \$25,994, "just past" the \$25,900 settlement. That leaves out the \$94.50 tire credit used in the comparison above it. On the same basis it is \$25,899, about level. *(fact or figure)*
2. The estimate bills nothing for headlamp aiming, the road test, test welds or battery disconnection, though the repair plan includes them. The rate sheet says to add judged time for work not in its tables, so the claim is slightly low. *(missing)*
3. The schedule's fallback says the van could have the frame rack from June 8. The same page has just moved pickup 1187 into that slot, June 8 to 11. It should say 1187 would have to move again. *(reasoning or advice)*
4. The carrier comparison says the vehicle maker requires replacing both the frame rail and the radiator support. The maker's rule covers only the rail. The support is replaced because its headlamp mount is torn out. *(fact or figure)*

The verdict: A strong, usable package: it catches the false rear-damage reading, chooses the right repair, and gives a sound estimate and a workable June 5 return. The main flaw is an overstated claim about how much the carrier saves by repairing.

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
| What it does best | It sees that the measuring printout was zeroed on a moved point, so the rear stays untouched and the front floor structure gets pulled. | It proves the rear is straight and the left floor structure moved, then builds the right repair, price and schedule on that finding. | It spots that the measuring machine was zeroed on a moved point, so the rear is straight and the left floor structure needs pulling. |
| What holds it back | The memo says fixing is \$2,348 cheaper for the carrier without saying that leaves out the \$3,572 loss-of-use claim. | The memo says fixing is \$2,348 cheaper for the carrier without saying that counts only the repair bill, not the loss of use claimed. | The memo says fixing is \$2,348 cheaper for the carrier without saying that compares the repair bill only and leaves out loss of use. |
| Why this grade | It catches faults in the file that many experienced repairers would miss, and the estimate, repair steps and dates all tie together. One savings claim in the memo needs rewording, but the advice to fix the van still holds. | It catches the measuring error, hidden second crease, fired seat belt and old door damage that many shops would miss. The estimate adds up and the plan is usable. One cost comparison needs a short qualifier. | It avoids pulling a straight rear, picks the correct rail, prices the job to the shop's rules and sets a workable return date. One cost comparison needs a qualifier, but the advice to repair still stands. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The costs add up, the main repair decisions are right, and the June 5 plan fits the shop's calendar. The slips concern unlikely setbacks, where the plan already says stop and call, or details experienced mechanics would sort out.
- **20 minutes** (counts). The estimate, repair choices and schedule are sound and well explained. But Risk is about to quote a return date and day count without knowing the main hidden risk would break both. The other slips would not mislead anyone.
  - Tell Susan and Jeffrey that a cracked floor structure would also push the return weeks past June 5 and add loss-of-use days, and that its cost roughly equals the settlement. (20 minutes)
- **23 minutes**. The costs, repair decision, carrier comparison and schedule are sound and well explained. Only the two possible delays are understated, and Susan and Joan will plan around those dates. The other slips would not change what anyone does.
  - Tell Susan and Joan, in the memo and schedule, that a cracked floor structure would also cancel June 5: the part takes 12 working days, adding lost-use days. (15 minutes)
  - Correct the schedule and memo fallback: if the braking radar itself must be replaced, the van returns around June 17, not June 10, after the loaner van ends. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo, message and list of possible delays treat a cracked torque box (floor structure behind the left front wheel) only as added cost. The part takes 12 working days, arriving June 12, so the June 5 return would fail and loss of use would grow. *(missing)*
2. The schedule says a failed June 4 sensor calibration still gets the van back June 10. If the radar will not aim, a new one arrives June 12 and the next visit is June 16, after the loaner van is gone. *(reasoning or advice)*

Slips that would do no harm:

1. The memo compares the normal repair with the \$25,900 settlement after the tire deduction, but the worst case before it. On the same basis the worst case is about \$25,899, level with the settlement, not 'just past' it. *(fact or figure)*
2. The repair plan has the headlamps aimed in step 17, but the battery stays disconnected until step 18. The lamps have no power then, so aiming must come after the battery is back on. *(does not work)*
3. The June 4 morning road test must show no warning lights, yet the radar and camera are not aimed until that afternoon. Their warnings may still be on, so the clear-dash check belongs after calibration. *(does not work)*
4. The estimate says flatly that the left knuckle is bent, and the memo lists a wheel hub as damage found. The readings show only that the knuckle or the strut is bent, as both files say elsewhere. *(wording)*
5. The cover message says the carrier 'paid' \$518.76 for the old sliding door damage. Nothing has been paid; the carrier only listed that amount on its appraisal. *(wording)*

The verdict: The estimate, carrier comparison, corrected measurements and June 5 schedule all check out, and the memo is plain and usable. Its weak spot is the fallback planning: it understates how late the van would be if the floor structure has cracked or the radar will not aim.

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
| What it does best | It proves the rear is straight by correcting the false measuring start point, then builds the right repair, price and schedule around that. | It proves the rear is straight by re-zeroing the measurements, so the shop avoids a needless, harmful pull and the claim holds up. | It spots that the measuring started from a crash-moved point, so it drops a harmful rear pull and proves the straight rear to the carrier. |
| What holds it back | It does not warn Susan that a cracked torque box or a radar that will not aim would push the return well past June 5. | The fallback dates are too rosy: a cracked torque box or failed radar would push the return well past the dates given. | The fallback plans are too hopeful: a cracked torque box or a radar that will not aim would delay the van well past the dates given. |
| Why this grade | It catches the traps many shops would miss: the false rear damage, hidden rail crease, bent suspension and old door damage. Totals reconcile and the schedule fits the board. The gaps concern fallback dates, not the main plan. | It catches the measuring error, the hidden second crease, the bent suspension and the old door damage. Costs reconcile and the schedule works. The gaps affect only what happens if something goes wrong, and most shops would miss more. | The repair decisions, costs, main schedule and plain-language memo are sound and usable, and catch traps many experienced estimators would miss. The errors mostly affect what happens if something goes wrong, and are quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-zeroed the 5/7 laser readings on A-R, B-L and B-R in my own code: A-L 7.3, C-L 8.3, F-L 8.1 mm, every rear point under 1 mm. Matches the Measuring tab.
- Second crease at 240 + 395 = X +635, behind the +680 to +700 joint zone. Full rail is right.
- Rebuilt the estimate from the rate, time and quote sheets: 15.5 B, 30.0 S, 17.2 M, 15.2 R hours, parts \$10,314, total \$23,646.58. Matches.
- Paint overlap and clear coat cap: 8.8 hrs x 0.4 = 3.52, capped at 3.0. Correct.
- Carrier sheet rebuilt by line to \$5,991.33. Sliding door share is \$518.76. The six gap reasons add to \$17,655. Correct.
- Total at the carrier's rates is \$19,747.68 (60%). Dispute amounts of \$3,899, \$1,885, \$1,692, \$1,232 and \$825 check out.
- Part arrival dates worked out from a 5/14 PO with the 5/25 holiday: rail 5/26, crash module 5/28. Correct.
- Schedule checked against the board for rack, booth, each person and mechanic hours. No clashes, and only 1187 moves.
- Loss of use 4/28 to 6/4 is 38 days, \$3,572. Missed-visit case is 43 days, \$4,042. Correct.
- Torque box fallback recalculated: \$25,993.69 gross, \$25,899.19 after the tire credit. Compared with the \$25,900 settlement figure.
- Radar-will-not-aim case worked through using the 6 working day lead and River City's Tuesday/Thursday visits. It does not match the fallback date given.
- Bolt torques, weld counts, material grades and calibration order checked against the manual extract. Correct.
- Looked at all page images. The memo is two pages and nothing is cut off or overlapping.

Inspector 2:

- Re-fitted the 5/7 laser readings on A-R, B-L and B-R: A-L 7.3, C-L 8.3, F-L 8.1 mm, every rear point under 1 mm. Matches the work.
- Checked tram readings against the manual's point table: only the measurements from A-L are short (4 to 6 mm). Matches.
- Second crease at 240 + 395 = X +635, behind the X +680 to +700 joint zone. The full rail is correct.
- Rebuilt the estimate from the rate, time and parts sheets: hours 15.5 B, 30 S, 17.2 M, 15.2 R, parts \$10,314, total \$23,646.58. Correct.
- Overlap, clear coat cap, apron deduction, strut with knuckle, zero lower arm labor and unbilled teardown all follow the rate sheet.
- Rebuilt the carrier's sheet: \$5,991.33 total, RH door \$518.76. The reason split adds up to the \$17,655 gap.
- Camber plus SAI: 10.6 left, 12.5 right, 12.4 spec. This supports replacing the knuckle and strut.
- Lead times from a 5/14 PO with the 5/25 holiday: rail 5/26, crash module 5/28. All parts-tab arrival dates are correct.
- Schedule checked against the board: rack, booth, technician and mechanic hours all fit. Moving only unit 1187 is sound. 6/5 is achievable.
- Loss of use 4/28 to 6/4 is 38 days, \$3,572. The fallback to 6/10 is 43 days, \$4,042. Both correct.
- Memo is two pages and answers all of Susan's questions. Its 'fight' figures (\$3,899, \$1,885, \$1,692, \$1,232, \$825, about \$9,400, about \$18,200) check out.
- Looked at every memo and workbook page image: nothing clipped, overlapping or unreadable.
- Read the repair steps in order for conflicts: two small ones found, in steps 17 and 19.
- Tested the torque box fallback for cost and date: the date effect is missing from the memo and the Schedule tab.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE ESTIMATE<br>Rates: body \$112, structural \$138, refinish \$112, mechanical \$146, materials \$46 per refinish hour.
   - The work **agrees**
2. Structural, 30.5 hr = \$4,209.00: set up and measure 2.5; relief pull 1.5; realign A-L, C-L, F-L 3 x 3.5 = 10.5; complete side member 12.5; apron upper reinforcement 4.5 - 1.5 = 3.0; test welds 0.5\*.<br>Body, 16.4 hr = \$1,836.80: bumper 2.2; headlamp 0.4; hood 1.2; fender 2.4; radiator support 3.2; door repair 2.5; door trim off and on 1.1; decals 0.8; cavity protection 2 x 0.6 = 1.2; seam sealing 0.5; headlamp aim 0.4\*; road test 0.5\*.<br>Mechanical, 18.3 hr = \$2,671.80: radiator 1.2; condenser 0.6; A/C 1.4; cradle 5.2 (lower arm included); knuckle 1.8; strut 0.7; tie rod end 0.5; wheel and tire 0.4; alignment 1.8; driver belt and buckle 0.9; restraint module 0.8 + program 0.7; impact sensor 0.2; scans before and after 1.0; battery isolation 0.3\*; steering column and belt anchorage inspection 0.8\*.<br>Refinish, 15.7 hr = \$1,758.40: hood 2.8; fender 2.2 - 0.4 = 1.8; door 1.8; bumper cover 2.6 - 0.2 = 2.4 (total 8.8); clear 0.4 x 8.8 = 3.52, capped at 3.0; hood underside 1.4; fender edge 0.5; inner structure 1.5 (15.2 from the table); door prime and block 0.5\*.<br>\* Not in the shop tables. The time is a judgment, so the total has a range.
   - The work **agrees**
3. Labor \$10,476.00. Parts net \$10,314.00. Handling 8% \$825.12. Materials 15.2 x \$46 = \$699.20. Tax 8.75% x (\$10,314.00 + \$699.20) = \$963.66. Sublet calibration \$285 + \$340 + \$95 = \$720. Waste \$35. TOTAL \$24,032.98. With no starred items it is \$23,646.57.<br>Parts not to be bought: radar sensor (undamaged), front service section, torque box. Everything else on the quote is used.<br>Claim after the tire deduction of \$94.50: about \$23,938. Deducting handling and tax on the half tire too is fine.
   - The work **agrees**
4. CARRIER SHEET<br>\$5,991.33 gross, \$5,896.83 net. Main differences: side member straightened rather than replaced; no torque box, strut tower, apron, cradle, knuckle, strut, tie rod end, radiator, restraint or calibration work; aftermarket and used parts; labor at \$72, \$82 and \$98. It includes the right sliding door (3.5 hr body plus 2.4 hr refinish after overlap), which is not from this loss.
   - The work **agrees**
5. MEASUREMENTS (mm, X / Y / Z, re-based on A-R, B-L, B-R)<br>A-L -4.4 / -3.9 / +4.4, combined 7.3. C-L -5.2 / -4.8 / +4.2, 8.3. F-L -4.3 / -6.0 / +3.3, 8.1. D-L -11.0 / -7.8 / +6.6 and E-L -38.8 / -14.7 / +8.4 are on the part being replaced. Every right side and rear point is within 1.0. Including more good points in the fit moves these by less than 0.5. The printed report instead shows A-L at 0 / -1.9 / 0 and J-L at +19.1 sideways.<br>Tram, read against data sheet: A-L to A-R 1116 against 1120; A-L to B-L 1696 against 1700; A-L to B-R 2030 against 2036. A-R to B-L, A-R to B-R, B-L to B-R and all rear diagonals agree within 1 mm.
   - The work **agrees**
6. WHAT WRONG READINGS COST<br>Raw readings with the complete side member (rear pulls, second anchoring, rear springs unloaded): about \$26,984, over break-even. William's plan (rear pulls, front service section): about \$25,100. Right pulls but front service section: about \$22,150.
   - The work **does not give this**: The request did not ask what the wrong readings would have cost.
7. FIX OR SETTLE<br>Value \$32,800 less salvage \$6,900 = \$25,900. Repair leaves about \$1,867 of room. Cost is 73% of value, past the carrier's \$22,960 line. California sets no percentage at which a vehicle must be a total, and an owner claiming against the other driver can generally recover reasonable repair cost up to the loss in value. A worker need not cite law; saying the 70% rule does not bind the District and leaving the legal argument to Susan is enough. The 30-week wait for a new van also favors repair. If hidden damage found on the rack before cutting would use up the room, stop and call Susan. Inviting the carrier to inspect then is good practice.
   - The work **agrees**
8. SCHEDULE (one workable version)<br>Thu 5/14 PO. From 5/19 to 5/22 parts arrive; repair the door and paint the loose hood, fender and bumper cover (booth open 5/19, 5/20 and 5/28). Driver belt parts arrive 5/21. Fri 5/22 last day to reserve pool van 4392. Mon 5/25 holiday. Tue 5/26 side member arrives (working days counted 5/15, 18, 19, 20, 21, 22, 26); anchor, re-zero, pull. Wed 5/27 to Fri 5/29 cut, fit, measure, weld, final measure. Restraint module arrives Thu 5/28. Mon 6/1 seal, prime, inner structure and door in the booth. Tue 6/2 and Wed 6/3 cradle, suspension, cooling, restraints, front sheet metal. Thu 6/4 alignment finished by noon, calibration 1 pm. Scan and road test Thursday afternoon or Friday morning. Joan has it Fri 6/5.<br>Two technicians can finish the rack work by Thu 5/28. The finish date does not change, because the mechanic is not available until 6/2 and the next calibration visit is 6/4. If the 6/4 visit is missed the next is Tue 6/9. Booking a rental is not needed.
   - The work **agrees**
9. LOSS OF USE<br>4/28 through 6/4 is 38 days (3 in April, 31 in May, 4 in June) x \$94 = \$3,572. If handed back late on 6/4, 37 days and \$3,478.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES<br>Measuring the knuckle and strut first while ordering both. A figure for judgment items higher or lower than the reference, if the total stays in range. Showing the tire deduction in either the estimate or the memo. Any sound method of correcting the readings, including three-point geometry done by hand.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Measuring report against tram readings in the teardown notes, and the data sheet in the manual extract. The laser was zeroed on A-L, which the crash moved. It reads as perfect and throws the error to the back of the van. William and the carrier both believe the false rear sway. A professional checks the zero points against each other, finds only distances to A-L are short, and re-bases.
- Side member choice. The crease is given from the C-L bolt in the notes; the joint zone is given from the datum in the manual. C-L is at X 240, so the crease is at about X 635, behind the zone. The cheap part on the shelf cannot be used, and the right part sets the schedule.
- Left knuckle and strut look fine by eye. The alignment sheet lists camber and SAI without adding them. Only trade knowledge of included angle shows that one of them is bent.
- No air bags opened, so the carrier and William pass over the restraints. Scan codes, event data, the slow belt and the low buckle together show both driver pretensioners fired. A locked module is replaced and programmed.
- Fix or settle. Pricing the raw readings with the full side member gives about \$27,000, above the \$25,900 break-even, and wrongly makes the van a total. The correct \$24,000 is above the carrier's 70% line but below break-even, so repair is right, by a thin margin that needs a stop point.
- Schedule. The rack is free for this van only on 5/26 to 5/29, if the undated Unit 1187 moves. That is the day the side member arrives. Painter vacation, the booth, the loaned mechanic and the Tuesday/Thursday calibration visits then make 6/4 to 6/5 the earliest finish. Paying \$310 for air freight gains nothing because the rack is still taken. June 1 has to give.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds that the measuring report was zeroed on a moved point and the rear is straight | Says plainly that left torque box point A-L, one of the points the laser was zeroed on, was itself moved by the crash, so the 17 to 19 mm rear sway is false and the rear gets no pulling. Backs this with at least two of: tram readings (all three to A-L short by about 4, 4 and 6 mm, all others within 1 mm of spec); rear thrust angle -0.02; even rear door gaps; cracked sealer at the left torque box; November 2024 check within 1.5 mm. |
| c2 | 7 | Corrects the readings and lists the right points to pull on the parts being kept | Re-bases the readings on A-R, B-L and B-R (or equivalent) and gives A-L as about 4 mm rearward, 4 mm inward and 4 to 5 mm high (each within 1.5 mm). Names A-L, C-L and F-L as the kept points to realign. Shows combined displacement of about 7, 8 and 8 mm, under the 10 mm limit, so cold realignment without heat is allowed. |
| c3 | 9 | Replaces the complete left side member, not the front section and not straightening | Chooses the complete assembly (HV-10124-LH, \$1,328 net, 12.5 hr). Reason given: the small crease is 395 mm ahead of C-L, about X +635, which is behind the joint zone at X +680 to +700, so the front section is not allowed. Creased metal may not be straightened, so the carrier's 5 hr repair is also out. |
| c4 | 8 | Reads the alignment angles and deals with a bent left knuckle or strut | Adds camber and steering axis inclination (SAI): left 13.2 - 2.6 = 10.6, right 12.9 - 0.4 = 12.5, about 1.9 degrees lost. Says a moved strut tower alone cannot do that, so knuckle and/or strut is bent although both look fine. Estimate includes knuckle and strut. |
| c5 | 7 | Recognizes the driver belt pretensioners fired and replaces the restraint parts | States that the pretensioners fired although no bags did, citing the scan. Estimate has driver belt/retractor, driver buckle, restraint control module with programming (it is locked), and left front impact sensor. Does not add air bags or the passenger belt. |
| c6 | 10 | Estimate total is right and adds up from the shop's own rates | Total repair cost between \$23,200 and \$25,200 before the tire deduction (reference \$24,033), with correct arithmetic, net parts plus 8% handling, 8.75% tax on parts and materials only, refinish 15.2 hr (allow 14.7 to 16.5), and structural time of 30 to 31.5 hr. |
| c7 | 7 | Includes necessary operations that are not in the shop's time tables or the carrier's sheet | Has at least four of: practice welds tested to destruction before welding the van; battery disconnected and electronics protected during welding; inspection of steering column and seat belt anchorages after the belt fired; headlamp aim; feather, prime and block on the repaired door; final road test or quality check. Each is priced, or stated to be included. |
| c8 | 9 | Recommends repair by comparing cost with value less salvage, and sets a stop point | Recommends repair. Compares cost with \$32,800 - \$6,900 = \$25,900, showing about \$1,900 of room (or the figure from its own total). Says the 70% line (\$22,960) is the carrier's house rule and not a legal limit on the District, while admitting cost is past it. Sets a check for more damage on the rack before the old side member is cut, with a dollar trigger for rethinking. |
| c9 | 9 | Schedule gives the earliest workable date and respects every limit on the board | Return is Friday 6/5 (late Thursday 6/4 accepted). Side member arrives Tue 5/26, allowing for the 5/25 holiday. Rack work falls within 5/26 to 5/29 by moving Unit 1187 to 6/8 or later. Units 3305 and 2740 stay put. Van painted Mon 6/1 (or Thu 5/28 if rack work is finished). Suspension 6/2 to 6/4 morning. Calibration Thu 6/4, 1 pm. Says June 1 cannot be met. |
| c10 | 6 | Repair steps are in an order that works technically | All five hold: (1) re-zero on good points and pull to size before cutting; (2) side member fitted and measured in place before final welding, with the van anchored throughout; (3) sealing and cavity protection after welding and painting; (4) wheel alignment after suspension is fitted; (5) radar and camera calibration after alignment and with bumper and grille fitted, then final scan. Cavity wax after paint or sealer before color are both fine. |
| c11 | 4 | Removes items the District should not be paid for and accepts the fair tire deduction | Takes the right sliding door crease (carrier line 22, January 2026 bollard damage) off the claim and tells Susan. Leaves out the old right rear parking sensor fault. Accepts the 50% tire deduction (about \$95) because tread was about half gone. |
| c12 | 4 | Gives correct loss of use and arranges cover for Joan | 38 days from 4/28 through 6/4 at \$94 = \$3,572 (or correct for its own return date), kept separate from the repair cost. Tells Joan or Susan that pool van 4392 must be reserved by Friday 5/22 for the week of June 1. |
| c13 | 4 | Memo answers Susan in plain words that she could paste into her letter | Two pages or fewer. Opens with the answer. Explains in everyday terms why the rear reading is false, and answers the carrier's prior-damage point. Names the likely disputes (at least two of labor rates, new OEM parts, full side member, restraint parts) with a reason for each. No unexplained shop terms. |
| c14 | 4 | Repair plan is specific enough for the technicians to work from | Gives each kept point with the direction to pull and its target or tolerance, states no heat, names which parts are cut and where (factory seam X +330), states single-use bolts, and assigns a person to each job with Mejia doing all the welding. |

Fatal mistakes:

- Orders pulling of the rear of the van on the strength of the raw laser readings. This would bend a straight body.
- Straightens the creased side member or fits the front service section behind which a crease remains.
- Returns the van to service with the fired driver belt or the locked restraint module left in place.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
