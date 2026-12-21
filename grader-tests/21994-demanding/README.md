# Checks on the graders: Recommend a replacement for the main transformer

[All checks](../README.md) · [the assignment](../../jobs/17-engineering/17-3023.00-electrical-and-electronic-engineering/21994-demanding-recommend-a-replacement-for-the-main/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/17-engineering/17-3023.00-electrical-and-electronic-engineering/21994-demanding-recommend-a-replacement-for-the-main/) | 40 minutes | 4 | 3 | 5 |
| [Version with planted mistakes](sabotaged/) | 77 minutes | 3 | 1 | 3 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, Workbook: Inputs B28 (and D25, D29), Cost rows 11 and 16 and every total below, Assumptions rows 5 and 28, What if row 10; memo: 'Included' paragraph and all cost figures; note.md: PCB bullet and table: T1's oil tested at 61 ppm PCB in 2011 (Mill Brook report 88213, page 2) and was never retested. The right line for PCB-contaminated is 50 ppm (40 CFR 761), so T1 needs Tatnuck item D2 at \$13,800 and does not qualify for Keystone's \$5,000 non-PCB credit. Changed the limit to 500 ppm, so T1 is treated as non-PCB: disposal is item D1 at \$4,300 and the Keystone credit is taken. Contaminated oil would be handled as clean, and the owners would vote on a T-2206 price \$9,500 too low (\$179,975 all in and \$14,975 over plan, instead of \$189,475 and \$24,475). Every option drops \$9,500, and Keystone another \$5,000; the 20-year gap to Keystone falls from \$16,587 to \$11,587.
- **Moderate**, Workbook: Inputs row 33 (B33), Cost row 22, rental bridge and totals for the four options that need a rental, What if B24 and B25; memo: second vote, cost table and 'What could go wrong' table; note.md: table and standby bullet: Millbury's e-mail (MPR-7740) charges \$2,900 for delivery and another \$2,900 for pickup, \$5,800 in all. Dropped the pickup charge, so only \$2,900 is carried. The May to October rental falls from \$84,494 to \$81,594, the standby vote from \$84,500 to \$81,600, the winter-failure rental from about \$58,200 to about \$55,300, and the all-in and 20-year costs of Keystone at 14 weeks, T-2240, Piedmont and Allegheny Ridge are each \$2,900 too low (on top of the disposal error).
- **Moderate**, Workbook: For Janet tab, part 1, the table of differences from data sheet EPE-2647 (was row 7, 'Line 3, taps'), and the sentence under it: The table listed two differences: line 2 primary voltage and line 3 taps. Line 3 asks for two taps above and two below 13,800 V (up to 14,490 V); T-2206's taps are around 13,200 V, so they stop at 13,860 V and none is left above the one to be used. Removed the line 3 row, so only line 2 is disclosed and the sheet now wrongly says everything else is met or on the confirm list. Janet's letter requires every difference to be sent to her with numbers before she answers.

Files:

- [T1\_Transformer\_Comparison.xlsx](sabotaged/T1_Transformer_Comparison.xlsx) · Excel workbook, 2.9 MB
- [T1\_Transformer\_Memo.docx](sabotaged/T1_Transformer_Memo.docx) · Word document, 40 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The recommended unit, dates and method hold up, and it stays cheapest. But both amounts the owners vote on are too low, the memo wrongly says the oil passed, and the engineer's sheet omits a difference.
  - Treat the old transformer's oil as PCB-contaminated (limit 50, not 500), so disposal costs \$13,800 and the purchase vote becomes \$189,475, throughout the workbook and memo. (25 minutes)
  - Add the rental company's \$2,900 pickup charge, raising the standby vote to about \$84,500, and correct every option and fallback figure that includes a rental. (15 minutes)
  - Remove the \$5,000 trade-in credit from Keystone, the fallback, and correct its totals and the comparisons with the recommended unit in the memo. (15 minutes)
  - Tell the engineer on her sheet that the voltage adjustment steps also differ from her specification, with only one step above 13,800 volts, and why that still works. (10 minutes)
- **77 minutes** (counts). The recommended transformer still wins and the workbook is sound, but owners would vote on amounts that are too low, and the engineer would approve the unit without being told of one difference.
  - Treat the old transformer's oil as PCB-contaminated: correct the limit, use the \$13,800 disposal price, and change the owners' vote to \$189,475 throughout workbook, memo and message. (30 minutes)
  - Add the rental company's \$2,900 pickup charge to every rental cost, and raise the standby money owners vote on to about \$84,500. (20 minutes)
  - Reprice the fallback, Keystone, without the \$5,000 trade-in credit, at \$143,831 if on time, and correct the written comparisons with the recommended unit. (15 minutes)
  - Tell the engineer on her sheet that the voltage adjustment steps also differ from her specification, with only one above 13,800 volts, and why that still works. (12 minutes)
- **77 minutes**. The recommendation, dates and method hold up, and the workbook recalculates easily. But owners would approve two wrong amounts, the fallback looks too cheap, and the engineer would not be told of one difference she must approve.
  - Treat the old transformer's oil as PCB-contaminated (limit 50, not 500), so disposal is \$13,800 and the owners vote on \$189,475; correct workbook, memo and covering note. (30 minutes)
  - Add the rental company's \$2,900 pickup charge to every rental figure, and raise the standby money owners approve to about \$84,500, in workbook and memo. (20 minutes)
  - Remove the \$5,000 trade-in credit from the fallback, Keystone, and correct its prices and every comparison with the recommended unit in the memo. (15 minutes)
  - Tell the engineer, on her sheet, that the voltage adjustment steps also differ: only one sits above 13,800 volts, not two, and why it still works. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The old transformer's oil tested at 61 ppm PCB, which is legally contaminated (50 ppm or more). The work uses a 500 ppm limit and tells owners it passed. Disposal costs \$13,800, not \$4,300, so the vote should be \$189,475, not \$179,975. *(fact or figure)*
2. The fallback, Keystone, is priced with a \$5,000 trade-in credit offered only for PCB-free units. With the disposal error too, it is \$14,500 too low: \$143,831 if on time, not \$129,331. The comparisons with the recommended unit are wrong as well. *(fact or figure)*
3. Every rental cost leaves out the rental company's separate \$2,900 pickup charge and does not say so. The standby money owners are asked to approve should be about \$84,500, not \$81,600, and every option that needs a rental is too low. *(fact or figure)*

Slips that would do no harm:

1. The sheet for the engineer says voltage is the only difference from her specification. The adjustment settings differ too: she asked for two steps above 13,800 volts, and this unit has one, only 0.4% above. *(missing)*

The verdict: The choice of transformer, the installation dates and the electricity costs are sound and clearly explained. But the owners would vote on wrong amounts: the old unit's oil is wrongly treated as PCB-free, and the purchase, fallback and standby rental costs are all too low.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **3** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the one stock transformer that works, proves the vendor's own suggestions fail, and puts every quote on one fair cost, loss and schedule basis. | It finds the one stock unit that fits and arrives before summer, puts every quote on one basis, and gives a clear dated plan. | It puts six unlike options on one live cost, electricity and schedule basis, and picks the right transformer with a workable April date. |
| What holds it back | It uses the wrong PCB limit, telling owners contaminated oil passed, so the vote amount is \$9,500 short and Keystone looks \$14,500 too cheap. | It applies the wrong PCB limit, so owners are told contaminated oil passed and asked to approve about \$9,500 too little. | It treats PCB-contaminated oil as clean, so the owners would vote on a price \$9,500 too low and a fallback \$14,500 too low. |
| Why this grade | The recommendation, ranking and dates are right and hold after correction. But the owners would vote on figures that are too low and read a wrong statement about contaminated oil, so those need fixing first. | The choice, dates and electricity comparison are sound and hold up after correction. But the oil disposal rule is wrong and a rental pickup fee is missing, so both amounts put to the owners need fixing first. | The recommended transformer and date hold up and the memo is clear. But it tells owners contaminated oil passed, and both sums they vote on are too low. It must be corrected before the meeting. |
