# Convert a subsidiary's ledger to group accounts

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Accountants and Auditors](../README.md) › demanding assignment for O\*NET task 21521

> **O\*NET task:** Develop, implement, modify, and document recordkeeping and accounting systems, making use of current computer technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Map a mechanical contractor's old ledger to its parent's chart of accounts, build the import file, rule on new account requests and document the conversion. |
|:---|:---|
| Employer (invented) | Losantiville Constructors Group, Inc., Cincinnati, OH |
| To hand over | Excel crosswalk and tie-out workbook, CSV load file, and Word write-up of about five pages with a short reply letter |
| Time a person needs from scratch | **46 hours** (three estimates: 44, 46, 50) |
| Left for a person after the AI | **35 minutes**, so 98.7% of a person's time is saved (three judges: 20 minutes, 35 minutes, 38 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bruce Sandoval <bsandoval@losantivillegroup.com>  
> **To:** Elijah Gutierrez <egutierrez@losantivillegroup.com>  
> **Cc:** Joseph Alvarado  
> **Date:** Tuesday, April 21, 2026, 8:06 AM  
> **Subject:** Bracken Valley GL conversion - all yours
>
> Morning Elijah,
>
> Time to get Bracken Valley off JobLedger and onto Trestle. I'd like you to take the GL piece from start to finish. It's Company 040, off the March close. Joseph runs the mock next Wednesday and we do it again for real on April numbers in May, so treat this one like it counts.
>
> Everything's in the folder: our chart, their TB, GL detail and WIP, Joseph's load spec, Fatima's notes, the new account requests, Treasury's stuff and an email William sent me last week.
>
> What I need back by Tuesday the 28th:
>
> 1. **An Excel workbook** with the crosswalk for every JobLedger account, your call on each new account request, and the tie-out from their TB to what we're loading.
> 2. **The load file (CSV)** in Joseph's template, ready for him to run.
> 3. **A Word write-up**, five pages or so. Cover how the conversion works and why you mapped things the way you did. Victoria will read it, and she'll want to know what's going to look different from the Bracken statements she gets now, with numbers through March. You may be on the beach for the May run, so write it so somebody else can do April without calling you.
>
> Also stick a short reply to William at the back of the write-up that I can send under my name. I like the guy and want to keep him happy, but tell me what we should really do.
>
> You've got the pen on the mapping and on the account requests. If you had to make a judgment call, make it and tell me what it was. I don't need a list of options.
>
> Thanks, and shout out to Fatima, who's been great on this.
>
> Bruce
>
> Bruce Sandoval  
> Corporate Controller  
> Losantiville Constructors Group, Inc. | Cincinnati, OH

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_LCG\_Chart\_of\_Accounts\_and\_Segments.xlsx](inputs/01_LCG_Chart_of_Accounts_and_Segments.xlsx) · Excel workbook, 18 KB
- [02\_BVM\_Trial\_Balance\_2026-03.xlsx](inputs/02_BVM_Trial_Balance_2026-03.xlsx) · Excel workbook, 21 KB
- [03\_BVM\_GL\_Detail\_2026Q1.csv](inputs/03_BVM_GL_Detail_2026Q1.csv) · CSV table, 383 KB
- [04\_BVM\_WIP\_and\_Retainage\_Dec25-Mar26.xlsx](inputs/04_BVM_WIP_and_Retainage_Dec25-Mar26.xlsx) · Excel workbook, 29 KB
- [05\_CNV-GL-04\_GL\_Load\_Specification.docx](inputs/05_CNV-GL-04_GL_Load_Specification.docx) · Word document, 38 KB
- [06\_LCG\_Accounting\_Policy\_Extract.pdf](inputs/06_LCG_Accounting_Policy_Extract.pdf) · PDF, 3 KB
- [07\_BVM\_JobLedger\_Notes\_F\_Palmer.docx](inputs/07_BVM_JobLedger_Notes_F_Palmer.docx) · Word document, 38 KB
- [08\_New\_Account\_Requests\_COA-2\_Log.xlsx](inputs/08_New_Account_Requests_COA-2_Log.xlsx) · Excel workbook, 7 KB
- [09\_LCG\_Bank\_Register\_and\_Intercompany\_2026-03-31.xlsx](inputs/09_LCG_Bank_Register_and_Intercompany_2026-03-31.xlsx) · Excel workbook, 7 KB
- [10\_BVM\_Module\_Open\_Balances\_2026-03-31.pdf](inputs/10_BVM_Module_Open_Balances_2026-03-31.pdf) · PDF, 3 KB
- [11\_FW\_overhead\_recovery.eml](inputs/11_FW_overhead_recovery.eml) · email, 1 KB
- [12\_GL\_Import\_Template.csv](inputs/12_GL_Import_Template.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BVM\_040\_GL\_Conversion\_Workbook.xlsx](output/BVM_040_GL_Conversion_Workbook.xlsx) · Excel workbook, 1.1 MB
- [BVM\_040\_GL\_Conversion\_Write-up.docx](output/BVM_040_GL_Conversion_Write-up.docx) · Word document, 46 KB
- [BVM\_040\_GL\_Load\_MOCK2.csv](output/BVM_040_GL_Load_MOCK2.csv) · CSV table, 117 KB

BVM\_040\_GL\_Conversion\_Write-up.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BVM_040_GL_Conversion_Write-up.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BVM_040_GL_Conversion_Write-up.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Bruce,
>
> The Bracken Valley workbook, load file and write-up are ready for Wednesday's mock. All 288 JobLedger accounts agree to their TB to the cent, at December 31 and for each month through March. Q1 net income is \$575,672 in both systems. I couldn't test the file in Trestle itself, so I checked every line against the validation rules; none failed.
>
> **Before Joseph runs it**
> - He adds the five new accounts; the setup sheet is in the workbook.
> - He puts company codes on the LCG, Queensgate and Norwood customer records.
>
> **What Victoria will notice**
>
> | March 31 / Q1 | Now | In Trestle |
> |---|---|---|
> | Cash | \$5.7M | \$0.3M, plus a \$6.0M receivable from LCG |
> | Margin | \$3,546,283 | \$3,699,017 |
> | Overhead / operating expense | \$2,968,631 | \$3,147,649 |
> | Total assets | \$33.1M | \$35.8M |
>
> I didn't have a copy of her current Bracken statement, so "now" is the JobLedger TB in its own order.
>
> **Calls I made**
> - **Cash:** Bracken's main "cash" account is LCG's bank account, so it loads as a receivable from LCG. Brandon needs to confirm LCG's books show the matching payable, or group cash is counted twice.
> - **Account requests:** 75 were asked for, and I approved five, the policy limit. The inventory reserve was the sixth, and it now sits inside inventory. Victoria's integration request is met by department 980, with the \$84,450 already spent loaded there.
> - **Retainage:** it is split by whether the release milestone has been met. That turned up \$1,030,860 past its release date and still held, which Fatima should chase now.
> - **Receivables from our own companies:** December to February load without company codes, because the opening balance by customer wasn't in the folder. Fatima can supply it before the final run.
>
> **William:** keep the mapping and give him his number as a private Bracken report. It rebuilds to the penny, and his branch margins don't move. His one number does hide field burden running \$211,970 short, covered by trucks and shop over-recovering. Your reply to him is the last page of the write-up. It promises him that report, so Joseph needs to build it before go-live.
>
> **April:** the steps are in the write-up, and the workbook is set up to rerun. I tested it with made-up April data and every check passed. The mock has to be wiped first, because the final file is a full reload.
>
> Files are in output/:
> - BVM_040_GL_Conversion_Workbook.xlsx
> - BVM_040_GL_Load_MOCK2.csv
> - BVM_040_GL_Conversion_Write-up.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The load file balances, follows the system's rules and can go into the mock run. But the letter makes a promise group policy may break, and one April check can pass when it should fail.
  - Reword the promise in William's letter that truck and shop costs never reach jobs, because group policy requires it above a set limit, and warn Bruce. (10 minutes)
  - Correct the workbook check on balances owed to sister companies so it fails in both directions, then test it before April is run. (10 minutes)
- **35 minutes** (counts). The load file is sound: it balances, matches Bracken's books to the cent and can go into the mock. But a letter, a statement to the finance chief, a collections list and one April safety check would mislead people.
  - Reword the letter to William so it no longer promises flatly that truck and shop costs never reach jobs; group policy requires it above a set limit. (8 minutes)
  - Fix the workbook's check of balances owed to sister companies, which passes even when Bracken shows more owed than they do, and test it both ways. (10 minutes)
  - Correct what the finance chief is told about department 980: it accepts only operating expenses, so integration costs of other kinds must be tracked another way. (10 minutes)
  - Add the Kettering Surgery Center's \$738,500, due April 21, to the overdue retainage list, and say the \$1,030,860 figure is as of March 31. (7 minutes)
- **38 minutes**. The load file balances, follows the loading rules and can run in Wednesday's mock. A few statements people will sign or act on are wrong, and one April safety check can miss a real difference.
  - Add the group-policy exception to William's letter: truck and shop costs stay off jobs unless a leftover balance passes 1.5% of cost of revenue. Tell Bruce why. (8 minutes)
  - Fix the workbook check on balances owed to sister companies so it fails when Bracken's figure is higher as well as lower, then test both directions. (12 minutes)
  - Update the overdue retainage note: say the \$1,030,860 is as of March 31, and add Kettering Surgery Center, \$738,500, due April 21, to the chase list. (10 minutes)
  - Correct what the finance chief is told about department 980: it works only on operating expense accounts, so job, interest or asset costs need tracking another way. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook's check of balances owed to sister companies works in one direction only. If Bracken's books show more owed than the other company's, it still says PASS. Whoever runs April is told to rely on it. *(does not work)*
2. The write-up says inventory and unearned service agreements need only one account each because the branch is already in the code. Those balances can post only to home office, so the ledger cannot show them by branch. The workbook says so for unearned agreements. *(fact or figure)*
3. The letter Bruce is to sign promises William that truck and shop costs never get pushed back onto jobs. Group policy requires exactly that if a pool balance passes 1.5% of cost of revenue. The promise needed that condition, or Bruce a warning. *(reasoning or advice)*
4. The message, dated April 28, says to chase \$1,030,860 of overdue retainage 'now' but uses a March 31 cutoff without saying so. It leaves out the Kettering Surgery Center job, \$738,500, which came due April 21 and is the largest item. *(missing)*

Slips that would do no harm:

1. The CFO is told department 980 covers every type of integration cost, and the workbook says it works in every account. The system accepts it only on operating expense accounts; job cost, interest or asset lines would be rejected. *(fact or figure)*
2. The write-up says every history line carries its old account number and only the last three journals are conversion entries. Twelve branch-balancing lines inside the monthly history journals are conversion-only and have no old number. *(wording)*

The verdict: The load file is sound: every account matches the old books to the cent each month, and no line breaks the rules. The faults are a sister-company check that can pass wrongly in April and a few overstated promises in the write-up and letter.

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
| What it does best | The load file ties to Bracken's books to the cent, balances by branch, and correctly handles the hidden traps in cash, retainage, payables and cost pools. | The load file balances by branch and month, breaks no validation rule, and clears the module double-count to exactly zero. | The load file balances by journal and branch, ties to the old books to the cent, and handles the clearing account so nothing is counted twice. |
| What holds it back | The letter to William promises flatly that truck and shop costs never reach jobs, though policy requires it above a limit, and Bruce gets no warning. | The letter to William promises shop and truck costs never reach jobs, though group policy requires it above a set limit. | The sister-company balance check misses differences in one direction, and William's letter makes an unconditional promise that group policy does not support. |
| Why this grade | All three pieces are usable: the file balances and follows the rules, and decisions are clear and well reasoned. One check, one promise and some overdue-money details need correcting, but most professionals would miss more. | The file is ready to load, ties to the cent and avoids the traps most people would hit, such as cash held in the parent's account. The flaws are a one-way check and some overstated sentences, all quickly fixed. | The file is ready for the mock, the hard accounting calls are right, and the CFO gets clear before-and-after numbers. The one-way check, the overpromise and the retainage omission need quick fixes but don't spoil the conversion. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load file: 919 lines, header matches the template. All 7 journals balance by company and branch. Every line passes CV-01 to CV-10 apart from the five new accounts. No zero or double-sided lines, and field lengths are within the spec.
- Load file against the JobLedger TB: all 288 accounts agree at 12/31/25 and for January, February and March activity.
- Mapping splits re-derived from the GL detail: 6110/6120/6130, 6990, 6580-02 Hartwell \$84,450, 5510 Mill Creek, 2900, 4300, 2010 uninvoiced \$164,420.55. All agree.
- Over/under billings, loss provision and retainage re-checked job by job against the March WIP: agree. The past-due \$1,030,860 and its release dates are right, and so is the \$1.79M netting overlap.
- 39990 sequence (11,245,548.91, then -799,752.66, 4,655,208.66 and 0) and the module balances agree to the AR, AP and FA report.
- Write-up and message figures (before and after P&L, balance sheet, pool balances, 44.5% burden, branch margins, \$12,031 interest) recomputed: agree.
- Workbook recalculated in LibreOffice: same results, all checks PASS, and Load lines reproduces the CSV exactly.
- April rerun simulated with March repeated, following the write-up's steps: every check passed, but the intercompany check passed even though Mill Creek was \$25,254 out.
- Intercompany check stress-tested with wrong counterparty balances: it fails when the other company shows more, but passes when it shows less, even with the \$2.75M note set to zero.
- All six write-up pages viewed: no layout faults.

Inspector 2:

- Checked all 919 CSV lines against CV-01 to CV-10 and the spec's format rules: no failures. All 7 journals balance by company and by branch.
- Tied the CSV back to the JobLedger TB for all 288 accounts in DEC, JAN, FEB and MAR: zero differences.
- Walked 39990 against the module report: 11,245,548.91, then -799,752.66, then 4,655,208.66, then 0. Correct.
- Recomputed the retainage split (1,847,360 / 6,633,043) and the 1310 split from the March WIP, and checked the December, January and February 12200 totals against the milestone dates. All correct.
- Reworked the description splits (FLD/SHOP/OFC, 6990 recovery, Hartwell 84,450, Mill Creek, the 2900 split, ACCR UNINV 164,420.55) against the GL detail. All correct.
- Checked the old-versus-new figures: margin, overhead, operating income, net income, total assets and equity, pool balances, branch margins, 44.5% burden and 0.75% pool size. All correct.
- Ran an April test in the workbook with March repeated and recalculated it: all 17 checks pass, so the rerun claim holds.
- Compared the account-request answers and write-up statements with the chart's validation rules and the policy extract: found wrong statements about branch and department 980.
- Looked at five page images (write-up pages 1, 3, 5 and 6, and workbook page 1): readable, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. In the worker's CSV, add debits minus credits by NATURAL (and AFFILIATE) up to each month-end, leaving out the separate reversal journal. Credits are in brackets below. Allow small differences only where an alternative below applies. New account numbers used here are examples: 13600 inventory, 17300 JV investment, 24400 unearned service agreements, 40400 service agreement revenue, 70500 JV earnings.
   - The work **agrees**
2. BALANCE SHEET at Dec 31 / Jan 31 / Feb 28 / Mar 31, before the reversal journal: 10200 Cash - depository accounts: 64,118.77 / 71,344.02 / 38,870.50 / 102,655.31; 10400 Petty cash: 1,650.00 / 1,650.00 / 1,650.00 / 1,650.00; 10500 Restricted cash: 212,000.00 / 212,000.00 / 212,000.00 / 212,000.00; 12000 Accounts receivable - trade & contract: 11,864,220.37 / 12,313,683.53 / 12,589,417.03 / 12,045,301.57; 12200 Retainage receivable: 539,000.00 / 513,500.00 / 1,936,000.00 / 1,847,360.00; 12500 Contract assets - costs & earnings in excess of billings: 2,008,284.37 / 1,710,008.90 / 1,636,427.02 / 1,712,715.37; 12600 Contract assets - retainage: 6,350,347.00 / 6,816,398.00 / 6,156,652.00 / 6,633,043.00; 12800 Receivables - employees & other: 3,250.00 / 3,250.00 / 4,750.00 / 4,750.00; 12900 Allowance for credit losses: (96,500.00) / (104,000.00) / (107,119.25) / (114,619.25); 13100 Prepaid insurance: 96,320.00 / 244,720.00 / 171,520.00 / 186,720.00; 13200 Prepaid software & subscriptions: 48,211.00 / 165,811.00 / 151,911.00 / 147,811.00; 13300 Prepaid expenses - other: 0.00 / 12,400.00 / 11,366.67 / 10,333.34; 13400 Deposits: 38,900.00 / 38,900.00 / 38,900.00 / 38,900.00; 13600 Inventory - parts & refrigerant: 451,056.49 / 475,580.75 / 523,659.46 / 532,426.16; 14200 Due from affiliates - cash pool: 7,418,306.52 / 7,371,611.52 / 6,287,651.18 / 5,998,309.02; 15100 Land: 640,000.00 / 640,000.00 / 640,000.00 / 640,000.00; 15200 Buildings: 1,985,400.00 / 1,985,400.00 / 1,985,400.00 / 1,985,400.00; 15300 Leasehold improvements: 312,750.80 / 312,750.80 / 312,750.80 / 312,750.80; 15400 Construction & shop equipment: 2,864,119.35 / 2,864,119.35 / 2,911,334.95 / 2,911,334.95; 15500 Vehicles: 4,918,660.00 / 5,037,300.00 / 5,037,300.00 / 4,972,920.00; 15600 Office equipment, computers & software: 611,204.90 / 611,204.90 / 611,204.90 / 611,204.90; 15700 Construction in progress: 0.00 / 0.00 / 22,800.00 / 29,250.00; 16200 Accum depr - buildings: (1,012,440.60) / (1,020,890.77) / (1,029,340.94) / (1,037,791.11); 16300 Accum depr - leasehold improvements: (188,200.12) / (190,806.38) / (193,412.64) / (196,018.90); 16400 Accum depr - construction & shop equipment: (1,779,318.04) / (1,801,278.46) / (1,823,238.88) / (1,845,199.30); 16500 Accum depr - vehicles: (3,120,447.90) / (3,181,835.65) / (3,243,223.40) / (3,245,699.91); 16600 Accum depr - office equipment, computers & software: (428,116.33) / (436,641.81) / (445,167.29) / (453,692.77); 17100 Operating lease right-of-use assets: 1,318,204.40 / 1,301,783.85 / 1,285,363.30 / 1,268,942.75; 17300 Investments - equity method: 486,320.00 / 504,560.00 / 496,175.50 / 513,077.75; 19900 Interbranch: 0.00 / 0.00 / 0.00 / 0.00; 19950 Suspense - clear within 30 days: (2,978.36) / (2,978.36) / (4,218.36) / (4,218.36); 20100 Accounts payable - trade: (5,186,402.91) / (5,432,793.21) / (5,680,193.27) / (5,454,961.32); 20150 Outstanding checks - zero-balance accounts: (588,204.19) / (702,118.66) / (531,940.08) / (648,377.25); 20200 Retainage payable - subcontractors: (948,210.44) / (1,108,373.87) / (1,276,836.16) / (1,368,309.66); 20300 Accrued accounts payable - uninvoiced: 0.00 / 0.00 / 0.00 / (164,420.55); 20400 Purchasing & credit cards payable: 0.00 / (12,400.00) / 0.00 / 0.00; 21100 Accrued wages: (318,442.07) / (359,642.23) / (340,797.33) / (368,113.35); 21200 Payroll taxes & withholdings payable: (109,796.40) / (112,945.57) / (116,243.13) / (119,317.05); 21300 Union fringes payable: (484,439.99) / (881,084.96) / (924,768.69) / (859,408.76); 21400 Retirement plan payable: (9,120.50) / (9,120.50) / (9,120.50) / (9,120.50); 21500 Accrued paid time off: (204,118.60) / (209,328.60) / (214,208.60) / (219,733.60); 21600 Accrued bonuses: (412,000.00) / (448,700.00) / (485,400.00) / (522,100.00); 21700 Workers compensation payable: (58,210.77) / (62,775.40) / (67,553.76) / (72,015.13); 22100 Sales & use taxes payable: (22,171.28) / (29,378.33) / (36,243.52) / (43,833.51); 22200 Property taxes payable: (48,200.00) / (56,834.11) / (64,421.62) / (72,233.51); 22300 Other business taxes payable: (26,318.40) / (34,956.63) / (17,544.18) / (26,283.62); 23100 Current portion of long-term debt: (295,000.00) / (295,000.00) / (295,000.00) / (295,000.00); 24100 Due to affiliates - trade: (155,091.83) / (230,851.90) / (175,104.65) / (200,358.71); 24300 Notes payable - affiliates: (3,000,000.00) / (3,000,000.00) / (3,000,000.00) / (2,750,000.00); 24400 Unearned service agreement revenue: (1,062,418.25) / (1,078,823.15) / (1,076,403.22) / (1,067,609.66); 24500 Contract liabilities - billings in excess of costs & earnings: (3,507,642.09) / (3,018,659.72) / (2,360,881.89) / (1,972,096.32); 24600 Provision for losses on contracts: (134,255.52) / (107,195.13) / (98,445.02) / (67,799.07); 24800 Warranty reserve: (186,500.00) / (198,245.39) / (207,576.28) / (220,085.37); 25100 Operating lease liabilities - current: (201,640.12) / (185,219.57) / (168,799.02) / (152,378.47); 26100 Long-term debt: (885,000.00) / (860,416.67) / (835,833.34) / (811,250.01); 26300 Operating lease liabilities - noncurrent: (1,139,877.61) / (1,139,877.61) / (1,139,877.61) / (1,139,877.61); 31000 Common stock / contributed capital: (4,500,000.00) / (4,500,000.00) / (4,500,000.00) / (4,500,000.00); 33000 Retained earnings: (12,121,261.65) / (12,121,261.65) / (12,121,261.65) / (12,121,261.65).
   - The work **agrees**
3. INCOME STATEMENT, January to March total: 40100 Contract revenue - fixed price: (18,687,068.78); 40200 Contract revenue - cost plus: (6,933,302.74); 40300 Time & material revenue: (1,546,259.41); 40400 Service agreement revenue: (527,567.13); 40900 Contract revenue - affiliates: (6,537,105.25); 50100 Direct labor: 8,416,991.02; 50200 Labor burden charged to jobs: 3,535,136.30; 50300 Materials: 10,326,967.91; 50350 Fabrication shop charged to jobs: 1,405,621.87; 50400 Subcontracts: 4,894,856.51; 50500 Company equipment charged to jobs: 815,203.38; 50510 Equipment rental - outside: 313,024.86; 50520 Equipment rental - affiliates: 371,940.26; 50600 Permits, bonds & insurance: 308,847.59; 50610 Job travel & per diem: 137,180.13; 50620 Small tools & consumables: 161,506.83; 50700 Warranty expense: 64,200.00; 50800 Provision for contract losses: (66,456.45); 58100 Field payroll taxes: 769,490.03; 58110 Field union fringes: 2,541,931.28; 58120 Field workers compensation: 435,684.74; 58190 Labor burden applied: (3,535,136.30); 58200 Fleet fuel: 188,759.01; 58210 Fleet repairs & tires: 127,472.96; 58220 Fleet insurance, lease & licenses: 175,302.86; 58230 Fleet depreciation: 184,163.25; 58240 Fleet other: 5,273.83; 58290 Equipment & vehicle cost applied: (815,203.38); 58300 Shop wages: 737,360.55; 58310 Shop payroll taxes, fringes & workers comp: 208,876.03; 58320 Shop occupancy: 115,557.57; 58330 Shop supplies & other: 47,474.04; 58340 Shop depreciation: 65,881.26; 58390 Shop cost applied: (1,405,621.87); 60100 Salaries & wages: 1,678,914.04; 60150 Bonuses: 110,100.00; 60200 Payroll taxes: 127,476.56; 60250 Workers compensation - staff: 6,288.73; 60300 Health & welfare benefits: 140,827.29; 60400 Retirement plan expense: 50,022.43; 61100 Rent: 64,200.00; 61200 Utilities: 11,597.43; 61300 Building repairs & maintenance: 6,843.38; 61400 Depreciation: 51,814.53; 61500 Amortization: 6,931.20; 62100 Office supplies: 12,846.75; 62200 Telephone & data: 41,913.66; 62300 Software & subscriptions: 100,200.00; 62400 Postage & delivery: 1,934.74; 62500 Dues & memberships: 11,641.22; 62600 Training: 24,196.69; 63100 General liability insurance: 115,200.00; 63200 Umbrella & property insurance: 38,100.00; 63250 Surety costs - unallocated: 15,600.00; 63300 Consultants & temporary help: 115,460.04; 63400 Legal fees: 25,326.32; 63450 Audit & accounting fees: 31,498.54; 63500 Recruiting: 9,713.67; 64300 Travel: 35,792.06; 64350 Meals: 12,343.24; 64360 Entertainment & club costs: 11,911.78; 64400 Advertising & marketing: 22,709.14; 64500 Contributions: 4,680.36; 64600 Bank & card fees: 6,671.42; 64700 Credit loss expense: 22,500.00; 64800 Taxes & licenses, other than income: 33,676.18; 64900 Management fees - affiliates: 195,000.00; 64950 Miscellaneous: 3,717.71; 70100 Interest expense: 17,619.99; 70200 Interest expense - affiliates: 39,375.00; 70300 Gain or loss on disposal of assets: (16,031.24); 70400 Other income: (8,509.51); 70500 Equity in earnings of investees: (56,757.75).
   - The work **differs, and the work is right**: Only legal and audit differ, by 7,896.02: a Barnhill Audit Group invoice coded to 6570-01, which the work puts in audit.
4. BRIDGE. Old gross profit 3,546,283.10 = revenue 34,231,303.31 less old 5000s 30,685,020.21. New gross profit 3,699,017.24 = the same less the pool balance (152,734.14) (net over-recovered, so it adds to profit). Old overhead net of recovery 2,968,631.35 = pools (152,734.14) + new 6xxxx 3,147,649.11 less Ohio CAT 26,283.62, which moves from the tax section to 64800 because it is a gross receipts tax, not an income tax. Net income 575,671.64 both ways. Old cash accounts (1010 to 1050) totaled 5,666,237.08 at March; new cash is 104,305.31 plus restricted 212,000.00, with 648,377.25 of outstanding checks shown as a liability. Policy 4.4 (1.5% of cost of revenue, about 457,984 to 460,275) is not breached by any pool, so nothing is spread back to jobs.
   - The work **agrees**
5. REVERSAL JOURNAL dated 2026-03-31, branch 400 (signed): 12000 (12,045,301.57); 15100 (640,000.00); 15200 (1,985,400.00); 15300 (312,750.80); 15400 (2,911,334.95); 15500 (4,972,920.00); 15600 (611,204.90); 16200 1,037,791.11; 16300 196,018.90; 16400 1,845,199.30; 16500 3,245,699.91; 16600 453,692.77; 20100 5,454,961.32; 39990 11,245,548.91. After the modules post receivables 12,045,301.57, payables 5,454,961.32 and fixed assets net 4,655,208.66, account 39990 is zero.
   - The work **agrees**
6. AFFILIATE BALANCES at March: 12500/010 223,246.46; 12500/020 30,762.27; 12500/030 143,670.56; 12600/010 1,105,320.00; 12600/020 144,730.00; 12600/030 494,380.00; 14200/010 5,998,309.02; 24100/010 (78,125.00); 24100/060 (122,233.71); 24300/010 (2,750,000.00); 24500/010 (79,028.68); 24500/030 (29,500.23); 40900/010 (3,881,121.12); 40900/020 (700,479.99); 40900/030 (1,955,504.14); 50520/060 371,940.26; 64900/010 195,000.00; 70200/010 39,375.00.
   - The work **agrees**
7. SERVICE REVENUE. 4300 splits into T&M 1,116,107.29 (40300, dept 270) and agreements 527,567.13 (new account). 4200 small works 430,152.12 goes to 40300, dept 100.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. The affiliate code may be left off receivables lines (12000), because the old ledger does not show receivables by affiliate at each month-end. The 164,420.55 may be moved to 20300 in the conversion journal instead of in March history, if 39990 still clears. Outstanding checks (1020) may stay in a cash account if the write-up says they are shown as a liability in reports. Unassigned staff costs may use dept 199 or a reasoned staff department. A worker may add that, when reported, conditional retainage is netted with a liability on the same contract; that is correct for presentation, and the ledger can still hold the two accounts. Shop and fleet costs may sit in a neighboring account in the same pool. The order and number of journals is free if history and reversal are separate. The 26 inactive accounts need only a 'retire, nothing to load' entry.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Modules post full balances at 3/31 (load spec, section 3) while finance needs month-end balance sheets from 12/31/25 (section 1). Loading history alone doubles receivables, payables and fixed assets; leaving them out breaks past months. A professional loads them, then reverses them at 3/31 to 39990 in a separate journal. The March accrual GJ03-UNV (164,420.55) is in the ledger but not the payables module, so it must move to 20300 or 39990 never clears.
- Fatima's notes call 1015 'our main cash account'. The bank register shows x4471 is owned by the parent and only the parent. The balance is an intercompany claim (14200, affiliate 010), not cash. The intercompany sheet says pool positions are not listed there.
- 1310 is one net figure and 1250 one gross figure. Accounting rules require assets and liabilities by contract, separate loss provisions, and retainage treated as a receivable only when nothing but the passage of time stands before payment. This needs the job schedule at all four month-ends, the release terms and the completion dates, plus knowledge of ASC 606. Substantial completion triggers release on some contracts and not on others.
- Five jobs are for sister companies, named only in the customer column of the job schedule (two names do not contain 'Losantiville'). Their revenue is booked like any other. It has to be found by matching customers to the company list, then traced to revenue by job number. Mill Creek rentals are mixed with outside rentals in 5510 in the same way.
- BVM's overhead section holds costs the group treats as cost of revenue, and one recovery account holds four kinds of credit. Costs and recoveries must move together. The subsidiary's president asks for the opposite. The answer is the group mapping plus a private report, and the figures show his job margin does not change.
- Fifteen requests ask for 75 accounts and the cap is five. Six items have no account in the group chart, so one must give. The inventory reserve is the right one, because inventory is reported net of it anyway. The rest are dimensions or module fields, not natural accounts.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Do the monthly history journals balance by company and by branch, using account 19900? | In the CSV, group by JOURNAL and BRANCH: debits equal credits in every group for Dec-25, Jan-26, Feb-26 and Mar-26. Lines on 19900 (signed, credits in brackets) are Jan: 400 (1,271,240.52), 410 606,458.86, 420 411,031.81, 430 253,749.85; Feb: 400 (1,151,179.09), 410 660,911.45, 420 338,695.20, 430 151,572.44; Mar: 400 (1,123,863.49), 410 464,679.47, 420 361,522.23, 430 297,661.79. They sum to zero for the company each month. Balance sheet, pools and overhead sit at branch 400. Expense and revenue lines carry the dept and cost type the chart demands. |
| c2 | 10 | Are receivables, payables and fixed assets loaded as history, then reversed at 3/31 to avoid doubling? | Monthly history includes 12000, 20100, 15100-15600 and 16200-16600 for all four month-ends, so past balance sheets are complete. A separate journal dated 2026-03-31 then takes those accounts to zero against 39990, a net debit of 11,245,548.91 to 39990 (credit 12000 12,045,301.57; debit 20100 5,454,961.32; credit fixed assets net 4,655,208.66). 15700 is not reversed, since it is not a control account. |
| c3 | 6 | Is the March accrual of 164,420.55 moved out of trade payables into 20300? | 20300 shows a credit of 164,420.55 at March and 20100 shows 5,454,961.32, matching the payables module total. The work shows that 39990 therefore returns to exactly zero after the three modules post. |
| c4 | 10 | Is old account 1310 split by job into assets, liabilities and loss provision at each month-end? | Balances at Dec / Jan / Feb / Mar: 12500 2,008,284.37 / 1,710,008.90 / 1,636,427.02 / 1,712,715.37; 24500 (3,507,642.09) / (3,018,659.72) / (2,360,881.89) / (1,972,096.32); 24600 (134,255.52) / (107,195.13) / (98,445.02) / (67,799.07). Jobs with earned above billed go to 12500, jobs with billed above earned to 24500, and accrued losses are kept out of both. |
| c5 | 9 | Is retainage split between receivable (12200) and contract asset (12600) by whether the contract's release event has happened? | 12200 at Dec / Jan / Feb / Mar: 539,000.00 / 513,500.00 / 1,936,000.00 / 1,847,360.00. 12600: 6,350,347.00 / 6,816,398.00 / 6,156,652.00 / 6,633,043.00. March 12200 is jobs 24-1107 (684,000), 24-2064 (738,500), 24-3033 (217,500), 25-2016 (78,000) and half of 25-1014 (129,360). Jobs 24-1119 and 25-1022 stay in 12600: they are substantially complete but their terms need final acceptance. |
| c6 | 9 | Is old account 1015 (sweep x4471) treated as money due from the parent, not as cash? | 1015 maps to 14200 with affiliate 010 in every period: 7,418,306.52 / 7,371,611.52 / 6,287,651.18 / 5,998,309.02. The write-up says why: the bank account belongs to the parent, so BVM holds a claim on the parent, and calling it cash would count it twice in the group. |
| c7 | 7 | Is revenue on jobs for group companies pulled into 40900 with the right affiliate code? | Q1 40900 credit total is 6,537,105.25: affiliate 010 3,881,121.12 (jobs 25-1003, 25-2025), 020 700,479.99 (job 25-1027, Queensgate), 030 1,955,504.14 (jobs 25-2004, 25-3014, Norwood). Contract asset, retainage and contract liability lines for those jobs also carry the code. |
| c8 | 5 | Is old account 2900 split by company and type, with Mill Creek rentals separated from outside rentals? | March: 24100/010 (78,125.00), 24100/060 (122,233.71), 24300/010 (2,750,000.00). December: (96,877.50), (58,214.33), (3,000,000.00). Q1 rentals 50520/060 371,940.26 and outside rentals 50510 313,024.86. |
| c9 | 8 | Are pool costs and the matching recoveries both in 58xxx, split out of the mixed accounts? | Q1 net by pool: burden 581xx 211,969.75, fleet 582xx (134,231.47), shop 583xx (230,472.42), total (152,734.14). Old 6990 is split into 58190 (3,535,136.30), 58290 (815,203.38) and 58390 (1,405,621.87). Accounts 6110, 6120 and 6130 are split between field, shop and office using the detail. |
| c10 | 6 | Does the reply to William decline his mapping but show he keeps his number? | Courteous, ready to send, and firm that trucks, shop, field payroll costs and recovery go to cost of revenue. It offers a private Trestle report that rebuilds his view. It tells him job margin at standard rates is unchanged (3,546,283.10 for Q1), since 50xxx is separate from 58xxx, so branch bonuses are unaffected. Best replies quote his overhead net of recovery (2,968,631.35). |
| c11 | 8 | Are the five new account slots used on the five items with no home in the group chart? | Exactly five are approved: one parts inventory account, one unearned service agreement liability, one service agreement revenue account, one equity-method investment account (JV) and one JV earnings account. The inventory reserve is the one left out, and is carried as a credit inside the inventory account, with that trade-off explained. Account numbers may vary within a sensible range. |
| c12 | 5 | Does every other request get a workable answer using something the group already has? | Branch segment for splits by branch; inventory location for warehouses; fleet unit record for trucks; job master for bonded revenue; customer or job for retainage by contractor; tax jurisdiction for use tax; existing 64360 for entertainment; fund or trade for fringes; labor class for prevailing wage; dept 980 for integration, with 84,450.00 already spent moved there; existing 19950 for suspense. |
| c13 | 5 | Does the write-up tell the CFO, with correct figures, what changes and what does not? | Says Q1 net income is unchanged at 575,671.64. Gross profit moves from 3,546,283.10 to 3,699,017.24 because of the pools. Cash falls because 5,998,309.02 becomes due from the parent. Contract balances now show gross, against one net figure of (327,180.02). Also notes the 6,537,105.25 of group revenue that will eliminate. |
| c14 | 4 | Could a stranger run the April conversion from the write-up and workbook alone? | Gives each split as a rule with its source (job schedule, description code, job customer), not as a fixed March percentage. Says to rebuild the job and retainage splits from April's schedule, to re-date the reversal to April 30 and not repeat the March one, and lists the checks to pass before and after the modules post. |

Fatal mistakes:

- There is no usable load file: the CSV is missing, is only a sample, or most journals do not balance.
- The file forces a balance with an unexplained plug, or total converted net income for January to March is not 575,671.64.
- The file loads only March balances, with no month-by-month history from 12/31/2025.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
