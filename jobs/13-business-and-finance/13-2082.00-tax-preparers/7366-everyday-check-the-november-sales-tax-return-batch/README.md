# Check the November sales tax return batch

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Tax Preparers](../README.md) › everyday assignment for O\*NET task 7366

> **O\*NET task:** Check data input or verify totals on forms prepared by others to detect errors in arithmetic, data entry, or procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 16 small-business sales tax returns keyed by two coworkers against the clients' own reports, correct the errors, and list every correction. |
|:---|:---|
| Employer (invented) | Cedar & Lake Enterprise Center, Minneapolis, MN |
| To hand over | Corrected Excel workbook with a corrections list |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tammy Sorensen <tammy@cedarlakeenterprise.org>  
> **To:** Astrid Hussain <astrid@cedarlakeenterprise.org>  
> **Cc:** Igor Cruz, Peter Long  
> **Date:** Friday, December 11, 2026, 9:14 AM  
> **Subject:** November sales tax batch, your turn to check
>
> Hi Astrid,
>
> The November sales tax worksheets are all keyed, 16 monthly filers. Igor and Peter did eight each. Can you give them the usual second look before anything goes into e-Services? Every return checked back to what the client sent us, then the math, then the recap.
>
> If something's off, just fix it right in the workbook, all the way through to the recap. No need to send it back to the guys. Shade whatever cells you change yellow so they're easy to spot, and put your initials and date in the checked-by spot on each return and on the recap once you're happy with it.
>
> Also add a Corrections tab at the back: client, which line, what was keyed, what it should be, where you got it, and what it did to the tax. Igor's only on his second month of this, so he'll learn from it, and I like to have it in the file anyway.
>
> Heads up, the template is still all typed-in numbers, no formulas. I know, I know. It's on my January list.
>
> Marisol sets up the bank debits straight off the recap, so that's the page that really has to be right. Returns are due Monday the 21st and I'd like to submit on Thursday, so Tuesday end of day is great.
>
> What I need back is the one Excel file, saved as "Nov-2026 Sales Tax Batch - CHECKED".
>
> Everything's attached: the draft batch, the client reports (Franklin Coffee's is the csv), the use tax log, the client list and the desk card.
>
> Thanks, you're the best. There's leftover pan dulce in the kitchen.
>
> Tammy
>
> Tammy Sorensen  
> Tax Desk Manager, Cedar & Lake Enterprise Center  
> Minneapolis, MN

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1015\_Franklin\_Coffee\_daily\_sales\_2026-11.csv](inputs/1015_Franklin_Coffee_daily_sales_2026-11.csv) · CSV table, 4 KB
- [Nov-2026 Client Sales Reports.pdf](inputs/Nov-2026%20Client%20Sales%20Reports.pdf) · PDF, 336 KB
- [Nov-2026 Sales Tax Batch - DRAFT.xlsx](inputs/Nov-2026%20Sales%20Tax%20Batch%20-%20DRAFT.xlsx) · Excel workbook, 40 KB
- [Sales Tax Client List.xlsx](inputs/Sales%20Tax%20Client%20List.xlsx) · Excel workbook, 8 KB
- [Sales Tax Desk Card.pdf](inputs/Sales%20Tax%20Desk%20Card.pdf) · PDF, 36 KB
- [Use Tax Log.xlsx](inputs/Use%20Tax%20Log.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Nov-2026 Sales Tax Batch - CHECKED.xlsx](output/Nov-2026%20Sales%20Tax%20Batch%20-%20CHECKED.xlsx) · Excel workbook, 47 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Tammy,
>
> The November batch is checked, and all 16 returns now agree with the client reports, the use tax log and the recap. I made 11 corrections across 10 clients. **The recap total goes from \$34,193.98 to \$34,900.61, up \$706.63.** Marisol should set up the debits from this file, not the draft.
>
> | Client | What was wrong | Draft debit | Correct debit |
> |---|---|---|---|
> | Bloomington Laundromat | Total left out the last tax line | 1,026.15 | 1,055.39 |
> | Cedar Halal | All candy treated as exempt; only the EBT part is | 1,892.01 | 2,052.84 |
> | Corcoran Copy | Digits flipped on the recap; the return was right | 1,964.35 | 1,946.35 |
> | Franklin Coffee | Nov 29 and 30 left out, both registers | 3,255.33 | 3,534.11 |
> | Hodan Clothing | Had Riverside's \$1,895 use tax purchase | 1,303.49 | 1,132.46 |
> | Riverside Barber | Missing that same purchase | 993.47 | 1,164.50 |
> | Longfellow Furniture | St. Louis Park and St. Paul deliveries all put in Minneapolis | 2,567.89 | 2,618.83 |
> | Longfellow Furniture | Tax ID digits flipped; now 3360829, per the client list | – | – |
> | Minnehaha Auto | Gross receipts included sales tax; now \$34,938 | 1,477.31 | no change |
> | Tres Volcanes | Digits flipped on tortas and tamales | 1,162.97 | 1,195.46 |
> | La Golondrina | Liquor tax on beer and wine left off | 4,005.39 | 4,177.74 |
>
> Greenway, Lyn-Lake, Nokomis, Powderhorn, Second Season and Standish Tap had no changes.
>
> **One question for Carl at Minnehaha Auto:** his email says two exempt invoices for the school vans, but his register shows exempt parts on only one (24845). Was the other one labor only, or did he charge the school tax by mistake? I followed the register, and I don't think this needs to hold up Thursday.
>
> - **Shading and initials:** Every changed cell is yellow. AH 12/11/26 is in the checked-by spot on each return and each recap line; I left those unshaded so yellow only means a correction.
> - **Corrections tab:** It has everything you asked for, plus a short note on how to catch each one next time, for Igor. Below that, I compared each return to the tax the client says they collected, and all 16 are within a dollar.
> - **Template:** The numbers are still typed in, no formulas, so any later change has to be carried through to the recap by hand.
>
> The file is `output/Nov-2026 Sales Tax Batch - CHECKED.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 16 returns match what the clients sent, the math adds up, and the bank-debit page agrees with every return. Every keying error was fixed, shaded and explained, and the sheets are initialled.
- **Nothing** (counts). Every return matches what the client sent, the tax adds up, and the summary page used for bank debits agrees with the returns. Changes are shaded, signed off and clearly explained, with one minor client question noted.
- **Nothing**. All 16 returns agree with the client reports, the arithmetic checks, and the recap used for bank debits matches every return. Errors were fixed throughout, shaded, initialed and explained on the Corrections tab.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 16 returns match the client records, the math holds, and the recap used for bank debits is right at \$34,900.61. Every draft error was fixed, shaded yellow and clearly explained on the Corrections tab; nothing was found wrong.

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
| What it does best | It catches all the keying errors, carries each through to the recap, and proves every return against the tax the client collected. | It finds every keying error, carries each fix through to the recap, and proves all 16 returns against the tax clients collected. | It finds every keying error across the 16 returns, carries each fix through to the recap, and proves the results against tax each client collected. |
| What holds it back | The open question for Carl about a second exempt invoice sits in notes at the very bottom, where it is easily missed. | The Corrections tab is dense, and the one open question for a client sits in a note at the very bottom. | The Corrections tab is dense, with small wrapped text and a second tie-out table that takes some effort to read. |
| Why this grade | Every error found was fixed correctly through to the page that drives bank debits. The corrections log teaches the new keyer, and a tie-out of all 16 returns goes beyond what most checkers would supply. | All the errors were caught and fixed through to the page that drives bank debits. Changes are shaded and signed off, and the log teaches the new preparer. Most checkers would miss something or explain less. | All the planted-looking slips, including a flipped tax ID and a miscopied bank debit, were caught and fixed correctly. The recap can be used for payments as is, and the corrections list teaches the new preparer. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every return matches the client reports, the arithmetic holds, and the recap used for bank debits is correct. All draft errors were fixed, shaded and logged. The one open client question does not block filing.
- **Nothing** (counts). All 16 returns match the client reports, the math adds up, and the recap used for bank debits agrees with every return. Changes are shaded, initialed and logged. The one open client question need not delay filing.
- **Nothing**. Every return matches what the clients sent, the tax adds up, and the summary page used for bank debits agrees with each return. Changes are shaded, initialed and explained. The one open client question does not hold up filing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The checked workbook finds and fixes every error in the draft, carries each fix through to the summary page used for bank debits, and documents them clearly. All 16 returns match the client records and the \$34,900.61 total is right; nothing is wrong with it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It finds every planted keying error, carries each fix through to the recap, and ties all 16 returns to tax the clients collected. | It catches every planted error, carries each fix through to the recap, and proves all 16 returns against the tax clients actually collected. | It finds every error in the batch and carries each fix through the return to the recap, so the debit page can be relied on. |
| What holds it back | The Corrections tab is dense, and some rows group several changed tax lines together instead of listing each one. | The Corrections tab groups some changed lines together and is dense, so a trainee has to read it slowly. | The Corrections tab is dense, and summarising several tax lines as "all six" makes Igor look back at the return. |
| Why this grade | All eleven errors were caught and fixed through to the page that drives the bank debits. Sources are cited, a trainee can learn from the notes, and one sensible client question is raised. Most checkers would miss something. | Every error was found, fixed and traced to its source, so the bank debits can be set up safely. Most checkers would miss one or two, and few would add a full cross-check and teaching notes. | All eleven errors were found, fixed and traced to source, including the ones that don't change the tax. Every return adds up and matches the bank debit page. Most experienced checkers would miss one or explain less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 16 returns from the client reports, csv, use tax log and desk card: every Part A figure, location split, Part B amount, rate, line tax and total matches the submission
- Compared the recap with each return for gross, taxable, use tax and tax due: all 16 agree; totals 589,307 / 365,582 / 5,792 / 34,900.61 foot
- Franklin Coffee csv re-summed: 58 rows, 29 days x 2 registers, net 42,734.25, tax 3,534.01; matches the corrected return
- Read the Bloomington Laundromat scan as an image: the four column totals and the 1,055.10 tax collected match what was keyed and cited
- Re-added the Longfellow invoices by town and the 41 Minnehaha invoices, and re-tested tax on each: they support the location split and the 34,938 gross receipts
- Use tax log: Corcoran 2,150, Riverside 1,895, Powderhorn 1,284 and Standish 462.80 belong on November; resale, taxed and October items are correctly left off
- Tax IDs, legal names and recap client names checked against the client list: all match after the Longfellow ID fix
- Cell-by-cell comparison of draft and checked file: every changed figure, ID or label is shaded yellow, nothing else was altered, and AH 12/11/26 is on all 16 returns and all 16 recap lines
- Corrections tab: keyed and corrected values, sources, scan page numbers, tax effects (724.63 on returns, 706.63 on debits) and the 16-return tie-out all check
- Message figures, count of 11 corrections across 10 clients, the no-change list and the Minnehaha question agree with the files
- Viewed the recap, Corrections tab and Longfellow return as rendered pages: readable, nothing cut off

Inspector 2:

- Rebuilt all 16 returns from the client reports, csv, Use Tax Log and desk card: every Part A total, location split, Part B line and total tax matches to the cent.
- Recap against the returns: all 16 lines match, and the totals 589,307 / 365,582 / 5,792 / 34,900.61 foot.
- Checked MN tax IDs, legal names, addresses, client numbers and keyed-by details against the client list: all match, including the corrected Longfellow ID 3360829.
- Compared draft and checked workbooks cell by cell: every changed figure is yellow, no unchanged cell is shaded, and only the disclosed AH initials are unshaded.
- Franklin csv: 58 rows, net sales 42,734.25, tax 3,534.01; the omitted 11/29-11/30 rows come to 3,341.25, as stated.
- Re-footed the Minnehaha register (41 invoices) and the Longfellow invoice list by town: both agree with the reports and the returns. Gross of 34,937.87 is correct.
- Use tax: all eight November log entries are treated correctly. The October claims for Powderhorn and Hodan agree with the October tax paid.
- Corrections tab: keyed and corrected values, sources and tax effects agree with the draft and inputs; totals +724.63 and +706.63 foot; the count of 11 corrections across 10 clients is right.
- Tie-out table: tax collected per client and all differences recomputed, all within a dollar as claimed.
- Read the scanned laundromat tally, and viewed the rendered Recap, Longfellow and Corrections pages: all legible, nothing cut off.
- Checked the message's figures, the Minnehaha question, the file name and the tab order against the request: all in order.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Corrected recap totals for 16 returns: gross receipts 589,307 (draft 587,083), taxable sales 365,582 (draft 360,351), use tax purchases 5,792 (unchanged), total tax due \$34,900.61 (draft \$34,193.98, net +\$706.63).
   - The work **agrees**
2. 1007 Cedar Halal: all candy (1,926.10) was keyed as nontaxable food; only the 144.25 paid with EBT is nontaxable. Taxable sales 20,964.07 becomes 22,745.92; tax 1,892.01 becomes 2,052.84 (+160.83). 1037 Tres Volcanes: tortas & tamales keyed 7,486.25, report says 7,846.25 (transposed); gross 41,592 becomes 41,952; tax 1,162.97 becomes 1,195.46 (+32.49).
   - The work **agrees**
3. 1015 Franklin Coffee: draft sums the csv only through 11/28; adding 11/29 and 11/30 takes gross from 39,393.00 to 42,734.25, taxable from 36,069.75 to 39,159.00, tax from 3,255.33 to 3,534.11 (+278.78).
   - The work **agrees**
4. 1021 Hodan and 1022 Riverside: the 11/12 styling chairs invoice (1,895.00, no tax charged) belongs to Riverside but was keyed on Hodan. Hodan tax 1,303.49 becomes 1,132.46 (-171.03); Riverside 993.47 becomes 1,164.50 (+171.03). Hodan's own November log entry is for resale, so it owes no use tax.
   - The work **agrees**
5. 1026 Longfellow Furniture: every sale was put in Minneapolis. By delivery location it is Minneapolis 17,028.35, St. Louis Park 3,419.80, St. Paul 8,004.65. Minneapolis 85.14, St. Paul 120.08, Hennepin County 30.67, Hennepin transit 102.24, Ramsey transit 40.03; total 2,567.89 becomes 2,618.83 (+50.94). MN Tax ID also transposed: 3360892 should be 3360829 on the return and the recap.
   - The work **agrees**
6. 1049 La Golondrina: liquor gross receipts tax left off beer & wine of 6,893.75; 6,894 x 2.5% = 172.35; tax 4,005.39 becomes 4,177.74. 1003 Bloomington Laundromat: total tax misadded, leaves out the Metro housing line of 29.24; 1,026.15 becomes 1,055.39.
   - The work **agrees**
7. 1031 Minnehaha Auto: Part B gross receipts keyed as 36,415, the invoiced total including 1,477.30 sales tax; should be 34,938 (Part A total 34,937.87). No change in tax (1,477.31). 1012 Corcoran Copy: the return is right at 1,946.35 but the recap shows 1,964.35 (transposed, -18.00).
   - The work **agrees**
8. No corrections needed on 1018 Greenway Hardware (3,628.24), 1029 Lyn-Lake Nails (903.94), 1034 Nokomis Pet (2,227.74), 1040 Powderhorn Cycle (1,631.47), 1044 Second Season (1,227.59) and 1046 Standish Tap (4,926.64); the 1012 Corcoran return itself is also clean. Differences of under a dollar from register tax collected are rounding.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
