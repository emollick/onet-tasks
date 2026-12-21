# Write mixing tickets for six rubber orders

[All jobs](../../../README.md) › [Production](../../README.md) › [Mixing and Blending Machine Setters, Operators, and Tenders](../README.md) › demanding assignment for O\*NET task 12410

> **O\*NET task:** Read work orders to determine production specifications or information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn six customer work orders into rubber mixing tickets, a two-day run sequence and a letter telling the customer what will ship and when. |
|:---|:---|
| Employer (invented) | Edisto Tire & Rubber Company, Custom Mixing, Columbia, SC |
| To hand over | Excel workbook (mixing tickets, run sequence, lot usage) and a Word letter of up to two pages |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: 10 minutes; DeepSeek V4.1 Flash: 20 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Victoria Alexander, Materials and Supplier Quality, Broad River Bearing & Seal, Inc.  
> **To:** Abebe Gibson, Lead Mixer Operator, Line 4 <abebe.gibson@edistorubber.com>  
> **Cc:** Terry Santiago <terry.santiago@edistorubber.com>  
> **Date:** Friday, August 14, 2026, 4:20 PM  
> **Subject:** Work orders 26-0811 to 26-0816: mixing tickets and run sequence
>
> Mr. Gibson,
>
> Terry Santiago tells me you write the tickets for Line 4. I want to see them before you mix a pound of our compound. Last October the tickets did not agree with what was run, and I am not going through that again.
>
> You have our six work orders. Our trailers will be at your dock at 18:00 on Wednesday, August 19, and our presses start on this material Thursday morning.
>
> Send me two things by noon on Monday, August 17.
>
> 1. One Excel workbook containing:
>    - A mixing ticket for each pass of each work order, on your LF-4-07 form. I want every material, the lot it comes from, phr as supplied, pounds per batch, load step, batch weight, fill factor, number of batches and dump temperature. Your crew should be able to run from it without asking you a question.
>    - The run sequence for Line 4, with clock times, every changeover and its level, and when each compound is released.
>    - Material usage by lot for the whole job, against what you have in stock.
>
> 2. A letter to me in Word, two pages at most. For each work order, state the pounds I will receive, when I will receive them, and how many batches they come from. If a decision of yours affects my presses or my certifications, state the decision and the reason for it. I will read the letter first and then check it against the workbook, and the two had better agree.
>
> I do not want a range, an "approximately" or a "to be confirmed". I want the numbers you are going to run. I will be comparing the tickets with the work orders line by line.
>
> Victoria Alexander  
> Broad River Bearing & Seal, Inc., Newberry, SC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BRBS\_Packing\_Slip\_7719.pdf](inputs/BRBS_Packing_Slip_7719.pdf) · PDF, 3 KB
- [BRBS\_Press\_Loading\_20Aug-3Sep.xlsx](inputs/BRBS_Press_Loading_20Aug-3Sep.xlsx) · Excel workbook, 9 KB
- [BRBS\_Work\_Orders\_26-0811\_to\_0816.pdf](inputs/BRBS_Work_Orders_26-0811_to_0816.pdf) · PDF, 17 KB
- [LMS-4\_Line4\_Mixing\_Standard\_Rev11.docx](inputs/LMS-4_Line4_Mixing_Standard_Rev11.docx) · Word document, 40 KB
- [Line4\_Calendar\_17Aug-4Sep.csv](inputs/Line4_Calendar_17Aug-4Sep.csv) · CSV table, 4 KB
- [Line4\_Ticket\_Blank\_LF-4-07.xlsx](inputs/Line4_Ticket_Blank_LF-4-07.xlsx) · Excel workbook, 6 KB
- [Raw\_Material\_Stock\_14Aug2026.xlsx](inputs/Raw_Material_Stock_14Aug2026.xlsx) · Excel workbook, 11 KB
- [Santiago\_Line4\_BRBS\_orders.eml](inputs/Santiago_Line4_BRBS_orders.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BRBS\_26-0811\_to\_0816\_Letter.docx](output/BRBS_26-0811_to_0816_Letter.docx) · Word document, 39 KB
- [BRBS\_26-0811\_to\_0816\_Mixing\_Tickets.xlsx](output/BRBS_26-0811_to_0816_Mixing_Tickets.xlsx) · Excel workbook, 91 KB

BRBS\_26-0811\_to\_0816\_Letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BRBS_26-0811_to_0816_Letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BRBS_26-0811_to_0816_Letter.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Alexander,
>
> The letter and the workbook with the tickets, run sequence and material usage are attached. Five of your six orders are filled in full on the Wednesday trailers. BR-5512 is not.
>
> | Work order | Compound | Ordered, lb | You receive, lb | Finished batches | Ready at our dock |
> |---|---|---|---|---|---|
> | 26-0811 | BR-5512 | 14,000 | 9,481 | 18 | Wed Aug 19, 18:00 |
> | 26-0811 balance | BR-5512 | | 4,581 | 9 | Thu Aug 27, 09:00 |
> | 26-0812 | BR-6507 | 9,000 | 9,130 | 17 | Wed Aug 19, 18:00 |
> | 26-0813 | BR-6020 | 15,000 | 15,151 | 35 | Wed Aug 19, 18:00 |
> | 26-0814 | BR-6009G | 8,000 | 8,078 | 17 | Wed Aug 19, 18:00 |
> | 26-0815 | BR-6531 | 12,000 | 12,118 | 28 | Wed Aug 19, 18:00 |
> | 26-0816 | BR-6044P | 10,000 | 10,250 | 25 | Wed Aug 19, 18:00 |
>
> **Why BR-5512 is short.** I do not have enough of the specified polychloroprene for both bearing orders. I filled BR-6507 first because the SC 34 road closure cannot move. The first BR-5512 shipment runs your presses through the end of Thursday, August 27.
>
> **What I need from you**
> - Please have a truck at our dock at 09:00 on Thursday, August 27. Your presses need the balance Friday morning.
> - If you do not accept a decision in the letter, tell me before we start mixing at 06:00 on Tuesday, August 18.
>
> **Three things to know when you check**
> - **Open lot number:** The polymer for the BR-5512 balance arrives August 24. Until then its tickets show our order number, P-448117. The producer's lot number goes on the ticket before we mix.
> - **Assumed oil content:** Our stock sheet does not give the oil in the SBR 1712 used in BR-6531. I used 37.5 phr, the standard for that grade.
> - **Signatures:** "Checked by" is blank on all 14 tickets and the letter is unsigned. Both are to be signed by hand.
>
> The "Recipe check" sheet sets every line of your work orders against the tickets. The largest difference is 0.02 phr, from rounding to the scale.
>
> Files are in output/:
> - BRBS_26-0811_to_0816_Letter.docx
> - BRBS_26-0811_to_0816_Mixing_Tickets.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recipes, lots, batch sizes, timings and delivered pounds hold up, and the letter matches the workbook. The oil weighing note is slightly loose, but each ticket's steps tell the crew to inject the oil from the tank.
- **Nothing** (counts). Recipes, lots, batch sizes, timings and delivered pounds hold up, and letter and workbook agree. The scale note is loosely worded for oil on three tickets, but each ticket's steps name the tank, so the crew would meter it correctly.
- **Nothing**. Recipes, lots, batch sizes, timings and delivered pounds agree with the orders and the plant's rules, and the letter matches the workbook. The oil-scale wording is a small slip; each ticket's steps already send oil through the tank.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Three first-pass tickets (26-0813-1, 26-0815-1, 26-0816-1) show tank oil to 0.01 lb, and their standing note sends such weights to the small-chemical scale. The oil should go through the tank meter, as the step lines on the same tickets say. *(wording)*

The verdict: The tickets, run sequence, stock usage and letter agree with each other, follow the recipes and plant rules, and keep every press supplied. The only fault is a standing note on three tickets that points tank oil to the wrong scale, which the step lines correct.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It spots the polymer shortage, splits BR-5512 without stopping any press, and keeps polymer lots separate, with letter and tickets agreeing to the pound. | It splits the short polychloroprene order so no press stops, keeps polymer lots separate, and makes letter, tickets, sequence and stock agree. | It spots the polymer shortage, protects the fixed-date bridge job, splits the other order without stopping a press, and keeps polymer lots separate. |
| What holds it back | On three first-pass tickets the standing scale note points tank oil to the small-chemical scale, contradicting the step line that meters it. | Three first-pass tickets show tank oil to 0.01 lb, which clashes with their own note on which scale to use. | Three first-pass tickets show oil to 0.01 lb, which their standing note sends to the small-chemical scale instead of the tank meter. |
| Why this grade | Every ticket can be run as written, the schedule obeys the plant's cleaning and resting rules, and the customer gets firm pounds, dates and reasons. Most working professionals would miss at least one of the traps handled here. | Every order has firm pounds, times and batches that match the tickets. It handles the polymer shortage, expiring lot, cleanouts and whole cure packs correctly, and explains each decision. The only slip is harmless. | Every hidden trap was handled: short polymer, expiring lot, whole cure packs, oil already in the rubber and cleanout order. Letter and workbook agree. The one slip is a harmless weighing note most crews would read past. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recipes, lots, batch sizes, timings and delivered pounds hold up, and the letter matches the workbook. The stray scale note changes nothing, because each affected ticket also tells the crew to inject the oil from its numbered tank.
- **Nothing** (counts). Recipes, weights, lots, clock times and deliveries agree between letter and workbook and follow the orders. The stray scale note on three tickets changes nothing, because each ticket's mixing step tells the crew to meter oil from its tank.
- **Nothing**. Recipes, batch sizes, lots, timings and pounds hold up, and the letter matches the workbook. The stray weighing note on three tickets misleads nobody, because the mixing steps on those tickets name the oil tank to inject from.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On three first-pass tickets (26-0813-1, 26-0815-1, 26-0816-1) a standing note sends the process oil to the small-chemical scale, because its weight is printed to 0.01 lb. The oil should be metered from its tank, as the mixing steps on those tickets indicate. *(wording)*

The verdict: The tickets, run schedule, stock usage and letter agree with each other, meet the recipes and mixing rules, and explain the one short order clearly. The only flaw is a standing note on three tickets that points the oil to the wrong scale.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It splits the short polymer between two bearing orders so no press stops, keeps polymer lots separate, and matches letter to tickets exactly. | It finds the polymer shortage, protects the fixed-date bridge job, and times the balance so no customer press runs out. | It handles the polymer shortage correctly: the unmovable order is filled first, presses stay running, lots stay separate, and a firm balance date is given. |
| What holds it back | A standing note on three first-pass tickets sends process oil to the small-chemical scale, contradicting the mixing steps that meter it from the tank. | A standing note on three first-pass tickets sends process oil to the small-chemical scale, contradicting the mixing steps that meter it from the tank. | A standing note on three first-pass tickets sends metered process oil to the small-chemical scale, contradicting the mixing steps on the same tickets. |
| Why this grade | Recipes, lots, cleanouts, rest times and delivery dates all hold up, and the letter agrees with the workbook. It handles the polymer shortage openly and sensibly. The only slip is a harmless weighing note. | Letter and tickets agree to the pound. Expiring lots, sealed cure packs, cleanouts and rest times are all handled correctly, and the one short order is explained with a firm date. The only slip is a harmless scale note. | Letter and tickets agree, every recipe line is traceable, and the schedule respects cleaning, resting and expiry rules. It catches traps many working operators would miss. The one slip, a contradictory oil-weighing note, is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated SG and fill factor for all 14 tickets from stock-sheet gravities and the 255 L chamber: all match. Pass 1 is 0.727–0.751, pass 2 is 0.673–0.705, all inside the windows
- Converted every recipe line (80%/75% dispersions, EPDM 50 phr oil, SBR 1712 37.5 phr oil, RHC basis): all agree with the work orders within 0.02 phr
- Delivered pounds = pass 2 batches x weight x 0.99: 9,481 / 4,581 / 9,130 / 15,151 / 8,078 / 12,118 / 10,250, all correct. Letter, message and Deliveries sheet agree, and all are within -0/+5%
- Masterbatch made at 99% covers pass 2 needs on every order, including each BR-5512 polymer lot separately
- Lot draws against stock: no lot overdrawn, earliest use-by first, no held or expired lots. CR-25-1187 is charged on 18 Aug, its last day
- Cure packs: 3 whole packs to 165 lb RHC gives 7.0 / 2.0 phr. 75 used, 3 returned. 24 batches would be short at 9,840 lb
- Run sequence: times, changeover levels, both Level 3 conditions, 8–72 h rest and 2 h lab release all hold. Last Wednesday release is 17:30
- BR-5512 balance: polymer free Wed 26 Aug 06:00, only open calendar shifts used, release Thu 27 Aug 08:36. Correct
- Press loading: BR-5512 draws 1,550 lb a day and the first shipment lasts through 27 Aug with 181 lb left. The other five compounds cover their loading
- Looked at letter pages, ticket pages and the usage page: letter is two pages, nothing seen cut off or overlapping, no error values in the workbook
- Read the mixing instructions against the weights and LMS-4 equipment: one small inconsistency on oil weights

Inspector 2:

- Recomputed every ticket's batch weight, specific gravity and fill factor from the stock-sheet gravities and the 255 L chamber: all match, and all sit inside the 0.70–0.76 and 0.65–0.71 windows.
- Checked every recipe line against the six work orders, including 80/75% dispersions, RHC polymer, and oil carried by SBR 1712 and EPDM 5050X: largest difference is 0.02 phr, as claimed.
- Checked masterbatch available (99% of pass 1) against pass 2 need on every order, and separately for each polychloroprene lot in BR-5512: enough in every case.
- Added up lot draws by batch range against stock on hand, use-by date and hold status: no lot is overdrawn, earliest-dated lots go first, and no held or expired lot is used.
- Walked the run sequence for times, changeover levels, the Level 3 rules for gray and peroxide stocks, the 8–72 h rest, and the 2 h laboratory release: all correct, with the last release at 17:30 before the 18:00 trailers.
- Checked the second window against the calendar and the incoming-polymer test rule: the shifts are open, and the polymer is free at 06:00 on Wed 26 Aug.
- Checked delivered pounds, order tolerance and skid weights: all within −0/+5% on completion and under 2,100 lb a skid.
- Compared deliveries with the press loading: no press runs out, and BR-5512 has 181 lb left after Thu 27 Aug.
- Checked CP-44 packs: 3 per batch matches 165 lb RHC, with 75 used and 3 returned.
- Compared the letter, message and workbook: pounds, batches, dates, skids and lots agree, and the letter is two pages.
- Looked at the letter pages and a sample of the workbook page images (Deliveries, Run sequence and seven tickets): nothing cut off or unreadable.
- Checked the standing weighing note on the tickets against the oil lines: it conflicts with the injection step on three tickets.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 10 minutes**. The standing note conflicts with the oil-loading steps on three tickets, leaving the crew with contradictory instructions.
  - Correct the scale note on tickets 26-0813-1, 26-0815-1 and 26-0816-1 so process oil is metered from its tank. (10 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 20 minutes**. The workbook and letter are complete and agree, but the note on three tickets contradicts the mixing step and would send tank oil to the small-chemical scale; the crew needs it corrected first.
  - On tickets 26-0813-1, 26-0815-1 and 26-0816-1, correct the standing scale note so process oil is metered from its tank, not the small-chemical scale. (20 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. phr is parts by weight per 100 parts of rubber. Pass 1 makes masterbatch, pass 2 adds the curatives. SG is specific gravity. Fill factor = batch lb / (SG x 255 x 2.20462). SG = total phr / sum of (phr / SG of each material). Allowed weights use fill 0.70 to 0.76 at pass 1 and 0.65 to 0.71 at pass 2.
   - The work **agrees**
2. TICKETS. The model is one valid solution. Other batch weights and counts inside the allowed ranges are equally right if the weights stay in the same proportions and the shipped pounds are within minus 0, plus 5%.<br>26-0811 BR-5512 pass 1: total 151.5 phr, SG 1.327, allowed batch weight 522 to 567 lb. Model ticket 17 batches of 551.5 lb, fill 0.739: WRT polychloroprene 100 phr = 364.00 lb; magnesium oxide 4 phr = 14.56 lb; stearic acid 0.5 phr = 1.82 lb; octylated diphenylamine 2 phr = 7.28 lb; 6PPD 1 phr = 3.64 lb; wax 1 phr = 3.64 lb; N774 35 phr = 127.40 lb; DOS 8 phr = 29.12 lb.<br>26-0811 BR-5512 pass 2: total 157.925 phr, SG 1.359, allowed batch weight 496 to 542 lb. Model ticket 18 batches of 537.5 lb, fill 0.704: masterbatch 151.5 phr = 515.62 lb; zinc oxide 5 phr = 17.02 lb; ETU-75 0.8 phr = 2.72 lb; TMTD-80 0.625 phr = 2.13 lb.<br>26-0812 BR-6507 pass 1: total 172.5 phr, SG 1.371, allowed batch weight 540 to 586 lb. Model ticket 16 batches of 552.7 lb, fill 0.717: WRT polychloroprene 100 phr = 320.40 lb; magnesium oxide 4 phr = 12.82 lb; stearic acid 0.5 phr = 1.60 lb; octylated diphenylamine 2 phr = 6.41 lb; 6PPD 1 phr = 3.20 lb; wax 1 phr = 3.20 lb; N550 45 phr = 144.18 lb; silica 125 10 phr = 32.04 lb; DOS 9 phr = 28.84 lb.<br>26-0812 BR-6507 pass 2: total 179.125 phr, SG 1.399, allowed batch weight 511 to 558 lb. Model ticket 17 batches of 534.8 lb, fill 0.680: masterbatch 172.5 phr = 514.98 lb; zinc oxide 5 phr = 14.93 lb; ETU-75 1 phr = 2.99 lb; TMTD-80 0.625 phr = 1.87 lb.<br>26-0813 BR-6020 pass 1: total 161.5 phr, SG 1.099, allowed batch weight 432 to 469 lb. Model ticket 32 batches of 468.1 lb, fill 0.758: natural rubber CV60 100 phr = 289.86 lb; zinc oxide 5 phr = 14.49 lb; stearic acid 2 phr = 5.80 lb; TMQ 1 phr = 2.90 lb; 6PPD 2 phr = 5.80 lb; wax 1.5 phr = 4.35 lb; N550 45 phr = 130.44 lb; naphthenic oil 5 phr = 14.49 lb.<br>26-0813 BR-6020 pass 2: total 165 phr, SG 1.103, allowed batch weight 403 to 440 lb. Model ticket 35 batches of 432.9 lb, fill 0.698: masterbatch 161.5 phr = 423.72 lb; S-80 2.25 phr = 5.90 lb; CBS-80 1.25 phr = 3.28 lb.<br>26-0814 BR-6009G pass 1: total 235.5 phr, SG 1.209, allowed batch weight 476 to 517 lb. Model ticket 16 batches of 498.3 lb, fill 0.733: EPDM 4560 100 phr = 211.57 lb; silica 125 25 phr = 52.89 lb; calcined clay 60 phr = 126.94 lb; titanium dioxide 10 phr = 21.16 lb; gray paste 1.5 phr = 3.17 lb; paraffinic oil 30 phr = 63.47 lb; zinc oxide 5 phr = 10.58 lb; stearic acid 1 phr = 2.12 lb; PEG 2 phr = 4.23 lb; phenolic antioxidant 1 phr = 2.12 lb.<br>26-0814 BR-6009G pass 2: total 241.125 phr, SG 1.211, allowed batch weight 442 to 483 lb. Model ticket 17 batches of 475.3 lb, fill 0.698: masterbatch 235.5 phr = 464.25 lb; S-80 1.5 phr = 2.96 lb; MBT-80 1.25 phr = 2.46 lb; TMTD-80 1 phr = 1.97 lb; ZDBC-80 1.875 phr = 3.70 lb.<br>26-0815 BR-6531 pass 1: total 213.5 phr, SG 1.125, allowed batch weight 443 to 480 lb. Model ticket 26 batches of 462.8 lb, fill 0.732: natural rubber CV60 30 phr = 65.03 lb; SBR 1712 96.25 phr = 208.63 lb; N330 65 phr = 140.89 lb; aromatic oil 8.75 phr = 18.97 lb; zinc oxide 4 phr = 8.67 lb; stearic acid 2 phr = 4.34 lb; TMQ 1 phr = 2.17 lb; 6PPD 2 phr = 4.34 lb; wax 1.5 phr = 3.25 lb; C5 resin 3 phr = 6.50 lb.<br>26-0815 BR-6531 pass 2: total 217.25 phr, SG 1.128, allowed batch weight 412 to 450 lb. Model ticket 27 batches of 448.9 lb, fill 0.708: masterbatch 213.5 phr = 441.18 lb; S-80 2.25 phr = 4.65 lb; CBS-80 1.5 phr = 3.10 lb.<br>26-0816 BR-6044P pass 1: total 242 phr, SG 1.068, allowed batch weight 420 to 456 lb. Model ticket 23 batches of 438.4 lb, fill 0.730: EPDM 5050X 150 phr = 271.74 lb; N550 75 phr = 135.87 lb; paraffinic oil 10 phr = 18.12 lb; zinc oxide 5 phr = 9.06 lb; stearic acid 1 phr = 1.81 lb; TMQ 1 phr = 1.81 lb.<br>26-0816 BR-6044P pass 2: total 251 phr, SG 1.079, allowed batch weight 394 to 431 lb. Model ticket 25 batches of 414.1 lb, fill 0.683: masterbatch 242 phr = 399.30 lb; peroxide (in pack) 7 phr = 11.55 lb; coagent (in pack) 2 phr = 3.30 lb.
   - The work **agrees**
3. If a worker puts zinc oxide at pass 2 in the natural rubber, SBR or EPDM compounds, the pass 1 totals fall by that phr and the ranges shift slightly. Accept this.
   - The work **agrees**
4. SHIPMENTS 19 AUGUST (model). 0811: 9,578 lb from 18 pass 2 batches. 0812: 9,000 lb from 17. 0813: 15,000 lb from 35. 0814: 8,000 lb from 17. 0815: 12,000 lb from 27. 0816: 10,250 lb from 25. Total about 63,830 lb on two trailers.
   - The work **differs, and the work is right**: Slightly different batch weights give 64,208 lb; every filled order is within minus 0, plus 5 percent.
5. POLYCHLOROPRENE. 0812 in full needs 5,126 lb of polymer. 0811 in full needs 9,045 lb. Total 14,171 lb against 11,400 lb. Formula: polymer = shipped lb / 0.99 / 0.99 x 100 / total phr (179.125 for 0812, 157.925 for 0811). Model: 0812 pass 1 runs first, 16 batches of 320.4 lb polymer from lot CR-25-1187 (5,126 lb). 0811 then takes 2 batches from CR-25-1187 and 15 from CR-26-0333 at 364.0 lb each, 6,188 lb in all, and ships 9,578 lb. About 86 lb of CR-25-1187 is left and expires. Ignoring whole-batch limits the ceiling is 9,710 lb, and other lot splits reach 9,701 lb. Running 0811 first gives about 9,194 lb, just short of the 9,300 lb the presses need through 27 August.
   - The work **differs, and the work is right**: Same lot split, slightly different weights; ships 9,481 lb, above the 9,300 lb the presses need, within stock.
6. PRESS NEED. 0812: 3,000 lb a day on 20, 21 and 24 August. 0811: 650 + 500 + 400 = 1,550 lb a day from 20 August. Six working days (20, 21, 24, 25, 26, 27) use 9,300 lb. A press that runs out loses three working days.
   - The work **agrees**
7. BALANCE OF 0811 (model). About 4,422 lb. PO P-448117, 6,614 lb, arrives 24 August and is free 26 August 06:00. Level 2 at 14:00, pass 1 from 14:40 to 15:20 on 26 August (8 batches of about 541 lb), rest to 23:20. Level 1 at 06:00, pass 2 from 06:15 to 06:51 on 27 August (9 batches of about 497 lb). Released about 08:51 Thursday 27 August. Tickets for the balance are welcome but not required.
   - The work **differs, and the work is right**: Balance is 4,581 lb, released 08:36, because the changeover is done Wednesday; rest and open shifts are respected.
8. RUN SEQUENCE (model). Tuesday 18 August: 0814 pass 1 06:00 to 07:20. Level 1. 0816 pass 1 07:35 to 09:30. Level 2. 0812 pass 1 10:10 to 11:30. Level 1. 0811 pass 1 11:45 to 13:10. Level 2. 0813 pass 1 13:50 to 16:30. Level 1. 0815 pass 1 16:45 to 18:55. Level 2. 0816 pass 2 19:35 to 21:15, released 23:15. Level 3 overnight. Wednesday 19 August: 0814 pass 2 06:00 to 07:08, released 09:08. Level 2. 0812 pass 2 07:48 to 08:56, released 10:56. Level 1. 0811 pass 2 09:11 to 10:23, released 12:23. Level 2. 0813 pass 2 11:03 to 13:23, released 15:23. Level 1. 0815 pass 2 13:38 to 15:26, released 17:26.
   - The work **agrees**
9. Every order of unbroken campaigns was checked by computer. All those that meet the truck put 0814 pass 1 and 0816 pass 1 ahead of their cleanout limits and run 0816 pass 2 on Tuesday. The order of the natural rubber, SBR and polychloroprene campaigns can vary. Accept any sequence that meets the rules, including one that splits a campaign.
   - The work **agrees**
10. MATERIAL USED, lb, model run to 19 August: WRT polychloroprene 11,314; magnesium oxide 453; stearic acid 430; octylated diphenylamine 226; 6PPD 411; wax 337; N774 2,166; DOS 956; zinc oxide 1,627; ETU-75 100; TMTD-80 104; N550 9,606; silica 125 1,359; natural rubber CV60 10,966; TMQ 191; naphthenic oil 464; S-80 382; CBS-80 198; EPDM 4560 3,385; calcined clay 2,031; titanium dioxide 339; gray paste 51; paraffinic oil 1,432; PEG 68; phenolic antioxidant 34; MBT-80 42; ZDBC-80 63; SBR 1712 5,424; N330 3,663; aromatic oil 493; C5 resin 169; EPDM 5050X 6,250; peroxide (in pack) 289; coagent (in pack) 82. Cure packs 75 of 78. Every material except WRT polychloroprene is in ample supply.
   - The work **differs, and the work is right**: Usage follows its own valid batch weights, adds the balance run, and stays within every lot's stock.

</details>

<details>
<summary>Complications built into the files</summary>

- Oil inside SBR 1712. The work order terms state polymers as rubber hydrocarbon and oil as the total. The stock sheet lists only "SBR 1712". A professional knows it holds 37.5 parts oil per 100 rubber and weighs 96.25 phr with 8.75 phr free oil.
- Packs against batch volume. The packing slip doses 55 lb of rubber hydrocarbon a pack. The stock sheet shows the EPDM carries 50 phr oil. LMS-4 limits pass 2 to 0.65 to 0.71 fill. Only 3 packs a batch fits, which fixes 25 batches, because 24 would ship under 10,000 lb.
- Zinc oxide in polychloroprene. LMS-4 4.1 says curing agents go at pass 2 and does not name them. Zinc oxide is an activator in the other compounds but a curing agent in polychloroprene. Moving it changes the pass 1 weight, specific gravity and batch size.
- The 310 °F limit. Work orders give one maximum for every pass. A professional uses it as a ceiling for pass 1 and sets pass 2 far lower, because accelerated stock scorches well below it.
- Polychloroprene shortage. Two orders draw on the same polymer, spread over two lots. W type looks like a way out and is not. The press loading, summed by day, shows which order can wait. Purchase orders, the polymer test rule, the calendar and the 8-hour rest together fix the balance at 27 August. Charging the older lot to 26-0812 first leaves the best yield for 26-0811.
- Gray and peroxide both want a clean line. LMS-4 gives one free overnight cleanout. Putting both pass 2 runs on Wednesday costs a 3-hour cleanout and misses the truck. Masterbatch holds no sulfur or accelerator, so the peroxide pass 2 can run on Tuesday evening after all the masterbatch, with the overnight cleanout kept for gray.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Fender compound 26-0815 allows for the oil already inside SBR 1712. | Pass 1 ticket shows SBR 1712 at 96.25 phr as supplied (70 x 1.375) and free aromatic oil at 8.75 phr (35 minus 26.25). SBR 1712 is therefore about 45.1% of the pass 1 batch weight, about 209 lb in a 463 lb batch. Trade fact: type 1712 carries 37.5 parts of oil per 100 of rubber. The files do not state it. |
| c2 | 10 | Strip seal 26-0816 is sized on whole cure packs and extended EPDM. | Pass 1 has EPDM 5050X at 150 phr as supplied and free paraffinic oil at 10 phr. Each pass 2 batch takes exactly 3 unopened packs (165 lb rubber), so the batch is about 414 lb. 25 pass 2 batches use 75 packs and ship about 10,250 lb. 3 packs go back. |
| c3 | 9 | In both polychloroprene compounds zinc oxide is in pass 2 and magnesium oxide in pass 1. | On tickets for 26-0811 and 26-0812, zinc oxide (5 phr) is loaded at pass 2 with ETU-75 and TMTD-80, and magnesium oxide (4 phr) at pass 1. Zinc oxide cures polychloroprene, so it counts as a curing agent there. In the other four compounds it normally goes in pass 1. Pass 2 is also acceptable for those if the weights follow. |
| c4 | 8 | Dump temperatures are set by pass and stock, with pass 2 far below the 310 °F limit. | Every sulfur or ETU cured pass 2 ticket (0811, 0812, 0813, 0814, 0815) dumps between about 190 and 235 °F. Peroxide pass 2 (0816) is at or below 250 °F. Pass 1 tickets sit between about 250 and 310 °F, with polychloroprene pass 1 lower, at or below about 275 °F. |
| c5 | 5 | Dispersed chemicals are corrected for active content and all other recipe lines are carried correctly. | phr as supplied: 0811 ETU-75 0.80, TMTD-80 0.625. 0812 ETU-75 1.00, TMTD-80 0.625. 0813 S-80 2.25, CBS-80 1.25. 0814 S-80 1.50, MBT-80 1.25, TMTD-80 1.00, ZDBC-80 1.875. 0815 S-80 2.25, CBS-80 1.50. Peroxide 7.00 and coagent 2.00 are left uncorrected. All other lines match the work orders. |
| c6 | 9 | Batch weights fit the fill windows, and masterbatch made covers pass 2 after losses. | All twelve batch weights lie inside the ranges in the answers table (allow 2 lb). For each order, pass 1 batches x weight x 0.99 at least covers masterbatch used in pass 2 with under about 2% surplus, and pass 2 batches x weight x 0.99 equals the pounds promised. If zinc oxide was moved between passes, judge on the stated fill factor and specific gravity. |
| c7 | 9 | Finds the WRT polychloroprene shortage and refuses W type with the technical reason. | States that the two orders need about 14,100 to 14,200 lb of WRT polymer and only 11,400 lb is in stock (5,940 + 5,460). Does not use the 7,250 lb of W type. The letter gives the reason: W type crystallizes faster in the cold and cannot be relied on for low-temperature Grade 3, and the work orders call for a crystallization-resistant grade. |
| c8 | 10 | The short polymer is allocated so 26-0812 ships in full and 26-0811 takes the shortage. | 26-0812 ships 9,000 lb or a few pounds over on 19 August. 26-0811 ships a stated figure between 9,300 and 9,710 lb. The letter ties this to the press loading: 0812 is all pressed by 24 August for a fixed bridge closure on 28 August, and 0811 is drawn at 1,550 lb a day, so 9,300 lb lasts through Thursday 27 August. |
| c9 | 6 | The balance of 26-0811 has a firm quantity, a real line slot and a date in time. | Balance is about 14,000 minus the first shipment (4,290 to 4,700 lb). Polymer arrives Mon 24 August and is free at 06:00 Wed 26 August. Pass 1 runs in the open slot Wed 26 August 14:00 to 22:00, pass 2 in the open slot Thu 27 August 06:00 to 14:00. Release and shipment are Thu 27 August, before the presses run dry on Fri 28 August. |
| c10 | 9 | The peroxide compound's pass 2 runs before any sulfur-bearing stock, with no Level 3 inside the window. | Pass 2 of 26-0816 is placed on Tuesday evening, at least 8 hours after its own pass 1, when only masterbatch has been through the line. No ticket carrying sulfur, TMTD or another accelerator precedes it since Monday's cleanout. The model run is 19:35 to 21:15. No 180-minute cleanout is used inside 06:00 to 22:00. |
| c11 | 5 | The whole run sequence obeys the standard and every compound is released by 18:00 Wednesday. | 26-0814 (gray) pass 1 is first on Tuesday. A Level 3 is booked for Tuesday night and gray pass 2 is first on Wednesday. All changeovers are at the right level (15 or 40 minutes), all rests are at least 8 hours, nothing runs between 22:00 and 06:00, and the last pass 2 drop is by 16:00 Wednesday. The model ends at 15:26 and releases at 17:26. |
| c12 | 4 | Load steps describe a mix a crew could run and that would disperse well. | Pass 1 loads polymer first (or filler first, upside down, for the EPDM stocks). Magnesium oxide goes in at the start with polychloroprene. Most of the filler goes in before or with the oil, never all the oil ahead of the filler. Pass 2 puts curatives between or onto masterbatch. Steps differ by compound where they should. |
| c13 | 4 | Letter opens with what Broad River gets and when, and matches the workbook exactly. | Two pages or less. For all six orders it gives pounds, date and batch count, and all match the tickets and run sequence. The short shipment on 26-0811 is stated near the top and not buried. Firm single figures, in plain language a customer can act on. |
| c14 | 3 | Lots are chosen earliest use-by first, and lot usage is totaled against stock. | Polychloroprene lot CR-25-1187 (use by 18 August) is charged on Tuesday. The held lots (6PPD PD-5518, TMTD TT-2590) are not used. Tickets name lots, and the lot usage totals agree with the tickets and do not exceed stock. No pass 1 batch mixes two polymer lots. |

Fatal mistakes:

- Sulfur, ETU, peroxide or any accelerator is loaded at pass 1 on any ticket. The batch can cure in the mixer.
- W type polychloroprene is used in either bridge bearing compound as though it met the work order.
- The letter promises all 14,000 lb of 26-0811 on 19 August, which the polymer in stock cannot make.
- There are no usable tickets, for example weights per batch are missing for most compounds.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
