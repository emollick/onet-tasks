# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvid\_comparison\_2026-09-30.xlsx

[Open the file](inputs/Corvid_comparison_2026-09-30.xlsx) · Excel workbook, 8 KB

**Sheet: Side by side 30-Sep**

| Fund ID | Measure | Corvid RiskSuite (current) | DerivRisk RC3 | Limit used by Corvid | Corvid status | Note |
|---|---|---|---|---|---|---|
| BGEF | VaR ratio, % | 118.1 | 118.8 | 200 | Within limit |   |
| BMAF | VaR ratio, % | 176.4 | 173.1 | 200 | Within limit |   |
| BMFS | Fund VaR, 20-day, % of net assets | 12.55 | 13.4 | 15 | Within limit |   |
| BCIF | VaR ratio, % | 124 | 110.1 | 250 | Within limit |   |
| BCBF | Derivatives exposure, % of net assets | 8.71 | 5.65 | 10 | Within limit | Corvid does not cover this fund. Figure is from my spreadsheet. D. Larson |
| BEPF | VaR ratio, % | 111.2 | 135 | 200 | Within limit |   |
| BGEF | Fund VaR / Reference VaR, 20-day, % | 9.93 / 8.41 | 13.38 / 11.26 |   |   |   |
| BMAF | Fund VaR / Reference VaR, 20-day, % | 10.87 / 6.16 | 12.99 / 7.51 |   |   |   |
| BCIF | Fund VaR / Reference VaR, 20-day, % | 8.17 / 6.59 | 7.72 / 7.01 |   |   |   |
| BEPF | Fund VaR / Reference VaR, 20-day, % | 10.45 / 9.40 | 17.55 / 13.01 |   |   |   |

**Sheet: Corvid method**

| Item | Corvid RiskSuite setting |
|---|---|
| Method | Historical simulation, equal weights |
| Window | 252 daily changes |
| Confidence | 99%, 3rd largest loss |
| Horizon | One-day figure × square root of 20 |
| Options | Delta-gamma, implied volatility held constant |
| Reference: index funds | Designated index, % of index level |
| Reference: BMAF, BCIF | Securities and cash equivalents only, % of fund net assets |
| Limits | As held in the Corvid set-up, last reviewed 8 Feb 2026 |
| BCBF spreadsheet | 10-year equivalents at 8.10. Leaves out positions with hedge\_flag = Y, and swaps closed out with the same dealer |

**Sheet: Corvid contract**

| Term | Detail |
|---|---|
| Agreement | Corvid Analytics LLC, order form CA-22817 |
| Current term ends | 30 November 2026 |
| Extension | One extension only, of 1, 2 or 3 whole calendar months, chosen when notice is given |
| Notice | In writing, received not later than 30 October 2026 |
| Fee during extension | USD 41,500 per month |
| After expiry | Read-only access for 30 days; no new calculations |

## DerivRisk\_URS\_v1.2.docx

[Open the file](inputs/DerivRisk_URS_v1.2.docx) · Word document, 41 KB

**Halewood Fund Services, Inc.**

**DerivRisk 1.0: User Requirements Specification**

Client: Blandwood Capital Advisors, LLC, for the Blandwood Funds Document HFS-URS-0417 Version 1.2, 14 May 2026

| **Version** | **Date**    | **Prepared by** | **Change**                                                       |
|-------------|-------------|-----------------|------------------------------------------------------------------|
| 0.9         | 12 Jan 2026 | Carl Novak      | Draft for client workshop                                        |
| 1.0         | 27 Feb 2026 | Carl Novak      | Signed baseline                                                  |
| 1.1         | 3 Apr 2026  | Carl Novak      | CR-01 and CR-02 incorporated                                     |
| 1.2         | 14 May 2026 | Carl Novak      | CR-03 incorporated. Later changes are in the change request log. |

#### 1 Purpose and scope

DerivRisk is to give Blandwood Capital Advisors (the Adviser) the daily calculations, alerts and records it needs to meet Rule 18f-4 under the Investment Company Act of 1940 for six funds. It replaces the Corvid RiskSuite service, which the Adviser takes from another vendor.

In scope: the value-at-risk (VaR) calculation, the VaR limit tests and their escalation, the backtest, and the derivatives exposure test for the fund that operates as a limited derivatives user. Out of scope for release 1.0: stress testing, which the Adviser will continue to run in its own portfolio system, and preparation of Form N-PORT and Form N-RN filings.

#### 2 Terms

| **Term**                 | **Meaning**                                                                                                                                                                 |
|--------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Business Day             | A day on which the New York Stock Exchange is open for trading.                                                                                                             |
| Fund VaR / Reference VaR | VaR of the whole fund / VaR of the portfolio or index it is compared with.                                                                                                  |
| LDU                      | Limited derivatives user.                                                                                                                                                   |
| Book                     | Grouping of positions for the scenario export: EQ, FI (bonds and cash equivalents), FXF (currency forwards), FUT, OPT, SWP (interest rate swaps), CDX (credit index swaps). |
| Security master          | The instrument terms carried on each line of the position file.                                                                                                             |

#### 3 Requirements

##### Module A: VaR engine

| **ID** | **Requirement**                                                                                                                                                                                      |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A01    | VaR is by historical simulation using the most recent 756 daily factor changes, ending on the valuation date.                                                                                        |
| A02    | Confidence level is 99%. One-day VaR is the 8th largest loss of the 756 scenarios. No interpolation.                                                                                                 |
| A03    | The horizon is 20 trading days. The one-day figure is multiplied by the square root of 20.                                                                                                           |
| A04    | Factor changes are relative for equity, currency and commodity factors, and absolute for yields, spreads and implied volatility. They are applied to the level on the valuation date.                |
| A05    | Equity positions are revalued by beta to the assigned index and translated to US dollars at the scenario exchange rate.                                                                              |
| A06    | Exchange rates are stored as quoted in the market. Positions are translated to US dollars correctly whichever way the pair is quoted.                                                                |
| A07    | Bonds are revalued by duration, convexity and, where a spread factor is assigned, spread duration.                                                                                                   |
| A08    | Futures are revalued using the contract size in the security master.                                                                                                                                 |
| A09    | Currency forwards are revalued at the scenario exchange rate.                                                                                                                                        |
| A10    | Interest rate swaps are revalued by duration to the assigned swap rate.                                                                                                                              |
| A11    | Credit index swaps are revalued by spread duration to the assigned index spread.                                                                                                                     |
| A12    | Options are fully revalued in each scenario (Black-Scholes), with both the underlying level and implied volatility moved.                                                                            |
| A13    | Cash equivalents and Treasury bills (asset class MM) carry no price risk in release 1.0.                                                                                                             |
| A14    | Where the reference portfolio is a designated index, Reference VaR is calculated on the index with the same model, window and horizon as Fund VaR.                                                   |
| A15    | Where the reference portfolio is the fund’s own securities portfolio, it contains the fund’s securities and other investments and leaves out all derivatives transactions.                           |
| A16    | Fund VaR is expressed as a percentage of the fund’s net assets. Reference VaR is expressed as a percentage of the index level (designated index) or of the fund’s net assets (securities portfolio). |
| A17    | VaR percentages are shown to two decimals and the VaR ratio to one decimal.                                                                                                                          |
| A18    | Fund VaR for each fund is within 1.0% (relative) of an independent calculation on the same inputs.                                                                                                   |
| A19    | Scenario profit and loss is exportable by fund and book for every scenario in the window.                                                                                                            |
| A20    | If a factor level is missing the prior level is carried forward and the run log shows a warning.                                                                                                     |

##### Module B: Limit monitor and escalation

| **ID** | **Requirement**                                                                                                                                                                |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| B01    | Each fund is tested under the regime set for it: relative VaR, absolute VaR or LDU.                                                                                            |
| B02    | VaR limits are: open-end funds, 200% relative or 15% absolute; closed-end funds, 250% relative or 20% absolute.                                                                |
| B03    | The test is run at least once each Business Day.                                                                                                                               |
| B04    | Status is RED above the limit, AMBER from 80% of the limit up to and including the limit, and GREEN below that.                                                                |
| B05    | On the day a fund is first RED the breach day is 0. It then rises by one each Business Day while the fund stays RED.                                                           |
| B06    | If a fund is still RED on breach day 5, the system raises BOARD-RPT and NRN-DUE. NRN-DUE carries the date of the next Business Day. A BREACH-NOTICE is raised on breach day 0. |
| B07    | When the fund returns to AMBER or GREEN the breach day is cleared.                                                                                                             |
| B08    | A fund that goes RED again after clearing starts a new count from 0.                                                                                                           |
| B09    | The same count runs for an LDU fund whose derivatives exposure is above its limit. On breach day 5 the system raises LDU-EXC.                                                  |
| B10    | Alerts reach every named recipient within 15 minutes.                                                                                                                          |
| B11    | A manual change to a status needs a second approver.                                                                                                                           |

##### Module C: Backtest

| **ID** | **Requirement**                                                                                                                           |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------|
| C01    | The backtest is run at least weekly.                                                                                                      |
| C02    | The fund’s gain or loss on each Business Day T is compared with the one-day 99% VaR calculated at the close of the Business Day before T. |
| C03    | An exception is recorded where the loss is greater than that VaR.                                                                         |
| C04    | Exceptions are counted over the trailing 252 Business Days. Five or more flags the fund for a model review.                               |
| C05    | Daily profit and loss, VaR and the exception flag are exportable.                                                                         |

##### Module D: Derivatives exposure (LDU)

| **ID** | **Requirement**                                                                                                                                                                                                |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D01    | Derivatives exposure is the sum of the absolute notional amounts of the fund’s derivatives. Long and short positions are not netted.                                                                           |
| D02    | Interest rate derivatives are converted to 10-year equivalents: notional × modified duration ÷ 8.10. Notional of a future is contracts × contract size. Currency forwards are converted to US dollars at spot. |
| D03    | Options are delta-adjusted.                                                                                                                                                                                    |
| D04    | Positions that have been closed out are left out where the closing trade is with the same counterparty and no credit or market exposure remains.                                                               |
| D05    | Positions marked by the Adviser as hedges (hedge_flag = Y) are left out, provided their notional is not more than 110% of the value of the hedged positions.                                                   |
| D06    | The total is compared with 10% of net assets and given a status under B04.                                                                                                                                     |
| D07    | The value of assets sold short and, where so elected, reverse repurchase proceeds are included.                                                                                                                |

##### Module E: Platform and records

| **ID** | **Requirement**                                                                 |
|--------|---------------------------------------------------------------------------------|
| E01    | The overnight run is complete by 7:00 a.m. Eastern.                             |
| E02    | Access is by role: viewer, analyst, approver, administrator.                    |
| E03    | Every change to set-up data is logged with user, time, old value and new value. |
| E04    | Results and alerts are kept for at least five years.                            |
| E05    | All result tables export to CSV or Excel.                                       |

#### Appendix A Revaluation formulas

All shocks are decimals (a yield change from 4.10 to 4.15 is 0.0005; a spread change of 5 basis points is 0.0005; a volatility change from 17.4 to 18.4 is 0.01). r is a relative change; Δ is an absolute change; fx is the relative change in the US dollar value of the position currency (zero for USD).

| **Asset class** | **Scenario profit and loss in US dollars**                                                                                                                                                                                                                        |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| EQ              | market value × \[ (1 + beta × r index) × (1 + fx) − 1 \]                                                                                                                                                                                                          |
| FI              | market value × \[ (1 + x) × (1 + fx) − 1 \], where x = −duration × Δy + ½ × convexity × Δy² − spread duration × Δs                                                                                                                                                |
| MM              | 0                                                                                                                                                                                                                                                                 |
| FXF             | quantity × fx_to_usd × fx. Quantity is in foreign currency, positive to buy and negative to sell.                                                                                                                                                                 |
| EQFUT, CMFUT    | contracts × contract size × price × beta × r                                                                                                                                                                                                                      |
| IRFUT           | contracts × contract size × price ÷ 100 × (−duration × Δy)                                                                                                                                                                                                        |
| IRS             | notional × (−duration × Δy). Positive notional receives fixed.                                                                                                                                                                                                    |
| CDX             | notional × (−spread duration × Δs). Positive notional sells protection.                                                                                                                                                                                           |
| OPT             | contracts × contract size × \[ BS(S × (1 + beta × r), K, T, σ + Δσ) − BS(S, K, T, σ) \]. European exercise, flat rate 3.75% continuously compounded, no dividend yield, T = calendar days to expiry ÷ 365 and not shortened in the scenario, volatility floor 1%. |

#### Appendix B Factor file

Equity and commodity factors are index levels or prices. Yields, swap rates and VOL_US_LC are in percent. IG_OAS, HY_OAS, CDX_IG and CDX_HY are in basis points. EURUSD, GBPUSD and AUDUSD are US dollars per unit of foreign currency. USDJPY and USDCAD are units of foreign currency per US dollar. EQ_ACWI is a US dollar index.

## DerivRisk\_change\_requests.xlsx

[Open the file](inputs/DerivRisk_change_requests.xlsx) · Excel workbook, 6 KB

**Sheet: Change requests**

| CR | Raised | Raised by | Req. | Change | Reason | Status | Decided | Approved for Halewood | Approved for Blandwood | In URS version |
|---|---|---|---|---|---|---|---|---|---|---|
| CR-01 | 2026-03-09 | Maxine Torres | A17 | Show the VaR ratio to one decimal rather than whole percent. | Closer reading near the limit. | Approved | 2026-03-16 | Carl Novak | Maxine Torres | 1.1 |
| CR-02 | 2026-03-11 | Maxine Torres | A12 | Full revaluation of options with implied volatility moved, in place of delta-gamma. | Equity Premium Fund sells index puts and calls. | Approved | 2026-03-30 | Carl Novak | Maxine Torres | 1.1 |
| CR-03 | 2026-04-20 | Maxine Torres | A01, A02 | Lengthen the scenario window from 504 to 756 changes; VaR becomes the 8th largest loss. | Longer history. | Approved | 2026-05-11 | Carl Novak | Maxine Torres | 1.2 |
| CR-04 | 2026-05-04 | Olga Jenkins | A01 | Weight recent scenarios more heavily (decay 0.98). | Quicker response to volatile markets. | Withdrawn | 2026-05-28 |   |   |   |
| CR-05 | 2026-05-29 | Maxine Torres | B04 | AMBER starts at 90% of the limit, not 80%. | Too many AMBER days in the May demonstration. | Approved | 2026-06-12 | Carl Novak | Maxine Torres | Next |
| CR-06 | 2026-06-22 | Danielle Larson | B10 | Add Blandwood fund operations mailbox to the recipients of all alerts. | Cover for holidays. | Approved | 2026-06-24 | Carl Novak | Danielle Larson | Next |
| CR-07 | 2026-07-06 | Carl Novak | C01 | Run the backtest on the last Business Day of each month instead of weekly. | The Friday batch window is tight, and a month-end run lines up with the board pack. | Approved | 2026-07-09 | Carl Novak | Danielle Larson | Next |
| CR-08 | 2026-07-20 | Silvia Munoz | New | Add a stress testing module. | One system for the whole program. | Deferred to release 1.1 | 2026-08-03 |   |   |   |
| CR-09 | 2026-08-12 | Danielle Larson | D01 | Net long and short Treasury futures of the same tenor. | Roll periods overstate exposure. | Rejected | 2026-08-19 |   |   |   |

## Fund\_setup\_2026-09-30.xlsx

[Open the file](inputs/Fund_setup_2026-09-30.xlsx) · Excel workbook, 8 KB

**Sheet: Funds**

| Fund ID | Fund | Form | Regime | Reference portfolio | Securities and cash equivalents (USD) | Options at market value (USD) | Other net assets (USD) | Borrowings (USD) | Net assets 30-Sep-2026 (USD) | Basis for the choice |
|---|---|---|---|---|---|---|---|---|---|---|
| BGEF | Blandwood Global Equity Fund | Open-end | Relative VaR | Designated index: EQ\_ACWI | 1,222,043,094.99 | 0 | 13,262,418.36 | 0 | 1,235,305,513.35 | Index approved by the Derivatives Risk Manager, 11 Feb 2026 |
| BMAF | Blandwood Multi-Asset Fund | Open-end | Relative VaR | Fund’s securities portfolio | 848,500,652.68 | 0 | 4,871,930.12 | 0 | 853,372,582.80 | Approved by the Derivatives Risk Manager, 11 Feb 2026 |
| BMFS | Blandwood Managed Futures Strategy Fund | Open-end | Absolute VaR | None | 395113320 | 0 | 11,406,228.75 | 0 | 406,519,548.75 | Determined that no reference portfolio is appropriate, 11 Feb 2026 |
| BCIF | Blandwood Credit Income Fund | Closed-end | Relative VaR | Fund’s securities portfolio | 358,560,007.50 | 0 | 2,914,077.41 | -92000000 | 269,474,084.91 | Approved by the Derivatives Risk Manager, 11 Feb 2026 |
| BCBF | Blandwood Core Bond Fund | Open-end | Limited derivatives user | Not applicable | 955,748,582.32 | 0 | 9,318,556.02 | 0 | 965,067,138.34 | LDU policies adopted 19 Aug 2022 |
| BEPF | Blandwood Equity Premium Fund | Open-end | Relative VaR | Designated index: EQ\_US\_LC | 539,348,061.10 | -5564750 | 5,127,390.88 | 0 | 538,910,701.98 | Index approved by the Derivatives Risk Manager, 11 Feb 2026 |

**Sheet: Capital structure**

| Fund ID | Item | Counterparty / holder | Amount (USD) | Dates | Position at 30-Sep-2026 |
|---|---|---|---|---|---|
| BGEF | Committed line of credit | Harwick Bank NA | 75000000 | Renewed 2-Mar-2026 | Undrawn |
| BMAF | Committed line of credit | Harwick Bank NA | 50000000 | Renewed 2-Mar-2026 | Undrawn |
| BCIF | Secured revolving credit facility | Northmark Bank plc | 110000000 | Expires 30-Jun-2028 | USD 92,000,000 drawn |
| BCIF | Series A Term Preferred Shares | Institutional holders | 60000000 | Issued 22-Sep-2021; notice of redemption 14-Aug-2026 | Redeemed in full 15-Sep-2026, partly from the facility |
| BCIF | Common shares | NYSE listed |   | IPO 28-Oct-2014 | 18,642,310 shares outstanding |
| BEPF | Committed line of credit | Harwick Bank NA | 40000000 | Renewed 2-Mar-2026 | Undrawn |

**Sheet: Alert recipients**

| Name | Role | Alerts |
|---|---|---|
| Maxine Torres | Derivatives Risk Manager, Blandwood | All |
| Silvia Munoz | Chief Compliance Officer, Blandwood | All |
| Sandra Watson | Secretary to the Board, Blandwood Funds | BOARD-RPT, NRN-DUE, LDU-EXC |
| Danielle Larson | Fund Operations, Blandwood | All (CR-06) |

## QA\_test\_summary\_RC3.pdf

[Open the file](inputs/QA_test_summary_RC3.pdf) · PDF, 4 KB

```
QA-2291-01     Halewood Fund Services, Inc.     Internal
Page 1
DerivRisk 1.0: development test summary
Prepared by Emily Evans, Development QA, for Olga Jenkins, Lead Developer. Report QA-2291-01, 2
October 2026. Covers tests run by the development team up to RC3 (build 2291).
Test
Req.
What was done
Release
Result
T-01
A02, A03,
A18
Fund VaR for two sample funds compared with the QA reference calculator
at 30 Sep 2026. BGEF: calculator 13.50%, system 13.38%, difference
0.9%. BEPF: calculator 17.60%, system 17.55%, difference 0.3%.
Tolerance 1.0%.
RC3
Pass
T-02
A01
Window setting in the configuration file read back: LOOKBACK = 3Y.
RC3
Pass
T-03
A08
Contract size for US Large Cap Index future read back from instrument
table: 50.
RC3
Pass
T-04
A12
Single long call and single long put, underlying moved ±5%. Values agree
with a textbook calculator to the cent.
RC1
Pass
T-05
A14, A15
Reference VaR present for all four relative VaR funds.
RC3
Pass
T-06
A20
Gap inserted in WTI for one date. Prior value carried, warning logged.
RC2
Pass
T-07
B01, B02,
B04
Regime, limit and status for all six funds agree with set-up.
RC3
Pass
T-08
B05, B06
Test fund replayed as RED from Monday 10 August to Monday 17 August
2026. Breach day 5 and both alerts on 17 August.
RC3
Pass
T-09
B08
Test fund RED, cleared, RED again. Second count started at 0.
RC2
Pass
T-10
B09
Shares code with B05 and B06. Not run separately.
n/a
Pass
T-11
B10
Forty alerts sent to the four named recipients. Slowest 3 min 12 s.
RC3
Pass
T-12
B11
Override by one user blocked until a second user approved.
RC2
Pass
T-13
C02, C03,
C04
Exception flags agree with the profit and loss and VaR columns in the
backtest export.
RC3
Pass
T-14
D01, D02,
D04, D05
BCBF exposure report adds across and down.
RC3
Pass
T-15
D03
Delta of one put option on a Treasury future agreed to vendor screen.
RC1
Pass
T-16
D07
No short sales or reverse repurchase agreements in the test funds.
n/a
Not run
T-17
E01
Ten overnight runs, 17 to 30 September 2026. Latest finish 5:41 a.m.
Eastern.
RC3
Pass
T-18
E02
Four roles tried against 22 functions.
RC3
Pass
T-19
E03
Six set-up fields changed. All six in the log with user, time, old and new
value.
RC2
Pass
T-20
E04
Retention setting on the archive read back: 7 years.
RC3
Pass
T-21
A19, C05,
E05
All tables exported to CSV and opened in Excel.
RC3
Pass
Summary: 21 tests listed, 20 passed, 1 not run, no open items. RC3 is released to Analytics Assurance for
the client acceptance test.
```

## RC3\_backtest\_252d.csv

[Open the file](inputs/RC3_backtest_252d.csv) · CSV table, 60 KB

| date | fund\_id | net\_assets\_usd | var\_1d\_99\_usd | pnl\_usd | exception |
|---|---|---|---|---|---|
| 2025-09-29 | BGEF | 1268565152.99 | 37948680 |   |   |
| 2025-09-30 | BGEF | 1267407050.53 | 37757053 | -8283747 | N |
| 2025-10-01 | BGEF | 1272801349.09 | 37843256 | 10192016 | N |
| 2025-10-02 | BGEF | 1269529787.76 | 37786509 | 1757721 | N |
| 2025-10-03 | BGEF | 1270874607.94 | 38094554 | -630975 | N |
| 2025-10-06 | BGEF | 1270582999.17 | 37900974 | -10973852 | N |
| 2025-10-07 | BGEF | 1269862515.86 | 37882242 | -15666471 | N |
| 2025-10-08 | BGEF | 1272030971.75 | 37655807 | 21506826 | N |
| 2025-10-09 | BGEF | 1268336422.54 | 37876095 | 7430808 | N |
| 2025-10-10 | BGEF | 1266339754.68 | 38094057 | 2917689 | N |
| 2025-10-13 | BGEF | 1266108470.96 | 37551000 | -12061095 | N |
| 2025-10-14 | BGEF | 1269640815.79 | 37705640 | 18563767 | N |
| 2025-10-15 | BGEF | 1269821720.74 | 37658241 | 27043208 | N |
| 2025-10-16 | BGEF | 1271642808.34 | 37752533 | -535624 | N |
| 2025-10-17 | BGEF | 1267857318.55 | 37698917 | -3088863 | N |
| 2025-10-20 | BGEF | 1265346635.51 | 37618310 | 9199868 | N |
| 2025-10-21 | BGEF | 1267311024.12 | 37784430 | 4836926 | N |
| 2025-10-22 | BGEF | 1266037905.44 | 37694735 | -3523411 | N |
| 2025-10-23 | BGEF | 1265910304.45 | 37987015 | 6067618 | N |
| 2025-10-24 | BGEF | 1267391513.91 | 38258589 | 6778168 | N |
| 2025-10-27 | BGEF | 1262927999.42 | 37565150 | 578038 | N |
| 2025-10-28 | BGEF | 1260503153.28 | 37720357 | -824110 | N |
| 2025-10-29 | BGEF | 1260313908.8 | 37728990 | 5001752 | N |
| 2025-10-30 | BGEF | 1257199291.25 | 37360265 | 9612411 | N |
| 2025-10-31 | BGEF | 1255770725.81 | 37232297 | -2168980 | N |
| 2025-11-03 | BGEF | 1255685507.55 | 37316422 | 11094126 | N |
| 2025-11-04 | BGEF | 1254349926.26 | 37532128 | 12269856 | N |
| 2025-11-05 | BGEF | 1253810612.93 | 37788196 | -1785767 | N |
| 2025-11-06 | BGEF | 1253892994.97 | 37685788 | 89625 | N |
| 2025-11-07 | BGEF | 1256564514.51 | 37711437 | -15248519 | N |
| 2025-11-10 | BGEF | 1259742413.32 | 38058467 | 10514004 | N |
| 2025-11-11 | BGEF | 1258947375.5 | 38039855 | -23575636 | N |
| 2025-11-12 | BGEF | 1257281125.93 | 37884565 | -12126850 | N |
| 2025-11-13 | BGEF | 1259071448.78 | 37449272 | 2249100 | N |
| 2025-11-14 | BGEF | 1260100391.19 | 37611025 | -6758410 | N |
| 2025-11-17 | BGEF | 1260602668.37 | 37697920 | -6665786 | N |
| 2025-11-18 | BGEF | 1258772112.48 | 37546359 | 8956193 | N |
| 2025-11-19 | BGEF | 1260071736.46 | 37574995 | -10616542 | N |
| 2025-11-20 | BGEF | 1261831433.16 | 37264516 | -6276125 | N |
| 2025-11-21 | BGEF | 1258233203.43 | 37274227 | 15471629 | N |
| 2025-11-24 | BGEF | 1260283153.06 | 37649549 | 2480229 | N |
| 2025-11-25 | BGEF | 1260136364.35 | 37885882 | -8178486 | N |
| 2025-11-26 | BGEF | 1258638207.08 | 37619826 | -2225186 | N |
| 2025-11-28 | BGEF | 1255466272.25 | 37352130 | 12815416 | N |
| 2025-12-01 | BGEF | 1254779912.11 | 37204183 | -6222046 | N |
| 2025-12-02 | BGEF | 1254657158.58 | 37101027 | 27501445 | N |
| 2025-12-03 | BGEF | 1253905009.11 | 37190961 | -18928158 | N |
| 2025-12-04 | BGEF | 1251491048.11 | 37318800 | -3421477 | N |
| 2025-12-05 | BGEF | 1249099809.27 | 37064531 | -437322 | N |
| 2025-12-08 | BGEF | 1250510390.49 | 36995907 | -7234374 | N |
| 2025-12-09 | BGEF | 1250605868.62 | 36727501 | 6477429 | N |
| 2025-12-10 | BGEF | 1251175492.17 | 37289780 | 14526620 | N |
| 2025-12-11 | BGEF | 1252435450.1 | 37064521 | 3692611 | N |
| 2025-12-12 | BGEF | 1253874313.13 | 37419621 | 4048268 | N |
| 2025-12-15 | BGEF | 1257360163.15 | 37585082 | 4757140 | N |
| 2025-12-16 | BGEF | 1257216685.55 | 37663855 | 10757160 | N |
| 2025-12-17 | BGEF | 1256694889.36 | 37756673 | -7578921 | N |
| 2025-12-18 | BGEF | 1254769610.45 | 37516369 | 12478539 | N |
| 2025-12-19 | BGEF | 1255270483.51 | 37743271 | 10180952 | N |

… (1,206 more rows in the original file)

## RC3\_daily\_monitor\_2026Q3.csv

[Open the file](inputs/RC3_daily_monitor_2026Q3.csv) · CSV table, 24 KB

| as\_of\_date | fund\_id | regime | net\_assets\_usd | fund\_var\_pct | reference\_var\_pct | ratio\_pct | derivatives\_exposure\_pct | limit\_pct | status | breach\_day | alert |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07-01 | BCBF | LDU | 970669065.84 |   |   |   | 5.49 | 10 | GREEN |   |   |
| 2026-07-01 | BCIF | RELATIVE | 273709036.36 | 7.89 | 6.87 | 114.9 |   | 250 | GREEN |   |   |
| 2026-07-01 | BEPF | RELATIVE | 542501294.23 | 17.42 | 12.62 | 138.0 |   | 200 | GREEN |   |   |
| 2026-07-01 | BGEF | RELATIVE | 1240121858.5 | 13.98 | 11.38 | 122.8 |   | 200 | GREEN |   |   |
| 2026-07-01 | BMAF | RELATIVE | 862992079.43 | 12.79 | 7.39 | 173.1 |   | 200 | GREEN |   |   |
| 2026-07-01 | BMFS | ABSOLUTE | 407942768.52 | 13.9 |   |   |   | 15 | AMBER |   |   |
| 2026-07-02 | BCBF | LDU | 970572974.29 |   |   |   | 5.49 | 10 | GREEN |   |   |
| 2026-07-02 | BCIF | RELATIVE | 273403868.04 | 7.89 | 6.86 | 115.0 |   | 250 | GREEN |   |   |
| 2026-07-02 | BEPF | RELATIVE | 542383807.94 | 17.33 | 12.61 | 137.4 |   | 200 | GREEN |   |   |
| 2026-07-02 | BGEF | RELATIVE | 1238618554.46 | 14.08 | 11.41 | 123.3 |   | 200 | GREEN |   |   |
| 2026-07-02 | BMAF | RELATIVE | 864320471.34 | 12.82 | 7.35 | 174.3 |   | 200 | GREEN |   |   |
| 2026-07-02 | BMFS | ABSOLUTE | 407429353.58 | 13.81 |   |   |   | 15 | AMBER |   |   |
| 2026-07-06 | BCBF | LDU | 970330173.21 |   |   |   | 5.5 | 10 | GREEN |   |   |
| 2026-07-06 | BCIF | RELATIVE | 272339781.51 | 7.89 | 6.84 | 115.4 |   | 250 | GREEN |   |   |
| 2026-07-06 | BEPF | RELATIVE | 541935982.36 | 17.16 | 12.68 | 135.3 |   | 200 | GREEN |   |   |
| 2026-07-06 | BGEF | RELATIVE | 1238331621.33 | 13.95 | 11.37 | 122.7 |   | 200 | GREEN |   |   |
| 2026-07-06 | BMAF | RELATIVE | 866700755.89 | 12.87 | 7.37 | 174.7 |   | 200 | GREEN |   |   |
| 2026-07-06 | BMFS | ABSOLUTE | 407543121.66 | 13.88 |   |   |   | 15 | AMBER |   |   |
| 2026-07-07 | BCBF | LDU | 970137711.74 |   |   |   | 5.5 | 10 | GREEN |   |   |
| 2026-07-07 | BCIF | RELATIVE | 272263578.61 | 7.87 | 6.87 | 114.6 |   | 250 | GREEN |   |   |
| 2026-07-07 | BEPF | RELATIVE | 543959725.04 | 17.07 | 12.65 | 135.0 |   | 200 | GREEN |   |   |
| 2026-07-07 | BGEF | RELATIVE | 1239843563.56 | 13.79 | 11.37 | 121.3 |   | 200 | GREEN |   |   |
| 2026-07-07 | BMAF | RELATIVE | 866527084.61 | 12.73 | 7.38 | 172.6 |   | 200 | GREEN |   |   |
| 2026-07-07 | BMFS | ABSOLUTE | 408666487.98 | 13.89 |   |   |   | 15 | AMBER |   |   |
| 2026-07-08 | BCBF | LDU | 970214631.08 |   |   |   | 5.5 | 10 | GREEN |   |   |
| 2026-07-08 | BCIF | RELATIVE | 272221252.24 | 8.04 | 6.84 | 117.6 |   | 250 | GREEN |   |   |
| 2026-07-08 | BEPF | RELATIVE | 543261106.41 | 17.12 | 12.66 | 135.3 |   | 200 | GREEN |   |   |
| 2026-07-08 | BGEF | RELATIVE | 1240240514.15 | 13.81 | 11.41 | 121.0 |   | 200 | GREEN |   |   |
| 2026-07-08 | BMAF | RELATIVE | 868168695.31 | 13.57 | 7.38 | 183.9 |   | 200 | AMBER |   |   |
| 2026-07-08 | BMFS | ABSOLUTE | 408774477.07 | 14.75 |   |   |   | 15 | AMBER |   |   |
| 2026-07-09 | BCBF | LDU | 971089500.7 |   |   |   | 5.48 | 10 | GREEN |   |   |
| 2026-07-09 | BCIF | RELATIVE | 272340394.38 | 8.05 | 6.84 | 117.7 |   | 250 | GREEN |   |   |
| 2026-07-09 | BEPF | RELATIVE | 544635975.2 | 16.14 | 12.74 | 126.7 |   | 200 | GREEN |   |   |
| 2026-07-09 | BGEF | RELATIVE | 1241898618.06 | 13.71 | 11.45 | 119.8 |   | 200 | GREEN |   |   |
| 2026-07-09 | BMAF | RELATIVE | 866938081.58 | 13.47 | 7.4 | 182.1 |   | 200 | AMBER |   |   |
| 2026-07-09 | BMFS | ABSOLUTE | 409006191.71 | 14.67 |   |   |   | 15 | AMBER |   |   |
| 2026-07-10 | BCBF | LDU | 970367553.9 |   |   |   | 5.5 | 10 | GREEN |   |   |
| 2026-07-10 | BCIF | RELATIVE | 272086856.53 | 8.01 | 6.86 | 116.9 |   | 250 | GREEN |   |   |
| 2026-07-10 | BEPF | RELATIVE | 543816307.14 | 16.21 | 12.72 | 127.4 |   | 200 | GREEN |   |   |
| 2026-07-10 | BGEF | RELATIVE | 1241443918.5 | 13.74 | 11.45 | 119.9 |   | 200 | GREEN |   |   |
| 2026-07-10 | BMAF | RELATIVE | 866496483.6 | 13.61 | 7.41 | 183.6 |   | 200 | AMBER |   |   |
| 2026-07-10 | BMFS | ABSOLUTE | 409826300.46 | 14.66 |   |   |   | 15 | AMBER |   |   |
| 2026-07-13 | BCBF | LDU | 970777887.86 |   |   |   | 5.49 | 10 | GREEN |   |   |
| 2026-07-13 | BCIF | RELATIVE | 271290800.87 | 7.92 | 6.83 | 116.0 |   | 250 | GREEN |   |   |
| 2026-07-13 | BEPF | RELATIVE | 543149243.77 | 16.39 | 12.72 | 128.8 |   | 200 | GREEN |   |   |
| 2026-07-13 | BGEF | RELATIVE | 1240335039.34 | 13.83 | 11.35 | 121.9 |   | 200 | GREEN |   |   |
| 2026-07-13 | BMAF | RELATIVE | 868582226.22 | 13.43 | 7.39 | 181.6 |   | 200 | AMBER |   |   |
| 2026-07-13 | BMFS | ABSOLUTE | 410218935.12 | 14.59 |   |   |   | 15 | AMBER |   |   |
| 2026-07-14 | BCBF | LDU | 971638879.07 |   |   |   | 5.46 | 10 | GREEN |   |   |
| 2026-07-14 | BCIF | RELATIVE | 271004728.82 | 7.84 | 6.84 | 114.6 |   | 250 | GREEN |   |   |
| 2026-07-14 | BEPF | RELATIVE | 544609023.34 | 16.57 | 12.78 | 129.7 |   | 200 | GREEN |   |   |
| 2026-07-14 | BGEF | RELATIVE | 1240653840.13 | 13.76 | 11.37 | 121.0 |   | 200 | GREEN |   |   |
| 2026-07-14 | BMAF | RELATIVE | 868104422.02 | 13.31 | 7.4 | 179.8 |   | 200 | GREEN |   |   |
| 2026-07-14 | BMFS | ABSOLUTE | 410228660.04 | 15.76 |   |   |   | 15 | RED | 0 | BREACH-NOTICE |
| 2026-07-15 | BCBF | LDU | 972461787.45 |   |   |   | 5.44 | 10 | GREEN |   |   |
| 2026-07-15 | BCIF | RELATIVE | 271769372.44 | 7.83 | 6.86 | 114.1 |   | 250 | GREEN |   |   |
| 2026-07-15 | BEPF | RELATIVE | 544179964.28 | 16.61 | 12.75 | 130.3 |   | 200 | GREEN |   |   |
| 2026-07-15 | BGEF | RELATIVE | 1243262751.6 | 13.82 | 11.34 | 121.9 |   | 200 | GREEN |   |   |
| 2026-07-15 | BMAF | RELATIVE | 868633241.78 | 13.31 | 7.38 | 180.3 |   | 200 | AMBER |   |   |

… (325 more rows in the original file)

## RC3\_run\_2026-09-30.xlsx

[Open the file](inputs/RC3_run_2026-09-30.xlsx) · Excel workbook, 8 KB

**Sheet: Fund summary**

| Fund ID | Fund | Regime | Net assets (USD) | One-day 99% VaR (USD) | Fund VaR, 20-day (%) | Reference portfolio | Reference VaR, 20-day (%) | VaR ratio (%) | Derivatives exposure (%) | Limit (%) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BGEF | Blandwood Global Equity Fund | RELATIVE | 1,235,305,513.35 | 36953730 | 13.38 | Index EQ\_ACWI | 11.26 | 118.8 |   | 200 | GREEN |
| BMAF | Blandwood Multi-Asset Fund | RELATIVE | 853,372,582.80 | 24788986 | 12.99 | Securities portfolio | 7.51 | 173.1 |   | 200 | GREEN |
| BMFS | Blandwood Managed Futures Strategy Fund | ABSOLUTE | 406,519,548.75 | 12177177 | 13.4 | None |   |   |   | 15 | GREEN |
| BCIF | Blandwood Credit Income Fund | RELATIVE | 269,474,084.91 | 4652214 | 7.72 | Securities portfolio | 7.01 | 110.1 |   | 250 | GREEN |
| BCBF | Blandwood Core Bond Fund | LDU | 965,067,138.34 |   |   |   |   |   | 5.65 | 10 | GREEN |
| BEPF | Blandwood Equity Premium Fund | RELATIVE | 538,910,701.98 | 21151412 | 17.55 | Index EQ\_US\_LC | 13.01 | 135 |   | 200 | GREEN |

**Sheet: LDU exposure BCBF**

| Line | USD | % of net assets |
|---|---|---|
| Interest rate derivatives, 10-year equivalent | 145750617 | 15.1 |
| Currency derivatives | 50544280 | 5.24 |
| Credit derivatives | 23000000 | 2.38 |
| Gross derivatives exposure | 219294897 | 22.72 |
| Less: closed-out positions | -55530864 | -5.75 |
| Less: positions marked as hedges | -109218354 | -11.32 |
| Derivatives exposure for the 10% test | 54545679 | 5.65 |

**Sheet: Run information**

| Item | Value |
|---|---|
| Release | DerivRisk 1.0 RC3, build 1.0.0.2291 (14 Sep 2026) |
| Valuation date | 30 Sep 2026 |
| Run started / finished | 1 Oct 2026 04:48 / 05:37 Eastern |
| Position file | positions\_2026-09-30.csv, 300 lines |
| Factor file | risk\_factor\_levels.csv, 28 factors, 815 dates |
| Set-up file | Fund\_setup\_2026-09-30.xlsx |
| Scenario window | LOOKBACK = 3Y |
| Monitor replay | 1 Jul to 30 Sep 2026, run 1 Oct 2026 using each day’s positions; daily position files not retained |
| Backtest | Month-end schedule. Last run 30 Sep 2026; previous run 31 Aug 2026 |
| Warnings | 0 |

## RC3\_scenario\_pnl\_2026-09-30.csv

[Open the file](inputs/RC3_scenario_pnl_2026-09-30.csv) · CSV table, 172 KB

| scenario\_date | BGEF\_EQ | BGEF\_FI | BGEF\_FXF | BGEF\_FUT | BGEF\_TOTAL | BGEF\_REF | BMAF\_EQ | BMAF\_FI | BMAF\_FXF | BMAF\_FUT | BMAF\_SWP | BMAF\_CDX | BMAF\_TOTAL | BMAF\_REF | BMFS\_FI |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-10-04 | -3598582 | 0 | 793994 | -246252 | -3050839 | -0.00090125 | -630354 | 352063 | 149844 | 1312836 | 69190 | 254193 | 1507772 | -24098 | -9710 |
| 2023-10-05 | 13351096 | 0 | -640917 | 3685329 | 16395508 | 0.01244226 | 6821618 | 1903766 | -245314 | 6509255 | 394383 | 1455650 | 16839358 | 10181034 | 30463 |
| 2023-10-06 | -343748 | 0 | 1313488 | -572544 | 397196 | -0.0026883 | -1067204 | -172608 | 401355 | -873180 | -27676 | -242277 | -1981590 | -1482090 | 18141 |
| 2023-10-09 | -4668007 | 0 | 744004 | -610391 | -4534394 | -0.00215643 | -662486 | 462267 | -186631 | -518747 | 304436 | -612644 | -1213805 | -812863 | 21383 |
| 2023-10-10 | 1166834 | 0 | -518037 | 339977 | 988775 | 0.00571146 | 1553416 | 1095147 | -158168 | 1311171 | 200651 | -737754 | 3264462 | 1910808 | 4533 |
| 2023-10-11 | -17513908 | 0 | 79181 | -3548093 | -20982820 | -0.01401338 | -5902362 | -1206843 | -122144 | -5070309 | -269841 | -1064432 | -13635930 | -8173636 | -33634 |
| 2023-10-12 | 4382619 | 0 | -744618 | 1160162 | 4798163 | 0.00462336 | 1353149 | 1113211 | -408644 | 1334979 | 221408 | 786408 | 4400511 | 3252768 | 37601 |
| 2023-10-13 | 83937 | 0 | -572507 | -1300157 | -1788727 | -0.00297508 | -1708662 | -2549254 | 225812 | -3035591 | -595034 | -1414939 | -9077669 | -5672856 | -47197 |
| 2023-10-16 | -1921526 | 0 | -256873 | -226267 | -2404667 | -0.0025488 | -1235183 | 557381 | 219144 | -143764 | 145299 | -179722 | -636846 | -857525 | 14252 |
| 2023-10-17 | 6182666 | 0 | -350724 | 1087434 | 6919376 | 0.00458087 | 1571481 | 1999048 | -23597 | 2114157 | 456654 | -86386 | 6031358 | 3484144 | 53187 |
| 2023-10-18 | 11792952 | 0 | -1031744 | 1987980 | 12749188 | 0.01014362 | 4326884 | -717753 | -275146 | 2402540 | -345950 | 386254 | 5776828 | 3995384 | -26526 |
| 2023-10-19 | -2821106 | 0 | 462829 | 137923 | -2220354 | -0.00277914 | -1088635 | 1285176 | 183599 | 432179 | 422059 | 607679 | 1842057 | 804220 | 46691 |
| 2023-10-20 | 3106911 | 0 | -324175 | 441576 | 3224312 | 0.00032334 | 1279139 | 315113 | 98066 | 280317 | -166056 | 157877 | 1964457 | 1752129 | 37601 |
| 2023-10-23 | -7958375 | 0 | 570957 | -1679577 | -9066995 | -0.00811169 | -2796717 | -95511 | 283058 | -2595717 | -20757 | 540159 | -4685485 | -2352069 | -20707 |
| 2023-10-24 | 2130981 | 0 | -66516 | 632283 | 2696748 | 0.00147422 | 1408325 | 2110115 | -130570 | 1955754 | 512006 | 355473 | 6211102 | 3873912 | 23976 |
| 2023-10-25 | -3305084 | 0 | -110636 | -669351 | -4085071 | -0.00254122 | -2712242 | 795856 | 201197 | -840204 | 166056 | 158870 | -2230467 | -1757515 | 9716 |
| 2023-10-26 | 218249 | 0 | -149084 | -500650 | -431486 | 4.66e-05 | -1419520 | -1586411 | -87187 | -2022680 | -394383 | -186673 | -5696855 | -3192604 | -18767 |
| 2023-10-27 | -10938720 | 0 | 864068 | -1828042 | -11902693 | -0.00782913 | -3555173 | 1120749 | 114703 | -1766391 | 345950 | 108230 | -3631932 | -2326193 | 11012 |
| 2023-10-30 | 2464710 | 0 | -443781 | 496186 | 2517115 | 0.00252071 | 1073056 | 1954742 | -277588 | 832892 | 553520 | 193623 | 4330246 | 3221421 | 32409 |
| 2023-10-31 | -3051164 | 0 | -146922 | -1446439 | -4644525 | -0.00296727 | -1652308 | 776001 | 228567 | -1386529 | 256003 | -234334 | -2012599 | -1110641 | 16196 |
| 2023-11-01 | -3926752 | 0 | -203008 | -1507838 | -5637597 | -0.00375928 | -1625100 | 95119 | -285212 | -2698861 | -62271 | -292917 | -4869242 | -1822898 | 20086 |
| 2023-11-02 | 9616622 | 0 | -131762 | 2820876 | 12305736 | 0.01069149 | 3711559 | -224861 | -267642 | 3622740 | -83028 | 443844 | 7202612 | 3930542 | -4532 |
| 2023-11-03 | 13131514 | 0 | -657147 | 3203694 | 15678061 | 0.01113842 | 4437082 | -699808 | 0 | 3045365 | -325193 | 362423 | 6819869 | 4099697 | -22000 |
| 2023-11-06 | 29483945 | 0 | -2307805 | 7268276 | 34444416 | 0.02564694 | 12427060 | -1464535 | -301242 | 9507197 | -477411 | 2069287 | 21760355 | 13031812 | -27172 |
| 2023-11-07 | -1271760 | 0 | 161258 | 50657 | -1059844 | -0.00051001 | -850954 | -2099946 | 7772 | -921523 | -636548 | -312776 | -4813976 | -3263676 | -47842 |
| 2023-11-08 | -6964878 | 0 | 470885 | -1839438 | -8333431 | -0.0063634 | -2545348 | 1016832 | 0 | -1837722 | 387464 | -541152 | -3519927 | -2069669 | 33058 |
| 2023-11-09 | 5957759 | 0 | -126380 | -93162 | 5738217 | 0.00398749 | 1946560 | 1266164 | 54410 | 1539391 | 179894 | 269087 | 5255507 | 3481811 | 27219 |
| 2023-11-10 | 1243353 | 0 | 15431 | 619469 | 1878253 | 0.00323449 | 262369 | -647503 | -50586 | 845691 | -145299 | 1986 | 266657 | -383149 | -30403 |
| 2023-11-13 | -3671113 | 0 | 1287575 | -115740 | -2499277 | -0.00124464 | -1043863 | 138631 | 377020 | -192576 | -27676 | 168800 | -579664 | -736432 | -3237 |
| 2023-11-14 | -590199 | 0 | -1083962 | -105093 | -1779253 | -0.00087083 | -252614 | 1229918 | -141128 | 329842 | 415140 | -151920 | 1429238 | 825384 | 25274 |
| 2023-11-15 | -15005895 | 0 | -355275 | -2281073 | -17642242 | -0.01006837 | -4883891 | -764376 | -211018 | -3347548 | -138380 | -922441 | -10267655 | -6570709 | 5181 |
| 2023-11-16 | 15377382 | 0 | -456670 | 4381582 | 19302294 | 0.01413283 | 7046386 | -860929 | -85562 | 6145863 | -366707 | 1395081 | 13274132 | 7580538 | -27818 |
| 2023-11-17 | 13436897 | 0 | -304405 | 3056572 | 16189064 | 0.00763404 | 5088922 | 194473 | 267836 | 5248296 | 34595 | 703002 | 11537124 | 5986397 | -7121 |
| 2023-11-20 | 11457300 | 0 | -1235825 | 3468574 | 13690049 | 0.01005704 | 5554863 | 123580 | -206983 | 5116831 | -89947 | 842013 | 11340357 | 6520456 | -29757 |
| 2023-11-21 | 2572990 | 0 | 141950 | 326999 | 3041939 | -0.00130896 | 1300335 | 591922 | 120502 | 967416 | 172975 | 7944 | 3161093 | 1900200 | 24625 |
| 2023-11-22 | -4290429 | 0 | 1349528 | -903736 | -3844637 | -0.004418 | -1888346 | -1232214 | 163706 | -1737068 | -179894 | -516329 | -5390145 | -3636889 | -14239 |
| 2023-11-24 | -11240585 | 0 | 865473 | -1597545 | -11972656 | -0.00636057 | -4008312 | -1418794 | 129104 | -3339546 | -311355 | -1345434 | -10294337 | -6772540 | -35573 |
| 2023-11-27 | -16514223 | 0 | -128521 | -2892980 | -19535724 | -0.01289189 | -5917681 | -758100 | -86321 | -4006726 | -48433 | -1092234 | -11909496 | -7768015 | 7772 |
| 2023-11-28 | -2045140 | 0 | -562382 | -425069 | -3032591 | -0.00259396 | -791170 | -649848 | 50909 | -707562 | -249084 | -354480 | -2701234 | -1795497 | -23293 |
| 2023-11-29 | 1439709 | 0 | 132743 | 1122779 | 2695230 | 0.00158764 | 1407357 | 1189306 | -117617 | 1169109 | 256003 | 562997 | 4467155 | 3159660 | 16844 |
| 2023-11-30 | -4953535 | 0 | 284941 | -1008787 | -5677382 | -0.00315515 | -2166784 | 844680 | -172047 | -1649511 | 304436 | -269087 | -3108312 | -1591190 | 16844 |
| 2023-12-01 | 999027 | 0 | 1009489 | 1128369 | 3136885 | 0.00257451 | 1293437 | -940329 | 81795 | 431979 | -352869 | 270080 | 784093 | 623188 | -14239 |
| 2023-12-04 | -12334459 | 0 | 61736 | -2999749 | -15272472 | -0.00983354 | -3997629 | -703288 | -249743 | -3804500 | -41514 | -1240182 | -10036855 | -5941099 | -3237 |
| 2023-12-05 | -4448693 | 0 | 494239 | -1119038 | -5073493 | -0.00248661 | -1014732 | 2603571 | -58205 | 70594 | 567358 | -413063 | 1755523 | 1175776 | 33707 |
| 2023-12-06 | 5743518 | 0 | 186199 | 1560596 | 7490313 | 0.00822781 | 3644859 | 803541 | -19376 | 2356459 | -6919 | 354480 | 7133043 | 4802879 | 5829 |
| 2023-12-07 | -6625991 | 0 | 794010 | -931123 | -6763104 | -0.00330674 | -2457953 | 1169480 | -286641 | -1697868 | 345950 | -1113086 | -4040118 | -2401559 | 20734 |
| 2023-12-08 | -13475269 | 0 | 1176616 | -2413677 | -14712329 | -0.01037925 | -4522226 | 1121827 | 246310 | -2849121 | 428978 | -973081 | -6547313 | -4373480 | 21383 |
| 2023-12-11 | 6071616 | 0 | -35474 | 1357688 | 7393829 | 0.00581306 | 2666723 | 792826 | 247689 | 3347602 | 172975 | 18866 | 7246681 | 3478415 | 9068 |
| 2023-12-12 | -1659366 | 0 | 330234 | -340109 | -1669241 | -0.00107027 | -279301 | 914311 | 35027 | 5106 | 297517 | -16880 | 955780 | 618129 | 22679 |
| 2023-12-13 | 1831217 | 0 | -498482 | 719189 | 2051924 | 0.00223467 | 893805 | -1175949 | 19475 | 487888 | -207570 | 459731 | 477381 | 177588 | -36865 |
| 2023-12-14 | 10040544 | 0 | -1747692 | 1874992 | 10167844 | 0.00503971 | 3209285 | -615320 | -35071 | 2763534 | -131461 | 590799 | 5781766 | 3184764 | -15533 |
| 2023-12-15 | 104588 | 0 | -34705 | -123225 | -53341 | 0.00075976 | 259800 | 548764 | -210257 | -208258 | 207570 | -162842 | 434777 | 645721 | 16196 |
| 2023-12-18 | -24964650 | 0 | 1171933 | -4986377 | -28779094 | -0.0186608 | -9885333 | -1306206 | 77505 | -8758971 | -394383 | -1510262 | -21777651 | -12701801 | -3885 |
| 2023-12-19 | 13320101 | 0 | -991829 | 2706156 | 15034427 | 0.00987142 | 3862438 | 384505 | -291152 | 3813835 | 179894 | 328663 | 8278183 | 4575607 | 11660 |
| 2023-12-20 | 4183943 | 0 | -1870347 | 1002857 | 3316453 | 0.00297231 | 2066991 | -1682240 | -142696 | 1287967 | -560439 | 1141881 | 2111464 | 1526632 | -35573 |
| 2023-12-21 | 1133357 | 0 | 5157 | 260143 | 1398656 | 0.0027802 | 992178 | -1182485 | -84573 | 471672 | -325193 | 333628 | 205227 | 143321 | -29111 |
| 2023-12-22 | 5150536 | 0 | 50053 | 1220340 | 6420929 | 0.00635235 | 2601134 | 1796117 | -195683 | 2339549 | 345950 | 243270 | 7130337 | 4640521 | -1942 |
| 2023-12-26 | -166315 | 0 | -531148 | -520795 | -1218258 | -0.00231601 | -971624 | -687301 | -194821 | -993328 | -20757 | 95322 | -2772508 | -1563603 | -10357 |
| 2023-12-27 | 2435640 | 0 | -1655862 | 749811 | 1529589 | 0.00086483 | -9830 | 240079 | -15213 | 363086 | -41514 | 2578665 | 3115273 | 2808914 | -5179 |

… (691 more rows and more columns in the original file)

## SOW7\_Schedule\_C\_Acceptance.pdf

[Open the file](inputs/SOW7_Schedule_C_Acceptance.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SOW No. 7, Schedule C     Halewood / Blandwood     Confidential
Page 1
Schedule C: Acceptance
to Statement of Work No. 7 (DerivRisk), dated 27 February 2026, under the Fund Administration
Agreement between Halewood Fund Services, Inc. (“Halewood”) and Blandwood Capital Advisors, LLC
(“Client”)
1. Acceptance test
1.1 Halewood’s Analytics Assurance group, which is independent of the development team, will carry out
the acceptance test of each release candidate and report its findings to the Client.
1.2 Acceptance is measured against the Requirements. The Requirements are the User Requirements
Specification as changed by change requests approved by both parties.
2. Findings
2.1 Each Requirement is recorded as Pass, Fail or Not demonstrated.
2.2 A Pass must rest on evidence produced on the release submitted for acceptance. Evidence from an earlier
release does not count.
2.3 A Requirement that the test data and run did not exercise is recorded as Not demonstrated. A module
cannot be accepted until each such Requirement has been tested or the Client has waived it in writing.
3. Defects
3.1 A Defect is a failure of the software to meet a Requirement. Defects are graded:
(a) Severity 1: the software gives, or in ordinary use could give, a wrong limit status or fails to raise a
required alert or flag, or a VaR or exposure figure is materially understated.
(b) Severity 2: a Requirement is not met, but the error cannot by itself hide a breach or suppress an
alert or flag, and a manual step can make up for it until it is corrected.
(c) Severity 3: cosmetic, or of no effect on figures, statuses or alerts.
3.2 Defects are corrected at Halewood’s cost.
4. Outcome by module
4.1 The outcome is decided separately for Modules A to E:
(a) Accepted: no open Severity 1 or 2 Defect.
(b) Accepted with conditions: no open Severity 1 Defect, and a written manual step for each Severity 2
Defect.
(c) Not accepted: any other case.
4.2 The Client may put an accepted module into production separately, but is not obliged to.
5. Changes to the Requirements
5.1 If either party considers that a Requirement does not serve the purpose stated in the Specification, the
matter is raised as a change request. It is not a Defect.
5.2 A change request raised from an acceptance test is to be decided within 5 Business Days of the test
report. The cost is borne by the party that proposed the original wording, unless otherwise agreed. The
Client is not obliged to put a module into production while such a change request is open.

--- page 2 of 2 ---
SOW No. 7, Schedule C     Halewood / Blandwood     Confidential
Page 2
6. Correction, retest and parallel running
6.1 Halewood will deliver a corrected release within 15 Business Days. The period runs from the test report,
or, where change requests are raised from the test, from the end of the decision period in 5.2, so that one
release contains all corrections.
6.2 Analytics Assurance will complete a full retest within 8 Business Days after delivery.
6.3 The Client’s existing system stays in service until DerivRisk has completed 20 consecutive Business
Days of parallel running after acceptance. Parallel running starts on the Business Day after the retest is
complete.
6.4 Business Day has the meaning given in the Specification. In counting a period, the day of the event that
starts it is not counted.
7. Signature
For Halewood Fund Services, Inc.
For Blandwood Capital Advisors, LLC
Angela Hudson, Managing Director, Client Service
Signed 27 February 2026
Silvia Munoz, Chief Compliance Officer
Signed 27 February 2026
```

## positions\_2026-09-30.csv

[Open the file](inputs/positions_2026-09-30.csv) · CSV table, 40 KB

| as\_of\_date | fund\_id | position\_id | asset\_class | description | ccy | quantity | price | contract\_size | fx\_to\_usd | market\_value\_usd | eq\_factor | beta | rate\_factor | mod\_duration | convexity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-30 | BCBF | BCBF-0001 | FI | US Treasury Note 3.750% 2029-08-15 | USD | 88000000.0 | 95.233 | 0.01 | 1.0 | 83805040.0 |   |   | UST2 | 2.71 | 10.1 |
| 2026-09-30 | BCBF | BCBF-0002 | FI | US Treasury Note 3.875% 2031-08-31 | USD | 97000000.0 | 98.577 | 0.01 | 1.0 | 95619690.0 |   |   | UST5 | 4.31 | 22.2 |
| 2026-09-30 | BCBF | BCBF-0003 | FI | US Treasury Note 4.250% 2036-08-15 | USD | 104000000.0 | 97.812 | 0.01 | 1.0 | 101724480.0 |   |   | UST10 | 7.88 | 75.0 |
| 2026-09-30 | BCBF | BCBF-0004 | FI | US Treasury Bond 4.750% 2056-08-15 | USD | 52000000.0 | 102.853 | 0.01 | 1.0 | 53483560.0 |   |   | UST30 | 16.05 | 290.5 |
| 2026-09-30 | BCBF | BCBF-0005 | FI | Carolinas Housing Agency 4.375% 2033-07-01 | USD | 22000000.0 | 94.185 | 0.01 | 1.0 | 20720700.0 |   |   | UST5 | 5.2 | 35.4 |
| 2026-09-30 | BCBF | BCBF-0006 | FI | Harrowgate Insurance 3.875% 2041-10-15 | USD | 16250000.0 | 103.376 | 0.01 | 1.0 | 16798600.0 |   |   | UST30 | 11.79 | 156.8 |
| 2026-09-30 | BCBF | BCBF-0007 | FI | Quillan Energy 5.375% 2031-07-15 | USD | 10250000.0 | 101.752 | 0.01 | 1.0 | 10429580.0 |   |   | UST5 | 3.72 | 17.3 |
| 2026-09-30 | BCBF | BCBF-0008 | FI | Eastgrove Foods 3.500% 2035-12-15 | USD | 17750000.0 | 97.75 | 0.01 | 1.0 | 17350625.0 |   |   | UST10 | 7.19 | 60.7 |
| 2026-09-30 | BCBF | BCBF-0009 | FI | Oakhurst Retail 3.625% 2035-10-15 | USD | 16000000.0 | 94.126 | 0.01 | 1.0 | 15060160.0 |   |   | UST10 | 6.77 | 54.3 |
| 2026-09-30 | BCBF | BCBF-0010 | FI | Corvane Industries 3.250% 2032-11-15 | USD | 20250000.0 | 96.324 | 0.01 | 1.0 | 19505610.0 |   |   | UST5 | 4.27 | 25.0 |
| 2026-09-30 | BCBF | BCBF-0011 | FI | Glenrock Software 3.375% 2032-05-15 | USD | 9750000.0 | 97.458 | 0.01 | 1.0 | 9502155.0 |   |   | UST5 | 4.25 | 21.3 |
| 2026-09-30 | BCBF | BCBF-0012 | FI | Galvane Utilities 4.875% 2032-08-15 | USD | 10500000.0 | 99.831 | 0.01 | 1.0 | 10482255.0 |   |   | UST5 | 4.9 | 30.9 |
| 2026-09-30 | BCBF | BCBF-0013 | FI | Jessamine Retail 5.875% 2034-07-15 | USD | 13750000.0 | 98.487 | 0.01 | 1.0 | 13541962.5 |   |   | UST10 | 5.86 | 43.1 |
| 2026-09-30 | BCBF | BCBF-0014 | FI | Glenrock Foods 5.500% 2035-07-15 | USD | 10500000.0 | 98.087 | 0.01 | 1.0 | 10299135.0 |   |   | UST10 | 7.3 | 63.0 |
| 2026-09-30 | BCBF | BCBF-0015 | FI | Lowmoor Logistics 4.750% 2030-01-15 | USD | 18000000.0 | 101.421 | 0.01 | 1.0 | 18255780.0 |   |   | UST2 | 2.46 | 8.4 |
| 2026-09-30 | BCBF | BCBF-0016 | FI | Penrick Materials 4.625% 2040-06-15 | USD | 14250000.0 | 95.244 | 0.01 | 1.0 | 13572270.0 |   |   | UST30 | 11.01 | 138.0 |
| 2026-09-30 | BCBF | BCBF-0017 | FI | Jessamine Software 5.125% 2029-05-15 | USD | 15000000.0 | 102.752 | 0.01 | 1.0 | 15412800.0 |   |   | UST2 | 2.06 | 10.3 |
| 2026-09-30 | BCBF | BCBF-0018 | FI | Lowmoor Brands 5.750% 2039-10-15 | USD | 11000000.0 | 95.235 | 0.01 | 1.0 | 10475850.0 |   |   | UST30 | 10.5 | 126.8 |
| 2026-09-30 | BCBF | BCBF-0019 | FI | Brantwood Industries 4.875% 2037-10-15 | USD | 16750000.0 | 101.211 | 0.01 | 1.0 | 16952842.5 |   |   | UST10 | 9.01 | 95.0 |
| 2026-09-30 | BCBF | BCBF-0020 | FI | Galvane Semiconductor 5.250% 2036-04-15 | USD | 17500000.0 | 94.425 | 0.01 | 1.0 | 16524375.0 |   |   | UST10 | 8.17 | 79.3 |
| 2026-09-30 | BCBF | BCBF-0021 | FI | Dellmar Materials 3.625% 2033-09-15 | USD | 17500000.0 | 96.587 | 0.01 | 1.0 | 16902725.0 |   |   | UST5 | 4.96 | 30.0 |
| 2026-09-30 | BCBF | BCBF-0022 | FI | Foxhall Insurance 4.250% 2029-06-15 | USD | 17250000.0 | 103.434 | 0.01 | 1.0 | 17842365.0 |   |   | UST2 | 1.82 | 6.3 |
| 2026-09-30 | BCBF | BCBF-0023 | FI | Ilverton Utilities 6.000% 2036-08-15 | USD | 10250000.0 | 98.378 | 0.01 | 1.0 | 10083745.0 |   |   | UST10 | 8.16 | 78.2 |
| 2026-09-30 | BCBF | BCBF-0024 | FI | Foxhall Financial 5.125% 2034-04-15 | USD | 11000000.0 | 99.733 | 0.01 | 1.0 | 10970630.0 |   |   | UST10 | 5.9 | 44.5 |
| 2026-09-30 | BCBF | BCBF-0025 | FI | Foxhall Chemicals 4.750% 2031-05-15 | USD | 18000000.0 | 99.553 | 0.01 | 1.0 | 17919540.0 |   |   | UST5 | 3.31 | 16.6 |
| 2026-09-30 | BCBF | BCBF-0026 | FI | Redfern Biosciences 3.500% 2034-05-15 | USD | 14000000.0 | 97.576 | 0.01 | 1.0 | 13660640.0 |   |   | UST10 | 6.16 | 47.9 |
| 2026-09-30 | BCBF | BCBF-0027 | FI | Eastgrove Health 5.125% 2032-11-15 | USD | 20250000.0 | 94.959 | 0.01 | 1.0 | 19229197.5 |   |   | UST5 | 4.55 | 28.5 |
| 2026-09-30 | BCBF | BCBF-0028 | FI | Corvane Motors 4.250% 2032-10-15 | USD | 11750000.0 | 101.24 | 0.01 | 1.0 | 11895700.0 |   |   | UST5 | 4.76 | 27.7 |
| 2026-09-30 | BCBF | BCBF-0029 | FI | Stannard Semiconductor 4.000% 2034-06-15 | USD | 10500000.0 | 103.989 | 0.01 | 1.0 | 10918845.0 |   |   | UST10 | 6.05 | 44.0 |
| 2026-09-30 | BCBF | BCBF-0030 | FI | Brantwood Health 5.375% 2030-02-15 | USD | 11750000.0 | 99.064 | 0.01 | 1.0 | 11640020.0 |   |   | UST2 | 2.49 | 8.5 |
| 2026-09-30 | BCBF | BCBF-0031 | FI | Ivorden Foods 5.000% 2034-04-15 | USD | 15500000.0 | 97.233 | 0.01 | 1.0 | 15071115.0 |   |   | UST10 | 6.13 | 44.9 |
| 2026-09-30 | BCBF | BCBF-0032 | FI | Galvane Biosciences 4.750% 2030-07-15 | USD | 10500000.0 | 103.872 | 0.01 | 1.0 | 10906560.0 |   |   | UST5 | 2.59 | 11.2 |
| 2026-09-30 | BCBF | BCBF-0033 | FI | Bexholm Brands 3.875% 2034-05-15 | USD | 13750000.0 | 103.182 | 0.01 | 1.0 | 14187525.0 |   |   | UST10 | 6.35 | 48.1 |
| 2026-09-30 | BCBF | BCBF-0034 | FI | Hadleigh Semiconductor 3.625% 2037-04-15 | USD | 14000000.0 | 103.39 | 0.01 | 1.0 | 14474600.0 |   |   | UST10 | 8.39 | 82.2 |
| 2026-09-30 | BCBF | BCBF-0035 | FI | Glenrock Materials 4.000% 2034-10-15 | USD | 19000000.0 | 96.562 | 0.01 | 1.0 | 18346780.0 |   |   | UST10 | 6.41 | 49.4 |
| 2026-09-30 | BCBF | BCBF-0036 | FI | Larkmere Insurance 5.125% 2038-10-15 | USD | 10500000.0 | 95.026 | 0.01 | 1.0 | 9977730.0 |   |   | UST10 | 9.69 | 111.2 |
| 2026-09-30 | BCBF | BCBF-0037 | FI | Eastgrove Insurance 4.000% 2030-03-15 | USD | 19250000.0 | 100.768 | 0.01 | 1.0 | 19397840.0 |   |   | UST5 | 3.19 | 16.4 |
| 2026-09-30 | BCBF | BCBF-0038 | FI | Penrick Utilities 5.125% 2035-05-15 | USD | 18250000.0 | 99.555 | 0.01 | 1.0 | 18168787.5 |   |   | UST10 | 6.81 | 54.0 |
| 2026-09-30 | BCBF | BCBF-0039 | FI | Hadleigh Biosciences 4.000% 2029-10-15 | USD | 18250000.0 | 102.769 | 0.01 | 1.0 | 18755342.5 |   |   | UST2 | 2.05 | 6.4 |
| 2026-09-30 | BCBF | BCBF-0040 | FI | Harrowgate Foods 5.000% 2034-07-15 | USD | 14750000.0 | 101.283 | 0.01 | 1.0 | 14939242.5 |   |   | UST10 | 6.17 | 43.6 |
| 2026-09-30 | BCBF | BCBF-0041 | FI | Redfern Networks 5.500% 2041-05-15 | USD | 15500000.0 | 98.609 | 0.01 | 1.0 | 15284395.0 |   |   | UST30 | 11.61 | 156.5 |
| 2026-09-30 | BCBF | BCBF-0042 | FI | Dornfels AG 3.125% 2032-05-20 | EUR | 12500000.0 | 99.242 | 0.01 | 1.1642 | 14442192.05 |   |   | BUND10 | 5.06 | 31.3 |
| 2026-09-30 | BCBF | BCBF-0043 | FI | Grolland NV 3.500% 2034-02-11 | EUR | 14000000.0 | 100.892 | 0.01 | 1.1642 | 16444185.3 |   |   | BUND10 | 6.31 | 49.5 |
| 2026-09-30 | BCBF | BCBF-0044 | FI | Aldergate plc 5.250% 2033-11-04 | GBP | 14250000.0 | 94.142 | 0.01 | 1.3318 | 17866409.97 |   |   | GILT10 | 5.77 | 41.2 |
| 2026-09-30 | BCBF | BCBF-0045 | MM | Halewood Government Cash Sweep | USD | 26905000.0 | 1.0 | 1 | 1.0 | 26905000.0 |   |   |   |   |   |
| 2026-09-30 | BCBF | BCBF-0046 | FXF | Sell EUR / buy USD fwd 16-Dec-2026 | EUR | -27400000.0 |   |   | 1.1642 | 0.0 |   |   |   |   |   |
| 2026-09-30 | BCBF | BCBF-0047 | FXF | Sell GBP / buy USD fwd 16-Dec-2026 | GBP | -14000000.0 |   |   | 1.3318 | 0.0 |   |   |   |   |   |
| 2026-09-30 | BCBF | BCBF-0048 | IRFUT | US Treasury 5-Yr fut Dec-26 | USD | 540.0 | 108.8125 | 100000 | 1.0 | 0.0 |   |   | UST5 | 4.05 |   |
| 2026-09-30 | BCBF | BCBF-0049 | IRFUT | US Treasury 2-Yr fut Dec-26 | USD | 210.0 | 103.71875 | 200000 | 1.0 | 0.0 |   |   | UST2 | 1.79 |   |
| 2026-09-30 | BCBF | BCBF-0050 | IRFUT | US Treasury Bond fut Dec-26 (short) | USD | -130.0 | 117.40625 | 100000 | 1.0 | 0.0 |   |   | UST30 | 11.38 |   |
| 2026-09-30 | BCBF | BCBF-0051 | IRS | Pay fixed 3.86% / receive SOFR, 7y | USD | -48000000.0 |   |   | 1.0 | 0.0 |   |   | USD\_SWAP10 | 6.02 |   |
| 2026-09-30 | BCBF | BCBF-0052 | IRS | Receive fixed 3.91% / pay SOFR, 5y | USD | 25000000.0 |   |   | 1.0 | 0.0 |   |   | USD\_SWAP10 | 4.22 |   |
| 2026-09-30 | BCBF | BCBF-0053 | IRS | Pay fixed 3.91% / receive SOFR, 5y (close-out of above) | USD | -25000000.0 |   |   | 1.0 | 0.0 |   |   | USD\_SWAP10 | 4.22 |   |
| 2026-09-30 | BCBF | BCBF-0054 | IRS | Receive fixed 3.74% / pay SOFR, 10y | USD | 15000000.0 |   |   | 1.0 | 0.0 |   |   | USD\_SWAP10 | 7.96 |   |
| 2026-09-30 | BCBF | BCBF-0055 | IRS | Pay fixed 3.74% / receive SOFR, 10y | USD | -15000000.0 |   |   | 1.0 | 0.0 |   |   | USD\_SWAP10 | 7.96 |   |
| 2026-09-30 | BCBF | BCBF-0056 | CDX | Credit index IG 5y, buy protection | USD | -23000000.0 |   |   | 1.0 | 0.0 |   |   |   |   |   |
| 2026-09-30 | BCIF | BCIF-0001 | FI | Larkmere Foods 9.750% 2030-01-15 | USD | 13250000.0 | 94.719 | 0.01 | 1.0 | 12550267.5 |   |   | UST5 | 3.16 | 16.0 |
| 2026-09-30 | BCIF | BCIF-0002 | FI | Lowmoor Industries 7.750% 2031-09-15 | USD | 5500000.0 | 100.555 | 0.01 | 1.0 | 5530525.0 |   |   | UST5 | 3.68 | 20.9 |
| 2026-09-30 | BCIF | BCIF-0003 | FI | Quillan Health 9.375% 2033-12-15 | USD | 12250000.0 | 95.302 | 0.01 | 1.0 | 11674495.0 |   |   | UST5 | 5.04 | 29.8 |

… (241 more rows and more columns in the original file)

## risk\_factor\_levels.csv

[Open the file](inputs/risk_factor_levels.csv) · CSV table, 163 KB

| date | EQ\_US\_LC | EQ\_US\_SC | EQ\_EUROPE | EQ\_JAPAN | EQ\_UK | EQ\_EM | EURUSD | GBPUSD | USDJPY | AUDUSD | USDCAD | EQ\_ACWI | UST2 | UST5 | UST10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-07-03 | 4297.73 | 1918.97 | 4340.94 | 31638.62 | 7604.55 | 1003.59 | 1.0964 | 1.2668 | 144.23 | 0.6574 | 1.3816 | 642.82 | 3.829 | 3.968 | 4.361 |
| 2023-07-05 | 4306.32 | 1919.68 | 4314.84 | 32015.65 | 7625.57 | 1000.26 | 1.0827 | 1.2513 | 145.7 | 0.6483 | 1.392 | 641.68 | 3.756 | 3.889 | 4.306 |
| 2023-07-06 | 4304.56 | 1919.32 | 4265.87 | 32126.05 | 7608.14 | 997.63 | 1.0799 | 1.2449 | 146.92 | 0.6455 | 1.3948 | 639.25 | 3.937 | 4.072 | 4.508 |
| 2023-07-07 | 4258.23 | 1912.25 | 4236.49 | 32347.16 | 7582.99 | 994.89 | 1.0753 | 1.2405 | 146.82 | 0.645 | 1.394 | 633.05 | 3.949 | 4.047 | 4.511 |
| 2023-07-10 | 4229.02 | 1929.28 | 4256.18 | 32850.38 | 7525.42 | 1001.03 | 1.0784 | 1.2407 | 146.36 | 0.6434 | 1.3945 | 629.64 | 3.928 | 4.032 | 4.496 |
| 2023-07-11 | 4238.85 | 1921.08 | 4263.54 | 32693.98 | 7538.06 | 1006.03 | 1.0781 | 1.2438 | 145.34 | 0.6428 | 1.3981 | 631.46 | 3.913 | 4.004 | 4.461 |
| 2023-07-12 | 4225.11 | 1913.47 | 4266.97 | 32975.07 | 7515.78 | 1008.04 | 1.0782 | 1.2435 | 144.95 | 0.646 | 1.3964 | 630.73 | 3.907 | 4.011 | 4.474 |
| 2023-07-13 | 4227.78 | 1905.51 | 4289.11 | 32973.82 | 7428.11 | 1008.11 | 1.0794 | 1.2409 | 145.22 | 0.6471 | 1.3959 | 631.24 | 3.974 | 4.084 | 4.534 |
| 2023-07-14 | 4224.21 | 1888.35 | 4318.76 | 32353.79 | 7352.47 | 1015.92 | 1.0801 | 1.2448 | 144.71 | 0.6496 | 1.3887 | 632.19 | 3.969 | 4.099 | 4.553 |
| 2023-07-17 | 4207.83 | 1880.32 | 4354.13 | 32373.19 | 7372.62 | 1008.33 | 1.0757 | 1.2427 | 144.49 | 0.6482 | 1.3978 | 629.37 | 3.912 | 4.073 | 4.516 |
| 2023-07-18 | 4190.73 | 1875.91 | 4336.96 | 32028.13 | 7333.73 | 1009.6 | 1.0791 | 1.2419 | 144.52 | 0.6433 | 1.4016 | 626.84 | 3.959 | 4.095 | 4.543 |
| 2023-07-19 | 4234.57 | 1908.88 | 4346.31 | 32178.66 | 7294.81 | 1018.0 | 1.083 | 1.2428 | 144.92 | 0.6443 | 1.4045 | 632.35 | 3.943 | 4.078 | 4.521 |
| 2023-07-20 | 4282.12 | 1920.53 | 4404.76 | 30845.26 | 7338.63 | 1032.27 | 1.0894 | 1.249 | 144.65 | 0.6497 | 1.4008 | 638.54 | 3.87 | 3.978 | 4.419 |
| 2023-07-21 | 4373.26 | 1956.1 | 4492.9 | 31119.04 | 7340.08 | 1045.5 | 1.0894 | 1.2471 | 146.35 | 0.6506 | 1.3989 | 649.32 | 3.866 | 3.939 | 4.41 |
| 2023-07-24 | 4426.53 | 1991.68 | 4649.0 | 31223.52 | 7469.4 | 1054.81 | 1.0914 | 1.252 | 145.71 | 0.6529 | 1.3996 | 658.32 | 3.904 | 3.965 | 4.443 |
| 2023-07-25 | 4365.47 | 1977.33 | 4565.27 | 30999.15 | 7433.91 | 1039.72 | 1.0904 | 1.2578 | 144.67 | 0.6508 | 1.412 | 649.15 | 3.903 | 3.982 | 4.44 |
| 2023-07-26 | 4355.89 | 1967.55 | 4560.23 | 31160.24 | 7420.86 | 1041.1 | 1.0881 | 1.2566 | 145.03 | 0.6483 | 1.4103 | 647.64 | 3.901 | 3.975 | 4.442 |
| 2023-07-27 | 4311.49 | 1962.04 | 4557.18 | 30877.99 | 7397.6 | 1046.4 | 1.0934 | 1.2626 | 143.51 | 0.6473 | 1.4104 | 645.18 | 3.894 | 3.991 | 4.453 |
| 2023-07-28 | 4315.17 | 1970.11 | 4571.57 | 31088.0 | 7364.21 | 1039.08 | 1.0923 | 1.2531 | 143.43 | 0.6495 | 1.4158 | 645.39 | 3.916 | 4.024 | 4.478 |
| 2023-07-31 | 4330.58 | 1982.38 | 4589.57 | 31286.95 | 7387.47 | 1049.96 | 1.0901 | 1.2537 | 142.6 | 0.6515 | 1.4161 | 647.19 | 4.027 | 4.053 | 4.516 |
| 2023-08-01 | 4338.65 | 1954.3 | 4554.82 | 31241.88 | 7382.27 | 1050.74 | 1.0898 | 1.2567 | 141.76 | 0.6582 | 1.4199 | 646.58 | 4.022 | 4.025 | 4.489 |
| 2023-08-02 | 4316.17 | 1949.87 | 4574.51 | 31387.19 | 7277.52 | 1047.5 | 1.0904 | 1.2522 | 141.64 | 0.6575 | 1.4251 | 644.07 | 3.932 | 3.91 | 4.416 |
| 2023-08-03 | 4360.51 | 1968.19 | 4606.45 | 31690.63 | 7346.41 | 1052.77 | 1.1 | 1.2572 | 140.93 | 0.6613 | 1.4253 | 651.87 | 3.851 | 3.839 | 4.342 |
| 2023-08-04 | 4399.39 | 1977.83 | 4678.74 | 31691.36 | 7377.46 | 1051.09 | 1.1022 | 1.2577 | 140.97 | 0.6619 | 1.4237 | 658.09 | 3.872 | 3.838 | 4.324 |
| 2023-08-07 | 4380.73 | 1960.06 | 4630.78 | 31031.34 | 7357.89 | 1057.93 | 1.1047 | 1.2664 | 141.04 | 0.6623 | 1.4211 | 654.27 | 3.899 | 3.874 | 4.357 |
| 2023-08-08 | 4400.4 | 1959.06 | 4646.64 | 30597.0 | 7239.12 | 1056.98 | 1.1064 | 1.2718 | 140.07 | 0.6631 | 1.4175 | 658.33 | 3.917 | 3.883 | 4.351 |
| 2023-08-09 | 4340.53 | 1933.75 | 4574.49 | 30927.27 | 7219.03 | 1054.26 | 1.1047 | 1.2722 | 140.56 | 0.6594 | 1.4179 | 650.16 | 3.924 | 3.903 | 4.35 |
| 2023-08-10 | 4321.84 | 1907.39 | 4572.31 | 31045.41 | 7189.67 | 1053.89 | 1.1037 | 1.2742 | 140.34 | 0.6626 | 1.414 | 648.45 | 3.926 | 3.947 | 4.365 |
| 2023-08-11 | 4357.98 | 1938.27 | 4608.76 | 31326.3 | 7241.85 | 1047.86 | 1.1048 | 1.2795 | 140.12 | 0.6659 | 1.4134 | 652.01 | 3.935 | 3.943 | 4.31 |
| 2023-08-14 | 4358.62 | 1951.07 | 4603.37 | 31079.96 | 7264.81 | 1042.94 | 1.1079 | 1.2822 | 139.81 | 0.6704 | 1.4099 | 651.88 | 3.927 | 3.918 | 4.317 |
| 2023-08-15 | 4464.03 | 1994.0 | 4645.69 | 31619.08 | 7343.6 | 1063.17 | 1.1236 | 1.2944 | 139.6 | 0.6791 | 1.4016 | 666.9 | 3.963 | 3.938 | 4.337 |
| 2023-08-16 | 4532.01 | 2026.91 | 4723.96 | 31991.48 | 7483.04 | 1074.31 | 1.1251 | 1.2924 | 141.27 | 0.6792 | 1.4061 | 675.76 | 4.004 | 4.017 | 4.415 |
| 2023-08-17 | 4572.76 | 2062.12 | 4777.56 | 31793.4 | 7518.57 | 1080.12 | 1.1288 | 1.306 | 140.61 | 0.6833 | 1.4036 | 680.53 | 3.986 | 3.98 | 4.367 |
| 2023-08-18 | 4658.87 | 2116.38 | 4881.6 | 32512.58 | 7599.95 | 1125.87 | 1.128 | 1.3108 | 141.47 | 0.6833 | 1.3956 | 695.34 | 4.003 | 4.011 | 4.378 |
| 2023-08-21 | 4670.59 | 2129.41 | 4892.32 | 32907.7 | 7592.97 | 1123.87 | 1.123 | 1.3025 | 141.75 | 0.6817 | 1.406 | 695.71 | 3.965 | 3.983 | 4.36 |
| 2023-08-22 | 4656.43 | 2132.55 | 4836.4 | 32665.59 | 7583.26 | 1128.93 | 1.1321 | 1.3068 | 140.53 | 0.6843 | 1.4022 | 696.41 | 3.932 | 3.957 | 4.355 |
| 2023-08-23 | 4701.1 | 2147.3 | 4900.63 | 32856.88 | 7648.01 | 1125.5 | 1.1293 | 1.304 | 140.37 | 0.6815 | 1.4063 | 702.4 | 3.907 | 3.948 | 4.341 |
| 2023-08-24 | 4681.75 | 2151.66 | 4950.77 | 32860.06 | 7541.99 | 1126.51 | 1.1321 | 1.3042 | 139.3 | 0.682 | 1.4057 | 702.26 | 3.8 | 3.796 | 4.203 |
| 2023-08-25 | 4706.97 | 2156.19 | 4928.22 | 33454.68 | 7602.98 | 1135.3 | 1.1359 | 1.3085 | 139.85 | 0.6801 | 1.4007 | 706.21 | 3.79 | 3.807 | 4.222 |
| 2023-08-28 | 4669.42 | 2144.68 | 4844.48 | 33688.97 | 7558.43 | 1112.03 | 1.1305 | 1.3016 | 141.19 | 0.6704 | 1.4125 | 698.36 | 3.845 | 3.879 | 4.291 |
| 2023-08-29 | 4684.75 | 2132.19 | 4842.26 | 34187.13 | 7613.89 | 1109.84 | 1.1205 | 1.288 | 142.36 | 0.6666 | 1.4237 | 698.61 | 3.82 | 3.838 | 4.262 |
| 2023-08-30 | 4689.21 | 2153.01 | 4871.92 | 34053.19 | 7625.61 | 1113.14 | 1.1236 | 1.2863 | 142.64 | 0.6647 | 1.4147 | 699.98 | 3.829 | 3.883 | 4.314 |
| 2023-08-31 | 4701.73 | 2172.14 | 4883.18 | 34219.52 | 7553.75 | 1112.9 | 1.1198 | 1.285 | 142.51 | 0.6661 | 1.4165 | 700.51 | 3.815 | 3.84 | 4.296 |
| 2023-09-01 | 4676.57 | 2182.58 | 4904.77 | 34059.16 | 7558.53 | 1112.56 | 1.1154 | 1.2823 | 143.76 | 0.667 | 1.415 | 702.85 | 3.87 | 3.919 | 4.379 |
| 2023-09-05 | 4635.06 | 2154.83 | 4876.88 | 34224.4 | 7481.96 | 1108.94 | 1.1167 | 1.2873 | 143.74 | 0.6691 | 1.4178 | 698.49 | 3.911 | 3.966 | 4.403 |
| 2023-09-06 | 4635.94 | 2145.12 | 4857.46 | 33874.62 | 7461.83 | 1120.18 | 1.1248 | 1.2939 | 142.81 | 0.6768 | 1.4173 | 699.88 | 3.844 | 3.899 | 4.346 |
| 2023-09-07 | 4652.36 | 2169.26 | 4881.03 | 34139.86 | 7427.29 | 1123.46 | 1.1281 | 1.2896 | 143.14 | 0.6755 | 1.417 | 704.1 | 3.814 | 3.861 | 4.308 |
| 2023-09-08 | 4537.18 | 2128.45 | 4785.41 | 34053.27 | 7347.84 | 1109.97 | 1.1254 | 1.285 | 142.04 | 0.6717 | 1.419 | 689.33 | 3.799 | 3.84 | 4.282 |
| 2023-09-11 | 4420.74 | 2050.07 | 4728.22 | 33863.73 | 7241.25 | 1082.29 | 1.1215 | 1.2857 | 140.77 | 0.6647 | 1.4237 | 673.46 | 3.729 | 3.734 | 4.21 |
| 2023-09-12 | 4460.44 | 2080.68 | 4751.3 | 33476.4 | 7270.64 | 1092.4 | 1.1195 | 1.2906 | 141.93 | 0.6695 | 1.4228 | 678.03 | 3.901 | 3.931 | 4.401 |
| 2023-09-13 | 4464.71 | 2094.9 | 4753.68 | 33255.07 | 7296.68 | 1079.63 | 1.1259 | 1.2924 | 141.06 | 0.6711 | 1.4183 | 677.72 | 3.905 | 3.91 | 4.405 |
| 2023-09-14 | 4418.19 | 2041.66 | 4719.97 | 33017.38 | 7233.91 | 1061.82 | 1.1249 | 1.2915 | 140.68 | 0.6675 | 1.4231 | 671.41 | 3.966 | 3.99 | 4.495 |
| 2023-09-15 | 4389.41 | 2040.18 | 4619.61 | 33191.8 | 7204.56 | 1070.01 | 1.1264 | 1.2926 | 139.99 | 0.671 | 1.4172 | 667.09 | 3.929 | 3.969 | 4.439 |
| 2023-09-18 | 4361.08 | 2027.42 | 4581.13 | 32823.65 | 7143.62 | 1057.6 | 1.1219 | 1.2866 | 139.82 | 0.664 | 1.4159 | 662.49 | 3.827 | 3.875 | 4.344 |
| 2023-09-19 | 4423.42 | 2077.83 | 4638.33 | 33217.26 | 7197.35 | 1068.94 | 1.1203 | 1.2873 | 140.91 | 0.6624 | 1.413 | 670.94 | 3.843 | 3.869 | 4.333 |
| 2023-09-20 | 4412.51 | 2053.94 | 4634.9 | 33298.19 | 7180.74 | 1050.3 | 1.1192 | 1.2789 | 140.83 | 0.6596 | 1.4154 | 668.56 | 3.822 | 3.876 | 4.301 |
| 2023-09-21 | 4478.52 | 2078.24 | 4675.18 | 33202.2 | 7222.83 | 1056.63 | 1.1204 | 1.2781 | 141.29 | 0.6616 | 1.4127 | 675.29 | 3.841 | 3.87 | 4.329 |
| 2023-09-22 | 4500.71 | 2109.57 | 4699.68 | 32881.69 | 7277.05 | 1064.12 | 1.1198 | 1.277 | 140.55 | 0.6658 | 1.4091 | 678.35 | 3.786 | 3.8 | 4.259 |
| 2023-09-25 | 4472.76 | 2103.8 | 4646.59 | 32573.97 | 7231.22 | 1058.59 | 1.1196 | 1.281 | 139.77 | 0.6664 | 1.4001 | 673.75 | 3.788 | 3.817 | 4.259 |

… (756 more rows and more columns in the original file)
