# Prepare the weekly bond inventory risk report

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › everyday assignment for O\*NET task 21634

> **O\*NET task:** Track, measure, or report on aspects of market risk for traded issues.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a small bond dealer's weekly market risk report, measuring interest rate and spread exposure, checking nine limits and explaining what changed since last week. |
|:---|:---|
| Employer (invented) | Tinker Creek Securities, Inc., Roanoke, VA |
| To hand over | Excel workbook with live formulas and a one-page PDF summary |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patricia Taylor <ptaylor@tinkercreeksec.com>  
> **To:** Dakota Yang <dyang@tinkercreeksec.com>  
> **Date:** Monday, April 20, 2026, 8:14 AM  
> **Subject:** Weekly inventory risk report, need it today
>
> Dakota,
>
> With Christine out until May you have the weekly inventory risk report. I need the one for Friday's close (April 17) by end of day. The Risk Committee meets at 9 tomorrow: Walter, Mason, Kathryn and me.
>
> Everything is in the folder. Julie dropped in the position file, the pricing and analytics file, the futures CTD sheet and the FCM statement, all as of Friday. The risk policy has the limits and the definitions. Last week's report is there for the layout and for the prior-week numbers. Walter's email on Franklin County is there too.
>
> Please send me two things:
>
> 1. The workbook (.xlsx), same pages as last week. Last week's went out as pasted values and Walter spent ten minutes asking where a number came from, so please build this one with live formulas that run back to the position and pricing data.
> 2. The Summary page as a one-page PDF. That goes in the committee packet.
>
> Keep the comments on the Summary short. What's over, by how much, what gets us back under, and what moved since last week. Mason bought a lot of bonds last week and will want to argue about it, so I'd like the bridge to be clear on what came from the desk and what came from the market.
>
> If we're over on anything, just say so. Mason and Kathryn decide what to sell or hedge, but they need the size in front of them.
>
> I'm in with the auditors until about 3. Just email it.
>
> Thanks,  
> Patricia
>
> Patricia Taylor  
> Chief Financial Officer, Tinker Creek Securities, Inc.  
> Roanoke, VA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EvalPricing\_Analytics\_2026-04-17.csv](inputs/EvalPricing_Analytics_2026-04-17.csv) · CSV table, 5 KB
- [FCM\_Statement\_F7-20418\_2026-04-17.pdf](inputs/FCM_Statement_F7-20418_2026-04-17.pdf) · PDF, 3 KB
- [FIN-07\_Inventory\_Market\_Risk\_Policy\_rev6.pdf](inputs/FIN-07_Inventory_Market_Risk_Policy_rev6.pdf) · PDF, 7 KB
- [Futures\_CTD\_2026-04-17.csv](inputs/Futures_CTD_2026-04-17.csv) · CSV table, 1 KB
- [Positions\_TD\_2026-04-17.csv](inputs/Positions_TD_2026-04-17.csv) · CSV table, 5 KB
- [RE\_Temporary\_issuer\_limit\_Franklin\_County.eml](inputs/RE_Temporary_issuer_limit_Franklin_County.eml) · email, 1 KB
- [Weekly\_Risk\_Report\_2026-04-10.xlsx](inputs/Weekly_Risk_Report_2026-04-10.xlsx) · Excel workbook, 21 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Risk\_Report\_Summary\_2026-04-17.pdf](output/Risk_Report_Summary_2026-04-17.pdf) · PDF, 45 KB
- [Weekly\_Risk\_Report\_2026-04-17.xlsx](output/Weekly_Risk_Report_2026-04-17.xlsx) · Excel workbook, 97 KB

Risk\_Report\_Summary\_2026-04-17.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Risk_Report_Summary_2026-04-17.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Patricia,
>
> The workbook and the one-page Summary PDF for Friday's close (April 17) are ready. We are over on three limits.
>
> | Limit | Current | Limit | Over by | Gets us back under |
> |---|---|---|---|---|
> | 4. Net DV01, 6.5–10 year bucket | \$5,738 | \$4,500 | \$1,238 | Sell about \$1.7mm par of Franklin County, or short 14 Ultra 10-Year futures |
> | 7. Little Stony (rated A) | \$1,593,295 | \$1,500,000 | \$93,295 | Sell \$100,000 par of the 2039s, or \$95,000 of the 2036s |
> | 9. Lots aged over 60 days | 15.85% | 15% | 0.85 points (\$194,434) | Sell about \$229,000 market value of aged lots |
>
> **What moved firm net DV01:** it rose \$1,971, from \$3,068 to \$5,040 against the \$6,000 limit (Amber).
>
> | Source | Change |
> |---|---|
> | Bonds bought | +\$3,375 |
> | Bonds sold | –\$651 |
> | 12 ten-year (TY) futures sold April 14 | –\$799 |
> | Market and analytics | +\$47 |
>
> Net of sales, the municipal desk added \$2,650 and the taxable desk added \$74. Franklin County alone was \$2,463.
>
> **Points likely to come up tomorrow**
> - **The TY hedge:** it lowered firm net DV01 but did nothing for the 6.5–10 year bucket. Under the policy, TY falls in the 3.5–6.5 bucket. Of the four eligible contracts, only the Ultra 10-Year counts in the bucket that is over. Fourteen contracts only just clears it, at 99.7% of the limit.
> - **Franklin County:** it is within the \$4.0mm temporary limit at 82.9%. That limit lapses after this Friday's close. Against the standing \$2.5mm we are \$815,928 over, so about \$825,000 par has to go by then. Futures don't help with that.
> - **The fixes interact:** if limits 4 and 7 are both fixed by selling, inventory shrinks and the aged sale needed rises from \$229,000 to about \$543,000.
> - **The aged breach is not from last week's buying:** two taxable desk lots, the FNMA pool and Bluefield Foods, passed 60 days.
>
> **About the workbook**
> - The seven pages follow last week's order, with live formulas back to the position and pricing data. Supporting tabs behind them hold the inputs, the breach sizing and the tie-out checks, which all pass.
> - On the Summary I added rows 7a and 7b, because the policy asks for both Franklin County figures.
> - The prior-week figure for limit 7 is Little Stony's own (\$900,228). Last week's highest issuer was Roanoke.
> - The numbers in the comments update with the data, but the wording around them is typed and needs rewriting each week.
> - The footer says "Prepared by D. Yang, Finance." Please change it if you want it to read differently.
>
> Dakota
>
> Files are in output/:
> - Weekly_Risk_Report_2026-04-17.xlsx
> - Risk_Report_Summary_2026-04-17.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main risk figures from the source files and they match. All three breaches are stated with their size and fix, the workbook runs on live formulas, and the one-page summary is ready for the committee.
- **Nothing** (counts). I recalculated the main figures from the source files and they match. All three limit breaches are named, sized and given a fix. The workbook uses live formulas, and the one-page summary is ready for the committee.
- **Nothing**. I recalculated the main figures from the source files and they match. All three breaches are stated with correct sizes to fix them, the workbook uses live formulas, and the one-page summary is ready for the committee.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report correctly flags all three breached limits, sizes the sale or hedge that cures each, and separates desk trades from market moves. Its live formulas trace back to the source data and recalculate cleanly, and no real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | All three breaches are correctly found and sized with workable fixes, and every number traces back by live formula to the source files. | All three breaches are correctly found and sized with workable fixes, and every figure traces by live formula to the position and pricing data. | Finds all three limit breaches, sizes each fix correctly, and shows how selling bonds to fix two of them makes the third harder. |
| What holds it back | The Summary comments run to seven dense, number-heavy notes when the CFO asked for them to be short. | The seven Summary comments are dense with numbers, though she asked for short ones, and the workbook carries eleven extra supporting tabs. | The Summary comments are dense for a request to keep them short, with seven number-packed paragraphs and some names typed inside formulas. |
| Why this grade | It catches all three limit breaches, says exactly what to sell or hedge, and separates the desk's trades from market moves. The figures check out and trace to source; most professionals would slip on a policy detail somewhere. | It catches all three limit breaches, sizes each fix correctly, warns about the temporary limit expiring Friday, and separates desk trades from market moves. Most professionals would slip on a policy detail or skip the cross-checks. | Figures follow the firm's policy and trace by live formula to the source files. Every breach has a workable fix, desk trades are separated from market moves, and the one-page PDF is ready for the committee. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main figures from the source files and they match. All three breaches are sized correctly, the bridge separates desk from market, and formulas are live. The two known wording slips change no number or decision.
- **Nothing** (counts). The main figures match a fresh calculation from the source files. All three breaches are stated with correct sizes and fixes, and the bridge separates desk from market. The two wording slips change no number or decision tomorrow.
- **Nothing**. Recalculating from the source files gave the same limits, breaches and main fix sizes. The one-page summary is clear and the bridge separates desk trades from market moves. The two wording slips change no figure or decision for tomorrow's meeting.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says the numbers in the Summary comments update with the data. Several are typed and stay fixed, including the \$725,000 and \$125,000 purchases, the \$750,000 limit and the 12 futures contracts. They are correct this week but must be retyped next week. *(fact or figure)*
2. The Bridge page heading says every listed trade is valued at this week's sensitivity per dollar of bonds. The two positions sold out completely, Henrico 2030 and FHLB 2027, correctly use last week's. The amounts are right; the heading is not. *(wording)*

The verdict: The report correctly identifies all three broken limits, sizes the fixes and separates desk trades from market moves, with live formulas back to the data. Only two small wording slips were found, and neither changes a figure the committee will use.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It finds all three breaches, sizes a workable fix for each, and shows how the fixes affect one another, with live formulas back to source data. | Every limit figure is right, traces back to source data by live formula, and each breach comes with a correctly sized sale or hedge. | It finds all three breaches, sizes correct fixes, and splits the week's risk change cleanly between desk trades and the market. |
| What holds it back | The Summary carries seven dense comments when short ones were asked for, and some figures in them are typed and need retyping each week. | The seven Summary comments are dense for a committee page, and some typed figures will not update next week despite the message saying they do. | The Summary carries seven dense comments when short ones were asked for, and some figures in them are typed, not live. |
| Why this grade | The figures are right, every breach is sized with a usable fix, and the change is split clearly between desk trades and the market. It avoids traps many would hit, and the slips are harmless. | My own recalculation matched the main limit figures. It finds all three breaches, sizes workable fixes, shows how those fixes interact, and separates desk trades from market moves. The remaining slips are trivial. | Every figure that matters is right and traces by formula to the source data. It catches traps many would miss, such as which futures actually help and the expiring Franklin County limit. Remaining slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all nine limits from the raw CSVs, FCM statement and policy in separate code: every Summary figure matches (firm net DV01 5,039.67; 6.5-10 bucket 5,737.51; spread DV01 12,644.92; long market value 22,960,918; BBB+/NR 2,042,251; aged 15.847%)
- Issuer page: 20 issuers, lower-of-two ratings, tiers, temporary and standing Franklin limits, and order all match my recalculation
- Aged and mark-watch lists: 9 lots over 60 days, 4 over 90, 3 more than 2 points below cost; ages, values and unrealized G/L agree
- Bridge rebuilt by CUSIP against last week's Detail: +3,374.63, -650.97, -799.08, +46.88; desk split of 2,650 and 74 agrees
- Breach sizes recalculated: \$1.7mm Franklin County or 14 TNM6, \$100,000 or \$95,000 Little Stony, \$229,000 aged, \$543,000 combined, \$825,000 Franklin at lapse; all correct
- Futures: contract counts, CTD DV01 / conversion factor and tenor buckets match the FCM statement and CTD sheet
- Input tabs compared cell by cell with the source CSVs and last week's Detail: no differences
- Full recalculation in LibreOffice: no errors, values unchanged; report pages are live formulas back to the inputs
- Changed lot sizes and the TY contract count and recalculated: table figures flowed through, but some figures inside the Summary comments did not
- PDF is one page, readable, and matches the workbook Summary; reviewed the rendered Summary, Issuers, Aged, Bridge, Detail and Breach sizing pages

Inspector 2:

- Rebuilt all nine limits from the position, pricing, CTD and FCM files in separate code: every current value, utilization and status on the Summary matches (e.g. firm net DV01 5,039.67; 6.5-10 bucket 5,737.51; spread DV01 12,644.92; inventory 22,960,918; aged 15.847%).
- Policy treatments checked: effective duration, tax-exempt ratios by bucket, MUTX taken at 100%, pool factors, no accrued on Franklin County, lower of two ratings, agencies exempt from limit 7, Treasuries out of spread DV01. All applied correctly.
- Issuers page: all 20 issuers match on rating, limit, market value and order. Franklin County is shown against both the temporary and the standing limit.
- Aged lots (9), lots over 90 days (4) and mark watch lots (3) recomputed lot by lot: all match.
- Bridge rebuilt by CUSIP under policy section 5: added +3,374.63, reduced -650.97, hedge -799.08, remainder +46.88, and the split by desk. All match.
- Breach sizes recomputed: \$1.68mm Franklin par rounded to \$1.7mm, 14 TNM6 leaves 4,487.69, Little Stony \$100,000 or \$95,000 par, aged \$228,746, or \$542,628 after both sales, Franklin \$825,000 par. All correct.
- Input tabs compared cell by cell with the three CSVs and last week's Detail page: no differences. FCM contracts and prices agree with the statement.
- Full recalculation in LibreOffice: no differences from the saved values and no error cells. The seven policy pages are in the required order with live formulas.
- Changed par and futures inputs and recalculated: the tables and bridge flow through and the checks flag a futures mismatch. Some figures in the Summary comments do not move.
- PDF is one letter page, readable, and matches the workbook Summary. Most workbook page images were viewed and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Firm net DV01 is \$5,040 Treasury-equivalent, 84.0% of the \$6,000 limit, Amber (prior week \$3,068). It is municipal desk \$7,307 (76.9% of \$9,500, Green) plus taxable desk \$3,519 (70.4% of \$5,000, Green), less Treasury shorts \$1,060 and futures \$4,726 (20 FV at \$43.20 and 58 TY at \$66.59, each CTD DV01 / conversion factor).
   - The work **agrees**
2. Net DV01 by tenor bucket: 0-1.5 \$0; 1.5-3.5 \$1,335; 3.5-6.5 -\$2,033; 6.5-10 \$5,738; 10+ \$0. The 6.5-10 bucket is Red at 127.5% of \$4,500, over by \$1,238. Selling 14 Ultra 10-Year (TN) contracts at \$89.27 cures it (13.86 rounded up; bucket goes to \$4,488, firm net to \$3,790), or selling roughly \$1.7mm par of the Franklin County bonds. FV and TY fall in the 3.5-6.5 bucket, so they do not cure it.
   - The work **agrees**
3. Issuer limit: Little Stony VA Regional Water & Sewer (rated A, two CUSIPs) is Red at \$1,593,295 against \$1,500,000, 106.2%, over by \$93,295. The cure is a sale of about \$95,000 to \$100,000 par. Franklin County is \$3,315,928: 82.9% of the \$4,000,000 temporary limit (Amber) and 132.6% of the standing \$2,500,000. About \$816,000 of market value must be sold before the temporary limit lapses after April 24. Allegheny Ridge Power is Amber at 83.6% of \$750,000.
   - The work **agrees**
4. Aged inventory over 60 days is \$3,638,572, 15.85% of long inventory, Red against 15% (prior week 10.8%), over by about \$194,000. Curing it by selling aged bonds takes about \$229,000 of market value, because the sale also shrinks total inventory. The FNMA pool (65 days) and Bluefield Foods (67 days) crossed 60 days this week.
   - The work **agrees**
5. Long inventory market value is \$22,960,918, 83.5% of \$27.5mm, Amber. Spread DV01 is \$12,645, 74.4% of \$17,000, Green. Inventory rated BBB+ or lower or NR is \$2,042,251, 90.8% of \$2.25mm, Amber. Mortgage pools are measured on factored face.
   - The work **agrees**
6. Bridge of firm net DV01: prior \$3,068; inventory added +\$3,375 (Franklin County +\$2,463, Little Stony 2039 +\$458, 3-year Treasury +\$280, Virginia College Building Authority +\$126, Allegheny Ridge +\$48); inventory reduced or sold -\$651 (Henrico -\$224, FHLB 2027 -\$170, Roanoke 2031 -\$91, Cardinal Mutual -\$84, Roanoke County EDA -\$82); hedges -\$799 (12 more TY sold); market and analytics +\$47; current \$5,040.
   - The work **agrees**
7. Lots over 90 days: Fort Lewis CDA 913 days, Lynchburg taxable 2032 148, Lakeshore Village 127, Mercer County WV 94 (new this week). Mark watch, more than 2 points below cost: Fort Lewis 5.09, FHLB callable 2035 2.63, Lynchburg 2032 2.45.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
