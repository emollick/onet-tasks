# Decide credit on 47 knitwear orders

[All jobs](../../../README.md) › [Office support](../../README.md) › [Credit Authorizers, Checkers, and Clerks](../README.md) › everyday assignment for O\*NET task 23301

> **O\*NET task:** Evaluate customers' computerized credit records and payment histories to decide whether to approve new credit, based on predetermined standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review retailers' credit records and payment histories against a factor's written standards, then approve, cut, hold, refer or decline each of a client's 47 orders. |
|:---|:---|
| Employer (invented) | Lispenard Factors Corp., New York, NY |
| To hand over | Completed client order sheet and internal decision worksheet (two Excel workbooks) |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Henry Gibson, Credit Desk <hgibson@lispenardfactors.com>  
> **To:** Timothy Hansen <thansen@lispenardfactors.com>  
> **Date:** Tuesday, March 10, 2026, 9:42 AM  
> **Subject:** FW: Corrigan Lane, 47 orders for credit approval
>
> Timothy, this one's yours. I need two Excel files from you: Martha's sheet, completed and ready to go back to her, and our decision worksheet for the file. Last night's records and CD-4 are in the folder.
>
> Henry
>
> ---
>
> **From:** Martha Wells, Corrigan Lane Knitwear  
> **To:** Credit Desk <creditdesk@lispenardfactors.com>  
> **Date:** Tuesday, March 10, 2026, 9:15 AM  
> **Subject:** Corrigan Lane, 47 orders for credit approval
>
> Good morning,
>
> 47 orders attached, \$719,460 in total. Please fill in your columns and send the sheet back today. Trucks are booked for the 16th and the warehouse starts picking tomorrow.
>
> - If you can't cover the full order, give me the amount you can cover. Orders marked ship complete are all or nothing.
> - If terms are the only problem, shorten them and show me the new terms. Sales will deal with the customer.
> - For anything you won't approve, I need one line on why and what it would take to change that. I'm forwarding the sheet to our sales reps, so keep it clear.
> - Order 48213, Halloran's: you approved this in February at \$14,200. The buyer added units. The new total is \$18,900, and that's what is on the sheet.
> - Harbor & Vine say they wired you yesterday. Please check before you decide on 48316.
> - I left your customer number blank where I couldn't find one. Saltbox is new to us.
> - 48353 is Coldbrook's fall order. I put it in early because they asked.
>
> Thanks,
>
> Martha Wells  
> Order Operations  
> Corrigan Lane Knitwear LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CD-4\_order\_approval\_standards.pdf](inputs/CD-4_order_approval_standards.pdf) · PDF, 9 KB
- [account\_notes\_20260310.txt](inputs/account_notes_20260310.txt) · text, 6 KB
- [corrigan\_lane\_credit\_request\_2026-03-10.xlsx](inputs/corrigan_lane_credit_request_2026-03-10.xlsx) · Excel workbook, 11 KB
- [customer\_master\_client2217\_20260309.xlsx](inputs/customer_master_client2217_20260309.xlsx) · Excel workbook, 10 KB
- [open\_approvals\_20260309.csv](inputs/open_approvals_20260309.csv) · CSV table, 5 KB
- [open\_items\_20260309.csv](inputs/open_items_20260309.csv) · CSV table, 14 KB
- [paid\_items\_12mo\_20260309.csv](inputs/paid_items_12mo_20260309.csv) · CSV table, 77 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [corrigan\_lane\_credit\_request\_2026-03-10\_completed.xlsx](output/corrigan_lane_credit_request_2026-03-10_completed.xlsx) · Excel workbook, 12 KB
- [corrigan\_lane\_decision\_worksheet\_2026-03-10.xlsx](output/corrigan_lane_decision_worksheet_2026-03-10.xlsx) · Excel workbook, 101 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Henry,
>
> Martha's sheet is completed and ready to send back, and the decision worksheet is done for our file. We approved \$423,445 of the \$719,460 requested, and the totals on the two files agree.
>
> | Decision | Orders | Order amount | Approved |
> |---|---|---|---|
> | Approved | 27 | \$363,545 | \$363,545 |
> | Partial | 4 | \$76,800 | \$59,900 |
> | Referred | 3 | \$109,300 | \$0 |
> | Held | 5 | \$76,950 | \$0 |
> | Declined | 8 | \$92,865 | \$0 |
>
> **Needs action today**
> 1. **Kessler-Rowan filed Chapter 11 on March 5.** I declined 48341. We also have an open approval for them, Corrigan Lane order 47834 for \$12,400, due to start shipping March 23. It is at our risk if it ships. CD-4 doesn't say how to withdraw an approval, so that is your or Dana's call. I left it off Martha's sheet, so she needs to be told separately. The customer master also still shows Kessler as active.
> 2. **Dana has three referrals, and all three pass the tests:**
>    - **48356 Bramble & Rook:** \$8,400, Net 30. This one is first because it ships March 16.
>    - **48308 Aldercott's:** \$62,400, Net 60, ships March 30.
>    - **48376 Castellan:** \$38,500, Net 60, ships March 30.
>
> **Martha's specific points**
> - **Halloran's 48213:** approved at \$18,900. This replaces the February approval of \$14,200, which needs changing on our system.
> - **Harbor & Vine 48316:** approved. Anna confirmed the \$12,140 wire yesterday, and it clears everything past due.
> - **Northgate 48320 and 48321:** held. Their check is only promised for March 13. Both orders fit once it arrives.
> - **Coldbrook fall order 48353:** held because it ships too far out. She can resend it on or after April 14.
> - **Customer numbers:** I filled in the three blanks. Winslow's number is out of date, so the new one is in the comment. Saltbox is not on file with us and needs a credit application and financial statements.
>
> **Wexley 48327:** declined, but a new order of up to \$4,600 would fit today. I kept that figure off Martha's sheet, so share it if you wish.
>
> **Please confirm:** how should the \$75,000 customer limit work? I referred only the order that takes a customer over it. If it should send all of that customer's orders to Dana, 48307 Aldercott's (\$18,750) and 48375 Castellan (\$44,000) also become referrals. Both files would need changing before the sheet goes out.
>
> The other follow-ups are on the worksheet's Summary tab.
>
> Timothy
>
> Files are in output/:
> - corrigan_lane_credit_request_2026-03-10_completed.xlsx
> - corrigan_lane_decision_worksheet_2026-03-10.xlsx (internal only)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 4 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 47 orders are decided under the company's rules, and the totals agree. The two faults are loose wording: one hint slightly too generous, one internal remark naming the wrong alternative outcome. Neither changes a decision or amount.
- **Nothing** (the middle answer). All 47 decisions and amounts follow the credit rules and agree with the records. The two flaws are loose wording in one comment and one internal note; neither changes a decision or puts money at risk.
- **Nothing**. All 47 decisions and amounts hold up, and the client's sheet is clear and keeps confidential details out. The loose Wexley wording risks only a trimmed resubmission, and the Ostrander's slip is an internal aside that changes nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. On the client's sheet, reword the comment on Wexley order 48327 to invite a new order of up to \$4,600, the figure already in the decision worksheet.
- **4 minutes** (counts). In the client sheet's comment for order 48327, replace "less than half this size" with "of no more than \$4,600", the figure already on the internal worksheet.
- **4 minutes**. In the client sheet's comment on order 48327, replace "less than half this size" with "of no more than \$4,600", the figure already on the decision worksheet.

**Confirmed mistakes**

Mistakes that matter:

1. The Wexley comment (order 48327) tells the client to send back an order "less than half this size", meaning under \$5,600. Only about \$4,600 can be approved, so an order of \$5,500 would follow the advice and still be cut back. *(reasoning or advice)*

Slips that would do no harm:

1. The internal note on Ostrander's (order 48333) says that without the disputes the order would have been held. One disputed invoice, \$3,857.95, is 71 days late, so the order would have been declined. The actual approval is still right. *(fact or figure)*

The verdict: All 47 credit decisions, amounts and totals are right, and the client's sheet is clear and gives away no confidential figures. One comment needs fixing: the resizing advice for Wexley points to an order bigger than the credit available.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | All 47 orders are decided correctly under the credit rules, traps included, with workings that trace back to the invoices and payments. | All 47 decisions follow the credit rules, catching the late wire, bankruptcy, lapsed approvals, shared lines and slowing payers, with live calculations behind them. | All 47 orders are decided in line with the written standards, including the traps, with live calculations and totals that match the client's sheet. |
| What holds it back | The Wexley comment suggests a replacement order size that could still be too big, so that customer's resubmission might be cut again. | The Wexley comment suggests a resubmission size slightly above what could be approved, so the client might resend an order that gets cut. | The Wexley comment invites a replacement order of up to about \$5,600 when only \$4,600 can be approved. |
| Why this grade | Every decision and amount holds up, the client's sheet is ready to send without leaking confidential details, and it flags an earlier approval for a now-bankrupt customer. One loosely worded comment is the only real flaw. | Every order is decided correctly and the client's sheet is ready to send. The internal file also flags an old approval for a now-bankrupt customer. One loosely worded comment and one wrong side note change no decision. | Every decision and amount holds up, and the client's sheet can go back today. The internal file also flags an earlier approval for a now-bankrupt customer. One loosely worded comment and one wrong side note change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 47 decisions follow the credit rules, the two files agree, and the client's sheet can go back today. The one slip is a side remark in an internal note about an order that was correctly approved.
- **Nothing** (counts). All 47 decisions follow the company's credit rules, the two files agree, and the client's sheet is clear and gives away nothing confidential. The one slip is a side remark in an internal note that changes no decision.
- **Nothing**. All 47 decisions follow the credit rules, the totals agree, and the client's sheet is clear and gives away nothing confidential. The one slip is a side remark in an internal note that changes no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The internal note on Ostrander's order 48333 says that counting the disputed invoices would have put the order on hold. It would have been declined, because one invoice is 71 days overdue and that test comes first. The approval itself is correct. *(reasoning or advice)*

The verdict: All 47 credit decisions, amounts and totals are right, and the client's sheet keeps confidential figures out. The only flaw is a side remark in the internal worksheet that names the wrong hypothetical outcome for one correctly approved order.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | All 47 decisions follow the firm's rules, including the traps: late wire, lapsed approvals, shared credit line, replaced account and bankruptcy filing. | All 47 decisions are right, including the traps, and it spots an open approval to a customer that has just filed for bankruptcy. | Every one of the 47 decisions follows the credit rules, including the trend, group, lapsed-approval and wire traps, with live calculations behind each. |
| What holds it back | The internal note on Ostrander's order says it would have been held, when the rules would have declined it; the approval itself stands. | One internal note misstates what would have happened to Ostrander's order, and the \$75,000 limit question is left for Henry to settle before sending. | One internal note on Ostrander's names the wrong alternative outcome, and the customer-limit question is left for Henry to settle before sending. |
| Why this grade | Every decision and total holds up, the client's sheet gives away no confidential credit details, and the cover note flags a risky open approval to a bankrupt customer. Most experienced clerks would miss something across 47 orders. | Every order is decided correctly under the rules, client comments are clear and reveal nothing confidential, and the internal file shows its working. Most clerks would miss at least one trap among 47 orders. | All 47 decisions hold up, the client's sheet is clear and gives away no confidential credit figures, and the note flags an already-approved order to a bankrupt customer. Most experienced clerks would miss at least one trap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 47 decisions in code from the master, open items, paid items, open approvals, notes and CD-4. Every decision, amount, terms and code matches.
- Totals: 27 approved \$363,545, 4 partial \$59,900, 3 referred, 5 held, 8 declined. \$423,445 of \$719,460 approved, and the sheet, worksheet and message agree.
- Six-month and half-period ADBT, bands, trend test (Larkmoor), thin record (Grantham & Pell) and overdue review cap (Millrace) all match. Harbor & Vine is 8.67 with the wire counted, as stated.
- Exposure: the nine lapsed approvals are left out, Halloran's old approval is removed, the Tilden Row group is combined and Fairmount's on-account cash is applied correctly.
- Order sequencing and running availability are correct for Aldercott's, Tilden Row, Millrace, Mulberry, Castellan, Fairmount and Marchbanks.
- Client sheet against the original: only the three blank customer numbers changed in Martha's columns, and all three are correct.
- Client comments against CD-4 section 8: no line, exposure, rating, days slow, past-due amount or other-client business is disclosed.
- Dates: the April 14 resubmit date for Coldbrook, 125 days to ship, and Millrace's review 130 days overdue are all correct.
- Worksheet formulas trace to the data tabs, and the summary checks show zero difference.
- The page images I opened (both client sheet pages, worksheet pages 1 and 3) are readable, with no cut-off text.
- Checked the what-if statements in the Basis column. One is wrong (Ostrander's).

Inspector 2:

- Rebuilt all 47 decisions in code from the master, open items, paid items, approvals, notes and CD-4. Every decision, amount, terms and code matched, with \$423,445 approved.
- Recomputed ADBT (six-month and each half), band, past-due %, over-60 amount, usable line, exposure and available credit per customer. All matched the worksheet, including Tilden group, Larkmoor trend, Grantham thin record and Millrace overdue review.
- Totals by decision agree across the client sheet, the worksheet and the message: 27, 4, 3, 5 and 8 orders, \$719,460 requested.
- Compared Martha's order columns with the original. Only the three blank customer numbers were filled, and all three are correct.
- Checked lapsed approvals, the Halloran's replacement, the Harbor & Vine wire (\$12,140.00 = three invoices), the Winslow cross-reference and the Coldbrook resend date of April 14. All correct.
- Read the client comments against CD-4 section 8. No line, exposure, rating, days-slow or past-due figures are disclosed.
- Traced the worksheet formulas for available credit, the customer tests and the summary. They point to the right rows.
- Checked the figures and reasons in the Basis column. One is wrong (Ostrander's, 48333).
- Looked at both pages of the client sheet and at the first Decisions page and the Summary page of the worksheet. They are readable, with no cut-off text seen.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The one slip is in an internal, unused hypothetical note; the Ostrander approval, amounts and client sheet are all correct, so no one would act differently. It is usable exactly as handed in.
- **DeepSeek V4.1 Flash (DeepSeek): 5 minutes**. Both workbooks reconcile to the same totals and the 47 decisions follow CD-4. Only one internal explanatory note misstates which test would have applied, so a short correction is needed before the file is used.
  - Correct the internal basis note on the Decisions tab for Ostrander's order 48333: counting the disputed invoices would have triggered the over-60-days decline (D3), not a past-due hold. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch totals: 47 orders, \$719,460 requested. 27 approved in full (\$363,545), 4 partial (\$59,900 of \$76,800), 3 referred (\$109,300), 5 held (\$76,950), 8 declined (\$92,865). Total approved on the client sheet is \$423,445.
   - The work **agrees**
2. Partials (P1): 48313 Tilden Row Outlet \$8,800 (shares the \$150,000 group line with 30112, \$8,869.62 left after 48312); 48325 Corliss \$14,300 (six-month ADBT 14.4, 75% of \$75,000); 48331 Larkmoor \$21,300 (ADBT 7.7, but later half 14.9 against 1.4 earlier, so down one band to 75% of \$80,000); 48370 Grantham & Pell \$15,500 (only two paid invoices, band 2, 75% of \$70,000).
   - The work **agrees**
3. Referred (R1), each recommended in full: 48308 Aldercott's \$62,400 (over \$50,000 per order); 48376 Castellan \$38,500 (with 48375 at \$44,000 passes \$75,000 for one customer); 48356 Bramble & Rook \$8,400 (rating 5).
   - The work **agrees**
4. Held: 48320 and 48321 Northgate (H1, 31.8% past due, promised check does not count); 48346 Saltbox (H2, not on file); 48349 Thornbury (H2, on file with no line, over the \$2,500 small-order limit); 48353 Coldbrook fall order (H3, starts 7/13/26, can be sent back from April 14, 2026).
   - The work **agrees**
5. Declined: 48341 Kessler-Rowan D1 (Chapter 11 filed 3/5/26, in notes only); 48383 Stillwater D2 (rating 6, line withdrawn); 48336 Delacroix D3 (\$3,479.97 undisputed, 75 days past due); 48337 Pennant & Thrush D4 (returned check for \$8,240 not replaced); 48330 Jessamine Grove D5 (ADBT 36.6); D6 for 48327 Wexley (\$4,669.63 available on \$11,200), 48343 Millrace (\$1,540.25 left, ship complete) and 48362 Mulberry (\$8,779.18 left, ship complete).
   - The work **agrees**
6. Approvals that depend on reading the records closely: 48213 Halloran's \$18,900 (old \$14,200 approval replaced, \$20,530.50 available); 48316 Harbor & Vine \$14,850 (wire of \$12,140 confirmed 3/9 clears all past-due items); 48333 Ostrander's \$16,300 (old items are disputed); 48358 Ellery's \$21,700 (lapsed \$18,000 approval left out); 48363 Mulberry \$6,900 (still fits after 48362 fails); 48342 Millrace \$10,800 (line halved for overdue review).
   - The work **agrees**
7. Other approvals with a twist: 48324 Sable & Finch \$7,720 cut from Net 60 to Net 30 (A2, rating 4); 48347 Juniper Annex \$2,180 as a small order (A3); 48366 Winslow decided on account 31877, not old 20418; 48368 Bellwether's decided on 34617 Nantucket, not 30921; 48371 Osgood on 33386.
   - The work **agrees**
8. The client sheet must not show lines, exposure, ratings, days slow, past-due amounts or other clients' business (CD-4 section 8). Those figures belong only on the internal worksheet.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
