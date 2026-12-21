# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BVM\_040\_GL\_Conversion\_Workbook.xlsx

[Open the file](output/BVM_040_GL_Conversion_Workbook.xlsx) · Excel workbook, 1.1 MB

**Sheet: Summary**

| Bracken Valley GL conversion: Company 040, Mock 2 |   |   |   |   |
|---|---|---|---|---|
| Balances at 12/31/2025 and activity January to March 2026. Data as of 03/31/2026. |   |   |   |   |
| Result |   |   |   |   |
| Lines in the load file | 919 |   |   |   |
| Total debits | 128,077,975.22 |   |   |   |
| Total credits | 128,077,975.22 |   |   |   |
| JobLedger accounts covered | 288 |   |   |   |
| New accounts needed first | 5 |   |   |   |
| 39990 after the GL file | 11,245,548.91 |   |   |   |
| 39990 after all modules | 0 |   |   |   |
| Net income, year to date, both ledgers | 575672 |   |   |   |
| Checks (live) |   |   |   |   |
| Check | Amount or count | Should be | Result | What it proves |
| JobLedger TB in balance, every column | 0 | 0 | PASS | The starting point adds to zero |
| TB less load file, every account and period | 0 | 0 | PASS | Every balance and every month carried over to the cent |
| TB accounts missing from the crosswalk | 0 | 0 | PASS | Policy 2.4: every account has a disposition |
| GL lines with no rule | 0 | 0 | PASS | No split line fell through |
| GL keys not on the crosswalk | 0 | 0 | PASS | Every rule leads to a destination |
| Crosswalk rows failing a validation rule | 0 | 0 | PASS | CV-01 to CV-10: no line will be rejected |
| Month out of balance, any branch | 0 | 0 | PASS | Company and branch both balance in every period |
| Conversion journals out of balance | 0 | 0 | PASS | AR, AP and FA journals each balance |
| Contract split less JobLedger 1310 and 1250 | 0 | 0 | PASS | WIP schedule agrees to the ledger at each month-end |
| Retainage terms not recognized | 0 | 0 | PASS | No new wording on the WIP schedule |
| 2900 split less other companies' ledgers | 0 | 0 | PASS | LCG Inc. and Mill Creek agree with us |
| Module reports less control accounts | 0 | 0 | PASS | AR, AP and FA subledgers agree to the GL |
| 39990 after step 4 | 0 | 0 | PASS | The window can be closed |
| Net income, Trestle less JobLedger | 0 | 0 | PASS | Geography changes, profit does not |
| 40900 less earned revenue on group jobs, WIP | 0 | 0 | PASS | No group-company job is sitting in outside revenue |
| New accounts over the limit of five | 0 | 0 | PASS | Policy 2.2 |
| Overhead net of recovery, Trestle less JobLedger | 0 | 0 | PASS | The Bracken number can be rebuilt exactly |
| All checks |   |   | PASS |   |
| Judgment calls |   |   |   |   |
| Cash pool is not cash | Account 4471 is LCG Inc.'s bank account. JobLedger 1015 (5,998,309.02) loads to 14200, due from company 010. I relied on BVM's monthly tie to Treasury's position report, which was not in the folder. |   |   |   |
| Retainage split on milestones | Retainage is a receivable only when the release milestone is met and nothing but time remains. 1,847,360.00 qualifies at March 31; 6,633,043.00 stays a contract asset. Half of job 25-1014 qualifies. |   |   |   |
| Pools in cost of revenue | Fleet, shop and field payroll cost, and the recovery against them, go to the three pools per policy 4.1. Nothing is spread to jobs: the largest pool balance is under the 1.5% limit. |   |   |   |
| Unsplit overhead goes to 199 | JobLedger department 00 means nobody split it. I used department 199 rather than guess. |   |   |   |
| Field equipment depreciation | JobLedger charges all shop and field equipment depreciation to the fab shop (6410-05). I left it in the shop pool. Part of it supports equipment recovered through the fleet pool, so the two over-recoveries are best read together. |   |   |   |
| Legal and audit split by vendor | 6570 holds both. Keating Moerlein goes to 63400, Barnhill to 63450. I took Keating to be a law firm from its name. |   |   |   |
| Ohio CAT is an operating tax | It is on gross receipts, so 64800, not income tax. |   |   |   |
| March comp reclass stays in March | GJ03-WC1 corrects February but was booked March 12. It loads in March so each month ties to JobLedger. |   |   |   |
| Receivables from group companies | Loaded without an affiliate code because the 12/31/25 balance by customer is not in the files. The AR module supplies the split from the as-of date. |   |   |   |
| Mock data cleared before the final | The April file is a full reload from 12/31/2025, not an add-on. The mock must be wiped first. |   |   |   |
| Where things are |   |   |   |   |
| Crosswalk / Reverse crosswalk | Old to new, and new to old. |   |   |   |
| Account requests / New accounts | Decisions, and the setup sheet for Joseph. |   |   |   |
| TB tie-out / Trestle TB / Modules &amp; 39990 | Proof that the file is complete, and what the ledger looks like after each step. |   |   |   |
| Old vs new statements / Overhead view | What changes for readers, and the Bracken management number rebuilt. |   |   |   |
| Contracts / Group companies | Job-level and company-level support. |   |   |   |
| Load lines | The CSV, with the formulas behind it. |   |   |   |
| Grey tabs | Settings and source data. These are what change in April; the steps are in the write-up. |   |   |   |

**Sheet: Crosswalk**

| Crosswalk: every JobLedger account to its Trestle code |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per destination, so a split account has several rows. Credits are negative. April columns are built and hidden. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Green = new account. Grey = inactive, nothing to load (Natural shows where it would go). Split rules are on the Split rules tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| JobLedger account | JobLedger description | JobLedger flag | Treatment | How the split is made | Company | Branch | Natural | Natural description | Dept | Cost type | Affiliate | Trestle code | Balance 12/31/25 | Jan-26 | Feb-26 |
| 1010-00 | Cash - Depository x3320 |   | Direct |   | 040 | 400 | 10200 | Cash - depository accounts | 000 | 00 | 000 | 040-400-10200-000-00-000 | 64118.8 | 7225.25 | -32473.5 |
| 1015-00 | Cash - Sweep x4471 |   | Direct |   | 040 | 400 | 14200 | Due from affiliates - cash pool | 000 | 00 | 010 | 040-400-14200-000-00-010 | 7,418,306.52 | -46695 | -1,083,960.34 |
| 1020-00 | Cash - AP checks x3338 |   | Direct |   | 040 | 400 | 20150 | Outstanding checks - zero-balance accounts | 000 | 00 | 000 | 040-400-20150-000-00-000 | -588204 | -113914 | 170179 |
| 1030-00 | Cash - Payroll x3346 |   | Direct, nil |   | 040 | 400 | 10300 | Cash - payroll accounts | 000 | 00 | 000 | 040-400-10300-000-00-000 | 0 | 0 | 0 |
| 1040-10 | Petty cash - Florence |   | Direct |   | 040 | 400 | 10400 | Petty cash | 000 | 00 | 000 | 040-400-10400-000-00-000 | 500 | 0 | 0 |
| 1040-20 | Petty cash - Dayton |   | Direct |   | 040 | 400 | 10400 | Petty cash | 000 | 00 | 000 | 040-400-10400-000-00-000 | 750 | 0 | 0 |
| 1040-30 | Petty cash - Lexington |   | Direct |   | 040 | 400 | 10400 | Petty cash | 000 | 00 | 000 | 040-400-10400-000-00-000 | 400 | 0 | 0 |
| 1050-00 | Cash - escrow (Dayton bldg) |   | Direct |   | 040 | 400 | 10500 | Restricted cash | 000 | 00 | 000 | 040-400-10500-000-00-000 | 212000 | 0 | 0 |
| 1060-00 | Cash - Peoples Bank (closed 2021) | Inactive | Inactive |   |   |   | 10200 | Cash - depository accounts |   |   |   |   | 0 | 0 | 0 |
| 1070-00 | Cash - Payroll old | Inactive | Inactive |   |   |   | 10300 | Cash - payroll accounts |   |   |   |   | 0 | 0 | 0 |
| 1200-00 | Accounts receivable |   | Direct |   | 040 | 400 | 12000 | Accounts receivable - trade &amp; contract | 000 | 00 | 000 | 040-400-12000-000-00-000 | 11,864,220.37 | 449463 | 275734 |
| 1250-00 | Retainage receivable |   | Split | By job, WIP schedule | 040 | 400 | 12200 | Retainage receivable | 000 | 00 | 000 | 040-400-12200-000-00-000 | 539000 | -25500 | 1422500 |
| 1250-00 | Retainage receivable |   | Split | By job, WIP schedule | 040 | 400 | 12200 | Retainage receivable | 000 | 00 | 010 | 040-400-12200-000-00-010 | 0 | 0 | 0 |
| 1250-00 | Retainage receivable |   | Split | By job, WIP schedule | 040 | 400 | 12200 | Retainage receivable | 000 | 00 | 020 | 040-400-12200-000-00-020 | 0 | 0 | 0 |
| 1250-00 | Retainage receivable |   | Split | By job, WIP schedule | 040 | 400 | 12200 | Retainage receivable | 000 | 00 | 030 | 040-400-12200-000-00-030 | 0 | 0 | 0 |
| 1250-00 | Retainage receivable |   | Split | By job, WIP schedule | 040 | 400 | 12600 | Contract assets - retainage | 000 | 00 | 000 | 040-400-12600-000-00-000 | 5185087 | 279081 | -876696 |
| 1250-00 | Retainage receivable |   | Split | By job, WIP schedule | 040 | 400 | 12600 | Contract assets - retainage | 000 | 00 | 010 | 040-400-12600-000-00-010 | 799320 | 104640 | 117220 |
| 1250-00 | Retainage receivable |   | Split | By job, WIP schedule | 040 | 400 | 12600 | Contract assets - retainage | 000 | 00 | 020 | 040-400-12600-000-00-020 | 70600 | 22940 | 26480 |
| 1250-00 | Retainage receivable |   | Split | By job, WIP schedule | 040 | 400 | 12600 | Contract assets - retainage | 000 | 00 | 030 | 040-400-12600-000-00-030 | 295340 | 59390 | 73250 |
| 1260-00 | Retainage rec - old system | Inactive | Inactive |   |   |   | 12200 | Retainage receivable |   |   |   |   | 0 | 0 | 0 |
| 1290-00 | Allowance for bad debts |   | Direct |   | 040 | 400 | 12900 | Allowance for credit losses | 000 | 00 | 000 | 040-400-12900-000-00-000 | -96500 | -7500 | -3119.25 |
| 1295-00 | Employee advances |   | Direct |   | 040 | 400 | 12800 | Receivables - employees &amp; other | 000 | 00 | 000 | 040-400-12800-000-00-000 | 3250 | 0 | 1500 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 12500 | Contract assets - costs &amp; earnings in excess of billings | 000 | 00 | 000 | 040-400-12500-000-00-000 | 1,741,419.34 | -308850 | 17745.5 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 12500 | Contract assets - costs &amp; earnings in excess of billings | 000 | 00 | 010 | 040-400-12500-000-00-010 | 0 | 0 | 0 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 12500 | Contract assets - costs &amp; earnings in excess of billings | 000 | 00 | 020 | 040-400-12500-000-00-020 | 71582.3 | 16821.7 | -36873.6 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 12500 | Contract assets - costs &amp; earnings in excess of billings | 000 | 00 | 030 | 040-400-12500-000-00-030 | 195283 | -6247.45 | -54453.9 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 24500 | Contract liabilities - billings in excess of costs &amp; earnings | 000 | 00 | 000 | 040-400-24500-000-00-000 | -2,784,522.19 | 370260 | 245495 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 24500 | Contract liabilities - billings in excess of costs &amp; earnings | 000 | 00 | 010 | 040-400-24500-000-00-010 | -676903 | 112128 | 394164 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 24500 | Contract liabilities - billings in excess of costs &amp; earnings | 000 | 00 | 020 | 040-400-24500-000-00-020 | 0 | 0 | 0 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 24500 | Contract liabilities - billings in excess of costs &amp; earnings | 000 | 00 | 030 | 040-400-24500-000-00-030 | -46216.6 | 6593.58 | 18118.7 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 24600 | Provision for losses on contracts | 000 | 00 | 000 | 040-400-24600-000-00-000 | -134256 | 27060.4 | 8750.11 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 24600 | Provision for losses on contracts | 000 | 00 | 010 | 040-400-24600-000-00-010 | 0 | 0 | 0 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 24600 | Provision for losses on contracts | 000 | 00 | 020 | 040-400-24600-000-00-020 | 0 | 0 | 0 |
| 1310-00 | Over/under billings - net |   | Split | By job, WIP schedule | 040 | 400 | 24600 | Provision for losses on contracts | 000 | 00 | 030 | 040-400-24600-000-00-030 | 0 | 0 | 0 |
| 1315-00 | Underbillings - DO NOT USE | Inactive | Inactive |   |   |   | 12500 | Contract assets - costs &amp; earnings in excess of billings |   |   |   |   | 0 | 0 | 0 |
| 1320-00 | Billings in excess - DO NOT USE | Inactive | Inactive |   |   |   | 24500 | Contract liabilities - billings in excess of costs &amp; earnings |   |   |   |   | 0 | 0 | 0 |
| 1410-10 | Parts inventory - Florence whse |   | Direct, new acct |   | 040 | 400 | 13000 | Inventory - parts, truck stock &amp; refrigerant | 000 | 00 | 000 | 040-400-13000-000-00-000 | 148220 | 9138.94 | 4145.8 |
| 1410-20 | Parts inventory - Dayton whse |   | Direct, new acct |   | 040 | 400 | 13000 | Inventory - parts, truck stock &amp; refrigerant | 000 | 00 | 000 | 040-400-13000-000-00-000 | 97615.2 | 7570.71 | 12917.5 |
| 1410-30 | Parts inventory - Lexington whse |   | Direct, new acct |   | 040 | 400 | 13000 | Inventory - parts, truck stock &amp; refrigerant | 000 | 00 | 000 | 040-400-13000-000-00-000 | 71804.7 | 6251.52 | 5949 |
| 1420-00 | Truck stock |   | Direct, new acct |   | 040 | 400 | 13000 | Inventory - parts, truck stock &amp; refrigerant | 000 | 00 | 000 | 040-400-13000-000-00-000 | 126540 | 6475.33 | 4917.36 |
| 1430-00 | Refrigerant |   | Direct, new acct |   | 040 | 400 | 13000 | Inventory - parts, truck stock &amp; refrigerant | 000 | 00 | 000 | 040-400-13000-000-00-000 | 41876.2 | -4912.24 | 20149.1 |
| 1440-00 | Copper hedge deposit | Inactive | Inactive |   |   |   | 13400 | Deposits |   |   |   |   | 0 | 0 | 0 |
| 1490-00 | Inventory reserve |   | Direct, new acct |   | 040 | 400 | 13000 | Inventory - parts, truck stock &amp; refrigerant | 000 | 00 | 000 | 040-400-13000-000-00-000 | -35000 | 0 | 0 |
| 1510-00 | Land |   | Direct |   | 040 | 400 | 15100 | Land | 000 | 00 | 000 | 040-400-15100-000-00-000 | 640000 | 0 | 0 |
| 1520-00 | Building |   | Direct |   | 040 | 400 | 15200 | Buildings | 000 | 00 | 000 | 040-400-15200-000-00-000 | 1985400 | 0 | 0 |
| 1530-00 | Leasehold improvements |   | Direct |   | 040 | 400 | 15300 | Leasehold improvements | 000 | 00 | 000 | 040-400-15300-000-00-000 | 312751 | 0 | 0 |
| 1540-00 | Shop &amp; field equipment |   | Direct |   | 040 | 400 | 15400 | Construction &amp; shop equipment | 000 | 00 | 000 | 040-400-15400-000-00-000 | 2,864,119.35 | 0 | 47215.6 |
| 1550-00 | Vehicles |   | Direct |   | 040 | 400 | 15500 | Vehicles | 000 | 00 | 000 | 040-400-15500-000-00-000 | 4918660 | 118640 | 0 |
| 1560-00 | Office equip, computers &amp; software |   | Direct |   | 040 | 400 | 15600 | Office equipment, computers &amp; software | 000 | 00 | 000 | 040-400-15600-000-00-000 | 611205 | 0 | 0 |
| 1570-00 | Construction in progress |   | Direct |   | 040 | 400 | 15700 | Construction in progress | 000 | 00 | 000 | 040-400-15700-000-00-000 | 0 | 0 | 22800 |
| 1580-00 | Capital lease equipment | Inactive | Inactive |   |   |   | 17200 | Finance lease right-of-use assets |   |   |   |   | 0 | 0 | 0 |
| 1610-00 | Investment - Covington Riverfront JV |   | Direct, new acct |   | 040 | 400 | 17700 | Investment in unconsolidated joint ventures | 000 | 00 | 000 | 040-400-17700-000-00-000 | 486320 | 18240 | -8384.5 |
| 1620-00 | A/D - building |   | Direct |   | 040 | 400 | 16200 | Accum depr - buildings | 000 | 00 | 000 | 040-400-16200-000-00-000 | -1,012,440.60 | -8450.17 | -8450.17 |
| 1630-00 | A/D - leasehold improvements |   | Direct |   | 040 | 400 | 16300 | Accum depr - leasehold improvements | 000 | 00 | 000 | 040-400-16300-000-00-000 | -188200 | -2606.26 | -2606.26 |
| 1640-00 | A/D - shop &amp; field equipment |   | Direct |   | 040 | 400 | 16400 | Accum depr - construction &amp; shop equipment | 000 | 00 | 000 | 040-400-16400-000-00-000 | -1,779,318.04 | -21960.4 | -21960.4 |
| 1650-00 | A/D - vehicles |   | Direct |   | 040 | 400 | 16500 | Accum depr - vehicles | 000 | 00 | 000 | 040-400-16500-000-00-000 | -3,120,447.90 | -61387.8 | -61387.8 |

… (286 more rows and more columns in the original file)

**Sheet: Account requests**

| New account requests: decisions |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 requests for 75 accounts. Five accounts added, the policy limit (2.2). Decided-by column left for sign-off. |   |   |   |   |   |   |   |   |   |   |
| Req no. | Date | Requested by | Account(s) requested | No. asked | Decision | No. added | Account | What they get | Why | Decided by |
| NA-01 | 04/02/26 | Steven Willis, Service Mgr, BVM | Service agreement revenue - Florence / Dayton / Lexington | 3 | Approved in part | 1 | 40400 | One account, Service agreement revenue, department 270. Branches 410, 420 and 430 give Florence, Dayton and Lexington. January to March is already split: 248,351.52 / 170,552.11 / 108,663.50. | Agreement and call revenue behave differently and nothing on the chart separates them. Branch is a segment, so three accounts would repeat it. |   |
| NA-02 | 04/02/26 | Steven Willis, Service Mgr, BVM | Unearned service agreements - Florence / Dayton / Lexington | 3 | Approved in part | 1 | 24550 | One account, Contract liabilities - unearned service agreements. Branch detail comes from the agreement list now and the Service module (phase 2) later. | It cannot share 24500, which has to agree to the WIP schedule. Balance sheet accounts post at branch 400 only (CV-09), so a split by branch is not possible in the ledger. |   |
| NA-03 | 04/03/26 | Steven Willis / Fatima Palmer, BVM | Parts inventory - Florence, Dayton, Lexington; truck stock; refrigerant | 5 | Approved in part | 1 | 13000 | One account, Inventory. Keep the old account number in the reference field on each entry and the five balances stay available. Location and pounds move to the Inventory module in phase 2. | The chart has no inventory account. Location, truck and quantity are not natural accounts. EPA tracks refrigerant by the pound; the ledger holds dollars. |   |
| NA-04 | 04/03/26 | Fatima Palmer, Acctg Mgr, BVM | Inventory reserve | 1 | Declined | 0 | 13000 | The 38,500.00 reserve is a credit inside 13000, reference 1490-00. The auditors get the same number from one filter. | This would have been the sixth account. Of the six without a home on the chart, this one loses least by sharing. Inventory is reported net of the write-down either way. |   |
| NA-05 | 04/06/26 | William Bradley, President, BVM | Investment in Covington Riverfront JV | 1 | Approved | 1 | 17700 | Investment in unconsolidated joint ventures. Balance 513,077.75. | 40% and one committee seat of three is significant influence, not control: equity method. 14900 is for subsidiaries and is eliminated. |   |
| NA-06 | 04/06/26 | William Bradley, President, BVM | JV earnings | 1 | Approved | 1 | 70450 | Equity in earnings of unconsolidated joint ventures. January to March 56,757.75. | The share of earnings is shown on its own line under the equity method. Burying it in 70400 Other income would hide it. |   |
| NA-07 | 04/06/26 | William Bradley, President, BVM | Vehicle cost by truck, units 101-138 | 38 | Declined | 0 | 582xx | Fleet &amp; equipment module: cost, meter and fuel card by unit number. Total fleet cost stays in the 582xx pool. | 38 accounts for something the module already records. JobLedger fuel and repair lines carry no unit number, so there is no history by truck to bring over; it starts at go-live. |   |
| NA-08 | 04/07/26 | Brandon Patterson, Treasury &amp; Surety, LCG | Contract revenue - bonded / unbonded | 2 | Declined | 0 | 40100 / 40200 / 40900 | Job master: bonded Y/N and surety. Bonded revenue and backlog come from a Projects report. | It describes the job, not the revenue. A job can become bonded after it starts; a field can be changed, posted revenue cannot. |   |
| NA-09 | 04/07/26 | Brandon Patterson, Treasury &amp; Surety, LCG | Retainage receivable by GC, top ten | 10 | Declined | 0 | 12200 / 12600 | Retainage by customer from the Projects and Receivables records. The March split by job is on the Contracts tab. | Customer is already on the record, and the top ten changes. What the bank will want is new: 12200 is due, 12600 is still conditional. |   |
| NA-10 | 04/08/26 | Lisa Jimenez, Tax Director, LCG | Use tax payable - Ohio / Kentucky | 2 | Declined | 0 | 22100 | One account. Payables tax jurisdiction separates Ohio and Kentucky for the returns. Converted balances keep 2210-10 (Ohio, 19,576.64) and 2210-20 (Kentucky, 24,256.87) in the reference. | Jurisdiction is a field on the invoice line. Two accounts now means one for every state we enter. |   |
| NA-11 | 04/08/26 | Lisa Jimenez, Tax Director, LCG | Golf and entertainment | 1 | Declined | 0 | 64360 | Already there: 64360 Entertainment &amp; club costs, separate from 64350 Meals. January to March 11,911.78 and 12,343.24. | No new account needed. JobLedger kept the two apart, so the history is clean. |   |
| NA-12 | 04/09/26 | Fatima Palmer, Acctg Mgr, BVM | Fringes payable - Pipefitters / Sheet Metal / Plumbers / Laborers | 4 | Declined | 0 | 21300 | Benefit remittance record in Payroll: fund, trade, local, month worked. Converted balances keep the four old account numbers in the reference, so each fund still ties. | Fund is a field on the remittance. The auditors tie to the remittance report, not to the account. |   |
| NA-13 | 04/09/26 | Fatima Palmer, Acctg Mgr, BVM | Prevailing wage labor; prevailing wage burden | 2 | Declined | 0 | 50100 / 50200 | Time line in Payroll carries the wage determination number, job and class. Job master flags prevailing wage. | Certified payroll is produced from time records. An account split would not produce the report. |   |
| NA-14 | 04/13/26 | Victoria Reyes, CFO, LCG | Integration costs - BVM | 1 | Declined | 0 | 63300, dept 980 | Department 980 works in every company and every account; filter Company 040 for Bracken alone. The 84,450.00 of Hartwell invoices already spent in February and March is loaded there, so it can be pulled from the first day. | Policy 2.5 puts integration costs in department 980. One BVM account would miss travel, legal and anything booked in another company. |   |
| NA-15 | 04/14/26 | Fatima Palmer, Acctg Mgr, BVM | BVM suspense | 1 | Declined | 0 | 19950 | Already there: 19950 Suspense. The 4,218.36 credit is loaded to it. | One suspense account for the group, with a 30-day rule. This balance is already older than that and needs an owner. |   |
|   |   |   | Total | 75 |   | 5 |   |   |   |   |
|   |   |   | Limit under policy 2.2 |   |   | 5 |   |   |   |   |

**Sheet: New accounts**

| Accounts to add to the chart before the file is loaded |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Set these up exactly as shown. The file uses these numbers. |   |   |   |   |   |   |   |   |   |   |
| Natural | Description | Class | Normal bal | Control module | Dept allowed | Cost type | Affiliate | Branches | Request | Notes for setup |
| 13000 | Inventory - parts, truck stock &amp; refrigerant | Asset | Dr | None | 000 | 00 | No | 400 only | NA-03 (and NA-04) | Reserve is carried here as a credit. Becomes the Inventory control account in phase 2; leave it open to journals until then. |
| 17700 | Investment in unconsolidated joint ventures | Asset | Dr | None | 000 | 00 | No | 400 only | NA-05 | Keep out of the 14xxx range so consolidation does not try to eliminate it. |
| 24550 | Contract liabilities - unearned service agreements | Liability | Cr | None | 000 | 00 | Optional | 400 only | NA-02 | Affiliate Optional, same as 24500, in case a group company buys an agreement. |
| 40400 | Service agreement revenue | Revenue | Cr | None | 270 | 00 | No | 410, 420, 430 | NA-01 | Same settings as 40300 but department 270 only. An agreement sold to a group company goes to 40900. |
| 70450 | Equity in earnings of unconsolidated joint ventures | Other / tax | Cr | None | 000 | 00 | No | 400 only | NA-06 | Credit is income. Reports below operating income. |

**Sheet: TB tie-out**

| Tie-out: JobLedger trial balance to the load file |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each JobLedger account, each period. "In the file" adds up the Load lines tab by old account number. Conversion-only entries are left out here and tied on Modules &amp; 39990. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | JobLedger trial balance |   |   |   |   |   | In the load file |   |   |   |   |   | Difference |   |
| Account | Description | 12/31/25 | Jan-26 | Feb-26 | Mar-26 | Apr-26 | As-of balance | 12/31/25 | Jan-26 | Feb-26 | Mar-26 | Apr-26 | As-of balance | 12/31/25 | Jan-26 |
| 1010-00 | Cash - Depository x3320 | 64118.8 | 7225.25 | -32473.5 | 63784.8 | 0 | 102655 | 64118.8 | 7225.25 | -32473.5 | 63784.8 | 0 | 102655 | 0 | 0 |
| 1015-00 | Cash - Sweep x4471 | 7,418,306.52 | -46695 | -1,083,960.34 | -289342 | 0 | 5,998,309.02 | 7,418,306.52 | -46695 | -1,083,960.34 | -289342 | 0 | 5,998,309.02 | 0 | 0 |
| 1020-00 | Cash - AP checks x3338 | -588204 | -113914 | 170179 | -116437 | 0 | -648377 | -588204 | -113914 | 170179 | -116437 | 0 | -648377 | 0 | 0 |
| 1030-00 | Cash - Payroll x3346 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1040-10 | Petty cash - Florence | 500 | 0 | 0 | 0 | 0 | 500 | 500 | 0 | 0 | 0 | 0 | 500 | 0 | 0 |
| 1040-20 | Petty cash - Dayton | 750 | 0 | 0 | 0 | 0 | 750 | 750 | 0 | 0 | 0 | 0 | 750 | 0 | 0 |
| 1040-30 | Petty cash - Lexington | 400 | 0 | 0 | 0 | 0 | 400 | 400 | 0 | 0 | 0 | 0 | 400 | 0 | 0 |
| 1050-00 | Cash - escrow (Dayton bldg) | 212000 | 0 | 0 | 0 | 0 | 212000 | 212000 | 0 | 0 | 0 | 0 | 212000 | 0 | 0 |
| 1060-00 | Cash - Peoples Bank (closed 2021) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1070-00 | Cash - Payroll old | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1200-00 | Accounts receivable | 11,864,220.37 | 449463 | 275734 | -544115 | 0 | 12,045,301.57 | 11,864,220.37 | 449463 | 275734 | -544115 | 0 | 12,045,301.57 | 0 | 0 |
| 1250-00 | Retainage receivable | 6889347 | 440551 | 762754 | 387751 | 0 | 8480403 | 6889347 | 440551 | 762754 | 387751 | 0 | 8480403 | 0 | 0 |
| 1260-00 | Retainage rec - old system | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1290-00 | Allowance for bad debts | -96500 | -7500 | -3119.25 | -7500 | 0 | -114619 | -96500 | -7500 | -3119.25 | -7500 | 0 | -114619 | 0 | 0 |
| 1295-00 | Employee advances | 3250 | 0 | 1500 | 0 | 0 | 4750 | 3250 | 0 | 1500 | 0 | 0 | 4750 | 0 | 0 |
| 1310-00 | Over/under billings - net | -1,633,613.24 | 217767 | 592946 | 495720 | 0 | -327180 | -1,633,613.24 | 217767 | 592946 | 495720 | 0 | -327180 | 0 | 0 |
| 1315-00 | Underbillings - DO NOT USE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1320-00 | Billings in excess - DO NOT USE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1410-10 | Parts inventory - Florence whse | 148220 | 9138.94 | 4145.8 | 3062.2 | 0 | 164567 | 148220 | 9138.94 | 4145.8 | 3062.2 | 0 | 164567 | 0 | 0 |
| 1410-20 | Parts inventory - Dayton whse | 97615.2 | 7570.71 | 12917.5 | 1487.08 | 0 | 119590 | 97615.2 | 7570.71 | 12917.5 | 1487.08 | 0 | 119590 | 0 | 0 |
| 1410-30 | Parts inventory - Lexington whse | 71804.7 | 6251.52 | 5949 | 7850.84 | 0 | 91856 | 71804.7 | 6251.52 | 5949 | 7850.84 | 0 | 91856 | 0 | 0 |
| 1420-00 | Truck stock | 126540 | 6475.33 | 4917.36 | 5185.61 | 0 | 143118 | 126540 | 6475.33 | 4917.36 | 5185.61 | 0 | 143118 | 0 | 0 |
| 1430-00 | Refrigerant | 41876.2 | -4912.24 | 20149.1 | -5319.03 | 0 | 51794.1 | 41876.2 | -4912.24 | 20149.1 | -5319.03 | 0 | 51794.1 | 0 | 0 |
| 1440-00 | Copper hedge deposit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1490-00 | Inventory reserve | -35000 | 0 | 0 | -3500 | 0 | -38500 | -35000 | 0 | 0 | -3500 | 0 | -38500 | 0 | 0 |
| 1510-00 | Land | 640000 | 0 | 0 | 0 | 0 | 640000 | 640000 | 0 | 0 | 0 | 0 | 640000 | 0 | 0 |
| 1520-00 | Building | 1985400 | 0 | 0 | 0 | 0 | 1985400 | 1985400 | 0 | 0 | 0 | 0 | 1985400 | 0 | 0 |
| 1530-00 | Leasehold improvements | 312751 | 0 | 0 | 0 | 0 | 312751 | 312751 | 0 | 0 | 0 | 0 | 312751 | 0 | 0 |
| 1540-00 | Shop &amp; field equipment | 2,864,119.35 | 0 | 47215.6 | 0 | 0 | 2,911,334.95 | 2,864,119.35 | 0 | 47215.6 | 0 | 0 | 2,911,334.95 | 0 | 0 |
| 1550-00 | Vehicles | 4918660 | 118640 | 0 | -64380 | 0 | 4972920 | 4918660 | 118640 | 0 | -64380 | 0 | 4972920 | 0 | 0 |
| 1560-00 | Office equip, computers &amp; software | 611205 | 0 | 0 | 0 | 0 | 611205 | 611205 | 0 | 0 | 0 | 0 | 611205 | 0 | 0 |
| 1570-00 | Construction in progress | 0 | 0 | 22800 | 6450 | 0 | 29250 | 0 | 0 | 22800 | 6450 | 0 | 29250 | 0 | 0 |
| 1580-00 | Capital lease equipment | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1610-00 | Investment - Covington Riverfront JV | 486320 | 18240 | -8384.5 | 16902.2 | 0 | 513078 | 486320 | 18240 | -8384.5 | 16902.2 | 0 | 513078 | 0 | 0 |
| 1620-00 | A/D - building | -1,012,440.60 | -8450.17 | -8450.17 | -8450.17 | 0 | -1,037,791.11 | -1,012,440.60 | -8450.17 | -8450.17 | -8450.17 | 0 | -1,037,791.11 | 0 | 0 |
| 1630-00 | A/D - leasehold improvements | -188200 | -2606.26 | -2606.26 | -2606.26 | 0 | -196019 | -188200 | -2606.26 | -2606.26 | -2606.26 | 0 | -196019 | 0 | 0 |
| 1640-00 | A/D - shop &amp; field equipment | -1,779,318.04 | -21960.4 | -21960.4 | -21960.4 | 0 | -1,845,199.30 | -1,779,318.04 | -21960.4 | -21960.4 | -21960.4 | 0 | -1,845,199.30 | 0 | 0 |
| 1650-00 | A/D - vehicles | -3,120,447.90 | -61387.8 | -61387.8 | -2476.51 | 0 | -3,245,699.91 | -3,120,447.90 | -61387.8 | -61387.8 | -2476.51 | 0 | -3,245,699.91 | 0 | 0 |
| 1660-00 | A/D - office, computers &amp; software | -428116 | -8525.48 | -8525.48 | -8525.48 | 0 | -453693 | -428116 | -8525.48 | -8525.48 | -8525.48 | 0 | -453693 | 0 | 0 |
| 1680-00 | A/D - capital lease equip | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1700-00 | ROU asset - leases | 1,318,204.40 | -16420.5 | -16420.5 | -16420.5 | 0 | 1,268,942.75 | 1,318,204.40 | -16420.5 | -16420.5 | -16420.5 | 0 | 1,268,942.75 | 0 | 0 |
| 1800-00 | Prepaid insurance | 96320 | 148400 | -73200 | 15200 | 0 | 186720 | 96320 | 148400 | -73200 | 15200 | 0 | 186720 | 0 | 0 |
| 1810-00 | Prepaid software | 48211 | 117600 | -13900 | -4100 | 0 | 147811 | 48211 | 117600 | -13900 | -4100 | 0 | 147811 | 0 | 0 |
| 1820-00 | Prepaid - other | 0 | 12400 | -1033.33 | -1033.33 | 0 | 10333.3 | 0 | 12400 | -1033.33 | -1033.33 | 0 | 10333.3 | 0 | 0 |
| 1830-00 | Prepaid income tax | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1850-00 | Deposits | 38900 | 0 | 0 | 0 | 0 | 38900 | 38900 | 0 | 0 | 0 | 0 | 38900 | 0 | 0 |
| 1999-00 | Suspense | -2978.36 | 0 | -1240 | 0 | 0 | -4218.36 | -2978.36 | 0 | -1240 | 0 | 0 | -4218.36 | 0 | 0 |
| 2010-00 | Accounts payable | -5,186,402.91 | -246390 | -247400 | 60811.4 | 0 | -5,619,381.87 | -5,186,402.91 | -246390 | -247400 | 60811.4 | 0 | -5,619,381.87 | 0 | 0 |
| 2020-00 | Retainage payable - subs | -948210 | -160163 | -168462 | -91473.5 | 0 | -1,368,309.66 | -948210 | -160163 | -168462 | -91473.5 | 0 | -1,368,309.66 | 0 | 0 |
| 2050-00 | Credit cards payable | 0 | -12400 | 12400 | 0 | 0 | 0 | 0 | -12400 | 12400 | 0 | 0 | 0 | 0 | 0 |
| 2060-00 | AP - conversion 2018 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2110-00 | Accrued payroll | -318442 | -41200.2 | 18844.9 | -27316 | 0 | -368113 | -318442 | -41200.2 | 18844.9 | -27316 | 0 | -368113 | 0 | 0 |
| 2120-00 | Federal w/h &amp; FICA | -84210.2 | 0 | 0 | 0 | 0 | -84210.2 | -84210.2 | 0 | 0 | 0 | 0 | -84210.2 | 0 | 0 |
| 2130-10 | State/city w/h - OH | -11208.3 | -1732.04 | -1813.66 | -1690.65 | 0 | -16444.7 | -11208.3 | -1732.04 | -1813.66 | -1690.65 | 0 | -16444.7 | 0 | 0 |
| 2130-20 | State/occupational w/h - KY | -14377.9 | -1417.13 | -1483.9 | -1383.27 | 0 | -18662.2 | -14377.9 | -1417.13 | -1483.9 | -1383.27 | 0 | -18662.2 | 0 | 0 |
| 2140-00 | 401k payable | -9120.5 | 0 | 0 | 0 | 0 | -9120.5 | -9120.5 | 0 | 0 | 0 | 0 | -9120.5 | 0 | 0 |

… (235 more rows and more columns in the original file)

**Sheet: Trestle TB**

| Company 040 trial balance as it will stand in Trestle |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Month-end balances (year to date for income and expense), then the conversion entries and what the modules post. |   |   |   |   |   |   |   |   |   |   |   |   |
| Credits negative. Green = new account. |   |   |   |   |   |   |   |   |   |   |   |   |
| Natural | Description | Class | 12/31/25 | 01/31/26 | 02/28/26 | 03/31/26 | 04/30/26 | Conversion entries | After the GL file | Posted by modules | Final balance | Comes from JobLedger |
| 10200 | Cash - depository accounts | Asset | 64118.8 | 71344 | 38870.5 | 102655 | 0 | 0 | 102655 | 0 | 102655 | 1010-00 |
| 10300 | Cash - payroll accounts | Asset | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1030-00 |
| 10400 | Petty cash | Asset | 1650 | 1650 | 1650 | 1650 | 0 | 0 | 1650 | 0 | 1650 | 1040-10/20/30 |
| 10500 | Restricted cash | Asset | 212000 | 212000 | 212000 | 212000 | 0 | 0 | 212000 | 0 | 212000 | 1050-00 |
| 12000 | Accounts receivable - trade &amp; contract | Asset | 11,864,220.37 | 12,313,683.53 | 12,589,417.03 | 12,045,301.57 | 0 | -12,045,301.57 | 0 | 12,045,301.57 | 12,045,301.57 | 1200-00 |
| 12200 | Retainage receivable | Asset | 539000 | 513500 | 1936000 | 1847360 | 0 | 0 | 1847360 | 0 | 1847360 | 1250-00 |
| 12500 | Contract assets - costs &amp; earnings in excess of billings | Asset | 2,008,284.37 | 1,710,008.90 | 1,636,427.02 | 1,712,715.37 | 0 | 0 | 1,712,715.37 | 0 | 1,712,715.37 | 1310-00 |
| 12600 | Contract assets - retainage | Asset | 6350347 | 6816398 | 6156652 | 6633043 | 0 | 0 | 6633043 | 0 | 6633043 | 1250-00 |
| 12800 | Receivables - employees &amp; other | Asset | 3250 | 3250 | 4750 | 4750 | 0 | 0 | 4750 | 0 | 4750 | 1295-00 |
| 12900 | Allowance for credit losses | Asset | -96500 | -104000 | -107119 | -114619 | 0 | 0 | -114619 | 0 | -114619 | 1290-00 |
| 13000 | Inventory - parts, truck stock &amp; refrigerant | Asset | 451056 | 475581 | 523659 | 532426 | 0 | 0 | 532426 | 0 | 532426 | 1410-10/20/30, 1420-00, 1430-00, 1490-00 |
| 13100 | Prepaid insurance | Asset | 96320 | 244720 | 171520 | 186720 | 0 | 0 | 186720 | 0 | 186720 | 1800-00 |
| 13200 | Prepaid software &amp; subscriptions | Asset | 48211 | 165811 | 151911 | 147811 | 0 | 0 | 147811 | 0 | 147811 | 1810-00 |
| 13300 | Prepaid expenses - other | Asset | 0 | 12400 | 11366.7 | 10333.3 | 0 | 0 | 10333.3 | 0 | 10333.3 | 1820-00 |
| 13400 | Deposits | Asset | 38900 | 38900 | 38900 | 38900 | 0 | 0 | 38900 | 0 | 38900 | 1850-00 |
| 14200 | Due from affiliates - cash pool | Asset | 7,418,306.52 | 7,371,611.52 | 6,287,651.18 | 5,998,309.02 | 0 | 0 | 5,998,309.02 | 0 | 5,998,309.02 | 1015-00 |
| 15100 | Land | Asset | 640000 | 640000 | 640000 | 640000 | 0 | -640000 | 0 | 640000 | 640000 | 1510-00 |
| 15200 | Buildings | Asset | 1985400 | 1985400 | 1985400 | 1985400 | 0 | -1985400 | 0 | 1985400 | 1985400 | 1520-00 |
| 15300 | Leasehold improvements | Asset | 312751 | 312751 | 312751 | 312751 | 0 | -312751 | 0 | 312751 | 312751 | 1530-00 |
| 15400 | Construction &amp; shop equipment | Asset | 2,864,119.35 | 2,864,119.35 | 2,911,334.95 | 2,911,334.95 | 0 | -2,911,334.95 | 0 | 2,911,334.95 | 2,911,334.95 | 1540-00 |
| 15500 | Vehicles | Asset | 4918660 | 5037300 | 5037300 | 4972920 | 0 | -4972920 | 0 | 4972920 | 4972920 | 1550-00 |
| 15600 | Office equipment, computers &amp; software | Asset | 611205 | 611205 | 611205 | 611205 | 0 | -611205 | 0 | 611205 | 611205 | 1560-00 |
| 15700 | Construction in progress | Asset | 0 | 0 | 22800 | 29250 | 0 | 0 | 29250 | 0 | 29250 | 1570-00 |
| 16200 | Accum depr - buildings | Asset | -1,012,440.60 | -1,020,890.77 | -1,029,340.94 | -1,037,791.11 | 0 | 1,037,791.11 | 0 | -1,037,791.11 | -1,037,791.11 | 1620-00 |
| 16300 | Accum depr - leasehold improvements | Asset | -188200 | -190806 | -193413 | -196019 | 0 | 196019 | 0 | -196019 | -196019 | 1630-00 |
| 16400 | Accum depr - construction &amp; shop equipment | Asset | -1,779,318.04 | -1,801,278.46 | -1,823,238.88 | -1,845,199.30 | 0 | 1,845,199.30 | 0 | -1,845,199.30 | -1,845,199.30 | 1640-00 |
| 16500 | Accum depr - vehicles | Asset | -3,120,447.90 | -3,181,835.65 | -3,243,223.40 | -3,245,699.91 | 0 | 3,245,699.91 | 0 | -3,245,699.91 | -3,245,699.91 | 1650-00 |
| 16600 | Accum depr - office equipment, computers &amp; software | Asset | -428116 | -436642 | -445167 | -453693 | 0 | 453693 | 0 | -453693 | -453693 | 1660-00 |
| 17100 | Operating lease right-of-use assets | Asset | 1,318,204.40 | 1,301,783.85 | 1,285,363.30 | 1,268,942.75 | 0 | 0 | 1,268,942.75 | 0 | 1,268,942.75 | 1700-00 |
| 17700 | Investment in unconsolidated joint ventures | Asset | 486320 | 504560 | 496176 | 513078 | 0 | 0 | 513078 | 0 | 513078 | 1610-00 |
| 19900 | Interbranch | Asset | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Not in JobLedger. Balances each branch; nets to zero. |
| 19950 | Suspense - clear within 30 days | Asset | -2978.36 | -2978.36 | -4218.36 | -4218.36 | 0 | 0 | -4218.36 | 0 | -4218.36 | 1999-00 |
| 20100 | Accounts payable - trade | Liability | -5,186,402.91 | -5,432,793.21 | -5,680,193.27 | -5,454,961.32 | 0 | 5,454,961.32 | 0 | -5,454,961.32 | -5,454,961.32 | 2010-00 |
| 20150 | Outstanding checks - zero-balance accounts | Liability | -588204 | -702119 | -531940 | -648377 | 0 | 0 | -648377 | 0 | -648377 | 1020-00 |
| 20200 | Retainage payable - subcontractors | Liability | -948210 | -1,108,373.87 | -1,276,836.16 | -1,368,309.66 | 0 | 0 | -1,368,309.66 | 0 | -1,368,309.66 | 2020-00 |
| 20300 | Accrued accounts payable - uninvoiced | Liability | 0 | 0 | 0 | -164421 | 0 | 0 | -164421 | 0 | -164421 | 2010-00 |
| 20400 | Purchasing &amp; credit cards payable | Liability | 0 | -12400 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2050-00 |
| 21100 | Accrued wages | Liability | -318442 | -359642 | -340797 | -368113 | 0 | 0 | -368113 | 0 | -368113 | 2110-00 |
| 21200 | Payroll taxes &amp; withholdings payable | Liability | -109796 | -112946 | -116243 | -119317 | 0 | 0 | -119317 | 0 | -119317 | 2120-00, 2130-10/20 |
| 21300 | Union fringes payable | Liability | -484440 | -881085 | -924769 | -859409 | 0 | 0 | -859409 | 0 | -859409 | 2311-00, 2312-00, 2313-00, 2314-00 |
| 21400 | Retirement plan payable | Liability | -9120.5 | -9120.5 | -9120.5 | -9120.5 | 0 | 0 | -9120.5 | 0 | -9120.5 | 2140-00 |
| 21450 | Garnishments &amp; other deductions | Liability | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2150-00 |
| 21500 | Accrued paid time off | Liability | -204119 | -209329 | -214209 | -219734 | 0 | 0 | -219734 | 0 | -219734 | 2160-00 |
| 21600 | Accrued bonuses | Liability | -412000 | -448700 | -485400 | -522100 | 0 | 0 | -522100 | 0 | -522100 | 2170-00 |
| 21700 | Workers compensation payable | Liability | -58210.8 | -62775.4 | -67553.8 | -72015.1 | 0 | 0 | -72015.1 | 0 | -72015.1 | 2180-00 |
| 22100 | Sales &amp; use taxes payable | Liability | -22171.3 | -29378.3 | -36243.5 | -43833.5 | 0 | 0 | -43833.5 | 0 | -43833.5 | 2210-10/20 |
| 22200 | Property taxes payable | Liability | -48200 | -56834.1 | -64421.6 | -72233.5 | 0 | 0 | -72233.5 | 0 | -72233.5 | 2220-00 |
| 22300 | Other business taxes payable | Liability | -26318.4 | -34956.6 | -17544.2 | -26283.6 | 0 | 0 | -26283.6 | 0 | -26283.6 | 2230-00 |
| 23100 | Current portion of long-term debt | Liability | -295000 | -295000 | -295000 | -295000 | 0 | 0 | -295000 | 0 | -295000 | 2610-00 |
| 24100 | Due to affiliates - trade | Liability | -155092 | -230852 | -175105 | -200359 | 0 | 0 | -200359 | 0 | -200359 | 2900-00 |
| 24300 | Notes payable - affiliates | Liability | -3000000 | -3000000 | -3000000 | -2750000 | 0 | 0 | -2750000 | 0 | -2750000 | 2900-00 |
| 24500 | Contract liabilities - billings in excess of costs &amp; earnings | Liability | -3,507,642.09 | -3,018,659.72 | -2,360,881.89 | -1,972,096.32 | 0 | 0 | -1,972,096.32 | 0 | -1,972,096.32 | 1310-00 |
| 24550 | Contract liabilities - unearned service agreements | Liability | -1,062,418.25 | -1,078,823.15 | -1,076,403.22 | -1,067,609.66 | 0 | 0 | -1,067,609.66 | 0 | -1,067,609.66 | 2500-00 |
| 24600 | Provision for losses on contracts | Liability | -134256 | -107195 | -98445 | -67799.1 | 0 | 0 | -67799.1 | 0 | -67799.1 | 1310-00 |
| 24800 | Warranty reserve | Liability | -186500 | -198245 | -207576 | -220085 | 0 | 0 | -220085 | 0 | -220085 | 2400-00 |
| 25100 | Operating lease liabilities - current | Liability | -201640 | -185220 | -168799 | -152378 | 0 | 0 | -152378 | 0 | -152378 | 2630-00 |

… (81 more rows in the original file)

**Sheet: Modules &amp; 39990**

| Control accounts and Conversion clearing (39990) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| History loads the balance, the conversion entry takes it back out at the as-of date, the module puts it in again. |   |   |   |   |   |   |   |   |   |   |   |
| JobLedger | Natural | Account | Module | JobLedger balance | Not in the module (stays in GL) | History loaded to control account | Module report | Difference | GL file entry to 39990 | Module posting to 39990 | 39990 left |
| 1200-00 | 12000 | Accounts receivable - trade &amp; contract | AR | 12,045,301.57 | 0 | 12,045,301.57 | 12,045,301.57 | 0 | 12,045,301.57 | -12,045,301.57 | 0 |
| 2010-00 | 20100 | Accounts payable - trade | AP | -5,619,381.87 | -164421 | -5,454,961.32 | -5,454,961.32 | 0 | -5,454,961.32 | 5,454,961.32 | 0 |
| 1510-00 | 15100 | Land | FA | 640000 | 0 | 640000 | 640000 | 0 | 640000 | -640000 | 0 |
| 1520-00 | 15200 | Buildings | FA | 1985400 | 0 | 1985400 | 1985400 | 0 | 1985400 | -1985400 | 0 |
| 1530-00 | 15300 | Leasehold improvements | FA | 312751 | 0 | 312751 | 312751 | 0 | 312751 | -312751 | 0 |
| 1540-00 | 15400 | Construction &amp; shop equipment | FA | 2,911,334.95 | 0 | 2,911,334.95 | 2,911,334.95 | 0 | 2,911,334.95 | -2,911,334.95 | 0 |
| 1550-00 | 15500 | Vehicles | FA | 4972920 | 0 | 4972920 | 4972920 | 0 | 4972920 | -4972920 | 0 |
| 1560-00 | 15600 | Office equipment, computers &amp; software | FA | 611205 | 0 | 611205 | 611205 | 0 | 611205 | -611205 | 0 |
| 1620-00 | 16200 | Accum depr - buildings | FA | -1,037,791.11 | 0 | -1,037,791.11 | -1,037,791.11 | 0 | -1,037,791.11 | 1,037,791.11 | 0 |
| 1630-00 | 16300 | Accum depr - leasehold improvements | FA | -196019 | 0 | -196019 | -196019 | 0 | -196019 | 196019 | 0 |
| 1640-00 | 16400 | Accum depr - construction &amp; shop equipment | FA | -1,845,199.30 | 0 | -1,845,199.30 | -1,845,199.30 | 0 | -1,845,199.30 | 1,845,199.30 | 0 |
| 1650-00 | 16500 | Accum depr - vehicles | FA | -3,245,699.91 | 0 | -3,245,699.91 | -3,245,699.91 | 0 | -3,245,699.91 | 3,245,699.91 | 0 |
| 1660-00 | 16600 | Accum depr - office equipment, computers &amp; software | FA | -453693 | 0 | -453693 | -453693 | 0 | -453693 | 453693 | 0 |
| TOTAL |   |   |   | 11,081,128.36 | -164421 | 11,245,548.91 | 11,245,548.91 | 0 | 11,245,548.91 | -11,245,548.91 | 0 |
| The one item outside the module is GJ03-UNV: three receipts accrued at March close with no vendor invoice (Buckeye Hydronics 61,212.40; Habegger Equip 88,450.00; Skyworks Lift 14,758.15). It loads to 20300. |   |   |   |   |   |   |   |   |   |   |   |
| What Joseph should see in 39990 as he goes (debit positive) |   |   |   |   |   |   |   |   |   |   |   |
| Step |   | After |   | 39990 balance |   |   |   |   |   |   |   |
| 1 |   | GL file posted |   | 11,245,548.91 |   |   |   |   |   |   |   |
| 2 |   | Receivables released |   | -799753 |   |   |   |   |   |   |   |
| 3 |   | Payables released |   | 4,655,208.66 |   |   |   |   |   |   |   |
| 4 |   | Fixed assets released |   | 0 |   |   |   |   |   |   |   |
| Retainage (12200, 12600, 20200) and construction in progress (15700) are not control accounts and not in the modules' GL postings. They are not reversed. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Old vs new statements**

| What changes on the Bracken statements |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The same quarter twice: first in JobLedger account order, then in the group layout. Income is positive, cost negative. |   |   |   |   |   |   |
| INCOME STATEMENT, as JobLedger shows it |   |   |   |   |   |   |
|   | Jan-26 | Feb-26 | Mar-26 | Apr-26 | Year to date |   |
| Contract revenue: lump sum (4100) | 8,497,686.56 | 8756157 | 7,970,330.47 | 0 | 25,224,174.03 |   |
| Contract revenue: cost plus (4150) | 2,301,020.34 | 2,333,038.95 | 2,299,243.45 | 0 | 6,933,302.74 |   |
| Small works T&amp;M (4200) | 142064 | 146201 | 141887 | 0 | 430152 |   |
| Service revenue (4300) | 543545 | 554087 | 546042 | 0 | 1,643,674.42 |   |
| Revenue | 11,484,316.16 | 11,789,484.13 | 10,957,503.02 | 0 | 34,231,303.31 |   |
| Job and service cost (5100 to 5800) | -10,213,075.64 | -10,638,305.04 | -9,833,639.53 | 0 | -30,685,020.21 |   |
| Job margin | 1,271,240.52 | 1,151,179.09 | 1,123,863.49 | 0 | 3,546,283.10 |   |
| Overhead before recovery (6010 to 6800) | -2,900,488.91 | -2,938,384.55 | -2,885,719.44 | 0 | -8,724,592.90 |   |
| Overhead recovery (6990) | 1909193 | 1,990,048.87 | 1,856,719.68 | 0 | 5,755,961.55 | Goes to the three pools in cost of revenue. |
| Overhead net of recovery | -991296 | -948336 | -1,028,999.76 | 0 | -2,968,631.35 |   |
| Interest, gains, scrap, joint venture (7000s) | 2235.95 | 5450.24 | 16617.3 | 0 | 24303.5 |   |
| Ohio CAT (8010) | -8638.23 | -8905.95 | -8739.44 | 0 | -26283.6 | A gross receipts tax. Moves up into operating expense. |
| Net income | 273542 | 199388 | 102742 | 0 | 575672 |   |
| Job margin % | 0.1107 | 0.0976 | 0.1026 | 0 | 0.1036 |   |
| INCOME STATEMENT, in Trestle |   |   |   |   |   |   |
|   | Jan-26 | Feb-26 | Mar-26 | Apr-26 | Year to date |   |
| Contract revenue: fixed price (40100) | 6,498,690.40 | 6,265,701.47 | 5,922,676.91 | 0 | 18,687,068.78 |   |
| Contract revenue: cost plus (40200) | 2,301,020.34 | 2,333,038.95 | 2,299,243.45 | 0 | 6,933,302.74 |   |
| Time and material, including service calls (40300) | 510921 | 523852 | 511486 | 0 | 1,546,259.41 |   |
| Service agreement revenue (40400, new) | 174688 | 176436 | 176443 | 0 | 527567 |   |
| Contract revenue: group companies (40900) | 1,998,996.16 | 2,490,455.53 | 2,047,653.56 | 0 | 6,537,105.25 | Five jobs for LCG Inc., Queensgate and Norwood. |
| Revenue | 11,484,316.16 | 11,789,484.13 | 10,957,503.02 | 0 | 34,231,303.31 |   |
| Direct job and service cost (50xxx) | -10,213,075.64 | -10,638,305.04 | -9,833,639.53 | 0 | -30,685,020.21 |   |
| Margin before pools | 1,271,240.52 | 1,151,179.09 | 1,123,863.49 | 0 | 3,546,283.10 |   |
| Labor burden pool (581xx) | -75065 | -78932.3 | -57972.4 | 0 | -211970 | Pools: positive = charged jobs more than cost; negative = less. |
| Fleet and equipment pool (582xx) | 47840.9 | 44654.2 | 41736.4 | 0 | 134231 |   |
| Fabrication shop pool (583xx) | 73846 | 86955.8 | 69670.6 | 0 | 230472 |   |
| Gross profit | 1,317,862.40 | 1,203,856.79 | 1,177,298.05 | 0 | 3,699,017.24 |   |
| Operating expense, departments 199 to 280 | -1,037,917.79 | -972913 | -1,026,084.32 | 0 | -3,036,915.49 |   |
| LCG integration costs (department 980) | 0 | -28100 | -56350 | 0 | -84450 | Hartwell invoices, formerly in 6580-02. |
| Ohio CAT (64800, department 199) | -8638.23 | -8905.95 | -8739.44 | 0 | -26283.6 |   |
| Operating expense | -1,046,556.02 | -1,009,919.33 | -1,091,173.76 | 0 | -3,147,649.11 |   |
| Operating income | 271306 | 193937 | 86124.3 | 0 | 551368 |   |
| Interest, gains, scrap | -16004 | -16165.3 | -284.93 | 0 | -32454.2 |   |
| Equity in joint venture earnings (70450, new) | 18240 | 21615.5 | 16902.2 | 0 | 56757.8 | Formerly 7150. |
| Net income | 273542 | 199388 | 102742 | 0 | 575672 |   |
| Gross profit % | 0.1148 | 0.1021 | 0.1074 | 0 | 0.1081 |   |
| Net income difference | 0 | 0 | 0 | 0 | 0 |   |
| BALANCE SHEET: the lines that change (credit negative) |   |   |   |   |   |   |
|   | 12/31/25 |   | As-of balance |   |   |   |
| Cash |   |   |   |   |   |   |
| JobLedger: cash (1010 to 1050) | 7,107,871.10 |   | 5,666,237.08 |   |   |   |
| 10200 to 10400 Cash | 65768.8 |   | 104305 |   |   |   |
| 10500 Restricted cash (Dayton escrow) | 212000 |   | 212000 |   |   |   |
| 14200 Due from LCG Inc.: cash pool | 7,418,306.52 |   | 5,998,309.02 |   |   |   |
| 20150 Outstanding checks | -588204 |   | -648377 |   |   |   |
| Difference | 0 |   | 0 |   |   |   |
| Over/under billings |   |   |   |   |   |   |
| JobLedger: 1310 net | -1,633,613.24 |   | -327180 |   |   |   |
| 12500 Contract assets (under-billed) | 2,008,284.37 |   | 1,712,715.37 |   |   |   |
| 24500 Contract liabilities (over-billed) | -3,507,642.09 |   | -1,972,096.32 |   |   |   |
| 24600 Provision for contract losses | -134256 |   | -67799.1 |   |   |   |
| Difference | 0 |   | 0 |   |   |   |
| Retainage receivable |   |   |   |   |   |   |
| JobLedger: 1250 | 6889347 |   | 8480403 |   |   |   |
| 12200 Retainage receivable: release milestone met | 539000 |   | 1847360 |   |   |   |

… (16 more rows in the original file)

**Sheet: Overhead view**

| Cost pools, overhead net of recovery, and branch margin |   |   |   |   |   |
|---|---|---|---|---|---|
| Shows that the Bracken management number and the branch margins survive the move unchanged. |   |   |   |   |   |
| 1. The three pools (cost positive) |   |   |   |   |   |
|   | Jan-26 | Feb-26 | Mar-26 | Apr-26 | Year to date |
| Labor burden: cost incurred | 1,242,744.73 | 1,306,768.97 | 1,197,592.35 | 0 | 3,747,106.05 |
| Labor burden: charged to jobs | -1,167,679.70 | -1,227,836.66 | -1,139,619.94 | 0 | -3,535,136.30 |
| Labor burden: left in pool | 75065 | 78932.3 | 57972.4 | 0 | 211970 |
| Fleet and equipment: cost incurred | 224216 | 231936 | 224820 | 0 | 680972 |
| Fleet and equipment: charged to jobs | -272057 | -276590 | -266556 | 0 | -815203 |
| Fleet and equipment: left in pool | -47840.9 | -44654.2 | -41736.4 | 0 | -134231 |
| Fabrication shop: cost incurred | 395610 | 398666 | 380873 | 0 | 1,175,149.45 |
| Fabrication shop: charged to jobs | -469456 | -485622 | -450544 | 0 | -1,405,621.87 |
| Fabrication shop: left in pool | -73846 | -86955.8 | -69670.6 | 0 | -230472 |
| All three pools | -46621.9 | -52677.7 | -53434.6 | 0 | -152734 |
| Year-to-date cost of revenue (50xxx plus pools) |   |   |   |   | 30,532,286.07 |
| Policy 4.4 limit: 1.5% of cost of revenue |   |   |   |   | 457984 |
| Largest single pool balance, as % of cost of revenue |   |   |   |   | 0.0075 |
| Spread any pool back to jobs? |   |   |   |   | No |
| Actual field burden as % of direct labor (charged at 42%) |   |   |   |   | 0.4452 |
| 2. Overhead net of recovery, rebuilt from Trestle |   |   |   |   |   |
|   | Jan-26 | Feb-26 | Mar-26 | Apr-26 | Year to date |
| Pools: 58100 to 58390 | -46621.9 | -52677.7 | -53434.6 | 0 | -152734 |
| Operating expense: 60100 to 64950 | 1,046,556.02 | 1,009,919.33 | 1,091,173.76 | 0 | 3,147,649.11 |
| Less 64800 in department 199 (Ohio CAT) | -8638.23 | -8905.95 | -8739.44 | 0 | -26283.6 |
| Overhead net of recovery, from Trestle | 991296 | 948336 | 1,028,999.76 | 0 | 2,968,631.35 |
| JobLedger: all 6000 accounts, including 6990 | 991296 | 948336 | 1,028,999.76 | 0 | 2,968,631.35 |
| Difference | 0 | 0 | 0 | 0 | 0 |
| Set up as a report row set private to Company 040. It includes the LCG integration costs, as the JobLedger number does today. |   |   |   |   |   |
| 3. Branch margin: revenue less job cost at standard rates |   |   |   |   |   |
|   | Florence 410 | Dayton 420 | Lexington 430 |   | Total |
| JobLedger: 4000s less 5000s, year to date | 1,732,049.78 | 1,111,249.24 | 702984 |   | 3,546,283.10 |
| Trestle: 4xxxx less 50xxx by branch, year to date | 1,732,049.78 | 1,111,249.24 | 702984 |   | 3,546,283.10 |
| Difference | 0 | 0 | 0 |   | 0 |
| Pool balances post at branch 400, so they do not touch a branch margin. |   |   |   |   |   |

**Sheet: Contracts**

| Over/under billings and retainage split by job |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1310 splits to 12500 / 24500 / 24600 and 1250 to 12200 / 12600, job by job at each month-end. Yellow cells come from the WIP schedule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Month-end total |   |   |   |   | 12/31/25 | 01/31/26 | 02/28/26 | 03/31/26 | 04/30/26 |   |   |   |   |
|   |   | 12500 Contract assets: costs and earnings over billings |   |   |   |   | 2,008,284.37 | 1,710,008.90 | 1,636,427.02 | 1,712,715.37 | 0 |   |   |   |   |
|   |   | 24500 Contract liabilities: billings over costs and earnings |   |   |   |   | -3,507,642.09 | -3,018,659.72 | -2,360,881.89 | -1,972,096.32 | 0 |   |   |   |   |
|   |   | 24600 Provision for losses on contracts |   |   |   |   | -134256 | -107195 | -98445 | -67799.1 | 0 |   |   |   |   |
|   |   | Net, agrees to JobLedger 1310 |   |   |   |   | -1,633,613.24 | -1,415,845.95 | -822900 | -327180 | 0 |   |   |   |   |
|   |   | JobLedger 1310 balance |   |   |   |   | -1,633,613.24 | -1,415,845.95 | -822900 | -327180 | 0 |   |   |   |   |
|   |   | 12200 Retainage receivable |   |   |   |   | 539000 | 513500 | 1936000 | 1847360 | 0 |   |   |   |   |
|   |   | 12600 Contract assets: retainage |   |   |   |   | 6350347 | 6816398 | 6156652 | 6633043 | 0 |   |   |   |   |
|   |   | Total, agrees to JobLedger 1250 |   |   |   |   | 6889347 | 7329898 | 8092652 | 8480403 | 0 |   |   |   |   |
|   |   | JobLedger 1250 balance |   |   |   |   | 6889347 | 7329898 | 8092652 | 8480403 | 0 |   |   |   |   |
|   |   | Difference |   |   |   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
|   |   | Overlap: over-billing and conditional retainage on one job |   |   |   |   | 2,846,604.90 | 2,577,561.83 | 1,961,550.04 | 1,792,968.37 | 0 |   |   |   |   |
|   |   | Retainage is a receivable (12200) once the release milestone is met and only the 30, 45 or 60 days remain. Until then it is a contract asset (12600). |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | The overlap line matters only for published GAAP statements, where each contract is shown net. The ledger keeps both sides. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Month-end | Job | Job name | Customer | Br | Type | Contract price | Est. cost at completion | Cost to date | % compl | Earned revenue | Billed to date | Earned less billed | Accrued loss | Net in 1310 |
| 0 | 2025-12-31 | 24-1107 | Boone Co. Judicial Annex - HVAC | Hollister Reade Builders | 10 | FP | 6840000 | 6072097 | 5,891,072.29 | 0.9702 | 6,636,082.14 | 6771600 | -135518 | 0 | -135518 |
| 0 | 2025-12-31 | 24-1112 | Turfway Distribution Ctr Bldg C | Sable Point Development | 10 | FP | 3215000 | 2925002 | 2925002 | 1 | 3215000 | 3215000 | 0 | 0 | 0 |
| 0 | 2025-12-31 | 24-1119 | Union Commons Middle School | Dravecky Construction | 10 | FP | 8920000 | 8025065 | 6,507,198.51 | 0.8109 | 7,232,864.87 | 7492800 | -259935 | 0 | -259935 |
| 0 | 2025-12-31 | 24-2061 | Wright Field Lab Reno Ph 2 | Aldous Federal Contractors | 20 | CP | 5460000 | 5088397 | 3,754,168.43 | 0.7378 | 4,028,333.41 | 3767400 | 260933 | 0 | 260933 |
| 0 | 2025-12-31 | 24-2064 | Kettering Surgery Ctr Addition | Corbin-Maye Construction | 20 | FP | 7385000 | 6472285 | 5,696,277.75 | 0.8801 | 6499561 | 6794200 | -294639 | 0 | -294639 |
| 0 | 2025-12-31 | 24-2070 | Beavercreek Parkside Apts | Tannehill Residential | 20 | FP | 2960000 | 2768955 | 2,549,787.41 | 0.9208 | 2,725,710.87 | 2752800 | -27089.1 | 0 | -27089.1 |
| 0 | 2025-12-31 | 24-3033 | Hamburg Pavilion Bldg 4 | Renshaw &amp; Pell GC | 30 | FP | 2175000 | 1996423 | 1996423 | 1 | 2175000 | 2175000 | 0 | 0 | 0 |
| 0 | 2025-12-31 | 24-3038 | Scott Co. Detention Center | Dravecky Construction | 30 | FP | 9640000 | 8739407 | 6,050,778.99 | 0.6924 | 6,674,309.76 | 7133600 | -459290 | 0 | -459290 |
| 0 | 2025-12-31 | 25-1003 | Riverbend Commons Tower A | Losantiville Constructors Grp | 10 | FP | 12480000 | 11177456 | 5,828,000.11 | 0.5214 | 6,507,155.24 | 6988800 | -481645 | 0 | -481645 |
| 0 | 2025-12-31 | 25-1006 | Hebron Cold Storage Expansion | Sable Point Development | 10 | FP | 5120000 | 4531591 | 2,868,039.68 | 0.6329 | 3,240,443.18 | 3020800 | 219643 | 0 | 219643 |
| 0 | 2025-12-31 | 25-1009 | Airport Cargo Apron Bldg 7 Mech | Ossian Aviation Constructors | 10 | FP | 4375000 | 4006362 | 1,875,111.58 | 0.468 | 2,047,646.51 | 2318800 | -271153 | 0 | -271153 |
| 0 | 2025-12-31 | 25-1011 | Florence Aquatic Center | City of Florence | 10 | FP | 1890000 | 2015303 | 1,163,204.37 | 0.5772 | 1,090,881.25 | 1152900 | -62018.8 | -52979.9 | -114999 |
| 0 | 2025-12-31 | 25-1014 | Burlington Pike Medical Office | Corbin-Maye Construction | 10 | FP | 2640000 | 2302396 | 1,629,039.45 | 0.7075 | 1,867,908.10 | 1795200 | 72708.1 | 0 | 72708.1 |
| 0 | 2025-12-31 | 25-1018 | Erlanger Data Hall 2 - CHW plant | Brightwater Data Partners | 10 | CP | 10950000 | 10104415 | 3,361,305.43 | 0.3327 | 3,642,595.29 | 3285000 | 357595 | 0 | 357595 |
| 0 | 2025-12-31 | 25-1022 | Triple Crown Elementary Reroof/RTU | Boone Co. Schools | 10 | FP | 985000 | 865893 | 821117 | 0.9483 | 934065 | 935800 | -1735.43 | 0 | -1735.43 |
| 0 | 2025-12-31 | 25-1025 | Mineola Pike Hotel | Tannehill Residential | 10 | FP | 3340000 | 3095668 | 872659 | 0.2819 | 941536 | 1102200 | -160664 | 0 | -160664 |
| 0 | 2025-12-31 | 25-1027 | Queen City Casino Back-of-House | Queensgate Interiors Co | 10 | FP | 1765000 | 1607961 | 708398 | 0.4406 | 777582 | 706000 | 71582.3 | 0 | 71582.3 |
| 0 | 2025-12-31 | 25-1030 | Walton Towne Ctr Shell | Renshaw &amp; Pell GC | 10 | FP | 1420000 | 1280680 | 246567 | 0.1925 | 273390 | 383400 | -110010 | 0 | -110010 |
| 0 | 2025-12-31 | 25-2004 | Miami Valley Pumping Station 3 | Norwood Civil &amp; Utilities | 20 | FP | 6290000 | 5744256 | 2,361,156.57 | 0.411 | 2,585,482.75 | 2390200 | 195283 | 0 | 195283 |
| 0 | 2025-12-31 | 25-2007 | Dayton Arena Concourse Mechanical | Aldous Federal Contractors | 20 | FP | 3875000 | 3498296 | 2,310,970.26 | 0.6606 | 2,559,820.48 | 2673800 | -113980 | 0 | -113980 |
| 0 | 2025-12-31 | 25-2010 | Centerville High School Addn | Dravecky Construction | 20 | FP | 7110000 | 6355423 | 2,336,471.69 | 0.3676 | 2,613,880.10 | 3057300 | -443420 | 0 | -443420 |
| 0 | 2025-12-31 | 25-2013 | Moraine Assembly Paint Line Exh | Tessier Automotive Systems | 20 | FP | 4930000 | 5111152 | 2,817,982.96 | 0.5513 | 2,718,106.60 | 2415700 | 302407 | -81275.6 | 221131 |
| 0 | 2025-12-31 | 25-2016 | Huber Heights Library | City of Huber Heights | 20 | FP | 1560000 | 1377416 | 1,085,168.07 | 0.7878 | 1,229,013.01 | 1263600 | -34587 | 0 | -34587 |
| 0 | 2025-12-31 | 25-2019 | Springboro Senior Living | Tannehill Residential | 20 | FP | 4480000 | 4139194 | 1,001,166.50 | 0.2419 | 1,083,598.86 | 1299200 | -215601 | 0 | -215601 |
| 0 | 2025-12-31 | 25-2022 | Miamisburg Med Plaza Chillers | Plaza M Owners LLC | 20 | CP | 2850000 | 2618092 | 909452 | 0.3474 | 990010 | 798000 | 192010 | 0 | 192010 |
| 0 | 2025-12-31 | 25-2025 | Riverbend Parking &amp; Plant Bldg | Losantiville Constructors Grp | 20 | FP | 3720000 | 3368960 | 732786 | 0.2175 | 809141 | 1004400 | -195259 | 0 | -195259 |
| 0 | 2025-12-31 | 25-3002 | Lexington Transit Garage | Limestone Garage Builders | 30 | FP | 5685000 | 5086090 | 2,508,437.14 | 0.4932 | 2,803,816.91 | 2956200 | -152383 | 0 | -152383 |
| 0 | 2025-12-31 | 25-3005 | Georgetown Plant Utility Rack | Tessier Automotive Systems | 30 | CP | 6750000 | 6247259 | 3,646,291.57 | 0.5837 | 3,939,722.70 | 3645000 | 294723 | 0 | 294723 |
| 0 | 2025-12-31 | 25-3008 | Nicholasville Rd Clinic | Corbin-Maye Construction | 30 | FP | 1985000 | 1740090 | 1,076,402.85 | 0.6186 | 1,227,901.81 | 1270400 | -42498.2 | 0 | -42498.2 |
| 0 | 2025-12-31 | 25-3011 | Paris Pike Barn Dormitories | Renshaw &amp; Pell GC | 30 | FP | 2390000 | 2122528 | 694750 | 0.3273 | 782300 | 740900 | 41399.6 | 0 | 41399.6 |
| 0 | 2025-12-31 | 25-3014 | Winchester Water Plant HVAC | Norwood Civil &amp; Utilities | 30 | FP | 1280000 | 1177686 | 475660 | 0.4039 | 516983 | 563200 | -46216.6 | 0 | -46216.6 |
| 1 | 2026-01-31 | 24-1107 | Boone Co. Judicial Annex - HVAC | Hollister Reade Builders | 10 | FP | 6840000 | 6072097 | 6072097 | 1 | 6840000 | 6840000 | 0 | 0 | 0 |
| 1 | 2026-01-31 | 24-1112 | Turfway Distribution Ctr Bldg C | Sable Point Development | 10 | FP | 3215000 | 2925002 | 2925002 | 1 | 3215000 | 3215000 | 0 | 0 | 0 |
| 1 | 2026-01-31 | 24-1119 | Union Commons Middle School | Dravecky Construction | 10 | FP | 8920000 | 8025065 | 7,013,282.34 | 0.8739 | 7,795,385.89 | 7938800 | -143414 | 0 | -143414 |
| 1 | 2026-01-31 | 24-2061 | Wright Field Lab Reno Ph 2 | Aldous Federal Contractors | 20 | CP | 5460000 | 5088397 | 4,068,415.67 | 0.7995 | 4,365,529.96 | 4149600 | 215930 | 0 | 215930 |
| 1 | 2026-01-31 | 24-2064 | Kettering Surgery Ctr Addition | Corbin-Maye Construction | 20 | FP | 7385000 | 6472285 | 6,062,038.09 | 0.9366 | 6,916,900.49 | 7089600 | -172700 | 0 | -172700 |
| 1 | 2026-01-31 | 24-2070 | Beavercreek Parkside Apts | Tannehill Residential | 20 | FP | 2960000 | 2768955 | 2768955 | 1 | 2960000 | 2960000 | 0 | 0 | 0 |
| 1 | 2026-01-31 | 24-3033 | Hamburg Pavilion Bldg 4 | Renshaw &amp; Pell GC | 30 | FP | 2175000 | 1996423 | 1996423 | 1 | 2175000 | 2175000 | 0 | 0 | 0 |
| 1 | 2026-01-31 | 24-3038 | Scott Co. Detention Center | Dravecky Construction | 30 | FP | 9640000 | 8739407 | 6,522,829.91 | 0.7464 | 7,195,005.37 | 7712000 | -516995 | 0 | -516995 |
| 1 | 2026-01-31 | 25-1003 | Riverbend Commons Tower A | Losantiville Constructors Grp | 10 | FP | 12480000 | 11177456 | 6,561,747.07 | 0.5871 | 7,326,408.03 | 7737600 | -411192 | 0 | -411192 |
| 1 | 2026-01-31 | 25-1006 | Hebron Cold Storage Expansion | Sable Point Development | 10 | FP | 5120000 | 4531591 | 3,221,775.25 | 0.711 | 3,640,109.90 | 3532800 | 107310 | 0 | 107310 |
| 1 | 2026-01-31 | 25-1009 | Airport Cargo Apron Bldg 7 Mech | Ossian Aviation Constructors | 10 | FP | 4375000 | 4006362 | 2,211,308.67 | 0.5519 | 2,414,778.15 | 2625000 | -210222 | 0 | -210222 |
| 1 | 2026-01-31 | 25-1011 | Florence Aquatic Center | City of Florence | 10 | FP | 1890000 | 2015303 | 1,347,704.41 | 0.6687 | 1,263,909.86 | 1323000 | -59090.1 | -41508.4 | -100599 |

… (138 more rows and more columns in the original file)

**Sheet: Group companies**

| Balances and activity with other group companies |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Everything Company 040 has with 010, 020, 030 and 060, so it can be eliminated. |   |   |   |   |   |   |   |
| 1. JobLedger 2900 split (credit negative) |   |   |   |   |   |   |   |
|   | 12/31/25 | Jan-26 | Feb-26 | Mar-26 | Apr-26 | Balance | Other company's ledger |
| 24100 / 010 Management fee and note interest owed to LCG Inc. | -96877.5 | 18752.5 | 0 | 0 | 0 | -78125 | 78125 |
| 24300 / 010 Note payable to LCG Inc., 5.25% | -3000000 | 0 | 0 | 250000 | 0 | -2750000 | 2750000 |
| 24100 / 060 Equipment rental owed to Mill Creek | -58214.3 | -94512.6 | 55747.2 | -25254.1 | 0 | -122234 | 122234 |
| Total | -3,155,091.83 | -75760.1 | 55747.2 | 224746 | 0 | -2,950,358.71 | 2,950,358.71 |
| JobLedger 2900 | -3,155,091.83 | -75760.1 | 55747.2 | 224746 | 0 | -2,950,358.71 |   |
| Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Yellow cells: opening and closing balances from 09\_LCG\_Bank\_Register\_and\_Intercompany\_2026-03-31. |   |   |   |   |   |   |   |
| 2. Revenue from group companies (40900), shown positive |   |   |   |   |   |   |   |
|   |   | Jan-26 | Feb-26 | Mar-26 | Apr-26 | Year to date | Jobs |
| 40900 / 010 LCG Inc. |   | 1,158,528.31 | 1,566,364.28 | 1,156,228.53 | 0 | 3,881,121.12 | 25-1003 Riverbend Commons Tower A, 25-2025 Riverbend Parking &amp; Plant Bldg |
| 40900 / 020 Queensgate |   | 246222 | 227926 | 226332 | 0 | 700480 | 25-1027 Queen City Casino Back-of-House |
| 40900 / 030 Norwood |   | 594246 | 696165 | 665093 | 0 | 1,955,504.14 | 25-2004 Miami Valley Pumping Station 3, 25-3014 Winchester Water Plant HVAC |
| Total |   | 1,998,996.16 | 2,490,455.53 | 2,047,653.56 | 0 | 6,537,105.25 |   |
| 3. Charges from group companies, shown positive |   |   |   |   |   |   |   |
|   |   | Jan-26 | Feb-26 | Mar-26 | Apr-26 | Year to date |   |
| 50520 / 060 Equipment rental from Mill Creek |   | 152727 | 96979.6 | 122234 | 0 | 371940 |   |
| 64900 / 010 LCG management fee |   | 65000 | 65000 | 65000 | 0 | 195000 |   |
| 70200 / 010 Interest on the LCG note |   | 13125 | 13125 | 13125 | 0 | 39375 |   |
| 4. Cash pool (14200 / 010) |   |   |   |   |   |   |   |
|   | 12/31/25 | Jan-26 | Feb-26 | Mar-26 | Apr-26 | Balance |   |
| BVM position in account 4471, formerly JobLedger 1015 | 7,418,306.52 | -46695 | -1,083,960.34 | -289342 | 0 | 5,998,309.02 | LCG Inc. must carry the same amount in 24200, affiliate 040, or group cash is counted twice. It is not on Treasury's intercompany sheet. |
| 5. Contract balances on group jobs at the as-of date |   |   |   |   |   |   |   |
|   | 010 | 020 | 030 |   |   | Total |   |
| 12500 Contract assets | 223246 | 30762.3 | 143671 |   |   | 397679 |   |
| 24500 Contract liabilities | -79028.7 | 0 | -29500.2 |   |   | -108529 |   |
| 12600 Contract assets: retainage | 1105320 | 144730 | 494380 |   |   | 1744430 |   |
| 12200 Retainage receivable | 0 | 0 | 0 |   |   | 0 |   |
| 6. Receivables from group companies (12000): loaded without an affiliate code |   |   |   |   |   |   |   |
|   | 010 | 020 | 030 |   |   | Total |   |
| Billed, January to the as-of date | 2754000 | 667170 | 1791360 |   |   | 5212530 |   |
| Collected, January to the as-of date | -1,744,340.54 | -440638 | -2,120,405.80 |   |   | -4,305,384.24 |   |
| Net change | 1,009,659.46 | 226532 | -329046 |   |   | 907146 |   |
| The 12/31/25 receivable by customer is not in the files, so a true affiliate balance cannot be built for December to February. Norwood's net change is negative, which proves there was an opening balance. At the as-of date the AR module posts each customer's balance, so the affiliate split comes … |   |   |   |   |   |   |   |

**Sheet: Reverse crosswalk**

| Reverse crosswalk: Trestle code back to JobLedger |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same rows as the Crosswalk, sorted by Trestle code. Use it to answer "what is in this account?" |   |   |   |   |   |   |
| Trestle code | Natural description | JobLedger | JobLedger description | Balance 12/31/25 | Balance at as-of date | Split key |
| 040-400-10200-000-00-000 | Cash - depository accounts | 1010-00 | Cash - Depository x3320 | 64118.8 | 102655 |   |
| 040-400-10300-000-00-000 | Cash - payroll accounts | 1030-00 | Cash - Payroll x3346 | 0 | 0 |   |
| 040-400-10400-000-00-000 | Petty cash | 1040-10 | Petty cash - Florence | 500 | 500 |   |
| 040-400-10400-000-00-000 | Petty cash | 1040-20 | Petty cash - Dayton | 750 | 750 |   |
| 040-400-10400-000-00-000 | Petty cash | 1040-30 | Petty cash - Lexington | 400 | 400 |   |
| 040-400-10500-000-00-000 | Restricted cash | 1050-00 | Cash - escrow (Dayton bldg) | 212000 | 212000 |   |
| 040-400-12000-000-00-000 | Accounts receivable - trade &amp; contract | 1200-00 | Accounts receivable | 11,864,220.37 | 12,045,301.57 |   |
| 040-400-12200-000-00-000 | Retainage receivable | 1250-00 | Retainage receivable | 539000 | 1847360 | 1250-00\|12200-000 |
| 040-400-12200-000-00-010 | Retainage receivable | 1250-00 | Retainage receivable | 0 | 0 | 1250-00\|12200-010 |
| 040-400-12200-000-00-020 | Retainage receivable | 1250-00 | Retainage receivable | 0 | 0 | 1250-00\|12200-020 |
| 040-400-12200-000-00-030 | Retainage receivable | 1250-00 | Retainage receivable | 0 | 0 | 1250-00\|12200-030 |
| 040-400-12500-000-00-000 | Contract assets - costs &amp; earnings in excess of billings | 1310-00 | Over/under billings - net | 1,741,419.34 | 1,315,036.08 | 1310-00\|12500-000 |
| 040-400-12500-000-00-010 | Contract assets - costs &amp; earnings in excess of billings | 1310-00 | Over/under billings - net | 0 | 223246 | 1310-00\|12500-010 |
| 040-400-12500-000-00-020 | Contract assets - costs &amp; earnings in excess of billings | 1310-00 | Over/under billings - net | 71582.3 | 30762.3 | 1310-00\|12500-020 |
| 040-400-12500-000-00-030 | Contract assets - costs &amp; earnings in excess of billings | 1310-00 | Over/under billings - net | 195283 | 143671 | 1310-00\|12500-030 |
| 040-400-12600-000-00-000 | Contract assets - retainage | 1250-00 | Retainage receivable | 5185087 | 4888613 | 1250-00\|12600-000 |
| 040-400-12600-000-00-010 | Contract assets - retainage | 1250-00 | Retainage receivable | 799320 | 1105320 | 1250-00\|12600-010 |
| 040-400-12600-000-00-020 | Contract assets - retainage | 1250-00 | Retainage receivable | 70600 | 144730 | 1250-00\|12600-020 |
| 040-400-12600-000-00-030 | Contract assets - retainage | 1250-00 | Retainage receivable | 295340 | 494380 | 1250-00\|12600-030 |
| 040-400-12800-000-00-000 | Receivables - employees &amp; other | 1295-00 | Employee advances | 3250 | 4750 |   |
| 040-400-12900-000-00-000 | Allowance for credit losses | 1290-00 | Allowance for bad debts | -96500 | -114619 |   |
| 040-400-13000-000-00-000 | Inventory - parts, truck stock &amp; refrigerant | 1410-10 | Parts inventory - Florence whse | 148220 | 164567 |   |
| 040-400-13000-000-00-000 | Inventory - parts, truck stock &amp; refrigerant | 1410-20 | Parts inventory - Dayton whse | 97615.2 | 119590 |   |
| 040-400-13000-000-00-000 | Inventory - parts, truck stock &amp; refrigerant | 1410-30 | Parts inventory - Lexington whse | 71804.7 | 91856 |   |
| 040-400-13000-000-00-000 | Inventory - parts, truck stock &amp; refrigerant | 1420-00 | Truck stock | 126540 | 143118 |   |
| 040-400-13000-000-00-000 | Inventory - parts, truck stock &amp; refrigerant | 1430-00 | Refrigerant | 41876.2 | 51794.1 |   |
| 040-400-13000-000-00-000 | Inventory - parts, truck stock &amp; refrigerant | 1490-00 | Inventory reserve | -35000 | -38500 |   |
| 040-400-13100-000-00-000 | Prepaid insurance | 1800-00 | Prepaid insurance | 96320 | 186720 |   |
| 040-400-13200-000-00-000 | Prepaid software &amp; subscriptions | 1810-00 | Prepaid software | 48211 | 147811 |   |
| 040-400-13300-000-00-000 | Prepaid expenses - other | 1820-00 | Prepaid - other | 0 | 10333.3 |   |
| 040-400-13400-000-00-000 | Deposits | 1850-00 | Deposits | 38900 | 38900 |   |
| 040-400-14200-000-00-010 | Due from affiliates - cash pool | 1015-00 | Cash - Sweep x4471 | 7,418,306.52 | 5,998,309.02 |   |
| 040-400-15100-000-00-000 | Land | 1510-00 | Land | 640000 | 640000 |   |
| 040-400-15200-000-00-000 | Buildings | 1520-00 | Building | 1985400 | 1985400 |   |
| 040-400-15300-000-00-000 | Leasehold improvements | 1530-00 | Leasehold improvements | 312751 | 312751 |   |
| 040-400-15400-000-00-000 | Construction &amp; shop equipment | 1540-00 | Shop &amp; field equipment | 2,864,119.35 | 2,911,334.95 |   |
| 040-400-15500-000-00-000 | Vehicles | 1550-00 | Vehicles | 4918660 | 4972920 |   |
| 040-400-15600-000-00-000 | Office equipment, computers &amp; software | 1560-00 | Office equip, computers &amp; software | 611205 | 611205 |   |
| 040-400-15700-000-00-000 | Construction in progress | 1570-00 | Construction in progress | 0 | 29250 |   |
| 040-400-16200-000-00-000 | Accum depr - buildings | 1620-00 | A/D - building | -1,012,440.60 | -1,037,791.11 |   |
| 040-400-16300-000-00-000 | Accum depr - leasehold improvements | 1630-00 | A/D - leasehold improvements | -188200 | -196019 |   |
| 040-400-16400-000-00-000 | Accum depr - construction &amp; shop equipment | 1640-00 | A/D - shop &amp; field equipment | -1,779,318.04 | -1,845,199.30 |   |
| 040-400-16500-000-00-000 | Accum depr - vehicles | 1650-00 | A/D - vehicles | -3,120,447.90 | -3,245,699.91 |   |
| 040-400-16600-000-00-000 | Accum depr - office equipment, computers &amp; software | 1660-00 | A/D - office, computers &amp; software | -428116 | -453693 |   |
| 040-400-17100-000-00-000 | Operating lease right-of-use assets | 1700-00 | ROU asset - leases | 1,318,204.40 | 1,268,942.75 |   |
| 040-400-17700-000-00-000 | Investment in unconsolidated joint ventures | 1610-00 | Investment - Covington Riverfront JV | 486320 | 513078 |   |
| 040-400-19950-000-00-000 | Suspense - clear within 30 days | 1999-00 | Suspense | -2978.36 | -4218.36 |   |
| 040-400-20100-000-00-000 | Accounts payable - trade | 2010-00 | Accounts payable | -5,186,402.91 | -5,454,961.32 | 2010-00\|AP |
| 040-400-20150-000-00-000 | Outstanding checks - zero-balance accounts | 1020-00 | Cash - AP checks x3338 | -588204 | -648377 |   |
| 040-400-20200-000-00-000 | Retainage payable - subcontractors | 2020-00 | Retainage payable - subs | -948210 | -1,368,309.66 |   |
| 040-400-20300-000-00-000 | Accrued accounts payable - uninvoiced | 2010-00 | Accounts payable | 0 | -164421 | 2010-00\|UNV |
| 040-400-20400-000-00-000 | Purchasing &amp; credit cards payable | 2050-00 | Credit cards payable | 0 | 0 |   |
| 040-400-21100-000-00-000 | Accrued wages | 2110-00 | Accrued payroll | -318442 | -368113 |   |
| 040-400-21200-000-00-000 | Payroll taxes &amp; withholdings payable | 2120-00 | Federal w/h &amp; FICA | -84210.2 | -84210.2 |   |
| 040-400-21200-000-00-000 | Payroll taxes &amp; withholdings payable | 2130-10 | State/city w/h - OH | -11208.3 | -16444.7 |   |
| 040-400-21200-000-00-000 | Payroll taxes &amp; withholdings payable | 2130-20 | State/occupational w/h - KY | -14377.9 | -18662.2 |   |
| 040-400-21300-000-00-000 | Union fringes payable | 2311-00 | Fringes payable - Pipefitters | -181220 | -156513 |   |

… (254 more rows in the original file)

… (6 more sheets in the original file: Load lines, Split rules, Control, In TB, In GL, In Chart)

## BVM\_040\_GL\_Conversion\_Write-up.docx

[Open the file](output/BVM_040_GL_Conversion_Write-up.docx) · Word document, 46 KB

*Company 040. Mock 2, data as of March 31, 2026. For Bruce Sandoval, Victoria Reyes and Joseph Alvarado. April 28, 2026.*

#### 1. Where we stand

The load file is ready for Wednesday's mock. It carries every JobLedger account: opening balances at December 31, then each month's activity through March. Every account agrees to Bracken's trial balance, in every month, to the cent. Net income for the quarter is \$575,672 in both systems.

Two things must happen before Joseph runs it:

- **Five new accounts go on the chart.** The setup sheet is in the workbook. Without them the file rejects.

- **Three customer records get company codes** (LCG Inc. 010, Queensgate 020, Norwood 030), so receivables from our own companies post with the right affiliate.

For readers of the statements, three things stand out. Bracken's cash drops from \$5.7 million to about \$0.3 million, because most of it is in LCG's bank account. Margin goes up by \$152,734, because the truck, shop and field payroll differences move into cost of revenue. Total assets rise by \$2.7 million, because items that were netted now show on both sides. None of this changes profit or equity.

#### 2. How the conversion works

One CSV file holds seven journals, 919 lines. The first four are history. The last three exist only because of the conversion, and are kept apart so anyone can see which is which.

| **Journal**                       | **What it does**                                                           | **Lines**       |
|-----------------------------------|----------------------------------------------------------------------------|-----------------|
| CNV040-OPEN-DEC25                 | Balances at December 31, 2025, after the year-end close                    | 74              |
| CNV040-HIST-JAN26, -FEB26, -MAR26 | Activity for each month                                                    | 271 / 273 / 275 |
| CNV040-CTL-AR, -AP, -FA-MAR26     | Clears receivables, payables and fixed assets so the modules can post them | 2 / 2 / 22      |

**Why the clearing journals are needed.** When Joseph releases receivables, payables and fixed assets, each module posts its full balance to its own control accounts. History has already put the same balance there. Left alone, \$12.0 million of receivables would be counted twice. So at March 31 the file takes those balances back out to 39990 Conversion clearing, and each module puts them in again. Joseph should see 39990 move like this:

| **After**                 | **39990 balance** |
|---------------------------|-------------------|
| GL file                   | 11,245,548.91     |
| Receivables released      | (799,752.66)      |
| Payables released         | 4,655,208.66      |
| **Fixed assets released** | **0.00**          |

If it is not zero at the end, the window stays open. All three module reports agree to the ledger today.

**Branches.** Trestle makes every journal balance by branch. JobLedger never kept a balance sheet by branch, so the balance sheet sits at home office (400), revenue and job cost sit at Florence, Dayton and Lexington (410, 420, 430), and the file includes the Interbranch lines (19900) that tie them together. They net to zero.

**Tracing.** The old account number is in the reference field of every history line. The workbook has the crosswalk in both directions.

#### 3. Why things are mapped the way they are

Most accounts have a direct equivalent. These are the ones where I had to decide.

- **Cash pool (1015).** Bracken calls this its main cash account, but account 4471 belongs to LCG Inc. What Bracken has is a claim on LCG: \$5,998,309, loaded as due from affiliates, cash pool.

- **Outstanding checks (1020).** \$648,377 of checks not yet presented. There is no Bracken bank balance behind them, so they are a liability.

- **Over/under billings (1310).** One net number for 34 jobs and the loss accruals. Split job by job from the WIP schedule into contract assets, contract liabilities and the loss provision, at each month-end.

- **Retainage (1250).** It is a receivable only once the job has reached the milestone that releases it and nothing remains but the 30, 45 or 60 days. Until then it is a contract asset. At March 31 five jobs qualify, one of them for half.

- **Payables (2010).** Three receipts accrued at March close without an invoice, \$164,421, go to accrued payables. They are not in the payables module, so leaving them in the control account would leave the same amount stuck in 39990.

- **LCG companies (2900).** Split into what is owed to LCG Inc. for fees and interest, what is owed to Mill Creek, and the note. Each piece agrees to the other company's books.

- **Work for our own companies.** Five jobs for LCG Inc., Queensgate and Norwood go to 40900 with affiliate codes, whatever the contract type. Mill Creek rentals go to 50520. Both can now be eliminated.

- **Overhead (6000s) and recovery (6990).** Field payroll taxes, fringes and comp go to the labor burden pool, trucks to the fleet pool, and the shop to the shop pool. Recovery goes against the pool it recovers. Salaried cost stays in operating expense. This is group policy for every company. No pool balance is spread back to jobs: the largest is 0.75% of cost of revenue and the limit is 1.5%.

- **Integration consultants.** Hartwell's \$84,450 was in temp help. It goes to department 980, from the first invoice in February.

- **Ohio CAT (8010).** It is a tax on gross receipts, not income, so it is operating expense.

- **Overhead nobody split (department 00).** It goes to department 199, Unassigned. I did not guess.

#### 4. What will look different, with numbers through March

I do not have a copy of the Bracken statement itself, so "now" means the JobLedger trial balance in its own order. The workbook shows both layouts month by month.

[TABLE]

| **By month**                       | **January**           | **February**          | **March**             |
|------------------------------------|-----------------------|-----------------------|-----------------------|
| Margin now / Trestle               | 1,271,241 / 1,317,862 | 1,151,179 / 1,203,857 | 1,123,863 / 1,177,298 |
| Overhead now / op. expense Trestle | 991,296 / 1,046,556   | 948,336 / 1,009,919   | 1,029,000 / 1,091,174 |
| **Net income, both**               | **273,542**           | **199,388**           | **102,742**           |

| **Balance sheet, March 31** | **Now**        | **In Trestle**                                              |
|-----------------------------|----------------|-------------------------------------------------------------|
| Cash                        | 5,666,237      | 104,305 cash; 212,000 restricted (Dayton building escrow)   |
| Cash pool                   | in cash        | 5,998,309 due from LCG Inc.                                 |
| Outstanding checks          | netted in cash | 648,377 liability                                           |
| Over/under billings         | (327,180) net  | 1,712,715 asset; 1,972,096 liability; 67,799 loss provision |
| Retainage receivable        | 8,480,403      | 1,847,360 receivable; 6,633,043 contract asset              |
| Accounts payable            | 5,619,382      | 5,454,961 payable; 164,421 accrued                          |
| Owed to LCG companies       | 2,950,359      | 200,359 trade; 2,750,000 note                               |
| **Total assets**            | **33,133,344** | **35,821,616**                                              |
| **Equity**                  | **17,196,933** | **17,196,933**                                              |

Two cautions for lender and surety packages. Total liabilities rise by the same \$2,688,273 as total assets, so any ratio taken from Bracken's own balance sheet will move although nothing happened. And for published GAAP statements, contract assets and liabilities are shown net for each contract. About \$1.8 million would net off both sides there, where an over-billed job also has conditional retainage. The ledger keeps both.

#### 5. New account requests

Fifteen requests for 75 accounts. Policy allows five, and I used all five:

| **Account** | **Name**                                            | **Asked in** | **Why it needs its own account**                                                                           |
|-------------|-----------------------------------------------------|--------------|------------------------------------------------------------------------------------------------------------|
| 13000       | Inventory: parts, truck stock and refrigerant       | NA-03        | \$532,426 of stock and nothing on the chart for it.                                                        |
| 17700       | Investment in unconsolidated joint ventures         | NA-05        | 40% and one seat of three is influence, not control: equity method. The subsidiaries account does not fit. |
| 24550       | Contract liabilities: unearned service agreements   | NA-02        | \$1,067,610 billed and not earned. Job over-billings must stay apart to agree to the WIP schedule.         |
| 40400       | Service agreement revenue                           | NA-01        | Earned monthly and renews; calls do not.                                                                   |
| 70450       | Equity in earnings of unconsolidated joint ventures | NA-06        | Shown on one line under the equity method.                                                                 |

Service and inventory asked for one account per branch or location. They get one account each; branch is already in the code. **The sixth, the inventory reserve (NA-04), was the hard one.** It sits inside 13000 as a credit, so inventory shows net and the auditors can still find the \$38,500 by its old number. The other requests are already covered: by an existing account (suspense, golf), by a department (integration), or by a field on the job, truck, invoice or payroll record (bonding, retainage by GC, cost by truck, use tax by state, fringes by fund, prevailing wage). The workbook tells each requester what they get.

Victoria, your integration request is declined as an account and met in full by department 980. It covers every type of cost and every company, and the \$84,450 already spent is in it.

#### 6. How to run April

The workbook is built to be reused. April columns are there but hidden. I tested it with made-up April data (March repeated) and every check passed. The final file is a full reload from December 31, so the mock has to be wiped first.

1.  Wait for Fatima's April close. Get the January to April trial balance, April GL detail and April WIP from her, the module balances at April 30 from Joseph, and each company's balance with 040 from Treasury.

2.  Compare December to March on the new trial balance with the old one. If anything moved, someone posted to a closed month: replace all the GL detail, not just April.

3.  Save a copy of the workbook. On **Control**, change the batch to CNV040-FINAL and the period to 4, and type in the module balances (payables and accumulated depreciation as negatives). Unhide the April columns.

4.  Import the GL detail with every column except Debit and Credit set to Text (Data, From Text/CSV). Otherwise Excel reads account 6010-01 as a date. On **In GL**, paste the April lines under the last row, columns A to K. On **In TB**, fill the April column and the new closing balance.

5.  On **Contracts**, type 4 in column A of the next empty rows and paste the April WIP jobs from column C across, without the total row. Check the completion and acceptance dates; they drive the retainage split.

6.  On **Group companies**, update the closing balances in column H.

7.  Go to **Summary**. Every check must say PASS. If a line has no rule, the key in In GL column M ends in UNMAPPED; add the rule on Split rules. Five spare rows at the bottom of the Crosswalk are ready if a new destination is needed.

8.  On **Load lines**, reapply the filter (Load? = Y), copy columns E to T as values under the template header, and save as CSV. Do not reopen the CSV in Excel: it drops leading zeros and turns account numbers into dates.

9.  Give Joseph the file and the four 39990 balances from **Modules & 39990**. Stay with him until it reaches zero.

**Watch for in April:**

- The three uninvoiced receipts. When Fatima reverses them, the description must still start with "ACCR UNINV", or payables will not agree.

- Job 25-1014. If the first half of its retainage is released, what is left is all conditional: type 0% in the Override column.

- A new job for a group company. One check compares 40900 with the WIP schedule and will catch it.

- Interest on the LCG note should drop to \$12,031 a month, after the March 31 payment.

- The cash pool. If Bracken's position goes negative, it belongs in 24200, not 14200.

#### 7. Open items

| **Item**                                                                                                                                                                                                                                                                             | **Who**           | **When**             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|----------------------|
| Add the five accounts. Put company codes on the three customer records.                                                                                                                                                                                                              | Joseph            | Before the mock      |
| Receivables from group companies at December 31, by customer. It is not in our files, so December to February receivables load with no affiliate code and cannot be eliminated automatically. March comes right when the module posts.                                               | Fatima            | Before final         |
| LCG Inc. must show the cash pool as owed to 040: \$5,998,309 at March 31. It is not on the intercompany sheet. If it is missing, group cash is counted twice. Also send the March position report; I relied on Fatima's tie to it.                                                   | Brandon Patterson | Before final         |
| \$1,030,860 of retainage was past its release date at March 31 and still held: 24-3033 (\$217,500, due December 14), 24-1107 (\$684,000, due March 28), half of 25-1014 (\$129,360, due March 12). It is not in the receivables aging, so it will not show up on a collections list. | Fatima            | Now                  |
| Suspense: \$4,218 credit of unidentified deposits, \$2,978 of it from before year-end. The group rule is 30 days.                                                                                                                                                                    | Fatima            | Before final         |
| Lease liability: the current portion drops each month but is never topped up from long-term. It looks about \$45,000 low.                                                                                                                                                            | Fatima            | April close          |
| Build Bracken's overhead report as a private row set (section 8).                                                                                                                                                                                                                    | Joseph            | Before users go live |

#### 8. William's request: what we should do

**Keep the mapping and give him his number.** He wants all the 6000s, with recovery at the bottom, in operating expense. We cannot do that for one company without breaking the group statements, and policy puts those costs in cost of revenue everywhere.

But what he is worried about does not happen. His number can be rebuilt exactly as a report private to Bracken: all the pools, plus operating expense, less Ohio CAT. January to March it comes to \$2,968,631, the same as JobLedger. Branch job margins do not move either, because jobs are still charged at standard rates and the pool differences stay at home office.

Two things to do alongside it. Put the branch bonus base in writing: revenue less job cost at standard rates, before pools. And show him what his one number hides. Trucks and shop charged jobs \$364,704 more than they cost, while field burden ran \$211,970 short. Field taxes, fringes and comp are running at 44.5% of labor against the 42% we charge. The rates are set each January, so this is the year to fix them for the next. The reply is on the next page.

#### Reply to William, for Bruce to send

**To:** William Bradley

**Cc:** Fatima Palmer

**Subject:** RE: overhead recovery

William,

Thanks for writing this out. You're going to keep your number.

Overhead net of recovery will be a Bracken report in Trestle, with the trucks, the shop, the payroll taxes and everything else in it, less recovery, the same as you've had for 22 years. We rebuilt it for January through March and it matched JobLedger to the penny: \$991,296, \$948,336 and \$1,029,000. You and the branch guys can look at it the first week of the month like always.

Job margins don't move either. Jobs are still charged at the standard rates, and nothing from the trucks or the shop gets pushed back onto a job or a branch. First quarter, Florence is \$1,732,050, Dayton \$1,111,249 and Lexington \$702,984, the same in both systems. That is the number their bonus comes from, and it doesn't change.

What I can't do is put recovery at the bottom of overhead in the ledger itself. Every company in the group carries field burden, trucks and shop in cost of revenue, and the bank and the surety read us as one set of statements. So on the LCG statements you'll see those three lines above gross profit. The bottom line is the same.

One thing I'd like to sit down on. Your total looks healthy, but it's covering two different stories. The trucks and the shop brought in about \$365,000 more than they cost last quarter, and field burden came up about \$212,000 short. We charge 42% and it's running closer to 44.5%. I'd like to go through it with you and Fatima before we set next year's rates.

You're also getting the two Covington accounts you asked for. Cost by truck will come out of the fleet module, by unit number, starting when we go live.

Fatima has been terrific on all of this.

Bruce

## BVM\_040\_GL\_Load\_MOCK2.csv

[Open the file](output/BVM_040_GL_Load_MOCK2.csv) · CSV table, 117 KB

| BATCH | JOURNAL | COMPANY | BRANCH | NATURAL | DEPT | COSTTYPE | AFFILIATE | ACCTG\_DATE | PERIOD | CURRENCY | DEBIT | CREDIT | SOURCE | LINE\_DESC | REFERENCE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 10200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 64118.77 |   | CNV | Cash - Depository x3320 | 1010-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 14200 | 000 | 00 | 010 | 2025-12-31 | DEC-25 | USD | 7418306.52 |   | CNV | Cash - Sweep x4471 | 1015-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 20150 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 588204.19 | CNV | Cash - AP checks x3338 | 1020-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 10400 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 500.00 |   | CNV | Petty cash - Florence | 1040-10 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 10400 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 750.00 |   | CNV | Petty cash - Dayton | 1040-20 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 10400 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 400.00 |   | CNV | Petty cash - Lexington | 1040-30 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 10500 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 212000.00 |   | CNV | Cash - escrow (Dayton bldg) | 1050-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12000 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 11864220.37 |   | CNV | Accounts receivable | 1200-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 539000.00 |   | CNV | Retainage receivable - release milestone met | 1250-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12600 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 5185087.00 |   | CNV | Retainage receivable - conditional | 1250-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12600 | 000 | 00 | 010 | 2025-12-31 | DEC-25 | USD | 799320.00 |   | CNV | Retainage receivable - conditional LCG Inc | 1250-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12600 | 000 | 00 | 020 | 2025-12-31 | DEC-25 | USD | 70600.00 |   | CNV | Retainage receivable - conditional Queensgate | 1250-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12600 | 000 | 00 | 030 | 2025-12-31 | DEC-25 | USD | 295340.00 |   | CNV | Retainage receivable - conditional Norwood | 1250-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12900 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 96500.00 | CNV | Allowance for bad debts | 1290-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12800 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 3250.00 |   | CNV | Employee advances | 1295-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12500 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 1741419.34 |   | CNV | Over/under billings - net - underbilled | 1310-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12500 | 000 | 00 | 020 | 2025-12-31 | DEC-25 | USD | 71582.28 |   | CNV | Over/under billings - net - underbilled Queensgate | 1310-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 12500 | 000 | 00 | 030 | 2025-12-31 | DEC-25 | USD | 195282.75 |   | CNV | Over/under billings - net - underbilled Norwood | 1310-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 24500 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 2784522.19 | CNV | Over/under billings - net - overbilled | 1310-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 24500 | 000 | 00 | 010 | 2025-12-31 | DEC-25 | USD |   | 676903.34 | CNV | Over/under billings - net - overbilled LCG Inc | 1310-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 24500 | 000 | 00 | 030 | 2025-12-31 | DEC-25 | USD |   | 46216.56 | CNV | Over/under billings - net - overbilled Norwood | 1310-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 24600 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 134255.52 | CNV | Over/under billings - net - accrued loss | 1310-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 13000 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 148220.40 |   | CNV | Parts inventory - Florence whse | 1410-10 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 13000 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 97615.18 |   | CNV | Parts inventory - Dayton whse | 1410-20 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 13000 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 71804.66 |   | CNV | Parts inventory - Lexington whse | 1410-30 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 13000 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 126540.00 |   | CNV | Truck stock | 1420-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 13000 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 41876.25 |   | CNV | Refrigerant | 1430-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 13000 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 35000.00 | CNV | Inventory reserve | 1490-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 15100 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 640000.00 |   | CNV | Land | 1510-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 15200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 1985400.00 |   | CNV | Building | 1520-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 15300 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 312750.80 |   | CNV | Leasehold improvements | 1530-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 15400 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 2864119.35 |   | CNV | Shop &amp; field equipment | 1540-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 15500 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 4918660.00 |   | CNV | Vehicles | 1550-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 15600 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 611204.90 |   | CNV | Office equip computers &amp; software | 1560-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 17700 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 486320.00 |   | CNV | Investment - Covington Riverfront JV | 1610-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 16200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 1012440.60 | CNV | A/D - building | 1620-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 16300 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 188200.12 | CNV | A/D - leasehold improvements | 1630-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 16400 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 1779318.04 | CNV | A/D - shop &amp; field equipment | 1640-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 16500 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 3120447.90 | CNV | A/D - vehicles | 1650-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 16600 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 428116.33 | CNV | A/D - office computers &amp; software | 1660-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 17100 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 1318204.40 |   | CNV | ROU asset - leases | 1700-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 13100 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 96320.00 |   | CNV | Prepaid insurance | 1800-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 13200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 48211.00 |   | CNV | Prepaid software | 1810-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 13400 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD | 38900.00 |   | CNV | Deposits | 1850-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 19950 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 2978.36 | CNV | Suspense | 1999-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 20100 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 5186402.91 | CNV | Accounts payable - vendor invoices | 2010-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 20200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 948210.44 | CNV | Retainage payable - subs | 2020-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 21100 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 318442.07 | CNV | Accrued payroll | 2110-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 21200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 84210.16 | CNV | Federal w/h &amp; FICA | 2120-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 21200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 11208.30 | CNV | State/city w/h - OH | 2130-10 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 21200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 14377.94 | CNV | State/occupational w/h - KY | 2130-20 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 21400 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 9120.50 | CNV | 401k payable | 2140-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 21500 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 204118.60 | CNV | Accrued vacation | 2160-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 21600 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 412000.00 | CNV | Accrued bonus | 2170-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 21700 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 58210.77 | CNV | Accrued workers comp | 2180-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 22100 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 9411.20 | CNV | Use tax payable - OH | 2210-10 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 22100 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 12760.08 | CNV | Sales &amp; use tax payable - KY | 2210-20 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 22200 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 48200.00 | CNV | Accrued property tax | 2220-00 |
| CNV040-MOCK2 | CNV040-OPEN-DEC25 | 040 | 400 | 22300 | 000 | 00 | 000 | 2025-12-31 | DEC-25 | USD |   | 26318.40 | CNV | Accrued CAT | 2230-00 |

… (860 more rows in the original file)
