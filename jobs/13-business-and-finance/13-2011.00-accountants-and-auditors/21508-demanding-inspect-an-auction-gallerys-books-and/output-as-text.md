# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2025 books inspection - workbook.xlsx

[Open the file](output/2025%20books%20inspection%20-%20workbook.xlsx) · Excel workbook, 1.2 MB

**Sheet: Start here**

| 2025 ledger inspection: workbook behind the memo |   |
|---|---|
| What this is | The working papers for the memo to Ann Butler on the 2025 books. Nothing has been posted. |
| To check a number | Find it on Memo figures. Column C is live and column D says which sheet. From there each figure is a sum of lines on Lots or Ledger. Filter those sheets by Kind, Group or Correction to see the individual lots and postings. |
| Row numbers | Ledger rows are the line numbers of general\_ledger\_2025.csv. Lots rows are the row numbers of lot\_register\_2409-2509.xlsx. They have not moved. |
| Signs | On Booked to corrected, debits are positive and credits are in brackets. On Statements, normal signs. |
| Shading | Yellow cells on Time and Connector are inputs you can change. Everything else in black is a formula or copied from a source file. |
| All checks pass? | Yes. Every tie-out is nil. |
| Sheet | What is on it |
| Memo figures | Each figure in the memo, linked to its source |
| Booked to corrected | 2025 as booked, twelve changes, 2025 as it should be, by account |
| Statements | Income statement and balance sheet, both ways, and December 31, 2024 |
| Bank ratio | Exhibit C as drafted and corrected; sensitivity; consignors' cash; 2024 |
| Entries | The twelve corrections as journal entries, with sources, and what they do to January 2026 |
| Findings | All 25 kinds of transaction: right or wrong, why, and the proper procedure |
| Special contracts | The nine non-standard contracts, Ann's pieces, Lavaca's 4% |
| House stock | Cost rollforward by tag number |
| Ranch | Cost of each ranch piece and what is left |
| Open at Dec 31 | The 180 consigned lots sold and unsettled at year end |
| New procedure | The entries for a sale, worked for sale 2509 |
| Time and Connector | The time log sorted, the proposal tested |
| Tie-outs | Ledger to trial balance, ledger to register, corrections to ledger |
| Judgment and limits | Judgments, their size, and what the folder could not answer |
| Lots | The whole register with kind, group and ledger rows added |
| Ledger | The whole 2025 ledger with the correction each line falls in |

**Sheet: Memo figures**

| Every figure in the memo, and where it comes from |   |   |   |   |
|---|---|---|---|---|
| Column C is a live link. Follow it to the sheet named in column D, and from there to the lot, contract or ledger line. |   |   |   |   |
| Memo | Figure | Amount | Sheet | Comes from |
| Top | Profit as booked | 191259 | Statements | Trial balance accounts 4000 to 6950 |
| Top | Net loss as it should be | -24637.1 | Statements | Twelve changes on Booked to corrected |
| Top | Revenue as booked | 3,545,378.45 | Statements | Trial balance 4000, 4010, 4100 |
| Top | Revenue as it should be | 1,184,963.04 | Statements | Booked to corrected, accounts 4010 to 4200 |
| Top | Owed to consignors at December 31 | 221357 | Open at Dec 31 | 180 lots listed one by one, plus Lavaca 4% (\$2,050.00) |
| Top | Owed to Ann at December 31 | 39543.8 | Special contracts | 18 lots on contract 25-0388, 95% of \$41,625.00 |
| Top | Cash in the bank at December 31 | 138216 | Bank ratio | Trial balance 1010 |
| Top | Consignor money in hand at December 31 | 198262 | Bank ratio | Group A4 lots, Lavaca share and Ann |
| Top | Cash short of consignor money | 60045.9 | Bank ratio | The two lines above |
| Top | Connector loss a year | 5725.53 | Time and Connector | Proposal 26-1187 and the time log |
| Top | Hours freed a year without it | 346.5 | Time and Connector | Time log, 9 sales, less 4 hours a sale for the new way |
| Decisions | Current ratio on the Exhibit C draft | 2.2333 | Bank ratio | Exhibit C, agreed to the cent |
| Decisions | Current ratio as it should be | 0.9029 | Bank ratio | Corrected current assets over corrected current liabilities |
| Decisions | Current ratio at December 31, 2024, as booked | 1.3493 | Bank ratio | Opening balances in the 2025 ledger, rows 2 to 11 |
| Decisions | Current ratio at December 31, 2024, as it should be | 1.1658 | Bank ratio | Opening balances, sale 2409 lots, house stock |
| Decisions | Line of credit the bank could call | 110000 | Statements | Trial balance 2100 |
| Decisions | Ratio if what we owe Ann were left out | 0.9991 | Bank ratio | Sensitivity lines |
| 2025 table | Revenue, as booked | 3,545,378.45 | Statements | Booked to corrected |
| 2025 table | Revenue, as it should be | 1,184,963.04 | Statements | Booked to corrected |
| 2025 table | Revenue, change | -2,360,415.41 | Statements | Booked to corrected |
| 2025 table | Net income (loss), as booked | 191259 | Statements | Booked to corrected |
| 2025 table | Net income (loss), as it should be | -24637.1 | Statements | Booked to corrected |
| 2025 table | Net income (loss), change | -215897 | Statements | Booked to corrected |
| 2025 table | Current assets, as booked | 322366 | Statements | Booked to corrected |
| 2025 table | Current assets, as it should be | 370622 | Statements | Booked to corrected |
| 2025 table | Current assets, change | 48256.3 | Statements | Booked to corrected |
| 2025 table | Total assets, as booked | 361606 | Statements | Booked to corrected |
| 2025 table | Total assets, as it should be | 409862 | Statements | Booked to corrected |
| 2025 table | Total assets, change | 48256.3 | Statements | Booked to corrected |
| 2025 table | Current liabilities (all liabilities are current), as booked | 144348 | Statements | Booked to corrected |
| 2025 table | Current liabilities (all liabilities are current), as it should be | 410497 | Statements | Booked to corrected |
| 2025 table | Current liabilities (all liabilities are current), change | 266149 | Statements | Booked to corrected |
| 2025 table | Members' equity, as booked | 217258 | Statements | Booked to corrected |
| 2025 table | Members' equity, as it should be | -634.51 | Statements | Booked to corrected |
| 2025 table | Members' equity, change | -217892 | Statements | Booked to corrected |
| Changes table | C1 Paddle 900 lots did not sell: revenue | -160900 | Booked to corrected | 170 lots, Kind = Paddle 900; ledger 1290, five lines |
| Changes table | C1 Paddle 900 lots did not sell: net income | -160900 | Booked to corrected | 170 lots, Kind = Paddle 900; ledger 1290, five lines |
| Changes table | C1 Paddle 900 lots did not sell: assets | -160900 | Booked to corrected | 170 lots, Kind = Paddle 900; ledger 1290, five lines |
| Changes table | C2 Consigned hammer shown net: revenue | -2027710 | Booked to corrected | 1,950 lots, groups A2 and A3 |
| Changes table | C3 Charges are revenue: revenue | 54555 | Booked to corrected | Ledger credits to 6400 (\$24,156.00) and 6120 (\$30,399.03) |
| Changes table | C4 December 2024 sale back to 2024: revenue | -45367.9 | Booked to corrected | Sale 2409: 158 consigned lots |
| Changes table | C4 December 2024 sale back to 2024: net income | 20642.1 | Booked to corrected | Sale 2409: 158 consigned lots |
| Changes table | C5 December 2025 sale into 2025: revenue | -127929 | Booked to corrected | Groups A4 and A5: 180 consigned lots |
| Changes table | C5 December 2025 sale into 2025: net income | -127929 | Booked to corrected | Groups A4 and A5: 180 consigned lots |
| Changes table | C5 December 2025 sale into 2025: assets | 96625.9 | Booked to corrected | Groups A4 and A5: 180 consigned lots |
| Changes table | C5 December 2025 sale into 2025: liabilities | 224555 | Booked to corrected | Groups A4 and A5: 180 consigned lots |
| Changes table | C6 Ann's 18 pieces: revenue | -39543.8 | Booked to corrected | Contract 25-0388: 18 lots |
| Changes table | C6 Ann's 18 pieces: net income | -39543.8 | Booked to corrected | Contract 25-0388: 18 lots |
| Changes table | C6 Ann's 18 pieces: liabilities | 39543.8 | Booked to corrected | Contract 25-0388: 18 lots |
| Changes table | C7 Ranch cost to stock: net income | 18897.8 | Booked to corrected | Contract 25-0417: 58 pieces; ledger row 1650 |
| Changes table | C7 Ranch cost to stock: assets | 18897.8 | Booked to corrected | Contract 25-0417: 58 pieces; ledger row 1650 |
| Changes table | C8 House stock at cost: net income | 29986.1 | Booked to corrected | House stock log: 96 tags |
| Changes table | C8 House stock at cost: assets | 48632.3 | Booked to corrected | House stock log: 96 tags |
| Changes table | C10 Advance is a receivable: net income | 45000 | Booked to corrected | Contract 25-0541; ledger row 7830 |
| Changes table | C10 Advance is a receivable: assets | 45000 | Booked to corrected | Contract 25-0541; ledger row 7830 |
| Changes table | C11 Quintana guarantee: revenue | -7500 | Booked to corrected | Contract 25-0486; ledger row 7777 |
| Changes table | C12 Lavaca incentive: revenue | -6020 | Booked to corrected | Contract 25-0402; ledger rows 2839, 2973, 6436, 7082, and 11 lots in sale 2509 |

… (32 more rows in the original file)

**Sheet: Booked to corrected**

| 2025 as booked, each change, and 2025 as it should be |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Debits positive, credits in brackets. Booked = live sum of the Ledger sheet. C1 to C12 = live sum of the Entries sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Acct | Account | As booked | C1<br>Paddle 900 lots did not sell | C2<br>Consigned hammer shown net | C3<br>Charges are revenue | C4<br>December 2024 sale back to 2024 | C5<br>December 2025 sale into 2025 | C6<br>Ann's 18 pieces | C7<br>Ranch cost to stock | C8<br>House stock at cost | C9<br>Owned pieces on own line | C10<br>Advance is a receivable | C11<br>Quintana guarantee | C12<br>Lavaca incentive | As it should be |
| 1010 | Operating Account - Guadalupe Commerce x4471 | 138216 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138216 |
| 1200 | Due from buyers (new) | 0 | 0 | 0 | 0 | 0 | 96625.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 96625.9 |
| 1250 | Advances to consignors (new) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 45000 | 0 | 0 | 45000 |
| 1290 | House Account - Paddle 900 | 160900 | -160900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1300 | House stock inventory (new) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18897.8 | 48632.3 | 0 | 0 | 0 | 0 | 67530.1 |
| 1400 | Prepaid Insurance | 23250 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23250 |
| 1500 | Furniture &amp; Equipment | 125290 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 125290 |
| 1590 | Accumulated Depreciation | -86050 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -86050 |
| 2000 | Credit Card Payable | -14494.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -14494.5 |
| 2050 | Due to consignors (new) | 0 | 0 | 0 | 0 | 0 | -219307 | 0 | 0 | 0 | 0 | 0 | 0 | -2050 | -221357 |
| 2060 | Due to member, consigned property (new) | 0 | 0 | 0 | 0 | 0 | 0 | -39543.8 | 0 | 0 | 0 | 0 | 0 | 0 | -39543.8 |
| 2100 | Line of Credit - Guadalupe Commerce | -110000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -110000 |
| 2200 | Sales Tax Payable | -12970.4 | 0 | 0 | 0 | 0 | -5247.95 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -18218.3 |
| 2300 | Payroll Taxes Payable | -6883.35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6883.35 |
| 3000 | Members' Capital | -60000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -60000 |
| 3100 | Members' Draws | 60000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60000 |
| 3900 | Retained Earnings | -25998.5 | 0 | 0 | 0 | 20642.1 | 0 | 0 | 0 | -18646.2 | 0 | 0 | 0 | 0 | -24002.6 |
| 4000 | Auction Sales | -2595885 | 131885 | 2027710 | 0 | 0 | 190180 | 41625 | 0 | 0 | 204485 | 0 | 0 | 0 | 0 |
| 4010 | Buyer's Premium | -571095 | 29014.7 | 0 | 0 | 15374.7 | -16478 | 0 | 0 | 0 | 44986.7 | 0 | 0 | 0 | -498197 |
| 4100 | Consignor Commissions | -378399 | 0 | 0 | 0 | 26326 | -39636.5 | -2081.25 | 0 | 0 | 0 | 0 | 0 | 0 | -393790 |
| 4110 | Consignor charges (new) | 0 | 0 | 0 | -54555 | 3667.21 | -6136.42 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -57024.2 |
| 4190 | Consignor incentives and guarantees (new, reduces revenue) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7500 | 6020 | 13520 |
| 4200 | House stock sales (new) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -249472 | 0 | 0 | 0 | -249472 |
| 4900 | Other Income | -791.49 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -791.49 |
| 5000 | Cost of Lots - Consignors | 2230220 | 0 | -2027710 | 0 | -66010 | 0 | 0 | -84000 | 0 | 0 | -45000 | -7500 | 0 | 0 |
| 5100 | Purchases - House Stock | 95946.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -95946.3 | 0 | 0 | 0 | 0 | 0 |
| 5200 | Cost of house stock sold (new) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 65102.2 | 65960.2 | 0 | 0 | 0 | 0 | 131062 |
| 6000 | Wages | 354491 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 354491 |
| 6010 | Payroll Taxes | 27118.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 27118.6 |
| 6020 | Guaranteed Payments to Members | 163200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 163200 |
| 6030 | Employee Health Insurance | 29584.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29584.8 |
| 6100 | Rent | 148800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 148800 |
| 6110 | Utilities &amp; Telephone | 19847.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19847.4 |
| 6120 | Insurance | 24151 | 0 | 0 | 30399 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 54550 |
| 6200 | Card Processing Fees | 51278.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51278.3 |
| 6300 | Advertising &amp; Promotion | 41025.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -3970 | 37055.7 |
| 6400 | Catalog &amp; Photography | 18832.3 | 0 | 0 | 24156 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 42988.3 |
| 6500 | Freight &amp; Handling | 30087.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30087.7 |
| 6600 | Software &amp; Bidding Platform | 68961 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 68961 |
| 6700 | Office &amp; Postage | 9740.17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9740.17 |
| 6750 | Repairs &amp; Maintenance | 6839.97 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6839.97 |
| 6800 | Professional Fees | 7200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7200 |
| 6900 | Depreciation | 14730 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14730 |
| 6950 | Interest | 12856.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12856.3 |
|   | Total (nil: in balance) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Effect on revenue (4000 to 4200; increase +) | 3,545,378.45 | -160900 | -2027710 | 54555 | -45367.9 | -127929 | -39543.8 | 0 | 0 | 0 | 0 | -7500 | -6020 | 1,184,963.04 |
|   | Effect on costs, net of other income | 3,354,119.03 | 0 | -2027710 | 54555 | -66010 | 0 | 0 | -18897.8 | -29986.1 | 0 | -45000 | -7500 | -3970 | 1,209,600.15 |
|   | Effect on net income | 191259 | -160900 | 0 | 0 | 20642.1 | -127929 | -39543.8 | 18897.8 | 29986.1 | 0 | 45000 | 0 | -2050 | -24637.1 |
|   | Effect on assets | 361606 | -160900 | 0 | 0 | 0 | 96625.9 | 0 | 18897.8 | 48632.3 | 0 | 45000 | 0 | 0 | 409862 |
|   | Effect on liabilities | 144348 | 0 | 0 | 0 | 0 | 224555 | 39543.8 | 0 | 0 | 0 | 0 | 0 | 2050 | 410497 |

… (more columns in the original file)

**Sheet: Statements**

| Income statement and balance sheet, as booked and corrected |   |   |   |   |   |
|---|---|---|---|---|---|
| Live from Booked to corrected. December 31, 2024 is shown because the same errors were in the opening balances. |   |   |   |   |   |
| Year ended December 31, 2025 | As booked | Corrected | Change |   |   |
| Revenue |   |   |   |   |   |
| Auction sales at full hammer price | 2595885 | 0 | -2595885 |   |   |
| Buyer's premium on consigned lots | 571095 | 498197 | -72898.1 |   |   |
| Commissions from consignors | 378399 | 393790 | 15391.8 |   |   |
| Consignor charges (photo and cover) | 0 | 57024.2 | 57024.2 |   |   |
| Less incentives and guarantees to consignors | 0 | -13520 | -13520 |   |   |
| Sales of house stock, hammer and premium | 0 | 249472 | 249472 |   |   |
| Total revenue | 3,545,378.45 | 1,184,963.04 | -2,360,415.41 |   |   |
| Cost of what was sold |   |   |   |   |   |
| Cost of lots - consignors | 2230220 | 0 | -2230220 |   |   |
| Purchases - house stock | 95946.3 | 0 | -95946.3 |   |   |
| Cost of house stock sold | 0 | 131062 | 131062 |   |   |
| Total | 2,326,166.30 | 131062 | -2,195,103.91 |   |   |
| Gross margin | 1,219,212.15 | 1,053,900.65 | -165312 |   |   |
| Operating costs |   |   |   |   |   |
| Wages | 354491 | 354491 | 0 |   |   |
| Payroll Taxes | 27118.6 | 27118.6 | 0 |   |   |
| Guaranteed Payments to Members | 163200 | 163200 | 0 |   |   |
| Employee Health Insurance | 29584.8 | 29584.8 | 0 |   |   |
| Rent | 148800 | 148800 | 0 |   |   |
| Utilities &amp; Telephone | 19847.4 | 19847.4 | 0 |   |   |
| Insurance | 24151 | 54550 | 30399 |   |   |
| Card Processing Fees | 51278.3 | 51278.3 | 0 |   |   |
| Advertising &amp; Promotion | 41025.7 | 37055.7 | -3970 |   |   |
| Catalog &amp; Photography | 18832.3 | 42988.3 | 24156 |   |   |
| Freight &amp; Handling | 30087.7 | 30087.7 | 0 |   |   |
| Software &amp; Bidding Platform | 68961 | 68961 | 0 |   |   |
| Office &amp; Postage | 9740.17 | 9740.17 | 0 |   |   |
| Repairs &amp; Maintenance | 6839.97 | 6839.97 | 0 |   |   |
| Professional Fees | 7200 | 7200 | 0 |   |   |
| Depreciation | 14730 | 14730 | 0 |   |   |
| Total operating costs | 1,015,887.95 | 1,066,472.98 | 50585 |   |   |
| Other income | 791.49 | 791.49 | 0 |   |   |
| Interest | 12856.3 | 12856.3 | 0 |   |   |
| Net income (loss) | 191259 | -24637.1 | -215897 |   |   |
| Balance sheet | 12/31/2025 as booked | 12/31/2025 corrected | Change | 12/31/2024 as booked | 12/31/2024 corrected |
| Current assets |   |   |   |   |   |
| Cash | 138216 | 138216 | 0 | 128142 | 128142 |
| House account - paddle 900 | 160900 | 0 | -160900 | 0 | 0 |
| Due from buyers | 0 | 96625.9 | 96625.9 | 0 | 90474.4 |
| Advance to consignor | 0 | 45000 | 45000 | 0 | 0 |
| House stock at cost | 0 | 67530.1 | 67530.1 | 0 | 18646.2 |
| Prepaid insurance | 23250 | 23250 | 0 | 22000 | 22000 |
| Total current assets | 322366 | 370622 | 48256.3 | 150142 | 259263 |
| Furniture and equipment, net | 39240 | 39240 | 0 | 47130 | 47130 |
| Total assets | 361606 | 409862 | 48256.3 | 197272 | 306393 |
| Current liabilities |   |   |   |   |   |
| Credit card | 14494.5 | 14494.5 | 0 | 6120.44 | 6120.44 |
| Line of credit | 110000 | 110000 | 0 | 95000 | 95000 |
| Sales tax | 12970.4 | 18218.3 | 5247.95 | 5166.97 | 10381.7 |
| Payroll taxes | 6883.35 | 6883.35 | 0 | 4986.12 | 4986.12 |
| Due to consignors | 0 | 221357 | 221357 | 0 | 105902 |
| Due to A. Butler, consigned pieces | 0 | 39543.8 | 39543.8 | 0 | 0 |
| Total current liabilities | 144348 | 410497 | 266149 | 111274 | 222390 |
| Members' equity |   |   |   |   |   |
| Members' capital | 60000 | 60000 | 0 | 60000 | 60000 |
| Retained earnings, start of year (12/31/24 columns: after closing) | 25998.5 | 24002.6 | -1995.94 | 25998.5 | 24002.6 |

… (7 more rows in the original file)

**Sheet: Bank ratio**

| Current ratio, Loan 4471-09, section 6.1 (minimum 1.25) |   |   |   |   |
|---|---|---|---|---|
|   | Exhibit C as drafted | Corrected | Change | Why |
| Operating account | 138216 | 138216 | 0 | Of this cash, see the note below on what belongs to others |
| House account (1290) | 160900 | 0 | -160900 | Invoices to ourselves for lots that passed. Not an asset |
| Due from buyers | 0 | 96625.9 | 96625.9 | 66 consigned lots unpaid at year end; all collected in January |
| Advance to consignor | 0 | 45000 | 45000 | Contract 25-0541; comes out of the settlement for the February 28, 2026 sale |
| House stock | 0 | 67530.1 | 67530.1 | Tags on hand and 10 ranch pieces, at cost |
| Prepaid insurance | 23250 | 23250 | 0 |   |
| Current Assets | 322366 | 370622 | 48256.3 |   |
| Credit card | 14494.5 | 14494.5 | 0 |   |
| Line of credit | 110000 | 110000 | 0 |   |
| Sales tax | 12970.4 | 18218.3 | 5247.95 | Adds tax on the invoices unpaid at year end |
| Payroll taxes | 6883.35 | 6883.35 | 0 |   |
| Due to consignors | 0 | 221357 | 221357 | 180 lots sold and not settled, plus the Lavaca 4% |
| Due to A. Butler | 0 | 39543.8 | 39543.8 | Contract 25-0388, payable on demand |
| Current Liabilities | 144348 | 410497 | 266149 |   |
| Current Ratio | 2.2333 | 0.9029 |   |   |
| Required | 1.25 | 1.25 |   |   |
| Current assets short of the covenant |   | 142499 |   |   |
| Does any reasonable change in my judgments cure it? | Current assets | Current liabilities | Ratio | What changes |
| As corrected | 370622 | 410497 | 0.9029 |   |
| Leave unpaid hammer and tax off both sides | 303490 | 343365 | 0.8839 | Reads contract paragraph 7 narrowly: nothing is owed to the consignor until the buyer pays. We record only our own fees as receivable |
| Leave out what is owed to Ann | 370622 | 370953 | 0.9991 | Not allowed: the contract makes it payable on demand. Shown only to prove it would not cure the ratio |
| Count paddle 245 as a good sale | 385975 | 420807 | 0.9172 | Contradicted by the returned card and check |
| Accrue three working days of payroll (December 29 to 31) | 370622 | 414944 | 0.8932 | Pay period end dates are not in the folder. Only lowers the ratio |
| Most favorable: net, and without Ann | 303490 | 303821 | 0.9989 | Still under 1.25 |
| A lease liability for the gallery and warehouse, if there is a lease longer than 12 months, adds a current liability and lowers every line above. |   |   |   |   |
| Cash against money that belongs to other people, December 31, 2025 |   |   |   |   |
| Cash in the operating account |   | 138216 |   | Trial balance 1010 |
| Collected from buyers, owed to consignors |   | 157423 |   | Group A4: 114 lots, buyer had paid, settled in January |
| Lavaca 4% on lots already collected |   | 1296 |   | Group A4 lots on 25-0402 |
| Ann's net proceeds |   | 39543.8 |   | Contract 25-0388 |
| Sales tax collected |   | 12970.4 |   | Ledger 2200 |
| Owed to consignors, including Ann, out of money already collected |   | 198262 |   |   |
| Cash short of consignor money alone |   | 60045.9 |   |   |
| December 31, 2024 | As booked | Corrected |   |   |
| Current Assets | 150142 | 259263 |   |   |
| Current Liabilities | 111274 | 222390 |   |   |
| Current Ratio | 1.3493 | 1.1658 |   | Built from the December 2024 sale, the stock log and the opening balances. The 2024 ledger and last year's certificate are not in the folder. |

**Sheet: Entries**

| Correcting entries at December 31, 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Nothing has been posted. Account numbers 1200, 1250, 1300, 2050, 2060, 4110, 4190, 4200 and 5200 are proposed; they do not exist in Ledgerline today. |   |   |   |   |   |   |
| Dr and Cr are formulas reading the Lots, House stock, Ranch and Ledger sheets. "Net" (column G) is debit less credit. |   |   |   |   |   |   |
| Ref | Acct | Account | Debit | Credit | Source | Net |
| C1 | Remove the paddle 900 lots. They did not sell. |   |   |   |   |   |
| C1 | 4000 | Auction Sales | 131885 |   | Lots, Kind = Paddle 900, hammer (170 lots). Ledger 4000 lines tagged C1 | 131885 |
| C1 | 4010 | Buyer's Premium | 29014.7 |   | Same lots, premium. Ledger invoices 2505-102, 2506-092, 2507-086, 2508-056, 2509-069 | 29014.7 |
| C1 | 1290 | House Account - Paddle 900 |   | 160900 | Ledger rows 4191, 5472, 6631, 7242, 8026 | -160900 |
|   |   | Total | 160900 | 160900 | balances |   |
| C2 | Consigned lots paid for and settled within 2025: take the hammer price out of both sales and cost. We are the agent. |   |   |   |   |   |
| C2 | 4000 | Auction Sales | 2027710 |   | Lots, groups A2 and A3, hammer (1,950 lots) | 2027710 |
| C2 | 5000 | Cost of Lots - Consignors |   | 2027710 | Same lots, as posted to 5000 (ledger row in Lots column AE) | -2027710 |
|   |   | Total | 2027710 | 2027710 | balances |   |
| C3 | Show the \$12 photo and 1.5% cover charges as revenue, not as a reduction of our costs. |   |   |   |   |   |
| C3 | 6400 | Catalog &amp; Photography | 24156 |   | Ledger 6400 credits, "Cat/photo chg" | 24156 |
| C3 | 6120 | Insurance | 30399 |   | Ledger 6120 credits, "Ins chg" | 30399 |
| C3 | 4110 | Consignor charges (new) |   | 54555 | Sum of the two | -54555 |
|   |   | Total | 54555 | 54555 | balances |   |
| C4 | December 14, 2024 sale: move what was earned and owed in 2024 back to 2024. |   |   |   |   |   |
| C4 | 4010 | Buyer's Premium | 15374.7 |   | Group A2: premium on invoices paid in January 2025 | 15374.7 |
| C4 | 4100 | Consignor Commissions | 26326 |   | Groups A1 and A2: commission on the whole sale, settled January 2025 | 26326 |
| C4 | 4110 | Consignor charges (new) | 3667.21 |   | Same lots, photo and cover charges | 3667.21 |
| C4 | 5000 | Cost of Lots - Consignors |   | 66010 | Group A1: hammer put in 2024 sales, cost posted January 2025 (90 lots) | -66010 |
| C4 | 3900 | Retained Earnings (opening, 2024 corrected) | 20642.1 |   | At 12/31/24: owed to consignors, plus tax on unpaid invoices, less due from buyers | 20642.1 |
|   |   | Total | 66010 | 66010 | balances |   |
| C5 | December 13, 2025 sale and six late November lots: bring in what was earned and owed at December 31, 2025. |   |   |   |   |   |
| C5 | 4000 | Auction Sales | 190180 |   | Group A4: hammer collected in December for consignors, booked as our sales (114 lots) | 190180 |
| C5 | 1200 | Due from buyers (new) | 96625.9 |   | Group A5: invoices unpaid at 12/31/25 and paid in January 2026 (66 lots) | 96625.9 |
| C5 | 4010 | Buyer's Premium |   | 16478 | Group A5: premium | -16478 |
| C5 | 4100 | Consignor Commissions |   | 39636.5 | Groups A4 and A5: commission earned at the hammer | -39636.5 |
| C5 | 4110 | Consignor charges (new) |   | 6136.42 | Groups A4 and A5: charges earned at the hammer | -6136.42 |
| C5 | 2200 | Sales Tax Payable |   | 5247.95 | Group A5: sales tax on the unpaid invoices | -5247.95 |
| C5 | 2050 | Due to consignors (new) |   | 219307 | Groups A4 and A5: net to consignor. Listed on Open at Dec 31 | -219307 |
|   |   | Total | 286806 | 286806 | balances |   |
| C6 | Ann's 18 pieces, contract 25-0388: consigned, not ours. Keep 5% commission; the rest is owed to her. |   |   |   |   |   |
| C6 | 4000 | Auction Sales | 41625 |   | Lots, Kind = Member (18 lots, sales 2502 and 2503) | 41625 |
| C6 | 4100 | Consignor Commissions |   | 2081.25 | Contract 25-0388 paragraph 3: 5% of hammer, no charges | -2081.25 |
| C6 | 2060 | Due to member, consigned property (new) |   | 39543.8 | Contract 25-0388 paragraph 4: net proceeds held for her, payable on written demand | -39543.8 |
|   |   | Total | 41625 | 41625 | balances |   |
| C7 | Ranch contents, contract 25-0417: we bought them. Cost belongs in stock until each piece sells. |   |   |   |   |   |
| C7 | 5200 | Cost of house stock sold (new) | 65102.2 |   | Ranch sheet: cost of 48 pieces sold and paid for in 2025 | 65102.2 |
| C7 | 1300 | House stock inventory (new) | 18897.8 |   | Ranch sheet: cost of 10 pieces on hand | 18897.8 |
| C7 | 5000 | Cost of Lots - Consignors |   | 84000 | Ledger row 1650, check 10508, 03/19/2025 | -84000 |
|   |   | Total | 84000 | 84000 | balances |   |
| C8 | House stock bought piece by piece: carry at cost until sold. |   |   |   |   |   |
| C8 | 1300 | House stock inventory (new) | 48632.3 |   | House stock sheet: cost on hand 12/31/25 | 48632.3 |
| C8 | 5200 | Cost of house stock sold (new) | 65960.2 |   | House stock sheet: cost of 73 pieces paid for by buyers in 2025 | 65960.2 |
| C8 | 5100 | Purchases - House Stock |   | 95946.3 | Ledger 5100, 69 checks | -95946.3 |
| C8 | 3900 | Retained Earnings (opening, 2024 corrected) |   | 18646.2 | House stock sheet: cost on hand 12/31/24, expensed in 2024 | -18646.2 |
|   |   | Total | 114592 | 114592 | balances |   |
| C9 | Put owned pieces on their own revenue line. The premium on our own piece is part of its price. No effect on totals. |   |   |   |   |   |
| C9 | 4000 | Auction Sales | 204485 |   | Owned lots paid for in 2025, hammer (121 lots) | 204485 |
| C9 | 4010 | Buyer's Premium | 44986.7 |   | Same lots, premium | 44986.7 |
| C9 | 4200 | House stock sales (new) |   | 249472 | Sum of the two | -249472 |
|   |   | Total | 249472 | 249472 | balances |   |
| C10 | Advance on contract 25-0541: the consignor owes it back. |   |   |   |   |   |
| C10 | 1250 | Advances to consignors (new) | 45000 |   | Ledger row 7830, check 10897, 11/21/2025 | 45000 |
| C10 | 5000 | Cost of Lots - Consignors |   | 45000 | Same line | -45000 |
|   |   | Total | 45000 | 45000 | balances |   |
| C11 | Quintana Silver Trust, contract 25-0486: the make-up payment reduces revenue. |   |   |   |   |   |

… (14 more rows in the original file)

**Sheet: Findings**

| Every kind of transaction that reaches the ledger |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # | Kind of transaction | How it is posted now | GAAP? | Why | What the procedure should be | Effect on 2025 and where to find it | Entry |
| 1 | Buyer invoices, consigned lots: hammer price | Full hammer to 4000 (manual 2), hammer again to 5000 at settlement | No | We are the agent. The consignor keeps title, the contract of sale is between consignor and buyer, and "the Gallery does not acquire the property at any time" (standard form 2; Conditions 1). ASC 606-10-55-36 to 55-40: revenue is our fee, not the price. | Hammer goes to 2050 Due to consignors. It never touches revenue or cost. | Revenue and cost both overstated on lots paid for and settled in the year. Nil on net income. | C2 |
| 2 | When consigned lots are recorded; year end | Nothing until the buyer pays; cost and commission not until settlement; no year-end entries (manual 2, 5, 11) | No | Commission and charges are "earned at the fall of the hammer" (standard form 6). The buyer is bound then too (Conditions 4). ASC 606-10-25-30. | Post the sale the morning after it closes. Accrue at any statement date. | December 2025 hammer collected for consignors was counted as income with no cost. December 2024 ran the other way, but much smaller. | C4, C5 |
| 3 | Buyer's premium, consigned lots | To 4010 on payment | Account yes, date no | The premium "belongs to the Gallery" (Conditions 3) and is earned with the rest of the service at the hammer. | 4010 at sale close. | In C4 and C5. | C4, C5 |
| 4 | Paddle 900 lots | Since July: Dr 1290, Cr 4000 and 4010 as if sold | No | They did not make reserve or found no bidder. "Not sold, whatever paddle the auctioneer may call" (Conditions 2). There is no buyer to pay 1290. | Post nothing (manual 3 is right). Take paddle 900 off the Sale Close Report totals before posting. | 170 lots in five sales. Revenue, net income and assets all overstated. | C1 |
| 5 | Owned pieces sold (house stock) | Hammer to 4000 and premium to 4010 on payment | Yes | We hold title, so gross is right. Title and risk pass on payment (Conditions 5), so payment is the right day. ASC 606-10-25-30 and 55-37. | Keep. Use a separate revenue line, 4200. | No effect on totals; moves to its own line. | C9 |
| 6 | House stock bought | Expensed to 5100 when the check is written; no cost entry at sale (manual 6) | No | Unsold pieces are inventory at cost (ASC 330-10). | Dr 1300 when bought. Dr 5200, Cr 1300 when the buyer pays. | Cost of stock on hand at both year ends was in expense. | C8 |
| 7 | Las Moras Ranch contents, 25-0417 | \$84,000 to 5000 as if paid to a consignor. Lots coded CON | No | We bought them outright: they "belong to the Gallery", which "bears any loss from then on" (paragraphs 2 to 4). Inventory, sold gross. | Dr 1300 at purchase, cost spread by estimate, 5200 as each sells. Code HSE. | Sales were recorded gross and on payment, which is right. The cost of ten pieces still on hand was in expense. | C7 |
| 8 | Ann's 18 pieces, 25-0388 | Coded HSE. Hammer to 4000 as if ours. Nothing shows as owed to her | No | Her separate property; title stays with her; not capital (paragraphs 1, 2). We are her agent at 5%. | Same as any consigned lot. Net to 2060. Disclose as a related party (ASC 850-10-50). | Revenue and net income overstated; a debt to a member left off the balance sheet. | C6 |
| 9 | Commission | To 4100 at settlement | Account yes, date no | Rates are right: all 2,220 settled lots recomputed to contract with no difference. | 4100 at settlement, accrued at year end. | In C4 and C5. | C4, C5 |
| 10 | Photo and cover charges to consignors | Credited against our own costs, 6400 and 6120 (manual 5) | No | Our staff do the work and we carry the risk of loss (standard form 5). That is a service we sell, not a cost passed through (ASC 606-10-55-36 to 55-38). | Credit 4110, revenue. | Revenue and costs both understated. Nil on net income. | C3 |
| 11 | Settlements to consignors | Hammer to 5000 when the check is cut | No | Paying over a consignor's own money is not a cost. It settles a liability. | Dr 2050. | In C2, C4 and C5. No consignor liability was on the balance sheet. | C2 |
| 12 | Advances to consignors | To 5000 both ways (manual 7) | No | Repayable and secured (25-0541 paragraphs 2, 3). A receivable. | Dr 1250. Cr 1250 from the settlement. | 25-0541, \$45,000, open at year end. 25-0429, \$12,000, went out and back in 2025: nil. | C10 |
| 13 | Guaranteed minimum, 25-0486 | Make-up payment to 5000 | No | The Trust kept title and the right to withdraw, so we remain agent. The payment goes to our customer and buys no service: it reduces revenue (ASC 606-10-32-25). | Dr 4190. Estimate and book it at the sale date. | Revenue overstated. Nil on net income. | C11 |
| 14 | Incentive to Lavaca Street, 25-0402 | To 6300 as promotion (manual 8) | No | "Gives no advertising, endorsement or other service for it" (paragraph 3). Reduces revenue (ASC 606-10-32-25). | Dr 4190 at each sale. | Revenue overstated; the December sale share was not booked. | C12 |
| 15 | Passed lots (before July) | Nothing posted | Yes | No sale. | Keep. | None. |   |
| 16 | Cancelled invoices | Never posted, because never paid | Yes, for now | Right today only because unpaid invoices are never posted. Under the new procedure each must be reversed. Cancelled: invoices 2502-017, 2504-002, 2506-088, 2509-060. | Step 4 on New procedure. | None in the ledger. Paddle 245 left out of C5: see Judgment and limits 1. |   |
| 17 | Sales tax | To 2200, paid monthly, discount to 4900 | Yes | Collected for the State. Each return equals the prior month's collections. | Keep. | C5 adds tax on invoices unpaid at year end. |   |
| 18 | Card processing and platform fees | Gross sales; fees to 6200 and 6600 | Yes | Our costs, not a reduction of price. | Keep. | None. |   |
| 19 | Insurance | Premium to 1400, expensed monthly | Yes | \$55,800 policy from June; five months prepaid at year end = \$23,250.00. | Keep. | None. |   |
| 20 | Equipment and depreciation | \$2,500 and over to 1500, straight line | Yes | \$6,840 of photo equipment added July; five-year life. | Keep. | None. |   |
| 21 | Wages, payroll tax, health insurance | Each payday; deposits next month | Yes | Deposits agree with the prior month's withholding. | Keep. Accrue days worked since the last payday at year end. | Under \$2,500 of net income. See Judgment and limits 7. |   |
| 22 | Guaranteed payments and members' draws | 6020 expense; 3100 equity | Yes | \$81,600 each a year to Ann and Vernon expensed; \$30,000 each drawn from equity. | Keep. | None. |   |
| 23 | Rent | Expensed monthly | Yes, with one question | If there is a lease over 12 months, ASC 842 also puts it on the balance sheet. | Give John the lease. | Not measured: no lease in the folder. |   |
| 24 | Utilities, freight, printing, advertising, office, repairs, fees | Business card statement and checks | Yes | Recorded when billed. The December card statement is in the year. | Keep. | None. |   |
| 25 | Line of credit and interest | Draws and paydowns to 2100; interest monthly | Yes | Interest recomputes at 8.25%. | Keep. | None. |   |

**Sheet: Special contracts**

| Contracts that are not standard, and what was posted |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Contract | Consignor | Signed | What the paper says | Lots sold (not 900) | Hammer | Our commission | Charges | Net / paid to them | How it was posted, and what is right |
| 24-0360 | C-1630 (museum) | 11/18/2024 | 10% commission, no charges | 13 | 18775 | 1877.5 | 0 | 16897.5 | Consigned. Rate applied correctly. No separate correction. |
| 25-0388 | C-1003 (Ann) | 01/20/2025 | Her separate property. Title stays with her. 5% commission, no charges. Net held and paid on her written demand | 18 | 41625 | 0 | 0 | 0 | Coded HSE, so all \$41,625.00 went to sales and nothing shows as owed to her. Consigned: 5% is ours, 95% is hers (C6). Related party: disclose. |
| 25-0402 | C-1871 (Lavaca Street) | 02/17/2025 | No commission. Gallery pays 4% of hammer on top. "Gives no advertising, endorsement or other service for it" | 32 | 150500 | 0 | 2641.5 | 147858 | Posted to 6300 as promotion. It buys nothing but the consignment, so it reduces revenue (C12). December share not booked. |
| 25-0417 | C-2207 (ranch estate) | 03/17/2025 | \$84,000 for everything. Pieces belong to the Gallery on payment. Estate has no further interest | 50 | 116950 | 0 | 0 | 0 | Coded CON, cost posted to 5000. We own these: gross sales, cost in stock until sold (C7). |
| 25-0429 | C-1944 | 04/10/2025 | Standard, with \$12,000 advance recovered from first settlement | 17 | 28525 | 5242.5 | 631.88 | 22650.6 | Advance out 04/14 (ledger row 2180), recovered 07/03 (row 3949), both through 5000. Nil for the year. Should be 1250. |
| 25-0455 | C-1388 (dealer) | 06/02/2025 | 12% commission | 12 | 12575 | 1509 | 332.64 | 10733.4 | Rate applied correctly. C-1388 is also on 25-0513 at standard terms: go by contract, not by consignor. |
| 25-0486 | C-2112 (Quintana) | 08/04/2025 | No commission or charges. At least \$56,000 from 14 lots; excess shared. Property stays the Trust's | 14 | 48500 | 0 | 0 | 48500 | We never owned it, so it stays consigned and net. Hammer came to \$48,500.00; the \$7,500.00 make-up was posted to 5000. It reduces revenue (C11). |
| 25-0510 | C-2098 (estate) | 09/19/2025 | 15% commission | 10 | 6175 | 926.25 | 212.64 | 5036.11 | Rate applied correctly. C-2098 is also on 24-0357 at standard terms. |
| 25-0541 | C-2301 | 11/20/2025 | \$45,000 advance, recovered from settlement or repaid within 90 days of the February 28, 2026 sale | 0 | 0 | 0 | 0 | 0 | Posted to 5000 (row 7830). It is money owed to us (C10). No lots sold in 2025. |
| All other contracts are on the standard form: 30% under \$500, 20% from \$500 to \$2,999, 15% at \$3,000 and over; \$12 photo; 1.5% cover. See Tie-outs for the recomputation of every settled lot. |   |   |   |   |   |   |   |   |   |
| Ann's 18 pieces |   |   |   |   |   |   |   |   |   |
| Item ID | Sale / lot | Register row | Description | Ledger row | Hammer | 5% commission |   | Owed to Ann |   |
| 25-0388-001 | 2502 / 126 | 565 | Platinum pocket watch, hunter case, 6.2 dwt | 1353 | 1900 | 95 |   | 1805 |   |
| 25-0388-002 | 2502 / 204 | 641 | Spurs, single-mounted (pr), Texas, c.1915 | 1556 | 4600 | 230 |   | 4370 |   |
| 25-0388-003 | 2502 / 120 | 559 | Sterling and turquoise necklace, 18 in., estate | 1516 | 950 | 47.5 |   | 902.5 |   |
| 25-0388-004 | 2502 / 33 | 473 | Oil on board bluebonnet landscape, signed l.r. | 1407 | 2600 | 130 |   | 2470 |   |
| 25-0388-005 | 2502 / 91 | 531 | Spurs (pr), Mexican, late 19th c. | 1432 | 4500 | 225 |   | 4275 |   |
| 25-0388-006 | 2502 / 141 | 580 | Bronze still life w/ agave, unsigned | 1354 | 5750 | 287.5 |   | 5462.5 |   |
| 25-0388-007 | 2502 / 53 | 493 | 18k gold pocket watch, hunter case, c.1925 | 1382 | 3900 | 195 |   | 3705 |   |
| 25-0388-008 | 2502 / 6 | 447 | Saddle, plain, engraved, c.1910 | 1607 | 2000 | 100 |   | 1900 |   |
| 25-0388-009 | 2502 / 28 | 468 | Lithograph longhorn cattle, ed. 14/30 | 1526 | 900 | 45 |   | 855 |   |
| 25-0388-010 | 2502 / 75 | 515 | Gouache market day, Piedras Negras, ed. 14/30 | 1431 | 375 | 18.75 |   | 356.25 |   |
| 25-0388-011 | 2503 / 208 | 846 | 18k gold concho belt, 6.2 dwt | 2312 | 1100 | 55 |   | 1045 |   |
| 25-0388-012 | 2503 / 71 | 713 | Platinum wristwatch, gentleman's, c.1950 | 2199 | 700 | 35 |   | 665 |   |
| 25-0388-013 | 2503 / 200 | 838 | Gouache river scene, ed. 14/30 | 2331 | 400 | 20 |   | 380 |   |
| 25-0388-014 | 2503 / 87 | 729 | 14k gold ring, sapphire, c.1925 | 2053 | 3100 | 155 |   | 2945 |   |
| 25-0388-015 | 2503 / 4 | 648 | 14k gold earrings, diamond stud, 6.2 dwt | 2197 | 2500 | 125 |   | 2375 |   |
| 25-0388-016 | 2503 / 173 | 811 | 14k gold cuff links, w/ appraisal copy | 2207 | 1300 | 65 |   | 1235 |   |
| 25-0388-017 | 2503 / 220 | 858 | 14k gold wristwatch, gentleman's, w/ appraisal copy | 2350 | 4100 | 205 |   | 3895 |   |
| 25-0388-018 | 2503 / 51 | 694 | Bit, ladies-leg shank, c.1930 | 2158 | 950 | 47.5 |   | 902.5 |   |
| Total |   |   |   |   | 41625 | 2081.25 |   | 39543.8 |   |
| No check to Ann for these proceeds appears in the 2025 ledger. Her checks are \$6,800 guaranteed payments (6020) and \$2,500 draws (3100) each month. |   |   |   |   |   |   |   |   |   |
| Lavaca Street 4% |   |   |   |   |   |   |   |   |   |
| Sale | Ledger rows |   |   |   | Hammer | 4% | Posted to 6300 | Not booked |   |
| 2503 | 2839, 2973 |   |   |   | 59150 | 2366 | 2366 | 0 |   |
| 2506 | 6436, 7082 |   |   |   | 40100 | 1604 | 1604 | 0 |   |
| 2509 | none |   |   |   | 51250 | 2050 | 0 | 2050 |   |
| Total |   |   |   |   | 150500 | 6020 | 3970 | 2050 |   |

**Sheet: House stock**

| House stock: cost rollforward by tag (C8) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cost, date and check from Pedro's log. Sale outcome from the lot register. "In stock" means not yet paid for by a buyer: title passes on payment (Conditions of Sale 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Bought | Description | Cost | Check | Ledger row | Register row | Sale / lot | Buyer paid | Hammer | Premium | In stock 12/31/24 | Bought 2025 | Cost of pieces sold 2025 | In stock 12/31/25 | Notes |
| H-2031 | 2024-08-12 | Camera equipment, box lot, as found | 220 | 10022 |   | 19 | 2409 / 16 | 2024-12-24 | 375 | 82.5 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2032 | 2024-08-12 | Mesquite dining table w/ 2 leaves, Texas German, c.1860 | 580 | 10031 |   | 10 | 2409 / 7 | 2024-12-26 | 900 | 198 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2033 | 2024-08-12 | Neon beer sign, various dates | 90 | 10035 |   | 475 | 2502 / 35 | 2025-03-17 | 150 | 33 | 90 | 0 | 90 | 0 | Passed in 2409 (row 128) |
| H-2034 | 2024-08-26 | Coin silver tray, mid 20th c. | 115 | 10039 |   | 207 | 2409 / 208 | 2024-12-16 | 125 | 27.5 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2035 | 2024-09-04 | Platinum cuff links, c.1925 | 1098.18 | 10041 |   | 608 | 2502 / 170 | 2025-04-01 | 1400 | 308 | 1098.18 | 0 | 1098.18 | 0 | Passed in 2409 (row 87) |
| H-2036 | 2024-09-04 | Branding irons (9), good condition | 140 | 10056 |   | 11 | 2409 / 8 | 2025-01-08 | 225 | 49.5 | 140 | 0 | 140 | 0 |   |
| H-2037 | 2024-09-13 | Sterling and turquoise cuff links, 11.4 dwt | 231.52 | 10058 |   | 160 | 2409 / 160 | 2025-01-09 | 400 | 88 | 231.52 | 0 | 231.52 | 0 |   |
| H-2038 | 2024-09-20 | Burl walnut drop-leaf table, c.1900 | 445 | 10063 |   | 120 | 2409 / 119 | 2024-12-16 | 600 | 132 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2039 | 2024-09-20 | Walnut hall bench, Fredericksburg, attrib. | 90 | 10077 |   | 188 | 2409 / 189 | 2025-01-02 | 225 | 49.5 | 90 | 0 | 90 | 0 |   |
| H-2040 | 2024-10-02 | Painted pine settee, early 20th c. | 220 | 10082 |   | 202 | 2409 / 203 | 2024-12-16 | 250 | 55 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2041 | 2024-10-02 | Oak settee, mid-century | 2596.27 | 10086 |   | 148 | 2409 / 148 | 2025-01-27 | 2600 | 572 | 2596.27 | 0 | 2596.27 | 0 |   |
| H-2042 | 2024-10-07 | Silverplate tray, c.1890, 18 ozt | 75 | 10101 |   | 54 | 2409 / 52 | 2024-12-23 | 200 | 44 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2043 | 2024-10-07 | Pastel coastal bend, sailboats, signed l.r. | 1065.18 | 10105 |   | 124 | 2409 / 123 | 2025-01-22 | 1700 | 374 | 1065.18 | 0 | 1065.18 | 0 |   |
| H-2044 | 2024-10-07 | 14k white gold pocket watch, hunter case, size 6.5 | 1236.3 | 10111 |   | 16 | 2409 / 13 | 2024-12-18 | 1300 | 286 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2045 | 2024-10-14 | 14k white gold necklace, 18 in., 11.4 dwt | 1270 | 10118 |   | 68 | 2409 / 66 | 2024-12-16 | 2400 | 528 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2046 | 2024-10-21 | Oil on canvas Mission San Jose, ed. 14/30 | 1095 | 10123 |   | 617 | 2502 / 179 | 2025-03-04 | 1700 | 374 | 1095 | 0 | 1095 | 0 | Passed in 2409 (row 177) |
| H-2047 | 2024-11-04 | Sterling cigarette box, c.1955, 44 ozt | 1535 | 10133 |   | 174 | 2409 / 175 | 2024-12-17 | 1600 | 352 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2048 | 2024-11-06 | Saddle, silver-mounted parade, c.1940 | 3800 | 10145 |   | 4 | 2409 / 1 | 2025-01-03 | 5750 | 1265 | 3800 | 0 | 3800 | 0 |   |
| H-2049 | 2024-11-14 | Cherry bookcase, late 19th c. | 667.59 | 10157 |   | 146 | 2409 / 146 | 2024-12-23 | 750 | 165 | 0 | 0 | 0 | 0 | Sold and paid in 2024 |
| H-2050 | 2024-11-20 | Tall case clock, Texas retailer label, c.1850 | 6400 | 10162 |   | 424 | 2501 / 224 | 2025-02-25 | 8000 | 1760 | 6400 | 0 | 6400 | 0 |   |
| H-2051 | 2024-11-21 | Guerrero tile panel, c.1935 | 130 | 10166 |   | 352 | 2501 / 151 | 2025-02-21 | 225 | 49.5 | 130 | 0 | 130 | 0 |   |
| H-2052 | 2024-11-28 | Platinum brooch, seed pearl, w/ appraisal copy | 470 | 10179 |   | 285 | 2501 / 83 | 2025-01-27 | 750 | 165 | 470 | 0 | 470 | 0 |   |
| H-2053 | 2024-12-03 | Walnut chest of drawers, mid-century | 125 | 10184 |   | 406 | 2501 / 206 | 2025-01-27 | 250 | 55 | 125 | 0 | 125 | 0 |   |
| H-2054 | 2024-12-17 | Spurs, double-mounted (pr), Texas, c.1915 | 610 | 10192 |   | 338 | 2501 / 137 | 2025-01-27 | 750 | 165 | 610 | 0 | 610 | 0 |   |
| H-2055 | 2024-12-26 | Texas maps and prints, various dates | 140 | 10198 |   | 327 | 2501 / 126 | 2025-01-27 | 300 | 66 | 140 | 0 | 140 | 0 |   |
| H-2056 | 2024-12-26 | Gouache brush country, signed and dated 1937 | 195 | 10200 |   | 344 | 2501 / 143 | 2025-01-28 | 375 | 82.5 | 195 | 0 | 195 | 0 |   |
| H-2057 | 2024-12-26 | Oil on canvas longhorn cattle, signed and dated 1937 | 370 | 10207 |   | 360 | 2501 / 159 | 2025-02-10 | 325 | 71.5 | 370 | 0 | 370 | 0 |   |
| H-2058 | 2025-01-07 | Coin silver julep cups (8), marked, 12 ozt | 985.83 | 10421 | 112 | 504 | 2502 / 64 | 2025-03-10 | 1700 | 374 | 0 | 985.83 | 985.83 | 0 |   |
| H-2059 | 2025-01-16 | Sterling and turquoise necklace, 18 in., size 6.5 | 1276.95 | 10425 | 175 | 564 | 2502 / 125 | 2025-03-03 | 2200 | 484 | 0 | 1276.95 | 1276.95 | 0 |   |
| H-2060 | 2025-01-16 | Saddle, floral tooled, unmarked, c.1920 | 355 | 10426 | 177 | 624 | 2502 / 187 | 2025-04-14 | 700 | 154 | 0 | 355 | 355 | 0 |   |
| H-2061 | 2025-01-30 | Silverplate julep cups (8), c.1940, 31 ozt | 410 | 10447 | 715 | 1285 | 2504 / 364 | 2025-06-04 | 350 | 77 | 0 | 410 | 410 | 0 | Passed in 2502 (row 480) |
| H-2062 | 2025-01-30 | Silverplate tea service, 5 pc, c.1890, 18 ozt | 480 | 10448 | 717 | 522 | 2502 / 82 | 2025-03-14 | 600 | 132 | 0 | 480 | 480 | 0 |   |
| H-2063 | 2025-02-10 | Retablo, tile-top table, 20th c. | 1300 | 10462 | 862 | 808 | 2503 / 170 | 2025-04-14 | 1600 | 352 | 0 | 1300 | 1300 | 0 |   |
| H-2064 | 2025-02-10 | Stoneware jugs (3), Meyer Pottery, good condition | 170 | 10463 | 864 | 797 | 2503 / 159 | 2025-04-22 | 200 | 44 | 0 | 170 | 170 | 0 |   |
| H-2065 | 2025-02-20 | Etching bluebonnet landscape, San Antonio school, c.1930 | 3075 | 10468 | 936 | 1545 | 2505 / 247 | 2025-07-21 | 3200 | 704 | 0 | 3075 | 3075 | 0 | Passed in 2503 (row 712) |
| H-2066 | 2025-02-20 | Cherry writing desk, c.1900 | 245 | 10469 | 938 | 740 | 2503 / 98 | 2025-05-12 | 300 | 66 | 0 | 245 | 245 | 0 |   |
| H-2067 | 2025-03-06 | Kashan runner, mid 20th c. | 210 | 10502 | 1519 | 697 | 2503 / 55 | 2025-05-12 | 325 | 71.5 | 0 | 210 | 210 | 0 |   |
| H-2068 | 2025-03-17 | Coin silver cigarette box, 20th c. | 700 | 10507 | 1643 | 836 | 2503 / 198 | 2025-04-17 | 1000 | 220 | 0 | 700 | 700 | 0 |   |
| H-2069 | 2025-03-20 | Mahogany hall bench, reproduction, 20th c. | 425 | 10509 | 1655 | 1066 | 2504 / 141 | 2025-06-04 | 600 | 132 | 0 | 425 | 425 | 0 |   |
| H-2070 | 2025-03-20 | Mexican sterling salt cellars (6), mid 20th c. | 110 | 10510 | 1657 | 1217 | 2504 / 294 | 2025-06-03 | 200 | 44 | 0 | 110 | 110 | 0 |   |
| H-2071 | 2025-03-20 | Cypress dining table w/ 2 leaves, late 19th c. | 1245 | 10511 | 1659 | 1145 | 2504 / 221 | 2025-06-09 | 1600 | 352 | 0 | 1245 | 1245 | 0 |   |
| H-2072 | 2025-03-31 | Pastel brush country, unsigned | 705 | 10514 | 1704 | 1267 | 2504 / 345 | 2025-06-02 | 1000 | 220 | 0 | 705 | 705 | 0 |   |
| H-2073 | 2025-04-03 | Sterling and turquoise diamond ring, 1.1 ct, size 6.5 | 665 | 10516 | 1720 | 965 | 2504 / 39 | 2025-06-02 | 600 | 132 | 0 | 665 | 665 | 0 |   |
| H-2074 | 2025-04-03 | Oil on canvas market day, Piedras Negras, ed. 14/30 | 260 | 10517 | 1722 | 972 | 2504 / 46 | 2025-06-02 | 375 | 82.5 | 0 | 260 | 260 | 0 |   |
| H-2075 | 2025-04-15 | Branding irons (9), various dates | 400 | 10555 | 2257 | 1247 | 2504 / 325 | 2025-06-05 | 400 | 88 | 0 | 400 | 400 | 0 |   |
| H-2076 | 2025-04-24 | 14k gold ring, sapphire, estate | 4435 | 10558 | 2466 | 1169 | 2504 / 245 | 2025-06-02 | 6250 | 1375 | 0 | 4435 | 4435 | 0 |   |
| H-2077 | 2025-04-24 | Bronze, mounted vaquero, ed. 3/12 | 5200 | 10559 | 2468 | 1650 | 2505 / 354 | 2025-07-22 | 8750 | 1925 | 0 | 5200 | 5200 | 0 |   |
| H-2078 | 2025-05-01 | 18k gold pocket watch, hunter case, c.1950 | 765 | 10563 | 2520 | 1767 | 2506 / 89 | 2025-09-08 | 1200 | 264 | 0 | 765 | 765 | 0 | Passed in 2504 (row 1082) |
| H-2079 | 2025-05-01 | Saddlebags (pr), Texas, c.1915 | 1270 | 10564 | 2522 | 996 | 2504 / 71 | 2025-06-03 | 1900 | 418 | 0 | 1270 | 1270 | 0 |   |
| H-2080 | 2025-05-06 | Hamadan carpet, 4'1" x 6'6" | 570 | 10568 | 2559 |   |   |   |   |   | 0 | 570 | 0 | 570 | Passed in 2504 (row 966); In stock |
| H-2081 | 2025-05-15 | Sterling candelabra (pr), marked, 12 ozt | 135.35 | 10573 | 2585 | 1642 | 2505 / 346 | 2025-07-31 | 225 | 49.5 | 0 | 135.35 | 135.35 | 0 |   |
| H-2082 | 2025-05-15 | Painted pine drop-leaf table, Texas German, c.1860 | 539.31 | 10574 | 2587 | 1561 | 2505 / 263 | 2025-07-29 | 800 | 176 | 0 | 539.31 | 539.31 | 0 |   |
| H-2083 | 2025-05-27 | Walnut blanket chest, Fredericksburg, attrib. | 2170 | 10608 | 2989 | 1315 | 2505 / 12 | 2025-08-01 | 2600 | 572 | 0 | 2170 | 2170 | 0 |   |
| H-2084 | 2025-05-27 | Cherry bookcase, Texas German, c.1860 | 320 | 10609 | 2991 | 1365 | 2505 / 62 | 2025-07-21 | 600 | 132 | 0 | 320 | 320 | 0 |   |
| H-2085 | 2025-06-02 | Coin silver cigarette box, c.1890, 18 ozt | 405 | 10615 | 3212 | 2462 | 2508 / 110 | 2025-11-17 | 350 | 77 | 0 | 405 | 405 | 0 | Paddle 900 in 2505 (row 1531); Paddle 900 in 2507 (row 2226) |
| H-2086 | 2025-06-02 | Taxco sterling julep cups (8), c.1890, 18 ozt | 115 | 10616 | 3214 | 2176 | 2507 / 145 | 2025-10-21 | 100 | 22 | 0 | 115 | 115 | 0 | Paddle 900 in 2505 (row 1599) |
| H-2087 | 2025-06-16 | Cut crystal stems (18), as found | 75 | 10624 | 3563 | 1420 | 2505 / 119 | 2025-08-01 | 150 | 33 | 0 | 75 | 75 | 0 |   |

… (42 more rows in the original file)

**Sheet: Ranch**

| Las Moras Ranch contents, contract 25-0417: cost allocated to 58 pieces (C7) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \$84,000 spread in proportion to the mid-point of the Schedule A estimates (relative sales value). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Price paid, ledger row 1650, check 10508, 03/19/2025 |   |   |   |   | 84000 |   |   |   |   |   |   |   |   |
| Item | Description | Low est. | High est. | Mid-point | Cost allocated | Register row | Sale / lot | Buyer paid | Hammer | Premium | Cost of pieces sold 2025 | Cost in stock 12/31/25 | Outcome |
| 25-0417-001 | Spade bit, South Texas, c.1900 | 3300 | 5000 | 4150 | 2646.17 |   |   |   |   |   | 0 | 2646.17 | Cancelled in 2504 (row 988); In stock |
| 25-0417-002 | Saddlebags (pr), marked, c.1925 | 1700 | 2600 | 2150 | 1370.91 | 1385 | 2505 / 83 | 2025-07-28 | 2100 | 462 | 1370.91 | 0 | Passed in 2504 (row 989) |
| 25-0417-003 | Silverplate water pitcher, c.1890, 18 ozt | 1100 | 1700 | 1400 | 892.68 | 1296 | 2504 / 375 | 2025-06-03 | 1500 | 330 | 892.68 | 0 |   |
| 25-0417-004 | Etching still life w/ agave, unsigned | 10500 | 16500 | 13500 | 8608.04 | 1230 | 2504 / 307 | 2025-06-02 | 15000 | 3300 | 8608.04 | 0 |   |
| 25-0417-005 | Cypress settee, Hill Country, c.1870 | 475 | 750 | 612.5 | 390.55 | 985 | 2504 / 59 | 2025-06-24 | 700 | 154 | 390.55 | 0 |   |
| 25-0417-006 | Painted pine drop-leaf table, early 20th c. | 375 | 600 | 487.5 | 310.85 | 1234 | 2504 / 311 | 2025-06-06 | 550 | 121 | 310.85 | 0 |   |
| 25-0417-007 | Cherry drop-leaf table, late 19th c. | 2600 | 4000 | 3300 | 2104.18 | 1810 | 2506 / 132 | 2025-09-10 | 3600 | 792 | 2104.18 | 0 | Passed in 2504 (row 1097) |
| 25-0417-008 | Kazak weaving, mid 20th c. | 500 | 750 | 625 | 398.52 | 1007 | 2504 / 82 | 2025-06-24 | 700 | 154 | 398.52 | 0 |   |
| 25-0417-009 | Oil on board portrait of a vaquero, signed l.r. | 3100 | 4500 | 3800 | 2423 |   |   |   |   |   | 0 | 2423 | Cancelled in 2504 (row 1278); In stock |
| 25-0417-010 | Silverplate bowl, repousse, monogrammed | 1500 | 2400 | 1950 | 1243.38 | 1125 | 2504 / 201 | 2025-06-03 | 1500 | 330 | 1243.38 | 0 |   |
| 25-0417-011 | Etching coastal bend, sailboats, San Antonio school, c.1930 | 1000 | 1600 | 1300 | 828.92 | 1026 | 2504 / 101 | 2025-06-03 | 1700 | 374 | 828.92 | 0 |   |
| 25-0417-012 | Etching portrait of a vaquero, 20x24 in. | 1200 | 1700 | 1450 | 924.57 | 1027 | 2504 / 102 | 2025-06-03 | 1700 | 374 | 924.57 | 0 |   |
| 25-0417-013 | Mahogany dining table w/ 2 leaves, c.1920 | 100 | 150 | 125 | 79.7 | 1244 | 2504 / 322 | 2025-06-02 | 125 | 27.5 | 79.7 | 0 |   |
| 25-0417-014 | Gouache Mission San Jose, signed l.l., framed | 250 | 375 | 312.5 | 199.26 | 1245 | 2504 / 323 | 2025-06-02 | 400 | 88 | 199.26 | 0 |   |
| 25-0417-015 | Watercolor bluebonnet landscape, 20x24 in. | 800 | 1200 | 1000 | 637.63 | 967 | 2504 / 41 | 2025-06-24 | 750 | 165 | 637.63 | 0 |   |
| 25-0417-016 | Taxco sterling bowl, repousse, marked, 12 ozt | 950 | 1500 | 1225 | 781.1 | 1289 | 2504 / 368 | 2025-06-23 | 950 | 209 | 781.1 | 0 |   |
| 25-0417-017 | Coin silver cigarette box, c.1940, 31 ozt | 1100 | 1700 | 1400 | 892.68 | 1746 | 2506 / 68 | 2025-09-08 | 1700 | 374 | 892.68 | 0 | Paddle 900 in 2505 (row 1468) |
| 25-0417-018 | Coin silver flatware, 48 pc, c.1940, 31 ozt | 400 | 600 | 500 | 318.82 | 1616 | 2505 / 320 | 2025-07-28 | 550 | 121 | 318.82 | 0 |   |
| 25-0417-019 | Mexican sterling flatware, 48 pc, 20th c. | 1000 | 1400 | 1200 | 765.16 | 1371 | 2505 / 68 | 2025-07-21 | 1500 | 330 | 765.16 | 0 |   |
| 25-0417-020 | Zapotec runner, mid 20th c. | 1000 | 1600 | 1300 | 828.92 | 1463 | 2505 / 164 | 2025-07-22 | 1600 | 352 | 828.92 | 0 |   |
| 25-0417-021 | Kashan rug, 6' x 9' | 2500 | 3900 | 3200 | 2040.42 | 1369 | 2505 / 66 | 2025-08-20 | 3200 | 704 | 2040.42 | 0 |   |
| 25-0417-022 | Coin silver tea service, 5 pc, monogrammed | 2900 | 4400 | 3650 | 2327.36 | 1475 | 2505 / 176 | 2025-08-20 | 2900 | 638 | 2327.36 | 0 |   |
| 25-0417-023 | Spurs, double-mounted (pr), unmarked, c.1920 | 1900 | 3000 | 2450 | 1562.2 | 1668 | 2505 / 372 | 2025-07-23 | 2600 | 572 | 1562.2 | 0 |   |
| 25-0417-024 | Saddlebags (pr), Texas, c.1915 | 2700 | 4200 | 3450 | 2199.83 | 1358 | 2505 / 55 | 2025-07-28 | 3200 | 704 | 2199.83 | 0 |   |
| 25-0417-025 | Oak ladder-back rocker, reproduction, 20th c. | 1000 | 1600 | 1300 | 828.92 | 2328 | 2507 / 298 | 2025-10-23 | 1300 | 286 | 828.92 | 0 | Paddle 900 in 2505 (row 1372) |
| 25-0417-026 | Bridle, braided rawhide, c.1930 | 6500 | 9750 | 8125 | 5180.76 | 1590 | 2505 / 294 | 2025-07-21 | 8500 | 1870 | 5180.76 | 0 |   |
| 25-0417-027 | Mexican sterling salt cellars (6), c.1940, 31 ozt | 1000 | 1400 | 1200 | 765.16 | 1323 | 2505 / 20 | 2025-07-22 | 1000 | 220 | 765.16 | 0 |   |
| 25-0417-028 | Zapotec carpet, 6' x 9' | 1600 | 2400 | 2000 | 1275.26 | 1448 | 2505 / 147 | 2025-07-21 | 2900 | 638 | 1275.26 | 0 |   |
| 25-0417-029 | Etching longhorn cattle, signed l.l., framed | 10500 | 16500 | 13500 | 8608.03 | 1676 | 2505 / 380 | 2025-07-22 | 14500 | 3190 | 8608.03 | 0 |   |
| 25-0417-030 | Oil on canvas portrait of a vaquero, signed and dated 1937 | 2500 | 3900 | 3200 | 2040.42 | 1787 | 2506 / 109 | 2025-09-16 | 4500 | 990 | 2040.42 | 0 |   |
| 25-0417-031 | Cypress sideboard, Victorian | 450 | 650 | 550 | 350.7 | 2448 | 2508 / 96 | 2025-12-15 | 650 | 143 | 350.7 | 0 | Paddle 900 in 2506 (row 1783) |
| 25-0417-032 | Kazak runner, 4'1" x 6'6" | 275 | 425 | 350 | 223.17 | 1859 | 2506 / 181 | 2025-09-10 | 400 | 88 | 223.17 | 0 |   |
| 25-0417-033 | Spur straps (pr), Texas, c.1915 | 650 | 950 | 800 | 510.11 | 1697 | 2506 / 18 | 2025-09-08 | 750 | 165 | 510.11 | 0 |   |
| 25-0417-034 | Cherry bookcase, c.1920 | 475 | 750 | 612.5 | 390.55 | 1778 | 2506 / 100 | 2025-09-08 | 650 | 143 | 390.55 | 0 |   |
| 25-0417-035 | Pine nightstands (pr), early 20th c. | 700 | 1100 | 900 | 573.87 | 1998 | 2506 / 322 | 2025-09-08 | 950 | 209 | 573.87 | 0 |   |
| 25-0417-036 | Coin silver cigarette box, 20th c. | 375 | 550 | 462.5 | 294.9 | 1996 | 2506 / 320 | 2025-09-16 | 550 | 121 | 294.9 | 0 |   |
| 25-0417-037 | Hamadan serape, wear, c.1920 | 1600 | 2300 | 1950 | 1243.38 | 1684 | 2506 / 4 | 2025-09-17 | 2700 | 594 | 1243.38 | 0 |   |
| 25-0417-038 | Mahogany nightstands (pr), early 20th c. | 1600 | 2300 | 1950 | 1243.38 | 1763 | 2506 / 85 | 2025-09-18 | 2200 | 484 | 1243.38 | 0 |   |
| 25-0417-039 | Pine sideboard, Hill Country, c.1870 | 850 | 1300 | 1075 | 685.45 | 1999 | 2506 / 323 | 2025-09-08 | 1100 | 242 | 685.45 | 0 |   |
| 25-0417-040 | Sterling compote, c.1940, 31 ozt | 1600 | 2200 | 1900 | 1211.5 | 2222 | 2507 / 191 | 2025-10-20 | 2700 | 594 | 1211.5 | 0 |   |
| 25-0417-041 | Burl walnut drop-leaf table, Texas German, c.1860 | 850 | 1300 | 1075 | 685.45 | 2288 | 2507 / 258 | 2025-10-20 | 1100 | 242 | 685.45 | 0 |   |
| 25-0417-042 | Spurs (pr), Texas, c.1915 | 850 | 1300 | 1075 | 685.45 | 2274 | 2507 / 244 | 2025-10-22 | 900 | 198 | 685.45 | 0 |   |
| 25-0417-043 | Oak writing desk, reproduction, 20th c. | 150 | 225 | 187.5 | 119.56 | 2112 | 2507 / 79 | 2025-10-21 | 200 | 44 | 119.56 | 0 |   |
| 25-0417-044 | Bridle, braided rawhide, Texas, c.1915 | 800 | 1100 | 950 | 605.75 |   |   |   |   |   | 0 | 605.75 | Paddle 900 in 2507 (row 2103); In stock |
| 25-0417-045 | Pastel longhorn cattle, San Antonio school, c.1930 | 3400 | 4900 | 4150 | 2646.17 | 2152 | 2507 / 119 | 2025-10-22 | 4800 | 1056 | 2646.17 | 0 |   |
| 25-0417-046 | Bronze still life w/ agave, ed. 14/30 | 4600 | 6500 | 5550 | 3538.86 | 2340 | 2507 / 310 | 2025-10-23 | 6000 | 1320 | 3538.86 | 0 |   |
| 25-0417-047 | Hatband, sterling, marked, c.1925 | 800 | 1300 | 1050 | 669.51 | 2347 | 2507 / 317 | 2025-10-21 | 1200 | 264 | 669.51 | 0 |   |
| 25-0417-048 | Saddle, plain, c.1930 | 425 | 600 | 512.5 | 326.79 | 2564 | 2509 / 72 | 2025-12-16 | 550 | 121 | 326.79 | 0 |   |
| 25-0417-049 | Kashan carpet, wear, c.1920 | 1000 | 1500 | 1250 | 797.04 | 2595 | 2509 / 103 | 2025-12-22 | 1200 | 264 | 797.04 | 0 |   |
| 25-0417-050 | Bit, ladies-leg shank, South Texas, c.1900 | 4300 | 6000 | 5150 | 3283.8 | 2671 | 2509 / 179 | 2026-01-09 | 5500 | 1210 | 0 | 3283.8 | Buyer paid in 2026; in stock at year end |
| 25-0417-051 | Sterling flatware, 48 pc, c.1890, 18 ozt | 550 | 800 | 675 | 430.4 | 2713 | 2509 / 222 | 2026-01-02 | 650 | 143 | 0 | 430.4 | Buyer paid in 2026; in stock at year end |
| 25-0417-052 | Bit, ladies-leg shank, c.1930 | 425 | 600 | 512.5 | 326.79 | 2634 | 2509 / 142 | 2025-12-16 | 600 | 132 | 326.79 | 0 |   |
| 25-0417-053 | Cherry hall bench, reproduction, 20th c. | 225 | 325 | 275 | 175.35 | 2612 | 2509 / 120 | 2025-12-15 | 375 | 82.5 | 175.35 | 0 |   |
| 25-0417-054 | Etching coastal bend, sailboats, 12x16 in., framed | 5500 | 8000 | 6750 | 4304.01 |   |   |   |   |   | 0 | 4304.01 | Never offered; in stock |
| 25-0417-055 | Zapotec rug, 4'1" x 6'6" | 800 | 1200 | 1000 | 637.63 |   |   |   |   |   | 0 | 637.63 | Never offered; in stock |
| 25-0417-056 | Bronze oak motte at dusk, 20x24 in. | 900 | 1300 | 1100 | 701.39 |   |   |   |   |   | 0 | 701.39 | Never offered; in stock |

… (9 more rows in the original file)

**Sheet: Open at Dec 31**

| Consigned lots sold but not settled at December 31, 2025 (C5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line reads live from the Lots sheet. Row number is the same as in the lot register file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sale | Lot | Item ID | Consignor | Description | Paddle | Hammer | Premium | Tax | Buyer paid | Settled | Commission | Charges | Due from buyer 12/31 | Due to consignor 12/31 | Register row |
| 2508 | 43 | 25-0506-011 | C-2297 | Bronze oak motte at dusk, 20x24 in. | 204 | 950 | 209 | 95.62 | 2025-12-29 | 2026-01-09 | 190 | 26.25 | 0 | 733.75 | 2397 |
| 2508 | 59 | 25-0516-007 | C-1560 | Mata Ortiz tile-top table, signed | 218 | 150 | 33 | 15.1 | 2025-12-22 | 2026-01-02 | 45 | 14.25 | 0 | 90.75 | 2413 |
| 2508 | 61 | 25-0518-007 | C-1997 | Etching market day, Piedras Negras, signed and dated 1937 | 219 | 2000 | 440 | 201.3 | 2025-12-29 | 2026-01-09 | 400 | 42 | 0 | 1558 | 2415 |
| 2508 | 80 | 25-0518-012 | C-1997 | Etching longhorn cattle, 20x24 in. | 204 | 21000 | 4620 | 2113.65 | 2025-12-29 | 2026-01-09 | 3150 | 327 | 0 | 17523 | 2433 |
| 2508 | 111 | 25-0516-001 | C-1560 | Pine chest of drawers, Hill Country, c.1870 | 159 | 450 | 99 | 45.29 | 2025-12-29 | 2026-01-09 | 135 | 18.75 | 0 | 296.25 | 2463 |
| 2508 | 127 | 25-0514-004 | C-1817 | 14k white gold necklace, 18 in., c.1925 | 187 | 1000 | 220 | 0 | 2025-12-31 | 2026-01-09 | 200 | 27 | 0 | 773 | 2479 |
| 2509 | 1 | 25-0506-014 | C-2297 | Oil on canvas coastal bend, sailboats, 12x16 in., framed | 140 | 950 | 209 | 0 | 2025-12-26 | 2026-01-16 | 190 | 26.25 | 0 | 733.75 | 2494 |
| 2509 | 6 | 25-0537-008 | C-1290 | Mesquite bookcase, late 19th c. | 152 | 750 | 165 | 75.49 | 2025-12-22 | 2026-01-16 | 150 | 23.25 | 0 | 576.75 | 2498 |
| 2509 | 11 | 25-0534-018 | C-1245 | Oil on board brush country, signed l.l., framed | 229 | 1700 | 374 | 171.11 | 2025-12-16 | 2026-01-16 | 340 | 37.5 | 0 | 1322.5 | 2503 |
| 2509 | 13 | 25-0529-011 | C-1579 | Heriz rug, 6' x 9' | 206 | 550 | 121 | 0 | 2025-12-19 | 2026-01-16 | 110 | 20.25 | 0 | 419.75 | 2505 |
| 2509 | 16 | 25-0524-010 | C-1708 | Oil on board oak motte at dusk, 12x16 in., framed | 201 | 900 | 198 | 0 | 2025-12-17 | 2026-01-16 | 180 | 25.5 | 0 | 694.5 | 2508 |
| 2509 | 18 | 25-0525-006 | C-2073 | Camera equipment, box lot, as found | 171 | 125 | 27.5 | 12.58 | 2025-12-22 | 2026-01-16 | 37.5 | 13.88 | 0 | 73.62 | 2510 |
| 2509 | 19 | 25-0532-019 | C-2105 | Oil on canvas oak motte at dusk, signed l.l., framed | 147 | 150 | 33 | 15.1 | 2025-12-22 | 2026-01-16 | 45 | 14.25 | 0 | 90.75 | 2511 |
| 2509 | 20 | 25-0529-009 | C-1579 | Oak side chair, Victorian | 196 | 225 | 49.5 | 0 | 2025-12-19 | 2026-01-16 | 67.5 | 15.38 | 0 | 142.12 | 2512 |
| 2509 | 21 | 25-0537-003 | C-1290 | Sterling flatware, 48 pc, c.1955, 44 ozt | 184 | 350 | 77 | 0 | 2025-12-19 | 2026-01-16 | 105 | 17.25 | 0 | 227.75 | 2513 |
| 2509 | 22 | 25-0402-030 | C-1871 | Silverplate water pitcher, mid 20th c. | 134 | 3200 | 704 | 0 | 2025-12-22 | 2026-01-16 | 0 | 60 | 0 | 3140 | 2514 |
| 2509 | 24 | 25-0519-007 | C-2020 | Etching river scene, signed l.r. | 159 | 1600 | 352 | 0 | 2025-12-15 | 2026-01-16 | 320 | 36 | 0 | 1244 | 2516 |
| 2509 | 25 | 25-0537-002 | C-1290 | Navajo weaving, wear, c.1920 | 191 | 500 | 110 | 50.33 | 2025-12-22 | 2026-01-16 | 100 | 19.5 | 0 | 380.5 | 2517 |
| 2509 | 26 | 25-0524-015 | C-1708 | Gouache street scene, San Antonio, unsigned | 122 | 1700 | 374 | 171.11 | 2025-12-15 | 2026-01-16 | 340 | 37.5 | 0 | 1322.5 | 2518 |
| 2509 | 27 | 25-0402-031 | C-1871 | Cypress pie safe, late 19th c. | 244 | 700 | 154 | 70.46 | 2025-12-19 | 2026-01-16 | 0 | 22.5 | 0 | 677.5 | 2519 |
| 2509 | 28 | 25-0521-002 | C-2054 | Hamadan carpet, mid 20th c. | 134 | 475 | 104.5 | 0 | 2025-12-22 | 2026-01-16 | 142.5 | 19.13 | 0 | 313.37 | 2520 |
| 2509 | 30 | 25-0508-014 | C-2047 | 18k gold pocket watch, hunter case, 6.2 dwt | 198 | 850 | 187 | 0 | 2025-12-19 | 2026-01-16 | 170 | 24.75 | 0 | 655.25 | 2522 |
| 2509 | 31 | 25-0536-001 | C-1375 | Chaps, batwing (pr), South Texas, c.1900 | 169 | 850 | 187 | 85.55 | 2025-12-15 | 2026-01-16 | 170 | 24.75 | 0 | 655.25 | 2523 |
| 2509 | 35 | 25-0525-002 | C-2073 | Mahogany writing desk, c.1900 | 184 | 475 | 104.5 | 0 | 2025-12-19 | 2026-01-16 | 142.5 | 19.13 | 0 | 313.37 | 2527 |
| 2509 | 41 | 25-0402-022 | C-1871 | Mexican sterling bowl, repousse, monogrammed | 184 | 1200 | 264 | 0 | 2025-12-19 | 2026-01-16 | 0 | 30 | 0 | 1170 | 2533 |
| 2509 | 42 | 25-0536-005 | C-1375 | Bridle, braided rawhide, marked, c.1925 | 140 | 850 | 187 | 0 | 2025-12-26 | 2026-01-16 | 170 | 24.75 | 0 | 655.25 | 2534 |
| 2509 | 43 | 25-0532-024 | C-2105 | Books, Texana (30+), good condition | 180 | 200 | 44 | 0 | 2025-12-22 | 2026-01-16 | 60 | 15 | 0 | 125 | 2535 |
| 2509 | 47 | 25-0540-002 | C-1457 | Saddle, plain, Mexican, late 19th c. | 101 | 375 | 82.5 | 37.74 | 2025-12-15 | 2026-01-16 | 112.5 | 17.63 | 0 | 244.87 | 2539 |
| 2509 | 50 | 25-0529-008 | C-1579 | Oil on canvas portrait of a vaquero, signed and dated 1937 | 148 | 2800 | 616 | 0 | 2025-12-15 | 2026-01-16 | 560 | 54 | 0 | 2186 | 2542 |
| 2509 | 51 | 25-0537-012 | C-1290 | Taxco sterling ladle, mid 20th c. | 154 | 275 | 60.5 | 27.68 | 2025-12-16 | 2026-01-16 | 82.5 | 16.13 | 0 | 176.37 | 2543 |
| 2509 | 52 | 25-0534-004 | C-1245 | Stoneware jugs (3), Meyer Pottery, as found | 229 | 125 | 27.5 | 12.58 | 2025-12-16 | 2026-01-16 | 37.5 | 13.88 | 0 | 73.62 | 2544 |
| 2509 | 53 | 25-0524-002 | C-1708 | Oil on board street scene, San Antonio, signed l.l., framed | 110 | 4300 | 946 | 432.8 | 2025-12-22 | 2026-01-16 | 645 | 76.5 | 0 | 3578.5 | 2545 |
| 2509 | 54 | 25-0530-003 | C-1747 | Oak pie safe, Texas German, c.1860 | 159 | 275 | 60.5 | 0 | 2025-12-15 | 2026-01-16 | 82.5 | 16.13 | 0 | 176.37 | 2546 |
| 2509 | 57 | 25-0538-011 | C-1357 | Bridle, braided rawhide, c.1930 | 165 | 175 | 38.5 | 0 | 2025-12-26 | 2026-01-16 | 52.5 | 14.63 | 0 | 107.87 | 2549 |
| 2509 | 58 | 25-0532-004 | C-2105 | Mahogany nightstands (pr), early 20th c. | 179 | 800 | 176 | 80.52 | 2025-12-15 | 2026-01-16 | 160 | 24 | 0 | 616 | 2550 |
| 2509 | 59 | 25-0534-013 | C-1245 | Spurs (pr), Texas, c.1915 | 171 | 2400 | 528 | 241.56 | 2025-12-22 | 2026-01-16 | 480 | 48 | 0 | 1872 | 2551 |
| 2509 | 61 | 25-0524-001 | C-1708 | Watercolor brush country, 12x16 in., framed | 236 | 2800 | 616 | 281.82 | 2025-12-15 | 2026-01-16 | 560 | 54 | 0 | 2186 | 2553 |
| 2509 | 63 | 25-0521-003 | C-2054 | Mexican sterling tea service, 5 pc, monogrammed | 170 | 250 | 55 | 25.16 | 2025-12-22 | 2026-01-16 | 75 | 15.75 | 0 | 159.25 | 2555 |
| 2509 | 65 | 25-0524-007 | C-1708 | Bronze bluebonnet landscape, 20x24 in. | 238 | 2900 | 638 | 291.89 | 2025-12-15 | 2026-01-16 | 580 | 55.5 | 0 | 2264.5 | 2557 |
| 2509 | 67 | 25-0535-009 | C-1473 | 14k gold cuff links, c.1950 | 147 | 3100 | 682 | 312.02 | 2025-12-22 | 2026-01-16 | 465 | 58.5 | 0 | 2576.5 | 2559 |
| 2509 | 69 | 25-0519-006 | C-2020 | Etching oak motte at dusk, San Antonio school, c.1930 | 188 | 750 | 165 | 0 | 2025-12-15 | 2026-01-16 | 150 | 23.25 | 0 | 576.75 | 2561 |
| 2509 | 71 | 25-0524-006 | C-1708 | Bronze street scene, San Antonio, illegibly signed | 194 | 6500 | 1430 | 0 | 2025-12-22 | 2026-01-16 | 975 | 109.5 | 0 | 5415.5 | 2563 |
| 2509 | 73 | 25-0535-006 | C-1473 | Neon beer sign, good condition | 134 | 475 | 104.5 | 0 | 2025-12-22 | 2026-01-16 | 142.5 | 19.13 | 0 | 313.37 | 2565 |
| 2509 | 74 | 25-0505-004 | C-1409 | Sterling tray, marked, 12 ozt | 140 | 900 | 198 | 0 | 2025-12-26 | 2026-01-16 | 180 | 25.5 | 0 | 694.5 | 2566 |
| 2509 | 78 | 25-0524-004 | C-1708 | Lithograph oak motte at dusk, signed and dated 1937 | 214 | 3400 | 748 | 0 | 2025-12-22 | 2026-01-16 | 510 | 63 | 0 | 2827 | 2570 |
| 2509 | 80 | 25-0536-002 | C-1375 | Bit, ladies-leg shank, South Texas, c.1900 | 214 | 6500 | 1430 | 0 | 2025-12-22 | 2026-01-16 | 975 | 109.5 | 0 | 5415.5 | 2572 |
| 2509 | 81 | 25-0533-004 | C-1160 | Sterling water pitcher, monogrammed | 155 | 200 | 44 | 20.13 | 2025-12-18 | 2026-01-16 | 60 | 15 | 0 | 125 | 2573 |
| 2509 | 82 | 25-0540-004 | C-1457 | Quirt and reata, South Texas, c.1900 | 122 | 900 | 198 | 90.59 | 2025-12-15 | 2026-01-16 | 180 | 25.5 | 0 | 694.5 | 2574 |
| 2509 | 84 | 25-0534-019 | C-1245 | Spurs, single-mounted (pr), engraved, c.1910 | 191 | 300 | 66 | 30.2 | 2025-12-22 | 2026-01-16 | 90 | 16.5 | 0 | 193.5 | 2576 |
| 2509 | 85 | 25-0521-006 | C-2054 | Mexican sterling flatware, 48 pc, c.1955, 44 ozt | 227 | 400 | 88 | 40.26 | 2025-12-23 | 2026-01-16 | 120 | 18 | 0 | 262 | 2577 |
| 2509 | 86 | 25-0522-003 | C-1224 | Watercolor portrait of a vaquero, unsigned | 203 | 1200 | 264 | 0 | 2025-12-18 | 2026-01-16 | 240 | 30 | 0 | 930 | 2578 |
| 2509 | 88 | 25-0529-004 | C-1579 | Talavera olla, c.1935 | 159 | 300 | 66 | 0 | 2025-12-15 | 2026-01-16 | 90 | 16.5 | 0 | 193.5 | 2580 |
| 2509 | 91 | 25-0524-016 | C-1708 | Oil on board street scene, San Antonio, unsigned | 203 | 1300 | 286 | 0 | 2025-12-18 | 2026-01-16 | 260 | 31.5 | 0 | 1008.5 | 2583 |
| 2509 | 92 | 25-0519-004 | C-2020 | Watercolor brush country, San Antonio school, c.1930 | 191 | 55 | 12.1 | 5.54 | 2025-12-22 | 2026-01-16 | 16.5 | 12.83 | 0 | 25.67 | 2584 |
| 2509 | 93 | 25-0538-004 | C-1357 | Oil on board street scene, San Antonio, 20x24 in. | 203 | 750 | 165 | 0 | 2025-12-18 | 2026-01-16 | 150 | 23.25 | 0 | 576.75 | 2585 |
| 2509 | 96 | 25-0536-004 | C-1375 | Bridle, braided rawhide, unmarked, c.1920 | 165 | 950 | 209 | 0 | 2025-12-26 | 2026-01-16 | 190 | 26.25 | 0 | 733.75 | 2588 |
| 2509 | 102 | 25-0524-008 | C-1708 | Oil on board portrait of a vaquero, ed. 14/30 | 244 | 275 | 60.5 | 27.68 | 2025-12-19 | 2026-01-16 | 82.5 | 16.13 | 0 | 176.37 | 2594 |

… (126 more rows in the original file)

**Sheet: New procedure**

| How to record a sale: seven short entries, worked for sale 2509 (December 13, 2025) |   |   |   |   |
|---|---|---|---|---|
| Figures are live from the Lots sheet, so the pattern can be tested against a real sale. |   |   |   |   |
| Step | Account | Debit | Credit | When, from what report, and what to watch |
| 1 | Morning after the sale: consigned lots, one entry |   |   |   |
|   | 1200 Due from buyers | 320591 |   | From the Sale Close Report, the CON totals LESS the paddle 900 invoice. Post totals. The report lists invoices by paddle, so the paddle 900 figure is on it. If an owned lot is on paddle 900, take it off the HSE total, not CON. Do not post owned lots here. Own codes must be right before the sale … |
|   | 4010 Buyer's premium |   | 55254.1 |   |
|   | 2200 Sales tax payable |   | 14182.3 |   |
|   | 2050 Due to consignors (full hammer) |   | 251155 |   |
| 2 | As money comes in: one line per deposit |   |   |   |
|   | 1010 Operating account (consigned invoices paid by 12/31) | 208613 |   | From the deposit slip and the paid-invoice listing. 1200 must equal the CON lots on the Unpaid Invoice List. |
|   | 1200 Due from buyers |   | 208613 |   |
| 3 | Owned pieces, when the buyer has paid in full |   |   |   |
|   | 1010 Operating account | 6317.39 |   | From the paid-invoice listing, HSE lots. Title passes on payment (Conditions of Sale 5), so this is the right day for owned pieces. Cost from Pedro's log. Purchases go to 1300 when bought, never to 5100. |
|   | 4200 House stock sales (hammer and premium) |   | 5947.5 |   |
|   | 2200 Sales tax payable |   | 369.89 |   |
|   | 5200 Cost of house stock sold | 2697.56 |   |   |
|   | 1300 House stock inventory |   | 2697.56 |   |
| 4 | A buyer defaults and the sale is cancelled (paddle 245) |   |   |   |
|   | 2050 Due to consignors | 11625 |   | At 45 days, the day Danielle cancels in GavelBase. She tells Opal. If it is known by the time the year-end statements are issued, it belongs in the old year. |
|   | 4010 Buyer's premium | 2557.5 |   |   |
|   | 2200 Sales tax payable | 1170.08 |   |   |
|   | 1200 Due from buyers |   | 15352.6 |   |
| 5 | Settlement day: one entry for the sale |   |   |   |
|   | 2050 Due to consignors | 239530 |   | From the Settlement Register totals. Opal keys contract terms that are not standard from the list on Special contracts. An advance due back is credited to 1250 here. A guarantee shortfall is debited to 4190. The entry is shown as one; late payers settle on a later Friday. |
|   | 4190 Incentives (Lavaca 4%) | 2050 |   |   |
|   | 4100 Consignor commissions |   | 35516.5 |   |
|   | 4110 Consignor charges |   | 5681.17 |   |
|   | 1010 Settlement checks |   | 200382 |   |
| 6 | At any date statements are issued (always December 31) |   |   |   |
|   | 2050 Due to consignors | 41197.7 |   | Commission is earned at the hammer, but the register gives totals only on settlement day. For a sale still unsettled when statements are issued, accrue commission and charges from the Open Consignor Balance and the contract rates, then reverse it when step 5 is posted. Also accrue any incentive or … |
|   | 4100 Consignor commissions |   | 35516.5 |   |
|   | 4110 Consignor charges |   | 5681.17 |   |
| 7 | Monthly tie-out, by Danielle |   |   |   |
|   | 1200 = Unpaid Invoice List, consigned lots |   |   | Danielle prints the Open Consignor Balance to the shared drive for Vernon in place of her spreadsheet. A passed lot is never posted, whatever paddle the clerk gives it. |
|   | 2050 = Open Consignor Balance (gross of commission until step 5 or 6) |   |   |   |
|   | 2060 = member pieces on contract |   |   |   |
|   | 1300 = tags on Pedro's shelf |   |   |   |
|   | 1290 = nil. Close the account |   |   |   |
| Where is a lot when a buyer calls? In GavelBase, by lot, paddle or invoice. Every 2025 lot line in the ledger already agrees with GavelBase to the cent (Tie-outs), so the ledger holds nothing about a lot that GavelBase does not. |   |   |   |   |
| Own code: the front office sets it from the signed contract, not Pedro from who brought the piece in. HSE = the Gallery holds title. CON = anyone else does, including an owner. |   |   |   |   |

… (5 more sheets in the original file: Time and Connector, Tie-outs, Judgment and limits, Lots, Ledger)

## Memo to Ann Butler - 2025 books inspection.docx

[Open the file](output/Memo%20to%20Ann%20Butler%20-%202025%20books%20inspection.docx) · Word document, 43 KB

**MEMORANDUM**

**To:** Ann Butler

**From:** Reggie Franklin

**Date:** April 20, 2026

**Subject:** Inspection of our 2025 books

#### The short answers

**1. Are we recording our business the right way? No.** We book consigned property as if we owned it, we count lots that never sold, and we leave out what we owe consignors. We booked a 2025 profit of \$191,259. Done properly, 2025 is a **loss of \$24,637**. Revenue is \$1,184,963, not \$3,545,378.

**2. Is the bookkeeping a sensible use of Opal's and Danielle's time? No. Do not sign the Connector.** They spend 46% of their logged time copying or checking what GavelBase already reports. Posting totals from reports we already pay for would free about 346 hours a year at no cost.

#### What you have to decide

|       | **Decision**                                      | **What I recommend**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | **By**                                                             |
|-------|---------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| **1** | **The bank's compliance certificate (Exhibit C)** | **Do not sign the draft.** It shows a current ratio of 2.23. The right figure is **0.90**, and the bank requires 1.25. Even leaving out what we owe you, it is only 1.00. Delivering a certificate that is materially untrue is itself a default (8.1(c)). Send our own corrected statements, a true certificate, and a written notice asking Margaret Bryant for a waiver. Until she gives one, the bank may stop advances and call the \$110,000 line (8.1(b), 8.2). Have a lawyer read it all first. | April 30. The notice is due ten days after you learn of this (6.2) |
| **2** | **GavelBase Connector**                           | **No.** Let the price lapse. The arithmetic is in the section on Opal's and Danielle's time.                                                                                                                                                                                                                                                                                                                                                                                                            | April 30                                                           |
| **3** | **The correcting entries**                        | **Approve the twelve entries in the workbook, have Opal post them, and have John review them.** John should not prepare or post them. His letter says he cannot both prepare our records and review them without extra safeguards. January 2026 needs matching changes; they are listed.                                                                                                                                                                                                                | Before statements go to the bank                                   |
| **4** | **A new way to post each sale**                   | **Yes.** The steps are under "The new routine for a sale." The front office, not Pedro, should set the Own code, and set it from the signed contract.                                                                                                                                                                                                                                                                                                                                                   | Next sale                                                          |
| **5** | **The \$39,544 we owe you**                       | Your 18 pieces (contract 25-0388) were booked as our own sales. The money is yours on written demand. Have Vernon approve this entry, because it benefits you. I would leave the money in until the bank has answered.                                                                                                                                                                                                                                                                                  | With item 3                                                        |

**We are also using consignors' money.** On December 31 we had \$138,216 in the bank. Of what buyers had already paid us, \$198,262 belonged to consignors, including you. We were **\$60,046 short**, so the January settlements depended on money that came in later. Texas auctioneer rules may require that money to be kept apart. I have not checked them. Ask the lawyer.

#### 2025 as we booked it and as it should be

|                                   | **As booked** | **As it should be** | **Change**  |
|-----------------------------------|---------------|---------------------|-------------|
| Revenue                           | 3,545,378     | **1,184,963**       | (2,360,415) |
| Net income (loss)                 | 191,259       | **(24,637)**        | (215,897)   |
| Current assets, December 31       | 322,366       | **370,622**         | 48,256      |
| Total assets                      | 361,606       | **409,862**         | 48,256      |
| Liabilities (all current)         | 144,348       | **410,497**         | 266,149     |
| Members' equity                   | 217,258       | **(635)**           | (217,892)   |
| Current ratio (bank minimum 1.25) | 2.23          | **0.90**            | (1.33)      |

The same errors were in the opening balances. The December 31, 2024 ratio comes to 1.17, not the 1.35 our books showed. The lawyer should decide how the letter to the bank deals with that. The 2024 column in this year's statements must be restated too.

#### What is wrong, what to do instead, and what it did to 2025

[TABLE]

C9 moves sales of our own pieces to their own line and changes no total. Rounded figures may differ by \$1. GAAP references are on the Findings sheet.

**What we do right.** We record sales of our own pieces at full price, on the day the buyer pays. Sales tax, card and platform fees, insurance, equipment and depreciation, payroll, members' payments and draws, the bank line, rent and everyday bills are all posted properly. Commission was right on all 2,220 settled lots. Opal's keying is accurate too: all 4,413 lot lines in the ledger match GavelBase. The fault is in the rules she was given.

#### The new routine for a sale

1\. **Morning after the sale.** One entry for consigned lots, from the Sale Close Report less paddle 900: Due from buyers, against premium, sales tax and Due to consignors.

2\. **Each deposit.** One line against Due from buyers.

3\. **When a buyer pays for one of our own pieces.** Book the sale, and move its cost out of stock using Pedro's log.

4\. **Settlement day.** One entry from the Settlement Register. It clears Due to consignors and books commission, charges, and any advance, incentive or guarantee.

5\. **When Danielle cancels a sale.** She tells Opal, who reverses that invoice.

6\. **December 31.** Accrue commission and charges on lots sold but not settled.

The New procedure sheet works these through with the real figures for the December sale.

#### Where people have told you different things

- **John and the contracts.** John says to show everything net with one year-end entry, and that profit will not move. He is right about consigned lots and wrong about the rest; he says he has not read the contracts. House stock and the ranch pieces were ours, so \$249,472 of sales stays at full price. His entry would leave profit at \$191,259 and leave what we owe consignors off the balance sheet. Its revenue, \$1,219,212, comes near the right figure only by accident.

- **Opal's manual and the contracts.** The manual says an unpaid invoice is not income and that year end "evens out." The consignment agreement says we earn our commission at the fall of the hammer. The agreement is right, because it sets out what we were hired to do and when we have done it. The two year ends together added \$107,287 to 2025 profit. For pieces we own the manual is right, because title passes only on payment.

- **Opal and Oscar on account 1290.** Opal thinks it clears when the piece goes back up and sells. Oscar says those lots did not make reserve. Oscar is right, and the Conditions of Sale say so. 1290 never clears, because nobody owes us that money. When the piece does sell, we book it a second time; 76 of those pieces have since sold to real buyers.

- **Pedro's codes and the paper.** The paper is right, because title decides this and not who carried the piece in. He coded the ranch pieces as consigned, but we bought them. He coded yours as house property, but title stayed with you.

- **GavelBase Software and our time log.** They say 38 hours saved a sale at \$45. The log shows 33 hours that the Connector could replace, at \$31.40. The log is right: it is our own time at our own cost, and they give no source for theirs.

#### Opal's and Danielle's time, and the Connector

For one sale, Opal spent 33 hours keying lots and settlements and fixing keying errors. Danielle spent 9.5 hours on her Consignor Owed spreadsheet, which has matched GavelBase every time. That is 42.5 of 91.5 hours. Both jobs should stop. Opal should post totals from the Sale Close Report and the Settlement Register. Danielle should print the Open Consignor Balance for Vernon and agree it to the ledger each month. Opal asked how she would look up a lot. She would look in GavelBase, which already holds every lot line she keys.

| **The arithmetic, per year (9 sales)**                                         | **Amount**    |
|--------------------------------------------------------------------------------|---------------|
| Most the Connector could replace: 33 hours x 9 x \$31.40                       | \$9,326       |
| Connector cost: \$5,940, plus one third of the \$1,900 setup                   | \$6,573       |
| Apparent gain against the way we work now                                      | \$2,752       |
| **Posting totals instead:** saves Opal 270 hours and Danielle 76.5, at no cost | \$10,551      |
| What that leaves the Connector to save: 3 hours x 9 x \$31.40                  | \$848         |
| **Loss from signing, per year** (\$17,177 over the 36-month term)              | **(\$5,726)** |

I estimate the new posting at four hours a sale, three of them Opal's. It has not been timed. It would have to take Opal more than 23 hours a sale before the Connector paid. The savings are freed hours, not cash, unless you cut hours.

The Connector would also post the wrong entries. As quoted, it repeats C1 to C3 every night. It allows one posting trigger for all lots, but consigned lots need the sale date and our own need the payment date. It reads the Own code and not the contract. It does not post advances, special terms or stock cost, which is where much of our trouble lies.

#### What I could not settle

- **The lease.** There is none in the folder. If the gallery lease runs more than 12 months, GAAP puts it on the balance sheet, and the bank ratio falls further. Give it to John.

- **A stock count.** The \$67,530 of stock comes from Pedro's log, the ranch schedule and GavelBase. Please have it counted. Look first for ranch items 001 and 009 (cost \$5,069). Their sale was cancelled in July and they were never re-offered. Danielle sends cancelled pieces back to consignors, but these are ours.

- **Bills and payroll at year end.** We keep no list of unpaid bills, and the folder has no January bills or pay period dates. John will test this. Anything he finds lowers the ratio.

- **Paddle 245.** I left his nine December lots out, because his card and check both came back. Counting them would add \$5,042 to profit and would not cure the ratio.

- **Whether we can carry on as we are.** We have a loss, no equity, and a line the bank may call. GAAP makes us assess that and perhaps disclose it. Raise it with John now, not in June.
