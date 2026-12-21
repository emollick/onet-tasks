# Build the print and mail size schedule

[All jobs](../../../README.md) › [Office support](../../README.md) › [Mail Clerks and Mail Machine Operators, Except Postal Service](../README.md) › demanding assignment for O\*NET task 13273

> **O\*NET task:** Read production orders to determine types and sizes of items scheduled for printing and mailing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read fifteen production orders and turn them into a schedule of item sizes, mail pieces, machine time and paper, with a one-page note to the owner. |
|:---|:---|
| Employer (invented) | Duck Creek Parish Press, Green Bay, WI |
| To hand over | Excel workbook (four-tab size schedule) and one-page Word note |
| Time a person needs from scratch | **11 hours** (three estimates: 8, 11, 11) |
| Left for a person after the AI | **14 minutes**, so 97.9% of a person's time is saved (three judges: 6 minutes, 14 minutes, 15 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#mail-floor**, Thursday, September 10, 2026
>
> **Dana Gutierrez** 8:06 AM  
> Morning. The orders for the mail week of September 21 are in the folder, fifteen of them, 26-418 through 26-432. I need the size schedule for that week.
>
> **Dana Gutierrez** 8:08 AM  
> Use our form, `size_schedule_form.xlsx`, all four tabs:
> - Items: every piece on every order, with what it is, flat and finished size, fold, stock, count, and what to pull
> - Mail pieces: each finished piece, with size, thickness, weight, card/letter/flat, class, line and truck date
> - Run plan: inserter and hand table, day by day, in hours
> - Pull list: paper and envelopes against Josiah's count
>
> **Josiah Flores** 8:15 AM  
> I make plates first thing Monday the 14th and print all that week. I cut and fold straight off the Items tab, so put down there what you want me to run.
>
> **Ashley Padilla** 8:17 AM  
> Order sheets and proofs are the two PDFs. I had a few changes after I printed the sheets, those are in my email from last night. Two customer emails are in there too. Bradley's list counts are in the CSV.
>
> **Dana Gutierrez** 8:21 AM  
> Thanks. The floor sheet by the dock door is in the folder too, it has the machines and everybody's hours.
>
> With the schedule I want a note to me, one page, in Word. Tell me what I have to decide or call a customer about before Monday, what you would do on each one, and which call comes first. Order numbers on everything. I make my calls tomorrow after lunch.
>
> **Dana Gutierrez** 8:22 AM  
> Skip postage dollars, Ashley prices that after. For weights, figure them from the paper and the carton labels, we won't have samples to put on the scale until it's printed.
>
> **Dana Gutierrez** 8:23 AM  
> So two files back to me: the filled-in form as .xlsx and the note as .docx. Thanks.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [email\_foundation\_dates.eml](inputs/email_foundation_dates.eml) · email, 1 KB
- [email\_order\_changes.eml](inputs/email_order_changes.eml) · email, 1 KB
- [email\_sisters\_annual\_report.eml](inputs/email_sisters_annual_report.eml) · email, 1 KB
- [list\_counts.csv](inputs/list_counts.csv) · CSV table, 1 KB
- [production\_orders\_26-418\_to\_26-432.pdf](inputs/production_orders_26-418_to_26-432.pdf) · PDF, 80 KB
- [proofs\_by\_order.pdf](inputs/proofs_by_order.pdf) · PDF, 60 KB
- [shop\_floor\_sheet.docx](inputs/shop_floor_sheet.docx) · Word document, 38 KB
- [size\_schedule\_form.xlsx](inputs/size_schedule_form.xlsx) · Excel workbook, 11 KB
- [stock\_count\_2026-09-09.xlsx](inputs/stock_count_2026-09-09.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [note\_to\_dana\_2026-09-10.docx](output/note_to_dana_2026-09-10.docx) · Word document, 38 KB
- [size\_schedule\_2026-09-21.xlsx](output/size_schedule_2026-09-21.xlsx) · Excel workbook, 23 KB

note\_to\_dana\_2026-09-10.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note_to_dana_2026-09-10.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dana, the size schedule and your one-page note are done. All four tabs of the form are filled in for 26-418 through 26-432.
>
> **Call St. Wenceslaus (26-422) first.** Their dinner card stops selling tickets Wednesday 9/23, so mailing nonprofit on Monday 9/21 is too late. It needs to print this Monday and ride the truck Wednesday 9/16, First-Class.
>
> The note has seven more calls in order, plus one decision that is yours alone: using the Ash Wednesday envelopes for 26-420.
>
> **How the schedule is filled in**
> - It assumes a yes on everything I recommend. On the Items tab, yellow lines are on hold until you give the OK, and each one says what the order originally called for. Josiah should not plate a yellow line before then.
> - Everything fits the week's hours, but 26-430 finishes Friday 9/25 and rides Monday 9/28 instead of Friday.
> - As ordered, we are 1,498 short on #9 envelopes. Moving the 26-432 reply envelope to #6¾ covers it. If they say no, the #9s need ordering Friday.
>
> **Please check**
> - **Postal rules:** the size, weight, tab and presort limits are not in the folder. I used the standard postal rules from memory, so have Ashley confirm 26-419, 26-422, 26-423 and 26-424 with the postal clerk.
> - **Two close ones:** 26-419 figures at 0.99 oz against a 1 oz limit, and 26-420 at 0.236 in. against ¼ in. Make up one of each from blank stock before Josiah runs them.
> - **Work with no rate on the floor sheet:** I allowed 1.5 hours to hand-fold 26-429. Putting stamps on 26-421, metering 26-419 and banding 26-427 are not in the hours.
> - **Early trucks:** 26-418, 26-425 and 26-432 finish early, so they ride a day or two ahead of their order dates. Hold them if a customer wants the exact day.
>
> I left "Done by" blank on each tab.
>
> Files are in /work/output:
> - size_schedule_2026-09-21.xlsx
> - note_to_dana_2026-09-10.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 14 minutes | 3 | 1 |
| Without it | 8 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **6 minutes**. The schedule, quantities, dates and calls hold up and can be worked from. One fallback instruction is wrong: if the parish refused the smaller envelope, Dana would buy envelopes that jam the inserting machine.
  - For order 26-432, remove the advice to order larger reply envelopes if the parish refuses; say they jam the machine, in the note and on two schedule tabs. (6 minutes)
- **8 minutes** (counts). The schedule's counts, sizes and dates hold up, and the note catches the serious problems and puts the urgent call first. One fallback is wrong: if the parish refuses, it would have Dana buy envelopes that jam the machine.
  - For Good Shepherd (26-432), say the smaller reply envelope is required because the #9 jams the inserting machine, and remove the advice to order #9s from the note and schedule. (8 minutes)
- **8 minutes**. The sizes, counts, dates and calls hold up and the main advice is sound. One fallback instruction is wrong, and following it would buy envelopes that jam the machine on a tight day.
  - For order 26-432, correct the note and schedule: the smaller reply envelope is required because the #9 jams the inserting machine, so remove the advice to order #9s if refused. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. For 26-432, the note says to order more #9 reply envelopes if the parish refuses the smaller size. A #9 is too long for the 6 x 9 envelope and would jam the inserting machine. The smaller envelope is needed for fit, not just stock. *(reasoning or advice)*
2. The note says the 26-422 dinner card "cannot stay glossy" because the Sisters' covers use the heavy gloss stock. Those covers could move to the lighter gloss cover, with 1,400 sheets on hand and 998 needed, leaving enough heavy gloss for the card. *(reasoning or advice)*

The verdict: The schedule is complete and its sizes, weights, counts and machine hours hold up, with a clear one-page call list. Two pieces of advice are wrong: a backup reply envelope that would jam the machine, and a claim that the dinner card cannot stay glossy.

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
| What it does best | It catches nearly every hidden mailing problem across fifteen orders and turns them into a ranked one-page call list backed by a complete, consistent schedule. | It catches nearly every hidden mailing problem across fifteen orders and turns them into a ranked, one-page call list with workable fixes. | It catches nearly every hidden problem in fifteen orders and turns them into a ranked one-page call list with a workable fix for each. |
| What holds it back | The fallback for 26-432 is wrong: ordering more #9 reply envelopes would jam the inserter, because they are too long for the 6 x 9. | It misses that a #9 reply envelope will jam in the 6 x 9, so its fallback advice for 26-432 is wrong. | It treats the Good Shepherd reply envelope as a stock shortage, so its fallback of ordering more #9s would jam the inserter. |
| Why this grade | Dana can make her calls and Josiah can print from this. Counts, weights, stock and daily hours hold together. The two errors affect a backup plan and one paper option, while the main recommendations still work. | The schedule is complete, the arithmetic holds, and the right customer is called first. The envelope error only bites if the parish refuses the recommended fix, and the gloss point costs an option, not the job. | All four tabs are filled in and usable, the right call comes first, and the main recommendations work. The two confirmed errors affect a fallback and a missed glossy option, not the plan itself. Most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **6 minutes**. The sizes, counts, run plan and call order hold up and can be used. One fallback is wrong: if Good Shepherd refuses the smaller envelope, Dana would buy envelopes that jam the machine.
  - Correct the Good Shepherd advice in the note and schedule: the original reply envelope is too long for the outer envelope, so the smaller one is required and ordering more won't help. (6 minutes)
- **14 minutes** (counts). The schedule is complete, its figures hold up, and it catches the serious problems in the orders. But one fallback would buy envelopes that jam the machine, and one customer call rests on a wrong claim. Both are quick fixes.
  - For Good Shepherd (26-432), remove the advice to order more #9 envelopes; say the smaller reply envelope is required because a #9 jams the machine. Fix note, schedule and message. (8 minutes)
  - Correct the Foundation (26-430) entry: Friday's truck is also possible by moving two smaller jobs to Monday, so Dana can choose before she calls him. (6 minutes)
- **15 minutes**. The sizes, counts, hours and stock figures hold up, and the main problems were caught. But two of Dana's calls rest on wrong advice: one fallback would jam the machine, and one customer would be wrongly refused gloss.
  - Good Shepherd (26-432): remove the advice to order longer reply envelopes if they refuse; those jam the machine. Say the smaller envelope is required, in the note and pull list. (7 minutes)
  - St. Wenceslaus (26-422): correct "cannot stay glossy" before the first call. Offer the thicker gloss stock if the Sisters accept a lighter cover, and adjust the Sisters' entry to match. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For the Good Shepherd mailing (26-432), it says to order more #9 reply envelopes if the customer refuses the smaller size. A #9 is too long for that 6 x 9 outer envelope and would jam the inserting machine, so the fallback fails. *(reasoning or advice)*
2. The note says the Foundation appeal (26-430) can make Friday's truck only by making Good Shepherd late for its kickoff. Not so: moving two other jobs, such as the giving statements and cemetery notices, to Monday also works. *(reasoning or advice)*
3. The note says the St. Wenceslaus postcard (26-422) "cannot stay glossy." It could: the Sisters have no strong paper preference, so their covers could use the 80# gloss cover in stock, freeing the thicker gloss for the postcard. *(reasoning or advice)*

Slips that would do no harm:

1. The Mail pieces tab says yellow marks anything different from the order sheet, but three changed truck dates (26-418, 26-425, 26-432) and the new 6 x 11 size (26-431) are not yellow. The notes beside them do explain each change. *(layout or craft)*

The verdict: A thorough, accurate schedule that catches nearly every hidden problem and puts the urgent call first. But its backup plan for one mailing would jam the machine, and the note twice tells Dana she has no other option when she does.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It catches nearly every hidden problem across fifteen orders and turns them into a ranked one-page call list with workable fixes. | It catches nearly every hidden problem across fifteen orders and turns them into a ranked one-page call list with workable fixes. | It catches nearly every hidden problem across fifteen orders and turns them into a ranked one-page call list backed by a fully worked schedule. |
| What holds it back | For Good Shepherd it misses that a #9 reply envelope jams in the 6 x 9, so its "order #9s" fallback would fail. | Its fallback for Good Shepherd, ordering more #9 envelopes, would jam the inserter because a #9 is too long for that outer envelope. | It missed that a #9 reply envelope jams in the Good Shepherd 6 x 9, so its fallback of ordering more #9s would fail. |
| Why this grade | All four tabs are complete and usable, and the note puts the urgent call first. Most clerks would miss several of these size, weight and date traps. The errors sit in a fallback and two overstated claims, not the plan. | The form is complete, counts and hours add up, and the right call comes first. Most clerks would miss several of these problems. The three mistakes concern fallbacks or alternatives; the main recommendations still work. | The schedule is complete and the right call comes first. Most costly mailing problems are caught with workable fixes. One backup plan fails and two claims are too absolute, but the main recommendations still work. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Mail counts against list\_counts.csv, including the 26-419 rerun (412), 26-423 printed at 1,900 and 26-429 printed to the order: all correct
- Ashley's 9/9 changes (26-425 letter, 26-428 letter, 26-431 at 6 x 11): all carried through
- Number up recalculated with 1/8 in. bleed in a 12¾ x 18¾ area, both directions: all correct
- Sheets at +5% and envelopes at +2%, rounded up: all correct
- Pull list totals re-added (OFF60 12,760; GT80 15,879; UC80 6,086; #9 8,984, or 10,698 as ordered, 1,498 short): all correct
- Weights and thicknesses recalculated (26-419 at 1.07 and 0.99 oz, 26-423 at 3.1 and 2.59 oz, 26-420 at 0.292 and 0.236 in.): all correct
- Insert clearance, pocket count and 3/16 in. inserter limit on every inserter job: all pass as scheduled
- Postal size, thickness, booklet, tab, EDDM, presort-minimum and bill rules against trade knowledge: sound
- Offering set count: 13 Sundays + 7 others = 20, 29,200 envelopes: correct
- Run plan hours, set-ups, size changes, Wednesday closure and truck dates: the plan as filled in works
- Tried other inserter sequences to test the note's claim about 26-430 making Friday's truck: the claim is false
- Page images and yellow marking: readable, note is one page, but yellow marking on Mail pieces does not follow its own legend

Inspector 2:

- Recomputed every sheet and envelope pull quantity on Items (5% / 2%, rounded up): all correct
- Recomputed number up for every 13 x 19 item with 1/8 in. bleed in a 12¾ x 18¾ print area, both directions: all correct
- Recomputed weight and thickness for all 14 mailing orders from caliper, basis weights and carton labels: all correct (26-423 is 3.10 oz as ordered and 2.59 on GT80; 26-419 is 1.07 and 0.99; 26-420 is 0.292 in. and 0.236 in.)
- Checked mail counts against list\_counts.csv, including the 26-419 rerun at 412 and 26-423 printed at 1,900: correct
- Checked Ashley's three late changes (26-425 letter, 26-428 letter, 26-431 at 6 x 11): all picked up
- Summed the Pull list against Items and the stock count: correct, including 10,698 #9s needed as ordered and 1,498 short
- Checked Run plan hours, set-ups, Wednesday outage and truck dates against the floor sheet: the plan works
- Checked each insert against the floor sheet's ¼ in. clearance rule: the #9 reply in the 6 x 9 envelope (26-432) fails and the work does not say so
- Checked the postal claims (9/23 ticket cutoff, 0.009 in. card thickness, 3½ x 5 minimum, 3 oz booklet limit, three tabs, bill not nonprofit, 500-piece presort minimum, EDDM flat size): sound
- Tried other inserter sequences for 26-430: one puts it on Friday's truck without endangering 26-432's kickoff
- Looked at the note page and checked phone numbers, dates and one-page length: fine

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW WEIGHTS ARE FIGURED. Ounces = (width x height x basis weight) / (basis size x 500) x 16. Basis size is 374 sq in for bond, 950 for text/offset, 520 for cover. Envelope ounces = carton lb per 1,000 x 16 / 1,000. One 8.5x11: 24# bond 0.192, 60# offset 0.189, 80# text 0.252, 100# text 0.315, 80# cover 0.460, 100# cover 0.575. Thickness = layers x caliper plus the envelope.
   - The work **agrees**
2. MAIL PIECES (recommended version; height x length; thickness; weight; shape; class; line; truck)<br>26-418: 4 1/8 x 9 1/2; 0.063 in; 0.98 oz; letter; Nonprofit; inserter; by Thu 9/24 (must be inserted by Tue 9/22). 2,310.<br>26-419: 4 1/8 x 9 1/2; 0.067; 0.91 (brochure on 60# offset) or 0.99 (80# text), 1.07 as ordered; letter; First-Class single-piece, metered; inserter; by Fri 9/25. 412.<br>26-420: 4 x 7; 0.236 (0.292 as ordered); 1.68 (1.96 as ordered); letter; Nonprofit; hand; Wed 9/23. 1,460.<br>26-421: 5 1/4 x 7 1/4; 0.035; 0.46; letter; First-Class with stamps; hand; by Thu 9/24. 780.<br>26-422: 6 x 9; 0.0096 (0.0077 as ordered); 0.33; card at commercial First-Class presort (cards up to 6 x 9 qualify); calling it a letter by size is also acceptable; ink-jet; week of 9/14, such as Wed 9/16. 1,150.<br>26-423: 5 1/2 x 8 1/2; 0.078 (0.098 as ordered); 2.48 (3.09 as ordered); letter; Nonprofit; three tabs, 1 1/2 in; ink-jet and tabber; Wed 9/23. 1,640 mailed, 260 in cartons.<br>26-424: 4 1/8 x 9 1/2; about 0.11 at the medal; 0.69; letter, nonmachinable; Nonprofit; hand; Fri 9/25. 950.<br>26-425: 4 1/8 x 9 1/2; 0.050; 0.71; letter; First-Class presort (1,284 is over 500; personal giving records belong in First-Class); inserter; Wed 9/23.<br>26-426: 5 1/2 x 8 1/2; 0.022; 0.44; letter; Nonprofit; two tabs is correct for a folded self-mailer this light; Tue 9/22. 2,050.<br>26-427: 6 1/2 x 9; 0.011; 0.29; flat, because 6 1/2 is over 6 1/8 high; EDDM; Thu 9/24. 3,900. Correct as ordered.<br>26-428: 9 x 12; 0.16; 7.2 (6.4 directory + 0.19 letter + 0.58 envelope); flat; Nonprofit; hand; Fri 9/25. 640.<br>26-429: not mailed. 320 cards and A2 envelopes to the will-call shelf by Wed 9/23.<br>26-430: 4 1/8 x 9 1/2; 0.082; 1.31; letter; Nonprofit; inserter, two times through; Mon 9/28. 4,800.<br>26-431: 6 x 11; 0.011; 0.33; letter; Nonprofit; ink-jet; Thu 9/24. 2,655.<br>26-432: 6 x 9; 0.084; 1.94 with the #6 3/4 reply (1.99 with #9); letter; Nonprofit; inserter; by Thu 9/24. 1,680.
   - The work **agrees**
3. INSERTER. Hours with set-up: 26-425 1.36; 26-418 2.04; 26-419 0.77; 26-432 2.40 (includes 0.5 envelope change); 26-430 7.40 (4,800 x 2 / 1,500 + 1.0). Total 13.97, or 14.47 when 26-430 follows 26-432 and the machine goes back to #10. Hours that make the Friday truck: Mon 4 + Tue 4 + Thu 4 = 12. Every order of running was tested: none gets all five on their written dates. Moving only 26-425, 26-418 or 26-419 does not fix it. Moving 26-430 or 26-432 does. 26-432 tells people to come to a kickoff on Sat 10/3, so a Monday 9/28 nonprofit drop is risky. 26-430 has until 10/10-11.<br>Sample plan: Mon 26-425, 26-418, start 26-419 (4.0). Tue finish 26-419, run 26-432, start 26-430 (4.0). Wed none. Thu 26-430 (4.0). Fri 26-430 finishes with about 2.5 hours used, rides Mon 9/28. Other sequences are fine if the hours and dates hold.
   - The work **agrees**
4. HAND TABLE (two people x 4 hours). 26-420 12.2; 26-421 5.2; 26-424 8.6; 26-428 4.0; total 30.0 person-hours against 32 by Thursday noon. 26-420 is done by Tuesday, 26-421 by Wednesday. Hand-stuffing 26-419 (2.35) does not fit in the 2 hours left.
   - The work **agrees**
5. PULL LIST (recommended). Number up on 13 x 19 with bleed: 3 1/2 x 8 1/2 is 6; 5 x 7 is 4; 3 1/2 x 5 is 10; 3 1/2 x 6 is 10; 6 x 9 is 4; 6 x 11 is 3; 6 1/2 x 9 is 2; 5 1/2 x 8 1/2 is 4; 8 1/2 x 11 is 2; 8 1/2 x 14 is 1; 11 x 17 is 1.<br>80# gloss text 15,446 = 26-418 2,426 + 26-423 7,980 + 26-430 5,040 (on hand 16,200; still fits at 15,879 with 433 for 26-419). 100# gloss text 3,528 for 26-432. 80# gloss cover 998 for 26-423. 100# gloss cover 302 for 26-422. 80# uncoated cover 5,784 = 405 + 73 + 205 + 82 + 100 + 2,048 + 84 + 840 + 840 + 930 + 177. 60# offset letter 12,761 = 2,426 + 512 (26-420 slips) + 998 + 1,349 + 672 + 5,040 + 1,764. 60# offset legal 433 for 26-419. 70# offset 11x17 2,153. 24# bond 1,782 = 433 + 1,349. #10 window 8,984 = 2,357 + 421 + 1,310 + 4,896. #10 regular 969. #9 8,984 (would be 10,698 against 9,200 if 26-432 stayed on #9). #6 3/4 2,683 = 969 + 1,714. 6x9 window 1,714. A7 796. A2 327. 9x12 653. Packet mailer 1,490. 20# offering envelopes 29,784.
   - The work **differs, and the work is right**: Slip sheets are exactly 511, not 512. Its different cover and brochure stocks are workable and within the count.
6. CALL ORDER. 26-422 first (it has to print Monday and mail that week, with new stock and class). Then the calls that change Monday's plates: 26-423 (Dwight Long), 26-421, 26-419, 26-420. Then 26-424 (higher postage, nonmachinable) and 26-430 (Anthony Evans, new date). 26-418 and 26-432 are shop fixes that need little more than a courtesy word. Any sensible order after 26-422 is fine.
   - The work **agrees**
7. POSTAL FACTS USED (USPS Domestic Mail Manual, long standing). Letter: 3 1/2 x 5 x 0.007 in minimum, 6 1/8 x 11 1/2 x 1/4 in maximum. Pieces over 4 1/4 high or 6 long must be at least 0.009 in thick or they are nonmachinable. Letter-size booklet without an envelope: 3 oz maximum, three tabs, spine at the bottom or leading edge. Bills must go First-Class. Presorted First-Class needs 500 pieces; Marketing Mail needs 200 pieces or 50 lb. A stiff or lumpy enclosure makes a letter nonmachinable.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. 26-423 with 80# text and the 100# cover works only if 26-422 goes on 80# uncoated cover. 26-420 left on 24# envelopes and knowingly mailed as flats works but costs the parish much more, so it earns half. Mailing finished trays of 26-430 in two drops, Friday and Monday, is fine if each piece has been through twice. Combining 26-419 with another First-Class job to reach 500 earns nothing extra and loses nothing if single-piece metering is given as the normal route.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 26-423 annual report. The order calls the piece "8 1/2 x 11" (the open sheet) and the paper is 100# text and 100# cover. Eight inside sheets and one cover weigh 3.09 oz. An unenveloped letter-size booklet may weigh no more than 3 oz. Dwight Long's email closes off an envelope and cutting pages, but allows a paper change if told. A professional works out the weight, changes the text to 80#, and also fixes the tabs (three) and the spine (bottom).
- 26-422 and 26-423 share cover stock. The postcard is on 80# gloss cover, 0.0077 in. in the stock count, under the 0.009 in. needed for a card over 4 1/4 x 6. The obvious move is to 100# gloss cover, but there are 1,050 sheets and the annual report covers already take 998. Swapping the two covers solves both jobs and lightens the booklet.
- 26-422 timing. The order says only "mail Monday 9/21, nonprofit". The proof says tickets must be bought by September 23. Nonprofit mail commonly takes several days to more than a week, so the card has to move up a week and go First-Class.
- 26-419 cemetery notice. The order calls it an annual care notice at nonprofit. The proof is a bill, the rerun list count is 412 (the first run and the order suggest more than 500), and the package weighs 1.07 oz. Content sets the class, count sets single-piece, and single-piece makes the ounce matter.
- 26-420 offering packets. The order never gives the number of envelopes in a set. It must be counted on the calendar (13 Sundays + 7 specials = 20) and multiplied by the thickness in the stock count. The result, 0.29 in., is over the 1/4 in. letter limit. The 20# envelope in stock brings it to 0.235 in.
- Inserter week. 26-430 has five enclosures for four pockets, so it runs twice. Wednesday is lost to service and Friday work misses the Friday truck, leaving 12 hours for about 14. 26-421 and 26-424 are written up for the inserter but cannot run there, and they fill the hand table, so nothing can be moved to hand. Only 26-430 or 26-432 frees enough time, and the Evans email shows 26-430 is the one with room. The same email and the proof rule out combining the pledge card and match slip.
- Smaller size errors: the 26-418 brochure fold (14 / 3 = 4.67 in., too tall for a #10), the 26-421 RSVP card under the postal minimum, and the 26-432 #9 reply too long for the inserter in a 6 x 9.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finished sizes, types and counts on the Items tab are right for the pieces that need working out. | All ten: 26-418 letter 3 2/3 x 8 1/2; 26-420 set of 20 offering envelopes, 29,200 in all; 26-423 finished 5 1/2 x 8 1/2, 36 pages counting cover, 1,900 printed and 1,640 mailed; 26-425 has three enclosures (pastor letter added by email), 1,284; 26-426 finished 5 1/2 x 8 1/2; 26-428 directory marked supplied/not printed, with a flat 8 1/2 x 11 welcome letter added, 640; 26-429 finished 4 1/4 x 5 1/2, 320, not mailed; 26-430 brochure 3 2/3 x 8 1/2; 26-431 is 6 x 11 (not 6 x 9), 2,655; 26-432 booklet finished 5 1/2 x 8 1/2. C-fold sizes may be written 3.67 or 3 11/16. |
| c2 | 8 | Piece weights are figured correctly from paper basis weights and carton labels. | At least five of these six within 4%, as ordered or with the paper change clearly stated: 26-418 0.98 oz; 26-419 1.07 oz as ordered (0.91 on 60# offset, 0.99 on 80# gloss text); 26-423 3.09 oz as ordered (2.48 on 80# text and 80# cover); 26-425 0.71 oz; 26-430 1.31 oz; 26-432 1.94 to 1.99 oz. This needs the trade basis sizes (bond 17x22, text 25x38, cover 20x26), which the files do not give. |
| c3 | 9 | 26-423 annual report: caught as too heavy to mail as a letter-size booklet, with a workable fix. | Says the booklet as ordered is about 3.1 oz, over the 3 oz limit for an unenveloped letter-size booklet at automation/machinable letter prices. Moves the inside pages to 80# gloss text (2.59 oz with the 100# cover, 2.48 oz with the 80# cover), keeps all 32 pages and no envelope, and says Dwight Long must be told before the paper changes. |
| c4 | 5 | 26-423 annual report: tabs and address panel corrected for a letter-size booklet. | Both: three tabs, not the two ordered; and the mail panel turned (rotated 180 degrees) so the stitched spine is at the bottom under the address, because the approved proof has the spine on top. |
| c5 | 9 | 26-422 postcard: too thin as ordered, and the cover stock shared with 26-423 is worked out. | Says 80# gloss cover is 0.0077 in., under the 0.009 in. minimum for a card bigger than 4 1/4 x 6 to run as a machinable piece. Moves it to 100# gloss cover (0.0096) AND sees that the 1,050 sheets on hand cannot cover both this card (302) and the 26-423 covers (998), total 1,300, with more not due until 9/24. Solves it, best by swapping: card on 100#, annual report cover on 80# (998 of 1,400). Putting the card on 80# uncoated cover (0.0112) also earns full points if the stock count is shown to hold. |
| c6 | 8 | 26-422 postcard: mail date and class changed so it arrives before tickets stop selling. | Sees on the proof that tickets must be bought by Wednesday, September 23 for the September 27 dinner, so Nonprofit Marketing Mail dropped Monday, September 21 is likely to land too late. Prints it first and puts it on a truck in the week of September 14, AND moves it to presorted First-Class (1,150 pieces clears the 500 minimum). Staying at nonprofit earns full points only if it rides by Wednesday, September 16 and the delivery risk is stated. |
| c7 | 8 | 26-419 cemetery notice: recognized as a bill that must go First-Class through the meter. | Says the proof shows charges, a balance forward and an amount payable, so it is a bill and cannot go at nonprofit or any Marketing Mail price. Also uses the rerun count of 412, not 520 or 518, and says that is under the 500-piece minimum for presorted First-Class, so it is metered as single-piece First-Class. |
| c8 | 5 | 26-419 cemetery notice: trimmed to stay under one ounce. | Sees the package is about 1.07 oz as ordered, so each of the 412 pieces would pay for a second ounce, and fixes it. Best is the brochure on 60# offset 8 1/2 x 14 (0.91 oz). Dropping the clean-up slip (0.92 oz) or printing it on another piece is also fine. 80# gloss text (0.99 oz) is fine if it says a made-up sample must be weighed first. |
| c9 | 9 | 26-420 offering packets: set counted as 20 and the thickness problem found and fixed. | Counts 13 Sundays (October 4 to December 27) plus 7 specials = 20 envelopes. Finds about 0.29 in. thick on 24# envelopes, over the 1/4 in. (0.25) limit for a letter, so it would be charged as a flat or parcel. Moves to the 20# offering envelope: about 0.235 in., 29,784 needed of 34,000 on hand. |
| c10 | 8 | Three pieces that will not fit or cannot be mailed at the written size are corrected. | All three: 26-418 brochure, 8 1/2 x 14 in a C-fold is 4 2/3 in. and will not go in a #10, so fold double parallel to 3 1/2 x 8 1/2; 26-421 RSVP card, 3 x 5 is under the 3 1/2 x 5 postal minimum, so make it at least 3 1/2 x 5 (4 1/4 x 6 is the largest at the ordinary card price, but 4 1/4 x 5 1/2 or similar is fine); 26-432 #9 reply is 8 7/8 in. long in a 9 in. envelope, only 1/8 in. clearance against the 1/4 in. the inserter needs, so use the #6 3/4 reply (which also keeps #9 from running short). |
| c11 | 5 | 26-421 and 26-424 moved off the inserter to the hand table, and the medal piece classed correctly. | All three: 26-421 goes to hand because A7 does not run on the inserter; 26-424 goes to hand because of the glued medal; and 26-424 is marked nonmachinable (not automation) because the medal makes it stiff and uneven. Size stays a letter, about 0.11 in. thick and 0.69 oz. |
| c12 | 10 | Run plan adds up, keeps the hard dates, and moves the right job when the inserter runs short. | Shows 26-430 needs two times through (five enclosures, four pockets), 7.4 hours. Shows only 12 inserter hours count toward the Friday truck (no Wednesday, and Friday work rides Monday) against about 14 to 14.5 hours of work. Finishes 26-430 Friday afternoon for the Monday, September 28 truck, citing Anthony Evans's email that the real deadline is October 10-11. Other jobs keep their dates, and the hand table (about 30 hours) fits in the 32 available. |
| c13 | 4 | Pull list needs match the recommended plan and the shelf count. | At least eight of these ten within 2%: 80# gloss text 15,446 (15,879 if 26-419 moves to it); 100# gloss text 3,528; 80# uncoated cover 5,784; 80# gloss cover 998; 100# gloss cover 302; 60# offset letter 12,761; #10 window 8,984; #9 8,984; #6 3/4 2,683; 20# offering envelope 29,784. If the worker chose other acceptable stock, check that the totals follow that choice. |
| c14 | 4 | Sound orders are classed right and left alone, and the note leads with the most urgent call. | All of: 26-425, 26-426, 26-427, 26-428 and 26-431 are not reported as problems; 26-427 (6 1/2 x 9) and 26-428 are flats while 26-426 and 26-431 are letters; and the one-page note puts 26-422 (St. Wenceslaus) first, or first apart from the Monday plate changes as a group, with a recommendation on every item. |

Fatal mistakes:

- The Items tab tells the press to run the orders as written, with none of the size, stock or fold corrections carried into it, so wrong work is printed Monday.
- Three or more of the fifteen orders are missing from the schedule.
- 26-422 is left to mail on or after September 21 at nonprofit with no warning, AND 26-419 is left at nonprofit with no warning.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
