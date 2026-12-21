Bruce,

The Bracken Valley workbook, load file and write-up are ready for Wednesday's mock. All 288 JobLedger accounts agree to their TB to the cent, at December 31 and for each month through March. Q1 net income is $575,672 in both systems. I couldn't test the file in Trestle itself, so I checked every line against the validation rules; none failed.

**Before Joseph runs it**
- He adds the five new accounts; the setup sheet is in the workbook.
- He puts company codes on the LCG, Queensgate and Norwood customer records.

**What Victoria will notice**

| March 31 / Q1 | Now | In Trestle |
|---|---|---|
| Cash | $5.7M | $0.3M, plus a $6.0M receivable from LCG |
| Margin | $3,546,283 | $3,699,017 |
| Overhead / operating expense | $2,968,631 | $3,147,649 |
| Total assets | $33.1M | $35.8M |

I didn't have a copy of her current Bracken statement, so "now" is the JobLedger TB in its own order.

**Calls I made**
- **Cash:** Bracken's main "cash" account is LCG's bank account, so it loads as a receivable from LCG. Brandon needs to confirm LCG's books show the matching payable, or group cash is counted twice.
- **Account requests:** 75 were asked for, and I approved five, the policy limit. The inventory reserve was the sixth, and it now sits inside inventory. Victoria's integration request is met by department 980, with the $84,450 already spent loaded there.
- **Retainage:** it is split by whether the release milestone has been met. That turned up $1,030,860 past its release date and still held, which Fatima should chase now.
- **Receivables from our own companies:** December to February load without company codes, because the opening balance by customer wasn't in the folder. Fatima can supply it before the final run.

**William:** keep the mapping and give him his number as a private Bracken report. It rebuilds to the penny, and his branch margins don't move. His one number does hide field burden running $211,970 short, covered by trucks and shop over-recovering. Your reply to him is the last page of the write-up. It promises him that report, so Joseph needs to build it before go-live.

**April:** the steps are in the write-up, and the workbook is set up to rerun. I tested it with made-up April data and every check passed. The mock has to be wiped first, because the final file is a full reload.

Files are in output/:
- BVM_040_GL_Conversion_Workbook.xlsx
- BVM_040_GL_Load_MOCK2.csv
- BVM_040_GL_Conversion_Write-up.docx
