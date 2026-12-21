# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DerivRisk\_RC3\_Acceptance\_Report.docx

[Open the file](output/DerivRisk_RC3_Acceptance_Report.docx) · Word document, 44 KB

**To:** Maxine Torres, Derivatives Risk Manager; Silvia Munoz, Chief Compliance Officer; the Board of the Blandwood Funds  
**From:** Edward Nakamura, Analytics Assurance, Halewood Fund Services, Inc. **Cc:** Angela Hudson; Carl Novak  
**Date:** Friday, October 23, 2026 **Tested:** build 1.0.0.2291, positions and factors at September 30, 2026

#### 1. Recommendation

| **The board’s question**        | **My recommendation**                                                                                                                                                                                        | **Date**                                                 |
|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| **Can we rely on DerivRisk?**   | **No. Do not use RC3 for any fund.** It gives the wrong limit status for two funds and understates a third fund’s exposure.                                                                                  | Now                                                      |
| **Which parts, and from when?** | **None of the five modules is accepted.** Bring all five into use together, after a corrected release passes a full retest and 20 Business Days of parallel running.                                         | Earliest Tuesday, January 5, 2027                        |
| **What about Corvid?**          | **Extend it for three months, to February 28, 2027 (USD 124,500).** Do not rely on its figures alone: it also misses the breach described below. Check it every day against the calculation in the workbook. | Corvid must receive written notice by Friday, October 30 |

**Two funds need attention before the board meets.**

- **Managed Futures Strategy was above its VaR limit on September 30: 15.55% against 15%.** RC3 shows 13.40% and Corvid 12.55%, both within the limit. Maxine should recalculate this fund today on current positions, and for each day since September 30.

- **Core Bond was above the 10% derivatives limit on September 30, at 11.09%, if Rule 18f-4 is applied.** RC3 shows 5.65%. The specification as written gives 8.71%, but it leaves out a credit hedge that the rule does not allow to be left out.

Section 4 gives the deadlines these may start. Silvia and counsel should decide which apply.

#### 2. Outcome by module

I tested 48 requirements: 26 pass, 15 fail and 7 could not be shown from this run. There are eight defects, all Severity 1. Schedule C does not allow a module to be accepted with a Severity 1 defect open, with or without conditions.

| **Module**                         | **Outcome**  | **Pass / Fail / Not demonstrated** | **Reason**                                                                                                                                                                               |
|------------------------------------|--------------|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A VaR engine**                   | Not accepted | 10 / 9 / 1                         | Five defects. They hide the Managed Futures breach and show Multi-Asset as GREEN when it is AMBER.                                                                                       |
| **B Limit monitor and escalation** | Not accepted | 6 / 2 / 3                          | The breach day counts exchange holidays. On September 9 it raised a Form N-RN alert that was not due. After a holiday it can also skip day 5 altogether, and possibly the alert with it. |
| **C Backtest**                     | Not accepted | 2 / 3 / 0                          | Each day’s loss is compared with the same day’s VaR, not the day before’s. Managed Futures has 6 exceptions and should be flagged for model review. RC3 counts 2.                        |
| **D Derivatives exposure**         | Not accepted | 4 / 1 / 2                          | Two swaps with different banks are treated as closed out. Core Bond’s exposure is understated by 3.05% of net assets.                                                                    |
| **E Platform and records**         | Not accepted | 4 / 0 / 1                          | No defect. The change log (E03) was last tested on an earlier release, which Schedule C does not allow as evidence.                                                                      |

The seven requirements not demonstrated are A20, B08, B09, B11, D03, D07 and E03. The workbook gives a test and expected result for each.

Blandwood could waive the E03 test in writing and accept Module E now. I do not recommend it: the module has no use without the others, and the test is short.

#### 3. The six funds at September 30, 2026

Status is RED above the limit and AMBER from 90% of it (change request CR-05). Corvid reports only “within limit” or not. Figures are VaR ratios unless stated.

[TABLE]

**How far you can rely on my figures.** I rebuilt every fund from the position and factor files. With the defects put into my calculation, it gives RC3’s one-day VaR to the dollar for all five VaR funds, so the defects explain the whole difference. With Corvid’s settings it gives Corvid’s figures. The development team’s own calculator agrees with me on the two funds it covered.

#### 4. Funds that need attention now

##### Managed Futures Strategy

The ninth largest loss would also put the fund over 15%, so the result does not hang on one scenario. Three points matter for what happens next:

- **It may not be new.** With the September 30 positions held fixed, the figure is above 15% for every date back to July 9. Halewood did not keep the daily positions, so I cannot confirm this. Blandwood will need to use its own records.

- **It may have ended without a trade.** Two large losses from September 2023 leave the 756-day window in early October. If nothing else changed, the figure would fall to about 14.55% (AMBER) on October 5.

- **The deadlines depend on the start date.** If the breach counts from September 30, the fifth Business Day was October 7 and Form N-RN was due October 8. If it counts from today, those dates are October 30 and November 2. Both apply only if the fund stayed above the limit throughout.

##### Core Bond

The credit index swap is dated September 21. If the rest of the fund was much the same then, it has been above 10% since that day. The fifth Business Day was September 28, and the 30 calendar days the rule allows for reducing exposure ended October 21. Closing the credit index swap would bring the fund to 8.71%. Closing the two 10-year swaps with their original banks would bring it to 8.04%. The other course is a full derivatives risk management program for this fund.

##### Equity Premium, September 2 to 9

RC3 shows a breach at about 207% on these five Business Days, and a board report and Form N-RN alert on September 9. The alert was not due: RC3 counted Labor Day, and the fund was back within its limit on the true fifth day. The breach itself may also be false. About 1,200 extra micro futures, valued at 10 times their size, would produce it. Please check that week’s positions, and what Corvid showed.

#### 5. The defects

Steps to reproduce, expected figures and corrections are in the workbook. All eight belong in one release: correcting DEF-03 or DEF-04 alone would make the Equity Premium figure less accurate than it is now.

| **Defect** | **What is wrong**                                     | **Effect at September 30**                                                           |
|------------|-------------------------------------------------------|--------------------------------------------------------------------------------------|
| **DEF-01** | History is 750 daily changes, not 756                 | VaR too low for all five VaR funds. Enough alone to hide the Managed Futures breach. |
| **DEF-02** | Yen moves applied the wrong way round                 | Managed Futures VaR too low. Enough alone to hide the breach.                        |
| **DEF-03** | Micro index future valued at 10 times its size        | Equity Premium VaR too high. Can cause a false breach.                               |
| **DEF-04** | Option volatility is not moved                        | Equity Premium VaR too low. Hidden by DEF-03.                                        |
| **DEF-05** | Credit index swaps counted in the reference portfolio | Multi-Asset and Credit Income ratios too low. Multi-Asset status wrong.              |
| **DEF-06** | Breach day counts exchange holidays                   | False alert on September 9. Could skip a required alert.                             |
| **DEF-07** | Loss compared with the same day’s VaR                 | 10 exceptions shown instead of 20. Managed Futures flag not raised.                  |
| **DEF-08** | Swaps with different banks treated as closed out      | Core Bond exposure 5.65% instead of 8.71%.                                           |

DEF-06 is the one grade open to argument. The error seen was an early alert, which alone would be Severity 2. I graded it 1 because I cannot rule out a missed alert without the code. Module B’s outcome is the same either way.

The development summary reports 20 of 21 tests passed. Six of those used earlier releases and one was not run. Others checked a setting or a total, not the result.

#### 6. Changes needed to the requirements

In three places RC3 does what the requirements say, but the requirements do not meet Rule 18f-4. These are change requests, not defects. The wording is in the workbook.

- **CR-10, Credit Income’s limit.** The higher 250% limit applies only while a closed-end fund has preferred shares outstanding. Change the limit in Corvid to 200% now.

- **CR-11, hedges in Core Bond.** Only currency and interest rate hedges may be left out. Credit hedges must count.

- **CR-12, backtest frequency.** The rule requires a backtest at least weekly. CR-07 changed it to monthly and should be reversed.

I also recommend keeping each day’s input files (CR-13) and an alert when a reported breach ends (CR-14). Under Schedule C, Halewood bears the cost of CR-10, CR-11 and CR-12, because it proposed the original wording. The cost of the other two is to be agreed.

#### 7. Corvid

Schedule C keeps Corvid in service until parallel running is complete, on January 4, 2027 at the earliest. Corvid allows one extension only, and its length is fixed when you give notice.

| **Extension**    | **Ends**          | **Fee**     | **Covers the plan (January 4)?** | **Covers one failed retest (February 5 to 12)?** |
|------------------|-------------------|-------------|----------------------------------|--------------------------------------------------|
| **One month**    | December 31, 2026 | USD 41,500  | No, one Business Day short       | No                                               |
| **Two months**   | January 31, 2027  | USD 83,000  | Yes, 18 Business Days to spare   | No                                               |
| **Three months** | February 28, 2027 | USD 124,500 | Yes, 37 Business Days to spare   | Yes                                              |

Two months is the least that works. I recommend three. RC3 came to me with no open items and has eight serious defects, so a second retest is a real possibility. The extra USD 41,500 avoids five funds having no VaR system in February. Schedule C does not say who pays the extension fee; that is for you and Angela Hudson.

**Corvid is not enough by itself.** It uses one year of history; the rule requires at least three. It holds option volatility constant, has the wrong limit for Credit Income and does not cover Core Bond. Until DerivRisk takes over:

- Run the workbook calculation each Business Day for the five VaR funds, and act on the worse of the two results. The workbook was built for one date and will need some set-up for daily use. Who runs it is for Maxine and Angela Hudson to agree.

- Add the credit index swap to Danielle Larson’s Core Bond spreadsheet.

- Run the corrected backtest weekly.

- Ask Corvid whether it can use a three-year window during the extension.

#### 8. Dates

| **Date**                   | **What happens**                                             | **Who**                |
|----------------------------|--------------------------------------------------------------|------------------------|
| **Fri, October 23**        | Test report. Recalculate Managed Futures and Core Bond       | Maxine Torres          |
| **Thu, October 29**        | Board meeting: decide on RC3, Corvid and the change requests | Board, Silvia Munoz    |
| **Fri, October 30**        | Corvid must **receive** written notice. Send it October 29   | Maxine Torres          |
| **Fri, October 30**        | Last day to decide the change requests (5 Business Days)     | Blandwood and Halewood |
| **Fri, November 20**       | Latest date for the corrected release (15 Business Days)     | Olga Jenkins           |
| **Thu, December 3**        | Full retest complete (8 Business Days)                       | Analytics Assurance    |
| **Fri, December 4**        | Parallel running starts, if the retest is passed             | Blandwood and Halewood |
| **Mon, January 4, 2027**   | 20th consecutive Business Day of parallel running            | Blandwood and Halewood |
| **Tue, January 5, 2027**   | Earliest date to rely on DerivRisk                           | Board                  |
| **Sun, February 28, 2027** | Corvid ends, if extended for three months                    | Blandwood              |

Judge parallel running against the independent calculation, not against Corvid. Corvid uses different history, so it will differ from a correct DerivRisk every day.

#### 9. Basis and limits

- I worked only from the files supplied and took positions, factor levels and net assets as correct. Without the code, the causes given for defects are inferences from the output.

- I counted CR-05, CR-06 and CR-07 as requirements because both parties approved them. Please confirm that Danielle Larson had authority to approve CR-06 and CR-07.

- The third-quarter monitor is a replay, and its Core Bond figures do not move when two swaps were closed in July and August. It may not have used each day’s positions for that fund.

- The text of Rule 18f-4 and Form N-RN was not in the folder. I have relied on my knowledge of them; counsel should confirm the points in sections 4, 6 and 7.

## DerivRisk\_RC3\_Acceptance\_Workbook.xlsx

[Open the file](output/DerivRisk_RC3_Acceptance_Workbook.xlsx) · Excel workbook, 2.2 MB

**Sheet: Start here**

| DerivRisk 1.0 RC3: acceptance test workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Halewood Analytics Assurance for Blandwood Capital Advisors. Report date Friday, October 23, 2026. Valuation date September 30, 2026. |   |   |   |   |   |   |
| Result by module |   |   |   |   |   |   |
| Module | Pass | Fail | Not demonstrated | Severity 1 defects | Outcome | Reason |
| Module A: VaR engine | 10 | 9 | 1 | 5 | Not accepted | Five defects. Wrong status for Managed Futures and Multi-Asset. A20 also needs a test. |
| Module B: Limit monitor and escalation | 6 | 2 | 3 | 1 | Not accepted | Holiday error in the breach day. B08, B09 and B11 also need a test. |
| Module C: Backtest | 2 | 3 | 0 | 1 | Not accepted | Wrong day's VaR used. A required model review flag was not raised. |
| Module D: Derivatives exposure (LDU) | 4 | 1 | 2 | 1 | Not accepted | Exposure understated. D03 and D07 also need a test. |
| Module E: Platform and records | 4 | 0 | 1 | 0 | Not accepted | No defect. E03 was last tested on RC2, so Schedule C 2.3 does not allow acceptance yet. |
| Total | 26 | 15 | 7 | 8 |   | 48 requirements |
| Two funds need attention now |   |   |   |   |   |   |
| Managed Futures Strategy: Fund VaR 15.55% against a 15% limit at 30 September. RC3 and Corvid both show it within the limit. |   |   |   |   |   |   |
| Core Bond: derivatives exposure 11.09% against 10% at 30 September when the rule on hedges is applied. The specification as written gives 8.71%. |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |
| Requirements | 48 requirements with finding and evidence |   |   |   |   |   |
| Fund results | RC3, Corvid and own figures, and the steps from RC3's figure to mine |   |   |   |   |   |
| Defects | 8 defects, all Severity 1, with steps to reproduce |   |   |   |   |   |
| Change requests | 5 proposals with wording, and 6 observations |   |   |   |   |   |
| Tests to run | 7 tests for requirements not demonstrated, 5 extra checks, expected retest figures |   |   |   |   |   |
| Monitor check | Breach day recount |   |   |   |   |   |
| Backtest | Exception recount, live formulas |   |   |   |   |   |
| Reproducing RC3 | Proof that the defects explain RC3's figures; Corvid reproduced |   |   |   |   |   |
| QA tests | What each development test shows |   |   |   |   |   |
| Dates | Schedule, Corvid extension and breach clocks, live formulas |   |   |   |   |   |
| BGEF, BMAF, BMFS, BCIF, BCBF, BEPF | Calculation for each fund, live formulas |   |   |   |   |   |
| BEPF options | Option revaluation |   |   |   |   |   |
| Positions, Changes, Factors | Inputs |   |   |   |   |   |
| Conventions and assumptions |   |   |   |   |   |   |
| Blue figures are inputs from the files supplied. Black figures are formulas. Dates taken from the files are shown as year-month-day. |   |   |   |   |   |   |
| A requirement is Fail if the result RC3 gives for it is wrong, even where the cause sits under another requirement. "Root" marks where the cause sits. 8 of the 15 Fails are roots; the other 7 follow from them. |   |   |   |   |   |   |
| A Pass needs evidence from RC3 itself (Schedule C 2.2). Where I relied on a development test, the sheet says so. |   |   |   |   |   |   |
| Approved change requests count as Requirements even where the URS has not been updated (Schedule C 1.2). This applies to CR-05, CR-06 and CR-07. |   |   |   |   |   |   |
| I compared the calculation in this workbook with a separate one in Python. They agree to the dollar on one-day VaR for all five VaR funds. |   |   |   |   |   |   |
| The calculation is set up for 30 September. To use it for another date, replace the Positions, Factors and net asset inputs, and check that every position falls in one of the risk groups on its fund sheet. A new currency, index or curve needs a new column. |   |   |   |   |   |   |
| Position, net asset and factor files are taken as correct. Net assets, market values, exchange rates and option prices agree with each other across the files. |   |   |   |   |   |   |
| References to Rule 18f-4 and Form N-RN are from general knowledge. The text was not in the folder. Counsel should confirm them before they are relied on. |   |   |   |   |   |   |

**Sheet: Requirements**

| Every requirement, as amended, with finding and evidence |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| URS v1.2 with approved CR-05, CR-06 and CR-07. All evidence is from build 1.0.0.2291 (RC3) unless stated. |   |   |   |   |   |   |   |
| ID | Requirement as amended | Amendment | Finding | Own fault or follows another | Evidence from RC3 | Development QA evidence | See |
| Module A: VaR engine |   |   |   |   |   |   |   |
| A01 | VaR is by historical simulation using the most recent 756 daily factor changes, ending on the valuation date. | CR-03 (in v1.2). CR-04 was withdrawn and does not apply. | Fail | Root | RC3 scenario export has 750 rows, 2023-10-04 to 2026-09-30. The 756th change back is 2023-09-26. One of the six missing dates, 2023-09-28, is among the three largest losses for all five VaR funds. Equal weighting is confirmed. | T-02, RC3: read back the setting LOOKBACK = 3Y. It did not count the scenarios. | DEF-01 |
| A02 | Confidence level is 99%. One-day VaR is the 8th largest loss of the 756 scenarios. No interpolation. | CR-03 (in v1.2) | Fail | Follows DEF-01 | For all five VaR funds the one-day VaR equals the 8th largest loss in RC3's own export to the dollar, so rank and no interpolation are right. It is the 8th of 750, not of 756, which can only be equal to or lower than the required figure. | T-01, RC3: two funds, figures within tolerance. | DEF-01 |
| A03 | The horizon is 20 trading days. The one-day figure is multiplied by the square root of 20. | As in v1.2 | Pass | - | One-day VaR × √20 ÷ net assets reproduces the 20-day percentage in the 30 Sep run for all five VaR funds, and in all 320 fund-days in the third-quarter monitor (largest difference 0.005, which is rounding). | T-01, RC3 | Fund results |
| A04 | Factor changes are relative for equity, currency and commodity factors, and absolute for yields, spreads and implied volatility. They are applied to the level on the valuation date. | As in v1.2 | Pass | - | Every book that does not contain a defect is reproduced to within USD 1 in all 750 scenarios using these conventions. Implied volatility is not moved at all in RC3; that is recorded at A12 and the convention is re-checked in extra check X-1. | None specific | Reproducing RC3; X-1 |
| A05 | Equity positions are revalued by beta to the assigned index and translated to US dollars at the scenario exchange rate. | As in v1.2 | Fail | Follows DEF-02 | US dollar, euro and sterling equities are reproduced to within USD 1. Global Equity's yen equities are translated the wrong way: on 2024-04-26 the equity book shows +78,709,999 against +71,439,569. | T-01, RC3: fund total only. The error is hidden there by the yen forwards. | DEF-02 |
| A06 | Exchange rates are stored as quoted in the market. Positions are translated to US dollars correctly whichever way the pair is quoted. | As in v1.2 | Fail | Root | USDJPY is quoted as yen per dollar. RC3 applies its relative change without inverting it, so a weaker yen produces a gain on yen assets. USDCAD, quoted the same way round, is handled correctly. EUR, GBP and AUD are correct. | No test listed | DEF-02 |
| A07 | Bonds are revalued by duration, convexity and, where a spread factor is assigned, spread duration. | As in v1.2 | Pass | - | Multi-Asset, Credit Income and Managed Futures bond books reproduced to within USD 1 in all 750 scenarios (65 bonds, US dollar only). Core Bond's euro and sterling bonds are not in the VaR run: see extra check X-2. | None specific | Reproducing RC3; X-2 |
| A08 | Futures are revalued using the contract size in the security master. | As in v1.2 | Fail | Root | BEPF-0051 (US Large Cap Index Micro future) has contract size 5 in the position file. RC3 revalues it at 50. The Equity Premium futures book is 3.57 times too large in every scenario: (95 × 50 + 380 × 50) ÷ (95 × 50 + 380 × 5). All other futures lines in the VaR funds are correct. | T-03, RC3: read back one contract, the full-size future (50). | DEF-03 |
| A09 | Currency forwards are revalued at the scenario exchange rate. | As in v1.2 | Fail | Follows DEF-02 | EUR, GBP, AUD and CAD forwards are correct. The yen forwards BGEF-0062, BGEF-0063 and BMFS-0018 have the wrong sign in every scenario. | No test listed | DEF-02 |
| A10 | Interest rate swaps are revalued by duration to the assigned swap rate. | As in v1.2 | Pass | - | Multi-Asset swap book (BMAF-0065) reproduced to within USD 1 in all 750 scenarios. | No test listed | Reproducing RC3 |
| A11 | Credit index swaps are revalued by spread duration to the assigned index spread. | As in v1.2 | Pass | - | Multi-Asset and Credit Income credit index books (BMAF-0066, BCIF-0041) reproduced to within USD 1 in all 750 scenarios. | No test listed | Reproducing RC3 |
| A12 | Options are fully revalued in each scenario (Black-Scholes), with both the underlying level and implied volatility moved. | CR-02 (in v1.1) | Fail | Root | The Equity Premium option book is reproduced to within USD 1 only if implied volatility is held constant. On 2025-12-24 (index −5.30%, volatility +7.71 points) RC3 shows −5,778,075; the required figure is −11,201,941. | T-04, RC1: earlier release, and moved the underlying only. | DEF-04 |
| A13 | Cash equivalents and Treasury bills (asset class MM) carry no price risk in release 1.0. | As in v1.2 | Pass | - | The Global Equity and Equity Premium FI books hold only MM lines and are zero in all 750 scenarios. The other funds' FI books are reproduced with MM at zero. | None specific | Reproducing RC3 |
| A14 | Where the reference portfolio is a designated index, Reference VaR is calculated on the index with the same model, window and horizon as Fund VaR. | As in v1.2 | Pass | - | The index returns in the export match the factor file. 11.26% (EQ\_ACWI) and 13.01% (EQ\_US\_LC) are reproduced on the same 750 changes as Fund VaR. On 756 changes they are 11.39% and 13.02%. | T-05, RC3: checked only that a figure was present. | Fund results |
| A15 | Where the reference portfolio is the fund's own securities portfolio, it contains the fund's securities and other investments and leaves out all derivatives transactions. | As in v1.2 | Fail | Root | BMAF\_REF and BCIF\_REF equal securities plus the CDX book to within USD 1 in all 750 scenarios. Credit index swaps are derivatives. Multi-Asset's ratio becomes 173.1% (GREEN) instead of 191.5% (AMBER). | T-05, RC3: checked only that a figure was present. | DEF-05 |
| A16 | Fund VaR is expressed as a percentage of the fund's net assets. Reference VaR is expressed as a percentage of the index level (designated index) or of the fund's net assets (securities portfolio). | As in v1.2 | Pass | - | Denominators confirmed by recalculation for all five VaR funds. Net assets agree with the set-up file and with positions plus other net assets less borrowings. | T-01, T-05, RC3 | Fund results |
| A17 | VaR percentages are shown to two decimals and the VaR ratio to one decimal. | CR-01 (in v1.1) | Pass | - | Fund summary is formatted 0.00 for VaR and 0.0 for the ratio. The monitor CSV holds the same precision but drops trailing zeros (13.9 for 13.90), which is normal for CSV. | None specific | RC3\_run, Fund summary |
| A18 | Fund VaR for each fund is within 1.0% (relative) of an independent calculation on the same inputs. | As in v1.2 | Fail | Follows DEF-01, 02, 03, 04 | Difference from my figure: Global Equity −0.9%, Multi-Asset −1.1%, Managed Futures −13.8%, Credit Income −2.5%, Equity Premium −0.3%. Three of five are outside tolerance. The two inside are so because errors offset. | T-01, RC3: tested Global Equity and Equity Premium only. Its calculator figures (13.50%, 17.60%) agree with mine. | Fund results |
| A19 | Scenario profit and loss is exportable by fund and book for every scenario in the window. | As in v1.2 | Pass | - | Export received, by fund and book, for every scenario RC3 ran. Books add to fund totals (within USD 2 rounding). Its 750 rows reflect A01. Core Bond is not in it because no VaR is run for that fund. | T-21, RC3 | RC3\_scenario\_pnl |
| A20 | If a factor level is missing the prior level is carried forward and the run log shows a warning. | As in v1.2 | Not demonstrated | - | The factor file has no gaps (815 dates, 28 factors, every NYSE trading day) and the run shows 0 warnings, so the rule was not exercised. | T-06, RC2: earlier release, does not count (Schedule C 2.2). | Test N-1 |
| Module B: Limit monitor and escalation |   |   |   |   |   |   |   |
| B01 | Each fund is tested under the regime set for it: relative VaR, absolute VaR or LDU. | As in v1.2 | Pass | - | Regime in the 30 Sep run and in all 384 monitor rows agrees with the set-up file for all six funds. | T-07, RC3 | RC3\_run; monitor |
| B02 | VaR limits are: open-end funds, 200% relative or 15% absolute; closed-end funds, 250% relative or 20% absolute. | As in v1.2 | Pass | - | RC3 applies the limits as written, including 250% for Credit Income. The wording itself is wrong for Credit Income since 15 Sep 2026: see CR-10. No fund uses the closed-end absolute limit (extra check X-4). | T-07, RC3: agreed to set-up, not to the rule. | CR-10; X-4 |
| B03 | The test is run at least once each Business Day. | As in v1.2 | Pass | - | The monitor has one row per fund for each of the 64 Business Days from 1 Jul to 30 Sep and none for 3 Jul or 7 Sep. It is a replay run on 1 Oct; the live schedule rests on T-17. See observation O-1 on the Core Bond rows. | T-17, RC3: ten overnight runs on ten Business Days. | Monitor check |
| B04 | Status is RED above the limit, AMBER from 90% of the limit up to and including the limit, and GREEN below that. | CR-05 (approved 12 Jun 2026, not yet in the URS) | Pass | - | All 384 monitor statuses recalculated from RC3's own figures at the 90% threshold: no differences. The rule is right; several figures fed into it are not. A figure exactly at the limit did not occur (extra check X-3). | T-07, RC3 | Monitor check; X-3 |
| B05 | On the day a fund is first RED the breach day is 0. It then rises by one each Business Day while the fund stays RED. | As in v1.2 | Fail | Root | Equity Premium was RED from 2 Sep 2026. The breach day goes from 2 on Friday 4 Sep to 4 on Tuesday 8 Sep. It should be 3: Monday 7 Sep was Labor Day. | T-08, RC3: replayed 10 to 17 Aug, a period with no holiday. | DEF-06 |
| B06 | If a fund is still RED on breach day 5, the system raises BOARD-RPT and NRN-DUE. NRN-DUE carries the date of the next Business Day. A BREACH-NOTICE is raised on breach day 0. | As in v1.2 | Fail | Follows DEF-06 | BREACH-NOTICE on day 0 is correct (14 Jul, 2 Sep) and the NRN-DUE date is the next Business Day. But both day-5 alerts were raised on 9 Sep, which was breach day 4. The fund was GREEN on the true day 5 (10 Sep), so neither was due. | T-08, RC3: no holiday in the period. | DEF-06 |
| B07 | When the fund returns to AMBER or GREEN the breach day is cleared. | As in v1.2 | Pass | - | Managed Futures cleared to AMBER on 16 Jul; Equity Premium cleared to GREEN on 10 Sep. The breach day is blank from those dates. | None specific | Monitor check; CR-14 |
| B08 | A fund that goes RED again after clearing starts a new count from 0. | As in v1.2 | Not demonstrated | - | No fund was RED twice in the quarter. | T-09, RC2: earlier release, does not count. | Test N-2 |
| B09 | The same count runs for an LDU fund whose derivatives exposure is above its limit. On breach day 5 the system raises LDU-EXC. | As in v1.2 | Not demonstrated | - | Core Bond is GREEN on all 64 days in RC3. No LDU count or LDU-EXC alert was produced. | T-10: marked Pass but not run. Shared code is not evidence, and the shared count is defective (DEF-06). | Test N-3 |
| B10 | Alerts reach every named recipient within 15 minutes. The recipients of all alerts include the Blandwood fund operations mailbox. | CR-06 (approved 24 Jun 2026, not yet in the URS) | Pass | - | Rests on T-11. The set-up lists four recipients including Fund Operations (CR-06). Please confirm that the fourth entry delivers to the shared mailbox and not only to Danielle Larson: see observation O-4. | T-11, RC3: 40 alerts to four named recipients, slowest 3 min 12 s. | O-4 |
| B11 | A manual change to a status needs a second approver. | As in v1.2 | Not demonstrated | - | No manual change was made in the run. | T-12, RC2: earlier release, does not count. | Test N-4 |
| Module C: Backtest |   |   |   |   |   |   |   |
| C01 | The backtest is run on the last Business Day of each month. | CR-07 (approved 9 Jul 2026, not yet in the URS) | Pass | - | Run information shows runs on 31 Aug and 30 Sep 2026, as CR-07 requires. CR-07 itself conflicts with Rule 18f-4, which requires a backtest at least weekly: see CR-12. | None specific | CR-12 |
| C02 | The fund's gain or loss on each Business Day T is compared with the one-day 99% VaR calculated at the close of the Business Day before T. | As in v1.2 | Fail | Root | RC3's exception flag matches a comparison with the VaR of the same day T on all 1,260 fund-days. It does not match the prior day's VaR. A large loss raises that day's VaR and so hides itself. | T-13, RC3: checked the flag against the columns on the same row, which repeats the error. | DEF-07 |
| C03 | An exception is recorded where the loss is greater than that VaR. | As in v1.2 | Fail | Follows DEF-07 | RC3 records 10 exceptions. Against the prior day's VaR there are 20. | T-13, RC3: as above. | DEF-07 |
| C04 | Exceptions are counted over the trailing 252 Business Days. Five or more flags the fund for a model review. | As in v1.2 | Fail | Follows DEF-07 | The export covers the right 252 days. Managed Futures has 6 exceptions against the prior day's VaR, so a model review flag was due. RC3 counts 2 and raised none. | T-13, RC3: as above. | DEF-07 |
| C05 | Daily profit and loss, VaR and the exception flag are exportable. | As in v1.2 | Pass | - | Export received: 253 dates for five funds, all three fields. Its net assets and VaR agree with the monitor. | T-21, RC3 | Backtest |
| Module D: Derivatives exposure (LDU) |   |   |   |   |   |   |   |
| D01 | Derivatives exposure is the sum of the absolute notional amounts of the fund's derivatives. Long and short positions are not netted. | CR-09 (netting) was rejected and does not apply. | Pass | - | Gross exposure of 219,294,897 recalculated to the dollar. The short bond future adds to it. | T-14, RC3: the report adds across and down. Did not test the content. | BCBF |
| D02 | Interest rate derivatives are converted to 10-year equivalents: notional × modified duration ÷ 8.10. Notional of a future is contracts × contract size. Currency forwards are converted to US dollars at spot. | As in v1.2 | Pass | - | 145,750,617 (interest rate) and 50,544,280 (currency) recalculated to the dollar. | T-14, RC3: as above. | BCBF |
| D03 | Options are delta-adjusted. | As in v1.2 | Not demonstrated | - | Core Bond holds no options. | T-15, RC1: earlier release, does not count. One delta only. | Test N-5 |
| D04 | Positions that have been closed out are left out where the closing trade is with the same counterparty and no credit or market exposure remains. | As in v1.2 | Fail | Root | RC3 leaves out BCBF-0054 (Harwick Bank NA) and BCBF-0055 (Northmark Bank plc) as a closed-out pair. The counterparties differ. Exposure is understated by 29,481,481, or 3.05% of net assets. The Tidewell pair (BCBF-0052/0053) is correctly left out. | T-14, RC3: as above. | DEF-08 |
| D05 | Positions marked by the Adviser as hedges (hedge\_flag = Y) are left out, provided their notional is not more than 110% of the value of the hedged positions. | As in v1.2 | Pass | - | All four marked lines are left out, as written. I checked each against the 110% cap: 103.3%, 104.4%, 80.5%, 38.6%. No line exceeds it, so RC3's own cap test was not exercised (extra check X-5). The wording lets a credit hedge be left out, which the rule does not: see CR-11. | T-14, RC3: as above. | CR-11; X-5 |
| D06 | The total is compared with 10% of net assets and given a status under B04. | CR-05 changes the AMBER threshold to 90%. | Pass | - | 5.65% against 10% gives GREEN. The comparison is right; the 5.65% is not (D04). AMBER and RED are covered by tests N-3, N-5 and N-6. | T-07, RC3 | BCBF |
| D07 | The value of assets sold short and, where so elected, reverse repurchase proceeds are included. | As in v1.2 | Not demonstrated | - | Core Bond has no short sales or reverse repurchase agreements. | T-16: not run. | Test N-6 |
| Module E: Platform and records |   |   |   |   |   |   |   |
| E01 | The overnight run is complete by 7:00 a.m. Eastern. | As in v1.2 | Pass | - | The 30 Sep run finished at 5:37 a.m. Eastern on 1 Oct. | T-17, RC3: ten runs, latest finish 5:41 a.m. | RC3\_run |
| E02 | Access is by role: viewer, analyst, approver, administrator. | As in v1.2 | Pass | - | Rests on T-18. | T-18, RC3: four roles against 22 functions. | QA tests |
| E03 | Every change to set-up data is logged with user, time, old value and new value. | As in v1.2 | Not demonstrated | - | No set-up change log was supplied with the run. | T-19, RC2: earlier release, does not count. | Test N-7 |
| E04 | Results and alerts are kept for at least five years. | As in v1.2 | Pass | - | Rests on T-20. It is a setting read-back, so please ask for one archived result to be retrieved at the retest. Daily position files are not results and are not being kept: see CR-13. | T-20, RC3: retention setting 7 years. | CR-13 |
| E05 | All result tables export to CSV or Excel. | As in v1.2 | Pass | - | The summary, exposure, monitor, backtest and scenario tables were all supplied as CSV or Excel and open correctly. | T-21, RC3 | Files received |

**Sheet: Fund results**

| Six funds at September 30, 2026: RC3, Corvid and independent calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Own figures are live links to the fund sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fund | Measure | Limit as RC3 holds it, % | Limit under the rule, % | RC3 figure | RC3 status | Corvid figure | Corvid status | Own figure | Own status | Own figure: Fund VaR / Reference VaR, % | Own one-day VaR, USD | RC3 Fund VaR vs own (A18, limit ±1.0%) | Why they differ |
| BGEF Global Equity | VaR ratio, % | 200 | 200 | 118.8 | GREEN | 118.1 | Within limit | 118.529 | GREEN | 13.50 / 11.39 | 37,276,941.94 | -0.0085 | RC3 uses 750 changes, not 756. Its yen error cancels between yen equities and yen forwards. Corvid uses 252 changes. |
| BMAF Multi-Asset | VaR ratio, % | 200 | 200 | 173.1 | GREEN | 176.4 | Within limit | 191.517 | AMBER | 13.13 / 6.86 | 25,061,457.37 | -0.0109 | RC3 counts credit index swaps in the reference portfolio, which lowers the ratio, and uses 750 changes. Corvid's reference is right but its 252-change window misses older losses. |
| BMFS Managed Futures Strategy | Fund VaR, 20-day, % of net assets | 15 | 15 | 13.4 | GREEN | 12.55 | Within limit | 15.5469 | RED | 15.55 / none | 14,132,222.63 | -0.1381 | RC3 values the yen forward the wrong way round and uses 750 changes. Either error alone is enough to hide the breach. Corvid's 252-change window misses most of the large losses of 2023 to 2025. |
| BCIF Credit Income | VaR ratio, % | 250 | 200 | 110.1 | GREEN | 124 | Within limit | 162.213 | GREEN | 7.92 / 4.88 | 4,769,404.16 | -0.0247 | RC3 counts credit index swaps in the reference portfolio and uses 750 changes. Corvid uses 252 changes. Both hold a 250% limit that lapsed when the preferred shares were redeemed on 15 Sep. |
| BCBF Core Bond | Derivatives exposure, % of net assets (spec as written) | 10 | 10 | 5.65 | GREEN | 8.71 | Within limit (spreadsheet) | 8.7069 | GREEN |   |   |   | RC3 leaves out two swaps with different counterparties as if closed out. The Corvid column is Danielle Larson's spreadsheet, which follows the specification. The second line applies the rule, which counts the credit index swap. |
| BCBF Core Bond | Derivatives exposure, % of net assets (under the rule, CR-11) | 10 | 10 | 5.65 | GREEN | 8.71 | Within limit (spreadsheet) | 11.0901 | RED |   |   |   | As above. Adds USD 23,000,000 for BCBF-0056. |
| BEPF Equity Premium | VaR ratio, % | 200 | 200 | 135 | GREEN | 111.2 | Within limit | 135.153 | GREEN | 17.60 / 13.02 | 21,209,715.96 | -0.0029 | RC3 is right by accident: the micro future at 10 times its size offsets the missing volatility shock. Corvid uses 252 changes and holds volatility constant. |
| Status: RED above the limit; AMBER from 90% of the limit (CR-05). Credit Income's own status is GREEN under either limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From the RC3 figure to mine: correcting one defect at a time, in this order |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fund | Measure | RC3 | + DEF-01 window 756 | + DEF-02 yen | + DEF-03 micro future | + DEF-04 volatility | + DEF-05 reference | Own |   |   |   |   |   |
| BGEF | Fund VaR, % | 13.38 | 13.49 | 13.5 |   |   |   | 13.5 |   |   |   |   |   |
| BMAF | VaR ratio, % | 173.1 | 165.3 |   |   |   | 191.5 | 191.5 |   |   |   |   |   |
| BMFS | Fund VaR, % | 13.4 | 14.02 | 15.55 |   |   |   | 15.55 |   |   |   |   |   |
| BCIF | VaR ratio, % | 110.1 | 105.8 |   |   |   | 162.2 | 162.2 |   |   |   |   |   |
| BEPF | VaR ratio, % | 135 | 137.2 |   | 117.2 | 135.2 |   | 135.2 |   |   |   |   |   |
| Blank: the defect does not affect that fund. Core Bond: 5.65% + DEF-08 3.05 points = 8.71% (rounded); + CR-11 2.38 points = 11.09%. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Defects**

| Defects graded under Schedule C, section 3 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Expected values use the September 30 position and factor files. Causes are inferred from the output; the code was not available. |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Defect | Module | Severity | Requirements not met | Why this grade | Steps to reproduce | Expected | RC3 gives | Likely cause | Correction needed | Pass at retest if | Until corrected |
| DEF-01 | Scenario window is 750 changes, not 756 | A | 1 | A01, A02, A18 | 3.1(a). VaR is the same or lower, never higher. With every other defect fixed, Managed Futures would still show 14.55% AMBER instead of 15.55% RED. | 1. Run RC3 for 2026-09-30 with LOOKBACK = 3Y.<br>2. Export scenario P&amp;L and count the rows.<br>3. Compare the first scenario date with the factor file. | 756 rows. First scenario 2023-09-26 (levels of 2023-09-25 to 2023-09-26). | 750 rows. First scenario 2023-10-04. Missing: 2023-09-26, 09-27, 09-28, 09-29, 10-02, 10-03. | Probably 3Y is read as 3 × 250 days. (Inference: I have not seen the code.) | Set the window as a count of 756 daily changes. Fail the run if fewer are available. | Export has 756 rows from 2023-09-26. One-day VaR equals the 8th largest loss in it. | Use the independent calculation in this workbook. |
| DEF-02 | Yen exchange rate change applied the wrong way round | A | 1 | A05, A06, A09, A18 | 3.1(a). VaR materially understated and wrong status: with every other defect fixed, Managed Futures would still show 14.02% AMBER instead of 15.55% RED. | 1. Take scenario 2024-04-26: USDJPY 140.55 to 143.75.<br>2. Take BMFS-0018: −20,000,000,000 JPY × 0.00672857.<br>3. Compare BMFS\_FXF for that date.<br>4. Repeat for BGEF\_EQ and BGEF\_FXF. | Change in USD value of JPY = 140.55 ÷ 143.75 − 1 = −2.2261%.<br>BMFS-0018: +2,995,676. BMFS\_FXF: +3,818,875.<br>BGEF\_EQ: +71,439,569. BGEF\_FXF: +1,613,853. | RC3 uses +2.2768%.<br>BMFS-0018: −3,063,881 (implied). BMFS\_FXF: −2,240,683.<br>BGEF\_EQ: +78,709,999. BGEF\_FXF: −5,294,043. | USDJPY is treated as USD per JPY. USDCAD is inverted correctly, so this looks like a quote-direction entry for one pair, not a general fault. (Inference.) | For pairs quoted as foreign currency per USD use fx = old level ÷ new level − 1. Hold the quote direction in the factor table for every pair and test each one. | The four figures above to within USD 1. Add one equity and one forward test for each of the five pairs. | Use the independent calculation in this workbook. |
| DEF-03 | Micro index future revalued at 10 times its contract size | A | 1 | A08, A18 | 3.1(a). Could give a wrong status in ordinary use: a false RED on a long position, or a hidden breach where micro futures are sold as a hedge. Today it overstates Equity Premium and hides DEF-04. | 1. Take BEPF-0051: 380 contracts, price 6321.25, contract size 5 in the position file.<br>2. Take scenario 2025-12-24: EQ\_US\_LC −5.3030%.<br>3. Compare BEPF\_FUT. | BEPF\_FUT = (95 × 50 + 380 × 5) × 6321.25 × −5.3030% = −2,229,186. | BEPF\_FUT = −7,961,380, which is (95 × 50 + 380 × 50) × 6321.25 × −5.3030%. The ratio is 3.571 in every scenario. | The contract size is probably looked up by underlying index and not by the line's own security master entry. (Inference.) | Read contract\_size from the position line. Reject a run where the line and any internal table disagree. | BEPF\_FUT −2,229,186 on 2025-12-24. Release together with DEF-04: fixing this alone lowers the ratio to about 115% against a correct 135.2%. | Use the independent calculation in this workbook. |
| DEF-04 | Implied volatility is not moved when options are revalued | A | 1 | A12, A18 | 3.1(a). VaR materially understated for a fund that sells options. With DEF-01 and DEF-03 fixed and this one left, Equity Premium shows 15.26% instead of 17.60%. | 1. Take scenario 2025-12-24: EQ\_US\_LC −5.3030%, VOL\_US\_LC +7.71 points.<br>2. Revalue BEPF-0043 to BEPF-0049 under Appendix A.<br>3. Compare BEPF\_OPT.<br>Single-line check: BEPF-0048, index −5%, volatility +5 points. | BEPF\_OPT = −11,201,941.<br>BEPF-0048 single-line check: −3,947,598 (−2,403,302 if volatility is held). | BEPF\_OPT = −5,778,075. The whole option book matches to within USD 1 in all 750 scenarios if volatility is held at its 30 Sep level. | CR-02 asked for full revaluation with volatility moved. The revaluation was built; the volatility shock was not connected. (Inference.) | Pass the absolute change in vol\_factor to each option: new volatility = implied\_vol + Δσ, floor 1%. | BEPF\_OPT −11,201,941 on 2025-12-24 and −4,617,661 on 2025-02-05. Fixing this alone raises the ratio to about 152%: release with DEF-03. | Use the independent calculation in this workbook. |
| DEF-05 | Credit index swaps counted in the reference portfolio | A | 1 | A15 | 3.1(a). Wrong limit status on 30 Sep: Multi-Asset shows GREEN at 173.1% and should be AMBER at 191.5%. The larger the swap, the lower the ratio looks. | 1. Take BMAF\_REF and BCIF\_REF in the export.<br>2. Compare with EQ + FI and with EQ + FI + CDX, for example on 2025-12-24. | BMAF\_REF = EQ + FI = −20,643,037.<br>BCIF\_REF = FI = −1,485,146. | BMAF\_REF = −24,994,100 = EQ + FI + CDX.<br>BCIF\_REF = −4,796,886 = FI + CDX.<br>Same pattern in all 750 scenarios. | The reference filter probably lists derivative asset classes to leave out and omits CDX. (Inference.) | Build the reference from asset classes EQ, FI and MM only. Treat any other class as a derivative unless set up otherwise. | Reference VaR, 756 changes: Multi-Asset 6.86%, Credit Income 4.88%. Ratios 191.5% and 162.2%. | Use the independent calculation in this workbook. |
| DEF-06 | Breach day counts exchange holidays | B | 1 | B05, B06 (and B09, which shares the count) | 3.1(a). The error seen was an early, false alert. But the count also skips a number after a holiday. A breach that starts on Monday 31 Aug would go from 4 on Friday 4 Sep to 6 on Tuesday 8 Sep and never be 5. If the alert tests for exactly 5 it would not be raised. I cannot rule that out, so … | 1. Replay BEPF for 2026-09-02 to 2026-09-10 (RED on 2, 3, 4, 8, 9 Sep).<br>2. Replay a test fund RED from 2026-08-31 to 2026-09-09. | 1. Breach days 0, 1, 2, 3, 4, then cleared on 10 Sep. No BOARD-RPT or NRN-DUE.<br>2. Breach days 0, 1, 2, 3, 4 (Fri), 5 (Tue 8 Sep), 6. BOARD-RPT and NRN-DUE 2026-09-09 raised on 8 Sep. | 1. Breach days 0, 1, 2, 4, 5. BOARD-RPT and NRN-DUE 2026-09-10 raised on 9 Sep.<br>2. Not run on RC3. | The count uses weekdays and not the NYSE calendar. The NRN-DUE date may use the same calendar. (Inference.) | Count NYSE trading days for the breach day and the NRN-DUE date. Raise day-5 alerts when the count is 5 or more and the alert has not yet been raised. | Both replays above. Repeat across Thanksgiving (26 Nov 2026). | Count Business Days by hand from the NYSE calendar for any RED fund. |
| DEF-07 | Backtest compares each day's loss with the same day's VaR | C | 1 | C02, C03, C04 | 3.1(a). Fails to raise a required flag: Managed Futures has 6 exceptions in 252 days against a threshold of 5. RC3 shows 2. | 1. Take RC3\_backtest\_252d.csv.<br>2. For each fund, compare pnl\_usd on T with var\_1d\_99\_usd on the row before.<br>3. Count losses greater than that VaR. | Exceptions: BGEF 3, BMAF 3, BMFS 6, BCIF 4, BEPF 4. Total 20.<br>BMFS dates: 2025-11-19, 2025-12-24, 2026-01-23, 2026-03-05, 2026-05-11, 2026-06-04. Flag for model review. | Exceptions: BGEF 2, BMAF 1, BMFS 2, BCIF 2, BEPF 3. Total 10. No flag.<br>The flag matches the same-row VaR on all 1,260 fund-days. | The join between P&amp;L and VaR uses the same date with no one-day lag. (Inference.) | Compare P&amp;L on T with the VaR at the close of the previous NYSE trading day. Export that VaR as its own column. | The counts above from the same file. Counts on corrected VaR will differ and need the daily positions. | Use the sheet 'Backtest' in this workbook, weekly. |
| DEF-08 | Swaps with different counterparties treated as closed out | D | 1 | D04 | 3.1(a). Exposure materially understated: 5.65% reported against 8.71% under the specification as written. In ordinary use this can hide a breach of the 10% limit. | 1. Run the exposure report for BCBF at 2026-09-30.<br>2. Compare the closed-out line with the counterparties of BCBF-0052/0053 and BCBF-0054/0055. | Closed-out deduction 26,049,383 (Tidewell pair only). Exposure 84,027,160, or 8.71%. | Closed-out deduction 55,530,864. This also takes out 2 × 15,000,000 × 7.96 ÷ 8.10 = 29,481,481. Exposure 54,545,679, or 5.65%. | Trades are probably matched on size, rate and maturity but not on counterparty. (Inference.) | Add counterparty to the match. Leave a pair in if the counterparties differ. | Exposure 8.71% under D05 as written, 11.09% under proposed CR-11. | Use the sheet 'BCBF' in this workbook, daily. |
| No Severity 2 or 3 defects were found. |   |   |   |   |   |   |   |   |   |   |   |   |
| DEF-03 and DEF-04 offset each other on Equity Premium. DEF-01 and DEF-02 each hide the Managed Futures breach. All corrections should go into one release, as Schedule C 6.1 intends. |   |   |   |   |   |   |   |   |   |   |   |   |
| The last column is an interim step for Blandwood. It does not make a module "accepted with conditions": Schedule C allows that only for Severity 2 defects. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Change requests**

| Proposed changes to the Requirements (Schedule C, section 5) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Decision due within 5 Business Days of the report: Friday, October 30, 2026. Regulatory references are from general knowledge of the rule; its text was not in the folder. Counsel should confirm them. |   |   |   |   |   |   |   |
| No. | Requirement | Priority | Present wording | Proposed wording | Why | Effect on September 30 | Cost under Schedule C 5.2 |
| CR-10 | B02 | Essential before production | VaR limits are: open-end funds, 200% relative or 15% absolute; closed-end funds, 250% relative or 20% absolute. | VaR limits are 200% relative or 15% absolute. They are 250% relative or 20% absolute only for a closed-end fund that, on the test date, has outstanding shares of a senior security that is a stock (for example, preferred shares). Borrowings do not count as stock. The fund set-up holds a dated field … | Rule 18f-4(c)(2)(i) gives the higher limit only while preferred shares are outstanding. Credit Income redeemed its last preferred shares on 15 Sep 2026, so its limit is 200%, not 250%. The bank facility is debt and does not change this. | Limit 200% from 15 Sep 2026. Status stays GREEN: 162.2% against an AMBER level of 180%. Corvid also holds 250% and should be changed now. | Halewood, which proposed the original wording in the URS |
| CR-11 | D05 | Essential before production | Positions marked by the Adviser as hedges (hedge\_flag = Y) are left out, provided their notional is not more than 110% of the value of the hedged positions. | A currency or interest rate derivative marked as a hedge (hedge\_flag = Y and hedge\_type = CURRENCY or INTEREST RATE) is left out if it hedges the currency or interest rate risk of specific equity or fixed-income investments held by the fund, or of the fund's borrowings; if, for a currency … | Rule 18f-4(c)(4)(i)(B) allows only currency and interest rate hedges to be left out. BCBF-0056, a USD 23 million credit index swap dated 21 Sep 2026, is marked as a hedge and is left out today. | Core Bond moves from 8.71% (GREEN) to 11.09% (RED), above the 10% limit. | Halewood, which proposed the original wording in the URS |
| CR-12 | C01 | Essential before production | The backtest is run on the last Business Day of each month (CR-07). | The backtest is run at least once each calendar week and covers every Business Day since the last run. A month-end report for the board pack is produced in addition. | Rule 18f-4(c)(1)(iv) requires a backtest at least weekly. CR-07 replaced the original weekly wording for batch-window reasons. | All five VaR funds. RC3 ran on 31 Aug and 30 Sep only. | Halewood, which proposed CR-07 |
| CR-13 | New (E06) | Recommended | None. | The position file, factor file, fund set-up and alert recipients used for each daily run are kept unchanged with that run's results, for at least five years, so that any result can be recalculated. | RC3 does not retain daily position files. Because of that I cannot recalculate any day in the third quarter other than 30 Sep, or say when Managed Futures first went above 15%. | All six funds. | To be agreed: new requirement |
| CR-14 | B07 | Recommended | When the fund returns to AMBER or GREEN the breach day is cleared. | When the fund returns to AMBER or GREEN the breach day is cleared. If NRN-DUE had been raised for that breach, the system raises NRN-CLEAR on the same day, with the date of the next Business Day, to the recipients of NRN-DUE. | Form N-RN also asks for a report within one business day after a fund that reported a VaR breach is back within its limit. Nothing in the specification prompts for it. | The five VaR funds. | To be agreed: new requirement |
| Observations: not defects and not change requests, but someone needs to act |   |   |   |   |   |   |   |
| No. | Subject |   | Observation |   |   | Action |   |
| O-1 | Core Bond in the third-quarter replay |   | The position file shows closing swaps on 28 Jul (BCBF-0055) and 11 Aug (BCBF-0053). If each day's positions had been used, RC3's exposure should have fallen by about 1.5 and 1.35 points on those dates. It rises by 0.05 and 0.04. The replay may have used 30 Sep positions for this fund. |   |   | Olga Jenkins to say which positions were used. |   |
| O-2 | Equity Premium, 2 to 9 Sep |   | RC3 shows a breach at about 207% for five Business Days. VaR rose by 57% in one day and fell back on 10 Sep. DEF-03 could explain it: about 1,200 extra micro contracts (about USD 38 million of index exposure) would produce it at 10 times size, and the true ratio would be near 142%. I cannot test … |   |   | Maxine Torres to check that week's positions and Corvid's figures for the same dates. |   |
| O-3 | Daily positions |   | Daily position files for the quarter were not retained, so only 30 Sep can be recalculated. |   |   | See CR-13. Blandwood to take daily positions from its own or the custodian's records. |   |
| O-4 | CR-06 recipient |   | CR-06 asks for the fund operations mailbox. The set-up names Danielle Larson. |   |   | Blandwood to confirm the address is the shared mailbox. |   |
| O-5 | Authority for CR-06 and CR-07 |   | Both were approved for Blandwood by Danielle Larson. CR-01, 02, 03 and 05 were approved by Maxine Torres. I have treated all as approved. |   |   | Blandwood to confirm who may approve changes to the Requirements. |   |
| O-6 | URS not up to date |   | CR-05, CR-06 and CR-07 are approved but not in URS v1.2, which still shows 80% and weekly. |   |   | Carl Novak to issue the next version with the decisions on CR-10 to CR-14. |   |

**Sheet: Tests to run**

| Tests for requirements this run could not settle, extra checks, and expected retest figures |   |   |   |   |
|---|---|---|---|---|
| 1. Requirements recorded as Not demonstrated |   |   |   |   |
| Run on the corrected release. Schedule C 2.3: a module cannot be accepted until each is tested or Blandwood waives it in writing. |   |   |   |   |
| Test | Requirement | Purpose | Inputs | Expected result |
| N-1 | A20 | A factor gap on a date that moves the result. | 30 Sep inputs. In the factor file blank WTI for 2024-07-09 (level 74.2222). The prior level, 2024-07-08, is 76.4006. | WTI change 0.00% on 2024-07-09 and −3.9013% on 2024-07-10. Managed Futures one-day VaR changes from 14,132,223 (15.55%) to 13,819,016 (15.20%). Status RED. Run log shows one warning naming WTI and 2024-07-09; warnings = 1. |
| N-2 | B08 | Second breach after clearing. | Test fund, absolute regime, limit 15%. Fund VaR by date: 10 Aug 2026 15.50; 11 Aug 15.50; 12 Aug 14.00; 13 Aug 15.50; 14 Aug 15.50. | RED 0; RED 1; AMBER, breach day blank; RED 0; RED 1. BREACH-NOTICE on 10 and 13 Aug. No BOARD-RPT or NRN-DUE. |
| N-3 | B09 | LDU breach that runs across a holiday. | Core Bond, 30 Sep positions, with BCBF-0048 raised from 540 to 900 contracts, used for each date from 31 Aug to 9 Sep 2026. CR-11 not applied; DEF-08 fixed. Net assets unchanged. | Exposure 102,027,160 = 10.57%, RED. Breach days: 31 Aug 0; 1 Sep 1; 2 Sep 2; 3 Sep 3; 4 Sep 4; 8 Sep 5; 9 Sep 6. LDU-EXC raised once, on 8 Sep, to all four recipients including Sandra Watson. Nothing for 7 Sep. |
| N-4 | B11 | Manual status change. | Managed Futures, 30 Sep. User 1 (analyst) asks to change RED to AMBER. (a) No approver. (b) User 1 tries to approve, holding the approver role as well. (c) User 2 (approver) approves. | (a) Status stays RED and the request is pending. (b) Refused. (c) Status changes to AMBER. The log shows both users, both times, old and new value. The calculated status stays visible. |
| N-5 | D03 | Options in an LDU fund, one equity and one interest rate. | Add to Core Bond: (i) short 50 US Large Cap Index puts, same terms as BEPF-0048 (strike 5800, 18 Dec 2026, volatility 22.0%, contract size 100, index 6284.5); (ii) long 100 puts on the 10-year Treasury future, delta −0.40, contract size 100,000, modified duration 6.12. CR-11 not applied; DEF-08 … | (i) delta −0.18027: 50 × 100 × 6284.5 × 0.18027 = 5,664,547. (ii) 100 × 100,000 × 0.40 × 6.12 ÷ 8.10 = 3,022,222. Total 84,027,160 + 5,664,547 + 3,022,222 = 92,713,929 = 9.61%, AMBER. |
| N-6 | D07 | Short sale and reverse repurchase agreement. | Add to Core Bond: securities sold short, market value USD 6,000,000; reverse repurchase proceeds USD 9,000,000. Run (a) with the reverse repurchase election on, (b) with it off. CR-11 not applied; DEF-08 fixed. Net assets unchanged. | (a) 84,027,160 + 15,000,000 = 99,027,160 = 10.26%, RED. (b) 84,027,160 + 6,000,000 = 90,027,160 = 9.33%, AMBER. |
| N-7 | E03 | Set-up change log. | On the new release change six fields, one at a time: Credit Income limit 250 to 200; Core Bond regime LDU to Absolute; Global Equity reference EQ\_ACWI to EQ\_US\_LC; AMBER threshold 90 to 85; one alert recipient; BEPF-0051 contract size 5 to 50. Change each back. | Twelve log entries, each with user, time, old value and new value. No entry can be edited or deleted by any of the four roles. |
| 2. Extra checks: parts of passed requirements that this run did not reach |   |   |   |   |
| Test | Requirement | Purpose | Inputs | Expected result |
| X-1 | A04, A12 | Volatility convention. | BEPF-0048 alone: index unchanged, volatility +5 points (22.0% to 27.0%). | −1,234,526 (absolute change). A relative reading of 5% would give a much smaller loss. |
| X-2 | A07, A11 | Euro and sterling bonds; CDX\_IG. | Run Core Bond under the absolute regime for this test only, 30 Sep inputs. | One-day VaR 7,712,007; 20-day 3.57% of net assets. |
| X-3 | B04 | Figures at the boundary. | Test fund, limit 200%: ratios 179.99, 180.00, 200.00, 200.01. | GREEN, AMBER, AMBER, RED. Status uses the unrounded figure. |
| X-4 | B02, CR-10 | All limits. | Closed-end fund with and without preferred shares outstanding, relative and absolute. Credit Income on 14 and 15 Sep 2026. | 250% and 20% with; 200% and 15% without. Credit Income 250% on 14 Sep, 200% on 15 Sep. |
| X-5 | D05, CR-11 | 110% cap. | BCBF-0046 raised from EUR 27,400,000 to EUR 29,500,000 (hedged value 30,886,377). | Notional 34,343,900 = 111.2%: the whole line is included. Exposure rises by 34,343,900 to 118,371,060 = 12.27% (D05 as written) or 141,371,060 = 14.65% (CR-11). |
| 3. Expected figures at the retest: September 30 inputs, all defects corrected |   |   |   |   |
| Fund | One-day VaR, USD | Fund VaR / Ref. VaR, % | Ratio or exposure, limit and status | Scenario that sets Fund VaR; note |
| BGEF | 37,276,941.94 | 13.50 / 11.39 | Ratio 118.5%, limit 200%, GREEN | 2024-06-11 |
| BMAF | 25,061,457.37 | 13.13 / 6.86 | Ratio 191.5%, limit 200%, AMBER | 2024-10-10 |
| BMFS | 14,132,222.63 | 15.55 / none | Fund VaR 15.55%, limit 15%, RED | 2024-07-09 |
| BCIF | 4,769,404.16 | 7.92 / 4.88 | Ratio 162.2%, limit 200%, GREEN | 2025-06-11. Limit 200% assumes CR-10. |
| BCBF | n/a | n/a | Exposure 8.71%, limit 10%, GREEN as written; 11.09%, RED with CR-11 | 84,027,160 as written; 107,027,160 with CR-11. |
| BEPF | 21,209,715.96 | 17.60 / 13.02 | Ratio 135.2%, limit 200%, GREEN | 2025-02-05 |
| Backtest | n/a | n/a | Exceptions on the VaR and P&amp;L columns of the RC3 export: BGEF 3, BMAF 3, BMFS 6 (flag), BCIF 4, BEPF 4 | Boundary: set one BMFS exception's P&amp;L to zero: 5, flag. Set two: 4, no flag. |

**Sheet: Monitor check**

| Breach day recount and third-quarter checks |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| RC3\_daily\_monitor\_2026Q3.csv recounted on the NYSE calendar. |   |   |   |   |   |   |   |   |   |
| 1. Equity Premium, September 2026: RC3 against the NYSE calendar |   |   |   |   |   |   |   |   | NYSE holidays used |
| Date | Fund | RC3 ratio, % | RC3 status | RC3 breach day | Correct breach day | Weekday count (reproduces RC3) | RC3 alert | Correct alert | 2023-07-04 |
| 2026-09-01 | BEPF | 132.4 | GREEN |   |   |   |   |   | 2023-09-04 |
| 2026-09-02 | BEPF | 207.4 | RED | 0 | 0 | 0 | BREACH-NOTICE | BREACH-NOTICE | 2023-11-23 |
| 2026-09-03 | BEPF | 206.4 | RED | 1 | 1 | 1 |   |   | 2023-12-25 |
| 2026-09-04 | BEPF | 207 | RED | 2 | 2 | 2 |   |   | 2024-01-01 |
| 2026-09-08 | BEPF | 207.3 | RED | 4 | 3 | 4 |   |   | 2024-01-15 |
| 2026-09-09 | BEPF | 208 | RED | 5 | 4 | 5 | BOARD-RPT;NRN-DUE 2026-09-10 | None: breach day 4 | 2024-02-19 |
| 2026-09-10 | BEPF | 131.6 | GREEN |   |   |   |   |   | 2024-03-29 |
| 2026-09-11 | BEPF | 131.5 | GREEN |   |   |   |   |   | 2024-05-27 |
| Monday 7 September 2026 was Labor Day. The fund was GREEN on 10 September, the true breach day 5, so no BOARD-RPT or NRN-DUE was due. No Form N-RN should have been filed on the strength of that alert. |   |   |   |   |   |   |   |   | 2024-06-19 |
|   |   |   |   |   |   |   |   |   | 2024-07-04 |
| 2. What happens if a breach starts on the Monday before a holiday (not seen in RC3; follows from the same count) |   |   |   |   |   |   |   |   | 2024-09-02 |
| Date | Fund |   | Status |   | Correct breach day | RC3 count |   | Correct alert | 2024-11-28 |
| 2026-08-31 | Test |   | RED |   | 0 | 0 |   | BREACH-NOTICE | 2024-12-25 |
| 2026-09-01 | Test |   | RED |   | 1 | 1 |   |   | 2025-01-01 |
| 2026-09-02 | Test |   | RED |   | 2 | 2 |   |   | 2025-01-09 |
| 2026-09-03 | Test |   | RED |   | 3 | 3 |   |   | 2025-01-20 |
| 2026-09-04 | Test |   | RED |   | 4 | 4 |   |   | 2025-02-17 |
| 2026-09-08 | Test |   | RED |   | 5 | 6 |   | BOARD-RPT; NRN-DUE 2026-09-09 | 2025-04-18 |
| 2026-09-09 | Test |   | RED |   | 6 | 7 |   |   | 2025-05-26 |
| RC3 would count 4, then 6. It never shows 5, so an alert that tests for exactly 5 would not be raised. |   |   |   |   |   |   |   |   | 2025-06-19 |
|   |   |   |   |   |   |   |   |   | 2025-07-04 |
| 3. Recount of the whole quarter |   |   |   |   |   |   |   |   | 2025-09-01 |
| Check |   |   |   |   | Rows | Differences | Note |   | 2025-11-27 |
| One row per fund per Business Day, 1 Jul to 30 Sep (64 days × 6 funds) |   |   |   |   | 384 | 0 | None for 3 Jul or 7 Sep |   | 2025-12-25 |
| Regime and limit agree with set-up and B02 |   |   |   |   | 384 | 0 | Credit Income at 250%: see CR-10 |   | 2026-01-01 |
| Status recalculated at 90% AMBER from RC3 figures |   |   |   |   | 384 | 0 | Would differ at 80%, so CR-05 is in force |   | 2026-01-19 |
| 20-day VaR agrees with one-day VaR in the backtest export |   |   |   |   | 320 | 0 | To rounding |   | 2026-02-16 |
| Breach day on the NYSE calendar |   |   |   |   | 7 | 2 | Both Equity Premium, 8 and 9 Sep |   | 2026-04-03 |
| Breach day cleared on return to AMBER or GREEN |   |   |   |   | 2 | 0 | Managed Futures 16 Jul; Equity Premium 10 Sep |   | 2026-05-25 |
|   |   |   |   |   |   |   |   |   | 2026-06-19 |
| 4. Managed Futures: was September 30 a single bad day? |   |   |   |   |   |   |   |   | 2026-07-03 |
| RC3 shows 13.25% to 14.75% on most days of the quarter and RED on 14 and 15 July. RC3 understates this fund, so the true figures were probably higher. |   |   |   |   |   |   |   |   | 2026-09-07 |
| Holding the 30 September positions and net assets fixed and moving only the 756-change window, the correct figure is between 15.55% and 16.01% for every valuation date from 9 July to 30 September (59 dates). The factor file does not go back far enough for earlier dates. |   |   |   |   |   |   |   |   | 2026-11-26 |
| This is an indication, not a finding: the positions of those days were not retained. Blandwood should recalculate each day from its own records. |   |   |   |   |   |   |   |   | 2026-12-25 |
|   |   |   |   |   |   |   |   |   | 2027-01-01 |
|   |   |   |   |   |   |   |   |   | 2027-01-18 |
|   |   |   |   |   |   |   |   |   | 2027-02-15 |
|   |   |   |   |   |   |   |   |   | 2027-03-26 |

**Sheet: Backtest**

| Backtest recount against the prior day's VaR |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| RC3\_backtest\_252d.csv. Columns A to F are RC3's; G and H are mine. |   |   |   |   |   |   |   |   |   |
| Fund | Days tested | RC3 exceptions | Exceptions against prior-day VaR | Flag for model review? (5 or more) | RC3 flag raised? | RC3 flag = same-day comparison, days | Difference |   |   |
| BGEF | 252 | 2 | 3 | No | No | 252 | 1 |   |   |
| BMAF | 252 | 1 | 3 | No | No | 252 | 2 |   |   |
| BMFS | 252 | 2 | 6 | FLAG | No | 252 | 4 |   |   |
| BCIF | 252 | 2 | 4 | No | No | 252 | 2 |   |   |
| BEPF | 252 | 3 | 4 | No | No | 252 | 1 |   |   |
| Total | 1260 | 10 | 20 |   |   | 1260 | 10 |   |   |
| VaR here is RC3's own. After DEF-01 and DEF-02 are corrected Managed Futures VaR will be higher and its count may fall. That needs each day's positions. |   |   |   |   |   |   |   |   |   |
| As a side check, actual daily P&amp;L for Managed Futures follows my scenario P&amp;L more closely than RC3's (correlation 0.98 against 0.94 over the 252 days). This supports the correction to the yen forward. |   |   |   |   |   |   |   |   |   |
| Date T | Fund | Net assets, USD | VaR at close of T, USD | P&amp;L on T, USD | RC3 exception | VaR at close of T−1, USD | Exception under C02, C03 | Same-day comparison | Changed? |
| 2025-09-29 | BCIF | 277,686,342.44 | 4793990 |   |   |   |   |   |   |
| 2025-09-30 | BCIF | 277,413,681.01 | 4770905 | -4442508 | N | 4793990 | N | N |   |
| 2025-10-01 | BCIF | 278,447,090.31 | 4803362 | -1002174 | N | 4770905 | N | N |   |
| 2025-10-02 | BCIF | 278,533,932.64 | 4811525 | 728960 | N | 4803362 | N | N |   |
| 2025-10-03 | BCIF | 278,626,691.26 | 4844721 | -80810 | N | 4811525 | N | N |   |
| 2025-10-06 | BCIF | 278,627,040.75 | 4886334 | 1889725 | N | 4844721 | N | N |   |
| 2025-10-07 | BCIF | 278,751,335.99 | 4867283 | -1388128 | N | 4886334 | N | N |   |
| 2025-10-08 | BCIF | 278,500,869.32 | 4851176 | 2051030 | N | 4867283 | N | N |   |
| 2025-10-09 | BCIF | 278,918,020.56 | 4910092 | 489753 | N | 4851176 | N | N |   |
| 2025-10-10 | BCIF | 278,462,493.93 | 4913947 | 839004 | N | 4910092 | N | N |   |
| 2025-10-13 | BCIF | 278,436,432.20 | 4879308 | -1688052 | N | 4913947 | N | N |   |
| 2025-10-14 | BCIF | 278,911,540.40 | 4875468 | 4006246 | N | 4879308 | N | N |   |
| 2025-10-15 | BCIF | 278,424,373.23 | 4869093 | 688991 | N | 4875468 | N | N |   |
| 2025-10-16 | BCIF | 278,201,330.40 | 4825022 | -626655 | N | 4869093 | N | N |   |
| 2025-10-17 | BCIF | 278,511,446.75 | 4849073 | 708875 | N | 4825022 | N | N |   |
| 2025-10-20 | BCIF | 279,643,839.83 | 4875724 | 1363069 | N | 4849073 | N | N |   |
| 2025-10-21 | BCIF | 279,482,484.58 | 4844489 | -4327427 | N | 4875724 | N | N |   |
| 2025-10-22 | BCIF | 279,496,815.03 | 4835218 | 706518 | N | 4844489 | N | N |   |
| 2025-10-23 | BCIF | 279,196,510.01 | 4871209 | 686258 | N | 4835218 | N | N |   |
| 2025-10-24 | BCIF | 279,694,107.48 | 4906245 | 671232 | N | 4871209 | N | N |   |
| 2025-10-27 | BCIF | 279,065,757.59 | 4864319 | -1626399 | N | 4906245 | N | N |   |
| 2025-10-28 | BCIF | 279,371,710.90 | 4904051 | -442512 | N | 4864319 | N | N |   |
| 2025-10-29 | BCIF | 279,121,020.04 | 4881450 | 398206 | N | 4904051 | N | N |   |
| 2025-10-30 | BCIF | 278,353,206.33 | 4823880 | 810304 | N | 4881450 | N | N |   |
| 2025-10-31 | BCIF | 278,570,107.34 | 4849763 | -286357 | N | 4823880 | N | N |   |
| 2025-11-03 | BCIF | 277,442,430.02 | 4815138 | -559862 | N | 4849763 | N | N |   |
| 2025-11-04 | BCIF | 277,539,590.49 | 4858106 | 25856 | N | 4815138 | N | N |   |
| 2025-11-05 | BCIF | 277,493,138.39 | 4835044 | 773298 | N | 4858106 | N | N |   |
| 2025-11-06 | BCIF | 277,822,969.55 | 4824067 | -1877813 | N | 4835044 | N | N |   |
| 2025-11-07 | BCIF | 277,266,721.02 | 4815371 | -933667 | N | 4824067 | N | N |   |
| 2025-11-10 | BCIF | 277,317,042.81 | 4822312 | 1236650 | N | 4815371 | N | N |   |
| 2025-11-11 | BCIF | 277498305 | 4820893 | -1521717 | N | 4822312 | N | N |   |
| 2025-11-12 | BCIF | 277,930,023.91 | 4817801 | -4234427 | N | 4820893 | N | N |   |
| 2025-11-13 | BCIF | 278,013,544.19 | 4821835 | 485168 | N | 4817801 | N | N |   |
| 2025-11-14 | BCIF | 277,095,177.83 | 4864256 | -162673 | N | 4821835 | N | N |   |
| 2025-11-17 | BCIF | 277,108,307.61 | 4924025 | -2436854 | N | 4864256 | N | N |   |
| 2025-11-18 | BCIF | 277,864,870.25 | 4901313 | 482418 | N | 4924025 | N | N |   |
| 2025-11-19 | BCIF | 277,407,118.52 | 4886575 | -1092797 | N | 4901313 | N | N |   |
| 2025-11-20 | BCIF | 276,589,926.30 | 4857832 | -263480 | N | 4886575 | N | N |   |
| 2025-11-21 | BCIF | 276,110,442.66 | 4862200 | 1795113 | N | 4857832 | N | N |   |
| 2025-11-24 | BCIF | 275,277,676.96 | 4850288 | 1668658 | N | 4862200 | N | N |   |
| 2025-11-25 | BCIF | 275,079,067.12 | 4837525 | -1215661 | N | 4850288 | N | N |   |
| 2025-11-26 | BCIF | 275,470,710.97 | 4866004 | -580783 | N | 4837525 | N | N |   |
| 2025-11-28 | BCIF | 274,995,022.06 | 4897144 | 941777 | N | 4866004 | N | N |   |
| 2025-12-01 | BCIF | 274,405,162.34 | 4896874 | 519866 | N | 4897144 | N | N |   |
| 2025-12-02 | BCIF | 273,875,898.73 | 4877188 | 5135747 | N | 4896874 | N | N |   |
| 2025-12-03 | BCIF | 273,760,196.84 | 4814954 | -3460288 | N | 4877188 | N | N |   |
| 2025-12-04 | BCIF | 274,041,516.30 | 4806610 | -901305 | N | 4814954 | N | N |   |

… (1,217 more rows in the original file)

**Sheet: Reproducing RC3**

| RC3 and Corvid figures reproduced |   |   |   |   |
|---|---|---|---|---|
| This shows that the defects listed explain the whole of each difference. Values computed with the same formulas in a separate Python calculation. |   |   |   |   |
| 1. Largest difference between RC3 and my recalculation in any of the 750 scenarios, USD, by book |   |   |   |   |
| Fund | Book | Formulas as specified | With the listed defects put in | Defect put in |
| BGEF | EQ | 7270430 | under 1 | DEF-02 |
| BGEF | FI | under 1 | under 1 |   |
| BGEF | FXF | 6907896 | under 1 | DEF-02 |
| BGEF | FUT | under 1 | under 1 |   |
| BMAF | EQ | under 1 | under 1 |   |
| BMAF | FI | under 1 | under 1 |   |
| BMAF | FXF | under 1 | under 1 |   |
| BMAF | FUT | under 1 | under 1 |   |
| BMAF | SWP | under 1 | under 1 |   |
| BMAF | CDX | under 1 | under 1 |   |
| BMFS | FI | under 1 | under 1 |   |
| BMFS | FXF | 6059558 | under 1 | DEF-02 |
| BMFS | FUT | under 1 | under 1 |   |
| BCIF | FI | under 1 | under 1 |   |
| BCIF | FUT | under 1 | under 1 |   |
| BCIF | CDX | under 1 | under 1 |   |
| BEPF | EQ | under 1 | under 1 |   |
| BEPF | FI | under 1 | under 1 |   |
| BEPF | FUT | 7865370 | under 1 | DEF-03 |
| BEPF | OPT | 5423866 | under 1 | DEF-04 |
| BMAF | REF | 5280455 | under 1 | DEF-05 |
| BCIF | REF | 4019131 | under 1 | DEF-05 |
| 2. One-day VaR, USD: RC3 reported against my formulas with the defects put in and 750 changes |   |   |   |   |
| Fund | RC3 reported | My formulas, defects in | Difference |   |
| BGEF | 36953730 | 36953730 | 0 |   |
| BMAF | 24788986 | 24788986 | 0 |   |
| BMFS | 12177177 | 12177177 | 0 |   |
| BCIF | 4652214 | 4652214 | 0 |   |
| BEPF | 21151412 | 21151412 | 0 |   |
| 3. Corvid: my formulas at Corvid's settings (252 changes, 3rd largest loss), % |   |   |   |   |
| Fund | Corvid Fund / Ref. | Mine Fund / Ref. | Note |   |
| BGEF | 9.93 / 8.41 | 9.93 / 8.41 |   |   |
| BMAF | 10.87 / 6.16 | 10.87 / 6.16 |   |   |
| BMFS | 12.55 | 12.55 |   |   |
| BCIF | 8.17 / 6.59 | 8.17 / 6.59 |   |   |
| BEPF | 10.45 / 9.40 | 10.45 / 9.40 | Options by delta-gamma, volatility held. Full revaluation with volatility moved gives 12.24 on the same 252 changes. |   |
| BCBF | 8.71 (spreadsheet) | 8.71 | Specification as written |   |
| 4. Against the development team's own calculator (T-01): Global Equity 13.50% and Equity Premium 17.60%. Mine: 13.50% and 17.60%. |   |   |   |   |

**Sheet: QA tests**

| What the development test summary shows (QA-2291-01, October 2, 2026) |   |   |   |   |
|---|---|---|---|---|
| Test | Requirements | Release | QA result | What I took from it |
| T-01 | A02, A03, A18 | RC3 | Pass | Only two of five VaR funds. They are the two where errors offset. The other three are outside tolerance. |
| T-02 | A01 | RC3 | Pass | A setting read back. The run used 750 changes. |
| T-03 | A08 | RC3 | Pass | One contract, the one that is right. The micro future was not checked. |
| T-04 | A12 | RC1 | Pass | Earlier release. Did not move volatility, which is what CR-02 added. |
| T-05 | A14, A15 | RC3 | Pass | Shows a figure exists, not that it is right. |
| T-06 | A20 | RC2 | Pass | Earlier release. |
| T-07 | B01, B02, B04 | RC3 | Pass | Agreed to set-up. Accepted for B01, B02, B04, with my own recalculation. |
| T-08 | B05, B06 | RC3 | Pass | 10 to 17 August has no exchange holiday. |
| T-09 | B08 | RC2 | Pass | Earlier release. |
| T-10 | B09 | n/a | Pass | Not run. Shared code is not evidence under Schedule C 2.2. |
| T-11 | B10 | RC3 | Pass | Accepted. |
| T-12 | B11 | RC2 | Pass | Earlier release. |
| T-13 | C02, C03, C04 | RC3 | Pass | Compared the flag with the same row's VaR, which is the defect itself. |
| T-14 | D01, D02, D04, D05 | RC3 | Pass | Arithmetic of the report only. Counterparties were not checked. |
| T-15 | D03 | RC1 | Pass | Earlier release. |
| T-16 | D07 | n/a | Not run | Not run. |
| T-17 | E01 | RC3 | Pass | Accepted. Also supports B03. |
| T-18 | E02 | RC3 | Pass | Accepted. |
| T-19 | E03 | RC2 | Pass | Earlier release. |
| T-20 | E04 | RC3 | Pass | Accepted. A setting read-back, so ask for a retrieval at the retest. |
| T-21 | A19, C05, E05 | RC3 | Pass | Accepted. |
| QA reports 20 of 21 passed and no open items. Six of the 20 rest on RC1 or RC2 and one was not run. Under Schedule C 2.2 these do not count. |   |   |   |   |

**Sheet: Dates**

| Dates that follow from the recommendation |   |   |   |   |   |
|---|---|---|---|---|---|
| Business Days are NYSE trading days. The day of the starting event is not counted (Schedule C 6.4). |   |   |   |   |   |
| Step | Basis | Start | Business Days | Date | Note |
| Test report | Request of 12 Oct 2026 |   |   | 2026-10-23 |   |
| Board meeting | Request of 12 Oct 2026 |   |   | 2026-10-29 | Decisions needed at this meeting: see report. |
| Decision on change requests | Schedule C 5.2 | 2026-10-23 | 5 | 2026-10-30 | Both parties. One day after the board meets. |
| Corvid notice must be received | Corvid order form CA-22817 |   |   | 2026-10-30 | In writing, received not later than this date. |
| Corrected release delivered (latest) | Schedule C 6.1 | 2026-10-30 | 15 | 2026-11-20 | Runs from the end of the decision period because change requests are raised. |
| Corvid term ends without extension | Order form |   |   | 2026-11-30 |   |
| Full retest complete (latest) | Schedule C 6.2 | 2026-11-20 | 8 | 2026-12-03 | Thanksgiving, 26 Nov, is not a Business Day. 27 Nov is a short trading day and counts. |
| Parallel running starts | Schedule C 6.3 | 2026-12-03 | 1 | 2026-12-04 | Only if the modules are accepted at the retest. |
| 20th consecutive day of parallel running | Schedule C 6.3 | 2026-12-03 | 20 | 2027-01-04 | Christmas Day and New Year's Day are not Business Days. |
| DerivRisk can take over, at the earliest | After 6.3 | 2027-01-04 | 1 | 2027-01-05 | First Business Day after parallel running ends. |
| If the retest fails once |   |   |   |   |   |
| Step | Basis | Start | Business Days | Date | Note |
| Second corrected release | Schedule C 6.1 from the retest report | 2026-12-03 | 15 | 2026-12-24 | No new change requests. |
| Second retest | Schedule C 6.2 | 2026-12-24 | 8 | 2027-01-07 |   |
| 20th day of parallel running | Schedule C 6.3 | 2027-01-07 | 20 | 2027-02-05 | Five Business Days after a two-month extension ends. |
| Same, if the retest also raises change requests | Adds 5 Business Days | 2026-12-03 | 48 | 2027-02-12 | 5 + 15 + 8 + 20 Business Days. |
| Corvid extension: one only, length fixed when notice is given |   |   |   |   |   |
| Extension | Ends | Fee, USD |   | Covers the plan? | Covers one failed retest? |
| 1 month | 2026-12-31 | 41500 |   | No: 1 Business Day short | No |
| 2 months | 2027-01-31 | 83000 |   | Yes: 18 Business Days to spare | No |
| 3 months (recommended) | 2027-02-28 | 124500 |   | Yes: 37 Business Days to spare | Yes |
| Breach clocks (for Silvia Munoz and counsel: which start date applies is a compliance decision) |   |   |   |   |   |
| Fund and starting point | Day 0 | 5th Business Day | Next Business Day (Form N-RN) | 30 calendar days | Note |
| Managed Futures: from the valuation date | 2026-09-30 | 2026-10-07 | 2026-10-08 | 2026-10-30 | All but the last date have passed. |
| Managed Futures: from this report | 2026-10-23 | 2026-10-30 | 2026-11-02 | 2026-11-22 | If the fund first determines the breach today. |
| Core Bond: from the date of BCBF-0056 | 2026-09-21 | 2026-09-28 | n/a | 2026-10-21 | LDU limit: board report, no Form N-RN. Assumes other lines were unchanged. |
| Core Bond: from the valuation date | 2026-09-30 | 2026-10-07 | n/a | 2026-10-30 | As above. |

**Sheet: BGEF**

| BGEF: Blandwood Global Equity Fund, independent calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Historical simulation, 756 scenarios, 8th largest loss, × √20. Positions are grouped by risk factor; the formulas of URS Appendix A are linear in these groups, so nothing is approximated. MM lines are zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result |   | Value |   | Same calculation, other settings |   | Fund VaR % | Ref. VaR % | Ratio % | Reported % |   |   |   |   |   |   |
| Net assets, USD |   | 1,235,305,513.35 |   | Required: 756 changes, 8th |   | 13.4952 | 11.3856 | 118.529 |   |   |   |   |   |   |   |
| One-day 99% VaR, USD (8th largest loss) |   | 37,276,941.94 |   | RC3 window only: 750, 8th |   | 13.375 | 11.258 | 118.804 | RC3: 13.38 / 11.26 |   |   |   |   |   |   |
| Scenario that sets it |   | 2024-06-11 |   | Corvid: 252, 3rd |   | 9.9292 | 8.4065 | 118.113 | Corvid: 9.93 / 8.41 |   |   |   |   |   |   |
| Fund VaR, 20-day, % |   | 13.4952 |   | RC3 also has the yen error (DEF-02). At fund level it offsets between yen equities and forwards. |   |   |   |   |   |   |   |   |   |   |   |
| One-day reference VaR, index change |   | 0.0255 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reference VaR, 20-day, % |   | 11.3856 |   | Rank | Scenario date | Loss, USD | Fund VaR % at this rank |   |   |   |   |   |   |   |   |
| VaR ratio, % |   | 118.529 |   | 1 | 2025-12-24 | 71,585,864.70 | 25.916 |   |   |   |   |   |   |   |   |
| Limit, % |   | 200 |   | 2 | 2023-09-28 | 56,520,082.77 | 20.4618 |   |   |   |   |   |   |   |   |
| Status (B04 with CR-05) |   | GREEN |   | 3 | 2026-01-23 | 46,742,613.65 | 16.9221 |   |   |   |   |   |   |   |   |
| Reference portfolio = designated index EQ\_ACWI. |   |   |   | 4 | 2025-01-13 | 45,966,519.64 | 16.6411 |   |   |   |   |   |   |   |   |
|   |   |   |   | 5 | 2025-09-24 | 42,186,005.28 | 15.2725 |   |   |   |   |   |   |   |   |
|   |   |   |   | 6 | 2025-06-25 | 40,182,039.23 | 14.547 |   |   |   |   |   |   |   |   |
|   |   |   |   | 7 | 2025-02-05 | 38,566,493.95 | 13.9621 |   |   |   |   |   |   |   |   |
|   |   |   |   | 8 | 2024-06-11 | 37,276,941.94 | 13.4952 |   |   |   |   |   |   |   |   |
|   |   |   |   | 9 | 2024-10-10 | 36,944,816.53 | 13.375 |   |   |   |   |   |   |   |   |
|   |   |   |   | 10 | 2024-08-08 | 34,229,639.45 | 12.392 |   |   |   |   |   |   |   |   |
| Bucket |   | BGEF\|EQ\|EQ\_US\_LC\|\|USD | BGEF\|EQ\|EQ\_EUROPE\|\|EUR | BGEF\|EQ\|EQ\_JAPAN\|\|JPY | BGEF\|EQ\|EQ\_UK\|\|GBP | BGEF\|EQ\|EQ\_EM\|\|USD | BGEF\|EQFUT\|EQ\_US\_LC\|\|USD | BGEF\|EQFUT\|EQ\_EM\|\|USD | BGEF\|FXF\|\|\|EUR | BGEF\|FXF\|\|\|GBP | BGEF\|FXF\|\|\|JPY |   |   |   |   |
| Asset class |   | EQ | EQ | EQ | EQ | EQ | EQFUT | EQFUT | FXF | FXF | FXF |   |   |   |   |
| Factor |   | EQ\_US\_LC | EQ\_EUROPE | EQ\_JAPAN | EQ\_UK | EQ\_EM | EQ\_US\_LC | EQ\_EM |   |   |   |   |   |   |   |
| Spread factor |   | - | - | - | - | - | - | - | - | - | - |   |   |   |   |
| Currency |   | USD | EUR | JPY | GBP | USD | USD | USD | EUR | GBP | JPY |   |   |   |   |
| Lines |   | 26 | 13 | 7 | 5 | 7 | 1 | 1 | 1 | 1 | 2 |   |   |   |   |
| Exposure 1, USD |   | 589,003,665.60 | 235,600,241.82 | 154,999,835.23 | 80,600,207.04 | 130,199,145.30 |   |   | -137957700 | -45547560 | -153411396 |   |   |   |   |
| Exposure 2, USD |   | 626,013,505.20 | 244,095,503.66 | 154,260,752.92 | 83,288,630.29 | 120,836,344.54 | 195958750 | 54352200 |   |   |   |   |   |   |   |
| Exposure 3, USD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exposure 4, USD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario date | No. | EQ EQ\_US\_LC | EQ EQ\_EUROPE EUR | EQ EQ\_JAPAN JPY | EQ EQ\_UK GBP | EQ EQ\_EM | EQFUT EQ\_US\_LC | EQFUT EQ\_EM | FXF EUR | FXF GBP | FXF JPY | Securities P&amp;L | Derivatives P&amp;L | Fund P&amp;L | Reference change |
| 2023-09-26 | 1 | -641023 | -6,579,702.92 | 324264 | 679932 | -679183 | -200657 | -305497 | -135543 | -117336 | 394120 | -6,895,712.83 | -364911 | -7,260,624.21 | -0.0038 |
| 2023-09-27 | 2 | -7,213,996.61 | -2,259,184.58 | -2,999,919.55 | -113794 | -1,585,299.74 | -2,258,171.34 | -713068 | 664738 | 92208.7 | -1,581,674.81 | -14,172,194.08 | -3,795,967.69 | -17,968,161.77 | -0.0069 |
| 2023-09-28 | 3 | -27,355,464.50 | -7,930,693.97 | -2,996,676.08 | -2,998,018.00 | -3,455,856.87 | -8,562,982.40 | -1,554,444.77 | -61847.8 | 458425 | -2,062,523.52 | -44,736,709.43 | -11,783,373.33 | -56,520,082.77 | -0.0365 |
| 2023-09-29 | 4 | -6,275,416.00 | -1,099,530.65 | 3,093,749.90 | -228769 | 1,627,324.72 | -1,964,370.84 | 731971 | -383285 | -50257.4 | -1,814,714.13 | -2,882,641.40 | -3,480,656.07 | -6,363,297.46 | -0 |
| 2023-10-02 | 5 | 5,972,157.01 | 892315 | 2,851,153.71 | 1,102,900.31 | 426533 | 1,869,442.77 | 191854 | -517850 | -240252 | 147304 | 11,245,058.80 | 1,450,498.73 | 12,695,557.53 | 0.0088 |
| 2023-10-03 | 6 | -4,591,394.50 | -784904 | -1,023,350.05 | 9640.69 | -2,023,907.52 | -1,437,227.66 | -910354 | 147404 | 21402.3 | 1,214,071.28 | -8,413,915.45 | -964704 | -9,378,619.56 | -0.0066 |
| 2023-10-04 | 7 | 2,179,696.12 | -720072 | -2,578,819.72 | -482035 | -2,064,370.87 | 682302 | -928554 | 467278 | 360441 | 33716.8 | -3,665,602.04 | 615184 | -3,050,418.38 | -0.0009 |
| 2023-10-05 | 8 | 10,539,088.26 | 2,999,293.90 | -1,574,708.06 | 798200 | 858862 | 3,299,012.79 | 386316 | -764992 | -10791.6 | -134986 | 13,620,735.89 | 2,774,559.27 | 16,395,295.17 | 0.0124 |
| 2023-10-06 | 9 | -1,455,348.24 | -71981 | 1,323,158.59 | -200613 | -260074 | -455562 | -116981 | 1,251,595.25 | 219376 | 157322 | -664858 | 1,055,749.91 | 390892 | -0.0027 |
| 2023-10-09 | 10 | -1,458,739.50 | -1,101,689.36 | 803887 | 112105 | -341856 | -456624 | -153767 | -581996 | 0 | -1,337,560.57 | -1,986,292.14 | -2,529,946.83 | -4,516,238.97 | -0.0022 |
| 2023-10-10 | 11 | 1,669,553.71 | 140484 | -21004 | -193256 | -406042 | 522614 | -182638 | -493235 | -36137.4 | -11336.1 | 1,189,735.76 | -200731 | 989004 | 0.0057 |
| 2023-10-11 | 12 | -8,398,917.58 | -3,314,669.60 | -2,549,630.99 | -172911 | -2,043,153.12 | -2,629,082.88 | -919010 | -380895 | -61384.9 | -523239 | -16,479,282.38 | -4,513,612.17 | -20,992,894.55 | -0.014 |
| 2023-10-12 | 13 | 1,641,659.41 | 1,669,772.16 | 683312 | 1,021,904.26 | 1,436,814.46 | 513883 | 646279 | -1,274,322.84 | -494024 | -1,030,605.78 | 6,453,462.73 | -1,638,790.49 | 4,814,672.24 | 0.0046 |
| 2023-10-13 | 14 | -3,876,878.27 | 3,041,215.57 | -2,113,204.98 | 289888 | -192512 | -1,213,565.22 | -86592 | 704176 | 189068 | 1,451,878.65 | -2,851,492.35 | 1,044,964.99 | -1,806,527.36 | -0.003 |
| 2023-10-16 | 15 | -516358 | -718544 | -2,518,338.36 | 7414.12 | -143693 | -161634 | -64633.3 | 683382 | 46568.5 | 980517 | -3,889,519.75 | 1,484,199.95 | -2,405,319.80 | -0.0025 |
| 2023-10-17 | 16 | 2,528,656.52 | 2,420,452.72 | 170673 | 199782 | 657842 | 791536 | 295897 | -73584 | -175707 | 101366 | 5,977,406.40 | 939508 | 6,916,914.74 | 0.0046 |
| 2023-10-18 | 17 | 5,224,403.09 | 3,697,135.26 | 857253 | 1,733,306.85 | 783913 | 1,635,376.06 | 352604 | -858022 | -421505 | -248184 | 12,296,011.31 | 460269 | 12,756,280.53 | 0.0101 |
| 2023-10-19 | 18 | -250797 | -5,959,243.25 | 2,237,999.94 | 299549 | 481168 | -78506 | 216429 | 572540 | 70786.5 | 180285 | -3,191,322.57 | 961535 | -2,229,787.82 | -0.0028 |
| 2023-10-20 | 19 | 915037 | 1,092,064.80 | -733664 | 125883 | 344922 | 286431 | 155146 | 305812 | 46082.8 | 673103 | 1,744,242.40 | 1,466,573.82 | 3,210,816.22 | 0.0003 |
| 2023-10-23 | 20 | -4,463,872.26 | -1,868,891.53 | -1,339,188.03 | -1,032,807.78 | -627539 | -1,397,309.84 | -282267 | 882694 | 372584 | 681282 | -9,332,299.07 | 256984 | -9,075,315.48 | -0.0081 |
| 2023-10-24 | 21 | 2,091,372.37 | 546493 | 485213 | -716052 | -49737.4 | 654655 | -22371.9 | -407173 | 228972 | -111767 | 2,357,288.92 | 342315 | 2,699,603.64 | 0.0015 |
| 2023-10-25 | 22 | -2,026,714.04 | -3,046,637.19 | 385545 | -60257.4 | -77670.8 | -634415 | -34936.3 | 627416 | 10787.3 | 745201 | -4,825,734.78 | 714053 | -4,111,681.39 | -0.0025 |
| 2023-10-26 | 23 | -2,436,987.88 | 2,302,758.82 | -14154.6 | 546871 | 582906 | -762842 | 262191 | -271887 | -255360 | -379096 | 981393 | -1,406,993.26 | -425600 | 0 |
| 2023-10-27 | 24 | -3,768,105.00 | -1,646,237.22 | -2,537,201.27 | -682280 | -1,441,808.28 | -1,179,516.32 | -648526 | 357691 | 71531.3 | -436082 | -10,075,631.49 | -1,834,901.53 | -11,910,533.01 | -0.0078 |
| 2023-10-30 | 25 | 194868 | 2,336,208.34 | -742034 | 404451 | 967513 | 60998.7 | 435187 | -865636 | 75226 | -347414 | 3,161,005.55 | -641639 | 2,519,367.01 | 0.0025 |
| 2023-10-31 | 26 | -3,079,447.70 | 1,469,099.16 | -1,710,742.65 | -769843 | -1,072,677.08 | -963948 | -482490 | 712769 | 193758 | 1,046,265.05 | -5,163,611.61 | 506354 | -4,657,257.73 | -0.003 |
| 2023-11-01 | 27 | -4,611,134.81 | 3,452,030.76 | -701825 | -292466 | -143244 | -1,443,406.90 | -64431 | -889412 | -126121 | -816851 | -2,296,638.53 | -3,340,221.93 | -5,636,860.46 | -0.0038 |
| 2023-11-02 | 28 | 6,593,304.79 | 1,785,766.01 | 763022 | 897591 | 1,682,964.27 | 2,063,878.42 | 756998 | -834620 | -337789 | -1,047,753.53 | 11,722,648.78 | 600714 | 12,323,363.03 | 0.0107 |
| 2023-11-03 | 29 | 6,185,295.97 | 2,010,045.64 | 712850 | 649696 | 2,817,991.47 | 1,936,160.89 | 1,267,532.85 | 0 | -285363 | 370885 | 12,375,878.75 | 3,289,215.07 | 15,665,093.82 | 0.0111 |
| 2023-11-06 | 30 | 18,109,726.84 | 3,298,911.10 | 441981 | 1,929,149.96 | 3,555,921.17 | 5,668,822.48 | 1,599,453.70 | -939401 | -311945 | 1,049,233.94 | 27,335,690.17 | 7,066,164.13 | 34,401,854.31 | 0.0256 |

… (726 more rows and more columns in the original file)

… (9 more sheets in the original file: BMAF, BMFS, BCIF, BCBF, BEPF, BEPF options, Positions, Changes, Factors)
