# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fallbrook\_Risk\_Analysis\_Workbook.xlsx

[Open the file](output/Fallbrook_Risk_Analysis_Workbook.xlsx) · Excel workbook, 288 KB

**Sheet: ReadMe**

| Fallbrook mandate: risk analysis workbook |   |
|---|---|
| Maumee Valley Farmers Mutual Insurance Company, Enterprise Risk. Supports the memorandum of November 18, 2026. Prices October 30, 2026; surplus September 30, 2026. |   |
| How to trace a figure | Open MemoTrace. Each figure in the memorandum is listed in order, with a live link to the cell behind it and the document it starts from. From that cell, follow the formula back to a sheet whose name starts with S\_. |
| Colors | Blue = typed from a source. Black = formula. Yellow = Risk's own judgment. Green = key result. |
| Summary | Grades, amounts and effect on surplus on one page |
| MemoTrace | Every figure in the memorandum, its cell and its source |
| Assumptions | Policy limits, dates, tax rules and our assumptions. Change one and the workbook follows. |
| Grades | The IR-04 tests for all eight companies |
| Caps | Largest position allowed: grade, connected group, issuer group, liquidity |
| Portfolios | Six accounts compared for income, limits and targets |
| Account | Loss measure, yields, bad year, connected-group failure |
| Corvane | Dividend cover 2026 to 2030, plant by plant |
| PrairieMeridian | Which projects qualify, and the 24-month cash test |
| OtherIssuers | Halden, Gridwell, Suncove, Basin Ridge, Northlake, Kessler |
| RiskRegister | What could go wrong, when, how likely, how large |
| Triggers | What we watch and when we act |
| Checks | Ties to published figures |
| Weekly | 156 weeks of returns and dollar results |
| S\_Filings | Typed from 04\_Issuer\_Filing\_Extracts.pdf and other PDF and Word files, with page |
| S\_Fallbrook | Typed from 01\_Fallbrook\_Proposal\_FL-2026-118.pdf |
| S\_Trading | Copy of 05\_Issuer\_Data\_Book.xlsx, sheet "Trading". Same cell addresses as the original. |
| S\_Income | Copy of 05\_Issuer\_Data\_Book.xlsx, sheet "Income". Same cell addresses as the original. |
| S\_Liquidity | Copy of 05\_Issuer\_Data\_Book.xlsx, sheet "Liquidity". Same cell addresses as the original. |
| S\_Debt | Copy of 05\_Issuer\_Data\_Book.xlsx, sheet "Debt". Same cell addresses as the original. |
| S\_CVRN\_Assets | Copy of 06\_Corvane\_Asset\_Schedule\_Q3-2026.xlsx, sheet "Operating assets". Same cell addresses as the original. |
| S\_CVRN\_CAFD | Copy of 06\_Corvane\_Asset\_Schedule\_Q3-2026.xlsx, sheet "2026E CAFD bridge". Same cell addresses as the original. |
| S\_CVRN\_Debt | Copy of 06\_Corvane\_Asset\_Schedule\_Q3-2026.xlsx, sheet "Corporate debt". Same cell addresses as the original. |
| S\_PMRE\_Pipeline | Copy of 07\_Prairie\_Meridian\_Pipeline\_Q3-2026.xlsx, sheet "Development pipeline". Same cell addresses as the original. |
| S\_Forwards | Copy of 10\_Market\_Data\_2026-10-30.xlsx, sheet "Power forwards". Same cell addresses as the original. |
| S\_Capture | Copy of 10\_Market\_Data\_2026-10-30.xlsx, sheet "Realized vs hub". Same cell addresses as the original. |
| S\_Rates | Copy of 10\_Market\_Data\_2026-10-30.xlsx, sheet "Rates and credit". Same cell addresses as the original. |
| S\_Bonds | Copy of 09\_MVFM\_Investment\_Holdings\_2026-10-31.xlsx, sheet "Bonds". Same cell addresses as the original. |
| S\_Funds | Copy of 09\_MVFM\_Investment\_Holdings\_2026-10-31.xlsx, sheet "Common stocks and funds". Same cell addresses as the original. |
| S\_ETF | Copy of 09\_MVFM\_Investment\_Holdings\_2026-10-31.xlsx, sheet "Evermark ETF constituents". Same cell addresses as the original. |
| S\_Statutory | Copy of 09\_MVFM\_Investment\_Holdings\_2026-10-31.xlsx, sheet "Statutory summary". Same cell addresses as the original. |
| S\_Returns | Copy of 08\_Weekly\_Total\_Return\_Index.csv. Same rows and columns. |

**Sheet: Summary**

| Summary of results |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every figure is a live link. Amounts in \$M. |   |   |   |   |   |   |   |   |
| Company | Fallbrook proposes | Share | Grade | Most IR-04 allows | We support | Exposure | Limit that binds | Main reason |
| Corvane Renewable Partners | 6 | 0.2 | 3 | 0.8958 | 0 | High | Connected group | Cover falls below 1.10 in 2027 and to 0.58 in 2029. Support none, though IR-04 would allow \$0.9M if Halden is left out. |
| Northlake Energy | 5.1 | 0.17 | 1 | 2.8432 | 2.3 | Low | Issuer group | Regulated, but we already own \$7.9M of group bonds |
| Halden Solar Technologies | 4.5 | 0.15 | 3 | 0.8958 | 0.8 | High | Connected group | 72% of EBITDA is one federal credit; 31% of backlog is Prairie Meridian |
| Prairie Meridian Renewables | 4.2 | 0.14 | 4 | 0 | 0 | Severe | No purchase | Obligations of \$601M against \$264M |
| Gridwell Storage Systems | 3 | 0.1 | 2 | 2.6188 | 2.1 | High | Liquidity | \$1.3M a day trades; ten-day limit |
| Suncove Home Energy | 2.4 | 0.08 | 4 | 0 | 0 | Severe | No purchase | Obligations of \$465M against \$88M |
| Basin Ridge Geothermal | 2.4 | 0.08 | 2 | 4.2544 | 2.5 | Moderate | Grade cap | 72% investment grade, short of grade 1 |
| Kessler Grid Products | 2.4 | 0.08 | 2 | 4.2784 | 2.5 | Moderate | Grade cap | Product sales, so not grade 1 |
| Total | 30 |   |   | 12.7155 | 10.2 |   |   | Largest account under all limits together, not a sum of the column |
| Measure | Today | With the proposal |   | With what we support |   | Limit |   |   |
| Equity loss measure (\$M) | 9.2656 | 19.6172 |   | 12.1353 |   | 17.44 |   |   |
| ...share of surplus | 0.0425 | 0.09 |   | 0.0557 |   | 0.08 |   |   |
| Bad year, including one retention (\$M) | -16.8111 | -31.8619 |   | -20.4284 |   |   |   |   |
| ...share of surplus | -0.0771 | -0.1462 |   | -0.0937 |   |   |   |   |
| One-point rise in yields (\$M) | -0.6112 | -3.0173 |   | -1.1685 |   |   |   |   |
| Dividend yield |   | 0.0285 |   | 0.0164 |   |   |   |   |
| Meets every limit? |   | No |   | Yes |   |   |   |   |
| All reconciliation checks | OK |   |   |   |   |   |   |   |

**Sheet: MemoTrace**

| Every figure in the memorandum, traced |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Column D is a live link: click it, then follow the formula back. OK means the memo figure equals the workbook figure at the memo's rounding. |   |   |   |   |   |   |
| Memo section | What the memorandum says | Memo figure | Workbook | Decimals | Ties? | Where it starts |
| Header | Surplus, \$M | 218 | 218 | 1 | OK | 09 Holdings, Statutory summary |
| 1 | Proposed account, \$M | 30 | 30 | 0 | OK | 01 Proposal p.1 |
| 1, 2 | Account we support, \$M | 10.2 | 10.2 | 1 | OK | Risk judgment within Caps |
| 1 | Companies in it | 5 | 5 | 0 | OK | Portfolios |
| 1 | Prairie Meridian and Suncove together, \$M | 6.6 | 6.6 | 1 | OK | 01 Proposal p.1 |
| 1, 3 | Three linked companies, \$M | 14.7 | 14.7 | 1 | OK | 01 Proposal p.1 |
| 1, 3 | Three linked companies, % of account | 49 | 49 | 0 | OK | 01 Proposal p.1 |
| 1, 4 | Loss measure today, % of surplus | 4.3 | 4.2503 | 1 | OK | 08 Weekly index; 09 Holdings |
| 1, 4 | Loss measure with the proposal, % of surplus | 9 | 8.9987 | 1 | OK | 08 Weekly index; 01 Proposal p.1 |
| 1, 4 | Loss measure limit, % | 8 | 8 | 2 | OK | 02 Policy IR-04 5.3 |
| 1 | Dividend yield of the account we support, % | 1.6 | 1.6428 | 1 | OK | 05 Issuer data book, Trading |
| 1 | Treasury bill yield, % | 3.7 | 3.7 | 1 | OK | 11 Petrov email |
| 1 | Price gain a year needed to match bills, % | 2.1 | 2.0572 | 1 | OK | Portfolios |
| 1, 2 | Largest account IR-04 allows, \$M | 12.7 | 12.7155 | 1 | OK | 02 Policy IR-04 3 to 5 |
| 2 | Northlake: grade | 1 | 1 | 0 | OK | 02 Policy IR-04 3.1 |
| 2 | Basin Ridge: grade | 2 | 2 | 0 | OK | 02 Policy IR-04 3.1 |
| 2 | Kessler: grade | 2 | 2 | 0 | OK | 02 Policy IR-04 3.1 |
| 2 | Gridwell: grade | 2 | 2 | 0 | OK | 02 Policy IR-04 3.1 |
| 2 | Halden: grade | 3 | 3 | 0 | OK | 02 Policy IR-04 3.1 |
| 2 | Corvane: grade | 3 | 3 | 0 | OK | 02 Policy IR-04 3.1 |
| 2 | Prairie Meridian: grade | 4 | 4 | 0 | OK | 02 Policy IR-04 3.1 |
| 2 | Suncove: grade | 4 | 4 | 0 | OK | 02 Policy IR-04 3.1 |
| 2 | Northlake: most allowed, \$M | 2.8 | 2.8432 | 1 | OK | 02 Policy IR-04 4.1; 09 Holdings |
| 2 | Basin Ridge: most allowed, \$M | 4.3 | 4.2544 | 1 | OK | 02 Policy IR-04 3.1 |
| 2 | Kessler: most allowed, \$M | 4.3 | 4.2784 | 1 | OK | 02 Policy IR-04 3.1 |
| 2 | Gridwell: most allowed, \$M | 2.6 | 2.6188 | 1 | OK | 02 Policy IR-04 5.2; 05 Issuer data book |
| 2 | Halden and Corvane: most allowed together, \$M | 0.9 | 0.8958 | 1 | OK | 02 Policy IR-04 4.2 |
| 2 | We support: Northlake, \$M | 2.3 | 2.3 | 1 | OK | Risk judgment |
| 2 | We support: Basin Ridge and Kessler, \$M each | 2.5 | 2.5 | 1 | OK | Risk judgment |
| 2 | We support: Gridwell, \$M | 2.1 | 2.1 | 1 | OK | Risk judgment |
| 2 | We support: Halden, \$M | 0.8 | 0.8 | 1 | OK | Risk judgment |
| 2 | Northlake regulated share of EBITDA, % | 92 | 92 | 0 | OK | 04 Filing extracts p.3 |
| 2 | Basin Ridge EBITDA from investment grade contracts, % | 72 | 72 | 0 | OK | 04 Filing extracts p.8 |
| 2 | Prairie Meridian obligations within two years, \$M | 601 | 601.435 | 0 | OK | PrairieMeridian |
| 2 | Northlake group bonds we own, \$M | 7.9 | 7.86 | 1 | OK | 09 Holdings, Bonds |
| 2 | Issuer group limit, \$M | 10.9 | 10.9 | 1 | OK | 02 Policy IR-04 4.1 |
| 2 | Shared cap, \$M | 1.6 | 1.635 | 1 | OK | 02 Policy IR-04 4.2 |
| 2 | Three linked companies held through the Evermark fund, \$M | 0.7 | 0.7392 | 1 | OK | 09 Holdings, ETF constituents |
| 2 | Corvane debt due within two years at March 15, 2027, \$M | 650 | 650 | 0 | OK | 05 Issuer data book, Debt |
| 2 | Corvane notes due March 15, 2029, \$M | 350 | 350 | 0 | OK | 05 Issuer data book, Debt |
| 2 | Corvane cash and bank line, \$M | 423 | 423 | 0 | OK | 04 Filing extracts p.2 |
| 2 | Required dividend cover, times | 1.1 | 1.1 | 2 | OK | 02 Policy IR-04 3.1 |
| 2 | Grade 1 needs this share of EBITDA, % | 75 | 75 | 0 | OK | 02 Policy IR-04 3.1 |
| 2, 5 | Largest share of an account in one company, % | 25 | 25 | 0 | OK | 02 Policy IR-04 5.1 |
| 3 | Prairie Meridian share of Halden orders, % | 31 | 30.9894 | 0 | OK | 04 Filing extracts p.4, p.5 |
| 3 | Plants Prairie Meridian runs for Corvane | 19 | 19 | 0 | OK | 04 Filing extracts p.2 |
| 3 | Pipeline Prairie Meridian says qualifies, % | 95 | 95 | 0 | OK | 07 Pipeline |
| 3 | Pipeline we find qualifies, % | 48 | 47.6042 | 0 | OK | 07 Pipeline; Assumptions, tax law |
| 3 | Prairie Meridian liquidity as stated, \$M | 446 | 445.8 | 0 | OK | 04 Filing extracts p.5 |
| 3 | Prairie Meridian liquidity, our view, \$M | 264 | 263.8 | 0 | OK | PrairieMeridian |
| 3 | Prairie Meridian fixed obligations, \$M | 356 | 356 | 0 | OK | 04 Filing extracts p.5 |
| 3 | Penalties on projects that fail, \$M | 245 | 245.435 | 0 | OK | 07 Pipeline |
| 3 | Suncove debt due by February 2028, \$M | 465 | 465 | 0 | OK | 05 Issuer data book, Debt |
| 3 | Suncove usable cash, \$M | 88 | 88.3 | 0 | OK | 04 Filing extracts p.7 |
| 3 | Suncove cash as Fallbrook counts it, \$M | 403 | 402.6 | 0 | OK | 05 Issuer data book, Liquidity |
| 3, chart | Corvane dividend cover 2026 | 1.22 | 1.2207 | 2 | OK | 06 Corvane asset schedule |
| 3, chart | Corvane dividend cover 2027 | 1.01 | 1.012 | 2 | OK | 06 Corvane asset schedule; 10 Market data |

… (77 more rows in the original file)

**Sheet: Assumptions**

| Assumptions and policy limits |   |   |   |
|---|---|---|---|
| Yellow = Risk's own judgment. Blue = typed from a source. Change a value here and the workbook follows. |   |   |   |
| Policy IR-04, revision 6 |   |   |   |
| Item | Value | Basis | What it affects |
| Grade 1 cap, share of surplus | 0.03 | IR-04 3.1 | Caps |
| Grade 2 cap | 0.02 | IR-04 3.1 | Caps |
| Grade 3 cap | 0.0075 | IR-04 3.1 | Caps |
| Grade 4 cap | 0 | IR-04 3.1: no purchase | Caps |
| Issuer group limit | 0.05 | IR-04 4.1 | Northlake, Corvane |
| Connection test: share of revenue or backlog | 0.25 | IR-04 4.2 and 3.1(c) | Connected group, grade 3(c) |
| Largest position, share of amount invested | 0.25 | IR-04 5.1 | Account size |
| Share of 60-day average volume | 0.2 | IR-04 5.2 | Gridwell |
| Trading days to sell | 10 | IR-04 5.2 | Gridwell |
| Equity loss measure limit | 0.08 | IR-04 5.3 | Account |
| Loss multiplier | 1.645 | IR-04 5.3 | Account |
| Weeks a year | 52 | IR-04 5.3 | Account |
| Minimum dividend cover | 1.1 | IR-04 3.1, grade 3(b) | Corvane, Basin Ridge |
| Tax credit share of EBITDA | 0.5 | IR-04 3.1, grade 3(a) | Halden |
| Regulated or contracted EBITDA for grade 1 | 0.75 | IR-04 3.1 | Northlake, Basin Ridge |
| Look-ahead for obligations (months) | 24 | IR-04 3.1, grade 4 | Grade 4 test |
| Dates |   |   |   |
| Item | Value | Basis | What it affects |
| Balance sheet date | 2026-09-30 | Filings | Grade 4 test |
| Committee decision | 2026-12-03 | Request | Grade 4 test |
| Funding date | 2027-01-29 | Minutes, item 3 | Grade 4 test; Risk uses this as the main test date |
| First quarterly review after funding | 2027-03-31 | IR-04 7.1 | Shows what changes soon after purchase |
| Federal tax law (from our own knowledge of the sector; not in the folder. Tax counsel should confirm) |   |   |   |
| Item | Value | Basis | What it affects |
| Wind and solar must have started construction by | 2026-07-04 | Act of July 4, 2025; also described in Prairie Meridian 10-K p.19 | Pipeline qualification |
| ...or be in service by | 2027-12-31 | Same | Pipeline qualification |
| The "5% of cost" method is closed to wind and solar projects started on or after | 2025-09-02 | IRS Notice 2025-42, issued August 15, 2025 (small solar excepted). Earlier starts keep the old rule. | Pipeline qualification: the largest single driver |
| Years after the start year by which a project must be finished | 4 | Continuity safe harbor, calendar years (IRS notices). Later projects must prove continuous work. | Laramie Front (PM-104) |
| Production tax credit period (months from operation or repowering) | 120 | Ten-year statutory period | Corvane |
| Corvane projection |   |   |   |
| Item | Value | Basis | What it affects |
| Count Prairie Meridian's payments after 2026? (1 = yes, 0 = no) | 0 | Prairie Meridian is grade 4. Its payments are unsecured. | Corvane cover 2027 and 2028; cover with the payments is shown separately |
| Rate on refinanced corporate debt (%) | 6.9 | BB energy infrastructure 7-year yield, October 30, 2026. Corvane is rated BB. | Corvane cover 2028 and 2029 |
| Generation as a share of long-term estimate, low case | 0.96 | 2025 actual | Corvane low case only; base uses 100% |
| Other issuers |   |   |   |
| Item | Value | Basis | What it affects |
| Basin Ridge: share of EBITDA lost for each 1% fall in Grizzly Flat output x its 38% share | 1 | Costs at a geothermal plant are largely fixed, so lost revenue falls straight to cash | Basin Ridge cover |
| Kessler: tax rate on lost margin | 0.23 | 9M 2026 reported tax over pre-tax income is about 23% | Kessler stress |
| Gridwell: cells as a share of system price | 0.55 | Risk estimate; not disclosed | Gridwell exposure to unadjusted backlog |
| Northlake: years over which the recovery bonds repay | 10 | Final maturity 2036 | Northlake cover (conservative: customers pay these bonds) |
| Northlake: rate on refinanced parent notes (%) | 5.48 | Utility BBB 10-year | Northlake cover |
| Northlake: rate on refinanced Lakeline bonds (%) | 5.21 | Utility A 10-year | Northlake cover |
| Connected-group event (Prairie Meridian fails) |   |   |   |
| Item | Value | Basis | What it affects |
| Prairie Meridian share price fall | 1 | Equity assumed lost | Connected-group loss |
| Corvane share price fall | 0.4711 | Dividend cut to a level covered 1.10 times in 2029, shares at the same yield | Connected-group loss |
| Halden share price fall | 0.3099 | Set equal to Prairie Meridian's share of its backlog | Connected-group loss |

**Sheet: Grades**

| Policy IR-04 grade for each issuer |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| An issuer takes the weakest grade for which it meets any condition (3.1). Each result is a formula on the figures shown. |   |   |   |   |   |   |   |   |   |
| Test | CVRN | NLE | HLDN | PMRE | GWST | SNCV | BRGT | KGRD | Note |
| Grade 4: obligations within 24 months against cash and committed facilities (\$M) |   |   |   |   |   |   |   |   |   |
| Corporate debt due within 24 months of funding | 300 | 850 | 0 | 250 | 0 | 465 | 140 | 0 | Dated corporate and utility debt in S\_Debt. Non-recourse project, warehouse and recovery-bond debt has no single date and is not included. |
| Other fixed commitments | 0 | 0 | 0 | 106 | 0 | 0 | 0 | 0 | Project equity and payments to Corvane |
| Contingent payments Risk considers probable | 0 | 0 | 0 | 245.435 | 18.6 | 0 | 0 | 0 | Prairie Meridian: penalties on projects that fail. Gridwell: delay damages at the contract cap. |
| Total obligations | 300 | 850 | 0 | 601.435 | 18.6 | 465 | 140 | 0 |   |
| Unrestricted cash at the parent | 58 | 96 | 1120 | 236 | 148 | 88.3 | 44 | 131.4 | Restricted and partnership cash is left out |
| Committed facilities Risk expects to be available | 365 | 2050 | 500 | 27.8 | 75 | 0 | 185 | 300 | Prairie Meridian reduced to the pipeline we think qualifies |
| Cash plus facilities | 423 | 2146 | 1620 | 263.8 | 223 | 88.3 | 229 | 431.4 |   |
| Margin | 123 | 1296 | 1620 | -337.635 | 204.4 | -376.7 | 89 | 431.4 |   |
| Grade 4 condition met? | No | No | No | Yes | No | Yes | No | No |   |
| Grade 3 conditions |   |   |   |   |   |   |   |   |   |
| (a) Tax credits and public support, share of twelve-month EBITDA | 0.4234 | not material | 0.7156 | not reported | 0.2828 | negative EBITDA | 0.11 | none | Corvane on 2026 estimate |
| (a) met: above 50%? | No | No | Yes | No | No | No | No | No |   |
| (b) Lowest dividend cover, 2027 to 2029 (x) | 0.5817 | 1.7549 | no dividend | no dividend | no dividend | no dividend | 1.3713 | 1.2556 | Kessler: stress case |
| (b) met: below 1.10? | Yes | No | No | No | No | No | No | No |   |
| (c) Largest customer without an investment grade rating, share of revenue or backlog | 0 | 0.03 | 0.3099 | not reported | 0.05 | 0 | 0.19 | 0.08 | Corvane: every contract customer is rated BBB or better. Northlake and Kessler: largest customer of any rating. Suncove sells to households. |
| (c) met: above 25%? | No | No | Yes | No | No | No | No | No |   |
| Grade 1 condition |   |   |   |   |   |   |   |   |   |
| Regulated EBITDA, or contracts over three years with investment grade customers | grade 3 | 0.92 | no | no | no | no | 0.72 | no | Basin Ridge: 72% is short of 75% because Redwood Coast is not rated. Gridwell: orders are with rated utilities but run only to 2028. Halden, Kessler: product sales. |
| Met: at least 75%? | No | Yes | No | No | No | No | No | No |   |
| Result |   |   |   |   |   |   |   |   |   |
| Grade | 3 | 1 | 3 | 4 | 2 | 4 | 2 | 2 |   |
| Name | Restricted | Core | Restricted | Ineligible | Standard | Ineligible | Standard | Standard |   |
| Cap, share of surplus | 0.0075 | 0.03 | 0.0075 | 0 | 0.02 | 0 | 0.02 | 0.02 |   |
| Corporate debt due within 24 months, by test date (\$M) |   |   |   |   |   |   |   |   |   |
| Test date | CVRN | NLE | HLDN | PMRE | GWST | SNCV | BRGT | KGRD | Note |
| Balance sheet, September 30, 2026 | 300 | 850 | 0 | 250 | 0 | 465 | 140 | 0 |   |
| Decision, December 3, 2026 | 300 | 850 | 0 | 250 | 0 | 465 | 140 | 0 |   |
| Funding, January 29, 2027 (used above) | 300 | 850 | 0 | 250 | 0 | 465 | 140 | 0 |   |
| First quarterly review, March 31, 2027 | 650 | 850 | 0 | 360 | 0 | 465 | 140 | 0 |   |
| Grade 4 at the March 31, 2027 review? | Yes | No | No | Yes | No | Yes | No | No | Corvane moves to grade 4: its \$350M notes of March 15, 2029 come inside 24 months. No other grade depends on the date chosen. |

**Sheet: Caps**

| Largest position IR-04 allows in each issuer |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| \$M at cost. The lowest of the grade cap, the connected-group cap, the issuer-group limit and the liquidity limit. |   |   |   |   |   |   |   |   |   |
| Limit | CVRN | NLE | HLDN | PMRE | GWST | SNCV | BRGT | KGRD | Note |
| Policyholders' surplus, September 30, 2026 | 218 |   |   |   |   |   |   |   |   |
| Grade | 3 | 1 | 3 | 4 | 2 | 4 | 2 | 2 |   |
| Grade cap (\$M) | 1.635 | 6.54 | 1.635 | 0 | 4.36 | 0 | 4.36 | 4.36 |   |
| Weight in the Evermark fund we own | 0.036 | 0.041 | 0.089 | 0.029 | 0 | 0.011 | 0.022 | 0.017 | Gridwell is not on the published list |
| Exposure through the fund (\$M) | 0.1728 | 0.1968 | 0.4272 | 0.1392 | 0 | 0.0528 | 0.1056 | 0.0816 |   |
| Room under its own grade cap | 1.4622 | 6.3432 | 1.2078 | 0 | 4.36 | 0 | 4.2544 | 4.2784 |   |
| In the Prairie Meridian connected group? | Yes | No | Yes | Yes | No | No | No | No | 4.2: sponsor of Corvane; more than 25% of Halden backlog; both connected to the same third issuer |
| Room shared by the connected group | 0.8958 | n/a | 0.8958 | n/a | n/a | n/a | n/a | n/a |   |
| Bonds and private placements already held in the issuer group | 3.5 | 7.86 | 0 | 0 | 0 | 0 | 0 | 0 | Statement value |
| Room under the 5.00% issuer group limit | 7.2272 | 2.8432 | 10.4728 | 10.7608 | 10.9 | 10.8472 | 10.7944 | 10.8184 |   |
| Most that can be sold in ten days (\$M) | 37.4976 | 201.228 | 244.398 | 72.2264 | 2.6188 | 32.3176 | 24.327 | 68.0184 | 20% of 60-day average volume |
| Largest position IR-04 allows | 0.8958 | 2.8432 | 0.8958 | 0 | 2.6188 | 0 | 4.2544 | 4.2784 | Corvane and Halden share one amount: \$0.9M in total, not each |
| Limit that binds | Connected group | Issuer group | Connected group | No purchase | Liquidity | No purchase | Grade cap | Grade cap |   |
| Fallbrook proposal | 6 | 5.1 | 4.5 | 4.2 | 3 | 2.4 | 2.4 | 2.4 |   |
| Over the limit by | 5.1042 | 2.2568 | 3.6042 | 4.2 | 0.3812 | 2.4 | 0 | 0 |   |
| Northlake issuer group: what we already own (\$M, statement value) |   |   |   |   |   |   |   |   |   |
| Issuer as shown in the holdings file | Amount |   |   |   |   |   |   |   | Why it counts |
| Northlake Energy Corp | 1.248 |   |   |   |   |   |   |   | The issuer |
| Lakeline Power Co | 3.106 |   |   |   |   |   |   |   | Consolidated subsidiary (10-K p.6) |
| Sandusky Bay Transmission LLC | 1.957 |   |   |   |   |   |   |   | Consolidated subsidiary (10-K p.6) |
| LPC Recovery Funding LLC | 1.549 |   |   |   |   |   |   |   | Consolidated subsidiary, owned by Lakeline. The customer charge behind it does not remove it (4.1). |
| Northlake Municipal Water District | 0 |   |   |   |   |   |   |   | Not counted: a public body with a similar name |
| Total | 7.86 |   |   |   |   |   |   |   | The \$1.2M Northlake note repays June 15, 2027, which would then free the same amount of room |
| Connected group: Prairie Meridian, Corvane, Halden (\$M) |   |   |   |   |   |   |   |   |   |
| Weakest eligible grade | 3 |   |   |   |   |   |   |   |   |
| Single shared cap | 1.635 |   |   |   |   |   |   |   |   |
| Less: all three held through the Evermark fund | 0.7392 |   |   |   |   |   |   |   |   |
| Room for Corvane and Halden together | 0.8958 |   |   |   |   |   |   |   |   |
| Largest account: no issuer above 25% of the amount invested (5.1) |   |   |   |   |   |   |   |   |   |
| Northlake, Gridwell, and Halden or Corvane at their limits | 6.3578 |   |   |   |   |   |   |   | These three cannot grow further |
| Largest account | 12.7155 |   |   |   |   |   |   |   | Basin Ridge and Kessler fill the rest at 25% each |
| Basin Ridge and Kessler, each | 3.1789 |   |   |   |   |   |   |   | Within their own limits |

**Sheet: Portfolios**

| Accounts compared |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| \$M at cost. Yellow = amounts chosen by Risk. |   |   |   |   |   |   |   |
| Issuer | Fallbrook proposal | Mr. Petrov's point 2: drop the two grade 4 names, scale up to \$30M | Largest account IR-04 allows | What Risk supports | Six issuers and 2.5% yield, on paper | Fallback if Halden is not bought | Note |
| Corvane Renewable Partners | 6 | 7.6923 | 0 | 0 | 0.79 | 0 |   |
| Northlake Energy | 5.1 | 6.5385 | 2.8432 | 2.3 | 2.54 | 2.1 |   |
| Halden Solar Technologies | 4.5 | 5.7692 | 0.8958 | 0.8 | 0.1 | 0 |   |
| Prairie Meridian Renewables | 4.2 | 0 | 0 | 0 | 0 | 0 |   |
| Gridwell Storage Systems | 3 | 3.8462 | 2.6188 | 2.1 | 1.65 | 2.1 |   |
| Suncove Home Energy | 2.4 | 0 | 0 | 0 | 0 | 0 |   |
| Basin Ridge Geothermal | 2.4 | 3.0769 | 3.1789 | 2.5 | 2.54 | 2.1 |   |
| Kessler Grid Products | 2.4 | 3.0769 | 3.1789 | 2.5 | 2.54 | 2.1 |   |
| Total | 30 | 30 | 12.7155 | 10.2 | 10.16 | 8.4 |   |
| Number of issuers | 8 | 6 | 5 | 5 | 6 | 4 |   |
| Largest share of the account | 0.2 | 0.2564 | 0.25 | 0.2451 | 0.25 | 0.25 |   |
| Share in Prairie Meridian, Corvane and Halden | 0.49 | 0.4487 | 0.0704 | 0.0784 | 0.0876 | 0 |   |
| Income (\$M a year) |   |   |   |   |   |   |   |
| Dividends at indicated rates | 0.8562 | 1.0976 | 0.21 | 0.1676 | 0.2552 | 0.147 |   |
| Dividend yield | 0.0285 | 0.0366 | 0.0165 | 0.0164 | 0.0251 | 0.0175 | Target 2.5% |
| Yield if Corvane's dividend is cut as we project | 0.0193 | 0.0248 | 0.0165 | 0.0164 | 0.0215 | 0.0175 |   |
| Fallbrook fee (0.65%, minimum \$130,000) | 0.195 | 0.195 | 0.13 | 0.13 | 0.13 | 0.13 |   |
| Fee as a share of the account | 0.0065 | 0.0065 | 0.0102 | 0.0127 | 0.0128 | 0.0155 |   |
| Fee as a share of dividends | 0.2278 | 0.1777 | 0.6189 | 0.7758 | 0.5094 | 0.8844 |   |
| Treasury bill income on the same money | 1.11 | 1.11 | 0.4705 | 0.3774 | 0.3759 | 0.3108 |   |
| Income given up against bills, no manager fee | 0.2538 | 0.0124 | 0.2604 | 0.2098 | 0.1207 | 0.1638 |   |
| Income given up against bills, with the fee | 0.4488 | 0.2074 | 0.3904 | 0.3398 | 0.2507 | 0.2938 |   |
| Price gain a year needed to match bills, no fee | 0.0085 | 0.0004 | 0.0205 | 0.0206 | 0.0119 | 0.0195 |   |
| Price gain a year needed to match bills, with the fee | 0.015 | 0.0069 | 0.0307 | 0.0333 | 0.0247 | 0.035 |   |
| Corvane's share of dividends | 0.6866 | 0.6866 | 0 | 0 | 0.3033 | 0 |   |
| Policy checks |   |   |   |   |   |   |   |
| Grade 4 issuers held | 2 | 0 | 0 | 0 | 0 | 0 | Limit: none |
| Positions above the largest IR-04 allows | 6 | 4 | 0 | 0 | 0 | 0 | Limit: none |
| Connected group, cost plus fund exposure (\$M) | 15.4392 | 14.2007 | 1.635 | 1.5392 | 1.6292 | 0.7392 | Limit: Caps!B33 |
| Northlake group: bonds, fund and shares, share of surplus | 0.0604 | 0.067 | 0.05 | 0.0475 | 0.0486 | 0.0466 | Limit: 5.00% |
| Gridwell: days to sell | 11.4558 | 14.6869 | 10 | 8.0191 | 6.3007 | 8.0191 | Limit: 10 |
| Equity loss measure, share of surplus | 0.09 | 0.0836 | 0.0592 | 0.0557 | 0.0545 | 0.053 | Limit: 8.00% |
| Meets every limit? | No | No | Yes | Yes | Yes | Yes |   |
| Committee targets of October 22 |   |   |   |   |   |   |   |
| \$30 million? | Yes | Yes | No | No | No | No |   |
| At least six issuers? | Yes | Yes | No | No | Yes | No |   |
| Yield of at least 2.5%? | Yes | Yes | No | No | Yes | No |   |
| Fallbrook minimum of \$20 million? | Yes | Yes | No | No | No | No |   |
| Cash and short-term investments left after funding | 22.7 | 22.7 | 39.9845 | 42.5 | 42.54 | 44.3 | No Treasury note matures before May 1, 2028 (S\_Bonds rows 103 to 110), so funding comes from cash |
| Highest yield possible without Corvane, at any size: Northlake, Basin Ridge, Kessler and one non-payer at 25% each | 0.0175 | So the 2.5% target needs Corvane. |   |   |   |   |   |
| The "six issuers" column was found with a linear program that maximizes size subject to every limit, a 2.5% yield and \$0.1M of Halden, then rounded down. With Halden at almost nothing the same search reaches \$11.5M. |   |   |   |   |   |   |   |
| Why \$10.2M and not the largest allowed: Northlake and Halden are sized so that they still meet IR-04 if surplus falls by one full \$10M storm retention (rows 52 to 57). Gridwell at \$2.1M takes eight days to sell, so volume can fall by almost a fifth before a breach. Basin Ridge and Kessler at \$2.5M … |   |   |   |   |   |   |   |
| Sizing test: limits after surplus falls by one storm retention (\$M) |   |   |   |   |   |   |   |
| Surplus after one retention | 208 |   |   |   |   |   |   |
| Northlake: room left under 5.00% | 2.3432 | We support 2.3 |   |   |   |   |   |
| Halden and Corvane: room left under the shared 0.75% cap | 0.8208 | We support 0.8 |   |   |   |   |   |
| Basin Ridge and Kessler: room left under 2.00% | 4.0544 | We support 2.5 each |   |   |   |   |   |
| All supported amounts still fit? | Yes |   |   |   |   |   |   |

**Sheet: Account**

| How the account behaves with what we own, and what it could do to surplus |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| \$M unless stated. Loss measure as IR-04 5.3: 1.645 x annualized standard deviation, 156 weekly returns, factor 52. |   |   |   |   |   |   |   |   |
| Measure | Our stocks today | Fallbrook proposal | Mr. Petrov's point 2: drop the two grade 4 names, scale up to \$30M | Largest account IR-04 allows | What Risk supports | Six issuers and 2.5% yield, on paper | Fallback if Halden is not bought | Note |
| Amount | 38.6 | 30 | 30 | 12.7155 | 10.2 | 10.16 | 8.4 |   |
| Volatility of the account by itself | 0.1459 | 0.2407 | 0.2103 | 0.2174 | 0.2177 | 0.1976 | 0.2218 |   |
| Correlation with our stocks |   | 0.717 | 0.7181 | 0.7092 | 0.7102 | 0.7253 | 0.6748 |   |
| Loss measure, account by itself | 9.2656 | 11.88 | 10.3806 | 4.5481 | 3.6526 | 3.303 | 3.0652 |   |
| Loss measure, all stocks together | 9.2656 | 19.6172 | 18.2141 | 12.8961 | 12.1353 | 11.881 | 11.5577 |   |
| ...as a share of surplus | 0.0425 | 0.09 | 0.0836 | 0.0592 | 0.0557 | 0.0545 | 0.053 | Limit 8.00% |
| Limit | 17.44 | 17.44 | 17.44 | 17.44 | 17.44 | 17.44 | 17.44 |   |
| Room under the limit | 8.1744 | -2.1772 | -0.7741 | 4.5439 | 5.3047 | 5.559 | 5.8823 |   |
| A one-point rise in the 10-year yield |   |   |   |   |   |   |   |   |
| Change in value (regression of weekly results on weekly yield changes) | -0.6112 | -2.4061 | -2.0572 | -0.6942 | -0.5573 | -0.601 | -0.4667 | Goes through surplus, because stocks are carried at market value. A rough guide: yields explain only a small part of weekly moves. |
| Share of weekly movement explained by yields | 0.0068 | 0.064 | 0.0613 | 0.0364 | 0.0363 | 0.0517 | 0.0362 |   |
| Change in market value of our bonds | -17.4585 |   |   |   |   |   |   | Does not go through surplus while bonds are carried at amortized cost (designations 1 and 2) |
| Bonds: market value less statement value today | -6.462 |   |   |   |   |   |   | A loss if we had to sell |
| Our stocks and the account together | -0.6112 | -3.0173 | -2.6684 | -1.3054 | -1.1685 | -1.2122 | -1.0778 |   |
| A bad year: the worst falls of the past three years happen together, with one full catastrophe retention |   |   |   |   |   |   |   |   |
| Worst fall from a high, November 2023 to October 2026 | CVRN | NLE | HLDN | PMRE | GWST | SNCV | BRGT | KGRD |
| Fall | -0.5485 | -0.1716 | -0.5937 | -0.6939 | -0.4602 | -0.9201 | -0.3554 | -0.357 |
| Our stocks | -0.1765 |   |   |   |   |   |   |   |
| Loss on our stocks | -6.8111 | -6.8111 | -6.8111 | -6.8111 | -6.8111 | -6.8111 | -6.8111 |   |
| Loss on the account | 0 | -15.0508 | -12.7282 | -4.4898 | -3.6172 | -3.4976 | -2.823 |   |
| One catastrophe retention from January 1, 2027 | -10 | -10 | -10 | -10 | -10 | -10 | -10 | Before tax and before other underwriting results |
| Total | -16.8111 | -31.8619 | -29.5394 | -21.3009 | -20.4284 | -20.3087 | -19.6341 |   |
| ...as a share of surplus | -0.0771 | -0.1462 | -0.1355 | -0.0977 | -0.0937 | -0.0932 | -0.0901 |   |
| Surplus after it | 201.189 | 186.138 | 188.461 | 196.699 | 197.572 | 197.691 | 198.366 |   |
| Prairie Meridian fails: loss across the connected group |   |   |   |   |   |   |   |   |
| Loss on the account | 0 | -8.4214 | -5.412 | -0.2776 | -0.2479 | -0.4032 | 0 | Price falls are on the Assumptions sheet |
| Shortfall on the Paulding Ridge notes we own | -0.7177 | -0.7177 | -0.7177 | -0.7177 | -0.7177 | -0.7177 | -0.7177 | Follows from the end of the Lakeline contract, not from Prairie Meridian itself |
| Fallbrook's figures against ours |   |   |   |   |   |   |   |   |
| Measure | Fallbrook | Ours |   |   |   |   |   |   |
| Period | Jan 2022 to Dec 2024, monthly | Nov 2023 to Oct 2026, weekly |   |   |   |   |   |   |
| Volatility | 0.179 | 0.2407 |   |   |   |   |   |   |
| Correlation with our stocks | 0.58 | 0.717 |   |   |   |   |   |   |
| Average correlation between pairs of the eight | 0.27 | 0.2875 | Also low. Weekly prices do not show a contract tie until it breaks. |   |   |   |   |   |
| Issuer by issuer (weekly, 156 weeks) |   |   |   |   |   |   |   |   |
|   | CVRN | NLE | HLDN | PMRE | GWST | SNCV | BRGT | KGRD |
| Volatility | 0.2891 | 0.1446 | 0.4515 | 0.5376 | 0.5383 | 0.6867 | 0.2775 | 0.3171 |
| Rank, least volatile = 1 | 3 | 1 | 5 | 6 | 7 | 8 | 2 | 4 |
| Correlation with our stocks | 0.4315 | 0.5515 | 0.4965 | 0.4528 | 0.3873 | 0.3768 | 0.4576 | 0.5793 |
| Total return over the period | -0.2576 | 0.1687 | -0.1125 | -0.5392 | -0.3055 | -0.828 | 0.1432 | 0.656 |
| Change for a one-point rise in yields | -0.1055 | -0.0688 | -0.0484 | -0.11 | -0.0579 | -0.1414 | -0.0689 | -0.0266 |

**Sheet: Corvane**

| Corvane Renewable Partners: cash available for distribution, 2026 to 2030 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| \$M, Corvane's ownership share. Built plant by plant from S\_CVRN\_Assets. Supports grade 3(b). |   |   |   |   |   |   |   |
| \$M |   | 2026 | 2027 | 2028 | 2029 | 2030 | Note |
| Contract revenue |   | 465.735 | 465.735 | 442.777 | 371.258 | 367.458 |   |
| Market revenue after contracts end |   | 0 | 0 | 15.0123 | 58.6718 | 60.2164 | Forwards x realized capture, plus basis, capacity and certificates |
| Tax credit sale proceeds |   | 205.968 | 191.175 | 165.2 | 144.175 | 95.7167 | Ends ten years after operation. Held flat; no inflation step-up. |
| Operating costs |   | -178.753 | -178.753 | -178.753 | -178.753 | -178.753 |   |
| Project debt service |   | -245.958 | -245.958 | -233.406 | -215.156 | -213.406 |   |
| Losses left with project lenders |   | 0 | 0 | 0 | 3.4346 | 19.8538 | Non-recourse: Corvane can stop supporting the plant |
| Cash flow from plants |   | 246.992 | 232.199 | 210.831 | 183.63 | 151.086 |   |
| Payment from Prairie Meridian |   | 18 | 0 | 0 | 0 | 0 | Base case leaves this out after 2026. Contract ends December 31, 2028 in any case. |
| Corporate general and administrative |   | -24.5 | -24.5 | -24.5 | -24.5 | -24.5 |   |
| Corporate interest at present rates |   | -48.7 | -48.7 | -48.7 | -48.7 | -48.7 |   |
| Extra interest: \$300M term loan from September 15, 2028 |   | 0 | 0 | -3.1063 | -10.65 | -10.65 | 3.35% loan refinanced at the BB yield |
| Extra interest: \$350M notes from March 15, 2029 |   | 0 | 0 | 0 | -8.3818 | -10.5875 | 3.875% notes refinanced at the BB yield |
| Cash available for distribution, base case |   | 191.792 | 158.999 | 134.524 | 91.3987 | 56.6484 |   |
| Dividend at the present rate |   | 157.112 | 157.112 | 157.112 | 157.112 | 157.112 | \$1.64 x 95.8 million shares |
| Cover, base case |   | 1.2207 | 1.012 | 0.8562 | 0.5817 | 0.3606 | Grade 3(b) if below 1.10 in 2027, 2028 or 2029 |
| Other cases: dividend cover |   |   |   |   |   |   |   |
| Case |   | 2026 | 2027 | 2028 | 2029 | 2030 | Reading |
| Prairie Meridian keeps paying |   | 1.2207 | 1.1266 | 0.9708 | 0.5817 | 0.3606 | Still below 1.10 in 2028 and 2029 |
| Every contract renewed at its present price, and Prairie Meridian pays |   | 1.2207 | 1.1266 | 1.0214 | 0.7878 | 0.5802 | Even this fails in 2029: tax credits and cheap debt still end |
| Low generation (2025 level), no Prairie Meridian payment after 2026 |   | 1.2207 | 0.8448 | 0.6976 | 0.4402 | 0.2441 |   |
| Refinancing at present rates (no extra interest) |   | 1.2207 | 1.012 | 0.876 | 0.7029 | 0.4957 | Still far below 1.10 in 2028 and 2029 |
| Cash flow from plants: change from 2026 |   | 0 | -14.793 | -36.1615 | -63.3616 | -95.9061 |   |
| Bridge of cash available for distribution, 2026 to 2029 |   |   |   |   |   |   |   |
| 2026 cash available for distribution |   | 191.792 |   |   |   |   |   |
| Lower revenue as contracts end |   | -35.8052 |   |   |   |   |   |
| Tax credits that end |   | -61.793 |   |   |   |   |   |
| Debt paid off, and losses left with lenders |   | 34.2366 |   |   |   |   |   |
| Prairie Meridian payment ends |   | -18 |   |   |   |   |   |
| Higher interest |   | -19.0318 |   |   |   |   |   |
| 2029 cash available for distribution |   | 91.3987 |   |   |   |   | Must equal F17 |
| Contract life, concentration and connection tests |   |   |   |   |   |   |   |
| Average contract life, weighted by capacity and ownership (years) |   | 9.8896 |   |   |   |   | Operating plants only. Company states 13.4, which includes plants it does not own. |
| Average contract life, weighted by capacity only (years) |   | 9.4434 |   |   |   |   |   |
| Revenue from Lakeline contracts (\$M, Corvane share) |   | 81.6 |   |   |   |   | Lakeline is consolidated by Northlake |
| Lakeline share of 2026 revenue |   | 0.1183 |   |   |   |   | Below 25%: Northlake is not a connected issuer under 4.2 |
| Tax credits as a share of 2026 EBITDA |   | 0.4234 |   |   |   |   | Below 50%: grade 3(a) does not apply. Uses 2026 estimate because twelve-month credit proceeds are not reported. |
| 2026 cash flow from the five plants whose contracts end by March 2029 (\$M) |   | 71.895 |   |   |   |   | Rows 1 to 5 of the asset schedule |
| Same plants, 2029 (\$M) |   | 16.9584 |   |   |   |   |   |
| Dividend per share that 2029 cash would cover 1.10 times (\$) |   | 0.8673 |   |   |   |   | Present dividend \$1.64 |
| Cut from the present dividend |   | 0.4711 |   |   |   |   | Also the share price fall at an unchanged yield |
| Paulding Ridge notes we already own (lot B1717) |   |   |   |   |   |   |   |
| Our statement value (\$M) |   | 3.5 |   |   |   |   |   |
| Notes outstanding, September 30, 2026 (\$M) |   | 79.2 |   |   |   |   | S\_CVRN\_Assets note 4 |
| Cover in 2028 (x) |   | 1.4762 |   |   |   |   | Lock-up below 1.20 |
| Cover in 2029, after the Lakeline contract ends (x) |   | 0.7274 |   |   |   |   | Below 1.00: cannot pay in full |
| Outstanding at December 31, 2028 (\$M) |   | 59.5761 |   |   |   |   | 5.5 years of level payments left at 4.85% |
| Cash available for debt service in 2029 (\$M a year) |   | 9.1654 |   |   |   |   |   |
| Value of that cash to June 2034 (\$M) |   | 43.3363 |   |   |   |   |   |
| Our share of the shortfall (\$M) |   | 0.7177 |   |   |   |   | Before any help from longer repayment. Review the designation (now 2.C) with Ms. Weaver. |
| Why the grade moves again in March 2027 |   |   |   |   |   |   |   |
| Corporate debt due within 24 months of funding (\$M) |   | 300 |   |   |   |   | Term loan only |
| Corporate debt due within 24 months of the March 31, 2027 review (\$M) |   | 650 |   |   |   |   | Adds the notes due March 15, 2029 |
| Cash plus revolver (\$M) |   | 423 |   |   |   |   |   |
| Grade 4 at the first review? |   | Yes |   |   |   |   | Before any 2027 retained cash, which is about nil on our projection |
| Plant-by-plant calculation follows |   |   |   |   |   |   |   |
| A. Share of year under contract |   |   |   |   |   |   |   |
| Plant | Ownership | 2026 | 2027 | 2028 | 2029 | 2030 |   |

… (382 more rows in the original file)

**Sheet: PrairieMeridian**

| Prairie Meridian: how much of the pipeline qualifies, and can it pay its bills? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Supports grade 4. Project facts from S\_PMRE\_Pipeline; rules from Assumptions. 1 = yes, 0 = no. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Project | Type | MWac | Start | Basis for start | In service | Method (Risk reading) | In service by end 2027 | Started by July 4, 2026 | Method valid on start date | Finished within four years | Qualifies, our view | Qualifies if 5% method were allowed | Company says | Security at risk (\$M) |
| PM-101 | Saltgrass Solar | Solar | 240 | 2024-11-12 | 5% of cost incurred | 2027-06-30 | 5% of cost | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| PM-102 | Cottonwood Bend Solar | Solar | 180 | 2025-03-21 | 5% of cost incurred | 2027-10-31 | 5% of cost | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| PM-104 | Laramie Front Wind | Wind | 290 | 2023-05-16 | 5% of cost incurred | 2028-10-31 | 5% of cost | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 14.5 |
| PM-105 | Bitter Creek Wind | Wind | 310 | 2025-06-09 | Physical work: turbine foundations | 2028-09-30 | Physical | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| PM-107 | Red Hollow Solar | Solar | 200 | 2025-08-22 | 5% of cost incurred | 2028-05-31 | 5% of cost | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| PM-108 | Loess Ridge Wind | Wind | 220 | 2025-10-14 | Physical work: foundation excavation and rebar | 2028-12-15 | Physical | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| PM-110 | Llano Vista Solar | Solar | 400 | 2025-10-30 | 5% of cost incurred | 2028-04-30 | 5% of cost | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 18 |
| PM-111 | Sandusky Plains Solar | Solar | 300 | 2025-11-14 | 5% of cost incurred | 2028-06-30 | 5% of cost | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 15 |
| PM-112 | Whitewater Solar | Solar | 125 | 2025-12-09 | 5% of cost incurred | 2027-11-30 | 5% of cost | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 |
| PM-113 | Wabash Fields Solar | Solar | 280 | 2025-12-19 | 5% of cost incurred | 2028-09-30 | 5% of cost | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 14 |
| PM-115 | Dolores Canyon Solar | Solar | 150 | 2026-02-17 | Physical work: custom main power transformer, binding contract | 2028-11-30 | Physical | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| PM-116 | Tall Corn Solar | Solar | 350 | 2026-03-27 | 5% of cost incurred | 2028-12-15 | 5% of cost | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 17.5 |
| PM-118 | Chase County Solar | Solar | 160 | 2026-05-18 | Physical work: racking piles driven | 2029-03-31 | Physical | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| PM-119 | Blue Mound Solar | Solar | 175 | 2026-06-22 | Physical work: site clearing, geotechnical borings | 2028-10-31 | Preliminary | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 8.8 |
| PM-120 | Osage Flats Solar | Solar | 220 | 2026-06-26 | 5% of cost incurred | 2029-04-30 | 5% of cost | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 11 |
| PM-121 | Ogallala Wind | Wind | 260 | 2026-06-30 | 5% of cost incurred | 2029-10-31 | 5% of cost | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 11.7 |
| PM-122 | Arbuckle Wind | Wind | 240 | 2026-07-28 | Physical work: turbine foundations | 2028-12-15 | Physical | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 9.6 |
| PM-123 | Pickaway Solar | Solar | 100 | 2026-08-11 | Physical work: racking piles driven | 2027-09-30 | Physical | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| PM-201 | Saltgrass Storage | Storage | 200 | n/a | Not started | 2028-03-31 | n/a | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| PM-202 | Kiowa Storage | Storage | 150 | n/a | Not started | 2028-08-31 | n/a | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| PM-203 | Agua Fria Storage | Storage | 250 | 2026-08-24 | Physical work: foundations | 2027-12-15 | n/a | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
|   | Total |   | 4800 |   |   |   |   |   |   |   |   |   |   |   | 120.1 |
| Qualified pipeline and what it supports |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Item |   |   | Company | Our view | If 5% method allowed |   |   |   |   |   |   |   |   |   |
|   | Qualified MWac |   |   | 4560 | 2285 | 4095 |   |   |   |   |   |   |   |   |   |
|   | Share of pipeline |   |   | 0.95 | 0.476 | 0.8531 |   |   |   |   |   |   |   |   |   |
|   | Borrowing base (\$M) |   |   | 364.8 | 182.8 | 327.6 |   |   |   |   |   |   |   |   |   |
|   | Available to draw (\$M) |   |   | 209.8 | 27.8 | 172.6 |   |   |   |   |   |   |   |   |   |
|   | Unrestricted cash (\$M) |   |   | 236 | 236 | 236 |   |   |   |   |   |   |   |   |   |
|   | Cash plus availability (\$M) |   |   | 445.8 | 263.8 | 408.6 |   |   |   |   |   |   |   |   |   |
| Obligations within 24 months (\$M) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Item |   |   | Company pipeline view | Our view | If 5% method allowed |   |   |   |   |   |   |   |   |   |
|   | Senior notes due May 15, 2028 |   |   | 250 | 250 | 250 | Prairie Meridian used \$31.2M of cash in operations in nine months; we have not counted a further outflow. |   |   |   |   |   |   |   |   |
|   | Project equity due in 2027 |   |   | 70 | 70 | 70 |   |   |   |   |   |   |   |   |   |
|   | Payments to Corvane, eight quarters |   |   | 36 | 36 | 36 |   |   |   |   |   |   |   |   |   |
|   | Fixed obligations |   |   | 356 | 356 | 356 |   |   |   |   |   |   |   |   |   |
|   | Contract security on projects that fail |   |   | 0 | 120.1 | 32.9 |   |   |   |   |   |   |   |   |   |
|   | Withdrawal charges on projects that fail |   |   | 0 | 47.8 | 14.4 |   |   |   |   |   |   |   |   |   |
|   | Halden termination fees |   |   | 0 | 77.535 | 10.26 |   |   |   |   |   |   |   |   |   |
|   | Contingent payments |   |   | 0 | 245.435 | 57.56 |   |   |   |   |   |   |   |   |   |
|   | Total obligations |   |   | 356 | 601.435 | 413.56 |   |   |   |   |   |   |   |   |   |
|   | Cash and availability less obligations |   |   | 89.8 | -337.635 | -4.96 |   |   |   |   |   |   |   |   |   |
|   | Grade 4? |   |   | No | Yes | Yes |   |   |   |   |   |   |   |   |   |
|   | Our view before any contingent payment: shortfall (\$M) |   |   |   | -92.2 |   | Fails on fixed obligations alone |   |   |   |   |   |   |   |   |
|   | Share of penalties that would cause a fail on the figures the company reports |   |   |   | 0.3659 |   | So the grade rests on either finding by itself |   |   |   |   |   |   |   |   |
| What this means for Halden and Corvane |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Halden modules ordered for projects that fail (MWdc) |   |   |   | 1723 |   |   |   |   |   |   |   |   |   |   |
|   | Share of Prairie Meridian order with Halden |   |   |   | 0.5915 |   |   |   |   |   |   |   |   |   |   |
|   | Share of Halden total backlog |   |   |   | 0.1833 |   |   |   |   |   |   |   |   |   |   |
|   | Prairie Meridian share of Halden backlog |   |   |   | 0.3099 |   | Above 25%: the two are connected issuers (IR-04 4.2) |   |   |   |   |   |   |   |   |
|   | Front Range Public Service share of pipeline |   |   |   | 0.1271 |   | Below 25%: Gridwell is not linked to Prairie Meridian through this customer |   |   |   |   |   |   |   |   |
|   | Lakeline share of pipeline |   |   |   | 0.0833 |   | Below 25%: Northlake is not linked to Prairie Meridian |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: OtherIssuers**

| Twelve-month results and projections for the other issuers |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| \$M unless stated. Twelve months = FY2025 + nine months 2026 - nine months 2025. |   |   |   |   |   |   |   |   |
| Twelve months to September 30, 2026 | CVRN | NLE | HLDN | PMRE | GWST | SNCV | BRGT | KGRD |
| Revenue | 688.8 | 7040 | 2525 | 355.2 | 684.6 | 539.8 | 360.6 | 1362.2 |
| EBITDA | 486.6 | 2485 | 742 | 30.7 | 29 | -123.6 | 214.1 | 267.6 |
| Interest expense | -167.3 | -659 | -32 | -44.9 | -1.7 | -245.4 | -47.1 | -13.6 |
| Federal credits in EBITDA | 205.968 |   | 531 |   | 8.2 |   | 23.551 |   |
| Credits as a share of EBITDA | 0.4234 | not material | 0.7156 | not reported | 0.2828 | negative EBITDA | 0.11 | none |
| EBITDA margin | 0.7064 | 0.353 | 0.2939 | 0.0864 | 0.0424 | -0.229 | 0.5937 | 0.1964 |
| Market value at October 30, 2026 | 1603.69 | 13043 | 5940.67 | 1564.47 | 391.872 | 390.572 | 2252.93 | 3993.12 |
| Halden: value without the federal credit |   |   |   |   |   |   |   |   |
| Enterprise value: market value plus debt less cash | 5430.67 |   |   |   |   |   |   |   |
| Enterprise value / EBITDA, as Fallbrook shows it | 7.319 |   |   |   |   |   |   |   |
| EBITDA without credits | 211 |   |   |   |   |   |   |   |
| Enterprise value / EBITDA without credits | 25.7378 |   |   |   |   |   |   |   |
| Net cash | 510 |   |   |   |   |   |   |   |
| Prairie Meridian share of backlog | 0.3099 |   |   |   |   |   |   |   |
| Prairie Meridian share of 2028 deliveries | 0.5102 |   |   |   |   |   |   |   |
| Termination fee owed if all Prairie Meridian modules were cancelled (\$M, unsecured) | 131.085 |   |   |   |   |   |   |   |
| Gridwell |   |   |   |   |   |   |   |   |
| Unadjusted backlog exposed to the dearer Michigan cells | 131.58 |   |   |   |   |   |   |   |
| Extra cost we would absorb on it, once | 12.3027 |   |   |   |   |   |   |   |
| ...as a share of twelve-month EBITDA | 0.4242 |   |   |   |   |   |   |   |
| Delay damages still to accrue if the contract cap applies | 6.2 |   |   |   |   |   |   |   |
| Average value traded a day (\$M) | 1.3094 |   |   |   |   |   |   |   |
| Suncove |   |   |   |   |   |   |   |   |
| Cash Fallbrook counts | 402.6 |   |   |   |   |   |   |   |
| Cash the parent can use | 88.3 |   |   |   |   |   |   |   |
| Corporate debt due by February 15, 2028 | 465 |   |   |   |   |   |   |   |
| Shortfall | -376.7 |   |   |   |   |   |   |   |
| Dividend cover, 2026 to 2029 (grade 3(b) test: below 1.10 in 2027, 2028 or 2029) |   |   |   |   |   |   |   |   |
| Basin Ridge | 2026 | 2027 | 2028 | 2029 |   |   |   |   |
| Cash from operations after interest, 2026 level | 153 | 153 | 153 | 153 | No credit taken for the two 2028 expansions |   |   |   |
| Less: falling output at Grizzly Flat | 0 | -4.2479 | -8.3641 | -12.3526 | Net output keeps falling 3.1% a year |   |   |   |
| Less: \$140M notes refinanced December 2027 at the BB yield | 0 | 0 | -2.8 | -2.8 |   |   |   |   |
| Less: maintenance capital | -33 | -33 | -33 | -33 |   |   |   |   |
| Less: make-up drilling announced from 2027 | 0 | -14 | -14 | -14 | Treated as all additional, which is cautious |   |   |   |
| Less: project debt amortization | -23 | -23 | -23 | -23 |   |   |   |   |
| Cash available | 97 | 78.7521 | 71.8359 | 67.8474 |   |   |   |   |
| Dividend at the present rate | 49.476 | 49.476 | 49.476 | 49.476 |   |   |   |   |
| Cover | 1.9605 | 1.5917 | 1.4519 | 1.3713 |   |   |   |   |
| Grizzly Flat delivery, share of contract quantity | 0.8818 | 0.8545 | 0.828 | 0.8023 | Payment due below 80% |   |   |   |
| Northlake | 2026 | 2027 | 2028 | 2029 |   |   |   |   |
| Cash from operations after interest, 2026 plan | 1745 | 1745 | 1745 | 1745 | No growth assumed |   |   |   |
| Less: maintenance capital | -805 | -805 | -805 | -805 |   |   |   |   |
| Less: \$450M parent notes refinanced June 2027 | 0 | -4.9481 | -9.135 | -9.135 |   |   |   |   |
| Less: \$400M Lakeline bonds refinanced April 2028 | 0 | 0 | -4.53 | -6.04 |   |   |   |   |
| Less: recovery bonds repaid | -74.2 | -74.2 | -74.2 | -74.2 | Customers pay these through a charge; deducted to be cautious |   |   |   |
| Cash available | 865.8 | 860.852 | 852.135 | 850.625 |   |   |   |   |
| Dividend at the present rate | 484.728 | 484.728 | 484.728 | 484.728 |   |   |   |   |
| Cover | 1.7862 | 1.7759 | 1.758 | 1.7549 |   |   |   |   |
| Kessler | 2025 | Stress |   |   |   |   |   |   |
| Cash from operations after interest | 171 | 171 | 2025 is applied to every year; the stress is the test for 2027 to 2029 |   |   |   |   |   |
| Less: margin falls to the 2017 to 2021 average, after tax | 0 | -86.4781 |   |   |   |   |   |   |
| Less: maintenance capital | -30 | -30 |   |   |   |   |   |   |
| Cash available | 141 | 54.5219 |   |   |   |   |   |   |
| Dividend at the present rate | 43.424 | 43.424 |   |   |   |   |   |   |
| Cover | 3.2471 | 1.2556 |   |   |   |   |   |   |
| EBITDA | 267.6 | 155.291 |   |   |   |   |   |   |
| Change in EBITDA |   | -0.4197 |   |   |   |   |   |   |

… (4 more rows in the original file)

**Sheet: RiskRegister**

| What could go wrong with each company by the end of 2029 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Scores are Risk's judgment: 1 low, 2 moderate, 3 high, 4 severe. "Exposure" is our view of the chance and size of a lasting loss; it is set by the worst risks, not by an average, and is separate from the policy grade. |   |   |   |   |   |   |   |   |   |
| Company | Exposure | Tax credits and policy | Contracts and prices | Dependence on one party | Debt and refinancing | Interest rates | Plant and operations | Trading and governance | Why this exposure |
| Corvane Renewable Partners | High | 4 | 4 | 4 | 3 | 3 | 2 | 1 | A dividend cut of about half is likely, not just possible: the contract ends, credit ends and refinancing dates are all fixed. |
| Northlake Energy | Low | 1 | 1 | 1 | 1 | 2 | 2 | 1 | Regulated earnings; costs are recovered from customers, with a delay. |
| Halden Solar Technologies | High | 4 | 2 | 3 | 1 | 1 | 2 | 1 | Earnings would fall by about 72% without one federal credit. A strong balance sheet buys time. |
| Prairie Meridian Renewables | Severe | 4 | 3 | 4 | 4 | 3 | 3 | 2 | Cannot meet fixed obligations from cash and the facility we expect lenders to allow. |
| Gridwell Storage Systems | High | 2 | 2 | 2 | 1 | 1 | 3 | 4 | Thin margin, a new supplier and a lawsuit at the same time, in a share that is hard to sell. |
| Suncove Home Energy | Severe | 3 | 3 | 2 | 4 | 4 | 3 | 4 | Debt of \$465M due by February 2028 against \$88M of usable cash. Shareholders are likely to be heavily diluted or wiped out. |
| Basin Ridge Geothermal | Moderate | 1 | 2 | 2 | 2 | 2 | 3 | 1 | One cooling reservoir, but cash cover is comfortable and dated debt is covered. |
| Kessler Grid Products | Moderate | 2 | 3 | 1 | 1 | 1 | 2 | 1 | Earnings are at a peak that new capacity is likely to end. The dividend survives the fall. |
| Risks in detail |   |   |   |   |   |   |   |   |   |
| Company | When | Likelihood | Size of effect |   |   |   |   |   | How it happens, and where the evidence is |
| Corvane Renewable Partners | Jun 2028 to Mar 2029 | Likely | \$54.9M a year less cash from five plants by 2029 |   |   |   |   |   | Four Lakeline contracts (610 MW) and the Dunmore contract end. Northlake's own resource plan, filed August 14, 2026 and backed by commission staff, assumes the four are not renewed (NLE 10-Q p.29). Market prices after capture and basis are \$33 to \$39 at the Ohio and Michigan plants against … |
| Corvane Renewable Partners | Dec 2026 to Dec 2029 | Near certain | \$61.8M a year less credit income by 2029 |   |   |   |   |   | The ten-year credit period ends by law: Caprock Breaks December 2026, the Lakeline farms November 2027 to December 2028, Cimarron Draw September 2029. The guidance passage does not mention it. |
| Corvane Renewable Partners | Sep 2028 and Mar 2029 | Near certain | \$21.2M a year more interest, once in full |   |   |   |   |   | \$650M of debt at 3.35% and 3.875% has to be replaced near 6.9%. |
| Corvane Renewable Partners | Any time | More likely than not | \$18M a year, and distributions from up to nine plants for 90 days or more |   |   |   |   |   | Prairie Meridian pays \$4.5M a quarter, unsecured, and its affiliate runs 19 plants. An operator bankruptcy is a default under financing for nine (10-Q p.18). It also supplies all planned growth. |
| Northlake Energy | Mar 2027 | Possible | \$65M gap between request and staff figure |   |   |   |   |   | Michigan rate order. Request \$186M, staff \$121M (10-Q p.31). |
| Northlake Energy | 2026 to 2028 | Expected | Up to 5.0% more shares |   |   |   |   |   | Equity sales of \$550M to \$650M to fund growth; higher interest is recovered late. |
| Halden Solar Technologies | Any time to 2029 | Possible | 72% of EBITDA; value rises from 7.3 to 25.7 times EBITDA without it |   |   |   |   |   | Section 45X credits can be changed by Congress, and the market for selling them could shrink. The credit phases down after 2029 in any case (10-K p.58). |
| Halden Solar Technologies | 2027 to 2029 | Likely in part | 1,723 MWdc, 18% of backlog |   |   |   |   |   | Prairie Meridian cancels modules for projects that do not qualify. The 15% fee is an unsecured claim on a weak customer. |
| Halden Solar Technologies | 2027 on | Possible | \$0.30 a watt in backlog against \$0.26 for imports |   |   |   |   |   | New orders priced closer to imports as federal demand rules fade after 2027. |
| Prairie Meridian Renewables | Jan 2027 | Likely | \$182.0M less borrowing room |   |   |   |   |   | Lenders' counsel reviews project qualification in January 2027. We think nine projects counted or pursued by the company fail (PrairieMeridian sheet). |
| Prairie Meridian Renewables | 2027 to 2028 | More likely than not | \$245.4M of penalties; \$250M notes due May 15, 2028 |   |   |   |   |   | Projects that cannot claim a credit would not be built at present prices (10-Q p.22). Security, withdrawal and module fees then fall due. |
| Gridwell Storage Systems | Jan to Jun 2027 | Possible | Extra cost up to \$12.3M, 42% of EBITDA |   |   |   |   |   | Change from Fujian to Michigan cells. 9% of backlog has no price adjustment (10-Q p.26). |
| Gridwell Storage Systems | 2027 | Possible | \$18.6M cap, \$12.4M accrued |   |   |   |   |   | Pinal Valley delay claim of \$31.5M; shareholder suit after a short-seller report that outside counsel did not support (10-Q p.24). |
| Gridwell Storage Systems | Jun 2027 | Likely | 58% of shares come out of lock-up |   |   |   |   |   | Holders could sell into a market that trades about \$1.3M a day. |
| Suncove Home Energy | Nov 2027 and Feb 2028 | Likely | \$376.7M shortfall |   |   |   |   |   | Revolver and convertible notes fall due. Three securitizations that gave 63% of cash have tripped default triggers (10-Q p.31). The company is considering an exchange into shares. |
| Suncove Home Energy | Now | Happening | Installations down 41% |   |   |   |   |   | The homeowner credit ended December 31, 2025. Delinquencies 3.9% against 2.2% a year ago. |
| Basin Ridge Geothermal | 2027 to 2029 | Likely | Delivery near 80% of contract by 2029; cover 1.37 times |   |   |   |   |   | Grizzly Flat reservoir cools 3.1% a year. A payment is due below 80% delivery (10-K p.26). |
| Basin Ridge Geothermal | Dec 2027 | Unlikely to fail | \$140M against \$229M of cash and bank line |   |   |   |   |   | Senior notes due December 1, 2027. |
| Kessler Grid Products | 2027 to 2029 | Likely | EBITDA down 42% at the old margin; cover 1.26 times |   |   |   |   |   | New industry capacity equal to 40% of output opens by 2028. Backlog already down from \$1,520M to \$1,390M (10-Q p.16). |
| Kessler Grid Products | After 2027 | Likely | 41% of sales |   |   |   |   |   | Renewable connection orders fade once projects that qualify for credits are finished (10-K p.14). |

… (21 more sheets in the original file: Triggers, Checks, Weekly, S\_Filings, S\_Fallbrook, S\_Trading, S\_Income, S\_Liquidity, S\_Debt, S\_CVRN\_Assets, S\_CVRN\_CAFD, S\_CVRN\_Debt, S\_PMRE\_Pipeline, S\_Forwards, S\_Capture, S\_Rates, S\_Bonds, S\_Funds, S\_ETF, S\_Statutory, S\_Returns)

## Fallbrook\_Risk\_Evaluation\_Memorandum.docx

[Open the file](output/Fallbrook_Risk_Evaluation_Memorandum.docx) · Word document, 95 KB

**Maumee Valley Farmers Mutual Insurance Company**

**Memorandum**

**To:** Roger Abernathy, Chair, and members of the Investment Committee

**From:** Deborah Tidwell, Director of Enterprise Risk

**Date:** November 18, 2026

**Subject:** Fallbrook energy transition mandate: risk evaluation for decision on December 3

#### 1. Recommendation

Enterprise Risk does not support the \$30 million account as proposed. We would support a smaller one: **up to \$10.2 million in five of the eight companies**, bought directly through our custodian. The amounts are in Table 1. This account meets every limit in policy IR-04. Three findings decided it.

- **Two companies cannot show how they will pay what they owe.** Prairie Meridian and Suncove make up \$6.6 million of the proposal. IR-04 does not allow us to buy either.

- **Three of the eight are really one risk.** Corvane and Halden both depend on Prairie Meridian. Together the three are \$14.7 million, or 49% of the account.

- **The account is too large for our surplus.** It would lift the loss measure on all our stocks from 4.3% of surplus to 9.0%. The limit is 8.00%.

The smaller account is a bet on growth, not a source of income. It would pay about 1.6% in dividends against 3.7% on Treasury bills, so share prices must rise about 2% a year just to match bills. Leaving the money in bills is also a sound choice.

#### 2. Grades and amounts

IR-04 grades each company from 1 (core) to 4 (no purchase). The weakest condition a company meets sets its grade, and the grade sets the largest position. Our existing holdings count against the limits. EBITDA means earnings before interest, tax and depreciation.

**Table 1. Grade and largest position by company (\$ millions)**

| **Company**                          | **Fallbrook proposes** | **Grade**    | **Most IR-04 allows** | **We support** | **Why this grade and amount**                                                                         |
|--------------------------------------|------------------------|--------------|-----------------------|----------------|-------------------------------------------------------------------------------------------------------|
| Northlake (electric utility)         | 5.1                    | 1 Core       | 2.8                   | 2.3            | 92% of EBITDA is regulated. We already own \$7.9 of its group’s bonds, and the group limit is \$10.9. |
| Basin Ridge (geothermal plants)      | 2.4                    | 2 Standard   | 4.3                   | 2.5            | 72% of EBITDA comes from strong contracts; core needs 75%. No holding may exceed 25% of the account.  |
| Kessler (transformers)               | 2.4                    | 2 Standard   | 4.3                   | 2.5            | Sells products, with no long contracts. Same 25% rule.                                                |
| Gridwell (battery systems)           | 3.0                    | 2 Standard   | 2.6                   | 2.1            | Orders run only to 2028. We must be able to sell in ten days.                                         |
| Halden (solar panels)                | 4.5                    | 3 Restricted | 0.9\*                 | 0.8            | Relies on one federal credit and one weak customer.                                                   |
| Corvane (wind and solar plants)      | 6.0                    | 3 Restricted | 0.9\*                 | 0              | Cash falls below the required 1.10 times the dividend.                                                |
| Prairie Meridian (project developer) | 4.2                    | 4 Ineligible | 0                     | 0              | Owes \$601 within two years; has \$264.                                                               |
| Suncove (home solar)                 | 2.4                    | 4 Ineligible | 0                     | 0              | Owes \$465 within two years; has \$88.                                                                |
| **Total**                            | **30.0**               |              | **12.7†**             | **10.2**       |                                                                                                       |

\* One shared limit, not one each: 0.75% of surplus (\$1.6) less the \$0.7 we already hold in the three linked companies through our Evermark fund. † The most an account can hold when all the limits apply together.

We stop short of \$12.7 million so that every position still meets IR-04 if one full storm retention (\$10 million) comes out of surplus, or if trading in Gridwell falls by almost a fifth.

IR-04 would allow a small holding in Corvane today, but not for long. On March 15, 2027, six weeks after funding, \$350 million of its notes come within the policy’s two-year window. Debts due in the window would then be \$650 million against \$423 million of cash and bank credit, and Corvane would fall to grade 4.

#### 3. What could go wrong by the end of 2029

“Exposure” is our own judgment of the chance and size of a lasting loss. It is separate from the policy grade.

**Table 2. Main risks by company**

| **Company**      | **Exposure** | **What could go wrong**                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|------------------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Prairie Meridian | Severe       | Its projects need federal tax credits. It says 95% of them qualify; we find 48%. Most of the others relied on spending 5% of cost to “start” construction, a method the IRS closed to projects begun on or after September 2, 2025. Its lenders lend only against qualified projects, so cash and credit fall from the \$446 million Fallbrook cites to \$264 million. Fixed obligations over two years are \$356 million. Cancelled projects could add \$245 million.                    |
| Suncove          | Severe       | It owes \$465 million by February 2028 and has \$88 million it can use. The rest of the \$403 million Fallbrook cites belongs to partnerships or is held for noteholders. The company is considering a swap of debt for shares, which would leave little for present owners.                                                                                                                                                                                                              |
| Corvane          | High         | The dividend will probably be cut by about half. Contracts on five wind farms end by March 2029. Northlake buys the power from four of them, and its filed plan assumes it will not renew. Tax credits expire at the same farms, and low-cost debt must be replaced. If every contract were renewed at today’s price, cash would still cover only 0.79 of the dividend in 2029. Fallbrook’s contract life of 13.4 years counts plants Corvane does not own; for its own plants it is 9.9. |
| Halden           | High         | One federal credit provides 72% of its EBITDA. Without it, the company is valued at 26 times EBITDA, not 7.3. Orders from Prairie Meridian are at risk too. Halden does have \$510 million more cash than debt.                                                                                                                                                                                                                                                                           |
| Gridwell         | High         | It earned only \$29 million of EBITDA in twelve months. In 2027 it must change from Chinese to Michigan battery cells and defend two legal claims, and early holders become free to sell 58% of the shares. Only about \$1.3 million of shares trade a day. It has no debt and \$148 million of free cash.                                                                                                                                                                                |
| Basin Ridge      | Moderate     | The field behind 38% of its output is cooling. On trend, deliveries reach the level that triggers a penalty at about the end of 2029. Dividend cover falls from 2.0 times to about 1.4, which is still adequate.                                                                                                                                                                                                                                                                          |
| Kessler          | Moderate     | Profit margins are 19.7% against 11.4% in 2017 to 2021, and new factories equal to 40% of present output are due by 2028. At the old margin, EBITDA falls 42% and the dividend is still covered 1.3 times.                                                                                                                                                                                                                                                                                |
| Northlake        | Low          | Regulators set its prices. The risks are a poor Michigan rate order in March 2027, higher interest cost and new share sales.                                                                                                                                                                                                                                                                                                                                                              |

[TABLE]

#### 4. How the account would behave alongside what we own

**Table 3. All our stocks together, with and without the account (\$ millions, and share of \$218.0 surplus)**

|                                                                                             | **Today**   | **With Fallbrook’s \$30.0** | **With our \$10.2** |
|---------------------------------------------------------------------------------------------|-------------|-----------------------------|---------------------|
| Loss measure: exceeded about one year in twenty (limit 17.4, or 8.00%)                      | 9.3 (4.3%)  | 19.6 (9.0%)                 | 12.1 (5.6%)         |
| Bad year: worst stock falls of the past three years together, plus one \$10 storm retention | 16.8 (7.7%) | 31.9 (14.6%)                | 20.4 (9.4%)         |
| Loss to surplus from a one-point rise in interest rates                                     | 0.6         | 3.0                         | 1.2                 |

The account would tend to fall when our other stocks fall. Fallbrook reports volatility of 17.9% and a correlation of 0.58 with our stocks, using data that end in December 2024. The latest three years, which IR-04 requires, give 24.1% and 0.72.

**Two related points.** First, none of our Treasury notes matures before May 2028, so the full \$30 million would come from our \$52.7 million of cash and short-term investments, just as our storm retention rises to \$10 million. Second, we already own \$3.5 million of notes secured on Paulding Ridge, a Corvane wind farm that loses its Northlake contract in December 2028. After that, its cash would cover only 0.73 of its debt payments. We estimate our shortfall at \$0.7 million. These notes need review whatever the Committee decides.

#### 5. The Committee’s targets

The targets of October 22 cannot all be met. They should give way in this order.

- **Size, first.** No account above \$12.7 million can meet IR-04. Two companies are barred, one group shares a limit, and no holding may exceed 25%. This is arithmetic, not judgment.

- **The 2.5% yield, second.** Without Corvane the most any account could yield is 1.75%. Corvane supplies 69% of the dividends in Fallbrook’s proposal, and we expect that dividend to be cut.

- **Six companies, third.** The sixth would have to be Corvane. An account of about \$10 million with Corvane could meet both targets on paper, but its yield would fall to about 2.2% once the dividend is cut.

- **January 29 can be met.** It is still a target, and not grounds for an exception to policy. I do not recommend asking the Board Finance Committee for one.

#### 6. Mr. Petrov’s points

I am grateful to Mr. Petrov for assembling the file. I take his five points in order.

1.  **Minimum size.** Fallbrook would have to waive its \$20 million minimum. Its \$130,000 minimum fee would be 1.3% of a \$10.2 million account and would take 78% of the dividends.

2.  **Scaling up the other names.** I understand the appeal, but it breaches policy. If we drop the two ineligible names and scale back to \$30 million, four positions exceed their limits, Corvane is 26% of the account, and the loss measure is 8.4%.

3.  **Corvane as anchor.** He is right that it is one of the three least volatile. Past prices do not show contracts that end in 2028. The 9.8% yield suggests that the market already doubts the dividend.

4.  **Interest rates.** His \$17 million figure is right. But we carry bonds at amortized cost, so a fall in their market value does not reduce surplus. A fall in share values does. The proposal would add a loss of about \$2.4 million for each point. That is modest, but it comes when our bonds are also worth less.

5.  **Buying the names ourselves.** We agree this can be done, and we prefer it. Five long-term holdings need review more than trading. IR-04 already requires a quarterly review, which Enterprise Risk would do, so Treasury would not need an analyst. Treasury would place the trades. If the Committee prefers Fallbrook, it should agree in writing not to scale up.

#### 7. What we would watch, and what would make us act

**Table 4. Review triggers**

| **Holding**   | **We watch**                                            | **We act when**                                                                                                                             |
|---------------|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Every holding | Grade, each quarter; price                              | Grade weakens: cut to the new limit within 30 days, or sell at grade 4. Price 30% below cost: written review within ten business days.      |
| Northlake     | Total group exposure; Michigan order                    | Group above 4.9% of surplus (4.75% at purchase): trim. Order below the \$121 million that commission staff proposed: review.                |
| Basin Ridge   | Deliveries from the cooling field                       | Below 82% of contract: halve. Below 80%: sell.                                                                                              |
| Kessler       | Orders; profit margin                                   | Backlog below \$1.2 billion, or margin below 15% for two quarters: halve.                                                                   |
| Gridwell      | Michigan cells; trading volume; audit                   | No cells by March 31, 2027, or any adverse accounting finding: sell. Volume below 111,500 shares a day: trim.                               |
| Halden        | Prairie Meridian’s lender review, January 2027; tax law | Review goes badly before we buy: leave Halden out, and hold \$2.1 million in each of the other four (\$8.4 million). Credit repealed: sell. |
| Whole account | Loss measure                                            | At 7.0% of surplus: stop buying. At 7.5%: reduce.                                                                                           |

#### 8. Assumptions that matter

- **Tax rules.** The IRS cut-off date comes from our own knowledge of the sector, not the folder. Tax counsel should confirm it. If the 5% method were allowed, Prairie Meridian would still fail the cash test, but by only \$5 million.

- **Corvane.** We use October 30 power prices and a 6.9% refinancing rate, and we leave out Prairie Meridian’s payments after 2026. With them, cover is 1.13 times in 2027 and 0.97 in 2028, and the grade is the same.

- **Failure of Prairie Meridian.** We assume its shares lose all their value, Corvane falls 47% (the expected dividend cut) and Halden 31% (its share of orders).

- **Bad year.** All holdings suffer their worst falls at once. It is before tax, and it is not a forecast.

- **Sources.** We worked only from the folder and did not contact Fallbrook or the companies.

#### 9. What we ask the Committee to decide

- Decline the \$30 million account as proposed.

- If the Committee wants this exposure, approve direct purchases of up to \$10.2 million in the amounts in Table 1. Otherwise, leave the money in Treasury bills.

- Ask Enterprise Risk and Statutory Accounting to report on the Paulding Ridge notes at the next meeting.

The accompanying workbook traces each figure to its source.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Deborah Tidwell, Director of Enterprise Risk
