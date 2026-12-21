# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cairnstone\_field\_guide.pdf

[Open the file](inputs/cairnstone_field_guide.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
CAIRNSTONE DATA
Issuer Climate File: Field Guide
Edition 2026 Q3. File extracted October 5, 2026 for Old Trace Pooled Endowment Fund (client 4471, US-listed
equity subset).
About the file
The file is comma-separated, one row per issuer, UTF-8. All figures are for fiscal year 2025. Percent fields run
from 0 to 100, so 12.5 means 12.5%.
Fields
Field
Meaning
issuer_id
Cairnstone identifier. Does not change when a company is renamed.
issuer_name
Legal name of the issuer.
issuer_cusip6
First six characters of the CUSIP. Shared by every share class and by the ADR
line, so it is the recommended key for joining to holdings.
primary_ticker
Most heavily traded US line. Other share classes are not listed.
country
Country of incorporation, ISO two-letter code.
sector, sub_industry
Cairnstone industry classification.
fiscal_year
Fiscal year of the emissions, revenue and EVIC figures.
scope1_tco2e
Direct emissions, metric tonnes CO2 equivalent.
scope2_location_tco2e
Emissions from purchased energy at the average intensity of the local grid, metric
tonnes CO2 equivalent.
scope2_market_tco2e
The same energy after contracts and certificates, metric tonnes CO2 equivalent. An
alternative to the location-based figure. Do not add the two together.
emissions_source
Reported (company disclosure) or Estimated (Cairnstone model).
revenue_usd_m
Total revenue, US$ millions.
evic_usd_m
Enterprise value including cash, US$ millions: market value of equity plus book
value of debt and minority interest, with no deduction for cash.
green_revenue_pct
Percent of revenue from products and services on the Cairnstone green activity list:
renewable power and equipment, storage and grid, electric transport, efficiency,
water, recycling, certified forestry.
thermal_coal_mining_rev_pct
Percent of revenue from mining thermal coal. Excludes metallurgical coal.
oil_gas_rev_pct
Percent of revenue from oil and gas production, pipelines, refining and dedicated
services. Excludes local gas distribution to homes and businesses.
coal_generation_pct
Percent of power generated from coal, by megawatt-hour. Filled for companies that
generate power.
tobacco_rev_pct
Percent of revenue from making or selling tobacco.
controversial_weapons
Y if the company has any tie to cluster munitions, landmines, chemical, biological or
nuclear weapons; otherwise N.
Blank values
Emissions fields blank: the company has not reported and we do not have enough information to estimate. The
other fields for that company are still valid.

--- page 2 of 2 ---
Involvement fields blank (coal, oil and gas, coal generation, tobacco): no involvement found. Treat as zero.
Company not in the file: not yet researched. This is most common for small companies, recent listings and some
non-US companies.
Updates
The file is reissued in the first week of January, April, July and October with the same field names and order.
Questions: clientdata@cairnstonedata.com
```

## cairnstone\_issuer\_climate\_2026Q3.csv

[Open the file](inputs/cairnstone_issuer_climate_2026Q3.csv) · CSV table, 33 KB

| issuer\_id | issuer\_name | issuer\_cusip6 | primary\_ticker | country | sector | sub\_industry | fiscal\_year | scope1\_tco2e | scope2\_location\_tco2e | scope2\_market\_tco2e | emissions\_source | revenue\_usd\_m | evic\_usd\_m | green\_revenue\_pct | thermal\_coal\_mining\_rev\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CSD170270 | Alderwick Holdings | 26559H | ALDE | US | Communication Services | Interactive Media | 2025 | 135737 | 6408400 | 1455200 | Reported | 353934 | 2257082 | 0.6 |   |
| CSD101222 | Aldous Tool Works | 20411Z | ALDS | US | Industrials | Industrial Machinery | 2025 | 162058 | 284007 | 249234 | Reported | 19870 | 99293 | 11.5 |   |
| CSD138982 | Allegheny Valley Electric Co | 44207Y | ALLV | US | Utilities | Electric Utilities | 2025 | 87087600 | 437626 | 335094 | Reported | 30077 | 185310 | 13.1 |   |
| CSD174115 | Amberley Staffing Co | 82850A | AMBR | US | Industrials | Professional Services | 2025 | 154570 | 148745 | 95296 | Reported | 41724 | 119326 | 3.1 |   |
| CSD140967 | Anaconda Ridge Copper Co | 90281F | ANC | US | Materials | Metals &amp; Mining | 2025 | 11299900 | 7863800 | 9043400 | Reported | 62486 | 162969 | 11.8 |   |
| CSD181899 | Anodyne Battery Materials Inc | 73551A | ANBA | US | Materials | Batteries &amp; Storage | 2025 | 143706 | 317196 | 364776 | Estimated | 5058 | 11780 | 80.7 |   |
| CSD190588 | Ansley Card Services Inc | 17267A | ANCA | US | Financials | Payments | 2025 | 16277 | 137445 | 156248 | Reported | 26911 | 337058 | 0.0 |   |
| CSD102661 | Appaloosa Gas Inc | 44241R | APPA | US | Energy | Oil &amp; Gas E&amp;P | 2025 | 10076800 | 50637 | 58233 | Estimated | 25426 | 85647 | 0.0 |   |
| CSD106340 | Arbor Glen LED Lighting Inc | 96716Q | ARB | US | Industrials | Electrical Equipment | 2025 | 8218 | 17676 | 11356 | Estimated | 968 | 3661 | 18.5 |   |
| CSD146089 | Arcadia Interactive Games Inc | 57581P | ARIN | US | Communication Services | Entertainment | 2025 | 103870 | 617854 | 232862 | Reported | 62675 | 217742 | 0.0 |   |
| CSD184778 | Arden Consumer Credit Corp | 89825U | ARDN | US | Financials | Consumer Finance | 2025 | 25299 | 189034 | 167870 | Reported | 47470 | 260451 | 0.0 |   |
| CSD103194 | Ashgrove Software Inc | 83899P | ASHG | US | Information Technology | Application Software | 2025 | 144046 | 1556300 | 784698 | Reported | 184346 | 1088164 | 1.8 |   |
| CSD196793 | Aurland Aluminium ASA | 40169J | ARAY | NO | Materials | Metals &amp; Mining | 2025 | 998529 | 754343 | 867494 | Reported | 2874 | 10447 | 31.4 |   |
| CSD143109 | Autley Components Inc | 34744M | ATL | US | Consumer Discretionary | Auto Parts | 2025 | 4052800 | 8014000 | 6713300 | Reported | 127885 | 151525 | 14.7 |   |
| CSD192588 | Avonlea Therapeutics Corp | 48073X | AVT | US | Health Care | Biotechnology | 2025 | 452464 | 360649 | 381015 | Reported | 61439 | 379895 | 0.0 |   |
| CSD195229 | Azure Crossing Cruise Lines | 17407M | AZUE | US | Consumer Discretionary | Hotels &amp; Cruise Lines | 2025 | 1399600 | 2085900 | 1622800 | Reported | 32694 | 130464 | 0.0 |   |
| CSD152512 | Barrow Street Financial Corp | 98490C | BARR | US | Financials | Capital Markets | 2025 | 25912 | 196676 | 151564 | Reported | 49374 | 499228 | 0.9 |   |
| CSD155915 | Bayou Refining Inc | 52781C | BYR | US | Energy | Oil &amp; Gas Refining | 2025 | 78062900 | 14454000 | 12703800 | Reported | 411213 | 210428 | 4.4 |   |
| CSD102107 | Beacon Office Properties Inc | 34381M | BCN | US | Real Estate | Office REITs | 2025 | 343381 | 1933600 | 1276300 | Reported | 25111 | 225453 | 16.6 |   |
| CSD135267 | Bellmeade Resorts Corp | 86092W | BLLR | US | Consumer Discretionary | Hotels &amp; Cruise Lines | 2025 | 1861300 | 2857000 | 2094900 | Reported | 37114 | 117587 | 0.0 |   |
| CSD191579 | Bellwether Communications Inc | 22407F | BLL | US | Communication Services | Telecom | 2025 | 1029400 | 7589500 | 2150500 | Reported | 189867 | 558843 | 3.6 |   |
| CSD187647 | Bexley Dental Supply Inc | 76335A | BEXL | US | Health Care | Health Care Distributors | 2025 | 766503 | 718238 | 651347 | Estimated | 491460 | 130443 | 0.0 |   |
| CSD132386 | Biomere Renewable Fuels Corp | 63353R | BMR | US | Energy | Renewable Fuels | 2025 | 577168 | 86607 | 56468 | Estimated | 1994 | 3439 | 65.6 |   |
| CSD167810 | Bluestem Mills Corp | 25897P | BLSM | US | Consumer Staples | Packaged Foods | 2025 | 6716400 | 6090300 | 7003900 | Reported | 92485 | 178796 | 1.1 |   |
| CSD149383 | Bolton Climate Control Inc | 70027L | BLT | US | Industrials | Building Products | 2025 | 628217 | 747217 | 859299 | Reported | 53850 | 174441 | 45.2 |   |
| CSD117024 | Bracken Circuit Corp | 40355T | BRCK | US | Information Technology | Semiconductors | 2025 | 790149 | 1418500 | 425397 | Estimated | 38860 | 402828 | 10.9 |   |
| CSD144316 | Brandt Kessler Inc | 83795W | BRND | US | Health Care | Pharmaceuticals | 2025 | 1797300 | 1558500 | 1447500 | Reported | 91703 | 454111 | 0.0 |   |
| CSD186492 | Brightwell Home Improvement Co | 57576K | BRIG | US | Consumer Discretionary | Home Improvement Retail | 2025 | 527755 | 867221 | 649852 | Reported | 102594 | 258436 | 6.3 |   |
| CSD189253 | Broadmeadow Media Co | 45966C | BRME | US | Communication Services | Entertainment | 2025 | 92361 | 539824 | 235483 | Reported | 47142 | 205943 | 0.0 |   |
| CSD189446 | Burgerhaus International Inc | 62229X | BURS | US | Consumer Discretionary | Restaurants | 2025 | 1797000 | 3818300 | 4098500 | Estimated | 100091 | 487089 | 0.0 |   |
| CSD175727 | Burwick Print &amp; Imaging Corp | 83959L | BRPR | US | Information Technology | Technology Hardware | 2025 | 40606 | 390616 | 140300 | Reported | 33164 | 191420 | 4.9 |   |
| CSD141016 | Cablestone Corp | 94030B | CBLS | US | Communication Services | Telecom | 2025 | 852182 | 5903800 | 1542300 | Reported | 108166 | 496317 | 3.0 |   |
| CSD131502 | Calder Reinsurance Inc | 57697R | CLDR | US | Financials | Insurance | 2025 | 41583 | 143370 | 142547 | Reported | 60946 | 146792 | 0.0 |   |
| CSD190698 | Caldwell Turbine Corp | 84893F | CLT | US | Industrials | Aerospace &amp; Defense | 2025 | 6434100 | 7590500 | 6005300 | Reported | 421718 | 724527 | 8.4 |   |
| CSD151992 | Cantina Grande Restaurants Inc | 17140N | CANT | US | Consumer Discretionary | Restaurants | 2025 | 179812 | 426783 | 396988 | Reported | 16645 | 95332 | 0.0 |   |
| CSD174653 | Cardinal Payment Networks Corp | 14537L | CRP | US | Financials | Payments | 2025 | 35833 | 319232 | 344685 | Reported | 51559 | 602369 | 0.0 |   |
| CSD199266 | Carolina Cola Inc | 15061F | CRL | US | Consumer Staples | Beverages | 2025 | 2021000 | 1707000 | 1963000 | Reported | 84124 | 270417 | 0.0 |   |
| CSD174546 | Cathcart Lithography Inc | 77084X | CATH | US | Information Technology | Semiconductor Equipment | 2025 | 166030 | 457702 | 137837 | Reported | 44311 | 342035 | 5.1 |   |
| CSD126326 | Chalfont Foods Corp | 83960L | CHAL | US | Consumer Staples | Packaged Foods | 2025 | 5022000 | 3801400 | 3503600 | Reported | 78090 | 216740 | 1.2 |   |
| CSD175920 | Chesapeake &amp; Gulf Railroad Inc | 14860X | CHS | US | Industrials | Railroads | 2025 | 12497100 | 1105600 | 1045400 | Estimated | 32196 | 206177 | 4.0 |   |
| CSD106862 | Cimarron Exploration Corp | 37718H | CIMA | US | Energy | Oil &amp; Gas E&amp;P | 2025 | 6967900 | 1301400 | 1496600 | Reported | 26258 | 98563 | 0.0 |   |
| CSD110322 | Cleanway Environmental Services Inc | 53316H | CLN | US | Industrials | Waste Management | 2025 | 29950100 | 3320800 | 2946500 | Reported | 28238 | 181029 | 15.9 |   |
| CSD110287 | Clearfork Hospitals Inc | 84551S | CLEA | US | Health Care | Health Care Facilities | 2025 | 1413600 | 2583700 | 1192500 | Reported | 116268 | 290716 | 0.0 |   |
| CSD137979 | Clearlake Hydro &amp; Wind Corp | 42485A | CLRL | US | Utilities | Renewable Power | 2025 | 47958 | 9422 | 8815 | Reported | 956 | 5484 | 94.7 |   |
| CSD171181 | Cobalt Air Lines | 22625Y | COBA | US | Industrials | Airlines | 2025 | 191349100 | 33578600 | 34434900 | Estimated | 314380 | 185063 | 0.0 |   |
| CSD162944 | Concourse Social Inc | 14767Q | CONC | US | Communication Services | Interactive Media | 2025 | 58579 | 2675700 | 890089 | Reported | 118175 | 960536 | 1.0 |   |
| CSD198089 | Constell Nuclear &amp; Power Inc | 21811A | CNS | US | Utilities | Electric Utilities | 2025 | 29359400 | 1788000 | 1626400 | Reported | 34997 | 241823 | 12.5 |   |
| CSD184282 | Continental Skyways Inc | 97789L | CNT | US | Industrials | Airlines | 2025 | 161208300 | 10348500 | 6474000 | Reported | 188180 | 200382 | 0.0 |   |
| CSD129940 | Copperkettle Coffee Corp | 98137J | CPC | US | Consumer Discretionary | Restaurants | 2025 | 684219 | 1499000 | 1419800 | Estimated | 39044 | 224229 | 0.0 |   |
| CSD187241 | Cormack Surgical Inc | 50392Z | CRMS | US | Health Care | Health Care Equipment | 2025 | 142870 | 328598 | 326895 | Reported | 31931 | 235350 | 0.0 |   |
| CSD140368 | Corner Market Group | 14309A | CRN | US | Consumer Staples | Food Retail | 2025 | 1851600 | 3355300 | 2162800 | Reported | 168003 | 135382 | 1.1 |   |
| CSD176347 | Corvane Systems Corp | 61098K | CORE | US | Information Technology | Systems Software | 2025 | 370598 | 4482500 | 1495900 | Reported | 428307 | 4533332 | 1.5 |   |
| CSD121788 | Covington Community Bancorp | 80122K | CVCO | US | Financials | Banks | 2025 | 1394 | 8524 | 6031 | Reported | 2991 | 14260 | 1.1 |   |
| CSD117748 | Cresthaven Solar Technologies Corp | 61238G | CRES | US | Information Technology | Solar Equipment | 2025 | 640984 | 2721500 | 1138300 | Reported | 81872 | 246261 | 95.4 |   |
| CSD141050 | Crossett Containerboard Corp | 35265A | CRS | US | Materials | Paper &amp; Packaging | 2025 | 16490300 | 5715200 | 6409500 | Reported | 73887 | 106431 | 15.0 |   |
| CSD136595 | Culvert &amp; Main Pipe Inc | 81563W | CLV | US | Industrials | Water Technology | 2025 | 20300 | 35931 | 28290 | Estimated | 2211 | 11106 | 85.2 |   |
| CSD183448 | Cumberland Regional Bank Inc | 57890M | CMBR | US | Financials | Banks | 2025 | 17063 | 98280 | 80765 | Reported | 39307 | 320083 | 1.2 |   |
| CSD129836 | Danforth Life Sciences Inc | 77183H | DNFL | US | Health Care | Life Sciences Tools | 2025 | 291999 | 475166 | 453368 | Reported | 40259 | 276875 | 3.3 |   |
| CSD185854 | Delmar Water Meters Inc | 90814W | DLMR | US | Information Technology | Water Technology | 2025 | 8344 | 16801 | 6763 | Reported | 717 | 3088 | 57.6 |   |

… (182 more rows and more columns in the original file)

## fund\_facts\_and\_returns.xlsx

[Open the file](inputs/fund_facts_and_returns.xlsx) · Excel workbook, 11 KB

**Sheet: Fund facts**

| Ticker | Fund | Share class | Adviser | Status | Inception | Net assets 9/30/26 (\$M) | Holdings date | Gross expense ratio (%) | Net expense ratio (%) | Minimum initial (\$) | What the fund says it does |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LKCSX | Larkspur Climate Solutions Fund | Institutional | Larkspur Capital Partners, Portland, OR | Candidate | 2017-05-15 | 1284.6 | 2026-09-30 | 0.94 | 0.79 | 250000 | Invests at least 80% in companies whose products help cut emissions, save water or reduce waste. |
| TLCLX | Tillery Low Carbon Leaders Fund | Class I | Tillery Investment Management, Charlotte, NC | Candidate | 2014-09-30 | 3417.2 | 2026-09-30 | 0.61 | 0.61 | 1000000 | Large-cap US growth and core names with carbon intensity well below the market. |
| HSEQX | Harrow Street Sustainable Equity Fund | Institutional | Harrow Street Advisers, Boston, MA | Candidate | 2011-02-01 | 862.4 | 2026-09-30 | 0.8 | 0.74 | 100000 | Best-in-class ESG selection across every sector, including energy. |
| FFFIX | Fernhill Fossil Free Index Fund | Institutional | Fernhill Index Funds, Malvern, PA | Candidate | 2018-10-18 | 5931.8 | 2026-09-30 | 0.18 | 0.18 | 50000 | Tracks a US large-cap index that leaves out companies owning fossil fuel reserves, pipelines or refineries. |
| QGEOX | Quillen Global Environment Opportunities Fund | Class I | Quillen Global Investors, New York, NY | Candidate | 2024-03-28 | 418.3 | 2026-09-30 | 1.31 | 1.05 | 100000 | Global companies tied to clean power, water, recycling and efficiency. Non-US names held as ADRs. |
| CVEQX | Covenant Values Equity Fund | Institutional | Covenant Values Advisers, Nashville, TN | Held since 2019 | 2009-06-30 | 1106.9 | 2026-09-30 | 0.72 | 0.66 | 250000 | US large-cap core with faith-based screens on alcohol, tobacco, gambling and weapons; 'creation care' tilt. |
| STUS | Stonefield US 200 ETF | ETF | Stonefield Funds, Chicago, IL | Benchmark | 2008-04-14 | 48215.3 | 2026-09-30 | 0.03 | 0.03 |   | Market-cap weighted, 200 largest US companies. |
| Net expense ratios reflect contractual waivers in place through at least 1/31/2027. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Monthly returns**

| Monthly total return, %, net of fund expenses, Oct 2021 - Sep 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| KCEI = Kestrel Clean Energy Index (total return). TBILL1M = one-month Treasury bill. QGEOX opened 3/28/2024, so its first full month is April 2024. |   |   |   |   |   |   |   |   |   |
| Month end | LKCSX | TLCLX | HSEQX | FFFIX | QGEOX | CVEQX | STUS | KCEI | TBILL1M |
| 2021-10-31 | 6.33 | 8.05 | 6.33 | 6.84 |   | 6.43 | 7.05 | 5.04 | 0 |
| 2021-11-30 | -0.84 | 0.28 | 0.19 | -1.07 |   | -1.02 | -0.87 | -2.54 | 0 |
| 2021-12-31 | 6.52 | 4.31 | 4.43 | 4.4 |   | 4.39 | 4.72 | 5.63 | 0.01 |
| 2022-01-31 | -1.06 | -5.22 | -5.8 | -4.7 |   | -5.22 | -5.49 | 10.55 | 0 |
| 2022-02-28 | -4.37 | -2.99 | -3.55 | -3.26 |   | -2.36 | -2.82 | -7.92 | 0 |
| 2022-03-31 | 5.68 | 3.84 | 4.36 | 4.06 |   | 3.05 | 3.58 | 10.74 | 0.02 |
| 2022-04-30 | -11.6 | -9.7 | -9.96 | -8.9 |   | -9.57 | -8.84 | -11.73 | 0.02 |
| 2022-05-31 | -0.74 | 1.2 | 1.94 | 0.4 |   | 1.67 | 0.33 | -1.12 | 0.04 |
| 2022-06-30 | -10.67 | -8.11 | -8.61 | -8.41 |   | -8.51 | -8.42 | -11.11 | 0.07 |
| 2022-07-31 | 10.69 | 8.14 | 9.47 | 8.98 |   | 7.65 | 9.08 | 13.96 | 0.11 |
| 2022-08-31 | -4.92 | -4.9 | -1.94 | -3.84 |   | -3.62 | -4.01 | -7.08 | 0.17 |
| 2022-09-30 | -10.41 | -9.7 | -7.27 | -9.71 |   | -7.45 | -9.09 | -15.6 | 0.2 |
| 2022-10-31 | 8.38 | 9.28 | 7.3 | 7.97 |   | 8.85 | 8.01 | 8.49 | 0.25 |
| 2022-11-30 | 3.53 | 6.18 | 4.71 | 5.97 |   | 7.16 | 5.61 | 4.95 | 0.3 |
| 2022-12-31 | -6.52 | -5.56 | -6.7 | -6.17 |   | -6.8 | -6.12 | -8.47 | 0.34 |
| 2023-01-31 | 7.08 | 6.46 | 6.31 | 5.94 |   | 6.1 | 6.25 | 7.31 | 0.35 |
| 2023-02-28 | -0.06 | -2.91 | -1.18 | -2.6 |   | -0.41 | -2.38 | 0.6 | 0.34 |
| 2023-03-31 | 6.19 | 4.07 | 2.76 | 3.44 |   | 2.89 | 3.52 | 11.37 | 0.4 |
| 2023-04-30 | 0.69 | 2.93 | 1.33 | 1.96 |   | -0.29 | 1.49 | 0.75 | 0.36 |
| 2023-05-31 | 0.22 | 0.01 | -1.01 | 0.53 |   | 1.75 | 0.59 | -1.85 | 0.37 |
| 2023-06-30 | 10.63 | 6.38 | 7.88 | 6.38 |   | 5.39 | 6.24 | 14.99 | 0.42 |
| 2023-07-31 | 3.37 | 2.58 | 4.23 | 3.24 |   | 4.62 | 3.06 | 2.94 | 0.43 |
| 2023-08-31 | -3.66 | -1.85 | -4.38 | -1.44 |   | -0.64 | -1.71 | -2.46 | 0.44 |
| 2023-09-30 | -5.74 | -4.21 | -4.99 | -5.04 |   | -6.12 | -4.89 | -10.25 | 0.43 |
| 2023-10-31 | -2.45 | -2.36 | -2.75 | -2.29 |   | -4 | -2.29 | -3.71 | 0.45 |
| 2023-11-30 | 12.24 | 9.6 | 9.4 | 8.98 |   | 9.18 | 9.09 | 18.98 | 0.44 |
| 2023-12-31 | 5.95 | 4.53 | 4.8 | 4.62 |   | 3.42 | 4.52 | 10.23 | 0.44 |
| 2024-01-31 | -0.32 | 0.45 | 1.19 | 0.96 |   | 1.8 | 1.57 | -4.68 | 0.45 |
| 2024-02-29 | 4.33 | 5.32 | 5.55 | 5.4 |   | 6.38 | 5.3 | 2.01 | 0.42 |
| 2024-03-31 | 1.19 | 0.79 | 2.91 | 3.55 |   | 2.61 | 3.36 | 1.58 | 0.43 |
| 2024-04-30 | -4.26 | -3.99 | -2.89 | -4.41 | -7.18 | -3.44 | -4.01 | -8.53 | 0.44 |
| 2024-05-31 | 6.12 | 4.67 | 5.95 | 4.76 | 7.83 | 5.45 | 4.85 | 9.67 | 0.44 |
| 2024-06-30 | -0.31 | 3.98 | 0.34 | 3.08 | 1.03 | 2.65 | 3.4 | -7.58 | 0.43 |
| 2024-07-31 | 3.21 | 1.67 | 2.53 | 1.03 | 5.41 | 1.36 | 1.41 | 7.83 | 0.45 |
| 2024-08-31 | 2.05 | 2.41 | 2.12 | 2.54 | 4.47 | 1.92 | 2.36 | -3.84 | 0.45 |
| 2024-09-30 | 5.2 | 1.57 | 0.85 | 1.96 | 3.35 | 2.18 | 2.13 | 7.53 | 0.42 |
| 2024-10-31 | -1.95 | -0.31 | -1.94 | -1.65 | -3.03 | -0.6 | -1.11 | -9.45 | 0.39 |
| 2024-11-30 | 5.87 | 7.34 | 6.34 | 5.97 | 3.82 | 5.59 | 6.08 | 6.6 | 0.37 |
| 2024-12-31 | -2.91 | -3.67 | -1.26 | -2.24 | 0.18 | -2.03 | -2.4 | 0.05 | 0.36 |
| 2025-01-31 | 2.32 | 2.81 | 3.67 | 2.3 | -0.26 | 2.36 | 2.49 | 2.69 | 0.35 |
| 2025-02-28 | 1.74 | 0.28 | -1.73 | -1.17 | -0.8 | -0.93 | -1.28 | 3.29 | 0.32 |
| 2025-03-31 | -0.66 | -5.61 | -5.78 | -5.71 | -3.94 | -5.98 | -5.71 | 4.06 | 0.34 |
| 2025-04-30 | -2.96 | -1.74 | 0.16 | -0.91 | -5.01 | -1.3 | -0.79 | -5.02 | 0.35 |
| 2025-05-31 | 6.24 | 4.51 | 5.85 | 6.02 | 2.84 | 4.08 | 6.01 | 2.38 | 0.35 |
| 2025-06-30 | 1.63 | 6.55 | 4.23 | 5.26 | 4.32 | 3.52 | 4.96 | -0.18 | 0.34 |
| 2025-07-31 | -0.41 | 1.06 | -0.37 | 2.53 | 2.07 | 0.24 | 2.29 | -5.84 | 0.35 |
| 2025-08-31 | 1.53 | 0.05 | 2.28 | 2.07 | 3.04 | 4.17 | 1.86 | 0.13 | 0.36 |
| 2025-09-30 | 2.44 | 4.49 | 3.32 | 3.31 | 0.59 | 3.61 | 3.36 | -4.8 | 0.33 |
| 2025-10-31 | -4.73 | 2.58 | 1.04 | 1.75 | -0.49 | 1.26 | 2.06 | -12.31 | 0.33 |
| 2025-11-30 | -2.61 | 0.44 | 0.06 | 0.07 | -1.16 | -0.43 | 0.38 | -4.03 | 0.31 |
| 2025-12-31 | 0.12 | 0.67 | -1.55 | 0.71 | 3.66 | 0.46 | 0.11 | 7.65 | 0.32 |
| 2026-01-31 | 1.04 | 1.8 | 2.13 | 2.02 | 0.83 | 1.26 | 1.73 | 2.81 | 0.3 |
| 2026-02-28 | -7.29 | -1.92 | -1.16 | -2.42 | -5.91 | -2.47 | -2.22 | -11.23 | 0.27 |
| 2026-03-31 | -4.68 | -3.14 | -2.21 | -3.01 | -4.99 | -2.05 | -3.01 | -10.19 | 0.3 |
| 2026-04-30 | 4.99 | 5.19 | 3.62 | 4.79 | 7.08 | 3.88 | 4.61 | 9.86 | 0.3 |
| 2026-05-31 | 2.44 | 3.04 | 1.87 | 3.25 | 5.96 | 2.36 | 2.79 | 4.01 | 0.29 |
| 2026-06-30 | 2.38 | 1.47 | 0.01 | 1.24 | 1.44 | 0.44 | 0.87 | -2.08 | 0.3 |

… (3 more rows in the original file)

## fund\_holdings\_2026-09-30.xlsx

[Open the file](inputs/fund_holdings_2026-09-30.xlsx) · Excel workbook, 66 KB

**Sheet: LKCSX**

| Larkspur Climate Solutions Fund - Institutional Class (LKCSX) |   |   |   |   |   |
|---|---|---|---|---|---|
| Complete portfolio holdings as of September 30, 2026 (unaudited) |   |   |   |   |   |
| Holding | Ticker | CUSIP | Shares | Market Value (\$) | % of Net Assets |
| Sunward Energy Corp | SNEN | 98138W108 | 336300 | 69328245 | 5.4 |
| Cresthaven Solar Technologies Corp | CRES | 61238G100 | 208100 | 52838671 | 4.11 |
| Solstice Photovoltaics Co | SLSP | 53920H108 | 1085400 | 51578208 | 4.02 |
| Bolton Climate Control Inc | BLT | 70027L105 | 232900 | 49542488 | 3.86 |
| Eastbourne Electric Inc | ESTB | 27862G104 | 200500 | 48687415 | 3.79 |
| Northwind Renewable Partners | NORD | 76710P105 | 1145000 | 43464200 | 3.38 |
| Cleanway Environmental Services Inc | CLN | 53316H100 | 338900 | 43209750 | 3.36 |
| Inverra Power Electronics Corp | INVR | 43637A108 | 859600 | 42687736 | 3.32 |
| Volterra Motor Corp | VLTM | 70059J101 | 339100 | 40515668 | 3.15 |
| Trackwell Solar Structures Inc | TRCS | 47253U108 | 312000 | 33458880 | 2.6 |
| Gridline Transmission Services Corp | GRDL | 11328U105 | 523200 | 32951136 | 2.57 |
| Silverton Analog Inc | SLAN | 11887G109 | 367000 | 30739920 | 2.39 |
| Northern Lakes Energy Corp | NRTL | 37098W104 | 675800 | 30302872 | 2.36 |
| Purewell Water Technologies Corp | PURE | 44302V104 | 471100 | 30023203 | 2.34 |
| Lindqvist Power Systems Corp | LNDP | 47627P108 | 281200 | 29849380 | 2.32 |
| Stackwell Energy Storage Co | STCE | 58876Q101 | 202100 | 29716784 | 2.31 |
| Iberia Renovables SA ADR | IBERY | 50896J100 | 1143400 | 28996624 | 2.26 |
| Lindenwold Gases Co | LIND | 67983N109 | 224800 | 28646264 | 2.23 |
| Clearlake Hydro &amp; Wind Corp | CLRL | 42485A103 | 901400 | 26798622 | 2.09 |
| Marchmont Automation Corp | MRAU | 13507Q103 | 93700 | 26713870 | 2.08 |
| High Plains Yieldco | HGH | 97994W103 | 500800 | 26627536 | 2.07 |
| Solvang Wind Systems A/S ADR | SLVWY | 80214G108 | 2098600 | 23903054 | 1.86 |
| Keystone Water Works | KYWA | 23774R106 | 143100 | 23505606 | 1.83 |
| Switchyard Engineering Inc | SWTE | 44561R109 | 153700 | 23311679 | 1.81 |
| Tessaly Instruments Inc | TESS | 50635B103 | 72500 | 23116625 | 1.8 |
| Yamashiro Battery Corp ADR | YMSHY | 70796H103 | 463100 | 22247324 | 1.73 |
| Riverbend Steel Inc | RIVD | 31156J105 | 240900 | 22003806 | 1.71 |
| Glenmoor Building Efficiency Inc | GLBU | 44096F109 | 574500 | 21819510 | 1.7 |
| Meterworks Smart Grid Inc | MTR | 80307N101 | 298100 | 20539090 | 1.6 |
| Geyserville Geothermal Inc | GYSG | 20533H106 | 474900 | 20458692 | 1.59 |
| Gale Ridge Wind Blades Corp | GALE | 31562A102 | 1534900 | 19953700 | 1.55 |
| Millrace Filtration Corp | MLLF | 28843J100 | 1404000 | 19838520 | 1.54 |
| Loopstone Recycling Corp | LOOE | 81264F107 | 404200 | 19110576 | 1.49 |
| Ampere Creek Battery Corp | AMPC | 78426B107 | 603600 | 17546652 | 1.37 |
| Wickham Insulation Inc | WICK | 23253F102 | 841600 | 16882496 | 1.31 |
| Elbe Thermal Pumps AG ADR | ELBY | 87933U102 | 1353600 | 16730496 | 1.3 |
| Ferrous Reclaim Co | FRRS | 29194T101 | 191400 | 16355130 | 1.27 |
| Sunharbor Residential Solar Inc | SNH | 13255H107 | 3115200 | 16261344 | 1.27 |
| Nordhaven Offshore A/S ADR | NORDY | 41141F100 | 103800 | 16132596 | 1.26 |
| Anodyne Battery Materials Inc | ANBA | 73551A107 | 144200 | 15906702 | 1.24 |
| Timberline Sustainable Forest REIT | TMSU | 26029C105 | 542500 | 14848225 | 1.16 |
| Shoals Cement &amp; Aggregates Corp | SHOA | 90084T106 | 42300 | 14379462 | 1.12 |
| Voltedge Charging Co | VLCH | 41179V100 | 329500 | 14217925 | 1.11 |
| Biomere Renewable Fuels Corp | BMR | 63353R101 | 70800 | 12127332 | 0.94 |
| Hydrostatic Fuel Cell Inc | HYDC | 97402Q102 | 62700 | 11287881 | 0.88 |
| Greenfield Electrolyzer Inc | GRED | 83892M108 | 731900 | 10151453 | 0.79 |
| Keating Pump &amp; Flow Co | KTPU | 74179Y105 | 80900 | 8319756 | 0.65 |
| Fairmont Government Money Market Fund, Institutional | FGIXX | 31846V336 | 28584910 | 28,584,909.76 | 2.23 |
| Other assets less liabilities |   |   |   | -1,618,013.76 | -0.13 |
| Total net assets |   |   |   | 1284600000 | 100 |
| Holdings are subject to change and are not a recommendation to buy or sell any security. |   |   |   |   |   |

**Sheet: TLCLX**

| TILLERY FUNDS \| Low Carbon Leaders Fund, Class I |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Month-end holdings 09/30/2026 |   |   |   |   |   |   |   |
| Symbol | CUSIP | Security Description | Sector | Quantity | Price | Market Value | Weight |
| CORE | 61098K100 | CORVANE SYSTEMS CORP | Information Technology | 2581100 | 117.21 | 302530731 | 0.0885 |
| ALDE/C | 26559H201 | ALDERWICK HOLDINGS CL C | Communication Services | 900200 | 154.82 | 139368964 | 0.0408 |
| TRSE | 91720C101 | TRIADYNE SEMICONDUCTOR INC | Information Technology | 791800 | 170.01 | 134613918 | 0.0394 |
| VLTM | 70059J101 | VOLTERRA MOTOR CORP | Consumer Discretionary | 1095100 | 119.48 | 130842548 | 0.0383 |
| WHS | 74794Y100 | WHEELWRIGHT STORES | Consumer Staples | 680700 | 142.42 | 96945294 | 0.0284 |
| CONC | 14767Q106 | CONCOURSE SOCIAL INC | Communication Services | 2049600 | 46.46 | 95224416 | 0.0279 |
| FRST | 16279Y105 | FIRST COMMONWEALTH UNION BANCORP | Financials | 858600 | 102.1 | 87663060 | 0.0256 |
| ASHG | 83899P104 | ASHGROVE SOFTWARE INC | Information Technology | 485600 | 176.62 | 85766672 | 0.0251 |
| MRDC | 29028A104 | MERIDOR COMMERCE CO | Consumer Discretionary | 159700 | 476.76 | 76138572 | 0.0223 |
| SLAN | 11887G109 | SILVERTON ANALOG INC | Information Technology | 873800 | 83.76 | 73189488 | 0.0214 |
| LUMR | 15747X103 | LUMENOR DEVICES INC | Information Technology | 263000 | 257.43 | 67704090 | 0.0198 |
| PELL | 70351B103 | PELLWORTH MICRO CO | Information Technology | 1418100 | 47.67 | 67600827 | 0.0198 |
| CLT | 84893F100 | CALDWELL TURBINE CORP | Industrials | 460700 | 145.78 | 67160846 | 0.0197 |
| VLDN | 40010B109 | VELDANE SOFTWARE INC | Information Technology | 250800 | 266.02 | 66717816 | 0.0195 |
| UNSM | 43216B105 | UNISON MANAGED HEALTH CORP | Health Care | 152700 | 398.27 | 60815829 | 0.0178 |
| ELWY | 86721W106 | ELWYN &amp; HART PHARMACEUTICALS INC | Health Care | 352900 | 171.96 | 60684684 | 0.0178 |
| BLL | 22407F109 | BELLWETHER COMMUNICATIONS INC | Communication Services | 549900 | 109.72 | 60335028 | 0.0177 |
| CRP | 14537L106 | CARDINAL PAYMENT NETWORKS CORP | Financials | 160900 | 354.07 | 56969863 | 0.0167 |
| TRWI | 31680Q104 | TRANS-CONTINENTAL WIRELESS INC | Communication Services | 402600 | 139.81 | 56287506 | 0.0165 |
| KNDA | 81423S107 | KINNARD DATA SYSTEMS CO | Information Technology | 398600 | 140.56 | 56027216 | 0.0164 |
| HRTH | 29436T109 | HEARTH &amp; LEVEL HOME CENTERS CORP | Consumer Discretionary | 288800 | 188.97 | 54574536 | 0.016 |
| MERE | 24903C101 | MERIDALE BANK CORP | Financials | 286600 | 182.66 | 52350356 | 0.0153 |
| QUOT | 39289L103 | QUORIENT CORP | Information Technology | 653600 | 78.36 | 51216096 | 0.015 |
| PLST | 27583S106 | PLAYHOUSE STREAMING CORP | Communication Services | 277200 | 184.75 | 51212700 | 0.015 |
| WNS | 58074Z101 | WAINSCOTT MORROW GROUP | Financials | 146100 | 346.74 | 50658714 | 0.0148 |
| OSTR | 91086T102 | OSTRANDER NETWORKS CORP | Information Technology | 91900 | 531.41 | 48836579 | 0.0143 |
| ANCA | 17267A109 | ANSLEY CARD SERVICES INC | Financials | 668200 | 66.53 | 44455346 | 0.013 |
| EVR | 48711X106 | EVERGATE SENIOR LIVING INC | Real Estate | 176400 | 231.17 | 40778388 | 0.0119 |
| MRC | 28057L106 | MERRIVALE CLOUD INC | Information Technology | 370500 | 109.62 | 40614210 | 0.0119 |
| SPIE | 35971C104 | SPIRE TOWER REIT | Real Estate | 337600 | 119.54 | 40356704 | 0.0118 |
| BURS | 62229X102 | BURGERHAUS INTERNATIONAL INC | Consumer Discretionary | 436400 | 91.4 | 39886960 | 0.0117 |
| STHF | 14592Q107 | SOUTHLINE FINANCIAL CORP | Financials | 189300 | 203.89 | 38596377 | 0.0113 |
| TLTR | 18866W104 | TOLLGATE TRAVEL INC | Consumer Discretionary | 472700 | 79.96 | 37797092 | 0.0111 |
| HRMN | 45230N106 | HARMON PIKE TECHNOLOGIES INC | Information Technology | 358200 | 102.48 | 36708336 | 0.0107 |
| ELLI | 53894S106 | ELLICOTT RATINGS INC | Financials | 446600 | 71.87 | 32097142 | 0.0094 |
| LRD | 62637W100 | LARKMOOR DATA INC | Information Technology | 160200 | 184.02 | 29480004 | 0.0086 |
| HLO | 16079X109 | HELMSLEY OPTICAL CO | Information Technology | 267000 | 105.94 | 28285980 | 0.0083 |
| GLL | 28993Q102 | GALLERIA PROPERTY GROUP | Real Estate | 125300 | 224.1 | 28079730 | 0.0082 |
| OPLS | 21298X104 | OPALRIDGE SECURITY INC | Information Technology | 62400 | 445.79 | 27817296 | 0.0081 |
| MERR | 20008U103 | MERROW LABORATORIES CORP | Health Care | 352900 | 78.65 | 27755585 | 0.0081 |
| NORB | 19350A103 | NORBECK MATERIALS TECH INC | Information Technology | 129100 | 213.72 | 27591252 | 0.0081 |
| GRTL | 38059K105 | GREAT LAKES MOTOR COMPANY | Consumer Discretionary | 201200 | 135.83 | 27328996 | 0.008 |
| DNFL | 77183H109 | DANFORTH LIFE SCIENCES INC | Health Care | 94600 | 281.14 | 26595844 | 0.0078 |
| STRB | 57724W104 | STRIDEWELL BRANDS CORP | Consumer Discretionary | 228700 | 111.47 | 25493189 | 0.0075 |
| PNRS | 64361H101 | PIONEER SNACK &amp; BEVERAGE CO | Consumer Staples | 145300 | 175.32 | 25473996 | 0.0075 |
| REDN | 55917P100 | REDFERN ALTERNATIVE PARTNERS | Financials | 1158900 | 21.62 | 25055418 | 0.0073 |
| MILK | 31474M103 | MILLBROOK DRUG DISTRIBUTION CORP | Health Care | 133800 | 185.15 | 24773070 | 0.0073 |
| SHC | 21338V100 | SHERBROOKE COATINGS CORP | Materials | 83800 | 293.23 | 24572674 | 0.0072 |
| STRT | 37160P102 | STRATTON VALE SOFTWARE INC | Information Technology | 176300 | 138.85 | 24479255 | 0.0072 |
| IRN | 95876A108 | IRONWOOD EQUIPMENT CORP | Industrials | 195300 | 123.51 | 24121503 | 0.0071 |
| HNY | 25364Q109 | HONEYFORD CONTROLS INC | Industrials | 579500 | 40.43 | 23429185 | 0.0069 |
| BLT | 70027L105 | BOLTON CLIMATE CONTROL INC | Industrials | 109600 | 212.72 | 23314112 | 0.0068 |
| AMBR | 82850A106 | AMBERLEY STAFFING CO | Industrials | 111800 | 204.05 | 22812790 | 0.0067 |
| UNN | 82963J101 | UNION PRAIRIE BANCORP | Financials | 61600 | 363.41 | 22386056 | 0.0066 |
| ORR | 39351H105 | ORRIN PHARMA CORP | Health Care | 289600 | 75.07 | 21740272 | 0.0064 |
| PNN | 69434A108 | PENNY &amp; LANE OFF-PRICE INC | Consumer Discretionary | 237100 | 86.25 | 20449875 | 0.006 |
| HMS | 36239H109 | HOMESTEAD APARTMENT TRUST | Real Estate | 156100 | 129.7 | 20246170 | 0.0059 |

… (22 more rows in the original file)

**Sheet: HSEQX**

| Harrow Street Sustainable Equity Fund (HSEQX) |   |   |   |   |   |
|---|---|---|---|---|---|
| Portfolio holdings 9/30/26 |   |   |   |   |   |
| Security | Ticker | CUSIP | Sector | Shares | Value (\$) |
| Alderwick Holdings Cl A | ALDE | 26559H102 | Communication Services | 195600 | 30102840 |
| Aldous Tool Works | ALDS | 20411Z103 | Industrials | 53600 | 5445760 |
| Amberley Staffing Co | AMBR | 82850A106 | Industrials | 37800 | 7713090 |
| Ashgrove Software Inc | ASHG | 83899P104 | Information Technology | 147000 | 25963140 |
| Beacon Office Properties Inc | BCN | 34381M109 | Real Estate | 49200 | 6793536 |
| Caldwell Turbine Corp | CLT | 84893F100 | Industrials | 189000 | 27552420 |
| Cardinal Payment Networks Corp | CRP | 14537L106 | Financials | 46200 | 16358034 |
| Cleanway Environmental Services Inc | CLN | 53316H100 | Industrials | 70700 | 9014250 |
| Concourse Social Inc | CONC | 14767Q106 | Communication Services | 377100 | 17520066 |
| Corvane Systems Corp | CORE | 61098K100 | Information Technology | 375500 | 44012355 |
| Crossett Containerboard Corp | CRS | 35265A103 | Materials | 94700 | 3770954 |
| Cumberland Regional Bank Inc | CMBR | 57890M104 | Financials | 37400 | 5954454 |
| Dentressa Inc | DNT | 19185A104 | Consumer Staples | 19400 | 8160998 |
| Dunmore Storage Co | DNM | 93101U106 | Information Technology | 140400 | 11727612 |
| Duquette Energy Co | DQTE | 70436R107 | Utilities | 311000 | 10163480 |
| Elwyn &amp; Hart Pharmaceuticals Inc | ELWY | 86721W106 | Health Care | 104700 | 18004212 |
| Evergate Senior Living Inc | EVR | 48711X106 | Real Estate | 35600 | 8229652 |
| First Commonwealth Union Bancorp | FRST | 16279Y105 | Financials | 145800 | 14886180 |
| Galen Ridge Biosciences Corp | GLN | 94347A102 | Health Care | 90800 | 8731328 |
| Garnock Microdevices Inc | GARK | 95510Y108 | Information Technology | 26900 | 8571685 |
| Great Northern &amp; Pacific Railway Inc | GREA | 62439R101 | Industrials | 114000 | 11533380 |
| Gulf Trunk Pipelines Co | GLF | 91749X102 | Energy | 72000 | 8227440 |
| Harmon Pike Technologies Inc | HRMN | 45230N106 | Information Technology | 94200 | 9653616 |
| Hearth &amp; Level Home Centers Corp | HRTH | 29436T109 | Consumer Discretionary | 92000 | 17385240 |
| Hollander Whitlock Holdings | HLW | 72413B105 | Financials | 165100 | 21076666 |
| Honeyford Controls Inc | HNY | 25364Q109 | Industrials | 142200 | 5749146 |
| Ironbridge Health Corp | IRHE | 90063W104 | Health Care | 185900 | 9166729 |
| Kingsley Homes Corp | KINY | 24102H109 | Consumer Discretionary | 26600 | 8006068 |
| Kinnard Data Systems Co | KNDA | 81423S107 | Information Technology | 133500 | 18764760 |
| Linden Life Corp | LNLI | 98945G106 | Financials | 53900 | 7763756 |
| Lumenor Devices Inc | LUMR | 15747X103 | Information Technology | 108600 | 27956898 |
| Marlowe Trust Company | MARL | 17633Z101 | Financials | 126400 | 9052768 |
| Meridor Commerce Co | MRDC | 29028A104 | Consumer Discretionary | 75600 | 36043056 |
| Merrivale Cloud Inc | MRC | 28057L106 | Information Technology | 121100 | 13274982 |
| Norwell Orthopedics Inc | NRWO | 46298J102 | Health Care | 26900 | 6472947 |
| Orchard Lane Organic Foods Inc | ORCD | 61097V107 | Consumer Staples | 222700 | 3191291 |
| Orrin Pharma Corp | ORR | 39351H105 | Health Care | 104000 | 7807280 |
| Ostrander Networks Corp | OSTR | 91086T102 | Information Technology | 28500 | 15145185 |
| Pacific Meridian Oil Corp | PCFM | 46517M100 | Energy | 145900 | 13023034 |
| Palisade Hotels Inc | PLH | 26894X101 | Consumer Discretionary | 38200 | 8918554 |
| Paragon Consulting Engineers Inc | PARA | 64644A105 | Industrials | 37600 | 3767896 |
| Pellworth Micro Co | PELL | 70351B103 | Information Technology | 453500 | 21618345 |
| Pembury Sensors Corp | PEMB | 96259W105 | Information Technology | 135400 | 11301838 |
| Playhouse Streaming Corp | PLST | 27583S106 | Communication Services | 77000 | 14225750 |
| Prairie Harvest Meats Corp | PRHA | 54929V106 | Consumer Staples | 143700 | 6670554 |
| Prairie State Tractor Inc | PRRS | 77386B107 | Industrials | 42300 | 8213814 |
| Proctor Lyle Inc | PRCT | 67726G106 | Consumer Staples | 115300 | 14924432 |
| Quorient Corp | QUOT | 39289L103 | Information Technology | 175000 | 13713000 |
| Sherbrooke Coatings Corp | SHC | 21338V100 | Materials | 37100 | 10878833 |
| Shoals Cement &amp; Aggregates Corp | SHOA | 90084T106 | Materials | 12800 | 4351232 |
| Stridewell Brands Corp | STRB | 57724W104 | Consumer Discretionary | 68800 | 7669136 |
| Sunbelt Equipment Rental Co | SUNB | 76856M106 | Industrials | 48900 | 12134535 |
| Sunward Energy Corp | SNEN | 98138W108 | Utilities | 67200 | 13853280 |
| Sweetwater Confections Inc | SWTC | 30288B105 | Consumer Staples | 20600 | 6168670 |
| Thackeray Scientific Inc | THAY | 91089G107 | Health Care | 155100 | 10570065 |
| Triadyne Semiconductor Inc | TRSE | 91720C101 | Information Technology | 218600 | 37164186 |
| Unison Managed Health Corp | UNSM | 43216B105 | Health Care | 36800 | 14656336 |

… (10 more rows in the original file)

**Sheet: FFFIX**

| Fernhill Fossil Free Index Fund |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fund Holdings as of 30-Sep-26 |   |   |   |   |   |   |   |   |   |   |   |
| Ticker | Name | Sector | Asset Class | Market Value | Weight (%) | Notional Value | Shares | CUSIP | Price | Location | Currency |
| CORE | CORVANE SYSTEMS CORP | Information Technology | Equity | 480,843,827.73 | 8.1062 | 480,843,827.73 | 4102413 | 61098K100 | 117.21 | United States | USD |
| LUMR | LUMENOR DEVICES INC | Information Technology | Equity | 218,957,086.50 | 3.6912 | 218,957,086.50 | 850550 | 15747X103 | 257.43 | United States | USD |
| MRDC | MERIDOR COMMERCE CO | Consumer Discretionary | Equity | 192,798,406.68 | 3.2502 | 192,798,406.68 | 404393 | 29028A104 | 476.76 | United States | USD |
| TRSE | TRIADYNE SEMICONDUCTOR INC | Information Technology | Equity | 169,443,696.69 | 2.8565 | 169,443,696.69 | 996669 | 91720C101 | 170.01 | United States | USD |
| HLW | HOLLANDER WHITLOCK HOLDINGS | Financials | Equity | 158,588,698.84 | 2.6735 | 158,588,698.84 | 1242274 | 72413B105 | 127.66 | United States | USD |
| ALDE | ALDERWICK HOLDINGS CL A | Communication Services | Equity | 135,056,637.90 | 2.2768 | 135,056,637.90 | 877561 | 26559H102 | 153.9 | United States | USD |
| ASHG | ASHGROVE SOFTWARE INC | Information Technology | Equity | 118,761,407.44 | 2.0021 | 118,761,407.44 | 672412 | 83899P104 | 176.62 | United States | USD |
| ALDEC | ALDERWICK HOLDINGS CL C | Communication Services | Equity | 115,048,290.20 | 1.9395 | 115,048,290.20 | 743110 | 26559H201 | 154.82 | United States | USD |
| ELWY | ELWYN &amp; HART PHARMACEUTICALS INC | Health Care | Equity | 114396390 | 1.9285 | 114396390 | 665250 | 86721W106 | 171.96 | United States | USD |
| CONC | CONCOURSE SOCIAL INC | Communication Services | Equity | 102,735,650.66 | 1.732 | 102,735,650.66 | 2211271 | 14767Q106 | 46.46 | United States | USD |
| PELL | PELLWORTH MICRO CO | Information Technology | Equity | 99,188,399.10 | 1.6722 | 99,188,399.10 | 2080730 | 70351B103 | 47.67 | United States | USD |
| KNDA | KINNARD DATA SYSTEMS CO | Information Technology | Equity | 89,876,312.96 | 1.5152 | 89,876,312.96 | 639416 | 81423S107 | 140.56 | United States | USD |
| WHS | WHEELWRIGHT STORES | Consumer Staples | Equity | 83,463,531.96 | 1.407 | 83,463,531.96 | 586038 | 74794Y100 | 142.42 | United States | USD |
| VLTM | VOLTERRA MOTOR CORP | Consumer Discretionary | Equity | 83,461,320.24 | 1.407 | 83,461,320.24 | 698538 | 70059J101 | 119.48 | United States | USD |
| OSTR | OSTRANDER NETWORKS CORP | Information Technology | Equity | 81,354,088.31 | 1.3715 | 81,354,088.31 | 153091 | 91086T102 | 531.41 | United States | USD |
| FRST | FIRST COMMONWEALTH UNION BANCORP | Financials | Equity | 79291881 | 1.3367 | 79291881 | 776610 | 16279Y105 | 102.1 | United States | USD |
| VLDN | VELDANE SOFTWARE INC | Information Technology | Equity | 75,373,308.74 | 1.2707 | 75,373,308.74 | 283337 | 40010B109 | 266.02 | United States | USD |
| UNSM | UNISON MANAGED HEALTH CORP | Health Care | Equity | 70,956,181.47 | 1.1962 | 70,956,181.47 | 178161 | 43216B105 | 398.27 | United States | USD |
| CLT | CALDWELL TURBINE CORP | Industrials | Equity | 68,073,137.24 | 1.1476 | 68,073,137.24 | 466958 | 84893F100 | 145.78 | United States | USD |
| CRP | CARDINAL PAYMENT NETWORKS CORP | Financials | Equity | 67,479,722.81 | 1.1376 | 67,479,722.81 | 190583 | 14537L106 | 354.07 | United States | USD |
| HRTH | HEARTH &amp; LEVEL HOME CENTERS CORP | Consumer Discretionary | Equity | 63,721,061.94 | 1.0742 | 63,721,061.94 | 337202 | 29436T109 | 188.97 | United States | USD |
| PLST | PLAYHOUSE STREAMING CORP | Communication Services | Equity | 60121345 | 1.0135 | 60121345 | 325420 | 27583S106 | 184.75 | United States | USD |
| QUOT | QUORIENT CORP | Information Technology | Equity | 58615239 | 0.9881 | 58615239 | 748025 | 39289L103 | 78.36 | United States | USD |
| HRMN | HARMON PIKE TECHNOLOGIES INC | Information Technology | Equity | 56,769,000.96 | 0.957 | 56,769,000.96 | 553952 | 45230N106 | 102.48 | United States | USD |
| MERE | MERIDALE BANK CORP | Financials | Equity | 55,037,832.58 | 0.9278 | 55,037,832.58 | 301313 | 24903C101 | 182.66 | United States | USD |
| SLAN | SILVERTON ANALOG INC | Information Technology | Equity | 50,259,266.64 | 0.8473 | 50,259,266.64 | 600039 | 11887G109 | 83.76 | United States | USD |
| IRN | IRONWOOD EQUIPMENT CORP | Industrials | Equity | 45,194,408.67 | 0.7619 | 45,194,408.67 | 365917 | 95876A108 | 123.51 | United States | USD |
| MRC | MERRIVALE CLOUD INC | Information Technology | Equity | 44,362,117.80 | 0.7479 | 44,362,117.80 | 404690 | 28057L106 | 109.62 | United States | USD |
| BURS | BURGERHAUS INTERNATIONAL INC | Consumer Discretionary | Equity | 43,644,231.20 | 0.7358 | 43,644,231.20 | 477508 | 62229X102 | 91.4 | United States | USD |
| BRCK | BRACKEN CIRCUIT CORP | Information Technology | Equity | 42,448,911.05 | 0.7156 | 42,448,911.05 | 354835 | 40355T103 | 119.63 | United States | USD |
| BRND | BRANDT KESSLER INC | Health Care | Equity | 41,681,983.04 | 0.7027 | 41,681,983.04 | 362326 | 83795W104 | 115.04 | United States | USD |
| PRCT | PROCTOR LYLE INC | Consumer Staples | Equity | 39,648,766.40 | 0.6684 | 39,648,766.40 | 306310 | 67726G106 | 129.44 | United States | USD |
| TRWI | TRANS-CONTINENTAL WIRELESS INC | Communication Services | Equity | 39,629,983.36 | 0.6681 | 39,629,983.36 | 283456 | 31680Q104 | 139.81 | United States | USD |
| OPLS | OPALRIDGE SECURITY INC | Information Technology | Equity | 38,996,371.83 | 0.6574 | 38,996,371.83 | 87477 | 21298X104 | 445.79 | United States | USD |
| ANCA | ANSLEY CARD SERVICES INC | Financials | Equity | 38,637,497.09 | 0.6514 | 38,637,497.09 | 580753 | 17267A109 | 66.53 | United States | USD |
| TESS | TESSALY INSTRUMENTS INC | Information Technology | Equity | 38,590,096.65 | 0.6506 | 38,590,096.65 | 121029 | 50635B103 | 318.85 | United States | USD |
| WNS | WAINSCOTT MORROW GROUP | Financials | Equity | 38,197,571.88 | 0.644 | 38,197,571.88 | 110162 | 58074Z101 | 346.74 | United States | USD |
| BLL | BELLWETHER COMMUNICATIONS INC | Communication Services | Equity | 36,847,816.20 | 0.6212 | 36,847,816.20 | 335835 | 22407F109 | 109.72 | United States | USD |
| STHF | SOUTHLINE FINANCIAL CORP | Financials | Equity | 36,664,723.14 | 0.6181 | 36,664,723.14 | 179826 | 14592Q107 | 203.89 | United States | USD |
| CATH | CATHCART LITHOGRAPHY INC | Information Technology | Equity | 35,783,619.20 | 0.6032 | 35,783,619.20 | 105280 | 77084X104 | 339.89 | United States | USD |
| WHRF | WHARFSIDE WAREHOUSE CLUB CORP | Consumer Staples | Equity | 35689741 | 0.6017 | 35689741 | 170650 | 87301N102 | 209.14 | United States | USD |
| TLTR | TOLLGATE TRAVEL INC | Consumer Discretionary | Equity | 35,409,406.44 | 0.5969 | 35,409,406.44 | 442839 | 18866W104 | 79.96 | United States | USD |
| SNEN | SUNWARD ENERGY CORP | Utilities | Equity | 35,245,053.20 | 0.5942 | 35,245,053.20 | 170968 | 98138W108 | 206.15 | United States | USD |
| MERR | MERROW LABORATORIES CORP | Health Care | Equity | 34,673,560.35 | 0.5845 | 34,673,560.35 | 440859 | 20008U103 | 78.65 | United States | USD |
| AVT | AVONLEA THERAPEUTICS CORP | Health Care | Equity | 34,629,554.88 | 0.5838 | 34,629,554.88 | 255833 | 48073X108 | 135.36 | United States | USD |
| DNM | DUNMORE STORAGE CO | Information Technology | Equity | 34,472,162.76 | 0.5811 | 34,472,162.76 | 412692 | 93101U106 | 83.53 | United States | USD |
| TRL | TRANSIT LOGISTICS REALTY CO | Real Estate | Equity | 32,342,604.84 | 0.5452 | 32,342,604.84 | 192998 | 44351Z105 | 167.58 | United States | USD |
| THVA | THORNBURY &amp; VANCE | Financials | Equity | 30,641,256.68 | 0.5166 | 30,641,256.68 | 513598 | 27788L104 | 59.66 | United States | USD |
| FAIE | FAIRLANE PAYMENTS SOFTWARE INC | Information Technology | Equity | 30,327,277.68 | 0.5113 | 30,327,277.68 | 190092 | 19942L104 | 159.54 | United States | USD |
| NORB | NORBECK MATERIALS TECH INC | Information Technology | Equity | 30,012,699.60 | 0.506 | 30,012,699.60 | 140430 | 19350A103 | 213.72 | United States | USD |
| GREA | GREAT NORTHERN &amp; PACIFIC RAILWAY INC | Industrials | Equity | 29,899,579.46 | 0.5041 | 29,899,579.46 | 295538 | 62439R101 | 101.17 | United States | USD |
| SBLC | SABLECREST INC | Information Technology | Equity | 28,299,530.25 | 0.4771 | 28,299,530.25 | 204255 | 49413L101 | 138.55 | United States | USD |
| THAY | THACKERAY SCIENTIFIC INC | Health Care | Equity | 28,163,805.30 | 0.4748 | 28,163,805.30 | 413262 | 91089G107 | 68.15 | United States | USD |
| INS | INVERLEITH SYSTEMS INC | Information Technology | Equity | 27,989,417.50 | 0.4718 | 27,989,417.50 | 92527 | 13157K109 | 302.5 | United States | USD |
| KYS | KEYSTEAD INSURANCE GROUP | Financials | Equity | 27,016,407.73 | 0.4555 | 27,016,407.73 | 291031 | 28871M108 | 92.83 | United States | USD |
| CRL | CAROLINA COLA INC | Consumer Staples | Equity | 26,791,301.11 | 0.4517 | 26,791,301.11 | 163751 | 15061F100 | 163.61 | United States | USD |
| PEMB | PEMBURY SENSORS CORP | Information Technology | Equity | 26,680,100.39 | 0.4498 | 26,680,100.39 | 319637 | 96259W105 | 83.47 | United States | USD |

… (125 more rows in the original file)

**Sheet: QGEOX**

| Quillen Global Environment Opportunities Fund |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All holdings, 30 September 2026, USD |   |   |   |   |   |   |   |
| # | Company | Country | Ticker | CUSIP | Shares held | Market value (USD) | % of fund |
| 1 | Rhone Electrique SA ADR | France | RHEY | 45024X104 | 917300 | 20474136 | 4.89 |
| 2 | Formosa Wafer Co Ltd ADR | Taiwan | FORMY | 52303F101 | 624700 | 18903422 | 4.52 |
| 3 | Iberia Renovables SA ADR | Spain | IBERY | 50896J100 | 735200 | 18644672 | 4.46 |
| 4 | Solvang Wind Systems A/S ADR | Denmark | SLVWY | 80214G108 | 1625000 | 18508750 | 4.42 |
| 5 | Nordhaven Offshore A/S ADR | Denmark | NORDY | 41141F100 | 114000 | 17717880 | 4.24 |
| 6 | Yamashiro Battery Corp ADR | Japan | YMSHY | 70796H103 | 328600 | 15785944 | 3.77 |
| 7 | Helvetia Water Systems AG ADR | Switzerland | HELVY | 23319F104 | 501400 | 15042000 | 3.6 |
| 8 | Elbe Thermal Pumps AG ADR | Germany | ELBY | 87933U102 | 1197200 | 14797392 | 3.54 |
| 9 | Corvane Systems Corp | United States | CORE | 61098K100 | 117800 | 13807338 | 3.3 |
| 10 | Kitagawa Rail Equipment Corp ADR | Japan | KITAY | 27095M100 | 564200 | 13078156 | 3.13 |
| 11 | Brabant Recycling NV ADR | Netherlands | BRBNY | 47851U104 | 392700 | 11608212 | 2.78 |
| 12 | Leinster Insulation plc ADR | Ireland | LNSY | 83621P109 | 424800 | 11121264 | 2.66 |
| 13 | Eastbourne Electric Inc | United States | ESTB | 27862G104 | 45700 | 11097331 | 2.65 |
| 14 | Bolton Climate Control Inc | United States | BLT | 70027L105 | 51000 | 10848720 | 2.59 |
| 15 | Tasman Wind Farms Ltd ADR | New Zealand | TSMY | 31429F104 | 255800 | 10592678 | 2.53 |
| 16 | Maple Hydro Infrastructure Inc | Canada | MPL | 58056Z103 | 120600 | 10447578 | 2.5 |
| 17 | Great Northern &amp; Pacific Railway Inc | United States | GREA | 62439R101 | 100900 | 10208053 | 2.44 |
| 18 | Cleanway Environmental Services Inc | United States | CLN | 53316H100 | 79400 | 10123500 | 2.42 |
| 19 | Purewell Water Technologies Corp | United States | PURE | 44302V104 | 157200 | 10018356 | 2.4 |
| 20 | Thackeray Scientific Inc | United States | THAY | 91089G107 | 147000 | 10018050 | 2.39 |
| 21 | Hanseong Cell Co Ltd ADR | South Korea | HNSNY | 23648T106 | 189200 | 9872456 | 2.36 |
| 22 | Cresthaven Solar Technologies Corp | United States | CRES | 61238G100 | 34100 | 8658331 | 2.07 |
| 23 | Sao Vicente Bioenergia SA ADR | Brazil | SVIY | 63976N107 | 101200 | 8584796 | 2.05 |
| 24 | Ecolane Hygiene Inc | United States | ECH | 24799B100 | 18700 | 8457636 | 2.02 |
| 25 | Aurland Aluminium ASA ADR | Norway | ARAY | 40169J101 | 138700 | 8355288 | 2 |
| 26 | Inverra Power Electronics Corp | United States | INVR | 43637A108 | 148600 | 7379476 | 1.76 |
| 27 | Brightfield Agri-Sensors Corp | United States | BRAG | 61789W108 | 281000 | 7067150 | 1.69 |
| 28 | Transit Logistics Realty Co | United States | TRL | 44351Z105 | 38400 | 6435072 | 1.54 |
| 29 | Delmar Water Meters Inc | United States | DLMR | 90814W106 | 35400 | 6250224 | 1.49 |
| 30 | Equipoint Data Centers Inc | United States | EQPN | 39353N100 | 146700 | 6137928 | 1.47 |
| 31 | Midland Waste Systems Corp | United States | MDL | 91277Y100 | 47300 | 6134337 | 1.47 |
| 32 | Culvert &amp; Main Pipe Inc | United States | CLV | 81563W108 | 38300 | 6059826 | 1.45 |
| 33 | Autley Components Inc | United States | ATL | 34744M101 | 7300 | 5811311 | 1.39 |
| 34 | Carbonway Capture Corp | United States | CARY | 80033R103 | 143600 | 5587476 | 1.34 |
| 35 | Goldenrod Ingredients Inc | United States | GLIN | 54035T102 | 44300 | 5334606 | 1.28 |
| 36 | Tri-County Water Service Corp | United States | TRCW | 78849U104 | 76800 | 4952832 | 1.18 |
| 37 | Ampere Creek Battery Corp | United States | AMPC | 78426B107 | 170200 | 4947714 | 1.18 |
| 38 | Greenfield Electrolyzer Inc | United States | GRED | 83892M108 | 306700 | 4253929 | 1.02 |
| 39 | Arbor Glen LED Lighting Inc | United States | ARB | 96716Q105 | 41600 | 3901248 | 0.93 |
| 40 | Larimer Precision Inc | United States | LARI | 66397W101 | 31000 | 3859190 | 0.92 |
| 41 | Orchard Lane Organic Foods Inc | United States | ORCD | 61097V107 | 225000 | 3224250 | 0.77 |
|   | Cash and other net assets |   |   |   |   | 14191492 | 3.39 |
| Non-US companies are held through American Depositary Receipts. |   |   |   |   |   |   |   |

**Sheet: CVEQX**

| Covenant Values Equity Fund, Institutional (CVEQX) |   |   |   |   |   |
|---|---|---|---|---|---|
| Schedule of holdings by sector, September 30, 2026 |   |   |   |   |   |
| Security | Ticker | CUSIP | Shares | Value | % Net Assets |
| Communication Services |   |   |   |   |   |
| Alderwick Holdings Cl A | ALDE | 26559H102 | 161900 | 24916410 | 2.25 |
| Concourse Social Inc | CONC | 14767Q106 | 480800 | 22337968 | 2.02 |
| Alderwick Holdings Cl C | ALDE.C | 26559H201 | 137100 | 21225822 | 1.92 |
| Playhouse Streaming Corp | PLST | 27583S106 | 95900 | 17717525 | 1.6 |
| Cablestone Corp | CBLS | 94030B102 | 48700 | 7347856 | 0.66 |
| Arcadia Interactive Games Inc | ARIN | 57581P101 | 44700 | 6002316 | 0.54 |
| Consumer Discretionary |   |   |   |   |   |
| Meridor Commerce Co | MRDC | 29028A104 | 68500 | 32658060 | 2.95 |
| Burgerhaus International Inc | BURS | 62229X102 | 254200 | 23233880 | 2.1 |
| Hearth &amp; Level Home Centers Corp | HRTH | 29436T109 | 103500 | 19558395 | 1.77 |
| Volterra Motor Corp | VLTM | 70059J101 | 126900 | 15162012 | 1.37 |
| Copperkettle Coffee Corp | CPC | 98137J108 | 85800 | 7194330 | 0.65 |
| Palisade Hotels Inc | PLH | 26894X101 | 26700 | 6233649 | 0.56 |
| Kingsley Homes Corp | KINY | 24102H109 | 18000 | 5417640 | 0.49 |
| Autley Components Inc | ATL | 34744M101 | 5700 | 4537599 | 0.41 |
| Bellmeade Resorts Corp | BLLR | 86092W107 | 16400 | 4505900 | 0.41 |
| Tamarack Outfitters Corp | TAMA | 39379N100 | 118800 | 4439556 | 0.4 |
| Larrabee Homebuilders Co | LRRH | 49823J100 | 28500 | 3860610 | 0.35 |
| Azure Crossing Cruise Lines | AZUE | 17407M104 | 18800 | 3528384 | 0.32 |
| Seneca Falls Education Inc | SNF | 46731U102 | 23800 | 2949772 | 0.27 |
| Consumer Staples |   |   |   |   |   |
| Wheelwright Stores | WHS | 74794Y100 | 91100 | 12974462 | 1.17 |
| Carolina Cola Inc | CRL | 15061F100 | 61700 | 10094737 | 0.91 |
| Sweetwater Confections Inc | SWTC | 30288B105 | 29100 | 8713995 | 0.79 |
| Pioneer Snack &amp; Beverage Co | PNRS | 64361H101 | 41100 | 7205652 | 0.65 |
| Goldenrod Ingredients Inc | GLIN | 54035T102 | 33000 | 3973860 | 0.36 |
| Bluestem Mills Corp | BLSM | 25897P107 | 9500 | 3869065 | 0.35 |
| Energy |   |   |   |   |   |
| Tri-Rivers Midstream Co | TRRV | 34698S104 | 80400 | 9600564 | 0.87 |
| Bayou Refining Inc | BYR | 52781C109 | 6900 | 5657793 | 0.51 |
| Financials |   |   |   |   |   |
| Hollander Whitlock Holdings | HLW | 72413B105 | 201000 | 25659660 | 2.32 |
| First Commonwealth Union Bancorp | FRST | 16279Y105 | 193300 | 19735930 | 1.78 |
| Meridale Bank Corp | MERE | 24903C101 | 69700 | 12731402 | 1.15 |
| Cardinal Payment Networks Corp | CRP | 14537L106 | 30300 | 10728321 | 0.97 |
| Southline Financial Corp | STHF | 14592Q107 | 47400 | 9664386 | 0.87 |
| Marlowe Trust Company | MARL | 17633Z101 | 84200 | 6030404 | 0.54 |
| Westover Financial Inc | WESR | 32019X109 | 51200 | 5911040 | 0.53 |
| Granite State Bancshares | GRNT | 41161U102 | 198500 | 5786275 | 0.52 |
| Ellicott Ratings Inc | ELLI | 53894S106 | 70600 | 5074022 | 0.46 |
| Hartsell Brokerage Services Co | HRTS | 73608K108 | 31200 | 4965792 | 0.45 |
| Piedmont Crest Bank Inc | PIET | 24474Y102 | 29100 | 4752612 | 0.43 |
| Arden Consumer Credit Corp | ARDN | 89825U109 | 56300 | 4423491 | 0.4 |
| Highmoor Specialty Insurance Co | HGSP | 20465Q108 | 65200 | 4331236 | 0.39 |
| Covington Community Bancorp | CVCO | 80122K100 | 508300 | 3380195 | 0.31 |
| Health Care |   |   |   |   |   |
| Elwyn &amp; Hart Pharmaceuticals Inc | ELWY | 86721W106 | 166900 | 28700124 | 2.59 |
| Cormack Surgical Inc | CRMS | 50392Z103 | 100900 | 9552203 | 0.86 |
| Unison Managed Health Corp | UNSM | 43216B105 | 23900 | 9518653 | 0.86 |
| Brandt Kessler Inc | BRND | 83795W104 | 79600 | 9157184 | 0.83 |
| Merrow Laboratories Corp | MERR | 20008U103 | 102900 | 8093085 | 0.73 |
| Galen Ridge Biosciences Corp | GLN | 94347A102 | 76500 | 7356240 | 0.66 |
| Stanwick Medical Inc | STAK | 18254R105 | 41500 | 6899375 | 0.62 |
| Millbrook Drug Distribution Corp | MILK | 31474M103 | 34800 | 6443220 | 0.58 |
| Orrin Pharma Corp | ORR | 39351H105 | 73000 | 5480110 | 0.5 |
| Clearfork Hospitals Inc | CLEA | 84551S105 | 55900 | 4842058 | 0.44 |

… (49 more rows in the original file)

**Sheet: STUS**

| Stonefield US 200 ETF |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fund Holdings as of 30-Sep-26 |   |   |   |   |   |   |   |   |   |   |   |
| Ticker | Name | Sector | Asset Class | Market Value | Weight (%) | Notional Value | Shares | CUSIP | Price | Location | Currency |
| CORE | CORVANE SYSTEMS CORP | Information Technology | Equity | 3,707,576,757.15 | 7.6896 | 3,707,576,757.15 | 31631915 | 61098K100 | 117.21 | United States | USD |
| LUMR | LUMENOR DEVICES INC | Information Technology | Equity | 1,688,283,604.32 | 3.5015 | 1,688,283,604.32 | 6558224 | 15747X103 | 257.43 | United States | USD |
| MRDC | MERIDOR COMMERCE CO | Consumer Discretionary | Equity | 1,486,584,879.24 | 3.0832 | 1,486,584,879.24 | 3118099 | 29028A104 | 476.76 | United States | USD |
| TRSE | TRIADYNE SEMICONDUCTOR INC | Information Technology | Equity | 1,306,506,618.81 | 2.7097 | 1,306,506,618.81 | 7684881 | 91720C101 | 170.01 | United States | USD |
| HLW | HOLLANDER WHITLOCK HOLDINGS | Financials | Equity | 1,222,808,288.78 | 2.5361 | 1,222,808,288.78 | 9578633 | 72413B105 | 127.66 | United States | USD |
| ALDE | ALDERWICK HOLDINGS CL A | Communication Services | Equity | 1,041,363,272.70 | 2.1598 | 1,041,363,272.70 | 6766493 | 26559H102 | 153.9 | United States | USD |
| ASHG | ASHGROVE SOFTWARE INC | Information Technology | Equity | 915,717,651.74 | 1.8992 | 915,717,651.74 | 5184677 | 83899P104 | 176.62 | United States | USD |
| ALDEC | ALDERWICK HOLDINGS CL C | Communication Services | Equity | 887,087,326.36 | 1.8398 | 887,087,326.36 | 5729798 | 26559H201 | 154.82 | United States | USD |
| ELWY | ELWYN &amp; HART PHARMACEUTICALS INC | Health Care | Equity | 882,060,737.88 | 1.8294 | 882,060,737.88 | 5129453 | 86721W106 | 171.96 | United States | USD |
| CONC | CONCOURSE SOCIAL INC | Communication Services | Equity | 792,149,736.70 | 1.6429 | 792,149,736.70 | 17050145 | 14767Q106 | 46.46 | United States | USD |
| PELL | PELLWORTH MICRO CO | Information Technology | Equity | 764,798,364.33 | 1.5862 | 764,798,364.33 | 16043599 | 70351B103 | 47.67 | United States | USD |
| KNDA | KINNARD DATA SYSTEMS CO | Information Technology | Equity | 692,996,783.36 | 1.4373 | 692,996,783.36 | 4930256 | 81423S107 | 140.56 | United States | USD |
| WHS | WHEELWRIGHT STORES | Consumer Staples | Equity | 643,551,260.12 | 1.3347 | 643,551,260.12 | 4518686 | 74794Y100 | 142.42 | United States | USD |
| VLTM | VOLTERRA MOTOR CORP | Consumer Discretionary | Equity | 643,533,378.64 | 1.3347 | 643,533,378.64 | 5386118 | 70059J101 | 119.48 | United States | USD |
| OSTR | OSTRANDER NETWORKS CORP | Information Technology | Equity | 627,285,397.97 | 1.301 | 627,285,397.97 | 1180417 | 91086T102 | 531.41 | United States | USD |
| FRST | FIRST COMMONWEALTH UNION BANCORP | Financials | Equity | 611,385,316.30 | 1.268 | 611,385,316.30 | 5988103 | 16279Y105 | 102.1 | United States | USD |
| VLDN | VELDANE SOFTWARE INC | Information Technology | Equity | 581,169,903.70 | 1.2054 | 581,169,903.70 | 2184685 | 40010B109 | 266.02 | United States | USD |
| UNSM | UNISON MANAGED HEALTH CORP | Health Care | Equity | 547,113,057.48 | 1.1347 | 547,113,057.48 | 1373724 | 43216B105 | 398.27 | United States | USD |
| CLT | CALDWELL TURBINE CORP | Industrials | Equity | 524,882,639.36 | 1.0886 | 524,882,639.36 | 3600512 | 84893F100 | 145.78 | United States | USD |
| CRP | CARDINAL PAYMENT NETWORKS CORP | Financials | Equity | 520305865 | 1.0791 | 520305865 | 1469500 | 14537L106 | 354.07 | United States | USD |
| HRTH | HEARTH &amp; LEVEL HOME CENTERS CORP | Consumer Discretionary | Equity | 491,325,212.49 | 1.019 | 491,325,212.49 | 2600017 | 29436T109 | 188.97 | United States | USD |
| PLST | PLAYHOUSE STREAMING CORP | Communication Services | Equity | 463568788 | 0.9615 | 463568788 | 2509168 | 27583S106 | 184.75 | United States | USD |
| QUOT | QUORIENT CORP | Information Technology | Equity | 451,956,423.48 | 0.9374 | 451,956,423.48 | 5767693 | 39289L103 | 78.36 | United States | USD |
| HRMN | HARMON PIKE TECHNOLOGIES INC | Information Technology | Equity | 437,721,184.32 | 0.9079 | 437,721,184.32 | 4271284 | 45230N106 | 102.48 | United States | USD |
| PRMC | PERMIAN CROWN PETROLEUM INC | Energy | Equity | 433,463,897.84 | 0.899 | 433,463,897.84 | 2474674 | 69824A106 | 175.16 | United States | USD |
| MERE | MERIDALE BANK CORP | Financials | Equity | 424,372,334.06 | 0.8802 | 424,372,334.06 | 2323291 | 24903C101 | 182.66 | United States | USD |
| SLAN | SILVERTON ANALOG INC | Information Technology | Equity | 387,527,617.68 | 0.8037 | 387,527,617.68 | 4626643 | 11887G109 | 83.76 | United States | USD |
| IRN | IRONWOOD EQUIPMENT CORP | Industrials | Equity | 348,474,325.26 | 0.7228 | 348,474,325.26 | 2821426 | 95876A108 | 123.51 | United States | USD |
| MRC | MERRIVALE CLOUD INC | Information Technology | Equity | 342,057,261.42 | 0.7094 | 342,057,261.42 | 3120391 | 28057L106 | 109.62 | United States | USD |
| BURS | BURGERHAUS INTERNATIONAL INC | Consumer Discretionary | Equity | 336,521,729.80 | 0.698 | 336,521,729.80 | 3681857 | 62229X102 | 91.4 | United States | USD |
| BRCK | BRACKEN CIRCUIT CORP | Information Technology | Equity | 327,305,407.03 | 0.6788 | 327,305,407.03 | 2735981 | 40355T103 | 119.63 | United States | USD |
| BRND | BRANDT KESSLER INC | Health Care | Equity | 321,391,504.48 | 0.6666 | 321,391,504.48 | 2793737 | 83795W104 | 115.04 | United States | USD |
| PRCT | PROCTOR LYLE INC | Consumer Staples | Equity | 305,713,851.36 | 0.6341 | 305,713,851.36 | 2361819 | 67726G106 | 129.44 | United States | USD |
| TRWI | TRANS-CONTINENTAL WIRELESS INC | Communication Services | Equity | 305,569,994.29 | 0.6338 | 305,569,994.29 | 2185609 | 31680Q104 | 139.81 | United States | USD |
| OPLS | OPALRIDGE SECURITY INC | Information Technology | Equity | 300685355 | 0.6236 | 300685355 | 674500 | 21298X104 | 445.79 | United States | USD |
| ANCA | ANSLEY CARD SERVICES INC | Financials | Equity | 297,916,882.49 | 0.6179 | 297,916,882.49 | 4477933 | 17267A109 | 66.53 | United States | USD |
| TESS | TESSALY INSTRUMENTS INC | Information Technology | Equity | 297,552,414.25 | 0.6171 | 297,552,414.25 | 933205 | 50635B103 | 318.85 | United States | USD |
| WNS | WAINSCOTT MORROW GROUP | Financials | Equity | 294,525,116.88 | 0.6109 | 294,525,116.88 | 849412 | 58074Z101 | 346.74 | United States | USD |
| BLL | BELLWETHER COMMUNICATIONS INC | Communication Services | Equity | 284,117,635.88 | 0.5893 | 284,117,635.88 | 2589479 | 22407F109 | 109.72 | United States | USD |
| STHF | SOUTHLINE FINANCIAL CORP | Financials | Equity | 282,705,514.51 | 0.5863 | 282,705,514.51 | 1386559 | 14592Q107 | 203.89 | United States | USD |
| CATH | CATHCART LITHOGRAPHY INC | Information Technology | Equity | 275,912,845.19 | 0.5723 | 275,912,845.19 | 811771 | 77084X104 | 339.89 | United States | USD |
| WHRF | WHARFSIDE WAREHOUSE CLUB CORP | Consumer Staples | Equity | 275,187,457.70 | 0.5707 | 275,187,457.70 | 1315805 | 87301N102 | 209.14 | United States | USD |
| TLTR | TOLLGATE TRAVEL INC | Consumer Discretionary | Equity | 273,026,698.36 | 0.5663 | 273,026,698.36 | 3414541 | 18866W104 | 79.96 | United States | USD |
| SNEN | SUNWARD ENERGY CORP | Utilities | Equity | 271,758,680.55 | 0.5636 | 271,758,680.55 | 1318257 | 98138W108 | 206.15 | United States | USD |
| MERR | MERROW LABORATORIES CORP | Health Care | Equity | 267,352,900.10 | 0.5545 | 267,352,900.10 | 3399274 | 20008U103 | 78.65 | United States | USD |
| AVT | AVONLEA THERAPEUTICS CORP | Health Care | Equity | 267,013,843.20 | 0.5538 | 267,013,843.20 | 1972620 | 48073X108 | 135.36 | United States | USD |
| DNM | DUNMORE STORAGE CO | Information Technology | Equity | 265,799,977.70 | 0.5513 | 265,799,977.70 | 3182090 | 93101U106 | 83.53 | United States | USD |
| HLVR | HALVORSEN AEROSPACE CORP | Industrials | Equity | 258,804,284.14 | 0.5368 | 258,804,284.14 | 1788434 | 72552L104 | 144.71 | United States | USD |
| TRL | TRANSIT LOGISTICS REALTY CO | Real Estate | Equity | 249,379,484.76 | 0.5172 | 249,379,484.76 | 1488122 | 44351Z105 | 167.58 | United States | USD |
| THVA | THORNBURY &amp; VANCE | Financials | Equity | 236,261,415.46 | 0.49 | 236,261,415.46 | 3960131 | 27788L104 | 59.66 | United States | USD |
| FAIE | FAIRLANE PAYMENTS SOFTWARE INC | Information Technology | Equity | 233,840,330.64 | 0.485 | 233,840,330.64 | 1465716 | 19942L104 | 159.54 | United States | USD |
| NORB | NORBECK MATERIALS TECH INC | Information Technology | Equity | 231,414,306.24 | 0.48 | 231,414,306.24 | 1082792 | 19350A103 | 213.72 | United States | USD |
| GREA | GREAT NORTHERN &amp; PACIFIC RAILWAY INC | Industrials | Equity | 230,542,857.39 | 0.4782 | 230,542,857.39 | 2278767 | 62439R101 | 101.17 | United States | USD |
| SBLC | SABLECREST INC | Information Technology | Equity | 218,204,888.90 | 0.4526 | 218,204,888.90 | 1574918 | 49413L101 | 138.55 | United States | USD |
| THAY | THACKERAY SCIENTIFIC INC | Health Care | Equity | 217,158,952.75 | 0.4504 | 217,158,952.75 | 3186485 | 91089G107 | 68.15 | United States | USD |
| INS | INVERLEITH SYSTEMS INC | Information Technology | Equity | 215813180 | 0.4476 | 215813180 | 713432 | 13157K109 | 302.5 | United States | USD |
| PCFM | PACIFIC MERIDIAN OIL CORP | Energy | Equity | 212,343,738.10 | 0.4404 | 212,343,738.10 | 2378935 | 46517M100 | 89.26 | United States | USD |

… (146 more rows in the original file)

## green\_sleeve\_guidelines\_2026-06-18.docx

[Open the file](inputs/green_sleeve_guidelines_2026-06-18.docx) · Word document, 38 KB

**Old Trace Pooled Endowment Fund**

#### Green Sleeve Guidelines

Adopted by the Investment Committee June 18, 2026. Next review June 2027.

##### 1. Purpose

Several member churches and colleges have asked that part of the pool be invested with the environment in mind. The committee may place up to 10% of the pool in one or more outside funds for this purpose. These guidelines set out what a fund has to show before it can go in the sleeve, and how staff measure it. A fund's name and marketing do not count either way.

##### 2. Tests

A fund qualifies if it passes all five tests.

[TABLE]

The benchmark is the Stonefield US 200 ETF (STUS). It is measured the same way as the funds.

##### 3. Excluded companies

A company is excluded if any one of these is true:

- more than 5% of revenue from mining thermal coal

- more than 10% of revenue from oil and gas (production, pipelines, refining or services)

- more than 30% of the power it generates comes from coal

- more than 5% of revenue from tobacco

- any involvement in controversial weapons

We buy pooled funds and cannot pick out single names, so the committee allows the small total in Test B rather than requiring zero.

##### 4. How we measure

**Equity weight.** Leave out cash, money market funds, Treasury bills and futures, then rescale the stocks (ADRs and REITs included) to 100% using market value. Every measure from holdings uses these weights.

**Coverage.** A company is covered if Cairnstone gives it Scope 1 and Scope 2 emissions, reported or estimated. Coverage is the equity weight in covered companies.

**Carbon intensity.** Weighted average of Scope 1 plus location-based Scope 2 emissions divided by revenue, in tonnes per \$1 million of revenue. Average over covered companies only, with their weights rescaled to 100%.

**Carbon footprint.** The same average with enterprise value including cash (EVIC) in place of revenue, in tonnes per \$1 million invested. For information; there is no limit.

**Green revenue.** Weighted average of Cairnstone's green revenue percentage over all equity. A company missing from the file counts as zero.

**Exclusions.** Checked for every company in the Cairnstone file, whether or not it has emissions data. Companies missing from the file cannot be checked, so list them.

**Tracking error.** Standard deviation of the monthly return difference between fund and benchmark, annualized. Use the last 60 months, or all full months since inception for a newer fund, with a minimum of 24.

**Clean energy beta.** Over the same months, regress the fund's return over T-bills on (1) the benchmark's return over T-bills and (2) the Kestrel Clean Energy Index return less the benchmark return. Report the coefficient on (2) and its t-statistic. It shows whether the fund trades like a green fund. For information; there is no limit.

##### 5. Reporting

Staff measure every fund in the sleeve, and every candidate, at each quarter end. For each fund the committee sees the measures above beside the benchmark, the result of each test, the route or routes by which the fund meets Test C, its excluded companies and their weights, the companies without climate data, and the ten companies that add most to its carbon intensity.

A fund already held that stops qualifying is brought to the next meeting. It is not sold automatically.

Investment Committee: Rosa Coleman (chair), Joyce McCoy, Paul Reynolds, Roger Schmidt
