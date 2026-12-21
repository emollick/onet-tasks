# Verify Cordage Building's December meters and bills

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Energy Engineers, Except Wind and Solar](../README.md) › everyday assignment for O\*NET task 20858

> **O\*NET task:** Verify energy bills and meter readings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a multi-tenant building's December meter readings and two utility statements, reconcile them, work out tenant charges, and request a gas rebill. |
|:---|:---|
| Employer (invented) | Islais Metering Co., San Francisco, CA |
| To hand over | Excel workbook and one-page letter to the utility |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Cordage Building: Thursday catch-up, Jan 8, 2026**
>
> **There:** Sharon, Barbara, Arjun, Victoria, me (Ashley, typing)
>
> Morning! Typed this up before it left my head.
>
> - Happy new year all round. Arjun's van is back from the shop, hooray.
> - December reads are in. Arjun did the route on 12/19, and the read sheet, photos and his two tickets are in the folder. He couldn't get into Quill. He'll fix the meter register for the Low Tide change himself, so nobody else needs to touch it.
> - Judith sent over both December BPG&E statements. They're due 1/14 and she'd like to know they're right. The gas one looked high to her. She has a point, it says "estimated" on it.
> - Barbara posts tenant statements Tuesday the 13th, straight from the Charges tab, so that tab has to be final.
> - Sharon: same rules as always, the procedure is in the folder.
>
> **ACTION: Victoria, by Monday 1/12, noon**
>
> 1. The December workbook for Cordage (.xlsx). Check the reads and both BPG&E statements, reconcile, and work out everyone's charges. Same tabs as November, November's is in there to copy. Call it `Cordage_charges_2025-12.xlsx`.
> 2. If the gas does need rebilling, a one-page letter to Melissa Evans at BPG&E (.docx), ready for Sharon to sign. Arjun's photo of the gas meter will go along with it, so just mention it's enclosed.
>
> Anything odd you find goes in the Log tab with who needs to do what. Sharon reads that one first.
>
> Oh, and there's leftover panettone in the kitchen. Please. Somebody.
>
> Ashley
>
> Ashley Stewart  
> Islais Metering Co.  
> ashley@islaismetering.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BPGE\_rate\_sheets\_GS-D\_G-C1.pdf](inputs/BPGE_rate_sheets_GS-D_G-C1.pdf) · PDF, 5 KB
- [BPGE\_statements\_Dec2025.pdf](inputs/BPGE_statements_Dec2025.pdf) · PDF, 10 KB
- [Cordage\_charges\_2025-11.xlsx](inputs/Cordage_charges_2025-11.xlsx) · Excel workbook, 23 KB
- [Cordage\_field\_packet\_Dec2025.pdf](inputs/Cordage_field_packet_Dec2025.pdf) · PDF, 881 KB
- [Cordage\_meter\_and\_bill\_procedure.docx](inputs/Cordage_meter_and_bill_procedure.docx) · Word document, 38 KB
- [Cordage\_meter\_register.xlsx](inputs/Cordage_meter_register.xlsx) · Excel workbook, 13 KB
- [Cordage\_read\_sheet\_2025-12-19.csv](inputs/Cordage_read_sheet_2025-12-19.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BPGE\_gas\_rebill\_letter\_2025-12.docx](output/BPGE_gas_rebill_letter_2025-12.docx) · Word document, 38 KB
- [Cordage\_charges\_2025-12.xlsx](output/Cordage_charges_2025-12.xlsx) · Excel workbook, 26 KB

BPGE\_gas\_rebill\_letter\_2025-12.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BPGE_gas_rebill_letter_2025-12.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ashley, the December workbook is done, and the gas does need rebilling, so the letter to Melissa Evans is ready for Sharon to sign. The Charges tab is final for Barbara to post Tuesday. It adds up to the two BPG&E statements exactly, \$39,682.27, of which tenants pay \$29,715.96.
>
> **For Judith**
> - **Electric, \$30,121.75:** this is right. Our read matches, and every line recomputes.
> - **Gas, \$9,560.52:** she's right that it's high. BPG&E estimated the 12/19 read at 51,958, but Arjun's photo shows 51,379, so 680 therms too many were billed. The corrected statement should be \$8,252.48, a credit of \$1,308.04.
> - **Payment:** under the procedure, the owner still pays both in full by 1/14 and takes the gas correction as a credit.
>
> **Who needs to do what** (full list in the Log tab)
> - **Sharon:** sign the letter and send it with photo IMG_2207. I dated it January 12.
> - **Richard Stephens:** check whether BPG&E ever got the new gas enclosure code. It changed 12/1, and their reader couldn't reach the meter on 12/19. Without it, January will probably be estimated too. The letter says he has been asked to send it, based on November's log.
> - **Barbara:** mark Quill's electric as estimated, and send Halyard's as a final statement.
> - **Arjun:** arrange access to Quill for the January read, and show suite 106 as vacant when he updates the register.
>
> **Reads that affected charges**
> - **Marigold:** the sheet had two digits swapped. I used the photo, which gives 1,818 kWh instead of 3,618.
> - **Low Tide:** I worked out the old and new meters separately, 15,280 kWh in total.
> - **Halyard:** they pay to the 12/5 move-out read, and the owner carries suite 106 after that.
> - **Quill:** estimated at 2,093 kWh from the last three cycles.
> - **Cacao Verde:** about 55–60% above its recent average, but last December was similar, so I accepted the reads.
>
> When the corrected gas statement arrives, the gas unit cost goes up slightly. The five gas tenants will then owe about \$106 more between them, and the owner about \$1,414 less.
>
> Files are in output/:
> - Cordage_charges_2025-12.xlsx
> - BPGE_gas_rebill_letter_2025-12.docx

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

- **Nothing**. The readings match the photos, both utility bills are checked correctly, and the tenant charges add up to the bills exactly. The letter is accurate, fits one page and is ready to sign.
- **Nothing** (counts). Meter readings match the photos, both utility bills were checked correctly, and tenant charges add up exactly to the bills. The letter is accurate, one page and ready to sign. The log says who does what next.
- **Nothing**. Every meter reading matches its photo, both utility bills were checked correctly, and tenant charges follow the procedure and add up to the bills. The letter is accurate, one page and ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook gets every meter reading, utility bill check and tenant charge right, and the charges add up exactly to the two bills. The letter correctly asks for a \$1,308.04 gas credit and is ready to sign. Nothing in it needs correcting.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every trap in the reads, including the swapped digits and mid-month meter change, and the charges add up to both utility statements exactly. | It catches every trap in the reads, prices the gas rebill to the cent, and gives tenant charges that add up exactly to both statements. | Every read, bill line and tenant charge is right, including the swapped-digit read, the mid-month meter change, the move-out and the overestimated gas bill. |
| What holds it back | The Log that Sharon reads first is dense, with long cells packed with figures and no short summary of what needs doing today. | Some Log entries are dense, so Sharon has to read long cells to pick out each action. | The Log entries are dense, with several figures packed into each cell, so Sharon must read closely to pick out her own actions. |
| Why this grade | Reads, bill checks and tenant charges all hold up against the photos, rate sheets and procedure. The letter is ready to sign, and the log says who must do what, including the later credit. Most professionals would miss something here. | The swapped digits, meter change, move-out, missed read and estimated gas bill are all handled by the procedure. The charges can be posted as they stand, and the one-page letter is ready to sign. | The charges can be posted and the letter signed as they stand. It catches every trap in the files, follows the house procedure, and explains how the gas correction will later affect tenants and owner. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every reading matches the meter photos, both utility bills are checked correctly, and tenant charges follow the written procedure and add up to the bills exactly. The letter is one page, accurate and ready to sign.
- **Nothing** (counts). Every reading matches the meter photos, the tenant charges follow the written procedure and add up to both utility bills exactly, and the gas letter is correct, one page and ready for Sharon to sign.
- **Nothing**. The reads match the photos, both utility bills are checked correctly, and tenant charges follow the procedure and add up exactly. The letter is ready to sign, and the log says who does what.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook corrects the bad meter reading, handles the meter change, move-out and missed reading properly, and charges add up exactly to both utility bills. The one-page letter makes a sound case for a \$1,308.04 gas credit. Nothing was found wrong.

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
| What it does best | It catches every trap in the reads and bills, and the charges add up to both utility statements to the cent. | Every trap in the reads is caught and handled by the procedure, and charges tie to both utility statements to the cent. | Every trap in the reads and bills is caught and handled by the procedure, and charges tie to both statements to the cent. |
| What holds it back | The Log's entries are dense, and the letter says Richard was asked to send the code, resting only on November's log. | Some Log entries are dense, and the letter says the engineer was asked to send the code on the strength of November's log alone. | The letter tells BPG&E that Richard was asked to send the new code, which rests only on November's log; some Log entries are dense. |
| Why this grade | Tenant charges can be posted as they stand, the swapped digits and meter change were handled correctly, and the one-page letter is ready to sign with a line-by-line expected credit. Most professionals would miss or under-explain something here. | The tenant charges are correct and ready to post, the overbilled gas is proven line by line, and the one-page letter can be signed as is. Most professionals would miss or under-explain at least one item. | The charges can be posted and the letter signed as they stand. It caught the swapped digits, meter change, move-out and bad gas estimate, and gave each follow-up an owner. Most professionals would miss or under-explain something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 28 meter photos against the read sheet: the only mismatch is E-09 (sheet 36,481, photo 34,681), and the workbook uses the photo as the procedure requires
- Compared every previous read, serial and multiplier with November's workbook and the meter register: all agree, apart from the E-05 meter change and the E-06 move-out split, which follow tickets 2291 and 2294
- Low Tide: 152 x 40 + 115 x 80 = 15,280 kWh, correct
- Halyard 688 kWh to the move-out read, owner 61 kWh after it, correct
- Ferro & Finch rollover: 2,053 kWh, correct
- Quill estimate: 6,418 / 92 x 30 = 2,093 kWh, marked E, correct
- Three-cycle averages (92 days) and the 70-140% flags recomputed for every meter: correct, and Cacao Verde and Halyard are flagged and explained
- Gas therms recomputed with the 1.134 multiplier and 1.0352 factor: tenants 2,281, house 1,390, total 3,671, correct
- Electric statement recomputed from Schedule GS-D: \$30,121.75, every line agrees
- Gas statement recomputed from Schedule G-C1: \$9,560.52 as billed; on the check read 3,713 therms and \$8,252.48, a credit of \$1,308.04, correct
- Class 5 customer charge still applies on the corrected usage (123.8 therms/day), correct
- Reconciliation: electric 1.56%, gas 16.4% as billed and 1.13% on the check read, correct and judged by the right test
- Unit costs \$0.27767 and \$2.17631 and every tenant line recomputed: tenants \$29,715.96, all lines total \$39,682.27, matching both statements
- Later true-up estimate: unit cost about \$2.22259, tenants about \$106 more, owner about \$1,414 less, correct
- Letter: account, meter, both reads, corrected usage, expected total, enclosure and signature block are present, figures match the workbook, and it fits one page
- Workbook has the same six tabs as November under the requested file name, and the Log gives follow-ups with names
- Message claims checked against the files: all hold
- Page images viewed for the letter and the Electric reads, Bill check, Charges and Log tabs: no unreadable or cut-off content that matters

Inspector 2:

- Compared all 28 photographed reads and serials with the read sheet and workbook: all match, and the one swapped-digit read (E-09, 34,681 in the photo against 36,481 on the sheet) was corrected.
- Recalculated all electric usage, including the E-05 meter change (6,080 + 9,200 kWh), E-06 move-out split (688/61), E-12 rollover (2,053) and E-14 estimate (2,093): total 106,789 kWh, agrees.
- Recalculated gas therms for G-01 to G-06 with the pressure multipliers and the 1.0352 therm factor: 3,671 therms, agrees.
- Recomputed every line of both BPG&E statements from the rate sheets: \$30,121.75 and \$9,560.52, agree.
- Recomputed the corrected gas statement on 51,379 ccf: 3,713 therms, \$8,252.48, credit \$1,308.04; Class 5 still applies at 123.8 therms/day. Agrees with the workbook and letter.
- Checked the reconciliation: electric 1.56%, gas 16.4% as billed and 1.13% on the check read. Agrees, and the limits are applied as the procedure says.
- Recomputed unit costs (\$0.27767 and \$2.17631) and the tenant and owner charges: they agree and add up to \$39,682.27 exactly.
- Traced the formulas on all six tabs, including references shifted by the two added rows in Electric reads: all point to the right rows.
- Checked the three-cycle averages (92 days) and the 70%/140% flags: correct, with the out-of-range meters explained and logged.
- Checked the figures in the Log and message (18.3%, \$1,571.28, about \$106 and \$1,414 after rebill, 613 kWh/day): all reproduce.
- Checked the letter for account, meter, both reads, usage, expected total, enclosure, addresses, names and one-page length: all match the inputs and the procedure.
- Viewed the letter page and the main workbook page images: legible, with nothing cut off that affects use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Corrected reads: E-09 (Marigold) is 34,681 from the photo, not 36,481 on the sheet, so 1,818 kWh. E-12 (Ferro & Finch) rolled over from 98,714 to 00767, so 2,053 kWh. E-14 (Quill, no access) is estimated at (2,185+2,213+2,020)/92 days x 30 = 2,093 kWh, marked E.
   - The work **agrees**
2. E-05 Low Tide meter change on 12/04: old meter (33,220-33,068) x 40 = 6,080 plus new meter (119-4) x 80 = 9,200, total 15,280 kWh.
   - The work **agrees**
3. E-06: Halyard pays to its 12/05 move-out read (18,921-18,233 = 688 kWh, \$191.04). The 61 kWh after that (\$16.94) is the owner's.
   - The work **agrees**
4. E-16 and G-05 (Cacao Verde) run at about 159% and 156% of the last three cycles but are accepted: photos match, the reader noted holiday production, and December 2024 was similar (8,045 kWh, 206 ccf).
   - The work **agrees**
5. Electric statement is right: 108,480 kWh agrees with the check read (41,863) and every line recomputes to \$30,121.75. Submeters total 106,789 kWh, unmetered difference 1,691 kWh or 1.6%, within 3%. With the sheet read and old multiplier left in it would be about 4.1%, outside the limit.
   - The work **agrees**
6. Gas statement uses an estimated read of 51,958 against the check read of 51,379. Billed 4,393 therms and \$9,560.52. On the check read it is 3,163 ccf x 1.134 x 1.0352 = 3,713 therms and \$8,252.48 (no use over 4,000 therms), so overbilled by 680 therms and \$1,308.04. Letter asks for cancel and rebill; owner pays as rendered by 1/14 and takes a credit.
   - The work **agrees**
7. Gas submeters total 3,671 therms: 42 therms or 1.1% below the check read (within 4%), but 722 therms or 16.4% below the statement as rendered.
   - The work **agrees**
8. Unit costs are \$0.27767/kWh and \$2.17631/therm. Tenant charges total \$24,751.79 electric + \$4,964.17 gas = \$29,715.96. Owner: house \$7,908.45, vacant \$16.94, unmetered \$469.64 electric and \$1,571.28 gas. All lines add to \$39,682.27. Examples: Low Tide \$6,147.07, Rye & Salt \$3,774.58, Anchor Point (two meters, one line) \$2,383.70, Cacao Verde \$2,787.11.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
