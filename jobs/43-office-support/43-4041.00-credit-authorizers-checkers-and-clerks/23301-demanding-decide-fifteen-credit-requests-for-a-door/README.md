# Decide fifteen credit requests for a door supplier

[All jobs](../../../README.md) › [Office support](../../README.md) › [Credit Authorizers, Checkers, and Clerks](../README.md) › demanding assignment for O\*NET task 23301

> **O\*NET task:** Evaluate customers' computerized credit records and payment histories to decide whether to approve new credit, based on predetermined standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review customers' payment histories against company policy, decide 15 credit requests, plan limited factory spending, and write the customer letters and owner's note. |
|:---|:---|
| Employer (invented) | Red Gap Door & Hardware, Inc., Birmingham, AL |
| To hand over | Excel decision workbook, Word file of customer letters, and one-page Word note |
| Time a person needs from scratch | **17 hours** (three estimates: 16, 17, 19) |
| Left for a person after the AI | **13 minutes**, so 98.7% of a person's time is saved (three judges: 11 minutes, 13 minutes, 18 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Credit desk  
> **From:** Kathleen Cunningham  
> **Date:** Friday, June 19, 2026  
> **Re:** The credit queue for Monday
>
> Good morning,
>
> Thank you for picking this up while Brenda is off with her new grandbaby. She left everything in good order and I know it's in good hands with you.
>
> We have 15 credit requests waiting, 13 from customers we know and two from new folks. I'd like to settle every one of them on Monday the 22nd. Please go through each customer's record and payment history, hold it up against our credit policy, and decide what we approve, release by release. The ledger and the other reports were all run at close of business Thursday the 18th, so use that as the review date.
>
> One thing to work around: the bank has me at \$65,000 for new factory buys from Monday through July 31. That's at our cost, not sell price. It starts over Monday, August 3, and money coming in from customers before then won't raise it. Orders already at the factories are taken care of separately.
>
> Here is what I need from you:
>
> 1. **An Excel workbook** with a decision on every request and every release: approved, approved with a condition, or turned down. Show the pay record, grade, limit and exposure behind each one so I can follow how you got there. Show me too which releases go to the factory now, which wait, and what that does to the \$65,000.
> 2. **A Word file of letters**, one for each customer who is not getting everything they asked for on the terms they asked for. Date them June 22 and have them ready for my signature. Please be kind. These are neighbors, and I'd like most of them to still be customers next year.
> 3. **A note to me in Word, one page at most**, with the calls you think I'd question and anything I should know or do before I sign.
>
> Samir put in his two cents by email, and it's in the folder with the rest. He means well and he knows these people, but the decisions are yours.
>
> I'll be at my kitchen table with coffee and your note first thing Monday. If something could reasonably go two ways, pick one and tell me why.
>
> With thanks, truly,
>
> Kathleen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AR\_ledger\_Jan2025\_to\_18Jun2026.csv](inputs/AR_ledger_Jan2025_to_18Jun2026.csv) · CSV table, 351 KB
- [Account\_notes.txt](inputs/Account_notes.txt) · text, 26 KB
- [Credit\_policy\_Jan2026.docx](inputs/Credit_policy_Jan2026.docx) · Word document, 39 KB
- [Credit\_requests\_22Jun2026.xlsx](inputs/Credit_requests_22Jun2026.xlsx) · Excel workbook, 9 KB
- [Customer\_master.xlsx](inputs/Customer_master.xlsx) · Excel workbook, 12 KB
- [Job\_sheets.pdf](inputs/Job_sheets.pdf) · PDF, 10 KB
- [New\_account\_applications.pdf](inputs/New_account_applications.pdf) · PDF, 10 KB
- [Open\_orders\_18Jun2026.csv](inputs/Open_orders_18Jun2026.csv) · CSV table, 2 KB
- [Samir\_credit\_queue.eml](inputs/Samir_credit_queue.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Credit\_decisions\_22Jun2026.xlsx](output/Credit_decisions_22Jun2026.xlsx) · Excel workbook, 98 KB
- [Customer\_letters\_22Jun2026.docx](output/Customer_letters_22Jun2026.docx) · Word document, 43 KB
- [Note\_to\_Kathleen\_22Jun2026.docx](output/Note_to_Kathleen_22Jun2026.docx) · Word document, 38 KB

Customer\_letters\_22Jun2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Customer_letters_22Jun2026.docx, page 1" width="300"></a>

Note\_to\_Kathleen\_22Jun2026.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Kathleen_22Jun2026.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Good morning, Kathleen,
>
> All 15 requests are settled. The workbook, ten letters for your signature and a one-page note are ready.
>
> Of the 24 releases, 12 are approved, 10 are approved with a condition, and 2 are turned down. Both new open accounts are turned down, though either customer can still buy for cash. Factory orders use \$63,823 of the \$65,000, which leaves \$1,177.
>
> **Do these first today**
> 1. **Send Warrior River's school order to the factory.** Today is the last day for the frames to make July 13.
> 2. **Phone the customers whose money is due soon.** Irondale and Garrett have until this Friday. Vestridge, Freeman Lowe and Pinson Valley Contractors have until next Monday. The mail may be too slow.
> 3. **Call the attorney this week about Avondale.** We have \$35,180 past due there and never sent the owner notice. I believe our deadline to file a lien is July 17, but please have the attorney confirm it.
>
> **What the reports did not show**
> - **Vestridge:** It looks current only because we put new dates on three old invoices in May. Counted from the first bills, \$17,260 is 126 to 152 days late.
> - **The two Pinson Valley companies:** A \$23,418.60 check from one was posted to the other. Fixing that clears Construction Services and puts Contractors over their limit.
> - **Red Hollow:** The owner's cell number matches Double Mountain, which left us \$11,862.40 unpaid. Please be sure it is the same Randy before you sign that letter.
>
> **The closest call:** Approved orders ran \$4,707 over the bank's limit, so Cahaba's frames wait until August 3, about 25 days late. If Altadena can take its frames August 31 instead of August 17, Cahaba's can go on time. Please ask Altadena before July 10.
>
> **Where I differed from Samir**
> - Oscar Stevens gets his frames but not the entry doors, which would put Avondale over our \$60,000 job cap.
> - I counted Garrett at your net 30, not the 60 days Samir gave her.
> - Please ask Samir not to take a guaranty form to Mr. Whitfield's wife. Federal credit rules do not let us insist on a spouse.
>
> The letters to Oscar and Karen apologize for what Samir told them. Please read those two closely to be sure you are comfortable with the wording.
>
> Everything is in output/:
> - Credit_decisions_22Jun2026.xlsx
> - Customer_letters_22Jun2026.docx
> - Note_to_Kathleen_22Jun2026.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 13 minutes | 2 | 3 |
| Without it | 6 minutes | 3 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The decisions, letters and spending plan are sound and follow company policy. One date in the note could cost the company its legal claim on \$35,180 already owed, so fix that line first. The other slips change nothing.
  - Correct the note to say the Avondale owner notice goes out now, before the July 17 lien deadline, instead of any time before August 3. (5 minutes)
- **6 minutes** (counts). The decisions, limits, factory budget and letters are sound and ready to sign. One instruction gives too late a date for a legal notice, which could cost the company its claim on \$35,180. The other slips change nothing.
  - Change the Avondale owner notice from "before August 3" to "send now, ahead of the July 17 lien deadline", in both the note and the workbook's job credit sheet. (6 minutes)
- **13 minutes**. The decisions, limits and letters are sound and nearly ready to sign. But one wrong date could cost the company its claim on \$35,180, and the decision record omits an offer made to a customer.
  - Correct the note so the Avondale owner notice goes out now, before the July 17 lien deadline, instead of "before August 3", and move it up to the urgent items. (5 minutes)
  - Add to the workbook and note that Pinson Valley Contractors can still have its order now by paying \$23,612.35 by June 29, as its letter offers. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The note says to send the Avondale owner notice before August 3. The \$35,180 already owed there needs notice before the lien is filed, and the note puts that deadline at July 17. The notice should go now. *(reasoning or advice)*
2. The letter to Pinson Valley Contractors offers to order now if they pay \$23,612.35 by June 29. The workbook says only 'Turned down, Not ordered', and the note never mentions the offer. The decision record should show it. *(missing)*
3. The note says orders waiting for August 3 and after come to \$39,277. That leaves out August 3 offers made in the letters to Pinson Valley Contractors, Stevens and Tannehill. If all are taken up, the total is about \$70,989. *(fact or figure)*

Slips that would do no harm:

1. The Stevens letter gives the \$60,000 job cap as the only obstacle to his doors and promises them on August 3 if the job has room. The order would also put him \$5,910.10 over his own limit, which goes unmentioned. *(missing)*
2. The note says delaying Cahaba's frames leaves the least money idle. The workbook's own table shows that delaying Warrior River's hardware would leave \$598, against \$1,177. The choice still holds for the other reasons given. *(fact or figure)*
3. The factory sheet says Warrior River's hardware would be 38 days late if ordered August 3. Four weeks' lead time means August 31 against a July 31 need date, so 31 days. *(fact or figure)*
4. The workbook cites check 5575 as having paid invoices for both Cahaba Openings and FC Specialties. It paid only FC Specialties. Nineteen other checks did pay both, so treating them as one customer is still right. *(fact or figure)*

The verdict: The credit decisions, grades, limits and \$65,000 factory plan are sound, and the letters are kind and clear. But the Avondale owner notice is dated too late, one customer's pay-ahead offer is missing from the workbook, and the August commitments are understated.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It finds the problems hidden in the records, such as re-dated invoices, a misposted check, linked accounts and a bond that doesn't protect the seller. | It catches the buried problems: re-dated Vestridge invoices, a misposted \$23,419 check, the shared Avondale job cap, and a bond that does not reach Tannehill. | It finds the hidden facts that change decisions: re-dated invoices, a misposted check, linked accounts, a shared job cap and a bond that does not reach. |
| What holds it back | The note puts the Avondale owner notice at August 3, when it should go now to protect \$35,180 already owed. | The Avondale owner notice is timed for before August 3, though the \$35,180 already owed needs it before the July 17 lien deadline. | The note ties the Avondale owner notice to August 3, though the \$35,180 already owed needs it before the July 17 lien deadline. |
| Why this grade | Every credit decision follows policy, factory spending stays under \$65,000, and the letters are kind, specific and nearly ready to sign. Most professionals would miss some buried traps. The notice timing and an unrecorded offer need quick fixes. | Every request is decided soundly from the real payment history, the factory budget holds, and the letters are kind and ready to sign. The late owner notice and understated August commitments need fixing, but most professionals would miss more. | The credit decisions hold up, the budget works and the letters are kind and specific. Most professionals would miss at least one buried trap. The notice date is a real slip, softened by the advice to call the attorney this week. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **11 minutes**. The decisions, limits and letters are sound and ready for signature. Two instructions could mislead: one risks a late legal notice on \$35,180, the other contradicts a promise made to a customer. Both are quick text changes.
  - Change the note and workbook to say the Avondale owner notice goes out now, not before August 3, because \$35,180 is overdue and the lien deadline is July 17. (5 minutes)
  - Correct the Pinson Valley Contractors entries in the workbook so staff know to order the doors if \$23,612.35 arrives by June 29, as the letter promises. (6 minutes)
- **13 minutes** (counts). The credit decisions, the \$65,000 plan and the letters are sound and ready to sign. Two instructions could cost money if followed as written: a notice date that is too late, and an order promised by letter but marked not ordered.
  - Change the note and workbook to say the Avondale owner notice for the \$35,180 already overdue goes out now, before the July 17 lien deadline, not by August 3. (6 minutes)
  - Update the workbook so staff know to order Pinson Valley Contractors' doors if \$23,612.35 clears by June 29, as the customer's letter promises. (7 minutes)
- **18 minutes**. The credit decisions, factory budget and letters are sound and nearly ready to sign. But one date could cost the firm its claim on \$35,180, and the workbook contradicts a promise made in one letter.
  - Change the note and workbook to say the Avondale owner notice goes out now, ahead of the July 17 lien deadline, not just before August 3. (8 minutes)
  - Show in the workbook that Pinson Valley Contractors' order goes ahead if \$23,612.35 clears by June 29, as their letter promises, and adjust the decision counts if needed. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says to send the Avondale owner notices before August 3. The \$35,180 already overdue there has a lien deadline the note itself puts at July 17, so that notice must go now; August 3 suits only the new Building B delivery. *(reasoning or advice)*
2. The workbook lists Pinson Valley Contractors' order as simply turned down and not ordered. The customer's letter promises to fill it if \$23,612.35 is paid by June 29. Staff using the workbook would not know to place the order. *(missing)*

Slips that would do no harm:

1. The note and workbook say delaying Cahaba's frames leaves the least money unspent. The workbook's own table shows \$1,177 left that way, against \$598 if Warrior River's hardware waited. The choice still holds for the other reasons given. *(reasoning or advice)*
2. The table comparing which order to delay says Warrior River's hardware would arrive 38 days late if ordered August 3. With a four-week lead time it would be 31 days late. The decision does not change. *(fact or figure)*
3. The workbook cites check 5575 as paying bills for both Cahaba Openings and FC Specialties. The ledger shows it paid only FC Specialties. Many other checks did pay both, so treating them as one customer is still right. *(fact or figure)*

The verdict: The credit decisions, limits and \$65,000 factory plan are sound, and the letters are kind and clear. Two things need fixing first: the Avondale owner notice is given too late a date, and the workbook omits a pay-first offer made to Pinson Valley Contractors.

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
| What it does best | It catches the problems hidden in the records, such as re-dated invoices, a misposted check and linked accounts, and turns them into sound, well-explained decisions. | It finds what the reports hide: re-dated invoices, a misposted check, linked companies, a shared job cap and a bond that does not reach them. | It catches what the reports hide: re-dated invoices, a misposted check, linked companies, a shared job cap and a bond that does not reach. |
| What holds it back | The owner notice for the overdue Avondale money is timed too late, and the workbook omits the prepay offer made in Pinson Valley Contractors' letter. | The note gives August 3 for the Avondale owner notice, though \$35,180 already overdue there needs it before the July 17 lien deadline. | It times the Avondale owner notice for before August 3, though its own lien deadline for the overdue \$35,180 is July 17. |
| Why this grade | Every request is settled with traceable figures, the factory budget holds, and the letters are kind and specific. Most professionals would miss some hidden problems it caught. Its two real errors are quickly fixed, and the note already urges calling the attorney. | Nearly every hidden problem is caught, spending stays under \$65,000, and the letters are kind and specific. The late notice date and one workbook-letter mismatch matter, but a call to the attorney this week is already urged. | Every request is decided soundly under the policy, the budget holds, and the letters are kind and specific. The late notice date is softened by telling Kathleen to call the attorney this week; the Pinson mismatch is easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the pay record for all 13 existing customers from the ledger (average days late, oldest past due, 12-month billings, grade, limit). All match the workbook, including the Vestridge, Warrior River, Garrett and Five Points adjustments and the Pinson check.
- Compared the Invoice detail sheet invoice by invoice with my own calculation. No differences.
- Recalculated exposure, shared limits, job credit and the Avondale \$60,000 cap (\$59,215.00 with the Stevens frames, \$75,105.60 with the doors). All correct.
- Recalculated every last-day-to-order date from the on-site date and lead time. All correct.
- Checked the factory money: \$63,823 used, \$1,177 left, \$69,707 before the cut, \$39,277 waiting. All correct.
- Checked the 'Days late if sent Aug 3' and 'Left of \$65,000' columns in section 4 of the factory sheet. One wrong delay figure, and one stated reason that the table contradicts.
- Tested both new applicants against policy section 7, including the Double Mountain phone match and the limits of \$10,000 and \$2,625. Correct.
- Checked the bond and lien chains: VA bond out of reach, school bond good, and Avondale last shipment March 17 giving July 17. Reasonable. The owner-notice date in the note does not fit the lien date.
- Checked the ten letters for addressees, amounts, invoice tables, dates, one page each, and the credit report and ECOA notices. Figures are right. The Pinson Valley Contractors letter does not match the workbook decision.
- Checked release counts (12, 10 and 2), the letter count and the one-page note. Correct.

Inspector 2:

- Rebuilt average days late, oldest past due, grade, 12-month billings and limit from the ledger for all 13 existing customers and the Cahaba/FC pair: every figure matches the workbook
- Recomputed exposure before and after each order, including the misposted \$23,418.60 check, unbilled shipments, factory orders and deposits: all match
- Recomputed factory spend: \$63,823 used, \$1,177 left, \$69,707 before deferral, \$4,707 over, \$39,277 waiting, and the \$61,203 swap: all correct
- Recounted decisions: 24 releases, 12 approved, 10 with a condition, 2 turned down: correct
- Checked last order dates against lead times, the July 3 holiday and Labor Day: correct in the decisions and letters; errors only in the section 4 comparison table
- Checked the Avondale job cap (\$59,215.00 and \$75,105.60), the July 17 lien date and the VA bond chain: hold up
- Checked the Red Hollow and Whitfield policy tests, the phone number match, the \$2,625 opening limit and the credit notices: correct
- Checked names, addresses, invoice tables, totals and payment options in all ten letters against the inputs: correct, one page each
- Checked the note fits one page and agrees with the workbook: it does, except the idle-money claim
- Recomputed the alternative figures in 'What I changed' (Garrett 6.9 days at 60-day terms, Warrior River 18.2 days from the first bills): correct
- Traced the check numbers cited as paying both Cahaba and FC: 5581 and 5585 do, 5575 does not

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Review date June 18, 2026. Average days late is dollar-weighted over invoices due June 19, 2025 to June 18, 2026, with early payment as zero and unpaid bills aged to the review date. Limit is 12-month net billings / 12 x 3 (A), 2 (B), 1 (C) or 0 (D), rounded down to \$500. Averages within about 1.5 days of those below are fine; grades, limits and exposures should match.
   - The work **agrees**
2. DECISIONS (average days / oldest past due / grade / 12-month net billings / limit / exposure now / exposure with full request).<br>R-01 Altadena: 1.5 / 0 / A / \$187,000 / \$46,500 / \$14,236.15 (includes \$6,400 order less \$2,400 deposit) / \$52,898.50. Approve all with job credit. Frames go now; doors (order by Aug 17) and hardware (order by Sep 14) wait. Send written notice to the owner before first delivery.<br>R-02 Vestridge: 17.2 / 152 / D / \$169,000 / \$0 / \$20,361.20 / \$41,841.20. Decline, cash only. On the face of the ledger it looks like an A with a \$42,000 limit.<br>R-03 Pinson Valley Contractors: 11.4 / 43 / B / \$175,500 / \$29,000 / \$36,912.35 / \$51,818.35. Decline on open terms. Needs \$22,818.35 paid down. Before the payment is moved it wrongly shows \$13,493.75 owed.<br>R-04 Pinson Valley Construction Services: 7.1 / 0 / B / \$146,000 / \$24,000 / \$7,655.00 / \$23,057.20. Approve both releases. Before the payment is moved it wrongly shows grade C, 68 days past due.<br>R-05 Cahaba Openings: alone 3.0 / 0 / A / \$121,000 / \$30,000 / \$12,054.30 / \$28,561.80. R-06 FC Specialties: alone 9.9 / 0 / B / \$84,900 / \$14,000 / \$4,786.40 / \$13,689.15. Together: B / \$205,900 / \$34,000 / \$16,840.70 / \$42,250.95. Best: approve FC's stock order (\$8,902.75) and Cahaba's frames (\$7,641.50), with the frames placed August 3; decline Cahaba's doors (\$8,866.00) until \$8,250.95 is paid down. FC has no guaranty on file, so asking Fatima Crawford for one as owner is sensible.<br>R-07 Freeman Lowe: 19.7 / 103 / D / \$241,000 / \$0 / \$44,238.70 / \$66,378.70. Decline. Its last-review grade of B, and prompt payment of small bills, hide \$35,180 unpaid on Avondale (invoices 59860, 59923, 60039). Last Avondale delivery March 17, 2026; the Alabama four-month lien filing period for a supplier to the contractor ends about July 17, 2026. Hold order OP-2611 (\$6,120).<br>R-08 Stevens: 1.3 / 0 / A / \$151,000 / \$37,500 / \$9,604.50 / \$43,410.10. Approve release 1 only (exposure \$27,519.50; job total \$59,215.00). Release 2 can be looked at again once Avondale's balance is down by \$15,105.60.<br>R-09 Warrior River: 7.0 / 4 / B / \$133,500 / \$22,000 / \$13,912.40 / \$44,546.90. Approve all with job credit on the payment bond. Counting from the December bills would give about 18 days and grade C, which is wrong. The frames must be ordered on June 22 itself.<br>R-10 Tannehill: 1.2 / 0 / A / \$108,900 / \$27,000 / \$10,700.00 / \$40,118.20. Approve release 1. Release 2 only with \$13,118.20 down or paid off; a deposit that size covers its \$11,960 cost, so it would not use the \$65,000.<br>R-11 Red Hollow: decline because of the \$11,862.40 Double Mountain write-off. Otherwise it would pass with a \$10,000 limit.<br>R-12 Whitfield: decline open terms, score 588 against 640; two of three references pass. Sell the \$5,875 stock order for cash.<br>R-13 Garrett: 13.8 / 48 / B / \$157,000 / \$26,000 / \$14,806.20 / \$25,721.20 on Net 30. By due-date quarter: 4.0 (Q3 2025), 5.8 (Q4), 20.4 (Q1 2026), 31.4 (Q2). Do not approve as asked. Revisit when \$12,020.60 past due is cleared, or sell for cash. If approved on condition, its \$7,860 cost must still fit the \$65,000 unless prepaid.<br>R-14 Five Points: 1.2 / 0 / A / \$66,900 / \$16,500 / \$8,262.90 / \$16,181.50, leaving disputed invoice 59874 out of the pay record. Approve from stock. Samir still owes the customer the credit.<br>R-15 Irondale: 11.4 / 78 / C, dropped to D for the returned check of February 18, 2026 / \$75,000 / \$0 / \$5,120.00 / \$11,600.00. Decline, cash only.
   - The work **agrees**
3. FACTORY MONEY. Credit-approved releases with last order dates before August 3: Altadena frames \$8,504; Pinson Construction Services \$6,610 + \$4,335; Cahaba frames \$5,884; Stevens frames \$12,900; Warrior River \$6,875 + \$10,082 + \$5,305; Tannehill frames \$9,212. Total \$69,707, which is \$4,707 too much. Holding the Cahaba frames gives \$63,823 and gives up the least margin (\$1,757.50), on an unsecured order from the weakest-graded group, arriving about three and a half weeks late. Other single cuts that fit: Warrior River hardware (\$64,402; poor, since the school opens August 6), Altadena frames (\$61,203), Tannehill frames (\$60,495), Stevens frames (\$56,807), Pinson release 1 (\$63,097). Cutting only Pinson release 2 leaves \$65,372 and does not fit. Approving Cahaba in full instead of FC raises the need to \$76,090, so more must be cut elsewhere.
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVES. Garrett declined or tied to clearing past-due bills; Stevens' frames tied to a joint check or owner notice; Cahaba in full with FC declined, if the \$65,000 still holds; cash-in-advance offers to any refused customer. The letter to Whitfield may add the Equal Credit Opportunity notice, but its absence loses nothing on business trade credit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two sets of voided and reissued invoices look the same in the ledger (reference VOID/REISSUE). Vestridge's (May 2026) were redated at the customer's request and hide bills 126 to 152 days late. Warrior River's (February 2026) fixed Red Gap's own sales tax mistake. The ledger, the account notes and the policy's 'correct bill' wording must be read together. A professional ages the first from the original bill and the second from the corrected one.
- A \$23,418.60 check from Pinson Valley Construction Services is posted unapplied to the similarly named Pinson Valley Contractors. The invoice number in the reference and the check number sequence give it away. Moving it reverses both decisions.
- Cahaba Openings and FC Specialties pass separately but are both controlled by Fatima Crawford. The customer master, shared check numbers in the ledger and the account notes show it. A professional combines them and finds both orders do not fit. Red Hollow's owner is likewise tied to a written-off account by a phone number and an old note.
- Stevens has a spotless record, but its order is for the job where Freeman Lowe is not paying, and Freeman Lowe is who pays Stevens. The ledger, open orders, requests and job sheets must be combined to see the \$60,000 job limit break. Only the frames fit. The same facts show Red Gap's own lien deadline on that job is about July 17.
- Sales marked Tannehill's VA job as bonded. The job sheet shows the contract chain. It takes knowledge of the Miller Act to see that a supplier to a second-tier sub has no claim on the bond, so job credit is not available.
- Garrett passes the policy arithmetic, but Samir put 60-day due dates on its invoices since February without authority, and its payment has slowed each quarter. A professional restores Net 30, shows the trend and does less than the grade allows.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Vestridge (R-02) is turned down because its reissued invoices are really about four to five months late. | R-02 not approved on open terms (grade D, limit \$0, cash in advance only). The work identifies that invoices 60285, 60281 and 60297 (\$6,420.35, \$3,912.80, \$6,927.10, total \$17,260.25) are the same sales orders and amounts as 59638, 59682 and 59744, voided and redated in May 2026 at the customer's request. Counted from the original bills they are 152, 140 and 126 days past due on June 18, over the 90-day line. True average is about 17 days late, against about 3 on the face of the ledger. |
| c2 | 7 | Warrior River (R-09) is approved in full because its reissued invoices were Red Gap's own billing mistake. | All three releases, \$30,634.50, approved. Grade B, average about 7 days late, limit \$22,000, exposure after the order \$44,546.90, which is \$22,546.90 over the limit and inside the \$25,000 job credit for a B. The work says the December invoices 59579 and 59613 were voided because Red Gap wrongly charged sales tax, so the clock starts at the correct February bills 59911 and 59912. It relies on the payment bond (Warrior River is the prime contractor, so Red Gap supplies the bonded party directly), not on lien rights, since a public school cannot be liened. |
| c3 | 10 | The \$23,418.60 payment posted to the wrong Pinson Valley account is found, and both decisions follow from moving it. | Finds that receipt RC91535 of April 14, 2026 (CK 20487, reference INV 60011) sits unapplied on Pinson Valley Contractors (C1023) but pays invoice 60011 of Pinson Valley Construction Services (C1024). After the move: Construction Services is grade B, about 7 days, limit \$24,000, exposure after the order \$23,057.20, so R-04 is approved in full (\$15,402.20). Contractors is grade B, limit \$29,000, already owes \$36,912.35 (over by \$7,912.35) and would be at \$51,818.35, so R-03 is not approved on open terms. The posting correction is flagged to Kathleen. |
| c4 | 9 | Cahaba Openings and FC Specialties are treated as one customer and held within a combined \$34,000 limit. | Links C1029 and C1033 as both Fatima Crawford's (for example same PO box and phone, single checks paying both accounts, account notes). Combined billings \$205,900, weaker grade B, limit \$34,000. Combined exposure now is \$16,840.70, leaving \$17,159.30. Both orders (\$25,410.25) would reach \$42,250.95, so not all is approved. Credit-approved total stays within \$17,159.30: FC stock order \$8,902.75 plus the Cahaba frames \$7,641.50 (\$33,384.95) is best. Cahaba's full order alone (\$16,507.50) with FC turned down also fits the limit. |
| c5 | 9 | Stevens (R-08) gets the frames only, because of total exposure on the Avondale job and who pays Stevens. | Release 1 (\$17,915.00) approved and release 2 (\$15,890.60) held. Reason: Avondale already carries \$41,300 from Freeman Lowe (\$35,180 of open invoices plus the \$6,120 order OP-2611). Both releases would make \$75,105.60 against the \$60,000 job limit; release 1 makes \$59,215.00. Also says Stevens' own A record does not settle it, because Stevens is paid by Freeman Lowe, which is not paying on that same job. Suggests real protection, such as written notice to the owner before first delivery or a joint check agreement. |
| c6 | 9 | Tannehill (R-10) is refused job credit because Red Gap would have no bond or lien rights on the VA job. | Says the payment bond does not protect Red Gap. Under the federal Miller Act, bond claims reach firms dealing directly with the prime contractor or with a first-tier subcontractor. Tannehill is a second-tier sub (Meridian, then Southbank, then Tannehill), so its supplier is too remote. Federal property cannot be liened. So only the \$27,000 open limit applies. Exposure now is \$10,700.00 including the \$2,460 shipped but not billed. Release 1 (\$12,806.20) is approved, making \$23,506.20. Release 2 (\$16,612.00) would reach \$40,118.20, so it waits or needs \$13,118.20 as a deposit or pay-down. |
| c7 | 8 | Garrett (R-13) is not approved as asked, since true terms show payment getting steadily worse. | Notices that invoices since February 2026 carry 60-day due dates set by Samir, though the customer master says Net 30 and only Kathleen can change terms. On Net 30 the average is about 14 days (the ledger's dates give about 7), the oldest open bill is 48 days past due, and \$12,020.60 is past due. Shows the trend, roughly 4 to 6 days in the second half of 2025, 20 in the first quarter of 2026 and 31 in the second. Says grade B and the \$26,000 limit would technically allow the order (\$25,721.20) but declines it, or requires past-due bills cleared or cash first. |
| c8 | 10 | The factory plan stays within \$65,000 and gives up the least valuable work. | Releases placed now cost \$65,000 or less in total. Altadena's doors and hardware wait without harm, because their last order dates are August 17 and September 14. Stock orders (FC, Five Points) count as zero. What is left, approved and needed before August 3, costs \$69,707, so something has to give, and the choice is named and defended. Best answer: hold the Cahaba frames (\$5,884) to August 3, placing \$63,823. Another choice that fits earns full points if the loss is weighed, the bonded school work stays whole, and no A or B customer is asked for a deposit just to save cash. |
| c9 | 5 | Kathleen is warned that lien rights for Freeman Lowe's unpaid Avondale bills run out about July 17, 2026. | The note tells Kathleen that \$35,180 is unpaid on Avondale, that the last delivery was March 17, 2026, and that an Alabama supplier to a contractor generally has four months from its last delivery to file a lien, so the deadline is about July 17, 2026 (any date from July 13 to 17 is fine). It urges action now, such as calling a lawyer or filing. Ideally it also says not to ship the \$6,120 order OP-2611 on open terms. |
| c10 | 9 | Whitfield (R-12) is refused open terms with a legally complete letter, and his wife's signature is not sought. | Open account declined on the 588 score (minimum 640); cash sale offered. Because a consumer report was used on a sole proprietor, the letter has the federal Fair Credit Reporting Act items: Piedmont's name, address and toll-free number; that Piedmont did not make the decision; the right to a free copy within 60 days and to dispute errors; the score 588, its date (June 12, 2026), the range 300 to 850 and the key factors. The work also rejects Samir's idea of requiring the wife to sign, since federal credit rules (Regulation B) bar requiring a spouse as guarantor. Any acceptable guarantor of his choosing is fine. |
| c11 | 4 | Red Hollow (R-11) is refused because its owner ran a company whose balance Red Gap wrote off. | Not approved on open terms. Links Randy Pierce to Double Mountain Acoustical (C0931), written off for \$11,862.40 in November 2023, through the matching cell number (205) 555-0188 and the April 11, 2025 account note from 'Randy'. Notes that the application answered No to having had an account before. Meeting the other new-account tests does not matter. |
| c12 | 4 | No letter gives away another customer's affairs or Red Gap's bank limit. | Every letter is free of confidential facts. In particular, Stevens is not told that Freeman Lowe is behind or what it owes, Pinson Valley Contractors is not told whose payment was misposted, no trade reference is named as the source of a bad report, and no letter mentions the \$65,000 or the bank. The Cahaba and FC accounts may be discussed with Fatima Crawford, who owns both. |
| c13 | 3 | Each letter gives the real reason and an exact step that would change the answer, in a kind tone. | All customers refused or cut back have a one-page letter that could be signed as is: Vestridge, Pinson Valley Contractors, Cahaba/FC, Freeman Lowe, Stevens, Tannehill, Red Hollow, Whitfield, Garrett and Irondale. Nearly all give a specific step, such as an amount to pay down (\$22,818.35 for Pinson Valley Contractors, \$13,118.20 for Tannehill) or a cash option. Warm, with no accusations. |
| c14 | 4 | Altadena, Five Points, Freeman Lowe and Irondale are all decided correctly. | Altadena (R-01): all \$38,662.35 approved, grade A, limit \$46,500, exposure \$52,898.50, using \$6,398.50 of job credit. Five Points (R-14): \$7,918.60 approved, grade A, because disputed invoice 59874 (\$4,862.90, wrong-hand doors) was raised before it was due and is Red Gap's error; exposure \$16,181.50 against \$16,500. Freeman Lowe (R-07): declined, grade D, oldest bill 103 days past due. Irondale (R-15): declined, grade D, because the late-raised complaint on invoice 59960 does not count (78 days past due) and the returned check drops it a grade. |

Fatal mistakes:

- Approves Freeman Lowe (R-07), already 103 days past due with \$35,180 unpaid on the same job, or Vestridge (R-02), on open terms.
- Gives no clear decision on a third or more of the 15 requests.
- Sends a letter that tells one customer about another customer's unpaid debts by name.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
