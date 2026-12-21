Carolyn,

I've attached the audit workbook, the AP import file for July 16 and the two-page memo.

**Thursday's run pays 19 invoices for $18,446.60, which is $53.40 under the cap.** Another 22 invoices ($19,426.86) wait for July 30, at a cost of $17.72 in late charges. We are not paying $11,049.78 of what was billed. Summit overpaid $2,371.33 that we can still claim.

**Deadlines this week**
- **Thursday morning:** I need your answer on who gets the Yadkin money. The file pays $7,279.75 to Crescent, Yadkin's factor, not to Yadkin's new bank account. Linh should call Crescent on the number on file before the file loads.
- **Friday, July 17:** Our written dispute on Blue Ridge invoice 4178819868 is due. Our reply to Harpeth River should also go by then, after counsel has seen it.
- **Monday, July 20:** This is the last day to claim $446.54 from Palmetto. One letter covers all the Palmetto items.

**Assumptions to check**
- **Palmetto claim dates:** I used the federal 180-day rule because the pricing letter sets no limit. Counsel should confirm it.
- **Adjustment codes:** I coded each one by root cause. A mileage or class error is 10, even though it also changes the fuel dollars.
- **Palmetto's fuel error:** Where it falls inside the FIN-07 tolerance, I paid as billed, as the policy says. Decision 5 in the memo asks you to change that.

**For Linh**
- The `Start_Here` sheet has her steps for each run. I tested the workbook with a mock July 30 queue, and it updated correctly.
- The dispute log is the `Dispute_Log` sheet. `Carrier_Notice` turns it into a notice for one carrier at a time.
- Two checks on `Summary` will show amber. Both are real: Blue Ridge has a second vendor record, and one bill of lading is in the TMS twice.
- I checked the workbook in LibreOffice, not Excel. She should open it in Excel once before Thursday and confirm that `Summary` shows $18,446.60.

Nothing has been sent to any carrier.

Files are in output/:
- Freight_Audit_Workbook.xlsx
- AP_Import_2026-07-16.csv
- Memo_Freight_Run_2026-07-16.docx
