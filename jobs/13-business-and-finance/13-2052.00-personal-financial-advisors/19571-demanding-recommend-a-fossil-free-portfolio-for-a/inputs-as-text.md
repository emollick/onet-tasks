# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## adviser\_policy\_manual\_section\_7.pdf

[Open the file](inputs/adviser_policy_manual_section_7.pdf) · PDF, 37 KB

```
--- page 1 of 2 ---
Dunmore Pell Wealth Advisers LLC  |  Internal use
Page 1
Adviser Policy Manual
Section 7: Sustainable and environmental mandates
Dunmore Pell Wealth Advisers LLC | Owner: Dakota Carroll, Chief Compliance Officer | Version 4.2, effective January 5, 2026 | Replaces version 4.1
7.1 Purpose
This section applies whenever a client asks for a portfolio to reflect environmental or other values. It adds to sections
2 (suitability and best interest), 4 (conflicts) and 5 (trading). It does not replace them.
7.2 What may be recommended
(a) Pooled investments must be on the current Sustainable and Environmental Approved List or the Core List, with
status Approved. Watch positions may be held but not bought.
(b) Any pooled investment bought for a client must have at least $100 million of net assets and three years of live
history.
(c) The client's written exclusions are applied by the adviser, using fund holdings no more than 90 days old and the
firm's current issuer data. The adviser keeps the workings.
(d) Where issuer data are missing, the adviser decides how to treat the issuer and records the reason.
7.3 Limits
All limits are measured on the invested portfolio governed by the client's policy statement, after cash set aside for
spending or taxes within 12 months.
Limit
Maximum
Any one fund
20%
Thematic equity, all positions together
10%
Any one thematic equity position
6%
Any one company held directly
5% for new purchases; existing positions above
5% need a plan
A position that exceeds a limit because of market movement alone is brought back at the next scheduled rebalancing.
No exceptions to the thematic limits are granted on the basis of client enthusiasm.
7.4 Private offerings
(a) Advisers may not recommend, solicit or facilitate an investment in a private offering unless the Investment
Committee and Compliance have approved it in writing. None is currently approved in the environmental category.
(b) If a client raises an outside offering, the adviser may give a written view of whether it fits the client's plan and the
questions the client should ask, and must say that the firm has not performed due diligence on the sponsor. The
adviser may not accept compensation or referral fees.
(c) If the client proceeds on their own, the investment is recorded as held away.
7.5 Writing to clients
(a) Letters must be in plain English and must state costs, the main risks, and what the recommendation will not do.
(b) No statement about future performance may be made without a reasonable basis. Historical volatility and
drawdown may be quoted with dates.
(c) Environmental claims must be supported by the workings in the file. Do not repeat a fund manager's or a vendor's
claim as fact. State what a metric measures, and its coverage.

--- page 2 of 2 ---
Dunmore Pell Wealth Advisers LLC  |  Internal use
Page 2
(d) Recommendations are not executed until the client has approved them in writing.
7.6 Trade schedules
Every recommended trade is listed by account with symbol, action, dollar amount, share quantity, and, for taxable
sales, the tax lot. Sales use specific identification. Expected gain and tax are shown, with the rates used. Trades that
depend on a date show the earliest date.
Cash needed for withdrawals and taxes is shown as its own line.
7.7 Records
Client approval, the dated issuer file, the dated holdings file and the workings are kept for six years.
Version history
Version
Date
Change
4.0
03/11/2024
Section created
4.1
02/03/2025
Thematic equity limit lowered from 15% to 10%
4.2
01/05/2026
7.3 measurement basis clarified; 7.5(c) added
```

## data\_dictionary.txt

[Open the file](inputs/data_dictionary.txt) · text, 3 KB

```
DATA DICTIONARY - Q2 2026 environmental data
Dunmore Pell Wealth Advisers, Investment Research (S. Oliver)          rev. 2026-06-12

FILE 1  fund_holdings_2026Q2.csv     full holdings, 27 funds
----------------------------------------------------------------------
fund_ticker             ticker on the approved list or core list
as_of_date              holdings date
line                    line number, largest first
security_name           name as reported by the fund
issuer_id               key to file 2 (blank for cash, funds and swaps)
asset_type              EQ common stock | CORP corporate bond | MUNI municipal bond |
                        GOVT government, agency, supranational, insured deposit |
                        FUND another fund | TRS total return swap | CASH
coupon, maturity        bonds only
bond_label              label given by the issuer at issue:
                        GREEN  = green bond
                        SOCIAL = social bond
                        SLB    = sustainability-linked bond
market_value_pct        % of fund net assets at market value (sums to 100)
notional_exposure_pct   % of fund net assets by economic exposure. Same as market value
                        except for swaps, where it is the notional amount.

Crestline index ETFs replicate their indexes; use the ETF holdings for the index.

FILE 2  issuer_environmental_data_2026Q2.csv     562 issuers
----------------------------------------------------------------------
issuer_id, issuer_name, ticker
ultimate_parent_id      issuer_id of the controlling parent, where there is one
country, sector, sub_industry
revenue_usd_m           last fiscal year, US$ millions
rev_..._pct             % of revenue from the activity named
coal_gen_pct            % of electricity generated from coal (utilities only)
gas_gen_pct             % of electricity generated from natural gas (utilities only)
renewables_grid_capex_pct   % of last-year capital spending on renewables, storage, grid
green_revenue_pct       % of revenue from environmental products and services
                        (renewables, storage, grid, efficiency, water, recycling)
deforestation_risk      Low / Medium / High (uncertified forest-risk commodities)
scope1_2_tco2e          direct and purchased-energy emissions, tonnes CO2e
scope3_tco2e            value chain emissions, tonnes CO2e (mostly vendor estimates)
emissions_basis         Reported / Estimated

The vendor researches operating companies. Finance subsidiaries, municipal, sovereign
and securitized issuers are listed so the key joins, but have not been researched and
their data fields are blank.

CARBON INTENSITY
----------------------------------------------------------------------
Issuer intensity = scope1_2_tco2e / revenue_usd_m  (tonnes CO2e per $1M revenue).
Weighted average carbon intensity (WACI) = sum of weight x intensity, divided by the
sum of weights that have data. Always show the share of the portfolio covered.
```

## file\_note\_rogers\_begay\_2026-06-03.docx

[Open the file](inputs/file_note_rogers_begay_2026-06-03.docx) · Word document, 38 KB

Present: Sophia Rogers, Elijah Begay (by video until 5:40), Igor Lucas. 38th St office, 5:05 to 6:10 pm. Written up June 4. I am on leave from June 12 to July 6; Sophia has been told the work will be picked up in my absence.

#### Background

- Sophia (54) is chief operating officer of a hospital network; Elijah (57) teaches statistics. Manhattan residents, file jointly. No debt apart from the co-op loan. Emergency fund is at their bank and is not our concern.

- They have read the preferences document again and stand by it. Sophia: "I do not want to find out in a year that the green fund owns a pipeline."

#### Money coming out

- They are in contract on a house in Ulster County. They need \$180,000 from the joint account at closing, set for October 14. Not negotiable.

- Pledge to the Wallkill Ridge Conservancy (a public charity; land protection in the Shawangunks): \$60,000 a year for three years, due September 30 in 2026, 2027 and 2028. They plan to write the first check from the joint account in September. The Conservancy's pledge packet gives check, wire and DTC instructions.

#### Tax

- Sophia will accept up to \$65,000 of 2026 tax, federal, state and city together, from making the change. "Not a dollar more, we are buying a house." Any bill gets set aside from sale proceeds now. If the cap means something is left over at year end, she wants to see what, why, and what it would cost to finish.

- They would consider a similar amount in 2027 but have not decided.

- Joyce is sending the projection.

#### Holdings

- Corrigan is the one that bothers her most. Part was bought with her first bonuses; the rest came from her uncle Otis, who worked there for 31 years and died on February 11.

- No wish to sell Aldine, Beacon Street, Merrow, Palisade or Riverrun if they pass.

- She likes the Larkfield climate leaders fund, the only one she has actually read about. Down in the joint account, up in the IRA. She would be happy to see a lot more of it in the IRA.

- Elijah noticed that the Clearbrook muni fund yields more than the Hudson one and asked why anyone would pick Hudson. He would also like green bonds "wherever they fit."

#### Otis's trust (9027)

- Sophia has been successor trustee since February. Income goes to Ngozi Larson, Otis's widow, 71, who lives in Riverdale. Ngozi told Sophia on the phone that she has no view on the green question "as long as the quarterly check covers the maintenance." Ngozi has two adult children and a grandson. Sophia is not a beneficiary.

- Sophia wants the trust done along with everything else: "Otis would have hated it, but it is my job now." Trust agreement is in the folder.

#### Solar partnership

- Sophia's business school friend Alan Nakamura has sent her a summary for a community solar fund. She thinks of it as the most direct thing she could do. Elijah is cooler. I said we would look at it. I have not read it.

#### What Elijah wants to see

- One carbon number for the portfolio before and after, worked out the same way both times, and what it does and does not tell them. He does not want to be told they have "taken cars off the road" unless it is true.

- What it costs them each year in fund fees, before and after.

IL

## fund\_holdings\_2026Q2.csv

[Open the file](inputs/fund_holdings_2026Q2.csv) · CSV table, 159 KB

| fund\_ticker | as\_of\_date | line | security\_name | issuer\_id | asset\_type | coupon | maturity | bond\_label | market\_value\_pct | notional\_exposure\_pct |
|---|---|---|---|---|---|---|---|---|---|---|
| ATLC | 2026-05-29 | 1 | Aldern Therapeutics Inc | US04351 | EQ |   |   |   | 6.394 | 6.394 |
| ATLC | 2026-05-29 | 2 | Berwyn Capital Inc | US04301 | EQ |   |   |   | 6.06 | 6.06 |
| ATLC | 2026-05-29 | 3 | Pelham Networks Inc | US04154 | EQ |   |   |   | 2.421 | 2.421 |
| ATLC | 2026-05-29 | 4 | Newbold Medical Inc | US04372 | EQ |   |   |   | 2.198 | 2.198 |
| ATLC | 2026-05-29 | 5 | Wakefield Insurance Group Inc | US04258 | EQ |   |   |   | 2.145 | 2.145 |
| ATLC | 2026-05-29 | 6 | Gateshead Devices Inc | US04225 | EQ |   |   |   | 2.101 | 2.101 |
| ATLC | 2026-05-29 | 7 | Hallam Media Inc | US04657 | EQ |   |   |   | 2.039 | 2.039 |
| ATLC | 2026-05-29 | 8 | Sherwin Insurance Group Inc | US04283 | EQ |   |   |   | 1.835 | 1.835 |
| ATLC | 2026-05-29 | 9 | Pembury Data Inc | US04153 | EQ |   |   |   | 1.832 | 1.832 |
| ATLC | 2026-05-29 | 10 | Delafield Systems Inc | US04148 | EQ |   |   |   | 1.715 | 1.715 |
| ATLC | 2026-05-29 | 11 | Marbury Biosciences Inc | US04419 | EQ |   |   |   | 1.626 | 1.626 |
| ATLC | 2026-05-29 | 12 | Kingsley Diagnostics Inc | US04401 | EQ |   |   |   | 1.601 | 1.601 |
| ATLC | 2026-05-29 | 13 | Wareham Financial Inc | US04302 | EQ |   |   |   | 1.575 | 1.575 |
| ATLC | 2026-05-29 | 14 | Netherby Interactive Inc | US04664 | EQ |   |   |   | 1.563 | 1.563 |
| ATLC | 2026-05-29 | 15 | Galloway Software Inc | US04167 | EQ |   |   |   | 1.548 | 1.548 |
| ATLC | 2026-05-29 | 16 | Somerset Devices Inc | US04142 | EQ |   |   |   | 1.536 | 1.536 |
| ATLC | 2026-05-29 | 17 | Dunmere Therapeutics Inc | US04344 | EQ |   |   |   | 1.522 | 1.522 |
| ATLC | 2026-05-29 | 18 | Cash &amp; other |   | CASH |   |   |   | 1.4 | 1.4 |
| ATLC | 2026-05-29 | 19 | Danforth Retail Group Inc | US04506 | EQ |   |   |   | 1.374 | 1.374 |
| ATLC | 2026-05-29 | 20 | Fenmore Petroleum | US04894 | EQ |   |   |   | 1.32 | 1.32 |
| ATLC | 2026-05-29 | 21 | Emsworth Capital Inc | US04266 | EQ |   |   |   | 1.284 | 1.284 |
| ATLC | 2026-05-29 | 22 | Verplanck Media Inc | US04685 | EQ |   |   |   | 1.193 | 1.193 |
| ATLC | 2026-05-29 | 23 | Ashcombe Data Inc | US04199 | EQ |   |   |   | 1.185 | 1.185 |
| ATLC | 2026-05-29 | 24 | Kirkwall Capital Inc | US04249 | EQ |   |   |   | 1.183 | 1.183 |
| ATLC | 2026-05-29 | 25 | Baldric Apparel Inc | US04438 | EQ |   |   |   | 1.165 | 1.165 |
| ATLC | 2026-05-29 | 26 | Aldern Financial Inc | US04321 | EQ |   |   |   | 1.143 | 1.143 |
| ATLC | 2026-05-29 | 27 | Newbold Financial Inc | US04292 | EQ |   |   |   | 1.113 | 1.113 |
| ATLC | 2026-05-29 | 28 | Bexfield Capital Inc | US04327 | EQ |   |   |   | 1.048 | 1.048 |
| ATLC | 2026-05-29 | 29 | Kingsley Biosciences Inc | US04387 | EQ |   |   |   | 1.029 | 1.029 |
| ATLC | 2026-05-29 | 30 | Marlowe Medical Inc | US04342 | EQ |   |   |   | 1.027 | 1.027 |
| ATLC | 2026-05-29 | 31 | Stratton Diagnostics Inc | US04382 | EQ |   |   |   | 1.027 | 1.027 |
| ATLC | 2026-05-29 | 32 | Copley Interactive Inc | US04676 | EQ |   |   |   | 1.011 | 1.011 |
| ATLC | 2026-05-29 | 33 | Tarrant Semiconductor Inc | US04132 | EQ |   |   |   | 1.006 | 1.006 |
| ATLC | 2026-05-29 | 34 | Thornbury Networks Inc | US04233 | EQ |   |   |   | 0.992 | 0.992 |
| ATLC | 2026-05-29 | 35 | Haverill Diagnostics Inc | US04385 | EQ |   |   |   | 0.946 | 0.946 |
| ATLC | 2026-05-29 | 36 | Bracken Insurance Group Inc | US04239 | EQ |   |   |   | 0.895 | 0.895 |
| ATLC | 2026-05-29 | 37 | Skene Apparel Inc | US04492 | EQ |   |   |   | 0.892 | 0.892 |
| ATLC | 2026-05-29 | 38 | Islip Health Inc | US04406 | EQ |   |   |   | 0.872 | 0.872 |
| ATLC | 2026-05-29 | 39 | Torrance Therapeutics Inc | US04364 | EQ |   |   |   | 0.866 | 0.866 |
| ATLC | 2026-05-29 | 40 | Walcott Financial Inc | US04243 | EQ |   |   |   | 0.86 | 0.86 |
| ATLC | 2026-05-29 | 41 | Severn Storage Inc | US04810 | EQ |   |   |   | 0.825 | 0.825 |
| ATLC | 2026-05-29 | 42 | Huxley Recycling Inc | US04851 | EQ |   |   |   | 0.825 | 0.825 |
| ATLC | 2026-05-29 | 43 | Ramsey Therapeutics Inc | US04391 | EQ |   |   |   | 0.755 | 0.755 |
| ATLC | 2026-05-29 | 44 | Hollis Devices Inc | US04188 | EQ |   |   |   | 0.711 | 0.711 |
| ATLC | 2026-05-29 | 45 | Hazelton Media Inc | US04672 | EQ |   |   |   | 0.69 | 0.69 |
| ATLC | 2026-05-29 | 46 | Garrick Insurance Group Inc | US04319 | EQ |   |   |   | 0.658 | 0.658 |
| ATLC | 2026-05-29 | 47 | Claverack Media Inc | US04695 | EQ |   |   |   | 0.65 | 0.65 |
| ATLC | 2026-05-29 | 48 | Sandwick Software Inc | US04159 | EQ |   |   |   | 0.65 | 0.65 |
| ATLC | 2026-05-29 | 49 | Fairhaven Assurance Inc | US04286 | EQ |   |   |   | 0.64 | 0.64 |
| ATLC | 2026-05-29 | 50 | Chadbourn Aerospace Inc | US04582 | EQ |   |   |   | 0.606 | 0.606 |
| ATLC | 2026-05-29 | 51 | Lorimer Assurance Inc | US04331 | EQ |   |   |   | 0.603 | 0.603 |
| ATLC | 2026-05-29 | 52 | Dalmore Semiconductor Inc | US04218 | EQ |   |   |   | 0.6 | 0.6 |
| ATLC | 2026-05-29 | 53 | Saltaire Semiconductor Inc | US04136 | EQ |   |   |   | 0.574 | 0.574 |
| ATLC | 2026-05-29 | 54 | Woodbury Bancorp Inc | US04325 | EQ |   |   |   | 0.56 | 0.56 |
| ATLC | 2026-05-29 | 55 | Tilden Interactive Inc | US04662 | EQ |   |   |   | 0.556 | 0.556 |
| ATLC | 2026-05-29 | 56 | Wickham Aerospace Inc | US04602 | EQ |   |   |   | 0.547 | 0.547 |
| ATLC | 2026-05-29 | 57 | Kirkwall Software Inc | US04184 | EQ |   |   |   | 0.543 | 0.543 |
| ATLC | 2026-05-29 | 58 | Thaxter Insurance Group Inc | US04291 | EQ |   |   |   | 0.528 | 0.528 |
| ATLC | 2026-05-29 | 59 | Langdon Therapeutics Inc | US04370 | EQ |   |   |   | 0.524 | 0.524 |

… (2,231 more rows in the original file)

## fund\_sheets\_2026Q2.pdf

[Open the file](inputs/fund_sheets_2026Q2.pdf) · PDF, 99 KB

```
--- page 1 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 1
Sustainable & Environmental Approved List
Fund sheets, Q2 2026
Compiled by Investment Research, Dunmore Pell Wealth Advisers LLC. Text is condensed from each prospectus and
the manager's published fact sheet. Portfolio data as of May 29, 2026 (LCGM: June 5). Performance is annualized
through May 29, 2026, net of fund expenses; past performance does not predict future results.
Ticker
Fund
Category
LGCLX
Larkfield Global Climate Leaders Fund (Inst)
Global equity
LGCE
Larkfield Global Climate Leaders Fund - ETF Shares
Global equity
FWFF
Fenwick Global Fossil-Free Index ETF
Global equity
KSFX
Keystone US Reserve-Free 500 ETF
US large cap equity
ATLC
Atlas US Climate Transition ETF
US large cap equity
HRZN
Horizon Low Carbon Leaders Enhanced ETF
US large cap equity
BRVA
Bravura US Sustainable Core Fund (Inst)
US large cap equity
JUCC
Juniper US Climate Core ETF
US large cap equity
OSPX
Osprey International Low-Carbon ETF
International equity
CALD
Calder Developed ex-US Green Select Fund (I)
International equity
TWCP
Tidewater Clean Power ETF
Clean energy equity
GWEF
Greenway Efficiency & Water Fund (I)
Resource efficiency equity
SOLX
Solstice Pure Solar ETF
Clean energy equity
ZGWS
Zephyr Global Wind & Solar ETF
Clean energy equity
ECOI
Ecoplex Environmental Innovators Fund (Inst)
Environmental equity
CTRN
Canton Transition Metals & Materials ETF
Transition materials equity
BWRP
Brightwater Renewable Partners LP (units)
Renewable infrastructure
NYGM
Hudson Green New York Municipal Fund (I)
Municipal bond - New York
NATG
Clearbrook National Sustainable Municipal Fund (I)
Municipal bond - National
GBTX
Alder Green & Sustainable Bond Fund (I)
Taxable bond - Core
MSGB
Meridian Global Green Bond ETF
Taxable bond - Global green
SUCB
Stonecroft Sustainable Core Bond Fund (Inst)
Taxable bond - Core
ECSB
Evergreen Climate Short Duration Bond Fund (I)
Taxable bond - Short
VERD
Verdant Balanced Growth Allocation Fund (A)
Allocation 60/40
LCGM
Liberty Community Impact Government Money Market
Cash

--- page 2 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 2
Larkfield Global Climate Leaders Fund (Inst)
LGCLX | Mutual fund | Global equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.44%
$2,140M
2017-04-03
1.30%
-
16.9%
-27.4%
Strategy and screens
Excludes companies with fossil fuel reserves, fossil fuel production or processing, pipelines, oilfield services, and
utilities generating more than 10% of power from coal.
Features
Income dividends and any capital gains are paid quarterly; the next distribution is to holders of record June 25, 2026,
payable June 26, 2026. Minimum $50,000 (waived for adviser platforms).
What the manager says
1 in 3 companies 'climate leaders'.
Annualized total return
1 year
3 years
5 years
14.2%
11.9%
10.4%
By sector, % of market value
Industrials
21.0%
Information Technology
15.2%
Materials
13.6%
Financials
13.3%
Health Care
8.9%
Consumer Staples
6.6%
Utilities
6.5%
Consumer Discretionary
6.5%
Ten largest positions
Name
Type
% of market
value
Oswego Insurance Group Inc
EQ
5.53
Pembury Packaging Inc
EQ
4.91
Ekberg Diagnostics plc
EQ
3.73
Shikoku Wind Systems SA
EQ
3.67
Penrose Renewables Inc
EQ
3.57
Lyndon Chemicals Inc
EQ
3.38
Bexfield Software Inc
EQ
3.21
Arnaud Machinery plc
EQ
3.17
Woodbury Bancorp Inc
EQ
3.11
Zuider Interactive NV
EQ
2.31

--- page 3 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 3
Larkfield Global Climate Leaders Fund - ETF Shares
LGCE | ETF share class | Global equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.39%
$610M
2022-10-11
1.35%
-
16.9%
-27.4%
Strategy and screens
ETF Shares are a separate class of Larkfield Global Climate Leaders Fund and represent an interest in the same
portfolio of securities as the Institutional class.
Features
ETF Shares trade intraday. Institutional shares may be converted to ETF Shares of equal value without recognition of
gain or loss.
What the manager says
1 in 3 companies 'climate leaders'.
Annualized total return
1 year
3 years
5 years
14.7%
11.9%
n/a
By sector, % of market value
Industrials
21.0%
Information Technology
15.2%
Materials
13.6%
Financials
13.3%
Health Care
8.9%
Consumer Staples
6.6%
Utilities
6.5%
Consumer Discretionary
6.5%
Ten largest positions
Name
Type
% of market
value
Oswego Insurance Group Inc
EQ
5.53
Pembury Packaging Inc
EQ
4.91
Ekberg Diagnostics plc
EQ
3.73
Shikoku Wind Systems SA
EQ
3.67
Penrose Renewables Inc
EQ
3.57
Lyndon Chemicals Inc
EQ
3.38
Bexfield Software Inc
EQ
3.21
Arnaud Machinery plc
EQ
3.17
Woodbury Bancorp Inc
EQ
3.11
Zuider Interactive NV
EQ
2.31

--- page 4 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 4
Fenwick Global Fossil-Free Index ETF
FWFF | ETF | Global equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.19%
$3,980M
2016-09-20
1.60%
-
16.2%
-26.0%
Strategy and screens
Tracks the Fenwick Global ex-Fossil Index, which removes owners of fossil fuel reserves and companies deriving
material revenue from extraction, transport, refining or combustion of fossil fuels.
Features
Full replication. Distributions semiannual (June, December). No derivatives other than currency forwards.
Annualized total return
1 year
3 years
5 years
12.8%
10.0%
9.7%
By sector, % of market value
Industrials
18.7%
Financials
18.1%
Consumer Discretionary
16.7%
Health Care
13.7%
Information Technology
9.8%
Materials
7.0%
Consumer Staples
6.3%
Communication Services
3.4%
Ten largest positions
Name
Type
% of market
value
Ramsey Biosciences Inc
EQ
2.73
Trondelag Industries AG
EQ
2.71
Newbold Financial Inc
EQ
2.22
Rosslyn Health Inc
EQ
2.13
Arbor-Hale Brands Inc
EQ
2.10
Mercier Metals Co Ltd
EQ
1.89
Torrance Therapeutics Inc
EQ
1.82
Marchetti Brands AB
EQ
1.61
Walcott Financial Inc
EQ
1.55
Inoue Grocers AB
EQ
1.54

--- page 5 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 5
Keystone US Reserve-Free 500 ETF
KSFX | ETF | US large cap equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.14%
$6,720M
2015-12-08
1.20%
-
16.8%
-25.1%
Strategy and screens
Tracks a 500-stock US index after removing every company that owns proved or probable coal, oil or natural gas
reserves.
Features
The fund's marketing name is 'Fossil Fuel Reserve-Free'. Quarterly distributions.
Annualized total return
1 year
3 years
5 years
12.1%
12.0%
10.8%
By sector, % of market value
Health Care
20.2%
Information Technology
16.3%
Consumer Discretionary
13.1%
Financials
11.1%
Communication Services
9.3%
Consumer Staples
8.5%
Industrials
8.1%
Utilities
3.8%
Ten largest positions
Name
Type
% of market
value
Thaxter Diagnostics Inc
EQ
3.92
Marlowe Interactive Inc
EQ
3.49
Marlowe Medical Inc
EQ
3.34
Galloway Medical Inc
EQ
1.89
Torrance Therapeutics Inc
EQ
1.87
Newbold Retail Group Inc
EQ
1.80
Somerset Devices Inc
EQ
1.74
Leighton Interactive Inc
EQ
1.72
Hollis Devices Inc
EQ
1.69
Castine Brands Inc
EQ
1.66

--- page 6 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 6
Atlas US Climate Transition ETF
ATLC | ETF | US large cap equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.16%
$4,410M
2019-05-14
1.10%
-
17.4%
-26.2%
Strategy and screens
Optimized to hold weighted average carbon intensity at least 60% below the parent index, with further reduction of
7% a year. All sectors remain eligible.
Features
Lowest reported carbon intensity in its category in the manager's 2025 comparison.
Annualized total return
1 year
3 years
5 years
12.9%
11.4%
9.1%
By sector, % of market value
Financials
25.5%
Information Technology
24.1%
Health Care
24.0%
Communication Services
10.0%
Industrials
6.3%
Consumer Discretionary
5.8%
Energy
2.9%
Cash & other
1.4%
Ten largest positions
Name
Type
% of market
value
Aldern Therapeutics Inc
EQ
6.39
Berwyn Capital Inc
EQ
6.06
Pelham Networks Inc
EQ
2.42
Newbold Medical Inc
EQ
2.20
Wakefield Insurance Group Inc
EQ
2.15
Gateshead Devices Inc
EQ
2.10
Hallam Media Inc
EQ
2.04
Sherwin Insurance Group Inc
EQ
1.83
Pembury Data Inc
EQ
1.83
Delafield Systems Inc
EQ
1.72

--- page 7 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 7
Horizon Low Carbon Leaders Enhanced ETF
HRZN | ETF | US large cap equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.21%
$1,890M
2018-03-06
2.00%
-
17.0%
-25.6%
Strategy and screens
The fund will not purchase shares of any company classified in the energy or utilities sectors, or any company on the
sub-adviser's fossil exclusion list.
Features
To keep fully invested while earning income on collateral, the fund may obtain up to 30% of its equity exposure
through total return swaps on broad-market indexes.
Annualized total return
1 year
3 years
5 years
12.2%
11.7%
8.5%
By sector, % of market value
Government
27.9%
Financials
17.4%
Information Technology
17.0%
Health Care
13.1%
Industrials
11.6%
Consumer Discretionary
6.8%
Communication Services
4.0%
Cash & other
1.4%
Ten largest positions
Name
Type
% of market
value
U.S. Treasury bill collateral
GOVT
27.90
Maybrook Software Inc
EQ
3.31
Sherwin Insurance Group Inc
EQ
2.20
Langdon Therapeutics Inc
EQ
2.02
Netherby Interactive Inc
EQ
1.83
Severn Therapeutics Inc
EQ
1.81
Brodhead Data Inc
EQ
1.79
Cotswell Insurance Group Inc
EQ
1.74
Selkirk Insurance Group Inc
EQ
1.69
Selkirk Health Inc
EQ
1.58

--- page 8 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 8
Bravura US Sustainable Core Fund (Inst)
BRVA | Mutual fund | US large cap equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.58%
$920M
2013-02-12
1.20%
-
15.9%
-23.9%
Strategy and screens
Excludes energy-sector companies and coal-burning utilities, and favors companies with above-average sustainability
ratings within each remaining sector.
Features
Active. 50-75 holdings. Capital gains, if any, distributed in December.
Annualized total return
1 year
3 years
5 years
13.0%
10.8%
10.9%
By sector, % of market value
Financials
18.8%
Health Care
18.2%
Information Technology
17.0%
Consumer Discretionary
13.1%
Industrials
12.1%
Consumer Staples
9.7%
Real Estate
6.2%
Cash & other
1.8%
Ten largest positions
Name
Type
% of market
value
Wareham Financial Inc
EQ
6.40
Foxcroft Diagnostics Inc
EQ
6.40
Arbor-Hale Brands Inc
EQ
6.40
Grantham Systems Inc
EQ
5.86
Palisade Controls Inc
EQ
3.63
Greyfield Networks Inc
EQ
3.15
Staveley Realty Trust Inc
EQ
3.04
Islip Health Inc
EQ
2.91
Gateshead Devices Inc
EQ
2.44
Ramsey Therapeutics Inc
EQ
2.34

--- page 9 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 9
Juniper US Climate Core ETF
JUCC | ETF | US large cap equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.13%
$2,870M
2018-10-02
1.20%
-
16.5%
-25.0%
Strategy and screens
Excludes producers, transporters, refiners and distributors of fossil fuels, oilfield services companies (revenue over
5% from any one activity) and fossil-fired utilities; overweights companies with environmental revenue.
Features
Sampling index fund. No swaps or futures. Quarterly distributions.
Annualized total return
1 year
3 years
5 years
10.6%
10.4%
10.6%
By sector, % of market value
Industrials
17.0%
Information Technology
16.0%
Health Care
13.9%
Financials
13.0%
Consumer Discretionary
12.4%
Consumer Staples
11.4%
Communication Services
5.2%
Real Estate
4.1%
Ten largest positions
Name
Type
% of market
value
Haverill Bancorp Inc
EQ
4.10
Stratton Diagnostics Inc
EQ
3.16
Castine Brands Inc
EQ
2.90
Ramsey Household Products Inc
EQ
2.80
Culver Networks Inc
EQ
2.42
Heathrow Controls Inc
EQ
2.10
Ruskin Semiconductor Inc
EQ
1.91
Newbold Medical Inc
EQ
1.79
Hazelton Media Inc
EQ
1.78
Saltaire Semiconductor Inc
EQ
1.74

--- page 10 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 10
Osprey International Low-Carbon ETF
OSPX | ETF | International equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.24%
$1,560M
2017-11-07
2.70%
-
16.8%
-27.9%
Strategy and screens
Developed ex-US index fund. Excludes fossil fuel production, transport, refining and services, and utilities above 10%
coal-fired generation.
Features
Foreign tax credits are passed through on Form 1099-DIV.
Annualized total return
1 year
3 years
5 years
11.6%
11.9%
8.8%
By sector, % of market value
Industrials
24.1%
Financials
15.2%
Consumer Discretionary
13.7%
Consumer Staples
11.5%
Health Care
10.0%
Information Technology
8.4%
Communication Services
5.8%
Materials
4.7%
Ten largest positions
Name
Type
% of market
value
Perth Foods AG
EQ
6.39
Trondelag Bancorp plc
EQ
4.47
Trondelag Aerospace NV
EQ
3.97
Ekberg Semiconductor Co Ltd
EQ
3.30
Zuider Interactive NV
EQ
2.89
Bergen Medical AG
EQ
2.74
Nagano Assurance Co Ltd
EQ
2.53
Bandol Chemicals plc
EQ
2.27
Lofoten Brands NV
EQ
2.27
Valette Retail Group AG
EQ
2.26

--- page 11 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 11
Calder Developed ex-US Green Select Fund (I)
CALD | Mutual fund | International equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.71%
$540M
2014-06-17
2.20%
-
17.5%
-30.2%
Strategy and screens
Invests in non-US companies with credible transition plans, as judged by the manager. No companies whose primary
business is oil and gas.
Features
Active. 2% redemption fee on shares held under 60 days.
Annualized total return
1 year
3 years
5 years
13.1%
12.7%
9.0%
By sector, % of market value
Industrials
23.9%
Materials
13.5%
Financials
11.7%
Information Technology
10.1%
Consumer Staples
9.8%
Consumer Discretionary
7.8%
Communication Services
6.6%
Utilities
6.4%
Ten largest positions
Name
Type
% of market
value
Minato Metals SA
EQ
6.27
Rossi Software AB
EQ
5.62
Vasa Household Products NV
EQ
5.49
Perth Communications AG
EQ
3.49
Bergen Assurance AG
EQ
3.08
Arendal Packaging NV
EQ
2.93
Sundby Machinery AG
EQ
2.92
Kaneda Packaging plc
EQ
2.84
Drammen Controls AG
EQ
2.78
Amano Grid Technologies SA
EQ
2.05

--- page 12 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 12
Tidewater Clean Power ETF
TWCP | ETF | Clean energy equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.46%
$1,730M
2010-07-13
1.20%
-
31.8%
-61.5%
Strategy and screens
Invests in companies whose principal business is renewable generation, storage, grid equipment or the development
of renewable power.
Features
About 30 holdings. Non-diversified.
What the manager says
100% 'clean power value chain'.
Annualized total return
1 year
3 years
5 years
5.7%
5.0%
-0.5%
By sector, % of market value
Industrials
55.5%
Utilities
43.4%
Cash & other
1.1%
Ten largest positions
Name
Type
% of market
value
Prairie Crest Energy Inc
EQ
6.80
Weser Wind Systems SA
EQ
6.40
Trondelag Storage SA
EQ
6.40
Orsini Renewables AG
EQ
6.40
Vasa Renewables AG
EQ
5.93
Nordhavn Energi A/S
EQ
5.40
Ravenel Electric Mobility Inc
EQ
5.37
Brandt Electric SA
EQ
5.36
Fujisawa Solar AG
EQ
5.10
Hazelton Storage Inc
EQ
4.08

--- page 13 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 13
Greenway Efficiency & Water Fund (I)
GWEF | Mutual fund | Resource efficiency equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.62%
$1,180M
2012-01-24
1.00%
-
18.9%
-29.7%
Strategy and screens
Building efficiency, water treatment, recycling and supporting industrial technologies. Excludes companies with more
than 5% of revenue from fossil fuels.
Features
Active. 40-50 holdings.
What the manager says
93% 'in environmental markets'.
Annualized total return
1 year
3 years
5 years
6.9%
5.0%
-1.4%
By sector, % of market value
Industrials
92.5%
Information Technology
5.6%
Cash & other
1.9%
Ten largest positions
Name
Type
% of market
value
Huxley Recycling Inc
EQ
6.40
Holmwood Grid Technologies Inc
EQ
6.40
Claverack Grid Technologies Inc
EQ
6.40
Mercier Heat Pump A/S
EQ
6.40
Dalmore Recycling Inc
EQ
6.40
Templeton Industries Inc
EQ
6.40
Verplanck Logistics Inc
EQ
4.71
Wickham Aerospace Inc
EQ
4.30
Zeller Controls Inc
EQ
3.97
Uchida Recycling plc
EQ
3.16

--- page 14 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 14
Solstice Pure Solar ETF
SOLX | ETF | Clean energy equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.69%
$38M
2023-11-15
0.30%
-
42.6%
-68.0%
Strategy and screens
Companies earning at least half of revenue from solar equipment, storage or development.
Features
Average daily volume below 25,000 shares. Performance before inception is that of the index.
What the manager says
100% 'solar'.
Annualized total return
1 year
3 years
5 years
4.5%
n/a
n/a
By sector, % of market value
Industrials
67.4%
Utilities
31.2%
Cash & other
1.4%
Ten largest positions
Name
Type
% of market
value
Orsini Renewables AG
EQ
9.28
Toledo Solar A/S
EQ
9.28
Hazelton Storage Inc
EQ
9.28
Ravenel Electric Mobility Inc
EQ
9.28
Graz Storage plc
EQ
8.56
Halcott Solar Inc
EQ
8.40
Penrose Renewables Inc
EQ
7.83
Kobold Renewables SA
EQ
5.59
Merriam Renewables Inc
EQ
5.11
Trondelag Storage SA
EQ
4.64

--- page 15 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 15
Zephyr Global Wind & Solar ETF
ZGWS | ETF | Clean energy equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.35%
$1,240M
2016-05-10
1.90%
-
29.4%
-57.2%
Strategy and screens
Pure-play owners, operators and suppliers of wind and solar generation, judged on each company's own revenue.
Features
Includes listed renewable yield companies.
What the manager says
100% 'pure-play renewables'.
Annualized total return
1 year
3 years
5 years
5.7%
5.0%
-0.5%
By sector, % of market value
Industrials
70.3%
Utilities
28.6%
Cash & other
1.1%
Ten largest positions
Name
Type
% of market
value
Lindgren Storage AG
EQ
6.40
Claverack Storage Inc
EQ
6.40
Rossi Solar A/S
EQ
6.40
Denholm Wind Systems Inc
EQ
5.83
Toledo Solar A/S
EQ
5.34
Valette Electric Mobility A/S
EQ
5.34
Trestle Wind & Solar Yield Inc
EQ
5.10
Romney Electric Corp
EQ
4.59
Arroyo Clean Infrastructure Inc
EQ
4.03
Ledyard Wind Systems Inc
EQ
3.90

--- page 16 of 26 ---
Dunmore Pell Wealth Advisers LLC  |  For adviser use with clients  |  Source: fund prospectuses and manager fact sheets
Page 16
Ecoplex Environmental Innovators Fund (Inst)
ECOI | Mutual fund | Environmental equity
Expense ratio
Net assets
Inception
Dividend yield
Duration
3-yr volatility
Worst fall
2021-24
0.85%
$760M
2011-09-08
0.70%
-
20.2%
-31.1%
Strategy and screens
At least 80% of holdings must disclose a product or service with an environmental benefit. Fossil fuel producers are
excluded.
Features

… (the rest is in the original file)
```

## harborview\_positions\_lots\_20260612.xlsx

[Open the file](inputs/harborview_positions_lots_20260612.xlsx) · Excel workbook, 28 KB

**Sheet: Accounts**

| Harborview Custody Services - Adviser position and tax lot extract |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Adviser: Dunmore Pell Wealth Advisers LLC (G# 08-4417)    Relationship: Rogers / Begay    Prices as of close Friday 06/12/2026    Run 06/12/2026 18:05 ET |   |   |   |   |   |   |   |
| Account | Registration | Type | Securities \$ | Cash \$ | Total \$ | Opened | Adviser of record |
| JT-4471 | Sophia Rogers &amp; Elijah Begay, JTWROS | Individual taxable | 1,855,957.90 | 95214.4 | 1,951,172.27 | 2008-11-03 | I. Lucas |
| IRA-4472 | Sophia Rogers, Rollover IRA | Traditional IRA | 1,162,353.23 | 11806.2 | 1,174,159.45 | 2018-03-01 | I. Lucas |
| ROTH-4473 | Elijah Begay, Roth IRA | Roth IRA | 308587 | 2140.55 | 310728 | 2017-01-11 | I. Lucas |
| TR-9027 | Sophia Rogers, Successor Trustee, Otis Whitfield Trust dtd 03/14/2011 FBO Ngozi Larson | Trust | 782122 | 38466.9 | 820589 | 2026-04-02 | I. Lucas |
| Unpriced, pending or restricted items: none. Securities lending: not enrolled. Margin: none. |   |   |   |   |   |   |   |

**Sheet: JT-4471**

| JT-4471  Sophia Rogers &amp; Elijah Begay, JTWROS |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Open tax lots. Method: P = purchase, RI = reinvested dividend, TR = transfer in. Default disposal method on file: specific identification. |   |   |   |   |   |   |   |   |   |   |   |   |
| Symbol | Security | CUSIP | Acquired | Method | Quantity | Unit cost \$ | Cost basis \$ | Price \$ | Market value \$ | Unrealized gain/(loss) \$ | Indicated yield % | Custodian note |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2009-03-17 | P | 300 | 14.2 | 4260 | 118.4 | 35520 | 31260 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2011-08-09 | P | 250 | 31.5 | 7875 | 118.4 | 29600 | 21725 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2016-02-11 | P | 220 | 42.05 | 9251 | 118.4 | 26048 | 16797 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2016-03-10 | RI | 2.726 | 46.1 | 125.67 | 118.4 | 322.76 | 197.09 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2016-06-10 | RI | 2.291 | 47.65 | 109.17 | 118.4 | 271.25 | 162.08 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2016-09-09 | RI | 2.604 | 47.83 | 124.55 | 118.4 | 308.31 | 183.76 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2016-12-09 | RI | 2.238 | 49.69 | 111.21 | 118.4 | 264.98 | 153.77 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2017-03-09 | RI | 2.008 | 52.06 | 104.54 | 118.4 | 237.75 | 133.21 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2017-06-08 | RI | 3.168 | 52.81 | 167.3 | 118.4 | 375.09 | 207.79 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2017-09-10 | RI | 2.946 | 54.71 | 161.18 | 118.4 | 348.81 | 187.63 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2017-12-11 | RI | 3.252 | 54.99 | 178.83 | 118.4 | 385.04 | 206.21 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2018-03-12 | RI | 2.793 | 57.8 | 161.44 | 118.4 | 330.69 | 169.25 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2018-06-12 | RI | 2.708 | 58.07 | 157.25 | 118.4 | 320.63 | 163.38 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2018-09-09 | RI | 2.05 | 59.33 | 121.63 | 118.4 | 242.72 | 121.09 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2018-12-09 | RI | 3.102 | 60.31 | 187.08 | 118.4 | 367.28 | 180.2 | 4.1 |   |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2026-02-11 | TR | 820 | 97.3 | 79786 | 118.4 | 97088 | 17302 | 4.1 | Transfer in 04/08/2026 - Est. of O. Whitfield (TOD). Basis per DOD value 02/11/2026 |
| CRGN total |   |   |   |   | 1621.89 |   | 102882 |   | 192031 | 89149.5 |   |   |
| BMR | BLACKMOOR RESOURCES CORP COM | 09255R408 | 2022-06-08 | P | 2600 | 18.85 | 49010 | 12.4 | 32240 | -16770 | 0 |   |
| BMR | BLACKMOOR RESOURCES CORP COM | 09255R408 | 2023-01-19 | P | 1200 | 15.92 | 19104 | 12.4 | 14880 | -4224 | 0 |   |
| BMR total |   |   |   |   | 3800 |   | 68114 |   | 47120 | -20994 |   |   |
| TVPL | TRI-VALLEY POWER &amp; LIGHT CO COM | 89549T203 | 2012-10-04 | P | 900 | 27.1 | 24390 | 71.2 | 64080 | 39690 | 3.9 |   |
| TVPL | TRI-VALLEY POWER &amp; LIGHT CO COM | 89549T203 | 2018-05-22 | P | 600 | 41.35 | 24810 | 71.2 | 42720 | 17910 | 3.9 |   |
| TVPL total |   |   |   |   | 1500 |   | 49200 |   | 106800 | 57600 |   |   |
| SBLM | SABLE MIDSTREAM CORP COM | 78573W109 | 2013-11-12 | P | 1400 | 19.8 | 27720 | 54.6 | 76440 | 48720 | 6.1 |   |
| SBLM | SABLE MIDSTREAM CORP COM | 78573W109 | 2020-12-03 | P | 1100 | 38.25 | 42075 | 54.6 | 60060 | 17985 | 6.1 |   |
| SBLM total |   |   |   |   | 2500 |   | 69795 |   | 136500 | 66705 |   |   |
| HRWS | HARROW OILFIELD SERVICES INC COM | 41591Q100 | 2022-03-29 | P | 800 | 24.5 | 19600 | 33.9 | 27120 | 7520 | 1.4 |   |
| HRWS | HARROW OILFIELD SERVICES INC COM | 41591Q100 | 2025-08-19 | P | 1200 | 17.1 | 20520 | 33.9 | 40680 | 20160 | 1.4 |   |
| HRWS total |   |   |   |   | 2000 |   | 40120 |   | 67800 | 27680 |   |   |
| EGLT | EMPIRE GAS LIGHT CO COM | 29158B307 | 2010-06-30 | P | 1000 | 44 | 44000 | 88.3 | 88300 | 44300 | 4.4 |   |
| EGLT total |   |   |   |   | 1000 |   | 44000 |   | 88300 | 44300 |   |   |
| OSTR | OSTRANDER INDUSTRIAL TECHNOLOGIES INC COM | 68873J506 | 2017-04-18 | P | 900 | 40.1 | 36090 | 64.25 | 57825 | 21735 | 1.3 |   |
| OSTR total |   |   |   |   | 900 |   | 36090 |   | 57825 | 21735 |   |   |
| ALSW | ALDINE SOFTWARE INC COM | 00724E102 | 2015-05-06 | P | 420 | 46.9 | 19698 | 212.6 | 89292 | 69594 | 0 |   |
| ALSW | ALDINE SOFTWARE INC COM | 00724E102 | 2018-11-20 | P | 160 | 88.15 | 14104 | 212.6 | 34016 | 19912 | 0 |   |
| ALSW total |   |   |   |   | 580 |   | 33802 |   | 123308 | 89506 |   |   |
| BCNH | BEACON STREET HEALTH INC COM | 07360L208 | 2016-09-14 | P | 850 | 38.6 | 32810 | 94.15 | 80027.5 | 47217.5 | 1.1 |   |
| BCNH total |   |   |   |   | 850 |   | 32810 |   | 80027.5 | 47217.5 |   |   |
| MTFN | MERROW TRUST FINANCIAL CORP COM | 59014C301 | 2014-02-26 | P | 700 | 33.75 | 23625 | 61.8 | 43260 | 19635 | 2.6 |   |
| MTFN total |   |   |   |   | 700 |   | 23625 |   | 43260 | 19635 |   |   |
| PLTC | PALISADE CONTROLS INC COM | 69637X405 | 2019-08-15 | P | 310 | 58.2 | 18042 | 133.7 | 41447 | 23405 | 0.8 |   |
| PLTC total |   |   |   |   | 310 |   | 18042 |   | 41447 | 23405 |   |   |
| RVRC | RIVERRUN CONSUMER BRANDS INC COM | 76930D104 | 2017-10-27 | P | 500 | 51.1 | 25550 | 78.45 | 39225 | 13675 | 2.4 |   |
| RVRC total |   |   |   |   | 500 |   | 25550 |   | 39225 | 13675 |   |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2013-04-22 | P | 700 | 41.2 | 28840 | 142.6 | 99820 | 70980 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2015-09-01 | P | 450 | 52.3 | 23535 | 142.6 | 64170 | 40635 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2017-06-13 | P | 500 | 66.8 | 33400 | 142.6 | 71300 | 37900 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2019-01-08 | P | 400 | 71.05 | 28420 | 142.6 | 57040 | 28620 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2019-03-23 | RI | 7.095 | 72.67 | 515.59 | 142.6 | 1011.75 | 496.16 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2019-06-24 | RI | 3.523 | 79.2 | 279.02 | 142.6 | 502.38 | 223.36 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2019-09-22 | RI | 6.606 | 82.26 | 543.41 | 142.6 | 942.02 | 398.61 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2019-12-22 | RI | 4.081 | 84.58 | 345.17 | 142.6 | 581.95 | 236.78 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2020-03-26 | RI | 3.961 | 84.36 | 334.15 | 142.6 | 564.84 | 230.69 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2020-06-25 | RI | 6.534 | 85.26 | 557.09 | 142.6 | 931.75 | 374.66 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2020-09-22 | RI | 3.762 | 89.32 | 336.02 | 142.6 | 536.46 | 200.44 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2020-10-29 | P | 350 | 92.4 | 32340 | 142.6 | 49910 | 17570 | 1.2 |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2020-12-26 | RI | 3.712 | 91.97 | 341.39 | 142.6 | 529.33 | 187.94 | 1.2 |   |

… (48 more rows in the original file)

**Sheet: IRA-4472**

| IRA-4472  Sophia Rogers, Rollover IRA |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Open tax lots. Method: P = purchase, RI = reinvested dividend, TR = transfer in. Default disposal method on file: specific identification. |   |   |   |   |   |   |   |   |   |   |   |   |
| Symbol | Security | CUSIP | Acquired | Method | Quantity | Unit cost \$ | Cost basis \$ | Price \$ | Market value \$ | Unrealized gain/(loss) \$ | Indicated yield % | Custodian note |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2018-03-14 | P | 780 | 61.2 | 47736 | 142.6 | 111228 | 63492 | 1.2 |   |
| CTMX total |   |   |   |   | 780 |   | 47736 |   | 111228 | 63492 |   |   |
| CINX | CRESTLINE INTERNATIONAL EX-US ETF | 12650A874 | 2018-03-14 | P | 1650 | 52.4 | 86460 | 68.35 | 112778 | 26317.5 | 2.9 |   |
| CINX total |   |   |   |   | 1650 |   | 86460 |   | 112778 | 26317.5 |   |   |
| CAGG | CRESTLINE US AGGREGATE BOND ETF | 12650A809 | 2018-03-14 | P | 5200 | 104.3 | 542360 | 98.12 | 510224 | -32136 | 4.35 |   |
| CAGG | CRESTLINE US AGGREGATE BOND ETF | 12650A809 | 2022-11-02 | P | 3500 | 93.8 | 328300 | 98.12 | 343420 | 15120 | 4.35 |   |
| CAGG total |   |   |   |   | 8700 |   | 870660 |   | 853644 | -17016 |   |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2023-04-11 | P | 2510 | 27.9 | 70029 | 31.86 | 79968.6 | 9939.6 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2023-09-25 | RI | 9.037 | 28.87 | 260.9 | 31.86 | 287.92 | 27.02 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2023-12-26 | RI | 9.252 | 29.25 | 270.62 | 31.86 | 294.77 | 24.15 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2024-03-25 | RI | 15.247 | 29.56 | 450.7 | 31.86 | 485.77 | 35.07 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2024-06-26 | RI | 9.307 | 29.89 | 278.19 | 31.86 | 296.52 | 18.33 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2024-09-24 | RI | 15.279 | 29.9 | 456.84 | 31.86 | 486.79 | 29.95 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2024-12-28 | RI | 15.459 | 30.38 | 469.64 | 31.86 | 492.52 | 22.88 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2025-03-28 | RI | 15.541 | 30.45 | 473.22 | 31.86 | 495.14 | 21.92 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2025-06-28 | RI | 16.493 | 30.79 | 507.82 | 31.86 | 525.47 | 17.65 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2025-09-27 | RI | 14.065 | 31.23 | 439.25 | 31.86 | 448.11 | 8.86 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2025-12-24 | RI | 15.6 | 31.45 | 490.62 | 31.86 | 497.02 | 6.4 | 1.3 |   |
| LGCLX | LARKFIELD GLOBAL CLIMATE LEADERS FD INST | 51728G605 | 2026-03-26 | RI | 13.343 | 31.47 | 419.9 | 31.86 | 425.11 | 5.21 | 1.3 |   |
| LGCLX total |   |   |   |   | 2658.62 |   | 74546.7 |   | 84703.7 | 10157 |   |   |
| CASH | HARBORVIEW BANK SWEEP |   |   |   |   |   |   | 1 | 11806.2 |   |   |   |

**Sheet: ROTH-4473**

| ROTH-4473  Elijah Begay, Roth IRA |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Open tax lots. Method: P = purchase, RI = reinvested dividend, TR = transfer in. Default disposal method on file: specific identification. |   |   |   |   |   |   |   |   |   |   |   |   |
| Symbol | Security | CUSIP | Acquired | Method | Quantity | Unit cost \$ | Cost basis \$ | Price \$ | Market value \$ | Unrealized gain/(loss) \$ | Indicated yield % | Custodian note |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2017-01-24 | P | 1330 | 57.9 | 77007 | 142.6 | 189658 | 112651 | 1.2 |   |
| CTMX total |   |   |   |   | 1330 |   | 77007 |   | 189658 | 112651 |   |   |
| CINX | CRESTLINE INTERNATIONAL EX-US ETF | 12650A874 | 2017-01-24 | P | 1740 | 49.8 | 86652 | 68.35 | 118929 | 32277 | 2.9 |   |
| CINX total |   |   |   |   | 1740 |   | 86652 |   | 118929 | 32277 |   |   |
| CASH | HARBORVIEW BANK SWEEP |   |   |   |   |   |   | 1 | 2140.55 |   |   |   |

**Sheet: TR-9027**

| TR-9027  Sophia Rogers, Successor Trustee, Otis Whitfield Trust dtd 03/14/2011 FBO Ngozi Larson |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Open tax lots. Method: P = purchase, RI = reinvested dividend, TR = transfer in. Default disposal method on file: specific identification. |   |   |   |   |   |   |   |   |   |   |   |   |
| Symbol | Security | CUSIP | Acquired | Method | Quantity | Unit cost \$ | Cost basis \$ | Price \$ | Market value \$ | Unrealized gain/(loss) \$ | Indicated yield % | Custodian note |
| CRGN | CORRIGAN PETROLEUM CORP COM | 21987K106 | 2026-02-11 | TR | 2145 | 97.3 | 208708 | 118.4 | 253968 | 45259.5 | 4.1 | Basis per DOD value 02/11/2026 |
| CRGN total |   |   |   |   | 2145 |   | 208708 |   | 253968 | 45259.5 |   |   |
| CTMX | CRESTLINE US TOTAL MARKET ETF | 12650A882 | 2026-02-11 | TR | 1440 | 137.85 | 198504 | 142.6 | 205344 | 6840 | 1.2 | Basis per DOD value 02/11/2026 |
| CTMX total |   |   |   |   | 1440 |   | 198504 |   | 205344 | 6840 |   |   |
| CAGG | CRESTLINE US AGGREGATE BOND ETF | 12650A809 | 2026-02-11 | TR | 2750 | 97.61 | 268428 | 98.12 | 269830 | 1402.5 | 4.35 | Basis per DOD value 02/11/2026 |
| CAGG total |   |   |   |   | 2750 |   | 268428 |   | 269830 | 1402.5 |   |   |
| EGLT | EMPIRE GAS LIGHT CO COM | 29158B307 | 2026-02-11 | TR | 600 | 86.95 | 52170 | 88.3 | 52980 | 810 | 4.4 | Basis per DOD value 02/11/2026 |
| EGLT total |   |   |   |   | 600 |   | 52170 |   | 52980 | 810 |   |   |
| CASH | HARBORVIEW BANK SWEEP |   |   |   |   |   |   | 1 | 38466.9 |   |   |   |

**Sheet: Standing instructions**

| Standing instructions on file |   |   |   |   |
|---|---|---|---|---|
| Account | Symbol | Instruction | Detail | Effective |
| JT-4471 | CTMX | Dividend reinvestment | ON - next payable on or about 06/24/2026 | 2018-12-03 |
| JT-4471 | LGCLX | Dividend and cap gain reinvestment | ON - record 06/25/2026, payable 06/26/2026 | 2021-11-09 |
| JT-4471 | CRGN | Dividend reinvestment | OFF since 01/02/2019 | 2019-01-02 |
| JT-4471 | NMUN | Dividends to cash sweep | Monthly | 2021-08-17 |
| JT-4471 | All other | Dividends to cash sweep |   | 2008-11-03 |
| IRA-4472 | LGCLX | Dividend and cap gain reinvestment | ON - record 06/25/2026, payable 06/26/2026 | 2023-04-11 |
| IRA-4472 | All other | Dividends to cash sweep |   | 2018-03-01 |
| ROTH-4473 | All | Dividends to cash sweep |   | 2017-01-11 |
| TR-9027 | All | Income to income cash | Quarterly journal of net income to N. Larson checking x3308 (Jan/Apr/Jul/Oct 10th) | 2026-04-02 |

## highland\_falls\_solar\_fund\_III\_summary.pdf

[Open the file](inputs/highland_falls_solar_fund_III_summary.pdf) · PDF, 38 KB

```
--- page 1 of 4 ---
Nakamura Clean Capital LLC  |  Confidential
Page 1
Highland Falls Community Solar Fund III, LP
Own the power. Keep the credits.
Confidential investor summary, May 2026
Nakamura Clean Capital LLC, sponsor and general partner
Contact: Alan Nakamura, Managing Partner
Offered under Regulation D, Rule 506(b), to accredited investors with whom the sponsor has an existing relationship. This summary is not an offer.
The private placement memorandum and partnership agreement govern.

--- page 2 of 4 ---
Nakamura Clean Capital LLC  |  Confidential
Page 2
The opportunity
Fund III will build and own eleven community solar projects with a combined 38 MW (DC) in Orange, Ulster and
Sullivan Counties. Households and small businesses subscribe to a share of each project and receive credits on their
electric bills. The partnership collects subscription revenue for 25 years.
Term
Summary
Target raise
$24 million of limited partner equity; $11.3 million committed
Minimum
$150,000
Target return
11% to 13% net IRR, including tax benefits
Target cash yield
8.5% a year once all projects are operating
Borrowing
About 60% of project cost
Term
10 years, two one-year extensions
Transfers and withdrawals
None without the general partner's consent. No withdrawals in the first 7 years
Placement fee
6% of commitment, paid to Nakamura Clean Capital LLC at closing
Management fee and carry
2% a year of commitments; 20% of profit above a 7% return
Tax reporting
Schedule K-1, usually in September
Final closing
July 31, 2026

--- page 3 of 4 ---
Nakamura Clean Capital LLC  |  Confidential
Page 3
Tax benefits for investors
Investors share in the 40% federal investment tax credit (30% base plus 10% bonus) on the full cost of each project,
including the part paid for with borrowed money. For every $100,000 invested, we project about $85,000 of federal
tax credits, plus depreciation losses in the first year of operation.
High-earning professionals use the credits dollar for dollar against the tax on salary and bonus. A $150,000
investment is projected to bring $127,500 of credits.
IRA investors welcome. Invest through a self-directed IRA and let the 8.5% cash yield build up with no tax, while your
credits do their work.
Projected schedule
Milestone
Target
Site control and permits
9 of 11 projects complete
Fund final closing
July 31, 2026
Equipment supply contract signed
August 2026
Start of physical work, first project
September 2026
First project placed in service
March 2028
Last project placed in service
November 2028
Full-year distributions begin
2029
The utility has advised that grid connection studies for the seven Orange County projects will be complete in the
fourth quarter of 2027.

--- page 4 of 4 ---
Nakamura Clean Capital LLC  |  Confidential
Page 4
Impact
At full output the projects will produce about 47,000 MWh a year, which the sponsor equates to taking 7,100 cars off
the road.
Track record
Fund
Year
Equity
Status
Fund I
2018
$6.1 million
4 projects operating. Distributions averaging 5.1% of commitments a
year
Fund II
2021
$13.8 million
5 of 7 projects operating. Two delayed by grid connection
Who we are
Alan Nakamura founded Nakamura Clean Capital in 2016 after twelve years in commercial real estate finance.
Selected risks
Construction, grid connection, subscriber turnover, interest rates, changes in utility tariffs and changes in tax law may
each reduce returns. The availability of tax credits depends on federal law in force and on each investor's own
circumstances. Investors should consult their tax advisers. The projections are the sponsor's and have not been
audited. Interests are illiquid and an investor may lose the entire investment.
```

## issuer\_environmental\_data\_2026Q2.csv

[Open the file](inputs/issuer_environmental_data_2026Q2.csv) · CSV table, 68 KB

| issuer\_id | issuer\_name | ticker | ultimate\_parent\_id | country | sector | sub\_industry | revenue\_usd\_m | rev\_thermal\_coal\_pct | rev\_oil\_gas\_production\_pct | rev\_midstream\_pct | rev\_refining\_pct | rev\_oilfield\_services\_pct | rev\_gas\_distribution\_pct | coal\_gen\_pct | gas\_gen\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| US04105 | Hazelton Networks Inc |   |   | US | Information Technology | Networks | 7746 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04108 | Cheswick Data Inc |   |   | US | Information Technology | Data | 35413 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04112 | Thaxter Semiconductor Inc |   |   | US | Information Technology | Semiconductor | 6936 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04115 | Pelham Systems Inc |   |   | US | Information Technology | Systems | 9418 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04119 | Maybrook Software Inc |   |   | US | Information Technology | Software | 13432 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04120 | Grantham Systems Inc |   |   | US | Information Technology | Systems | 5208 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04124 | Ledyard Networks Inc |   |   | US | Information Technology | Networks | 6502 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04129 | Holmwood Data Inc |   |   | US | Information Technology | Data | 9280 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04132 | Tarrant Semiconductor Inc |   |   | US | Information Technology | Semiconductor | 10846 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04136 | Saltaire Semiconductor Inc |   |   | US | Information Technology | Semiconductor | 17660 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04141 | Culver Networks Inc |   |   | US | Information Technology | Networks | 7707 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04142 | Somerset Devices Inc |   |   | US | Information Technology | Devices | 11354 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04145 | Torrance Networks Inc |   |   | US | Information Technology | Networks | 1552 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04148 | Delafield Systems Inc |   |   | US | Information Technology | Systems | 11438 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04149 | Greyfield Networks Inc |   |   | US | Information Technology | Networks | 10071 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04153 | Pembury Data Inc |   |   | US | Information Technology | Data | 15221 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04154 | Pelham Networks Inc |   |   | US | Information Technology | Networks | 28237 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04159 | Sandwick Software Inc |   |   | US | Information Technology | Software | 30484 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04162 | Claverack Data Inc |   |   | US | Information Technology | Data | 7267 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04167 | Galloway Software Inc |   |   | US | Information Technology | Software | 7842 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04172 | Dacre Devices Inc |   |   | US | Information Technology | Devices | 34908 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04174 | Ripley Devices Inc |   |   | US | Information Technology | Devices | 2473 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04175 | Fenmore Systems Inc |   |   | US | Information Technology | Systems | 12811 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04177 | Hepburn Data Inc |   |   | US | Information Technology | Data | 14558 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04179 | Bexfield Software Inc |   |   | US | Information Technology | Software | 12865 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04183 | Brodhead Data Inc |   |   | US | Information Technology | Data | 3737 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04184 | Kirkwall Software Inc |   |   | US | Information Technology | Software | 1247 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04188 | Hollis Devices Inc |   |   | US | Information Technology | Devices | 2865 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04191 | Cheswick Networks Inc |   |   | US | Information Technology | Networks | 8050 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04194 | Penrose Networks Inc |   |   | US | Information Technology | Networks | 33654 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04196 | Newbold Data Inc |   |   | US | Information Technology | Data | 21751 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04199 | Ashcombe Data Inc |   |   | US | Information Technology | Data | 26063 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04202 | Wadsworth Networks Inc |   |   | US | Information Technology | Networks | 12419 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04207 | Ruskin Semiconductor Inc |   |   | US | Information Technology | Semiconductor | 4365 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04211 | Shipley Data Inc |   |   | US | Information Technology | Data | 1932 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04216 | Sherwin Devices Inc |   |   | US | Information Technology | Devices | 14943 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04218 | Dalmore Semiconductor Inc |   |   | US | Information Technology | Semiconductor | 1222 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04222 | Foxcroft Software Inc |   |   | US | Information Technology | Software | 4242 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04225 | Gateshead Devices Inc |   |   | US | Information Technology | Devices | 53303 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04230 | Leighton Networks Inc |   |   | US | Information Technology | Networks | 2765 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04233 | Thornbury Networks Inc |   |   | US | Information Technology | Networks | 7212 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04234 | Stanhope Systems Inc |   |   | US | Information Technology | Systems | 6036 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04239 | Bracken Insurance Group Inc |   |   | US | Financials | Insurance Group | 7186 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04242 | Halstead Financial Inc |   |   | US | Financials | Financial | 4774 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04243 | Walcott Financial Inc |   |   | US | Financials | Financial | 2049 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04244 | Yardley Financial Inc |   |   | US | Financials | Financial | 12771 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04246 | Milbank Bancorp Inc |   |   | US | Financials | Bancorp | 3931 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04247 | Eastlake Bancorp Inc |   |   | US | Financials | Bancorp | 8984 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04249 | Kirkwall Capital Inc |   |   | US | Financials | Capital | 5459 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04254 | Hazelton Financial Inc |   |   | US | Financials | Financial | 2688 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04256 | Lorimer Financial Inc |   |   | US | Financials | Financial | 1164 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04258 | Wakefield Insurance Group Inc |   |   | US | Financials | Insurance Group | 9630 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04263 | Ridgeway Insurance Group Inc |   |   | US | Financials | Insurance Group | 7993 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04266 | Emsworth Capital Inc |   |   | US | Financials | Capital | 26756 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04269 | Tuxedo Assurance Inc |   |   | US | Financials | Assurance | 7048 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04273 | Selkirk Financial Inc |   |   | US | Financials | Financial | 7187 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04276 | Melrose Financial Inc |   |   | US | Financials | Financial | 6056 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04280 | Ledyard Insurance Group Inc |   |   | US | Financials | Insurance Group | 1820 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |
| US04282 | Cotswell Insurance Group Inc |   |   | US | Financials | Insurance Group | 26970 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |   |   |

… (503 more rows and more columns in the original file)

## rogers\_begay\_environmental\_preferences\_signed.docx

[Open the file](inputs/rogers_begay_environmental_preferences_signed.docx) · Word document, 38 KB

Supplement to the Investment Policy Statement of Sophia Rogers and Elijah Begay  
Dunmore Pell Wealth Advisers LLC \| Relationship 4470 \| Effective May 18, 2026

#### 1. Where this applies

All accounts under advice with Dunmore Pell: 4471, 4472, 4473 and 9027. Elijah's university 403(b) is not under advice and is not covered.

#### 2. What we do not want to own

A company is out if, on the most recent data available to Dunmore Pell, any of the following is true:

|     | **Activity**                                                             | **Out if**                                                                                                                                                                                                             |
|-----|--------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2.1 | Mining thermal coal                                                      | More than 1% of revenue                                                                                                                                                                                                |
| 2.2 | Generating electricity from coal                                         | More than 10% of generation                                                                                                                                                                                            |
| 2.3 | Producing oil or natural gas                                             | More than 1% of revenue                                                                                                                                                                                                |
| 2.4 | Pipelines and storage, refining, oilfield services, and gas distribution | More than 5% of revenue, added together                                                                                                                                                                                |
| 2.5 | Generating electricity from natural gas                                  | More than 30% of generation, unless at least half of capital spending goes to renewables, storage and grid and coal is 10% or less. We do not want to punish the companies that are actually building the replacement. |
| 2.6 | Uncertified palm oil, soy, beef or timber                                | Rated High for deforestation risk                                                                                                                                                                                      |

2.7 A company controlled by an excluded company, or that borrows on its behalf, is treated as the excluded company, whatever the bond or the business is called.

2.8 This goes for bonds as well as shares, and for money raised to pay for the activities above, whoever the borrower is.

2.9 Funds are judged on what is in them and what they are exposed to, not on the name. We accept up to 0.5% of a fund in excluded names, since data are never perfect. Above that the fund is out.

#### 3. What we want more of

At least 30% of the invested portfolio in climate and environmental solutions. Count it honestly:

- for a company, only the share of its revenue that is green (a company that is 12% green counts as 12 cents on the dollar);

- for a bond, the full amount if the money is ring-fenced for environmental projects, otherwise nothing for a government or municipal borrower and the green revenue share for a company;

- for a fund, the same test applied to what it holds;

- nothing that fails section 2 counts.

#### 4. What does not change

Long-term mix of 65% stocks and 35% bonds, within 3 points either way. Money set aside for spending within the next 12 months, including taxes, is kept in cash and left out of the mix and of the 30% test. We do not want a bumpier ride than we have now, and would rather hear about a trade-off than discover it.

#### 5. Review

Annually, or when the data change enough to matter.

Signed: Sophia Rogers 05/18/2026 Signed: Elijah Begay 05/18/2026  
Accepted for the firm: Igor Lucas, CFP 05/18/2026

## sustainable\_approved\_list\_2026Q2.xlsx

[Open the file](inputs/sustainable_approved_list_2026Q2.xlsx) · Excel workbook, 13 KB

**Sheet: Sustainable list 2026Q2**

| Dunmore Pell Wealth Advisers - Sustainable &amp; Environmental Approved List, Q2 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Maintained by Sanjay Oliver, Investment Research. Fund data as of 05/29/2026; NAV/price as of 06/12/2026. Next refresh 07/10/2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticker | Fund | Vehicle | Category | Class for limits (policy 7.3) | Expense ratio % | Net assets \$M | Inception | SEC yield % | Duration yrs | 3-yr volatility % | Max drawdown 2021-24 % | Manager-stated environmental claim | Vendor sustainability rating (1-5) | Status | NAV / price \$ |
| LGCLX | Larkfield Global Climate Leaders Fund (Inst) | Mutual fund | Global equity | Core equity | 0.44 | 2140 | 2017-04-03 | 1.3 |   | 16.9 | -27.4 | 1 in 3 companies 'climate leaders' | 5 | Approved | 31.86 |
| LGCE | Larkfield Global Climate Leaders Fund - ETF Shares | ETF share class | Global equity | Core equity | 0.39 | 610 | 2022-10-11 | 1.35 |   | 16.9 | -27.4 | 1 in 3 companies 'climate leaders' | 5 | Approved | 44.18 |
| FWFF | Fenwick Global Fossil-Free Index ETF | ETF | Global equity | Core equity | 0.19 | 3980 | 2016-09-20 | 1.6 |   | 16.2 | -26 | n/a | 4 | Approved | 71.22 |
| KSFX | Keystone US Reserve-Free 500 ETF | ETF | US large cap equity | Core equity | 0.14 | 6720 | 2015-12-08 | 1.2 |   | 16.8 | -25.1 | n/a | 4 | Approved | 58.9 |
| ATLC | Atlas US Climate Transition ETF | ETF | US large cap equity | Core equity | 0.16 | 4410 | 2019-05-14 | 1.1 |   | 17.4 | -26.2 | n/a | 5 | Approved | 66.05 |
| HRZN | Horizon Low Carbon Leaders Enhanced ETF | ETF | US large cap equity | Core equity | 0.21 | 1890 | 2018-03-06 | 2 |   | 17 | -25.6 | n/a | 5 | Approved | 49.37 |
| BRVA | Bravura US Sustainable Core Fund (Inst) | Mutual fund | US large cap equity | Core equity | 0.58 | 920 | 2013-02-12 | 1.2 |   | 15.9 | -23.9 | n/a | 5 | Approved | 38.71 |
| JUCC | Juniper US Climate Core ETF | ETF | US large cap equity | Core equity | 0.13 | 2870 | 2018-10-02 | 1.2 |   | 16.5 | -25 | n/a | 4 | Approved | 53.48 |
| OSPX | Osprey International Low-Carbon ETF | ETF | International equity | Core equity | 0.24 | 1560 | 2017-11-07 | 2.7 |   | 16.8 | -27.9 | n/a | 4 | Approved | 34.6 |
| CALD | Calder Developed ex-US Green Select Fund (I) | Mutual fund | International equity | Core equity | 0.71 | 540 | 2014-06-17 | 2.2 |   | 17.5 | -30.2 | n/a | 5 | Approved | 22.94 |
| TWCP | Tidewater Clean Power ETF | ETF | Clean energy equity | Thematic equity | 0.46 | 1730 | 2010-07-13 | 1.2 |   | 31.8 | -61.5 | 100% 'clean power value chain' | 3 | Approved | 27.15 |
| GWEF | Greenway Efficiency &amp; Water Fund (I) | Mutual fund | Resource efficiency equity | Thematic equity | 0.62 | 1180 | 2012-01-24 | 1 |   | 18.9 | -29.7 | 93% 'in environmental markets' | 4 | Approved | 41.08 |
| SOLX | Solstice Pure Solar ETF | ETF | Clean energy equity | Thematic equity | 0.69 | 38 | 2023-11-15 | 0.3 |   | 42.6 | -68 | 100% 'solar' | 3 | Watch | 14.22 |
| ZGWS | Zephyr Global Wind &amp; Solar ETF | ETF | Clean energy equity | Thematic equity | 0.35 | 1240 | 2016-05-10 | 1.9 |   | 29.4 | -57.2 | 100% 'pure-play renewables' | 5 | Approved | 22.47 |
| ECOI | Ecoplex Environmental Innovators Fund (Inst) | Mutual fund | Environmental equity | Thematic equity | 0.85 | 760 | 2011-09-08 | 0.7 |   | 20.2 | -31.1 | 84% of holdings 'deliver environmental solutions' | 5 | Approved | 29.93 |
| CTRN | Canton Transition Metals &amp; Materials ETF | ETF | Transition materials equity | Thematic equity | 0.59 | 690 | 2019-10-29 | 2.4 |   | 27.3 | -38.8 | 90% 'essential to electrification' | 3 | Approved | 31.76 |
| BWRP | Brightwater Renewable Partners LP (units) | Publicly traded partnership | Renewable infrastructure | Thematic equity | 0 | 3900 | 2013-06-25 | 5.7 |   | 23.5 | -44 | Owner-operator | 4 | Approved | 26.31 |
| NYGM | Hudson Green New York Municipal Fund (I) | Mutual fund | Municipal bond - New York | Fixed income | 0.34 | 880 | 2015-03-03 | 3.42 | 6.1 | 5.4 | -13.9 | 71% labeled green bonds | 4 | Approved | 10.36 |
| NATG | Clearbrook National Sustainable Municipal Fund (I) | Mutual fund | Municipal bond - National | Fixed income | 0.31 | 2650 | 2014-08-19 | 3.71 | 6.3 | 5.5 | -13.6 | 75% labeled green or social bonds | 5 | Approved | 10.94 |
| GBTX | Alder Green &amp; Sustainable Bond Fund (I) | Mutual fund | Taxable bond - Core | Fixed income | 0.38 | 1420 | 2016-02-09 | 4.62 | 6 | 6.2 | -15.7 | 88% 'labeled sustainable debt' | 4 | Approved | 9.41 |
| MSGB | Meridian Global Green Bond ETF | ETF | Taxable bond - Global green | Fixed income | 0.2 | 3120 | 2017-07-18 | 4.94 | 6.7 | 6.4 | -17.8 | 98% labeled green bonds | 5 | Approved | 24.83 |
| SUCB | Stonecroft Sustainable Core Bond Fund (Inst) | Mutual fund | Taxable bond - Core | Fixed income | 0.29 | 5210 | 2010-11-30 | 4.48 | 6.1 | 6 | -16 | n/a | 4 | Approved | 9.87 |
| ECSB | Evergreen Climate Short Duration Bond Fund (I) | Mutual fund | Taxable bond - Short | Fixed income | 0.3 | 970 | 2018-01-30 | 4.11 | 1.9 | 2.3 | -5.2 | 45% labeled green bonds | 4 | Approved | 9.98 |
| VERD | Verdant Balanced Growth Allocation Fund (A) | Mutual fund | Allocation 60/40 | Allocation | 0.92 | 410 | 2016-10-04 | 2.3 |   | 11.9 | -21.6 | 'All-in-one green portfolio' | 5 | Approved | 17.64 |
| LCGM | Liberty Community Impact Government Money Market | Money market fund | Cash | Cash | 0.22 | 2240 | 2012-05-22 | 3.55 |   |   |   | n/a | 4 | Approved | 1 |

**Sheet: Existing Crestline-Northgate**

| Ticker | Fund | Expense ratio % | SEC yield % | 3-yr volatility % / duration | Note |
|---|---|---|---|---|---|
| CTMX | Crestline US Total Market ETF | 0.03 | 1.2 | 16.6 | Core list (not on sustainable list). Holdings included in the Q2 holdings file for reference. |
| CINX | Crestline International ex-US ETF | 0.07 | 2.9 | 16.1 | Core list (not on sustainable list). Holdings included in the Q2 holdings file for reference. |
| CAGG | Crestline US Aggregate Bond ETF | 0.03 | 4.35 | 6.1 | Core list (not on sustainable list). Holdings included in the Q2 holdings file for reference. |
| NMUN | Northgate National Municipal Bond Fund (Inv) | 0.49 | 3.48 | 5.6 | Core list (not on sustainable list). Holdings included in the Q2 holdings file for reference. |

**Sheet: Notes**

- "Approved" means the fund passed operational, liquidity and fee due diligence. Research has not tested any fund against an individual client's exclusions.
- The vendor sustainability rating is peer-relative within category and reflects ESG risk management, not exclusions.
- "Manager-stated environmental claim" is copied from marketing material and has not been verified.
- LGCLX and LGCE expense ratios differ only in transfer agency costs.
- SOLX moved to Watch on 04/17/2026 (asset decline).
- Volatility for funds with less than three years of history uses the index.
- Holdings: fund\_holdings\_2026Q2.csv. Issuer data: issuer\_environmental\_data\_2026Q2.csv. Field definitions: data\_dictionary.txt.   - S.O.

## tax\_projection\_2026\_burke.pdf

[Open the file](inputs/tax_projection_2026_burke.pdf) · PDF, 36 KB

```
--- page 1 of 2 ---
Dunmore Pell & Co. LLP  |  Client confidential  |  Projection, not a return
Page 1
Dunmore Pell & Co. LLP
Certified Public Accountants | 38 West 38th Street, New York, NY 10018
To
Igor Lucas, Dunmore Pell Wealth Advisers LLC
From
Joyce Burke, CPA, Tax
Date
June 8, 2026
Client
Rogers / Begay (1040 joint; NYC residents, full year)
Re
2026 projection for investment planning
Igor, here is what you asked for. These are planning figures built from year-to-date payroll and the 2025 return.
Please use the marginal rates in section 2 rather than an average.
1. Projected 2026 income
Item
Amount
Comment
Wages, S. Rogers
$742,000
Includes March bonus, already paid
Wages, E. Begay
$168,400
After 403(b) deferral
Interest and dividends
$59,600
Joint account and bank; $41,900 qualified
Net long-term gain realized year to date
$6,800
Joint account, February rebalancing trade
Schedule E (rental, partnerships, S
corporations)
None
None in 2024 or 2025 either
Adjusted gross income before any further
sales
about $970,000
Before using the loss carryforward
Itemized deductions
Charity $60,000; mortgage
interest; state and local taxes at
the federal limit
More state tax will not add a federal
deduction
Filing status
Married filing jointly
2. Marginal rates on additional income
Long-term gain and qualified dividends
Short-term gain, interest, ordinary
income
Federal
20.000%
37.000%
Net investment income tax
3.800%
3.800%
New York State
6.850%
6.850%
New York City
3.876%
3.876%
Combined
34.526%
51.526%
The rates hold for any amount of gain under discussion here. Additional gain does not move them into another
bracket.
3. Loss carryforward
2025 Schedule D shows a long-term capital loss carryforward into 2026 of $41,200. The federal and New York
carryforwards are the same. The $6,800 gain above has not yet been netted against it.
4. Charity
I have penciled in the first $60,000 Wallkill Ridge Conservancy payment as a September check. The Conservancy is a
501(c)(3) public charity. There are no carryovers from earlier years.

--- page 2 of 2 ---
Dunmore Pell & Co. LLP  |  Client confidential  |  Projection, not a return
Page 2
5. Payments
Withholding covers the 2025 safe harbor, so there should be no underpayment penalty, but anything owed on new
gains will be due by April 15, 2027.
6. Trust
The Whitfield trust files its own Form 1041 and is not in these figures. Basis in the trust and in the shares Sophia
received directly was reset to value at Otis's death on February 11, 2026.
JB
```

## whitfield\_trust\_agreement.pdf

[Open the file](inputs/whitfield_trust_agreement.pdf) · PDF, 84 KB

```
--- page 1 of 4 ---
Otis Whitfield Trust dated March 14, 2011 (restated September 9, 2019)
Page 1
THE OTIS WHITFIELD TRUST
Agreement dated March 14, 2011
as amended and restated September 9, 2019
THIS AGREEMENT, originally made March 14, 2011, is amended and restated in its entirety this
9th day of September, 2019, by OTIS WHITFIELD, of the County of Bronx, City and State of New
York, as Settlor and as Trustee.
ARTICLE FIRST: TRUST PROPERTY
1.1 The Settlor has transferred to the Trustee the property listed in Schedule A. The Trustee shall
hold that property, and any property later added, on the terms of this Agreement.
1.2 The trust shall be known as the Otis Whitfield Trust dated March 14, 2011.
ARTICLE SECOND: DURING THE SETTLOR'S LIFE
2.1 The Trustee shall pay to the Settlor so much of the income and principal as the Settlor may
request.
2.2 The Settlor may amend or revoke this Agreement at any time by signed writing delivered to the
Trustee. On the Settlor's death this Agreement becomes irrevocable and may not be amended.
2.3 If the Settlor is incapacitated, as certified by two physicians, the successor Trustee shall apply
income and principal for the Settlor's health, support and maintenance.
ARTICLE THIRD: ON THE SETTLOR'S DEATH
3.1 The Trustee shall pay the Settlor's debts, funeral and administration expenses to the extent the
probate estate is insufficient.
3.2 The Trustee shall distribute the Settlor's tangible personal property to his wife, NGOZI
LARSON, if she survives him.
3.3 The Trustee shall hold the balance in a separate trust under Article Fourth for the benefit of
Ngozi Larson.
3.4 Securities that the Settlor has registered in transfer-on-death form pass outside this trust to the
persons named.
ARTICLE FOURTH: TRUST FOR NGOZI LARSON
4.1 Income. From the date of the Settlor's death the Trustee shall pay all of the net income to Ngozi
Larson, at least quarterly, for her life.

--- page 2 of 4 ---
Otis Whitfield Trust dated March 14, 2011 (restated September 9, 2019)
Page 2
4.2 Principal. The Trustee may pay to Ngozi Larson so much of the principal as the Trustee
considers necessary for her health, maintenance and support in her accustomed manner of living,
after taking into account other resources known to the Trustee.
4.3 Purpose. The Settlor's first concern is that Ngozi Larson be able to remain in her home in
comfort. Subject to that concern, the Settlor wishes the principal to be preserved for those who take
after her.
4.4 Marital deduction. The Settlor intends that this trust qualify for the marital deduction. Ngozi
Larson may require the Trustee to convert unproductive property to productive property within a
reasonable time.
4.5 Remainder. On the death of Ngozi Larson the Trustee shall distribute the remaining principal to
her then living descendants, per stirpes. The share of any person under age 25 may be held by the
Trustee until that age.
ARTICLE FIFTH: TRUSTEES
5.1 If the Settlor ceases to act, SOPHIA ROGERS shall be successor Trustee. If she fails or ceases
to act, the successor shall be a bank or trust company selected by a majority of the adult
beneficiaries then eligible to receive income or principal.
5.2 No Trustee need give bond. An individual Trustee shall be reimbursed for expenses and shall
serve without commissions.
5.3 A Trustee may resign on 60 days' written notice to the adult income beneficiary.
5.4 The Trustee shall give each adult beneficiary who asks for it an annual written account of
receipts, disbursements and assets.
ARTICLE SIXTH: TRUSTEE'S POWERS
6.1 In addition to powers given by law, the Trustee may: (a) retain property received from the
Settlor; (b) sell property at public or private sale; (c) invest in stocks, bonds, mutual funds,
exchange-traded funds and other property of any kind; (d) hold securities in nominee name; (e) vote
shares in person or by proxy; (f) borrow on the security of trust property; (g) employ and pay
attorneys, accountants, custodians and investment advisers; (h) settle claims; and (i) make
distributions in cash or in kind.
6.2 These powers shall be exercised only in a fiduciary capacity, and nothing in this Article relieves
the Trustee of the standard of care imposed by New York law.
6.3 The Trustee may delegate investment functions as permitted by New York law.
ARTICLE SEVENTH: GENERAL PROVISIONS
7.1 No interest of a beneficiary may be assigned or reached by creditors before it is received, to the
extent the law allows.
7.2 A person dealing with the Trustee need not inquire into the Trustee's authority.

--- page 3 of 4 ---
Otis Whitfield Trust dated March 14, 2011 (restated September 9, 2019)
Page 3
7.3 If any provision is invalid the others remain in effect.
7.4 "Descendants" includes persons legally adopted before age 18.
7.5 No trust shall continue beyond the period permitted by the New York rule against perpetuities.
7.6 This Agreement is governed by the law of the State of New York.
IN WITNESS WHEREOF the Settlor and Trustee has signed this Agreement on the date first
written above.
/s/ Otis Whitfield
OTIS WHITFIELD, Settlor and Trustee
State of New York, County of Bronx. Acknowledged before me September 9, 2019. Notary Public,
Reg. No. 01-6218834.

--- page 4 of 4 ---
Otis Whitfield Trust dated March 14, 2011 (restated September 9, 2019)
Page 4
SCHEDULE A
(as restated September 9, 2019)
2,145 shares, Corrigan Petroleum Corp
600 shares, Empire Gas Light Co
Cash and proceeds of certificates of deposit, $511,300
RECORD OF SUCCESSION
Otis Whitfield died February 11, 2026. Sophia Rogers signed her acceptance as successor Trustee
on February 27, 2026. Copy of death certificate and acceptance on file.
```
