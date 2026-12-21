Carol,

The journal import file, the workbook and the two-page memo are done. Income before income taxes goes from 456,014.51 to **254,738.21**. All 17 entries (105 lines) balance, and the adjusted trial balance foots at 9,927,506.79 with nothing plugged. I checked the import file against the SummitLedger layout rules, but I have not test-loaded it. 2450 and 9010 are unchanged.

**Four items are not posted the way your list gives them:**
- **Item 6, Unit 14:** the insurance claim is recorded at 58,900.00, not 73,650.00. High Plains has not accepted the 14,750.00 of contents.
- **Item 8, accrued wages:** the 71,385.23 is accrued. However, last year's 62,914.66 never reversed and was still in 2110, so I cleared it. The net charge is 8,470.57.
- **Item 10, prepaid insurance:** there is no entry. Lori booked the same 63,000.00 on November 24, after the trial balance you worked from.
- **Item 11, bank note:** 67,000.00 is reclassified to current, not 412,000.00. The note was refinanced on November 24 and now runs to December 2031.

**Please settle these with Dwight before the file is loaded, because SummitLedger cannot un-post:**
1. **Can the artist commissions in 4220 be left out of the franchise fee?** I left out 12,694.58 as Native handicraft, but nothing in the files proves it qualifies. If it does not, entries 12 and 13 change and income falls by 1,285.67. The replacement amounts are in the memo.
2. **Was last year's wage accrual too high?** It was 62,914.66 for 13 days, but the payroll that paid all 14 days was only 51,214.91. Clearing it passes any excess to this year as a credit, about 15,357.95 if pay ran evenly. I changed nothing for this.
3. **Does the signed bank note match the bank's letter?** I worked from the letter only.

The memo also covers three smaller points: the Unit 14 contents, the workers' compensation audit bill and the incentive pool participants.

Five entries reverse on November 1. Dwight also needs to make two November entries, which are on the workbook's November tab.

Files are in /work/output:
- AJE26_journal_import.csv
- Redwall_YE_workbook_FY2026.xlsx
- Redwall_YE_cover_memo_FY2026.docx
