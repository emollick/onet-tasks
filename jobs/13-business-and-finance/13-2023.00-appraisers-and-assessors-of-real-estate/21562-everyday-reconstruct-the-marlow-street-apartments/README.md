# Reconstruct the Marlow Street apartments operating statement

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Appraisers and Assessors of Real Estate](../README.md) › everyday assignment for O\*NET task 21562

> **O\*NET task:** Examine income records and operating costs of income properties.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an estate's mixed-up apartment income and expense records into a clean, explained operating statement showing stabilized net operating income at the date of death. |
|:---|:---|
| Employer (invented) | Office of Dana Boudreaux, California Probate Referee, San Diego, CA |
| To hand over | Excel workbook with operating statement, rent roll analysis and ledger backup |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 13) |
| Left for a person after the AI | **20 minutes**, so 97.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dana Boudreaux <dana@boudreauxreferee.com>  
> **To:** Luis Perkins <luis@boudreauxreferee.com>  
> **Date:** Tuesday, December 8, 2026, 9:14 AM  
> **Subject:** Harvey estate, Marlow St income and expenses
>
> Morning Luis,
>
> Grace finally got us the last of the records on the Evelyn Harvey estate, so Marlow St is ready to go. It's the 14-unit in North Park, date of death October 3, 2026. Could you go through the income and expense records and build the reconstructed operating statement?
>
> One Excel workbook, please:
>
> - The statement up front: 2023 to 2025 from the CPA's schedules, the trailing 12 as Grace booked it, your adjustments, the adjusted trailing 12, and stabilized as of the date of death. Give me per unit and percent of EGI on the stabilized column.
> - Rent roll analysis behind that.
> - The ledger backup, sorted so I can trace any number to the entries in it.
>
> Put a line or two of why next to each adjustment and each stabilized figure. Debra Martin is the estate's attorney and the heirs will be asking her questions, and I'd like to answer straight from the sheet.
>
> Usual house rules. Leased units go in at contract rent. Anything vacant, family-occupied or owner-used goes in at market. Ad valorem tax stays out because I'll load the cap rate for it, but the fixed charges on the bill are an expense. Reserves go above the NOI line. Pull market rents, vacancy, management and reserves from our comps file.
>
> Stop at NOI. I'm doing the sales comps and the cap rate myself.
>
> End of day Monday would be great. Debra wants the inventory filed in January, so we've got a little slack if something turns ugly.
>
> Thanks,  
> Dana
>
> Attached:
> - Marlow_ledger_Oct25-Sep26.xlsx
> - Marlow_rent_sheet_Oct2026.xlsx
> - CPA_rental_schedules_2023-2025.pdf
> - Insurance_renewal_dec_2026.pdf
> - Tax_bill_2026-27_Marlow.pdf
> - Grace_Wood_email_2026-12-03.eml
> - Office_apartment_comps_2026.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CPA\_rental\_schedules\_2023-2025.pdf](inputs/CPA_rental_schedules_2023-2025.pdf) · PDF, 5 KB
- [Grace\_Wood\_email\_2026-12-03.eml](inputs/Grace_Wood_email_2026-12-03.eml) · email, 2 KB
- [Insurance\_renewal\_dec\_2026.pdf](inputs/Insurance_renewal_dec_2026.pdf) · PDF, 4 KB
- [Marlow\_ledger\_Oct25-Sep26.xlsx](inputs/Marlow_ledger_Oct25-Sep26.xlsx) · Excel workbook, 33 KB
- [Marlow\_rent\_sheet\_Oct2026.xlsx](inputs/Marlow_rent_sheet_Oct2026.xlsx) · Excel workbook, 8 KB
- [Office\_apartment\_comps\_2026.xlsx](inputs/Office_apartment_comps_2026.xlsx) · Excel workbook, 12 KB
- [Tax\_bill\_2026-27\_Marlow.pdf](inputs/Tax_bill_2026-27_Marlow.pdf) · PDF, 4 KB · marked "simulated" for this repository

## What the AI handed in

Files ([as text](output-as-text.md)):

- [4116\_Marlow\_St\_Reconstructed\_Operating\_Statement.xlsx](output/4116_Marlow_St_Reconstructed_Operating_Statement.xlsx) · Excel workbook, 98 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dana,
>
> The Marlow St workbook is done. **Stabilized NOI as of October 3, 2026 is \$259,425**, or \$18,530 a unit, before ad valorem tax.
>
> | | Trailing 12 as booked | Adjusted trailing 12 | Stabilized |
> |---|---|---|---|
> | Effective gross income | 361,531 | 337,996 | 354,634 |
> | Operating expenses | 130,947 | 71,244 | 95,209 |
> | NOI | 230,584 | 266,752 | 259,425 |
>
> Stabilized NOI is below the adjusted trailing 12 mainly because of 4% vacancy, 5% management and \$300 a unit in reserves. Evelyn managed for free and nothing was set aside. A table under the statement walks from one NOI to the other, which should help with the heirs.
>
> The CPA columns tie to the printed schedules, and all 488 of Grace's entries tie to her accounts. Each statement line links to its ledger rows.
>
> **Please check these calls:**
> - **Bookkeeping is zero in the stabilized column.** I treated it as covered by the management fee. Putting Grace's Marlow half back lowers NOI by \$2,160.
> - **Repairs are \$750 a unit, below our comps' low of \$860.** I followed the building's own four-period history. At the comps' median, NOI drops about \$3,000.
> - **#9 and #13 are at \$2,250 a month.** That assumes ordinary, rent-ready condition. I had nothing on #9's condition, so please look when you inspect.
> - **Insurance is the full new premium, \$15,316.** It went up 29% in August.
>
> **For Debra:**
> - The rent sheet shows \$16,795 in tenant deposits. They were never kept in a separate account.
> - #5 owed \$475 on October 3 and paid it October 9. She may want it on the inventory.
> - The grandson in #9 pays \$900 with nothing in writing. Using market rent there adds about \$14,800 to NOI. Whether his rent can be raised that far is a legal question for her.
> - The CPA notes no wage was reported for Joe's \$700 a month credit. I found no payroll tax or workers' comp in the records and added none.
>
> For your cap rate load, the 2026-27 bill shows a rate of 1.19423%. The \$644 of fixed charges is already in expenses.
>
> The file is `output/4116_Marlow_St_Reconstructed_Operating_Statement.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures tie to the source records, the house rules are followed and each number is explained. The repairs allowance is low against similar buildings, but it exceeds this building's own four-year history and the sheet says so openly.
- **Nothing** (counts). The figures match the source records, follow the house rules and carry clear reasons. The repairs figure is lowish, but it rests on four years of actual costs, and the sheet openly says it falls below comparable buildings.
- **Nothing**. Everything requested is there, the totals match the source records and the house rules are followed. Repairs are lower than at similar buildings, but they follow four periods of actual costs, the gap is disclosed, and income barely changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Repairs are set at \$750 a unit, below every comparable building (lowest \$860). The note credits separate reserves and a resident caretaker, but all the comparables also carry reserves and five of seven have on-site managers, so the gap is not really explained. *(reasoning or advice)*

The verdict: A dependable, well-explained statement: every ledger entry traces, personal and one-time items are correctly removed, the house rules are followed, and it stops at a supportable net income of \$259,425. The only weak spot is a thin explanation for the low repairs figure.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every figure ties back to specific ledger entries through live links, with plain reasons the appraiser can read straight to the attorney. | Every figure traces by formula and row link to the ledger, ties to the source books, and carries a short plain reason. | Every statement figure traces by formula and link to tagged ledger entries, with a plain reason beside each adjustment and stabilized number. |
| What holds it back | Repairs at \$750 a unit sit below every comparable building, and the reason given does not fully explain the gap. | Repairs at \$750 a unit sit below every comparable building, and the stated reasons do not fully explain the gap. | Stabilized repairs of \$750 a unit sit below every comparable building, and the explanation given does not really justify the gap. |
| Why this grade | It separates the owner's personal, one-time and capital items correctly, follows every house rule, and reconciles to both source books. It also flags useful points for the attorney. The one soft spot, a low repairs figure, is openly disclosed. | It separates the owner's personal, one-time and capital items correctly, follows every house rule, explains each figure and proves its totals. Most professionals would leave more loose ends; only the light repairs figure invites a question. | It separates the owner's personal, one-time and capital items correctly, follows every house rule, ties to the accountant's and bookkeeper's totals, and explains each number plainly. Only the slightly low repairs figure invites a question. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The statement follows every house rule, matches the source records and explains each figure. One supporting reason for the low repairs figure is weak, but the building's own history backs it and the message flags it openly.
- **Nothing** (the middle answer). Every column ties to the accountant's schedules and the ledger, house rules are followed and each figure is explained. The low repairs figure rests on the building's own history, is openly flagged, and moves income about 1%.
- **Nothing**. The figures match the source records, the house rules were followed and every number can be traced. The low repairs figure rests on the building's own history, and the message openly flags it with its small effect.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Rewrite the repairs note beside the figure, dropping the reserves and caretaker excuses, resting \$750 on the building's four-period history and saying plainly that every comparable spends more.
- **20 minutes** (counts). Drop the reserves and caretaker excuse, then either justify \$750 solely by the building's own repair history or raise it to the comparables' range, updating notes, totals and message.
- **20 minutes**. Rewrite the repairs note to rest on the building's own four-period cost history, or raise the figure toward the comparables, then update the comparison comment, totals and cover message to match.

### Confirmed mistakes

Mistakes that matter:

1. The sheet excuses repairs of \$750 a unit, below every comparable building, by citing separate reserves and an on-site caretaker. The comparables have reserves too, and five of seven have on-site managers, yet spend \$860 or more. Only the building's own history supports the figure. *(reasoning or advice)*

The verdict: A careful, traceable statement: every ledger entry ties out, personal and one-time items are correctly removed, and the \$259,425 net income is well supported. Its one weak spot is the explanation for unusually low repair costs, which the office's own comparable buildings contradict.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every statement figure traces to tagged ledger entries, with personal, capital, deposit and one-time items correctly removed and a plain reason beside each. | Every figure traces by link to sorted ledger entries, with a short plain reason beside each adjustment and stabilized number. | Every figure traces by link to sorted ledger entries, and all the personal, capital, deposit and one-time items are correctly removed with plain reasons. |
| What holds it back | Repairs at \$750 a unit sit below every comparable, and the reasons given about reserves and the caretaker do not hold up. | Repairs at \$750 a unit sit below every comparable building, and the sheet defends this with reserves and a caretaker the comparables also have. | Repairs at \$750 a unit sit below every comparable, and the sheet justifies this with reasons the comparables themselves contradict. |
| Why this grade | It catches nearly every trap in messy books, follows the house rules, ties to the source records and explains itself to heirs. The weakly defended repairs figure moves income only about 1% and is openly flagged. | It separates the owner's personal, one-time and capital items correctly, follows the house rules and ties to the source books. The thinly defended repairs figure is flagged in the message and moves income only about \$3,000. | It follows every house rule, catches the traps in mixed personal and building records, and ties to source. The weak repairs reasoning moves income only about 1%, and the cover message openly flags that figure. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 488 ledger entries (date, number, name, memo, amount) to Grace's file by row: no differences, and kept plus taken-out equals booked on every entry
- Checked the CPA columns against the PDF: net of 191,163, 197,352 and 207,684 ties, and the caretaker gross-up is NOI-neutral
- Checked adjustments A1 to A22 against Grace's email and the ledger memos: all personal, capital, deposit, transfer, claim, mortgage and tax items are caught, and the 36,167.93 total ties
- Recomputed the rent roll: 12 units at contract, #9 and #13 at 2,250, garage F at 150, giving 356,520 and 10,140 a year
- Recomputed stabilized vacancy 14,666, EGI 354,634, management 17,732, reserves 4,200, expenses 95,209 and NOI 259,425: all correct
- Checked insurance (15,316), fixed charges (644.32), trash (12 x 561) and the tax rate against the source documents: correct
- Compared the rent survey and expense comps on Market Support with the office file: no differences, and the medians are right
- Checked ledger row references and links on Statement and Adjustments: they point to the right blocks
- Checked the message's figures (16,795 deposits, 14,800 for #9, 3,000 for repairs at the median, 29% insurance rise): correct
- Rendered the Statement, Rent Roll and Adjustments pages: readable, with no cut-off text
- Tested the reasons given for stabilized repairs against the comps: the reasons do not hold up

Inspector 2:

- Compared all 488 ledger entries with Grace's file on date, account, name, memo and amount: all match, with none missing or duplicated. Net income ties at 156,273.74.
- Recalculated the workbook in LibreOffice: every figure matches and there are no error cells.
- Checked the CPA columns for 2023 to 2025 against the PDF: every line and the net figures 191,163, 197,352 and 207,684 tie. The caretaker credit is grossed up evenly on both sides.
- Reworked the rent roll: 12 leased units at 25,210 a month, plus #9 and #13 at 2,250, gives 356,520 a year. Garages at 695 plus 150 give 10,140. Contract and market rents follow the house rules.
- Checked the adjustments against Grace's email and the ledger memos: deposit, savings transfer, insurance claim and pipe break, house utilities, the two 'card' Home Depot charges, Palo Verde items, roof, water heater, appliances and flooring, mortgage, depreciation and deposit refunds. All are handled correctly.
- Recomputed the comps medians and ranges: vacancy 4%, management 5%, reserves \$300, market rents 2,250 and 150, total expenses 6,373 to 7,214 a unit. All are correct.
- Insurance of 15,316 and fixed charges of 644.32 tie to the policy declarations and the tax bill. Ad valorem tax is excluded and reserves sit above NOI, as asked.
- Rebuilt stabilized EGI of 354,634, expenses of 95,209 and NOI of 259,425, and the walk from the adjusted trailing 12. All agree with the workbook and the message.
- Tested the ledger row references and links on the Statement and Adjustments tabs: they point to the right entries and totals.
- Checked the message's claims: deposits of 16,795, the #9 effect of about 14,800, the 2,160 bookkeeping effect, about 3,000 for repairs at the comps' median, and the 29% insurance increase. All are correct, and the below-comps repairs figure is openly disclosed as a judgment call.
- Viewed the page images for the Statement, Rent Roll and Adjustments tabs and a sample Ledger page: readable, with nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Trailing 12 as booked: income 361,531.10, expenses 205,257.36, net 156,273.74, matching the ledger totals.
   - The work **agrees**
2. Adjusted trailing 12 income is 329,596.10 as collected, after removing the #6 security deposit (2,195), the insurance claim payment (4,740) and Evelyn Harvey's transfer for the roof (25,000). It is 337,996.10 after grossing up the manager's rent credit (700 x 12 = 8,400).
   - The work **agrees**
3. Booked expenses removed: personal items 14,782.23 plus half the bookkeeping 2,160; loan P&I 40,953.24; depreciation 9,870; capital items 43,508 (roof 31,800, water heater 6,950, unit 13 flooring 3,180, refrigerator 849, range 729); pipe break 7,240; deposit refunds 2,830; ad valorem tax 21,069.44. This leaves 62,844.45, or 71,244.45 with the 8,400 manager credit added, before imputed management and reserves. Small appliances may reasonably be left in repairs, and bookkeeping may be treated as replaced by the management fee.
   - The work **agrees**
4. Stabilized potential rent is about 356,520 a year for apartments: 12 leased units at contract total 25,210 a month (unit 1 at 2,150 gross, unit 7 at the full 2,120 contract rent), plus units 9 and 13 at market of about 2,250 each (2,225 to 2,275 supportable). Garages add about 10,140 (695 contract plus about 150 for garage F, x 12).
   - The work **agrees**
5. Stabilized insurance is 15,316, the full annual renewal premium, not the 13,593 paid in the trailing 12 (half old premium 5,935 plus half new premium 7,658).
   - The work **agrees**
6. Stabilized property tax line is 644.32, the fixed charges on the 2026-27 bill. Ad valorem tax of 21,490.84 is left out. Trash annualizes to 6,732 at the July 2026 rate of 561 a month.
   - The work **agrees**
7. Lines not in the owner's books must be imputed: off-site management at about 5% of EGI (about 17,700; comps 4.5% to 5.5%), on-site manager credit 8,400 plus the 300 bonus, and reserves of about 300 a unit or 4,200 (comps 250 to 350).
   - The work **agrees**
8. Stabilized result: at 4% vacancy and collection loss (comps 3% to 5%), EGI is about 354,600, expenses about 96,000 (about 6,850 a unit, 27% of EGI) and NOI about 258,700. Supportable judgments put NOI at roughly 250,000 to 266,000. No value or cap rate is concluded.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
