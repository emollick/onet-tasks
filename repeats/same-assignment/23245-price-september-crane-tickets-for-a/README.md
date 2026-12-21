# Price September crane tickets for a contractor

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 23245 of [Billing and Posting Clerks](../../../jobs/43-office-support/43-3021.00-billing-and-posting-clerks/README.md)

> **O\*NET task:** Review documents, such as purchase orders, sales tickets, charge slips, or hospital records, to compute fees or charges due.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/43-office-support/43-3021.00-billing-and-posting-clerks/23245-everyday-price-september-crane-tickets-for-a/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Work out what a building contractor owes a crane company for 27 September job tickets, with totals by job and cost code and purchase order balances. |
|:---|:---|
| Employer (invented) | Kenduskeag Crane & Rigging, Inc., Bangor, ME |
| To hand over | Excel workbook |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Malia Bryant, Project Accountant, Pushaw Construction Co.  
> **To:** billing@kenduskeagcrane.com  
> **Date:** Friday, October 2, 2026, 8:12 AM  
> **Subject:** September crane tickets, need charges due
>
> Good morning,
>
> I close September on Tuesday and I need to know what we owe Kenduskeag for the month. I can't wait for the invoices, so please price the tickets now. Invoices can follow on your usual run.
>
> Attached are our copies of all 27 September tickets, the service agreement, your September fuel notice, our four crane POs and my PO log. Price off the agreement except where a PO says otherwise.
>
> Send me one Excel workbook with:
>
> 1. **Every ticket priced.** Ticket number, date, job, cost code, crane, billable hours split straight, overtime and double, then each charge in its own column (crane, rigger, fuel, counterweight and so on) and the ticket total. My supers will check these against their own notes, so if you charged a minimum, took time off or used a PO price, say so in a few words on that line.
> 2. **Totals by job and cost code**, with a grand total. I book straight from this page. Where a super split a ticket between two codes, split the whole ticket total on the hours he wrote.
> 3. **PO balances.** PO amount, invoiced through August, September charges, what's left. If one is short, show me by how much and I'll get Jeffrey Butler to sign a change order.
>
> Leave the formulas live. I need it by noon Monday.
>
> Thanks,
>
> Malia Bryant  
> Project Accountant  
> Pushaw Construction Co.  
> 42 Gilman Falls Avenue, Old Town, ME 04468  
> 207-555-0177
>
> *Attachments: Kenduskeag_job_tickets_Sept2026.pdf, Crane_Service_Agreement_2026.pdf, Fuel_surcharge_notice_Sept2026.pdf, Pushaw_crane_purchase_orders.pdf, Crane_PO_log.xlsx*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Crane\_PO\_log.xlsx](inputs/Crane_PO_log.xlsx) · Excel workbook, 7 KB
- [Crane\_Service\_Agreement\_2026.pdf](inputs/Crane_Service_Agreement_2026.pdf) · PDF, 62 KB
- [Fuel\_surcharge\_notice\_Sept2026.pdf](inputs/Fuel_surcharge_notice_Sept2026.pdf) · PDF, 55 KB
- [Kenduskeag\_job\_tickets\_Sept2026.pdf](inputs/Kenduskeag_job_tickets_Sept2026.pdf) · PDF, 134 KB
- [Pushaw\_crane\_purchase\_orders.pdf](inputs/Pushaw_crane_purchase_orders.pdf) · PDF, 77 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Pushaw\_crane\_charges\_Sept2026.xlsx](output/Pushaw_crane_charges_Sept2026.xlsx) · Excel workbook, 31 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Good morning Malia,
>
> September comes to **\$71,044.89** for the 27 tickets, with no sales tax. One PO is short: **2614-009, Eastside Apartments, by \$1,085.64**.
>
> | Job | September charges | Left on PO |
> |---|---|---|
> | 2607 Hampden Cold Storage | \$16,730.33 | \$6,362.42 |
> | 2611 Union Street | \$27,862.14 | \$16,275.36 |
> | 2614 Eastside Apartments | \$16,366.89 | **(\$1,085.64)** |
> | 2619 Orono Library | \$10,085.53 | \$264.47 |
> | **Total** | **\$71,044.89** | |
>
> **Change order for Jeffrey Butler:** \$1,085.64 only brings 2614-009 level through September 30, for a new PO amount of \$32,585.64. If Albert Gordon expects more crane time in October, ask for more now.
>
> **Tickets your supers may ask about**
> - **21483, Orono chiller, Saturday 9/26:** This ran 11 billable hours, and the \$7,850.00 lump sum covers 10. The extra hour is at Saturday double time for crane and rigger, plus fuel, and adds \$661.15. The late chiller truck is not deducted under the agreement.
> - **21449, Eastside, 9/15:** Albert's cancellation is logged at 4:40 PM the day before, past the 2:00 PM cutoff. The charge is two crane hours, \$450.00. This ticket was taken by phone and has no signature, so please have him confirm it.
> - **21458, Union Street rainout, 9/18:** The 4-hour minimum applies to both crane and rigger.
> - **21426, Union Street, 9/8:** The ticket total is split on Larry Santiago's hours: \$2,267.17 to 05 12 00 and \$1,587.02 to 03 41 00.
> - **Eastside truss tickets:** The spreader bar is at no charge on all five, per your PO.
>
> **PO 2619-003:** The \$264.47 left is all on line 2, which can't be exceeded without a change order. The chiller lump sum is fully used.
>
> Book from the Job totals tab. I added two tabs behind your three pages: one with the ticket times and how the hours were figured, and one with the rates. The formulas are live, so if a super corrects a time, change it on the Ticket times tab and the totals and PO balances will update. The short notes on each ticket line are typed, so they won't change.
>
> This is pricing, not an invoice. Invoices will follow on our usual run.
>
> Kenduskeag Crane & Rigging, Billing  
> billing@kenduskeagcrane.com
>
> Attachment: `output/Pushaw_crane_charges_Sept2026.xlsx`

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 27 tickets are priced to the agreement and purchase orders, with short notes explaining each. The totals agree across pages, formulas are live, and the one overspent order is shown with the exact shortfall.
- **Nothing** (counts). All 27 tickets are priced correctly from the agreement and purchase orders. The job totals match the ticket total, the split ticket is divided as asked, and the one short purchase order is shown with its exact shortfall.
- **Nothing**. All 27 tickets are priced to the agreement and purchase orders, with notes on each line. Job totals tie to the tickets, formulas are live, and the one short purchase order is shown with the exact amount, \$1,085.64.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook prices all 27 tickets correctly at \$71,044.89, explains minimums, time taken off and special prices, and shows the Eastside order \$1,085.64 short. Formulas are live, the pages agree with each other, and no errors were found.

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
| What it does best | All 27 tickets are priced correctly under the agreement and purchase orders, with live formulas and a short reason on each line. | All 27 tickets are priced correctly, including the minimums, the Saturday and Sunday rates, the late cancellation and the lump-sum chiller job with its extra hour. | All 27 tickets are priced correctly under tricky minimum, overtime, cancellation and lump-sum rules, with live formulas and a short reason on each line. |
| What holds it back | The Tickets sheet is very wide with small print, and there is no short summary up front giving the total and the shortfall. | The ticket page is very wide with small print, and the change order figure covers September only, with no suggested allowance for October work. | The ticket sheet is very wide with small print, and it only briefly notes that the Eastside PO has nothing left for October. |
| Why this grade | Every tricky ticket, including minimums, breakdown, late cancellation, Saturday rates and the lump-sum job, is priced right. Totals tie to \$71,044.89, and the \$1,085.64 purchase order shortfall is plain. She can book straight from it. | Every charge I checked against the tickets, agreement and purchase orders holds up. Totals tie, formulas are live, each line explains itself, and the \$1,085.64 shortfall is clearly shown. Most clerks would slip on at least one trap. | Hours, rates and PO exceptions match the tickets and agreement, totals tie to \$71,044.89, and the \$1,085.64 shortfall is plain. Most clerks would slip on at least one pricing rule or explain less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Priced all 27 tickets independently from the PDF tickets, agreement, fuel notice and POs: every charge and ticket total matches, grand total \$71,044.89
- Compared ticket numbers, dates, jobs, cost codes, cranes, times, meals, breakdown, counterweight loads, permits and accessories with the tickets: all match
- Minimums (21413, 21445, 21458, 21476, 21484), half-hour rounding, and Saturday and Sunday rates: correct
- Rigger on 21445 priced at 7.5 net hours while the crane takes the 8-hour minimum: correct under 2.5
- Crew travel charged on the seven tickets that start from or stay on site (21417, 21420, 21426, 21455, 21458, 21462, 21466): correct
- Late cancellation 21449 at 2 hours straight time, no fuel and no rigger (\$450): correct
- Spreader bar at no charge on 2614 truss tickets under PO 2614-009: correct
- Chiller ticket 21483: \$7,850 lump sum plus hour 11 at Saturday double time with fuel = \$8,511.15: correct
- Fuel surcharge 3.5% agrees with the notice and the agreement table, and is applied to crane hourly charges only
- Job and cost code totals recomputed: all match, including the 21426 split of \$2,267.17 / \$1,587.02
- PO balances recomputed against the PO log: 2614 short \$1,085.64, others \$6,362.42, \$16,275.36 and \$264.47: all match
- PO 2619-003 by line: line 2 used \$2,235.53 of \$2,500, correct
- Recalculated the workbook in LibreOffice: no value changed, no errors, formulas live and traced to the right cells
- Read the 'How it was figured' notes against the tickets: accurate, and minimums, time off and PO prices are all noted
- Viewed all five page images: nothing cut off, overlapping or unreadable

Inspector 2:

- Priced all 27 tickets independently from the PDFs, agreement, fuel notice and POs: every hour split, charge and ticket total matches, including the grand total of \$71,044.89
- Checked ticket number, date, job, cost code, crane, start/stop times, meal, breakdown, rigger, counterweight, permit and extras against all 27 tickets: all match
- Minimums (21413, 21445, 21458, 21476, 21484), Saturday and Sunday rates, wind hold not deducted, breakdown deducted, crew travel on 7 tickets, permits at cost plus 10%: all correct
- Late cancellation 21449: 2 hrs x \$225 = \$450, no rigger or fuel: correct
- PO terms: free spreader bar on 2614 truss tickets and the 2619 lump sum plus hour 11 at double time with fuel (\$8,511.15): correct
- Job and cost code totals recomputed, including 21426 split 5.0/3.5 (\$2,267.17 / \$1,587.02): all match and tie to the ticket total
- PO balances recomputed: 2607 \$6,362.42, 2611 \$16,275.36, 2614 short \$1,085.64, 2619 \$264.47: all match, and the PO log figures are copied correctly
- 2619 line 2 allowance: \$2,235.53 used of \$2,500: correct
- Formulas traced row by row and recalculated in LibreOffice: live, consistent, full ranges, no changed values or errors
- Line notes compared with tickets and agreement: minimums, time off and PO prices are stated correctly
- All five page images viewed: readable, nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total due for September, 27 tickets: \$71,044.89. Each ticket is priced from net portal-to-portal time rounded up to the half hour, at agreement rates, with a 3.5% fuel surcharge on crane hourly charges only.
   - The work **agrees**
2. By job: 2611 Union Street \$27,862.14; 2607 Hampden \$16,730.33; 2614 Eastside Apartments \$16,366.89; 2619 Orono Library \$10,085.53.
   - The work **agrees**
3. By cost code: 2611: 03 20 00 \$765.90, 03 41 00 \$1,587.02, 05 12 00 \$23,498.73, 05 31 00 \$2,010.49. 2607: 05 12 00 \$2,866.69, 07 42 00 \$6,898.54, 23 60 00 \$6,965.10. 2614: 06 16 00 \$2,201.96, 06 17 53 \$14,164.93. 2619: 23 60 00 \$10,085.53. Ticket 21426 (\$3,854.19) splits 5.0/3.5 hours into \$2,267.17 steel and \$1,587.02 precast.
   - The work **agrees**
4. PO balances after September: 2611-014 \$16,275.36 left; 2607-022 \$6,362.42 left; 2614-009 short by \$1,085.64 (31,500.00 less 16,218.75 less 16,366.89); 2619-003 \$264.47 left.
   - The work **agrees**
5. Ticket 21483 (Sat 9/26, PO 2619-003 lump sum): 11.0 billable hours, so \$7,850.00 plus one extra hour at double time (crane \$490.00, rigger \$154.00) plus \$17.15 fuel = \$8,511.15. Its counterweight, permit and lift plan are inside the lump sum.
   - The work **agrees**
6. Ticket 21445 (Mon 9/14, AT-120): 7.5 net hours, crane at the 8-hour minimum \$3,160.00, rigger 7.5 hours \$615.00, fuel \$110.60, four counterweight loads \$1,540.00, permit plus 10% \$92.40, lift plan \$350.00 = \$5,868.00.
   - The work **agrees**
7. Ticket 21449 (Tue 9/15) was cancelled at 4:40 PM the business day before and the crane never left the yard: 2 hours at \$225.00 = \$450.00, no rigger and no fuel. Ticket 21458 (rained out 9/18) takes the 4-hour minimum for crane and rigger plus fuel and crew travel = \$1,644.30. Ticket 21462 (Sat 9/19) is 9.5 hours, 8 overtime and 1.5 double, = \$4,704.13.
   - The work **agrees**
8. No spreader bar charge on the five truss tickets for job 2614 that show one (it would have been \$625.00) (PO 2614-009 term 1). On ticket 21438, 1.25 hours of mechanical downtime comes off, leaving 5.5 hours = \$1,053.11; the wind hold on 21434 is not deducted, 7.5 hours = \$1,746.56.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
