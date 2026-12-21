# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JMR\_evaluation\_paper.docx

[Open the file](output/JMR_evaluation_paper.docx) · Word document, 152 KB

Evaluation paper under Hedge Policy CM-04, Section 7

**To:** Madison Gutierrez, Chair, and members of the Hedge Committee **From:** Priya Fields, Capital Markets Analytics  
**Circulated:** August 14, 2026, for the meeting of August 20, 2026 **Data:** close of business August 7, 2026

#### 1. Recommendation

**Approve with limits, under policy 7.4(b).** JMR should carry about two-fifths of the jumbo hedge, with a **maximum of 280 contracts sold**. UMBS 5.5 TBA should carry the rest. The review date would be December 17, 2026.

- **It closes part of the gap we have been exposed to.** On the August 7 pipeline, the typical five-day miss falls from \$225,000 with TBA alone to \$157,000 with the mix, a reduction of 30%. The extra cost is about \$6,000 each time the full hedge is put on, rolled once and taken off.

- **It cannot be the whole hedge.** That would take 649 contracts, or 22% of all JMR contracts outstanding, and in a bad week could call for \$1.65 million of cash. Tests C (liquidity) and E (cash) both fail at that size.

- **The size of the market sets the maximum.** The tests allow 288 contracts. I have rounded down to 280 because the number outstanding changes daily. If 10% of average open interest falls below 280, that lower figure becomes the limit.

- **No trade can be placed yet.** We have no futures account. The conditions are in Section 7, and the earliest realistic start is the week of September 21.

#### 2. What JMR is and how it would protect the pipeline

Once we lock a loan for mandatory delivery, we lose value if jumbo rates rise before we sell it. We offset that by selling TBA, which gains when conforming rates rise. TBA does not respond to the gap between jumbo and conforming lock rates. Since January 2025 that gap has ranged from 0.08 of a percentage point below zero to 0.39 above.

A JMR futures contract is priced at 100 minus the national average jumbo lock rate, an index called LMJ30. At a rate of 6.45% the price is 93.55. If jumbo rates rise by 0.10, the price falls by 0.10 and **a seller gains \$500 per contract**. The gap is therefore inside the price. As with TBA, we can sell without owning what we sell. No loans are delivered: gains and losses are settled in cash every day. Each contract ends in a set month, so to hold a hedge longer we buy back the expiring month and sell a later one, which is called rolling.

The table applies two actual weeks to the August 7 pipeline. In the first, jumbo rates rose far more than conforming rates, the case TBA misses. In the second, both fell. JMR then loses money, as a hedge should, and that loss is paid in cash (Section 5).

| **\$ thousands**                   | **July 30 to August 6: jumbo up 0.21, conforming up 0.12** | **March 24 to 31: jumbo down 0.25, conforming down 0.28** |
|------------------------------------|------------------------------------------------------------|-----------------------------------------------------------|
| Change in value of the pipeline    | -983                                                       | +1,057                                                    |
| TBA alone (\$75 million sold)      | +539                                                       | -855                                                      |
| **Net result, TBA alone**          | **-444**                                                   | **+201**                                                  |
| Proposed: TBA (\$45 million sold)  | +323                                                       | -513                                                      |
| Proposed: JMR (280 contracts sold) | +389                                                       | -448                                                      |
| **Net result, proposed hedge**     | **-272**                                                   | **+96**                                                   |

#### 3. Test results

| **Test and standard**                                         | **JMR as whole hedge (649 contracts)** | **Proposed mix (280 contracts)** | **Result for the proposal** |
|---------------------------------------------------------------|----------------------------------------|----------------------------------|-----------------------------|
| **A. Effectiveness:** R-squared at least 0.80                 | 0.89, met                              | 0.89 (tested on JMR itself)      | Met                         |
| **B. Improvement:** residual risk at least 15% lower than TBA | 38% lower, met                         | 30% lower                        | Met                         |
| **C(i). Liquidity:** no more than 10% of open interest        | 22.5%, **not met**                     | 9.7%                             | Met                         |
| **C(ii). Liquidity:** closed in 5 days at 20% of daily volume | 8.6 days, **not met**                  | 3.7 days                         | Met                         |
| **D. Cost:** no more than 0.025 per 100 above TBA             | 0.018 above, met                       | 0.009 above                      | Met                         |
| **E. Cash:** no more than \$1,000,000                         | \$1,648,460, **not met**               | \$711,200                        | Met                         |

**Effectiveness and improvement.** The tests use all 139 five-day windows since launch on January 12. R-squared is the share of the variation in the pipeline’s value that the instrument explains: 89% for JMR and 72% for TBA. Residual risk measures what remains: it is the standard deviation of the part the hedge does not explain, called the typical miss in this paper. About two windows in three fall within it. With TBA alone, 21 of the 139 windows missed by more than \$300,000 in either direction. With the mix, 9 did.

(picture: Five-day hedge miss since launch at the August 7 pipeline: TBA alone swings further from zero than the proposed mix of TBA and 280 JMR contracts.)

What the hedge would have missed over each five-day window, at the August 7 pipeline. Dates are the last day of the window.

**Longer history (policy 7.2(e), for information only).** JMR is under twelve months old, so its index was also tested over our whole price history. The index explains our prices better than TBA does there too, with a typical miss 30% smaller.

| **Period and instrument**           | **Windows** | **R-squared** | **Hedge ratio** | **Residual risk per 100** |
|-------------------------------------|-------------|---------------|-----------------|---------------------------|
| Since launch, January 12, 2026: JMR | 139         | 0.893         | 4.945           | 0.213                     |
| Since launch: TBA                   | 139         | 0.723         | 1.149           | 0.343                     |
| Since launch: proposed mix          | 139         | 0.865         | see Section 4   | 0.239                     |
| Since January 2, 2025: LMJ30 index  | 394         | 0.899         | 5.210           | 0.235                     |
| Since January 2, 2025: TBA          | 394         | 0.792         | 1.084           | 0.338                     |

**Liquidity.** Over the latest 20 business days, an average of 2,890 contracts were outstanding (open interest) and 379 traded each day. Open interest allows 288 contracts, volume 379 and cash 393, so open interest sets the maximum.

**Cost.** Per 100 of hedged par, JMR costs 0.058 and TBA 0.040. Each figure is the hedge ratio times the sum of the bid-offer gap, half the roll gap and fees: 4.945 × 0.0118 for JMR and 1.149 × 0.0352 for TBA. The JMR result depends on a narrow gap between bid and offer, which averaged 0.0078. Above 0.0092, less than one price step wider, JMR as the whole hedge would fail Test D.

#### 4. Position and trades at the August 7 pipeline

Hedged par is **\$65.6 million**: 48 mandatory 30-year fixed loans totaling \$75.2 million, reduced for expected fallout. The other \$27.8 million of the pipeline is for best-efforts delivery and is not hedged.

| **Instrument**                   | **Now**           | **Proposed**      | **Trade**                 |
|----------------------------------|-------------------|-------------------|---------------------------|
| JMR, September contract (JMRU26) | None              | 280 sold          | **Sell 280 contracts**    |
| UMBS 30 5.5 TBA, September       | \$69 million sold | \$45 million sold | **Buy back \$24 million** |

**Execution.** Trade over four days: sell 70 JMR a day, in orders of no more than 50, then buy back \$6 million of TBA. Selling JMR first avoids being under-hedged. The September contract would be rolled into October by August 26, to stay at least 21 days from its last trading day.

**Resizing.** TBA sold equals 1.149 times hedged par, less about \$107,000 for each JMR contract. The 280 maximum does not rise with the pipeline. If hedged par falls below about \$35 million, the best-fitting JMR position is smaller than 280.

**These trades illustrate the August 7 position.** By the time an account is open, the contract will be October, or November from October 1. The sizes will be recalculated on the day.

**A point for the desk now.** With TBA alone, the measured ratios call for \$71 million to \$75 million sold, against \$69 million today. This should be reviewed whether or not JMR is approved.

#### 5. Cash requirement

JMR needs cash in two forms. **Initial margin** is a deposit, returned when the position closes. **Variation margin** is each day’s loss, called in the morning and wired by 8:30 a.m. PT the same day. Both must be met before the loans are sold.

| **At 280 contracts**                      | **Cash**      | **Basis**                                                 |
|-------------------------------------------|---------------|-----------------------------------------------------------|
| Initial margin                            | \$263,200     | \$940 per contract, before the first trade                |
| Worst five-day call since launch          | \$448,000     | Price up 0.32, March 24 to 31, 2026                       |
| **Test E total**                          | **\$711,200** | **\$288,800 under the \$1,000,000 limit**                 |
| Largest single wire since launch          | \$290,500     | Price up 0.2075, January 13 to 14, 2026                   |
| Stress beyond Test E, with initial margin | \$1,099,000   | LMJ30 down 0.597 in ten business days to January 29, 2025 |

- **Cash goes out when rates fall.** The loans gain value at the same time, but we receive that gain only when they are sold. We hold a hedge for about 38 days, so this is mainly a timing gap, not a loss.

- **Test E covers five days, and the hedge lasts longer.** A repeat of January 2025 would take the requirement above \$1 million. I recommend that **\$1.1 million be available for same-day wires**, and that the desk stop adding and report to the Chair if cash posted reaches \$800,000.

- **Margin can change on one day’s notice.** Each \$100 rise per contract adds \$28,000. JMR margin is not reduced for our TBA position. Our TBA margin terms were not in the papers I had, so the table covers JMR only.

#### 6. Risks that remain

- **The hedge will still miss.** The worst five-day loss left uncovered would have been \$438,000, against \$684,000 with TBA alone.

- **The history is short.** The 139 windows overlap and equal about 28 separate weeks. Tested without overlap, the improvement was 28% to 32%. However, the JMR ratio rose from 4.6 in the first half to 5.2 in the second, so it should be refitted monthly.

- **The market is thin, and growth has paused.** Open interest was 2,830 on June 30 and 2,869 on August 7. Our 280 contracts would be 20% of the September contract’s total, and the October contract, probably our first, held only 492. Two market makers must quote prices, but only for 25 contracts at a time, and their program ends December 31.

- **The index is not our pipeline.** California is 73% of our hedged par and 31% of the index; Arizona is 20% against 3%. A local change in pricing, or by one of our three investors, would not be covered.

- **JMR does not track well day to day.** The index blends two days of locks, and one-day R-squared is 0.76. Results should be judged by the week.

#### 7. What must be in place before the first trade

| **Condition**                                                                                                                       | **Proposed lead**          | **Timing**                                           |
|-------------------------------------------------------------------------------------------------------------------------------------|----------------------------|------------------------------------------------------|
| Board resolution, customer agreement and hedge exemption letter accepted by Harborline; account open                                | Noah Peterson              | Package by August 28; three to four weeks after that |
| \$1.1 million available, and a tested same-day wire with named backups                                                              | Anita Webb                 | Before the account opens                             |
| JMR loaded and tested in the risk system. No trading from a spreadsheet                                                             | Capital Markets Analytics  | Vendor release September 12                          |
| Written procedure for sizing, rolling, daily limit checks and reporting. Positions of 100 or more are reportable: confirm who files | Trading desk and Analytics | September 18                                         |
| Tests A to E rerun on current data and still met                                                                                    | Capital Markets Analytics  | Week of first trade                                  |

#### 8. Review

The review on **December 17** falls before the market-maker program ends and after about three months of use. It would be brought forward if open interest falls below 1,270 (10% of that is too few contracts to pass Test B), if the average bid-offer gap exceeds 0.0092, or if the market makers withdraw.

**To raise the maximum to 393 contracts**, average open interest would need to reach 3,930, the market-maker program would need to be renewed, and our own results would need to show at least the 15% improvement. Test E stops the position at 393. **Beyond that**, the Committee would also have to raise the cash limit. The best-fitting mix today, ignoring limits, is about 530 contracts with \$19 million of TBA. It would need open interest of 5,300 and \$1.35 million of cash.

Supporting figures: JMR_evaluation_workbook.xlsx. Its Paper_map sheet gives the source cell for each figure.

## JMR\_evaluation\_workbook.xlsx

[Open the file](output/JMR_evaluation_workbook.xlsx) · Excel workbook, 198 KB

**Sheet: Summary**

| LFX Jumbo Mortgage Rate futures (JMR): evaluation under Hedge Policy CM-04 Section 7 |   |   |   |   |   |
|---|---|---|---|---|---|
| As of close of business 08/07/2026. Every figure on this sheet is a live formula. |   |   |   |   |   |
| Recommendation |   |   |   |   |   |
| Approve with limits (policy 7.4(b)): maximum 280 contracts sold, with the rest of the hedge in UMBS 5.5 TBA. |   |   |   |   |   |
| The tests allow up to 288 contracts; open interest sets that limit. As the whole hedge (649 contracts) JMR fails Tests C and E. |   |   |   |   |   |
| Test results |   |   |   |   |   |
| Test | Standard | JMR as whole hedge | Result | Proposed size | Result |
| A. Effectiveness: R-squared, at least | 0.8 | 0.8927 | PASS |   | as whole hedge |
| B. Improvement: reduction in residual risk, at least | 0.15 | 0.3777 | PASS | 0.3032 | PASS |
| C(i). Share of open interest, no more than | 0.1 | 0.2246 | FAIL | 0.0969 | PASS |
| C(ii). Days to close at 20% of volume, no more than | 5 | 8.562 | FAIL | 3.6939 | PASS |
| D. Extra cost per 100, no more than | 0.025 | 0.0179 | PASS | 0.009 | PASS |
| E. Cash, no more than | 1000000 | 1648460 | FAIL | 711200 | PASS |
| Position at August 7 |   |   |   |   |   |
|   | Now | Proposed | Trade |   |   |
| Hedged par (\$) | 65609310 | 65609310 |   |   |   |
| JMR contracts (negative = short) | 0 | -280 | Sell 280 JMRU26 |   |   |
| UMBS 5.5 TBA, \$ face (negative = short) | -69000000 | -45000000 | Buy back \$24 million UMBS 5.5, September |   |   |
| What it does |   |   |   |   |   |
|   | TBA alone | Proposed | JMR whole |   |   |
| Residual risk over five days, per 100 | 0.3428 | 0.2389 | 0.2134 |   |   |
| Residual risk over five days at August 7 (\$) | 224941 | 156741 | 139985 |   |   |
| Cost per 100 of hedged par | 0.0404 | 0.0494 | 0.0583 |   |   |
| Cost of one 38-day hold at August 7 (\$) | 26493.2 | 32428.1 | 38240.9 |   |   |
| Integrity checks |   |   |   |   |   |
| Check | Calculated | Expected | Result |   |   |
| Pipeline total against the lock report | 103084000 | 103084000 | PASS |   |   |
| Number of five-day windows (144 trading days less 5) | 139 | 139 | PASS |   |   |
| Window prices missing (zero) | 0 | 0 | PASS |   |   |
| Last-20-day bids or offers missing in the 7.2(b) month | 0 | 0 | PASS |   |   |
| Combined residual risk: regression against closed form (Sizing) | 0.2389 | 0.2389 | PASS |   |   |
| Open interest at June 30 against the guide | 2830 | 2830 | PASS |   |   |
| Average volume in June against the guide | 338 | 338 | PASS |   |   |
| Contracts whose expiry disagrees between guide and file | 0 | 0 | PASS |   |   |
| Net TBA against the hedge report (\$ short) | 69000000 | 69000000 | PASS |   |   |

**Sheet: Paper\_map**

| Where each figure in the paper comes from |   |   |   |
|---|---|---|---|
| Policy 7.5(b). Values are live links, shown to the precision of the source cell. |   |   |   |
| Paper section | Figure | Value | Source cell |
| 1 | Proposed maximum (contracts) | 280 | Inputs!B5 |
| 1 | Most contracts the tests allow | 288 | Tests!C26 |
| 1 | Residual risk, five days, TBA alone (\$) | 224941 | Tests!C10 |
| 1 | Residual risk, five days, proposed hedge (\$) | 156741 | Tests!D10 |
| 1 | Reduction in residual risk, proposed | 0.3032 | Tests!D11 |
| 1 | JMR share of the hedge | 0.4315 | Sizing!I10 |
| 2 | Two actual weeks: left over, TBA alone, jumbo jump (\$) | -444421 | Position!B27:C38 |
| 2 | Two actual weeks: left over, proposed, jumbo jump (\$) | -271546 | Position!B27:C38 |
| 2 | Two actual weeks: left over, TBA alone, rates fell (\$) | 201497 | Position!B27:C38 |
| 2 | Two actual weeks: left over, proposed, rates fell (\$) | 95684.7 | Position!B27:C38 |
| 2 | Jumbo less conforming rate: lowest, percentage points | -0.077 | Index\_7\_2e!L28 |
| 2 | Jumbo less conforming rate: highest, percentage points | 0.386 | Index\_7\_2e!L29 |
| 3 | Test A: R-squared, JMR | 0.8927 | Tests!B6 |
| 3 | R-squared, TBA | 0.723 | Tests!C6 |
| 3 | Hedge ratio, JMR | 4.9453 | Tests!B7 |
| 3 | Hedge ratio, TBA | 1.1486 | Tests!C7 |
| 3 | Residual risk per 100, JMR | 0.2134 | Tests!B9 |
| 3 | Residual risk per 100, TBA | 0.3428 | Tests!C9 |
| 3 | Residual risk per 100, proposed | 0.2389 | Tests!D9 |
| 3 | Test B, JMR as whole hedge | 0.3777 | Tests!B11 |
| 3 | JMR contracts as whole hedge | 649 | Tests!B14 |
| 3 | Average open interest, latest 20 days | 2889.95 | Liquidity\_Cost!D26 |
| 3 | Average daily volume, latest 20 days | 379 | Liquidity\_Cost!C26 |
| 3 | Volume-based maximum (contracts) | 379 | Tests!C23 |
| 3 | Cash-based maximum (contracts) | 393 | Tests!C25 |
| 3 | Days to close: whole hedge | 8.562 | Tests!D23 |
| 3 | Days to close: proposed | 3.6939 | Tests!E23 |
| 3 | Average closing width, 7.2(b) month | 0.0077 | Liquidity\_Cost!K26 |
| 3 | Cost per 100: JMR | 0.0583 | Tests!B35 |
| 3 | Cost per 100: TBA | 0.0404 | Tests!C35 |
| 3 | Cost per 100: proposed | 0.0494 | Tests!D35 |
| 3 | Test D: extra cost, JMR as whole hedge | 0.0179 | Tests!B36 |
| 3 | Test D: extra cost, proposed | 0.009 | Tests!D36 |
| 3 | Extra cost of one hold, proposed (\$) | 5934.93 | Tests!C37:D37 |
| 3 | Width at which Test D would fail | 0.0092 | Tests!B38 |
| 3 | Windows missing by more than \$300,000: TBA alone | 21 | Tests!C17 |
| 3 | Windows missing by more than \$300,000: proposed | 9 | Tests!D17 |
| 3 | 7.2(e): R-squared, LMJ30 | 0.8991 | Index\_7\_2e!L7 |
| 3 | 7.2(e): R-squared, TBA | 0.7921 | Index\_7\_2e!M7 |
| 3 | 7.2(e): hedge ratio, LMJ30 | 5.2096 | Index\_7\_2e!L8 |
| 3 | 7.2(e): hedge ratio, TBA | 1.0836 | Index\_7\_2e!M8 |
| 3 | 7.2(e): residual risk, LMJ30 | 0.2352 | Index\_7\_2e!L9 |
| 3 | 7.2(e): residual risk, TBA | 0.3376 | Index\_7\_2e!M9 |
| 3 | 7.2(e): windows | 394 | Index\_7\_2e!L11 |
| 3 | Share of windows within the typical miss, proposed | 0.705 | Tests!D19 |
| 3 | Reduction in residual risk, LMJ30 against TBA, whole history | 0.3034 | Index\_7\_2e!L10 |
| 4 | Hedged par (\$) | 65609310 | Pipeline!S71 |
| 4 | Loans in hedged par | 48 | Pipeline!Q71 |
| 4 | Loan amount of those loans (\$) | 75249500 | Pipeline!V23 |
| 4 | TBA alone at the policy ratio (\$) | 75,358,345.81 | Tests!C15 |
| 4 | TBA alone at the ratio from the full price history (\$) | 71,094,743.26 | Index\_7\_2e!M8 |
| 4 | Best-efforts loans left out (\$) | 27834500 | Pipeline!V21:V22 |
| 4 | TBA short after the trades (\$) | 45000000 | Position!D7 |
| 4 | TBA to buy back (\$) | 24000000 | Position!E7 |
| 4 | TBA replaced by one contract (\$) | 107332 | Sizing!I9 |
| 4 | Best mix without limits: contracts | 530 | Sizing!I5 |
| 4 | Best mix without limits: TBA (\$) | 18,522,022.59 | Sizing!I6 |

… (29 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Blue on cream = typed input, with its source. Everything else in the workbook is calculated. Change the proposed position in B5 to test another size. |   |   |
| Decision variable |   |   |
| Proposed JMR position (contracts sold) | 280 | Judgment. Rounded down from the 288 the tests allow (Tests sheet), to leave room for daily moves in open interest. |
| Contract and clearing terms |   |   |
| Contract value, \$ per 1.00 index point | 5000 | LFX product guide, page 1 |
| Initial margin, \$ per contract | 940 | N. Peterson email, 08/06/2026 |
| Maintenance margin, \$ per contract | 855 | N. Peterson email, 08/06/2026 |
| All-in commission and fees, \$ per contract per side | 1.92 | N. Peterson email: 1.10 + 0.75 + 0.07 |
| JMR calendar-spread width, index points | 0.005 | N. Peterson email: two ticks in the first three months |
| Sides traded: entry, two for the roll, exit | 4 | N. Peterson email: one roll over the 38-day hold; a calendar spread counts as two sides |
| Largest order worked at one time, contracts | 50 | N. Peterson email |
| TBA costs |   |   |
| UMBS 5.5 bid-offer width, points | 0.0312 | N. Peterson email: 1/32 |
| Dollar-roll width, points | 0.0078 | N. Peterson email: one quarter of 1/32 |
| TBA rounding, \$ face | 1000000 | Assumption: trades are in \$1 million multiples, as in the open position |
| Average holding period, calendar days | 38 | N. Peterson email |
| Policy standards (CM-04 Section 7) |   |   |
| Minimum days from start of window to last trading day | 21 | 7.2(b) |
| Test A: minimum R-squared | 0.8 | 7.3 |
| Test B: minimum reduction in residual risk | 0.15 | 7.3 |
| Test C(i): maximum share of open interest | 0.1 | 7.3 |
| Test C(ii): maximum share of daily volume | 0.2 | 7.3 |
| Test C(ii): business days to close | 5 | 7.3 |
| Test D: maximum extra cost per 100 of hedged par | 0.025 | 7.3 |
| Test E: maximum cash | 1000000 | 7.3 |
| Assumptions and reading notes |   |   |
| - Residual risk is the sample standard deviation (n-1) of the regression residuals, as policy 7.2(c) is worded. Using n-2 raises both instruments by the same 0.4% and changes no test. |   |   |
| - Test C maximum is taken as the largest whole number of contracts satisfying the standard. |   |   |
| - Test E variation cash is the full price move times \$5,000. The small amount a price move can consume between initial and maintenance margin before a call is ignored, which overstates cash slightly. |   |   |
| - Test E worst move is the largest rise in the JMR price, because the hedge is a short position. |   |   |
| - Test D is applied to the whole hedge at the 7.2(c) ratio, as the policy says. The cost of the combined hedge is also shown for information. |   |   |
| - J15F and J76A loans are not 30-year fixed and are all best efforts. Six J30F loans are also best efforts. None of these is in hedged par. |   |   |
| - The August 7 values of LMJ30 and the conforming index are used as given, although the file was refreshed on August 7 and LockMetrics publishes the next business morning. They touch only the last of the 394 windows under 7.2(e) and the last point of the spread range; no test uses them. |   |   |
| - Dollar results at the August 7 pipeline apply past percentage changes to today's hedged par. They are not a record of what the desk earned. |   |   |

**Sheet: Tests**

| Tests A to E (policy 7.2 and 7.3) |   |   |   |   |   |
|---|---|---|---|---|---|
| Regressions: change in value of the pipeline (composite, per 100) on change in instrument price; OLS with intercept; overlapping five-business-day windows since launch. |   |   |   |   |   |
| Regression (139 windows) | JMR as whole hedge | UMBS 5.5 TBA alone | Combined at proposed size |   |   |
| R-squared against change in composite | 0.8927 | 0.723 | 0.8655 |   |   |
| Hedge ratio: slope (for combined, the TBA slope after the JMR leg) | 4.9453 | 1.1486 | 0.6905 |   |   |
| Intercept | -0.0188 | -0.0019 | -0.008 |   |   |
| Residual risk: standard deviation of residuals, per 100 of hedged par | 0.2134 | 0.3428 | 0.2389 |   |   |
| Residual risk at August 7 hedged par (\$) | 139985 | 224941 | 156741 |   |   |
| Reduction in residual risk against TBA alone | 0.3777 |   | 0.3032 |   |   |
| Number of windows | 139 | 139 | 139 |   |   |
| JMR index points held per 100 of hedged par | 4.9453 |   | 2.1338 |   |   |
| JMR contracts at August 7 hedged par | 649 |   | 280 |   |   |
| TBA short, \$ face at August 7 hedged par (unrounded) |   | 75,358,345.81 | 45,305,451.77 |   |   |
| Unhedged: standard deviation of five-day change, per 100 and \$ |   | 0.6514 | 427356 |   |   |
| Five-day windows with a miss above \$300,000 | 4 | 21 | 9 |   |   |
| Largest five-day miss against us (\$) | -349459 | -684330 | -437779 |   |   |
| Share of windows within one standard deviation | 0.6763 | 0.6978 | 0.705 |   |   |
| Liquidity (Test C) and cash (Test E) |   |   |   |   |   |
| Item | Value | Largest position allowed | Whole hedge | Proposed |   |
| Average open interest, latest 20 business days | 2889.95 | 288 | 0.2246 | 0.0969 |   |
| Average daily volume, latest 20 business days; days to close at the volume limit | 379 | 379 | 8.562 | 3.6939 |   |
| Worst five-day rise in JMR price, index points | 0.32 |   |   |   |   |
| Cash per contract: initial margin plus worst five-day call | 2540 | 393 | 1648460 | 711200 |   |
| Largest position allowed by C and E together |   | 288 |   |   | Open interest sets the limit |
| Cost of the hedge per 100 of hedged par (Test D) |   |   |   |   |   |
| Item | JMR as whole hedge | UMBS 5.5 TBA alone | Combined at proposed size |   |   |
| Bid-offer width, entry and exit together | 0.0077 | 0.0312 |   |   |   |
| Half the calendar-spread or dollar-roll width, one roll | 0.0025 | 0.0039 |   |   |   |
| Fees, as index points (four sides) | 0.0015 | 0 |   |   |   |
| Cost per unit of instrument | 0.0118 | 0.0352 |   |   |   |
| Units per 100 of hedged par (hedge ratio) | 4.9453 | 1.1486 |   |   |   |
| Cost per 100 of hedged par | 0.0583 | 0.0404 | 0.0494 |   |   |
| Above TBA alone | 0.0179 |   | 0.009 |   |   |
| Cost at August 7 hedged par (\$, one 38-day hold) | 38240.9 | 26493.2 | 32428.1 |   |   |
| JMR closing width at which Test D would fail | 0.0092 |   |   |   |   |
| Results |   |   |   |   |   |
| Test | Standard | JMR as whole hedge | Result | Proposed size | Result |
| A. Effectiveness: R-squared, at least | 0.8 | 0.8927 | PASS |   | as whole hedge |
| B. Improvement: reduction in residual risk, at least | 0.15 | 0.3777 | PASS | 0.3032 | PASS |
| C(i). Share of open interest, no more than | 0.1 | 0.2246 | FAIL | 0.0969 | PASS |
| C(ii). Days to close at 20% of volume, no more than | 5 | 8.562 | FAIL | 3.6939 | PASS |
| D. Extra cost per 100, no more than | 0.025 | 0.0179 | PASS | 0.009 | PASS |
| E. Cash, no more than | 1000000 | 1648460 | FAIL | 711200 | PASS |

**Sheet: Sizing**

| How much of the hedge should JMR carry? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row fixes the JMR position and refits TBA to what remains, at the 08/07/2026 hedged par. |   |   |   |   |   |   |   |   |   |   |   |
| Building blocks (sample variances and covariances of five-day changes) |   |   |   |   |   |   |   |   |   |   |   |
| A: variance of composite left after TBA |   | 0.1175 |   | Best mix with no limits: JMR contracts |   |   |   | 530 |   |   |   |
| B: covariance left after TBA, composite with JMR |   | 0.0193 |   | Best mix with no limits: TBA short (\$) |   |   |   | 18,522,022.59 |   |   |   |
| C: variance of JMR left after TBA |   | 0.0048 |   | Fewest contracts that pass Test B |   |   |   | 127 |   |   |   |
| JMR slope on TBA |   | 0.2147 |   | Open interest at which the 10% limit equals that number |   |   |   | 1270 |   |   |   |
| Covariance JMR, TBA |   | 0.0499 |   | TBA replaced by one JMR contract (\$ face) |   |   |   | 107332 |   |   |   |
| Covariance composite, TBA |   | 0.267 |   | JMR share of the price sensitivity, proposed |   |   |   | 0.4315 |   |   |   |
| Variance TBA |   | 0.2325 |   | Hedged par at which the best mix is the proposed number |   |   |   | 34,691,717.02 |   |   |   |
| JMR contracts sold | JMR points per 100 | TBA slope refitted | TBA short (\$ millions) | Residual risk per 100 | Residual risk (\$) | Reduction vs TBA alone | Share of open interest | Cash, Test E (\$) | Extra cost per 100 | All limits met? |   |
| 0 | 0 | 1.1486 | 75.3583 | 0.3428 | 224941 | 0 | 0 | 0 | 0 | no |   |
| 50 | 0.381 | 1.0668 | 69.9918 | 0.3218 | 211135 | 0.0614 | 0.0173 | 127000 | 0.0016 | no |   |
| 100 | 0.7621 | 0.985 | 64.6252 | 0.3016 | 197873 | 0.1203 | 0.0346 | 254000 | 0.0032 | no |   |
| 127 | 0.9679 | 0.9408 | 61.7272 | 0.2911 | 190979 | 0.151 | 0.0439 | 322580 | 0.0041 | yes |   |
| 150 | 1.1431 | 0.9032 | 59.2586 | 0.2824 | 185274 | 0.1763 | 0.0519 | 381000 | 0.0048 | yes |   |
| 200 | 1.5242 | 0.8214 | 53.892 | 0.2644 | 173482 | 0.2288 | 0.0692 | 508000 | 0.0065 | yes |   |
| 250 | 1.9052 | 0.7396 | 48.5254 | 0.2479 | 162671 | 0.2768 | 0.0865 | 635000 | 0.0081 | yes |   |
| 280 | 2.1338 | 0.6905 | 45.3055 | 0.2389 | 156741 | 0.3032 | 0.0969 | 711200 | 0.009 | yes | proposed |
| 288 | 2.1948 | 0.6774 | 44.4468 | 0.2366 | 155239 | 0.3099 | 0.0997 | 731520 | 0.0093 | yes | most the tests allow |
| 350 | 2.6673 | 0.576 | 37.7922 | 0.2208 | 144858 | 0.356 | 0.1211 | 889000 | 0.0113 | no |   |
| 393 | 2.995 | 0.5057 | 33.177 | 0.2121 | 139147 | 0.3814 | 0.136 | 998220 | 0.0127 | no |   |
| 450 | 3.4294 | 0.4124 | 27.0591 | 0.2039 | 133762 | 0.4053 | 0.1557 | 1143000 | 0.0145 | no |   |
| 530 | 4.0391 | 0.2816 | 18.4725 | 0.1995 | 130910 | 0.418 | 0.1834 | 1346200 | 0.0171 | no | best mix, no limits |
| 600 | 4.5725 | 0.167 | 10.9593 | 0.2029 | 133153 | 0.4081 | 0.2076 | 1524000 | 0.0194 | no |   |
| 649 | 4.9459 | 0.0869 | 5.7 | 0.2092 | 137260 | 0.3898 | 0.2246 | 1648460 | 0.021 | no | JMR ratio as whole hedge |
| Read down: each JMR contract lowers the TBA short by about \$107,000. Residual risk keeps falling to about 530 contracts, but open interest stops the position at 288 and cash at 393. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Position**

| Position and trades at the August 7 pipeline |   |   |   |   |   |
|---|---|---|---|---|---|
| Illustration required by policy 7.5(a). No trade can be placed until the items in Section 7 of the paper are complete. |   |   |   |   |   |
| Item | Now | TBA alone at policy ratio | Proposed | Trade |   |
| Hedged par (\$) | 65609310 | 65609310 | 65609310 |   |   |
| UMBS 5.5 TBA, \$ face (negative = short) | -69000000 | -75000000 | -45000000 | 24000000 | Buy back \$24 million UMBS 5.5, September |
| JMR contracts (negative = short) | 0 | 0 | -280 | -280 | Sell 280 JMRU26 |
| Contract and execution |   |   |   |   |   |
| Contract month under 7.2(b) at 08/07/2026 | JMRU26 |   |   |   |   |
| Last trading day | 2026-09-16 |   |   |   |   |
| Last day it satisfies the 21-day rule (roll by) | 2026-08-26 |   |   |   |   |
| JMR settlement 08/07/2026 | 93.5525 |   |   |   |   |
| Most JMR to trade in a day at 20% of average volume | 75 |   |   |   |   |
| Days to enter | 4 |   |   |   |   |
| JMR per day | 70 |   |   |   |   |
| TBA bought back per day (\$) | 6000000 |   |   |   |   |
| Open interest in that month, 08/07/2026; our share | 1389 | 0.2016 |   |   |   |
| Open interest in October (JMRV26), 08/07/2026; our share | 492 | 0.5691 |   |   |   |
| October contract: last day it satisfies the 21-day rule | 2026-09-30 |   |   |   |   |
| Two actual weeks, applied to the August 7 pipeline |   |   |   |   |   |
|   | Jumbo rates jumped | Rates fell (Test E week) |   |   |   |
| First day | 2026-07-30 | 2026-03-24 |   |   |   |
| Last day | 2026-08-06 | 2026-03-31 |   |   |   |
| Change in composite per 100 | -1.499 | 1.611 |   |   |   |
| Change in TBA | -0.7188 | 1.1406 |   |   |   |
| Change in JMR | -0.2775 | 0.32 |   |   |   |
| Pipeline gain or loss (\$) | -983484 | 1,056,965.98 |   |   |   |
| TBA alone at policy ratio: gain or loss (\$) | 539062 | -855469 |   |   |   |
| Left over, TBA alone (\$) | -444421 | 201497 |   |   |   |
| Proposed: TBA gain or loss (\$) | 323438 | -513281 |   |   |   |
| Proposed: JMR gain or loss (\$) | 388500 | -448000 |   |   |   |
| Left over, proposed hedge (\$) | -271546 | 95684.7 |   |   |   |
| For reference: left over with the actual \$69 million short (\$) | -487546 | 269935 |   |   |   |

**Sheet: Cash**

| Cash requirement |   |   |   |   |
|---|---|---|---|---|
| Test E and stress cases beyond it. JMR is sold short, so cash goes out when jumbo rates fall and the price rises. |   |   |   |   |
| Test E | Per contract | Proposed | Most the tests allow | Whole hedge |
| Contracts |   | 280 | 288 | 649 |
| Initial margin, paid before the first trade | 940 | 263200 | 270720 | 610060 |
| Variation in the worst five-day rise since launch | 1600 | 448000 | 460800 | 1038400 |
| Total cash, Test E | 2540 | 711200 | 731520 | 1648460 |
| Room under the \$1,000,000 limit |   | 288800 | 268480 | -648460 |
| Window in which it occurred: first day | 2026-03-24 |   |   |   |
| last day | 2026-03-31 |   |   |   |
| Beyond the test |   |   |   |   |
| Case | Price move (points) | Proposed (\$) | Total with initial margin (\$) | Within \$1 million? |
| Largest one-day rise in JMR since launch: the same-day wire | 0.2075 | 290500 | 553700 | yes |
| Largest ten-day rise in JMR since launch | 0.31 | 434000 | 697200 | yes |
| Largest five-day fall in LMJ30 since January 2025 | 0.41 | 574000 | 837200 | yes |
| Largest ten-day fall in LMJ30 since January 2025 | 0.597 | 835800 | 1099000 | NO |
| One-day rise above occurred on (second day) | 2026-01-14 |   |   |   |
| Ten-day fall in LMJ30 ended on | 2025-01-29 |   |   |   |
| Price rise that uses up the gap between initial and maintenance margin (index points) | 0.017 |   |   |   |
| Extra cash for each \$100 rise in initial margin |   | 28000 |   |   |
| Cash suggested to be available (ten-day case, rounded up to \$100,000) |   | 1100000 |   |   |
| The index rows are a guide only: JMR did not exist in 2025, and a futures price can move more than a smoothed index. |   |   |   |   |

**Sheet: Pipeline**

| Pipeline and hedged par, 08/07/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Policy 4.3: 30-year fixed, mandatory delivery, loan amount times pull-through. Source: Jumbo\_pipeline\_2026-08-07.xlsx. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loan no. | Product | Purpose | City | State | Loan amount (\$) | Note rate (%) | FICO | LTV (%) | Lock date | Lock term | Lock expires | Stage | Funded | Delivery | Comment |
| 26051197 | J15F | Refinance | Scottsdale | AZ | 1322000 | 5.5 | 741 | 72.4 | 2026-06-15 | 45 | 2026-07-30 | Closed - unsold | 2026-07-22 | Best efforts |   |
| 26051230 | J30F | Purchase | Bellevue | WA | 1397500 | 6.125 | 743 | 60 | 2026-06-18 | 45 | 2026-08-03 | Closed - unsold | 2026-07-31 | Mandatory |   |
| 26051241 | J76A | Refinance | Scottsdale | AZ | 1082000 | 5.875 | 790 | 78.1 | 2026-06-22 | 45 | 2026-08-06 | Closed - unsold | 2026-08-04 | Best efforts |   |
| 26051249 | J30F | Purchase | Encinitas | CA | 1399000 | 6.125 | 716 | 80 | 2026-06-24 | 45 | 2026-08-10 | Closed - unsold | 2026-07-28 | Mandatory |   |
| 26051264 | J30F | Refinance | Phoenix | AZ | 993000 | 6.25 | 804 | 80 | 2026-06-25 | 45 | 2026-08-10 | Closed - unsold | 2026-08-07 | Mandatory |   |
| 26051296 | J30F | Purchase | Temecula | CA | 1148000 | 6 | 780 | 60 | 2026-06-25 | 45 | 2026-08-13 | Clear to close |   | Best efforts | Lock extended 4 days |
| 26051301 | J30F | Purchase | San Diego | CA | 1630500 | 6.125 | 723 | 80 | 2026-06-26 | 45 | 2026-08-10 | Closed - unsold | 2026-07-24 | Best efforts |   |
| 26051326 | J30F | Purchase | Phoenix | AZ | 1115000 | 6.125 | 763 | 72.4 | 2026-06-26 | 45 | 2026-08-10 | Closed - unsold | 2026-07-31 | Mandatory |   |
| 26051343 | J30F | Purchase | Irvine | CA | 2190500 | 5.875 | 723 | 78.1 | 2026-06-29 | 60 | 2026-08-28 | Closed - unsold | 2026-08-03 | Mandatory |   |
| 26051357 | J30F | Purchase | San Diego | CA | 1453500 | 5.875 | 780 | 75 | 2026-06-29 | 60 | 2026-08-28 | Closed - unsold | 2026-07-30 | Mandatory |   |
| 26051381 | J30F | Purchase | Phoenix | AZ | 2217000 | 6.125 | 773 | 70 | 2026-06-29 | 45 | 2026-08-13 | Closed - unsold | 2026-08-03 | Mandatory |   |
| 26051420 | J30F | Purchase | Scottsdale | AZ | 1478000 | 6 | 782 | 67.9 | 2026-06-30 | 45 | 2026-08-14 | Clear to close |   | Mandatory |   |
| 26051425 | J30F | Purchase | Carlsbad | CA | 1536000 | 6 | 749 | 70 | 2026-07-01 | 45 | 2026-08-17 | Clear to close |   | Mandatory |   |
| 26051450 | J30F | Refinance | Boulder | CO | 1196000 | 6.125 | 800 | 75 | 2026-07-01 | 60 | 2026-08-31 | Closed - unsold | 2026-07-29 | Mandatory |   |
| 26051473 | J30F | Purchase | Irvine | CA | 1604000 | 5.875 | 755 | 80 | 2026-07-02 | 60 | 2026-08-31 | Closed - unsold | 2026-08-06 | Mandatory |   |
| 26051488 | J30F | Purchase | Newport Beach | CA | 1739500 | 6 | 739 | 60 | 2026-07-02 | 45 | 2026-08-17 | Closed - unsold | 2026-08-06 | Mandatory |   |
| 26051500 | J30F | Purchase | Scottsdale | AZ | 1667500 | 6 | 755 | 80 | 2026-07-02 | 45 | 2026-08-17 | Clear to close |   | Mandatory |   |
| 26051519 | J30F | Refinance | Pasadena | CA | 2704000 | 6 | 716 | 78.1 | 2026-07-06 | 30 | 2026-08-19 | Clear to close |   | Mandatory | Lock extended 14 days |
| 26051529 | J30F | Purchase | San Diego | CA | 2105500 | 6 | 804 | 67.9 | 2026-07-07 | 45 | 2026-08-21 | Conditional approval |   | Best efforts |   |
| 26051569 | J30F | Purchase | San Diego | CA | 1873500 | 6 | 755 | 65 | 2026-07-07 | 30 | 2026-08-12 | Conditional approval |   | Mandatory | Lock extended 6 days |
| 26051573 | J30F | Purchase | Encinitas | CA | 1425000 | 5.875 | 744 | 55.3 | 2026-07-09 | 60 | 2026-09-07 | Clear to close |   | Mandatory |   |
| 26051595 | J15F | Refinance | Chula Vista | CA | 1915000 | 5.375 | 751 | 80 | 2026-07-09 | 45 | 2026-08-24 | Conditional approval |   | Best efforts |   |
| 26051603 | J76A | Refinance | Boulder | CO | 2609000 | 5.5 | 787 | 65 | 2026-07-09 | 45 | 2026-08-24 | Closed - unsold | 2026-08-05 | Best efforts |   |
| 26051643 | J15F | Purchase | Scottsdale | AZ | 1691000 | 5.375 | 806 | 70 | 2026-07-10 | 60 | 2026-09-08 | Conditional approval |   | Best efforts |   |
| 26051650 | J30F | Refinance | Pasadena | CA | 1555000 | 5.875 | 766 | 75 | 2026-07-14 | 45 | 2026-08-28 | Conditional approval |   | Mandatory |   |
| 26051662 | J15F | Purchase | Scottsdale | AZ | 914000 | 5.5 | 797 | 80 | 2026-07-14 | 45 | 2026-08-28 | Conditional approval |   | Best efforts |   |
| 26051672 | J30F | Refinance | Poway | CA | 1510000 | 6.125 | 742 | 55.3 | 2026-07-14 | 30 | 2026-08-13 | Clear to close |   | Mandatory |   |
| 26051684 | J30F | Purchase | Scottsdale | AZ | 1300500 | 6.25 | 730 | 55.3 | 2026-07-15 | 60 | 2026-09-14 | Clear to close |   | Mandatory |   |
| 26051692 | J30F | Refinance | Scottsdale | AZ | 1393000 | 6 | 733 | 70 | 2026-07-15 | 60 | 2026-09-14 | Processing |   | Mandatory |   |
| 26051695 | J30F | Purchase | Bellevue | WA | 1835500 | 6.25 | 803 | 60 | 2026-07-16 | 60 | 2026-09-14 | Clear to close |   | Best efforts |   |
| 26051730 | J30F | Refinance | Poway | CA | 1344000 | 6 | 765 | 80 | 2026-07-16 | 45 | 2026-08-31 | Clear to close |   | Best efforts |   |
| 26051769 | J30F | Refinance | Poway | CA | 1526000 | 6.125 | 751 | 55.3 | 2026-07-16 | 45 | 2026-08-31 | Clear to close |   | Mandatory |   |
| 26051779 | J30F | Purchase | San Diego | CA | 1924000 | 6.25 | 795 | 70 | 2026-07-16 | 45 | 2026-08-31 | Clear to close |   | Mandatory |   |
| 26051794 | J30F | Purchase | San Diego | CA | 1179000 | 6.25 | 786 | 55.3 | 2026-07-20 | 45 | 2026-09-03 | Conditional approval |   | Mandatory |   |
| 26051831 | J30F | Purchase | San Diego | CA | 2303500 | 6.5 | 744 | 70 | 2026-07-20 | 45 | 2026-09-03 | Processing |   | Mandatory |   |
| 26051865 | J30F | Refinance | San Diego | CA | 1338000 | 6.125 | 746 | 55.3 | 2026-07-21 | 60 | 2026-09-21 | Clear to close |   | Mandatory |   |
| 26051878 | J30F | Refinance | Phoenix | AZ | 1496000 | 6.25 | 731 | 60 | 2026-07-21 | 30 | 2026-08-20 | Processing |   | Mandatory |   |
| 26051918 | J30F | Purchase | San Diego | CA | 1510000 | 6.125 | 793 | 60 | 2026-07-21 | 45 | 2026-09-04 | Processing |   | Mandatory |   |
| 26051925 | J30F | Purchase | Scottsdale | AZ | 1114500 | 6.25 | 791 | 75 | 2026-07-21 | 60 | 2026-09-21 | Conditional approval |   | Mandatory |   |
| 26051955 | J30F | Purchase | San Diego | CA | 1575500 | 6.25 | 795 | 80 | 2026-07-21 | 30 | 2026-08-20 | Conditional approval |   | Best efforts |   |
| 26051990 | J30F | Refinance | San Diego | CA | 1711000 | 6.375 | 718 | 72.4 | 2026-07-23 | 60 | 2026-09-21 | Clear to close |   | Mandatory |   |
| 26052021 | J30F | Purchase | San Diego | CA | 1216500 | 6.125 | 762 | 72.4 | 2026-07-27 | 45 | 2026-09-10 | Conditional approval |   | Mandatory |   |
| 26052060 | J30F | Refinance | San Diego | CA | 1402000 | 6.375 | 753 | 80 | 2026-07-28 | 30 | 2026-08-27 | Processing |   | Mandatory |   |
| 26052099 | J30F | Purchase | Phoenix | AZ | 901000 | 6.25 | 725 | 65 | 2026-07-28 | 45 | 2026-09-11 | Processing |   | Mandatory |   |
| 26052130 | J76A | Purchase | San Diego | CA | 1222000 | 5.875 | 785 | 70 | 2026-07-29 | 45 | 2026-09-14 | Processing |   | Best efforts |   |
| 26052137 | J30F | Refinance | Encinitas | CA | 1448000 | 6.25 | 791 | 72.4 | 2026-07-29 | 45 | 2026-09-14 | Processing |   | Mandatory |   |
| 26052150 | J15F | Refinance | Carlsbad | CA | 1445000 | 5.625 | 719 | 75 | 2026-07-30 | 30 | 2026-08-31 | Conditional approval |   | Best efforts |   |
| 26052163 | J30F | Refinance | San Diego | CA | 1409000 | 6.375 | 790 | 60 | 2026-07-31 | 45 | 2026-09-14 | Processing |   | Mandatory |   |
| 26052185 | J30F | Purchase | Pasadena | CA | 1675500 | 6.25 | 770 | 65 | 2026-07-31 | 45 | 2026-09-14 | Processing |   | Mandatory |   |
| 26052195 | J30F | Refinance | Pasadena | CA | 1924000 | 6.25 | 769 | 75 | 2026-07-31 | 30 | 2026-08-31 | Conditional approval |   | Mandatory |   |
| 26052230 | J76A | Purchase | Temecula | CA | 1578500 | 5.875 | 760 | 80 | 2026-07-31 | 45 | 2026-09-14 | Processing |   | Best efforts |   |
| 26052243 | J30F | Purchase | Pasadena | CA | 2650000 | 6.25 | 738 | 70 | 2026-07-31 | 45 | 2026-09-14 | Processing |   | Mandatory |   |
| 26052275 | J30F | Purchase | Pasadena | CA | 1645000 | 6.25 | 785 | 72.4 | 2026-08-03 | 45 | 2026-09-17 | Processing |   | Mandatory |   |
| 26052283 | J30F | Purchase | Irvine | CA | 1567500 | 6.375 | 721 | 80 | 2026-08-03 | 45 | 2026-09-17 | Processing |   | Mandatory |   |
| 26052289 | J30F | Purchase | Encinitas | CA | 1599000 | 6.25 | 715 | 67.9 | 2026-08-03 | 45 | 2026-09-17 | Processing |   | Mandatory |   |
| 26052325 | J30F | Purchase | Chula Vista | CA | 1833000 | 6.375 | 717 | 60 | 2026-08-03 | 45 | 2026-09-17 | Processing |   | Mandatory |   |
| 26052341 | J15F | Purchase | Carlsbad | CA | 1330000 | 5.875 | 752 | 75 | 2026-08-03 | 45 | 2026-09-17 | Processing |   | Best efforts |   |

… (10 more rows and more columns in the original file)

**Sheet: Windows\_5d**

| Five-business-day windows since launch (policy 7.2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Contract = nearest last trading day at least 21 calendar days after the first day. Both JMR prices come from that contract. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Start | End | Contract | Last trading day | JMR start | JMR end | Change in JMR | Change in TBA | Change in composite | Residual: JMR whole | Residual: TBA alone | Composite less JMR leg | Residual: combined | Sample (1-5) | Miss at 8/7 par: TBA alone (\$) |
| 1 | 2026-01-12 | 2026-01-20 | JMRG26 | 2026-02-18 | 93.635 | 93.77 | 0.135 | 0.75 | 0.579 | -0.0698 | -0.2805 | 0.2909 | -0.2189 | 1 | -184065 |
| 2 | 2026-01-13 | 2026-01-21 | JMRG26 | 2026-02-18 | 93.6225 | 93.8775 | 0.255 | 1.1719 | 1.205 | -0.0372 | -0.1391 | 0.6609 | -0.1403 | 2 | -91269 |
| 3 | 2026-01-14 | 2026-01-22 | JMRG26 | 2026-02-18 | 93.83 | 93.795 | -0.035 | 0.0312 | 0.218 | 0.4099 | 0.184 | 0.2927 | 0.2791 | 3 | 120723 |
| 4 | 2026-01-15 | 2026-01-23 | JMRG26 | 2026-02-18 | 93.835 | 93.7525 | -0.0825 | -0.2969 | -0.186 | 0.2408 | 0.1569 | -0.01 | 0.2031 | 4 | 102931 |
| 5 | 2026-01-16 | 2026-01-26 | JMRG26 | 2026-02-18 | 93.8 | 93.7025 | -0.0975 | -0.4219 | -0.419 | 0.082 | 0.0675 | -0.211 | 0.0884 | 5 | 44259.4 |
| 6 | 2026-01-20 | 2026-01-27 | JMRG26 | 2026-02-18 | 93.77 | 93.6625 | -0.1075 | -0.3906 | -0.152 | 0.3984 | 0.2986 | 0.0774 | 0.3552 | 1 | 195887 |
| 7 | 2026-01-21 | 2026-01-28 | JMRG26 | 2026-02-18 | 93.8775 | 93.6175 | -0.26 | -0.5781 | -0.663 | 0.6416 | 0.0029 | -0.1082 | 0.299 | 2 | 1920.13 |
| 8 | 2026-01-22 | 2026-01-29 | JMRG26 | 2026-02-18 | 93.795 | 93.6625 | -0.1325 | -0.5312 | -0.824 | -0.1499 | -0.2119 | -0.5413 | -0.1664 | 3 | -139035 |
| 9 | 2026-01-23 | 2026-01-30 | JMRG26 | 2026-02-18 | 93.7525 | 93.6075 | -0.145 | -0.5781 | -0.526 | 0.2099 | 0.1399 | -0.2166 | 0.1907 | 4 | 91804.9 |
| 10 | 2026-01-26 | 2026-02-02 | JMRG26 | 2026-02-18 | 93.7025 | 93.66 | -0.0425 | -0.3906 | -0.196 | 0.033 | 0.2546 | -0.1053 | 0.1725 | 5 | 167019 |
| 11 | 2026-01-27 | 2026-02-03 | JMRG26 | 2026-02-18 | 93.6625 | 93.615 | -0.0475 | -0.4375 | -0.251 | 0.0027 | 0.2534 | -0.1496 | 0.1605 | 1 | 166258 |
| 12 | 2026-01-28 | 2026-02-04 | JMRG26 | 2026-02-18 | 93.6175 | 93.5475 | -0.07 | -0.75 | -0.809 | -0.444 | 0.0543 | -0.6596 | -0.1337 | 2 | 35652.7 |
| 13 | 2026-01-29 | 2026-02-05 | JMRH26 | 2026-03-18 | 93.66 | 93.6175 | -0.0425 | -0.5156 | -0.363 | -0.134 | 0.2311 | -0.2723 | 0.0918 | 3 | 151649 |
| 14 | 2026-01-30 | 2026-02-06 | JMRH26 | 2026-03-18 | 93.595 | 93.6575 | 0.0625 | -0.0938 | -0.11 | -0.4003 | -0.0004 | -0.2434 | -0.1706 | 4 | -277.374 |
| 15 | 2026-02-02 | 2026-02-09 | JMRH26 | 2026-03-18 | 93.6575 | 93.7575 | 0.1 | -0.0781 | 0.131 | -0.3447 | 0.2226 | -0.0824 | -0.0204 | 5 | 146066 |
| 16 | 2026-02-03 | 2026-02-10 | JMRH26 | 2026-03-18 | 93.6075 | 93.6375 | 0.03 | -0.2031 | -0.265 | -0.3945 | -0.0298 | -0.329 | -0.1807 | 1 | -19548.6 |
| 17 | 2026-02-04 | 2026-02-11 | JMRH26 | 2026-03-18 | 93.54 | 93.67 | 0.13 | 0.1094 | 0.296 | -0.3281 | 0.1723 | 0.0186 | -0.0489 | 2 | 113025 |
| 18 | 2026-02-05 | 2026-02-12 | JMRH26 | 2026-03-18 | 93.6175 | 93.7375 | 0.12 | 0.1719 | 0.244 | -0.3306 | 0.0485 | -0.0121 | -0.1227 | 3 | 31809 |
| 19 | 2026-02-06 | 2026-02-13 | JMRH26 | 2026-03-18 | 93.6575 | 93.7375 | 0.08 | -0.0469 | 0.158 | -0.2188 | 0.2137 | -0.0127 | 0.0277 | 4 | 140231 |
| 20 | 2026-02-09 | 2026-02-17 | JMRH26 | 2026-03-18 | 93.7575 | 93.6075 | -0.15 | -0.5938 | -0.917 | -0.1564 | -0.2331 | -0.5969 | -0.1789 | 5 | -152953 |
| 21 | 2026-02-10 | 2026-02-18 | JMRH26 | 2026-03-18 | 93.6375 | 93.655 | 0.0175 | 0.0312 | -0.011 | -0.0787 | -0.045 | -0.0483 | -0.0619 | 1 | -29522.1 |
| 22 | 2026-02-11 | 2026-02-19 | JMRH26 | 2026-03-18 | 93.67 | 93.6975 | 0.0275 | 0.2344 | 0.035 | -0.0822 | -0.2323 | -0.0237 | -0.1775 | 2 | -152413 |
| 23 | 2026-02-12 | 2026-02-20 | JMRH26 | 2026-03-18 | 93.7375 | 93.5975 | -0.14 | 0.0469 | -0.712 | -0.0008 | -0.7639 | -0.4133 | -0.4376 | 3 | -501218 |
| 24 | 2026-02-13 | 2026-02-23 | JMRH26 | 2026-03-18 | 93.7375 | 93.62 | -0.1175 | 0.3125 | -0.686 | -0.0861 | -1.043 | -0.4353 | -0.643 | 4 | -684330 |
| 25 | 2026-02-17 | 2026-02-24 | JMRH26 | 2026-03-18 | 93.6075 | 93.6725 | 0.065 | 0.6406 | 0.279 | -0.0236 | -0.4549 | 0.1403 | -0.294 | 5 | -298470 |
| 26 | 2026-02-18 | 2026-02-25 | JMRH26 | 2026-03-18 | 93.655 | 93.6775 | 0.0225 | 0.7031 | 0.021 | -0.0715 | -0.7847 | -0.027 | -0.5045 | 1 | -514841 |
| 27 | 2026-02-19 | 2026-02-26 | JMRH26 | 2026-03-18 | 93.6975 | 93.7375 | 0.04 | 0.7031 | 0.455 | 0.276 | -0.3507 | 0.3696 | -0.1078 | 2 | -230097 |
| 28 | 2026-02-20 | 2026-02-27 | JMRH26 | 2026-03-18 | 93.5975 | 93.78 | 0.1825 | 0.9375 | 0.973 | 0.0893 | -0.1019 | 0.5836 | -0.0558 | 3 | -66861.5 |
| 29 | 2026-02-23 | 2026-03-02 | JMRH26 | 2026-03-18 | 93.62 | 93.73 | 0.11 | 0.8594 | 0.619 | 0.0938 | -0.3662 | 0.3843 | -0.2011 | 4 | -240245 |
| 30 | 2026-02-24 | 2026-03-03 | JMRH26 | 2026-03-18 | 93.6725 | 93.8025 | 0.13 | 0.9844 | 0.774 | 0.1499 | -0.3547 | 0.4966 | -0.1751 | 5 | -232748 |
| 31 | 2026-02-25 | 2026-03-04 | JMRH26 | 2026-03-18 | 93.6775 | 93.78 | 0.1025 | 0.5938 | 0.727 | 0.2389 | 0.0469 | 0.5083 | 0.1063 | 1 | 30783.9 |
| 32 | 2026-02-26 | 2026-03-05 | JMRJ26 | 2026-04-15 | 93.7275 | 93.7 | -0.0275 | -0.0312 | -0.247 | -0.0922 | -0.2092 | -0.1883 | -0.1587 | 2 | -137261 |
| 33 | 2026-02-27 | 2026-03-06 | JMRJ26 | 2026-04-15 | 93.77 | 93.7875 | 0.0175 | 0.0312 | 0.248 | 0.1803 | 0.214 | 0.2107 | 0.1971 | 3 | 140406 |
| 34 | 2026-03-02 | 2026-03-09 | JMRJ26 | 2026-04-15 | 93.72 | 93.775 | 0.055 | -0.1094 | 0.279 | 0.0258 | 0.4065 | 0.1616 | 0.2452 | 4 | 266718 |
| 35 | 2026-03-03 | 2026-03-10 | JMRJ26 | 2026-04-15 | 93.79 | 93.7375 | -0.0525 | -0.3281 | -0.605 | -0.3266 | -0.2262 | -0.493 | -0.2584 | 5 | -148422 |
| 36 | 2026-03-04 | 2026-03-11 | JMRJ26 | 2026-04-15 | 93.7725 | 93.7625 | -0.01 | -0.125 | -0.482 | -0.4137 | -0.3365 | -0.4607 | -0.3663 | 1 | -220795 |
| 37 | 2026-03-05 | 2026-03-12 | JMRJ26 | 2026-04-15 | 93.7 | 93.7725 | 0.0725 | 0.3438 | 0.223 | -0.1167 | -0.1699 | 0.0683 | -0.161 | 2 | -111491 |
| 38 | 2026-03-06 | 2026-03-13 | JMRJ26 | 2026-04-15 | 93.7875 | 93.6775 | -0.11 | -0.4688 | -0.879 | -0.3162 | -0.3387 | -0.6443 | -0.3126 | 3 | -222219 |
| 39 | 2026-03-09 | 2026-03-16 | JMRJ26 | 2026-04-15 | 93.775 | 93.715 | -0.06 | -0.1875 | -0.579 | -0.2635 | -0.3617 | -0.451 | -0.3135 | 4 | -237337 |
| 40 | 2026-03-10 | 2026-03-17 | JMRJ26 | 2026-04-15 | 93.7375 | 93.715 | -0.0225 | -0.0781 | -0.149 | -0.0189 | -0.0574 | -0.101 | -0.039 | 5 | -37639.7 |
| 41 | 2026-03-11 | 2026-03-18 | JMRJ26 | 2026-04-15 | 93.7625 | 93.615 | -0.1475 | -0.4844 | -0.579 | 0.1693 | -0.0208 | -0.2643 | 0.0783 | 1 | -13616.5 |
| 42 | 2026-03-12 | 2026-03-19 | JMRJ26 | 2026-04-15 | 93.7725 | 93.5675 | -0.205 | -0.7812 | -1.005 | 0.0276 | -0.1058 | -0.5676 | -0.02 | 2 | -69392.1 |
| 43 | 2026-03-13 | 2026-03-20 | JMRJ26 | 2026-04-15 | 93.6775 | 93.56 | -0.1175 | -0.5469 | -0.493 | 0.1069 | 0.137 | -0.2423 | 0.1434 | 3 | 89906.5 |
| 44 | 2026-03-16 | 2026-03-23 | JMRJ26 | 2026-04-15 | 93.715 | 93.5775 | -0.1375 | -0.8125 | -0.57 | 0.1288 | 0.3651 | -0.2766 | 0.2925 | 4 | 239558 |
| 45 | 2026-03-17 | 2026-03-24 | JMRJ26 | 2026-04-15 | 93.715 | 93.5225 | -0.1925 | -0.7969 | -0.783 | 0.1878 | 0.1342 | -0.3722 | 0.1861 | 5 | 88035.3 |
| 46 | 2026-03-18 | 2026-03-25 | JMRJ26 | 2026-04-15 | 93.615 | 93.68 | 0.065 | -0.0938 | 0.343 | 0.0404 | 0.4526 | 0.2043 | 0.2771 | 1 | 296933 |
| 47 | 2026-03-19 | 2026-03-26 | JMRJ26 | 2026-04-15 | 93.5675 | 93.79 | 0.2225 | 0.5938 | 1.099 | 0.0175 | 0.4189 | 0.6242 | 0.2223 | 2 | 274851 |
| 48 | 2026-03-20 | 2026-03-27 | JMRJ26 | 2026-04-15 | 93.56 | 93.775 | 0.215 | 0.9531 | 1.221 | 0.1766 | 0.1281 | 0.7622 | 0.1121 | 3 | 84074.9 |
| 49 | 2026-03-23 | 2026-03-30 | JMRJ26 | 2026-04-15 | 93.5775 | 93.795 | 0.2175 | 0.9844 | 1.205 | 0.1482 | 0.0763 | 0.7409 | 0.0692 | 4 | 50027.9 |
| 50 | 2026-03-24 | 2026-03-31 | JMRJ26 | 2026-04-15 | 93.5225 | 93.8425 | 0.32 | 1.1406 | 1.611 | 0.0473 | 0.3028 | 0.9282 | 0.1486 | 5 | 198654 |
| 51 | 2026-03-25 | 2026-04-01 | JMRJ26 | 2026-04-15 | 93.68 | 93.755 | 0.075 | 0.3906 | 0.548 | 0.1959 | 0.1012 | 0.388 | 0.1263 | 1 | 66414.9 |
| 52 | 2026-03-26 | 2026-04-02 | JMRK26 | 2026-05-20 | 93.7775 | 93.7475 | -0.03 | -0.0625 | -0.006 | 0.1612 | 0.0677 | 0.058 | 0.1092 | 2 | 44406.8 |
| 53 | 2026-03-27 | 2026-04-06 | JMRK26 | 2026-05-20 | 93.775 | 93.8275 | 0.0525 | 0.2656 | 0.229 | -0.0118 | -0.0742 | 0.117 | -0.0584 | 3 | -48680.9 |
| 54 | 2026-03-30 | 2026-04-07 | JMRK26 | 2026-05-20 | 93.775 | 93.7675 | -0.0075 | 0.0625 | 0.233 | 0.2889 | 0.1631 | 0.249 | 0.2139 | 4 | 107015 |
| 55 | 2026-03-31 | 2026-04-08 | JMRK26 | 2026-05-20 | 93.8175 | 93.7875 | -0.03 | -0.0938 | -0.078 | 0.0892 | 0.0316 | -0.014 | 0.0588 | 5 | 20717.6 |
| 56 | 2026-04-01 | 2026-04-09 | JMRK26 | 2026-05-20 | 93.7375 | 93.815 | 0.0775 | 0.0469 | 0.476 | 0.1115 | 0.4241 | 0.3106 | 0.2863 | 1 | 278221 |
| 57 | 2026-04-02 | 2026-04-10 | JMRK26 | 2026-05-20 | 93.7475 | 93.7875 | 0.04 | -0.3125 | 0.3 | 0.121 | 0.6608 | 0.2146 | 0.4385 | 2 | 433567 |

… (82 more rows and more columns in the original file)

**Sheet: Index\_7\_2e**

| Policy 7.2(e): settlement index over the whole price history |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| For information, not a test. Change in composite on change in LMJ30 (sign reversed) and on change in TBA, five-business-day windows from January 2, 2025. |   |   |   |   |   |   |   |   |   |   |
| No. | Start | End | Change in composite | Change in TBA | Fall in LMJ30 (sign reversed) | 10-day end | 10-day fall in LMJ30 | Regression on change in composite | LMJ30 index | UMBS 5.5 TBA |
| 1 | 2025-01-02 | 2025-01-09 | -0.656 | -0.8438 | -0.103 | 2025-01-16 | -0.028 | Whole history, Jan 2025 to Aug 2026 |   |   |
| 2 | 2025-01-03 | 2025-01-10 | -0.915 | -1.1719 | -0.138 | 2025-01-17 | 0.012 | R-squared | 0.8991 | 0.7921 |
| 3 | 2025-01-06 | 2025-01-13 | -1.231 | -1.2969 | -0.178 | 2025-01-21 | 0.094 | Hedge ratio (slope) | 5.2096 | 1.0836 |
| 4 | 2025-01-07 | 2025-01-14 | -1.446 | -1.375 | -0.243 | 2025-01-22 | 0.167 | Residual risk per 100 (n-1) | 0.2352 | 0.3376 |
| 5 | 2025-01-08 | 2025-01-15 | 0.21 | 0.0625 | -0.083 | 2025-01-23 | 0.254 | Reduction against TBA | 0.3034 |   |
| 6 | 2025-01-09 | 2025-01-16 | 0.339 | -0.0469 | 0.075 | 2025-01-24 | 0.4 | Windows | 394 | 394 |
| 7 | 2025-01-10 | 2025-01-17 | 1.272 | 0.625 | 0.15 | 2025-01-27 | 0.477 |   |   |   |
| 8 | 2025-01-13 | 2025-01-21 | 1.71 | 1.0781 | 0.272 | 2025-01-28 | 0.527 | Windows starting before launch (Jan 12, 2026) |   |   |
| 9 | 2025-01-14 | 2025-01-22 | 2.527 | 1.7656 | 0.41 | 2025-01-29 | 0.597 | R-squared | 0.9058 | 0.8183 |
| 10 | 2025-01-15 | 2025-01-23 | 1.229 | 1.0625 | 0.337 | 2025-01-30 | 0.473 | Hedge ratio (slope) | 5.2271 | 1.0654 |
| 11 | 2025-01-16 | 2025-01-24 | 2.164 | 1.8906 | 0.325 | 2025-01-31 | 0.392 | Residual risk per 100 (n-1) | 0.2407 | 0.3344 |
| 12 | 2025-01-17 | 2025-01-27 | 1.623 | 1.5156 | 0.327 | 2025-02-03 | 0.328 | Reduction against TBA | 0.28 |   |
| 13 | 2025-01-21 | 2025-01-28 | 1.472 | 1.1562 | 0.255 | 2025-02-04 | 0.322 | Windows | 255 | 255 |
| 14 | 2025-01-22 | 2025-01-29 | 0.682 | 0.8594 | 0.187 | 2025-02-05 | 0.301 |   |   |   |
| 15 | 2025-01-23 | 2025-01-30 | 0.793 | 0.3906 | 0.136 | 2025-02-06 | 0.22 | Windows starting on or after launch |   |   |
| 16 | 2025-01-24 | 2025-01-31 | -0.026 | -0.1094 | 0.067 | 2025-02-07 | 0.178 | R-squared | 0.8803 | 0.723 |
| 17 | 2025-01-27 | 2025-02-03 | -0.156 | -0.0625 | 0.001 | 2025-02-10 | 0.095 | Hedge ratio (slope) | 5.1593 | 1.1486 |
| 18 | 2025-01-28 | 2025-02-04 | 0.658 | 0.7031 | 0.067 | 2025-02-11 | 0.019 | Residual risk per 100 (n-1) | 0.2253 | 0.3428 |
| 19 | 2025-01-29 | 2025-02-05 | 0.569 | 0.5312 | 0.114 | 2025-02-12 | -0.048 | Reduction against TBA | 0.3427 |   |
| 20 | 2025-01-30 | 2025-02-06 | 0.15 | 0.4844 | 0.084 | 2025-02-13 | -0.093 | Windows | 139 | 139 |
| 21 | 2025-01-31 | 2025-02-07 | 0.746 | 0.7969 | 0.111 | 2025-02-14 | -0.079 |   |   |   |
| 22 | 2025-02-03 | 2025-02-10 | 0.404 | 0.6094 | 0.094 | 2025-02-18 | -0.032 | Jumbo less conforming lock rate (LMJ30 minus conforming index), since January 2025 |   |   |
| 23 | 2025-02-04 | 2025-02-11 | -0.615 | -0.3125 | -0.048 | 2025-02-19 | -0.14 | Lowest (percentage points) | -0.077 |   |
| 24 | 2025-02-05 | 2025-02-12 | -0.999 | -0.25 | -0.162 | 2025-02-20 | -0.294 | Highest (percentage points) | 0.386 |   |
| 25 | 2025-02-06 | 2025-02-13 | -0.685 | -0.2344 | -0.177 | 2025-02-21 | -0.276 | Average (percentage points) | 0.1462 |   |
| 26 | 2025-02-07 | 2025-02-14 | -0.915 | -0.3125 | -0.19 | 2025-02-24 | -0.314 |   |   |   |
| 27 | 2025-02-10 | 2025-02-18 | -0.381 | 0.0312 | -0.126 | 2025-02-25 | -0.249 |   |   |   |
| 28 | 2025-02-11 | 2025-02-19 | -0.65 | -0.0469 | -0.092 | 2025-02-26 | -0.207 |   |   |   |
| 29 | 2025-02-12 | 2025-02-20 | -0.825 | -0.3281 | -0.132 | 2025-02-27 | -0.136 |   |   |   |
| 30 | 2025-02-13 | 2025-02-21 | -0.394 | -0.0469 | -0.099 | 2025-02-28 | 0.048 |   |   |   |
| 31 | 2025-02-14 | 2025-02-24 | -0.919 | -0.6094 | -0.124 | 2025-03-03 | 0.109 |   |   |   |
| 32 | 2025-02-18 | 2025-02-25 | -0.645 | -0.5469 | -0.123 | 2025-03-04 | 0 |   |   |   |
| 33 | 2025-02-19 | 2025-02-26 | -0.578 | -0.6094 | -0.115 | 2025-03-05 | -0.044 |   |   |   |
| 34 | 2025-02-20 | 2025-02-27 | 0.543 | 0.2344 | -0.004 | 2025-03-06 | 0.034 |   |   |   |
| 35 | 2025-02-21 | 2025-02-28 | 0.806 | 0.7812 | 0.147 | 2025-03-07 | 0.064 |   |   |   |
| 36 | 2025-02-24 | 2025-03-03 | 1.301 | 0.9844 | 0.233 | 2025-03-10 | 0.052 |   |   |   |
| 37 | 2025-02-25 | 2025-03-04 | 0.242 | 0.2188 | 0.123 | 2025-03-11 | 0.014 |   |   |   |
| 38 | 2025-02-26 | 2025-03-05 | 0.493 | 0.5938 | 0.071 | 2025-03-12 | 0.059 |   |   |   |
| 39 | 2025-02-27 | 2025-03-06 | -0.141 | -0.1094 | 0.038 | 2025-03-13 | 0.113 |   |   |   |
| 40 | 2025-02-28 | 2025-03-07 | -0.558 | -0.5781 | -0.083 | 2025-03-14 | 0.088 |   |   |   |
| 41 | 2025-03-03 | 2025-03-10 | -0.923 | -0.8906 | -0.181 | 2025-03-17 | 0.049 |   |   |   |
| 42 | 2025-03-04 | 2025-03-11 | -0.135 | -0.1719 | -0.109 | 2025-03-18 | 0.147 |   |   |   |
| 43 | 2025-03-05 | 2025-03-12 | -0.169 | 0.0312 | -0.012 | 2025-03-19 | 0.192 |   |   |   |
| 44 | 2025-03-06 | 2025-03-13 | 0.847 | 0.7812 | 0.075 | 2025-03-20 | 0.211 |   |   |   |
| 45 | 2025-03-07 | 2025-03-14 | 1.169 | 0.7656 | 0.171 | 2025-03-21 | 0.249 |   |   |   |
| 46 | 2025-03-10 | 2025-03-17 | 1.234 | 1.1719 | 0.23 | 2025-03-24 | 0.232 |   |   |   |
| 47 | 2025-03-11 | 2025-03-18 | 1.246 | 1.0781 | 0.256 | 2025-03-25 | 0.24 |   |   |   |
| 48 | 2025-03-12 | 2025-03-19 | 1.062 | 0.5156 | 0.204 | 2025-03-26 | 0.305 |   |   |   |
| 49 | 2025-03-13 | 2025-03-20 | 0.664 | 0.5625 | 0.136 | 2025-03-27 | 0.316 |   |   |   |
| 50 | 2025-03-14 | 2025-03-21 | -0.092 | 0.2969 | 0.078 | 2025-03-28 | 0.219 |   |   |   |
| 51 | 2025-03-17 | 2025-03-24 | 0.069 | 0.1406 | 0.002 | 2025-03-31 | 0.208 |   |   |   |
| 52 | 2025-03-18 | 2025-03-25 | -0.225 | 0.2031 | -0.016 | 2025-04-01 | 0.212 |   |   |   |
| 53 | 2025-03-19 | 2025-03-26 | 0.828 | 1.1562 | 0.101 | 2025-04-02 | 0.225 |   |   |   |
| 54 | 2025-03-20 | 2025-03-27 | 0.706 | 0.6562 | 0.18 | 2025-04-03 | 0.197 |   |   |   |
| 55 | 2025-03-21 | 2025-03-28 | 0.611 | 0.6406 | 0.141 | 2025-04-04 | -0.004 |   |   |   |
| 56 | 2025-03-24 | 2025-03-31 | 1.06 | 1.0625 | 0.206 | 2025-04-07 | -0.036 |   |   |   |
| 57 | 2025-03-25 | 2025-04-01 | 1.082 | 0.75 | 0.228 | 2025-04-08 | -0.068 |   |   |   |

… (337 more rows in the original file)

**Sheet: Liquidity\_Cost**

| Open interest, volume and closing width: latest 20 business days |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Totals over all listed months; width is for the contract month given by policy 7.2(b). |   |   |   |   |   |   |   |   |   |
| No. | Trade date | Volume, all months | Open interest, all months | Contract, 7.2(b) | Its volume | Its open interest | Closing bid | Closing ask | Width |
| 1 | 2026-07-13 | 383 | 3131 | JMRQ26 | 192 | 1523 | 93.9425 | 93.9525 | 0.01 |
| 2 | 2026-07-14 | 261 | 3137 | JMRQ26 | 133 | 1507 | 93.8425 | 93.85 | 0.0075 |
| 3 | 2026-07-15 | 342 | 3152 | JMRQ26 | 197 | 1506 | 93.8375 | 93.8475 | 0.01 |
| 4 | 2026-07-16 | 376 | 2744 | JMRQ26 | 200 | 1455 | 93.7775 | 93.785 | 0.0075 |
| 5 | 2026-07-17 | 393 | 2716 | JMRQ26 | 200 | 1399 | 93.725 | 93.7325 | 0.0075 |
| 6 | 2026-07-20 | 298 | 2774 | JMRQ26 | 150 | 1342 | 93.75 | 93.7575 | 0.0075 |
| 7 | 2026-07-21 | 352 | 2821 | JMRQ26 | 158 | 1311 | 93.705 | 93.7125 | 0.0075 |
| 8 | 2026-07-22 | 579 | 2816 | JMRQ26 | 257 | 1286 | 93.6175 | 93.6275 | 0.01 |
| 9 | 2026-07-23 | 240 | 2795 | JMRQ26 | 109 | 1232 | 93.6425 | 93.6525 | 0.01 |
| 10 | 2026-07-24 | 326 | 2771 | JMRQ26 | 152 | 1194 | 93.84 | 93.845 | 0.005 |
| 11 | 2026-07-27 | 307 | 2852 | JMRQ26 | 101 | 1109 | 93.8 | 93.8075 | 0.0075 |
| 12 | 2026-07-28 | 411 | 2905 | JMRQ26 | 161 | 1118 | 93.755 | 93.7625 | 0.0075 |
| 13 | 2026-07-29 | 322 | 2874 | JMRQ26 | 128 | 1030 | 93.745 | 93.755 | 0.01 |
| 14 | 2026-07-30 | 431 | 2873 | JMRU26 | 195 | 1287 | 93.745 | 93.7525 | 0.0075 |
| 15 | 2026-07-31 | 273 | 2901 | JMRU26 | 117 | 1318 | 93.66 | 93.6675 | 0.0075 |
| 16 | 2026-08-03 | 341 | 2873 | JMRU26 | 162 | 1320 | 93.6925 | 93.7 | 0.0075 |
| 17 | 2026-08-04 | 360 | 2960 | JMRU26 | 165 | 1419 | 93.545 | 93.55 | 0.005 |
| 18 | 2026-08-05 | 349 | 2928 | JMRU26 | 156 | 1406 | 93.5625 | 93.5675 | 0.005 |
| 19 | 2026-08-06 | 557 | 2907 | JMRU26 | 264 | 1416 | 93.465 | 93.475 | 0.01 |
| 20 | 2026-08-07 | 679 | 2869 | JMRU26 | 342 | 1389 | 93.55 | 93.555 | 0.005 |
| Average |   | 379 | 2889.95 |   | 176.95 | 1328.35 |   |   | 0.0077 |
| Growth by month |   |   |   |   |   |   |   |   |   |
|   | Month | Average daily volume | Open interest, last day |   |   |   |   |   |   |
|   | 2026-01-01 | 27 | 211 |   |   |   |   |   |   |
|   | 2026-02-01 | 54.4211 | 498 |   |   |   |   |   |   |
|   | 2026-03-01 | 117.409 | 1117 |   |   |   |   |   |   |
|   | 2026-04-01 | 203.714 | 1917 |   |   |   |   |   |   |
|   | 2026-05-01 | 304.95 | 2396 |   |   |   |   |   |   |
|   | 2026-06-01 | 338.048 | 2830 |   |   |   |   |   |   |
|   | 2026-07-01 | 390.091 | 2901 |   |   |   |   |   |   |
|   | 2026-08-01 | 457.2 | 2869 |   |   |   |   |   |   |
|   | January to June agree with the table on page 2 of the product guide. August runs to the 7th. |   |   |   |   |   |   |   |   |

**Sheet: Robustness**

| Robustness checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Outside the policy tests. They show how far the results depend on the sample, the overlap of windows and the window length. |   |   |   |   |   |   |
| Sample | JMR R-squared | TBA R-squared | JMR ratio | TBA ratio | Reduction: JMR whole | Reduction: proposed mix, TBA refitted |
| All 139 windows (policy basis) | 0.8927 | 0.723 | 4.9453 | 1.1486 | 0.3777 | 0.3032 |
| Non-overlapping samples: every fifth window |   |   |   |   |   |   |
| Start day 1 | 0.8569 | 0.6076 | 4.5655 | 1.0402 | 0.3962 | 0.2886 |
| Start day 2 | 0.8654 | 0.7427 | 4.631 | 1.3003 | 0.2766 | 0.3195 |
| Start day 3 | 0.94 | 0.7189 | 5.2284 | 1.251 | 0.5381 | 0.3179 |
| Start day 4 | 0.891 | 0.7419 | 5.1041 | 1.0637 | 0.3501 | 0.2886 |
| Start day 5 | 0.9193 | 0.816 | 5.3221 | 1.0853 | 0.3378 | 0.2812 |
| Lowest of five | 0.8569 | 0.6076 | 4.5655 | 1.0402 | 0.2766 | 0.2812 |
| Highest of five | 0.94 | 0.816 | 5.3221 | 1.3003 | 0.5381 | 0.3195 |
| By period |   |   |   |   |   |   |
| First 70 windows (starting Jan 12 to Apr 22) | 0.8611 | 0.725 | 4.5891 | 0.9605 | 0.2894 | 0.2864 |
| Last 69 windows (starting Apr 23 to Jul 31) | 0.9186 | 0.7627 | 5.2246 | 1.3869 | 0.4141 | 0.3158 |
| Other window lengths |   |   |   |   |   |   |
| One business day | 0.7649 | 0.6705 | 4.3002 | 1.1569 | 0.1553 |   |
| Ten business days | 0.8863 | 0.6813 | 5.2406 | 1.0484 | 0.4028 |   |
| Ratios fitted on the first 70 windows, applied to windows that start after those end (from Apr 29) |   |   |   |   |   |   |
|   | JMR whole | TBA alone | Proposed mix |   |   |   |
| JMR ratio used | 4.5891 |   | 2.1338 |   |   |   |
| TBA ratio used |   | 0.9605 | 0.5587 |   |   |   |
| Standard deviation of the unexplained change, per 100 | 0.2215 | 0.4056 | 0.2782 |   |   |   |
| Reduction against TBA alone | 0.454 |   | 0.314 |   |   |   |
| The figure quoted in the exchange guide |   |   |   |   |   |   |
| Correlation of ten-day changes, JMR and LMJ30, to June 30 | 0.8896 | Agrees with the guide (0.89). It compares JMR with its own index, not with our prices, so it is not evidence for Test A. |   |   |   |   |

… (4 more sheets in the original file: Windows\_1d\_10d, Data\_JMR, Data\_Prices, Data\_Contracts)
