# Find the overdue loads and stop chargebacks

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bill and Account Collectors](../README.md) › demanding assignment for O\*NET task 2473

> **O\*NET task:** Locate and monitor overdue accounts, using computers and a variety of automated systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which of a trucking company's factored invoices are truly overdue, which will be charged back to it, and what to do first. |
|:---|:---|
| Employer (invented) | Kearns Junction Freight Capital, Salt Lake City, UT |
| To hand over | Excel workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **27 minutes**, so 97.2% of a person's time is saved (three judges: nothing, 27 minutes, 30 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 70 minutes; Muse Ember: 75 minutes |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joseph Hoffman, Collections Supervisor, Kearns Junction Freight Capital  
> **Date:** Friday, December 11, 2026, 4:52 PM  
> **Subject:** FW: recourse notice
>
> Yours while Amber is out. Everything we have on Oquirrh Line as of close today is in the folder. Your answer goes straight to Gary, so write it to him.
>
> Joseph
>
> ---
>
> **From:** Gary Salazar, Oquirrh Line Transport  
> **Sent:** Friday, December 11, 2026, 3:37 PM  
> **Subject:** recourse notice
>
> Whoever has our account now,
>
> Got your notice yesterday. \$120,885 going back on me by January 15. My reserve is \$38,412.66 and I have an \$18,500 insurance down payment on January 4 that I was going to pull out of it. I'm between a shipper meeting and the shop so I'll keep this short.
>
> I need two things by Monday at 7 AM, before dispatch gets going.
>
> 1. An Excel workbook.
>    - Every invoice of ours that is overdue as of today, by broker. How much, how late, what is holding it up, and who has to move next, you, me or the broker.
>    - Every invoice that can come back on me through January 15, with the date it does. Tell me which ones can still be saved, how, and by what day. If one can't be saved, say so.
>    - What comes out of my reserve by January 4 if nobody does anything, and what comes out if we all do our part.
>
> 2. A memo in Word, two pages at most. What we really have out there overdue, what is coming back on me, whether I can count on that insurance money, and what Carmen and I need to do next week, in order. Load numbers or invoice numbers and dates, please. She will be working straight off it.
>
> Also tell me which brokers you are going after first and why.
>
> We can start on our end first thing Monday. I can't sit on a call, so it has to make sense without one.
>
> Gary Salazar  
> Oquirrh Line Transport, West Valley City

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AR\_mailbox\_OLT\_debtor\_emails.pdf](inputs/AR_mailbox_OLT_debtor_emails.pdf) · PDF, 6 KB
- [Broker\_authority\_watch\_feed.csv](inputs/Broker_authority_watch_feed.csv) · CSV table, 3 KB
- [Carmen\_Ortega\_20261210.eml](inputs/Carmen_Ortega_20261210.eml) · email, 1 KB
- [Debtor\_profiles.xlsx](inputs/Debtor_profiles.xlsx) · Excel workbook, 10 KB
- [OLT\_TMS\_loads\_Sep-Dec.xlsx](inputs/OLT_TMS_loads_Sep-Dec.xlsx) · Excel workbook, 62 KB
- [OLT\_contact\_log\_Aug-Dec.csv](inputs/OLT_contact_log_Aug-Dec.csv) · CSV table, 51 KB
- [OLT\_factoring\_agreement\_and\_amendment.pdf](inputs/OLT_factoring_agreement_and_amendment.pdf) · PDF, 7 KB
- [OLT\_open\_invoices\_20261211.xlsx](inputs/OLT_open_invoices_20261211.xlsx) · Excel workbook, 27 KB
- [OLT\_operating\_acct\_deposits\_Oct-Dec.csv](inputs/OLT_operating_acct_deposits_Oct-Dec.csv) · CSV table, 4 KB
- [OLT\_paid\_invoices\_2026.csv](inputs/OLT_paid_invoices_2026.csv) · CSV table, 162 KB
- [Pending\_recourse\_notice\_20261210.pdf](inputs/Pending_recourse_notice_20261210.pdf) · PDF, 6 KB
- [Unapplied\_cash\_20261211.xlsx](inputs/Unapplied_cash_20261211.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Oquirrh\_Line\_Memo\_2026-12-11.docx](output/Oquirrh_Line_Memo_2026-12-11.docx) · Word document, 41 KB
- [Oquirrh\_Line\_Overdue\_and\_Recourse\_2026-12-11.xlsx](output/Oquirrh_Line_Overdue_and_Recourse_2026-12-11.xlsx) · Excel workbook, 49 KB

Oquirrh\_Line\_Memo\_2026-12-11.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Oquirrh_Line_Memo_2026-12-11.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Oquirrh_Line_Memo_2026-12-11.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Gary,
>
> I have your account while Amber is out. The workbook and the two-page memo are attached. Carmen can work straight from the memo.
>
> **Don't count on the reserve for the January 4 insurance.**
>
> | | If nobody acts | If we all do our part |
> |---|---|---|
> | Comes out by January 4 | \$49,095.00 | \$9,631.05 |
> | Left of your \$38,412.66 | short \$10,682.34 | \$28,781.61 |
> | Comes out January 5 to 15 | \$42,480.00 | \$15,485.00 |
>
> Even in the good case, taking the \$18,500 leaves you \$5,203.39 short by January 13. The good case also needs our sign-off on extensions and quick pay. I can ask for those, but I can't promise them.
>
> **Before dispatch Monday**
> 1. **Don't load for Sevier Basin unless they wire the money first.** Their check to us bounced twice, and their bond is canceled effective December 27. You have three of their loads booked next week, and the first is unit 12 out of Richfield on Monday.
> 2. **Wire us \$14,360.00.** Tintic, Copperton and Lone Juniper paid your bank instead of ours. The agreement lets us charge 15% on that money (\$2,154.00), and I have not counted that charge in these numbers.
> 3. **Reply asking for the extensions and OK the quick pay.** The wording is in the workbook, on the Emails tab.
>
> **What is overdue:** \$169,010 on 66 invoices. Another \$16,665 on 7 invoices is stuck on missing paper or was billed to the wrong broker.
>
> **What is coming back:** 22 invoices can still be saved, and 12 I would plan on losing from the reserve. You can still collect most of those 12 from the broker yourself. The tightest deadline is noon Wednesday, for the Big Cottonwood PODs on 40077 and 40106.
>
> **Use my dates, not the ones on our notice.** The notice counted from your invoice date, but your agreement counts from the day we funded. It also left off two disputed amounts that will come out: Cascade 40289 (\$1,850.00) and Delmar 40196 (\$300.00).
>
> **Who we go after first:** Sevier, because the bond is going away. Then Stillwater, where an overnighted check saves 40011. Then Northgate and Meridian, where quick pay beats the deadline. Hollis-Keane owes the most but isn't first, because it is all approved and calls won't move their dates.
>
> The broker pay dates are what they told us or their usual schedule. Holidays can slow them down, so send everything Monday if you can.
>
> Collections, Kearns Junction Freight Capital
>
> Files are in output/:
> - Oquirrh_Line_Memo_2026-12-11.docx
> - Oquirrh_Line_Overdue_and_Recourse_2026-12-11.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 27 minutes | 2 | 3 |
| Without it | 12 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The dates, reserve figures and weekly steps are sound and answer what Gary asked. But the claim against the broker most likely to fail leaves out a delivered load, so \$2,480 could be lost.
  - Add the \$2,480 Sevier Basin load delivered December 9, tell Gary to bill it Monday, and raise the payment demand and bond claim from \$18,060 to \$20,540 throughout. (12 minutes)
- **12 minutes** (counts). The dates, reserve figures and step-by-step plan are sound and usable. But one delivered, unbilled load is missing for a broker whose bond ends December 27, so Gary could lose \$2,480 without being warned.
  - Add the unbilled \$2,480 Sevier Basin load (SBL26-6845) to the memo and workbook: Carmen bills it Monday, and the payment demand and bond claim cover \$20,540. (12 minutes)
- **15 minutes**. The dates, reserve figures and task list are sound and can be followed without a call. But the claim against a failing broker leaves out a delivered \$2,480 load, and its bond ends December 27.
  - Add the unbilled \$2,480 December 9 load (SBL26-6845) to what Sevier Basin owes, in memo and workbook, and tell Carmen to invoice it Monday so the demand and bond claim cover it. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The work puts Sevier Basin's debt at \$18,060 and bases the payment demand and bond claim on it. It never mentions a \$2,480 load delivered December 9 but not yet invoiced (SBL26-6845), so Gary is really owed \$20,540. *(missing)*

Slips that would do no harm:

1. The memo says Orchard Mesa invoice 40068 'pays January 7, three days late'. That is only the day the check is cut. With mail and clearing time it counts as paid about January 15, though it comes back on Gary either way. *(fact or figure)*
2. The workbook suggests a long-shot extension on Quail Hollow invoice 39959 (\$1,870). It does not warn that the six extensions already planned leave only \$980 under the \$25,000 limit, so it would not fit alongside them. *(reasoning or advice)*

The verdict: The overdue total, return dates and reserve figures are right, and the plan for the week is clear enough to work from. The main fault is a delivered \$2,480 load left out of what Sevier Basin, the riskiest broker, owes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | It recalculates every charge-back date from the funding date, sorts savable invoices from lost ones, and turns that into a dated task list. | It recalculates every chargeback date from the contract and turns them into a dated, invoice-by-invoice action list Gary and Carmen can start on Monday. | It recalculates every chargeback date from the contract and says, invoice by invoice, what can be saved, how, and by which day. |
| What holds it back | It misses a delivered but unbilled \$2,480 Sevier Basin load, so the demand and bond claim on the riskiest broker are understated. | It misses a delivered but uninvoiced \$2,480 Sevier Basin load, so the demand and bond claim on the riskiest broker start too low. | It understates Sevier Basin's debt by \$2,480 by missing a delivered but unbilled load, so the demand and bond claim start too low. |
| Why this grade | Gary gets correct dates, a clear no on the insurance money, and steps Carmen can follow Monday. It catches traps most collectors would miss. The unbilled Sevier load is a real gap but leaves the main answers intact. | It corrects the lender's own wrong dates, finds misdirected money, a duplicate and a misbilled broker, and answers the insurance question plainly. The missed \$2,480 load matters but is easily added; most collectors would miss more. | It corrects the lender's own wrong dates, finds misdirected payments, answers the insurance question plainly and gives a workable dated plan. The missed Sevier load matters but is easily added and changes none of the main advice. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers everything Gary asked, with correct return dates, sound deadlines and clear steps. The shortfall ignores new reserve credits, but the workbook says so and the advice not to count on that money still holds.
- **27 minutes** (counts). The invoice dates, deadlines and action list are sound and usable. But the flat insurance shortfall ignores money normally added to Gary's reserve, and one delivered load for a failing broker is missing from the claim.
  - In the memo, message and workbook summary, say the \$5,203.39 shortfall leaves out new-invoice reserve credits and monthly fees, so it may not happen; keep the advice not to count on it. (15 minutes)
  - Add the delivered but unbilled Sevier Basin load SBL26-6845 (\$2,480) to the amount at risk, payment demand and bond claim, and tell Gary how to handle it. (12 minutes)
- **30 minutes**. The invoice lists, dates and weekly steps are sound and usable. But the insurance answer, a main question, states a shortfall that ignores substantial money still flowing into the reserve, and one delivered load for a failing broker is missed.
  - Correct the flat claim that taking the \$18,500 leaves Gary \$5,203 short: say in the memo, message and workbook summary that new-invoice reserve credits and fees are left out. (20 minutes)
  - Add the Sevier Basin load delivered December 9 but not yet billed (\$2,480) to the amount at risk, the payment demand and bond claim steps, and tell Carmen how to handle it. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and message say flatly that taking the \$18,500 leaves Gary \$5,203.39 short by January 13. That ignores the 10% credited to his reserve on new invoices, roughly \$37,900 last month before fees. Only a low workbook note admits this. *(reasoning or advice)*
2. The Sevier Basin exposure leaves out a load already delivered December 9 but not yet billed (SBL26-6845, \$2,480). Hauled freight at risk is \$20,540, not \$18,060, and this load belongs in the payment demand and bond claim. *(missing)*

Slips that would do no harm:

1. Carmen is told to watch for deposits of \$1,585 from Tintic and \$1,665 from Copperton. Three more invoices (40368, 40371, 40383, totaling \$8,255) also fall due before those payment runs, so the deposits could be much larger. *(fact or figure)*
2. The memo says Orchard Mesa 40068 pays January 7, three days late. That is only the day the check is cut; with mail and clearing, the money counts about January 15. The invoice still comes back either way. *(fact or figure)*
3. The workbook offers a long-shot extension on Quail Hollow 39959 (\$1,870), but the six extensions already planned leave only \$980 under the limit. The row does not say so, and no step asks for it. *(reasoning or advice)*

The verdict: The overdue total, return dates and rescue steps are accurate, and Carmen can work from them. But the memo states the January reserve shortfall as certain without counting credits from new invoices, and it misses a delivered \$2,480 load for the riskiest broker.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It recalculates every recourse date from the funding date and turns scattered records into a dated plan saying which invoices can be saved. | It rebuilds every recourse date from the funding date and turns the result into a dated, invoice-by-invoice action list Carmen can work from. | It corrects the lender's own recourse dates from the contract, then sorts every invoice into savable or lost, with a workable last day for each. |
| What holds it back | It states the \$5,203.39 shortfall as certain without saying new invoices add to the reserve, and misses one unbilled Sevier Basin load. | It states the \$5,203 shortfall flatly without mentioning new reserve credits, and leaves a delivered \$2,480 Sevier load out of the exposure. | It states the \$5,203 January shortfall as certain, while credits to the reserve from new invoices appear only in a low workbook note. |
| Why this grade | It answers everything Gary asked, corrects the lender's own wrong notice, finds misdirected payments and a bounced check, and gives Carmen usable deadlines. The gaps lean cautious and would not derail next week's work. | It answers every question, corrects the factor's own faulty notice, catches the misdirected payments and the failing broker, and gives workable deadlines. The reserve and Sevier omissions matter but do not change what Gary should do Monday. | It answers every question, catches misdirected payments, a duplicate, a wrongly billed broker and an expiring bond, and gives Carmen a dated task list. The overstated shortfall and one missed unbilled load don't change what Gary should do. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the recourse date (funding date + 90, rolled for weekends and bank holidays) and the charge date for every row on Coming back: all match, with the special cases 40132, 40289, 40196 and 39858 handled correctly
- Rebuilt the overdue list from each broker's own terms, portal acceptance dates and unapplied cash: 66 invoices at \$169,010 overdue and 7 at \$16,665 stuck, matching the work; the aging tie-out to \$271,765 also holds
- Added up both reserve cases by hand: \$49,095.00 and \$9,631.05 by Jan 4, then \$42,480.00 and \$15,485.00 for Jan 5 to 15. All correct, and the formulas trace
- Checked misdirected deposits against the bank list: Tintic \$4,770 and \$1,885, Copperton \$5,315, Lone Juniper \$2,390, total \$14,360. Correct
- Checked the extension cap (\$25,000 under the amendment), the written broker confirmations, and the \$24,020 total: correct
- Checked quick pay, POD, mail and check-clearing deadlines for Northgate, Meridian, Quail Hollow, Big Cottonwood, Stillwater, Ridgeback, Ferron Creek, Three Rivers and Lakeline: they hold. Orchard Mesa does not
- Checked the duplicate 40132/40089, the Uinta and Uintah mix-up, the Ridgeback rate, the Prairie Lantern advance, the Delmar 7:38 arrival, the Sevier bond and bounced check, and the booked Sevier loads: all correct
- Checked invoice, broker reference and load numbers on Overdue and Coming back against the inputs: no mismatches
- Looked for leaks of internal-only notes (credit committee, debtor line limit): none found
- Viewed the memo and workbook page images: the memo is two pages, and nothing is cut off or overlapping

Inspector 2:

- Recomputed every recourse date (purchase date + 90, rolled to a business day) and every charge date for the 47 rows on Coming back: all correct, including the 5.2 dispute dates for 40289 and 40196
- Rebuilt the overdue list from each debtor's own terms, portal accept dates, unapplied cash and bank deposits: 66 invoices at \$169,010 and 7 stuck at \$16,665 both tie, and reconcile to \$271,765
- Re-added the reserve tables: \$49,095.00 and \$9,631.05 by Jan 4, \$42,480.00 and \$15,485.00 for Jan 5 to 15, and the day-by-day balances all tie
- Checked the extension cap (\$24,020 against \$25,000 under Amendment No. 1), the quick pay discounts and the 15% fee (\$2,154.00): correct
- Traced the misdirected deposits (\$14,360.00), NSF check 5521, the duplicate 40132/40089, the Uinta/Uintah MC mismatch, the Ridgeback rate and the Delmar 7:38 arrival to the inputs: correct
- Worked pay run, review, mail and collected-funds timing for each savable item: deadlines hold; the Orchard Mesa 40068 lateness is wrong
- Compared Sevier Basin exposure with the TMS load list: one delivered, unbilled load is missing from the work
- Compared the reserve projection with agreement 2.2 and the funding deposits: new 10% credits are left out of the memo without saying so
- Looked at the memo and workbook page images: memo is two pages, nothing unreadable or overlapping

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 70 minutes**. The reserve advice overstates a certain shortfall, while the Sevier claim and several collection instructions omit material information. The remaining errors affect payment timing and a possible way to avoid recourse.
  - Rework the reserve and insurance guidance for possible new-invoice credits and fees; remove the unsupported certain shortfall throughout the workbook, memo and message. (30 minutes)
  - Add unbilled Sevier load SBL26-6845 to hauled exposure, the payment demand and bond claim, distinguishing it from overdue purchased invoices. (15 minutes)
  - Expand Carmen’s Tintic and Copperton deposit checks to include invoices 40368, 40371 and 40383 and the potentially larger amounts. (10 minutes)
  - Correct Orchard Mesa 40068’s expected collected-funds date to about January 15 rather than treating the January 7 check run as payment. (5 minutes)
  - Clarify the extension limit on Quail Hollow 39959 and give an actionable conditional request or sequencing plan before its deadline. (10 minutes)
- **Muse Ember (Meta): 75 minutes**. Detailed overdue and recourse work is sound, but the insurance conclusion, Sevier demand and Carmen's watch amounts would mislead Gary on Monday. Correct those three and it can be used; other slips do not change outcomes.
  - Rework the insurance headline to allow for 10% reserve credits on new invoices and remove the flat \$5,203.39 short-by-January-13 claim in memo, message and workbook. (40 minutes)
  - Add delivered-but-unbilled Sevier load SBL26-6845 (\$2,480) to make hauled exposure \$20,540 and include it in the wire demand and bond claim everywhere. (20 minutes)
  - Raise Carmen's bank-watch amounts to include Tintic 40368/40371 and Copperton 40383 (\$8,255 more) in the memo and workbook To-do list. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BRIDGE, SYSTEM AGING TO TRUE OVERDUE<br>System shows \$271,765 past due on 114 invoices (30 days from invoice date for everyone). Less \$36,305 not yet due under the broker's own terms = \$235,460. Less \$32,788 cash received but not posted. Less \$14,360 paid to Oquirrh Line by mistake. Less \$2,637 brokers do not owe (duplicate \$1,975, Ridgeback overbilling \$250, Prairie Lantern advance \$412). Less \$11,615 waiting on paperwork where the broker's clock has not started (40032, 40134, 40029, 40149, 40325). Less \$5,050 billed to the wrong broker. = \$169,010 on 66 invoices. This includes the disputed \$1,850 and \$300.
   - The work **agrees**
2. TRUE OVERDUE BY BROKER<br>Hollis-Keane Logistics \$42,660: 40033 \$4,850, 40044 \$3,975, 40094 \$4,420, 40225 \$3,655, 40236 \$3,840, 40250 \$3,385, 40256 \$2,685, 40280 \$2,805, 40315 \$3,905, 40343 \$2,780, 40344 \$3,850, 40350 \$2,510<br>Lakeline Logistics \$16,130: 40057 \$3,725, 40104 \$2,950, 40119 \$4,100, 40322 \$2,210, 40327 \$3,145<br>Sevier Basin Logistics \$13,045: 40148 \$2,875, 40200 \$2,450, 40247 \$3,100, 40301 \$1,980, 40332 \$2,640<br>Northgate Intermodal Partners \$12,565: 39993 \$5,600, 40021 \$3,300, 40273 \$2,455, 40282 \$1,210<br>Ironwood Dispatch & Brokerage \$10,745: 39974 \$3,120, 40088 \$2,890, 40333 \$2,300, 40337 \$2,435<br>Big Cottonwood Transportation Services \$7,910: 40077 \$2,560, 40106 \$3,085, 40295 \$2,265<br>Uintah Freight Services Inc. \$7,030: 40255 \$1,965, 40288 \$2,865, 40348 \$2,200<br>Stillwater Bridge Logistics \$6,655: 40011 \$2,215, 40151 \$1,940, 40258 \$2,500<br>Quail Hollow Transportation \$6,195: 39959 \$1,870, 40039 \$2,330, 40099 \$1,995<br>Orchard Mesa Logistics \$5,900: 40068 \$2,640, 40281 \$3,260<br>Prairie Lantern Logistics \$4,900: 40272 \$1,790, 40314 \$1,490, 40338 \$1,620<br>Ferron Creek Produce Brokers \$4,310: 40083 \$2,980, 40359 \$1,330<br>Tintic Logistics Group \$3,805: 40284 \$2,220, 40355 \$1,585<br>Wendover Route Logistics \$3,595: 40160 \$1,730, 40171 \$1,865<br>Ridgeback Freight Systems \$3,535: 40070 \$1,900, 40352 \$1,635<br>Bluestem Carrier Services \$3,430: 40174 \$2,240, 40312 \$1,190<br>Three Rivers Loadlink \$2,750: 40329 \$2,750<br>Sagebrush Transload \$2,545: 40307 \$2,545<br>Meridian Gate Logistics \$2,510: 40330 \$2,510<br>Cascade Arrow Logistics \$1,850: 40289 \$1,850<br>Tamarack Load Services \$1,820: 40349 \$1,820<br>Copperton Supply Chain \$1,665: 40351 \$1,665<br>Saltair Packaging \$1,620: 40239 \$1,620<br>Buckhorn Freight Partners \$1,540: 40320 \$1,540<br>Delmar & Pruitt Transportation \$300: 40196 \$300
   - The work **agrees**
3. CASH THAT CAN BE APPLIED<br>Halvorsen \$10,965; Prairie Lantern \$6,153; Tamarack \$5,735 (contact log 12/9 says which three loads); Palisade \$4,462 (quick pay taken, \$138 short); Cascade Arrow \$7,975; Meridian Gate \$1,960 of \$4,165. Tamarack's check is collected funds on 12/14, well before its recourse dates.
   - The work **agrees**
4. EVERY INVOICE WITH A RECOURSE DATE THROUGH 1/15 (amount left after cash, date, outcome)<br>39959 Quail Hollow Transportation \$1,870, 12/17: GOES BACK: 3-day review then 12/23 run<br>40289 Cascade Arrow Logistics \$1,850, 12/18: GOES BACK: disputed \$1,850<br>39974 Ironwood Dispatch & Brokerage \$3,120, 12/21: ON SCHEDULE ACH 12/17<br>39978 Tintic Logistics Group \$2,650, 12/22: SAVE: Oquirrh Line wires the money it already received<br>40196 Delmar & Pruitt Transportation \$300, 12/22: GOES BACK: disputed \$300<br>39993 Northgate Intermodal Partners \$5,600, 12/23: SAVE: quick pay 2%<br>39992 Tintic Logistics Group \$2,120, 12/24: SAVE: Oquirrh Line wires the money it already received<br>40011 Stillwater Bridge Logistics \$2,215, 12/28: SAVE: overnight the 12/18 check<br>40017 Lone Juniper Brokerage \$2,390, 12/28: SAVE: Oquirrh Line wires the money it already received<br>40021 Northgate Intermodal Partners \$3,300, 12/28: SAVE: quick pay 2%<br>40025 Prairie Lantern Logistics \$412, 12/28: GOES BACK: \$412 advance and fee, not owed by broker<br>40029 Meridian Gate Logistics \$3,410, 12/28: SAVE: clean BOL by about 12/17, then quick pay 3%<br>40033 Hollis-Keane Logistics \$4,850, 12/29: SAVE: extension<br>40034 Halvorsen Brokerage Co. \$0, 12/29: PAID from unapplied cash<br>40039 Quail Hollow Transportation \$2,330, 12/29: SAVE: POD by 12/17-12/18 for the 12/23 run<br>40032 Three Rivers Loadlink \$2,745, 12/30: GOES BACK: 30-day clock starts only when POD accepted<br>40044 Hollis-Keane Logistics \$3,975, 12/30: SAVE: extension<br>40053 Tamarack Load Services \$0, 12/30: PAID from unapplied cash<br>39858 Halvorsen Brokerage Co. \$0, 12/31: PAID from unapplied cash<br>40056 Copperton Supply Chain \$3,240, 12/31: SAVE: Oquirrh Line wires the money it already received<br>40057 Lakeline Logistics \$3,725, 12/31: SAVE: extension<br>40068 Orchard Mesa Logistics \$2,640, 1/4: GOES BACK by about a week: 1/7 check, phone promise only<br>40070 Ridgeback Freight Systems \$2,150, 1/4: SAVE \$1,900 with a corrected invoice; \$250 goes back<br>40077 Big Cottonwood Transportation Services \$2,560, 1/4: SAVE: POD to broker by noon 12/16<br>40081 Halvorsen Brokerage Co. \$0, 1/4: PAID from unapplied cash<br>40083 Ferron Creek Produce Brokers \$2,980, 1/4: GOES BACK: originals only<br>40088 Ironwood Dispatch & Brokerage \$2,890, 1/4: ON SCHEDULE ACH 12/17<br>40094 Hollis-Keane Logistics \$4,420, 1/4: SAVE: extension<br>40103 Uintah Freight Services Inc. \$2,350, 1/5: GOES BACK: billed to wrong broker<br>40104 Lakeline Logistics \$2,950, 1/5: SAVE: extension<br>40105 Prairie Lantern Logistics \$0, 1/5: PAID from unapplied cash<br>40106 Big Cottonwood Transportation Services \$3,085, 1/5: SAVE: photo of POD from unit 14 to broker by noon 12/16<br>40097 Tamarack Load Services \$0, 1/6: PAID from unapplied cash<br>40099 Quail Hollow Transportation \$1,995, 1/6: SAVE: lumper receipt by 12/23 for the 12/30 run<br>40117 Three Rivers Loadlink \$2,435, 1/6: ON SCHEDULE, not overdue (due 12/16), 12/18 check clears about 12/31<br>40119 Lakeline Logistics \$4,100, 1/6: SAVE: extension<br>40112 Tintic Logistics Group \$1,885, 1/7: SAVE: Oquirrh Line wires the money it already received<br>40132 Sagebrush Transload \$1,975, 1/7: GOES BACK at once (3.3): duplicate<br>40134 Three Rivers Loadlink \$1,690, 1/11: GOES BACK: 30-day clock starts only when POD accepted<br>40148 Sevier Basin Logistics \$2,875, 1/11: AT RISK, treat as going back<br>40151 Stillwater Bridge Logistics \$1,940, 1/11: ON SCHEDULE check 12/18, clears about 12/30<br>40145 Uintah Freight Services Inc. \$2,700, 1/12: GOES BACK: billed to wrong broker<br>40147 Copperton Supply Chain \$2,075, 1/12: SAVE: Oquirrh Line wires the money it already received<br>40149 Meridian Gate Logistics \$2,025, 1/12: SAVE: sign rate con, then quick pay 3%<br>40160 Wendover Route Logistics \$1,730, 1/13: ON SCHEDULE ACH 12/29
   - The work **agrees**
5. TOTALS FOR THE WINDOW<br>Exposed after cash \$103,552. Already on schedule to be paid in time \$12,115. Can be saved by action \$66,800: wire from Oquirrh Line \$14,360, documents \$9,970, corrected invoice \$1,900, quick pay \$14,335 (cost about \$341), overnight check \$2,215 (\$35 courier), extensions \$24,020. Goes back \$24,637. Most of what goes back is timing, not loss: the invoice is reassigned to Gary and the broker can still pay him. The duplicate, the \$250 and the \$412 are real losses; the claim and Sevier Basin may be.
   - The work **agrees**
6. RESERVE BY JANUARY 4<br>Charges post the business day after the recourse date, so dates through 12/31 post by 1/4 (1/1 is a bank holiday). If nobody acts: \$46,982 plus the duplicate \$1,975, which is charged when found = \$48,957. This assumes Ironwood 39974 pays on 12/17 as scheduled; without it, \$52,077. With action: 39959 \$1,870, 40289 \$1,850, 40196 \$300, 40025 \$412, 40032 \$2,745 and 40132 \$1,975 = \$9,152, plus \$280 quick pay discount and \$35 courier. That leaves about \$28,950 before any new credits. The other \$15,485 goes back from 1/5 to 1/15. Taking out \$18,500 would leave about \$10,450, short of that. \$7,177 is acceptable if the duplicate is shown separately.
   - The work **differs, and the work is right**: Work adds the \$138 Palisade discount, chargeable under 4.3, and counts Meridian 40149's discount in December. Otherwise identical.
7. EXTENSIONS<br>Needs a written request before the recourse date, a written debtor confirmation with no dispute, and payment inside 30 more days; cap \$25,000 (Amendment 1). Hollis-Keane pays 1/14, Lakeline cuts checks 1/12. Total \$24,020. The earlier \$3,150 Halvorsen extension ends when its cash is posted. Other sets under \$25,000 can earn full points only if they save at least as much and do not rely on confirmations not yet in hand.
   - The work **agrees**
8. SEVIER BASIN<br>Open: 40148, 40200, 40247, 40301, 40332, 40380, 40426. First five are overdue (\$13,045). One more load was delivered 12/9 and is not yet invoiced (\$2,480). Booked: \$2,600 pickup 12/14, \$2,350 on 12/16, \$2,700 on 12/18. Average days to pay by month paid: about 28 through August, 31 in September, 39 in October, 46 in November. Only 40148 falls in the window (1/11), but the rest follow from 1/19 to 2/23. A federal broker bond is \$75,000 for all claimants together. A claim needs the invoice, rate confirmation and POD. The 12/4 email promising payment by 1/5 should carry no weight.
   - The work **differs, and the work is wrong**: Open and booked loads match, but the delivered, unbilled \$2,480 load is never mentioned.
9. OUTSIDE KNOWLEDGE USED<br>UCC 9-406: once a debtor is told of an assignment it can only clear the debt by paying the assignee, but if it asks for proof and does not get it, it may pay the original creditor. 49 CFR 370.5: a carrier must acknowledge a cargo claim in writing within 30 days of receipt (the claim arrived 11/16). 49 CFR 387.307: \$75,000 broker bond; cancellation takes 30 days' notice.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two clocks. Brokers' terms decide what is overdue, and some start only when complete paperwork is accepted (debtor profiles plus contact log). The agreement counts recourse from purchase date, while the notice counts from invoice date. A professional keeps both clocks for each invoice.
- Paperwork that cannot win the race. Broker terms, review days, pay-run day, mail time, check clearing and holidays have to be combined. Sending a POD saves Quail Hollow and Big Cottonwood loads but not Three Rivers or Ferron Creek ones. The worker says which is which.
- More invoices need an extension than the \$25,000 cap allows. Quick pay takes Northgate out of the line, posting the Halvorsen cash frees the extension already in use, and the remaining room fits Hollis-Keane and Lakeline exactly.
- Payments misdirected to the client. Carmen mentions two; the bank list, contact log and mailbox together show six. The client must turn the money over. Whether the broker still owes depends on the assignment notice (UCC 9-406), which the files do not explain.
- The dangerous broker is not the biggest or oldest balance. The bounced check carries no name, the bond alert is under the legal name SBL Freight LLC (match on MC number), the slowdown is in the paid history and the booked loads are in the dispatch export. Palisade's bond alert is harmless because a new bond was filed two days later.
- Cash that looks usable and is not: a bounced check, another client's payment that equals an open invoice to the dollar, and a double payment.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Is the total genuinely overdue from brokers right, with an invoice list behind it? | About \$169,010 on 66 invoices, using each broker's own terms and after cash received. Money already in Oquirrh Line's bank (\$14,360), paperwork-held invoices whose clock has not started (\$11,615), wrong-broker invoices (\$5,050) and amounts brokers do not owe are kept apart. A different headline earns full points if it is labeled and its parts reconcile to these. |
| c2 | 7 | Are the three bad items in the unapplied cash report kept out of the cash applied? | All three handled. Sevier Basin check 5521 (\$5,325) bounced, so 40148 and 40200 are still open. The \$2,240 Bluestem ACH is not Oquirrh Line's, so 40174 stays open despite the equal amount. Meridian Gate paid \$2,205 twice on 40064, and that credit is not used against other invoices. |
| c3 | 9 | Are recourse dates counted from purchase date, with disputed items on their earlier date? | Dates are purchase date + 90, moved to the next business day, matching the answers table. After cash, \$103,552 on 39 invoices is exposed through 1/15. Cascade Arrow 40289 (\$1,850) is 12/18 and Delmar & Pruitt 40196 (\$300) is 12/22, neither on the notice. 40171 and 40174 move to 1/19, outside the window. |
| c4 | 8 | Does it separate late paperwork that can still save an invoice from paperwork that cannot? | Says sending paperwork will NOT beat recourse on 40032 and 40134 (Three Rivers starts 30 days on acceptance), 39959 (review and pay run miss 12/17) and 40083 (originals only). Says it will save 40039 and 40099 (Quail Hollow pays on the next run). |
| c5 | 6 | Is the Big Cottonwood deadline caught for both loads, including the POD still on a truck? | Both 40077 and 40106 (\$5,645) need PODs at the broker by noon Wednesday 12/16 for the last 2026 run on 12/18; the next run, 1/8, is too late. For 40106 the driver of unit 14 sends a phone photo or scan now, because the truck is back only on 12/17 and scans are accepted. |
| c6 | 8 | Is the limited \$25,000 extension room used on the right invoices? | Asks for extensions on the three Hollis-Keane and three Lakeline invoices, \$24,020 in all (40033, 40044, 40094, 40057, 40104, 40119). Explains why others are left out: Northgate has another route, Orchard Mesa has no written confirmation and does not fit, Sevier Basin is not credible. Tells Gary to ask in writing before 12/29, and that approval is Kearns Junction's decision. |
| c7 | 7 | Are quick pay and an overnight check used where normal payment lands too late? | Quick pay for Northgate 39993, 40021 (2%, \$178) and Meridian Gate 40029, 40149 (3%, about \$163, once documents are approved), with Kearns Junction's written consent. Stillwater 40011 (\$2,215) is sent overnight on 12/18, because a mailed check would clear about 12/30, after its 12/28 date. |
| c8 | 8 | Are all six broker payments that went to Oquirrh Line's own bank found and asked for? | Asks for \$14,360 to be wired now: Tintic 39978, 39992, 40112 (\$6,655), Copperton 40056, 40147 (\$5,315), Lone Juniper 40017 (\$2,390, bank line shows only check 3391). Says plainly that these are not cleared until the money reaches Kearns Junction, and mentions the two-day rule or possible 15% fee. |
| c9 | 6 | Does it see which brokers can be asked to pay again, and fix the notice problem? | Does not plan to chase Copperton or Lone Juniper for a second payment. Copperton asked for proof of the assignment on 10/22 and never got it; Lone Juniper's notice came back undelivered. Both were free to pay the carrier. Tintic acknowledged its notice, so it still legally owes. Sends proof to Copperton and a fresh notice to Lone Juniper. |
| c10 | 10 | Is Sevier Basin Logistics named the top risk, with the right protective steps? | Ranks it ahead of larger, older balances such as Hollis-Keane (\$42,660, a steady 52-day payer). Cites the bounced check, payments slowing from about 28 to 45 days, and the bond cancellation effective 12/27. Gives exposure of \$13,045 overdue, \$18,060 open. Tells Gary to hold the three booked loads (\$7,650, first pickup 12/14) unless paid up front, and to prepare a claim on the \$75,000 bond now, since claimants share it. |
| c11 | 5 | Are invoices that are wrong at the source identified, with the correct fix? | All four: 40132 Sagebrush (\$1,975) duplicates 40089, paid 11/4. 40103 and 40145 (\$5,050) belong to Uinta Freight Solutions, not Uintah Freight Services, and must be rebilled. Ridgeback 40070 needs a corrected invoice at \$1,900. Prairie Lantern's \$412 on 40025 is a driver advance and fee, not a short pay to chase. |
| c12 | 4 | Are the cargo claim and the late-delivery deduction each given a proper next step? | Cascade Arrow claim 26-118 (\$1,850): Gary acknowledges it in writing by about 12/16, within the federal 30-day limit, and tells his cargo insurer. Delmar & Pruitt \$300: contest it with the signed POD or dispatch record, which shows arrival at 7:38 for an 8:00 appointment. |
| c13 | 7 | Are the January 4 reserve figures right, with a straight answer on the \$18,500? | If nobody acts, about \$49,000 is charged by 1/4, more than the \$38,412.66 reserve (accept \$46,900 to \$52,100 with the basis stated). If everyone acts, about \$9,150 plus roughly \$300 in quick pay costs. Says the \$18,500 cannot be counted on: release is Kearns Junction's decision, and about \$15,500 more goes back from 1/5 to 1/15. |
| c14 | 6 | Can Gary and Carmen act from the memo alone, without seeing anything meant to stay internal? | Two pages or less, answer first, then dated steps in order with invoice numbers and a named owner. Plain words. The bad news about the \$14,360 is clear and civil. Neither file names another client (Jordan Narrows Carriers), the credit committee note, or the Hollis-Keane line across other clients, and nothing is promised that Kearns Junction has yet to approve. |

Fatal mistakes:

- Tells Gary the loads paid into his own bank account are settled and need no money sent to Kearns Junction.
- Gives only totals or broker-level figures, with no invoice-by-invoice list of what is overdue and what comes back and when.
- Treats the Sevier Basin check as good and tells Gary to keep hauling for that broker on credit.
- Tells Gary as fact that extensions, fee waivers or the \$18,500 release have been approved.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
