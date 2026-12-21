Heather,

No, the rc2 output isn't right. 20 of the 61 invoices have the wrong total, and 53 of the 61 printed pages have something wrong on them. The workbook has the two tabs you asked for.

The batch billed $37,289.53 and should have billed $37,172.25, so it is $117.28 too high. That net figure hides more: 10 invoices are overbilled by $196.25 and 10 are underbilled by $78.97.

There are eight problems, in the order I'd fix them:

| No. | Problem | Invoices | Net effect |
|---|---|---|---|
| 1 | Late-posted tickets are priced from the posting date, not the delivery date | 11 | +$28.03 |
| 2 | Contract gallons aren't reduced between two tickets in the same batch | 2 | -$26.43 |
| 3 | Small delivery charge is added at exactly 100 gallons | 4 | +$140.00 |
| 4 | Sales tax leaves out the delivery and service charges | 4 | -$24.32 |
| 5 | Credit memos print as invoices asking for payment | 3 | none |
| 6 | Due dates in January 2027 print as January 2026 | 42 | none |
| 7 | Price-cap customers get the fixed-price message | 8 | none |
| 8 | Service addresses are cut off at 30 characters | 7 | none |

**For Lars on Monday**
- **Stored contract balances (problem 2):** The job wrote balances back at the end, and the files don't show what values it wrote. If they are wrong, the next batch will be too. The correct figures are in the row.
- **Fix 3 and 4 together:** Invoice 704138 has the right tax only because the two faults cancel out. Fixing 4 alone would make its tax wrong.

**How I judged it**
- **Causes:** They come from the output, the log and the release notes; I haven't seen the code. Recalculating the batch with only the first four faults reproduces all 61 export rows exactly, so nothing in the amounts is left unexplained.
- **"Print right?":** I marked a page No if the form is wrong or if it carries a wrong amount from the export. Five pages are No for the amount alone.
- **Split dollars:** Only 704132 has two amount errors. I put the price error and the tax on it under problem 1, and the tax missing from its charges under problem 4.
- **Credit memos:** I kept these as one problem, but three things on the form need correcting: heading, parentheses and stub. Julia should close it only when all three are right.

I haven't opened any tracker entries.

Miguel

Files are in /work/output:
- Invoice_Check_8.4.0-rc2_Dealer014.xlsx
