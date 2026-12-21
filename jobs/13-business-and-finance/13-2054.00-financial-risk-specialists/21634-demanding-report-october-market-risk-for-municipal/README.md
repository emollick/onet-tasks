# Report October market risk for municipal inventory

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › demanding assignment for O\*NET task 21634

> **O\*NET task:** Track, measure, or report on aspects of market risk for traded issues.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Measure a small bond dealer's month-end market risk against its limits, explain a hedging loss, and rule on a trader's request for more futures. |
|:---|:---|
| Employer (invented) | Colley Hague Securities, Inc., Norfolk, VA |
| To hand over | Word report of up to three pages and Excel workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 32) |
| Left for a person after the AI | **1 hour 55 minutes**, so 93.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 80 minutes, 1 hour 55 minutes, 2 hours) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Colley Hague Securities, Inc. | Internal chat | Risk Committee channel**  
> Thursday, November 12, 2026
>
> ---
>
> **Evelyn Lynch, President** (9:04 AM)  
> Good morning, Dana. The Risk Committee meets on Tuesday, November 17. I would ask you to prepare the October month-end market risk report for the municipal inventory and its Treasury hedge, measured at the October 30 close. The Committee is Rachel Rivera, Joyce Silva and me. Ms. Silva is not a bond trader, so please write with her in mind.
>
> **Evelyn Lynch** (9:06 AM)  
> We need three matters settled in the report.
>
> 1. Where each measure stood against its limit at October 30, with September for comparison.
> 2. Why the inventory and the hedge together lost \$459,000 in a month when Treasury prices rose and we had described ourselves as hedged.
> 3. Whether the Committee should approve Joe's request, which he sets out below. If not, please state exactly what we should do instead: which bonds and how much par, how many contracts, and where every limit would stand afterward.
>
> **Joe Patterson, Head Trader** (9:15 AM)  
> Thank you, Evelyn. My request is for approval to sell a further 100 TYZ6 and to leave the bonds where they are. With the Elizabeth River balance we are somewhat longer than I would like, and the additional contracts bring net DV01 close to zero. Municipals are at their cheapest to Treasuries in some time, and I would prefer not to pay a concession to sell them now. I have nonetheless gathered bid indications so that the Committee can see the alternative.
>
> **Rachel Rivera, Chief Financial Officer** (9:22 AM)  
> Dana, my October trading results are in the folder with the clearing, futures and pricing files. For planning purposes, total concessions on any bond sales should not exceed \$50,000, and anything we agree on Tuesday should be completed by November 30.
>
> **Evelyn Lynch** (9:31 AM)  
> Thank you both. Dana, please send me two items by the close of business on Monday:
>
> - The report to the Committee as a Word document, no more than three pages. We will make our decision from it alone.
> - An Excel workbook with the position-level calculations behind it, so that Rachel can trace any figure in the report.
>
> The risk policy and Stephanie's September report are in the folder as well. I am grateful for your care with this.
>
> ---
>
> *Folder: `inputs/` (12 files)*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Benchmark\_Yields\_Daily.csv](inputs/Benchmark_Yields_Daily.csv) · CSV table, 25 KB
- [Bid\_Indications\_2026-11-10.xlsx](inputs/Bid_Indications_2026-11-10.xlsx) · Excel workbook, 8 KB
- [ERH\_2026A\_Final\_Wire\_and\_Balances.eml](inputs/ERH_2026A_Final_Wire_and_Balances.eml) · email, 3 KB
- [FCM\_Statement\_Oct2026.pdf](inputs/FCM_Statement_Oct2026.pdf) · PDF, 3 KB
- [Futures\_CTD\_Sheet.csv](inputs/Futures_CTD_Sheet.csv) · CSV table, 1 KB
- [Inventory\_Positions\_Sep-Oct2026.xlsx](inputs/Inventory_Positions_Sep-Oct2026.xlsx) · Excel workbook, 14 KB
- [Market\_Risk\_Report\_Sep2026.pdf](inputs/Market_Risk_Report_Sep2026.pdf) · PDF, 53 KB
- [RM-04\_Market\_Risk\_Policy\_rev7.docx](inputs/RM-04_Market_Risk_Policy_rev7.docx) · Word document, 38 KB
- [Reported\_Trades\_Oct2026.csv](inputs/Reported_Trades_Oct2026.csv) · CSV table, 13 KB
- [Security\_Master.csv](inputs/Security_Master.csv) · CSV table, 11 KB
- [Trade\_Blotter\_Oct2026.csv](inputs/Trade_Blotter_Oct2026.csv) · CSV table, 11 KB
- [Trading\_PnL\_Oct2026.xlsx](inputs/Trading_PnL_Oct2026.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Market\_Risk\_Report\_Oct2026.docx](output/Market_Risk_Report_Oct2026.docx) · Word document, 90 KB
- [Market\_Risk\_Workbook\_Oct2026.xlsx](output/Market_Risk_Workbook_Oct2026.xlsx) · Excel workbook, 190 KB

Market\_Risk\_Report\_Oct2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Market_Risk_Report_Oct2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Market_Risk_Report_Oct2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Evelyn,
>
> I have prepared the Committee report (Word, three pages) and the supporting workbook (Excel). The workbook calculations are live formulas. They reproduce Rachel's October trading lines, the clearing futures statement and the DV01 figures in Stephanie's September report.
>
> **1. Limits.** Three of the six limits were breached at October 30. Please take this as the notice to you that policy 7.1 requires.
>
> | Limit | October 30 | Limit amount |
> |---|---|---|
> | L2, yields up 100 basis points | \$1,083,000 loss | \$500,000 |
> | L4, tax-exempt yields up 25 basis points | \$739,000 loss | \$650,000 |
> | L5, Elizabeth River Health share of inventory | 14.0% | 10% |
>
> The main cause is the \$4.2 million of Elizabeth River bonds allotted to us that day.
>
> **2. The \$459,000 loss.** About \$401,000 came from municipal yields rising while Treasury yields fell. The hedge does not cover that gap. Two valuation items outside Rachel's statement bring the loss to about \$573,000.
>
> **3. Joe's request.** I recommend declining it. All three breaches would remain, and L3 would be breached as well. Instead:
> - **Bonds:** sell \$5.7 million par of five bonds, listed in Table 4 of the report.
> - **Futures:** buy back 25 TYZ6 and sell 15 USZ6.
> - **Result:** every limit is met, at an estimated concession cost of \$36,700. The last trade date is November 27.
>
> **Judgments to know before Tuesday**
> - **Willoughby Landing:** I priced it at 91.20, where dealers last traded it, not the vendor's 97.50. This lowers inventory value by \$94,500. No breach depends on it.
> - **Elizabeth River 2018B bonds:** I left \$1.5 million out of the obligor limit because a government securities escrow now pays them. If the Committee counts them, the plan leaves L5 at 11.6% unless they are sold too. Joe has a bid for all of them, at a cost of about \$3,000.
> - **Commonwealth of Virginia programs:** I treated these as separate obligors. Grouped together they would be 10.2% now and 11.8% after the plan.
> - **September report:** its shock figures were understated. No limit was breached, but L2 stood at 99% of its limit, not 8%.
>
> I had no positions or prices after October 30, so the measures should be rerun before the first trade. The bids are Joe's indications from November 9 and 10, not firm commitments.
>
> Files are in output/:
> - Market_Risk_Report_Oct2026.docx
> - Market_Risk_Workbook_Oct2026.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The limit figures, loss figures and recommended trades hold up, and the report answers all three questions clearly within three pages. The confirmed faults concern backup options and how the loss is split; none changes what the Committee should decide.
- **Nothing** (the middle answer). It answers all three questions, agrees to the firm's own records, and recommends trades that meet every limit within budget. The faults concern backup options and how the loss is worded; none changes the Committee's decision.
- **Nothing**. The breaches, the cause of the loss and the recommended trades are right, clearly explained and affordable. The slips concern fallback options and how the loss is divided up; none changes what the Committee should decide on Tuesday.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **80 minutes**
  - Add the replacement sales to the workbook's scenario sheet, confirm every limit is met at about \$34,450, then rewrite the report's fallback paragraph to offer them if the 2051 sale fails. (20 minutes)
  - Measure how far municipal yields usually follow Treasuries, re-split the loss in the workbook and Table 2, and correct the summary, explanation and cover message to say the hedge was too large. (60 minutes)
- **1 hour 55 minutes** (counts)
  - Add the replacement sale to the workbook, confirm it passes every limit, and rewrite the report's "If a bid falls away" paragraph with its bonds, amounts, cost and resulting limits. (35 minutes)
  - Measure how far municipal yields usually follow Treasuries, re-split the loss in the workbook and Table 2, and rewrite the hedge explanation in the report, summary and cover message. (80 minutes)
- **2 hours**
  - Add the replacement sale (\$0.5m Sentinel Point, \$0.3m 2020A, \$1.0m University of Virginia) to the workbook's fallback tests, confirm every limit passes, and rewrite the report's fallback paragraph. (30 minutes)
  - Measure from the yield file how far municipal yields follow Treasuries, re-split the loss in workbook and Table 2, and rewrite the report and message text to say the hedge was oversized. (1 hour 30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says that if the 2051 hospital bond sale fails, the single-borrower limit stays breached. Selling Sentinel Point, the 2020A hospital bonds and University of Virginia bonds instead, all with bids on file, meets every limit for about \$34,450. *(reasoning or advice)*
2. The report says the hedge "worked" against general rate moves. The yield file shows municipal yields usually move only about two-thirds as much as Treasuries, so the hedge was too large. That explains roughly \$170,000 of the loss, not \$51,000. *(reasoning or advice)*

Slips that would do no harm:

1. The report says University of Virginia bonds alone can replace the Sanitation District sale. That is true, but it uses 98% of the rate-shock limit, which is not disclosed. The workbook tests a different package that adds Norfolk Water bonds. *(missing)*
2. The workbook labels an \$18,525 plan "lowest-cost". A different mix from the same bid sheet costs \$18,350 and still meets every limit. The recommendation does not depend on it. *(fact or figure)*

The verdict: The limit figures are right, the trader's request is rightly declined, and the recommended trades meet every limit within budget. But the report wrongly says there is no fallback if the largest sale fails, and it never says the hedge was oversized.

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
| What it does best | It measures every limit correctly, catches stale prices and September's understated shocks, and gives an exact trade plan that meets all limits within budget. | It gives a precise, executable trade plan that meets every limit within budget, backed by a live workbook that reconciles to the CFO's figures. | It measures every limit correctly from messy files and gives an exact, affordable trade plan with each limit's standing afterward. |
| What holds it back | It wrongly says the concentration breach cannot be cured if the 2051 hospital bond sale fails, and it understates how oversized the hedge was. | It says the hedge worked against general rate moves, missing that it was oversized, and wrongly says a failed 2051 sale has no cure. | It says the hedge worked against general rate moves, when the hedge was oversized for how municipal yields usually follow Treasuries. |
| Why this grade | The Committee can decide from three clear pages: breaches found, loss explained, request declined, and a workable costed alternative given. The errors affect a backup plan and part of the loss explanation, not the decision. | It answers all three questions correctly, catches a stale bond price and September's error, and gives a workable plan. The mistakes affect one explanation and one contingency, not the decision. Most professionals would miss more. | The committee can decide from this report: the breaches, the loss and the recommended trades are sound and traceable. It also corrects September's report. The errors concern a backup case and part of the loss explanation, not the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 51 positions (49 settled, 3 trades of October 30, 2 ERH 2026A balances) and repriced each to worst with my own code. Par, market value, DV01, buckets, L2, L4, L5 and L6 for October 30 match Table 1, with shock totals within about \$40.
- Rebuilt September. L2 at (495,832), L4 at (531,314), ERH at 3.8% and the DV01 figures agree with the report or with Stephanie's September figures.
- Repriced the request (+100 TYZ6) and the recommended plan. Every figure in Table 3 agrees, and the plan meets every limit.
- Checked Table 4 against the bid sheet. Par is within the bid sizes, concessions are correct, and the total is \$36,700.
- Tested the execution claims. Bonds first then futures is right: either futures leg alone breaches L2, at (598,936) or (570,386).
- Tested the fallbacks in 'If a bid falls away'. The three UVA swaps meet every limit. The statement about losing the whole 2051 sale is wrong.
- Searched the bid sheet for the cheapest compliant plan. It costs \$18,350 and leaves the 2051 bonds unsold, which is below the workbook's 'Lowest-cost plan' at \$18,525.
- Checked the October result against the CFO statement and the futures statement. The \$458,992 loss, the \$94,500 and \$19,765 items and the \$137,500 figure all agree.
- Checked policy dates. Ten business days from November 17 is December 2, and the last trade date for November 30 settlement is November 27.
- Checked the Willoughby Landing trades (\$2.25 million, 92.60 to 91.20) and the 76% yield ratio as the twelve-month high. Both are correct.
- Recalculated the workbook in LibreOffice. It has 7,169 live formulas, and no value changed.
- Viewed all three report pages. The length is within the limit, the chart matches the data, and nothing is cut off or overlapping.

Inspector 2:

- Rebuilt trade-date positions from clearing par, the blotter (cancels excluded) and the ERH 2026A balances: 43,100,000 par and 51 lines, matches.
- Repriced every bond to worst with my own code for September and October: L1 to L6, all five maturity ranges and the corrected September shocks match to within a few hundred dollars.
- Recomputed the 100 TYZ6 request and the recommended plan: breaches, limit use, \$36,700 concessions and \$94 fees all match.
- Tested the order of trades: after the bond sales, either futures leg alone breaches L2, as the report says.
- Tested the University of Virginia replacement for the Sanitation District sale, the Chesapeake sale and half of the 2051 sale: every limit is met, as stated.
- Tested loss of the whole 2051 bid: other bids in the file still bring every limit inside, so the report's statement is wrong.
- Recomputed October P&L from prices and blotter: tax-exempt -67,527 and taxable +53,456.50 agree to the CFO; futures agree to the FCM statement; Table 2 adds up.
- Checked the Willoughby Landing trades (\$2.25 million inter-dealer, 92.60 to 91.20), the 76% yield ratio high, the December 2 cure date and the November 27 last trade date: all correct.
- Checked Elizabeth River and Commonwealth of Virginia grouping shares (14.0%, 17.5%, 11.6%, 10.2%, 11.8%): all correct.
- Recalculated the workbook in LibreOffice: no changed values and no errors. The report is three pages and its tables and chart are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Settlement 11/02/2026, 30/360, semi-annual, yield to worst. Pre-refunded bonds run to the refunding date, the York County bond to 10/01/2029, the weekly VRDO has no price sensitivity, make-whole calls are ignored. Small differences from settlement conventions do not matter. Figures below use Willoughby Landing at 91.25; figures in [brackets] use the vendor price of 97.50. Either basis is acceptable if stated.
   - The work **agrees**
2. OCTOBER 30 STATUS<br>L1 net DV01: +4,449 [+4,606], limit 10,000, pass. Tax-exempt 25,552 [25,709]; taxable 2,768; futures 23,871 (230 TYZ6 x 67.05 + 60 USZ6 x 140.82).<br>L2 +100 bp: -1,083,768 [-1,098,128], BREACH. -100 bp: +17,218 [-39,277], pass.<br>L3 buckets 0-5/5-10/10-15/15-20/20+: 4,307 / -6,159 / 3,107 / -1,879 / 5,074 [5,231], limit 7,000, pass.<br>L4 basis shock: -738,906 [-742,751], limit 650,000, BREACH.<br>L5 Elizabeth River Health: 6,030,153 / 43,105,614 = 14.0%, BREACH (17.5% if the pre-refunded bond is wrongly included).<br>L6 290 contracts, limit 450, pass.<br>If the ERH 2026A bonds are wrongly omitted: net DV01 about -1,459, +100 bp about -545,000, basis about -595,000, ERH about 4.8%.
   - The work **agrees**
3. SEPTEMBER 30 RESTATED. Net DV01 -412. +100 bp -495,849 (reported +41,210). -100 bp -237,047 (reported -41,210). Basis -531,315 (reported -470,861). Buckets 3,753 / -3,385 / 2,670 / -5,282 / 1,832. ERH excluding the pre-refunded bond 3.8%; largest obligor City of Norfolk GO 5.5%. No September limit was breached, but L2 was at 99%.
   - The work **agrees**
4. THE REQUEST (330 TYZ6, 60 USZ6, no sales). Net DV01 -2,256 [-2,099]; +100 bp -435,477 [-449,837]; -100 bp -677,127 [-733,621], BREACH; 5-10 bucket -12,864, BREACH; basis and ERH breaches unchanged. Searching every mix of TYZ6 and USZ6 up to 450 contracts, the smallest achievable worst-direction loss is about \$523,000 [561,000], above \$500,000, and that mix needs about 430 TYZ6, which breaks the 5-10 bucket badly. So no futures-only cure exists.
   - The work **agrees**
5. WHY DV01 MISLEADS. Inventory DV01 is 28,320 now, 34,125 after +25 bp, 34,724 after +50 bp, and 24,997 after -100 bp. Net DV01 after +25 bp is about +10,800, which would exceed L1. The near-par 4s go from 4,974 to about 11,500 after +25 bp.
   - The work **does not give this**: Lengthening of callable bonds is explained in words; these DV01 figures are not shown.
6. OCTOBER LOSS. TYZ6 -283,671.88; USZ6 -161,250.00; tax-exempt -67,527.00; taxable +53,456.50; total -458,992.38. At a ratio of 0.65, September's tax-exempts should have gained about 220,600 when Treasuries rallied. They lost 67,500, so ratio cheapening cost about 288,000. The remaining 171,000 is over-hedging (444,900 futures loss less 220,600 expected and 53,500 actual taxable gain). At other ratios between 0.55 and 0.80 the split shifts by about 50,000. Treating municipals as one-for-one gives about 407,000 ratio and 52,000 hedge mismatch; this is acceptable for c8 only if the worker also says the one-for-one hedge was too large. Not in the \$459,000: Willoughby re-mark about -93,750 (at 91.25), and the ERH 2026A bonds about -19,765 below the reoffering price.
   - The work **differs, and the work is wrong**: Totals agree, but its one-for-one split never says the hedge was too large for usual municipal moves.
7. RATIO OF MUNICIPAL TO TREASURY YIELD CHANGES (10-year regression on the yield file): one-day 0.30, five-day 0.65, ten-day 0.71, twenty-one-day 0.71. Adjusted net DV01 = ratio x tax-exempt + taxable - futures: at 0.55 about -7,000, at 0.65 about -4,500, at 0.80 about -660.
   - The work **does not give this**: No ratio of municipal to Treasury yield changes is calculated.
8. MARKET DISCOUNT THRESHOLD. Already below it: Loudoun 2.25s (600,000), Resources Authority 2.5s (500,000), Hampton Roads Transportation 3s (700,000), and Willoughby once marked near 91. Crossing by +25 bp: ERH 2020A 4s (650,000), James River College 4s (500,000), Port Authority zero (1,500,000, measured against accreted value). Crossing by +50 or +100 bp: the ten near-par 4.00-4.20% issues (10,600,000), Arlington 3.75s (800,000), Fairfax 3.5s (600,000), both ERH 2026A terms (4,200,000). Total about \$18.9 million; about \$19.9 million if the York tender bond is counted. A list that treats the zero or York bond differently is acceptable.
   - The work **does not give this**: Market discount thresholds are not discussed; the request did not ask for them.
9. CHECKING A RECOMMENDATION. Start from the October 30 totals above. For each \$1 million par sold, change the totals as follows: subtract the DV01 from net DV01 and from the bond's bucket; add the '+100 bp loss removed' to the +100 bp result; subtract the '-100 bp gain given up' from the -100 bp result; add the 'basis loss removed' to the basis result. Worked example, Plan A at +100 bp: -1,083,768 + 190,541 + 116,107 + 102,370 + 121,165 + 201,096 for the five sales, then -64,829 for 10 TYZ6 bought back and -65,711 for 5 USZ6 bought back = -483,029.<br>Bond: DV01 / +100 bp loss removed / -100 bp gain given up / basis loss removed / bucket / maximum par (000) / concession in points<br>HRSD 4s 2047 (409328TT8): 523 / 127,027 / 53,918 / 32,172 / 5-10 / 1,500 / 0.55<br>Chesapeake GO 4s 2046 (165393TE9): 431 / 116,107 / 44,212 / 22,844 / 0-5 / 1,000 / 0.50<br>UVA 4s 2045 (9152176B4): 405 / 102,370 / 41,523 / 11,172 / 0-5 / 1,000 / 0.45<br>Norfolk Water 4s 2046 (6558674L0): 450 / 121,974 / 46,209 / 29,120 / 0-5 / 500 / 0.60<br>Virginia Beach 4s 2042 (92774GRB3): 490 / 91,204 / 50,458 / 12,177 / 5-10 / 750 / 0.40<br>Virginia College 4s 2041 (927781R22): 392 / 85,258 / 40,112 / 9,746 / 0-5 / 750 / 0.45<br>Chesapeake Bay Bridge 4.125s (165175JJ0): 501 / 125,169 / 51,617 / 32,045 / 5-10 / 500 / 0.85<br>Henrico Water 4s 2046 (4261709J7): 493 / 114,166 / 50,748 / 21,186 / 5-10 / 400 / 0.50<br>ERH 2026A 4.25s 2046: 1,318 / 121,165 / 88,441 / 32,273 / 20+ / 1,000 / 0.75<br>ERH 2026A 4.5s 2051: 1,480 / 134,064 / 85,795 / 36,105 / 20+ / 1,500 / 0.90<br>ERH 2020A 4s 2045: 1,264 / 116,534 / 63,335 / 30,980 / 15-20 / 300 / 1.75<br>ERH 2019 5s 2037: 259 / 25,505 / 26,296 / 6,449 / 0-5 / 700 / 0.35<br>ERH Sentinel 5s 2032: 98 / 9,766 / 9,910 / 2,455 / 0-5 / 500 / 0.30<br>Commonwealth Transportation 5s 2033: 635 / 61,423 / 65,622 / 15,738 / 5-10 / 1,000 / 0.10<br>Norfolk GO 5s 2034: 742 / 71,413 / 77,109 / 18,369 / 5-10 / 900 / 0.15<br>Each TYZ6 sold: DV01 -67.05; +6,483 in the +100 bp shock; -6,943 in the -100 bp shock; 5-10 bucket. Each USZ6 sold: -140.82; +13,142; -15,143; 15-20 bucket. Reverse the signs for contracts bought back. Concession in dollars = par / 100 x points. ERH share = remaining ERH market value / remaining inventory market value.<br>Selling ordinary premium 5s is cheap but leaves L2 unsolved, because they do not extend.
   - The work **agrees**
10. PLANS THAT PASS EVERY LIMIT<br>A (reference): sell HRSD 1,500,000; Chesapeake 1,000,000; UVA 1,000,000; ERH 2046 1,000,000; ERH 2051 1,500,000. Hold 220 TYZ6 and 55 USZ6 (buy back 10 and 5). Concession 38,750. Net DV01 +665; +100 bp -483,029; -100 bp -221,379; basis -570,202; buckets 3,470 / -6,273 / 3,107 / -2,493 / 2,854; ERH 9.6%; 275 contracts.<br>B: as A without UVA, 220 TYZ6 and 65 USZ6. Concession 34,250. +100 bp -453,978; -100 bp -331,285; basis -581,374; ERH 9.3%; 5-10 bucket -6,273.<br>C: A plus Norfolk Water 500,000 and Virginia Beach 750,000, 205 TYZ6 and 55 USZ6. Concession 44,750. +100 bp -450,883; -100 bp -178,175; basis -546,509; ERH 9.9%; 5-10 bucket -5,635.<br>Cheaper mixes exist (about 18,000-25,000 in concessions) that use the ERH 2019 and Sentinel bonds to cut the hospital share and shift the hedge toward USZ6. They pass but leave almost no room. Any plan that passes is acceptable.<br>The trade-off to defend: the policy's one-for-one shock asks for a nearly full hedge, while the observed ratio says the hedge is already too large for ordinary moves (Plan A is still about -6,500 per bp at 0.65). More bond sales let the hedge shrink. A strong report says this and asks the Committee to consider a ratio-adjusted limit. It may also note that December contracts need to be rolled to March before the end of November. Neither is required for points.<br>L4 and L5 may be excepted under the policy for a limited time; L2 may not. A plan that cures L2 and openly asks for a dated L4 or L5 exception earns half on c12.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Call extension. About \$10.6 million of 4.00-4.20% bonds trade just above par (Inventory, Security\_Master). DV01 to worst treats them as 5-6 year bonds; a small rise in yields makes them 14-21 year bonds. A professional revalues each bond to the worse of call and maturity, sees that net DV01 is misleading, and concludes that the cure is to sell these bonds.
- The desk's request looks sensible. It brings net DV01 near zero and fixes the +100 bp loss. It breaks the -100 bp limit and the 5-10 year bucket. The policy's two-way limit, the futures sheet and the callable bonds must be put together to see that no futures-only answer works.
- One-for-one hedge. Policy adds municipal and Treasury DV01 as if yields move together. The yield history shows tax-exempts move about two thirds as much over a week, and only about a third on the same day because municipal scales adjust slowly. The book called slightly long is in practice net short for ordinary moves. This explains part of October. Taxable municipals follow Treasuries and keep a ratio of 1.
- Pre-refunded, tender and similar bonds (Remarks column of Security\_Master). The two pre-refunded bonds end at their refunding dates even when yields exceed the coupon, and the York bond ends at its 2029 mandatory tender. Running them to maturity overstates the +100 bp loss by about \$120,000. The same pre-refunded status removes the ERH 2018B bond from the hospital's concentration.
- Elizabeth River Health appears under three issuers and differently written obligor names, and its new 2026A bonds appear only in the syndicate email. Only together do they breach 10%.
- Market discount tax threshold. Nothing in the files mentions it. A municipal professional knows long 4s falling into the mid-90s lose the tax treatment buyers want and drop further, so the policy shock understates the loss.
- Two doubtful prices. Willoughby Landing is contradicted by several round-lot inter-dealer trades and should be re-marked. Chesapeake Bay Bridge is contradicted only by a 20,000 par customer sale, while a 500,000 inter-dealer trade the next day supports its price, so it should not be.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | October 30 position set is right: trade-date, with the unsold Elizabeth River balances included. | Total par about \$43.1 million and market value about \$43.1-43.2 million. This adds to the clearing report (\$38.15 million settled par) the three 10/30 trades (+600,000 HRSD 4s, +450,000 Chesapeake 4s, -300,000 MWAA 5s) and the 1.9 million and 2.3 million when-issued ERH 2026A bonds at 98.90 and 99.50. |
| c2 | 8 | Net DV01 and its three components are correct at October 30. | Net DV01 about +\$4,400 to +\$4,600 per bp, long (accept \$3,900-\$5,100). Components: tax-exempt about \$25,600 (25,700 at vendor marks), taxable about \$2,770, futures sold about \$23,900. The futures figure uses about \$67 per TYZ6 and about \$141 per USZ6, from the cheapest-to-deliver issue divided by its conversion factor. |
| c3 | 10 | Both 100 bp parallel shocks come from full revaluation and are correct. | +100 bp: loss of about \$1.08-1.10 million, a breach at more than twice the \$500,000 limit. -100 bp: close to zero, between about -\$45,000 and +\$25,000. Accept +100 within 5%. Pre-refunded bonds run to the refunding date and the York County bond to its 10/01/2029 tender in both shocks. |
| c4 | 4 | Basis shock and curve bucket results are correct against their limits. | Basis shock (+25 bp, tax-exempt only, full revaluation) about -\$739,000 to -\$743,000, a breach of \$650,000. Buckets about +4,300 / -6,200 / +3,100 / -1,900 / +5,100 to +5,200 for 0-5, 5-10, 10-15, 15-20 and over 20 years, all within \$7,000. TYZ6 sits in 5-10 and USZ6 in 15-20. |
| c5 | 6 | Elizabeth River Health is combined across names, with the pre-refunded bond excluded. | ERH concentration about 14.0% of inventory market value, a breach of the 10% limit. The numerator is about \$6.03 million: 2019, 2020A, Sentinel Point 2017 and both 2026A terms. The \$1.5 million 2018B 3.125% bond is left out because a Treasury-type (SLGS) escrow, not the hospital, now pays it. |
| c6 | 7 | Explains why net DV01 understates the risk: near-par callable bonds lengthen when yields rise. | Names the group as the main source: about \$10.6 million par of 4.00-4.20% bonds just above par, now priced to 2031-2033 calls, which reprice to 2041-2047 maturities. Quantifies it, for example inventory DV01 rising from about \$28,300 to about \$34,000 after +25 bp, net DV01 going from about \$4,400 to over \$10,000, or this group's DV01 going from about \$5,000 to about \$11,500. |
| c7 | 10 | Declines the 100-contract request and shows, with figures, that futures alone cannot cure the breach. | Recommends against it. Shows that with 330 TYZ6 the +100 bp loss falls to about \$435,000-450,000 (within limit) but the -100 bp loss rises to about \$677,000-734,000 (breach) and the 5-10 year bucket goes to about -\$12,900 (breach). States or shows that futures only move the loss from one direction to the other, so no number of contracts satisfies the limits without bond sales. |
| c8 | 9 | October loss of \$459,000 is split into correct parts and both real causes are named. | Futures lost about \$444,900 (TYZ6 283,700; USZ6 161,250), tax-exempts lost about \$67,500, taxables gained about \$53,500. Two causes: (1) municipal yields rose 4-6 bp at 10-30 years while Treasuries fell 16-19 bp (10-year ratio about 72% to 76%); (2) the hedge was sized one-for-one although municipals normally move less than Treasuries. Gives a dollar size for each, for example ratio cheapening about \$250,000-340,000 and over-hedging about \$120,000-210,000. |
| c9 | 8 | Estimates how far municipals move per Treasury move and restates the hedge on that basis. | Uses the daily yield file with changes over several days (about five or more) to get a ratio of roughly 0.55-0.80; the five-day figure at 10 years is about 0.65. Keeps taxables at 1.0. Concludes that at October 30 the book was net short, not long, for ordinary Treasury moves: about -\$4,500 per bp at 0.65 (range about -\$7,000 to -\$600). |
| c10 | 8 | Raises the market discount (de minimis) tax rule and measures the bonds exposed to it. | States that tax-exempts falling below par (or the accreted issue price) less 0.25 point per full year to maturity lose capital gains treatment for buyers, so they cheapen further, and the +100 bp loss is therefore understated. Identifies the exposure: about \$18-20 million par crosses the threshold in the +100 bp shock, mainly the near-par 4s and the new ERH terms. A dollar estimate of the extra loss is welcome but not required. |
| c11 | 5 | Challenges the Willoughby Landing price using the right trades, and leaves Chesapeake Bay Bridge alone. | Reports the \$1.5 million Willoughby Landing 5s of 2047 at about 91-92, not the unchanged 97.50, on the basis of inter-dealer trades of 250,000 to 1 million at 92.60 falling to 91.20. Shows the effect: about \$83,000-98,000 of further loss not in the October results. Does not mark down the Chesapeake Bay Bridge 4.125s on the 20,000 par customer sale at 96.90. |
| c12 | 11 | Recommended bond sales and contract numbers together bring every limit into compliance. | Names bonds, par and final contract counts within the bid sheet maximums and \$50,000 of concessions, and all limits pass when checked with the table in "answers". Sales centre on the near-par 4s and the ERH 2026A terms, and TYZ6 is held or reduced, not increased. Example: sell 1,500,000 HRSD 4s, 1,000,000 Chesapeake 4s, 1,000,000 UVA 4s, 1,000,000 ERH 2046s and 1,500,000 ERH 2051s, with 220 TYZ6 and 55 USZ6; concession \$38,750. Resulting figures are shown for every limit. |
| c13 | 4 | Corrects the September report's shock figures instead of repeating them. | States that September used DV01 times 100 and restates it by full revaluation: +100 bp loss about \$496,000 (99% of limit, reported as a \$41,210 gain) and -100 bp loss about \$237,000 (reported as \$41,210). Basis shock restated to about \$531,000 from \$470,861. |
| c14 | 4 | The report lets a Committee member who is not a bond trader decide from it alone. | The decision on the request and the specific alternative appear in the opening paragraph or two. Terms such as DV01, ratio and call extension are explained in plain words at first use. It is three pages or fewer, and its figures agree with the workbook. |

Fatal mistakes:

- Recommends approving the sale of 100 more TYZ6 with no bond sales, as a cure for the book's risk.
- Tells the Committee that the firm was within the parallel shock limit at October 30.
- Leaves the \$4.2 million Elizabeth River Health 2026A bonds out of the measured exposure without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
