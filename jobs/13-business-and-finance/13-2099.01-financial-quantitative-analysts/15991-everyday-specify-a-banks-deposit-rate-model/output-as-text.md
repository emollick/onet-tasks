# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LedgerPath\_DR-4\_deposit\_rate\_import\_PSB.xlsx

[Open the file](output/LedgerPath_DR-4_deposit_rate_import_PSB.xlsx) · Excel workbook, 9 KB

**Sheet: Instructions**

- LedgerPath ALM - Deposit rate assumption import (form DR-4)
- Client: Pensaukee State Bank (PSB)     Model owner at Voyageur: Logan Watson
- How the model uses each line
- BETA method.  Rate(t) = max\[ FLOOR , Rate(t-1) + S \], where S is the average of b x dD over the PHASE\_MO months t-LAG\_MO, t-LAG\_MO-1, ... , t-LAG\_MO-PHASE\_MO+1.  dD(s) = D(s) - D(s-1) is the monthly change in the driver. b = BETA\_UP when dD is positive and BETA\_DN when it is negative.
- So a move in the driver starts to show LAG\_MO months later and is fully in after PHASE\_MO months, in equal steps. LAG\_MO 0 and PHASE\_MO 1 puts all of it in the same month. The run starts from the latest actual rate on file.
- INDEX method.  Rate(t) = max\[ FLOOR , MULT x D(t-LAG\_MO) + SPREAD \].
- Fields
- METHOD: BETA or INDEX
- DRIVER: one per product - EFFR (effective fed funds, monthly average), PRIME (month-end), UST3M or UST1Y (Treasury constant maturity, monthly average)
- BETA\_UP, BETA\_DN: decimals, two places, 0.00 to 1.50. BETA only. Enter the same number twice for a symmetric beta.
- LAG\_MO: whole months, 0 to 12.   PHASE\_MO: whole months, 1 to 12, BETA only.
- MULT: decimal, two places.   SPREAD: percentage points, may be negative. INDEX only.
- FLOOR: percent, two places.
- DOC\_REF: section of the specification that supports the line.
- Leave fields that do not apply to the method blank. Do not add columns or change product codes.
- CD12 is the posted 12-month offering rate, averaged over the days of the month. It prices new and renewing CDs only; CDs on the books run off at their contract rates from the account file. The 6- and 24-month rates are set in the model as spreads to CD12.
- All other products are the average rate paid for the month, annualized on actual/365.

**Sheet: Current**

| Assumptions in the model at 1/31/2026 (carried since set-up, 2016) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PROD\_CD | PROD\_DESC | METHOD | DRIVER | BETA\_UP | BETA\_DN | LAG\_MO | PHASE\_MO | MULT | SPREAD | FLOOR | DOC\_REF |
| NOW | Interest checking | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |
| SAV | Statement savings | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |
| MMKT | Shoreline money market | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |
| PUBF | Public funds money market | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |
| CD12 | 12-month CD, new volume | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |

**Sheet: Import**

| Import sheet - one line per product |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PROD\_CD | PROD\_DESC | METHOD | DRIVER | BETA\_UP | BETA\_DN | LAG\_MO | PHASE\_MO | MULT | SPREAD | FLOOR | DOC\_REF |
| NOW | Interest checking | BETA | EFFR | 0.06 | 0.06 | 3 | 6 |   |   | 0.05 | Section 3.1 |
| SAV | Statement savings | BETA | EFFR | 0.16 | 0.1 | 2 | 6 |   |   | 0.05 | Section 3.2 |
| MMKT | Shoreline money market | BETA | EFFR | 0.46 | 0.56 | 1 | 3 |   |   | 0.1 | Section 3.3 |
| PUBF | Public funds money market | INDEX | EFFR |   |   | 1 |   | 1 | -0.25 | 0.1 | Section 3.4 |
| CD12 | 12-month CD, new volume | BETA | UST1Y | 0.79 | 0.79 | 1 | 1 |   |   | 0.1 | Section 3.5 |

## PSB\_deposit\_rate\_specification\_Feb2026.docx

[Open the file](output/PSB_deposit_rate_specification_Feb2026.docx) · Word document, 213 KB

Specification for the Asset/Liability Committee of Pensaukee State Bank, meeting of February 26, 2026. Prepared by Voyageur Balance Sheet Advisors, February 20, 2026, in response to review finding 25-02.

#### 1. Recommended settings

**Decision for ALCO:** approve the settings in Table 1 for the March 31, 2026 run. They replace the present setting, which moves every product by 25% of the change in prime, in the same month, in both directions.

Table 1. Recommended settings

| **Product**                       | **Market rate it follows**                 | **Lag**  | **Phase-in** | **Rising beta** | **Falling beta** | **Floor** | **History used**                 |
|-----------------------------------|--------------------------------------------|----------|--------------|-----------------|------------------|-----------|----------------------------------|
| **Interest checking**             | Effective fed funds                        | 3 months | 6 months     | 0.06            | 0.06             | 0.05%     | Oct 2017 – Jan 2026 (100 months) |
| **Savings**                       | Effective fed funds                        | 2 months | 6 months     | 0.16            | 0.10             | 0.05%     | Oct 2017 – Jan 2026 (100 months) |
| **Money market (Shoreline)**      | Effective fed funds                        | 1 month  | 3 months     | 0.46            | 0.56             | 0.10%     | May 2022 – Jan 2026 (45 months)  |
| **Public funds**                  | Effective fed funds less 0.25, by contract | 1 month  | n/a          | 1.00            | 1.00             | 0.10%     | Jul 2021 – Jan 2026 (55 months)  |
| **12-month CD, new and renewing** | 1-year Treasury                            | 1 month  | 1 month      | 0.79            | 0.79             | 0.10%     | Oct 2017 – Jan 2026 (100 months) |

Beta is the share of a market move that reaches the deposit rate. Lag is the months before a move begins to show. Phase-in is the months over which it arrives, in equal steps; 1 month means all at once. Market rates are monthly averages. DR-4 enters public funds by the INDEX method (multiplier 1.00, spread −0.25), so its beta and phase-in fields are blank there. The other four products use the BETA method.

**Example.** If fed funds falls one point this month, the money market rate falls 0.56 point in three equal steps over the next three months. Interest checking falls 0.06 point, starting in three months and finishing in eight.

**What ALCO should know before voting**

- **The 25% setting is too high for some products and too low for others.** It moves interest checking about four times too much and savings about twice too much. It moves public funds, CDs and money market far too little.

- **The new settings track better.** Over the last twelve months the average monthly miss falls from 13.8 basis points to 2.4 on money market, 21.0 to zero on public funds, 15.1 to 4.1 on CDs and 5.5 to 0.8 on checking. Savings improves less, from 7.0 to 3.7 (Section 4).

- **Expect deposits to look more rate-sensitive in both directions,** mainly because of CDs. Across the other four products the old errors largely cancel in total (Section 5).

- **The falling beta on money market is the least certain number.** It rests on one falling-rate period: ten months of declines totaling 1.69 points.

- **Public funds assumes the depository agreement renews on the same terms** on July 1, 2026. If it does not, that line has to change.

#### 2. Data and method

**Rates modeled.** For interest checking, savings, money market and public funds, the rate is interest accrued for the month divided by the average daily ledger balance, annualized on actual/365, from the Bank’s monthly core extract. For the CD it is the posted 12-month rate averaged over the days of the month, from the rate sheet log. Both match the definitions in DR-4. Holiday Club is fixed at 0.10% and is not modeled.

**One adjustment.** March 2023 money market interest includes a \$41,151.95 catch-up. We moved \$19,846.20 back to January 2023 and \$21,305.75 to February 2023, where it was earned. Nothing else was changed.

**Market rates tested.** Effective fed funds, prime, the 3-month Treasury and the 1-year Treasury, all from Voyageur’s monthly rate file. These are the four the model accepts.

**Estimation.** We ran the model’s own formula through the history, for each market rate and each combination of lag (0 to 12 months) and phase-in (1 to 12 months) the data allow. For each product we kept the combination with the smallest typical miss between the formula and the rate paid, and rounded the betas to the two decimals DR-4 takes. Standard errors allow for errors that carry over from one month to the next. A second test on month-to-month changes, and a resampling test of the timing, are in Appendix A. “Typical miss” below is the root-mean-square difference over the whole history used; one basis point is 0.01 percentage point.

**Floors** are the lowest rates the Bank says it will pay. They are policy, not estimates.

Figure 1. Rate paid and recommended setting, percent

(picture: Five small line charts comparing the rate paid on each product with the rate the recommended setting gives, October 2017 to January 2026. The lines nearly coincide.)

Each dashed line is the setting run forward from the first month shown, without being reset to the actual rate.

#### 3. Specification by product

The letters refer to the reviewers’ list in finding 25-02. Owner, review dates and limits common to all products are in Section 6.

##### 3.1 Interest checking (NOW)

| **Setting**                 | **Fed funds, lag 3 months, phase-in 6 months, beta 0.06 rising and falling, floor 0.05%.**                                                                                                                                                                                                                                                                            |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **(a) Rate**                | Average rate paid across the three balance tiers. No adjustment.                                                                                                                                                                                                                                                                                                      |
| **(b) Market rate**         | Fed funds, typical miss 0.70 basis points. Prime is nearly as close (0.75) because it moves with fed funds. We use fed funds because it fits slightly better here and more clearly on money market, it is a monthly average where the prime series is month-end, and it keeps four products on one rate. The 3-month (0.91) and 1-year Treasury (1.24) fit less well. |
| **(c) Period**              | October 2017 to January 2026: everything available by product. No change in the product. It covers two periods of rising rates and two of falling rates.                                                                                                                                                                                                              |
| **(d) Timing, up and down** | The delay fits a committee that moves this rate rarely and in small steps. The estimates are 0.060 rising and 0.060 falling, and the data do not reject one beta for both (p = 0.72).                                                                                                                                                                                 |
| **(e) Support**             | 95% ranges 0.059 to 0.061 rising and 0.058 to 0.062 falling.                                                                                                                                                                                                                                                                                                          |
| **(f) Last 12 months**      | Average monthly miss 0.8 basis points, against 5.5 for the 25% setting.                                                                                                                                                                                                                                                                                               |
| **(g) Limits**              | A shift of balances between tiers would move this average with no rate decision. Nearby timings (for example lag 2, phase-in 8) fit almost as well and give the same beta.                                                                                                                                                                                            |

##### 3.2 Savings (SAV)

| **Setting**                 | **Fed funds, lag 2 months, phase-in 6 months, beta 0.16 rising and 0.10 falling, floor 0.05%.**                                                                                                                                                                                                                                                        |
|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **(a) Rate**                | Average rate paid across the two tiers. No adjustment.                                                                                                                                                                                                                                                                                                 |
| **(b) Market rate**         | Fed funds, typical miss 1.80 basis points. Prime (1.84) and the 3-month Treasury (1.84) are effectively tied with it, so the choice rests on the reasons in 3.1. The 1-year Treasury is worse (2.92). The committee mostly follows other banks in Oconto and Brown counties. No history of their rates was available, so fed funds stands in for them. |
| **(c) Period**              | October 2017 to January 2026, for the same reasons as checking.                                                                                                                                                                                                                                                                                        |
| **(d) Timing, up and down** | Savings has followed increases more than decreases. Estimates are 0.160 rising and 0.102 falling, and a single beta is clearly rejected (p below 0.001).                                                                                                                                                                                               |
| **(e) Support**             | 95% ranges 0.157 to 0.163 rising and 0.097 to 0.107 falling.                                                                                                                                                                                                                                                                                           |
| **(f) Last 12 months**      | Average monthly miss 3.7 basis points, against 7.0 for the 25% setting. The recommended setting was slightly too high in every month.                                                                                                                                                                                                                  |
| **(g) Limits**              | Since March 2022 alone, the falling beta is 0.12. We keep 0.10 because it uses both falling-rate periods, and it is the more cautious figure when rates fall. This is the first beta to watch in January 2027.                                                                                                                                         |

##### 3.3 Money market (MMKT)

| **Setting**                 | **Fed funds, lag 1 month, phase-in 3 months, beta 0.46 rising and 0.56 falling, floor 0.10%.**                                                                                                                                                               |
|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **(a) Rate**                | Average rate paid across the Shoreline tiers, with the 2023 catch-up moved to the months it belongs to (Section 2).                                                                                                                                          |
| **(b) Market rate**         | Fed funds, typical miss 2.7 basis points. Prime (3.6), the 3-month Treasury (4.2) and the 1-year Treasury (6.0) are all worse.                                                                                                                               |
| **(c) Period**              | May 2022 to January 2026 only. Shoreline replaced Regular Money Market on May 2, 2022 and is priced differently, but the core kept the same code. Combining the two would pull the falling beta down to between 0.28 and 0.43, depending on the timing used. |
| **(d) Timing, up and down** | The committee reviews this rate monthly, and moves pass through within three months. Estimates are 0.459 rising and 0.557 falling, and a single beta is rejected (p below 0.001).                                                                            |
| **(e) Support**             | 95% ranges 0.452 to 0.465 rising and 0.534 to 0.581 falling.                                                                                                                                                                                                 |
| **(f) Last 12 months**      | Average monthly miss 2.4 basis points, against 13.8 for the 25% setting.                                                                                                                                                                                     |
| **(g) Limits**              | One rising and one falling period. If the falling beta were 0.46, a one-point fall would save about \$369,000 in interest over twelve months, not \$449,000. We still recommend 0.56 because it is what the Bank has done.                                   |

##### 3.4 Public funds (PUBF)

| **Setting**                 | **Prior month’s average effective fed funds rate less 0.25 point, floor 0.10%. DR-4 method INDEX, multiplier 1.00, spread −0.25, lag 1.**                |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **(a) Rate**                | Average rate paid. No adjustment. The August, December, January and February balance peaks do not affect the rate.                                       |
| **(b) Market rate**         | Named in the depository agreement. No other rate is relevant, so none was fitted.                                                                        |
| **(c) Period**              | July 2021 to January 2026, the life of the agreement. Before that the committee set the rate.                                                            |
| **(d) Timing, up and down** | One month, in full, both ways, as the agreement states.                                                                                                  |
| **(e) Support**             | The reviewers accept a contract reference and a check. The formula reproduces the Bank’s interest to the cent in all 55 months, 11 of them at the floor. |
| **(f) Last 12 months**      | No miss. The 25% setting missed by 21.0 basis points on average and by 57 in January 2026.                                                               |
| **(g) Limits**              | Terms are fixed only through June 30, 2026. The model carries them past that date. Each 0.10 point change in the spread is worth about \$30,000 a year.  |

##### 3.5 12-month CD, new and renewing (CD12)

| **Setting**                 | **1-year Treasury, lag 1 month, phase-in 1 month (all at once), beta 0.79 rising and falling, floor 0.10%.**                                                                                                                                                                     |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **(a) Rate**                | Posted 12-month rate, averaged over the days of the month. No adjustment. It prices new and renewing CDs only; CDs on the books keep their contract rates.                                                                                                                       |
| **(b) Market rate**         | 1-year Treasury, typical miss 3.9 basis points. It matches the CD’s term, and the committee looks at it. The 3-month Treasury (15.9), prime (22.3) and fed funds (24.1) are four to six times worse.                                                                             |
| **(c) Period**              | October 2017 to January 2026, the same span as the other products. The log shows no change in the product.                                                                                                                                                                       |
| **(d) Timing, up and down** | The committee meets on the first Tuesday, so each month’s posted rate reflects the prior month’s Treasury rate. Estimates are 0.793 rising and 0.791 falling, and the data do not reject one beta for both (p = 0.46).                                                           |
| **(e) Support**             | 95% ranges 0.789 to 0.798 rising and 0.783 to 0.799 falling.                                                                                                                                                                                                                     |
| **(f) Last 12 months**      | Average monthly miss 4.1 basis points, against 15.1 for the 25% setting.                                                                                                                                                                                                         |
| **(g) Limits**              | Posted rates may differ from what customers get if specials or exceptions are granted. In April 2020 the Bank cut a week into the month, and the formula was 19 basis points low. The 6- and 24-month spreads to this rate are set elsewhere in the model and were not reviewed. |

#### 4. The last twelve months: predicted and paid

Both settings were started from the rate actually paid in January 2025 and run forward with actual market rates, with no correction along the way.

Table 2. February 2025 to January 2026

| **Product**                  | **Rate paid, %** |              | **Predicted Jan 2026, %** |         | **Average monthly miss, basis points** |         | **Interest over (under) actual, \$000** |         |
|------------------------------|------------------|--------------|---------------------------|---------|----------------------------------------|---------|-----------------------------------------|---------|
|                              | **Jan 2025**     | **Jan 2026** | **New**                   | **25%** | **New**                                | **25%** | **New**                                 | **25%** |
| **Interest checking**        | 0.37             | 0.30         | 0.32                      | 0.19    | 0.8                                    | 5.5     | 5                                       | \(8\)   |
| **Savings**                  | 1.00             | 0.88         | 0.91                      | 0.82    | 3.7                                    | 7.0     | 33                                      | 39      |
| **Money market (Shoreline)** | 2.28             | 1.85         | 1.86                      | 2.10    | 2.4                                    | 13.8    | \(13\)                                  | 133     |
| **Public funds**             | 4.23             | 3.47         | 3.47                      | 4.04    | 0.0                                    | 21.0    | 0                                       | 67      |
| **12-month CD**              | 3.57             | 3.10         | 3.07                      | 3.39    | 4.1                                    | 15.1    | n/a                                     | n/a     |

CD figures are posted rates; the Bank’s files do not include CD volumes, so no dollar figure is given.

**This is a fair test.** Estimated again on data that stop at January 2025, every setting in Table 1 comes out the same, except the money market falling beta, which is 0.54 instead of 0.56. That version missed by 2.2 basis points a month.

**Where the 25% setting looks acceptable, it is by offset.** On checking and savings its yearly dollar error is small because it was too high early in the year and too low later. In savings the new setting overstated interest by \$33,000, only a little better than the \$39,000 for the old one. The old setting fails more plainly when rates move far: run from February 2022 to December 2023, it puts interest checking at 1.37% (paid: 0.36%) and public funds at 1.41% (paid: 5.08%).

#### 5. What the change does to modeled deposit cost

Table 3 shows how twelve months of interest expense changes if all market rates move one point at once in February 2026 and stay there, against no change. Balances are held at the last twelve months’ level. It illustrates the settings; it is not the earnings-at-risk result.

Table 3. Change in twelve-month interest expense, \$000

| **Product**                  | **Average balance, \$ million** | **Rates up one point** |         | **Rates down one point** |          |
|------------------------------|---------------------------------|------------------------|---------|--------------------------|----------|
|                              |                                 | **25% setting**        | **New** | **25% setting**          | **New**  |
| **Interest checking**        | 79.2                            | 198                    | 26      | −198                     | −26      |
| **Savings**                  | 88.0                            | 220                    | 89      | −220                     | −55      |
| **Money market (Shoreline)** | 95.5                            | 239                    | 369     | −239                     | −449     |
| **Public funds**             | 29.9                            | 75                     | 273     | −75                      | −273     |
| **Total, four products**     | **292.6**                       | **731**                | **757** | **−731**                 | **−803** |

- **The totals barely move, but only because errors offset.** The old setting overstated checking and savings by about as much as it understated money market and public funds. A shift in balances between products would break that.

- **CDs are where the total changes.** Each \$10 million of 12-month CDs repriced costs \$79,000 more a year for a one-point rise under the new setting, against \$25,000 under the old.

- **The no-change case also moves.** Cuts already made have not fully reached deposit rates. With market rates flat, the new settings put twelve-month interest on these four products at \$3.59 million, against \$3.81 million under the old.

#### 6. Limits, ownership and review

- **These are past decisions, not rules.** Except for public funds, the committee sets these rates and can change its practice.

- **Range tested.** Monthly fed funds from 0.05% to 5.33%. No floor has been tested in savings, Shoreline or the CD; their lowest rates in the period used were 0.14%, 0.33% and 0.30%.

- **Round trips.** Where the rising and falling betas differ, a one-point rise and fall leaves the modeled rate in a new place: savings 0.06 point higher, money market 0.10 lower. That is acceptable over one or two years but not for long simulations with several rate cycles.

- **Market rates** were used as supplied in Voyageur’s file and not checked again to the published sources.

- **Balances** are outside this document. Decay is finding 25-03.

Table 4. Ownership and review

| **Item**                              | **Who or when**                                                                                                                                                                                                                                                                                                     |
|---------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Owner of the assumptions**          | Chief Financial Officer, Pensaukee State Bank (named as responsible in the review). ALCO approves them and any change.                                                                                                                                                                                              |
| **Model set-up and re-fit**           | Logan Watson, Voyageur, as model owner.                                                                                                                                                                                                                                                                             |
| **Yearly re-fit**                     | Each January on data through December, to ALCO in February. First one: January 2027. It repeats the Appendix A tests and the twelve-month comparison.                                                                                                                                                               |
| **Quarterly check**                   | Before each quarterly run, Voyageur runs the settings forward from the last re-fit (for 2026, from January 2026) and compares them with rates paid. A line goes back to ALCO early if its average miss over three months exceeds: checking 0.03 point, savings 0.08, money market 0.12, CD 0.15, public funds 0.01. |
| **Events that reopen a line at once** | Public funds renewal on July 1, 2026 and each year after; a new or changed product or tier; a decision by the rate committee to price differently; fed funds below 0.50%.                                                                                                                                           |

The thresholds sit near or just above the largest three-month drift the settings would have shown from any starting month in the history. The CD is the exception: its threshold is below the 0.22 point reached in the 2020 emergency cuts.

#### 7. What to collect each month

Please have one named person in Finance send items 1 to 7 to Voyageur by the 10th of each month, with “none” written where nothing changed. If December’s set arrives by January 10, the re-fit needs nothing further from the Chief Financial Officer.

Table 5. Monthly collection list

|       | **What**                                                                                                                         | **From where**                                                                         | **Why**                                                                    |
|-------|----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| **1** | Balances and interest by product: same columns and codes as the October 2017 to January 2026 file                                | Core system, scheduled month-end extract                                               | Rate paid. Keep every file; the old core’s history could not be recovered  |
| **2** | Interest corrections: product, amount, and the months they belong to                                                             | Finance, general ledger adjustments                                                    | Avoids false rate moves such as March 2023                                 |
| **3** | Rates by tier with effective dates for checking, savings and money market, including “no change”                                 | Rate committee, the day after the first-Tuesday meeting                                | Dates each decision. We have only averages today                           |
| **4** | Average balance by tier for the same three products                                                                              | Core system, same extract                                                              | Separates rate decisions from balances moving between tiers                |
| **5** | CD rate sheet log, plus specials and exceptions; new and renewed CD dollars by term with the rate given                          | Rate sheet log; core new and renewed account report                                    | Posted against actual rates, and dollar effect                             |
| **6** | Public funds: rate applied, and any new depositor, waiver or amended term. The signed renewal each July                          | Depository agreements, Finance file                                                    | Contract check                                                             |
| **7** | Posted savings, money market and 12-month CD rates at the main competing banks in Oconto and Brown counties, same day each month | Retail, from branch or website rate sheets                                             | Tests the rate the committee says it follows for savings. None on file yet |
| **8** | Effective fed funds, 3-month and 1-year Treasury (monthly averages) and prime (month-end)                                        | Voyageur rate file, checked to the Federal Reserve’s H.15 release and the New York Fed | Market rates; nothing needed from the Bank                                 |
| **9** | Settings loaded and model rates for the month                                                                                    | Voyageur, LedgerPath                                                                   | Quarterly check                                                            |

#### Appendix A. Statistics

##### A1. Where each item in finding 25-02 is answered

| **Item**                             | **Where**                                     |
|--------------------------------------|-----------------------------------------------|
| **(a) Rate, source, adjustments**    | Section 2; row (a) in Sections 3.1 to 3.5; A6 |
| **(b) Market rate and alternatives** | Row (b) in Sections 3.1 to 3.5; A4            |
| **(c) Period and product changes**   | Row (c) in Sections 3.1 to 3.5; A5 and A6     |
| **(d) Timing; rising and falling**   | Table 1; row (d) in Sections 3.1 to 3.5; A3   |
| **(e) Statistical support**          | Row (e) in Sections 3.1 to 3.5; A2 and A3     |
| **(f) Last twelve months**           | Section 4; A7                                 |
| **(g) Limits, owner, review**        | Section 6; row (g) in Sections 3.1 to 3.5     |

##### A2. Method

**Model form (DR-4, BETA method).** Rate(t) = max\[floor, Rate(t−1) + S(t)\], where S(t) is the average of b × ΔD over months t−lag to t−lag−phase+1. ΔD is the monthly change in the market rate; b is the rising beta when ΔD is positive and the falling beta when it is negative.

**Main estimate.** Away from the floor this form is a line: the rate equals a starting level, plus the rising beta times the running sum of phased increases, plus the falling beta times the running sum of phased decreases. We fitted it by least squares for every market rate, lag and phase-in. In no product does the fitted path reach its floor. (Checking came closest: 0.057% fitted and 0.051% paid in late 2020, against 0.05%.)

**Errors that carry over.** The misses are correlated from one month to the next (0.24 to 0.47), so ordinary standard errors are too small. We report Newey-West standard errors with a six-month window. A twelve-month window gives the same conclusions. The carry-over dies out within a few months. That is what we would expect if the rate and the market rate stay tied together; the Dickey-Fuller line in A3 tests it.

**Cross-check on changes.** We also regressed the monthly change in each rate on S(t), with the timing held. This does not rely on levels staying tied together, but is noisier.

**Resampling.** We rebuilt each history 2,000 times from the fitted line and resampled errors with the same carry-over, and chose lag and phase-in again each time with the market rate held fixed. This shows how firmly the data pick the timing.

##### A3. Estimates and support

|                                 | **Checking**    | **Savings**     | **Money market** | **12-month CD**     |
|---------------------------------|-----------------|-----------------|------------------|---------------------|
| Market rate; lag; phase-in      | Fed funds; 3; 6 | Fed funds; 2; 6 | Fed funds; 1; 3  | 1-yr Treasury; 1; 1 |
| Months                          | 100             | 100             | 45               | 100                 |
| Starting level, %               | 0.107           | 0.169           | 0.324            | 1.243               |
| Rising beta (std. error)        | 0.060 (0.001)   | 0.160 (0.002)   | 0.459 (0.003)    | 0.793 (0.002)       |
| 95% range                       | 0.059 to 0.061  | 0.157 to 0.163  | 0.452 to 0.465   | 0.789 to 0.798      |
| Falling beta (std. error)       | 0.060 (0.001)   | 0.102 (0.003)   | 0.557 (0.012)    | 0.791 (0.004)       |
| 95% range                       | 0.058 to 0.062  | 0.097 to 0.107  | 0.534 to 0.581   | 0.783 to 0.799      |
| p-value, rising = falling       | 0.72            | \<0.001         | \<0.001          | 0.46                |
| Typical miss, basis points      | 0.7             | 1.8             | 2.7              | 3.9                 |
| Carry-over of misses, one month | 0.47            | 0.38            | 0.24             | 0.26                |
| Durbin-Watson                   | 1.04            | 1.24            | 1.51             | 1.47                |
| Dickey-Fuller t on misses       | −5.9            | −6.6            | −5.1             | −7.7                |
| **Changes regression**          |                 |                 |                  |                     |
| Rising beta (std. error)        | 0.058 (0.003)   | 0.162 (0.007)   | 0.460 (0.011)    | 0.755 (0.022)       |
| Falling beta (std. error)       | 0.066 (0.003)   | 0.113 (0.015)   | 0.581 (0.036)    | 0.664 (0.043)       |
| p-value, rising = falling       | 0.08            | 0.003           | 0.001            | 0.06                |
| Free-timing sum, rising         | 0.060 (0.004)   | 0.163 (0.007)   | 0.455 (0.015)    | 0.789 (0.016)       |
| Free-timing sum, falling        | 0.055 (0.006)   | 0.106 (0.012)   | 0.558 (0.031)    | 0.808 (0.019)       |
| **Resampling**                  |                 |                 |                  |                     |
| Samples picking the same timing | 79%             | 71%             | 95%              | 100%                |
| Rising beta, 95% range          | 0.058 to 0.061  | 0.157 to 0.163  | 0.451 to 0.467   | 0.787 to 0.799      |
| Falling beta, 95% range         | 0.057 to 0.063  | 0.095 to 0.109  | 0.535 to 0.581   | 0.781 to 0.802      |

Free-timing sums add up separate coefficients for each month’s lag, so they do not depend on the equal-step form. Dickey-Fuller is shown without added lags; with four added lags it is −4.0, −4.5, −2.8 and −3.5 in the same order. The usual 5% mark for misses from a fitted line of this kind is about −3.8, so the stricter version is not met for money market (45 months) and narrowly missed for the CD. Both rest also on the changes regression and free-timing sums, which do not depend on this test and give the same betas within error, subject to the next note.

In the CD changes regression the falling beta (0.66) is below 0.79 because the committee acts a few days into the month, which pushes part of each move into the next month. Once neighboring months are included, the sum is 0.81 falling and 0.79 rising. For checking, the changes regression puts the falling beta at 0.066 with 0.06 at the low edge of its range.

##### A4. Other market rates considered

Best fit with each market rate: typical miss in basis points (lag, phase-in in months)

| **Product**                  | **Fed funds**   | **Prime**    | **3-month Treasury** | **1-year Treasury** |
|------------------------------|-----------------|--------------|----------------------|---------------------|
| **Interest checking**        | **0.70** (3, 6) | 0.75 (3, 7)  | 0.91 (4, 6)          | 1.24 (4, 9)         |
| **Savings**                  | **1.80** (2, 6) | 1.84 (3, 5)  | 1.84 (4, 4)          | 2.92 (4, 7)         |
| **Money market (Shoreline)** | **2.75** (1, 3) | 3.58 (1, 4)  | 4.16 (2, 3)          | 5.97 (1, 8)         |
| **12-month CD**              | 24.09 (0, 1)    | 22.33 (0, 1) | 15.92 (0, 1)         | **3.91** (1, 1)     |

##### A5. Do the betas hold across periods?

Same market rate and timing, re-estimated on part of the history

| **Product**                  | **Period**          | **Rising beta** | **Falling beta** |
|------------------------------|---------------------|-----------------|------------------|
| **Interest checking**        | Oct 2017 – Feb 2022 | 0.054           | 0.059            |
| **Interest checking**        | Mar 2022 – Jan 2026 | 0.059           | 0.051            |
| **Savings**                  | Oct 2017 – Feb 2022 | 0.166           | 0.100            |
| **Savings**                  | Mar 2022 – Jan 2026 | 0.162           | 0.123            |
| **Money market (Shoreline)** | May 2022 – Jan 2025 | 0.458           | 0.540            |
| **Money market (Shoreline)** | May 2022 – Jan 2026 | 0.459           | 0.557            |
| **12-month CD**              | Oct 2017 – Feb 2022 | 0.766           | 0.788            |
| **12-month CD**              | Mar 2022 – Jan 2026 | 0.807           | 0.791            |

##### A6. Data adjustment and product change

Money market rate paid, before and after moving the catch-up, percent

|                        | **January 2023** | **February 2023** | **March 2023** |

… (the rest is in the original file)
