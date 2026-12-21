# Price October field tickets for an oil operator

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 23245 of [Billing and Posting Clerks](../../../jobs/43-office-support/43-3021.00-billing-and-posting-clerks/README.md)

> **O\*NET task:** Review documents, such as purchase orders, sales tickets, charge slips, or hospital records, to compute fees or charges due.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/43-office-support/43-3021.00-billing-and-posting-clerks/23245-everyday-price-september-crane-tickets-for-a/README.md).

| What was asked | Read a month of signed oil well service tickets, work out every charge under the price agreement, and total the charges by ticket, well and purchase order. |
|:---|:---|
| Employer (invented) | Crocus Creek Well Service, LLC, Burkesville, KY |
| To hand over | Excel workbook with charge lines, ticket totals, and well and PO/AFE totals |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ngozi Gomez, Production Accounting, Highland Rim Operating, LLC  
> **To:** Madison Khoury, billing@crocuscreekwell.com  
> **Date:** Thursday, November 5, 2026  
> **Subject:** October tickets: need them priced by Monday
>
> Madison,
>
> I need your charges for all the October work on our wells before I close the month and bill our partners. Please price the tickets and send them to me for approval. Hold the invoices until I've approved them.
>
> Send one Excel workbook with:
>
> 1. Every charge on every ticket, one line each: ticket number, date, well, PO or AFE, price schedule item, description, quantity, unit, rate and amount. Show the fuel surcharge as its own line on each ticket.
> 2. A total for each ticket.
> 3. A total for each well, split by PO or AFE, with a subtotal for each PO and AFE and a grand total. I bill AFE work to a different set of partners than routine work, so the two can't be mixed.
>
> Leave the formulas live. Glenda checks extensions before she signs. Leave sales tax off; you can add that on the invoices.
>
> Attached:
>
> - Field tickets Oct 2026.pdf: our copies of your tickets, in number order, with the vendor invoices behind them
> - Well Service Agreement HRO-2026-02.pdf: prices and terms are in Exhibit A
> - Fuel surcharge notice Oct 2026.pdf
> - Highland Rim wells and POs.xlsx: use our lease names and well numbers from this list, since the crews shorten them
>
> If you had to make a call on any ticket, put a short note on that line so I don't have to ask.
>
> Monday noon, please.
>
> Ngozi Gomez  
> Highland Rim Operating, LLC  
> Glasgow, Kentucky

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Field tickets Oct 2026.pdf](inputs/Field%20tickets%20Oct%202026.pdf) · PDF, 114 KB
- [Fuel surcharge notice Oct 2026.pdf](inputs/Fuel%20surcharge%20notice%20Oct%202026.pdf) · PDF, 17 KB
- [Highland Rim wells and POs.xlsx](inputs/Highland%20Rim%20wells%20and%20POs.xlsx) · Excel workbook, 7 KB
- [Well Service Agreement HRO-2026-02.pdf](inputs/Well%20Service%20Agreement%20HRO-2026-02.pdf) · PDF, 24 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Highland Rim October 2026 ticket pricing.xlsx](output/Highland%20Rim%20October%202026%20ticket%20pricing.xlsx) · Excel workbook, 42 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Ngozi,
>
> The October tickets are priced and ready for your approval in the attached workbook. The total is **\$64,402.82** before sales tax. No invoices go out until you approve.
>
> | PO / AFE | Amount |
> |---|---|
> | HR-26-011 Ada Talbott | \$9,058.95 |
> | HR-26-012 J. C. Richardson | \$7,000.51 |
> | HR-26-013 Norris Branch Unit | \$3,260.59 |
> | HR-26-014 Scott Heirs | \$6,712.03 |
> | HR-26-015 Coe-Melton | \$428.42 |
> | **Operating total** | **\$26,460.50** |
> | AFE 26-03 Norris Branch Unit 11 | \$22,945.25 |
> | AFE 26-05 Grider 2 | \$14,997.07 |
> | **AFE total** | **\$37,942.32** |
>
> **Please check two things:**
> 1. **Ticket 14261, Ada Talbott SWD 2, \$964.40:** Is this pad for a new tank routine work? The ticket shows HR-26-011, so I charged it there. If the tank is a capital job, tell me which AFE to use.
> 2. **Ticket numbers:** There are gaps in the numbers you sent, such as 14208 and 14210. I priced only the 37 tickets in your file, so please tell me if you expected others.
>
> **Calls I made, each noted on its line:**
> - **Blank PO boxes:** 14226, 14245 and 14264 went to HR-26-013, and 14250 went to HR-26-012.
> - **Norris Branch Unit 11:** The rod part on 10/29 (14260) is on HR-26-013, as the ticket shows. AFE 26-03 had already closed, so this well appears under both.
> - **No charge:**
>   - 14228 is void.
>   - The replacement pump on 14247 is under warranty.
>   - Our rig repair time on 14221 is not charged.
>   - There is no disposal charge for water hauled to your own SWD well (14232 and one load on 14252).
> - **Minimums:** These applied on 14212, 14234, 14249, 14263 and 14264.
> - **Crew premium:** It applies on 14218 (over 10 hours) and 14243 (Sunday). It does not apply on 14238, where 10:05 on location bills as 10.00 hours.
> - **Couplings on 14260:** I charged the two listed on the ticket, in addition to the one that comes with the new rod.
>
> For Glenda, the formulas are live. I added an Hours sheet showing how each ticket's time log becomes billed hours, and a Prices sheet with the Exhibit A rates.
>
> Madison Khoury  
> Crocus Creek Well Service, LLC
>
> Attached: `output/Highland Rim October 2026 ticket pricing.xlsx`

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every ticket is priced to the contract, with correct hours, minimums, fuel surcharge and no-charge items. Totals agree across sheets, routine and AFE work are kept apart, formulas are live, and judgment calls are noted.
- **Nothing** (counts). Every ticket is priced to the contract, with minimums, standby, warranty and fuel handled correctly. Formulas are live, the totals agree, routine and AFE work are kept apart, and judgment calls carry short notes.
- **Nothing**. Every ticket is priced to the contract, including minimum charges, warranty and standby. Routine and special-project work are kept apart, totals agree, formulas are live, and judgment calls are noted on the lines. It can go for approval.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook prices all 36 live October tickets correctly to \$64,402.82, with live formulas, AFE and routine work kept apart, and short notes wherever a judgment was made. No mistakes were found, and it can go for approval as it stands.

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
| What it does best | Every contract trap is priced correctly: minimums, standby, warranty pump, Sunday premium and split trips, with live formulas traced back to the ticket times. | Every ticket is priced correctly under the contract's awkward terms, with live formulas tracing hours, rates and fuel back to the ticket logs. | Every ticket is priced correctly under the contract's awkward terms, with live formulas tracing each billed hour back to the ticket's time log. |
| What holds it back | The charges sheet is long and dense, with small print and no visual break or subtotal between tickets. | A few rounding and judgment calls carry no note, and the charges sheet runs dense with no visual break between tickets. | Minor only: a few routine judgment calls, such as travel rounding, carry no line note, and the printed charges sheet is small type. |
| Why this grade | All 37 tickets are priced to the contract with no errors found. Routine and AFE work are kept apart, the totals reconcile, and short notes explain each call. Most clerks would miss at least one contract rule. | The minimums, standby, repair time, warranty pump, Sunday premium and blank purchase orders are all handled correctly. Totals tie out, routine and AFE work stay separate, and short notes explain the calls. Most clerks would miss something here. | Minimum charges, Sunday premium, warranty pump, returned pipe and blank purchase orders are all handled correctly and noted. Totals agree across sheets, and capital work is kept apart from routine work. Most clerks would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 37 tickets (14207 to 14264) are in the workbook, including void 14228 at zero. Dates, wells, jobs and POs match the ticket images.
- Billed hours worked out from each time log (quarter-hour rounding, standby, rig-repair downtime, travel): all match.
- 4-hour minimum: added correctly on 14212 (1.25 hr) and 14263 (0.75 hr). Correctly not added on the two-well days, 14229/14230 and 14254/14255.
- Crew premium: 2.25 hr over 10 on 14218 and 5.75 hr for Sunday on 14243 are right. None is due on 14238, which bills at 10.00 hr.
- Truck and backhoe minimums on 14234, 14249 and 14264, and the two-lease split on 14244/14245: correct.
- All Exhibit A prices and F flags on the Prices sheet match the agreement. The 4.5% October surcharge matches the notice.
- Materials, tubing tallies (188.31, 1,187.40, 62.85 and 93.50 ft) and water barrels match the tickets. Returned joints, operator-furnished clamps, the warranty pump and water hauled to the operator's own well are not charged.
- Third-party invoices of 2,480.00, 186.40 and 268.75 plus 10% come to 2,728.00, 205.04 and 295.63: correct.
- Every extension recalculated with exact decimal rounding: all agree, and the total is 64,402.82.
- Full recalculation in LibreOffice: no cell changed and there were no errors. Quantity, rate, amount and total formulas are live.
- Blank-PO tickets 14226, 14245, 14250 and 14264 go to the lease PO. 14260 is on HR-26-013, separate from AFE 26-03.
- Well totals: operating 26,460.50 plus AFE 37,942.32 equals 64,402.82, which agrees with the Charges and Ticket totals sheets.
- Well names match the operator's list. The notes agree with the tickets and the contract terms they cite.
- Printed pages checked: nothing cut off, overlapping or unreadable.

Inspector 2:

- Read all 37 tickets and 3 vendor invoices; every ticket is in the workbook, with 14228 shown as void at no charge.
- Worked out unit, travel, truck and backhoe hours from the logs, rounded to the quarter hour; all billed hours agree, including 14238 at 10.00, 14235 at 8.50 and 14263 at 3.25.
- Checked minimums: 14212, 14263, 14234, 14249 and 14264 are brought up correctly. The two-well days 14229/14230 and 14254/14255 are combined, so no shortage is charged.
- Checked standby on 14215 and 14250, rig-repair downtime on 14221, crew premium on 14218 and 14243, and extra hand on 14235, 14238 and 14258; all follow the Exhibit A terms.
- Compared the items, quantities, tubing tallies and water barrels with the tickets; all agree. Operator's SWD loads, the Operator-furnished clamps, the warranty pump and the returned joints are not charged.
- Compared the Prices sheet with Exhibit A, including the F marks; all agree. The 4.5% October surcharge applies only to F items, rounded once per ticket.
- Third-party invoices are charged at total plus 10%: 2,728.00, 205.04 and 295.63. All correct.
- Recomputed every extension with decimal rounding; no differences. A full recalculation in LibreOffice matched every stored value, with a total of 64,402.82.
- Checked lease names, well numbers and PO/AFE against the wells list. Blank-PO tickets 14226, 14245, 14250 and 14264 go to the lease PO, and 14260 goes to HR-26-013 rather than the AFE.
- Traced the ticket and well totals: operating 26,460.50 plus AFE 37,942.32 equals 64,402.82. The subtotals and tie-out checks work.
- Confirmed the formulas are live, sales tax is left off, notes sit on the judgment-call lines, and the five page images I opened (two Charges pages, well totals, hours, and the ticket overview) are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Grand total before sales tax is \$64,402.82 on 36 priced tickets (173 charge lines, counting one fuel surcharge line per ticket). Ticket 14228 is void, replaced by 14229 and 14230, and carries no charge.
   - The work **agrees**
2. PO and AFE subtotals: AFE 26-03 \$22,945.25; AFE 26-05 \$14,997.07; HR-26-011 \$9,058.95; HR-26-012 \$7,000.51; HR-26-013 \$3,260.59; HR-26-014 \$6,712.03; HR-26-015 \$428.42; HR-26-016 none. AFE work totals \$37,942.32 and routine work \$26,460.50. The four tickets with a blank PO box go to the lease PO: 14226, 14245 and 14264 to HR-26-013, and 14250 to HR-26-012.
   - The work **agrees**
3. Well totals: Talbott 1 \$2,629.73, 3 \$1,523.81, 4 \$1,243.39, 7 \$713.93, Battery \$1,983.69, SWD 2 \$964.40; Richardson 2 \$1,873.28, 5 \$1,479.24, 6 \$2,191.91, Battery \$1,456.08; Norris Branch 8 \$1,059.40, Battery \$890.46, 11 \$24,255.98 (AFE 26-03 \$22,945.25 plus ticket 14260 at \$1,310.73 on HR-26-013); Scott Heirs 1 \$3,540.92, 4 \$3,171.11; Coe-Melton 3 \$428.42; Grider 2 \$14,997.07.
   - The work **agrees**
4. Minimums apply on five tickets: 14212 (2.75 to 4 hr, total \$1,042.35), 14234 (2 to 3 hr, \$428.42), 14249 (2.25 to 3 hr, \$1,000.08), 14263 (3.25 to 4 hr, \$1,167.05) and 14264 (1.75 to 2 hr, \$296.82). Two-well days 14229/14230 (7.25 hr combined) and 14254/14255 (4.5 hr combined) meet the 4-hour minimum, so nothing is added.
   - The work **agrees**
5. Fuel surcharge is 4.5 percent of the F items only (101-104, 201-204), figured per ticket, and totals \$1,802.81 for the month. Standby, extra hand, crew premium, mobilization, water, tools, materials and third-party charges are excluded.
   - The work **agrees**
6. Ticket 14218: 12.25 rig hours at \$285, 1.75 travel hours, and crew premium on 2.25 hours over 10 (\$121.50), total \$4,629.31. Ticket 14243 is a Sunday, so the premium applies to all 5.75 hours (\$310.50), total \$2,004.06. Ticket 14238 rounds to 10.0 hours and has no premium, total \$8,634.59.
   - The work **agrees**
7. Ticket 14221 leaves out 1.5 hours of rig repair (7.25 hours billed) and carries the \$2,480.00 acid invoice at \$2,728.00, total \$5,303.03. Other third-party charges are \$205.04 on 14258 and \$295.63 on 14261. Tickets 14215 and 14250 bill standby of 1.5 and 0.75 hours at \$125 in place of the hourly rate.
   - The work **agrees**
8. Not charged: the warranty pump on 14247 (failed 15 days after it was run; unit time, travel and 2 rods are billed, total \$1,303.38), operator-furnished clamps on 14234, 2 returned joints on 14224 (6 joints tally 188.31 ft, \$1,346.42), and disposal on loads to the operator's own Talbott SWD (all of 14232, and load 1 of 14252, which bills 153 bbl).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
