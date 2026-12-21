# Work out glass for build release BR-2611

[All jobs](../../../README.md) › [Production](../../README.md) › [Glass Blowers, Molders, Benders, and Finishers](../README.md) › demanding assignment for O\*NET task 12638

> **O\*NET task:** Determine types and quantities of glass required to fabricate products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which glass, what tube sizes and how many lengths a glass shop needs for seven instrument parts, then list what to buy and what must wait. |
|:---|:---|
| Employer (invented) | Larrabee Instrument Company, Burlington, VT |
| To hand over | Excel workbook (requirement, cut plan, stock, buy list) and a Word memo of up to two pages |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **15 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket:** MFG-48213  
> **Queue:** Glass Shop  
> **Opened:** Tuesday, October 20, 2026, 8:17 AM  
> **Requester:** Christine Harris, Materials Planning, Bldg 1, Burlington  
> **Subject:** Glass requirement and buy list for BR-2611  
> **Due:** Wednesday, October 28, end of day
>
> I need the glass worked out for build release BR-2611. Wanda is placing the orders Friday morning, October 30, straight from your list.
>
> For every shop-made assembly on the release, tell me which glass it takes, what size tubing, how long each blank is, how many blanks to start, and how many stock lengths that comes to. Then take it against what Kwame counted on Friday and tell me what we have to buy, from whom, in the units they sell, what it costs and when it lands. I have to know whether the glass makes the "in shop by" date on each line. If something can't make it, tell me which lines get glass first and what the rest will do.
>
> Please hand over:
>
> 1. An Excel workbook (.xlsx) with the requirement by assembly, a cut plan the saw operator can work from, what comes out of stock, and the buy list. Leave the math in so I can follow it.
> 2. A memo to me (.docx), two pages at most, copied to Ravi Fields, Charles Lane and Roy Walsh. Put what you need from any of us at the top.
>
> Donald is out until November 9 and Ravi is traveling, so nobody will be around to answer questions this week. If you have to assume something, write down what it was and keep going.
>
> Attached:
>
> - BR-2611_build_release.xlsx
> - GA_drawings_BR-2611.pdf (current revs, printed yesterday)
> - GS-STD-07_glass_requirements.docx
> - glass_stock_2026-10-16.xlsx
> - glass_shop_run_log.csv
> - Corvane_quote_Q26-3317.pdf
> - Tidewater_quote_88204.pdf
> - Allard_Pruitt_boro_prices_Q4.xlsx
> - RN-6200-4.2_release_note.pdf
> - 3100_lamp_change.eml, traps_who_goes_first.eml, stock_count_done.eml
>
> Christine Harris  
> Materials Planning, Larrabee Instrument Company  
> charris@larrabeeinstrument.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [3100\_lamp\_change.eml](inputs/3100_lamp_change.eml) · email, 1 KB
- [Allard\_Pruitt\_boro\_prices\_Q4.xlsx](inputs/Allard_Pruitt_boro_prices_Q4.xlsx) · Excel workbook, 6 KB
- [BR-2611\_build\_release.xlsx](inputs/BR-2611_build_release.xlsx) · Excel workbook, 6 KB
- [Corvane\_quote\_Q26-3317.pdf](inputs/Corvane_quote_Q26-3317.pdf) · PDF, 3 KB
- [GA\_drawings\_BR-2611.pdf](inputs/GA_drawings_BR-2611.pdf) · PDF, 34 KB
- [GS-STD-07\_glass\_requirements.docx](inputs/GS-STD-07_glass_requirements.docx) · Word document, 38 KB
- [RN-6200-4.2\_release\_note.pdf](inputs/RN-6200-4.2_release_note.pdf) · PDF, 3 KB
- [Tidewater\_quote\_88204.pdf](inputs/Tidewater_quote_88204.pdf) · PDF, 3 KB
- [glass\_shop\_run\_log.csv](inputs/glass_shop_run_log.csv) · CSV table, 5 KB
- [glass\_stock\_2026-10-16.xlsx](inputs/glass_stock_2026-10-16.xlsx) · Excel workbook, 9 KB
- [stock\_count\_done.eml](inputs/stock_count_done.eml) · email, 1 KB
- [traps\_who\_goes\_first.eml](inputs/traps_who_goes_first.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BR-2611\_glass\_memo.docx](output/BR-2611_glass_memo.docx) · Word document, 40 KB
- [BR-2611\_glass\_requirement.xlsx](output/BR-2611_glass_requirement.xlsx) · Excel workbook, 59 KB

BR-2611\_glass\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BR-2611_glass_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BR-2611_glass_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Christine,
>
> The workbook and the two-page memo for BR-2611 are done. If Wanda gets all three orders in by noon Friday, October 30, the glass arrives on time for every line except line 10, Roy's trap spares. The buy is \$3,511.60:
>
> | Supplier | Cost | Lands |
> |---|---|---|
> | Tidewater | \$1,012.00 | November 20 |
> | Corvane | \$980.00 | January 15 |
> | Allard & Pruitt | \$1,519.60 | November 13 |
>
> **Tidewater can't slip.** An order placed after Monday, November 2 misses November 23 for SO 118840.
>
> **Ravi has to sign three glass changes.** The glass can be bought before he signs, but the changed blanks on lines 1, 3, 9 and 10 can't be cut until he does:
> - **6200 traps, lines 9 and 10:** these go to quartz. Firmware 4.2 bakes the trap at 575 °C, and the drawing limit for the borosilicate is 450 °C.
> - **3100 wells, line 3:** these go from type 219 to type 214 quartz. Type 219 blocks the 185 nm light the new lamp is there to give. The lamp will also bring back ozone, and Ravi needs to decide how to vent it.
> - **Line 1 combustion tube bodies:** these use the type 219 already in the rack. That frees the type 214 for the wells.
>
> **SO 118840 gets the trap quartz first.** Roy gets two blanks on November 20 and the other 25 on January 15. Until then his field units should stay on firmware 4.1. We can make him 24 glass traps from stock for those units if he wants them.
>
> **The 8 mm count is not fine for the condensers.** Of Kwame's 166 lengths, 96 are a different borosilicate that would crack when sealed into the jacket. The coils need 274 lengths and only 70 are usable, so two cases are on the buy list.
>
> **Where it's tight:**
> - The quartz is cut to the exact count with no spares, as the standard says.
> - The quartz trap yield rests on only two past lots.
> - These are glass dates only; I did not check bench hours.
>
> **One decision for you by November 9:** whether to order more quartz for the SO 118907 traps on BR-2702. It is not on this list.
>
> The memo's From line says only "Glass Shop", so add a name if you want one.
>
> Files are in output/:
> - BR-2611_glass_requirement.xlsx
> - BR-2611_glass_memo.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 3 |
| Without it | 6 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The buy list, quantities, costs and dates hold up, and it catches the wrong-glass problems that mattered. The three slips are small: none changes what is ordered, cut first or promised to the main customer.
- **Nothing** (the middle answer). The buy list, costs, dates and cutting plan hold up, and it catches serious glass mistakes in the drawings. The loose wording about two spare blanks and a fallback purchase changes no order and no cut.
- **Nothing**. The orders, quantities, costs and dates are right, and the saw operator can follow the cut plan. It catches the wrong-glass traps. The small wording slips change no order, and the cut plan already protects the customer's order.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Reword the memo's note to Roy so the two November 20 blanks are his only if the customer order hasn't needed them, and match the workbook summary's two mentions.
- **6 minutes** (counts). Reword the memo's note to Roy, and the matching workbook notes, to say he gets two blanks on November 20 only if the customer order hasn't needed them.
- **10 minutes**. Reword the memo's note to Roy so the two November 20 blanks are his only if the customer order doesn't need them, and match the workbook's line 10 notes.

**Confirmed mistakes**

Mistakes that matter:

1. The memo promises Field Service the first two trap blanks on November 20 outright. The cut plan releases them only if the customer order has not needed them, which is a real chance because that order has almost no spare. The memo should say so. *(reasoning or advice)*

Slips that would do no harm:

1. The glass changes sheet says that if engineering refuses the new reactor glass, a third \$118 quartz length must be bought. Recutting the glass in stock plus the two lengths already on the list makes all 29 combustion tube bodies. *(fact or figure)*
2. The memo and workbook say the priority customer order uses seven of the supplier's eight thin quartz lengths. The cut plan also takes two of its tube tips from the eighth. All eight are being bought, so nothing runs short. *(fact or figure)*

The verdict: The glass quantities, cut plan, \$3,511.60 buy list and delivery dates are right, and it catches the three glass changes the job needs. Its main fault is promising Field Service two early trap blanks that the priority customer order may still need.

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
| What it does best | It catches that the drawn glass would fail under new firmware and a new lamp, then reworks stock so the priority order still makes its date. | It catches that the trap and reactor glass on the drawings would fail in service, and finds a glass swap that still meets the dates. | It catches that the new firmware and new lamp make the drawn glass wrong, then finds stock and purchases that still meet the urgent dates. |
| What holds it back | The memo promises Field Service two trap blanks on November 20, though the cut plan releases them only if the customer order does not need them. | The memo promises Field Service two trap blanks on November 20 without saying the priority order may need them first. | The memo promises Field Service two trap blanks on November 20 without saying the priority order may need them first. |
| Why this grade | The buy list can be ordered from as it stands, and the cut plan is workable at the saw. It finds hidden glass problems most shops would miss. The one overfirm promise concerns two spare parts. | The buy list can be ordered from as it stands, and the cut plan and quantities hold together. It spots hidden glass problems most shops would miss. The one overstated promise affects two spare parts, not the order. | The buy list can be ordered from as written, and quantities, costs and dates check out. It catches costly glass mismatches many professionals would miss. The one overfirm promise concerns two blanks and changes no order. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The buy list, cut plan, costs and delivery dates are right, and the risky glass choices were caught. The slips sit in side notes about what happens if engineering refuses a change; they alter no order or cut.
- **Nothing** (the middle answer). The orders, costs, dates, cutting plan and priorities hold up, so purchasing can order from it Friday. The slips are in side notes, mostly about what happens if engineering refuses a change, and don't alter the orders or cuts.
- **Nothing**. The order quantities, prices, delivery dates and cutting plan hold up, and the hidden glass problems were caught. The confirmed slips sit in side notes or refusal scenarios and change nothing anyone orders or cuts.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rewrite the refusal sentence in the memo and the Glass changes tab: line 1 misses its date regardless, with 26 of 29 bodies at most, and line 3 keeps its glass.
- **15 minutes** (counts). Rewrite the fallback in the memo and the workbook's glass changes tab: if refused, line 1 cannot be completed before January, and even 26 bodies would leave line 3 no glass.
- **15 minutes**. Reword the memo sentence and the workbook's "If it is refused" entry: line 1 misses its date and waits for January quartz, which must be ordered, while line 3 keeps its glass.

### Confirmed mistakes

Mistakes that matter:

1. The memo and workbook say that if engineering refuses the line 1 glass swap, either line 1 or line 3 waits until January. In fact line 1 falls short either way: at most 26 of its 29 tube bodies could be cut, even if line 3 gave up all its glass. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says that if the lamp-well glass change is refused, a third 22 x 25 quartz length must be bought for \$118. The two lengths already on the buy list are enough to make all 29 tube bodies. *(fact or figure)*
2. The memo and workbook say the urgent order uses seven of Tidewater's eight thin quartz lengths. The cut plan also takes two of that order's tips from the eighth. All eight are being bought, so nothing runs short. *(fact or figure)*
3. A note on the Requirement tab says the 22 x 25 quartz plan uses more lengths than cutting each part alone. The same row shows it uses fewer, 25 against 26. *(wording)*

The verdict: The buy list, cut plan, costs and dates are right, and it catches the three glass changes and the unusable 8 mm tubing. Its main fault is the fallback advice: holding line 3 would not save line 1 if the glass swap is refused.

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
| What it does best | It catches the wrong-glass problems on the traps and lamp wells, then gives a correct, ready-to-place buy list with dates. | It catches the three wrong-glass problems and the mixed 8 mm count, then turns them into a correct, orderable buy list and cut plan. | It catches the three hidden glass problems and the mixed 8 mm stock, then turns them into a correct, priced and dated buy list. |
| What holds it back | It misstates the fallback if the line 1 glass swap is refused: line 1 would fall short whatever line 3 gave up. | The fallback if engineering refuses the line 1 glass swap is wrong: line 1 falls short even if line 3 gives up its glass. | Its fallback if engineering refuses the line 1 glass swap is wrong: line 1 falls short even if line 3 gives up all its glass. |
| Why this grade | Wanda can order straight from this list, and the saw operator can cut from the plan. It finds hidden glass problems most would miss. The one real error concerns only what happens if engineering says no. | The orders, quantities, costs and dates can be used as written, and it spots glass that would have failed in service. The one real error affects only a fallback if a change is refused. | The orders can be placed straight from this list, and it stops glass that would have sagged, cracked or blocked the lamp. The one real error matters only if engineering refuses a sensible swap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed starts from the run log (last four lots per operation, lehr failure left out): 29/27, 43/40, 57/48, 73 pins/33, 137/127, 1238, 54 and 27. All match.
- Recomputed blank lengths from the drawings and GS-STD-07: 460/890, 310/590, 390/750, 330/630, 185/340, 222, 2645, 389, 85/160, and the arms and tips. All match.
- Checked the bulb tube choice: 60 x 4.2 gives a 101.4 gather, inside the 120 limit. 60 x 3.2 and 50 x 5.0 fail. Correct.
- Added up the cut plan by blank code. Every piece count equals the requirement, every cut fits its usable length, and reserved stock is untouched.
- Checked the glass choices: N-51A kept out of the coils, quartz for the 575 °C trap bake, type 214 for 185 nm, 3320 for tungsten. All sound.
- Rechecked the buy list against the three price sources, including pack sizes and lengths per case: \$1,012.00 + \$980.00 + \$1,519.60 = \$3,511.60. Correct.
- Rechecked dates: Tidewater Nov 20, Corvane Jan 15, Allard Nov 13, Nov 2 latest Tidewater order, Nov 9 cutoff for BR-2702, line 10 53 days late. Correct.
- Tested the 'if it is refused' fallbacks on the Glass changes tab by laying out the 22 x 25 stock again. Two of the statements do not hold.
- Looked at the page images of the memo and of the Summary, Requirement and Cut plan tabs. The memo is two pages and nothing overlaps or is cut off.

Inspector 2:

- Blank lengths reworked from the drawings and GS-STD-07 (body 460/890, well 310/590, trap 389, coil 2645 on a 32 mean diameter, bulb 222, jackets, arms, weigh tubes): all agree.
- Starts reworked from the run log, last four lots, lehr-failure lot left out, GA-6020 used for the quartz traps: 29, 29, 43, 57, 33 (73 pins), 137, 1238, 54, 27 all agree.
- Glass choices checked against the release note, lamp email and drawings (quartz traps, 214 wells, 219 combustion bodies, KG-33 only for coils, N-51A for weigh tubes, 3320 sleeves, 60 x 4.2 bulbs): all sound.
- Cut plan: every row fits its usable length, blanks cut equal blanks needed, and no reserved stock is drawn.
- Buy list: shortages, pack sizes, case weights, prices and the \$3,511.60 total all agree with the quotes.
- Dates: Tidewater Nov 20, Corvane Jan 15, Allard Nov 13, the Nov 2 and Nov 9 cut-offs, and 53 days late on line 10 all agree.
- 'If it is refused' fallbacks on the Glass changes tab re-cut by hand: the change 2 fallback overstates what must be bought.
- Memo: two pages, requests at the top, copied to the right people. Page images read cleanly.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. Borosilicate 3.3 (KG-33, 7740, ASTM E438 Type I Class A) is ordinary lab glass. N-51A is Type I Class B. Fused quartz takes far more heat. Type 219 is quartz doped with titanium to stop short UV. An op is a step in the run log. Usable length is 1480 from a 1500 tube, 1200 from 1220 and 980 from 1000. Saw cut is 2 mm between blanks on tube over 12 mm.
   - The work **agrees**
2. STARTS (last four lots pooled, rounded up at each step). GA-1140 for 24: op 20 is 103/113, giving 27; op 10 is 114/120, giving 29. This applies to each of lines 1 and 2. If L3377 is dropped at both operations the answer is still 29. GA-2210 for 36: 80/88 gives 40, then 88/93 gives 43. GA-4100 for 120: 228/240 gives 127, then 240/258 gives 137. GA-2630 for 45: 76/80 gives 48, then 80/94 gives 57. GA-3305 for 30: 46/50 gives 33 cells = 66 pins, then 100/110 gives 73 pins. GA-5502 for 1,200: 4200/4330 gives 1,238. GA-6015 in quartz by GA-6020 history 63/70: 48 gives 54, 24 gives 27. One more or less from rounding is fine throughout.
   - The work **agrees**
3. BLANKS (mm). Combustion body 520 - 90 = 430, so 460 single or 890 for a pair; tip 100; arm 70. Well 345 - 65 = 280, so 310 single or 590 pair. Reactor jacket 390 or 750 pair. Reactor arm 70. Condenser jacket 330 or 630 pair. Coil 2,635, plus 10 for the splice. Cell body 185 or 340 pair; cell arm 80; sleeve 30. Bulb 222; neck 70. Trap: legs 168 - 3 - 25 = 140 each, half circle pi x 25 = 78.5, plus 30 = 388.5. Weigh tube 85 or 160 pair.
   - The work **agrees**
4. 22 x 25 QUARTZ, NOVEMBER. Wells (43, type 214): 8 full lengths x 4 = 32; offcut 640 gives 2, 600 gives 2 (as a pair), 320 gives 1, total 37. Short 6, so 2 Tidewater lengths at 3 each. Cut singly, the most that can be had is 40 even with all 4 Tidewater lengths. Bodies (29, type 219): 13 full x 2 = 26; offcut 905 as an 890 pair gives 2; 470 gives 1. Exactly 29. Putting bodies in type 214 as drawn gives at most 26 even with all Tidewater stock, so the swap is needed in either case. JANUARY: 29 bodies at 2 per length = 15 lengths, 3 Corvane bundles.
   - The work **agrees**
5. 4 x 6 QUARTZ, NOVEMBER. Wanted: 27 tips, 27 arms and 81 trap blanks. Supply: 16 stock lengths (3 traps each) and 8 Tidewater lengths (2 traps plus a tip and arm set each). One good plan: 8 Tidewater give 16 traps and 8 sets; 3 stock lengths give the other 19 sets; 13 stock lengths give 39 traps. Total 55 traps against 54 needed for the order. The most possible is 56. Seven Tidewater lengths can also just give 54 with mixed cutting, so 7 or 8 is right. JANUARY: 27 spare trap blanks (2 fewer if November leftovers are used) and 27 tip and arm sets take about 13 lengths, so 2 Corvane bundles of 10. Interim option that is also sound: make some borosilicate spares from the 40 lengths of 6 x 1.0 in stock, strictly for units left on firmware 4.1.
   - The work **agrees**
6. BOROSILICATE. 8 x 1.0 KG-33: 137 coils x 2 = 274 lengths. About 315 is left from each coil and covers all 80 reactor arms and 66 cell arms, so nothing is added. Have 70 (52 + 18), short 204. Weight is 0.0736 kg per length, about 135 per 10 kg case, 2 cases. 50 x 2.5: best plan is 43 lengths for 127 condenser jackets, 40 reactor jackets and 33 cell bodies. For example 29 lengths each with two condenser pairs and one cell body; 13 with one condenser single, one reactor pair and one reactor single; 1 with two reactor singles and two cell pairs. Have 20, short 23; 1.248 kg per length, 12 per 16 kg case, 2 cases = 24. Part by part without mixing it is 51 lengths. 60 x 4.2: 57 blanks at 6 per length = 10 lengths. Have 9 less 2 reserved = 7, short 3; 2.46 kg per length, 4 per 12 kg case, 1 case. 12 x 1.5: 96 necks at 21 per length = 5 of 9 in stock. 8 x 1.0 N-51A: 1,238 weigh tubes at 18 per length = 69 of 96 (73 if cut singly). 3320 tube: 73 sleeves at 32 per length = 3 of 6. Borosilicate 6 x 1.0: none needed for traps.
   - The work **agrees**
7. BULB CHECK. Shell volume is pi/6 x (100^3 - 95^3) = 74,678 mm3. Gather by tube: 50 x 2.5 is 200 mm (4.0 times the diameter); 60 x 2.2 is 187 (3.1); 60 x 3.2 is 131 (2.2); 50 x 5.0 is 106 (2.1); 60 x 4.2 is 101 (1.7, passes); 60 x 5.0 is 86 (1.4, passes but none in stock and costs more). The limit is 2.0.
   - The work **agrees**
8. GRADED SEALS, quartz to 7740, 25 mm: need 40, have 34, buy 6. The 7052/7740 seals do not fit this job.
   - The work **agrees**
9. BUY LIST, ordered October 30. Tidewater, arrives November 20: 2 x \$118 = \$236; 8 x \$31 = \$248; 6 seals x \$88 = \$528. Allard & Pruitt, arrives about November 13 (November 16 if a holiday is counted): 20 kg x \$21.40 = \$428; 32 kg x \$23.80 = \$761.60; 12 kg x \$27.50 = \$330. Corvane, arrives January 15: 15 x \$46 = \$690; 20 x \$14.50 = \$290. Total \$3,511.60, or \$3,480.60 with 7 of the 4 x 6. Every line makes its 'in shop by' date except line 10, the 24 spare traps, whose glass lands January 15 against November 23.
   - The work **agrees**
10. OTHER POINTS WORTH CREDIT WITHIN THE CRITERIA. Traps for the next order (SO 118907, on BR-2702) need the same change to quartz. With type 214 wells the lamp space will make ozone and needs purging or venting. There is almost no spare November quartz, so breakage beyond the normal yield would put the December 18 shipment at risk. Other layouts that fit the lengths and reach the same counts are equally right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The lamp change email says the reactor drawing needs no change, but the new lamp works by its 185 nm line. The drawing calls for type 219 ozone-free quartz, which is made to block that line. A professional specifies type 214 and asks engineering to revise the drawing. The drawing's revision B note shows 219 was brought in to stop ozone, so ozone in the lamp space comes back and should be mentioned.
- Type 214 in 22 × 25 is then wanted by both the wells and the combustion tubes, and Tidewater has only 4 lengths before February. The combustion tube has no optical requirement and 219 takes the same heat, so the two glasses change places. Wells must also be cut in pairs to fit.
- The release note raises the trap bake to 575 °C. It names the zone but not the part, says no hardware is needed, and was validated with a metal trap. The GA-6015 drawing is borosilicate, 450 °C maximum. A professional moves the trap to fused quartz.
- Moving traps to quartz makes them compete with the combustion tube tips and arms for 4 × 6 tube. Not all can be had by November 23. Field Service asks to go first, but the customer order carries a daily penalty and takes no partial shipment. The field firmware loading then also has to wait.
- Two kinds of clear borosilicate 8 × 1.0 tube are on the rack, and the stockroom email adds them together as 166 lengths. Only the 70 KG-33 lengths can be sealed to the jackets. The N-51A suits only the loose weigh tubes, whose drawing allows Class A or B.
- The bulb needs a glass volume balance using the shop's 80% thin-spot figure, and the gather limit then rules out the tubes held in quantity. The coil needs the center diameter, not the 40 mm outside diameter shown.
- The combustion tube history includes lot L3377, lost to an oven controller failure, which the shop standard says to leave out. Quartz traps have no history under their own number, so GA-6020 is the right guide.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Is the UV reactor well (GA-2210) changed from type 219 to type 214 quartz, for the right reason? | Well is type 214 (or another undoped clear fused quartz or synthetic silica). Says type 219 is doped and blocks the 185 nm line the new LP-185V lamp depends on, so the rev C drawing and Ravi's 'nothing to change' email are wrong. |
| c2 | 9 | Is the type 219 stock used for the first 24 combustion tubes, freeing type 214 for wells? | Line 1 combustion bodies are cut from the 13 full type 219 lengths and the 905 and 470 offcuts. Says why that is sound: same heat resistance as 214, optical transmission is not controlled, and the drawing allows '214 or eq.' |
| c3 | 9 | Is the focus trap (GA-6015) changed from borosilicate to fused quartz because of the new 575 °C bake? | All 72 traps are planned in 4 × 6 fused quartz. Ties release note zone 3 (575 °C, 4 min after every sample) to GA-6015 and says 3.3 borosilicate cannot take it: strain point about 510 °C, anneal about 560 °C, usual limit about 500 °C. |
| c4 | 7 | Is N-51A tubing kept out of sealed assemblies and used only for the weigh tubes? | Counts only 70 lengths of 8 × 1.0 KG-33 for coils and arms, not the 166 in Kwame's email. Says N-51A is Class B glass with higher expansion (about 5 against 3.3) and will crack when sealed to 3.3 glass. Uses it for GA-5502, about 69 of the 96 lengths. |
| c5 | 6 | Is 3320 glass chosen for the sleeves on the 2.0 mm tungsten pins (GA-3305)? | Selects 3320 tube 4.0 × 0.8 from stock, about 3 of 6 lengths, because its expansion lies between tungsten and 3.3 borosilicate. 7052 (for Kovar) and 0120 (lead glass, for Dumet) are not used. |
| c6 | 7 | Is the condenser coil length right, worked from the 32 mm center diameter? | Each coil blank is about 2,635 to 2,645 mm: 22 turns at about 101.1 mm = 2,225, plus legs 90 and 120, plus two 100 tails, with or without 10 for the splice. Two stock lengths per coil, about 274 in all. |
| c7 | 8 | Is the bulb (GA-2630) made from 60 × 4.2 tube with a blank near 222 mm? | Balances glass volume against an average wall of 2.5 mm (2.0 ÷ 0.8), about 74,700 mm³. Gather is about 101 mm and blank about 222 mm. Rejects 50 × 2.5, 60 × 3.2 and 50 × 5.0 because the gather exceeds twice the tube diameter. 57 blanks at 6 per length = 10 lengths. |
| c8 | 7 | Are the numbers to start worked back correctly from the run log? | Within 1 of: combustion bodies 29 and tips/arms 27 per line; wells 43, reactor jackets and graded seals 40; coils 137, condenser jackets 127; bulbs 57, neck pairs 48; cells 33, pins 73; weigh tubes 1,238; traps 54 and 27. Lot L3377 (lehr failure) is excluded at op 20. Traps use the quartz GA-6020 history. |
| c9 | 9 | Does the 22 × 25 cut plan cover 43 wells and 29 bodies with only two bought lengths? | Wells are paired (590 mm for two), four per full 214 length: 32 from 8 lengths, 5 from the 640, 600 and 320 offcuts, 6 from two Tidewater lengths. Bodies: 26 from 13 full 219 lengths, one 890 pair from the 905 offcut, one from the 470. Pieces, kerf and end trim fit every length. |
| c10 | 8 | With 4 × 6 quartz short in November, do the 48 order traps come before the 24 spares? | Shows 16 stock lengths plus Tidewater's 8 give about 54 to 56 trap blanks once 27 tip and arm sets are cut, against 81 wanted. Gives all to SO 118840 (contract, \$1,500 a day, no partials). Spares wait for Corvane glass on January 15. |
| c11 | 6 | Does it warn Roy Walsh not to load firmware 4.2 on field units that still have borosilicate traps? | States that field units should stay on 4.1, or keep the old bake setpoint, until quartz traps are fitted, because visits from December 7 would bake borosilicate at 575 °C. Links this to the late spares. |
| c12 | 6 | Are the borosilicate purchases right in whole cases, converted from weight to lengths? | Uses density about 2.23. 8 × 1.0 KG-33: short about 204, about 135 per case, buy 2 cases. 50 × 2.5: 43 lengths needed (up to 44 fine), short 23, 12 per case, buy 2 cases. 60 × 4.2: 7 free after reserve, short 3, 4 per case, buy 1 case. |
| c13 | 5 | Are the quartz and graded seal orders right in quantity, supplier and arrival date? | Tidewater, arriving November 20: 2 of 22 × 25 type 214, 7 or 8 of 4 × 6, 6 quartz-to-borosilicate graded seals. Corvane, arriving January 15: 15 of 22 × 25 type 214 (3 bundles) and 20 of 4 × 6 (2 bundles). Whole buy list totals about \$3,480 to \$3,515. |
| c14 | 4 | Does the memo open with the decisions needed, by name, and what stops until they are made? | The first part asks Ravi to sign both glass changes (well to 214, trap to quartz) before cutting, and states the decisions put to Charles and Roy. Two pages or fewer, and its figures match the workbook. |

Fatal mistakes:

- The buy list and cut plan build the UV wells in type 219 quartz and the focus traps in borosilicate, as drawn, with no warning about either.
- N-51A tubing is planned into the condenser coils or any other part sealed to 3.3 borosilicate.
- The workbook gives no usable buy list, so no purchase order could be placed from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
