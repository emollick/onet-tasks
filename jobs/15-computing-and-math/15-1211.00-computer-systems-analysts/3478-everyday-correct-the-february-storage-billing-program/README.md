# Correct the February storage billing program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3478

> **O\*NET task:** Review and analyze computer printouts and performance indicators to locate code problems, and correct errors by correcting codes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find and fix every fault in a warehouse billing program from its run listing and source, then rerun a customer's February invoice and document each correction. |
|:---|:---|
| Employer (invented) | Palo Verde Distribution Services, Phoenix, AZ |
| To hand over | Corrected Python program, rerun invoice file and listing, and Word correction list |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Svetlana Phillips, Director of Logistics Finance, Halden Marsh Home Products  
> **To:** Josiah Perez, Billing Systems, Palo Verde Distribution Services <josiah.perez@pvds-logistics.com>  
> **Cc:** Patrick Alvarado <patrick.alvarado@pvds-logistics.com>  
> **Date:** Thursday, March 5, 2026  
> **Subject:** Invoice HMH-202602-00, correction of STGBILL
>
> Josiah,
>
> We will not pay invoice HMH-202602-00 (\$171,248.85) as issued. It does not follow Exhibit B, its detail file does not foot to its total, and it reached our portal at 6:02 on March 2 against a 6:00 cutoff.
>
> Patrick has sent me the STGBILL 4.2 source, the March 2 run listing, the WMS transmittal and the files the job read. All are attached, with Exhibit B and 13 items I checked by hand. My items are a sample. I expect every fault in the program to be found and corrected, including any that ran in our favor. The extract and the rate table are right. Leave them as they are.
>
> By noon Monday, March 9, send:
>
> 1. **stgbill.py**, corrected, as release 4.3 with the change log brought up to date. It must run from the same command line and write the same two files in the same layout. Step 030 must come back under your 60-second limit.
> 2. **HMH_202602_R1_INVDTL.csv** and **HMH_202602_R1_PRTOUT.txt**, from a run of 4.3 as revision 1. The listing must be in balance, and its opening and closing pallets must agree with the WMS stock status in every class.
> 3. **A correction list**, Word, two pages at most. For each fault: where it is in the program, what in the listing or the files shows it, what you changed, and its dollar effect on February. Work the dollar effects one after another so that they add to the difference between the two invoice totals. State the step 030 figures before and after.
>
> My controller and our auditors will read the list, so write it for people who know the agreement but not the program.
>
> This covers February only. Patrick and I will deal with earlier months separately.
>
> Svetlana Phillips

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Agreement\_PVDS-25-0417\_Exhibit\_B.pdf](inputs/Agreement_PVDS-25-0417_Exhibit_B.pdf) · PDF, 6 KB
- [HMH-202602-00\_sample\_check.xlsx](inputs/HMH-202602-00_sample_check.xlsx) · Excel workbook, 9 KB
- [HMH\_202602\_R0\_LISTING.txt](inputs/HMH_202602_R0_LISTING.txt) · text, 13 KB
- [HMH\_LOTS\_20260301.csv](inputs/HMH_LOTS_20260301.csv) · CSV table, 181 KB
- [HMH\_RATES.csv](inputs/HMH_RATES.csv) · CSV table, 1 KB
- [HMH\_TXNS\_20260301.csv](inputs/HMH_TXNS_20260301.csv) · CSV table, 1.1 MB
- [WMSX210\_TRANSMITTAL\_20260302.txt](inputs/WMSX210_TRANSMITTAL_20260302.txt) · text, 3 KB
- [stgbill.py](inputs/stgbill.py) · Python code, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HMH\_202602\_R1\_Correction\_List.docx](output/HMH_202602_R1_Correction_List.docx) · Word document, 40 KB
- [HMH\_202602\_R1\_INVDTL.csv](output/HMH_202602_R1_INVDTL.csv) · CSV table, 486 KB
- [HMH\_202602\_R1\_PRTOUT.txt](output/HMH_202602_R1_PRTOUT.txt) · text, 6 KB
- [stgbill.py](output/stgbill.py) · Python code, 19 KB

HMH\_202602\_R1\_Correction\_List.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HMH_202602_R1_Correction_List.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HMH_202602_R1_Correction_List.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Svetlana,
>
> The corrected invoice, HMH-202602-01, is **\$155,854.53**. That is \$15,394.32 less than the \$171,248.85 we issued, and it replaces HMH-202602-00 in full.
>
> I found and corrected ten faults. These seven change the February total:
>
> | Fault | Effect on February |
> |---|---|
> | Invoice total added unrounded amounts | −\$3.22 |
> | Exact half cents rounded down | +\$6.75 |
> | Negative adjustments and shipment corrections read as zero | −\$4,212.92 |
> | Opening pallets counted at the close of February 1, not January 31 | −\$968.15 |
> | February 16 rates applied to the whole month | −\$3,734.36 |
> | Receipts on the 15th charged a half month | +\$422.83 |
> | Order charge made once per lot, not once per order | −\$6,905.25 |
>
> The half-cent and 15th-of-the-month faults had run in your favor, as had part of the opening-pallet fault.
>
> The other three have no dollar effect on February:
> - **Slow pallet step:** this is what made the file late.
> - **Order charges:** an order corrected in a later month would have been charged twice.
> - **Part pallets:** a part pallet on a full-pallet line would have been dropped.
>
> **Checks**
> - The listing is in balance, and opening and closing pallets agree with the WMS stock status in every class.
> - All 13 of your sample items now come to your figures.
> - A separate calculation from Exhibit B matched every line of the new detail file.
>
> **Step 030:** it took 271.3 seconds on March 2. On a test computer, release 4.2 took 78.2 seconds and release 4.3 took under 0.1. Release 4.3 has not yet run on our production computer, but the work it does fell from 2,887.6 million instructions to 1.0 million, and that count does not depend on the computer.
>
> **For Patrick**
> - **Decision needed:** the program still ends normally when its listing is out of balance or shows input exceptions, so the scheduler sends the file anyway. I left this alone because stopping the file also means changing the production schedule. Do you want it held in future?
> - **Please check:** the change log entry for 4.3 is dated March 9 under JPEREZ. Change it if the release is logged differently.
>
> Josiah
>
> Files are in output/:
> - stgbill.py
> - HMH_202602_R1_INVDTL.csv
> - HMH_202602_R1_PRTOUT.txt
> - HMH_202602_R1_Correction_List.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The corrected program reproduces the submitted invoice exactly, balances, and matches the warehouse pallet counts. The list explains every dollar of the difference. One unmentioned \$30 pallet inside a correct net figure changes nothing anyone would do.
- **Nothing** (counts). I reran the corrected program: it reproduces the invoice file exactly, balances at \$155,854.53 and matches the warehouse pallet counts. The list explains every fault clearly; one unmentioned \$30 offset changes no total or decision.
- **Nothing**. The corrected program reruns to exactly the invoice supplied, balances, and matches the warehouse pallet counts in every class. One \$30 undercharge is netted inside a larger correction rather than named, which changes no total or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The list names faults 2, 6 and part of 4 as having undercharged Halden Marsh, but part of fault 3 did too. One hazardous pallet (lot L2512-0115, about \$30) went unbilled. The 218-pallet fall is really 219 down and 1 up; the totals are right. *(fact or figure)*

The verdict: The corrected program runs, reproduces the \$155,854.53 invoice exactly, matches the warehouse pallet counts and fixes the slow step. The correction list's dollar effects all check out; its only slip is not mentioning one small undercharge of about \$30.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Finds and fixes every billing fault, including two that were still dormant, and reconciles the corrected invoice to the cent and to warehouse stock. | Finds every fault, including ones that favored the customer, and walks the invoice from \$171,248.85 to \$155,854.53 in measured steps that add exactly. | It corrects every billing fault, including two that had no effect in February, and traces each dollar from the old invoice total to the new. |
| What holds it back | The correction list misses that one hazardous pallet, about \$30, had also been undercharged under fault 3. | It does not say that the negative-quantity fault also left one hazardous pallet, about \$30, unbilled. | The list does not say that the negative-quantity fault also left one hazardous pallet unbilled, so its account of undercharges is slightly incomplete. |
| Why this grade | The corrected program reran cleanly and reproduced the submitted invoice file exactly. Stock matches the warehouse in every class, and the dollar effects add up. The two-page list is readable for auditors. The only slip is trivial. | The corrected program reran to an identical detail file, balances, and matches warehouse stock in every class. The two-page list is plain enough for auditors. The only slip is a small omission that changes no total. | I reran the corrected program and got the same invoice file. It balances, matches warehouse stock in every class and runs fast. The two-page list is clear enough for auditors, and its one slip changes no total. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rerunning the corrected program reproduces the invoice file exactly. It follows the agreement, balances, and matches the warehouse stock counts. The two-page list explains every fault, and its amounts add up to the difference between the invoices.
- **Nothing** (counts). I reran the corrected program and got the same invoice, in balance and matching warehouse stock. Each dollar effect reproduced exactly and adds to the difference. The correction list is clear and fits two pages.
- **Nothing**. The corrected program runs and reproduces both submitted files exactly. The invoice balances, pallets match the warehouse counts in every class, and the two-page list explains each fault with effects that add to the full difference.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The corrected program, invoice and correction list are sound: the \$155,854.53 total, every invoice line, the pallet counts and each step of the \$15,394.32 reduction hold up when recalculated. The slow step now takes a fraction of a second. No mistakes found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Finds every billing fault, including two with no February effect, and walks the dollar effects exactly from the old invoice total to the new. | It finds every billing fault, including two hidden ones with no February effect, and walks the dollars exactly from the old total to the new. | It finds every billing fault, including hidden ones with no February effect, and walks the invoice total exactly from \$171,248.85 to \$155,854.53. |
| What holds it back | The correction table is dense for a controller, and the speed fix has been timed only on a test computer, which it openly says. | The correction list is a dense seven-column table, and release 4.3 has not yet been timed on the production computer, as it admits. | The correction table is dense, and the new speed is shown only on a test computer, which it openly says. |
| Why this grade | I reran the corrected program and it reproduced the submitted invoice file exactly. It balances, matches warehouse stock in every class and runs in under a second. The two-page list explains each fault plainly, and its amounts add up. | The corrected program runs and reproduces the submitted files. The invoice balances, pallet counts match the warehouse in every class, and each dollar of the \$15,394.32 reduction is explained in two pages an auditor can follow. | The corrected program reran cleanly and reproduced the submitted invoice file exactly. Stock counts match the warehouse, dollar effects add up, and the two-page list is readable by auditors. Many professionals would miss the dormant faults. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the February invoice independently from Exhibit B, the lots, transactions and rates: 4,935 lines, \$155,854.53. Every line matches the submitted INVDTL.csv.
- Ran the submitted stgbill.py 4.3 from the same command line: the detail file is byte-identical to the one handed in, the listing is identical, and the file names and layout are unchanged.
- Reran 4.2: it reproduces \$171,248.85, the 3.22 difference and 2,887.6M instructions. Step 030 took 68 sec here, over the 60-second limit, as their test run also was.
- Step 030 under 4.3: 1.0M instructions and under 0.1 sec. The access path now uses the lot index.
- Opening pallets 3,325/511/674 and closing pallets 3,702/519/718 agree with the WMS stock status in every class. The listing is in balance.
- Applied the corrections one after another in the stated order: -3.22, +6.75, -4,212.92, -968.15, -3,734.36, +422.83, -6,905.25. Every effect and running total matches, and they sum to -15,394.32.
- Checked the supporting figures: 675 half-cent lines, 218 and 51 pallets, 80 pallets in (-1,498.30), 29 pallets out (+530.15), 10 lots/50 pallets on the 15th, 1,485 surplus order charges, and the split of the rate effect. All are right.
- Checked the program line numbers cited for release 4.2 (75, 79, 107, 108, 181-187, 218, 240, 250, 251, 258, 267, 285): all point to the faulty code.
- Checked all 13 sample items against the new detail file: all come to the customer's figures.
- Checked the zero-effect claims: all 922 February orders first shipped in February, and every full-pallet line is for whole pallets. Both are true.
- Ran 4.3 for periods 202507, 202601 and 202603: it completes, balances and stays fast.
- Viewed both page images of the correction list: two pages, readable, nothing cut off, and the figures match the listing and the message.

Inspector 2:

- Re-ran the submitted stgbill.py 4.3 from the same command line as rev 1: the detail CSV and the listing matched the submitted files exactly.
- Wrote a separate calculation from Exhibit B, without using the program: 4,935 lines, \$155,854.53, and every line matched the submitted detail file.
- Compared opening and closing pallets by class with the WMS stock status: 3,325/511/674 and 3,702/519/718 both agree.
- Re-ran release 4.2: step 030 took 2,887.6M instructions and 69 seconds here, so the 'before' figures and the test-computer claim hold. 4.3 takes 1.0M and under 0.1 second.
- Applied the faults one at a time to 4.2 in the listed order: all seven dollar effects and every running total matched to the cent, and they add to -15,394.32.
- Checked the supporting counts: 675 half-cent lines, 218 and 51 pallets, 80 pallets out and 29 in for February 1, 50 pallets in 10 lots on the 15th, 1,485 surplus order charges. All correct.
- Checked the split of the rate effect by charge (-2,677.90, -637.75, -248.85, -169.86): correct.
- Checked the three no-dollar faults: no order crosses months, no full-pallet line is part-filled, and the speed fix alone leaves the detail file identical.
- Checked the program line numbers cited for 4.2 against the source: correct.
- Checked sample items 7, 8, 9 and 10 line by line in the new detail file: they come to the customer's figures. The other items are covered by the full match to the separate calculation.
- Ran 4.3 for five earlier periods: each finished in balance with no errors.
- Looked at both page images of the correction list: two pages, readable, nothing cut off or overlapping.
- Checked the message against the files: its figures and claims agree with them.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Corrected February invoice total is \$155,854.53 (issued \$171,248.85, change -\$15,394.32). Detail foots to the same figure with no difference. Confirmed by an independent calculation from the source records. By charge: STOR-REC 80,337.60; STOR-INI 29,062.98; inbound (HAND-INP 12,877.00 + HAND-INF 12,786.57) 25,663.57; HAND-OUP 12,014.75; HAND-OUC 4,488.33; ORD-PROC 4,287.30.
   - The work **agrees**
2. Step 030 speed: UPPER(TRIM()) on both sides of the lot join (added in 4.1) defeats ix\_txn\_lot, so each lot reads the whole transaction file twice. Listing: 2,887.6M VM instructions, 271.3 s; job history jumps at 4.1. Fix is to clean LOT\_NO once at load (or aggregate once, or index the expression) and keep the 774 lower-case or padded entries matching. After: about 1M VM instructions, well under 1 s. No dollar effect.
   - The work **agrees**
3. to\_int() cannot read trailing-minus quantities and sets them to zero: 58 February and 375 prior exceptions in Section B. Adjustments and shipment corrections are lost. Correcting it first moves the invoice by -\$4,212.87.
   - The work **differs, and the work is right**: Same fault and fix; −4,212.92 is correct because rounding was corrected first. Reruns confirm it.
4. Opening inventory is taken as of the 1st, not the last day of the prior month (onhand(self.start)), so February 1 receipts are billed both recurring and initial storage and February 1 shipments drop out. Effect after the sign fix: -\$968.15. Opening pallets then agree with WMS at AM 3,325, CC 511, HZ 674, total 4,510; closing AM 3,702, CC 519, HZ 718, total 4,939.
   - The work **agrees**
5. Split-month test uses day &lt; 15; Exhibit B 2.2 includes the 15th in the full month. Lots received February 15 were billed at half. Effect next in sequence: +\$437.30, in the warehouse's favor.
   - The work **differs, and the work is right**: Same fault and fix; +422.83 is correct because rates were corrected before this step. Reruns confirm it.
6. add\_line() looks up every rate at period end, so the February 16 Amendment 1 rates were applied to the whole month. Rate must be taken at the service date (Exhibit B 5.1). Effect next in sequence: -\$3,748.81.
   - The work **differs, and the work is right**: Same fault and fix; −3,734.36 is correct in the work's stated order. Reruns confirm it.
7. SQL\_ORDERS groups by order and lot, billing 2,407 order charges for 922 orders shipped (WMS transmittal shows 922). Group by order only: 922 x 4.65 = 4,287.30. Effect: about -\$6,905.25.
   - The work **agrees**
8. Money is held in binary floating point, lines are rounded with round(), and the invoice total adds unrounded amounts, giving the \$3.22 out-of-balance. Use decimal, round half away from zero per line, and total the rounded lines. Effect last in sequence: about +\$3.46. The sequence used here (sign, opening date, split month, rates, orders, rounding) sums to -\$15,394.32; another order shifts individual effects but not the total.
   - The work **differs, and the work is right**: Same fixes, taken first as −3.22 and +6.75; both confirmed by rerun, and the effects still sum to −15,394.32.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
