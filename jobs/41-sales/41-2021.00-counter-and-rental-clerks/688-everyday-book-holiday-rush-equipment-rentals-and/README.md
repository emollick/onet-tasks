# Book holiday-rush equipment rentals and update board

[All jobs](../../../README.md) › [Sales](../../README.md) › [Counter and Rental Clerks](../README.md) › everyday assignment for O\*NET task 688

> **O\*NET task:** Reserve items for requested times and keep records of items rented.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a medical equipment store's rental book current, reserve specific units for 30 waiting requests, and produce the five-week wall board and a customer call list. |
|:---|:---|
| Employer (invented) | Thornapple Home Medical (Thornapple Health), Grand Rapids, MI |
| To hand over | Updated Excel rental book and one-page 11x17 PDF rental board |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **30 minutes**, so 92.9% of a person's time is saved (three judges: 27 minutes, 30 minutes, 30 minutes) |
| Judges from other companies say | Muse Ember: 10 minutes; GPT-6.1 Terra: 20 minutes |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Rental counter huddle, Fri 12/11/26, 4:15 pm. Notes typed by Gloria, sorry for the typos, I'm due at the budget call**
>
> There: me, Maxine, Minh, Dmitri, Scott. Brenda on the phone for the first ten minutes.
>
> - Every surgeon is cramming cases in before deductibles reset, and the holiday visitors want chairs the same two weeks. Brenda says no more equipment this year past the two knee walkers that just came in.
> - Dmitri: shop list is in your email.
> - Scott: window sign with the holiday hours.
> - The rental book hasn't been touched since last Saturday. That's on me, I had Maxine on Intake all week.
>
> **ACTION: Maxine, rental book and the new reservations, done before we open Monday 12/14**
>
> 1. Get the book current through tonight. This week's slips, plus Dmitri's list.
> 2. Book everything that's waiting: Soo-ah's surgery orders and Minh's phone and walk-in list. Each one gets an actual unit, dates and what they owe at pickup. Go by the rates and rules sheet. If someone already booked has to move to another unit, move them.
> 3. New board, Mon 12/14 to Sat 1/16, same look as the last one, as a new tab. Leave the old one in there.
> 4. Add a tab called Call List. Only the people who aren't getting exactly what they asked for, or who we need to chase, with the phone number and what to tell them. Minh starts dialing at 8:30 Monday and he won't have the book in front of him, so make it something he can read off. Plain confirmations he can do later, straight from Reservations.
>
> Send me back the rental book (.xlsx, same file, updated) and a PDF of the new board, one 11x17 page. I'm printing it for the wall on my way in.
>
> Thanks. Gloria
>
> *Gloria Hart, Store Manager, Thornapple Home Medical, Kalamazoo Ave*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [counter\_slips\_12-7\_to\_12-11.pdf](inputs/counter_slips_12-7_to_12-11.pdf) · PDF, 31 KB
- [ortho\_equipment\_orders\_12-11.xlsx](inputs/ortho_equipment_orders_12-11.xlsx) · Excel workbook, 7 KB
- [phone\_and\_walkin\_requests.docx](inputs/phone_and_walkin_requests.docx) · Word document, 38 KB
- [rental\_book.xlsx](inputs/rental_book.xlsx) · Excel workbook, 32 KB
- [rental\_rates\_and\_rules.pdf](inputs/rental_rates_and_rules.pdf) · PDF, 6 KB
- [shop\_note\_dmitri.eml](inputs/shop_note_dmitri.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [rental\_board\_12-14\_to\_1-16.pdf](output/rental_board_12-14_to_1-16.pdf) · PDF, 40 KB
- [rental\_book.xlsx](output/rental_book.xlsx) · Excel workbook, 42 KB

rental\_board\_12-14\_to\_1-16.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="rental_board_12-14_to_1-16.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Gloria, the rental book is current through tonight, and the new board is ready to print on one 11x17 page. Of the 30 requests waiting, 28 have a unit, dates and an amount due at pickup. The other two are on the Waitlist.
>
> **Needs you before 8:30 Monday**
> - **N.V. (broken foot, wants a knee walker Monday):** nothing is free until Mon 1/11. An 18 in wheelchair, the right size, opens Mon 12/28. The only chair open for the full dates is the 24 in, well past our one-size-up rule. Minh's script says he'll check with you, so please tell him yes or no.
> - **F.G. picks up Monday for Tuesday surgery.** It's a plain confirmation, so it isn't on the Call List, but Minh needs to make that call first thing. T.J. picks up Tuesday and also needs a call Monday.
>
> **Not getting exactly what they asked for (all on the Call List)**
> - **J.B.:** waitlisted, because all the transport chairs are booked over Christmas. Minh can offer a 16 in wheelchair for the same dates at the transport chair price.
> - **S.O. and B.C.:** wheelchairs with leg rests at the knee walker price. Soo-ah's sheet okays the swap for both.
> - **F.V. and R.F.:** wheelchairs one size bigger than they need, at the regular price.
> - **K.C., L.L., M.M. and R.F.:** a pickup or return date moved because we're closed that day.
>
> **Still out:** P.K. has KW-09, due 11/30. The late charge is \$98 if it comes back Monday. I marked it LATE across the whole board so nobody books it. If it turns up, S.O. is first in line.
>
> **Moved:** M.G. (R-578) went from KW-05 to KW-11, because KW-05 was extended to 1/9. No call needed.
>
> **No slack on these returns.** If one is late, the next person is stuck:
>
> | Unit | Due back | Goes out |
> |---|---|---|
> | TC-06 | 12/22 | 12/23 |
> | KH-01 | 12/29 | 12/30, surgery patient |
> | KW-12 | Sat 1/2 | Mon 1/4, surgery patient |
> | KW-06 | 1/5 | 1/6, surgery patient |
>
> **My assumptions**
> - I put MR in the "By" column for Soo-ah's orders, same as the earlier Ortho orders.
> - TC-04 is marked Retired in Fleet and is off the new board.
>
> Files are in output/:
> - rental_book.xlsx
> - rental_board_12-14_to_1-16.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The bookings, charges and dates I checked follow the store's rules, with no double bookings. The wall board fits one page and the call scripts are ready to read. They print small but are clear on screen.
- **Nothing** (counts). The week's slips, bookings, prices, board and call scripts match the store's rules and records. The call list prints small, but it reads fine on screen or on larger paper, so nothing needs fixing first.
- **Nothing**. The week's slips are posted, every waiting customer has a suitable unit, dates and correct price or a waitlist entry, and the wall board matches. Call scripts are accurate; they print small but read fine on screen.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Call List is squeezed to one page wide on letter paper, so the phone scripts print at under 7-point type. They read fine on screen, but a script meant to be read aloud should print larger. *(layout or craft)*

The verdict: The rental book is current, all 30 requests are correctly booked or waitlisted with the right units, dates and charges, and the wall board matches. The call scripts are accurate and ready to read; their only flaw is small type if printed.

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
| What it does best | Every booking gets a workable unit, closed-day-adjusted dates and the right charge, with no double-bookings across a very tight two weeks. | Every waiting request gets a workable unit, dates and correct charge, or a proper waitlist entry, with call scripts that include fallback answers. | Every order gets a correct unit, dates and price, and Minh gets word-for-word call scripts with fallback answers and dollar amounts. |
| What holds it back | The Call List prints in very small type, awkward for scripts meant to be read aloud over the phone. | The Call List prints very small on letter paper, which is awkward for scripts meant to be read aloud. | The Call List prints in very small type on letter paper, which is awkward for something meant to be read aloud. |
| Why this grade | The book, board and bookings can be used as they stand. The phone scripts give exact dates, prices and fallback answers. Most clerks would slip on at least one date, price or unit in a puzzle this tight. | Thirty tangled bookings were fitted into scarce equipment without double-booking, and priced by the store's rules. The wall board is ready to print and the phone scripts are ready to read. Most clerks would slip somewhere. | Dozens of linked bookings, prices, holiday closures and equipment swaps come out right, where most clerks would slip somewhere. The wall board is ready to print and the call scripts are ready to use; only the small print is a nuisance. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **27 minutes**. The bookings, prices and board I checked hold up. But the first call Monday wrongly tells a patient with a broken foot that no suitable chair is free, when one was given to a later caller.
  - Offer N.V. the 20-inch wheelchair (WC-2004) from 12/14 to 1/25 at the knee walker price; rewrite the first call script, reservation and board to match. (15 minutes)
  - Rework F.V., who called later and now holds that chair: find another option or waitlist, then correct the reservation, call script and board, and reprint the board PDF. (12 minutes)
- **30 minutes** (counts). The records, prices, board and nearly all call scripts hold up. But the first caller, who has a broken foot, would be wrongly told nothing suitable is free for two weeks, and that call goes out first Monday.
  - Offer N.V. the 20-inch wheelchair from Monday, find another answer for F.V., who was given it, then correct the bookings, call script, board and PDF. (30 minutes)
- **30 minutes**. Bookings, charges, log and board are sound. But the first person to call, who has a broken foot, would be told no suitable chair opens until December 28, when one was free and went to a later caller.
  - Give or offer N.V. the 20-inch wheelchair free from Monday, rework F.V.'s booking around it, and correct both call scripts, the reservations, the wall board and its PDF. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. N.V., first caller with a broken foot, is told no suitable chair opens until 12/28. A 20 in wheelchair, allowed by the rules, was free for all her dates but went to someone who called three days later. Gloria is never told. *(reasoning or advice)*

The verdict: The rental book, charges, wall board and call scripts are accurate, with no unit double-booked. The one real fault is that the first caller, who has a broken foot, is told to wait two weeks although a suitable wheelchair was free.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The book, pricing and one-page board are correct and consistent, and the call scripts can be read aloud with amounts, dates and fallback answers. | Books 28 of 30 requests to real units with correct prices, and gives Minh word-for-word call scripts with fallback answers. | The book, board and prices agree with the slips and rules, and Minh gets word-for-word call scripts with exact amounts and fallback answers. |
| What holds it back | N.V., who called first with a broken foot, is not offered the 20-inch wheelchair free for all her dates, and Gloria isn't told. | The first caller, with a broken foot, loses a usable 20-inch wheelchair to a later caller, and Gloria is not told. | The first caller, with a broken foot, is told no suitable chair opens until 12/28, though a later caller was given one that fit. |
| Why this grade | Nearly all 30 requests are booked and priced by the rules, with a wall-ready board and usable phone scripts. One injured customer gets a worse offer than she should, but that is fixable with one call. | The book, board and call scripts are ready to use, and the prices and dates I checked hold up. One customer with a broken foot was passed over for a suitable chair, and Gloria wasn't told that choice was made. | Nearly all 30 bookings, charges and updates are right, and the board and call scripts are ready to use. One injured customer was passed over for a chair, and the manager was told none was available. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reposted all 13 slips and Dmitri's list by hand: returns, extensions, new contracts, TC-04 retirement and KW-11/KW-12 all match the Fleet and Rental Log tabs.
- Recomputed rent, tax, deposit and due-at-pickup for every reservation in code. All correct, including the swap prices for S.O., B.C. and R.F.
- Recomputed pickup and due dates for all 15 surgery orders and the closed-day moves. All correct.
- Checked every unit for double bookings and the next-open-weekday turnaround. No conflicts, and the four tight returns in the message are the right four.
- Compared board colours cell by cell with the log and reservations. They match. The PDF is one 11x17 page and the old board tab is unchanged.
- Checked the Call List phone numbers, amounts, dates and fallback prices (\$98 late, \$120, \$137.54, \$100.44). All correct.
- Re-ran the wheelchair assignments in calling order. N.V. could have been offered a 20 in chair for the full dates.

Inspector 2:

- Posted all 13 slips and Dmitri's list independently: returns, extensions, new contracts 1581-1583, late fee, overdue KW-09, fleet statuses, new KW-11/KW-12 and retired TC-04 all match
- Re-priced the extensions (95.40, 90, 95) and every new reservation using the cheapest month/week/day mix, tax, deposit and swap rules: all correct
- Checked pickup and return dates for all 15 Ortho orders and 15 phone requests against surgery dates, closed days and early closings: all correct
- Checked fit (hip + 2, weight, height, ramp rise, scooter type) for every booking: all within the rules
- Ran an overlap and turnaround check on every unit: no double bookings, and KW-05 to KW-11 is a valid move
- Compared every day on the new board with the log and reservations: bars match, and the PDF is one 11x17 page
- Checked Call List phone numbers, amounts, dates and fallback prices: figures correct
- Checked who gets first claim on units against the 'order they called' rule: problem found with N.V. and WC-2004

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): 10 minutes**. The bookings and scripts are otherwise complete and usable, but at under 7-point type Minh could misread money and dates aloud; enlarging the print only, with no retyping, makes it safe to use.
  - Reset the Call List sheet to print on 11-by-17 landscape (or equivalent) so its phone scripts come out at readable size, then check a test print. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 20 minutes**. The bookings and board are usable, but the printed call scripts are too small for Minh to read comfortably while dialing.
  - Reformat the Call List so the scripts print at a readable size, and check that the full text appears on the printed pages. (20 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Book current through 12/11 from the 13 slips: 7 returns closed (KW-07, KW-08, RP-0602, KW-04, TC-01 with \$12.72 late charge, SC-01, WC-1802); 3 extensions (RP-1001 to 1/14, \$95.40; KW-05 to 1/9, \$90; WC-2003 to 12/28, \$95); 3 new contracts 26-1581 TC-06, 26-1582 KW-10, 26-1583 WC-1803. That leaves 17 contracts open, with 26-1525 (KW-09, P.K., due 11/30, no return slip) Overdue and not bookable.
   - The work **agrees**
2. Fleet: add KW-11 (SG5520418) and KW-12 (SG5520423); TC-04 Retired; Service: KW-07 until 12/18, WC-1805 until 12/21, SC-02 until 12/15; SC-03 blocked 1/4 to 1/8.
   - The work **agrees**
3. R-578 (M.G., 12/16 to 1/27) must move off KW-05, which is now extended to 1/9, to another standard knee walker free by 12/16 (KW-01 works). No other confirmed reservation has to move.
   - The work **agrees**
4. 30 requests become R-586 to R-615: 28 confirmed, 2 waitlisted. Unit numbers may vary among like units, but no unit may be double booked, and each must allow one open weekday of turnaround after a return. Pickup for surgery orders is the last open day before surgery (for example Mon 12/21 surgery = Sat 12/19; Mon 12/28 surgery = Sat 12/26).
   - The work **agrees**
5. Knee walkers run out for two surgery orders, OE-2249 (S.O., pickup 12/22) and OE-2251 (B.C., pickup 12/28). Both are marked Sub OK, so S.O. gets an 18 in and B.C. a 16 in wheelchair with elevating leg rests, at knee walker rent and deposit and no leg rest charge: \$210 and \$140 due at pickup. OE-2243 (325 lb) and OE-2253 (6 ft 6 in) need the two heavy-duty knee walkers, KH-02 and KH-01 (KH-01 is due 12/29, out again 12/30).
   - The work **agrees**
6. Size-ups because the right chair is out: request 10 (F.V., needs 18 in) gets a 20 in, \$165 due; request 12 (R.F., needs 20 in) gets a 22 in heavy-duty at the standard rate, \$117.40 due. Ramps: request 5 (15 in rise, pushed) = 8 ft; request 14 (5 in, self-propelled) = 6 ft.
   - The work **agrees**
7. Waitlist: request 1 (N.V., standard knee walker 12/14 to 1/25), first one opens Mon 1/11 when KW-05 is due back 1/9, sooner only if overdue KW-09 turns up; request 15 (J.B., transport chair 12/24 to 12/26), first one opens Tue 12/29, closest alternative is 16 in wheelchair WC-1601, free for those dates. Closed-day moves: L.L. return 1/1 to Sat 1/2, M.M. pickup 12/20 to Sat 12/19, R.F. return 12/27 to Mon 12/28. Call list is therefore P.K. (overdue), S.O., B.C., F.V., R.F., N.V., J.B., L.L., M.M.; K.C.'s return moving from 1/1 to 1/2 may also be mentioned.
   - The work **agrees**
8. Due at pickup over the 28 confirmed new reservations totals \$5,863.60, of which rent is \$3,560. Samples: OE-2241 \$210 (43 days = month + 2 weeks, \$160, plus \$50 deposit); OE-2252 \$390 (280 + 10 leg rests + 100); request 4 scooter \$549.80 (16 days = 2 weeks + 2 days, \$330, tax \$19.80, deposit \$200). Tax is zero on every line with an Rx.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
