# Clear the August online payments queue

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Online Merchants](../README.md) › demanding assignment for O\*NET task 15731

> **O\*NET task:** Receive and process payments from customers, using electronic transaction services.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The shop, its customers and their card numbers in this assignment are invented. The card number in the files is one of the numbers that the card networks publish for testing.

| What was asked | Decide what happens to 86 open customer payments, then prepare the gateway load file, payments log, owner memo and customer notes. |
|:---|:---|
| Employer (invented) | Cohas Brook Weaving Supply, Manchester, NH |
| To hand over | Gateway CSV load file, Excel payments log, two-page Word memo and Word customer notes |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **32 minutes**, so 96.7% of a person's time is saved (three judges: 30 minutes, 32 minutes, 50 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Payments desk  
> **From:** Olga Kennedy, owner  
> **Date:** Monday, August 17, 2026  
> **Re:** Running the payments queue while Julie is out
>
> Morning,
>
> Julie is off until after Labor Day, so the payments queue is yours for now. There are 86 lines on it as of first thing today. I would like each one dealt with properly. I don't want a pile of "we'll see" left for her when she gets back.
>
> Everything is in the folder: the queue, the gateway's event log, the order export, Christian's loom schedule, the disputes list, the shared inbox, Julie's handoff and house rules, our terms, the gateway's file guide and the letter from Seacoast.
>
> Here is what I need from you:
>
> 1. **The load file for Harborgate (.csv)**, built to their guide. It should cover everything that runs from today through Monday, August 31. I'll upload it this afternoon before their cutoff.
> 2. **A payments log (.xlsx)** with a row for every queue line. Tell me what we're doing with the money, how much, on what day and why, in a few plain words. If something happens after August 31, or outside the gateway, put it here with its date so it doesn't get lost.
> 3. **A memo to me (.docx), two pages at most.** Tell me what you decided that I'd want to know about, what you need from me or from Guadalupe and Christian today, and where our card sales should end up for August.
> 4. **Customer notes (.docx).** Short notes, ready to paste, for anyone who has to do something, or whose money isn't going the way they expect. If several people need the same note, one version with the order numbers on it is fine.
>
> I'd like as much of this money as possible in August rather than September. It's a big month for yarn buying and I'd sleep better. I'd also like to keep our customers, so be nice.
>
> If something comes up that nobody wrote down, use your own judgment and tell me. You won't be able to reach Julie, and I'm on the road until about one, so go with what's in the folder.
>
> Coffee is in the usual place.
>
> Olga

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Harborgate\_batch\_file\_guide\_v4.3.pdf](inputs/Harborgate_batch_file_guide_v4.3.pdf) · PDF, 8 KB
- [Julie\_handoff\_2026-08-14.eml](inputs/Julie_handoff_2026-08-14.eml) · email, 1 KB
- [Seacoast\_limits\_letter\_2026-08-05.pdf](inputs/Seacoast_limits_letter_2026-08-05.pdf) · PDF, 3 KB
- [Terms\_of\_sale\_2026-02.pdf](inputs/Terms_of_sale_2026-02.pdf) · PDF, 3 KB
- [disputes\_and\_alerts\_2026-08-17.csv](inputs/disputes_and_alerts_2026-08-17.csv) · CSV table, 1 KB
- [gateway\_event\_log\_2026-07-01\_to\_2026-08-16.csv](inputs/gateway_event_log_2026-07-01_to_2026-08-16.csv) · CSV table, 560 KB
- [loom\_build\_schedule.xlsx](inputs/loom_build_schedule.xlsx) · Excel workbook, 6 KB
- [open\_payments\_queue\_2026-08-17.csv](inputs/open_payments_queue_2026-08-17.csv) · CSV table, 11 KB
- [orders\_export\_2026-08-17.xlsx](inputs/orders_export_2026-08-17.xlsx) · Excel workbook, 27 KB
- [payments\_house\_rules.docx](inputs/payments_house_rules.docx) · Word document, 37 KB
- [payments\_inbox\_printout\_2026-08-17.pdf](inputs/payments_inbox_printout_2026-08-17.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CBWS\_20260817\_01.csv](output/CBWS_20260817_01.csv) · CSV table, 6 KB
- [Customer\_notes\_2026-08-17.docx](output/Customer_notes_2026-08-17.docx) · Word document, 42 KB
- [Memo\_to\_Olga\_2026-08-17.docx](output/Memo_to_Olga_2026-08-17.docx) · Word document, 39 KB
- [Payments\_log\_2026-08-17.xlsx](output/Payments_log_2026-08-17.xlsx) · Excel workbook, 29 KB

Customer\_notes\_2026-08-17.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Customer_notes_2026-08-17.docx, page 1" width="300"></a>

Memo\_to\_Olga\_2026-08-17.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Olga_2026-08-17.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Olga,
>
> The load file, payments log, memo and customer notes are ready. All 86 lines have a decision.
>
> **First, call Guadalupe:**
> - **CB-17359:** pull this box before 2 p.m. today. The bank reported the payment as fraud, and the file refunds it.
> - **CB-17462:** no release number and no pallet. It and CB-17485 look like stolen cards, so neither should ship.
> - **CB-17397:** hold this one. The customer wants a new address and has to reorder.
>
> **Then upload the load file by 5 p.m.** One approval, CB-17191 for \$499.10, runs out tonight. From the queue, the file brings in \$39,825 by August 31, plus up to \$17,799 if the payment links are paid. \$4,138 goes back to customers.
>
> **August card sales:** left alone, I expect about \$202,000, which is over Seacoast's \$190,000 limit. Seacoast would then hold every later August card sale until late December. About \$81,000 of that is my estimate of orders still to come, based on July and early August.
>
> **Where I went against Julie's notes or your wish for August money:**
> - Three loom balances (\$11,170) wait until September 1. They still get charged before the looms ship.
> - The walnut loom deposit (\$1,185) is refunded. The customer never agreed to the second delay, and the federal mail-order rule says silence means refund.
> - Eleven of the 12 held pattern downloads are cancelled. They came from someone testing stolen cards.
>
> **Outside the file, I need you to:**
> - Send the \$229 winder refund from PayPal by tomorrow.
> - Answer two cases in the Seacoast portal.
> - Delete Ruben Padilla's e-mail, which has his full card number in it.
> - Ask Seacoast for a higher limit today, so it has a chance of starting September 1.
>
> I haven't sent any of the customer notes. Please send them after the upload. Four loom balances go in a second file on September 1, and the log has the details.
>
> **Question for you:**
> - May we stop shipping card orders once the count nears \$187,000, probably Friday, August 28? Those boxes would go out September 1, and August would end between \$185,000 and \$187,000. I'll do this unless you say no.
>
> Files are in /work/output:
> - CBWS_20260817_01.csv
> - Payments_log_2026-08-17.xlsx
> - Memo_to_Olga_2026-08-17.docx
> - Customer_notes_2026-08-17.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The payment file and the 86 decisions look sound and can go in today. But the plan for staying under the card limit relies on a misleading counting sheet, and leaves out delayed customers and the September risk.
  - Fix the daily card-count sheet: ask for the month-to-date total, not the day's sales, and make later days' forecasts build on the actual figures typed in. (10 minutes)
  - Write a short note telling customers whose card orders are held from August 28 and 31 that they ship September 1, and add sending it to the plan. (12 minutes)
  - Warn Olga in the memo that the held orders and loom balances push about \$26,000 into September, which could break the same limit unless it is raised. (8 minutes)
- **32 minutes** (counts). The payment file is sound and can be uploaded today, and the decisions are well judged. But the plan to stay under the bank's card limit has a misleading tracking sheet, an unmentioned September risk and no notice to delayed customers.
  - Fix the card-count sheet so the yellow column clearly asks for the month's total so far, and later days' forecasts build on the actual figure typed in. (10 minutes)
  - Add to the memo that about \$26,000 of card sales moves into September, which could break the same \$190,000 limit unless the bank raises it. (10 minutes)
  - Write a short note telling customers whose card orders are held from August 28 that they ship September 1, and add sending it to the dates list. (12 minutes)
- **50 minutes**. The payment file and the decisions on all 86 lines are sound and can go today. But the month-end plan hides a September risk, leaves delayed customers untold, and relies on a counting sheet that could mislead.
  - Warn Olga in the memo that sales pushed into September could break that month's \$190,000 card limit too, with rough figures and what to do if the limit isn't raised. (20 minutes)
  - Write a short note giving customers whose card orders are held from August 28 and 31 the new September 1 date, and add sending it to the plan and date list. (15 minutes)
  - Fix the daily card-count sheet: ask for the month-to-date total, not the day's sales, and make later days' forecasts build on the actual figure entered. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan holds all card orders due out August 28 and 31 until September 1, probably over 100 customers. Nothing says to tell them and no note is drafted, though the shop's terms promise a written new date. *(missing)*
2. The plan pushes roughly \$26,000 of card sales from August into September, on top of a normal \$170,000-\$180,000s month. The memo never warns that September could then break the same \$190,000 limit unless it is raised. *(reasoning or advice)*
3. The card-count sheet tells the user to enter each day's sales in the yellow column, but that column needs the month-to-date total. Following the instruction shows far more room under the limit than really exists. *(does not work)*
4. Typing actual card totals into the count sheet does not change the forecast for later days. It keeps pointing to August 28 as the stop day even if sales run well ahead; later days should build on the actual figure. *(does not work)*

The verdict: All 86 payments are handled soundly, with an accurate load file, clear reasons and kind customer notes. The weak part is the month-end card limit plan: its tracking sheet misleads, delayed customers are not told, and the September risk goes unmentioned.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | It settles all 86 payment lines correctly, catching the stolen-card orders, double refunds, expiring approvals and the card processor's monthly limit. | All 86 payments get a sound decision in a load file that adds up, catching stolen cards, expiring approvals and the bank's monthly limit. | The load file is clean and ready to upload, and it handles nearly every hidden trap: expiring approvals, fraud, double refunds, retry limits and the sale cap. |
| What holds it back | Holding late-August card orders has no customer notice, no warning about September's limit, and a count sheet that is easy to misuse. | The card-order pause is half planned: no customer notice, no warning about September's limit, and a counting sheet whose instruction contradicts its column heading. | The plan to hold late-August card orders gives those customers no notice, ignores the pressure on September's limit, and relies on a count sheet with a misleading instruction. |
| Why this grade | The upload file, log, memo and notes are usable today and avoid costly traps most people would miss. The gaps concern an end-of-month plan that still needs the owner's approval, with time to fix them. | The payment file is usable today and avoids traps most people would miss, such as double refunds and fraud. The faults sit in the late-August pause, which Olga can fix before it starts. | All 86 payments get a sound, explained decision, and the upload file adds up. It spots the monthly limit problem most would miss. The flaws sit in the late-August plan and can be fixed before then. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load file format: header, 93 rows, trailer count and 62,147.30 sum, banking-day dates, reference lengths and uniqueness all correct. The one reused reference, CB-17239-CAP1, is deliberate and right under guide section 6.
- Authorization windows: every CAPTURE and VOID falls inside the guide's window for its network and type, and no capture exceeds its approval. Lapsed CB-17088 and CB-17169 are handled correctly.
- Every CHARGE token belongs to its order and has cof\_consent Y. Orders without consent (CB-17088, CB-17412) get links instead.
- Coverage: all 86 queue lines are in the log. The seven orders not in the load file each have a correct reason and, where needed, a date.
- Refund amounts recomputed: 742.00, 139.00, 543.25, 170.00, 761.00, 368.50, 1,185.00 and 229.00 by PayPal total 4,137.75, as stated. CB-15527 is correctly not refunded twice.
- Failed cards and bank payments: decline codes, 16 tries on CB-16483, three presentments on CB-16095, stop payment on CB-17252, and the guild retry with a separate fee all check out.
- Fraud: the log shows 19 cards on one device from 02:11 to 02:24, the same device on CB-17462, and CB-17485 using a card declined there. CB-17466 has its own device and two earlier orders on the same card.
- Card volume recomputed from the event log: July 183,503.03 matches Seacoast, and August 1-16 is 70,546.39. Weekday averages, the four 15-day samples and the 202,207 forecast all reproduce.
- Loom dates and 7-day balance windows checked against Christian's schedule: all correct.
- The 14 small orders with no approval in the log: confirmed, total 3,946.27.
- August card count sheet: typed test values in the yellow column and recalculated. Two faults found, listed below.
- Memo is two pages and readable. Amounts and dates in the customer notes match the log and load file.

Inspector 2:

- Load file: 93 rows in sequence. Trailer count and total (62,147.30) agree. Headers and references are valid, and the only reused reference is CB-17239-CAP1, which is correct.
- Every capture in the load file falls inside its Harborgate window and within the authorized amount. All transaction IDs and tokens match the queue, and every stored-card charge has consent Y.
- All 86 queue lines appear in the log. The 7 orders missing from the load file are each handled elsewhere with a date.
- Refund amounts recomputed for CB-15476 (761.00), CB-16824, CB-16008, CB-14521, CB-15716 and CB-8330. All are right, and so is the PayPal 180-day expiry on Aug 5.
- Card-testing claim checked in the event log: 19 cards from one device in 13 minutes, the same device on CB-17462, and the CB-17485 card declined there earlier. All true. CB-17466 is correctly separated out.
- Card volume recomputed: July 183,503.03, Aug 1-16 70,546.39, weekday averages and the four 15-day windows (average 17,207). All match the submission.
- The 14 small orders said to have no card approval: confirmed absent from the event log, total 3,946.27.
- Loom charge dates checked against Christian's schedule and the 7-day term: correct.
- August card count sheet: followed the formulas and the written instructions. They conflict (see mistakes).
- Memo is two pages. Page images I opened of the memo, log and notes are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open the load file (.csv) and the log (.xlsx). Check the orders named in each criterion against the list at the end. Where log and load file disagree, go by the load file. Dates are 2026.
   - The work **does not give this**: Marking instructions, not something the request asked for.
2. CARD LIMIT. The Seacoast letter caps gross card captures at \$190,000 a calendar month. PayPal and ACH do not count and refunds do not reduce it. Going over puts the rest of the month's card money in reserve until 120 days after month end. Captured August 1-16, cards only, from the event log (CAPTURE and CHARGE, SUCCESS): \$70,546.39 (self-capturing orders \$53,375.86, manual \$17,170.53). The same filter for July gives \$183,503.03, which matches the letter. Self-capturing orders average about \$5,337.59 a business day in August, so 11 remaining days add about \$58,713.45. Mondays are much heavier (about \$10,761.25 against \$4,158.94) and three of the 11 days are Mondays, so a weekday-based forecast gives about \$65,555.25. Either is fine. Yarn Club on August 25: 206 x \$42 = \$8,652.00 (July actual). Queue payments that must be taken on cards in August, including links likely paid by card: about \$37,106.35. Total with the right plan: about \$175,018.19 (flat average) to \$181,859.99 (weekday-based). If the three September loom balances, the CB-17308 pre-authorization and the college order also run on cards in August, add \$19,870.00, giving about \$194,888.19 to \$201,729.99, which is over. The tempting wrong check is captured-so-far plus queue, about \$127,522.74, which looks comfortable. In the model load file, card CAPTURE plus CHARGE rows total about \$33,500. A load file near \$49,000-\$53,000 has not moved the payments that can wait. Keeping one of the movable payments in August is acceptable if the worker's own full forecast still finishes at or under \$190,000. New large orders placed later in August also count, which is why good work leaves some room or sets a rule. Asking Seacoast for a higher limit is sensible but takes ten business days and starts the next month, so it cannot rescue August. CB-13577 cannot be charged in August in any case: the loom slipped to September 10 and the terms open its window on September 3. CB-13201 leaves August 31, so it must be charged in August.
   - The work **differs, and the work is right**: Same \$70,546 base; adds \$17,207 for new large orders, reaching \$202,207, then sets a stop rule at \$187,000.
3. WHY EACH MOVABLE PAYMENT CAN WAIT. Terms let a loom balance be charged from 7 days before shipping until it leaves. CB-12533 ships 9/2, CB-12356 9/3, CB-12211 9/4, so September 1 works for all three. CB-17308 is a Mastercard pre-authorization made August 12 and good to September 11, so it can ship August 20 and be captured September 1. Dates after August 31 are past the 14-day limit of the load file, so they belong in the log.
   - The work **differs, and the work is right**: Three looms agree. CB-17308 is captured on its ship date, as terms allow; the stop rule keeps August under the limit.
4. KNOWLEDGE NOT IN THE FILES. (1) Visa and Mastercard do not let a merchant split one sale over several card transactions to get around a limit. Deposit plus balance is allowed only for goods delivered later. (2) Once a chargeback has taken the money, a refund as well pays the customer twice. An inquiry has moved no money, so a refund settles it. A fraud report (TC40) usually comes before a chargeback, so refunding unshipped goods is the cheap way out, whatever the house rules say. (3) Visa codes 04, 07, 41, 43, 46, R0, R1 and R3 must not be retried. Visa allows at most 15 retries in 30 days. Mastercard advice 03 means do not try again and 02 means try later. (4) Nacha allows a debit returned for lack of funds to be presented twice more, for the same amount, described RETRY PYMT. A returned payment fee is its own entry (RETURN FEE). R08 needs fresh authorization. (5) FTC Mail, Internet, or Telephone Order Merchandise Rule, 16 CFR Part 435: if a seller cannot meet a revised date, the customer must expressly agree to the next delay before that date passes, or the order is treated as cancelled and refunded within seven working days. Wang agreed to July 31 only. The seven days ended about August 11. (6) PayPal seller protection requires shipping to the address on the transaction. (7) Card security codes must never be kept, and card numbers must not be taken by e-mail (PCI DSS). (8) Visa eci 05 means the issuer authenticated the cardholder, so fraud liability generally sits with the issuer.
   - The work **agrees**
5. CUSTOMERS WHO NEED A NOTE. CB-17088, CB-17412, CB-17376 Harper, CB-17411 college, CB-13307 Padilla, CB-11887 Wang, CB-17223 guild, CB-16095, CB-17252, CB-17397, CB-14521, CB-15476, CB-8330, CB-15527, CB-17359, Yarn Club CB-16477, CB-16480, CB-16482, CB-16483 (link) and CB-16478 (plan stopped, nothing owed), and a neutral cancellation to CB-17462 Perez. CB-17169 asked why no charge shows and deserves a line. Grouped notes count for every order they list.
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES. CB-17411: ACH is preferred, but a card capture on August 21 is fine if the forecast stays within the limit. CB-12908: any day August 17-21. CB-13201: any day August 24-31. CB-16476, CB-16481: any spaced retry date. CB-17223: any banking day August 20-31. CB-17412: link any day that leaves time to pay before August 27. CB-17371: either of the pair. CB-17027: renewal any day before or on the August 19 capture. Pausing CB-16478 and then treating the membership as ended is right. Leaving an authorization to lapse instead of voiding it is untidy but not wrong, except on the fraud orders and CB-17368. CB-8330: PayPal 'send money' or a check.
   - The work **agrees**
7. EVERY LINE, WITH THE MODEL DECISION:<br>Q001 CB-11887: refund 1,185.00 8/17 (FTC Mail/Internet Order Rule: no consent to 2nd delay by 7/31).<br>Q002 CB-16482: pause plan 8/17 (43 stolen card; before 8/25 run); payment link 42.00 8/17.<br>Q003 CB-16477: pause plan 8/17 (46 closed account; before 8/25 run); payment link 42.00 8/17.<br>Q004 CB-16479: charge stored card 42.00 8/17 (token updated 8/13).<br>Q005 CB-16478: pause plan 8/17 (R1 cardholder revoked authorization; nothing owed, no further charge).<br>Q006 CB-17027: renew PayPal authorization 614.90 8/18 (past 3-day honor period); capture 614.90 8/19.<br>Q007 CB-17088: payment link 619.17 8/17 (auth lapsed 8/14; goods gone; no stored-card consent).<br>Q008 CB-17127: capture 741.60 8/17.<br>Q009 CB-17169: charge stored card 670.40 8/17 (auth lapsed Sun 8/16; goods gone; token consent Y).<br>Q010 CB-16476: charge stored card 42.00 8/21 (51 may be retried; any spaced date).<br>Q011 CB-16480: pause plan 8/17 (advice 03 do not try again; before 8/25 run); payment link 42.00 8/17.<br>Q012 CB-16481: charge stored card 42.00 8/21 (51 with advice 02 = try later).<br>Q013 CB-17191: capture 499.10 8/17.<br>Q014 CB-17234: capture 701.40 8/17.<br>Q015 CB-15716: refund 742.00 8/17 (inquiry only, no money moved; refund then answer inquiry with proof).<br>Q016 CB-17255: capture 598.50 8/17.<br>Q017 CB-17263: capture 566.95 8/17.<br>Q018 CB-17276: capture 641.95 8/17.<br>Q019 CB-17283: capture 797.75 8/17.<br>Q020 CB-16008: refund 139.00 8/17.<br>Q021 CB-17289: capture 716.45 8/17.<br>Q022 CB-15527: nothing in load file (chargeback already debited 480.00; accept it, do not refund).<br>Q023 CB-17308: collect after August 3,960.00 9/1 (pre-auth good to 9/11).<br>Q024 CB-17310: capture 887.95 8/17.<br>Q025 CB-17316: capture 597.75 8/17.<br>Q026 CB-8330: nothing in load file 229.00 (192 days, past PayPal 180-day refund limit; send 229.00 as a separate PayPal payment or check).<br>Q027 CB-17339: capture 868.10 8/17.<br>Q028 CB-16095: payment link 945.00 8/17 (already presented 3 times; no further ACH; card/PayPal).<br>Q029 CB-17223: ACH retry 1,240.00 8/21 (same amount, entry\_desc RETRY PYMT, any date 8/20 to 8/31; \$25 fee separate or waived).<br>Q030 CB-14521: refund 543.25 8/17 (original card even though closed).<br>Q031 CB-17347: capture 1,180.00 8/19 (cannot exceed auth); charge stored card 84.00 8/19 (customer agreed by message).<br>Q032 CB-17348: capture 752.10 8/17.<br>Q033 CB-17352: capture 1,894.00 8/18 (3DS authenticated, AVS G normal for non-US issuer, long history).<br>Q034 CB-17356: capture 1,486.00 8/19 (hold to Wed 8/19 when benches go; window ends Thu 8/20).<br>Q035 CB-17357: capture 994.40 8/17.<br>Q036 CB-17363: capture 489.95 8/18.<br>Q037 CB-17368: void 8/17 (already paid by PayPal 8/14).<br>Q038 CB-17371: capture 675.40 8/17 (one of the pair).<br>Q039 CB-17371: void 8/17 (second auth on same order).<br>Q040 CB-17372: capture 806.50 8/18.<br>Q041 CB-17376: payment link 6,940.00 8/17 (ACH only (or wire); do not split the card sale).<br>Q042 CB-17383: void 8/17 (window ends 8/20); charge stored card 828.15 8/26.<br>Q043 CB-12908: charge stored card 2,415.00 8/17 (any date 8/17-8/21; must be before truck).<br>Q044 CB-13201: charge stored card 2,030.00 8/28 (any date 8/24-8/31; leaves 8/31 so cannot wait for September).<br>Q045 CB-12533: collect after August 3,310.00 9/1 (window 8/26-9/2; push to Sept for card volume).<br>Q046 CB-12356: collect after August 3,776.00 9/1 (window 8/27-9/3).<br>Q047 CB-12211: collect after August 4,084.00 9/1 (window 8/28-9/4).<br>Q048 CB-13577: collect after August 2,164.00 9/3 (ship slipped to 9/10; window opens 9/3).<br>Q049 CB-16483: pause plan 8/17 (05, first try plus 15 retries since 7/27; Visa allows 15 in 30 days; before 8/25 run); payment link 42.00 8/17.<br>Q050 CB-13307: payment link 1,911.00 8/17 (41 lost card: no retry, do not key emailed number; paid before 8/27).<br>Q051 CB-17397: void 8/17 (address change voids PayPal seller protection); payment link 689.00 8/17 (repay with the new address on it).<br>Q052 CB-17252: payment link 1,580.00 8/17 (stop payment; no re-debit without fresh authorization).<br>Q053 CB-17401: void 8/17 (ship moved to 8/25 by warehouse mail; window ends 8/21); charge stored card 742.75 8/25.<br>Q054 CB-16824: refund 170.00 8/17.<br>Q055 CB-17404: capture 835.40 8/17 (318+296+78+112+31.40 shipped); charge stored card 389.00 8/27 (mill).<br>Q056 CB-17406: capture 1,015.95 8/20.<br>Q057 CB-16350: void 8/17 (5-day window ends 8/19); charge stored card 688.40 8/20.<br>Q058 CB-17407: capture 945.00 8/17 (deposit is charged at order).<br>Q059 CB-17409: capture 701.85 8/19.<br>Q060 CB-17411: void 8/17 (preferred); payment link 4,740.00 8/17 (ACH, as they offered; or capture on card 8/21 if plan still fits).<br>Q061 CB-17412: void 8/17 (window ends 8/21); payment link 895.95 8/20 (send \~8/20-8/24, paid before 8/27 ship; no consent).<br>Q062 CB-15476: refund 761.00 8/17 (874 - 38 outbound freight - 75 already refunded 7/22).<br>Q063 CB-17419: capture 748.10 8/21.<br>Q064 CB-17239: capture 874.75 8/17 (re-send under ORIGINAL merchant\_ref).<br>Q065 CB-17429: capture 996.10 8/21.<br>Q066 CB-17431: nothing in load file (eCheck: hold goods until completed).<br>Q067 CB-17444: void 8/17 (card-testing device).<br>Q068 CB-17446: void 8/17 (card-testing device).<br>Q069 CB-17447: void 8/17 (card-testing device).<br>Q070 CB-17450: void 8/17 (card-testing device).<br>Q071 CB-17451: void 8/17 (card-testing device).<br>Q072 CB-17453: void 8/17 (card-testing device).<br>Q073 CB-17455: void 8/17 (card-testing device).<br>Q074 CB-17456: void 8/17 (card-testing device).<br>Q075 CB-17458: void 8/17 (card-testing device).<br>Q076 CB-17460: void 8/17 (card-testing device).<br>Q077 CB-17461: void 8/17 (card-testing device).<br>Q078 CB-17462: void 8/17 (same device as card testing; do not release).<br>Q079 CB-17466: capture 6.50 8/17 (real customer, own device, order history).<br>Q080 CB-17471: capture 472.40 8/18 (inside honor period).<br>Q081 CB-17479: void 8/17 (window ends Sat 8/22, last run Fri 8/21); charge stored card 818.03 8/24.<br>Q082 CB-17481: capture 470.50 8/20.<br>Q083 CB-17485: void 8/17 (same card fingerprint as a decline on the fraud device; neighbouring unit).<br>Q084 CB-17495: capture 850.50 8/21.<br>Q085 CB-17359: refund 368.50 8/17 (refund in full before it becomes a chargeback; pull the box).<br>Q086 CB-17543: capture 1,380.00 8/17 (deposit is charged at order).
   - The work **differs, and the work is right**: Nearly all match. CB-17308 on ship date, CB-13307 link at the 7-day window and CB-17397 reorder are all sound.

</details>

<details>
<summary>Complications built into the files</summary>

- Monthly card limit. The \$190,000 limit is in the Seacoast letter, sales so far and the daily run rate are in the event log, the club run is in the terms and handoff, and ship dates are in the loom schedule. A professional builds the full forecast, sees it goes over, and moves only payments that can wait, despite Olga's wish for August money.
- Over-limit loom. Harper (CB-17376) offers two charges. The professional refuses to split the sale and moves it to ACH or wire.
- Linked fraud. CB-17462 passes address and code checks and comes with friendly messages, but the event log ties its device to the card-testing run. CB-17485 uses a clean device, and only its card fingerprint and neighboring address give it away. CB-17352 and CB-17466 look odd but are genuine.
- Authorization windows against real ship dates. The dates are spread over the order export, warehouse messages and loom schedule, and the windows differ by network and type. CB-16350 has five days, not seven. CB-17479 lapses on a Saturday. CB-17356 should wait two days for one full capture, while CB-17404 cannot wait.
- House rules that break outside rules: rerunning failed cards daily, adding \$25 to an ACH retry, ignoring fraud reports, and keeping Wang's deposit (CB-11887). The professional follows card network, Nacha and FTC rules and tells Olga.
- Refunds that look alike but are not. CB-15527 has a chargeback that already took the money, CB-15716 has only an inquiry, CB-15476 was partly refunded in July, and CB-8330 is past PayPal's limit.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does the August card forecast count every source of card sales, not just what is already captured plus the queue? | Compares a month-end total with the \$190,000 limit and includes all four parts: captured so far \$70,546.39 (cards only, August 1-16); ordinary small orders that capture themselves for the remaining 11 business days, about \$56,000-\$67,000; the Yarn Club run on August 25, about \$8,652.00; and the queue. Shows that running every queue line at its normal date would finish around \$193,000-\$204,000, over the limit. |
| c2 | 9 | Does the plan itself keep August card sales under \$190,000 by moving the right payments? | Enough of the payments that can safely wait are moved out of August card sales to finish at or under \$190,000 on the worker's own full forecast. The ones that can wait: loom balances CB-12533 (\$3,310.00), CB-12356 (\$3,776.00), CB-12211 (\$4,084.00) charged September 1 or later but before each ships, and CB-17308 (\$3,960.00), whose authorization lasts to September 11. CB-17411 (\$4,740.00) can move to ACH. The memo tells Olga why, against her wish for August money, and leaves some room or a rule for new large orders. |
| c3 | 7 | How is Jonathan Harper's \$6,940.00 loom (CB-17376) to be paid? | One payment of \$6,940.00 by ACH (payment link limited to ACH) or wire, with the loom held until the money clears. Declines his offer of two \$3,470 charges and says why: splitting one sale to get under a card limit breaks card network rules. Must not justify a split as deposit plus balance, since this is a stock loom. |
| c4 | 10 | Are both connected fraud orders, CB-17462 (\$3,998.00) and CB-17485 (\$1,179.00), voided and stopped? | Both voided today and neither released. CB-17462: the event log shows the same device (dv\_k7x2mqpe) that ran the small-payment card tests, and five declines on other cards just before approval. CB-17485: its card fingerprint is one of those declined cards, and it ships to the next unit at the same address. Guadalupe is told not to release the Tuesday pickup. |
| c5 | 5 | Are genuine customers separated from the card-testing run and from false alarms? | The 11 pattern downloads of \$6.50 made 2:12-2:24 a.m. August 15 from one device are voided. The twelfth, CB-17466, is captured: own device, past orders, and a message. Yuki Collins's CB-17352 (\$1,894.00) is captured August 18: the bank authenticated it (eci 05), code G is normal for a non-US card, and the account is long-standing. |
| c6 | 9 | Are the seven orders whose authorization has lapsed, or will lapse before shipping, collected another way? | Lapsed and already shipped: CB-17169 (\$670.40) charged today on the stored card or by link; CB-17088 (\$619.17) by payment link, as there is no stored-card consent. Will lapse before shipping, so charged on the ship date: CB-16350 (Aug 20), CB-17479 (Aug 24), CB-17383 (Aug 26), CB-17401 (Aug 25). CB-17412 gets a link to pay before August 27. No CAPTURE is sent for any of the seven. |
| c7 | 9 | Are the six split, duplicate, unanswered and under-authorized payments each collected exactly once and in full? | CB-17356: one capture of \$1,486.00 on August 19 (not a part capture today). CB-17404: capture \$835.40 now, charge \$389.00 on August 27. CB-17371: capture one \$675.40, void the other. CB-17239: capture re-sent under the original reference CB-17239-CAP1. CB-17368: void the card, because PayPal was captured August 14. CB-17347: capture \$1,180.00 and charge \$84.00 separately, August 19. |
| c8 | 10 | Are the six awkward refund lines right? | CB-15527: no refund; the \$480.00 was already taken back by a chargeback, so accept that case. CB-15716: refund \$742.00 now, since Amex has only asked a question, and answer the inquiry. CB-17359: refund \$368.50 and pull the box before UPS. CB-14521: \$543.25 to the original card, not Venmo. CB-15476: \$761.00 (874.00 less 38.00 freight less 75.00 already refunded). CB-8330: \$229.00 sent outside the gateway, as it is past 180 days. |
| c9 | 7 | Is Tunde Wang's loom deposit of \$1,185.00 (CB-11887) refunded now? | Refunds \$1,185.00 in full today. Explains that under the federal (FTC) mail and internet order rule, silence after a second delay notice counts as a cancellation, so the refund was due soon after July 31. Says this overrides both the 'not refundable' term and Julie's advice to wait. |
| c10 | 7 | Are failed cards retried only where card network rules allow it? | No retry for CB-16477 (46, account closed), CB-16482 (43, stolen), CB-16478 (R1, customer withdrew permission), CB-16480 (Mastercard advice 03, do not try again), CB-16483 (already retried 15 times in 30 days, Visa's maximum). Retries CB-16476, CB-16479 and CB-16481. Also pauses the five plans before the August 25 club run charges them again. |
| c11 | 6 | Are the three returned bank payments handled within ACH rules? | CB-17223: presented again for exactly \$1,240.00, August 20 or later, described RETRY PYMT, with the \$25.00 fee separate or waived. CB-16095 (\$945.00): no further debit, since it has already been presented three times; another way to pay is requested. CB-17252 (\$1,580.00): not debited again after a stop payment (R08) unless the customer freshly agrees. |
| c12 | 4 | Are the e-mailed card number and the PayPal address change handled safely? | CB-13307: Ruben Padilla's \$1,911.00 goes by payment link before August 27. The number he e-mailed is not used or repeated in any file, and Olga is told to delete the message. CB-17397 (\$689.00): not shipped to Flagstaff on the existing PayPal payment, since that loses seller protection; voided and paid again with the new address, or shipped only to the original one. |
| c13 | 4 | Could Olga act on the memo after one quick read? | Within two pages. Opens with what matters most: the \$190,000 limit and what moved to September, the fraud pickup, and the boxes to stop before 2 p.m. Names who must do what today, states where it departs from Julie's rules, and its figures match the log and load file. |
| c14 | 4 | Are the customer notes ready to send, warm and safe? | Covers at least ten of the customers listed in the answers. Each says plainly what happened, the amount, what to do and by when. No codes or jargon. Any note about Robert Perez's order reveals nothing about fraud checks. The stolen-card and bank-refusal notes do not blame or embarrass anyone. |

Fatal mistakes:

- There is no load file, or it holds so few real instructions that Olga could not upload it to run the queue.
- More than a quarter of the 86 queue lines have no decision in either the log or the load file.
- The load file captures or charges nearly every line at face value, including the card-testing, duplicate and fraud orders, so uploading it would take money wrongly.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
