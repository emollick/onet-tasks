# Prepare a client's annual duty drawback claim

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Customs Brokers](../README.md) › everyday assignment for O\*NET task 15943

> **O\*NET task:** Apply for tariff concessions or for duty drawbacks and other refunds.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a complete claim workbook to recover import duties and fees on rescue bags that were imported, stored unused, and then exported. |
|:---|:---|
| Employer (invented) | Mill Creek Warehouse & Customs Services, Inc., Nashville, TN |
| To hand over | Excel drawback claim workbook |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Luis Lawrence  
> **From:** Amber OBrien, Customs Desk, Mill Creek Warehouse & Customs Services  
> **Date:** Tuesday, July 14, 2026  
> **Re:** Harpeth Response Gear, FY25 drawback claim is yours now
>
> Luis,
>
> Sorry to drop this on you. I'm on the FDA holds from tomorrow and have to be in the next meeting in four minutes.
>
> Harpeth (rescue and EMS bags, they store with us) needs its yearly drawback claim built. It's unused merchandise, direct ID by lot, for everything exported July 1, 2024 through June 30, 2025. I've pulled all the data but haven't started the claim.
>
> Please fill in our claim template completely and hand it to Theresa Soto as one Excel file, `HRG_FY25_drawback_claim.xlsx`. She reviews it, signs and transmits on Friday, July 24. We can't slip past that, some of the 2021 stock is close to its time limit. Leave her signature line blank.
>
> In the folder:
>
> - `ACE_entry_summary_HRG_2021-2024.xlsx`: what was paid, header and line level
> - `WMS_lot_receipts_HRG.csv`: ties each lot to its entry line and invoice price
> - `WMS_export_register_HRG_FY25.csv`: every order that left for outside the 50 states. Ravi Garcia pulled it by ship date, not export date
> - `HRG_drawback_client_sheet.docx`: claimant, bond, privileges, claim number
> - `RE_FY25_drawback_questions.eml`: Marcus Wright at Harpeth answering my questions on the odd orders
> - `MCWC_drawback_claim_template.xlsx`: the template, rounding rules on the last tab
>
> Claim duty, 301, MPF and HMF wherever they're recoverable. Not every line on the register will qualify. Those go on the Not claimed tab, with reasons in plain words, because Marcus gets that tab for his finance people.
>
> Proof of export is all imaged and checked, so no need to chase paper.
>
> Thanks, I owe you one.
>
> Amber

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACE\_entry\_summary\_HRG\_2021-2024.xlsx](inputs/ACE_entry_summary_HRG_2021-2024.xlsx) · Excel workbook, 11 KB
- [HRG\_drawback\_client\_sheet.docx](inputs/HRG_drawback_client_sheet.docx) · Word document, 37 KB
- [MCWC\_drawback\_claim\_template.xlsx](inputs/MCWC_drawback_claim_template.xlsx) · Excel workbook, 14 KB
- [RE\_FY25\_drawback\_questions.eml](inputs/RE_FY25_drawback_questions.eml) · email, 2 KB
- [WMS\_export\_register\_HRG\_FY25.csv](inputs/WMS_export_register_HRG_FY25.csv) · CSV table, 18 KB
- [WMS\_lot\_receipts\_HRG.csv](inputs/WMS_lot_receipts_HRG.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HRG\_FY25\_drawback\_claim.xlsx](output/HRG_FY25_drawback_claim.xlsx) · Excel workbook, 41 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The FY25 claim workbook is complete and ready for Theresa Soto's review. Her signature line is blank. The total drawback claimed is **\$27,849.68**.
>
> | | Claimed (99%) |
> |---|---|
> | Regular duty | \$14,446.21 |
> | Section 301 | \$13,045.36 |
> | MPF | \$262.36 |
> | HMF | \$95.75 |
>
> It covers 76 of the 94 register lines: 2,417 units, 24 export shipments and 12 import entries. The oldest entry claimed, W4K-3112607-5, must be filed by **08/03/2026**. It carries \$2,256.61 of the claim.
>
> **Not claimed (18 lines)**
>
> | Reason | Lines | Refund value |
> |---|---|---|
> | Puerto Rico, which is not an export | 6 | |
> | SO-59416, exported 07/03/2025; belongs on the FY26 claim | 4 | \$1,211.04 |
> | US-made pouches | 3 | |
> | Duty-free Mexican bags, nothing paid | 2 | |
> | Import entry past five years | 2 | \$1,102.57 |
> | Used instructor bags (SO-59180) | 1 | \$260.37 |
>
> **Before Friday, July 24**
> 1. **Orders may be missing.** Ravi's register runs by ship date and starts 07/09/2024. Anything shipped in late June 2024 but exported on or after July 1 would not be on it. Please ask him for those orders, and check they weren't already on the FY24 claim.
> 2. **Two lines expired before this reached us.** Entry W4K-3108842-4 was imported 06/21/2021, so its last day was 06/21/2026. That affects 26 bags on SO-58306 and SO-58376. Theresa should know before Marcus gets the Not claimed tab, because his finance people may ask why it wasn't filed sooner.
> 3. **FY26 has the same August 3 deadline.** Any bags from lots 210803-01 and 210803-02 exported since July 1, 2025 must also be filed by 08/03/2026. That claim hasn't been started.
>
> **Judgment calls for Theresa to check**
> - **MPF:** I used the amount actually paid on each entry, split by line value. The ACE line amounts don't reflect the MPF cap or minimum on four of the entries.
> - **Canada:** I claimed these in full as exported in the same condition, treating the Québec hangtags as labeling only. I cited 19 CFR 182.45(b) from memory, so please confirm it.
> - **Warranty bags (SO-58896):** I claimed these. They were new and exported, and the zero price doesn't affect the refund.
> - **Preparer line:** It reads Luis Lawrence, 07/14/2026. Change the date if needed.
>
> The workbook is `output/HRG_FY25_drawback_claim.xlsx`.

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

- **Nothing**. Recalculating every refund from the source files gave the same \$27,849.68. All 94 shipment lines are accounted for, the 18 left off are rightly excluded and clearly explained, and the signature line is blank as asked.
- **Nothing** (counts). All 94 shipment lines are accounted for, the \$27,849.68 refund recalculates to the cent, exclusions are correct and plainly explained, and the signature line is blank. It can go straight to Theresa for review.
- **Nothing**. Recalculating every shipment from the source records gave the same refund, \$27,849.68. The right shipments were left out, with clear reasons. The form is complete and the signature line is blank, ready for Theresa's review.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The claim is complete and correct: all 94 shipment lines are accounted for, the \$27,849.68 refund recalculates to the cent, and the 18 lines left out have sound, plainly worded reasons. No mistakes were found, and the signature line is blank as asked.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every refund row matches an independent recalculation to the cent, and all 18 ineligible register lines are correctly excluded with plain reasons. | All 76 claimed rows and the \$27,849.68 total match an independent recalculation to the cent, with every ineligible shipment correctly left out. | Every one of the 94 register lines is correctly claimed or excluded, and the \$27,849.68 refund recomputes to the cent under the desk's rounding rules. |
| What holds it back | It gives the reviewer no short note on judgment calls or the August 3, 2026 deadline beyond the header field. | It gives Theresa no short flag on judgment calls, such as the August 3, 2026 deadline or the late 2021 import. | It gives Theresa no short reviewer note on the judgment calls, such as the capped processing fee or the August 3 deadline. |
| Why this grade | The \$27,849.68 claim is right to the cent. It catches every trap: expired imports, Puerto Rico, used demo bags, duty-free goods and late exports. The template is complete, uses live formulas and is ready for review and signature. | Every refund figure checks out, all 94 shipment lines are accounted for, and each trap (Puerto Rico, expired imports, used demo bags, late exports) was caught and explained plainly. Theresa could review and sign it as it stands. | The claim can be signed and filed as it stands. It avoids the traps in the files: expired stock, Puerto Rico, used demo bags, late exports and capped fees. Exclusions are explained plainly for the client's finance staff. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 76 claimed lines from the source records and matched the \$27,849.68 total to the cent. The 18 exclusions are correct and plainly explained, the form is complete, and the signature is left blank for Theresa.
- **Nothing** (counts). I recalculated every refund line from the source files and all matched to the cent. The right orders were excluded, with plain reasons. The form is complete, unsigned as asked, and open questions are clearly flagged for the reviewer.
- **Nothing**. I recalculated the whole claim from the source files and it matches to the cent. The right orders are excluded with plain reasons, the template is complete, the signature is blank, and the open questions are clearly flagged for the reviewer.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The claim is complete and correct: the \$27,849.68 refund recalculates to the cent, and all 94 register lines are properly claimed or excluded with plain reasons. The message also flags the August 3 deadline and possible missing orders. Nothing wrong was found.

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
| What it does best | Every exclusion is right and the \$27,849.68 total, split across four duty and fee classes, matches an independent recalculation to the cent. | Every one of the 76 claimed lines recalculates to the cent, with the right 18 lines left off and the capped processing fee handled correctly. | The claim total is right to the cent, with every ineligible line caught and the fee caps on each import entry handled properly. |
| What holds it back | The judgment calls and the possible missing late-June 2024 orders appear only in the message, and one legal citation is left for Theresa to confirm. | The Canada legal citation was given from memory and left for the reviewer to confirm, rather than checked before handing over. | The Canada legal citation was written from memory and left for Theresa to confirm, though it sits in the claim header. |
| Why this grade | The claim is complete, correct to the cent and ready to review. It avoids every trap in the records, explains exclusions plainly, and warns of missing orders and an urgent August deadline most preparers would overlook. | The refund total is right to the cent, every trap in the records was caught, reasons are in plain words, and it warns of possibly missing orders and the August 3 deadline. Most professionals would slip somewhere. | My own recalculation matched the \$27,849.68 exactly. All 18 excluded lines are correct and plainly explained. It also warns of orders possibly missing from the export list and of a second August 3 deadline most preparers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole claim from the ACE, lot and register files before comparing: 76 lines, 2,417 units, 24 shipments, 12 entries, \$27,849.68. All match.
- Checked class totals independently: duty \$14,446.21, Sec. 301 \$13,045.36, MPF \$262.36, HMF \$95.75. All match, as does each entry's subtotal.
- Compared all 76 Exports rows field by field with the register: no differences in dates, BOL/AWB/PRO, ITN, consignee, HTS, lot or quantity.
- Compared all 76 Trace rows with the lot file and my own refund figures in all four classes: no differences.
- Checked desk-note rules: lot invoice value used, six-decimal unit amounts, four-decimal MPF ratio, 99% rounded per row and class. All followed.
- Reconciled lot values and quantities to ACE entry lines: every line ties.
- Checked MPF: paid header amount used and split by value. Four entries differ from the ACE line sums because of the cap or minimum, as the message says.
- Checked all 18 Not claimed lines: US-made 3, Puerto Rico 6, duty-free Mexican 2, past five years 2, used 1, exported 07/03/2025 4. Reasons are correct.
- Checked message refund values for lines left off: \$1,211.04, \$1,102.57 and \$260.37. All match.
- Checked five-year dates: the 06/21/2021 import is out of time at the 07/24/2026 filing, and the 08/03/2021 import expires 08/03/2026. Both are right.
- Read 19 CFR 182.45(b): it covers same-condition exports to Canada under 1313(j)(1) and lists labelling as allowed. The citation is correct.
- Checked Header against the client sheet: claim number, IRS number, bond, surety, privileges, office and address all match. Signature line is blank.
- Checked template tabs, column headings and formulas, and viewed page images of every tab except Desk notes: structure kept, no error values, readable.

Inspector 2:

- Rebuilt the claim from the register, lot file and ACE data under the desk-note rounding rules: 76 lines, 2,417 units, duty 14,446.21, Sec. 301 13,045.36, MPF 262.36, HMF 95.75, total 27,849.68. All match the workbook and the message.
- Compared every Exports row with the register (dates, BOL/AWB/PRO, ITN, consignee, SKU, HTS, lot, qty, USMCA flag): no differences.
- Compared all 76 Trace rows with my own lot, entry line, unit value and four rounded refund figures: no differences. Formulas are consistent down every column.
- Checked all 17 Entry lines rows against ACE for port, date, HTS, origin, value, qty, duty, 301, entry MPF and line HMF: all match.
- Checked MPF cap and minimum: four entries have line MPF that does not reflect the amount paid (W4K-3140915-8, 9SR-2004471-3, 9SR-2005138-7, 9SR-2009845-3). The message says four, and the workbook uses the amount actually paid.
- Checked the Totals by-entry table: all 12 entries match my figures and sum to the claim total.
- Sorted the exclusions independently: 6 Puerto Rico, 4 exported 07/03/2025, 3 US-made, 2 duty-free Mexican, 2 past five years, 1 used. The same 18 lines are on Not claimed, with correct details and reasons.
- Recomputed the refund values quoted in the message for excluded lines: 1,211.04, 1,102.57 and 260.37 all agree.
- Checked the five-year dates: 06/21/2026 has expired and 08/03/2026 is the earliest live deadline. Both are correct.
- Counted 12 import entries and 24 export shipments: both agree with the Header.
- Checked Header claimant, bond, privilege references, claim number and office against the client sheet: all match. The signature line is blank.
- Looked up 19 CFR 182.45(b): same-condition goods exported to Canada get full drawback, and labelling is allowed. The citation is right.
- Looked up 19 CFR 190.3: MPF and HMF are both eligible for drawback.
- Compared the workbook with the template: tab names, column headings and desk notes are unchanged.
- Viewed the page images for Header, Entry lines, Trace, Totals, Not claimed and the first Exports page: readable, with nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total drawback claimed is \$27,849.68 (allow a few dollars for rounding): regular duty \$14,446.21, Section 301 \$13,045.36, MPF \$262.36, HMF \$95.75. It is 99% of amounts paid, by lot at invoice unit price, under 19 U.S.C. 1313(j)(1).
   - The work **agrees**
2. 76 of the 94 register rows are claimed: 2,417 units on 24 orders, traced to 12 import entries and 17 entry lines.
   - The work **agrees**
3. 18 rows are not claimed: US-made insert sets (3 rows, 200 units); shipments to Puerto Rico, which is inside US customs territory (6 rows, 90 units); lot 210621-01 imported 06/21/2021, past five years at filing (2 rows, 26 units); used instructor bags on SO-59180 (1 row, 6 units); Mexican AED bags entered free of duty and MPF (2 rows, 54 units); SO-59416 exported 07/03/2025, after the period, so held for the FY26 claim (4 rows, 130 units).
   - The work **agrees**
4. Lot 210803-01, imported 08/03/2021, still qualifies (4 rows, 52 units, \$2,256.61). It is the earliest import on the claim, and the claim must be filed by 08/03/2026, so the July 24 date works.
   - The work **agrees**
5. MPF is shared out from the amount actually paid on the entry, not the line amounts. Entries W4K-3140915-8 (\$538.40), 9SR-2004471-3 (\$575.35) and 9SR-2009845-3 (\$614.35) hit the maximum, and air entry 9SR-2005138-7 paid the \$29.66 minimum. Using the uncapped line amounts would give about \$271.87 of MPF instead of \$262.36.
   - The work **agrees**
6. Canadian exports stay in at the full 99% (about \$7,824.60), because unused goods exported in the same condition are outside the USMCA drawback limit and adding a hangtag does not change condition. The no-charge warranty replacements on SO-58896 also qualify, as new unused goods.
   - The work **agrees**
7. Lots that share an entry line are valued at their own invoice price. Averaging across the line would overstate the claim at about \$28,393.65. Vietnamese lots carry no Section 301 duty, and the air entry carries no HMF.
   - The work **agrees**
8. Header: claim 9SR-4000318-6, Chicago port 3901, claimant ID 62-184730500, accelerated payment CHI-AP-23-0418, waiver of prior notice CHI-WPN-23-0417, bond 23D004186 for \$200,000, which covers this claim plus the unliquidated FY24 payment of \$22,641.18. The broker signature is left blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
