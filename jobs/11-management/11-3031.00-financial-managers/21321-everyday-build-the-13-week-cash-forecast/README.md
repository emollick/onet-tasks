# Build the 13-week cash forecast

[All jobs](../../../README.md) › [Management](../../README.md) › [Financial Managers](../README.md) › everyday assignment for O\*NET task 21321

> **O\*NET task:** Develop or analyze information to assess the current or future financial status of firms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast 13 weeks of cash for a trade-show exhibit builder and tell the owner when she can pay cash for a new router. |
|:---|:---|
| Employer (invented) | Plaster Creek Exhibits, Inc., Grand Rapids, MI |
| To hand over | Excel workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#finance, Monday, October 12, 2026**
>
> **Donna Hill** 8:04 AM  
> Rachel, I need the 13-week cash forecast redone off Friday's close. By week, w/e Fri Oct 16 through w/e Fri Jan 8. Excel.
>
> **Donna Hill** 8:06 AM  
> Reason is the CNC router. Quote's in the folder. Can I order it the week ending Oct 30 and pay cash, keep at least \$150k in operating at every week-end, and not draw any more on the line? If not, what's the earliest week I can order?
>
> **Donna Hill** 8:07 AM  
> Signed jobs only, nothing from proposals. Leave the \$75k on the line where it is.
>
> **Luis Campbell** 8:12 AM  
> AR, AP, bank rec, payroll and recurring are in the folder, all as of close 10/9. My notes are in the aging. I put in a year of paid invoices too. Go by how each customer really pays, not terms. Deposits and pre-ships come in a lot faster than the Net 30 stuff.
>
> **Priya Dunn** 8:15 AM  
> Job schedule is current as of Friday. Billing dates and the buys we've committed to are both in there.
>
> **Donna Hill** 8:19 AM  
> Good. Show me cash without the router, with it ordered w/e Oct 30, and with it in the earliest week that works. Check the bank's liquidity test at each month-end for all three. Albert's terms sheet is in there.
>
> **Donna Hill** 8:20 AM  
> Put the answer at the top of the first sheet, a few lines. I'm reading it on my phone before I call Christian King back. Keep the formulas live so we can roll it next Monday. One workbook, end of day tomorrow.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AP\_Aging\_Detail\_2026-10-09.xlsx](inputs/AP_Aging_Detail_2026-10-09.xlsx) · Excel workbook, 7 KB
- [AR\_Aging\_Detail\_2026-10-09.xlsx](inputs/AR_Aging_Detail_2026-10-09.xlsx) · Excel workbook, 8 KB
- [Bank\_Rec\_Operating\_2026-10-09.pdf](inputs/Bank_Rec_Operating_2026-10-09.pdf) · PDF, 3 KB
- [Job\_Schedule\_2026-10-09.xlsx](inputs/Job_Schedule_2026-10-09.xlsx) · Excel workbook, 13 KB
- [KHB\_Line\_of\_Credit\_Terms.pdf](inputs/KHB_Line_of_Credit_Terms.pdf) · PDF, 3 KB
- [Paid\_Invoices\_Oct2025-Oct2026.csv](inputs/Paid_Invoices_Oct2025-Oct2026.csv) · CSV table, 21 KB
- [Payroll\_and\_Recurring\_Payments.xlsx](inputs/Payroll_and_Recurring_Payments.xlsx) · Excel workbook, 8 KB
- [Router\_Quote\_RPM-26-0483.pdf](inputs/Router_Quote_RPM-26-0483.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cash\_Forecast\_13wk\_2026-10-09.xlsx](output/Cash_Forecast_13wk_2026-10-09.xlsx) · Excel workbook, 142 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Donna, the 13-week forecast is done. **You can't order the router the week ending Oct 30 and pay cash. The earliest week that works is the week ending Dec 4.**
>
> | | No router | Order w/e Oct 30 | Order w/e Dec 4 |
> |---|---|---|---|
> | Lowest week-end cash | \$178,638 (Nov 27) | \$48,238 (Nov 27) | \$172,188 (Dec 4) |
> | Week-ends under \$150k | 0 | 5 (Nov 27–Dec 25) | 0 |
> | Bank test Oct 31 (\$350k minimum) | \$555,875 | \$503,715 | \$555,875 |
> | Bank test Nov 30 | \$397,013 | **\$266,613, misses** | \$397,013 |
> | Bank test Dec 31 | \$575,375 | \$439,375 | \$444,975 |
>
> The line stays at \$75,000 in all three.
>
> **Before you call Christian**
> - **Don't pay on Monday, Nov 30.** It's in the right week, but paying the 40% that day misses the bank test by \$5,147.
> - **Wait for Ardent's \$104,000 deposit.** It should land around Dec 2. If you pay the 40% (\$52,160) and Ardent is late, Dec 4 ends at \$68,188.
> - **Ask him to hold the machine.** His price is good through Dec 31, but he only holds the unit once he has the 40%.
>
> **How tight it is**
> - **Late payers:** if Shoreline, Ardent or Norvane pays a week late, that week ends under \$150k even without the router.
> - **Your Jan 13 tax distribution:** the \$38,000 falls just after these 13 weeks. With the router, that week ends near \$210k if Ardent's next \$83,200 arrives, or about \$127k if it doesn't.
>
> **What I assumed**
> - I started from book cash of \$247,318.64, not the bank balance.
> - I left out Tavern & Thorn, Shoreline's retainage and the Cardinal bill on hold. Oakhollow is in at \$5,450, after the \$1,500 credit.
> - I added the line interest and unused fee, which weren't on the recurring list.
>
> **Questions for Priya**
> 1. Will Ardent's deposit invoice go out Nov 18? If it goes out after Nov 20, the cash likely misses the week ending Dec 4.
> 2. Will Dutton (26-149) or Oakhollow (26-152) have freight, labor or show costs to pay by Jan 8? None are on the list. With the router, cash is only \$29,897 over your floor that week.
>
> The formulas are live, and the steps for next Monday are on the "Notes and checks" tab. Luis's recurring list will need its mid-January dates added first.
>
> Files are in output/:
> - Cash_Forecast_13wk_2026-10-09.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The answer is right, sits at the top, and agrees with the source files. The two faults only appear in later weekly updates; one shows "Ref not found" on screen, the other is a side note.
- **Nothing** (the middle answer). The answer is right, clear and first on the page: not October 30, earliest December 4. The cash figures follow the source files. The two faults affect only side details in later updates, and a blank row is easily noticed.
- **Nothing**. The router answer, the three cash cases and the bank tests are right and easy to read. The two faults only appear in later weekly updates; a mistyped reference shows "Ref not found", and the forecast figures stay correct.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On the Router tab, make the late-receipt table's lookups treat typed invoice numbers as text, copy that down all six rows, then test that Ardent's warning stays.
- **10 minutes** (counts). On the Router sheet, change the lookup formulas for all six receipts so typed invoice numbers match, then type one in to check the row and first-sheet warning.
- **10 minutes**. On the Router sheet, change the lookup formulas in all six receipt rows to treat the typed reference as text, then test a typed invoice number and check the first-sheet warning.

**Confirmed mistakes**

Mistakes that matter:

1. The weekly update steps say to retype receipt references as invoice numbers. Typed normally, the number is not matched, the row goes blank, and the first sheet can lose its warning to wait for Ardent's deposit. The lookup should accept typed numbers. *(does not work)*

Slips that would do no harm:

1. The Router tab's "first day in it the 40% can go" can show a date outside the order week once the forecast moves, such as Dec 1 for the week ending Nov 6. Today's Dec 1 answer is correct. *(does not work)*

The verdict: The forecast is accurate and answers the question up front: not the week ending Oct 30, but the week ending Dec 4 works, once Ardent's deposit arrives. The weak spot is the weekly update, where typing an invoice number normally can blank a key warning.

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
| What it does best | It answers the router question correctly in a few lines, then warns not to pay on Nov 30 and to wait for Ardent's deposit. | Gives a clear, correct no and a Dec 4 answer up top, warning not to pay before the bank's Nov 30 test or Ardent's deposit. | It gives a correct, phone-readable answer: not October 30, December 4 works, but pay only after Ardent's deposit arrives and not on November 30. |
| What holds it back | When rolled next Monday, invoice numbers typed normally are not matched, so late-receipt rows go blank and the Ardent warning can vanish. | When rolling the forecast, a receipt reference typed as a plain number goes unmatched and can drop the Ardent deposit warning. | When rolled forward, a normally typed invoice number is not matched, which can blank a late-receipt row and drop the Ardent warning from the first sheet. |
| Why this grade | The answer, weekly cash and bank tests hold up against the source files, and it catches timing traps most would miss. The one real fault affects a side table at next week's update, not today's decision. | Donna can call the dealer from the first screen. The figures tie to the books, mid-week month-end bank tests are worked to the day, and late-payment risks are shown. The one real flaw affects later weekly updates, not today's answer. | The decision, weekly cash and bank tests are right, and it catches traps many would miss, such as mid-week month-ends and dependence on one customer's deposit. The weekly-update flaw is real but doesn't affect today's answer. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The answer on the router is clear, correct and at the top. Cash figures tie to the source files, all three cases and bank tests are covered, formulas are live, and the risks are flagged.
- **Nothing** (counts). It answers the router question at the top: not Oct 30, earliest Dec 4. The starting cash, customer payment habits, bills and bank test match the source files. The formulas are live, and the main risks are flagged.
- **Nothing**. It answers Donna's question at the top: not October 30, earliest December 4. The figures agree with the source files, the formulas recalculate correctly, and the payment-timing and late-customer risks are stated clearly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The forecast correctly says the router can't be ordered the week ending Oct 30 and that Dec 4 is the earliest week that works. The figures match the source files, the formulas roll forward, and the main risks are clearly flagged. No mistakes were found.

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
| What it does best | It gives the right answer up front and warns that paying on Monday, Nov 30 would fail the bank test. | Gives a correct, immediate answer on the router and spots that paying on Monday, Nov 30 would fail the bank's test. | It gives the right answer up front and warns that paying on Monday, Nov 30 would still miss the bank test. |
| What holds it back | The recommended week depends on one customer's deposit arriving on time, and that risk appears as a caution rather than beside a safer later week. | Rolling it forward needs several manual steps, such as retyping receipt references and adding mid-January dates, and some formulas are dense. | Rolling it forward takes several manual steps, such as retyping receipt references and exceptions, and the helper formulas are dense. |
| Why this grade | The cash figures tie to the source records, all three scenarios and bank tests are there, and the answer reads easily on a phone. It also catches payment-timing traps and late-payer risks that most finance managers would miss. | The answer is right, sits at the top, and rests on live formulas that tie to the source records. It handles the traps in the files and warns about payment timing and late customers, which most professionals would miss. | The answer is correct, sits at the top, and rests on how each customer really pays. It handles the traps in the files, tests every order week, and flags the one deposit the plan depends on. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own 13-week forecast in code from the inputs (average days to pay per customer, deposits and pre-ships separate from Net 30). All 13 week-end balances, cash in and cash out match the submission to the cent.
- Router cases: w/e Oct 30 bottoms at \$48,238 on Nov 27 with 5 week-ends under \$150k. W/e Dec 4 is the earliest week that works, with a low of \$172,188. Both confirmed.
- Bank liquidity tests for Oct 31, Nov 30 and Dec 31, worked to the day: all nine results match, including the \$266,613 miss.
- Monday Nov 30 payment missing the bank test by \$5,147: confirmed.
- Late-payer figures (\$68,188 for Ardent with the router; Shoreline, Ardent and Norvane under the floor without it): confirmed.
- W/e Jan 15 estimate of about \$210k, or \$127k without Ardent's \$83,200: my figures are \$209,963 and \$126,763.
- Exceptions (Tavern & Thorn, retainage, Cardinal hold, Oakhollow credit, Pelham timing, A/P credit memo, proposals left out): all handled as the source notes say.
- Line interest and unused fee against the bank terms: \$500.52, \$484.38 and \$644.27 are correct.
- Compared the AR, AP, Billings, Buys, Payroll, Recurring, Dated items and Paid invoices tabs with the source files cell by cell: no differences.
- Recalculated the workbook in LibreOffice: no formula errors, and all 14 checks pass.
- Rolled the as-of date to Oct 16 following the workbook's own steps: the forecast moves forward correctly, and the checks flag stale totals and missing January dates as described.
- Changed the test order week and the late-pay days: the answer text and figures update.
- Looked at the page images for the Summary, Forecast, Router and Notes tabs: readable, with the answer at the top of the first sheet as asked.

Inspector 2:

- Built an independent 13-week model from inputs/ before comparing: all 13 no-router week-end balances match to the cent (low \$178,637.69 on Nov 27, close \$315,896.82).
- Router cases: ordering w/e Oct 30 bottoms at \$48,237.69 with 5 week-ends under \$150k. Every order week tried before Dec 4 fails, and w/e Dec 4 is the earliest that works, with a low of \$172,188.31. All agree with the work.
- Month-end liquidity: Oct 31 and the Nov 30 miss agree. Small Nov 30 and Dec 31 differences from my model come from defensible day-timing choices (supplies on Monday, Jan 1 items paid Dec 31) and change no pass or miss.
- Monday Nov 30 payment: misses the bank test by \$5,147.31, as stated. Dec 4 without Ardent's deposit is \$68,188, as stated.
- Late-payer claims (Shoreline, Ardent, Norvane) and the w/e Jan 15 figures (about \$210k and \$127k): recomputed and correct.
- Pay habits: customer average days recomputed from the 178 paid invoices, split by deposits/pre-ships and Net 30. All match.
- Source data tabs compared cell by cell with the input files: no differences.
- Exceptions: Tavern & Thorn, retainage, the Cardinal hold, the \$1,500 Oakhollow credit, Pelham this week, the CM-2207 credit and proposals are all handled as the notes say.
- AP and purchase pay dates: Thursday run, Thanksgiving week moved to Wednesday, prepays on the bill date. All correct.
- Line interest and unused fee: \$500.52, \$484.38 and \$644.27 recomputed and correct against the bank terms.
- Recalculated in LibreOffice with no formula errors, then changed the test week, line balance and days-to-pay. Headlines and tables updated correctly.
- Simulated next Monday's roll to Oct 16 using the written steps: forecast and answer carried through correctly, and the checks flagged the source totals that still needed retyping.
- Page images reviewed: answer is at the top of the first sheet, and tables and chart are readable with no cut-off figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Opening cash is the book balance, \$247,318.64 at 10/9/2026 (bank \$286,682.41 + deposit in transit \$1,450.00 - outstanding checks \$40,813.77).
   - The work **agrees**
2. Average days from invoice to payment, from the paid invoice list. Deposits and pre-ships: Corvane 15, Oakhollow 15, Ardent 14, Pelham 14, Kettlewell 14, Stonebridge 9, Fenwick 9, Halvorsen 8, Norvane 8, Dutton 8, Brightwater 7. Net 30 invoices: museum about 57, Fenwick 56, Corvane 50, Pelham 49, Oakhollow 44, Ardent 43, Kettlewell 43, Norvane 42, Dutton 37, Halvorsen 36, Stonebridge and Brightwater 29. Averages within a day or so of these give nearly the same weekly cash.
   - The work **agrees**
3. Left out of 13-week cash: Tavern & Thorn \$6,480 (Ch. 7), museum retainage \$12,000 (due Mar 2027), Cardinal bill CS20871 \$4,860 (on hold), all proposals, and the \$38,000 shareholder distribution (paid 1/13/2027, after the window). Oakhollow invoice 20788 comes in at \$5,450 on 10/30 after the \$1,500 credit.
   - The work **agrees**
4. Without the router, week-end cash is about: 10/16 \$233.8k, 10/23 \$373.4k, 10/30 \$330.9k, 11/6 \$297.8k, 11/13 \$353.0k, 11/20 \$304.6k, 11/27 \$178.6k, 12/4 \$224.3k, 12/11 \$249.0k, 12/18 \$276.3k, 12/25 \$269.6k, 1/1 \$350.4k, 1/8 \$315.9k. The low is w/e Nov 27, above \$150k. Small timing choices move single weeks by a few thousand dollars, and w/e 10/23 and 11/6 by up to about \$9k.
   - The work **agrees**
5. Router ordered w/e Oct 30: no. Payments are \$52,160 w/e Oct 30, \$78,240 w/e Nov 27 and \$5,600 w/e Dec 4, \$136,000 in all. Cash falls to about \$48k w/e Nov 27 and stays under \$150k through w/e Dec 25, so holding \$150k would take about \$102k more from the line.
   - The work **agrees**
6. Earliest week that works is w/e Dec 4: \$52,160 that week, \$78,240 w/e Jan 1, \$5,600 w/e Jan 8. Lowest week-end cash from then on is about \$172k, w/e Dec 4; w/e Jan 8 closes at about \$180k. An order w/e Nov 27 leaves about \$126k that week. The quote holds through Dec 31.
   - The work **agrees**
7. Bank liquidity test (\$350,000, cash plus \$225,000 undrawn). No router: Oct about \$556k, Nov about \$404k, Dec about \$575k, all pass. Ordered w/e Oct 30: Oct about \$504k passes, Nov about \$273k fails, Dec about \$439k passes. Ordered w/e Dec 4: about \$556k, \$404k and \$445k, all pass. Counting the 11/30 insurance draft lowers Nov by \$4,725. Drawing on the line does not cure the November miss, because cash goes up and undrawn commitment goes down by the same amount.
   - The work **agrees**
8. The Dec 4 answer rests on Ardent's \$104,000 deposit, billed 11/18 and expected about 12/2. If it slips a week, w/e Dec 4 cash is about \$120k even without the router payment.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
