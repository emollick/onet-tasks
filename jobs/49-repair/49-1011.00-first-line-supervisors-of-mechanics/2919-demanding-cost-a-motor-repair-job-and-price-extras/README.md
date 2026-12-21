# Cost a motor repair job and price extras

[All jobs](../../../README.md) › [Repair](../../README.md) › [First-Line Supervisors of Mechanics, Installers, and Repairers](../README.md) › demanding assignment for O\*NET task 2919

> **O\*NET task:** Compute estimates and actual costs of factors such as materials, labor, or outside contractors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out actual and final cost of an eight-motor repair job, then write the customer's extra work price letter and a note to the boss. |
|:---|:---|
| Employer (invented) | Blue Creek Armature & Machine, Inc., Charleston, WV |
| To hand over | Excel cost workbook, customer letter in Word, and one-page internal note in Word |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 20) |
| Left for a person after the AI | **7 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 7 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order ticket 58812**  
> **Opened:** Monday, August 17, 2026, 8:20 AM  
> **From:** Ngozi Wallace, Operations Manager  
> **Assigned to:** Shop Supervisor, Motor Shop  
> **Job:** 26-1183, Quincy Specialty Polymers, eight motors  
> **Due:** Wednesday, August 19, 10:00 AM
>
> All eight Quincy motors are open and inspected. I need the cost of this job worked out, and a price to Quincy for the extra work.
>
> Please give me three things:
>
> 1. **Cost workbook (.xlsx).** For each motor: actual cost through August 14, cost to finish, final cost, what we will bill, and margin. Then the whole job. Show labor by operation, material and outside services, so I can follow any number back to its source. Keep formulas live.
>
> 2. **Letter to Bruce Nunez at Quincy (.docx), for my signature.** The extra work request under their specification. One line per motor with one firm price each, including the motors that need nothing. He also asked a question about K-401 in his email. Answer it. He signs from this letter, so it has to stand without the workbook.
>
> 3. **Note to me (.docx, one page).** Where the job ends up against what we quoted, why, and anything I need to decide or know before the letter goes out.
>
> Some ground rules:
>
> - Otis wrote suggestions on the inspection reports. Those are his first look. The scope of work on each motor is your call.
> - The book hours are from 2023. Correct them with the last twelve months of closed jobs wherever you estimate hours.
> - Vendor prices are in Fatima's packet. Use them as they are.
> - For the final cost, assume Quincy accepts what you recommend and the job ships September 18.
> - Give me firm numbers, not ranges. If you had to assume something, say so.
>
> The accepted quote, Quincy's specification, inspection reports, test floor log, oven recorder file, job cost, labor book, closed job hours, vendor quotes, and the emails from Bruce and Ravi are attached.
>
> Ngozi

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Q-26-0388\_accepted\_quote.pdf](inputs/Q-26-0388_accepted_quote.pdf) · PDF, 6 KB
- [QSP-ME-214\_rev4\_motor\_repair\_spec.pdf](inputs/QSP-ME-214_rev4_motor_repair_spec.pdf) · PDF, 5 KB
- [burnoff\_oven2\_recorder\_Aug2026.csv](inputs/burnoff_oven2_recorder_Aug2026.csv) · CSV table, 38 KB
- [closed\_job\_hours\_Aug25-Jul26.csv](inputs/closed_job_hours_Aug25-Jul26.csv) · CSV table, 69 KB
- [email\_Flores\_winding\_room.eml](inputs/email_Flores_winding_room.eml) · email, 1 KB
- [email\_Nunez\_extra\_work.eml](inputs/email_Nunez_extra_work.eml) · email, 2 KB
- [inspection\_reports\_26-1183.pdf](inputs/inspection_reports_26-1183.pdf) · PDF, 37 KB
- [job\_cost\_26-1183\_thru\_2026-08-14.xlsx](inputs/job_cost_26-1183_thru_2026-08-14.xlsx) · Excel workbook, 11 KB
- [shop\_labor\_book\_2026.xlsx](inputs/shop_labor_book_2026.xlsx) · Excel workbook, 9 KB
- [test\_floor\_log\_26-1183.csv](inputs/test_floor_log_26-1183.csv) · CSV table, 9 KB
- [vendor\_quotes\_26-1183.pdf](inputs/vendor_quotes_26-1183.pdf) · PDF, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-1183\_cost\_workbook.xlsx](output/26-1183_cost_workbook.xlsx) · Excel workbook, 168 KB
- [Letter\_Quincy\_extra\_work\_26-1183.docx](output/Letter_Quincy_extra_work_26-1183.docx) · Word document, 41 KB
- [Note\_to\_Ngozi\_26-1183.docx](output/Note_to_Ngozi_26-1183.docx) · Word document, 38 KB

Letter\_Quincy\_extra\_work\_26-1183.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_Quincy_extra_work_26-1183.docx, page 1" width="300"></a>

Note\_to\_Ngozi\_26-1183.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Ngozi_26-1183.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ngozi, the cost workbook, the letter to Bruce for your signature, and your one-page note are done. The job finishes at **\$2,117 margin (2.0%)** on \$105,325 billed and \$103,208 cost. As quoted, it would have made about \$8,873 on \$37,230. That starting margin is my own rebuild, because the quote file has no cost estimate.
>
> **Why it dropped:** we overheated the K-401 core in our own oven on August 12, so the \$18,900 restack is ours. Without it, the job makes \$21,017 (20%).
>
> | Motor | Scope | Extra price to Quincy |
> |---|---|---|
> | P-101A | Insulated bearing and shaft ground ring | \$1,213 |
> | C-204 | No rewind; the winding is good once dry | \$0 |
> | AG-310 | Rebuild at a UL listed shop; Quincy pays for the bracket only | \$1,886 |
> | P-118B | Replace; shorted winding, and repair is 68% of new | \$13,149 |
> | K-401 | Rewind and housing sleeve, ships September 18 | \$43,183 |
> | P-122 | Replace; repair is 85% of new | \$4,458 |
> | P-601 | Thrust bearing and ratchet pins; no sleeve | \$2,169 |
> | FD-701 | Rebabbitt both bearings; no rewind | \$5,137 |
>
> **Bruce's K-401 question:** the price is \$36,837 if it ships October 2 instead. With two weeks of blower rental, that costs him \$2,054 more than making September 18, so the letter recommends September 18.
>
> **Before the letter goes out:**
> 1. **Are you comfortable telling Bruce about the core?** The letter does. His spec requires both core test readings, and we can't bill him for damage we caused.
> 2. **Will you release the core to Monongahela now?** It must leave by August 25, with the coil slot data taken first.
> 3. **Will you approve 49.6 hours of K-401 overtime, including two Saturdays?** If the coil order slips one day past August 24, we miss September 18.
> 4. **Can AG-310 leave for Three Rivers by August 24?** They need 14 working days. The job loses \$1,286 on this motor.
>
> Call Bruce before he reads the letter, because he has already told his manager to expect a C-204 rewind.
>
> **Check before you sign:** the AR100 fit tables weren't in the packet, so I worked the bearing limits from standard tolerances. Please have the five out-of-limit readings on the Fits sheet checked against our copy. My other assumptions are listed in the workbook.
>
> Files are in output/:
> - 26-1183_cost_workbook.xlsx
> - Letter_Quincy_extra_work_26-1183.docx
> - Note_to_Ngozi_26-1183.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Repair decisions, prices, dates and totals agree with the source files, and the letter answers the customer's question and can be signed. The remaining slips are small wording points that change no price, decision or approval.
- **Nothing** (the middle answer). Prices, repair decisions and the K-401 answer are sound and trace to the source files. The slips are a loose date, a loosely worded instruction corrected beside the table, and rough margin labels. None changes a price or decision.
- **Nothing**. Prices, scope decisions, schedule and job totals agree with the shop's records, and the customer can sign from the letter. The known slips are small wording and explanation faults that change no price, decision or action.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. In the note's margin table, replace "Bearing extras" with the true split: about \$4,943 from base reconditioning prices and \$1,749 from extras, after confirming both against the workbook.
- **7 minutes** (counts). Check the split against the workbook, then reword that one table cell in the note to say base reconditioning earns about \$4,943 and the bearing extras about \$1,749.
- **10 minutes**. In the note's table, reword the reason for the P-101A, P-601 and FD-701 margin: about \$4,943 comes from the base reconditioning price and only about \$1,749 from the bearing extras.

### Confirmed mistakes

Mistakes that matter:

1. The note to the manager says "Bearing extras" drive the \$6,692 margin on three motors. The extras earn only about \$1,749; the other \$4,943 or so comes from the base reconditioning price. *(reasoning or advice)*

Slips that would do no harm:

1. The note blames a \$413 margin loss on two replaced motors and small hour changes. That figure also nets in savings, mainly \$880 of in-house work no longer done on AG-310. The replacements alone cost about \$1,277. *(reasoning or advice)*
2. The letter tells the customer the low C-204 insulation reading was taken the day the motor arrived. The shop's log shows August 4, five days after the July 30 receipt. The no-rewind conclusion still stands. *(fact or figure)*
3. The letter's opening asks the customer to initial every line in the table, but the table holds two alternative K-401 prices. Page 2 correctly says to sign only one of them. *(wording)*
4. The letter and the scope sheet give the P-601 bearing housing limit as 7.4814 inches, while the workbook's own calculation gives 7.4815. The housing passes either way. *(fact or figure)*

The verdict: Strong, usable work: the repair decisions, prices, K-401 dates and final \$2,117 margin all hold up, and the oven damage is owned openly. The weak spot is the manager's note, which misstates where some of the margin comes from; the letter has small slips.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | It makes the right repair call on all eight motors, including owning the oven-damaged core, and backs each with readings and traceable costs. | It makes the right call on every motor, including owning the core the shop overheated, and traces every price to its source. | It overrides the inspector's first-look scope correctly on every motor and owns the shop's oven damage instead of billing the customer. |
| What holds it back | The manager's note credits bearing extras for a \$6,692 margin that mostly comes from the base reconditioning price. | The manager's note credits bearing extras for \$6,692 of margin that mostly comes from base reconditioning prices. | The manager's note credits bearing extras for a \$6,692 margin that mostly comes from base reconditioning prices. |
| Why this grade | Prices, costs and repair decisions hold up against the files, and the customer can sign from the letter. It catches problems many supervisors would miss. The errors are in explanations and wording, not in any price or decision. | Costs, prices and repair decisions hold up against the files, and it catches problems many supervisors would miss. The customer can sign from the letter. The errors are in explanations and wording, not in any price. | Scope, prices, schedule and the K-401 answer hold up against the source files, and the letter can be signed nearly as is. The errors are in explanations, not in prices or decisions. Most supervisors would miss something costlier. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: every cell matched its saved value, there were no errors, and the six Summary checks read 0.
- Compared posted labor, material and outside costs with the job cost file: all lines match, and actual cost is \$19,594.50.
- Rebuilt the correction factors from the 712 closed-job lines by op and frame group: they match. Op 230 group D is 1.350, or 129.6 hours; op 320 is about 1.30.
- Rebuilt every firm price from the quote rates and vendor packet: \$1,213, \$0, \$1,886, \$13,149, \$43,183 (late \$36,837), \$4,458, \$2,169 and \$5,137 all hold.
- Repair or replace test under spec section 7: P-118B is 68% and P-122 is 85%, both replaced. K-401 is 49%, or 70% if the core were charged. All correct.
- K-401 schedule with Labor Day: coils land September 3 expedited or September 15 standard. 80 straight hours plus 49.6 overtime fits the 140 available. A one-day slip misses the tank. Correct.
- K-401 comparison for Bruce: \$43,183 against \$45,237 with two weeks of rental, a \$2,054 saving. Correct. The late job margin of -\$1,097 also holds.
- Oven recorder and loop tests: the K-401 part peaked at 875 F with spray at 0%, and the other five loads peaked at 668 to 673 F. Core loss was 2.9 then 7.9 W/lb. All stated correctly.
- Bearing fits worked from ISO k5, m5 and H6: the same five readings are out of limits, and the P-601 guide housing is in limits.
- Electrical calls for C-204, P-118B and FD-701 checked against the test log: C-204 is good once dry, P-118B has a turn short in phase C, and the FD-701 low PI does not apply above 5,000 megohm. All supported.
- Checked the page images of the letter and note: the note fits one page, the tables are readable, and the letter has a line for every motor.
- Checked the note's margin walk against the Quote vs final sheet: the total ties, but one step is mislabeled.

Inspector 2:

- Workbook recalculated in LibreOffice: about 11,000 numeric cells match the saved values, with no error cells and all Summary checks at 0.
- Source sheets compared with inputs: all 712 closed-job lines and every labor, material and outside posting match.
- Correction factors rebuilt by op and frame group: op 230 group D is 1.350 (129.6 h), op 320 is about 1.30. They match.
- All eight extra prices, both K-401 prices and the order total of \$105,325 rebuilt from the quote's rates and markups. They match.
- Bearing fits checked against k5/m5/H6 limits: the same five readings are out (K-401 ODE housing, P-118B DE journal, three on P-122), and the P-601 housing is in limits.
- 60 percent rule checked: P-118B 68% and P-122 85% mean replace, K-401 49% means repair, and IEEE 841 motors are correctly used.
- K-401 schedule checked: coils September 3, 80 straight hours plus 60 overtime hours available, and a one-day PO slip misses the tank. The late plan ships October 2 with \$8,400 of rental. All correct.
- Oven recorder and loop tests checked: 875 F peak, spray at 0%, core loss 2.9 then 7.9 W/lb. Absorbing the restack is right.
- C-204 and FD-701 test data support no rewind on either. The P-118B surge data show a phase C turn fault. Correct.
- Job margin of \$2,117 and the October 2 result of -\$1,097 recomputed. They match.
- Margin bridge in the note traced to the Quote vs final sheet: the total ties, but the description of the \$413 step is wrong.
- Letter and note page images viewed: readable, no overlaps, and the note fits one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fits used (inches). These are the usual ISO/ABMA limits that EASA AR100 follows: shaft k5 (m5 on larger sizes), housing H6. Journals, minimum: 6311 2.1654; 6312 2.3623; 6313 2.5591; 6316 3.1497; 6318 3.5434; 6320 3.9371; 6322 4.3308 (4.3312 for m5); 6324 4.7245 (4.7249 for m5). Housing bores, maximum: 6311 4.7253; 6312 5.1191; 6313 5.5128; 6316 6.6939; 6318 7.4815; 6320 8.4657; 6322 9.4500; 6324 10.2375. Accept differences of .0001-.0002. The out-of-limit seats are P-118B drive end journal, P-122 drive end journal, P-122 both housings, and K-401 opposite end housing. They fail under the looser H7 housing limit too. All other ball bearing seats pass.
   - The work **agrees**
2. Hour factors from closed jobs (actual divided by book): 210 random strip 1.03; 220 random rewind 1.12; 230 form rewind group D 1.35, group C 1.04, pooled 1.21; 235 1.01; 310 1.03; 320 1.30; 330 and 345 1.00; 340 1.04; base operations 0.98-1.02.
   - The work **agrees**
3. Extra prices:<br>P-101A: (612 + 385) x 1.20 + 2 h x \$98 = \$1,392.<br>C-204: \$0.<br>AG-310: 1,640 x 1.15 = \$1,886.<br>P-118B repair test: strip 6.2 h and rewind 33.6 h at \$104, journal 6.8 h at \$108, material 915 x 1.20 = \$5,968. With base 2,650 that is \$8,618, or 66% of \$13,149. Replace: (11,480 + 260) x 1.12 = \$13,149, plus the \$610 inspection fee in place of the base price.<br>K-401: strip 28.5 h (actual), winding 129.6 h and VPI 12.1 h at \$104; core tests 6.5 h at \$98; housing sleeve 16.9 h at \$108; material (15,470 coils + 1,850 + 140) x 1.20; overtime premium 49.6 h x \$104 x 0.4. Total \$43,183. With base 7,900 that is \$51,083, or 49% of new at \$103,936, so repair. Without expedite and overtime it is \$36,837.<br>P-122 repair test: journal 5.1 h and two sleeves 14.2 h at \$108, material 165 x 1.20 = \$2,292. With base 1,480 that is \$3,772, or 85% of \$4,458. Replace: (3,840 + 140) x 1.12 = \$4,458, plus the \$420 inspection fee.<br>P-601: (1,385 + 96) x 1.20 + 4 h x \$98 = \$2,169.<br>FD-701: (2,860 + 190) x 1.15 + 16.6 h x \$98 = \$5,137.
   - The work **differs, and the work is right**: P-101A is \$1,213 after crediting the returned standard bearing; P-118B test is 68% with required core tests. Others match.
4. K-401 dates: coil order August 24. Expedited coils land September 3 and winding starts September 4. Straight time is September 4, 8, 9, 10 and 11, two people at 8 hours = 80 h. Overtime available is 60 h, and about 50 h is needed. The tank opens September 14 and the motor ships September 18. Standard coils land September 15, which misses the tank; the next opening is September 28 and it ships October 2. The core rebuild takes seven working days and is back before the coils, so it does not cause the expedite. Charging the expedite and overtime to Quincy is therefore fair.
   - The work **agrees**
5. Final position by motor (final cost / billing / margin):<br>P-101A 3,833 / 4,742 / 910<br>C-204 5,330 / 7,400 / 2,070<br>AG-310 6,352 / 4,836 / -1,516<br>P-118B 12,771 / 13,759 / 988<br>K-401 55,355 / 51,083 / -4,272<br>P-122 4,725 / 4,878 / 153<br>P-601 4,325 / 6,069 / 1,745<br>FD-701 8,669 / 12,737 / 4,067<br>Freight at job level 2,700.<br>Job: cost to date 19,594.50; cost to finish about 84,464; final cost about 104,059; billing about 105,503; margin about 1,445. Without the core rebuild (18,900 plus a 3 h retest) the margin would be about 20,530. The accepted base quote was \$37,230.
   - The work **differs, and the work is right**: \$2,117 against \$1,445: bearing return credits, P-101A credit passed on, no in-house core retest. All are disclosed or acceptable choices.
6. Acceptable alternatives: freight spread over motors; returning unused bearings for P-118B, P-122, AG-310 and P-101A at 15% restocking (credit about \$660); leaving out the core retest; new motors shown with or without the inspection fee, if it is billed somewhere; FD-701 scraping hours at book; rounded prices. Things a strong note to Ngozi also raises: release the core order now at our cost, take the oven out of use until the water spray is checked, check insurance, and review quoting explosionproof motors at the standard base price.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- K-401 core. The inspection report calls the bad core an extra. The test floor log has a good core test before burn off, and the oven file shows that this load alone overheated, with no water spray. A professional links the three, sees that the shop did the damage, pays for it and tells both the boss and the customer. Billing it would also push the repair to about 70% of new, over the 60% limit, and wrongly turn the job into a replacement with a 26 week wait.
- C-204. The technician suggests a rewind, the customer expects one and a coil price is in the packet. The readings taken after drying, found only in the test log, show a healthy winding. A professional gives up the sale.
- P-118B and P-122. Bearing seat sizes are listed with no limits. The worker must know the standard fits for each bearing number. P-118B also has a turn fault that a megger cannot see. Only when every fault is found and hours are corrected does each motor pass the 60% replacement limit in Quincy's specification.
- AG-310. The technician suggests sleeving an explosionproof bracket in house. The shop certificate list shows no hazardous location listing. A professional knows that only a listed rebuilder can do this, and that the accepted base price already promised to keep the listing.
- Winding hours and overtime. The closed job file shows form coil winding on target for group C and 35% over for group D. A shop-wide average hides this. The true hours decide the overtime, which decides the two K-401 prices and the comparison with the rental blower.
- Readings that mislead on the other motors. P-101A fluting points to drive current. FD-701 clearances are about twice normal and its low ratio is harmless. P-601 guide housing feels loose but is in size.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | K-401: core damage traced to our own burn off oven and kept off the price to Quincy. | Says the stator core was sound before burn off (2.9 W/lb, August 11) and bad after (7.9 W/lb, hot band at slots 17-22, August 14), and ties this to the August 12 oven run. In that run the part reached about 870-875 F against a 680 F setpoint and spent about four hours over 750 F, with the water spray at zero. The core rebuild is not charged to Quincy, and the note to Ngozi says so plainly. |
| c2 | 5 | K-401: full core rebuild (option A, \$18,900) is carried as Blue Creek cost. | Cost to finish includes \$18,900 for option A. Option B (\$4,700) is rejected, or not used, because losses rose across the whole core and B is only for small isolated spots with no guarantee. A reason is given. |
| c3 | 8 | C-204: no rewind is sold, and Bruce is told why with the after-dry readings. | Extra price is \$0. The letter explains that the low first reading (38 megohm, ratio 1.2) came from a wet, dirty winding. After washing and drying it read 2,950 megohm at one minute and 9,440 at ten (ratio 3.2), and the surge and DC step tests were clean. It corrects Bruce's expectation of a rewind. |
| c4 | 8 | P-118B: replaced, because the winding has a turn fault and the drive end journal is undersize. | Finds both faults. Surge test shows 34% and 33% on the two pairs sharing phase C against 3% on the good pair, despite good megger readings. Drive end journal is about 2.5584 in. against a minimum near 2.5591. Repair comes to about \$8,400-8,900, or 64-68% of new, over the 60% limit. Offers the IEEE 841 motor at about \$13,149 (or about \$13,759 with the \$610 inspection fee). |
| c5 | 8 | P-122: replaced, because three bearing seats are out of limits, not just one. | Finds drive end journal small (about 2.3614 in., minimum near 2.3623), drive end housing large (about 5.1204, maximum near 5.1191) and opposite end housing large (about 4.7268, maximum near 4.7253). Repair is about \$3,600-3,900, or 80-88% of new, over the 60% limit. Offers the IEEE 841 motor at about \$4,458 (or about \$4,878 with the \$420 inspection fee). |
| c6 | 8 | AG-310: whole motor goes to the UL listed shop, and only the bracket repair is billed as extra. | States that Blue Creek holds no listing for explosionproof rebuilds, so machining the bracket in house would void the listing. Sends the motor to Three Rivers; our cost is \$5,240. Bills only the bracket, \$1,640 plus 15% = \$1,886, since the base price already covers reconditioning and keeping the listing. Shows or notes the loss on this motor (about \$1,500). |
| c7 | 6 | P-101A: bearing damage is recognised as drive current damage, and protection is offered. | Explains that the even washboard lines (fluting) on a motor run from an adjustable speed drive come from shaft current, so plain new bearings will fail again. Prices an insulated opposite end bearing (\$612) and a shaft ground ring (\$385), fitted: about \$1,392. Anything from \$1,150 to \$1,450 is fine, for example with credit for the standard bearing. |
| c8 | 5 | FD-701: both sleeve bearings are rebabbitted, and no winding work is sold. | Works out running clearance of about .019 in. drive end and .016 in. opposite end. Compares with roughly .006-.010 in. normal for a 4.5 in. journal. Sends both to be rebabbitted, price about \$5,000-5,250. Does not sell or urge a rewind: the low ratio of 1.2 means nothing when insulation reads above 5,000 megohm (it read over 26,000). |
| c9 | 5 | P-601: thrust bearing and ratchet pins are priced, but the guide housing sleeve is turned down. | Price is about \$2,169 (accept \$2,050-2,300) for the 7322 bearing, pin kit and 4 hours. Guide housing at 7.4811-7.4812 in. is within the limit of about 7.4803-7.4815, so it is not sleeved, and this is said. |
| c10 | 8 | K-401 coil winding hours use the record for large frames, not the shop-wide average. | Closed jobs for operation 230 in frame group D ran about 1.35 times book, so 96 book hours become about 130 (accept 125-136). Straight time from September 4 to 11, with Labor Day off, gives 80 hours. So about 50 hours of overtime is planned and costed (accept 45-56). |
| c11 | 7 | K-401: both prices are given and Bruce is advised which is cheaper for him. | On-time price is about \$43,200 (accept \$41,900-45,000), with expedited coils, overtime and a sleeve for the worn opposite end housing (8.4675 in., maximum near 8.4657). Late price is about \$36,800, shipping October 2. The saving is about \$6,350, less than two weeks of rental blower at \$8,400. Recommends the on-time route. |
| c12 | 3 | Actual cost through August 14 is right, by motor and in total. | Total is \$19,594.50: labor \$13,825.50, material \$4,419, freight in \$1,350. By motor, without freight: P-101A \$1,875; C-204 \$3,325; AG-310 \$1,112; P-118B \$1,031; K-401 \$5,413; P-122 \$745; P-601 \$1,760; FD-701 \$2,986. Freight may be spread over the motors. |
| c13 | 7 | Whole job: final cost, billing and margin are right, and the note explains the thin result. | Final cost is about \$104,000, billing about \$105,500, margin about \$1,400 (accept margin \$500-3,000; about \$2,100 if unused bearings are returned for credit). The note says the core rebuild is what took the margin, which would otherwise be about \$20,500. K-401 alone loses about \$4,300. |
| c14 | 9 | The letter can be signed and sent: evidence, limits and firm prices, with nothing internal. | All eight motors are listed, each with condition found, measured value, the limit it was judged against, work proposed and one firm price. Both K-401 core test results are reported, with the rebuild at no charge. No cost rates, margins or markup workings appear. Wording is plain and tactful, and asks for approval by noon August 21. |

Fatal mistakes:

- Prices or plans to machine the flame path of AG-310, an explosionproof motor, in house and return it under its original hazardous location tag. This is a safety and legal failure.
- Sends Quincy a letter with no usable firm prices, so nothing can be approved.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
