# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SCHF\_Q3\_2026\_Calculations.xlsx

[Open the file](output/SCHF_Q3_2026_Calculations.xlsx) · Excel workbook, 82 KB

**Sheet: Read me**

| Skeleton Creek Hospice Foundation: calculations behind the Q3 2026 investment report |   |
|---|---|
| Purpose | Lets a reviewer trace any figure in the Word report back to the custodian files. |
| How to trace a number | Go to Trace. Figures are listed in report order. Column C is live; click column D to jump to the calculation. Formulas there point to the source tabs. |
| Source tabs (grey) | Straight copies. Every value sits in the same cell as in the original file, so a reference such as Pos 0082 Sep30!F12 can be checked in Sven's file at F12. |
| Pos 0082 / 0090, Notes | SCHF\_holdings\_0630\_and\_0930\_2026.xlsx (tabs 0082 6-30-26, 0082 9-30-26, 0090 6-30-26, 0090 9-30-26, Notes) |
| Month-end, Index, History | SCHF\_performance\_data.xlsx (tabs Month-end values, Index returns 2026, Endowment history) |
| Txns Q3 | SCHF\_transactions\_Q3\_2026.csv, same row order, header in row 1 |
| Inputs | Policy limits, the amended budget and the first-half figures from the Q2 report, each with its source. |
| Colors | Blue on cream = typed input. Green = pulled from another tab. Black = calculated on the tab. |
| Methods | As in the Q2 report: Modified Dietz by month, flows weighted by the share of the month remaining after the day they occur, monthly returns linked, net of fees. Values exclude accrued interest. |
| Judgments | 1. Third-quarter returns are rounded to 0.01% before being added to the history, because every other quarter there is stored that way. Unrounded, the one-year benchmark would be 9.80% instead of 9.81%; nothing else in the table changes. |
|   | 2. The \$40,000 transfer is a transfer, not a contribution. It is still a cash flow in the endowment return. |
|   | 3. The Treasury note due 09/30/2027 is exactly one year out and is grouped as within 1 year. |
|   | 4. Rebalancing amounts assume the money stays in the endowment. |
|   | 5. The gift money is followed by date and cash balance (Activity, row 56). The custodian file does not label which cash bought which bond. |
|   | 6. The Drivers tab is an estimate that explains the gap to the benchmark. It does not feed any reported return. |
| Result of checks | ALL OK |

**Sheet: Trace**

| Trace: every figure in the report, in report order |   |   |   |   |
|---|---|---|---|---|
| Column C shows the live value in the report's format. Column D links to the cell that calculates it. |   |   |   |   |
| Section | Figure | As reported | Calculated at | Traces back to |
| 1 | Market value, September 30: Endowment | 3,989,358.67 | Activity!B13 | Month-end |
| 1 | Market value, September 30: Operating Reserve | 670346 | Activity!C13 | Month-end |
| 1 | Market value, September 30: Combined | 4,659,704.35 | Activity!D13 | Month-end |
| 1 | Change in value from June 30: Endowment | 241308 | Activity!B30 | Month-end |
| 1 | Change in value from June 30: Operating Reserve | -20991.7 | Activity!C30 | Month-end |
| 1 | Change in value from June 30: Combined | 220316 | Activity!D30 | Month-end |
| 1 | Endowment return for the quarter | 4.19 | Performance!B67 | Month-end, Txns Q3 |
| 1 | Policy benchmark for the quarter | 3.92 | Performance!B68 | Index |
| 1 | Reserve weighted average yield | 3.8357 | Reserve!D12 | Pos 0090 Sep30 col L |
| 1 | Endowment ahead of benchmark, points | 0.27 | Performance!B69 | Performance |
| 1 | US index | 8.4029 | Performance!B33 | Index col B, rows 10-12 |
| 1 | International index | 1.615 | Performance!C33 | Index col C, rows 10-12 |
| 1 | Bond index | 0.6276 | Performance!D33 | Index col D, rows 10-12 |
| 1 | Year-to-date return, endowment | 7.69 | Performance!C67 | History, Month-end |
| 1 | Year-to-date return, benchmark | 7.83 | Performance!C68 | History, Index |
| 1 | Year-to-date difference | -0.14 | Performance!C69 | Performance |
| 1 | Endowment increase from investments, after fees | 158057 | Activity!B32 | Txns Q3, Month-end |
| 1 | Endowment increase from money in and out | 83251 | Activity!B31 | Txns Q3 |
| 1 | US equity, % of endowment | 45.426 | Allocation!C5 | Pos 0082 Sep30 |
| 1 | To bring US equity to its limit | 16996.2 | Allocation!H5 | Pos 0082 Sep30; policy 3.2 |
| 1 | To bring US equity to its target | 216464 | Allocation!I5 | Pos 0082 Sep30; policy 3.2 |
| 1 | Reserve months of expenses | 7.2864 | Reserve!B17 | Pos 0090 Sep30; Jacobs email |
| 1 | 2027 distribution | 137800 | Spending!B19 | History, Month-end; policy 4.1 |
| 1 | 2027 installment | 34450 | Spending!B20 | History, Month-end; policy 4.2 |
| 2 | Quarter: Beginning value: Endowment | 3,748,050.94 | Activity!B6 | Txns Q3 / Month-end |
| 2 | Quarter: Beginning value: Operating Reserve | 691337 | Activity!C6 | Txns Q3 / Month-end |
| 2 | Quarter: Beginning value: Combined | 4,439,388.30 | Activity!D6 | Txns Q3 / Month-end |
| 2 | Quarter: Contributions: Endowment | 74476 | Activity!B7 | Txns Q3 / Month-end |
| 2 | Quarter: Contributions: Operating Reserve | 30000 | Activity!C7 | Txns Q3 / Month-end |
| 2 | Quarter: Contributions: Combined | 104476 | Activity!D7 | Txns Q3 / Month-end |
| 2 | Quarter: Distributions and withdrawals: Endowment | -31225 | Activity!B8 | Txns Q3 / Month-end |
| 2 | Quarter: Distributions and withdrawals: Operating Reserve | -18500 | Activity!C8 | Txns Q3 / Month-end |
| 2 | Quarter: Distributions and withdrawals: Combined | -49725 | Activity!D8 | Txns Q3 / Month-end |
| 2 | Quarter: Transfers between accounts: Endowment | 40000 | Activity!B9 | Txns Q3 / Month-end |
| 2 | Quarter: Transfers between accounts: Operating Reserve | -40000 | Activity!C9 | Txns Q3 / Month-end |
| 2 | Quarter: Transfers between accounts: Combined | 0 | Activity!D9 | Txns Q3 / Month-end |
| 2 | Quarter: Interest and dividends: Endowment | 30255 | Activity!B10 | Txns Q3 / Month-end |
| 2 | Quarter: Interest and dividends: Operating Reserve | 7380.57 | Activity!C10 | Txns Q3 / Month-end |
| 2 | Quarter: Interest and dividends: Combined | 37635.6 | Activity!D10 | Txns Q3 / Month-end |
| 2 | Quarter: Advisory fees: Endowment | -5622.08 | Activity!B11 | Txns Q3 / Month-end |
| 2 | Quarter: Advisory fees: Operating Reserve | -259.25 | Activity!C11 | Txns Q3 / Month-end |
| 2 | Quarter: Advisory fees: Combined | -5881.33 | Activity!D11 | Txns Q3 / Month-end |
| 2 | Quarter: Change in market value: Endowment | 133424 | Activity!B12 | Txns Q3 / Month-end |
| 2 | Quarter: Change in market value: Operating Reserve | 387 | Activity!C12 | Txns Q3 / Month-end |
| 2 | Quarter: Change in market value: Combined | 133811 | Activity!D12 | Txns Q3 / Month-end |
| 2 | Quarter: Ending value: Endowment | 3,989,358.67 | Activity!B13 | Txns Q3 / Month-end |
| 2 | Quarter: Ending value: Operating Reserve | 670346 | Activity!C13 | Txns Q3 / Month-end |
| 2 | Quarter: Ending value: Combined | 4,659,704.35 | Activity!D13 | Txns Q3 / Month-end |
| 2 | Year to date: Beginning value: Endowment | 3663593 | Activity!B18 | Q2 report (Inputs) + Txns Q3 |
| 2 | Year to date: Beginning value: Operating Reserve | 666239 | Activity!C18 | Q2 report (Inputs) + Txns Q3 |
| 2 | Year to date: Beginning value: Combined | 4329832 | Activity!D18 | Q2 report (Inputs) + Txns Q3 |
| 2 | Year to date: Contributions: Endowment | 99476 | Activity!B19 | Q2 report (Inputs) + Txns Q3 |
| 2 | Year to date: Contributions: Operating Reserve | 55000 | Activity!C19 | Q2 report (Inputs) + Txns Q3 |
| 2 | Year to date: Contributions: Combined | 154476 | Activity!D19 | Q2 report (Inputs) + Txns Q3 |
| 2 | Year to date: Distributions and withdrawals: Endowment | -93675 | Activity!B20 | Q2 report (Inputs) + Txns Q3 |
| 2 | Year to date: Distributions and withdrawals: Operating Reserve | -30500 | Activity!C20 | Q2 report (Inputs) + Txns Q3 |
| 2 | Year to date: Distributions and withdrawals: Combined | -124175 | Activity!D20 | Q2 report (Inputs) + Txns Q3 |

… (215 more rows in the original file)

**Sheet: Inputs**

| Inputs that are not in Sven's files |   |   |   |
|---|---|---|---|
| Blue on cream = typed in. Everything else in this workbook is a formula or a straight copy of a source file. |   |   |   |
| Input | Value | Where it comes from |   |
| Quarter start | 2026-06-30 | Positions file |   |
| Quarter end | 2026-09-30 | Positions file |   |
| 2026 operating budget, as amended August 18 | 1104000 | Curtis Jacobs email, October 6, first bullet |   |
| 2026 operating budget, before amendment | 1068000 | Q2 report section 6; Jacobs email |   |
| US equity target | 40 | Investment policy 3.2 |   |
| International equity target | 20 | Investment policy 3.2 |   |
| Fixed income target | 35 | Investment policy 3.2 |   |
| Cash target | 5 | Investment policy 3.2 |   |
| US equity minimum | 30 | Investment policy 3.2 |   |
| International equity minimum | 14 | Investment policy 3.2 |   |
| Fixed income minimum | 28 | Investment policy 3.2 |   |
| Cash minimum | 2 | Investment policy 3.2 |   |
| US equity maximum | 45 | Investment policy 3.2 |   |
| International equity maximum | 26 | Investment policy 3.2 |   |
| Fixed income maximum | 42 | Investment policy 3.2 |   |
| Cash maximum | 10 | Investment policy 3.2 |   |
| Fixed income duration, minimum | 2 | Investment policy 3.5 |   |
| Fixed income duration, maximum | 5.5 | Investment policy 3.5 |   |
| Maximum share of fixed income rated below A- | 10 | Investment policy 3.5 |   |
| Maximum single corporate issuer, % of endowment | 5 | Investment policy 3.5 |   |
| Maximum years to maturity, individual bond | 10 | Investment policy 3.5 |   |
| Endowment spending rate | 4 | Investment policy 4.1 |   |
| Distribution rounded to nearest | 100 | Investment policy 4.1 |   |
| Reserve: minimum months of expenses | 6 | Investment policy 5.2 |   |
| Reserve: minimum months covered within 90 days | 2 | Investment policy 5.4 |   |
| FDIC limit per bank | 250000 | Investment policy 5.3 |   |
| Reserve: maximum months to maturity at purchase | 24 | Investment policy 5.3 |   |
| 2026 distribution authorized | 124900 | Q2 report section 7; recomputed on Spending tab |   |
| 2026 distribution, each installment | 31225 | Q2 report section 7; agrees to Txns Q3 row 3 |   |
| First-half activity, December 31, 2025 to June 30, 2026 (Q2 report, section 2, year-to-date table, rounded to the dollar there) |   |   |   |
| Line | Endowment | Source | Operating Reserve |
| Beginning value | 3663593 | Q2 report, section 2, year to date | 666239 |
| Contributions | 25000 | Q2 report, section 2, year to date | 25000 |
| Distributions and withdrawals | -62450 | Q2 report, section 2, year to date | -12000 |
| Transfers between accounts | 0 | Q2 report, section 2, year to date | 0 |
| Interest and dividends | 48301 | Q2 report, section 2, year to date | 13025 |
| Advisory fees | -11005 | Q2 report, section 2, year to date | -508 |
| Change in market value | 84612 | Q2 report, section 2, year to date | -418 |
| Ending value | 3748051 | Q2 report, section 2, year to date | 691337 |

**Sheet: Activity**

| Account activity (report sections 1 and 2) |   |   |   |   |
|---|---|---|---|---|
| All from Txns Q3, Month-end and, for the first half, Inputs. |   |   |   |   |
| Quarter: June 30 to September 30, 2026 |   |   |   |   |
|   | Endowment | Operating Reserve | Combined | How it is calculated |
| Beginning value | 3,748,050.94 | 691337 | 4,439,388.30 | Month-end, June 30 |
| Contributions | 74476 | 30000 | 104476 | DEP net cash + RCV principal (gift stock at value on date received) |
| Distributions and withdrawals | -31225 | -18500 | -49725 | WDL |
| Transfers between accounts | 40000 | -40000 | 0 | TRI (endowment), TRO (reserve) |
| Interest and dividends | 30255 | 7380.57 | 37635.6 | INT + DIV, less accrued interest paid on BUY. REI is not counted again. |
| Advisory fees | -5622.08 | -259.25 | -5881.33 | FEE |
| Change in market value | 133424 | 387 | 133811 | Ending value less everything above. Proved independently below. |
| Ending value | 3,989,358.67 | 670346 | 4,659,704.35 | Month-end, September 30 |
| Year to date: December 31, 2025 to September 30, 2026 |   |   |   |   |
|   | Endowment | Operating Reserve | Combined | How it is calculated |
| Beginning value | 3663593 | 666239 | 4329832 | Q2 report, year-to-date beginning value |
| Contributions | 99476 | 55000 | 154476 | First half (Inputs) + third quarter (above) |
| Distributions and withdrawals | -93675 | -30500 | -124175 | First half (Inputs) + third quarter (above) |
| Transfers between accounts | 40000 | -40000 | 0 | First half (Inputs) + third quarter (above) |
| Interest and dividends | 78556 | 20405.6 | 98961.6 | First half (Inputs) + third quarter (above) |
| Advisory fees | -16627.1 | -767.25 | -17394.3 | First half (Inputs) + third quarter (above) |
| Change in market value | 218036 | -31 | 218005 | First half (Inputs) + third quarter (above) |
| Ending value | 3,989,358.67 | 670346 | 4,659,704.35 | Month-end, September 30 |
| Change in value, and what it is made of |   |   |   |   |
|   | Endowment | Operating Reserve | Combined | How it is calculated |
| Change in value from June 30 | 241308 | -20991.7 | 220316 | Ending less beginning |
| of which money in and out | 83251 | -28500 | 54751 | Contributions, distributions and transfers |
| of which investment result after fees | 158057 | 7508.32 | 165565 | Income, fees and change in market value |
| Independent proof of change in market value |   |   |   |   |
|   | Endowment | Operating Reserve | Combined | How it is calculated |
| Change in unrealized gain/loss | 126474 | 387 | 126861 | Positions tabs, Unreal G/L totals |
| Realized gain/loss | 6950 | 0 | 6950 | MAT + SEL, Realized G/L column |
| Total | 133424 | 387 | 133811 |   |
| Difference from table above (should be zero) | 0 | 0 | 0 |   |
| Items mentioned in the text |   |   |   |   |
|   | Amount |   |   | Source |
| Bequest, received August 12 | 60000 |   |   | Txns Q3 row 8 |
| Halvorsen Machinery stock, value when received August 25 | 14476 |   |   | Txns Q3 row 12 |
| Halvorsen Machinery stock, sale proceeds August 26 | 14301 |   |   | Txns Q3 row 13 |
| Loss on sale of Halvorsen stock | 175 |   |   | Txns Q3 row 13 |
| Treasury note 07/31/2030 bought August 20, cost with accrued interest | 75581.4 |   |   | Txns Q3 row 11 |
| Treasury note 08/31/2031 bought September 2, cost with accrued interest | 74907.1 |   |   | Txns Q3 row 19 |
| Treasury note matured August 31 | 75000 |   |   | Txns Q3 row 15 |
| Gain on Treasury note matured August 31 | 7125 |   |   | Txns Q3 row 15 |
| Transfer to the endowment, September 10 | 40000 |   |   | Txns Q3 row 20 |
| Reserve deposit, July 20 | 30000 |   |   | Txns Q3 row 32 |
| Reserve withdrawal, September 22 (HVAC) | 18500 |   |   | Txns Q3 row 43 |
| Where the gift money went (endowment money market fund, around the dates of the gifts) |   |   |   |   |
|   | Amount |   |   | Source |
| Cash, June 30 | 161028 |   |   | Positions |
| Net cash activity July 1 to August 11 | -33220 |   |   | Txns Q3 |
| Bequest, August 12 | 60000 |   |   |   |
| Other cash, August 13 to 19 | 5550 |   |   | Txns Q3 |
| Treasury note 07/31/2030, August 20 | -75581.4 |   |   |   |
| Cash after the purchase | 117776 |   |   |   |
| Part of the purchase not covered by the bequest (came from cash) | 15581.5 |   |   |   |
| Halvorsen proceeds into cash, August 26 | 14301 |   |   | Stayed in the money market fund. The September purchase was funded by the Treasury note that matured. |

**Sheet: Performance**

| Endowment performance (report sections 1 and 3) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Modified Dietz by month, linked. Same method as the Q2 report. |   |   |   |   |   |   |   |
| A. Monthly return, net of fees |   |   |   |   |   |   |   |
|   | July | August | September |   |   |   | How it is calculated |
| Beginning value | 3,748,050.94 | 3,780,287.17 | 3,883,959.87 |   |   |   | Month-end |
| Ending value | 3,780,287.17 | 3,883,959.87 | 3,989,358.67 |   |   |   | Month-end |
| Days in month | 31 | 31 | 30 |   |   |   |   |
| Flow 1: date | 2026-07-15 | 2026-08-12 | 2026-09-10 |   |   |   | Trade date |
| Flow 1: amount | -31225 | 60000 | 40000 |   |   |   | July 15 distribution; August 12 bequest; September 10 transfer |
| Flow 2: date |   | 2026-08-25 |   |   |   |   | August 25 gift stock |
| Flow 2: amount | 0 | 14476 | 0 |   |   |   | Value when received |
| Net flows | -31225 | 74476 | 40000 |   |   |   | Advisory fees are not flows, so they reduce the return |
| Flow 1 weight | 0.5161 | 0.6129 | 0.6667 |   |   |   | (Days in month - day) / days in month |
| Flow 2 weight | 0 | 0.1935 | 0 |   |   |   | Same |
| Weighted flows | -16116.1 | 39576 | 26666.7 |   |   |   |   |
| Gain after fees | 63461.2 | 29196.7 | 65398.8 |   |   |   | Ending - beginning - net flows |
| Return | 1.7005 | 0.7643 | 1.6723 |   |   |   | Gain / (beginning + weighted flows) |
| Quarter, linked | 4.1916 |   |   |   |   |   |   |
| B. Policy benchmark and index returns |   |   |   |   |   |   |   |
| Month | US Total Market | International ex-US | US Aggregate Bond | 3-Month T-Bill | Policy benchmark |   |   |
| Policy weight | 40 | 20 | 35 | 5 |   |   |   |
| 2026-01-31 | 1.62 | 2.1 | 0.31 | 0.32 | 1.1925 |   |   |
| 2026-02-28 | -1.24 | 0.66 | 0.94 | 0.29 | -0.0205 |   |   |
| 2026-03-31 | 0.48 | -1.35 | -0.42 | 0.32 | -0.209 |   |   |
| 2026-04-30 | 1.12 | 1.84 | 0.18 | 0.31 | 0.8945 |   |   |
| 2026-05-31 | 2.36 | 1.07 | -0.21 | 0.32 | 1.1005 |   |   |
| 2026-06-30 | 0.87 | 0.54 | 0.83 | 0.31 | 0.762 |   |   |
| 2026-07-31 | 3.52 | 1.95 | -0.32 | 0.32 | 1.702 |   |   |
| 2026-08-31 | 1.46 | -1.1 | 0.88 | 0.31 | 0.6875 |   |   |
| 2026-09-30 | 3.21 | 0.78 | 0.07 | 0.3 | 1.4795 |   |   |
| Third quarter | 8.4029 | 1.615 | 0.6276 | 0.9329 | 3.9162 |   |   |
| Second quarter (ties to Q2 report) | 4.4069 | 3.4855 | 0.7994 | 0.9429 | 2.7821 |   |   |
| Year to date | 14.1327 | 6.6147 | 2.2715 | 2.8351 | 7.833 |   |   |
| C. Quarterly history, with the third quarter added |   |   |   |   |   |   |   |
| Quarter end | Contributions | Distributions | Ending value | Net return | Policy benchmark |   |   |
| 2020-12-31 |   |   | 2912400 |   |   |   |   |
| 2021-03-31 |   | 24000 | 2,978,637.89 | 3.12 | 2.94 |   |   |
| 2021-06-30 | 25000 | 24000 | 3,119,512.07 | 4.71 | 4.83 |   |   |
| 2021-09-30 |   | 24000 | 3,083,734.53 | -0.38 | -0.29 |   |   |
| 2021-12-31 | 40000 | 24000 | 3,233,783.02 | 4.35 | 4.16 |   |   |
| 2022-03-31 |   | 24000 | 3,051,672.77 | -4.92 | -4.8 |   |   |
| 2022-06-30 |   | 24000 | 2,689,962.25 | -11.14 | -11.36 |   |   |
| 2022-09-30 | 10000 | 24000 | 2,550,002.61 | -4.71 | -4.89 |   |   |
| 2022-12-31 | 20000 | 24000 | 2,702,903.08 | 6.18 | 6.4 |   |   |
| 2023-03-31 |   | 24000 | 2,801,236.16 | 4.56 | 4.71 |   |   |
| 2023-06-30 | 15000 | 24000 | 2,893,713.03 | 3.64 | 3.42 |   |   |
| 2023-09-30 |   | 24000 | 2,791,839.74 | -2.71 | -2.6 |   |   |
| 2023-12-31 | 30000 | 24000 | 3,018,704.49 | 7.93 | 8.11 |   |   |
| 2024-03-31 |   | 29000 | 3,134,331.33 | 4.83 | 4.62 |   |   |
| 2024-06-30 |   | 29000 | 3,152,602.89 | 1.52 | 1.66 |   |   |
| 2024-09-30 | 60000 | 29000 | 3,347,991.04 | 5.21 | 5.38 |   |   |
| 2024-12-31 | 12000 | 29000 | 3,297,034.92 | -1.02 | -1.14 |   |   |
| 2025-03-31 |   | 29475 | 3,273,450.02 | 0.18 | 0.31 |   |   |
| 2025-06-30 | 20000 | 29475 | 3,461,716.86 | 6.07 | 6.22 |   |   |
| 2025-09-30 |   | 29475 | 3,588,623.44 | 4.55 | 4.71 |   |   |
| 2025-12-31 | 35000 | 29475 | 3,663,592.96 | 1.94 | 1.83 |   |   |
| 2026-03-31 | 15000 | 31225 | 3,673,241.17 | 0.71 | 0.96 |   |   |
| 2026-06-30 | 10000 | 31225 | 3,748,050.94 | 2.63 | 2.78 |   |   |
| 2026-09-30 | 74476 | 31225 | 3,989,358.67 | 4.19 | 3.92 |   | Rounded to 0.01% to match the rest of the history file. The \$40,000 transfer is not in Contributions. |
| D. Returns as reported |   |   |   |   |   |   |   |

… (11 more rows in the original file)

**Sheet: Drivers**

| Why the endowment differed from its benchmark this quarter (report section 3) |   |   |   |   |   |
|---|---|---|---|---|---|
| Approximate explanation, not a performance figure. Points of endowment return. |   |   |   |   |   |
|   | US equity | International | Fixed income | Cash | How it is calculated |
| Market value, June 30 | 1,683,624.45 | 622176 | 1,281,222.19 | 161028 | Positions |
| Market value, September 30 | 1,812,207.59 | 627995 | 1,359,304.20 | 189852 | Positions |
| Net purchases | 0 | 0 | 78884.6 |   | BUY + REI - MAT, principal (gift stock left out; cash not needed) |
| Interest and dividends | 5888.73 | 4005.2 | 18989.8 | 1371.27 | INT + DIV less accrued paid |
| Gain including income | 134472 | 9823.44 | 18187.2 | 1371.27 |   |
| Day-weighted net purchases | 0 | 0 | 33123.3 |   | Weight = share of quarter remaining |
| Return on class | 7.987 | 1.5789 | 1.3837 |   | Gain / (June 30 value + weighted purchases) |
| Index return | 8.4029 | 1.615 | 0.6276 | 0.9329 | Performance tab, quarter |
| Weight, June 30 | 44.92 | 16.6 | 34.1837 | 4.2963 |   |
| Policy target | 40 | 20 | 35 | 5 |   |
| From holding more or less than target | 0.2207 | 0.0782 | 0.0268 | 0.021 | (Weight - target) x (index - benchmark) |
| From results different from the index | -0.1868 | -0.006 | 0.2585 |   | Weight x (class return - index) |
| Summary, in points |   |   |   |   |   |
|   | Points |   |   |   |   |
| Holding more US stock and less of everything else than target | 0.3468 |   |   |   | Policy weights at June 30 |
| US stock funds behind the US index | -0.1868 |   |   |   | See fund returns below |
| International fund against its index | -0.006 |   |   |   |   |
| Bonds ahead of the bond index | 0.2585 |   |   |   | Part of this is interest timing, below |
| Advisory fees | -0.15 |   |   |   | The benchmark pays no fees |
| Cash, gift stock, timing of deposits and rounding (residual) | 0.0075 |   |   |   |   |
| Endowment less benchmark | 0.27 |   |   |   | As reported |
| US stock funds: total return for the quarter |   |   |   |   |   |
| Fund | Price, June 30 | Price, Sept 30 | Dividend per share | Total return | How it is calculated |
| Prairie Index Total US Stock | 148.36 | 160.33 | 0.4412 | 8.3656 | (End price + dividend) / start price |
| Caprock Large Cap Dividend | 61.82 | 65.2 | 0.3685 | 6.0636 | (End price + dividend) / start price |
| Caprock Small Company | 39.47 | 42.85 | 0.1063 | 8.8328 | (End price + dividend) / start price |
| Bond interest paid this quarter against interest earned |   |   |   |   |   |
| Bond | Interest earned but unpaid, June 30 | Interest earned but unpaid, Sept 30 |   |   | Note |
| UST-0826 | 186.481 | 0 |   |   |   |
| UST-0927 | 2051.23 | 0 |   |   |   |
| FHLB-0628 | 376.537 | 2026.13 |   |   |   |
| FFCB-0729 | 2888.12 | 1299.25 |   |   |   |
| AGT-0330 | 1424.73 | 203.039 |   |   |   |
| UST-0730 | 0 | 497.283 |   |   |   |
| RVP-0831 | 1901.93 | 637.5 |   |   |   |
| UST-0831 | 0 | 240.849 |   |   |   |
| UST-0234 | 2237.57 | 750 |   |   |   |
| Total | 11066.6 | 5654.05 |   |   | Coupon dates inferred from maturity dates; actual days. Estimate. |
| Interest paid beyond what was earned in the quarter | 5412.55 |   |   |   |   |
| As points of endowment return | 0.1406 |   |   |   | Returns exclude accrued interest (Q2 method), so interest counts when paid. This reverses in quarters with fewer payments. |

**Sheet: Allocation**

| Endowment asset allocation (report section 4) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Policy 3.2 and 3.4 |   |   |   |   |   |   |   |   |
| Asset class | Market value | Actual | Target | Minimum | Maximum | Status | To bring back to range limit | To bring back to target |
| US equity | 1,812,207.59 | 45.426 | 40 | 30 | 45 | Above range | 16996.2 | 216464 |
| International equity | 627995 | 15.7417 | 20 | 14 | 26 | In range | 0 | 0 |
| Fixed income | 1,359,304.20 | 34.0733 | 35 | 28 | 42 | In range | 0 | 0 |
| Cash | 189852 | 4.759 | 5 | 2 | 10 | In range | 0 | 0 |
| Total | 3,989,358.67 | 100 | 100 |   |   |   |   |   |
| Positive = amount to move out of the class. Assumes the money stays in the endowment in another asset class, so the total does not change. September 30 prices. |   |   |   |   |   |   |   |   |
| Holdings as a share of the account (report section 9) |   |   |   |   |   |   |   |   |
| Sec ID | Market value | % of acct |   |   |   |   |   |   |
| PTUSX | 1301005 | 32.6119 |   |   |   |   |   |   |
| CLDVX | 328097 | 8.2243 |   |   |   |   |   |   |
| CSMCX | 183106 | 4.5899 |   |   |   |   |   |   |
| PINTX | 627995 | 15.7417 |   |   |   |   |   |   |
| UST-0927 | 200844 | 5.0345 |   |   |   |   |   |   |
| FHLB-0628 | 151518 | 3.7981 |   |   |   |   |   |   |
| FFCB-0729 | 151626 | 3.8008 |   |   |   |   |   |   |
| AGT-0330 | 101164 | 2.5358 |   |   |   |   |   |   |
| UST-0730 | 75433.5 | 1.8909 |   |   |   |   |   |   |
| RVP-0831 | 102866 | 2.5785 |   |   |   |   |   |   |
| UST-0831 | 74929.5 | 1.8782 |   |   |   |   |   |   |
| UST-0234 | 148688 | 3.7271 |   |   |   |   |   |   |
| PCBDX | 352236 | 8.8294 |   |   |   |   |   |   |
| GBGMX | 189852 | 4.759 |   |   |   |   |   |   |
| Estimated annual income | 105162 | 2.6361 |   |   |   |   |   |   |

**Sheet: Fixed income**

| Endowment fixed income (report section 5) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From Pos 0082 Sep30. Weighted by market value. |   |   |   |   |   |   |   |   |   |   |
| Sec ID | Description | Par | Market value | Yield % | Duration | Rating | Maturity | Years left | Maturity group | % of endowment |
| UST-0927 | US Treasury Note 4.125% 09/30/2027 | 200000 | 200844 | 3.69 | 0.97 | AA+ | 2027-09-30 | 1 | Within 1 year | 5.0345 |
| FHLB-0628 | Federal Home Loan Bank 4.375% 06/09/2028 | 150000 | 151518 | 3.75 | 1.6 | AA+ | 2028-06-09 | 1.6917 | 1 to 3 years | 3.7981 |
| FFCB-0729 | Federal Farm Credit Bank 4.250% 07/17/2029 | 150000 | 151626 | 3.84 | 2.59 | AA+ | 2029-07-17 | 2.7972 | 1 to 3 years | 3.8008 |
| AGT-0330 | Arbuckle Gas Transmission Co Sr Note 4.900% 03/15/2030 | 100000 | 101164 | 4.53 | 3.14 | BBB+ | 2030-03-15 | 3.4583 | 3 to 5 years | 2.5358 |
| UST-0730 | US Treasury Note 4.000% 07/31/2030 | 75000 | 75433.5 | 3.84 | 3.5 | AA+ | 2030-07-31 | 3.8333 | 3 to 5 years | 1.8909 |
| RVP-0831 | Republic Valley Power Co First Mtg 5.100% 08/15/2031 | 100000 | 102866 | 4.44 | 4.26 | A | 2031-08-15 | 4.875 | 3 to 5 years | 2.5785 |
| UST-0831 | US Treasury Note 3.875% 08/31/2031 | 75000 | 74929.5 | 3.9 | 4.42 | AA+ | 2031-08-31 | 4.9167 | 3 to 5 years | 1.8782 |
| UST-0234 | US Treasury Note 4.000% 02/15/2034 | 150000 | 148688 | 4.14 | 6.3 | AA+ | 2034-02-15 | 7.375 | 5 to 10 years | 3.7271 |
| PCBDX | Prairie Core Bond Fund Inst |   | 352236 | 4.29 | 5.91 | AA- |   |   | Core bond fund | 8.8294 |
| Total / average |   |   | 1,359,304.20 | 4.0573 | 3.8251 |   |   |   |   |   |
| Group |   | Par | Market value | % of FI |   |   |   |   |   |   |
| Within 1 year |   | 200000 | 200844 | 14.7755 | The 09/30/2027 Treasury is exactly one year out and is counted as within 1 year. |   |   |   |   |   |
| 1 to 3 years |   | 300000 | 303144 | 22.3014 |   |   |   |   |   |   |
| 3 to 5 years |   | 350000 | 354393 | 26.0716 |   |   |   |   |   |   |
| 5 to 10 years |   | 150000 | 148688 | 10.9385 |   |   |   |   |   |   |
| Core bond fund |   |   | 352236 | 25.9129 |   |   |   |   |   |   |
| Rated below A- (Arbuckle, BBB+) |   |   | 101164 |   | Downgrade: Pos Notes, row 8 |   |   |   |   |   |
| % of fixed income |   |   | 7.4423 |   | The core bond fund is rated AA- as a whole and is counted on that rating. |   |   |   |   |   |
| Arbuckle, % of endowment |   |   | 2.5358 |   |   |   |   |   |   |   |
| Republic Valley, % of endowment |   |   | 2.5785 |   |   |   |   |   |   |   |
| Largest corporate issuer, % of endowment |   |   | 2.5785 |   |   |   |   |   |   |   |
| Longest individual bond |   |   | 2034-02-15 |   |   |   |   |   |   |   |

**Sheet: Reserve**

| Operating reserve (report section 6) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From Pos 0090 Sep30. Weighted by market value. |   |   |   |   |   |   |
| Holding | Matures | Market value | Yield % | Days left | Within 90 days? | Amount within 90 days |
| Great Basin Government Money Market Fund | Daily | 96823.4 | 3.58 | 0 | Yes | 96823.4 |
| US Treasury Bill 11/12/2026 | 2026-11-12 | 99574 | 3.63 | 43 | Yes | 99574 |
| CD Bluestem National Bank 4.150% 12/15/2026 | 2026-12-15 | 100067 | 4.15 | 76 | Yes | 100067 |
| US Treasury Bill 02/11/2027 | 2027-02-11 | 73988.2 | 3.72 | 134 | No | 0 |
| CD Osage Hills Savings Bank 4.050% 03/16/2027 | 2027-03-16 | 100109 | 4.05 | 167 | No | 0 |
| CD Tallgrass Community Bank 3.950% 06/15/2027 | 2027-06-15 | 100081 | 3.95 | 258 | No | 0 |
| US Treasury Note 3.500% 01/31/2028 | 2028-01-31 | 99703 | 3.73 | 488 | No | 0 |
| Total / weighted average |   | 670346 | 3.8357 | 168.563 |   | 296464 |
| Weighted average maturity, months | 5.538 |   |   |   |   |   |
| Monthly expenses, amended budget | 92000 |   |   |   |   |   |
| Months of expenses covered | 7.2864 |   |   |   |   |   |
| Six months of expenses | 552000 |   |   |   |   |   |
| Two months of expenses | 184000 |   |   |   |   |   |
| Cash or maturing within 90 days | 296464 |   |   |   |   |   |
| For comparison: months covered under the old budget | 7.532 |   |   |   |   |   |
| Largest CD at one bank (par) | 100000 |   |   |   |   |   |
| Longest holding | 2028-01-31 |   |   |   |   |   |

**Sheet: Spending**

| Endowment spending (report section 7) |   |   |
|---|---|---|
| Policy 4.1: 4.0% of the average of the 12 quarter-ends through September 30, rounded to the nearest \$100, paid in four equal installments |   |   |
| Quarter end | Ending value | Source |
| 2023-12-31 | 3,018,704.49 | History row 16 |
| 2024-03-31 | 3,134,331.33 | History row 17 |
| 2024-06-30 | 3,152,602.89 | History row 18 |
| 2024-09-30 | 3,347,991.04 | History row 19 |
| 2024-12-31 | 3,297,034.92 | History row 20 |
| 2025-03-31 | 3,273,450.02 | History row 21 |
| 2025-06-30 | 3,461,716.86 | History row 22 |
| 2025-09-30 | 3,588,623.44 | History row 23 |
| 2025-12-31 | 3,663,592.96 | History row 24 |
| 2026-03-31 | 3,673,241.17 | History row 25 |
| 2026-06-30 | 3,748,050.94 | History row 26 |
| 2026-09-30 | 3,989,358.67 | Month-end, September 30 |
| Average of 12 quarter-ends | 3,445,724.89 |   |
| 4.0% of the average | 137829 |   |
| 2027 distribution, rounded | 137800 |   |
| Each quarterly installment | 34450 |   |
| Increase over 2026 | 12900 |   |
| Increase, % | 10.3283 |   |
| 2026 distribution |   |   |
| Authorized for 2026 | 124900 | Q2 report |
| Paid in the first half | 62450 | Q2 report |
| Paid July 15 | 31225 | Txns Q3 |
| Paid through September 30 | 93675 |   |
| Remaining: October 15 | 31225 |   |
| Next two installments (October 15, 2026 and January 15, 2027) | 65675 | Policy 3.6 |
| Cash in the endowment, September 30 | 189852 |   |
| Check: 2026 amount recomputed from History (12 quarter-ends to 09/30/2025) | 124900 |   |

**Sheet: Checklist**

| Policy checklist (report section 8) |   |   |   |   |
|---|---|---|---|---|
| Requirement | Actual | Limit | Status | Calculated on |
| Asset classes within range (US equity, %) | 45.426 | 45 | Not met | Allocation |
| Fixed income duration, years | 3.8251 | 5.5 | Met | Fixed income (minimum on Inputs) |
| Fixed income rated below A-, % | 7.4423 | 10 | Met | Fixed income |
| Largest corporate issuer, % of endowment | 2.5785 | 5 | Met | Fixed income |
| Longest individual bond | 2034-02-15 | 2036-09-30 | Met | Fixed income |
| Endowment cash covers next two installments | 189852 | 65675 | Met | Spending |
| Reserve, months of expenses | 7.2864 | 6 | Met | Reserve |
| Reserve: cash or maturing within 90 days | 296464 | 184000 | Met | Reserve |
| Reserve: longest holding (24 months) | 2028-01-31 | 2028-09-30 | Met | Reserve. Tested from September 30; policy tests at purchase. TB-0227, the one purchase this quarter, was 6 months. |
| Reserve: largest CD at one bank | 100000 | 250000 | Met | Reserve |
| Objective (policy 3.1): five-year return at or above benchmark | 6.53 | 6.6 | Short | Reported in section 3 as a goal, not in the checklist |

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Every line should read OK |   |   |   |   |
| Check | This side | That side | Difference | Result |
| Endowment cash: June 30 + all net cash = September 30 | 189852 | 189852 | 0 | OK |
| Reserve cash: June 30 + all net cash = September 30 | 96823.4 | 96823.4 | 0 | OK |
| Endowment June 30 positions add to month-end value | 3,748,050.94 | 3,748,050.94 | 0 | OK |
| Endowment September 30 positions add to month-end value | 3,989,358.67 | 3,989,358.67 | 0 | OK |
| Reserve June 30 positions add to month-end value | 691337 | 691337 | 0 | OK |
| Reserve September 30 positions add to month-end value | 670346 | 670346 | 0 | OK |
| Endowment September 30: quantity x price = market value | 3,989,358.68 | 3,989,358.67 | 0.0116 | OK |
| Reserve September 30: quantity x price = market value | 670346 | 670346 | 0 | OK |
| Endowment change in market value = realized + change in unrealized | 133424 | 133424 | 0 | OK |
| Reserve change in market value = realized + change in unrealized | 387 | 387 | -0 | OK |
| Transfers between accounts net to zero | 0 | 0 | 0 | OK |
| Endowment year-to-date lines add to ending value (first half was rounded to \$1) | 3,989,358.73 | 3,989,358.67 | 0.06 | OK |
| Reserve year-to-date lines add to ending value (first half was rounded to \$1) | 670346 | 670346 | 0.64 | OK |
| Q2 report ending value, endowment | 3748051 | 3,748,050.94 | 0.06 | OK |
| Q2 report ending value, reserve | 691337 | 691337 | -0.36 | OK |
| Asset classes add to endowment | 3,989,358.67 | 3,989,358.67 | 0 | OK |
| Maturity groups add to fixed income | 1,359,304.20 | 1,359,304.20 | 0 | OK |
| Gain in monthly returns = investment result on Activity | 158057 | 158057 | 0 | OK |
| Benchmark second quarter from monthly indexes = history file | 2.78 | 2.78 | 0 | OK |
| Method at June 30 reproduces all 12 Q2 report returns | 0 | 0 | 0 | OK |
| 2026 distribution recomputed = authorized | 124900 | 124900 | 0 | OK |
| Gain by asset class on Drivers, less fees and Halvorsen loss = investment result | 158057 | 158057 | 0 | OK |
| All checks |   |   |   | ALL OK |

… (9 more sheets in the original file: Pos 0082 Jun30, Pos 0082 Sep30, Pos 0090 Jun30, Pos 0090 Sep30, Pos Notes, Txns Q3, Month-end, Index, History)

## SCHF\_Q3\_2026\_Investment\_Report.docx

[Open the file](output/SCHF_Q3_2026_Investment_Report.docx) · Word document, 141 KB

Skeleton Creek Hospice Foundation \| Quarter ended September 30, 2026  
Prepared for the Finance Committee meeting of October 20, 2026 by Austin Thomas, Turkey Creek Investment Services

#### 1. Summary

|                                     | **Endowment** | **Operating Reserve** | **Combined** |
|-------------------------------------|---------------|-----------------------|--------------|
| Market value, September 30          | \$3,989,359   | \$670,346             | \$4,659,704  |
| Change in value from June 30        | \$241,308     | (\$20,992)            | \$220,316    |
| Return for the quarter, net of fees | 4.19%         | n/a                   | n/a          |
| Policy benchmark                    | 3.92%         | n/a                   | n/a          |
| Weighted average yield              | n/a           | 3.84%                 | n/a          |

The endowment returned 4.19% after fees and ended September at \$3,989,359. That was 0.27 percentage points ahead of the policy benchmark, the mix of market indexes the investment policy uses as a yardstick, which returned 3.92%. US stocks did most of the work, with the US index up 8.40%, international stocks up 1.62% and bonds up 0.63%. The endowment came out ahead mainly because it held more than its target share of US stocks. For the year to date it has returned 7.69%, against 7.83% for the benchmark.

One item is outside policy. US stocks (US equity in the tables) have grown to 45.4% of the endowment, above their 45% upper limit. Moving \$16,996 out of US stocks would bring them back to the limit, and moving \$216,464 would bring them back to the 40% target. Under the policy, the Committee decides whether and how far to rebalance. Every other requirement on the policy checklist is met. One bond was downgraded in August but remains within policy limits (section 5).

Of the endowment's \$241,308 increase, \$158,057 came from investments after fees. The other \$83,251 was money moving in and out: \$74,476 in gifts and \$40,000 transferred from the operating reserve, less \$31,225 paid to the hospice. The \$40,000 is the Foundation's own money changing accounts, not a new gift.

The operating reserve stands at \$670,346, or 7.3 months of expenses under the budget the Board amended in August, against the policy minimum of six. It is smaller than in June mainly because of the transfer.

The endowment's distribution to the hospice for 2027 will be \$137,800, or \$34,450 each quarter.

#### 2. Account activity

##### Quarter: June 30 to September 30, 2026

|                               | **Endowment**   | **Operating Reserve** | **Combined**    |
|-------------------------------|-----------------|-----------------------|-----------------|
| **Beginning value**           | **\$3,748,051** | **\$691,337**         | **\$4,439,388** |
| Contributions                 | \$74,476        | \$30,000              | \$104,476       |
| Distributions and withdrawals | (\$31,225)      | (\$18,500)            | (\$49,725)      |
| Transfers between accounts    | \$40,000        | (\$40,000)            | —               |
| Interest and dividends        | \$30,255        | \$7,381               | \$37,636        |
| Advisory fees                 | (\$5,622)       | (\$259)               | (\$5,881)       |
| Change in market value        | \$133,424       | \$387                 | \$133,811       |
| **Ending value**              | **\$3,989,359** | **\$670,346**         | **\$4,659,704** |

##### Year to date: December 31, 2025 to September 30, 2026

|                               | **Endowment**   | **Operating Reserve** | **Combined**    |
|-------------------------------|-----------------|-----------------------|-----------------|
| **Beginning value**           | **\$3,663,593** | **\$666,239**         | **\$4,329,832** |
| Contributions                 | \$99,476        | \$55,000              | \$154,476       |
| Distributions and withdrawals | (\$93,675)      | (\$30,500)            | (\$124,175)     |
| Transfers between accounts    | \$40,000        | (\$40,000)            | —               |
| Interest and dividends        | \$78,556        | \$20,406              | \$98,962        |
| Advisory fees                 | (\$16,627)      | (\$767)               | (\$17,394)      |
| Change in market value        | \$218,036       | (\$31)                | \$218,005       |
| **Ending value**              | **\$3,989,359** | **\$670,346**         | **\$4,659,704** |

Change in market value includes realized and unrealized gains and losses. Realized gains were \$6,950 for the quarter and the year: \$7,125 on the Treasury note that matured August 31, less a \$175 loss on the gift stock described below. Endowment distributions are the January, April and July installments. The reserve's \$30,000 contribution in July came from the Foundation's operating checking account. Its withdrawals were \$12,000 in February for a replacement generator and \$18,500 in September for heating and air conditioning work on the inpatient wing.

##### Transfer and gifts

**Transfer.** On September 10, \$40,000 moved from the operating reserve to the endowment, as the Board resolved on August 18. It has its own line in the tables above: it leaves one account, enters the other, and adds nothing to the combined total. It is not counted as a contribution, and it is now in the endowment's money market fund.

**Gifts.** The endowment received a \$60,000 bequest on August 12 and 140 shares of Halvorsen Machinery stock, valued at \$14,476, on August 25. The bequest went toward a US Treasury note maturing July 31, 2030, bought August 20 for \$75,581 including accrued interest, with cash on hand covering the rest. The stock was sold on August 26 for \$14,301, since the policy calls for gift stock to be sold promptly, and the proceeds are in the money market fund.

#### 3. Endowment performance

| **Net of fees**  | **Quarter** | **Year to date** | **1 year** | **3 years\*** | **5 years\*** | **Since 12/31/2020\*** |
|------------------|-------------|------------------|------------|---------------|---------------|------------------------|
| Endowment        | 4.19%       | 7.69%            | 9.78%      | 13.41%        | 6.53%         | 7.00%                  |
| Policy benchmark | 3.92%       | 7.83%            | 9.81%      | 13.64%        | 6.60%         | 7.07%                  |
| Difference       | 0.27        | -0.14            | -0.03      | -0.23         | -0.07         | -0.07                  |

\*Annualized. Policy benchmark: 40% US Total Market, 20% International ex-US, 35% US Aggregate Bond, 5% 3-Month Treasury Bill, rebalanced monthly.

Two things put the endowment ahead this quarter. Holding more US stock than the 40% target added about 0.35 points. The bonds also did better than the bond index, adding about 0.26 points, though roughly half of that is timing: interest counts when it is paid, and more was paid this quarter than was earned. Working the other way, the US stock funds trailed the US index, mostly because the dividend stock fund returned 6.06% against the index's 8.40%. That cost about 0.19 points. Fees, which the benchmark does not bear, cost about 0.15 points.

The policy's long-term goal is to match or beat the benchmark after fees over rolling five-year periods. Over the five years to September 30 the endowment returned 6.53% a year, 0.07 points short of the benchmark's 6.60%.

##### Endowment market value since inception

(picture: Line chart of endowment market value by quarter from December 31, 2020 (\$2.91 million) to September 30, 2026 (\$3.99 million).)

#### 4. Endowment asset allocation

| **Asset class**      | **Market value** | **Actual** | **Target** | **Range** | **Status**      |
|----------------------|------------------|------------|------------|-----------|-----------------|
| US equity            | \$1,812,208      | 45.4%      | 40%        | 30–45%    | **Above range** |
| International equity | \$627,995        | 15.7%      | 20%        | 14–26%    | In range        |
| Fixed income         | \$1,359,304      | 34.1%      | 35%        | 28–42%    | In range        |
| Cash                 | \$189,852        | 4.8%       | 5%         | 2–10%     | In range        |
| **Total**            | **\$3,989,359**  | **100.0%** | **100%**   |           |                 |

(picture: Chart of each asset class against its policy range and target. US equity is above its 45% limit; the other three are in range.)

| **US equity above its range**                  | **Amount to move** |
|------------------------------------------------|--------------------|
| To bring US equity back to its 45% upper limit | \$16,996           |
| To bring US equity back to its 40% target      | \$216,464          |

These amounts use September 30 values and assume the money stays in the endowment, in another asset class. The policy calls for them to be reported here and leaves the decision to the Committee.

#### 5. Endowment fixed income

| **Maturity**                 | **Par**   | **Market value** | **% of fixed income** |
|------------------------------|-----------|------------------|-----------------------|
| Within 1 year                | \$200,000 | \$200,844        | 14.8%                 |
| 1 to 3 years                 | \$300,000 | \$303,144        | 22.3%                 |
| 3 to 5 years                 | \$350,000 | \$354,393        | 26.1%                 |
| 5 to 10 years                | \$150,000 | \$148,688        | 10.9%                 |
| Core bond fund (no maturity) | n/a       | \$352,236        | 25.9%                 |
| **Total**                    |           | **\$1,359,304**  | **100.0%**            |

Effective duration is 3.8 years, which means the bonds' prices would fall about 3.8% if interest rates rose one percentage point. The weighted average yield is 4.06%.

One bond was downgraded. S&P lowered Arbuckle Gas Transmission, the 4.900% note due March 15, 2030, from A- to BBB+ on August 19, with a stable outlook. It is worth \$101,164, or 7.4% of fixed income, and is the only holding rated below A-. The policy allows up to 10% and lets a downgraded bond be kept while its limits are met, which they are.

The \$75,000 Treasury note that matured August 31 was reinvested in a Treasury note due August 31, 2031.

#### 6. Operating reserve

| **Holding**                                   | **Matures** | **Market value** | **Yield** |
|-----------------------------------------------|-------------|------------------|-----------|
| Great Basin Government Money Market Fund      | Daily       | \$96,823         | 3.58%     |
| US Treasury Bill 11/12/2026                   | 11/12/2026  | \$99,574         | 3.63%     |
| CD Bluestem National Bank 4.150% 12/15/2026   | 12/15/2026  | \$100,067        | 4.15%     |
| US Treasury Bill 02/11/2027                   | 02/11/2027  | \$73,988         | 3.72%     |
| CD Osage Hills Savings Bank 4.050% 03/16/2027 | 03/16/2027  | \$100,109        | 4.05%     |
| CD Tallgrass Community Bank 3.950% 06/15/2027 | 06/15/2027  | \$100,081        | 3.95%     |
| US Treasury Note 3.500% 01/31/2028            | 01/31/2028  | \$99,703         | 3.73%     |
| **Total / weighted average**                  |             | **\$670,346**    | **3.84%** |

Expenses are now budgeted at \$1,104,000 for 2026, or \$92,000 a month. The Board raised the budget from \$1,068,000 on August 18. At the new level the reserve covers 7.3 months. \$296,464 is in cash or matures within 90 days, against the policy minimum of two months of expenses (\$184,000). Weighted average maturity is 5.5 months. Each CD is at a different bank and within the \$250,000 FDIC limit.

#### 7. Endowment spending

| **2026 distribution**                                                            | **Amount** |
|----------------------------------------------------------------------------------|------------|
| Authorized for 2026 (4.0% of the 12-quarter average value at September 30, 2025) | \$124,900  |
| Paid January 15, April 15 and July 15                                            | \$93,675   |
| Remaining at September 30: October 15 installment                                | \$31,225   |

| **2027 distribution**                                                     | **Amount**    |
|---------------------------------------------------------------------------|---------------|
| Average of 12 quarter-end values, December 31, 2023 to September 30, 2026 | \$3,445,725   |
| 4.0% of the average                                                       | \$137,829     |
| **Distribution for 2027, rounded to the nearest \$100**                   | **\$137,800** |
| **Each installment: January 15, April 15, July 15 and October 15, 2027**  | **\$34,450**  |

The 2027 distribution is \$12,900, or 10.3%, more than 2026.

#### 8. Policy checklist

| **Investment policy requirement**               | **September 30**           | **Status**  |
|-------------------------------------------------|----------------------------|-------------|
| Asset classes within range                      | US equity 45.4%, limit 45% | **Not met** |
| Fixed income duration 2.0 to 5.5 years          | 3.8 years                  | Met         |
| No more than 10% of fixed income rated below A- | 7.4%                       | Met         |
| No corporate issuer above 5% of the endowment   | Largest 2.6%               | Met         |
| No individual bond longer than 10 years         | Longest 02/15/2034         | Met         |
| Endowment cash covers the next two installments | \$189,852 vs. \$65,675     | Met         |
| Reserve at least six months of expenses         | 7.3 months                 | Met         |
| Reserve: two months of expenses within 90 days  | \$296,464 vs. \$184,000    | Met         |
| Reserve: nothing longer than 24 months          | Longest 01/31/2028         | Met         |
| Reserve: CDs within FDIC limit at each bank     | \$100,000 per bank         | Met         |

The next two installments are October 15, 2026 (\$31,225) and January 15, 2027 (\$34,450).

#### 9. Endowment holdings, September 30, 2026

| **Holding**                                            | **Quantity / par** | **Market value** | **Cost**        | **% of acct** |
|--------------------------------------------------------|--------------------|------------------|-----------------|---------------|
| Prairie Index Total US Stock Fund Inst                 | 8,114.545          | \$1,301,005      | \$736,771       | 32.6%         |
| Caprock Large Cap Dividend Fund I                      | 5,032.162          | \$328,097        | \$230,516       | 8.2%          |
| Caprock Small Company Fund I                           | 4,273.177          | \$183,106        | \$138,809       | 4.6%          |
| Prairie Index International Stock Fund Inst            | 18,768.521         | \$627,995        | \$526,361       | 15.7%         |
| US Treasury Note 4.125% 09/30/2027                     | 200,000            | \$200,844        | \$199,624       | 5.0%          |
| Federal Home Loan Bank 4.375% 06/09/2028               | 150,000            | \$151,518        | \$150,322       | 3.8%          |
| Federal Farm Credit Bank 4.250% 07/17/2029             | 150,000            | \$151,626        | \$149,910       | 3.8%          |
| Arbuckle Gas Transmission Co Sr Note 4.900% 03/15/2030 | 100,000            | \$101,164        | \$100,350       | 2.5%          |
| US Treasury Note 4.000% 07/31/2030                     | 75,000             | \$75,434         | \$75,410        | 1.9%          |
| Republic Valley Power Co First Mtg 5.100% 08/15/2031   | 100,000            | \$102,866        | \$101,020       | 2.6%          |
| US Treasury Note 3.875% 08/31/2031                     | 75,000             | \$74,930         | \$74,883        | 1.9%          |
| US Treasury Note 4.000% 02/15/2034                     | 150,000            | \$148,688        | \$146,145       | 3.7%          |
| Prairie Core Bond Fund Inst                            | 35,979.132         | \$352,236        | \$362,208       | 8.8%          |
| Great Basin Government Money Market Fund               | 189,852            | \$189,852        | \$189,852       | 4.8%          |
| **Total**                                              |                    | **\$3,989,359**  | **\$3,182,183** | **100.0%**    |

Estimated annual income from these holdings is \$105,162, or 2.6% of market value.

#### Notes and disclosures

Values come from the custodian, Great Basin Clearing, on a trade-date basis and exclude accrued interest. They may differ slightly from your custodial statements, which are the official record. Amounts are rounded to the dollar and may not add exactly.

Returns are time-weighted and net of advisory fees. Each month is calculated by the Modified Dietz method, with every contribution, distribution and transfer weighted by the share of the month remaining after the day it occurs. Monthly returns are linked. Periods longer than one year are annualized.

Securities received as gifts count as contributions at fair value on the date received. Interest and dividends are recorded when paid, net of accrued interest paid on bond purchases. Discount earned on Treasury bills is recorded as interest at maturity. Dividends reinvested in a fund are income, not contributions.

Past performance does not guarantee future results. Indexes are unmanaged, carry no fees and cannot be invested in directly. Yield and estimated income are not guarantees of future income. This report is for the Foundation's Finance Committee and is not tax or legal advice.

Turkey Creek Investment Services is a wholly owned subsidiary of Turkey Creek Bank & Trust, Enid, Oklahoma, a registered investment adviser and broker-dealer, member FINRA/SIPC. Investment products: Not FDIC Insured. No Bank Guarantee. May Lose Value.

Compliance review: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
