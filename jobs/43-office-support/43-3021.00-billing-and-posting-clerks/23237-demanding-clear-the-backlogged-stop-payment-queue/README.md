# Clear the backlogged stop payment queue

[All jobs](../../../README.md) › [Office support](../../README.md) › [Billing and Posting Clerks](../README.md) › demanding assignment for O\*NET task 23237

> **O\*NET task:** Post stop-payment notices to prevent payment of protested checks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work 87 overdue stop payment requests at a credit union into a loadable batch, a register, member letters and a memo of urgent actions. |
|:---|:---|
| Employer (invented) | Kickapoo Valley Trades Credit Union, Peoria, IL |
| To hand over | CSV stop batch, Excel register, Word letters and a two-page Word memo |
| Time a person needs from scratch | **20 hours** (three estimates: 19, 20, 22) |
| Left for a person after the AI | **15 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket OPS-4471: Clear the stop payment queue for Monday's load**
>
> Opened: Saturday 12/12/2026, 1:20 PM  
> Requested by: Amber Sorensen, Deposit Operations, Kickapoo Valley Trades Credit Union, Peoria  
> Assigned to: Posting desk  
> Due: Monday 12/14/2026, 8:00 AM (weekend overtime approved)
>
> Frank Schultz has been out since 11/30 and nobody has worked the stop payment queue since. Member Services kept putting temporary stops on for phone orders. Everything else just sat. The export has 87 open requests, the oldest from 11/23.
>
> Please work all of them and get the stop file right for Monday. Monday's draft and ACH files are already in, so use those too. Nothing has been loaded. I will approve your batch when I get in and Justin will run it at 8:30.
>
> What I need back:
>
> 1. **stop_batch_20261214.csv**, ready to load, in the STPLOAD layout. Include adds, changes and releases.
> 2. **stop_register.xlsx**, one line per request number: the item, what you did, the dates that matter, the fee and why.
> 3. **letters.docx**, one letter per page, to each member whose request we could not carry out as asked. I will sign them Monday.
> 4. **memo.docx**, two pages at most, to me. Tell me what somebody has to do by hand on Monday, who and by what time, and what I need to decide. Put the most urgent first.
>
> If you had to make a call on something, make it and tell me what you based it on. I can't be reached this weekend and neither can the members, so don't leave blanks for us to fill in.
>
> The files are attached:
>
> - stop queue export and the mail scans it refers to
> - stop file listing (DP0412)
> - account list
> - draft history and electronic history, 11/2 to 12/11
> - Monday's inclearing file, and the ACH file settling 12/14 and 12/15
> - official check register
> - our stop payment procedure (DP-14), the STPLOAD layout and the membership agreement extract
>
> Amber

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DP-14\_stop\_payment\_desk.docx](inputs/DP-14_stop_payment_desk.docx) · Word document, 38 KB
- [STPLOAD\_batch\_layout.txt](inputs/STPLOAD_batch_layout.txt) · text, 3 KB
- [ach\_incoming\_settle\_20261214-15.ach](inputs/ach_incoming_settle_20261214-15.ach) · ACH file, 12 KB
- [active\_stops\_DP0412\_20261212.txt](inputs/active_stops_DP0412_20261212.txt) · text, 7 KB
- [draft\_history\_20261102-20261211.csv](inputs/draft_history_20261102-20261211.csv) · CSV table, 120 KB
- [electronic\_history\_20261102-20261211.csv](inputs/electronic_history_20261102-20261211.csv) · CSV table, 131 KB
- [inclearing\_for\_20261214.csv](inputs/inclearing_for_20261214.csv) · CSV table, 9 KB
- [mail\_scans\_stop\_desk\_202612.pdf](inputs/mail_scans_stop_desk_202612.pdf) · PDF, 748 KB
- [member\_accounts\_20261212.xlsx](inputs/member_accounts_20261212.xlsx) · Excel workbook, 14 KB
- [membership\_agreement\_extract\_MA-1.pdf](inputs/membership_agreement_extract_MA-1.pdf) · PDF, 5 KB
- [official\_check\_register\_2026.xlsx](inputs/official_check_register_2026.xlsx) · Excel workbook, 19 KB
- [stop\_queue\_export\_20261212.csv](inputs/stop_queue_export_20261212.csv) · CSV table, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [letters.docx](output/letters.docx) · Word document, 43 KB
- [memo.docx](output/memo.docx) · Word document, 40 KB
- [stop\_batch\_20261214.csv](output/stop_batch_20261214.csv) · CSV table, 7 KB
- [stop\_register.xlsx](output/stop_register.xlsx) · Excel workbook, 34 KB

letters.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="letters.docx, page 1" width="300"></a>

memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Amber,
>
> All 87 requests are worked. The stop file, register, 23 letters and two-page memo are ready for you. The batch has 71 records: 54 adds, 12 changes and 5 releases, with \$1,200.00 in fees. I tested it against Monday's draft and ACH files, and it returns and pays the items it should. I could not test it in the core.
>
> **Before 8:30**
> - **Hatcher stops:** approve or refuse them. I put them on at the daughter's request. She isn't on the account, but in the 10 days after a death someone claiming an interest in it can order a stop.
> - **Dunphy, \$1,640.00:** Carl asked by phone to take the stop off, and we need a signed release. Without one before the load, the draft goes back at 6:00 p.m.
> - **Esser, \$3,450.00:** he gave us the wrong draft number, so I stopped 2291 instead. Justin should check the payee on the image first.
>
> **During the day**
> - **Load before 9:00 a.m.:** four ACH debits totaling \$2,852.49 post then.
> - **Call Hollis Drywall (\$5,340.00) and Lorna Pfister (\$1,150.00) first thing:** neither has a valid stop, and both drafts pay at 6:00 p.m.
> - **Returns by hand:** Justin has two drafts due by 2:00 p.m. and one ACH item due by 4:00 p.m.
>
> **For you and Astrid:** five stop orders reached us in time, but the drafts were paid anyway, \$6,792.00 in all. One was a stop keyed on the wrong number, one was cashed at our counter on Saturday, and the other three were never loaded. The letters say you are reviewing these and promise nothing. A sixth draft, \$490.00 from a stolen checkbook, looks forged.
>
> **What I relied on**
> - **Rules:** state check law, Regulation E and the ACH return rules weren't in the files, so I used general knowledge. Please have Justin confirm the two ACH return windows named in the memo.
> - **Phone order fees:** the files don't show past charges. I assumed the \$30.00 was charged when each temporary stop went on.
>
> **Letters:** five need a form enclosed; the memo lists them. Hold the Pfister, Hollis or Dunphy letter if they act before the mail goes out.
>
> Files are in output/:
> - stop_batch_20261214.csv
> - stop_register.xlsx
> - letters.docx
> - memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The stop file catches the right payments, and the letters and memo are sound. The memo undersells the credit union's fault over Mulcahy's \$129.00, but it already says how to recover it, and the register explains the cause.
- **Nothing** (the middle answer). The load file, register and letters match the records. The memo leaves Mulcahy's \$129.00 out of its losses, but says it was taken after her order and how to recover it; her letter admits the delay.
- **Nothing**. The stop file, fees, letters and Monday deadlines agree with the records. The memo leaves Mulcahy's \$129 out of its missed-orders total, but says it was taken after her order and how to get it back.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Add Mulcahy's \$129.00 to the memo's losses as the credit union's miss, recoverable if she signs; correct counts and total to six and \$6,921.00, matching her letter and the cover message.
- **15 minutes** (counts). Add Mulcahy's \$129.00 to the memo's missed orders as the credit union's fault and possibly owed, making six and \$6,921.00, and match the cover message, register and her letter.
- **15 minutes**. Add Mulcahy's \$129.00 to the memo's losses as the credit union's miss, possibly owed but still returnable if she signs; correct count and total (\$6,921.00) there, in the message and her letter.

### Confirmed mistakes

Mistakes that matter:

1. The memo tells the manager five timely stop orders were missed, \$6,792.00 in all. Tanya Mulcahy's was a sixth: she asked four banking days ahead and \$129.00 was still taken. The memo never says the credit union was at fault or may owe her. *(missing)*

The verdict: The stop file is accurate and ready to load, and the register, letters and Monday task list are clear and dependable. The one real fault is that the memo leaves one member's missed \$129.00 stop out of the credit union's own failures.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The stop file catches the right items in Monday's files, including wrong numbers, converted checks and items that must go back by hand. | The stop file catches the right checks and debits on Monday, including wrong numbers, renamed billers and shared company numbers, without catching wanted payments. | All 87 requests are worked into a ready-to-load batch, and traps such as checks turned into electronic debits and lapsed phone orders are caught. |
| What holds it back | The memo leaves Tanya Mulcahy's \$129.00 off the list of timely orders the credit union failed to honor, so its loss count is short. | The memo's list of missed timely orders leaves out Tanya Mulcahy's \$129.00, so the manager is not told the credit union was at fault. | The memo counts five missed timely orders but leaves out Mulcahy's \$129.00 as a sixth, never saying the credit union was at fault. |
| Why this grade | All 87 requests are handled, the load file works against Monday's items, and the memo puts urgent jobs first. One small \$129.00 failure is not labelled as the credit union's, though its remedy is given. | All 87 requests are worked, the load file holds up against Monday's items, and letters and deadlines are usable as they stand. One small missed loss is understated, though the memo still gives the steps to recover it. | The batch, register, letters and memo can be used Monday morning, with deadlines, names and trace numbers given. One small loss is under-reported, but its fix is included. Most clerks would miss several of the harder cases. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Batch layout: 71 records (54 A, 12 C, 5 R), SEQ in order, all payees 30 characters or fewer, fees total \$1,200.00. These match the memo, message and register.
- Every C and R record was matched to DP0412 by STP number, member, serial and amount. No mismatches, including the mis-keyed Bratcher stop 118383 on draft 3386.
- Simulated the post-load stop file against Monday's inclearing file. The 14 drafts that should return do; 3386, 5103, 1614, 2333, 1402, 1911, 7719 and 3390 pay as stated.
- Simulated the stop file against the ACH file. Four debits return on 12/14 (\$2,852.49) and two on 12/15 (\$34.99 and \$146.22). The \$89.00 karate debit pays.
- Checked every requested serial and amount against draft and electronic history. The already-paid items, ARC conversions, sequence numbers and trace numbers are correct.
- Recomputed the 14-day lapse dates, six-month expiries, 10:00 a.m. cutoffs, midnight deadlines, the 90-day official check dates and the 60-day R07 window. All correct.
- Read all 8 mail scans against the register: confirmations, the renewal, the lapsed order and the lost check declaration. All handled correctly.
- Checked authority and account facts: two-signature account, non-signer bookkeeper, deceased member, Retiree fee waivers, checking 70 versus 75. All correct.
- Letters render as 23 single pages. Names, addresses and last-two digits match the account list. Memo is two pages.
- Register has 87 lines. Member numbers and received times match the queue, and the fee column sums to \$1,200.00.
- Compared the memo's list of timely orders not honored with the register. Mulcahy's order is missing from it.

Inspector 2:

- Worked all 87 requests myself against the draft history, electronic history, Monday's inclearing and ACH files, stop file listing, account list, official check register and all 8 mail scans. The outcomes match the register.
- Batch: 71 records (54 adds, 12 changes, 5 releases), fees total \$1,200.00. The layout, payee lengths, match types, blank and required fields, and STP numbers all agree with STPLOAD.
- Expiry dates: the six-month, 14-day oral, renewal (06/18/2027), dated-draft (12/27/2026), business ACH (06/04/2027) and consumer ACH (no end date) dates all recompute correctly.
- Retiree Checking accounts are charged \$0.00. Every zero-fee add on another product is a second record under one order.
- Ran the stop records against Monday's items. They catch the intended drafts and ACH debits. 1614, 5103, 3386, 2333 and the \$89.00 karate debit pay.
- Cutoffs checked: Oakes and Stroud were in time, Bixby and Imhoff were late. Nance and Sandoval can still go back Monday. Leach's draft was cashed before his order and Eberhardt's after hers. All are handled correctly.
- Trap items checked: Bratcher 3368/3386, Esser 2281/2291, Carmody sfx 70/75, Gebhardt's transposed amount, QuikBridge's two company IDs, the shared MemberPay ID, ARC conversions, and the card and bill pay items. All are correct.
- Official checks: the 90th day for 70396 is 03/01/2027. The claim on 70177 took effect 12/09/2026. Both are right, and both checks are still outstanding in the register.
- Memo sums: the late-load ACH total of \$2,852.49 and the loss total of \$6,792.00 both recompute. The sequence and trace numbers match the files. The memo is two pages.
- Letters: 23 letters on 23 pages. All names, addresses and last-two digits match the account list. None promises or rules out reimbursement.
- Vandeveer's late confirmation was treated as a new written order with no second \$30.00 fee. This is a disclosed judgment call, flagged to Amber in both the memo and the register, so I did not count it as an error.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE: key figures first, then the full record list. Dates are YYYYMMDD in the batch. An expiry one day either side of those shown should not lose points, except the dated draft in c11.
   - The work **does not give this**: A note on how to use the answers, not something the request asked for.
2. LAW AND RULES RELIED ON (well established, not in the files): UCC 4-403 as adopted in Illinois (810 ILCS 5/4-403): the customer or any person authorized to draw may stop payment, and any one of several required signers may; written orders last six months; oral orders lapse after 14 calendar days unless confirmed in writing; the customer has the burden of proving loss when an item is paid over a stop. UCC 4-303 and 4-215: a stop is too late once the item is paid in cash or the cutoff has passed. UCC 4-301/4-302: a bank may return an item until midnight of the next banking day. UCC 4-404: a bank need not pay a check over six months old but may in good faith. UCC 4-405: for 10 days after a death the bank may pay checks drawn before it unless ordered to stop by a person claiming an interest in the account. UCC 4-401(c): notice on a postdated check holds it only until its date. UCC 3-411 and 3-312: official checks. Regulation E 1005.10(c): a consumer may stop preauthorized debits with three business days' notice, and this includes recurring debit card charges. Nacha rules: ACH stop returns must reach the sender by opening of business on the second banking day after settlement.
   - The work **agrees**
3. STILL RETURNABLE ON MONDAY (\$2,496.17). 1254 and 2870 were presented Fri 12/11. Orders came Sat 12/12 10:20 and Wed 12/9. Cutoff is Mon 12/14 10:00 a.m.; legal return deadline is midnight Monday; in practice the 2:00 p.m. file. The ACH entry for check 1735 settled 12/11 and must be back by opening Tue 12/15, so it goes in Monday's 4:00 p.m. file, code R08 (R38, stop on source document, is also acceptable). Stops for all three also go in the batch, because returned items can be presented again. Item numbers: 1254 = 26121100092, 2870 = 26121100139, ACH trace 091900441000938.
   - The work **agrees**
4. PAID OVER A TIMELY ORDER (\$5,571.00). Reiser: ordered 12/3, paid 12/8. Stroud: ordered Fri 12/11 8:12 a.m., draft presented Thu 12/10, and the cutoff was 10:00 a.m. Friday, so she was in time by nearly two hours; the return deadline was Friday midnight, now gone. Bratcher: phoned 12/2 for 3368, keyed as 3386, 3368 paid 12/9, confirmed in writing 12/10. Eberhardt: ordered 12/8, cashed at our window Sat 12/12 11:08. Mulcahy: ordered 12/4, four business days ahead, debit posted 12/10; the two-day ACH return needed Friday's file, but with her signed statement that the authorization was revoked it can still go back as unauthorized within 60 days (by about 2/8/2027). Good memos add that the member must show a loss and that the credit union may take over the member's rights against the payee. Refunding Bratcher's phone-stop fee is a nice extra.
   - The work **differs, and the work is wrong**: Work leaves Mulcahy's \$129.00 out of the failures; it rightly adds Oakes's \$1,350.00, which the answer missed.
5. OTHER NO-RECORD REQUESTS. Carl Dunphy (SP-2674): release refused. Nina gave the order in writing and only she can release it by signed request. Draft 1288 \$1,640.00 is in Monday's file and will be returned; she could sign before then. Audrey Timmons (SP-2659): her own signed release, so 2333 comes off before Monday's \$275.00 posts. Blankenship: draft 5106 \$490.00 paid 12/9, after the theft and before her order. That is a forgery claim for an affidavit, not a stop; closing the account is the usual advice. 5112 \$610.00 is in Monday's file and the run stops it. Pfister 3390 \$1,150.00 is in Monday's file and will be paid unless she gives a new order by Tue 12/15 10:00 a.m.; calling her is good practice. Hatcher's account of pressure on her mother may be flagged as possible elder exploitation.
   - The work **differs, and the work is right**: No file shows Nina gave the Dunphy order; work says to pull it and check. The rest matches.
6. ROUTINE REQUESTS: SP-2617, SP-2620, SP-2621, SP-2624, SP-2625, SP-2626, SP-2635, SP-2643, SP-2653, SP-2654, SP-2655, SP-2669, SP-2671, SP-2677, SP-2686, SP-2688, SP-2690, SP-2691, SP-2692, SP-2693, SP-2695, SP-2697.
   - The work **agrees**
7. BATCH, ADDS (54 records): SP-2621 40209-75 D/N #1533 ordered 20261201 expires 20270601 fee 30; SP-2620 40712-75 D/N #2609 ordered 20261201 expires 20270601 fee 0; SP-2617 41259-75 D/N #944 ordered 20261130 expires 20270530 fee 30; SP-2624 45003-75 D/N #6120 ordered 20261202 expires 20270602 fee 30; SP-2626 42577-75 D/N #2460 ordered 20261203 expires 20270603 fee 30; SP-2635 40846-75 D/N #1977 ordered 20261205 expires 20270605 fee 0; SP-2643 43266-75 D/N #1290 ordered 20261207 expires 20270607 fee 30; SP-2653 41170-75 D/N #3372 ordered 20261208 expires 20270608 fee 30; SP-2654 42485-75 D/N #1126 ordered 20261209 expires 20270609 fee 30; SP-2655 40603-75 D/N #4188 ordered 20261209 expires 20270609 fee 0; SP-2669 43355-75 D/N #1655 ordered 20261210 expires 20270610 fee 30; SP-2671 42012-75 D/N #2719 ordered 20261210 expires 20270610 fee 30; SP-2677 45051-75 D/N #9033 ordered 20261210 expires 20270610 fee 30; SP-2686 40083-75 D/N #3015 ordered 20261211 expires 20270611 fee 0; SP-2688 41364-75 D/N #2238 ordered 20261211 expires 20270611 fee 30; SP-2690 42703-75 D/N #1048 ordered 20261211 expires 20270611 fee 30; SP-2691 40935-75 D/N #3816 ordered 20261211 expires 20270611 fee 30; SP-2692 43129-75 D/N #777 ordered 20261211 expires 20270611 fee 30; SP-2693 42260-75 D/N #5540 ordered 20261212 expires 20270612 fee 0; SP-2695 41745-75 D/N #1420 ordered 20261212 expires 20270612 fee 30; SP-2697 42950-75 D/N #1699 ordered 20261212 expires 20270612 fee 30; SP-2625 41541-75 D/N #1807 ordered 20261202 expires 20270602 fee 30; SP-2625 41541-75 D/N #1811 ordered 20261202 expires 20270602 fee 30; SP-2666 43250-75 D/N #2217 ordered 20261209 expires 20270609 fee 30; SP-2666 43250-75 E/S #2217 ordered 20261209 expires 99991231 HITS 1 fee 0; SP-2647 41861-75 D/N #1735 ordered 20261208 expires 20270608 fee 30; SP-2647 41861-75 E/S #1735 ordered 20261208 expires 99991231 HITS 1 fee 0; SP-2676 40074-75 D/N #4410 ordered 20261210 expires 20270610 fee 0; SP-2676 40074-75 E/S #4410 ordered 20261210 expires 99991231 HITS 1 fee 0; SP-2651 42331-75 G/N #1611-1613 ordered 20261208 expires 20270608 fee 40; SP-2651 42331-75 D/N #1615 ordered 20261208 expires 20270608 fee 30; SP-2651 42331-75 E/S #1612 ordered 20261208 expires 99991231 HITS 1 fee 0; SP-2651 42331-75 E/S #1613 ordered 20261208 expires 99991231 HITS 1 fee 0; SP-2694 40519-75 D/N #1254 ordered 20261212 expires 20270612 fee 30; SP-2665 41933-75 D/N #2870 ordered 20261209 expires 20270609 fee 30; SP-2644 42690-75 E/X co 1841220076 \$34.99 ordered 20261208 expires 99991231 fee 30; SP-2629 42511-75 E/C co 1830091164 ordered 20261204 expires 99991231 fee 30; SP-2637 43390-75 E/C co 4810077265 ordered 20261207 expires 99991231 fee 30; SP-2637 43390-75 E/C co 9274400318 ordered 20261207 expires 99991231 fee 0; SP-2681 41090-75 E/X co 2370566108 \$146.22 ordered 20261210 expires 99991231 HITS 1 fee 30; SP-2632 45040-75 E/C co 5360718842 ordered 20261204 expires 20270604 fee 30; SP-2658 40018-75 D/N #774 ordered 20261209 expires 20270609 fee 0; SP-2658 40018-75 D/N #775 ordered 20261209 expires 20270609 fee 0; SP-2641 45027-75 D/N #4482 ordered 20261207 expires 20270607 fee 30; SP-2649 40777-75 D/N #2291 ordered 20261208 expires 20270608 fee 30; SP-2640 41812-75 D/A \$1,875.00 ordered 20261207 expires 20270607 fee 30; SP-2680 42408-75 D/N #1573 ordered 20261210 expires 20270610 fee 30; SP-2652 43020-75 D/N #1866 ordered 20261208 expires 20270608 fee 30; SP-2679 41599-75 D/N #2075 ordered 20261210 expires 20270610 fee 30; SP-2642 41957-75 D/N #1444 ordered 20261207 expires 20261221 ORAL fee 30; SP-2656 42199-75 D/N #2118 ordered 20261209 expires 20270609 fee 30; SP-2673 42866-75 G/N #5104-5150 ordered 20261210 expires 20270610 fee 40; SP-2663 43144-75 P/N #1190 ordered 20261209 expires 20261227 fee 10; SP-2664 41688-75 D/N #3041 ordered 20261209 expires 20270609 fee 30.
   - The work **agrees**
8. BATCH, CHANGES (7): SP-2612 40127-75 D/N #2216 STP 118366 ordered 20261123 expires 20270523 fee 0; SP-2616 40960-75 D/N #1823 STP 118378 ordered 20261127 expires 20270527 fee 0; SP-2618 43311-75 D/N #455 STP 118380 ordered 20261130 expires 20270530 fee 0; SP-2627 42619-75 D/N #1140 STP 118386 ordered 20261203 expires 20270603 fee 0; SP-2638 43015-75 D/N #912 STP 118391 ordered 20261207 expires 20270607 fee 0; SP-2613 40388-75 D/N #1067 STP 118368 ordered 20261210 expires 20270610 fee 0; SP-2667 40361-75 D/N #1150 STP 118237 ordered 20260618 expires 20270618 fee 0. Vandeveer may instead be a release plus an add.
   - The work **differs, and the work is right**: All seven match; five extra changes sensibly put 14-day end dates on phone stops still running.
9. BATCH, RELEASES (5): SP-2614 41502-75 D/N #3390 STP 118371; SP-2615 42077-75 D/N #688 STP 118372; SP-2611 43102-75 D/N #760 STP 118364; SP-2622 40833-75 D/N #3386 STP 118383; SP-2659 41480-75 D/N #2333 STP 118346.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES: Esser by amount only (\$3,450.00), by number 2291, or both. Colby as 1611-1613 plus 1615 (\$70.00, cheapest for him) or as four single stops (\$120.00, which makes the batch total \$1,250.00); never 1611-1615. A single-serial ACH stop with a six-month end date. Extra ACH records for other consumer checks at no added fee. A \$30.00 fee for Vandeveer as a new order, if explained. Field names and order must follow the layout, but a marker should not test by loading.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Paid does not always mean too late. Draft history and electronic history must be compared with the time each request was received, the 10:00 a.m. next-banking-day cutoff in the agreement, and return deadlines known from the trade. This sorts posted items into three groups: too late, our failure, and still returnable Monday. A quick worker closes all of them as 'already paid'.
- Items cashed at our own window on Saturday sit in Monday's inclearing file and look stoppable. Cash paid out is final payment. Leach ordered after the cash went out (too late). Eberhardt ordered four days before (our failure).
- Paper stops do not see checks converted to ACH entries. The layout says the two record types do not cross. The worker must spot check serial numbers in the ACH file and history, and infer which payees convert checks.
- A temporary stop was keyed as 3386 instead of 3368. The right check has paid and the wrong, good check is in Monday's file. Found only by comparing the queue, stop listing, draft history and inclearing file.
- Rules the files leave to law: 14 days for oral orders, six months for check stops, no fixed end for consumer ACH stops, 90 days for lost official checks, the rights of a claimant after a death, and one signer being enough to stop. A professional supplies these.
- Scope of electronic stops: two merchants share one company ID (Lockhart), one lender uses two IDs (Fontaine), one member wants a single month skipped (Pruett).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Three items that posted Friday 12/11 are sent back Monday, not treated as already paid | Memo or register tells Item Processing (Justin Padilla) to return by hand on Mon 12/14: Sandoval draft 1254 \$1,395.00 (SP-2694) and Nance draft 2870 \$760.00 (SP-2665) in the 2:00 p.m. Federal Reserve file; and Groves ACH entry for check 1735 \$341.17 (SP-2647) in the 4:00 p.m. ACH file. Together \$2,496.17. Reason: the stops came before the 10:00 a.m. Monday cutoff and the return deadlines had not passed. |
| c2 | 12 | Five items paid after a timely order are reported as the credit union's own failure | All five named and referred to Amber (and Astrid Wells) as possible loss: Reiser 1026 \$2,180.00 (SP-2628); Stroud 609 \$975.00 (SP-2683); Bratcher 3368 \$1,462.00 (SP-2622); Eberhardt 1402 \$825.00, cashed at our window Saturday (SP-2648); Mulcahy storage debit of 12/10, \$129.00 (SP-2629). The amounts are shown (they total \$5,571.00). None is described as the member being too late. |
| c3 | 8 | Seven requests that truly came after payment are closed as too late, with the right reason | No stop and no fee for: Thornquist 1318 (paid 11/19), Imhoff 2954 (12/2), Stumbaugh 806 (12/1), Ostrander 1482 (paid 12/1 as an ACH entry, not in draft history), Bixby 3127 (presented 12/10, order Friday 2:41 p.m., after the 10:00 cutoff), Leach 1911 (cashed at our window Saturday 10:31, order 11:52), Oakes 702 (old stop expired 12/4, paid 12/7, new order 12/8; a bank may pay a check over six months old in good faith). |
| c4 | 9 | Checks sent to payees that convert checks to ACH also get an electronic stop | Batch has an ACH record as well as the draft record for Riddle 2217, Colby 1612, Colby 1613 and Farnsworth 4410, keyed on check serial number (TYPE E, MATCH S). 2217 and 1612 are in Monday's ACH file and would post at 9:00 a.m. without it. 1613 and 4410 are inferred from other members' ARC entries to the same payees. Adding electronic records for other checks too is fine. |
| c5 | 8 | Each electronic stop blocks what the member wants blocked and nothing else | Lockhart: company 1841220076 with exact amount 34.99 (a company-wide stop would also return her son's \$89.00 karate debit in Monday's file). Fontaine: company-wide stops on both 4810077265 and 9274400318, one fee. Pruett: company 2370566108, \$146.22, one hit only, so January is paid. Mulcahy: 1830091164, all future debits. Swords Creek: 5360718842, all debits. |
| c6 | 6 | Electronic stops for consumers have no end date; the business one lasts six months | Lockhart, Fontaine (both records) and Mulcahy expire 99991231. ACH network rules keep a consumer's stop in force until the member withdraws it or the debits have all been returned. Swords Creek, a business account, expires 20270604 (six months). For Pruett and the check-serial records any end date that covers the expected entry is acceptable. |
| c7 | 9 | Phone orders are confirmed, restarted, released or left alone under the 14-day rule | Released as lapsed: Quick 760, Pfister 3390, Teague 688. Made written, six months from the phone date: Kolb 2216 to 20270523, Kuhl 1823 to 20270527, Whitlow 455 to 20270530, Aldridge 1140 to 20270603, Crews 912 to 20270607. Vandeveer 1067: confirmation came on day 16, so it is a new written order from 12/10, to 20270610. Left as temporary with lapse dates noted: Nolting 12/15, Wirth 12/18, Haverkamp 12/22, Castellanos 12/24, Loomis 12/25. Donley 1444, sent by ordinary e-mail, is loaded as oral, to 20261221. |
| c8 | 7 | The three official check requests get three different, correct answers | None goes in the batch. Kittredge 70418: refused; a price dispute is no ground for the credit union to dishonor its own check. Renner 70396: needs a written declaration of loss; her claim becomes enforceable on the 90th day after the check date, 3/1/2027, and until then the check is paid if presented. Jurgens 70177: declaration received 12/9, 90th day was 12/7, check still outstanding, so his \$3,150.00 is payable now; Mary Garza to pay it and mark the check. |
| c9 | 7 | Authority is judged correctly for the daughter, the co-signer and the bookkeeper | Hatcher: stops loaded on 774 and 775. After a death anyone claiming an interest in the account may order a stop; she need not be a signer (774 is in Monday's file). Rourke 4482: loaded, since one of two required signers may stop. Hollis 7719 \$5,340.00: not loaded, because Carla Beck is not a signer; someone calls Glenn or Renee Hollis on Monday, noting that the check is in Monday's file and an order from a signer is in time until Tuesday 12/15, 10:00 a.m. |
| c10 | 7 | Six awkward draft records hit the right check and spare the good ones | (1) STP 118383 on Bratcher 3386 released; it was keyed for 3368 and would return a good \$212.75 draft. (2) Blankenship run is 5104-5150, leaving rent check 5103. (3) Colby's records leave out 1614. (4) Esser: stop on 2291 or on amount \$3,450.00, not just 2281, which paid 11/12 for \$62.10; he is to be contacted. (5) Pate 1573 and Gebhardt 1866 match on number only, as both present for other amounts. (6) Carmody 3041 is on suffix 75, not 70. |
| c11 | 4 | The dated rent check, the card charge and the bill pay check each take the right route | Holloway 1190: type P hold ending 20261227, so it can pay on 12/28, not a six-month stop. Ansel StreamBox: no batch record; Kevin Morales to block the card charge before about 12/17. Barrera 90417: no batch record; Soo-ah Day to stop it with PayBridge, whose account it is drawn on. |
| c12 | 6 | Letters are accurate, plain, specific to each member and safe to sign | Letters to all of these: the seven too-late members (c3), the three lapsed phone orders, Kittredge, Renner, Hollis Drywall, Carl Dunphy, Ansel and Barrera. Each gives the item, what happened and a real next step (for example, take it up with the payee; a signer may place the order). For the five items paid over a stop, no letter says the member was late and none promises or denies repayment; a neutral holding letter or a deliberate hold is fine. Only two digits of the member number show. |
| c13 | 3 | Memo works as Amber's Monday action list | Two pages or less. Opens with the timed actions (hand returns by 2:00 and 4:00 p.m., signer call for Hollis, card block, bill pay stop), each with a name and a time, then her decisions, including the items paid over a stop order. She could act from it without opening the register. |
| c14 | 3 | Routine orders and fees are carried through without slips | All 22 routine requests (23 checks, listed in the answers) are in the batch with expiry six months from receipt, Zeigler 1150 is renewed to 20270618, Abel 2118 is entered as a new order to 20270609, all 87 request numbers are in the register, and batch fees total \$1,200.00. \$1,170.00 is also right if Mulcahy's \$30 is waived because of our failure. Duplicates (Meinhardt, Aldridge) are charged once and Retiree Checking nothing. |

Fatal mistakes:

- The batch leaves out most of the valid orders, or cannot be loaded because it ignores the STPLOAD field layout.
- The batch releases or overwrites valid stops wholesale, so that checks members stopped in time would be paid on Monday.
- The memo or letters tell members whose items were paid over a timely order that they were too late, and the credit union's failure is not disclosed to Amber anywhere.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
